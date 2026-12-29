// WEB=web node tools/deep-build.mjs [deep1 ...]
// Deterministic offline model builder. After rebuilding, run tools/deep-browser.mjs --nav.
// Work in ship feet (starboard, forward, up) until the glTF conversion.
// Dimensions keyed to blender/plans/edits, blender/rooms/engine.py and stairs2.py.
import {createRequire} from 'node:module'
import {fileURLToPath} from 'node:url'
import {existsSync,mkdirSync,readFileSync,writeFileSync} from 'node:fs'

const web = new URL('../'+(process.env.WEB || ('web'))+'/',import.meta.url)
const {deepSpaces} = await import(new URL('src/deep.js',web))
const require = createRequire(web)
const T = await import(new URL('node_modules/three/build/three.module.js',web))
const {MeshBVH} = require('three-mesh-bvh')
const {NodeIO,Document,Logger} = require('@gltf-transform/core')
const {ALL_EXTENSIONS} = require('@gltf-transform/extensions')
const {meshopt} = require('@gltf-transform/functions')
const {MeshoptEncoder} = require('meshoptimizer')
const sharp = require('sharp')
await MeshoptEncoder.ready
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder})
const pub = fileURLToPath(new URL('public/',web))
const read = path => JSON.parse(readFileSync(path))
const mats = {...read(pub+'holds/room.json').mats,...read(pub+'engine/room.json').mats,
  verdigris:{k:'paint',col:[.052,.135,.115],rough:.44,metal:.22},
  oxblood:{k:'paint',col:[.24,.05,.022],rough:.45,metal:.14},
  gunmetal:{k:'metal',col:[.116,.132,.139],rough:.44,metal:.65},
  soot:{k:'iron',col:[.031,.025,.019],rough:.61,metal:.4},
  rope:{k:'canvas',col:[.34,.234,.132],rough:.83,metal:0},
  check:{k:'metal',col:[.3,.3,.3],rough:.49,metal:.44,tex:'en_floor.jpg',nrm:'en_floor_n.jpg',ns:.6},
  copper:{k:'metal',col:[.55,.245,.12],rough:.30,metal:.82},
  steel:{k:'metal',col:[.48,.49,.48],rough:.32,metal:.8},
  brass:{k:'glaze',col:[.64,.395,.103],rough:.32,metal:.75},
  shade:{k:'enamel',col:[.78,.754,.654],rough:.38,metal:.12}
}
const repeat = {wall:[8,8],ceilw:[4,8],hund:[3,4],deal:[1.45,4.5],deal2:[1.45,4.5],check:[2.4,2.4],canv:[2,2],tg:[5,6]}
const V = (x=0,y=0,z=0) => new T.Vector3(x,y,z)
const X = V(1), Y = V(0,1), Z = V(0,0,1), TAU = Math.PI*2
const quat = (a,b) => new T.Quaternion().setFromUnitVectors(a,b)
const rotation = (a,angle) => new T.Quaternion().setFromAxisAngle(a,angle)
const mix = (x,y,t) => x+(y-x)*t
const fast = !!process.env.FAST
let geometry, lamps, seed, manifest
const rng = () => ((seed = Math.imul(seed,1664525)+1013904223 >>> 0) / 4294967296)
const tally = (obj,n=1) => manifest[obj]=(manifest[obj]||0)+n

// Assemble a mesh per material. Keep individual facets for the wood grain and hard edges.
function add(m,g,x,y,z,q=null,scale=1) {
  if (!mats[m]) throw Error(m)
  if (q) g.applyQuaternion(q)
  const {position:p,normal:n,uv} = g.attributes
  const h = geometry[m] ??= {p:[],n:[],u:[],i:[],gain:[]}
  const base = h.p.length/3
  for(let i=0;i<p.count;i++){
    h.p.push(p.getX(i)+x,p.getY(i)+y,p.getZ(i)+z)
    h.n.push(n.getX(i),n.getY(i),n.getZ(i))
    h.u.push(uv.getX(i),uv.getY(i))
    h.gain.push(scale)
  }
  if(g.index) for(const i of g.index.array) h.i.push(base+i)
  else for(let i=0;i<p.count;i++) h.i.push(base+i)
}
function box(m,x,y,z,w,d,h,q=null,grid=2) {
  const div = v => Math.max(1,Math.ceil(v/grid))
  const g = new T.BoxGeometry(w,d,h,div(w),div(d),div(h))
  if (repeat[m]) {
    const {normal:n,position:p,uv} = g.attributes
    const [U,W] = repeat[m], a = rng(), b = rng()
    for(let i=0;i<n.count;i++){
      let u,v
      if(Math.abs(n.getZ(i))>.5) {u=p.getX(i); v=p.getY(i)}
      else if(Math.abs(n.getX(i))>.5) {u=p.getY(i); v=p.getZ(i)}
      else {u=p.getX(i); v=p.getZ(i)}
      if(m.startsWith('deal') && (w>d && w>h && Math.abs(n.getX(i))<.5 || d>w && d>h && Math.abs(n.getX(i))>.5)) [u,v]=[v,u]
      uv.setXY(i,u/U+a,v/W+b)
    }
  }
  add(m,g,x,y,z,q,m.startsWith('deal')?.78+rng()*.36:1)
}
// Trapezoidal floor or deckhead. x span changes as the shell narrows.
function plane(m,l0,r0,l1,r1,y0,y1,z,down=false) {
  const w=Math.max(r0-l0,r1-l1), d=y1-y0
  const g=new T.PlaneGeometry(w,d,Math.ceil(w*2),Math.ceil(d*2)), {position:p,uv}=g.attributes
  const [U,W] = repeat[m] || [4,4]
  for(let i=0;i<p.count;i++){
    const t=uv.getY(i), x=mix(mix(l0,l1,t),mix(r0,r1,t),uv.getX(i))
    p.setXYZ(i,x,t*d,0)
    uv.setXY(i,x/U,(y0+t*d)/W)
  }
  if(down) {
    const a=g.index.array
    for(let i=0;i<a.length;i+=3) [a[i],a[i+1]]=[a[i+1],a[i]]
    g.computeVertexNormals()
  }
  add(m,g,0,y0,z)
}
function bar(m,a,b,w,d=w,grid=3) {
  const p=V(...a), t=V(...b).sub(p), mid=p.addScaledVector(t,.5), len=t.length()
  box(m,mid.x,mid.y,mid.z,w,d,len,quat(Z,t.normalize()),grid)
}
function cyl(m,x,y,z,r,h,a=Z,n=16,top=r,open=false) {
  const g=new T.CylinderGeometry(top,r,h,n,Math.ceil(h/2),open)
  if (repeat[m]) {const [u,v]=repeat[m];const uv=g.attributes.uv; for(let i=0;i<uv.count;i++) uv.setXY(i,uv.getX(i)*TAU*r/u,uv.getY(i)*h/v)}
  add(m,g,x,y,z,quat(Y,a))
}
function rod(m,a,b,r,n=10){
  const p=V(...a), t=V(...b).sub(p), mid=p.addScaledVector(t,.5), len=t.length()
  cyl(m,mid.x,mid.y,mid.z,r,len,t.normalize(),n)
}
function ring(m,x,y,z,R,r,a=Z,n=24,b=7){
  add(m,new T.TorusGeometry(R,r,b,n),x,y,z,quat(Z,a))
}
function ball(m,x,y,z,r,w=1,h=1,n=12) {
  add(m,new T.SphereGeometry(r,n,Math.ceil(n*.65)).scale(w,1,h),x,y,z)
}
function wheel(x,y,z,r,a=Y,m='oxblood',spokes=5){
  const q=quat(Z,a)
  ring(m,x,y,z,r,.048,a,26)
  for(let i=0;i<spokes;i++){
    const t=TAU*i/spokes,b=V(r*Math.cos(t),r*Math.sin(t)).applyQuaternion(q)
    rod(m,[x,y,z],[x+b.x,y+b.y,z+b.z],.033,6)
  }
  cyl('brass',x,y,z,.137,.15,a,12)
  cyl('steel',x,y,z,.078,.202,a,6)
}
function flange(m,x,y,z,a,r,bolts=6){
  cyl(m,x,y,z,r*1.45,.178,a,18)
  cyl('soot',x,y,z,r*1.46,.027,a,18)
  const q=quat(Z,a)
  for(let i=0;i<bolts;i++){
    const t=i*TAU/bolts,p=V(r*1.215*Math.cos(t),r*1.215*Math.sin(t)).applyQuaternion(q)
    cyl('steel',x+p.x,y+p.y,z+p.z,r*.128,.238,a,6)
  }
}
function lamp(x,y,h,power=20) {
  tally('caged lamp')
  const z=h-.73
  lamps.push([x,y,z,power])
  cyl('gunmetal',x,y,h-.09,.25,.18)
  cyl('brass',x,y,h-.24,.12,.2)
  cyl('shade',x,y,h-.4,.46,.21,Z,24,.17,true)
  cyl('shade',x,y,h-.502,.46,.017,Z,24)
  ring('gunmetal',x,y,h-.51,.458,.018)
  ball('bulb',x,y,z,.155,1,1.5)
  ring('brass',x,y,z-.167,.225,.013,Z,18,5)
  ring('brass',x,y,z+.08,.225,.013,Z,18,5)
  for(let i=0;i<6;i++){
    const a=TAU*i/6,u=x+.225*Math.cos(a),v=y+.225*Math.sin(a)
    cyl('brass',u,v,z-.003,.012,.43,Z,5)
    rod('brass',[u,v,z-.218],[x,y,z-.29],.012,5)
  }
  cyl('brass',x,y,z-.28,.086,.085)
}
function door(x,y,w=2.4,starboard=false) {
  tally('closed service door')
  const panel=(m,u,v,z,a,b,h) => starboard ? box(m,x-v,y+u,z,b,a,h) : box(m,x+u,y-v,z,a,b,h)
  panel('gfrm',0,.025,3.2,w+.24,.09,6.55)
  panel('frame',0,.09,3.18,w,.063,6.26)
  for(const s of [-1,1]){
    panel('ceil',s*(w*.5+.07),.102,3.23,.12,.09,6.44)
    panel('cast',s*(w*.5-.135),.165,3.23,.21,.11,6.23)
  }
  for(const z of [.23,2.8,6.15]) panel('cast',0,.166,z,w-.35,.1,.25)
  const u=w*.5-.14
  ball('brass',starboard?x-.33:x+u,starboard?y+u:y-.33,3.23,.117)
  panel('brass',u,.236,3.19,.18,.07,.55)
}
function shell(x0,x1,y0,y1,h,floor='check') {
  const x=(x0+x1)/2,y=(y0+y1)/2,w=x1-x0,d=y1-y0
  plane(floor,x0,x1,x0,x1,y0,y1,0)
  plane('ceil',x0,x1,x0,x1,y0,y1,h,true)
  for(const s of [-1,1]){
    box('wall',x+s*(w/2+.05),y,h/2,.1,d+.2,h,null,.68)
    box('wall',x,y+s*(d/2+.05),h/2,w+.2,.1,h,null,.68)
    for(const z of [.16,h-.08]){
      box('gfrm',x+s*(w/2-.039),y,z,.078,d,.21)
      box('gfrm',x,y+s*(d/2-.039),z,w,.078,.21)
    }
  }
  for(let v=y0+3.2;v<y1-.45;v+=3.2) {
    box('cast',x,v,h-.11,w,.14,.22)
    box('gfrm',x,v,h-.22,w,.28,.042)
  }
}

