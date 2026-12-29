"""Second class library, C Deck. Ship feet, floor z = 0. Sources and grades: research/rooms/library2.md
Measured from Bedford Lemere's photograph of Olympic's room (National Maritime Museum G10777) with a camera solved from the 1911 deck plate, and from Fig. 116 of The Shipbuilder (one window, straight on)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
# small helpers that smoke2, stair2f and stair2a also read from here
# --- shared ---
def run(m,F,a,b,prof,ea=0,eb=0,rep=4.,vs=2.,d0=0.,n=None):
    """moulding along wall F from u=a to u=b; prof (d,v). ea, eb: 1 = mitred into an inside corner, -1 = round an outside corner, 0 = square closed end"""
    pr=np.asarray(prof,float)+[d0,0]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; n=n or max(1,int(abs(b-a)/5)); U=np.linspace(a,b,n+1); P=[];Q=[]
    for i,u in enumerate(U):
        e=ea if i==0 else (-eb if i==n else 0); P.append([F(u+e*(d-d0),v,d) for d,v in pr]); Q.append([(u/rep+pr[0][1]*.37,x/vs+pr[0][1]*.61) for x in s])
    grid(m,P,Q)
    for e,u in((ea,a),(eb,b)):
        if e==0: add(m,[F(u,v,d) for d,v in pr],[tuple(range(len(pr)))],[[(d/2,v/2) for d,v in pr]])
def inset(P,q):
    """a closed outline moved inwards by q (counter-clockwise outline)"""
    p=np.asarray(P,float); d=np.roll(p,-1,0)-p; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-12; N=np.c_[-d[:,1],d[:,0]]; m=np.roll(N,1,0)+N; m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-12; return p+m*(q/np.clip((m*N).sum(1),.35,1))[:,None]
def band(m,F,P,prof,rep=1.,centre=True):
    """like ring(), but the texture runs along each side at true scale and once across the moulding (egg and dart, beads)"""
    p=np.asarray(P,float); n=len(p); s=np.r_[0,np.cumsum([np.hypot(*(np.subtract(prof[i+1],prof[i]))) for i in range(len(prof)-1)])]; s/=s[-1]; Q=[inset(p,q) for q,h in prof]
    for i in range(n):
        j=(i+1)%n; L=np.linalg.norm(p[j]-p[i]); k=max(1,int(L/1.5)); d=(p[j]-p[i])/L; T=np.linspace(0,1,k+1); G=[];U=[]
        for t in T: X=[Q[a][i]*(1-t)+Q[a][j]*t for a in range(len(prof))]; G.append([F(*x,prof[a][1]) for a,x in enumerate(X)]); U.append([((float((x-p[i])@d)-L/2*centre)/rep,1-s[a]) for a,x in enumerate(X)])
        grid(m,G,U)
BOL=[(0,0),(.012,.05),(.045,.072),(.08,.05),(.10,.044),(.125,.012)]
def panel(m,F,u0,u1,v0,v1,d=0.,turn=True,prof=BOL,field=.17,rise=.03,quart=False,mf=None,w=1.):
    """raised and fielded panel inside a proud moulding. quart: four veneers meeting in the middle, grain pointing at the centre and across it by turns"""
    pr=[(q*w,d+h) for q,h in prof]; ring(m,F,R(u0,u1,v0,v1),pr); i,h=pr[-1]; f=mf or m; a,b,c,e=u0+i,u1-i,v0+i,v1-i; g=field*w; ring(f,F,R(a,b,c,e),[(0,h),(g*.55,h),(g,h+rise)]); a+=g;b-=g;c+=g;e-=g; h+=rise
    if not quart: return rect(f,F,a,b,c,e,h,turn=turn)
    x,z=(a+b)/2,(c+e)/2; C=(x,z); V=[(a,c),(b,c),(b,e),(a,e)]
    for k in range(4):
        T=[V[k],V[(k+1)%4],C]; up=k%2==0; add(f,[F(*p,h) for p in T],[(0,1,2)],[[((q[0]-x)/4+.31*k,abs(q[1]-z)/2+.17) if up else ((q[1]-z)/4+.13*k,abs(q[0]-x)/2+.55) for q in T]])
def carve(m,F,rect_,H,depth,step,base=-.012,thr=.05,uv=(4.,2.)):
    """carving from a height map, only where something stands proud"""
    u0,u1,v0,v1=rect_; h,w=H.shape; ni=max(2,int(w/step)); nj=max(2,int(h/step)); X=np.linspace(0,w-1,ni+1).astype(int); Y=np.linspace(h-1,0,nj+1).astype(int); G=H[Y][:,X]; idx={}; V=[];Fc=[];U=[]
    def pt(j,i):
        if (j,i) not in idx: u=u0+(u1-u0)*i/ni; v=v0+(v1-v0)*j/nj; idx[(j,i)]=len(V); V.append(F(u,v,max(base+depth*float(G[j,i]),base+.017))); UVs.append((u/uv[0],v/uv[1]))
        return idx[(j,i)]
    UVs=[]
    for j in range(nj):
        for i in range(ni):
            if G[j:j+2,i:i+2].max()<thr: continue
            f=(pt(j,i),pt(j,i+1),pt(j+1,i+1),pt(j+1,i)); f=f if u1>u0 else f[::-1]; Fc.append(f); U.append([UVs[k] for k in f])
    if Fc: add(m,V,Fc,U)
def loft(m,P,N,prof,closed=False,caps=True,rep=4.,vs=2.,close=True,tw=None):
    """section prof (a,b) carried along a path: a runs along N (a direction per point), b square to it and to the path"""
    P=np.asarray(P,float); n=len(P); N=np.broadcast_to(np.asarray(N,float),(n,3)).copy(); T=(np.roll(P,-1,0)-np.roll(P,1,0)) if closed else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12; N-=T*(N*T).sum(1,keepdims=True); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-12; B=np.cross(T,N); pr=np.asarray(prof,float)
    if close: pr=np.r_[pr,pr[:1]]
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; tw=np.ones(n) if tw is None else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(tw)),tw); G=[[P[i]+N[i]*a*tw[i]+B[i]*b*tw[i] for a,b in pr] for i in range(n)]; U=[[(L[i]/rep,x/vs) for x in s] for i in range(n)]
    if closed: G.append(G[0]); U.append([(L[-1]/rep+np.linalg.norm(P[0]-P[-1])/rep,x/vs) for x in s])
    grid(m,G,U)
    if caps and not closed:
        for k in(0,-1): Q=G[k][:-1] if close else G[k]; add(m,Q,[tuple(range(len(Q)))],[[(a/2,b/2) for a,b in pr[:len(Q)]]])
OV=lambda a,b,n=8:[(a*math.cos(t),b*math.sin(t)) for t in np.linspace(0,2*np.pi,n+1)[:-1]]   # oval section
def slabp(m,F,P,d0,d1,bev=.05,sc=(4.,2.),k=2,uvf=None):
    """thick board or stuffed piece cut to the outline P (counter-clockwise), rounded all round, between depths d0 and d1"""
    p=np.asarray(P,float); n=len(p); a=np.linspace(0,np.pi/2,k+1); S=[(bev*(1-math.sin(t)),d0+bev*(1-math.cos(t))) for t in a]+[(bev*(1-math.cos(t)),d1-bev*(1-math.sin(t))) for t in a]; Q=[inset(p,q) for q,_ in S]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[p,p[:1]],axis=0),axis=1))]; f=uvf or (lambda u,v:(u/sc[0],v/sc[1])); dep=np.r_[0,np.cumsum([math.hypot(S[i+1][0]-S[i][0],S[i+1][1]-S[i][1]) for i in range(len(S)-1)])]
    grid(m,[[F(*Q[j][i%n],S[j][1]) for j in range(len(S))] for i in range(n+1)],[[(L[i]/sc[0],dep[j]/sc[1]) for j in range(len(S))] for i in range(n+1)])
    for j in(0,-1): q=Q[j]; add(m,[F(*x,S[j][1]) for x in q],[tuple(range(n))],[[f(*x) for x in q]])
def turned(m,c,prof,seg=10): lathe(m,prof,c,seg)
def sq(m,c,h0,h1,a,b=None): b=b or a; box(m,c[0]-a/2,c[0]+a/2,c[1]-b/2,c[1]+b/2,c[2]+h0,c[2]+h1)
def castor(x,y,seg=8): lathe('brass',[(.0,.17),(.045,.17),(.045,.105),(.02,.10),(.0,.10)],(x,y,0),seg); lathe('brass',[(0,-.03),(.045,-.03),(.05,-.01),(.05,.01),(.045,.03),(0,.03)],(x,y,.052),seg)
face=lambda p,t:math.degrees(math.atan2(-(t[0]-p[0]),t[1]-p[1]))   # turn a chair (front along +y) at p towards t
def settle(eyes,per=10):
    """turns every piece to face the people in the room. Rays are aimed at each piece, not sent at random, so narrow strips and small carving are found too; what is settled here is left alone afterwards"""
    from mathutils import Vector; from mathutils.bvhtree import BVHTree; rn=np.random.default_rng(2); left=[0,0]
    def go(grp,E):
        V=[];F=[];own=[];ref=[]
        for k,a in ACC.items():
            if (k[0].startswith('i_') if grp is None else k[0]!=grp) or k[1]=='pane': continue
            n0=len(V); V+=np.concatenate(a['v']).tolist()
            for i,f in enumerate(a['f']): F.append([j+n0 for j in f]); own.append(a['c'][i]); ref.append((k,i))
        if not F: return
        bt=BVHTree.FromPolygons(V,F); P=np.asarray(V,float); by={}; turn=set(); E=[Vector(e) for e in E]
        for i,c in enumerate(own): by.setdefault(c,[]).append(i)
        for c,I in by.items():
            if c in KEEP: continue
            v=0; I=[I[j] for j in rn.permutation(len(I))[:per]]
            for r in range(2 if len(I)>2 else 8):
                for i in I:
                    q=P[F[i]]; j=int(rn.integers(1,len(q)-1)); w=rn.dirichlet((1.2,1.2,1.2)); t=Vector(w@q[[0,j,j+1]])
                    for k in rn.permutation(len(E))[:14]:
                        d=t-E[k]; L=d.length; h=bt.ray_cast(E[k],d/L,L+.02)
                        if h[0] is not None and own[h[2]]==c and h[3]>L-.012: v+=1 if h[1].dot(d)<0 else -1
                    if abs(v)>=6: break
                if abs(v)>=6: break
            left[v==0]+=1
            if v: KEEP.add(c)
            if v<0: turn.add(c)
        for (k,i),c in zip(ref,own):
            if c in turn: a=ACC[k]; a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
        print('SETTLED',grp or 'room',len(by),'pieces',len(turn),'turned')
    go(None,eyes)
    for g in sorted({k[0] for k in ACC if k[0].startswith('i_')}):
        P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; h=(hi-lo)/2+.6; zs=(-1,-.3,.3) if hi[2]<=.05 else (.1,.45,1.); go(g,[tuple(c+h*np.array(d)) for d in[(x,y,z) for x in(-1,-.4,.4,1) for y in(-1,-.4,.4,1) for z in zs if max(abs(x),abs(y),abs(z))==1 and not (g.startswith('i_win') and y<.3)]])   # hanging things are seen from below, standing ones from above, windows from the room
    print('SEEN',left[0],'pieces; no view of',left[1])
# --- end shared ---
if __name__!='__main__': raise SystemExit
AV=json.load(open('tex/lb_avg.json')); O_=np.load('tex/lb_orn.npz'); RI=np.load('tex/lb_rinc.npz')['rinc']
mat('syc',tex='lb_syc.jpg',rough=.17,lm=True,bakecol=AV['lb_syc.jpg'],web=dict(k='enamel',cut=1.6,spp=420)); mat('sycw',tex='lb_sycw.jpg',rough=.2,bakecol=AV['lb_sycw.jpg'],web=dict(k='enamel',cut=1.6,spp=420)); mat('mahog',tex='lb_mahog.jpg',rough=.16,lm=True,bakecol=AV['lb_mahog.jpg'],web=dict(k='varnish',cut=1.6))
mat('egg',tex='lb_egg.jpg',nrm='lb_egg_n.png',rough=.3,ns=.6,bakecol=AV['lb_egg.jpg'],web=dict(k='enamel',cut=2.2,spp=420)); mat('eggm',tex='lb_mahog.jpg',nrm='lb_egg_n.png',rough=.2,ns=1.,bakecol=AV['lb_mahog.jpg'],web=dict(k='varnish',cut=2.2))
mat('ceil',(.80,.785,.73),.5,lm=True,web=dict(k='enamel')); mat('cmould',(.80,.785,.73),.4,web=dict(k='enamel',cut=2.4,spp=520))
mat('carpet',tex='lb_carpet.jpg',nrm='lb_carpet_n.png',rough=.95,ns=.7,lm=True,bakecol=AV['lb_carpet.jpg'],web=dict(k='pile')); mat('tap',tex='lb_tap.jpg',nrm='lb_tap_n.png',rough=.72,ns=.6,bakecol=AV['lb_tap.jpg'],web=dict(k='cloth',cut=.8)); mat('gimp',(.42,.44,.30),.7,web=dict(k='cloth',cut=2.))
mat('silkd',tex='lb_silk.jpg',rough=.42,two=True,bakecol=AV['lb_silk.jpg'],web=dict(k='cloth',cut=.7,spp=420,tint=(1.62,1.66,1.55))); mat('silk',tex='lb_silk.jpg',rough=.42,two=True,bakecol=AV['lb_silk.jpg'],web=dict(k='cloth',cut=.7,spp=420)); mat('fringe',tex='lb_fringe.png',rough=.6,alpha=True,two=True,bakecol=AV['lb_fringe.png'],web=dict(k='linen',cut=2.)); mat('cord',(.40,.42,.31),.55,web=dict(k='cloth',cut=2.))
mat('baize',(.045,.085,.050),.95,web=dict(k='cloth',cut=.8)); mat('leather',(.040,.075,.045),.42,web=dict(k='cloth')); mat('brass',(.70,.50,.23),.24,1.); mat('iron',(.03,.028,.026),.4,.6); mat('dark',(.012,.010,.010),.8,web=dict(k='linen'))
mat('bulb',(1,.86,.66),.3,emit=3.4); mat('shadeg',(.011,.024,.015),.26,web=dict(k='enamel')); mat('shadei',(.80,.77,.68),.4,two=True,web=dict(k='enamel')); mat('paper',(.80,.78,.70),.8,web=dict(k='linen')); mat('ink',(.05,.06,.08),.08,web=dict(k='glass')); mat('books',tex='lb_books.jpg',rough=.55,bakecol=AV['lb_books.jpg'],web=dict(k='linen')); mat('bookc',(.16,.035,.025),.5,web=dict(k='cloth')); mat('bookg',(.035,.07,.045),.5,web=dict(k='cloth')); mat('bookt',(.70,.64,.48),.8,web=dict(k='linen'))
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9))
# seen through the glass only; hide everything whose name starts with x_ when the neighbouring space is shown
mat('x_white',(.74,.74,.70),.5,web=dict(k='paint',cut=4.)); mat('x_deck',(.42,.33,.22),.6,web=dict(k='plank' if 0 else 'wood',cut=4.)); mat('x_oak',(.29,.175,.09),.4,web=dict(k='varnish',cut=4.)); mat('x_tile',(.22,.25,.17),.4,web=dict(k='stone',cut=4.)); mat('x_glow',(1,.86,.66),.3,emit=2.2)
XO,XR,XB,YF,YB,YV,YA,YR,YC=29.6,24.1,10.15,-358.05,-361.6,-361.9,-388.05,-401.,-397.95; DZ=6.62
SK=[(0,0),(.09,0),(.09,.30),(.065,.35),(.045,.36),(.045,.41),(.02,.45),(0,.45)]; CAP=[(0,2.40),(.03,2.40),(.045,2.46),(.075,2.49),(.12,2.52),(.14,2.57),(.115,2.60),(.115,2.64),(0,2.64)]; SIL=[(0,2.64),(.055,2.64),(.06,2.68),(.03,2.72),(0,2.73)]
ARC=[(0,6.90),(.03,6.90),(.04,6.95),(.085,6.98),(.10,7.03),(.07,7.055),(0,7.06)]; COR=[(0,7.46),(.03,7.46),(.04,7.53),(.10,7.58),(.11,7.64),(.20,7.68),(.25,7.72),(.25,7.78),(.29,7.81),(.35,7.88),(.36,7.94),(0,7.94)]
OW,OZ0,OZ1=2.15,3.36,6.40; BW=2.86; BD=.07
def wall(F,a,b,panels=(),doors=(),wins=(),strips=(),ea=1,eb=1,day=1):
    """dado, field, frieze and cornice from u=a to u=b. panels (u0,u1,quartered), doors (u0,u1), wins [centre], strips [centre] = pilaster strips with a fluted patch"""
    H=[(p,q,-1,DZ) for p,q in doors]; WH=[(c-OW,c+OW,OZ0,OZ1) for c in wins]; cut=sorted([(p-.42,q+.42) for p,q in doors])
    # the wall is left out behind its panels and window bays: what nobody sees takes no room in the light map
    hb=[(c-BW+.02,c+BW-.02,-1,7.58) for c in wins]; wallr('mahog',F,a,b,0,2.5,holes=H+hb+[(p[0]+.03,p[1]-.03,.65,2.21) for p in panels]); wallr('syc',F,a,b,2.5,7.6,holes=H+hb+[(p[0]+.03,p[1]-.03,2.95,6.69) for p in panels],turn=True); rect('ceil',F,a,b,7.9,8.6)
    seg=[];x=a
    for p,q in cut: seg.append((x,p)); x=q
    seg.append((x,b))
    for i,(p,q) in enumerate(seg):
        if q-p<.05: continue
        e0,e1=(ea if i==0 else 0),(eb if i==len(seg)-1 else 0)
        for m,pr in(('mahog',SK),('mahog',CAP),('syc',SIL)): run(m,F,p,q,pr,e0,e1)
    run('syc',F,a,b,ARC,ea,eb); run('syc',F,a,b,COR,ea,eb); run('cmould',F,a,b,[(0,8.18),(.02,8.18),(.04,8.28),(.10,8.38),(.19,8.47),(.22,8.52),(.22,8.6)],ea,eb)
    for p in panels: u0,u1=p[:2]; panel('syc',F,u0,u1,2.92,6.72,quart=len(p)>2 and p[2]); panel('mahog',F,u0,u1,.62,2.24,field=.14)
    for c in strips:
        for k in range(5): u=c+(k-2)*.085; ring('syc',F,R(u-.03,u+.03,4.12,4.40),[(0,0),(.006,.018),(.022,.024)]); rect('syc',F,u-.008,u+.008,4.142,4.378,.024)
        ring('syc',F,R(c-.26,c+.26,4.06,4.46),[(0,0),(.01,.012),(.03,.004)])
    for c in wins:   # the whole bay stands a little forward
        A,B=c-BW,c+BW; wallr('syc',F,A,B,2.6,7.6,holes=[(c-OW,c+OW,OZ0,OZ1)],d=BD,turn=True); wallr('mahog',F,A,B,0,2.6,holes=[(*sorted((c+s*.16,c+s*2.59)),.63,2.21) for s in(-1,1)],d=BD)
        for u in(A,B): quad('mahog',[F(u,0,0),F(u,2.6,0),F(u,2.6,BD),F(u,0,BD)],[(0,0),(.6,0),(.6,.04),(0,.04)]); quad('syc',[F(u,2.6,0),F(u,7.6,0),F(u,7.6,BD),F(u,2.6,BD)],[(0,0),(1.2,0),(1.2,.04),(0,.04)])
        for m,pr in(('mahog',SK),('mahog',CAP),('syc',SIL),('syc',COR)): run(m,F,A,B,pr,-1,-1,d0=BD)
        for u0,u1 in((A,c-1.93),(c+1.93,B)): run('syc',F,u0,u1,ARC,0,0,d0=BD)
        for s in(-1,1): panel('mahog',F,*sorted((c+s*.13,c+s*2.62)),.60,2.24,d=BD,field=.14)
        jamb('syc',F,c-OW,c+OW,OZ0,OZ1,-.44,BD,True)
        p=np.array(F(c,0,0.)); q=np.array(F(c,0,1.))-p; INST.setdefault('win' if day else 'winh',[]).append((p[0],p[1],0.,math.degrees(math.atan2(-q[0],q[1]))))
    for p,q in doors: doorcase(F,p,q)
def doorcase(F,p,q):
    """mahogany architrave with eared head and a run of egg and dart, and a carved frieze above it"""
    c=(p+q)/2; w=(q-p)/2; jamb('mahog',F,p,q,0,DZ,-.40,.02)
    P=[(c-w-.42,0),(c-w,0),(c-w,DZ),(c+w,DZ),(c+w,0),(c+w+.42,0),(c+w+.42,DZ-.55),(c+w+.54,DZ-.55),(c+w+.54,DZ+.40),(c-w-.54,DZ+.40),(c-w-.54,DZ-.55),(c-w-.42,DZ-.55)]; slabp('mahog',F,P,-.01,.085,.02,k=1,uvf=lambda u,v:(v/4,u/2))
    for s in(-1,1): band('eggm',F,R(*sorted((c+s*(w+.27),c+s*(w+.39))),.03,DZ-.02),[(0,.085),(.02,.115),(.06,.12)],rep=.62)
    band('eggm',F,R(c-w-.40,c+w+.40,DZ+.22,DZ+.36),[(0,.085),(.02,.12),(.07,.13)],rep=.62)
    ring('mahog',F,R(c-w-.03,c+w+.03,-.3,DZ+.03),[(0,.085),(-.02,.11),(-.055,.11),(-.075,.085)][::-1])
    A,B=c-w-.42,c+w+.42; slab('syc',F,A,B,7.07,7.50,.0,.05); ring('syc',F,R(A,B,7.07,7.50),[(0,.05),(.01,.075),(.035,.08),(.05,.05)]); carve('syc',F,(A+.06,B-.06,7.09,7.48),RI,.075,11,base=.038)
# ---- walls
P_=lambda c,w=1.3,q=False:(c-w,c+w,q)
for s in(-1,1):
    wall(WX(s*XO,-s),YA,YF,[P_(-377.3),P_(-368.3),P_(-386.35),(-360.72,-358.35)],wins=[-372.8,-381.8,-363.8])
    wall(WY(YA,1),*sorted((s*XO,s*XR)),[(*sorted((s*29.25,s*24.5)),True)],ea=1 if s<0 else -1,eb=-1 if s<0 else 1)
    wall(WX(s*XR,-s),YR,YA,[(-400.68,-398.4,True),(-392.02,-388.45,True)],wins=[-395.2],ea=1,eb=-1)
    wall(WY(YR,1),*sorted((s*XR,s*XB)),[(*sorted((s*23.8,s*22.05)),True),(*sorted((s*15.7,s*10.5)),True)],wins=[s*18.9],day=0)
    wall(WX(s*XB,s),YR,YC,[(-400.62,-398.3)],ea=1,eb=-1)
    wall(WY(YF,-1),*sorted((s*XO,s*XB)),[(*sorted((s*29.25,s*24.5)),True),(*sorted((s*18.1,s*14.95)),True)],doors=[tuple(sorted((s*14.0,s*11.35)))],wins=[s*21.3],day=0)
    wall(WX(s*XB,s),YV,YF,[(-361.0,-358.45)],ea=-1,eb=1)
    wall(WY(YV,-1),*sorted((s*XB,s*5.7)),[(*sorted((s*9.0,s*6.0)),True)],ea=-1,eb=-1)
    rect('syc',WX(s*5.7,-s),YV,YB,2.5,8.6); rect('mahog',WX(s*5.7,-s),YV,YB,0,2.5); wall(WY(YB,-1),*sorted((s*5.7,s*3.6)),[(*sorted((s*5.45,s*4.15)),)],ea=0,eb=0)
wall(WY(YC,1),-XB,XB,[(-4.1,-2.98),(-9.05,-4.5,True),(2.1,3.75),(4.15,9.05,True)],doors=[(-1.75,.85)],strips=[-2.62,1.72,-9.6,9.6],ea=-1,eb=-1)
rect('syc',WY(YB,-1),-3.7,3.7,6.8,8.6); rect('dark',WY(YB+.02,-1),-3.7,3.7,0,7.)
# ---- floor
cp=lambda x0,x1,y0,y1:rect('carpet',lambda u,v,d:(u,v,0.),x0,x1,y0,y1,sc=(1.975,2.25),off=(-16.6/1.975,371.13/2.25))
cp(-XO,XO,YA,YV)
for s in(-1,1): cp(*sorted((s*XO,s*XB)),YV,YF); cp(*sorted((s*XR,s*XB)),YR,YC); cp(*sorted((s*XB,s*3.6)),YV,YB)
cp(-XR,XR,YC,YA)
for a,b,y0,y1 in((-14.,-11.35,YF,YF+.4),(11.35,14.,YF,YF+.4),(-1.75,.85,YC-.4,YC)): cp(a,b,y0,y1); box('brass',a,b,*((y0+.16,y0+.22) if y0==YF else (y1-.22,y1-.16)),0,.012,skip='-z')
# ---- ceiling: white beams three feet apart, coffers between, two sycamore girders
BM=[(.265,7.94),(.265,8.02),(.285,8.03),(.285,8.27),(.33,8.32),(.355,8.42),(.43,8.50),(.46,8.515),(.46,8.6)]; RB=[(.25,8.2),(.25,8.30),(.30,8.35),(.33,8.43),(.40,8.50),(.42,8.515),(.42,8.6)]
def hang(pr,p,q,ax,lo=-9.):
    """a beam with the half section pr hanging from the ceiling between p and q; ax: 'x' runs along x at y=c"""
    S=[(w,z) for w,z in pr[::-1]]+[(-w,z) for w,z in pr]; S=[(max(w,lo),z) for w,z in S if w>=lo or (w,z)==(-pr[0][0],pr[0][1])]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(S),axis=0).T))]; (c,a,b)=q; n=max(1,int((b-a)/6)); grid(p,[[(u,c+w,z) if ax=='x' else (c+w,u,z) for w,z in S] for u in np.linspace(a,b,n+1)],[[(u/4,k/2) for k in s] for u in np.linspace(a,b,n+1)])
YS=[-360.8-3*k for k in range(14)]
def spans(y): return [(-XO,-XB),(XB,XO)] if y>YV else ([(-XO,XO)] if y>YA else ([(-XR,XR)] if y>YC else [(-XR,-XB),(XB,XR)]))
for y in YS:
    if YA-.46<y<YA+.46: hang(BM,'cmould',(y,-XR,XR),'x'); [hang(BM,'cmould',(y,*sorted((s*XR,s*XO))),'x',lo=YA-y) for s in(-1,1)]; [rect('ceil',lambda u,v,d:(u,v,8.6-d),*sorted((s*XR,s*XO)),YA,y) for s in(-1,1)]; continue
    for a,b in spans(y): hang(BM,'cmould',(y,a,b),'x')
E=[YF]+YS+[YR]
for i in range(len(E)-1):
    t,b=E[i],E[i+1]; ym=(t+b)/2; xs=[-XO,-18.2,-9.41,0,9.41,18.2,XO] if ym>YA else [-XR,-18.2,-9.41,0,9.41,18.2,XR]
    if ym>YV: xs=[[-XO,-18.2,-XB],[XB,18.2,XO]]
    elif ym<YC: xs=[[-XR,-18.2,-XB],[XB,18.2,XR]]
    else: xs=[xs]
    y0,y1=max(b,YC) if ym>YC else b,min(t,YV) if ym<YV else t
    for X in xs:
        lo_=(.34 if i<len(E)-2 or E[i+1]!=YR else 0); hi_=.34 if i else 0
        for x0,x1 in zip(X,X[1:]): q=lambda x:.50 if abs(x)==9.41 else (.30 if abs(x) in(18.2,0) else 0); rect('ceil',lambda u,v,d:(u,v,8.6-d),x0+q(x0),x1-q(x1),b+lo_,t-hi_)
        for x in X[1:-1]:
            if abs(x)!=9.41: hang(RB,'cmould',(x,b,t),'y')
        for x0,x1 in zip(X,X[1:]):
            I=lambda x,s: x+s*(.80 if abs(x) in(9.41,) else (.42 if abs(x) in(18.2,0) else .22)); ring('cmould',lambda u,v,d:(u,v,8.6-d),R(I(x0,1)+.16,I(x1,-1)-.16,y0+(.62 if y0 in YS else .4),y1-(.62 if y1 in YS else .4)),[(0,0),(.015,.03),(.05,.045),(.08,.02),(.10,0)])
GD=[(.56,7.92),(.56,7.86),(.50,7.80),(.47,7.73),(.47,7.62),(.44,7.60),(.44,7.47),(.40,7.45),(.40,7.36)]
for s in(-1,1): hang(GD[::-1],'syc',(s*9.41,YC,YV),'y'); hang([(.47,7.92),(.47,8.30),(.52,8.36),(.56,8.44),(.66,8.51),(.70,8.52),(.70,8.6)],'cmould',(s*9.41,YC,YV),'y')
# ---- columns on their pedestals
def column(q):
    """sizes read again from the photograph: pedestal .67 square, shaft .52 thick at the foot and .41 at the neck, twenty flutes"""
    GRP[0]='i_col'+('' if q else '~'); H=.335
    for F in(WX(H,1),WX(-H,-1),WY(H,1),WY(-H,-1)):
        rect('mahog',F,-H,H,.5,2.44,turn=True)
        if q: panel('mahog',F,-.262,.262,.78,2.30,prof=[(0,0),(.01,.020),(.028,.026),(.048,-.012)],field=.03,rise=0.)
    S=lambda p:[(x,y,0) for x,y in((-p,-p),(p,-p),(p,p),(-p,p))]
    sweep('mahog',S(H),[(0,0),(.085,0),(.085,.48),(.07,.52),(.05,.55),(.035,.59),(.012,.64),(0,.66)],closed=True); sweep('mahog',S(H),[(0,2.40),(.012,2.41),(.018,2.46),(.04,2.49),(.055,2.55),(.068,2.58),(.068,2.66),(.05,2.70),(-H,2.70)],closed=True)
    box('sycw',-.325,.325,-.325,.325,2.70,2.83,skip='-z'); lathe('sycw',[(.305,2.83),(.318,2.86),(.308,2.90),(.282,2.915),(.268,2.945),(.274,2.965),(.291,2.985),(.285,3.015),(.268,3.03),(.265,3.06),(.262,3.09)],(0,0,0),28 if q else 12)
    rr=lambda z:.262-.054*(max(0.,z-3.09)/3.65)**1.4
    if q:
        # x runs across one flute from fillet to fillet; hollow flutes above, reeds laid in them below, small carved drops where they meet
        fl=lambda a:abs((a*10/np.pi)%1-.5)*2; hol=lambda a:math.sqrt(max(0.,1-(fl(a)/.82)**2)); reed=lambda a:.32*(1-(fl(a)/.5)**2)*0+(1. if .55<fl(a)<.8 else (.30 if fl(a)<.45 else 0.)); zz=[3.09,3.12,4.02,4.06,4.46,4.50,5.6,6.60,6.68,6.74]; dp=[0,.045,.045,.10,.10,.125,.125,.125,.08,0]
        lathe('sycw',[(rr(z),z) for z in zz],(0,0,0),120,mod=lambda a,k:1-dp[k]*(hol(a) if k>2 else reed(a)))
        for k in range(20):
            a=(k+.5)*np.pi/10
            for z in(4.11,4.19,4.27,4.35,4.42): r=rr(z)*.945; ball('sycw',(r*math.cos(a),r*math.sin(a),z),(.024,.024,.031),n=3,m=6)
        lathe('sycw',[(.216,7.02),(.242,7.03),(.275,7.08),(.322,7.13),(.33,7.16)],(0,0,0),96,mod=lambda a,k:1+(.075*k/4)*math.cos(24*a))
    else: lathe('sycw',[(.258,3.09),(.204,6.74)],(0,0,0),16); lathe('sycw',[(.216,7.02),(.25,7.05),(.33,7.16)],(0,0,0),16)
    lathe('sycw',[(.208,6.74),(.237,6.76),(.241,6.79),(.228,6.815),(.213,6.825),(.213,7.02)],(0,0,0),28 if q else 12)
    sweep('sycw',S(.30),[(-.30,7.16),(0,7.16),(.012,7.19),(.012,7.24),(.032,7.28),(.05,7.31),(.05,7.36)],closed=True)
column(1); column(0); GRP[0]='i_sock'; tube('brass',[(.25,0,3.25),(.30,0,3.25),(.31,0,3.25)],[.098,.098,.07],16); tube('brass',[(.30,0,3.25),(.36,0,3.25),(.37,0,3.25)],[.05,.05,.034],12)   # the photograph shows this on one column only
GRP[0]='main'; INST['sock']=[(9.41,-381.8,0.,0),(-9.41,-381.8,0.,180)]; INST['col']=[(s*9.41,y,0.,0 if s>0 else 180) for s in(1,-1) for y in(-372.8,-363.8,-381.8,-390.8)]+[(s*9.95,-361.95,0.,0 if s>0 else 180) for s in(1,-1)]; solid('col',[(-.42,.42,-.42,.42,0,7.3)])
# ---- one window (drawn once, thirteen feet of silk and carving)
def window(q,nm):
    GRP[0]='i_'+nm+('' if q else '~'); F=WY(0,1); D=BD; silk='silkd' if nm=='win' else 'silk'
    ear=[(-2.6,3.02),(2.6,3.02),(2.6,6.02),(2.73,6.02),(2.73,6.86),(2.06,6.86),(2.06,6.74),(-2.06,6.74),(-2.06,6.86),(-2.73,6.86),(-2.73,6.02),(-2.6,6.02)]
    band('egg',F,ear,[(0,D),(.010,D+.034),(.038,D+.050),(.075,D+.038),(.105,D+.010),(.115,D)] if q else [(0,D),(.03,D+.05),(.115,D)],rep=.68)
    ring('syc',F,R(-OW-.09,OW+.09,OZ0-.09,OZ1+.09),[(0,D),(.012,D+.03),(.05,D+.04),(.075,D+.02),(.09,D)])
    carve('syc',F,(-.98,.98,6.78,7.43),O_['crest'],.15,9 if q else 24,base=D-.012); [carve('syc',F,(s*1.95,s*1.0,6.86,7.47),O_['scroll'],.12,9 if q else 22,base=D-.012) for s in(-1,1)]
    # middle column with a spiral ribbon
    n=20 if q else 8; box('syc',-.215,.215,-.36,.03,OZ0,OZ0+.13); lathe('syc',[(.19,OZ0+.13),(.20,OZ0+.17),(.19,OZ0+.21),(.163,OZ0+.225),(.158,OZ0+.27)],(0,-.17,0),n)
    lathe('syc',[(.155,OZ0+.27),(.148,4.9),(.134,6.04)],(0,-.17,0),40 if q else 8,mod=(lambda a,k:1-.05*abs(math.sin(10*a))) if q else None); lathe('syc',[(.134,6.04),(.158,6.06),(.158,6.09),(.137,6.11),(.14,6.19),(.19,6.24),(.195,6.27)],(0,-.17,0),n); box('syc',-.215,.215,-.36,.03,6.27,OZ1)
    if q: th=np.linspace(0,8*np.pi,84); tube('syc',[((.153-.016*i/84)*math.cos(a),-.17+(.153-.016*i/84)*math.sin(a),OZ0+.32+(6.0-OZ0-.32)*i/83) for i,a in enumerate(th)],.022,5)
    # sashes: two panes by three, with a broad stile on each side
    for s in(-1,1):
        a,b=sorted((s*.17,s*OW)); y0,y1=-.44,-.34; wa,wb=(.20,.25) if s<0 else (.25,.20)
        for r in((a,a+wa,OZ0,OZ1),(b-wb,b,OZ0,OZ1),(a+wa,b-wb,OZ0,OZ0+.18),(a+wa,b-wb,OZ1-.14,OZ1)): box('syc',r[0],r[1],y0,y1,r[2],r[3])
        g0,g1=a+wa,b-wb; m=(g0+g1)/2; z0,z1=OZ0+.18,OZ1-.14; box('syc',m-.022,m+.022,y0+.02,y1-.01,z0,z1); [box('syc',g0,g1,y0+.02,y1-.01,z0+(z1-z0)*k/3-.022,z0+(z1-z0)*k/3+.022) for k in(1,2)]
        rect('pane',WY(-.40,1),g0-.03,g1+.03,z0-.03,z1+.03)
        # pelmet: two whole scallops next to the column and half of one at the outer side, as in Fig. 116, with a narrow fringe
        E=[.215,.98,1.80,2.62]; c=(7,7,4) if not q else (15,16,8); U=np.r_[np.linspace(E[0],E[1],c[0])[:-1],np.linspace(E[1],E[2],c[1])[:-1],np.linspace(E[2],2.13,c[2])]; ns=len(U)-1
        fr=lambda u:next((u-E[i])/(E[i+1]-E[i]) for i in range(3) if u<=E[i+1]+1e-9)%1.; sw=lambda u:max(0.,math.sin(math.pi*fr(u))); zb=lambda u:6.10-.225*sw(u)**.60; dd=lambda u,t:-.045+.055*sw(u)*t+.010*math.sin(u*23)*t
        nz=5 if q else 2; grid(silk,[[F(s*u,OZ1-.01+(zb(u)-OZ1+.01)*t,dd(u,t)) for t in np.linspace(0,1,nz+1)] for u in U],[[(u*1.05,(OZ1+(zb(u)-OZ1)*t)*1.) for t in np.linspace(0,1,nz+1)] for u in U])
        L=np.r_[0,np.cumsum([math.hypot(U[i+1]-U[i],zb(U[i+1])-zb(U[i])) for i in range(ns)])]; grid('fringe',[[F(s*u,zb(u)+.014-.072*t,dd(u,1)+.008) for t in(0,1)] for u in U],[[(l/.42,1-t) for t in(0,1)] for l in L])
        # one curtain to each light. Every thread runs from the pelmet to the tie at the outer side and spreads again below it, so the folds gather as in the photograph
        nn=52 if q else 10; n1=22 if q else 7; n2=12 if q else 4; P=[];Q=[]; gs=lambda t,k:math.sin(2*math.pi*(5.2*t+.13*math.sin(5.1*t+1.3)+k))*(.74+.26*math.sin(8.3*t+.6))+.20*math.sin(2*math.pi*(11.3*t+.2))
        for j in range(nn+1):
            t=j/nn; B=np.array([(.025+.93*t,6.345),(.025+.93*t,5.5-.42*t),(.05+.58*t,4.78-.48*t),(.045+.085*t,4.63)]); X=[]
            for i in range(n1+1): e=i/n1; w=np.array([(1-e)**3,3*e*(1-e)**2,3*e*e*(1-e),e**3])@B; X.append((w[0],w[1],-.205+(.072-.036*e**2)*gs(t,.05*e)+.055*math.sin(math.pi*e)*(.3+.7*t)))
            for i in range(1,n2+1): e=i/n2; X.append((B[3][0]+(.03+.46*t-B[3][0])*(1-(1-e)**2.3),4.63-(4.63-OZ0-.006)*e,-.205+(.034+.022*e)*gs(t,.05+.10*e)+.02*math.sin(math.pi*e)))
            l=np.r_[0,np.cumsum([math.dist(X[i],X[i+1]) for i in range(len(X)-1)])]; P.append([F(s*(OW-.012-x),z,d) for x,z,d in X]); Q.append([(t*2.2+s,6.2-v) for v in l])
        grid(silk,P,Q)
        if q:   # the silk band that holds it
            cx=s*(OW-.012-.088); th=np.linspace(0,2*np.pi,19); [tube('cord',[(cx+.072*math.cos(a),-.200+.066*math.sin(a),4.63+h+.012*math.cos(a)*s) for a in th],.014,6,cap=False) for h in(-.014,.014)]; tube('cord',[(cx+s*.05,-.235,4.64),(s*(OW-.004),-.25,4.68)],.013,5); ball('brass',(s*(OW-.014),-.25,4.69),.026,n=4,m=8)
[window(q,nm) for q in(1,0) for nm in('win','winh')]; GRP[0]='main'
# ---- doors: mahogany, three by three panes over one panel, brass finger plates
def leaf(nm,W=2.62,H=6.58):
    GRP[0]='i_'+nm; t=.075
    st=.36; z0,z1=2.95,6.16; a,b=st,W-st
    for r in((0,a,0,H),(b,W,0,H),(a,b,z1,H),(a,b,2.30,z0),(a,b,0,.72)): box('mahog',r[0],r[1],-t,t,r[2],r[3])
    for F in(WY(t,1),WY(-t,-1)):
        ring('mahog',F,R(a,b,z0,z1),[(0,0),(.02,.02),(.05,.018),(.065,-.02),(.065,-.06)]); rect('mahog',F,a,b,.72,2.30,-.045,turn=True); panel('mahog',F,a,b,.72,2.30,d=0,prof=[(0,0),(.02,.025),(.06,.02),(.085,-.03)],field=.16,rise=.03)
        slab('brass',F,W-.29,W-.09,2.86,3.98,0,.012); ring('brass',F,R(W-.29,W-.09,2.86,3.98),[(0,.012),(.012,.02),(.03,.014)]); rivets('brass',F,[(W-.19,2.93),(W-.19,3.91)],.018,.012)
        slab('brass',F,W-.27,W-.11,2.36,2.80,0,.012); c=F(W-.19,2.60,0); q=F(W-.19,2.60,1); s=1 if q[1]>c[1] else -1; tube('brass',[(c[0],c[1]+s*x,c[2]) for x in(.01,.09,.10,.13,.19,.225,.235)],[.045,.03,.05,.085,.09,.06,.0],14,cap=False)
        slab('brass',F,.05,W-.05,.03,.55,0,.008)
    for k in(1,2): x=a+(b-a)*k/3; box('mahog',x-.028,x+.028,-.05,.05,z0,z1); z=z0+(z1-z0)*k/3; box('mahog',a,b,-.05,.05,z-.028,z+.028)
    rect('pane',WY(0,1),a,b,z0,z1); GRP[0]='main'
leaf('dr'); DY=.20
swing('dr',-11.365,YF+DY,.02,180,2.62,1); swing('dr',11.365,YF+DY,.02,0,2.62,-1); swing('dr',-1.735,YC-DY,.02,0,2.62,1)
portal(WY(YF,-1),-14.,-11.35,DZ,'stair2f'); portal(WY(YF,-1),11.35,14.,DZ,'stair2f'); portal(WY(YC,1),-1.75,.85,DZ,'stair2a')
claim('C',[(-XO,YF),(-XO,YA),(-XR,YA),(-XR,YR),(-XB,YR),(-XB,YC),(XB,YC),(XB,YR),(XR,YR),(XR,YA),(XO,YA),(XO,YF),(XB,YF),(XB,YV),(-XB,YV),(-XB,YF)])
# ---- the bookcase, between the two ventilation shafts
def bookcase():
    Y0,YD,YW,YT=-361.36,-362.03,-361.94,-363.10; m='mahog'; F=WY(YD,-1); W=WY(YW,-1)
    rect('dark',WY(Y0,-1),-3.9,3.9,2.6,6.9); [quad(m,[(s*3.88,Y0,2.6),(s*3.88,YW,2.6),(s*3.88,YW,6.8),(s*3.88,Y0,6.8)],[(0,0),(.1,0),(.1,1),(0,1)]) for s in(-1,1)]
    for s in(-1,1): box(m,*sorted((s*3.71,s*3.9)),YW+.0,Y0,2.66,6.36); box(m,*sorted((s*2.54,s*2.63)),YW+.0,Y0,2.66,6.36)
    for z in(2.68,3.39,4.10,4.83,5.56): box(m,-3.86,3.86,YD+.10,Y0,z-.03,z+.03,skip='+y')
    box(m,-3.9,3.9,YD+.05,Y0,6.24,6.5,skip='+y')
    rng=np.random.default_rng(4)   # the books: 48 bindings on one sheet
    for z0,z1 in((2.71,3.36),(3.42,4.07),(4.13,4.80),(4.86,5.53),(5.59,6.22)):
        for a,b in((-3.62,-2.72),(-1.98,-.76),(-.60,.60),(.76,1.98),(2.72,3.62)):
            x=a; hh=rng.uniform(.48,.56)
            while x<b-.12:
                w=rng.uniform(.075,.15); k=rng.integers(48); h=min(z1-z0-.04,hh+rng.uniform(-.05,.05)) if rng.random()<.9 else hh-.1; y=YD+.13+rng.uniform(0,.05); u=[(k/48+.0008,0),((k+1)/48-.0008,0),((k+1)/48-.0008,1),(k/48+.0008,1)]
                quad('books',[(x,y,z0),(x+w,y,z0),(x+w,y,z0+h),(x,y,z0+h)],[u[0],u[1],u[2],u[3]]); quad('bookt',[(x,y,z0+h),(x+w,y,z0+h),(x+w,Y0-.05,z0+h),(x,Y0-.05,z0+h)],[(0,0)]*4); quad('books',[(x,y,z0),(x,Y0,z0),(x,Y0,z0+h),(x,y,z0+h)],[u[0]]*4); quad('books',[(x+w,y,z0),(x+w,Y0,z0),(x+w,Y0,z0+h),(x+w,y,z0+h)],[u[0]]*4)
                x+=w+.004
                if rng.random()<.03: x+=.25
    for a,b,G in((-2.02,-.72,F),(-.65,.65,F),(.72,2.02,F),(-3.72,-2.62,W),(2.62,3.72,W)):   # glazed doors, two panes by five
        d0,d1=-.085,.0; y=lambda d:G(0,0,d)[1]
        for r in((a,a+.10,2.70,6.34),(b-.10,b,2.70,6.34),(a+.10,b-.10,2.70,2.80),(a+.10,b-.10,6.24,6.34)): box(m,r[0],r[1],y(d0),y(d1),r[2],r[3])
        c=(a+b)/2; box(m,c-.02,c+.02,y(-.06),y(-.005),2.8,6.24); [box(m,a+.1,b-.1,y(-.06),y(-.005),z-.02,z+.02) for z in(3.39,4.10,4.83,5.56)]; rect('pane',G,a+.08,b-.08,2.78,6.26,-.04)
        for q in((b-.05,) if a<0 else (a+.05,)): tube('brass',[(q,y(.0),4.42),(q,y(.035),4.42),(q,y(.05),4.42),(q,y(.075),4.42),(q,y(.085),4.42)],[.02,.015,.035,.035,.0],10,cap=False); slab('brass',G,q-.03,q+.03,4.28,4.36,0,.008)
    for x in(-.685,.685,-2.055,2.055): lathe(m,[(.06,2.68),(.075,2.70),(.075,2.78),(.05,2.80),(.062,2.84),(.05,2.87),(.05,4.4),(.042,6.10),(.055,6.12),(.055,6.15),(.045,6.17),(.07,6.25),(.075,6.34)],(x,YD-.01,0),12)
    for s in(-1,1):   # pilasters with a carved bracket under the cornice
        x=s*2.34; box(m,x-.22,x+.22,YD-.14,Y0,2.68,6.42,skip='+y,-z'); G=WY(YD-.14,-1); panel(m,G,x-.17,x+.17,2.86,5.45,prof=[(0,0),(.012,.02),(.035,.018),(.05,-.0)],field=.0,rise=.0)
        c=crom([(.0,5.52),(.05,5.50),(.10,5.58),(.085,5.75),(.05,5.95),(.10,6.18),(.20,6.32),(.24,6.42)],4); loft(m,[(x,YD-.14-d,z) for d,z in c],(0,-1,0),[(-.05,-.15),(.02,-.15),(.05,-.12),(.03,-.05),(.055,0),(.03,.05),(.05,.12),(.02,.15),(-.05,.15)]); [tube(m,[(x+q,YD-.35,6.30),(x+q*1.12,YD-.35,6.30)],.085,12) for q in(-.15,.15)]
        for k in range(4): ball(m,(x,YD-.17,5.38-k*.13),(.06-.008*k,.035,.075),n=4,m=8)
    # frieze with drops, cornice, swan-neck pediment with an oval boss
    box(m,-2.56,2.56,YD-.10,Y0,6.34,6.80,skip='+y,-z'); G=WY(YD-.10,-1); [lathe(m,[(0,0),(.022,.02),(.045,.09),(.05,.15),(.03,.20),(.045,.23),(0,.25)],(x,YD-.105,6.50),8) for x in np.linspace(-1.98,1.98,19)]; band('eggm',G,R(-2.12,2.12,6.40,6.48),[(0,0),(.02,.03),(.055,.03),(.08,0)],rep=.5)
    CR=[(0,6.76),(.03,6.76),(.045,6.82),(.10,6.86),(.11,6.90),(.20,6.93),(.24,6.97),(.24,7.02),(.29,7.05),(.31,7.10),(-.3,7.10)]; sweep(m,[(-2.56,YB,0),(-2.56,YD-.10,0),(2.56,YD-.10,0),(2.56,YB,0)],CR,flip=False)
    for s in(-1,1): box(m,*sorted((s*2.5,s*3.9)),YW-.03,Y0,6.34,6.80,skip='+y'); sweep(m,[(-3.9,YB,0),(-3.9,YW-.03,0),(-2.5,YW-.03,0)] if s<0 else [(2.5,YW-.03,0),(3.9,YW-.03,0),(3.9,YB,0)],[(q*.8,z) for q,z in CR])
    G=WY(YD-.36,-1)
    for s in(-1,1):
        up=crom([(2.46,7.13),(2.25,7.17),(1.95,7.30),(1.65,7.52),(1.35,7.72),(1.05,7.84),(.78,7.87),(.60,7.80)],5); P=[(s*x,z-.05) for x,z in up]+[(s*.50,7.62),(s*.56,7.48),(s*.80,7.40),(s*.95,7.25),(s*1.0,7.10),(s*2.46,7.10)]; P=P if s<0 else P[::-1]
        if np.sum([P[i-1][0]*P[i][1]-P[i][0]*P[i-1][1] for i in range(len(P))])<0: P=P[::-1]
        slabp(m,G,P,-.02,.06,.015,k=1); loft(m,[(s*x,YD-.40,z) for x,z in up],(0,-1,0),[(-.06,-.045),(.05,-.045),(.075,-.02),(.06,.0),(.09,.03),(.085,.05),(-.06,.05)] if s<0 else [(-.06,.045),(.05,.045),(.075,.02),(.06,.0),(.09,-.03),(.085,-.05),(-.06,-.05)]); tube(m,[(s*.62,YD-.33,7.72),(s*.62,YD-.50,7.72)],.125,16); tube(m,[(s*.62,YD-.50,7.72),(s*.62,YD-.53,7.72)],[.06,.03],12)
    slabp(m,G,[(-.34,7.10),(.34,7.10),(.24,7.17),(.13,7.24),(.10,7.30),(-.10,7.30),(-.13,7.24),(-.24,7.17)],-.03,.07,.015,k=1); el=[(.20*math.cos(a),7.60+.31*math.sin(a)) for a in np.linspace(0,2*np.pi,29)[:-1]]; slabp(m,G,el,-.03,.05,.02,k=1); ring('brass',G,el,[(0,.05),(.006,.075),(.025,.085),(.04,.055)]); ball(m,(0,YD-.41,7.60),(.15,.05,.25),n=8,m=20)
    # cupboards below, with a counter
    for a,b,y in((-3.9,-2.56,-362.86),(-2.56,2.56,YT),(2.56,3.9,-362.86)):
        box(m,a,b,y,YB,.0,2.52,skip='+y,-z,+z'); G=WY(y,-1); run(m,G,a,b,[(0,0),(.05,0),(.05,.30),(.035,.34),(.0,.36)],-1,-1); n=3 if b-a>2 else 1
        for i in range(n): w=(b-a-.24)/n; u=a+.12+i*w; panel(m,G,u+.05,u+w-.05,.50,2.34,field=.15); q=u+w-.14 if i<2 else u+.14; tube('brass',[(q,y-.0,1.5),(q,y-.05,1.5),(q,y-.06,1.5),(q,y-.095,1.5),(q,y-.105,1.5)],[.02,.016,.04,.04,.0],10,cap=False)
    sweep(m,[(-3.9,YB,0),(-3.9,-362.86,0),(-2.56,-362.86,0),(-2.56,YT,0),(2.56,YT,0),(2.56,-362.86,0),(3.9,-362.86,0),(3.9,YB,0)],[(0,2.50),(.03,2.50),(.04,2.54),(.08,2.56),(.095,2.60),(.08,2.64),(.05,2.65)])
    for a,b,y in((-3.95,-2.6,-362.91),(-2.61,2.61,YT-.05),(2.6,3.95,-362.91)): rect(m,lambda u,v,d:(u,v,2.65+d),a,b,y,Y0,sc=(4,2))
bookcase(); [lamp(x,-362.5,4.45,e,(1,.90,.77),w,'AREA',h=3.6,to=(x,-361.,4.45)) for x,e,w in((-3.1,9,.9),(-1.3,13,1.3),(0,13,1.3),(1.3,13,1.3),(3.1,9,.9))]
# ---- furniture. Chairs face +y
SCT=(.70,.647)   # four fans across and four rows up: 2.1 in from fan to fan, rows 1.94 in apart, as measured on the nearest chair and the settee in the photograph
def soft(m,x0,x1,y0,y1,z0,z1,nx=10,ny=10,e=7.,crown=.05,sc=SCT,ex=None):
    """stuffed seat: full, rounded at the edges, crowned in the middle"""
    ex=ex or e
    f=lambda n:.5-.5*np.cos(np.pi*np.linspace(0,1,n+1)); S,T=f(nx),f(ny); h=lambda s,t:(max(0,1-abs(2*s-1)**ex)**.42)*(max(0,1-abs(2*t-1)**e)**.42); Z=np.array([[z0+(z1-z0)*h(s,t)+crown*math.sin(math.pi*s)*math.sin(math.pi*t) for t in T] for s in S])
    cx=np.r_[0,np.cumsum(np.hypot(np.diff(S)*(x1-x0),np.diff(Z[:,ny//2])))]; cy=np.r_[0,np.cumsum(np.hypot(np.diff(T)*(y1-y0),np.diff(Z[nx//2])))]
    grid(m,[[(x0+(x1-x0)*s,y0+(y1-y0)*t,Z[i,j]) for j,t in enumerate(T)] for i,s in enumerate(S)],[[(cx[i]/sc[0],cy[j]/sc[1]) for j in range(ny+1)] for i in range(nx+1)])
FL=[(.0,1.02),(.075,1.02),(.075,.97),(.052,.955),(.070,.93),(.052,.90),(.058,.87),(.074,.66),(.066,.45),(.048,.42),(.066,.39),(.05,.36),(.044,.24),(.040,.165)]
def sabre(m,x,y,top=1.02,out=1.,k=.11): loft(m,crom([(x,y+.10,top),(x*1.01,y+.05,top*.8),(x*1.03,y-.01,top*.5),(x*1.07,y-.10,top*.22),(x*1.12,y-.23,.0)],3),(1,0,0),[(-k/2,-k/2),(k/2,-k/2),(k/2,k/2),(-k/2,k/2)],tw=(1.5,1.38,1.18,1.0,.95))   # 2 in square at the seat, 1.3 in at the floor
def chair(q):
    """tub chair. The shell, the level crest with its sudden drop to the arms and the height of the seat were fitted to the outline of the nearest chair in the photograph, within about a pixel"""
    GRP[0]='i_chair'+('' if q else '~'); TM=102.; A=np.r_[np.linspace(0,48,7),np.linspace(48,74,9)[1:],np.linspace(74,TM,5)[1:]] if q else np.array([0,30,51,61,71,TM]); A=np.r_[-A[:0:-1],A]; n=len(A)-1; ZB=1.0; ZA=-.09
    def H(d): d=abs(d); t=min(max((d-51.5)/18.5,0.),1.); t=t*t*(3-2*t); return (2.718-.222*(min(d,56)/52)**1.7)*(1-t)+1.915*t
    def sh(d,z,o=0.):
        t=math.radians(d); x,y=.867*math.sin(t),-.04-.835*math.cos(t); nx,ny=math.sin(t),-math.cos(t)*1.038; l=math.hypot(nx,ny); nx/=l;ny/=l; k=max(0.,(z-1.1)/1.66)**1.25; return np.array([x+nx*o+.123*k*math.sin(t),y+ny*o-.256*k*max(math.cos(t),0.),z])
    NN=lambda d:(math.sin(math.radians(d)),-math.cos(math.radians(d))/.92,0); arc=np.r_[0,np.cumsum([np.linalg.norm(sh(A[i+1],1.6)-sh(A[i],1.6)) for i in range(n)])]; arc-=arc[-1]/2; k=6 if q else 2
    grid('tap',[[sh(d,ZB+(H(d)-.055-ZB)*t,.02*math.sin(math.pi*t)) for t in np.linspace(0,1,k+1)] for d in A],[[(a/SCT[0],(ZB+(H(d)-.055-ZB)*t)/SCT[1]) for t in np.linspace(0,1,k+1)] for d,a in zip(A,arc)])
    grid('tap',[[sh(d,1.42+(H(d)-.05-1.42)*t,-.17-.075*math.sin(math.pi*min(1,t*1.05))**.7) for t in np.linspace(0,1,k+1)] for d in A],[[(a*.84/SCT[0],(1.42+(H(d)-1.47)*t)/SCT[1]) for t in np.linspace(0,1,k+1)] for d,a in zip(A,arc)])
    loft('mahog',[sh(d,H(d),-.085) for d in A],[NN(d) for d in A],[(-.115,.05),(-.12,-.02),(-.10,-.055),(-.05,-.075),(.03,-.08),(.085,-.055),(.10,-.01),(.10,.05)] if q else [(-.115,.05),(-.11,-.06),(.09,-.06),(.10,.05)])
    for s in(-1,1):
        p=sh(s*TM,1.6,-.085); loft('mahog',[(p[0],p[1],z) for z in((1.99,1.5,.98) if q else (1.99,.98))],NN(s*TM),[(-.10,-.05),(.09,-.05),(.09,.05),(-.10,.05)]); x=s*(abs(p[0])-.01)
        arm=[(x,p[1]-.08,2.00+ZA),(x,p[1]+.18,1.965+ZA),(x,.44,1.94+ZA),(x-s*.01,.60,1.955+ZA),(x-s*.01,.70,1.99+ZA)]; loft('mahog',crom(arm,3) if q else arm,(1,0,0),[(-.075,-.035),(.075,-.035),(.09,0),(.075,.035),(-.075,.035),(-.09,0)] if q else [(-.08,-.03),(.08,-.03),(.08,.03),(-.08,.03)])
        if q:
            tube('mahog',[(x-s*.01-.088,.735,1.955+ZA),(x-s*.01+.088,.735,1.955+ZA)],.066,14); [tube('mahog',[(x-s*.01+j*.088,.735,1.955+ZA),(x-s*.01+j*.10,.735,1.955+ZA)],[.034,.026],10) for j in(-1,1)]
            c=(x,.37,1.965+ZA); grid('tap',[[(c[0]+.078*u,c[1]+.255*v,c[2]+.085*max(0,1-u*u)**.5*max(0,1-v**4)**.5) for v in np.linspace(-1,1,9)] for u in np.sin(np.linspace(-1,1,7)*np.pi/2)],[[((c[0]+.10*u)/SCT[0],(c[1]+.255*v)/SCT[1]) for v in np.linspace(-1,1,9)] for u in np.sin(np.linspace(-1,1,7)*np.pi/2)]); tube('gimp',[(c[0]+.084*math.cos(a),c[1]+.262*math.sin(a),c[2]+.008) for a in np.linspace(0,2*np.pi,17)],.011,4,cap=False)
        sq('mahog',(x-s*.01,.56,0),1.04,1.48,.115); lathe('mahog',[(.045,1.48),(.062,1.495),(.040,1.52),(.052,1.575),(.060,1.64),(.036,1.725),(.056,1.75),(.056,1.775),(.038,1.80),(.05,1.86)],(x-s*.01,.56,0),12 if q else 4)
    fr=[(x*.867,y*.96) for x,y in((.985,.30),(.955,.52),(.915,.68),(.80,.80),(.60,.865),(.30,.905),(0,.92))]; fr=fr+[(-x,y) for x,y in fr[-2::-1]]; ed=[sh(d,1.0,.0)[:2] for d in(A if q else A[::1])]+[np.array(p) for p in(fr if q else fr[1::2])]; ed=np.array(ed); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[ed,ed[:1]],axis=0),axis=1))]; E2=np.r_[ed,ed[:1]]
    C=np.array([0,-.03]); sd=[(1.0,ZB),(1.012,1.13),(1.010,1.29),(.985,1.42)] if q else [(1.,ZB),(1.,1.40)]; tp=[(.985,1.42),(.945,1.475),(.86,1.525),(.6,1.568),(.3,1.588),(0,1.592)] if q else [(1.,1.40),(.88,1.53),(0,1.59)]
    for rz,f in((sd,lambda i,p,r,z:(L[i]/SCT[0],z/SCT[1])),(tp,lambda i,p,r,z:((C+(p-C)*r)[0]/SCT[0],(C+(p-C)*r)[1]/SCT[1]))): grid('tap',[[(*(C+(p-C)*r),z) for r,z in rz] for p in E2],[[f(i,p,r,z) for r,z in rz] for i,p in enumerate(E2)])
    if q: tube('gimp',[(*(C+(p-C)*.988),1.422) for p in E2],.010,4,cap=False)
    sweep('mahog',[(p[0],p[1],.90) for p in ed],[(-.14,0),(.015,0),(.035,.022),(.037,.06),(.015,.092),(-.02,.105)] if q else [(-.1,0),(.035,.0),(.02,.10)],closed=True); add('dark',[(p[0]*.97,p[1]*.97,.90) for p in ed],[tuple(range(len(ed)))],[[(0,0)]*len(ed)])
    for s in(-1,1):
        lathe('mahog',[(r_,.165+(z-.165)*.883) for r_,z in FL] if q else [(.07,.92),(.045,.17)],(s*.70,.67,0),12 if q else 5); castor(s*.70,.67) if q else None; sabre('mahog',s*.536,-.82,.93) if q else tube('mahog',[(s*.536,-.74,.92),(s*.55,-.84,.46),(s*.60,-1.05,0)],[.085,.065,.055],4,cap=False)
    if q:
        tube('gimp',[sh(d,H(d)-.055,.012) for d in A],.012,4,cap=False); tube('gimp',[sh(d,H(d)-.055,-.205) for d in A],.012,4,cap=False); tube('gimp',[sh(d,ZB+.022,.018) for d in A],.011,4,cap=False)
def easy(nm,hw,ht,wing,q):
    """fully covered high backed chair or settee, half width hw, height ht"""
    GRP[0]='i_'+nm+('' if q else '~')
    SP=[(-.88,.96),(.82,.96),(.86,1.55),(.875,1.90),(.83,2.03),(.70,2.09),(.40,2.12),(.10,2.18),(-.08,2.30),(-.20,2.52),(-.29,2.84),(-.40,3.06),(-.58,3.18),(-.86,3.24),(-1.10,3.24),(-1.19,3.12)] if wing else [(-.88,.96),(.82,.96),(.86,1.55),(.87,1.84),(.80,1.99),(.64,2.05),(.25,2.02),(-.18,2.03),(-.46,2.14),(-.66,2.38),(-.80,2.66),(-.92,ht-.05),(-1.08,ht-.03),(-1.15,ht-.12)]
    if not q: SP=[SP[i] for i in((0,1,3,5,8,10,13,15) if wing else (0,1,3,5,8,11,13))]
    for s in(-1,1): slabp('tap',WX(s*(hw-.12),s),SP,-.12,.12,.075 if q else .03,sc=SCT,k=3 if q else 1)
    nx=(10 if hw<1.5 else 20) if q else 3; X=(hw-.17)*np.sin(np.linspace(-1,1,nx+1)*1.22)/math.sin(1.22) if q else np.linspace(-(hw-.17),hw-.17,nx+1); cr=lambda x,z:z+(.075*(1-(x/hw)**2)-.115*max(0,(abs(x)-hw+.50)/.33)**2)*max(0,(z-.96)/(ht-.96))**2
    OU=[(-.90,.97),(-.96,1.5),(-1.05,2.1),(-1.14,ht-.42),(-1.19,ht-.12),(-1.165,ht-.035)]; IN=[(-1.165,ht-.035),(-1.10,ht),(-.98,ht-.02),(-.90,ht-.13),(-.80,ht-.5),(-.70,min(2.15,ht-.75)),(-.60,1.75),(-.60,1.40)]
    if not q: OU=OU[::5]+[]; IN=[IN[0],IN[2],IN[-1]]
    s1=np.r_[0,np.cumsum([math.dist(OU[i],OU[i+1]) for i in range(len(OU)-1)])]; s2=np.r_[0,np.cumsum([math.dist(IN[i],IN[i+1]) for i in range(len(IN)-1)])]
    grid('tap',[[(x,y,cr(x,z)) for y,z in OU] for x in X],[[(x/SCT[0],(.97+l)/SCT[1]) for l in s1] for x in X]); grid('tap',[[(x,y+(.05*math.cos(x/hw*1.5) if 0<i<len(IN)-1 else 0),cr(x,z)) for i,(y,z) in enumerate(IN)] for x in X],[[(x/SCT[0],(1.4+s2[-1]-l)/SCT[1]) for l in s2] for x in X])
    for x in(X[0],X[-1]): pf=[(y,cr(x,z)) for y,z in OU+IN[1:]]; add('tap',[(x,y,z) for y,z in pf],[tuple(range(len(pf)))],[[(y/SCT[0],z/SCT[1]) for y,z in pf]])
    soft('tap',-(hw-.16),hw-.16,-.78,.90,1.06,1.54,ex=8.*max(1,hw/1.1),nx=(8 if hw<1.5 else 16) if q else 3,ny=9 if q else 3); rect('tap',WY(.835,1),-(hw-.2),hw-.2,.97,1.25,sc=SCT); box('dark',-(hw-.1),hw-.1,-.84,.80,.965,.985)
    lg=[-(hw-.16),hw-.16]+([0] if hw>1.5 else [])
    for x in lg:
        lathe('mahog',FL if q else [(.07,1.0),(.045,.17)],(x,.72,0),12 if q else 5); castor(x,.72) if q else None; sabre('mahog',x,-.80) if q else tube('mahog',[(x,-.72,1.),(x,-1.0,0)],.055,4,cap=False)
    if q:
        for s in(-1,1): x=s*(hw-.12); box('mahog',x-.055,x+.055,.84,.895,.97,1.88); tube('mahog',[(x,.80,1.93),(x,.905,1.93)],.085,14); tube('mahog',[(x,.905,1.93),(x,.925,1.93)],[.045,.02],10); e=s*(hw-.165); tube('gimp',[(e,y-.012,z) for y,z in OU],.013,4,cap=False)
        tube('gimp',[(x,-1.185,cr(x,ht-.05)) for x in X],.013,4,cap=False); tube('gimp',[(-(hw-.02),.80,.975),(-(hw-.02),-.86,.975),(-(hw-.1),-.925,.975),(hw-.1,-.925,.975),(hw-.02,-.86,.975),(hw-.02,.80,.975)],.013,4,cap=False)
def tclo(q):   # small square table under a green cloth
    GRP[0]='i_tcl'+('' if q else '~'); n=48 if q else 12; h=1.10; z=2.44; rows=6 if q else 2; P=[];U=[]
    for i in range(n+1):
        a=2*np.pi*i/n; ca,sa=math.cos(a),math.sin(a); r=h/max(abs(ca),abs(sa)); r=min(r,h*1.33); c=abs(math.sin(2*a))**5; near=abs(math.sin(2*a)); fold=math.exp(-((near-.80)/.12)**2); drop=.40+.20*c; K=(0,.2,.4,.6,.8) if q else (0,.6); row=[(ca*r*k,sa*r*k,z) for k in K]+[(ca*(r-.03),sa*(r-.03),z)]; uv=[(ca*r*k,sa*r*k) for k in K]+[(ca*r,sa*r)]
        for j in range(1,rows+1): t=j/rows; o=.012+.02*t+.105*c*t**.8-.055*fold*t; row.append((ca*(r+o),sa*(r+o),z-.02-drop*t)); uv.append((ca*(r+drop*t),sa*(r+drop*t)))
        P.append(row); U.append(uv)
    grid('baize',P,U)
    for x in(-1,1):
        for y in(-1,1): lathe('mahog',[(.075,2.3),(.075,1.9),(.05,1.88),(.075,1.84),(.05,1.80),(.072,1.6),(.050,.42),(.066,.38),(.045,.34),(.04,.17)] if q else [(.07,2.3),(.045,.0)],(x*.90,y*.90,0),10 if q else 5); castor(x*.90,y*.90) if q else None
    box('mahog',-.97,.97,-.97,.97,2.02,2.30) if q else None
def trnd(q):   # round polished table
    GRP[0]='i_trd'+('' if q else '~'); n=40 if q else 14; grid('mahog',[[(r*math.cos(a),r*math.sin(a),2.44) for r in((0,.3,.6,.9,1.2) if q else (0,1.2))] for a in np.linspace(0,2*np.pi,n+1)],[[(r*math.cos(a)/4+.31,r*math.sin(a)/2+.4) for r in((0,.3,.6,.9,1.2) if q else (0,1.2))] for a in np.linspace(0,2*np.pi,n+1)]); lathe('mahog',[(1.20,2.44),(1.235,2.425),(1.25,2.40),(1.225,2.375),(1.20,2.36),(1.02,2.35),(1.02,2.12),(1.0,2.10),(.96,2.10)],(0,0,0),40 if q else 14)
    for k in range(4):
        a=(k+.5)*np.pi/2; x,y=.93*math.cos(a),.93*math.sin(a); lathe('mahog',[(.085,2.36),(.085,2.05),(.055,2.03),(.080,1.99),(.055,1.95),(.075,1.72),(.05,.44),(.068,.40),(.046,.36),(.04,.17)] if q else [(.08,2.36),(.045,0)],(x,y,0),12 if q else 5); castor(x,y) if q else None
    if q: ring('mahog',lambda u,v,d:(u,v,2.44+d),[(1.0*math.cos(a),1.0*math.sin(a)) for a in np.linspace(0,2*np.pi,33)[:-1]],[(0,0),(.006,.004),(.02,.004),(.026,0)])
def wri():   # writing table: sitter at -y, wall at +y; stationery case and lamp at the back
    GRP[0]='i_wri'; m='mahog'; S=lambda a,b:[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)]
    sweep(m,S(2.1,.98),[(-.2,2.36),(0,2.36),(.03,2.38),(.035,2.42),(.015,2.455),(-.10,2.46)],closed=True); rect('leather',lambda u,v,d:(u,v,2.455+d),-2.0,2.0,-.88,.88); ring(m,lambda u,v,d:(u,v,2.455+d),R(-2.02,2.02,-.90,.90),[(-.02,.006),(0,.008),(.03,.0)])
    box(m,-2.0,2.0,-.88,.88,2.0,2.36,skip='+z'); F=WY(-.88,-1)
    for c in(-1.0,1.0): ring(m,F,R(c-.88,c+.88,2.05,2.31),[(0,0),(.01,.016),(.03,.018),(.045,.006)]); [tube('brass',[(c+q,-.89,2.18),(c+q,-.93,2.18),(c+q,-.94,2.18),(c+q,-.975,2.18),(c+q,-.98,2.18)],[.02,.016,.038,.036,.0],10,cap=False) for q in(-.45,.45)]
    for x in(-1.9,1.9):
        for y in(-.78,.78): sq(m,(x,y,0),2.0,2.36,.19); lathe(m,[(.095,2.0),(.06,1.98),(.09,1.94),(.06,1.90),(.066,1.86),(.088,1.62),(.055,.46),(.075,.42),(.05,.37),(.042,.17)],(x,y,0),14,mod=lambda a,k:1-.07*abs(math.sin(5*a)) if 4<=k<=6 else 1); castor(x,y)
    # case for paper and envelopes
    box(m,-.72,.72,.42,.90,2.46,2.54); [box(m,x-.02,x+.02,.45,.90,2.54,3.02) for x in(-.70,-.24,.24,.70)]; box(m,-.72,.72,.86,.90,2.54,3.20); box(m,-.74,.74,.42,.92,3.02,3.07)
    for x,w in((-.47,.34),(.0,.38),(.47,.34)):
        for k in range(4): KEEP.add(CID[0]); box('paper',x-w/2,x+w/2,.56+k*.07,.575+k*.07,2.54,2.86+.03*k)
    slab('leather',lambda u,v,d:(u,v,2.456+d),-.80,.80,-.80,.10,0,.016); rect('paper',lambda u,v,d:(u,v,2.456+d),-.68,.68,-.77,.07,.018); [box('ink',x-.055,x+.055,.20,.31,2.46,2.55) for x in(-.95,.95)]; [lathe('brass',[(.05,2.55),(.055,2.57),(.03,2.60),(0,2.61)],(x,.255,0),10) for x in(-.95,.95)]; tube('ink',[(-1.12,.05,2.475),(-.80,-.30,2.475)],.012,5)
    # lamp
    lathe('brass',[(0,3.07),(.20,3.07),(.20,3.10),(.15,3.13),(.09,3.16),(.05,3.22),(.045,3.30),(.085,3.38),(.095,3.46),(.05,3.56),(.03,3.62),(.045,3.66),(.026,3.70),(.022,4.12),(.045,4.14),(.045,4.22),(0,4.22)],(0,.66,0),16); th=np.linspace(0,2*np.pi,25)
    grid('shadeg',[[(r*math.cos(a),.66+r*math.sin(a),z) for r,z in((.51,4.30),(.50,4.325),(.10,4.68),(.06,4.72))] for a in th],[[(0,0)]*4]*25); grid('shadei',[[(r*math.cos(a),.66+r*math.sin(a),z) for r,z in((.50,4.30),(.49,4.318),(.09,4.665))] for a in th],[[(0,0)]*3]*25); tube('brass',[(0,.66,4.66),(0,.66,4.78)],[.055,.02],10); ball('bulb',(0,.66,4.36),(.075,.075,.10),n=7,m=12)
def twot():   # two-tier side table by the bookcase, long side to the room
    GRP[0]='i_tt'; m='mahog'; S=lambda a,b:[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)]
    for z in(2.48,1.16): sweep(m,S(1.45,.62),[(-.62,z+.08),(-.10,z+.08),(-.06,z+.11),(0,z+.12),(.025,z+.09),(.02,z+.04),(-.03,z),(-.62,z)],closed=True)
    box(m,-1.38,1.38,-.56,.56,2.18,2.50,skip='+z'); F=WY(-.56,-1); [ring(m,F,R(c-.62,c+.62,2.22,2.45),[(0,0),(.01,.014),(.03,.016),(.045,.004)]) for c in(-.68,.68)]; [tube('brass',[(c,-.57,2.335),(c,-.61,2.335),(c,-.62,2.335),(c,-.65,2.335),(c,-.655,2.335)],[.018,.014,.034,.032,0],9,cap=False) for c in(-.68,.68)]
    for x in(-1.33,1.33):
        for y in(-.50,.50): sq(m,(x,y,0),2.18,2.50,.13); lathe(m,[(.065,2.18),(.045,2.16),(.066,2.12),(.045,2.08),(.055,2.02),(.066,1.80),(.045,1.44),(.062,1.40),(.045,1.36),(.062,1.30),(.062,1.10),(.045,1.06),(.06,.90),(.036,.40),(.052,.36),(.036,.32),(.034,.17)],(x,y,0),12); castor(x,y)
def books_():
    GRP[0]='i_bkr'; box('bookc',-.24,.24,-.33,.33,.0,.012); box('bookc',-.24,.24,-.33,.33,.10,.112); box('bookc',-.245,-.225,-.33,.33,0,.112); box('bookt',-.225,.225,-.315,.315,.012,.10); GRP[0]='i_bkg'; box('bookg',-.21,.21,-.30,.30,.0,.012); box('bookg',-.21,.21,-.30,.30,.13,.142); box('bookg',-.215,-.195,-.30,.30,0,.142); box('bookt',-.195,.195,-.285,.285,.012,.13)
    GRP[0]='i_pap'; [quad('paper',[(a*.33+b*.05*k,b*.45-a*.05*k,.004+.004*k) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,0),(1,0),(1,1),(0,1)]) for k in range(3)]
chair(1); chair(0); easy('wing',1.10,3.30,1,1); easy('wing',1.10,3.30,1,0); easy('sett',2.62,2.93,0,1); easy('sett',2.62,2.93,0,0); tclo(1); tclo(0); trnd(1); trnd(0); wri(); twot(); books_(); GRP[0]='main'
# where things stood: the starboard half of the middle is read off the photograph, the rest follows its pattern
CH=[];WG=[];SE=[];TC=[];TR=[];WT=[];BK=[]
def group(kind,x,y,a,r=1.62,skip=(),twist=(6,-5,4,-7)):
    (TC if kind=='c' else TR).append((x,y,0,a)); 
    for k in range(4):
        if k in skip: continue
        t=math.radians(a+k*90+twist[k]); p=(x+r*math.cos(t),y+r*math.sin(t)); CH.append((*p,0,face(p,(x,y))+twist[(k+1)%4]))
    BK.append((x,y,a))
group('c',14.95,-378.35,47,1.66); CH[0]=(16.11,-376.87,0,137.1); CH[1]=(14.26,-376.83,0,-133.); group('c',9.55,-369.15,25,1.56); group('r',2.35,-370.45,40,1.72); group('c',9.25,-387.35,65,1.60); group('r',-4.75,-370.2,52,1.72)
group('c',-15.2,-377.2,40,1.66); group('c',-9.5,-368.9,63,1.56); group('c',-9.3,-387.3,30,1.60); group('r',-16.9,-369.4,42,1.72); group('c',17.0,-388.2,45,1.62); group('c',-17.0,-388.0,38,1.62); group('r',4.05,-389.6,45,1.72,skip=(2,)); group('r',-5.0,-389.5,45,1.72,skip=(0,))
SE+=[(8.35,-378.3,0,90),(-9.65,-378.3,0,90),(28.14,-381.8,0,90),(-28.14,-381.8,0,-90),(18.9,-399.54,0,0),(-18.9,-399.54,0,0)]; TR+=[(4.75,-378.7,0,20),(-13.35 if 0 else -5.0,-378.6,0,10)]
WG+=[(5.9,-375.75,0,176),(5.7,-381.55,0,8),(2.15,-378.9,0,-82),(-6.0,-375.8,0,184),(-5.8,-381.5,0,-6),(-2.35,-378.6,0,80),(28.02,-377.3,0,96),(-28.02,-377.3,0,-94),(27.6,-364.1,0,118),(-27.6,-364.1,0,-118)]
WT+=[(28.32,-372.8,0,-90),(-28.32,-372.8,0,90),(22.83,-395.2,0,-90),(-22.83,-395.2,0,90),(6.7,-396.76,0,180),(-6.7,-396.76,0,180)]
for x,y,_,d in WT: t=math.radians(d); p=(x+math.sin(t)*1.55*1,y-math.cos(t)*1.55); CH.append((*p,0,d))
BK=[b for b in BK if b[:2] not in((-9.3,-387.3),(-16.9,-369.4))]; TC.sort(key=lambda t:t[0]!=-9.3); TR.sort(key=lambda t:t[0]!=-16.9)
INST.update(chair=CH,wing=WG,sett=SE,tcl=TC,trd=TR,wri=WT,tt=[(7.15,-364.35,0,0),(-7.15,-364.35,0,0)])
INST['bkr']=[(x+.35*math.cos(a),y+.35*math.sin(a),2.445,a*57+20) for x,y,a in BK[::2]]+[(4.6,-378.5,2.445,35),(-7.5,-364.3,2.60,80),(-1.2,-362.7,2.655,95)]; INST['bkg']=[(x-.3,y+.25,2.445,a+100) for x,y,a in BK[1::2]]+[(6.8,-364.4,2.60,12),(1.4,-362.75,2.655,82)]; INST['pap']=[(x+.25,y-.3,2.445,a+15) for x,y,a in BK[::3]]+[(-5.1,-378.4,2.445,60),(7.9,-364.2,2.60,75)]
for nm,b in dict(chair=[(-.92,.92,-1.08,.82,0,2.6)],wing=[(-1.08,1.08,-1.15,.9,0,3.2)],sett=[(-2.6,2.6,-1.12,.9,0,2.8)],tcl=[(-1.05,1.05,-1.05,1.05,0,2.44)],trd=[(-1.0,1.0,-1.0,1.0,0,2.44)],wri=[(-2.1,2.1,-.95,.95,0,3.0)],tt=[(-1.45,1.45,-.62,.62,0,2.6)]).items(): solid(nm,b)
# ---- ceiling lamps: a white leaf holder and a bare frosted globe
for q in(1,0):
    GRP[0]='i_clamp'+('' if q else '~'); lathe('cmould',[(.0,0),(.275,0),(.285,-.02),(.265,-.045),(.20,-.06)],(0,0,0),28 if q else 10); lathe('cmould',[(.19,-.055),(.215,-.10),(.21,-.17),(.165,-.235),(.13,-.25),(.12,-.29),(0,-.29)] if q else [(.2,-.05),(.2,-.18),(.12,-.29)],(0,0,0),60 if q else 9,mod=(lambda a,k:1+(.07*math.cos(12*a) if 0<k<4 else 0)) if q else None); lathe('brass',[(.085,-.28),(.085,-.33),(.07,-.34)],(0,0,0),12 if q else 6); ball('bulb',(0,0,-.475),(.155,.155,.155),n=12 if q else 6,m=20 if q else 8)
GRP[0]='main'; LM=[(s*13.7,-362.3-3*k) for s in(-1,1) for k in range(13)]+[(s*4.7,-365.3-3*k) for s in(-1,1) for k in range(11)]; INST['clamp']=[(x,y,8.6,0) for x,y in LM]
for x,y in LM: lamp(x,y,7.72,82,(1,.86,.70),.16)
for x,y,_,d in WT: t=math.radians(d); lamp(x-math.sin(t)*.66,y+math.cos(t)*.66,4.25,14,(1,.80,.58),.08)
for nm in('win','winh'):
    for x,y,_,d in INST[nm]: t=math.radians(d); [lamp(x-math.sin(t)*2.3+math.cos(t)*u,y+math.cos(t)*2.3+math.sin(t)*u,5.2,24 if nm=='win' else 12,(1,.95,.86),.5) for u in(-1.2,1.2)]   # light thrown back on to the curtains
# ---- what is seen through the glass: the covered promenade and the two entrance halls, plain
for s in(-1,1):
    X=lambda a:s*a; rect('x_deck',lambda u,v,d:(u,v,.02),*sorted((X(30.2),X(45.6))),-402,-344); rect('x_white',lambda u,v,d:(u,v,8.5),*sorted((X(30.2),X(45.6))),-402,-344); F=WX(X(45.6),-s); wn=[(y-1.45,y+1.45,3.0,6.2) for y in np.arange(-400,-344,3.9)]; wallr('x_white',F,-402,-344,0,8.5,holes=wn); [slab('x_white',F,c-.05,c+.05,3.0,6.2,-.1,.06) for a,b,_,_ in wn for c in((a+b)/2,)]; [box('x_white',*sorted((X(30.2),X(45.6))),y-.2,y+.2,8.1,8.5) for y in np.arange(-399.8,-345,3)]
    for y in(-402,-344): rect('x_white',WY(y,1 if y<-360 else -1),*sorted((X(30.2),X(45.6))),0,8.5)
    if s<0 or 1: rect('x_white',WY(-388.6,-1),*sorted((X(24.6),X(30.2))),0,8.5); rect('x_deck',lambda u,v,d:(u,v,.02),*sorted((X(24.6),X(30.2))),-402,-388.5); rect('x_white',lambda u,v,d:(u,v,8.5),*sorted((X(24.6),X(30.2))),-402,-388.5)
    for y in(-363.8,-372.8,-381.8): lamp(s*31.6,y,4.95,520,(.90,.95,1.),4.2,'AREA',h=2.9,to=(s*20,y,3.6))
    lamp(s*26.2,-395.2,4.95,360,(.90,.95,1.),4.2,'AREA',h=2.9,to=(s*15,-395.2,3.6)); [lamp(s*45.2,y,4.8,1500,(.93,.97,1.),13,'AREA',h=3.4,to=(s*30,y,2.6)) for y in(-391.,-373.,-356.)]
for y0,y1,xx in((-357.55,-341.5,29.6),(-413.5,-401.45,24.1)):
    rect('x_tile',lambda u,v,d:(u,v,.01),-xx,xx,y0,y1); rect('x_white',lambda u,v,d:(u,v,8.5),-xx,xx,y0,y1); G=WY(y1,-1) if y0>-370 else WY(y0,1); rect('x_oak',G,-xx,xx,0,8.5); [slab('x_oak',G,x-.9,x+.9,3.,7.,0,.06) for x in np.arange(-xx+2,xx,2.6)]; [slab('x_oak',G,x-.9,x+.9,.5,2.5,0,.06) for x in np.arange(-xx+2,xx,2.6)]; [rect('x_oak',WX(s*xx,-s),y0,y1,0,8.5) for s in(-1,1)]
    for x in(-20,-7,7,20): ball('x_glow',(x,(y0+y1)/2,7.9),.17,n=6,m=10); lamp(x,(y0+y1)/2,7.2,620,(1,.86,.70),.3)
rect('x_tile',lambda u,v,d:(u,v,.01),-10,10,-401.5,-398.35); rect('x_white',lambda u,v,d:(u,v,8.5),-10,10,-401.5,-398.35)
EY=[(x,y,z) for x in(-28,-25,-19,-12.6,-7.9,-3,3,7.9,12.6,19,25,28) for y in(-386.5,-380.1,-374.4,-366.1,-359.3) for z in(1.3,4.8,6.7) if y<-363 or abs(x)>11]+[(x,y,z) for x in(-22.6,-20.5,-13,-8,-3,3,8,13,20.5,22.6) for y in(-392.6,-396.6) for z in(1.3,4.8,6.7)]+[(x,-400.2,z) for x in(-22,-16,-11.3,11.3,16,22) for z in(1.3,5.)]+[(0,-364.6,z) for z in(1.,4.,7.)]+[(x,-365,7.6) for x in(-3,3)]
c_=math.cos(math.radians(5.5)); PH=(24.82,-368.44,4.57)
VIEWS=dict(phs=(PH,(PH[0]-math.cos(.30),PH[1]-math.sin(.30),PH[2]),85.7),f116=((-20.9,-381.8,5.0),(-29.6,-381.8,4.75),50),gap=((-16,-392.5,5.4),(-24.1,-388.1,8.2),30),farc=((-22.6,-377.5,5.2),(-28.6,-381.,1.7),50),wing=((4.2,-377.4,5.0),(5.9,-375.9,2.4),58),wback=((12.6,-383.2,4.6),(8.2,-378.6,2.0),60),hallw=((14.5,-392.6,5.2),(17.5,-401,4.6),86),ph=(PH,(PH[0]-.955*c_,PH[1]-.296*c_,PH[2]+math.sin(math.radians(5.5))),75.4),win=((-23.6,-372.8,4.5),(-29.6,-372.8,4.35),58),book=((2.6,-373.6,5.1),(-.3,-362,4.1),62),aft=((3,-366,5.3),(-1.5,-398,4.3),80),recess=((-11,-392.,5.2),(-24,-397.5,4.2),74),fwd=((-16,-384,5.3),(4,-360,4.2),82),chairs=((13.6,-365.4,3.9),(9.8,-369.5,1.6),52),floor=((20,-384.5,5.2),(17.5,-381.5,0),60),door=((17.5,-365.5,5.),(12.5,-358,4.),62),desk=((-24.6,-370.,4.6),(-28.6,-373,2.9),52))
settle(EY)
if os.environ.get('FAR'):   # look at the light versions of the furniture from close by
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('library2',EY,VIEWS,[(0,-376.5,4.6),(18,-375,4.6),(-18,-392,4.6)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=32,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-32.5),fog=['#c3d3e0',.00052]))
