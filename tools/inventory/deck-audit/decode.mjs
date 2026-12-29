// Decode the same compressed models as the browser. Use the room ID
// convention in web/src/heavy.js and instance names from web/src/world.js.
import { readFileSync, writeFileSync, readdirSync } from 'node:fs'
import { resolve, dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
const out=dirname(fileURLToPath(import.meta.url))
const repo=resolve(process.argv[2] || join(out,'../../..'))
const pub=join(repo,'web/public')
const three=pathToFileURL(join(repo,'web/node_modules/three/examples/jsm/')).href
const {GLTFLoader}=await import(three+'loaders/GLTFLoader.js')
const {MeshoptDecoder}=await import(three+'libs/meshopt_decoder.module.js')
const loader=new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
const models={}
for (const space of readdirSync(pub).filter(k=>/^deck[A-GO]\d+$/.test(k)).sort()) {
  const data=readFileSync(join(pub,space,'room.glb'))
  const {scene}=await loader.parseAsync(data.buffer.slice(data.byteOffset,data.byteOffset+data.byteLength),'')
  scene.updateMatrixWorld()
  const model=models[space]={static:{},templates:{},materials:[],collider:0}
  const materials=new Set()
  scene.traverse(o=>{
    if(!o.isMesh)return
    const {geometry:g, material:m}=o
    const mat=m.name.replace(/^[tmec]_/,'').replace(/\.\d+$/,'')
    const {position:p,uv2:w}=g.attributes, ix=g.index?.array
    const count=ix?.length??p.count
    if(!count||count%3) throw Error('invalid triangles '+space+' '+o.name)
    if(m.name.startsWith('c_')){model.collider+=count/3;return}
    materials.add(mat)
    const im=o.name.match(/^I_(.+?)(_?~|_far)?__/) || o.parent?.name.match(/^I_(.+?)(_?~|_far)?__/)
    if(im){
      if(im[2])return
      const t=model.templates[im[1]]??={triangles:0,bounds:[Infinity,Infinity,Infinity,-Infinity,-Infinity,-Infinity],fallback:''}
      if(['dk_box','dk_white','dk_bulb'].includes(mat)) t.fallback=mat
      t.triangles+=count/3
      if(!g.boundingBox) g.computeBoundingBox()
      const b=g.boundingBox.clone().applyMatrix4(o.matrixWorld), v=t.bounds
      for(const [i,axis] of ['x','y','z'].entries()){
        v[i]=Math.min(v[i],b.min[axis]/.3048);v[i+3]=Math.max(v[i+3],b.max[axis]/.3048)
      }
      return
    }
    for(let i=0;i<count;i+=3) {
      const r=Math.max(0,Math.min(2047,Math.floor(w.getX(ix?ix[i]:i)*2048)))
      const q=model.static[r]??={triangles:0,materials:{}}
      q.triangles++
      q.materials[mat]=(q.materials[mat]||0)+1
    }
  })
  model.materials=Array.from(materials).sort()
  console.log(space,Object.keys(model.static).length,Object.keys(model.templates).length)
}
writeFileSync(join(out,'geometry.json'),JSON.stringify(models))
