"""The foot of the forward Grand Staircase, for the spaces that meet there. Not a room of its own.
Ship feet, x to starboard, y to the bow, z 0 = the floor of D Deck, the wall with the clock stands at y 3.4.
`recep` draws upper() (all that stands above the floor of D Deck) and rails() (they rise a little above it); `dlobby` draws lower() and rails(), and has the rest only to throw its shadow.
The flight: 14 risers of six inches and 13 goings of a foot, then seven at each side up to C Deck. Its curve is Titanic's (deck plan of December 1911); posts, columns, rails and the lowest steps are measured in
William Rau's photograph of Olympic's reception room, 1911 (camera solved from the columns). Table: research/rooms/stairs2.md, "The steps". Patterns of balustrade, posts and carving: rooms/stairs2.py.
Use:  S=stair(globals()); S['upper'](); S['rails']()        a room that has `from kit import *` and `from furn import *`"""
def stair(G):
    import os
    f='rooms/stairs2.py' if os.path.exists('rooms/stairs2.py') else 'rooms/stairs.py'; src0=open(f).read(); N={}; exec('from kit import *\nfrom furn import *\npi=math.pi',N)
    a,b=src0.index('# ---------------- the staircase: drawn by'),src0.index("GRP[0]='st'\nBN['stairs'](0"); s0,s1=src0.index('def soffit(z,rr)'),src0.index('soffit(0.,r)')
    N.update(SY=3.4,TX=10.55,TF=10.9); exec(MATS,N); exec(src0[a:b],N); exec(src0[s0:s1],N); exec(BODY,N); return N
