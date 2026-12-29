// Compartment extents follow the exterior shells in blender/rooms/boatdeck2.py.
// Boat Deck feature numbers come from plan.json. Read TITANIC-DIFFERENCES.md
// §§12–16 before inferring the use of a room from the earlier Olympic plan.
import {pierce} from './deckhouse-cut.js'
import {yard,extendNav} from './deckhouse-kit.js'
import {fitBridgeControls} from './bridge-controls.js'
import {fittings} from './deckhouse-items.js'

const fan='Screened centrifugal fan, drive case, outlet duct and pressure gauge'
const tank='Riveted tanks with hoop bands, sight pipes, pressure gauges and isolating valves'
const archive='Boat Deck plan and the exterior model'
const h='Door position, machinery and finishes reconstructed'
const specs={
  10:[[-13,-224,0,.49,-.21],tank+'. The passage to the engine room stays open.',archive,h],
  11:[[14,-222,0,-.79,-.19],tank+'. The starboard room may also have served the engineers.','Boat Deck comparison §12',h],
  13:[[18.25,-179.88,0,.295,-.28],'Mahogany dining table, eight seats, china, sideboard and clock','Boat Deck comparison §16','Room documented. Table setting and joinery inferred.'],
  16:[[7.6,-268,2.75,1.43,-.36],fan+' and a second fan across the casing','Boat Deck comparison §13',h],
  21:[[7.8,-304.48,2.75,1.63,-.29],'Folded deck chairs, deck games, rope quoits and chests','Boat Deck comparison §13','The earlier plan labels a chair store. Titanic’s arrangement is uncertain.'],
  26:[[7.6,-300.2,2.75,1.05,-.38],fan,'Boat Deck comparison §13',h],
  35:[[-11.52,-173.68,0,.71,-.38],'Folded teak chairs with striped canvas, brass pivots and a chest','Boat Deck comparison §16','Store documented. The number and arrangement of chairs are inferred.'],
  41:[[16.52,-187.29,0,.93,-.22],'Wash sink, taps, crockery rails and coffee service','Boat Deck comparison §16','Pantry documented. The shelving and fittings are inferred.'],
  43:[[-7.38,-300.25,2.75,-.62,-.36],'Deck stores, copperware, hooks, coats and a slatted bench','Boat Deck comparison §13','The earlier plan labels a galley store. Titanic’s plan suggests deck storage and a cloak room.'],
  45:[[-5.13,44.12,0,-1.1,-.49],fan,archive,h],
  47:[[-4,-149,2.18,-2.49,-.43],fan,archive,h],
  48:[[-4.28,-74.18,3.1,-.60,-.61],fan,archive,h],
  57:[[-5,-31.42,0,-1.58,-.5],fan,archive,h],
  60:[[-5.1,85.62,0,-1.54,-.51],fan,archive,h],
  73:[[-5.44,-190.99,0,-1.94,-.52],fan,archive,h],
  77:[[22.45,-165.25,0,3.13,-.62],'Starboard companion stairs from the A Deck promenade','A Deck flight 22 and Boat Deck plan','Landing and rail details inferred'],
  80:[[-17.71,-165.34,0,3.13,-.62],'Port companion stairs from the A Deck promenade','A Deck flight 21 and Boat Deck plan','Landing and rail details inferred'],
  84:[[-5.71,-274.53,0,2.54,-.71],'Recessed landing above the spiral stair in the turbine casing','A Deck flight 27 and Boat Deck plan','Landing, sill steps and pipe rail reconstructed']
}
export const deckhouseSpawns={},deckhouseHost={},deckhouseNotes={}
for(const [key,[spawn,evidence,source,confidence]] of Object.entries(specs)){
  deckhouseSpawns[key]=spawn
  deckhouseHost[key]=[45,60].includes(+key)?'officers':'boatdeck'
  deckhouseNotes[key]={evidence,source,confidence}
}

