"""A Deck promenade, port and starboard, from the bridge front to the after end of the house. Ship frame (x to starboard, y to the bow, feet), z = 0 at A Deck.
Forward half: Titanic's steel screen of 1912 with 42 lowering windows a side. After half: open over the bulwark, with pillars.
Sources and guesses: research/rooms/prom.md. Joins boatdeck.py at y 113.4, y -360 (outside x 32), x +-32 and y -375.6."""
import sys,os,json; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from _prom import *
ED=json.load(open('plans/edits/A.json')); YF,YA1,YA2,XA=113.4,-360.,-374.2,32.   # open ends; YA2: between the plate (6.5 ft aft of the house) and Browne's photograph (5.5 ft); the same number stands in boatdeck2.py
# ------------------------------------------------ frames, pillars, windows of the screen
WINF=np.linspace(86.4,31.9,13); WINA=np.linspace(24.9,-100.6,29); PF=4.5417; PA=125.5/28; J1,J2=28.4,-200.45   # window middles, two expansion joints. The forward end after Stuart's photograph of 10 April 1912 (research/plans/stuart.py), the after end after Browne's
PIL=[107.42,98.35]+[88.67-2*PF*k for k in range(7)]+[J1+1.25]; PIL2=[J1-1.25]+[22.659-2*PA*k if k<14 else 24.23-9.07857*k for k in range(25)]+[-199.2]; PIL3=[-201.7]+[-206.7-9.083*k for k in range(17)]+[-359.6]
def frames(P,a=None,b=None):
    o=[]
    for p,q in zip(P,P[1:]): n=max(1,round((p-q)/3.03)); o+=[p+(q-p)*k/n for k in range(n)]
    return o+[P[-1]]
BEAMS=[110.42]+frames(PIL)+frames(PIL2)+frames(PIL3); ENDB=[-364.3,-367.3,-370.3,-373.3]; SCR0,SCR1=88.7,-102.9   # the casing of the screen runs between these
# ------------------------------------------------ outline of the houses, |x| and y, from the bow aft
def fillet(P,R):
    """round the corners given in R {index: radius}; returns points and which edges are curved"""
    o=[];c=[]
    for i,p in enumerate(P):
        if i not in R: o.append(p); c.append(0); continue
        a,b,q=np.array(P[i-1],float),np.array(p,float),np.array(P[i+1],float); u,v=(a-b)/np.linalg.norm(a-b),(q-b)/np.linalg.norm(q-b); th=math.acos(max(-1,min(1,float(u@v)))); k=R[i]/math.tan(th/2); A,B=b+u*k,b+v*k; m=(u+v)/np.linalg.norm(u+v); C=b+m*R[i]/math.sin(th/2); a0=math.atan2(*(A-C)[::-1]); a1=math.atan2(*(B-C)[::-1]); d=(a1-a0+pi)%(2*pi)-pi; n=4
        for j in range(n+1): o.append((C[0]+R[i]*math.cos(a0+d*j/n),C[1]+R[i]*math.sin(a0+d*j/n))); c.append(1 if j<n else 0)
    return o,c
LB=[(28.5,-102.9),(28.5,-112.7),(32.45,-116.7),(32.45,-126.5),(28.5,-129.6),(28.5,-134.7),(32.33,-138.0),(32.33,-147.7),(28.5,-151.6),(28.5,-162.3)]   # lounge: two bays a side; corners from the plate, set right by Browne's photograph
SB=[(28.35,-262.3),(28.35,-267.6),(31.9,-271.6),(31.9,-284.3),(28.35,-288.4),(28.35,-301.),(31.9,-305.),(31.9,-317.6),(28.35,-321.6),(28.35,-327.7)]   # smoking room
PB=[(32.35,-327.7),(32.35,-331.6),(36.35,-335.9),(36.35,-347.9),(32.35,-352.4),(32.35,-358.25)]   # verandah
XR1={-1:10.7,1:16.4}; XR2={-1:15.9,1:20.85}; XE={-1:19.6,1:24.2}; YE={-1:-178.05,1:-177.7}; RC,RR=(15.03,-89.35),16.82   # recesses; little houses over the steps up to the Boat Deck, standing out into the after recess; bow of the reading room
HW=[(28.5+3*math.cos(math.radians(a)),111.5+3*math.sin(math.radians(a))) for a in(39.3,26,13,0)]+[(31.5,4.4)]
TAIL=[(15.35,-358.25),(15.35,-368.1),(0.,-368.1),(0.,YA2)]
def outline(s):
    a=HW+[(28.35,4.4),(28.35,-28.3),(XR1[s],-28.3)]
    if s<0: b=[(10.7,-61.9),(28.35,-61.9)]+[(RC[0]+RR*math.cos(t),RC[1]+RR*math.sin(t)) for t in np.linspace(math.asin(10.27/RR),-math.asin(10.27/RR),13)]+[(28.35,-102.9)]
    else: b=[(16.4,-102.9)]
    return a+b+LB+[(28.6,-162.3),(28.6,-174.7),(XE[s],-174.7),(XE[s],YE[s]),(XR2[s],YE[s]),(XR2[s],-230.),(32.65,-230.),(32.65,-247.4),(28.35,-247.4),(28.35,-262.3)]+SB+PB+TAIL
OUT={s:outline(s) for s in(-1,1)}
FIT=json.load(open('plans/flights_fit.json')); G_=lambda k:sorted((abs(FIT[k]['x0']),abs(FIT[k]['x1'])))+[FIT[k]['y0'],FIT[k]['y1']]
UPW={-1:G_('fl_ab_fp'),1:G_('fl_ab_fs')}; DNW={-1:G_('fl_ba_p'),1:G_('fl_ba_s')}   # openings above (to the Boat Deck) and in the floor (to B Deck): |x| from, to, y from, to
def spans(s,ys,xo,hole=None):
    """pieces of deck between the houses and xo(y), split at every y in ys: (ya,yb,xa,xb,outer) with ya > yb"""
    V=OUT[s]; Y=sorted({*[round(v[1],4) for v in V],*[round(float(y),4) for y in ys],*(hole[2:] if hole else [])},reverse=True); Y=[y for y in Y if YA2-1e-6<=y<=YF+1e-6]
    for ya,yb in zip(Y,Y[1:]):
        if ya-yb<.004: continue
        ym=(ya+yb)/2; e=[(p,q) for p,q in zip(V,V[1:]) if p[1]>=ym>=q[1] and p[1]-q[1]>1e-4]
        if not e: continue
        p,q=e[0]; f=lambda y:p[0]+(q[0]-p[0])*(p[1]-y)/(p[1]-q[1]); o=xo(ym)
        if hole and hole[2]<ym<hole[3]:
            if hole[0]-f(ym)>.12: yield ya,yb,f(ya),f(yb),hole[0]
            yield ya,yb,hole[1],hole[1],o
        else: yield ya,yb,f(ya),f(yb),o
def inner(s,y):
    for p,q in zip(OUT[s],OUT[s][1:]):
        if p[1]>=y>=q[1] and p[1]-q[1]>1e-4: return p[0]+(q[0]-p[0])*(p[1]-y)/(p[1]-q[1])
