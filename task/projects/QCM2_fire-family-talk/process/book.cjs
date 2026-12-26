const {chromium}=require('../../../../tools/source-collector-extension/node_modules/playwright')
const assert=require('node:assert')
;(async()=>{
const browser=await chromium.launch({channel:'chrome'})
try{
const p=await browser.newPage()
p.setDefaultTimeout(3000)
p.on('dialog',d=>d.accept())
p.on('pageerror',e=>{throw e})
for(const width of [360,1280]){
await p.setViewportSize({width,height:760})
await p.goto(require('url').pathToFileURL(__dirname+'/../plans/回家手册.html').href)
assert.equal(await p.locator('main div section').count(),13)
await p.evaluate(()=>{
 const paint=ctx.fillText.bind(ctx)
 window.rows=[]
 ctx.fillText=(text,x,y)=>{rows.push({text,x,y,right:x+ctx.measureText(text).width});paint(text,x,y)}
})
for(const button of await p.locator('[data-share]').all()){
 await p.evaluate(()=>rows.length=0)
 await button.click()
 assert(await button.evaluate(el=>{
   const values=topics[ids.indexOf(el.dataset.share)].slice(2)
   const all=rows.map(row=>row.text).join('')
   return values.every(v=>all.includes(v))&&rows.every(row=>row.right<canvas.width&&row.y<canvas.height&&row.x>=0)
 }))
 if(width===360&&await button.getAttribute('data-share')==='salary'){
   const png=await p.locator('dialog a').evaluate(a=>a.href.split(',')[1])
   require('fs').writeFileSync(__dirname+'/../plans/话术卡片.png',Buffer.from(png,'base64'))
 }
 assert(await p.locator('dialog a').evaluate(a=>a.href.startsWith('data:image/png;base64,')))
 await p.click('dialog .bar button')
}
await p.fill('input','无结果')
await p.click('#reset')
await p.getByRole('button',{name:'FIRE'}).click()
assert.equal(await p.locator('main div section').count(),5)
await p.fill('input','存款')
assert.equal(await p.locator('main div section').count(),1)
assert((await p.innerText('main div')).includes('换个人花'))
assert.equal(await p.locator('textarea,[contenteditable],input:not([type=search])').count(),0)
await p.click('main div summary')
assert((await p.innerText('main div')).includes('当着这么多人说'))
assert((await p.innerText('main div')).includes('聊到这儿就行了'))
assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
await p.click('[data-share=savings]')
const download=p.waitForEvent('download')
await p.click('dialog a')
assert((await download).suggestedFilename().includes('存款'))
await p.click('dialog .full')
await p.waitForSelector('.received details[open]')
await p.reload()
assert((await p.innerText('.received')).includes('几百万'))
await p.click('#urgent summary')
assert((await p.innerText('#urgent')).includes('厨房'))
await p.goto(require('url').pathToFileURL(__dirname+'/../plans/亲戚话术.html').href)
await p.locator('section').last().locator('button').click()
await p.frameLocator('iframe').locator('input').fill('催婚')
assert.equal(await p.frameLocator('iframe').locator('main div section').count(),1)
console.log(width,'通过')
}
}finally{await browser.close()}
})()
