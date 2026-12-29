"""Special stateroom B-64, Louis Quinze, after the colour plate in The Shipbuilder, 1911 (Fig. 104). Size estimated from the plan of the neighbouring suites (Fig. 91).
X from the dressing table wall (0) to the bed wall (13), Y from the passage (0) out to the windows (17), Z up from the floor."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
rs=np.random.default_rng(3); X1=13.; Y1=17.; HC=8.6
mat('wall',tex='c_enamel.jpg',nrm='c_enamel_n.png',rough=.42,ns=.2,lm=True,bakecol=(.76,.71,.62)); mat('mould',(.74,.69,.595),.42); mat('carve',(.70,.635,.52),.45); mat('carpet',tex='c_carpet.jpg',nrm='c_carpet_n.png',rough=.95,ns=.8,lm=True,bakecol=(.17,.02,.02)); mat('walnut',tex='c_walnut.jpg',rough=.28,bakecol=(.13,.055,.026),web=dict(cut=.8)); mat('burr',tex='c_burr.jpg',rough=.25,bakecol=(.21,.095,.04)); mat('wal2',(.115,.048,.022),.28); mat('gilt',(.72,.50,.22),.34,1.)
mat('tap',tex='c_tapestry.jpg',nrm='c_tapestry_n.png',rough=.95,ns=.7,bakecol=(.17,.08,.06),web=dict(cut=.5)); mat('linen',tex='c_linen.jpg',nrm='c_linen_n.png',rough=.9,ns=.8,bakecol=(.75,.74,.70),web=dict(cut=.45)); mat('curt',tex='c_curtain.jpg',rough=.85,two=True,bakecol=(.13,.055,.03)); mat('lace',(.80,.77,.70),.95,two=True); mat('marble',tex='c_marble.jpg',rough=.12,bakecol=(.7,.67,.62)); mat('china',(.86,.86,.84),.1); mat('mirror',(.66,.67,.66),.02,1.); mat('shade',(1,.60,.34),.8,emit=1.5,two=True); mat('bulb',(1,.84,.62),.4,emit=7.,two=True); mat('brass',(.66,.46,.2),.3,1.); mat('glassv',(.62,.70,.70),.05); mat('dark',(.014,.012,.012),.7); mat('green',(.022,.05,.036),.75,bakecol=(.022,.05,.036)); mat('pad',(.62,.50,.36),.85); mat('sash',(.72,.69,.62),.4); mat('steel',(.6,.59,.57),.25,.9)
# ---------------- carving helpers
def scroll(m,F,u,v,r,t0,s=1,turn=1.35,w=.05,d=.05): T=np.linspace(0,1,15); tube(m,[F(u+s*r*(1-.82*t)*math.cos(t0+turn*2*math.pi*t),v+r*(1-.82*t)*math.sin(t0+turn*2*math.pi*t),d) for t in T],[w*(1.15-.5*t) for t in T],6)
def leaf_(m,F,u,v,l,an,w=.08,d=.05):
    c,s=math.cos(an),math.sin(an); grid(m,[[F(u+(q*l)*c-p*w*math.sin(math.pi*min(1,q*.92+.08))*s,v+(q*l)*s+p*w*math.sin(math.pi*min(1,q*.92+.08))*c,d*(1-p*p)*(1.2-q*.7)+.012) for p in(-1,-.4,0,.4,1)] for q in np.linspace(0,1,6)],[[(0,0)]*5]*6)
def crest(m,F,u,v,k=1.,d=.06):   # shell with leaves and scrolls
    for a in np.linspace(-1.15,1.15,9): leaf_(m,F,u,v,.42*k*(1-.12*abs(a)),math.pi/2+a,.055*k,d)
    ball(m,F(u,v,d*.9),.075*k)
    for s in(-1,1): scroll(m,F,u+s*.36*k,v-.02,.17*k,math.pi*.5 if s>0 else math.pi*.5,s,1.1,.045*k,d*.8); leaf_(m,F,u+s*.42*k,v+.10*k,.42*k,(math.pi if s<0 else 0)-s*.35,.06*k,d); leaf_(m,F,u+s*.20*k,v-.10*k,.32*k,-math.pi/2+s*.8,.05*k,d)
def drop(m,F,u,v,k=1.,d=.05):   # small carved pendant between panels
    scroll(m,F,u-.09*k,v,.10*k,0,-1,1.,.035*k,d); scroll(m,F,u+.09*k,v,.10*k,0,1,1.,.035*k,d); [leaf_(m,F,u,v-.08*k-j*.15*k,.24*k,-math.pi/2+q,.05*k,d) for j,q in((0,-.5),(0,.5),(1,-.4),(1,.4),(2,0))]
def curve(u0,u1,v0,v1,h=.42,n=6):   # serpentine-topped panel outline, counter-clockwise
    c=(u0+u1)/2; w=(u1-u0)/2; top=crom([(u1,v1-h),(u1-.02*w,v1-h*.62),(u1-.18*w,v1-h*.42),(u1-.42*w,v1-h*.40),(u1-.70*w,v1-h*.12),(c,v1),(u0+.70*w,v1-h*.12),(u0+.42*w,v1-h*.40),(u0+.18*w,v1-h*.42),(u0+.02*w,v1-h*.62),(u0,v1-h)],3); return [(u0+.10,v0),(u0,v0+.10)][::-1][:0]+[(u0,v0),(u1,v0)]+[tuple(p) for p in top]
def panel(F,u0,u1,v0,v1,h=.42,cr=1.,d=0.,m='mould',inner=.13):
    P=curve(u0,u1,v0,v1,h); tube(m,[F(*p,d+.035) for p in P+[P[0]]],.05,6,cap=False); a,b=u0+inner,u1-inner
    if inner: Q=curve(a,b,v0+inner,v1-inner*1.1,h); tube(m,[F(*p,d+.02) for p in Q+[Q[0]]],.022,5,cap=False)
    if cr: crest('carve',F,(u0+u1)/2,v1-.02,cr,d+.07)
def flat(F,a,b,c,e,d=0.,m='mould'): frame(m,F,a,b,c,e,[(0,d),(0,d+.045),(.045,d+.05),(.09,d+.02),(.11,d)])
def cornice(F,u0,u1): 
    for z0,z1,q in((HC-.62,HC-.54,.06),(HC-.36,HC-.24,.12),(HC-.24,HC-.12,.24),(HC-.12,HC,.36)): slab('mould',F,u0,u1,z0,z1,0,q)
def base(F,u0,u1): slab('mould',F,u0,u1,0,.55,0,.09); slab('mould',F,u0,u1,.55,.64,0,.12)
def dado(F,u0,u1): slab('mould',F,u0,u1,2.75,2.84,0,.07); slab('mould',F,u0,u1,2.84,2.92,0,.12)
def sconce(F,u,v,e=70,arms=3):
    for a in((-1,0,1) if arms==3 else (-1,1)): p=[F(u,v-.45,.06),F(u+a*.18,v-.50,.26),F(u+a*.42,v-.38,.40),F(u+a*.46,v-.05+(.22 if a==0 else 0),.42)]; tube('gilt',crom([tuple(q) for q in p],4),.035,6); q=p[-1]; lathe('gilt',[(0,0),(.09,0),(.11,.05),(.04,.07),(0,.07)],q,10); lathe('lace',[(0,.07),(.03,.07),(.03,.30),(0,.30)],q,8); lathe('shade',[(.20,.24),(.09,.50),(.07,.50),(.18,.24)],q,16); 
    [leaf_('gilt',F,u,v-.45,l,a,.07,.07) for l,a in((.55,math.pi/2),(.38,math.pi/2+.6),(.38,math.pi/2-.6),(.62,-math.pi/2),(.40,-math.pi/2+.6),(.40,-math.pi/2-.6))]; ball('gilt',F(u,v-.45,.07),.10); lamp(*F(u,v+.05,.85),e,(1,.76,.50),.22)
# ---------------- room shell
for a,b in((0,8),(8,Y1)): rect('carpet',lambda u,v,d:(u,v,0.),0,X1,a,b,sc=(4,4))
rect('wall',lambda u,v,d:(u,v,HC),0,X1,0,Y1,sc=(6,6)); 
WIN=[(1.35,3.95),(8.05,10.65)]; WZ=(3.45,7.05)
W0=WX(0,1); W1=WX(X1,-1); WO=WY(Y1,-1); WI=WY(0,1); DE=(1.2,3.9,.03,6.9); DB=(9.95,12.35,.03,6.9)   # passage door in the inner wall, bathroom door in the bed wall
rect('wall',W0,0,Y1,0,HC,sc=(6,6)); rect('wall',W1,0,Y1,0,HC,sc=(6,6)); wallr('wall',WI,0,X1,0,HC,[],sc=(6,6)); wallr('wall',WO,0,X1,0,HC,[(a,b,*WZ) for a,b in WIN],sc=(6,6))
for F,u0,u1 in((W0,0,Y1),(W1,0,Y1),(WO,0,X1),(WI,0,X1)): cornice(F,u0,u1)
BP_=[(-.58,0),(-.58,-.07),(-.50,-.11),(-.42,-.12),(-.42,-.30),(-.36,-.33),(-.34,-.40),(-.26,-.43)]; BP_=BP_+[(-x,z) for x,z in BP_[::-1]]
for x in(3.3,6.5,9.7): grid('mould',[[(x+p,y,HC+z) for p,z in BP_] for y in np.linspace(0,Y1,18)],[[(0,0)]*len(BP_)]*18)   # ceiling beams running out to the windows
def door(F,a,b,z0,z1,knob):
    slab('wall',F,a,b,z0,z1,-.02,.035) if 0 else rect('mould',F,a,b,z0,z1,.03); frame('mould',lambda u,v,d:F(u,max(v,.012),d),a-.02,b+.02,z0-.02,z1+.02,[(0,.03),(0,.13),(-.10,.17),(-.24,.12),(-.24,0)]); panel(F,a+.35,b-.35,2.75,z1-.35,.40,.8,.03); flat(F,a+.35,b-.35,.45,2.45,.03); drop('carve',F,(a+b)/2,3.55,-.8 if 0 else .8,.07); k=a+.17 if knob<0 else b-.17; ball('gilt',F(k,3.15,.16),.09); [leaf_('gilt',F,k,3.15,.34,q,.05,.06) for q in(math.pi/2,-math.pi/2)]; flat(F,a+.05,b-.05,7.25,HC-.72); crest('carve',F,(a+b)/2,7.50,.62,.06)
door(WI,*DE,1); door(W1,*DB,-1)
# bed wall and the others: tall panels with carved tops, pendants between
for F,Ps,Ds in((W1,((.4,2.55),(3.0,6.2),(6.65,9.45)),(2.78,6.42)),(W0,((.4,2.9),(3.4,5.9),(6.4,8.9),(13.7,16.5)),(3.15,6.15,9.15,13.45)),(WI,((4.6,7.0),(7.5,9.9),(10.4,12.6)),(4.35,7.25,10.15))):
    for a,b in Ps: panel(F,a,b,3.15,7.75,.5,1.); flat(F,a,b,.85,2.55)
    for u in Ds: drop('carve',F,u,7.45,1.)
    
for a,b in((0,9.7),(12.6,Y1)): dado(W1,a,b); base(W1,a,b)
base(W0,0,Y1); base(WO,0,X1); base(WI,4.15,X1); base(WI,0,.95)
dado(W0,0,Y1); dado(WI,4.15,X1); dado(WI,0,.95)
panel(WO,4.75,7.25,3.15,7.75,.5,1.15); flat(WO,4.75,7.25,.85,2.55); [drop('carve',WO,u,7.45,1.05) for u in(4.42,7.58)]; sconce(WO,6.,5.35,60)
for a,b in WIN: flat(WO,a-.1,b+.1,.85,2.95)
sconce(W1,2.78,5.4,85); sconce(W1,6.42,5.4,85) if 0 else None; sconce(W0,9.15,5.3,55,2); sconce(W0,13.45,5.3,55,2)
# ---------------- windows with arched heads and draped curtains
for a,b in WIN:
    c=(a+b)/2; jamb('sash',WO,a,b,*WZ,0,-.75,sill=True); 
    P=[(a,WZ[0]),(b,WZ[0])]+[(c+(b-a)/2*math.cos(t),WZ[1]-.62+.62*math.sin(t)**.8) for t in np.linspace(0,math.pi,17)]; tube('mould',[WO(*p,.07) for p in P+[P[0]]],.10,8,cap=False); 
    for s in(-1,1): Q=[(c+s*(b-a)/2,WZ[1]),(c,WZ[1])]+[(c+s*(b-a)/2*math.cos(t),WZ[1]-.62+.62*math.sin(t)**.8) for t in np.linspace(math.pi/2,0,9)]; add('mould',[WO(*p,.02) for p in Q],[tuple(range(len(Q)))[::s]],[[(0,0)]*len(Q)])
    crest('carve',WO,c,WZ[1]+.10,1.35,.12); frame('sash',WO,a,b,*WZ,[(0,-.62),(0,-.5),(-.14,-.5),(-.14,-.62)][::-1]) ; [tube('sash',[WO(a,z,-.56),WO(b,z,-.56)],.05,6) for z in(5.3,)]
    for s in(-1,1):   # curtain: gathered at the head, tied back low at the side
        x0=c+s*(b-a)/2; hw=(b-a)/2; Gd=[]; top=lambda e:WZ[1]-.66+.62*max(0.,1-(1-min(1.,e/hw))**2)**.4
        for i in range(29):
            t=i/28; reach=np.interp(t,[0,.12,.30,.52,.66,.75,.88,1],[1.30,1.26,1.10,.70,.34,.30,.42,.48]); row=[]
            for q in np.linspace(0,1,25): e=reach*q; z1=top(max(.02,1.30*q)); row.append(WO(x0-s*(e+.02),z1+(WZ[0]+.06-z1)*t,-.12+.05*math.sin(q*30+t*2)*(1-.3*t)))
            Gd.append(row)
        grid('curt',Gd,[[(q*1.2,t*2.2) for q in np.linspace(0,1,25)] for t in np.linspace(0,1,29)]); tube('gilt',[WO(x0-s*q,4.22+.08*math.sin(q*8),-.03) for q in np.linspace(-.02,.34,6)],.035,5)
# ---------------- soft things
def mattress(m,x0,x1,y0,y1,z0,z1,lump=.04,nx=23,ny=13):
    U=np.linspace(0,1,nx); V=np.linspace(0,1,ny); R=rs.random((nx,ny)); P=[]
    for i,u in enumerate(U): P.append([(x0+(x1-x0)*u,y0+(y1-y0)*v,z0+(z1-z0)*(e:=min(1,14*min(u,1-u))**.5*min(1,8*min(v,1-v))**.5)+lump*(R[i,j]-.5)*e) for j,v in enumerate(V)])
    grid(m,P,[[(p[0]/2,p[1]/2) for p in r] for r in P])
def pillow(m,cx,cy,z,w,l,h,tilt=0.):
    n=17; P=[];Q=[]
    for i in range(n):
        r=[];q=[]
        for j in range(n): a,b=i/8-1,j/8-1; e=max(0,1-a**4)**.55*max(0,1-b**4)**.55; k=1+.07*abs(a*b)**3; x,y=cx+a*w/2*k,cy+b*l/2*k; z_=z+tilt*(a+1)*w*.5; wr=.03*math.sin(a*8+b*5)*(1-e); r.append((x-tilt*.3*h*e,y,z_+h*.62*e+wr)); q.append((x,y,z_-h*.35*e))
        P.append(r);Q.append(q)
    U=[[(i/8,j/8) for j in range(n)] for i in range(n)]; grid(m,P,U); grid(m,Q,U,flip=True)
def extr(m,F,P,d0,d1,uvs=None,sc=(1.5,3.),edge=False):   # shaped board
    if not isinstance(P[0],tuple): P=[tuple(p) for p in P]
    n=len(P); V=[F(*p,d) for d in(d0,d1) for p in P]; add(m,V,[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],[[(p[0]/sc[0],p[1]/sc[1]) for p in P[::-1]],[(p[0]/sc[0],p[1]/sc[1]) for p in P]]+([[(0,0),(.1,0),(.1,.1),(0,.1)]]*n if not edge else [[(a/sc[0],0),(b/sc[0],0),(b/sc[0],(d1-d0)/sc[1]),(a/sc[0],(d1-d0)/sc[1])] for a,b in [(sum(math.dist(P[j],P[j+1]) for j in range(i)),sum(math.dist(P[j],P[(j+1)%n]) for j in range(i+1))) for i in range(n)]]))
def cab(F0,p,q,m='wal2',w=.11): # cabriole leg from p (top) to q (foot)
    p,q=np.array(p,float),np.array(q,float); o=np.array(F0,float); tube(m,crom([tuple(p),tuple(p*.75+q*.25+o*.16),tuple(p*.4+q*.6-o*.03),tuple(p*.1+q*.9+o*.02),tuple(q+o*.13)],4),[w*k for k in np.interp(np.linspace(0,1,17),[0,.3,.7,.9,1],[1.,1.05,.5,.45,.7])],8)
def bed(y0,W=3.25):
    x0,x1=5.9,12.72; y1=y0+W; c=(y0+y1)/2
    H=lambda u,v,d:(x1-d,u,v); FT=lambda u,v,d:(x0+d,u,v)
    # headboard: high shaped back with a padded panel, wings curving forward
    hb=[(y0,.55),(y1,.55),(y1,3.15)]+[tuple(p) for p in crom([(y1,3.15),(y1-.10,3.75),(y1-.55,4.05),(y1-.85,4.45),(c+.35,4.95),(c,5.05),(c-.35,4.95),(y0+.85,4.45),(y0+.55,4.05),(y0+.10,3.75),(y0,3.15)],3)][1:]; extr('burr',H,hb,-.16,0.); tube('wal2',[H(*p,-.02) for p in hb[2:]],.10,8); ip=[(c+(p[0]-c)*.66,2.4+(p[1]-2.4)*.78) for p in hb[2:]]; extr('tap',H,[(ip[-1][0],2.2),(ip[0][0],2.2)]+ip,.0,.05,sc=(1.6,1.6)); tube('gilt',[H(*p,.06) for p in ip],.030,6); crest('wal2',H,c,5.05,.95,.06)
    for y,s in((y0,1),(y1,-1)):   # wings
        G=lambda u,v,d,y=y,s=s:(x1-u,y-s*d,v); P=[(0,1.2),(.95,1.2)]+[tuple(p) for p in crom([(.95,1.2),(.80,1.75),(.98,2.25),(1.02,2.75),(.72,3.20),(.40,3.35),(.10,3.55),(0,3.75)],3)][1:]; extr('burr',G,P,-.05,.09); tube('wal2',[G(*p,.02) for p in P[1:]],.075,8); scroll('gilt',G,.68,2.80,.20,.6,1,1.2,.03,.10); leaf_('gilt',G,.45,2.3,.6,1.9,.09,.10)
    # footboard, framed panel; side rails with a serpentine edge
    fb=[(y0,.75),(y1,.75),(y1,2.55)]+[tuple(p) for p in crom([(y1,2.55),(y1-.12,2.82),(y1-.6,2.90),(c,3.12),(y0+.6,2.90),(y0+.12,2.82),(y0,2.55)],3)][1:]; extr('burr',FT,fb,-.07,.09); tube('wal2',[FT(*p,.0) for p in fb[2:]],.11,8); e=[(c+(p[0]-c)*.80,1.7+(p[1]-1.7)*.80) for p in fb]
    for d in(-.09,.11): add('pad',[FT(*p,d) for p in e],[tuple(range(len(e)))],[[(0,0)]*len(e)]); tube('gilt',[FT(*p,d) for p in e+[e[0]]],.032,6,cap=False)
    crest('wal2',lambda u,v,d:(x0-d,u,v),c,3.12,.6,.08)
    for y,s in((y0,1),(y1,-1)): 
        tube('wal2',[(x0,y,2.55),(x0,y,.8)],.12,8); cab((-1,-s*.5,0),(x0,y,.85),(x0,y,.03),w=.15); cab((1,0,0),(x1-.12,y,.7),(x1-.12,y,.03),w=.13); G=lambda u,v,d,y=y,s=s:(x0+u,y-s*d,v); L=x1-x0; P=[(0,1.62),(0,.95)]+[tuple(p) for p in crom([(0,.95),(.5,.70),(1.2,.86),(L/2-.7,.98),(L/2,.80),(L/2+.7,.98),(L-1.2,.86),(L-.4,.72),(L,.80)],3)][1:]+[(L,1.62)]; extr('walnut',G,P[::-1],-.06,.06,sc=(3.,1.5)); tube('gilt',[G(*p,.07) for p in P[1:-1]],.025,5); drop('gilt',G,L/2,1.28,.7,.07); [scroll('gilt',G,u,1.15,.16,.5,q,1.1,.025,.07) for u,q in((L/2-.55,-1),(L/2+.55,1),(.6,1),(L-1.4,-1))]
    mattress('linen',x0+.12,x1-.05,y0+.08,y1-.08,1.5,2.32); 
    # bedspread: one cloth over the top and down both sides, in soft folds
    A,rr,D=W/2+.03,.15,.86; xa,xb=x0+.22,x1-2.1; sec=[(A*t,0.,0.) for t in np.linspace(0,1,9)]+[(A+rr*math.sin(t),-rr*(1-math.cos(t)),0.) for t in np.linspace(0,math.pi/2,6)[1:]]+[(A+rr,-rr-D*t,t) for t in np.linspace(0,1,8)[1:]]
    sec=[(-h,z,t) for h,z,t in sec[:0:-1]]+sec; U=np.linspace(0,1,73); ph=y0*1.7; P=[];Q=[]
    for h,z,t in sec:
        sg=1 if h>0 else -1; top=max(0.,1-(abs(h)/A)**4); r=[];q=[]
        for u in U:
            fo=(.5+.5*math.sin(u*38+sg*1.3+ph+math.sin(u*9+ph)*1.6))*t**.8; en=1-(1-min(1,u/.05))**2; eh=1-(1-min(1,(1-u)/.03))**2
            r.append((xa+(xb-xa)*u,c+h+sg*(.11*fo+.04*t),2.47+z-.05*(1-en)-.05*(1-eh)+top*(.018*math.sin(h*3.1+u*11+ph)+.012*math.sin(u*27-h*2.))-.035*fo*t)); q.append((u*2.6,(h if t==0 else sg*(abs(h)+D*t))/1.6))
        P.append(r);Q.append(q)
    grid('linen',P,Q,flip=True)
    pillow('linen',x1-1.05,c,2.42,1.55,2.5,.75,.42)
bed(1.15); bed(5.35)
# ---------------- wardrobe with the washstand in its open middle, outboard corner of the bed wall
def wardrobe():
    F=lambda u,v,d:(X1-d,u,v); y0,y1=12.95,16.9; D=1.95; H1=7.25
    def body(a,b,z0,z1,dd): box('walnut',X1-dd,X1,a,b,z0,z1)
    body(y0,14.25,.35,H1,D); body(15.95,y1,.35,H1-.65,1.45); body(14.25,15.95,.35,2.75,1.75); body(14.25,15.95,5.35,H1+.05,1.55); box('burr',X1-.12,X1,14.25,15.95,2.75,5.35)
    box('wal2',X1-D-.10,X1,y0-.10,14.33,H1,H1+.18); box('wal2',X1-D-.18,X1,y0-.18,14.38,H1+.18,H1+.30); box('wal2',X1-1.55,X1,15.87,y1,H1-.65,H1-.50); box('wal2',X1-D-.04,X1,y0-.04,14.29,.22,.45); box('wal2',X1-1.80,X1,14.25,y1,.22,.45); [ball('wal2',(X1-d,y,.13),(.14,.14,.13)) for d,y in((D-.1,y0+.1),(D-.1,14.1),(1.6,15.9),(.2,y0+.1))]
    panel(F,y0+.18,14.07,.85,6.85,.45,.6,D,'wal2',.09); poly('burr',F,curve(y0+.24,14.01,.92,6.78,.45),D+.012,(1.5,3)); panel(F,16.08,y1-.1,.85,6.25,.4,0,1.45,'wal2',.08); poly('burr',F,curve(16.13,y1-.15,.92,6.18,.4),1.462,(1.5,3))
    for a,b in((14.38,15.06),(15.14,15.82)): panel(F,a,b,5.5,7.0,.35,0,1.55,'wal2',.07); poly('burr',F,curve(a+.04,b-.04,5.55,6.95,.35),1.562,(1.5,3)); flat(F,a,b,.65,2.4,1.75,'wal2')
    ct=[(14.2,H1+.05),(16.,H1+.05)]+[tuple(p) for p in crom([(16.,H1+.05),(15.9,H1+.32),(15.5,H1+.42),(15.1,H1+.72),(14.7,H1+.42),(14.3,H1+.32),(14.2,H1+.05)],3)][1:]; extr('walnut',F,ct,1.40,1.62); tube('wal2',[F(*p,1.64) for p in ct[2:]],.06,6); crest('wal2',F,15.1,H1+.62,.7,1.66); [ball('gilt',F(u,3.6,D+.05),.05) for u in(14.0,)]
    Gs=lambda u,v,d:(X1-u,y0-d,v); flat(Gs,.2,D-.2,.8,6.9,0.,'wal2')     # side panel seen from the beds
    slab('marble',F,14.2,16.,2.75,2.87,0,1.95); slab('marble',F,14.27,15.93,2.87,3.15,.12,.2); cx,cd=15.1,1.05
    lathe('china',[(.74,.06),(.78,.05),(.78,.02),(.70,.02),(.60,-.12),(.35,-.36),(0,-.42)],F(cx,2.90,cd),28); [(lathe('steel',[(0,0),(.09,0),(.06,.22),(0,.22)],F(cx+q,2.87,.33),10),tube('steel',[F(cx+q,3.09,.33),F(cx+q,3.12,.62),F(cx+q,3.0,.66)],.035,6),tube('steel',[F(cx+q-.10,3.14,.33),F(cx+q+.10,3.14,.33)],.025,5)) for q in(-.24,.24)]
    rect('mirror',F,14.45,15.75,3.35,5.2,.13); frame('gilt',F,14.45,15.75,3.35,5.2,[(0,.13),(0,.17),(-.06,.17),(-.06,.12)][::-1]); 
    for u,h,m in((14.42,.62,'glassv'),(15.78,.55,'glassv'),(15.62,.36,'china')): lathe(m,[(0,0),(.13,0),(.16,h*.45),(.06,h*.75),(.08,h),(0,h)],F(u,2.88,.55),14)
    ball('bulb',F(15.1,5.24,.95),(.10,.10,.10)); lamp(*F(15.1,5.05,1.),14,(1,.80,.56),.1)
wardrobe()
# ---------------- sofa under the windows
def sofa():
    x0,x1=1.05,6.85; y=Y1-.25; F=lambda u,v,d:(u,y-d,v); c=(x0+x1)/2
    bk=[(x0,1.6),(x1,1.6),(x1,3.0)]+[tuple(p) for p in crom([(x1,3.0),(x1-.2,3.32),(x1-1.2,3.42),(c+.6,3.44),(c,3.62),(c-.6,3.44),(x0+1.2,3.42),(x0+.2,3.32),(x0,3.0)],4)][1:]; extr('tap',F,bk,0.,.32,sc=(1.6,1.6)); tube('wal2',[F(*p,.18) for p in bk[2:]],.10,8); crest('wal2',F,c,3.66,.7,.30)
    n=33; grid('tap',[[(x0+(x1-x0)*i/(n-1),y-.25-d,1.35+(.42*min(1,8*min(i/(n-1),1-i/(n-1)))**.4*h)) for d,h in((0,1.),(.6,1.05),(1.3,1.05),(1.75,.96),(1.95,.72),(2.0,.25),(2.0,-.15))] for i in range(n)],[[((x1-x0)*i/(n-1)/1.6,d/1.6) for d in(0,.6,1.3,1.8,2.1,2.5,2.8)] for i in range(n)])
    P=[(x0,1.38),(x0,1.12)]+[tuple(p) for p in crom([(x0,1.12),(x0+.5,1.02),(x0+1.4,1.14),(c-.5,1.12),(c,.94),(c+.5,1.12),(x1-1.4,1.14),(x1-.5,1.02),(x1,1.12)],3)][1:]+[(x1,1.38)]; extr('walnut',F,P[::-1],2.12,2.28,sc=(3,1.5)); drop('gilt',F,c,1.2,.5,2.30)
    for x,s in((x0,-1),(x1,1)):
        tube('wal2',crom([(x,y-.2,2.85),(x+s*.10,y-.7,2.72),(x+s*.14,y-1.4,2.55),(x+s*.12,y-1.85,2.42),(x+s*.02,y-1.95,2.15),(x,y-1.75,1.7),(x,y-2.0,1.3)],4),.095,8); ball('wal2',(x+s*.10,y-1.88,2.40),.14); box('wal2',min(x,x-s*.1),max(x,x-s*.1),y-2.2,y-.2,1.1,1.42)
        cab((s*.6,-1,0),(x,y-2.15,1.2),(x,y-2.15,.03),w=.13); cab((0,1,0),(x,y-.25,1.2),(x,y-.15,.03),w=.11)
    cab((0,-1,0),(c,y-2.18,1.05),(c,y-2.18,.03),w=.12)
sofa()
# ---------------- round table, chair, dressing table
def rtable(x,y,r=.95,z=2.35):
    lathe('wal2',[(0,z-.1),(r-.06,z-.1),(r,z-.04),(r,z),(r-.05,z+.03),(r-.08,z+.03)],(x,y,0),36); lathe('marble',[(0,.03),(r-.08,.03)],(x,y,z),36,uv=None); lathe('walnut',[(r-.16,z-.36),(r-.12,z-.1)],(x,y,0),36); [cab((math.cos(a),math.sin(a),0),(x+(r-.16)*math.cos(a),y+(r-.16)*math.sin(a),z-.14),(x+(r-.05)*math.cos(a),y+(r-.05)*math.sin(a),.03),w=.095) for a in np.arange(4)*math.pi/2+.785]
rtable(8.0,13.1,.85)
def chair(x,y,deg):
    a=math.radians(deg); F=lambda u,v,d:(x+u*math.cos(a)-d*math.sin(a),y+u*math.sin(a)+d*math.cos(a),v)   # d to the front
    n=17; grid('tap',[[F(-.75+1.5*i/16,1.42+.26*min(1,6*min(i/16,1-i/16))**.5*min(1,6*min(j/12,1-j/12)+.25)**.5,-.72+1.5*j/12) for j in range(13)] for i in range(n)],[[(i/16*.95,j/12*.95) for j in range(13)] for i in range(n)]); C=[(-.78,-.75),(.78,-.75),(.85,.80),(-.85,.80)]; [extr('walnut',(lambda p,q:lambda u,v,d:tuple(np.array(F(p[0]+(q[0]-p[0])*u,v,p[1]+(q[1]-p[1])*u))))(p,q),[(0,1.18),(.5,1.27),(1,1.18),(1,1.46),(0,1.46)],0,.0) if 0 else tube('wal2',[F(p[0],1.38,p[1]),F(q[0],1.38,q[1])],.095,6) for p,q in zip(C,C[1:]+C[:1])]
    [cab(np.array(F(u*.6,0,d*.6))-np.array(F(0,0,0)),F(u,1.36,d),F(u,.03,d*1.06),w=.10) for u,d in C]
    B_=[(-.62,1.95),(.62,1.95)]+[tuple(p) for p in crom([(.62,1.95),(.70,2.7),(.58,3.25),(0,3.48),(-.58,3.25),(-.70,2.7),(-.62,1.95)],4)][1:-1]; L=lambda u,v,d:F(u,v,-.80-.16*(v-1.4)+d); extr('pad',L,B_,-.05,.09); tube('wal2',[L(*p,.02) for p in B_+[B_[0]]],.085,8,cap=False); [tube('wal2',[F(s*.72,1.4,-.75),L(s*.60,2.0,.02)],.08,7) for s in(-1,1)]; crest('wal2',L,0,3.50,.42,.11)
chair(4.35,12.3,62)
def dressing():
    F=lambda u,v,d:(d,u,v); y0,y1=9.7,12.9; c=(y0+y1)/2; D=1.75
    slab('walnut',F,y0,y1,2.42,2.52,.02,D+.05); tube('wal2',[F(y0,2.47,.05),F(y0,2.47,D+.05),F(y1,2.47,D+.05),F(y1,2.47,.05)],.07,6); 
    for a,b in((y0+.08,y0+1.0),(y1-1.0,y1-.08)): box('walnut',.05,D-.05,a,b,1.35,2.42); [(flat(F,a+.08,b-.08,z,z+.42,D-.05,'wal2'),ball('gilt',F((a+b)/2,z+.21,D+.05),.05)) for z in(1.43,1.93)]
    box('walnut',.05,D-.05,y0+1.0,y1-1.0,1.95,2.42); flat(F,y0+1.08,y1-1.08,2.0,2.36,D-.05,'wal2'); crest('wal2',F,c,2.12,.32,D)
    [cab((0.7 if d>1 else -.3,s*.7,0),F(u,1.4,d),F(u,.03,d),w=.12) for u,s in((y0+.14,-1),(y1-.14,1)) for d in(D-.12,.16)]
    mr=[(c-.85,2.95),(c+.85,2.95)]+[tuple(p) for p in crom([(c+.85,2.95),(c+.95,4.2),(c+.85,5.3),(c+.4,5.75),(c,5.95),(c-.4,5.75),(c-.85,5.3),(c-.95,4.2),(c-.85,2.95)],4)][1:-1]; add('mirror',[F(*p,.36) for p in mr],[tuple(range(len(mr)))],[[(0,0)]*len(mr)]); extr('wal2',F,mr,.22,.35); tube('wal2',[F(*p,.36) for p in mr+[mr[0]]],.10,8,cap=False); tube('gilt',[F(c+(p[0]-c)*.93,4.4+(p[1]-4.4)*.95,.41) for p in mr+[mr[0]]],.025,5,cap=False); crest('wal2',F,c,5.98,1.,.40)
    for s in(-1,1): tube('wal2',crom([F(c+s*1.05,2.52,.4),F(c+s*1.12,3.1,.4),F(c+s*1.02,3.9,.4),F(c+s*1.08,4.5,.4)],4),.07,8); ball('gilt',F(c+s*1.08,4.55,.4),.10)
    lathe('glassv',[(0,0),(.12,0),(.15,.16),(.05,.28),(.05,.36),(0,.36)],F(c-1.05,2.52,1.1),14); lathe('glassv',[(0,0),(.09,0),(.11,.14),(.04,.22),(.05,.30),(0,.30)],F(c-.78,2.52,1.25),12); slab('gilt',lambda u,v,d:F(u,v,d),c+.45,c+1.05,2.52,2.56,.95,1.35); ball('china',F(c+.75,2.62,1.15),(.13,.18,.06))
dressing()
def fan(x,y): lathe('gilt',[(0,0),(.30,0),(.30,-.05),(.12,-.12),(0,-.12)],(x,y,HC),16); tube('gilt',[(x,y,HC),(x,y,HC-.5)],.04,6); ball('bulb',(x,y,HC-.62),(.15,.15,.17)); lathe('shade',[(.12,-.42),(.36,-.70),(.34,-.70),(.10,-.42)],(x,y,HC),18); lamp(x,y,HC-1.0,240,(1,.80,.56),.25)
fan(4.9,10.6); fan(8.1,4.0) if 0 else lamp(4.9,3.2,HC-1.0,120,(1,.80,.56),.3)
# daylight from the windows
for a,b in WIN: lamp((a+b)/2,Y1+.62,5.2,260,(.86,.93,1.),2.4,'AREA',h=3.4,to=((a+b)/2,0,3.2))
eyes=[(x,y,z) for x in(1.5,3,4.8) for y in(1.5,4,7,10.5,13.8) for z in(1.4,3,5.2,7.6)]+[(x,y,z) for x in(7.5,10) for y in(.6,4.9,9.2,11.2,13.4) for z in(1.,3.4,5.6,7.8)]+[(8.6,14.6,4.),(8.8,15.8,3.),(8.6,14.6,6.6),(12.,10.6,4.8),(6.,16.,6.),(6,16,4.6),(2.6,16.6,5.4),(9.3,16.6,5.4)]
VIEWS=dict(plate=((2.9,.9,5.3),(8.3,15.6,3.5),80),bed=((4.2,11.2,5.3),(10.6,3.6,2.6),74),win=((5.2,8.8,5.2),(5.0,17,4.2),78),ward=((6.6,11.2,5.3),(13,15,4.2),74),dress=((5.8,9.,5.3),(0,11.9,3.9),70),door=((5.2,12.3,5.3),(2.2,0,4.4),70))
if __name__=='__main__': finish('b64',eyes,VIEWS,[(4.6,9.6,4.8)],lambda:walkgrid(0,13,0,17,(4.4,9.6,0),N=4,rad=.66,skip=('curt','lace'),step=.4,layers=1),sky=((.75,.86,1.),.9),res=3072,exposure=.8,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.6),sea=dict(z=-41.5,m=[0,0,-1,0, 0,1,0,0, 1,0,0,0, -8.92,0,0,1]),fog=['#c3d3e0',.00052]))