# ------------------------------------------------ deck, waterway, deckhead, beams
ME,WE=44.3,45.05   # teak margin plank and waterway along the bulwark
for s in(-1,1):
    ys=list(np.arange(96,-376,-24.))+[YA1]
    for ya,yb,xa,xb,o in spans(s,ys,lambda y:ME if y>YA1 else XA,DNW[s]): P=[(s*xa,ya),(s*xb,yb),(s*o,yb),(s*o,ya)]; KEEP.add(CID[0]); quad('plank',[(*p,0.) for p in P][::1 if s>0 else -1],[(p[0]/TS[0],p[1]/TS[1]) for p in P][::1 if s>0 else -1])
    for a,b in zip([YF]+ys[:-1],ys):
        if a<=YA1: continue
        b=max(b,YA1); rect('margin',FL(.0),s*ME,s*WE,b,a,0,turn=True,sc=(4.,2.)); rect('way',FL(-.02),s*WE,s*BX,b,a,0)
    G=lambda a,b,c,d:rect('plank',FL(-.012),s*a,s*b,c,d,0,sc=TS); G(0,XA,YA2-.4,YA2); G(XA,XA+.4,YA2-.4,YA1-.4); G(XA,BX,YA1-.4,YA1); G(31.0,BX,YF,YF+.4)
    yb_=[y for y in BEAMS]+ENDB+[J1+.6,J1-.6]
    for ya,yb,xa,xb,o in spans(s,yb_,lambda y:BX if y>YA1 else XA,UPW[s]):
        k=(ya-24.23)/3.0275; P=[(s*xa,ya),(s*xb,yb-.015),(s*o,yb-.015),(s*o,ya)]; k0=math.floor(k+1e-3); v=lambda y:k0*.5+(y-(24.23+k0*3.0275))/6.055; KEEP.add(CID[0]); quad('head',[(*p,HD) for p in P][::-1 if s>0 else 1],[(p[0]/6.055,v(p[1])) for p in P][::-1 if s>0 else 1])
# unseen lid under the Boat Deck. It also closes the hollow houses, or the sun shines through them and lights the far side of every window
for s in(-1,1):
    h=UPW[s]; Y=[YF,h[3],h[2],SCR0,SCR1,YA1,YA2]
    for ya,yb in zip(Y,Y[1:]):
        o=BX+.2 if SCR1<(ya+yb)/2<SCR0 else BX if ya>YA1 else XA
        for xa,xb in(((0,h[0]),(h[1],o)) if h[2]<(ya+yb)/2<h[3] else ((0,o),)): toward('skin',[[(s*xa,ya,9.44),(s*xb,ya,9.44)],[(s*xa,yb,9.44),(s*xb,yb,9.44)]],[[(0,0)]*2]*2,(0,0,1))
toward('skin',[[(x,YF+.02,z) for x in(-30.9,30.9)] for z in(-.2,9.5)],[[(0,0)]*2]*2,(0,-1,0))
def beam(x0,x1,y,back=-1):
    """channel beam, 10 in deep, flange aft"""
    b=back; T_=HD-.012; pr=[(0,T_),(0,BD),(b*.29,BD),(b*.29,BD+.045),(b*.05,BD+.045),(b*.05,T_)]; n=max(1,round(abs(x1-x0)/3.2)); grid('beam',[[(x,y+d,z) for d,z in pr] for x in np.linspace(x0,x1,n+1)],[[(x/4,j*.1) for j in range(6)] for x in np.linspace(x0,x1,n+1)])
for s in(-1,1):
    for y in BEAMS+ENDB:
        if y>YF: continue
        x0=max(inner(s,y-.001) or 0,.0); x1=BX-.12 if y>YA1 else XA; h=UPW[s]
        if h[2]-.1<y<h[3]+.1: x0=h[1]+.04
        beam(s*x0,s*x1,y,1 if min(abs(y-J1-1.25),abs(y+199.2))<.01 else -1)
    # plating down from the edge of the Boat Deck, as deep as the beams: the opening has one straight upper edge (Browne)
    ED_=[(BX-.13,HD-.012),(BX-.13,8.36),(BX+.05,8.36),(BX+.05,9.52)]; e_=[(j*.1) for j in range(4)]
    for a,b in((YF,SCR0),(SCR1,J2+.3),(J2-.3,YA1-.05)):
        n=max(1,round((a-b)/9)); Y=np.linspace(a,b,n+1); grid('beam',[[(s*x,y,z) for x,z in ED_] for y in Y],[[(y/4,j) for j in e_] for y in Y]); rivets('paint',WX(s*(BX-.13),-s),[(y,8.52) for y in np.arange(b+.3,a-.1,.505*3)],.036)
    X=np.linspace(XA-.13,BX+.05,4); grid('beam',[[(s*x,YA1+d,z) for d,z in((.13,HD-.012),(.13,8.36),(-.05,8.36),(-.05,9.52))] for x in X],[[(x/4,j) for j in e_] for x in X]); Y=np.linspace(YA1+.13,YA2-.05,4); grid('beam',[[(s*(XA+d),y,z) for d,z in((-.13,HD-.012),(-.13,8.36),(.05,8.36),(.05,9.52))] for y in Y],[[(y/4,j) for j in e_] for y in Y])
    X=np.linspace(0,XA+.05,5); grid('beam',[[(s*x,YA2+d,z) for d,z in((.13,HD-.012),(.13,8.36),(-.05,8.36),(-.05,9.52))] for x in X],[[(x/4,j) for j in e_] for x in X])
    # carlings round the opening of the forward stairs: the cut beams end on them
    x0,x1,y0,y1=UPW[s]; grid('beam',[[(s*x,y,z) for x,z in((x1,HD+.3),(x1,BD),(x1+.05,BD),(x1+.05,HD))] for y in(y0-.05,(y0+y1)/2,y1+.05)],[[(y/4,j) for j in e_] for y in(0,1,2)])
    for y,d in((y0,-1),(y1,1)): grid('beam',[[(s*x,y+d*e,z) for e,z in((0,HD+.3),(0,BD),(.05,BD),(.05,HD))] for x in(x0-.1,x1+.05)],[[(x,j) for j in e_] for x in(0,1)])
# ------------------------------------------------ bulwark with rail, stays, pillars and the line through their eyes
for s in(-1,1):
    F=WX(s*BX,-s)
    for a,b in((YF,J1+.12),(J1-.12,J2+.12),(J2-.12,YA1)):
        n=max(1,round((a-b)/24)); Y=np.linspace(a,b,n+1); [rect('white',F,q,p,-.02,3.44,0,sc=(8,10)) for p,q in zip(Y,Y[1:])]
        Y=np.linspace(a,b,max(2,round((a-b)/12)+1)); grid('railw',[[(s*(BX+x),y,3.60+z) for x,z in CAP+CAP[:1]] for y in Y],[[(y/4,j*.05) for j in range(len(CAP)+1)] for y in Y])
        rivets('paint',F,[(y,3.27) for y in np.arange(b+.4,a-.2,3.0275/2)],.040); rect('skin',F,b,a,-.35,3.55,-.30)
    for j in(J1,J2): box('joint',s*(BX-.05),s*(BX-.40),j-.16,j+.16,0,3.62); jd=-209.6 if j==J2 else j; box('joint',s*(inner(s,jd)+.1),s*WE,jd-.22,jd+.22,0,.045,skip='-z'); box('joint',s*(BX-.1),s*(inner(s,j)+.1),j-.14,j+.14,HD-.06,HD+.01,skip='+z')
