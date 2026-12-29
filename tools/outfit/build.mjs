// node tools/outfit/build.mjs, after python3 tools/outfit/plan.py
// Bake the fitting catalogue once, then pack just the necessary prototypes with each section.
import {web,T,requireWeb,paint} from './kit.mjs'
import {fittings} from './fixtures.mjs'
import {readFileSync,writeFileSync,mkdirSync} from 'node:fs'
import assert from 'node:assert/strict'
const {Document,NodeIO,Logger}=requireWeb('@gltf-transform/core')
const {ALL_EXTENSIONS}=requireWeb('@gltf-transform/extensions')
const {meshopt}=requireWeb('@gltf-transform/functions')
const {MeshoptEncoder}=requireWeb('meshoptimizer')
const {MeshBVH}=requireWeb('three-mesh-bvh')
const addon=name=>import(new URL('node_modules/three/examples/jsm/'+name+'.js',web))
const {GLTFLoader}=await addon('loaders/GLTFLoader')
const {MeshoptDecoder}=await addon('libs/meshopt_decoder.module')
const {mergeGeometries,mergeVertices}=await addon('utils/BufferGeometryUtils')
await MeshoptEncoder.ready
const io=new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({'meshopt.encoder':MeshoptEncoder})
const json=path=>JSON.parse(readFileSync(new URL(path,web)))
const plan=json('src/outfit-plan.json'), catalog={}, materials={}
const native={
  crockery:['deckA2','shelf_china'],bar_china:['deckA2','shelf_china'],sideboard:['deckA2','dresser_p'],
  wc_f:['deckB2'],wc_t:['deckD3'],ward_mah:['deckB1'],shelf_linen:['deckA2'],cold_shelf:['deckB3','shelf_store'],
  meatrail:['deckB3'],sirocco:['deckA2'],bunk_iron:['deckC1'],bath_plain:['deckC4'],bath_short:['deckC4','bath_plain'],
  oil_drum:['deckC1','oiltank'],lounger:['prom','chair'],
  ...Object.fromEntries(['tableq','chairq','chairu','chairv','settleb','palmc','palmd'].map(k=>[k,['palm']]))
}
const ft=.3048, loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
// The original stock shelf includes mixed dry stores. Use the 1912 provision tiles
// from blender/tex_fc.py for the small D Deck cold store, preserving label margins.
function chilled(g) {
  // Classify the face by its centre. A corner may fall on a shared atlas seam.
  const soup=g.toNonIndexed(),uv=soup.attributes.uv,replace={6:7,8:4,26:13,27:19}
  for(let i=0;i<uv.count;i+=3) {
    const u=(uv.getX(i)+uv.getX(i+1)+uv.getX(i+2))/3
    const v=(uv.getY(i)+uv.getY(i+1)+uv.getY(i+2))/3
    const crates=v<.5625, cols=crates?4:8, top=crates?0:.5625, base=crates?0:12
    const h=crates ? .1875 : .09375
    const old=Math.floor((v-top)/h)*cols+Math.floor(u*cols)
    const tile=replace[old+base]
    if(!tile)continue
    const n=tile-base
    for(let j=i;j<i+3;j++)uv.setXY(j,uv.getX(j)+(n%cols-old%cols)/cols,uv.getY(j)+(Math.floor(n/cols)-Math.floor(old/cols))*h)
  }
  return mergeVertices(soup)
}
const groupBySource={}
for(const [model,[s,k=model]] of Object.entries(native))(groupBySource[s]??=[]).push([model,k])
for(const [s,list] of Object.entries(groupBySource)){
  const J=json('public/'+s+'/room.json')
  const data=readFileSync(new URL('public/'+s+'/room.glb',web))
  const {scene}=await loader.parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
  scene.updateMatrixWorld()
  for(const [model,key] of list) {
    const groups=catalog[model]=[]
    scene.traverse(o=>{
      if(!o.isMesh)return
      const im=o.name.match(/^I_(.+?)__/)||o.parent?.name.match(/^I_(.+?)__/)
      if(im?.[1]!==key)return
      const m=o.material.name.replace(/^t_/,'').replace(/\.\d+$/,'')
      const name='of_'+s+'_'+m
      assert.ok(J.mats[m],o.material.name+' on '+s+' '+key)
      materials[name]=J.mats[m]
      const g=new T.BufferGeometry()
      // Three reads quantized streams as normalized attributes. Expand before scaling.
      for(const k of ['position','normal','uv','color']){
        const a=o.geometry.attributes[k]
        const p=new Float32Array(a.count*a.itemSize)
        for(let i=0;i<a.count;i++)for(let j=0;j<a.itemSize;j++)p[i*a.itemSize+j]=a.getComponent(i,j)
        g.setAttribute(k,new T.BufferAttribute(p,a.itemSize))
      }
      g.setIndex(o.geometry.index.clone())
      g.applyMatrix4(o.matrixWorld).rotateX(Math.PI/2).scale(1/ft,1/ft,1/ft)
      groups.push([name,model==='cold_shelf'&&m==='fc_goods'?chilled(g):g])
    })
    assert.ok(groups.length,s+' missing '+key)
  }
}
const sizes={safe:[2.4,2.2,4.2],door_cold:[2.4,.68,6.45]}
const modelsFor=q=>q.trim?[...q.placements,q.trim]:q.placements
for(const rows of Object.values(plan))for(const q of rows)for(const p of modelsFor(q)){
  if(sizes[p.model])assert.deepEqual(sizes[p.model],p.size)
  sizes[p.model]=p.size
}
// Cast a fixed hemisphere of short rays against each prototype. Room light is applied
// separately by the existing instance shader, including reflection and night lights.
function shade(groups) {
  const g=mergeGeometries(groups.map(([,geo])=>geo))
  const tree=new MeshBVH(g)
  const {Vector3:V,Ray}=T, dirs=[]
  for(let i=0;i<26;i++) {
    const a=2.39996323*i,z=(i+.5)/13-1,r=Math.sqrt(1-z*z)
    dirs.push(new V(Math.cos(a)*r,Math.sin(a)*r,z))
  }
  const ray=new Ray(),n=new V(),light=new V(-.35,.45,.82).normalize()
  const cache=new Map()
  for(const [,geo] of groups) {
    const {position:p,normal:h}=geo.attributes
    const c=new T.BufferAttribute(new Float32Array(p.count*3),3)
    for(let i=0;i<p.count;i++) {
      n.fromBufferAttribute(h,i).normalize()
      ray.origin.fromBufferAttribute(p,i).addScaledVector(n,.005)
      const key=[...ray.origin,...n].map(x=>Math.round(x*130)).join(',')
      let l=cache.get(key)
      if(l===undefined) {
        let sum=0,total=0
        for(const d of dirs){
          const weight=n.dot(d)
          if(weight<.09)continue
          ray.direction.copy(d)
          const hit=tree.raycastFirst(ray,T.DoubleSide,.0001,1.65)
          sum+=weight*(hit?1-Math.exp(-hit.distance*2.65):1)
          total+=weight
        }
        const occl=.24+.76*sum/total
        const bounce=.102+.049*n.z+.048*Math.max(0,n.dot(light))
        const under=.81+.19*Math.min(1,Math.max(0,ray.origin.z)*2)
        l=Math.sqrt(occl*bounce)*under
        cache.set(key,l)
      }
      c.setXYZ(i,l*1.048,l,l*.928)
    }
    geo.setAttribute('color',c)
  }
}
for(const [name,[w,d,h]] of Object.entries(sizes)) {
  if(!native[name]){
    const byMaterial={}
    for(const [m,g] of fittings(name,w)){
      const id='of_'+m
      materials[id]=paint[m]
      ;(byMaterial[id]??=[]).push(g.index?g:mergeVertices(g))
    }
    catalog[name]=Object.entries(byMaterial).map(([id,list])=>[id,mergeGeometries(list)])
  }
  const groups=catalog[name]
  const b=new T.Box3()
  for(const [,g] of groups){g.computeBoundingBox();b.union(g.boundingBox)}
  const mid=b.getCenter(new T.Vector3()), dim=b.getSize(new T.Vector3())
  for(const [,g] of groups)g.translate(-mid.x,-mid.y,-b.min.z).scale(w/dim.x,d/dim.y,h/dim.z)
  if(!native[name])shade(groups)
  for(const [,g] of groups){
    if(name==='safe')g.translate(0,1.1,0)
    if(name==='door_cold')g.translate(1.2,0,.05)
    g.rotateX(-Math.PI/2).scale(ft,ft,ft)
  }
}
function solid(p){
  const [x,y,z,a]=p.pose,[w,d,h]=p.size
  // Keep standable pan and bath rims low. Leave space below the canopy of a plant.
  const low=/^wc/.test(p.model)?1.58:/^bath/.test(p.model)?1.95:/^palm/.test(p.model)?1.6:h
  const k=/^palm/.test(p.model) ? .61 : 1
  return new T.BoxGeometry(w*k,d*k,low).rotateZ(a*Math.PI/180).translate(x,y,z+low/2).rotateX(-Math.PI/2).scale(ft,ft,ft)
}
mkdirSync(new URL('public/outfit/',web),{recursive:true})
for(const [id,rows] of Object.entries(plan)) {
  const doc=new Document(),scene=doc.createScene(id),buf=doc.createBuffer()
  doc.setLogger(new Logger(Logger.Verbosity.ERROR))
  const attr=(type,array)=>doc.createAccessor().setType(type).setBuffer(buf).setArray(array)
  const mats={}
  function add(name,m,g) {
    const material=mats[m]??=doc.createMaterial(m)
    const prim=doc.createPrimitive().setMaterial(material).setIndices(attr('SCALAR',new Uint32Array(g.index.array)))
    for(const [name,a] of Object.entries({POSITION:'position',NORMAL:'normal',TEXCOORD_0:'uv',COLOR_0:'color'})) {
      const q=g.attributes[a]
      if(!q)continue
      assert.ok(q.array.every(Number.isFinite),id+' '+name+' non-finite in '+m)
      prim.setAttribute(name,attr('VEC'+q.itemSize,q.array.slice()))
    }
    scene.addChild(doc.createNode(name).setMesh(doc.createMesh(name).addPrimitive(prim)))
  }
  const pieces=rows.flatMap(modelsFor)
  const models=new Set([...pieces,...rows.flatMap(r=>r.replacements)].map(p=>p.model))
  for(const name of models){
    const instance=name==='safe'||name==='door_cold'?name:'of_'+name
    for(const [m,g] of catalog[name])add('I_'+instance+'__'+m,'t_'+m,g)
  }
  const physical=pieces.filter(p=>p.solid).map(solid)
  if(physical.length)add('SOLID_outfit','c_outfit',mergeGeometries(physical))
  await doc.transform(meshopt({encoder:MeshoptEncoder,level:'medium',quantizePosition:16,quantizeTexcoord:16,quantizeNormal:10}))
  const bytes=await io.writeBinary(doc)
  writeFileSync(new URL('public/outfit/'+id+'.glb',web),bytes)
  console.log(id,models.size,'templates',pieces.length,'placements',bytes.length,'bytes')
}
writeFileSync(new URL('src/outfit-materials.json',web),JSON.stringify(materials,null,1)+'\n')
