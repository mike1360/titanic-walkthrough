// Auxiliary plant. These models are an interpretation of period practice.
// Structure, scale and mechanical detail are not builders' drawings.
import {pi,block,ell,tube,up,cross,face,ring,bend,wheel,instrument,bolts,valve} from './kit.mjs'

function bed(w,d){
  block('iron',0,0,.139,w,d,.278,.042)
  block('green',0,0,.304,w-.106,d-.1,.133,.04)
  for(const y of [-1,1])for(let j=0;j<6;j++) {
    const x=(w-.42)*(j/5-.5)
    up('nickel',x,y*(d/2-.192),.361,.429,.076,6)
  }
}
function dynamo(){
  bed(6.99,3.11)
  // Paired cylinders carried on inclined standards, slide bars, crossheads and crank throws.
  cross('nickel',-3.18,3.3,0,1.91,.143,20)
  for(const x of [-2.47,-.928]){
    for(const a of [-1,1]) {
      const dx=x+a*.535
      for(const b of [-1,1]) {
        tube('green',[dx,b*1.012,.347],[dx,b*.426,4.021],.134,12,.088)
        up('green',dx,b*1.012,.347,.556,.177)
        up('brass',dx,b*.446,3.806,4.052,.112)
      }
      block('green',dx,0,1.032,.327,.525,1.366,.082)
      cross('iron',dx-.181,dx+.18,0,1.91,.355,20)
      cross('brass',dx-.19,dx+.195,0,1.91,.216,20)
      up('nickel',x+a*.302,.009,2.71,3.931,.041)
      up('brass',x+a*.306,.009,3.777,4.057,.079)
    }
    const y=x<-2?.326:-.326
    for(const a of [-1,1]) {
      const dx=x+a*.211
      tube('green',[dx,0,1.91],[dx,y,2.178],.133)
      cross('nickel',x-.246,x+.246,y,2.178,.11)
      cross('brass',dx-.043,dx+.043,y,2.178,.14)
    }
    tube('nickel',[x,y,2.18],[x,0,3.174],.08,12,.052)
    block('green',x,0,3.139,.675,.283,.264,.043)
    face('nickel',x,.132,.162,3.139,.089,8)
    up('nickel',x,0,3.26,4.11,.084)
    up('brass',x,0,3.782,4.05,.159)
    up('green',x,0,4.057,5.139,.611,28)
    for(const z of [4.031,5.13]){
      up('iron',x,0,z-.067,z+.074,.712,28)
      bolts(x,0,z+.073,.638,12,.044)
    }
    for(const z of [4.207,4.952])ring('brass',x,0,z,.61,.021,'z',28)
    block('ink',x,.607,4.59,.37,.035,.227,.016)
    for(const dx of [-.141,.141])face('brass',x+dx,.606,.647,4.591,.021,6)
    bend('copper',[[x-.254,.08,5.178],[x-.254,.08,5.411],[x-.303,.256,5.513],[x-.373,.758,5.516],[x-.397,.98,5.38],[x-.397,.98,4.98]],.058)
    up('copper',x-.392,.98,1.126,5.14,.057)
    bend('copper',[[x-.392,.98,1.16],[x-.392,.981,.958],[x-.393,.894,.872],[x-.394,.475,.872],[x-.394,.075,.931]],.057)
    face('brass',x-.394,.49,.572,.877,.075)
    for(const z of [1.3,4.054,4.95])up('brass',x-.392,.98,z-.06,z+.06,.086)
    wheel(x-.397,1.128,4.664,.2,'crimson',4)
  }
  cross('copper',-3.091,-.49,-.741,4.646,.146,20)
  for(const x of [-3.036,-1.69,-.497])cross('brass',x-.057,x+.062,-.741,4.646,.227,18)
  // Flywheel, turned rim, split hub and shaft collars.
  for(const x of [.021,.239]) {
    ring('green',x,0,1.91,1.371,.127,'x',44)
    ring('nickel',x,0,1.91,1.462,.041,'x',44)
  }
  tube('nickel',[.021,0,1.91],[.239,0,1.91],1.474,44,1.474,true)
  cross('green',-.124,.35,0,1.91,.349,24)
  for(let j=0;j<10;j++){
    const a=j*pi/5
    tube('green',[.127,0,1.91],[.127,1.33*Math.sin(a),1.91+1.33*Math.cos(a)],.111,9,.072)
  }
  // Armature, field yoke and commutator bars with brass brush carriers.
  cross('ink',.407,1.224,0,1.91,.84,36)
  for(let j=0;j<36;j++) {
    const a=j*pi/18,y=.858*Math.cos(a),z=1.91+.858*Math.sin(a)
    const umber=j%2?'brass':'copper'
    cross(umber,.462,1.178,y,z,.071,8)
  }
  for(const x of [.474,1.127])ring('iron',x,0,1.91,.919,.04,'x',32)
  for(const y of [-1,1]) {
    block('ink',.79,y*.992,1.91,.371,.222,.236,.023)
    block('brass',.79,y*1.076,2.14,.137,.1,.561,.02)
    up('green',2.134,y*.681,.341,1.403,.321)
  }
  cross('green',1.225,2.742,0,1.91,1.172,36)
  for(let j=0;j<20;j++) {
    const a=j*pi/10
    cross('green',1.31,2.657,1.172*Math.sin(a),1.91+1.172*Math.cos(a),.059,8)
  }
  for(const x of [1.267,2.71]){
    cross('iron',x-.074,x+.074,0,1.91,1.239,36)
    ring('brass',x,0,1.91,1.237,.018,'x',36)
    for(let j=0;j<16;j++) {
      const a=j*pi/8
      cross('nickel',x-.117,x+.117,1.076*Math.sin(a),1.91+1.076*Math.cos(a),.058,6)
    }
  }
  block('green',3.13,0,1.1,.395,.476,1.543,.046)
  cross('green',2.815,3.355,0,1.91,.382,20)
  cross('brass',3.354,3.405,0,1.91,.238,20)
  for(const x of [1.694,2.342]){
    block('ink',x,0,3.227,.35,.427,.38,.029)
    for(let j=0;j<4;j++)up('china',x,0,3.401+j*.078,3.466+j*.078,j%2?.093:.123)
    up('brass',x,0,3.639,3.848,.056)
  }
  bend('copper',[[1.694,0,3.744],[1.694,-.351,4.071],[1.972,-.65,4.062],[2.342,-.421,4.061],[2.342,0,3.733]],.042)
  up('copper',-1.699,.722,3.978,5.333,.047)
  instrument(-1.699,.783,5.36,.239)
}

