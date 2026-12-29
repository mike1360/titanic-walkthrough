import * as THREE from 'three'
import plan from './outfit-plan.json' with {type:'json'}
import materials from './outfit-materials.json' with {type:'json'}

// Fold in the catalogue before world.js builds instance herds, room visibility,
// swinging leaves, lighting, the click BVH and the player's walking solids.
export async function outfit(id,J,g,k) {
  const rows=plan[id]
  if(!rows)return
  const extra=await k.model('outfit/'+id+'.glb')
  const replace=new Set(rows.flatMap(row=>row.replacements.map(p=>p.model)))
  if(replace.size){
    const old=[]
    g.scene.traverse(o=>{
      if(!o.isMesh)return
      const im=o.name.match(/^I_(.+?)(_?~|_far)?__/)||o.parent?.name.match(/^I_(.+?)(_?~|_far)?__/)
      if(im&&replace.has(im[1]))old.push(o)
    })
    for(const o of old)o.removeFromParent()
  }
  // Safe anchors, hinge pivots, door light readings and swing limits stay untouched.
  for(const q of rows)for(const p of q.trim?[...q.placements,q.trim]:q.placements){
    const tint=p.model==='stair_locker'?[.43,.38,.33]:p.model==='lounger'?[1.85,1.765,1.696]:id==='deckB2'?[1.08,1.065,1.05]:[1,1,1]
    const at=J.inst['of_'+p.model]??=[]
    at.push([...p.pose,...tint,q.room_id])
  }
  extra.scene.traverse(o=>{
    if(!o.isMesh||o.material.name.startsWith('c_'))return
    const name=o.material.name.slice(2).replace(/\.\d+$/,'')
    J.mats[name]=materials[name]
  })
  g.scene.add(extra.scene)
  J.outfit=rows
}

// Keep daylight, lamps and the baked shadows of the original panelling. Only
// the walls of B2's two private promenades have roughcast between the beams.
// The ceiling, windows, trim and adjacent suites keep their own finishes.
function roughcast(group){
  for(const wall of group.children){
    if(!/^sf_(white|wh|wb)$/.test(wall.userData.mat)||!wall.material.lightMap)continue
    const base=wall.material, m=wall.material=base.clone()
    m.from=base
    m.customProgramCacheKey=()=>base.customProgramCacheKey()+'-roughcast'
    m.onBeforeCompile=s=>{
      base.onBeforeCompile(s)
      s.fragmentShader=s.fragmentShader.replace('#include <normal_fragment_maps>',`
        #include <normal_fragment_maps>
        if(vWp.y < 2.50){
          vec3 cell=floor(vWp*280.);
          float chip=fract(52.982*fract(dot(cell,vec3(.06711,.00583,.03831))));
          diffuseColor.rgb*=vec3(.535,.469,.382)*(.91+.18*chip);
          roughnessFactor=.88;
          normal=normalize(normal+(chip-.5)*.118*vec3(1.,.84,.53));
        }
      `)
    }
  }
}

// Soft contact where added fittings meet the original floor. The room light maps
// predate them. Build one indexed, vertex-faded mesh per visible room, with no
// new render targets, image downloads or extra walking geometry.
function contact(pieces){
  const positions=[],colours=[],index=[]
  const clamp=t=>Math.max(0,Math.min(1,t))
  for(const p of pieces){
    const [x,y,z,deg]=p.pose,[w,d]=p.size
    if(z>.1)continue
    const a=deg*Math.PI/180,c=Math.cos(a),s=Math.sin(a)
    const point=(u,v,alpha)=>{
      positions.push((x+c*u-s*v)*.3048,.0025,-(y+s*u+c*v)*.3048)
      colours.push(.006,.003,.001,alpha)
    }
    const leggy=/^(chair|settle|table|lounger|bunk)/.test(p.model)
    const shade=(dx,dy,u,v,alpha,ellipse)=>{
      const n=12,first=positions.length/3
      for(let i=0;i<=n;i++)for(let j=0;j<=n;j++){
        const t=i*2/n-1,r=j*2/n-1
        const edge=ellipse?Math.hypot(r,t):Math.hypot(Math.max(0,Math.abs(r)-.63),Math.max(0,Math.abs(t)-.63))/.37
        const k=clamp(1-edge)
        point(dx+t*u,dy+r*v,alpha*k*k*(3-2*k))
        if(i<n&&j<n){
          const q=first+i*(n+1)+j
          index.push(q,q+n+1,q+1,q+1,q+n+1,q+n+2)
        }
      }
    }
    if(leggy){
      shade(0,0,w*.765,d*.825,.32,true)
      for(const dx of [-1,1])for(const dy of [-1,1])shade(dx*w*.36,dy*d*.365,.41,.36,.29,true)
    } else if(/^palm/.test(p.model))shade(0,0,1.29,1.10,.48,true)
    else shade(0,0,w*.53+.247,d*.53+.268,.47,false)
  }
  if(!index.length)return
  const geo=new THREE.BufferGeometry()
  geo.setAttribute('position',new THREE.Float32BufferAttribute(positions,3))
  geo.setAttribute('color',new THREE.Float32BufferAttribute(colours,4))
  geo.setIndex(index)
  const mat=new THREE.MeshBasicMaterial({transparent:true,vertexColors:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1,polygonOffsetUnits:-1})
  const o=new THREE.Mesh(geo,mat)
  o.name='Floor contact'
  o.raycast=()=>{}
  return o
}
export function finishOutfit(deck,J){
  for(const row of J.outfit||[]){
    const group=deck.groups.get(row.room_id)
    if(!group)continue
    if(row.trim?.model.startsWith('frame_'))roughcast(group)
    const shadow=contact(row.placements)
    if(shadow)group.add(shadow)
  }
}
