import {LatheGeometry,Vector2,Vector3} from 'three'

// Bob Read, The Instruments and Equipment of Titanic’s Navigating Bridge,
// Fig. 19 locates a pair in one wing. The other side is mirrored here.
// The Willett Bruce switch shown in Fig. 13 is a comparison for the case,
// handle and engraved legends. Finishes and scale are inferred.
const wall=115.10, height=4.68, face=.118
const front=new Vector3(0,-1,0)
// A turned bezel leaves the dark dial below the engraved face.
const bezel=new LatheGeometry([
  [.143,.076],[.143,.11],[.151,face],[.204,face],[.212,.11],[.212,.076]
].map(([r,d])=>new Vector2(r,-d)),56)

// Single-line capitals on the annular scale. Coordinates run left to
// right and down to up. Use the metalwork batch even very close to the dial.
const strokes={
  A:'002640 1333', C:'4536160501103041', E:'46060040 0333',
  G:'45361605011030414323', I:'2026', L:'060040', N:'00064046',
  M:'0006234640', O:'100105163645413010', R:'00063645433303 2340',
  S:'453616050413334241301001', T:'0646 2620'
}
function engrave(rod,x,word,centre,span){
  const delta=span/word.length
  for(let i=0;i<word.length;i++){
    const paths=strokes[word[i]]
    if(!paths)continue
    const angle=centre+delta*(i-(word.length-1)/2),c=Math.cos(angle),s=Math.sin(angle)
    for(const stroke of paths.split(' ')){
      let last
      for(let j=0;j<stroke.length;j+=2){
        const u=(Number(stroke[j])-2)*.00455, v=.178+(Number(stroke[j+1])-3)*.005
        const p=[x+s*v+c*u,wall-face-.0002,height+c*v-s*u]
        if(last)rod('iron',last,p,.00132,5)
        last=p
      }
    }
  }
}

function whistle({rod,place,bead,ring,box},x){
  const disc=(m,d,e,r,r2=r,segments=48)=>rod(m,[x,wall-d,height],[x,wall-e,height],r,segments,r2)
  disc('iron',-.004,.033,.249,.246)
  disc('brass',.033,.054,.235,.231)
  disc('iron',.054,.079,.229,.219)
  place('steel',bezel,x,wall,height,1,1,1)
  ring('brass',x,wall-.104,height,.213,.0055,front)
  ring('brass',x,wall-.113,height,.146,.004,front)
  engrave(rod,x,'SILENT',0,1.11)
  engrave(rod,x,'TIME CONTROL',-1.91,2.04)
  engrave(rod,x,'SIGNAL CONTROL',1.91,2.15)
  for(const a of [-.735,.735,Math.PI]){
    const u=x+.179*Math.sin(a), v=height+.179*Math.cos(a)
    rod('brass',[u,wall-face,v],[u,wall-.123,v],.011,12,.009)
    rod('iron',[u-.006,wall-.123,v-.003],[u+.006,wall-.123,v+.003],.0015,5)
  }
  // Mechanical end stops flank the pivot. The lever rests at SILENT.
  for(const s of [-1,1])box('brass',x+s*.119,wall-.098,height-.046,.039,.04,.028)
  disc('brass',.079,.123,.049,.049,6)
  disc('steel',.123,.16,.037)
  disc('brass',.16,.169,.024,.02)
  const p=(d,h)=>[x,wall-d,height+h]
  rod('steel',p(.14,.014),p(.163,.105),.023,16,.031)
  rod('steel',p(.163,.104),p(.181,.213),.026,16,.014)
  rod('brass',p(.18,.208),p(.184,.222),.024,18,.022)
  rod('steel',p(.184,.221),p(.208,.314),.014,18,.028)
  bead('steel',x,wall-.208,height+.314,.028,.024)
}

export function fitBridgeControls(kit){
  for(const sign of [1,-1]){
    kit.start(sign>0?9003:9004,0,7.95)
    // Aft and outboard windows already exist in the original cab mesh.
    kit.daylight(sign*43.85,108.76,5.84)
    kit.daylight(sign*47.26,111.93,5.84)
    // The handrail remains the deepest projection. No deck space is lost.
    for(const x of [40.88,41.59])whistle(kit,sign*x)
    kit.finish()
  }
}
