"""Squash racquet court, G and F Deck, after The Shipbuilder, June 1911 (p. 80, Fig. 89), the plates of F and G Deck, the one photograph of Olympic's court (Wikimedia Commons, "Olympic Squash Court") and the synopsis of Titanic: The Ship Magnificent, chapter 36.
X starboard, Y towards the bow, Z above G Deck, in ship feet. The court is 30 by 20 ft and 15 ft 4 in clear; behind its after wall runs the spectators' gallery on F Deck (z 8). The two stairs belong to the deck sections. Tools come from engine.py and _boilers.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _boilers import *
X0,X1,Y0,Y1,H=-9.95,10.05,118.0,148.0,15.33; ZF_=8.0; SILL=10.27; CUT=os.environ.get('SQCUT')
WH=(.79,.785,.745); GR=(.62,.62,.584)
mat('gwall',tex='sq_wall.jpg',nrm='sq_wall_n.png',ns=.28,rough=.82,lm=True,bakecol=GR,web=dict(k='paint')); mat('gpaint',GR,.7,web=dict(k='paint',cut=3.)); mat('lito',tex='sq_lito.jpg',nrm='sq_lito_n.png',ns=.5,rough=.80,lm=True,bakecol=(.185,.062,.034),web=dict(k='stone')); mat('lito2',(.085,.032,.020),.7,web=dict(k='paint',cut=3.))
mat('lino',tex='sf_lino.jpg',rough=.34,lm=True,bakecol=(.651,.606,.500),web=dict(k='stone')); mat('wwall',WH,.38,lm=True,web=dict(k='enamel')); mat('wpaint',WH,.38,web=dict(k='enamel',cut=3.3)); mat('line',(.74,.72,.64),.6,web=dict(k='paint',cut=3.)); mat('tin',(.026,.027,.029),.42,web=dict(k='paint',cut=3.)); mat('wire',(.15,.155,.16),.38,.6,web=dict(k='metal',cut=4.6)); mat('rod',(.11,.115,.12),.40,.5,web=dict(k='metal',cut=4.6))
mat('ash',tex='sq_ash.jpg',rough=.32,bakecol=(.52,.36,.18),web=dict(k='varnish',cut=9.)); mat('gut',(.70,.58,.36),.4,web=dict(k='enamel',cut=9.)); mat('grip',(.075,.036,.018),.75,web=dict(k='cloth',cut=9.)); mat('rubber',(.024,.022,.022),.65,web=dict(cut=9.)); mat('brass',(.66,.46,.20),.24,1.,web=dict(k='metal',cut=4.,env=1.9)); mat('nick',(.60,.60,.59),.20,1.,web=dict(k='metal',cut=4.,env=1.9)); mat('mah',tex='ff_mahog.jpg',rough=.24,bakecol=(.13,.03,.010),web=dict(k='varnish',cut=4.)); mat('pine',tex='sq_ash.jpg',rough=.5,bakecol=(.52,.36,.18),web=dict(k='wood',cut=4.)); mat('towel',(.76,.75,.70),.95,web=dict(k='cloth',cut=6.)); mat('card',(.50,.44,.32),.8,web=dict(cut=6.)); mat('bulb',(1.,.86,.64),.4,emit=7.,two=True); mat('glow',(.80,.90,1.),.5,emit=2.6); mat('dark',(.02,.02,.02),.8)
SC=(8.,8.)
def strip(m,F,u0,u1,v0,v1,d=0.): W(m,F,u0,u1,v0,v1,mx=1.1,d=d)
def cove(P,F,r=.13):
    """the floor turned up at the foot of the walls: F(u,v,d), from u=P[0] to P[1]"""
    n=max(2,int(abs(P[1]-P[0])/1.1)); a=[(r*(1-math.sin(t)),r*(1-math.cos(t))) for t in np.linspace(0,PI/2,5)]; G=[[F(u,z+.003,d+.003) for d,z in a] for u in np.linspace(P[0],P[1],n+1)]; o=V(*F(0,0,0)); gridto('lito2',G,[[(0,0)]*5]*(n+1),V(*F(0,1,1))-o)
# ---------------- the court
hx0,hx1,s0,s1=-.055,.155,127.6,127.81; F=FLR(0)
for a,b,k in((X0,hx0,0),(hx0,hx1,1),(hx1,X1,0)):
    for c,e,j in((Y0,s0,0),(s0,s1,1),(s1,Y1,0)): strip('line',F,a,b,c,e) if k or j else W('lito',F,a,b,c,e,sc=SC,mx=31.)
DY0,DY1,DH=118.62,120.95,6.25; SX0,SX1,SY0,SY1,ZT_=-2.9,2.5,132.9,135.5,36.0; VX,VS,VB,VF=WX(X0,1),WX(X1,-1),WY(Y0,1),WY(Y1,-1)
W('gwall',VX,Y0,Y1,0,H,[(DY0,DY1,0,DH)],sc=SC,mx=31.); CUT or W('gwall',VS,Y0,Y1,0,H,sc=SC,off=(.37,0),mx=31.); W('gwall',VB,X0,X1,0,SILL-.05,sc=SC,mx=31.)
W('gwall',VF,X0,X1,2.0,5.765,sc=SC,mx=31.); strip('tin',VF,X0,X1,5.765,5.935); W('gwall',VF,X0,X1,5.935,H,sc=SC,mx=31.); strip('tin',VF,X0,X1,0,1.94,.075); W('tin',lambda u,v,d:(u,Y1-.075*(1-v),1.94+.06*v+d),X0,X1,0,1.,mx=1.1)
[W('gwall',CEI(H),a,b,c,e,sc=SC,mx=31.) for a,b,c,e in((X0,X1,Y0,SY0),(X0,X1,SY1,Y1),(X0,SX0,SY0,SY1),(SX1,X1,SY0,SY1))]; cove((Y0,DY0),VX); cove((DY1,Y1),VX); CUT or cove((Y0,Y1),VS); cove((X0,X1),VB)
for S_,x in((VB,X0),(VB,X1),(VF,X0),(VF,X1)):   # cover strips up the corners, as on the photograph
    a,b=sorted((x,x+(.27 if x<0 else -.27))); z0=.13 if S_ is VB else 2.0; ext('gpaint',[(a,0),(b,0),(b,.018),(b-.03 if x<0 else b,.034),(a if x<0 else a+.03,.034),(a,.018)],lambda u,v,d,S_=S_:S_(u,d,v),z0,H if S_ is VF else SILL-.05,(1,1),nx=14)
# ---------------- light and air shaft up to the open deck
W('gwall',WX(SX0,1),SY0,SY1,H,ZT_,sc=SC); W('gwall',WX(SX1,-1),SY0,SY1,H,ZT_,sc=SC); W('gwall',WY(SY0,1),SX0,SX1,H,ZT_,sc=SC); W('gwall',WY(SY1,-1),SX0,SX1,H,ZT_,sc=SC); W('glow',CEI(ZT_-.35),SX0,SX1,SY0,SY1,mx=9.)
for x in np.linspace(SX0,SX1,5)[1:-1]: bx('gpaint',x-.05,x+.05,SY0,SY1,ZT_-.55,ZT_-.37)
bx('gpaint',SX0,SX1,(SY0+SY1)/2-.05,(SY0+SY1)/2+.05,ZT_-.54,ZT_-.38); lamp((SX0+SX1)/2,(SY0+SY1)/2,ZT_-.8,6500,(.80,.90,1.),5.0,'AREA',h=2.3,to=((SX0+SX1)/2,(SY0+SY1)/2,0))
# ---------------- the grille before the gallery
XG=1.5; ga,gb=Y0-.35,Y0;
ext('gpaint',[(ga-.04,SILL-.07),(gb+.03,SILL-.07),(gb+.03,SILL-.02),(gb+.01,SILL),(ga-.02,SILL),(ga-.04,SILL-.02)],lambda u,v,d:(d,u,v),X0,X1,(0,0),nx=20)
ZS_=np.linspace(SILL,H,7); ZR=[10.80,11.47,12.15,12.83,13.51,14.19,14.87]; P=[];f=[]
for x in np.arange(X0+.06,X1-.03,.1105):
    b=len(P); r=.0075; P+=[(x+r*c,Y0-.10+r*s,z) for z in ZS_ for c,s in((1,0),(0,1),(-1,0),(0,-1))]; f+=[(b+4*i+j,b+4*i+(j+1)%4,b+4*i+4+(j+1)%4,b+4*i+4+j) for i in range(6) for j in range(4)]
KEEP.add(CID[0]); add('wire',P,f,[[(0,0)]*4]*len(f))
for z in ZR: pipe('rod',[(x,Y0-.075,z) for x in np.linspace(X0,X1,25)],.021,6,cap=False)
for k in range(9): x=min(max(X0+2.5*k,X0+.05),X1-.05); ext('gpaint',rr(x-.075,x+.075,Y0-.16,Y0-.0,.02,1),lambda u,v,d:(u,v,d),SILL,H,(0,0),nx=6); [nut('rod',(x,Y0,z),(0,1,0),.03,.02,False) for z in ZR]
ext('gpaint',R(Y0-.14,Y0-.02,H-.09,H),lambda u,v,d:(d,u,v),X0,X1,(0,0),nx=20); W('wwall',WY(Y0-.13-.05,1),X0,XG-.15,SILL,H); W('gpaint',CEI(H),X0,X1,ga,Y0,mx=2.); fence((X0,Y0-.1),(X1,Y0-.1),SILL-.3,H)
# ---------------- white panelled walls of the gallery and the lobby, in the manner of the stairs beside them
def framed_(F,u0,u1,z0,z1,holes=(),bay=2.05,rail=(.62,.42)):
    """white wall with plain planted panels, skirting and a small cornice"""
    W('wwall',F,u0,u1,z0,z1,holes); L=u1-u0; S=[(u0,u1)]
    for a,b,c,e in holes: S=[t for p,q in S for t in((p,min(q,a)),(max(p,b),q)) if t[1]-t[0]>.05]
    for p,q in S:
        for a,b,h,t in((z0,z0+.40,.038,.0),(z1-.24,z1,.03,.0)): n=max(1,int(q-p)); ext('wpaint',[(a,0),(b,0),(b,.012),(b-.03,h),(a,h)] if a==z0 else [(a,0),(b,0),(b,.17),(b-.05,.17),(b-.09,.12),(b-.15,.05),(a,.03)],lambda u,v,d,F=F:F(d,u,v),p,q,(1,1),nx=n)
        n=max(1,round((q-p)/bay)); w=(q-p)/n
        for k in range(n):
            a,b=p+k*w+.17,p+(k+1)*w-.17
            if b-a>.35: ring('wpaint',F,R(a,b,z0+rail[0],z1-rail[1]),[(0,0),(.0,.022),(.03,.03),(.055,.018),(.07,0)])
def case(F,a,b,h,z0=0.,w=.30):
    """plain architrave round a door opening"""
    for P in(R(a-w,a,z0,z0+h+w),R(b,b+w,z0,z0+h+w),R(a,b,z0+h,z0+h+w)): pad('wpaint',P,F,0,.075,.02)
CG=H; YB=114.5; XS=16.45; XW=14.4; YL=128.25; YN=129.92; XP=10.3
W('lino',FLR(ZF_),1.35,XS,YB,ga,sc=(4,4)); W('lino',FLR(ZF_),XW,XS,ga,YL,sc=(4,4)); W('lino',FLR(ZF_),XP,XS,YL,YN,sc=(4,4)); W('wwall',CEI(CG),XG,XS,YB,ga); W('wwall',CEI(CG),XW,XS,ga,YL); W('wwall',CEI(CG),XP,XS,YL,YN)
framed_(WY(YB,1),XG,XS,ZF_,CG); framed_(WX(XS,-1),YB,YN,ZF_,CG); framed_(WY(ga,-1),X1+.1,XW,ZF_,CG); framed_(WX(XW,1),ga,YL,ZF_,CG); framed_(WY(YN,-1),XP,XS,ZF_,CG); framed_(WX(XP,1),YL,YN,ZF_,CG)
A,B=114.45+.05,117.65; W('wwall',WX(XG,1),YB,ga,ZF_+6.62,CG); lining('wpaint',WX(XG,1),YB,ga,ZF_,ZF_+6.62,-.15,0,'lrt'); W('wwall',WY(YL,1),XP,XW,ZF_,CG,[(10.85,13.95,ZF_,ZF_+6.62)]); case(WY(YL,1),10.85,13.95,6.62,ZF_,.26)
W('wpaint',WY(ga,-1),XG,X1+.1,ZF_,SILL-.07,mx=2.); [ring('wpaint',WY(ga,-1),R(a+.17,a+2.0-.17,ZF_+.55,SILL-.35),[(0,0),(.0,.022),(.03,.03),(.055,.018),(.07,0)]) for a in np.linspace(XG+.1,X1-1.95,4)]; n=9; ext('wpaint',[(ZF_,0),(ZF_+.40,0),(ZF_+.40,.012),(ZF_+.37,.038),(ZF_,.038)],lambda u,v,d:WY(ga,-1)(d,u,v),XG,X1+.1,(1,1),nx=n); W('gpaint',WX(X1,-1),ga-.0,Y0,SILL,H); ext('wpaint',R(X1-.02,X1+.12,SILL,H),lambda u,v,d:(u,ga-.02+d,v),0,.06,(1,1)); W('wwall',WX(XG-.15,1),ga,Y0-.18,SILL,H); W('wwall',WY(ga,1),XG-.15,XG,SILL,H)
portal(WX(1.35,1),114.45,117.65,6.62,'deckF',ZF_,'open'); portal(WY(YL,1),10.85,13.95,6.62,'deckF',ZF_,'open')
# ---------------- G Deck: lobby at the foot of the stair, the door of the court, the small room beyond
XA,XB,CL,YP=-14.85,-12.95,7.45,121.1; XI=X0-.4; F=WX(XI,-1)
W('lino',FLR(0),XA,XB,YB,118.2,sc=(4,4)); W('lino',FLR(0),XA,XI,118.2,YP,sc=(4,4)); W('wwall',CEI(CL),XA,XB,YB,118.2); W('wwall',CEI(CL),XA,XI,118.2,YP)
framed_(WX(XA,1),YB,YP,0,CL); framed_(WY(YB,1),XA,XB,0,CL,bay=1.9); framed_(WY(118.2,1),XB,XI,0,CL); W('wwall',WX(XB,-1),YB,118.2,0,CL,[(114.45,117.65,0,6.62)])
W('wwall',F,118.2,YP,0,CL,[(DY0,DY1,0,DH)]); lining('gpaint',VX,DY0,DY1,0,DH,-.4,0,'lrt'); W('lito',FLR(0),XI,X0,DY0,DY1,sc=SC); DX0,DX1=-13.5,-11.1; PF,PB=WY(YP,-1),WY(YP+.3,1); W('wwall',PF,XA,XI,0,CL,[(DX0,DX1,0,6.3)]); case(PF,DX0,DX1,6.3,0,.28); lining('wpaint',PF,DX0,DX1,0,6.3,-.3,0,'lrt'); W('lito',FLR(0),DX0,DX1,YP,YP+.3,sc=SC)
YE_=126.9; W('lito',FLR(0),XA,XI,YP+.3,YE_,sc=SC); W('wwall',CEI(CL),XA,XI,YP+.3,YE_); W('wwall',PB,XA,XI,0,CL,[(DX0,DX1,0,6.3)]); case(PB,DX0,DX1,6.3,0,.28); W('wwall',WX(XA,1),YP+.3,YE_,0,CL); W('wwall',WX(XI,-1),YP+.3,YE_,0,CL); W('wwall',WY(YE_,-1),XA,XI,0,CL); [ext('wpaint',[(0,0),(.40,0),(.40,.012),(.37,.038),(0,.038)],lambda u,v,d,g=g:g(d,u,v),p,q,(1,1),nx=5) for g,p,q in((WX(XA,1),YP+.3,YE_),(WX(XI,-1),YP+.3,YE_),(WY(YE_,-1),XA,XI))]
portal(WX(XB,-1),114.45,117.65,6.62,'deckG',0.,'open')
def leaf(court):
    """door leaf, hinge on the z axis, running along +x, +y is the side one pushes from"""
    w=2.31 if court else 2.38; h=DH-.03 if court else 6.27; m='gpaint' if court else 'wpaint'
    if LO[0]: return bx(m,0,w,-.06,.06,.02,h)
    A=lambda u,v,d:(u,.06+d,v); B=lambda u,v,d:(u,-.06-d,v)
    if court:   # flush towards the court, framed towards the lobby; ring in a sunk plate (Fig. 89), lock near the edge
        c=1.28; z=4.27; W(m,A,0,w,.02,h,[(c-.17,c+.17,z-.17,z+.17)],mx=2.4); W('nick',lambda u,v,d:(u,.045+d,v),c-.17,c+.17,z-.17,z+.17); lining('nick',A,c-.17,c+.17,z-.17,z+.17,-.015,0,'lrtb'); torus('nick',(c,.056,z-.03),(0,1,0),.085,.012,18,6); turn('nick',[(0,0),(.022,0),(.022,.016),(0,.02)],(c,.045,z+.06),(0,1,0),8); pad('nick',rr(2.05,2.19,3.24,3.48,.02),A,0,.006,.003); disc('dark',(2.12,.066,3.36),(0,1,0),.018,.002,8)
    else: W(m,A,0,w,.02,h,mx=2.4); [ring(m,A,R(.32,w-.32,a,b),[(0,0),(0,.02),(.03,.026),(.055,.016),(.07,0)]) for a,b in((.55,2.6),(3.05,h-.35))]
    W(m,B,0,w,.02,h,mx=2.4); [ring(m,B,R(.32,w-.32,a,b),[(0,0),(0,.02),(.03,.026),(.055,.016),(.07,0)]) for a,b in((.55,2.6),(3.05,h-.35))]; W(m,lambda u,v,d:(w+d,v,u),.02,h,-.06,.06,mx=2.4); W(m,lambda u,v,d:(-d,v,u),.02,h,-.06,.06,mx=2.4); W(m,lambda u,v,d:(u,v,h+d),0,w,-.06,.06,mx=2.4); W(m,lambda u,v,d:(u,v,.02-d),0,w,-.06,.06,mx=2.4)
    for S_,on in((B,1),(A,not court)):
        if on: pad('brass',rr(w-.23,w-.07,3.0,3.6,.03),S_,0,.012,.004); turn('brass',[(0,.0),(.035,0),(.03,.09),(.075,.12),(.085,.16),(.06,.2),(0,.21)],S_(w-.15,3.4,0),V(*S_(0,0,1))-V(*S_(0,0,0)),12); disc('dark',S_(w-.15,3.16,.011),V(*S_(0,0,1))-V(*S_(0,0,0)),.02,.002,8)
    [pipe('brass',[(-.02,-.075,z-.14),(-.02,-.075,z+.14)],.022,7) for z in(.7,3.1,5.6)]
for nm,c in(('cdoor',1),('sdoor',0)): GRP[0]='i_'+nm; leaf(c); GRP[0]='main'
swing('cdoor',X0-.075,DY1-.01,0,-90.,2.31,-1); swing('sdoor',DX1-.01,YP+.1,0,180.,2.38,-1)
# ---------------- racquets and balls
def racquet(T,lo=False):
    """squash racquet of the time: bent ash head, long slender handle, gut strings. T maps (across, through, along) in ft; the butt is at 0, the crown at 2.24"""
    c=1.885; a,b=.295,.345; E=[(a*math.sin(t),0,c-b*math.cos(t)*(1.0 if math.cos(t)<0 else 1.02)) for t in np.linspace(0,2*PI,33 if not lo else 11)]; pipe('ash',[T(*p) for p in E],.027,7 if not lo else 4,cap=False,sc=(1.,1.)); pipe('ash',[T(0,0,z) for z in np.linspace(.55,1.56,8 if not lo else 3)],[.036,.031,.029,.028,.028,.030,.036,.050] if not lo else .03,8,sc=(1.,1.)); pipe('grip',[T(0,0,z) for z in(0,.02,.30,.56)],[.044,.048,.045,.040],9)
    if lo: return
    for s in(1,-1): pipe('ash',[T(s*.03,0,1.47),T(s*.085,0,1.545),T(s*.16,0,1.60)],[.022,.024,.022],6,cap=False,sc=(1.,1.))
    for k in range(-7,8): x=k*.037; h=b*math.sqrt(max(0,1-(x/a)**2)); pipe('gut',[T(x,.004*(-1)**k,c-h),T(x,.004*(-1)**(k+1),c+h)],.0028,3,cap=False)
    for k in range(-8,9): z=k*.039; h=a*math.sqrt(max(0,1-(z/b)**2)); pipe('gut',[T(-h,.004*(-1)**k,c+z),T(h,.004*(-1)**(k+1),c+z)],.0028,3,cap=False)
def lean(x,y,az,tilt,z=.03):
    """standing on its butt, leaning by tilt degrees towards the wall behind it; az turns it"""
    t=math.radians(tilt); a=math.radians(az); return lambda u,v,w:V(x+math.cos(a)*u-math.sin(a)*(v*math.cos(t)-w*math.sin(t))*1.,y+math.sin(a)*u+math.cos(a)*(v*math.cos(t)-w*math.sin(t)),z+w*math.cos(t)+v*math.sin(t))
racquet(lean(-6.3,Y0+.62,0,12.6)); racquet(lean(-5.45,Y0+.55,-4,10.6)); [ball('rubber',p,.071,n=10,m=14) for p in((-7.05,Y0+.75,.074),(-6.72,Y0+1.15,.074),(-4.6,Y0+.45,.074))]
XW_=XA+.0; bd=lambda u,v,d:(XA+d,u,v); pad('pine',R(122.0,126.4,5.55,5.95),bd,0,.075,.015)
for k in range(5):
    y=122.45+k*.85; [pipe('pine',[(XA+.07,y+q,5.75),(XA+.30,y+q,5.80)],.028,7) for q in(-.115,.115)]; k<4 and racquet(lambda u,v,w,y=y:V(XA+.18+v,y+u,3.88+w))
pad('pine',R(XA+.35,XI-.3,1.42,1.52),lambda u,v,d:(u,YE_-1.35+d,v),0,1.25,.015); [ext('pine',[(YE_-1.25,0),(YE_-1.1,0),(YE_-1.1,1.1),(YE_-.35,1.1),(YE_-.35,0),(YE_-.2,0),(YE_-.2,1.42),(YE_-1.25,1.42)],lambda u,v,d,x=x:(x+d,u,v),-.05,.05) for x in(XA+.7,XI-.7)]
for i in range(2): pad('towel',rr(-12.0,-10.95,YE_-1.1+.02*i,YE_-.4-.02*i,.05),lambda u,v,d,i=i:(u,v,1.52+.085*i+d),.004,.082,.035)
bx('card',-13.9,-13.2,YE_-1.0,YE_-.5,1.522,1.60); [bx('card',*q) for q in((-13.9,-13.2,YE_-1.0,YE_-.985,1.60,1.74),(-13.9,-13.2,YE_-.515,YE_-.5,1.60,1.74),(-13.9,-13.885,YE_-.985,YE_-.515,1.60,1.74),(-13.215,-13.2,YE_-.985,YE_-.515,1.60,1.74))]; [ball('rubber',(-13.79+.155*i,YE_-.89+.155*j,1.673),.071,n=8,m=10) for i in range(4) for j in range(3) if (i,j)!=(3,0)]
[(turn('brass',[(0,0),(.07,0),(.07,.015),(0,.02)],(-13.9+k*.75,YE_-.0,5.6),(0,-1,0),12),pipe('brass',[(-13.9+k*.75,YE_-.02,5.6),(-13.9+k*.75,YE_-.2,5.55),(-13.9+k*.75,YE_-.24,5.72)],.014,6,bend=.05,nb=3),ball('brass',(-13.9+k*.75,YE_-.24,5.73),.028,n=5,m=7)) for k in range(4)]
# ---------------- lamps: round bulkhead lamps like the two behind the gallery on the photograph; those in the ceiling are a guess
def blamp(p,d,r=.44,e=0.,guard=False,m='brass',col=(1.,.86,.66)):
    p=V(*p); d=unit(V(*d)); turn(m,[(r*.86,0),(r*1.16,0),(r*1.16,.05),(r*1.02,.13),(r*.9,.14),(r*.86,.1)],p,d,28); turn('bulb',[(r*.88,.09),(r*.80,.21),(r*.55,.31),(r*.25,.355),(0,.365)][::-1],p,d,24)
    if guard:
        e1,e2=basis(d)
        for a in np.arange(3)*PI/3: g=e1*math.cos(a)+e2*math.sin(a); pipe('rod',[p+g*r*q+d*h for q,h in((1.08,.1),(1.0,.27),(.6,.43),(0,.47),(-.6,.43),(-1.0,.27),(-1.08,.1))],.014,5,cap=False)
        torus('rod',p+d*.345,d,r*.86,.013,22,5)
    e and lamp(*(p+d*.95),e,col,.3)
for x in(-5.2,5.3):
    for y in(124.4,142.6): blamp((x,y,H),(0,0,-1),.46,820,True,'gpaint',(1.,.90,.76))
blamp((3.0,YB,14.1),(0,1,0),.44,95); blamp((12.2,YB,14.0),(0,1,0),.44,80); blamp((XS,123.2,14.2),(-1,0,0),.36,55); blamp((12.4,YN,14.75),(0,-1,0),.3,40); blamp((-13.9,119.8,CL),(0,0,-1),.38,85); blamp((-12.6,124.3,CL),(0,0,-1),.38,90)
claim('G',[(X0-.2,Y0-.2),(X1+.2,Y0-.2),(X1+.2,Y1+.2),(X0-.2,Y1+.2)],[(XA-.15,YB),(XB,YB),(XB,118.),(XI+.2,118.),(XI+.2,YE_+.15),(XA-.15,YE_+.15)]); claim('F',[(X0-.2,Y0-.2),(X1+.2,Y0-.2),(X1+.2,Y1+.2),(X0-.2,Y1+.2)],[(1.35,YB),(XS+.1,YB),(XS+.1,YN+.05),(XP,YN+.05),(XP,YL),(XW,YL),(XW,ga),(1.35,ga)])
E_=[(x,y,z) for x in(-8,0,8) for y in(120.5,128,136,146) for z in(5.3,2.2)]+[(x,116,ZF_+5.3) for x in(2.4,6,10,14)]+[(15.4,y,ZF_+5.3) for y in(120,126,129)]+[(11.5,129.1,ZF_+5.3),(-13.9,116,5.3),(-12.5,119.6,5.3),(-12.6,124,5.3),(-13.9,125.4,3.)]
YP_=math.radians(180.68); PH=(.05,146.4,5.04); VIEWS=dict(ph=(PH,(PH[0]-10*math.sin(YP_),PH[1]+10*math.cos(YP_),PH[2]+10*math.tan(math.radians(.33))),51.8),front=((3.5,120.4,5.3),(-1.5,148,5.6),84),gal=((5.4,115.6,ZF_+5.3),(-3.5,143,3.2),84),gal2=((2.3,115.4,ZF_+5.3),(14,117.2,ZF_+4.4),84),pas=((15.6,115.5,ZF_+5.3),(15.0,129.9,ZF_+4.2),80),lob=((-14.2,115.2,5.3),(-11.2,121.0,4.4),86),room=((-11.6,122.3,5.3),(-14.4,126.6,3.4),88),rac=((-6.9,121.0,3.2),(-6.0,118,.9),52),up=((-6,128,5.3),(0,134.4,15.6),80),dw=((27.61,141.7,5.25),(27.61-10*math.sin(1.85),141.7+10*math.cos(1.85),5.25),54.2))
if __name__=='__main__': finish('squash',E_,VIEWS,[(0,133,6.),(6,116,ZF_+5.),(-12.6,120,5.)],None,sky=((.7,.8,.9),0.),res=3072,exposure=1.0,extra=dict(far=140,bg='#0c0b0a'))
