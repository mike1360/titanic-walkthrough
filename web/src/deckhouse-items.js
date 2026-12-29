import {Vector3} from 'three'
const A=new Vector3(1,0,0),B=new Vector3(0,1,0),pi=Math.PI, round=2*pi

export function fittings(yard){
  const {box,rod,post,bead,ring,reserve,contact}=yard
  function plate(x,y,z,count=1,r=.41){
    contact(x,y,z,r*1.21,r*1.2,.82)
    post('china',x,y,z,r*.78,.035*count+.018,28,r)
    for(let i=0;i<count;i++)ring('china',x,y,z+.047+i*.036,r,.019)
    ring('navy',x,y,z+.061+(count-1)*.036,.91*r,.011)
    ring('brass',x,y,z+.061+(count-1)*.036,.83*r,.005)
    post('china',x,y,z+.035*count+.018,r*.64,.014,24)
  }
  function cup(x,y,z,side=1){
    plate(x,y,z,1,.229)
    post('china',x,y,z+.075,.116,.228,20,.168)
    ring('navy',x,y,z+.268,.165,.011)
    post('satin',x,y,z+.304,.14,.005,20)
    ring('china',x+.185*side,y,z+.19,.074,.023,B)
  }
  function carafe(x,y,z){
    contact(x,y,z,.38,.36,.84)
    post('steel',x,y,z,.22,.055,24)
    bead('steel',x,y,z+.3,.25,.32)
    post('steel',x,y,z+.45,.19,.25,20,.13)
    post('brass',x,y,z+.69,.16,.06)
    bead('satin',x,y,z+.78,.067)
    ring('steel',x-.26,y,z+.41,.19,.033,B)
    rod('steel',[x+.14,y,z+.31],[x+.42,y,z+.63],.095,14,.045)
  }
  function chair(x,y,side){
    reserve(x,y,1.42,1.32)
    const back=x+side*.635
    for(const d of [-.61,.61]){
      post('satin',back,y+d,0,.067,3.12,10)
      for(const k of [1.53,2.83,3.04])post('oak',back,y+d,k,.08,.05)
      post('satin',x-side*.57,y+d,.045,.052,1.3,10,.08)
      post('brass',x-side*.57,y+d,0,.064,.075)
      box('satin',x,y+d,.6,1.22,.072,.07)
    }
    box('satin',x,y,1.22,1.38,1.41,.15)
    box('blue',x,y,1.37,1.34,1.38,.13)
    box('satin',back,y,1.88,.117,1.25,.095)
    box('satin',back,y,2.86,.146,1.4,.16)
    box('blue',back,y,1.98,.127,1.12,.86)
    for(const d of [-.41,-.2,0,.2,.41])
      for(const z of [2.041,2.78])bead('brass',back+side*.068,y+d,z,.023)
  }
  function clock(x,y,z){
    rod('satin',[x,y,z],[x+.16,y,z],.66,36)
    rod('china',[x+.16,y,z],[x+.20,y,z],.58,36)
    ring('brass',x+.193,y,z,.583,.037,A)
    for(let k=0;k<60;k++){
      const a=k*pi/30,c=Math.cos(a),s=Math.sin(a),r=k%5?.488:.427
      rod('iron',[x+.21,y+s*r,z+c*r],[x+.21,y+s*.526,z+c*.526],k%5?.005:.012,5)
    }
    for(const [a,b] of [[.09,.29],[-.23,.29]])
      rod('iron',[x+.22,y,z],[x+.22,y+a,z+b],.025,6,.012)
    bead('brass',x+.236,y,z,.04)
  }
  function mess(){
    const X=16.62,Y=-172.34
    reserve(X,Y,3.2,8.4)
    // Two pedestal bases with splayed feet and a stretcher.
    for(const y of [Y-2.7,Y+2.7]){
      post('satin',X,y,.17,.32,2.24,20,.18)
      for(const [z,r,h] of [[.08,.46,.19],[.29,.37,.155],[1.86,.29,.15],[2.1,.44,.19]])post('satin',X,y,z,r,h,20)
      for(const s of [-1,1])for(const b of [-1,1]){
        rod('satin',[X,y,.41],[X+s*1.17,y+b*.62,.085],.148,10,.075)
        post('brass',X+s*1.17,y+b*.62,0,.09,.09)
      }
    }
    box('satin',X,Y,.44,.21,5.44,.2)
    box('satin',X,Y,2.22,2.94,8.15,.18)
    box('satin',X,Y,2.4,3.31,8.46,.13)
    box('linen',X,Y,2.53,3.34,8.49,.04,0,.119)
    box('wine',X,Y,2.572,.70,8.43,.008,0,.113)
    for(const s of [-1,1]){
      box('linen',X+1.662*s,Y,2.11,.045,8.495,.445)
      box('linen',X,Y+s*4.225,2.11,3.28,.05,.445)
      box('wine',X,Y+s*4.255,2.11,.7,.04,.46)
      box('cream2',X+s*.29,Y,2.581,.017,8.41,.004)
      for(let i=0;i<4;i++){
        const y=Y+(i-1.5)*2.04,x=X+s*1.04
        chair(X+s*(2.09+(i===2&&s===1?.13:0)),y,s)
        plate(x,y,2.574)
        cup(x-.32*s,y-.635*s,2.58,s)
        box('linen',x,y,2.65,.39,.25,.052,s*.11)
        box('navy',x,y+.066,2.703,.31,.018,.004,s*.11)
        for(const b of [-1,1]){
          const Y0=y+b*.536
          contact(x,Y0,2.573,.44,.075,.65)
          box('steel',x+.11*s,Y0,2.579,.353,.049,.034)
          if(b===s)box('steel',x-.172*s,Y0,2.583,.32,.072,.018)
          else for(const d of [-.025,.0,.025])box('steel',x-.119*s,Y0+d,2.58,.186,.010,.016)
        }
      }
    }
    for(const k of [-2.1,2.1])carafe(X,Y+k,2.585)
    for(const y of [Y-.18,Y+.18]){
      post('china',X,y,2.59,.119,.275,14,.084)
      bead('steel',X,y,2.87,.09,.053)
    }
    // Glazed service sideboard beneath the ship's clock.
    const y=-171.9
    box('satin',12.21,y,.19,1.28,6.52,2.39)
    box('oak',12.25,y,2.58,1.45,6.74,.15,0,.112)
    reserve(12.18,y,1.55,6.74)
    for(const d of [-2.4,-.8,.8,2.4]){
      box('satin',12.88,y+d,.38,.08,1.51,1.94)
      box('oak',12.937,y+d,.53,.039,1.28,1.62)
      box('satin',12.962,y+d,.60,.04,1.17,1.49)
      bead('brass',13.055,y+d,2,.078)
      post('satin',12.72,y+d,0,.1,.26)
    }
    clock(11.69,y,5.65)
    plate(12.21,y-1.95,2.73,7)
    carafe(12.38,y+.73,2.73)
    carafe(12.27,y-.26,2.73)
    for(let k=0;k<3;k++)cup(12.4,y+1.49+k*.60,2.73)
    // A framed print and two brass rails on the forward bulkhead.
    for(const [m,w,h,offset] of [['satin',4.75,2.5,.08],['brass',4.55,2.31,.115],['linen',4.46,2.24,.141],['chart',3.99,1.84,.164]])
      box(m,16.05,-163.73-offset,5.08-h/2,w,.055,h)
    for(const s of [-1,1]){
      rod('brass',[16.05+s*2.33,-164.18,6.7],[16.05+s*2.33,-164.18,6.84],.042)
      bead('brass',16.05+s*2.33,-164.18,6.71,.075)
    }
    rod('brass',[13.72,-164.18,6.71],[18.38,-164.18,6.71],.034)
  }
  function pantry(){
    const x=12.45
    reserve(x,-185.1,1.65,6.74)
    box('cream',x,-185.1,.16,1.55,6.68,2.51)
    box('teak',x,-185.1,2.67,1.76,6.83,.21,0,.111)
    for(const y of [-187.55,-185.9,-184.25,-182.6]){
      box('cream2',13.26,y,.33,.125,1.54,2.25)
      box('cream',13.342,y,.39,.06,1.403,2.1)
      bead('brass',13.4,y,2.2,.078)
    }
    for(const z of [4.07,5.51]){
      box('teak',12.24,-185.1,z,1.33,6.63,.115,0,.11)
      rod('brass',[12.886,-188.32,z+.32],[12.886,-181.95,z+.32],.035)
      for(const y of [-188.19,-185.1,-182.01])post('brass',12.886,y,z,.035,.32)
      for(let k=0;k<5;k++){
        const y=-187.58+k*1.22
        if(z<5)plate(12.25,y,z+.115,4+k)
        else {
          const m=k%2?'copper':'china'
          post(m,12.26,y,z+.115,.383,.72,22)
          contact(12.26,y,z+.115,.53)
          ring('brass',12.26,y,z+.781,.376,.021)
          post(m,12.26,y,z+.84,.407,.082,22,.29)
          bead('brass',12.26,y,z+.96,.072,.066)
        }
      }
    }
    for(const y of [-187.22,-186.41,-185.61])cup(x,y,2.88)
    carafe(x,-184.75,2.88)
    box('steel',12.38,-183.36,2.88,1.33,1.76,.056)
    box('iron',12.38,-183.36,2.94,1.03,1.55,.014)
    for(const d of [-.23,.23]){
      post('brass',11.86,-183.36+d,2.94,.055,.73)
      rod('brass',[11.86,-183.36+d,3.67],[12.43,-183.36+d,3.67],.044)
      post('brass',12.43,-183.36+d,3.49,.048,.19)
    }
  }
  function folds(x,y,z,count,across=false){
    const loc=(u,v)=>[x+(across?v:u),y+(across?u:v)]
    const board=(m,u,v,h,a,b,t)=>box(m,...loc(u,v),z+h,across?b:a,across?a:b,t)
    for(let i=0;i<count;i++){
      const v=i*.39, offset=Math.sin(i*1.6)*.08
      for(const side of [-1,1]){
        const u=offset+side*.88
        board('teak',u,v,0,.107,.134,4.52)
        board('teak',u,v+.139,.16,.102,.115,3.35)
        const p=loc(u,v-.095)
        if(across)rod('brass',[p[0],p[1],z+1.93],[p[0]+.29,p[1],z+1.93],.065)
        else rod('brass',[p[0],p[1],z+1.93],[p[0],p[1]+.29,z+1.93],.065)
      }
      for(let k=0;k<15;k++)board('teak',offset,v, .29+k*.289,1.77,.067,.207)
      for(const h of [.1,3.72,4.34])board('teak',offset,v,h,1.85,.122,.116)
      board('canvas',offset,v+.074,1.84,1.38,.06,1.54)
      board('brass',offset,v+.131,3.37,1.52,.061,.068)
      for(const k of [-.46,0,.46])board('green',offset+k,v+.119,1.84,.117,.031,1.54)
    }
    reserve(...loc(0,count*.195),across?count*.39+.18:1.93,across?1.93:count*.39+.18,4.52)
  }
  function chest(x,y,z,w=2.6,d=1.4){
    box('teak',x,y,z,w,d,1.35)
    box('iron',x,y,z+1.18,w+.03,d+.03,.043)
    for(const s of [-1,1]){
      box('iron',x+s*w*.33,y,z+.05,.112,d+.06,1.347)
      box('brass',x,y+d*s*.51,z+.9,.23,.058,.28)
      rod('rope',[x+w*s*.509,y-.23,z+.9],[x+w*s*.509,y+.23,z+.9],.056)
    }
    reserve(x,y,w,d,1.36)
  }
  function stores(i){
    const z=2.75
    if(i===35){
      for(const y of [-174.0,-171.07,-168.11,-165.27])folds(-15.6,y,0,5,true)
      chest(-12.29,-164.65,0)
    }else if(i===21){
      folds(-8.89,-306.55,z,10,true)
      folds(-8.89,-303.64,z,10,true)
      chest(-2.8,-306.61,z,3.1)
      chest(.69,-306.61,z,3.1)
      // Rope quoits and shuffleboard cues stowed on the after side.
      for(let k=0;k<6;k++)ring(k%2?'rope':'canvas',-2.74,-306.57,z+1.47+k*.142,.448,.079)
      for(let k=0;k<4;k++){
        const a=-306.34-k*.28
        rod('teak',[2.67,a,z+.205],[8.15,a,z+.205],.052)
        for(const d of [-1,1])rod('oak',[2.68,a,z+.205],[2.20,a+d*.123,z+.205],.048)
      }
      for(const a of [3.34,7.42])box('oak',a,-306.83,z,.172,1.72,.171)
      reserve(5.5,-306.82,6.62,1.52,1.27)
    }else{
      chest(-3.41,-300.78,z,3.32,1.85)
      chest(-3.30,-298.45,z,3.47,1.82)
      chest(-3.45,-300.78,z+1.35,3.21,1.79)
      for(let n=0;n<3;n++){
        const x=-3.96+n*.73
        post('copper',x,-298.45,z+1.35,.31,.48)
        ring('steel',x,-298.45,z+1.83,.31,.025)
        bead('brass',x,-298.45,z+1.88,.068)
      }
      // Cloak pegs, rolled canvas and a slatted bench.
      box('teak',-5.4,-293.72,z+4.37,7.03,.2,.44)
      for(let i=0;i<7;i++){
        const x=-8.45+i
        rod('brass',[x,-293.8,z+4.3],[x,-294.11,z+4.56],.049)
        bead('brass',x,-294.11,z+4.56,.064)
        if(i%3===1){
          const y=-294.13, m=i===1?'wool':'wine'
          // Double-breasted coat, sleeves and a turned collar on a wooden peg.
          post(m,x,y,z+1.61,.48,2.28,18,.32)
          bead(m,x,y,z+3.88,.51,.36,.35)
          for(const s of [-1,1]){
            rod(m,[x+s*.39,y,z+4.01],[x+s*.57,y-.12,z+2.18],.179,12,.113)
            rod('brass',[x+s*.565,y-.118,z+2.26],[x+s*.562,y-.116,z+2.31],.119)
            rod(m,[x+s*.27,y-.24,z+4.14],[x+s*.047,y-.382,z+3.52],.107,9,.03)
            for(let k=0;k<3;k++)bead('brass',x+s*.097,y-.35-k*.021,z+3.39-k*.26,.032)
          }
          post(m,x,y,z+4.08,.26,.212,16,.2)
          ring('rope',x,y,z+4.375,.134,.029,B)
        }
      }
      for(const x of [-8.55,-5.39,-2.26])box('iron',x,-294.32,z,.14,1.43,1.20)
      for(let q=0;q<5;q++)box('teak',-5.4,-293.79-q*.286,z+1.2,6.85,.215,.125)
      reserve(-5.4,-294.32,6.85,1.5)
    }
  }
  function wheel(x,y,z,r,side=1){
    ring('red',x,y,z,r,r*.084,A)
    for(let i=0;i<5;i++){
      const a=round*i/5
      rod('red',[x,y,z],[x,y+r*Math.cos(a),z+r*Math.sin(a)],r*.051)
    }
    rod('brass',[x-.18*side,y,z],[x+.08*side,y,z],r*.155)
  }
  function gauge(x,y,z,s,r=.34){
    const face=(m,d,rad,h)=>rod(m,[x+s*d,y,z],[x+s*(d+h),y,z],rad,28)
    face('brass',0,r,.173)
    face('china',.173,r*.90,.027)
    ring('brass',x+s*.2,y,z,r*.938,r*.066,A)
    for(let i=-9;i<=9;i++){
      const a=i*.244,cs=Math.cos(a),sn=Math.sin(a)
      rod('iron',[x+s*.211,y+sn*r*.67,z+cs*r*.67],[x+s*.211,y+sn*r*.81,z+cs*r*.81],i%3?.006:.014,5)
    }
    rod('red',[x+s*.224,y,z],[x+s*.224,y+.39*r,z+.55*r],.024,7,.008)
    bead('brass',x+s*.226,y,z,.039)
  }
  function fan(cx,cy,z,s=1,small=false){
    // Riveted centrifugal fan case with a screened inlet, shaft and drive
    // motor. The square outlet rises through the overhead casing.
    const r=small?1.23:1.56, h=z+r+.63, X=d=>cx+d*s
    const axial=(m,a,b,y,z,r,n=28)=>rod(m,[X(a),y,z],[X(b),y,z],r,n)
    box('iron',cx,cy,z,2.13,2*r+.45,.21)
    box('casting',cx,cy,z+.21,1.92,2*r+.22,.23)
    reserve(cx,cy,2.4,2*r+.32,r*2+.55)
    axial('casting',-.79,.68,cy,h,r,34)
    axial('iron',.69,.79,cy,h,r*.78)
    for(const a of [-.74,.73])ring('iron',X(a),cy,h,r,.097,A)
    for(const k of [.81,.66,.51,.34,.16])ring('steel',X(.88),cy,h,r*k,.022,A)
    ring('casting',X(.839),cy,h,r*.788,.084,A)
    for(let k=0;k<18;k++){
      const a=k*round/18,C=Math.cos(a),S=Math.sin(a)
      axial('steel',.715,.824,cy+C*r*.918,h+S*r*.918,.049,6)
      if(k%2===0){
        rod('steel',[X(.94),cy,h],[X(.86),cy+C*r*.8,h+S*r*.8],.027)
        rod('casting',[X(.804),cy+C*r*.226,h+S*r*.226],[X(.812),cy+Math.cos(a+.39)*r*.665,h+Math.sin(a+.39)*r*.665],.11,8,.129)
      }
    }
    axial('green',.78,1.06,cy,h,r*.19)
    axial('brass',1.04,1.15,cy,h,r*.089,8)
    box('casting',cx,cy+.64*r,h,1.45,.79*r,1.03*r)
    box('cream2',cx,cy+.64*r,h+1.03*r,1.32,.73*r,1.2)
    for(const a of [.97,1.05])box('iron',cx,cy+.64*r,h+r*a,1.58,.85*r,.078)
    post('cream2',cx,cy+.64*r,h+r+1.16,.515,Math.max(.22,5.67+z-h-r-1.1),22)
    post('iron',cx,cy+.64*r,h+r+1.16,.567,.13)
    rod('copper',[X(.08),cy-r-.08,z+.34],[X(.08),cy-r-.08,h],.06)
    gauge(X(.12),cy-r-.08,h,s,.254)
    wheel(X(.42),cy-r-.08,z+1.16,.27,s)
    axial('brass',.08,.48,cy-r-.08,z+1.16,.069)
    const u=cy-r-.31
    if(!small){
      box('iron',cx,u-.58,z,1.71,1.21,.43)
      reserve(cx,u-.58,1.71,1.21)
      axial('green',-.62,.58,u-.6,z+1.08,.535,28)
      for(let n=-4;n<=4;n++)ring('iron',X(n*.13),u-.6,z+1.08,.52,.049,A)
      axial('brass',.59,.69,u-.6,z+1.08,.24)
      axial('iron',.69,.85,u-.6,z+1.08,.083)
    }
  }
  function tanks(id){
    const side=id===10?-1:1, face=-side, x=side*19.1, px=side*15.87
    for(const y of (id===10?[-209.66,-217.03]:[-209.61,-217.09,-228.72])){
      // Steel tank with hoops, two staggered rows of rivets and a raised lid.
      post('iron',x,y,0,3.08,.23,38)
      post('casting',x,y,.23,2.94,6.04,38)
      reserve(x,y,5.99,5.99,6.48)
      for(const z of [.38,2.48,4.61,6.25]){
        post('green',x,y,z-.105,3.008,.21,38)
        ring('steel',x,y,z-.103,2.984,.022)
        for(let k=0;k<32;k++){
          const a=round*(k+(z>3?.5:0))/32
          bead('iron',x+Math.cos(a)*2.995,y+Math.sin(a)*2.995,z,.059)
        }
      }
      post('iron',x,y,6.3,.94,.32,26)
      rod('cream2',[x,y,6.6],[x,y,8.71],.41,20)
      post('green',x,y,6.64,.61,.149)
      for(const z of [1.46,5.48]){
        rod('copper',[px+side*.86,y,z],[px-side*.48,y,z],.14)
        rod('brass',[px+side*.33,y,z],[px+side*.17,y,z],.276,18)
      }
      post('copper',px-side*.45,y,1.41,.134,4.12)
      post('brass',px-side*.45,y,2.26,.245,.34)
      wheel(px-side*.925,y,2.46,.456,face)
      rod('brass',[px-side*.45,y,2.46],[px-side*.886,y,2.46],.087)
      gauge(px-side*.504,y,4.78,face,.454)
      reserve(px-side*.209,y,1.41,1.13,5.52)
      for(const d of [-1,1]){
        const r=2.31
        post('brass',x+face*r,y+d*2.04,1.45,.059,3.99)
        for(let k=0;k<10;k++)post('brass',x+face*r,y+d*2.04,1.528+k*.416,.106,.023)
      }
    }
    const Y=id===10?-228.84:-232.42
    for(let i=0;i<3;i++){
      const u=side*(11.86+i*.38)
      rod('copper',[u,Y,7.63],[u,-205.60,7.63],.109)
      for(let k=0;k<5;k++){
        const y=-207.31-4.46*k
        rod('brass',[u,y-.17,7.63],[u,y+.17,7.63],.154)
      }
      post('copper',u,Y,.15,.108,7.51)
    }
    if(id===10){
      chest(-18.81,-228.03,0,3.05)
      for(let k=0;k<4;k++)ring('rope',-18.61,-228.05,1.43+.128*k,.53,.07)
    }else{
      // Space left by the after door for the engineers.
      box('teak',12.21,-222.42,1.31,1.53,5.13,.164)
      for(const y of [-224.37,-220.3])box('iron',12.21,y,0,1.06,.15,1.34)
      reserve(12.21,-222.42,1.53,5.13)
    }
  }
  return {mess,pantry,stores,fan,tanks}
}
