import {createRequire} from 'node:module'
import {readFileSync,existsSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const web=new URL('../web/',import.meta.url)
const {ash,ashRuns}=await import(new URL('src/ash.js',web))
const fromWeb=createRequire(new URL('package.json',web))
const THREE=await import(new URL('node_modules/three/build/three.module.js',web))
const {GLTFLoader}=await import(pathToFileURL(fromWeb.resolve('three/examples/jsm/loaders/GLTFLoader.js')))
const {MeshoptDecoder}=await import(pathToFileURL(fromWeb.resolve('three/examples/jsm/libs/meshopt_decoder.module.js')))
const features=new Map([[1320,[-45.3,-36.5,-6.75,-4.3]],[1525,[36.85,44.2,68.25,71.2]],[1565,[36.2,41.2,-6.55,-4.05]]])
let count=0,covered=0
for(let i=2;i<=6;i++){
  const id='boiler'+i
  const data=readFileSync(new URL('public/'+id+'/room.glb',web))
  const {scene:group}=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(Uint8Array.from(data).buffer,'')
  group.updateMatrixWorld()
  const points=[]
  group.traverse(o=>{
    if(!o.isMesh||!/^([tm])_iron/.test(o.material.name)||/^I_/.test(o.name))return
    const a=o.geometry.attributes.position,p=new THREE.Vector3()
    for(let k=0;k<a.count;k++){
      p.fromBufferAttribute(a,k).applyMatrix4(o.matrixWorld).divideScalar(.3048)
      if(p.y>=19.2&&p.y<20&&Math.abs(p.x)>25)points.push([p.x,-p.z,p.y])
    }
  })
  const solid=[],col=[]
  ash({id,group,solid,col,J:{},herd:[],patch:m=>m})
  assert.ok(solid.length>0 && solid.every(o=>o.userData.ashOutlet&&col.includes(o)))
  for(const [x,y,X,Y,label] of ashRuns[id]){
    const close=points.filter(([a,b,c])=>Math.hypot(a-x,b-y,c-19.6)<.335)
    assert.ok(close.length>=5,id+' pipe end '+x+' '+y)
    let inside=0,end=0,origin=0
    for(const mesh of solid){
      const positions=mesh.geometry.attributes.position
      for(let k=0;k<positions.count;k++){
        const a=positions.getX(k)/.3048,b=-positions.getZ(k)/.3048,c=positions.getY(k)/.3048
        if(Math.hypot(a-x,b-y,c-19.6)<.32)origin++
        if(Math.hypot(a-X,b-Y,c-(label?25.63:22.58))<.62)end++
        if(!label||c<23.5||c>=32)continue
        const [x0,x1,y0,y1]=features.get(label)
        if(a>x0&&a<x1&&b>y0&&b<y1)inside++
      }
    }
    assert.ok(origin>=10 && end>=10,'continuous ends in '+id)
    if(label){
      assert.ok(inside>25,'Missing geometry for F feature '+label)
      console.log('F',label,'contains',inside,'upper outlet vertices')
      covered++
    }
    count++
  }
}
assert.equal(count,10)
assert.equal(covered,3)
console.log('Matched all ten risers to decoded GLB pipe ends and three F plan outlines')