SHOW('post'); post(); SHOW('post',1); post(True); SHOW('posti'); post(xo=-.14); SHOW('posti',1); post(True,xo=-.14); SHOW('stay'); stay(); SHOW('stay',1); stay(True)
SHOW('line'); L_=9.083; tube('bronze',[(-.245+.075*math.sin(a),L_/2-.18+0*a,6.70+.075*math.cos(a)) for a in np.linspace(0,2*pi,13)],.02,5,cap=False); tube('wire',[(-.245,-L_/2+L_*t,6.66-.17*4*t*(1-t)+.02*math.sin(t*9)) for t in np.linspace(0,1,9)],.030,5,cap=False); SHOW('line',1); tube('wire',[(-.245,-L_/2+L_*t,6.66-.17*4*t*(1-t)) for t in(0,.5,1)],.030,3,cap=False); MAIN()
AP=[y for y in PIL+PIL2+PIL3 if y<YF]; PL=lambda s,y:(s*BX,y,0.,0. if s>0 else 180.)
INST['post']=[PL(s,y) for s in(1,-1) for y in AP if not SCR1<y<SCR0]; INST['posti']=[PL(s,y) for s in(1,-1) for y in AP if SCR1<y<SCR0]; INST['stay']=[PL(s,y) for s in(1,-1) for y in BEAMS if y<YF and min(abs(y-p) for p in AP)>.5]
INST['line']=[PL(s,(p+q)/2) for s in(1,-1) for P in(PIL2,PIL3) for p,q in zip(P,P[1:]) if p<-102 and 8.6<p-q<9.6]
# ------------------------------------------------ the forward screen
XC=.13   # its inner casing stands so far in from the bulwark
def curve(s,yc,d):
    """curved end of the outer plating: swept down from the edge of the Boat Deck to the rail (Browne; Stuart)"""
    a,b=9.6,5.55; T=np.radians(np.linspace(0,90,15)); C=[(yc-d*a*math.cos(t),9.2-b*math.sin(t)) for t in T]; y0=yc-d*(a+.6)   # d: +1 the opening lies forward of the plating, -1 aft of it
    for x,v in((BX+.02,-s),(BX+.22,s)): toward('paint',[[(s*x,y,z) for y in np.linspace(y0,q[0],5)] for q in C for z in(q[1],)]+[[(s*x,y,3.44) for y in np.linspace(y0,C[-1][0],5)]],[[(0,0)]*5]*(len(C)+1),(v,0,0))
    toward('paint',[[(s*(BX+.02),y,z),(s*(BX+.22),y,z)] for y,z in C],[[(0,0)]*2]*len(C),(0,d,1))
for s in(-1,1):
    F=WX(s*(BX-XC),-s)
    for a,b,W in((SCR0,J1+.16,WINF),(J1-.16,SCR1,WINA)):
        W=sorted(W); mid=[b]+[(p+q)/2 for p,q in zip(W,W[1:])]+[a]
        for w,p,q in zip(W,mid,mid[1:]): wallr('white',F,p,q,3.58,HD,[(w-1.29,w+1.29,3.80,6.88)],sc=(8,10))
        for w,p,q in zip(W,mid,mid[1:]): wallr('skin',lambda u,v,d:F(u,v,d-.30),p,q,3.50,HD+.27,[(w-1.27,w+1.27,3.82,6.86)])
        for y in mid[1:-1]:
            if min(abs(y-p) for p in AP)>.5: slab('paint',F,y-.16,y+.16,3.60,HD,0,.035)   # cover strip where two panels meet; every other joint has a pillar
        for p,f in((a,1),(b,-1)): quad('paint',[(s*(BX-XC),p,3.44),(s*(BX+.13),p,3.44),(s*(BX+.13),p,HD),(s*(BX-XC),p,HD)],[(0,0)]*4)
        slab('paint',F,b,a,7.05,7.13,0,.05)   # long bar above the windows
    box('joint',s*(BX-XC),s*(BX-XC-.05),J1-.16,J1+.16,3.6,HD)
    curve(s,98.3,1); curve(s,-112.,-1)
LOW={(-1,10),(-1,11),(-1,22),(1,17),(1,18)}   # windows let down, counted from the bow; two of them under boat 4
INST['sash']=[(s*BX,float(y),0.,0. if s>0 else 180.) for s in(1,-1) for i,y in enumerate([*WINF,*WINA]) if (s,i) not in LOW]; INST['sasho']=[(s*BX,float([*WINF,*WINA][i]),0.,0. if s>0 else 180.) for s,i in sorted(LOW)]
SHOW('sash'); sash(); SHOW('sash',1); sash(True); SHOW('sasho'); sash(down=True); SHOW('sasho',1); sash(True,down=True); MAIN()
KNOB=1.29+.145; SHOW('crank'); crank(); MAIN(); INST['crank']=[(s*(BX-XC-.085),y+s*KNOB,4.46,180. if s>0 else 0.) for s,y in((-1,float(WINF[7])),(1,float(WINA[6])))]
# ------------------------------------------------ the weather wall across the forward end of the enclosed part, sketched on the plan in February 1912
for s in(-1,1):
    for t_,side in((0,1),(.16,-1)):
        W,L,t,n=wall((s*39.8,91.1+t_),(s*31.5,91.3+t_),s); W2,L2,_,_=wall((s*(BX-XC),88.1+t_),(s*39.8,91.1+t_),s); g=(lambda F,q:(lambda u,v,d:F(u,v,q*d)))
        A,B=g(W,side),g(W2,side); dx=lambda x:(39.8-x)/(39.8-31.5)*L
        h=UPW[s]; wallr('white',A,0,L,0,HD,[(dx(38.),dx(35.),-1,6.7)],sc=(8,10)); wallr('white',B,0,L2,0,HD,[(L2/2-1.5,L2/2+1.5,3.8,6.88)],sc=(8,10)); [slab('paint',f,0,l,0,.35,0,.04) if k else [slab('paint',f,a,b,0,.35,0,.04) for a,b in((0,dx(38.)),(dx(35.),L))] for f,l,k in((A,L,0),(B,L2,1))]
        frame('teak',B,L2/2-1.5,L2/2+1.5,3.8,6.88,[(-.16,0),(-.16,.05),(-.10,.08),(0,.06),(0,-.08)])
        for a,b,z0,z1 in((dx(38.)-.18,dx(38.),0,6.88),(dx(35.),dx(35.)+.18,0,6.88),(dx(38.),dx(35.),6.7,6.88)): slab('teak',A,a,b,z0,z1,0,.06,turn=b-a<.5)
    W,L,t,n=wall((s*39.8,91.1),(s*31.5,91.3),s); W2,L2,_,_=wall((s*(BX-XC),88.1),(s*39.8,91.1),s); jamb('teak',W,dx(38.),dx(35.),0,6.7,0,-.16); rect('pane',W2,L2/2-1.44,L2/2+1.44,3.86,6.82,-.08); frame('bronze',W2,L2/2-1.5,L2/2+1.5,3.8,6.88,[(0,-.05),(.10,-.05),(.10,-.11),(0,-.11)])
    # sliding door, run open along the inner face towards the house, on a rail
    D=lambda u,v,d:W(u,v,.09+d); a,b=dx(34.9),dx(31.75); slab('teak',D,a,b,.10,6.75,-.02,.09,turn=True); [frame('teak',D,a+.22,b-.22,p,q,[(0,.09),(.03,.115),(.08,.115),(.12,.06)]) for p,q in((.5,3.1),)]; frame('teak',D,a+.35,b-.35,3.6,6.2,[(0,.09),(.03,.115),(.08,.115),(.12,.06),(.12,-.03)]); rect('glass',D,a+.46,b-.46,3.7,6.1,.07); slab('bronze',W,dx(38.2),dx(31.6),6.90,7.02,.02,.07); ball('brass',D(a+.14,3.3,.15),.075)
    slab('brass',W,dx(38.),dx(35.),.0,.03,-.16,0)
