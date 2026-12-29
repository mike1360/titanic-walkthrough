import { get as httpGet } from 'node:http'
import test from 'node:test'
import assert from 'node:assert/strict'
import { once } from 'node:events'
import { mkdtempSync, rmSync, symlinkSync, writeFileSync, mkdirSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { homeInterface, onNetwork, gameServer } from './home.mjs'

test('listen only on a local adapter and check the actual subnet', () => {
  const en = {family:'IPv4',address:'192.168.50.89',netmask:'255.255.255.128'}
  assert.equal(homeInterface({utun0:[en], en0:[{...en,address:'172.32.1.1'}],en1:[en]}),en)
  assert.equal(homeInterface({utun0:[en]}),undefined)
  assert(onNetwork(en,'192.168.50.24'))
  assert(!onNetwork(en,'192.168.50.204'))
  assert(!onNetwork(en,'100.64.1.1'))
})
test('only read game files, nested pages and assets under the published root', async t => {
  const dir=mkdtempSync(join(tmpdir(),'titanic-'))
  const out=join(dir,'ship')
  mkdirSync(join(out,'directory'),{recursive:true})
  writeFileSync(join(dir,'private.txt'),'outside')
  writeFileSync(join(out,'index.html'),'game')
  writeFileSync(join(out,'directory/index.html'),'directory')
  writeFileSync(join(out,'room.glb'),'glTF')
  writeFileSync(join(out,'.secret'),'private')
  symlinkSync(dir, join(out,'link'))
  const server=gameServer(out,{address:'127.0.0.1',netmask:'255.255.255.255'})
  t.after(()=>{ server.close(); rmSync(dir,{recursive:true,force:true}) })
  server.listen(0,'127.0.0.1')
  await once(server,'listening')
  const url='http://127.0.0.1:'+server.address().port
  const get=(p,opt)=>fetch(url+p,opt)
  assert.equal(await (await get('/?visit=1')).text(),'game')
  assert.equal(await (await get('/directory')).text(),'directory')
  assert.equal((await get('/room.glb',{method:'HEAD'})).headers.get('content-type'),'model/gltf-binary')
  assert.equal((await get('/',{method:'POST'})).status,405)
  for (const file of ['/link/private.txt','/.secret','/..%2fprivate.txt','/%zz','/unknown','/%00'])
    assert((await get(file)).status>=400,file)
  // fetch replaces the Host header. Send an explicit virtual host via HTTP.
  const badHost = httpGet(url,{headers:{Host:'outside.example'}})
  const [response] = await once(badHost,'response')
  response.resume()
  assert.equal(response.statusCode,403)
})
