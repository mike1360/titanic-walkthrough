"""Blender: builds the forward Grand Staircase. blender -b --factory-startup -P build.py"""
import sys,os; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(HERE)
import numpy as np, bpy, math
from geo import *
D=9.5; r=D/18; LAND=12*r; CB=18.95; DB=9.0   # deck height, riser, clock landing, Boat Deck ceiling, B Deck drop
YA=-33.; XW=28.; clockH=np.load('tex/clock_h.npy'); ornH=np.load('tex/orn_h.npy')
wallF=lambda u,v,d:(u,-d,v)
# ---------- mouldings & panels
RAISE=[(0,0),(0,.07),(.05,.09),(.10,.075),(.13,.035),(.17,.03),(.19,0)]
def panel(F,u0,u1,v0,v1,mat='oak'):
    ring('oak',F,R(u0,u1,v0,v1),RAISE)
def flat(mat,F,u0,u1,v0,v1,grain='v',d=0.):
    p=[F(*q,d) for q in R(u0,u1,v0,v1)]; o=(u0*.31+v0*.17)%1
    quad(mat,p,[((b if grain=='v' else a)/4+o,(a if grain=='v' else b)/2+o) for a,b in R(u0,u1,v0,v1)])
def pilaster(F,u0,u1,v0,v1,d=.16,cap=True):
    def bx(a,b,c,e,h,g='v'):
        flat('oak',F,a,b,c,e,g,h)
        for (p,q) in(((a,c),(a,e)),((b,e),(b,c)),((b,c),(a,c)),((a,e),(b,e))):
            quad('oak',[F(*p,h),F(*q,h),F(*q,0),F(*p,0)],[(p[1]/4,0),(q[1]/4,0),(q[1]/4,h/2),(p[1]/4,h/2)])
    bx(u0,u1,v0,v1,d); bx(u0-.05,u1+.05,v0,v0+.28,d+.06,'u'); bx(u0-.03,u1+.03,v0+.28,v0+.36,d+.03,'u')
    if cap: bx(u0-.04,u1+.04,v1-.5,v1-.44,d+.04,'u'); bx(u0-.05,u1+.05,v1-.22,v1-.12,d+.06,'u'); bx(u0-.1,u1+.1,v1-.12,v1,d+.12,'u')
def hsweep(mat,F,u0,u1,v,prof,flip=False):
    """horizontal moulding on F: prof (dv,d) bottom to top"""
    pr=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]
    grid(mat,[[F(u,v+a,d) for a,d in pr] for u in(u0,u1)],[[(u/4,x/2+v*.3) for x in s] for u in(u0,u1)])
CORN=[(0,0),(0,.04),(.10,.06),(.14,.12),(.20,.14),(.55,.17),(.58,.24),(.68,.28),(.74,.40),(.82,.42),(.86,.36),(.86,0)]
BASE=[(0,.12),(.45,.12),(.52,.08),(.58,.05),(.60,0)]; DADO=[(0,0),(0,.05),(.05,.10),(.10,.12),(.15,.12),(.17,.05),(.17,0)]
def friezeband(F,u0,u1,v,h=.33,d=.175):
    n=max(1,round((u1-u0)/7.2)); w=(u1-u0)/n
    for i in range(n): quad('carve',[F(*q,d) for q in R(u0+i*w,u0+(i+1)*w,v,v+h)],[(460/2048,1-745/1024),(1,1-745/1024),(1,1-668/1024),(460/2048,1-668/1024)])
def wall(F,u0,u1,z0,z1,bays,skip=()):
    """oak wall between u0,u1: base, dado, cornice, bays alternating wide panels and pilaster strips. skip: (a,b,top) openings"""
    e=np.linspace(u0,u1,bays+1)
    for i in range(bays):
        a,b=e[i],e[i+1]; op=[s for s in skip if s[0]<(a+b)/2<s[1]]
        if op:
            t=op[0][2]; flat('oak',F,a,b,t,z1); 
            for x,y in((a,op[0][0]),(op[0][1],b)):
                if y-x>.01: flat('oak',F,x,y,z0,t)
            continue
        flat('oak',F,a,b,z0,z1); m=.42
        panel(F,a+m,b-m,z0+.85,z0+2.55); panel(F,a+m,b-m,z0+3.05,z1-1.35); hsweep('oak',F,a,b,z0,BASE); hsweep('oak',F,a,b,z0+2.7,DADO)
        if i: pilaster(F,a-.2,a+.2,z0+2.87,z1-.86,.10)
    hsweep('oak',F,u0,u1,z1-.86,CORN); friezeband(F,u0,u1,z1-.64)
