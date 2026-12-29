import notes from './plan-review.json' with {type:'json'}

// Do not edit the original tracing. Keep its indices stable for the audit.
export function reviewDoors(deck) {
  if(!['E','F'].includes(deck.id)) return deck.doors
  const doors=[]
  for(let i=0;i<deck.doors.length;i+=6){
    const [a,b,...location]=deck.doors.slice(i,i+6)
    const ids=[deck.rooms[a]?.i,deck.rooms[b]?.i]
    if(deck.id==='F' && ids.includes(321) && ids.includes(1014))continue
    if(deck.id==='E' && ids.includes(393) && ids.includes(172))continue
    if(deck.id==='E' && ids.includes(380) && ids.includes(1501)){
      // y, x in tenths of feet, bearing and clear opening. Plate IV.
      doors.push(a,b,-2666,-309,0,24)
    } else doors.push(a,b,...location)
  }
  return doors
}
export function netArea(room){
  let area=room.a
  for(const ring of room.h){
    let twice=0
    for(let j=0,k=ring.length-2;j<ring.length;k=j,j+=2)
      twice+=ring[k]*ring[j+1]-ring[j]*ring[k+1]
    area-=Math.abs(twice)*.5
  }
  return Math.max(0,area)
}
export const viewpoints=Object.fromEntries(Object.entries(notes).map(([ref,item])=>{
  const id=item.sections[0].split('/')[0]
  return [id+'/p'+ref.split(':')[1],[id,item.pose]]
}))
export function reviewRoom(room,deck){
  const ref=deck+':'+room.id
  const item=notes[ref]
  if(!item)return
  const [home,n]=item.sections[0].split('/')
  room.home=home
  if(n!==undefined){room.sec=home; room.cabin=+n}
  room.name=item.name
  room.line=''
  room.stand=item.pose
  room.detail=item
  room.c=item.c
  room.review=ref
  room.words+=' '+ref+' '+item.status
  if(item.sections.length===1){
    room.k=ref==='E:393'?'LOCKER':'STAIRWELL'
    room.kind=item.status
    room.short=[ref==='E:393'?'Locker':'Stairs']
    room.mute=false
  }
}

// Most flights going down belong to the section below. Without that section
// the streaming placeholder looks like a flat door laid across the stair.
export function landingView(room,ways){
  return ways.find(w=>w.r===room && w.k==='well' && w.n[2]>0 && w.id)?.id
}
export function passageView(room,ways,[x,y,z,yaw]){
  const vx=-Math.sin(yaw),vy=Math.cos(yaw)
  let next,distance=125
  for(const w of ways){
    if(!w.id || w.r!==room || w.k!=='open' || Math.abs(w.c[2]-z)>2)continue
    const dx=w.c[0]-x,dy=w.c[1]-y,along=dx*vx+dy*vy
    if(along<=0 || along>=distance || Math.abs(dx*vy-dy*vx)>2+along*.1)continue
    next=w.id
    distance=along
  }
  return next
}
