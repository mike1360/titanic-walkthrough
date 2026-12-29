// node nav_make.mjs <room> [write]
import fs from 'fs'; import { room } from './room.mjs'; import { setBody } from './body.mjs'; import { make } from './navmake.mjs'
const id = process.argv[2], PUB = process.env.PUB || decodeURI(new URL('../../../web_next/public_try', import.meta.url).pathname), def = (await import(`./rooms/${id}.mjs`)).default, { CLIMBS } = await import('./rooms/climbs.mjs'), R = await room(id, PUB); setBody(R)
const L = CLIMBS[id] || [], P = R.J.portals || []; const t = Date.now(), r = await make([def.spawn, ...(def.things || []).map(t => t.from), ...(def.doors || []).map(d => d.from), ...L.flatMap(l => l.to ? [l.p[0]] : [l.p[0], l.p.at(-1)])], .5)
fs.writeFileSync(process.argv[3] || `nav_${id}.bin`, Buffer.from(r.b64, 'base64')); delete r.b64; console.log(id, ((Date.now() - t) / 1000).toFixed(0) + ' s', R.col.length, 'shapes', JSON.stringify(r))
