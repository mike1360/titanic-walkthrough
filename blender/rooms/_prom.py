"""Pieces shared by the covered promenades (spaces prom, promb, promc). Ship feet.
Repeated pieces of the ship's side are drawn for the starboard side: x = 0 is the inner face of the bulwark plating, +x outboard, z = 0 the deck; the port side turns them through 180 degrees.
Pieces of a house wall are drawn with the wall face at x = 0, +x out to the deck, y along the wall."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
import geo,stairs_lib as SL
from contextlib import contextmanager
hx=SL._hx; W_=lambda k,**a:dict(k=k,**a); pi=math.pi; TS=(8.333,24.)   # planking: 20 planks across the picture, 5 in each
mat('plank',tex='d_plank.jpg',nrm='d_plank_n.png',rough=.72,ns=.7,lm=True,bakecol=(.45,.36,.26)); mat('white',tex='d_steel.jpg',nrm='d_steel_n.png',rough=.42,ns=.5,lm=True,bakecol=(.8,.79,.75)); mat('paint',(.80,.79,.75),.40,web=W_('paint',cut=1.7)); mat('beam',(.80,.79,.75),.42,web=W_('paint',cut=3.2)); mat('head',tex='pm_head.jpg',nrm='pm_head_n.png',rough=.45,ns=.9,lm=True,bakecol=(.79,.77,.70),web=W_('paint'))
mat('margin',tex='pm_teakw.jpg',nrm='pm_teak_n.png',rough=.68,ns=.6,bakecol=(.30,.21,.125),web=W_('wood',cut=4.)); mat('teak',tex='pm_teak.jpg',nrm='pm_teak_n.png',rough=.46,ns=.5,bakecol=(.27,.155,.08),web=W_('wood',cut=2.2)); mat('hand',(.030,.029,.028),.30,web=W_('paint',cut=3.)); mat('railw',tex='pm_teakw.jpg',nrm='pm_teak_n.png',rough=.50,ns=.5,bakecol=(.30,.21,.125),web=W_('wood',cut=4.)); mat('teakv',(.155,.066,.030),.24,web=W_('varnish',cut=2.6)); mat('way',(.055,.053,.050),.55,web=W_('paint',cut=3.5)); mat('joint',(.045,.043,.040),.6,web=W_('iron',cut=4.))
mat('beech',tex='pm_beech.jpg',nrm='pm_beech_n.png',rough=.38,ns=.5,bakecol=(.27,.15,.075),web=W_('wood',cut=2.2)); mat('card',(.78,.74,.62),.7); mat('wire',(.17,.17,.165),.5,.3,web=W_('metal'))
mat('brass',(.70,.50,.24),.26,1.,web=W_('metal')); mat('bronze',(.24,.155,.075),.32,.9,web=W_('metal',cut=2.)); mat('iron',(.035,.034,.033),.5,web=W_('iron')); mat('ring',(.085,.065,.045),.38,.7,web=W_('metal'))
mat('glass',(.035,.05,.06),.06,0,two=True,bakecol=(.05,.05,.05)); mat('pane',(.30,.36,.36),.03,0,alpha=False,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('lead',tex='pm_lead.jpg',rough=.22,bakecol=(.13,.12,.08),web=W_('glaze')); mat('gloom',(.030,.024,.020),.9); mat('ribbed',tex='pm_rib.jpg',rough=.45,bakecol=(.05,.055,.055)); mat('skin',(.3,.27,.22),.9,web=W_('paint',cut=99.))   # skin: unseen second layer that keeps the page's live sun from creeping past thin walls
mat('dish',(1.,.90,.72),.3,emit=1.7); mat('rope',(.50,.44,.33),.9,web=W_('canvas')); mat('cane',tex='pm_cane.png',rough=.6,alpha=True,two=True,bakecol=(.45,.34,.19),web=W_('wood')); mat('cloth',tex='pm_rug.jpg',nrm='pm_rug_n.png',rough=.95,ns=.8,two=False,bakecol=(.10,.10,.08),web=W_('cloth',cut=.7)); mat('clothb',tex='pm_rugb.jpg',nrm='pm_rug_n.png',rough=.95,ns=.8,bakecol=(.07,.05,.06),web=W_('cloth',cut=.7)); mat('sign',tex='pm_sign.jpg',rough=.35,bakecol=(.10,.06,.03)); mat('sea',(.03,.075,.10),.25,web=dict(noexport=1))
FL=lambda z:(lambda u,v,d:(u,v,z+d)); BX=46.3; HD=9.2; BD=8.37   # half breadth, underside of the deck plating, underside of the 10 in beams
SHOW=lambda n,far=False:GRP.__setitem__(0,'i_'+n+('~' if far else '')); MAIN=lambda:GRP.__setitem__(0,'main')
def wall(p,q,out=1):
    """wall face from p to q; d grows to the left of travel (out 1) or to the right (-1)"""
    L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1]*out,t[0]*out); return (lambda u,v,d:(p[0]+t[0]*u+n[0]*d,p[1]+t[1]*u+n[1]*d,v)),L,t,n
LW=lambda u,v,d:(d,u,v)   # the wall of a repeated piece
def fin(m,I,O,y0,y1,b=0.,ends=False):
    """a flat plate standing in the x-z plane between an inboard edge I and an outboard edge O (lists of (x,z), same length), from y0 to y1, its corners taken off by b"""
    I,O=np.array(I,float),np.array(O,float); n=len(I); u=lambda P,Q,y:[(*(p+(q-p)*min(.49,y/max(1e-6,math.dist(p,q)))),) for p,q in zip(P,Q)]; A,B=u(I,O,b),u(O,I,b)
    for y,f in((y0,1),(y1,0)): KEEP.add(CID[0]); grid(m,[[(x,y,z) for x,z in r] for r in(A,B)],[[(z/4,x/2) for x,z in r] for r in(A,B)],flip=not f)
    for E,S,f in((I,A,1),(O,B,0)):
        Y=[(y0,S),(y0+b,E),(y1-b,E),(y1,S)] if b else [(y0,E),(y1,E)]; KEEP.add(CID[0]); grid(m,[[(x,y,z) for x,z in r] for y,r in Y],[[(z/4,y/2) for x,z in r] for y,r in Y],flip=bool(f))
    if ends:
        for k,f in((0,1),(-1,0)): KEEP.add(CID[0]); quad(m,[(I[k][0],y0,I[k][1]),(I[k][0],y1,I[k][1]),(O[k][0],y1,O[k][1]),(O[k][0],y0,O[k][1])][::1 if f else -1],[(0,0)]*4)
def strip(m,P,y0,y1,t,ax='x',caps=True,sc=(4.,2.)):
    """a board of thickness t whose middle line P [(x,z)] lies in the x-z plane, from y0 to y1; the grain follows the line"""
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]*t/2; U,D=P+N,P-N; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]/sc[0]+(y0*.37+P[0][0]*.11)%1; o=(y0*.53)%1; w=(y1-y0)/sc[1]
    for A,B,a,b in((U,U,y0,y1),(D,D,y1,y0),(U,D,y1,y1),(D,U,y0,y0)): KEEP.add(CID[0]); grid(m,[[(x,a,z),(X,b,Z)] for (x,z),(X,Z) in zip(A,B)],[[(l,o),(l,o+(w if a!=b else t/sc[1]))] for l in L])
    if caps:
        for k,f in((0,0),(-1,1)): KEEP.add(CID[0]); quad(m,[(U[k][0],y0,U[k][1]),(U[k][0],y1,U[k][1]),(D[k][0],y1,D[k][1]),(D[k][0],y0,D[k][1])][::1 if f else -1],[(0,0),(w,0),(w,t/2),(0,t/2)])
def bez(pts,k=5): return [tuple(p) for p in crom(pts,k)]
arc=lambda cx,cz,rx,rz,a0,a1,n:[(cx+rx*math.cos(math.radians(a)),cz+rz*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n+1)]
def toward(m,P,UV,v):
    """grid whose front looks towards v, no voting"""
    P=np.asarray(P,float); a=P[1:,:-1]-P[:-1,:-1]; b=P[:-1,1:]-P[:-1,:-1]; n=np.cross(a,b).reshape(-1,3).sum(0); KEEP.add(CID[0]); grid(m,P,UV,flip=bool(n@np.asarray(v,float)<0))
@contextmanager
def outward(n):
    """flat pieces drawn inside all look along n, however small they are; no voting"""
    old=geo.add; n=np.asarray(n,float)
    def f(m,V,F,UV,g=None):
        V=np.asarray(V,float).reshape(-1,3); G=[];U=[]
        for q,u in zip(F,UV):
            a=V[list(q)]; k=np.cross(np.roll(a,-1,0),np.roll(a,-2,0)).sum(0) if len(q)>4 else np.cross(a[1]-a[0],a[2]-a[0])+(np.cross(a[2]-a[0],a[3]-a[0]) if len(q)>3 else 0); r=float(k@n)<0; G.append(tuple(q)[::-1] if r else tuple(q)); U.append(list(u)[::-1] if r else u)
        KEEP.add(CID[0]); old(m,V,G,U,g)
    geo.add=f
    try: yield
    finally: geo.add=old
def _faces(f):
    """flat pieces on a wall always look towards growing d, whatever the vote says"""
    def g(m,F,*a,**k):
        n=np.subtract(F(.5,.5,1.),F(.5,.5,0.))
        with outward(n): return f(m,F,*a,**k)
    g.__doc__=f.__doc__; return g
rect,wallr,poly,around=map(_faces,(rect,wallr,poly,around))
# ================= the ship's side
def post(far=False,foot=True,knee=True,xo=-.03,hd=HD,bd=BD,hw=.16):
    """pillar over the bulwark with its curved knee under the beam and its bracket foot (Browne, Titanic, 11 April 1912). hd, bd: undersides of plating and beams; hw: half its width along the ship"""
    K=arc(-1.46,bd-1.02,1.0,1.02,0,90,3 if far else 7) if knee else [(-.46,bd)]; I=[(-.46,3.5)]+K+([(-1.46,hd)] if knee else []); I=[(x,min(z,hd-.015)) for x,z in I]; O=[(xo,z) for x,z in I]; fin('paint',I,O,-hw,hw,0. if far else min(.055,hw*.35))
    if foot:
        E=[(-.46,3.45),(-.47,2.5),(-.56,1.7),(-.76,.95),(-1.05,.35),(-1.24,0)]; fin('paint',E,[(-.014,z) for x,z in E],-.025,.025)
        if not far: strip('paint',E,-.19,.19,.045,caps=False)
        else: quad('paint',[(-.46,-.19,3.45),(-.46,.19,3.45),(-1.05,.19,.35),(-1.05,-.19,.35)],[(0,0)]*4)
def stay(far=False):
    """plate stay of the bulwark, one at every frame between the pillars"""
    E=[(-.02,3.30),(-.16,3.16),(-.27,2.96),(-.31,2.7),(-.31,0)]; E=E if not far else [E[0],E[2],E[4]]; fin('paint',E,[(-.014,z) for x,z in E],-.018,.018); strip('paint',E,-.105,.105,.04,caps=False)
CAP=[(-.42,-.02),(-.44,-.09),(-.40,-.165),(-.28,-.19),(.10,-.19),(.17,-.15),(.19,-.08),(.15,-.02),(.02,.0),(-.28,.0)]   # section of the teak rail on the bulwark, x inboard negative, its top at 0
def sash(far=False,hw=1.29,z0=3.80,h=3.08,down=False):
    """one window of the forward screen: lining, bead and pale sill, bronze sash with one clear light, guide rod with its knob, socket for the loose handle. The casing round it belongs to the main shape"""
    F=lambda u,v,d:(-.13-d,-u,v); z1=z0+h
    jamb('paint',F,-hw,hw,z0,z1,.0,-.31,True)
    if far: (frame('bronze',F,-hw,hw,z0,z1,[(0,-.10),(.11,-.10)]),rect('pane',F,-hw+.1,hw-.1,z0+.1,z1-.1,-.12)) if not down else slab('bronze',F,-hw,hw,z0,z0+.10,-.16,-.05); return
    frame('paint',F,-hw,hw,z0,z1,[(-.16,0),(-.16,.03),(-.12,.045),(-.03,.045),(0,.02),(0,0)]); slab('paint',F,-hw-.2,hw+.2,z0-.085,z0-.005,0,.17)
    if down: slab('bronze',F,-hw,hw,z0-.01,z0+.115,-.16,-.05); [slab('bronze',F,*sorted((k*hw,k*(hw-.035))),z0+.1,z1,-.17,-.045,turn=True) for k in(-1,1)]; slab('bronze',F,-hw,hw,z1-.035,z1,-.17,-.045)
    else: frame('bronze',F,-hw,hw,z0,z1,[(0,-.05),(.03,-.05),(.045,-.07),(.12,-.07),(.135,-.09),(.135,-.16)]); rect('pane',F,-hw+.13,hw-.13,z0+.13,z1-.13,-.12)
    tube('bronze',[F(-hw-.075,z0+.10,.10),F(-hw-.075,z1-.05,.10)],.022,6); [ball('bronze',F(-hw-.075,z,.10),.045,n=4,m=6) for z in(z0+.10,z1-.05)]; [slab('bronze',F,-hw-.115,-hw-.035,z-.03,z+.03,0,.10) for z in(z0+.45,z1-.45)]
    slab('bronze',F,hw+.05,hw+.24,z0+.50,z0+.82,0,.028); P=[F(hw+.145+.055*math.cos(a),z0+.66+.055*math.sin(a),.028) for a in np.linspace(0,2*pi,9)]; Q=[F(hw+.145+.055*math.cos(a),z0+.66+.055*math.sin(a),.085) for a in np.linspace(0,2*pi,9)]; grid('brass',[P,Q],[[(0,0)]*9]*2); quad('iron',[F(hw+.145+a*.028,z0+.66+b*.028,.086) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,0)]*4); poly('brass',lambda u,v,d:F(u,v,.085),[(hw+.145+.055*math.cos(a),z0+.66+.055*math.sin(a)) for a in np.linspace(0,2*pi,8,endpoint=False)],0)
def crank():
    """the loose handle, standing on its socket: drawn round the socket, +x into the deck"""
    tube('brass',[(0,0,0),(.13,0,0)],.032,8); tube('brass',[(.115,0,0),(.13,.0,-.30)],.022,6); tube('teakv',[(.13,0,-.30),(.36,0,-.30)],.036,8); ball('brass',(.13,0,0),.045,n=4,m=8)
# ================= house side: windows
def _lights(m,F,u0,u1,z0,z1,d,bar=.07,glass='glass'):   # one light in a wooden or bronze sash
    frame(m,F,u0,u1,z0,z1,[(0,d-.05),(0,d+.03),(.02,d+.045),(bar,d+.045),(bar+.02,d+.02),(bar+.02,d-.05)]); rect(glass,F,u0+bar,u1-bar,z0+bar,z1-bar,d)
def wcab(F,w,z0,h,far=False):
    """cabin window: one large light with a narrower one above, brass frame"""
    a,z1=w/2,z0+h; jamb('paint',F,-a,a,z0,z1,0,-.34,True)
    if far: rect('glass',F,-a,a,z0,z1,-.16); rect('gloom',F,-a,a,z0,z1,-.34); frame('brass',F,-a,a,z0,z1,[(0,-.10),(.09,-.10)]); return
    frame('brass',F,-a,a,z0,z1,[(-.10,0),(-.10,.03),(-.07,.05),(0,.045),(.02,0),(.02,-.12)]); zt=z0+h*.74
    for p,q in((z0,zt),(zt,z1)): _lights('brass',F,-a+.02,a-.02,p,q,-.16,.06)
    rect('gloom',F,-a,a,z0,z1,-.34); ball('brass',F(0,z0+.12,-.10),.035,n=4,m=6)
def fan(F,w,z0,h,far=False,nx=3,nz=2,m='teakv',z1=None,hook=False):
    """round-headed window: upright panes below, half-round eye and radiating bars in the head (Olympic A Deck, 1911; Titanic's own in Browne's photograph)"""
    a=w/2; zs=z0+h-a; P=arch(0,z0,a,zs-z0,18 if not far else 8); poly('glass',F,P,-.15); poly('skin',F,P,-.30)
    if far: ring(m,F,P,[(-.06,.0),(-.06,.05),(.10,.05),(.10,-.12)]); slab(m,F,-a,a,zs-.03,zs+.03,-.15,-.06); return
    grid('paint',[[F(*p,d) for d in(.0,-.32)] for p in P+[P[0]]],[[(0,0)]*2]*(len(P)+1)); ring(m,F,P,[(-.13,0),(-.13,.05),(-.09,.09),(-.02,.09),(.02,.05),(.05,0),(.05,-.04),(.11,-.04),(.13,-.07),(.13,-.15)])
    if hook: hooks(F,-a+.02,zs-.55)
    b=.028; D=(-.15,-.075); [slab(m,F,x-b,x+b,z0+.1,zs,*D) for x in [-a+.1+(w-.2)*k/nx for k in range(1,nx)]]; [slab(m,F,-a+.1,a-.1,z-b,z+b,-.15,-.079) for z in [z0+(zs-z0)*k/nz for k in range(1,nz)]]; slab(m,F,-a+.1,a-.1,zs-.04,zs+.04,-.15,-.06)
    e=a*.40; tube(m,[F(e*math.cos(t),zs+e*math.sin(t),-.115) for t in np.linspace(0,pi,11)],.032,4,cap=False)
    for t in np.radians([36,72,108,144]): tube(m,[F(e*math.cos(t),zs+e*math.sin(t),-.115),F((a-.1)*math.cos(t),zs+(a-.1)*math.sin(t),-.115)],.028,4,cap=False)
def hooks(F,u,z):
    """iron bracket across the edge of a hall window with a hook hanging from either end (Olympic)"""
    box_=lambda a,b,c,e,d0,d1:slab('iron',F,a,b,c,e,d0,d1); box_(u-.28,u+.28,z-.03,z+.03,.10,.135); ball('paint',F(u,z+.06,.12),.05,n=4,m=6)
    for k in(-1,1): tube('iron',[F(u+k*.26,z,.12),F(u+k*.25,z-.42,.12)],.016,5); tube('iron',[F(u+k*.25+.045*math.sin(a)-.0,z-.42-.045+.045*math.cos(a),.12) for a in np.linspace(0,4.4,7)],.016,5)
def tall(F,w,z0,z1,far=False,lead=False,n=2,m='teakv',tr=.76):
    """high window of the lounge and the smoking room: n casements in dark wood, each with a transom about a quarter from the top, corners of the opening rounded (Browne, Titanic; The Shipbuilder Fig. 84). lead: painted leaded lights stand behind the clear glass"""
    a=w/2; g='lead' if lead else 'glass'; r=.16; C=[(a-r,z1-r,0),(-a+r,z1-r,90),(-a+r,z0+r,180),(a-r,z0+r,270)]; P=[(x+r*math.cos(math.radians(b+q)),z+r*math.sin(math.radians(b+q))) for x,z,b in C for q in((0,30,60,90) if not far else (45,))]
    zt=z0+(z1-z0)*tr
    if far:
        [rect(g,F,-a+w*k/n,-a+w*(k+1)/n,z0,z1,-.14,uv=(0,1,0,1) if lead else None) for k in range(n)]; rect('gloom',F,-a,a,z0,z1,-.249); ring(m,F,P,[(0,.0),(0,.03),(.12,.03),(.12,-.12)]); [slab(m,F,-a+w*k/n-.05,-a+w*k/n+.05,z0,z1,-.14,-.02) for k in range(1,n)]; slab(m,F,-a,a,zt-.05,zt+.05,-.14,-.04); return
    ring(m,F,P,[(-.05,0),(-.05,.035),(-.02,.05),(.05,.05),(.075,.02),(.075,-.25)]); pl=[(-a+.07)+(w-.14)*k/n for k in range(n+1)]
    for k,(p,q) in enumerate(zip(pl,pl[1:])): [_lights(m,F,p,q,c,e,-.13,.095,'pane' if lead else 'glass') for c,e in((z0+.07,zt),(zt,z1-.07))]
    if lead: [rect('lead',F,p+.02,q-.02,z0+.1,z1-.1,-.235,uv=(0,1,0,1)) for p,q in zip(pl,pl[1:])]
    rect('gloom',F,-a,a,z0,z1,-.249)
    for k,(p,q) in enumerate(zip(pl,pl[1:])): u=(q-.05 if k%2==0 else p+.05); slab('brass',F,u-.02,u+.02,z0+1.35,z0+1.75,-.09,-.055); [slab('brass',F,(p if k%2==0 else q)-.03,(p if k%2==0 else q)+.03,z-.09,z+.09,-.09,-.05) for z in(z0+.6,z1-1.6)]
# ================= doors
def oval(cx,cz,rx,rz,n): return [(cx+rx*math.cos(a),cz+rz*math.sin(a)) for a in np.linspace(0,2*pi,n,endpoint=False)]
def ovalhole(m,F,cx,cz,rx,rz,x0,x1,z0,z1,d):
    """upright board x0..x1, z0..z1 with an oval opening"""
    A=sorted({*np.linspace(0,2*pi,49)[:-1],*[math.atan2(z-cz,x-cx)%(2*pi) for x in(x0,x1) for z in(z0,z1)]}); A.append(A[0]+2*pi); I=[];O=[]
    for a in A:
        c,q=math.cos(a),math.sin(a); r=1/math.hypot(c/rx,q/rz); R_=min([((x1 if c>0 else x0)-cx)/c if abs(c)>1e-9 else 9e9,((z1 if q>0 else z0)-cz)/q if abs(q)>1e-9 else 9e9]); I.append((cx+r*c,cz+r*q)); O.append((cx+R_*c,cz+R_*q))
    grid(m,[[F(*p,d),F(*q,d)] for p,q in zip(I,O)],[[(p[1]/4,p[0]/2),(q[1]/4,q[0]/2)] for p,q in zip(I,O)])
def knob(F,x,z,plate=True):
    """mushroom knob on a flared stem, and the plate of the keyhole beside it"""
    K_=[(0,.235),(.06,.225),(.085,.195),(.07,.165),(.035,.145),(.028,.09),(.045,.045),(.075,.02),(.08,0)]; grid('brass',[[F(x+r*math.cos(a),z+r*math.sin(a),d) for r,d in K_] for a in np.linspace(0,2*pi,13)],[[(0,0)]*9]*13)
    if plate: poly('brass',F,oval(x+.20,z-.01,.045,.075,10),.012); poly('iron',F,oval(x+.20,z-.01,.012,.03,6),.016)
def leaf(w=2.45,h=6.42,t=.15):
    """varnished door of the first class entrances: one tall panel with an oval light in a carved ring at its head, mushroom knob (Olympic, A Deck, about 1912). Hinge on the z axis, along +x when shut, half its thickness either side"""
    x0,x1,z0,z1=.21,w-.21,.62,h-.30; cx=w/2; cz=z1-.22-.90; n=40
    for s in(1,-1):
        F=lambda u,v,e,s=s:(u,s*(t/2+e),v); wallr('teak',F,0,w,0,h,[(x0,x1,z0,z1)],turn=True)
        frame('teakv',F,x0,x1,z0,z1,[(0,0),(.015,.035),(.05,.05),(.08,.02),(.10,.008),(.112,.022),(.135,.022),(.15,-.004),(.16,-.012)])
        ovalhole('teak',F,cx,cz,.52,.66,x0+.15,x1-.15,z0+.15,z1-.15,-.012)
        A=np.linspace(0,2*pi,2*n+1); pr=lambda k:[(.23,-.012),(.225,.04),(.195,.052),(.175,.03),(.165,.030),(.115,.062 if k%2 else .030),(.065,.030),(.055,.030),(.035,.055),(.005,.045),(-.015,-.06)]   # outer bead, carved band, inner bead
        grid('teak',[[F(cx+(.52+r)*math.cos(q),cz+(.66+r)*math.sin(q),e) for r,e in pr(k)] for k,q in enumerate(A)],[[(q*.45,j*.03) for j in range(11)] for q in A]); poly('glass',F,oval(cx,cz,.51,.65,24),-.055); knob(F,w-.36,2.95)
    for p,q in(((0,0),(0,h)),((w,h),(w,0)),((0,h),(w,h)),((w,0),(0,0))): quad('paint',[(p[0],t/2,p[1]),(q[0],t/2,q[1]),(q[0],-t/2,q[1]),(p[0],-t/2,p[1])],[(0,0)]*4)
    quad('brass',[(w+.004,.035,2.72),(w+.004,.035,3.22),(w+.004,-.035,3.22),(w+.004,-.035,2.72)],[(0,0)]*4)
def leafp(w=2.45,h=6.42,t=.14):
    """outer door painted white like the wall, with one long varnished oval round the knob (Braunschweiger on Titanic's doors)"""
    for s in(1,-1):
        F=lambda u,v,e,s=s:(u,s*(t/2+e),v); wallr('paint',F,0,w,0,h,[(.24,w-.24,.62,3.05),(.24,w-.24,3.45,h-.30)])
        for z0,z1 in((.62,3.05),(3.45,h-.30)): frame('paint',F,.24,w-.24,z0,z1,[(0,0),(.02,.03),(.05,.035),(.08,.0),(.10,-.02)]); rect('paint',F,.34,w-.34,z0+.1,z1-.1,-.02)
        ring('teakv',F,oval(w-.24,3.35,.155,.78,28),[(0,0),(.0,.03),(.02,.045),(.045,.04)]); poly('teakv',F,oval(w-.24,3.35,.112,.737,28),.04); knob(lambda u,v,e,F=F:F(u,v,e+.04),w-.26,3.05,False); poly('brass',lambda u,v,e,F=F:F(u,v,e+.045),oval(w-.24,2.80,.04,.07,8),0)
    for p,q in(((0,0),(0,h)),((w,h),(w,0)),((0,h),(w,h)),((w,0),(0,0))): quad('paint',[(p[0],t/2,p[1]),(q[0],t/2,q[1]),(q[0],-t/2,q[1]),(p[0],-t/2,p[1])],[(0,0)]*4)
def handboard(F,u,z0=1.95,z1=3.85):
    """long board to take hold of beside the opening, its ends rounded and its middle drawn to a point (Olympic)"""
    m=(z0+z1)/2; P=[(u-.15,z0+.16),(u-.09,z0+.04),(u,z0),(u+.09,z0+.04),(u+.15,z0+.16),(u+.15,m-.10),(u+.19,m),(u+.15,m+.10),(u+.15,z1-.16),(u+.09,z1-.04),(u,z1),(u-.09,z1-.04),(u-.15,z1-.16),(u-.15,m+.10),(u-.19,m),(u-.15,m-.10)]
    ring('teakv',F,P,[(0,0),(0,.09),(.03,.12)]); ring('teakv',F,P,[(.03,.12),(.10,.125)]); poly('teakv',F,[(u+(x-u)*.35,m+(z-m)*.89) for x,z in P],.125)
def signplate(F,u,z,k,flip,w=.98,h=.20):
    """small plate with rounded ends over a door"""
    P=[(u+x0+.10*math.cos(q),z+.10*math.sin(q)) for x0,a0 in((w/2-.10,-90),(-w/2+.10,90)) for q in np.radians(np.linspace(a0,a0+180,7))]; ring('brass',F,P,[(0,0),(0,.035),(.012,.045),(.022,.04)]); c=[(p[0]+(u-p[0])*.045,z+(p[1]-z)*.80) for p in P]; geo.add('sign',[F(*p,.041) for p in c],[tuple(range(len(c)))],[[((1-(p[0]-u+w/2)/w) if flip else (p[0]-u+w/2)/w,1-(k+1)/3+(p[1]-z+h/2)/h/3) for p in c]])
def leafs(w=2.2,h=6.3,t=.10):
    """white steel door of the lockers and the fan room: two sunk panels, a long dark hand board with the knob in its middle, a joint .78 ft above the deck (Browne, Titanic, the after end of A Deck)"""
    box('paint',0,w,-t/2,t/2,0,h)
    for s in(1,-1):
        F=lambda u,v,d,s=s:(u,s*(t/2+d),v); frame('paint',F,.02,w-.02,.80,h-.02,[(0,0),(0,.025),(.16,.025),(.17,0)]); [frame('paint',F,.34,w-.34,a,b,[(0,0),(.02,.028),(.05,.028),(.08,0)]) for a,b in((1.10,3.05),(3.32,5.92))]
        rect('gloom',F,.0,w,.765,.785,.003)
        handboard(F,w-.20,2.08,3.89); knob(lambda u,v,d:F(u,v,d+.12),w-.20,2.985,plate=False); [slab('ring',F,.0,.10,z-.17,z+.17,.0,.05) for z in(1.15,3.3,5.75)]
def doorway(F,a,b,h=6.5,m='teak',name=None,sill=True):
    """lining, architrave and sill of a doorway in a house wall"""
    jamb('paint',F,a,b,0,h,0,-.4)
    for u0,u1,z0,z1 in((a-.2,a,0,h+.2),(b,b+.2,0,h+.2),(a,b,h,h+.2)): slab(m,F,u0,u1,z0,z1,0,.07,turn=u1-u0<.5)
    for u0,u1,z0,z1 in((a,a+.09,0,h),(b-.09,b,0,h),(a,b,h-.09,h)): slab('paint',F,u0,u1,z0,z1,-.36,-.26,turn=u1-u0<.5)
    if sill: slab('teak',F,a,b,-.02,.10,-.40,.12); slab('brass',F,a,b,.10,.115,-.05,.10)
def grating(l=4.5,w=1.45):
    """teak slats laid before a door, parallel to the wall, their ends rounded (Olympic)"""
    n=7; q=w/n
    for i in range(n): x=-w/2+(i+.5)*q; box('margin',x-q*.37,x+q*.37,-l/2+.05,l/2-.05,.03,.125,grain='y'); [lathe('margin',[(0,.125),(q*.37,.125),(q*.37,.03)],(x,y,0),8) for y in(-l/2+.05,l/2-.05)]
    [box('margin',-w/2+.02,w/2-.02,y-.10,y+.10,.0,.045) for y in(-l/2+.5,0,l/2-.5)]
# ================= deckhead
def lamplit(far=False):
    """deck lamp between two beams: dark ring with lugs, shallow glass dish, short white stem (Shipbuilder Fig. 84). Hangs from z = 0"""
    s=8 if far else 18; lathe('dish',[(0,-.60),(.18,-.575),(.32,-.50),(.39,-.40)],(0,0,0),s)
    if far: lathe('ring',[(.47,-.42),(.47,-.30),(.10,-.24),(.10,0)],(0,0,0),s); return
    lathe('ring',[(.385,-.40),(.42,-.44),(.475,-.42),(.485,-.35),(.46,-.30),(.40,-.29),(.30,-.25)],(0,0,0),s); lathe('paint',[(.30,-.25),(.20,-.20),(.10,-.17),(.085,-.03),(.19,-.02),(.19,0)],(0,0,0),s); [box('ring',(.44+.02)*math.cos(a)-.045,(.46)*math.cos(a)+.045,.46*math.sin(a)-.045,.46*math.sin(a)+.045,-.42,-.27) for a in np.radians([30,150,270])]
def pipe(m,P,r,collars=(),cr=1.28,seg=12):
    """a pipe with thick collars; collars: distances along it"""
    P=np.array(P,float); tube(m,P,r,seg,cap=False); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for c in collars:
        k=min(np.searchsorted(d,c),len(P)-1) or 1; t=(P[k]-P[k-1])/(d[k]-d[k-1]); q=P[k-1]+t*(c-d[k-1]); tube(m,[q-t*.17,q-t*.12,q+t*.12,q+t*.17],[r*1.02,r*cr,r*cr,r*1.02],seg,cap=False)
# ================= deck furniture
@contextmanager
def narrow(k):
    """everything drawn inside is made narrower in y by k"""
    old=geo.add; geo.add=lambda m,V,F,UV,g=None:old(m,np.asarray(V,float).reshape(-1,3)*(1,k,1),F,UV,g)
    try: yield
    finally: geo.add=old
def chair(far=False):
    """steamer chair, open: +x towards the feet, the sitter's back at -x, 0 under the hinge of the back. Curved slatted back with an arched crest, caned seat, bowed leg rest of nine slats (Browne, Titanic; Olympic A Deck 1911). Beech, 37 3/4 in high, 22 1/2 in wide, 54 in long (Titanic's own chair, Museum of the City of New York 2013.4)"""
    B=bez([(-.02,1.12),(-.42,1.62),(-.86,2.22),(-1.22,2.98)],2 if far else 3); S=[(-.10,1.06),(.75,1.16),(1.62,1.34)]; R=bez([(1.62,1.34),(2.10,1.40),(2.66,1.22),(3.16,.82)],2 if far else 4)
    if far:
        for y0,y1 in((-.80,-.42),(-.34,-.02),(.06,.38),(.46,.80)): strip('beech',B,y0,y1,.05,caps=False)
        strip('beech',S,-.86,.86,.09); [strip('beech',R,y0,y1,.05,caps=False) for y0,y1 in((-.74,-.30),(-.20,.20),(.30,.74))]; box('beech',-1.32,-1.14,-.9,.9,2.86,3.14); [strip('beech',[(-.60,1.86),(.86,1.84)],y-.11,y+.11,.07) for y in(-.94,.94)]
        for y in(-.92,.92): strip('beech',[(.72,1.84),(.30,.85),(-.62,.02)],y-.05,y+.05,.14); strip('beech',[(-.46,1.80),(.52,.80),(1.34,.02)],y-.05,y+.05,.14)
        strip('beech',[(2.62,1.18),(2.86,.02)],-.74,-.64,.12); strip('beech',[(2.62,1.18),(2.86,.02)],.64,.74,.12); return
    for y in(-.92,.92): strip('beech',B,y-.055,y+.055,.15); ball('beech',(B[-1][0]-.02,y,B[-1][1]+.05),(.085,.075,.10),n=5,m=8)
    n=7; [strip('beech',[(x+.02,z) for x,z in B[:-1]]+[(B[-1][0]+.03,B[-1][1]-.10)],-.80+1.6*(k+.5)/n-.062,-.80+1.6*(k+.5)/n+.062,.038,caps=False) for k in range(n)]
    Y=np.linspace(-.865,.865,11); f=lambda y:.17*(1-(y/.865)**2)   # crest: arched above, straight below
    x0,x1=-1.255,-1.165; zb=2.84; T=[(y,3.02+f(y)) for y in Y]
    for x,q in((x1,0),(x0,1)): KEEP.add(CID[0]); grid('beech',[[(x+(z-zb)*-.35,y,z) for z in(zb,t)] for y,t in T],[[(y/4,z/2) for z in(zb,t)] for y,t in T],flip=bool(q))
    KEEP.add(CID[0]); grid('beech',[[(x0+(t-zb)*-.35,y,t),(x1+(t-zb)*-.35,y,t)] for y,t in T],[[(y/4,0),(y/4,.05)] for y,t in T]) ; KEEP.add(CID[0]); grid('beech',[[(x1,y,zb),(x0,y,zb)] for y in(-.865,.865)],[[(0,0),(0,.05)],[(.43,0),(.43,.05)]])
    st=[(.085*(1 if k%2==0 else .42)*math.sin(k*pi/5),.085*(1 if k%2==0 else .42)*math.cos(k*pi/5)) for k in range(10)]; KEEP.add(CID[0]); geo.add('teakv',[(x1-(3.0-zb)*.35+.012-(z)*.35,y,3.0+z) for y,z in st],[tuple(range(10))[::-1]],[[(0,0)]*10])   # the star
    [quad(m,[(x0-.028-e-(z0-zb)*.35,w,z0),(x0-.028-e-(z0-zb)*.35,-w,z0),(x0-.028-e-(z1-zb)*.35,-w,z1),(x0-.028-e-(z1-zb)*.35,w,z1)],[(0,0)]*4) for m,w,z0,z1,e in(('brass',.17,2.90,3.04,.0),('card',.14,2.925,3.015,.006))]   # holder for the passenger's name card, on the back
    for y in(-.80,.80): strip('beech',S,y-.055,y+.055,.13)
    [box('beech',x-.06,x+.06,-.75,.75,z-.06,z+.06) for x,z in((-.03,1.07),(1.56,1.33))]; quad('cane',[(-.02,-.75,1.115),(.75,-.75,1.20),(.75,.75,1.20),(-.02,.75,1.115)],[(0,0),(3.1,0),(3.1,6),(0,6)]); quad('cane',[(.75,-.75,1.20),(1.52,-.75,1.375),(1.52,.75,1.375),(.75,.75,1.20)],[(3.1,0),(6.2,0),(6.2,6),(3.1,6)])
    for y in(-.94,.94): strip('beech',bez([(-.66,1.90),(-.20,1.93),(.40,1.88),(.98,1.84)],3),y-.125,y+.125,.065); strip('beech',bez([(.70,1.82),(.62,1.42),(.18,.92),(-.36,.52),(-.62,.02)],3),y-.045,y+.045,.125); strip('beech',bez([(-.44,1.72),(-.10,1.30),(.52,.86),(1.10,.50),(1.36,.02)],3),y*.955-.04,y*.955+.04,.125)
    tube('beech',[(.36,-.92,.96),(.36,.92,.96)],.045,6); tube('beech',[(-.52,-.9,.24),(-.52,.9,.24)],.04,6); tube('beech',[(1.24,-.88,.26),(1.24,.88,.26)],.04,6)
    for y in(-.74,.74): strip('beech',R,y-.05,y+.05,.11); strip('beech',bez([(2.42,1.26),(2.56,.80),(2.72,.40),(2.98,.02)],2),y-.04,y+.04,.11)
    n=9; [strip('beech',[(x,z+.045) for x,z in R],-.66+1.32*(k+.5)/n-.045,-.66+1.32*(k+.5)/n+.045,.032) for k in range(n)]; [box('beech',x-.05,x+.05,-.70,.70,z-.05,z+.02) for x,z in((1.70,1.34),(3.10,.84))]
def chairf(far=False):
    """steamer chair folded and stood against a wall: wall at x = 0, +x to the deck (Olympic A Deck, 1911)"""
    U=[(.62,.02),(.46,1.0),(.30,2.2),(.14,3.42)]
    if far:
        strip('beech',U,-.92,-.76,.14); strip('beech',U,.76,.92,.14); [strip('beech',[(.56,1.02),(.62,1.9),(.42,2.75)],a,b,.05,caps=False) for a,b in((-.66,-.26),(-.18,.18),(.26,.66))]; box('beech',.10,.24,-.9,.9,3.12,3.46); [strip('beech',[(1.02,.02),(.70,.85),(.60,1.5)],y-.06,y+.06,.13) for y in(-.86,.86)]; return
    for y in(-.86,.86): strip('beech',bez(U,3),y-.055,y+.055,.15); ball('beech',(.12,y,3.52),(.085,.075,.10),n=5,m=8); strip('beech',bez([(1.06,.02),(.82,.42),(.86,.95),(.62,1.55),(.52,2.1)],3),y*1.09-.045,y*1.09+.045,.125); strip('beech',bez([(.30,.02),(.44,.5),(.70,1.05),(.60,1.7)],3),y*.88-.04,y*.88+.04,.115)
    Y=np.linspace(-.80,.80,9); T=[(y,3.40+.17*(1-(y/.80)**2)) for y in Y]
    for x,q in((.26,0),(.17,1)): KEEP.add(CID[0]); grid('beech',[[(x,y,z) for z in(3.14,t)] for y,t in T],[[(y/4,z/2) for z in(3.14,t)] for y,t in T],flip=bool(q))
    KEEP.add(CID[0]); grid('beech',[[(.17,y,t),(.26,y,t)] for y,t in T],[[(y/4,0),(y/4,.05)] for y,t in T])
    R=bez([(.60,.98),(.72,1.5),(.68,2.1),(.46,2.78)],4); [strip('beech',R,y-.05,y+.05,.11) for y in(-.72,.72)]; n=9; [strip('beech',[(x+.05,z) for x,z in R],-.64+1.28*(k+.5)/n-.045,-.64+1.28*(k+.5)/n+.045,.032) for k in range(n)]; box('beech',.40,.50,-.72,.72,2.72,2.84); box('beech',.56,.68,-.72,.72,.94,1.06)
    n=7; [strip('beech',[(.33,2.2),(.21,3.16)],-.74+1.48*(k+.5)/n-.06,-.74+1.48*(k+.5)/n+.06,.038,caps=False) for k in range(n)]; None
def rug(kind=0,far=False):
    """steamer rug on a chair. 0: spread over seat and leg rest, one corner turned back to show the other face; 1: folded in four on the seat"""
    if kind:
        n=3 if not far else 1; zs=lambda x:1.16+.13*x
        for k in range(n):
            z=.06+k*.075 if n>1 else .22; e=.02*k; X=np.linspace(.12+e,1.36-e,7 if n>1 else 3); Y=np.linspace(-.63+e,.63-e,7 if n>1 else 3); m='cloth' if k%2==0 else 'clothb'; w=lambda x,y,z=z,k=k:zs(x)+z+.012*math.sin(x*7+k)*math.cos(y*6-k)
            grid(m,[[(x,y,w(x,y)) for y in Y] for x in X],[[(.02+x*.2,.52+y*.2) for y in Y] for x in X]); t=.07 if n>1 else .22
            for A in([(X[0],y) for y in Y],[(x,Y[-1]) for x in X],[(X[-1],y) for y in Y[::-1]],[(x,Y[0]) for x in X[::-1]]):
                G=[[(x+(x-.74)*q*.03,y+y*q*.04,w(x,y)-t*h) for q,h in((0,0),(1.4,.25),(1.6,.55),(1.2,.9),(0,1.))] for x,y in A]; grid(m,G,[[(.02+x*.2+.014*j,.52+y*.2+.014*j) for j in range(5)] for x,y in A])
        return
    rs=np.random.default_rng(3); L=[(.55,1.30),(1.0,1.36),(1.6,1.47),(2.1,1.51),(2.62,1.34),(3.14,.95),(3.26,.66)]; C=np.array(crom(L,2 if far else 3)); ny=9 if far else 23; Y=np.linspace(-2.35,2.35,ny); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; P=[]
    for i,(x,z) in enumerate(C):
        r=[]
        for y in Y:
            a=abs(y); e=.86; w=.03*math.sin(s[i]*3.1+y*2.3)+.02*math.sin(y*7+s[i]*2)
            if a<=e: r.append((x,y,z+.03+w*.5))
            else: h=a-e; k=math.copysign(1,y); zz=z+.02-h*.97; o=max(0.,.045-zz); r.append((x+.05*math.sin(h*4+i*.6),k*(e+.10*math.sin(min(1.2,h*2.2))+.09*math.sin(s[i]*4.2+k)*min(1,h*1.2)+o*.95),max(.045+.012*math.sin(y*9+i),zz)))
        P.append(r)
    U=[[(.08+s[i]/5,.5+y/5) for y in Y] for i in range(len(C))]; grid('cloth',P,U)
    if far: return
    grid('clothb',[[(x-.012,y*.992,z-.028) for x,y,z in r] for r in P],[[(u+.3,v+.1) for u,v in r] for r in U],flip=True)
    # its upper end turned back over itself: the other face shows, with a rounded fold where it turns
    X=np.linspace(0,1,12); Yq=np.linspace(-.90,.62,17); zt=lambda x:float(np.interp(x,C[:,0],C[:,1]))+.03; Q=[]; UQ=[]
    for i,t in enumerate(X):
        r=[];u=[]
        for j,y in enumerate(Yq):
            l=.62+.10*math.sin(j*.5)+.14*(j/16); a=min(1.,t*4.)*pi; x=.55-.035*math.sin(a) if t<.25 else .55+(t-.25)/.75*l; e=min(1.,abs(y)/.9); z=zt(max(.55,x))+(.035*(1-math.cos(a)) if t<.25 else .07-.045*((t-.25)/.75)**2)+.012*math.sin(j*1.1+t*5)*min(1,t*4); k=0 if abs(y)<=.86 else -.05; r.append((x,y,z+k)); u.append((.22+t*l/5+.02,.33+y/5))
        Q.append(r); UQ.append(u)
    grid('clothb',Q,UQ)
def slat(m,x,z,w,t,a,L,e=.3,caps=True):
    """a board along y, L long, its middle at (x,z), w wide and t thick, turned by a degrees in the x-z plane, long edges taken off"""
    c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); e*=t; P=[(-w/2+e,-t/2),(w/2-e,-t/2),(w/2,-t/2+e),(w/2,t/2-e),(w/2-e,t/2),(-w/2+e,t/2),(-w/2,t/2-e),(-w/2,-t/2+e)]; P=[(x+u*c-v*q,z+u*q+v*c) for u,v in P]; o=(x*.37+z*.61)%1
    for k in range(8):
        A,B=P[k],P[(k+1)%8]; n=((A[0]+B[0])/2-x,0,(A[1]+B[1])/2-z); l=math.dist(A,B)/2; toward(m,[[(*A[:1],y,A[1]),(*B[:1],y,B[1])] for y in(-L/2,L/2)],[[(y/4,o),(y/4,o+l)] for y in(-L/2,L/2)],n)
    if caps:
        for k in(-1,1): KEEP.add(CID[0]); geo.add(m,[(a_,k*L/2,b_) for a_,b_ in P],[tuple(range(8)) if k<0 else tuple(range(8))[::-1]],[[(.2,.2)]*8])
