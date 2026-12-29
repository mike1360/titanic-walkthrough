// Make the new joinery in the same feet and axes as the ship's deck drawings.
// Batch parts by compartment and surface. In particular, studs and rivets do
// not cost a separate draw call. The shader, maps and lights belong to world.js.
import * as T from 'three'
const ft=.3048, pi=Math.PI
const palette={
  cream:['enamel',0xf3eee1,.55,0,'d_steel','d_steel_n',5],
  cream2:['paint',0xc4b599,.58],
  teak:['wood',0xf0dab3,.46,0,'ga_teak','ga_teak_n',3.5],
  satin:['varnish',0xeadacb,.34,0,'of_mahog',null,4],
  oak:['varnish',0xffeed9,.39,0,'of_oak',null,4],
  tile:['stone',0xe5d6c7,.45,0,'fs_tile6_green','fs_tile6_n',6],
  tread:['iron',0xa8a29a,.67,.29,'en_floor','en_floor_n',4],
  green:['paint',0x435957,.4,.17],
  iron:['iron',0x313b3c,.52,.55],
  casting:['paint',0x5a6c65,.45,.29],
  red:['paint',0x852f21,.42,.16],
  copper:['metal',0xe8a271,.34,.68,'ga_copper','ga_copper_n',2],
  brass:['metal',0xe3b671,.31,.76],
  steel:['metal',0xb3b9b6,.36,.76],
  china:['glaze',0xfaf6e9,.25,.04],
  navy:['enamel',0x1f3944,.33],
  canvas:['canvas',0xd4b47e,.77,0,'en_canvas','en_canvas_n',2],
  blue:['pile',0xffffff,.83,0,'of_moq','of_moq_n',1.4],
  linen:['linen',0xf2ebd8,.84],
  chart:['linen',0xffffff,.67,0,'of_chart',null,4],
  wool:['cloth',0x233243,.89],
  wine:['cloth',0x69292c,.77],
  rope:['canvas',0xc49d69,.81],
  bulb:['glaze',0xffefd5,.37,0],
  light:['glaze',0xcee3ff,.36,0],
}
const vec=(...args)=>new T.Vector3(...args)
const up=vec(0,0,1), cache=new Map()
function reuse(key,create){if(!cache.has(key))cache.set(key,create());return cache.get(key)}

