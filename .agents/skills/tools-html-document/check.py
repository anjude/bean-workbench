<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="workbench-document" content="1">
<title>文档标题</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f6f6f0;color:#182f34;font:17px/1.8 system-ui,sans-serif}
main{display:grid;grid-template-columns:170px minmax(0,1fr);gap:6%;max-width:1060px;margin:auto;padding:7vh 5%}
nav{position:sticky;top:2rem;align-self:start;border-top:3px solid;padding-top:1rem}
a,small,summary,output{color:#086657;font-weight:650}a{display:block;padding:.4rem 0;text-underline-offset:5px}
h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.2;letter-spacing:-.04em;margin:.5em 0}
h2{font-size:1.25rem;margin-top:2.5rem}header p{font-size:1.2rem}
table{width:100%;border-collapse:collapse}th,td{text-align:left;padding:.7rem;border-bottom:1px solid #cad3cc;overflow-wrap:anywhere}
th{background:#164940;color:white}details,aside{padding:1rem;background:#e3eee8;margin-top:1rem}summary{cursor:pointer}
input{width:7rem;padding:.4rem;font:inherit}output{margin-left:1rem}
@media(max-width:720px){main{display:block}nav{position:static;margin-bottom:2rem}nav a{display:inline-block;margin-right:1rem}}
@media print{nav,aside{display:none}main{display:block;padding:0}body,th{color:black;background:white}details::details-content{content-visibility:visible}tr{break-inside:avoid}}

#auto-refresh{position:fixed;bottom:10px;left:12px;z-index:2;background:#fff;color:#647184;border:0;border-radius:4px;padding:7px 8px;font:12px/1.5 system-ui,sans-serif;cursor:pointer}
#auto-refresh:hover,#auto-refresh:focus-visible{color:#174f9c;background:#edf4ff}
#auto-refresh:focus-visible{outline:2px solid #215ec3;outline-offset:2px}
@media screen and (min-width:961px){body:has(#auto-refresh:not([hidden])) nav{max-height:calc(100vh - 100px)}}
@media screen and (max-width:960px){body:has(#auto-refresh:not([hidden])){padding-bottom:56px}}
@media print{#auto-refresh{display:none}}
</style>
</head>
<body>
<button hidden type="button" id="auto-refresh" aria-label="自动刷新" aria-pressed="true">自动刷新 · 开</button>
<script>
;(() => {
  if (location.protocol !== 'file:') return
  const probeKey = 'workbench-check'
  const url = new URL(location.href)
  const embedded = window !== window.top
  if (embedded && (!url.searchParams.has(probeKey) || window.name !== 'workbench-local-check')) return
  const toggle = document.getElementById('auto-refresh')
  const key = 'workbenchRefresh'
  const saved = history.state?.[key]
  let enabled = saved?.enabled !== false
  let timer, frame, timeout, baseline, printing = false
  async function fingerprint() {
    const copy = document.documentElement.cloneNode(true)
    copy.querySelector('#auto-refresh').remove()
    copy.querySelectorAll('nav a[aria-current]').forEach(a => a.removeAttribute('aria-current'))
    const bytes = new TextEncoder().encode(copy.outerHTML)
    const hash = await crypto.subtle.digest('SHA-256', bytes)
    return Array.from(new Uint8Array(hash), b => b.toString(16).padStart(2, '0')).join('')
  }
  document.addEventListener('DOMContentLoaded', async () => {
    if (!document.getElementById('workbench-file-end')) return
    try {
      baseline = await fingerprint()
      if (embedded) {
        parent.postMessage({type: probeKey, hash: baseline}, '*')
      } else schedule()
    } catch {
      if (!embedded) unavailable()
    }
  }, {once:true})
  if (embedded) return
  function clearProbe() {
    clearTimeout(timeout)
    frame?.remove()
    frame = null
  }
  function unavailable() {
    clearProbe()
    enabled = false
    toggle.textContent = '自动检查不可用'
    toggle.disabled = true
  }
  function checkFile() {
    if (!enabled || document.hidden || printing || frame) return
    const src = new URL(location.href)
    src.hash = ''
    src.searchParams.set(probeKey, String(Date.now()))
    frame = document.createElement('iframe')
    frame.hidden = true
    frame.name = 'workbench-local-check'
    frame.setAttribute('sandbox', 'allow-scripts')
    frame.src = src.href
    timeout = setTimeout(() => { clearProbe(); schedule() }, 5000)
    document.body.append(frame)
  }
  window.addEventListener('message', event => {
    if (!frame || event.source !== frame.contentWindow || event.data?.type !== probeKey ||
        !/^[a-f0-9]{64}$/.test(event.data.hash)) return
    clearProbe()
    if (enabled && !document.hidden && !printing && event.data.hash !== baseline && save()) {
      location.reload()
    } else schedule()
  })
  function save() {
    try {
      history.replaceState({...history.state, [key]: {enabled, y: scrollY}}, '')
      return true
    } catch {
      enabled = false
      toggle.textContent = '自动刷新不可用'
      toggle.disabled = true
      return false
    }
  }
  function renderToggle() {
    toggle.setAttribute('aria-pressed', String(enabled))
    toggle.textContent = enabled ? '自动刷新 · 开' : '自动刷新 · 关'
    toggle.title = enabled ? '每秒检查，内容变化时刷新。点击关闭' : '点击开启每秒检查'
  }
  function schedule() {
    clearTimeout(timer)
    if (!enabled || document.hidden || printing) clearProbe()
    else if (baseline && !frame) timer = setTimeout(checkFile, 1000)
  }
  renderToggle()
  toggle.hidden = false
  toggle.addEventListener('click', () => {
    enabled = !enabled
    renderToggle()
    if (save()) schedule()
  })
  window.addEventListener('hashchange', () => { if (!enabled) save() })
  document.addEventListener('visibilitychange', schedule)
  window.addEventListener('beforeprint', () => { printing = true; schedule() })
  window.addEventListener('afterprint', () => { printing = false; schedule() })
  window.addEventListener('pageshow', () => {
    if (saved && enabled) scrollTo(0, saved.y)
    schedule()
  })
})()
</script>
<main>
<nav aria-label="目录"><a href="#overview">01　结论</a><a href="#cases">02　场景</a><a href="#notes">03　复核</a></nav>
<article>
<header id="overview"><small>文档类型　/　虚构示例</small>
<h1>文档标题</h1>
<p>写清结论、适用范围和读者需要做的决定。</p></header>
<section id="cases"><h2>02　场景对照</h2>
<table><thead><tr><th>输入</th><th>处理</th><th>结果</th></tr></thead>
<tbody>
<tr><td>前置条件</td><td>关键规则</td><td>可验证结果</td></tr>
</tbody></table>
</section>
<section id="notes"><h2>03　复核要点</h2>
<details open><summary>边界与依据</summary><p>列出证据、例外情况与待确认事项。</p></details></section>
</article>
</main>

<span hidden id="workbench-file-end"></span>
</body>
</html>
