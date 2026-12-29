// Read-only home preview of the published ship. Bind one private IPv4 adapter.
import { createServer } from 'node:http'
import { createReadStream, realpathSync, statSync } from 'node:fs'
import { networkInterfaces } from 'node:os'
import { isIPv4 } from 'node:net'
import { extname, join, sep } from 'node:path'
import { fileURLToPath } from 'node:url'

const types = {
  '.html':'text/html; charset=utf-8', '.js':'text/javascript', '.css':'text/css',
  '.json':'application/json', '.glb':'model/gltf-binary', '.jpg':'image/jpeg',
  '.png':'image/png', '.webp':'image/webp', '.svg':'image/svg+xml', '.woff2':'font/woff2',
  '.woff':'font/woff', '.hdr':'image/vnd.radiance', '.wasm':'application/wasm'
}
export function homeInterface(adapters = networkInterfaces()) {
  return Object.entries(adapters).filter(([name])=>/^en\d+$/.test(name)).flatMap(([,ips])=>ips)
    .find(ip => ip.family === 'IPv4' && !ip.internal && /^((192\.168|172\.(1[6-9]|2\d|3[01]))\.|10\.)/.test(ip.address))
}
const number = s => s.split('.').reduce((a,b)=>(a<<8)+Number(b),0)
export function onNetwork({address, netmask}, client) {
  return isIPv4(client) && isIPv4(netmask) && number(netmask)!==0 &&
    ((number(address)^number(client)) & number(netmask))===0
}
export function gameServer(root, local) {
  const base = realpathSync(root)
  return createServer((req,res)=>{
    const reject = code => { res.writeHead(code); res.end() }
    if (!onNetwork(local,req.socket.remoteAddress) ||
        req.headers.host !== local.address + ':' + req.socket.localPort) return reject(403)
    if (!['GET','HEAD'].includes(req.method)) return reject(405)
    let path
    try { path = decodeURIComponent(req.url.split('?')[0]) } catch { return reject(400) }
    if (!path.startsWith('/') || /[\0-\x1f\\]/.test(path) ||
        path.split('/').some(s=>s.startsWith('.'))) return reject(404)
    let f = join(base,path), s
    try {
      if (statSync(f).isDirectory()) f = join(f,'index.html')
      if (!f.startsWith(base+sep) || realpathSync(f)!==f) return reject(404)
      s = statSync(f)
      if (!s.isFile()) return reject(404)
    } catch { return reject(404) }
    const etag = '"' + s.size + '-' + s.mtimeMs + '"'
    res.setHeader('Cache-Control','no-cache')
    res.setHeader('ETag',etag)
    res.setHeader('X-Content-Type-Options','nosniff')
    if (req.headers['if-none-match']===etag) return reject(304)
    res.writeHead(200,{'Content-Type':types[extname(f)] || 'application/octet-stream','Content-Length':s.size})
    if (req.method==='HEAD') return res.end()
    const file = createReadStream(f)
    res.on('close',()=>file.destroy())
    file.on('error',()=>res.destroy()).pipe(res)
  })
}
if (import.meta.main) {
  const local = homeInterface()
  if (!local) throw new Error('Connect the Mac to your home Wi-Fi or Ethernet first.')
  const port = 5404, url = 'http://' + local.address + ':' + port
  const server = gameServer(fileURLToPath(new URL('../dist-ship/',import.meta.url)), local)
  server.on('error', e=>{
    if (e.code !== 'EADDRINUSE') throw e
    console.error('Port 5404 is already in use. Check the previous Titanic terminal window.')
    process.exitCode=1
  })
  server.listen(port, local.address, ()=>{
    console.log('\nTitanic is ready on your home network.\n')
    console.log('Walk the ship      ' + url + '/#stairs2')
    console.log('Room directory     ' + url + '/directory/index.html')
    console.log('\nKeep this Mac awake. Press Control+C in this window to stop sharing.\n')
  })
}
