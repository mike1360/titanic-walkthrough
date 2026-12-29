import {T,parts,pi,add,block,ell,tube,up,cross,face,ring,bend,wheel,bolts} from './kit.mjs'
import {machines} from './plant.mjs'

// Exposed hinge knuckles and a separate lock case on the pine-faced, insulated leaves.
// Keep the original left-hand pivot, sill height and clear opening.
function coldDoor(){
  block('black',1.2,0,3.275,2.4,.16,6.45,.032)
  for(let j=0;j<7;j++)block('pine',.18+j*.34,0,3.275,.334,.208,6.4,.015)
  for(const side of [-1,1]) {
    for(const z of [.21,6.33])block('pine',1.2,side*.12,z,2.39,.048,.264,.009)
    for(const z of [.76,3.29,5.79]) {
      block('iron',.57,side*.135,z,1.06,.067,.166,.025)
      face('iron',1.079,side*.106,side*.169,z,.10,10)
      for(const x of [.16,.61,1.066])face('nickel',x,side*.15,side*.19,z,.038,6)
      for(let j=0;j<3;j++)up('iron',.052,side*.17,z-.22+j*.15,z-.076+j*.15,.064)
      ell('nickel',.052,side*.17,z+.23,.039)
    }
    const y=side*.21
    block('iron',2.122,side*.14,3.15,.37,.085,.78,.034)
    for(const x of [2.033,2.225])for(const z of [2.853,3.447])face('nickel',x,side*.173,side*.205,z,.022,6)
    face('brass',2.12,side*.16,y,3.23,.115)
    tube('iron',[2.13,y,3.23],[1.63,side*.31,3.49],.051,12,.042)
    tube('dark',[1.7,side*.292,3.45],[1.375,side*.35,3.62],.063)
    ell('brass',1.368,side*.35,3.62,.066)
    face('brass',2.12,side*.18,y,2.986,.056)
    block('black',2.12,y*1.01,2.967,.017,.019,.063)
  }
}
function safe(){
  for(const x of [-.919,.919])for(const y of [-.9,.73]) {
    up('iron',x,y,0,.24,.159,12,.119)
    ring('ink',x,y,.073,.14,.039)
  }
  block('ink',0,-.125,2.16,2.36,1.95,3.86,.084)
  for(const z of [.318,4.077]) {
    block('iron',0,-.116,z,2.4,1.966,.206,.044)
    block('brass',0,.868,z,2.341,.011,.014)
  }
  block('black',0,.85,2.18,2.149,.02,3.443)
  block('green',0,.864,2.18,2.07,.078,3.39,.024)
  for(const [w,h] of [[1.835,3.162],[1.76,3.087]]) {
    for(const a of [-1,1]) {
      block('brass',w*.5*a,.904,2.18,.012,.01,h)
      block('brass',0,.905,2.18+a*h*.5,w,.01,.012)
      for(const b of [-1,1])face('brass',w*.5*a,.90,.912,2.18+b*h*.5,.022,10)
    }
  }
  for(const z of [.952,3.368]){
    for(let i=0;i<3;i++)up('iron',1.052,.896,z-.26+.18*i,z-.092+.18*i,.091)
    for(const h of [-.262,.271])ell('brass',1.052,.896,z+h,.081,.08,.048)
  }
  face('ink',0,.904,.942,2.84,.287,28)
  ring('brass',0,.944,2.84,.261,.024,'y',28)
  for(let i=0;i<30;i++){
    const a=i*pi/15,pt=r=>[r*Math.cos(a),.949,2.84+r*Math.sin(a)]
    tube('china',pt(.229),pt(i%5?.20:.179),.006,5)
  }
  face('brass',0,.947,1.042,2.84,.133,20,.128)
  ring('nickel',0,1.022,2.84,.131,.012,'y')
  face('ink',0,.925,1,1.826,.21,20)
  wheel(0,1.074,1.826,.409,'brass',3)
}

