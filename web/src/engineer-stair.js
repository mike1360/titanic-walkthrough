import * as THREE from 'three'
import {pierce} from './deckhouse-cut.js'

// The Shipbuilder (1911), plate IV, and Beveridge, Titanic E Deck:
// a door in the inboard wall under the engineers’ office opens onto the
// stair landing. Dimensions, finish and travel are fitted to this model.
// Keep the stair well to F and its portal untouched.
const x0=-31.335, x1=-30.47, y=-266.55, width=2.4
export function fitEngineerDoor(J){
  const door=J.doors.find(d=>d.a===63 && d.b===35)
  if(!door || J.engineerLanding)return
  J.engineerLanding={...door}
  const s='door_c', i=J.inst[s].length
  // As at the adjoining office, put the hinge on the inside face.
  // Limit the turn to leave the handle clear of the after bulkhead.
  J.inst[s].push([x0-.09,y-1.19,0,90,.8,.81,.82,door.r])
  J.sides[s].push([[.43,.44,.45],[.29,.29,.3]])
  Object.assign(door,{x:(x0+x1)/2,y,u:[0,1],w:width,k:'door',sw:[J.swing.length]})
  J.swing.push({s,i,t:84/95,w:2.38})
}

// Reuse the steel jambs, lintel and walnut sill, including their baked
// light. Deck sections tag each vertex with its draw group in uv2.
function turnFrame(mesh,old){
  const geo=mesh.geometry, {position:p,normal:n,uv2}=geo.attributes
  const depth=1.09, mid=-268.395
  for(let i=0;i<p.count;i++){
    if(Math.floor(uv2.getX(i)*2048)!==old.r)continue
    const u=(p.getX(i)-old.x)/old.w, v=(-p.getZ(i)-mid)/depth
    p.setXYZ(i,(x0+x1)/2-v*(x1-x0),p.getY(i),-(y+u*width))
    n.setXYZ(i,n.getZ(i),n.getY(i),-n.getX(i))
  }
  geo.computeBoundingBox()
  geo.computeBoundingSphere()
}

function closeAft(old){
  // Fit behind the two original architraves. The panel is also a walking
  // solid, visible from both rooms through the door's shared draw group.
  const g=new THREE.BoxGeometry(old.w+.04,old.h+.02,1.11)
  g.translate(old.x,old.h/2,268.395)
  const {position:p}=g.attributes, uv=[], colours=[]
  for(let i=0;i<p.count;i++){
    uv.push((old.r+.5)/2048,0)
    const light=.18+.021*p.getY(i)
    colours.push(light,light,light*1.02)
  }
  g.setAttribute('uv2',new THREE.Float32BufferAttribute(uv,2))
  g.setAttribute('color',new THREE.Float32BufferAttribute(colours,3))
  const panel=new THREE.Mesh(g,new THREE.MeshStandardMaterial())
  panel.material.name='t_fc_steel'
  panel.scale.setScalar(.3048)
  return panel
}

export function fitEngineerStair(old,scene){
  scene.updateMatrixWorld(true)
  const walls=[]
  scene.traverse(o=>{
    if(!o.isMesh || /^I_/.test(o.name) || /^I_/.test(o.parent.name))return
    if(o.name==='dk_sill' || o.name==='dk_steel')turnFrame(o,old)
    else walls.push(o)
  })
  // Cut both skins and both handrails before the room split and walking BVH.
  pierce(walls,[[x0-.55,x1+.55,y-width/2,y+width/2,.001,old.h]])
  scene.add(closeAft(old))
}
