import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import * as T from 'three'
import {fitDeckhouses} from './deckhouse.js'

const read=s=>readFileSync(new URL('../public/boatdeck/'+s,import.meta.url))
const ctx={id:'boatdeck',group:new T.Group(),solid:[],col:[],glow:[],patch:m=>m,
  J:JSON.parse(read('room.json')),tex:()=>null,navbuf:Uint8Array.from(read('nav.bin')).buffer}
await fitDeckhouses(ctx)
const ft=.3048
for(const [room,sign] of [[9003,1],[9004,-1]])test('two recessed whistle controls above the rail in wing cab '+room,()=>{
  const controls=ctx.solid.filter(o=>o.userData.deckhouse===room)
  assert.ok(controls.length>1,'missing controls')
  assert.ok(controls.every(o=>ctx.col.includes(o)&&o.material.isMeshStandardMaterial))
  const bounds=new T.Box3()
  for(const o of controls)bounds.expandByObject(o)
  assert.ok(Math.max(Math.abs(bounds.min.x),Math.abs(bounds.max.x))/ft<42.43,'in front of the window')
  assert.ok(bounds.min.y/ft>4.3 && bounds.max.y/ft<5.3,'clear of the teak shelf')
  assert.ok(Math.abs(-bounds.min.z/ft-115.10)<.02 && -bounds.max.z/ft>114.8,'controls fixed to the forward wall')
  for(const x of [40.88,41.59]){
    const ray=(dx,dz)=>new T.Raycaster(new T.Vector3(x*sign+dx,4.68+dz,-113).multiplyScalar(ft),
      new T.Vector3(0,0,-1),0,2.1*ft).intersectObjects(controls,false)[0]
    const centre=ray(0,0), inset=ray(.11,0), rim=ray(.178,0)
    assert.ok(centre&&rim&&inset && centre.distance<rim.distance && rim.distance<inset.distance)
    assert.ok(centre.object.material.metalness>.5 && rim.object.material.metalness>.5)
    assert.ok(ray(0,.295),'projecting lever')
  }
})
