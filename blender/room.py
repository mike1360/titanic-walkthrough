# continues build.py: puts the room together, then materials, cameras, render, save
def wall2(F,u0,u1,z0,z1,bays,win=(),dr=(),glass=False):
    e=np.linspace(u0,u1,bays+1)
    for i in range(bays):
        a,b=e[i],e[i+1]; m=.42; c=(a+b)/2; flat('oak',F,a,b,z0,z1)
        if i in dr: door(F,c,z0,glass=glass); 
        else:
            hsweep('oak',F,a,b,z0,BASE); hsweep('oak',F,a,b,z0+2.7,DADO); panel(F,a+m,b-m,z0+.85,z0+2.55)
            if i in win: window(F,c,z0+3.05,w=min(1.3,(b-a)/2-.5),h=min(3.1,z1-z0-5.6))
            else: panel(F,a+m,b-m,z0+3.05,z1-1.2)
        if i: pilaster(F,a-.2,a+.2,z0+.0,z1-.86,.13)
    hsweep('oak',F,u0,u1,z1-.86,CORN); friezeband(F,u0,u1,z1-.64)
aftF=lambda u,v,d:(-u,YA+d,v); stbF=lambda u,v,d:(XW-d,-u,v); prtF=lambda u,v,d:(-XW+d,u,v)
AC=8.95
for z0,z1 in((0,AC),(D,CB)):
    boat=z0>0
    wall2(wallF,-28,-10.55,z0,z1,4,dr=(1,)); wall2(wallF,10.55,28,z0,z1,4,dr=(2,))
    wall2(stbF,0,33,z0,z1,7,win=(1,2,3,4) ,dr=(6,) if boat else()); wall2(prtF,-33,0,z0,z1,7,win=(2,3,4,5),dr=(0,) if boat else())
    wall2(aftF,-28,28,z0,z1,11,dr=(2,5,8) if not boat else(2,8),glass=not boat)
# --- clock bulkhead
flat('oak',wallF,-10.55,10.55,-18,CB-0.)
nz=lambda x:LAND+(abs(x)-4.5)/1.1*r+r
panel(wallF,-2.,2.,LAND+.35,LAND+2.15); hsweep('oak',wallF,-2.55,2.55,LAND,BASE); hsweep('oak',wallF,-2.62,2.62,LAND+2.42,DADO)
relief('clock',wallF,(-2.6,2.6,9.2,18.7),clockH,.42,(0,1,0,1),4,base=.0)
for a,b in((-2.6,9.2),(2.6,9.2)): quad('oak',[wallF(a,9.2,0),wallF(a,9.2,.12),wallF(a,18.7,.12),wallF(a,18.7,0)],[(0,0),(0,.05),(2.4,.05),(2.4,0)])
cx,cz,cr=.077,13.38,.44
quad('dial',[wallF(cx-cr*1.0+2*cr*u,cz-cr+2*cr*v,.455) for u,v in((0,0),(1,0),(1,1),(0,1))],[(0,0),(1,0),(1,1),(0,1)]) if False else None
DZ=.42*float(np.median(clockH[640:745,296:400]))+.03; DZ=.42*float(clockH[628:752,284:412].max())+.012
n=40; add('dial',[wallF(cx+cr*math.cos(t),cz+cr*math.sin(t),DZ) for t in np.linspace(0,2*np.pi,n+1)[:-1]],[tuple(range(n))],[[(.5+.49*math.cos(t),.5+.49*math.sin(t)) for t in np.linspace(0,2*np.pi,n+1)[:-1]]])
tube('oak_d',[wallF(cx+(cr+.03)*math.cos(t),cz+(cr+.03)*math.sin(t),DZ-.01) for t in np.linspace(0,2*np.pi,41)],.055,8,cap=False)
def hand(deg,L,w): a=math.radians(90-deg); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]]); add('iron',[wallF(cx+p[0],cz+p[1],DZ+.012) for p in(-u*.06,v*-w+u*L*.6,u*L,v*w+u*L*.6)],[(0,1,2,3)],[[(0,0)]*4])
hand((10+50/60)*30,.24,.022); hand(50*6,.36,.015)
for s in(-1,1):
    q=lambda a,b:(min(s*a,s*b),max(s*a,s*b))
    pilaster(wallF,*q(2.78,3.75),LAND+2.6,CB-.25,.14); flat('oak',wallF,*q(2.78,3.75),LAND,LAND+2.6,'v',.10)
    po=lambda pts:pts if s>0 else pts[::-1]; pp=lambda x0,x1,lo,hi:po([(s*x0,nz(x0)+lo),(s*x1,nz(x1)+lo),(s*x1,hi if hi>9 else nz(x1)+hi),(s*x0,hi if hi>9 else nz(x0)+hi)])
    ring('oak',wallF,pp(4.45,7.2,3.15,17.95),RAISE); ring('oak',wallF,pp(8.0,9.7,3.15,17.95),RAISE); ring('oak',wallF,pp(4.45,9.7,.6,2.2),RAISE); pilaster(wallF,*q(7.4,7.8),nz(7.4)+2.8,CB-.86,.10)
    A_,B_=(4.0,nz(4.0)+2.5),(10.4,nz(10.4)+2.5); pr=[(0,0),(0,.05),(.05,.10),(.10,.12),(.15,.12),(.17,.05),(.17,0)]
    G=[[wallF(s*x,z+a,d) for a,d in pr] for x,z in(A_,B_)]; G=G if s>0 else G[::-1]; grid('oak',G,[[(i*1.8,j*.03) for j in range(7)] for i in range(2)])
    u=q(4.0,10.5); hsweep('oak',wallF,*u,CB-.86,CORN); friezeband(wallF,*u,CB-.64)
