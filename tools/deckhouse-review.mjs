// Run against the Vite server so the test can inspect real walkable surfaces.
import {createRequire} from 'node:module'
import assert from 'node:assert/strict'
const require=createRequire(new URL('./t/hall.mjs',import.meta.url))
const P=require('puppeteer-core')
const browser=await P.launch({headless:true,executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',args:['--use-angle=metal'],protocolTimeout:140000})
try{
 const page=await browser.newPage()
 const errors=[], failed=[]
 page.on('pageerror',e=>{errors.push(e.message);console.log('Caught',e.message)})
 page.on('console',m=>{if(m.type()==='error'){console.log(m.text().slice(0,680));errors.push(m.text())}})
 await page.setViewport({width:1260,height:782})
 await page.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 await page.goto('http://localhost:'+(process.argv[2]||5402)+'/?check#boatdeck')
 await page.waitForFunction(()=>document.querySelector('#enter')&&!document.querySelector('#enter').disabled,{timeout:90000})
 await page.click('#enter')
 await page.waitForSelector('#intro',{hidden:true})
 const result=await page.evaluate(async()=>{
   const {deckhouseSpawns,deckhouseHost,deckhouseDoors}=await import('/src/deckhouse.js')
   return Object.entries(deckhouseHost).map(([k,id])=>[+k,id,deckhouseSpawns[k],deckhouseDoors[k]])
 })
 for(const [i,id,spawn,door] of result.sort((a,b)=>a[1].localeCompare(b[1]))){
   if(process.env.ONLY && !process.env.ONLY.split(',').includes(String(i)))continue
   const data=await page.evaluate(async({id,spawn,door,i})=>{
     const game=window.__gs
     await game.enter(id,spawn)
     if([77,80,84].includes(i)){
       const next=await game.load('deckA2')
       game.join.ways(game.sp)
       game.join.ways(next)
       for(let t=0;t<18;t++)await new Promise(requestAnimationFrame)
     }
     const body=await import('/src/body.js')
     return body.asIn(game.sp,()=>{
     const [x,y,z,s]=door
     const [u,v]=({W:[-1,0],E:[1,0],S:[0,-1],N:[0,1]})[s]
     const from=i===77?{x:26.5,y:-167.2,z}:{x:x+u*1.35,y:y+v*1.35,z}
     const [xx,yy,zz]=spawn,at=game.me
     const d=Math.hypot(xx-at.x,yy-at.y,zz-at.z)
     const path=game.nav.route(from,xx,yy,zz)
     const out={...from},back={...from}
     const fits=game.fits(xx,yy,zz),start=game.fits(from.x,from.y,from.z)
     const forward=body.walk(out,-u*2.85,-v*2.85+(i===77?1.66:0)),reverse=body.walk(out,u*2.85,v*2.85-(i===77?1.66:0))
     let routeError=100
     if(path){ for(const q of path) body.walk(back,q.x-back.x,q.y-back.y)
       routeError=Math.hypot(back.x-xx,back.y-yy,back.z-zz) }
     const ray=new game.Ray(game.v3(from.x,from.y,z+3),game.v3(-u,-v,0).normalize(),0,1.3)
     const hit=ray.intersectObjects(game.sp.solid,false).slice(0,2).map(q=>[q.distance/.3048,q.object.userData.mat])
     return {d,fits,start,walk:forward,back:reverse,nav:path?.length,routeError,hit,miss:path&&routeError>1?[back.x,back.y,back.z,path.map(p=>[p.x,p.y,p.z])]:null}
     })
   },{i,id,spawn,door})
   console.log(i,JSON.stringify(data,(k,v)=>typeof v==='number'?+v.toFixed(3):v))
   if(data.d>.15||!data.fits||!data.start||data.walk<2.69||data.back<2.69||!data.nav||data.routeError>1)failed.push(i)
   if(process.env.SHOTS&&(!process.env.SELECT||process.env.SELECT.split(',').includes(String(i)))){
     await page.evaluate(async()=>{for(let k=0;k<7;k++)await new Promise(requestAnimationFrame)})
     await page.screenshot({path:process.env.SHOTS+'-'+i+'.jpg',quality:95})
   }
   if([77,80,84].includes(i)){
     const report=await page.evaluate(async (i)=>{
       const g=window.__gs,m=g.me
       const pos=()=>[g.sp.id,m.x,m.y,m.z,m.air]
       const wait=(until,timeout=12000)=>new Promise(resolve=>{
         const start=performance.now()
         const frame=()=>{
           if(until())resolve(true)
           else if(performance.now()-start>timeout)resolve(false)
           else requestAnimationFrame(frame)
         }
         frame()
       })
       const ready=g.lads().map(l=>l.id)
       const points=[pos()]
       g.keys.f=1
       const down=await wait(()=>g.sp.id==='deckA2' && !g.act && m.z<.6)
       points.push(pos())
       g.keys.f=0
       if(down){
         await wait(()=>Math.abs(g.vel.f)<.07)
         m.yaw=i===84?Math.PI:0
         m.pitch=.14
         if(i===84) await new Promise(r=>setTimeout(r,900))
         g.keys.f=1
         await wait(()=>g.sp.id==='boatdeck'&&!g.act&&m.z>-.18)
         g.keys.f=0
         points.push(pos())
       }
       return {ready,points}
     },i)
     console.log('Flight',i,JSON.stringify(report))
     if(report.points[2]?.[0]!=='boatdeck') failed.push('flight '+i)
   }

 }
 if(!process.env.ONLY||process.env.ONLY==='landings'){
   for(const [id,flight] of [['deckA2','fl_gal_boat'],['deckB3','fl_gal_a'],['deckC4','fl_gal_b'],['deckD3','fl_gal_c']]){
     const result=await page.evaluate(async ([id,flight])=>{
       const g=window.__gs, target=[-8.23,-278,.03,Math.PI,0]
       const scene=await g.load(id)
       if(id==='deckC4'||id==='deckA2'){
         await g.enter(id,target)
         return [g.sp.id,g.fits(...target.slice(0,3)),g.me.x,g.me.y,g.me.z]
       }
       return scene.J.climbs.find(q=>q.id===flight).p.at(-1)
     },[id,flight])
     console.log('Landing',id,result)
     if(id==='deckC4'||id==='deckA2'){
       if(result[0]!==id||!result[1]||Math.hypot(result[2]+8.23,result[3]+278,result[4]-.03)>.18)failed.push(id)
     }else if(result[0]<-9.5||result[1]>-275.9)failed.push(id)
   }
   if(!process.env.ONLY)for(const n of [2,3,4,5,6]){
     const count=await page.evaluate(async id=>{
       const g=window.__gs
       await g.enter(id)
       return g.sp.id===id?g.sp.solid.filter(o=>o.userData.ashOutlet).length:0
     },'boiler'+n)
     console.log('Boiler',n,'outlet meshes',count)
     if(!count) failed.push('boiler'+n)
   }
 }
 console.log('Room failures',failed)
 assert.deepEqual(errors,[])
 assert.deepEqual(failed,[])
}finally{await browser.close()}
