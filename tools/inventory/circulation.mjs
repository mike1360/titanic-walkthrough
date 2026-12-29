// Run with --write to refresh circulation.json. Without it, check the saved evidence.
// survey.mjs deliberately omits lamps. Decode the deck files themselves to check
// those fittings and the solid trim, independently of the survey's model list.
import assert from 'node:assert/strict'
import {existsSync,readFileSync,writeFileSync} from 'node:fs'
import {createRequire} from 'node:module'
import {pathToFileURL} from 'node:url'

const web=new URL('../../web/',import.meta.url)
const requireWeb=createRequire(new URL('package.json',web))
const load=path=>import(pathToFileURL(requireWeb.resolve('three/examples/jsm/'+path)))
const {GLTFLoader}=await load('loaders/GLTFLoader.js')
const {MeshoptDecoder}=await load('libs/meshopt_decoder.module.js')
const {Vector3,Matrix4}=await import(new URL('node_modules/three/build/three.module.js',web))
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
const json=file=>JSON.parse(readFileSync(file,'utf8'))
const walk=json(new URL('walk.json',import.meta.url))
const file=new URL('circulation.json',import.meta.url)
const FT=.3048
const routes=new Set(('STAIRWELL LOBBY F-CORR T-CORR S-CORR CREWCORR SCOTLANDROAD STOREPASS F-ENTRANCE F-STAIR '+
  'TB-CORR TRUNK SPIRAL HOSPITALCORR SERVEPASS LINENCORR E-CORR COLDPASS CRANESTEP STAFFSTAIR F-SERVICE T-STAIRF SPIRALFWD').split(' '))

// Compare the specific finishes from styles_first.py, furn_steer.py and
// furn_service.py. A generic wall, floor, light map or collision box is insufficient.
const finishes=[
  [['sf_wb','sf_wh'],'White mouldings and panel trim'],
  [['fs_mahlm','fs_brass','fs_pipe'],'Mahogany handrails, brass brackets and overhead services'],
  [['fc_wpinep','fc_galv'],'Pine slats and galvanised pipework'],
  [['fc_join','fc_cove'],'Painted joinery and coved skirting'],
  [['fc_join'],'Painted joinery']
]
const trim=new Set(finishes.flatMap(([materials])=>materials))
function inside(poly,x,y){
  let ok=false
  for(let i=0,j=poly.length-1;i<poly.length;j=i++){
    const [a,b]=poly[i],[c,d]=poly[j]
    if((b>y)!==(d>y)&&x<(c-a)*(y-b)/(d-b)+a)ok=!ok
  }
  return ok
}
function contains(room,p){
  const x=p.x/FT,y=-p.z/FT,z=p.y/FT
  return z>=room.z && z<=room.z+room.h && inside(room.p,x,y) && !room.holes.some(h=>inside(h,x,y))
}