// Bake diffuse irradiance in the same square-root encoding as world.js. Cast against
// the actual scene, not proxy boxes. A short hemisphere estimates local occlusion.
function bake() {
  const p=[],i=[],radiance=[]
  for(const mesh of Object.values(geometry)) {
    const base=p.length/3
    for(const x of mesh.p) p.push(x)
    for(const index of mesh.i) i.push(base+index)
  }
  const g=new T.BufferGeometry().setAttribute('position',new T.Float32BufferAttribute(p,3)).setIndex(i)
  const tree=new MeshBVH(g), ray=new T.Ray(), dir=ray.direction, org=ray.origin, n=V(), rel=V()
  const samples=fast?3:14, hemi=Array.from({length:samples},(_,i)=>{
    const z=(i+.5)/samples,r=Math.sqrt(1-z*z),a=i*2.399963
    return V(Math.cos(a)*r,Math.sin(a)*r,z)
  })
  const mean={ceilw:[.245,.166,.086],hund:[.245,.166,.086],deal:[.38,.27,.15],deal2:[.29,.195,.108],check:[.165,.165,.16],wall:[.714,.69,.63],canv:[.52,.49,.42]}
  for(const [m,h] of Object.entries(geometry)){
    h.c=[]
    const albedo=mean[m] || mats[m].col
    for(let i=0;i<h.p.length;i+=3){
      n.fromArray(h.n,i)
      org.fromArray(h.p,i).addScaledVector(n,.012)
      let total=0,ao=0
      for(const sample of hemi) {
        const c=n.dot(sample)
        dir.copy(sample).multiplyScalar(c<0?-1:1)
        const hit=tree.raycastFirst(ray,T.DoubleSide,.002,2)
        const w=Math.abs(c)
        ao+=w*(hit?hit.distance/(.62+hit.distance):1);total+=w
      }
      ao=.165+.835*ao/Math.max(.01,total)
      let lighting=0, bounce=.087
      for(const [x,y,z,power] of lamps){
        rel.set(x,y,z).sub(org)
        const d=rel.length()
        if(d>23 || d<.006) continue
        dir.copy(rel).multiplyScalar(1/d)
        const cos=Math.max(0,n.dot(dir))
        bounce+=.052*power/(11+d*d)
        if(cos>0) {
          const blocked=d>.56&&tree.raycastFirst(ray,T.DoubleSide,.002,d-.55)
          lighting+=power*cos*(blocked?.065:1)/(1.8+d*d)
        }
      }
      const mul=h.gain[i/3], b=ao*bounce*mul, l=lighting*(.46+.54*ao)*mul
      const light=[b*.92+l,b+l*.705,b*1.06+l*.427]
      for(let j=0;j<3;j++){
        h.c.push(Math.sqrt(Math.min(light[j],6)/6))
        radiance.push(m==='bulb'?albedo[j]*28:albedo[j]*light[j])
      }
    }
  }
  return {tree,radiance}
}

