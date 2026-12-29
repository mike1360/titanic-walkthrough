"""The after first class staircase, A Deck to C Deck, with its halls. Ship frame in feet, x to starboard, y to the bow; z = 0 at A Deck, B Deck -9, C Deck -18. Y in the notes below is counted from the wall with the clock (y -233.4), aft is minus.
Measured in Robert Welch's photograph H1579 of Olympic (1911) and in Bedford Lemere's of about 1920, both looking at the A Deck landing, through cameras fitted to the plans; the B Deck landing after the finished drawing for Titanic of March 1912 (National Maritime Museum G10671);
walls, doors and seats after White Star's printed plan of Titanic of December 1911. Sources and guesses: research/rooms/afterstair.md. The oak hall walls, doors, windows and settees are drawn like those of the forward staircase (rooms/stairs2.py), which The Shipbuilder calls exactly similar in style."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from furn import *
pi=math.pi; exec(open('tex_fix_soft.py').read())
YW=-233.4; ZB,ZC=-9.,-18.; BX,BY0=12.6,-254.6; DK=dict(A=(0.,8.95),B=(-9.,-.6),C=(-18.,-9.6)); y_=lambda Y:YW+Y
# ---------------- floor taken up, doorways
claim('A',[(-27.9,-262.3),(-7.4,-262.3),(-7.4,-259.7),(7.4,-259.7),(7.4,-262.3),(27.9,-262.3),(27.9,-248.0),(20.3,-248.0),(20.3,-230.4),(10.3,-230.4),(10.3,YW),(-10.3,YW),(-10.3,-230.4),(-20.3,-230.4),(-20.3,-248.0),(-27.9,-248.0)])
claim('B',[(-BX,BY0),(BX,BY0),(BX,YW),(-BX,YW)])
claim('C',[(-23.2,-260.1),(23.2,-260.1),(23.2,-238.9),(10.2,-238.9),(10.2,YW),(-10.2,YW),(-10.2,-238.9),(-23.2,-238.9)])
# ---------------- materials
OAK=dict(tex='oak.jpg',nrm='oak_n.png',rough=.45,ns=.5,bakecol=(.28,.155,.07)); V_=lambda **k:dict(k='varnish',**k)
mat('soak',**OAK,web=V_(cut=2.0)); mat('oakw',**OAK,lm=True,web=V_(cut=1.5)); mat('sflute',**OAK,web=V_(cut=2.4,sharp=80)); mat('soak_d',(.25,.130,.055),.42,web=V_()); mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45,ns=.75,bakecol=(.22,.12,.055),web=V_()); mat('asfrz',tex='as_frz.jpg',nrm='as_frz_n.png',rough=.42,ns=1.,bakecol=(.17,.09,.04),web=V_(cut=2.)); mat('ascarve',tex='as_carve.jpg',nrm='as_carve_n.png',rough=.45,ns=.8,bakecol=(.24,.13,.06),web=V_(cut=2.))
mat('aswhite',tex='as_carve.jpg',nrm='as_carve_n.png',rough=.55,ns=.6,bakecol=(.78,.76,.71),web=dict(k='paint',cut=2.6)); mat('cwhite',(.82,.80,.75),.6,lm=True,web=dict(k='paint')); mat('wmould',(.82,.80,.75),.55,web=dict(k='paint',cut=2.6))
mat('sbrass',(.72,.53,.27),.3,1.,web=dict(k='metal')); mat('gilt',(.62,.41,.17),.36,.95,web=dict(k='metal',sharp=95)); mat('giltmed',(.62,.41,.17),.38,1.,nrm='orn_n.png',web=dict(k='metal')); mat('iron',(.025,.022,.02),.42,.7,web=dict(k='iron',sharp=80)); mat('bronze',(.10,.055,.03),.35,.85,web=dict(k='metal'))
mat('asdome',tex='as_dome.jpg',rough=.4,emit=4.8,web=dict(glow=False)); mat('asglass',(.88,.90,.87),.4,emit=4.8,web=dict(glow=False)); mat('asdial',tex='as_dial.jpg',rough=.3,bakecol=(.82,.80,.72)); mat('dayg',(.85,.92,1.),.4,emit=4.4,two=True,web=dict(glow=False))
mat('floor',tex='gs_star.jpg',nrm='gs_star_n.png',rough=.30,ns=.35,lm=True,bakecol=(.58,.52,.40),web=dict(k='glaze',tint=(.96,.92,.86))); mat('lino',tex='gs_lino.jpg',rough=.32,lm=True,bakecol=(.60,.54,.41),web=dict(k='glaze',tint=(.96,.92,.86))); mat('tread',tex='gs_lino.jpg',rough=.36,bakecol=(.55,.48,.35),web=dict(k='glaze',cut=1.3,tint=(.86,.80,.71))); mat('line',tex='gs_line.jpg',rough=.34,bakecol=(.045,.04,.035),web=dict(k='glaze',cut=1.6))
mat('bulb',(1,.80,.50),.3,emit=2.6); mat('bead',(.90,.80,.60),.10,web=dict(k='enamel',sharp=80)); mat('dark',(.012,.011,.010),.8)
LAMPT=(1.10,1.20,1.34)   # the page gets the blue cloth a little lighter and cooler, because the eye takes lamplight for white and a picture does not
mat('seat',tex='gs_seat.jpg',nrm='gs_cloth_n.png',rough=.88,ns=.6,bakecol=(.050,.089,.138),web=dict(k='linen',cut=1.4,sharp=55,tint=LAMPT)); mat('hidc',tex='gs_cush.jpg',nrm='gs_cloth_n.png',rough=.88,ns=.6,two=True,bakecol=(.061,.117,.195),web=dict(k='linen',cut=9.,tint=LAMPT)); mat('cordg',(.050,.120,.275),.8,bakecol=(.040,.075,.125),web=dict(k='linen',cut=9.))
ornH=np.load('tex/orn_h.npy'); carH=np.load('tex/as_carve_h.npy')
# ---------------- which way mouldings look: known when they are drawn, so it is not left to the vote of the rays
TURN=[]; _ring,_slab,_rect=ring,slab,rect
def seen(c0,D): TURN.extend((c,D) for c in range(c0,CID[0]))
def ring(m,F,P,prof,*a,**k): c0=CID[0]; _ring(m,F,P,prof,*a,**k); seen(c0,np.subtract(F(*P[0],1.),F(*P[0],0.)))
def slab(m,F,u0,u1,v0,v1,d0,d1,**k): c0=CID[0]; _slab(m,F,u0,u1,v0,v1,d0,d1,**k); seen(c0,('from',F((u0+u1)/2,(v0+v1)/2,(d0+d1)/2)))
def fr(m,F,u0,u1,v0,v1,d=0.,**k): c0=CID[0]; _rect(m,F,u0,u1,v0,v1,d,**k); seen(c0,np.subtract(F(u0,v0,1.),F(u0,v0,0.)))
def gridF(m,F,G,UV): c0=CID[0]; grid(m,[[F(*p) for p in r] for r in G],UV); seen(c0,np.subtract(F(*G[0][0][:2],1.),F(*G[0][0][:2],0.)))
def turn_all():
    W=dict(TURN); S={}
    for k,a in ACC.items():
        if not a['f']: continue
        V=np.concatenate(a['v'])
        for f,c in zip(a['f'],a['c']):
            if c in W: q=V[list(f)]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); w=W[c]; S[c]=S.get(c,0.)+float(n@((q.mean(0)-np.asarray(w[1],float))*(-1. if w[0]=='to' else 1.) if isinstance(w[0],str) else np.asarray(w,float)))
    for a in ACC.values():
        for i,c in enumerate(a['c']):
            if S.get(c,0.)<-1e-7: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
    KEEP.update(c for c,v in S.items() if abs(v)>1e-7)
def hsweep(m,F,u0,u1,v,prof):   # a level moulding: prof (height, depth) from below
    pr=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; gridF(m,F,[[(u,v+a,d) for a,d in pr] for u in(u0,u1)],[[(u/4,x/2+v*.3) for x in s] for u in(u0,u1)])
CORN=[(0,0),(0,.04),(.10,.06),(.14,.12),(.20,.14),(.55,.17),(.58,.24),(.68,.28),(.74,.40),(.82,.42),(.86,.36),(.86,0)]; BASE=[(0,.12),(.45,.12),(.52,.08),(.58,.05),(.60,0)]; DADO=[(0,0),(0,.05),(.05,.10),(.10,.12),(.15,.12),(.17,.05),(.17,0)]
RB=[(0,0),(0,.07),(.05,.09),(.13,.035),(.19,0)]; CAS=[(0,0),(0,.14),(.08,.18),(.25,.16),(.33,.08),(.35,.0)]; BEAD=[(0,0),(0,.045),(.05,.075),(.10,.045),(.10,0)]
def friezeband(F,u0,u1,v,h=.33,d=.175):
    n=max(1,round((u1-u0)/7.2)); w=(u1-u0)/n; k=round((u1-u0)/2.86); c0=CID[0]   # a rounded band with the leaves of as_frz, one leaf to .36 ft
    grid('asfrz',[[F(u0+i*w,v+h*q,d+o) for i in range(n+1)] for q,o in((0,0),(.10,.035),(.30,.066),(.5,.074),(.70,.066),(.90,.035),(1.,0))],[[(i/n*k,q) for i in range(n+1)] for q in(0,.13,.32,.5,.68,.87,1.)])
    seen(c0,np.subtract(F(u0,v,1.),F(u0,v,0.)))
# ---------------- shared pieces: every length of balustrade, newel, urn and column is drawn once, with a plain version for the distance
_PC={}
def repeat(key,name,draw,plain,at):
    if key not in _PC:
        n=f'{name}{len(_PC)}'; _PC[key]=n; INST[n]=[]; g=GRP[0]
        for q,fn in((f'i_{n}',draw),(f'i_{n}~',plain)):
            if fn: GRP[0]=q; fn(); GRP[0]=g
    INST[_PC[key]].append(at); return _PC[key]
# ---------------- the ironwork, traced from the level balustrade of A Deck in Welch's photograph. s: feet from the middle of a panel, z: height above the floor there (.82 to 2.50)
S1=[(.42,2.154),(.51,2.029),(.58,1.877),(.64,1.725),(.70,1.574),(.78,1.413),(.86,1.27),(.96,1.154),(1.08,1.083),(1.20,1.05),(1.33,1.056),(1.45,1.10),(1.55,1.19),(1.61,1.288),(1.62,1.395),(1.58,1.50),(1.52,1.60),(1.40,1.654),(1.25,1.62),(1.21,1.52),(1.24,1.42),(1.30,1.39)]
S2=[(.954,1.716),(.99,1.52),(1.06,1.377),(1.17,1.279),(1.276,1.252),(1.383,1.288),(1.463,1.377),(1.472,1.466),(1.419,1.533),(1.347,1.55),(1.294,1.52)]
S3=[(.954,1.716),(.945,1.806),(.963,1.913),(1.017,2.029),(1.106,2.118),(1.222,2.17),(1.347,2.186),(1.472,2.163),(1.57,2.09),(1.619,1.984),(1.615,1.895),(1.561,1.797),(1.454,1.747),(1.365,1.779),(1.315,1.859),(1.329,1.94),(1.392,1.979),(1.454,1.958)]
S4=[(.954,1.716),(.936,1.895),(.91,2.0),(.865,2.109),(.80,2.172),(.72,2.199),(.633,2.18),(.57,2.118),(.547,2.038),(.57,1.958),(.64,1.918),(.704,1.945),(.728,2.0)]
def bend(P,k=24.):   # as many points as the curve needs: one for every k degrees of turn, none further apart than .3 ft
    Q=np.array(crom(P,5),float); out=[Q[0]]; t=0.; d=np.diff(Q,axis=0); a=np.degrees(np.arctan2(d[:,1],d[:,0])); l=np.hypot(d[:,0],d[:,1]); run=0.
    for i in range(1,len(d)):
        t+=abs((a[i]-a[i-1]+180)%360-180); run+=l[i-1]
        if t>k or run>.3: out.append(Q[i]); t=0.; run=0.
    return [tuple(q) for q in out]+[tuple(Q[-1])]
def iron(F,w,kind,lo=False):
    """F(u,v,d): u along the panel from 0 to w, v from 0 to 1.68. kind: full (level side), slope, bow, ret (the short return on B Deck)"""
    fine=lambda P,k=16.:P if lo else bend(P,k); kx={'full':(w/2-.20)/3.41,'slope':(w/2-.36)/1.66,'bow':(w/2-.64)/1.66,'ret':1.}[kind]; sg=3 if lo else 4; P_=lambda s,z,d=0.:F(w/2+s,z-.82,d); both=(1,-1)
    def T(P,r=.019,m='iron',mir=True,real=False,sm=True):
        P=(P[::2]+[P[-1]] if lo and len(P)>7 else fine(P) if sm and not lo and len(P)>6 else P); k=1. if real else kx; r=r if np.isscalar(r) or len(r)==len(P) else np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(r)),r)
        for g in both[:2 if mir else 1]: tube(m,[P_(g*k*s,z) for s,z in P],r,sg if m=='iron' else(3 if lo else 6),cap=False)
    def ov(s,z,rx,ry,r=.019,n=22): tube('iron',[P_(s+rx*math.cos(a),z+ry*math.sin(a)) for a in np.linspace(0,2*pi,(10 if lo else n)+1)],r,sg,cap=False)
    def blob(s,z,r,m='iron',q=None): q=q or ((2,4) if lo else (4,6)); ball(m,P_(s,z),r,n=q[0],m=q[1])
    def med(s,z,rx,ry):   # the carved oval, both faces
        Hh=ornH[0:512,460:790]; Q=(1.,.6,0.) if lo else(1.,.9,.7,.45,.2,0.); n=8 if lo else 20
        for sd in both:
            G=[];U=[]
            for a in np.linspace(0,2*pi,n+1):
                c,b=math.cos(a),math.sin(a); G.append([P_(s+q*rx*c,z+q*ry*b,sd*(.012+.055*math.sqrt(max(0,1-q*q))+(0 if lo else .045*float(Hh[int((.5-q*b*.49)*511),int((.5+q*c*.49)*329)])*min(1.,(1-q)*8)))) for q in Q]); U.append([((460+330*(.5+q*c*.49))/2048,1-512*(.5-q*b*.49)/1024) for q in Q])
            grid('giltmed',G,U)
    def ros(s,z):   # a rosette in an open square of bar
        if lo: blob(s,z,.10,'gilt'); return
        a=.115; tube('iron',[P_(s+a*p,z+a*q) for p,q in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],.016,4,cap=False)
        for sd in both: grid('giltmed',[[P_(s+math.cos(t)*q*.108*(1+(.075 if q>.6 else 0)*math.cos(6*t)),z+math.sin(t)*q*.108*(1+(.075 if q>.6 else 0)*math.cos(6*t)),sd*h) for q,h in((1.,.010),(.72,.062),(.36,.032),(0.,.10))] for t in np.linspace(0,2*pi,13)],[[((530+90*q*math.cos(t))/2048,1-(130+90*q*math.sin(t))/1024) for q in(1.,.72,.36,0.)] for t in np.linspace(0,2*pi,13)])
    def husk(p,q,wd):   # one bud of a garland
        p,q=np.array(p,float),np.array(q,float); t=q-p; L=float(np.hypot(*t)); t/=L; n=np.array([-t[1],t[0]])
        if lo: tube('gilt',[P_(*(p+t*L*a)) for a in(0,.4,1)],[wd*.2,wd*.5,wd*.1],3,cap=False); return
        grid('giltmed',[[P_(*(p+t*L*a+n*(wd/2*r*math.cos(b))),wd*.46*r*math.sin(b)) for a,r in((0,.25),(.14,.66),(.36,1.),(.66,.88),(.84,.55),(1.,.10))] for b in np.linspace(0,2*pi,8)],[[((480+120*(b/pi if b<=pi else 2-b/pi))/2048,1-(40+430*a)/1024) for a in(0,.14,.36,.66,.84,1.)] for b in np.linspace(0,2*pi,8)])
    def bow(s,k=1.):   # the leaves tied over a medallion
        for g in both:
            for P,r in(([(.02,2.20),(.11,2.33),(.24,2.385),(.36,2.35),(.43,2.25),(.40,2.15)],[.03,.055,.06,.05,.035,.012]),([(.02,2.17),(.10,2.25),(.20,2.24),(.28,2.16),(.30,2.07)],[.025,.045,.045,.03,.010])):
                if lo and P[0][1]<2.19: continue
                tube('gilt',[P_(s+g*k*a,b) for a,b in(P[::2] if lo else P)],r[::2] if lo else r,3 if lo else 6,cap=False)
        blob(s,2.23,.065,'gilt'); lo or blob(s,2.10,.045,'gilt')
    def foot(s):   # the little spray under it
        if lo: tube('gilt',[P_(s+a,.985) for a in(-.25,0,.25)],[.03,.07,.03],3,cap=False); return
        for a,r in((0,.065),(.115,.055),(-.115,.055),(.215,.048),(-.215,.048)): ball('gilt',P_(s+a,.985+(.02 if a==0 else 0)),(r,r,r*1.25),n=3,m=6)
        blob(s,1.10,.04,'gilt')
    def oval(s,z,a,b,ra,rb): med(s,z,a,b); ov(s,z,ra,rb); lo or [ov(s+x,z+y,.047,.047,.013,10) for x,y in((ra-(ra-a)/2,0),(-ra+(ra-a)/2,0),(0,-rb+(rb-b)/2))]
    if kind=='ret':
        oval(0,1.64,.17,.33,.28,.49); bow(0,.72); foot(0); T([(-w/2,1.04),(w/2,1.04)],mir=False,real=True); T([(-w/2,2.345),(w/2,2.345)],mir=False,real=True); return
    for P,b in((S1,(1.335,1.466,.066)),(S2,None),(S3,(1.44,1.895,.047)),(S4,(.665,2.012,.040))):   # the big S and its scrolls
        T(P); b and [blob(g*kx*b[0],b[1],b[2]) for g in both]
    oval(0,1.62,.235,.345,.39,.50); bow(0); foot(0)
    for g in both:   # the garland that hangs from the bow
        for p,q,wd in(((.30,2.12),(.40,1.94),.085),((.425,1.92),(.54,1.72),.10),((.535,1.67),(.59,1.44),.13),((.60,1.43),(.72,1.18),.165),((.70,1.18),(1.01,.96),.12)): husk((g*kx*p[0],p[1]),(g*kx*q[0],q[1]),wd)
    lo or T([(0,1.04),(.374,1.04),(.374,1.127),(.588,1.127),(.588,1.02),(.46,1.02),(.46,1.07)],.018,sm=False); T([(.374,1.04),(.374,.922),(.665,.922),(.665,1.04),(1.55,1.04)],.018,sm=False); lo or [blob(g*kx*.52,.875,.042) for g in both]
    T([(0,2.345),(.52,2.345),(.52,2.23),(1.55,2.23)],.018,sm=False)
    e=w/2; f=[1.66*kx]+({'full':[1.95*kx,3.41*kx],'slope':[e-.13],'bow':[]}[kind])
    for g in both:
        for s in f:
            tube('iron',[P_(g*s,1.04),P_(g*s,2.23)],.018,sg,cap=False)
            if kind!='bow': ros(g*s,2.23); ros(g*s,1.055); lo or blob(g*s,.875,.042)
        if kind=='full':
            c=g*2.71*kx; oval(c,1.65,.215,.345,.365,.51); bow(c,.92); foot(c); tube('iron',[P_(g*2.065*kx,1.04),P_(g*e,1.04)],.018,sg,cap=False); tube('iron',[P_(g*2.065*kx,2.36),P_(g*3.30*kx,2.36)],.018,sg,cap=False); lo or [blob(g*1.805*kx,z,.03) for z in(1.05,2.23)]
            for h in both:
                for p,q,wd in(((.27,2.17),(.36,2.00),.08),((.35,2.00),(.46,1.75),.13),((.45,1.72),(.51,1.45),.14),((.51,1.45),(.63,1.15),.16)): husk((c+h*kx*p[0],p[1]),(c+h*kx*q[0],q[1]),wd)
        elif kind=='slope': tube('iron',[P_(g*1.66*kx,1.04),P_(g*e,1.04)],.018,sg,cap=False); tube('iron',[P_(g*1.55*kx,2.345),P_(g*e,2.345)],.018,sg,cap=False)
        else:
            c=g*(e-.29); med(c,1.64,.105,.19); ov(c,1.64,.165,.275,n=16); [tube('iron',[P_(c+a,z0),P_(c+a,z1)],.016,sg,cap=False) for a in(-.17,.17) for z0,z1 in((.98,1.28),(2.0,2.32))]; ros(c,2.17); ros(c,1.11); [tube('iron',[P_(g*(1.55*kx),z),P_(g*e,z)],.018,sg,cap=False) for z in(.99,2.30)]
# ---------------- balustrades
RAIL=[(.15,-.005),(.19,.01),(.26,.035),(.295,.085),(.27,.135),(.17,.172),(.06,.185),(-.06,.185),(-.17,.172),(-.27,.135),(-.295,.085),(-.26,.035),(-.19,.01),(-.15,-.005)]
BODY=[(.15,0),(.15,.08),(.19,.10),(.19,.16),(.165,.18),(.165,.40),(-.165,.40),(-.165,.18),(-.19,.16),(-.19,.10),(-.15,.08),(-.15,0),(.15,0)]
EDGE=[(-.10,-1.50),(.24,-1.50),(.26,-1.42),(.20,-1.38),(.20,-1.10),(.27,-1.05),(.34,-.97),(.36,-.88),(.28,-.82),(.23,-.80),(.23,-.20),(.30,-.17),(.34,-.10),(.34,-.04),(.27,0),(.27,.16),(.30,.19),(.28,.28),(.21,.34),(.21,.72),(.18,.75),(.10,.84),(-.10,.84),(-.18,.75),(-.21,.72),(-.21,.34),(-.28,.28),(-.30,.19),(-.27,.16),(-.27,-.62)]   # the edge of a deck, right side to the well: carved band, fascia, plinth, ledge
OUT=[(-.26,-.58),(-.26,-1.38),(-.30,-1.42),(-.28,-1.5),(-.09,-1.5)]
def string(z0,bot=-.62): h=[(.12,bot),(.22,bot),(.24,bot+.12),(.17,bot+.2),(.17,z0-.55),(.22,z0-.5),(.24,z0-.42),(.18,z0-.34),(.17,z0-.10),(.10,z0)]; return h+[(-a,b) for a,b in h[::-1]]+[(.12,bot)]
def pathF(P):
    P=np.asarray(P,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P[:,:2],axis=0).T))]; N=offs(P); return (lambda u,v,d:tuple(float(np.interp(np.clip(u,0,l[-1]),l,P[:,i]))+(d*float(np.interp(np.clip(u,0,l[-1]),l,N[:,i])) if i<2 else v) for i in range(3))),float(l[-1]),l
def post(F,u0,u1,v0,v1,d):
    c=[(u0,-d),(u1,-d),(u1,d),(u0,d)]
    for i in range(4): (a,p),(b,q)=c[i],c[(i+1)%4]; quad('soak',[F(b,v0,q),F(a,v0,p),F(a,v1,p),F(b,v1,q)],[(v0/4,.1),(v0/4,.4),(v1/4,.4),(v1/4,.1)])
def bal(P,top,z0,kind,strips=(),level=False,lo=False,own=None):
    """P: line of the nosings or of the floor, top: height of the handrail above it (one number or one for every point), z0: foot of the ironwork"""
    P=np.asarray(P,float); T=np.broadcast_to(np.asarray(top,float),(len(P),)).copy()
    if lo and len(P)>3: I=sorted({*range(0,len(P),max(1,round((len(P)-1)/7))),len(P)-1}); P,T=P[I],T[I]
    F,L,l=pathF(P); up=lambda z:P+np.c_[np.zeros((len(P),2)),np.broadcast_to(z,(len(P),))]; z1=T-.58; (own(lo) if own else (sweep('soak',up(T-.185),RAIL),sweep('soak',up(z1),BODY,caps=False))); hz=lambda u:float(np.interp(u,l,z1)); Fi=lambda u,v,d:F(u,z0+v*(hz(u)-z0)/1.68,d)
    n=max(1,round(L/6.8)); us=np.unique(np.r_[l,np.linspace(0,L,n*2+1)])   # the band of leaves under the handrail, on both faces
    for sd in(() if own else (1,-1)):
        for a,b in zip(us,us[1:]):
            if b-a<1e-4: continue
            fa=a/L*n; k=math.floor(fa+1e-6); fa-=k; fb=min(1.,b/L*n-k); q=[F(a,hz(a)+.195,sd*.169),F(b,hz(b)+.195,sd*.169),F(b,hz(b)+.385,sd*.169),F(a,hz(a)+.385,sd*.169)]; quad('carve',q[::sd],[((460+1588*t)/2048,1-v/1024) for t,v in((fa,632),(fb,632),(fb,546),(fa,546))][::sd])
    if level:
        sweep('soak',P,EDGE,caps=False); sweep('soak',P,OUT,caps=False); n=max(1,round(L/7.2)); us=np.unique(np.r_[l,np.linspace(0,L,n+1)])
        for sd,d in((1,.205),(-1,.265)):
            for a,b in zip(us,us[1:]):
                if b-a<1e-4: continue
                fa=a/L*n; k=math.floor(fa+1e-6); fa-=k; fb=min(1.,b/L*n-k); quad('carve',[F(a,-1.375,sd*d),F(b,-1.375,sd*d),F(b,-1.10,sd*d),F(a,-1.10,sd*d)][::sd],[((460+1588*t)/2048,1-v/1024) for t,v in((fa,745),(fb,745),(fb,668),(fa,668))][::sd])
    else: sweep('soak',P,string(z0),caps=False)
    ed=[0.]+[x for s in strips for x in(s-.26,s+.26)]+[L]
    for i in range(0,len(ed),2):
        a,b=ed[i],ed[i+1]
        if b-a<.3: continue
        for x0,x1 in((a,a+.12),(b-.12,b)): post(Fi,x0,x1,-.06,1.70,.15)
        iron(lambda u,v,d,a=a:Fi(a+.12+u,v,d),b-a-.24,kind,lo)
    for s in strips:
        post(Fi,s-.26,s+.26,-.06,1.70,.19)
        for sd in(1,-1):
            f=lambda u,v,d,s=s,sd=sd:Fi(s+sd*u,v,sd*d)
            if lo: rect('carve',f,-.15,.15,.10,1.58,.205,uv=(0,190/2048,0,1))
            else: relief('carve',f,(-.15,.15,.10,1.58),ornH[0:1024,0:190],.08,(0,190/2048,0,1),38,base=.19)
def balus(key,P,top,z0,kind,strips=(),level=False,h=None,own=None):   # lay a length down: drawn in its own frame, from its first point along +x
    P=np.asarray(P,float); d=P[-1][:2]-P[0][:2]; t=math.atan2(d[1],d[0]); o=P[0].copy(); c,s=math.cos(-t),math.sin(-t); Q=P-o; Q=np.c_[Q[:,0]*c-Q[:,1]*s,Q[:,0]*s+Q[:,1]*c,Q[:,2]]
    repeat(('b',key),'standbal',lambda:bal(Q,top,z0,kind,strips,level,False,own),lambda:bal(Q,top,z0,kind,strips,level,True,own),(o[0],o[1],o[2],math.degrees(t)))
    L=float(np.hypot(*np.diff(P[:,:2],axis=0).T).sum()); J=np.linspace(0,len(P)-1,max(2,min(len(P),int(L/1.2)+1))).round().astype(int); h=h or float(np.max(top))
    for i,j in zip(J,J[1:]): e=P[j]-P[i]; SOLID.append((0,math.hypot(e[0],e[1]),-.22,.22,-.4,h+abs(e[2]),(P[i][0],P[i][1],min(P[i][2],P[j][2]),math.degrees(math.atan2(e[1],e[0])))))
def vrail(p,i0,lo=False):   # a handrail that rises and falls in one upright plane, drawn square to its own line. p: run and height of its top, i0: where the band of leaves below it begins
    p=np.asarray(p,float); t=np.diff(p,axis=0); l=np.r_[0,np.cumsum(np.linalg.norm(t,axis=1))]; t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[-t[:,1],t[:,0]]; a=np.r_[n[:1],n]; m=a+np.r_[n,n[-1:]]; m/=np.linalg.norm(m,axis=1)[:,None]; m/=np.maximum(.55,(m*a).sum(1))[:,None]
    V=lambda i,d,v:(p[i,0]+m[i,0]*v,d,p[i,1]+m[i,1]*v); I=range(len(p)); K=range(i0,len(p)); grid('soak',[[V(i,d,v-.185) for d,v in RAIL] for i in I],[[(l[i]/4,j*.05) for j in range(len(RAIL))] for i in I]); grid('soak',[[V(i,d,v*.885-.513) for d,v in BODY] for i in K],[[(l[i]/4,.7+j*.05) for j in range(len(BODY))] for i in K])
    for sd in(1,-1):
        for i in K[:-1]:
            fa,fb=l[i]/6.8%1,l[i]/6.8%1+(l[i+1]-l[i])/6.8; ps=[(i,fa,0.),(i+1,fb,1.)] if fb<=1 else [(i,fa,0.),(i,1.,(1-fa)/(fb-fa)),None,(i,0.,(1-fa)/(fb-fa)),(i+1,fb-1,1.)]; cuts=[ps] if None not in ps else [ps[:2],ps[3:]]
            for (_,f0,w0),(_,f1,w1) in cuts:
                L_=lambda w,v:tuple(np.array(V(i,sd*.169,v))*(1-w)+np.array(V(i+1,sd*.169,v))*w); quad('carve',[L_(w0,-.340),L_(w1,-.340),L_(w1,-.172),L_(w0,-.172)][::sd],[((460+1588*q)/2048,1-v/1024) for q,v in((f0,632),(f1,632),(f1,546),(f0,546))][::sd])
# ---------------- newels, pedestals, urns, columns
def sqsweep(m,w,pr,sc=2.):   # a moulding taken round a square post: (outset, height) from below upwards
    for i in range(4):
        F=[lambda u,o,v:(u,-w-o,v),lambda u,o,v:(w+o,u,v),lambda u,o,v:(-u,w+o,v),lambda u,o,v:(-w-o,-u,v)][i]
        for (a,za),(b,zb) in zip(pr,pr[1:]): quad(m,[F(-w-a,a,za),F(w+a,a,za),F(w+b,b,zb),F(-w-b,b,zb)],[(za/4+a/sc,(-w-a)/2),(za/4+a/sc,(w+a)/2),(zb/4+b/sc,(w+b)/2),(zb/4+b/sc,(-w-b)/2)])
def newel(h,w,bh,p0,p1,carved=(0,1,2,3),lo=False,pb=.08):   # base bh high, a sunk panel with a carved drop of fruit from p0 to p1, moulded cap
    if pb: sqsweep('soak',w,[(.08,0),(.08,bh-.12),(.05,bh-.06),(.02,bh-.03),(0,bh)] if not lo else [(.08,0),(.08,bh),(0,bh)])
    else: bh=0
    if w>.5: [box('soak',a*(w+.05)-.13,a*(w+.05)+.13,b*(w+.05)-.13,b*(w+.05)+.13,h-.115,h+.012,grain='x') for a in(-1,1) for b in(-1,1)]
    sqsweep('soak',w,[(0,h-.40),(.03,h-.40),(.03,h-.34),(0,h-.34)]) if not lo else None
    sqsweep('soak',w,[(0,h-.16),(.06,h-.16),(.06,h-.08),(.11,h-.08),(.11,h)] if not lo else [(0,h-.16),(.10,h-.10),(.10,h)]); e=.11 if not lo else .10; quad('soak',[(-w-e,-w-e,h),(w+e,-w-e,h),(w+e,w+e,h),(-w-e,w+e,h)],[(0,0),(w/2,0),(w/2,w),(0,w)]); b=w+pb; quad('soak',[(-b,-b,0),(-b,b,0),(b,b,0),(b,-b,0)],[(0,0),(0,b),(b/2,b),(b/2,0)])
    for i in range(4):
        F=[lambda u,v,d:(u,-w-d,v),lambda u,v,d:(-u,w+d,v),lambda u,v,d:(w+d,u,v),lambda u,v,d:(-w-d,-u,v)][i]; q=w-.09
        if i not in carved: rect('soak',F,-w,w,bh,h-.16,turn=True); continue
        g=min(.62*q,(p1-p0)*.10); uv=(0,190/2048,0,1) if i%2 else (200/2048,440/2048,0,1)
        if lo: rect('soak',F,-w,w,bh,h-.16,turn=True); rect('carve',F,-g,g,p0+.04,p1-.04,.05,uv=uv); continue
        wallr('soak',F,-w,w,bh,h-.16,((-q,q,p0-.08,p1+.08),),turn=True); ring('soak',F,R(-q,q,p0-.08,p1+.08),[(0,0),(0,.03),(.04,.04),(.07,-.02)]); rect('soak',F,-q+.07,q-.07,p0-.01,p1+.01,-.02,turn=True)
        relief('carve',F,(-g,g,p0+.03,p1-.03),ornH[0:1024,0:190] if i%2 else ornH[0:1024,200:440],.12,uv,32,base=-.02)
def pedestal(x,Y,z,h=3.14,w=.36,bh=.90,carved=(0,1,2,3),p=None,pb=.08,tag=0,deg=0.):   # tag: posts that stand free get a light of their own, or they would show the dark sides of one built in among rails
    p0,p1=p or (bh+.14,h-.52); repeat(('p',h,w,bh,carved,p,pb,tag),'standped',lambda:newel(h,w,bh,p0,p1,carved,False,pb),lambda:newel(h,w,bh,p0,p1,carved,True,pb),(x,y_(Y),z,deg)); SOLID.append((-w-.08,w+.08,-w-.08,w+.08,0,h,(x,y_(Y),z,deg)))
def acanthus(a,C,W,s=1.,k=9,sub=2,lobes=4.,rib=.014,bow=.32,back=.016,sg=1):   # one carved leaf in the upright plane at the angle a. C: radius and height of its middle line, W: half widths
    p=np.array(crom(C,sub),float); q=np.linspace(0,1,len(p)); w=np.interp(q,np.linspace(0,1,len(W)),W); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; n=np.c_[t[:,1],-t[:,0]]*sg; U=np.linspace(-1,1,k); ca,sa=math.cos(a),math.sin(a); bo=bow*(np.interp(q,[0,.45,.68,1],[1,.85,-.75,-1.]) if sg>0 else np.ones(len(q)))
    def at(i,u,b): v=abs(u); ww=w[i]*(1-.24*(1-abs(math.sin(pi*(lobes*q[i]+.15)))**.6)*min(1,2.2*v)); o=-bo[i]*w[i]*v*v+rib*(max(0,1-5*v)+.8*math.cos(2*pi*(lobes*q[i]+.15-.9*v)-pi)*min(1,2*v)*(1-.35*v))*(1 if q[i]<.60 or sg<0 else -1)*min(1,6*q[i]+.2)-b; r=p[i,0]+n[i,0]*o; h=p[i,1]+n[i,1]*o; e=ww*u; return ((ca*r-sa*e)*s,(sa*r+ca*e)*s,h*s)
    for b in((0,back) if back else (0,)): grid('soak_d',[[at(i,u,b) for u in(U if not b else U[::-1])] for i in range(len(p))],[[(q[i]*.12,u*.03) for u in U] for i in range(len(p))])
def urn(lo=False,s=1.):
    n=10 if lo else 24; core=[(.24,.07),(.21,.15),(.145,.26),(.115,.37),(.112,.44),(.142,.47),(.142,.505),(.12,.53),(.178,.61),(.212,.72),(.222,.80),(.15,.85)]; lathe('soak_d',[(a*s,b*s) for a,b in(core[::2]+core[-1:] if lo else core)],(0,0,0),n)
    for (a,za),(b,zb) in(((.33,0),(.33,.025)),((.33,.025),(.27,.075)),((.27,.075),(0.001,.076))):
        for i in range(4): F=[lambda u,o,v:(u,-o,v),lambda u,o,v:(o,u,v),lambda u,o,v:(-u,o,v),lambda u,o,v:(-o,-u,v)][i]; quad('soak_d',[F(-a*s,a*s,za*s),F(a*s,a*s,za*s),F(b*s,b*s,zb*s),F(-b*s,b*s,zb*s)],[(0,-a/2),(0,a/2),(.02,b/2),(.02,-b/2)])
    cup=([(.13,.50),(.195,.60),(.235,.71),(.265,.80),(.315,.862),(.37,.866),(.398,.82),(.385,.765),(.35,.752)],[.12,.20,.235,.235,.205,.17,.135,.095,.04]); foot=([(.115,.44),(.15,.35),(.215,.27),(.30,.215),(.37,.165),(.40,.11),(.375,.08)],[.09,.14,.19,.205,.175,.125,.06]); mid=([(.115,.42),(.16,.30),(.215,.19),(.255,.10)],[.05,.075,.085,.05]); cur=([(.125,.53),(.165,.515),(.20,.48),(.212,.44),(.19,.425)],[.045,.055,.05,.04,.02])
    for i in range(4):
        a=i*pi/2
        if lo: acanthus(a,cup[0][::2],cup[1][::2],s,3,1,0,0,.32,0); acanthus(a+pi/4,foot[0][::2],foot[1][::2],s,3,1,0,0,.32,0,-1); continue
        acanthus(a,*cup,s,11,2,3.,.020); acanthus(a+pi/4,*foot,s,9,2,3.,.020,back=0,sg=-1); acanthus(a,*mid,s,9,2,3.,.010,back=0,sg=-1); acanthus(a,*cur,s,5,2,2.,.008,.4,0,-1)
    rc=lambda h:.165*math.sqrt(max(0.,1-(max(0.,h-.905)/.262)**2.3))+.004; N,M=(8,5) if lo else (17,9); hz=np.r_[np.linspace(.825,1.135,M),1.150,1.158]; P_=lambda a,r,h:(math.cos(a)*r*s,math.sin(a)*r*s,h*s)
    if lo: lathe('soak_d',[(rc(h)*s,h*s) for h in hz],(0,0,0),10); return
    lathe('soak_d',[(.17*s,.80*s),(.196*s,.825*s),(.194*s,.855*s),(.158*s,.875*s)],(0,0,0),68,mod=lambda a,k:1+.075*abs(math.cos(8.5*a)) if k else 1); lathe('soak_d',[(rc(1.145)*s+.004,1.143*s),(.026*s,1.163*s),(.001,1.170*s)],(0,0,0),12)   # the row of small tongues under the cone
    for c in range(1,len(hz)-1):   # pointed scales, one pyramid each, every row shifted by half a scale
        for j_ in range(N):
            t=(j_+.5*(c%2))*2*pi/N; h0,h1,h2=hz[c-1],hz[c],hz[c+1]; b,r_,u,l_=P_(t,rc(h0),h0),P_(t+pi/N,rc(h1),h1),P_(t,rc(h2),h2),P_(t-pi/N,rc(h1),h1); m=P_(t,rc(h1)+.024*min(1,rc(h1)/.11),h1+.006)
            for A,B in((b,r_),(r_,u),(u,l_),(l_,b)): add('soak_d',[A,B,m],[(0,1,2)],[[(.1*c,.03*j_),(.1*c+.02,.03*j_),(.1*c+.01,.03*j_+.012)]])
def finial(x,Y,z,s=1.): repeat(('f',s),'standfin',lambda:urn(False,s),lambda:urn(True,s),(x,y_(Y),z,0.))
def col_(h,rad,lo=False):   # smooth oak column, leafy capital with four volutes (Welch, Bedford Lemere)
    pr=[(rad*1.55,0),(rad*1.55,.10),(rad*1.45,.10),(rad*1.52,.15),(rad*1.45,.21),(rad*1.22,.23),(rad*1.18,.28),(rad*1.32,.32),(rad*1.28,.38),(rad*1.05,.40)] if not lo else [(rad*1.55,0),(rad*1.55,.10),(rad*1.45,.21),(rad*1.20,.25),(rad*1.32,.33),(rad*1.05,.40)]; c=h-.55
    pr+=[(rad*(1-.14*t**1.8),.42+(c-.5)*t) for t in((0,.35,.7,1.) if lo else np.linspace(0,1,7))]+([(rad*1.0,c-.05),(rad*1.0,c),(rad*.86,c+.02),(rad*.90,c+.13),(rad*1.04,c+.28),(rad*1.26,c+.38)] if not lo else [(rad*.86,c+.02),(rad*.92,c+.15),(rad*1.12,c+.32),(rad*1.26,c+.38)]); lathe('soak',pr,(0,0,0),12 if lo else 24); b=rad*1.65; box('soak',-b,b,-b,b,h-.12,h,grain='x')
    if lo:   # from afar: the volutes and the leaves as plain lumps, so that the outline stays that of the photograph
        for i in range(4): a=i*pi/2+pi/4; u=np.array([math.cos(a),math.sin(a),0]); o=np.array([0,0,h-.27])+u*rad*1.46; tube('soak_d',[o+(0,0,.10),o,o-(0,0,.10)],[.05,.10,.05],5)
        for i in range(8): a=i*pi/4; f=lambda q,z:(math.cos(a)*q*rad,math.sin(a)*q*rad,h+z); tube('soak_d',[f(.88,-.53),f(1.18,-.33),f(1.36,-.31)],[.06,.065,.03],4,cap=False)
        return
    box('soak',-b*.92,b*.92,-b*.92,b*.92,h-.17,h-.12,grain='x')
    for i in range(4):
        a=i*pi/2+pi/4; u=np.array([math.cos(a),math.sin(a),0]); o=np.array([0,0,h-.27])+u*rad*1.46; tube('soak_d',[o+u*p+np.array([0,0,q]) for p,q in((.105*(1-t*.82)*math.cos(2.4-t*9.5),.105*(1-t*.82)*math.sin(2.4-t*9.5)) for t in np.linspace(0,1,13))],np.linspace(.05,.028,13),5,cap=False)
    for i in range(8): a=i*pi/4; f=lambda q,z:(math.cos(a)*q*rad,math.sin(a)*q*rad,h+z); tube('soak_d',[f(.88,-.53),f(1.02,-.42),f(1.18,-.33),f(1.34,-.29),f(1.36,-.34)],[.06,.07,.065,.045,.02],5,cap=False)
def column(x,Y,z0,z1,rad=.265): h=round(z1-z0,3); repeat(('c',h,rad),'standcol',lambda:col_(h,rad),lambda:col_(h,rad,True),(x,y_(Y),z0,0.)); SOLID.append((-rad,rad,-rad,rad,0,h,(x,y_(Y),z0,0.)))
# ---------------- the flights. t counts the nosings of the lower flight, 0 at the landing, 10 at the lowest step; one rise is half a foot
RR=.5; PY=-5.69; wn=lambda t:4.48+4.27*(max(t,0)/10)**1.6; sag=lambda t:.83+.92*(max(t,0)/10)**1.15; yn=lambda t,x:-(6.8+.96*t)+sag(t)*(x/wn(t))**2; bz=lambda p,t:((1-t)**3)[:,None]*p[0]+(3*(1-t)**2*t)[:,None]*p[1]+(3*(1-t)*t*t)[:,None]*p[2]+(t**3)[:,None]*p[3]
C_=bz(np.array([[4.66,-6.02],[5.0,-9.0],[5.85,-12.4],[8.0,-13.55]]),np.linspace(0,1,21))
def tix(x,Y):
    lo,hi=-.6,11.
    for _ in range(36): m=(lo+hi)/2; lo,hi=(m,hi) if yn(m,x)>Y else (lo,m)
    return (lo+hi)/2
Ti=np.maximum.accumulate(np.array([tix(x,Y) for x,Y in C_])); W_=lambda t:float(np.interp(t,Ti,C_[:,0]))
def front(t,n=25): xs=np.linspace(-W_(t),W_(t),n); return np.c_[xs,[yn(t,x) for x in xs]]
nose=lambda zl,x:zl+.5+(abs(x)-4.5)*6*RR/5.5                        # line of the nosings of a side flight
def step(f,z,q0=RR):   # riser, wooden nosing, metal strip along the line f
    c0=CID[0]; P=[(x,y_(v)) for x,v in f]; grid('soak',[[(x,v+.09,z-q0),(x,v+.09,z-.09)] for x,v in P],[[(x/4+z*.4,0),(x/4+z*.4,.2)] for x,v in P]); grid('soak',[[(x,v+.09,z-.09),(x,v,z-.075)] for x,v in P],[[(x/4,.3),(x/4,.35)] for x,v in P]); grid('sbrass',[[(x,v,z-.075),(x,v,z),(x,v+.10,z+.004)] for x,v in P],[[(x,0),(x,.05),(x,.1)] for x,v in P]); seen(c0,(0,-.8,.6))
zlow=lambda t:-12.5-t*RR-.62
LOW=[(x,-16.4+1.75*(x/8.75)**2) for x in np.linspace(-9.2,9.2,37)]; ARC=[tuple(p) for p in crom([(9.2,-14.47),(9.44,-14.15),(9.5,-13.8),(9.36,-13.45),(9.05,-13.2),(8.7,-13.1)],3)][1:]; MIDS=LOW; LOW=[(-x,v) for x,v in ARC[::-1]]+MIDS+ARC; ARB=[(9.40,-14.36),(9.50,-14.26)]; LOWB=[(-x,v) for x,v in ARB[::-1]]+MIDS+ARB   # on B Deck the step ends against the short balustrade beside it, on C Deck it goes round the post
def footing(x,Y,deg,w,z0,z1):   # what the turned post stands on, down through the lowest step
    a=[math.radians(deg+45+90*i) for i in range(5)]; q=[(x+w*2**.5*math.cos(t),y_(Y)+w*2**.5*math.sin(t)) for t in a]
    for i in range(4): c0=CID[0]; quad('soak',[(*q[i],z0),(*q[i+1],z0),(*q[i+1],z1),(*q[i],z1)],[(0,0),(0,2*w/4),((z1-z0)/4,2*w/4),((z1-z0)/4,0)]); m=math.radians(deg+90+90*i); seen(c0,(math.cos(m),math.sin(m),0.))
def ramp(lo): L_=[(4.10,2.236+2.60),(4.28,4.94),(4.42,5.10),(4.50,5.30),(4.535,5.50),(4.55,5.63)]; vrail([(0,2.60),(2.,2.60+1.0908),(3.6,2.60+1.9634)]+[tuple(v) for v in crom(L_,1 if lo else 3)],0,lo)   # the ramp at the top of the upper rails, upright under the cap of the corner pedestal; the run starts 5.05 ft from the middle
def flight(z,q=1):   # from the deck at z up to the one above, 9 ft: eleven rises to the landing, seven to each side
    zl=z+11*RR; X=lambda x,Y,h:(x,y_(Y),h)
    for t in range(1,10):
        f=front(t); zt=zl-t*RR; step(f,zt); xs=f[:,0]; xb=np.clip(xs,-W_(t-1),W_(t-1)); yb=[max(yn(t-1,b)+.12,v+.10) for b,v in zip(xb,f[:,1])]; grid('tread',[[X(x,v+.10,zt),X(b,w,zt)] for (x,v),b,w in zip(f,xb,yb)],[[(x/4,v/4),(x/4,w/4)] for (x,v),w in zip(f,yb)])
    zt=z+RR; hb=z>-10; Lw=LOWB if hb else LOW; step(Lw,zt); up=front(9); ins=[(x*(.989 if abs(x)>9.21 else 1.),v+(.092 if abs(x)<9.21 else 0)) for x,v in Lw]; ed_=[(9.3,-14.08),(8.6,-13.75),(8.1,-13.4)] if hb else [(8.1,-13.12)]; O_=ins+ed_+[(x,v+.12) for x,v in up[::-1]]+[(-x,v) for x,v in ed_[::-1]]; add('tread',[X(x,v,zt+.003) for x,v in O_],[tuple(range(len(O_)))],[[(x/4,v/4) for x,v in O_]])   # the lowest step goes round the foot of the newels
    f=front(0); step(f,zl); O_=[(-4.5,0.),(-4.5,-5.7)]+[(x,v+.10) for x,v in f]+[(4.5,-5.7),(4.5,0.)]; add('tread',[X(x,v,zl+(.003 if v<-5.75 else 0)) for x,v in O_],[tuple(range(len(O_)))],[[(x/4,v/4) for x,v in O_]])
    sf=lambda q,t,h=0.:X(q*W_(t)*.985,yn(t,q*W_(t)),zl-(t+1)*RR-.52-h); ts=np.linspace(-.6,10.2,15); c0=CID[0]; grid('cwhite',[[sf(q,t) for q in np.linspace(1,-1,9)] for t in ts],[[(t/4,q/2) for q in np.linspace(-4,4,9)] for t in ts]); seen(c0,(0,0,-1.))
    for g in(-1,1):
        for (q0,q1,t0,t1),r in(((.12,.90,.15,9.35),.055),((.21,.81,.65,8.85),.03)): N=[sf(g*(q0+(q1-q0)*a),t0,.012) for a in np.linspace(0,1,7)]+[sf(g*q1,t,.012) for t in np.linspace(t0,t1,12)[1:]]+[sf(g*(q1+(q0-q1)*a),t1,.012) for a in np.linspace(0,1,7)[1:]]+[sf(g*q0,t,.012) for t in np.linspace(t1,t0,12)[1:]]; tube('wmould',N,r,5,cap=False)
    for s in(-1,1):
        for i in range(7):
            x=4.5+5.5/6*i; zt=zl+(i+1)*RR; c0=CID[0]; V=lambda a,Y,h:(s*a,y_(Y),h); quad('soak',[V(x+.09,-5.7,zt-RR),V(x+.09,0,zt-RR),V(x+.09,0,zt-.08),V(x+.09,-5.7,zt-.08)],[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('sbrass',[V(x,-5.7,zt-.075),V(x,0,zt-.075),V(x,0,zt),V(x,-5.7,zt)],[(0,0),(1,0),(1,.1),(0,.1)]); quad('sbrass',[V(x,-5.7,zt+.003),V(x+.1,-5.7,zt+.003),V(x+.1,0,zt+.003),V(x,0,zt+.003)],[(0,0),(1,0),(1,.1),(0,.1)]); seen(c0,(-s*.8,0,.6))
            if i<6: quad('tread',[V(x+.1,-5.7,zt),V(x+1.03,-5.7,zt),V(x+1.03,0,zt),V(x+.1,0,zt)],[(x/4,-1.5),(x/4+.23,-1.5),(x/4+.23,0),(x/4,0)])
        # pale plaster under the side flights, in moulded frames
        a,b=np.array((4.62,zl+.005)),np.array((10.0,zl+2.94)); L=float(np.linalg.norm(b-a)); t=(b-a)/L; F=lambda u,v,d,s=s:(s*(a[0]+t[0]*u+t[1]*d),y_(-5.70+v),a[1]+t[1]*u-t[0]*d); fr('cwhite',F,0,L,0,5.70,.012)
        for u0,u1 in((.30,L/2-.12),(L/2+.12,L-.30)): ring('wmould',F,R(u0,u1,.42,5.34),[(0,.01),(0,.07),(.05,.10),(.13,.05),(.19,.012)])
        c0=CID[0]; quad('cwhite',[V(4.5,-5.7,zl-.762),V(4.5,0,zl-.762),V(4.62,0,zl+.006),V(4.62,-5.7,zl+.006)],[(0,0),(1.5,0),(1.5,.15),(0,.15)]); seen(c0,(s,0,-.3)); box('soak',*sorted((s*4.50,s*5.0)),y_(-5.86),y_(-5.52),zl-.80,zl+.02,grain='z',skip='+z')
        # rails: from the landing up to the deck, and down to the foot newel
        P=[(s*x,y_(PY),nose(zl,x)) for x in np.linspace(5.05,9.65,6)]; balus('up',P,2.60,.66,'slope',h=2.7,own=ramp)
        k=[i for i in range(len(C_)) if C_[i][1]<-6.03]; Cs=[tuple(C_[i]) for i in k[:-1]]+[(7.84,-13.46)]; Ts=[float(Ti[i]) for i in k[:-1]]+[8.62]; P=[(s*x,y_(Y),zl-t*RR) for (x,Y),t in zip(Cs,Ts)]; top=np.interp(Ts,[0,1,2,3,4,5,5.46,5.9,6.32,6.72,7.11,7.48,7.83,8.05,8.62],[2.90,2.93,2.91,2.89,2.83,2.78,2.77,2.73,2.67,2.63,2.60,2.55,2.50,2.445,2.73]); Q=np.array(P); l=np.r_[0,np.cumsum(np.hypot(*np.diff(Q[:,:2],axis=0).T))]; balus('side%d'%s,P,top,.76,'slope',strips=(float(np.interp(9.9,-(Q[:,1]-y_(0)),l)),),h=3.1)
        pedestal(s*4.70,PY,zl,3.76,.35,.42,(0,1,2,3),(.50,3.30),0); finial(s*4.70,PY,zl+3.76); box('soak',s*4.70-.35,s*4.70+.35,y_(PY-.35),y_(PY+.35),zl-.95,zl,grain='z',skip='+z')
        pedestal(s*8.05,-13.45,z+RR,3.44,.35,.42,(0,1,2,3),(.50,2.98),0,tag=int(z<-10),deg=-39.5*s); z>-10 and (finial(s*8.05,-13.45,z+RR+3.44),footing(s*8.05,-13.45,-39.5*s,.40,z-1.5,z+RR))
        box('soak',s*10.0,s*10.45,y_(-5.5),y_(0),z+9-1.5,z+9-.02,grain='y')
    G=lambda u,v,d:(u,y_(v),zl-.75-d); O_=[(4.5,0.),(4.5,-5.46)]+[(q*W_(-.6)*.985,yn(-.6,q*W_(-.6))) for q in np.linspace(1,-1,9)]+[(-4.5,-5.46),(-4.5,0.)]; OL=[o for i,o in enumerate(O_) if i==0 or i==len(O_)-1 or math.dist(o,O_[i-1])>.45]; c0=CID[0]; add('cwhite',[X(x,v,zl-.76) for x,v in OL],[tuple(range(len(OL)))],[[(x/4,v/4) for x,v in OL]]); seen(c0,(0,0,-1.)); ring('wmould',G,R(-4.12,4.12,-5.28,-.38),[(0,.01),(0,.07),(.05,.10),(.13,.05),(.19,.012)]); ring('wmould',G,R(-3.62,3.62,-4.78,-.88),[(0,.012),(0,.04),(.05,.06),(.10,.04),(.10,.012)])
    # the middle rail, between a half round newel on the landing and the thick one at the foot
    no=lambda Y:-(-Y-6.8)*RR/.96; Yk=[-7.10,-7.28,-7.42,-7.61,-7.86,-8.30,-10.,-11.5,-12.6,-13.5]; top=[2.92,2.82,2.63,2.52,2.46,2.40,2.40,2.40,2.40,2.40]; T_=[(-6.86,2.78),(-7.05,2.78),(-7.16,2.74),(-7.28,2.57),(-7.42,2.30),(-7.61,2.09),(-7.86,1.91),(-8.30,no(-8.30)+2.40),(-9.0,no(-9.0)+2.40)]; K_=[(-13.95,no(-13.95)+2.40),(-14.01,-1.50),(-14.04,-1.68),(-14.09,-1.87),(-14.21,-2.04),(-14.42,-2.15),(-14.85,-2.225)]
    def own(lo):   # swan neck at the landing, straight run, and the curl down to the cap of the foot newel (photograph of Olympic, May 1911)
        q=[tuple(v) for v in crom(T_,1 if lo else 3)]+[(-11.6,no(-11.6)+2.40)]+K_[:1]+[tuple(v) for v in crom(K_,1 if lo else 3)][1:]; vrail([(-7.10-a,b-no(-7.10)) for a,b in q],2 if lo else 7,lo)
        box('soak',-.20,.02,-.15,.15,-.70,2.24,grain='z'); box('soak',6.36,7.72,-.14,.14,-3.95,-2.18,grain='z')
    balus('mid',[(0,y_(Y),zl+no(Y)) for Y in Yk],top,.60,'slope',strips=(4.08,),h=2.9,own=own)
    H=[(.265*math.cos(a),-6.49+.265*math.sin(a)) for a in np.linspace(0,pi,11)]+[(-.265,-6.91),(.265,-6.91)]; H=H[-1:]+H[:-1]; Hp=[X(x,v,zl) for x,v in H]
    for pr in([(0,0),(0,2.34),(.03,2.36),(.035,2.40),(0,2.44),(0,2.62),(.02,2.66),(.045,2.70),(.06,2.73)],[(.06,2.73),(.075,2.74),(.09,2.78),(.085,2.82),(.055,2.86)]): sweep('soak',Hp,pr,closed=True,caps=False)
    N=[(x*1.21,-6.57+(v+6.57)*1.16) for x,v in H]; add('soak',[X(x,v,zl+2.86) for x,v in N],[tuple(range(len(N)))],[[(x/4,v/2) for x,v in N]]); box('soak',-.262,.262,y_(-6.91),y_(-6.68),zl-.52,zl-.001,grain='z'); SOLID.append((-.34,.34,-.42,.36,0,2.86,(0,y_(-6.57),zl,0.)))
    for a in(.45,1.1,pi-1.1,pi-.45): F=lambda u,v,d,a=a:(math.cos(a)*(.267+d)-math.sin(a)*u,y_(-6.49+math.sin(a)*(.267+d)+math.cos(a)*u),zl+v); ring('soak',F,R(-.065,.065,.30,2.18),[(0,0),(.012,.02),(.03,.012),(.03,0)])   # slender panels
    pedestal(0,-15.4,z+RR,2.80,.55,.42,(0,1,2,3),(.46,2.34),0)
flight(-9.); flight(-18.)
for z in(0.,-9.):   # the edge of the opening: straight sides, corner posts
    for s in(-1,1):
        P=[(s*10.,y_(Y),z) for Y in((-6.05,-13.74) if s>0 else (-13.74,-6.05))]; balus('level',P,3.08,.82,'full',level=True)
        for Y in(PY,-14.1): pedestal(s*10.,Y,z,tag=3 if Y<-14 and z==-9. else 0); q=9.40 if Y<-14 and z==-9. else 9.67; box('soak',min(s*q,s*10.33),max(s*q,s*10.33),y_(Y-.33),y_(Y+.33),z-1.5,z,grain='z',skip='+z')
        pedestal(s*10.42,-.05,z,3.05); box('soak',s*10.42-.30,s*10.42+.30,y_(-.35),y_(.25),z+3.05,z+(7.85 if z>-5 else 7.5),grain='z',skip='-z,+z')
BOW=[tuple(p) for p in crom([(9.64,-14.1),(9.12,-14.13),(8.58,-14.33),(8.13,-14.80),(7.83,-15.42)],3)[:-1]]+[(8*math.cos(a),-14.1+5.4*math.sin(a)) for a in np.linspace(-.245,-pi/2+.045,14)]; BOW[-1]=(.36,-19.5)
b_=np.array(BOW); bl=np.r_[0,np.cumsum(np.hypot(*np.diff(b_,axis=0).T))]; sb=float(np.interp(-5.55,-b_[:,0],bl))
for s in(1,-1): P=[(s*x,y_(Y),0.) for x,Y in BOW][::s]; balus('bow%d'%s,P,3.08,.82,'bow',strips=(sb if s>0 else bl[-1]-sb,),level=True)
for s in(1,-1): P=[(s*9.64,y_(-14.02),-9.),(s*8.42,y_(-13.53),-9.)][::s]; balus('ret%d'%s,P,3.08,.82,'ret',level=True)
for x in(-9.85,0.,9.85): pedestal(x,-19.4 if x else -19.5,0.,tag=1); column(x,-19.4 if x else -19.5,3.14,7.85); pedestal(x,-19.4,-9.,tag=2); column(x,-19.4,-5.86,-1.5)
box('soak',-.33,.33,y_(-19.83),y_(-19.17),-1.5,0.,grain='z',skip='+z')
for s in(-1,1):
    for Y in(PY,-14.1): column(s*10.,Y,3.14,7.85); column(s*10.,Y,-5.86,-1.5)
# ---------------- the wall with the clock. u: ship x, v: height, d: out of the wall. Measured in Welch's photograph
FA=WY(YW,-1); ROPE=(908,868,2.56); LAUR=(864,800,4.8); EGG=(1020,980,3.4)
def wrap(m,x0,x1,d,z,prof): c0=CID[0]; sweep(m,[(x0,YW,z),(x0,YW-d,z),(x1,YW-d,z),(x1,YW,z)],prof,caps=False); seen(c0,('from',((x0+x1)/2,YW+.8,z+max(v for _,v in prof)/2)))   # a moulding taken round something that stands out by d: (outset, height)
def strip(F,p,q,w,row,d,m='ascarve'):   # a carved band from p to q, w wide to its left
    p,q=np.array(p,float),np.array(q,float); t=q-p; L=float(np.hypot(*t)); n=np.array([-t[1],t[0]])/L*w; c0=CID[0]; quad(m,[F(*a,d) for a in(p,q,q+n,p+n)],[(0,1-row[0]/1024),(L/row[2],1-row[0]/1024),(L/row[2],1-row[1]/1024),(0,1-row[1]/1024)]); seen(c0,np.subtract(F(*p,1.),F(*p,0.)))
def flatp(m,F,P,d): c0=CID[0]; poly(m,F,P,d,uvf=lambda a,b:(b/4,a/2)); seen(c0,np.subtract(F(*P[0],1.),F(*P[0],0.)))   # a flat board of any outline, grain upright
def shaft(x0,x1,z0,z1,d,rim=.10,dep=.055,rope=True):   # a post against the wall with a sunk panel, edged with a carved bead
    c0=CID[0]; wallr('soak',FA,x0,x1,z0,z1,((x0+rim,x1-rim,z0+rim,z1-rim),),d,turn=True); seen(c0,(0,-1,0)); ring('soak',FA,R(x0+rim,x1-rim,z0+rim,z1-rim),[(0,d),(.02,d+.012),(.045,d-.01),(.05,d-dep)]); fr('soak',FA,x0+rim+.05,x1-rim-.05,z0+rim+.05,z1-rim-.05,d-dep,turn=True)
    for x,s in((x0,-1.),(x1,1.)): c0=CID[0]; quad('soak',[FA(x,z0,0),FA(x,z1,0),FA(x,z1,d),FA(x,z0,d)],[(z0/4,0),(z1/4,0),(z1/4,d/2),(z0/4,d/2)]); seen(c0,(s,0,0))
    if rope: a,b,c,e=x0+rim+.05,x1-rim-.05,z0+rim+.05,z1-rim-.05; [strip(FA,p,q,.05,ROPE,d-dep+.012) for p,q in(((b,c),(b,e)),((a,e),(a,c)))]
def arcsw(m,prof,row=None,n=40,r0=None):   # taken round the arch: (radius, d)
    A=np.linspace(0,pi,n+1); s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(prof),axis=0).T))]; r0=r0 or prof[0][0]; gridF(m,FA,[[(r*math.cos(a),5.3+r*math.sin(a),d) for r,d in prof] for a in A],[[((a*r0/row[2]),1-(row[0]+(row[1]-row[0])*x/s[-1])/1024) if row else (a*r0/4,x/2) for x in s] for a in A])
rect('oakw',FA,-10.3,10.3,-4.2,8.30,0,turn=True); rect('oakw',FA,-10.3,10.3,-13.3,-4.2,0,turn=True)
def clockwall():
    zl=-3.5; A=[(1.975*math.cos(a),5.3+1.975*math.sin(a)) for a in np.linspace(0,pi,13)]; flatp('oakw',FA,[(-1.975,-.77),(1.975,-.77)]+A,.13); ring('soak',FA,arch(0,-.25,1.5,5.55,28),[(0,.13),(.02,.155),(.05,.165),(.08,.155),(.10,.13)])
    # the arch: a rope of beads, a plain band, laurel leaves
    arcsw('soak',[(1.955,.13),(1.955,.35),(1.965,.37)]); arcsw('ascarve',[(1.965,.372),(2.01,.385),(2.055,.372)],ROPE); arcsw('soak',[(2.055,.37),(2.065,.43),(2.25,.43),(2.262,.455),(2.27,.455)]); arcsw('ascarve',[(2.27,.458),(2.345,.478),(2.42,.458)],LAUR); arcsw('soak',[(2.42,.455),(2.43,.485),(2.455,.485),(2.455,.05)])
    for s in(-1,1):
        a,b=sorted((s*1.82,s*2.40)); shaft(a,b,-.27,4.70,.42); wrap('soak',a,b,.42,-.75,[(.10,0),(.10,.20),(.06,.26),(.03,.36),(0,.48)]); wrap('soak',a,b,.42,4.68,[(0,0),(.03,.03),(.03,.09),(0,.12),(0,.24),(.03,.27),(.03,.41),(.08,.45),(.14,.49),(.14,.57),(-.35,.57)]); c0=CID[0]; [strip(FA,(a-.03,z),(b+.03,z),.12,EGG,.452) for z in(4.955,)]
        # carving over the arch, after the photograph: only where there is carving or board to be seen
        H=carH[:783,:667]; st=9; nu,nv=667//st,783//st; U=lambda i:-2.47+i*st/290; Z=lambda j:7.99-j*st/290; hh=lambda i,j:float(H[min(782,j*st),min(666,i*st)]); V=[];Fc=[];Uv=[];ix={}
        for i in range(nu):
            for j in range(nv):
                q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
                if max(math.hypot(U(k),Z(l)-5.3) for k,l in q)<2.40 or U(i)<-2.45: continue
                for p in q:
                    if p not in ix: ix[p]=len(V); V.append(FA(-s*U(p[0]),Z(p[1]),.055+.27*hh(*p)))
                Fc.append(tuple(ix[p] for p in q)); Uv.append([(k*st/2048,1-l*st/1024) for k,l in q])
        c0=CID[0]; add('ascarve',V,Fc,Uv); seen(c0,(0,-1,0))
        # pilasters beside it, down to the landing
        a,b=sorted((s*3.1,s*4.12)); slab('oakw',FA,a,b,zl,8.0,0,.42,turn=True); wrap('soak',a,b,.42,zl,[(.14,0),(.14,.42),(.10,.50),(.06,.56),(.06,2.52),(.10,2.56),(.16,2.62),(.18,2.70),(.12,2.76),(.04,2.84),(0,2.92)]); slab('oakw',FA,a-.064,b+.064,zl+.54,zl+2.53,.40,.484,turn=True); wrap('soak',a,b,.42,7.48,[(0,0),(.05,.03),(.06,.08),(.03,.12),(0,.14)]); wrap('soak',a,b,.42,7.74,[(0,0),(.04,.05),(.09,.11),(.09,.16),(.15,.22),(.15,.28),(0,.28)])
    # below the arch: a wide panel under a moulded ledge
    slab('oakw',FA,-2.65,2.65,zl,-.95,0,.58,turn=True); wrap('soak',-2.65,2.65,.58,zl,[(.10,0),(.10,.25),(.07,.31),(0,.36)]); wrap('soak',-2.65,2.65,.58,-1.22,[(0,0),(.03,.03),(.03,.07),(.0,.10),(0,.24),(.05,.27),(.11,.33),(.15,.38),(.15,.45),(-.6,.45)]); G=lambda u,v,d:FA(u,v,d+.58); ring('soak',G,R(-2.25,2.25,-2.98,-1.52),RAISE_)
    for u0,u1 in((-3.1,-2.65),(2.65,3.1)): hsweep('soak',FA,u0,u1,-.95,DADO); hsweep('soak',FA,u0,u1,zl,BASE)
    # the console over the arch, carved with leaves
    K=[(.44,6.99),(.55,7.01),(.61,7.08),(.58,7.16),(.51,7.21),(.52,7.31),(.57,7.42),(.67,7.54),(.78,7.66),(.87,7.77),(.90,7.86),(.88,7.94),(.82,7.99)]; hw=np.interp([z for _,z in K],[6.96,7.07,7.2,7.32,7.54,7.78,8.04],[.19,.20,.165,.17,.20,.235,.25]); s_=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(K),axis=0).T))]/1.55; gridF('ascarve',FA,[[(q*w,z,d+o) for q,o in((-1,0),(-.9,.03),(-.5,.0),(-.1,.03),(.1,.03),(.5,.0),(.9,.03),(1,0))] for (d,z),w in zip(K,hw)],[[((830+q*130)/2048,1-(652*(1-min(1.,a)))/1024) for q in(-1,-.9,-.5,-.1,.1,.5,.9,1)] for a in s_])
    for s in(-1,1):
        c0=CID[0]; grid('soak',[[FA(s*w,z,d),FA(s*w,z,.05)] for (d,z),w in zip(K,hw)],[[(z/4,d/2),(z/4,0)] for d,z in K]); seen(c0,(s,0,0))
        for zc,dc,r,w in((7.84,.74,.140,.25),(7.10,.50,.09,.20)): t=np.linspace(0,1,22); tube('soak',[FA(s*(w+.012),zc+r*(1-.85*a)*math.sin(1.4-a*12),dc+r*(1-.85*a)*math.cos(1.4-a*12)) for a in t],np.linspace(.03,.016,22),5,cap=False); ball('soak',FA(s*(w+.01),zc,dc),r*.24,n=4,m=7)
    case()
RAISE_=[(0,0),(0,.05),(.06,.085),(.12,.07),(.16,.035),(.20,.03),(.22,0)]
def case():   # the clock: an eared oak frame, volutes under the cornice, drops of husks at both sides, a white dial
    O_=[(-.88,2.80),(.88,2.80),(.88,4.72),(.42,4.72),(.42,4.98),(-.42,4.98),(-.42,4.72),(-.88,4.72)]; ring('soak',FA,O_,[(0,.10),(0,.47),(.03,.50),(.085,.50),(.11,.46),(.14,.45),(.17,.39)]); flatp('oakw',FA,[(-.71,2.97),(.71,2.97),(.71,4.55),(.25,4.55),(.25,4.81),(-.25,4.81),(-.25,4.55),(-.71,4.55)],.39)
    pr=[(-.30,0),(.08,0),(.11,.03),(.12,.07),(.09,.13),(.03,.19),(-.10,.24)]; wrap('soak',-.88,.88,.44,2.76,pr); wrap('soak',-.42,.42,.55,2.81,pr)
    [strip(FA,p,q,.055,ROPE,.40) for p,q in(((.70,3.02),(.70,4.50)),((-.70,4.50),(-.70,3.02)),((.245,4.56),(.245,4.78)),((-.245,4.78),(-.245,4.56)))]
    ring('soak',FA,R(-.61,.61,3.24,4.46),[(0,.39),(0,.47),(.03,.505),(.07,.505),(.095,.46),(.13,.46),(.15,.43)]); fr('soak',FA,-.46,.46,3.39,4.31,.43,turn=True); ring('soak',FA,R(-.19,.19,4.50,4.77),[(0,.39),(0,.42),(.02,.435),(.045,.42),(.05,.40)])
    zc=3.85; A=np.linspace(0,2*pi,41); [gridF(m,FA,[[(r*math.cos(a),zc+r*math.sin(a),d) for r,d in B] for a in A],[[(a*.1,i*.03) for i in range(len(B))] for a in A]) for m,B in(('soak',[(.425,.43),(.425,.50),(.405,.535),(.375,.535),(.362,.50)]),('sbrass',[(.362,.50),(.352,.505),(.340,.485),(.335,.462),(.332,.436)]))]; c0=CID[0]; add('asdial',[FA(.336*math.cos(a),zc+.336*math.sin(a),.438) for a in A[:-1]],[tuple(range(40))],[[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in A[:-1]]]); seen(c0,(0,-1,0))
    for h,l,w,d in((280.,.185,.017,.446),(120.,.275,.012,.451)): a=math.radians(h); u,v=math.sin(a),math.cos(a); c0=CID[0]; quad('dark',[FA(-u*.05+v*w*.6,zc-v*.05-u*w*.6,d),FA(-u*.05-v*w*.6,zc-v*.05+u*w*.6,d),FA(u*l-v*w*.35,zc+v*l+u*w*.35,d),FA(u*l+v*w*.35,zc+v*l-u*w*.35,d)],[(0,0)]*4); seen(c0,(0,-1,0))   # twenty past nine, as in the photograph
    ball('dark',FA(0,zc,.448),.018,n=3,m=6)
    co=[(-.60,0),(0,0),(.03,.03),(.05,.09),(.13,.11),(.17,.12),(.17,.21),(.21,.25),(.21,.29),(-.45,.29)]; wrap('soak',-.90,.90,.40,4.98,co); wrap('soak',-.45,.45,.47,4.984,co)
    for s in(-1,1):
        t=np.linspace(0,1,24); tube('soak',[FA(s*(.575+.150*(1-.84*a)*math.cos(2.2-a*12)),4.862+.150*(1-.84*a)*math.sin(2.2-a*12),.44+.04*a) for a in t],np.linspace(.044,.021,24),6,cap=False); ball('soak',FA(s*.575,4.862,.47),.040,n=4,m=7); slab('soak',FA,*sorted((s*.44,s*.72)),4.74,4.97,.10,.38)
        for P,r in(([(.66,4.80),(.76,4.77),(.87,4.755),(.97,4.76),(1.03,4.80)],[.05,.06,.05,.035,.012]),([(.62,4.76),(.74,4.735),(.86,4.73),(.95,4.70)],[.03,.04,.035,.012])): tube('soak',[FA(s*a,b,.40) for a,b in P],r,6,cap=False)
        for i in range(6):   # husks, each growing out of the one above
            z=4.70-i*.283; c0=CID[0]; grid('soak',[[(s*.955+math.cos(a)*r*(1+.16*math.cos(3*a+i)),YW-.24+math.sin(a)*r*(1+.16*math.cos(3*a+i)),z-h) for h,r in((0,.018),(.03,.045),(.10,.068),(.19,.058),(.255,.030),(.285,.014))] for a in np.linspace(0,2*pi,10)],[[(h*.5,k*.05) for h in range(6)] for k in range(10)]); seen(c0,('from',(s*.955,YW-.24,z-.14))); [tube('soak_d',[(s*.955+math.cos(a)*q,YW-.24+math.sin(a)*q,z-h) for q,h in((.03,.0),(.072,.05),(.080,.12),(.062,.18))],[.012,.022,.018,.005],4,cap=False) for a in(0.,2.1,4.2)]
clockwall()
def rake(zl,hi):   # the panelling beside the side flights follows the steps
    for s in(-1,1):
        n=lambda x:nose(zl,x); zc=lambda x:n(x)+2.6+(.357*(x-9.1)**2 if x>9.1 else 0); q=lambda P:[(s*a,b) for a,b in P][::s]; X=[4.12,4.5,6.,7.7,9.1,9.4,9.7,10.05]
        gridF('soak',FA,[[(s*x,zc(x)+a,d) for a,d in DADO] for x in X],[[(x/4,j*.03) for j in range(len(DADO))] for x in X]); gridF('soak',FA,[[(s*x,n(x)+a,d) for a,d in[(-.62,.10),(.36,.10),(.42,.06),(.46,.0)]] for x in(3.95,10.)],[[(x/4,a) for a in(0,.48,.52,.55)] for x in(3.95,10.)])
        for a,b in((4.85,7.55),(9.0,9.62)): ring('soak',FA,q([(a,n(a)+.82),(b,n(b)+.82),(b,zc(b)-.35),(a,zc(a)-.35)]),RB); ring('soak',FA,q([(a,zc(a)+.45),(b,zc(b)+.45),(b,hi(b)),(a,hi(a))]),[(0,0),(0,.05),(.04,.08),(.10,.06),(.15,.025),(.17,0)])
        a,b=7.80,8.62; c0=CID[0]; T=lambda x:hi(x)+(.32 if zl>-5 else .4); quad('soak',[FA(s*x,z,.07) for x,z in((a,n(a)),(b,n(b)),(b,T(b)),(a,T(a)))],[(z/4,x/2) for x,z in((a,n(a)),(b,n(b)),(b,T(b)),(a,T(a)))]); seen(c0,(0,-1,0)); [quad('soak',[FA(s*x,n(x),0),FA(s*x,T(x),0),FA(s*x,T(x),.07),FA(s*x,n(x),.07)],[(0,0),(2,0),(2,.04),(0,.04)]) for x in(a,b)]
        if zl>-5: hsweep('soak',FA,*sorted((s*a,s*b)),7.48,[(0,.07),(.03,.10),(.08,.10),(.12,.07)]); hsweep('soak',FA,*sorted((s*3.95,s*9.95)),7.80,[(0,0),(.05,.05),(.12,.12),(.18,.12),(.20,.0)])
rake(-3.5,lambda x:7.55); rake(-12.5,lambda x:-3.75+.554*(x-4.62)-.55)
# over the lower landing: plain panels (a guess)
hsweep('soak',FA,-4.0,4.0,-12.5,BASE); hsweep('soak',FA,-4.0,4.0,-9.9,DADO); [ring('soak',FA,R(a,b,c,e),RB) for a,b in((-3.95,-1.6),(-1.3,1.3),(1.6,3.95)) for c,e in((-11.7,-10.2),(-9.45,-4.75))]; [slab('soak',FA,a,b,-9.73,-4.27,0,.07) for a,b in((-1.56,-1.34),(1.34,1.56))]
slab('soak',FA,-9.95,9.95,7.99,8.30,0,.46); friezeband(FA,-9.95,9.95,8.02,.26,.47)
for s in(-1,1): fr('cwhite',FA,*sorted((s*10.3,s*12.6)),-9.,-.6,.02); hsweep('wmould',FA,*sorted((s*10.75,s*12.6)),-9.,BASE); hsweep('wmould',FA,*sorted((s*10.75,s*12.6)),-6.3,DADO); [ring('wmould',FA,R(*sorted((s*10.95,s*12.4)),c,e),RB) for c,e in((-8.2,-6.5),(-5.9,-1.5))]; hsweep('wmould',FA,*sorted((s*10.3,s*12.6)),-1.0,[(0,0),(.03,.05),(.10,.07),(.16,.14),(.25,.18),(.33,.26),(.40,.26)])
# ---------------- the dome: an oval ring of oak and white mouldings, 120 brackets, 360 dentils, 24 bays of leaded glass
A0,B0,CY=9.93,9.25,-9.8
def rpt(a,s,z): return ((A0-s)*math.cos(a),y_(CY+(B0-s)*math.sin(a)),z)
def ringsw(m,prof,row=None,n=96,rep=None,up=None):   # prof: (inwards from the lower edge of the oak, height)
    A=np.linspace(0,2*pi,n+1); s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(prof),axis=0).T))]; c0=CID[0]; grid(m,[[rpt(a,q,z) for q,z in prof] for a in A],[[(k/n*rep,1-(row[0]+(row[1]-row[0])*x/s[-1])/1024) if row else (k/n*15,x/2) for x in s] for k in range(n+1)]); seen(c0,('to',(0,y_(CY),8.2)))
ringsw('soak',[(-.25,8.31),(-.25,8.06),(-.20,8.03),(0,8.03),(0,8.06),(-.03,8.075),(-.03,8.10),(-.06,8.12)]); ringsw('soak',[(-.06,8.40),(-.03,8.405),(-.03,8.425),(-.06,8.43)]); A=np.linspace(0,2*pi,97); c0=CID[0]; f_=lambda k:(460+1588*((k%12)/12 if k%12 or k==0 else 1.))/2048
for k in range(96): i=k%12; quad('carve',[rpt(A[k],-.058,8.12),rpt(A[k+1],-.058,8.12),rpt(A[k+1],-.058,8.40),rpt(A[k],-.058,8.40)],[((460+1588*i/12)/2048,1-745/1024),((460+1588*(i+1)/12)/2048,1-745/1024),((460+1588*(i+1)/12)/2048,1-668/1024),((460+1588*i/12)/2048,1-668/1024)])
seen(c0,('to',(0,y_(CY),8.2)))
ringsw('wmould',[(-.07,8.43),(.22,8.43),(.26,8.40),(.34,8.385),(.42,8.40),(.46,8.43),(.58,8.43),(.585,8.41),(.62,8.41),(.62,8.435),(.66,8.435),(.66,8.46),(.70,8.465)]); ringsw('aswhite',[(.70,8.465),(.735,8.51),(.735,8.555),(.715,8.595)],(976,912),rep=8.25)
ringsw('wmould',[(.715,8.595),(.76,8.60),(.76,8.655),(.80,8.66),(.80,8.73),(.84,8.735),(.84,9.05),(1.10,9.05),(1.10,9.10),(1.06,9.11),(1.06,9.24),(1.12,9.245),(1.12,9.27),(1.105,9.285),(1.05,9.34),(1.035,9.40),(1.08,9.45),(1.13,9.47)])
for k in range(120):
    a=2*pi*(k+.5)/120; da=.118/9.0; K=[(.84,8.80),(.90,8.785),(.965,8.81),(1.0,8.875),(.985,8.945),(1.01,9.0),(1.05,9.05)]; c0=CID[0]; grid('wmould',[[rpt(a+q*da,s,z) for q in(-1,-.35,.35,1)] for s,z in K],[[(0,0)]*4]*len(K)); seen(c0,('to',(0,y_(CY),8.)))
    for q in(-1,1): c0=CID[0]; P=[rpt(a+q*da,s,z) for s,z in K]+[rpt(a+q*da,.84,9.05)]; add('wmould',P,[tuple(range(len(P)))],[[(0,0)]*len(P)]); seen(c0,(-q*math.sin(a),q*math.cos(a),0.))
for k in range(360):
    a=2*pi*(k+.5)/360; da=.30*2*pi/360; c0=CID[0]; p=lambda q,s,z:rpt(a+q*da,s,z); quad('wmould',[p(-1,1.115,9.118),p(1,1.115,9.118),p(1,1.115,9.235),p(-1,1.115,9.235)],[(0,0)]*4); quad('wmould',[p(-1,1.06,9.118),p(1,1.06,9.118),p(1,1.115,9.118),p(-1,1.115,9.118)],[(0,0)]*4); seen(c0,('to',(0,y_(CY),8.)))
    for q in(-1,1): c0=CID[0]; quad('wmould',[p(q,1.06,9.118),p(q,1.115,9.118),p(q,1.115,9.235),p(q,1.06,9.235)],[(0,0)]*4); seen(c0,(-q*math.sin(a),q*math.cos(a),0.))
DA,DB_,DH,DZ=A0-1.13,B0-1.13,3.47,9.47; dp=lambda a,f:(DA*math.cos(f)*math.cos(a),y_(CY+DB_*math.cos(f)*math.sin(a)),DZ+DH*math.sin(f)); rd=pi/180
A=np.arange(0,361,3.75); PH=[0,3,7,12,18,25,32,40,48,56,64,70,75]; c0=CID[0]; grid('asdome',[[dp(a*rd,f*rd) for f in PH] for a in A],[[((a+7.5)/60,f/75.) for f in PH] for a in A]); seen(c0,('to',(0,y_(CY),4.)))
c0=CID[0]; grid('asglass',[[dp(a*rd,f*rd) for f in(75,81,90)] for a in np.arange(0,361,15.)],[[(0,0)]*3]*25); seen(c0,('to',(0,y_(CY),4.))); tube('iron',[dp(a*rd,74.8*rd) for a in np.arange(0,361,15.)],.05,5,cap=False); tube('iron',[dp(a*rd,85.5*rd) for a in np.arange(0,361,30.)],.03,4,cap=False); [tube('iron',[dp(a*rd,75*rd),dp(a*rd,85.5*rd)],.022,3,cap=False) for a in np.arange(0,360,30.)]; lathe('iron',[(0,-.18),(.05,-.14),(.11,-.05),(.16,.0),(.16,.05)],(0,y_(CY),DZ+DH-.05),12)
# ---------------- oak walls of the halls: base, dado, raised panels, narrow fluted strips, carved frieze and cornice
def FW(p,q,d0=0.):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); F=lambda u,v,d:(p[0]+t[0]*u+n[0]*(d+d0),p[1]+t[1]*u+n[1]*(d+d0),v); ax=0 if abs(t[0])>abs(t[1]) else 1; return F,L,(lambda c:(c-p[ax])/t[ax])
def raised(F,a,b,c,e,m='soak'): ring(m,F,R(a,b,c,e),RB)
def casing(F,a,b,z,h,w=.35,m='soak'): ring(m,lambda u,v,d:F(u,max(v,z-.004),d),R(a-w,b+w,z-.58,z+h+w),[(i*w/.35,d) for i,d in CAS])   # no foot piece: under the floor of A Deck it showed in the reception room's ceiling
def lining(F,a,b,z,h,dep,m='soak',sill='tread'):
    for x,sg in((a,1),(b,-1)): c0=CID[0]; quad(m,[F(x,z,0),F(x,z,-dep),F(x,z+h,-dep),F(x,z+h,0)],[(z/4,0),(z/4,dep/2),((z+h)/4,dep/2),((z+h)/4,0)]); seen(c0,sg*np.subtract(F(1.,z,0),F(0.,z,0)))
    c0=CID[0]; quad(m,[F(a,z+h,0),F(b,z+h,0),F(b,z+h,-dep),F(a,z+h,-dep)],[(a/4,0),(b/4,0),(b/4,dep/2),(a/4,dep/2)]); seen(c0,(0,0,-1.)); c0=CID[0]; quad(sill,[F(a,z+.004,.0),F(b,z+.004,.0),F(b,z+.004,-dep),F(a,z+.004,-dep)],[(0,0),((b-a)/3,0),((b-a)/3,dep/3),(0,dep/3)]); seen(c0,(0,0,1.))
class O: pass
def op(k,c,w,h=6.5,sill=0.,dep=.4,**x): o=O(); o.k,o.c,o.w,o.h,o.sill,o.dep=k,c,w,h,sill,dep; o.__dict__.update(x); return o   # door: an opening down to the floor, win: arched, h = height of its spring, free: leave the wall plain
def arnd(F,P,*q):   # the wall round an arched opening, with the grain upright like the rest
    a=ACC[(GRP[0],'oakw')]; n=len(a['uv']); c0=CID[0]; around('oakw',F,P,*q); a['uv'][n:]=[[(b/2,a_*2) for a_,b in f] for f in a['uv'][n:]]; seen(c0,np.subtract(F(0,0,1.),F(0,0,0.)))
def face(p,q,deck,ops=(),bay=2.95,fr=True):
    z0,zc=DK[deck]; z1=zc; F,L,U=FW(p,q); H=[]; cut=[]
    for o in ops:
        u=U(o.c); a,b=u-o.w/2,u+o.w/2; o.a,o.b,o.F=a,b,F
        if o.k=='win': m=.24; t=z0+o.h+o.w/2+m; arnd(F,arch(u,z0+o.sill,o.w/2,o.h-o.sill,12),a-m,b+m,z0+o.sill,t,0); H.append((a-m,b+m,z0+o.sill,t)); cut.append((a-.42,b+.42,'w',o))
        elif o.k=='door': H.append((a,b,z0,z0+o.h)); cut.append((a-.38,b+.38,'d',o)); casing(F,a,b,z0,o.h); lining(F,a,b,z0,o.h,o.dep)
        else: cut.append((a,b,'f',o))
    c0=CID[0]; wallr('oakw',F,0,L,z0,z1,H,turn=True); seen(c0,np.subtract(F(0,0,1.),F(0,0,0.))); cut.sort(key=lambda c:c[0]); e=0.; J=[]
    for c in cut+[(L,L,'e',None)]:
        if c[0]-e>.05: J.append((e,c[0],e>0,c[0]<L-1e-3))
        e=max(e,c[1])
    y0,y1=z0+3.05,z1-1.2; low=lambda a,b:raised(F,a,b,z0+.85,z0+2.55); lo,run=0.,[]
    for c in cut:   # base and dado run on under the windows and stop at the doors
        if c[2]=='d': run.append((lo,c[0]+.03)); lo=c[1]-.03
        if c[2]=='w': low(c[3].a+.08,c[3].b-.08)
    for a,b in run+[(lo,L)]:
        if b-a>.05: hsweep('soak',F,a,b,z0,BASE); hsweep('soak',F,a,b,z0+2.7,DADO)
    bays=[]
    for a,b,l,r_ in J:
        w=b-a
        if w<.60: continue
        if w<1.25: bays.append(('f',(a+b)/2)); continue
        n=max(1,round(w/bay)); ma,mb=(.14 if l else .34),(.14 if r_ else .34); w/=n
        for i in range(n):
            if i: bays.append(('f',a+i*w))
            bays.append(('p',a+i*w+(.42 if i else ma),a+(i+1)*w-(.42 if i<n-1 else mb)))
    for k,*v in bays:
        if k=='p': low(*v); raised(F,*v,y0,y1)
        else: onF('pil_'+deck,F,v[0],z0)
    if fr: friezeband(F,.17,L-.17,z1-.64)
    return F,L,U
def onF(name,F,u,z,d=0.,turn=0.): o=np.array(F(u,z,0.),float); n=np.array(F(u,z,1.),float)-o; q=o+n*d; put(name,q[0],q[1],q[2],math.degrees(math.atan2(-n[0],n[1]))+turn)
def cornice(P,z1,closed=True):
    P=[(x,y,z1-.86) for x,y in P]; c0=CID[0]; sweep('soak',P[::-1],[(d,v) for v,d in CORN][::-1],closed=closed,caps=False)
def piece_(name):
    from furn import _made,_build
    if name not in _made: _build(name,name,False)
def leaf(name,F,a,b,z,d=-.20,inward=True):   # hung at u=a, shut against u=b
    P,Q=np.array(F(a,z,d),float),np.array(F(b,z,d),float); N=np.array(F(a,z,d+1.),float)-P; t=Q-P; w=float(np.linalg.norm(t)); s=1 if t[0]*N[1]-t[1]*N[0]>0 else -1; piece_(name); swing(name,P[0],P[1],P[2],math.degrees(math.atan2(t[1],t[0])),w,s if inward else -s)
def corner(x,y,z0,z1,w=.20):   # an oak post that wraps an outer corner and takes the ends of the mouldings
    c0=CID[0]
    for i in range(4):
        F=[lambda u,o,v:(x+u,y-w-o,v),lambda u,o,v:(x+w+o,y+u,v),lambda u,o,v:(x-u,y+w+o,v),lambda u,o,v:(x-w-o,y-u,v)][i]
        for a,b in((z0+.52,z1-.52),(z1-.45,z1-.13)): quad('soak',[F(-w,0,a),F(w,0,a),F(w,0,b),F(-w,0,b)],[(a/4,-w/2),(a/4,w/2),(b/4,w/2),(b/4,-w/2)])
        for pr in([(.06,z0),(.06,z0+.52),(0,z0+.52)],[(0,z1-.52),(.03,z1-.52),(.03,z1-.45),(0,z1-.45)],[(0,z1-.13),(.05,z1-.13),(.05,z1)]):
            for (e,a),(g,b) in zip(pr,pr[1:]): quad('soak',[F(-w-e,e,a),F(w+e,e,a),F(w+g,g,b),F(-w-g,g,b)],[(a/4,-w/2),(a/4,w/2),((b+abs(g-e))/4,w/2),((b+abs(g-e))/4,-w/2)])
def flute(h,w=.46,d=.13,n=4):
    F=lambda u,v,q:(u,q,v); m=.045; p=(w-2*m)/n; U=[-w/2,-w/2+m]; Q=[d,d]
    for i in range(n):
        u=-w/2+m+i*p
        for t in(.12,.27,.5,.73,.88): U.append(u+p*t); Q.append(d-.030*math.sin(pi*(t-.12)/.76))
        U.append(u+p); Q.append(d)
    U.append(w/2); Q.append(d); a,b=.62,h-.66; grid('sflute',[[F(u,v,q) for v in(a,b)] for u,q in zip(U,Q)],[[(v/4,u/2) for v in(a,b)] for u in U])
    for s in(-1,1): quad('soak',[F(s*w/2,a,0),F(s*w/2,b,0),F(s*w/2,b,d),F(s*w/2,a,d)],[(a/4,0),(b/4,0),(b/4,d/2),(a/4,d/2)])
    bx=lambda e,q,v0,v1:box('soak',-w/2-e,w/2+e,0,d+q,v0,v1,grain='z' if v1-v0>.2 else 'x',skip='-y'); bx(.07,.06,0,.50); bx(.04,.035,.50,.58); bx(.02,.015,.58,.62); bx(.03,.03,h-.66,h-.60); bx(0,.0,h-.60,h-.30); bx(.03,.03,h-.30,h-.24); bx(.06,.06,h-.24,h-.13); bx(.09,.09,h-.13,h)
def flutefar(h,w=.46,d=.13): box('soak',-w/2,w/2,0,d,0,h,grain='z',skip='-y,-z,+z'); box('soak',-w/2-.07,w/2+.07,0,d+.06,0,.55,grain='z',skip='-y,-z'); box('soak',-w/2-.08,w/2+.08,0,d+.08,h-.24,h,grain='x',skip='-y')
for k,h in(('A',8.95-.86),('C',8.4-.86)): piece('pil_'+k,.6,.25,h,body=(),src='Welch H1579, 1911')(lambda h=h:flute(h)); far('pil_'+k)(lambda h=h:flutefar(h))
def window(w,sill,spr,lo=False):   # arched window in a square carved frame, two uprights, four cross bars and a fan: Welch and Bedford Lemere show these windows on Olympic
    F=lambda u,v,d:(u,d,v); hw=w/2; P=arch(0,sill,hw,spr-sill,8 if lo else 16); g=-.42
    ring('soak',F,P,[(-.20,0),(-.20,.05),(-.15,.09),(-.06,.07),(-.02,.09),(0,.07),(0,-.46)] if not lo else [(-.20,.0),(-.18,.08),(0,.08),(0,-.46)]); add('dayg',[F(*p,-.45) for p in P],[tuple(range(len(P)))],[[(p[0]/4,p[1]/4) for p in P]]); t=spr+hw+.12
    for a,b,c,e in((-hw-.38,-hw-.20,sill,t+.18),(hw+.20,hw+.38,sill,t+.18),(-hw-.20,hw+.20,t,t+.18)): rect('carve',F,a,b,c,e,.055,uv=(0,190/2048,0,1) if b-a<.3 else (460/2048,1,1-745/1024,1-668/1024)); box('soak',a,b,0,.05,c,e,skip='-y,+y')
    box('soak',-hw-.46,hw+.46,0,.22,sill-.13,sill,grain='x',skip='-y'); box('soak',-hw-.40,hw+.40,0,.14,sill-.30,sill-.13,grain='x',skip='-y'); b=lambda p,q,t=.030:tube('soak',[F(*p,g),F(*q,g)],t,3 if lo else 4,cap=False)
    for s in(-.33,.33): b((s*hw,sill),(s*hw,spr+hw*.30))
    for k in range(1,5): b((-hw,sill+(spr-sill)*k/4),(hw,sill+(spr-sill)*k/4),.030 if k<4 else .04)
    rr=hw*.45; tube('soak',[F(rr*math.cos(t),spr+rr*math.sin(t),g) for t in np.linspace(0,pi,6 if lo else 13)],.030,3 if lo else 4,cap=False)
    for t in(pi/4,pi/2,3*pi/4): b((rr*math.cos(t),spr+rr*math.sin(t)),(hw*math.cos(t),spr+hw*math.sin(t)))
piece('win_as',2.15,.5,8,body=(),src='Welch H1579')(lambda:window(2.15,2.75,6.17)); far('win_as')(lambda:window(2.15,2.75,6.17,True))
# door leaves: hinge on the z axis, the leaf along +x
def slabdoor(w,h,holes=(),m='soak',T=.085):
    for s in(1,-1): F=lambda u,v,d,s=s:(u,s*(T+d),v); wallr(m,F,0,w,0,h,holes); [jamb(m,F,*o,0,-T) for o in holes]
    [quad(m,[(x,-T,0),(x,T,0),(x,T,h),(x,-T,h)],[(0,0),(.05,0),(.05,h/4),(0,h/4)]) for x in(0,w)]; quad(m,[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)],[(0,0),(.5,0),(.5,.1),(0,.1)])
def both(T,f): [f(lambda u,v,d,s=s:(u,s*(T+d),v)) for s in(1,-1)]
def knob(w,z=3.05,T=.085):
    prof=[(.10,0),(.10,.02),(.035,.03),(.035,.12),(.075,.15),(.085,.20),(.06,.25),(0,.26)]; t=np.linspace(0,2*pi,11); x=w-.17
    for s in(1,-1): grid('sbrass',[[(x+math.cos(a)*q,s*(T+d),z+math.sin(a)*q) for q,d in prof] for a in t],[[(0,0)]*len(prof)]*11)
def door_plain(w,h): slabdoor(w,h); both(.085,lambda F:[_ring('soak',F,R(.28,w-.28,a,b),RB) for a,b in((.35,1.9),(2.2,4.6),(4.9,h-.30))]); knob(w)
def door_low(w,h): slabdoor(w,h); both(.085,lambda F:[_ring('soak',F,R(.24,w-.24,a,b),RB) for a,b in((.35,2.2),(2.5,h-.28))]); knob(w,2.7)
def door_round(w,h,rr=.70,zc=5.0):   # to the promenade: a round light in the upper panel, as at the forward staircase
    c=w/2; O_=(c-rr,c+rr,zc-rr,zc+rr); slabdoor(w,h,(O_,)); C=[(c+rr*math.cos(t),zc+rr*math.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]]
    for s in(1,-1):
        F=lambda u,v,d,s=s:(u,s*(.085+d),v)
        for i in range(24): p,q=C[i],C[(i+1)%24]; k=lambda t:(c+rr*max(-1,min(1,1.45*math.cos(t))),zc+rr*max(-1,min(1,1.45*math.sin(t)))); a,b=k(i*pi/12),k((i+1)*pi/12); quad('soak',[F(*p,0),F(*a,0),F(*b,0),F(*q,0)],[(p[1]/4,p[0]/2),(a[1]/4,a[0]/2),(b[1]/4,b[0]/2),(q[1]/4,q[0]/2)])
        _ring('soak',F,C,[(-.14,0),(-.14,.05),(-.07,.08),(0,.05),(0,-.08)])
    add('dayg',[(x,0,z) for x,z in C],[tuple(range(24))],[[(0,0)]*24]); both(.085,lambda F:[_ring('soak',F,R(.28,w-.28,a,b),RB) for a,b in((.35,2.45),(2.85,h-.35))]); knob(w)
flat_=lambda w,h:slabdoor(w,h)
for n,w,h,f in(('dr_prom',2.75,6.86,door_round),('dr_smk',2.55,6.86,door_plain),('dr_cab',2.45,6.66,door_plain),('dr_c',2.45,6.66,door_plain),('dr_low',1.95,5.16,door_low)): piece(n,w,.17,h,body=())(lambda f=f,w=w,h=h:f(w,h)); far(n)(lambda w=w,h=h:flat_(w,h))
# ---------------- A Deck: the hall
def runs(P,deck,ops={}):
    for i,(p,q) in enumerate(zip(P,P[1:])): face((p[0],y_(p[1])),(q[0],y_(q[1])),deck,ops.get(i,()))
win=lambda Y:op('win',y_(Y),2.15,6.17,2.75)
smk=[op('door',c,2.6,6.9) for c in(-13.1,13.5)]; prm=[op('door',y_(-22.4),2.8,6.9) for _ in(0,1)]; cab=[op('door',y_(1.4),2.5,6.7) for _ in(0,1)]; W2=[win(-18.3) for _ in(0,1)]
SB=[(10.3,3.0),(10.3,0.)]; AP_=[(-27.9,-28.9),(-7.4,-28.9),(-7.4,-26.3),(7.4,-26.3),(7.4,-28.9),(27.9,-28.9),(27.9,-14.6),(20.3,-14.6),(20.3,3.0),(10.3,3.0),(10.3,0.)]; runs(AP_,'A',{0:[smk[0]],4:[smk[1]],5:[prm[1],W2[1]],7:[cab[1]]})
AQ_=[(-10.3,0.),(-10.3,3.0),(-15.45,3.0)]; runs([(-10.3,0.),(-10.3,3.0)],'A'); BQ_=[(-15.45,3.0),(-20.3,3.0),(-20.3,-14.6),(-27.9,-14.6),(-27.9,-28.9)]; runs(BQ_,'A',{1:[cab[0]],3:[prm[0],W2[0]]})
F,L,U=FW((-10.3,y_(3.0)),(-15.45,y_(3.0))); fr('oakw',F,0,L,8.3,8.95,0,turn=True)
for x,sg in((-15.45,-1),(-10.3,1)): c0=CID[0]; quad('soak',[(x,y_(3.0),0),(x,y_(3.4),0),(x,y_(3.4),8.3),(x,y_(3.0),8.3)],[(0,0),(0,.2),(2.1,.2),(2.1,0)]); seen(c0,(-sg,0,0))
for a,b in((-15.80,-15.45),): slab('soak',lambda u,v,d:(u,y_(3.0)-d,v),a,b,0,8.35,0,.10,turn=True)
slab('soak',lambda u,v,d:(u,y_(3.0)-d,v),-15.80,-10.3,8.3,8.62,0,.10); c0=CID[0]; quad('soak',[(-15.45,y_(3.0),8.3),(-10.3,y_(3.0),8.3),(-10.3,y_(3.4),8.3),(-15.45,y_(3.4),8.3)],[(0,0),(1.3,0),(1.3,.2),(0,.2)]); seen(c0,(0,0,-1.)); quad('floor',[(-15.45,y_(3.0),.0),(-10.3,y_(3.0),.0),(-10.3,y_(3.4),.0),(-15.45,y_(3.4),.0)],[(x/6+.125,(y_(Y)+250.4)/6+.875) for x,Y in((-15.45,3.),(-10.3,3.),(-10.3,3.4),(-15.45,3.4))])
q_=lambda P:[(x,y_(Y)) for x,Y in P]; cornice(q_([(-15.80,3.0),(-20.3,3.0),(-20.3,-14.6),(-27.9,-14.6),(-27.9,-28.9)]+AP_[1:]),8.95,False); cornice(q_([(-10.3,0.),(-10.3,3.0)]),8.95,False)
for x,Y in((-20.3,-14.6),(20.3,-14.6),(-7.4,-26.3),(7.4,-26.3)): corner(x,y_(Y),0,8.09)
for o in W2: onF('win_as',o.F,(o.a+o.b)/2,0)
for o,n in((smk[0],'dr_smk'),(smk[1],'dr_smk'),(prm[0],'dr_prom'),(prm[1],'dr_prom'),(cab[0],'dr_cab'),(cab[1],'dr_cab')): leaf(n,o.F,o.a+.02,o.b-.02,0.02)
# ---------------- C Deck: the hall, open to the passages at both sides
cf=[op('door',-13.2,2.5,6.7),op('door',12.65,2.5,6.7)]; ca=[op('door',-8.85,2.5,6.7),op('door',8.6,2.4,6.7)]
runs([(-23.2,-26.7),(23.2,-26.7)],'C',{0:ca}); runs([(23.2,-5.5),(10.2,-5.5)],'C',{0:[cf[1]]}); runs([(-10.2,-5.5),(-23.2,-5.5)],'C',{0:[cf[0]]}); cornice(q_([(-23.2,-26.7),(23.2,-26.7)]),-9.6,False); cornice(q_([(23.2,-5.5),(10.2,-5.5)]),-9.6,False); cornice(q_([(-10.2,-5.5),(-23.2,-5.5)]),-9.6,False)
for o in cf+ca: leaf('dr_c',o.F,o.a+.02,o.b-.02,-17.98)
for s in(-1,1):   # oak frame of the open sides, and the panelled fronts under the stairs
    for Y in(-26.7,-5.5): slab('soak',lambda u,v,d,s=s:(s*(23.2-d),u,v),y_(Y)-(.0 if Y<-20 else .40),y_(Y)+(.40 if Y<-20 else .0),-18.,-9.7,-.4,.16,turn=True)
    slab('soak',lambda u,v,d,s=s:(s*(23.2-d),u,v),y_(-26.7),y_(-5.5),-9.70,-9.3,-.4,.16)
    F=lambda u,v,d,s=s:(s*u,y_(PY)-d,v); n=lambda x:nose(-12.5,x)-.62; X=[4.3,5.5,7.6,10.2]; dz=-18+5.2
    for a,b in((4.3,5.5),(7.6,10.2)): P=[(s*a,-18.),(s*b,-18.),(s*b,min(-9.5,n(b)+.2)),(s*a,n(a)+.2)][::s]; c0=CID[0]; poly('oakw',lambda u,v,d:(u,y_(PY)-d,v),P,0,uvf=lambda a,b:(b/4,a/2)); seen(c0,(0,-1,0))
    P=[(s*5.5,dz),(s*7.6,dz),(s*7.6,n(7.6)+.2),(s*5.5,n(5.5)+.2)][::s]; c0=CID[0]; poly('oakw',lambda u,v,d:(u,y_(PY)-d,v),P,0,uvf=lambda a,b:(b/4,a/2)); seen(c0,(0,-1,0)); G=lambda u,v,d:(u,y_(PY)-d,v)
    a,b=sorted((s*5.5,s*7.6)); ring('soak',G,R(a-.24,b+.24,-18.58,dz+.24),[(i*.7,d*.8) for i,d in CAS]); lining(G,a,b,-18.,5.2,.25); hsweep('soak',G,*sorted((s*7.85,s*10.0)),-18.,BASE); hsweep('soak',G,*sorted((s*7.85,s*10.0)),-15.3,DADO); leaf('dr_low',G,a+.02,b-.02,-17.98,-.12)
    P=[(s*a,z) for a,z in((8.05,-14.85),(9.75,-14.85),(9.75,n(9.75)-.35),(8.05,n(8.05)-.35))][::s]; ring('soak',G,P,RB); raised(G,*sorted((s*8.05,s*9.75)),-17.15,-15.45)
    c0=CID[0]; quad('soak',[(s*10.2,y_(-5.5),-18.),(s*10.2,y_(PY),-18.),(s*10.2,y_(PY),-9.),(s*10.2,y_(-5.5),-9.)],[(0,0),(0,.2),(2.2,.2),(2.2,0)]); seen(c0,(s,0,0))
    # beside the lower flight: plain panelling below the string (a guess; no picture shows it)
    k=[i for i in range(len(C_)) if zlow(Ti[i])>-17.9]; B=[(s*4.74,-5.66,zlow(Ti[0]))]+[(s*C_[i][0],C_[i][1],zlow(Ti[i])) for i in k]; c0=CID[0]; grid('oakw',[[(x,y_(Y),-18.),(x,y_(Y),z+.12)] for x,Y,z in B],[[(0,Y/2),((z+18.12)/4,Y/2)] for x,Y,z in B]); seen(c0,(s,0,0))
    Pf=[(x,y_(Y),-18.) for x,Y,z in B]; Pf=Pf if s<0 else Pf[::-1]; c0=CID[0]; sweep('soak',Pf,[(0,.60),(.05,.58),(.08,.52),(.12,.45),(.12,0)],caps=False); seen(c0,(s,0,0))
    box('soak',s*10-.33,s*10+.33,y_(-6.23),y_(-5.57),-18.,-10.5,grain='z',skip='-z,+z'); [box('soak',s*10-.33-e,s*10+.33+e,y_(-6.23)-e,y_(-5.57)+e,a,b,grain='z',skip='-z') for e,a,b in((.08,-18.,-17.5),(.04,-17.5,-17.42),(.06,-10.72,-10.5))]
    SOLID.append((-.4,.4,-.4,.4,0,7.5,(s*10,y_(PY),-18.,0.)))
# ---------------- floors: pale squares of 18 inches with a dark star at every fourth place, plain linoleum and a dark line along the bottom steps and beside the well
def plate(m,z,P,uv=lambda x,y:(x/4,y/4),down=False): Q=[(x,y_(Y)) for x,Y in (P[::-1] if down else P)]; c0=CID[0]; add(m,[(x,y,z) for x,y in Q],[tuple(range(len(Q)))],[[uv(*p) for p in Q]]); seen(c0,(0,0,-1. if down else 1.))
star=lambda x,y:(x/6+.125,(y+250.4)/6+.875); mir_=lambda P:[(-x,Y) for x,Y in P][::-1]; lin_=lambda x,y:(x/3,y/3)
RET=[(10.05,-14.1),(9.64,-14.02),(8.66,-13.62),(8.2,-13.45),(8.2,-14.6),(0,-14.6)]; HF=[(0,-26.3),(7.4,-26.3),(7.4,-28.9),(27.9,-28.9),(27.9,-14.6),(20.3,-14.6),(20.3,3.0),(10.3,3.0),(10.3,0)]
def longer(P,m=.52):   # the light picture takes a flat piece only when none of its edges is shorter than .45 ft
    Q=[P[0]]
    for q in P[1:]:
        if math.dist(q,Q[-1])>m: Q.append(q)
    if math.dist(Q[-1],P[-1])>1e-6: Q[-1]=P[-1]
    return Q
for m,z,P,dn in(('floor',0.,HF+[(10,0),(10,-14.1)]+BOW+[(0,-19.5)],0),('cwhite',8.95,HF+[(9.95,0),(9.95,-19.4),(0,-19.4)],1),('floor',-9.,[(0,-21.2),(12.6,-21.2),(12.6,0),(10.05,0)]+RET,0),('cwhite',-.6,[(0,-21.2),(12.6,-21.2),(12.6,0),(10,0),(10,-14.1)]+BOW+[(0,-19.5)],1),('floor',-18.,[(0,-26.7),(23.6,-26.7),(23.6,-5.5),(10.2,-5.5),(10.2,PY),(0,PY)],0),('cwhite',-9.6,[(0,-26.7),(23.2,-26.7),(23.2,-5.5),(10.05,-5.5)]+RET,1)): P=longer(P); plate(m,z,P,star,dn); plate(m,z,mir_(P),star,dn)
c0=CID[0]; quad('soak',[(-8.2,y_(-14.6),-9.62),(8.2,y_(-14.6),-9.62),(8.2,y_(-14.6),-9.),(-8.2,y_(-14.6),-9.)],[(0,0),(4,0),(4,.3),(0,.3)]); seen(c0,(0,1.,0))
for s in(-1,1): c0=CID[0]; quad('soak',[(s*8.2,y_(-14.6),-9.62),(s*8.2,y_(-13.45),-9.62),(s*8.2,y_(-13.45),-9.),(s*8.2,y_(-14.6),-9.)],[(0,0),(.3,0),(.3,.3),(0,.3)]); seen(c0,(-s,0,0))
def off(P,k): o=np.array(P,float); T=np.gradient(o,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; return [(float(a),float(b)) for a,b in o+k*np.c_[T[:,1],-T[:,0]]]   # to the right of the way along P
def band(P0,P1,z,s=1): c0=CID[0]; grid('line',[[(s*a,y_(b),z),(s*c,y_(d),z)] for (a,b),(c,d) in zip(P0,P1)],[[(a/3+b/3,0),(a/3+b/3,.09)] for a,b in P0]); seen(c0,(0,0,1.))
def flat2(P0,P1,z,s=1): c0=CID[0]; grid('lino',[[(s*a,y_(b),z),(s*c,y_(d),z)] for (a,b),(c,d) in zip(P0,P1)],[[(s*a/3,y_(b)/3),(s*c/3,y_(d)/3)] for (a,b),(c,d) in zip(P0,P1)]); seen(c0,(0,0,1.))
HS=[(x,Y) for x,Y in LOW if x>=0]                                              # half of the lowest step, from the middle to its end
fB=[(x,Y) for x,Y in HS if x<9.21]; fB[0]=(0.,fB[0][1]); a=off(fB,.66); b=off(fB,.93); a[0]=(0.,a[0][1]); b[0]=(0.,b[0][1])
for s in(-1,1):   # B Deck: round the front of the step, past the corner post and on beside the well; C Deck: round the step and back along the closed side of the stairs
    A_=[p for p in a if p[0]<8.9]+[(9.30,-15.05),(9.75,-15.0),(10.35,-14.92),(10.78,-14.55)]; B_=[p for p in b if p[0]<8.9]+[(9.36,-15.33),(9.80,-15.28),(10.48,-15.18),(11.05,-14.66)]; n=min(len(A_),len(B_)); A_,B_=A_[:n-4]+A_[-4:],B_[:n-4]+B_[-4:]; A_+=[(10.78,0.)]; B_+=[(11.05,0.)]; I_=[(x,Y) for x,Y in fB]; I_=[(x,Y+.16) for x,Y in I_[:len(A_)-5]]+[(9.2,-14.30),(9.5,-14.1),(9.9,-14.1),(10.05,-14.1),(10.05,0.)]; flat2(I_,A_,-8.99,s); band(A_,B_,-8.984,s)
    W=[(x+.0,Y) for x,Y in HS]+[(float(x),float(Y)) for x,Y in C_[::-1][2:]]; W[0]=(0.,W[0][1]); a2=off(W,.66); b2=off(W,.93); a2[0]=(0.,a2[0][1]); b2[0]=(0.,b2[0][1]); I2=[(x*.97,Y+.25) if i<len(HS) else (x-.15,Y) for i,(x,Y) in enumerate(W)]; flat2(I2,a2,-17.99,s); band(a2,b2,-17.984,s)
E_o=lambda k,n=16:[(max(0.,(8+k)*math.cos(q)),-14.1+(5.4+k)*math.sin(q)) for q in np.linspace(-.52,-pi/2,n)]; EA=lambda k:[tuple(q) for q in crom([(10+k,-13.4),(10+k-.04,-14.3),(10+k-.42,-15.15),(10+k-1.15,-15.95),(10+k-2.05,-16.7),((8+k)*math.cos(-.52),-14.1+(5.4+k)*math.sin(-.52))],3)][:-1]   # A Deck: the line runs 1.1 ft from the balustrade
oa=[(12.05,3.),(12.05,-.80),(11.1,-.80)]+EA(1.1)+E_o(1.1); ob=[(12.25,3.),(12.25,-.98),(11.3,-.98)]+EA(1.3)+E_o(1.3); n_=len(EA(1.1)); ia=[(10.3,3.),(10.3,-.0),(10.,-.0)]+[(float(a),float(b)) for a,b in zip(np.interp(np.linspace(0,1,n_),[0,.18,.3,1],[10.,10.,9.7,7.6]),np.interp(np.linspace(0,1,n_),[0,.18,.3,1],[-13.4,-14.,-14.2,-15.9]))]+E_o(0.)
for s in(-1,1): flat2(ia,oa,.010,s); band(oa,ob,.016,s)
# ---------------- plaster ceilings: moulded ribs and beaded fields between oak beams
cF=lambda z:(lambda u,v,d:(u,y_(v),z-d))
def rib(z,a,b,h=.52):
    ax=1 if abs(a[0]-b[0])<1e-6 else 0; pr=[(-.32,0),(-.28,.06),(-.18,.09),(-.17,h-.10),(-.13,h),(.13,h),(.17,h-.10),(.18,.09),(.28,.06),(.32,0)]; c0=CID[0]; grid('wmould',[[(x+(q if ax else 0),y_(y)+(0 if ax else q),z-d) for q,d in pr] for x,y in(a,b)],[[(i,j*.1) for j in range(len(pr))] for i in(0,1)]); seen(c0,(0,0,-1.))
def bead(z,x0,x1,y0,y1): x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); ring('wmould',cF(z),R(x0,x1,y0,y1),BEAD)
def sunk(z,x0,x1,y0,y1): x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); ring('wmould',cF(z),R(x0,x1,y0,y1),[(0,0),(.03,.09),(.12,.13),(.17,.07),(.30,.06),(.34,0)]); ring('wmould',cF(z),R(x0,x1,y0,y1),[(.62,0),(.62,.04),(.67,.06),(.72,.04),(.72,0)])
YB=[3.0,-.15,-3.0,-5.85,-8.6,-11.35,-14.3,-17.2,-20.0,-22.9,-25.7,-28.9]
for s in(-1,1):
    for Y in YB[1:-1]: rib(8.95,(s*10.85,Y),(s*(20.3 if Y>-14.6 else 27.9),Y))
    for x,Y in((15.07,3.0),(20.3,-14.6),(24.1,-14.6)): rib(8.95,(s*x,-28.9),(s*x,Y))
    for a,b in zip(YB,YB[1:]):
        for x0,x1 in((10.85,15.07),(15.07,20.3),(20.3,24.1),(24.1,27.9)):
            if x0>15.1 and a>-14.2 and x0>20: continue
            if x0>20 and b<-14.5 and a>-14.6: a_=-14.6
            else: a_=a
            if b<-28.8 or True: bead(8.95,s*(x0+.52),s*(x1-.52),a_-.50,b+.50)
    F1=WX(s*9.95,-s); F2=WX(s*10.85,s); y0,y1=y_(-26.3),y_(0)
    for F in(F1,F2): fr('soak',F,y0,y1,7.85,8.50,0); fr('cwhite',F,y0,y1,8.50,8.95,.002); hsweep('wmould',F,y0,y1,8.80,[(0,0),(.02,.05),(.06,.07),(.10,.14),(.15,.16)]); friezeband(F,y0+.1,y1-.1,7.98,.30,.012); hsweep('soak',F,y0,y1,7.85,[(0,0),(.0,.035),(.05,.05),(.08,.02),(.08,0)]); hsweep('soak',F,y0,y1,8.32,[(0,0),(.03,.05),(.08,.07),(.12,.14),(.16,.16),(.16,0)])
    c0=CID[0]; quad('soak',[(s*9.95,y0,7.85),(s*10.85,y0,7.85),(s*10.85,y1,7.85),(s*9.95,y1,7.85)],[(0,0),(0,.45),(6.5,.45),(6.5,0)]); seen(c0,(0,0,-1.)); ring('soak',lambda u,v,d,s=s:(s*u,v,7.85-d),R(10.08,10.72,y0+.2,y1-.2),[(0,0),(0,.02),(.04,.035),(.07,.01),(.07,0)])
    bead(8.95,s*.55,s*9.4,-20.45,-25.75); rib(8.95,(s*.0,-20.1),(s*.0,-26.3)) if s>0 else None
    # C Deck
    for x0,x1 in((10.75,16.7),(17.1,23.0)): [sunk(-9.6,s*x0,s*x1,a-.2,b+.2) for a,b in zip(np.linspace(-5.7,-26.5,5),np.linspace(-5.7,-26.5,5)[1:])]
    [sunk(-9.6,s*.3,s*10.3,a,b) for a,b in((-15.2,-20.6),(-21.,-26.4))]
F1,F2=WY(y_(-19.0),1),WY(y_(-19.9),-1)
for F in(F1,F2): fr('soak',F,-9.95,9.95,7.85,8.50,0); fr('cwhite',F,-9.95,9.95,8.50,8.95,.002); hsweep('wmould',F,-9.95,9.95,8.80,[(0,0),(.02,.05),(.06,.07),(.10,.14),(.15,.16)]); friezeband(F,-9.9,9.9,7.98,.30,.012); hsweep('soak',F,-9.95,9.95,7.85,[(0,0),(.0,.035),(.05,.05),(.08,.02),(.08,0)]); hsweep('soak',F,-9.95,9.95,8.32,[(0,0),(.03,.05),(.08,.07),(.12,.14),(.16,.16),(.16,0)])
c0=CID[0]; quad('soak',[(-9.95,y_(-19.9),7.85),(9.95,y_(-19.9),7.85),(9.95,y_(-19.0),7.85),(-9.95,y_(-19.0),7.85)],[(0,0),(5,0),(5,.45),(0,.45)]); seen(c0,(0,0,-1.))
def cornerceil():   # white plaster between the round of the dome and the beams
    A=sorted({*np.linspace(0,2*pi,97)[:-1],*[math.atan2(dy/B0,dx/A0)%(2*pi) for dx in(-9.95,9.95) for dy in(9.8,-9.2)]}); A+=[A[0]+2*pi]; G=[]
    for a in A: dx,dy=(A0+.2)*math.cos(a),(B0+.2)*math.sin(a); t=min(9.95/max(1e-6,abs(dx)),(9.8 if dy>0 else 9.2)/max(1e-6,abs(dy))); t=max(1.,t); G.append([(dx,y_(CY+dy),8.30),(dx*t,y_(CY+dy*t),8.30)])
    c0=CID[0]; grid('cwhite',G,[[(p[0]/4,p[1]/4) for p in r] for r in G]); seen(c0,(0,0,-1.))
cornerceil()
# ---------------- lamps: gilt bowls of strung glass beads on A Deck, as in Welch's photograph; on C Deck cut glass, as below A Deck at the forward stairs
def bbowl(lo=False):
    if lo: lathe('gilt',[(.17,0),(.09,-.10),(.46,-.20),(.47,-.27),(.42,-.29)],(0,0,0),8); lathe('bead',[(.43,-.28),(.40,-.45),(.26,-.62),(0,-.70)],(0,0,0),8); ball('gilt',(0,0,-.75),.055,n=2,m=4); return
    lathe('gilt',[(.0,0),(.16,0),(.17,-.05),(.09,-.08),(.09,-.12),(.40,-.17),(.46,-.20),(.47,-.27),(.42,-.29)],(0,0,0),20); lathe('bulb',[(.42*math.cos(a)*.86,-.28-.40*math.sin(a)) for a in np.linspace(0,1.45,7)],(0,0,0),16)
    for i,a in enumerate(np.linspace(0,1.35,8)):
        rad=.43*math.cos(a); m=max(6,int(30*math.cos(a)))
        for j in range(m): t=2*pi*(j+.5*(i%2))/m; ball('bead',(rad*math.cos(t),rad*math.sin(t),-.28-.41*math.sin(a)),.034,n=2,m=4)
    ball('bead',(0,0,-.75),.055,n=5,m=8)
mat('cutg',(.93,.90,.82),.08,web=dict(k='enamel',sharp=80))
def cbowl(lo=False):
    n=8 if lo else 16; lathe('gilt',[(.15,0),(.17,-.05),(.07,-.09),(.07,-.18),(.30,-.23),(.44,-.26),(.47,-.32),(.42,-.36)] if not lo else [(.15,0),(.07,-.12),(.46,-.26),(.42,-.36)],(0,0,0),n); pr=[(.42*math.cos(a),-.34-.36*math.sin(a)) for a in np.linspace(0,1.5,3 if lo else 6)]; lathe('bulb',[(a*.80,b+.02) for a,b in pr],(0,0,0),n)
    if lo: return
    m=16; K=[(.44*math.cos(a),-.34-.38*math.sin(a)) for a in np.linspace(0,1.30,6)]
    for i,((q0,z0),(q1,z1)) in enumerate(zip(K,K[1:])):
        for j in range(m): a=2*pi*(j+.5*(i%2))/m; b=pi/m; p=lambda t,q,z:(q*math.cos(t),q*math.sin(t),z); add('cutg',[p(a-b*.92,q0*.99,z0),p(a+b*.92,q0*.99,z0),p(a+b*.92,q1*.99,z1),p(a-b*.92,q1*.99,z1),p(a,(q0+q1)/2*1.085,(z0+z1)/2-.012)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0)]*3]*4)
    for a in np.arange(8)*pi/4: tube('gilt',[((q+.012)*math.cos(a),(q+.012)*math.sin(a),z) for q,z in K+[(.05,-.73)]],.010,3,cap=False)
    lathe('gilt',[(.09,-.70),(.10,-.73),(.05,-.76),(.05,-.80),(0,-.83)],(0,0,0),10)
piece('standbead',.95,.95,.8,body=(),src='Welch H1579')(bbowl); far('standbead')(lambda:bbowl(True)); piece('standcut',.95,.95,.85,body=(),src='cut glass bowls of the forward stairs')(cbowl); far('standcut')(lambda:cbowl(True)); COL,COL2=(1,.77,.50),(1,.81,.58)
def bowl(name,x,Y,z,e): put(name,x,y_(Y),z); lamp(x,y_(Y),z-1.15,e,COL if name=='standbead' else COL2,.35)
for s in(-1,1):
    for x,Y in((12.96,-1.55),(12.96,-7.23),(12.96,-12.83),(12.96,-18.6),(12.96,-24.3),(17.7,-4.43),(17.7,-9.98),(17.7,-15.75),(17.7,-21.45),(24.1,-18.6),(24.1,-24.3)): bowl('standbead',s*x,Y,8.95,120 if x<15 else 150)
    bowl('standbead',s*5.0,-23.1,8.95,110)
    for a,b in zip(np.linspace(-5.7,-26.5,5),np.linspace(-5.7,-26.5,5)[1:]): bowl('standcut',s*13.72,(a+b)/2,-9.6,230); bowl('standcut',s*20.05,(a+b)/2,-9.6,230)
    [bowl('standcut',s*5.3,Y,-9.6,230) for Y in(-17.9,-23.7)]
    # the 26 lamps of the reception room round the landing on B Deck, which are drawn there (research/rooms/restrecep.md, "Lamps")
    for Y in(-258.9,-252.4,-245.6,-238.8,-232.1): lamp(s*17.12,Y,-1.5,136,(1,.85,.655),.35)
    for Y in(-261.8,-255.7,-249.0,-242.2,-235.5): lamp(s*24.45,Y,-1.5,162,(1,.85,.655),.35)
    for x,Y,e in((11.88,-261.8,150),(11.88,-256.1,109),(6.0,-257.9,229)): lamp(s*x,Y,-1.5,e,(1,.90,.74),.35)
bowl('standbead',0.,-2.93,-4.262,75); bowl('standbead',0.,-2.93,-13.262,40)
lamp(0,y_(CY),10.7,1500,(.93,.97,1.),13.,'AREA',h=12.5,to=(0,y_(CY),0))
# ---------------- the bronze boys with their torches, and pineapples on the other posts
CHB=np.load(HERE+'/raw/stairs2_cherub58.npz'); cup=CHB['cup']; cupm=(-float(cup[0]),float(cup[1]),float(cup[2]))   # the same figure as at the forward stairs, turned left for right: the after one holds the torch in the other hand
def flame(c,h=.80,w=.285,n=49,k=22): fz=np.linspace(0,1,k); grid('bulb',[[(c[0]+q*math.cos(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),c[1]+q*math.sin(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),c[2]+.04+h*t) for t,q in((t,w*math.sin(pi*min(1,.30+.70*t))**.95*(1-.38*t)+.004) for t in fz)] for a in np.linspace(0,2*pi,n)],[[(0,0)]*k]*n)
def plain(V,F_,c):   # a rough copy for the distance: points that share a small cube become one
    k=np.floor(V/c).astype(int); _,ix=np.unique(k,axis=0,return_inverse=True); ix=ix.ravel(); n=ix.max()+1; W=np.zeros((n,3)); np.add.at(W,ix,V); W/=np.bincount(ix)[:,None]; T_=ix[np.asarray(F_)]; T_=T_[(T_[:,0]!=T_[:,1])&(T_[:,1]!=T_[:,2])&(T_[:,0]!=T_[:,2])]; _,j=np.unique(np.sort(T_,1),axis=0,return_index=True); return W,T_[np.sort(j)]
PL={**{q:CHB[q] for q in('av','af','bv','bf')},**dict(zip(('cv','cf'),plain(CHB['bv'],CHB['bf'],.075)))}
def boy(k,lo,s=1.,st=.42):   # on a round stand with gadroons (Bedford Lemere's picture of Titanic's drawing)
    V=PL[k+'v']*(-1,1,1)*s+(0,0,st); add('bronze',V,[tuple(int(i) for i in t[::-1]) for t in PL[k+'f']],[[(0,0)]*3]*len(PL[k+'f'])); c=np.array(cupm)*s+(0,0,st); lathe('gilt',[(0,-.06*s),(.20*s,-.06*s),(.225*s,-.03*s),(.225*s,.02*s),(.20*s,.045*s),(0,.045*s)],c,10 if lo else 32); flame(c,.80*min(1.,s),.285*min(1.,s),13 if lo else 37,6 if lo else 16)
    r=.62*s; lathe('soak_d',[(r*.98,0),(r*1.02,.05),(r*.90,.09)]+[(r*(.78+.24*math.sin(pi*t)),.09+.26*t) for t in np.linspace(.08,.92,5 if lo else 8)]+[(r*.86,st-.05),(r*.92,st-.03),(r*.92,st),(0,st)],(0,0,0),16 if lo else 72,mod=None if lo else lambda a,k:1+(.045*abs(math.sin(12*a)) if 3<=k<=10 else 0))
piece('standboy',1.2,1.2,4.9,body=(),src='forward stairs; Titanic drawing G10671')(lambda:boy('a',False,1.10,.24)); far('standboy')(lambda:boy('c',True,1.10,.24)); piece('standputto',.9,.9,3.4,body=(),src='recovered from the wreck in 1987')(lambda:boy('b',False,.54,.26)); far('standputto')(lambda:boy('c',True,.54,.26))
bz=-8.5+2.80; put('standboy',0.,y_(-15.4),bz); lamp(cupm[0]*1.10,y_(-15.4)+cupm[1]*1.10,bz+.24+cupm[2]*1.10+.37,42,COL,.2)
for s in(-1,1):
    d=s*14.; a=math.radians(d); put('standputto',s*8.05,y_(-13.45),-17.5+3.44,d); cx,cy=cupm[0]*.54,cupm[1]*.54; lamp(s*8.05+cx*math.cos(a)-cy*math.sin(a),y_(-13.45)+cx*math.sin(a)+cy*math.cos(a),-17.5+3.44+.26+cupm[2]*.54+.20,30,COL,.15)
finial(0,-15.4,-17.5+2.80,1.25)
# ---------------- seats: single settees in plain blue rep with rolled arms, where the plan of December 1911 has them
S5=(.5,.5)
def sofa(L,lo=False):
    h=L/2; a=h-.42; F=lambda u,v,d:(u,d,v); rect('seat',F,-h+.05,h-.05,.40,1.05,2.18,sc=S5); n=max(1,round(2*a/2.05)); e=np.linspace(-a,a,n+1)
    for p,q in zip(e,e[1:]): cushion('seat',rbox(p+.01,q-.01,.60,2.30,.14,2 if lo else 4,0.,3 if lo else 6),1.03,1.52,crown=.09,S=S5,off=(p,0),lo=lo,soft=.07)
    bk=lambda u,v,d:(u,.72-.16*(v-1.4)/1.4+d,v); [pad('seat',bk,np.linspace(p,q,3 if lo else 9),1.40,2.80,S5,.12,6,lo=lo) for p,q in zip(e,e[1:])]
    def roll(P,x0,x1): grid('seat',[[(x,y,z) for y,z in P] for x in(x0,x1)],[[(x/.5,i*.18) for i in range(len(P))] for x in(x0,x1)])
    t=np.linspace(-.35*pi,pi*1.0,5 if lo else 12); roll([(.40+.19*math.cos(b),2.82+.19*math.sin(b)) for b in t]+[(.05,2.6),(.05,.4)],-a-.1,a+.1)
    for s in(-1,1):   # arms: a roll that leans outward, closed at the front with a flat scroll
        R0=[(a-.02,1.0),(a-.02,1.95)]+[(a+.22+.24*math.cos(b),2.06+.24*math.sin(b)) for b in np.linspace(pi,-.30*pi,5 if lo else 13)]+[(h-.02,1.6),(h-.02,.40)]; G=[[(s*x,y,z) for x,z in R0] for y in(.05,2.22)]; grid('seat',G,[[(i*.25,y/.5) for i in range(len(R0))] for y in(.05,2.22)]); add('seat',[(s*x,2.22,z) for x,z in R0],[tuple(range(len(R0)))],[[(x/.5,z/.5) for x,z in R0]])
        if not lo: cord('cordg',[(s*x,2.225,z) for x,z in R0],.018)
    [lathe('soak_d',[(.10,.42),(.12,.34),(.07,.26),(.10,.14),(.06,.08)],(x,y,0),4 if lo else 10) for x in(-h+.25,h-.25) for y in(.3,2.0)]; [lathe('sbrass',[(.05,.10),(.07,.05),(.05,0)],(x,y,0),4 if lo else 8) for x in(-h+.25,h-.25) for y in(.3,2.0)]
for n,L in(('chair1',2.9),('chair3',6.9),('chair5',8.4)): piece(n,L,2.4,2.95,src='Welch H1579; plan of December 1911')(lambda L=L:sofa(L)); far(n)(lambda L=L:sofa(L,True))
for n,x,Y,z,d in[('chair1',x,-28.75,0.,0) for x in(-23.8,-19.6,18.6,23.8)]+[('chair1',s*27.75,Y,0.,90*s) for s in(-1,1) for Y in(-19.95,-16.45)]+[('chair3',-17.8,-26.55,-18.,0),('chair5',.2,-26.55,-18.,0),('chair5',16.9,-26.55,-18.,0),('chair1',-6.05,-26.55,-18.,0),('chair1',6.3,-26.55,-18.,0),('chair3',-19.1,-5.65,-18.,180),('chair3',18.9,-5.65,-18.,180)]: put(n,x,y_(Y),z,d)
def case(lo=False):   # a low oak case with upright slats, as one stands beside a door in Welch's photograph; taken for a heater
    box('soak',-.95,.95,0,.80,3.05,3.30,grain='x'); box('soak',-.88,.88,.04,.74,0,.42,grain='x',skip='-z'); box('soak',-.88,.88,.04,.74,2.80,3.05,grain='x'); [box('soak',*sorted((s*.88,s*.70)),.04,.74,.42,2.80,grain='z') for s in(-1,1)]; quad('dark',[(-.7,.55,.42),(.7,.55,.42),(.7,.55,2.8),(-.7,.55,2.8)],[(0,0)]*4)
    for k in range(9): x=-.62+k*1.24/8; box('soak',x-.045,x+.045,.66,.72,.42,2.80,grain='z') if not lo or k%2==0 else None
piece('case',1.9,.8,3.3,src='Welch H1579')(case); far('case')(lambda:case(True)); [put('case',s*24.1,y_(-14.75),0.,180.) for s in(-1,1)]
# ---------------- openings, standing places from which every surface must look right, finishing
aft=WY(-262.3,1); fwd=WY(-230.4,-1); portal(aft,-14.4,-11.8,6.9,'smoking'); portal(aft,12.2,14.8,6.9,'smoking'); portal(fwd,-15.45,-10.3,8.3,'deckA',kind='open'); portal(WX(-27.9,1),-257.2,-254.4,6.9,'prom'); portal(WX(27.9,-1),-257.2,-254.4,6.9,'prom'); portal(WX(-20.3,1),-233.25,-230.75,6.7,'deckA'); portal(WX(20.3,-1),-233.25,-230.75,6.7,'deckA')
portal(WY(BY0,1),-BX,BX,8.3,'restrecep',z=ZB,kind='open'); portal(WX(-BX,1),BY0,YW,8.3,'restrecep',z=ZB,kind='open'); portal(WX(BX,-1),BY0,YW,8.3,'restrecep',z=ZB,kind='open')
portal(WX(-23.2,1),-260.1,-238.9,8.3,'deckC',z=ZC,kind='open'); portal(WX(23.2,-1),-260.1,-238.9,8.3,'deckC',z=ZC,kind='open'); portal(WY(-238.9,-1),-14.45,-11.95,6.7,'deckC',z=ZC); portal(WY(-238.9,-1),11.4,13.9,6.7,'deckC',z=ZC); portal(WY(-260.1,1),-10.1,-7.6,6.7,'deckC',z=ZC); portal(WY(-260.1,1),7.4,9.8,6.7,'deckC',z=ZC)
E_=[(s*x,y_(Y),5.3) for s in(-1,1) for x,Y in((12.5,-3),(12.5,-9),(12.5,-15),(12.8,-22),(18,-3),(18,-9),(18,-16),(18,-24),(24.5,-17),(24.5,-23),(5,-22.5),(12.8,1.2))]+[(s*x,y_(Y),-3.7) for s in(-1,1) for x,Y in((10.8,-2),(10.8,-10),(10.8,-17),(5,-20.3),(5,-17.5))]+[(s*x,y_(Y),-12.7) for s in(-1,1) for x,Y in((11.5,-8),(11.5,-15),(12,-23),(18,-8),(18,-15),(18,-23),(22,-12),(5,-19),(5,-24))]+[(0,y_(-22.5),5.3),(0,y_(-20.4),-3.7),(0,y_(-19),-12.7),(0,y_(-2.5),1.8),(0,y_(-2.5),-7.2),(0,y_(-10),3.),(0,y_(-10),6.5),(0,y_(-14),-2.),(4,y_(-9),-.5),(-4,y_(-9),-.5),(4,y_(-9),-9.5),(-4,y_(-9),-9.5),(7.5,y_(-3),3.7),(-7.5,y_(-3),3.7),(7.5,y_(-3),-5.3),(-7.5,y_(-3),-5.3)]
for n in[v for v in INST if v.startswith(('standped','standcol','standfin'))]:   # posts, columns and urns are turned by quarters so that the side towards the dome is alike on all
    g_=lambda p:math.degrees(math.atan2(y_(CY)-p[1],-p[0])); a0=g_(INST[n][0]); INST[n][:]=[(*p[:3],(p[3]+round((g_(p)-a0)/90)*90)%360.) for p in INST[n]]
def first(n,x,Y,z): P=INST[n]; i=min(range(len(P)),key=lambda i:(P[i][0]-x)**2+(P[i][1]-y_(Y))**2+9*(P[i][2]-z)**2); P.insert(0,P.pop(i))
for q in(('pil_A',20.3,-7,0),('pil_C',16,-26,-18),('chair1',23.8,-28,0),('chair3',-17.8,-26,-18),('chair5',.2,-26,-18),('standbead',12.96,-12.8,9)): first(*q)
turn_all()
for (g,m),a in ACC.items():
    if not M[m]['tex'] and not M[m]['nrm']: a['uv']=[[(0.,0.)]*len(f) for f in a['f']]
VIEWS=dict(nw=((1.2,y_(-19.4),-4.6),(8.0,y_(-13.4),-6.4),46),nw2=((11.6,y_(-17.6),-4.2),(8.4,y_(-13.4),-7.2),52),r=((-5.232,y_(-22.008),-4.469),(.02,y_(-15.97),-3.78),58),welch=((-11.388,y_(-13.068),4.781),(-2.145,y_(-9.252),4.231),67),s=((2.75,y_(-7.7),1.95),(4.70,y_(-5.69),.82),36),lemere=((19.60,y_(-25.99),5.157),(19.6-6.94,y_(-25.99)+7.20,4.62),62),a=((3.2,y_(-22.6),5.35),(-.6,y_(0),4.6),66),b=((-14.,y_(-21.),5.35),(4.,y_(-4.),2.5),70),c=((3.4,y_(-20.9),-3.65),(-.8,y_(-6.),-3.6),70),d=((10.9,y_(-19.6),-3.65),(-2.,y_(-7.),-4.6),70),e=((0.,y_(-25.6),-12.65),(0.,y_(-6.),-12.8),74),f=((-20.5,y_(-23.),-12.65),(4.,y_(-9.),-13.2),74),g=((0.,y_(-1.2),1.85),(0.,y_(-19.),1.0),74),h=((3.,y_(-12.),-1.5),(0.,y_(0),4.8),60),i=((0.,y_(-13.),2.0),(0.,y_(-8.5),12.),84),j=((22.5,y_(-20.),5.35),(-22.,y_(-25.),4.4),74),k=((-12.5,y_(-2.),5.35),(-26.,y_(-27.),4.4),74),l=((13.2,y_(-9.96),4.6),(9.8,y_(-9.96),1.7),56),m=((5.2,y_(-19.2),-13.4),(8.4,y_(-13.),-13.6),62),n=((0.,y_(-3.),-7.2),(0.,y_(-19.),-7.),76),o=((12.0,y_(-15.6),-3.65),(5.5,y_(-9.),-7.),66),p=((-2.6,y_(-4.3),1.95),(-.1,y_(0),3.9),46),q=((-15.5,y_(-19.),-12.65),(-6.5,y_(-9.),-14.5),60))
if __name__=='__main__': finish('afterstair',E_,VIEWS,[(0.,y_(-22.5),5.6),(16.,y_(-9.),5.4),(0.,y_(-20.),-3.6),(15.,y_(-15.),-12.6)],None,res=4096,exposure=1.0)
