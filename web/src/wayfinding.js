// Links into deck groups are stable even when two adjoining compartments
// have the same name. A scene without a suffix retains the builder's view.
export function request(hash) {
  const [id,key]=hash.replace(/^#/,'').split('/')
  return [id,/^\d{1,4}$/.test(key)?{room:Number(key)}:undefined]
}

// A labelled point on the plan can be in a wall, bath, berth or stair void.
// Search an aisle by the entrance first, checking the real floor and body.
// Look into the room, along its length when there isn't a door.
export function place(r,R,floor,fits) {
  const {x0,x1,y0,y1,z,doors}=r
  const X=(x0+x1)*.5, Y=(y0+y1)*.5, w=x1-x0,h=y1-y0
  function stand(x,y,inside,min=4.82){
    if(inside&&!R.inside(r,x,y))return
    const g=floor(x,y,z)
    if(g==null||Math.abs(g-z)>1.1||!fits(x,y,g,min))return
    if(inside&&R.at(x,y,g)!==r)return
    return g
  }
  const view=(x,y,g,dx,dy)=>[x,y,g,Math.atan2(-dx,dy),-Math.min(.48,2.2/Math.max(1,Math.hypot(w,h))+.08)]
  for(const d of doors){
    const x=d.x,y=d.y
    for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){
      if(!R.inside(r,x+dx*.86,y+dy*.86)||R.inside(r,x-dx*.86,y-dy*.86))continue
      for(const t of [1.55,1.03,2.12,.72,2.9,3.6])for(const q of [0,.39,-.39,.81,-.81]){
        const u=x+dx*t-dy*q,v=y+dy*t+dx*q,g=stand(u,v,true)
        if(g!=null)return view(u,v,g,dx*3+Math.max(-2,Math.min(2,X-u)),dy*3+Math.max(-2,Math.min(2,Y-v)))
      }
    }
  }
  for(const step of [1,.36,.16]){
    const nx=Math.min(84,Math.ceil(w/step)), ny=Math.min(84,Math.ceil(h/step))
    for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){
      const x=x0+w*(.5+(i%2?-1:1)*Math.ceil(i/2)/(nx+(nx%2===0))),y=y0+h*(.5+(j%2?-1:1)*Math.ceil(j/2)/(ny+(ny%2===0)))
      const g=stand(x,y,true)
      if(g!=null){
        const d=doors[0]
        return d ? view(x,y,g,X-d.x,Y-d.y) : view(x,y,g, w>h?(X>=x?1:-1):0,w>h?0:(Y>=y?1:-1))
      }
    }
  }
  // Some linen cupboards have less free floor than a person's shoulders.
  // Stand outside their actual door and let the proximity hinge open it.
  for(const d of doors)for(const t of [1.85,1.32,2.3,.9,2.74]){
    for(const [dx,dy] of [[1,0],[-1,0],[0,1],[0,-1]]){
      const x=d.x+dx*t,y=d.y+dy*t
      if(![.32,.52,.8,1.1].some(q=>R.inside(r,d.x-dx*q,d.y-dy*q))||R.inside(r,x,y))continue
      const g=stand(x,y,false)
      if(g!=null)return Object.assign(view(x,y,g,-dx,-dy),{threshold:true})
    }
  }
}
export function findRoom(s,n,floor,fits) {
  const R=s.rooms,r=R?.by.get(n)
  if(!r)return
  const a=place(r,R,floor,fits)
  if(!a)return
  // On a route from the directory, let a person see what the room is
  // used for before they turn. A narrow threshold keeps its door sightline.
  if(a.threshold){
    if(s.id==='deckE1'&&n===30)a[4]=.04
    return a
  }
  if(s.id==='deckA2'&&n===24){
    const x=15.74,y=-165.06,z=floor(x,y,0)
    if(z!=null&&fits(x,y,z)&&R.at(x,y,z)===r)a.splice(0,3,x,y,z)
  }
  const aimAt={
    'deckA1/39':[7.1,90.6,3.3],
    'deckA2/6':[9.14,-329.94,2.76],
    'deckA2/24':[11.86,-165.85,3.14],
    'deckB1/69':[4.02,90.79,3.76],
    'deckB2/79':[3.11,-144.9,3.45],
    'deckC4/47':[14.43,-312.2,3.3],
    'deckC4/48':[-14.55,-312.38,3.3],
    'deckD3/23':[-31.2,-271.5,2.65],
    'deckE3/6':[-27.1,-101.9,2.72],
    'deckF3/7':[-43.18,-106.8,2.6],
    'deckF3/9':[43.38,-6.15,2.6],
    'deckO1/2':[2.75,161,2.46],
    'deckC5/4':[12.94,-421.48,4.22],
    'deckC5/5':[-13.06,-421.8,4.22]
  }[s.id+'/'+n]
  if(aimAt)return faceWork(a,{x:aimAt[0],y:aimAt[1],z:aimAt[2]})
  if(s.id==='deckF3'&&n===18){
    const t=s.herd.find(h=>h.by?.has(n)&&!/^lamp|^door/.test(h.name))?.by.get(n)?.[0].s.center
    if(t)return faceWork(a,{x:t.x/.3048,y:-t.z/.3048,z:t.y/.3048})
  }
  return a
}

export function faceWork(a,target){
  const dx=target.x-a[0],dy=target.y-a[1]
  a[3]=Math.atan2(-dx,dy)
  a[4]=Math.max(-.82,Math.min(.45,Math.atan2(target.z-a[2]-5.35,Math.hypot(dx,dy))))
  return a
}
