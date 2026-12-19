#!/usr/bin/env node
// 小红书采集只读取创作者中心渲染后的笔记卡片，不调用站点接口或执行发布动作。
import fs from 'node:fs';
import path from 'node:path';
import { spawn } from 'node:child_process';

const ROOT = path.resolve(import.meta.dirname, '../../..');
const CONFIG = path.join(ROOT, '.agents', 'local-config', 'media-workbench');
const PROFILE = path.join(CONFIG, 'chrome-profile');
const CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const PORT = 9365;
const BASE = `http://127.0.0.1:${PORT}`;
const TARGET_URL = 'https://creator.xiaohongshu.com/new/note-manager';

function output(value, code = 0) {
  process.stdout.write(`${JSON.stringify(value)}\n`);
  process.exit(code);
}

function privateProfile() {
  fs.mkdirSync(PROFILE, { recursive: true, mode: 0o700 });
  try { fs.chmodSync(CONFIG, 0o700); fs.chmodSync(PROFILE, 0o700); } catch {}
}

function chromeArgs(visible, url = TARGET_URL) {
  const args = [
    `--user-data-dir=${PROFILE}`,
    `--remote-debugging-port=${PORT}`,
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-background-networking',
  ];
  if (!visible) args.push('--headless=new', '--disable-gpu');
  args.push(url);
  return args;
}

async function getJson(url, options = {}) {
  const response = await fetch(url, options);
  if (!response.ok) throw new Error(`Chrome 调试服务返回 HTTP ${response.status}`);
  return response.json();
}

async function waitForChrome(visible) {
  try { await getJson(`${BASE}/json/version`); return; } catch {}
  if (!fs.existsSync(CHROME)) throw new Error('未找到 Google Chrome');
  privateProfile();
  const child = spawn(CHROME, chromeArgs(visible), { detached: true, stdio: 'ignore' });
  child.unref();
  for (let n = 0; n < 40; n++) {
    await new Promise(resolve => setTimeout(resolve, 250));
    try { await getJson(`${BASE}/json/version`); return; } catch {}
  }
  throw new Error('Chrome 调试端口未能启动');
}

async function targetPage() {
  const targets = await getJson(`${BASE}/json/list`);
  let target = targets.find(t => t.type === 'page' && t.url?.includes('creator.xiaohongshu.com'));
  if (!target) {
    target = await getJson(`${BASE}/json/new?${encodeURIComponent(TARGET_URL)}`, { method: 'PUT' });
  }
  if (!target?.webSocketDebuggerUrl) throw new Error('无法连接小红书页面');
  return target;
}

function cdp(url) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(url);
    const waiting = new Map();
    let sequence = 0;
    const timeout = setTimeout(() => reject(new Error('连接小红书页面超时')), 15000);
    ws.addEventListener('open', () => {
      clearTimeout(timeout);
      const session = {
        send(method, params = {}) {
          const id = ++sequence;
          return new Promise((res, rej) => {
            waiting.set(id, { resolve: res, reject: rej });
            ws.send(JSON.stringify({ id, method, params }));
            setTimeout(() => {
              const item = waiting.get(id);
              if (item) { waiting.delete(id); item.reject(new Error('页面读取超时')); }
            }, 20000);
          });
        },
        close() { try { ws.close(); } catch {} },
      };
      resolve(session);
    });
    ws.addEventListener('message', event => {
      try {
        const message = JSON.parse(String(event.data));
        const item = waiting.get(message.id);
        if (!item) return;
        waiting.delete(message.id);
        if (message.error) item.reject(new Error(message.error.message || 'Chrome 调试命令失败'));
        else item.resolve(message.result || {});
      } catch {}
    });
    ws.addEventListener('error', () => reject(new Error('无法连接 Chrome 调试端口')));
  });
}

async function evaluate(session, expression) {
  const result = await session.send('Runtime.evaluate', {
    expression,
    awaitPromise: true,
    returnByValue: true,
    userGesture: false,
  });
  if (result.exceptionDetails) throw new Error('小红书页面结构无法读取');
  return result.result?.value;
}

