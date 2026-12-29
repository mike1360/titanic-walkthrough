import assert from 'node:assert/strict'
import test from 'node:test'
import {readFileSync,existsSync} from 'node:fs'
const file = new URL('./berths.json',import.meta.url)
const {request,place} = await import('./wayfinding.js').catch(e=>{if(e.code==='ERR_MODULE_NOT_FOUND')return {};throw e})
test('zero is a valid room, bad links never feed NaN to the camera',()=>{
 assert.deepEqual(request('#deckC1/0'),['deckC1',{room:0}])
 assert.deepEqual(request('#deckC1/-1'),['deckC1',undefined])
 assert.deepEqual(request('#deckC1/Infinity'),['deckC1',undefined])
 assert.deepEqual(request('#stairs2'),['stairs2',undefined])
})
test('a wall of fittings cannot divert a visit to the next cabin',()=>{
 const r={x0:0,x1:12,y0:0,y1:8,z:0,doors:[{x:6,y:0}]}
 const a=place(r,{inside:(_,x,y)=>x>0&&y>0&&x<12&&y<8,at:()=>r},()=>0,(x,y)=>x>9&&x<11&&y>0&&y<3)
 assert.ok(a[0]>9&&a[0]<11&&a[1]<3)
})
test('the plan index includes the stern hold on the orlop and both C stores',()=>{
 assert.ok(existsSync(file))
 const index=JSON.parse(readFileSync(file,'utf8'))
 assert.deepEqual(index['O:8'],['deckO2',0])
 assert.equal(Object.values(index).filter(([id,r])=>id==='deckC5'&&[4,5].includes(r)).length,2)
})
test('a shallow hanging locker is visible from its real door, even when half a step is too deep',()=>{
 const r={x0:.2,x1:.67,y0:1,y1:9,z:0,doors:[{x:0,y:3}]}
 const a=place(r,{inside:(_,x,y)=>x>.2&&x<.67&&y>1&&y<9,at:()=>r},()=>0,x=>x<-1)
 assert.equal(a?.threshold,true)
})
test('visitors look into a working space toward the fittings, including a bin behind the starting view',async()=>{
 const {faceWork}=await import('./wayfinding.js')
 const a=[10,10,0,0,-.1]
 assert.equal(Math.abs(faceWork(a,{x:10,y:4,z:2})[3]),Math.PI)
 assert.ok(a[4]<-.42)
})
test('the A deck bar lobby view clears the open door leaf',()=>{
 const walk=JSON.parse(readFileSync(new URL('../../tools/inventory/walk.json',import.meta.url)))
 const r=walk.deckA2.find(r=>r.r===24)
 assert.ok(r.pose[1]>-166.3&&r.pose[1]<-163)
})
