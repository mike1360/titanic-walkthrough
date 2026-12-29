import P from 'puppeteer-core'
import {createServer} from '../../web/node_modules/vite/dist/node/index.js'
import {fileURLToPath} from 'node:url'
const server=await createServer({root:fileURLToPath(new URL('../../web/',import.meta.url)),server:{host:'127.0.0.1',port:5567,strictPort:true}})
await server.listen()
const b=await P.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal'],protocolTimeout:240000})
try{
 const p=await b.newPage()
 p.on('pageerror',e=>console.error(e.message))
 await p.goto('http://127.0.0.1:5567/?visit#recep')
 await p.waitForFunction(()=>window.__gs?.ready&&__gs.sp?.id==='recep',{timeout:75000})
 const ids=await p.evaluate(async()=>{
   const g=__gs
   Object.assign(g.me,{x:5.4,y:-25.4,z:0,yaw:.24,pitch:.055})
   return Object.keys(await (await fetch('/portals.json')).json())
 })
 await p.waitForFunction(()=>['stairs2','dlobby'].every(id=>__gs.sp.ways.some((w,i)=>w.id===id&&__gs.sp.plugs[i]&&!__gs.sp.plugs[i].visible)),{timeout:90000})
 console.log('D Deck camera cleared in walk mode')
 let total=0,fail=0,unknown=0
 for(const id of ids){
   const report=await p.evaluate(async id=>{
     const {rush}=await import('/src/kit.js'),{load,trim}=await import('/src/world.js'),{ways}=__gs.join
     rush(1)
     try{
       trim(3,new Set([id]))
       const s=await load(id),list=ways(s),rows=[]
       const original=list.map((w,i)=>({w,i})).filter(({w})=>!w.made&&['well','open'].includes(w.k))
       for(const target of new Set(original.map(({w})=>w.id))){
         if(target){trim(3,new Set([id,target]));await load(target)}
         const current=ways(s)
         for(const {w,i} of original.filter(q=>q.w.id===target)){
           const v=current[i],plug=s.plugs?.[i]
           rows.push([w.k,w.to,target,v.cut?'cut':!target?'unresolved':plug?.visible?'blocked':'clear',w.c])
         }
       }
       return rows
     } finally{rush(-1)}
   },id)
   total+=report.length
   const issues=report.filter(r=>!['cut','clear'].includes(r[3]))
   fail+=issues.filter(r=>r[3]==='blocked').length
   unknown+=issues.filter(r=>r[3]==='unresolved').length
   console.log(id,report.length,JSON.stringify(issues))
 }
 console.log({total,fail,unknown})
 if(fail||unknown)process.exitCode=1
}finally{await b.close();await server.close()}