function switchboard(){
  block('iron',0,-.144,.172,4.094,.78,.344,.045)
  for(const x of [-1.918,0,1.918])block('iron',x,-.18,3.54,.146,.268,6.66)
  for(const side of [-1,1]) {
    const x=side*.956
    block('slate',x,0,3.592,1.849,.151,6.31,.042)
    for(const z of [.63,4.348,6.436])for(const dx of [-.765,.765])face('nickel',x+dx,.046,.112,z,.044,6)
    instrument(x,.11,5.738,.593,side<0?1:2)
    block('brass',x,.074,4.829,.732,.049,.143,.011)
    for(let k=0;k<5;k++) {
      const dx=x+(k-2)*.324
      for(const z of [2.57,3.87]) {
        face('china',dx,.056,.178,z,.104)
        face('brass',dx,.147,.22,z,.075,6)
      }
      const p=[dx,.21,2.566], q=[dx,k%2?.689:.377,3.57]
      tube('copper',p,q,.042)
      ell('black',...q,.079,.077,.144)
      block('china',dx,.081,1.581,.185,.081,.532,.024)
      for(const z of [1.418,1.749])face('brass',dx,.119,.166,z,.057)
    }
    for(const dx of [-.45,.45]){
      face('black',x+dx,.041,.157,4.334,.202,16)
      ring('brass',x+dx,.156,4.334,.172,.017,'y')
      block('china',x+dx,.179,4.334,.161,.07,.042)
    }
  }
}
function tank(oil){
  const m=oil?'green':'zinc'
  bed(7.24,2.83)
  block(m,0,-.184,2.97,7.164,2.258,5.196,.127)
  for(const side of [-1,1]){
    for(const z of [.575,2.841,5.372]){
      block('iron',0,-.184+side*1.14,z,7.17,.069,.134)
      block('iron',side*3.558,-.184,z,.096,2.278,.134)
      for(let i=0;i<27;i++)face('nickel',.264*(i-13),-.184+side*1.15,-.184+side*1.206,z,.033,7)
    }
  }
  for(const x of [-3.415,-1.203,1.203,3.415]){
    block(m,x,.96,2.943,.163,.086,4.969,.021)
    for(let j=0;j<16;j++)face('iron',x,.992,1.04,.783+j*.29,.031,7)
  }
  for(const x of [-2.245,2.245]) {
    face('iron',x,.935,1.041,3.928,.723,28)
    face(m,x,1.04,1.089,3.928,.63,28)
    for(let i=0;i<12;i++)face('nickel',x+.669*Math.cos(i*pi/6),1.039,1.084,3.928+.669*Math.sin(i*pi/6),.045,6)
    bend('brass',[[x-.23,1.06,3.87],[x-.23,1.196,3.93],[x+.23,1.196,3.93],[x+.23,1.06,3.87]],.032)
    up('iron',x,-.16,5.537,5.872,.32,24)
    up(m,x,-.16,5.872,5.937,.488,24)
    bolts(x,-.16,5.937,.398,12,.051)
    face('green',x,.935,1.264,1.591,.214)
    wheel(x,1.38,1.591,.345,'crimson')
  }
  block('ink',0,.962,3.22,.69,.125,3.974,.054)
  up('china',0,1.09,1.38,5.14,.069)
  up(oil?'copper':'green',0,1.091,1.38,3.976,.075)
  for(const x of [-.142,.142])up('nickel',x,1.091,1.376,5.151,.029)
  for(let j=0;j<29;j++) block('brass',-.225,1.047,1.589+.112*j,j%4?.095:.158,.034,.014)
  for(const z of [1.38,5.113])up('brass',0,1.09,z-.101,z+.101,.176)
}
function pump(){
  bed(5.71,2.76)
  for(const x of [-1.709,.96]) {
    for(const z of [.53,2.932]){
      up('green',x,0,z,z+1.103,.58,24)
      for(const zz of [z,z+1.103]){
        up('iron',x,0,zz-.071,zz+.072,.727,24)
        bolts(x,0,zz+.071,.651,12,.039)
      }
      for(const zz of [z+.196,z+.916])ring('brass',x,0,zz,.579,.026)
    }
    up('nickel',x,0,1.721,2.97,.097)
    up('brass',x,0,1.737,1.936,.182)
    up('brass',x,0,2.606,2.871,.178)
    for(const a of [-.398,.398])for(const b of [-.398,.398])up('green',x+a,b,1.684,2.96,.066)
    up('copper',x,.343,4.086,4.325,.054)
    instrument(x,.396,4.34,.265)
    for(const z of [.834,3.47]) {
      cross('iron',x+.5,x+1,0,z,.152)
      cross('brass',x+.64,x+.742,0,z,.236,16)
    }
    up('zinc',x+.955,0,.797,3.59,.137,16)
    valve(x+.955,0,2.145)
    face('zinc',x,.4,.947,.987,.137)
    ring('brass',x,.789,.987,.179,.067,'y')
  }
  cross('zinc',-2.603,2.398,.947,.982,.188,20)
  for(const x of [-2.571,-.562,1.714,2.396])cross('green',x-.067,x+.067,.947,.982,.293,20)
}
// Brine coils behind open slats keep the return bends and supply cocks visible.
function bank(kind){
  const covered=kind==='evaporator',hot=kind==='heater',pipe=hot?'copper':'zinc'
  const y=(covered||hot) ? .67 : 0
  if(covered||hot){
    block(hot?'iron':'deal',0,-.629,3.174,6.391,2.193,6.28,.13)
    for(let n=-8;n<=8;n++){
      block(hot?'zinc':'pine',n*.388,-1.749,3.179,.378,.078,6.204)
    }
    if(hot){
      block('zinc',0,-.443,5.746,6.617,1.983,1.69,.11)
      for(let i=-2;i<=2;i++)block('iron',i*1.52,-.413,5.743,.116,2.117,1.781)
    }
  }
  for(const x of [-3.19,-1.62,0,1.62,3.19])block('iron',x,y-.167,3.219,.139,.181,6.406)
  const n=hot?9:12
  for(let j=0;j<n;j++) {
    const z=.49+j*.479
    cross(pipe,-2.958,2.958,y,z,.11,14)
    if(j===n-1)break
    const x=j%2?-2.958:2.958, dx=j%2?-.246:.246
    bend(pipe,[[x,y,z],[x+dx*.717,y,z+.064],[x+dx,y,z+.239],[x+dx*.717,y,z+.415],[x,y,z+.479]],.11)
  }
  for(let i=-9;i<=9;i++)block(hot?'iron':'pine',i*.329,y+.238,hot?2.448:3.169,.139,.099,hot?4.334:5.86,.016)
  for(const z of [.355,2.457,hot?4.531:5.98]) {
    block(hot?'iron':'pine',0,y+.328,z,6.417,.091,.131,.017)
    for(let i=-9;i<=9;i+=3)face('nickel',i*.329,y+.352,y+.394,z,.03,6)
  }
  up(pipe,3.425,y+.176,.117,6.441,.145,16)
  valve(3.425,y+.176,2.972,.136)
  instrument(3.425,y+.34,4.391,.255)
  for(const z of [.241,6.343])up('iron',3.425,y+.176,z-.05,z+.05,.228)
}
export function machines(name) {
  if(name==='dynamo')dynamo()
  else if(name==='switchboard')switchboard()
  else if(name==='brine_pump')pump()
  else if(name==='oil_tank'||name==='brine_tank')tank(name==='oil_tank')
  else if(['evaporator','heater','cooling'].includes(name))bank(name)
  else throw Error('No plant model '+name)
}
