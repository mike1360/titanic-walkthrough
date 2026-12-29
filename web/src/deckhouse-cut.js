// Permanent openings through painted doors and bulkheads. Work before the body
// BVH is built, so the visible opening and the walkable one are the same.
// Positions below use ship feet. Each point carries weights on its three GLB
// vertices so that baked light, grain, normal and colour continue at each jamb.
import * as THREE from 'three'

function subtract(poly, box) {
  const left=[]
  for(let axis=0;axis<3;axis++) for(const high of [false,true]){
    const sign=high?1:-1, limit=box[axis*2+Number(high)], inside=[], outside=[]
    for(let i=0;i<poly.length;i++){
      const a=poly[i], b=poly[(i+1)%poly.length]
      const from=(a[axis]-limit)*sign, to=(b[axis]-limit)*sign
      if(from<=0) inside.push(a)
      if(from>=0) outside.push(a)
      if(from*to<0){
        const t=from/(from-to), mid=a.map((v,j)=>v+(b[j]-v)*t)
        inside.push(mid)
        outside.push(mid)
      }
    }
    if(inside.length<3) return left.concat([poly])
    if(outside.length>=3) left.push(outside)
    poly=inside
  }
  return left
}

export function pierce(objects,boxes){
  const p=new THREE.Vector3()
  for(const obj of objects){
    const geo=obj.geometry, a=geo.attributes.position
    if(!a || !geo.index || obj.isInstancedMesh) continue
    geo.computeBoundingBox()
    const {min,max}=geo.boundingBox.clone().applyMatrix4(obj.matrixWorld)
    const relevant=boxes.filter(b=>max.x>=b[0]*.3048&&min.x<=b[1]*.3048&&-min.z>=b[2]*.3048&&-max.z<=b[3]*.3048&&max.y>=b[4]*.3048&&min.y<=b[5]*.3048)
    if(!relevant.length) continue
    const x=new Float32Array(a.count),y=new Float32Array(a.count),z=new Float32Array(a.count)
    for(let i=0;i<a.count;i++){
      p.fromBufferAttribute(a,i).applyMatrix4(obj.matrixWorld)
      x[i]=p.x/.3048; y[i]=-p.z/.3048; z[i]=p.y/.3048
    }
    const ids=geo.index.array, add=[], tris=[]
    let changed=false
    for(let i=0;i<ids.length;i+=3){
      const u=ids[i],v=ids[i+1],w=ids[i+2]
      const x0=Math.min(x[u],x[v],x[w]), x1=Math.max(x[u],x[v],x[w])
      const y0=Math.min(y[u],y[v],y[w]), y1=Math.max(y[u],y[v],y[w])
      const z0=Math.min(z[u],z[v],z[w]), z1=Math.max(z[u],z[v],z[w])
      let polys
      for(const b of relevant){
        if(x0>b[1]||x1<b[0]||y0>b[3]||y1<b[2]||z0>b[5]||z1<b[4])continue
        polys??=[[[x[u],y[u],z[u],1,0,0],[x[v],y[v],z[v],0,1,0],[x[w],y[w],z[w],0,0,1]]]
        polys=polys.flatMap(poly=>subtract(poly,b))
      }
      if(!polys){ tris.push(u,v,w);continue }
      changed=true
      for(const poly of polys){
        const start=a.count+add.length
        for(const q of poly)add.push([u,v,w,q])
        for(let j=2;j<poly.length;j++)tris.push(start,start+j-1,start+j)
      }
    }
    if(!changed) continue
    // Do not mutate a shared interleaved attribute, another mesh can use it.
    const g=new THREE.BufferGeometry()
    for(const [name,old] of Object.entries(geo.attributes)){
      const n=old.itemSize, values=new Float32Array((old.count+add.length)*n)
      let k=0
      for(let i=0;i<old.count;i++)for(let j=0;j<n;j++)values[k++]=old.getComponent(i,j)
      for(const [u,v,w,q] of add)for(let j=0;j<n;j++)
        values[k++]=old.getComponent(u,j)*q[3]+old.getComponent(v,j)*q[4]+old.getComponent(w,j)*q[5]
      g.setAttribute(name,new THREE.BufferAttribute(values,n))
    }
    if(!tris.length){ obj.visible=false; geo.setIndex([]); continue }
    g.setIndex(tris)
    obj.geometry=g
  }
}
