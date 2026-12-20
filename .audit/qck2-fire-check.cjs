const fs=require('fs'),vm=require('vm'),assert=require('assert/strict')
const base=process.cwd()+'/business-repo/uni-chill-goose/dist/build/mp-weixin/'
let load,render,clip,url,attempt=0
const id=x=>x
const vendor={onResize:id,defineComponent:id,ref:value=>({value}),p:id,o:id,t:id,unref:id,f:(a,b)=>a.map(b),e:Object.assign,onLoad:f=>load=f,index:{setClipboardData:o=>clip=o.data,navigateTo:o=>url=o.url}}
const keys=['priority','expense','risk','work']
const api={promptPrepare:async({promptKey})=>({data:{title:promptKey,text:'系统内容'}}),promptList:async()=>{if(!attempt++)throw Error();return {data:{list:keys.map(promptKey=>({promptKey}))}}}}
function page(name){vm.runInNewContext(fs.readFileSync(base+'pages/fire/'+name+'.js','utf8'),{wx:{createPage:c=>render=c.setup()},require:m=>m.includes("navigation")?{readNavigationGeometry:()=>({height:88})}:m.includes('vendor')?vendor:m.includes('contract')?{gknowFireApi:api}:require(base+'pages/fire/'+m)})}
;(async()=>{
page('index');render().c();assert.equal(url,'/pages/tools/easy/index');assert.equal(render().h.length,3)
for(const row of render().h){row.e();assert.equal(url,'/pages/fire/article?key='+row.d)}
const swipe=current=>render().p({detail:{source:'touch',current}})
swipe(1);await new Promise(setImmediate);assert(render().j);await render().k();assert.equal(render().n.length,4)
swipe(0);assert.equal(render().o,0);await render().g();assert.equal(render().o,1);render().e();assert.equal(render().o,0);swipe(1);assert.equal(render().o,1);assert.equal(attempt,2)
for(const row of render().n){row.d();assert.equal(url,'/pages/fire/prompt?key='+row.c)}
for(const key of keys){page('prompt');load({key});await new Promise(setImmediate);assert.equal(render().a.title,"找 AI 参谋");assert.equal(render().f,key);assert(render().h);for(const input of ['','   ','  想换工作\n多赚多少？  ']){render().k({detail:{value:input}});render().l();assert.equal(clip,'系统内容'+(input.trim()?'\n\n我的补充：\n'+input.trim():''))}}
console.log('通过：Easy、三篇文章路由、加载失败重试、四个场景跳转与空白/多行复制')
})()