# --- stairs: A Deck to Boat Deck, and the flight continuing down to B Deck
stairs(0,r)
GRP[0]='lower'; stairs(-DB,DB/18,lod=.5); stairs(-2*DB,DB/18,lod=.5); GRP[0]='main'
# the landings between A, B and C Decks: a framed painting where the clock is above (subject and frame are a best guess)
PF=[(0,0),(0,.10),(.05,.17),(.13,.19),(.20,.13),(.30,.11),(.36,.05),(.40,.03)]
def painting(z):
    a,b,c_,d_=-1.75,1.75,z+2.75,z+7.05; ring('gilt',wallF,R(a-.38,b+.38,c_-.38,d_+.38),PF); quad('paint',[wallF(*q,.05) for q in R(a,b,c_,d_)],R(0,1,0,1))
    ring('oak',wallF,R(-2.55,2.55,z+2.3,z+7.55),RAISE); hsweep('oak',wallF,-4.4,4.4,z,BASE); panel(wallF,-2.5,2.5,z+.7,z+2.05)
    for s in(-1,1): ring('oak',wallF,R(*sorted((s*2.95,s*4.1)),z+2.3,z+7.55),RAISE); panel(wallF,*sorted((s*2.95,s*4.1)),z+.7,z+2.05)
painting(-DB+12*DB/18); painting(-2*DB+12*DB/18)
finial_=finial
# --- A Deck well balustrade
def run(p,q,n=5): return [tuple(np.array(p)+(np.array(q)-np.array(p))*t) for t in np.linspace(0,1,n)]
def lowerwell(z,h,lod=1.):
    for s in(-1,1):
        balus(run((s*10,-5.9,z),(s*10,-13.6,z)),3.2,.95,2.40,-.75,ends=(.36,.36),lod=lod)
        pedestal(s*10,-5.9,z-.75,z+3.23,.36); pedestal(s*10,-13.77,z,z+3.23,.42); balus(run((s*9.62,-13.77,z),(s*8.98,-13.77,z),3),3.0,.78,2.32,-.6,lod=lod)
        column(s*10,-5.9,z+3.23,z+h,.25)
        for dy in(-.42,.42): column(s*10,-13.77+dy,z+3.23,z+h,.23)
        box('oak',s*10-.42,s*10+.42,-14.6,-12.95,z+3.15,z+3.26,grain='y')
        pedestal(s*10,-20.9,z,z+3.23,.42); column(s*10,-20.9,z+3.23,z+h,.27)
