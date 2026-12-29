import { Box3, CircleGeometry, Color, LatheGeometry, Mesh, MeshStandardMaterial, SphereGeometry, Vector2, Vector3 } from 'three'

// Metres from the centre and in front of the face. The original octagonal
// cross-section clipped the minute scale. Keep the measured outside diameter.
// This turned profile and the pivot detail are interpretations at close range.
export function clockCase() {
  return [
    [.132,-.006],[.132,.002],[.1326,.004],[.1345,.0053],
    [.1352,.0052],[.136,.0041],[.1365,.004],[.1375,.005],
    [.138,.008],[.1395,.011],[.142,.0126],[.144,.0129],[.1465,.0122],
    [.149,.0105],[.150,.0085],[.151,.006],[.1515,.004],[.1535,.004],
    [.1545,.0055],[.156,.006],[.158,.005],[.159,.003],[.160,-.003],
    [.160,-.021],[.132,-.021],[.132,-.006]
  ].map(([r,z])=>new Vector2(r,z))
}

export function fitClock(group, face, oldRim) {
  if (!face || !oldRim) return
  const bounds = new Box3().setFromObject(face,true)
  if (Math.abs(bounds.max.x-bounds.min.x-.268)>.002) return
  const center = bounds.getCenter(new Vector3())
  const add = (name,geometry,properties,z=0) => {
    const m = new Mesh(geometry,new MeshStandardMaterial(properties))
    m.name=name
    m.position.copy(center)
    m.position.z+=z
    group.add(m)
    m.updateMatrixWorld()
    return m
  }
  const rim = new LatheGeometry(clockCase(),128).rotateX(Math.PI/2)
  // Rotate the profile from the inside to the outside. LatheGeometry
  // winds the front of a radially outward profile toward negative Z.
  const index = rim.index
  for(let i=0;i<index.count;i+=3) {
    const b=index.getX(i+1)
    index.setX(i+1,index.getX(i+2))
    index.setX(i+2,b)
  }
  rim.computeVertexNormals()
  add('Turned oak bezel',rim,{color: new Color(.19,.082,.031),roughness:.31,envMapIntensity:1.22})
  // Keep the old ring in the collision set but omit it from the draw list.
  oldRim.visible=false
  add('Hand pivot',new SphereGeometry(.0057,20,12).scale(1,1,.58),
    {color:0x433324,roughness:.34,metalness:.65},.004)
  add('Clock crystal',new CircleGeometry(.1326,96),
    {color:0x090b0c,transparent:true,opacity:.18,roughness:.075,envMapIntensity:3.8,depthWrite:false},.0076)
}

// The archive splits vertices along texture seams. For the small acanthus
// leaves and carved scrolls, interpolate the shading across those seams.
// Opposing leaf faces and sharp ridges stay distinct, as do all positions.
export function softenCarving(g) {
  const a=g.attributes.position, n=g.attributes.normal
  const seam = new Map(), v = new Vector3(), sum = new Vector3()
  for (let i=0;i<a.count;i++) {
    v.fromBufferAttribute(a,i)
    const k=Math.round(v.x*50000)+','+Math.round(v.y*50000)+','+Math.round(v.z*50000)
    if (!seam.has(k)) seam.set(k,[])
    seam.get(k).push(i)
  }
  const other = new Vector3(), before=n.clone()
  for (const group of seam.values()) {
    if (group.length<2) continue
    for (const i of group) {
      v.fromBufferAttribute(before,i)
      sum.copy(v)
      for (const j of group) {
        if (j===i) continue
        other.fromBufferAttribute(before,j)
        if (v.dot(other)>.60) sum.add(other)
      }
      sum.normalize()
      n.setXYZ(i,sum.x,sum.y,sum.z)
    }
  }
}
