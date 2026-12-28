// 从工作台根目录运行。只在当前 Node 进程替换微信环境。
const fs=require('fs'), path=require('path'), Module=require('module')
const root=path.resolve('business-repo/crazy-goose')
const file=root+'/src/core/main.js'
const mod=new Module(file);mod.filename=file
const mock=fs.readFileSync(root+'/tests/feedback.cjs','utf8').split('const labels')[0].replace("require('../game');","").replace("'../src/services/audio'","root+'/src/services/audio'")
const run=new Function('require','root','mod','source',mock+`
boot()
mod._compile(source,mod.filename)
let s
require(root+'/src/render/render').draw=v=>s=v
const C=require(root+'/src/core/config')
const R=k=>C.RECIPES[0].r[Math.min(9,k)]
function choose(mode,rand){
 if(mode==='random')return [22+rand()*276,false]
 let best=-Infinity,choice
 for(let x=R(s.k);x<=320-R(s.k);x+=5){
   let y=700,hit
   for(const b of s.balls){
     const dx=x-b.position.x,r=R(s.k)+R(b.k)
     if(Math.abs(dx)>=r)continue
     const h=b.position.y-Math.sqrt(r*r-dx*dx)
     if(h<y){y=h;hit=b}
   }
   const match=hit?.k===s.k
   const score=match?2000-Math.abs(x-hit.position.x)-y*.02:y
   if(score>best){best=score;choice=[x,mode==='heavy'||(mode==='mixed'&&!match)]}
 }
 return choice
}
function rng(seed){return ()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)}
for(let i=1;i<=Number(process.argv[2]||12);i++){
 for(const mode of process.argv.slice(4).length?process.argv.slice(4):['random','match','mixed','heavy']){
 Math.random=rng(i);const rand=rng(i+888)
 mod.exports.start();wait()
 let at=now
 while(!s.dead&&!s.opening&&now-at<310000){
   if(!s.canAim){wait();continue}
   const [x,power]=choose(mode,rand)
   touch('Start',x,350);wait(power?C.P.charge+1:5)
   touch('End',x,350);wait()
   for(let j=0;j<(Number(process.argv[3]||60)-(power?C.P.charge+2:6))&&!s.dead&&!s.opening;j++)wait()
 }
 console.log([i,mode,s.energy,s.shots,s.best,s.opening?'win':s.remainingSeconds?'overflow':'timeout'].join(','))
}
}
`)
run(require,root,mod,fs.readFileSync(file,'utf8')+'\nmodule.exports.start=()=>{stage=stages.labs.find(l=>l.experiment===process.env.LAB)||lake;longCharge=process.env.CHARGE==="40";play(true)}')
