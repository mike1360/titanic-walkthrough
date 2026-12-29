"""Cafe Parisien, B Deck starboard, as Titanic had it in April 1912. Ship frame, feet, z = 0 at B Deck.
Walls, doors and windows from the later Titanic B Deck plan (see TITANIC-DIFFERENCES.md, turned into the ship frame) and White Star's own
plan of December 1911. Trellis, doors, ceiling, lamps, cane, fittings, and the shapes and places of the furniture from two photographs of
Titanic's own cafe, both taken from the after end, their cameras solved together: Harland and Wolff H1733 (R. Welch, March 1912, before the
carpet and the cushions were in; 42.37, -333.66, 5.05, its lens raised) and the finished room (Illustrated London News, 4 May 1912; 42.75, -334.91, 5.02).
Where the two differ the finished room is followed: plants, runner, cushions, one leaf of the after door shut."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
pi=math.pi; rs=np.random.default_rng(1912)
XI,XH,YA,YF=28.31,45.10,-339.20,-253.95; XS=44.49; HC,ZB=8.74,8.10; G0,G1,ZG=34.27,36.40,7.60; ZT=7.38   # inner wall, the ship's plating with the windows, after and forward walls; the face of the posts between the windows, .6 ft inside the plating; ceiling, beams; the boxed girder; top of the trellis
WP=(.80,.79,.74); GR=(.62,.65,.56)
mat('wall',WP,.55,lm=True,web=dict(k='paint')); mat('ground',GR,.6,lm=True,web=dict(k='paint')); mat('ceil',(.80,.79,.745),.55,lm=True); mat('trel',WP,.5,web=dict(k='paint',cut=2.6)); mat('mould',WP,.5,web=dict(k='paint',cut=2.6)); mat('door',(.54,.57,.48),.5,web=dict(k='paint',cut=.8))
mat('friz',tex='cp_friz.jpg',nrm='cp_friz_n.png',rough=.55,ns=1.,bakecol=(.70,.70,.64),web=dict(k='paint',cut=2.4))
mat('plank',tex='cp_plank.jpg',nrm='cp_plank_n.png',rough=.46,ns=.7,lm=True,bakecol=(.57,.49,.375)); mat('carpet',tex='cp_run.jpg',nrm='cp_run_n.png',rough=.9,ns=1.,lm=True,bakecol=(.225,.236,.165)); mat('edge',(.35,.34,.235),.9,lm=True,web=dict(k='pile'))
mat('ivy',tex='cp_ivy.png',rough=.42,alpha=True,two=True,bakecol=(.055,.115,.04),web=dict(cut=2.)); mat('vine',(.13,.085,.045),.8,web=dict(k='wood'))
mat('wicker',tex='cp_cane.png',nrm='cp_cane_n.png',rough=.48,ns=.8,alpha=True,two=True,bakecol=(.73,.65,.50),web=dict(cut=.9)); mat('couch',tex='cp_cush.jpg',nrm='cp_cush_n.png',rough=.9,ns=.6,bakecol=(.036,.068,.036),web=dict(cut=.6)); mat('pipe',(.020,.045,.022),.7,web=dict(k='cloth'))
mat('twood',tex='cp_oak.jpg',nrm='r_oak_n.png',rough=.46,ns=.3,bakecol=(.66,.545,.375),web=dict(k='wood')); mat('tleg',(.66,.545,.375),.48,web=dict(k='wood')); mat('ttop',(.215,.230,.192),.70,web=dict(k='stone',cut=.5,env=.5)); mat('oakm',(.58,.485,.345),.46,web=dict(k='wood')); mat('oakd',(.150,.082,.040),.32,web=dict(k='varnish',cut=1.6)); mat('dark',(.014,.012,.012),.7); mat('slot',(.17,.17,.155),.6); mat('block',(.35,.33,.30),.9,web=dict(noexport=True))
mat('brass',(.90,.69,.35),.34,.78,web=dict(k='metal',env=1.7)); mat('grat',tex='cp_grat.jpg',nrm='cp_grat_n.png',rough=.5,ns=.6,bakecol=(.24,.21,.16),web=dict(k='iron')); mat('gril',tex='cp_gril.jpg',nrm='cp_gril_n.png',rough=.5,ns=.8,bakecol=(.17,.125,.075),web=dict(k='wood')); mat('white',(.78,.775,.73),.5,web=dict(k='paint')); mat('bulb',(1,.86,.66),.3,emit=3.2); mat('mirror',(.66,.67,.66),.03,1.); mat('chinaw',(.84,.83,.80),.15); mat('chinap',tex='ra_plate.jpg',rough=.12,bakecol=(.78,.77,.70),web=dict(k='glaze',cut=9.,sharp=60)); mat('gilt',(.72,.50,.20),.28,1.)
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('lace',tex='cp_net.png',rough=.9,alpha=True,two=True,bakecol=(.44,.42,.37),web=dict(k='linen',cut=1.2)); mat('inside',(1,1,1),.6,tex='cp_inside.jpg',emit=.34,web=dict(glow=False)); mat('steel',WP,.5,web=dict(k='paint',cut=.8))
# ---------------- helpers
def sgn(F,u=0.,v=0.): a=np.array(F(u,v,0.),float); return 1 if np.dot(np.cross(np.array(F(u+.01,v,0.))-a,np.array(F(u,v+.01,0.))-a),np.array(F(u,v,1.))-a)>0 else -1
def bat(m,F,P,w,d0,d1,closed=False,edge=True):
    """a batten of width w standing from d0 to d1 off wall F along the flat path P [(u,v)]"""
    P=np.array(P,float); n=len(P); D=(np.roll(P,-1,0)-P) if closed else np.diff(P,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]+1e-9; N=np.c_[-D[:,1],D[:,0]]; a,b=(np.roll(N,1,0),N) if closed else (np.r_[N[:1],N],np.r_[N,N[-1:]]); q=a+b; q/=np.linalg.norm(q,axis=1)[:,None]+1e-9; q/=np.clip((q*b).sum(1),.4,1)[:,None]
    if closed: P=np.r_[P,P[:1]]; q=np.r_[q,q[:1]]
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; pr=((-.5,d0),(-.5,d1),(.5,d1),(.5,d0)) if edge else ((-.5,d1),(.5,d1)); KEEP.add(CID[0]); grid(m,[[F(p[0]+t[0]*w*s,p[1]+t[1]*w*s,d) for s,d in pr] for p,t in zip(P,q)],[[(x/4,j*.02) for j in range(len(pr))] for x in l],flip=sgn(F,*P[0])<0)
def clipl(p,q,a,b,c,e):
    t0,t1=0.,1.; d=(q[0]-p[0],q[1]-p[1])
    for k,(lo,hi) in enumerate(((a,b),(c,e))):
        if abs(d[k])<1e-9:
            if not lo<=p[k]<=hi: return None
            continue
        x,y=sorted(((lo-p[k])/d[k],(hi-p[k])/d[k])); t0,t1=max(t0,x),min(t1,y)
    return None if t1-t0<.03 else [(p[0]+d[0]*t0,p[1]+d[1]*t0),(p[0]+d[0]*t1,p[1]+d[1]*t1)]
def xlat(m,F,a,b,c,e,step=.5,sl=1.6,w=.055,d=.03,keep=None):
    """diagonal lattice filling a rectangle, one set of battens lying over the other"""
    h=(b-a)*sl; n=int((e-c+h)/step)+2
    for s,d0 in((1,d),(-1,d+.035)):
        for k in range(n):
            v=c-h+(k+.5)*step if s>0 else c+(k+.5)*step; L=clipl((a,v),(b,v+s*h),a,b,c,e)
            if L is None: continue
            if keep is None: bat(m,F,L,w,d0,d0+.035); continue
            q=np.linspace(0,1,15); P=[(L[0][0]+(L[1][0]-L[0][0])*t,L[0][1]+(L[1][1]-L[0][1])*t) for t in q]; ok=[keep(*p) for p in P]; i=0
            while i<14:
                j=i
                while j<14 and ok[j] and ok[j+1]: j+=1
                if j>i: bat(m,F,[P[i],P[j]],w,d0,d0+.035)
                i=max(j,i+1)
arcpts=lambda u,v,r,a0,a1,n,ry=None:[(u+r*math.cos(t),v+(ry or r)*math.sin(t)) for t in np.linspace(a0,a1,n)]
def oval(m,F,u,v,a,b,w=.05,d0=.03,d1=.075,n=16): bat(m,F,arcpts(u,v,a,0,2*pi,n+1,b)[:-1],w,d0,d1,closed=True)
def hdisc(m,x,y,z,r,n=16,up=True): add(m,[(x+r*math.cos(t),y+r*math.sin(t),z) for t in np.linspace(0,2*pi,n+1)[:-1]],[tuple(range(n)) if up else tuple(range(n))[::-1]],[[(0,0)]*n])
def rbox(m,F,a,b,c,e,d0,d1,r=.05):   # board with softened front edges
    grid(m,[[F(u,v,d) for u,v,d in row] for row in(((a,c,d0),(b,c,d0),(b,e,d0),(a,e,d0),(a,c,d0)),((a,c,d1-r),(b,c,d1-r),(b,e,d1-r),(a,e,d1-r),(a,c,d1-r)),((a+r,c+r,d1),(b-r,c+r,d1),(b-r,e-r,d1),(a+r,e-r,d1),(a+r,c+r,d1)))],[[(0,0),(1,0),(1,1),(0,1),(0,0)]]*3); rect(m,F,a+r,b-r,c+r,e-r,d1)
# ---------------- climbing plants: thin stems trained up the battens, with open sprigs and single leaves held off them at their own angles
def card(F,uv,u,v,an,w,l,d,ti,ro,fo):
    """a leaf or sprig that starts at (u,v) on the wall and grows l long in the direction an (0 = up); ti: how fast it leaves the wall, ro: roll about its own length, fo: fold along the midrib"""
    x0,x1,y0,y1=uv; c,s=math.cos(an),math.sin(an); m=rs.random()<.5; A=(-.5,0,.5) if fo else (-.5,.5)
    grid('ivy',[[F(u+a*w*c+b*l*s,v-a*w*s+b*l*c,max(.035,d+b*l*ti+a*w*ro-(abs(a)-.25)*w*fo)) for b in(0,1)] for a in A],[[(x0+(.5+(-a if m else a))*(x1-x0),y0+b*(y1-y0)) for b in(0,1)] for a in A])
def sprig(F,u,v,an,l,d,ti,ro): k=rs.integers(0,8); card(F,(k%4*.25,k%4*.25+.25,.75-k//4*.25,1-k//4*.25),u,v,an,l,l,d,ti,ro,.16)
def shoot(F,u,v,an,l,d): k=rs.integers(0,4); card(F,(k*.25,k*.25+.25,0,.25),u,v,an,l,l,d,rs.uniform(.05,.3),rs.normal(0,.15),0)
def leaf1(F,u,v,an,l,d,ti,ro): k=rs.integers(0,16); card(F,(k%8*.125,k%8*.125+.125,.375-k//8*.125,.5-k//8*.125),u,v,an,l,l,d,ti,ro,.30 if rs.random()<.5 else 0)
def rope(F,P,w=.30,den=1.,d=.10,lim=None,fl=1.):
    """ivy trained along the path P [(u,v)] from root to tip: larger, darker leaves gathered towards the top, smaller ones and gaps below; lim: keep within these u; fl: 1 loose, less lies flatter on the wall"""
    Q=crom([(u,v,0) for u,v in P],8)[:,:2]; l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))]; T=l[-1]; at=lambda s:(float(np.interp(s,l,Q[:,0])),float(np.interp(s,l,Q[:,1]))); tube('vine',[F(*at(s),d-.02+.015*math.sin(s*3)) for s in np.linspace(0,T,max(3,int(T*1.6)))],.018,3); cl=lambda u:u if lim is None else min(max(u,lim[0]),lim[1]); ph=rs.uniform(0,6)
    def dr(s): a,b=at(max(0,s-.1)),at(min(T,s+.1)); return math.atan2(b[0]-a[0],b[1]-a[1])
    thin=lambda s:.5+.5*math.sin(s*2.1+ph)*(s<T*.8)   # leaves come in tufts, with bare battens between
    for i in range(int(T/.27*den)):
        s=T*(i+rs.random())/max(1,int(T/.27*den)); 
        if rs.random()>.62+.38*thin(s): continue
        c=at(s); g=1+.30*(s>T*.72); sd=1 if i%2 else -1; sprig(F,cl(c[0]),c[1],dr(s)+sd*rs.uniform(.25,1.25),rs.uniform(.46,.68)*g,d+rs.uniform(-.01,.05)*fl,rs.uniform(.03,.34)*fl,rs.normal(0,.22)*fl)
    for i in range(int(T/.115*den)):
        s=T*rs.random()**.82
        if rs.random()>.55+.45*thin(s): continue
        c=at(s); g=1+.35*(s>T*.72); leaf1(F,cl(c[0]+rs.normal(0,w*.5)),c[1]+rs.normal(0,.1),rs.choice([pi,pi,0])+rs.normal(0,.85),rs.uniform(.15,.25)*g,d+rs.uniform(.03,.15)*fl,rs.uniform(-.1,.55)*fl,rs.normal(0,.35)*fl)
    c=at(T); [shoot(F,cl(c[0]),c[1]-.15,dr(T)+rs.normal(0,.5),rs.uniform(.5,.85),d+.02) for _ in range(2)]
def ivy(F,u0,u1,z0,z1,top=.9,gap=.56,den=1.,d=.10,fl=1.):
    """a panel planted with one stem every gap feet or so, wandering a little and each stopping at its own height"""
    w=u1-u0; n=max(1,round(w/gap))
    for i in range(n):
        u=u0+w*(i+.5)/n; h=z1-top*rs.random()**1.2; a,ph,dr_=min(.17,w/n*.38),rs.uniform(0,6),rs.normal(0,.05); rope(F,[(min(max(u+a*math.sin(z*1.05+ph)+dr_*z,u0+.06),u1-.06),z) for z in np.linspace(z0,h,max(3,int((h-z0)/.9)))],min(.34,w/n*.8),den,d,(u0+.02,u1-.02),fl)
# ---------------- the inner wall with its bay. u runs along the wall face, forward; BC is the face of the bay
BC=crom([(28.31,-325.0),(28.42,-324.2),(28.80,-323.45),(29.40,-322.4),(29.97,-321.2),(30.42,-319.85),(30.72,-318.2),(30.86,-316.6),(30.85,-315.9),(30.74,-314.35),(30.47,-313.0),(30.04,-311.65),(29.46,-310.45),(28.85,-309.45),(28.45,-308.85),(28.31,-308.1)],3)
bl=np.r_[0,np.cumsum(np.hypot(*np.diff(BC[:,:2],axis=0).T))]; bT=np.gradient(BC[:,:2],axis=0); bT/=np.linalg.norm(bT,axis=1)[:,None]; BL=bl[-1]
def FB(u,v,d): x,y=np.interp(u,bl,BC[:,0]),np.interp(u,bl,BC[:,1]); tx,ty=np.interp(u,bl,bT[:,0]),np.interp(u,bl,bT[:,1]); k=math.hypot(tx,ty); return (x+ty/k*d,y-tx/k*d,v)
FI=WX(XI,1); FA=WY(YA,1); FF=WY(YF,-1); FH=WX(XS,-1)
def wl(m,F,us,v0,v1,holes=()):   # wall in upright strips, for flat and curved walls alike
    us=sorted({*us,*[x for h in holes for x in h[:2] if us[0]<x<us[-1]]});
    for a,b in zip(us,us[1:]):
        hs=sorted([h for h in holes if h[0]<(a+b)/2<h[1]],key=lambda h:h[2]); z=v0
        for h in hs: rect(m,F,a,b,z,h[2],0) if h[2]-z>.01 else None; z=h[3]
        rect(m,F,a,b,z,v1,0) if v1-z>.01 else None
def steps(a,b,s): n=max(1,round((b-a)/s)); return list(np.linspace(a,b,n+1))
def rr(a,b,c,e,r,n=5):   # rounded rectangle, anticlockwise
    P=[]; [P.extend([(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(q,q+pi/2,n)]) for x,y,q in((b-r,c+r,-pi/2),(b-r,e-r,0),(a+r,e-r,pi/2),(a+r,c+r,pi))]; return P
def holed(m,F,a,b,c,e,P,d=0.):   # face of a wall round a rounded opening P (as rr makes it), out to the rectangle a b c e
    n=len(P)//4; K=[(b,c),(b,e),(a,e),(a,c)]
    for q in range(4):
        S=P[q*n:(q+1)*n]; k=K[q]; add(m,[F(*k,d)]+[F(*p,d) for p in S],[(0,i+1,i+2) for i in range(n-1)],[[(x/4,y/2) for x,y in(k,S[i],S[i+1])] for i in range(n-1)]); p,r_=S[-1],P[((q+1)*n)%len(P)]; k2=K[(q+1)%4]; add(m,[F(*k,d),F(*p,d),F(*r_,d),F(*k2,d)],[(0,1,2,3)],[[(x/4,y/2) for x,y in(k,p,r_,k2)]])
WZ=(3.42,6.84)
def ledge(F,a,b,z,n=9):   # in the bay the flat face round a window is a chord of the curved wall: this closes the slit at its foot
    A,B=np.array(F(a,0,0),float),np.array(F(b,0,0),float); T=np.linspace(0,1,n); Q=[(A+(B-A)*t,np.array(F(a+(b-a)*t,0,0),float)) for t in T]
    if max(np.hypot(*(p-q)[:2]) for p,q in Q)>.004: KEEP.add(CID[0]); NOFLIP.add(CID[0]); grid('mould',[[(p[0],p[1],z),(q[0],q[1],z)] for p,q in Q],[[(0,0)]*2]*n,flip=True)
def bigwin(F,c):
    """brass framed window of three lights, 5 ft 10 in by 3 ft 5 in over all, each light in its own round cornered recess"""
    z0,z1=WZ
    for a,b,n in((-2.92,-1.90,1),(-1.05,1.05,3),(1.90,2.92,1)):
        a+=c; b+=c; o=rr(a-.20,b+.20,z0-.18,z1+.20,.42); f=rr(a-.03,b+.03,z0-.03,z1+.03,.10); lo=a-.20-(.225 if n==3 else .25); hi=b+.20+(.225 if n==3 else .25); holed('wall',F,lo,hi,z0-.46,ZT,o); ledge(F,lo,hi,z0-.46); ring('mould',F,o,[(-.16,0),(-.16,.045),(-.10,.075),(-.02,.045),(0,.0),(0,-.03)]); m=len(o); KEEP.add(CID[0]); grid('mould',[[F(*p,-.02),F(*[p[i]*.35+q[i]*.65 for i in(0,1)],-.24),F(*q,-.27)] for p,q in zip(o+o[:1],f+f[:1])],[[(0,0)]*3]*(m+1),flip=sgn(F,c,5)<0)
        frame('white',F,a,b,z0,z1,[(-.03,-.27),(-.03,-.22),(.055,-.22),(.055,-.27)]); [bat('white',F,[(a+(b-a)*k/n,z0),(a+(b-a)*k/n,z1)],.055,-.27,-.225) for k in range(1,n)]; [bat('white',F,[(a,z0+(z1-z0)*k/3),(b,z0+(z1-z0)*k/3)],.055,-.27,-.229) for k in(1,2)]; rect('pane',F,a,b,z0,z1,-.262)
        nc=max(6,int((b-a)/.10)); us=np.linspace(a,b,nc+1)
        for s,(p,q) in enumerate(((a,b-(b-a)*.12),) if n==1 else ((a,a+(b-a)*.485),(a+(b-a)*.475,b-(b-a)*.09))): N_=max(5,int((q-p)/.055)); KEEP.add(CID[0]); NOFLIP.add(CID[0]); grid('lace',[[F(u,v,-.325+.028*math.sin((u-a)*30+s*2+.5*math.sin(v*1.4))*(1.15-.2*(v-z0)/3.4)) for v in(z0-.05,(z0+z1)/2,z1+.1)] for u in np.linspace(p,q,N_)],[[((u*1.35+s*.4)/2,1-(z1+.1-v+.04)/3.6*.995) for v in(z0-.05,(z0+z1)/2,z1+.1)] for u in np.linspace(p,q,N_)],flip=sgn(F,c,5)<0)
    U=np.linspace(c-3.3,c+3.3,13); KEEP.add(CID[0]); NOFLIP.add(CID[0]); grid('inside',[[F(u,v,-.42) for v in(z0-.25,z1+.25)] for u in U],[[((u-c+3.3)/6.6,t) for t in(0.,1.)] for u in U],flip=sgn(F,c,5)<0)
    return (c-3.37,c+3.37,z0-.46,ZT)
def apron(F,a,b,c=None,z1=2.90,L=()):
    """what fills the wall under a window. With c, as the photograph of March 1912 shows it under the bay window: slotted ventilators, a row of squares, a crossed lattice cut by a great wheel, squares at the foot. Without: a plain crossed panel"""
    f=lambda P,w=.055,d0=.02,d1=.07:bat('trel',F,P,w,d0,d1); X=steps(a,b,1.3); [f([(x,.42),(x,z1)],.09,0,.09) for x in(a+.045,b-.045)]
    if c is None:
        [f([(p,z),(q,z)],w,.0,.085) for z,w in((.46,.09),(.94,.065),(z1,.09)) for p,q in zip(X,X[1:])]; [f([(x,.50),(x,.92)],.05) for x in steps(a,b,.45)[1:-1]]; [xlat('trel',F,p,q,.97,z1-.04,.50,.82,.05,.015) for p,q in zip(X,X[1:])]; return
    zc,R1,R2,R3=1.50,.86,.44,.19; hf=lambda t:math.sqrt(max(0.,R1*R1-t*t)); xs=lambda s,k:np.arange(c+s*k,(b if s>0 else a)-s*.15,s*.44)
    for z,w in((.50,.10),(.97,.065),(1.93,.065),(2.40,.07),(z1-.02,.09)):
        for s,e in((a,c-hf(z-zc)),(c+hf(z-zc),b)): [f([(p,z),(q,z)],w,.0,.085) for p,q in zip(steps(s,e,1.1),steps(s,e,1.1)[1:])]
    for s in(-1,1):
        [f([(x,1.97),(x,2.37)],.05) for x in xs(s,1.39)]; f([(c+s*.95,1.96),(c+s*.95,2.37)],.07); [f([(x,.54),(x,min(.94,zc-hf(x-c)))],.05) for x in xs(s,.22)]; f([(c,.54),(c,zc-R1)],.05) if s>0 else None
        xlat('trel',F,*sorted((c,b-.09 if s>0 else a+.09)),1.00,1.90,.50,.82,.075,.015,lambda u,v:math.hypot(u-c,v-zc)>R1+.02)
        [f([(c+s*R1*math.sin(t),zc+R1*math.cos(t)),(c+s*(2.37-zc)*math.tan(t),2.37)],.045) for t in(.36,.56,.74)]
        for q in(1.30,2.03): rbox('mould',F,c+s*q-.10,c+s*q+.10,2.45,2.82,0,.03,.012); [rect('slot',F,c+s*q+o-.016,c+s*q+o+.016,2.475,2.79,.032) for o in(-.05,0,.05)]
    [oval('trel',F,c,zc,r,r,w,.02,d,n) for r,w,d,n in((R1,.085,.105,32),(R2,.065,.10,22),(R3,.055,.095,12))]; [f([(c+p*math.cos(t),zc+p*math.sin(t)),(c+q*math.cos(t),zc+q*math.sin(t))],.05) for p,q,n in((R2,R1,16),(R3,R2,8)) for t in(np.arange(n)+.5)*2*pi/n]
    for p,q in L: rbox('mould',F,p-.05,q+.05,2.45,2.82,0,.03,.012); [rect('slot',F,x-.020,x+.020,2.475,2.79,.032) for x in np.arange(p+.04,q-.02,.0975)]
def strip(F,a,b,z0=.42,z1=ZT,n=None,p=.585,bw=.10):
    """framed strip of crossed battens, n lozenges wide. As measured on the bay (March 1912): lozenges about .38 by .585 ft, battens .10 ft broad"""
    n=n or max(1,round((b-a-.15)/.38))
    [bat('trel',F,[(x,z0),(x,z1)],.075,0,.09) for x in(a+.04,b-.04)]; [bat('trel',F,[(a+.08,z),(b-.08,z)],.075,0,.09) for z in(z0+.04,z1-.04)]; w=(b-a-.15)/n; xlat('trel',F,a+.075,b-.075,z0+.07,z1-.07,p,p/w,bw,.02)
def archp(F,c,r=1.33,z0=.42,z1=ZT-.09,rings=True,cv=False):
    """the arch of the cafe: three hoops, each a third of the span smaller, seven spokes across them, and squares of battens below the spring"""
    u=r/3; zs=z1-r-.03; f=lambda P,w=.055,d0=.045,d1=.085:bat('trel',F,P,w,d0,d1); [f([(c-k*u,z0)]+arcpts(c,zs,k*u,pi,0,n)+[(c+k*u,z0)],w) for k,n,w in((1,9,.055),(2,13,.055),(3,19,.075))]; f([(c,z0),(c,zs)])
    [f([(c+u*math.cos(t),zs+u*math.sin(t)),(c+r*math.cos(t),zs+r*math.sin(t))],.055,.015,.06) for t in np.linspace(0,pi,9)[1:-1]]; [f([(c+r*q,z) for q in(np.linspace(-1,1,7) if cv else (-1,1))],.055,.015,.06) for z in np.arange(zs,z0+.12,-.456)]
    if rings: [oval('trel',F,c+s*(r-.18),z1-.135,.135,.135,.05,.02,.08,14) for s in(-1,1)]
def reeds(F,a,b,zs=6.12,h=1.10):
    """between the arched windows (March 1912): close upright battens whose heads spring over one another in pointed arcs"""
    [bat('trel',F,[(x,.42),(x,ZT)],.07,0,.09) for x in(a+.04,a+.34,b-.34,b-.04)]; [bat('trel',F,[(p,z),(p+.23,z)],.05,0,.06) for p in(a+.075,b-.305) for z in np.arange(.84,ZT-.2,.40)]; a0,b0=a,b; a+=.34; b-=.34   # a narrow ladder down either side
    n=max(4,round((b-a)/.365)); X=np.linspace(a,b,n+1); p=X[1]-X[0]; [bat('trel',F,[(x,.42),(x,zs)],.075,0,.05) for x in X[1:-1]]; [bat('trel',F,[(a0,z),(b0,z)],.09,0,.09) for z in(.46,ZT-.045)]
    for i in range(-3,n):   # each springs to the fourth beyond it
        Q=[q for q in arcpts(X[0]+(i+2)*p,zs,2*p,pi,0,17,h) if a+.07<=q[0]<=b-.07]
        if len(Q)>1: bat('trel',F,Q,.055,.004+.014*(i%2),.040+.014*(i%2))
def panel(F,a,b,k=1,rings=True):
    """a stretch of wall between two openings: k arches with a crossed strip on either hand, or a strip alone where it is too narrow"""
    w=b-a
    if w<2.3: strip(F,a,b); return
    r=min(1.33,(w-.42*(k+1))/(2*k)-.03); s=(w-2*k*(r+.03))/(k+1); x=a
    for i in range(k+1):
        strip(F,x,x+s); x+=s
        if i<k: archp(F,x+r+.03,r,rings=rings); bat('trel',F,[(x,ZT-.045),(x+2*r+.06,ZT-.045)],.09,0,.09); x+=2*r+.06
def awin(F,c,r=1.085,z0=2.52):
    """teak framed window with a round head, 26 in by 4 ft 6 in"""
    zs=z0+4.5-r; o=arch(c,z0-.20,r+.20,zs-z0+.20,12); f=arch(c,z0,r,zs-z0,12); m=len(o); ring('mould',F,o,[(-.14,0),(-.14,.045),(-.09,.075),(-.015,.045),(0,0)]); KEEP.add(CID[0]); grid('mould',[[F(*p,0),F(*q,-.27)] for p,q in zip(o+o[:1],f+f[:1])],[[(0,0)]*2]*(m+1),flip=sgn(F,c,5)<0); ring('white',F,f,[(-.02,-.27),(-.02,-.22),(.06,-.22),(.06,-.27)]); [bat('white',F,[(c-r,z),(c+r,z)],.05,-.27,-.229) for z in(z0+1.12,z0+2.24,z0+3.36)]; bat('white',F,[(c,z0),(c,z0+4.5)],.05,-.27,-.225); poly('pane',F,f,-.262)
    nc=16; g=lambda u:zs+math.sqrt(max(0,r*r-(u-c)**2)); rect('inside',F,c-r-.40,c+r+.40,z0-.25,z0+4.75,-.42,uv=(.24,.68,0,1)); [(KEEP.add(CID[0]),NOFLIP.add(CID[0]),grid('lace',[[F(u,v,-.33+.03*math.sin(u*26+s)) for v in(z0-.05,z0+2.2,z0+4.5)] for u in np.linspace(p,q,12)],[[(u*.68+s*.3,1-(z0+4.5-v+.04)/4.6*.995) for v in(z0-.05,z0+2.2,z0+4.5)] for u in np.linspace(p,q,12)],flip=sgn(F,c,5)<0)) for s,(p,q) in enumerate(((c-r,c+.17),(c+.15,c+r-.12)))]
    return o
# the wall face, opening by opening. y of the windows and doors from the plan; each in its own bay between trellis panels
W1,W2=-331.60,-301.60; UB=float(np.interp(-316.2,BC[:,1],bl)); AW=[-288.72,-282.68,-276.50,-270.66]; D1,D2=(-295.62,-291.02),(-262.28,-257.52); DH=6.92
hb=bigwin(FB,UB); h1=bigwin(FI,W1); h2=bigwin(FI,W2)
arc_=[]
for c in AW: o=awin(FI,c); around('wall',FI,o,c-1.55,c+1.55,.0,ZT,0); apron(FI,c-1.45,c+1.45,None,2.18)
wh=[h1,h2]+[(c-1.55,c+1.55,-1,ZT) for c in AW]+[(a-.02,b+.02,-1,DH) for a,b in(D1,D2)]
def face(F,cuts,holes):   # painted ground behind the trellis up to ZT; frieze and top board are carried separately
    for a,b in zip(cuts,cuts[1:]):
        m=(a+b)/2; H=[h for h in holes if h[0]-.01<=m<=h[1]+.01]
        if not H: wl('ground',F,steps(a,b,2.),0,ZT)
        else: wl('wall',F,steps(a,b,2.),0,ZT,H)
UB0,UB1=UB-3.37,UB+3.37; wl('ground',FB,steps(0,UB0-.50,.7),0,ZT); wl('ground',FB,steps(UB1+.50,BL,.7),0,ZT); [wl('wall',FB,[p,p+.50],0,ZT) for p in(UB0-.50,UB1)]; wl('wall',FB,steps(UB0,UB1,.8),0,ZT,[hb])   # a plain border stands on either side of the bay window
CU=sorted({YA,-325.0,-308.1,YF,*[x for h in wh for x in h[:2]]}); face(FI,[c for c in CU if c<=-325.0],wh); face(FI,[c for c in CU if c>=-308.1],wh)
SL=((-3.32,-2.24),(-1.05,1.05),(2.24,3.32)); [apron(F,c-3.42,c+3.42,c,L=[(c+p,c+q) for p,q in SL]) for F,c in((FB,UB),(FI,W1),(FI,W2))]
# the frieze of interlaced ovals and its mouldings, all round, following the bay
def fr(F,a,b,st=2.05):
    for p,q in zip(steps(a,b,st),steps(a,b,st)[1:]): rect('friz',F,p,q,7.45,8.02,.030,uv=(p/2.05,q/2.05,0,1)); rect('wall',F,p,q,8.02,8.13,0.)
    prof=lambda z,h,o:[(0,z-h),(o*.5,z-h),(o,z-h*.35),(o,z+h*.35),(o*.5,z+h),(0,z+h)]
    for z,h,o in((7.41,.05,.12),(8.055,.045,.12)): S=steps(a,b,st); KEEP.add(CID[0]); grid('mould',[[F(p,v,d) for d,v in prof(z,h,o)] for p in S],[[(p/4,j*.05) for j in range(6)] for p in S],flip=sgn(F,a,7)<0)
fr(FI,YA,-325.0); fr(FB,0,BL,.8); fr(FI,-308.1,YF); fr(FA,XI,XH); fr(FF,XI,XH); fr(FH,YA,YF)
# the crown mould that runs round every bay of the ceiling, on girder, beams, ship's side and inner wall alike, mitred in the corners (March 1912): top edge at 8.39, foot at 8.11, only .1 ft out; a flat strip above it up to the boards
CR=[(HC,.07),(8.405,.07),(8.40,.10),(8.375,.10),(8.34,.082),(8.26,.07),(8.17,.062),(8.14,.06),(8.135,.048),(8.115,.045),(8.105,0.)]
def open_(L,q=lambda u:u): return [u for u in L if min(abs((q(u)+324.09)%3.),3.-abs((q(u)+324.09)%3.))>.24]   # points of a line that do not stand inside a beam, where no light comes
def crown(F,us): KEEP.add(CID[0]); grid('mould',[[F(u,z,d) for z,d in CR] for u in us],[[(u/4,j*.05) for j in range(len(CR))] for u in us],flip=sgn(F,us[0],8.2)>0)
for a,b in((YA,-325.0),(-308.1,YF)): crown(FI,[a]+open_(steps(a,b,.75)[1:-1])+[b])
crown(FH,[YA]+open_(steps(YA,YF,.75)[1:-1])+[YF]); crown(FB,[0]+open_(steps(0,BL,.6)[1:-1],lambda u:float(FB(u,8.2,0)[1]))+[BL]); [crown(F,[XI]+[x for x in steps(XI,XH,1.)[1:-1] if not G0-.2<x<G1+.2]+[XH]) for F in(FA,FF)]
# trellis between the openings, with ivy trained up it
W_A=[(AW[0]+1.55,AW[1]-1.55),(AW[1]+1.55,AW[2]-1.55),(AW[2]+1.55,AW[3]-1.55),(AW[3]+1.55,D2[0]-.62)]   # between the arched windows and on to the after pair of doors
for a,b in W_A: reeds(FI,a,b); ivy(FI,a+.05,b-.05,.05,6.6,top=1.0,gap=.44,den=1.3)
for a,b in((YA+.05,W1-3.45),(W1+3.45,-324.80),(D2[1]+.62,YF-.05)): panel(FI,a,b); ivy(FI,a+.02,b-.02,.05,6.9,top=1.25,den=1.2)   # these three stand outside both pictures: a guess
rect('wall',FI,W2+3.37,-297.64,.30,ZT,.012); strip(FI,-297.62,D1[0]-.72); rope(FI,[(-297.86,.05),(-297.74,1.7),(-297.90,3.3),(-297.76,5.0),(-297.88,6.4),(-297.78,7.25)],.40,1.6,lim=(-298.12,-297.45))   # one thick trail by the door
bat('trel',FI,[(-308.0,.42),(-308.0,ZT)],.10,0,.09); bat('trel',FI,[(-308.05,ZT-.045),(-305.80,ZT-.045)],.09,0,.09); archp(FI,-306.87,1.02); strip(FI,-305.80,-305.02); ivy(FI,-308.03,-304.95,.05,6.6,top=.9,gap=.42,den=1.35)
# the bay on either side of its window: a crossed strip, an arch, a narrow crossed strip. The after side from the photograph of March 1912; the forward side is turned away from both cameras and is taken to be the same. No plants: none show on what can be seen of it
strip(FB,.06,1.76); strip(FB,2*UB-1.76,BL-.06)
for m in(lambda u:u,lambda u:2*UB-u): archp(FB,m(3.12),1.28,rings=False,cv=True); strip(FB,*sorted((m(4.55),m(5.40))))
for a,b in((.04,UB0-.05),(UB1+.05,BL-.04)): [bat('trel',FB,[(u,ZT-.045) for u in steps(a,b,.5)],.09,0,.09)]
[bat('mould',FI,[(a,z),(b,z)],.16,0,.07) for a,b in((YA,-325.),(-308.1,D1[0]-.55),(D1[1]+.55,D2[0]-.55),(D2[1]+.55,YF)) for z in(.10,.30)]; [bat('mould',FB,[(u,z) for u in steps(0,BL,.8)],.16,0,.07) for z in(.10,.30)]
def pipe(F,a,b,st=4.):   # pierced metal cover over the heating pipe, sloping from the skirting to the floor
    S=steps(a,b,st); pr=((.07,.37),(.26,.33),(.42,.02)); grid('grat',[[F(u,z,d) for d,z in pr] for u in S],[[(u,j) for j in(0,.40,1.)] for u in S])
pipe(FB,UB0,UB1,.7); [pipe(FI,p,q) for w in(W1,W2) for p,q in((w-3.3,w-2.02),(w+1.06,w+3.4))]   # on either side of the radiator cases
# ---------------- double doors from the passage and from the reception room
def dleaf(n,w,s):
    """hinge on z, runs along +x. The cafe's face (away from s): battens on a tinted board round a round window. The passage's face (s): dark polished wood"""
    GRP[0]=n; P_=lambda u,v,d:(u,s*(.07+d),v); B=lambda u,v,d:(u,-s*(.07+d),v); cx,cz,r=w/2,4.47,.61; h=DH-.06; n_=28; C=[(cx+r*math.cos(t),cz+r*math.sin(t)) for t in np.linspace(-pi*3/4,pi*5/4,n_+1)[:-1]]; t_=lambda P,ww=.06,d0=0.,d1=.035:bat('trel',B,P,ww,d0,d1)
    for E,m in((P_,'oakd'),(B,'door')):
        KEEP.add(CID[0]); K=[(0,cz-w/2),(w,cz-w/2),(w,cz+w/2),(0,cz+w/2)]; tri=[];uv=[]; V=[E(*c,0) for c in C]+[E(*k,0) for k in K]; g=n_//4
        for q in range(4):
            for i in range(g): tri.append((q*g+i,(q*g+i+1)%n_,n_+q)); uv.append([(0,0)]*3)
            tri.append((((q+1)*g)%n_,n_+(q+1)%4,n_+q)); uv.append([(0,0)]*3)
        up=sgn(E); add(m,V,[t[::-1] if up>0 else t for t in tri],uv); KEEP.add(CID[0]-1); rect(m,E,0,w,.03,cz-w/2); rect(m,E,0,w,cz+w/2,h)
    # cafe face
    x1,x2=.42,w-.58; zg=math.sqrt(1.-(cx-x1)**2); [t_([(x,.03),(x,h)],q,0,.05) for x,q in((.065,.13),(w-.10,.20))]; t_([(.13,h-.045),(w-.20,h-.045)],.09,0,.05); t_([(.13,.20),(w-.20,.20)],.34,0,.05)
    for x in(x1,x2): t_([(x,.37),(x,cz-zg)],.065,.0,.045); t_([(x,cz+zg),(x,h-.09)],.065,.0,.045)
    t_([(.13,h-.47),(w-.20,h-.47)],.065,0,.041); [t_([(x,h-.47),(x,h-.09)],.06) for x in(x1+(x2-x1)/3,x1+(x2-x1)*2/3)]
    [t_([(a,z),(b,z)],.055) for a,b in((.13,x1),(x2,w-.20)) for z in np.arange(.88,h-.6,.50) if abs(z-cz)>.93]
    xlat('trel',B,x1+.03,x2-.03,.37,h-.50,.62,1.45,.055,.004,lambda u,v:math.hypot(u-cx,v-cz)>.98)
    ring('trel',B,C,[(-.215,0),(-.215,.04),(-.20,.05),(-.02,.05),(0,.035),(0,-.05)]); oval('trel',B,cx,cz,.975,.975,.075,0,.05,30); [t_([(cx+.80*math.cos(t),cz+.80*math.sin(t)),(cx+.96*math.cos(t),cz+.96*math.sin(t))],.06) for t in np.arange(16)*pi/8]
    [ball('brass',B(cx+.72*math.cos(t),cz+.72*math.sin(t),.05),(.012,.012,.012),n=3,m=6) for t in(np.arange(12)+.5)*pi/6]
    # passage face
    frame('oakd',P_,.30,w-.30,.55,h-.30,[(0,0),(.0,.012),(.03,.045),(.07,.03),(.10,.0)]); ring('oakd',P_,C,[(-.42,0),(-.42,.05),(-.37,.075),(-.31,.05),(-.21,.05),(-.19,.095),(-.10,.115),(-.02,.07),(0,.03),(0,-.05)])
    rect('pane',B,cx-r,cx+r,cz-r,cz+r,-.065)
    for E in(P_,B): ball('brass',E(w-.42,2.80,.13),(.075,.05,.075),n=6,m=10); cyl('brass',(w-.42,E(0,0,.06)[1],2.72),.03,.16,8) if 0 else ball('brass',E(w-.42,2.80,.045),(.10,.012,.10),n=4,m=12); rbox('brass',E,w-.24,w-.14,2.66,2.94,.05 if E is B else 0,.062 if E is B else .012,.006)
    box('oakd',0,w,-.07,.07,h-.001,h,skip='-z'); box('oakd',-.001,w,-.07,.07,.03,.031,skip='+z'); [quad('oakd',[(x,-.07,.03),(x,.07,.03),(x,.07,h),(x,-.07,h)],[(0,0)]*4) for x in(0,w)]; [cyl('brass',(0,-s*.08,z),.035,.30,8) for z in(.8,3.4,6.0)]; GRP[0]='main'
WL_=(D1[1]-D1[0])/2-.02; dleaf('i_cpdr',WL_,1); dleaf('i_cpdl',WL_,-1)
for a,b in(D1,D2):   # moulded jambs; over the opening a fluted band between roundels, as in the photograph
    jamb('mould',FI,a,b,0,DH,0,-.40); prof=[(0,-.02),(0,.10),(-.06,.13),(-.16,.10),(-.20,.13),(-.34,.10),(-.40,.04),(-.40,0)]
    [grid('mould',[[FI(p+s*q,z,d) for q,d in prof] for z in(0,2.3,4.6,DH)],[[(z/4,j*.03) for j in range(8)] for z in(0,2.3,4.6,DH)]) for p,s in((a,1),(b,-1))]; slab('mould',FI,a-.42,b+.42,DH,ZT-.01,0,.11); [rect('slot',FI,x-.013,x+.013,DH+.10,ZT-.10,.113) for x in np.arange(a-.05,b+.06,.072)]; [(oval('trel',FI,x,(DH+ZT)/2,.115,.115,.05,.10,.14,14),ball('trel',FI(x,(DH+ZT)/2,.115),(.02,.045,.045),n=4,m=8)) for x in(a-.23,b+.23)]
    quad('plank',[(XI-.40,a,0),(XI,a,0),(XI,b,0),(XI-.40,b,0)],[(0,0),(.13,0),(.13,.38),(0,.38)]); box('brass',XI-.05,XI+.05,a,b,0,.022,skip='-z')
    swing('cpdr',XI-.12,a+.02,0,90,WL_,-1)
    if a==D1[0]: DOORS[-1].update(stay=1,w=WL_-.42)   # it stands open in both photographs. The other leaf is open in March 1912 and shut in May. The shorter width keeps the page from taking the two for one pair and opening both
    swing('cpdl',XI-.12,b-.02,0,-90,WL_,1)
lamp(24.45,-255.7,7.5,162,(1,.85,.655),.35); lamp(24.45,-261.8,7.5,162,(1,.85,.655),.35)   # two lamps of the restaurant's reception room, drawn there: they light the outer side of the doors
lamp(26.1,-293.3,7.4,70,(1,.85,.655),.30)   # and one for the passage side of the open leaf
portal(FI,D1[0],D1[1],DH,'deckB'); portal(FI,D2[0],D2[1],DH,'restrecep')   # forward pair: reception room; after pair: the way with the coat hooks, the deck builder's until the restaurant is modelled
# ---------------- after and forward walls: arches of radiating blocks, crossed battens between, sideboards against them
AR=[(XI+XS)/2+3.33*k for k in(-2,-1,0,1,2)]
def endwall(F,holes):
    """five equal arches with a narrow crossed strip between each pair, set out from the middle of the wall"""
    wl('ground',F,steps(XI,XH,2.),0,ZT,holes); [bat('mould',F,[(a,z),(b,z)],.16,0,.07) for z in(.10,.30) for a,b in(((XI,holes[0][0]-.4),(holes[0][1]+.4,XH)) if holes else ((XI,XH),))]
    for i,c in enumerate(AR):
        if not(holes and i==2): archp(F,c); bat('trel',F,[(c-1.36,ZT-.045),(c+1.36,ZT-.045)],.09,0,.09)
    for a,b in[(XI+.01,AR[0]-1.36)]+[(p+1.36,q-1.36) for p,q in zip(AR,AR[1:])]+[(AR[4]+1.36,XS-.01)]+([(holes[0][1]+.27,AR[2]+1.36)] if holes else []):
        if b-a>.2: strip(F,a,b)
endwall(FF,[]); endwall(FA,[(35.52,37.45,-1,6.8)]); slab('mould',FA,35.36,37.72,7.03,ZT-.01,0,.10)
[rope(FF,P,w,1.6) for P,w in(([(28.75,.1),(28.65,2.0),(28.82,4.0),(28.68,5.6)],.42),([(30.2,.1),(30.05,1.6),(30.3,3.0),(30.75,4.8),(31.35,6.0),(32.0,6.95)],.40),([(39.1,.1),(39.0,1.6),(39.22,3.0),(39.05,4.6),(39.22,6.25)],.40),([(41.8,.1),(41.95,1.8),(41.7,3.3),(41.2,4.5),(40.7,5.7),(39.75,6.3)],.42),([(42.6,.1),(42.4,2.),(42.85,4.2),(42.55,6.2)],.44),([(43.9,.1),(44.1,2.4),(43.7,4.6),(44.0,6.7)],.44))]
[rope(FA,P,w*.75,1.25) for P,w in(([(28.70,.1),(28.75,2.4),(28.62,4.6),(28.85,6.6),(29.4,7.2)],.42),([(33.2,6.4),(33.9,6.9),(34.7,6.6)],.3),([(34.72,.1),(34.80,2.2),(34.62,4.4),(34.85,6.8)],.38),([(38.05,.1),(37.95,2.6),(38.2,4.8),(38.6,6.4),(39.1,7.1)],.42),([(41.05,.1),(41.2,2.6),(40.95,4.8),(41.15,6.7)],.42),([(42.7,.1),(42.5,2.4),(42.8,4.9),(42.6,6.5)],.42),([(44.1,.1),(43.9,2.2),(44.15,4.4),(43.95,6.9)],.42))]
GRP[0]='i_cpsd'; box('door',0,1.90,-.06,.06,.02,6.76); [rbox('door',lambda u,v,d,s=s:(u,s*(.06+d),v),.18,1.72,c,e,0,.04,.03) for s in(1,-1) for c,e in((.30,2.0),(2.25,3.75),(4.0,6.5))]; [ball('brass',(1.76,s*.14,3.1),.055,n=5,m=8) for s in(1,-1)]; GRP[0]='main'
jamb('mould',FA,35.52,37.45,0,6.8,0,-.40); frame('mould',lambda u,v,d:FA(u,max(v,.005),d),35.52,37.45,0,6.8,[(0,0),(0,.09),(-.10,.12),(-.24,.06),(-.24,0)]); quad('plank',[(35.52,YA-.4,0),(37.45,YA-.4,0),(37.45,YA,0),(35.52,YA,0)],[(0,0),(.64,0),(.64,.03),(0,.03)]); swing('cpsd',35.535,YA-.10,0,0,1.90,1); portal(FA,35.52,37.45,6.8,'promb')
def sideboard(F,a,b,dp=1.42):   # dresser with four drawers and bail handles, three shelves and a boarded back
    m='twood'; zt=3.26
    def bx(u0,u1,v0,v1,d0,d1,mm=m): p,q=F(u0,v0,d0),F(u1,v1,d1); box(mm,p[0],q[0],p[1],q[1],p[2],q[2])
    bx(a-.06,b+.06,zt-.09,zt,.10,dp+.06); bx(a,b,2.64,zt-.09,.12,dp-.03); bx(a+.03,b-.03,.62,.70,.12,dp-.06); n=4; w=(b-a)/n
    for i in range(n): u=a+w*(i+.5); rbox(m,F,u-w*.5+.010,u+w*.5-.010,2.652,zt-.10,dp-.03,dp,.012); tube('brass',crom([F(u-.17,2.97,dp),F(u-.165,2.92,dp+.055),F(u,2.865,dp+.07),F(u+.165,2.92,dp+.055),F(u+.17,2.97,dp)],3),.014,5); [ball('brass',F(u+s*.17,2.97,dp+.01),.028,n=4,m=6) for s in(-1,1)]
    for u in(a+.09,b-.09): [(bx(u-.08,u+.08,.10,2.64,d-.08,d+.08),bx(u-.06,u+.06,0,.10,d-.06,d+.06)) for d in(.22,dp-.14)]
    bx(a+.05,b-.05,zt,6.05,.10,.14); bx(a-.05,b+.05,6.05,6.17,.10,.62); bx(a-.01,b+.01,5.99,6.05,.10,.55); [bx(u-.05,u+.05,zt,5.99,.10,.52) for u in(a+.04,b-.04)]; [(bx(a+.09,b-.09,z,z+.05,.14,.48),bat(m,F,[(a+.1,z+.075),(b-.1,z+.075)],.03,.42,.44)) for z in SHZ]
SHZ=(3.88,4.60,5.28); SB=((FF,33.70,38.72),(FA,29.55,34.35)); [sideboard(*q) for q in SB]
def plate(x,y,z,r=.36,up=None):   # the plates carry the pattern of the restaurant's own service (research/rooms/restaurant.md): white, gold line and band, laurel in green and gold
    lie=up is None; F=(lambda u,v,d:(x+u,y+v,z+d)) if lie else (lambda u,v,d:up(x-u,z+r*.97+v*.97,.40-.115*(1+v/r)*r/.285+d)); T=np.linspace(0,2*pi,25); pr=((.10,.014),(.62,.014),(.72,.028),(.90,.043),(1.,.055)) if lie else ((.10,.004),(.62,.004),(.72,.015),(.90,.029),(1.,.040))
    KEEP.add(CID[0]); grid('chinap',[[F(r*q*math.cos(t),r*q*math.sin(t),h) for q,h in pr] for t in T],[[(.5+.489*q*math.cos(t),.5+.489*q*math.sin(t)) for q,h in pr] for t in T],flip=True)
    q,h=pr[0]; KEEP.add(CID[0]); add('chinap',[F(r*q*math.cos(t),r*q*math.sin(t),h) for t in T[:-1]],[tuple(range(24))],[[(.5+.489*q*math.cos(t),.5+.489*q*math.sin(t)) for t in T[:-1]]])
for F,a,b in SB[1:]: [plate(u,0,z+.05,.285,F) for z in SHZ[:2] for u in np.arange(a+.46,b-.3,.655)]   # the forward dresser is empty in both photographs; plates on the after one, behind both cameras, are a guess
# ---------------- the ship's side: seventeen sliding windows, set back between trellised posts. Measured on the photograph of March 1912: the posts are 1.3 ft wide and stand 4.57 ft from one to the next, as on the deck plan, with their face at 44.49.
# Between them recesses reach down to the floor: sides with sunk panels, a thick rounded sill with its top at 3.90, a trellis panel below it, and the painted casing, sash and toothed racks .36 to .55 ft behind the posts
HW=[1.0147*y+3.6 for y in(-334.1,-329.7,-325.2,-320.6,-316.1,-311.6,-307.1,-302.5,-298.0,-293.4,-288.9,-284.55,-280.0,-275.4,-270.9,-266.4,-261.9)]; HZ=(3.90,7.34); hw=1.63; GZ=.55; RD=.34; FP=lambda u,v,d:FH(u,v,d-RD)
KH=sorted({YA,YF,*[c+s*hw for c in HW for s in(-1,1)]}); wl('ground',FH,KH,0,ZT,[(c-hw,c+hw,0,HZ[1]) for c in HW])
for c in HW:
    a,b=c-hw,c+hw; z0,z1=HZ; jamb('mould',FH,a,b,0,z1,0,-GZ); rect('ground',FP,a,b,0,z0-.3,0); sp=((-RD,z0-.65),(-.28,z0-.65),(-.28,z0-.20),(-.245,z0-.195),(-.232,z0-.15),(-.228,z0-.10),(-.236,z0-.045),(-.26,z0-.01),(-.29,z0),(-GZ,z0))
    grid('mould',[[FH(u,z,d) for d,z in sp] for u in steps(a,b,.82)],[[(u/4,j*.05) for j in range(len(sp))] for u in steps(a,b,.82)]); [bat('mould',FH,[(u,0),(u,z1)],.07,0,.03) for u in(a-.035,b+.035)]
    frame('mould',FH,a,b,z0-.22,z1+.10,[(0,-.365),(.10,-.365),(.12,-.385),(.12,-.41),(.20,-.41),(.22,-.43),(.22,-.50)]); frame('brass',FH,a+.22,b-.22,z0,z1-.12,[(0,-.485),(.05,-.485),(.08,-.50),(.08,-.53)]); rect('pane',FH,a+.29,b-.29,z0+.07,z1-.19,-.525); [ball('brass',FH(c+s*.62,z0+.10,-.46),(.035,.09,.04),n=4,m=8) for s in(-1,1)]
    for u,s in((a,1),(b,-1)):   # sunk panels up each side of the recess, and the toothed rack that held the sash at any height
        R=lambda p,v,d,u=u,s=s:FH(u+s*d,v,-p); [bat('trel',R,[(p,.02),(p,z1)],w,0,.022) for p,w in((.055,.11),(.30,.07))]; [bat('trel',R,[(.11,z),(.265,z)],.07,0,.020,edge=False) for z in np.arange(.30,z1-.1,.427)]
        u0,u1=u+s*.225,u+s*.275; quad('grat',[FH(u0,z0+.1,-.478),FH(u1,z0+.1,-.478),FH(u1,z1-.2,-.478),FH(u0,z1-.2,-.478)],[(0,.0),(0,.143),(3.1/.33,.143),(3.1/.33,.0)])
    H=lambda p,q,d:FH(q,z1-d,-p); [bat('trel',H,[(.02,q),(.35,q)],.07,0,.022) for q in np.linspace(a+.25,b-.25,8)]
    [lamp(*FH(c,z,-.30),68,(.90,.95,1.),2.85,'AREA',h=1.6,to=FH(c,z-7,9)) for z in(z0+.92,z1-.92)]   # daylight leads, the lamps only help: both photographs are lit from the windows, with the lamps out. Two strips just inside the glass, turned down: the sky shines down into the room, and little comes up from the sea
E=[YA]+[x for c in HW for x in(c-hw-.05,c+hw+.05)]+[YF]
GWY=(-259.45,-256.15)
for i,(a,b) in enumerate(zip(E[::2],E[1::2])):   # posts
    if b>-256: b=GWY[0]-.35
    if b-a>.3: strip(FH,a,b,n=max(1,round((b-a)/.40)),p=.62,bw=.06); ivy(FH,a+.10,b-.10,.1,7.2,top=.6,d=.07,fl=.4)
for c in HW:   # under each sill a crossed panel between two narrow ladders
    a,b=c-hw+.02,c+hw-.02; [bat('trel',FP,[(a,z),(b,z)],w,0,.05) for z,w in((.46,.09),(1.02,.06),(2.79,.06),(3.19,.09))]; [bat('trel',FP,[(x,.46),(x,3.19)],.06,0,.05) for x in(a+.03,a+.50,b-.50,b-.03)]; xlat('trel',FP,a+.53,b-.53,1.05,2.76,.52,.95,.05,-.02); [bat('trel',FP,[(p,z),(q,z)],.045,.0,.04,edge=False) for p,q in((a+.03,a+.5),(b-.5,b-.03)) for z in np.arange(1.45,2.7,.42)]; ivy(FP,a+.05,b-.05,.1,2.95,top=2.0,gap=1.2,den=.55,d=.07,fl=.5)
GS=steps(YA+.1,GWY[0]-.35,3.2); grid('grat',[[(XS-.37+w,y,.022) for w in(0,.35,.70)] for y in GS],[[(y,j) for j in(0,.6,1.2)] for y in GS])   # a flat pierced plate in the floor along the ship's side, over the heating pipe
[bat('mould',FH,[(a,z),(b,z)],.16,0,.06) for a,b in[*zip([YA]+[c+hw for c in HW],[c-hw for c in HW]+[GWY[0]-.3]),(GWY[1]+.3,YF)] for z in(.10,.30)]; [bat('mould',FP,[(c-hw,z),(c+hw,z)],.16,0,.05) for c in HW for z in(.10,.30)]
a,b=GWY[1]+.42,YF-.06; strip(FH,a,b,n=round((b-a)/.52),p=.5,bw=.06); ivy(FH,a+.14,b-.14,.1,7.2,top=.6,d=.07,fl=.4); strip(FH,GWY[0]-.2,GWY[1]+.2,6.80,ZT,n=8,p=.46,bw=.06)
# the gangway door in the ship's side, shut at sea
a,b=GWY; slab('white',FH,a,b,.10,6.6,0,.10); frame('mould',FH,a,b,.10,6.6,[(0,.1),(.02,.13),(.16,.13),(.20,.10)]); [rbox('white',FH,a+.35,b-.35,c,e,.10,.15,.03) for c,e in((.5,3.1),(3.4,6.2))]; [cyl('brass',FH(a+.12,z,.17),.05,.42,10) for z in(1.0,3.3,5.6)]; [rbox('brass',FH,b-.34,b-.14,z,z+.10,.13,.24,.02) for z in(1.6,3.2,4.8)]; frame('mould',FH,a,b,.10,6.6,[(0,0),(0,.05),(-.06,.09),(-.18,.07),(-.20,0)])
# ---------------- ceiling, beams three feet apart, the boxed girder, trellis on every bay of the ceiling
BY=[-324.19+3.*k for k in range(-5,24)]; BW=.20; BM=[y+1.65 for y in BY[:-1]]; LX,LP,LB=39.86,31.30,32.30   # beams on every frame, measured in both photographs together (within .1 ft): bulb beams of the ship, only .2 ft thick, cased on both sides with the crown mould; the middles of the bays between them; the lines of wheels and lamps: starboard, port, and port in front of the bay
for a,b in((XI,G0),(G1,XH)): [rect('ceil',lambda u,v,d:(u,v,HC-d),a,b,p,q,0) for p,q in zip(steps(YA,YF,6.),steps(YA,YF,6.)[1:])]
bp=[(.03,HC),(.03,8.405),(0,8.40),(0,8.375),(.018,8.34),(.030,8.26),(.038,8.17),(.040,8.14),(.052,8.135),(.055,8.10),(.060,8.088),(.030,8.080),(.014,8.057),(.022,8.030),(.055,8.015),(.10,8.010)]; bp+=[(BW-u,z) for u,z in bp[-2::-1]]
KNEE=((44.23,.24,.40),(43.61,.66,.57),(43.94,.42,.45))   # knees at the ship's side: where they leave the beam, how far they run, how deep they reach. Six beams were laid flat in their own cross plane: a small knee, a large one, none, and so on; the one large knee nearest the camera is larger than the next
for y in BY:
    for a,b in((XI+.02,G0),(G1,XS)): KEEP.add(CID[0]); X=[a,a+.15]+steps(a+.15,b-.15,2.4)[1:-1]+[b-.15,b]; grid('mould',[[(x,y+u,z) for u,z in bp] for x in X],[[(x/4,j*.05) for j in range(len(bp))] for x in X],flip=True)
    k=round((y+324.19)/3)%3
    if k<2:   # a thin plate with a narrow flange, from the beam down over the frieze
        x0,w,h=KNEE[0 if k==0 else 1 if abs(y+321.19)<.1 else 2]; KN=[(x0+w*q,8.012-h*q**1.87) for q in np.linspace(0,1,9)]
        [add('mould',[(XS-.01,y+u,8.012)]+[(x,y+u,z) for x,z in KN]+[(XS-.01,y+u,KN[-1][1])],[(0,i+1,i+2) for i in range(9)],[[(0,0)]*3]*9) for u in(.083,.117)]; grid('mould',[[(x,y+u,z) for u in(.055,.145)] for x,z in KN],[[(0,0)]*2]*9)
FC=lambda u,v,d:(u,v,8.46-d); ZW=8.36
def off(L,cx,r):   # the parts of a straight batten outside a wheel
    (a,b),(c,e)=L; T=np.linspace(0,1,81); ok=[math.hypot(a+(c-a)*t-cx,b+(e-b)*t)>r for t in T]; R=[]; i=0
    while i<80:
        j=i
        while j<80 and ok[j] and ok[j+1]: j+=1
        if j-i>2: R.append([(a+(c-a)*T[k],b+(e-b)*T[k]) for k in(i,j)])
        i=j+1
    return R
def clat(n,xa,xb,ea,eb,cx,nb):
    """one bay of the ceiling, drawn round the middle of its wheel, as measured on the photograph of March 1912 laid flat: two rails fore and aft at xa and xb, two rails across .92 ft from the middle, all four running on to the mouldings; short blocks between them and the mouldings; crossed battens .685 ft apart, one layer below the other; a wheel of twelve spokes, .85 ft in radius"""
    GRP[0]=n; F=FC; f=lambda P,w=.065,d0=.0,d1=.075:bat('trel',F,P,w,d0,d1); A,B,h=-1.47,1.37,.92; [f([(x,A),(x,B)],.085,0,.086) for x in(xa,xb)]; [f([(ea,s*h),(eb,s*h)],.10,0,.08) for s in(-1,1)]
    [f(P) for x in np.linspace(xa,xb,nb+2)[1:-1] for P in([(x,h+.05),(x,B)],[(x,A),(x,-h-.05)])]; [f(P) for v in(-.46,0,.46) for P in([(ea,v),(xa-.04,v)],[(xb+.04,v),(eb,v)])]
    for s,x0,d0 in((1,xb-.22,.042),(-1,xb-.83,.008)):
        for k in range(-5,int((xb-xa)/.685)+6):
            x=x0-.685*k; L=clipl((x-s*2.671,-.87),(x,.87),xa+.04,xb-.04,-.87,.87)
            if L: [bat('trel',F,q,.085,d0,d0+.034) for q in off(L,cx,.80)]
    oval('trel',F,cx,0,.81,.81,.085,.0,.10,28); oval('trel',F,cx,0,.30,.30,.09,.0,.095,16); [f([(cx+.33*math.cos(t),.33*math.sin(t)),(cx+.78*math.cos(t),.78*math.sin(t))],.075,.0,.07) for t in np.linspace(0,2*pi,13)[:-1]]
    lathe('mould',[(.27,ZW-.01),(.22,ZW+.035),(.14,ZW+.055),(0,ZW+.06)],(cx,0,0),16); GRP[0]='main'
clat('i_cpca',36.92,43.64,G1+.07,XS-.07,LX,15); clat('i_cpcb',28.95,33.67,XI+.07,G0-.07,LP,11); clat('i_cpcc',31.21,33.67,31.02,G0-.07,LB,5); nb=[y for y in BM if -324.2<y<-308.9]; INST['cpca']=[(0,y,0,0) for y in BM]; INST['cpcb']=[(0,y,0,0) for y in BM if y not in nb]; INST['cpcc']=[(0,y,0,0) for y in nb]
px=lambda y:LB if y in nb else LP   # in front of the bay the lane is narrower and the wheels stand further out
GRP[0]='i_cpdp'; lathe('mould',[(.115,ZW+.06),(.12,ZW+.01),(.06,ZW-.03),(.055,ZW-.05),(.105,ZW-.10),(.10,ZW-.16),(.055,ZW-.22),(.02,ZW-.255),(0,ZW-.28)],(0,0,0),14); GRP[0]='main'; INST['cpdp']=[(LX,y,0,0) for y in BM[0::2]]+[(px(y),y,0,0) for y in BM[1::2]]
# girder, measured on the photograph of March 1912 with its true camera: the crown mould of the ceiling, seven sunk panels to a beam on the side, a small cove and a bead below.
# Underneath hang framed trellis panels 6 ft from one to the next, their lower face at 7.51, plain blocks between them. The port side is in neither picture and is taken to be the same
gp=[(z,-d) for z,d in CR]+[(7.62,0),(7.608,.014),(7.585,.028),(7.55,.07),(7.53,.125),(7.525,.14),(7.485,.14),(7.485,.17),(ZG,.17)]
UP=(-.10,.27,.68,1.13,1.57,2.02,2.48)   # forward edges of the panels, from the near edge of each beam
for X,s in((G0,-1),(G1,1)):
    F=WX(X,s); S_=[YA]+[y+v for y in[BM[0]-3]+BM+[BM[-1]+3] for v in(-.8,0,.8) if YA+.1<y+v<YF-.1]+[YF]; KEEP.add(CID[0]); grid('mould',[[F(y,z,-d) for z,d in gp] for y in S_],[[(y/4,j*.05) for j in range(len(gp))] for y in S_],flip=sgn(F)>0)
    for y0 in [BY[0]-6,BY[0]-3]+BY+[BY[-1]+3]:
        for p,q in zip((UP[-1]-3,)+UP,UP):
            if y0+p>YA+.1 and y0+q<YF-.1: rect('slot',F,y0+q-.0175,y0+q+.0175,7.72,7.955,.004); rect('slot',F,y0+p+.07,y0+q,7.945,7.957,.004)   # the shaded edges of the sunk panel, forward and above
CX=(G0+G1)/2; FS=lambda u,v,d:(v,u,ZG-d); [rect('ground',FS,p,q,G0+.16,G1-.16,0) for p,q in zip(steps(YA,YF,6.),steps(YA,YF,6.)[1:])]
def bent(m,F,P,w,D,t):   # a thin lath along P whose distance D from the board changes on the way
    P=np.array(P,float); d=P[-1]-P[0]; d/=np.linalg.norm(d); KEEP.add(CID[0]); grid(m,[[F(p[0]-d[1]*w*s,p[1]+d[0]*w*s,q+e) for s,e in((-.5,-t/2),(-.5,t/2),(.5,t/2),(.5,-t/2))] for p,q in zip(P,D)],[[(i*.1,j*.02) for j in range(4)] for i in range(len(P))],flip=sgn(F,*P[0])<0)
CB=[y+.12 for y in BY[0::2]]; [slab('mould',FS,y-.155,y+.155,CX-.865,CX+.865,0,.02) for y in CB]   # the plain blocks, under every second beam
Ys=[YA]+[v for y in CB for v in(y-.155,y+.155)]+[YF]; SL_=1.38; HW_=.375
for a,b in zip(Ys[::2],Ys[1::2]):
    if b-a<1.4: continue
    [bat('trel',FS,[(a,CX+v),(b,CX+v)],w,0,.09) for v,w in((-.81,.11),(-.425,.10),(.425,.10),(.81,.11))]; [bat('trel',FS,[(y,CX-.865),(y,CX+.865)],w,0,.087) for y,w in((a+.04,.08),(a+.36,.17),(b-.36,.17),(b-.04,.08))]; [bat('trel',FS,[(p,CX),(p+.28,CX)],.09,0,.083) for p in(a,b-.28)]
    [bat('trel',FS,[(y,CX+s*.475),(y,CX+s*.755)],.20,0,.055) for y in np.arange(a+.62,b-.50,.43) for s in(-1,1)]
    c,e=a+.445,b-.445; n=max(1,round((e-c)/.684)); p=(e-c)/n; dx=p/2/SL_   # lattice of straight battens one way and, behind them, laths the other way that bend out between the battens
    for k in range(-3,n+3):
        q=clipl((c+k*p,CX+HW_),(c+k*p+2*HW_*SL_,CX-HW_),c,e,CX-HW_,CX+HW_)
        if q: bat('trel',FS,list(q),.075,.052,.088)
        q=clipl((c+k*p,CX-HW_),(c+k*p+2*HW_*SL_,CX+HW_),c,e,CX-HW_,CX+HW_)
        if q:
            (u0,v0),(u1,v1)=q; T=np.linspace(0,1,max(3,int(abs(v1-v0)/.045))); V=[v0+(v1-v0)*t for t in T]; bent('trel',FS,[(u0+(u1-u0)*t,v) for t,v in zip(T,V)],.085,[.030+.036*abs(math.sin(pi*(v-CX+HW_)/dx)) for v in V],.022)
# plain globes in small fluted husks, hanging from the hub of every second wheel; the starboard row stands one wheel forward of the port row
for y,x in[(y,px(y)) for y in BM[0::2]]+[(y,LX) for y in BM[1::2]]:
    c=(x,y,0); z=ZW+.035; lathe('mould',[(.16,z+.06),(.165,z+.01),(.12,z-.03),(.075,z-.05),(.05,z-.10),(0,z-.10)],c,14); lathe('mould',[(.045,z-.09),(.085,z-.125),(.108,z-.19),(.104,z-.27),(.090,z-.325),(.06,z-.31)],c,16,mod=lambda a,k:1-.14*abs(math.sin(a*4)) if k in(2,3,4) else 1); lathe('brass',[(.058,z-.29),(.062,z-.35),(0,z-.35)],c,12); ball('bulb',(x,y,z-.46),(.125,.125,.13),n=8,m=14); lamp(x,y,z-.61,25,(1,.80,.58),.12)
# ---------------- floor: narrow pine planks fore and aft, and the long runner down the middle
YS=sorted({YA,YF,-325.0,-308.1,*[float(y) for y in BC[::3,1]],*np.arange(YA+6,YF,6)}); xb=lambda y:float(np.interp(y,BC[:,1],BC[:,0])) if -325.0<=y<=-308.1 else XI
for a,b in zip(YS,YS[1:]):
    if b-a<.05: continue
    for x0,x1,x2,x3 in((xb(a),34.80,34.80,xb(b)),(39.08,XH,XH,39.08)): quad('plank',[(x0,a,0),(x1,a,0),(x2,b,0),(x3,b,0)],[(x0/3.12,a/12),(x1/3.12,a/12),(x2/3.12,b/12),(x3/3.12,b/12)])
RZ=.035
for a,b in zip(steps(YA,YF,8.),steps(YA,YF,8.)[1:]): quad('carpet',[(35.10,a,RZ),(38.78,a,RZ),(38.78,b,RZ),(35.10,b,RZ)],[(0,a),(3.68,a),(3.68,b),(0,b)]); [quad('edge',[(p,a,RZ),(q,a,RZ),(q,b,RZ),(p,b,RZ)],[(p,a),(q,a),(q,b),(p,b)]) for p,q in((34.80,35.10),(38.78,39.08))]; [quad('edge',[(x,a,0),(x,b,0),(x,b,RZ),(x,a,RZ)],[(0,0)]*4) for x in(34.80,39.08)]
# ---------------- cane chairs
def tubu(m,pts,r,seg=6,k=1.):   # wrapped cane: a quarter inch strip wound round the pole without a break, 49 turns to the foot
    P=np.asarray(pts,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; u=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); r=np.broadcast_to(r,(len(P),)); G=[]
    for i in range(len(P)): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-9; w=np.cross(T[i],u); G.append([P[i]+r[i]*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,seg+1)])
    pr=.25/42; V=[];FC=[];UV=[]; n=seg+1
    for i in range(len(P)-1):   # every length has its own pair of rings, so the winding can go on past the edge of its strip in the picture
        v0=.004+(l[i]/.85*.25)%pr; v1=v0+min(.236,(l[i+1]-l[i])/.85*.25); b=len(V); V+=G[i]+G[i+1]
        for j in range(seg): FC.append((b+j,b+j+1,b+n+j+1,b+n+j)); UV.append([(j/seg,v0),((j+1)/seg,v0),((j+1)/seg,v1),(j/seg,v1)])
    KEEP.add(CID[0]); add(m,V,FC,UV)
def reg(s,t,R): return (R[0]+(R[1]-R[0])*s,R[2]+(R[3]-R[2])*t)
RA,RB_,RC,RD=(.003,.497,.503,.997),(.503,.997,.503,.997),(.003,.497,.253,.497),(.503,.997,.253,.497)
def woven(m,P,UV,far):
    """a woven panel: two faces a hair apart, so that each side carries its own light; one face will do at a distance"""
    if far: return grid(m,P,UV)
    P=np.array(P,float); N=np.cross(np.gradient(P,axis=0),np.gradient(P,axis=1)); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
    for s in(1,-1): KEEP.add(CID[0]); grid(m,P+N*.009*s,UV,flip=s<0)
def chair(arm=True,far=False):
    m='wicker'; hb,hw_=(2.83,.735) if arm else (2.83,.60); yb=-.70; seat=1.32; zc,rz=hb-.62,.62; T=(lambda s:zc+rz*max(0.,1-abs(s)**3.4)**(1/3.4)); SS=np.sin(np.linspace(-pi/2,pi/2,9 if far else 15)); n=3 if far else 7; k=3 if far else 5; q=lambda s,t:(s*hw_*(1.-.05*(1-t)),yb-.30*t-.13*(1-s*s)*(.4+.6*t),seat-.10+(T(s)+.0-seat+.10)*t)
    woven(m,[[q(s,t) for t in np.linspace(0,1,k)] for s in SS],[[reg((s+1)/2,t,RA if arm else RB_) for t in np.linspace(0,1,k)] for s in SS],far)
    sg=5 if far else 7; TH=np.linspace(0,pi,15 if far else 25); S=[-math.copysign(abs(math.cos(t))**(1/1.7),math.cos(t)) for t in TH]; top=[q(v,1.) for v in S]; top=[(x*1.02,y,zc+(rz+.05)*math.sin(t)**(1/1.7)) for (x,y,z),t in zip(top,TH)]; fr_=[(-hw_*.95,yb+.02,.75),(-hw_*.96,yb,1.35),(-hw_*.99,yb-.17,2.0)]+top+[(hw_*.99,yb-.17,2.0),(hw_*.96,yb,1.35),(hw_*.95,yb+.02,.75)]; tubu(m,fr_,.065,sg)
    if arm:
        for s in(-1,1):
            A=[(s*hw_*1.0,yb-.18,2.42),(s*hw_*1.06,yb+.10,2.20),(s*hw_*1.12,yb+.48,2.12),(s*hw_*1.13,.30,2.14),(s*hw_*1.10,.60,2.10),(s*hw_*1.04,.74,1.88),(s*hw_*.98,.74,1.40)]; A=[tuple(a) for a in crom(A,2 if far else 3)]; tubu(m,A,.056,sg-1); Y=np.linspace(yb-.02,.70,2 if far else 6); az=lambda y:float(np.interp(y,[-.88,-.60,-.22,.30,.60,.72],[2.40,2.20,2.12,2.14,2.08,1.90]))-.03; ax=lambda y,t:s*hw_*(.97+(.02+.13*math.sin(min(1,(y+.75)/1.0)*pi*.55))*t)
            woven(m,[[(ax(y,t),y,1.30+(az(y)-1.30)*t) for t in((0,1) if far else (0,.5,1))] for y in Y],[[reg((y-yb)/1.42,t,RC) for t in((0,1) if far else (0,.5,1))] for y in Y],far)
    w=hw_*.97; d0,d1=yb-.02,.68; Q=[(-w,d0),(w,d0),(w*1.02,d1-.2),(w*.86,d1+.02),(-w*.86,d1+.02),(-w*1.02,d1-.2)]; Q=Q+Q[:1]; L=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(Q,Q[1:])])]; grid(m,[[(x,y,z) for z in(1.14,1.34)] for x,y in Q],[[reg((l/1.6)%1.001 if l<1.6 else ((l-1.6)/1.6)%1.001 if l<3.2 else ((l-3.2)/3.3),t,(RD[0],RD[1],.26,.32)) for t in(0,1)] for l in L]); add(m,[(x,y,1.33) for x,y in Q[:-1]],[tuple(range(6))],[[reg((x+w)/2/w,(y-d0)/1.4,RD) for x,y in Q[:-1]]])
    # loose squab, as thick as the finished room shows it, with a piped edge above and below
    n=3 if far else 7; cw,cd=w-.05,.67; sq=lambda a:math.copysign(abs(a)**.55,a); O=[(cw*sq(math.cos(t)),-.02+cd*sq(math.sin(t))) for t in np.linspace(0,2*pi,13 if far else 25)]; Z=((.98,1.345),(1.03,1.41),(1.045,1.51),(1.03,1.61),(.62,1.695),(0,1.70)) if far else ((.97,1.345),(1.015,1.375),(1.04,1.44),(1.045,1.51),(1.04,1.58),(1.01,1.635),(.90,1.67),(.68,1.69),(.40,1.70),(0,1.70)); grid('couch',[[(x*k_,-.02+(y+.02)*k_,z) for k_,z in Z] for x,y in O],[[(x*k_*1.5,y*k_*1.5+max(0,1.6-z)) for k_,z in Z] for x,y in O]); [tube('pipe',[(x*1.035,-.02+(y+.02)*1.035,z) for x,y in O],.016,4,cap=False) for z in(1.40,1.62)] if not far else None
    LG=[(-w*.92,.60,-w*1.02,.74),(w*.92,.60,w*1.02,.74),(-w*.94,yb+.02,-w*1.0,yb-.16),(w*.94,yb+.02,w*1.0,yb-.16)]
    for x,y,a,b in LG:
        tubu(m,[(x,y,1.2),((x+a)/2,(y+b)/2,.62),(a,b,.06)],[.066,.060,.050],sg-1,1.); lathe('tleg',[(0,0),(.074,0),(.075,.03),(.062,.10),(.050,.18)],(a,b,0),5 if far else 8)
    if far: return
    for i,j in((0,1),(1,3),(3,2),(2,0)):
        a,b=LG[i],LG[j]; e=lambda z,t:tuple((a[c]*(1-t)+b[c]*t)*(z/1.2)+(a[c+2]*(1-t)+b[c+2]*t)*(1-z/1.2) for c in(0,1))+(z,); tubu(m,crom([e(.50,.03),e(.82,.10),e(1.06,.28),e(1.12,.5),e(1.06,.72),e(.82,.90),e(.50,.97)],2),.032,5)
    for i,j,z in((0,3,.41),(1,2,.475)): a,b=LG[i],LG[j]; tubu(m,[(a[0]*.36+a[2]*.64,a[1]*.36+a[3]*.64,z),(b[0]*.36+b[2]*.64,b[1]*.36+b[3]*.64,z)],.036,5)
# A repeated piece carries the baked light of one copy, and here the light comes from one side: so each kind is made several times and lit in groups, by place and by the way it turns to the windows. These are the copies that are lit
LIT=dict(cpwa=[(33.05,-304.95),(30.65,-276.90),(32.96,-314.50),(42.68,-310.88),(39.60,-287.65),(42.70,-298.90)],cpws=[(42.42,-302.55),(39.60,-299.60),(31.65,-325.95),(34.40,-325.90)],cptr=[(41.1,-286.3),(33.1,-309.72)],cpts=[(42.8,-293.3),(33.1,-302.9)])
kinds=lambda n:[n+'bcdefg'[j-1]*(j>0) for j in range(len(LIT[n]))]
for n_ in('cpwa','cpws'):
    for k_ in kinds(n_): GRP[0]='i_'+k_; chair(n_=='cpwa'); GRP[0]='i_'+k_+'~'; chair(n_=='cpwa',True); GRP[0]='main'
# ---------------- tables: smooth pale wood with an inset top of middle tone, rounded and finger jointed corners, turned legs with a ringed collar, reeds, a plain ankle and a small foot
def leg(x,y,h,far=False):
    if far: lathe('tleg',[(.130,h),(.130,h-.17),(.097,h-.23),(.062,.18),(.056,.10),(.080,0)],(x,y,0),8); return
    lathe('tleg',[(.122,h),(.142,h-.03),(.142,h-.07),(.120,h-.10),(.133,h-.13),(.133,h-.17),(.100,h-.205),(.097,h-.27),(.067,.34),(.062,.30),(.067,.27),(.056,.23),(.054,.11),(.080,.03),(.080,0)],(x,y,0),20,mod=lambda a,k:.88+.12*math.cos(a*10) if k in(7,8) else 1)
def table(n,rnd,far=False):
    GRP[0]=n; zt=2.50; ap=.42
    if rnd:
        r=1.45; s=20 if far else 48; lathe('twood',[(r-.17,zt),(r-.04,zt),(r,zt-.03),(r,zt-.10),(r-.03,zt-.12),(r-.03,zt-.32),(r,zt-.34),(r,zt-ap),(r-.10,zt-ap)],(0,0,0),s); n_=16 if far else 32; hdisc('ttop',0,0,zt-.006,.45,n_); TT=np.linspace(0,2*pi,n_+1); KEEP.add(CID[0]); grid('ttop',[[(q*math.cos(t),q*math.sin(t),zt-.006) for t in TT] for q in(.45,.88,r-.15)],[[(q*math.cos(t)/4,q*math.sin(t)/4) for t in TT] for q in(.45,.88,r-.15)]); hdisc('dark',0,0,zt-ap+.02,r-.08,20,False); [leg(1.22*math.cos(a),1.22*math.sin(a),zt-ap+.02,far) for a in(0,pi/2,pi,3*pi/2)]; [box('brass',x-(.055 if x else .018),x+(.055 if x else .018),y-(.055 if y else .018),y+(.055 if y else .018),zt-.02,zt+.012,skip='-z') for x,y in((r-.085,0),(-r+.085,0),(0,r-.085),(0,-r+.085)) if not far]
    else:
        a,b=1.65,1.30; c=.25; q_=2 if far else 5; [box('brass',x-p,x+p,y-q,y+q,zt-.02,zt+.012,skip='-z') for sx in(-1,1) for sy in(-1,1) for x,y,p,q in((sx*(a-.38),sy*(b-.085),.055,.018),(sx*(a-.085),sy*(b-.38),.018,.055)) if not far]; P=rr(-a,a,-b,b,c,q_); F=lambda u,v,d:(u,v,d)
        ring('twood',F,P,[(.17,zt),(.03,zt),(0,zt-.03),(0,zt-.10),(.025,zt-.12),(.025,zt-ap),(.10,zt-ap)]); I=rr(-a+.17,a-.17,-b+.17,b-.17,.08,q_); ring('twood',F,I,[(-.05,zt-.0005),(0,zt-.0005),(0,zt-.006)]); X_,Y_=np.linspace(-a+.15,a-.15,5 if far else 11),np.linspace(-b+.15,b-.15,5 if far else 9); KEEP.add(CID[0]); grid('ttop',[[(x,y,zt-.006) for y in Y_] for x in X_],[[(x/4,y/4) for y in Y_] for x in X_]); add('dark',[(*p,zt-ap+.02) for p in I],[tuple(range(len(I)))[::-1]],[[(0,0)]*len(I)])
        if not far: [[box('oakm',*sorted((sx*(a-c-.16),sx*(a-c-.01))),*sorted((sy*(b-.030),sy*(b-.021))),z,z+.045) for z in(zt-.375,zt-.29,zt-.205)]+[box('oakm',*sorted((sx*(a-.030),sx*(a-.021))),*sorted((sy*(b-c-.16),sy*(b-c-.01))),z,z+.045) for z in(zt-.375,zt-.29,zt-.205)] for sx in(-1,1) for sy in(-1,1)]
        [leg(sx*(a-.23),sy*(b-.23),zt-ap+.02,far) for sx in(-1,1) for sy in(-1,1)]
    GRP[0]='main'
[(table('i_'+k_,n_=='cptr'),table('i_'+k_+'~',n_=='cptr',True)) for n_ in('cptr','cpts') for k_ in kinds(n_)]
# Where everything stands: read off the finished room of May 1912, checked against March (both put the first six pairs of tables about 7.6 ft apart, then 9 to 10). Near ones are good to about .2 ft, the farthest to 1 ft.
# g: not seen in either photograph, a guess. Tables square and round; chairs with arms (A) and without (S): x, y, the way they face in degrees from the bow, positive to port
TS=[(33.5,-288.1),(33.0,-316.75),(33.1,-302.9),(32.5,-268.8),(42.65,-323.9),(42.72,-308.8),(42.8,-293.3),(32.72,-332.8)]   # the last one from the later plan, behind both cameras: g
TR=[(33.0,-324.4),(33.1,-309.72),(32.1,-278.7),(41.13,-316.4),(41.1,-301.1),(41.1,-286.3),(41.2,-275.4),(41.2,-266.5)]
CA=[(34.36,-322.07,150),(31.78,-322.97,-140),                          # round table at -324.4: the second from March
    (33.32,-319.02,0),(32.96,-314.50,180),                             # square, -316.8
    (31.72,-311.35,-20),(34.95,-308.00,130),                           # round, -309.7
    (33.05,-304.95,-5),(33.27,-299.87,180),                            # square, -302.9
    (33.02,-290.20,0),(33.51,-284.95,180),                             # square, -288.1
    (30.65,-276.90,-140),(29.95,-279.90,-80),(33.85,-280.35,47),       # round, -278.7
    (30.40,-264.60,-135),                                              # square, -268.8
    (42.72,-326.10,0),(42.66,-321.40,180),                             # square, -323.9
    (39.72,-317.55,-50),(42.55,-314.30,143),                           # round, -316.4
    (42.68,-310.88,0),(42.86,-306.60,180),                             # square, -308.8
    (39.50,-302.25,-50),(42.70,-298.90,143),                           # round, -301.1
    (42.95,-291.05,180),(42.80,-295.55,0),                             # square, -293.3: the second g
    (39.60,-287.65,-50),(42.38,-288.00,40),                            # round, -286.3
    (39.70,-276.80,-50),(42.90,-276.85,45),                            # round, -275.4
    (39.80,-268.75,-40),(42.58,-264.70,143),(39.75,-264.75,-142),      # round, -266.5: the third g
    (32.75,-330.70,180)]                                               # g
CS=[(41.45,-323.50,-80),(31.78,-308.03,-150),(34.43,-311.10,38),(39.88,-314.95,-150),(42.38,-317.72,40),(39.60,-299.60,-150),(42.42,-302.55,40),(39.82,-284.70,-150),(42.70,-284.75,140),
    (31.65,-325.95,-40),(34.40,-325.90,42),(32.5,-270.95,0),(33.1,-266.62,180),(39.85,-273.80,-142),(42.62,-273.85,138),(42.65,-268.30,40),(32.7,-334.95,0)]   # this second line: g
CA,CS=[[(x,y,0,r) for x,y,r in Q] for Q in(CA,CS)]
def lit(n,Q,w,B):   # each copy goes to the lit one that turns the same way and stands about as far from the windows
    M=LIT[n]; R=[next(q[3] for q in Q if q[:2]==m) for m in M]; g=[min(range(len(M)),key=lambda j:1-math.cos(math.radians(q[3]-R[j]))+w*abs(q[0]-M[j][0])) for q in Q]
    for j,k in enumerate(kinds(n)): INST[k]=sorted([q for q,i in zip(Q,g) if i==j],key=lambda q:q[:2]!=M[j]); solid(k,B)
# the outer square tables are turned round so that their lit side faces the room
lit('cpwa',CA,.06,[(-.82,.82,-.95,.72,0,1.6),(-.80,.80,-1.04,-.70,1.6,2.95)]); lit('cpws',CS,.2,[(-.62,.62,-.9,.72,0,1.6),(-.66,.66,-1.02,-.70,1.6,2.95)]); lit('cptr',[(x,y,0,0) for x,y in TR],.06,[(-1.25,1.25,-1.25,1.25,0,2.5)]); lit('cpts',[(x,y,0,180 if x>38 else 0) for x,y in TS],.06,[(-1.63,1.63,-1.28,1.28,0,2.5)]); print('TABLES',len(TS)+len(TR),'CHAIRS',len(CA)+len(CS),'with arms',len(CA))
# ---------------- radiator cases of dark wood under the windows
def heater(y,h=1.52):
    """dark moulded top standing just under the window, dark panelled ends; the front of a lighter wood, a frame round two dark panels pierced in a basket pattern"""
    x0=XI+.03; x1=XI+.97; a,b=y-h,y+h; F=WX(x1,1); box('oakd',x0,x1+.10,a-.09,b+.09,3.20,3.30); box('oakd',x0,x1+.055,a-.05,b+.05,3.08,3.20); box('dark',x0,x1-.03,a+.05,b-.05,.0,3.08,skip='-z+z')
    for s,q in((-1,a),(1,b)): u0,u1=sorted((q,q-s*.06)); box('oakd',x0,x1-.02,u0,u1,.0,3.08,skip='-z'); G=WY(q,s); frame('oakd',G,x0+.02,x1-.04,.30,2.84,[(0,0),(0,.03),(.10,.03),(.13,.045),(.17,.0)]); [box('oakd',x0,x1+.02,*sorted((q-s*.02,q+s*.035)),c,e) for c,e in((2.84,3.08),(0,.30))]
    box('oakm',x1+.04,x1+.061,a-.03,b+.03,3.095,3.185); [box('oakm',x0,x1+.02,a+.0,b-.0,c,e,skip='-z' if c==0 else '') for c,e in((2.86,3.08),(0,.32))]; [box('oakm',x1-.05,x1,p,q,.32,2.86) for p,q in((a,y-1.05),(y-.19,y+.19),(y+1.05,b))]
    for s in(-1,1): u0,u1=sorted((y+s*.19,y+s*1.05)); frame('oakm',F,u0,u1,.32,2.86,[(0,-.02),(0,.02),(.03,.03),(.06,.01),(.065,-.04)]); rect('gril',F,u0+.065,u1-.065,.385,2.795,-.026,uv=(0,(u1-u0-.13)/.6,0,2.41/.6))
for y in(W1-.48,W2-.48,-287.7,-276.35): heater(y)   # the last three from the photographs; the one under the after window, behind the cameras, is a guess
# ---------------- the three tiered stand, where the photograph shows it
def stand(x,y,r=0.):
    a,ca,sa=math.radians(r),math.cos(math.radians(r)),math.sin(math.radians(r)); W=lambda u,v,d:(x+u*ca-v*sa,y+u*sa+v*ca,d); oc=lambda h,c:[(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)]
    def tier(h,c,z,t,ap=0.): P=oc(h,c); add('twood',[W(*p,z) for p in P],[tuple(range(8))],[[(p[0]/4,p[1]/2) for p in P]]); ring('twood',W,P,[(0,z),(-.03,z-.02),(-.03,z-t),(.03,z-t-.02),(.03,z-t-.02-ap),(.20,z-t-.02-ap)]); add('twood',[W(*p,z-t-.02-ap) for p in oc(h-.18,c)],[tuple(range(8))[::-1]],[[(0,0)]*8])
    tier(1.76,.55,3.10,.09,.44); tier(1.07,.32,4.07,.09,.06); tier(.62,.18,4.86,.08,.05)
    for z in(.92,1.75): P=oc(1.50,.46); add('twood',[W(*p,z) for p in P],[tuple(range(8))],[[(p[0]/4,p[1]/2) for p in P]]); ring('twood',W,P,[(0,z),(-.02,z-.02),(-.02,z-.06),(.02,z-.07)]); add('twood',[W(*p,z-.07) for p in P],[tuple(range(8))[::-1]],[[(0,0)]*8])
    for q in range(4):
        b=q*pi/2; R_=lambda u,v,d,b=b:W(u*math.cos(b)-v*math.sin(b),u*math.sin(b)+v*math.cos(b),d); F=lambda u,v,d,R_=R_:R_(u,-(1.73+d),v)
        for s in(-1,1): rbox('twood',F,s*.597-.589,s*.597+.589,2.582,2.998,-.0,.03,.012); tube('brass',crom([F(s*.597-.16,2.84,.03),F(s*.597-.15,2.79,.08),F(s*.597,2.735,.095),F(s*.597+.15,2.79,.08),F(s*.597+.16,2.84,.03)],3),.014,5)
        for u,v in((1.62,-1.08),(1.08,-1.62)): P=[(-.075,-.075),(.075,-.075),(.075,.075),(-.075,.075)]; grid('twood',[[R_(u+p*k,v+w*k,z) for z,k in((2.58,1.),(.9,.9),(.10,.75),(0,.75))] for p,w in P+P[:1]],[[(j*.1,z/4) for z in(0,1,2,2.6)] for j in range(5)])
        for u,v in((.94,-.66),(.66,-.94)): c=R_(u,v,0); lathe('twood',[(.055,3.10),(.075,3.13),(.04,3.18),(.055,3.29),(.07,3.47),(.045,3.69),(.04,3.76),(.07,3.80),(.055,3.90)],c,10)
        for u,v in((.52,-.35),(.35,-.52)): tube('twood',crom([R_(u*1.46,v*1.46,4.08),R_(u*1.12,v*1.12,4.19),R_(u*.98,v*.98,4.44),R_(u*.98,v*.98,4.72)],3),.050,6)
stand(36.9,-284.95)   # bare in both photographs
for F,a,b,c in((FI,YA-1,YF+1,-3.2),(FA,XI-1,XH+1,-.9),(FF,XI-1,XH+1,-.9)): rect('block',F,a,b,-.5,HC+.6,c)
quad('block',[(XI-4,YA-1.5,HC+.3),(XH+.6,YA-1.5,HC+.3),(XH+.6,YF+1.5,HC+.3),(XI-4,YF+1.5,HC+.3)],[(0,0)]*4); quad('block',[(XI-4,YA-1.5,-.3),(XH+.9,YA-1.5,-.3),(XH+.9,YF+1.5,-.3),(XI-4,YF+1.5,-.3)],[(0,0)]*4)
wallr('block',FH,YA-1,YF+1,-.3,HC+.6,[(c-hw,c+hw,*HZ) for c in HW],-GZ-.02)
claim('B',[(XI-.18,YA-.2),(XH+.9,YA-.2),(XH+.9,YF+.2),(XI-.18,YF+.2),(XI-.18,-308.1)]+[(float(p[0])-.18,float(p[1])) for p in BC[::-4]]+[(XI-.18,-325.0)])
eyes=[(x,y,z) for x in(30.2,33.9,37.,40.2,43.9) for y in np.arange(YA+2,YF-1,6.1) for z in(1.,3.1,5.4,7.5) if x>xb(y)+.8 and not(abs(x-37)<2.2 and abs(y+284.95)<2.2)]+[(XH-.3,c,6.) for c in HW]+[(37.,y,8.0) for y in np.arange(YA+1.6,YF,3.)]
_cam=lambda e,w,p,f:(e,(e[0]-10*math.sin(math.radians(w))*math.cos(math.radians(p)),e[1]+10*math.cos(math.radians(w))*math.cos(math.radians(p)),e[2]+10*math.sin(math.radians(p))),f)   # the two photographs: place, way to port, tilt, width of view
VIEWS=dict(early=_cam((42.416,-333.824,5.071),20.98,-2.14,68.4),photo=_cam((42.747,-334.910,5.020),14.23,-1.10,40.7),aft=((41.5,-256.5,5.5),(34.5,-300,4.6),70),bay=((41.,-316,5.4),(30.,-315,4.6),84),win=((31.5,-300,5.4),(45,-292.,5.),84),fwd=((37,-276,5.4),(36.6,-254,5.),84),close=((36.8,-308.5,4.6),(41.8,-311.8,2.2),60),door=((36.5,-289,5.4),(28.3,-293.4,4.6),70),ceil=((40.,-318,5.),(39.5,-311,8.7),80),ivy=((32.6,-307.9,5.3),(28.3,-306.3,5.3),70))
if __name__=='__main__': finish('cafe',eyes,VIEWS,[(37.5,-324,5.4),(37.5,-296.5,5.4),(37.5,-268,5.4)],None,sky=((.75,.86,1.),.9),res=4096,exposure=1.0,sharp=32,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-41.5),fog=['#c3d3e0',.00052]))