lowerwell(0,8.38)
GRP[0]='lower'; lowerwell(-DB,DB-.62,.5); GRP[0]='main'
# --- Boat Deck well: fascia, frieze, balustrade, columns
C=[np.array((x,y,D)) for x,y in curve]
edge=[(-10,-5.9,0),(-10,-20.9,0)]+[(c[0],c[1],0) for c in C]+[(10,-20.9,0),(10,-5.9,0)]
sweep('oak',[(x,y,8.38) for x,y,_ in edge],[(-.34,0),(.34,0),(.34,.12),(.28,.14),(.28,.46),(.36,.52),(.40,.62),(.30,.66),(-.30,.66),(-.40,.62),(-.36,.52),(-.28,.46),(-.28,.14),(-.34,.12),(-.34,0)],caps=False)
E3=np.array(edge,float); Lc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E3,axis=0),axis=1))]; Fe,Le,_=pathF(E3)
us=sorted(set([round(float(v),4) for v in Lc]+[round(float(v),4) for v in np.arange(0,Le,8.)])); us=[u for k,u in enumerate(us) if k==0 or u-us[k-1]>.02]
for sd in(1,-1):
    for u0,u1 in zip(us[:-1],us[1:]):
        k=math.floor((u0+1e-3)/8.)*8.; a,b=(u0-k)/8.,min(1,(u1-k)/8.); a=max(a,0); T4=[((460+1588*a)/2048,1-742/1024),((460+1588*b)/2048,1-742/1024),((460+1588*b)/2048,1-676/1024),((460+1588*a)/2048,1-676/1024)]
        quad('carve',[Fe(u0,8.53,sd*.295),Fe(u1,8.53,sd*.295),Fe(u1,8.83,sd*.295),Fe(u0,8.83,sd*.295)][::sd],T4[::sd])
bk=dict(rail=3.5,iz0=1.12,iz1=2.68,bot=-.46)
for s in(-1,1):
    for a,b in((-5.9,-13.77),(-13.77,-20.9)): balus(run((s*10,a,D),(s*10,b,D)),ends=(.38,.38),**bk)
    balus(run((s*10,-20.9,D),(s*8.5,-20.9,D)),ends=(.36,.30),**bk)
    for y in(-5.9,-13.77,-20.9): pedestal(s*10,y,D-.46,D+3.54,.38); column(s*10,y,D+3.54,18.15,.27)
    for dy in(-.2,.2):   # paired scroll brackets under the mid post
        for sg in(-1,1): tube('oak',[(s*10+sg*(.42+.13*math.cos(t)),-13.77+dy,D-.72+.20*math.sin(t)-.02*t) for t in np.linspace(-2.2,2.6,14)],.13,8)
cl=np.r_[0,np.cumsum([np.linalg.norm(C[i+1]-C[i]) for i in range(len(C)-1)])]; at=lambda u:np.array([np.interp(u,cl,[c[k] for c in C]) for k in range(3)])
cut=[0,cl[-1]*.31,cl[-1]*.69,cl[-1]]
for a,b in zip(cut[:-1],cut[1:]): balus([tuple(at(u)) for u in np.linspace(a,b,13)],ends=(.33,.33),**bk)
for u in cut: p=at(u); pedestal(p[0],p[1],D-.46,D+3.54,.33); finial(p[0],p[1],D+3.54)
# --- floors and ceilings
def fl(mat,x0,x1,y0,y1,z,down=False):
    p=[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)]; p=p[::-1] if down else p; quad(mat,p,[((a+28)/56,(b+33)/33) for a,b,_ in p])
