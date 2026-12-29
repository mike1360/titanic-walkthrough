// node --test tools/deep.test.mjs    (WEB=web after publishing)
import { test } from 'node:test'
import assert from 'node:assert/strict'
import fs from 'node:fs'
const web = new URL('../' + (process.env.WEB || ('web')) + '/',import.meta.url)
const { deepSpaces } = await import(new URL('src/deep.js',web))
const expected = {
  deep1: ['T:1027'], deep2p: ['T:1016'], deep2s: ['T:1014'],
  deepLift: ['BOAT:8103'], deepFan: ['E:1257'], deepTank: ['A:1012'],
  deepLockers: ['B:1855','B:1856','B:1857'], deepEngine: [],
  deepCoal1:['T:63'], deepCoal4:['T:68'], deepCoal5:['T:69'], deepCoalPort:['T:30','O:27']
}
for (const [id, refs] of Object.entries(expected)) test(id + ' has furnished geometry, reflection capture, history and a reachable floor for each plan entry', () => {
  const s = deepSpaces.find(r => r.id === id)
  assert.ok(s, 'Missing ' + id)
  assert.deepEqual(s.planRefs, refs)
  assert.ok(s.evidence && s.source && s.confidence && s.things.length)
  if (id === 'deepEngine') assert.equal(s.org[2], -83.9)
  const get = path => fs.readFileSync(new URL('public/'+id+'/'+path,web))
  const meta = JSON.parse(get('room.json'))
  if(id.startsWith('deepCoal')) {
    assert.ok(meta.inventory['coal heap'] && meta.inventory['trimming shovel'])
    assert.equal(s.org[2],-79)
    assert.ok(!s.planRefs.includes('T:54'))
  }
  assert.equal(meta.portals.length, 0, 'Hatches remain sealed at sea')
  const model = get('room.glb')
  assert.equal(model.subarray(0,4).toString(), 'glTF')
  const gltf = JSON.parse(model.subarray(20,20+model.readUInt32LE(12)))
  assert.ok(gltf.meshes.length >= 7)
  assert.ok(gltf.materials.some(m => m.name === 'e_bulb'))
  for (const {name} of gltf.materials) {
    const mat = meta.mats[name.slice(2)]
    assert.ok(mat, 'Missing material ' + name)
    for (const file of [mat.tex,mat.nrm]) if (file) assert.ok(fs.existsSync(new URL('public/tex/'+file,web)), file)
  }
  assert.ok(meta.probes.length && meta.probes.length === meta.envs.length)
  meta.probes.forEach((_,i) => assert.equal(get('env'+i+'.jpg').readUInt16BE(0), 0xffd8))
  const nav = get('nav.bin'), n = nav.readInt32LE(), cell = nav.readInt32LE(8) / 100
  assert.ok(n >= 12 && cell > 0)
  const near = ([x,y,z]) => {
    for (let i=0;i<n;i++) {
      const p=16+8*i
      if (Math.hypot(nav.readInt16LE(p)*cell-x,nav.readInt16LE(p+2)*cell-y,nav.readInt16LE(p+4)/50-z)<.52) return true
    }
    return false
  }
  assert.ok(near(s.spawn),'Spawn outside walkable area')
  for (const t of s.things) {
    assert.ok(near(t.from), t.name + ' is inaccessible')
    assert.ok(t.grade && t.src && t.why && t.text)
  }
  for (const key of refs) {
    const [deck,room] = key.split(':')
    const polygon = (dir,key) => JSON.parse(fs.readFileSync(new URL('../blender/plans/'+dir+deck+'.json',import.meta.url)))[key].find(q=>q.id===+room)
    const poly = (polygon('edits/','add') || polygon('','rooms')).p
    const at = s.planSpawns?.[key] || s.spawn
    const [x,y] = at
    assert.ok(near(at) && poly.filter(([u,v],i) => {
      const [a,b]=poly[(i+1)%poly.length]
      return (v>y)!==(b>y) && x < (a-u)*(y-v)/(b-v)+u
    }).length%2===1,'Entry outside plan '+key)
  }
})