// Like src/heavy.js, read the room number from TEXCOORD_2 of the first
// indexed vertex. Require a nondegenerate face whose centroid lies in that
// group's physical footprint as well. Coordinates in the GLB are Y-up.
function inspect(scene,rooms,deck){
  const a=new Vector3(),b=new Vector3(),c=new Vector3(),p=new Vector3()
  const templates=new Map()
  scene.updateMatrixWorld()
  scene.traverse(o=>{
    if(!o.isMesh || o.material.name.startsWith('c_'))return
    const mat=o.material.name.slice(2).replace(/\.\d+$/,'')
    const match=o.name.match(/^I_(.+?)(_?~|_far)?__/) || o.parent?.name.match(/^I_(.+?)(_?~|_far)?__/)
    const model=match?.[1]
    if(match ? match[2]||!/^lamp_|^stair_fl_/.test(model) : !trim.has(mat))return
    const spec=deck.mats[mat]
    assert.ok(spec,mat)
    for(const tex of [spec.tex,spec.nrm])if(tex)assert.ok(existsSync(new URL('public/tex/'+tex,web)),tex)
    const {position,uv2}=o.geometry.attributes, index=o.geometry.index?.array
    const vertex=(v,i)=>v.fromBufferAttribute(position,index?index[i]:i).applyMatrix4(o.matrixWorld)
    const sample=model && (templates.get(model)??{points:[],parts:0})
    if(model)templates.set(model,sample)
    const bulb=o.material.name.startsWith('e_') && /bulb/.test(mat)
    for(let i=0;i<(index?.length??position.count);i+=3){
      const q=!model && rooms.get(Math.floor(uv2.getX(index?index[i]:i)*2048))
      if(!q&&!model)continue
      vertex(a,i);vertex(b,i+1);vertex(c,i+2)
      p.copy(a).add(b).add(c).divideScalar(3)
      if(!(b.sub(a).cross(c.sub(a)).lengthSq()>1e-18))continue
      if(model){
        if(bulb || model.startsWith('stair_'))sample.points.push(p.clone())
        if(!bulb)sample.parts++
      }else if(contains(q.room,p))q.faces[mat]=(q.faces[mat]||0)+1
    }
  })
  // world.js stores the instance position in ship feet and rotation in degrees.
  // Test a face on the actual lamp bulb or ladder, not its origin on the wall.
  const transform=new Matrix4()
  for(const [name,placements] of Object.entries(deck.inst)){
    if(!/^lamp_|^stair_fl_/.test(name))continue
    for(const [x,y,z,angle,,,,group] of placements){
      const q=rooms.get(group)
      if(!q)continue
      const shape=templates.get(name)
      assert.ok(shape?.parts && shape.points.length,q.key+' missing template '+name)
      transform.makeRotationY(angle*Math.PI/180).setPosition(x*FT,z*FT,-y*FT)
      assert.ok(shape.points.some(v=>contains(q.room,p.copy(v).applyMatrix4(transform))),q.key+' outside '+name+' '+[x,y,z])
      if(name.startsWith('lamp_'))q.lamps++
      else q.access=name
    }
  }
}

const evidence={}
for(const [id,visits] of Object.entries(walk)){
  const dir=new URL('public/'+id+'/',web)
  const deck=json(new URL('room.json',dir))
  const rooms=new Map()
  for(const visit of visits){
    if(visit.models?.some(n=>!/^(door|stair|guard|wtd)(_|$)/.test(n)))continue
    const key=id+'/'+visit.r, room=deck.rooms.find(r=>r.r===visit.r)
    assert.ok(visit.visible&&visit.pose&&room?.k===visit.k&&routes.has(visit.k),key+' requires individual review')
    rooms.set(room.r,{room,key,faces:{},lamps:0})
  }
  if(!rooms.size)continue
  const bytes=readFileSync(new URL('room.glb',dir))
  const {scene}=await loader.parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'')
  inspect(scene,rooms,deck)
  for(const {key,room,faces,lamps,access} of rooms.values()){
    const finish=finishes.find(([materials])=>materials.every(m=>faces[m]))
    assert.ok(finish,key+' missing fitted detail')
    const [materials,label]=finish
    const triangles=materials.reduce((n,m)=>n+faces[m],0)
    let summary=label+'.'
    if(lamps)summary+=' '+lamps+(lamps===1?' lamp.':' lamps.')
    else if(room.k==='TRUNK'&&access)summary+=' Escape ladder.'
    else {
      const doors=deck.doors.filter(d=>d.a===room.r||d.b===room.r)
      assert.ok(['deckC1/16','deckC1/17'].includes(key)&&doors.length===2&&doors.every(d=>d.k==='open'),key+' unlit route')
      summary+=' Two open doorways. No separate lamp in this vestibule.'
    }
    evidence[key]={evidence:summary,lamps,triangles,materials,...(access?{access}:{})}
  }
}
const groups=Object.values(evidence)
assert.equal(groups.length,207,'Recheck the remaining circulation groups')
if(process.argv.includes('--write'))writeFileSync(file,'{\n'+Object.entries(evidence).map(([key,value])=>'  '+JSON.stringify(key)+': '+JSON.stringify(value)).join(',\n')+'\n}\n')
else assert.deepEqual(evidence,json(file),'Circulation details differ from the saved inventory')
console.log(groups.length,'circulation groups with fitted detail,',groups.filter(q=>q.lamps).length,'with lamps,',groups.reduce((s,q)=>s+q.lamps,0),'lamps in total')