for z,m,dn in((0,'floorA',0),(-.6,'white',1),(-DB,'floorA',0),(-DB-.6,'white',1)): fl(m,-28,-10,YA,0,z,dn); fl(m,10,28,YA,0,z,dn); fl(m,-10,10,YA,-13.5,z,dn)
for z in(0,-DB):
    quad('oak',[(-10,-13.5,z-.6),(10,-13.5,z-.6),(10,-13.5,z),(-10,-13.5,z)][::-1],[(0,0),(5,0),(5,.3),(0,.3)])
    for s in(-1,1): quad('oak',[(s*10,-13.5,z-.6),(s*10,0,z-.6),(s*10,0,z),(s*10,-13.5,z)][::s],[(0,0),(3.4,0),(3.4,.3),(0,.3)][::s])
def deckB(z,mat,dn):
    f=lambda p:quad(mat,p[::-1] if dn else p,[((a+28)/56,(b+33)/33) for a,b,_ in(p[::-1] if dn else p)])
    ye=float(yedge(10)); [(f([(-XW,a,z),(-10,a,z),(-10,b,z),(-XW,b,z)]),f([(10,a,z),(XW,a,z),(XW,b,z),(10,b,z)])) for a,b in((YA,ye),(ye,0)) if b-a>1e-3]
    xs=[-10,-8.5001]+[c[0] for c in curve]+[8.5001,10]
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a>1e-6: f([(a,YA,z),(b,YA,z),(b,yedge(b),z),(a,yedge(a),z)])
deckB(D,'floorB',0); deckB(AC,'white',1)
fl('white',-28,-9.75,YA,0,CB,1); fl('white',9.75,28,YA,0,CB,1); fl('white',-9.75,9.75,YA,-23.2,CB,1)
def beams(z,oakx=()):   # plaster beams outside the well
    for s in(-1,1):
        for y in(-6.2,-12.6,-19.,-25.4): box('white',s*10.95,s*28,y-.28,y+.28,z-.34,z,skip='+z',grain='x')
        for x in(16.6,22.3): box('white',s*x-.24,s*x+.24,YA,0,z-.30,z,skip='+z',grain='y')
    for x in(-5.6,0,5.6): box('white',x-.24,x+.24,YA,-26.2 if z<10 else -24.2,z-.30,z,skip='+z',grain='y')
beams(AC); beams(CB)
for s in(-1,1): box('oak',s*9.75,s*10.95,YA,0,18.15,CB,skip='+z',grain='y'); 
for s in(-1,1):
    for sd in(-1,1): friezeband((lambda u,v,d,s=s,sd=sd:(s*10.35+sd*(.60+d),-sd*u if sd>0 else u,v)),*((0,33) if sd>0 else(-33,0)),18.4,h=.36,d=.012)
box('oak',-9.75,9.75,-24.1,-23.2,18.15,CB,skip='+z',grain='x')
# ceiling round the dome opening
DC=(0,-11.6); EA,EB=9.7,11.45; ell=lambda k,t,z:(DC[0]+(EA+k)*math.cos(t),DC[1]+(EB+k)*math.sin(t),z)
ts=np.linspace(0,2*np.pi,97); cor=lambda t:(lambda c,s:(lambda q:(DC[0]+c*q,DC[1]+s*q))(min(9.75/max(abs(c),1e-9),11.6/max(abs(s),1e-9))))(math.cos(t),math.sin(t))
grid('white',[[ell(0,t,CB),(*cor(math.atan2(EB*math.sin(t),EA*math.cos(t))),CB)] for t in ts],[[(t,0),(t,1)] for t in ts],flip=True)
rg=lambda mat,pr,uv=None:grid(mat,[[ell(k,t,CB+z) for k,z in pr] for t in ts],[[(t*2.6,i*.15) for i in range(len(pr))] for t in ts],flip=False)
rg('oak',[(.25,0),(.25,-.22),(.05,-.36),(-.12,-.30),(-.18,-.12),(-.45,-.02),(-.5,.22)])
nf=9
for i in range(len(ts)-1):
    a=(i%11)/11; b=a+1/11; T4=[((460+1588*a)/2048,1-742/1024),((460+1588*b)/2048,1-742/1024),((460+1588*b)/2048,1-676/1024),((460+1588*a)/2048,1-676/1024)]
    quad('carve',[ell(-.20,ts[i],CB-.115),ell(-.20,ts[i+1],CB-.115),ell(-.47,ts[i+1],CB-.0),ell(-.47,ts[i],CB-.0)][::-1],[T4[3],T4[2],T4[1],T4[0]])
