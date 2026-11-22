#!/usr/bin/env node

if (typeof fetch !== 'function') {
  process.stderr.write('Error: 需要 Node 18 或更高版本（内置 fetch）。\n');
  process.exit(1);
}

const BASE_URL = 'https://developers.weixin.qq.com';
const TIMEOUT_MS = 30000;
const MAX_RETRIES = 2;
const RETRY_BASE_DELAY_MS = 1000;
const RETRY_AFTER_MAX_MS = 30000;
const RETRYABLE_STATUS = new Set([429, 500, 502, 503, 504]);

const USAGE = `微信开放文档检索（只读）

用法：
  node scripts/wxdoc.mjs tools
  node scripts/wxdoc.mjs sectors
  node scripts/wxdoc.mjs search <query> [--sector <path>] [--limit <n>] [--lang en]
  node scripts/wxdoc.mjs read <path> [--offset <n>] [--limit <n>] [--lang en]
  node scripts/wxdoc.mjs list [path] [--page <n>] [--page-size <n>] [--lang en]
  node scripts/wxdoc.mjs faq <query> [--limit <n>] [--lang en]
  node scripts/wxdoc.mjs faq-get <id> [--offset <n>] [--limit <n>]
  node scripts/wxdoc.mjs related <doc> [--page <n>] [--page-size <n>]

说明：
  - 只访问 https://developers.weixin.qq.com 的公开文档接口。
  - 只读，不需要任何密钥。
  - 网络错误、超时和 HTTP 429/500/502/503/504 会自动重试（最多重试 2 次，共 3 次请求；指数退避，优先遵守 Retry-After）；「检索繁忙」也会短退避重试；其余参数类错误（ok: false）不重试。
  - 若服务端 Retry-After 要求等待超过 30 秒，脚本会直接提示需要等待的秒数并退出，不会提前重试。
  - 输出为格式化 JSON；失败时退出码为 1。`;

function sleep(ms) {
  // ⚠️ 不能 unref：CLI 等待重试时，这个定时器是唯一维持事件循环的句柄；
  // unref 会让进程在退避期间直接以 0 退出（重试不执行、失败退出码也丢失）。
  return new Promise((resolve) => setTimeout(resolve, ms));
}

/**
 * 重试等待时间：优先遵守服务端 `Retry-After`（秒数或 HTTP-date），
 * 避免 429 后过早重试被服务面的滥用计数升级成封禁。
 */
function retryDelayMs(response, attempt) {
  const raw = response && response.headers ? response.headers.get('retry-after') : null;
  if (raw) {
    const seconds = Number(raw);
    if (Number.isFinite(seconds) && seconds >= 0) return seconds * 1000;
    const at = Date.parse(raw);
    if (Number.isFinite(at)) return Math.max(0, at - Date.now());
  }
  return RETRY_BASE_DELAY_MS * 2 ** attempt;
}

function timeoutSignal(ms) {
  if (typeof AbortSignal.timeout === 'function') return AbortSignal.timeout(ms);
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), ms);
  if (typeof timer.unref === 'function') timer.unref();
  return controller.signal;
}

function parseArgs(argv) {
  const positional = [];
  const flags = {};
  for (let i = 0; i < argv.length; i += 1) {
    const token = argv[i];
    if (token.startsWith('--')) {
      const key = token.slice(2);
      const next = argv[i + 1];
      if (next === undefined || next.startsWith('--')) {
        flags[key] = true;
      } else {
        flags[key] = next;
        i += 1;
      }
    } else {
      positional.push(token);
    }
  }
  return { positional, flags };
}

function numberFlag(flags, key) {
  if (flags[key] === undefined) return undefined;
  const value = Number(flags[key]);
  if (!Number.isFinite(value)) throw new Error(`--${key} 必须是数字`);
  return value;
}

function stringFlag(flags, key) {
  const value = flags[key];
  return typeof value === 'string' && value.length > 0 ? value : undefined;
}

function pageSizeFlag(flags) {
  return numberFlag(flags, 'page-size') ?? numberFlag(flags, 'pageSize');
}

