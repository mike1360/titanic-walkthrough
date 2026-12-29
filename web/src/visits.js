import bunkers from './bunker-views.json' with {type:'json'}
import {reviewRoom,viewpoints} from './plan-review.js'
import {deckhouseHost,deckhouseSpawns,deckhouseNotes} from './deckhouse.js'
import {deepSpaces} from './deep.js'
import outfits from './outfit-plan.json'
import {request} from './wayfinding.js'

// The three F Deck trunks are open ladderways. The walking floor is at the
// upper coaming. B3/0 belongs to the open after well, drawn in boatdeck.
export const landings={
  'deckA2/26':['deckA2',[-6.05,-195.07,0,-Math.PI/2,.45]],
  'stair2a/well':['stair2a',[.4,-410,-27.5,3.14,-.54]],
  'boatdeck/p9003':['boatdeck',[41.35,111.7,0,.03,-.2]],
  'boatdeck/p9004':['boatdeck',[-41.35,111.7,0,-.03,-.2]],
  'deckF5/75':['deckE6',[-11.91,-393.86,0,-Math.PI/2,-.86]],
  'deckF6/63':['deckE7',[-.2,-510.73,0,0,-.94]],
  'deckF6/64':['deckE6',[-9.92,-449.05,0,-Math.PI/2,-.95]],
  'deckB3/0':['boatdeck',[-14.18,-424.63,-18.5,2.13,-.57]]
}
export function destination(hash){
  const key=hash.replace(/^#/,'')
  if(Object.hasOwn(viewpoints,key))return [viewpoints[key][0],viewpoints[key][1].slice()]
  if(Object.hasOwn(landings,key))return landings[key]
  const [id,token]=key.split('/')
  if(/^p\d+$/.test(token)){
    const n=+token.slice(1)
    const bunker=bunkers['T:'+n]
    if(bunker?.host===id)return [id,bunker.view.slice()]
    if(deckhouseHost[n]===id)return [id,deckhouseSpawns[n]]
    const room=deepSpaces.find(s=>s.id===id)
    const ref=room?.planRefs.find(k=>k.endsWith(':'+n))
    if(ref)return [id,room.planSpawns?.[ref]||room.spawn]
  }
  return request(hash)
}
export function describe(r,deck){
  const extra={'B:188':['deckB3',0],'E:373':['deckE1',30]}[deck+':'+r.id]
  if(extra){r.home=r.sec=extra[0]; if(extra[1]!=null)r.cabin=extra[1]}
  const machinery={1525:'boiler6',1320:'boiler4',1565:'boiler4'}
  if(deck==='F'&&machinery[r.id]){
    r.home=machinery[r.id]
    r.detail={evidence:'The ash ejector rises through this casing. Its hopper and valves are on the stokehold floor.',source:'The Shipbuilder, p. 47',confidence:'Upper pipe paths reconstructed'}
  }
  if(deck==='BOAT'&&deckhouseNotes[r.id]){
    if(r.id==21)r.name='Deck games and chair store'
    if(r.id==43)r.name='Cloak room and deck stores'
  }
  // The boxed centre on the early plan was a well between the flights.
  if(['B:164','C:345','E:318','F:308'].includes(deck+':'+r.id)){
    r.name='Open well of the after second class staircase'
    r.home='stair2a'
    r.k='STAIRWELL'
    r.kind='Open well'
    r.words='staircase railing after open well'
    r.short=['Well']
    r.line='View from C Deck.'
    r.stand=landings['stair2a/well'][1]
    r.detail={evidence:'The after stair was built around an open well. The second class lift was at the forward staircase.',source:'The Shipbuilder, p. 107 and the Olympic purser’s office photograph',confidence:'Sister ship comparison'}
  }
  if(deck==='C'&&r.id==1601){r.home=r.sec='deckC5';r.cabin=6}
  if(r.cabin!=null){
    const k=r.sec+'/'+r.cabin
    const approach=landings[k]
    if(approach){r.home=approach[0];r.stand=approach[1]}
    const row=outfits[r.sec]?.find(q=>q.room_id===r.cabin)
    if(row)r.detail=row
  }
  if(deck==='BOAT' && (r.id===9003 || r.id===9004)){
    r.home='boatdeck'
    r.stand=landings['boatdeck/p'+r.id][1]
    r.detail={evidence:'Two whistle controllers beside the forward window.',source:'Bob Read, Navigating Bridge, figs. 13 and 19',confidence:'Olympic comparison. Switch details and port arrangement inferred.'}
  }
  const bunker=bunkers[deck+':'+r.id]
  if(bunker){
    r.home=bunker.host
    r.stand=bunker.view
    r.detail=bunker
  }
  reviewRoom(r,deck)
}
