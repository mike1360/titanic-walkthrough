"""Traced plan + names -> rooms in ship feet with doors. rooms.py <deck> -> ../../blender/plans/<deck>.json
Every named space becomes a polygon with its walls drawn in to partition thickness. A door goes where the 1911 plate shows a swing; spaces with no swing drawn get one on to the nearest passage, marked guess."""
import json,sys,math,numpy as np,cv2
from feet import ft
d=sys.argv[1]; L=json.load(open(f'lab/{d}.json'))+json.load(open('lab/more.json')).get(d,[]); lab=np.load(f'{d}_lab.npy'); R=json.load(open(f'{d}_rooms.json')); f=ft(d); H,W=lab.shape; S=11.53
ED=json.load(open('edits.json')).get(d,{}) if __import__('os').path.exists('edits.json') else {}
PASS=('CORR','LOBBY','ENTR','ROAD','PASSAGE','FOYER','VESTIBULE','PROM','DECK','WELL','LANDING','WAY','RECEP','STAIR'); SOLIDK=('CASING','VOID','CASINGLINING','LIGHTAIR','VENT','TRUNK','DOME','LIFT','HATCH','UPTAKE')
ispass=lambda k:any(p in k for p in PASS) and 'CASING' not in k
own=np.full((H,W),-1,'i4'); E=[]; REG=np.full(len(R)+1,-1,'i4')   # which entry owns each traced region
named={int(lab[p[1],p[0]]) for l in L if 'pts' in l for p in l['pts']}; L2=[]
for l in L:   # a hand-drawn box round cabins that the walls have since separated: one entry for each
    if 'rect' in l and l['k'][:1] in 'FST' and l['k'][1:2].isdigit():
        x0,y0,x1,y1=l['rect']; q=[r for r in R if r['id'] not in named and r['a']>3000 and np.sum(lab[max(0,y0-8):y1+8,max(0,x0-8):x1+8]==r['id'])>.75*r['a']]
        if q:
            for r in q:
                m=np.pad((lab[r['box'][1]:r['box'][1]+r['box'][3],r['box'][0]:r['box'][0]+r['box'][2]]==r['id']).astype('u1'),1); t=cv2.distanceTransform(m,cv2.DIST_L2,3); b,a=np.unravel_index(t.argmax(),t.shape); named.add(r['id']); L2.append(dict(k=l['k'],n=l.get('n',''),pts=[[r['box'][0]+int(a)-1,r['box'][1]+int(b)-1]]))
            continue
    L2.append(l)
L=L2
for l in L:
    if 'rect' in l: E.append(dict(k=l['k'],n=l.get('n',''),ids=[],box=list(l['rect']),rect=True)); continue
    ids=sorted({int(lab[p[1],p[0]]) for p in l['pts']}-{-1})
    if not ids: print('lost',l['k'],l['pts'][:1]); continue
    bx=np.array([[R[i]['box'][0],R[i]['box'][1],R[i]['box'][0]+R[i]['box'][2],R[i]['box'][1]+R[i]['box'][3]] for i in ids]); E.append(dict(k=l['k'],n=l.get('n',''),ids=ids,box=[int(bx[:,0].min()),int(bx[:,1].min()),int(bx[:,2].max()),int(bx[:,3].max())],rect=False))
E.sort(key=lambda e:-(e['box'][2]-e['box'][0])*(e['box'][3]-e['box'][1])); E=[e for e in E if not e['rect']]+[e for e in E if e['rect']]
for i,e in enumerate(E):
    for j in e['ids']: REG[j]=i
pic=np.where(lab>=0,REG[lab],-1)
masks=[None]*len(E)
for i,e in enumerate(E):   # boxes drawn by hand round broken-up rooms: keep what no other room owns, out to the real walls
    if not e['rect']: continue
    x0,y0,x1,y1=e['box']; s=lab[y0:y1,x0:x1]; o=pic[y0:y1,x0:x1]; tot=s.size; big=[(np.sum(o==j),j) for j in np.unique(o) if j>=0]
    if 'LAV' in e['k']:
        bad=cv2.dilate(((o>=0)).astype('u1'),np.ones((9,9),'u1')); m=cv2.morphologyEx((1-bad).astype('u1'),cv2.MORPH_OPEN,np.ones((11,11),'u1')); nc,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=4); m=(lb==1+int(st[1:,4].argmax())).astype('u1') if nc>1 else np.ones(s.shape,'u1')
    elif big and max(big)[0]>.5*tot: m=np.ones(s.shape,'u1'); m[(o>=0)&(o!=max(big)[1])]=0
    else:
        free=((s>=0)&(o<0)).astype('u1'); p=20; q=np.pad(free,p); q=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((33,33),'u1')); m=q[p:-p,p:-p]; bad=cv2.dilate(((o>=0)).astype('u1'),np.ones((7,7),'u1')); m[bad>0]=0; m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((11,11),'u1'))
        nc,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=4)
        if nc>1: m=(lb==1+int(st[1:,4].argmax())).astype('u1')
        else: m=np.ones(s.shape,'u1')
    e['ids']=sorted({int(v) for v in np.unique(s[m>0]) if v>=0 and np.sum((s==v)&(m>0))>.4*R[int(v)]['a']}); masks[i]=m