# ------------------------------------------------ house walls. seg: straight pieces with windows and doors; places given by y on a fore-and-aft wall, by |x| on a cross wall
SPOT=defaultdict(list); BASE=[]; RAILS=[]
KIND=dict(cab=(wcab,1.83,3.0,3.58,{}),hall=(fan,2.5,2.0,5.33,dict(hook=True)),lob=(fan,1.6,2.0,4.95,dict(nx=2)),aft=(fan,1.85,2.9,5.1,dict(nx=2)),pas=(fan,2.2,2.3,4.95,{}),lng=(tall,3.45,3.7,8.9,{}),lngb=(tall,1.9,3.7,8.95,{}),lngs=(tall,2.6,3.7,8.9,{}),smk=(tall,4.7,3.1,8.16,dict(lead=True)),smks=(tall,2.7,3.1,8.16,dict(lead=True)),palm=(fan,4.2,.75,6.7,dict(nx=4,nz=3,m='bronze')),palms=(fan,3.0,.75,6.7,dict(nx=2,nz=3,m='bronze')))
HI={'lng','lngb','lngs','smk','smks'}
def seg(s,p,q,win=(),doors=(),rail=0,mat='white',top=HD,z0=0.,base=True):
    F,L,t,n=wall((s*p[0],p[1]),(s*q[0],q[1]),s); deg=math.degrees(math.atan2(n[1],n[0])); U=lambda c:(c-p[1])/(q[1]-p[1])*L if abs(q[1]-p[1])>=abs(q[0]-p[0]) else (c-p[0])/(q[0]-p[0])*L
    H=[];A_=[];cuts=[]
    for k,c in win:
        f,w,a,h,kw=KIND[k]; u=U(c); z1=h if k in HI else a+h; SPOT[k].append((*F(u,0,0),deg)); cuts.append((u-w/2,u+w/2,a))
        if f is fan: g=.22; H.append((u-w/2-g,u+w/2+g,a-g if a>.8 else 0.,z1+g)); A_.append((u,w,a,z1,g))
        else: H.append((u-w/2,u+w/2,a,z1))
    for d in doors: u=U(d['c']); H.append((u-d['w']/2,u+d['w']/2,-1.,d['h'])); cuts.append((u-d['w']/2-.3,u+d['w']/2+.3,0.)); door(s,F,u,deg,**{k:v for k,v in d.items() if k!='c'})
    n_=max(1,math.ceil(L/26)); e=np.linspace(0,L,n_+1)
    with outward((*n,0.)):
        for a,b in zip(e,e[1:]): wallr(mat,F,float(a),float(b),z0,top,[h for h in H if h[1]>a and h[0]<b],sc=(8,10))
        for u,w,a,z1,g in A_: around(mat,F,arch(u,a,w/2,z1-w/2-a,18),u-w/2-g-.015,u+w/2+g+.015,a-g-.015 if a>.8 else 0.,z1+g+.015,-.005,sc=(8,10))
        wallr('skin',lambda u,v,d:F(u,v,d-.30),0,L,z0,top+.2,[(h[0]+e,h[1]-e,h[2]+.1 if h[2]>0 else h[2],h[3]-e) for h in H for e in[-.01 if h[2]<0 and h[1]-h[0]>8 else .1]])   # the wide doorways of the verandahs have no frame to hide an edge
    if base:
        x=[0.]+[v for d in doors for v in(U(d['c'])-d['w']/2-.2,U(d['c'])+d['w']/2+.2)]+[L]; [slab('paint',F,a,b,0,.32,0,.045) for a,b in zip(x[::2],x[1::2]) if b-a>.05]
    if rail: handrail(F,L,[(a,b) for a,b,z in cuts if z<rail+.35],rail)
    return F,L
def handrail(F,L,gaps,z):
    """dark rail on ball-ended brackets, broken at doors and low windows"""
    x=[.35]; [x.extend((a-.35,b+.35)) for a,b in sorted(gaps)]; x.append(L-.35)
    for a,b in zip(x[::2],x[1::2]):
        if b-a<1.2: continue
        tube('hand',[F(a,z,.27),F(b,z,.27)],.078,8); [ball('hand',F(c,z,.27),.095,n=4,m=7) for c in(a,b)]; m=max(1,round((b-a)/4.5))
        for c in [a+.35+(b-a-.7)*k/m for k in range(m+1)]: tube('hand',[F(c,z-.17,0),F(c,z-.14,.17),F(c,z-.03,.27)],.028,5,cap=False); ball('hand',F(c,z-.17,.02),.062,n=4,m=6)
def door(s,F,u,deg,w=2.45,h=6.5,to='deckA',kind='door',lf='leaf',mat='teak',hinge=0,sign=None,sill=True):
    a,b=u-w/2,u+w/2; g=.12 if w>8 else 0.; doorway(F,a-g,b+g,h+g,mat,sill=sill)   # the verandahs' own jambs fill the opening, so the frame stands clear of them
    if lf: k=f'{lf}{len(LEAF)}'; LEAF[k]=(lf,w,h); p=F(b if hinge else a,0,-.17); swing(k,p[0],p[1],.115 if sill else .01,math.degrees(math.atan2(*(np.array(F(a if hinge else b,0,0))-np.array(F(b if hinge else a,0,0)))[1::-1])),w,(1 if s>0 else -1)*(-1 if hinge else 1))
    if to: portal(F,a,b,h,to,kind=kind)
    if sign is not None: signplate(F,u,h+.42,sign,s>0)
    if lf=='leaf': handboard(F,b+.24)
    if mat=='teak': c=F(u,0,.90); SPOT['mat'].append((c[0],c[1],0.,deg))
