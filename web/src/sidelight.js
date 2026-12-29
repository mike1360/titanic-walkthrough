import * as THREE from 'three'
import {faces} from './flats.js'

// Subtle moving reflections of actual glass on varnished panels, brass,
// china and wet tile. Keep the recorded sky and broad indirect illumination.
// Negative radius denotes the hot face of an open furnace or grate.
const windows=/^(pane|lead1|lead2|winl|glassA|glassB|bay|dayg\d*|skyg|litp)$/
const fires=/^fire2?$/
export function collectLights(id,group,herd,deck){
  if(/^(stairs2|boatdeck|prom[b-c]?|open3)$/.test(id))return []
  const all=[]
  function pane(g,m,n,room){
    if(!windows.test(n)&&!fires.test(n))return
    if(deck&&room==null)return
    const hot=fires.test(n)
    const add=(p,r)=>{
      if(all.some(v=>v.room===room&&v.p.distanceToSquared(p)<.035))return
      all.push({p,room,size:(hot?-1:1)*Math.min(1,Math.max(.11,r))})
    }
    if(hot){
      g.computeBoundingBox()
      const b=g.boundingBox.clone().applyMatrix4(m)
      // One material may contain a line of grates. Never put a fire
      // halfway between two distant openings.
      if(b.getSize(new THREE.Vector3()).length()<2.2)add(b.getCenter(new THREE.Vector3()),.42)
      else {
        const a=g.attributes.position
        for(let i=0;i<a.count;i++){
          const p=new THREE.Vector3().fromBufferAttribute(a,i).applyMatrix4(m)
          if(!all.some(v=>v.size<0&&v.p.distanceToSquared(p)<1.25))add(p,.32)
        }
      }
      return
    }
    for(const f of faces(g,m)){
      const p=f.at[0].clone().lerp(f.at[2],.5).applyMatrix4(m)
      if(deck){
        const r=deck.by.get(room)
        // No artificial light at internal glazed doors or mirrors.
        if(!r||Math.abs(p.x)<(id.startsWith('deckA')?5:7)||/CORR|STAIR/.test(r.k))continue
      }
      add(p,Math.sqrt(f.area/Math.PI))
    }
  }
  group.traverse(o=>{
    if(!o.isMesh||o.isInstancedMesh)return
    pane(o.geometry,o.matrix,o.userData.mat,o.parent?.userData.g)
  })
  for(const h of herd)for(const o of h.near){
    const n=o.userData.mat
    if(windows.test(n)||fires.test(n))for(const q of h.at)pane(o.geometry,q.m,n,deck?q.g:undefined)
  }
  return all
}
export function selectLights(lights,eye,room,night,out){
  for(const v of out)v.w=0
  if(!lights?.length)return
  const near=[]
  for(const l of lights){
    if((night&&l.size>0)||(l.room!=null&&l.room!==room))continue
    l.score=(l.p.distanceToSquared(eye)+1)/Math.abs(l.size)
    if(l.score>1120)continue
    let i=near.length
    while(i&&near[i-1].score>l.score)i--
    if(i<out.length){near.splice(i,0,l);if(near.length>out.length)near.pop()}
  }
  near.forEach(({p,size},i)=>out[i].set(p.x,p.y,p.z,size))
}

export const ports={value:Array.from({length:4},()=>new THREE.Vector4(0,0,0,0))}
export const sidelight=/* glsl */`
  for(int j=0;j<4;j++){
    float radius=uPorts[j].w;
    if(radius==0.)break;
    vec3 d=uPorts[j].xyz-vWp;
    float r2=radius*radius;
    float q=max(dot(d,d),.001);
    vec3 L=mat3(viewMatrix)*d*inversesqrt(q);
    float nl=saturate(dot(normal,L));
    if(nl<.001)continue;
    float omega=r2/(r2+q);
    vec3 source=radius>0.?vec3(.80,1.,1.29):vec3(2.1,.54,.091);
    float shade=smoothstep(.025,.68,bakedOcc);
    // Integrate a broad disc over the specular lobe. Surface roughness
    // spreads the same energy over a larger solid angle.
    float lobe=pow(material.roughness,4.);
    float cone=omega+1.9*lobe+.001;
    float miss=1.-dot(reflect(-V,normal),L);
    float highlight=exp2(-2.4*miss/cone)*omega/cone;
    vec3 F=material.specularColor+(vec3(1.)-material.specularColor)*pow(1.-saturate(dot(normal,V)),5.);
    reflectedLight.indirectSpecular+=source*(nl*highlight*(.46+1.54*shade))*F;
    irradiance+=source*nl*min(.78,omega*4.8)*(.15+.85*shade);
  }
`
