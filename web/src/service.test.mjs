import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync,existsSync} from 'node:fs'
const pub=name=>new URL('../public/'+name,import.meta.url)
const file=pub('deckC5/room.json')
const data=path=>JSON.parse(readFileSync(path,'utf8'))
const app=new URL('./accommodation.json',import.meta.url)
const fit=existsSync(app)?data(app):{}
const importService=()=>import('./service.js').catch(e=>{if(e.code==='ERR_MODULE_NOT_FOUND')return {};throw e})
test('each well deck store has a matching route out and back', {skip:!existsSync(file)}, async()=>{
  const {stores=[]}=await importService()
  const j=data(file)
  const ids=j.rooms.filter(r=>r.k==='DKSTORE').map(r=>r.r)
  assert.deepEqual(stores.map(q=>q.room),ids)
  for(const q of stores){
    assert.equal(q.inbound.to,'deckC5')
    assert.equal(q.outbound.to,'boatdeck')
    assert.equal(q.outbound.room,q.room)
    assert.deepEqual(q.inbound.arrive.slice(0,3),q.outbound.from)
    assert.equal(q.outbound.arrive[2],-27.5)
  }
})
test('the traced E layouts carry their printed bunk and sofa, even if a generic class code suggests four', {skip:!existsSync(file)}, ()=>{
  const rooms=Object.values(fit).flat().filter(q=>q.basis==='DEC11')
  assert.equal(rooms.length,36)
  for(const {id,r} of rooms){
    const j=data(pub(id+'/room.json'))
    const names=Object.entries(j.inst).filter(([,v])=>v.some(p=>p[7]===r)).map(([n])=>n)
    assert.ok(names.some(n=>n.startsWith('bunk_')))
    assert.ok(names.some(n=>n.startsWith('sofa_')))
  }
})
test('all 18 crowded crew and third-class layouts have a fitted berth review', {skip:!existsSync(file)}, ()=>{
  const rooms=Object.values(fit).flat().filter(q=>q.basis==='fitted')
  assert.equal(rooms.length,18)
  for(const {id,r,items,expected} of rooms){
    const j=data(pub(id+'/room.json'))
    assert.ok(j.rooms.some(room=>room.r===r))
    assert.equal(items.filter(([n])=>/^bunk/.test(n)).length*2 + items.filter(([n])=>n==='bed_mah').length, expected, id+' '+r)
    for(const [n,x,y,angle,l,d] of items){
      assert.ok(j.inst[n],id+' '+n)
      assert.ok(l>=.85 && d>=.77 && [x,y,angle].every(Number.isFinite))
    }
  }
})
test('every change to a bed or cabinet changes the walking solids with it',{skip:!existsSync(file)},async()=>{
  const {applyLayouts}=await importService()
  for(const [id,plans] of Object.entries(fit)){
    if(!plans.some(q=>q.items))continue
    const j=applyLayouts(id,data(pub(id+'/room.json')))
    const expected=plans.flatMap(q=>q.items||[]).filter(([n])=>n!=='hooks_t')
    assert.equal(j.newSolids?.length,expected.length,id)
    for(const [n,x,y] of expected)assert.ok(j.newSolids.some(({at})=>at[0]===x&&at[1]===y),n+' '+x)
  }
})
test('escape ladder flights get iron hardware and the E hanging rail is reachable from its opening',{skip:!existsSync(file)},async()=>{
 const {applyLayouts}=await importService()
 const iron=applyLayouts('deckF5',data(pub('deckF5/room.json'))).mats.dk_box
 assert.equal(iron.k,'iron')
 assert.ok(iron.metal>.3)
 const j=applyLayouts('deckE1',data(pub('deckE1/room.json')))
 assert.ok(Math.abs(j.inst.hookrail_c.find(p=>p[7]===30)[1]-130.78)<.2)
})