for i,e in enumerate(E):
    x0,y0,x1,y1=e['box']; p=24; a,b,c,g=max(0,x0-p),max(0,y0-p),min(W,x1+p),min(H,y1+p); s=lab[b:g,a:c]; mine=pic[b:g,a:c]
    if e['rect']: m=np.zeros(s.shape,'u1'); m[y0-b:y1-b,x0-a:x1-a]=masks[i]; m=cv2.dilate(m,np.ones((5,5),'u1')); m&=((mine<0)|(m>0)).astype('u1')
    else:
        m=(mine==i).astype('u1'); K=21 if ispass(e['k']) else 35; q=cv2.morphologyEx(np.pad(m,40),cv2.MORPH_CLOSE,np.ones((K,K),'u1'))[40:-40,40:-40]; m=((m>0)|((q>0)&(mine<0)&((s<0)|(np.isin(s,[r['id'] for r in R if r['a']<2600]))))).astype('u1')   # lettering that touches a wall leaves a nick: fill it
        m=cv2.dilate(m,np.ones((7,7),'u1')); m&=((mine<0)|(mine==i)).astype('u1')
    own[b:g,a:c][(m>0)&((own[b:g,a:c]<0)|e['rect']|(mine==i))]=i
def tidy(P):
    """straighten nearly square walls and drop slivers"""
    P=[tuple(p) for p in P]
    for _ in range(4):
        n=len(P)
        if n<4: return P
        kind=[]
        for i in range(n):
            (x0,y0),(x1,y1)=P[i],P[(i+1)%n]; l=math.hypot(x1-x0,y1-y0); a=abs(math.degrees(math.atan2(y1-y0,x1-x0)))%180; a=min(a,180-a); t=5+22/max(l,1.); kind.append('H' if a<t else 'V' if a>90-t else 'O')
        # runs of the same kind become one wall
        Q=[]; st=next((i for i in range(n) if kind[i]!=kind[i-1] or kind[i]=='O'),0); order=[(st+j)%n for j in range(n)]; runs=[]
        for i in order:
            if runs and runs[-1][0]==kind[i]!='O': runs[-1][1].append(i)
            else: runs.append([kind[i],[i]])
        ln=[]
        for k,ii in runs:
            A,B=P[ii[0]],P[(ii[-1]+1)%n]
            if k=='H': w=[(math.hypot(P[(i+1)%n][0]-P[i][0],P[(i+1)%n][1]-P[i][1]),(P[i][1]+P[(i+1)%n][1])/2) for i in ii]; c=sum(a*b for a,b in w)/max(sum(a for a,b in w),1e-6); ln.append((k,(0,1,c),A,B))
            elif k=='V': w=[(math.hypot(P[(i+1)%n][0]-P[i][0],P[(i+1)%n][1]-P[i][1]),(P[i][0]+P[(i+1)%n][0])/2) for i in ii]; c=sum(a*b for a,b in w)/max(sum(a for a,b in w),1e-6); ln.append((k,(1,0,c),A,B))
            else: dx,dy=B[0]-A[0],B[1]-A[1]; l=math.hypot(dx,dy) or 1; ln.append((k,(dy/l,-dx/l,(dy*A[0]-dx*A[1])/l),A,B))
        for i in range(len(ln)):
            (_,(a,b,c),_,p),(_,(a2,b2,c2),q,_)=ln[i-1],ln[i]; D=a*b2-a2*b; v=((c*b2-c2*b)/D,(a*c2-a2*c)/D) if abs(D)>.12 else p
            if math.hypot(v[0]-p[0],v[1]-p[1])>2.2: v=p
            Q.append(v)
        # drop short jogs
        Z=[]; m=len(Q)
        for i in range(m):
            if math.hypot(Q[i][0]-Q[i-1][0],Q[i][1]-Q[i-1][1])<.28 and m-len([0])>4 and Z: Z[-1]=((Z[-1][0]+Q[i][0])/2,(Z[-1][1]+Q[i][1])/2); continue
            Z.append(Q[i])
        if len(Z)==len(P) and max(math.hypot(a[0]-b[0],a[1]-b[1]) for a,b in zip(Z,P))<.02: return Z
        P=Z
    return P