const readPage = `(()=>{
  const text=document.body?.innerText||'';
  const cards=[...document.querySelectorAll('.note-card')];
  if (/\\/login(?:[/?#]|$)/.test(location.href) || (!cards.length && /扫码登录|手机号登录|验证码登录/.test(text))) return {error:'未登录'};
  const next=[...document.querySelectorAll('button,[role="button"],a')].find(e=>{
    const r=e.getBoundingClientRect(),label=e.getAttribute('aria-label')||e.getAttribute('title')||e.innerText||'';
    return r.width>0&&r.height>0&&(/下一页|next page/i.test(label)||/btn-next|pagination-next|next-page/.test(String(e.className)));
  });
  return {cards:cards.map(c=>{
    let id='';try{id=JSON.parse(c.getAttribute('data-impression')).noteTarget.value.noteId}catch{}
    const t=c.innerText||'';
    return {id,title:(c.querySelector('.note-card__title')?.innerText||'').trim(),
      unpublished:/审核中|审核未通过|定时发布|笔记未通过|未发布|草稿|已删除/.test(t),
      time:(t.match(/\\d{4}-\\d{2}-\\d{2} \\d{2}:\\d{2}/)||[])[0]||'',
      stats:[...c.querySelectorAll('.note-card__stat')].map(e=>e.innerText.trim())};
  }),next:!!next,ended:!!next&&(next.disabled||next.getAttribute('aria-disabled')==='true'||/disabled/.test(String(next.className))),
  endText:/没有更多了|暂无更多|已全部加载|已经到底|已到底/.test(text),empty:/暂无笔记|还没有发布|暂无内容|暂无数据/.test(text)};
})()`;

function count(value) {
  const match = String(value ?? '').replace(/,/g, '').trim().match(/^(\d+(?:\.\d+)?)\s*(万|亿|k|m|w)?$/i);
  if (!match) return null;
  const scale = { '万': 1e4, '亿': 1e8, k: 1e3, m: 1e6, w: 1e4 }[match[2]?.toLowerCase()] || 1;
  const number = Math.round(Number(match[1]) * scale);
  return Number.isSafeInteger(number) ? number : null;
}

async function scrape(session) {
  const rows = new Map();
  let state = await evaluate(session, readPage);
  if (state?.error) throw new Error('小红书创作者中心未登录，请先手动登录');
  let unchanged = 0;
  for (let page = 0; page < 100; page++) {
    if (state?.error) throw new Error('小红书创作者中心未登录，请先手动登录');
    const before = rows.size;
    for (const card of state.cards || []) {
      if (!card.id || card.unpublished || !card.title || card.stats.length < 5) continue;
      const values = card.stats.slice(0, 5).map(count);
      if (values[0] == null) continue;
      const publishedAt = card.time ? new Date(card.time.replace(' ', 'T') + ':00+08:00').toISOString() : null;
      rows.set(card.id, {
        id: card.id,
        title: card.title,
        url: `https://www.xiaohongshu.com/explore/${card.id}`,
        publishedAt,
        views: values[0], comments: values[1], likes: values[2], favorites: values[3], shares: values[4],
      });
    }
    if (state.ended || state.endText || state.empty) break;
    const signature = (state.cards || []).map(c => c.id).join('|');
    if (state.next) {
      await evaluate(session, `(()=>{const b=[...document.querySelectorAll('button,[role="button"],a')].find(e=>{const t=e.getAttribute('aria-label')||e.title||e.innerText||'';return /下一页|next page/i.test(t)||/btn-next|pagination-next|next-page/.test(String(e.className))});if(!b||b.disabled||b.getAttribute('aria-disabled')==='true')return false;b.click();return true})()`);
    } else {
      await evaluate(session, `(()=>{let p=document.querySelector('.note-card')?.parentElement;while(p&&!(/auto|scroll/.test(getComputedStyle(p).overflowY)&&p.scrollHeight>p.clientHeight))p=p.parentElement;if(p)p.scrollTop=p.scrollHeight;else window.scrollTo(0,Math.max(document.body.scrollHeight,document.documentElement.scrollHeight));return true})()`);
    }
    let changed = false;
    for (let attempt = 0; attempt < 12; attempt++) {
      await new Promise(resolve => setTimeout(resolve, 500));
      state = await evaluate(session, readPage);
      if (state?.error || (state.cards || []).map(c => c.id).join('|') !== signature) { changed = true; break; }
    }
    unchanged = changed ? 0 : unchanged + 1;
    if (!changed && rows.size === before && unchanged >= 2) break;
  }
  return [...rows.values()];
}

async function collect(headless) {
  if (!fs.existsSync(PROFILE)) throw new Error('还没有小红书专用登录会话，请点击「打开小红书登录」');
  await waitForChrome(!headless);
  const target = await targetPage();
  const session = await cdp(target.webSocketDebuggerUrl);
  try {
    await session.send('Page.enable');
    await session.send('Runtime.enable');
    await session.send('Page.navigate', { url: TARGET_URL });
    await new Promise(resolve => setTimeout(resolve, 2500));
    return await scrape(session);
  } finally {
    session.close();
  }
}

async function main() {
  const command = process.argv[2];
  if (command === 'login') {
    privateProfile();
    await waitForChrome(true);
    output({ ok: true });
  }
  if (command === 'collect') {
    try {
      const items = await collect(process.argv.includes('--headless'));
      output({ ok: true, items });
    } catch (error) {
      output({ ok: false, error: error.message || '小红书创作者中心暂不可读取' }, 1);
    }
  }
  output({ ok: false, error: '未知命令' }, 1);
}

main().catch(error => output({ ok: false, error: error.message || '小红书采集失败' }, 1));