rg('white',[(-.5,.22),(-.72,.26),(-.76,.42),(-.95,.46),(-1.0,.62),(-1.0,.95),(-1.25,1.0),(-1.32,1.12),(-1.32,1.42),(-1.62,1.48),(-1.72,1.62),(-1.9,1.66),(-1.95,1.8)])
for i in range(120):   # dentils
    t0,t1=2*np.pi*i/120,2*np.pi*(i+.58)/120; k0,k1,z0,z1=-1.0,-1.2,.66,.92
    p=[ell(k1,t0,CB+z0),ell(k1,t1,CB+z0),ell(k1,t1,CB+z1),ell(k1,t0,CB+z1)]; b=[ell(k0,t0,CB+z0),ell(k0,t1,CB+z0),ell(k0,t1,CB+z1),ell(k0,t0,CB+z1)]; u4=[(0,0)]*4
    for q in(p,[b[0],b[1],p[1],p[0]],[p[1],b[1],b[2],p[2]],[b[0],p[0],p[3],b[3]]): quad('white',q,u4)
rr=np.linspace(1,0,15); grid('dome',[[ (DC[0]+(EA-1.95)*q*math.cos(t),DC[1]+(EB-1.95)*q*math.sin(t),CB+1.8+2.9*(1-q*q)) for q in rr] for t in ts],[[(.5+.5*q*math.cos(t),.5+.5*q*math.sin(t)) for q in rr] for t in ts])
# --- B Deck, and the part of C Deck that can be seen down the well
fl('floorA',-28,28,YA,0,-2*DB)
for F,a,b,n,d in((aftF,-28,28,11,(2,5,8)),(stbF,0,33,7,(3,)),(prtF,-33,0,7,(3,)),(wallF,-28,-10.55,4,(1,)),(wallF,10.55,28,4,(2,))): wall2(F,a,b,-DB,-.6,n,dr=d)
for F,a,b,n,d in((aftF,-28,28,11,(2,5,8)),(stbF,0,33,7,(3,)),(prtF,-33,0,7,(3,)),(wallF,-28,-10.55,4,(1,)),(wallF,10.55,28,4,(2,))): wall2(F,a,b,-2*DB,-DB-.6,n,dr=d)
# --- cherub (bronze, remeshed) and torch, on the centre newel
bx,by,bz_=0,-16.1,r+3.54+CHZ
import cherub as CH; chV,chF,chC=CH.make(.0105); TX,TY,TZ=bx+chC[0],by+chC[1],bz_+chC[2]
lathe('gilt',[(.0,-.06),(.20,-.06),(.225,-.03),(.225,.02),(.20,.045),(.0,.045)],(TX,TY,TZ),32)
fz=np.linspace(0,1,22); grid('lampglow',[[(TX+rad*math.cos(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),TY+rad*math.sin(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),TZ+.04+.80*t) for t,rad in((t,.285*math.sin(math.pi*min(1,.30+.70*t))**.95*(1-.38*t)+.004) for t in fz)] for a in np.linspace(0,2*np.pi,49)],[[(0,0)]*22]*49); LAMPS_T=(TX,TY,TZ+.35)
# --- furniture
def cush(mat,x0,x1,y0,y1,z0,z1,F,e=.10):
    P=[];n=8
    for i,a in enumerate(np.linspace(-np.pi,np.pi,21)):
        row=[]
        for b in np.linspace(-np.pi/2,np.pi/2,11):
            sg=lambda t,p:math.copysign(abs(t)**p,t); row.append(F((x0+x1)/2+(x1-x0)/2*sg(math.cos(b),.3)*sg(math.cos(a),.3),(y0+y1)/2+(y1-y0)/2*sg(math.cos(b),.3)*sg(math.sin(a),.3),(z0+z1)/2+(z1-z0)/2*sg(math.sin(b),.45)))
        P.append(row)
    grid(mat,P,[[(i*.1,j*.1) for j in range(11)] for i in range(21)])
