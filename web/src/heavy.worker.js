import { free, jobs } from './heavy.js'
onmessage = async ({ data: { id, kind, q } }) => {
  if (!id) return postMessage({ id }); try { const [out, move] = await jobs[kind](q); postMessage({ id, out }, move) } catch (e) { postMessage({ id, err: String(e?.stack || e) }) }
  for (const a of [q.pos?.array, q.uv?.array, q.index, q.buf]) free(a)
}