LEAF={}
MW=ED['more_windows']; cab=lambda s:[('cab',m[1]) for m in MW if m[0]*s>29 and m[3]==1 and 'brass' in m[7]]
D=lambda c,**k:{**dict(w=2.45,h=6.5),**k,'c':c}
for s in(-1,1):
    V=OUT[s]; P=1 if s<0 else 0
    grid('paint',[[(s*x,y,z) for z in np.linspace(0,HD,7)] for x,y in HW[:4]],[[(0,0)]*7]*4)   # rounded corner of the house front
    seg(s,HW[3],HW[4],cab(s),rail=2.8); seg(s,(31.5,4.4),(28.35,4.4))
    seg(s,(28.35,4.4),(28.35,-28.3),[('hall',y) for y in(0.,-6.,-17.3,-23.6)],[D(-12.,to='stairs',sign=0)],rail=2.65)
    seg(s,(28.35,-28.3),(XR1[s],-28.3),(),[D(24.7,to='stairs')])
    if P:
        seg(s,(10.7,-28.3),(10.7,-61.9)); seg(s,(10.7,-61.9),(28.35,-61.9),[('lngs',16.6),('lngs',19.95),('lngs',23.3)],rail=2.8); seg(s,(28.35,-61.9),(28.35,-79.08),rail=2.8); seg(s,(28.35,-99.62),(28.35,-102.9))
    else: seg(s,(16.4,-28.3),(16.4,-102.9),[('pas',m[1]) for m in MW if abs(m[0]-16.05)<.01]); seg(s,(16.4,-102.9),(28.5,-102.9))
    Q,cv=fillet(LB,{2:.6,3:.6,6:.6,7:.6}); W=[[('lng',-106.55)],[('lngb',-114.44)],[('lng',-119.),('lng',-123.85)],[('lngb',30.22)],[],[('lngb',30.17)],[('lng',-140.2),('lng',-145.1)],[('lngb',-149.9)],[('lng',-157.85)]]
    def chain(Q,cv,W,rail):
        k=0; i=0
        while i<len(Q)-1:
            if cv[i]:
                j=i
                while cv[j]: j+=1
                C=Q[i:j+1]; grid('paint',[[(s*x,y,z) for z in np.linspace(0,HD,7)] for x,y in C],[[(0,0)]*7]*len(C)); i=j
            else: seg(s,Q[i],Q[i+1],W[k],rail=rail); k+=1; i+=1
    chain(Q,cv,W,2.8)
    seg(s,(28.6,-162.3),(28.6,-174.7),rail=2.8); seg(s,(28.6,-174.7),(XE[s],-174.7),(),[D(23.4 if P else 26.2,sign=2,lf='leafp',mat='paint')])
    seg(s,(XE[s],-174.7),(XE[s],YE[s])); seg(s,(XE[s],YE[s]),(XR2[s],YE[s]),(),[D(17.93,w=2.43,lf='leafp',mat='paint') if P else D(22.4,lf='leafp',mat='paint')])
    seg(s,(XR2[s],YE[s]),(XR2[s],-230.),[('pas',m[1]) for m in MW if abs(m[0]+15.55)<.01 and m[1]<YE[s]-1.3] if P else [],[D(-195.4)] if P else [D(-195.,lf='leafp',mat='paint'),D(-225.6,sign=2,lf='leafp',mat='paint')])
    seg(s,(XR2[s],-230.),(32.65,-230.),[('aft',23.3)]); seg(s,(32.65,-230.),(32.65,-247.4),[('hall',-234.6),('hall',-243.6)],rail=2.65); seg(s,(32.65,-247.4),(28.35,-247.4))
    seg(s,(28.35,-247.4),(28.35,-262.3),(),[D(-255.8,w=2.8,h=6.9,to='afterstair',sign=0)],rail=2.65)
    Q,cv=fillet(SB,{2:.6,3:.6,6:.6,7:.6}); W=[[],[('smks',(-267.6-271.6)/2)],[('smk',-274.98),('smk',-280.92)],[('smks',(-284.3-288.4)/2)],[],[('smks',-303.)],[('smk',-308.33),('smk',-314.27)],[('smks',-319.6)],[]]; chain(Q,cv,W,2.63)
    seg(s,(28.35,-327.7),(32.35,-327.7)); W=[[],[('palms',-333.75)],[('palm',-339.15),('palm',-344.65)],[('palms',-350.15)],[]]
    for p,q,w in zip(PB,PB[1:],W): seg(s,p,q,w)
    to='palm' if s>0 else 'palmp'; F,L=seg(s,(32.35,-358.25),(15.35,-358.25),[('palms',28.9)],[D(21.3,w=8.6,h=8.3,to=to,kind='open',lf=None,mat='bronze',sill=False)])
    grid('white',[[F(11.05+x,z,0.) for z in(7.325+.95*max(0.,1-abs(x/4.3)**2.5)**.4,8.31)] for x in 4.3*np.sin(np.linspace(-pi/2,pi/2,25))],[[((11.05+x)/8,z/10) for z in(7.8,8.31)] for x in 4.3*np.sin(np.linspace(-pi/2,pi/2,25))])   # the opening is a flat arch, as in the Library of Congress photograph: the wall closes the corners over it
    seg(s,(15.35,-358.25),(15.35,-368.1),(),[D(-364.65,to='deckA',lf='leafs',mat='paint')])
if 1:   # after wall of the fan house, one piece from side to side (Browne: steel door in the middle, high lights of ribbed glass either side, a round-headed window near each corner)
    s=1; F=lambda u,v,d:(u,-368.1-d,v); seg(1,(15.35,-368.1),(-15.35,-368.1),[('lob',11.15),('lob',-11.15)],[D(-.81,w=2.0,h=6.3,lf='leafs',mat='paint'),D(4.9,w=1.84,h=6.3,lf='leafs',mat='paint')])
    for a,b,c,d in((.46,1.76,2.06,3.74),(6.50,8.21,8.55,10.24),(-10.24,-8.55,-8.21,-6.50),(-5.9,-4.21,-3.91,-2.22)):   # pairs of high lights of ribbed glass, places and size from Browne's photograph; to port a guess
        [rect('ribbed',F,u,v,6.02,7.93,.025,uv=(0,1,0,1)) for u,v in((a,b),(c,d))]; frame('paint',F,a,d,6.02,7.93,[(-.22,0),(-.22,.11),(.03,.11),(.03,.02)]); slab('paint',F,b,c,6.02,7.93,.02,.10,turn=True)
    SPOT['mat'].append((4.9,-369.05,0.,-90.)); box('ring',4.80,5.0,-368.32,-368.1,6.28,6.46)
# the reading room's bow: three lights with dark sashes, wall between and below
s=-1; FB=lambda y,v,d:(-(RC[0]+math.sqrt((RR+d)**2-((y-RC[1])*(RR+d)/RR)**2)),RC[1]+(y-RC[1])*(RR+d)/RR,v); LT=[(-98.2,-94.15,3),(-93.46,-85.84,4),(-85.16,-81.,3)]; YB=(-99.62,-79.08)
def cur(m,a,b,z0,z1,d=0.,sc=(8.,10.)): n=max(1,round((b-a)/.95)); Y=np.linspace(a,b,n+1); grid(m,[[FB(y,z,d) for z in(z0,z1)] for y in Y],[[(y/sc[0],z/sc[1]) for z in(z0,z1)] for y in Y])
cur('white',*YB,0,3.42); cur('white',*YB,8.25,HD); [cur('white',a,b,3.42,8.25) for a,b in((YB[0],-98.2),(-94.15,-93.46),(-85.84,-85.16),(-81.,YB[1]))]; cur('paint',*YB,0,.32,.045); cur('skin',*YB,0,HD+.2,-.45)
def bar(m,a,b,z0,z1,d0,d1): n=max(1,round((b-a)/.95)); Y=np.linspace(a,b,n+1); grid(m,[[FB(y,z,d) for z,d in((z0,d0),(z0,d1),(z1,d1),(z1,d0))] for y in Y],[[(y/4,j*.06) for j in range(4)] for y in Y])
for a,b,n in LT:
    cur('glass',a,b,3.42,8.25,-.16); [bar('teakv',a,b,z-.07,z+.07,-.16,.03) for z in(3.49,7.05,8.18)]; [slab('teakv',FB,u-.06,u+.06,3.42,8.25,-.16,.03) for u in np.linspace(a+.06,b-.06,n+1)]
