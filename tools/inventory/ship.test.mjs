import {test} from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const manifest=new URL('../../web/public/directory/index.html',import.meta.url)
const raw=fs.existsSync(manifest)?fs.readFileSync(manifest,'utf8'):''
const rows=JSON.parse(raw.match(/const data=(.+?), \$=q=>/)?.[1]||'[]')
test('all original entries retained, plus the space below the engine-room floor',()=>{
 assert.equal(rows.length,2436)
 assert.equal(rows.filter(r=>r[7]==='Deck group'&&r[11]).length,1784)
 assert.ok(rows.some(r=>r[11]==='deepEngine'))
})
test('every exception has a result or an explicit discrepancy and a visit',()=>{
 assert.equal(rows.filter(r=>r[12]).length,286)
 assert.deepEqual(rows.filter(r=>r[12]&&!r[11]),[])
 assert.ok(rows.every(r=>!['No contents detected','Missing fixture','Exterior only'].includes(r[2])))
 assert.deepEqual(rows.filter(r=>['Competing plans','Map boundary'].includes(r[2])),[])
})
test('all direct links point to actual scenes, and all new assets are listed',()=>{
 const publicDir=new URL('../../web/public/',import.meta.url)
 const ids=new Set(rows.map(r=>r[11]?.split('/')[0]).filter(Boolean))
 for(const id of ids)assert.ok(fs.existsSync(new URL(id+'/room.glb',publicDir)),id)
 for(const id of fs.readdirSync(publicDir).filter(s=>/^deep[A-Z12]/.test(s)))assert.ok(ids.has(id),id)
 assert.equal(rows.filter(r=>r[2]==='Fitted interior').length,132)
})
test('the Chrome survey saw new equipment on arrival in every refitted room',()=>{
 const walk=JSON.parse(fs.readFileSync(new URL('./walk.json',import.meta.url)))
 const plan=JSON.parse(fs.readFileSync(new URL('../../web/src/outfit-plan.json',import.meta.url)))
 const unseen=[]
 for(const [id,list] of Object.entries(plan))for(const row of list)if(row.placements.length){
   const q=walk[id].find(q=>q.r===row.room_id)
   if(!q?.models?.some(n=>n.startsWith('of_')))unseen.push(id+'/'+row.room_id)
 }
 assert.deepEqual(unseen,[])
})
test('all 822 ordinary passenger cabin groups show a bed or bunk',()=>{
 const deck=JSON.parse(fs.readFileSync(new URL('./walk.json',import.meta.url)))
 const cabins=Object.values(deck).flat().filter(q=>/^[FST]\d+$/.test(q.k))
 assert.equal(cabins.length,822)
 assert.ok(cabins.every(q=>q.visible&&q.models.some(n=>/^(bed|bunk)/.test(n))))
})

test('all nine source decisions are searchable and retain their review trail',()=>{
 const checked=rows.filter(r=>r[9])
 assert.equal(checked.length,9)
 assert.equal(checked.filter(r=>r[2]==='Passage matched').length,4)
 assert.equal(checked.filter(r=>r[2]==='Stair landing').length,4)
 assert.equal(checked.filter(r=>r[2]==='Probable locker').length,1)
 assert.ok(checked.every(r=>r[12]&&r[11]&&r[3]&&r[4]))
 assert.ok(checked.some(r=>r[11]==='stair3/p321'))
})

test('every ordinary interior has an object beyond the doors, lights or stairs',()=>{
 const walk=JSON.parse(fs.readFileSync(new URL('./walk.json',import.meta.url)))
 const groups=rows.filter(r=>r[7]==='Deck group')
 const fitted=groups.filter(r=>r[13]!=='Circulation')
 assert.equal(fitted.length,1570)
 for(const r of fitted){
  const entry=walk[r[5]].find(q=>q.r===+r[6])
  assert.ok(entry.visible && entry.models.some(n=>!/^(door|lamp|wtd_|stair_|guard_)/.test(n)),r[11])
 }
})

test('E393 is represented by fitted joinery beside the real cabin entrance',()=>{
 const plan=JSON.parse(fs.readFileSync(new URL('../../web/src/outfit-plan.json',import.meta.url)))
 const trim=plan.deckE1.find(q=>q.room_id===14)?.trim
 assert.equal(trim?.model,'stair_locker')
 const [x,y,z]=trim.pose, [w,d,h]=trim.size
 assert.ok(x+d/2<=-24.53 && x-d/2>=-24.98 && y+w/2<151.75 && y-w/2>148.56 && z>2 && z+h<8.38)
})

test('the after stair well is consistently identified across decks, the forward lift retained',()=>{
 const rear=rows.filter(r=>r[5]==='stair2a')
 assert.deepEqual(rear.filter(r=>/lift/i.test(r[1])).map(r=>r[0]),[])
 assert.deepEqual(rear.filter(r=>/Open well/.test(r[1])).map(r=>r[0]).sort(),['B','C','E','F'])
 assert.ok(rows.some(r=>r[5]==='stair2f'&&r[1]==='Second class lift'))
})
test('the remaining circulation groups and fixed fittings have specific evidence',()=>{
 const details=JSON.parse(fs.readFileSync(new URL('./circulation.json',import.meta.url)))
 const named=JSON.parse(fs.readFileSync(new URL('./named-details.json',import.meta.url)))
 const seen=new Set()
 for(const r of rows){
  const k=r[5]+'/'+r[6],ref=r[0]+':'+r[6]
  if(r[7]==='Deck group'&&details[k]){
   assert.ok((r[3]+' '+r[4]).includes(details[k].evidence),k)
   seen.add(k)
  }
  if(r[7]==='Named area'&&named[ref]){
   assert.ok(r[3].includes(named[ref].evidence),ref)
   seen.add(ref)
  }
 }
 assert.equal(seen.size,207+33)
})
test('fifteen filled bunkers lead to their own coal face and the open port bunker keeps its interior',()=>{
 const details=JSON.parse(fs.readFileSync(new URL('./named-details.json',import.meta.url)))
 const faces=rows.filter(r=>r[2]==='Coal at the chute')
 assert.equal(faces.length,15)
 for(const r of faces){
  assert.equal(r[11],r[5]+'/p'+r[6])
  assert.equal(details['T:'+r[6]].view.length,5)
 }
 assert.ok(rows.some(r=>r[0]==='T'&&r[6]==='30'&&r[11]==='deepCoalPort/p30'))
})
