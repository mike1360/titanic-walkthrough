// Run from the repository with npm --prefix web run test:ship.
// Keep Vite alive while tests run in child processes. A fresh port gives
// deterministic assets even if another checkout is in use on this machine.
import {spawn} from 'node:child_process'
import {fileURLToPath} from 'node:url'
import {mkdtemp} from 'node:fs/promises'
import {join} from 'node:path'
import {tmpdir} from 'node:os'
import {createServer} from '../web/node_modules/vite/dist/node/index.js'
const cwd=fileURLToPath(new URL('../',import.meta.url))
const out=await mkdtemp(join(tmpdir(),'titanic-walk-'))
process.env.STILL='tests'
const server=await createServer({root:join(cwd,'web'),server:{host:'localhost',port:5420}})
await server.listen()
const port=String(server.httpServer.address().port)
async function run(file,...argv){
  console.log('Running',file)
  const env={...process.env,PORT:port,RENDER:'1'}
  await new Promise((ok,bad)=>{
    const child=spawn(process.execPath,['tools/'+file+'.mjs',...argv],{cwd,env,stdio:'inherit'})
    child.on('error',bad)
    child.on('exit',code=>code===0?ok():bad(Error(file+' exited with '+code)))
  })
}
try{
  await run('t/staircase-review',port)
  await run('t/steward',port)
  await run('t/directory',port)
  await run('t/plan-review',port)
  await run('t/bath',port)
  await run('t/returns',port)
  await run('deep-stores')
  await run('deckhouse-review',port)
  await run('deep-browser')
  await run('t/sets',port)
  await run('t/survey',port,out)
  console.log('Fresh walkthrough results',join(out,'survey.json'))
}finally{await server.close()}