area=lambda P:sum(P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P)))/2
def clean(c,px=False):
    a=cv2.approxPolyDP(c,3.,True)[:,0,:]; P=tidy([f(float(x),float(y)) for x,y in a]); return P if area(P)>0 else P[::-1]
OPEN=lambda k:any(p in k for p in ('PROM','DECK','WELL')) and 'CORR' not in k
PRIV=lambda k:k[1:2].isdigit() or any(k.startswith(s) or s in k for s in ('BR','BATH','WC','WARD','LAV','LOCKER','LINEN','STEW','PANT','CUP'))
OUT=[]
for i,e in enumerate(E):
    x0,y0,x1,y1=e['box']; p=26; a,b,c,g=max(0,x0-p),max(0,y0-p),min(W,x1+p),min(H,y1+p); m=(own[b:g,a:c]==i).astype('u1'); m=np.pad(m,1); cn,hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    o=[q for q,h in zip(cn,hi[0]) if h[3]<0] if hi is not None else []
    if not o: e['dead']=1; OUT.append(None); continue
    q=max(o,key=cv2.contourArea); off=[a-1,b-1]; ho=[z for z,h in zip(cn,hi[0]) if h[3]>=0 and cv2.contourArea(z)>700]
    P=clean(q+off)
    if len(P)<3 or abs(area(P))<2: e['dead']=1; OUT.append(None); continue
    OUT.append(dict(id=i,k=e['k'],n=e['n'],p=P,holes=[clean(z+off)[::-1] for z in ho],a=abs(area(P)),doors=[],ticks=[t for j in e['ids'] for t in R[j]['ticks']] if not e['rect'] else [t for j in e['ids'] for t in R[j]['ticks'] if x0-6<t[0]<x1+6 and y0-6<t[1]<y1+6]))
def nb(x,y):
    u,v=f.inv(x,y); u,v=int(round(u)),int(round(v)); return int(own[v,u]) if 0<=u<W and 0<=v<H else -1
def walls(r):
    for P in [r['p']]+r['holes']:
        for i in range(len(P)): 
            A,B=P[i],P[(i+1)%len(P)]; l=math.hypot(B[0]-A[0],B[1]-A[1])
            if l>.3: yield A,B,l,((B[0]-A[0])/l,(B[1]-A[1])/l)
def across(r,A,u,s):   # what lies behind the wall at s feet along it; outward is right of travel for a counter-clockwise outline
    x,y=A[0]+u[0]*s,A[1]+u[1]*s
    for q in(.45,.75,1.05,1.4):
        j=nb(x+u[1]*q,y-u[0]*q)
        if j>=0 and j!=r['id']: return j,q
    return -1,0
def ok(a,b):
    A,B=a['k'],b['k']
    if any(A==s or B==s or s in A or s in B for s in SOLIDK) : return False
    if ispass(A) or ispass(B): return True
    big=('FIREMEN','TRIMMER','SEAM','GREAS','MESS','DORM','STOREK','STEAM','HOT','TEMP','COOL','SHAMP','OPEN','T-SPACE','GENERAL','SMOK','DINING','GALLEY','PANTRY','SCULL','STORE','COLD','BAKER','BUTCH','LINEN','WINE','BOILER','ENGINE','TURB','DYNAMO','BUNKER','HOLD','MAIL','POST','BAG')
    if any(s in A for s in big) and any(s in B for s in big): return True
    small=('BR','WC','WARD','LAV','LOCKER','BATH','LINEN','CUP'); return any(A.startswith(s) or s in A for s in small) or any(B.startswith(s) or s in B for s in small) or (A[:2]==B[:2]=='F1') 
doors=[]
def put(r,j,x,y,u,w,src):
    for q in doors:
        if {q['a'],q['b']}=={r['id'],j} and math.hypot(q['x']-x,q['y']-y)<4.5: return
    doors.append(dict(a=r['id'],b=j,x=round(x,2),y=round(y,2),u=[round(v,3) for v in u],w=w,src=src))
for r in OUT:
    if not r: continue
    WL=list(walls(r)); r['runs']=[]
    for t in r['ticks']:
        tx,ty=f(t[0],t[1]); best=None
        for A,B,l,u in WL:
            s=(tx-A[0])*u[0]+(ty-A[1])*u[1]; h=-(tx-A[0])*u[1]+(ty-A[1])*u[0]   # h: distance inside
            if -.3<s<l+.3 and 0<=h<3. and (best is None or h<best[0]): best=(h,A,u,l,s)
        if not best: continue
        h,A,u,l,s=best; w=2.45
        if l<2.3: continue
        s=min(max(s,w/2+.18),l-w/2-.18) if l>w+.36 else l/2; j,q=across(r,A,u,s)
        if j<0 or not OUT[j] or not ok(r,OUT[j]): continue
        put(r,j,A[0]+u[0]*s,A[1]+u[1]*s,u,min(w,l-.3),'plan')