G0=[FB(y,2.8,.27) for y in np.linspace(YB[0]+.5,YB[1]-.5,24)]; tube('hand',G0,.078,8); [ball('hand',G0[k],.095,n=4,m=7) for k in(0,-1)]; [(tube('hand',[FB(y,2.63,0),FB(y,2.66,.17),FB(y,2.77,.27)],.028,5,cap=False),ball('hand',FB(y,2.63,.02),.062,n=4,m=6)) for y in np.linspace(YB[0]+1,YB[1]-1,6)]
for k,(f,w,a,h,kw) in KIND.items():
    if not SPOT[k]: continue
    INST[k]=[tuple(map(float,p)) for p in SPOT[k]]
    for far in(0,1): SHOW(k,far); (f(LW,w,a,h,bool(far),**kw))
SHOW('mat'); grating(); MAIN(); INST['mat']=[tuple(map(float,p)) for p in SPOT['mat']]
for k,(lf,w,h) in LEAF.items(): SHOW(k); dict(leaf=leaf,leafs=leafs,leafp=leafp)[lf](w-.05,h-.13); MAIN()
# ------------------------------------------------ dark margin and teak plank along the houses
for s in(-1,1):
    V=[v for v in OUT[s]][:-2]; path=[(s*x,y,.0) for x,y in V]; sweep('margin',path,[(0,.030),(-.62*1,.030),(-.62,.0)] if s>0 else [(0,.030),(.62,.030),(.62,0.)],caps=False)
# ------------------------------------------------ after end: pillars under the edge of the Boat Deck, corner knees, pipes
for x in(-1.9,14.2,-14.2): lathe('paint',[(.21,0),(.21,.04),(.128,.07),(.128,BD+.05)],(x,-373.5,0),14)   # three inches thick (Browne shows two of them; the one to port as mirror)
KN=[(-368.1,6.6),(-368.1,7.64),(-370.85,7.64),(-369.9,7.35),(-369.0,6.92),(-368.4,6.63)]
for x in(-12.1,12.1):   # girder from the house to the edge, with a knee (Browne)
    box('beam',x-.03,x+.03,YA2+.06,-368.1,7.64,8.02); box('beam',x-.20,x+.20,YA2+.06,-368.1,7.61,7.66); [poly('beam',lambda u,v,d,x=x:(x+d,u,v),P,d) for P,d in((KN,.03),(KN[::-1],-.03))]
for s in(-1,1): tube('iron',[(s*30.0,-373.55,.02),(s*30.0,-373.55,8.36)],.118,10,cap=False)   # black rain pipe under the corner of the Boat Deck (Browne)
for s in(-1,1): lathe('paint',[(.21,0),(.21,.04),(.128,.07),(.128,BD)],(s*31.4,-360.4,0),14)
# ------------------------------------------------ thin pillars and light girder where the house stands back
for s,Y,a,b in((-1,PIL2[7:11],-28.3,-61.9),(1,PIL2[7:15],-28.3,-102.9),(-1,[-175.6,-184.68,-193.76,-199.1,-208.9,-218.3],-174.7,-230.),(1,[-175.6,-184.68,-193.76,-199.1,-208.9,-218.3],-174.7,-230.)):
    x=s*32.3
    for y in Y: lathe('paint',[(.30,0),(.30,.04),(.165,.08),(.165,7.93),(.26,7.96),(.26,8.0)],(x,y,0),12)
    for p,q in((a+1.5,b-1.5),) if not(b<J2<a) else ((a+1.5,J2+.3),(J2-.3,b-1.5)): box('beam',x-.035,x+.035,q,p,8.0,BD,skip='+z'); box('beam',x-.16,x+.16,q,p,7.98,8.02,skip='+z')
for s in(-1,1): lathe('paint',[(.47,0),(.47,.05),(.355,.09),(.355,HD-.05)],(s*32.7,-132.1,0),18)   # round pillar in line with the fronts of the bays (Browne, port side; to starboard as mirror)
# ------------------------------------------------ box girder, pipes, conduits, lamps
for s in(-1,1):
    for a,b in((YF,J1+.2),(J1-.2,J2+.2),(J2-.2,YA1)):
        n=round((a-b)/9); Y=np.linspace(a,b,n+1); X=[(37.78,BD),(37.78,7.68),(37.81,7.65),(38.33,7.65),(38.36,7.68),(38.36,BD)]; grid('beam',[[(s*x,y,z) for x,z in X] for y in Y],[[(y/4,j*.1) for j in range(6)] for y in Y])
    for j in(J1,J2): box('joint',s*37.70,s*38.44,j-.22,j+.22,7.58,BD)
cl=lambda a,b,st:list(np.arange(st*.5,abs(a-b),st)); el=lambda x,y,z,d:[(x,y+d*.9,z),(x,y+d*.45,z+.03),(x,y+d*.12,z+.35),(x,y,HD)]
pipe('paint',[(-37.2,-30,HD),(-37.2,-30.2,8.2),(-37.2,-30.7,7.85),(-37.2,-31.6,7.8)]+[(-37.2,y,7.8) for y in(-100,-156.6)],.34,[8.6+13.4*k for k in range(10)]+[126.6]); tube('paint',[(-37.2,-156.5,7.8),(-37.2,-156.72,7.8)],[.34,.20],12)
pipe('paint',[(-37.2,-153.8,7.8),(-32.,-153.8,7.8),(-28.4,-153.8,7.8)],.30,[.6,4.6],1.24)   # the cross pipe into the house
pipe('paint',[(-36.25,-30,HD),(-36.25,-30.2,8.2),(-36.25,-30.6,7.85),(-36.25,-31.4,7.8)]+[(-36.25,y,7.8) for y in(-100,-153.6)],.21,[7.4+13.4*k for k in range(9)],1.28)
pipe('paint',[(-40.4,-20,HD),(-40.4,-20.2,8.3),(-40.4,-20.6,7.98),(-40.4,-21.4,7.92)]+[(-40.4,y,7.92) for y in(-110,-208.6)]+[(-40.4,-209.4,7.98),(-40.4,-209.8,8.3),(-40.4,-210,HD)],.185,[13.2+13.*k for k in range(14)],1.40)
pipe('paint',[(-28.4,-160.7,7.84),(-30.1,-160.9,7.84),(-31.,-161.6,7.84),(-31.25,-163.2,7.84),(-32.0,-175.2,7.84)],.20,[5.,15.],1.24)
for s in(-1,1): tube('iron',[(s*45.72,-207.3,.02),(s*45.72,-207.3,BD)],.13,8,cap=False); box('ring',s*37.68,s*38.46,-179.3,-178.8,7.58,8.0)   # black rain pipe by the pillar behind the joint, hanger of the girder (Browne)
pipe('paint',[(35.6,24,HD),(35.6,23.8,8.2),(35.6,23.3,7.86),(35.6,22.4,7.8)]+[(35.6,y,7.8) for y in(-80,-168.)]+[(35.5,-170.6,7.8),(34.7,-172.,7.8),(33.,-172.6,7.8),(24.1,-176.2,7.8)],.42,[10+20.5*k for k in range(10)],1.26)
pipe('paint',[(43.4,2,HD),(43.4,2.2,8.4),(43.4,2.7,8.02),(43.4,3.5,7.95),(43.4,26.5,7.95),(43.4,27.3,8.02),(43.4,27.8,8.4),(43.4,28,HD)],.19,[8.,20.],1.35)
for s,a,b,x in((-1,-83,-146.6,33.9),(1,3.8,-27.8,29.3),(1,-104,-160,33.1),(-1,3.8,-27.8,29.3),(-1,-232,-326,34.0),(1,-232,-326,34.0)): Y=[y for y in BEAMS if b<y<a]; tube('iron',[(s*x,a,BD-.045),(s*x,b,BD-.045)],.045,6,cap=False); [box('paint',s*x-.075,s*x+.075,y-.10,y-.03,BD-.10,BD+.0) for y in Y]
for s in(-1,1):   # white scupper pipes in the corners, a black rain pipe at the after wall
    for x,y in((28.75,4.0),(XE[s]+.35,-175.05),(28.75,-262.9),(28.75,-326.9)): tube('paint',[(s*x,y,.02),(s*x,y,HD)],.13,8,cap=False); [lathe('paint',[(.13,0),(.19,.02),(.19,.14),(.13,.16)],(s*x,y,z),8) for z in(.9,5.2)]
