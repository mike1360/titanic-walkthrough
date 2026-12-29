"""The after second class staircase with its entrance halls, B Deck down to F Deck, and the single flight from there to G Deck. Ship frame in feet: x to starboard, y to the bow, z = 0 at the Boat Deck.
Outlines and doorways after The Shipbuilder's plates. Newels, open well and the purser's wall on E Deck are measured in a photograph of Olympic (titanicofficers.com, 1920s) through a camera fitted to its floor tiles; the panelling is that of the forward staircase, whose helpers (rooms/stair2f.py) are used here.
What is known and what is guessed: research/rooms/stair2a.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from collections import defaultdict
from types import SimpleNamespace as NS
pi=math.pi; t_=open('rooms/library2.py').read(); exec(t_[t_.index('# --- shared ---'):t_.index('# --- end shared ---')]); exec(open('tex_fix_soft.py').read())
T2=open('rooms/stair2f.py').read(); part=lambda a,b:T2[T2.index(a):T2.index(b)]
for q_ in(('# ---------------- materials','# ---------------- stairs. t: feet along'),('RAIL=[(','def ground('),('WR=[(0,2.40)','def rake('),('def post(','for k,(L,U,a,b,m,r) in enumerate(ST):\n    H='),('def cup(','cup(f,-7.5'),('def words(','mir=lambda'),('def sign(t,x','[sign(')): exec(part(*q_))
SA=json.load(open('tex/sa_avg.json')); SS=json.load(open('tex/sa_sign.json')); sv=lambda n:tuple(SA[n])
mat('satread',tex='sa_tread.jpg',rough=.40,lm=True,bakecol=sv('sa_tread.jpg'),web=dict(k='stone',cut=1.6)); mat('sawhite',tex='sa_white.jpg',rough=.42,lm=True,bakecol=sv('sa_white.jpg'),web=dict(k='paint',cut=2.2)); mat('sasgn',tex='sa_sign.jpg',rough=.35,bakecol=sv('sa_sign.jpg'),web=dict(k='enamel',cut=9.)); mat('sabook',tex='sa_books.jpg',rough=.7,bakecol=sv('sa_books.jpg'),web=dict(k='linen',cut=9.))
# ---------------- decks and storeys. A flight has treads of ten inches; the number of steps follows from the plates, which put the foot of the stairs further forward on E Deck than on B
G=.84; XV,XI,XL,XW=3.10,3.25,3.40,9.08   # inner string: face to the well, middle, face to the steps; outer wall
Z=dict(B=-18.5,C=-27.5,D=-38.,E=-47.,F=-55.5,G=-63.5); TOP=dict(B=8.7,C=8.4,D=9.9,E=8.4,F=7.9); YD=dict(F=-412.28,E=-410.6,D=-412.28,C=-413.96,B=-413.96)   # head and foot of the flights on each deck
ST=[('F','E',7,9,-418.16,-426.1),('E','D',9,7,-418.16,-426.1),('D','C',10,8,-420.68,-427.0),('C','B',8,8,-420.68,-427.5)]   # lower and upper deck, treads of the starboard and of the port flight, edge and after wall of the half landing
def flight(k,s):   # t: feet along the flight from its foot. Starboard flights climb aft to the half landing, port ones from there forward
    L,U,ns,np_,yl,yt=ST[k]; r=(Z[U]-Z[L])/(ns+np_+2); m=Z[L]+(ns+1)*r; f=NS(k=k,s=s,L=L,U=U,r=r,m=m,n=ns if s>0 else np_,e=-1. if s>0 else 1.,y0=YD[L] if s>0 else yl,z0=Z[L] if s>0 else m,z1=m if s>0 else Z[U]); f.len=f.n*G
    f.y=lambda t:f.y0+f.e*t; f.N=lambda t:f.z0+f.r+t*f.r/G; f.so=lambda y:f.N((y-f.y0)*f.e)-1.09; return f
FT={(k,s):flight(k,s) for k in range(4) for s in(1,-1)}; LM=[FT[k,1].m for k in range(4)]; BT=Z['B']+2.9
def over(k,s,y):   # underside of whatever is above a flight or landing
    if k==3: return BT
    g=FT[k+1,s]; U=ST[k][1]
    if y<ST[k+1][4]: return LM[k+1]-.6
    if s>0: return Z[ST[k][0]]+TOP[ST[k][0]] if y>YD[U] else g.so(y)
    return Z[U]+TOP[U] if y>YD[ST[k+1][1]] else g.so(y)
claim('B',R(-9.2,9.6,-428.3,-402.6)); claim('C',[(-24.1,-413.8),(-21.3,-413.8),(-16.95,-420.7),(-10.3,-420.7),(-10.3,-428),(10.3,-428),(10.3,-420.7),(16.95,-420.7),(21.3,-413.8),(24.1,-413.8),(24.1,-401.4),(10.15,-401.4),(10.15,-398.3),(-10.15,-398.3),(-10.15,-401.4),(-24.1,-401.4)])
claim('D',[(-14.6,-413.3),(-10,-413.3),(-10,-427.2),(10.1,-427.2),(10.1,-413.3),(15,-413.3),(15,-402.7),(-14.6,-402.7)]); claim('E',R(-9.75,10.1,-426.3,-403)); claim('F',R(-11,9.8,-426.7,-405.2)); claim('G',R(-9.9,-4.9,-419.7,-409.9))
# ---------------- pieces of the stairs
def ground(X,nx,P,m='s2wall'): c0=CID[0]; add(m,[(X,y,z) for y,z in P],[tuple(range(len(P)))],[[(z/4,y/2) for y,z in P]]); way(c0,(nx,0,0))
def lip(x0,x1,y,e,z,h=1.02):   # edge of a floor towards the well: panelled board, white underneath
    F=lev(WY(y,e),z); rect('s2oak',F,x0,x1,-h,.0); x1-x0>1.2 and pan(F,x0+.28,x1-.28,-h+.17,-.17,field=.08,turn=False); run('s2oak',F,x0,x1,[(0,-h),(.04,-h+.01),(.045,-h+.09),(.02,-h+.13),(0,-h+.14)]); run('s2oak',F,x0,x1,[(0,-.12),(.03,-.11),(.05,-.05),(.05,0),(0,0)])
    Q('s2wm',[(x0,y,z-h),(x1,y,z-h),(x1,y-e*.42,z-h),(x0,y-e*.42,z-h)],(0,0,-1.)); Q('s2wm',[(x0,y-e*.42,z-h),(x1,y-e*.42,z-h),(x1,y-e*.42,z-.55),(x0,y-e*.42,z-.55)],(0,-e,0))
NW=[]; [INST.setdefault(n,[]) for n in('standbal','standbals','standbalh')]
def level(x0,y0,x1,y1,z,g0=.2,g1=.2):   # level balustrade; g0, g1: what its ends leave to a newel (0 at a wall)
    P=np.array([x0,y0],float); D=np.array([x1,y1],float)-P; l=float(np.linalg.norm(D)); D/=l; F=lambda u,v,d:(P[0]+D[0]*u-D[1]*d,P[1]+D[1]*u+D[0]*d,z+v)
    run('s2oak',F,g0-.02,l-g1+.02,[(-.20,0),(-.20,.12),(-.16,.175),(-.12,.19),(.12,.19),(.16,.175),(.20,.12),(.20,0)],D=UP); loft('s2rail',[F(u,3.19,0.) for u in np.linspace(g0-.04,l-g1+.04,4)],UP,RAIL); n=max(1,round((l-g0-g1)/.6175)); a=math.degrees(math.atan2(D[1],D[0])); INST['standbal']+=[(*F(g0+(l-g0-g1)*(i+.5)/n,0.,0.),a) for i in range(n)]
def steps(f,xo):
    s,r=f.s,f.r; T=lambda t,x,z:(s*x,f.y(t),z); D=(0,-f.e,0); x0,x1=XL+.30,xo-.30; pr=[(0,-.10),(-.04,-.10),(-.07,-.075),(-.075,-.035),(-.055,-.004),(-.03,0),(.06,0)]
    for i in range(f.n+1):
        t,z=i*G,f.z0+(i+1)*r; Q('s2wall',[T(t,XL,z-r),T(t,xo,z-r),T(t,xo,z-.05),T(t,XL,z-.05)],D)
        c0=CID[0]; grid('s2oak',[[T(t+q,x,z+h) for q,h in(pr if i<f.n else pr[:-1]+[(.06,-.012)])] for x in np.linspace(XL,xo,4)],[[(x/4,j*.02+i*.13) for j in range(len(pr))] for x in np.linspace(XL,xo,4)]); way(c0,(0,-f.e*.6,1.))
        c0=CID[0]; grid('s2nose',[[T(t+q,x,z+h) for q,h in((-.077,-.045),(-.066,-.002),(-.03,.012),(.05,.012),(.055,.0))] for x in(x0,x1)],[[(0,0)]*5]*2); way(c0,(0,-f.e*.4,1.))
        if i<f.n: [Q('s2oak',[T(t+.06,p,z),T(t+.06,q,z),T(t+G,q,z),T(t+G,p,z)],UP) for p,q in((XL,x0),(x1,xo))]; Q('satread',[T(t+.05,x0,z+.008),T(t+.05,x1,z+.008),T(t+G,x1,z+.008),T(t+G,x0,z+.008)],UP,sc=(2.,2.))
def soffit(f,xs):
    s,L=f.s,f.len; T=lambda t,x:(s*x,f.y(t),f.N(t)-1.09); Q('s2ceil',[T(0,XV),T(0,xs),T(L,xs),T(L,XV)],(0,0,-1.)); FU=lambda u,v,d:(s*(XV+u),f.y(v),f.N(v)-1.09-d); w=xs-XV; k=2 if L<8 else 3; c=[(.35+(L-.6)*i/k,.35+(L-.6)*(i+1)/k-.2) for i in range(k)]; [ring('s2wm',FU,R(.42,w-.35,p,q),[(0,0),(.02,.045),(.07,.055),(.11,.02),(.12,0)]) for p,q in c]
def string(f,xa,xb,wall=False):   # closed string from the lane's face xa to the far face xb, with its balusters and handrail. wall: the rail runs into a pier at the head
    s,L=f.s,f.len; g=1. if xb<xa else -1.; xc,h=(xa+xb)/2,abs(xa-xb)/2+.045; Fl=lambda u,v,d:(s*(xa+g*d),f.y(u),f.N(u)+v); Ff=lambda u,v,d:(s*(xb-g*d),f.y(u),f.N(u)+v); q=f.r/G
    rect('s2oak',Fl,-.08,L+.08,-.72,.36,0.); rect('s2oak',Ff,-.08,L+.08,-1.09,.36,0.); pan(Ff,.45,L-.35,-.80,.12,turn=False); run('s2oak',Ff,-.08,L+.08,[(0,-1.09),(.045,-1.08),(.045,-1.0),(.02,-.95),(0,-.95)])
    run('s2oak',lambda u,v,d:(s*(xc+d),f.y(u),f.N(u)+v),-.08,L+.08,[(-h+.04,.34),(-h,.375),(-h-.01,.42),(-h+.02,.455),(h-.02,.455),(h+.01,.42),(h,.375),(h-.04,.34)],D=UP)
    B=np.linspace(.47,L-.30,round((L-.77)/.605)+1); [INST['standbalh' if t>L-.5 and not wall else 'standbals'].append((s*xc,f.y(t),f.N(t),90.)) for t in B]
    if wall: P=[(t,f.N(t)+2.77) for t in np.linspace(-.08,L+.02,8)]
    else:   # the rail sweeps up to the height of the level one at the head of the flight
        a=2.77-1.1*q; H=lambda w:a+q*1.18*(w-2*w*w+w**3)+(3.19-a)*(3*w*w-2*w**3); P=[(t,f.N(t)+2.77) for t in np.linspace(-.08,L-1.1,7)]+[(L-1.1+1.18*w,f.z1+H(w)) for w in(.2,.4,.6,.8,1.)]
    loft('s2rail',[(s*xc,f.y(t),z) for t,z in P],UP,RAIL)
def rake(f):   # the oak on the outer wall over a flight: skirting, dado, handrail and tall panels, all on the slope
    s,L,N=f.s,f.len,f.N; F=lambda u,v,d:(s*(XW-d),f.y(u),N(u)+v); tp=lambda t,v:min(v,over(f.k,s,f.y(t))-.20-N(t)); C=parts(0,L,gap=.15,w=(1.3,1.3))
    rect('s2oak',F,0,L,-.72,.36,.055); run('s2oak',F,0,L,[(0,.34),(.055,.34),(.07,.38),(.05,.43),(0,.44)])
    for lo,hi,rows in((.44,2.42,((.62,1.74),(1.90,2.27))),(2.84,6.92,((3.10,6.72),))):
        x=[0.]+[v for c in C for v in c]+[L]
        for p,q in zip(x[::2],x[1::2]):
            a,b=tp(p,hi),tp(q,hi); o=rr(); q-p>.02 and min(a,b)-lo>.05 and poly('s2oak',F,[(p,lo),(q,lo),(q,b),(p,a)],.006,uvf=lambda u,v:(v/4+o[0],u/2+o[1]))
        for a,b in C:
            ok=[]
            for v0,v1 in rows:
                p,q=tp(a,v1),tp(b,v1)
                if min(p,q)-v0>.33: ppan(F,[(a,v0),(b,v0),(b,q),(a,p)],field=.10 if v1-v0>.5 else .05); ok.append((v0,min(p,q),p,q))
            v=lo
            for v0,w,p,q in ok: rect('s2oak',F,a,b,v,v0,.006,off=rr()); v=w
            if ok and hi-v>.05: h=min(tp(a,hi),tp(b,hi)); h-v>.05 and rect('s2oak',F,a,b,v,h,.006,off=rr())
    run('s2rail',F,.30,L,WR); scroll(F,.30)
for (k,s),f in FT.items():
    opn=(k,s)==(3,1); steps(f,8.80 if opn else XW); soffit(f,9.2 if k==3 else 9.74 if (k,s)==(0,-1) else XW); string(f,XL,XV); ys=[f.y0,f.y(f.len)]
    if k<3: ys+=[y for y in(YD[f.U],YD[ST[k+1][1]] if s<0 else 9e9,ST[k+1][4]) if min(ys[:2])+.01<y<max(ys[:2])-.01]
    ys=sorted(set(ys),reverse=f.e<0); t_o=lambda y:min(over(k,s,y-1e-4*f.e if y==ys[-1] else y),Z['C'] if (k,s)==(2,-1) else 9e9)
    if opn: string(f,8.80,9.20,True); ground(s*XW,-s,[(ys[0],Z['C']+7.49),(ys[-1],Z['C']+7.49),(ys[-1],BT),(ys[0],BT)]); [pan(lev(WX(s*XW,-s),0),a,b,Z['C']+7.75,BT-.25) for a,b in parts(ys[-1],ys[0],w=(1.3,1.3))]; continue
    ground(s*XW,-s,[(ys[0],f.N(0)-1.09),(ys[-1],f.N(f.len)-1.09)]+[(y,t_o(y)) for y in ys[::-1]]); rake(f)
    NW.append((s*XI,f.y0-f.e*.28,f.z0)); s<0 or NW.append((s*XI,f.y(f.len)-.28,f.m))
    if s<0: NW.append((s*XI,f.y(f.len)+.28,f.z1))
NW+=[(XI,YD['C']+.28,Z['C']),(XI,ST[3][4]-.28,LM[3]),(XI,YD['B']+.28,Z['B'])]
for k,(L,U,_,_,yl,yt) in enumerate(ST):
    m=LM[k]; lip(-XV,XV,yl,1,m); lip(-XV,XV,YD[U],-1,Z[U]); level(-XI,yl-.28,XI,yl-.28,m); level(-XI,YD[U]+.28,XI,YD[U]+.28,Z[U]); [beam(y,*sorted((s*XV,s*XW)),z-1.12,.55,ends=True) for s in(1,-1) for y,z in((yl-.30,m),(YD[U]+.30,Z[U]))]
    rect('s2ceil',CE(m-.6),-XW-.9,XW,yt-.05,yl); beam((yl+yt)/2-.2,-XW,XW,m-.92,.32); [ring('s2wm',CE(m-.6),R(a+.35,b-.35,p,q),[(0,0),(.02,.045),(.07,.055),(.11,.02),(.12,0)]) for a,b in((-XW,-XV),(-XV,XV),(XV,XW)) for p,q in((yt+.35,(yl+yt)/2-.75),((yl+yt)/2+.35,yl-.85))]
    top=LM[k+1]-.6 if k<3 else BT; H=top-m; rect('floor2',FL(m),-XW,XW,yt,yl,sc=(3.182,3.182)); kw=dict(rows=((3.39,6.95),),pw=(1.25,2.35),zc=min(7.57,H-.43)); kw['rows']=((3.39,kw['zc']-.45),); oakwall(WY(yt,1),-XW,XW,m,H,**kw); ye=min(yl,ST[k+1][4]) if k<3 else yl
    for s in(1,-1):
        F=WX(s*XW,-s); oakwall(F,yt,ye,m,H,ea=1,eb=0,**kw)
        if yl-ye>.1: h=6.75; oakwall(F,ye,yl,m,h+.05,ea=0,eb=0,rows=((3.39,5.95),),pw=(1.1,1.1),zc=6.32); ground(s*XW,-s,[(ye,m+h),(yl,m+h),(yl,over(k,s,yl)),(ye,over(k,s,ye+.001))])
        (k,s)==(3,1) or post(*sorted((s*(XW-.09),s*(XW+.02))),yl-.02,yl+.20,m,m+min(6.75 if k==1 else 7.2,H))
# the side of the F to E flight that hangs below the ceiling of F Deck, and the guard rail round the open side of the well on B
f=FT[0,-1]; ground(-9.73,-1,[(YD['F'],f.so(YD['F'])),(YD['E'],f.so(YD['E'])),(YD['E'],Z['F']+TOP['F']),(YD['F'],Z['F']+TOP['F'])],'s2wall'); level(XI,YD['B']+.28,XW,YD['B']+.28,Z['B'],g1=0.); lip(XV-.01,XW,YD['B'],-1,Z['B'])
LAMPS=[]; lam=lambda x,y,z,e=78:(LAMPS.append((x,y,z,0.)),lamp(x,y,z-.66,e,(1,.87,.72),.14))
fill=lambda x0,x1,y0,y1,z,e:lamp((x0+x1)/2,(y0+y1)/2,z,e,(1,.92,.82),abs(x1-x0),'AREA',h=abs(y1-y0),to=((x0+x1)/2,(y0+y1)/2,z-4.))
for k in range(3): z=LM[k+1]-.6; yl,yt=ST[k+1][4:]; [lam(s*6.1,yl-2.0,z,84) for s in(1,-1)]; lam(0,yl-2.0,z,70); fill(-8.4,8.4,yt+.6,yl-.8,z-.5,170)
for k in range(4): [fill(s*3.9,s*8.6,min(f.y0,f.y(f.len))+.5,max(f.y0,f.y(f.len))-.5,(over(k,s,f.y0)+over(k,s,f.y(f.len)-1e-3*f.e))/2-1.0,50) for s in(1,-1) for f in(FT[k,s],) if k<3]
# ---------------- walls of the halls. ledge: the corner where a hall is wider than the stairs
def ledge(L,s,xh,**k): y=YD[L]; abs(xh)-XW>.6 and oakwall(WY(y,1),*sorted((s*XW,xh)),Z[L],TOP[L],ea=0 if s>0 else 1,eb=1 if s>0 else 0,**k); post(*sorted((s*(XW-.07),s*(XW+.22) if abs(xh)-XW>.6 else xh+s*.02)),y-.07,y+.25,Z[L],Z[L]+TOP[L])
def words2(F,t,a,b,c,e,d,m='sasgn'): u=SS[t]; Q(m,[F(a,c,d),F(b,c,d),F(b,e,d),F(a,e,d)],nf(F),uv=[(u[0]+.01,u[2]),(u[1]-.01,u[2]),(u[1]-.01,u[3]),(u[0]+.01,u[3])])
def plate(f,t,x,v,w=.95,h=.17,d=.02,mir=False): g=(lambda u,v_,d_:f(-u,v_,d_)) if mir else f; x=-x if mir else x; slab('brass',g,x-w/2-.03,x+w/2+.03,v-h/2-.03,v+h/2+.03,d-.02,d); words2(g,t,x-w/2,x+w/2,v-h/2,v+h/2,d+.004)
def cask(x,y,z,h,P,seg,md=None,m='s2turn'):   # a round casing that leans aft with the mast, two inches to the foot
    c0=CID[0]; A=np.linspace(0,2*pi,seg+1); g=[[(x+r*(md(a) if md else 1.)*math.cos(a),y-v/6.+r*(md(a) if md else 1.)*math.sin(a),z+v) for r,v in P] for a in A]; grid(m,g,[[(v/4.,a*1.2/2.) for r,v in P] for a in A]); way(c0,('from',(x,y-h/12.,z+h/2)))
def mast(x,y,z,h,r):   # round oak casing of twelve staves (a guess) round the steel mast
    md=lambda a:1.-.040*max(0.,abs(math.cos(6*a)))**40; cask(x,y,z,h,[(r,0),(r,h)],192,md); cask(x,y,z,h,[(r,0),(r+.09,0),(r+.09,.30),(r+.06,.36),(r+.02,.41),(r-.01,.41)],40); cask(x,y,z,h,[(r-.01,2.90),(r+.05,2.95),(r+.09,3.0),(r+.09,3.05),(r-.01,3.08)],40); cask(x,y,z,h,[(r-.01,h-.62),(r+.03,h-.58),(r+.05,h-.40),(r+.12,h-.26),(r+.20,h-.14),(r+.20,h)],40)
# ---- B Deck: the deck house
z=Z['B']; H=TOP['B']; kB=dict(zc=OC,rows=OR); ya=-402.65; oakwall(WY(ya,-1),-9.2,9.6,z,H,**kB)
for F,xh,a,b,dp,hg in((WX(-9.2,1),-9.2,-411.5,-408.9,.70,0),(WX(9.6,-1),9.6,-410.8,-408.2,.32,1)): oakwall(F,YD['B'],ya,z,H,doors=[(a,b,6.4)],ea=0,eb=1,**kB); door(F,z,a,b,6.4,'boatdeck',lf='s2dw',hinge=hg,deep=dp); ledge('B',1 if xh>0 else -1,xh)
rect('floor2',FL(z),-9.2,9.6,YD['B'],ya,sc=(3.182,3.182)); rect('s2ceil',CE(z+H),-9.7,9.7,-427.6,ya); [beam(y,-9.2,9.6,z+H-.42,.42) for y in(-404.3,-407.4,-410.5,-413.6,-417.3,-420.6,-424.1)]; mast(0.,-405.15,z,H,1.15)
for s,W in((1,(-416.7,-423.7)),(-1,(-416.8,-423.8))): upper(lev(WX(s*XW,-s),z),-427.5,YD['B'],W,1,0)
F=lev(WY(-427.5,1),z); RW=(-4.9,4.9); wallr('s2base',F,-XW,XW,2.9,8.7,[(u-.8,u+.8,4.6,6.2) for u in RW],0.,turn=True); run('s2oak',F,-XW,XW,DR,1,1); run('s2oak',F,-XW,XW,[(d,v+OC) for d,v in CO],1,1)
for p,q in cut(-XW,XW,[(u-.95,u+.95) for u in RW]):
    stiles(F,p,q,parts(p,q),[(3.08,5.6),(5.6,OC+.02)]); [([pan(F,a,b,c,e,field=.12 if e-c>1.3 else .07) for c,e in OR],rails(F,a,b,OR,3.08,OC+.02)) for a,b in parts(p,q)]
for u in RW:   # the two round lights in the after wall
    rim(F,u-.95,u+.95,3.08,OC+.02,(u-.8,u+.8,4.6,6.2)); A=sorted({round(a,5) for a in np.linspace(0,2*pi,25)[:-1]}|{pi/4,3*pi/4,5*pi/4,7*pi/4}); I=lambda a:(u+.5*math.cos(a),5.4+.5*math.sin(a)); O=lambda a:(lambda k:(u+.8*math.cos(a)/k,5.4+.8*math.sin(a)/k))(max(abs(math.cos(a)),abs(math.sin(a))))
    for a,b in zip(A,A[1:]+[A[0]+2*pi]): Q('s2oak',[F(*I(a),0.),F(*O(a),0.),F(*O(b),0.),F(*I(b),0.)],nf(F),uv=[(q[1]/4,q[0]/2) for q in(I(a),O(a),O(b),I(b))])
    C_=[I(a) for a in np.linspace(0,2*pi,25)[:-1]]; ring('brass',F,C_,[(-.11,0),(-.11,.04),(-.06,.07),(0,.05),(0,-.02)]); c0=CID[0]; grid('s2wm',[[F(*C_[i%24],d) for d in(-.02,-1.15)] for i in range(25)],[[(i*.13/4,-d/2) for d in(-.02,-1.15)] for i in range(25)]); way(c0,('to',F(u,5.4,-.6))); poly('pane',F,C_,-1.1); lamp(*F(u,5.4,-1.0),70,(.88,.94,1.),.8,'AREA',h=.8,to=F(u,5.2,6.))
[lam(x,y,z+H,78) for x in(-6.2,6.2) for y in(-405.8,-412.0)]; [lam(s*6.1,-422.3,z+H,78) for s in(1,-1)]; lam(0,-418.9,z+H,78); fill(-8.4,8.4,-413.4,-403.4,z+H-.6,90); fill(-8.4,8.4,-426.6,-415.,z+H-.6,120)
for s in(1,-1): Q('x_deck',[(s*10.4,-450,z-.08),(s*45.6,-450,z-.08),(s*45.6,-384,z-.08),(s*10.4,-384,z-.08)],UP); [tube('x_white',[(s*45.,-450,z+h),(s*45.,-384,z+h)],.035,4) for h in(1.,2.,3.)]; box('x_deck',*sorted((s*44.85,s*45.15)),-450,-384,z+3.42,z+3.52); [tube('x_white',[(s*45.,y,z),(s*45.,y,z+3.45)],.035,4) for y in range(-450,-384,6)]
sign('B. DECK.',-4.6,-408.95,z+H-.42,1.4,.42,'x')
# ---- C Deck: the great hall outside the library
z=Z['C']; H=8.4; XR,XS,GX,YF,YS,YA=10.15,24.1,10.8,-398.3,-401.4,-420.7; zg=z+7.49; yc=YD['C']; SP=lambda x0:[(x0,YS),(XS,YS),(XS,-413.8),(21.3,-413.8),(16.95,YA),(x0,YA)]; fs=(3.182,3.182)
rect('floor2',FL(z),-XR,XR,YS,YF,sc=fs); rect('floor2',FL(z),-XW,XW,yc,YS,sc=fs); [poly('floor2',FL(z),[(s*x,y) for x,y in SP(XW)],0.,sc=fs) for s in(1,-1)]; rect('s2ceil',CE(z+H),-XR,XR,YS,YF); rect('s2ceil',CE(z+H),-XW,XW,yc,YS); [poly('s2ceil',CE(z+H),[(s*x,y) for x,y in SP(GX)],0.) for s in(1,-1)]
oakwall(WY(YF,-1),-XR,XR,z,H,doors=[(-1.75,.85,6.62)]); door(WY(YF,-1),z,-1.75,.85,6.62,'library2',deep=.35); plate(lev(WY(YF,-1),z),'LIBRARY',-.45,7.18,.9,.2,.03)
def diag(P,Q_,s):   # a slanting wall from P to Q, facing the hall
    P,Q_=np.array(P,float),np.array(Q_,float); t=Q_-P; l=float(np.linalg.norm(t)); t/=l; n=np.array([-t[1],t[0]])*s; return (lambda u,v,d:(P[0]+t[0]*u+n[0]*d,P[1]+t[1]*u+n[1]*d,v)),l
for s in(1,-1):
    so=lambda a,b:tuple(sorted((s*a,s*b))); oakwall(WX(s*XR,-s),YS,YF,z,H,ea=-1,eb=1); w=(*so(16.75,21.05),3.36,6.40); F=WY(YS,-1); oakwall(F,*so(XR,XS),z,H,wins=[w],ea=-1 if s>0 else 1,eb=1 if s>0 else -1); f=lev(F,z)
    sash(f,*w,2,1,'pane',w=.05); x=np.linspace(w[0]-.1,w[1]+.1,61); g=lambda u:-.33+.05*math.sin(u*14.+1.3*math.sin(u*3.1)); c0=CID[0]; grid('silk',[[f(u,v,g(u)) for v in(3.26,4.9,6.5)] for u in x],[[(u*1.35/2,v/2) for v in(3.26,4.9,6.5)] for u in x]); way(c0,nf(F)); lamp((w[0]+w[1])/2,YS+1.1,z+4.9,60,(1,.86,.66),2.,'AREA',h=2.6,to=((w[0]+w[1])/2,YS-1,z+4.9))
    a,b=((-409.7,-407.1) if s>0 else (-410.6,-408.0)); F=WX(s*XS,-s); oakwall(F,-413.8,YS,z,H,doors=[(a,b,6.4)]); door(F,z,a,b,6.4,'promc',deep=.40); oakwall(WY(-413.8,1),*so(21.3,XS),z,H,ea=0 if s>0 else 1,eb=1 if s>0 else 0); F,l=diag((s*16.95,YA),(s*21.3,-413.8),s); oakwall(F,0,l,z,H,ea=0,eb=0)
    F=WY(YA,1); d=so(12.0,14.4); oakwall(F,*so(XW,16.95),z,H,doors=[(*d,6.4)],ea=0,eb=0); f=lev(F,z); surround('s2oak',f,*d,6.4); jamb('s2wall',f,*d,0,6.4,-.2,0.); rect('dark',f,*d,0,6.4,-.2); Q('s2sill',[(d[0],YA-.22,z+.012),(d[1],YA-.22,z+.012),(d[1],YA+.02,z+.012),(d[0],YA+.02,z+.012)],UP); INST.setdefault('sadp',[]).append((d[0]+.02,YA-.09,z+.02,0.)); plate(f,'DECK STORE',s*13.2,6.98,.95,.19,.03)
    # girder on its column
    U=lambda u,v,d:(s*u,v,zg-d); Y=[YA,-417.3,-413.0,-407.2,YS]; rect('s2base',U,XW,GX,YA,YS,0.); [rect('s2oak',U,p,q,YA,YS,.006,turn=True,off=rr()) for p,q in((XW,XW+.26),(GX-.26,GX))]; [rect('s2oak',U,XW+.26,GX-.26,p,q,.006,off=rr()) for p,q in((YA,YA+.35),(-417.6,-417.0),(-413.75,-412.05),(-407.5,-406.9),(YS-.35,YS))]; [pan(U,XW+.26,GX-.26,p,q) for p,q in((YA+.35,-417.6),(-417.0,-413.75),(-412.05,-407.5),(-406.9,YS-.35))]
    LIP=[(0,7.49),(.05,7.50),(.065,7.55),(.04,7.60),(.02,7.63),(.02,7.76),(.05,7.80),(.07,7.86),(0,7.88)]; Fo=lambda u,v,d:(s*(GX+d),u,z+v); Fi=lambda u,v,d:(s*(XW-d),u,z+v); run('s2oak',Fo,YA,YS,LIP); rect('s2wm',Fo,YA,YS,7.86,8.4); run('s2oak',Fi,yc,YS,LIP); rect('s2wm',Fi,yc,YS,7.86,8.4); post(*so(9.30,XR+.03),YS-.03,YS+.50,z,zg); Q('s2wm',[(s*XW,YS,zg),(s*XR,YS,zg),(s*XR,YS,z+H),(s*XW,YS,z+H)],(0,1.,0))
    [beam(y,*so(GX,x),z+7.86) for y,x in((-404.4,XS),(-407.4,XS),(-410.4,XS),(-413.4,XS),(-416.6,19.55))]; [lam(s*x,y,z+H,76) for x,y in((14.6,-402.9),(14.6,-405.9),(14.6,-408.9),(14.6,-411.9),(20.6,-402.9),(20.6,-405.9),(20.6,-411.9),(13.8,-415.),(13.8,-418.6))]; fill(*so(GX+.5,XS-1.),-413.,YS-.8,z+7.75,330); fill(*so(GX+.5,18.),-419.9,-414.2,z+7.75,150)
[beam(y,-XW,XW,z+7.86) for y in(-406.9,-410.2)]; beam(YS+.30,-XR,XR,z+7.86); [lam(x,y,z+H,72) for x in(-5.,5.) for y in(-405.0,-408.6,-412.1)]; [lam(x,-399.9,z+H,50) for x in(-5.4,5.4)]; fill(-8.4,8.4,-413.4,YS-.4,z+7.7,190); mast(0.,-403.6,z,H,1.25); INST['standcol']=[(s*9.94,-412.9,z,0. if s>0 else 180.) for s in(1,-1)]
NW.append((-9.38,yc+.28,z)); level(-9.38,yc+.28,-9.38,YA,z,g1=0.); NW.append((9.0,yc+.28,z)); f=FT[3,1]; F=lambda u,v,d:(9.2+d,f.y(u),z+v); hh=lambda t:f.N(t)-1.09-z   # starboard: the wall under the rising flight
t1=(1.09-f.r)*G/f.r; ground(9.2,1,[(f.y(t1),z),(f.y(f.len),z),(f.y(f.len),z+hh(f.len))]); run('s2oak',F,t1+.75,f.len,SK,0,0); [ppan(F,[(a,.62),(b,.62),(b,hh(b)-.22),(a,hh(a)-.22)],field=.08) for a,b in((2.75,3.95),(4.15,5.30),(5.50,6.52))]
f=FT[3,-1]; t2=(zg+1.09-f.z0-f.r)*G/f.r; ground(-9.2,-1,[(f.y(0),f.N(0)-1.09),(f.y(t2),zg),(f.y(0),zg)]); F=lambda u,v,d:(-9.2-d,f.y(u),v); hh=lambda t:f.N(t)-1.09; [ppan(F,[(a,hh(a)+.25),(b,hh(b)+.25),(b,zg-.2),(a,zg-.2)],field=.08) for a,b in((.3,1.7),(1.9,3.5))]; run('s2oak',lambda u,v,d:(-9.2-d,f.y(u),f.N(u)+v),0,t2-.1,[(0,-1.09),(.045,-1.08),(.045,-1.0),(.02,-.95),(0,-.95)])
[sign('C. DECK.',s*12.6,-410.4,z+7.83,1.5,.46,'x') for s in(1,-1)]
# ---- D Deck: outside the dining saloon
z=Z['D']; H=TOP['D']; kD=dict(zc=8.6,rows=((3.39,7.0),(7.25,8.1))); yf,ya=-402.7,-413.3; F=WY(yf,-1); oakwall(F,-14.6,15.,z,H,doors=[(-2.95,1.80,6.6)],**kD); door(F,z,-2.95,1.80,6.6,'dining2',deep=.2); words2(lev(F,z),'DINING SALOON',-1.7,.55,7.25,7.70,.08,'sasgn'); ring('s2oak',lev(F,z),R(-1.7,.55,7.25,7.70),[(-.10,0),(-.10,.09),(-.06,.12),(0,.085)])
for s,xh,a,b,o0,o1 in((-1,-14.6,-409.2,-406.7,-14.58,-10.30),(1,15.,-409.0,-406.5,10.40,14.98)):
    F=WX(xh,-s); oakwall(F,ya,yf,z,H,doors=[(a,b,6.6)],**kD); door(F,z,a,b,6.6,'deckD4',lf='sad5',hinge=int(s>0),deep=.15 if s<0 else .18,tr=(1.,1.)); F=WY(ya,1); f=lev(F,z); x0,x1=sorted((xh,s*10.2)); wallr('s2base',f,x0,x1,0,H,[(o0,o1,0.,7.4)],0.,turn=True); surround('s2oak',f,o0,o1,7.4,tr=(.02,.3) if s<0 else (.3,.02)); jamb('s2wall',f,o0,o1,0,7.4,-.30,0.); Q('floor2',[(o0,ya-.32,z),(o1,ya-.32,z),(o1,ya,z),(o0,ya,z)],UP,sc=fs); portal(F,o0,o1,7.4,'deckD4',z=z,kind='open'); run('s2oak',f,x0,x1,[(d,v+8.6) for d,v in CO],1 if s<0 else -1,-1 if s<0 else 1); [pan(f,p,q,7.72,8.42,field=.06) for p,q in parts(o0+.05,o1-.05)]
    x0,x1=sorted((s*XW,s*10.2)); F=WY(YD['D'],1); oakwall(F,x0,x1,z,H,ea=0 if s>0 else -1,eb=-1 if s>0 else 0,pw=(.7,.7),**kD); oakwall(WX(s*10.2,s),ya,YD['D'],z,H,ea=1,eb=-1,pw=(.6,.6),**kD); post(*sorted((s*(XW-.07),s*(XW+.13))),YD['D']-.07,YD['D']+.12,z,z+H); rect('floor2',FL(z),*sorted((s*10.2,xh)),ya,YD['D'],sc=fs); rect('s2ceil',CE(z+H),*sorted((s*XW,xh)),ya,yf)
rect('floor2',FL(z),-14.6,15.,YD['D'],yf,sc=fs); rect('s2ceil',CE(z+H),-XW,XW,YD['C'],yf); [beam(y,-14.6,15.,z+H-.42,.42) for y in(-404.5,-407.4,-410.3)]; [lam(x,y,z+H,80) for x in(-11.8,-4.3,4.3,12.) for y in(-405.9,-408.9)]; [lam(x,-412.9,z+H,60) for x in(-5.6,5.6)]; fill(-14.,14.4,-412.6,-403.4,z+H-.7,330); sign('D. DECK.',-6.6,-405.95,z+H-.42,1.4,.42,'x')
# ---- E Deck: the purser's office, after the photograph
z=Z['E']; H=TOP['E']; yf=-403.; kE=dict(zc=7.9,rows=((3.39,6.55),(6.82,7.52))); F=WY(yf,-1); f=lev(F,z); DO=(-.85,1.45,6.62); WI=(-9.42,-1.62,3.42,7.55); oakwall(F,-9.75,10.1,z,H,doors=[DO],wins=[WI],eb=0,**kE); door(F,z,*DO,'deckE6',lf='sapo',deep=.13,d=-.05)
WN=[(-9.42,-7.05),(-6.70,-4.45),(-4.10,-1.62)]; ring('s2oak',f,R(*WI),[(-.12,0),(-.12,.05),(-.06,.075),(0,.06),(0,-.10)])
for a,b in((-7.05,-6.70),(-4.45,-4.10)): slab('s2oak',f,a,b,3.42,7.55,-.10,.05,turn=True); slab('s2oak',f,a+.09,b-.09,3.5,7.45,.05,.085,turn=True)
for a,b in WN:   # sliding windows of rolled glass, let down to the counter; open, they stood behind the oak panels above
    rect('obs',f,a+.1,b-.1,3.5,6.0,-.085,sc=(1.,1.)); [slab('s2oak',f,p,q,c,e,-.08,d,turn=e-c>1) for p,q,c,e,d in((a,a+.13,3.42,6.0,.01),(b-.13,b,3.42,6.0,.01),(a+.13,b-.13,3.42,3.62,.01),(a,b,5.90,6.20,.045))]; rect('s2oak',f,a,b,6.2,7.55,-.02,turn=True); pan(f,a+.10,b-.10,6.30,7.45,-.02,field=.06); run('s2oak',f,a,b,[(.045,5.90),(.075,5.93),(.08,6.0),(.06,6.05),(.045,6.06)]); [slab('brass',f,x-.09,x+.09,3.64,3.70,.01,.05) for x in(a+.6,b-.6)]
slab('s2oak',f,-9.55,-1.55,3.27,3.39,0,.80); run('s2oak',f,-9.55,-1.55,[(.80,3.26),(.83,3.28),(.84,3.33),(.83,3.38),(.80,3.40)]); c0=CID[0]; Q('s2oak',[(x,yf-d,z+3.27) for x,d in((-9.55,0),(-1.55,0),(-1.55,.8),(-9.55,.8))],(0,0,-1.))
for x in(-9.35,-6.88,-4.28,-1.78): P=[(0,3.27),(.62,3.27),(.60,3.15),(.42,3.06),(.24,2.92),(.13,2.70),(.09,2.45),(0,2.40)]; c0=CID[0]; slabp('s2oak',lambda u,v,d:(x+d,yf-u,z+v),P,-.09,.09,.02,k=1); way(c0,('from',(x,yf-.2,z+3.)))
slab('s2oak',f,-1.12,1.72,6.90,7.02,0,.22); run('s2oak',f,-1.12,1.72,[(.22,6.90),(.26,6.92),(.28,6.98),(.32,7.03),(.32,7.08),(0,7.10)]); plate(f,'PURSER',.3,6.97,.92,.10,.345)
def rack(f,a,b,c=3.50,e=6.36):   # letter rack with a round carved top
    x=(a+b)/2; w=(b-a)/2; [slab('s2oak',f,p,q,c,e,0,.36,turn=True) for p,q in((a,a+.13),(b-.13,b))]; rect('s2oak',f,a+.13,b-.13,c,e,.03); slab('s2oak',f,a-.06,b+.06,c-.13,c,0,.44); run('s2oak',f,a-.06,b+.06,[(.44,c-.14),(.47,c-.11),(.47,c-.04),(.44,c)]); slab('s2oak',f,a+.13,b-.13,e-.05,e+.02,0,.36)
    for i in range(3):
        v=c+.10+i*.93; slab('s2oak',f,a+.13,b-.13,v-.05,v,.03,.34); slab('s2oak',f,a+.13,b-.13,v,v+.10,.31,.34)
        for j in range(4):
            u=a+.40+j*(b-a-.80)/3.+rn.normal(0,.02); k=(i*4+j*5)%12; h=.62+.04*float(rn.random()); o=.02+.5*float(rn.random())*.04
            if (i,j) not in((2,2),(0,2)): U0,V0=(k%4)/4.,1-(k//4+1)/3.; g=[f(u-.21,v+.02,.27),f(u+.21,v+.02,.27),f(u+.21+o,v+.02+h,.13),f(u-.21+o,v+.02+h,.13)]; Q('sabook',g,nf(F),uv=[(U0,V0),(U0+.25,V0),(U0+.25,V0+1/3.),(U0,V0+1/3.)])
            j<3 and slab('dark',f,u+(b-a-.80)/6.-.018,u+(b-a-.80)/6.+.018,v+.02,v+.55,.06,.13)
    top=lambda u:6.52+.46*math.sqrt(max(0.,1-((u-x)/(w+.05))**2)); X=np.linspace(-1,1,25)*(w+.02)+x; P=[(X[0],e),(X[-1],e)]+[(u,top(u)) for u in X[::-1]]; poly('s2oak',f,P,.30,sc=(4.,2.)); c0=CID[0]; grid('s2oak',[[f(u,top(u)+dv,d) for dv,d in((-.10,.30),(-.09,.36),(-.03,.40),(.02,.46),(.06,.47),(.07,.46),(.07,0.))] for u in X],[[(u/4,j*.05) for j in range(7)] for u in X]); way(c0,('from',f(x,6.3,.1))); [slab('s2oak',f,*sorted((x+q*(w-.10),x+q*(w+.16))),6.44,6.55,0,.47) for q in(-1,1)]; [slab('s2oak',f,*sorted((x+q*(w-.07),x+q*(w+.02))),4.7,6.40,.30,.42,turn=True) for q in(-1,1)]
    M_=cv2_read('tex/sa_urn.png'); c0=CID[0]; carve('s2turn',f,(x-w+.08,x+w-.08,6.40,6.40+.50),M_,.10,9,base=.278,thr=.03); way(c0,nf(F))
def cv2_read(p): im=bpy.data.images.load(os.path.abspath(p)); a=np.empty(im.size[0]*im.size[1]*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],4)[::-1,:,0]; bpy.data.images.remove(im); return np.asarray(a,float)
rack(f,2.05,4.35); P=[(5.55+.46*math.cos(t),6.35+.46*math.sin(t)) for t in np.linspace(0,2*pi,33)[:-1]]; poly('s2dial',f,P,.12,uvf=lambda u,v:(.5+(u-5.55)/.98,.5+(v-6.35)/.98)); ring('s2oak',f,P,[(-.12,0),(-.12,.14),(-.07,.19),(-.01,.19),(.02,.14),(.02,.12)]); ring('brass',f,P,[(-.005,.19),(.012,.205),(.03,.15),(.03,.12)])
oakwall(WX(-9.75,1),YD['E'],yf,z,H,doors=[(-409.,-406.4,6.6)],ea=0,eb=1,zc=7.9,rows=((3.45,7.52),)); door(WX(-9.75,1),z,-409.,-406.4,6.6,'deckE6',lf='sae',deep=.34); ledge('E',-1,-9.75); ledge('E',1,10.1,**kE)
F=WX(10.1,-1); f=lev(F,z); wallr('s2base',f,YD['E'],yf,0,H,[(-410.58,-403.02,0.,7.4)],0.,turn=True); surround('s2oak',f,-410.57,-403.03,7.39,tr=(.02,.02)); jamb('s2wall',f,-410.58,-403.02,0,7.4,-.42,0.); Q('floor2',[(10.1,-410.58,z),(10.5,-410.58,z),(10.5,-403.02,z),(10.1,-403.02,z)],UP,sc=fs); portal(F,-410.58,-403.02,7.4,'deckE6',z=z,kind='open')
rect('floor2',FL(z),-9.75,10.1,YD['E'],yf,sc=fs); rect('s2ceil',CE(z+H),-9.75,10.1,YD['E'],yf); rect('s2ceil',CE(z+H),-XW,XW,YD['D'],YD['E']); beam(-404.75,-9.75,10.1,z+7.50,.90); beam(-407.7,-9.75,10.1,z+H-.42,.42); INST['sabulb']=[(x,-404.42,z+7.62,0.) for x in(.4,-3.4,-7.2,4.2,8.)]; [lamp(x,-404.2,z+7.3,30,(1,.86,.70),.1) for x in(.4,-3.4,-7.2,4.2,8.)]
[lam(x,y,z+H,72) for x in(-5.6,5.6) for y in(-406.2,-409.3)]; fill(-9.,9.3,-410.,-405.6,z+7.8,200); sign('E. DECK.',6.2,-408.5,z+H-.02,1.4,.42,'x')
# ---- F Deck: the last hall in oak, with the stairs down to G Deck
z=Z['F']; H=TOP['F']; yf=-405.2; yq=YD['F']; F=WY(yf,-1); oakwall(F,-11.,9.8,z,H,doors=[(6.95,9.40,6.4)]); door(F,z,6.95,9.40,6.4,'deckF6',lf='safl',deep=.30); plate(lev(F,z),'GENTLEMEN',8.175,6.82,1.0,.18,.03)
for s,xh in((-1,-11.),(1,9.8)):
    F=WX(xh,-s); oakwall(F,yq,yf,z,H,doors=[(-410.6,-405.8,7.0)],zc=7.45); f=lev(F,z); surround('s2oak',f,-410.6,-405.8,7.0,tr=(1.,.9)); jamb('s2wall',f,-410.6,-405.8,0,7.0,-.36,0.); Q('floor2',[(xh,-410.6,z),(xh+s*.38,-410.6,z),(xh+s*.38,-405.8,z),(xh,-405.8,z)],UP,sc=fs); portal(F,-410.6,-405.8,7.0,'deckF6',z=z,kind='open')
ledge('F',1,9.8); GX0,GX1,YG=-9.7,-5.05,-409.9; oakwall(WY(yq,1),-11.,GX0,z,H,ea=1,eb=0,pw=(.9,.9)); post(GX0-.10,GX0+.10,yq-.05,yq+.22,z,z+H)
for x0,x1,y0,y1 in((-11.,GX0,yq,yf),(GX0,GX1,YG,yf),(GX1,9.8,yq,yf),(-XV,XV,-418.14,yq)): rect('floor2',FL(z),x0,x1,y0,y1,sc=fs)
rect('s2ceil',CE(z+H),-11.,9.8,YD['E'],yf); rect('s2ceil',CE(z+H),-11.,-XW,yq,YD['E']); rect('s2ceil',CE(z+H),XW,9.8,yq,YD['E']); ground(XW,-1,[(YD['E'],z+H),(yq,z+H),(yq,FT[1,1].so(yq)),(YD['E'],FT[1,1].so(YD['E']))]); [beam(y,-11.,9.8,z+H-.42,.42) for y in(-406.4,-408.9)]; [lam(x,-407.65,z+H,76) for x in(-7.6,-2.4,2.4,7.6)]; lam(-7.3,-410.,z+H,60); fill(-10.,9.,-410.2,-405.8,z+H-.6,190); sign('F. DECK.',-1.0,-408.9,z+H-.42,1.4,.42,'x')
f=FT[0,1]; g=FT[0,-1]   # panelled walls under the two lowest flights, towards the well, and under the landing
for q,s in((f,1),(g,-1)):
    F=lambda u,v,d:(s*(XV-d),q.y(u),z+v); hh=lambda t:q.N(t)-1.09-z; T0=0. if s<0 else (1.09-f.r)*G/f.r; T1=q.len if s>0 else (yq-g.y0); ground(s*XV,-s,[(q.y(T0),z),(q.y(T1),z),(q.y(T1),z+hh(T1)),(q.y(T0),z+max(hh(T0),0.))]); run('s2oak',F,T0+(.75 if s>0 else 0.),T1,SK,0,0)
    for a,b in(((2.7,4.1),(4.3,5.7)) if s>0 else ((.2,1.45),(1.65,2.9),(3.1,4.35),(4.55,5.7))): h=lambda t:hh(t)-.22; lo=.62 if s>0 else .70; [ppan(F,[(a,c),(b,c),(b,min(e,h(b))),(a,min(e,h(a)))],field=.08) for c,e in((lo,2.45),(2.65,9.)) if min(h(a),h(b))>c+.4]
F=lev(WY(-418.12,1),z); rect('s2wall',F,-XV,XV,0,LM[0]-1.0-z,turn=True); run('s2oak',F,-XV,XV,SK,1,1); [pan(F,a,b,.62,LM[0]-1.25-z) for a,b in parts(-XV,XV)]
F=lev(WY(yq,1),z); h=g.so(yq)-z; rect('s2wall',F,GX1,-XV,0,h,turn=True); run('s2oak',F,GX1,-XV,SK,0,0); [(pan(F,a,b,.70,2.70),pan(F,a,b,3.05,h-.3)) for a,b in parts(GX1,-XV,w=(1.,1.))]; post(GX1-.10,GX1+.10,yq-.05,yq+.20,z,z+h)
# the flight to G Deck: outside "the five decks" of oak, so painted boarding (a guess)
ng=14; rg=(Z['F']-Z['G'])/ng; gg=9.6/13; zG=Z['G']; YE=-419.7; T=lambda i,x,v=0.,q=0.:(x,YG-i*gg-q,z-i*rg+v); x0,x1=GX0+.10,GX1-.10
for i in range(ng):
    Q('sawhite',[T(i,x0,-rg),T(i,x1,-rg),T(i,x1,-.05),T(i,x0,-.05)],(0,-1.,0)); c0=CID[0]; grid('s2oak',[[T(i,x,h,q) for q,h in((0,-.10),(.04,-.10),(.07,-.075),(.075,-.035),(.055,-.004),(.03,0),(-.06,0 if i else -.012))] for x in(x0,x1)],[[(x/4,j*.02+i*.13) for j in range(7)] for x in(x0,x1)]); way(c0,(0,-.6,1.)); c0=CID[0]; grid('s2nose',[[T(i,x,h,q) for q,h in((.077,-.045),(.066,-.002),(.03,.012),(-.05,.012),(-.055,0.))] for x in(x0+.25,x1-.25)],[[(0,0)]*5]*2); way(c0,(0,-.4,1.))
    if i: Q('satread',[T(i,x0,.008,-gg),T(i,x1,.008,-gg),T(i,x1,.008,-.05),T(i,x0,.008,-.05)],UP,sc=(2.,2.))
Q('satread',[(x0,YE-.10,zG),(x1,YE-.10,zG),(x1,YG-13*gg,zG),(x0,YG-13*gg,zG)],UP,sc=(2.,2.)); zt=LM[0]-.6
for X,nx in((GX0,1),(GX1,-1)):
    ground(X,nx,[(YG,z-1.6),(YE,zG-.1),(YE,zt),(ST[0][4],zt),(ST[0][4],g.so(ST[0][4]+.001)),(yq,g.so(yq)),(yq,z),(YG,z)],'sawhite'); F=lambda u,v,d:(X+nx*d,YG-u,z-u*rg/gg+v); run('s2wm',F,0.,9.6,[(0,-.62),(.095,-.62),(.095,.40),(.06,.46),(0,.48)]); run('s2wm',F,2.40,9.75,[(0,2.62),(.03,2.63),(.05,2.68),(.03,2.73),(0,2.74)]); run('s2rail',F,2.45,9.5,[(d,v+.35) for d,v in WR]); [slab('s2wm',lev(WX(X,nx),z),y0,y1,-.95 if y0>yq else 0.,.02 if y0>yq else .6,0,.02) for y0,y1 in((yq,YG),)]
F=WY(YE,1); f=lev(F,zG); wallr('sawhite',f,GX0,GX1,0,zt-zG,[(-9.5,-5.2,0.,7.2)],0.,turn=True); surround('s2wm',f,-9.5,-5.2,7.2,tr=(.5,.5)); jamb('s2wm',f,-9.5,-5.2,0,7.2,-.08,0.); portal(F,-9.5,-5.2,7.2,'deckG4',z=zG,kind='open'); lam(-7.35,-418.95,zt,60); lam(-7.35,-415.2,g.so(-415.2)-.05,56)
[(NW.append((x,YG+.28,z)),level(x,YG+.28,x,yq,z,g1=0.)) for x in(GX0-.02,GX1+.02)]; lip(GX0,GX1,YG+.02,-1,z,.30)
# ---------------- pieces drawn once
INST['sanewel']=[(x,y,z,0.) for x,y,z in NW]; exec(part('# ---------------- column, balusters','for lo in(0,1): baluster(')); exec(part('def field(',"leaf('s2da'"))
for lo in(0,1): baluster('standbal',.70,2.51,lo); baluster('standbals',.86,2.24,lo,1.); baluster('standbalh',.86,2.54,lo,1.); SHOW('standbalh',lo); box('s2turn',-.09,.09,-.09,.09,2.66,3.02,skip='-z,+z',grain='z'); MAIN()
solid('standbal',[(-.33,.33,-.12,.12,0,3.1)]); [solid(n,[(-.31,.31,-.1,.1,-.2,2.75)]) for n in('standbals','standbalh')]; solid('sanewel',[(-.22,.22,-.22,.22,-.2,3.6)])
def newelp(lo):   # after the photograph: spirally fluted vase, turned rings, a square block that takes the rails, a flat cap and a ribbed ball
    SHOW('sanewel',lo); w=.21; sg=8 if lo else 16; S=lambda p:[(x,y,0) for x,y in((-p,-p),(p,-p),(p,p),(-p,p))]; box('s2turn',-w,w,-w,w,-1.14,1.02,grain='z',skip='-z,+z'); lo or sweep('s2turn',S(w),[(0,0),(.05,0),(.05,.30),(.02,.38),(0,.40)],closed=True); sweep('s2turn',S(w),[(0,.96),(.025,.99),(.04,1.04),(.02,1.08),(-w+.13,1.10)],closed=True)
    lathe('s2turn',[(.15,1.08),(.195,1.12),(.205,1.17),(.19,1.22),(.13,1.26)],(0,0,0),sg); v=np.linspace(1.26,2.12,9 if not lo else 4); lathe('s2turn',[(float(np.interp(q,[1.26,1.40,1.55,1.75,1.95,2.12],[.13,.18,.195,.178,.148,.138])),q) for q in v],(0,0,0),27 if not lo else 10,mod=(lambda a,k:1+.055*math.cos(9*a-k*1.03)) if not lo else None)
    lathe('s2turn',[(.138,2.12),(.185,2.15),(.195,2.20),(.185,2.26),(.15,2.29),(.122,2.34),(.122,2.40),(.15,2.45),(.195,2.48),(.195,2.54),(.165,2.57),(.15,2.62),(.18,2.70),(.205,2.755)],(0,0,0),sg); box('s2turn',-w,w,-w,w,2.75,3.25,grain='x'); sweep('s2turn',S(w),[(0,3.20),(.025,3.22),(.04,3.265),(.02,3.30),(-.09,3.36),(-w+.02,3.37)],closed=True)
    if not lo:
        for F in(WX(w,1),WX(-w,-1),WY(w,1),WY(-w,-1)): ring('s2turn',F,R(-.12,.12,2.88,3.12),[(0,0),(.008,.018),(.024,.020),(.036,.004)])
    A=np.linspace(-1.25,pi/2,8 if not lo else 5); lathe('s2turn',[(.10,3.34)]+[(max(.0,.24*math.cos(a)),3.50+.155*math.sin(a)) for a in A],(0,0,0),42 if not lo else 12,mod=(lambda a,k:1-.085*abs(math.cos(7*a))**4*(1 if 0<k<8 else 0)) if not lo else None); lathe('s2turn',[(0,-1.46),(.06,-1.44),(.10,-1.36),(.07,-1.28),(.13,-1.22),(.19,-1.17),(.20,-1.13)],(0,0,0),sg); MAIN()
newelp(0); newelp(1)
exec(part('# ---------------- the lamp',"INST['lampm']=LAMPS")); INST['lampm']=LAMPS; SHOW('sabulb'); ball('bulb',(0,0,-.10),.075,n=6,m=10); lathe('brass',[(.06,.02),(.06,-.05),(.0,-.05)],(0,0,0),10); MAIN()
leaf('s2dw',2.58,6.37,'o'); leaf('sad5',2.48,6.55,'a'); leaf('sapo',2.28,6.57,'v'); leaf('safl',2.43,6.35,'v')
def flat(n,w,h,P,knob=True):   # a door of oak panels only
    SHOW(n); T=.07; [quad('s2lf',p,[(0,0),(.1,0),(.1,1),(0,1)]) for p in([(0,-T,0),(0,T,0),(0,T,h),(0,-T,h)],[(w,-T,0),(w,T,0),(w,T,h),(w,-T,h)],[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)])]
    for F in((lambda u,v,d:(u,T+d,v)),(lambda u,v,d:(u,-T-d,v))): wallr('s2lf',F,0,w,0,h,[],0.,turn=True); [pan(F,a,b,c,e,field=.09) for a,b,c,e in P]; x=w-.17; slab('brass',F,x-.07,x+.07,2.75,3.45,0,.012); tube('brass',[F(x,3.12,.01),F(x,3.12,.13),F(x-.05,3.125,.16),F(x-.36,3.125,.16)],.026,6); slab('brass',F,.10,w-.10,.08,.52,0,.010)
    MAIN()
flat('sae',2.58,6.57,[(a,b,c,e) for a,b in((.26,1.18),(1.40,2.32)) for c,e in((.75,2.60),(3.25,6.28))]); flat('sadp',2.36,6.36,[(a,b,c,e) for a,b in((.24,1.09),(1.27,2.12)) for c,e in((.75,2.60),(3.25,6.08))])
# cane chairs like those of the forward halls (a guess here)
exec(part('WG=([0,',"for lo in(0,1): wicker('s2chair'"))
for lo in(0,1): wicker('s2chair',.80,WG,3.33,lo); wicker('s2settle',2.72,SE,2.62,lo,seats=3)
zc_=Z['C']; INST['s2settle']=[(18.9,-402.65,zc_,180.),(-18.9,-402.65,zc_,180.)]; INST['s2chair']=[(14.2,-402.65,zc_,180.),(-14.2,-402.65,zc_,180.),(22.85,-412.4,zc_,90.),(-22.85,-412.6,zc_,-90.)]; solid('s2chair',[(-.85,.85,-1.1,.95,0,3.3)]); solid('s2settle',[(-2.8,2.8,-1.05,.95,0,2.6)])
# ---------------- eyes, cameras, finish
turn_all()
for n in('standbal','standbals'): INST[n].insert(0,INST[n].pop(5))
ey=lambda L,x,y,h=5.3:(x,y,Z[L]+h); EY=[ey('B',x,-408.) for x in(-6,0.,6)]+[ey('C',x,-408.5) for x in(-20,-13,-5,5,13,20)]+[ey('C',s*13,-418.) for s in(1,-1)]+[ey('D',x,-408.) for x in(-12,-5,5,12)]+[ey('E',x,-407.) for x in(-7,0,7)]+[ey('F',x,-407.8) for x in(-8,0,7)]+[(s*x,-423.,m+5.3) for m in LM for s in(1,-1) for x in(2,6)]+[(-7.35,-418.8,Z['G']+5.2),(0,-415.6,Z['F']+5.)]
cm=(6.42,-411.15,Z['E']+6.); VIEWS=dict(pur=(cm,(cm[0]-.763,cm[1]+.646,cm[2]-.02),67.6),b1=(ey('B',-7.6,-403.9),ey('B',5.,-416.,2.6),80),b2=(ey('B',1.6,-411.6),ey('B',-1.2,-418.6,-7.),84),l3=((6.6,-426.2,-17.6),(-6.,-414.,-16.2),84),c1=(ey('C',21.,-404.2),ey('C',-3.,-415.,3.4),78),c2=(ey('C',-17.5,-417.4),ey('C',-4.,-405.,3.8),80),c3=(ey('C',-.5,-399.),ey('C',3.,-414.,4.2),84),cs=(ey('C',16.,-409.5),ey('C',8.2,-418.6,3.4),66),d1=(ey('D',12.4,-404.),ey('D',-4.,-415.,3.8),82),d2=(ey('D',-6.4,-411.8),ey('D',4.,-402.7,4.4),78),
 e2=(ey('E',-8.,-404.4),ey('E',5.5,-414.,3.4),82),f1=(ey('F',7.6,-406.2),ey('F',-5.,-414.,3.),84),f2=(ey('F',.3,-410.4,4.6),ey('F',-.2,-416.4,15.),86),g1=((-7.35,-419.,Z['G']+5.2),(-7.35,-410.5,Z['G']+7.2),80),ld=((6.4,-425.,LM[1]+5.3),(-3.5,-414.,LM[1]+2.4),84),nw=(ey('E',-.3,-407.4,4.5),ey('E',-3.25,-410.3,2.95),34),rk=(ey('E',3.4,-406.8,5.4),ey('E',3.3,-403.,5.45),64),dn=(ey('C',-6.4,-412.2,5.),(-4.2,-418.,Z['C']-1.),70),bg=(ey('B',5.6,-411.2),ey('B',4.,-417.,-2.),74),win=(ey('E',-5.4,-408.4,5.4),ey('E',-5.4,-403.,4.9),70),mst=(ey('B',5.6,-411.),ey('B',-1.4,-404.4,4.2),78),z1=(ey('C',-5.2,-412.6,4.6),ey('C',-3.25,-414.4,2.7),40),z2=(ey('E',3.4,-405.4,6.),ey('E',3.2,-403.,6.6),50),up=((6.,-425.6,LM[2]+5.3),(-6.,-415.5,LM[2]+6.4),78))
def leaks():   # rays from the eyes that find no wall, floor or door opening
    from mathutils import Vector; from mathutils.bvhtree import BVHTree; V=[];Fc=[]
    for (g,m),a in ACC.items():
        if g!='main' or m.startswith('x_'): continue
        n0=len(V); V+=np.concatenate(a['v']).tolist(); Fc+=[[j+n0 for j in f] for f in a['f']]
    bt=BVHTree.FromPolygons(V,Fc); r_=np.random.default_rng(3); out=defaultdict(list)
    for e in EY:
        D=r_.normal(size=(9000,3)); D/=np.linalg.norm(D,axis=1)[:,None]
        for d in D:
            if bt.ray_cast(Vector(e),Vector(d),200.)[0] is not None: continue
            ok=False
            for p in PORTALS:
                c,n,u=p['c'],p['n'],p['u']; k=d[0]*n[0]+d[1]*n[1]
                if abs(k)<1e-6: continue
                t=((c[0]-e[0])*n[0]+(c[1]-e[1])*n[1])/k; q=np.array(e)+d*t
                if t>0 and abs((q[0]-c[0])*u[0]+(q[1]-c[1])*u[1])<p['w']/2+.05 and -.05<q[2]-c[2]<p['h']+.05: ok=True; break
            if ok: continue
            best=(9,None)
            for t in np.arange(.5,40,.2):
                q=Vector(e)+Vector(d)*float(t); h=bt.find_nearest(q)
                if h[3]<best[0]: best=(h[3],q)
            out[tuple(round(v) for v in best[1])].append(1)
    print('VIEW leaks',sum(map(len,out.values())),sorted(((len(v),k) for k,v in out.items()),reverse=True)[:40])
if os.environ.get('LEAK'): leaks()
if __name__=='__main__': finish('stair2a',EY,VIEWS,[(0.,-409.,-13.6),(14.,-409.,-22.4),(0.,-407.5,-32.8),(0.,-407.5,-41.8),(5.,-423.,LM[1]+5.)],None,sky=((.62,.74,.86),.5),res=4096,exposure=1.0,sharp=36,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-60.),fog=['#c3d3e0',.00052]))
