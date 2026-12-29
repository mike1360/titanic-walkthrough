"""backs.py <room or section> ...: a repeated piece is lit once, where its first copy stands; a side that touches a wall or a neighbour there comes out black for every copy.
Here each dark corner is asked how open it is when the piece stands alone, and gets that share of the light which the lit corners of the same piece have for their own openness. Changes raw/<id>/room.glb in place (room_raw.glb keeps the first state).
Run: ./blend.sh -b --factory-startup -P backs.py -- deckA1 deckA2"""
import sys,os,json,math,time,shutil,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.kdtree import KDTree
os.chdir(os.path.dirname(os.path.abspath(__file__))); rng=np.random.default_rng(5)
n=40; g=(1+5**.5)/2; u=(np.arange(n)+.5)/n; r=np.sqrt(u); t=2*np.pi*np.arange(n)/g; HEMI=np.c_[r*np.cos(t),r*np.sin(t),np.sqrt(1-u)]   # cosine weighted
def opened(bt,p,N,far=3.5):
    a=np.array([1.,0,0]) if abs(N[0])<.8 else np.array([0,1.,0]); x=np.cross(N,a); x/=np.linalg.norm(x); y=np.cross(N,x); D=HEMI@np.array([x,y,N]); o=Vector(p+N*.02); k=0
    for d in D: k+=bt.ray_cast(o,Vector(d),far)[0] is None
    return k/len(D)
NE=[0]
def eyes(bt,V,R,step=2.6,h=5.35):
    """places where a visitor's eyes can be: over every floor with head room and a little space around"""
    lo,hi=V.min(0),V.max(0); out=[]; D=[Vector((math.cos(a),0,math.sin(a))) for a in np.arange(8)*math.pi/4]
    for x in np.arange(lo[0]+.9,hi[0],step):
        for z in np.arange(lo[2]+.9,hi[2],step):
            y=hi[1]+1.; k=0
            while k<14:
                k+=1; f=bt.ray_cast(Vector((x,y,z)),Vector((0,-1,0)),y-lo[1]+1)
                if f[0] is None: break
                fy=f[0].y
                if y-fy>5.9 and f[1].y>.5:
                    e=Vector((x,fy+h,z))
                    if all(bt.ray_cast(e,d,.9)[0] is None for d in D) and bt.ray_cast(e,Vector((0,1,0)),40)[0] is not None: out.append(tuple(e))
                y=fy-.02
    E=np.array(out).reshape(-1,3)
    if not len(E): return E
    if os.path.exists(R+'plan.json'):   # a stretch of deck: inside one of its rooms
        x,y=E[:,0],-E[:,2]; ok=np.zeros(len(E),bool)
        for r in json.load(open(R+'plan.json'))['rooms']:
            p=np.array(r['p'],'f8').reshape(-1,2); q=np.roll(p,-1,0); c=np.zeros(len(E),bool)
            for (ax,ay),(bx,by) in zip(p,q):
                if ay!=by: c^=((ay>y)!=(by>y))&(x<(bx-ax)*(y-ay)/(by-ay)+ax)
            ok|=c
        return E[ok]
    # a great room: on foot from the places where its reflections were taken, so the deck outside the windows does not count
    t=KDTree(len(E)); [t.insert(Vector(e),i) for i,e in enumerate(E)]; t.balance(); go=[]; ok=np.zeros(len(E),bool)
    for a in json.load(open(R+'room.json')).get('probes',[]):
        for _,i,d in t.find_n(Vector((a[0],a[2],-a[1])),3):
            if d<6 and not ok[i]: ok[i]=True; go.append(i)
    if not go: return E
    free=lambda a,b: bt.ray_cast(a,(b-a).normalized(),(b-a).length)[0] is None
    while go:
        i=go.pop(); a=Vector(E[i])
        for _,j,d in t.find_range(a,4.4):
            if ok[j]: continue
            b=Vector(E[j])
            if any(free(a-Vector((0,k,0)),b-Vector((0,k,0))) for k in(3.7,2.6)) and free(a,b): ok[j]=True; go.append(j)
    return E[ok]
