import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import notes from './plan-review.json' with {type:'json'}
const plan=JSON.parse(readFileSync(new URL('../public/plan.json',import.meta.url)))
const {reviewDoors,netArea}=await import('./plan-review.js').catch(e=>{if(e.code==='ERR_MODULE_NOT_FOUND')return {};throw e})
test('keep the cabin door, retire the two phantom doors and turn the engineers’ opening inboard',()=>{
 const pairs={}
 for(const d of plan.decks.filter(d=>['E','F'].includes(d.id))){
  const steps=reviewDoors(d)
  for(let i=0;i<steps.length;i+=6){
    let [a,b,...q]=steps.slice(i,i+6)
    pairs[d.id+[d.rooms[a]?.i,d.rooms[b]?.i].sort((x,y)=>x-y).join('/')]=q
  }
 }
 assert.equal(pairs['E172/393'],undefined)
 assert.ok(pairs['E172/1000'])
 assert.equal(pairs['F321/1014'],undefined)
 assert.deepEqual(pairs['E380/1501'],[-2666,-309,0,24])
})
test('floor measurements exclude wells regardless of winding',()=>{
 const square=[0,0,10,0,10,10,0,10]
 assert.equal(netArea({a:100,p:square,h:[[1,1,1,3,3,3,3,1],[4,4,5,4,5,5,4,5]]}),95)
})
test('each passage links to its original groups, with a recorded view on both sides of every cut',()=>{
 const walk=JSON.parse(readFileSync(new URL('../../tools/inventory/walk.json',import.meta.url)))
 const paths=Object.values(notes).filter(n=>n.sections.length>1)
 assert.deepEqual(paths.map(n=>n.sections.length),[4,4,2,2])
 let count=0
 for(const {sections} of paths){
  const links=sections.flatMap(key=>{
   const [id,r]=key.split('/')
   const q=walk[id].find(v=>v.r===+r)
   assert.ok(q.visible&&q.here===+r)
   const {portals}=JSON.parse(readFileSync(new URL('../public/'+id+'/room.json',import.meta.url)))
   return portals.filter(p=>p.r===+r && sections.some(s=>s.startsWith(p.to+'/'))).map(p=>({...p,src:id}))
  })
  for(const p of links){
    if(links.some(q=>q.to===p.src && p.to===q.src && String(q.c)===String(p.c)))count++
  }
 }
 assert.equal(count,18)
})
test('a visitor facing down an open well waits for its stairs, even with a cold cache',async()=>{
 const {landingView}=await import('./plan-review.js')
 const well={r:46,k:'well',id:'deckF4',n:[0,0,1]}
 assert.equal(landingView(46,[{...well,r:45},{...well,n:[0,0,-1],id:'deckD'},well]),'deckF4')
 assert.equal(landingView(45,[well]),undefined)
})
test('an open passage loads the stretch straight ahead before showing the visitor the view',async()=>{
 const {passageView}=await import('./plan-review.js')
 const forward={id:'deckE3',r:45,k:'open',c:[-14.473,-109.1,0]}
 const back={...forward,id:'deckE5',c:[-25,-203,0]}
 const links=[back,{...forward,k:'door',id:'cabin'},forward]
 assert.equal(passageView(45,links,notes['E:1000'].pose),'deckE3')
 assert.equal(passageView(44,links,notes['E:1000'].pose),undefined)
 assert.equal(passageView(45,links,[-15.65,-178,0,1.57]),undefined)
})
