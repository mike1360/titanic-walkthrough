"""No. 3 hold with the bunker hatch over it (tank top, orlop, G Deck), No. 5 hatch between the refrigerated holds (orlop) and the chain locker (orlop to F Deck).
X starboard, Y towards the bow, Z above the model's tank top (-79), in ship feet. After the plates of F, G, orlop deck and tank top and The Shipbuilder, June 1911. Holds 1, 2 and 6 on the orlop deck belong to the deck sections; no doorway or open hatch leads to the lower holds 1 and 2."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _boilers import *
engine_mats(); K.update(drop=[],climbs=[],e=200)
mat('cast',(.305,.319,.291),.56,web=dict(k='paint',cut=2.6,env=.55)); mat('cover',(.340,.352,.322),.52,web=dict(k='paint',cut=3.,env=.6))
mat('hboard',tex='ho_hatch.jpg',rough=.8,lm=True,bakecol=(.25,.18,.115),web=dict(k='stone')); mat('ceilw',tex='ho_ceil.jpg',rough=.85,lm=True,bakecol=(.24,.175,.11),web=dict(k='stone')); mat('tg',tex='ho_tg.jpg',nrm='ho_tg_n.png',ns=.6,rough=.5,lm=True,bakecol=(.60,.58,.52),web=dict(k='stone')); mat('tgs',(.58,.56,.50),.5,web=dict(k='paint',cut=2.4))
mat('hund',tex='ho_hund.jpg',rough=.8,lm=True,bakecol=(.25,.18,.115),web=dict(k='stone')); mat('deal2',tex='ho_pine2.jpg',rough=.78,bakecol=(.31,.22,.135),web=dict(k='wood',cut=2.6)); mat('deal',tex='ho_pine.jpg',rough=.75,bakecol=(.38,.27,.165),web=dict(k='wood',cut=2.6)); mat('hoop',(.07,.06,.055),.6,.5,web=dict(k='iron',cut=3.)); mat('sack',(.30,.24,.155),.9,web=dict(k='cloth',cut=2.6)); mat('chain',(.150,.104,.076),.72,.25,web=dict(k='iron',cut=2.4))
ZO,ZOU,ZG,ZFD=8.,7.9,15.5,23.5; XP=4.35; YD,YT=118.15,162.5; HX0,HX1,HY0,HY1=-10.1,9.45,148.4,159.7; GX0,GX1,GY0,GY1=-10.1,10.1,147.9,159.8; FL=lambda u,v,d:(u,v,d); SW_=(4.,4.); UZ=V(0,0,1.); DH=6.62
def stiff(F,a,b,z0,z1,skip=(),p=2.5,h=.42):
    for x in np.arange(math.ceil(a/p)*p,b,p):
        if any(q0<x<q1 for q0,q1 in skip): continue
        ext('frame',[(-.03,0),(.03,0),(.03,h),(-.17,h),(-.17,h-.06),(-.03,h-.06)],lambda u,d,v,x=x:F(x+u,v,d),z0,z1,(0,1),nx=max(2,int((z1-z0)/1.2)))
def runs(a,b,l=3.5): n=max(1,int(abs(b-a)/l)); q=np.linspace(a,b,n+1); return list(zip(q,q[1:]))
RINGS=[]
def covers(x0,x1,y0,y1,z,hole=(),top=True,rows=3):
    """hatch boards 1 1/2 ft wide on portable steel beams; two boards are lifted out where a ladder stands"""
    L=(y1-y0)/rows
    for r in range(rows):
        ya,yb=y0+r*L,y0+(r+1)*L; S=[]; a=x0
        for h0,h1 in(hole if r==0 else ()): S.append((a,h0)); a=h1
        for a,b in S+[(a,x1)]:
            t=[(a/3,0),(b/3,0),(b/3,1),(a/3,1)]; quad('hund',[(a,yb,z-.22),(b,yb,z-.22),(b,ya,z-.22),(a,ya,z-.22)],[t[3],t[2],t[1],t[0]])
            if top: quad('hboard',[(a,ya,z),(b,ya,z),(b,yb,z),(a,yb,z)],t); SOLID.append((a,b,ya,yb,z-.22,z,(0,0,0,0))); RINGS.extend((x,y,z,0.) for x in np.arange(math.ceil(a/1.5-.01)*1.5+.75,b-.3,1.5) for y in(ya+.12*L,yb-.12*L))
        if r: [(bx('cast',p,q,ya-.04,ya+.04,z-.80,z-.225),bx('cast',p,q,ya-.28,ya+.28,z-.86,z-.80)) for p,q in runs(x0,x1,3.)]
    for h0,h1 in hole: bx('deal',h0-.04,h0,y0,y0+L,z-.2,z-.02); bx('deal',h1,h1+.04,y0,y0+L,z-.2,z-.02); bx('deal',h0,h1,y0+L,y0+L+.04,z-.2,z-.02)
def hring():
    if LO[0]: return bx('hoop',-.09,.09,-.02,.02,.004,.02)
    torus('hoop',(0,0,.022),UPZ,.10,.017,14,5); bx('hoop',-.02,.02,.08,.15,.004,.045)
def dleaf(h,z,d,w,ht=6.5,t=.055,m='cover'):
    """door leaf standing open: hinge h, direction d along the leaf"""
    d=unit((d[0],d[1],0)); n=V(-d[1],d[0],0); o=V(h[0],h[1],z+.06); A=(d,n,UZ); obx(m,o+d*(w/2)+UZ*(ht/2),A,(w/2,t,ht/2),.02)
    for q in(1,-1): [obx(m,o+d*(w/2)+n*(q*(t+.025))+UZ*zz,A,(w/2-.17,.025,.10),.01) for zz in(.35,ht/2,ht-.35)]; [obx(m,o+d*e+n*(q*(t+.025))+UZ*(ht/2),A,(.08,.025,ht/2-.05),.01) for e in(.12,w-.12)]
    [obx('steel',o+d*.10+UZ*zz,A,(.16,t+.07,.07),.01) for zz in(.9,ht/2+.5,ht-.9)]; [pipe('brass',[o+d*(w-.3)+n*(q*t)+UZ*3.2,o+d*(w-.3)+n*(q*(t+.16))+UZ*3.2,o+d*(w-.62)+n*(q*(t+.16))+UZ*3.2],.028,6,bend=.05,nb=2) for q in(1,-1)]
    e=o+d*w; SOLID.append((min(h[0],e[0])-t,max(h[0],e[0])+t,min(h[1],e[1])-t,max(h[1],e[1])+t,z,z+ht,(0,0,0,0)))
# ---------------- No. 3 hold on the tank top, either side of the firemen's passage
xs_=lambda y:38.4-7.2*(y-YD)/(YT-YD)
for s in(1,-1):
    X=lambda a,b,s=s:sorted((s*a,s*b)); hx_=10.1 if s<0 else 9.45
    for y0,y1 in((YD,133.),(133.,148.),(148.,YT)): [W('ceilw',FLR(0.),*X(a,b),y0,y1,sc=(4.,8.),mx=31.) for a,b in((XP,18.),(18.,38.6))]; W('ceil',CEI(ZOU),*X(hx_,38.6),y0,y1,sc=SW_,mx=31.)
    W('ceil',CEI(ZOU),*X(XP,hx_),YD,HY0-.05,sc=SW_,mx=31.); W('ceil',CEI(ZOU),*X(XP,hx_),HY1+.05,YT,sc=SW_,mx=31.); W('side',WX(s*XP,s),YD,YT,0,ZOU,sc=SW_,mx=31.); W('wall',WY(YD,1),*X(XP,38.6),0,ZOU,sc=SW_,mx=36.); W('wall',WY(YT,-1),*X(XP,31.4),0,ZOU,sc=SW_,mx=36.)
    L=math.hypot(7.2,YT-YD); ux,uy=-s*7.2/L,(YT-YD)/L; nx_,ny_=-s*uy,s*ux; SD=lambda u,v,d,s=s,ux=ux,uy=uy,nx_=nx_,ny_=ny_:(s*38.4+ux*u+nx_*d,YD+uy*u+ny_*d,v)
    for u0,u1 in zip((0,9.,18.,27.,36.),(9.,18.,27.,36.,L)): W('side',SD,u0,u1,0,ZOU,sc=SW_,mx=31.); [pad('deal',R(u0+.05,u1-.05,v-.25,v+.25),SD,.73,.90,.02) for v in(.85,1.9,2.95,4.,5.05,6.1)]
    stiff(SD,.4,L-.3,0,ZOU,p=3.,h=.72); [SOLID.append((*X(xs_(y+4.95)-.95,39.),y,y+4.95,0,ZOU,(0,0,0,0))) for y in np.arange(YD,YT-1,4.95)]
    dx=5.7 if s<0 else 7.2; stiff(WY(YD,1),*X(XP+.3,37.2),0,ZOU,[X(dx-1.9,dx+1.9)]); stiff(WY(YT,-1),*X(XP+.3,30.4),0,ZOU)
    for y in np.arange(120.,162.,3.): [bx('frame',*sorted((s*p,s*q)),y-.03,y+.03,7.6,ZOU) for p,q in runs(hx_+.06 if HY0<y<HY1 else XP,xs_(y),4.)]
    for x in(14.,26.):
        for p,q in runs(YD,YT,4.): bx('frame',s*x-.035,s*x+.035,p,q,7.15,ZOU); bx('frame',s*x-.3,s*x+.3,p,q,7.10,7.15)
        for y in(124.,136.,148.,160.): turn('frame',[(.52,0),(.52,.06),(.29,.12),(.26,.2)]+[(.26,z) for z in np.linspace(1.2,6.4,5)]+[(.29,6.85),(.48,6.95),(.48,7.10)],(s*x,y,0),seg=16); SOLID.append((s*x-.3,s*x+.3,y-.3,y+.3,0,7.1,(0,0,0,0)))
    F=WY(YD,1); c=s*dx; pad('cast',rr(c-1.5,c+1.5,.15,6.35,.1),F,0,.10,.03); pad('cover',rr(c-1.2,c+1.2,.45,6.05,.12),F,.10,.22,.04); [pad('cover',R(c-1.05,c+1.05,z-.09,z+.09),F,.22,.34,.02) for z in(1.6,3.25,4.9)]; [pad('steel',R(c+1.05,c+1.45,z-.13,z+.13),F,.10,.32,.02) for z in(1.2,5.3)]   # shut watertight door to boiler room 6
    for u,v in((-1.28,1.2),(-1.28,3.25),(-1.28,5.3),(0,.36),(0,6.14)): turn('steel',[(0,0),(.09,0),(.09,.14),(.05,.2),(0,.2)],F(c+u,v,.10),(0,1,0),10); pad('steel',R(c+u-.05,c+u+.28,v-.05,v+.05) if u else R(c-.05,c+.05,min(v,v+(.28 if v<1 else -.28)),max(v,v+(.28 if v<1 else -.28))),F,.24,.30,.01)
    for p,q in runs(HY0,HY1,4.): bx('cast',*sorted((s*hx_,s*(hx_+.06))),p,q,7.25,ZO-.02)
    for y,k in((HY0,-1),(HY1,1)): [bx('cast',*sorted((s*p,s*q)),*sorted((y,y+k*.06)),7.25,ZO-.02) for p,q in runs(XP,hx_,4.)]
# ---------------- the bunker hatch: orlop and G Deck
covers(HX0,HX1,HY0,HY1,ZO,((-9.,-6.),(6.,9.))); covers(GX0,GX1,GY0,GY1,ZG,((-1.5,1.5),)); covers(GX0,GX1,GY0,GY1,ZFD+.07,(),False)
DO1,DG1,DG2,DS=(152.6,155.8,ZO,ZO+DH),(153.,156.2,ZG,ZG+DH),(151.9,155.1,ZG,ZG+DH),(4.475,6.925,ZO,ZO+DH); ZT1,ZT2=ZG-.2,ZFD-.13
for F,a,b,h,z0,z1,D in((WY(HY0,1),HX0,HX1,None,ZO,ZT1,.3),(WY(HY1,-1),HX0,HX1,DS,ZO,ZT1,.3),(WX(HX0,1),HY0,HY1,DO1,ZO,ZT1,.35),(WX(HX1,-1),HY0,HY1,DO1,ZO,ZT1,.40),(WY(GY0,1),GX0,GX1,None,ZG,ZT2,.3),(WY(GY1,-1),GX0,GX1,None,ZG,ZT2,.3),(WX(GX0,1),GY0,GY1,DG1,ZG,ZT2,.4),(WX(GX1,-1),GY0,GY1,DG2,ZG,ZT2,.4)):
    W('wall',F,a,b,z0,z1,[h] if h else [],sc=SW_,mx=31.); stiff(F,a+.4,b-.3,z0,z1,[(h[0]-.4,h[1]+.4)] if h else [])
    if h: lining('frame',F,*h,-D,0,'lrt'); P=[F(h[0],z0,-D),F(h[1],z0,.0)]; bx('cast',min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P),z0-.06,z0)
portal(WX(-10.45,1),152.6,155.8,DH,'orlop',ZO,'open'); portal(WX(9.85,-1),152.6,155.8,DH,'orlop',ZO,'open'); portal(WY(160.,-1),4.475,6.925,DH,'orlop',ZO,'open'); portal(WX(-10.5,1),153.,156.2,DH,'deckG',ZG,'open'); portal(WX(10.5,-1),151.9,155.1,DH,'deckG',ZG,'open')
for h,z,d in(((-10.04,152.56),ZO,(1,0)),((-10.04,155.84),ZO,(.985,.17)),((9.39,152.56),ZO,(-1,0)),((9.39,155.84),ZO,(-.985,.17))): dleaf(h,z,d,1.56)
dleaf((6.98,159.6),ZO,(.17,-.985),2.4,t=.11); [obx('steel',V(6.98,159.6,ZO+z)+unit((.17,-.985,0))*1.2+V(-.985,-.17,0)*.17,(unit((.17,-.985,0)),unit((-.985,-.17,0)),UZ),(1.1,.03,.12),.01) for z in(1.9,4.6)]
for x,a,b in((-7.5,0.,11.),(7.5,0.,11.)): vlad((x,HY0+.42),a,b,(0,1),1.4)
vlad((0.,HY0+.42),ZO,18.6,(0,1),1.4)
guard([(-9.06,148.5),(-9.06,152.24),(-5.94,152.24)],ZO); guard([(9.06,148.5),(9.06,152.24),(5.94,152.24)],ZO); guard([(1.56,148.),(1.56,151.94),(-1.56,151.94)],ZG)
for x,y0,y1,z in((-5.94,148.5,152.24,ZO),(5.94,148.5,152.24,ZO),(-1.56,148.,151.94,ZG)): fence((x,y0),(x,y1),z,z+3.2); pipe('hoop',[(x,y0+(y1-y0)*t,z+3.05-.5*math.sin(PI*t)) for t in np.linspace(0,1,11)],.028,6)
# ---------------- cargo: plain cases, casks and bales, no marks (what lay in this hold is not known)
def TF(x,y,z,a): c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); return lambda u,v,d:(x+c*u-q*v,y+q*u+c*v,z+d)
rg=np.random.default_rng(3); jt=lambda k:float(rg.uniform(-k,k))
def case_(x,y,z,a,w,l,h,sides='xXyYt'):
    """a packing case of single boards with battens; sides that touch another case are left out"""
    T=TF(x,y,z,a); m=lambda:('deal','deal','deal2')[int(rg.integers(3))]; n=round(h/.55); d=(h-.055)/n
    FS=dict(X=(lambda u,v,q:T(w/2-.105+q,u,v),l,.32),x=(lambda u,v,q:T(-w/2+.105-q,u,v),l,.32),Y=(lambda u,v,q:T(u,l/2-.105+q,v),w,.25),y=(lambda u,v,q:T(u,-l/2+.105-q,v),w,.25))
    for k in sides.replace('t',''):
        F,L,e=FS[k]; [pad(m(),R(-L/2+.055,L/2-.055,i*d,(i+1)*d),F,0,.05,.014) for i in range(n)]; [pad('deal2',R(q*(L/2-e)-.17,q*(L/2-e)+.17,0,h-.02),F,.05,.105,.012) for q in(1,-1)]
    if 't' in sides: F=lambda u,v,q:T(u,v,h-.105+q); n=round(l/.6); d=(l-.11)/n; [pad(m(),R(-w/2+.055,w/2-.055,-l/2+.055+i*d,-l/2+.055+(i+1)*d),F,0,.05,.014) for i in range(n)]; [pad('deal2',R(-w/2+.02,w/2-.02,q*(l/2-.32)-.17,q*(l/2-.32)+.17),F,.05,.105,.012) for q in(1,-1)]
def stack(x0,y0,w,l,h,cells):
    C=set(cells)
    for i,j,k in sorted(C): case_(x0+(w+.008)*i,y0+(l+.008)*j,h*k,0,w,l,h,''.join(c for c,q in(('X',(i+1,j,k)),('x',(i-1,j,k)),('Y',(i,j+1,k)),('y',(i,j-1,k)),('t',(i,j,k+1))) if q not in C))
def cask(x,y):
    turn('deal',[(0,.08),(.71,.08),(.73,0),(.78,0),(.88,.7),(.94,1.45),(.88,2.2),(.78,2.9),(.73,2.9),(.71,2.8),(0,2.8)],(x,y,0),UPZ,18); [turn('hoop',[(r,z),(r+.022,z+.01),(r+.022+k,z+.13),(r+k,z+.14)],(x,y,0),UPZ,18) for r,z,k in((.785,.05,.018),(.875,.66,.012),(.875,2.10,-.012),(.80,2.70,-.018))]
def bale(x,y,z,a):
    T=TF(x,y,z,a); c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); pad('sack',rr(-1.6,1.6,-1.1,1.1,.25),T,0,1.7,.2); [obx('hoop',V(*T(e,0,.916)),(V(c,q,0),V(-q,c,0),UZ),(.03,1.112,.796),.002) for e in(-.9,0,.9)]
stack(-33.9,122.,2.2,3.,2.2,[(i,j,k) for i in range(6) for j in range(4) for k in range(3) if (i,j,k) not in((5,3,2),(4,3,2),(5,2,2),(5,0,2))]); stack(-32.4,135.7,2.2,2.2,1.8,[(i,j,k) for i in range(4) for j in range(3) for k in range(2+(i<2)) if (i,j,k)!=(3,2,1)])
case_(-18.6,125.,0,0,3.4,6.2,3.2); case_(-18.4,133.4,0,2.,3.4,6.2,3.2); [bale(-28.6+3.3*i+(1.5 if k else 0),151.4+2.3*j,1.72*k,jt(2.)) for k in range(2) for i in range(3-k) for j in range(2)]
SOLID.extend(b+((0,0,0,0),) for b in((-35.05,-21.7,120.45,132.6,0,6.6),(-33.55,-24.6,134.55,141.3,0,3.6),(-33.55,-29.,134.55,141.3,3.6,5.4),(-20.35,-16.85,121.85,128.15,0,3.2),(-20.3,-16.5,130.2,136.6,0,3.2),(-30.4,-20.2,150.1,155.,0,1.75),(-28.9,-22.,150.1,155.,1.75,3.5)))
[(cask(x,y),SOLID.append((x-.9,x+.9,y-.9,y+.9,0,2.9,(0,0,0,0)))) for x in(-31.6,-29.6,-27.6,-25.6) for y in(144.4,146.35)]
[bx('deal',24.+.62*(k%5),24.55+.62*(k%5),150.+jt(.2),159.+jt(.2),.0+.12*(k//5),.10+.12*(k//5)) for k in range(14)]; [torus('sack',(17.5,156.5,.12+.17*k),UPZ,.95-.02*k,.10,26,7) for k in range(4)]; SOLID.append((23.9,27.2,149.7,159.3,0,.4,(0,0,0,0)))
# ---------------- No. 5 hatch between the refrigerated holds
QX0,QX1,QY0,QY1=-7.2,10.1,-436.3,-423.3; DQ=(-432.9,-429.7,ZO,ZO+DH)
W('ceilw',FLR(ZO),QX0,QX1,QY0,QY1,sc=(4.,8.),mx=31.); covers(QX0-.1,QX1+.1,QY0-.1,QY1+.1,ZG,(),False)
for F,a,b,h,D in((WY(QY0,1),QX0,QX1,None,0),(WY(QY1,-1),QX0,QX1,None,0),(WX(QX0,1),QY0,QY1,DQ,1.5),(WX(QX1,-1),QY0,QY1,DQ,2.05)):
    W('tg',F,a,b,ZO,ZT1,[h] if h else [],sc=(4.,4.),mx=31.); pad('tgs',R(a,h[0]-.02 if h else b,ZO,ZO+.7),F,0,.08,.02); h and pad('tgs',R(h[1]+.02,b,ZO,ZO+.7),F,0,.08,.02)
    if h: lining('tgs',F,*h,-D,0,'lrt'); P=[F(h[0],ZO,-D),F(h[1],ZO,0.)]; bx('deal',min(p[0] for p in P),max(p[0] for p in P),h[0],h[1],ZO-.06,ZO)
portal(WX(-8.7,1),DQ[0],DQ[1],DH,'orlop',ZO,'open'); portal(WX(12.15,-1),DQ[0],DQ[1],DH,'orlop',ZO,'open'); dleaf((-7.1,-433.25),ZO,(.985,-.17),3.12,t=.26,m='tgs'); dleaf((10.0,-433.25),ZO,(-.985,-.17),3.12,t=.26,m='tgs')
# ---------------- chain locker: two bins under one platform
KY0,KY1,KX=267.45,279.,-.6; ZKT=31.85
hw=lambda y,z:float(np.interp(z,[8.,15.5,23.5,31.85],[8.05,9.95,10.95,12.2])+(np.interp(z,[8.,15.5,23.5,31.85],[5.65,7.4,8.,9.2])-np.interp(z,[8.,15.5,23.5,31.85],[8.05,9.95,10.95,12.2]))*(y-KY0)/(KY1-KY0)); ZK=[8.,11.7,15.5,19.5,23.5,27.7,ZKT]; YK=[KY0,270.,273.,276.,KY1]; DK=(1.175,3.625,ZFD,ZFD+DH)
for s in(1,-1):
    for y0,y1 in zip(YK,YK[1:]):
        for z0,z1 in zip(ZK,ZK[1:]): q=[(KX+s*hw(y0,z0),y0,z0),(KX+s*hw(y1,z0),y1,z0),(KX+s*hw(y1,z1),y1,z1),(KX+s*hw(y0,z1),y0,z1)]; t=[(y0/4,z0/4),(y1/4,z0/4),(y1/4,z1/4),(y0/4,z1/4)]; quad('side',q if s<0 else q[::-1],t if s<0 else t[::-1])
    for y in(270.,273.,276.):
        zs=np.linspace(8.,ZKT,21); U=[[(0,0)]*21]*2; [gridto('frame',[[(KX+s*hw(y,z),y+k*.03,z) for z in zs],[(KX+s*(hw(y,z)-.5),y+k*.03,z) for z in zs]],U,(0,k,0)) for k in(1,-1)]; gridto('frame',[[(KX+s*(hw(y,z)-.5),y-.1,z) for z in zs],[(KX+s*(hw(y,z)-.5),y+.1,z) for z in zs]],U,(-s,0,0))
    a,b=sorted((KX+s*(hw(KY1,25.)-.1),KX+s*14.)); SOLID.append((a,b,275.8,KY1,ZFD-1.,ZKT,(0,0,0,0)))
W('wall',WY(KY0,1),-13.,11.8,8.,ZKT,sc=SW_,mx=31.); W('wall',WY(KY1,-1),-10.,8.8,8.,ZKT,[DK],sc=SW_,mx=31.); lining('frame',WY(KY1,-1),*DK,-.42,0,'lrt'); bx('cast',DK[0],DK[1],KY1,279.42,ZFD-.06,ZFD); portal(WY(279.42,-1),DK[0],DK[1],DH,'deckF',ZFD,'open'); W('ceil',CEI(ZKT),-13.,11.8,KY0,KY1,sc=SW_,mx=31.); stiff(WY(KY0,1),-12.,11.,8.,ZKT); stiff(WY(KY1,-1),-8.,7.2,8.,ZKT,[(.7,4.1)])
for k in(1,-1): W('side',WX(KX+k*.04,k),KY0,KY1,8.,22.4,sc=SW_,mx=31.)
[bx('frame',KX-.14,KX+.14,p,q,22.4,22.5) for p,q in runs(KY0,KY1,3.)]; W('side',FLR(8.),-9.,8.,KY0,KY1,sc=SW_,mx=31.)
grating(-8.9,7.7,275.9,278.97,ZFD,'x'); guard([(-8.6,275.96),(7.4,275.96)],ZFD); [bx('gfrm',x-.06,x+.06,275.95,278.95,ZFD-.55,ZFD-.27) for x in(-7.5,-4.,-.6,2.8,6.2)]
def link(ax,wx,o=(0,0,0)):
    """stud link of the 3 3/8 in cable: 20 1/4 in long, 12 in wide"""
    ax,wx,o=V(*ax),unit(wx),V(*o); P=[o+ax*(.34+.365*math.cos(t))+wx*(.365*math.sin(t)) for t in np.linspace(-PI/2,PI/2,7)]+[o+ax*(-.34+.365*math.cos(t))+wx*(.365*math.sin(t)) for t in np.linspace(PI/2,1.5*PI,7)]; pipe('chain',P+P[:1],.14,4 if LO[0] else 6,cap=False); LO[0] or pipe('chain',[o+wx*-.28,o+wx*.28],.085,5,cap=False)
LK={'lka':[],'lkb':[],'lkc':[]}
for s in(1,-1):
    H=lambda x,y,s=s:15.0-.035*(x-KX-s*3.8)**2-.05*(y-271.8)**2+.22*math.sin(2.1*x+1.3*y)+.16*math.sin(3.1*y-1.7*x); gx=[KX+s*(.04+.70*i) for i in range(15)]; gy=np.linspace(KY0,KY1,17); gridto('chain',[[(x,y,H(x,y)-.10) for y in gy] for x in gx],[[(0,0)]*17]*15,(0,0,1))
    for i in range(12):
        for j in range(12):
            x=KX+s*(.62+.76*i+jt(.18)); y=KY0+.55+.92*j+jt(.2)
            if abs(x-KX)>hw(y,13.5)-.75 or y>KY1-.5: continue
            LK[('lka','lkb','lka','lkc','lkb')[int(rg.integers(5))]].append((x,y,H(x,y)+.06,float(rg.uniform(0,360))))
    x=KX+s*4.0; turn('cast',[(.58,0),(.58,-2.9),(.78,-3.27),(.84,-3.25),(.66,-2.9),(.66,-1.5),(.66,0)],(x,271.6,ZKT),UPZ,24); turn('cast',[(.66,-.16),(1.05,-.12),(1.05,0)],(x,271.6,ZKT),UPZ,24); [link((0,0,1),(1-k%2,k%2,0),(x,271.6,z)) for k,z in enumerate(np.arange(31.2,15.0,-1.13))]
rep('lka',lambda:link((1,0,0),(0,1,0)),LK['lka']); rep('lkb',lambda:link((.97,0,.24),(0,.9,.42)),LK['lkb']); rep('lkc',lambda:link((.94,0,.34),(0,.42,.9)),LK['lkc']); rep('hring',hring,RINGS)
# ---------------- lamps
for s in(1,-1):
    for x,y in((9.,126.),(9.,140.),(20.,121.5),(20.,130.),(20.,142.),(20.,154.),(30.,137.),(7.2,157.6)): hang(s*x,y,ZOU if y<150 or x>10 else 7.7,215)
hang(0.,157.9,ZT1,420); hang(0.,157.9,ZT2,420); hang(1.4,-425.6,ZT1,380); hang(1.4,-434.6,ZT1,240); hang(KX,277.4,ZKT,520); hang(KX,270.,ZKT,380); [hang(KX+s*4.6,277.8,ZFD-.3,230) for s in(1,-1)]
rep('stan',stanchion,STAN); rep('lampd',pendant,INST['lampd']); GRP[0]='main'
claim('T',[(-38.5,118.05),(-XP,118.05),(-XP,162.6),(-31.3,162.6)],[(XP,118.05),(38.5,118.05),(31.3,162.6),(XP,162.6)]); claim('O',[(-10.15,148.3),(9.5,148.3),(9.5,159.8),(-10.15,159.8)],[(-7.3,-436.4),(10.2,-436.4),(10.2,-423.2),(-7.3,-423.2)],[(-8.8,267.3),(7.6,267.3),(5.2,279.1),(-6.4,279.1)]); claim('G',[(-10.2,147.8),(10.2,147.8),(10.2,159.9),(-10.2,159.9)],[(-10.6,267.3),(9.4,267.3),(6.9,279.1),(-8.1,279.1)]); claim('F',[(-11.6,267.3),(10.4,267.3),(7.5,279.1),(-8.7,279.1)])
E_=[(s*x,y,5.3) for s in(1,-1) for x in(7.,13.,20.) for y in(122.,136.,144.,156.)]+[(s*29.,y,5.3) for s in(1,) for y in(125.,140.,155.)]+[(x,y,ZO+5.3) for x in(-7.5,-3.,3.,7.) for y in(154.,158.)]+[(x,y,ZG+5.3) for x in(-7.,-3.,3.,7.) for y in(150.,157.)]+[(x,y,ZO+5.3) for x in(-4.,1.,7.) for y in(-425.5,-430.,-435.)]+[(x,277.6,ZFD+5.3) for x in(-6.,-2.,2.4,5.)]
VIEWS=dict(tp=((-8.,121.,5.4),(-27.,139.,2.4),80),ts=((8.,121.,5.4),(25.,150.,3.),80),cg=((-19.6,139.6,5.4),(-29.,147.5,1.6),80),th=((-16.,144.,5.4),(-6.6,150.4,6.6),80),sd=((19.,151.,5.4),(33.,130.,3.2),80),o1=((3.5,158.4,ZO+5.4),(-8.,150.5,ZO+1.6),85),o2=((-7.6,157.6,ZO+5.4),(7.,156.6,ZO+3.),85),g1=((7.,158.6,ZG+5.4),(-8.,151.,ZG+1.6),85),q5=((7.4,-424.8,ZO+5.4),(-6.6,-433.,ZO+2.6),85),ch=((2.4,278.,ZFD+5.4),(-2.2,271.8,15.),85),ch2=((-6.6,277.6,ZFD+5.4),(3.4,271.4,20.5),85))
if __name__=='__main__': finish('holds',E_,VIEWS,[(12,138,4.),(0,155,ZO+4.),(1.4,-430,ZO+4.),(-.6,274,26.)],None,sky=((0,0,0),0.),exposure=1.6,extra=dict(far=140,bg='#0b0a09'))
