// Write machine-readable supplemental evidence. Pair this catalogue with the
// browser review. Placements and notes do not by themselves prove access.
import {existsSync} from 'node:fs'
const src=new URL('../web/src/',import.meta.url)
const {deckhouseHost,deckhouseSpawns,deckhouseNotes,deckhouseDoors}=await import(new URL('deckhouse.js',src))
const {ashRuns}=await import(new URL('ash.js',src))
const boat=Object.entries(deckhouseHost).map(([i,space])=>({
  deck:'BOAT',room_id:+i,space,spawn:deckhouseSpawns[i],door:deckhouseDoors[i],
  ...deckhouseNotes[i],status:[77,80,84].includes(+i)?'stair_link':'fitted_in_place'
}))
const ash=Object.entries(ashRuns).flatMap(([space,runs])=>runs.filter(r=>r[4]).map(([x,y,X,Y,id])=>({
  deck:'F',room_id:id,space,status:'equipment_casing',
  evidence:'Iron outlet extension with a bolted sleeve from the existing See ash ejector.',
  source:'The Shipbuilder p. 47, research/MATERIALS-OTHER.md §6.8, research/plans/titanic_edits.py line 1407.',
  confidence:'The ejector arrangement is documented. The run above G is inferred. No door shown.',
  pipe_from:[x,y,19.6],sleeve:[X,Y,25.63]
})))
console.log(JSON.stringify([...boat,...ash],null,2))
