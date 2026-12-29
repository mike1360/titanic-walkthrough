// node parts.mjs nav.bin out.json : the pieces that hang together on foot
import fs from 'fs'; import { Nav, KEY } from './nav.mjs'
const b = fs.readFileSync(process.argv[2]), N = await Nav.grow(b.buffer.slice(b.byteOffset, b.byteOffset + b.length), async () => {}), n = N.n, a = N.a, c = new Int32Array(n).fill(-1); let m = 0
for (let s = 0; s < n; s++) { if (c[s] >= 0) continue; const st = [s]; c[s] = m; while (st.length) { const k = st.pop(); for (let u = -1; u < 2; u++) for (let v = -1; v < 2; v++) for (const q of N.cell.get(KEY(a[k * 4] + u, a[k * 4 + 1] + v)) || []) if (c[q] < 0 && Math.abs(a[q * 4 + 2] - a[k * 4 + 2]) <= 55) { c[q] = m; st.push(q) } } m++ }
fs.writeFileSync(process.argv[3], JSON.stringify([...Array(n).keys()].map(k => { const p = N.pos(k); return [p.x, p.y, +p.z.toFixed(1), c[k]] })))
