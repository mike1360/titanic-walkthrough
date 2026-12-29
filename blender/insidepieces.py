"""The same question as insideout.py for every repeated piece (furniture, fittings): seen from around it, which faces turn their back?
blender -b --factory-startup -P insidepieces.py -- [room ...] : each kind of piece once, from the first room that has it. Prints the pieces where more than 1 look in 60 meets a back first."""
import sys,json,struct,os,math,glob,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
os.chdir(os.path.dirname(os.path.abspath(__file__))); PUB='../web_next/public'; T={5126:'<f4',5123:'<u2',5125:'<u4'}; N={'SCALAR':1,'VEC3':3}
CLEAR=('glass','pane','obs','frost','lampglow','glow','water','lace','net','curt','mesh','muslin'); A=sys.argv[sys.argv.index('--')+1:]; rooms=A or sorted(f.split('/')[-2] for f in glob.glob(PUB+'/*/room.json')); seen={}; out=[]
for room in rooms:
    f=f"raw/{'boatdeck2' if room=='boatdeck' else room}/room_p.glb"
    if not os.path.exists(f): continue
    J=json.load(open(f"{PUB}/{room}/room.json")); b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; G=json.loads(b[20:20+n]); B=b[28+n:]; LEAF={q['s'] for q in (J.get('swing') or [])+(J.get('standins') or [])}
    def acc(i):
        a=G['accessors'][i]; v=G['bufferViews'][a['bufferView']]; c=N[a['type']]; t=np.dtype(T[a['componentType']]); o=v.get('byteOffset',0)+a.get('byteOffset',0); s=v.get('byteStride') or c*t.itemsize
        return np.lib.stride_tricks.as_strided(np.frombuffer(B,'u1',s*(a['count']-1)+c*t.itemsize,o),(a['count'],c*t.itemsize),(s,1)).copy().view(t).reshape(-1,c)
    P={}
    for q in G['nodes']:
        nm=q['name']
        if 'mesh' not in q or not nm.startswith('I_') or '~' in nm: continue
        k=nm[2:].split('__')[0]
        if k in seen or k in LEAF or k.startswith('door') or k not in J['inst']: continue
        s=np.array(q.get('scale',[1,1,1])); t=np.array(q.get('translation',[0,0,0]))
        for p in G['meshes'][q['mesh']]['primitives']:
            X=(acc(p['attributes']['POSITION'])*s+t)/.3048; X=np.c_[X[:,0],-X[:,2],X[:,1]]; m=G['materials'][p['material']]['name'].split('.')[0]; m=m[2:] if m[:2] in('m_','t_') else m; P.setdefault(k,[]).append((m,X[acc(p['indices']).ravel().reshape(-1,3)]))
    for k,L in P.items():
        seen[k]=room; V=np.vstack([x for _,x in L]); M=np.concatenate([np.full(len(x),i) for i,(_,x) in enumerate(L)]); c=np.cross(V[:,1]-V[:,0],V[:,2]-V[:,0]); ar=np.linalg.norm(c,axis=1); g=ar>1e-8; V,M,c=V[g],M[g],c[g]/ar[g][:,None]
        if len(V)<2: continue
        bt=BVHTree.FromPolygons([Vector(p) for p in V.reshape(-1,3)],[(3*i,3*i+1,3*i+2) for i in range(len(V))]); two=[bool(J['mats'].get(m,{}).get('two')) or bool(J['mats'].get(m,{}).get('alpha')) or any(w in m for w in CLEAR) for m,_ in L]; lo,hi=V.reshape(-1,3).min(0),V.reshape(-1,3).max(0); mid=(lo+hi)/2; R=max(np.linalg.norm(hi-lo)/2,.3); wall=lo[1]>-.25; H={}; tot=0
        for a in np.arange(24)*2*math.pi/24:
            for e in(-.25,.15,.55):
                d=np.array([math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e)])
                if wall and d[1]<.12: continue
                o=mid+d*(R+3.); u=np.cross(d,[0,0,1.]); u/=np.linalg.norm(u); w=np.cross(u,d)
                for i in np.linspace(-.92,.92,15):
                    for j in np.linspace(-.92,.92,15):
                        q=mid+u*i*R+w*j*R; r=Vector(q-o).normalized(); h,_,f_,_=bt.ray_cast(Vector(o),r,99.)
                        if h is None: continue
                        tot+=1
                        if (c[f_]@np.array(r))>.05 and not two[M[f_]]: z=H.setdefault(L[M[f_]][0],[0,h]); z[0]+=1
        bad=sum(z[0] for z in H.values())
        if tot and bad/tot>1/60: out.append((bad/tot,k,room,tot,{m:(z[0],[round(v,2) for v in z[1]]) for m,z in sorted(H.items(),key=lambda t:-t[1][0])[:3]}))
out.sort(key=lambda t:-t[0]); print(len(seen),'kinds of pieces seen,',len(out),'with backs'); [print(f'{r*100:5.1f}%  {k:18s} {room:11s} {t:6d} {h}') for r,k,room,t,h in out]
