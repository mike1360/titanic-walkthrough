import {test} from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync, existsSync} from 'node:fs'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'
import {outfit} from './outfit.js'
import {Group} from 'three'
const loadJSON = url => JSON.parse(readFileSync(new URL(url,import.meta.url)))
const plan = loadJSON('./outfit-plan.json')
// The ordinary-deck audit found 114 spaces with no contents and 11 missing a primary fixture.
// Pin the actual room numbers independently of the dressing plan and the model exporter.
const audited = {
  A1:[40,41,42,43,44,52,53,54,55,56], A2:[4,13,16],
  B1:[19,45,54,55,56,58,59,60], B2:[8,17],
  C1:[18], C2:[71,72,73,74,75,76,77,78,79,80], C3:[102,106,108], C4:[58],
  D2:[12,13,14,15,21,22,23,24], D3:[7,9,23,27,28,29,42], D4:[62,63,64,65,66,67,68,69,70],
  E1:[27], E2:[4,25,26,27,33], E3:[6,22], E4:[3], E5:[30,31,41], E6:[39,41,54,55,75,76], E7:[33],
  F1:[29,49,59], F2:[42,46,49,50,51,53,54,55,56,58], F3:[5,7,8,9], F4:[33,34],
  F5:[43,47,48,49,50,51,52,70,71,73,74,76,77], F6:[42,43,44,67,68], G3:[8,24,28,29], G4:[52], O2:[4,14]
}
test('all 125 audited rooms have fixtures with room-specific evidence',()=>{
  const rooms = Object.entries(audited).flatMap(([id,keys])=>keys.map(i=>plan['deck'+id]?.find(q=>q.room_id===i)))
  assert.equal(rooms.filter(q=>q?.placements?.length).length,125)
  for(const q of rooms) {
    assert.ok(q.evidence && q.source && q.confidence)
    for(const p of q.placements) {
      assert.equal(p.pose.length,4)
      assert.ok(p.pose.every(Number.isFinite) && p.size.every(x=>x>0))
    }
  }
  const has=(id,key,re)=>plan['deck'+id].find(q=>q.room_id===key).placements.some(p=>re.test(p.model))
  for(const [s,i] of [['E1',27],['E2',25],['E6',39],['E6',41],['E6',75],['E6',76],['F4',33],['F5',43]])assert.ok(has(s,i,/bath/))
  for(const [s,i] of [['A2',13],['A2',16],['C4',58],['D3',29]])assert.ok(has(s,i,/wc/))
  assert.ok(has('E5',41,/bunk/))
  assert.ok(has('G3',29,/oil/))
  assert.ok(has('F3',5,/sirocco/))
  assert.equal(plan.deckD3.find(q=>q.room_id===7).placements.filter(p=>p.model==='dynamo').length,2)
})
test('all three safes and 22 insulated doors are accounted for once',()=>{
  const replacements=Object.entries(plan).flatMap(([s,rows])=>rows.flatMap(q=>q.replacements.map(p=>[s,p.model,p.index])))
  assert.equal(new Set(replacements.map(row=>row.join(':'))).size,25)
  assert.equal(replacements.filter(q=>q[1]==='safe').length,3)
  assert.equal(replacements.filter(q=>q[1]==='door_cold').length,22)
})
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
const model=async file=>{
  const data=readFileSync(new URL('../public/'+file,import.meta.url))
  return loader.parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
}
test('decoded GLBs supply the lamp-lit instance templates, original door pivots and walking solids',async()=>{
  assert.equal(Object.keys(plan).length,Object.keys(audited).length)
  for(const [s,rows] of Object.entries(plan)) {
    const full=existsSync(new URL('../public/'+s+'/room.json',import.meta.url))
    const J=full?loadJSON('../public/'+s+'/room.json'):{inst:{},mats:{}}
    const swing=JSON.stringify([J.swing,J.inst.door_cold,J.inst.safe])
    const g={scene:new Group()}
    await outfit(s,J,g,{model})
    const shapes=new Set()
    let solids=0
    g.scene.traverse(o=>{
      if(!o.isMesh)return
      const geo=o.geometry
      assert.ok(geo.index && geo.index.count>=3 && geo.index.count%3===0)
      if(o.material.name.startsWith('c_')){solids+=geo.index.count/36;return}
      const name=o.name.match(/^I_(.+?)__/)[1]
      shapes.add(name)
      const mat=J.mats[o.material.name.slice(2)]
      assert.ok(mat,s+' missing '+o.material.name)
      if(full)for(const file of [mat.tex,mat.nrm].filter(Boolean))assert.ok(existsSync(new URL('../public/tex/'+file,import.meta.url)),file)
      for(const a of ['normal','position','uv','color'])assert.ok(geo.attributes[a]?.count>0,s+' missing '+a+' in '+name)
    })
    assert.equal(JSON.stringify([J.swing,J.inst.door_cold,J.inst.safe]),swing)
    let expected=0
    for(const q of rows) {
      for(const p of q.replacements)assert.ok(shapes.has(p.model),s+' '+p.model)
      for(const p of q.placements) {
        const name='of_'+p.model
        assert.ok(shapes.has(name),s+' '+name)
        assert.ok(J.inst[name].some(v=>v[7]===q.room_id && p.pose.every((x,i)=>x===v[i])))
        if(p.solid)expected++
      }
    }
    assert.equal(solids,expected,s+' furniture colliders')
  }
})
test('the cold store shelf carries food, with no chinaware, soap, starch or candles',async()=>{
  const scene=(await model('outfit/deckD3.glb')).scene
  const found=[]
  scene.traverse(o=>{
    if(!o.isMesh||!o.name.startsWith('I_of_cold_shelf__')||!o.material.name.endsWith('fc_goods'))return
    const {index,attributes:{uv}}=o.geometry
    for(let i=0;i<index.count;i+=3) {
      const ids=[0,1,2].map(j=>index.getX(i+j))
      const u=ids.reduce((a,j)=>a+uv.getX(j),0)/3,v=ids.reduce((a,j)=>a+uv.getY(j),0)/3
      // Tile layout from blender/tex_fc.py. UV origin is the top left of the JPEG.
      const tile=v<.5625?Math.floor(v/.1875)*4+Math.floor(u*4):12+Math.floor((v-.5625)/.09375)*8+Math.floor(u*8)
      found.push(tile)
    }
  })
  assert.ok(found.length>12)
  const dryGoods=[6,8,26,27]
  assert.deepEqual([...new Set(found.filter(n=>dryGoods.includes(n)))],[])
})

test('single-door service rooms and bar lobbies have working fittings even when coded as passages',()=>{
 const ids=['A1','A2','B1','B2','C4']
 const bare=[]
 for(const s of ids){
   const j=JSON.parse(readFileSync(new URL('../public/deck'+s+'/room.json',import.meta.url),'utf8'))
   for(const q of j.rooms.filter(q=>q.k==='F-SERVICE'||q.k==='LOBBY')){
     const exits=j.doors.filter(d=>d.a===q.r||d.b===q.r).length+j.portals.filter(d=>d.r===q.r).length
     if(exits<=1&&!plan['deck'+s]?.some(row=>row.room_id===q.r&&row.placements.length))bare.push(s+'/'+q.r)
   }
 }
 assert.deepEqual(bare,[])
})