def place(x,y,z,deg): c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); return lambda a,b,h:(x+a*c-b*s,y+a*s+b*c,z+h)
def sofa(x,y,z,deg,w=5.4):   # buttoned settee on turned oak legs
    F=place(x,y,z,deg); h=w/2; cush('blue',-h+.25,h-.25,-1.05,.75,.95,1.55,F); cush('blue',-h+.1,h-.1,.55,1.0,1.2,3.1,F)
    for s in(-1,1): cush('blue',s*h-.24,s*h+.24,-1.0,.9,1.0,2.25,F)
    for i in range(int(w/.55)):
        for k in range(2): X=-h+.5+i*(w-1.)/(int(w/.55)-1); ball('blue_d',F(X,.53,2.15+.5*k),.045,n=4,m=6)
    tube('oak',[F(-h+.1,.8,3.08),F(-h*.5,.8,3.22),F(0,.8,3.3),F(h*.5,.8,3.22),F(h-.1,.8,3.08)],.09,8); box_=[(-h+.1,-.95),(h-.1,-.95),(-h+.1,.8),(h-.1,.8)]
    for a,b in box_: tube('oak',[F(a,b,1.0),F(a,b,.7),F(a,b,.35),F(a,b,0)],[.11,.07,.09,.05],8)
    tube('oak',[F(-h+.1,-1.0,.98),F(h-.1,-1.0,.98)],.09,8)
KEEP=set()   # pieces whose facing is already right (seat cushions, open underneath)
def chair(x,y,z,deg):   # wicker tub chair, from the 1911 brochure painting
    F=place(x,y,z,deg); t=np.linspace(-.35,np.pi+.35,19); top=lambda a:1.95+.95*max(0,math.sin(a))**1.5
    for rad,fl_ in((1.12,0),(1.02,1)): grid('wicker',[[F(rad*math.cos(a)*(.90+.10*k),rad*math.sin(a)*(.90+.10*k),.12+(top(a)-.12)*k) for k in np.linspace(0,1,6)] for a in t],[[(a*.55,k*1.1) for k in np.linspace(0,1,6)] for a in t],flip=bool(fl_))
    tube('wicker',[F(1.09*math.cos(a),1.09*math.sin(a),top(a)) for a in t],.085,8); [ball('wicker',F(1.09*math.cos(a),1.09*math.sin(a),top(a)),.09,n=6,m=10) for a in(t[0],t[-1])]; grid('blue',[[F(.93*k*math.cos(a),max(.93*k*math.sin(a),-.66),h) for k,h in((0,1.54),(.35,1.54),(.7,1.53),(.9,1.49),(.98,1.43),(1,1.35),(1,1.12))] for a in np.linspace(0,2*np.pi,41)],[[(i*.1,j*.05) for i in range(7)] for j in range(41)],flip=True); KEEP.add(CID[0]-1)
    grid('wicker',[[F(X,-.62-.12*(1-(X/1)**2),h) for h in(.12,1.2)] for X in np.linspace(-1.0,1.0,7)],[[(X*2,0),(X*2,1.6)] for X in np.linspace(-1,1,7)])
for z in(0,D):
    for y in(-9.6,-19.): sofa(XW-1.4,y,z,-90); sofa(-XW+1.4,y,z,90)
for x,y,dg in((-17,-24,60),(-13.2,-24.6,-50),(17,-24,-60),(13.4,-24.8,50),(-18,-9,80),(18,-9,-80)): chair(x,y,0,dg)
for x,y,dg in((-17,-27,50),(17,-27,-50)): chair(x,y,D,dg)
# --- lamps are one mesh, instanced
GRP[0]='lamp'; light(0,0,0); GRP[0]='main'; L=[]
for z in(AC,CB):
    for s in(-1,1):
        for x in(13.7,19.4,25.1):
            for y in(-3.1,-9.4,-15.8,-22.2,-29.2): L.append((s*x,y,z))
        L.append((s*2.8,-29.,z)); L.append((s*8.2,-29.,z))
    if z>10:
        for sx in(-1,1):
            for y in(-1.45,-21.75): L.append((sx*8.7,y,z))
