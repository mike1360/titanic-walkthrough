// Ship feet. A model faces +y. Its back is against the bulkhead, left to right is -x.
import {createRequire} from 'node:module'
import {existsSync} from 'node:fs'
export const web = new URL('../../'+(process.env.WEB || ('web'))+'/',import.meta.url)
export const requireWeb = createRequire(web)
export const T = await import(new URL('node_modules/three/build/three.module.js',web))
const {RoundedBoxGeometry} = await import(new URL('node_modules/three/examples/jsm/geometries/RoundedBoxGeometry.js',web))
const {Vector3:V,Quaternion:Q} = T
const mat=(k,col,rough,metal,tex,nrm,ns=.5)=>({k,col,rough,metal,tex,nrm,ns})
export const paint={
  nickel:mat('metal',[.53,.52,.47],.28,.82), iron:mat('metal',[.055,.058,.063],.47,.53,undefined,'k_iron_n.jpg',.27),
  copper:mat('metal',[.64,.245,.118],.32,.78), brass:mat('metal',[.72,.465,.166],.29,.84),
  green:mat('enamel',[.027,.118,.083],.32,.14), crimson:mat('enamel',[.27,.028,.011],.38,.09),
  ink:mat('enamel',[.022,.035,.041],.29,.21), black:mat('metal',[.009,.009,.011],.48,.23),
  china:mat('enamel',[.77,.77,.69],.28,0), zinc:mat('metal',[.39,.42,.45],.49,.57,'tu_galv.jpg','tu_galv_n.jpg',.42),
  slate:mat('metal',[.13,.11,.115],.43,.16,'dy_slate.jpg'), dial:mat('enamel',[1,1,1],.52,0,'k_gauge.jpg'),
  meter:mat('enamel',[1,1,1],.56,0,'dy_dials.jpg'), kersey:mat('cloth',[.4,.3,.16],.87,0,'c_cover.jpg'),
  linen:mat('cloth',[.76,.72,.68],.91,0,'c_linen.jpg','c_linen_n.jpg',.53), stripe:mat('cloth',[.10,.15,.23],.79,0),
  deal:mat('wood',[.44,.28,.17],.61,0,'fc_deal.jpg','fc_pine_n.jpg',.43), pine:mat('wood',[.51,.34,.18],.43,0,'fc_pine.jpg','fc_pine_n.jpg',.58),
  dark:mat('wood',[.16,.095,.076],.50,0,'ff_walnut.jpg','oak_n.jpg',.5), rope:mat('cloth',[.245,.184,.105],.81,0),
  paper:mat('cloth',[.62,.51,.32],.84,0), tan:mat('cloth',[.35,.28,.17],.8,0),
  coal:mat('iron',[.025,.023,.021],.62,.24,'k_coal.jpg','k_coal_n.jpg',1.2),
  coke:mat('iron',[.106,.095,.079],.86,.04,undefined,'k_coal_n.jpg',.83),
  ash:mat('iron',[.18,.156,.139],.88,.05,undefined,'k_coal_n.jpg',.93)
}
export const parts = []
export const pi=Math.PI
const Y=new V(0,1,0),Z=new V(0,0,1)
export function add(m,g,x=0,y=0,z=0) {
  if(!paint[m])throw Error(m)
  g.translate(x,y,z)
  parts.push([m,g])
  return g
}
export function block(m,x,y,z,w,d,h,r=0) {
  const g=r?new RoundedBoxGeometry(w,d,h,1,r):new T.BoxGeometry(w,d,h)
  // Keep planed timber grain running with the longest face.
  if(paint[m].tex) {
    const uv=g.attributes.uv, p=g.attributes.position, n=g.attributes.normal
    for(let i=0;i<uv.count;i++) {
      const a=Math.abs(n.getX(i)), b=Math.abs(n.getY(i)), c=Math.abs(n.getZ(i))
      const ax=a>b&&a>c?1:0, ay=c>a&&c>b?1:2
      const u=(p.getComponent(i,ax)+x*.34)/1.45, v=(p.getComponent(i,ay)+z*.27)/1.45
      if(([w,d,h][ax]>[w,d,h][ay])!==(m==='dark'))uv.setXY(i,v,u);else uv.setXY(i,u,v)
    }
  }
  return add(m,g,x,y,z)
}
export function ell(m,x,y,z,w,d=w,h=w,n=12) {
  return add(m,new T.SphereGeometry(1,n,Math.max(4,n/2)).scale(w,d,h),x,y,z)
}
export function tube(m,p,q,r,n=12,to=r,open=false) {
  const a=new V(...p),b=new V(...q),mid=a.clone().lerp(b,.5),delta=b.sub(a)
  const g=new T.CylinderGeometry(to,r,delta.length(),n,1,open)
  g.applyQuaternion(new Q().setFromUnitVectors(Y,delta.normalize()))
  return add(m,g,...mid)
}
export const up=(m,x,y,z1,z2,r,n,to,open)=>tube(m,[x,y,z1],[x,y,z2],r,n,to,open)
export const cross=(m,x1,x2,y,z,r,n,to)=>tube(m,[x1,y,z],[x2,y,z],r,n,to)
export const face=(m,x,y1,y2,z,r,n,to)=>tube(m,[x,y1,z],[x,y2,z],r,n,to)
export function ring(m,x,y,z,r,w,axis='z',n=20,arc=pi*2) {
  const g=new T.TorusGeometry(r,w,6,n,arc)
  if(axis==='y')g.rotateX(pi/2)
  if(axis==='x')g.rotateX(pi/2).rotateZ(pi/2)
  return add(m,g,x,y,z)
}
export function bend(m,points,r) {
  return add(m,new T.TubeGeometry(new T.CatmullRomCurve3(points.map(q=>new V(...q))),points.length*3,r,8))
}
export function wheel(x,y,z,r,m='crimson',spokes=5) {
  face('brass',x,y-r*.64,y+r*.12,z,r*.22)
  face('nickel',x,y+r*.12,y+r*.23,z,r*.133,6)
  ring(m,x,y,z,r,.084*r,'y',30)
  for(let i=0;i<spokes;i++) {
    const a=i*2*pi/spokes+.32
    tube(m,[x,y,z],[x+r*Math.sin(a),y,z+r*Math.cos(a)],r*.079,7,r*.057)
  }
}
export function instrument(x,y,z,r,atlas=-1) {
  face('iron',x,y-.083,y+.075,z,r*1.14,24)
  ring('brass',x,y+.075,z,r*1.047,r*.094,'y',32)
  const g=new T.CircleGeometry(r,32).rotateX(pi/2).rotateZ(pi)
  const uv=g.attributes.uv
  for(let i=0;i<uv.count;i++) {
    const u=uv.getX(i),v=1-uv.getY(i)
    uv.setXY(i,atlas<0?u:(atlas+u)/4,atlas<0?v:v/2)
  }
  add(atlas<0?'dial':'meter',g,x,y+.08,z)
}
export function bolts(x,y,z,r,count=10,w=.032) {
  for(let i=0;i<count;i++){
    const a=(i+.5)*2*pi/count
    up('nickel',x+r*Math.sin(a),y+r*Math.cos(a),z,z+1.2*w,w,6)
  }
}
export function valve(x,y,z,r=.12) {
  ell('brass',x,y,z,r*1.4,r*1.7,r*1.62)
  for(const side of [-1,1]){
    const h=z+side*2.62*r
    up('green',x,y,h-.44*r,h+.44*r,r*1.83,16)
    bolts(x,y,h+.44*r,r*1.52,8,.029)
  }
  face('nickel',x,y,y+.34,z,r*.63)
  wheel(x,y+.4,z,.31)
}