def covered(G,acc,R,near=.16,over=1.45):
    """fixed trim lit at its corners: a corner that no visitor can see (just behind another board, inside a window case in full daylight, in a lamp fitting) would draw a bright streak along its piece.
    It takes the light of the open corners it is joined to. Dark hidden corners are left to trims.py."""
    A,V,F,o=[],[],[],0
    for nd in G['nodes']:
        if 'mesh' not in nd or nd.get('name','').startswith('I_') or nd.get('name')=='SOLID': continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']
            if 'indices' not in q: continue
            nm=G['materials'][q['material']]['name']; I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().astype('i8').reshape(-1,3); P=acc(a['POSITION'],'<f4',3).astype('f8')+np.array(nd.get('translation',(0,0,0)))
            V.append(P); F.append(I+o); o+=len(P)
            if nm.startswith('t_') and 'COLOR_0' in a and G['accessors'][a['COLOR_0']]['componentType']==5123: A.append((o-len(P),P,acc(a['NORMAL'],'<f4',3).astype('f8'),acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]),I))
    if not A: return 0,0
    VV=np.concatenate(V); bt=BVHTree.FromPolygons(VV.tolist(),np.concatenate(F).tolist(),all_triangles=True); done=0; tot=0; EY=eyes(bt,VV,R); NE[0]=len(EY)
    kd=KDTree(max(len(EY),1)); [kd.insert(Vector(e),i) for i,e in enumerate(EY)]; kd.balance()
    def seen_(p,n):   # can a visitor standing anywhere in the room see this corner?
        o=Vector(p+n*.012)
        for co,_,d in kd.find_n(Vector(p),48):
            v=co-o; d=v.length
            if d>45: break
            if v.dot(Vector(n))<=.02*d: continue
            h=bt.ray_cast(o,v/d,d-.05)
            if h[0] is None: return True
        return False
    for _,P,N,C,I in A:
        K=(C[:,:3].astype('f8')/65535)**2; Q=K.copy(); L=Q.mean(1); tot+=len(L); E=np.concatenate([I[:,[0,1]],I[:,[1,2]],I[:,[2,0]]]); E=np.concatenate([E,E[:,::-1]]); seen={}; key=np.round(np.c_[P*400,N*6]).astype('i8'); _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel()
        for r_ in range(10):   # the light of what can be seen spreads into what cannot, one step a round
            e=E[(L[E[:,0]]>.012)&(L[E[:,0]]>over*L[E[:,1]])]   # a corner much brighter than one it is joined to
            if not len(e): break
            ask=np.unique(e[:,0]); cov=np.zeros(len(L),bool)
            for i in ask:
                k=inv[i]
                if k not in seen: seen[k]=bt.ray_cast(Vector(P[i]+N[i]*.004),Vector(N[i]),near)[0] is not None or (len(EY)>0 and not seen_(P[i],N[i]))
                cov[i]=seen[k]
            e=e[cov[e[:,0]]]
            if not len(e): break
            s_=np.zeros((len(L),3)); c_=np.zeros(len(L)); np.add.at(s_,e[:,0],Q[e[:,1]]); np.add.at(c_,e[:,0],1); j=np.flatnonzero(c_>0); Q[j]=s_[j]/c_[j][:,None]; L=Q.mean(1)
        done+=int((np.abs(Q-K).max(1)>1e-6).sum())
        ch=np.abs(Q-K).max(1)>1e-6; C[ch,:3]=np.clip(np.sqrt(Q[ch])*65535,0,65535).astype('u2')
    return done,tot