bay=[(p+q)/2 for p,q in zip(BEAMS,BEAMS[1:]) if 2.5<p-q<3.6]; near=lambda y:min(bay,key=lambda b:abs(b-y)); LP=[]
for s in(-1,1):
    for y in np.arange(88,-356,-9.08):
        x=max(34.4,inner(s,near(y))+2.4) if not(inner(s,near(y))<27) else 34.4; LP.append((s*x,near(y)))
    LP+=[(s*39.45,near(y)) for y in np.arange(86,-356,-18.16)]+[(s*22.,near(y)) for y in((-40,-54) if s<0 else(-40,-58,-76,-94))]+[(s*25.,near(y)) for y in(-184,-202.5,-220)]+[(s*x,-364.8) for x in(22.,)]+[(s*39.45,107.4)]
INST['lamp']=[(x,y,HD,0.) for x,y in dict.fromkeys(LP)]+[(s*x,-368.95,HD-.27,0.) for s in(-1,1) for x in(3.2,11.2,19.2,26.9)]; [(box('paint',s*x-.09,s*x+.09,-369.04,-368.86,HD-.28,HD),box('paint',s*x-.52,s*x+.52,-369.01,-368.89,HD-.27,HD-.21)) for s in(-1,1) for x in(3.2,11.2,19.2,26.9)]   # at the after end they hang from a flat bar (Browne)
SHOW('lamp'); lamplit(); SHOW('lamp',1); lamplit(True); MAIN()
# ------------------------------------------------ stairs: up to the Boat Deck, and the rails round the opening down to B Deck
CLIMB=[]
for s,up,dn in((-1,'fl_ab_fp','fl_ba_p'),(1,'fl_ab_fs','fl_ba_s')):
    x0,x1,y0,y1=UPW[s]; W=x1-x0; L=y1-y0; xc=s*(x0+x1)/2; nm='st'+up[-1]; SHOW(nm); SL.flight('ladder',W,L,9.5); MAIN(); INST[nm]=[(xc,y1,0.,180.)]   # foot forward, climbing aft
    a=max(0.,L-9.5/3); Q=[(0,a-1.4,0),(0,a-.35,.4),(0,L-.5,8.9),(0,L+.15,9.5),(0,L+1.5,9.5)]; CLIMB.append(dict(id=up,kind='ladder',to='boatdeck',p=[[round(xc-x,2),round(y1-y,2),z] for x,y,z in Q]))
    solid(nm,[(k*W/2-.06,k*W/2+.06,a+j*(L-a)/6,a+(j+1)*(L-a)/6,j*9.5/6,j*9.5/6+3.) for k in(-1,1) for j in range(6)])
    PORTALS.append(dict(c=[round(xc,3),round((y0+y1)/2,3),9.5],u=[0.,-1.],n=[0,0,-1],w=round(W,2),h=round(L,2),to='boatdeck',k='well',id=up))
    H=WX(0,1); C=[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)]; [quad('paint',[(*p,HD-.02),(*q,HD-.02),(*q,9.52),(*p,9.52)],[(0,0)]*4) for p,q in zip(C,C[1:]+C[:1])]; [box('paint',*sorted((s*(x0-.08),s*(x1+.08))),*r,HD-.10,HD+.005) for r in((y0-.09,y0),(y1,y1+.09))]; [box('paint',*sorted((s*a_,s*b_)),y0,y1,HD-.10,HD+.005) for a_,b_ in((x0-.08,x0),(x1,x1+.08))]
    x0,x1,y0,y1=DNW[s]; W=x1-x0; L=y1-y0; xc=s*(x0+x1)/2; PORTALS.append(dict(c=[round(xc,3),round((y0+y1)/2,3),0.],u=[0.,-1.],n=[0,0,1],w=round(W,2),h=round(L,2),to='promb',k='well',id=dn))
    C=[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)]; [quad('teak',[(*p,-.35),(*q,-.35),(*q,.02),(*p,.02)],[(0,0),(1,0),(1,.1),(0,.1)]) for p,q in zip(C,C[1:]+C[:1])]
    # rails: along the outboard side and across the forward (foot) end; one steps off at the after end
    g='rl'+dn[-1]; SHOW(g); SL.guard('ladder',L); MAIN(); INST[g]=[(s*x1,(y0+y1)/2,0.,-90. if s>0 else 90.)]; solid(g,[(-L/2,L/2,-.05,.12,0,3.3)]); g='rf'+dn[-1]; SHOW(g); SL.guard('ladder',W); MAIN(); INST[g]=[(xc,y1,0.,0.)]; solid(g,[(-W/2,W/2,-.05,.12,0,3.3)])
# ------------------------------------------------ chairs, rugs, seats
rs=np.random.default_rng(12); CH=[];CF=[];R0=[];R1=[]
def row(s,y0,n,x=None,p=2.02,rug=()):
    x=x or max(inner(s,y0-p*k+e) for k in range(n) for e in(-.9,.9))+1.86
    for k in range(n):
        y=y0-p*k; a=float(rs.normal(0,1.2)); c=(s*(x+float(rs.normal(0,.05))),y,0.,(0. if s>0 else 180.)+a); CH.append(c)
        if k in rug: (R0 if rug[k]==0 else R1).append(c)