async function requestJson(url, init, attempt = 0) {
  let response;
  try {
    response = await fetch(url, {
      ...init,
      headers: {
        Accept: 'application/json',
        ...(init && init.headers ? init.headers : {}),
      },
      signal: timeoutSignal(TIMEOUT_MS),
    });
  } catch (error) {
    // 网络错误 / 超时：指数退避后重试
    if (attempt < MAX_RETRIES) {
      await sleep(RETRY_BASE_DELAY_MS * 2 ** attempt);
      return requestJson(url, init, attempt + 1);
    }
    // fetch 的 error.message 通常只有 "fetch failed"，具体原因（DNS/TLS/连接拒绝）在 cause
    const cause = error && error.cause;
    const detail = cause && (cause.code || cause.message) ? `（${cause.code || cause.message}）` : '';
    throw new Error(`网络请求失败（已重试 ${attempt} 次）：${error.message}${detail}`);
  }

  // ⚠️ 先按 HTTP 状态判断是否重试，再解析 body：网关/反爬返回的 429/503
  // 常常是 HTML 错误页，先 JSON.parse 会让重试永远走不到。
  if (!response.ok) {
    const raw = await response.text().catch(() => '');
    if (RETRYABLE_STATUS.has(response.status) && attempt < MAX_RETRIES) {
      const delay = retryDelayMs(response, attempt);
      if (delay > RETRY_AFTER_MAX_MS) {
        throw new Error(`服务要求等待 ${Math.ceil(delay / 1000)} 秒（Retry-After），请稍后再试`);
      }
      await sleep(Math.max(RETRY_BASE_DELAY_MS, delay));
      return requestJson(url, init, attempt + 1);
    }
    let message = raw;
    try {
      const parsed = JSON.parse(raw);
      // doc-mcp 的错误体是 {status:'error', message:'...'}，不是 {error:'...'}
      if (parsed && (parsed.error || parsed.message)) message = parsed.error || parsed.message;
    } catch {
      // 非 JSON 错误页：保留原文前 200 字符
    }
    throw new Error(`HTTP ${response.status}（已重试 ${attempt} 次）：${String(message).slice(0, 200)}`);
  }

  let text;
  try {
    text = await response.text();
  } catch (error) {
    // 响应体读到一半断开（代理截断等）：同样按网络错误重试
    if (attempt < MAX_RETRIES) {
      await sleep(RETRY_BASE_DELAY_MS * 2 ** attempt);
      return requestJson(url, init, attempt + 1);
    }
    throw new Error(`读取响应失败（已重试 ${attempt} 次）：${error.message}`);
  }

  let data;
  try {
    data = JSON.parse(text);
  } catch {
    throw new Error(`返回不是 JSON（HTTP ${response.status}）：${text.slice(0, 200)}`);
  }
  if (data && data.ok === false) {
    // 检索资源闸 busy 是临时状态（HTTP 200 + ok:false），退避后重试；
    // REST 层可能丢掉 busy 字段，按服务端固定文案兜底。参数类错误不重试。
    const busy = data.busy === true || String(data.error || '').includes('检索繁忙');
    if (busy && attempt < MAX_RETRIES) {
      await sleep(RETRY_BASE_DELAY_MS * 2 ** attempt);
      return requestJson(url, init, attempt + 1);
    }
    if (busy) throw new Error(`检索繁忙（已重试 ${attempt} 次）：${data.error || '请稍后重试'}`);
    throw new Error(data.error || '工具调用失败');
  }
  return data;
}

async function listTools() {
  return requestJson(`${BASE_URL}/doc/api/tools`);
}

async function callTool(name, params) {
  return requestJson(`${BASE_URL}/doc/api/tool/${encodeURIComponent(name)}`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(params),
  });
}

function requireQuery(positional) {
  const query = positional.join(' ').trim();
  if (!query) throw new Error('缺少查询内容');
  return query;
}

function requireValue(positional, label) {
  const value = positional[0];
  if (!value) throw new Error(`缺少${label}`);
  return value;
}

async function main() {
  const { positional, flags } = parseArgs(process.argv.slice(2));
  const command = positional.shift();

  if (!command || command === 'help' || flags.help) {
    process.stdout.write(`${USAGE}\n`);
    return;
  }

  let data;
  switch (command) {
    case 'tools':
      data = await listTools();
      break;
    case 'sectors':
      data = await callTool('list_sectors', {});
      break;
    case 'search': {
      const params = { query: requireQuery(positional) };
      const sector = stringFlag(flags, 'sector');
      const limit = numberFlag(flags, 'limit');
      const lang = stringFlag(flags, 'lang');
      if (sector) params.sector = sector;
      if (limit !== undefined) params.limit = limit;
      if (lang) params.lang = lang;
      data = await callTool('search_docs', params);
      break;
    }
    case 'read': {
      const params = { path: requireValue(positional, '文档路径') };
      const offset = numberFlag(flags, 'offset');
      const limit = numberFlag(flags, 'limit');
      const lang = stringFlag(flags, 'lang');
      if (offset !== undefined) params.offset = offset;
      if (limit !== undefined) params.limit = limit;
      if (lang) params.lang = lang;
      data = await callTool('read_doc', params);
      break;
    }
    case 'list': {
      const params = { path: positional[0] || '' };
      const page = numberFlag(flags, 'page');
      const pageSize = pageSizeFlag(flags);
      const lang = stringFlag(flags, 'lang');
      if (page !== undefined) params.page = page;
      if (pageSize !== undefined) params.pageSize = pageSize;
      if (lang) params.lang = lang;
      data = await callTool('list_directory', params);
      break;
    }
    case 'faq': {
      const params = { query: requireQuery(positional) };
      const limit = numberFlag(flags, 'limit');
      const lang = stringFlag(flags, 'lang');
      if (limit !== undefined) params.limit = limit;
      if (lang) params.lang = lang;
      data = await callTool('search_knowledge', params);
      break;
    }
    case 'faq-get': {
      const params = { id: requireValue(positional, 'FAQ id') };
      const offset = numberFlag(flags, 'offset');
      const limit = numberFlag(flags, 'limit');
      if (offset !== undefined) params.offset = offset;
      if (limit !== undefined) params.limit = limit;
      data = await callTool('get_knowledge', params);
      break;
    }
    case 'related': {
      const params = { doc: requireValue(positional, '文档 URL 或路径') };
      const page = numberFlag(flags, 'page');
      const pageSize = pageSizeFlag(flags);
      if (page !== undefined) params.page = page;
      if (pageSize !== undefined) params.pageSize = pageSize;
      data = await callTool('list_knowledge_by_doc', params);
      break;
    }
    default:
      throw new Error(`未知命令：${command}\n\n${USAGE}`);
  }

  process.stdout.write(`${JSON.stringify(data, null, 2)}\n`);
}

main().catch((error) => {
  process.stderr.write(`Error: ${error.message}\n`);
  process.exitCode = 1;
});
