// Runs in Node against the release tree. Reuse its locked GLTF decoder.
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs'
import { resolve, join } from 'node:path'
import { pathToFileURL } from 'node:url'
import { createRequire } from 'node:module'
const root = resolve(process.argv[2] || '.'), web = join(root,'web'), assets=join(web,'public')
const fromWeb = createRequire(join(web,'package.json'))
const library = async name => import(pathToFileURL(fromWeb.resolve(name)))
const THREE = await import(pathToFileURL(join(web,"node_modules/three/build/three.module.js")))
const {GLTFLoader} = await library('three/examples/jsm/loaders/GLTFLoader.js')
const {MeshoptDecoder} = await library('three/examples/jsm/libs/meshopt_decoder.module.js')
const loader = new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
const json = name => JSON.parse(readFileSync(join(assets,name)))
const plan=json('plan.json'), portals=json('portals.json')
const registry=readFileSync(join(web,'src/spaces.js'),'utf8')
const directory=join(web,'src/rooms')
const urls = readdirSync(directory).filter(s=>s.endsWith('.js')).sort().map(f=>pathToFileURL(join(directory,f)).href)
const source = registry.replace('./things.js', pathToFileURL(join(web,'src/things.js')).href)
 .replace(/import\.meta\.glob\([^)]+\)/, '(await Promise.all('+JSON.stringify(urls)+'.map(u=>import(u))))')