row(-1,-117.3,5,rug={1:0,3:1}); row(-1,-138.9,5,rug={0:1,4:0}); row(-1,-164,5,rug={2:0}); row(-1,-177.6,3,34.2); row(-1,-186.6,3,34.2,rug={1:1}); row(-1,-208.7,3,34.2,rug={0:0}); row(-1,-232.4,6,rug={2:1,5:0}); row(-1,-272.7,6,rug={0:0,3:1}); row(-1,-306,6,rug={2:0}); row(-1,-65,6,rug={1:0,4:1}); row(-1,81,7,rug={0:1,3:0}); row(-1,52,7,rug={2:0,5:1}); row(-1,23,6,rug={1:1})
row(1,-117.3,5,rug={2:0}); row(1,-139.2,4,rug={1:1}); row(1,76,6,rug={1:0,4:1}); row(1,47,6,rug={3:0}); row(1,-232.6,6,rug={1:0}); row(1,-273,6,rug={4:1}); row(1,-306.4,5,rug={3:0})
CH.append((18.09,-370.05,0.,152.)); R0.append(CH[-1])   # the chair with a rug at the corner of the house (Browne)
for s,x,Y in((1,28.36,[3.2-1.98*k for k in range(6)]+[-15.2-1.98*k for k in range(6)]),(1,16.42,[]),(1,32.66,[]),(-1,28.36,[-15.2-1.98*k for k in range(6)]),(-1,28.61,[]),(1,31.52,[30.-1.98*k for k in range(5)])): CF+=[(s*(x+.36),y,0.,0. if s>0 else 180.) for y in Y]   # clear of the handrail
with narrow(.885):
    for k,f in(('chair',chair),('chairf',chairf),('rug',lambda far=False:rug(0,far)),('rugf',lambda far=False:rug(1,far))): SHOW(k); f(); SHOW(k,1); f(True)
SHOW('bench'); bench(); SHOW('bench',1); bench(far=True); MAIN()
INST['chair']=CH; INST['chairf']=CF; INST['rug']=R0; INST['rugf']=R1; INST['bench']=[(-24.,-372.3,0.,-90.),(-9.2,-370.2,0.,-90.)]   # to port only: Browne's photograph shows none on the other side
for k in('chair','chairf','bench'): solid(k,SOL[k])
# ------------------------------------------------ joins, light, cameras
portal(WY(YF,-1),-46.2,-31.0,HD,'boatdeck',kind='open'); portal(WY(YF,-1),31.0,46.2,HD,'boatdeck',kind='open'); portal(WY(YA2,1),-XA,XA,HD,'boatdeck',kind='open')
for s in(-1,1): portal(WY(YA1,1),*sorted((s*(XA+.1),s*46.2)),HD,'boatdeck',kind='open'); portal(WX(s*XA,-s),YA2,YA1,HD,'boatdeck',kind='open')
claim('A',[(s_*x,y) for s_,V in((1,OUT[1]),) for x,y in V[:-1]]+[(0.,YA2),(XA,YA2),(XA,YA1),(BX,YA1),(BX,YF)],[(-x,y) for x,y in OUT[-1][:-1]]+[(0.,YA2),(-XA,YA2),(-XA,YA1),(-BX,YA1),(-BX,YF)])
quad('sea',[(-2500,-2500,-50.5),(2500,-2500,-50.5),(2500,2500,-50.5),(-2500,2500,-50.5)],[(0,0)]*4)
S_=np.array((-.62,.35,.70)); lamp(*(S_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*x,y,z) for s in(1,-1) for x,z in((34.6,5.4),(43.,5.2),(41.,1.2),(36.,7.4)) for y in range(-354,112,14)]+[(s*x,y,5.4) for s in(1,-1) for x in(22.,26.) for y in(-34,-44,-56,-182,-196,-210,-224)]+[(x,y,5.4) for x in(20.,25.) for y in(-66,-78,-90,-99)]+[(x,-371.6,z) for x in(-28,-17,-5,5,17,28) for z in(5.4,2.)]+[(s*x,-362.6,5.) for s in(1,-1) for x in(19,27,38)]+[(s*x,y,5.4) for s in(1,-1) for x in(37,44) for y in(99,104,109)]+[(s*50,y,6.) for s in(1,-1) for y in(108,98,-104,-108,-116)]+[(s*37.2,y,8.2) for s in(1,-1) for y in range(-350,90,30)]
VIEWS=dict(tport=((-38.78,-90.34,4.29),(-50.13,-189.68,2.42),35.02),tpass=((-16.13,-376.18,3.2),(43.6,-371.46,.44),43.33),od=((43.7,8.,5.0),(12.4,-92.,-.9),62),pt=((-41.5,-150,5.4),(-37.,-60,4.6),70),scr=((-40.6,62,5.3),(-46.2,34,4.9),66),scr2=((41.5,-60,5.3),(43.,40,4.6),70),win=((-41.4,8.6,5.4),(-46.3,13.4,5.),52),wx=((-41.,80,5.4),(-38.2,95.5,4.7),62),fw=((-43.4,111.6,5.5),(-34.,96,4.),74),smk=((-39.,-291,5.2),(-31.5,-279,5.1),58),chairs=((-38.2,-113.6,4.2),(-32.6,-121.5,1.6),52),rug=((-37.6,-116.2,3.6),(-34.2,-119.4,1.4),40),aft=((-6,-372.6,5.4),(24,-363,4.8),74),aft2=((-27,-372.4,5.4),(4,-368,4.6),74),hall=((40,-2,5.4),(28.6,-13,4.6),58),rec=((38,-22,5.4),(22,-60,4.2),66),bow=((-37.5,-68,5.4),(-25,-90,5.),62),low=((-41.6,47.5,5.4),(-46.3,42,4.6),56),card=((-34.9,-116,4.6),(-31.8,-121,2.7),40),lounge=((-41,-118,5.5),(-30,-131,5.4),62),palm=((41.5,-326,5.4),(33,-343,4.),66),door=((35.4,-10.6,5.2),(28.4,-12.2,3.9),50),cloak=((-30.5,-188,5.4),(-20.5,-175.5,4.2),66),sth=((31.5,-189,5.4),(22.4,-176.5,4.2),66),lobby=((-43,-250,5.4),(-29,-256,4.4),60),lampv=((-37.4,-112,5.),(-39.4,-115.6,8.7),50),seat=((-20.6,-376.6,4.6),(-24.,-372.6,1.5),46),seats=((8,-372.4,5.4),(30,-371,2.),70))
VIEWS.update({k:(tuple(v[0]),tuple(v[1]),v[2]) for k,v in json.loads(os.environ.get('PV','{}')).items()})   # extra cameras for checking
EYE=[[-46.3,46.3,YA2,YA1,0,9.4,1.8],[-46.3,0,YA1,-103.,0,9.4,3.6],[0,46.3,YA1,-103.,0,9.4,5.4],[-46.3,0,-103.,94.,0,9.4,5.2],[0,46.3,-103.,94.,0,9.4,10.5],[-46.3,0,94.,YF,0,9.4,1.35],[0,46.3,94.,YF,0,9.4,1.6]]
# each side, and the open and the closed stretches, have their own light
split('post',lambda p:half(p)+('f' if p[1]>0 else '')); split('posti',half); split('stay',lambda p:half(p)+('o' if p[1]<SCR1 else 'f' if p[1]>SCR0 else '')); [split(k,half) for k in('sash','sasho',*KIND) if INST.get(k)]
if __name__=='__main__': finish('prom',eyes,VIEWS,[(-39.6,-150,5.4),(40.,30,5.4),(0,-372,5.4)],None,sky=((1,1,1),1.,'d_sky.hdr'),res=4096,exposure=float(os.environ.get('PXE',.62)),extra=dict(climbs=CLIMB,eye=EYE,lampn=.35,sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-50.5),fog=['#c3d3e0',.00052]))
