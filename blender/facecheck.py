"""facecheck.py [module]: draws every shared piece once and says how much of what a visitor sees of it would be missing on the page (faces turned away), before and after orient_piece. Run: ./blend.sh -b --factory-startup -P facecheck.py -- [old]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(sys.path[0])
OLD='old' in sys.argv; sys.argv=['x','--','view','.1']
from furn import *
import kit,furnlib,time,io,contextlib
from mathutils import Vector
T=time.time(); names=[n for n in LIB]; [put(n,0,0,8.3 if LIB[n]['h']<=0 or LIB[n].get('ceiling') else 4.6 if n.startswith('curt_port') else 3. if n.startswith('curt_win') else 5.4 if n[:3] in('bl_','wl_') else 0.) for n in names]
def share(g):
    bt,own=kit._bvh(grp=g); L=[(k,i) for k,a in ACC.items() if k[0]==g for i in range(len(a['f']))]; VV={k:np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g}; P=np.concatenate(list(VV.values())); lo,hi=P.min(0),P.max(0); A=kit.looks(g,lo,hi)[0]; f=b=0
    for e in A[::2]:
        e=Vector(e)
        for t in range(90):
            p=Vector([random.uniform(lo[i],hi[i]) for i in range(3)]); d=(p-e).normalized(); h=bt.ray_cast(e,d)
            if h[0] is None: continue
            k,i=L[h[2]]
            if M[k[1]].get('two') or own[h[2]] in kit.TWIN: continue
            if h[1].dot(d)<0: f+=1
            else: b+=1
    return b/max(1,f+b),f+b
def oldway(g):
    P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; h=(hi-lo)/2+.25; kit._orient([tuple(c+h*np.array(d)) for d in[(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,-.3,.3,1) if abs(x)+abs(y)+(abs(z)==1)]],900,g)
WHO=os.environ.get('WHO','').split(',')
def tell(g):
    bt,own=kit._bvh(grp=g); L=[(k,i) for k,a in ACC.items() if k[0]==g for i in range(len(a['f']))]; P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g]); lo,hi=P.min(0),P.max(0); A=kit.looks(g,lo,hi)[0]; seen={}
    for e in A:
        e=Vector(e)
        for t in range(160):
            p=Vector([random.uniform(lo[i],hi[i]) for i in range(3)]); d=(p-e).normalized(); h=bt.ray_cast(e,d)
            if h[0] is None or h[1].dot(d)<0 or own[h[2]] in kit.TWIN: continue
            q=seen.setdefault(own[h[2]],[0,L[h[2]][0][1],own[h[2]] in kit.KEEP,tuple(round(v,2) for v in h[1]),tuple(round(v,2) for v in h[0]),tuple(round(v,1) for v in e)]); q[0]+=1
    print('HOLES',g,[round(float(v),2) for v in (*lo,*hi)]); [print('HOLES   ',*q) for q in sorted(seen.values(),key=lambda q:-q[0])[:5]]
bad=[]; G=sorted({k[0] for k in ACC if k[0].startswith('i_')}); n0=sum(len(a['f']) for k,a in ACC.items() if k[0].startswith('i_')); two=0
for g in G:
    s=io.StringIO()
    with contextlib.redirect_stdout(s): (oldway if OLD else kit.orient_piece)(g)
    q,n=share(g); two+=int(s.getvalue().split()[-1]) if not OLD else 0
    if g[2:] in WHO: tell(g)
    if q>.015: bad.append((round(100*q,1),g[2:],n))
bad.sort(reverse=True); print('FACES','old' if OLD else 'new',len(G),'shapes;',len(bad),'show holes;',n0,'faces,',two,'added',round(time.time()-T),'s'); print('HOLES',' '.join(f'{g}:{q}' for q,g,n in bad[:90]))