// Capture reflected light for the fittings in this particular room, encoded as
// a logarithmic panorama with the same reader used by the Blender rooms.
async function reflection({tree,radiance},probe,file) {
  const width=fast?256:768,height=width/2,data=Buffer.alloc(width*height*3),s=.025,max=32
  const ray=new T.Ray(V(...probe)), log=Math.log1p(max/s)
  for(let y=0;y<height;y++){
    const theta=(y+.5)*Math.PI/height, h=Math.sin(theta)
    for(let x=0;x<width;x++){
      const a=((x+.5)/width-.5)*TAU
      ray.direction.set(Math.cos(a)*h,-Math.sin(a)*h,Math.cos(theta))
      const hit=tree.raycastFirst(ray,T.DoubleSide,.004)
      if(!hit) continue
      const {face:f,barycoord:t}=hit
      for(let j=0;j<3;j++){
        const v=t.x*radiance[3*f.a+j]+t.y*radiance[3*f.b+j]+t.z*radiance[3*f.c+j]
        data[(y*width+x)*3+j]=Math.round(255*Math.log1p(Math.min(v,max)/s)/log)
      }
    }
  }
  await sharp(data,{raw:{width,height,channels:3}}).jpeg({quality:93}).toFile(file)
  return [s,max]
}
async function save(space) {
  const {id,spawn}=space, dir=pub+id+'/'
  mkdirSync(dir,{recursive:true})
  const cache=bake(), probes=[[spawn[0],spawn[1],id==='deepEngine'?2.8:4.45]]
  const envs=[await reflection(cache,probes[0],dir+'env0.jpg')]
  const doc=new Document(), scene=doc.createScene(id), buf=doc.createBuffer()
  doc.setLogger(new Logger(Logger.Verbosity.ERROR))
  const attr=(kind,data) => doc.createAccessor().setType(kind).setArray(new Float32Array(data)).setBuffer(buf)
  const adapt=(a,k) => {
    for(let i=0;i<a.length;i+=3) [a[i],a[i+1],a[i+2]]=[a[i]*k,a[i+2]*k,-a[i+1]*k]
    return attr('VEC3',a)
  }
  const used={}
  for(const [m,h] of Object.entries(geometry)){
    const mat=mats[m], name=(m==='bulb'?'e_':'t_')+m
    used[m]=mat
    const material=doc.createMaterial(name).setBaseColorFactor([...mat.col,1]).setRoughnessFactor(mat.rough).setMetallicFactor(mat.metal)
    const prim=doc.createPrimitive().setMaterial(material)
      .setAttribute('POSITION',adapt(h.p,.3048)).setAttribute('NORMAL',adapt(h.n,1))
      .setAttribute('TEXCOORD_0',attr('VEC2',h.u)).setAttribute('COLOR_0',attr('VEC3',h.c))
      .setIndices(doc.createAccessor().setType('SCALAR').setArray(new Uint32Array(h.i)).setBuffer(buf))
    scene.addChild(doc.createNode(name).setMesh(doc.createMesh(name).addPrimitive(prim)))
  }
  await doc.transform(meshopt({encoder:MeshoptEncoder,level:'medium',quantizePosition:16,quantizeTexcoord:16,quantizeNormal:10}))
  const bytes=await io.writeBinary(doc)
  writeFileSync(dir+'room.glb',bytes)
  const json={mats:used,probes,envs,exposure:id==='deepLift'?1:id.startsWith('deep2')||id==='deep1'?1.14:1.42,far:140,bg:'#14110e',inst:{},portals:[],swing:[],sides:{},nav:null,inventory:manifest}
  writeFileSync(dir+'room.json',JSON.stringify(json)+'\n')
  console.log(id, (bytes.length/1e6).toFixed(2)+'MB', cache.tree.geometry.index.count/3,'triangles',JSON.stringify(manifest))
}

for(const s of deepSpaces){
  if(process.argv.length>2&&!process.argv.slice(2).includes(s.id)) continue
  geometry={}; lamps=[]; manifest={}; seed=101
  const start=performance.now()
  switch(s.id){
    case 'deepFan': fanRoom(); break
    case 'deepTank': tankRoom(); break
    case 'deepLockers': lockers(); break
    case 'deepLift': winders(); break
    case 'deepEngine': underfloor(); break
    default: s.id.startsWith("deepCoal")?bunker(s):hold(s.planRefs[0])
  }
  await save(s)
  console.log(((performance.now()-start)/1000).toFixed(1)+' seconds')
}

// An inspection plate and sight glass on the visible side of a riveted tank.
function tank(x,y,w,d,h,front=false){
  tally('riveted tank')
  const side = front?Y:X
  for(const s of [-1,1]) box('gunmetal',x+s*.34*w,y,.22,.21,d,.44)
  box('verdigris',x,y,.4+h*.5,w,d,h,null,.61)
  for(const z of [.5,h*.5+.4,h+.31]){
    box('gfrm',x,y,z,w+.09,d+.09,.115)
    for(let u=-w/2+.18;u<w/2;u+=.37) cyl('steel',x+u,y+d/2+.055,z,.034,.032,Y,6)
    for(let v=-d/2+.18;v<d/2;v+=.37) cyl('steel',x+w/2+.055,y+v,z,.034,.032,X,6)
  }
  for(const s of [-1,1]) for(const t of [-1,1]) box('gfrm',x+s*(w/2-.03),y+t*(d/2-.03),.4+h/2,.16,.16,h)
  const U=front?x:x+w/2+.09,W=front?y+d/2+.09:y,Z0=.4+h*.69,R=h*.084
  cyl('gunmetal',U,W,Z0,R+.065,.161,side,24)
  cyl('cast',U,W,Z0,R-.06,.186,side,24)
  const px=U+.208*side.x,py=W+.208*side.y
  cyl('gunmetal',px,py,Z0,.038,R*.829)
  for(const d of [-1,1]) cyl('gunmetal',U+.161*side.x,W+.161*side.y,Z0+d*R*.41,.038,.19,side,10)
  for(let i=0;i<10;i++){
    const a=i*TAU/10
    cyl('brass',U+(front?R*Math.sin(a):0),W+(front?0:R*Math.sin(a)),Z0+R*Math.cos(a),.031,.212,side,6)
  }
  const u=front?x-.32*w:U+.14,v=front?W+.14:y+.33*d
  cyl('steel',u,v,.41+h*.62,.035,h*.49)
  for(const z of [.4+h*.38,.4+h*.86]){
    cyl('brass',u,v,z,.093,.26)
    cyl('copper',u-.09*side.x,v-.09*side.y,z,.062,.24,side)
    cyl('brass',u,v,z,.049,.28,side,6)
  }
  const pu=U+.216*side.x,pv=W+.216*side.y
  cyl('copper',pu,pv,.65,.121,1.33)
  cyl('brass',pu,pv,1.16,.169,.43)
  cyl('brass',pu,pv,1.23,.12,.63,side)
  wheel(pu+side.x*.38,pv+side.y*.38,1.23,.403,side)
  tally('stop valve')
  cyl('copper',x,y,h+.91,.118,1.2)
  flange('brass',x,y,h+.64,Z,.14)
}
function fanRoom(){
  shell(-24.7,-19.07,-104.87,-95.98,8.22)
  door(-19.07,-101.34,2.45,true)
  tank(-23.47,-102.6,1.93,3.55,6.93)
  const x=-22,y=-97.83,z=3.9
  tally('centrifugal fan and intake guard')
  box('gunmetal',x,y,.17,3.5,2.55,.34)
  for(const s of [-1,1]) {
    box('verdigris',x+s*.95,y,1.18,.36,2.03,1.96)
    bar('cast',[x+s*1.32,y-.67,.34],[x+s*.9,y-.67,2.65],.24)
    box('gfrm',x+s*.94,y,.46,.78,2.26,.23)
  }
  box('cast',x+1.01,y,6.14,1.47,1.49,4.14)
  for(const h of [5.9,6.09,7.8]) box('gfrm',x+1.01,y,h,1.64,1.63,.073)
  cyl('verdigris',x,y,z,1.79,1.47,Y,48)
  cyl('gunmetal',x,y-.75,z,1.68,.044,Y,48)
  cyl('soot',x,y-.81,z,1.32,.064,Y,48)
  ring('cast',x,y-.839,z,1.43,.178,Y,48,12)
  ring('brass',x,y-.954,z,1.55,.037,Y,48)
  for(let i=0;i<18;i++){
    const a=i*TAU/18,c=Math.cos(a),s=Math.sin(a)
    cyl('steel',x+c*1.66,y-.81,z+s*1.66,.053,.13,Y,6)
    box('galv',x+c*.86,y-.89,z+s*.86,1,.093,.16,rotation(Y,-a-.38))
  }
  cyl('brass',x,y-.96,z,.343,.21,Y,32)
  cyl('gunmetal',x,y-1.026,z,.148,.19,Y,8)
  for(let i=0;i<12;i++){
    const a=i*TAU/12,c=Math.cos(a),s=Math.sin(a)
    rod('steel',[x,y-1.136,z],[x+c*1.41,y-1.136,z+s*1.41],.024,6)
  }
  for(let i=1;i<=8;i++) ring('steel',x,y-1.146,z,i*.177,.019,Y,36,5)
  cyl('gunmetal',x,y-1.167,z,.23,.086,Y,16)
  lamp(-21.48,-100.65,8.2,16)
  lamp(-21.2,-103.75,8.19,8)
}
function tankRoom() {
  shell(10.55,20.4,-215.05,-205.7,9.2)
  tank(13.86,-211.46,5.85,5.79,7.72)
  door(20.4,-207.6,2.36,true)
  for(const [i,x] of [11.25,12.24,13.25,14.1,15].entries()){
    const m=['gunmetal','copper','galv'][i%3]
    cyl(m,x,-206.12,4.6,.138,9.2)
    for(const z of [1.8,5.72,7.68]) flange(m,x,-206.12,z,Z,.138,5)
    cyl('brass',x,-206.12,3.56,.209,.62)
    cyl('steel',x,-206.36,3.56,.09,.42,Y)
    wheel(x,-206.58,3.56,.31,Y,i%2?'oxblood':'gunmetal')
    tally('valve on vertical pipe')
  }
  for(const z of [1.2,2.55,7.28]) {
    cyl('cast',19.96,-211.99,z,.192,5.92,Y)
    for(const y of [-214,-211,-209.5]) flange('gunmetal',19.96,y,z,Y,.192,5)
    cyl('galv',17.01,-214.75,z,.192,5.91,X)
    ball('cast',19.96,-214.75,z,.21)
  }
  lamp(18.3,-210.8,9.2,24)
  lamp(13.3,-207.15,9.2,16)
}