# ---------- ironwork, traced from the rectified 1911 photo (px, 180 px/ft; panel x 38..1250, y 150..455)
SP=lambda cx,cy,r0,r1,a0,a1,n=22:[(cx+(r0+(r1-r0)*t)*math.cos(math.radians(a0+(a1-a0)*t)),cy+(r0+(r1-r0)*t)*math.sin(math.radians(a0+(a1-a0)*t))) for t in np.linspace(0,1,n)]
def iron(F,L,H,wide=True,lod=1.):
    W=1212.; k=L/(W if wide else 230.); S=lambda x,y:(L/2+(x-(632 if wide else 147))*k,(455-y)/305*H); sc=H/305; k5=max(3,int(5*lod))
    def T(pts,w=4.6,mat='iron',seg=6): 
        for m in((0,1) if wide else(0,)):
            q=[S(1264-x if m else x,y) for x,y in pts]; tube(mat,[F(a,b,0) for a,b in q],w*sc,seg)
    def one(pts,w=4.6,mat='iron'): tube(mat,[F(*S(*p),0) for p in pts],w*sc,6)
    def oval(cx,cy,rx,ry,w): 
        n=28 if lod>=1 else 16; P=[F(*S(cx+rx*math.cos(a),cy+ry*math.sin(a)),0) for a in np.linspace(0,2*np.pi,n+1)]; tube('iron',P,w*sc,6,cap=False)
    kx=k/sc if wide else 1.
    def med(cx,cy,rx,ry):
        Hh=ornH[0:512,460:790]; ni,nj=(14,20) if lod>=1 else (8,10)
        for sd in(1,-1):
            P=[[None]*(nj+1) for _ in range(ni+1)];U=[[None]*(nj+1) for _ in range(ni+1)]
            for i,a in enumerate(np.linspace(-1,1,ni+1)):
                for j,b in enumerate(np.linspace(-1,1,nj+1)):
                    q=math.hypot(a,b); m=max(abs(a),abs(b)); f=(m/q if q>1e-6 else 0); x,y=a*f,b*f; e=max(0,1-x*x-y*y)
                    h=float(Hh[int((.5-y*.49)*511),int((.5+x*.49)*329)]); P[i][j]=F(*S(cx+sd*x*rx/ (kx if wide else 1),cy-y*ry),sd*sc*(16*e**.5*.6+13*h*min(1,e*4))); U[i][j]=((460+330*(.5+x*.49))/2048,1-512*(.5-y*.49)/1024)
            grid('giltmed',P,U)
    def ros(x,y):
        for m in((0,1) if wide else(0,)):
            X=1264-x if m else x; c=S(X,y); h=20*sc
            tube('iron',[F(c[0]+a*h*1.1,c[1]+b*h*1.1,0) for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],3.4*sc,4)
            for sd in(1,-1):
                P=[[F(c[0]+math.cos(a)*q*h*(1+(.24 if q>.8 else .16 if q>.5 else .05)*math.cos(5*a+(0 if q>.6 else math.pi))),c[1]+math.sin(a)*q*h*(1+(.24 if q>.8 else .16 if q>.5 else .05)*math.cos(5*a+(0 if q>.6 else math.pi))),sd*z*h) for q,z in((1.0,.10),(.95,.34),(.66,.26),(.60,.62),(.34,.50),(.27,.80),(.02,.95))] for a in np.linspace(0,sd*2*np.pi,21 if lod>=1 else 9)]
                grid('gilt',P,[[(.3,.6)]*7]*len(P))
    def lump(x,y,q,qy=None,mir=True):
        for m in((0,1) if (wide and mir) else(0,)): c=F(*S(1264-x if m else x,y),0); ball('gilt',c,(q*sc,)*3,n=5 if lod>=1 else 4,m=7 if lod>=1 else 5)
    top,bot=190,424
    if wide:
        one([(38,top),(1226,top)],3.6); one([(38,bot),(1226,bot)],3.6)
        for x in(225,295): T([(x,150),(x,455)],3.6)
        T([(57,150),(57,455)],3.6)
        T(SP(345,252,5,38,-262,112,30)+crom([(318,282),(302,250),(318,212),(357,197),(405,213),(437,262),(436,322),(405,368),(362,384),(330,366),(312,330)],k5).tolist())
        T(SP(364,332,6,35,630,254,30)+crom([(343,303),(316,322),(309,358),(330,396),(376,412),(434,402),(484,355),(516,285),(546,220),(582,190)],k5).tolist())
        T(SP(494,233,4,28,560,256,24)+crom([(478,208),(455,216),(441,245),(440,275)],k5).tolist(),4)
        T([(512,440),(512,398),(577,398),(577,428),(540,428),(540,412)],4,seg=4)
        oval(632,303,75/kx,103,4.4); oval(147,305,70/kx,97,4.4); oval(1117,305,70/kx,97,4.4)
        med(632,300,42,68); med(147,305,42,66); med(1117,305,42,66)
        for x,y in((570,302),(147,398),(147,212)): 
            c=[(x+11*math.cos(a)/kx,y+11*math.sin(a)) for a in np.linspace(0,2*np.pi,11)]; T(c,2.6,seg=5)
        for x in(57,220,287): ros(x,195); ros(x,421)
        sw=crom([(596,190),(566,208),(541,252),(524,300),(503,352),(480,392),(444,418)],4)
        gr=np.random.default_rng(11); T([tuple(q) for q in sw],7,'gilt')
        for i,(x,y) in enumerate(sw):
            t=i/(len(sw)-1); th=.55+.75*math.sin(math.pi*min(1,.12+t*.86)); tx,ty=(sw[min(i+1,len(sw)-1)]-sw[max(i-1,0)]); tl=math.hypot(tx,ty); tx,ty=tx/tl,ty/tl
            for kk in range(4 if lod>=1 else 1):   # overlapping leaves fanning down the swag, with fruit between
                sd=(-1)**kk; an=sd*gr.uniform(.35,.85); lx,ly=tx*math.cos(an)-ty*math.sin(an),tx*math.sin(an)+ty*math.cos(an); ln=gr.uniform(17,24)*th; ox,oy=x+gr.uniform(-5,5)*th,y+gr.uniform(-7,7)
                for m in(0,1):
                    fx=(lambda X:1264-X) if m else (lambda X:X); zz=(7+3*(kk%3))*sc*(1 if kk<2 else -1); pts=[F(*S(fx(ox+lx*ln*q),oy+ly*ln*q),zz*(1-.4*q)) for q in(0,.35,.7,1.)]; tube('gilt',pts,[4*sc,7.5*sc*th,6*sc*th,1.2*sc],5)
            if i%2==0: lump(x+gr.uniform(-6,6),y,11.5*th)
        T(crom([(632,196),(600,176),(560,178),(548,192),(566,200),(600,192),(632,204)],4),9,'gilt'); lump(632,196,17,mir=False)
        for x,y,q in((632,432,20),(604,438,13),(584,436,11),(618,414,10),(632,405,11)): lump(x,y,q)
    else:
        one([(35,top),(259,top)],3.6); one([(35,bot),(259,bot)],3.6); oval(147,305,70,97,4.4); med(147,305,42,66)
        for x,y in((57,195),(237,195),(57,421),(237,421)): ros(x,y); one([(x,150),(x,455)],3.4)