for z in(-.6,-DB-.6): L+=[(s*x,y,z) for s in(-1,1) for x in(13.7,19.4,25.1) for y in(-3.1,-9.4,-15.8,-22.2,-29.2)]+[(s*x,y,z) for s in(-1,1) for x in(2.8,8.2) for y in(-20.,-29.)]
# ================= Blender
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; T=HERE+'/tex/'
def mat(name,col=(.5,.5,.5),rough=.5,metal=0,tex=None,nrm=None,rt=None,emit=0,ns=1.):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    def im(f,nc=False): n=nt.nodes.new('ShaderNodeTexImage'); n.image=bpy.data.images.load(T+f,check_existing=True); n.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return n
    if tex: n=im(tex); nt.links.new(n.outputs[0],b.inputs['Base Color']); 
    if tex and emit: nt.links.new(n.outputs[0],b.inputs['Emission Color'])
    elif emit: b.inputs['Emission Color'].default_value=(*col,1)
    if emit: b.inputs['Emission Strength'].default_value=emit
    if rt: nt.links.new(im(rt,1).outputs[0],b.inputs['Roughness'])
    if nrm: q=nt.nodes.new('ShaderNodeNormalMap'); q.inputs[0].default_value=ns; nt.links.new(im(nrm,1).outputs[0],q.inputs[1]); nt.links.new(q.outputs[0],b.inputs['Normal'])
    return m
M=dict(oak=mat('oak',tex='oak.jpg',nrm='oak_n.png',rt='oak_r.jpg',ns=.5),oak_d=mat('oak_d',(.23,.115,.045),.42),carve=mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45),clock=mat('clock',tex='clock_a.jpg',nrm='clock_n.png',rough=.45),dial=mat('dial',tex='dial.jpg',rough=.3),
 tread=mat('tread',(.50,.41,.29),.5),iron=mat('iron',(.025,.022,.02),.42,.7),giltmed=mat('giltmed',(.62,.41,.17),.38,1,nrm='orn_n.png'),gilt=mat('gilt',(.62,.41,.17),.38,1),brass=mat('brass',(.72,.53,.27),.3,1),bronze=mat('bronze',(.10,.055,.03),.35,.85),white=mat('white',(.82,.80,.75),.6),
 floorA=mat('floorA',tex='floorA.jpg',rough=.28),floorB=mat('floorB',tex='floorB.jpg',rough=.28),dome=mat('dome',tex='dome.jpg',rough=.4,emit=11.),daylight=mat('daylight',(.85,.92,1.),.4,emit=6.),lampglow=mat('lampglow',(1,.72,.42),.4,emit=3.2),crystal=mat('crystal',(.9,.85,.75),.08),
 blue=mat('blue',(.035,.09,.17),.8),blue_d=mat('blue_d',(.02,.05,.10),.6),wicker=mat('wicker',tex='wicker.jpg',rough=.65),paint=mat('paint',tex='painting.jpg',rough=.4))
# every surface must face the room: vote per piece with rays from standing positions, flip the ones seen from behind
from mathutils.bvhtree import BVHTree; from mathutils import Vector; import random; random.seed(1)
bv=[];bf=[];own=[]
for k,a in ACC.items():
    if k[0]=='lamp' or k[1]=='wicker': continue
    n0=len(bv); bv+=np.concatenate(a['v']).tolist(); bf+=[[i+n0 for i in f] for f in a['f']]; own+=a['c']
