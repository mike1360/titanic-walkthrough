import P from 'puppeteer-core'
import assert from 'node:assert/strict'
const port=process.argv[2]||5402
const b=await P.launch({executablePath:process.env.CHROME||'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true,args:['--use-angle=metal']})
const p=await b.newPage(),errors=[]
p.on('pageerror',e=>{errors.push(e.message);console.error(e.message.slice(0,120))})
p.on('console',m=>{if(m.type()==='error'){errors.push(m.text());console.log(m.text().slice(0,160))}})
try{
 await p.setViewport({width:1200,height:750})
 await p.emulateMediaFeatures([{name:'prefers-reduced-motion',value:'reduce'}])
 const url='http://'+(process.env.TITANIC_HOST||'localhost')+':'+port+'/directory/index.html'
 await p.goto(url)
 await p.waitForSelector('tbody tr a')
 assert.match(await p.$eval('#count',n=>n.textContent),/286/)
 await p.click('[data-group="allReview"]')
 assert.match(await p.$eval('#count',n=>n.textContent),/of 9 records/)
 assert.equal(await p.$$eval('tbody tr td:nth-child(3) a',a=>a.length),9)
 await p.click('[data-group="Fitted interior"]')
 assert.match(await p.$eval('#count',n=>n.textContent),/132/)
 await p.type('#search','lift machinery')
 const href=await p.$eval('tbody tr a',a=>a.href)
 assert.ok(href.includes('deepLift'))
 await p.click('tbody tr a')
 await p.waitForFunction(()=>document.querySelector('#bar')&&!document.querySelector('#bar').hidden,{timeout:60000})
 await p.waitForSelector('#intro',{hidden:true})
 await p.click('#map')
 await p.waitForSelector('#ship canvas',{timeout:20000})
 if(await p.evaluate(()=>!!window.__gs)){
  await p.waitForFunction(()=>!!window.__plan?.P)
  const result=await p.evaluate(()=>{
    const P=__plan
    const summary=[]
    for(const [deck,id] of [['BOAT',13],['BOAT',8103],['B',1855],['C',249],['C',345],['E',373],['E',376],['F',321],['O',8],['T',1027],['T',63]]){
      const r=P.P.decks.find(d=>d.id===deck).rooms.find(q=>q.id===id)
      const home=r&&P.built(r)
      summary.push([deck+id,home,home&&P.arrival(r,home)])
    }
    return summary
  })
  console.log(JSON.stringify(result))
  assert.deepEqual(result.map(r=>r[1]),['boatdeck','deepLift','deepLockers','deckC5','stair2a','deckE1','deckE4','stair3','deckO2','deep1','deepCoal1'])
  assert.deepEqual(result[3][2],{room:4})
  assert.deepEqual(result[8][2],{room:0})
 }
 await p.goto(new URL('review.html#E393',url).href)
 assert.equal(await p.$$eval('article img',l=>l.filter(n=>n.naturalWidth>0).length),9)
 assert.equal(await p.$$eval('article svg',l=>l.length),9)
 assert.equal(await p.$$eval('article a.go',l=>l.filter(a=>a.origin===location.origin).length),9)
 if(process.env.CAPTURE)await p.screenshot({path:process.env.CAPTURE})
 await p.setViewport({width:390,height:750,isMobile:true,hasTouch:true})
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true)
 await p.goto(url)
 await p.setViewport({width:390,height:750,isMobile:true,hasTouch:true})
 const width=await p.evaluate(()=>[document.documentElement.scrollWidth,innerWidth])
 assert.equal(width[0],width[1])
 assert.equal(errors.length,0)
 console.log('Directory counts, search, lift machinery visit, deck plans and phone width passed')
}finally{b.process().kill()}
