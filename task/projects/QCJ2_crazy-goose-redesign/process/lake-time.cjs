// 从工作台运行，参数为操作节奏、设备、局数、时限秒、起始种子。
const fs=require('fs'), path=require('path'), Module=require('module')
const root=path.resolve('business-repo/crazy-goose')
const file=root+'/src/core/main.js'
const mod=new Module(file);mod.filename=file
const mock=fs.readFileSync(root+'/tests/feedback.cjs','utf8').split('const labels')[0].replace("require('../game');","").replace("'../src/services/audio'","root+'/src/services/audio'")
const [profile='normal',device='standard',count='48',limit='360',start='401']=process.argv.slice(2)
const dims={standard:[320,690,0,0],low:[320,630,0,0],high:[320,750,0,0],inset:[390,844,91,34]}
const [w,h,top,bottom]=dims[device]
const mockScreen=mock.replace('windowWidth:320,windowHeight:690', 'windowWidth:'+w+',windowHeight:'+h+',safeArea:{top:'+top+',bottom:'+(h-bottom)+'}')
const run=new Function('require','root','mod','source','profile','device','count','limit','start',mockScreen+`
boot()
mod._compile(source,mod.filename)
let s,layout,at5
require(root+'/src/render/render').draw=(v,l)=>{s=v;layout=l;if(now>=300000&&!at5)at5=[s.energy,s.shots]}
const C=require(root+'/src/core/config')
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

for(let i=+start;i<+start+(+count);i++){
 Math.random=rng(i*7919);const rand=rng(i*131+888)
 now=0;s=null;at5=null;mod.exports.start();wait()
 let heavy=0
 function skip(n){for(let j=0;j<n&&!s.dead&&!s.opening;j++)wait()}
 while(!s.dead&&!s.opening&&now<limit*1000+500){
   if(!s.canAim){wait();continue}
   if(profile!=='base'){
     // 能再次瞄准后开始观察，后段和偶发犹豫另计。
     const base={fast:420,normal:850,slow:1450,careful:2000}[profile]
     const think=base*(.65+rand()*.7)*(s.energy>=650?1.3:1)+(rand()<.1?1200:0)
     skip(Math.round(think/17))
     if(s.dead||s.opening)break
   }
   const [target,power]=choose('mixed',rand)
   const x=layout.ox+target*layout.scale, y=layout.oy+350*layout.scale
   touch('Start',x,y)
   skip(profile==='base'?(power?32:5):(power?32:7)+Math.floor(rand()*9))
   if(s.dead||s.opening)break
   touch('End',x,y);if(power)heavy++
   skip(profile==='base'?55:1)
 }
 if(!s.dead&&!s.opening)throw Error('时间异常')
 console.log([profile,device,limit,i,s.energy,s.shots,s.best,s.opening?'win':s.remainingSeconds?'overflow':'timeout',heavy,now,...(at5||[s.energy,s.shots])].join(','))
}
`)
const code=fs.readFileSync(file,'utf8')
if(![300,360].includes(+limit))throw Error('时限参数错误')
const src=+limit===300?code:code.replace('5 * 60 * 1000','6 * 60 * 1000')
run(require,root,mod,src+'\nmodule.exports.start=()=>{acc=prev=0;stage=lake;play(true)}',profile,device,count,limit,start)
