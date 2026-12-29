// Ten See ash ejectors. Each iron hopper, water jet, feed valve, pressure dial
// and rising pipe below G is in the original model (_boilers.py, ejectors).
// Carry the bare ends into their hull sleeves. No new room, ladder or door.
// The upper bends are conjectural. The three F labels mark enclosed machinery.
import {Vector3} from 'three'
import {yard} from './deckhouse-kit.js'

// Coordinates in feet from the stokehold floor. Each row starts with the two
// ends from _boilers.py, followed by the port and starboard sleeves. On three
// risers, the elbows turn inside the F plan footprints.
export const ashRuns={
  boiler2:[[-36.5,-159.15,-44.9,-159.15],[34.4,-159.15,44.9,-159.15]],
  boiler3:[[-33.4,-98.8,-45.5,-98.8],[34.05,-98.8,45.5,-98.8]],
  boiler4:[[-33.4,-6.8,-45.13,-5.54,1320],[33.75,-6.8,41.06,-5.45,1565]],
  boiler5:[[-33.4,17.9,-44.45,17.9],[34.05,17.9,44.45,17.9]],
  boiler6:[[-30.6,72.45,-41.87,72.45],[36,72.45,41.91,69.85,1525]]
}
export function ash(ctx){
  const runs=ashRuns[ctx.id]
  if(!runs)return
  const k=yard(ctx), old=ctx.solid.length
  k.start('ash',0,30)
  for(const [x,y,X,Y,label] of runs){
    const s=Math.sign(x), z=label?25.63:22.58
    const tip=label===1525?39.36:label===1565?38.72:label===1320?-38.98:X-s*3.05
    const first=[x,y,19.6], elbow=[tip,Y,z-.81],out=[tip+s*.69,Y,z],end=[X,Y,z]
    const pipe=(a,b)=>k.rod('iron',a,b,.304,16)
    const collar=(a,b,t,r=.48)=>{
      const A=new Vector3(...a),B=new Vector3(...b)
      const axis=B.clone().sub(A).normalize()
      const u=new Vector3().crossVectors(axis,new Vector3(0,1,0)).normalize(), v=new Vector3().crossVectors(axis,u)
      const c=A.lerp(B,t),p=d=>c.clone().addScaledVector(axis,d).toArray()
      k.rod('iron',p(-.105),p(.105),r,24)
      k.ring('steel',...p(-.076),r,.016,axis)
      for(let i=0;i<8;i++){
        const a=i*Math.PI/4,Q=c.clone().addScaledVector(u,(r-.064)*Math.cos(a)).addScaledVector(v,(r-.064)*Math.sin(a))
        k.rod('casting',Q.clone().addScaledVector(axis,-.155).toArray(),Q.addScaledVector(axis,.155).toArray(),.049,6)
      }
    }
    pipe(first,elbow);pipe(elbow,out);pipe(out,end)
    for(const p of [first,elbow,out])k.bead('iron',...p,.31)
    collar(first,elbow,.058)
    collar(first,elbow,.75)
    collar(out,end,.88,.67)
    k.rod('casting',[X-s*.22,Y,z],end,.59,24)
  }
  k.finish()
  for(const obj of ctx.solid.slice(old)){
    obj.name=obj.name.replace('Deckhouse-ash','See-ejector')
    delete obj.userData.deckhouse
    obj.userData.ashOutlet=true
  }
}