const {SPACES}=await import('data:text/javascript;base64,'+Buffer.from(source).toString('base64'))
const named = SPACES.filter(s=>!s.id.startsWith('deck') && Object.hasOwn(portals,s.id))
const active = new Set(named.map(s=>s.id))
const missing=Object.keys(portals).filter(id=>!id.startsWith('deck')&&!active.has(id))
// Same feet, axes, deck heights, delta coding and polygon holes as web/src/plan.js.
function ring(data) {
  const pairs=[]; let x=0,y=0
  for(let i=0; i<data.length; i+=2) pairs.push([(x+=data[i+1])/10,(y+=data[i])/10])
  return pairs
}
function inside(x,y,ring) {
  let b=false
  for(let i=0, j=ring.length-1;i<ring.length;j=i++) {
    const p=ring[i],q=ring[j]
    if((p[1]>y)!=(q[1]>y) && x<(q[0]-p[0])*(y-p[1])/(q[1]-p[1])+p[0]) b=!b
  }
  return b
}
const areas=[]
for(const [i,d] of plan.decks.entries()) for(const r of d.rooms) {
  const type = plan.kinds[r.k], polygon=ring(r.p), holes=(r.h||[]).map(ring)
  const xs=polygon.map(p=>p[0]),ys=polygon.map(p=>p[1])
  const bbox=[Math.min(...xs),Math.min(...ys),Math.max(...xs),Math.max(...ys)]
  const assigned=active.has(r.a)
  if(!assigned && r.z) continue
  const contains = (x,y,z) => z>=-d.z-.2 && z<-(plan.decks[i-1]?.z?? -10)-.2
      && x>=bbox[0] && x<=bbox[2] && y>=bbox[1] && y<=bbox[3]
      && inside(x,y,polygon)&&!holes.some(h=>inside(x,y,h))
  areas.push({space:assigned?r.a:'',deck:d.id,room_id:r.i,name:r.n||type[3],kind:type[0],category:r.c||type[1],bbox,section:r.z||'',contains,placed:{},fixed:{},markers:[]})
}
const spaces=[]
const plus=(obj,key,n=1)=>{obj[key]=(obj[key]||0)+n}
for(const def of named) {
  const id=def.id, room = json(id+'/room.json')
  const origin = def.org || plan.org[id] || [0,0,0]
  const ang=(origin[3]??plan.org[id]?.[3]??0)*Math.PI/180
  const c=Math.cos(ang),s=Math.sin(ang)
  // Test every active scene against unassigned candidate rooms and route labels.
  // Structural-only unassigned polygons are counted, without geometry sampling.
  const features = new Set(['F-PROM','PROMB','CRANE','TANKROOM','LOCKER','ASHEJECTOR','COALBUNKER',
    'STAIRWELL','SPIRAL','OFFMESS','OFFPANTRY','DECKCHAIRS','GALLEYSTORE','STORE','CARGO','DOME','FAN','FANTANK'])
  const rows=areas.filter(a=>a.space===id || (!a.space && features.has(a.kind)))
  rows.forEach(row=>row.sampled=true)
  function hit(r) {
    if(!r.space) (r.nearby??={})[id]=1
  }
  const pos=(x,y,z,cb)=>{
    const a=origin[0]+c*x-s*y,b=origin[1]+s*x+c*y,h=origin[2]+z
    for(const row of rows) if(row.contains(a,b,h)) {hit(row);cb(row)}
  }
  for(const t of def.things||[]) if(t.at) pos(...t.at.slice(0,3), r=>r.markers.push(t.name))
  const needed=new Set(['room.json','room.glb','nav.bin'])
  const file=readFileSync(join(assets,id,'room.glb'))
  const {scene}=await loader.parseAsync(file.buffer.slice(file.byteOffset,file.byteOffset+file.length),'')
  scene.updateMatrixWorld(true)
  const instances={},fixed={},missing=[]
  const prototypes = new Map()
  const point=new THREE.Vector3()
  let meshes=0
  const matset=new Set()
  scene.traverse(o=>{
    if(!o.isMesh || !o.geometry?.attributes.position?.count || o.material.name.startsWith('c_')) return
    const name=o.material.name.replace(/^[met]_/,'').replace(/\.\d+$/,'')
    if (o.material.name.startsWith('m_')) needed.add('lm.jpg')
    meshes++
    matset.add(name)
    const m = o.name.match(/^I_(.+?)(_?~|_far)?__/) || (o.parent?.name||'').match(/^I_(.+?)(_?~|_far)?__/)
    if(m) {
      if(m[2])return
      if(!prototypes.has(m[1])) prototypes.set(m[1],new THREE.Box3())
      o.geometry.computeBoundingBox()
      prototypes.get(m[1]).union(o.geometry.boundingBox.clone().applyMatrix4(o.matrixWorld))
      return
    }
    const a=o.geometry.attributes.position
    plus(fixed,name,a.count)
    for(let i=0;i<a.count;i++) {
      point.fromBufferAttribute(a,i).applyMatrix4(o.matrixWorld)
      pos(point.x/.3048,-point.z/.3048,point.y/.3048,r=>plus(r.fixed,name))
    }
  })
  for(const [key,positions] of Object.entries(room.inst || {})) {
    const bounds=prototypes.get(key)
    if(!bounds) {missing.push('model '+key);continue}
    const mid=bounds.getCenter(new THREE.Vector3()).divideScalar(.3048)
    instances[key]=positions.length
    for(const [x,y,z,deg] of positions) {
      const a=deg*Math.PI/180,co=Math.cos(a),si=Math.sin(a)
      pos(x+co*mid.x+si*mid.z,y+si*mid.x-co*mid.z,z+mid.y,r=>plus(r.placed,key))
    }
  }
  for(const key of matset) if (!room.mats[key]) missing.push('material '+key)
  for(const key of matset) for(const prop of ['tex','nrm']) {
    const path=room.mats[key]?.[prop]
    if(path)needed.add('../tex/'+path)
  }
  room.probes.forEach((_,i)=>needed.add('env'+i+(room.envs?'.jpg':'.hdr')))
  for(const path of needed) if(!existsSync(join(assets,id,path))||!statSync(join(assets,id,path)).size) missing.push(path)
  spaces.push({space:id,name:def.name,where:def.where,origin,deck:plan.decks[def.deck]?.id,meshes,bytes:file.length,instances,fixed,missing,markers:def.things?.length||0,portals:portals[id].length,files:needed.size})
}
console.log(JSON.stringify({spaces,areas,missing,planCount:plan.decks.reduce((n,d)=>n+d.rooms.length,0)}))
