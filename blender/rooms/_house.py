# Titanic's officers' house from outside, the wheelhouse and the bridge, April 1912. It replaces the 1911 plate (Olympic) and _bridge.py.
# Run by rooms/boatdeck2.py in a copy of its names (helpers rail, rungs, put, cornice), so its own names stay its own.
# Places: Beveridge's plan of the officers' house (S), research/TITANIC-DIFFERENCES.md, turned into ship feet. Wall, laps, windows, doors, lamps, skid lights and
# the height of the bulwarks: the photograph of Smith and McElroy on the starboard side, Queenstown, 11 April 1912 (P). Guesses: research/rooms/officers.md.
pi=math.pi
sys.path.insert(1,os.path.join(os.path.dirname(os.path.abspath(__file__)))); import _deckdoor
OX,HO,HF=22.9,9.4,99.5                       # half width, roof and front of the house
WB,WO,ZC=10.05,109.05,8.5                    # half width of the wheelhouse, its front, height of its ceiling
WA,WF,T=95.63,108.83,.22                     # inner face of its after wall, middle of its front wall, half the thickness of that wall
RY0,RY1=100.8,103.1                          # side doors of the wheelhouse
SX_=13.95                                    # side screens of the bridge
CAB=(40.,47.66,108.36,115.5)                 # wing cabs, port and starboard alike
_NP=crom([(0,124.87),(6,124.86),(10,124.8),(13.2,124.35),(16.4,123.5),(22.7,120.65),(28,117.85),(33.8,115.75),(40,115.3),(48,115.3)],6)
def nose(x): return float(np.interp(abs(x),_NP[:,0],_NP[:,1]))
N0=nose(0)
_ff=json.load(open('plans/flights_fit.json')); STA={s:tuple(_ff[k][c] for c in('x0','x1','y0','y1')) for s,k in((-1,'fl_ab_fp'),(1,'fl_ab_fs'))}   # stairs to A Deck beside the bridge
HSK=[*STA.values(),(-OX+.15,OX-.15,0,95.5),(-OX+.15,-WB,95.5,98.5),(WB,OX-.15,95.5,98.5),(-OX+1,-WB,98.5,HF-.1),(WB,OX-1,98.5,HF-.1)]   # the hole in the deck: rooms of 'officers'
WINP=[(8.3,'b'),(20.32,'a'),(26.4,'c'),(32.4,'c'),(35.6,'a'),(44.65,'b'),(53.65,'a'),(62.9,'b'),(71.95,'a'),(77.95,'b'),(84.15,'a'),(90.15,'b'),(96.15,'a')]
WINS=[(8.2,'a'),(14.3,'b'),(23.3,'a'),(32.1,'c'),(35.5,'b'),(44.4,'a'),(56.55,'a'),(62.85,'c'),(71.85,'b'),(80.8,'a'),(87.1,'b'),(96.0,'a')]; WINF=[(16.25,'b')]   # a, b: curtains; c: bath, lavatory or pantry with obscured glass
DECKDOOR=_deckdoor.OPEN; SKID=[26.3,41.5,53.5,65.9,73.9,82.8,94.4]; LAMPS={1:[17.6,39.9,60.15,84.75],-1:[14.3,39.9,58.3,80.9]}   # the last two to starboard from the photograph of Captain Smith, the others from the plan
CAS=(-10.0,10.3,49.6,82.6); SKYL=(-10.9,-6.9,24.1,27.1); LIFT=(-3.,3.,6.,12.)
MOVE={}
HEYES=[(s*x,y,z) for s in(1,-1) for x,y in((30,112.),(18,117.5),(24,102.),(37,111.),(44,112.),(12,105.5),(11.8,112.5),(30,96.),(28,60.),(28,20.)) for z in(5.4,1.6)]+[(x,y,5.4) for x in(-8,-4,0,4,8) for y in(98.5,101.,105.2,111.5,114.5,118.6)]+[(x,122.4,-4.4) for x in(-34,-12,12,34)]+[(s*x,y,14.6) for s in(1,-1) for x in(15,6) for y in(20,44,90,105,118)]+[(x,140,2.) for x in(-40,-18,0,18,40)]+[(s*60,y,3.) for s in(1,-1) for y in(104,113,122)]
# ================ materials
mat('whitef',tex='d_steel.jpg',rough=.42,lm=True,bakecol=(.8,.79,.75)); mat('hbronze',(.066,.043,.025),.36,.7,web=dict(k='metal',cut=2.)); mat('hdark',(.014,.014,.015),.9); mat('hfrost',(.50,.55,.53),.30); mat('curto',tex='of_cret.jpg',rough=.9,two=True,bakecol=(.70,.62,.47),web=dict(k='cloth',cut=2.)); mat('winch',(.045,.050,.048),.45,.2)
mat('bteak',tex='pm_teak.jpg',rough=.28,bakecol=(.279,.127,.047),web=dict(k='varnish',cut=1.6,spp=700)); mat('bteakw',tex='pm_teakw.jpg',rough=.7,bakecol=(.328,.220,.122),web=dict(k='wood',cut=2.)); mat('mahog',tex='of_mahog.jpg',rough=.24,bakecol=(.112,.021,.0065),web=dict(k='varnish',cut=1.2))
for m_ in('brass','iron'): M['b_'+m_]=dict(M[m_])   # own copies, so that the file keeps small parts precise
mat('wpaint',(.83,.815,.775),.5,web=dict(k='paint',cut=1.6,spp=1100)); mat('wlm',(.83,.815,.775),.5,lm=True,web=dict(k='paint',cut=1.2,spp=1500))
for n_,f_ in(('tele','d_tele'),('telep','d_telep'),('dock','d_dock'),('dockp','d_dockp'),('card','d_compass'),('listd','d_list'),('helmd','d_helm'),('clockf','dial')): mat(n_,tex=f_+'.jpg',rough=.24,two=n_=='helmd',bakecol=(.75,.73,.68),web=dict(k='glaze'))
mat('course',tex='d_course.jpg',rough=.8,bakecol=(.1,.1,.1)); mat('pane',(.30,.36,.36),.03,0,alpha=False,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('paper',(.80,.76,.64),.9); mat('leather',(.05,.035,.03),.55); mat('bulbw',(1.,.80,.55),emit=5.)
for n_ in('w1','w2'): mat(n_+'_teak',tex='pm_teak.jpg',rough=.24,bakecol=(.279,.127,.047),web=dict(k='varnish')); mat(n_+'_brass',(.72,.53,.27),.2,1.,web=dict(k='metal'))
for n_ in range(5): mat(f'th{n_}_brass',(.72,.53,.27),.2,1.,web=dict(k='metal'))
mat('flags',tex='of_flags.jpg',rough=.95,bakecol=(.29,.21,.18),web=dict(k='cloth'))
# ================ small helpers
def _rc(a,b,c,e,r,n=3):
    P=[]
    for cx,cy,t0 in((b-r,c+r,-pi/2),(b-r,e-r,0),(a+r,e-r,pi/2),(a+r,c+r,pi)): P+=[(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.linspace(t0,t0+pi/2,n+1)]
    return P
def _turn(m,F,u,v,prof,seg=16): grid(m,[[F(u+r*math.cos(t),v+r*math.sin(t),d) for r,d in prof] for t in np.linspace(0,2*pi,seg+1)],[[(k*.05,t/6.3) for k in range(len(prof))] for t in np.linspace(0,2*pi,seg+1)])
def _disc(m,F,u,v,r,d,rim=None,n=28,flip=1):
    C=[(u+r*math.cos(a),v+r*math.sin(a)) for a in np.linspace(0,2*pi,n+1)[:-1]]; poly(m,F,C,d,uvf=lambda p,q:(.5+flip*(p-u)/(2*r),.5+(q-v)/(2*r)))
    if rim: tube(rim,[F(*c,d) for c in C+C[:1]],r*.075,6,cap=False)
def _drum(m,F,u,v,r,d0,d1,n=28): grid(m,[[F(u+r*math.cos(a),v+r*math.sin(a),d) for d in(d0,d1)] for a in np.linspace(0,2*pi,n+1)],[[(0,0)]*2]*(n+1))
def _bar(m,F,a,b,c,e,d0,d1): slab(m,F,a,b,c,e,d0,d1); rect(m,F,a,b,c,e,d0)   # a board seen from both sides
def _put(n,x,y,deg,z=0.): INST.setdefault(n,[]).append((x,y,z,deg))
def _shape(n): GRP[0]='i_'+n if n else 'main'
def _path(f,a,b,step):
    """points along y=f(x) at even steps, each with the direction square to the line, towards the bow"""
    X=np.linspace(a,b,400); Y=np.array([f(x) for x in X]); L=np.r_[0,np.cumsum(np.hypot(np.diff(X),np.diff(Y)))]; n=max(1,round(L[-1]/step)); out=[]
    for l in np.linspace(0,L[-1],n+1): x=float(np.interp(l,L,X)); y=f(x); s=(f(x+.05)-f(x-.05))/.1; k=math.hypot(1,s); out.append((x,y,-s/k,1/k))
    return out
def faced(fn,m,F,*a,out=1,**k):
    """draws with fn and holds every face turned to the side its frame points to (out=-1: away from it), whatever the kit's vote says"""
    A=ACC.get((GRP[0],m)); n0=len(A['f']) if A else 0; c0=CID[0]; fn(m,F,*a,**k); A=ACC[(GRP[0],m)]; V=np.concatenate(A['v']); w=(np.asarray(F(0.,0.,1.),float)-np.asarray(F(0.,0.,0.),float))*out
    for i in range(n0,len(A['f'])):
        q=V[list(A['f'][i])]
        if np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0)@w<0: A['f'][i]=A['f'][i][::-1]; A['uv'][i]=A['uv'][i][::-1]
    KEEP.update(range(c0,CID[0])); FLAT_.update(range(c0,CID[0]))   # a wall plate, not raised work: kit.py must not turn it round because a moulding stands before it
ALONG={1:-90.,-1:90.}   # turns a shape whose front looks to the bow so that it looks to starboard or to port
# ================ the house
def plating(F,a,b,holes=(),zt=HO-.25):
    """white steel wall in three strakes, with laps at 1.18 and 3.47 ft and no rivets to be seen (photograph of Captain Smith, solved with the known size of the windows)"""
    n=max(1,round((b-a)/18)); e=np.linspace(a,b,n+1)
    for z0,z1,d,d1 in((0,1.18,.09,.045),(1.18,3.47,.045,0.),(3.47,zt,0.,0.)):
        for p,q in zip(e,e[1:]):
            H=[h for h in holes if h[0]<q and h[1]>p]; faced(wallr,'whitef',F,p,q,z0,z1,H,d,sc=(8,10))
            if d>d1:
                c=sorted([p]+[x for h in H if h[2]<z1<h[3] for x in(max(p,h[0]),min(q,h[1]))]+[q]); [quad('whitef',[F(c[k],z1,d),F(c[k+1],z1,d),F(c[k+1],z1,d1),F(c[k],z1,d1)],[(0,0)]*4) for k in range(0,len(c),2) if c[k+1]-c[k]>.01]
def roundcorner(cx,cy,r,a0,a1,zt=HO-.25,n=6):
    for z0,z1,d in((0,1.18,.09),(1.18,3.47,.045),(3.47,zt,0.)): grid('whitef',[[(cx+(r+d)*math.cos(a),cy+(r+d)*math.sin(a),z) for z in(z0,z1)] for a in np.linspace(a0,a1,n+1)],[[(a*r/8,z/10) for z in(z0,z1)] for a in np.linspace(a0,a1,n+1)])
def hwin(k,lite=False):
    """window of the house: opening 22 x 43 in, dark bronze casing with a lug below, upper sash hinged at its head and standing out a little, lower sash hinged at its side"""
    F=lambda u,v,d:(-u,d,v); w,z0,z1=.917,4.15,7.733; zb=z1-1.18; g='hfrost' if k=='c' else 'pane'
    if lite:
        frame('hbronze',F,-w-.14,w+.14,z0-.11,z1+.11,[(0,0),(0,.10),(.24,.08)]); slab('hbronze',F,-w,w,zb-.10,zb+.10,0,.08); rect('hfrost' if k=='c' else 'glass',F,-w,w,z0,z1,.02)
        if k!='c': [rect('curto',F,a,b,z0+.1,z1-.1,.03,uv=(0,.3,0,1.4)) for a,b in((-w+.09,-w+(.45 if k=='a' else .80)),(w-.45,w-.09))]
        return
    ring('hbronze',F,_rc(-w-.14,w+.14,z0-.11,z1+.11,.15),[(0,0),(0,.085),(.03,.105),(.13,.105),(.15,.06),(.15,-.16)])
    P=[(.29*math.cos(t),z0-.105+.19*math.sin(t)) for t in np.linspace(pi,2*pi,9)]; poly('hbronze',F,P,.095); grid('hbronze',[[F(*p,d) for d in(0,.095)] for p in P],[[(0,0)]*2]*9); slab('hbronze',F,-w,w,zb-.055,zb+.055,-.05,.075)
    Q=_rc(-w+.03,w-.03,z0+.03,zb-.06,.13); ring('hbronze',F,Q,[(0,-.03),(0,.045),(.02,.06),(.08,.06),(.095,.02)]); poly(g,F,_rc(-w+.11,w-.11,z0+.11,zb-.14,.08),.03)
    t=.21; c,s=math.cos(t),math.sin(t); H=lambda u,v,d:F(u,z1-.04+(v-z1+.04)*c+d*s,.05-(v-z1+.04)*s+d*c)   # the upper sash turns about its head
    ring('hbronze',H,_rc(-w+.03,w-.03,zb+.06,z1-.04,.13),[(0,-.045),(0,.035),(.02,.05),(.08,.05),(.095,.01)]); ring('hbronze',H,_rc(-w+.03,w-.03,zb+.06,z1-.04,.13),[(0,-.045),(.095,-.045)]); poly(g,H,_rc(-w+.11,w-.11,zb+.14,z1-.12,.08),.02)
    for v in(z0+.25,zb-.42,zb+.02,z1-.25): _turn('hbronze',lambda u,q,d:(-(w+.12+d),u,q),.10,v,[(.055,0),(.055,.07),(0,.09)],8)   # hinge lugs on the forward edge
    jamb('paint',F,-w,w,z0,z1,-.42,.02,sill=True); rect('glass',F,-w,w,z0,z1,-.42)   # 'glass' is lit from within after dark by the page, and drawn from both sides
    if k=='c': return
    for a,b,n in((-w+.05,-w+(.42 if k=='a' else .95),5 if k=='a' else 11),(w-.42,w-.05,5)):   # curtains seen through the glass
        U=np.linspace(a,b,n*2+1); grid('curto',[[F(u,z,-.24+.045*(-1)**i*(1-.35*(z-z0)/3.6)) for z in(z0+.12,z0+1.9,z1-.16)] for i,u in enumerate(U)],[[(i*.09,z/2.2) for z in(z0,z0+1.9,z1)] for i in range(len(U))])
    tube('b_brass',[F(-w,z1-.13,-.24),F(w,z1-.13,-.24)],.022,5,cap=False)
def skid():
    """round light at the foot of the wall for the inner cabins of A Deck, 8 in clear and 1 ft over all, standing out 3 in. (the one under the deck door in the photograph of Captain Smith)"""
    F=lambda u,v,d:(-u,d,v); _turn('paint',F,0,.54,[(.50,.0),(.50,.10),(.47,.115),(.47,.20),(.44,.235),(.385,.25)],20); _turn('hbronze',F,0,.54,[(.385,.25),(.372,.262),(.345,.262),(.335,.13)],20); _disc('glass',F,0,.54,.336,.13,n=20)
def hoodlamp(s=1):
    """bulkhead light under a deep white cowl that is open towards the stern and downwards and shut towards the bow, so that it does not dazzle the bridge (photograph of Captain Smith). s: 1 to starboard, -1 to port"""
    F=lambda u,v,d:(-u*s,d,v); _turn('hbronze',lambda u,v,d:(-u,d,v),0,0,[(.51,0),(.51,.13),(.47,.16),(.40,.16)],20); _turn('lampg',lambda u,v,d:(-u,d,v),0,0,[(.41,.15),(.38,.23),(.27,.30),(.13,.33),(0,.34)],16)
    P=[(0,.56),(.33,.56),(.60,.55)]+[(.60+.43*math.sin(t),.10+.45*math.cos(t)) for t in np.linspace(0,pi/2,7)[1:]]+[(1.03,-.16),(1.02,-.42)]; T=[0,.12,.32,.55,.80,1.06,1.32,1.5]   # the rim, a quarter of a foot aft of the lamp: out from the wall, height; from there the cowl rounds in to the wall
    for k in(1.,.965): grid('paint',[[F(-.25+.85*k*math.sin(t),z*(k if z>0 else 1),d*k*math.cos(t)) for d,z in P] for t in T],[[(0,0)]*len(P)]*len(T))
    grid('paint',[[F(-.25,z*(k if z>0 else 1),d*k) for k in(1.,.965)] for d,z in P],[[(0,0)]*2]*len(P))
def seat(F):
    """teak box seat, 8 ft 2 in by 2 ft 1 in. F: u along, v up, d from the wall"""
    L=4.1; _bar('bteakw',F,-L+.15,L-.15,.12,1.28,.25,1.95); [slab('bteakw',F,-L+.15+a,-L+.15+a+.10,.12,1.28,1.95,2.0) for a in np.linspace(0,2*L-.4,6)]; [rect('bteakw',lambda u,v,d,q=q:F(q,v,u),.25,1.95,.12,1.28) for q in(-L+.15,L-.15)]
    for k in range(6): d=.16+k*.335; _bar('bteakw',F,-L,L,1.36,1.46,d,d+.29); [rect('bteakw',lambda u,v,e,q=q:F(u,1.36+v,q),-L,L,0,.10) for q in(d,d+.29)]; rect('bteakw',lambda u,v,e:F(u,1.46,v),-L,L,d,d+.29)
    for q in(-L,L): _bar('bteakw',lambda u,v,d,q=q:F(q+d,v,u),.12,2.12,0,.16,-.07,.07); [_bar('bteakw',lambda u,v,d,q=q:F(q+d,v,u),a,a+.16,.1,h,-.07,.07) for a,h in((.14,2.3),(1.9,2.3))]; tube('bteakw',[F(q,2.36,.05),F(q,2.36,2.2)],.085,8)
def winch(x,y,s):
    """electric boat winch: bed athwartships, motor inboard, two warping ends outboard. Outline from the plan, look from the photograph of the gymnasium door"""
    G=lambda u,v,d:(x+s*u,y+d,v); m='winch'; box(m,*sorted((x-s*2.9,x+s*2.9)),y-1.2,y+1.2,0,.42); [box(m,*sorted((x+s*a,x+s*b)),y+q-.09,y+q+.09,.42,2.35) for a,b in((1.0,2.75),) for q in(-1.05,1.05)]
    for q in(-1,1): H=lambda u,v,d,q=q:(x+s*1.85+u,y+q*d,2.35+v); _turn(m,H,0,0,[(.30,.55),(.95,.58),(.98,.70),(.90,.80),(.62,.92),(.55,1.20),(.60,1.50),(.86,1.66),(.90,1.74),(.84,1.80),(.30,1.80),(0,1.84)],20); _turn('steelg',H,0,0,[(.16,1.80),(.16,1.92),(0,1.94)],10)
    H=lambda u,v,d:(x+s*1.85+u,y+d,2.05+v); _drum(m,H,0,0,1.38,-.52,.52,26); [_disc(m,H,0,0,1.38,d,n=26) for d in(-.52,.52)]; [tube(m,[H(1.38*math.cos(t),1.38*math.sin(t),d) for t in np.linspace(0,2*pi,27)],.06,5,cap=False) for d in(-.52,.52)]
    H=lambda u,v,d:(x-s*2.6+s*d,y+u,1.30+v); _turn(m,H,0,0,[(0,0),(.70,0),(.82,.12),(.82,2.3),(.70,2.45),(.30,2.45)],22); [_turn(m,H,0,0,[(.84,d),(.90,d+.04),(.90,d+.12),(.84,d+.16)],22) for d in(.5,1.7)]; box(m,x-s*2.6-.5,x-s*2.6+.5,y-.62,y+.62,2.05,2.62); tube('brass',[(x-s*2.6,y,2.62),(x-s*2.6,y,2.86),(x-s*2.6+.42,y,2.90)],.045,6); ball('bteak',(x-s*2.6+.46,y,2.95),.085)
def sounding(x,y,s):
    """Kelvin's sounding machine in its teak case"""
    F=lambda u,v,d:(x+s*d,y+u,v); box('bteak',x-1.5,x+1.5,y-.9,y+.9,.55,2.75); [box('bteak',x+a-.12,x+a+.12,y+b-.12,y+b+.12,0,.55) for a in(-1.3,1.3) for b in(-.7,.7)]; box('bteak',x-1.6,x+1.6,y-1.,y+1.,2.75,2.87); [frame('bteak',F,-.72,.72,.75,2.6,[(0,1.5),(.03,1.55),(.12,1.55),(.16,1.5)])]
    H=lambda u,v,d:(x+u,y+.9+d,1.75+v); _turn('b_brass',H,0,0,[(.10,.10),(.62,.12),(.66,.16),(.62,.20),(.10,.22),(0,.24)],20); tube('b_iron',[H(0,0,.2),H(.42,.26,.24),H(.42,.26,.46)],.035,6); slab('b_brass',F,-.42,.42,2.18,2.42,1.5,1.515)
def barrier(s,y=33.95,x1=39.2,gate=(30.3,32.6)):
    """rail with a gate between the first class and the officers' promenade; the gate is hooked back"""
    for a,b in((OX+.1,gate[0]),(gate[1],x1)): rail([(s*a,y),(s*b,y)],0,3.6,(1.2,2.4),gap=2.6)
    a=math.radians(78); h=np.array((s*gate[0],y)); e=h+np.array((s*math.cos(a),math.sin(a)))*2.2; [tube('paint',[(*h,z),(*e,z)],.045,6) for z in(.5,1.4,2.4,3.4)]; tube('paint',[(*e,.4),(*e,3.5)],.055,6)
def edgepath():
    """outline of the roof along the walls, anticlockwise from the starboard after corner: house, wheelhouse, bridge"""
    A=lambda cx,cy,a0,a1:[(cx+math.cos(t),cy+math.sin(t)) for t in np.linspace(a0,a1,6)]; f=[(x,nose(x)+.22) for x in np.linspace(14.2,-14.2,15)]
    return [(OX,0),*A(OX-1,HF-1,0,pi/2),(WB,HF),(WB,WO+.25),(14.2,WO+.25),*f,(-14.2,WO+.25),(-WB,WO+.25),(-WB,HF),*A(-OX+1,HF-1,pi/2,pi),(-OX,0)]
def house_outside():
    H=lambda L:[(c-.917,c+.917,4.15,7.733) for c,_ in L]
    for s,L in((1,WINS),(-1,WINP)):
        F=WX(s*OX,s); a,b=DECKDOOR[s]; plating(F,0,HF-1,H(L)+[(a,b,_deckdoor.SILL,_deckdoor.HEAD)])
        for c,k in L: _put('hwin'+k,s*OX,c,ALONG[s])
        for c in SKID: _put('skid',s*(OX+.09),c,ALONG[s])
        for c in LAMPS[s]: _put('hoodlamp'+'pps'[s+1],s*OX,c,ALONG[s],7.2)
        z0,z1=_deckdoor.SILL,_deckdoor.HEAD; frame('paint',F,a,b,z0,z1,[(-.16,.045),(-.16,.10),(-.12,.12),(-.03,.12),(0,.09),(0,-.16)]); rect('b_brass',lambda u,v,d:F(u,z0+.012,v),a,b,-.16,.10); portal(F,a,b,z1,'officers',0.,'open' if s>0 else 'door')
        if s>0: q=math.radians(180-_deckdoor.ANGLE); e_,n_=(math.sin(q),math.cos(q)),(math.cos(q),-math.sin(q)); _deckdoor.leaf(sys.modules['kit'],lambda u,v,d:(OX+.29-n_[0]*_deckdoor.T/2+e_[0]*u+n_[0]*d,b+e_[1]*u+n_[1]*(d-_deckdoor.T/2),z0+.07+v),('wpaint','hbronze','b_brass','pane')); sys.modules['kit'].SOLID.append((-.2,.08,.02,_deckdoor.W,z0,z1-.05,(OX+.29,b,0.,_deckdoor.ANGLE-180)))   # one walks round the open leaf, not through it
        tube('paint',[F(a-.55+(b-a+1.1)*t,7.62+.26*math.sin(pi*t),.10) for t in np.linspace(0,1,9)],.075,6)   # drip moulding over the door
        rungs(s*(OX+.45),47.8 if s>0 else 50.85,0,HO+.1,s,0); G=(lambda u,v,d,s=s:(s*(OX+.09+d),38.65+u,v)); seat(G); winch(s*27.5,8.2,s); sounding(s*43.,69.1,s)
        [box('steelg',*sorted((s*(OX+.05),s*46.)),30.12,30.48,.0,.035)]; slab('paint',F,30.13,30.47,.05,HO-.4,.0,.075); roundcorner(s*(OX-1),HF-1,1.,0 if s>0 else pi/2,pi/2 if s>0 else pi)
        plating(WY(HF,1),*sorted((s*(OX-1),s*WB)),H([w for w in WINF if s>0]))
    for c,k in WINF: _put('hwin'+k,c,HF,0.)
    # roof and its white edge: nothing stood above it on this side in the photograph, so no rail
    for y0,y1 in((0,24),(24,48),(48,72),(72,HF-1)): faced(wallr,'roof',FL(HO+.1),-OX,OX,y0,y1,[CAS,SKYL,LIFT],0,sc=(8,24))
    rect('roof',FL(HO+.1),-OX+1,OX-1,HF-1,HF); [poly('roof',FL(HO+.1),[(cx,HF-1)]+[(cx+math.cos(t),HF-1+math.sin(t)) for t in np.linspace(a0,a0+pi/2,6)],0) for cx,a0 in((OX-1,0),(-OX+1,pi/2))]; rect('roof',FL(HO+.1),-WB,WB,HF,WO+.25)
    E=edgepath(); poly('roof',FL(HO+.1),[p for p in E if p[1]>=WO+.2 and abs(p[0])>WB+.1 or p[1]>112],0)
    sweep('paint',[(*p,HO) for p in E],[(0,-.52),(.09,-.50),(.20,-.31),(.40,-.23),(.50,-.21),(.545,-.12),(.545,.07),(.48,.14),(-.55,.14),(-.58,.09)])
    # casing of the forward funnel
    x0,x1,y0,y1=CAS; z=HO+3.4
    for F,a,b in((WX(x1,1),y0,y1),(WX(x0,-1),y0,y1),(WY(y1,1),x0,x1),(WY(y0,-1),x0,x1)): [faced(rect,'white',F,p,q,HO,z,0,sc=(8,10)) for p,q in zip(np.linspace(a,b,3),np.linspace(a,b,3)[1:])]
    rect('roof',FL(z),x0,x1,y0,y1); cornice([(x1,y1),(x0,y1),(x0,y0),(x1,y0)],z); [(box('grate',-6.5,6.5,a,b,z,z+.14),frame('paint',FL(z),-6.5,6.5,a,b,[(-.2,0),(-.2,.3),(0,.3),(0,.12)])) for a,b in((50.4,53.),(79.3,81.8))]
    # skylight of the silent room, six panes; skylight and vent of the lift machinery
    x0,x1,y0,y1=SKYL; m=(y0+y1)/2; zk,zr=10.5,11.25+.06; [rect('paint',F,a,b,HO,zk) for F,a,b in((WX(x1,1),y0,y1),(WX(x0,-1),y0,y1),(WY(y1,1),x0,x1),(WY(y0,-1),x0,x1))]; [box('paint',x0-.08,x1+.08,y-.09,y+.09,zk-.1,zk+.05) for y in(y0,y1)]
    for e in(y0,y1): quad('glass',[(x0,e,zk),(x1,e,zk),(x1,m,zr),(x0,m,zr)],[(0,0)]*4); [tube('paint',[(x,e,zk+.03),(x,m,zr+.03)],.05,5) for x in np.linspace(x0,x1,4)]
    tube('paint',[(x0,m,zr+.04),(x1,m,zr+.04)],.07,6); [add('paint',[(x,y0,zk),(x,y1,zk),(x,m,zr)],[(0,1,2)],[[(0,0)]*3]) for x in(x0,x1)]
    x0,x1,y0,y1=LIFT; [rect('paint',F,a,b,HO,HO+2.) for F,a,b in((WX(x1,1),y0,y1),(WX(x0,-1),y0,y1),(WY(y1,1),x0,x1),(WY(y0,-1),x0,x1))]
    for x in(x0,x1): quad('glass',[(x,y0,HO+2),(x,y1,HO+2),(0,y1,HO+3.2),(0,y0,HO+3.2)],[(0,0)]*4); [tube('paint',[(x,y,HO+2.03),(0,y,HO+3.23)],.05,5) for y in np.linspace(y0,y1,5)]
    [add('paint',[(x0,y,HO+2),(x1,y,HO+2),(0,y,HO+3.2)],[(0,1,2)],[[(0,0)]*3]) for y in(y0,y1)]; tube('paint',[(0,y0,HO+3.24),(0,y1,HO+3.24)],.07,6)
    lathe('paint',[(.55,0),(.55,2.),(1.05,2.1),(1.05,2.5),(.7,2.85),(0,2.95)],(6.6,9.,HO+.1),18)
    for s in(1,-1):   # mushroom vents over the cabins and lavatories
        for x,y in((19.6,13.),(18.,29.),(19.6,47.),(11.7,57.),(11.7,75.),(19.6,84.),(19.6,93.)): lathe('paint',[(.22,0),(.22,.75),(.50,.80),(.50,.95),(.30,1.12),(0,1.18)],(s*x,y,HO+.1),12)
    for x,y in((-1.5,36.),(3.4,36.),(-4.5,31.),(4.6,31.)): lathe('paint',[(.22,0),(.22,.75),(.50,.80),(.50,.95),(.30,1.12),(0,1.18)],(x,y,HO+.1),12)
    # aerial lead of the Marconi set: ebonite tube under a zinc hood, over the silent room
    lathe('iron',[(.42,0),(.42,.12),(.17,.2),(.17,2.3),(0,2.3)],(-8.6,22.75,HO+.1),14); lathe('steelg',[(.60,1.35),(.24,2.15),(.17,2.2)],(-8.6,22.75,HO+.1),16); lathe('brass',[(.05,2.3),(.05,2.62),(.09,2.66),(0,2.74)],(-8.6,22.75,HO+.1),8)
for k_ in'abc': _shape('hwin'+k_); hwin(k_); _shape('hwin'+k_+'~'); hwin(k_,True)
_shape('skid'); skid(); _shape('hoodlamps'); hoodlamp(1); _shape('hoodlampp'); hoodlamp(-1); _shape(None)
# ================ fittings of the bridge
def tele(k,x,y,ord_):
    """telegraph: brass pedestal, a dial to port and one to starboard, a lever on each side. The levers are parts of their own, so that they can move"""
    lathe('b_brass',[(0,0),(.78,0),(.80,.07),(.76,.16),(.60,.22),(.42,.42),(.30,.75),(.22,1.2),(.19,1.9),(.21,2.5),(.30,2.72),(.36,2.86),(.30,2.96),(.24,3.02),(0,3.02)],(x,y,0),28); [ball('b_brass',(x+.66*math.cos(a),y+.66*math.sin(a),.15),.06,n=4,m=8) for a in np.arange(0,6.28,pi/3)]; zc=3.62
    for sg in(1,-1): F=(lambda sg:lambda u,v,d:(x+sg*d,y+u,zc+v))(sg); _drum('b_brass',F,0,0,.70,-.01,.26,36); _disc(('dock' if k==1 else 'tele')+('' if sg>0 else 'p'),F,0,0,.64,.265,None,36,flip=sg); tube('b_brass',[F(.67*math.cos(a),.67*math.sin(a),.27) for a in np.linspace(0,2*pi,37)],.055,6,cap=False); ball('b_brass',F(0,0,.30),.10,n=8,m=12)
    a=ord_; dy,dz=math.sin(a),math.cos(a); m=f'th{k}_brass'
    for sg in(1,-1): tube(m,[(x+sg*.36,y-dy*.12,zc-dz*.12),(x+sg*.36,y+dy*.55,zc+dz*.55),(x+sg*.40,y+dy*.92,zc+dz*.92)],.045,8); tube(m,[(x+sg*.33,y+dy*.30,zc+dz*.30),(x+sg*.33,y+dy*.60,zc+dz*.60)],.07,6)
    tube(m,[(x-.62,y+dy*.92,zc+dz*.92),(x+.62,y+dy*.92,zc+dz*.92)],.075,10); [ball(m,(x+q,y+dy*.92,zc+dz*.92),.12,n=8,m=12) for q in(-.62,.62)]
    lathe('b_brass',[(.0,.66),(.20,.68),(.22,.80),(.14,.92),(.05,1.0),(0,1.02)],(x,y,zc),16); MOVE[m]=dict(p=[x,y,zc],a=[1,0,0],at=a)
def wheel(n,x,y,z,r):
    """steering wheel of eight spokes. Its axis runs fore and aft; the helmsman stands aft of it"""
    P=lambda q,a,d=0.:(x+q*math.sin(a),y+d,z+q*math.cos(a)); t=n+'_teak'; b=n+'_brass'; A=np.linspace(0,2*pi,49)
    grid(t,[[P(q,a,d) for q,d in((r*.62,-.09),(r*.62,.09),(r*.70,.13),(r*.80,.09),(r*.80,-.09),(r*.70,-.13),(r*.62,-.09))] for a in A],[[(a*r/2,j*.1) for j in range(7)] for a in A]); [tube(b,[P(r*.71,a,d) for a in A],.03,6,cap=False) for d in(-.135,.135)]
    for a in np.arange(0,6.28,pi/4): tube(t,[P(q*r,a) for q in(.08,.16,.24,.34,.44,.54,.64,.80,.84,.90,.96,1.0,1.03)],[.07,.085,.055,.075,.09,.06,.06,.06,.05,.075,.085,.065,.03],10)
    G=lambda u,v,d:(x+u,y+d,z+v); _drum(b,G,0,0,r*.13,-.16,.16,36); _disc(b,lambda u,v,d:(x+u,y-.16,z+v),0,0,r*.13,0); ball(b,(x,y-.17,z),.09); tube(b,[P(r*.90,0,-.1),P(r*.90,0,.1)],.09,8)   # king spoke marked in brass
    MOVE[t]=MOVE[b]=dict(p=[x,y,z],a=[0,1,0],at=0)
def grating(x0,x1,y0,y1,z=.16): [box('bteakw',*q,0,z+.02) for q in((x0,x1,y0,y0+.18),(x0,x1,y1-.18,y1),(x0,x0+.18,y0,y1),(x1-.18,x1,y0,y1))]; [box('bteakw',a,a+.11,y0,y1,.03,z) for a in np.arange(x0+.34,x1-.2,.27)]; [box('bteakw',x0,x1,b,b+.11,.0,z-.05) for b in np.arange(y0+.34,y1-.2,.27)]
def binnacle(x,y,r=.80):
    k=r/.95; lathe('mahog',[(0,0),(.95*k,0),(.95*k,.14),(.82*k,.24),(.72*k,.34),(.66*k,.8),(.62*k,2.),(.66*k,2.5),(.80*k,2.72),(.84*k,2.86),(.80*k,2.92),(0,2.92)],(x,y,0),8); lathe('b_brass',[(.80*k,2.92),(.86*k,2.95),(.86*k,3.10),(.80*k,3.18),(.74*k,3.42),(.70*k,3.46),(.64*k,3.46)],(x,y,0),28); T=np.linspace(0,2*pi,37)[:-1]; add('card',[(x+.64*k*math.cos(a),y+.64*k*math.sin(a),3.36) for a in T],[tuple(range(36))],[[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in T]])
    H=[[(x+.70*k*math.cos(p)*math.cos(t),y+.70*k*math.cos(p)*math.sin(t),3.46+.80*k*math.sin(p)) for p in np.linspace(0,pi/2,8)] for t in np.linspace(math.radians(-38),math.radians(218),25)]; grid('b_brass',H,[[(0,0)]*8]*25); grid('b_brass',[[(x+(q[0]-x)*.97,y+(q[1]-y)*.97,3.46+(q[2]-3.46)*.97) for q in e] for e in H],[[(0,0)]*8]*25,flip=True)   # hood, open towards the helmsman
    for s in(1,-1): ball('b_iron',(x+s*1.22*k,y,2.95),.32,n=10,m=16); box('b_brass',min(x+s*.75*k,x+s*1.22*k),max(x+s*.75*k,x+s*1.22*k),y-.09,y+.09,2.50,2.60); tube('b_brass',[(x+s*.72*k,y+.24,3.25),(x+s*.98*k,y+.24,3.25)],.05,6); lathe('b_brass',[(0,3.0),(.12,3.0),(.12,3.5),(.07,3.62),(0,3.64)],(x+s*1.02*k,y+.24,0),12)
def bwin(w=1.25,z0=4.36,z1=7.44,fr='bteak'):
    """window of the bridge and wheelhouse: teak frame, glass 30 x 37 in, seen from both sides"""
    F=lambda u,v,d:(-u,d,v)
    for s in(1,-1): G=lambda u,v,d,s=s:F(s*u,v,s*(.20+d)); frame(fr if s>0 else 'bteak',G,-w-.15,w+.15,z0-.15,z1+.15,[(0,0),(0,.055),(.03,.075),(.12,.075),(.16,.04),(.16,-.12)]); frame('bteak',G,-w-.01,w+.01,z0-.01,z1+.01,[(0,-.13),(.02,-.12),(.09,-.12),(.13,-.16),(.13,-.20)])
    quad('pane',[F(-w+.10,z0+.10,0),F(w-.10,z0+.10,0),F(w-.10,z1-.10,0),F(-w+.10,z1-.10,0)],[(0,0)]*4); [_bar('b_brass',lambda u,v,d:F(-u,v,-.09-d),a-.16,a+.16,z0+.03,z0+.10,0,.05) for a in(-.55,.55)]
def cwin(): bwin(17/12,4.55,4.55+31/12,'wpaint')
_shape('bwin'); bwin(fr='wpaint'); _shape('bwit'); bwin(); _shape('cwin'); cwin(); _shape(None)
def bulwark(P,zt=4.42,cap=True):
    """steel bulwark along P (x, y) with a teak rail"""
    n=len(P); sweep('paint',[(*p,0) for p in P],[(-.05,0),(.05,0),(.05,zt),(-.05,zt),(-.05,0)])
    if cap: sweep('bteak',[(*p,0) for p in P],[(-.30,zt),(.30,zt),(.36,zt+.08),(.33,zt+.20),(.16,zt+.28),(-.16,zt+.28),(-.33,zt+.20),(-.36,zt+.08),(-.30,zt)])
def stay(x,y,nx,ny,z=3.5,l=1.25):
    """slanting stay of a bulwark (P: the photograph of Smith and McElroy); (nx,ny) points away from the plate"""
    a,b=(x+nx*.09,y+ny*.09,z),(x+nx*l,y+ny*l,.03); tube('paint',[a,b],.065,8); lathe('paint',[(.20,0),(.20,.05),(.09,.07),(.09,.16),(0,.18)],(b[0],b[1],0),12); box('paint',x+nx*.09-.10,x+nx*.09+.10,y+ny*.09-.10,y+ny*.09+.10,z-.13,z+.13)
def bridge_open():
    """front bulwark, wings, wing cabs and the bulwark behind them"""
    x0,x1,y0,y1=CAB
    for s in(1,-1):
        bulwark([(s*x,nose(x)) for x in np.linspace(SX_,x0+.05,22)])
        S=_path(nose,SX_+.6,x0-.5,2.2)   # low teak step along the bulwark
        for (xa,ya,na,ma),(xb,yb,nb,mb) in zip(S,S[1:]):
            for k in range(3): a,b=.22+k*.30,.47+k*.30; Q=[(s*(xa-na*a),ya-ma*a),(s*(xb-nb*a),yb-mb*a),(s*(xb-nb*b),yb-mb*b),(s*(xa-na*b),ya-ma*b)]; quad('bteakw',[(*p,.42) for p in Q],[(0,k*.2),(.55,k*.2),(.55,k*.2+.12),(0,k*.2+.12)]); [quad('bteakw',[(*Q[i],.32),(*Q[i+1],.32),(*Q[i+1],.42),(*Q[i],.42)],[(0,0),(.5,0),(.5,.05),(0,.05)]) for i in(0,2)]
            box('bteakw',s*xa-.09,s*xa+.09,ya-1.12*ma,ya-.2*ma,.0,.32)
        # bulwark behind the wing, and its return towards the house
        R=[(s*21.85,103.64),(s*21.85,108.63),(s*x0,108.63)]; bulwark(R); F1=lambda u,v,d,e: (s*(21.85+e*(.055+d)),u,v); F2=lambda u,v,d,e:(u,108.63+e*(.055+d),v)
        for e in(1,-1):
            for a,b in((104.15,105.75),(106.45,108.05)): G=lambda u,v,d,e=e:F1(u,v,d,e); rect('grate',G,a,b,.12,1.55,.008); frame('paint',G,a,b,.12,1.55,[(-.10,0),(-.10,.05),(0,.05),(0,.01)]); [slab('paint',G,a,b,z-.03,z+.03,.01,.05) for z in(.6,1.08)]
            for a in(24.4,29.6,34.8): G=lambda u,v,d,e=e:F2(u,v,d,e); p,q=sorted((s*a,s*(a+1.6))); rect('grate',G,p,q,.12,1.55,.008); frame('paint',G,p,q,.12,1.55,[(-.10,0),(-.10,.05),(0,.05),(0,.01)]); [slab('paint',G,p,q,z-.03,z+.03,.01,.05) for z in(.6,1.08)]
        [stay(s*21.85,y,s,0.) for y in(104.05,107.9)]
        wingcab(s)
        pelorus(s*15.45,121.7)
def wingcab(s):
    x0,x1,y0,y1=CAB; A,B=sorted((s*x0,s*x1)); xc=s*43.85; yc=(y0+y1)/2; w=17/12; z0,z1=4.55,4.55+31/12; ZR=7.95
    out=[(WY(y0,-1),A,B,xc,1),(WY(y1,1),A,B,xc,1),(WX(s*x1,s),y0,y1,yc,1)]
    for F,a,b,c,_ in out:
        for d in(0,-.40): faced(wallr,'wlm',lambda u,v,e,F=F,d=d:F(u,v,d+e),a,b,0,ZR,[(c-w,c+w,z0,z1)],out=1 if d==0 else -1)
        slab('paint',F,a,b,0,.35,0,.03); [slab('paint',F,q-.05,q+.05,.35,z0-.3,0,.03) for q in np.linspace(a+.05,b-.05,5)]; slab('bteak',lambda u,v,d,F=F:F(u,v,-.40-d),a+.4,b-.4,4.18,4.30,0,.28)
    _put('cwin',xc,y0+.20,180.); _put('cwin',xc,y1-.20,0.); _put('cwin',s*(x1-.20),yc,ALONG[s])
    for y in(y0+.2,y1-.2): box('paint',*sorted((s*(x0-.02),s*(x0+.22))),y-.212,y+.212,0,ZR)
    # floor beyond the ship's side and what carries it
    quad('plank',[(s*46.25,y0,0),(s*x1,y0,0),(s*x1,y1,0),(s*46.25,y1,0)],[(46.25/8,y0/24),(x1/8,y0/24),(x1/8,y1/24),(46.25/8,y1/24)]); box('paint',*sorted((s*46.1,s*(x1+.04))),y0-.04,y1+.04,-.45,-.02); [add('paint',[(s*46.3,y+e,-3.1),(s*x1,y+e,-.45),(s*46.3,y+e,-.45)],[(0,1,2)],[[(0,0)]*3]) for y in(y0+.5,yc,y1-.5) for e in(-.05,.05)]
    # roof, slightly cambered, with the Morse lamp
    X=np.linspace(A-.35,B+.35,9); cz=lambda x:ZR+.22+.26*(1-((x-(A+B)/2)/((B-A)/2+.35))**2); grid('roof',[[(x,y,cz(x)) for y in(y0-.35,y1+.35)] for x in X],[[(x/4,y/4) for y in(y0,y1)] for x in X]); faced(rect,'wlm',FL(ZR),A-.3,B+.3,y0-.3,y1+.3,out=-1)
    [grid('paint',[[(x,y,ZR+.1),(x,y,cz(x)+.03),(x,y+(.12 if y<yc else -.12),cz(x)+.03)] for x in X],[[(0,0)]*3]*len(X)) for y in(y0-.40,y1+.40)]; sweep('paint',[(B+.3,y0-.3,ZR),(B+.3,y1+.3,ZR),(A-.3,y1+.3,ZR),(A-.3,y0-.3,ZR)],[(0,-.06),(.08,-.05),(.12,.05),(.12,.20),(.05,.28),(-.05,.28)],closed=True); c=(xc,yc+.8,cz(xc)); lathe('paint',[(.30,0),(.30,.12),(.12,.2),(.10,.62),(.26,.72),(.26,.80)],c,14); lathe('lampg',[(.25,.80),(.27,.95),(.25,1.28)],c,14); lathe('b_brass',[(.27,1.28),(.29,1.33),(.17,1.48),(.05,1.54),(0,1.60)],c,14); [tube('b_brass',[(c[0]+.285*math.cos(t),c[1]+.285*math.sin(t),c[2]+.8),(c[0]+.285*math.cos(t),c[1]+.285*math.sin(t),c[2]+1.3)],.016,4) for t in np.arange(0,6.2,pi/3)]
    # sidelight in its open box, under the outer window
    m='green' if s>0 else 'red'; e=lambda a,b:sorted((s*a,s*b)); box('paint',*e(x1,x1+1.15),109.5,113.9,1.0,1.10); box(m,*e(x1+.01,x1+.06),109.6,113.9,1.10,2.95); box('paint',*e(x1,x1+1.15),109.45,109.58,1.10,2.95); box('paint',*e(x1,x1+1.15),109.45,111.4,2.95,3.05); q=(s*(x1+.55),110.3,1.10); lathe('b_brass',[(.40,0),(.42,.06),(.42,.35),(.36,.38)],q,16); lathe(m,[(.35,.38),(.37,.62),(.37,.95),(.35,1.18)],q,16); lathe('b_brass',[(.38,1.18),(.42,1.22),(.30,1.42),(.14,1.50),(.14,1.62),(.20,1.66),(0,1.74)],q,16)
def pelorus(x,y):
    """bearing instrument beside the bridge front"""
    box('bteak',x-.66,x+.66,y-.70,y+.70,0,.16); lathe('bteak',[(.40,.16),(.36,.4),(.26,.6),(.24,3.2),(.34,3.42),(.34,3.5)],(x,y,0),12); lathe('b_brass',[(.34,3.5),(.56,3.62),(.60,3.78),(.56,3.88),(.50,3.88)],(x,y,0),24); T=np.linspace(0,2*pi,29)[:-1]; add('card',[(x+.50*math.cos(a),y+.50*math.sin(a),3.87) for a in T],[tuple(range(28))],[[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in T]])
    lathe('b_brass',[(0,3.88),(.07,3.88),(.05,3.98),(0,4.0)],(x,y,0),10); box('b_brass',x-.05,x+.05,y-.52,y+.52,3.93,3.97); [box('b_brass',x-.05,x+.05,y+q-.02,y+q+.02,3.95,4.42) for q in(-.50,.50)]
def bridge_shelter():
    """sheltered middle of the bridge: nine windows in front, a screen with one window on each side, open aft of the screens"""
    FR=lambda d0:(lambda u,v,d:(u,nose(u)+d0+d,v)); NO,NI=.05,-.35; C=[-12.1,-9.07,-6.05,-3.02,0,3.02,6.05,9.07,12.1]; H=[(c-1.25,c+1.25,4.36,7.44) for c in C]; e=[-SX_-.2,-7.5,0,7.5,SX_+.2]
    for d in(NI,NO):
        for a,b in zip(e,e[1:]): faced(wallr,'wlm',FR(d),a,b,0,HO-.2 if d>0 else ZC,[h for h in H if h[0]<b and h[1]>a],out=1 if d>0 else -1)
    for c in C: k=(nose(c+.6)-nose(c-.6))/1.2; _put('bwin',c,nose(c)-.15,math.degrees(math.atan(k)))
    IN=lambda u,v,d:(u,nose(u)+NI-d,v); U=np.linspace(-SX_+.2,SX_-.2,13)
    for a,b in zip(U,U[1:]): slab('bteak',IN,a,b,3.92,4.04,0,.62); slab('bteak',IN,a,b,0,.42,0,.05)   # ledge under the windows, skirting
    [slab('wpaint',IN,u-.05,u+.05,.42,3.92,0,.035) for u in np.arange(-13.4,13.5,.62)]; [_bar('bteak',lambda u,v,d,q=q:(q+d,nose(q)+NI-u,v),0,.5,3.55,3.92,-.05,.05) for q in(-12.6,-7.5,-4.5,4.5,7.5,12.6)]
    y0,y1=115.66,nose(SX_)+NO; w=120.25
    for s in(1,-1):
        F=lambda u,v,d,s=s:(s*(SX_+d),u,v)
        for d in(-.20,.20): faced(wallr,'wlm',lambda u,v,e,d=d,F=F:F(u,v,d+e),y0,y1,0,HO-.2 if d>0 else ZC,[(w-1.25,w+1.25,4.36,7.44)],out=1 if d>0 else -1)
        _put('bwin',s*SX_,w,ALONG[s]); box('wpaint',*sorted((s*(SX_-.22),s*(SX_+.22))),y0-.1,y0+.02,0,HO-.2); G=lambda u,v,d,F=F:F(u,v,-.20-d); [slab('wpaint',G,u-.05,u+.05,.42,3.92,0,.035) for u in np.arange(y0+.3,y1-.5,.62)]; slab('bteak',G,y0,y1-.4,0,.42,0,.05); slab('bteak',G,y0+.3,y0+3.0,3.45,3.57,0,.72); [tube('b_brass',[G(u,2.5,.02),G(u,3.42,.62)],.04,6) for u in(y0+.6,y0+2.7)]
    # deckhead, beams and lamps
    P=[(14.0,WO+.1)]+[(x,nose(x)) for x in np.linspace(14.0,-14.0,13)]+[(-14.0,WO+.1)]; poly('wlm',FL(ZC),P,0); sweep('wpaint',[(*p,HO) for p in edgepath() if p[1]>WO+.2 and abs(p[0])>WB+.1 or p[1]>112],[(-.40,-.92),(.02,-.92),(.02,-.40)])
    for y in np.arange(WO+1.6,N0-1.,2.6): x=14.0 if y<nose(14.) else 11.; box('wpaint',-x,x,y-.12,y+.12,ZC-.40,ZC)
    for x in(-7.4,7.4): lathe('b_brass',[(.30,0),(.30,-.06),(.22,-.10)],(x,115.6,ZC),16); lathe('bulbw',[(.21,-.10),(.20,-.24),(.12,-.34),(0,-.37)],(x,115.6,ZC),14); lamp(x,115.6,ZC-.9,60,r=.2)
    # telegraphs. The engine pair at the two ends; the emergency telegraph just to port of the wheel (S); the docking and the relay telegraph between (G which is which)
    FULL=math.radians(154)
    for k,(x,y,o) in enumerate(((-11.4,121.2,FULL),(-8.15,122.5,math.radians(24)),(-4.2,122.5,0),(7.6,122.5,0),(11.4,121.2,FULL))): tele(k,x,y,o)
    # second wheel on its telemotor stand, compass, helm indicator
    lathe('b_brass',[(0,0),(.66,0),(.66,.10),(.48,.22),(.30,.5),(.24,1.2),(.24,2.2),(.36,2.42),(.36,2.55),(0,2.55)],(0,121.6,0),24); box('b_brass',-.24,.24,121.27,121.93,2.55,3.35); _drum('b_brass',lambda u,v,d:(u,121.27-d,2.95+v),0,0,.16,0,.38); wheel('w2',0,120.72,2.95,1.875); grating(-1.95,1.95,118.4,119.95); binnacle(0,123.25,.70)
    HI=lambda u,v,d:(u,122.55-d,ZC-1.05+v); _drum('b_brass',HI,0,0,.55,-.12,.03); _disc('helmd',HI,0,0,.5,.04,'b_brass'); tube('b_brass',[(0,122.6,ZC-.5),(0,122.6,ZC)],.05,6)
    # the shaft from this wheel to the telemotor in the wheelhouse ran along the deckhead (S)
    zs=ZC-.62; tube('b_brass',[(.0,121.75,3.3),(0,121.75,zs)],.055,8); tube('steelg',[(0,121.75,zs),(0,105.85,zs)],.055,8); [box('b_brass',-.17,.17,y-.17,y+.17,zs-.17,zs+.17) for y in(121.75,105.85)]; [box('b_brass',-.10,.10,y-.06,y+.06,zs-.10,ZC-.38) for y in(118.6,113.4,109.9,107.4)]
    lathe('b_brass',[(0,.62),(.10,.60),(.22,.52),(.30,.36),(.36,.12),(.46,0),(.40,0),(.30,.10),(0,.2)],(0,N0+1.0,7.78),26); tube('b_brass',[(0,N0+.2,8.55),(0,N0+1.0,8.55),(0,N0+1.0,8.36)],.045,6)   # ship's bell outside, over the middle window
    L=lambda u,v,d:(u,WO+d,v); u=3.3-7.05; _bar('mahog',L,u-.55,u+.55,2.35,3.75,0,.12); _drum('b_brass',L,u,3.05,.36,.12,.30); _disc('steelg',L,u,3.05,.36,.30); tube('b_brass',[L(u,3.05,.30),L(u,3.05,.50)],.09,10); tube('b_brass',[L(u,3.05,.46),L(u+.36,3.40,.46)],.05,8); ball('bteak',L(u+.42,3.46,.46),.10,n=8,m=12); slab('b_brass',L,u-.36,u+.36,2.45,2.62,.12,.14)   # watertight doors: the lever was on the bridge (Olliver, Boxhall). Place G
def wheelhouse():
    """built of wood for the sake of the compass, with solid teak side doors (S). Doorways aft lead to the rooms of 'officers'"""
    C=[-7.4,-3.65,0,3.75,7.4]; H=[(c-1.25,c+1.25,4.36,7.44) for c in C]
    for y,z in((WF-T,ZC),(WF+T,HO-.2)): faced(wallr,'wlm',lambda u,v,d,y=y:(u,y+d,v),-WB+(.26 if y<WF else 0),WB-(.26 if y<WF else 0),0,z,H,out=1 if y>WF else -1)
    for c in C: _put('bwit',c,WF,0.)
    f=lambda u,v,d:(u,WO+d,v); slab('wpaint',f,-WB,WB,0,.5,0,.05); [frame('wpaint',f,c-1.45,c+1.45,.8,3.9,[(0,0),(0,.03),(.05,.045),(.12,.0)]) for c in C]; slab('bteak',f,-WB-.02,WB+.02,.0,.30,.05,.16)   # teak foundation, still on the wreck
    xi=9.79
    for s in(1,-1):
        h=[(RY0,RY1,0,6.6),(103.9,106.4,4.36,7.44)]; faced(wallr,'wlm',lambda u,v,d,s=s:(s*(WB+d),u,v),HF,WO,0,HO-.2,h); faced(wallr,'wlm',lambda u,v,d,s=s:(s*(xi-d),u,v),WA,WF-T,0,ZC,h+([(95.6,98.9,0,8.5)] if s<0 else [(95.675,97.625,0,6.3)]))
        _put('bwit',s*(WB-.13),105.15,ALONG[s]); G=lambda u,v,d,s=s:(s*(WB-.13+d),u,v); jamb('bteak',G,RY0,RY1,0,6.6,-.13,.13); [frame('bteak',lambda u,v,d,e=e:G(u,v,e*(.13+d)),RY0,RY1,-.3,6.6,[(-.24,0),(-.24,.05),(-.06,.075),(0,.05),(0,0)]) for e in(1,-1)]; box('bteak',*sorted((s*(WB-.3),s*(WB+.06))),RY0,RY1,0,.09)
        # solid teak door, hinged forward, standing open outwards as on the plan
        a=math.radians(12); u_=np.array((s*math.cos(a),math.sin(a))); n_=np.array((-u_[1],u_[0])); o=np.array((s*(WB+.05),RY1+.04)); D=lambda u,v,d:(*(o+u_*u+n_*d),v)
        [slab('bteak',lambda u,v,d,e=e:D(u,v,e*d),.0,2.24,.10,6.55,0,.09) for e in(1,-1)]; [frame('bteak',lambda u,v,d,e=e:D(u,v,e*d),.22,2.02,c,e_,[(0,.09),(.02,.115),(.07,.115),(.11,.06),(.13,.06)]) for e in(1,-1) for c,e_ in((.4,2.7),(3.1,6.25))]; [_turn('b_brass',lambda u,v,d,e=e:D(u,v,e*(.09+d)),2.08,3.1,[(.08,0),(.08,.02),(.03,.03),(.028,.12),(.085,.16),(.08,.21),(0,.24)],12) for e in(1,-1)]
    # after wall with the doors of the chart room and the pilot room, corridor to port, navigating room to starboard
    A=lambda u,v,d:(u,WA+d,v); faced(wallr,'wlm',A,-xi,xi,0,ZC,[(-6.425,-4.475,0,6.3),(5.175,7.125,0,6.3)]); portal(A,-6.425,-4.475,6.3,'officers'); portal(A,5.175,7.125,6.3,'officers'); [frame('bteak',A,a,b,-.3,6.3,[(-.22,0),(-.22,.045),(-.05,.07),(0,.045),(0,0)]) for a,b in((-6.425,-4.475),(5.175,7.125))]
    N=lambda u,v,d:(xi-d,u,v); portal(N,95.675,97.625,6.3,'officers'); frame('bteak',N,95.675,97.625,-.3,6.3,[(-.04,0),(-.04,.045),(0,.045),(0,0)]); K=lambda u,v,d:(-xi+d,u,v); portal(K,95.6,98.9,8.5,'officers',kind='open')
    faced(rect,'wlm',FL(ZC),-xi,xi,WA,WF-T,out=-1); [box('wpaint',-xi,xi,y-.13,y+.13,ZC-.34,ZC) for y in np.arange(WA+2.,WF-.5,2.6)]
    I=lambda u,v,d:(u,WF-T-d,v)
    for F,a,b in((I,-xi,xi),(A,-xi,-6.65),(A,-4.25,4.95),(A,7.35,xi),*[(lambda u,v,d,s=s:(s*(xi-d),u,v),98.95 if s<0 else 97.7,RY0-.24) for s in(1,-1)],*[(lambda u,v,d,s=s:(s*(xi-d),u,v),RY1+.24,WF-T) for s in(1,-1)]): slab('bteak',F,a,b,0,.5,0,.06); slab('bteak',F,a,b,3.62,3.78,0,.09); [slab('wpaint',F,u-.045,u+.045,.5,3.62,0,.035) for u in np.arange(a+.3,b,.62)]
    [slab('bteakw',lambda u,v,d:(u,WF-T-.10-d,v),c-1.15,c+1.15,7.50-.12*q-.10,7.50-.12*q,0,.10) for c in C for q in range(5)]   # blinds, drawn up by day (P: Hichens)
    # main wheel, telemotor, steering compass
    lathe('b_brass',[(0,0),(.75,0),(.75,.12),(.66,.22),(.54,.30),(.46,.6),(.40,1.3),(.44,1.75),(.56,1.95),(.56,2.10),(0,2.10)],(0,105.85,0),32); box('b_brass',-.55,.55,105.40,106.36,2.10,3.15); grid('b_brass',[[(-.55,105.88-.49*math.cos(a),3.15+.28*math.sin(a)),(.55,105.88-.49*math.cos(a),3.15+.28*math.sin(a))] for a in np.linspace(0,pi,11)],[[(0,0)]*2]*11); [add('b_brass',[(q,105.88-.49*math.cos(a),3.15+.28*math.sin(a)) for a in np.linspace(0,pi,11)],[tuple(range(11))],[[(0,0)]*11]) for q in(-.55,.55)]
    [tube('b_brass',[(q*.36,106.15,0),(q*.36,106.15,2.15)],.08,10) for q in(1,-1)]; [_disc('helmd',lambda u,v,d,q=q:(q*(.56+d),105.88+u,2.72+v),0,0,.22,.02,'b_brass',flip=q) for q in(1,-1)]; tube('b_brass',[(0,105.85,3.4),(0,105.85,ZC-.62)],.055,8)
    _drum('b_brass',lambda u,v,d:(u,105.40-d,2.67+v),0,0,.17,0,1.05); wheel('w1',0,104.2,2.67,1.75); grating(-2.4,2.4,102.0,103.6,.24); binnacle(0,107.6,.66)
    # shelf, telephones and two clocks on the after wall (telephones S, two clocks P, places G)
    slab('bteak',A,-4.1,4.1,3.0,3.14,0,1.07); rect('bteak',lambda u,v,d:(u,WA+v,3.0),-4.1,4.1,0,1.07); [_bar('bteak',lambda u,v,d,q=q:(q+d,WA+u,v),0,.9,2.3,3.0,-.06,.06) for q in(-3.9,-1.3,1.3,3.9)]
    for q in(-.85,.85): _drum('b_brass',A,q,6.6,.56,0,.2); _disc('clockf',A,q,6.6,.50,.21,'b_brass',flip=-1)
    for u in(-3.3,-2.15,2.15,3.3): phone(A,u)
    box('leather',-.95,.95,WA+.15,WA+.95,3.14,3.17); [box('paper',-.90+q*.92,-.02+q*.92,WA+.18,WA+.92,3.17,3.24) for q in(0,1)]; tube('bteak',[(1.1,WA+.4,3.18),(1.75,WA+.5,3.18)],.025,6)
    # over the middle window: list indicator, course board with its little lamp (P: Hichens; look and place G)
    _drum('b_brass',I,0,8.02,.36,0,.16,28); _disc('listd',I,0,8.02,.32,.17,'b_brass'); slab('mahog',I,1.0,2.9,7.62,8.40,0,.09); rect('course',I,1.08,2.82,7.70,8.32,.095,uv=(0,1,0,1)); tube('b_brass',[I(1.95,8.42,0),I(1.95,8.46,.35),I(1.95,8.36,.42)],.03,6); lathe('b_brass',[(.0,.10),(.07,.09),(.15,0)],I(1.95,8.26,.42),12)
    flaglocker(I); signallocker(I); [(lathe('b_brass',[(.28,0),(.28,-.06),(.2,-.1)],(x,102.,ZC),16),lathe('bulbw',[(.19,-.10),(.18,-.24),(.11,-.33),(0,-.36)],(x,102.,ZC),14),lamp(x,102.,ZC-.9,70,r=.2)) for x in(-5.2,5.2)]
def phone(F,u):
    """loud-speaking navy telephone"""
    slab('mahog',F,u-.42,u+.42,4.2,6.0,0,.12); _drum('b_brass',F,u,5.3,.28,.12,.40); _disc('b_brass',F,u,5.3,.28,.40); tube('b_brass',[F(u,5.3,.40),F(u,5.3,.58),F(u,5.25,.76),F(u,5.17,.94)],[.085,.095,.16,.27],16,cap=False); tube('leather',[F(u-.29,5.35,.2),F(u-.36,4.8,.3),F(u-.26,4.5,.25)],.032,5); lathe('b_brass',[(0,0),(.14,0),(.16,.12),(.09,.28),(0,.28)],F(u-.26,4.3,.26),12); slab('paper',F,u-.32,u+.32,5.76,5.91,.12,.13)
    for q in(-.16,.16): _drum('b_brass',F,u+q,6.24,.15,0,.14,18); _disc('b_brass',F,u+q,6.24,.15,.14,n=18)
def flaglocker(I):
    """port forward corner: one pigeon-hole for each flag of the International Code of 1901, rolled ready to bend on"""
    x0,x1,d1=-9.72,-2.9,2.0; F=lambda u,v,d:(u,WF-T-d,v); nx,nz=9,4; ux=np.linspace(x0+.08,x1-.08,nx+1); vz=np.linspace(.40,3.35,nz+1)
    slab('bteak',F,x0,x1,3.42,3.56,0,d1+.08); rect('bteak',lambda u,v,d:F(u,3.42,v),x0,x1,0,d1+.08); rect('hdark',F,x0,x1,.1,3.42,1.02); [_bar('bteak',lambda u,v,d,q=q:F(q+d,v,u),1.02,d1,.1,3.42,-.04,.04) for q in ux]; [_bar('bteak',lambda u,v,d,q=q:F(u,q+d,v),x0+.05,x1-.05,1.02,d1,-.035,.035) for q in vz]; slab('bteak',F,x0,x1,0,.40,0,d1); [slab('bteak',F,x0,x1,q-.035,q+.035,d1-.01,d1+.015) for q in vz]; [slab('bteak',F,q-.04,q+.04,.4,3.42,d1-.01,d1+.015) for q in ux]
    rect('bteak',lambda u,v,d:F(x1,v,u),0,d1,.0,3.42)
    for i in range(nx*nz):   # end of a rolled flag from the sheet of 8 x 5 cells, a cord with a toggle, a letter plate below
        r_=i//nx; q=i%nx; u=(ux[q]+ux[q+1])/2; v=vz[nz-1-r_]+.035; r=.232+.022*((i*7)%3-1); G=lambda s_,t,d,u=u,v=v,r=r:F(u+s_,v+r+t,d); f=d1-.13-.05*((i*5)%4); c=((i%8+.5)/8,1-(i//8+.5)/5); A_=np.linspace(0,2*pi,15); pr=((1.,f-.75),(1.,f-.03),(.93,f+.025),(.55,f+.045),(0,f+.03)); sq=.93+.03*((i*3)%3)
        grid('flags',[[G(r*k*math.cos(a),r*sq*k*math.sin(a)-r*(1-sq),d) for k,d in pr] for a in A_],[[(c[0]+.058*k*math.cos(a),c[1]+.092*k*math.sin(a)) for k,_ in pr] for a in A_])
        w=.13*(-1)**i; tube('rope',[G(w,-r*.4,f+.05),G(w+.02,-r*.85,f+.14),G(w+.01,-r*1.02,d1+.05),G(w-.01,-r-.16,d1+.05)],.014,4,cap=False); tube('bteak',[G(w-.10,-r-.17,d1+.05),G(w+.08,-r-.165,d1+.05)],[.016,.026,.016][::2],6)
        k=i%12; l=i//12; quad('flags',[F(u+.03,vz[nz-1-r_]-.075,d1+.019),F(u+.23,vz[nz-1-r_]-.075,d1+.019),F(u+.23,vz[nz-1-r_]+.075,d1+.019),F(u+.03,vz[nz-1-r_]+.075,d1+.019)],[(.5+(k+e)/24,.2-(l+g)/15) for e,g in((.05,.95),(.95,.95),(.95,.05),(.05,.05))])
def signallocker(I):
    """starboard forward corner: cupboard for lamps and rockets; a megaphone and a hand lamp stand on it (G)"""
    F=lambda u,v,d:(u,WF-T-d,v); x0,x1=2.9,9.72; slab('bteak',F,x0,x1,3.42,3.56,0,2.08); slab('bteak',F,x0,x1,0,3.42,0,1.95); rect('bteak',lambda u,v,d:F(x0,v,u),0,1.95,0,3.42); e=np.linspace(x0+.06,x1-.06,5)
    for a,b in zip(e,e[1:]): slab('bteak',F,a+.03,b-.03,.32,3.30,1.95,2.0); frame('bteak',F,a+.18,b-.18,.50,3.12,[(0,2.0),(.02,2.025),(.07,2.025),(.10,1.97)]); _turn('b_brass',F,b-.12,1.95,[(.05,2.0),(.05,2.02),(.02,2.03),(.05,2.07),(0,2.10)],8)
    c=F(4.6,3.56,1.1); lathe('b_brass',[(.42,0),(.40,.05),(.26,.5),(.12,1.05),(.10,1.25),(.17,1.33)],c,20); c=F(7.9,3.56,1.1); lathe('b_brass',[(.24,0),(.26,.05),(.26,.18),(.22,.2)],c,14); lathe('lampg',[(.21,.2),(.23,.4),(.21,.6)],c,14); lathe('b_brass',[(.24,.6),(.25,.64),(.12,.80),(.05,.84),(0,.86)],c,14); tube('b_brass',[(c[0]-.22,c[1],c[2]+.62),(c[0]-.16,c[1],c[2]+1.05),(c[0]+.16,c[1],c[2]+1.05),(c[0]+.22,c[1],c[2]+.62)],.018,5)
def under_bridge():
    """what is seen from A Deck: edge and underside of the bridge deck"""
    P=[(x,nose(x)) for x in np.linspace(46.2,-46.2,41)]; sweep('paint',[(*p,0) for p in P],[(0,-1.16),(.10,-1.14),(.10,.0),(0,.02)])
    if ENDS: return   # rooms/_ends.py draws the rest
    poly('farwhite',FL(-.45),[(46.2,YP)]+P+[(-46.2,YP)],0)
    for x in np.arange(-44,44.1,4.): box('farwhite',x-.10,x+.10,YA_ if abs(x)<31 else YP,nose(x)-.15,-1.0,-.45)
    for x in(-39.,-28.,-17.,-6.,6.,17.,28.,39.): tube('farwhite',[(x,nose(x)-.6,-9.5),(x,nose(x)-.6,-.45)],.17,8)
def boatcover(X,Y,z,L=13.75):
    """canvas laced down over a collapsible (P for the starboard boat: Queenstown photograph)"""
    n=30; S=np.sin(np.linspace(-1,1,n+1)*pi/2); B=lambda s:4.05*max(0,1-abs(s)**3.4)**.8+.06; H=lambda s:.62*(1-abs(s)**2.2)+.10; rows=[]; low=[]
    for i,s in enumerate(S):
        w=B(s); y=Y+s*L; h=H(s); sc=.10*(i%2); e=[(-1.015,1.42+sc),(-1.02,1.85),(-1.0,2.24),(-.86,2.36+h*.10),(-.5,2.42+h*.52),(-.16,2.44+h*.93),(0,2.46+h)]; e+=[(-a,b) for a,b in e[::-1][1:]]; rows.append([(X+a*w,y,z+b+(.035*((i%2)*2-1) if .2<abs(a)<.95 else 0)) for a,b in e]); low.append((rows[-1][0],rows[-1][-1]))
    grid('canvas',rows,[[(0,0)]*13]*len(rows))
    for k in(0,1): sg=-1 if k==0 else 1; [tube('rope',[(p[k][0]+sg*.02,p[k][1],p[k][2]+.06),(X+sg*B(S[min(i+1,n)])*.90,Y+(S[i]+S[min(i+1,n)])/2*L,z+.72),(q[k][0]+sg*.02,q[k][1],q[k][2]+.06)],.022,4,cap=False) for i,(p,q) in enumerate(zip(low,low[1:])) if 2<i<n-3]
    for q in(-8.6,-3.,3.,8.6): W=B(q/L)+.05; tube('rope',[(X-W,Y+q,z+.55),(X-W-.02,Y+q,z+2.2),(X-W*.5,Y+q,z+2.52+H(q/L)*.5),(X,Y+q,z+2.52+H(q/L)),(X+W*.5,Y+q,z+2.52+H(q/L)*.5),(X+W+.02,Y+q,z+2.2),(X+W,Y+q,z+.55)],.045,6,cap=False)
def stairs_to_A():
    """openings of the two stairs down to A Deck, each with a bulwark on three sides, open aft (S: expedition reports, plan). rooms/prom.py draws the stairs"""
    for s,k in((-1,'fl_ab_fp'),(1,'fl_ab_fs')):
        x0,x1,y0,y1=STA[s]; a,b,c,d=x0-.16,x1+.16,y0-.05,y1+.16; bulwark([(a,c),(a,d),(b,d),(b,c)],3.30); [box('bteak',x-.13,x+.13,c-.13,c+.13,0,3.62) for x in(a,b)]; slab('bteak',WY(y0,-1),x0,x1,-.10,.02,-.12,.05)
        if not any(q['k']=='well' and abs(q['c'][0]-(x0+x1)/2)<2 and abs(q['c'][1]-(y0+y1)/2)<4 for q in PORTALS): PORTALS.append(dict(c=[round((x0+x1)/2,3),round((y0+y1)/2,3),0.],u=[0.,-1.],n=[0,0,1],w=round(x1-x0,2),h=round(y1-y0,2),to='prom',k='well',id=k))
YP,YA_=113.4,114.5   # where the A Deck promenade joins, front of the house on A Deck
def a_front():
    """front of the house on A Deck, seen from the bow: windows of the forward cabins (places: plans/edits/A.json)"""
    W=(-25.7,-19.3,-12.2,-4.3,4.3,12.2,19.3,25.7); z=-9.5; F=WY(YA_,1); G=lambda u,v,d:F(u,v+z,d); wallr('white',G,-31.5,31.5,0,9.05,[(x-.917,x+.917,3.,6.583) for x in W],0,sc=(8,10)); [_put('hwin'+'ab'[i%2] if abs(abs(x)-12.2)>.1 else 'hwinc',x,YA_,0.,z-1.15) for i,x in enumerate(W)]
    slab('paint',G,-31.5,31.5,0,.35,0,.05); [rect('white',lambda u,v,d,s=s:(s*31.5+s*d,u,v+z),YP-.1,YA_,0,9.05,sc=(8,10)) for s in(1,-1)]
    for s in(1,-1): portal(WY(YP,1),*sorted((s*31.,s*46.2)),9.05,'prom',z=z,kind='open')
ENDS=os.path.exists('rooms/_ends.py')
def house_all():
    [boatcover(s*17.,globals().get('CYR',62.),HO+.1) for s in(1,-1)]; stairs_to_A(); ENDS or a_front(); house_outside(); bridge_open(); bridge_shelter(); wheelhouse(); under_bridge()
HVIEWS=dict(hside=((29.5,46.,5.1),(23.5,72.,5.),66),hport=((-30,40.,5.4),(-23,60.,5.),70),hfwd=((31,95.,5.5),(16,110.,4.6),74),hroof=((30,-14,26),(0,70,8),60),hbr1=((0,110.4,5.6),(0,125,4.5),84),hbr2=((9,111,5.6),(-12,122.5,3.6),80),hwh1=((0,97.4,5.6),(0,109,4.7),86),hwh2=((8.6,108,5.8),(-6,96,4.2),88),hwh3=((-1.5,101.,5.4),(-6.5,108.,2.2),70),hwing=((26,111.6,5.4),(44,112.5,4.4),76),hcab=((58,124,3),(44,112,4),52),hfront=((26,152,-6),(0,118,2),62),hair=((66,150,46),(0,96,4),56),hdoor=((-15,104,5.4),(-5,101,4),84),hskid=((26.2,70.5,4.),(22.9,75,2.2),60),hwin=((26.6,80.8,5.4),(22.9,80.8,5.5),56),hwinch=((34,14,5.2),(26.5,8,2.),62),hunder=((14,133,-4.6),(4,118,-3.6),78),hstair=((26.,89.,5.8),(33.4,99,1.2),70),hcover=((25,47,14.),(16.5,62,10.9),58),hafront=((6,152,-4.6),(0,114,-4.9),66),hflag=((-4.4,103.2,4.9),(-6.6,107.,2.0),52),hgate=((26,27,5.5),(32,40,3.4),70))
