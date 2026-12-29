"""Main electric engine room, tank top, abaft the turbine room, after The Shipbuilder, June 1911 (pp. 108 to 112, Figs. 122 to 126) and The Engineer, 3 March 1911 (section at frame 81).
X starboard, Y towards the bow, Z above the model's tank top (-79), in ship feet. The model's orlop deck is 2 ft lower than the real one, so everything that stands on the floor is set as on the drawings but 1.5 ft low against the turbine room (floor ZF). Tools come from engine.py and _boilers.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _boilers import *
engine_mats(); K.update(drop=[],climbs=[],e=200)
mat('cast',(.305,.319,.291),.56,web=dict(k='paint',cut=2.6,env=.55)); mat('cover',(.340,.352,.322),.52,web=dict(k='paint',cut=3.,env=.6)); mat('slate',tex='dy_slate.jpg',rough=.15,bakecol=(.02,.021,.024),web=dict(k='enamel',cut=4.)); mat('blk',(.016,.016,.018),.32,web=dict(k='enamel',cut=4.)); mat('porc',(.78,.77,.73),.14,web=dict(k='glaze',cut=5.)); mat('lead',(.085,.088,.092),.62,web=dict(k='paint',cut=3.5)); mat('coil',(.115,.052,.028),.42,web=dict(k='varnish',cut=3.)); mat('comm',tex='dy_comm.jpg',rough=.26,metal=1.,bakecol=(.45,.22,.12),web=dict(k='metal',cut=3.4,env=1.9))
mat('inst',tex='dy_dials.jpg',rough=.18,bakecol=(.4,.4,.37),web=dict(k='glaze',cut=6.)); mat('mplate',tex='dy_plates.jpg',rough=.3,metal=.4,bakecol=(.3,.22,.1),web=dict(k='metal',cut=6.)); mat('opal',(.50,.49,.44),.2,web=dict(k='glaze',cut=5.)); mat('lit',(1.,.74,.38),.4,emit=2.2); mat('galf',(.060,.020,.013),.5,lm=True,web=dict(k='stone')); mat('rub',(.018,.018,.018),.8,web=dict(cut=3.)); mat('ash',(.42,.28,.13),.4,web=dict(k='varnish',cut=4.)); mat('leaf',(.305,.319,.291),.4,web=dict(k='paint',cut=2.4))
ZF=-4.45; C=2.58; ZP=ZF+C+4.35; ZO=8.0; ZU=7.9; ZG=15.35; HW=19.35; YA,YM,YR=-395.75,-328.5,-331.9; SX=8.75; YAF,YFW=-381.7,-343.3; WPZ=-1.89; ZSC,ZSW=2.6,.10
FL=lambda u,v,d:(u,v,d); AX_=(0,1.,0); ell=lambda cx,cy,a,b,n=24:[(cx+a*math.cos(2*PI*k/n),cy+b*math.sin(2*PI*k/n)) for k in range(n)]
CELLU=lambda i:((i%4)/4,1-(i//4+1)/2,.25,.5)
def face_(F,Q,i,s):
    """an instrument face: polygon Q in units of the drawn cell (-1.1 to 1.1), s = size in ft"""
    x0,y0,w,h=CELLU(i); KEEP.add(CID[0]); add('inst',[F(u*s,v*s,0) for u,v in Q],[tuple(range(len(Q)))],[[(x0+(u+1.1)/2.2*w,y0+(v+1.1)/2.2*h) for u,v in Q]])
CIRC=ell(0,0,1.02,1.02,22); SHIELD=[(1.36*math.cos(t),-.42+1.36*math.sin(t)) for t in np.linspace(math.radians(33),math.radians(147),16)]+[(-.72,-.12),(-.66,-1.),(.66,-1.),(.72,-.12)]; SHIELD=[(min(max(u,-1.1),1.1),v) for u,v in SHIELD]
def sectorm(p,sgn,s,cell):
    """one of the fan shaped instruments of Fig. 125, on its swivel; sgn=+1 faces the bow"""
    F=lambda u,v,d:(p[0]-sgn*u,p[1]+sgn*d,p[2]+v); ext('blk',[(u*s*1.06,v*s*1.06) for u,v in SHIELD],F,-.30,.02); G=lambda u,v,d:F(u,v,.026+d); face_(G,SHIELD,cell,s)
    LO[0] or pipe('steel',[F(u*s*1.05,v*s*1.05,.03) for u,v in SHIELD+SHIELD[:1]],.016,5,cap=False); turn('blk',[(0,0),(.10,0),(.07,.08),(.07,.34),(0,.34)],(p[0],p[1]-sgn*.13,p[2]-s*1.06-.3),seg=10)
# ---------------- one generating set (Figs. 123 and 124): shaft along y at height C, dynamo towards -y, the middle of the magnet at y 0
def gset():
    Y=AX_; O=lambda y:(0,y,C); T=lambda m,P,seg=28,**k:turn(m,P,(0,0,C),Y,seg,**k)
    pad('cast',rr(-2.65,2.65,2.7,14.4,.12),FL,0,.28,.04); pad('cast',rr(-2.55,2.55,2.95,14.2,.3),FL,.28,2.35,.08); pad('cast',rr(-1.3,1.3,-4.7,2.7,.12),FL,0,.16,.03); pad('cast',rr(-4.75,4.75,-1.0,1.1,.12),FL,0,.2,.03)
    ext('cast',[(-4.6,.16),(-2.95,.16),(-3.1,2.05),(-4.4,2.05)],lambda y,z,d:(d,y,z),-.72,.72); T('cast',[(0,-4.72),(.5,-4.72),(.62,-4.6),(.62,-2.98),(.5,-2.86),(.34,-2.86)],24); pad('cast',rr(-.86,.86,-4.42,-3.12,.08),FL,C-.12,C+.10,.03); [nut('nut',(s*.74,y,C+.10),UPZ,.07,.08,False) for s in(1,-1) for y in(-4.2,-3.35)]; [turn('brass',[(0,0),(.11,0),(.11,.05),(.04,.09),(.04,.17),(.08,.19),(0,.23)],(0,y,C+.60),seg=10) for y in(-4.2,-3.4)]
    pipe('steel',[(0,y,C) for y in np.linspace(-2.95,4.4,6)],.33,18,cap=False)
    T('cast',[(.33,-2.82),(1.12,-2.82),(1.20,-2.74),(1.20,-2.70)],24); turn('comm',[(1.27,-2.70),(1.27,-1.7),(1.27,-.86)],(0,0,C),Y,36,sc=(.25,.25)); T('copper',[(1.27,-.86),(1.95,-.80),(1.95,-.72),(1.3,-.70)],36)
    T('coil',[(1.95,-.72),(2.08,-.55),(2.08,.55),(1.95,.72),(1.45,.86),(1.1,.86),(.9,.60)],36); T('cast',[(.33,.50),(.8,.50),(.8,.9),(.33,.95)],20)
    T('cast',[(3.02,-.60),(3.10,-.70),(3.18,-.70),(3.24,-.56),(3.40,-.50),(3.56,-.16),(3.56,.16),(3.40,.50),(3.24,.56),(3.18,.70),(3.10,.70),(3.02,.60),(3.02,-.60)],44)
    for k in range(20):
        a=PI*k/10+PI/20; r=V(math.cos(a),0,math.sin(a)); t=V(-math.sin(a),0,math.cos(a)); c=V(0,0,C)
        if c[2]+r[2]*2.6<-.3: continue
        if k%2: obx('coil',c+r*2.68,(t,V(*Y),r),(.17,.50,.30),.05); obx('cast',c+r*2.6,(t,V(*Y),r),(.07,.44,.46),.0)
        else: obx('coil',c+r*2.72,(t,V(*Y),r),(.36,.62,.25),.07); obx('cast',c+r*2.32,(t,V(*Y),r),(.36,.50,.16),.03)
    for s in(1,-1):
        pad('cast',rr(s*2.95 if s>0 else -4.7,4.7 if s>0 else -2.95,-.78,.88,.1),FL,.2,1.68,.06); ext('cast',[(s*2.95,1.68),(s*3.95,1.68),(s*3.42,C+.62),(s*3.1,C+.62)],lambda u,z,d:(u,d,z),-.36,.36); pad('cast',rr(min(s*3.3,s*3.95),max(s*3.3,s*3.95),-.42,.42,.05),FL,C-.14,C+.14,.03); [nut('nut',(s*3.72,y,C+.14),UPZ,.09,.09,False) for y in(-.2,.2)]; [nut('nut',(s*x,-.79,z),(0,-1,0),.09,.08,False) for x in(3.4,4.3) for z in(.6,1.3)]; [nut('nut',(s*4.55,y,.2),UPZ,.09,.09,False) for y in(-.9,1.0)]
        torus('steel',(s*1.2,0,C+3.78),(0,1,0),.14,.035,16,6); turn('steel',[(0,0),(.09,0),(.09,.1),(0,.1)],(s*1.2,0,C+3.36),seg=8)
    T('cast',[(1.86,-1.02),(2.02,-1.02),(2.02,-.90),(1.86,-.90),(1.86,-1.02)],36); [torus('copper',(0,y,C),Y,1.72,.035,40,5) for y in(-1.25,-1.40)]
    for k in range(10):
        a=PI*k/5+.31; r=V(math.cos(a),0,math.sin(a)); t=V(-math.sin(a),0,math.cos(a)); c=V(0,0,C); pipe('brass',[c+r*1.66+V(0,-.94,0),c+r*1.66+V(0,-2.62,0)],.035,6); pipe('cast',[c+r*1.94+V(0,-.96,0),c+r*1.66+V(0,-1.02,0)],.06,6)
        for j in range(5): q=c+r*1.42+V(0,-2.45+.32*j,0); obx('brass',q,(t,V(*Y),r),(.075,.11,.10)); obx('dark',q-r*.12,(t,V(*Y),r),(.05,.09,.05)); LO[0] or pipe('copper',[q+r*.1,q+r*.22+t*.07,c+r*1.66+V(0,-2.45+.32*j,0)],.012,4,cap=False)
    T('cast',[(1.62,1.52),(1.72,1.46),(2.12,1.46),(2.19,1.53),(2.19,2.22),(2.12,2.29),(1.72,2.29),(1.62,2.22)],44); T('cast',[(.7,1.72),(1.68,1.80),(1.68,1.98),(.7,2.06)],32); T('cast',[(.33,1.3),(.78,1.3),(.78,2.34),(.33,2.34)],24); ringof('nut',(0,2.34,C),Y,.6,8,.09,.09,stud=False); ringof('nut',(0,1.3,C),(0,-1,0),.6,8,.09,.09,stud=False)
    ext('cast',[(2.95,2.3),(4.32,2.3),(4.32,C+1.32),(3.85,C+1.30),(3.35,C+1.0),(3.05,C+.35)],lambda y,z,d:(d,y,z),-.92,.92); T('cast',[(.34,2.75),(.62,2.75),(.62,3.0)],20)
    X=lambda t,z,d:(t,d,z); ext('cast',[(-1.62,2.32),(1.62,2.32),(1.62,2.62),(1.06,C+4.2),(-1.06,C+4.2),(-1.62,2.62)],X,4.3,14.2,(1,1),nx=6)
    for s in(1,-1):
        n=unit((s*4.16,0,.56)); up=unit((-s*.56,0,4.16)); S=lambda u,v,d,s=s,n=n,up=up:V(s*1.62,u,2.62)+up*v+n*d
        for y in(5.36,8.70,11.94):
            pad('cover',rr(y-1.12,y+1.12,.42,3.52,.24,4),S,0,.10,.03); pad('cover',rr(y-.74,y+.74,.86,3.08,.2,4),S,.10,.17,.03); Q=[(y+a,.62+2.70*k/4) for a in(-.98,.98) for k in range(5)]+[(y-.49+.49*k,v) for k in range(3) for v in(.55,3.39)]; [nut('nut',S(u,v,.10),n,.052,.05,False) for u,v in Q]; pipe('steel',[S(y-.2,1.97,.17),S(y-.2,1.97,.32),S(y+.2,1.97,.32),S(y+.2,1.97,.17)],.026,5,bend=.05,nb=2)
        for y in(7.03,10.34): pad('cover',ell(y,1.35,.40,.40,20),lambda u,v,d,s=s:(s*(2.55+d),u,v),0,.08,.02); ringof('nut',(s*2.63,y,1.35),(s,0,0),.31,8,.045,.045,stud=False)
    pad('cast',rr(-1.22,1.22,4.12,14.38,.12),FL,C+4.2,C+4.37,.03); z0,z1=C+4.37,C+6.80; E=[4.3,6.18,7.85,9.52,11.14,12.69,14.2]; YC=[5.36,7.03,8.70,10.34,11.94,13.44]
    for s in(1,-1):
        for k in range(6):
            y0,y1=E[k],E[k+1]; o=ell(YC[k],(z0+z1)/2,.46,.94,24); q=[]
            for u,v in o: du,dv=u-YC[k],v-(z0+z1)/2; f=min(((y1 if du>0 else y0)-YC[k])/du if abs(du)>1e-6 else 9e9,(z1-z0)/2/abs(dv) if abs(dv)>1e-6 else 9e9); q.append((YC[k]+du*f,(z0+z1)/2+dv*f))
            o.append(o[0]); q.append(q[0]); gridto('cast',[[(s*.95,u,v) for u,v in q],[(s*.95,u,v) for u,v in o]],[[(0,0)]*25]*2,(s,0,0)); gridto('cast',[[(s*.95,u,v) for u,v in o],[(s*.78,u,v) for u,v in o]],[[(0,0)]*25]*2,(0,0,0)) if 0 else pipe('cover',[(s*.955,u,v) for u,v in o],.035,5,cap=False)
    for y,r in zip(YC,(.125,.07,.125,.07,.125,.07)): pipe('steel',[(0,y,z0),(0,y,z1)],r,12,cap=False); turn('brass',[(r+.02,0),(r+.17,0),(r+.17,.10),(r+.08,.13),(r+.08,.42),(r+.2,.44),(r+.2,.6)],(0,y,z1-.6),seg=14)
    [bx('cast',-.95,.95,y-.03,y+.03,z0,z1) for y in(4.33,7.72,11.02,14.17)]; bx('dark',-.03,.03,4.4,14.1,z0,z0+.02)
    pad('lagst',rr(-1.05,1.05,4.22,14.24,.42,5),FL,C+6.80,C+8.95,.05); [pad('band',rr(-1.066,1.066,4.2,14.26,.43,5),FL,z,z+.12,.01) for z in(C+6.98,C+8.70)]; pad('cover',rr(-1.12,1.12,4.15,14.31,.42,5),FL,C+8.95,C+9.10,.03); [bx('band',-1.068,1.068,y-.05,y+.05,C+6.82,C+8.95) for y in(7.72,11.02)]
    for y in(5.36,8.70,11.94): turn('cover',[(.78,0),(.78,.06),(.70,.09),(.2,.12),(0,.12)],(0,y,C+9.10),seg=24); ringof('nut',(0,y,C+9.16),UPZ,.66,10,.05,.05,stud=False); turn('brass',[(0,0),(.10,0),(.10,.08),(.05,.12),(.05,.26),(.11,.30),(.11,.38),(.04,.42),(.04,.50),(0,.52)],(0,y,C+9.2),seg=10); pipe('brass',[(-.14,y,C+9.63),(.14,y,C+9.63)],.018,5)
    pad('cover',rr(-.52,.52,14.3,15.55,.12),FL,C-.92,C+1.0,.06); T('steel',[(0,15.5),(.22,15.5),(.22,15.72),(0,15.76)],16); pad('cast',R(-.14,.14,C+.9,C+2.55),lambda u,v,d:(u,15.0+d,v),0,.24,.03); turn('brass',[(.40,0),(.42,.10),(.36,.16),(.34,.14)],(0,15.20,C+2.85),Y,22); turn('cast',[(0,-.1),(.40,-.1),(.40,.02),(0,.02)],(0,15.20,C+2.85),Y,22); face_(lambda u,v,d:(-u,15.33+d,C+2.85+v),CIRC,3,.335)
    pipe('steel',[(.3,15.2,C+1.),(.3,15.2,C+7.0)],.035,6); turn('cast',[(0,-.5),(.36,-.5),(.36,-.42),(.27,-.36),(.30,0),(.27,.36),(.36,.42),(.36,.5),(0,.5)],(0,14.85,C+7.5),(0,0,1),18); turn('cast',[(.24,0),(.24,.36),(.36,.38),(.36,.5)],(0,14.2,C+7.5),Y,16); pipe('steel',[(0,14.85,C+7.4),(0,16.05,C+7.4)],.05,8); handwheel('brass',(0,16.0,C+7.4),Y,.5,5)
    KEEP.add(CID[0]); quad('mplate',[(1.075+.02,8.95,C+7.55),(1.075+.02,8.45-.4,C+7.55),(1.075+.02,8.45-.4,C+8.05),(1.075+.02,8.95,C+8.05)][::-1],[(0,1),(.5,1),(.5,0),(0,0)]) if 0 else None
rep('set',gset,[(-SX,YAF,ZF,0.),(SX,YAF,ZF,0.),(-SX,YFW,ZF,180.),(SX,YFW,ZF,180.)],False,[(-2.65,2.65,2.7,14.4,0,2.5),(-1.7,1.7,4.3,14.2,2.5,6.9),(-1.1,1.1,4.2,14.3,6.9,11.8),(-4.75,4.75,-1.0,1.1,0,3.2),(-3.5,3.5,-.75,.75,3.2,6.1),(-2.2,2.2,1.4,2.35,0,4.8),(-1.9,1.9,-4.75,-1.,0,4.4),(-.6,.6,14.3,15.8,0,5.5),(-.6,.6,14.2,16.1,9.2,11.)])
# ---------------- pipes and platforms round the sets; s = side of the ship, e = +1 for the after sets (engine end forward)
def fence_(p,q,z): fence(p,q,z,z+3.25)
for s in(1,-1):
    for y0,e in((YAF,1),(YFW,-1)):
        Q=lambda t,y,z:(s*(SX+t),y0+e*y,ZF+z); pipe('lagst',[Q(1.98,y,C+7.55) for y in np.linspace(4.7,13.9,8)],.54,16); [pipe('lagst',[Q(.9,y,C+7.55),Q(1.98,y,C+7.55)],.42,14,cap=False) for y in(5.36,8.70)]; [flange('cast',Q(1.28,y,C+7.55),(s,0,0),.42,.66,.07,10,.07,20) for y in(5.36,8.70)]
        y=11.4; pipe('lagst',[Q(1.98,y,C+7.55),Q(2.9,y,C+7.75),Q(3.65,y,C+8.05)],.46,14,cap=False); flange('cast',Q(2.7,y,C+7.7),(s,0,.2),.46,.74,.07,10,.07,20); handwheel('brass',Q(2.35,y,C+9.0),UPZ,.42,5); pipe('steel',[Q(2.35,y,C+7.9),Q(2.35,y,C+9.0)],.04,6)
        pipe('lagst',[(s*14.7,y0+e*14.85,6.95),(s*(SX+.6),y0+e*14.85,7.22),(s*SX,y0+e*14.85,7.05),(s*SX,y0+e*14.85,ZF+C+7.95)],.23,12,bend=.45,nb=4)
        for y in(5.36,8.70,11.94):   # drain cocks on the inner side (Fig. 124)
            for z in(C+6.95,C+8.45): pipe('copper',[Q(-1.0,y,z),Q(-1.2,y,z),Q(-1.2,y,C+7.7)],.035,6,bend=.08,nb=2); turn('brass',[(0,0),(.07,0),(.07,.12),(0,.14)],Q(-1.08,y,z),(-s,0,0),8)
            turn('brass',[(0,-.12),(.08,-.1),(.08,.1),(0,.12)],Q(-1.2,y,C+7.7),(0,0,1),8); pipe('brass',[Q(-1.2,y,C+7.7),Q(-1.4,y,C+7.7)],.022,5); pipe('copper',[Q(-1.2,y,C+7.7),Q(-1.2,y,C+4.6)],.028,5,cap=False)
    a,b,c,d=5.55,7.68,9.82,10.75; G=lambda x0,x1,y0,y1,ax='y',h=():grating(min(s*x0,s*x1),max(s*x0,s*x1),y0,y1,ZP,ax,h)
    G(a,b,-357.6,-347.45); G(a,d,-347.45,-343.4,'x'); G(c,d,-357.6,-347.45); G(8.62,11.3,-363.2,-357.6); G(a,11.3,-367.2,-363.2,'x'); G(a,b,-377.6,-367.2); G(c,d,-377.6,-367.2)
    guard([(s*5.6,-357.55),(s*5.6,-343.45),(s*6.8,-343.45)],ZP); guard([(s*8.95,-343.45),(s*10.7,-343.45),(s*10.7,-357.5),(s*11.25,-357.7),(s*11.25,-367.1),(s*10.7,-367.3),(s*10.7,-377.55),(s*9.86,-377.55)],ZP); guard([(s*7.64,-377.55),(s*5.6,-377.55),(s*5.6,-363.25),(s*8.67,-363.25),(s*8.67,-357.7)],ZP)
    ladder((s*6.65,-361.9),(0,1),4.3,ZF,ZP,1.9); ladder((s*7.85,-344.25),(0,1),3.95,ZP,ZO,1.9)
    for y in(-376.5,-370.,-364.6,-359.5,-352.,-345.): pipe('gfrm',[(s*11.0 if y<-357 and y>-367 else s*10.6,y,ZP-.2),(s*11.0 if y<-357 and y>-367 else s*10.6,y,ZF)],.07,8,cap=False)
# ---------------- floor, walls, orlop deck
hl=lambda y0,e:sorted((y0+e*2.74,y0+e*14.36)); HOLES=[(s*SX-2.6,s*SX+2.6,*hl(y,e)) for s in(1,-1) for y,e in((YAF,1),(YFW,-1))]
chequer(-15.4,15.4,YA,YR,ZF,HOLES); [chequer(*x,YR,YM,ZF) for x in((-15.4,-9.2),(9.2,15.4))]; SOLID.append((-15.4,15.4,YA,YM,ZF-.1,ZF,(0,0,0,0)))
SW_=(4.,4.); BN=WY(YA,1); BM=WY(YM,-1); BR=WY(YR,-1); DN=(4.6-1.365,4.6+1.365,ZF+.3,ZF+5.7); DM=(12.2-1.365,12.2+1.365,.3,6.4)
W('wall',BN,-HW,HW,ZF,ZU,[DN],sc=SW_); lining('cast',BN,DN[0],DN[1],DN[2],DN[3],-.3,0,'lrtb'); W('wall',BM,-HW,-9.2,ZF,ZU,sc=SW_); W('wall',BM,9.2,HW,ZF,ZU,[DM],sc=SW_); lining('cast',BM,DM[0],DM[1],DM[2],DM[3],-.3,0,'lrtb'); W('wall',BR,-8.35,8.35,ZF,ZU,sc=SW_)
for s in(1,-1): q=[(s*9.2,YM,ZF),(s*8.35,YR,ZF),(s*8.35,YR,ZU),(s*9.2,YM,ZU)]; quad('wall',q if s<0 else q[::-1],[(0,0),(.87,0),(.87,3.),(0,3.)] if s<0 else [(0,3.),(.87,3.),(.87,0),(0,0)])
def stiff(F,a,b,z0,z1,skip=(),p=2.5):
    for x in np.arange(math.ceil(a/p)*p,b,p):
        if any(q0<x<q1 and w0<z1 and w1>z0 for q0,q1,w0,w1 in skip): continue
        ext('frame',[(-.03,0),(.03,0),(.03,.42),(-.17,.42),(-.17,.36),(-.03,.36)],lambda u,d,v,x=x:F(x+u,v,d),z0,z1,(0,1),nx=max(2,int((z1-z0)/1.2)))
stiff(BN,-HW,HW,ZF,ZU,[(-1.7,1.7,0,9),(DN[0]-1.2,DN[1]+2.6,-9,9),(-10.4,-7.6,-9,9),(-19.,-15.,-2,3),(15.,19.,-2,3)]); stiff(BM,-HW,-9.6,ZF,ZU,[(-19,-15,-2,3)]); stiff(BM,9.6,HW,ZF,ZU,[(DM[0]-1.,DM[1]+1.,-9,9),(15,19,-2,3)]); stiff(BR,-8.2,8.2,ZF,ZU,[(-1.7,1.7,0,9)])
for s in(1,-1):
    S_=WX(s*HW,-s); W('side',S_,YA,YM,WPZ,ZU,sc=SW_,mx=12.); T_=lambda u,v,d,s=s:(s*u,v,WPZ+d); [W('floor',T_,15.4,HW,a,b,sc=SW_) for a,b in zip(np.linspace(YA,YM,7),np.linspace(YA,YM,7)[1:])]; W('side',WX(s*15.4,-s),YA,YM,ZF,WPZ,sc=SW_,mx=12.); stiff(S_,YA,YM,WPZ,ZU,p=3.)
    x=sorted((s*13.4,s*15.4)); grating(x[0],x[1],-391.5,-339.6,WPZ,'y'); [guard([(s*13.45,p),(s*13.45,q)],WPZ,ends=(1,1)) for p,q in(((-391.4,-339.7),) if s<0 else ((-391.4,-363.5),(-361.3,-337.)))]; [bx('gfrm',min(s*13.45,s*15.4),max(s*13.45,s*15.4),y-.05,y+.05,WPZ-.5,WPZ-.27) for y in np.arange(-390,-340,6.)]; ladder((s*11.9,-337.95 if s<0 else -362.4),(s,0),1.5,ZF,WPZ,1.9,hand=(1,1)); grating(x[0],x[1],-339.6,-336.9,WPZ,'y'); SOLID.append((min(s*15.4,s*HW),max(s*15.4,s*HW),YA,YM,ZF,WPZ,(0,0,0,0)))
WX0,WX1,WY0,WY1=-13.,15.5,-357.5,-340.2
for a,b,c,d in((-HW,-9.96,YA,-392.94),(-7.94,HW,YA,-392.94),(-HW,HW,-392.94,WY0),(-HW,WX0,WY0,WY1),(WX1,HW,WY0,WY1),(-HW,HW,WY1,YM)): W('ceil',CEI(ZU),a,b,c,d,sc=SW_,mx=14.)
for y in np.arange(-393.,-329.,3.):
    for a,b in(((-HW,WX0),(WX1,HW)) if WY0-.1<y<WY1+.1 else ((-HW,HW),)): n=max(1,int((b-a)/3)); ext('frame',[(-.03,ZU),(.03,ZU),(.03,ZU-.30),(.16,ZU-.30),(.16,ZU-.25),(.03,ZU-.25)][::-1],lambda u,z,d,y=y:(d,y+u,z),a,b,(0,0),nx=n) if 0 else [bx('frame',p,q,y-.03,y+.03,ZU-.30,ZU) for p,q in zip(np.linspace(a,b,n+1),np.linspace(a,b,n+1)[1:])]
for F,a,b in((WX(WX0,1),WY0,WY1),(WX(WX1,-1),WY0,WY1),(WY(WY0,1),WX0,WX1)): W('wall',F,a,b,ZO,ZG,sc=SW_); ext('cast',R(ZU-.35 if F(0,0,0)[1]!=WY0 else ZU,ZO+.02,-.02,.04),lambda z,d,u,F=F:F(u,z,d),a,b,(1,1),nx=8); stiff(F,a+.5,b-.5,ZO,ZG)
W('ceil',CEI(ZG),WX0,WX1,WY0,WY1,sc=SW_); [bx('frame',p,q,y-.04,y+.04,ZG-.7,ZG) for y in(-355.,-352.,-349.,-346.,-343.) for p,q in zip(np.linspace(WX0,WX1,10),np.linspace(WX0,WX1,10)[1:])]
for x,y in((-13.6,-373.5),(-13.6,-347.8),(13.6,-373.5),(13.6,-347.8)): turn('side' if 0 else 'frame',[(.62,0),(.62,.06),(.36,.12),(.33,.2)]+[(.33,z) for z in np.linspace(1.5,10.5,7)]+[(.36,12.1),(.62,12.2),(.62,12.35)],(x,y,ZF),seg=16); SOLID.append((x-.36,x+.36,y-.36,y+.36,ZF,ZU,(0,0,0,0)))
# ---------------- propeller shafts
def plumb(r,h,oil=False):
    """plummer block, 4.2 ft long, for a shaft of radius r at height h over its seat"""
    A=[(-1.88,0),(1.88,0),(1.88,.22),(r+.36,.34),(r+.36,h-.05),(r+.5,h-.05),(r+.5,h+.1),(r+.30,h+.1)]; B=[((r+.30)*math.cos(t),h+(r+.30)*math.sin(t)) for t in np.linspace(.12,PI-.12,13)]; ext('cast',A+B+[(-(r+.30),h+.1),(-(r+.5),h+.1),(-(r+.5),h-.05),(-(r+.36),h-.05),(-(r+.36),.34),(-1.88,.22)],lambda x,z,d:(x,d,z),-1.75,1.75,nx=2); [turn('cast',[(r+.02,0),(r+.42,0),(r+.42,.12),(r+.3,.2),(r+.02,.2)],(0,q*1.75,h),(0,q,0),26) for q in(1,-1)]
    for y in(-.62,.62): pad('brass',rr(-.34,.34,y-.36,y+.36,.05),lambda u,v,d:(u,v,h+r+.28+d),0,.08,.02); pipe('brass',[(-.12,y,h+r+.36),(-.12,y,h+r+.46),(.12,y,h+r+.46),(.12,y,h+r+.36)],.018,5)
    [nut('nut',(s*(r+.42),y,h+.1),UPZ,.09,.10,False) for s in(1,-1) for y in(-1.4,-.5,.5,1.4)]; [nut('nut',(s*1.68,y,.22),UPZ,.09,.09,False) for s in(1,-1) for y in(-1.4,0,1.4)]
    if oil: pipe('copper',[(-2.02,1.15,.16),(-1.5,1.15,.9),(-(r+.34),1.15,h+.62),(-.42,1.15,h+r+.40),(-.16,.95,h+r+.33)],.035,6,bend=.12,nb=3); pipe('copper',[(-2.24,-1.15,.0),(-1.6,-1.15,.62),(-(r+.36),-1.15,h*.55)],.045,6,bend=.12,nb=3); turn('brass',[(0,-.09),(.06,-.07),(.06,.07),(0,.09)],(-1.56,1.15,.82),(0,0,1),8)
rep('pblc',lambda:plumb(.854,1.6,True),[(0,y,ZSC-1.6,0.) for y in(-382.,-366.4,-348.,-334.2)],False); rep('pblw',lambda:plumb(1.125,ZSW-WPZ),[(s*16.9,y,WPZ,0.) for s in(1,-1) for y in(-385.,-369.6,-354.1,-339.)],False)
def stool():
    h=ZSC-1.6-ZF; [ext('pflange',[(-3.15,0),(3.15,0),(3.15,.12),(2.12,h),(-2.12,h),(-3.15,.12)],lambda x,z,d:(x,d,z),y-.04,y+.04) for y in(-1.7,0,1.7)]; [ext('pflange',R(s*1.92-.04,s*1.92+.04,0,h-.1),lambda x,z,d:(x,d,z),-1.75,1.75) for s in(1,-1)]; pad('pflange',R(-2.15,2.15,-1.9,1.9),FL,h-.1,h,.02)
    for y,q in((-1.7,-1),(1.7,1)):
        for z in(1.35,3.75): F=lambda u,v,d,y=y,q=q:(u,y+q*(.041+d),v); pad('dark',ell(0,z,.40,.72,20),F,0,.004,0.); pipe('pflange',[F(u,v,.01) for u,v in ell(0,z,.42,.74,20)+ell(0,z,.42,.74,20)[:1]],.04,5,cap=False)
rep('stool',stool,[(0,y,ZF,0.) for y in(-382.,-366.4,-348.,-334.2)],False,[(-2.2,2.2,-1.8,1.8,0,5.4),(-1.4,1.4,-1.8,1.8,5.4,7.9)])
for x,z,r,R1,cp in((0,ZSC,.854,1.5,(-389.1,-356.3)),(16.9,ZSW,1.125,1.8,(-392.2,-361.5)),(-16.9,ZSW,1.125,1.8,(-392.2,-361.5))):
    y1=YR if x==0 else YM; pipe('steel',[(x,y,z) for y in np.linspace(YA,y1,24)],r,24,cap=False); [flange('steel',(x,y,z),AX_,r,R1,.24,10,.12,28) for y in cp]
    for y,q in((YA,1),(y1,-1)): turn('cast',[(r+.75,0),(r+.75,.12),(r+.36,.16),(r+.36,.5),(r+.5,.52),(r+.5,.66),(r+.03,.68)],(x,y,z),(0,q,0),28); ringof('nut',(x,y+q*.12,z),(0,q,0),r+.58,10,.08,.08,stud=False); ringof('nut',(x,y+q*.66,z),(0,q,0),r+.36,6,.07,.12,stud=False)
    fence((x,YA),(x,y1),z-r,z+r); x and SOLID.append((x-1.4,x+1.4,YA,YM,WPZ,z+r,(0,0,0,0)))
pipe('copper',[(-2.02,y,ZSC-1.44) for y in np.linspace(-395.6,-332.2,22)],.06,8); pipe('galv',[(-2.24,y,ZSC-1.60) for y in np.linspace(-395.6,-332.2,22)],.085,8)
# the walk beside the middle shaft, with a ladder at each end
ZW=ZSC-.89; grating(1.72,3.55,-391.4,-335.4,ZW,'y'); [bx('gfrm',1.0,3.55,y-.06,y+.06,ZW-.5,ZW-.27) for y in np.arange(-390.,-336.,5.2)]; [pipe('gfrm',[(3.4,y,ZW-.3),(3.4,y,ZF)],.06,8,cap=False) for y in np.arange(-390.,-336.,5.2) if not any(abs(y-q)<2.4 for q in(-382.,-366.4,-348.))]
guard([(3.5,-338.0),(3.5,-388.8)],ZW); guard([(1.75,-335.5),(3.5,-335.5)],ZW); guard([(3.5,-391.35),(1.75,-391.35)],ZW); ladder((6.9,-336.75),(-1,0),3.35,ZF,ZW,1.9); ladder((6.9,-390.1),(-1,0),3.35,ZF,ZW,1.9)
# ---------------- mains under the orlop, small pipes along the sides
for s in(1,-1):
    for x,z,r,y0,m in((14.7,6.68,.42,YA,'canv'),(12.4,6.22,.72,-384.,'canv')):
        pipe(m,[(s*x,y,z) for y in np.linspace(y0,YM,20)] if s<0 or x>13 else [(x,y,z) for y in np.linspace(y0,-340.5,16)]+[(x,-339.2,z),(9.55,-335.2,z),(9.55,YM,z)],r,16); [flange('cast',(s*x,y,z),AX_,r,r+.24,.08,10,.07,20) for y in(-379.,-363.6,-344.)]; [torus('gfrm',(s*x,y,z),AX_,r+.03,.03,20,4) for y in(-388.,-372.,-358.,-350.,-334.) if y>y0 and not(s>0 and x<13 and y>-340)]; [pipe('gfrm',[(s*x,y,z+r),(s*x,y,ZU)],.035,5,cap=False) for y in(-388.,-372.,-358.,-350.,-334.) if y>y0 and not(WY0<y<WY1 and x<13) and not(s>0 and x<13 and y>-340)]
    for z,r,m in((6.5,.30,'canv'),(5.55,.26,'canv'),(4.7,.17,'galv')): pipe(m,[(s*(HW-.72),y,z) for y in np.linspace(YA,YM,20)],r,12,cap=False); [flange('cast',(s*(HW-.72),y,z),AX_,r,r+.18,.06,8,.05,16) for y in(-384.,-364.5,-346.)]
def bundle(P,n=(3,2),p=.21):
    """main cables, 2 1/4 in thick, lead sheathed and braided, side by side along the points P"""
    P=[V(*q) for q in P]; d=unit(P[1]-P[0]); e,u=basis(d)
    if abs(e[2])>.5 and abs(d[2])<.5: e,u=u,e
    [pipe('lead',[q+e*(i-(n[0]-1)/2)*p+u*(j-(n[1]-1)/2)*p for q in P],.094,7,cap=False) for i in range(n[0]) for j in range(n[1])]
for s in(1,-1):
    for x in(3.0,4.7): bundle([(s*x,-340.75,z) for z in np.linspace(ZF,ZO-.1,7)],(4,2)); [bx('gfrm',s*x-.5,s*x+.5,-340.98,-340.52,z-.05,z+.05) for z in(-2.5,.5,3.5,6.4)]
# ---------------- fan trunk with the equaliser switches (Fig. 122)
TX0,TX1,TY0,TY1=-2.2,2.55,WY0+.06,-354.6; W('side',WY(TY1,1),TX0,TX1,6.4,ZG,sc=SW_); W('side',WX(TX0,-1),TY0,TY1,6.4,ZG,sc=SW_); W('side',WX(TX1,1),TY0,TY1,6.4,ZG,sc=SW_); W('dark',CEI(6.75),TX0,TX1,TY0,TY1,mx=9.); [pipe('gfrm',[(x,TY0,6.42),(x,TY1,6.42)],.02,4,cap=False) for x in np.arange(TX0+.2,TX1,.24)]; [pipe('gfrm',[(TX0,y,6.42),(TX1,y,6.42)],.02,4,cap=False) for y in np.arange(TY0+.2,TY1,.24)]; [bx('frame',*q,6.38,6.6) for q in((TX0-.06,TX1+.06,TY1,TY1+.06),(TX0-.06,TX0,TY0,TY1),(TX1,TX1+.06,TY0,TY1))]
F=lambda u,v,d:(-u,TY1+d,v); pad('blk',R(-3.0,2.8,11.75,13.35),F,.02,.62,.04); [ring('steel',F,R(-3.0+1.45*k+.08,-3.0+1.45*(k+1)-.08,11.83,13.27),[(0,.62),(0,.65),(.06,.65),(.06,.62)]) for k in range(4)]; [turn('brass',[(0,0),(.05,0),(.05,.08),(0,.1)],F(-3.0+1.45*(k+1)-.24,12.5,.62),(0,1,0),8) for k in range(4)]
[pipe('lead',[(3.0,TY1+.22+.0*k,12.05+.26*k),(12.3-.28*k,TY1+.22,12.05+.26*k),(12.3-.28*k,TY1+.22,ZO-.2)],.094,7,bend=.6,nb=4,cap=False) for k in range(5)]; [bx('gfrm',x-.04,x+.04,TY1+.02,TY1+.4,11.85,13.35) for x in(5.,8.)]; [pipe('gfrm',[(x,TY1+.2,13.3),(x,WY0,13.3)],.04,5,cap=False) for x in(5.,8.)]
# ---------------- switchboard gallery on the orlop deck
GX0,GX1,GY0,GY1=-22.7,25.6,WY1,-328.6; [W('galf',FLR(ZO),a,b,GY0,GY1,sc=SW_) for a,b in zip(np.linspace(GX0,GX1,5),np.linspace(GX0,GX1,5)[1:])]; W('ceil',CEI(ZG),GX0,GX1,GY0,GY1,sc=SW_,mx=13.); DG=(-335.4,-332.7,ZO,ZO+6.5); W('wall',WY(GY1,-1),GX0,GX1,ZO,ZG,sc=SW_,mx=13.); W('wall',WX(GX0,1),GY0,GY1,ZO,ZG,[DG],sc=SW_); W('wall',WX(GX1,-1),GY0,GY1,ZO,ZG,sc=SW_); W('wall',WY(GY0,1),GX0,WX0,ZO,ZG,sc=SW_); W('wall',WY(GY0,1),WX1,GX1,ZO,ZG,sc=SW_)
stiff(WY(GY1,-1),GX0,GX1,ZO,ZG); [bx('frame',p,q,y-.04,y+.04,ZG-.7,ZG) for y in(-337.,-334.,-331.) for p,q in zip(np.linspace(GX0,GX1,17),np.linspace(GX0,GX1,17)[1:])]; [ext('cast',[(0,0),(.40,0),(.40,.03),(0,.03)],lambda v,d,u,g=g:g(u,ZO+v,d),a,b,(1,1),nx=8) for g,a,b in((WY(GY1,-1),GX0,GX1),(WX(GX1,-1),GY0,GY1),(WY(GY0,1),GX0,WX0),(WY(GY0,1),WX1,GX1))]
bx('cast',WX0,WX1,WY1-.06,WY1,ZU-.4,ZO+.02); lining('frame',WX(GX0,1),*DG[:2],DG[2],DG[3],-.3,0,'lrt')
for a,b in((WX0+.1,-8.9),(-6.8,-5.62),(-2.05,2.05) if 0 else (-2.08,-1.98),(5.62,6.8),(8.9,WX1-.1)): b-a>.5 and guard([(a,WY1+.12),(b,WY1+.12)],ZO)
fence((-5.7,WY1+.15),(5.7,WY1+.15),ZO,ZO+3.2); [pipe('rail',[(a,WY1+.12,ZO+z),(b,WY1+.12,ZO+z)],r,6) for a,b in((-2.15,2.15),) for z,r in((3.0,.05),(1.55,.036))]; bx('rub',-6.2,6.2,-337.0,-335.2,ZO,ZO+.03)
def panel():
    """one of the 25 panels of the feeder switchboard (Fig. 126): two circuits, each with fuse handle, ammeter and cut-out"""
    F=lambda u,v,d:(u,-d,v); bx('slate',-.79,.79,0,.12,.36,2.28); bx('slate',-.79,.79,0,.12,2.34,5.95); [bx('steel',*q) for q in((-.8,.8,-.03,0,.34,.41),(-.8,.8,-.03,0,2.23,2.30),(-.8,-.73,-.03,0,.41,2.23),(.73,.8,-.03,0,.41,2.23))]; bx('blk',-.8,.8,.0,.3,0,.34)
    for x in(-.4,.4):
        if LO[0]: bx('porc',x-.09,x+.09,-.42,-.30,2.6,3.4); turn('blk',[(.25,0),(.25,.14),(0,.14)],(x,0,4.12),(0,-1,0),8); continue
        pipe('porc',[(x,-.10,2.62),(x,-.36,2.66),(x,-.40,2.98),(x,-.36,3.30),(x,-.10,3.34)],[.05,.09,.075,.09,.05],9,bend=0); [bx('copper',x-.05,x+.05,-.26,0,z-.09,z+.09) for z in(2.55,3.41)]; [nut('nut',(x,0,z),(0,-1,0),.05,.05,False) for z in(2.42,3.56)]
        turn('blk',[(.265,0),(.265,.15),(.235,.19),(.215,.18)],(x,0,4.12),(0,-1,0),20); face_(lambda u,v,d,x=x:F(x+u,4.12+v,.17+d),CIRC,2,.212); ball('blk',(x+.2,-.15,4.52),.075,n=7,m=9); pipe('steel',[(x+.2,-.15,4.52),(x+.05,-.12,4.75)],.015,5,cap=False)
        bx('blk',x-.17,x+.17,-.42,0,5.35,5.86); turn('copper',[(.13,0),(.13,.06),(.10,.07),(.10,.09),(.13,.10),(.13,.16),(.10,.17),(.10,.19),(.13,.20),(.13,.26)],(x,-.2,5.05),seg=12); bx('copper',x-.06,x+.06,-.24,0,4.80,4.92); bx('dark',x-.14,x+.14,-.30,-.02,4.94,5.03); pipe('brass',[(x-.15,-.36,5.12),(x+.15,-.36,5.12)],.022,6)
rep('panel',panel,[(-19.2+1.6*k,-333.35,ZO,0.) for k in range(25)],True); SOLID.append((-20.,20.,-333.8,-333.0,ZO,ZO+6.,(0,0,0,0)))
for x in np.arange(-20.,20.1,4.): bx('gfrm',x-.05,x+.05,-333.2,-332.95,ZO,ZO+6.1)
for z in(1.6,1.85,3.0,3.25): [bx('copper',p,q,-332.75,-332.66,ZO+z,ZO+z+.18) for p,q in zip(np.linspace(-19.8,19.8,14),np.linspace(-19.8,19.8,14)[1:])]
[turn('porc',[(0,0),(.09,0),(.06,.06),(.09,.12),(.06,.18),(0,.2)],(x,-332.95,ZO+z),(0,1,0),8) for x in np.arange(-18.,18.1,4.) for z in(1.7,3.1)]
def pillar():
    """switch pillar of one dynamo (Fig. 125); the electrician stands at +y and faces the machines"""
    P=[(0,.3),(2.62,.3),(2.62,1.05),(1.5,1.82),(1.5,3.55),(1.42,3.92),(1.16,4.17),(.5,4.25),(.16,4.10),(0,3.72)]; X=lambda y,z,d:(d,y,z); ext('blk',P,X,-.79,.79); bx('blk',-.72,.72,.1,2.45,0,.3); F=lambda u,v,d:(-u,1.5+d,v)
    for s in(1,-1): pipe('steel',[(s*.79,y,z) for y,z in P+P[:1]],.026,5,cap=False); pipe('steel',[(s*.79,.02,1.82),(s*.79,1.5,1.82)],.022,5,cap=False); [nut('nut',(s*.80,y,z),(s,0,0),.028,.02,False) for y,z in((.05,.36),(1.3,.36),(2.55,.36),(.05,1.2),(.05,2.7),(1.44,2.4),(1.44,3.2))]
    for u in(-.42,.42): pad('steel',rr(u-.24,u+.24,3.12,3.56,.05),F,0,.035,.012); (face_(lambda a,b,d,u=u:F(u+a,3.34+b,.04+d),[(-1.,.92),(-1.,-.92),(1.,-.92),(1.,.92)],4,.19) if u<0 else pad('opal',rr(u-.18,u+.18,3.18,3.50,.03),F,.035,.045,.0))
    pad('dark',R(-.66,.66,1.92,2.98),F,0,.006,0.); [bx('copper',x-.05,x+.05,1.5,1.62,2.0,2.8) for x in(-.45,-.22,0,.22,.45)]; [turn('steel',[(.10,0),(.10,.04),(.075,.05)],F(-.42,z,0),(0,1,0),14) for z in(2.94,3.06)] if 0 else None
    for k in range(5):
        x=-.58+.29*k; a=V(x,2.05,1.35); b=V(x,2.30,2.98); d=unit(b-a); pipe('steel',[a,b],.028,7); turn('steel',[(0,0),(.045,.02),(.055,.12),(.04,.30),(.05,.36),(0,.40)],b-d*.05,d,9); pipe('steel',[b-d*.55+V(0,.07,0),b+d*.05+V(0,.10,0)],.014,5); obx('steel',a+V(0,.0,.05),(V(1.,0,0),unit((0,1.12,-.77)),unit((0,.77,1.12))),(.07,.30,.05),.01); pipe('dark',[(x,1.74,1.72),(x,2.42,1.25)],.02,4,cap=False)
    sectorm((0,.75,4.27+.95),1,.60,0)
rep('pillar',pillar,[(x,WY1+.32,ZO,0.) for x in(-4.75,-3.05,3.05,4.75)],False,[(-.82,.82,0,2.7,0,4.3)])
for x in(-1.72,-.575,.575,1.72): sectorm((x,WY1+.95,ZO+5.35),1,.50,1)
pipe('steel',[(-2.05,WY1+.82,ZO+4.5),(2.05,WY1+.82,ZO+4.5)],.05,8); [turn('blk',[(0,0),(.34,0),(.34,.05),(.12,.14),(.065,.3),(.065,4.5),(0,4.5)],(x,WY1+.82,ZO),seg=12) for x in(-1.15,1.15)]; SOLID.append((-2.,2.,WY1+.4,WY1+1.4,ZO,ZO+6.,(0,0,0,0)))
KEEP.add(CID[0]); quad('mplate',[(.45,-333.36-.13,ZO+6.02),(-.45,-333.36-.13,ZO+6.02),(-.45,-333.36-.13,ZO+6.32),(.45,-333.36-.13,ZO+6.32)][::-1] if 0 else [(-.45,-333.49,ZO+6.02),(.45,-333.49,ZO+6.02),(.45,-333.49,ZO+6.32),(-.45,-333.49,ZO+6.32)],[(.5,0),(1,0),(1,1),(.5,1)]); bx('blk',-.5,.5,-333.48,-333.3,ZO+5.95,ZO+6.36)
for s in(1,-1):   # makers' plate on the lagging of each engine, on the inner side
    for y0,e in((YAF,1),(YFW,-1)): x=s*(SX-1.075); y=y0+e*9.35; q=[(x,y+s*.42,ZF+C+7.62),(x,y-s*.42,ZF+C+7.62),(x,y-s*.42,ZF+C+7.9),(x,y+s*.42,ZF+C+7.9)]; pad('brass',R(-.46,.46,-.18,.18),lambda u,v,d,x=x,y=y,s=s:(x-s*d,y+u,ZF+C+7.76+v),0,.012,0.); KEEP.add(CID[0]); quad('mplate',[(a-s*.014,b,c) for a,b,c in q],[(0,0),(.5,0),(.5,1),(0,1)])
def sig():
    """signal lamp box for the engineer below: four opal windows, one lit; no words, because none are recorded"""
    pad('blk',rr(-.95,.95,-.30,.30,.05),lambda u,v,d:(u,-d,v),-.30,.0,.03)
    for k in range(4): x=-.68+.455*k; pad('steel',rr(x-.20,x+.20,-.2,.2,.04),lambda u,v,d:(u,-d,v),0,.03,.01); pad('lit' if k==1 else 'opal',rr(x-.15,x+.15,-.15,.15,.03),lambda u,v,d:(u,-d,v),.03,.036,0.)
    [pipe('gfrm',[(x,.15,.28),(x,.15,.62)],.035,5,cap=False) for x in(-.6,.6)]
rep('sig',sig,[(s*6.65,-342.9+.0,ZP+3.9,0.) if 0 else (s*4.2,-340.62,6.95,0.) for s in(1,-1)]+[(s*6.4,-362.6,ZU-.62,0.) for s in(1,-1)],False)
# ---------------- doors
f=BM; [pad('cast',rr(*sorted((12.2+q*1.365,12.2+q*1.80)),.0,6.85,.03),f,0,.10,.03) for q in(1,-1)]; pad('cast',rr(12.2-1.8,12.2+1.8,6.4,6.85,.03),f,0,.10,.03); [nut('nut',f(12.2+q*1.6,z,.10),(0,-1,0),.06,.06,False) for q in(1,-1) for z in np.arange(.4,6.7,.7)]; portal(BM,DM[0],DM[1],6.1,'turbine',.3,'open')
grating(10.7,14.6,-331.5,YM-.02,0.,'y'); guard([(10.75,YM-.15),(10.75,-331.45),(11.2,-331.45)],0.); guard([(13.2,-331.45),(14.55,-331.45),(14.55,YM-.15)],0.); ladder((12.2,-335.7),(0,1),4.3,ZF,0.,1.95); [pipe('gfrm',[(x,-331.35,-.25),(x,-331.35,ZF)],.07,8,cap=False) for x in(10.85,14.4)]
dropdoor(BN,4.6,ZF+.3,90.,1,2.73,5.4,up=True); portal(BN,DN[0],DN[1],5.4,'tunnels',ZF+.3,'open'); portal(WX(GX0,1),DG[0],DG[1],6.5,'orlop',ZO)
# escape trunk up to F Deck (the crossed square of Fig. 122)
EX0,EX1,EY0,EY1=-9.9,-8.0,-395.1,-393.0; ZT_=23.4; DE=(-9.7,-8.2,ZF,ZF+6.); W('side',WY(EY1+.06,1),EX0-.06,EX1+.06,ZF,ZU,[DE],sc=SW_); W('side',WX(EX0-.06,-1),YA,EY1+.06,ZF,ZU,sc=SW_); W('side',WX(EX1+.06,1),YA,EY1+.06,ZF,ZU,sc=SW_); lining('cast',WY(EY1+.06,1),DE[0],DE[1],ZF,DE[3],-.06,0,'lrt')
W('side',WY(EY1,-1),EX0,EX1,ZF,ZT_,[DE],sc=SW_,mx=9.); W('side',WY(EY0,1),EX0,EX1,ZF,ZT_,sc=SW_,mx=9.); W('side',WX(EX0,1),EY0,EY1,ZF,ZT_,sc=SW_,mx=9.); W('side',WX(EX1,-1),EY0,EY1,ZF,ZT_,sc=SW_,mx=9.); vlad((-8.95,EY0+.42),ZF,ZT_,(0,1),1.4); PORTALS.append(dict(c=[-8.95,-394.05,23.5],u=[0.,-1.],n=[0,0,-1],w=1.9,h=2.1,to='deckF',k='well',id='fl_elec_fg')); lamp(-8.95,-393.5,ZU-.6,70,(1,.86,.67),.2); lamp(-8.95,-393.5,16.,70,(1,.86,.67),.2)
[SOLID.append((*q,ZF,ZU,(0,0,0,0))) for q in((EX0-.06,DE[0],EY1,EY1+.06),(DE[1],EX1+.06,EY1,EY1+.06),(EX0-.1,EX0,YA,EY1),(EX1,EX1+.1,YA,EY1))]
# ---------------- lamps
for s in(1,-1):
    for x,y in((4.55,-387.),(4.55,-373.6),(4.55,-361.6),(13.6,-389.),(13.6,-379.4),(13.6,-360.),(13.6,-341.4),(5.6,-337.2)): hang(s*x,y,ZU,205)
for x in(-7.,8.5): hang(x,-349.6,ZG-.05,560)
for x in(-17.,-9.,-1.,7.,15.,22.): hang(x,-336.6,ZG-.05,250)
for x in(-12.,0.,12.): hang(x,-330.4,ZG-.05,120)
nuts(); rep('stan',stanchion,STAN); rep('lampd',pendant,INST['lampd']); rep('wtleaf',p_leaf,INST['wtleaf']); GRP[0]='main'
claim('T',[(-HW-.2,YA-.2),(HW+.2,YA-.2),(HW+.2,YM+.2),(-HW-.2,YM+.2)]); claim('O',[(WX0-.1,WY0-.1),(WX1+.1,WY0-.1),(WX1+.1,WY1),(GX1+.1,WY1),(GX1+.1,GY1+.1),(GX0-.1,GY1+.1),(GX0-.1,WY1),(WX0-.1,WY1)])
E_=[(x,y,ZF+z) for x in(-13.,-4.5,4.5,13.) for y in(-388.,-372.,-360.,-338.) for z in(5.3,)]+[(s*6.6,y,ZP+5.) for s in(1,-1) for y in(-355.,-349.,-372.)]+[(s*14.4,y,WPZ+5.) for s in(1,-1) for y in(-380.,-355.)]+[(2.6,y,ZW+4.6) for y in(-380.,-350.)]+[(x,y,ZO+5.3) for x in(-20.,-10.,0.,10.,22.) for y in(-336.,)]+[(0,-331.,ZO+5.),(-8.95,-393.7,2.)]
VIEWS=dict(over=((-10.6,-338.6,ZO+5.4),(2.5,-366.,-3.5),80),flr=((3.9,-359.8,ZF+5.4),(9.6,-341.5,ZF+3.4),80),dyn=((4.4,-347.0,ZF+5.2),(8.9,-342.2,ZF+2.6),72),gal=((-13.5,-336.6,ZO+5.4),(9.,-334.6,ZO+3.2),78),pil=((-1.4,-334.6,ZO+5.4),(-4.6,-339.9,ZO+3.),70),plat=((-6.6,-346.2,ZP+5.4),(-8.6,-357.5,ZP+3.0),80),aft=((5.4,-370.5,ZF+5.4),(4.2,-396.,ZF+4.2),80),wing=((14.4,-343.,WPZ+5.4),(16.6,-385.,WPZ+2.),70),m=((8.4,-338.,ZF+5.4),(13.,-328.5,1.6),82))
if __name__=='__main__': finish('dynamo',E_,VIEWS,[(0,-362,ZF+6.),(0,-349,ZO+3.5),(0,-336.5,ZO+5.2)],None,sky=((0,0,0),0.),exposure=1.6,extra=dict(far=140,bg='#0c0b0a',climbs=[dict(id='fl_elec_fg',kind='ladder',to='deckF',p=[[-8.95,-391.9,ZF],[-8.95,-394.0,ZF+.2],[-8.95,-394.0,23.2],[-8.95,-394.05,23.5]])],drops=K['drop']))
