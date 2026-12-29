// The 1912 inquiry records horizontal sliding doors on F Deck. The exact
// opening at the pool is inferred from the photograph (research/rooms/baths.md).
export function fitBathDoor(id,J){
  if(id==='deckF2'){
    const opening=J.portals.find(p=>p.to==='baths' && p.r===59)
    if(!opening)return
    // The old 5 ft panel was parked beside the earlier plan opening.
    // It now crosses the doorway. The bath owns the working riveted leaf.
    const [x,y]=opening.c
    const panels=J.inst.wtd_h||[]
    const i=panels.findIndex(p=>p[7]===opening.r && Math.abs(p[1]-y)<.1 && Math.abs(p[0]-x)<2.5)
    if(i<0)return
    const [at]=panels.splice(i,1)
    // The 0.45 ft deep box in blender/furn_service.py starts at the wall.
    J.oldSolids??=[]
    J.newSolids??=[]
    J.oldSolids.push({at,cx:at[0],cy:at[1]+.225})
  }
  if(id==='baths'){
    const opening=J.portals.find(p=>p.to==='deckF2' && p.c[1]>60)
    const door=J.swing.find(p=>p.s==='wtdoor')
    if(!opening||!door)return
    // Stow inboard, clear of the steelwork on the passage face.
    J.inst.wtdoor[door.i][1]=opening.c[1]+.22
    door.sl=-(opening.w+.15)
  }
}
