// 从工作台根目录运行。只在当前 Node 进程替换微信环境。
// 示例 node task/projects/QCJ2_crazy-goose-redesign/process/lake-b.cjs pace+b 24 mixed 55 1
// 参数依次为组合、局数、投法、松手后等待帧数、起始种子。输出列名见 lake-b-results.csv。
const fs=require('fs'), path=require('path'), Module=require('module')
const root=path.resolve('business-repo/crazy-goose')
const file=root+'/src/core/main.js'
const mod=new Module(file);mod.filename=file
const mock=fs.readFileSync(root+'/tests/feedback.cjs','utf8').split('const labels')[0].replace("require('../game');","").replace("'../src/services/audio'","root+'/src/services/audio'")
const [variant,n,policy,pause,start]=process.argv.slice(2)
const allowed=new Set('a b c d e f g h j k l m n o p q r s t u v w x y low high inset control weight throw pace pull rescue short grace long'.split(' '))
if(!variant || variant.split('+').some(x=>!allowed.has(x)) ||
 !['plan','expert','mixed','random','heavy','match','noisy'].includes(policy) ||
 ![n,pause,start].every(x=>Number.isSafeInteger(+x)&&+x>0))throw Error('参数不符合脚本顶部的示例')
const profile=variant.split('+')
const screenMock=mock.replace('windowHeight:690',profile.includes('low')?'windowHeight:630':profile.includes('high')?'windowHeight:750':profile.includes('inset')?'windowHeight:690,statusBarHeight:42,safeArea:{top:42,bottom:670}':'windowHeight:690')
const run=new Function('require','root','mod','source',screenMock+`
boot()
mod._compile(source,mod.filename)
let s,warning,savedAlarm
require(root+'/src/render/render').draw=v=>{
 if(v.alarm>=60)warning=true
 if(s?.alarm>=60 && !v.alarm && !v.dead)savedAlarm++
 s=v
}
const C=require(root+'/src/core/config')
const sizes={
 r:[22,27,33,40,50,63,78,96,116],
 s:[22,27,33,40,51,64,79,96,114],
 t:[22,27,33,40,50,62,77,97,116],
 u:[22,27,33,40,49,61,76,98,118],
 v:[22,27,33,40,50,63,78,97,118],
 w:[22,27,33,40,51,64,80,97,117],
 x:[22,27,33,40,51,64,79,98,119],
 y:[22,27,33,40,51,65,81,99,116],
 j:[22,27,33,40,51,63,78,95,114],
 k:[22,27,33,40,51,64,79,96,116],
 l:[22,27,33,40,52,65,81,98,118],
 m:[22,27,33,40,52,66,82,100,120],
 n:[22,27,33,40,50,62,79,101,124],
 o:[22,27,33,40,50,62,81,104,130],
 p:[22,27,33,40,49,60,76,102,134],
 q:[22,27,33,40,49,60,77,107,140],
 a:[22,27,33,40,50,62,76,92,110],
 b:[22,27,33,40,53,68,85,104,125],
 c:[22,27,33,42,55,72,92,115,135],
 d:[22,27,33,44,59,78,100,124,145],
 e:[22,27,34,45,62,84,108,132,148],
 f:[22,28,36,48,64,88,116,140,150],
 g:[22,27,33,40,54,75,102,130,148],
 h:[22,27,33,40,55,77,108,146,150]
}
for(const key of process.argv[2].split('+'))if(sizes[key])C.RECIPES[0].r=[0,...sizes[key]]
const R=k=>C.RECIPES[0].r[Math.min(9,k)]
function choose(mode,rand){
 if(mode==='random')return [22+rand()*276,false]
 let best=-Infinity,choice
 for(let x=R(s.k);x<=320-R(s.k);x+=5){
   let y=Math.max(C.VIEW_H+10,700),hit
   for(const b of s.balls){
     const dx=x-b.position.x,r=R(s.k)+R(b.k)
     if(Math.abs(dx)>=r)continue
     const h=b.position.y-Math.sqrt(r*r-dx*dx)
     if(h<y){y=h;hit=b}
   }
   const match=hit?.k===s.k
   const value=mode==='expert'&&match?
   s.balls.reduce((n,b)=>n+(b.k===s.k+1?Math.max(0,140-Math.hypot(b.position.x-x,b.position.y-y)):0),0):0
   if(mode==='plan'){
     // 只看当前局面和预告球，优先消除高处同级球，兼顾下一级连锁及下一投落点。
     const near=(k,cx,cy)=>s.balls.reduce((n,b)=>n+(b.k===k?Math.max(0,155-Math.hypot(b.position.x-cx,b.position.y-cy)):0),0)
     const link=match?near(s.k+1,hit.position.x,hit.position.y):near(s.k,x,y)
     const aim=match?Math.abs(x-hit.position.x):0
     const score=match?2000+link-aim*2-y*.28:y+link*.4+(s.nextK===s.k?0:Math.abs(x-160)*.12)
     if(score>best){best=score;choice=[x,!match && (s.alarm>0 || y<355 || (link<40 && s.nextK!==s.k))]}
     continue
   }
   const score=match?value+2000-Math.abs(x-hit.position.x)-y*.02:y
   if(score>best){best=score;choice=[x,mode==='heavy'||((mode==='mixed'||mode==='expert')&&!match)]}
 }
 return choice
}
function rng(seed){return ()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)}
const [group,count,strategy,delay,first]=process.argv.slice(2)
for(let i=+first;i<+first+(+count);i++){
 const mode=strategy==='noisy'?'mixed':strategy
 Math.random=rng(i*7919);const rand=rng(i*131+888)
 now=0;s=null;warning=false;savedAlarm=0
 mod.exports.start(group);wait()
 let heavy=0
 while(!s.dead&&!s.opening&&now<310000){
   if(!s.canAim){wait();continue}
   const [target,power]=choose(mode,rand)
   const x=target+(strategy==='noisy'?(rand()-.5)*36:0)
   touch('Start',x,350)
   for(let j=0;j<(power?C.P.charge+1:5)&&!s.dead&&!s.opening;j++)wait()
   if(s.dead||s.opening)break
   touch('End',x,350);if(power)heavy++
   for(let j=0;j<+delay&&!s.dead&&!s.opening;j++)wait()
 }
 if(!s.dead&&!s.opening)throw Error('时间异常')
 console.log([group,strategy,delay,i,s.energy,s.shots,s.best,s.opening?'win':s.remainingSeconds?'overflow':'timeout',heavy,now,+warning,savedAlarm,mod.exports.triples()].join(','))
}
`)
const code=fs.readFileSync(file,'utf8')
 .replaceAll(/stage\.experiment==='(\w+)'/g,"flags.has('$1')")
 .replace('stages.shockScale(stage.experiment,u.k)',"stages.shockScale(flags.has('weight')?'weight':flags.has('throw')?'throw':'control',u.k)")
 .replace('(rescue?180:OVERFLOW_TICKS)',"(flags.has('grace')?180:flags.has('short')?120:rescue?180:OVERFLOW_TICKS)")
 .replace('v.depth = chain;', 'v.depth = chain;if(chain===3)triples++;')
run(require,root,mod,"let flags=new Set(),triples=0;\n"+code+`
module.exports.triples=()=>triples
module.exports.start=group=>{
 flags=new Set(group.split('+'));triples=0;acc=prev=0;
 stage=stages.labs[0];longCharge=flags.has('long');play(true)
}`)