def scroll(cx,cz,r0,r1,a0,a1,n): return [(cx+(r0+(r1-r0)*k/n)*math.cos(math.radians(a0+(a1-a0)*k/n)),cz+(r0+(r1-r0)*k/n)*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
def bench(L=7.5,far=False):
    """teak seat on three cast iron supports, back to -x. The arm is a closed loop with two scrolls in it, the legs bend like an S with a scroll between them (Titanic, second class end of the Boat Deck, April 1912; Barker, B Deck, 11 April 1912)"""
    Y=(-L/2+.30,0.,L/2-.30); S=[(-.32,1.33,.23,-7),(-.07,1.295,.23,-4),(.18,1.285,.23,0),(.43,1.30,.23,4),(.68,1.335,.23,8),(.92,1.375,.22,10),(1.075,1.29,.15,-62)]; B=[(-.47-.082*k,1.62+.262*k,.225 if k<4 else .25,107) for k in range(5)]
    if far:
        [quad('teak',[(-.45,-L/2,1.36),(1.05,-L/2,1.42),(1.05,L/2,1.42),(-.45,L/2,1.36)][::k],[(0,0)]*4) for k in(1,-1)]; [slat('teak',-.63,2.14,1.3,.07,107,L,caps=False)]
        for y in Y: strip('iron',[(-.72,.02),(-.24,.7),(-.44,1.3),(-.84,2.76)],y-.05,y+.05,.08); strip('iron',[(1.0,.02),(.66,.75),(.96,1.32)],y-.05,y+.05,.08)
        for y in(Y[0],Y[2]): strip('iron',[(-.52,2.12),(.4,2.20),(.95,1.92),(.5,1.60),(-.46,1.66)],y-.05,y+.05,.07)
        return
    for x,z,w,a in S: slat('teak',x,z,w,.105,a,L)
    for x,z,w,a in B: slat('teak',x,z,w,.085 if w<.24 else .12,a,L)
    for y in Y:
        I=lambda P,k=4,w=.055,t=.075,c=False:strip('iron',bez(P,k) if k>1 else P,y-w,y+w,t,caps=c)
        I([(-.44,1.24),(-.10,1.215),(.30,1.215),(.70,1.265),(.98,1.315),(1.09,1.21),(1.02,1.09),(.90,1.10)],3); I([(-.40,1.20),(-.53,1.62),(-.70,2.16),(-.90,2.80)],3,t=.085,c=True)   # under the seat; upright of the back
        I([(.90,1.26),(.70,1.06),(.60,.78),(.70,.46),(.90,.22),(1.02,.03)],3,t=.09); I([(-.38,1.20),(-.20,.98),(-.18,.72),(-.36,.40),(-.62,.18),(-.78,.03)],3,t=.09); [box('iron',x-.10,x+.10,y-.08,y+.08,0,.05,skip='-z') for x in(1.02,-.78)]   # legs
        I(scroll(.41,.91,.215,.05,-10,470,15),1,.05,.055); I(scroll(.03,.91,.215,.05,190,-290,15),1,.05,.055); I([(-.24,.60),(.20,.70),(.62,.62)],3,.05,.06)   # scrolls between the legs, and their tie
    for y in(Y[0],Y[2]):
        I=lambda P,k=4,w=.055,t=.075,c=False:strip('iron',bez(P,k) if k>1 else P,y-w,y+w,t,caps=c)
        I([(-.62,2.02),(-.30,2.16),(.18,2.205),(.66,2.165),(.92,2.00),(.95,1.80),(.78,1.645),(.42,1.60),(.0,1.60),(-.32,1.635),(-.52,1.72)],3,t=.08); I(scroll(.60,1.885,.20,.045,-120,330,14),1,.045,.05); I(scroll(.02,1.885,.20,.045,300,-150,14),1,.045,.05); I([(.50,1.70),(.31,1.66),(.12,1.70)],3,.045,.05); I([(-.55,1.72),(-.36,1.87),(-.22,2.13)],3,.045,.05)   # arm: the loop, its two scrolls and their stem
SOL=dict(chair=[(-1.35,1.6,-.9,.9,0,2.),(1.6,3.2,-.72,.72,0,1.4)],chairf=[(0,1.05,-1.,1.,0,3.5)],bench=[(-.95,1.05,-3.75,3.75,0,2.8)])
# ================= second class and the lower decks (promb, promc): doors, windows, lamps, ship's side
mat('sign2',tex='pm_sign2.jpg',rough=.30,bakecol=(.75,.73,.68))
def leaft(w=2.55,h=6.3,t=.15):
    """plain teak door with a glazed upper half: guess. That the doors of the second class entrances were dark, with a white plate above, is on Barker's photograph"""
    for s in(1,-1):
        F=lambda u,v,e,s=s:(u,s*(t/2+e),v); a,b=.27,w-.27; wallr('teak',F,0,w,0,h,[(a,b,.80,2.78),(a,b,3.28,h-.34)],turn=True); frame('teakv',F,a,b,3.28,h-.34,[(-.05,0),(-.05,.03),(0,.045),(.04,.03),(.055,-.06)]); rect('glass',F,a,b,3.28,h-.34,-.055)
        frame('teakv',F,a,b,.80,2.78,[(-.03,0),(-.03,.03),(.02,.04),(.06,.0),(.07,-.045),(.20,-.045),(.30,-.012)]); rect('teak',F,a+.30,b-.30,1.10,2.48,-.012,turn=True); slab('brass',F,.12,w-.12,.10,.62,0,.012); knob(F,w-.15,3.02,False); slab('brass',F,w-.235,w-.065,2.62,3.30,0,.014)
    for p,q in(((0,0),(0,h)),((w,h),(w,0)),((0,h),(w,h)),((w,0),(0,0))): quad('teak',[(p[0],t/2,p[1]),(q[0],t/2,q[1]),(q[0],-t/2,q[1]),(p[0],-t/2,p[1])],[(0,0)]*4)
def headplate(F,u,h,w=2.6,flip=False):
    """dark board over the door with the white plate of the second class entrance on it (Barker)"""
    slab('teak',F,u-w/2-.2,u+w/2+.2,h+.2,h+.78,0,.075); slab('white2',F,u-1.02,u+1.02,h+.30,h+.68,.075,.10); rect('sign2',F,u-1.0,u+1.0,h+.32,h+.66,.102,uv=(1,0,0,1) if flip else (0,1,0,1))
mat('white2',(.80,.785,.74),.30,web=W_('paint',cut=2.))
def win6(F,w,z0,h,far=False):
    """window with rounded corners and six lights (Barker, starboard wall of the after entrance)"""
    a,z1,r=w/2,z0+h,.26; C=[(a-r,z1-r,0),(-a+r,z1-r,90),(-a+r,z0+r,180),(a-r,z0+r,270)]; P=[(x+r*math.cos(math.radians(b+q)),z+r*math.sin(math.radians(b+q))) for x,z,b in C for q in((0,30,60,90) if not far else (45,))]
    poly('glass',F,P,-.15); poly('gloom',F,P,-.30); b=.03
    if far: ring('teakv',F,P,[(-.14,0),(-.14,.03),(.08,.03),(.08,-.14)]); [slab('teakv',F,-a+.05,a-.05,z0+h*k/3-b,z0+h*k/3+b,-.15,-.05) for k in(1,2)]; slab('teakv',F,-b,b,z0+.05,z1-.05,-.15,-.05); return
    grid('paint',[[F(*p,d) for d in(.0,-.30)] for p in P+[P[0]]],[[(0,0)]*2]*(len(P)+1)); ring('paint',F,P,[(-.15,0),(-.15,.045),(-.11,.075),(-.03,.075),(.01,.04),(.01,-.05)]); ring('teakv',F,P,[(.0,-.05),(.05,-.045),(.095,-.06),(.105,-.15)])
    slab('teakv',F,-b,b,z0+.08,z1-.08,-.15,-.07); [slab('teakv',F,-a+.08,a-.08,z0+h*k/3-b,z0+h*k/3+b,-.15,-.074) for k in(1,2)]
def curtain(F,m,q0,q1,y0,y1,o,far=False):
    """silk drape behind a light: hangs from the outer side, caught up at two fifths of its height with a band of the same stuff, and falls free below"""
    nx,nz=(9,7) if far else (41,22); X=np.linspace(0,1,nx); V=np.linspace(-.02,1.02,nz); q=.60; W=q1-q0; e=q1+.04 if o>0 else q0-.04
    g=lambda v:.36+.66*(1-min(1.,v/q))**1.6 if v<q else .36+.20*(1-math.exp(-(v-q)*9.))
    P=[[F(e-o*(W*g(v)+.04)*x,y1-(y1-y0)*v,-.235+(.012+.045*g(v)*(0 if far else 1))*math.sin(x*pi*(9+2*x)+1.7*v)) for x in X] for v in V]; N=np.array(F(0,0,1.))-np.array(F(0,0,0.)); toward(m,P,[[(x*1.05+(0 if o>0 else .37),v*1.9) for x in X] for v in V],N)
    if not far: Z=[(y1-(y1-y0)*(q+d)) for d in(-.018,.018)]; toward(m,[[F(e-o*(W*.37+.04)*x,z-.05*math.sin(x*pi/2),-.170) for x in np.linspace(0,1,7)] for z in Z],[[(x*.4,k*.06) for x in np.linspace(0,1,7)] for k in(0,1)],N)
def twin(F,w,z0,h,far=False,drape=None,m='teakv'):
    """two upright windows side by side with a post between, each of six lights (The Shipbuilder, Figs. 116 and 117: second class library and smoking room). drape: material of the curtains seen behind the glass"""
    a,z1,p=w/2,z0+h,.20; jamb('paint',F,-a,a,z0,z1,0,-.32,True); L=[(-a,-p),(p,a)]; b=.024
    for c,e in L:
        if far: rect('pane' if drape else 'glass',F,c,e,z0,z1,-.15); frame(m,F,c,e,z0,z1,[(0,-.05),(.13,-.05),(.13,-.15)]); slab(m,F,(c+e)/2-b,(c+e)/2+b,z0,z1,-.15,-.08); [slab(m,F,c,e,z0+h*k/3-b,z0+h*k/3+b,-.15,-.084) for k in(1,2)]; (curtain(F,drape,c+.13,e-.13,z0+.13,z1-.13,-1 if c<0 else 1,True) if drape else None); continue
        frame(m,F,c,e,z0,z1,[(0,-.30),(0,-.055),(.02,-.04),(.10,-.04),(.125,-.065),(.13,-.15)]); rect('pane' if drape else 'glass',F,c+.13,e-.13,z0+.13,z1-.13,-.15); q0,q1,y0,y1=c+.13,e-.13,z0+.13,z1-.13
        slab(m,F,(q0+q1)/2-b,(q0+q1)/2+b,y0,y1,-.15,-.075); [slab(m,F,q0,q1,y0+(y1-y0)*k/3-b,y0+(y1-y0)*k/3+b,-.15,-.079) for k in(1,2)]
        if drape: curtain(F,drape,q0,q1,y0,y1,-1 if c<0 else 1)
    if not far: slab('paint',F,-p,p,z0,z1,-.15,-.02,turn=True); frame('paint',F,-a,a,z0,z1,[(-.17,0),(-.17,.045),(-.12,.075),(-.03,.075),(.0,.04),(0,-.04)]); slab('paint',F,-a-.22,a+.22,z0-.13,z0-.03,0,.12)
    else: slab('paint',F,-p,p,z0,z1,-.15,-.02,turn=True)
    rect('gloom',F,-a,a,z0,z1,-.315)
def walllamp(far=False):
    """round lamp on a wall: dark ring on a white base, glass dome. Wall at x = 0, +x to the deck (place beside the door: Barker; form: guess)"""
    s=8 if far else 30; f=lambda m,P,v=None:toward(m,[[(d,r*math.cos(a),r*math.sin(a)) for d,r in P] for a in np.linspace(0,2*pi,s+1)],[[(0,0)]*len(P)]*(s+1),(1,0,0))
    n=lambda m,P:[KEEP.add(CID[0]),grid(m,[[(d,r*math.cos(a),r*math.sin(a)) for d,r in P] for a in np.linspace(0,2*pi,s+1)],[[(0,0)]*len(P)]*(s+1))]
    n('ring',[(.012,.45),(.016,.0)]); n('dish',[(.06,.33),(.17,.30),(.25,.20),(.29,.0)]); n('ring',[(0,.46),(.07,.46),(.10,.43),(.10,.36),(.05,.33)])
    if not far: [box('ring',.10,.13,.40*math.cos(a)-.032,.40*math.cos(a)+.032,.40*math.sin(a)-.032,.40*math.sin(a)+.032,skip='-x') for a in np.radians([90,210,330])]; [tube('ring',[(.09,k*.14,-.40),(.20,k*.14,-.29),(.285,k*.14,-.10),(.285,k*.14,.10),(.20,k*.14,.29),(.09,k*.14,.40)],.016,4,cap=False) for k in(-1,1)]
def gate(w=2.9,z1=3.44,top=3.605):
    """gangway door in the bulwark: joints, straps, bolts, the rail cut through. Ship's side frame, x = 0 the inner face of the plating"""
    for k in(-1,1): box('joint',-.012,.0,k*w/2-.016,k*w/2+.016,.12,z1,skip='+x'); box('joint',-.443,.19,k*w/2-.007,k*w/2+.007,top-.12,top+.002)
    box('joint',-.012,0,-w/2,w/2,.12,.15,skip='+x'); f=lambda y0,y1,za,zb,d=.04:box('paint',-d,0,y0,y1,za,zb,skip='+x')
    f(-w/2+.06,-w/2+.24,.17,z1-.1); f(w/2-.24,w/2-.06,.17,z1-.1); f(-w/2+.24,w/2-.24,.17,.35); f(-w/2+.24,w/2-.24,z1-.30,z1-.12)
    for z in(.75,2.75): f(-w/2-.42,w/2-.55,z-.09,z+.09,.07); lathe('paint',[(0,.17),(.07,.17),(.07,-.17),(0,-.17)][::-1],(-.075,-w/2,z),8)
    for z in(1.0,2.45): tube('iron',[(-.10,w/2-.62,z),(-.10,w/2+.30,z)],.035,6); [f(y-.05,y+.05,z-.08,z+.08,.14) for y in(w/2-.45,w/2-.12,w/2+.16)]; ball('iron',(-.13,w/2-.62,z),.055,n=4,m=6)
def sweepin(s,X,yt,yf,zt,zr,yb,t=.20):
    """plating that closes the forward or after end of an opening and sweeps down to the rail in a quarter curve: from (yt,zt) at the upper edge to (yf,zr) at the rail; plated on to yb. X inner face"""
    T=np.radians(np.linspace(0,90,17)); C=[(yf+(yt-yf)*math.cos(q),zt-(zt-zr)*math.sin(q)) for q in T]; d=1 if yf>yt else -1
    for x,v in((X,-s),(X+t,s)): toward('white',[[(s*x,y,z) for y in np.linspace(yb,q[0],6)] for q in C for z in(q[1],)],[[(y/8,q[1]/10) for y in np.linspace(yb,q[0],6)] for q in C],(v,0,0))
    toward('skin',[[(s*(X+t/2),y,z) for y in np.linspace(yb,q[0]+(.08 if q[0]<yb else -.08),3)] for q in C for z in(q[1]+(.05 if q is not C[0] else .8),)],[[(0,0)]*3]*len(C),(s,0,0))
    toward('paint',[[(s*(X-.06),y,z),(s*(X+t+.03),y,z)] for y,z in C],[[(0,0)]*2]*len(C),(0,d,1)); tube('paint',[(s*(X-.03),y,z-.03) for y,z in C],.06,6,cap=False)
class Walls:
    """house walls with windows and doors for a deck H feet high. seg() draws a straight piece between two points (|x|, y) of side s; place() draws the windows, leaves and mats that were asked for"""
    def __init__(o,H,KIND,sc=(8,10)): o.H,o.KIND,o.sc=H,KIND,sc; o.SPOT=defaultdict(list); o.LEAF={}
    def seg(o,s,p,q,win=(),doors=(),rail=0,mat='white',z0=0.,base=True,skin=True):
        F,L,t,n=wall((s*p[0],p[1]),(s*q[0],q[1]),s); deg=math.degrees(math.atan2(n[1],n[0])); U=lambda c:(c-p[1])/(q[1]-p[1])*L if abs(q[1]-p[1])>=abs(q[0]-p[0]) else (c-p[0])/(q[0]-p[0])*L; H=[];cuts=[]
        for k,c in win: f,w,a,h,kw=o.KIND[k]; u=U(c); o.SPOT[k].append((*F(u,0,0),deg)); cuts.append((u-w/2,u+w/2,a)); H.append((u-w/2,u+w/2,a,a+h))
        for d in doors: u=U(d['c']); H.append((u-d['w']/2,u+d['w']/2,-1.,d['h'])); cuts.append((u-d['w']/2-.3,u+d['w']/2+.3,0.)); o.door(s,F,u,deg,**{k:v for k,v in d.items() if k!='c'})
        e=np.linspace(0,L,max(1,math.ceil(L/26))+1)
        with outward((*n,0.)):
            for a,b in zip(e,e[1:]): wallr(mat,F,float(a),float(b),z0,o.H,[h for h in H if h[1]>a and h[0]<b],sc=o.sc)
            if skin: wallr('skin',lambda u,v,d:F(u,v,d-.36),0,L,z0,o.H+.2,[(h[0]+.1,h[1]-.1,h[2]+.1 if h[2]>0 else h[2],h[3]-.1) for h in H if h[2]<=0])
        if base: x=[0.]+[v for d in sorted(doors,key=lambda d:U(d['c'])) for v in(U(d['c'])-d['w']/2-.2,U(d['c'])+d['w']/2+.2)]+[L]; [slab('paint',F,a,b,0,.32,0,.045) for a,b in zip(x[::2],x[1::2]) if b-a>.05]
        if rail: grab(F,L,[(a,b) for a,b,z in cuts if z<rail+.35],rail)
        return F,L
    def door(o,s,F,u,deg,w=2.6,h=6.4,to='',kind='door',lf='leaft',mat='teak',hinge=0,sign=False,sill=True,mt=True,mirror=0):
        a,b=u-w/2,u+w/2; doorway(F,a,b,h,mat,sill=sill)
        if lf: k=f'{lf}{len(o.LEAF)}'; o.LEAF[k]=(lf,w,h); p=F(b if hinge else a,0,-.17); swing(k,p[0],p[1],.115 if sill else .01,math.degrees(math.atan2(*(np.array(F(a if hinge else b,0,0))-np.array(F(b if hinge else a,0,0)))[1::-1])),w,(1 if s>0 else -1)*(-1 if hinge else 1))
        if to: portal(F,a,b,h,to,kind=kind)
        if sign: headplate(F,u,h,w,s*F(1,0,0)[1]<s*F(0,0,0)[1] if abs(F(1,0,0)[1]-F(0,0,0)[1])>.5 else sign>1)
        if mt: c=F(u,0,.90); o.SPOT['mat'].append((c[0],c[1],0.,deg))
    def place(o):
        for k,(f,w,a,h,kw) in o.KIND.items():
            if not o.SPOT[k]: continue
            INST[k]=[tuple(map(float,p)) for p in o.SPOT[k]]
            for far in(0,1): SHOW(k,far); f(LW,w,a,h,bool(far),**kw)
        if o.SPOT['mat']: SHOW('mat'); grating(l=3.4,w=1.3); INST['mat']=[tuple(map(float,p)) for p in o.SPOT['mat']]
        for k,(lf,w,h) in o.LEAF.items(): SHOW(k); dict(leaft=leaft,leafs=leafs,leafp=leafp,leaf=leaf)[lf](w-.05,h-.13)
        MAIN()
def grab(F,L,gaps,z):
    """dark rail along a house wall on ball-ended brackets, broken at doors and low windows"""
    x=[.35]; [x.extend((a-.35,b+.35)) for a,b in sorted(gaps)]; x.append(L-.35)
    for a,b in zip(x[::2],x[1::2]):
        if b-a<1.2: continue
        tube('hand',[F(a,z,.27),F(b,z,.27)],.078,8); [ball('hand',F(c,z,.27),.095,n=4,m=7) for c in(a,b)]; m=max(1,round((b-a)/4.5))
        for c in [a+.35+(b-a-.7)*k/m for k in range(m+1)]: tube('hand',[F(c,z-.17,0),F(c,z-.14,.17),F(c,z-.03,.27)],.028,5,cap=False); ball('hand',F(c,z-.17,.02),.062,n=4,m=6)
def chan(x0,x1,y,hd,bd,back=-1,f=None):
    """channel beam under a deck, from x0 to x1"""
    b=back; T_=hd-.012; pr=[(0,T_),(0,bd),(b*.29,bd),(b*.29,bd+.045),(b*.05,bd+.045),(b*.05,T_)]; n=max(1,round(abs(x1-x0)/3.2)); grid('beam',[[(x,y+d,z) for d,z in pr] for x in np.linspace(x0,x1,n+1)],[[(x/4,j*.1) for j in range(6)] for x in np.linspace(x0,x1,n+1)])
def cells(V,ys,xo,y0,y1,hole=None):
    """pieces of deck between the houses, outline V [(|x|, y)] running aft, and xo(y); split at every y in ys: (ya,yb,xa,xb,outer) with ya > yb"""
    Y=sorted({*[round(v[1],4) for v in V],*[round(float(y),4) for y in ys],round(y0,4),round(y1,4),*(hole[2:] if hole else [])},reverse=True); Y=[y for y in Y if y1-1e-6<=y<=y0+1e-6]
    for ya,yb in zip(Y,Y[1:]):
        if ya-yb<.004: continue
        ym=(ya+yb)/2; e=[(p,q) for p,q in zip(V,V[1:]) if p[1]>=ym>=q[1] and p[1]-q[1]>1e-4]
        if not e: continue
        p,q=e[0]; f=lambda y:p[0]+(q[0]-p[0])*(p[1]-y)/(p[1]-q[1]); o=xo(ym)
        if hole and hole[2]<ym<hole[3]:
            if hole[0]-f(ym)>.02: yield ya,yb,f(ya),f(yb),hole[0]
            yield ya,yb,hole[1],hole[1],o
        else: yield ya,yb,f(ya),f(yb),o
def stack(x,y,deg,n,k,p=1.98,dp=.42):
    """places of folded steamer chairs put away in rows, n side by side and k deep, as on Titanic's second class Boat Deck. (x,y) is the wall end of the middle, deg the way they face"""
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); return [(x+c*(.02+dp*j)-s*(i-(n-1)/2)*p,y+s*(.02+dp*j)+c*(i-(n-1)/2)*p,0.,deg) for j in range(k) for i in range(n)]
def bend(s,cx,cy,R,a0,a1,H,m='white',n=5):
    """rounded corner of a house wall: middle (|x|, y), radius, from angle a0 to a1 (degrees, 0 outboard, 90 forward), with its skirting"""
    A=np.radians(np.linspace(a0,a1,n+1)); Z=np.linspace(0,H,6); sg=1 if R>0 else -1
    with outward((s*math.cos((A[0]+A[-1])/2)*sg,math.sin((A[0]+A[-1])/2)*sg,0)): grid(m,[[(s*(cx+abs(R)*math.cos(a)),cy+abs(R)*math.sin(a),z) for z in Z] for a in A],[[(k*abs(R)*.2/8,z/10) for z in Z] for k in range(n+1)]); grid('paint',[[(s*(cx+(abs(R)+.045*sg)*math.cos(a)),cy+(abs(R)+.045*sg)*math.sin(a),z) for z in(0,.32)] for a in A],[[(0,0)]*2]*(n+1)); grid('skin',[[(s*(cx+(abs(R)-.36)*math.cos(a)),cy+(abs(R)-.36)*math.sin(a),z) for z in(0,H+.2)] for a in A],[[(0,0)]*2]*(n+1))
def shelldoor(w=3.5,h=6.7):
    """gangway door in the ship's side, shut: frame, two leaves' worth of plate stiffened with flat bars, hinges and dogs. Ship's side frame, x = 0 the inner face"""
    f=lambda y0,y1,z0,z1,d:box('paint',-d,.0,y0,y1,z0,z1,skip='+x'); f(-w/2-.2,-w/2,.35,h+.2,.10); f(w/2,w/2+.2,.35,h+.2,.10); f(-w/2,w/2,h,h+.2,.10); f(-w/2,w/2,.35,.52,.10); box('joint',-.022,0,-w/2,w/2,.52,h,skip='+x'); f(-w/2+.03,w/2-.03,.55,h-.03,.045)
    for z in(1.55,3.35,5.2): f(-w/2+.10,w/2-.10,z-.07,z+.07,.16)
    for z in(1.1,3.0,4.9,6.2): lathe('paint',[(0,.20),(.075,.20),(.075,-.20),(0,-.20)][::-1],(-.12,-w/2-.02,z),8); f(-w/2-.02,-w/2+.55,z-.08,z+.08,.09)
    for y,z in[(w/2-.02,q) for q in(1.0,2.4,3.9,5.7)]+[(-.7,h-.03),(.7,h-.03),(-.7,.55),(.7,.55)]: v=abs(y)>w/2-.1; lathe('iron',[(0,.13),(.06,.13),(.06,0)][::-1],(-.17,y,z-.06),6); a,b=((0,.42) if v else (.42,0)); e=-1 if v else (1 if z<3 else -1); box('iron',-.24,-.17,*(sorted((y+.05,y-.42)) if v else (y-.045,y+.045)),*((z-.045,z+.045) if v else sorted((z,z+e*.42))))
def ballp(r=.27):
    """child's ball of eight coloured gores"""
    n=16; T=np.linspace(-90,90,9)
    for k in range(n): P=[[(r*math.cos(math.radians(t))*math.cos(a),r*math.cos(math.radians(t))*math.sin(a),r+r*math.sin(math.radians(t))) for t in T] for a in(2*pi*k/n,2*pi*(k+1)/n)]; KEEP.add(CID[0]); grid('ballr' if (k//2)%2 else 'ballb',P,[[(0,0)]*9]*2)
def split(name,key):
    """repeats that stand in different light get a copy for each group, lit where the first of that group stands. key(placement) names the group"""
    G={}
    for p in INST[name]: G.setdefault(key(p),[]).append(p)
    for j,k in enumerate(G):
        if j:
            for far in('','~'):
                for (g,m),a in list(ACC.items()):
                    if g==f'i_{name}{far}': ACC[(f'i_{name}{k}{far}',m)]={q:(list(v) if isinstance(v,list) else v) for q,v in a.items()}
            assert name+k not in INST,name+k; INST[name+k]=G[k]
        else: INST[name]=G[k]
side=half=lambda p:'P' if p[0]<0 else 'S'
