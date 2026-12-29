"""The forward Grand Staircase and the halls round it: Boat Deck, A, B and C Decks. Ship feet; x to starboard, y to the bow, z 0 = A Deck (Boat +9.5, B -9, C -18).
Outlines and doorways: the 1911 plates in The Shipbuilder, corrected with Titanic's own first class plan of December 1911. Stairs, balustrade, clock wall and dome: the drawing the first staircase was made from
(build.py, room.py, after William Rau's photographs of Olympic), moved 3.4 ft forward to where the plates have it: the wall with the clock stands at y 3.4. Lifts: The Shipbuilder p. 106 and Fig. 74. Star floor: research/MATERIALS-FIRST.md part 4."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from furn import *
pi=math.pi; exec(open('tex_fix_soft.py').read()); CANE('cane')
SY=3.4; TX=10.55; TF=10.9; DK=dict(BOAT=(9.5,18.95),A=(0.,8.95),B=(-9.,-.6),C=(-18.,-9.6))   # floor and ceiling of each hall; half width and front of the lift trunk
# ---------------- materials
OAK=dict(tex='oak.jpg',nrm='oak_n.png',rough=.45,ns=.5,bakecol=(.28,.155,.07))
mat('soak',**OAK,web=dict(k='varnish',cut=2.0)); mat('oakw',**OAK,lm=True,web=dict(k='varnish',cut=1.5)); mat('sflute',**OAK,web=dict(k='varnish',cut=2.4,sharp=80)); mat('soak_d',(.23,.115,.045),.42,web=dict(k='varnish')); mat('sbrass',(.72,.53,.27),.3,1.,web=dict(k='metal')); mat('gilt',(.62,.41,.17),.36,.95,web=dict(k='metal',sharp=95)); mat('giltmed',(.62,.41,.17),.38,1.,nrm='orn_n.png',web=dict(k='metal'))
mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45,ns=.75,bakecol=(.22,.12,.055),web=dict(k='varnish')); mat('clock',tex='clock_a.jpg',nrm='clock_n.png',rough=.45,bakecol=(.25,.14,.06),web=dict(k='varnish')); mat('dial',tex='dial.jpg',rough=.3,bakecol=(.8,.76,.66)); mat('iron',(.025,.022,.02),.42,.7,web=dict(k='iron',sharp=80)); mat('bronze',(.10,.055,.03),.35,.85,web=dict(k='metal'))
mat('cwhite',(.82,.80,.75),.6,lm=True,web=dict(k='paint')); mat('wmould',(.82,.80,.75),.55,web=dict(k='paint',cut=2.6)); mat('dome',tex='gs_dome.jpg',rough=.4,emit=4.8,web=dict(glow=False)); mat('dayg',(.85,.92,1.),.4,emit=4.4,two=True,web=dict(glow=False)); mat('dimg',(.95,.80,.55),.4,emit=.9,two=True,web=dict(glow=False))
mat('floor',tex='gs_star.jpg',nrm='gs_star_n.png',rough=.30,ns=.35,lm=True,bakecol=(.58,.52,.40),web=dict(k='glaze',tint=(.96,.92,.86))); mat('lino',tex='gs_lino.jpg',rough=.32,lm=True,bakecol=(.60,.54,.41),web=dict(k='glaze',tint=(.96,.92,.86))); mat('tread',tex='gs_lino.jpg',rough=.36,bakecol=(.55,.48,.35),web=dict(k='glaze',cut=1.3,tint=(.86,.80,.71))); mat('line',tex='gs_line.jpg',rough=.34,bakecol=(.045,.04,.035),web=dict(k='glaze',cut=1.6))
mat('elev',tex='gs_elev.jpg',rough=.25,bakecol=(.80,.78,.70),web=dict(k='enamel')); mat('paint1',tex='gs_ruins.jpg',rough=.40,bakecol=(.35,.28,.17)); mat('paint2',tex='gs_nymphs.jpg',rough=.40,bakecol=(.22,.20,.09)); mat('plates',tex='gs_plates.jpg',rough=.34,metal=.0,bakecol=(.32,.20,.08)); mat('pane',(.9,.95,.94),.03,web=dict(clear=1,opacity=.13,noexport=0)); mat('bulb',(1,.80,.50),.3,emit=2.6); mat('bead',(.90,.80,.60),.10,web=dict(k='enamel',sharp=80)); mat('cutg',(.86,.84,.78),.08,web=dict(k='enamel',sharp=20))
LAMPT=(1.25,1.6,2.2)   # the eye takes lamplight for white and still sees blue cloth as blue; a picture does not, so the page gets the cloth a little lighter and cooler
mat('seat',tex='gs_seat.jpg',nrm='gs_cloth_n.png',rough=.88,ns=.6,bakecol=(.050,.089,.138),web=dict(k='linen',cut=1.4,sharp=55,tint=LAMPT)); mat('hidc',tex='gs_cush.jpg',nrm='gs_cloth_n.png',rough=.88,ns=.6,two=True,bakecol=(.061,.117,.195),web=dict(k='linen',cut=9.,tint=LAMPT)); mat('cordg',(.050,.120,.275),.8,bakecol=(.040,.075,.125),web=dict(k='linen',cut=9.)); mat('baize',tex='gs_baize.jpg',nrm='gs_baize_n.png',rough=.95,ns=.5,bakecol=(.05,.102,.045),web=dict(k='linen',cut=1.6,tint=(.95,1.15,1.8)))
mat('mahog',tex='lb_mahog.jpg',rough=.32,bakecol=(.078,.016,.010),web=dict(k='varnish',cut=1.6)); mat('plush',(.19,.018,.022),.9,nrm='tf_velv_n.png',ns=.25,web=dict(k='pile',cut=1.2,sharp=50)); mat('frost',(.95,.90,.78),.4,emit=1.5,two=True,web=dict(glow=False)); mat('dark',(.012,.011,.010),.8); mat('steel',(.58,.57,.55),.26,1.); mat('shaft',(.36,.35,.32),.7,two=True); mat('lcart',tex='gs_cart.jpg',nrm='gs_cart_n.png',rough=.45,ns=.6,bakecol=(.24,.135,.06),web=dict(k='varnish')); mat('marb',tex='c_marble.jpg',rough=.18,bakecol=(.70,.66,.60),web=dict(k='stone')); mat('ebony',(.018,.014,.012),.16); mat('ivory',(.80,.77,.68),.35)
# ---------------- the staircase: drawn by the functions the first one was made with, in their own frame (clock wall at y 0)
_ring=ring
def ring(m,F,P,prof,g=None):
    _ring(m,F,P,prof,g); p=np.asarray(P,float); n=len(p); k=len(prof)-1; d=np.roll(p,-1,0)-p; a=np.arctan2(d[:,1],d[:,0]); U=ACC[(g or GRP[0],m)]['uv']; c=0
    for i in range(1,n):
        b=abs((a[i]-a[i-1]+pi)%(2*pi)-pi); c=c if b<.53 else i
        if c<i:
            for j in range(k): f=len(U)-n*k+i*k+j; U[f]=[(u+(c-i)*.27,v+(c-i)*.41) for u,v in U[f]]
BN={}; src=open('build.py').read()
for a,b in(("n=28 if lod>=1 else 16","n=28 if lod>=1 else 20 if lod>.6 else 16"),("(14,20) if lod>=1 else (8,10)","(14,20) if lod>=1 else (10,14) if lod>.6 else (8,10)"),("21 if lod>=1 else 9","21 if lod>=1 else 13 if lod>.6 else 9"),("range(4 if lod>=1 else 1)","range(4 if lod>=1 else 3 if lod>.6 else 1)"),("[4*sc,7.5*sc*th,6*sc*th,1.2*sc],5)","[4*sc,7.5*sc*th,6*sc*th,1.2*sc],4,cap=False)")): assert a in src,a; src=src.replace(a,b)
exec(src[:src.index("exec(open('room.py')")].replace('os.path.abspath(__file__)',"os.path.abspath('build.py')"),BN); rm=open('room.py').read(); cut_=lambda a,b:rm[rm.index(a):rm.index(b)]
# the count of the steps, mended: seven to each side (Rau's photograph and the plan of December 1911), eleven in the lower flights from B and C Deck (plan); the pitch, rails and landings stay as they were fitted
NL=[12]; st_=src[src.index('def stairs('):src.index('# ---------- decks')]
for a,b in(("fr={k:front(12-k) for k in range(1,13)}","N_=NL[0]; q_=12*rr/N_; t_=lambda k:(N_-k)*11/(N_-1); fr={k:front(t_(k)) for k in range(1,N_+1)}"),("for k in range(1,12):","for k in range(1,N_):"),("zt=z+k*rr; n=len(f)","zt=z+k*q_; n=len(f)"),("in((-rr,-.09,.09,.09,'oak')","in((-q_,-.09,.09,.09,'oak')"),("max(-W_(12-k)-.0,min(W_(12-k),x))","max(-W_(t_(k+1))-.02,min(W_(t_(k+1))+.02,x))"),("f=fr[12]; grid('oak',[[(x,y+.09,zl-rr)","f=fr[N_]; grid('oak',[[(x,y+.09,zl-q_)")): assert st_.count(a)==1,a; st_=st_.replace(a,b)
def seven(t):   # a side flight of seven risers on the same line as the six before
    for a,b in(("xs=[4.5+1.1*i for i in range(6)]","xs=[4.5+5.5/6*i for i in range(7)]; p_=6*rr/7"),("zt=zl+(i+1)*rr; x1=x+1.22 if i<5 else 10.6","zt=zl+(i+1)*p_; x1=x+1.03 if i<6 else 10.6"),("[q(x+.09,-5.85,zt-rr),q(x+.09,-.0,zt-rr)","[q(x+.09,-5.85,zt-p_),q(x+.09,-.0,zt-p_)")): assert t.count(a)==1,a; t=t.replace(a,b)
    return t
BN['NL']=NL; exec(seven(st_),BN)
exec(cut_('def wall2','AC=8.95'),BN); exec(cut_('PF=[(','painting(-DB'),BN); exec(cut_('def run(','lowerwell(0,8.38)'),BN); CORN,BASE,DADO,r=BN['CORN'],BN['BASE'],BN['DADO'],BN['r']
NM=dict(oakw='oakw',oak='soak',oak_d='soak_d',brass='sbrass',gilt='gilt',giltmed='giltmed',carve='carve',iron='iron',tread='tread',paint='paint1',white='wmould',clock='clock',dial='dial',dome='dome')
def rename(g,to=None,shift=0.,**over):
    for k in[k for k in ACC if k[0]==g]:
        a=ACC.pop(k); a['v']=[np.asarray(v,float)+(0,shift,0) for v in a['v']]; m=over.get(k[1]) or NM.get(k[1],k[1]); t=ACC[(to or g,m)]
        if t['n']: a['f']=[tuple(i+t['n'] for i in f) for f in a['f']]
        t['v']+=a['v']; t['f']+=a['f']; t['uv']+=a['uv']; t['c']+=a['c']; t['n']+=a['n']
# every length of balustrade, newel, finial and column is a piece of its own, with a plain version for the distance. Straight lengths are laid along x from their lower end, so one drawing serves both sides
_PC={}
def repeat(key,name,draw,plain,at):
    if key not in _PC:
        n=f'{name}{len(_PC)}'; _PC[key]=n; INST[n]=[]; g=GRP[0]
        for q,fn in(('i_'+n,draw),(f'i_{n}~',plain)): GRP[0]=q; fn(); GRP[0]=g; rename(q)
    INST[_PC[key]].append(at); return _PC[key]
def ironfar(F,L,H,wide=True):   # the scrollwork seen from across the hall
    W=1212.; k=L/(W if wide else 230.); S=lambda x,y:(L/2+(x-(632 if wide else 147))*k,(455-y)/305*H); sc=H/305; SP=BN['SP']; mm=(0,1) if wide else (0,)
    def T(P,w=5.2,m='iron',seg=3): [tube(m,[F(*S(1264-x if q else x,y),0) for x,y in P],w*sc,seg,cap=False) for q in mm]
    ov=lambda cx,cy,rx,ry,n=10:tube('iron',[F(*S(cx+rx*math.cos(a),cy+ry*math.sin(a)),0) for a in np.linspace(0,2*pi,n+1)],5*sc,3,cap=False); kx=k/sc if wide else 1.
    def med(cx,cy,rx,ry): [add('giltmed',[F(*S(cx+q*rx/kx*math.cos(a),cy+q*ry*math.sin(a)),sd*sc*h) for q,h in((1,1.),(.6,13.)) for a in np.linspace(0,2*pi,9)[:-1]]+[F(*S(cx,cy),sd*sc*17)],[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[(8+i,8+(i+1)%8,16) for i in range(8)],[[(.3,.75)]*4]*8+[[(.3,.75)]*3]*8) for sd in(1,-1)]
    def bud(x,y,q): [ball('gilt',F(*S(1264-x if m else x,y),0),q*sc,n=2,m=4) for m in mm]
    if wide:
        for y in(190,424): tube('iron',[F(*S(x,y),0) for x in(38,1226)],4*sc,3,cap=False)
        [T([(x,150),(x,455)],4) for x in(57,225,295)]
        T(SP(345,252,5,38,-262,112,7)+[(357,197),(405,213),(437,262),(436,322),(405,368),(362,384),(330,366),(312,330)]); T(SP(364,332,6,35,630,254,7)+[(316,322),(309,358),(330,396),(376,412),(434,402),(484,355),(516,285),(546,220),(582,190)]); T(SP(494,233,4,28,560,256,6)+[(455,216),(441,245),(440,275)],4); T([(512,440),(512,398),(577,398),(577,428)],4)
        ov(632,303,75/kx,103); ov(147,305,70/kx,97); ov(1117,305,70/kx,97); [med(x,302,44,68) for x in(632,147,1117)]; [bud(x,y,17) for x in(57,220,287) for y in(195,421)]
        T([(596,190),(566,208),(541,252),(524,300),(503,352),(480,392),(444,418)],13,'gilt',4); T([(632,196),(600,177),(552,186)],12,'gilt',4); bud(612,432,17)
    else: [tube('iron',[F(*S(x,y),0) for x in(35,259)],4*sc,3,cap=False) for y in(190,424)]; ov(147,305,70,97); med(147,305,42,66); [bud(x,y,17) for x in(57,237) for y in(195,421)]
_iron=BN['iron']; BN['iron']=lambda F,L,H,wide=True,lod=1.:ironslim(F,L,H,lod) if L<.5 and H<1.55 else _iron(F,L,H,wide,lod) if lod>=.3 else ironfar(F,L,H,wide)
_bal,_ped,_fin,_col=(BN[n] for n in('balus','pedestal','finial','column')); LOD=[None]
def balus(P,rail,iz0,iz1,bot,strips=(),ends=(0,0),lod=1.,panels=None):
    P=np.asarray(P,float); lod=LOD[0] or lod; d=np.diff(P[:,:2],axis=0); a=np.unwrap(np.arctan2(d[:,1],d[:,0])); line=np.ptp(a)<1e-3; L=float(np.hypot(*d.T).sum())
    if line and P[-1][2]<P[0][2]-1e-6: P=P[::-1]; ends=ends[::-1]; strips=[L-s for s in strips][::-1]; d=np.diff(P[:,:2],axis=0)
    if line and abs(P[-1][2]-P[0][2])<1e-6 and abs(ends[0]-ends[1])<1e-6 and np.allclose(sorted(strips),sorted(L-np.array(strips,float))):
        m_=(P[0]+P[-1])/2
        if -d[0][1]*(0-m_[0])+d[0][0]*(-9.5-m_[1])<0: P=P[::-1]; d=np.diff(P[:,:2],axis=0)
    t=math.atan2(d[0][1],d[0][0]) if line else 0.; o=P[0].copy(); c,s=math.cos(-t),math.sin(-t); Q=P-o; Q=np.c_[Q[:,0]*c-Q[:,1]*s,Q[:,0]*s+Q[:,1]*c,Q[:,2]]; k=max(1,round((len(Q)-1)/10)); I=sorted({*range(0,len(Q),k),len(Q)-1}) if not line else [0,len(Q)-1]
    key=('b',tuple(np.round(Q[I],2).ravel()),rail,iz0,iz1,bot,tuple(np.round(strips,2)),ends,lod); at=(o[0],o[1]+SY,o[2],math.degrees(t))
    repeat(key,'bal',lambda:_bal(Q,rail,iz0,iz1,bot,strips,ends,lod),lambda:_bal(Q[I],rail,iz0,iz1,bot,strips,ends,.1),at)
    J=np.linspace(0,len(P)-1,max(2,min(len(P),int(L/1.2)+1))).round().astype(int)   # what stops a visitor: short boxes that climb with the rail
    J=J if len(P)>3 else [0,len(P)-1]; R_=P if len(P)>3 else np.array([P[0],P[-1]])
    for i,j in zip(J,J[1:]): e=P[j]-P[i]; l=math.hypot(e[0],e[1]); z0=min(P[i][2],P[j][2]); SOLID.append((0,l,-.22,.22,-.4,rail+abs(e[2]),(P[i][0],P[i][1]+SY,z0,math.degrees(math.atan2(e[1],e[0])))))
def sqsweep(m,w,pr,sc=2.):   # a moulding taken round a square post: (outset, height) from below upwards; no face that something else would hide
    for i in range(4):
        F=[lambda u,o,v:(u,-w-o,v),lambda u,o,v:(w+o,u,v),lambda u,o,v:(-u,w+o,v),lambda u,o,v:(-w-o,-u,v)][i]
        for (a,za),(b,zb) in zip(pr,pr[1:]): quad(m,[F(-w-a,a,za),F(w+a,a,za),F(w+b,b,zb),F(-w-b,b,zb)],[((-w-a)/4,za/sc+a/sc),((w+a)/4,za/sc+a/sc),((w+b)/4,zb/sc+b/sc),((-w-b)/4,zb/sc+b/sc)])
def newel(h,w,carve,cap):   # the carved post of the old staircase, drawn anew from its visible faces only
    sqsweep('oak',w,[(.09,0),(.09,.42),(.05,.42),(.05,.50),(0,.50)]); t=h-.40 if cap else h
    if cap: sqsweep('oak',w,[(0,h-.40),(.03,h-.40),(.03,h-.34),(0,h-.34)]); sqsweep('oak',w,[(0,h-.16),(.06,h-.16),(.06,h-.08),(.11,h-.08),(.11,h),(-.09,h)])
    e=.09 if cap else 0.; quad('oak',[(-w+e,-w+e,h),(w-e,-w+e,h),(w-e,w-e,h),(-w+e,w-e,h)],[(0,0),(w/2,0),(w/2,w),(0,w)])
    b=w+.09; quad('oak',[(-b,-b,0),(-b,b,0),(b,b,0),(b,-b,0)],[(0,0),(0,b),(b/2,b),(b/2,0)])   # the posts of the landings hang free below
    for i in range(4):
        F=[lambda u,v,d:(u,-w-d,v),lambda u,v,d:(-u,w+d,v),lambda u,v,d:(w+d,u,v),lambda u,v,d:(-w-d,-u,v)][i]
        if cap: rect('oak',F,-w,w,h-.34,h-.16,turn=True)
        if not carve: rect('oak',F,-w,w,.50,t,turn=True); continue
        q=w-.09; a,b=.68,h-.55; wallr('oak',F,-w,w,.50,t,((-q,q,a-.08,b+.08),),turn=True); ring('oak',F,R(-q,q,a-.08,b+.08),[(0,0),(0,.03),(.04,.04),(.07,.0)]); wallr('oak',F,-q+.07,q-.07,a-.01,b+.01,((-q*.62,q*.62,a+.03,b-.03),),turn=True); rect('oak',F,-q*.62,q*.62,a+.03,b-.03,-.012,turn=True)
        H=BN['ornH'][0:1024,0:190] if i%2 else BN['ornH'][0:1024,200:440]; u=(0,190/2048,0,1) if i%2 else (200/2048,440/2048,0,1); relief('carve',F,(-q*.62,q*.62,a+.03,b-.03),H,.11,u,22)
SKIP=[None]
def pedestal(x,y,z0,z1,w=.36,carve=True,cap=True,pl=.0):
    if SKIP[0]==y: return
    h=round(z1-z0,3)
    def plain():
        sqsweep('oak',w,[(.08,0),(.08,.46),(0,.46)]); sqsweep('oak',w,[(0,.46),(0,h-.16)] if not cap else [(0,.46),(0,h-.16),(.10,h-.16),(.10,h)]); e=.10 if cap else 0.; quad('oak',[(-w-e,-w-e,h),(w+e,-w-e,h),(w+e,w+e,h),(-w-e,w+e,h)],[(0,0),(w/2,0),(w/2,w),(0,w)])
        b=w+.08; quad('oak',[(-b,-b,0),(-b,b,0),(b,b,0),(b,-b,0)],[(0,0),(0,b),(b/2,b),(b/2,0)])
        if carve: q=(w-.09)*.62; [add('carve',[(a*(w+.03) if c else u*a,(u*a if c else -a*(w+.03)),v) for u,v in((-q,.71),(q,.71),(q,h-.58),(-q,h-.58))],[(0,1,2,3)],[[(0,0),(190/2048,0),(190/2048,1),(0,1)]]) for a in(1,-1) for c in(0,1)]
    repeat(('p',h,w,carve,cap),'ped',lambda:newel(h,w,carve,cap),plain,(x,y+SY,z0,0.)); SOLID.append((-w-.08,w+.08,-w-.08,w+.08,0,h,(x,y+SY,z0,0.)))
# carved pieces after the photographs of Olympic's staircase (Rau, A Deck and Boat Deck): an urn of acanthus leaves with a pine cone on a foot of scrolls; Ionic capitals with corner volutes and a carved neck
def leaf(a,pr,ws,nc=6,back=True,th=.014):   # an acanthus leaf that follows the outline pr (distance from the axis, height) at the angle a; ws: half width along it
    pr=np.array(crom(pr,2)); n=len(pr); T=np.gradient(pr,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; w=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(ws)),ws); u=np.array([math.cos(a),math.sin(a)]); v=np.array([-u[1],u[0]])
    def G(k):
        o=[]
        for i in range(n):
            t=i/(n-1); r_=[]
            for s in np.linspace(-1,1,nc+1):
                e=w[i]*s*(1+.13*abs(s)**3*math.cos(9*pi*t)); d=-.30*w[i]*s*s+.018*math.cos(3*pi*s)*min(1,4*t)-k; q=pr[i]+N[i]*d; r_.append((*(u*q[0]+v*e),q[1]))
            o.append(r_)
        return o
    U=[[(i*.04,j*.04) for j in range(nc+1)] for i in range(n)]; grid('oak_d',G(0.),U,flip=True)
    if back: grid('oak_d',G(th),U)
def scroll(P,r,seg=5): tube('oak_d',P,r,seg)
def spiral(c,e1,e2,R0,R1,t0,turn,n):   # points of a volute round c in the plane e1, e2, from the angle t0
    c,e1,e2=(np.asarray(q,float) for q in(c,e1,e2)); return [c+(R0+(R1-R0)*k)*(math.cos(t0+turn*k)*e1+math.sin(t0+turn*k)*e2) for k in np.linspace(0,1,n)]
def urn(s=1.,lo=False):
    m='oak_d'; mark={k:len(a['v']) for k,a in ACC.items()}
    sq=lambda p:(lambda a:(abs(math.cos(a))**p+abs(math.sin(a))**p)**(-1./p)); P_=[6,6,5,4,3,2.6,8,8,4]
    sqsweep('oak',.35,[(.083,0),(.083,.035),(.045,.05),(.012,.085),(.012,.105)]); quad('oak',[(-.362,-.362,.105),(.362,-.362,.105),(.362,.362,.105),(-.362,.362,.105)],[(0,0),(.18,0),(.18,.36),(0,.36)])
    lathe(m,[(.31,.10),(.34,.13),(.33,.20),(.28,.28),(.21,.35),(.165,.41),(.145,.425),(.145,.50),(.12,.505)],(0,0,0),12 if lo else 28,mod=lambda a,k:sq(P_[k])(a))
    lathe(m,[(.12,.50),(.17,.515),(.205,.55),(.24,.62),(.25,.75),(.255,.90),(.275,1.02),(.30,1.09),(.285,1.115),(.20,1.115)],(0,0,0),10 if lo else 20)
    LO=[(.18,.55),(.25,.60),(.28,.70),(.29,.80),(.32,.88),(.375,.94),(.43,.955),(.475,.925),(.48,.86),(.445,.81)]; UP=[(.20,.56),(.262,.68),(.275,.82),(.285,.95),(.32,1.06),(.37,1.135),(.42,1.15),(.465,1.11),(.46,1.05)]
    for i in range(4):
        a=i*pi/2
        if lo: leaf(a,LO[::3],(.10,.15,.15,.08),2,False); leaf(a+pi/4,UP[::4],(.10,.15,.08),2,False); continue
        leaf(a,LO,(.10,.14,.17,.185,.19,.19,.185,.17,.15,.10),th=.024); leaf(a+pi/4,UP,(.10,.14,.17,.185,.19,.185,.175,.15,.10),th=.024); leaf(a+pi/4,[(.20,.43),(.27,.385),(.36,.33),(.435,.26),(.45,.17)],(.05,.075,.075,.06,.03),4,False)
        u=np.array([math.cos(a),math.sin(a),0]); v=np.array([-u[1],u[0],0]); z=np.array([0,0,1.])
        for q in(-1,1):
            S=spiral(u*.352+v*q*.232+z*.197,v*q,z,.108,.020,1.75,-3.1*pi,20); scroll(np.r_[np.array(crom([u*.185+v*q*.05+z*.415,u*.25+v*q*.115+z*.355,u*.315+v*q*.175+z*.318],2)),np.array(S)],.022)
            scroll(spiral(u*.158+v*q*.115+z*.463,v*q,z,.052,.012,1.6,-2.6*pi,11),.012,4); scroll([u*.20+v*q*.03+z*.40,u*.29+v*q*.055+z*.30,u*.35+v*q*.075+z*.215],.018,4)
        ball(m,u*.355+z*.172,.030,n=4,m=6); scroll([u*.20+z*.40,u*.30+z*.29,u*.352+z*.205],.018,4)
    if not lo: [ball(m,(.192*math.cos(a),.192*math.sin(a),.532),.019,n=3,m=5) for a in np.arange(18)*pi/9]
    Zc=[1.10,1.135,1.17,1.21,1.25,1.285,1.315,1.34,1.36]; Rc=[.205,.213,.209,.194,.170,.140,.104,.062,.0]
    if lo: lathe(m,list(zip(Rc[::2],Zc[::2])),(0,0,0),10)
    else:
        for j in range(1,8):
            for i in range(12):
                a=(i+.5*(j%2))*pi/6; p=lambda b,k,e=0.:((Rc[k]+e)*math.cos(b),(Rc[k]+e)*math.sin(b),Zc[k]); c=np.array(p(a,j,.034 if j<6 else .022))+(0,0,.012); add(m,[p(a-pi/12,j),p(a,j-1),p(a+pi/12,j),p(a,j+1),c],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0)]*3]*4)
    if abs(s-1)>1e-6:
        for k,a in ACC.items():
            if k[0]==GRP[0]: a['v']=a['v'][:mark.get(k,0)]+[np.asarray(v)*s for v in a['v'][mark.get(k,0):]]
def ribbon(P,v,w,t):   # a band of the width w along v and the thickness t that follows the points P
    P=np.asarray(P,float); v=np.asarray(v,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.cross(T,v); G=[[p+n*t+v*w,p+n*t-v*w,p-n*t-v*w,p-n*t+v*w,p+n*t+v*w] for p,n in zip(P,N)]; grid('oak_d',G,[[(i*.05,j*.1) for j in range(5)] for i in range(len(P))])
def ioncol(h,rad,lo=False):
    n=10 if lo else 28; c=h-.60; pr=[(rad*1.55,0),(rad*1.55,.10),(rad*1.45,.10),(rad*1.52,.15),(rad*1.45,.21),(rad*1.22,.23),(rad*1.18,.28),(rad*1.32,.32),(rad*1.28,.38),(rad*1.05,.40)] if not lo else [(rad*1.55,0),(rad*1.5,.2),(rad*1.2,.3),(rad*1.05,.40)]
    pr+=[(rad*(1-.16*(t**1.8)),.42+(c-.44)*t) for t in np.linspace(0,1,3 if lo else 8)]
    if not lo: pr+=[(rad*1.0,c),(rad*1.05,c+.018),(rad*1.0,c+.036),(rad*.90,c+.04),(rad*.95,c+.055),(rad*.90,c+.07),(rad*.83,c+.074)]
    pr+=[(rad*.85,h-.34),(rad*.95,h-.33),(rad*1.18,h-.285),(rad*1.32,h-.225),(rad*1.28,h-.17),(rad*1.0,h-.14)]; lathe('oak',pr,(0,0,0),n)
    q=rad*1.5; R_=[]; side=[(-q*.86,-q),(-q*.43,-q*.93),(0,-q*.90),(q*.43,-q*.93),(q*.86,-q)]
    for _ in range(4): R_+=side; side=[(-y,x) for x,y in side]
    for e,z0,z1 in((.92,h-.125,h-.055),(1.,h-.055,h)):
        A=[(x*e,y*e,z0) for x,y in R_]; B=[(x*e,y*e,z1) for x,y in R_]; m=len(A); add('oak',A+B,[(i,(i+1)%m,m+(i+1)%m,m+i) for i in range(m)]+[tuple(range(m))[::-1]],[[(i*.05,0),(i*.05+.05,0),(i*.05+.05,.05),(i*.05,.05)] for i in range(m)]+[[(p[0]/2,p[1]/2) for p in A][::-1]])
    if not lo:   # the carved neck, the eggs between the volutes
        G=[[((rad*.875)*math.cos(a),(rad*.875)*math.sin(a),z) for z in(h-.522,h-.345)] for a in np.linspace(0,2*pi,17)]; grid('carve',G,[[((460+1588*(i/16*.34+.03))/2048,t) for t in(1-742/1024,1-676/1024)] for i in range(17)])
        for a in np.arange(16)*pi/8:
            if min((a-pi/4)%(pi/2),(pi/4-a)%(pi/2))>.2: ball('oak_d',(rad*1.27*math.cos(a),rad*1.27*math.sin(a),h-.235),(.030,.030,.042),n=3,m=5)
    for i in range(4):
        a=i*pi/2+pi/4; u=np.array([math.cos(a),math.sin(a),0]); v=np.array([-u[1],u[0],0]); z=np.array([0,0,1.]); C=u*rad*1.66+z*(h-.268)
        if lo: ball('oak_d',C,(.115,.115,.125),n=3,m=6); continue
        ribbon([u*rad*.95+z*(h-.165),u*rad*1.3+z*(h-.145)]+spiral(C,u,z,.128,.026,1.75,-3.0*pi,22),v,.046,.012); [ball('oak_d',C+v*q_*.040,.030,n=3,m=6) for q_ in(-1,1)]
        b=i*pi/2; ball('oak_d',(rad*1.38*math.cos(b),rad*1.38*math.sin(b),h-.075),.05,n=4,m=6)
def ironslim(F,L,H,lod=1.):   # the narrow panel between newel and columns (Rau, A Deck): two bars with a ring between them, a rosette above and below
    q=6 if lod>=.3 else 3; X=(L*.33,L*.67); T=lambda P,r=.017:tube('iron',[F(u,v,0) for u,v in P],r,q)
    for u in X: T([(u,.02),(u,H-.02)])
    for v in(.10,.27,H-.27,H-.10): T([(.0,v),(L,v)],.014)
    for u in(.055,L-.055): T([(u,.10),(u,.27)],.014); T([(u,H-.27),(u,H-.10)],.014)
    n=16 if lod>=.3 else 8; tube('iron',[F(L/2+.055*math.cos(a),H/2+.055*math.sin(a),0) for a in np.linspace(0,2*pi,n+1)],.012,q-1,cap=False)
    for v in(.185,H-.185):
        for sd in(1,-1): add('gilt',[F(L/2,v,sd*.045)]+[F(L/2+(.072 if i%2 else .048)*math.cos(i*pi/8),v+(.072 if i%2 else .048)*math.sin(i*pi/8),sd*.014) for i in range(16)],[((0,1+i,1+(i+1)%16) if sd>0 else (0,1+(i+1)%16,1+i)) for i in range(16)],[[(.3,.6)]*3]*16)
def finial(x,y,z,s=1.12): repeat(('f',s),'fin',lambda:urn(s/1.12),lambda:urn(s/1.12,True),(x,y+SY,z,0.))
def column(x,y,z0,z1,rad=.27):
    if SKIP[0]==y: return
    h=round(z1-z0,3); repeat(('c',h,rad),'col',lambda:ioncol(h,rad),lambda:ioncol(h,rad,True),(x,y+SY,z0,0.)); SOLID.append((-rad,rad,-rad,rad,0,h,(x,y+SY,z0,0.)))
BN.update(balus=balus,pedestal=pedestal,finial=finial,column=column); DB,D=9.,9.5
GRP[0]='st'
BN['stairs'](0,r,lod=.8); NL[0]=11; BN['stairs'](-DB,.5,lod=.5); BN['stairs'](-2*DB,.5,lod=.5); NL[0]=12                       # A to Boat Deck in most detail, the two flights below it a little simpler
for (g_,m_),a_ in list(ACC.items()):
    if g_!='st' or m_!='oak': continue
    V_=np.concatenate(a_['v'])
    for i_,f_ in enumerate(a_['f']):
        if len(f_)!=4: continue
        p_=V_[list(f_)]; w_=np.ptp(p_,axis=0)
        if w_[0]<.02 and .3<w_[2]<.75 and w_[1]>4. and 4.4<abs(p_[0][0])<10.3:
            KEEP.add(a_['c'][i_])
            if np.cross(p_[1]-p_[0],p_[2]-p_[0])[0]*p_[0][0]>0: a_['f'][i_]=f_[::-1]; a_['uv'][i_]=a_['uv'][i_][::-1]
BN['painting'](-DB+6.); GRP[0]='st2'; BN['painting'](-2*DB+6.); rename('st2','st',paint='paint2'); GRP[0]='st'
for z,q in((0,1.),(-DB,.75),(-2*DB,.75)): LOD[0]=1.; SKIP[0]=-20.9 if z==0 else None; BN['lowerwell'](z,8.38,q); LOD[0]=None; SKIP[0]=None   # no column under the after corners of the well on A Deck: Rau's photograph shows the place empty, the painted picture in The Shipbuilder has one there
# the top of the flight that comes up from the reception room: it ends in the C Deck hall
u=seven(src[src.index('        # upper flights'):src.index('    # centre rail')]); exec('for sd in(-1,1):\n'+u,dict(BN,zl=-18-6*10.5/18,rr=10.5/18,lod=.5)); q=-18-6*10.5/18; quad('tread',[(-4.5,-5.9,q),(4.5,-5.9,q),(4.5,0,q),(-4.5,0,q)],[(-1,-1.5),(1,-1.5),(1,0),(-1,0)])
# the wall with the clock, from C Deck to the Boat Deck ceiling
c_=cut_('# --- clock bulkhead','# --- stairs: A Deck'); a,b="flat('oak',wallF,-10.55,10.55,-18,CB-0.)","clockH,.42,(0,1,0,1),4,base=.0)"; assert a in c_ and b in c_; rect('oakw',WY(0.,-1),-10.55,10.55,-18.,18.95,turn=True); exec(c_.replace(a,"None").replace(b,"clockH,.42,(0,1,0,1),5,base=.0)"),BN)
for f in(-3.,-12.):   # under the upper flights the panels follow the rake, top and bottom (Rau's photograph of A Deck, starboard)
    lo=lambda x:f+(abs(x)-4.5)/1.1*.5+.5; hi=lambda x:min(f+9+.13+(abs(x)-4.5)/1.1*(r if f>-4 else .5)-.45,99)
    for s in(-1,1):
        for x0,x1 in((5.55,7.85),(8.60,9.35)): P=[(s*x0,lo(x0)+3.1),(s*x1,lo(x1)+3.1),(s*x1,hi(x1)),(s*x0,hi(x0))]; ring('oak',BN['wallF'],P if s>0 else P[::-1],BN['RAISE'])
        for x0,x1 in((5.55,7.85),(8.60,9.35)): P=[(s*x0,lo(x0)+.6),(s*x1,lo(x1)+.6),(s*x1,lo(x1)+2.2),(s*x0,lo(x0)+2.2)]; ring('oak',BN['wallF'],P if s>0 else P[::-1],BN['RAISE'])
        G=[[BN['wallF'](s*x,lo(x)+2.5+a,d) for a,d in DADO] for x in(4.45,10.5)]; grid('oak',G,[[(i*1.8,j*.03) for j in range(len(DADO))] for i in range(2)])
# the edge of the well in the Boat Deck floor, its carved band, balustrade, posts and columns
ARC=(-13.96,8.99); YC=-17.75   # the after end of the well is a circle: middle on the centre line at y -14, radius 9 ft; its corners at y -17.75 (measured in both of Rau's photographs; the plan of December 1911 has the same form)
BN['curve']=[(ARC[1]*math.cos(t),ARC[0]-SY+ARC[1]*math.sin(t)) for t in np.linspace(-pi-math.asin((YC-ARC[0])/ARC[1]),math.asin((YC-ARC[0])/ARC[1]),29)]
def wellbeam(edge):   # the beam round the well: a panelled underside .85 ft wide, a carved frieze to the hall, and to the well a hollow carved frieze below stepped mouldings (Rau, A Deck)
    So=[(.14,8.45),(.52,8.45),(.55,8.43),(.57,8.395),(.64,8.395),(.67,8.425),(.71,8.44),(.75,8.41),(.82,8.41),(.86,8.43),(.86,8.475),(.83,8.495),(.805,8.50),(.805,8.795),(.83,8.80),(.835,8.83),(.87,8.86),(.905,8.90),(.92,8.96),(.92,9.0)]
    In=[(-.15,9.17),(-.36,9.165),(-.36,9.10),(-.335,9.06),(-.335,9.015),(-.305,9.01),(-.305,8.975),(-.28,8.97),(-.28,8.945),(-.265,8.935),(-.27,8.915),(-.25,8.895),(-.235,8.89),(-.16,8.79),(-.105,8.68),(-.07,8.575),(-.085,8.555),(-.10,8.53),(-.10,8.50),(-.065,8.48),(-.05,8.455),(-.05,8.425),(.01,8.425),(.03,8.395),(.08,8.395),(.10,8.43)]
    sweep('oak',[(x,y,0.) for x,y,_ in edge],So+In+[So[0]]); [sweep('oak',P,[(0.,8.45)]+So+[(0.,9.0),(0.,8.45)]) for P in([(-10,0,0),(-10,-5.9,0)],[(10,-5.9,0),(10,0,0)])]   # beside the side flights it runs on to the clock wall
    for E,bands in((edge,((.813,8.51,.813,8.785),(-.078,8.585,-.113,8.68),(-.113,8.68,-.168,8.79),(-.168,8.79,-.240,8.885))),([(-10,0,0),(-10,-5.9,0)],((.813,8.51,.813,8.785),)),([(10,-5.9,0),(10,0,0)],((.813,8.51,.813,8.785),))):
        E3=np.array(E,float); Lc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(E3,axis=0),axis=1))]; Fe,Le,_=BN['pathF'](E3); us=sorted({round(float(v),4) for v in Lc}|{round(float(v),4) for v in np.arange(0,Le,8.)}); us=[u for k,u in enumerate(us) if k==0 or u-us[k-1]>.02]; acc=0.
        for d0,z0,d1,z1 in bands:
            if d0>0: t0,t1=0.,1.; acc=0.
            else: w=math.hypot(d1-d0,z1-z0)/.348; t0=acc; acc=t1=min(1.,acc+w)
            V=lambda t:1-(742-66*t)/1024
            for u0,u1 in zip(us[:-1],us[1:]):
                k=math.floor((u0+1e-3)/8.)*8.; a,b=max((u0-k)/8.,0),min(1,(u1-k)/8.); T4=[((460+1588*a)/2048,V(t0)),((460+1588*b)/2048,V(t0)),((460+1588*b)/2048,V(t1)),((460+1588*a)/2048,V(t1))]; o=1 if d0>0 else -1
                quad('carve',[Fe(u0,z0,d0),Fe(u1,z0,d0),Fe(u1,z1,d1),Fe(u0,z1,d1)][::o],T4[::o])
def pend(x,y,w): box('oak',x-w,x+w,y-w,y+w,9.16,9.5,skip='+z',grain='z')   # what hangs below a post into the well
BN.update(WELL=wellbeam,pend=pend)
w_=cut_('# --- Boat Deck well','# --- floors and ceilings'); i_=w_.index("sweep('oak',[(x,y,8.38)"); w_=w_[:i_]+'WELL(edge)\n'+w_[w_.index('bk=dict('):]
for a_,b_ in(('finial(p[0],p[1],D+3.54)','(finial(p[0],p[1],D+3.54) if abs(p[0])>8 else column(p[0],p[1],D+3.54,18.15,.27)); pend(p[0],p[1],.33)'),('s*8.5,-20.9','s*8.15,-20.9'),('cl[-1]*.31,cl[-1]*.69','cl[-1]*.37,cl[-1]*.63'),('pedestal(s*10,y,D-.46,D+3.54,.38)','pend(s*10,y,.385); pedestal(s*10,y,D,D+3.54,.38)'),('pedestal(p[0],p[1],D-.46,D+3.54,.33)','pedestal(p[0],p[1],D,D+3.54,.33)'),('D-.72+.20','D-.28+.20')): assert w_.count(a_)==1,a_; w_=w_.replace(a_,b_)
assert w_.count('-20.9')>5 and w_.count('-13.77')>3; w_=w_.replace('-20.9',f'{YC-SY:.2f}').replace('-13.77','-13.35')   # places of the posts on the Boat Deck, from Rau's photograph taken there
LOD[0]=.75; exec(w_,BN); [box('oak',s*9.64,s*10.02,-5.92,-5.4,8.43,9.17,grain='z') for s in(-1,1)]   # closes the after beam where the side flight's string meets it   # the two posts of the aft curve carry columns under the ring of the dome (Rau's photograph of the Boat Deck); LOD[0]=None
d_=cut_('# ceiling round the dome opening','# --- B Deck, and the part'); L_=d_.split('\n'); i_=[i for i,l in enumerate(L_) if l.startswith("grid('white',[[ell(0,t,CB)")][0]; j_=[i for i,l in enumerate(L_) if l.startswith("rg('oak'")][0]; k_=[i for i,l in enumerate(L_) if l.startswith('nf=9')][0]
L_[i_]="cor=lambda t:(lambda c,s:(lambda q:(DC[0]+c*q,DC[1]+s*q))(min(9.75/max(abs(c),1e-9),(13.8 if s>0 else 17.6)/max(abs(s),1e-9))))(math.cos(t),math.sin(t)); t2=sorted([float(t) for t in ts]+[math.atan2(y/EB,x/EA)%(2*math.pi) for x in(-9.75,9.75) for y in(13.8,-17.6)]); P2=[[ell(0,t,CB),(*cor(math.atan2(EB*math.sin(t),EA*math.cos(t))),CB)] for t in t2]; grid('cwhite',P2,[[(p[0]/4,p[1]/4) for p in q] for q in P2],flip=True)"
L_[j_]="rg('oak',[(.40,0),(.40,-.07),(.33,-.11),(.33,-.37),(.40,-.41),(.40,-.46),(.27,-.49),(.25,-.55),(-.08,-.55),(-.10,-.46),(-.17,-.41),(-.17,-.05),(-.24,-.02),(-.28,.05)])"
L_[k_:k_+4]=["for i in range(len(ts)-1):","    a=(i%11)/11; b=a+1/11; T4=[((460+1588*a)/2048,1-742/1024),((460+1588*b)/2048,1-742/1024),((460+1588*b)/2048,1-676/1024),((460+1588*a)/2048,1-676/1024)]","    quad('carve',[ell(.345,ts[i],CB-.36),ell(.345,ts[i+1],CB-.36),ell(.345,ts[i+1],CB-.12),ell(.345,ts[i],CB-.12)],T4); quad('carve',[ell(-.185,ts[i],CB-.40),ell(-.185,ts[i+1],CB-.40),ell(-.185,ts[i+1],CB-.06),ell(-.185,ts[i],CB-.06)][::-1],T4[::-1])"]
w_=[i for i,l in enumerate(L_) if l.startswith("rg('white'")][0]; L_[w_]="rg('white',[(-.28,.05),(-.34,.08),(-.42,.10),(-.44,.16),(-.50,.18),(-.52,.25),(-.56,.27),(-.56,.69),(-.80,.71),(-.92,.74),(-.96,.82),(-1.04,.86),(-1.06,.96),(-1.10,1.03)])"
w_=[i for i,l in enumerate(L_) if l.startswith('rr=np.linspace')][0]; L_[w_]="rr=np.linspace(0,1,17)**1.25*np.pi/2; tf=np.linspace(0,2*np.pi,2001); ar=np.r_[0,np.cumsum(np.hypot(np.diff((EA-1.10)*np.cos(tf)),np.diff((EB-1.10)*np.sin(tf))))]; al=np.interp(ts,tf,ar/ar[-1])*2*np.pi; pf=np.linspace(0,np.pi/2,2001); ms=np.r_[0,np.cumsum(np.hypot(10*np.sin(pf[1:]),4*np.cos(pf[1:]))*np.diff(pf))]; rh=1-np.interp(rr,pf,ms/ms[-1]); grid('dome',[[(DC[0]+(EA-1.10)*math.cos(p)*math.cos(t),DC[1]+(EB-1.10)*math.cos(p)*math.sin(t),CB+1.03+4*math.sin(p)) for p in rr] for t in ts],[[(.5+.498*q*math.cos(a),.5+.498*q*math.sin(a)) for q in rh] for a in al])"   # the glass: ribs at equal steps round the rim, a flat vault 4 ft high (both of the old photographs)
d_='\n'.join(L_).replace('k0,k1,z0,z1=-1.0,-1.2,.66,.92','k0,k1,z0,z1=-.56,-.75,.30,.66'); assert 'k0,k1,z0,z1=-.56' in d_ and 'DC=(0,-11.6); EA,EB=9.7,11.45' in d_; exec(d_.replace('DC=(0,-11.6); EA,EB=9.7,11.45','DC=(0,-13.8); EA,EB=9.7,12.5'),dict(BN,fl=None))   # the ring of the dome lies over the rail below it, 2.2 ft further aft than first drawn
rename('st','main',SY); GRP[0]='main'
def soffit(z,rr):   # the underside of the side flights: pale plaster in moulded frames, as Rau's photograph of A Deck shows it
    for s in(-1,1):
        a,b=np.array((4.62,z+13*rr-.75)),np.array((10.12,z+18.12*rr-.75)); L=float(np.linalg.norm(b-a)); t=(b-a)/L; F=lambda u,v,d:(s*(a[0]+t[0]*u+t[1]*d),-2.5+v,a[1]+t[1]*u-t[0]*d); rect('cwhite',F,0,L,.22,5.86,.012); rect('soak',F,.22,L,-.225,.225,.008)
        zc={0.:8.95,-9.:-.6,-18.:-9.6}[z]; zl=lambda x:a[1]+(x-4.62)*(b[1]-a[1])/5.5; pr=[(9.96,zl(9.96)+.01),(9.97,zl(9.97)-.05),(10.05,zl(10.05)-.09),(10.16,zc-.09),(10.25,zc-.05),(10.27,zc+.01)]; grid('wmould',[[(s*x,y,v) for x,v in pr] for y in(-2.72,3.38)],[[(0,0)]*len(pr)]*2)
        for u0,u1 in((.30,L/2-.12),(L/2+.12,L-.30)): ring('wmould',F,R(u0,u1,.42,5.5),[(0,.01),(0,.07),(.05,.10),(.13,.05),(.19,.012)])
    zb=z+12*rr-.75; G=lambda u,v,d:(u,v,zb-d); rect('cwhite',G,-4.5,4.5,-2.46,SY,.012)   # and of the half landing, with its cheeks
    for q in([(0,.01),(0,.07),(.05,.10),(.13,.05),(.19,.012)],): ring('wmould',G,R(-4.12,4.12,-2.08,3.02),q); ring('wmould',G,R(-3.62,3.62,-1.58,2.52),[(0,.012),(0,.04),(.05,.06),(.10,.04),(.10,.012)])
    for s in(-1,1): quad('cwhite',[(s*4.5,-2.46,zb-.012),(s*4.5,SY,zb-.012),(s*4.62,SY,z+13*rr-.75),(s*4.62,-2.46,z+13*rr-.75)],[(0,0),(1.5,0),(1.5,.15),(0,.15)])
soffit(0.,r); soffit(-9.,.5); soffit(-18.,.5)
# ---------------- walls. A face runs from p to q with the hall on its left; places along it are given in ship feet
RB=[(0,0),(0,.07),(.05,.09),(.13,.035),(.19,0)]; CAS=[(0,0),(0,.14),(.08,.18),(.25,.16),(.33,.08),(.35,.0)]; BEAD=[(0,0),(0,.045),(.05,.075),(.10,.045),(.10,0)]
def FW(p,q,d0=0.):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); F=lambda u,v,d:(p[0]+t[0]*u+n[0]*(d+d0),p[1]+t[1]*u+n[1]*(d+d0),v); ax=0 if abs(t[0])>abs(t[1]) else 1; return F,L,(lambda c:(c-p[ax])/t[ax])
def raised(F,a,b,c,e,m='soak'): ring(m,F,R(a,b,c,e),RB)
def casing(F,a,b,z,h,w=.35,m='soak'): ring(m,F,R(a-w,b+w,z-.50,z+h+w),[(i*w/.35,d) for i,d in CAS])
def lining(F,a,b,z,h,dep,m='soak',sill='tread'): jamb(m,F,a,b,z,z+h,0,-dep); quad(sill,[F(a,z+.004,.0),F(b,z+.004,.0),F(b,z+.004,-dep),F(a,z+.004,-dep)],[(0,0),((b-a)/3,0),((b-a)/3,dep/3),(0,dep/3)])
class O: pass
def op(k,c,w,h=6.5,sill=0.,dep=.4,**x): o=O(); o.k,o.c,o.w,o.h,o.sill,o.dep=k,c,w,h,sill,dep; o.__dict__.update(x); return o   # k: 'door' (an opening down to the floor), 'win' (arched, h = height of its spring), 'pane' (square window), 'free' (leave the wall plain)
def arnd(F,P,*q):   # the wall round an arched opening, with the grain upright like the rest
    k=('main','oakw') if GRP[0]=='main' else (GRP[0],'oakw'); a=ACC[k]; n=len(a['uv']); c0=CID[0]; around('oakw',F,P,*q); a['uv'][n:]=[[(b/2,a_*2) for a_,b in f] for f in a['uv'][n:]]
    V=np.concatenate(a['v']); up=np.asarray(F(0,0,1.),float)-np.asarray(F(0,0,0.),float)   # small pieces that hardly a ray finds: turn them to the hall here, no voting
    for i in range(n,len(a['f'])):
        x=V[list(a['f'][i])]
        if np.dot(np.cross(x[1]-x[0],x[2]-x[0]),up)<0: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
    KEEP.update(range(c0,CID[0]))
def face(p,q,deck,ops=(),bays=None,d0=0.,bay=4.0,top=True,z1=None,fr=True):
    """one oak face: base, dado, raised panels, fluted pilasters between them, cornice with its carved band"""
    z0,zc=DK[deck]; z1=z1 or zc; F,L,U=FW(p,q,d0); H=[]; cut=[]
    for o in ops:
        u=U(o.c); a,b=u-o.w/2,u+o.w/2; o.a,o.b,o.F=a,b,F
        if o.k=='win': m=.24; t=z0+o.h+o.w/2+m; arnd(F,arch(u,z0+o.sill,o.w/2,o.h-o.sill,12),a-m,b+m,z0+o.sill,t,0); H.append((a-m,b+m,z0+o.sill,t)); cut.append((a-.34,b+.34,'w',o))
        elif o.k=='pane': H.append((a,b,z0+o.sill,z0+o.h)); cut.append((a-.22,b+.22,'w',o))
        elif o.k=='door': H.append((a,b,z0,z0+o.h)); cut.append((a-.38,b+.38,'d',o)); casing(F,a,b,z0,o.h); lining(F,a,b,z0,o.h,o.dep)
        elif o.k=='counter': H.append((a,b,z0,z1)); cut.append((a,b,'d',o))
        else: cut.append((a,b,'f',o))
    wallr('oakw',F,0,L,z0,z1,H,turn=True); cut.sort(key=lambda c:c[0]); e=0.; J=[]   # the free stretches
    for c in cut+[(L,L,'e',None)]:
        if c[0]-e>.05: J.append((e,c[0],e>0,c[0]<L-1e-3))
        e=max(e,c[1])
    y0,y1=z0+3.05,z1-1.2; low=lambda a,b:raised(F,a,b,z0+.85,z0+2.55); lo,run=0.,[]
    for c in cut:   # base and dado run on under the windows and stop at the doors
        if c[2]=='d': run.append((lo,c[0]+.03)); lo=c[1]-.03
        if c[2]=='w' and c[3].w>1.: low(c[3].a+.08,c[3].b-.08)
    for a,b in run+[(lo,L)]:
        if b-a>.05: BN['hsweep']('soak',F,a,b,z0,BASE); BN['hsweep']('soak',F,a,b,z0+2.7,DADO)
    if bays is None:
        bays=[]
        for a,b,l,r_ in J:
            w=b-a
            if w<.66: continue
            if w<1.35: bays.append(('f',(a+b)/2)); continue
            n=max(1,round(w/bay)); ma,mb=(.14 if l else .34),(.14 if r_ else .34); w/=n
            for i in range(n):
                if i: bays.append(('f',a+i*w))
                bays.append(('p',a+i*w+(.50 if i else ma),a+(i+1)*w-(.50 if i<n-1 else mb)))
    else: bays=[(k,*sorted(U(c) for c in v)) for k,*v in bays]
    for k,*v in bays:
        if k=='p': low(*v); raised(F,*v,y0,y1)
        elif k=='u': raised(F,*v,y0,y1)
        else: onF('pil_'+('BOAT' if deck=='BOAT' else 'A' if deck=='A' else 'B'),F,v[0],z0)
    if fr: BN['friezeband'](lambda u,v,d:F(u,v,d),.17,L-.17,z1-.64)
    return F,L,U
def onF(name,F,u,z,d=0.,turn=0.):
    o=np.array(F(u,z,0.),float); n=np.array(F(u,z,1.),float)-o; q=o+n*d; put(name,q[0],q[1],q[2],math.degrees(math.atan2(-n[0],n[1]))+turn)
def cornice(P,z1,closed=True): P=[(x,y,z1-.86) for x,y in P]; sweep('soak',P[::-1],[(d,v) for v,d in CORN][::-1],closed=closed,caps=False)
def leaf(name,F,a,b,z,d=-.20,inward=True):   # hung at u=a, shut against u=b
    P,Q=np.array(F(a,z,d),float),np.array(F(b,z,d),float); N=np.array(F(a,z,d+1.),float)-P; t=Q-P; w=float(np.linalg.norm(t)); s=1 if t[0]*N[1]-t[1]*N[0]>0 else -1; piece_(name); swing(name,P[0],P[1],P[2],math.degrees(math.atan2(t[1],t[0])),w,s if inward else -s)
def pair(name,o,z,d=-.20,inward=True): m=(o.a+o.b)/2; leaf(name,o.F,o.a,m,z,d,inward); leaf(name,o.F,o.b,m,z,d,inward)
def piece_(name):   # draw a leaf once, without placing it
    from furn import _made,_build
    if name not in _made: _build(name,name,False)
def post(x,y,z0,z1,w=.20):   # an oak post that wraps an outer corner and takes the ends of the mouldings
    for i in range(4):
        F=[lambda u,o,v:(x+u,y-w-o,v),lambda u,o,v:(x+w+o,y+u,v),lambda u,o,v:(x-u,y+w+o,v),lambda u,o,v:(x-w-o,y-u,v)][i]
        for a,b in((z0+.52,z1-.52),(z1-.45,z1-.13)): KEEP.add(CID[0]); quad('soak',[F(-w,0,a),F(w,0,a),F(w,0,b),F(-w,0,b)],[(a/4,-w/2),(a/4,w/2),(b/4,w/2),(b/4,-w/2)])
        for pr in([(.06,z0),(.06,z0+.52),(0,z0+.52)],[(0,z1-.52),(.03,z1-.52),(.03,z1-.45),(0,z1-.45)],[(0,z1-.13),(.05,z1-.13),(.05,z1)]):
            for (e,a),(g,b) in zip(pr,pr[1:]): quad('soak',[F(-w-e,e,a),F(w+e,e,a),F(w+g,g,b),F(-w-g,g,b)],[(a/4,-w/2),(a/4,w/2),((b+abs(g-e))/4,w/2),((b+abs(g-e))/4,-w/2)])
# ---------------- pieces that belong to the walls
def flute(h,w=.54,d=.14,n=5):
    F=lambda u,v,q:(u,q,v); m=.05; p=(w-2*m)/n; U=[-w/2,-w/2+m]; Q=[d,d]
    for i in range(n):
        u=-w/2+m+i*p
        for t in(.12,.27,.5,.73,.88): U.append(u+p*t); Q.append(d-.030*math.sin(pi*(t-.12)/.76))
        U.append(u+p); Q.append(d)
    U.append(w/2); Q.append(d); a,b=.62,h-.66; grid('sflute',[[F(u,v,q) for v in(a,b)] for u,q in zip(U,Q)],[[(v/4,u/2) for v in(a,b)] for u in U])
    for s in(-1,1): quad('soak',[F(s*w/2,a,0),F(s*w/2,b,0),F(s*w/2,b,d),F(s*w/2,a,d)],[(a/4,0),(b/4,0),(b/4,d/2),(a/4,d/2)])
    bx=lambda e,q,v0,v1:box('soak',-w/2-e,w/2+e,0,d+q,v0,v1,grain='z' if v1-v0>.2 else 'x',skip='-y'); bx(.07,.06,0,.50); bx(.04,.035,.50,.58); bx(.02,.015,.58,.62); bx(.03,.03,h-.66,h-.60); bx(0,.0,h-.60,h-.30); bx(.03,.03,h-.30,h-.24); bx(.06,.06,h-.24,h-.13); bx(.10,.10,h-.13,h)
def flutefar(h,w=.54,d=.14): box('soak',-w/2,w/2,0,d,0,h,grain='z',skip='-y,-z,+z'); box('soak',-w/2-.07,w/2+.07,0,d+.06,0,.55,grain='z',skip='-y,-z'); box('soak',-w/2-.08,w/2+.08,0,d+.08,h-.24,h,grain='x',skip='-y')
for k,h in(('BOAT',9.45-.86),('A',8.95-.86),('B',8.4-.86)): piece('pil_'+k,.7,.25,h,body=(),src='Rau, A Deck and Boat Deck, 1911; fluted pilasters in the 1911 text')(lambda h=h:flute(h)); far('pil_'+k)(lambda h=h:flutefar(h))
def window(w,sill,spr,lo=False):   # arched window with its casing, deep reveal and oak glazing bars, as on Olympic: two uprights, four cross bars, a half ring and three rays
    F=lambda u,v,d:(u,d,v); hw=w/2; P=arch(0,sill,hw,spr-sill,8 if lo else 16); g=-.42
    ring('soak',F,P,[(-.32,0),(-.32,.08),(-.26,.13),(-.10,.10),(-.04,.13),(0,.11),(0,-.46)] if not lo else [(-.32,.0),(-.30,.11),(0,.11),(0,-.46)]); add('dayg',[F(*p,-.45) for p in P],[tuple(range(len(P)))],[[(p[0]/4,p[1]/4) for p in P]])
    box('soak',-hw-.40,hw+.40,0,.22,sill-.13,sill,grain='x',skip='-y'); box('soak',-hw-.34,hw+.34,0,.14,sill-.30,sill-.13,grain='x',skip='-y')
    b=lambda p,q,t=.030:tube('soak',[F(*p,g),F(*q,g)],t,3 if lo else 4,cap=False)
    for s in(-.33,.33): b((s*hw,sill),(s*hw,spr+hw*.30))
    for k in range(1,5): b((-hw,sill+(spr-sill)*k/4),(hw,sill+(spr-sill)*k/4),.030 if k<4 else .04)
    rr=hw*.45; tube('soak',[F(rr*math.cos(t),spr+rr*math.sin(t),g) for t in np.linspace(0,pi,6 if lo else 13)],.030,3 if lo else 4,cap=False)
    for t in(pi/4,pi/2,3*pi/4): b((rr*math.cos(t),spr+rr*math.sin(t)),(hw*math.cos(t),spr+hw*math.sin(t)))
for n,w,s,h in(('win_b',2.45,3.3,6.9),('win_a',2.45,3.3,6.15),('win_v',2.0,3.3,6.15)): piece(n,w,.5,8,body=(),src='Olympic windows (Rau); places from the plan of December 1911')(lambda w=w,s=s,h=h:window(w,s,h)); far(n)(lambda w=w,s=s,h=h:window(w,s,h,True))
def square(w,sill,head,lo=False):   # the wide window between the two doors to a gangway lobby on B Deck
    F=lambda u,v,d:(u,d,v); hw=w/2; ring('soak',F,R(-hw,hw,sill,head),[(-.24,0),(-.24,.08),(-.18,.12),(-.04,.10),(0,.08),(0,-.30)]); rect('dimg',F,-hw,hw,sill,head,-.26); [tube('soak',[F(a,b,-.2),F(c,d,-.2)],.032,4,cap=False) for a,b,c,d in[(x,sill,x,head) for x in(-hw+.45,hw-.45)]+[(-hw,y,hw,y) for y in(sill+.45,head-.45)]]
piece('win_l',3.,.4,7,body=())(lambda:square(3.0,3.2,6.6)); far('win_l')(lambda:square(3.0,3.2,6.6,True))
# door leaves: hinge on the z axis, the leaf along +x
def slabdoor(w,h,holes=(),m='soak',T=.085):
    for s in(1,-1): F=lambda u,v,d,s=s:(u,s*(T+d),v); wallr(m,F,0,w,0,h,holes); [jamb(m,F,*o,0,-T) for o in holes]
    [quad(m,[(x,-T,0),(x,T,0),(x,T,h),(x,-T,h)],[(0,0),(.05,0),(.05,h/4),(0,h/4)]) for x in(0,w)]; quad(m,[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)],[(0,0),(.5,0),(.5,.1),(0,.1)])
def both(T,f): [f(lambda u,v,d,s=s:(u,s*(T+d),v)) for s in(1,-1)]
def knob(w,z=3.05,T=.085):
    for s in(1,-1): lathe_(w-.17,z,s,T)
def lathe_(x,z,s,T):   # door knob on its rose, turned out of the leaf
    prof=[(.10,0),(.10,.02),(.035,.03),(.035,.12),(.075,.15),(.085,.20),(.06,.25),(0,.26)]; t=np.linspace(0,2*pi,11); grid('sbrass',[[(x+math.cos(a)*q,s*(T+d),z+math.sin(a)*q) for q,d in prof] for a in t],[[(0,0)]*len(prof)]*11)
def door_plain(w,h,n=3):
    slabdoor(w,h); z=[.35,2.35,2.75,h-.35] if n==2 else [.35,1.9,2.2,4.6,4.9,h-.30]; both(.085,lambda F:[raised(F,.28,w-.28,a,b) for a,b in zip(z[::2],z[1::2])]); knob(w)
def door_round(w,h,rr=.70,zc=5.0):   # A Deck, to the promenade: a round light in the upper panel (Fig. 73)
    c=w/2; O_=(c-rr,c+rr,zc-rr,zc+rr); slabdoor(w,h,(O_,)); C=[(c+rr*math.cos(t),zc+rr*math.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]]
    for s in(1,-1):
        F=lambda u,v,d,s=s:(u,s*(.085+d),v)
        for i in range(24): p,q=C[i],C[(i+1)%24]; k=lambda t:(c+rr*max(-1,min(1,1.45*math.cos(t))),zc+rr*max(-1,min(1,1.45*math.sin(t)))); a,b=k(i*pi/12),k((i+1)*pi/12); quad('soak',[F(*p,0),F(*a,0),F(*b,0),F(*q,0)],[(p[1]/4,p[0]/2),(a[1]/4,a[0]/2),(b[1]/4,b[0]/2),(q[1]/4,q[0]/2)])
        ring('soak',F,C,[(-.14,0),(-.14,.05),(-.07,.08),(0,.05),(0,-.08)])
    add('dayg',[(x,0,z) for x,z in C],[tuple(range(24))],[[(0,0)]*24]); both(.085,lambda F:[raised(F,.28,w-.28,a,b) for a,b in((.35,2.45),(2.85,h-.35))]); knob(w)
def door_glass(w,h,sill=2.75,g='pane'):   # vestibules and gangway lobbies: a bevelled pane over a panel
    o=(.30,w-.30,sill,h-.40); slabdoor(w,h,(o,)); rect(g,lambda u,v,d:(u,d,v),*o); both(.085,lambda F:(ring('soak',F,R(*o),[(-.10,0),(-.10,.035),(-.04,.05),(.0,.02),(0,-.05)]),raised(F,.28,w-.28,.35,2.35))); knob(w)
    for a,b,c,e in((o[0]+.30,o[2],o[0]+.30,o[3]),(o[1]-.30,o[2],o[1]-.30,o[3]),(o[0],o[2]+.30,o[1],o[2]+.30),(o[0],o[3]-.30,o[1],o[3]-.30)): tube('soak',[(a,0,b),(c,0,e)],.028,4,cap=False)
def door_baize(w,h):   # felted green on both faces, held down with rows of brass nails
    slabdoor(w,h); q=[.10,w-.10]; Z=[.62,h*.50,h-.12]
    def f(F):
        rect('baize',F,.05,w-.05,.58,h-.05,.022,sc=(1.,1.)); slab('sbrass',F,.05,w-.05,.05,.55,0,.03); P=[(x,z) for x in q for z in np.arange(Z[0],Z[-1]+.01,.17)]+[(x,z) for z in Z for x in np.arange(q[0]+.16,q[1]-.05,.16)]
        for u,v in P: a=.026; add('sbrass',[F(u-a,v-a,.022),F(u+a,v-a,.022),F(u+a,v+a,.022),F(u-a,v+a,.022),F(u,v,.045)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0)]*3]*4)
        slab('sbrass',F,w-.42,w-.14,2.7,3.75,.02,.04)
    both(.085,f)
flat_=lambda w,h,g=None,m='soak':(slabdoor(w,h,((.30,w-.30,2.75,h-.40),) if g else (),m),rect(g,lambda u,v,d:(u,d,v),.30,w-.30,2.75,h-.40) if g else None)
for n,w,h,f,l in(('dr_prom',2.9,6.75,lambda:door_round(2.9,6.75),lambda:flat_(2.9,6.75)),('dr_vest',1.25,6.75,lambda:door_glass(1.25,6.75),lambda:flat_(1.25,6.75,'pane')),('dr_out',2.5,6.75,lambda:door_glass(2.5,6.75,g='dayg'),lambda:flat_(2.5,6.75,'dayg')),('dr_lob',2.5,6.85,lambda:door_glass(2.5,6.85,g='dimg'),lambda:flat_(2.5,6.85,'dimg')),
    ('dr_bz',2.15,6.5,lambda:door_baize(2.15,6.5),lambda:(slabdoor(2.15,6.5,m='baize'),both(.085,lambda F:slab('sbrass',F,.05,2.1,.05,.55,0,.03)))),('dr_off',2.0,6.6,lambda:door_plain(2.0,6.6),lambda:flat_(2.0,6.6)),('dr_pur',2.45,6.6,lambda:door_plain(2.45,6.6,2),lambda:flat_(2.45,6.6))): piece(n,w,.17,h,body=())(f); far(n)(l)
# ---------------- floors and ceilings
def plate(m,z,P,uv=lambda x,y:(x/4,y/4),down=False): P=P[::-1] if down else P; add(m,[(x,y,z) for x,y in P],[tuple(range(len(P)))],[[uv(*p) for p in P]])
star=lambda x,y:(x/6+.125,(y+13.6)/6+.875)   # a star stands on the centre line 17 ft aft of the clock wall, the next row 3 ft further aft and 3 ft to the side
mir_=lambda P:[(-x,y) for x,y in P][::-1]
CV=[(ARC[1]*math.cos(t),ARC[0]+ARC[1]*math.sin(t)) for t in np.linspace(math.asin((YC-ARC[0])/ARC[1]),-pi/2,13)]; CV[-1]=(0.,CV[-1][1])
a_=9.55*np.linspace(1,0,17); STEP=[(8.9,-10.1),(8.9,-10.5),(9.72,-10.5)]+[(9.55+.35*math.sin(q),-11.37+.38*(1-math.cos(q))+.12) for q in np.linspace(2.5,.3,6)]+[(float(x),-13.33+1.75*(float(x)/8.75)**2) for x in a_]   # behind the riser of the lowest step
AP=[(a,-13.45+.0229*a*a-.66*math.hypot(1,.0458*a)) for a in np.linspace(0,7.6,9)]+[(8.27,-12.6),(8.7,-12.34),(9.0,-11.98),(9.28,-11.72),(9.58,-11.55),(9.9,-11.36),(10.2,-11.17),(10.78,-11.05)]
def out_(k): o=np.array(AP); T=np.gradient(o,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; o=o+k*np.c_[T[:,1],-T[:,0]]; o[0][0]=0.; o[-1]=(10.78+k,-11.05-k); return [(float(a),float(b)) for a,b in o]
FWD=[(0,TF),(TX+.05,TF),(TX+.05,SY),(10.92,SY)]+out_(.14)[::-1]; UPC=[(0,TF),(TX,TF),(TX,SY),(10.05,SY),(10.05,-10.1),(0,-10.1)]; BIG=[(0,TF),(TX,TF),(TX,SY),(10.05,SY),(10.05,YC)]+CV
HA=[(0,-28.3),(27.5,-28.3),(27.5,4.4),(18.8,4.4),(18.8,15.5),(14.7,15.5),(14.7,20.6),(0,20.6)]; HB=[(0,-29.3),(9.9,-29.3),(9.9,-28.1),(27.,-28.1),(27.,3.),(18.9,3.),(18.9,21.7),(0,21.7)]
HCs=[(0,-29.8),(32.7,-29.8),(32.7,-.4),(23.2,-.4),(23.2,21.3),(0,21.3)]; HCp=[(0,-29.8),(27.85,-29.8),(27.85,-.45),(23.1,-.45),(23.1,21.3),(0,21.3)]; BT=[(0,-28.),(28.,-28.),(28.,SY),(TX+.05,SY),(TX+.05,-2.45),(10,-2.45),(10,YC)]+CV
for m,z,S,P,dn in(('floor',0.,HA+FWD,None,0),('cwhite',8.95,HA+BIG,None,1),('floor',9.5,BT,None,0),('floor',-9.,HB+FWD,None,0),('cwhite',-.6,HB+UPC,None,1),('floor',-18.,HCs+FWD,HCp+FWD,0),('cwhite',-9.6,HCs+UPC,HCp+UPC,1)): plate(m,z,S,star,dn); plate(m,z,mir_(P or S),star,dn)
for a,b,c,e in((9.75,28,-28,SY),(-28,-9.75,-28,SY)): plate('cwhite',18.95,R(a,b,c,e),down=True)
for z in(0.,-9.,-18.):   # the raw edges of the openings under the balustrades
    quad('soak',[(-10,-10.1,z-.6),(10,-10.1,z-.6),(10,-10.1,z),(-10,-10.1,z)],[(0,0),(5,0),(5,.3),(0,.3)]); [quad('soak',[(s*10,-10.1,z-.6),(s*10,SY,z-.6),(s*10,SY,z),(s*10,-10.1,z)],[(0,0),(3.4,0),(3.4,.3),(0,.3)]) for s in(-1,1)]
def line_(I,O_,z): grid('line',[[(*p,z),(*q,z)] for p,q in zip(I,O_)],[[(p[0]/3+p[1]/3,0),(p[0]/3+p[1]/3,.09)] for p in I])
def apron(z):   # the plain floor along the bottom step, and the dark line that follows it and cuts the nearest stars (read off Rau's photograph and the picture of 1911)
    I=AP; o=out_(.27)
    for s in(-1,1):
        line_([(s*a,b) for a,b in I]+[(s*10.78,SY)],[(s*a,b) for a,b in o]+[(s*11.05,SY)],z+.016)
        for V in(I+[(10.78,-10.1),(10.,-10.1)]+STEP,R(10.,10.78,-10.1,-2.45),R(10.6,10.78,-2.45,SY)): V=[(s*a,b) for a,b in V]; plate('lino',z+.010,V if s>0 else V[::-1],lambda x,y:(x/3,y/3))
for z in(0.,-9.,-18.): apron(z)
def off_(k): r=ARC[1]+k; return [(10.+k-.06,SY),(10.+k-.06,YC-k)]+[(r*math.cos(t),ARC[0]+r*math.sin(t)) for t in np.linspace(math.asin((YC-k-ARC[0])/r),-pi/2,13)]
[line_([(s*x,y) for x,y in off_(.36)],[(s*x,y) for x,y in off_(.61)],9.516) for s in(-1,1)]   # beside the well on the Boat Deck (seen beside its straight side; round the curve by analogy)
# plaster ceilings: moulded ribs and sunk panels
def cF(z): return lambda u,v,d:(u,v,z-d)
def rib(z,a,b,ax,h=.22):   # from a to b along x (ax 0) or y (ax 1)
    pr=[(-.32,0),(-.28,.06),(-.18,.09),(-.15,h),(.15,h),(.18,.09),(.28,.06),(.32,0)]; (x0,y0),(x1,y1)=a,b; grid('wmould',[[(x+(q if ax else 0),y+(0 if ax else q),z-d) for q,d in pr] for x,y in(a,b)],[[(i,j*.1) for j in range(8)] for i in(0,1)])
def bead(z,x0,x1,y0,y1): ring('wmould',cF(z),R(x0,x1,y0,y1),BEAD)
def sunk(z,x0,x1,y0,y1,notch=0.):   # the large panels of Figs. 73 and 74: a stepped frame, and a beaded line inside it
    n=notch; P=R(x0,x1,y0,y1) if not n else [(x0+n,y0),(x1-n,y0),(x1-n,y0+n*.45),(x1-n*.45,y0+n),(x1,y0+n),(x1,y1-n),(x1-n*.45,y1-n),(x1-n,y1-n*.45),(x1-n,y1),(x0+n,y1),(x0+n,y1-n*.45),(x0+n*.45,y1-n),(x0,y1-n),(x0,y0+n),(x0+n*.45,y0+n),(x0+n,y0+n*.45)]
    ring('wmould',cF(z),P,[(0,0),(.03,.09),(.12,.13),(.17,.07),(.30,.06),(.34,0)]); ring('wmould',cF(z),P,[(.62,0),(.62,.04),(.67,.06),(.72,.04),(.72,0)])
def beam(x0,x1,y0,y1,z0,z1,carved=()):   # oak beam with a carved band on the named sides
    box('soak',x0,x1,y0,y1,z0,z1,skip='+z',grain='x' if x1-x0>y1-y0 else 'y'); zc=(z0+z1)/2-.16
    for s in carved: F,a,b={'-x':(WX(x0,-1),y0,y1),'+x':(WX(x1,1),y0,y1),'-y':(WY(y0,-1),x0,x1),'+y':(WY(y1,1),x0,x1)}[s]; BN['friezeband'](F,a,b,zc,.32,.012)
YR=[.4,-2.85,-6.,-9.6,-12.7,-15.5,-18.3,-21.2,-24.2]; YM=[(a+b)/2 for a,b in zip(YR,YR[1:])]   # ribs about 3 ft apart on the Boat Deck, a lamp in every second field (both Rau's photographs)
for s in(-1,1):
    X=lambda a,b:tuple(sorted((s*a,s*b))); z=18.95
    beam(*X(9.75,10.95),-28,SY,18.15,z,('-x','+x')); beam(*X(19.80,20.55),-28,SY,18.35,z,('-x','+x'))
    for a,b in((10.95,19.80),(20.55,28.)):
        for y in YR: rib(z,(s*a,y),(s*b,y),0)
        for y0,y1 in zip(YR[1:]+[-28.],YR): bead(z,*X(a+.45,b-.45),y0+.5,y1-.5)
        bead(z,*X(a+.45,b-.45),YR[0]+.42,SY-.42)
    z=8.95; beam(*X(9.55,10.45),-28.3,-18.3,8.40,z,('-x','+x'))
    for y in YR[:-1]: rib(z,(s*10.45,y),(s*27.5,y),0)
    for a in(14.55,18.85,23.1): rib(z,(s*a,-21.2),(s*a,4.4),1)
    for y0,y1 in zip(YR[1:-1],YR): [bead(z,*X(a,b),y0+.5,y1-.5) for a,b in((10.9,14.1),(15.,18.4),(19.3,22.65),(23.55,27.05))]
    sunk(z,*X(10.9,21.3),-27.8,-22.5); bead(z,*X(22.6,27.0),-27.8,-22.2); sunk(z,*X(11.1,18.3),5.0,14.9)
    for z,(xa,ya,yf) in((-.6,(27.,-28.1,3.)),(-9.6,(32.7 if s>0 else 27.85,-29.8,-.4))):
        w=(xa-10.6)/2; Y=np.linspace(yf,ya,5); [sunk(z,*X(10.6+w*i+.3,10.6+w*(i+1)-.3),b+.3,a-.3) for i in(0,1) for a,b in zip(Y,Y[1:])]; sunk(z,*X(11.1,(18.4 if z>-5 else 22.7)),yf+.5,21.15 if z>-5 else 20.75)
[rib(18.95,(-9.75,y),(9.75,y),0) for y in(-23.3,-24.6)]; [bead(18.95,a+.4,b-.4,-27.55,-25.05) for a,b in((-9.75,0),(0,9.75))]
beam(-9.55,9.55,-24.25,-23.35,8.36,8.95,('-y','+y')); sunk(8.95,-9.1,9.1,-27.9,-24.65)
for z,yb in((8.95,20.6),(-.6,21.7),(-9.6,21.3)): sunk(z,-4.2,4.2,TF+.55,yb-.55,.9); [sunk(z,*sorted((s*4.8,s*(14.2 if z>5 else 10.5))),TF+.55,yb-.55) for s in(-1,1)]
for z,ya in((-.6,-29.3),(-9.6,-29.8)): [sunk(z,*sorted((s*.3,s*9.5)),ya+.5,-14.4) for s in(-1,1)]
# ---------------- the four halls
def runs(P,deck,ops={},bays={},closed=True,**k):   # faces along an outline, anticlockwise. ops, bays: by number of the side
    n=len(P) if closed else len(P)-1; return [face(P[i],P[(i+1)%n if closed else i+1],deck,ops.get(i,()),bays.get(i),**k) for i in range(n)]
def screen(p,q,deck,ops,t=.17):   # a partition with two oak faces, glazed above the dado
    E=[]
    for a,b in((p,q),(q,p)):
        o2=[op(o.k,o.c,o.w,o.h,o.sill,t) for o in ops]; F,L,U=face(a,b,deck,o2,d0=t); E.append(o2)
        for o in o2:
            if o.k=='pane': z=DK[deck][0]; jamb('soak',F,o.a,o.b,z+o.sill,z+o.h,0,-t,sill=True); ring('soak',F,R(o.a,o.b,z+o.sill,z+o.h),[(-.16,0),(-.16,.05),(-.10,.08),(-.02,.05),(0,.0)])
    for o in E[0]:
        if o.k=='pane': F,z=o.F,DK[deck][0]; rect('pane',F,o.a,o.b,z+o.sill,z+o.h,-t); [tube('soak',[F(*g,-t),F(*h,-t)],.028,4,cap=False) for g,h in(((o.a+.30,z+o.sill),(o.a+.30,z+o.h)),((o.b-.30,z+o.sill),(o.b-.30,z+o.h)),((o.a,z+o.sill+.30),(o.b,z+o.sill+.30)),((o.a,z+o.h-.30),(o.b,z+o.h-.30)))]
    return E[0]
W=lambda c,n='win_a':op('win',c,2.0 if n=='win_v' else 2.45,6.9 if n=='win_b' else 6.15,3.3,piece=n)
def fit(ops,z):   # hang the windows in their openings
    for o in ops:
        if o.k=='win': onF(o.piece,o.F,(o.a+o.b)/2,z)
def way(o,to,z,kind='open',h=None): portal(o.F,o.a,o.b,h or o.h,to,z,kind)
def trunk(deck):   # the oak casing of the lifts: its two sides. The front comes with the lifts
    for p,q in(((-TX,SY),(-TX,TF)),((TX,TF),(TX,SY))): face(p,q,deck,bay=3.6)
    z0,z1=DK[deck]; cornice([(-TX,SY),(-TX,TF),(TX,TF),(TX,SY)],z1,closed=False);
    for s in(-1,1):   # its ends beside the stairs, cut square like the profile
        P=[(s*(TX+d),SY,z1-.86+v) for v,d in CORN]; P=P+[(s*TX,SY,z1-.86+CORN[-1][0]),(s*TX,SY,z1-.86+CORN[0][0])]; KEEP.add(CID[0]); add('soak',P if s<0 else P[::-1],[tuple(range(len(P)))],[[(p[2]/4,p[0]/2) for p in(P if s<0 else P[::-1])]])
    [post(s*(TX-.14),y,z0,z1-.86,.16) for s in(-1,1) for y in(SY+.15,TF-.14)]
# ---- A Deck
z=0.; dp=1.05; A0=[op('door',-24.7,2.5,6.75),op('win',-19.,2.45,6.15,3.3,piece='win_a'),op('win',-14.1,2.45,6.15,3.3,piece='win_a'),op('door',13.45,4.6,6.5,dep=.42),op('door',24.7,2.5,6.75)]
As=[W(-24.4,'win_v'),W(-17.4),op('door',-12.0,2.9,6.75),W(-5.9),W(-.2)]; Ap=[W(-24.4,'win_v'),W(-17.4),op('door',-12.0,2.9,6.75),W(-5.9),W(-.2)]; Afs=[op('door',14.0,2.4,6.5,dep=.42)]; Afp=[op('door',14.0,2.4,6.5,dep=.42)]; Af=[op('door',12.4,4.4,6.5,dep=1.12),op('door',-12.4,4.4,6.5,dep=1.12)]
PA=[(-27.5,-28.3),(27.5,-28.3),(27.5,4.4),(18.8,4.4),(18.8,15.5),(14.7,15.5),(14.7,20.6),(-14.7,20.6),(-14.7,15.5),(-18.8,15.5),(-18.8,4.4),(-27.5,4.4)]
runs(PA,'A',{0:A0,1:As,3:Afs,6:Af,9:Afp,11:Ap},{2:[('p',24.1,21.4),('f',20.55),('f',24.85),('p',25.2,27.2)],10:[('p',-24.1,-21.4),('f',-20.55),('f',-24.85),('p',-25.2,-27.2)]}); [fit(o,z) for o in(A0,As,Ap)]
V=21.9; vA=[]
for s in(-1,1): e=screen((s*V,-28.3),(s*V,-21.5),'A',[op('door',-25.0,2.5,6.75),op('pane',-22.6,1.35,6.6,3.12)]) if s<0 else screen((V,-21.5),(V,-28.3),'A',[op('door',-25.0,2.5,6.75),op('pane',-22.6,1.35,6.6,3.12)]); vA.append(e[0]); screen(*(((s*V,-21.5),(s*27.5,-21.5))[::s]),'A',[op('pane',s*23.45,2.1,6.6,3.12),op('pane',s*25.9,2.1,6.6,3.12)]); post(s*V,-21.5,0,8.95-.86,.21)
cornice([(-V+.17,-28.3),(V-.17,-28.3),(V-.17,-21.33),(27.5,-21.33)]+PA[2:]+[(-27.5,-21.33),(-V+.17,-21.33)],8.95); [cornice(P if s>0 else mir_(P),8.95) for s in(-1,1) for P in([(V+.17,-28.3),(27.5,-28.3),(27.5,-21.67),(V+.17,-21.67)],)]
trunk('A'); [post(s*x,y,0,8.95-.86,.16) for s in(-1,1) for x,y in((18.94,4.54),(14.84,15.64))]
for o in(A0[0],A0[4]): leaf('dr_out',o.F,o.a,o.b,z); way(o,'prom',z,'door')
for o in(As[2],Ap[2]): leaf('dr_prom',o.F,o.a,o.b,z); way(o,'prom',z,'door')
for o in vA: pair('dr_vest',o,z,-.17)
way(A0[3],'deckA',z); [way(o,'deckA',z) for o in Af+Afs+Afp]
# ---- B Deck
z=-9.; PB=[(-27.,-28.1),(-9.9,-28.1),(-9.9,-29.3),(9.9,-29.3),(9.9,-28.1),(27.,-28.1),(27.,3.),(18.9,3.),(18.9,21.7),(-18.9,21.7),(-18.9,3.),(-27.,3.)]
B0=[op('door',-12.45,4.3,6.5,dep=.63)]; B4=[op('door',12.45,4.3,6.5,dep=.63)]; Bs=[op('door',-21.2,5.0,6.85,dep=.78),op('pane',-12.8,3.0,6.6,3.2),op('door',-4.8,5.0,6.85,dep=.78)]; Bp=[op('door',-21.2,5.0,6.85,dep=.78),op('pane',-12.8,3.0,6.6,3.2),op('door',-4.8,5.0,6.85,dep=.78)]; Bfs=[op('door',14.4,2.74,6.5,dep=.33)]; Bfp=[op('door',14.4,2.74,6.5,dep=.33)]; Bf=[op('door',12.45,4.3,6.5,dep=.37),op('door',-12.45,4.3,6.5,dep=.37)]
runs(PB,'B',{0:B0,4:B4,5:Bs,7:Bfs,8:Bf,9:Bfp,11:Bp}); cornice(PB,-.6); trunk('B'); [post(s*x,y,z,-.6-.86,.16) for s in(-1,1) for x,y in((19.04,3.14),(10.04,-28.24))]
for o in B0+B4+Bf: pair('dr_bz',o,z,-.20); way(o,'deckB',z,'door')
for o in(Bs[0],Bs[2],Bp[0],Bp[2]): pair('dr_lob',o,z,-.20); way(o,'deckB',z,'door')
for o in(Bs[1],Bp[1]): onF('win_l',o.F,(o.a+o.b)/2,z)
for o in Bfs+Bfp: way(o,'deckB',z)
# ---- C Deck. To starboard the purser's office and the open counter of the enquiry office
z=-18.; PC=[(-27.85,-29.8),(32.7,-29.8),(32.7,-.4),(23.2,-.4),(23.2,21.3),(-23.1,21.3),(-23.1,-.45),(-27.85,-.45)]
C0=[op('door',-25.45,3.9,6.5,dep=.42),op('door',25.75,3.9,6.5,dep=.42)]; Cs=[op('counter',-21.4,16.2,6.9,3.42,dep=.42),op('door',-5.8,2.45,6.6),op('door',-1.95,2.45,6.5)]; Cp=[op('door',-16.85,2.64,6.5),op('door',-1.95,2.6,6.5)]; Cf=[op('door',20.95,4.1,6.5),op('door',-20.95,4.1,6.5)]
runs(PC,'C',{0:C0,1:Cs,4:Cf,7:Cp}); cornice(PC,-9.6); trunk('C'); [post(x,y,z,-9.6-.86,.16) for x,y in((23.34,-.26),(-23.24,-.31))]
[way(o,'deckC',z) for o in C0+Cf+Cp+[Cs[2]]]; o=Cs[1]; leaf('dr_pur',o.F,o.b,o.a,z); way(o,'deckC',z,'door'); o=Cs[0]; portal(o.F,o.a,o.b,6.9,'deckC',z,'open')
def counter(F,a,b,n=7):   # seven bays between fluted posts, an oak front, a marble top (Olympic and the wreck), gilt rails for the queue
    e=np.linspace(a,b,n+1); z0=z
    G=lambda u,v,d:F(u,v,d+.07); wallr('soak',G,a,b,z0,z0+3.30,(),.0); BN['hsweep']('soak',G,a,b,z0,BASE); [raised(G,u+.32,v-.32,z0+.85,z0+2.95) for u,v in zip(e,e[1:])];   # a little in front of the wall, so that nothing that closes the opening behind shows between the panels
    slab('marb',F,a,b,z0+3.30,z0+3.42,-.42,.55,sc=(3.,3.)); quad('marb',[F(a,z0+3.42,-.42),F(b,z0+3.42,-.42),F(b,z0+3.42,.55),F(a,z0+3.42,.55)],[(0,0),(b-a,0),(b-a,1),(0,1)]); BN['hsweep']('soak',G,a,b,z0+3.12,[(0,0),(0,.10),(.10,.34),(.18,.42),(.18,0)])
    for u in e[1:-1]: box_(F,u-.13,u+.13,z0+3.42,z0+6.9,-.30,-.04)
    wallr('oakw',F,a,b,z0+6.9,-9.6,turn=True); BN['hsweep']('soak',F,a,b,z0+6.86,[(0,0),(0,.10),(.12,.14),(.20,.08),(.20,0)]); jamb('soak',F,a,b,z0+3.42,z0+6.9,0,-.42)
    rect('plates',F,(a+b)/2-1.9,(a+b)/2+1.9,z0+7.12,z0+7.62,.03,uv=(1535/2048,0,1-1279/2048,1-1024/2048)); frame('sbrass',F,(a+b)/2-1.9,(a+b)/2+1.9,z0+7.12,z0+7.62,[(-.05,0),(-.05,.05),(0,.05),(0,.03)])
    for u in np.linspace(a+1.4,b-1.4,4):   # three narrow lanes in front of the counter
        for d in(1.3,3.1): lathe('gilt',[(.17,0),(.17,.05),(.05,.10),(.04,.3),(.055,1.6),(.04,3.0),(.075,3.06),(.075,3.18),(0,3.22)],F(u,z0,d),10)
        [tube('gilt',[F(u,z0+h,1.3),F(u,z0+h,3.1)],.032,6) for h in(3.0,1.7)]; p=F(u,z0,1.3); q=F(u,z0,3.1); SOLID.append((min(p[0],q[0])-.1,max(p[0],q[0])+.1,min(p[1],q[1])-.12,max(p[1],q[1])+.12,z0,z0+3.2,(0,0,0,0)))
def box_(F,u0,u1,v0,v1,d0,d1,m='soak'): p,q=F(u0,v0,d0),F(u1,v1,d1); box(m,p[0],q[0],p[1],q[1],p[2],q[2],grain='z')
counter(Cs[0].F,Cs[0].a,Cs[0].b); o=Cs[1]; c=(o.a+o.b)/2; rect('plates',o.F,c-.95,c+.95,z+7.12,z+7.44,.03,uv=(1535/2048,0,1-1535/2048,1-1280/2048)); frame('sbrass',o.F,c-.95,c+.95,z+7.12,z+7.44,[(-.04,0),(-.04,.05),(0,.05),(0,.03)])
# ---- Boat Deck: here alone a wall runs right across beside the clock, with the way to the officers' quarters on both sides
z=9.5; PT=[(-28.,-28.),(28.,-28.),(28.,SY),(TX,SY)]
T0=[op('door',-25.4,2.5,6.75),op('door',24.6,2.5,6.75)]; Ts=[op('door',-26.0,2.5,6.75),W(-19.6,'win_b'),W(-13.5,'win_b'),W(-6.3,'win_b'),W(-.3,'win_b')]; Tp=[W(-25.1,'win_b'),W(-17.7,'win_b'),W(-11.8,'win_b'),W(-6.,'win_b'),W(.3,'win_b')]
Tf=[op('door',11.75,2.0,6.6,dep=.36)]; Tq=[op('door',-11.75,2.0,6.6,dep=.36)]; bf=lambda s:[('p',s*14.05,s*16.5),('p',s*17.1,s*19.55),('f',s*20.2),('p',s*21.6,s*24.4),('p',s*25.3,s*27.7),('f',s*24.85)]
runs(PT,'BOAT',{0:T0,1:Ts,2:Tf},{2:bf(1)},closed=False); runs([(-TX,SY),(-28.,SY),(-28.,-28.)],'BOAT',{0:Tq,1:Tp},{0:bf(-1)},closed=False); [fit(o,z) for o in(Ts,Tp)]
vP=screen((-22.,-28.),(-22.,-21.8),'BOAT',[op('door',-24.3,2.5,6.75),op('pane',-22.35,.7,6.6,3.12)]); screen((-28.,-21.8),(-22.,-21.8),'BOAT',[op('pane',-26.35,2.4,6.6,3.12),op('pane',-23.6,2.4,6.6,3.12)]); vS=screen((21.4,-22.5),(21.4,-28.),'BOAT',[op('door',-24.7,2.5,6.75)]); screen((21.4,-22.5),(28.,-22.5),'BOAT',[op('pane',23.1,2.5,6.6,3.12),op('pane',26.2,2.5,6.6,3.12)]); post(-22.,-21.8,9.5,18.95-.86,.21); post(21.4,-22.5,9.5,18.95-.86,.21)
cornice([(-21.83,-28.),(21.23,-28.),(21.23,-22.33),(28.,-22.33),(28.,SY),(-28.,SY),(-28.,-21.63),(-21.83,-21.63)],18.95); cornice([(-28.,-28.),(-22.17,-28.),(-22.17,-21.97),(-28.,-21.97)],18.95); cornice([(21.57,-28.),(28.,-28.),(28.,-22.67),(21.57,-22.67)],18.95)
for o,q in((T0[0],'boatdeck'),(Ts[0],'boatdeck')): leaf('dr_out',o.F,o.a,o.b,z); way(o,q,z,'door')
way(T0[1],'gym',z,'door')   # to the gymnasium, as in White Star's plan of December 1911; its leaf belongs to that room (rooms/gym.py) and opens into it
for o in(vP[0],vS[0]): pair('dr_vest',o,z,-.17)
for o in Tf+Tq: leaf('dr_off',o.F,o.b if o.c>0 else o.a,o.a if o.c>0 else o.b,z); way(o,'officers',z,'door')
claim('BOAT',[(-28.,-28.),(28.,-28.),(28.,SY),(-28.,SY)]); claim('A',PA); claim('B',PB); claim('C',PC)
# ---------------- the lifts, R. Waygood and Co., after Fig. 74 and The Shipbuilder p. 106. Three in one trunk, entered from the forward side
LX=(-6.7,0.,6.7); AW,AS=1.52,4.92   # centres, half width of an arch, height of its spring
arc_=lambda c,rr,n,a=0.,b=pi:[(c+rr*math.cos(t),AS+rr*math.sin(t)) for t in np.linspace(a,b,n)]
def cart(F,u,v,k,lo=False):   # the carved cartouche over the middle lift, cut out along its outline and set on the pediment: Fig. 74
    H=np.load('tex/gs_cart.npy'); h,w=H.shape; n=30 if lo else 88; m=int(n*h/w); X=np.linspace(0,w-1,n+1).astype(int); Y=np.linspace(h-1,0,m+1).astype(int); Z=H[Y][:,X]; W,T=1.733*k,1.25*k
    o=Z>.03; on=np.zeros((m+2,n+2),bool); on[1:-1,1:-1]=o[:-1,:-1]&o[1:,:-1]&o[:-1,1:]&o[1:,1:]; vs=[]; fs=[]; us=[]; ix={}
    def q(i,j,b=0):
        if (i,j,b) not in ix: ix[i,j,b]=len(vs); vs.append(F(u+W*(i/n-.5),v+T*(j/m-.5),.05 if b else .205+.17*float(Z[j,i])))
        return ix[i,j,b]
    def f(*P): fs.append(tuple(q(*p) for p in P)); us.append([(p[0]/n,p[1]/m) for p in P])
    for j in range(m):
        for i in range(n):
            if not on[j+1,i+1]: continue
            f((i+1,j),(i,j),(i,j+1),(i+1,j+1))
            on[j+1,i] or f((i,j),(i,j,1),(i,j+1,1),(i,j+1)); on[j+1,i+2] or f((i+1,j,1),(i+1,j),(i+1,j+1),(i+1,j+1,1)); on[j,i+1] or f((i,j),(i+1,j),(i+1,j,1),(i,j,1)); on[j+2,i+1] or f((i,j+1,1),(i+1,j+1,1),(i+1,j+1),(i,j+1))
    KEEP.add(CID[0]); add('lcart',vs,fs,us)
def liftfront(lo=False):   # pilasters, keystones, entablature and pediments of one deck, over the whole width. Drawn on y 0, facing the bow
    F=lambda u,v,d:(u,d,v); n=8 if lo else 18; H0,H1=6.72,7.06; hs=BN['hsweep']
    P=[c+s*(AW+.86) for c in LX for s in(-1,1)]+[-10.12,10.12]
    for u in P: pil_at(u,H0,lo)
    for c in LX:
        a=arch(c,0.,AW,AS,n); ring('soak',F,a,[(-.30,0),(-.30,.06),(-.24,.10),(-.05,.10),(0,.06),(0,-.34)] if not lo else [(-.30,0),(-.28,.09),(0,.08),(0,-.34)])
        k_=[(c-.17,AS+AW-.10),(c+.17,AS+AW-.10),(c+.27,H0),(c-.27,H0)]; add('soak',[F(*p,.22) for p in k_]+[F(*p,0) for p in k_],[(0,1,2,3),(0,3,7,4),(1,5,6,2),(0,4,5,1)],[[(p[1]/4,p[0]/2) for p in k_]]*4)   # keystone
    pr=[(0,0),(0,.20),(.07,.24),(.10,.20),(.20,.20),(.24,.30),(.31,.34),(.34,.30),(.34,0)]; hs('soak',F,-TX,TX,H0,pr); [add('soak',[F(s*TX,H0+a,d) for a,d in pr],[tuple(range(len(pr)))],[[(a/4,d/2) for a,d in pr]]) for s in(-1,1)]   # the entablature breaks forward over the pilasters
    if not lo:
        for m in(-3.35,3.35):   # panelled strips between the lifts
            raised(F,m-.42,m+.42,2.75,6.3); raised(F,m-.42,m+.42,.75,2.35)
    T=[(0,0),(0,.16),(.05,.22),(.10,.26),(.15,.20),(.15,0)]
    for c in(LX[0],LX[2]):   # triangular pediments over the outer lifts, a rounded one with a shield over the middle lift
        w,h=2.95,.80
        for s in(-1,1): G=[[F(c+s*x,y+q*1.04,d) for q,d in T] for x,y in((w,H1-.02),(0,H1-.02+h))]; grid('soak',G,[[(i*.8,j*.05) for j in range(6)] for i in(0,1)])
        add('soak',[F(c-w,H1,.05),F(c+w,H1,.05),F(c,H1+h,.05)],[(0,1,2)],[[(0,0),(1.4,0),(.7,.4)]])
    R0,A=6.1,math.asin(2.95/6.1); zc=H1+.62-R0+.10; t=np.linspace(-A,A,7 if lo else 19); grid('soak',[[F((R0+q)*math.sin(a),zc+(R0+q)*math.cos(a),d) for q,d in T] for a in t],[[(a*R0/4,j*.05) for j in range(6)] for a in t]); poly('soak',F,[(R0*math.sin(a),zc+R0*math.cos(a)) for a in t][::-1],.05)
    cart(F,0.,H1+.47,.76,lo)
    for i,c in enumerate(LX):   # the brass plate of each lift
        u=c-AW-.86; x0,x1=u-.17,u+.17; k=2-i; add('plates',[F(x1,4.95,.215),F(x0,4.95,.215),F(x0,5.12,.215),F(x1,5.12,.215)],[(0,1,2,3)],[[(k*.25,.875),((k+1)*.25,.875),((k+1)*.25,1),(k*.25,1)]]); box('sbrass',x0-.012,x1+.012,.17,.205,4.94,5.13)
def pil_at(u,h,lo):   # a fluted pilaster of the front, moved into its place along the wall
    before={k:len(a['v']) for k,a in ACC.items() if k[0]==GRP[0]}; (flutefar if lo else flute)(h,.46,.15)
    for k,a in ACC.items():
        if k[0]==GRP[0]: a['v'][before.get(k,0):]=[v+(u,0,0) for v in a['v'][before.get(k,0):]]
piece('liftfront',21.1,.4,8,body=())(liftfront); far('liftfront')(lambda:liftfront(True))
def gate(lo=False,R=1.50,hs=4.92):   # one of a pair of wrought iron leaves with its half of the round head (Fig. 74): loops below, tall bars that end in scrolls, a small shield, a pierced band, a scrolled panel. In the picture nothing is left standing in the two open arches, head or leaf, so the leaves are taken to slide behind the front
    w=R; hb=hs+.47; k=w/1.47; g=R/1.62; t=lambda P,q=.020,s=6:tube('iron',[(x,0,z) for x,z in P],q,3 if lo else s,cap=False)
    sp=lambda cx,cz,r0,r1,a0,a1,n=20:[(cx+(r0+(r1-r0)*q)*math.cos(math.radians(a0+(a1-a0)*q)),cz+(r0+(r1-r0)*q)*math.sin(math.radians(a0+(a1-a0)*q))) for q in np.linspace(0,1,6 if lo else n)]
    box('iron',0,.06,-.03,.03,0,hb); box('iron',w-.05,w-.004,-.03,.03,0,hs+R-.03)
    for z in(.03,1.10,1.38,hb-.86,hb-.60): box('iron',.06,w-.05,-.026,.026,z-.022,z+.022)
    box('iron',0,w,-.03,.03,hb-.06,hb)
    for i in range(5):   # looped uprights of the foot
        x=(.165+i*.285)*k; t(crom([(x-.09,.06),(x-.09,.82),(x,1.02),(x+.09,.82),(x+.09,.06)],1 if lo else 4),.017)
    if not lo:
        for i in range(9): x=(.12+i*.154)*k; t(sp(x,1.24,.06,.06,0,360,11),.012,4); t(sp(x,hb-.73,.06,.06,0,360,11),.012,4)
    for x,a in((.26,1),(.60,-1),(.94,1),(1.24,-1)):   # uprights
        x*=k; b_=1.56+.2*(a>0); e_=hb-1.42; t([(x,b_),(x,e_)]); t(sp(x+a*.13,b_,.13,.05,180 if a>0 else 0,(180 if a>0 else 0)+a*300)); t(sp(x-a*.12,e_+.01,.12,.035,0 if a>0 else 180,(0 if a>0 else 180)+a*330))
        if not lo: t(sp(x+a*.07,hb-1.12,.085,.02,200,560,14),.014,4)
    t([(w-1.08,3.42),(w-1.08,3.05),(w-.80,2.68),(w-.36,2.62),(w-.04,2.36)],.016); t([(w-1.08,3.42),(w-.74,3.42),(w-.62,3.30),(w-.04,3.30)],.016)
    add('sbrass',[(x,y,z) for x in(w-.32,w-.05) for y in(-.04,.04) for z in(2.76,3.18)],[(0,4,5,1),(2,3,7,6),(0,1,3,2),(4,6,7,5)],[[(0,0)]*4]*4)   # the lock
    for q in(-1,1): ball('sbrass',(w-.11,q*.07,2.97),.045,n=5,m=8)
    # the panel under the round head: a scroll in the corner, a small frame at the middle
    t(sp(.32*k,hb-.33,.22,.05,200,200+470,24),.017); t(sp(.63*k,hb-.42,.11,.03,-20,360,16),.014); t([(w-.86,hb-.60),(w-.83,hb-.28),(w-.04,hb-.28)],.016)
    for q in(.22,.44,.66): t(sp(w-q,hb-.44,.085,.02,180,520,14),.013,4)
    # its half of the round head
    A=lambda a:(w-(R-.03)*math.cos(a),hs+(R-.03)*math.sin(a)); a0=math.asin(.47/(R-.03)); t([A(a) for a in np.linspace(a0,pi/2-.03,5 if lo else 16)],.026)
    for dx,dz,r0,r1,q0,q1 in((.46,.42,.34,.05,-90,440),(.98,.36,.27,.04,-70,430),(.27,.93,.13,.03,-90,360),(.72,.82,.12,.03,160,540),(1.29,.15,.11,.03,-60,330)): t(sp(w-dx*g,hb+dz*g,r0*g,r1*g,180-q0,180-q1,26),.018)
piece('gate',1.50,.06,6.42,body=())(gate); far('gate')(lambda:gate(True))
def gbar(lo=False): box('iron',-.022,.022,-.02,.02,.10,6.30)
piece('gbar',.05,.04,6.3,body=())(gbar); far('gbar')(gbar)
def glat(lo=False):   # the crossed strips of the cage's folding gate, drawn out to its full width; the page folds them up
    for z in((3.2,) if lo else(1.35,3.2,5.05)):
        for i in range(0,10): [tube('iron',[(i*.4,q*.012,z-e*.62),((i+2)*.4,q*.012,z+e*.62)],.017,3 if lo else 4,cap=False) for q,e in((-1,1),(1,-1))]
piece('glat',4.4,.05,6.3,body=())(glat); far('glat')(lambda:glat(True))
def car(lo=False):   # the cage: dark mahogany, 5 ft 4 by 6 ft, 7 ft high, glass roof with a ventilator, a lamp, and a cushioned seat that can be lifted out (P. Colour of the plush: a guess)
    w,d,h=2.667,6.,7.; F=[(lambda u,v,q:(u,q,v),-w,w),(lambda u,v,q:(-w+q,u,v),0,d),(lambda u,v,q:(w-q,u,v),0,d)]
    for f,a,b in F:
        rect('mahog',f,a,b,0,h-.35,0,turn=True)
        if lo: continue
        n=3; e=np.linspace(a+.12,b-.12,n+1); [raised(f,p+.10,q-.10,.55,2.4,'mahog') for p,q in zip(e,e[1:])]; [raised(f,p+.10,q-.10,2.85,5.95,'mahog') for p,q in zip(e,e[1:])]; BN['hsweep']('mahog',f,a,b,0,[(0,.05),(.34,.05),(.40,.0)]); BN['hsweep']('mahog',f,a,b,2.52,[(0,0),(.02,.05),(.10,.07),(.14,.0)]); BN['hsweep']('mahog',f,a,b,6.2,[(0,0),(.04,.06),(.26,.08),(.34,.16),(.45,.18),(.45,0)])
    for s in(-1,1): box('mahog',s*w,s*(w-.42),d-.12,d,0,h-.35,grain='z')
    rect('frost',lambda u,v,q:(u,v,h-.35-q),-w+.35,w-.35,.35,d-.35); frame('mahog',lambda u,v,q:(u,v,h-.35-q),-w,w,0,d,[(0,0),(0,.05),(.30,.05),(.37,.10),(.42,0)])
    if not lo: [box('mahog',x-.03,x+.03,.35,d-.35,h-.42,h-.35) for x in(-.8,.8)]; [box('mahog',-w+.35,w-.35,y-.03,y+.03,h-.42,h-.35) for y in(2.1,3.9)]; lathe('sbrass',[(.34,h-.35),(.36,h-.42),(.30,h-.46),(.10,h-.44),(0,h-.44)],(0,3.,0),18); lathe('gilt',[(.05,h-.44),(.05,h-.60),(.22,h-.66),(.24,h-.72)],(0,3.,0),14)
    lathe('bulb',[(.21,h-.72),(.20,h-.82),(.12,h-.92),(0,h-.95)],(0,3.,0),12 if not lo else 6)
    quad('shaft',[(-w,0,h+.02),(w,0,h+.02),(w,d,h+.02),(-w,d,h+.02)],[(0,0),(1,0),(1,1),(0,1)])   # its roof, as one sees it from the deck above
    KEEP.add(CID[0]); n_=2 if lo else 7; grid('tread',[[(w*(2*i/(n_-1)-1),(d+.02)*j/(n_-1),.012) for j in range(n_)] for i in range(n_)],[[(w*(2*i/(n_-1)-1)/3,d*j/(n_-1)/3) for j in range(n_)] for i in range(n_)])   # its floor
    # the seat across the back, a loose cushion on a fringed frame with turned feet
    cushion('plush',rbox(-1.95,1.95,.10,1.50,.10,2 if lo else 4,0.,3 if lo else 9),1.12,1.50,crown=.08,S=(1.,1.),lo=lo,soft=.06); box('mahog',-1.95,1.95,.12,1.42,.86,1.12,grain='x'); pad('plush',lambda u,v,q:(u,.10+q,v),np.linspace(-1.95,1.95,3 if lo else 13),1.6,2.42,(1.,1.),.10,5,lo=lo)
    [lathe('mahog',[(.10,.86),(.11,.7),(.06,.55),(.09,.25),(.06,.05),(.07,0)],(x,y,0),4 if lo else 10) for x in(-1.8,1.8) for y in(.25,1.3)]
    # the car switch, with its handle, on the side wall by the gate
    box('sbrass',w-.16,w-.01,4.55,4.95,3.2,3.9); 
    if not lo: t=np.linspace(0,2*pi,13); grid('sbrass',[[(w-.16-q,4.75+math.cos(a)*k,3.62+math.sin(a)*k) for k,q in((.15,0),(.15,.05),(.05,.07),(0,.07))] for a in t],[[(0,0)]*4]*13); tube('sbrass',[(w-.20,4.75,3.62),(w-.30,4.75,3.62),(w-.33,4.75,3.42),(w-.44,4.75,3.40)],[.03,.03,.03,.045],6)
    [box('iron',-w+.42,w-.42,d-.30,d-.20,z-.03,z+.03) for z in(.05,6.36)]   # the rails of its folding gate
piece('liftcar',5.4,6.,7.,body=(),light=[(0,3.,5.75,72,(1,.82,.60),.12)],src='The Shipbuilder p. 106')(car); far('liftcar')(lambda:car(True))
def shaft(lo=False):   # nine feet of the way: round steel runners, the counterweight's runner, plating painted grey, light enough for the gate to stand out against it as in Fig. 74
    for P in([(-3.05,.0,-1.02),(3.05,.0,-1.02),(3.05,.0,8.),(-3.05,.0,8.)],[(-3.05,7.,-1.02),(-3.05,0,-1.02),(-3.05,0,8.),(-3.05,7.,8.)],[(3.05,0,-1.02),(3.05,7.,-1.02),(3.05,7.,8.),(3.05,0,8.)]):
        n_=2 if lo else 5; q=np.asarray(P,float); f=lambda a,b:tuple(q[0]+(q[1]-q[0])*a+(q[3]-q[0])*b); V_=[f(a,b) for b in np.linspace(0,1,n_+1) for a in np.linspace(0,1,n_+1)]; k_=n_+1
        V_=[(v[0],v[1],v[2]) for v in V_]; fs=[(b*k_+a,b*k_+a+1,(b+1)*k_+a+1,(b+1)*k_+a) for b in range(n_) for a in range(n_)]; c_=np.cross(np.subtract(V_[1],V_[0]),np.subtract(V_[k_],V_[0])); inn=np.array([0,3.5,3.5])-q.mean(0); fs=fs if np.dot(c_,inn)>0 else [t[::-1] for t in fs]; KEEP.add(CID[0]); add('shaft',V_,fs,[[(0,0)]*4]*len(fs))
    for s in(-1,1): tube('steel',[(s*2.80,3.6,-1.02),(s*2.80,3.6,8.)],.085,5 if lo else 10,cap=False); [box('shaft',s*3.05,s*2.80,3.5,3.7,z,z+.2) for z in(1.,6.)]
    for x in(-.5,.5): tube('steel',[(x,.25,-1.02),(x,.25,8.)],.05,4 if lo else 8,cap=False)
piece('shaft',6.1,7.,8.6,body=())(shaft); far('shaft')(lambda:shaft(True))
def ropes(lo=False): [tube('steel',[(x,3.4,-1.02),(x,3.4,8.)],.022,3,cap=False) for x in(-.12,-.04,.04,.12)]
piece('ropes',.3,.1,8.6,body=())(ropes); far('ropes')(lambda:ropes(True))
def cage(k,z,L):   # a cage with its folding gate: twelve uprights and the strips between
    c=LX[k]; put('liftcar',c,4.42,z); i=len(INST['liftcar'])-1; x0=c-2.2; [put('gbar',x0+.4*q,4.42+5.75,z) for q in range(12)]; put('glat',x0,4.42+5.75,z); L['cars'].append(dict(k=k,x=c,y=4.42,z=z,i=i,b=len(INST['gbar'])-12,l=len(INST['glat'])-1))
def ways(zs,zb,zl,e=48.):   # the three ways from top to bottom, with their ropes; the page shows ropes only above a cage
    L=[]
    for k,c in enumerate(LX):
        for z in zs: put('shaft',c,3.9,z); put('ropes',c,3.9,z); L.append(dict(k=k,z=z,i=len(INST['ropes'])-1))
        [lamp(c,7.4,z,e,(1,.86,.68),.3) for z in zl]   # e: this room is shown at exposure 1, the hall on D Deck at 2.4, so that the light does not jump on the way down
        KEEP.add(CID[0]); add('shaft',[(c-3.05,3.9,zb),(c+3.05,3.9,zb),(c+3.05,10.45,zb),(c-3.05,10.45,zb)],[(0,1,2,3)],[[(0,0)]*4])
    return L
def lining(z0,z1,aw,sp):   # the inside of the front, seen from a cage on its way: plain plating round each opening, facing aft
    y=10.45
    for c in LX:
        P=[(c-3.05,z0),(c-aw,z0)]; Q=lambda *V:(KEEP.add(CID[0]),add('shaft',[(a,y,b) for a,b in V],[tuple(range(len(V)))],[[(0,0)]*len(V)]))
        for a,b in((c-3.05,c-aw),(c+aw,c+3.05)): Q((a,z0),(b,z0),(b,z1),(a,z1))
        A_=[(c-aw*math.cos(t),z0+sp+aw*math.sin(t)) for t in np.linspace(0,pi,15)]
        for (a,u),(b,v) in zip(A_,A_[1:]): Q((a,u),(b,v),(b,z1),(a,z1))
def landing(name,z0,aw,F_gate):   # both gate leaves of the three lifts on one deck; the page opens those that have a cage behind them
    L=[]
    for k,c in enumerate(LX):
        for a in(-1,1): piece_(name); swing(name,c+a*F_gate,TF-.38,z0,180. if a>0 else 0.,F_gate,-a); DOORS[-1]['sl']=F_gate-.03
        L.append(dict(k=k,x=c,y=TF-.38,z=z0,w=aw*2,sw=[len(DOORS)-2,len(DOORS)-1]))
    return L
def pit(c,y,z1,z0):   # the way goes on down: dark plating below the gate, so that nobody looks under it into the hall behind
    [quad('shaft',P,[(0,0),(1,0),(1,1),(0,1)]) for P in([(c-3.05,y,z0),(c+3.05,y,z0),(c+3.05,y,z1),(c-3.05,y,z1)],[(c-3.05,y,z0),(c-3.05,y+7,z0),(c-3.05,y+7,z1),(c-3.05,y,z1)],[(c+3.05,y,z0),(c+3.05,y+7,z0),(c+3.05,y+7,z1),(c+3.05,y,z1)],[(c-3.05,y,z0),(c+3.05,y,z0),(c+3.05,y+7,z0),(c-3.05,y+7,z0)])]
# one cage waits here, one on C Deck; the middle one is down on D Deck, as in Fig. 74 (rooms/dlobby.py). All three are drawn in both rooms, for they run past from one into the other
LIFTS=dict(cars=[],gates=[],ropes=[],decks=[['A',0.],['B',-9.],['C',-18.],['D',-28.5],['E',-37.5]],over=dict(to='dlobby',dz=28.5,z=-23.6))
for k,z in((0,0.),(2,-18.),(1,-28.5)): cage(k,z,LIFTS)
LIFTS['ropes']=ways((0.,-9.,-18.,-27.,-36.,-45.),-40.5,(8.2,-1.,-10.,-19.,-29.5,-38.5))
for z0,z1,aw,sp in((0.,9.,1.52,4.92),(-9.,0.,1.52,4.92),(-18.,-9.,1.52,4.92),(-28.5,-18.,1.64,5.16),(-37.5,-28.5,1.52,4.92)): lining(z0,z1,aw,sp)
for dk in 'ABC':
    z0,z1=DK[dk]; F=WY(TF,1); xs=[-TX]+[v for c in LX for v in(c-1.9,c+1.9)]+[TX]; h=6.72
    for c in LX: arnd(F,arch(c,z0,AW,AS,14),c-1.9,c+1.9,z0,z0+h,0)
    [rect('oakw',F,a,b,z0,z0+h,turn=True) for a,b in zip(xs[::2],xs[1::2])]; rect('oakw',F,-TX,TX,z0+h,z1,turn=True)
    BN['friezeband'](F,-TX+.1,TX-.1,z1-.64); put('liftfront',0.,TF,z0); LIFTS['gates']+=landing('gate',z0,AW,1.50)
    for c in LX: plate('tread',z0+.006,R(c-AW,c+AW,10.40,TF),lambda x,y:(x/3,y/3))
# ---------------- lamps: a bowl of strung glass beads in a gilt frame on the Boat Deck and A Deck, a cut glass bowl in a gilt rim below them (both seen on the wreck)
def beadlamp():
    L_=BN['LAMPS']; BN['light'](0,0,-.21); L_.clear(); lathe('gilt',[(0,0),(.17,0),(.18,-.035),(.13,-.065),(.06,-.085),(.05,-.24)],(0,0,0),16); [ball('gilt',(.47*math.cos(a),.47*math.sin(a),-.395),.036,n=3,m=6) for a in np.arange(4)*pi/2+pi/4]
def beadfar(): lathe('gilt',[(.17,0),(.06,-.08),(.06,-.32),(.46,-.41),(.47,-.48),(.42,-.50)],(0,0,0),8); lathe('bead',[(.43,-.49),(.40,-.66),(.26,-.83),(0,-.91)],(0,0,0),8); ball('gilt',(0,0,-.96),.055,n=2,m=4)
def cutlamp(lo=False):
    n=8 if lo else 16; lathe('gilt',[(.15,0),(.17,-.05),(.07,-.09),(.07,-.18),(.30,-.23),(.44,-.26),(.47,-.32),(.42,-.36)] if not lo else [(.15,0),(.07,-.12),(.46,-.26),(.42,-.36)],(0,0,0),n); pr=[(.42*math.cos(a),-.34-.36*math.sin(a)) for a in np.linspace(0,1.5,3 if lo else 6)]; lathe('bulb',[(a*.80,b+.02) for a,b in pr],(0,0,0),n)
    if lo: return
    m=16; K=[(.44*math.cos(a),-.34-.38*math.sin(a)) for a in np.linspace(0,1.30,6)]   # cut lozenges: a net of prisms over the bowl
    for i,((q0,z0),(q1,z1)) in enumerate(zip(K,K[1:])):
        for j in range(m): a=2*pi*(j+.5*(i%2))/m; b=pi/m; p=lambda t,q,z:(q*math.cos(t),q*math.sin(t),z); add('cutg',[p(a-b*.92,q0*.99,z0),p(a+b*.92,q0*.99,z0),p(a+b*.92,q1*.99,z1),p(a-b*.92,q1*.99,z1),p(a,(q0+q1)/2*1.085,(z0+z1)/2-.012)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0)]*3]*4)
    for a in np.arange(8)*pi/4: tube('gilt',[((q+.012)*math.cos(a),(q+.012)*math.sin(a),z) for q,z in K+[(.05,-.73)]],.010,3,cap=False)
    lathe('gilt',[(.09,-.70),(.10,-.73),(.05,-.76),(.05,-.80),(0,-.83)],(0,0,0),10)
NM.update(crystal='bead',lampglow='bulb'); COL,COL2=(1,.77,.50),(1,.81,.58)
def bowl(name,x,y,z,e): put(name,x,y,z); lamp(x,y,z-(1.32 if name=='gl_bead' else 1.15),e,COL if name=='gl_bead' else COL2,.45)   # e: how much it gives; the dark oak round the lifts and below the dome swallows more
piece('gl_bead',.95,.95,.8,body=(),src='beaded bowls: Rau 1911, wreck')(beadlamp); far('gl_bead')(beadfar); piece('gl_cut',.95,.95,.85,body=(),src='cut glass bowls: Fig. 74, wreck')(cutlamp); far('gl_cut')(lambda:cutlamp(True))
from furn import _build as _b0
piece_('gl_bead'); rename('i_gl_bead'); rename('i_gl_bead~')
YL_=(-1.25,-7.7,-14.,-19.8); LB=[(s*x,y) for s in(-1,1) for x in(13.2,16.9) for y in YL_+(-26.1,)]+[(s*24.2,y) for s in(-1,1) for y in YL_+(-26.1,)]+[(s*8.2,.65) for s in(-1,1)]+[(s*7.7,-21.6) for s in(-1,1)]+[(s*4.9,-26.2) for s in(-1,1)]
LA=[(s*x,y) for s in(-1,1) for x in(12.5,16.7) for y in YL_]+[(s*25.3,y) for s in(-1,1) for y in YL_[:3]+(-25.,)]+[(s*7.,-22.4) for s in(-1,1)]+[(s*16.1,-25.2) for s in(-1,1)]+[(0,-25.8)]
for x,y in LB: bowl('gl_bead',x,y,18.95,57)
for x,y in LA: bowl('gl_bead',x,y,8.95,64 if abs(x)<15 and y>-21 else 100)
for x,y in[(c,15.8) for c in LX]+[(s*14.7,9.6) for s in(-1,1)]: bowl('gl_bead',x,y,8.95,215)
for z,xs,ya in((-.6,(-27.,27.),-28.1),(-9.6,(-27.85,32.7),-29.8)):
    yf=3. if z>-5 else -.4; Y=np.linspace(yf,ya,5)
    for X in xs:
        s=1 if X>0 else -1; w=(abs(X)-10.6)/2; [bowl('gl_cut',s*(10.6+w*(i+.5)),(a+b)/2,z,150) for i in(0,1) for a,b in zip(Y,Y[1:])]; [bowl('gl_cut',s*(14.75 if z>-5 else 16.9),y,z,205) for y in(8.,17.5)]; bowl('gl_cut',s*5.,-21.6,z,150)
    for c in LX: bowl('gl_cut',c,16.3,z,205)
for n,z in(('gl_bead',5.571),('gl_cut',-3.762),('gl_cut',-12.762)): bowl(n,0.,.45,z,58)   # one under each half landing: Rau's photograph of the reception room shows such a lamp in this place, below the last landing
lamp(0,-10.4,19.55,3100,(.93,.97,1.),14.,'AREA',h=18.,to=(0,-10.4,0))   # daylight through the dome, over and above what the drawn glass gives
lamp(0,-4.5,-18.95,500,(1,.84,.62),19.6,'AREA',h=15.4,to=(0,-4.5,0))   # what the bright reception room sends up through the opening in the floor of C Deck
# ---------------- the cherub with the torch (Titanic's was on A Deck, at the foot of the stairs), on the centre post
def cherub():
    f=HERE+'/raw/stairs2_cherub58.npz'
    if not os.path.exists(f):
        import cherub as CH; V,Fc,cup=CH.make(.0105); out={}
        for n,ratio in(('a',58000),('b',9000)):
            me=bpy.data.meshes.new('ch'); me.from_pydata(V.tolist(),[],Fc); me.validate(); o=bpy.data.objects.new('ch',me); bpy.context.scene.collection.objects.link(o); m=o.modifiers.new('s','SMOOTH'); m.factor=.5; m.iterations=1; m=o.modifiers.new('d','DECIMATE'); m.ratio=ratio/max(1,2*len(Fc)); bpy.context.view_layer.update(); ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); e=bpy.data.meshes.new_from_object(ev); e.calc_loop_triangles(); out[n+'v']=np.array([v.co[:] for v in e.vertices],'f4'); out[n+'f']=np.array([t.vertices[:] for t in e.loop_triangles],'i4'); bpy.data.objects.remove(o)
        os.makedirs(HERE+'/raw',exist_ok=True); np.savez(f,cup=np.array(cup,float),**out)
    J=np.load(f); return J
CHB=cherub() if hasattr(bpy,'data') else None; bz=r+3.54-.33
if CHB is not None:
    cup=CHB['cup']
    def figure(k,lo): add('bronze',CHB[k+'v'],[tuple(int(i) for i in t) for t in CHB[k+'f']],[[(0,0)]*3]*len(CHB[k+'f'])); lathe('gilt',[(0,-.06),(.20,-.06),(.225,-.03),(.225,.02),(.20,.045),(0,.045)],cup,12 if lo else 32)
    piece('cherub',1.2,1.2,3.6,body=())(lambda:figure('a',False)); far('cherub')(lambda:figure('b',True)); put('cherub',0.,-16.1+SY,bz); TX_,TY_,TZ_=cup[0],-16.1+SY+cup[1],bz+cup[2]
    fz=np.linspace(0,1,22); grid('bulb',[[(TX_+q*math.cos(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),TY_+q*math.sin(a+1.6*t)*(1+(.10+.10*t)*math.sin(5*a+4*t)+.05*math.sin(9*a-7*t)),TZ_+.04+.80*t) for t,q in((t,.285*math.sin(pi*min(1,.30+.70*t))**.95*(1-.38*t)+.004) for t in fz)] for a in np.linspace(0,2*pi,49)],[[(0,0)]*22]*49); lamp(TX_,TY_,TZ_+.35,42,COL,.2)
# ---------------- columns, seats, piano, letters
for s in(-1,1):
    for y in(-8.7,-18.4): pedestal(s*20.2,y-SY,9.5,13.1,.42); column(s*20.2,y-SY,13.1,18.35)          # Boat Deck, under the second beam (Rau)
    for x in(10.,4.05): pedestal(s*x,-23.8-SY,0.,3.23,.36); column(s*x,-23.8-SY,3.23,8.40)             # A Deck, under the cross beam (Fig. 73; place: Rau's photograph of A Deck)
    pedestal(s*10.5,-24.4-SY,9.5,13.1,.42); column(s*10.5,-24.4-SY,13.1,18.15)                          # Boat Deck, the pair aft of the well (Rau)
for g in[k[0] for k in list(ACC) if k[1] in NM and k[0].startswith('i_')]: rename(g)
def case(lo=False):   # low case with slats that stands against the columns of the Boat Deck in Rau's photograph. What was in it is a guess: a heater
    box('soak',-.95,.95,0,.80,3.55,3.80,grain='x'); box('soak',-.88,.88,.04,.74,0,.42,grain='x',skip='-z'); box('soak',-.88,.88,.04,.74,3.30,3.55,grain='x'); [box('soak',*sorted((s*.88,s*.70)),.04,.74,.42,3.30,grain='z') for s in(-1,1)]; quad('dark',[(-.7,.55,.42),(.7,.55,.42),(.7,.55,3.3),(-.7,.55,3.3)],[(0,0)]*4); quad('soak',[(-.88,.05,.42),(.88,.05,.42),(.88,.05,3.3),(-.88,.05,3.3)],[(0,0),(0,.44),(.72,.44),(.72,0)])
    n=9
    for k in range(n): x=-.62+k*1.24/(n-1); box('soak',x-.045,x+.045,.66,.72,.42,3.30,grain='z') if not lo or k%2==0 else None
piece('case',1.9,.8,3.8,src='form: Rau, Boat Deck, 1911')(case); far('case')(lambda:case(True)); [put('case',s*20.2,y+.52,9.5) for s in(-1,1) for y in(-8.7,-18.4)]
S5=(.5,.5)
def sofa(L,lo=False,loose=2):   # settee in plain blue rep: rolled arms, low straight back, short turned feet (form: Rau and Fig. 73; colour: the company's own picture)
    h=L/2; a=h-.42; F=lambda u,v,d:(u,d,v); rect('seat',F,-h+.05,h-.05,.40,1.05,2.18,sc=S5); n=max(2,round(2*a/2.05)); e=np.linspace(-a,a,n+1)
    for p,q in zip(e,e[1:]): cushion('seat',rbox(p+.01,q-.01,.60,2.30,.14,2 if lo else 4,0.,3 if lo else 6),1.03,1.52,crown=.09,S=S5,off=(p,0),lo=lo,soft=.07)
    bk=lambda u,v,d:(u,.72-.16*(v-1.4)/1.4+d,v); [pad('seat',bk,np.linspace(p,q,3 if lo else 9),1.40,2.80,S5,.12,6,lo=lo) for p,q in zip(e,e[1:])]
    def roll(P,x0,x1): grid('seat',[[(x,y,z) for y,z in P] for x in(x0,x1)],[[(x/.5,i*.18) for i in range(len(P))] for x in(x0,x1)])
    t=np.linspace(-.35*pi,pi*1.0,5 if lo else 12); roll([(.40+.19*math.cos(b),2.82+.19*math.sin(b)) for b in t]+[(.05,2.6),(.05,.4)],-a-.1,a+.1)
    B_=[(.40+.19*math.cos(b),2.82+.19*math.sin(b)) for b in t]+[(.05,2.6),(.05,.9),(.76,.9),(.69,1.4),(.55,2.66)]; q_=a+.1; rect('seat',lambda u,v,d:(u,.69-.16*(v-1.4)/1.4+d,v),-q_,q_,1.0,2.74,sc=S5); [add('seat',[(s*q_,y,z) for y,z in B_],[tuple(range(len(B_)))],[[(y/.5,z/.5) for y,z in B_]]) for s in(-1,1)]
    for s in(-1,1):   # arms: a roll that leans outward, closed at the front with a flat scroll
        R0=[(a-.02,1.0),(a-.02,1.95)]+[(a+.22+.24*math.cos(b),2.06+.24*math.sin(b)) for b in np.linspace(pi,-.30*pi,5 if lo else 13)]+[(h-.02,1.6),(h-.02,.40)]; G=[[(s*x,y,z) for x,z in R0] for y in(.05,2.22)]; grid('seat',G,[[(i*.25,y/.5) for i in range(len(R0))] for y in(.05,2.22)]); add('seat',[(s*x,2.22,z) for x,z in R0],[tuple(range(len(R0)))],[[(x/.5,z/.5) for x,z in R0]])
        if not lo: cord('cordg',[(s*x,2.225,z) for x,z in R0],.018)
    [lathe('soak_d',[(.10,.42),(.12,.34),(.07,.26),(.10,.14),(.06,.08)],(x,y,0),4 if lo else 10) for x in(-h+.25,h-.25) for y in(.3,2.0)]; [lathe('sbrass',[(.05,.10),(.07,.05),(.05,0)],(x,y,0),4 if lo else 8) for x in(-h+.25,h-.25) for y in(.3,2.0)]
    for s in(-1,1)[:loose]:   # the square cushions that lie at both ends
        c0,s0=math.cos(1.22),math.sin(1.22); turn_=.30*s; ct,st=math.cos(turn_),math.sin(turn_)
        def P(x,y,z,s=s): y1=.86-y*c0*.55+z*s0; z1=1.55+y*s0+z*c0*.55; X=x*ct-(y1-.9)*st; Y=.9+x*st+(y1-.9)*ct; return(s*(a-.82)+X,Y,z1)
        cushion('hidc',rbox(-.76,.76,0.,1.45,.10,2 if lo else 3,0.,3 if lo else 6),0.,.30,F=P,crown=.14,S=S5,pipe='cordg',lo=lo,under=True,soft=.10)
for n,L in(('set5',5.2),('set6',6.4),('set7',7.2),('set9',9.2)): piece(n,L,2.4,2.95,src='Rau 1911, Fig. 73, company picture')(lambda L=L:sofa(L)); far(n)(lambda L=L:sofa(L,True))
def wchair(lo=False,name='chairw',wing=False):   # padded cane tub chair, band for band after two chairs that stand clear in Rau's photograph; wing=True is the tall winged one that stands by the sofa
    sm=lambda q:(lambda q:q*q*(3-2*q))(min(1,max(0,q))); T0=2.45; T=np.linspace(-T0,T0,13 if lo else 37); sq=lambda c:math.copysign(abs(c)**.55,c); base=lambda t,k=1.:(1.0*k*sq(math.sin(t)),-.96*k*sq(math.cos(t)))
    hb,ha=(3.62,2.12) if wing else (2.58,2.08); up=lambda t:sm((1.52-abs(t))/(.42 if wing else .62)); hh=lambda t:ha+(hb-.15-ha)*up(t)+.15*math.exp(-(t/.50)**2)-(.05*sm((abs(t)-1.9)/.5)); W=lambda t,v,k=1.:(*base(t,k*(.93+.07*min(1,v/2))),v)
    ln=lambda f,k=1.,ts=T:[W(t,f(t),k) for t in ts]; C_=lambda v:(lambda t:v); ZB,ZN,ZP,Z1,Z2=.53,.77,1.05,1.33,1.52; a1=lambda t:hh(t)-.12-.08*up(t); a2=lambda t:hh(t)-.29-.12*up(t); x_,y_=abs(base(T0)[0]),base(T0)[1]
    rl=lambda f,r=.020,seg=6,k=1.,m='cr',ts=T,**q:crail(m,ln(f,k,ts),r,seg,**q)
    if lo: cpanel('cw',ln(lambda t:hh(t)-.05),ln(C_(ZN)),n=2); cpanel('cn',ln(C_(ZN)),ln(C_(ZB)),(.376,.376)); crail('cp',ln(hh),.075,4,.5); cpanel('hidc',ln(lambda t:hh(t)-.06,.90),ln(C_(1.2),.86),(.667,1.0)); crail('cr',ln(C_(ZB)),.045,4); crail('cp',ln(C_(ZP),1.01),.032,3,.5)
    else:
        cpanel('cw',ln(lambda t:hh(t)-.03),ln(a1),n=2); rl(a1); rl(a2,.022); rl(C_(Z2)); cpanel('cn',ln(C_(Z2)),ln(C_(Z1)),(.376,.376)); rl(C_(Z1)); cpanel('cw',ln(C_(Z1)),ln(C_(ZP)),n=2); rl(C_(ZP),.030,7,1.006,'cp',rep=.5); cpanel('cw',ln(C_(ZP)),ln(C_(ZN)),n=2); rl(C_(ZN)); cpanel('cn',ln(C_(ZN)),ln(C_(ZB)),(.376,.376)); rl(C_(ZB),.040,8)
        for t0,t1,m in((-T0,-2.14,'cn'),(-2.14,-1.60,'cw'),(-1.60,-1.36,'cn'),(-1.36,-.98,'cn'),(-.98,.98,'cw'),(.98,1.36,'cn'),(1.36,1.60,'cn'),(1.60,2.14,'cw'),(2.14,T0,'cn')):   # open net beside every post, close weave between; above it the linked band
            ts=np.linspace(t0,t1,max(3,round((t1-t0)*8))); cpanel(m,ln(a2,1.,ts),ln(C_(Z2),1.,ts),(.5,.5) if m=='cw' else (.376,.376),n=3); cpanel('cl' if m=='cw' else 'cn',ln(a1,1.,ts),ln(a2,1.,ts),(.47,1.) if m=='cw' else (.376,.376),fit=m=='cw')
        for t in(-2.14,-1.60,-.98,.98,1.60,2.14): crail('cr',[W(t,v,1.004) for v in np.linspace(Z1,a1(t),4)],.017,5)
        e_=lambda q:[(q[0],q[1]+.05,q[2]-.03),(q[0],q[1]+.075,q[2]-.13),(q[0],q[1]+.045,q[2]-.30)]; R_=ln(hh); crail('cp',e_(R_[0])[::-1]+R_+e_(R_[-1]),[.030,.060,.076]+[.078]*len(R_)+[.076,.060,.030],10,.5,.80)   # plaited top rail
        for t in(-T0+.02,-1.36,1.36,T0-.02): crail('cr',[W(t,v,1.005) for v in np.linspace(.50,hh(t)-.04,6)],.046,7)
        # inside: a padded strip under the rail, the linked band, then padded panels between stiles of open net
        i0=lambda t:hh(t)-.21-.09*up(t); i1=lambda t:i0(t)-.19; TI=np.linspace(-T0+.09,T0-.09,35); pad('hidc',lambda u,v,d:W(u,v,.905-d),TI,i0,lambda t:hh(t)-.05,(.667,1.),.05,4,off=(0,.2)); cpanel('cl',ln(i0,.905,TI),ln(i1,.900,TI),(.47,1.),fit=True); [crail('cr',ln(f,.900,TI),.022,6) for f in(i0,i1)]
        for s in(-1,1):
            for q0,q1 in((.92,1.42),(2.12,T0-.06)): ts=np.linspace(q0,q1,6)*s; cpanel('cn',ln(i1,.90,ts),ln(C_(1.36),.89,ts),(.376,.376)); [crail('cr',[W(s*t,v,.895) for v in np.linspace(1.36,i1(t),4)],.019,5) for t in(q0,q1)]
            ts=np.linspace(1.42,2.12,9); pad('hidc',lambda u,v,d:W(u,v,.900-d),ts*s if s>0 else -ts[::-1],1.34,i1,(.667,1.),.055,4)
        pad('hidc',lambda u,v,d:W(u,v,.895-d),np.linspace(-.92,.92,15),1.34,i1,(.667,1.),.10,6,pipe='cordg')
    # the front below the seat: plaited edge, close weave, open net
    fr=lambda v,k=0.:[(-x_,y_,v),(0,y_+.012+k,v),(x_,y_,v)]
    if lo: cpanel('cw',fr(ZP),fr(ZN)); cpanel('cn',fr(ZN),fr(ZB),(.376,.376))
    else: cpanel('cw',fr(ZP),fr(ZN)); cpanel('cn',fr(ZN),fr(ZB),(.376,.376)); crail('cr',fr(ZN),.020,6)
    crail('cp',fr(ZP+.01,.01),.040,4 if lo else 8,.5); crail('cr',fr(ZB),.040,4 if lo else 7)
    # the squab: a thick cushion shaped to the seat, corded round both edges
    O=[(p[0]*.865,p[1]*.865) for p in(base(t) for t in np.linspace(-T0+.12,T0-.12,8 if lo else 22))]+([(x_*.80,y_+.03),(-x_*.80,y_+.03)] if lo else [(x_*.84,y_-.02),(x_*.66,y_+.05),(x_*.22,y_+.07),(-x_*.22,y_+.07),(-x_*.66,y_+.05),(-x_*.84,y_-.02)]); cushion('hidc',O,1.08,1.40,crown=.10,S=(.667,1.),pipe='cordg',pr=.017,lo=lo,soft=.06)
    # legs wound with cane, small brass castors, bent brackets under the frame
    for t in(-T0+.02,-1.36,1.36,T0-.02):
        u,d=W(t,.5,1.005)[:2]; u1,d1=u*1.03,d*1.03; crail('cr',[(u,d,.56),(u1,d1,.30),(u1,d1,.11)],[.058,.060,.040],4 if lo else 8)
        if lo: continue
        lathe('sbrass',[(.026,.125),(.036,.105),(.034,.085),(.014,.075)],(u1,d1,0),8); grid('sbrass',[[(u1+.030*math.cos(a)*q,d1+.012+e*.012,.040+.040*math.sin(a)*q) for e,q in((-1,0),(-1,1),(1,1),(1,0))] for a in np.linspace(0,2*pi,9)],[[(0,0)]*4]*9)
        for vx,vy in((-math.copysign(1,u),0),(0,-math.copysign(1,d))): crail('cr',crom([(u1,d1,.24),(u1+vx*.055,d1+vy*.055,.37),(u1+vx*.16,d1+vy*.16,.475),(u1+vx*.34,d1+vy*.34,.505)],3),.024,5)
def tub(lo=False): wchair(lo)   # by Van Vliet, The Hague: the same chair as in the reception room, with the blue cushions of these halls
piece('tub',2.1,2.1,2.75,body=[(-1.,1.,-1.,.95,0,2.6)],src='maker: Dutch newspapers 1911; form: Rau')(tub); far('tub')(lambda:tub(True))
def piano(lo=False):   # upright piano. The plan of 1911 marks one here; its case is a guess
    F=lambda u,v,d:(u,d,v); m='soak'; box(m,-2.5,2.5,.05,1.15,.25,4.30,grain='z',skip='-y'); box(m,-2.62,2.62,0,1.32,4.30,4.44,grain='x'); box(m,-2.5,2.5,1.0,2.15,2.02,2.20,grain='x'); box(m,-2.5,2.5,1.12,1.32,2.20,2.78,grain='x'); [box(m,*sorted((s*2.5,s*2.28)),1.1,2.15,2.2,2.62,grain='y') for s in(-1,1)]; box(m,-2.55,2.55,.05,1.30,0,.28,grain='x',skip='-z'); rect('ivory',lambda u,v,d:(u,v,2.20+d),-2.28,2.28,1.32,2.02,.09); quad('ivory',[(-2.28,2.02,2.2),(2.28,2.02,2.2),(2.28,2.02,2.29),(-2.28,2.02,2.29)],[(0,0)]*4); box('ebony',-2.28,2.28,1.32,1.62,2.29,2.33) if lo else None
    [lathe(m,[(.13,0),(.15,.12),(.08,.25),(.13,.8),(.10,1.6),(.16,1.85),(.16,2.02)],(s*2.3,2.0,0),4 if lo else 12) for s in(-1,1)]
    if lo: return
    w=4.56/52
    for k in range(52):   # the black keys, by twos and threes from the A at the bottom
        if(k+5)%7 in(0,1,3,4,5) and k<51: box('ebony',-2.28+(k+1)*w-.022,-2.28+(k+1)*w+.022,1.32,1.72,2.29,2.33,skip='-z')
        if k: quad('dark',[(-2.28+k*w-.003,1.32,2.2915),(-2.28+k*w+.003,1.32,2.2915),(-2.28+k*w+.003,2.02,2.2915),(-2.28+k*w-.003,2.02,2.2915)],[(0,0)]*4)
    G=lambda d0:(lambda u,v,d:(u,d0+d,v)); [raised(G(1.15),a,b,2.98,4.12) for a,b in((-2.32,-.95),(-.80,.80),(.95,2.32))]; [raised(G(1.15),a,b,.45,1.85) for a,b in((-2.32,-.05),(.05,2.32))]; [tube('sbrass',[(x,1.15,.12),(x,1.45,.10),(x,1.62,.07)],.03,6) for x in(-.18,.18)]; box(m,-.95,.95,1.20,1.34,2.90,2.96,grain='x')
piece('piano',5.2,2.2,4.45,src='place: first class plan, December 1911')(piano); far('piano')(lambda:piano(True)); put('piano',-26.05,1.45,9.5,-135.)
piece('pstool',1.3,1.3,1.7,body=[(-.6,.6,-.6,.6,0,1.7)])(lambda:(lathe('soak',[(.62,0),(.60,.08),(.18,.22),(.12,.5),(.16,1.0),(.12,1.35),(.60,1.42),(.60,1.52)],(0,0,0),20),lathe('seat',[(.60,1.50),(.61,1.60),(.50,1.72),(0,1.76)],(0,0,0),20))); far('pstool')(lambda:lathe('soak',[(.6,0),(.14,.22),(.14,1.35),(.6,1.45),(.55,1.7),(0,1.75)],(0,0,0),7)); put('pstool',-23.75,-.85,9.5)
# where the seats stood: Titanic's first class plan of December 1911
for n,x,y,z,d in[('set5',-25.0,-21.55,9.5,0),('set6',-17.7,-27.8,9.5,0),('set6',-27.8,-8.85,9.5,-90),('set7',16.3,-27.8,9.5,0),('set5',24.7,-22.25,9.5,0),('set6',27.8,-9.7,9.5,90),
    ('set5',-24.7,-21.25,0,0),('set5',24.7,-21.25,0,0),('set6',-17.8,-28.1,0,0),('set6',-22.9,4.2,0,180),('set6',22.9,4.2,0,180),('set6',.6,-28.1,0,0),('set6',.25,20.4,0,180),
    ('set7',-20.3,-27.9,-9,0),('set7',20.3,-27.9,-9,0),('set7',-.35,-29.1,-9,0),('set7',-22.9,2.8,-9,180),('set7',22.9,2.8,-9,180),('set6',.65,21.5,-9,180),
    ('set7',-17.65,-29.6,-18,0),('set9',.4,-29.6,-18,0),('set9',16.6,-29.6,-18,0)]: put(n,x,y,z,d)
for x,y,z,d in[(-20.7,1.9,9.5,176),(-16.9,1.9,9.5,184),(17.2,1.9,9.5,178),(21.3,1.9,9.5,186),(26.4,-3.3,9.5,92),(-25.7,-9.0,0,-84),(-25.7,-3.05,0,-95),(25.7,-9.0,0,96),(25.7,-3.05,0,85),(-6.5,-26.7,0,-4),(7.1,-26.7,0,5),(-8.2,19.1,0,176),(-5.95,19.0,0,183),(-3.75,19.1,0,180),(4.55,19.1,0,177),(6.9,19.0,0,184),(9.2,19.1,0,180),
    (-6.1,-27.7,-9,3),(5.9,-27.7,-9,-4),(-25.3,-15.4,-9,-88),(-25.3,-10.2,-9,-94),(25.3,-15.4,-9,91),(25.3,-10.2,-9,87),(-8.0,20.1,-9,178),(8.4,20.1,-9,183),(-9.6,19.7,-18,180),(-6.,19.7,-18,176),(-2.75,19.7,-18,184),(1.8,19.7,-18,180),(5.2,19.7,-18,177),(8.5,19.7,-18,185),(-7.1,-28.2,-18,4),(7.0,-28.2,-18,-3)]: put('tub',x,y,z,d)
LET=dict(A=[[(0,0),(.5,1),(1,0)],[(.2,.38),(.8,.38)]],B=[[(0,0),(0,1),(.7,1),(.9,.76),(.7,.53),(0,.53)],[(.7,.53),(1,.27),(.75,0),(0,0)]],C=[[(1,.82),(.72,1),(.3,1),(0,.7),(0,.3),(.3,0),(.72,0),(1,.18)]],D=[[(0,0),(0,1),(.6,1),(1,.68),(1,.32),(.6,0),(0,0)]],E=[[(1,0),(0,0),(0,1),(1,1)],[(0,.52),(.8,.52)]],K=[[(0,0),(0,1)],[(1,1),(0,.42)],[(.32,.60),(1,0)]],O=[[(.3,0),(0,.3),(0,.7),(.3,1),(.7,1),(1,.7),(1,.3),(.7,0),(.3,0)]],T=[[(0,1),(1,1)],[(.5,1),(.5,0)]])
def letters(F,t,u,v,h=.40):   # separate brass letters let into the oak (seen on the wreck: A DECK). Where on the wall is a guess
    w=h*.68; g=h*.30; n=sum(.6*w if c==' ' else w+g for c in t)-g; x=u-n/2
    for c in t:
        for P in LET.get(c,()): [slabline(F,(x+a*w,v+b*h),(x+c_*w,v+d_*h),h*.13) for (a,b),(c_,d_) in zip(P,P[1:])]
        x+=.6*w if c==' ' else w+g
def slabline(F,p,q,t,d=.035):
    L=math.hypot(q[0]-p[0],q[1]-p[1]); a=((q[0]-p[0])/L*t/2,(q[1]-p[1])/L*t/2); n=(-a[1],a[0]); C=[(p[0]-a[0]-n[0],p[1]-a[1]-n[1]),(q[0]+a[0]-n[0],q[1]+a[1]-n[1]),(q[0]+a[0]+n[0],q[1]+a[1]+n[1]),(p[0]-a[0]+n[0],p[1]-a[1]+n[1])]; add('sbrass',[F(*c,d) for c in C]+[F(*c,0) for c in C],[(0,1,2,3),(0,4,5,1),(1,5,6,2),(2,6,7,3),(3,7,4,0)],[[(0,0)]*4]*5)
for k,t in(('A','A DECK'),('B','B DECK'),('C','C DECK')): z=DK[k][0]; [letters(F,t,5.2,z+5.55) for F in(WX(TX,1),lambda u,v,d:(-TX-d,10.4-u,v))]
def flag():   # the small white plate beside the lifts, black letters: ELEV can be read in Rau's photograph of A Deck, the rest stands behind a column. On the port side, and on B and C Decks, it is a guess
    uv=[(0,0),(1,0),(1,1),(0,1)]; quad('elev',[(0,-.012,0),(.78,-.012,0),(.78,-.012,.23),(0,-.012,.23)],uv); quad('elev',[(.78,.012,0),(0,.012,0),(0,.012,.23),(.78,.012,.23)],uv); box('sbrass',-.03,.80,-.014,.014,.23,.25)
piece('flag',.8,.06,.3,body=())(flag); [put('flag',x,3.6,z+7.85) for z in(0,-9.,-18.) for x in(TX+.04,-TX-.82)]
# ---------------- openings between decks, and standing places from which every surface must look right
PORTALS.append(dict(c=[0.,-3.35,-18.],u=[0.,1.],n=[0.,0.,1.],w=20.,h=13.5,to='recep',k='well'))
# the reception room draws the flight that goes on down from the last landing (14 risers of 6 in, 12 in deep, from y -2.6). Its first steps also stand here, unseen, to carry the visitor until the eye has passed the floor of C Deck
for j in range(1,11):
    SOLID.append((-4.9,4.9,-1.,.02,-1.2,0.,(0.,-2.6-j+1.,-21.5-.5*j,0.))); [SOLID.append((s*4.9-.14,s*4.9+.14,-1.,.02,0.,3.,(0.,-2.6-j+1.,-21.5-.5*j,0.))) for s in(-1,1)]
E_=[]
for z,P in((9.5,[(s*x,y) for s in(-1,1) for x,y in((15,-2),(15,-9),(15,-16),(15,-24),(24,-3),(24,-12),(24,-19),(25,-25.4),(18.5,-25),(11,-25))]+[(0,-25.5),(5,-26)]),(0.,[(s*x,y) for s in(-1,1) for x,y in((14,0),(14,-7),(14,-15),(14,-24),(24,-1),(24,-8),(24,-16),(25,-25),(16,9),(12.4,17),(6.7,16),(17.4,13.8),(5,-26),(7,-17),(12.4,21.2))]+[(0,-26),(0,-16),(0,16)]),(-9.,[(s*x,y) for s in(-1,1) for x,y in((14,0),(14,-7),(14,-15),(14,-24),(24,-1),(24,-8),(24,-16),(25,-25),(15,9),(15,17),(6.7,17),(5,-27),(7,-17))]+[(0,-26),(0,-16),(0,16)]),(-18.,[(s*x,y) for s in(-1,1) for x,y in((14,-1),(14,-7),(14,-15),(14,-24),(24,-2),(24,-8),(24,-16),(25,-25),(16,9),(16,17),(6.7,17),(5,-27),(7,-17))]+[(0,-26),(0,-16),(0,16),(31,-6),(31,-2),(31,-15),(31,-27)])): E_+=[(x,y,z+5.3) for x,y in P]
E_+=[(x,y,-18+h) for x in(28.5,31.2) for y in(-28,-25,-22,-19,-16,-14.5) for h in(1.6,5.2)]
E_+=[(0,-1.2,r+5.8+3.),(0,-1.2,-3+5.3),(0,-1.2,-12+5.3),(0,-9,14),(0,-9,17),(5,-6,12),(-5,-6,12),(7.2,-.5,12),(-7.2,-.5,12),(0,-20,12),(0,-8,-5),(0,-8,-14),(7.2,1,3),(-7.2,1,3),(7.2,1,-6),(-7.2,1,-6)]
# posts, columns and urns are turned by quarters so that the side that looks to the dome is the lit one, and of every repeated shape the one that is measured stands in ordinary light
for n in[v for v in INST if v[:3] in('col','ped','fin') and v[3:4].isdigit()]:
    g_=lambda p:math.degrees(math.atan2(-6.1-p[1],-p[0])); a0=g_(INST[n][0]); INST[n][:]=[(*p[:3],(round((g_(p)-a0)/90)*90)%360.) for p in INST[n]]
def first(n,x,y,z): P=INST[n]; i=min(range(len(P)),key=lambda i:(P[i][0]-x)**2+(P[i][1]-y)**2+9*(P[i][2]-z)**2); P.insert(0,P.pop(i))
for q in(('pil_BOAT',28,-10,9.5),('pil_A',27.5,-9,0),('pil_B',27,-12,-9),('set5',24.7,-22,9.5),('set6',.6,-28,0),('set7',-.35,-29,-9),('tub',25.7,-9,0),('win_b',28,-13,9.5),('win_a',27.5,-6,0)): first(*q)
# ---------------- which way faces point. Posts, rails, door leaves, lamps and gates are seen from all round, not only from in front: a side is outside when one can look away from it into the open
import kit as KIT
_op=KIT.orient_piece; DIRS=[(x/q,y/q,z/q) for x,y,z in[(1,.13,.21),(-1,.17,.11),(.12,1,.19),(.15,-1,.13),(.11,.16,1),(.17,.12,-1)]+[(a+.07,b*.93,c*.81) for a in(-1,1) for b in(-1,1) for c in(-1,1)] for q in[math.sqrt(x*x+y*y+z*z)]]
def turn_piece(g):
    n=g[2:].rstrip('~')
    if n[:4] in('win_','pil_') or n in('liftfront','liftcar','shaft'): return _op(g)   # these are only ever seen from in front
    V_=KIT.Vector; bt,own=KIT._bvh(grp=g); L=[(k,i) for k,a in ACC.items() if k[0]==g for i in range(len(a['f']))]; VV={k:np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g}; by={}
    for j,c in enumerate(own): by.setdefault(c,[]).append(j)
    rnd=random.Random(3); D=[V_(d) for d in DIRS]
    def tri(j): k,i=L[j]; q=[V_(v) for v in VV[k][list(ACC[k]['f'][i])]]; return [(q[a],q[b],q[c]) for a,b,c in([(0,1,2)] if len(q)==3 else [(0,1,2),(0,2,3)] if len(q)==4 else KIT.tessellate_polygon([q]))]
    def nor(j): k,i=L[j]; q=VV[k][list(ACC[k]['f'][i])]; m=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); l=float(np.linalg.norm(m)); return (m/l if l>1e-12 else m),l/2
    N={}; look=lambda p,m,s:sum(1 for d in D if s*(d[0]*m[0]+d[1]*m[1]+d[2]*m[2])>.12 and bt.ray_cast(p+V_(m)*(s*.004),d)[0] is None)
    def votes(F,k):   # how often the open air is seen from the front and from the back of these faces
        T=[(j,*t,(t[1]-t[0]).cross(t[2]-t[0]).length+1e-9) for j in F for t in tri(j)]; f=b=0
        for j,x,y,z,_ in rnd.choices(T,[t[4] for t in T],k=k):
            r,u=rnd.random()**.5,rnd.random(); p=x*(1-r)+y*(r*(1-u))+z*(r*u); m=N.setdefault(j,nor(j))[0]; f+=look(p,m,1); b+=look(p,m,-1)
        return f,b
    turn=set(); twin=[]
    for c,F in by.items():
        f,b=votes(F,8 if len(F)>1 else 5)
        if len(F)>1 and min(f,b)>.2*max(f,b): S=[([j],votes([j],5)) for j in F] if len(F)<=400 else [(F,votes(F,40))]   # sheets, or sides that do not agree: face by face
        else: S=[(F,(f,b))]
        for q,(f,b) in S:
            if b>f: turn.update(q); f,b=b,f
            if b>=4 and b>.25*f and not M[L[q[0]][0][1]].get('two'): twin+=q
    for j in turn: k,i=L[j]; a=ACC[k]; a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
    old=GRP[0]; GRP[0]=g
    for j in twin:
        if N.setdefault(j,nor(j))[1]>.0006: k,i=L[j]; a=ACC[k]; KIT.TWIN.update((own[j],CID[0])); KEEP.add(CID[0]); n_=N[j][0]*(-.006 if j not in turn else .006); add(k[1],[tuple(v+n_) for v in VV[k][list(a['f'][i])][::-1]],[tuple(range(len(a['f'][i])))],[list(a['uv'][i][::-1])])
    GRP[0]=old; print('TURNED',g,len(turn),'of',len(L),'both sides of',len(twin))
KIT.orient_piece=turn_piece
_probe=KIT.probe_light
def evened(sc,sel,c,Q,K):   # of every post, column, urn and door leaf one copy is measured, and a rail or a shut room may stand against one of its sides. Such a side takes four fifths of what the others got
    import bpy; from mathutils.kdtree import KDTree
    done=0
    for nm in INST:
        round_=nm[:3] in('ped','col','fin') and nm[3:].isdigit(); leaf_=nm[:3]=='dr_'
        if not(round_ or leaf_): continue
        p=INST[nm][0]; th=-math.radians(p[3])
        for tail in('','~'):
            OB=[o for o in bpy.data.objects if o.type=='MESH' and o.name.startswith('I_'+nm+tail+'__') and 'L' in o.data.color_attributes]
            if not OB: continue
            X=[];NN=[];LL=[];at=[0]
            for o in OB:
                me=o.data; n=len(me.loops); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); vi=np.empty(n,'i4'); me.loops.foreach_get('vertex_index',vi); cn=np.empty(n*3,'f4'); me.corner_normals.foreach_get('vector',cn); ca=np.empty(n*4,'f4'); me.color_attributes['L'].data.foreach_get('color',ca)
                X.append(co.reshape(-1,3)[vi]); NN.append(cn.reshape(-1,3)); LL.append(ca.reshape(-1,4)[:,:3]**2); at.append(at[-1]+n)
            X=np.concatenate(X).astype(float)-np.array(p[:3]); NN=np.concatenate(NN).astype(float); LL=np.concatenate(LL).astype(float); spin=lambda A,t:np.c_[A[:,0]*math.cos(t)-A[:,1]*math.sin(t),A[:,0]*math.sin(t)+A[:,1]*math.cos(t),A[:,2]]; X=spin(X,th); NN=spin(NN,th); C=X+NN*.04
            kd=KDTree(len(C)); [kd.insert(q,i) for i,q in enumerate(C)]; kd.balance()
            def there(D):
                out=np.zeros_like(LL)
                for i,q in enumerate(D):
                    _,j,d=kd.find(q)
                    if j is not None and d<.15: out[i]=LL[j]
                return out
            if round_: O=np.stack([there(spin(C,k*pi/2)) for k in(1,2,3)]); I=np.argsort(O.sum(2),0)[1]; best=np.maximum(LL,.8*O[I,np.arange(len(LL))])
            else: ym=(X[:,1].min()+X[:,1].max())/2; D=C.copy(); D[:,1]=2*ym-D[:,1]; best=np.maximum(LL,.88*there(D))
            lum=best.mean(1); md=np.median(lum); k0=0; kd2=KDTree(max(1,int((lum>=.15*md).sum()))); [kd2.insert(C[i],int(i)) for i in np.where(lum>=.15*md)[0]]; kd2.balance()
            for o in OB:   # what lies in the crack under a cap or a base
                for f in o.data.polygons:
                    r_=range(k0+f.loop_start,k0+f.loop_start+f.loop_total)
                    if f.area>.02 and lum[r_[0]:r_[-1]+1].mean()<.15*md:
                        for i in r_: h=[j for _,j,_ in kd2.find_n(C[i],6)]; best[i]=np.maximum(best[i],.55*best[h].mean(0)) if h else best[i]
                k0+=len(o.data.loops)
            done+=int((best.sum(1)>LL.sum(1)*1.02+1e-5).sum())
            for o,a,b in zip(OB,at,at[1:]): o.data.color_attributes['L'].data.foreach_set('color',np.c_[np.sqrt(np.clip(best[a:b],0,1)),np.ones(b-a)].astype('f4').ravel())
    print('EVENED',done,'corners',flush=True); return _probe(sc,sel,c,Q,K)
KIT.probe_light=evened
for (g,m),a in ACC.items():   # plain colours need no place on a picture
    if not M[m]['tex'] and not M[m]['nrm']: a['uv']=[[(0.,0.)]*len(f) for f in a['f']]
VIEWS=dict(a=((8.5,-27.0,5.4),(-.5,-1,6.6),72),b=((19,-25.5,15.),(-3,3,13.4),74),c=((-24,-4,14.9),(10,-14,12.6),74),d=((-17.5,-25,5.2),(4,2,5.2),74),e=((9.,19.4,5.2),(-5,9.6,4.4),76),f=((-24.6,-17,-3.6),(3,-2,-4.6),76),g=((22.,-26.,-12.6),(-3,-1,-13.4),76),h=((20,-3,-12.8),(33,-14,-14.4),70),i=((-15.,1.5,5.3),(-24,-26,4.4),74),j=((0,-26.5,-12.7),(0,0,-10.5),70),k=((25,-1,5.2),(12,14,4.6),74),l=((-23.5,-24.,14.8),(-28,-14,13.4),78),m=((0.,-14,5.4),(0,2,9.5),74),n=((14.5,14,-3.7),(0,10.9,-4.8),78),o=((4.5,-15.,-3.9),(0,3.4,-1.6),70),p=((-7.5,-8.2,15.2),(1.5,-8.2,21.5),80),q=((-6.7,16.2,4.7),(-6.6,8,4.2),62),s=((-14.2,-6.5,4.8),(-6.5,1.,5.4),70),t=((-15.,6.5,-3.4),(-10.5,-1,-4.6),76))
if __name__=='__main__': finish('stairs2',E_,VIEWS,[(0.,-20.5,5.6),(17.,-10.,14.9),(-17.,-8.,-3.4),(17.,-12.,-12.4)],None,res=4096,exposure=1.0,extra=dict(lifts=LIFTS))