// [number, x left, x right, y aft, y forward, floor, ceiling, wall, door centre on wall]
// For the mess the door is on the short return at the bottom of its L.
const houses=[
  [13,11.44,20.64,-181.5,-163.58,0,8.43,'S',23.35],
  [41,11.44,17.9,-188.66,-181.57,0,8.43,'E',-185.2],
  [35,-16.05,-10.38,-175.4,-163.56,0,8.43,'S',-12.21],
  [77,20.68,25.4,-175.06,-163.56,0,8.43,'E',-165.54],
  [80,-19.8,-16.09,-175.26,-163.56,0,8.43,'W',-165.45],
  [10,-22.9,-10.55,-229.15,-205.26,0,8.81,'W',-224],
  [11,10.96,23.3,-232.73,-205.26,0,8.81,'E',-224],
  [16,-9.37,10.2,-271.8,-263.39,2.75,9.16,'E',-268.9],
  [21,-9.28,10.2,-307.69,-302.19,2.75,9.16,'E',-305.98],
  [26,.04,10.2,-302.16,-293.39,2.75,9.16,'E',-300.32],
  [43,-9.53,0,-302.16,-293.39,2.75,9.16,'W',-298.75],
  [45,-10.06,.2,41.99,49.15,0,8.27,'W',45.25],
  [60,-10.06,.1,82.95,88.48,0,8.27,'W',85.52],
  [57,-10.4,.18,-34.76,-28.65,0,9.82,'W',-31.72],
  [73,-10.2,-.75,-193.48,-185.47,0,8.43,'W',-187.31],
  [48,-5.91,.37,-76,-68.63,3.1,9.85,'S',-2.39],
  [47,-6.74,1.48,-154.88,-147,2.18,8.52,'N',-4],
  [84,-9.53,-4.29,-280.72,-271.87,0,9.16,'W',-273.58]
]

export const deckhouseDoors={}
for(const [i,a,b,c,d,z,t,s,u] of houses){
  const h=i===84?2.75:i===47?3.1:z
  const [x,y]=s==='W'?[a,u]:s==='E'?[b,u]:s==='N'?[u,d]:[u,c]
  deckhouseDoors[i]=[x,y,h,s]
}

// The original Boat Deck grid crosses the opening. Compact only that
// elevation and remap both endpoints of the baked navigation links.
function removeWellCells(buf,[left,right,aft,fore]){
  const [n,hops,scale,flags]=new Int32Array(buf,0,4)
  const cells=new Int16Array(buf,16,4*n), links=new Int32Array(buf,16+8*n,2*hops)
  const out=new ArrayBuffer(buf.byteLength), next=new Int16Array(out,16,4*n)
  const index=new Int32Array(n).fill(-1)
  let count=0
  for(let i=0;i<n;i++){
    const k=4*i,x=cells[k]*scale/100,y=cells[k+1]*scale/100
    if(Math.abs(cells[k+2])<10 && x>left-.74 && x<right+.74 && y>aft-.74 && y<fore+.74)continue
    index[i]=count
    next.set(cells.subarray(k,k+4),4*count++)
  }
  const pairs=new Int32Array(out,16+8*count)
  let used=0
  for(let j=0;j<links.length;j+=2){
    const a=index[links[j]],b=index[links[j+1]]
    if(a<0||b<0)continue
    pairs[used++]=a
    pairs[used++]=b
  }
  new Int32Array(out,0,4).set([count,used/2,scale,flags])
  return out.slice(0,16+8*count+4*used)
}

