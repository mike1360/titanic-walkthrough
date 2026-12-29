// lan.mjs          builds the page into .lan/ and hands it out, read only, to the home network on port 5390
// lan.mjs build    only builds: the running copy shows the new page at the next reload
// It hands out .lan/ and public/ and nothing else. Stop it with Ctrl+C.
import { build } from 'vite'
import { createServer } from 'node:http'
import { createReadStream, statSync } from 'node:fs'
import { networkInterfaces } from 'node:os'
import { extname, join, normalize, sep } from 'node:path'
import { fileURLToPath } from 'node:url'
const root = fileURLToPath(new URL('..', import.meta.url)), out = join(root, '.lan'), port = +(process.env.PORT || 5390)
await build({ root, configFile: false, publicDir: false, logLevel: 'error', build: { outDir: out, emptyOutDir: true, chunkSizeWarningLimit: 4000 } })
console.log('built', out)
if (process.argv[2] === 'build') process.exit(0)
const type = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.glb': 'model/gltf-binary', '.bin': 'application/octet-stream', '.wasm': 'application/wasm', '.woff2': 'font/woff2', '.woff': 'font/woff', '.txt': 'text/plain; charset=utf-8', '.mp3': 'audio/mpeg', '.ico': 'image/x-icon' }
function find(p) {
  for (const base of [out, join(root, 'public')]) {
    const f = normalize(join(base, p)); if (f !== base && !f.startsWith(base + sep)) continue
    if (f.slice(base.length).split(sep).some(x => x.startsWith('.'))) continue
    try { const s = statSync(f); if (s.isFile()) return [f, s]; const i = join(f, 'index.html'), t = statSync(i); if (t.isFile()) return [i, t] } catch {}
  }
}
createServer((q, r) => {
  if (q.method !== 'GET' && q.method !== 'HEAD') { r.writeHead(405); return r.end() }
  let p; try { p = decodeURIComponent(q.url.split('?')[0]) } catch { r.writeHead(400); return r.end() }
  if (p.includes('\0')) { r.writeHead(400); return r.end() }
  const hit = find(p); if (!hit) { r.writeHead(404, { 'content-type': 'text/plain' }); return r.end('not found') }
  const [f, s] = hit, tag = `"${s.size.toString(36)}-${Math.round(s.mtimeMs).toString(36)}"`
  if (f.endsWith('index.html') && !p.endsWith('/') && !p.endsWith('.html')) { r.writeHead(301, { location: encodeURI(p.replace(/^\/+/, '/')) + '/' }); return r.end() }
  const h = { 'content-type': type[extname(f).toLowerCase()] || 'application/octet-stream', etag: tag, 'cache-control': 'no-cache', 'x-content-type-options': 'nosniff' }
  if (q.headers['if-none-match'] === tag) { r.writeHead(304, h); return r.end() }
  r.writeHead(200, { ...h, 'content-length': s.size }); if (q.method === 'HEAD') return r.end()
  createReadStream(f).on('error', () => r.destroy()).pipe(r)
}).listen(port, '0.0.0.0', () => { for (const l of Object.values(networkInterfaces())) for (const a of l) if (a.family === 'IPv4' && !a.internal) console.log(`http://${a.address}:${port}`) })
