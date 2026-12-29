"""Finds faces that turn their back to a visitor (the page draws only front faces, so one looks straight through them).
blender -b --factory-startup -P insideout.py -- <room> ... : stands at 260 places on the floors of each room, looks 1400 ways from each, and lists what was met from behind first: material, place, how often, from where."""
import sys,json,struct,os,math,time,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__))); PUB=os.environ.get('PUBDIR','../web_next/public'); T={5126:'<f4',5123:'<u2',5125:'<u4'}; N={'SCALAR':1,'VEC3':3}
CLEAR=('glass','pane','obs','frost','lampglow','glow','water','sea','sky','lace','net')
def load(room):
    J=json.load(open(f"{PUB}/{room}/room.json")); f=f"raw/{'boatdeck2' if room=='boatdeck' else room}/room_p.glb"; b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; G=json.loads(b[20:20+n]); B=b[28+n:]
    def acc(i):
        a=G['accessors'][i]; v=G['bufferViews'][a['bufferView']]; c=N[a['type']]; t=np.dtype(T[a['componentType']]); o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride') or c*t.itemsize
        return np.lib.stride_tricks.as_strided(np.frombuffer(B,'u1',s*(a['count']-1)+c*t.itemsize,o),(a['count'],c*t.itemsize),(s,1)).copy().view(t).reshape(-1,c)
    V=[];M=[]; names=[]; LEAF={q['s'] for q in (J.get('swing') or [])+(J.get('standins') or [])}
    for q in G['nodes']:
        nm=q['name']
        if 'mesh' not in q or nm.startswith('SOLID') or '~' in nm: continue
        s=np.array(q.get('scale',[1,1,1])); t=np.array(q.get('translation',[0,0,0])); at=[None]
        if nm.startswith('I_'):
            if nm[2:].split('__')[0] in LEAF or nm[2:].startswith('door'): continue   # the page gives every door its second side
            at=J['inst'].get(nm[2:].split('__')[0]) or []
            if len(at)>400: continue
        for p in G['meshes'][q['mesh']]['primitives']:
            P=(acc(p['attributes']['POSITION'])*s+t)/.3048; P=np.c_[P[:,0],-P[:,2],P[:,1]]; I=acc(p['indices']).ravel().reshape(-1,3); m=G['materials'][p['material']]['name'].split('.')[0]; m=m[2:] if m[:2] in('m_','t_') else m
            for a in at:
                X=P
                if a is not None: c,s_=math.cos(math.radians(a[3])),math.sin(math.radians(a[3])); X=np.c_[P[:,0]*c-P[:,1]*s_+a[0],P[:,0]*s_+P[:,1]*c+a[1],P[:,2]+a[2]]
                V.append(X[I]); names.append((nm if a is not None else 'wall work',m)); M.append(np.full(len(I),len(names)-1))
    return J,np.vstack(V),np.concatenate(M),names
def work(room,places=260,looks=1400):
    t0=time.time(); J,V,M,names=load(room); k=np.linalg.norm(np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]),axis=1)>1e-7; V=V[k]; M=M[k]; n=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]); ar=np.linalg.norm(n,axis=1); n/=ar[:,None]
    bt=BVHTree.FromPolygons([Vector(p) for p in V.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(V))]); two=np.array([bool(J['mats'].get(m,{}).get('two')) for _,m in names]); clear=np.array([any(c in m for c in CLEAR) or bool(J['mats'].get(m,{}).get('alpha')) for _,m in names]); wall=np.array([a=='wall work' for a,_ in names])
    rng=np.random.default_rng(3); up=np.where((n[:,2]>.9)&wall[M])[0]; pr=ar[up]/ar[up].sum(); P=[]; tries=0
    while len(P)<places and tries<places*30:
        tries+=1; i=rng.choice(up,p=pr); a,b=rng.random(2); a,b=(1-a,1-b) if a+b>1 else (a,b); q=V[i,0]+a*(V[i,1]-V[i,0])+b*(V[i,2]-V[i,0]); 
        if bt.ray_cast(Vector(q+[0,0,.05]),Vector((0,0,1)),5.8)[0] is None: P.append(q+[0,0,5.3])
    H={}; g=(1+5**.5)/2; i=np.arange(looks)+.5; z=1-2*i/looks; r=np.sqrt(1-z*z); D=np.c_[r*np.cos(2*np.pi*i/g),r*np.sin(2*np.pi*i/g),z]; tot=0
    out_=0
    for p in P:
        mine={}; seen=0
        for d in D:
            o=Vector(p); d=Vector(d)
            for _ in range(4):
                h,nn,f,dist=bt.ray_cast(o,d,90.)
                if h is None: break
                m=M[f]
                if clear[m]: o=h+d*.004; continue
                seen+=1
                if (n[f]@np.array(d))>.02 and not two[m] and dist>.35: key=(*names[m],*(np.array(h)//3).astype(int)); e=mine.setdefault(key,[0,h,p]); e[0]+=1
                break
        if sum(e[0] for e in mine.values())>.09*max(seen,1): out_+=1; continue   # a place behind the walls or inside a cupboard: nobody stands there
        tot+=seen
        for key,e in mine.items():
            q=H.setdefault(key,[0,e[1],e[2]]); q[0]+=e[0]
    L=sorted(H.items(),key=lambda t:-t[1][0]); print(f"\n== {room}: {len(P)-out_} places, {tot} looks, from behind {sum(v[0] for v in H.values())}, {time.time()-t0:.0f} s"); [print(f"  {v[0]:4d}  {k[1]:12s} {k[0][:26]:26s} at {v[1][0]:.1f},{v[1][1]:.1f},{v[1][2]:.1f}  from {v[2][0]:.1f},{v[2][1]:.1f},{v[2][2]:.1f}") for k,v in L[:int(os.environ.get('TOP','14'))] if v[0]>2]
for a in sys.argv[sys.argv.index('--')+1:]: work(a)