export async function fitDeckhouses(ctx){
  // The spiral through the turbine casing has no A Deck corridor. The original
  // automatic ends reached x -10.5, beyond the casing wall at -9.5. Keep both
  // flights on the same physical tread instead of dropping a level at the end.
  if(ctx.id==='deckB3'||ctx.id==='deckD3'){
    const p=ctx.J.climbs?.find(c=>c.id===(ctx.id==='deckB3'?'fl_gal_a':'fl_gal_c'))?.p
    if(p&&(p.at(-1)[0]<-9.5||p.at(-1)[1]>-275.9))p.pop()
    return ctx.navbuf
  }
  if(ctx.id==='deckA2'||ctx.id==='deckC4'){
    const p=ctx.J.climbs?.find(c=>c.id===(ctx.id==='deckA2'?'fl_gal_boat':'fl_gal_b'))?.p
    if(p&&p[0][0]<-9.5)p.shift()
    const landing=yard(ctx)
    landing.start(84,0,9.5)
    landing.floor(-9.21,-7.27,-278.68,-277.39,'tread',.03)
    landing.box('brass',-8.24,-277.41,.03,1.94,.04,.015)
    if(ctx.id==='deckC4'){
      // The next flight is turned a quarter-circle towards the main galley.
      landing.floor(-8.94,-6.51,-277.39,-276.09,'tread',.03)
      landing.box('brass',-6.54,-276.74,.03,.04,1.28,.015)
    }
    landing.finish()
    return ctx.navbuf
  }
  const kit=yard(ctx)
  const {box,rod,post,bead,ring,lamp,sash,reserve,floor,walks}=kit
  const item=fittings(kit),cuts=[], original=new Set([...ctx.solid,...ctx.col])
  ctx.group.updateMatrixWorld(true)

  for(const [i,a,b,c,d,z,t,side,entry] of houses){
    if(deckhouseHost[i]!==ctx.id)continue
    const formal=i===13, stair=i===77||i===80, tank=i===10||i===11
    const [X,Y,H]=deckhouseDoors[i]
    const dh=Math.min(t-H-.075,6.54)
    const width=i===26?2.67:2.86
    
    kit.start(i,z,t)
    function strip(m,along,x,y,w,thick,base,h,detail=false){
      box(m,x,y,base,along?w:thick,along?thick:w,h,0,detail)
    }
    function wall(s,pos,lo,hi,holes=[]){
      const along=s==='S'||s==='N',sg=s==='S'||s==='W'?1:-1
      const piece=(m,start,end,off,w,base,h,detail=false)=>{
        if(end<=start)return
        const at=(start+end)/2, plane=pos+sg*off
        strip(m,along,along?at:plane,along?plane:at,end-start,w,base,h,detail)
      }
      function panel(start,end){
        if(end-start<.01)return
        const at=(start+end)/2, plane=pos+sg*.077
        reserve(along?at:plane,along?plane:at,along?end-start:.155,along?.155:end-start,t-z)
        piece('cream',start,end,.075,.15,z,t-z,true)
        const wood=formal||i===41
        piece(wood?'satin':'green',start,end,.17,.065,z,.36)
        piece('cream2',start,end,.185,.09,t-.28,.25)
        if(formal){
          piece('oak',start,end,.18,.08,z+.31,2.38)
          piece('satin',start,end,.24,.132,z+2.61,.21)
          piece('brass',start,end,.312,.021,z+2.69,.025)
          piece('satin',start,end,.211,.1,t-.58,.128)
        }
        const count=Math.max(1,Math.round((end-start)/(formal?2.17:4.24))), span=(end-start)/count
        for(let k=0;k<count;k++){
          const u=start+span*k
          if(formal){
            piece('satin',u,u+.124,.231,.054,z+.31,2.37)
            if(span>.5)piece('satin',u+.21,u+span-.124,.222,.055,z+.5,1.944)
            piece('cream2',u,u+.029,.16,.026,z+2.81,t-z-3)
          }else{
            piece('cream',u,u+.13,.177,.08,z+.361,t-z-.602)
            if(span>1.26)for(let h=z+.69;h<t-.32;h+=.85){
              const p=pos+sg*.22
              bead('cream2',along?u+.064:p,along?p:u+.064,h,.028)
            }
          }
        }
      }
      let start=lo
      for(const [u,w,head] of holes.sort((x,y)=>x[0]-y[0])){
        panel(start,u-w/2)
        start=u+w/2
        piece('cream',u-w/2,start,.076,.15,head,t-head)
      }
      panel(start,hi)
    }
    function opening(x,y,along,floorZ,head,w,exterior=true){
      const h=head-floorZ
      if(exterior){
        cuts.push(along?[x-w/2,x+w/2,y-.52,y+.52,floorZ+.015,head]:[x-.52,x+.52,y-w/2,y+w/2,floorZ+.015,head])
      }
      const rim=(m,u,b,width,d,h)=>strip(m,along,x+(along?u:0),y+(along?0:u),width,d,b,h)
      const colour=formal||i===41||stair?'satin':'cream'
      for(const s of [-1,1]){
        rim(colour,s*w/2,floorZ,.192,.49,h)
        rim('brass',s*(w/2-.084),floorZ,.056,.31,h-.065)
      }
      rim(colour,0,head-.086,w+.205,.48,.17)
      rim('brass',0,floorZ,w,.59,.045)
      rim('iron',0,floorZ-.14,w,.344,.141)
      walks.push(along?[x-w/2,x+w/2,y-(i===47?.5:1.68),y+1.68,floorZ]:[x-1.68,x+(i===84?.2:1.68),y-w/2,y+w/2,floorZ])
    }
    const holes=s=>s===side?[[entry,width,H+dh]]:[]
    const tile=formal||i===41?'tile':stair||i===35?'teak':'tread'
    function ceiling(l,r,u,v){
      box('cream',(l+r)/2,(u+v)/2,t,r-l,v-u,.071,0,true)
      const n=Math.ceil((v-u)/4.5)
      for(let k=0;k<n;k++){
        const y=u+(k+.34)*(v-u)/n
        box('cream',(l+r)/2,y,t-.147,r-l,.154,.17)
        box('cream2',(l+r)/2,y,t-.17,r-l,.23,.04)
      }
    }
    ceiling(a,b,c,d)
    if(stair){
      // The A Deck GLB supplies all the actual stair treads below the well.
      const east=i===77,end=east?-166.95:-167.45
      floor(a,b,end,d,tile)
      if(east)reserve(27.6,-165.2,1.2,1.2,6) // existing cowl at the starboard landing
      const edge=east?23.966:-19.318
      floor(east?edge:a,east?b:edge,c,end,tile)
      const wallEdge=east?20.794:-16.195
      floor(east?a:wallEdge,east?wallEdge:b,c,end,tile)
      for(const x of [edge]){
        rod('satin',[x,c+.31,3.16],[x,end,3.16],.083)
        for(let k=0;k<8;k++)post('brass',x,c+.36+k*.99,0,.048,3.16)
        post('satin',x,end,0,.101,3.4)
        bead('brass',x,end,3.44,.135)
      }
      lamp((a+b)/2,d-1.73)
      lamp((a+b)/2,c+2.1)
    }else if(i===84){
      // Well of flight fl_gal_boat. The exit is on the raised smoking-room
      // roof. Five short treads take up the last 2 ft 9 in.
      floor(a,b,-275.73,d,tile)
      floor(a,-9.2,c,-275.73,tile)
      floor(-4.8,b,c,-275.73,tile)
      floor(-9.2,-4.8,c,-280.2,tile)
      for(let k=0;k<5;k++){
        const x=a+k*.65
        floor(x,x+.65,entry-1.36,entry+1.36,'teak',2.75-k*.55)
        box('green',x+.1,entry,0,.18,2.72,2.75-k*.55-.094)
      }
      for(const y of [entry-1.37,entry+1.37])rod('brass',[a,y,5.76],[a+3.15,y,3.06],.071)
      lamp(-6.53,-274.02)
    }else{
      floor(a,b,c,d,tile)
      if(i===47){
        floor(entry-1.43,entry+1.43,d-.57,d,'teak',3.1)
        floor(entry-1.43,entry+1.43,d-1.13,d-.56,'teak',2.64)
      }
    }
    wall('W',a,c,d,holes('W'))
    if(formal){
      // The room wraps the starboard stair on its aft side.
      const q=-175.105
      wall('E',b,q,d)
      wall('E',25.24,c,q)
      wall('N',q,b,25.24)
      wall('S',c,a,25.24,[[14.89,2.62,6.44],...holes('S')])
      floor(b,25.24,c,q,tile)
      ceiling(b,25.24,c,q)
      opening(14.89,-181.53,true,0,6.44,2.62)
    }else{
      wall('E',b,c,d,holes('E'))
      wall('S',c,a,b,holes('S'))
    }
    wall('N',d,a,b,i===41?[[14.89,2.62,6.44]]:holes('N'))
    opening(X,Y,side==='S'||side==='N',H,H+dh,width)
    if(formal){
      item.mess()
      lamp(16.57,-174.59,6.98,true)
      lamp(16.57,-169.98,6.98,true)
      lamp(22.32,-178.45,7.57)
      sash(20.2,-181.28,1,0)
      sash(25.048,-177.,0,1)
    }
    if(i===41){
      item.pantry();lamp(15.48,-185.76,7.65)
    }
    if(i===35||i===21||i===43){
      item.stores(i)
      lamp((a+b)/2,(c+d)/2)
      if(i===21)lamp(b-3.47,-304.74)
    }
    if(tank){
      item.tanks(i)
      const port=i===10,x=port?-22.71:23.11
      for(const y of port?[-211.6,-217.6]:[-212,-218])sash(x,y,0,port?-1:1)
      for(const y of [-209,-218,-226.5])lamp(port?-14.4:14.4,y,7.99)
    }
    if(i===77)sash(25.22,-169.5,0,1)
    if(i===16){
      item.fan(-6.8,-267.69,z)
      item.fan(2.4,-267.69,z)
      lamp(5.74,-268.51);lamp(-3.56,-267.47)
    }
    if(i===26){item.fan(2.03,-297.66,z);lamp(6,-298.13)}
    if([45,57,60,73].includes(i)){
      const y=(c+d)/2
      item.fan(b-1.7,y,z,-1,true)
      lamp(-4.65,y)
      if(i===73)lamp(-8.16,-188.5)
    }
    if(i===47){item.fan(-.39,-152.05,z,-1,true);lamp(-3.97,-151.7)}
    if(i===48){item.fan(-1.73,-70.78,z,-1,true);lamp(-3.92,-72.6)}
    kit.finish()
  }
  if(ctx.id==='boatdeck'){
    // Stewards' top flight, research/rooms/flights.md. The existing A Deck
    // treads run to starboard. The coaming and rails are inferred.
    const well=[-4.77,3.85,-196.43,-193.71,-1,.14]
    cuts.push(well)
    ctx.navbuf=removeWellCells(ctx.navbuf,well)
    kit.start('stew',0,8.43)
    kit.daylight(3,-197,6)
    for(const y of [-196.47,-193.67]){
      box('cream',-.46,y,-.32,8.71,.09,.56)
      box('green',-.46,y,0,8.71,.1,.23)
      for(const x of [-4.79,-1.93,.93,3.79])post('cream',x,y,0,.063,3.15)
      for(const z of [1.55,3.12])rod('cream',[-4.79,y,z],[3.79,y,z],.066)
      reserve(-.46,y,8.71,.1,3.2)
    }
    for(const z of [1.55,3.12])rod('cream',[-4.79,-196.47,z],[-4.79,-193.67,z],.066)
    box('green',-4.81,-195.07,0,.09,2.8,.23)
    box('brass',3.91,-195.07,0,.13,2.72,.025)
    kit.finish()
  }
  pierce(original,cuts)
  if(ctx.id==='boatdeck')fitBridgeControls(kit)
  return extendNav(ctx.navbuf,walks.sort((a,b)=>b[4]-a[4]),kit.solids)
}