# ---------- balustrade run. path = nosing/floor line (3D); all heights above that line
def pathF(P,side=0.):
    P=np.asarray(P,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; N=offs(P)
    def F(u,v,d): 
        u=np.clip(u,0,l[-1]); return tuple(np.interp(u,l,P[:,i]) + ((d+side)*np.interp(u,l,N[:,i]) if i<2 else v) for i in range(3))
    return F,l[-1],l
RAIL=[(.17,-.10),(.19,-.04),(.25,.0),(.29,.07),(.27,.14),(.20,.19),(.08,.23),(-.08,.23),(-.20,.19),(-.27,.14),(-.29,.07),(-.25,0),(-.19,-.04),(-.17,-.10)]
def balus(P,rail,iz0,iz1,bot,strips=(),ends=(0,0),lod=1.,panels=None):
    """rail: top height; iron zone iz0..iz1; bot: underside of string"""
    F,L,l=pathF(P); P=np.asarray(P,float); up=lambda z:P+[0,0,z]
    sweep('oak',up(rail-.23),RAIL); g=rail-.33-.0
    sweep('oak',P,[(.17,iz1+.10),(.17,rail-.60 if rail-.60>iz1+.1 else iz1+.12),(.15,rail-.56),(.15,g),(-.15,g),(-.15,rail-.56),(-.17,iz1+.12),(-.17,iz1+.10),(-.10,iz1),(.10,iz1),(.17,iz1+.10)],caps=False)
    for sd in(1,-1):   # leaf band under the handrail, both faces
        fr=max(1,round(L/6.8)); n=max(8,len(P)*2); us=np.linspace(0,L,n); G=[[F(u,rail-.565+.235*t,sd*.158) for t in(0,1)] for u in us]; V=[[((460+1588*((u/L*fr)%1 if u<L else 1))/2048,1-(636-96*t)/1024) for t in(0,1)] for u in us]
        for i in range(n-1):
            a=us[i]/L*fr; b=us[i+1]/L*fr; fa=a-math.floor(a+1e-9); fb=fa+b-a; fb=min(fb,1)
            quad('carve',[G[i][0],G[i+1][0],G[i+1][1],G[i][1]][::sd],[((460+1588*fa)/2048,1-632/1024),((460+1588*fb)/2048,1-632/1024),((460+1588*fb)/2048,1-546/1024),((460+1588*fa)/2048,1-546/1024)][::sd])
    sweep('oak',P,[(.12,bot),(.22,bot),(.24,bot+.12),(.17,bot+.2),(.17,iz0-.55),(.22,iz0-.5),(.24,iz0-.42),(.18,iz0-.34),(.17,iz0-.10),(.10,iz0),(-.10,iz0),(-.17,iz0-.10),(-.18,iz0-.34),(-.24,iz0-.42),(-.22,iz0-.5),(-.17,iz0-.55),(-.17,bot+.2),(-.24,bot+.12),(-.22,bot),(.12,bot)],caps=False)
    ed=[ends[0]]+[x for s in strips for x in(s-.26,s+.26)]+[L-ends[1]]
    for i in range(0,len(ed),2):
        a,b=ed[i],ed[i+1]
        if b-a<.3: continue
        for x0,x1 in((a,a+.12),(b-.12,b)): post(F,x0,x1,iz0-.1,iz1+.1,.15)
        w=b-a-.24; iron(lambda u,v,d,a=a:F(a+.12+u,iz0+v,d),w,iz1-iz0,wide=w>2.6,lod=lod)
    for s in strips:
        post(F,s-.26,s+.26,iz0-.1,iz1+.1,.19)
        for sd in(1,-1): relief('carve',lambda u,v,d,s=s,sd=sd:F(s+sd*u,v,sd*d),(-.15,.15,iz0+.08,iz1-.06),ornH[0:1024,0:190],.09,(0,190/2048,0,1),26 if lod>=1 else 60,base=.19)
    return F,L
def post(F,u0,u1,v0,v1,d):
    c=[(u0,-d),(u1,-d),(u1,d),(u0,d)]
    for i in range(4):
        (a,p),(b,q)=c[i],c[(i+1)%4]; quad('oak',[F(b,v0,q),F(a,v0,p),F(a,v1,p),F(b,v1,q)],[(v0/4,.1),(v0/4,.4),(v1/4,.4),(v1/4,.1)])
def pedestal(x,y,z0,z1,w=.36,carve=True,cap=True,pl=.0):
    """square newel/pedestal, carved garland on all four faces"""
    box('oak',x-w,x+w,y-w,y+w,z0,z1,grain='z',skip='-z')
    for a,b,e in((0,.42,.09),(.42,.50,.05)): box('oak',x-w-e,x+w+e,y-w-e,y+w+e,z0+a,z0+b,grain='x',skip='-z')
    if cap:
        for a,b,e in((-.40,-.34,.03),(-.16,-.08,.06),(-.08,0,.11)): box('oak',x-w-e,x+w+e,y-w-e,y+w+e,z1+a,z1+b,grain='x')
    if carve:
        fs=[lambda u,v,d:(x+u,y-w-d,v),lambda u,v,d:(x-u,y+w+d,v),lambda u,v,d:(x+w+d,y+u,v),lambda u,v,d:(x-w-d,y-u,v)]; a,b=z0+.68,z1-.55
        for i,F in enumerate(fs):
            q=w-.09; ring('oak',F,R(-q,q,a-.08,b+.08),[(0,0),(0,.03),(.04,.04),(.07,.0)]); H=ornH[0:1024,0:190] if i%2 else ornH[0:1024,200:440]; u=(0,190/2048,0,1) if i%2 else (200/2048,440/2048,0,1)
            relief('carve',F,(-q*.62,q*.62,a+.03,b-.03),H,.11,u,22)
def finial(x,y,z,s=1.12):
    """urn with leafy lobes, scrolled handles and a pineapple top (1911 photos)"""
    def lob(a,k): return 1+(.16*abs(math.cos(4*a))-.08 if 8<=k<=13 else .07*math.cos(8*a) if 1<=k<=4 else 0)
    z=z+.004; pr=[(.31,0),(.33,.05),(.29,.10),(.20,.15),(.11,.21),(.09,.27),(.12,.31),(.17,.35),(.23,.43),(.255,.52),(.245,.61),(.23,.68),(.27,.74),(.31,.78),(.30,.81),(.20,.81),(.0,.82)]
    lathe('oak_d',[(a*s,b*s) for a,b in pr],(x,y,z),40,mod=lob); c=lambda a,q,h:(x+math.cos(a)*q*s,y+math.sin(a)*q*s,z+h*s)
    for i in range(4):
        a=i*math.pi/2+math.pi/4; hp=crom([(.20,.40),(.31,.42),(.40,.50),(.43,.62),(.39,.73),(.31,.76),(.28,.70),(.33,.66)],3); tube('oak_d',[c(a,*q) for q in hp],np.interp(np.linspace(0,7,len(hp)),range(8),np.array([.04,.05,.055,.055,.05,.04,.035,.02])*s),10)
        a+=math.pi/4; hp=crom([(.10,.12),(.24,.15),(.36,.10),(.40,.06)],3); tube('oak_d',[c(a,*q) for q in hp],np.interp(np.linspace(0,3,len(hp)),range(4),np.array([.05,.06,.05,.03])*s),10)
    for i in range(12): a=i*math.pi/6; tube('oak_d',[c(a,*q) for q in((.17,.80),(.25,.86),(.31,.90),(.33,.86))],[.045*s,.05*s,.04*s,.015*s],5)
    for k,(h,n,q) in enumerate(((.86,11,.185),(.93,11,.20),(1.0,10,.185),(1.07,8,.15),(1.13,6,.10),(1.17,1,0))):
        for i in range(n): a=2*math.pi*(i+.5*(k%2))/n; ball('oak_d',c(a,q,h),(.062*s,.062*s,.055*s),n=6,m=9)
    ball('oak_d',(x,y,z+.98*s),(.18*s,.18*s,.20*s),n=6,m=10)
def column(x,y,z0,z1,rad=.27):
    h=z1-z0; pr=[(rad*1.55,0),(rad*1.55,.10),(rad*1.45,.10),(rad*1.52,.15),(rad*1.45,.21),(rad*1.22,.23),(rad*1.18,.28),(rad*1.32,.32),(rad*1.28,.38),(rad*1.05,.40)]
    pr+=[(rad*(1-.16*(t**1.8)),.42+(h-1.25)*t) for t in np.linspace(0,1,8)]; c=h-.80; pr+=[(rad*.98,c),(rad*.98,c+.05),(rad*.84,c+.07),(rad*.86,c+.2),(rad*1.0,c+.42),(rad*1.30,c+.56)]
    lathe('oak',pr,(x,y,z0),28); box('oak',x-rad*1.6,x+rad*1.6,y-rad*1.6,y+rad*1.6,z1-.14,z1,grain='x'); lathe('oak',[(rad*1.3,h-.24),(rad*1.5,h-.2),(rad*1.45,h-.14)],(x,y,z0),20)
    for i in range(4):
        a=i*math.pi/2+math.pi/4; u=np.array([math.cos(a),math.sin(a),0]); w=np.array([-u[1],u[0],0]); o=np.array([x,y,z1-.27])+u*rad*1.38
        sp=[(.115*(1-t*.82)*math.cos(2.4-t*9.5),.115*(1-t*.82)*math.sin(2.4-t*9.5)) for t in np.linspace(0,1,16)]; tube('oak_d',[o+u*p+np.array([0,0,q]) for p,q in sp],np.linspace(.055,.03,16),6)
    for i in range(8):
        a=i*math.pi/4; f=lambda q,h:(x+math.cos(a)*q*rad,y+math.sin(a)*q*rad,z1+h); tube('oak_d',[f(.9,-.72),f(1.02,-.58),f(1.16,-.46),f(1.34,-.40),f(1.36,-.45)],[.07,.075,.07,.05,.02],6)
# ---------- stairs
G_=.986
def stringx(t):  # half width of main flight at nosing index t (0 top .. 11 bottom)
    return W_(t)
bz=lambda p,t:((1-t)**3)[:,None]*p[0]+(3*(1-t)**2*t)[:,None]*p[1]+(3*(1-t)*t*t)[:,None]*p[2]+(t**3)[:,None]*p[3]
C_=bz(np.array([[4.15,-6.],[4.2,-9.6],[5.2,-12.9],[8.35,-13.77]]),np.linspace(0,1,41))
sagf=lambda t:1.75*(max(t,0)/11)**1.3
def tindex(x,y):
    lo,hi=0.,11.5
    for _ in range(30):
        m=(lo+hi)/2; yy=6+G_*m-sagf(m)*(x/max(4.15,min(9.4,4.15+4.6*(m/11)**2.2)))**2
        if yy<-y: lo=m
        else: hi=m
    return (lo+hi)/2
Ti=np.array([tindex(x,y) for x,y in C_])
def W_(t): return float(np.interp(t,Ti,C_[:,0])) if t<=Ti[-1] else 8.35
def front(t,n=25):
    """nosing curve for tread index t"""
    w=W_(t); wn=max(4.15,min(9.4,4.15+4.6*(t/11)**2.2)); xs=np.linspace(-w,w,n); return np.c_[xs,-(6+G_*t)+sagf(t)*(xs/wn)**2]
CHZ=-.33   # post height under the cherub, from the two-photo fit
def railend(z,rr,zl):
    """the centre handrail sweeps over and curls down to the cherub post (1911 photo)"""
    y0=-(6+G_*9.35); z0=zl-9.35*rr+3.0-.23; zt=z+rr+3.54+CHZ
    p=crom([(y0+.22,z0+.118),(y0+.03,z0+.016),(y0-.12,z0-.05),(y0-.24,z0-.20),(y0-.30,z0-.42),(y0-.33,zt-.02)],5); T_=np.gradient(p,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; n_=np.c_[T_[:,1],-T_[:,0]]; n_*=np.sign((n_@[-.7,.7]).sum())
    pr=np.array(RAIL); grid('oak',[[(d,q[0]+m[0]*v,q[1]+m[1]*v) for d,v in pr] for q,m in zip(p,n_)],[[(i*.05,j*.05) for j in range(len(pr))] for i in range(len(p))])
    box('oak',-.15,.15,y0-.30,y0+.02,zt-.05,z0-.12,grain='z')
def stairs(z,rr,lod=1.,top=True,foot='post'):
    zl=z+12*rr
    # main flight: tread k has nosing height k*rr, index t=12-k
    fr={k:front(12-k) for k in range(1,13)}
    a=np.linspace(-1,1,33); w=9.55; f1=np.c_[a*w,-16.85+1.75*(a*w/8.75)**2]; f1=f1[f1[:,1]<-14.15+.25]; 
    e=f1[-1]; arc=[(e[0]+.35*math.sin(q)*1.,e[1]+.38*(1-math.cos(q))) for q in np.linspace(.3,2.6,7)]; e2=[(-x,y) for x,y in arc][::-1]; fr[1]=np.array(e2+f1.tolist()+arc)
    for k in range(1,12):
        f=fr[k]; g=fr[k+1]; zt=z+k*rr; n=len(f)
        # riser with nosing + brass edge strip
        for q0,q1,d0,d1,m in((-rr,-.09,.09,.09,'oak'),(-.09,-.075,.09,.0,'oak')): 
            grid(m,[[(x,y+d0,zt+q0),(x,y+d1,zt+q1)] for x,y in f],[[(x/4+k*.21,(q0+k)/2),(x/4+k*.21,(q1+k)/2+.02)] for x,y in f])
        grid('brass',[[(x,y,zt-.075),(x,y,zt),(x,y+.10,zt+.004)] for x,y in f],[[(x,0),(x,.05),(x,.1)] for x,y in f])
        xs=f[:,0]; back=np.array([(max(-W_(12-k)-.0,min(W_(12-k),x)) if k>1 else x, 0) for x in xs]); by=np.interp(np.clip(xs,g[0,0],g[-1,0]),g[:,0],g[:,1])+.12
        grid('tread',[[(x,y+.10,zt),(x if k==1 else b[0],max(yb,y+.10),zt)] for (x,y),b,yb in zip(f,back,by)],[[(x/4,y/4),(x/4,yb/4)] for (x,y),yb in zip(f,by)])
    # landing
    f=fr[12]; grid('oak',[[(x,y+.09,zl-rr),(x,y+.09,zl-.09),(x,y,zl-.075)] for x,y in f],[[(x/4,0),(x/4,.2),(x/4,.24)] for x,y in f]); grid('brass',[[(x,y,zl-.075),(x,y,zl),(x,y+.1,zl+.004)] for x,y in f],[[(x,0),(x,.05),(x,.1)] for x,y in f])
    quad('tread',[(-4.5,-5.9,zl),(4.5,-5.9,zl),(4.5,0,zl),(-4.5,0,zl)],[(-1,-1.5),(1,-1.5),(1,0),(-1,0)]); quad('oak',[(4.5,-5.9,zl-.75),(-4.5,-5.9,zl-.75),(-4.5,0,zl-.75),(4.5,0,zl-.75)],[(1,0),(-1,0),(-1,3),(1,3)])
    # soffit of main flight
    ts=np.linspace(0,11,14); 
    grid('oak',[[(s*W_(t),-(6+G_*t)+sagf(t)*s*s,zl-(t+1)*rr-.55) for s in np.linspace(1,-1,9)] for t in ts],[[(t/4,s/2) for s in np.linspace(-4,4,9)] for t in ts])
    # flared side strings and rails
    for sd in(-1,1):
        P=[(sd*x,y,zl-t*rr) for (x,y),t in zip(C_,Ti)]; P=P if sd<0 else P[::-1]; Pn=np.array(P); hr=np.interp(np.arange(41),[0,2.5,6,41],[3.3,3.1,3.0,3.0]); hr=hr if sd<0 else hr[::-1]
        L=pathF(Pn)[1]; s=[L*.40] if sd<0 else [L*.60]
        balus(Pn,3.0,.78,2.32,-.62,strips=s,ends=((.0,.30) if sd<0 else(.30,.0)),lod=lod)
        if foot=='post': pedestal(sd*8.66,-13.77,z+rr,z+4.35,.36); finial(sd*8.66,-13.77,z+4.35)
        else:   # D Deck: the outer rail sweeps down like a swan's neck, levels off and runs into the oak pillar (1911 photo)
            ze=zl-Ti[-1]*rr+3.0-.23; p=crom([(8.28,ze+.02),(8.44,ze-.10),(8.55,ze-.34),(8.66,z+3.02),(8.86,z+2.80),(9.15,z+2.77),(9.66,z+2.77)],5); T_=np.gradient(p,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; n_=np.c_[-T_[:,1],T_[:,0]]; n_[n_[:,1]<0]*=-1; pr=np.array(RAIL)
            G=[[(sd*(q[0]+m[0]*v),-13.77+d,q[1]+m[1]*v) for d,v in pr] for q,m in zip(p,n_)]; grid('oak',G if sd>0 else G[::-1],[[(i*.05,j*.05) for j in range(len(pr))] for i in range(len(p))]); box('oak',sd*8.30,sd*8.48,-13.88,-13.66,z,ze-.02,grain='z'); box('oak',sd*8.48,sd*9.7,-13.86,-13.68,z,z+.62,grain='x')
        # upper flights: landing (|x| 4.5) up to the deck (|x| 10), six risers
        xs=[4.5+1.1*i for i in range(6)]
        for i,x in enumerate(xs):
            zt=zl+(i+1)*rr; x1=x+1.22 if i<5 else 10.6; q=lambda X,Y,Z:(sd*X,Y,Z); fl=(lambda p:p if sd<0 else p[::-1])
            quad('oak',fl([q(x+.09,-5.85,zt-rr),q(x+.09,-.0,zt-rr),q(x+.09,-.0,zt-.08),q(x+.09,-5.85,zt-.08)][::-1]),[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('brass',fl([q(x,-5.85,zt-.075),q(x,0,zt-.075),q(x,0,zt),q(x,-5.85,zt)][::-1]),[(0,0),(1,0),(1,.1),(0,.1)]); quad('brass',fl([q(x,-5.85,zt+.003),q(x+.1,-5.85,zt+.003),q(x+.1,0,zt+.003),q(x,0,zt+.003)][::-1]),[(0,0),(1,0),(1,.1),(0,.1)])
            quad('tread',fl([q(x+.1,-5.85,zt),q(x1,-5.85,zt),q(x1,0,zt),q(x+.1,0,zt)][::-1]),[(x/4,-1.5),(x1/4,-1.5),(x1/4,0),(x/4,0)])
        P=[(sd*x,-5.9,zl+rr+(x-4.5)/1.1*rr) for x in np.linspace(4.85,9.75,12)]; P=P if sd>0 else P[::-1]
        balus(P,3.0,.80,2.35,-.75,ends=(.05,.05),lod=lod)
        pedestal(sd*4.5,-5.9,zl-.75,zl+3.83,.34); finial(sd*4.5,-5.9,zl+3.83)
        a=[(4.5,zl+rr-.73),(10.2,zl+6.18*rr-.73)]; p=[(sd*a[0][0],-5.9,a[0][1]),(sd*a[1][0],-5.9,a[1][1]),(sd*a[1][0],0,a[1][1]),(sd*a[0][0],0,a[0][1])]; quad('oak',p if sd<0 else p[::-1],[(0,0),(1.5,0),(1.5,3),(0,3)])
    # centre rail
    P=[(0,-(6+G_*t),zl-t*rr) for t in np.linspace(.15,9.35,14)]; L=pathF(P)[1]; balus(P,3.0,.78,2.32,-.1,strips=[L*.5],ends=(.05,.0),lod=lod); railend(z,rr,zl)
    pedestal(0,-6.05,zl,zl+3.25,.24,carve=False); pedestal(0,-16.1,z+rr,z+rr+3.54+CHZ,.50)
# ---------- decks
curve=[(-8.5,-20.9)]+[(x,-20.9-4.7*math.sqrt(max(0,1-(x/8.5)**2))) for x in np.sin(np.linspace(-1,1,29)*np.pi/2)[1:-1]*8.5]+[(8.5,-20.9)]
WELL=[(-10,0),(-10,-20.9),(-8.5,-20.9)]
def yedge(x): return -20.9-(4.7*math.sqrt(max(0,1-(x/8.5)**2)) if abs(x)<8.5 else 0)
def slab_boat(z,mat,down=False):
    def q(p): quad(mat,p[::-1] if down else p,[(a[0]/8,a[1]/8) for a in(p[::-1] if down else p)])
    q([(-XW,YA,z),(-10,YA,z),(-10,0,z),(-XW,0,z)]); q([(10,YA,z),(XW,YA,z),(XW,0,z),(10,0,z)])
    xs=[-10,-8.5001]+[c[0] for c in curve]+[8.5001,10]
    for a,b in zip(xs[:-1],xs[1:]):
        if b-a>1e-6: q([(a,YA,z),(b,YA,z),(b,yedge(b),z),(a,yedge(a),z)])
def light(x,y,z,s=1.,n='lamp'):
    lathe('gilt',[(.0,0),(.16*s,0),(.17*s,-.05),(.09*s,-.08),(.09*s,-.12),(.40*s,-.17),(.46*s,-.20),(.47*s,-.27),(.42*s,-.29)],(x,y,z),20)
    pr=[(.42*math.cos(a)*s,-.28*s-.40*math.sin(a)*s) for a in np.linspace(0,1.45,7)]; lathe('lampglow',[(a*.86,b*1.) for a,b in pr],(x,y,z),16)
    for i,a in enumerate(np.linspace(0,1.35,8)):
        rad=.43*math.cos(a)*s; m=max(6,int(30*math.cos(a)))
        for j in range(m): t=2*math.pi*(j+.5*(i%2))/m; ball('crystal',(x+rad*math.cos(t),y+rad*math.sin(t),z-.28*s-.41*math.sin(a)*s),.034*s,n=2,m=4)
    ball('crystal',(x,y,z-.75*s),.055*s,n=5,m=8); LAMPS.append((x,y,z-.5*s,n))
LAMPS=[]
def window(F,u,z,w=1.35,h=3.1):
    """arched window with glazing bars; F's d>0 is into the room"""
    a=[(u-w,z),(u+w,z),(u+w,z+h)]+[(u+w*math.cos(t),z+h+w*math.sin(t)) for t in np.linspace(0,np.pi,13)[1:-1]]+[(u-w,z+h)]
    ring('oak',F,a,[(-.22,0),(-.22,.10),(-.12,.14),(-.03,.12),(0,.05),(0,.02)]); add('daylight',[F(*p,.018) for p in a],[tuple(range(len(a)))],[[(p[0]/4,p[1]/4) for p in a]])
    b=lambda p,q,t=.035:tube('oak',[F(*p,.05),F(*q,.05)],t,4)
    for s in(-.33,.33): b((u+s*w,z),(u+s*w,z+h+w*.45))
    for k in range(1,5): b((u-w,z+h*k/4),(u+w,z+h*k/4))
    tube('oak',[F(u+w*.45*math.cos(t),z+h+w*.45*math.sin(t),.05) for t in np.linspace(0,np.pi,11)],.035,4)
    for t in(np.pi/4,np.pi/2,3*np.pi/4): b((u+w*.45*math.cos(t),z+h+w*.45*math.sin(t)),(u+w*math.cos(t),z+h+w*math.sin(t)))
def door(F,u,z,w=1.5,h=6.9,glass=False):
    ring('oak',F,R(u-w-.35,u+w+.35,z,z+h+.35),[(0,0),(0,.14),(.08,.18),(.25,.16),(.35,.08),(.36,.03)])
    for s in(-1,1):
        a,b=(u-w,u) if s<0 else(u,u+w); flat('oak',F,a+.01,b-.01,z+.02,z+h,'v',.03); G=lambda p,q,d:F(p,q,d+.03); panel(G,a+.2,b-.2,z+.4,z+2.4)
        if glass: flat('daylight',F,a+.3,b-.3,z+3.,z+h-.5,'v',.05); panel(G,a+.2,b-.2,z+2.9,z+h-.4)
        else: panel(G,a+.2,b-.2,z+2.7,z+h-.3)
        ball('brass',F(u+s*.16,z+3.1,.12),.07)
exec(open('room.py').read())