bt=BVHTree.FromPolygons(bv,bf); vote=defaultdict(int); eyes=[(random.uniform(-26,26),random.uniform(-32,-17),random.choice((.6,3,5.4,11,14.8,17))) for _ in range(90)]+[(s*x,y,z) for s in(-1,1) for x,y,z in((2,-3,11.5),(7,-3,13),(16,-8,5),(18,-8,15),(16,-20,1),(2.5,-22,.6),(14,-20,16.5),(3,-9,-4),(12,-3,3),(6,-11,3),(6,-8,1),(16,-20,-4),(16,-8,-4),(3,-24,-4),(2,-3,.4),(2,-9,-2),(2,-3,-8.6),(2,-9,-11),(16,-20,-13),(3,-24,-13),(14,-27,-10.5),(14,-27,-1.5))]
for e in eyes:
    e=Vector(e)
    for _ in range(2600):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); h=bt.ray_cast(e,d)
        if h[0] is not None: vote[own[h[2]]]+=1 if h[1].dot(d)<0 else -1
flip={c for c,v in vote.items() if v<0 and c not in KEEP}; nfl=0
for k,a in ACC.items():
    i0=0
    for i,f in enumerate(a['f']):
        n=len(f)
        if a['c'][i] in flip: a['f'][i]=f[::-1]; a['uv'][i]=a['uv'][i][::-1]; nfl+=1
print('FLIPPED pieces',len(flip),'faces',nfl)
tot=0; OB={}
for (g,mn),a in ACC.items():
    V=np.concatenate(a['v']); me=bpy.data.meshes.new(g+'_'+mn); me.from_pydata(V.tolist(),[],a['f']); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([c for f in a['uv'] for c in f],'f4').ravel()); me.materials.append(M[mn]); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(80 if mn in('oak_d','gilt','giltmed','blue','blue_d') else 38)); me.validate()
    tot+=sum(len(f)-2 for f in a['f']); o=bpy.data.objects.new(g+'_'+mn,me); OB[g+'_'+mn]=o
    if g!='lamp': sc.collection.objects.link(o)
    print(g,mn,len(a['f']))
lc=0
for i,(x,y,z) in enumerate(L):
    for k,o in OB.items():
        if k.startswith('lamp_'): q=bpy.data.objects.new(f'{k}_{i}',o.data); q.location=(x,y,z); sc.collection.objects.link(q)
    p=bpy.data.lights.new(f'pl{i}','POINT'); p.energy=95 if z>0 else 80; p.color=(1,.74,.46); p.shadow_soft_size=.35; q=bpy.data.objects.new(f'pl{i}',p); q.location=(x,y,z-1.15); sc.collection.objects.link(q)
# cherub: union of ellipsoids -> voxel remesh -> smooth
me=bpy.data.meshes.new('cherub'); me.from_pydata(chV.tolist(),[],chF); me.validate(); o=bpy.data.objects.new('cherub',me); o.location=(bx,by,bz_); sc.collection.objects.link(o)
s_=o.modifiers.new('s','SMOOTH'); s_.factor=.5; s_.iterations=1; de=o.modifiers.new('d','DECIMATE'); de.ratio=70000/max(1,2*len(chF)); me.materials.append(M['bronze'])
bpy.context.view_layer.update(); ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); m2=bpy.data.meshes.new_from_object(ev); o.modifiers.clear(); o.data=m2; m2.materials.clear(); m2.materials.append(M['bronze']); m2.shade_smooth()
print('TRIS',tot,'lamp instances',len(L),'cherub',len(m2.polygons))
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.6,.7,.8,1); w.node_tree.nodes['Background'].inputs[1].default_value=.15
from scipy_free import cam_from
import json; J=json.load(open('../research/cams.json'))
for nm,W,H in(('A',2121,1736),('B',1385,1067)): cam_from(bpy,sc,nm,J[nm],W,H)
# light for the two lower landings, thrown up from the hall lamps nearby
for i,z in enumerate((-DB+12*DB/18,-2*DB+12*DB/18)):
    p=bpy.data.lights.new(f'fill{i}','POINT'); p.energy=70; p.color=(1,.76,.50); p.shadow_soft_size=.9; q=bpy.data.objects.new(f'fill{i}',p); q.location=(0,-7.2,z+6.2); sc.collection.objects.link(q)
bpy.ops.wm.save_as_mainfile(filepath=HERE+'/stair.blend')
