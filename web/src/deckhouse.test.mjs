import test from 'node:test'
import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {deckhouseHost,deckhouseNotes,deckhouseSpawns,fitDeckhouses} from './deckhouse.js'
import * as THREE from 'three'
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js'
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js'

const expected=[10,11,13,16,21,26,35,41,43,45,47,48,57,60,73,77,80,84]
const inputs=file=>readFileSync(new URL('../public/'+file,import.meta.url))
const bytes=file=>Uint8Array.from(inputs(file)).buffer

test('Boat Deck service spaces have map stops and disclose guessed fittings',()=>{
  assert.deepEqual(Object.keys(deckhouseHost).map(Number),expected)
  for(const i of expected){
    assert.equal(deckhouseHost[i],[45,60].includes(i)?'officers':'boatdeck')
    assert.ok(deckhouseSpawns[i].length===5 && deckhouseSpawns[i].every(Number.isFinite))
    for(const field of ['source','evidence','confidence']) assert.ok(deckhouseNotes[i][field].length)
  }
})

// Verify from the same static meshes and nav files that the browser starts with.
for(const id of ['boatdeck','officers']) test(id+' has fitted interiors, collision floors and walking cells',async()=>{
  const glb=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(bytes(id+'/room.glb'),'')
  const group=glb.scene, solid=[], col=[]
  group.updateMatrixWorld(true)
  group.traverse(o=>{
    if(!o.isMesh || /(^I_)/.test(o.name) || /^I_/.test(o.parent.name)) return
    o.userData.mat=o.material.name.slice(2)
    col.push(o); if(!o.material.name.startsWith('c_')) solid.push(o)
  })
  const original=bytes(id+'/nav.bin')
  const buf=await fitDeckhouses({id,group,solid,col,navbuf:original,patch:m=>m,tex:()=>null,noshadow:[],glow:[],J:JSON.parse(inputs(id+'/room.json')),herd:[]})
  const [n,,dc]=new Int32Array(buf,0,4), a=new Int16Array(buf,16,n*4)
  assert.ok(n>new Int32Array(original,0,4)[0],'new interior nav cells')
  group.updateMatrixWorld(true)
  const ft=.3048, r=new THREE.Raycaster()
  for(const i of expected.filter(i=>deckhouseHost[i]===id)){
    const [x,y,z]=deckhouseSpawns[i]
    const objects=solid.filter(m=>m.userData.deckhouse===i)
    assert.ok(objects.length>=3,'built and equipped '+i)
    let d=Infinity
    for(let j=0;j<a.length;j+=4) d=Math.min(d,Math.hypot(a[j]*dc/100-x,a[j+1]*dc/100-y,a[j+2]/50-z))
    assert.ok(d<.84,'nav cell at '+i+' distance '+d)
    r.set(new THREE.Vector3(x*ft,(z+5.3)*ft,-y*ft),new THREE.Vector3(0,-1,0))
    const hit=r.intersectObjects(objects,false)[0]
    assert.ok(hit&&Math.abs(hit.point.y/ft-z)<.12,'unblocked floor at '+i+' measured '+hit?.point.y/ft)
  }
})