// Each locker is only 2.59 ft deep. Shelves go against the back bulkhead,
// leaving clear floor between the shelves and each closed door.
function coil(x,y,z,w,r,m='rope') {
  tally('coil of line')
  for(let i=0;i<5;i++) ring(m,x,y,z,w+i*r*1.94,r,Y,28,6)
  cyl('gunmetal',x,y-.12,z+w-r,.04,.56,Y,9)
  bar('rope',[x,y,z+w-.03],[x,y,z+w+r*8.65],.095,.138)
  rod(m,[x+w*.7,y-.085,z-w*.69],[x+w*1.42,y-.1,z-w*1.95],r)
}
function lockers() {
  for(const [i,x] of [-6.67,.1,6.87].entries()){
    const w=i===1?6.66:6.2,y=-205.02
    shell(x-w/2,x+w/2,-205.32,-202.73,8.4,'ceilw')
    door([-6.3,.4,6.4][i],-202.73,2.45)
    lamp(x+.25,-203.94,8.4,7)
    for(const side of [-1,1]) {
      box('deal2',x+side*(w/2-.17),y,3.56,.11,.55,6.98)
      box('gfrm',x+side*(w/2-.32),y+.218,3.43,.067,.068,6.49)
    }
    for(const z of [.3,1.72,3.05,5.13,6.62]){
      tally('shelf')
      box('deal2',x,y,z,w-.31,.57,.088)
      box('deal',x,y+.26,z+.089,w-.34,.055,.178)
      for(const side of [-1,1]) bar('gunmetal',[x+side*1.63,y-.23,z-.44],[x+side*1.63,y+.19,z-.055],.047)
    }
    for(let j=0;j<4;j++){
      const u=x+(j-1.5)*1.376
      const h=.67+rng()*.43
      box(j%2?'deal':'deal2',u,y,.34+h/2,1.24,.48,h)
      for(const k of [-1,1]) box('hoop',u+k*.43,y,.34+h/2,.056,.51,h+.027)
      tally('case')
    }
    for(const z of [2.01,5.45]){
      for(const s of [-1,1]) for(let k=0;k<2;k++) roll(x+s*1.35,y,z+.49*k,2.5,.232)
    }
    if(i===0) for(const u of [-1.64,0,1.64]) coil(x+u,y,4.24,.357,.04)
    if(i===1) {
      for(let n=0;n<7;n++){
        const u=x+(n-3)*.75
        cyl('galv',u,y,3.625,.24,.99,Z,18)
        for(const z of [3.21,3.91,4.1]) ring('gunmetal',u,y,z,.242,.024,Z,18,5)
        cyl('brass',u,y,4.16,.082,.096,Z,10)
        tally('tin')
      }
    }
    if(i===2) for(const s of [-1,1]) for(let j=0;j<3;j++) roll(x+1.314*s,y,3.4+j*.54,2.47,.256)
  }
}
function roll(x,y,z,w,r) {
  tally('lashed canvas roll')
  cyl('canv',x,y,z,r,w,X,18)
  for(const s of [-1,1]) {
    for(const d of [-.027,.027])ring('rope',x+w*.33*s+d,y,z,r,.028,X,16,5)
    for(const f of [.34,.7])ring('sack',x+w*.5*s,y,z,r*f,.012,X,16,5)
  }
}

// Unmarked cargo. Use real boards with separate UV offsets and edge gaps.
function crate(x,y,b,w,d,h) {
  tally('cargo case')
  const z=b+h/2, n=Math.max(2,Math.round(h/.55)), m=rng()>.5?'deal':'deal2'
  box('soot',x,y,z,w-.12,d-.12,h-.12)
  for(let i=0;i<n;i++){
    const z0=b+h*(i+.5)/n
    for(const s of [-1,1]){
      box(m,x+s*(w/2-.049),y,z0,.079,d-.09,h/n-.011,null,.67)
      box(m,x,y+s*(d/2-.049),z0,w-.09,.079,h/n-.011,null,.67)
    }
  }
  box(m,x,y,b+h-.043,w-.07,d-.07,.079)
  for(const s of [-1,1]){
    for(const k of [-1,1]) {
      const a=x+s*(w/2-.13),t=y+k*(d/2-.13)
      box('deal2',x+s*(w/2+.032),t,z,.098,.208,h)
      box('deal2',a,y+k*(d/2+.032),z,.208,.098,h)
      for(const q of [-1,1]) {
        cyl('hoop',x+s*(w/2+.083),t,z+q*(h/2-.127),.023,.022,X,6)
        cyl('hoop',a,y+k*(d/2+.083),z+q*(h/2-.127),.023,.022,Y,6)
      }
      box('deal',x+s*(w/2+.03),y,z+k*(h/2-.12),.09,d-.49,.204)
      box('deal',x,y+s*(d/2+.03),z+k*(h/2-.12),w-.49,.09,.204)
    }
    const rise=h-.45
    box('deal',x+s*(w/2+.03),y,z,.092,Math.hypot(rise,d-.55),.18,rotation(X,Math.atan2(rise,d-.55)))
    box('deal2',x,y+s*(d/2+.03),z,Math.hypot(rise,w-.55),.092,.18,rotation(Y,Math.atan2(rise,w-.55)))
  }
}
function cask(x,y,b,r,h) {
  tally('coopered cask')
  const profile=t=>r*(1-.175*(2*t-1)**2)
  const n=20
  for(let k=0;k<n;k++){
    const start=k*TAU/n, len=TAU/n-.005
    const pts=Array.from({length:9},(_,i)=>new T.Vector2(profile(i/8),h*i/8))
    const g=new T.LatheGeometry(pts,1,start,len)
    add(k%4?'deal2':'deal',g,x,y,b,quat(Y,Z),.66+rng()*.41)
  }
  cyl('soot',x,y,b+.5*h,.801*r,h-.03,Z,20)
  for(const f of [.056,.224,.429,.571,.776,.944]){
    const w=.058
    cyl('hoop',x,y,b+h*f,profile(f-w/h)+.018,w*2,Z,n,profile(f+w/h)+.018,true)
  }
  cyl('deal2',x,y,b+h-.028,profile(.99),.058,Z,n)
  ring('deal2',x,y,b+h,.827*r,.026,Z,n,6)
  cyl('deal',x+.46*r,y,b+h,.085,.047)
}
function bale(x,y,b,w,d,h) {
  tally('corded bale')
  const z=b+h/2
  const g=new T.BoxGeometry(w,d,h,8,8,6),p=g.attributes.position
  const off=V(),v=V()
  for(let i=0;i<p.count;i++){
    v.fromBufferAttribute(p,i)
    off.set(Math.sign(v.x)*Math.max(0,Math.abs(v.x)-w*.32),
      Math.sign(v.y)*Math.max(0,Math.abs(v.y)-d*.32),
      Math.sign(v.z)*Math.max(0,Math.abs(v.z)-h*.32))
    v.sub(off).addScaledVector(off.normalize(),.18*Math.min(w,d,h))
    p.setXYZ(i,v.x,v.y,v.z)
  }
  g.computeVertexNormals()
  add('canv',g,x,y,z,null,.69+rng()*.24)
  const r=.18*Math.min(w,d,h)
  for(const s of [-1,1]){
    const u=x+s*.219*w,v=y+s*.22*d
    for(const t of [-1,1]){
      const a=d*.32+r,c=w*.32+r
      rod('rope',[u,y-t*a,b+.12*h],[u,y-t*a,b+.88*h],.038,6)
      rod('rope',[x-t*c,v,b+.12*h],[x-t*c,v,b+.88*h],.038,6)
      for(const z0 of [b,b+h]) {
        const z1=z0===b?b+.12*h:b+.88*h
        rod('rope',[u,y,z0],[u,y-t*(a-.16),z0],.038,6)
        rod('rope',[u,y-t*(a-.16),z0],[u,y-t*a,z1],.038,6)
        rod('rope',[x,v,z0],[x-t*(c-.16),v,z0],.038,6)
        rod('rope',[x-t*(c-.16),v,z0],[x-t*c,v,z1],.038,6)
      }
    }
  }
}
function cargo(x,y,type) {
  if(type===0) {
    crate(x,y,0,3.21,3.52,2.53)
    crate(x+.03,y-.03,2.535,3.19,3.49,2.44)
  }else if(type===1) {
    cask(x,y-.96,0,.925,2.84)
    cask(x,y+.94,0,.901,2.81)
    cask(x+1.61,y,0,.88,2.66)
  }else if(type===2) {
    crate(x,y,0,3.33,3.48,2.46)
    bale(x,y,2.47,3.58,3.54,1.316)
    bale(x,y,3.786,3.61,3.48,1.314)
  }else if(type===3){
    for(let k=0;k<3;k++) bale(x,y,k*1.384,3.45,3.6,1.384)
  }else {
    crate(x,y,0,3.29,3.47,3.48)
    cask(x,y,3.48,.82,2.45)
    for(const t of [-1,1]){
      box('deal2',x+t*.864,y,3.6,.262,2.11,.223)
      for(const d of [-1,1]) {
        rod('rope',[x+t*1.4,y+d,3.52],[x+t*.5,y+d*.535,5.48],.032,6)
        rod('rope',[x+t*.5,y+d*.535,5.48],[x+t*.416,y+d*.51,5.962],.032,6)
      }
      rod('rope',[x+t*.416,y-.51,5.962],[x+t*.416,y+.51,5.962],.032,6)
    }
  }
}

