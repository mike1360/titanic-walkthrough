import {execFileSync} from 'node:child_process'
import {fileURLToPath} from 'node:url'
const root=fileURLToPath(new URL('../../', import.meta.url))
const port=process.argv[2] || '5402'
execFileSync('npm',['--prefix','web','test'],{cwd:root,stdio:'inherit'})
for(const script of ['hall','controls','optics'])
  execFileSync(process.execPath,['tools/t/'+script+'.mjs',port],{cwd:root,stdio:'inherit'})