// Front lips keep crockery and supplies from shifting. The narrower versions fit the
// lockers beside the promenade and under passage windows.
function locker(name,w) {
  const a=w/2-.038, slots=w>3?4:2
  for(const x of [-a,a]) {
    block('deal',x,0,1.125,.073,.638,2.25)
    block('pine',x,.319,1.125,.068,.018,2.25)
    for(const z of [.103,1.18,2.17])face('iron',x,.318,.335,z,.014,8)
  }
  for(const z of [.07,1.12,2.18]) {
    block('deal',0,0,z,w-.12,.62,.078)
    block('pine',0,.313,z+.035,w-.136,.033,.143,.009)
    block('deal',0,-.293,z+.047,w-.136,.044,.18)
  }
  const step=(w-.189)/slots
  for(let i=0;i<slots;i++){
    const x=step*(i-(slots-1)/2), z=.112
    if(name.startsWith('stores')){
      block(i%2?'paper':'tan',x,0,z+.333,step*.93,.525,.665,.036)
      for(const dx of [-step*.31,step*.31])block('rope',x+dx,0,z+.333,.021,.545,.68,.005)
      block('rope',x,0,z+.357,step*.937,.546,.022)
    }else if(name.startsWith('polish')&&i%2) {
      block('deal',x,0,.311,step*.76,.261,.128,.034)
      for(let n=0;n<8;n++)for(let k=0;k<2;k++) up('rope',x+(n-3.5)*step*.083,(k-.5)*.118,.109,.25,.032,5)
      up('pine',x,0,.34,.923,.069,12,.048)
      ring('brass',x,0,.406,.068,.016)
    }else{
      for(let j=0;j<4+i%2;j++) {
        const h=z+.081+j*.161, dx=.022*Math.sin(i*23+j*46)
        block('linen',x+dx,0,h,step*.89,.506,.157,.061)
        if(j%2===1)block('stripe',x+dx+step*.235,0,h,.024,.513,.135,.008)
      }
    }
    if(name.startsWith('linen')){
      const r=Math.min(.174,step*.231)
      for(const [dx,dz]of [[-r,0],[r,0],[0,r*1.76]]){
        const h=1.17+r+dz
        face('linen',x+dx,-.23,.237,h,r,16)
        for(const f of [.246,.60,.90])ring('kersey',x+dx,.238,h,r*f,.006,'y',16)
      }
    } else {
      const h=1.163+.622+(i%2)*.187, radius=Math.min(.249,step*.412)
      up(i%2?'green':'zinc',x,0,1.161,h,radius,18)
      for(const k of [1.189,h-.021])ring('nickel',x,0,k,radius,.018)
      up('brass',x,0,h,h+.039,radius*.34)
      up('paper',x,0,h-.412,h-.227,radius+.002,18)
      ring('crimson',x,0,h-.276,radius+.003,.007)
    }
  }
}
function hoist(){
  for(const x of [-1.66,1.66]) {
    block('iron',x,0,3.65,.16,.2,7.3)
    for(const y of [-.109,.114])block('iron',x,y,3.65,.242,.035,7.3)
    for(const z of [.26,2.21,4.66,6.96])face('nickel',x,.127,.162,z,.037,6)
  }
  for(const z of [.14,7.19])block('iron',0,-.146,z,3.5,.18,.26)
  for(const x of [-.58,.58]){
    face('iron',x,-.142,.037,6.672,.492,30)
    for(const y of [-.111,.06])ring('nickel',x,y,6.672,.493,.038,'y',30)
    face('brass',x,.015,.134,6.672,.121,12)
    block('green',x,.147,6.929,.176,.098,.7)
    face('nickel',x,.151,.21,6.672,.071,6)
    for(let i=0;i<27;i++){
      ring('iron',1.075*Math.sign(x),-.04,6.675-i*.146,.086,.018,i%2?'x':'y',9)
    }
    ring('brass',1.075*Math.sign(x),-.04,2.718,.1,.025,'y')
    const xx=1.075*Math.sign(x)
    bend('iron',[[xx,-.04,2.63],[xx,-.04,2.53],[xx+.11,-.04,2.397],[xx,-.04,2.276],[xx-.154,-.04,2.434]],.031)
  }
  cross('iron',-.56,.56,-.025,7.181,.045)
}
function shovel(x,y){
  block('iron',x,y,.532,.728,.061,1.027,.026)
  for(const a of [-1,1])block('iron',x+a*.341,y+.064,.534,.043,.164,1,.017)
  block('nickel',x,y+.038,.058,.718,.021,.106)
  tube('iron',[x,y+.04,.663],[x,y-.049,1.392],.096)
  tube('pine',[x,y-.049,1.392],[x,y-.48,3.901],.065,12,.059)
  for(const a of [-1,1])tube('iron',[x,y-.48,3.864],[x+a*.223,y-.525,4.298],.04)
  cross('pine',x-.229,x+.229,y-.525,4.298,.068)
}
function bunker(name){
  const h=name==='coal_low'?1.54:2.08,m=name==='coke'?'coke':'coal'
  for(const d of [-1,1]) {
    block('iron',2.123*d,0,1.27,.077,2.34,2.54)
    block('iron',0,d*1.167,h/2,4.24,.081,h)
    for(const y of [-1.159,1.159])block('iron',d*2.087,y,1.275,.163,.155,2.55)
  }
  for(const x of [-1.99,-.75,.75,1.99]){
    block('zinc',x,1.222,h/2,.167,.046,h)
    for(const z of [.125,h-.121,h/2])face('iron',x,1.238,1.285,z,.049,6)
  }
  block(m,0,0,h/2-.078,4.168,2.307,h-.14)
  let seed=973*(name==='coal_low'?41:name==='coke'?19:13)
  const rand=()=>((seed=seed*48271%2147483647)/2147483647)
  for(let i=0;i<185;i++){
    const x=(rand()-.5)*3.78,y=(rand()-.5)*1.97
    const z=h-.041+Math.cos(y*1.62)*Math.cos(x*.71)*.648+rand()*.15
    const g=new T.DodecahedronGeometry(.091+rand()*.204).scale(1,.87,.834).rotateX(rand()*pi).rotateZ(rand()*pi)
    add(m,g,x,y,z)
  }
  shovel(name==='coal_low'?-1.37:1.36,1.574)
}
function ash(){
  shovel(1.226,-.148)
  for(const x of [-.986,.346]){
    up('zinc',x,0,.03,1.66,.521,20,.641,true)
    up('ash',x,0,1.455,1.49,.636,20)
    for(const [h,r] of [[.054,.53],[.337,.548],[1.44,.628],[1.644,.645]])ring('iron',x,0,h,r,.028)
    for(let i=0;i<28;i++){
      const t=i*2.399,r=Math.sqrt(i)*.092
      add(i%3?'ash':'coal',new T.IcosahedronGeometry(.12),x+Math.cos(t)*r,Math.sin(t)*r,1.66-r*.259)
    }
    for(const d of [-1,1]){
      const y=.638*d
      block('iron',x,y,1.543,.242,.036,.27)
      face('nickel',x,y,y*1.127,1.564,.056,6)
      up('iron',x,.68*d,1.564,1.882,.026)
    }
    ring('iron',x,0,1.882,.68,.027,'x',17,pi)
    ring('nickel',x,0,2.65,.104,.028,'y')
  }
}
// A recessed painted face. No floor area or extra doorway in the stairwell.
function stairLocker(){
  block('dark',0,0,1.73,2.38,.072,3.46,.012)
  for(const side of [-1,1]){
    block('china',side*1.115,.053,1.73,.15,.114,3.46,.016)
    block('china',side*.938,.062,1.73,.162,.084,3.11,.011)
  }
  for(const z of [.082,3.378])block('china',0,.061,z,2.12,.108,.16,.016)
  // Keep the panel face clear of the rebate so its corner AO does not
  // shade the entire flat centre. Mitred rails step down to the field.
  block('china',0,.064,1.213,1.745,.047,1.68,.011)
  for(const side of [-1,1]){
    block('china',side*.812,.091,1.211,.062,.042,1.64,.016)
    block('china',0,.091,1.211+side*.79,1.573,.042,.061,.015)
  }
  block('china',0,.083,1.211,1.395,.045,1.392,.022)
  for(const z of [.305,2.125,3.185])block('china',0,.069,z,1.75,.084,.19,.014)
  for(let k=0;k<8;k++){
    const z=2.266+k*.108
    const slat=new T.BoxGeometry(1.746,.032,.132).rotateX(.63)
    add('china',slat,0,.075,z)
  }
  for(const z of [.66,2.835]){
    up('brass',1.03,.115,z-.132,z+.132,.033)
    block('brass',.965,.11,z,.117,.02,.245,.009)
  }
  block('brass',-.925,.124,1.613,.145,.043,.36,.014)
  for(const z of [1.477,1.75])face('iron',-.925,.142,.15,z,.015,8)
  face('brass',-.925,.142,.202,1.64,.034)
  ell('brass',-.925,.204,1.64,.071,.045,.071)
  face('black',-.925,.145,.152,1.543,.018,9)
}
export function fittings(name,w) {
  parts.length=0
  if(name.startsWith('frame_'))promenade(name==='frame_s'?1:-1)
  else if(name==='stair_locker')stairLocker()
  else if(name==='safe')safe()
  else if(name==='door_cold')coldDoor()
  else if(/^(linen|polish|stores)/.test(name))locker(name,w)
  else if(name==='hoist')hoist()
  else if(/^(coal|coke)/.test(name))bunker(name)
  else if(name==='ash')ash()
  else machines(name)
  return parts.slice()
}