def work(id):
    T0=time.time(); R=f'raw/{id}/'; src=R+'room.glb'
    if not os.path.exists(R+'room_raw.glb') or os.path.getmtime(R+'room_raw.glb')<os.path.getmtime(src)-1: shutil.copy2(src,R+'room_raw.glb')
    many={k for k,v in json.load(open(R+'room.json')).get('inst',{}).items() if len(v)>1}   # a piece that stands in one place only has the right light already
    b=bytearray(open(R+'room_raw.glb','rb').read()); m=int.from_bytes(b[12:16],'little'); G=json.loads(bytes(b[20:20+m])); base=28+m; S={}
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for nd in G['nodes']:
        if 'mesh' not in nd or not nd['name'].startswith('I_'): continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']; I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().astype('i8').reshape(-1,3) if 'indices' in q else None
            if I is None: continue
            C=acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]) if 'COLOR_0' in a and G['accessors'][a['COLOR_0']]['componentType']==5123 and G['materials'][q['material']]['name'].startswith('t_') else None
            S.setdefault(nd['name'].split('__')[0],[]).append((acc(a['POSITION'],'<f4',3).astype('f8'),acc(a['NORMAL'],'<f4',3).astype('f8'),C,I))
    hit=0; tot=0
    for g_,L in S.items():
        if g_[2:].rstrip('~') not in many: continue
        P=np.concatenate([x[0] for x in L]); o=np.cumsum([0]+[len(x[0]) for x in L]); I=np.concatenate([x[3]+o[i] for i,x in enumerate(L)])
        lit=[i for i,x in enumerate(L) if x[2] is not None]
        if not lit: continue
        N=np.concatenate([x[1] for x in L]); K=np.concatenate([(x[2][:,:3].astype('f8')/65535)**2 if x[2] is not None else np.full((len(x[0]),3),np.nan) for x in L]); l=K.mean(1); ok=np.isfinite(l); tot+=int(ok.sum())
        pos=l[ok&(l>0)]
        if len(pos)<12: continue
        md=np.median(pos); good=np.flatnonzero(ok&(l>=.30*md))
        if len(good)<8: continue
        bt=BVHTree.FromPolygons(P.tolist(),I.tolist(),all_triangles=True); cls=lambda N: np.where(N[:,1]>.5,2,np.where(N[:,1]<-.5,0,1))
        s=rng.choice(good,min(260,len(good)),replace=False); os_=np.array([opened(bt,P[i],N[i]) for i in s]); cs=cls(N[s]); y=os_>.25
        if y.sum()<6: continue
        allr=float(np.median(l[s][y]/os_[y])); rat={c:(float(np.median(l[s][y&(cs==c)]/os_[y&(cs==c)])) if (y&(cs==c)).sum()>=6 else allr*{0:.35,1:.9,2:1.2}[c]) for c in(0,1,2)}; tint=np.median(K[s][y]/l[s][y][:,None],0); dark=np.flatnonzero(ok&(l<.62*max(rat.values())))   # the others can gain nothing
        if not len(dark): continue
        key=np.round(np.c_[P[dark]*200,N[dark]*8]).astype('i8'); _,first,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); od=np.array([opened(bt,P[dark[i]],N[dark[i]]) for i in first])[inv]   # corners that lie together are asked once
        want=np.array([rat[c] for c in cls(N[dark])])*od*.62; up=(od>.12)&(l[dark]<want); d=dark[up]; new=want[up][:,None]*tint; hit+=len(d)
        for i in lit:
            q=(d>=o[i])&(d<o[i+1])
            if q.any(): L[i][2][d[q]-o[i],:3]=np.clip(np.sqrt(new[q])*65535,0,65535).astype('u2')
    leak,nf=covered(G,acc,R)
    open(R+'room.glb.new','wb').write(b); shutil.copystat(R+'room_raw.glb',R+'room.glb.new'); os.replace(R+'room.glb.new',src); print('BACKS',id,'eyes',NE[0],hit,'of',tot,'corners; behind trim',leak,'of',nf,round(time.time()-T0,1),'s',flush=True)
for a in sys.argv[sys.argv.index('--')+1:]: work(a)