export function yard(ctx){
  const materials=new Map(), solids=[], walks=[]
  const material=name=>{
    if(!materials.has(name)){
      const [kind,color,roughness,metalness=0,diffuse,normal]=palette[name]
      const params={color,roughness,metalness,vertexColors:true}
      if(diffuse)params.map=ctx.tex('tex/'+diffuse+'.jpg',true,true)
      if(normal){
        params.normalMap=ctx.tex('tex/'+normal+'.jpg',false,true)
        params.normalScale=new T.Vector2(.36,.36)
      }
      if(name==='bulb'||name==='light'){
        params.emissive=new T.Color(name==='bulb'?0xffd390:0xc4ddff)
        params.emissiveIntensity=name==='bulb'?4:1.8
      }
      const m=new T.MeshStandardMaterial(params)
      materials.set(name,ctx.patch(m,'vertex',null,null,'dh_'+name,{kind,sun:!!ctx.J.sun}))
    }
    return materials.get(name)
  }
  let store,room,floorZ,top,bulbs,windows,blocks,shades
  function start(i,base,ceil){
    store=new Map();room=i;floorZ=base;top=ceil;bulbs=[];windows=[];blocks=[];shades=[]
  }
  const axis=new T.Vector3(), spin=new T.Quaternion()
  const q=new T.Quaternion(), v=vec(), n=vec()
  function place(name,g,x,y,z,w,d,h,turn=0,scaleU=1,scaleV=1){
    if(!store.has(name))store.set(name,{p:[],n:[],a:[],t:[]})
    const {p,n:norm,a,t}=store.get(name), base=p.length/3
    const {position,normal,uv}=g.attributes
    if(typeof turn==='number')q.setFromAxisAngle(up,turn)
    else q.copy(turn)
    for(let i=0;i<position.count;i++){
      v.fromBufferAttribute(position,i).set(v.x*w,v.y*d,v.z*h).applyQuaternion(q)
      n.fromBufferAttribute(normal,i).set(n.x/w,n.y/d,n.z/h).normalize().applyQuaternion(q)
      p.push(v.x+x,v.y+y,v.z+z)
      norm.push(n.x,n.y,n.z)
      const repeat=palette[name][6]||1
      if(g.type==='BoxGeometry'){
        const nx=Math.abs(normal.getX(i))>.5, nz=Math.abs(normal.getZ(i))>.5
        scaleU=nx?d:w;scaleV=nz?d:h
        if(name==='chart')scaleU=scaleV=4
      }
      t.push(uv.getX(i)*scaleU/repeat,uv.getY(i)*scaleV/repeat)
    }
    for(const j of g.index.array)a.push(base+j)
  }
  function box(m,x,y,z,w,d,h,angle=0,subdivide=false){
    if(Math.min(w,d,h)<.0001)return
    const seg=[w,d,h].map(v=>subdivide?Math.ceil(v/(typeof subdivide==='number'?subdivide:.66)):1)
    place(m,reuse('box'+seg,()=>new T.BoxGeometry(1,1,1,...seg)),x,y,z+h/2,w,d,h,angle)
  }
  function rod(m,A,B,r,seg=10,r2=r){
    axis.subVectors(vec(...B),vec(...A))
    const length=axis.length()
    if(!length)return
    spin.setFromUnitVectors(up,axis.normalize())
    const ratio=r2/r, g=reuse('cylinder'+seg+'-'+ratio,()=>new T.CylinderGeometry(ratio,1,1,seg).rotateX(pi/2))
    place(m,g,(A[0]+B[0])/2,(A[1]+B[1])/2,(A[2]+B[2])/2,r,r,length,spin,2*pi*r,length)
  }
  function post(m,x,y,z,r,h,seg=16,r2=r){rod(m,[x,y,z],[x,y,z+h],r,seg,r2)}
  function bead(m,x,y,z,r,h=r,d=r){
    place(m,reuse('ball',()=>new T.SphereGeometry(1,10,7)),x,y,z,r,d,h)
  }
  function ring(m,x,y,z,r,t,normal=up){
    const ratio=t/r
    spin.setFromUnitVectors(up,normal)
    place(m,reuse('ring'+ratio,()=>new T.TorusGeometry(1,ratio,6,r>.32?28:16)),x,y,z,r,r,r,spin)
  }
  // Auxiliary shapes are used only to reserve walking cells. The body collides
  // against the actual meshes, including treads and the unobstructed doorways.
  function reserve(x,y,w,d,h=2){
    const b={x,y,w:w/2,d:d/2,h,z:floorZ}
    blocks.push(b);solids.push(b)
  }
  function contact(x,y,z,rx,ry=rx,strength=.65){
    shades.push({x,y,z,rx,ry,strength})
  }
  function floor(x0,x1,y0,y1,m='tread',z=floorZ){
    box(m,(x0+x1)/2,(y0+y1)/2,z-.12,x1-x0,y1-y0,.12,0,true)
    walks.push([x0,x1,y0,y1,z])
  }
  function lamp(x,y,z=top-.39,formal=false){
    const r=formal?.38:.22
    post('brass',x,y,z+.12,.08,top-z-.11)
    post('brass',x,y,top-.12,r*.77,.09,20,r)
    post(formal?'brass':'green',x,y,z+.08,r*1.18,.15,24,r*.55)
    bead('bulb',x,y,z,r,r*.63)
    ring('brass',x,y,z+.09,r*1.16,.022)
    if(!formal)for(const a of [-1,1])rod('iron',[x-.23,y+a*.08,z+.085],[x+.23,y+a*.08,z+.085],.011)
    bulbs.push([x,y,z])
  }
  // Frosted lights fitted to the inside of the arched openings in the shell.
  function daylight(x,y,z){windows.push([x,y,z])}
  function sash(x,y,dx,dy,z=floorZ+3.03){
    const p=(h,r=0)=>[x+dx*h-dy*r,y+dy*h+dx*r]
    const slat=(m,c,k,w,d,h,off)=>box(m,...p(c,off),z+k,w,d,h,Math.atan2(dy,dx))
    slat('satin',0,-.14,2.54,.13,3.73,.01)
    slat('light',0,0,2.24,.08,3.44,.10)
    for(const u of [-1.14,0,1.14])slat('oak',u,-.04,.083,.125,3.54,.16)
    for(const k of [0,1.85,2.82,3.42])slat('oak',0,k,2.37,.12,.083,.16)
    slat('satin',0,-.12,2.8,.44,.12,.16)
    for(const u of [-1,1])slat('brass',u,1.63,.082,.09,.25,.24)
    daylight(x,y,z+1.7)
  }
  // Per-vertex ambient light from lamps and windows. Floor and wall subdivisions
  // let the light fall away below equipment and inside corners without a bake.
  function finish(){
    for(const [name,{p,n,a,t}] of store){
      const colors=new Float32Array(p.length)
      for(let k=0;k<p.length;k+=3){
        const x=p[k],y=p[k+1],z=p[k+2], nx=n[k],ny=n[k+1],nz=n[k+2]
        const fill=(px,py,pz,r)=>{
          const dx=px-x,dy=py-y,dz=pz-z, dist=dx*dx+dy*dy+dz*dz
          return (.22+.78*Math.max(0,(dx*nx+dy*ny+dz*nz)/Math.sqrt(.01+dist)))/(1+dist/r)
        }
        let warm=.246+.095*nz, cool=.12
        for(const l of bulbs)warm+=1.57*fill(l[0],l[1],l[2],15)
        for(const w of windows)cool+=2.68*fill(w[0],w[1],w[2],23)
        let occl=1-.31*Math.exp(-4*Math.max(0,z-floorZ))
        if(nz>.75&&z<floorZ+.12){
          let shade=1
          for(const b of blocks){
            const a=Math.max(0,Math.abs(x-b.x)-b.w), c=Math.max(0,Math.abs(y-b.y)-b.d)
            shade=Math.min(shade,1-.62*Math.exp(-2.2*(a*a+c*c)))
          }
          occl*=shade
        }
        if(nz>.93&&shades.length&&['teak','oak','linen','wine'].includes(name)){
          let darkness=0
          for(const b of shades){
            if(Math.abs(z-b.z)>.024)continue
            const dx=(x-b.x)/b.rx, dy=(y-b.y)/b.ry
            darkness=Math.max(darkness,b.strength*Math.exp(-1.05*(dx*dx+dy*dy)))
          }
          occl*=1-darkness
        }
        colors[k]=Math.sqrt((warm*1.12+cool*.82)*occl/6)
        colors[k+1]=Math.sqrt((warm*.86+cool*.98)*occl/6)
        colors[k+2]=Math.sqrt((warm*.57+cool*1.25)*occl/6)
        p[k]=x*ft;p[k+1]=z*ft;p[k+2]=-y*ft
        n[k+1]=nz;n[k+2]=-ny
      }
      const g=new T.BufferGeometry()
      for(const [key,arr,size] of [['position',p,3],['normal',n,3],['uv',t,2],['color',colors,3]])
        g.setAttribute(key,new T.Float32BufferAttribute(arr,size))
      g.setIndex(a)
      const o=new T.Mesh(g,material(name))
      o.name='Deckhouse-'+room+'-'+name
      o.userData.deckhouse=room;o.userData.mat='dh_'+name
      ctx.group.add(o);ctx.solid.push(o);ctx.col.push(o)
      if(name==='bulb')ctx.glow.push(o)
    }
  }
  return {start,finish,place,box,rod,post,bead,ring,reserve,contact,floor,lamp,sash,daylight,walks,solids}
}