MATS='''
OAK=dict(tex='oak.jpg',nrm='oak_n.png',rough=.45,ns=.5,bakecol=(.28,.155,.07))
mat('soak',**OAK,web=dict(k='varnish',cut=2.0)); mat('oakw',**OAK,lm=True,web=dict(k='varnish',cut=1.5)); mat('sflute',**OAK,web=dict(k='varnish',cut=2.4,sharp=80)); mat('soak_d',(.23,.115,.045),.42,web=dict(k='varnish')); mat('sbrass',(.72,.53,.27),.3,1.,web=dict(k='metal')); mat('gilt',(.62,.41,.17),.36,.95,web=dict(k='metal',sharp=95)); mat('giltmed',(.62,.41,.17),.38,1.,nrm='orn_n.png',web=dict(k='metal'))
mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45,ns=.75,bakecol=(.22,.12,.055),web=dict(k='varnish')); mat('iron',(.025,.022,.02),.42,.7,web=dict(k='iron',sharp=80)); mat('cwhite',(.82,.80,.75),.6,lm=True,web=dict(k='paint')); mat('wmould',(.82,.80,.75),.55,web=dict(k='paint',cut=2.6))
mat('steps',tex='gs_lino.jpg',rough=.36,bakecol=(.55,.48,.35),web=dict(k='glaze',cut=1.3,tint=(.86,.80,.71)))
'''
BODY='''
NM['tread']='steps'; flat,panel=BN['flat'],BN['panel']; RR=.5; ZL=7.; TOP=-6.; NK=14; W9=9.55   # in the frame of the old drawings the clock wall is y 0: the landing's edge is at -6, the lowest step at -19
CU=np.array([(4.15,-6.),(4.2,-6.6),(4.35,-7.9),(4.8,-9.2),(5.75,-10.6),(6.8,-11.9),(8.0,-12.9),(8.9,-13.62),(9.5,-14.1)])   # half width of the flight, from the deck plan
_q=np.linspace(0,1,len(CU)); _p=np.linspace(0,1,49); CV=np.c_[np.interp(_p,_q,CU[:,0]),np.interp(_p,_q,CU[:,1])]
for _ in range(14): CV[1:-1]=(CV[:-2]+2*CV[1:-1]+CV[2:])/4
SG=lambda t:1.15*(max(t,0)/13)**1.6   # how far the ends of a step stand forward of its middle, at x 8.75
def tix(x,y):   # the step, counted down from the landing, that passes a point
    lo,hi=0.,14.
    for _ in range(34):
        m=(lo+hi)/2
        if -TOP+m-SG(m)*(x/8.75)**2<-y: lo=m
        else: hi=m
    return (lo+hi)/2
TC=np.array([tix(*q) for q in CV]); HW=lambda t:float(np.interp(t,TC,CV[:,0])) if t<=TC[-1] else W9
def nose(k,n=27):
    t=NK-k; w=HW(t); x=np.linspace(-w,w,n); return np.c_[x,TOP-t+SG(t)*(x/8.75)**2+{1:1.35,2:.45}.get(k,0.)*(np.abs(x)/W9)**7]
# heights of the outer rails, read in the photograph (ship y, top of the rail); at the foot it curls over and runs level into the column
RT=np.array([(-2.6,9.95),(-4.61,8.95),(-5.87,8.28),(-7.23,7.50),(-8.30,6.87),(-9.13,6.35),(-9.79,5.87),(-10.22,5.50),(-10.54,5.17),(-10.70,4.93)])[::-1]
def flight(lod=.7):
    F_={k:nose(k) for k in range(1,NK+1)}
    for k in range(1,NK):
        f,g=F_[k],F_[k+1]; z=k*RR
        for q0,q1,d0,d1 in((-RR,-.09,.09,.09),(-.09,-.075,.09,.0)): grid('oak',[[(x,y+d0,z+q0),(x,y+d1,z+q1)] for x,y in f],[[(x/4+k*.21,(q0+k)/2),(x/4+k*.21,(q1+k)/2+.02)] for x,y in f])
        grid('brass',[[(x,y,z-.075),(x,y,z),(x,y+.10,z+.004)] for x,y in f],[[(x,0),(x,.05),(x,.1)] for x,y in f])
        xb=np.clip(f[:,0],g[0,0],g[-1,0]); yb=np.interp(xb,g[:,0],g[:,1])+.12
        grid('tread',[[(x,y+.10,z),(b,max(c,y+.10),z)] for (x,y),b,c in zip(f,xb,yb)],[[(x/4,y/4),(b/4,c/4)] for (x,y),b,c in zip(f,xb,yb)])
    f=F_[NK]; grid('oak',[[(x,y+.09,ZL-RR),(x,y+.09,ZL-.09),(x,y,ZL-.075)] for x,y in f],[[(x/4,0),(x/4,.2),(x/4,.24)] for x,y in f]); grid('brass',[[(x,y,ZL-.075),(x,y,ZL),(x,y+.1,ZL+.004)] for x,y in f],[[(x,0),(x,.05),(x,.1)] for x,y in f])
    quad('tread',[(-4.5,-5.9,ZL),(4.5,-5.9,ZL),(4.5,0,ZL),(-4.5,0,ZL)],[(-1,-1.5),(1,-1.5),(1,0),(-1,0)])
    # outer strings and rails: down the curve, over the curl and level into the square column
    P=[(x,y,float(np.interp(y+SY,RT[:,0],RT[:,1]))-2.95) for x,y in CV[::2]]+[(9.60,-14.27,1.70),(9.70,-14.47,1.53),(9.79,-14.72,1.475),(9.87,-15.0,1.47),(9.94,-15.36,1.47)]; c_=np.r_[0,np.cumsum([math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(P,P[1:])])]; L=c_[-1]; s0=float(np.interp(8.9,[-q[1]-SY for q in P],c_)); s1=float(np.interp(10.88,[-q[1]-SY for q in P],c_))
    for sd in(-1,1): Q=[(sd*x,y,z) for x,y,z in P]; e=[s0,s1]; Q=Q if sd<0 else Q[::-1]; balus(Q,2.95,.78,2.32,-.62,strips=e if sd<0 else [L-s for s in e][::-1],ends=(.0,.12) if sd<0 else (.12,.0),lod=lod)
    for sd in(-1,1):   # what closes the side of the lowest four steps, between the column and the curl
        for a,b in((-15.4,-14.0),): Fs=lambda u,v,d,sd=sd:(sd*(9.62+d),(a+b)/2+sd*u,v); flat('oak',Fs,-(b-a)/2,(b-a)/2,0.,.95); panel(Fs,-(b-a)/2+.12,(b-a)/2-.12,.12,.85)
    # the rail down the middle: it sweeps over and curls down to the post that carries the candelabrum
    P=[(0,TOP-t,ZL-t*RR) for t in np.linspace(.15,11.22,16)]; l=11.07; balus(P,3.0,.78,2.32,-.1,strips=[l*.34,l*.68],ends=(.05,.0),lod=lod)
    y0=TOP-11.22; z0=ZL-11.22*RR+2.77; zt=3.55; p=crom([(y0+.22,z0+.11),(y0+.03,z0+.012),(y0-.10,z0-.05),(y0-.20,z0-.18),(y0-.25,z0-.36),(y0-.27,zt-.02)],5); T_=np.gradient(p,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; n_=np.c_[T_[:,1],-T_[:,0]]; n_*=np.sign((n_@[-.7,.7]).sum()); pr=np.array(BN['RAIL'])
    grid('oak',[[(d,q[0]+m[0]*v,q[1]+m[1]*v) for d,v in pr] for q,m in zip(p,n_)],[[(i*.05,j*.05) for j in range(len(pr))] for i in range(len(p))]); box('oak',-.15,.15,y0-.24,y0+.02,zt-.05,z0-.12,grain='z')
    pedestal(0,TOP-.05,ZL,ZL+3.25,.24,carve=False); pedestal(0,-18.13,RR,3.55,.52)
def under(z0=-.02):   # the underside of the flight, plaster in moulded frames between the strings; at the foot a boarded face closes it to the floor
    H=lambda t:ZL-t*RR-1.0; S=lambda t,s,d=0.:(s*(HW(t)-.12),TOP-t+SG(t)*(s*(HW(t)-.12)/8.75)**2,H(t)-d); tb=8.55; ts=np.linspace(0,tb,18); xs=np.linspace(1,-1,13)
    grid('white',[[S(t,s) for s in xs] for t in ts],[[(t/4,s) for s in xs] for t in ts])
    for a,b in((.35,2.75),(3.05,5.45),(5.75,8.2)):   # three frames across, each following the curve
        Pq=[S(a,s) for s in np.linspace(-.90,.90,7)]+[S(t,.90) for t in np.linspace(a,b,6)[1:]]+[S(b,s) for s in np.linspace(.90,-.90,7)[1:]]+[S(t,-.90) for t in np.linspace(b,a,6)[1:-1]]; c=np.mean(Pq,0)
        for q0,d0,q1,d1 in((1,.0,.985,.07),(.985,.07,.955,.09),(.955,.09,.93,.03),(.93,.03,.92,.0)): n=len(Pq); R0=[tuple(c+(np.array(p)-c)*q0-np.array((0,0,d0))) for p in Pq]; R1=[tuple(c+(np.array(p)-c)*q1-np.array((0,0,d1))) for p in Pq]; [quad('white',[R0[i],R0[(i+1)%n],R1[(i+1)%n],R1[i]],[(0,0),(.2,0),(.2,.1),(0,.1)]) for i in range(n)]
    f=[S(tb,s) for s in np.linspace(-1,1,15)]; grid('oak',[[(x,y,z0),(x,y,z)] for x,y,z in f],[[(x/4,0),(x/4,.4)] for x,y,z in f])
def upper(lod=.7,wall=True):
    GRP[0]='st'; u=seven(src[src.index('        # upper flights'):src.index('    # centre rail')]); exec('for sd in(-1,1):\\n'+u,dict(BN,zl=ZL,rr=3.5/6,lod=lod)); flight(lod); under()
    for s in(-1,1):   # the open wells beside the flight, railed round, with a square fluted column on each post
        L=9.9; balus([(s*10,-5.9-L*t,0.) for t in np.linspace(0,1,5)],2.9,.95,2.30,-.75,strips=[L/2],ends=(.36,.50),lod=lod); pedestal(s*10,-5.9,-.75,3.23,.36); pedestal(s*10,-15.8,0,3.31,.42); sqcol(s*10,-5.9,3.23,9.15); sqcol(s*10,-15.8,3.31,9.15)
    if wall: back()
    rename('st','main',SY); GRP[0]='main'; soffit(0.,3.5/6)
    if wall: rect('oakw',WY(SY,-1),-10.55,10.55,-3.28,10.5,turn=True)
def sqcol(x,y,z0,z1):   # square fluted oak column, one piece for all
    h=round(z1-z0,3); w=.33
    def draw(n=5):
        box('oak',-w-.16,w+.16,-w-.16,w+.16,0,.22,grain='z'); box('oak',-w,w,-w,w,.2,h-.5,grain='z'); [box('oak',-w-q,w+q,-w-q,w+q,h-a,h-b,grain='x') for q,a,b in((.06,.86,.76),(.08,.52,.40),(.16,.40,.22),(.24,.22,0))]
        for i in range(4):
            F=lambda u,v,d,i=i:[(u,-d,v),(d,u,v),(-u,d,v),(-d,-u,v)][i]
            for q in np.linspace(-.23,.23,n): add('oak',[F(q-.034,.5,w),F(q+.034,.5,w),F(q+.034,h-1.1,w),F(q-.034,h-1.1,w),F(q,.5,w+.035),F(q,h-1.1,w+.035)],[(0,4,5,3),(4,1,2,5),(0,1,4),(3,5,2)],[[(0,0),(.05,0),(.05,3),(0,3)]]*2+[[(0,0)]*3]*2)
    repeat(('q',h),'sqc',draw,lambda:(box('oak',-w-.12,w+.12,-w-.12,w+.12,0,.22,grain='z'),box('oak',-w,w,-w,w,.2,h-.4,grain='z'),box('oak',-w-.16,w+.16,-w-.16,w+.16,h-.4,h,grain='x')),(x,y+SY,z0,0.)); SOLID.append((-w-.1,w+.1,-w-.1,w+.1,0,h,(x,y+SY,z0,0.)))
def back():   # the wall under and over the half landing: a tall carved frame above the lower landing, plain strips and tall panels beside it, as far as the photograph shows them
    w=BN['wallF']; zb=-3.18
    a,b,c,d=-1.45,1.45,-.05,4.8; ring('oak',w,R(a-.42,b+.42,c-.42,d+.42),BN['PF']); flat('soak_d',w,a,b,c,d,'v',.03); panel(lambda u,v,e:w(u,v,e+.02),a+.12,b-.12,c+.12,d-.12)
    for s in(-1,1): relief('carve',lambda u,v,e,s=s:w(s*2.06+u,v,e),(-.19,.19,c-.3,d+.3),BN['ornH'][0:1024,0:190],.13,(0,190/2048,0,1),24)
    tube('carve',[w(x,5.62-.32*(1-(x/1.3)**2),.12) for x in np.linspace(-1.3,1.3,15)],[.05+.07*math.sin(pi*t) for t in np.linspace(0,1,15)],7); [tube('carve',[w(s*1.3,5.66,.1),w(s*1.36,5.3,.1),w(s*1.33,4.95,.08)],[.08,.06,.03],6) for s in(-1,1)]; ball('carve',w(0,5.36,.12),(.16,.1,.16),n=5,m=8)
    for s in(-1,1):
        for x0,x1 in((2.55,2.95),(4.2,4.6)): box('oak',*sorted((s*x0,s*x1)),-.10,0,zb,6.2,grain='z')
        ring('oak',w,R(*sorted((s*3.08,s*4.07)),zb+.75,5.95),BN['RAISE'])
        for x0,x1 in((4.85,7.2),(7.55,9.9)):   # beside the flights down the panels follow the steps below and the soffit above
            lo=lambda x:zb+max(0.,abs(x)-4.7)*.529+.75; hi=lambda x:ZL+(abs(x)-4.5)*.545-1.35; Pq=[(s*x0,lo(x0)),(s*x1,lo(x1)),(s*x1,hi(x1)),(s*x0,hi(x0))]; ring('oak',w,Pq if s>0 else Pq[::-1],BN['RAISE'])
# ---------------- the flights that go on down to E Deck
DR=9/17.; DX=9.7; ZD=-6*DR; XN=3.62; YW=-6.3; GW=.9; NW=11; YF=YW-GW*(NW-1)-.0   # six risers inwards from the deck, a landing, eleven towards the stern
def rails(lod=.7):   # posts and rails of the flights down. They stand up through the floor, so both spaces have them
    GRP[0]='st'; dn=lambda x:-(DX-x)*DR
    for s in(-1,1):
        P=[(s*x,-5.9,dn(x)-.72) for x in np.linspace(9.02,5.0,9)]+[(s*4.7,-5.9,ZD-.66),(s*4.4,-5.9,ZD-.40),(s*4.1,-5.9,ZD-.30),(s*(XN+.3),-5.9,ZD-.28)]; P=P[::-1] if s>0 else P; balus(P,2.95,.78,2.32,-.62,strips=[2.6],ends=(.06,.1),lod=lod)
        p=crom([(9.70,3.30),(9.52,3.24),(9.38,2.96),(9.30,2.45),(9.20,2.00),(9.02,dn(9.02)-.72+2.95)],5); pr=np.array(BN['RAIL']); T_=np.gradient(p,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; n_=np.c_[-T_[:,1],T_[:,0]]; n_*=np.sign((n_@[.3,.95]).sum())   # the swan's neck at the post
        G=[[(s*(q[0]+m[0]*(v-.19)),-5.9+d,q[1]-.02+m[1]*(v-.19)) for d,v in pr] for q,m in zip(p,n_)]; grid('oak',G if s>0 else G[::-1],[[(i*.05,j*.05) for j in range(len(pr))] for i in range(len(p))])
        pedestal(s*XN,-5.9,ZD-.75,ZD+3.45,.30); finial(s*XN,-5.9,ZD+3.45,.95)
        P=[(s*XN,YW+.1-GW*t,ZD-DR*t) for t in np.linspace(.12,NW-1.35,10)]; l=GW*(NW-1.47); balus(P,3.0,.78,2.32,-.55,strips=[l*.5],ends=(.06,.06),lod=lod)
        pedestal(s*XN,YF+.02,-9.,-9.+3.95,.30); finial(s*XN,YF+.02,-9.+3.95,.95)
    rename('st','main',SY); GRP[0]='main'
def lower():   # steps, landing and strings below the floor of D Deck, and the wall behind them
    GRP[0]='st'
    for sd in(-1,1):
        for i in range(6):   # nosings: the deck's own edge at 9.7, then five treads and the landing
            x=DX-i; z=-i*DR; x1=x-1.; q=lambda X,Y,Z:(sd*X,Y,Z); fl=lambda p:p if sd>0 else p[::-1]; e=(-6.02,0.)
            quad('oak',fl([q(x+.09,e[0],z-DR),q(x+.09,e[1],z-DR),q(x+.09,e[1],z-.08),q(x+.09,e[0],z-.08)]),[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('brass',fl([q(x,e[0],z-.075),q(x,e[1],z-.075),q(x,e[1],z),q(x,e[0],z)]),[(0,0),(1,0),(1,.1),(0,.1)]); quad('brass',fl([q(x+.1,e[0],z+.003),q(x,e[0],z+.003),q(x,e[1],z+.003),q(x+.1,e[1],z+.003)]),[(0,0),(1,0),(1,.1),(0,.1)])
            if i<5: quad('tread',fl([q(x+.09,e[1],z-DR),q(x+.09,e[0],z-DR),q(x1+.09,e[0],z-DR),q(x1+.09,e[1],z-DR)]),[(x/4,0),(x/4,-1.5),(x1/4,-1.5),(x1/4,0)])
    quad('tread',[(-4.72,-6.2,ZD),(4.72,-6.2,ZD),(4.72,0,ZD),(-4.72,0,ZD)],[(-1.2,-1.55),(1.2,-1.55),(1.2,0),(-1.2,0)])
    w=XN-.12
    for k in range(NW):   # the wide flight: straight, the same width from top to bottom, no rail in the middle
        y=YW-GW*k; z=ZD-DR*k; quad('oak',[(-w,y+.09,z-DR),(w,y+.09,z-DR),(w,y+.09,z-.08),(-w,y+.09,z-.08)],[(0,0),(1.7,0),(1.7,.25),(0,.25)]); quad('brass',[(-w,y,z-.075),(w,y,z-.075),(w,y,z),(-w,y,z)],[(0,0),(1,0),(1,.1),(0,.1)]); quad('brass',[(-w,y,z+.003),(w,y,z+.003),(w,y+.1,z+.003),(-w,y+.1,z+.003)],[(0,0),(1,0),(1,.1),(0,.1)])
        if k<NW-1: quad('tread',[(-w,y-GW+.09,z-DR),(w,y-GW+.09,z-DR),(w,y+.09,z-DR),(-w,y+.09,z-DR)],[(-w/4,(y-GW)/4),(w/4,(y-GW)/4),(w/4,y/4),(-w/4,y/4)])
    rename('st','main',SY); GRP[0]='main'
'''
