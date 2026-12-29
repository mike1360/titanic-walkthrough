import assert from 'node:assert/strict'
import test from 'node:test'
import {readFileSync} from 'node:fs'
import * as THREE from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js'
import {MeshBVH,acceleratedRaycast} from 'three-mesh-bvh'
import {jobs,pack} from './heavy.js'
import {applyLayouts, refitSolids} from './service.js'

const input=ext=>readFileSync(new URL('../public/deckE5/room.'+ext,import.meta.url))
const deck=()=>applyLayouts('deckE5',JSON.parse(input('json')))

test('the engineers’ door opens inboard from the landing and keeps the F Deck connection',()=>{
  const J=deck(), d=J.doors.find(q=>q.a===63 && q.b===35)
  assert.deepEqual(d.u,[0,1])
  assert.ok(d.x>-31.335 && d.x< -30.47 && Math.abs(d.y+266.55)<.02)
  const sw=J.swing[d.sw[0]],leaf=J.inst[sw.s][sw.i]
  assert.equal(leaf[7],d.r)
  assert.ok(Math.abs(leaf[1]+sw.w/2-d.y)<.02)
  assert.equal(J.sides[sw.s].length,J.inst[sw.s].length)
  assert.deepEqual(J.portals.find(p=>p.id==='fl_engr_ef'),JSON.parse(input('json')).portals.find(p=>p.id==='fl_engr_ef'))
})

test('E5 has a continuous sill, clear inboard path and solid aft bulkhead in the actual GLB',async()=>{
  const {scene}=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(Uint8Array.from(input('glb')).buffer,'')
  refitSolids(deck(),scene,THREE)
  scene.updateMatrixWorld(true)
  const fixed=[]
  scene.traverse(o=>{
    if(!o.isMesh || /^I_/.test(o.name) || /^I_/.test(o.parent.name))return
    // Use the same room indexing and collision trees as the deck loader.
    const g=o.geometry
    if(o.material.name.startsWith('c_'))g.boundsTree=new MeshBVH(g)
    else {
      const [{tree}]=jobs.split({pos:pack(g.attributes.position),uv:pack(g.attributes.uv2),index:g.index.array})
      g.setIndex(new THREE.BufferAttribute(tree.index,1))
      g.boundsTree=MeshBVH.deserialize(tree,g,{setIndex:false})
    }
    o.raycast=acceleratedRaycast
    o.material.side=THREE.DoubleSide
    fixed.push(o)
  })
  function cast(x,y,z,dx,dy,dz,range){
    const origin=new THREE.Vector3(x,z,-y).multiplyScalar(.3048)
    return new THREE.Raycaster(origin,new THREE.Vector3(dx,dz,-dy),0,range*.3048).intersectObjects(fixed,false)[0]
  }
  for(const y of [-267.35,-266.55,-265.75]){
    for(const z of [.12,1.6,3,4.8,5.8])
      assert.ok(!cast(-33.1,y,z,1,0,0,4.5),'inboard face or handrail still blocks the visitor')
    for(let x=-33.1;x< -29;x+=.125){
      const h=cast(x,y,1,0,0,-1,1.1)
      assert.ok(h&&Math.abs(h.point.y/.3048)<.04,'floor gap at '+[x,y])
      if(x> -31.33 && x< -30.48)assert.equal(h.object.name,'dk_sill')
    }
  }
  for(const x of [-34.45,-33.1,-31.75])for(const z of [.1,3,6]){
    assert.ok(cast(x,-266.5,z,0,-1,0,1.6),'back of the stair is open')
    assert.ok(cast(x,-270,z,0,1,0,1.3),'open seam on Scotland Road')
  }
})