function hold(ref) {
  const id=+ref.split(':')[1]
  const p=read(new URL('../blender/plans/edits/T.json',import.meta.url)).add.find(a=>a.id===id).p
  const fwd=id===1027,port=id===1016, s=port?-1:1
  const y0=p[0][1],y1=Math.max(...p.map(q=>q[1])), h=7.82
  const x0=y=>fwd||port ? mix(p[0][0],p.at(-1)[0],(y-y0)/(y1-y0)) : y>215.1?10.1:5.6
  const x1=y=>fwd||!port ? mix(p[1][0],p[2][0],(y-y0)/(y1-y0)) : y>215.1?-7.9:-4
  const line=fwd?[y0,y1]:[y0,215.1,y1]
  for(let j=0;j<line.length-1;j++) {
    const a=line[j],b=line[j+1]
    for(const high of [true,false]) plane(high?'ceil':'ceilw',x0(a+.001),x1(a+.001),x0(b),x1(b),a,b,high?h:0,high)
  }
  // Bulkheads, tunnel walls, the step round the foot of the spiral stairs,
  // and timber battens over the frames on the ship’s side.
  for(let i=0;i<p.length;i++) {
    const [ax,ay]=p[i],[bx,by]=p[(i+1)%p.length]
    const len=Math.hypot(bx-ax,by-ay),angle=Math.atan2(by-ay,bx-ax),c=Math.cos(angle),t=Math.sin(angle)
    const outer=Math.abs(ax-bx)>7&&Math.abs(ay-by)>30
    const put=(m,u,v,z,w,d,a,grid) => box(m,ax+c*u-t*v,ay+t*u+c*v,z,w,d,a,rotation(Z,angle),grid)
    put('wall',len*.5,-.055,h/2,len+.22,.11,h,.84)
    for(let k=1;k<len-.3;k+=3) {
      const d=outer?.64:.28
      put('cast',k,d/2,h/2,.124,d,h)
      put('frame',k,d,h/2,.274,.078,h)
    }
    if(outer) for(let k=0;k<len;k+=8.9) {
      const w=Math.min(8.9,len-k)
      for(let z=.8;z<6.5;z+=1.04) put('deal2',k+w*.5,.759,z,w-.045,.175,.47)
    }
    put('gfrm',len*.5,.061,.193,len,.136,.386)
  }
  const hx0=fwd?-7.3:port?-10.2:5.6, hx1=fwd?6.5:port?-4:9.4, hy0=fwd?226.2:169.6,hy1=fwd?238.3:186
  // The underside of the hatch. The full unbroken ceiling above it is deliberate.
  plane('hund',hx0,hx1,hx0,hx1,hy0,hy1,7.705,true)
  for(const x of [hx0,hx1]) box('gunmetal',x,(hy0+hy1)/2,7.48,.19,hy1-hy0,.69)
  for(let y=hy0;y<=hy1+.02;y+=(hy1-hy0)/(fwd?3:4)){
    box('cast',(hx0+hx1)/2,y,7.43,hx1-hx0,.146,.54)
    box('gfrm',(hx0+hx1)/2,y,7.16,hx1-hx0,.43,.064)
  }
  tally('closed hatch section')
  const lx=fwd?-5.67:port?-8.6:7.85, ly=hy1-.41
  for(const k of [-1,1]) {
    box('lad',lx+k*.86,ly,3.69,.114,.25,7.38)
    for(const z of [.09,6.88]) box('gfrm',lx+k*.86,ly,z,.272,.413,.14)
  }
  for(let z=.76;z<7.2;z+=.96) cyl('steel',lx,ly,z,.063,1.72,X,10)
  tally('ladder')
  for(let y=y0+1.44;y<y1;y+=3) {
    const a=x0(y),b=x1(y)
    const spans=y>hy0&&y<hy1?[[a,hx0],[hx1,b]]:[[a,b]]
    for(const [l,r] of spans) if(r-l>.05) {
      box('cast',(l+r)/2,y,7.59,r-l,.116,.461)
      box('frame',(l+r)/2,y,7.358,r-l,.276,.052)
    }
  }
  for(const u of (fwd?[-7.75,7.75]:[port?-15.94:16.84])) {
    box('frame',u,(y0+y1)/2,7.325,.128,y1-y0,.484)
    box('frame',u,(y0+y1)/2,7.095,.57,y1-y0,.084)
    for(let y=y0+5.88;y<y1-4.5;y+=12) {
      tally('hold pillar')
      cyl('frame',u,y,3.53,.256,7.06,Z,20)
      for(const z of [.048,7.02]){
        cyl('gfrm',u,y,z,.486,.092,Z,18)
        cyl('cast',u,y,z<1?.18:6.88,.359,.191,Z,18)
        ring('gunmetal',u,y,z<1?.29:6.77,.29,.032,Z,18)
      }
    }
  }
  if(fwd) {
    for(const [i,[x,y]] of [[-12.1,225],[11.9,225],[-11.53,229.56],[11.25,230.6],[-10.47,234.8],[10.32,234.8],[-9.98,239.56],[9.74,239.5],[-9.1,244.32],[9.3,244.6],[-5.01,247.4],[5.17,247.48],[-4.65,251.51],[4.73,251.53],[-4.1,257.71],[4.02,257.34],[-3.87,263.67],[4.12,263.41]].entries()) {
      cargo(x,y,[0,2,1,3,4,0,3,4,0,1,0,3,2,0,1,4,2,0][i])
    }
    coil(-7.54,221.62,4.62,.68,.071)
    for(const k of [-1,1]) {
      rod('gunmetal',[k*3.5,y0,7.22],[k*3.5,hy0,7.22],.056)
      rod('gunmetal',[k*3.5,hy1,7.22],[k*3.5,y1,7.22],.056)
    }
    for(const [u,v] of [[4.56,224.66],[-8.82,232.86],[3.5,242.32],[-3.5,251.18],[3.5,263.18]]) lamp(u,v,h,28)
  } else {
    const row=port?[3,0,0,4,1,2,4,0,0,1,3]:[0,1,4,1,2,0,0,3,2,0,4]
    for(let i=0;i<11;i++){
      const y=y0+3.16+i*4.43
      let x=(port?x0(y):x1(y))-s*4.2
      const type=row[i]
      if(i===7||i===6||i===4) x=s*(port?18.96:19.84)
      if(i>7)x=s*(port?10.8:12.5)
      if(i!==7 && (port||i!==10))cargo(x,y,type)
    }
    for(const [i,y] of [190.5,194.87,199.33,204.05,208.45].entries()) cargo(port?-7.13:8.74,y,(i+(port?1:3))%5)
    for(let j=0;j<2;j++) cargo(port?-18.7:19.26,y0+3.78+j*4.48,(j+(port?0:1))%4)
    coil(port?-8.34:10.4,y0+.34,4.62,.62,.066)
    const a=s*(port?12.29:13.66)
    cyl('gunmetal',a,(y0+y1)/2,7.22,.056,y1-y0,Y)
    for(const v of [y0+5.05,y0+17.07,y0+29.04,y0+41.08]) lamp(a,v,h,25)
    for(const v of [y0+9.66,y0+25.12]) lamp(s*(port?19.53:20.5),v,h,24)
  }
}

