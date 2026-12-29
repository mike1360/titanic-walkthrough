import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import * as THREE from 'three'
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'
import {applyLayouts,refitSolids} from './service.js'
import baths from './rooms/baths.js'

const asset=path=>readFileSync(new URL('../public/'+path,import.meta.url))
const original=id=>JSON.parse(asset(id+'/room.json'))
const section=()=>applyLayouts('deckF2',original('deckF2'))
const front=J=>J.portals.find(q=>q.to==='baths' && q.r===59)
const reverse=J=>J.portals.find(q=>q.to==='deckF2' && q.c[1]>60)

test('F Deck has one working leaf at the forward end of the swimming bath',()=>{
  const deck=section(), pool=applyLayouts('baths',original('baths'))
  const p=front(deck), q=reverse(pool)
  assert.equal(p.c[0],q.c[0])
  assert.equal(p.w,q.w)
  assert.ok(Math.abs(p.c[1]-q.c[1])<.05)
  const back=deck.inst.wtd_h.filter(at=>Math.abs(at[1]-p.c[1])>.1)
  assert.equal(back.length,3)
  assert.deepEqual(deck.inst.wtd_h,back,'a fixed copy of the door covers the opening')
  const leaf=pool.swing.find(s=>s.s==='wtdoor')
  const [x,y,,a]=pool.inst.wtdoor[leaf.i]
  const c=Math.cos(a*Math.PI/180)
  assert.ok(Math.abs(x+c*leaf.w/2-p.c[0])<.02)
  // doors.js slides along the negative local x axis. The whole leaf must
  // park inboard of the jamb, on the passage side of the bulkhead.
  assert.ok(x-c*leaf.sl<p.c[0]-p.w/2 && y>p.c[1]+.14)
})

test('the decoded deck collision mesh leaves the whole swimming bath doorway clear',async()=>{
  const bytes=asset('deckF2/room.glb')
  const {scene}=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
    .parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'')
  const deck=section(), p=front(deck)
  refitSolids(deck,scene,THREE)
  const {attributes:{position},index}=scene.getObjectByName('SOLID').geometry
  // Read indexed triangles in ship feet. The vertex buffer also retains
  // unused points from removed collision boxes.
  const [x,y]=p.c
  const opening=new THREE.Box3(new THREE.Vector3(x-p.w/2,.1,-y-.55),new THREE.Vector3(x+p.w/2,p.h-.1,-y))
  const tri=new THREE.Triangle()
  for(let i=0;i<index.count;i+=3){
    tri.a.fromBufferAttribute(position,index.getX(i))
    tri.b.fromBufferAttribute(position,index.getX(i+1))
    tri.c.fromBufferAttribute(position,index.getX(i+2))
    assert.ok(!opening.intersectsTriangle(tri),'solid across bath threshold at triangle '+i/3)
  }
})

test('the bath history marker points at the inferred opening',()=>{
  const marker=baths.things.find(q=>q.id==='b-wtd')
  const p=reverse(original('baths'))
  assert.equal(marker.at[0],p.c[0])
  assert.equal(marker.grade,'G')
  // doors.js keeps a leaf open while the visitor is within seven feet.
  assert.ok(p.c[1]-marker.from[1]>7,'the visitor should see the shut door at the marker')
})