// Private promenades of the parlour suites. See research/MATERIALS-FIRST.md §3.3.
// The form and colour of individual braces are inferred. Measurements in feet
// from the bulkhead lines and light apertures of deckB2.
function promenade(side){
  const x=(n)=>side*(n-38.7625),y=n=>n+53.805
  function wall(c,start,end,posts,high=true){
    const u=x(c)
    const row=(z,h)=>block('dark',u,y((start+end)*.5),z,.121,end-start,h,.012)
    if(high)row(7.172,.163)
    row(.196,.28)
    row(2.934,.18)
    row(3.068,.063)
    for(const v of posts)block('dark',u,y(v),3.719,.134,.213,6.91,.017)
    for(let j=1;j<posts.length;j++){
      const a=posts[j-1],b=posts[j],span=b-a
      if(span<3.4)continue
      // Low braces rise to the underside of the continuous sill.
      const g=new T.BoxGeometry(.085,Math.hypot(span-.15,2.49),.167)
      g.rotateX((j%2?1:-1)*Math.atan2(2.49,span-.15))
      add('dark',g,u,y((a+b)*.5),1.59)
    }
  }
  wall(45.58,-77.76,-29.85,[-77.64,-75.22,-70.68,-66.02,-61.45,-56.9,-52.35,-47.75,-43.2,-38.75,-34.15,-29.94])
  wall(31.945,-77.76,-38.73,[-77.64,-75.46,-72.14,-68.92,-64.04,-59.38,-54.78,-50.93,-46.4,-41.54,-38.86])
  wall(31.945,-35.87,-29.85,[-35.73,-32.89,-29.94])
  for(const [Y,a,b] of [[-77.753,31.96,45.565],[-29.858,31.96,37.24],[-29.858,40.16,45.565]]){
    for(const z of [.18,2.973,7.162])block('dark',x((a+b)/2),y(Y),z,b-a,.123,z<1?.27:.18,.016)
    const n=Math.ceil((b-a)/4.6)
    for(let j=0;j<=n;j++){
      const X=a+.07+j*(b-a-.14)/n
      block('dark',x(X),y(Y),3.704,.21,.143,6.89,.016)
    }
  }
}