// The four wire ropes on each drum meet the runs in stairs2.py at y = 7.3.
// Arrangement inferred from the R. Waygood & Co. lift-gear engraving, not a
// surviving works drawing for this ship. The gear is at rest during inspection.
function gear(x,y,z,r,teeth,phase=0) {
  cyl('gunmetal',x,y,z,r,.251,X,teeth)
  for(const s of [-1,1]){
    cyl('soot',x+.133*s,y,z,r*.826,.057,X,32)
    ring('brass',x+.15*s,y,z,r*.888,.023,X,32)
    for(let i=0;i<8;i++){
      const t=i*TAU/8
      box('verdigris',x+.168*s,y+r*.482*Math.cos(t),z+r*.482*Math.sin(t),.11,r*.748,r*.1,rotation(X,t))
      cyl('steel',x+.21*s,y+r*.307*Math.cos(t),z+r*.307*Math.sin(t),r*.032,.114,X,6)
    }
    cyl('verdigris',x+.19*s,y,z,r*.32,.24,X,24)
    cyl('brass',x+.31*s,y,z,r*.202,.079,X,20)
  }
  for(let i=0;i<teeth;i++){
    const a=TAU*i/teeth+phase
    box('gunmetal',x,y+(r+.055)*Math.cos(a),z+(r+.055)*Math.sin(a),.244,.128,TAU*r/teeth*.42,rotation(X,a))
  }
}
function cabinet(x,y) {
  tally('slate switch panel')
  box('gfrm',x,y,4.17,2.67,.37,5.23)
  box('slate',x,y-.2,4.17,2.49,.076,5.064)
  for(const s of [-1,1]){
    for(const z of [1.84,6.51]) cyl('brass',x+s*1.13,y-.24,z,.041,.072,Y,8)
    const a=x+s*.558
    cyl('brass',a,y-.32,5.73,.454,.25,Y,32)
    ring('brass',a,y-.46,5.73,.429,.046,Y,32)
    const dial=new T.CircleGeometry(.421,32),uv=dial.attributes.uv
    for(let i=0;i<uv.count;i++)uv.setXY(i,(uv.getX(i)*.91+.045+(s===1?1:2))/4,(.955-uv.getY(i)*.91)/2)
    add('inst',dial,a,y-.453,5.73,rotation(X,Math.PI*.5))
    for(const k of [-1,1]) {
      const u=a+k*.185
      for(const z of [3.19,4.29]){
        cyl('shade',u,y-.34,z,.127,.278,Y,10)
        cyl('brass',u,y-.46,z,.083,.148,Y,8)
      }
      bar('copper',[u,y-.538,3.19],[u,y-.55,4.42],.081,.068)
      cyl('brass',u,y-.23,1.02,.057,1.72,Z,10)
    }
    cyl('soot',a,y-.558,4.41,.082,.671,X,12)
    cyl('copper',a,y-.296,2.512,.073,.73)
    for(const z of [2.221,2.816]) cyl('brass',a,y-.29,z,.128,.168)
  }
}
function winders() {
  const {slate,inst}=read(pub+'dynamo/room.json').mats
  Object.assign(mats,{slate,inst})
  shell(-9.98,9.98,3.6,15.9,9.28)
  door(9.98,14.25,1.95,true)
  for(const x of [-6.7,0,6.7]){
    tally('electric winding set')
    const y=8.42,z=2.76
    for(const s of [-1,1]){
      const u=x+1.64*s
      box('gunmetal',u,7.64,.134,.624,6.12,.268)
      box('verdigris',u,7.64,.421,.36,5.95,.32)
      box('cast',u,7.64,.657,.63,5.94,.152)
      for(const v of [4.98,6.71,7.3,9.65,10.29]){
        cyl('steel',u,v,.784,.097,.143,Z,6)
        cyl('gunmetal',u,v,.852,.058,.133,Z,12)
      }
    }
    box('soot',x,7.3,.025,.88,.32,.05)
    box('soot',x,9.54,.025,.88,.32,.05)
    for(const v of [5.87,6.94,8.41,9.94]) box('verdigris',x,v,.363,3.11,.233,.472)
    for(const s of [-1,1]) {
      const u=x+1.197*s
      box('verdigris',u,y,1.64,.396,.68,2.57)
      for(const d of [-1,1])bar('verdigris',[u,y+1.23*d,.55],[u,y+.214*d,2.65],.217,.299)
      cyl('verdigris',u,y,z,.53,.492,X,24)
      box('brass',u,y,z+.47,.454,.61,.124)
      cyl('brass',u,y,z+.653,.085,.31)
      cyl('brass',u,y,z+.799,.152,.16)
      cyl('verdigris',x+s*.887,y,z,1.266,.143,X,36)
      ring('steel',x+s*.887,y,z,1.26,.031,X,36)
    }
    cyl('gunmetal',x,y,z,1.08,1.75,X,40)
    for(let i=-12;i<=12;i++) ring('steel',x+i*.064,y,z,1.085,.031,X,36,6)
    for(const u of [-.12,-.04,.04,.12]) {
      for(const d of [-1,1]) cyl('steel',x+u,y+1.12*d,z*.5,.023,z,Z,8)
    }
    tally('cage rope',4)
    cyl('steel',x,y,z,.185,4.89,X,16)
    gear(x+1.856,y,z,1.533,44)
    gear(x+1.856,6.31,z,.473,14,Math.PI/14)
    // Motor casing, commutator, feet and lifting eye.
    for(const u of [-.88,.75]) {
      box('cast',x+u,6.31,1.17,.45,1.61,1.04)
      box('gfrm',x+u,6.31,.88,.54,1.93,.257)
    }
    cyl('verdigris',x,6.31,z,.967,2.43,X,32)
    for(const u of [-1.12,-.937,.943,1.13]) ring('gunmetal',x+u,6.31,z,.974,.041,X,32)
    for(let i=0;i<16;i++) {
      const a=TAU*i/16
      box('verdigris',x,6.31+.971*Math.cos(a),z+.971*Math.sin(a),1.792,.111,.065,rotation(X,a))
    }
    ring('brass',x,6.31,z+1.17,.197,.051,Y,21)
    cyl('copper',x-1.386,6.31,z,.74,.38,X,28)
    cyl('gunmetal',x-1.65,6.31,z,.775,.205,X,28)
    cyl('brass',x-1.8,6.31,z,.292,.113,X,18)
    cyl('steel',x+.93,6.31,z,.166,2.87,X)
    box('gfrm',x-.639,5.33,z,.64,.258,.55)
    for(const k of [-1,1]) cyl('soot',x-.639+k*.135,5.265,1.286,.047,2.555)
    // Brake band and linkage.
    cyl('steel',x-1.816,y,z,.891,.678,X,32)
    cyl('oxblood',x-1.816,y,z,.936,.465,X,32)
    cyl('gunmetal',x-2.181,y,z,.676,.089,X,24)
    for(const d of [-1,1]){
      bar('verdigris',[x-1.814,y+d*.52,.61],[x-1.814,y+d*.96,z+.72],.186,.179)
      cyl('brass',x-1.814,y+d*.873,z+.126,.118,.294,X)
    }
    cyl('steel',x-1.814,y,z+.595,.048,2.3,Y)
    bar('oxblood',[x-1.867,y+.91,z+.695],[x-1.867,y+1.43,z+1.54],.077)
    ball('gunmetal',x-1.867,y+1.43,z+1.54,.14)
    cabinet(x,15.69)
  }
  for(const s of [-1,1]){
    const x=s*9.6
    for(const z of [1.45,1.78,2.11,6.87]){
      cyl('gunmetal',x,8.15,z,.067,9.1,Y)
      for(const v of [4.5,7.2,9.9,12.6]) cyl('steel',x,v,z,.09,.105,Y,10)
    }
    for(const v of [4.5,7.2,9.9,12.6])box('cast',s*9.817,v,4.67,.283,.167,9.177)
    box('gfrm',x,12.41,2.56,.64,.76,2.54)
    box('gunmetal',x,12.41,2.56,.653,.821,2.27)
    for(const z of [2.09,2.56,3.02])cyl('brass',s*9.2,12.41,z,.115,.146,X,10)
  }
  for(const x of [-7.5,-2.2,2.23,7.52]){
    cyl('gunmetal',x,9.75,8.99,.056,12.26,Y)
    for(const y of [6.1,12.31]) lamp(x,y,9.268,14.4)
  }
}

