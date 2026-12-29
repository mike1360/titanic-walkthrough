"""Can a visitor walk through every doorway, furniture counted? Reads the finished sections (plans/build/deck*.json).
$PY doorcheck.py [section ...]    lists each door where a body .74 ft to each side does not get from one room into the other, and what stands there"""
import json,glob,sys,math,os,re
import numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
from deckrooms import SZ
Z=12; R_=.74
BO=os.environ.get('PLANS_OUT') or H+'/plans/build'
SOLID={}   # machinery that is given as a list of solid blocks: what lies between them can be walked through
for f_ in glob.glob(H+'/furn_*.py'):
    for m_ in re.finditer(r"@piece\('(\w+)',[\d.]+,[\d.]+,[\d.]+,(\(\)|\[.*?\])(?=,)",open(f_).read()):
        try: SOLID[m_[1]]=[q for q in eval(m_[2],{'__builtins__':{}}) if q[4]<5.5 and q[5]>=1.1]
        except Exception: pass
def foot(p):
    w,d=SZ[p[0]][:2]; a=math.radians(p[4]); return [(p[1]+x*math.cos(a)-y*math.sin(a),p[2]+x*math.sin(a)+y*math.cos(a)) for x,y in((-w/2,0),(w/2,0),(w/2,d),(-w/2,d))]
def check(f):
    J=json.load(open(f)); X=[p[0] for r in J['rooms'] for p in r['p']]; Y=[p[1] for r in J['rooms'] for p in r['p']]; x0,y0=min(X)-2,min(Y)-2; T=lambda P:np.array([(round((y-y0)*Z*8),round((x-x0)*Z*8)) for x,y in P],np.int32); S=(int((max(X)-x0+2)*Z),int((max(Y)-y0+2)*Z))
    fr=np.zeros(S,'u1'); own=np.full(S,-1,np.int32)
    for i,r in enumerate(J['rooms']):
        m=np.zeros(S,'u1'); cv2.fillPoly(m,[T(r['p'])]+[T(h) for h in r['holes']],1,cv2.LINE_8,3); fr|=m; own[m>0]=i
    for q in J['doors']:
        (ax,ay),(bx,by)=q['pa'],q['pb']; t=q['t']; w=q['w']/2; n=(-t[1],t[0]); s=.06; dx,dy=bx-ax,by-ay; l=math.hypot(dx,dy) or 1; ex,ey=(dx/l*s,dy/l*s) if l>.01 else (n[0]*.1,n[1]*.1)
        cv2.fillPoly(fr,[T([(ax-t[0]*w-ex,ay-t[1]*w-ey),(ax+t[0]*w-ex,ay+t[1]*w-ey),(bx+t[0]*w+ex,by+t[1]*w+ey),(bx-t[0]*w+ex,by-t[1]*w+ey)])],1,cv2.LINE_8,3)
    k=int(round(R_*Z)); K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*k+1,2*k+1)); er=lambda m:cv2.erode(np.pad(m,k+1),K)[k+1:-k-1,k+1:-k-1]
    bare=er(fr); full=fr.copy(); F=[]
    for i,r in enumerate(J['rooms']):
        for p in r['put']:
            w,d,h=SZ[p[0]][:3]
            if d<=.55 or h<1.1 or p[3]>5.5: continue
            if max(w,d)>9 and p[0] in SOLID:
                a=math.radians(p[4]); m_=-1 if p[5] else 1; QS=[[(p[1]+m_*x*math.cos(a)-y*math.sin(a),p[2]+m_*x*math.sin(a)+y*math.cos(a)) for x,y in((b[0],b[2]),(b[1],b[2]),(b[1],b[3]),(b[0],b[3]))] for b in SOLID[p[0]]]
            else: QS=[foot(p)]
            for q in QS: F.append((i,p,q)); m=np.zeros(S,'u1'); cv2.fillPoly(m,[T(q)],1,cv2.LINE_8,3); full[(m>0)&((own==i)|(own<0))]=0   # a piece fills its own room, not the one behind the wall
    full=er(full); cb=cv2.connectedComponents(bare,connectivity=4)[1]; cf=cv2.connectedComponents(full,connectivity=4)[1]; out=[]
    for q in J['doors']:
        if q['a']<0 or q['b']<0: continue
        def ids(c):   # parts of the walkable floor that lie in the doorway itself
            (ax,ay),(bx,by)=q['pa'],q['pb']; g=set()
            for v in np.linspace(0,1,7):
                for u in np.linspace(-1,1,13): x,y=ax+(bx-ax)*v+q['t'][0]*u*q['w']/2,ay+(by-ay)*v+q['t'][1]*u*q['w']/2; g.add(int(c[int((x-x0)*Z),int((y-y0)*Z)]))
            return g-{0}
        def got(c,G,i): return max([int(((c==g)&(own==i)).sum()) for g in G] or [0])/Z/Z
        gb,gf=ids(cb),ids(cf); A=[(got(cb,gb,i),got(cf,gf,i),i) for i in(q['a'],q['b'])]
        small=[i for v,_,i in A if v<.6 and sum(z[0]*e[1]-e[0]*z[1] for z,e in zip(J['rooms'][i]['p'],J['rooms'][i]['p'][1:]+J['rooms'][i]['p'][:1]))/2<5 and not (bare&(own==i)).any()]
        if small: out.append(('CUPBOARD',q,A,[])); continue   # too shallow to step into
        if min(a[0] for a in A)<.6: out.append(('BARE',q,A,[])); continue   # too narrow even without furniture
        if any(a[1]<min(1.2,.45*a[0]) for a in A):
            c=((q['pa'][0]+q['pb'][0])/2,(q['pa'][1]+q['pb'][1])/2); near=sorted((round(max(0,-cv2.pointPolygonTest(np.array(k,np.float32),(float(c[0]),float(c[1])),True)),1),p[0]) for i,p,k in F if i in(q['a'],q['b'])); near=[n for n in near if n[0]<3.2][:4]
            if near: out.append(('FURN',q,A,near))   # with nothing near, the room itself is that small
    return J,out
if __name__=='__main__':
    L=sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob(BO+'/deck??.json')); n=dict(BARE=0,FURN=0,CUPBOARD=0)
    for s in L:
        J,o=check(f'{BO}/{s}.json'); print(s,'doors',len(J['doors']),'narrow',sum(q[0]=='BARE' for q in o),'blocked',sum(q[0]=='FURN' for q in o))
        for k,q,A,near in o: n[k]+=1; r=[J['rooms'][q[c]] for c in 'ab']; print('  ',k,(round(q['pa'][0],1),round(q['pa'][1],1)),'w',q['w'],'/'.join(f"{v['k']}{v['n'] and ' '+str(v['n'])}" for v in r),'floor',[(round(a[0],1),round(a[1],1)) for a in A],near)
    print('all',n)