has=lambda i:any(i in(q['a'],q['b']) for q in doors)
def reach():
    G={}; 
    if not any(r and ispass(r['k']) for r in OUT): return {r['id'] for r in OUT if r}
    [ (G.setdefault(q['a'],[]).append(q['b']),G.setdefault(q['b'],[]).append(q['a'])) for q in doors]; big=max((r for r in OUT if r and ispass(r['k'])),key=lambda r:r['a'])['id']; seen=set(); st=[r['id'] for r in OUT if r and ispass(r['k']) and r['a']>250]+[big]
    while st:
        i=st.pop()
        if i in seen: continue
        seen.add(i); st+=G.get(i,[])
    return seen
for rnd in range(5):
    S_=reach(); left=[r for r in OUT if r and r['id'] not in S_ and not any(s in r['k'] for s in SOLIDK)]
    if not left: break
    for r in sorted(left,key=lambda r:-r['a']):
        if r['id'] in reach(): continue
        C={}
        for A,B,l,u in walls(r):
            s=.2; run=None
            while s<l:
                j,_=across(r,A,u,s)
                if run and run[0]==j: run[2]=s
                else: run=[j,s,s]; C.setdefault(j,[]).append((run,A,u,l))
                s+=.35
        c=[]
        for j,rr in C.items():
            if j<0 or not OUT[j]: continue
            for run,A,u,l in rr:
                g=run[2]-run[1]
                if g<1.9: continue
                q=OUT[j]; sc=min(g,8)+(30 if ispass(q['k']) else 0)+(20 if j in S_ else 0)+(8 if ok(r,q) else -25)-(60 if OPEN(q['k']) and PRIV(r['k']) else 0); c.append((sc,j,run,A,u,l))
        if not c: continue
        sc,j,run,A,u,l=max(c,key=lambda q:q[0]); g=run[2]-run[1]; w=min(2.45,g-.2); s=run[1]+w/2+.5 if g>w+1.2 else (run[1]+run[2])/2; put(r,j,A[0]+u[0]*s,A[1]+u[1]*s,u,round(w,2),'guess')
open(f'{d}_own.npy','wb').write(b'') if 0 else None; S_=reach(); left=[(r['k'],r['id'],[round(v) for v in f.inv(*np.mean(r['p'],0))]) for r in OUT if r and r['id'] not in S_ and not any(s in r['k'] for s in SOLIDK)]
for r in OUT:
    if r: r.pop('ticks'); r.pop('runs'); r['p']=[[round(v,2) for v in p] for p in r['p']]; r['holes']=[[[round(v,2) for v in p] for p in h] for h in r['holes']]; r['a']=round(r['a'],1); r.pop('doors')
hull=[]; lb=lab>=0
json.dump(dict(deck=d,rooms=[r for r in OUT if r],doors=doors),open(f'../../blender/plans/{d}.json','w'),separators=(',',':'))
print(d,'rooms',sum(1 for r in OUT if r),'doors from plan',sum(q['src']=='plan' for q in doors),'placed',sum(q['src']=='guess' for q in doors),'cut off',len(left),left[:12])
# check picture
if len(sys.argv)>2:
    Z=9; y0=min(p[1] for r in OUT if r for p in r['p']); y1=max(p[1] for r in OUT if r for p in r['p']); im=np.full((int(100*Z),int((y1-y0+6)*Z),3),255,'u1'); T=lambda p:(int((p[1]-y0+3)*Z),int((p[0]+50)*Z)); rng=np.random.default_rng(5); col={}
    for r in OUT:
        if r: cv2.fillPoly(im,[np.array([T(p) for p in r['p']])],tuple(int(v) for v in col.setdefault(r['k'],rng.integers(165,250,3)))); [cv2.fillPoly(im,[np.array([T(p) for p in h])],(255,255,255)) for h in r['holes']]
    for r in OUT:
        if r: cv2.polylines(im,[np.array([T(p) for p in r['p']])],True,(40,40,40),1,cv2.LINE_AA); c=T(np.mean(r['p'],0)); cv2.putText(im,r['k'][:9],(c[0]-20,c[1]+3),0,.32,(120,0,60),1,cv2.LINE_AA)
    for q in doors: u=q['u']; w=q['w']/2; cv2.line(im,T((q['x']-u[0]*w,q['y']-u[1]*w)),T((q['x']+u[0]*w,q['y']+u[1]*w)),(0,0,230) if q['src']=='plan' else (230,120,0),4)
    cv2.imwrite(f'{d}_feet.jpg',im,[1,90]); print(im.shape,'y0',round(y0,1))