// 4.9 ft from the inner bottom to the floor plates in the section (Fig. 53).
// The crank pits are bounded by the bedplates. Leave no walk through a crank.
function underfloor(){
  const y0=-274.5,y1=-205.72, yc=(y0+y1)/2, h=4.9
  mats.under={...mats.wall,tint:[.25,.269,.245]}
  mats.shell={...mats.wall,tint:[.36,.432,.415]}
  mats.foot={...mats.wall,tint:[.13,.133,.15]}
  repeat.under=repeat.shell=repeat.foot=[7.5,7.5]
  for(const [m,z,down] of [['foot',0,false],['under',h,true]]) plane(m,-40.2,40.2,-40.2,40.2,y0,y1,z,down)
  for(const sign of [-1,1]) {
    box('shell',sign*40.26,yc,h/2,.16,y1-y0,h,null,.85)
    box('shell',0,sign===1?y1+.055:y0-.055,h/2,80.62,.14,h,null,.87)
    // The outboard and inboard girder follow the profile in bedplate().
    const cx=sign*16.9
    const web=new T.Shape()
    web.moveTo(-9.9,.15); web.lineTo(9.9,.15); web.lineTo(9.0,4.92); web.lineTo(-9,4.92); web.closePath()
    // The floors slope over the girders at each side of the crank pit.
    const slope=Math.atan(.9/4.77)
    for(const k of [-1,1]) {
      const x=cx+k*9.45
      box('pump',x,-239.95,2.535,.143,62.5,4.865,rotation(Y,-slope*k),.805)
      box('gunmetal',cx+7.42*k,-239.95,.101,5.87,62.91,.202)
      box('gunmetal',cx+8.76*k,-239.95,4.76,1.07,62.5,.219)
      for(const y of [-214.1,-229.8,-250,-265.6]) for(const offset of [-4.27,4.27]){
        const v=y+offset
        box('cast',x+k*.089,v,2.505,.39,.246,4.76,rotation(Y,-slope*k))
        for(const z of [.39,1.29,3.89,4.52]) cyl('gunmetal',x+k*(.305+(2.51-z)*.187),v,z,.079,.118,X,6)
        for(const d of [-.58,.58]) cyl('steel',cx+k*10.159,v+d,.295,.121,.192,Z,6)
      }
    }
    for(const v of [-208.81,-271.09]) {
      add('pump',new T.ExtrudeGeometry(web,{depth:.23,bevelEnabled:false}),cx,v,0,rotation(X,Math.PI/2))
    }
    tally('engine bedplate')
    // Drain tanks, pipes, handwheels and pipe saddles. Locations inferred.
    for(const y of [-232.4,-247.4,-262.4]) {
      tally('drain tank')
      const x=sign*5.85
      box('verdigris',x,y,1.032,2.17,8.2,1.934,null,.54)
      for(const z of [.15,1.9])box('gunmetal',x,y,z,2.253,8.273,.149)
      for(const i of [-1,0,1]){
        box('cast',x,y+i*3.94,1.024,2.249,.171,1.732)
        for(const z of [.42,1.62]) cyl('brass',x-sign*1.15,y+i*3.94,z,.052,.112,X,6)
      }
      cyl('gunmetal',x,y,2.057,.741,.134,Z,24)
      cyl('cast',x,y,2.136,.625,.032,Z,24)
      for(let i=0;i<8;i++) cyl('steel',x+.672*Math.cos(i*TAU/8),y+.672*Math.sin(i*TAU/8),2.136,.047,.078,Z,6)
      for(const d of [-2,2]) {
        cyl('copper',x,y+d,2.56,.121,1.23)
        flange('brass',x,y+d,2.427,Z,.139,5)
      }
      cyl('brass',x,y,3.083,.208,.74,Y)
      cyl('steel',x-sign*.46,y,3.083,.083,.782,X)
      wheel(x-sign*.88,y,3.083,.445,X)
    }
    for(const [u,z,r,m] of [[5.85,3.083,.146,'copper'],[6.79,3.87,.252,'gunmetal'],[29.46,1.4,.38,'cast'],[30.26,2.6,.287,'copper'],[38.5,3.91,.324,'gunmetal']]) {
      const x=u*sign
      const a=-270.25,b=-210.5
      cyl(m,x,(a+b)/2,z,r,b-a,Y,20)
      for(const t of [-1,1]) {
        const v=t===1?b:a, R=.71
        const turn=new T.QuadraticBezierCurve3(V(x,v,z),V(x,v+t*R,z),V(x,v+t*R,z-R))
        add(m,new T.TubeGeometry(turn,6,r,20),0,0,0)
        cyl(m,x,v+t*R,(z-R)/2,r,z-R,Z,20)
        cyl('gunmetal',x,v+t*R,.119,r*1.52,.238,Z,16)
      }
      tally('longitudinal main')
      for(const v of [-211.2,-218.2,-226.3,-237.1,-252.6,-268.93]){
        flange('gunmetal',x,v,z,Y,r,6)
        if(u>7) box('gfrm',x,v,.5*(z-r),r*.85,.22,z-r)
        else box('gfrm',x+sign*.39,v,z-.12,.79,.16,.117)
      }
    }
    for(const z of [.88,2.18]) cyl('galv',sign*39.12,yc,z,.22,y1-y0,Y,12)
    for(const y of [-212,-226.4,-241,-256.4,-270.3]){
      box('cast',sign*39.72,y,2.425,.964,.163,4.851)

      cyl('gunmetal',sign*37.82,y,2.28,.325,4.56)
      flange('cast',sign*37.82,y,2.16,Z,.325)
      cyl('cast',sign*37.82,y,4.44,.482,.92)
      box('gunmetal',sign*37.82,y,.153,1.21,1.21,.306)
    }
    for(const v of [-217.45,-239.64,-261.73]){
      box('shell',sign*35.4,v,.853,3.21,10.49,1.706,null,.732)
      for(const z of [.19,1.664])box('gunmetal',sign*35.4,v,z,3.33,10.56,.124)
      for(const d of [-3.7,0,3.7]) {
        cyl('gunmetal',sign*35.4,v+d,1.83,.705,.247,Z,18)
        ring('brass',sign*35.4,v+d,1.92,.625,.035,Z,18)
        cyl('copper',sign*35.4,v+d,3.41,.137,3.013)
        flange('cast',sign*35.4,v+d,3.26,Z,.137)
      }
      tally('wing tank')
    }
    for(const y of [-211.83,-226.68,-242.67,-258.24,-271.3]) lamp(sign*34.6,y,h,17.35)
  }
  for(const y of [-223.72,-238.72,-253.72])for(const x of [-28.45,0,28.45]) {
    tally('pillar foot')
    cyl('gunmetal',x,y,2.44,.52,4.88,Z,20)
    for(const z of [.145,4.75]){
      cyl('cast',x,y,z,.792,.285,Z,20)
      ring('gunmetal',x,y,z,.804,.029,Z,20)
      for(let j=0;j<6;j++) cyl('steel',x+.673*Math.cos(j*TAU/6),y+.673*Math.sin(j*TAU/6),z,.058,.393,Z,6)
    }
  }
  for(let y=-208.72;y>y0;y-=5){
    box('gfrm',0,y,h-.119,80.43,.127,.229)
    box('cast',0,y,h-.244,80.43,.354,.052)
  }
  for(let i=0;i<7;i++)lamp(i%2?-1.31:1.31,-215.992-i*8.87,h,13.65)
  for(const sign of [-1,1]) {
    cyl('galv',sign*15.31,-206.24,3.621,.21,30.62,X)
    cyl('gunmetal',sign*15.31,-273.93,3.621,.21,30.62,X)
  }
  box('gunmetal',3.6,-211.6,4.785,2.841,3.503,.172)
  box('cast',3.6,-211.6,4.659,2.42,3.103,.101)
  ring('steel',3.6,-211.6,4.59,.212,.031,Z,18)
  tally('inspection plate')
}

