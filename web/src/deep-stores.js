import * as T from 'three'

// After well-deck stores. A peg rail and lashings above the existing sloping
// bins (furn_stores.py). Everything stays inside the bins' collision footprint.
// These are conjectural working stores, not a documented inventory.
const v=(...p)=>new T.Vector3(...p)
const tau=Math.PI*2
export function rigStores(deck){
  for(const [room,x,wall] of [[4,12.94,-420.93],[5,-13.06,-421.27]]){
    const group=deck.groups.get(room)
    if(!group||group.children.some(o=>o.name==='Deck gear'))continue
    const points=[],colors=[],indices=[],inventory=[],thread=[]
    const lamp=v(room===4?-.11:.52,2.77,8.12)
    const iron=0x48403a, brass=0xae7e3f, teak=0x865334, rope=0xa57847
    // Work in local feet. The wall battens project into the room by about
    // 0.3 ft. Bake the ceiling lamp into one draw call per visible store.
    function add(g,hex,shade=1){
      const {position:p,normal:n,uv}=g.attributes, base=points.length/3
      const twist=g.type==='TubeGeometry' && g.parameters.tubularSegments===58
      const canvas=g.type==='CylinderGeometry'&&g.parameters.radiusTop>.2
      const c=new T.Color(hex),a=v(),d=v(),b=v()
      for(let i=0;i<p.count;i++){
        a.fromBufferAttribute(p,i);b.fromBufferAttribute(n,i)
        d.subVectors(lamp,a)
        const r=d.lengthSq(), dot=Math.max(0,d.normalize().dot(b))
        const l=(.25+13.5*dot/(5+r))*shade*(a.y<.49?.74:1)
        thread.push(twist?uv.getX(i):a.x,twist?uv.getY(i):a.z,twist?2:canvas?1:0)
        colors.push(c.r*l,c.g*l*.91,c.b*l*.78)
        points.push((x+a.x)*.3048,a.z*.3048,(a.y-wall)*.3048)
      }
      // Swapping the up and forward axes reverses winding.
      const f=g.index.array
      for(let i=0;i<f.length;i+=3)indices.push(base+f[i],base+f[i+2],base+f[i+1])
    }
    const box=(m,u,y,z,w,d,h)=>add(new T.BoxGeometry(w,d,h,4,1,1).translate(u,y,z),m)
    const line=(m,path,r,segments=16,sides=7)=>add(new T.TubeGeometry(new T.CatmullRomCurve3(path.map(p=>v(...p))),segments,r,sides),m)
    const hoop=(m,u,y,z,r,w,side=false)=>add(new T.TorusGeometry(r,w,6,28).rotateX(Math.PI/2).rotateZ(side?Math.PI/2:0).translate(u,y,z),m)
    function peg(u,z){
      box(iron,u,.398,z,.179,.106,.365)
      line(iron,[[u,.436,z],[u,.765,z],[u,.918,z+.05],[u,.935,z+.216]],.049)
      add(new T.SphereGeometry(.068,10,6).translate(u,.935,z+.216),brass)
    }
    function hank(u,z,w,h,c){
      inventory.push('Coiled line')
      peg(u,z)
      for(let k=0;k<5;k++){
        const f=k*.048,path=[]
        for(let j=0;j<=26;j++){
          const t=tau*j/26
          path.push([u+(w-f)*Math.sin(t)*(1-.18*Math.cos(t)), .675+.034*k+.025*Math.sin(t*2+k),z-h+.21+(h-f)*Math.cos(t)])
        }
        line(c,path,.042,58,7)
      }
      for(let i=0;i<4;i++)hoop(rope,u,.735,z+.007+i*.063,.143,.029,true)
      line(c,[[u-w+.135,.788,z-h+.1],[u-w+.09,.84,z-h-.3],[u-w+.227,.86,z-h-.643],[u-.123,.843,z-2*h+.05]],.034)
    }
    function canvas(u,z,w,r,m){
      inventory.push('Canvas roll with lashings')
      add(new T.CylinderGeometry(r,r,w,32,9).rotateZ(Math.PI/2).translate(u,.815,z),m)
      for(const s of [-1,1]){
        for(const k of [-1,0,1])hoop(rope,u+s*w*.33+k*.048,.815,z,r+.007,.024,true)
        for(const k of [.23,.47,.71,.95])hoop(0x8b765a,u+s*w*.5,.815,z,r*k,.008,true)
        line(rope,[[u+s*w*.33,.815+r,z],[u+s*w*.33+.043,.892+r,z-.067],[u+s*w*.33-.036,.917+r,z-.18]],.019,7)
      }
    }
    function block(u,z){
      inventory.push('Wooden pulley block')
      peg(u,z)
      hoop(iron,u,.694,z-.102,.156,.042)
      add(new T.SphereGeometry(.261,19,13).scale(1,.73,1.665).translate(u,.694,z-.642),teak)
      line(iron,[[u,.699,z-.216],[u-.265,.699,z-.612],[u,.699,z-1.1],[u+.265,.699,z-.612],[u,.699,z-.216]],.038,36)
      add(new T.CylinderGeometry(.086,.086,.449,16).translate(u,.694,z-.642),brass)
      line(iron,[[u,.699,z-1.1],[u,.699,z-1.235],[u+.125,.699,z-1.429],[u-.125,.699,z-1.529],[u-.198,.699,z-1.314]],.042)
    }
    box(teak,0,.351,5.303,3.97,.123,.41)
    if(room===4){
      hank(-1.056,5.29,.57,.928,0xb08653)
      block(.067,5.29)
      hank(1.126,5.29,.533,.872,0x745038)
    }else{
      box(teak,-.776,.776,3.495,2.21,.979,.123)
      for(const u of [-1.59,.03]) line(iron,[[u,.327,3.122],[u,.96,3.418],[u,1.192,3.43]],.044)
      canvas(-.776,3.905,2.044,.342,0xdacbb1)
      canvas(-.776,4.6,1.884,.331,0x918571)
      hank(1.071,5.29,.595,.956,0xad8452)
    }
    box(teak,0,.794,5.796,3.99,.997,.109)
    for(const u of [-1.779,1.779])box(iron,u,1.208,5.931,.097,.113,.317)
    canvas(0,6.232,3.553,.371,room===4?0xe9d9bd:0xc3af8a)
    const geo=new T.BufferGeometry()
    geo.setAttribute('position',new T.Float32BufferAttribute(points,3))
    geo.setAttribute('color',new T.Float32BufferAttribute(colors,3))
    geo.setIndex(indices)
    geo.setAttribute('thread',new T.Float32BufferAttribute(thread,3))
    const mat=new T.MeshBasicMaterial({vertexColors:true})
    mat.onBeforeCompile=s=>{
      s.vertexShader='attribute vec3 thread; varying vec3 vThread;\n'+s.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n vThread=thread;')
      s.fragmentShader='varying vec3 vThread;\n'+s.fragmentShader.replace('#include <color_fragment>',`#include <color_fragment>
        vec2 p=vThread.xy;
        float phase=6.283185*(p.x*71.+p.y*3.);
        float weave=sin(p.x*337.)*sin(p.y*355.);
        float grain=sin(57.*p.y+sin(p.x*3.)+.51*sin(109.*p.y));
        float twist=.17*cos(phase)-.12*cos(phase*2.);
        float detail=vThread.z>1.5?twist*(1.-smoothstep(.9,3.,fwidth(phase))):vThread.z>.5?.09*weave:.085*grain;
        diffuseColor.rgb*=1.+detail;
      `)
    }
    const mesh=new T.Mesh(geo,mat)
    mesh.name='Deck gear'
    mesh.userData.inventory=inventory
    group.add(mesh)
  }
}
