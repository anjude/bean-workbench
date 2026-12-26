const {chromium}=require('../../../../tools/source-collector-extension/node_modules/playwright')
const assert=require('node:assert'),url=n=>require('url').pathToFileURL(__dirname+'/../plans/好好说话·'+n+'.html').href
;(async()=>{let b=await chromium.launch({channel:'chrome'})
try{
let p=await b.newPage({viewport:{width:1240,height:1020}});p.setDefaultTimeout(2500);p.on('pageerror',console.log)
await p.goto(url('目录对照'))
await p.screenshot({path:__dirname+'/../plans/目录对照.png'})
for(let [i,f] of p.frames().slice(1).entries()){
if(i===2){await f.click('[data-cat=朋友]');await f.click('nav button')}
if(!i)await f.click('#enter')
if(i===1){
await f.evaluate(()=>{
const paint=ctx.fillText.bind(ctx)
window.rows=[]
ctx.fillText=(text,x,y)=>{rows.push({text,x,y,right:x+ctx.measureText(text).width});paint(text,x,y)}
for(const [i,t] of topics.entries()){
rows.length=0
card(i)
if(!t.slice(2).every(v=>rows.map(r=>r.text).join('').includes(v))||rows.some(r=>r.right>canvas.width||r.y>canvas.height))throw Error('卡片越界 '+i)
dialog.close()
}
})
}
await f.fill('input','催款')
await f.click('main div summary')
await f.click('[data-share]')
await f.click('dialog .full')
await f.waitForSelector('.received')
await f.click('#home')
await f.waitForSelector('#enter')
}
await p.setViewportSize({width:360,height:780});await p.reload()
for(let f of p.frames().slice(1))assert(await f.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
for(let js of [true,false]){
let t=await b.newPage({javaScriptEnabled:js});await t.goto(url('产品与技术方案'))
for(let width of [1440,360]){
await t.setViewportSize({width,height:900})
console.log(js,width,await t.evaluate(()=>[document.body.scrollWidth,document.querySelector('article').getBoundingClientRect().x,Array.from(document.images,x=>x.naturalWidth)]))
await t.locator('nav a[href="#db"]').click()
}
await t.emulateMedia({media:'print'});assert(!await t.locator('nav').isVisible());await t.pdf({path:'/tmp/qcmplan.pdf'})
}
}finally{await b.close()}})()