// Forward narrow bunker cells and the full port bunker. Boiler rooms,
// cross-bunker fronts and doors follow _boilers.py. The separate fire-damaged
// bunker on the starboard side is already in boiler5 and is never entered here.
function bunker(space){
  const key=+space.planRefs[0].split(':')[1], port=key===30
  const shape=(deck,id)=>read(new URL('../blender/plans/'+deck+'.json',import.meta.url)).rooms.find(q=>q.id===id).p
  const p=shape('T',key)
  const bg=read(pub+'boiler5/room.json').mats
  const x0=Math.min(...p.map(q=>q[0])),x1=Math.max(...p.map(q=>q[0]))
  const y0=Math.min(...p.map(q=>q[1])),y1=Math.max(...p.map(q=>q[1]))
  const mid=(x0+x1)/2, h=20,dy=y1-y0
  Object.assign(mats,{coal:{...bg.coal,tint:[.41,.46,.516],ns:.53,rough:.605},plate:{...bg.plate,tint:[.52,.57,.63]},
    worn:{...mats.wall,tint:[.047,.049,.059],rough:.62,metal:.19},
    rib:{k:'paint',col:[.036,.032,.029],rough:.67,metal:.21},
    lump:{k:'stone',col:[.028,.032,.041],rough:.41,metal:.27}})
  Object.assign(repeat,{plate:[4,4],worn:[5.3,5.4],coal:[1.14,1.14]})
  plane('plate',x0,x1,x0,x1,y0,y1,0)
  // In the port bunker the orlop section cuts inside the tank-top outline
  // near the side. Use a horizontal stringer at 8 ft to close the small step.
  function walls(points,low,high) {
    for(const [i,[x,y]] of points.entries()){
      const [x2,y2]=points[(i+1)%points.length],len=Math.hypot(x2-x,y2-y)
      const angle=Math.atan2(y2-y,x2-x),c=Math.cos(angle),s=Math.sin(angle)
      const piece=(m,u,v,z,w,d,height,grid=1.52)=>box(m,x+c*u-s*v,y+s*u+c*v,z,w,d,height,rotation(Z,angle),grid)
      piece('worn',len*.5,-.058,(high+low)/2,len+.186,.118,high-low,.81)
      for(let u=1.13;u<len-.25;u+=2.65) {
        const floor=port && y>=14.4&&[-33.8,-16.4,-2.4].some(q=>Math.abs(x+c*u-q)<1.52)?Math.max(3.32,low):low
        piece('rib',u,.148,(high+floor)/2,.114,.296,high-floor)
        piece('gunmetal',u,.302,(high+floor)/2,.31,.057,high-floor)
      }
      for(const z of [3.86,7.97,13.41,18.82]){
        if(z>low&&z<high)piece('gunmetal',len*.5,.041,z,len,.082,.156)
      }
    }
  }
  if(port){
    walls(p,0,8)
    const q=shape('O',27)
    walls(q,8,h)
    for(const [u,v,w,d] of [[-43.33,10.53,2.82,10.1],[-1.42,10.86,3.32,10.4],[-22.64,15.47,40.9,2.06],[-22.52,6.06,40.92,.93]]){
      box('rib',u,v,8,w,d,.19)
    }
    plane('rib',x0,.12,x0,.12,y0,y1,h,true)
    for(const x of [-33.8,-16.4]){
      tally('closed sliding coal door')
      box('rib',x,15.913,1.54,2.68,.281,3.08)
      for(const d of [-1,1]) box('gunmetal',x+1.352*d,15.71,2.97,.172,.26,5.94)
      for(const z of [.25,1.54,2.89]) box('gunmetal',x,15.74,z,2.54,.12,.115)
      cyl('steel',x,15.76,4.535,.052,2.89)
    }
  }else{
    walls(p,0,h)
    plane('rib',x0,x1,x0,x1,y0,y1,h,true)
  }
  // An irregular rock face with individual fractured lumps on its surface.
  // A strip of bare tank top remains under the visitor throughout the hold.
  const l=port?-42.77:x0+.04,r=port?-2.09:x1-.05,w=r-l
  const depth=port?5.24:Math.min(6.7,dy*.54), edge=port?y0+.07:y1-.051, sign=port?1:-1
  const height=(u,t)=>.023+t**1.08*(depth*.935+Math.sin(u*1.47)*.165+Math.cos(u*.78)*.417)
  const coalY=(u,t)=>edge+sign*(1-t)*(depth+.152*Math.sin(u*1.115))
  const g=new T.PlaneGeometry(w,depth,Math.ceil(w*3),Math.ceil(depth*3))
  const {uv,position:a}=g.attributes
  for(let i=0;i<a.count;i++){
    const u=l+uv.getX(i)*w,t=port?1-uv.getY(i):uv.getY(i)
    const y=coalY(u,t)
    a.setXYZ(i,u,y,height(u,t)+(rng()-.5)*.29)
    uv.setXY(i,u/3,y/3)
  }
  g.computeVertexNormals()
  add('coal',g,0,0,0)
  tally('coal heap')
  for(let i=0;i<w*depth*(port?13.5:22.8);i++){
    const u=mix(l+.271,r-.271,rng()),t=rng(), y=coalY(u,t),z=height(u,t)
    const lump=new T.IcosahedronGeometry(.086+rng()*.216)
    const pos=lump.getAttribute('position')
    for(let k=0;k<pos.count;k++){
      const x=pos.getX(k),y=pos.getY(k),z=pos.getZ(k)
      const gain=1+.25*Math.sin(15*x+13*y-7*z)
      pos.setXYZ(k,x*gain,y*gain,z*gain)
    }
    lump.computeVertexNormals()
    lump.scale(.68+rng()*.74,.51+rng()*.62,.42+rng()*.55).rotateX(rng()*2.74).rotateZ(rng()*4.58)
    add('lump',lump,u,y,z,null,.5+rng()*.876)
  }
  // A short D-handled trimming shovel on a clear panel.
  const u=port?-8.25:x0+.658, v=port?15.48:y0+3.21
  const tilt=rotation(X,-.26)
  box('gunmetal',u,v-.1,.53,.89,.094,.982,tilt)
  for(const d of [-1,1])box('gunmetal',u+d*.427,v-.159,.55,.04,.184,.91,tilt)
  rod('deal2',[u,v-.08,.76],[u,v+.25,3.61],.058,12)
  rod('gunmetal',[u,v-.08,.76],[u,v-.02,1.28],.094,12)
  for(const d of [-1,1])rod('gunmetal',[u,v+.25,3.51],[u+d*.23,v+.28,3.97],.036,8)
  cyl('deal',u,v+.28,3.97,.064,.565,X,12)
  tally('trimming shovel')
  const lights=port?[-5,-13,-21,-29,-37]:[mid+.49]
  for(const x of lights){
    const y=port?12.34:y0+2.67
    cyl('gunmetal',x,y,14.53,.044,10.94)
    lamp(x,y,9.125,port?41:50)
  }
}