// Append cells rather than renumbering the store of 67,205 places and links.
// Existing ladders, handrails, roof scrambles and body bounds remain intact.
export function extendNav(buf,walks,solids){
  const [n,hops,c100,reserved]=new Int32Array(buf,0,4), c=c100/100
  const prior=new Int16Array(buf,16,n*4)
  const occupied=new Set()
  for(let k=0;k<n*4;k+=4)if(prior[k+2]>=-10&&prior[k+2]<=175)
    occupied.add(prior[k]*4096+prior[k+1])
  const rows=[]
  for(const [x0,x1,y0,y1,z] of walks){
    for(let i=Math.ceil(x0/c);i<=x1/c;i++) for(let j=Math.ceil(y0/c);j<=y1/c;j++){
      const key=i*4096+j
      if(occupied.has(key))continue
      const x=i*c,y=j*c
      if(solids.some(b=>{
        if(b.z>z+5.6||b.z+b.h<z+1.12)return false
        const u=Math.max(Math.abs(x-b.x)-b.w,0),v=Math.max(Math.abs(y-b.y)-b.d,0)
        return u*u+v*v<.56
      }))continue
      rows.push(i,j,Math.round(z*50),0);occupied.add(key)
    }
  }
  const count=n+rows.length/4,out=new ArrayBuffer(16+8*(count+hops))
  new Int32Array(out,0,4).set([count,hops,c100,reserved])
  new Int16Array(out,16,n*4).set(prior)
  new Int16Array(out,16+n*8,rows.length).set(rows)
  new Int32Array(out,16+count*8,hops*2).set(new Int32Array(buf,16+n*8,hops*2))
  return out
}
