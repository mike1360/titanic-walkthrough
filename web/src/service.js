import {fitBathDoor} from './bath-door.js'
import {fitEngineerDoor,fitEngineerStair} from './engineer-stair.js'
import plan from './accommodation.json' with {type:'json'}

// Exterior doors are part of the steel shell. Change sections behind the
// closed leaves, without cutting a passenger passage through the bulkhead.
export const stores = [1,-1].map((side,i) => {
  const room=4+i, outside=[side*15.7,-431,-27.5]
  const inside=[side*12.09,-425.04,0]
  const face={store:room,c:i?[-12.87,-425.63,0]:[11.82,-427.25,0],w:1.91,h:6.3,n:i?[.84,.5426,0]:[0,1,0]}
  const [x,y]=face.c
  return {room,inbound:{
    name:(i?'Port':'Starboard')+' deck store', at:[side*14,-429,-23.9],
    from:outside,to:'deckC5', arrive:[...inside,side*-.14,-.49]
  },outbound:{
    room, name:'Out to the well deck', at:[x+.28*face.n[0],y+.28*face.n[1],3.65],
    from:inside,to:'boatdeck', arrive:[...outside,-side*2.4,0],face
  }}
})

// Every array here is local to a fresh section load. Keep all original
// structural pieces, lights and door instance indices. Sample the baked
// indirect light of the old fitting, not a bright white default.
export function applyLayouts(id,J) {
  fitBathDoor(id,J)
  if(id==='deckE5')fitEngineerDoor(J)
  // deckkit.py fallback for the iron ladders, beyond the decorated cabins.
  if(J.mats?.dk_box && Object.keys(J.inst||{}).some(n=>/^stair_fl_(stern|bow|elec|tu[abn]|bh6)/.test(n)))
    Object.assign(J.mats.dk_box,{k:'iron',col:[.105,.102,.098],metal:.47,rough:.38})
  if(id==='deckE1'){
    // Face the existing wall rail out into the doorway of the shallow recess.
    const p=J.inst.hookrail_c.find(p=>p[7]===30)
    p.splice(0,4,-25.51,130.64,0,90)
  }
  for(const {basis,r,items} of plan[id]||[]){
    if(basis!=='fitted')continue
    const colors={}
    for(const [n,all] of Object.entries(J.inst)) {
      if(!/^(bunk_|locker$|hooks_t$|seat_t$|ws_t$|bed_mah$)/.test(n))continue
      for(let i=all.length-1;i>=0;i--){
        const p=all[i]
        if(p[7]!==r)continue
        colors[n.split('_')[0]]=p.slice(4,7)
        const b=solid(n,p)
        if(b)(J.oldSolids??=[]).push(b)
        all.splice(i,1)
      }
    }
    for(const [name,x,y,deg,l,d] of items){
      const c=colors[name.split('_')[0]]||colors.bunk
      const p=[x,y,0,deg,...c,r]
      p.fit=[l,1,d]
      const b=solid(name,p)
      if(b)(J.newSolids??=[]).push(b)
      J.inst[name].push(p)
    }
  }
  return J
}

// deckfin.py emits a six-sided walking solid for each item. The original
// boxes are in unscaled ship feet, with the conversion on the mesh node.
function solid(name,at){
  const [x,y,,a]=at,t=a*Math.PI/180
  if(name==='hooks_t')return
  const [w,d,h]=name.startsWith('bunk_')?[6.2,2.25,name==='bunk_iron'?5.5:5.1]:
    ({ws_t:[1.5,1.42,4.6],locker:[1,1.5,6.2],seat_t:[2,1.25,2.95],bed_mah:[6.6,3.1,3.4]})[name]
  const width=w*(at.fit?.[0]||Number(name.match(/_L(\d+)/)?.[1]||100)/100)
  const depth=d*(at.fit?.[2]||Number(name.match(/x(\d+)/)?.[1]||100)/100)
  return {at,w:width,d:depth,h,cx:x-Math.sin(t)*depth/2,cy:y+Math.cos(t)*depth/2}
}
export function refitSolids(J,scene,T){
  if(J.engineerLanding)fitEngineerStair(J.engineerLanding,scene)
  if(!J.newSolids)return
  const mesh=scene.getObjectByProperty('name','SOLID')||scene.children.find(m=>m.material?.name==='c_solid')
  let o=mesh
  if(!o?.geometry)scene.traverse(m=>{if(m.material?.name==='c_solid')o=m})
  if(!o?.geometry)throw Error('No original walking solids')
  const g=o.geometry,pos=g.attributes.position,ix=g.index,keep=[]
  const old=J.oldSolids.slice()
  for(let i=0;i<ix.count;i+=36){
    let l=Infinity,r=-Infinity,a=Infinity,b=-Infinity
    for(let j=0;j<36;j++){
      const n=ix.getX(i+j),x=pos.getX(n),y=-pos.getZ(n)
      l=Math.min(l,x);r=Math.max(r,x);a=Math.min(a,y);b=Math.max(b,y)
    }
    const x=(l+r)/2, y=(a+b)/2
    const k=old.findIndex(q=>Math.hypot(x-q.cx,y-q.cy)<.14)
    if(k>=0)old.splice(k,1)
    else for(let j=0;j<36;j++)keep.push(ix.getX(i+j))
  }
  if(old.length)console.warn('Unmatched old walking solids',J.deck,JSON.stringify(old.map(q=>q.at.slice(0,2))))
  const verts=Array.from({length:pos.count},(_,i)=>[pos.getX(i),pos.getY(i),pos.getZ(i)]).flat()
  for(const {at:[x,y,z,deg],w,d,h} of J.newSolids){
    const i=verts.length/3,t=deg*Math.PI/180,c=Math.cos(t),s=Math.sin(t)
    for(const v of [0,h])for(const [u,f] of [[-w/2,0],[w/2,0],[w/2,d],[-w/2,d]])
      verts.push(x+u*c-f*s,z+v,-(y+u*s+f*c))
    for(const [a,b,c,d] of [[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
      keep.push(i+a,i+b,i+c,i+a,i+c,i+d)
  }
  const geo=new T.BufferGeometry()
  geo.setAttribute('position',new T.Float32BufferAttribute(verts,3))
  geo.setIndex(keep)
  o.geometry=geo
  g.dispose()
}
