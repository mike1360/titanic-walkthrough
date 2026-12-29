"""Furniture of the first class staterooms. Five sets (mah, oak, wht, sat, wal) drawn by the same joiner's functions, and the small things that stand or hang in every cabin.
Which photograph each set follows, and the grade of every wood, metal, cloth and leather: research/rooms/furn_first.md. Pictures: tex_ff.py. Materials start ff_ (clear glass is the shared material 'pane').
Frame: back on y=0, front towards +y, centred on x=0, feet. Beds and sofas have their head or fixed end at -x."""
from furn import *
sin,cos,pi=math.sin,math.cos,math.pi; rs=np.random.default_rng(1912)
# ================ materials
def wood(n,tex,rough,avg,nrm=None,ns=.5,k='varnish'): mat(n,tex=tex,nrm=nrm,ns=ns,rough=rough,bakecol=avg,web=dict(k=k,sharp=50,cut=2.6))
wood('ff_mahog','ff_mahog.jpg',.24,(.159,.037,.014)); wood('ff_oak','oak.jpg',.42,(.27,.155,.07),'oak_n.png',.6,'wood'); wood('ff_satin','ff_satin.jpg',.27,(.54,.29,.074)); wood('ff_walnut','ff_walnut.jpg',.22,(.144,.07,.027))
mat('ff_white',(.79,.765,.69),.33,web=dict(k='enamel',sharp=50,cut=2.6)); mat('ff_line',(.62,.47,.25),.33,web=dict(k='varnish',cut=4)); mat('ff_dline',(.045,.022,.014),.3,web=dict(k='varnish',cut=4)); mat('ff_dark',(.018,.012,.009),.6,web=dict(k='wood',cut=4)); mat('ff_inside',(.10,.055,.032),.6,web=dict(k='wood',cut=4))
def metal(n,col,rough,**w): mat(n,col,rough,1.,web=dict(k='metal',sharp=60,cut=3.,**w))
metal('ff_gilt',(.74,.52,.22),.36); metal('ff_brass',(.72,.50,.20),.20); metal('ff_nick',(.70,.69,.66),.18); metal('ff_ormolu',(.70,.47,.20),.30); metal('ff_iron',(.055,.052,.05),.45)
mat('ff_mirror',(.70,.72,.72),.02,1.,web=dict(k='mirror',cut=4)); mat('ff_china',(.86,.855,.83),.08,web=dict(k='glaze',sharp=60)); mat('ff_soap',(.72,.62,.42),.5)
mat('ff_marb',tex='c_marble.jpg',rough=.13,bakecol=(.70,.67,.63),web=dict(k='stone',sharp=50)); mat('ff_anne',tex='ff_anne.jpg',rough=.12,bakecol=(.13,.13,.128),web=dict(k='stone',sharp=50))
def cloth(n,tex,rough,avg,k='cloth',**a): w=a.pop('web',{}); mat(n,tex=tex,rough=rough,bakecol=avg,web=dict(k=k,sharp=75,cut=1.7,**w),**a)
cloth('ff_moq','ff_moq.jpg',.93,(.121,.116,.059),'pile',nrm='ff_moq_n.png',ns=.9); cloth('ff_broc','ff_broc.jpg',.55,(.287,.333,.327),two=True); cloth('ff_adam','ff_adam.jpg',.5,(.435,.278,.150)); cloth('ff_ring','ff_ring.jpg',.80,(.389,.379,.312)); cloth('ff_hair','ff_hair.jpg',.42,(.026,.021,.017)); cloth('ff_acan','ff_acan.jpg',.85,(.165,.107,.112),'pile')
cloth('ff_cret','ff_cret.jpg',.9,(.319,.261,.164),'linen',two=True); cloth('ff_curt','ff_cret.jpg',.9,(.319,.261,.164),'linen',two=True); mat('ff_curtl',(.70,.62,.46),.8,two=True,web=dict(k='linen',sharp=75,cut=1.7)); cloth('ff_linen','c_linen.jpg',.88,(.748,.74,.703),'linen',nrm='c_linen_n.png',ns=.8)
mat('ff_spread',(.80,.785,.735),.85,nrm='ff_bed_n.png',ns=1.5,web=dict(k='linen',sharp=80,cut=1.7)); mat('ff_cover',(.76,.70,.58),.8,nrm='c_linen_n.png',ns=.35,web=dict(k='linen',sharp=80,cut=1.7)); mat('ff_blank',(.72,.655,.52),1.,web=dict(k='cloth',sharp=80)); mat('ff_blue',(.10,.14,.26),1.,web=dict(k='cloth',cut=4)); mat('ff_tick',(.60,.57,.50),.95,web=dict(k='linen',cut=3.))
for n,c in(('rose',(.40,.165,.145)),('navy',(.055,.085,.17)),('wine',(.17,.032,.034)),('teal',(.10,.17,.185)),('gold',(.40,.26,.085)),('green',(.115,.150,.085))): mat('ff_satn_'+n,c,.34,two=True,web=dict(k='cloth',sharp=60,cut=1.7)); mat('ff_down_'+n,c,.34,nrm='ff_bed_n.png',ns=1.,web=dict(k='cloth',sharp=80,cut=1.7))
for n,c in(('green',(.075,.10,.055)),('blue',(.30,.36,.37)),('cream',(.66,.58,.42)),('gold',(.42,.30,.13)),('navy',(.05,.065,.11)),('wine',(.17,.035,.035)),('plum',(.10,.055,.095))): mat('ff_gimp_'+n,c,.75,two=True,web=dict(k='cloth',sharp=80,cut=3.))
mat('ff_velv',(.055,.075,.125),.95,nrm='c_linen_n.png',ns=.5,web=dict(k='pile',sharp=75,cut=1.7)); mat('ff_baize',(.05,.10,.055),.98,web=dict(k='pile',cut=3)); mat('ff_leath',tex='s_leather.jpg',rough=.5,bakecol=(.197,.064,.035),web=dict(k='cloth',sharp=60))
mat('ff_open',tex='ff_open.png',rough=.92,alpha=True,two=True,bakecol=(.70,.65,.55),web=dict(k='linen',cut=3.)); mat('ff_lace',tex='ff_open.png',rough=.92,alpha=True,two=True,bakecol=(.75,.71,.62),web=dict(k='linen',cut=2.)); mat('ff_cane',tex='ff_open.png',rough=.45,alpha=True,two=True,bakecol=(.55,.36,.14),web=dict(k='wood',cut=3.)); mat('ff_gall',tex='ff_open.png',rough=.28,metal=1.,alpha=True,two=True,bakecol=(.55,.36,.11),web=dict(k='metal',cut=4.))
for n,c,r,k in(('w',(.79,.765,.69),.33,'enamel'),('g',(.74,.52,.22),.36,'metal'),('s',(.50,.27,.075),.3,'varnish'),('n',(.135,.066,.026),.26,'varnish')): mat(f'ff_{n}band',c,r,float(k=='metal'),nrm='sf_band_n.png',ns=1.3,web=dict(k=k,sharp=60,cut=3.))
mat('ff_bulb',(1,.84,.62),.4,emit=7.,two=True); mat('ff_shade',(1,.80,.56),.8,emit=1.1,two=True); mat('ff_paper',(.80,.77,.68),.9,web=dict(k='linen',cut=4))
if 'pane' not in M: mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9))
# ================ the joiner's functions
def FR(y): return lambda u,v,d:(u,y+d,v)          # a face that looks to the front
def BK(y): return lambda u,v,d:(u,y-d,v)
def SX(x,s): return lambda u,v,d:(x+s*d,u,v)      # a side: u runs from the back to the front
def TP(z): return lambda u,v,d:(u,v,z+d)          # a top: u along x, v along y
class moved:
    """with moved(f): everything drawn inside goes through f(points) first"""
    def __init__(s,f): s.f=f
    def __enter__(s): s.n={k:len(a['v']) for k,a in ACC.items()}
    def __exit__(s,*e):
        for k,a in ACC.items():
            for i in range(s.n.get(k,0),len(a['v'])): a['v'][i]=s.f(np.array(a['v'][i],float))
def shift(dx=0.,dy=0.,dz=0.): return lambda V:V+[dx,dy,dz]
def spin(deg,cx=0.,cy=0.):
    a=math.radians(deg); return lambda V:np.c_[cx+(V[:,0]-cx)*cos(a)-(V[:,1]-cy)*sin(a),cy+(V[:,0]-cx)*sin(a)+(V[:,1]-cy)*cos(a),V[:,2]]
def lean(deg,y=0.,z=0.):   # turns about a line along x; positive leans the top back
    a=math.radians(deg); return lambda V:np.c_[V[:,0],y+(V[:,1]-y)*cos(a)-(V[:,2]-z)*sin(a),z+(V[:,1]-y)*sin(a)+(V[:,2]-z)*cos(a)]
def cum(P): P=np.asarray(P,float); return np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
def _o(): return tuple(rs.random(2))
def loft(m,L):
    """square stick through levels (x,y,z,half width,half depth), grain along it"""
    L=np.asarray(L,float); o=_o()
    for sx,sy,tx,ty in((1,0,0,1),(0,1,-1,0),(-1,0,0,-1),(0,-1,1,0)): grid(m,[[(x+sx*a+tx*k*a,y+sy*b+ty*k*b,z) for k in(-1,1)] for x,y,z,a,b in L],[[(z/4+o[0],(k*a+sx+sy*2)/2+o[1]) for k in(-1,1)] for x,y,z,a,b in L],flip=True)
def lath(m,F,L,d0,d1,back=True,edge=True):
    """flat shaped lath on F through levels (u,v,half width)"""
    L=np.asarray(L,float); o=_o(); g=lambda a,b,fl:grid(m,[[F(u+a[0]*w,v,a[1]),F(u+b[0]*w,v,b[1])] for u,v,w in L],[[(v/4+o[0],a[0]*w/2+a[1]+o[1]),(v/4+o[0],b[0]*w/2+b[1]+o[1])] for u,v,w in L],flip=fl)
    g((-1,d1),(1,d1),True); g((1,d0),(-1,d0),True) if back else 0
    if edge: g((1,d1),(1,d0),True); g((-1,d0),(-1,d1),True)
def brd(m,F,P,d0,d1,back=True,turn=False,edge=True):
    """shaped board: outline P (counter-clockwise) on F, between depths; grain along u, or along v when turned"""
    P=[tuple(map(float,p)) for p in P]; n=len(P); o=_o(); q=(lambda p:(p[1]/4+o[0],p[0]/2+o[1])) if turn else (lambda p:(p[0]/4+o[0],p[1]/2+o[1])); f=[tuple(range(n))]; U=[[q(p) for p in P]]; V=[F(*p,d1) for p in P]
    if back: V+=[F(*p,d0) for p in P]; f.append(tuple(range(n,2*n))[::-1]); U.append([q(p) for p in P[::-1]])
    add(m,V,f,U)
    if edge: Q=P+P[:1]; s=cum(Q); grid(m,[[F(*p,d0),F(*p,d1)] for p in Q],[[(l/4+o[0],o[1]),(l/4+o[0],o[1]+(d1-d0)/2)] for l in s])
def bend(m,F,P,prof,w=None,caps=True,rep=(4.,2.)):
    """moulding with section prof [(a,d)] along a curve P on F; a to the left of travel, w scales it along the way"""
    P=np.asarray(P,float); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12; n=np.c_[-t[:,1],t[:,0]]; L=cum(P); W=np.ones(len(P)) if w is None else np.interp(L/L[-1],np.linspace(0,1,len(w)),w); s=cum(prof); o=_o()
    G=[[F(*(p+q*a*k),d) for a,d in prof] for p,q,k in zip(P,n,W)]; grid(m,G,[[(l/rep[0]+o[0],x/rep[1]+o[1]) for x in s] for l in L])
    if caps:
        q=len(prof)-(tuple(prof[0])==tuple(prof[-1]))
        for k,f in((0,1),(-1,0)): idx=list(range(q)); add(m,G[k][:q],[tuple(idx if f else idx[::-1])],[[(0,0)]*len(idx)])
def bar(a,d0,d1): return [(-a,d0),(a,d0),(a,d1),(-a,d1),(-a,d0)]
OG=[(-.05,-.135),(-.045,-.10),(-.012,-.085),(0,-.05),(0,0)]; TH=[(-.045,-.10),(-.005,-.085),(0,-.03),(-.012,0)]; SQ=[(-.02,-.07),(0,-.06),(0,0)]; MB=[(-.04,-.085),(-.008,-.07),(0,-.045),(-.006,-.015),(-.03,0)]
def top(m,P,z,prof=OG,closed=False,face=True,sc=(4.,2.),turn=False):
    """moulded top: outline P seen from above, counter-clockwise; an open outline starts and ends at the back"""
    P=[tuple(map(float,p[:2])) for p in P]; o=_o(); sweep(m,[(x,y,z) for x,y in P],prof,closed,caps=not closed)
    if face: k=prof[-1][0]; N=offs(P,closed); Q=[(x+n[0]*k,y+n[1]*k) for (x,y),n in zip(P,N)]; add(m,[(x,y,z) for x,y in Q],[tuple(range(len(Q)))],[[((y if turn else x)/sc[0]+o[0],(x if turn else y)/sc[1]+o[1]) for x,y in Q]])
def three(x0,x1,d,y0=0.): return [(x1,y0),(x1,d),(x0,d),(x0,y0)]
def oval(a,b,n=20,cx=0.,cy=0.): return [(cx+a*cos(t),cy+b*sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
FIELD=[(0,0),(.012,.012),(.034,-.018),(.05,-.02),(.11,-.004)]
def joined(m,F,a,b,cs,st=.16,t=.05,line=None,field=None,prof=FIELD,edge=True,ln=.03):
    """framed door or side: stiles from bottom to top, rails between them, a raised panel in each opening. cs: the rails as heights [(z0,z1),...] from the bottom up"""
    c,e=cs[0][0],cs[-1][1]; q=prof[-1][0]; [rect(m,F,u,u+st,c,e,t,turn=True,off=_o()) for u in(a,b-st)]; [rect(m,F,a+st,b-st,p,r,t,off=_o()) for p,r in cs]
    for (_,p),(r,_) in zip(cs,cs[1:]):
        ring(m,F,R(a+st,b-st,p,r),[(i,t+d) for i,d in prof]); rect(field or m,F,a+st+q,b-st-q,p+q,r-q,t+prof[-1][1],turn=r-p>.45*(b-a-2*st),off=_o())
        if line: i=q+ln; ring(line,F,R(a+st+i,b-st-i,p+i,r-i),[(0,t+.001),(.012,t+.001)])
    if edge: [grid(m,[[F(*p,0),F(*p,t)] for p in((a,c),(b,c),(b,e),(a,e),(a,c))],[[(i*.3,0),(i*.3,.03)] for i in range(5)])]
def oct_(a,b,c,e,k): return [(a+k,c),(b-k,c),(b,c+k),(b,e-k),(b-k,e),(a+k,e),(a,e-k),(a,c+k)]
def glassy(m,F,P,d,mould=((0,0),(.012,.03),(.045,.03),(.06,.004)),bev=.055):
    """looking glass with a bevelled edge in a moulding, outline P"""
    ring(m,F,P,[(i,d+h) for i,h in mould]); q=np.asarray(P,float); i=mould[-1][0]; ring('ff_mirror',F,P,[(i-.004,d+.002),(i+bev,d+.014)]); e=np.roll(q,-1,0)-q; e/=np.linalg.norm(e,axis=1,keepdims=True); N=np.c_[-e[:,1],e[:,0]]; A=np.roll(N,1,0); M_=A+N; M_/=np.linalg.norm(M_,axis=1,keepdims=True); M_/=np.clip((M_*N).sum(1),.3,1)[:,None]; poly('ff_mirror',F,[tuple(p) for p in q+M_*(i+bev)],d+.014)
def gall(P,z,h=.115,rail=True,m='ff_gall'):
    """pierced brass gallery along P, seen from above"""
    s=cum(P)/(1.5*h/.1875); grid(m,[[(x,y,z),(x,y,z+h)] for x,y in P],[[(l,.002),(l,.120)] for l in s]); sweep('ff_brass',[(x,y,z+h) for x,y in P],[(-.010,-.006),(.0,.011),(.010,-.006),(-.010,-.006)],caps=False) if rail else 0
# ---------------- brass and nickel
def knob(m,F,u,v,d=0.,r=.036,n=6): grid(m,[[F(u+cos(a)*q*r,v+sin(a)*q*r,d+h*r) for q,h in((.5,0),(1,1.15),(.72,1.95),(0,2.15))] for a in np.linspace(0,2*pi,n+1)],[[(0,0)]*4]*(n+1))
def bail(m,F,u,v,d=0.,w=.16):   # swan-neck handle on two roses
    tube(m,[F(u+a*w,v+b,d+c) for a,b,c in crom([(-1,.014,.002),(-1.03,-.018,.05),(-.60,-.070,.062),(0,-.048,.062),(.60,-.070,.062),(1.03,-.018,.05),(1,.014,.002)],2)],.0155,3,cap=False); [poly(m,F,[(u+s*w+.03*cos(a),v+.012+.03*sin(a)) for a in np.arange(6)*pi/3],d+.008) for s in(-1,1)]
def cup(m,F,u,v,d=0.,w=.13): grid(m,[[F(u+cos(a)*w*q,v+sin(a)*w*.62*q-.02,d+h) for q,h in((1.12,.004),(.92,.03),(.55,.055),(.0,.062))] for a in np.linspace(0,pi,7)],[[(0,0)]*4]*7)
def dropp(m,F,u,v,d=0.,k=1.):   # small plate with a hanging pear
    poly(m,F,[(u+.030*k*cos(a),v+.05*k+.055*k*sin(a)) for a in np.arange(8)*pi/4],d+.006); grid(m,[[F(u+cos(a)*q*k,v+z*k,d+.03+sin(a)*q*k) for q,z in((.006,.06),(.010,.0),(.024,-.075),(.0,-.105))] for a in np.linspace(0,2*pi,6)],[[(0,0)]*4]*6)
def ringp(m,F,u,v,d=0.,r=.055): poly(m,F,[(u+.034*cos(a),v+.034*sin(a)) for a in np.arange(8)*pi/4],d+.007); tube(m,[F(u+r*sin(a)*.95,v-r+r*cos(a)*1.0,d+.026) for a in np.linspace(0,2*pi,9)],.0085,3,cap=False)
def key(m,F,u,v,d=0.): poly(m,F,[(u+.019*cos(a),v+.032*sin(a)) for a in np.arange(6)*pi/3+pi/6],d+.005); rect('ff_dark',F,u-.004,u+.004,v-.016,v+.010,d+.0075)
def pull(X,F,u,v,d=0.,w=.15):
    s=S[X]; h=s['han']; m=s['met']
    if h=='bail': bail(m,F,u,v,d,w)
    elif h=='cup': cup(m,F,u,v,d)
    elif h=='drop': [dropp(m,F,u+k,v,d) for k in((-w*1.2,w*1.2) if w>.18 else (0,))]
    elif h=='rose': [(poly(m,F,[(u+k+.042*cos(a),v+.042*sin(a)) for a in np.arange(8)*pi/4],d+.006),knob(m,F,u+k,v,d+.006,.030)) for k in((-w*1.4,w*1.4) if w>.18 else (0,))]
    elif h=='ring': [ringp(m,F,u+k,v,d) for k in((-w*1.2,w*1.2) if w>.18 else (0,))]
def drawer(X,F,a,b,c,e,d=0.,w=None,k=True,h=True):
    """drawer front with a lip that stands proud of the carcase, stringing or banding, handle and keyhole"""
    s=S[X]; m=s['w']; ring(m,F,R(a,b,c,e),[(0,d),(.002,d+.024),(.018,d+.032)]); g=.018
    if s.get('band'): ring(s['band'],F,R(a+g,b-g,c+g,e-g),[(0,d+.032),(.05,d+.032)]); g=.068
    rect(m,F,a+g,b-g,c+g,e-g,d+.032,off=_o())
    if s.get('line'): i=.055+(.03 if s.get('band') else 0); ring(s['line'],F,R(a+i,b-i,c+i,e-i),[(0,d+.0335),(.009,d+.0335)])
    if h: u=(a+b)/2; pull(X,F,u,(c+e)/2+.02,d+.032,w or min(.17,(b-a)*.28)); (e-c>.34 and k) and key(s['met'],F,u,e-.085,d+.032)
# ---------------- legs
def taper(m,x,y,z1,a=.07,b=.045,z0=0.,spade=False): loft(m,[(x,y,z1,a,a),(x,y,z0,b,b)] if not spade else [(x,y,z1,a,a),(x,y,z0+.26,b,b),(x,y,z0+.24,b*1.5,b*1.5),(x,y,z0,b*1.05,b*1.05)])
def turned(m,x,y,prof,seg=8,mod=None): lathe(m,prof,(x,y,0.),seg,mod=mod)
def cabr(m,x,y,z1,ox,oy,w=.10,foot=1.,seg=6):   # cabriole leg: knee out, ankle in, toe out along (ox,oy)
    q=((0,.0,1.0),(.10,.070,1.14),(.24,.066,.90),(.45,.016,.60),(.68,-.030,.42),(.86,-.012,.40),(.955,.040,.52),(1.,.064,.62*foot)); k=math.hypot(ox,oy); ox,oy=ox/k,oy/k
    with moved(lambda V:np.c_[V[:,:2],np.maximum(V[:,2],0.)]): tube(m,[(x+ox*o*w/.1,y+oy*o*w/.1,z1*(1-t)+.0) for t,o,_ in q],[r*w for *_,r in q],seg)
def reeds(n=8,k=.80): return lambda a,i:1. if int(round(a/(2*pi)*2*n))%2==0 else k
def leg(X,x,y,z1,sx=1,sy=1,kind=None):
    """one leg of the set, top at z1; (sx,sy) points to the outside corner"""
    s=S[X]; m=s['w']; k=kind or s['leg']; z=z1
    if k=='sq': taper(m,x,y,z,.066,.042)
    elif k=='spade': taper(m,x,y,z,.066,.040,spade=True)
    elif k=='turned': turned(m,x,y,[(0,0),(.042,.0),(.060,.10),(.045,.17),(.050,.22),(.062,z*.5),(.088,z-.32),(.092,z-.22),(.060,z-.13),(.082,z-.085),(.058,z-.04),(.066,z)],8)
    elif k=='cab': cabr(m,x,y,z,sx,sy,.10)
    elif k=='flute':   # fluted round taper with gilt collar and toe
        turned(m,x,y,[(.046,.14),(.070,z-.16)],16,reeds(8,.86)); turned('ff_gilt',x,y,[(.030,0),(.056,.05),(.046,.14)],7); turned('ff_gilt',x,y,[(.066,z-.17),(.086,z-.145),(.066,z-.115)],7); box(m,x-.075,x+.075,y-.075,y+.075,z-.115,z,skip='+z')
    elif k=='reed': turned(m,x,y,[(.045,.16),(.066,z-.20)],16,reeds(8,.84)); turned(m,x,y,[(0,0),(.034,0),(.060,.06),(.042,.13),(.048,.17)],8); turned(s.get('band') or m,x,y,[(.062,z-.21),(.088,z-.18),(.088,z-.15),(.062,z-.12)],8); box(m,x-.07,x+.07,y-.07,y+.07,z-.12,z,skip='+z')
ORB=dict(egg=(.52734,.61133,.10),leaf=(.44824,.52441,.0917),guil=(.31543,.40332,.15),laur=(.00098,.05371,.10),flat=(.9541,.99902,.0833),pearl=(.40625,.44531,.0417),dent=(.23242,.3125,.1167),anth=(.10645,.22949,.3833),rib=(.05664,.10352,.0625))   # rows of the shared strip of mouldings, sf_band
def oband(F,p,q,w,b,d=0.,m='ff_cast',cut=(0,0)):
    """a run of cast ornament on F from p to q, w wide, on the left of the way; cut: mitre at either end"""
    v0,v1,h=ORB[b]; p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); t=(q-p)/L; n=np.array((-t[1],t[0])); k=h/w; a,c=p+n*w+t*w*cut[0],q+n*w-t*w*cut[1]; quad(m,[F(*p,d),F(*q,d),F(*c,d),F(*a,d)],[(0,v0),(L*k,v0),((L-w*cut[1])*k,v1),(w*cut[0]*k,v1)])
def oring(F,a,b,c,e,w,o,d=0.,m='ff_cast'): P=R(a,b,c,e); [oband(F,P[i],P[(i+1)%4],w,o,d,m,(1,1)) for i in range(4)]
def swb(m,P,prof,b,closed=False):
    """a moulding with one of these ornaments along the plan line P"""
    v0,v1,h=ORB[b]; L=cum(prof)[-1]; sweep(m,[(p[0],p[1],0.) for p in P],prof,closed,uvs=(lambda l:l*h/L,lambda v:v0+(v1-v0)*v),caps=False)
def arcF(P):
    """face that follows the plan line P, outside on the right of travel: u runs along it"""
    P=np.asarray(P,float); q=cum(P); N=offs(P); I=lambda A,u,i:float(np.interp(u,q,A[:,i])); return (lambda u,v,d:(I(P,u,0)+I(N,u,0)*d,I(P,u,1)+I(N,u,1)*d,v)),q[-1]
def rsub(a,b,c,e,n=4): t=np.linspace(0,1,n+1); return [(a+(b-a)*x,c) for x in t]+[(b-(b-a)*x,e) for x in t]   # rectangle for a bowed face
def patera(m,F,u,v,r,d=0.,n=6,h=.022):   # small round flower
    k=2*n; P=[(u+r*(1. if i%2 else .84)*cos(i*pi/n),v+r*(1. if i%2 else .84)*sin(i*pi/n)) for i in range(k)]; add(m,[F(u,v,d+h*1.2)]+[F(u+(x-u)*.55,v+(y-v)*.55,d+h*(1. if i%2 else .35)) for i,(x,y) in enumerate(P)]+[F(x,y,d) for x,y in P],[(0,1+i,1+(i+1)%k) for i in range(k)]+[(1+i,1+k+i,1+k+(i+1)%k,1+(i+1)%k) for i in range(k)],[[(0,0)]*3]*k+[[(0,0)]*4]*k)
def slabp(mb,F,P,t,rep=2.4,both=False):
    """upright slab of marble with outline P: front, edge and, when asked, the back"""
    n=len(P); q=lambda p,e=0.:(p[0]/rep+e,p[1]/rep+e); add(mb,[F(*p,d) for d in(t,0) for p in P],[tuple(range(n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+([tuple(range(n,2*n))[::-1]] if both else []),[[q(p) for p in P]]+[[q(P[i]),q(P[(i+1)%n]),q(P[(i+1)%n],.03),q(P[i],.03)] for i in range(n)]+([[q(p) for p in P[::-1]]] if both else []))
def padded(c,F,P,rep=2.,off=(0.,0.),d=.012,h=.05,k=.72,cen=None):
    """stuffed panel of outline P: flat at the edge, rising to the middle"""
    n=len(P); C=cen or tuple(np.mean(P,0)); I=[(C[0]+(x-C[0])*k,C[1]+(y-C[1])*k) for x,y in P]; q=lambda p:(p[0]/rep+off[0],p[1]/rep+off[1]); add(c,[F(*C,d+h*1.25)]+[F(*p,d+h) for p in I]+[F(*p,d) for p in P],[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)],[[q(C),q(I[i]),q(I[(i+1)%n])] for i in range(n)]+[[q(I[i]),q(P[i]),q(P[(i+1)%n]),q(I[(i+1)%n])] for i in range(n)])
# ---------------- upholstery
def cush(m,x0,x1,y0,y1,z0,z1,crown=.05,nx=5,ny=4,rep=2.,o=(0.,0.),pipe=None,pr=.016,rc=.05,sides='flr',sag=0.,bul=.02):
    """stuffed seat or cushion: crowned top, sides that carry the pattern on over the edge, a cord along the seam"""
    P=np.zeros((nx+1,ny+1,3))
    for i in range(nx+1):
        for j in range(ny+1):
            a,b=2*i/nx-1,2*j/ny-1; q=max(0.,abs(a)+abs(b)-1.6)/.4; P[i,j]=((x0+x1)/2+(x1-x0)/2*a-np.sign(a)*rc*q**2*.5,(y0+y1)/2+(y1-y0)/2*b-np.sign(b)*rc*q**2*.5,z1+crown*(1-a**4)*(1-b**4)-sag*(1-a*a)*(1-b*b)+.004*sin(i*2.3+j*1.7)*(1-a**4)*(1-b**4))
    uv=lambda p:((p[0]-(x0+x1)/2)/rep+o[0],-(p[1]-(y0+y1)/2)/rep+o[1]); grid(m,P,[[uv(P[i,j]) for j in range(ny+1)] for i in range(nx+1)])
    for k,E,n in(('f',P[:,-1],(0,1)),('b',P[:,0],(0,-1)),('l',P[-1,:],(1,0)),('r',P[0,:],(-1,0))):
        if k not in sides: continue
        G=[];U=[]
        for e,p in enumerate(E):
            r=[];u=[]; q2=n if 0<e<len(E)-1 else {'f':(-1 if e==0 else 1,1),'b':(-1 if e==0 else 1,-1),'l':(1,-1 if e==0 else 1),'r':(-1,-1 if e==0 else 1)}[k]
            for h,q in((0,0.),(.45,1.),(1.,.2)): z=p[2]+(z0-p[2])*h; r.append((p[0]+q2[0]*bul*q,p[1]+q2[1]*bul*q,z)); u.append(uv((p[0]+n[0]*(p[2]-z),p[1]+n[1]*(p[2]-z))))
            G.append(r);U.append(u)
        grid(m,G,U)
    rim=[*P[:,-1],*P[-1,:-1][::-1],*P[:-1,0][::-1],*P[0,1:-1]];
    if pipe: tube(pipe,[tuple(p+[0,0,.002]) for p in rim+rim[:1]],pr,3,cap=False)
    return P
def ext(m,prof,a0,a1,n,rep=2.,ax='x',o=(0.,0.),k=None,up=False):
    """cloth over a stuffed shape: section prof [(p,z)] carried along x or y; k(t) changes the section along the way: (scale of p, lift of z). up: the section runs upwards, so the pattern stands the right way up"""
    s=cum(prof); G=[];U=[]; c=(a0+a1)/2
    for t in np.linspace(0,1,n+1): a=a0+(a1-a0)*t; kp,kz=k(t) if k else (1.,0.); G.append([(a,p*kp,z+kz) if ax=='x' else (p*kp,a,z+kz) for p,z in prof]); U.append([((a-c)/rep+o[0],(q if up else -q)/rep+o[1]) for q in s])
    grid(m,G,U)
def cap(m,F,P,d,rep=2.,o=(0.,0.),pipe=None,pr=.014): poly(m,F,P,d,uvf=lambda u,v:(u/rep+o[0],v/rep+o[1])); tube(pipe,[F(*p,d+.002) for p in P],pr,3,cap=False) if pipe else None
def pil(m,cx,cy,cz,lx,ly,h,tilt=0.,yaw=0.,n=(8,8),rep=2.,o=(0.,0.),trim=None,roll=0.):
    """pillow lying flat: plump middle, soft corners, seam round it. tilt lifts the end at -x, in degrees; yaw turns it"""
    f=lambda n:np.r_[-.84,-1.,-np.cos(np.linspace(0,pi,n-1)[1:-1])*.93,1.,.84]; A,B=f(n[0]),f(n[1]); P=[];U=[]; I,J=len(A)-1,len(B)-1
    for i,a in enumerate(A):
        r=[];u=[]
        for j,b in enumerate(B):
            und=i in(0,I) or j in(0,J); e=(max(0,1-a**4)*max(0,1-b**4))**.5; c=1-(.03+.012*sin(a*5+b*9))*(1-(abs(a*b))**2)*(abs(a)>.9 or abs(b)>.9)-.075*abs(a*b)**5; r.append((a*lx/2*c,b*ly/2*c,(-.30*h if und else h*.62*e+.012*sin(a*7+b*4)*e))); u.append((a*lx/2/rep+o[0],b*ly/2/rep+o[1]))
        P.append(r);U.append(u)
    G=np.array(P); a=math.radians(tilt); x,z=G[...,0].copy(),G[...,2].copy(); G[...,0]=x*cos(a)+z*sin(a); G[...,2]=-x*sin(a)+z*cos(a)+max(0.,sin(a)*lx/2)
    if roll: b=math.radians(roll); y,z=G[...,1].copy(),G[...,2].copy(); G[...,1]=y*cos(b)-z*sin(b); G[...,2]=y*sin(b)+z*cos(b)
    b=math.radians(yaw); x,y=G[...,0].copy(),G[...,1].copy(); G[...,0]=x*cos(b)-y*sin(b); G[...,1]=x*sin(b)+y*cos(b); G+=np.array([cx,cy,cz]); grid(m,G,U)
    if trim: q=[tuple(G[i,j]) for i,j in [*((i,J-1) for i in range(1,I)),*((I-1,j) for j in range(J-1,1,-1)),*((i,1) for i in range(I-1,1,-1)),*((1,j) for j in range(1,J))]]; tube(trim,q,.016,3,cap=False)
    return G
def gath(m,P,z1,z0,rep=2.,fold=.21,amp=.034,rows=1,pleat=False,hem=None,full=1.5,o=0.,sam=3):
    """cloth hung in gathers, or in box pleats, from the line P seen from above, outside to the right of travel"""
    P=np.asarray(P,float); s=cum(P); N=offs(P); L=s[-1]; k=max(2,round(L/fold)); f=L/k
    if pleat: t=np.concatenate([[i*f,(i+.10)*f,(i+.80)*f,(i+.90)*f] for i in range(k)]+[[L]]); w=np.r_[np.tile([0,1,1,0],k),0]
    else: t=np.linspace(0,L,k*sam+1); w=.5+.5*np.sin(2*pi*t/f+.9*np.sin(t*1.7+1));
    x=[np.interp(t,s,P[:,i]) for i in(0,1)]; n=[np.interp(t,s,N[:,i]) for i in(0,1)]; q=np.linspace(0,1,rows+1); ga=[(.35+.65*h**.7) if not pleat else (.55+.45*h) for h in q]; j=.012*np.sin(t*5.1)+.010*np.sin(t*11.7+2)
    G=[[(x[0][i]+n[0][i]*(amp*w[i]*g+.02*h),x[1][i]+n[1][i]*(amp*w[i]*g+.02*h),z1+(z0+(0 if pleat else j[i])-z1)*h) for h,g in zip(q,ga)] for i in range(len(t))]; U=[[(t[i]*full/rep+o,-(z1-z0)*h/rep) for h in q] for i in range(len(t))]; grid(m,G,U)
    if hem: grid(hem,[[tuple(np.add(g[-1],(n[0][i]*.004,n[1][i]*.004,z))) for z in(.012,.030)] for i,g in enumerate(G)],[[(0,0)]*2]*len(G))
# ---------------- bedding
def bedtop(x0,x1,y0,y1,zt,zf,zb,seed=1,plump=.05):
    """the surface of a made bed: broad top with soft waves, rounded over the front edge and down inside the rail. gives pt(x,j,lift) and the girth s, measured from the wall side over the top"""
    r=np.random.default_rng(seed); ph=r.random(4)*6.3; Y=[(y0,zb,0),(y0+.02,zt-.10,0),(y0+.12,zt-.01,.3)]+[(y0+.12+(y1-y0-.26)*t,zt,1.) for t in(.2,.42,.62,.82)]+[(y1-.14,zt-.01,.5),(y1-.04,zt-.06,.2),(y1,zt-.17,.1),(y1+.005,zf,0)]; n=len(Y)
    N=[(-1,0),(-.8,.6),(-.2,1)]+[(0,1)]*4+[(.2,1),(.7,.7),(1,.2),(1,0)]
    def pt(x,j,lift=0.):
        t=(x-x0)/(x1-x0); e=min(1.,9*min(t,1-t)+.35) if 0<t<1 else .35; y,z,w=Y[j]; return (x,y+(.012*sin(x*3.1+ph[3]) if j>=n-3 else 0)+N[j][0]*lift,z+(plump*w*(1-((y-(y0+y1)/2)/((y1-y0)/2))**2)+w*(.010*sin(x*2.3+y*1.7+ph[0])+.008*sin(x*4.1-y*2.9+ph[1])))*e-(1-e)*.04*(1<j<n-1)+N[j][1]*lift)
    return pt,cum([(a,b) for a,b,_ in Y]),n
def cover(m,x0,x1,y0,y1,zt,zf,zb,rep=1.,nx=12,seed=1,plump=.05,whole=False,start=None):
    """bed cover. whole: the picture is the whole White Star cover, 7.2 by 4.5 ft, its badge in the middle of the bed and upright from the foot (also when the piece is drawn in the mirror). start: the cover begins here, its corner drawn back, and a striped blanket shows above it, as in Fig. 107"""
    pt,s,n=bedtop(x0,x1,y0,y1,zt,zf,zb,seed,plump); sc=float(np.interp((y0+y1)/2,[pt(x0,3)[1],pt(x0,6)[1]],[s[3],s[6]])); mi=GRP[0].endswith('_m'); xc=(x0+x1)/2+.25
    K=max(1.,2*max(s[-1]-sc,sc-s[0])/4.48); lim=lambda t:min(.998,max(.002,t))   # a larger cover on the wide beds
    uv=(lambda x,q:(lim((x-xc)/7.2/K+.5),.375+.625*lim((-1 if mi else 1)*(q-sc)/4.5/K+.5))) if whole else (lambda x,q:(x/rep,q/rep))   # upper part of ff_bed_n.png
    if start is None: X=np.linspace(x0,x1,nx+1); grid(m,[[pt(x,j) for j in range(n)] for x in X],[[uv(x,q) for q in s] for x in X]); return
    back=[0,0,0,0,0,0,0,.02,.07,.15,.42]; bx=lambda t:[start+(x1-start)*t+back[j]*(1-t)**3 for j in range(n)]; k=max(4,round(nx*(x1-start)/(x1-x0))); G=[[pt(x,j,.002) for j,x in enumerate(bx(0.))]]+[[pt(x,j,.022) for j,x in enumerate(bx(t))] for t in(.004,*np.linspace(0,1,k+1)[1:])]; grid(m,G,[[uv(p[0],q) for p,q in zip(g,s)] for g in G])
    a=start-.62; X=[x0,a,a+.04,start+.02,start+.24]; f=lambda x:[[pt(x,j,.004) for j in range(n)]]; e=start+.45
    for m_,p,q in(('ff_blank',x0,a),('ff_blue',a,a+.05),('ff_blank',a+.05,a+.10),('ff_blue',a+.10,a+.28),('ff_blank',a+.28,a+.33),('ff_blue',a+.33,a+.38),('ff_blank',a+.38,e)): X=[p,q] if q-p<.4 else np.linspace(p,q,3); grid(m_,[[pt(x,j,.004) for j in range(n)] for x in X],[[(x/1.5,v/1.5) for v in s] for x in X])
def quilt(m,x0,x1,y0,y1,zt,drop,back=.0,nx=12,ny=8,puff=.12,turn=0.):
    """down quilt lying over the cover, its front edge hanging down by drop"""
    s0,s1=0.,(y1-y0)+drop; P=[];U=[]
    for i in range(nx+1):
        a=i/nx; r=[];u=[]
        for j in range(ny+1):
            b=j/ny; q=b*s1; ed=min(1.,min(a,1-a)*(x1-x0)/.22,min(b,1-b)*s1/.22); h=puff*(1-(1-ed)**2)**.5*(1.+.12*sin(a*19+b*3)*sin(b*13)); w=.02*sin(a*11+1)+.014*sin(a*23)
            c=y1-y0-.14
            if q<=c: y,z=y0+q,zt+h
            else:
                t=min(1.,(q-c)/.24)*pi/2; y=y0+c+(.15+h)*sin(t); z=zt-.15+(.15+h)*cos(t)-max(0.,q-c-.24); y+=w*max(0.,q-c-.24)
            r.append((x0+(x1-x0)*a+(.02*sin(b*9) if i in(0,nx) else 0),y,z)); u.append((.002+.5795*a,.002+.371*b))   # lower left part of ff_bed_n.png
        P.append(r);U.append(u)
    grid(m,P,U)
def bedding(x0,x1,W,zt,zf,zb,y0=.12,y1=None,spread='ff_spread',pil2=False,ph=.44,seed=1,rep=1.,px=None,stack=2,down=None,start=True):
    """blanket, cover, pillows and, when down names a satin, an eiderdown over the lower half; the head is at x0"""
    y1=y1 or W-.12; w=spread=='ff_spread'; cover(spread,x0+.02,x1-.03,y0,y1,zt,zf,zb,rep,seed=seed,whole=w,start=x0+1.72 if start else None); lx=1.32; px=px or x0+.72
    for k in range(stack):
        L=(y1-y0)-.16
        if pil2: [pil('ff_linen',px+.05*k,y0+.08+L*(.25+.5*i),zt+.17+k*ph*.80,lx,L/2+.06,ph,6+4*k,2*(-1)**(i+k),o=(.3*i,.2*k)) for i in(0,1)]
        else: pil('ff_linen',px+.06*k,(y0+y1)/2,zt+.17+k*ph*.80,lx,L,ph,6+4*k,2*(-1)**k,(8,9),o=(0,.3*k))
    if down: quilt('ff_down_'+down,x0+2.75,x1-.10,y0+.12,y1-.10,zt+.055,.0)
# ---------------- washing things
def tap(m,x,y,z,s=1):   # pillar tap with a crossed lever
    lathe(m,[(.045,0),(.028,.045),(.037,.17),(0,.215)],(x,y,z),6); tube(m,[(x,y+.02,z+.13),(x,y+.13,z+.145),(x,y+.165,z+.08)],[.021,.018,.020],4); [grid(m,[[(x-a*k-b*.012,y-b*k+a*.012,z+.198),(x-a*k,y-b*k,z+.214),(x-a*k+b*.012,y-b*k-a*.012,z+.198)] for k in(-.062,.062)],[[(0,0)]*3]*2) for a,b in((1,0),(0,1))]
def tumbler(x,y,z,k=1.): lathe('pane',[(0,.006),(.040*k,.006),(.052*k,.26*k)],(x,y,z),8)
def soapdish(x,y,z,m='ff_china'): G=[[(x+cos(a)*q*.15,y+sin(a)*q*.10,z+h) for q,h in((.6,0),(1,.045),(.84,.043),(.0,.016))] for a in np.linspace(0,2*pi,9)]; grid(m,G,[[(0,0)]*4]*9); box('ff_soap',x-.07,x+.07,y-.045,y+.045,z+.018,z+.065,skip='-z')
def slabhole(m,x0,x1,y0,y1,z,cx,cy,a,b,front=None,n=18,prof=OG,rep=2.4,bowl='ff_china',depth=.42,edge=True):
    """marble slab with an oval basin let into it. front(x) pushes the front edge out"""
    T=np.linspace(0,2*pi,n+1)[:-1]; o=[]; C=[math.atan2(y-cy,x-cx)%(2*pi) for x,y in((x1,y1),(x0,y1),(x0,y0),(x1,y0))]; T=np.array(T);
    for c in C: T[np.argmin(np.abs((T-c+pi)%(2*pi)-pi))]=c
    for t in T: c,s=cos(t),sin(t); k=min((x1-cx)/c if c>1e-6 else 9e9,(x0-cx)/c if c<-1e-6 else 9e9,(y1-cy)/s if s>1e-6 else 9e9,(y0-cy)/s if s<-1e-6 else 9e9); x,y=cx+k*c,cy+k*s; o.append((x,y+(front(x) if front and y>y1-1e-4 else 0)))
    I=[(cx+a*cos(t),cy+b*sin(t)) for t in T]; q=lambda p:(p[0]/rep+.21,p[1]/rep+.37); H=o+o[:1]; J=I+I[:1]; grid(m,[[(*p,z),(*r,z)] for p,r in zip(H,J)],[[q(p),q(r)] for p,r in zip(H,J)])
    bw=[(1.,0),(1.,-.055),(.86,-depth*.66),(.42,-depth),(0,-depth)]; grid(m,[[(cx+a*cos(t)*k,cy+b*sin(t)*k,z+h) for k,h in bw[:2]] for t in [*T,T[0]]],[[(0,0),(0,.02)]]*(n+1)); grid(bowl,[[(cx+a*1.02*cos(t)*k,cy+b*1.02*sin(t)*k,z+h) for k,h in bw[1:]] for t in [*T,T[0]]],[[(0,0)]*4]*(n+1)); lathe('ff_nick',[(.045,.012),(0,.014)],(cx,cy,z-depth),6)
    if edge: k=[i for i,p in enumerate(o) if p[1]>y0+1e-6]; k=k if k[0]!=0 or len(k)==0 else k; e=[p for p in o if p[1]>y0+1e-6 or abs(abs(p[0]-(x0+x1)/2)-(x1-x0)/2)<1e-6]; e.sort(key=lambda p:math.atan2(p[1]-cy,p[0]-cx) if math.atan2(p[1]-cy,p[0]-cx)>-pi/2 else math.atan2(p[1]-cy,p[0]-cx)+2*pi); s=cum(e); sweep(m,[(*p,z) for p in e],prof,caps=True,uvs=(lambda L:L/rep,lambda v:v*.07))
def towel(x,y,z,s=1,w=.95,l=1.25,lift=.02,m='ff_linen'):   # towel over a rail that runs along y at (x,z)
    for k,(a,b) in enumerate(((s*.030,l),(-s*.028,l*.8))): grid(m,[[(x+a*(1+.5*t)+.012*sin(q*17+t*3)*t,y-w/2+w*q,z+lift-b*t+.008*sin(q*9)*t) for t in(0,.12,.55,1)] for q in np.linspace(0,1,5)],[[(q*w/1.5,t*b/1.5) for t in(0,.12,.55,1)] for q in np.linspace(0,1,5)])
    grid(m,[[(x-s*.028,y-w/2+w*q,z+lift),(x,y-w/2+w*q,z+lift+.022),(x+s*.030,y-w/2+w*q,z+lift)] for q in(0,1)],[[(0,0)]*3]*2)
CREP=dict(ff_moq=2.,ff_broc=2.,ff_adam=1.5,ff_ring=1.,ff_acan=1.,ff_cret=1.5,ff_curt=1.5,ff_hair=.5,ff_linen=1.)   # feet to one repeat
def cbox(m,x0,x1,y0,y1,z0,z1,skip,r,o=(0.,0.,0.,0.)):
    """box covered with cloth: pattern upright and in its true size, as on the near pieces. o: where the pattern starts, across, upwards, along the sides and on top"""
    x0,x1=sorted((x0,x1)); C={'-x':((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)),'+x':((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)),'-y':((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)),'+y':((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)),'-z':((x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)),'+z':((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1))}
    for k,p in C.items():
        if k not in skip.split(','): i,j,g,a,b=dict(x=(1,2,1,o[2],o[1]),y=(0,2,1,o[0],o[1]),z=(0,1,-1,o[0],o[3]))[k[1]]; quad(m,p,[(q[i]/r+a,g*q[j]/r+b) for q in p])
def fbox(*B):
    """plain boxes for the far version: (material,x0,x1,y0,y1,z0,z1[,skip[,start of the pattern]])"""
    for b in B: k=b[7] if len(b)>7 else '-z'; cbox(*b[:7],k,CREP[b[0]],*b[8:9]) if b[0] in CREP else box(*b[:7],skip=k)
def stick(m,L,s=1):
    """three-sided stick through (x,y,z,half width), for the legs and arms of the far versions"""
    P=np.asarray(L,float); t=np.gradient(P[:,1:3],axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; l=cum(P[:,:3]); G=[[(x+a,y+s*.7*a*q[1],z-s*.7*a*q[0]),(x-a,y+s*.7*a*q[1],z-s*.7*a*q[0]),(x,y-s*a*q[1],z+s*a*q[0]),(x+a,y+s*.7*a*q[1],z-s*.7*a*q[0])] for (x,y,z,a),q in zip(P,t)]; grid(m,G,[[(u/4,k*.1) for k in range(4)] for u in l])
S=dict(mah=dict(w='ff_mahog',line='ff_line',met='ff_brass',han='bail',leg='sq',cloth='ff_moq',rep=2.,seat='ff_hair',srep=.5,pipe='ff_gimp_green',marb='ff_marb',gimp='ff_gimp_gold'),
       oak=dict(w='ff_oak',line=None,met='ff_brass',han='bail',leg='cab',cloth='ff_broc',rep=2.,pipe='ff_gimp_blue',marb='ff_anne',gimp='ff_gimp_cream'),
       wht=dict(w='ff_white',line='ff_gilt',met='ff_gilt',han='ring',leg='flute',cloth='ff_adam',rep=1.5,pipe='ff_gimp_cream',marb='ff_anne',gimp='ff_gimp_cream'),
       sat=dict(w='ff_satin',band='ff_walnut',line=None,met='ff_brass',han='rose',leg='spade',cloth='ff_ring',rep=1.,pipe='ff_gimp_blue',marb='ff_marb',gimp='ff_gimp_gold'),
       wal=dict(w='ff_walnut',line=None,met='ff_brass',han='ring',leg='cab',cloth='ff_acan',rep=1.,pipe='ff_gimp_plum',marb='ff_marb',gimp='ff_gimp_gold'))
# ================ mah: the ordinary Harland & Wolff stateroom, after cabin A-37 (Browne, 11 April 1912) and The Shipbuilder Figs. 100 and 107 to 111
def eared(hw,z0,z1,e=.21,k=1.):   # outline of the mirror frames: flat top, corners cut in a hollow that ends in small ears, stiles flaring at the foot
    r=[(hw*1.18,z0),(hw*1.18,z0+.16*k),(hw*1.06,z0+.28*k),(hw,z0+.50*k),(hw,z1-.66*k),(hw+.05,z1-.55*k),(hw+e,z1-.48*k),(hw+e,z1-.41*k),(hw+.09,z1-.36*k),(hw+.0,z1-.25*k),(hw-.05,z1-.10*k),(hw-.06,z1)]; return r+[(-u,v) for u,v in r[::-1]]
def mirr(X,hw,z0,z1,F,g0,g1,t=.09,cut=.16,xc=0.,top_=True):
    m=S[X]['w']; G=lambda u,v,d:F(u+xc,v,d); P=eared(hw,z0,z1); brd(m,G,P,0.,t,back=False,turn=True); i=hw*.20
    glassy(m,G,oct_(-hw+i,hw-i,g0,g1,cut),t); a=hw-.06
    if top_: n=len(P)//2; q=P[n-6:n+6]; bend(m,G,q[::-1],[(0,t-.02),(.0,t+.05),(-.035,t+.045),(-.05,t)][::-1],caps=False); bend(m,G,q[::-1],[(0,0),(0,t+.05)],caps=False)
    [rect('ff_line',G,s*(hw-i*.5)-.006,s*(hw-i*.5)+.006,z0+.62,z1-.78,t+.002) for s in(-1,1)]
def dt_mah(W=2.76):
    m='ff_mahog'; D,Z=1.60,2.55; q_=(2.76-W)/2; r_=.80-q_*.9; h=W/2-.06; f=D-.10; F=FR(f)
    top(m,three(-W/2,W/2,D),Z); gall([(W/2-.05,.12),(W/2-.05,D-.05),(-W/2+.05,D-.05),(-W/2+.05,.12)],Z)
    lo=[(-h,1.86),(-.74,1.86),(-.66,1.80),(-.56,1.86),(-.50,1.98),(-.40,2.03),(.40,2.03),(.50,1.98),(.56,1.86),(.66,1.80),(.74,1.86),(h,1.86)]; brd(m,F,lo+[(h,Z-.12),(-h,Z-.12)],-.04,0.,back=False)
    [rect(m,SX(s*h,s),.05,f,1.86,Z-.12) for s in(-1,1)]; [box(m,s*h-(.12 if s>0 else 0),s*h+(0 if s>0 else .12),f-.12,f+.012,1.80,Z-.12,skip='+z') for s in(-1,1)]
    for s in(-1,1): turned(m,s*(h-.06),f-.05,[(0,0),(.045,0),(.052,.05),(.036,.14),(.046,.20),(.072,1.20),(.092,1.44),(.086,1.56),(.054,1.65),(.082,1.71),(.082,1.75),(.058,1.80)],8); taper(m,s*(h-.06),.11,1.9)
    drawer('mah',F,-h+.15,-.60,1.95,Z-.17); drawer('mah',F,.60,h-.15,1.95,Z-.17); drawer('mah',F,-.53,.53,2.10,Z-.17)
    mirr('mah',.98-q_*.9,Z,Z+3.62,FR(.05),Z+1.02,Z+3.28)
    for s in(-1,1):   # trinket boxes on little legs, a pigeon hole under each
        a,b=(r_,1.32-q_) if s>0 else (-1.32+q_,-r_); y=.98; box(m,a,b,.10,y,Z+.62,Z+.95,skip='-y'); top(m,three(a-.03,b+.03,y+.03),Z+.99,SQ); gall([(b,.14),(b,y),(a,y),(a,.14)],Z+.99,.10); drawer('mah',FR(y),a+.05,b-.05,Z+.67,Z+.90,0.,k=False,h=False); knob('ff_brass',FR(y),(a+b)/2,Z+.785,.03)
        c=(a+b)/2; brd(m,FR(y-.03),[(a,Z+.63),(a,Z+.40),(a+.05,Z+.46),(a+.10,Z+.54),(a+.17,Z+.50),(c,Z+.57),(b-.17,Z+.50),(b-.10,Z+.54),(b-.05,Z+.46),(b,Z+.40),(b,Z+.63)],0,.03,back=False,edge=False); [taper(m,x,y-.025,Z+.62,.028,.022,Z) for x in(a+.03,b-.03)]; [rect(m,SX(x,q),.10,.55,Z,Z+.62,turn=True) for x,q in((a,-1),(b,1))]
    box(m,-r_,r_,.10,.62,Z+.55,Z+.59); gall([(r_,.62),(-r_,.62)],Z+.59,.10)
@piece('dt_mah',2.86,1.6,6.2,src='Titanic A-37, Browne 1912; Shipbuilder Figs. 100, 107, 108, 111',zc=3.1)
def _(): dt_mah()
# ---------------- wooden bedstead
def volute(x,z,r0,r1,s,turn=1.5,n=9,a0=0.): return [(x+s*(r0+(r1-r0)*t)*sin(a0+turn*pi*t),z+(r0+(r1-r0)*t)*cos(a0+turn*pi*t)) for t in np.linspace(0,1,n)]   # scroll that starts on top and curls outwards and under
def lee(m,E,x,s,l,zt,z0,n,sec=None):
    """lee-board of spindles: rail from the bed post at x running towards s, ending in a scroll carried by an S bracket"""
    sec=sec or bar(.045,-.045,.045); c=(x+s*(l-.05),zt-.15); bend(m,E,[(x,zt+.03),(x+s*l*.5,zt+.004)]+volute(*c,.15,.07,s),sec,w=(1.,1.,1.,.9,.75,.6,.45)); bend(m,E,crom([(c[0]-s*.01,c[1]-.12),(c[0]+s*.10,c[1]-.19),(c[0]+s*.21,(c[1]+z0)/2-.08),(c[0]+s*.225,z0)],3),sec,w=(.7,.9,1.25),caps=False)
    for i in range(n): u=x+s*(l*(.29+.19*i) if n>1 else l*.40); lath(m,E,[(u,z0,.030),(u,z0+(zt-z0)*.35,.046),(u,z0+(zt-z0)*.7,.020),(u,zt-.03,.038)],-.018,.018)
def bed_mah(W=3.1,L=6.6,hh=3.40,down=None):
    m='ff_mahog'; x0,x1=-L/2+.09,L/2-.09; c=W/2; A,B=.085,W-.085
    for y in(A,B):   # posts: square below, turned above
        loft(m,[(x0,y,2.02,.075,.075),(x0,y,.30,.075,.075),(x0,y,0,.052,.052)]); turned(m,x0,y,[(.062,2.02),(.088,2.07),(.052,2.13),(.052,2.17),(.078,2.36),(.070,2.62),(.048,hh-.52),(.082,hh-.44),(.050,hh-.38),(.080,hh-.24),(.052,hh-.12),(.074,hh-.07),(0,hh)],8)
        loft(m,[(x1,y,2.10,.075,.075),(x1,y,.62,.075,.075),(x1,y,0.05,.048,.048)]); turned(m,x1,y,[(.060,2.10),(.090,2.15),(.050,2.21),(.074,2.40),(.052,2.70),(.080,2.76),(.044,2.81),(.066,2.88),(0,2.93)],8)
    H=SX(x0,1); G=SX(x1,1); a,b=A+.07,B-.07; n=5 if W<3.6 else 7; r=hh-.30
    top_=[(b,r-.30),(b,r-.18),(b-.10,r-.20),(b-.30,r-.10),(c+.10,r+.02),(c,r+.05),(c-.10,r+.02),(a+.30,r-.10),(a+.10,r-.20),(a,r-.18),(a,r-.30)]; brd(m,H,top_,-.035,.035); q=[(a,1.78),(b,1.78),(b,2.10)]+[(c+(b-a)/2*t,2.10+.16*(1-t*t)) for t in(.6,.2,-.2,-.6)]+[(a,2.10)]; brd(m,H,q,-.03,.03)
    for i in range(n): u=a+(b-a)*(i+.75)/(n+.5); lath(m,H,[(u,2.10+.10*(1-((u-c)/(c))**2),.050),(u,2.38,.062),(u,2.58,.026),(u,r-.27,.050)],-.018,.018)
    e=[(c+(b-a)/2*t,2.30+.19*(1-t*t)**2) for t in np.linspace(1,-1,9)]; bend(m,G,e,bar(.05,-.045,.045),caps=False); n=8 if W<3.6 else 11   # foot end
    for i in range(n): u=a+(b-a)*(i+.5)/n; t=(u-c)/((b-a)/2); lath(m,G,[(u,1.36,.040),(u,1.62,.064),(u,1.92,.024),(u,2.26+.19*(1-t*t)**2,.050)],-.015,.015)
    box(m,x1-.045,x1+.045,a,b,1.26,1.38); joined(m,SX(x1-.02,1),a,b,[(.92,1.02),(1.20,1.28)],.10,.03,edge=False,prof=[(0,0),(.02,-.015)]); rect(m,SX(x1-.02,-1),a,b,.92,1.28)
    box(m,x0,x1,B-.035,B+.035,1.02,1.42); sweep(m,[(x0+.07,B+.035,1.42),(x1-.07,B+.035,1.42)][::-1],[(0,-.09),(.022,-.07),(.022,-.02),(-.03,.012)]); box(m,x0,x1,A-.035,A+.035,1.02,2.56); sweep(m,[(x0+.07,A-.035,2.56),(x1-.07,A-.035,2.56)],[(0,-.07),(.02,-.05),(.012,0),(-.035,.02),(-.082,0),(-.09,-.05),(-.07,-.07)])
    # lee-boards on the open side: a long one at the head, a short one at the foot, both ending in a scroll
    E=FR(B); sec=bar(.045,-.045,.045)
    for x,s,l,zt in((x0+.07,1,1.88,2.46),(x1-.07,-1,.60,2.08)): lee(m,E,x,s,l,zt,1.42,4 if l>1 else 1)
    bedding(x0+.05,x1-.05,W,2.10,1.36,1.5,pil2=False,down=down); gath('ff_cret',[(x1-.10,B-.045),(x0+.10,B-.045)],1.06,.10,1.5,.30,.085); gath('ff_cret',[(x0+.10,A+.045),(x1-.10,A+.045)],1.06,.10,1.5,.60,.05,sam=2)
def _lee(a,b,s,l,z,n):   # rail, bracket and spindles of a lee-board as flat strips
    q=lambda u,v,k,t,g=.0:[(u-k,v),(u+k,v),(u+g+k,t),(u+g-k,t)]; e=a+s*l; return [('ff_mahog',[(min(a,e),z-.09),(max(a,e),z-.09),(max(a,e),z),(min(a,e),z)]),('ff_mahog',q(e+s*.10,1.42,.055,z-.05,-s*.13))]+[('ff_mahog',q(a+s*l*(i+.6)/(n+.4),1.42,.045,z-.09)) for i in range(n)]
def lee_mah(a,b): return _lee(a,b,1,1.8,2.46,3)+_lee(b,a,-1,.52,2.08,1)
def wing_far(a,b): return [('ff_oak',[(x,1.36),(x+s*l*.93,1.40),(x+s*l*.86,1.80),(x+s*l*.95,2.10),(x+s*l*.80,z-.17),(x+s*.36*l,z-.24),(x,z-.05)]) for x,s,l,z in((a,1,1.76,2.66),(b,-1,1.34,2.38))]
def _board(x,s,l,z): return [('ff_satin',[(x,1.02),(x+s*l,1.02),(x+s*l,z-.44),(x+s*(l-.13),z-.13),(x+s*(l-.44),z),(x,z)])]
def _cane(a,b,z): return [('ff_walnut',[(p,1.0),(q,1.0),(q,z-.13),(p,z-.13)]) for p,q in((a,a+.11),(b-.11,b))]+[('ff_walnut',[(a+.10,p),(b-.10,p),(b-.10,q),(a+.10,q)]) for p,q in((.98,1.09),(z-.11,z))]+[('ff_cane',[(a+.09,1.07),(b-.09,1.07),(b-.09,z-.09),(a+.09,z-.09)])]
def open_mah(hh): return (1.78,2.20,hh-.60,hh-.27,hh-.06,4,.055),(.92,1.38,2.28,2.48,2.90,4,.055)
def open_br(hh,fh): return [(1.02,1.09,z-.43,z-.37,z+.36,6,.020,(z-.03,z+.03)) for z in(hh,fh)]
def side_br(a,b): return [('ff_mahog',[(a+.06,1.0),(b-.06,1.0),(b-.06,1.46),(a+2.0,1.46),(a+1.55,1.60),(a+1.15,1.92),(a+.06,2.06)])]
def far_bed(X,W,L=6.6,hh=3.1,fh=2.4,w=None,val='ff_cret',sp='ff_linen',quil=None,zt=2.12,ends=None,side=None,drop=None,wall=0,band=False):
    """ends: open ends of head and foot: low board from, to, top rail from, to, height of the posts, number and half width of the splats, more rails. side(x0,x1): outlines of the boards on the open side. drop: the cover hangs outside the rail (from,to,height). wall: height of the board at the wall. band: the striped blanket shows above the cover"""
    quil=quil and quil.replace('ff_down_','ff_satn_')
    w=w or S[X]['w']; x=L/2-.09
    def f():
        if ends:
            for q,(a,b,c,e,z,n,hw,*more) in zip((-x,x),ends): F=SX(q,1); [stick(w,[(q,y,0,.065),(q,y,z,.065)]) for y in(.09,W-.09)]; [rect(w,F,.1,W-.1,*k) for k in((a,b),(c,e),*more)]; [rect(w,F,u-hw,u+hw,b,c,turn=True) for u in .1+(W-.2)*(np.arange(n)+.5)/n]
        else: fbox((w,-x-.04,-x+.04,.08,W-.08,.6,hh),(w,x-.04,x+.04,.08,W-.08,.6,fh))
        fbox((sp,-x+.04,x-.04,.12,W-.12,1.4,zt,'-z,-x,+x'),('ff_linen',-x+.12,-x+1.3,.25,W-.25,zt,zt+.62,'-z'),(w,-x,x,W-.12,W-.05,1.02,1.42,'-z,-x,+x,-y')); quil and fbox((quil,-x+2.,x-.3,.3,W-.1,zt,zt+.09,'-z'))
        for m_,P in(side(-x,x) if side else ()): caned(m_,FR(W-.045),P,(P[0][0],P[1][0],P[0][1],P[2][1])) if m_=='ff_cane' else poly(m_,FR(W-.045),P,.0)
        wall and rect(w,FR(.12),-x,x,1.7,wall); band and grid('ff_blue',[[(u,.14,zt+.006),(u,W-.115,zt+.006),(u,W-.112,1.42)] for u in(-x+1.24,-x+1.46)],[[(0,0)]*3]*2)
        if drop: a,b,z=drop; grid(sp,[[(u,W-.14,zt-.01),(u,W-.03,zt-.10),(u,W-.02,z)] for u in(a,b)],[[(u,v) for v in(0,.1,1.7)] for u in(a,b)])
        elif val: fbox((val,-x+.1,x-.1,.1,W-.10,.12,1.04,'-z,+z,-x,+x'))
    return f
for n_,w_ in(('bed_mah',3.1),('bed4_mah',4.1)):
    piece(n_,6.6,w_,3.4,src='Titanic A-37, Browne 1912; Shipbuilder Figs. 107 to 110; cover after surviving White Star ones',zc=1.7)(lambda w_=w_:bed_mah(w_,down='rose' if w_>4 else None)); far(n_)(far_bed('mah',w_,quil='ff_down_rose' if w_>4 else None,ends=open_mah(3.40),side=lee_mah,wall=2.54,band=True))
# ---------------- chests, wardrobes
def cornice(m,x0,x1,d,z,h=.30,o=.13): sweep(m,[(x,y,z) for x,y in three(x0,x1,d)],[(0,0),(.02,.03),(.02,.09),(.06,.14),(o*.85,h*.72),(o,h*.80),(o,h)]); rect(m,TP(z+h),x0-o,x1+o,0,d+o)
def plinth(m,x0,x1,d,h=.30): box(m,x0-.03,x1+.03,0,d+.03,0,h,skip='-y,-z,+z'); sweep(m,[(x,y,h) for x,y in three(x0-.03,x1+.03,d+.03)],[(0,-.02),(.012,0),(-.03,.05)],caps=False)
def ward(X,W=2.2,D=1.75,H=6.6,two=False):
    """wardrobe: plinth, one or two doors over a long drawer when double, cornice; the sides are framed too"""
    s=S[X]; m=s['w']; d=D-.13; x0,x1=-W/2+.125,W/2-.125; z0=.33; z1=H-.52; st=X_ST.get(X,{})
    plinth(m,x0,x1,d); f=FR(d); zz=1.28 if two else z0
    if two: rect(m,f,x0-.022,x1+.022,z0,zz+.04,0); rect(m,f,-.04,.04,zz,z1,0.,turn=True); drawer(X,f,x0+.05,-.02,z0+.06,zz-.06,0); drawer(X,f,.02,x1-.05,z0+.06,zz-.06,0)
    rect(m,f,x0-.022,x1+.022,z1-.04,z1+.24,0.); [rect(m,f,a,b,z0,z1,0.,turn=True) for a,b in((x0-.022,x0+.04),(x1-.04,x1+.022))]
    if st.get('frieze'): st['frieze'](X,f,x0,x1,z1,z1+.24)
    elif s.get('line'): ring(s['line'],f,R(x0+.06,x1-.06,z1+.05,z1+.19),[(0,.002),(.010,.002)])
    cornice(m,x0,x1,d,z1+.24,.28,.13)
    for k in(-1,1): joined(m,SX(x0 if k<0 else x1,k),0,d,[(z0,z0+.24),(2.6,2.80),(z1+.02,z1+.24)],.17,.022,edge=False,prof=FIELD)
    doors=[(x0,0.),(0.,x1)] if two else [(x0,x1)]
    for i,(a,b) in enumerate(doors): ST(X,'door')(X,f,a+.012,b-.012,zz+.012,z1-.012,(1 if i==0 else -1) if two else 1)
def door_mah(X,f,a,b,c,e,hand):   # two raised panels, the lower one low; brass knob and lock
    s=S[X]; joined(s['w'],f,a,b,[(c,c+.20),(c+1.72,c+1.90),(e-.20,e)],.17,.055,line=s.get('line')); u=b-.085 if hand>0 else a+.085; knob(s['met'],f,u,c+1.95,.055,.040); key(s['met'],f,u,c+2.13,.055); [box(s['met'],w-.012,w+.012,f(0,0,.03)[1],f(0,0,.075)[1],z,z+.22) for z in(c+.35,e-.6) for w in((a-.006) if hand>0 else (b+.006),)]
def door_glass(X,f,a,b,c,e,hand):   # one long bevelled looking glass
    s=S[X]; m=s['w']; t=.055; g=R(a+.17,b-.17,c+.22,e-.20); [rect(m,f,u,u+.17,c,e,t,turn=True,off=_o()) for u in(a,b-.17)]; [rect(m,f,a+.17,b-.17,p,q,t,off=_o()) for p,q in((c,c+.22),(e-.20,e))]; glassy(m,f,g,t,((0,0),(.012,.018),(.034,-.012),(.05,-.016))); grid(m,[[f(*p,0),f(*p,t)] for p in((a,c),(b,c),(b,e),(a,e),(a,c))],[[(i*.3,0),(i*.3,.03)] for i in range(5)]); u=b-.085 if hand>0 else a+.085; knob(s['met'],f,u,c+1.95,t,.040); key(s['met'],f,u,c+2.13,t)
X_ST={}
def ST(X,k): return X_ST.get(X,{}).get(k) or X_ST['mah'][k]
X_ST['mah']=dict(door=door_mah)
WGL=dict(wal=lambda H,two:(1.48 if two else .53,H-.70))   # where the doors carry a looking glass
def far_ward(X,W,D,H):
    m=S[X]['w']
    def f(): fbox((m,-W/2+.08,W/2-.08,0,D-.10,0,H-.28,'-y,-z,+z'),(m,-W/2,W/2,0,D,H-.28,H,'-y')); [rect(m,FR(D-.10),a+.2,b-.2,c,e,.012,off=(.3,.2),turn=True) for a,b in(((-W/2+.1,W/2-.1),) if W<3 else ((-W/2+.1,0),(0,W/2-.1))) for c,e in((.6,2.4),(2.75,H-.8))]; X in WGL and [rect('ff_mirror',FR(D-.10),a+.27,b-.27,*WGL[X](H,W>3),.02) for a,b in(((-W/2+.1,W/2-.1),) if W<3 else ((-W/2+.1,0),(0,W/2-.1)))]
    return f
def chest(X,W=3.0,D=1.6,H=3.2):
    """chest: two short drawers over graduated long ones"""
    s=S[X]; m=s['w']; d=D-.08; x0,x1=-W/2+.08,W/2-.08; f=FR(d); st=ST(X,'chest'); z0=st(X,x0,x1,d); top(ST(X,'ctop') or m,three(-W/2,W/2,D),H,ST(X,'cedge')) if X in X_ST and X_ST[X].get('ctop') else top(m,three(-W/2,W/2,D),H)
    rect(m,f,x0-.022,x1+.022,z0,H-.10,0.); [joined(m,SX(x0 if k<0 else x1,k),0,d,[(z0,z0+.18),(H-.30,H-.10)],.16,.022,edge=False) for k in(-1,1)]
    hs=np.array([1.,1.1,1.22,1.36]); hs=hs/hs.sum()*(H-.16-z0-.05); z=H-.16; o=S[X]['han']; S[X]['han']=st.__dict__.get('han',o)
    for i,h in enumerate(hs):
        a,b=x0+.07,x1-.07
        for p,q in(((a,-.02),(.02,b)) if i==0 else ((a,b),)): drawer(X,f,p,q,z-h+.035,z-.0,0.,h=False); u=(p+q)/2; w=(q-p)*.27; [pull(X,f,u+k*w,z-h/2+.02,.032,.13) for k in((-1,1) if i else (0,))]; key(s['met'],f,u,z-.11 if i else z-.10,.032)
        z-=h
    S[X]['han']=o
def foot_br(X,x0,x1,d,z=.42):   # shaped bracket feet under a small moulding
    m=S[X]['w']; brd(m,FR(d-.03),[(x0,0),(x0+.24,0),(x0+.30,.13),(x0+.42,.22),(x0+.62,.25),(x1-.62,.25),(x1-.42,.22),(x1-.30,.13),(x1-.24,0),(x1,0),(x1,z),(x0,z)],0,.03,back=False); [brd(m,SX(x0 if k<0 else x1,k),[(0,0),(.2,0),(.28,.2),(d-.42,.25),(d-.28,.16),(d-.24,0),(d,0),(d,z),(0,z)],-.03,0,back=False) for k in(-1,1)]; sweep(m,[(x,y,z) for x,y in three(x0,x1,d)],[(0,-.05),(.02,-.03),(.02,.0),(0,.02)],caps=False); return z
foot_br.han='cup'; X_ST['mah'].update(chest=foot_br)
def far_chest(X,W,D,H,z=.4):
    m=S[X]['w']
    def f(): fbox((X_ST.get(X,{}).get('ctop') or m,-W/2,W/2,0,D,H-.10,H,'-y,-z'),(m,-W/2+.08,W/2-.08,0,D-.08,z*.4,H-.10,'-y,-z,+z')); [(rect(m,FR(D-.08),-W/2+.16,W/2-.16,a,a+.52,.02,off=(a,.1)),rect(S[X]['met'],FR(D-.08),u-.12,u+.12,a+.24,a+.30,.04)) for a in np.linspace(z+.05,H-.75,4) for u in(-W*.22,W*.22)]
    return f
# ---------------- tables
def tab(X,P,z,frieze=.36,ins=.10,prof=MB,legs=(),lines=True,bead=True,kind=None):
    """table with a moulded top P, a frieze set back under it and legs at the given places"""
    s=S[X]; m=s['w']; top(m,P,z,prof,closed=True); N=offs(P,True); Q=[(x-n[0]*ins,y-n[1]*ins) for (x,y),n in zip(P,N)]; z1=z-.085; z0=z1-frieze; sweep(m,[(x,y,0) for x,y in Q],[(-.02,z0),(.012,z0+.004),(.012,z0+.030),(0,z0+.038),(0,z1)] if bead else [(-.02,z0),(0,z0),(0,z1)],True,caps=False)
    if lines and s.get('line'): [sweep(s['line'],[(x,y,0) for x,y in Q],[(.0025,h),(.0025,h+.010)],True,caps=False) for h in(z0+.075,z1-.045)]
    if s.get('band'): sweep(s['band'],[(x,y,0) for x,y in Q],[(.0025,z0+.06),(.0025,z0+.12)],True,caps=False); K=[(x-n[0]*.03,y-n[1]*.03) for (x,y),n in zip(P,N)]; J=[(x-n[0]*.14,y-n[1]*.14) for (x,y),n in zip(P,N)]; grid(s['band'],[[(*a,z+.002),(*b,z+.002)] for a,b in zip(K+K[:1],J+J[:1])],[[(i*.11,0),(i*.11,.05)] for i in range(len(K)+1)])
    zl=z0+.01 if (kind or s['leg']) in('flute','reed') and len(P)>8 else z1-.02
    for x,y in legs: leg(X,x,y,zl,np.sign(x) or 1,np.sign(y-np.mean([p[1] for p in P])) or 1,kind)
def stretch(m,A,z,h=.022,w=.045): [loft(m,[(a[0],a[1],z,0,0),(b[0],b[1],z,0,0)]) for a,b in()]; [tube(m,[(a[0],a[1],z+dz),(b[0],b[1],z+dz)],w*.6,4,cap=False) for (a,b),dz in zip(A,(0,.03))]
@piece('taboval_mah',2.4,1.6,2.42,src='Shipbuilder Fig. 110',zc=1.3)
def _(): L=[(sx*.83,.80+sy*.43) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; tab('mah',oval(1.2,.80,24,0,.80),2.42,.40,.09,legs=L); stretch('ff_mahog',((L[0],L[2]),(L[1],L[3])),.62)
@piece('tabround_mah',3.,3.,2.42,src='Shipbuilder Fig. 100',zc=1.3)
def _(): tab('mah',oval(1.5,1.5,28,0,1.5),2.42,.44,.12,legs=[(sx*.92,1.5+sy*.92) for sx in(-1,1) for sy in(-1,1)])
@piece('table_mv',7.8,2.3,2.42,src='place and size: plan of December 1911; form after Shipbuilder Fig. 100, a guess',zc=1.3)
def _(): tab('mah',[(3.9,0),(3.9,2.3),(-3.9,2.3),(-3.9,0)],2.42,.44,.10,legs=[(sx*3.45,1.15+sy*.82) for sx in(-1,1) for sy in(-1,1)])
@piece('tabside_mah',1.3,1.3,2.3,src='made up in the manner of the set; no photograph',zc=1.2)
def _():
    m='ff_mahog'; tab('mah',[(.65,0),(.65,1.3),(-.65,1.3),(-.65,0)],2.3,.40,.07,legs=[(sx*.50,.65+sy*.50) for sx in(-1,1) for sy in(-1,1)],lines=False); drawer('mah',FR(1.23),-.40,.40,1.87,2.17,0,k=False,h=False); knob('ff_brass',FR(1.23),0,2.02,.032); box(m,-.52,.52,.13,1.17,.72,.77)
def far_tab(X,P,z,frieze,legs,marble=None):
    m=S[X]['w']
    def f():
        n=len(P); k=max(1,n//10); Q=P[::k]; add(m,[(x,y,z) for x,y in Q],[tuple(range(len(Q)))],[[(x/4,y/2) for x,y in Q]]); grid(m,[[(x,y,z-.08),(x,y,z)] for x,y in Q+Q[:1]],[[(i*.1,0),(i*.1,.04)] for i in range(len(Q)+1)]); a=max(x for x,_ in legs)+.06; b0,b1=min(y for _,y in legs)-.06,max(y for _,y in legs)+.06; box(m,-a,a,b0,b1,z-.08-frieze,z-.08,skip='-z,+z'); [box(m,x-.05,x+.05,y-.05,y+.05,0,z-.4,skip='-z,+z') for x,y in legs]
    return f
far('taboval_mah')(far_tab('mah',oval(1.2,.80,24,0,.80),2.42,.4,[(sx*.83,.80+sy*.43) for sx in(-1,1) for sy in(-1,1)])); far('tabround_mah')(far_tab('mah',oval(1.5,1.5,28,0,1.5),2.42,.44,[(sx*.92,1.5+sy*.92) for sx in(-1,1) for sy in(-1,1)])); far('table_mv')(far_tab('mah',[(3.9,0),(3.9,2.3),(-3.9,2.3),(-3.9,0)],2.42,.44,[(sx*3.45,1.15+sy*.82) for sx in(-1,1) for sy in(-1,1)])); far('tabside_mah')(far_tab('mah',[(.65,0),(.65,1.3),(-.65,1.3),(-.65,0)],2.3,.4,[(sx*.5,.65+sy*.5) for sx in(-1,1) for sy in(-1,1)]))
piece('ward_mah',2.2,1.75,6.6,src='Shipbuilder Figs. 107 and 108 (side and cornice); the door is made up',zc=3.3)(lambda:ward('mah')); far('ward_mah')(far_ward('mah',2.2,1.75,6.6))
piece('ward2_mah',3.6,1.75,6.7,src='as ward_mah, doubled',zc=3.3)(lambda:ward('mah',3.6,1.75,6.7,True)); far('ward2_mah')(far_ward('mah',3.6,1.75,6.7))
piece('drawers_mah',3.0,1.6,3.2,src='Shipbuilder Fig. 109',zc=1.6)(lambda:chest('mah')); far('drawers_mah')(far_chest('mah',3.,1.6,3.2))
def hookf(F,u,v,d=0.,m='ff_brass'):   # double brass hat and coat hook
    poly(m,F,[(u+.028*cos(a),v+.055*sin(a)) for a in np.arange(8)*pi/4],d+.010); tube(m,[F(u,v+.02,d+.01),F(u,v+.01,d+.12),F(u,v+.07,d+.20),F(u,v+.14,d+.22)],(.014,.013,.012,.020),4); tube(m,[F(u,v-.03,d+.01),F(u,v-.07,d+.07),F(u,v-.05,d+.12),F(u,v+.0,d+.13)],(.013,.012,.011,.018),4)
# ---------------- chairs. The back leans on the plane below; seat rail 1.12 to 1.36, top of the seat about 1.5
def BP(y0=.24,z0=1.36,k=.125): return lambda u,v,d:(u,y0-(v-z0)*k+d,v)
def squeeze(D,k=.16): return lambda V:np.c_[V[:,0]*(1-k*np.clip(1-V[:,1]/D,0,1)),V[:,1:]]
def chair(X,W=1.5,D=1.55,arm=False,H=3.08):
    s=S[X]; m=s['w']; st=ST(X,'chair'); h=W/2-.07
    with moved(squeeze(D)):
        for k in(-1,1):
            leg(X,k*h,D-.07,1.14,k,1,st.get('leg')); box(m,k*h-.066,k*h+.066,D-.136,D-.004,1.12,1.36,skip='-z')
            loft(m,[(k*h,.045,0,.045,.050),(k*h,.20,1.10,.055,.062),(k*h,.225,1.40,.055,.060)]+[(k*(h+st.get('splay',.0)*t),.24-(z-1.36)*.125,z,.050-.010*t,.042-.010*t) for t,z in [(.45,2.1)]*(H-st.get('crest',.28)>2.2)+[(1.,H-st.get('crest',.28))]]); side=SX(k*(W/2-.012),k); rect(m,side,.24,D-.13,1.14,1.36); rect(m,TP(1.36),*sorted((k*(W/2-.012),k*(W/2-.10))),.24,D-.02)
        st['front'](X,W,D) if 'front' in st else rect(m,FR(D-.012),-h+.05,h-.05,1.14,1.36); rect(m,TP(1.36),-h,h,D-.10,D-.012)
        cush(s.get('seat') or s['cloth'],-W/2+.075,W/2-.075,.27,D-.075,1.36,1.405,.085,4,4,s.get('srep') or s['rep'],st.get('off',(0.,.25)),bul=.006); st['back'](X,BP(),W/2-.07,H)
        if arm: st['arm'](X,W,D)
def back_mah(X,F,h,H):   # humped crest with ears, four ribs that cross, low rail (Figs. 109 and 111)
    m=S[X]['w']; k=h/.68; P=[(-.60,H-.34),(-.3,H-.30),(0,H-.285),(.3,H-.30),(.60,H-.34),(.71,H-.29),(.74,H-.17),(.62,H-.155),(.42,H-.08),(.2,H-.012),(0,H),(-.2,H-.012),(-.42,H-.08),(-.62,H-.155),(-.74,H-.17),(-.71,H-.29)]; brd(m,F,[(u*k,v) for u,v in P],-.035,.03)
    box(m,-h,h,.135,.195,1.80,1.92,skip='-x,+x')
    for s in(-1,1):
        for a,b,c in((.46,.33,-.04),(.17,.02,-.40)): bend(m,F,crom([(s*a*k,H-.30),(s*b*k,2.42),(s*c*k,1.91)],3),bar(.022,-.022,.022),caps=False)
def arm_curl(X,W,D):   # arm that runs forward from the back post, rolls over and drops to the rail
    m=S[X]['w']; h=W/2-.07
    for s in(-1,1): tube(m,crom([(s*(h-.0),.13,2.26),(s*(h+.03),.50,2.24),(s*(h+.05),.92,2.21),(s*(h+.04),1.12,2.12),(s*(h+.02),1.13,1.96),(s*(h+.0),1.02,1.72),(s*h,1.04,1.36)],2),[.036,.036,.038,.040,.045,.050,.050,.045,.040,.036,.036,.040,.046],6)
X_ST['mah'].update(chair=dict(back=back_mah,arm=arm_curl,crest=.26,splay=.02))
def far_chair(X,W,D,H=3.08,arm=False,full=False):
    s=S[X]; m=s['w']; c=s['cloth']; sc=s.get('seat') or c; r=CREP.get(sc,1.); q=s.get('rep',1.); o=ST(X,'chair').get('off',(0.,.25)); yc=(D+.195)/2; bk=X if X in('mah','oak','wht','sat','wal') else ''
    def f():
        with moved(squeeze(D) if bk else lambda V:V): g()
    def g():
        h=W/2-.07; F=BP(); fbox((m,-W/2,W/2,.2,D-.02,1.14,1.38,'-z,+z'),(sc,-W/2+.06,W/2-.06,.22,D-.04,1.38,1.49,'-z,-y',(o[0],(yc-D-1.45)/r+o[1],0.,yc/r+o[1]))); y=lambda z:.24-(z-1.36)*.125; top_=dict(mah=H-.24,oak=1.80,wht=1.62,sat=1.64,wal=1.56).get(bk,H-.1)
        for x in(-h,h): stick(m,[(x,D-.08,0,.050),(x,D-.08,1.15,.066)]); stick(m,[(x,.045,0,.048),(x,.215,1.36,.058),(x*(.80 if bk=='oak' else 1.),y(top_),top_,.048)])
        if bk=='mah':
            k=h/.68; poly(m,F,[(u*k,v) for u,v in((-.71,H-.30),(.71,H-.30),(.74,H-.17),(.42,H-.08),(0,H),(-.42,H-.08),(-.74,H-.17))],.0); rect(m,F,-h,h,1.80,1.92); [poly(m,F,[(g*c_*k-.024,1.91),(g*c_*k+.024,1.91),(g*a_*k+.024,H-.29),(g*a_*k-.024,H-.29)],.0) for g in(-1,1) for a_,c_ in((.46,-.04),(.17,-.40))]
        elif bk in('wht','sat'):   # stuffed panel in a frame
            e=h+.030-(.02 if bk=='sat' else 0); z=H-(.05 if bk=='wht' else .0); g=.075; P=[(-e,1.57),(e,1.57),(e,z),(-e,z)]; grid(m,[[F(u,v,-.03),F(u,v,.03)] for u,v in(P[1],P[2],P[3],P[0])],[[(i*.4,0),(i*.4,.03)] for i in range(4)]); uv=lambda u,v:(u/q+.5,v/q+.02); poly(m,F,P,.03); poly(m,F,P[::-1],-.03); [poly(c,F,R(-e+g,e-g,1.57+g,z-g),d,uvf=uv) for d in(.045,-.04)]
        elif bk=='oak':
            k=h/.68; P=[(-.34,1.57),(.34,1.57),(.57,1.90),(.70,2.74),(.62,H-.10),(.18,H+.02),(-.18,H+.02),(-.62,H-.10),(-.70,2.74),(-.57,1.90)]; uv=lambda u,v:(u/q+.25,v/q-.41); poly(m,F,[(u*k,v) for u,v in P],.0); [poly(c,F,[(u*k*.86,2.30+(v-2.30)*.88) for u,v in P],d,uvf=uv) for d in(.045,-.02)]
        elif bk=='wal':   # stuffed all over
            w=h+.035; P=[(-w*.93,1.52),(w*.93,1.52),(w,H-.11),(w*.88,H-.02),(-w*.88,H-.02),(-w,H-.11)]; uv=lambda u,v:(u/q+.5,v/q+.10); [poly(c,F,P,d,uvf=uv) for d in(.05,-.055)]; grid(c,[[F(*p,.05),F(*p,-.055)] for p in P[1:]+P[:1]],[[uv(*p),uv(p[0]+.09,p[1])] for p in P[1:]+P[:1]])
        else: fbox((m,-h,h,.02,.07,H-.34,H-.04))
        if arm: [stick(m,[(x,.13,2.24,.045),(x*1.05,D-.62,2.20,.045),(x*1.05,D-.52,2.02,.045),(x*1.03,D-.62,1.38,.045)],-1) for x in(-h,h)]
    return f
def reg_chairs(X,src,W=1.5,WA=1.86,DA=1.72):
    piece('chair_'+X,W,1.56,3.05,src=src,zc=1.6)(lambda:chair(X,W,H=3.03)); far('chair_'+X)(far_chair(X,W,1.55,3.03)); piece('chairarm_'+X,WA+.1,DA+.02,3.12,src=src,zc=1.6)(lambda:chair(X,WA,DA,True,3.10)); far('chairarm_'+X)(far_chair(X,WA,DA,3.10,True))
reg_chairs('mah','Shipbuilder Figs. 109 and 111; the armed one is the same chair with arms added')
def stool(X,W=1.4,D=1.4,Z=1.42):
    s=S[X]; m=s['w']; h=W/2-.08; [leg(X,sx*h,D/2+sy*(D/2-.08),Z-.28,sx,sy,ST(X,'chair').get('leg')) for sx in(-1,1) for sy in(-1,1)]
    P=[(W/2-.01,.01),(W/2-.01,D-.01),(-W/2+.01,D-.01),(-W/2+.01,.01)]; sweep(m,[(x,y,0) for x,y in P],[(-.02,Z-.28),(0,Z-.27),(.006,Z-.09),(0,Z-.07),(-.04,Z-.07)],True); cush(s.get('seat') or s['cloth'],-W/2+.03,W/2-.03,.03,D-.03,Z-.07,Z-.0,.07,4,4,s.get('srep') or s['rep'],(0,.25),bul=.012,sides='flrb',pipe=s['gimp'],pr=.012)
def far_stool(X,W=1.4,D=1.4,Z=1.42): return lambda:(fbox((S[X]['w'],-W/2,W/2,0,D,Z-.28,Z-.07),(S[X].get('seat') or S[X]['cloth'],-W/2+.03,W/2-.03,.03,D-.03,Z-.07,Z+.05)),[box(S[X]['w'],x-.05,x+.05,y-.05,y+.05,0,Z-.28,skip='-z,+z') for x in(-.6,.6) for y in(.1,1.3)])
piece('stool_mah',1.4,1.4,1.48,src='made up in the manner of the set',zc=.9)(lambda:stool('mah')); far('stool_mah')(far_stool('mah'))
# ---------------- easy chair, stuffed all over, after the easy chairs of Figs. 94 and 95 and sitting room C 55
def easy(X,W=2.5,D=2.6,H=3.15):
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; g=s['pipe']; st=ST(X,'easy'); h=W/2-.10; in_=h-.34; za=st.get('za',2.02); fr=D-.14
    P=three(-h-.02,h+.02,fr+.01,.05); sweep(m,[(x,y,0) for x,y in P],[(-.03,.50),(0,.51),(.012,.56),(.012,.62),(0,.66)],caps=True); rect(m,TP(.655),-h-.02,h+.02,.05,fr+.01); [leg(X,k*(h-.08),y,.52,k,1 if y>1 else -1,st.get('leg','spade')) if y>1 else loft(m,[(k*(h-.10),.16,.52,.055,.055),(k*(h-.10),.03,0,.042,.042)]) for k in(-1,1) for y in(fr-.08,.16)]
    rep=lambda u:u/r; F=FR(fr); ext(c,[(fr,1.02),(fr+.02,.86),(fr,.65)],-in_,in_,3,r,o=(st.get('u',0.),.5)); cush(c,-in_-.02,in_+.02,.60,fr+.05,1.02,1.34,.11,6,5,r,st.get('off',(0,.30)),g,.015,.10,'f',bul=.035)
    q=.20; A=[(in_+.0,1.10),(in_-.01,1.50),(in_+.02,za-.18),(in_+.0,za-.06),(in_+.04,za+.06),(in_+.17,za+.12),(in_+.32,za+.09),(in_+.40,za-.02),(in_+.385,za-.13),(h,za-.24),(h+.01,1.2),(h,.65)]
    for k in(-1,1):
        ext(c,[(k*x,z) for x,z in A[:9]],.34,fr,4,r,'y',(0,.1),up=True); ext(c,[(k*x,z) for x,z in A[8:]],.34,fr,3,r,'y',(0,.95)); B=[(k*x,z) for x,z in A]+[(k*(in_),.65)]; cap(c,F,B,.0,r,(0,.5),g)
    bk=[(.70,1.15),(.66,1.6),(.56,2.1),(.47,H-.42),(.46,H-.24),(.38,H-.06),(.24,H),(.11,H-.07),(.06,H-.22),(.08,H-.6),(.05,.65)]; lift=st.get('lift',.12); ext(c,bk,-h+.05,h-.05,8,r,o=(st.get('u',0.),.12),up=True,k=lambda t:(1.,-lift*abs(2*t-1)**2.5))
    for k in(-1,1): cap(c,SX(k*(h-.05),k),[(y,z-lift) for y,z in bk]+[(.38,.65-lift)],0.,r,(0,.5),g)
def far_easy(X,W=2.5,D=2.6,H=3.15):
    c=S[X]['cloth']; m=S[X]['w']; h=W/2-.10; r=CREP.get(c,1.); st=ST(X,'easy') if X in X_ST else {}; u=st.get('u',0.); o=st.get('off',(0.,.30)); yc=(D+.51)/2; a=(-(D+.20)/2/r,.1-1.1/r)
    return lambda:(fbox((c,-h+.3,h-.3,.5,D-.1,.65,1.44,'-z,-y,-x,+x',(o[0],(yc-D-1.34)/r+o[1],0.,yc/r+o[1])),(c,-h,-h+.40,.2,D-.14,.65,2.08,'-z',(0.,.5,a[0],a[1])),(c,h-.40,h,.2,D-.14,.65,2.08,'-z',(0.,.5,a[0],a[1])),(c,-h+.06,h-.06,.06,.56,.65,H-.06,'-z',(u,.12-1.15/r,0.,0.)),(m,-h,h,.08,D-.12,.50,.66,'-z,+z')),[stick(m,[(x,y,0,.045),(x,y,.52,.066)]) for x in(-h+.09,h-.09) for y in(.16,D-.22)])
X_ST['mah']['easy']=dict(za=1.98,lift=.12)
piece('easy_mah',2.5,2.6,3.15,src='Shipbuilder Figs. 94 and 95; Olympic C 55',zc=1.5)(lambda:easy('mah')); far('easy_mah')(far_easy('mah'))
# ---------------- sofa with one closed end, after Fig. 107: straight back with a moulded top rail, reeded seat rail; loose cushion as in Fig. 100
def studs(m,F,P,d=0.,r=.018):
    for u,v in P: grid(m,[[F(u+cos(a)*r,v+sin(a)*r,d),F(u,v,d+r*1.2)] for a in np.linspace(0,2*pi,6)],[[(0,0)]*2]*6)
def cushion(m,k,h,rep=2.,o=(0.,0.),trim=None,n=6):
    q=np.sin(np.linspace(-1,1,n+1)*pi/2); X=lambda u,v:u*(1-.10*(1-v*v)*abs(u)); Z=lambda u,v:h*.56*((1-abs(u)**2.4)*(1-abs(v)**2.4))**.72*(1+.06*sin(u*5+v*3)); P=lambda s_:[[(X(u,v)*k/2,X(v,u)*k/2,s_*Z(u,v)+.03*(abs(u*v))**3) for v in q] for u in q]
    U=[[(u*k/2/rep+o[0],v*k/2/rep+o[1]) for v in q] for u in q]; grid(m,P(1),U); grid(m,P(-1),U,flip=True)
    if trim: G=P(0); r=[*(G[i][0] for i in range(n)),*(G[n][j] for j in range(n)),*(G[i][n] for i in range(n,0,-1)),*(G[0][j] for j in range(n,0,-1))]; tube(trim,r+r[:1],.016,3,cap=False)
def loose(X,x,y,z,k=1.25,lean_=62,yaw=0.,mat_=None,trim=None,off=(0.,.25)):   # square cushion that leans; its lower edge stands at (x,y,z)
    s=S[X]
    with moved(lambda V:spin(yaw)(lean(lean_)(V-[0,-k/2,0]))+[x,y,z]): cushion(mat_ or s['cloth'],k*1.06,.50,s['rep'],off,trim or s['pipe'])
def sofa_mah(X='mah',W=5.94,D=2.24,H=2.88):
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; g=s['pipe']; a,b=-W/2,W/2; zr=.70
    for u in(a+.09,b-.09): [taper(m,u,y,zr,.062,.045) for y in(D-.10,.12)]
    REED=[(-.03,zr),(.0,zr+.01),(.018,zr+.035),(0,zr+.06),(.018,zr+.085),(0,zr+.11),(.018,zr+.135),(0,zr+.16),(-.03,zr+.18)]; sweep(m,[(b,.02,0),(b,D,0),(a,D,0)],REED,caps=False); rect(m,SX(a,-1),0,D,zr,H-.10,turn=True); [ring(m,SX(a,-1),R(.12,D-.12,p,q),[(0,0),(.012,.014),(.036,.014),(.05,0)]) for p,q in((zr+.12,1.52),(1.62,H-.22))]
    RAIL=[(-.30,H-.02),(-.26,H),(-.02,H),(.018,H-.03),(.010,H-.06),(.030,H-.085),(.010,H-.12),(-.03,H-.14)][::-1]; sweep(m,[(b,.27,0),(a+.27,.27,0),(a+.27,D,0)],RAIL); box(m,a-.01,a+.02,0,D,H-.12,H,skip='-y'); box(m,b-.03,b,0,.24,zr+.17,H-.12); box(m,a,a+.26,D-.02,D+.012,zr+.17,H-.11)
    studs('ff_brass',TP(H),[(x,.13) for x in np.linspace(a+.75,b-.3,7)]+[(a+.13,y) for y in(.9,1.8)])
    bk=[(.50,1.22),(.50,1.55),(.45,2.0),(.36,2.45),(.28,H-.13)]; ext(c,bk+[(.21,H-.115)],a+.40,b-.02,8,r,o=(.5,.02),up=True); cap(c,SX(b-.03,1),[(.05,zr+.15),(.5,zr+.15)]+bk[1:]+[(.05,H-.13)],.004,r)
    en=[(a+y-.02,z) for y,z in bk]; ext(c,en+[(a+.19,H-.115)],.36,D-.03,3,r,'y',o=(0.,.02),up=True); grid(c,[[(a+y-.02,.365,z),(a+.405,y,z)] for y,z in bk[1:]+[(.21,H-.115)]],[[(k*.08,z/r) for k in(0,1)] for y,z in bk[1:]+[(.21,H-.05)]])
    cap(c,FR(D-.03),[(a+.03,zr+.18),(en[0][0],zr+.18)]+en+[(a+.03,H-.13)],.0,r); cush(c,a+.36,b-.01,.40,D+.02,zr+.17,1.36,.10,9,4,r,(.5,.30),g,.016,.03,'fl',bul=.03)
    loose(X,a+.92,1.02,1.40,1.35,66,72)
def far_sofa(X,W=5.94,D=2.24,H=2.88,zr=.70,hb=None):
    s=S[X]; m=s['w']; c=s['cloth']; hb=hb or H; r=CREP.get(c,1.); xc=(.33+.02)/2; yc=(D+.42)/2; o=(.5-xc/r,.02-1.22/r,0.,yc/r+.30)
    return lambda:(fbox((c,-W/2+.3,W/2,.36,D,zr+.15,1.44,'-z,-y,-x',(o[0],(yc-D-1.44)/r+.30,0.,o[3])),(c,-W/2+.3,W/2,.05,.40,1.4,hb-.1,'-z,+z,-x',o),(m,-W/2,W/2,.0,.28,hb-.12,hb),(m,-W/2,W/2,.05,D-.02,zr,zr+.16,'-z,+z')),[stick(m,[(x,y,0,.045),(x,y,zr,.062)]) for x in(-W/2+.09,W/2-.09) for y in(.12,D-.10)],box(m,-W/2,-W/2+.28,0,D,zr,H,skip='-z,-y',grain='z'))
def fcush(m,x,y,z,k,ln,yaw):   # loose cushion for the distance
    with moved(lambda V:spin(yaw)(lean(ln)(V-[0,-k/2,0]))+[x,y,z]): add(m,[(0,0,.27)]+[(a*k*.5,b*k*.5,0) for a,b in((1,1),(-1,1),(-1,-1),(1,-1))],[(0,1+i,1+(i+1)%4) for i in range(4)],[[(0,0)]*3]*4)
def far_sofa2(X,W,D,tf,zr,arm,fx,o=.0,ou=.5):
    """far version of the sofas with two arms. tf: height of the back as in sofa2; zr: under edge of the rail; arm: open, full or roll; fx: where the front legs stand"""
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; w=W/2-.14; F=BP(.40,1.36,.12); ov=o+.02+.16/r-(D-.39)/2/r; yc=(D+.33)/2; us=(-1.,-.5,0.,.5,1.) if abs(tf(0)-tf(1))>.15 else (-1.,0.,1.)
    def f():
        grid(c,[[F(a*w,1.24,.05),F(a*w,tf(a)-.06,.05)] for a in us],[[(a*w/r+ou,(z-1.24)/r+o+.02) for z in(1.24,tf(a)-.06)] for a in us]); grid(m,[[F(a*(w+.045),z,d) for z,d in((tf(a)-.085,.055),(tf(a),.045),(tf(a),-.045),(1.0,-.045))] for a in us],[[(a*w/4,k*.1) for k in range(4)] for a in us])
        grid(c,[[(x,.36,1.43),(x,D-.03,1.43),(x,D-.02,1.16)] for x in(-w,w)],[[(x/r+ou,(yc-y)/r+ov) for y in(.36,D-.03,D+.24)] for x in(-w,w)]); box(m,-W/2+.09,W/2-.09,.08,D-.06,zr,1.16,skip='-z,+z,-y'); [stick(m,[(x,y,0,.040),(x,y,zr,.062)]) for x,y in[*((x,D-.13) for x in fx),(-W/2+.16,.15),(W/2-.16,.15)]]
        for q in(-1,1):
            x=q*(w+.02); y1=D-.12
            if arm=='open': stick(m,[(x,.28,2.34,.045),(x,.75,2.12,.045),(x,D-.45,2.06,.050),(x,D-.46,1.16,.045)],-1)
            elif arm=='full': [poly(c,SX(x,k*q),[(.30,1.14),(y1,1.14),(y1,2.12),(.70,2.20),(.30,2.36)],.04,uvf=lambda u,v:(u/r,v/r+.3)) for k in(-1,1)]; grid(m,[[(x-.05,y,z),(x+.05,y,z)] for y,z in((.24,2.44),(.70,2.24),(y1+.06,2.17))],[[(y/4,0),(y/4,.05)] for y in(.24,.7,y1)]); box(m,x-.055,x+.055,y1-.05,y1+.05,1.14,2.17,skip='-z,+z,-y')
            else: Q=[(.33,2.80),(.62,2.76),(1.02,2.30),(1.50,2.08),(1.98,2.0),(1.98,1.72),(1.72,1.68),(1.66,1.14)]; [poly(c,SX(x,k*q),[(.33,1.14)]+Q[7:6:-1]+[(1.72,1.95)]+Q[3:0:-1]+[(.33,2.76)],.05,uvf=lambda u,v:(u/r,v/r+.3)) for k in(-1,1)]; grid(m,[[(x-.085,y,z),(x+.085,y,z)] for y,z in Q],[[(l/4,0),(l/4,.08)] for l in cum(Q)])
    return f
piece('sofa_mah',6.0,2.3,2.9,src='Shipbuilder Fig. 107; loose cushion Fig. 100',zc=1.4)(lambda:sofa_mah()); far('sofa_mah')(far_sofa('mah'))
# ---------------- washstands
def splash(m,F,x0,x1,z0,h,h2=None,t=.07):   # marble back, higher in the middle with hollow shoulders
    w=x1-x0; h2=h2 or h*.62; P=[(x0,z0),(x1,z0),(x1,z0+h2*.8),(x1-.05,z0+h2),(x1-.16,z0+h2),(x1-.21,z0+h2+(h-h2)*.45),(x1-.32,z0+h),(x0+.32,z0+h),(x0+.21,z0+h2+(h-h2)*.45),(x0+.16,z0+h2),(x0+.05,z0+h2),(x0,z0+h2*.8)]; n=len(P); add(m,[F(*p,d) for d in(t,0) for p in P],[tuple(range(n))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],[[(a/2.4,b/2.4) for a,b in P]]+[[(P[i][0]/2.4,P[i][1]/2.4),(P[(i+1)%n][0]/2.4,P[(i+1)%n][1]/2.4),(P[(i+1)%n][0]/2.4+.03,P[(i+1)%n][1]/2.4+.03),(P[i][0]/2.4+.03,P[i][1]/2.4+.03)] for i in range(n)])
def ringholder(F,u,v,d,r=.075,m='ff_nick'):   # bracket ring with a tooth glass
    tube(m,[F(u,v,d),F(u,v,d+.05)],.014,3,cap=False); c=F(u,v,d+.05+r); lathe(m,[(r*.94,-.012),(r,.012)],c,8); tumbler(c[0],c[1],c[2]-.12,1.15)
def towelrail(x,s,y0,y1,z,m='ff_nick',tw=True):   # on the side of a washstand
    [tube(m,[(x,y,z),(x+s*.13,y,z)],(.022,.012),5) for y in(y0,y1)]; tube(m,[(x+s*.13,y0-.03,z),(x+s*.13,y1+.03,z)],.013,5); towel(x+s*.13,(y0+y1)/2,z,s,(y1-y0)*.80) if tw else 0
def doors2(X,f,x0,x1,z0,z1,st=.12,line=True):   # a pair of small cupboard doors with knobs
    s=S[X]
    for k,(a,b) in enumerate(((x0,(x0+x1)/2-.006),((x0+x1)/2+.006,x1))): joined(s['w'],f,a,b,[(z0,z0+st),(z1-st,z1)],st,.03,line=s.get('line') if line else None,prof=[(0,0),(.010,.010),(.026,-.014),(.038,-.014),(.07,-.003)],ln=.02); knob(s['met'],f,b-.05 if k==0 else a+.05,(z0+z1)/2+.08,.03,.030)
def ws1_mah(X='mah'):
    s=S[X]; m=s['w']; mb=s['marb']; W,D,Z=2.36,1.68,2.62; h=W/2-.06; d=D-.09; f=FR(d); cy=.98
    slabhole(mb,-W/2,W/2,.0,D-.05,Z,0,cy,.66,.44,lambda x:.05*cos(x/(W/2)*pi*.5)**2)
    for k in(-1,1):   # sides and front: a frieze with two lined panels over a moulding, cupboard below
        q=SX(k*h,k); rect(m,q,0,d,Z-.55,Z-.12); ring(s['line'],q,R(.12,d-.12,Z-.46,Z-.20),[(0,.002),(.009,.002)]) if s.get('line') else 0; joined(m,q,.0,d-.03,[(.26,.40),(Z-.74,Z-.58)],.14,.0,line=s.get('line'),edge=False,prof=[(0,0),(.012,.012),(.03,.012),(.045,.0)])
        turned(m,k*(h-.10),d-.13,[(.040,0),(.074,.12),(.045,.20),(.060,.27)],6); box(m,k*(h-.10)-.05,k*(h-.10)+.05,.05,.15,0,.27,skip='+z,-z')
    rect(m,f,-h,h,Z-.55,Z-.12); [ring(s['line'],f,R(a,b,Z-.46,Z-.20),[(0,.002),(.009,.002)]) for a,b in((-h+.12,h-.12),)] if s.get('line') else 0
    sweep(m,[(x,y,Z-.55) for x,y in three(-h,h,d)],[(0,-.05),(.02,-.03),(.035,0),(.0,.02)],caps=False); f2=FR(d-.03); rect(m,f2,-h,h,.26,Z-.58); doors2(X,f2,-h+.12,h-.12,.33,Z-.63); sweep(m,[(x,y,.26) for x,y in three(-h,h,d-.03)],[(0,-.03),(.03,-.02),(.03,.02),(0,.05)],caps=False)
    [brd(m,FR(d-.04),[(k*h,Z-.55),(k*(h-.12),Z-.55),(k*(h-.10),Z-.66),(k*(h-.03),Z-.72),(k*h,Z-.80)][::k],0,.045,back=False) for k in(-1,1)]
    B=FR(.0); splash(mb,B,-W/2+.06,W/2-.06,Z,.86,.42); [tap('ff_nick',x,.30,Z) for x in(-.30,.30)]; lathe('ff_nick',[(.03,0),(.03,.05),(.016,.07),(0,.075)],(0,.28,Z),6); [ringholder(B,x,Z+.55,.07) for x in(-.52,.52)]; soapdish(.80,.52,Z+.002)
    F=FR(.40); zz=Z+.98; box(m,-.92,.92,0,.40,zz,zz+2.36,skip='-y'); mirr(X,.90,zz-.0,zz+2.60,FR(.38),zz+.30,zz+2.18,.05,.15,top_=True); [joined(m,SX(k*.92,k),0,.38,[(zz,zz+.2),(zz+2.2,zz+2.36)],.09,.0,edge=False,prof=[(0,0),(.012,.010),(.03,.010),(.045,.0)]) for k in(-1,1)]; knob(s['met'],F,.78,zz+1.1,.05,.028); key(s['met'],F,.78,zz+1.24,.05)
    towelrail(h,1,.35,1.35,Z-.66)
def fglass(m,F,hw,z0,z1,drop=.30,d=.02):
    """looking glass with a bowed head for the distance"""
    P=lambda i:[(-hw+i,z0+i),(hw-i,z0+i),(hw-i,z1-drop),(hw*.55,z1-drop*.22-i),(-hw*.55,z1-drop*.22-i),(-hw+i,z1-drop)]; poly(m,F,P(0.),d); poly('ff_mirror',F,P(.09),d+.012)
def far_ws(X,W,D,Z,zt,hw,basin=(0,)):
    s=S[X]; m=s['w']; bow=X in('oak','wht','wal')
    def f():
        fbox((s['marb'],-W/2,W/2,0,D-.04,Z-.10,Z,'-y,-z'),(s['marb'],-W/2+.06,W/2-.06,0,.07,Z,Z+.8,'-y,-z')); box(m,-W/2+.06,W/2-.06,0,D-.1,.2,Z-.1,skip='-y,-z,+z',grain='z'); [poly('ff_china',TP(Z),oval(.55,.38,8,x,.95),.006) for x in basin]
        if bow: X!='wht' and fbox((m,-W/2+.06,W/2-.06,0,.35,Z+.97,Z+1.05,'-y')); fglass(m,FR(.06),hw,Z+1.10,zt,.34)
        else: fbox((m,-hw,hw,0,.36,Z+1.,zt,'-y')); rect('ff_mirror',FR(.36),-hw+.2,hw-.2,Z+1.25,zt-.25,.02)
    return f
piece('ws1_mah',2.55,1.7,6.25,src='Shipbuilder Fig. 100; towel rail made up',zc=2.9)(lambda:ws1_mah()); far('ws1_mah')(far_ws('mah',2.36,1.7,2.62,6.0,.92))
def ws2(X,W=4.0,D=1.75,Z=2.62,legs=False,mir=None):
    """washstand with two basins in one slab"""
    s=S[X]; m=s['w']; mb=s['marb']; h=W/2-.07; d=D-.10; f=FR(d); hx=W/4
    for k in(-1,1): slabhole(mb,*(sorted((0,k*W/2))),0.,D-.05,Z,k*hx,.98,.60,.42,None,16,edge=False)
    P=three(-W/2,W/2,D-.05); sweep(mb,[(x,y,Z) for x,y in P],OG,uvs=(lambda L:L/2.4,lambda v:v*.07)); rect(m,f,-h,h,Z-.52,Z-.12); [rect(m,SX(k*h,k),0,d,Z-.52,Z-.12) for k in(-1,1)]; sweep(m,[(x,y,Z-.52) for x,y in three(-h,h,d)],[(0,-.05),(.02,-.03),(.035,0),(0,.02)],caps=False)
    if s.get('line'): [ring(s['line'],q,R(a,b,Z-.44,Z-.20),[(0,.002),(.009,.002)]) for q,a,b in((f,-h+.10,-.08),(f,.08,h-.10),(SX(h,1),.1,d-.1),(SX(-h,-1),.1,d-.1))]
    if s.get('band'): [ring(s['band'],q,R(a,b,Z-.48,Z-.16),[(0,.002),(.05,.002)]) for q,a,b in((f,-h+.02,h-.02),(SX(h,1),.02,d-.02),(SX(-h,-1),.02,d-.02))]
    return m,mb,h,d,f,hx
def fittings2(X,Z,hx,B,zs=.86):   # two pairs of lever taps, ribbed soap dish between, four glasses
    for k in(-1,1): [tap('ff_nick',k*hx+x,.30,Z) for x in(-.25,.25)]; ringholder(B,k*(hx-.44),Z+.52,.07); ringholder(B,k*(hx+.44),Z+.52,.07)
    soapdish(0,.42,Z+.002)
def ws2_mah(X='mah'):
    m,mb,h,d,f,hx=ws2(X); Z=2.62; s=S[X]; f2=FR(d-.03); rect(m,f2,-h,h,.26,Z-.54); doors2(X,f2,-h+.12,-.05,.33,Z-.60); doors2(X,f2,.05,h-.12,.33,Z-.60); sweep(m,[(x,y,.26) for x,y in three(-h,h,d-.03)],[(0,-.03),(.03,-.02),(.03,.02),(0,.05)],caps=False)
    for k in(-1,1): joined(m,SX(k*h,k),0,d-.03,[(.26,.40),(Z-.70,Z-.55)],.14,.0,line=s.get('line'),edge=False,prof=[(0,0),(.012,.012),(.03,.012),(.045,.0)]); turned(m,k*(h-.10),d-.13,[(.040,0),(.074,.12),(.045,.20),(.060,.27)],6)
    B=FR(0.); splash(mb,B,-1.9,1.9,Z,.80,.42); fittings2(X,Z,hx,B); zz=Z+.84; mirr(X,1.42,zz-.07,zz+2.70,FR(.03),zz+.42,zz+2.36,.09,.18); box(m,-1.50,1.50,.05,.46,zz+.02,zz+.07); gall([(1.48,.08),(1.48,.44),(-1.48,.44),(-1.48,.08)],zz+.07,.10); [brd(m,SX(k*1.1,k),[(.03,zz-.26),(.12,zz-.20),(.20,zz-.06),(.40,zz+.02),(.03,zz+.02)],-.02,.02) for k in(-1,1)]; towelrail(h,1,.35,1.35,Z-.66)
piece('ws2_mah',4.1,1.75,6.3,src='Shipbuilder Fig. 110; towel rail made up',zc=2.9)(lambda:ws2_mah()); far('ws2_mah')(far_ws('mah',4.,1.75,2.62,6.1,1.45,(-1.,1.)))
# ---------------- fixed bed with the folding Pullman berth above it, shut up against the wall as by day (Figs. 109 and 111, A-37)
def pullman(X,L=6.4,z0=4.30,z1=6.22,t=.52):
    s=S[X]; m=s['w']; a,b=-L/2,L/2; F=FR(t-.03); box(m,a,b,0,t-.03,z0,z1,skip='-y,+y'); st=ST(X,'pull')
    xs=np.linspace(a,b,4); [rect(m,F,u-.09,u+.09,z0+.20,z1-.16,.0,turn=True) for u in xs[1:-1]]; [rect(m,F,p,q,z0+.20,z1-.16,.0,turn=True) for p,q in((a,a+.14),(b-.14,b))]; rect(m,F,a,b,z1-.16,z1,0.); rect(m,F,a,b,z0,z0+.20,0.)
    for p,q in zip(xs,xs[1:]): u0,u1=p+(.14 if p==a else .09),q-(.14 if q==b else .09); st(X,F,u0,u1,z0+.20,z1-.16)
    sweep(m,[(b,t-.03,z0),(a,t-.03,z0)],[(-.03,-.05),(.025,-.03),(.045,.02),(.045,.09),(.02,.13),(0,.17)]); sweep(m,[(b,t-.03,z1),(a,t-.03,z1)],[(0,-.09),(.03,-.05),(.035,0),(0,.02)])
    for u in(a+.5,b-.5): box('ff_brass',u-.05,u+.05,t-.03,t+.02,z1-.12,z1+.05,skip='-y'); knob('ff_brass',F,u,z1-.19,.0,.028)
    for u,k in((a,-1),(b,1)): tube('ff_brass',[(u+k*.03,.04,z1+.35),(u+k*.03,t-.10,z1-.08),(u+k*.03,t-.08,z0+.55)],.016,4); poly('ff_brass',SX(u,k),[(.10+.05*cos(q),z1+.0+.10*sin(q)-.2) for q in np.arange(6)*pi/3],.012)
def pull_mah(X,F,a,b,c,e): s=S[X]; ring(s['w'],F,R(a,b,c,e),[(0,0),(.012,.010),(.034,-.016),(.05,-.018)]); rect(s['w'],F,a+.05,b-.05,c+.05,e-.05,-.018,turn=True,off=_o()); s.get('line') and ring(s['line'],F,R(a+.16,b-.16,c+.16,e-.16),[(0,-.016),(.009,-.016)])
X_ST['mah']['pull']=pull_mah
def far_bunk(X,W,**k):
    if X=='mah': k=dict(ends=open_mah(3.36),side=lee_mah,wall=2.54,band=True,**k)
    g=far_bed(X,W,6.5,**k); return lambda:(g(),fbox((S[X]['w'],-3.2,3.2,0,.5,4.3,6.22,'-y')))
piece('bunk_mah',6.5,2.6,6.6,body=[(-3.25,3.25,0,2.6,0,2.6),(-3.25,3.25,0,.55,4.2,6.3)],src='Shipbuilder Figs. 109 and 111; Titanic A-37',zc=3.)(lambda:(bed_mah(2.58,6.46,3.36),pullman('mah',6.36))); far('bunk_mah')(far_bunk('mah',2.6))
# ---------------- writing table: the dressing table without its glass; a low back with two little drawers, pigeon holes, and the ship's writing things
def paperrack(m,x,y,z,w=.9,gm='ff_brass'):   # rack with notepaper and envelopes
    for i,(h,c) in enumerate(((.42,'ff_paper'),(.34,'ff_paper'),(.25,'ff_paper'))): box(m,x-w/2,x+w/2,y+.10*i,y+.10*i+.018,z,z+h*.75,skip='-z'); box(c,x-w*.40,x+w*.36-.05*i,y+.10*i+.030,y+.10*i+.075,z+.02,z+h,skip='-z')
    [box(m,x+k*w/2-.012,x+k*w/2+.012,y,y+.24,z,z+.20,skip='-z') for k in(-1,1)]
def inkstand(x,y,z,m='ff_brass'): box(m,x-.24,x+.24,y-.10,y+.10,z,z+.025,skip='-z'); [(lathe('pane',[(.055,.025),(.055,.12),(.03,.135)],(x+k*.13,y,z),6),lathe(m,[(.036,.135),(.030,.165),(0,.172)],(x+k*.13,y,z),6)) for k in(-1,1)]; tube('ff_dark',[(x-.20,y+.075,z+.035),(x+.22,y+.07,z+.035)],.010,3)
def blotter(x,y,z,w=1.25,d=.88,m='ff_leath'): box(m,x-w/2,x+w/2,y-d/2,y+d/2,z,z+.022,skip='-z'); rect('ff_paper',TP(z+.024),x-w/2+.05,x+w/2-.05,y-d/2+.05,y+d/2-.05); [poly(m,TP(z+.028),[(x+a*w/2,y+b*d/2),(x+a*(w/2-.24),y+b*d/2),(x+a*w/2,y+b*(d/2-.24))][::a*b],0.) for a in(-1,1) for b in(-1,1)]
def desk_back(X,W,Z,y1=.58,h=.62,k=True):   # low back: a drawer at each end, open pigeon holes between, top with a gallery
    s=S[X]; m=s['w']; a,b=-W/2,W/2; q=.62; box(m,a,b,.02,.05,Z,Z+h,skip='-z,-y'); 
    for x0,x1 in((a,a+q),(b-q,b)): box(m,x0,x1,.05,y1,Z,Z+h,skip='-z,-y,+y'); rect(m,FR(y1),x0,x1,Z,Z+h,0.); [(drawer(X,FR(y1),x0+.03,x1-.03,Z+c,Z+c+h/2-.045,0.,k=False,h=False),knob(s['met'],FR(y1),(x0+x1)/2,Z+c+h/4-.02,.03,.026)) for c in(.03,.03+h/2-.01)]
    box(m,a+q,b-q,.05,y1-.04,Z+h-.04,Z+h); n=3; [box(m,x-.010,x+.010,.05,y1-.08,Z,Z+h-.04,skip='-z,+z,-y') for x in np.linspace(a+q,b-q,n+2)[1:-1]]; box(m,a+q,b-q,.05,y1-.08,Z+h*.46,Z+h*.46+.018,skip='-y,-x,+x'); gall([(b-.02,.06),(b-.02,y1-.02),(a+.02,y1-.02),(a+.02,.06)],Z+h,.10) if k else 0
    [box('ff_paper',x-.13,x+.13,.10,y1-.14,Z+c,Z+c+t,skip='-z,-y') for x,c,t in((a+q+.21,h*.46+.018,.05),(b-q-.22,.0,.09))]
def wt_mah():
    m='ff_mahog'; W,D,Z=3.14,1.78,2.50; h=W/2-.06; f=D-.10; F=FR(f); top(m,three(-W/2,W/2,D),Z); ring('ff_line',TP(Z),R(-W/2+.16,W/2-.16,.70,D-.13),[(0,.002),(.009,.002)]); rect('ff_baize',TP(Z),-W/2+.17,W/2-.17,.71,D-.14,.002)
    lo=[(-h,1.80),(-.86,1.80),(-.78,1.74),(-.68,1.80),(-.62,1.93),(-.50,1.98),(.50,1.98),(.62,1.93),(.68,1.80),(.78,1.74),(.86,1.80),(h,1.80)]; brd(m,F,lo+[(h,Z-.12),(-h,Z-.12)],-.04,0.,back=False)
    [rect(m,SX(s*h,s),.05,f,1.80,Z-.12) for s in(-1,1)]; [box(m,s*h-(.12 if s>0 else 0),s*h+(0 if s>0 else .12),f-.12,f+.012,1.74,Z-.12,skip='+z') for s in(-1,1)]
    for s in(-1,1): turned(m,s*(h-.06),f-.05,[(0,0),(.045,0),(.052,.05),(.036,.14),(.046,.20),(.072,1.20),(.092,1.38),(.086,1.50),(.054,1.59),(.082,1.65),(.082,1.69),(.058,1.74)],8); taper(m,s*(h-.06),.11,1.84)
    drawer('mah',F,-h+.15,-.72,1.89,Z-.17); drawer('mah',F,.72,h-.15,1.89,Z-.17); drawer('mah',F,-.65,.65,2.05,Z-.17); desk_back('mah',W-.16,Z)
    blotter(0,1.18,Z+.002); inkstand(.0,.76,Z+.002); paperrack(m,.98,.72,Z+.002,.72)
piece('wt_mah',3.2,1.8,3.25,src='made up from the dressing table of A-37; no photograph of a mahogany one',zc=1.7)(lambda:wt_mah())
def far_wt(X,W,D,Z,H,back=.58):
    s=S[X]; m=s['w']
    return lambda:(fbox((m,-W/2,W/2,0,D,Z-.08,Z,'-z'),(m,-W/2+.06,W/2-.06,.04,D-.1,Z-.55,Z-.08,'-z,+z,-y'),(m,-W/2+.1,W/2-.1,.02,back,Z,H,'-z,-y')),rect('ff_baize' if X=='mah' else 'ff_leath',TP(Z),-W/2+.18,W/2-.18,.72,D-.17,.006) if X in('mah','oak','wal') else 0,[box(m,x-.05,x+.05,y-.05,y+.05,0,Z-.5,skip='-z,+z') for x in(-W/2+.14,W/2-.14) for y in(.12,D-.15)])
far('wt_mah')(far_wt('mah',3.14,1.78,2.5,3.12))
def far_tri(X,W,D,Z,hw,z0,z1,wing,low,back=None):
    """far version of a dressing table with three glasses. wing: (half width, from, to, angle, hinge x, hinge y, shift); low: boxes under the glasses"""
    m=S[X]['w']
    def f():
        fbox((m,-W/2,W/2,0,D,Z-.08,Z,'-z'),(m,-W/2+.06,W/2-.06,.04,D-.1,Z-.55,Z-.08,'-z,+z,-y'),*[(m,*b) for b in low]); [stick(m,[(x,y,0,.045),(x,y,Z-.5,.066)]) for x in(-W/2+.14,W/2-.14) for y in(.12,D-.15)]; fglass(m,FR(.12),hw,z0,z1,.42)
        w,a,b,g,hx,hy,sh=wing
        for k in(-1,1):
            with moved(lambda V,k=k:spin(k*g,k*hx,hy)(V+[k*sh,0,0])): fglass(m,FR(hy),w,a,b,.34)
    return f
def far_kd(X,W,xi,z0,mir=None,back=None,D=1.56,Z=2.48):
    """far version of a kneehole desk: pedestals outside xi from z0 up, then the glass mir=(half width,from,to) or the shelves back=(half width,depth,height)"""
    m=S[X]['w']; h=W/2-.07
    def f():
        fbox((m,-W/2,W/2,0,D,Z-.08,Z,'-y,-z'),(m,-h,-xi,0,D-.07,z0,Z-.08,'-y,-z,+z'),(m,xi,h,0,D-.07,z0,Z-.08,'-y,-z,+z'),(m,-xi,xi,.9,D-.07,Z-.5,Z-.08,'-y,-x,+x,+z')); z0 and [stick(m,[(q*x,y,0,.04),(q*x,y,z0,.062)]) for q in(-1,1) for x,y in((W/2-.20,.80),(xi+.08,D-.15))]
        if mir: a,p,q=mir; fbox((m,-a,a,.08,.16,p+.10,q,'-z,-y'),(m,-a*1.35,a*1.35,.05,.46,Z,p,'-z,-y')); rect('ff_mirror',FR(.16),-a+.10,a-.10,p+.20,q-.14,.01)
        if back: a,d,z=back; fbox((m,-a,a,0,d,Z,z,'-y,-z')); rect('ff_leath',TP(Z),-1.05,1.05,.60,D-.16,.006)
    return f
def far_dt(X,W,D,Z,hw,z0,z1):
    s=S[X]; m=s['w']
    return lambda:(fbox((m,-W/2,W/2,0,D,Z-.08,Z,'-z'),(m,-W/2+.06,W/2-.06,.04,D-.1,Z-.55,Z-.08,'-z,+z,-y'),(m,-hw,hw,.04,.13,z0,z1,'-z,-y')),rect('ff_mirror',FR(.13),-hw+.2,hw-.2,z0+.5,z1-.3,.02),[box(m,x-.05,x+.05,y-.05,y+.05,0,Z-.5,skip='-z,+z') for x in(-W/2+.14,W/2-.14) for y in(.12,D-.15)])
far('dt_mah')(lambda:(far_dt('mah',2.76,1.6,2.55,1.0,2.6,6.17)(),fbox(('ff_mahog',.80,1.32,.1,1.,3.1,3.55),('ff_mahog',-1.32,-.80,.1,1.,3.1,3.55))))
# ================ oak: "Bedroom A", the French cabin of the two standard designs, after Olympic C 63 (Shipbuilder Fig. 99)
def apron(m,F,L,hi,t=.04,o=None):
    """shaped apron: lower edge through L (u,z), top edge at hi; the front and the under edge"""
    o=o or _o(); grid(m,[[F(u,z,0),F(u,hi,0)] for u,z in L],[[(u/4+o[0],z/2+o[1]),(u/4+o[0],hi/2+o[1])] for u,z in L]); grid(m,[[F(u,z,0),F(u,z,-t)] for u,z in L],[[(u/4,0),(u/4,t/2)] for u,z in L])
def leaf3(m,F,u,v,l,an,w,d=.03): c,s=cos(an),sin(an); Q=((0,.3),(.35,1.),(.7,.72),(1.,.02)); grid(m,[[F(u+q*l*c-p*w*k*s,v+q*l*s+p*w*k*c,d*(1-p*p)*(1.1-.7*q)+.003) for p in(-1,0,1)] for q,k in Q],[[(q*l/4,p*w/2) for p in(-1,0,1)] for q,_ in Q])
def sprig(m,F,u,v,k=1.,d=.03,n=5,up=1): [leaf3(m,F,u,v,.16*k*(1-.10*abs(a)),up*pi/2+a*.62,.030*k,d) for a in np.arange(n)-(n-1)/2]; rivets(m,F,[(u,v)],.024*k,d*.6)
def cupid(hw,z0,z1,k=1.,cut=0.):   # outline with a cupid's bow head; the lower corners cut in when asked
    r=[(hw,z0)] if not cut else [(hw-cut*1.1,z0),(hw-cut,z0+cut*.7),(hw,z0+cut)]; r+=[(hw,z1-.30*k),(hw*.94,z1-.245*k),(hw*.80,z1-.215*k),(hw*.62,z1-.12*k),(hw*.44,z1-.015*k),(hw*.27,z1),(hw*.10,z1-.055*k),(0,z1-.07*k)]; return r+[(-u,v) for u,v in r[::-1][1:]]
def ogee(a,b,c,e,k=.13,bot=False):   # panel with hollow corners and a bowed head
    w=(a+b)/2; t=[(b,e-1.5*k),(b-.25*k,e-1.15*k),(b-.85*k,e-1.0*k),(b-1.05*k,e-.45*k),(b-1.5*k,e-.28*k),(w+(b-a)*.12,e-.18*k),(w,e)]; t+=[(2*w-u,v) for u,v in t[::-1][1:]]
    if not bot: return [(a,c),(b,c)]+t
    q=[(b-1.5*k,c),(b-1.0*k,c+.1*k),(b-.85*k,c+.7*k),(b-.2*k,c+.85*k),(b,c+1.3*k)]; return [(2*w-u,v) for u,v in q[::-1]]+q+t
RO=[(0,0),(.014,.026),(.030,.024),(.048,.004)]
def lxv(m,F,P,d=0.,raise_=None): ring(m,F,P,[(i,d+h) for i,h in RO]); raise_ and brd(m,F,[tuple(p) for p in P],d,d+raise_,back=False,edge=False)
def frame3(X,F,P,t=.05,back=.03,crest=None):   # moulded looking-glass frame of outline P
    m=S[X]['w']; ring(m,F,P,[(-.012,-back),(-.012,t),(.022,t+.024),(.085,t-.004)]); q=np.asarray(P,float); e=np.roll(q,-1,0)-q; e/=np.linalg.norm(e,axis=1,keepdims=True); N=np.c_[-e[:,1],e[:,0]]; A=np.roll(N,1,0); M_=A+N; M_/=np.linalg.norm(M_,axis=1,keepdims=True); M_/=np.clip((M_*N).sum(1),.55,1)[:,None]; I=q+M_*.082; J=q+M_*.13; ring('ff_mirror',F,[tuple(p) for p in I],[(0,t-.012),(.045,t-.002)]); poly('ff_mirror',F,[tuple(p) for p in J],t-.002); poly(m,F,[tuple(p) for p in q[::-1]],-back)
def serp(u,W,k=.05): return k*cos(2*pi*u/W)
def curvy(X,W,D,Z,lo,dr,k=.05,th=MB,back=True,hz=.12):
    """table on cabriole legs with a serpentine front: lo is the lower edge of the apron, dr the drawers (a,b,c,e)"""
    m=S[X]['w']; x=np.linspace(W/2-.10,-W/2+.10,9); f=D-.05-k; P=[(W/2,0),(W/2,D-.24),(W/2-.04,D-.10)]+[(u,f+.05+serp(u,W*.98,k)) for u in x]+[(-W/2+.04,D-.10),(-W/2,D-.24),(-W/2,0)]; top(m,P,Z,th); y0=f-.07; F=lambda u,v,d:(u,y0+serp(u,W*.98,k)+d,v); h=W/2-.10
    apron(m,F,lo,Z-.08); zs=min(z for _,z in lo)+.05; [apron(m,SX(s*h,s),[(.05,zs+.05),(.35,zs+.16),(D*.5,zs+.20),(D-.55,zs+.16),(y0+.0,zs+.02)],Z-.08) for s in(-1,1)]
    for s in(-1,1): cabr(m,s*(h-.045),y0+.02,Z-.09,s*.8,1,.108); cabr(m,s*(h-.045),.13,Z-.09,s,-.35,.085) if back else taper(m,s*(h-.05),.12,Z-.1)
    [drawer(X,F,*q,0.,k=False) for q in dr]; return m,F,h,y0
X_ST['oak']={}
def dt_oak(X='oak',W=3.2):
    D,Z=1.56,2.48; k=W/3.2; lo=[(1.46,1.70),(1.36,1.80),(1.24,1.90),(.98,1.93),(.70,1.94),(.60,2.02),(.48,2.07),(.22,2.07),(.12,2.03),(0,1.98)]; lo=[(u*k,z) for u,z in lo]; lo+=[(-u,z) for u,z in lo[::-1][1:]]
    m,F,h,y0=curvy(X,W,D,Z,lo,[(.64*k,1.30*k,2.01,2.34),(-1.30*k,-.64*k,2.01,2.34),(-.55*k,.55*k,2.12,2.34)]); sprig(m,F,0,2.06,.62,.03,5,-1)
    for s in(-1,1):   # trinket drawers at the back corners
        a,b=(.92*k,1.50*k) if s>0 else (-1.50*k,-.92*k); box(m,a,b,.06,.74,Z,Z+.30,skip='-z,-y'); top(m,three(a-.02,b+.02,.77),Z+.34,SQ); drawer(X,FR(.74),a+.05,b-.05,Z+.05,Z+.26,0.,k=False,h=False); knob('ff_brass',FR(.74),(a+b)/2,Z+.155,.03,.028)
        brd(m,FR(.05),[(s*.88*k,Z),(s*1.46*k,Z),(s*1.46*k,Z+.62),(s*1.36*k,Z+.78),(s*1.22*k,Z+.74),(s*1.10*k,Z+.60),(s*.88*k,Z+.56)][::s],0,.05,back=False)
    C=FR(.10); zz=Z+.42; box(m,-.90*k,.90*k,.04,.14,Z,zz+.02,skip='-z,-y'); frame3(X,C,cupid(.70*k,zz,zz+2.45,1.)); bend(m,C,[p for p in cupid(.70*k+.035,zz,zz+2.49)][1:-1],[(-.02,.0),(-.02,.075),(.03,.085),(.045,.03)],caps=False)
    for s in(-1,1):   # hinged wings, turned inwards
        with moved(lambda V,s=s:spin(s*32,s*.72*k,.14)(V+[s*1.20*k,0,0])): frame3(X,FR(.14),cupid(.47*k,zz+.02,zz+2.10,.80,.10)); [box('ff_brass',-s*(.47*k+.015)-.012,-s*(.47*k+.015)+.012,.12,.16,z,z+.16) for z in(zz+.35,zz+1.45)]
piece('dt_oak',3.3,1.6,5.45,src='Olympic C 63, Shipbuilder Fig. 99',zc=2.8)(lambda:dt_oak())
TRI=dict(oak=lambda W:far_tri('oak',W,1.56,2.48,.70*W/3.2,2.90,5.36,(.47*W/3.2,2.92,5.0,32,.72*W/3.2,.14,1.20*W/3.2),((-.90*W/3.2,.90*W/3.2,.04,.14,2.48,2.92,'-z,-y'),(.92*W/3.2,1.5*W/3.2,.06,.76,2.48,2.82,'-z,-y'),(-1.5*W/3.2,-.92*W/3.2,.06,.76,2.48,2.82,'-z,-y'))),
    wal=lambda W:far_tri('wal',W,1.56,2.48,.64*W/3.16,2.92,5.23,(.43*W/3.16,2.94,4.90,30,.66*W/3.16,.18,1.08*W/3.16),((-W/2+.14,W/2-.14,0,.52,2.48,2.84,'-z,-y'),)))
far('dt_oak')(TRI['oak'](3.2))
# ---------------- bed with solid shaped ends and wings
def endboard(m,F,a,b,z0,z1,t=.05,crest=True,roll=.06):   # shaped end between posts: bowed top with dropped corners, a moulded panel on both faces
    c=(a+b)/2; w=(b-a)/2; T=[(1.,-.34),(.97,-.20),(.86,-.13),(.62,-.10),(.34,-.03),(0,.0)]; T+=[(-u,v) for u,v in T[::-1][1:]]; top_=[tuple(p) for p in crom([(c+u*w,z1+v) for u,v in T],2)]; P=[(a,z0),(b,z0)]+top_; brd(m,F,P,-t,t); bend(m,F,top_,[(-.05,-t-.022),(.03,-t-.030),(.062,0),(.03,t+.030),(-.05,t+.022)],caps=True)
    q=[(c+u*w*.84,z1-.24+v*.8) for u,v in T]; Q=[(c-w*.84,z0+.14),(c+w*.84,z0+.14)]+q; ring(m,F,Q,[(i,t+h) for i,h in RO]); ring(m,lambda u,v,d:F(u,v,-d),Q,[(i,t+h) for i,h in RO])
    if crest: sprig(m,F,c,z1-.10,1.1,t+.05,5,-1)
def wing(m,F,x,s,l,z0,z1,t=.045,both=True):   # solid wing with an S-shaped edge, x at the post, towards s
    k=(z1-z0)/.95; e=[(l*1.06,0),(l*.95,.10*k),(l*.86,.27*k),(l*.87,.44*k),(l*.96,.60*k),(l,.74*k),(l*.95,.86*k),(l*.80,.88*k),(l*.52,.81*k),(l*.24,.83*k),(0,.95*k)]; P=[(0,0)]+[tuple(p) for p in crom(e,2)]; P=[(x+s*u,z0+v) for u,v in P]; brd(m,F,P[::s],-t,t); bend(m,F,P[1:],[(-.035,-t-.016),(.02,-t-.018),(.036,0),(.02,t+.018),(-.035,t+.016)] if s<0 else [(.035,-t-.016),(-.02,-t-.018),(-.036,0),(-.02,t+.018),(.035,t+.016)],caps=False)
    Q=[(x+s*u,z0+v) for u,v in ((.10,.12*k),(l*.76,.12*k),(l*.72,.30*k),(l*.75,.50*k),(l*.80,.66*k),(l*.70,.72*k),(l*.45,.66*k),(.10,.70*k))]; ring(m,F,Q[::s],[(i,t+h) for i,h in RO[::2]+RO[-1:]])
def bed_oak(X='oak',W=3.1,L=6.6,hh=3.55,fh=3.02,val='ff_broc'):
    m=S[X]['w']; x0,x1=-L/2+.10,L/2-.10; A,B=.12,W-.09
    for x,z1,sg in((x0,hh,-1),(x1,fh,1)):
        endboard(m,SX(x,sg),A,B,.92,z1,.045); [(loft(m,[(x,y,z1-.36,.062,.062),(x,y,.85,.062,.062)]),cabr(m,x,y,.90,sg,q,.10,1.1)) for y,q in((A,-.6),(B,1))]
    E=FR(B); G=FR(A); wing(m,E,x0+.05,1,1.72,1.40,2.62); wing(m,E,x1-.05,-1,1.30,1.40,2.34); box(m,x0,x1,A-.035,A+.035,1.0,2.30); bend(m,G,[(x0,2.62),(x0+.5,2.52),(x0+1.1,2.42),(x0+1.9,2.32),(0,2.30),(x1-1.5,2.31),(x1-.7,2.36),(x1,2.42)],[(-.10,-.035),(.0,-.045),(.02,0),(.0,.045),(-.10,.035)],caps=False)
    box(m,x0,x1,B-.035,B+.035,1.0,1.42); sweep(m,[(x1-.07,B+.035,1.42),(x0+.07,B+.035,1.42)],[(0,-.10),(.022,-.075),(.022,-.03),(-.03,.012)]); sweep(m,[(x1-.07,B+.035,1.0),(x0+.07,B+.035,1.0)],[(-.03,0),(.02,.01),(.02,.05),(0,.07)])
    bedding(x0+.05,x1-.05,W,2.10,1.36,1.5,y0=.15,spread='ff_cover',rep=1.,seed=4,start=False); gath(val,[(x1-.10,B-.05),(x0+.10,B-.05)],1.05,.10,2.,.36,.10,o=.1); gath(val,[(x0+.10,A+.05),(x1-.10,A+.05)],1.05,.10,2.,.7,.05,sam=2)
for n_,w_ in(('bed_oak',3.04),('bed4_oak',4.04)): piece(n_,6.6,round(w_+.06,2),3.6,src='Olympic C 63, Shipbuilder Fig. 99; the head end is drawn like the foot end that shows',zc=1.7)(lambda w_=w_:bed_oak(W=w_,L=6.44)); far(n_)(far_bed('oak',w_,6.44,hh=3.5,fh=2.95,val='ff_broc',sp='ff_cover',side=wing_far,wall=2.34))
def door_oak(X,f,a,b,c,e,hand):   # a tall panel with hollow corners over a low one
    s=S[X]; m=s['w']; t=.055; rect(m,f,a,b,c,e,t,turn=True,off=_o()); grid(m,[[f(*p,0),f(*p,t)] for p in((a,c),(b,c),(b,e),(a,e),(a,c))],[[(i*.3,0),(i*.3,.03)] for i in range(5)]); lxv(m,f,ogee(a+.15,b-.15,c+1.90,e-.14,.13,True),t); lxv(m,f,ogee(a+.15,b-.15,c+.16,c+1.72,.13),t); sprig(m,f,(a+b)/2,e-.26,1.,t,5,-1); u=b-.075 if hand>0 else a+.075; knob(s['met'],f,u,c+1.95,t,.038); key(s['met'],f,u,c+2.12,t)
def frieze_oak(X,f,x0,x1,z0,z1): m=S[X]['w']; ring(m,f,R(x0+.12,x1-.12,z0+.05,z1-.05),[(0,0),(.012,.016),(.03,0)]); sprig(m,f,(x0+x1)/2,(z0+z1)/2-.02,.62,.01,5)
def foot_cab(X,x0,x1,d):   # short curved feet, shaped apron
    m=S[X]['w']; L=[(x1-.10,.36),(x1-.32,.46),(x1-.60,.52),(.36,.54),(.14,.46),(0,.42)] if x1>.98 else [(x1-.10,.36),(x1-.27,.46),(x1-.42,.51),(.12,.46),(0,.42)]; L+=[(-u,z) for u,z in L[::-1][1:]]; apron(m,FR(d),L,.62); [apron(m,SX(x0 if k<0 else x1,k),[(0,.40),(.2,.50),(d-.45,.52),(d-.12,.38)],.62) for k in(-1,1)]; [cabr(m,k*(x1-.09),y,.62,k,q,.10,1.2) for k in(-1,1) for y,q in((.11,-.5),(d-.09,1))]; sweep(m,[(x,y,.62) for x,y in three(x0,x1,d)],[(0,-.03),(.02,0),(0,.03)],caps=False); return .62
foot_cab.han='bail'
def pull_oak(X,F,a,b,c,e): m=S[X]['w']; rect(m,F,a,b,c,e,-.004,turn=True,off=_o()); ring(m,F,ogee(a+.10,b-.10,c+.10,e-.08,.12,True),[(0,0),(.020,.026),(.048,.004)])
def back_oak(X,F,h,H):   # stuffed back in a moulded frame with a bowed head
    s=S[X]; m=s['w']; k=h/.68; r=[(0,1.62),(.30,1.60),(.50,1.66),(.56,1.86),(.52,2.12),(.60,2.44),(.665,2.72),(.60,H-.13),(.40,H-.09),(.20,H-.01),(0,H+.02)]; P=[(u*k,v) for u,v in r]; P=P+[(-u,v) for u,v in P[::-1][1:-1]]; sec=[(-.040,-.030),(-.045,.018),(-.0,.045),(.045,.018),(.040,-.030)]; bend(m,F,P+P[:1],sec,caps=False); w=s['cloth']; I=inset(P,.034); n=len(I); c=(0,2.32)
    add(w,[F(*c,.075)]+[F((p[0]-0)*.72,(p[1]-c[1])*.72+c[1],.062) for p in I]+[F(*p,.012) for p in I],[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)],[[(p[0]/s['rep']+.25,p[1]/s['rep']-.41) for p in(c,(I[i][0]*.72,(I[i][1]-c[1])*.72+c[1]),(I[(i+1)%n][0]*.72,(I[(i+1)%n][1]-c[1])*.72+c[1]))] for i in range(n)]+[[(q[0]/s['rep']+.25,q[1]/s['rep']-.41) for q in((I[i][0]*.72,(I[i][1]-c[1])*.72+c[1]),I[i],I[(i+1)%n],(I[(i+1)%n][0]*.72,(I[(i+1)%n][1]-c[1])*.72+c[1]))] for i in range(n)])
    cap(w,F,I[::-1],-.012,s['rep'],(.25,.59)); sprig(m,F,0,H-.02,.62,.064,5)
def front_oak(X,W,D):   # shaped seat rail
    m=S[X]['w']; h=W/2-.09; L=[(h,1.10),(h*.80,1.15),(h*.50,1.17),(h*.22,1.12),(0,1.08)]; L+=[(-u,z) for u,z in L[::-1][1:]]; apron(m,FR(D-.012),L,1.36); sprig(m,FR(D-.012),0,1.19,.55,.012,3,-1)
def arm_oak(X,W,D):
    s=S[X]; m=s['w']; h=W/2-.07; u0=.80*h if X=='oak' else h-.05
    for q in(-1,1): tube(m,crom([(q*u0,.13,2.15),(q*(.45*u0+.55*h+.02),.40,2.19),(q*(h+.06),.72,2.18),(q*(h+.085),.99,2.13),(q*(h+.10),1.22,2.10),(q*(h+.10),1.28,2.00),(q*(h+.05),1.16,1.80),(q*(h+.0),1.02,1.58),(q*h,1.05,1.36)],2),[.036,.036,.036,.036,.036,.040,.046,.056,.058,.050,.042,.038,.036,.036,.036,.040,.046],6); pil(s['cloth'],q*(h+.050),.70,2.212,.13,.50,.10,yaw=-q*8.,n=(5,5),rep=s['rep'])
X_ST['oak'].update(door=door_oak,frieze=frieze_oak,chest=foot_cab,pull=pull_oak,chair=dict(back=back_oak,front=front_oak,arm=arm_oak,leg='cab',crest=1.10,splay=-.12,off=(.25,.75)),easy=dict(za=1.95,lift=.20,leg='cab',off=(.25,.75),u=.25))
reg_chairs('oak','made up in the Louis XV manner of C 63, which shows no chair')
piece('stool_oak',1.4,1.4,1.48,src='made up in the manner of the set',zc=.9)(lambda:stool('oak')); far('stool_oak')(far_stool('oak'))
piece('easy_oak',2.5,2.6,3.15,src='Shipbuilder Figs. 94 and 95 for the shape',zc=1.5)(lambda:easy('oak')); far('easy_oak')(far_easy('oak'))
piece('ward_oak',2.2,1.75,6.6,src='doors and panels of C 63, Shipbuilder Fig. 99; as a piece made up',zc=3.3)(lambda:ward('oak')); far('ward_oak')(far_ward('oak',2.2,1.75,6.6)); piece('ward2_oak',3.6,1.75,6.7,src='as ward_oak',zc=3.3)(lambda:ward('oak',3.6,1.75,6.7,True)); far('ward2_oak')(far_ward('oak',3.6,1.75,6.7))
piece('drawers_oak',3.0,1.6,3.2,src='made up in the manner of the set',zc=1.6)(lambda:chest('oak')); far('drawers_oak')(far_chest('oak',3.,1.6,3.2,.62))
def cabtable(X,P,z,cx,cy,legs,lowf,bead=True,ins=.12):
    """round or square table on cabriole legs, bowed frieze with a shaped lower edge. lowf(t): lower edge along the outline, t from 0 to 1 between legs"""
    m=S[X]['w']; top(m,P,z,MB,closed=True); N=offs(P,True); Q=[(x-n[0]*ins,y-n[1]*ins) for (x,y),n in zip(P,N)]; Q+=Q[:1]; s=cum(Q); at_=[s[min(range(len(Q)-1),key=lambda i:(Q[i][0]-a)**2+(Q[i][1]-b)**2)] for a,b in legs]; at_=sorted(at_); L=s[-1]; o=_o(); G=[];U=[];V=[]
    for (x,y),q in zip(Q,s):
        i=max([k for k in range(len(at_)) if at_[k]<=q+1e-6],default=-1); a=at_[i] if i>=0 else at_[-1]-L; b=at_[(i+1)] if i+1<len(at_) else at_[0]+L; zl=lowf((q-a)/(b-a)); G.append([(x,y,zl),(x,y,z-.075)]); U.append([(q/4+o[0],zl/2+o[1]),(q/4+o[0],z/2+o[1])]); r=math.hypot(x-cx,y-cy); V.append([(x,y,zl),(x-(x-cx)/r*.05,y-(y-cy)/r*.05,zl)])
    grid(m,G,U); grid(m,V,[[(q/4,0),(q/4,.03)] for q in s]); [cabr(m,x,y,z-.08,x-cx,y-cy,.115,1.15) for x,y in legs]
bow=lambda z:(lambda t:z-.17+.20*sin(pi*t)**.7-.10*max(0.,1-abs(t-.5)/.16)**1.5)
def ringpts(a,b,cy,ang): return [(a*cos(t),cy+b*sin(t)) for t in ang]
ANG=[pi/4+k*pi/2 for k in range(4)]; OV=np.linspace(0,2*pi,25)[:-1]
piece('taboval_oak',2.4,1.6,2.45,src='Olympic C 63, Shipbuilder Fig. 99',zc=1.3)(lambda:cabtable('oak',oval(1.19,.80,24,0,.80),2.45,0,.80,ringpts(1.04,.655,.80,ANG),bow(2.02))); far('taboval_oak')(far_tab('oak',oval(1.19,.80,24,0,.80),2.45,.36,ringpts(.94,.56,.80,ANG)))
piece('tabround_oak',3.,3.,2.45,src='as taboval_oak, made round',zc=1.3)(lambda:cabtable('oak',oval(1.5,1.5,24,0,1.5),2.45,0,1.5,ringpts(1.34,1.34,1.5,ANG),bow(2.0))); far('tabround_oak')(far_tab('oak',oval(1.5,1.5,24,0,1.5),2.45,.38,ringpts(1.2,1.2,1.5,ANG)))
def sqpts(h,cy,n=4): e=np.linspace(-1,1,n+1)[:-1]; return [(h,cy+h*t) for t in e]+[(-h*t,cy+h) for t in e]+[(-h,cy-h*t) for t in e]+[(h*t,cy-h) for t in e]
def tabside_cab(X):
    P=sqpts(.65,.65); cabtable(X,P,2.3,0,.65,[(sx*.53,.65+sy*.53) for sx in(-1,1) for sy in(-1,1)],bow(1.95),ins=.09); m=S[X]['w']; box(m,-.42,.42,.23,1.07,.70,.735); sprig(m,FR(1.21),0,2.03,.6,.004,5)
piece('tabside_oak',1.3,1.3,2.3,src='made up in the manner of the set',zc=1.2)(lambda:tabside_cab('oak')); far('tabside_oak')(far_tab('oak',sqpts(.65,.65),2.3,.36,[(sx*.5,.65+sy*.5) for sx in(-1,1) for sy in(-1,1)]))
def wt_curvy(X,W=3.12,D=1.76,Z=2.5):
    lo=[(1.42,1.74),(1.33,1.84),(1.22,1.93),(.98,1.96),(.78,1.97),(.68,2.04),(.54,2.09),(.22,2.09),(.12,2.05),(0,2.0)]; lo+=[(-u,z) for u,z in lo[::-1][1:]]; m,F,h,y0=curvy(X,W,D,Z,lo,[(.72,1.27,2.04,2.36),(-1.27,-.72,2.04,2.36),(-.62,.62,2.14,2.36)]); sprig(m,F,0,2.08,.6,.03,5,-1); ring('ff_leath',TP(Z),R(-W/2+.18,W/2-.18,.70,D-.24),[(0,.002),(.05,.002)]); rect('ff_leath',TP(Z),-W/2+.23,W/2-.23,.75,D-.29,.002,sc=(1.5,1.5)); desk_back(X,W-.2,Z,k=False)
    B=FR(.05); T=[(1.38,Z+.62),(1.38,Z+.74),(1.1,Z+.72),(.8,Z+.80),(.45,Z+.82),(.2,Z+.92),(0,Z+.95)]; brd(m,B,T+[(-u,v) for u,v in T[::-1][1:]],-.03,.0,back=False); sprig(m,B,0,Z+.74,.8,.0,5); blotter(0,1.17,Z+.004,1.2,.80); inkstand(0,.74,Z+.004); paperrack(m,.98,.70,Z+.004,.70)
piece('wt_oak',3.2,1.8,3.45,src='made up from the dressing table of C 63',zc=1.7)(lambda:wt_curvy('oak')); far('wt_oak')(far_wt('oak',3.12,1.76,2.5,3.12))
piece('bunk_oak',6.5,2.6,6.6,body=[(-3.25,3.25,0,2.6,0,2.6),(-3.25,3.25,0,.55,4.2,6.3)],src='bed of C 63 under the Pullman berth of Shipbuilder Fig. 109',zc=3.)(lambda:(bed_oak(W=2.55,L=6.34,hh=3.4),pullman('oak',6.36))); far('bunk_oak')(far_bunk('oak',2.55,hh=3.35,fh=2.95,val='ff_broc',sp='ff_cover',side=wing_far,wall=2.34))
# ---------------- washstands of C 63: broken dark marble, splash with ends that step down in an S, moulded shelf, wide glass with a bowed head
def cheek(mb,x,q,z,hb=.93,l=.62,t=.05): slabp(mb,SX(x,q),[(0,z),(l,z),(l,z+.34),(l*.93,z+.47),(l*.74,z+.55),(l*.52,z+.60),(l*.39,z+.69),(l*.35,z+.81),(l*.22,z+.90),(0,z+hb)],t,2.,True)
def triple(hw,z0,z1,k=1.): r=[(hw,z0),(hw,z1-.52*k),(hw-.035,z1-.44*k),(hw-.14*k,z1-.38*k),(hw-.20*k,z1-.28*k),(hw*.66,z1-.14*k),(hw*.42,z1-.035*k),(0,z1)]; return r+[(-u,v) for u,v in r[::-1][1:]]
def shelf(m,x0,x1,d,z,o=.05): sweep(m,[(x,y,z) for x,y in three(x0,x1,d)],[(0,-.10),(.02,-.085),(.015,-.06),(o,-.03),(o,0),(.0,.012)]); rect(m,TP(z+.012),x0,x1,0,d)
def edged(m,f,a,b,c,e,t): grid(m,[[f(*p,0),f(*p,t)] for p in((a,c),(b,c),(b,e),(a,e),(a,c))],[[(i*.3,0),(i*.3,t/2)] for i in range(5)])   # the four edges of a door
def sdoor(X,f,a,b,c,e,hand,t=.03): s=S[X]; m=s['w']; rect(m,f,a,b,c,e,t,turn=True,off=_o()); edged(m,f,a,b,c,e,t); lxv(m,f,ogee(a+.09,b-.09,c+.09,e-.08,.10),t); knob(s['met'],f,b-.045 if hand>0 else a+.045,(c+e)/2+.05,t,.028)
def cab_oak(X,h,d,Z,doors,c=.09):
    """carcase with cut corners that carry a fine line, a long sunk frieze panel and doors"""
    s=S[X]; m=s['w']; f=FR(d); plinth(m,-h,h,d,.26); [rect(m,SX(k*h,k),0,d-c,.26,Z-.10,0.,turn=True,off=_o()) for k in(-1,1)]; [quad(m,[(k*h,d-c,.26),(k*(h-c),d,.26),(k*(h-c),d,Z-.10),(k*h,d-c,Z-.10)],[(0,0),(0,.06),(.55,.06),(.55,0)]) for k in(-1,1)]
    [quad('ff_line',[(k*(h-c*u+.002),d-c+c*u+.002,z) for u,z in((.42,.40),(.58,.40),(.58,Z-.22),(.42,Z-.22))],[(0,0)]*4) for k in(-1,1)]
    rect(m,f,-h+c,h-c,Z-.56,Z-.10); rect(m,f,-h+c,h-c,.26,Z-.56,0.,turn=True); ring(m,f,R(-h+.16,h-.16,Z-.48,Z-.19),[(0,0),(.012,.014),(.032,.014),(.046,0)]); sweep(m,[(x,y,Z-.56) for x,y in((h,0),(h,d-c),(h-c,d),(-h+c,d),(-h,d-c),(-h,0))],[(0,-.03),(.022,-.015),(.022,.01),(0,.03)],caps=False)
    [ring(m,SX(k*h,k),ogee(.12,d-c-.08,.40,Z-.64,.11),RO) for k in(-1,1)]; [sdoor(X,f,a,b,.31,Z-.61,q) for a,b,q in doors]
def glass_oak(X,hw,zz,k=1.): m=S[X]['w']; C=FR(.08); frame3(X,C,triple(hw,zz+.02,zz+2.22,k),.05,.06); bend(m,C,triple(hw+.02,zz+.02,zz+2.25,k)[1:-1],[(-.02,.0),(-.02,.07),(.03,.08),(.045,.03)],caps=False); sprig(m,C,0,zz+2.20,.7,.08,5,-1)
def ws1_oak(X='oak'):
    s=S[X]; m=s['w']; mb=s['marb']; W,D,Z=2.5,1.66,2.60; h=W/2-.10; d=D-.15; B=FR(0.); cab_oak(X,h,d,Z,((-h+.12,-.006,1),(.006,h-.12,-1)))
    slabhole(mb,-W/2,W/2,.0,D-.10,Z,0,.94,.64,.41,lambda x:.055*cos(2*pi*x/W),rep=2.); slabp(mb,B,[(-W/2+.05,Z),(W/2-.05,Z),(W/2-.05,Z+1.03),(-W/2+.05,Z+1.03)],.05,2.); [cheek(mb,k*(W/2-.05),-k,Z) for k in(-1,1)]; [tap('ff_nick',x,.27,Z) for x in(-.30,.30)]; [ringholder(SX(k*(W/2-.10),-k),.50,Z+.42,.0) for k in(-1,1)]; soapdish(.78,.40,Z+.002)
    shelf(m,-W/2+.05,W/2-.05,.36,Z+1.03); glass_oak(X,.98,Z+1.03)
piece('ws1_oak',2.6,1.7,5.9,src='Olympic C 63, Shipbuilder Fig. 99',zc=2.8)(lambda:ws1_oak()); far('ws1_oak')(far_ws('oak',2.5,1.66,2.60,5.8,.98))
def ws2_oak(X='oak'):
    m,mb,h,d,f,hx=ws2(X); Z=2.62; rect(m,f,-h,h,.26,Z-.52,0.,turn=True); [rect(m,SX(k*h,k),0,d,.26,Z-.52,0.,turn=True) for k in(-1,1)]; plinth(m,-h,h,d,.26); [sdoor(X,f,a,b,.33,Z-.60,q) for a,b,q in((-h+.08,-h/2-.006,1),(-h/2+.006,-.05,-1),(.05,h/2-.006,1),(h/2+.006,h-.08,-1))]
    [ring(m,q,R(a,b,Z-.44,Z-.20),[(0,0),(.012,.014),(.032,.014),(.046,0)]) for q,a,b in((f,-h+.10,-.08),(f,.08,h-.10),(SX(h,1),.1,d-.1),(SX(-h,-1),.1,d-.1))]; [ring(m,SX(k*h,k),ogee(.12,d-.10,.40,Z-.64,.11),RO) for k in(-1,1)]
    slabp(mb,FR(0.),[(-1.95,Z),(1.95,Z),(1.95,Z+.96),(-1.95,Z+.96)],.05,2.); [cheek(mb,k*1.95,-k,Z,.86) for k in(-1,1)]; fittings2(X,Z,hx,FR(0.)); shelf(m,-1.95,1.95,.36,Z+.96); glass_oak(X,1.55,Z+.96,1.1)
piece('ws2_oak',4.1,1.75,5.9,src='the washstand of C 63 made double',zc=2.8)(lambda:ws2_oak()); far('ws2_oak')(far_ws('oak',4.,1.75,2.62,5.8,1.55,(-1.,1.)))
# ---------------- sofas on legs with a framed, stuffed back
def sofa2(X,W,D,H,topf,sec,n=12,k=.12,o=.0,ou=.5,arm=None,rail=None,feet=None,frame=True):
    """topf(a): height of the back at a from -1 to 1; sec: section of its frame; arm(X,side,x,D): one arm; rail, feet: drawing functions"""
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; w=W/2-.14; F=BP(.40,1.36,k); us=np.linspace(-1,1,n+1); z0=1.24; G=[];U=[]
    for a in us:
        t=topf(a)-.045; g=[];u=[]
        for v in(0,.10,.5,.90,1.): z=z0+(t-z0)*v+.035*(v==1); b=(1-abs(a)**8)*(1-abs(2*v-1)**3); g.append(F(a*(w-.03+.03*(v==1)),z,.02*(v<1)+.11*b)); u.append((a*w/r+ou,(z-z0)/r+o+.02))
        G.append(g);U.append(u)
    grid(c,G,U); P=[(w,1.02),(w,(1.02+topf(1.))/2)]+[(a*w,topf(a)) for a in us[::-1]]+[(-w,(1.02+topf(1.))/2),(-w,1.02)]; bend(m,F,P,sec) if frame else 0; poly(c,F,[(-w*.99,1.1),(w*.99,1.1)]+[(a*w*.99,topf(a)-.02) for a in us[::-1]],-.02,uvf=lambda u,v:(u/r+ou,v/r))
    rail and (rail(X,W,D),rect(m,TP(1.152),-W/2+.085,W/2-.085,.075,D-.055)); feet(X,W,D) if feet else 0; cush(c,-w-.02,w+.02,.36,D-.03,1.14,1.38,.10,10,4,r,(ou,o+.02+.16/r-(D-.39)/2/r),s['pipe'],.014,.05,'flr',bul=.03); [arm(X,q,w,D) for q in(-1,1)] if arm else 0
def rail_oak(X,W,D):
    m=S[X]['w']; L=sorted((q*W/4+a*W/4,z) for q in(-1,1) for a,z in((-.92,.86),(-.70,.94),(-.40,.98),(-.15,.93),(0,.90),(.15,.93),(.40,.98),(.70,.94),(.92,.86))); apron(m,FR(D-.06),L,1.16); [sprig(m,FR(D-.06),x,1.0,.7,.012,5,-1) for x in(-W/4,W/4)]
    [apron(m,SX(q*(W/2-.10),q),[(.1,.92),(.4,.98),(D-.6,.98),(D-.12,.88)],1.16) for q in(-1,1)]; rect(m,BK(.10),-W/2+.1,W/2-.1,.95,1.16)
def feet_oak(X,W,D): m=S[X]['w']; [cabr(m,x,D-.13,1.10,g,1,.115,1.1) for x,g in((-W/2+.17,-.8),(0,.01),(W/2-.17,.8))]; [taper(m,x,.16,1.1,.055,.042) for x in(-W/2+.17,W/2-.17)]
def armo_oak(X,q,w,D): s=S[X]; m=s['w']; tube(m,crom([(q*w,.30,2.16),(q*(w+.02),.75,2.17),(q*(w+.05),1.25,2.12),(q*(w+.07),D-.52,2.08),(q*(w+.07),D-.44,1.97),(q*(w+.03),D-.58,1.75),(q*w,D-.70,1.50),(q*w,D-.62,1.14)],2),[.04,.04,.04,.04,.042,.05,.06,.062,.055,.048,.042,.040,.040,.046,.055],6); pil(s['cloth'],q*(w+.03),1.05,2.19,.16,.85,.13,n=(5,5),rep=s['rep'])
piece('sofa_oak',5.95,2.25,2.95,src='made up in the Louis XV manner of C 63, which shows no sofa',zc=1.4)(lambda:sofa2('oak',5.86,2.24,2.9,lambda a:2.62+.24*cos(a*pi/2)**2+.05*cos(a*pi*3),[(-.040,-.040),(-.045,.018),(-.0,.050),(.045,.018),(.040,-.040)],arm=armo_oak,rail=rail_oak,feet=feet_oak,o=.35,ou=.25)); far('sofa_oak')(far_sofa2('oak',5.86,2.24,lambda a:2.62+.24*cos(a*pi/2)**2+.05*cos(a*pi*3),1.0,'open',(-2.76,0,2.76),.35,.25))
# ================ wht: white enamel with gilt lines, after the Adam bedroom with white painted furniture (Shipbuilder Fig. 102); the bed after the panelled ends of Fig. 101
def foot_t(X,x,y,z,k=1.): m=S[X]['w']; g='ff_gilt'; turned(m,x,y,[(.030*k,.06),(.050*k,z-.11)],10,reeds(5,.88)); turned(g,x,y,[(.022*k,0),(.044*k,.03),(.032*k,.07)],5); turned(g,x,y,[(.050*k,z-.13),(.068*k,z-.105),(.056*k,z-.08)],5); box(m,x-.066*k,x+.066*k,y-.066*k,y+.066*k,z-.08,z,skip='+z')   # short fluted foot, gilt toe and collar
def gline(X,F,P,d=.002,w=.012): ring(S[X].get('line') or 'ff_gilt',F,P,[(0,d),(w,d)])
def bead(F,P,d=0.,m=None): ring(m,F,P,[(0,d),(.020,d+.022),(.044,d)]) if m else 0; ring('ff_gilt',F,P,[(.013,d+.0195),(.027,d+.0195)])   # raised moulding with a gilt line on its crown
def bed_pan(X='wht',W=3.1,L=6.5,hh=3.28,fh=2.62,down=None,val='ff_cret',arch=0.,seed=6):
    """bed with panelled ends between square posts: a carved or banded rail on top, two raised fields on each face"""
    s=S[X]; m=s['w']; x0,x1=-L/2+.09,L/2-.09; A,B=.09,W-.09; c=W/2; bd=s.get('band'); g=bd or 'ff_gilt'
    for x,z1 in((x0,hh),(x1,fh)):
        for y in(A,B):
            loft(m,[(x,y,z1,.078,.078),(x,y,.55,.078,.078)]); foot_t(X,x,y,.55,1.1) if not bd else taper(m,x,y,.55,.062,.042,spade=True); box(m,x-.10,x+.10,y-.10,y+.10,z1,z1+.045)
            turned(g if not bd else m,x,y,[(.035,z1+.045),(.028,z1+.07),(.070,z1+.15),(.040,z1+.20),(0,z1+.25)],6); [patera(g,q,p,z1-.12,.052,.079,5,.014) for q,p in((SX(x,-1 if x<0 else 1),y),((FR(y),x) if y>c else (BK(y),x)))]
        a,b=A+.078,B-.078; zt=z1-.02; T=[(a+(b-a)*t,zt+arch*(1-(2*t-1)**2)) for t in(np.linspace(0,1,9) if arch else (0,1))]
        for k in(-1,1):
            F=SX(x,k); [joined(m,F,p,q,[(.98,1.12),(z1-.40,z1-.28)],.13,.032,line=s.get('line'),edge=False) for p,q in((a,c+.065),(c-.065,b))]; grid(m,[[F(p,z1-.28,.032),F(p,z,.032)] for p,z in T],[[(p/4,.1),(p/4,.23)] for p,_ in T]); oband(F,(a+.03,z1-.24),(b-.03,z1-.24),.13,'guil',.035,'ff_wband') if not bd else (rect(bd,F,a+.05,b-.05,z1-.25,z1-.19,.0335),patera(bd,F,c,z1-.10+arch*.45,.10,.033,8,.008))
        bend(m,lambda u,v,d,x=x:(x+d,u,v),T,[(-.012,-.052),(-.02,-.075),(.02,-.075),(.045,-.03),(.045,.03),(.02,.075),(-.02,.075),(-.012,.052)],caps=False)
    for y,F in((B,FR(B)),(A,BK(A))): box(m,x0+.07,x1-.07,y-.035,y+.035,1.0,1.42,skip='-x,+x'); (oband(F,(x0+.12,1.05),(x1-.12,1.05),.06,'pearl',.037,'ff_gband'),gline(X,F,R(x0+.16,x1-.16,1.16,1.36),.037)) if not bd else [rect(bd,F,x0+.1,x1-.1,z,z+.05,.037) for z in(1.05,1.32)]
    bedding(x0+.05,x1-.05,W,2.06,1.36,1.5,seed=seed,down=down); gath(val,[(x1-.10,B-.05),(x0+.10,B-.05)],1.04,.10,1.5,.30,.085,o=.2); gath(val,[(x0+.10,A+.05),(x1-.10,A+.05)],1.04,.10,1.5,.60,.05,sam=2)
for n_,w_ in(('bed_wht',3.1),('bed4_wht',4.1)): piece(n_,6.6,w_,3.55,src='panelled ends as in Shipbuilder Fig. 101, painted white as the furniture of Fig. 102',zc=1.7)(lambda w_=w_:bed_pan('wht',w_,6.56,down='rose')); far(n_)(far_bed('wht',w_,6.56,3.28,2.6,quil='ff_down_rose',band=True))
def dee(W,D,r=.80,y=.50,n=5,i=0.): P=[(W/2-i,0)]+[(W/2-r+(r-i)*cos(a),y+(D-y-i)*sin(a)) for a in np.linspace(0,pi/2,n+1)]; return P+[(-x,b) for x,b in P[::-1]]   # plan with rounded ends
def arched(hw,z0,z1,a=.30,n=8): return [(-hw,z0),(hw,z0)]+[(hw*cos(t),z1-a+a*sin(t)) for t in np.linspace(0,pi,n+1)]
def glass_wht(X,F,hw,z0,z1,arch=.30,crest=True):   # arched looking glass in a white frame with a gilt bead and a gilt crest
    P=arched(hw,z0,z1,arch,10); frame3(X,F,P,.05,.05); g='ff_gilt'; ring(g,F,P,[(.030,.076),(.040,.082),(.052,.070)])
    if crest: patera(g,F,0,z1+.07,.085,.03,6,.02); [bend(g,F,crom([(k*.08,z1+.06),(k*.20,z1+.10),(k*.32,z1+.03),(k*.44,z1-.05-.02*arch)],3),[(-.018,.03),(0,.055),(.018,.03)],w=(.7,1.2,.9,.3),caps=False) for k in(-1,1)]; [leaf3(g,F,k*.10,z1+.02,.22,pi/2-k*1.15,.045,.03) for k in(-1,1)]; sprig(g,F,0,z1+.10,.8,.03,5)
def dt_wht(X='wht',mirror=True,W=3.14):
    s=S[X]; m=s['w']; D,Z=1.56,2.48; k_=(3.14-W)/.64; xi=.78-.22*k_; r_=W/2-xi+.01; P=dee(W,D,r_); Q=dee(W,D,r_,i=.07); top(m,P,Z,MB); sweep(m,[(x,y,0.) for x,y in Q],[(0,Z-.50),(0,Z-.08)],caps=False); swb('ff_gband',Q,[(0,Z-.535),(.018,Z-.52),(.018,Z-.505),(0,Z-.49)],'pearl'); n=len(Q)//2; f=FR(D-.07)
    for k in(-1,1):   # the rounded cupboards at both ends
        E=[(k*x,y) for x,y in Q[:n]]+[(k*xi,D-.07),(k*xi,.03)]; A=[(k*x,y) for x,y in Q[1:n]]; E,A=(E,A) if k>0 else (E[::-1],A[::-1]); sweep(m,[(x,y,0.) for x,y in E],[(0,.44),(0,Z-.5)],caps=False); swb('ff_wband',E,[(0,.42),(.02,.43),(.02,.49),(0,.50)],'rib')
        G,l=arcF(A); [bead(G,rsub(.06,l-.06,a,b,4),.0,m) for a,b in((.60,Z-.62),(Z-.42,Z-.16))]; patera('ff_gilt',G,l/2,(Z-.02)/2,.09,.0,6,.016); knob('ff_gilt',G,.10 if k<0 else l-.10,1.35,.0,.026); [foot_t(X,k*x,y,.44) for x,y in((W/2-.20,.80),(xi+.08,D-.15))]; taper(m,k*(W/2-.16),.10,.44,.05,.034); bead(SX(k*xi,-k),R(.12,D-.20,.60,Z-.62),.0,m)
    drawer(X,f,-xi+.08,xi-.08,Z-.43,Z-.14,0.); rect(m,FR(.04),-xi,xi,.5,Z-.5,0.); [patera('ff_gilt',f,k*(xi-.025),Z-.285,.036,.0,6,.012) for k in(-1,1)]
    if not mirror: return m,Z,W,D
    zb=Z+.30; b_=.86-.15*k_; d_=.14*k_; box(m,-b_,b_,.05,.46,Z,zb,skip='-z,-y'); top(m,three(-b_-.03,b_+.03,.49),zb+.035,SQ); [(drawer(X,FR(.46),a,b,Z+.05,zb-.04,0.,k=False,h=False),knob('ff_gilt',FR(.46),(a+b)/2,Z+.155,.032,.026)) for a,b in((-b_+.06,-.05),(.05,b_-.06))]; C=FR(.16); glass_wht(X,C,.62-.12*k_,zb+.10,zb+2.35,.28)
    for k in(-1,1): bend(m,C,crom([(k*(u-d_),zb+v) for u,v in((.67,.95),(.69,.70),(.84,.52),(.88,.36),(.80,.27),(.74,.34),(.79,.40))],3),[(-.028,-.03),(-.028,.045),(.028,.045),(.028,-.03),(-.028,-.03)],w=(.5,1.,1.2,1.1,.8,.6),caps=False); box(m,k*(.80-d_)-.10,k*(.80-d_)+.10,.11,.21,zb+.03,zb+.12,skip='-z')
piece('dt_wht',3.2,1.6,5.35,src='white dressing table of Shipbuilder Fig. 102',zc=2.6)(lambda:dt_wht()); far('dt_wht')(far_kd('wht',3.2,.78,.44,(.62,2.80,5.2)))
def ws1_wht(X='wht'):
    s=S[X]; m=s['w']; mb=s['marb']; W,Z,y1,i=2.5,2.60,1.12,.07; h=W/2-i; bw=lambda x:.50*(1-min(1.,abs(x)/(W/2))**2.6)**.62; B=FR(0.); hs=W/2-.05; slabhole(mb,-W/2,W/2,0,y1,Z,0,.90,.62,.40,bw,20,rep=2.)
    Q=[(h,0)]+[(x,y1-i+bw(x*(W/2)/h)*.98) for x in h*np.cos(np.linspace(0,pi,13))]+[(-h,0)]; sweep(m,[(x,y,0.) for x,y in Q],[(0,.42),(0,Z-.08)],caps=False); swb('ff_wband',Q,[(0,.40),(.022,.41),(.022,.47),(0,.48)],'rib'); swb('ff_gband',Q,[(0,Z-.55),(.016,Z-.54),(.016,Z-.525),(0,Z-.515)],'pearl'); swb('ff_wband',Q,[(.002,Z-.48),(.002,Z-.15)],'anth')
    G,l=arcF(Q); c=l/2; w=.86; [bead(G,rsub(a,b,.58,Z-.66,3),.0,m) for a,b in((c-w,c-.04),(c+.04,c+w))]; [patera('ff_gilt',G,c+k*w/2,1.28,.085,.0,6,.016) for k in(-1,1)]; [knob('ff_gilt',G,c+k*.045,1.52,.022,.024) for k in(-1,1)]; [bead(SX(k*h,k),R(.10,y1-.26,.58,Z-.66),.0,m) for k in(-1,1)]; rect('ff_dark',G,c-.003,c+.003,.50,Z-.58,.001); [foot_t(X,k*x,y,.42) for x,y in((h-.14,y1+.06),(.38,1.44)) for k in(-1,1)]; [taper(m,k*(h-.08),.10,.42,.05,.034) for k in(-1,1)]
    r=[(hs,Z),(hs,Z+.42),(hs-.10,Z+.50),(hs-.26,Z+.54),(hs-.36,Z+.68),(hs-.52,Z+.80),(hs-.80,Z+.86),(0,Z+.96)]; slabp(mb,B,[(-hs,Z)]+r+[(-u,v) for u,v in r[::-1][1:-1]],.055,2.); [slabp(mb,SX(k*hs,-k),[(0,Z),(.60,Z),(.58,Z+.10),(.40,Z+.20),(.20,Z+.36),(0,Z+.42)],.05,2.,True) for k in(-1,1)]; [tap('ff_nick',x,.27,Z) for x in(-.28,.28)]; [ringholder(B,x,Z+.40,.055) for x in(-.70,.70)]; soapdish(.78,.46,Z+.002); glass_wht(X,FR(.05),.86,Z+1.12,Z+3.25,.34)
piece('ws1_wht',2.55,1.7,6.1,src='bow fronted washstand with dark marble, Shipbuilder Fig. 102; the glass above it made up',zc=2.8)(lambda:ws1_wht()); far('ws1_wht')(far_ws('wht',2.4,1.6,2.60,5.8,.86))
def ws2_wht(X='wht'):
    m,mb,h,d,f,hx=ws2(X); Z=2.62; B=FR(0.); rect(m,f,-h,h,.42,Z-.52); [rect(m,SX(k*h,k),0,d,.42,Z-.52) for k in(-1,1)]; swb('ff_wband',three(-h,h,d),[(0,.40),(.022,.41),(.022,.47),(0,.48)],'rib'); q=[-h+.06,-h/2,0,h/2,h-.06]
    for a,b in zip(q,q[1:]): bead(f,R(a+.05,b-.05,.56,Z-.62),.0,m); patera('ff_gilt',f,(a+b)/2,1.30,.085,.0,6,.016); knob('ff_gilt',f,(b-.03) if a in(q[0],q[2]) else (a+.03),1.52,.0,.026)
    [bead(SX(k*h,k),R(.12,d-.12,.56,Z-.62),.0,m) for k in(-1,1)]; [foot_t(X,x,d-.09,.42) for x in(-h+.09,0.,h-.09)]; [taper(m,k*(h-.09),.10,.42,.05,.034) for k in(-1,1)]; splash(mb,B,-1.92,1.92,Z,.84,.44); fittings2(X,Z,hx,B); glass_wht(X,FR(.05),1.45,Z+1.0,Z+3.2,.36)
piece('ws2_wht',4.1,1.75,6.1,src='as ws1_wht, straight and double',zc=2.8)(lambda:ws2_wht()); far('ws2_wht')(far_ws('wht',4.,1.75,2.62,5.7,1.45,(-1.,1.)))
def door_wht(X,f,a,b,c,e,hand):   # two fields, a gilt flower with two short swags in the upper one
    s=S[X]; m=s['w']; t=.05; rect(m,f,a,b,c,e,t,turn=True); edged(m,f,a,b,c,e,t); tall=e-c>3; zs=((c+.14,c+1.45),(c+1.62,e-.14)) if tall else ((c+.12,e-.12),); u=(a+b)/2
    for p,q in zs: bead(f,R(a+.13,b-.13,p,q),t,m); gline(X,f,R(a+.24,b-.24,p+.11,q-.11),t+.002,.010)
    p,q=zs[-1]; patera('ff_gilt',f,u,q-.42 if tall else (p+q)/2,.11,t,6,.02); [bend('ff_gilt',f,crom([(u+g*.10,q-.42),(u+g*.20,q-.52),(u+g*.30,q-.40)],4),[(-.012,t),(0,t+.018),(.012,t)],w=(.5,1.3,.5),caps=False) for g in(-1,1)] if tall else 0; u=b-.065 if hand>0 else a+.065; knob(s['met'],f,u,c+(1.95 if tall else (e-c)*.6),t,.034); key(s['met'],f,u,c+2.12,t) if tall else 0
def frieze_wht(X,f,x0,x1,z0,z1): oband(f,(x0+.04,z0+.02),(x1-.04,z0+.02),z1-z0-.04,'anth',.004,'ff_wband'); [rect('ff_gilt',f,x0,x1,z,z+.012,.004) for z in(z0+.004,z1-.016)]
def foot_wht(X,x0,x1,d): [foot_t(X,x,y,.42,1.1) for x in(x0+.08,x1-.08) for y in(.10,d-.08)]; swb('ff_wband',three(x0,x1,d),[(-.02,.40),(.018,.41),(.018,.49),(0,.50)],'rib'); return .46
foot_wht.han='ring'
def pull_wht(X,F,a,b,c,e): m=S[X]['w']; rect(m,F,a,b,c,e,-.002); bead(F,R(a+.10,b-.10,c+.10,e-.10),.0,m); gline(X,F,R(a+.22,b-.22,c+.22,e-.22),.002,.010)
def inset(P,d): return [(x-n[0]*d,y-n[1]*d) for (x,y),n in zip(P,offs(P,True))]   # outline drawn in by d; P runs against the clock
def back_wht(X,F,h,H,sec=((-.036,-.028),(-.040,.022),(0,.040),(.040,.022),(.036,-.028))):   # upright stuffed panel in a moulded frame with a low bowed head
    s=S[X]; m=s['w']; hw=h-.005; z0,z1=1.60,H-.09; P=[(-hw,z0),(hw,z0),(hw,z1-.06)]+[(hw*cos(t)*.96,z1-.02+.055*sin(t)) for t in np.linspace(.25,pi-.25,5)]+[(-hw,z1-.06)]; bend(m,F,P+P[:1],list(sec),caps=False); bend('ff_gilt',F,P+P[:1],[(.006,.0395),(.018,.036)],caps=False); I=inset(P,.030); padded(s['cloth'],F,I,s['rep'],(.5,.02)); poly(s['cloth'],F,I[::-1],-.012,uvf=lambda u,v:(u/s['rep']+.5,v/s['rep'])); [patera('ff_gilt',F,q*h,z0,.030,.040,5,.008) for q in(-1,1)]
def arm_wht(X,W,D):
    s=S[X]; m=s['w']; h=W/2-.07
    for q in(-1,1): tube(m,crom([(q*h,.12,2.24),(q*(h+.01),.55,2.20),(q*(h+.02),.98,2.14),(q*(h+.02),1.08,2.06),(q*(h+.02),1.02,1.99),(q*(h+.02),.95,1.98)],3),[.032]*9+[.036,.040,.044,.042,.036,.030,.026],6); loft(m,[(q*(h+.02),1.0,2.02,.030,.030),(q*(h+.01),1.10,1.62,.026,.026),(q*h,1.06,1.36,.044,.044)]); pil(s['cloth'],q*(h+.01),.56,2.225,.13,.46,.10,n=(5,5),rep=s['rep'])
def front_wht(X,W,D): m=S[X]['w']; h=W/2-.07; f=FR(D-.012); rect(m,f,-h+.05,h-.05,1.14,1.36); oband(f,(-h+.06,1.20),(h-.06,1.20),.08,'guil',.003,'ff_wband'); [rect('ff_gilt',f,-h+.06,h-.06,z,z+.010,.004) for z in(1.165,1.31)]
X_ST['wht']=dict(door=door_wht,frieze=frieze_wht,chest=foot_wht,pull=pull_wht,chair=dict(back=back_wht,front=front_wht,arm=arm_wht,crest=.95,splay=.0,off=(.5,.25)),easy=dict(za=1.95,lift=.06,leg='flute',off=(.5,.25)))
reg_chairs('wht','white chair with a stuffed back, Shipbuilder Fig. 102')
def rest(X,src,W2=6.6,z=.46,mk=None):
    """stool, easy chair, wardrobes, chest and the tables on straight legs, the same joinery for every set"""
    piece('stool_'+X,1.4,1.4,1.48,src=src,zc=.9)(lambda:stool(X)); far('stool_'+X)(far_stool(X)); piece('easy_'+X,2.5,2.6,3.15,src='Shipbuilder Figs. 94 and 95 for the shape',zc=1.5)(lambda:easy(X)); far('easy_'+X)(far_easy(X))
    piece('ward_'+X,2.2,1.75,6.6,src=src,zc=3.3)(lambda:ward(X)); far('ward_'+X)(far_ward(X,2.2,1.75,6.6)); piece('ward2_'+X,3.6,1.75,6.7,src=src,zc=3.3)(lambda:ward(X,3.6,1.75,6.7,True)); far('ward2_'+X)(far_ward(X,3.6,1.75,6.7)); piece('drawers_'+X,3.0,1.6,3.2,src=src,zc=1.6)(lambda:chest(X)); far('drawers_'+X)(far_chest(X,3.,1.6,3.2,z))
def tables(X,src):
    L=[(a*.83,.80+b*.43) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; K=[(a*.92,1.5+b*.92) for a in(-1,1) for b in(-1,1)]; J=[(a*.50,.65+b*.50) for a in(-1,1) for b in(-1,1)]; Q=[(.65,0),(.65,1.3),(-.65,1.3),(-.65,0)]
    piece('taboval_'+X,2.4,1.6,2.42,src=src,zc=1.3)(lambda:tab(X,oval(1.2,.80,24,0,.80),2.42,.40,.09,legs=L)); far('taboval_'+X)(far_tab(X,oval(1.2,.80,24,0,.80),2.42,.4,L)); piece('tabround_'+X,3.,3.,2.42,src=src,zc=1.3)(lambda:tab(X,oval(1.5,1.5,28,0,1.5),2.42,.44,.12,legs=K)); far('tabround_'+X)(far_tab(X,oval(1.5,1.5,28,0,1.5),2.42,.44,K))
    def f(): m=S[X]['w']; tab(X,[(x,.65+(y-.65)*.97) for x,y in Q],2.3,.40,.07,legs=J,lines=False); drawer(X,FR(1.23),-.40,.40,1.87,2.17,0,k=False,h=False); knob(S[X]['met'],FR(1.23),0,2.02,.032); box(m,-.50,.50,.15,1.15,.72,.76)
    piece('tabside_'+X,1.3,1.3,2.3,src=src,zc=1.2)(f); far('tabside_'+X)(far_tab(X,Q,2.3,.4,J))
rest('wht','made up in the manner of the set'); tables('wht','made up in the manner of the set')
def rail_wht(X,W,D): m=S[X]['w']; P=three(-W/2+.09,W/2-.09,D-.06,.08); sweep(m,[(x,y,0.) for x,y in P],[(0,.94),(0,1.16)],caps=False); swb('ff_wband',P,[(.003,.975),(.003,1.085)],'guil'); [sweep('ff_gilt',[(x,y,0.) for x,y in P],[(.004,z),(.004,z+.012)],caps=False) for z in(.95,1.10)]; rect(m,BK(.08),-W/2+.1,W/2-.1,.94,1.16)
def feet_wht(X,W,D): [leg(X,x,D-.13,.96,1,1) for x in(-W/2+.16,-W/6,W/6,W/2-.16)]; [taper(S[X]['w'],x,.15,.96,.055,.042) for x in(-W/2+.16,W/2-.16)]
def armo_wht(X,q,w,D):   # low closed arm: stuffed inside, a post with a gilt flower in front
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; x=q*(w+.02); y1=D-.12; loft(m,[(x,y1,2.10,.055,.050),(x,y1,1.14,.050,.050)]); box(m,x-.07,x+.07,y1-.07,y1+.06,2.10,2.17); patera('ff_gilt',FR(y1+.05),x,2.0,.045,.002,6,.012); tube(m,crom([(x,.24,2.42),(x,.62,2.26),(x,1.15,2.17),(x,y1,2.155)],3),.042,6); P=[(.30,1.14),(y1-.04,1.14),(y1-.04,2.12),(1.1,2.14),(.62,2.22),(.30,2.36)]; padded(c,SX(x,-q),P,r,(0,.3),.015,.06); poly(c,SX(x,q),P,.015,uvf=lambda u,v:(u/r,v/r+.3)); gline(X,FR(y1+.05),R(x-.026,x+.026,1.22,1.88),.001,.008)
piece('sofa_wht',5.95,2.25,2.9,src='made up from the chairs of Shipbuilder Fig. 102',zc=1.4)(lambda:sofa2('wht',5.86,2.24,2.85,lambda a:2.70+.10*(1-a*a),SEC_W,arm=armo_wht,rail=rail_wht,feet=feet_wht)); far('sofa_wht')(far_sofa2('wht',5.86,2.24,lambda a:2.70+.10*(1-a*a),.94,'full',(-2.77,-.977,.977,2.77)))
def wt_wht(X='wht'): m,Z,W,D=dt_wht(X,False); desk_back(X,W-.44,Z,.52,k=False); ring('ff_leath',TP(Z),R(-1.05,1.05,.60,D-.16),[(0,.002),(.045,.002)]); rect('ff_leath',TP(Z),-1.005,1.005,.645,D-.205,.002,sc=(1.5,1.5)); ring('ff_gilt',TP(Z),R(-1.03,1.03,.62,D-.18),[(0,.004),(.008,.004)]); blotter(0,1.09,Z+.004,1.1,.60); inkstand(0,.68,Z+.004); paperrack(m,.80,.58,Z+.004,.60)
piece('wt_wht',3.2,1.6,3.15,src='the dressing table of Shipbuilder Fig. 102 without its glass',zc=1.6)(lambda:wt_wht()); far('wt_wht')(far_kd('wht',3.2,.78,.44,None,(1.38,.52,3.10)))
def bunk(X,src,fn,fr): piece('bunk_'+X,6.5,2.6,6.6,body=[(-3.25,3.25,0,2.6,0,2.6),(-3.25,3.25,0,.55,4.2,6.3)],src=src,zc=3.)(lambda:(fn(),pullman(X,6.36))); far('bunk_'+X)(fr)
bunk('wht','bed_wht under the Pullman berth of Shipbuilder Fig. 109, painted',lambda:bed_pan('wht',2.58,6.46,3.2,2.5),far_bunk('wht',2.6,hh=3.2,fh=2.5,band=True))
# ================ sat: satinwood banded with walnut, after Olympic's suite bedroom C 76 (Shipbuilder Fig. 101)
def ovalin(m,F,u,v,a,b,d,w=.03,fill=None,n=16): Q=[(u+a*cos(t),v+b*sin(t)) for t in np.arange(n)*2*pi/n]; ring(m,F,Q,[(0,d),(w,d)]); fill and rect(fill,F,u-a*.70,u+a*.70,v-b*.70,v+b*.70,d,turn=False) if False else 0
def back_sat(X,F,h,H):   # tall stuffed panel in a thin banded frame with rounded corners
    s=S[X]; m=s['w']; b=s['band']; c=s['cloth']; r=s['rep']; hw=h-.030; z0,z1=1.62,H-.03; k=.13; P=[(-hw,z0),(hw,z0),(hw,z1-k),(hw-k*.10,z1-k*.42),(hw-k*.42,z1-k*.08),(hw-k*1.1,z1),(-hw+k*1.1,z1),(-hw+k*.42,z1-k*.08),(-hw+k*.10,z1-k*.42),(-hw,z1-k)]; bend(m,F,P+P[:1],[(-.030,-.028),(-.034,.022),(0,.034),(.034,.022),(.030,-.028)],caps=False); bend(b,F,P+P[:1],[(.006,.0345),(.020,.030)],caps=False)
    e=.028; q=lambda n:[(-hw+e+(2*hw-2*e)*t,z0+e) for t in np.linspace(0,1,n)]; I=q(4)+[(hw-e,z0+(z1-z0)*.4)]+[(p[0]-e*np.sign(p[0]),p[1]-e*.9) for p in P[2:-1]]+[(-hw+e,z1-k),(-hw+e,z0+(z1-z0)*.4)]; padded(c,F,I,r,(.5,.02)); poly(c,F,I[::-1],-.012,uvf=lambda u,v:(u/r+.5,v/r))
def front_sat(X,W,D): s=S[X]; h=W/2-.07; f=FR(D-.012); rect(s['w'],f,-h+.05,h-.05,1.14,1.36); [rect(s['band'],f,-h+.06,h-.06,z,z+.016,.002) for z in(1.17,1.315)]
def arm_sat(X,W,D):   # flat arm with a pad, on a square post that stands over the front leg
    s=S[X]; m=s['w']; h=W/2-.07
    for q in(-1,1): loft(m,[(q*h,D-.075,2.08,.034,.034),(q*h,D-.075,1.72,.026,.026),(q*h,D-.075,1.36,.050,.050)]); bend(m,SX(q*h,1),[(.10,2.20),(.50,2.17),(.95,2.13),(D-.10,2.12),(D+.0,2.10)],[(-.035,-.036),(.022,-.036),(.022,.036),(-.035,.036),(-.035,-.036)]); pil(s['cloth'],q*h,.66,2.165,.12,.50,.10,n=(5,5),rep=s['rep'])
def door_sat(X,f,a,b,c,e,hand):   # flush veneered door with a crossbanded edge, moulded panels and an inlaid oval
    s=S[X]; m=s['w']; w=s['band']; t=.05; rect(m,f,a,b,c,e,t,turn=True,off=_o()); edged(m,f,a,b,c,e,t); tall=e-c>3; ring(w,f,R(a+.035,b-.035,c+.035,e-.035),[(0,t+.0015),(.045,t+.0015)]); zs=((c+.17,c+1.46),(c+1.62,e-.17)) if tall else ((c+.15,e-.15),); u=(a+b)/2
    for p,q in zs: ring(m,f,R(a+.16,b-.16,p,q),[(0,t),(.012,t+.020),(.032,t+.012),(.046,t+.002)]); rect(m,f,a+.206,b-.206,p+.046,q-.046,t+.002,turn=True,off=_o())
    p,q=zs[-1]; k=min((b-a)*.17,.24); ovalin(w,f,u,(p+q)/2+(.25 if tall else 0),k,k*1.45,t+.0035); patera(w,f,u,(p+q)/2+(.25 if tall else 0),k*.42,t+.002,8,.004); v=b-.075 if hand>0 else a+.075; knob(s['met'],f,v,c+(1.95 if tall else (e-c)*.6),t,.036); key(s['met'],f,v,c+2.12,t) if tall else 0
def frieze_sat(X,f,x0,x1,z0,z1): oband(f,(x0+.05,z0+.05),(x1-.05,z0+.05),z1-z0-.10,'guil',.004,'ff_sband'); [rect(S[X]['band'],f,x0,x1,z,z+.018,.003) for z in(z0+.012,z1-.03)]
def foot_sq(X,x0,x1,d):   # short turned feet under square blocks, a banded plinth rail
    s=S[X]; m=s['w']; [(turned(m,x,y,[(.030,0),(.050,.06),(.038,.12),(.060,.30)],8,reeds(4,.9)),box(m,x-.070,x+.070,y-.070,y+.070,.30,.46,skip='+z')) for x in(x0+.075,x1-.075) for y in(.09,d-.075)]; sweep(m,[(x,y,.46) for x,y in three(x0,x1,d)],[(-.02,-.09),(.0,-.085),(.018,-.05),(.018,-.02),(0,.0)],caps=False); return .46
foot_sq.han='rose'
def pull_sat(X,F,a,b,c,e): s=S[X]; rect(s['w'],F,a,b,c,e,-.002,turn=True,off=_o()); ring(s['band'],F,R(a+.09,b-.09,c+.09,e-.09),[(0,.0),(.045,.0)]); ring(s['w'],F,R(a+.16,b-.16,c+.16,e-.16),[(0,-.002),(.012,.016),(.03,-.002)])
X_ST['sat']=dict(door=door_sat,frieze=frieze_sat,chest=foot_sq,pull=pull_sat,chair=dict(back=back_sat,front=front_sat,arm=arm_sat,leg='reed',crest=.30,splay=.0,off=(.5,.25)),easy=dict(za=1.95,lift=.05,leg='reed',off=(.5,.25)))
reg_chairs('sat','chair of Shipbuilder Fig. 101; arms made up'); rest('sat','made up in the manner of the set')
# ---------------- white linen cover with openwork let in over a coloured lining, and the frilled pillow: the beds of Shipbuilder Figs. 101 and 103
LK=1.8   # feet to one breadth of the lace picture: a scallop is .30 ft
def let_in(A,B,v0,v1,lin,o=0.,up=(0,0,.005),half=True):
    """openwork between the lines A and B of points: coloured lining, white lace over it"""
    A,B=np.asarray(A,float),np.asarray(B,float); s=cum((A+B)/2)/LK+o; n=len(A); u=np.array(up,float)
    if lin: grid(lin,[[tuple(a),tuple(b)] for a,b in zip(A,B)],[[(q,0),(q,.1)] for q in s])
    grid('ff_lace',[[tuple(a+u),tuple(b+u)] for a,b in zip(A,B)],[[(q,v0),(q,v1)] for q in s])
def whitework(x0,x1,y0,y1,zt,fall=None,lin='ff_satn_gold',med=False,cross=(),seed=1,nx=10,plump=.06,tuck=None):
    """the whole cover. fall=(xa,xb,ye,z0): between xa and xb it hangs outside the rail, in the plane y=ye, to the height z0. med: an oval of netting in the middle. cross: bands across the bed at these x"""
    r=np.random.default_rng(seed); p=r.random(4)*6.3; c=(y0+y1)/2; h=(y1-y0)/2; w1=.147*LK; L='ff_white_l'
    def T(x,y,l=0.): t=(x-x0)/(x1-x0); e=min(1.,9*min(t,1-t)+.35); return (x,y,zt+(plump*(1-((y-c)/h)**2)+.009*sin(x*2.3+y*1.7+p[0])+.007*sin(x*4.1-y*2.9+p[1]))*e-(1-e)*.04+l)
    def E(x,y,dz=-.004): i=min(nx-1,max(0,int((x-x0)/(x1-x0)*nx+1e-9))); a,b=T(X[i],y),T(X[i+1],y); t=(x-X[i])/(X[i+1]-X[i]); return (x,y,a[2]+(b[2]-a[2])*t+dz)   # on the edge of the piece on top, whose points stand further apart
    X=np.linspace(x0,x1,nx+1); uv=lambda P:[[(q[0]/1.5,q[1]/1.5) for q in g] for g in P]; ya,yb=y0+.20,y1-.20
    for Y in((y0+.02,y0+.10,ya),(ya+w1,c-.45*h,c,c+.45*h,yb-w1),(yb,y1-.06)): G=[[T(x,y) for y in Y] for x in X]; grid(L,G,uv(G))
    for a,k in((ya,1),(yb,-1)): let_in([T(x,a) for x in X],[T(x,a+k*w1) for x in X],.838,.985,lin,.2)
    for q in cross: V=np.linspace(ya+w1,yb-w1,6); let_in([T(q,y,.006) for y in V],[T(q+w1,y,.006) for y in V],.838,.985,lin,.1,(0,0,.004))
    if med:
        n=18; R_=lambda f,l:[T((x0+x1)/2+.35+med*f*cos(t),c+med*.42*f*sin(t),l) for t in np.linspace(0,2*pi,n+1)]; [grid(m_,[[a,b,d] for a,b,d in zip(R_(1.,l),R_(.55,l+.002),R_(0.,l+.003))],[[(q[0]/LK,.5625+(q[1]-c)/LK*.85) for q in g] for g in zip(R_(1.,0),R_(.55,0),R_(0.,0))]) for m_,l in((lin,.007),('ff_lace',.011))]; let_in(R_(1.13,.010),R_(.97,.013),.955,.998,None,0.,(0,0,.002))
    xa,xb,ye,z0=fall or (x1,x1,y1,0)
    for a,b in((x0,xa),(xb,x1)):
        if b-a>.05: Q=np.linspace(a,b,3); G=[[E(x,y1-.075),(x,y1-.005,T(x,y1)[2]-.05),(x,y1+.02,tuck or zt-.34)] for x in Q]; grid(L,G,[[(x/1.5,k*(.2 if k<2 or not tuck else .4)) for k in range(3)] for x in Q])
    if not fall: return
    n=int((xb-xa)/.112); Q=np.linspace(xa,xb,n+1); f=2*pi*Q/.58+1.5*np.sin(Q*1.15+p[2]); w=(.5+.5*np.sin(f))**1.15; j=.030*np.sin(Q*2.1+p[3])+.012*np.sin(Q*7.)
    hz=[zt-.17,zt-.55,z0+1.06,z0+.64,z0+.64-w1*.9,z0+.36,z0]; am=lambda z:.012+.125*max(0.,(zt-.17-z)/(zt-.17-z0))**.55
    H=[[(x,ye-.10+am(z)*w[i],z+j[i]*((zt-z)/(zt-z0))) for z in hz] for i,x in enumerate(Q)]; top_=[[E(x,y1-.075),(x,(y1-.06+ye-.10)/2+.012,zt-.030)]+H[i][:1] for i,x in enumerate(Q)]; grid(L,[a+b[1:4] for a,b in zip(top_,H)],[[(x/1.5,v) for v in(0,.05,.14,.4,.7,1.)] for x in Q]); col=lambda k:[g[k] for g in H]; N=(0,.005,0)
    let_in(col(3),col(4),.838,.985,lin,.3,N); grid(L,[g[4:6] for g in H],[[(x/1.5,v) for v in(0,.12)] for x in Q]); let_in(col(5),col(6),.996,.754,None,.3,N)
mat('ff_white_l',(.80,.785,.735),.86,two=True,nrm='c_linen_n.png',ns=.5,web=dict(k='linen',sharp=80,cut=1.7))
def frill(G,w=.13):
    """scalloped whitework frill round a pillow that pil() has drawn"""
    I,J=len(G)-1,len(G[0])-1; ij=[*((i,J-1) for i in range(1,I)),*((I-1,j) for j in range(J-2,0,-1)),*((i,1) for i in range(I-2,0,-1)),*((1,j) for j in range(2,J-1))]; P=np.array([G[i,j] for i,j in ij]); C=P.mean(0); D=[]
    for i in range(len(P)): t=P[(i+1)%len(P)]-P[i-1]; n=np.cross(t,(0,0,1.)); n/=np.linalg.norm(n)+1e-9; n=n if n@(P[i]-C)>0 else -n; D.append(n*w+np.array([0,0,(-.03+.022*(-1)**i)]))
    A=[tuple(p) for p in P]+[tuple(P[0])]; B=[tuple(p+d) for p,d in zip(P,D)]; let_in(A,B+B[:1],.99,.754,None,0.,(0,0,0))
def leeb(m,E,x,s,l,z0,z1,t=.032,k=.44,band=None):   # solid side board, its far corner rounded in a quarter circle, a moulding inside the edge
    P=[(0,z0),(l,z0)]+[(l-k+k*cos(a),z1-k+k*sin(a)) for a in np.linspace(0,pi/2,6)]+[(0,z1)]; Q=[(x+s*u,v) for u,v in P]; brd(m,E,Q[::s],-t,t); bend(m,E,Q[1:],[(-.03,-t-.012),(.025,-t-.014),(.04,0),(.025,t+.014),(-.03,t+.012)] if s<0 else [(.03,-t-.012),(-.025,-t-.014),(-.04,0),(-.025,t+.014),(.03,t+.012)],caps=False); i=.14; q=[(x+s*u,v) for u,v in [(.05,z0+.10),(l-i,z0+.10)]+[(l-k+(k-i)*cos(a),z1-k+(k-i)*sin(a)) for a in np.linspace(0,pi/2,4)]+[(.05,z1-i)]]; ring(band or m,E,q[::s],[(0,t+.001),(.022,t+.001)] if band else [(0,t),(.012,t+.014),(.03,t)])
def bed_sat(X='sat',W=3.1,L=6.5,hh=3.30,fh=2.62,lin='ff_satn_gold',seed=3):
    s=S[X]; m=s['w']; b=s['band']; x0,x1=-L/2+.10,L/2-.10; A,B=.09,W-.09; c=W/2; r=.076
    for x,z1,o in((x0,hh,-1),(x1,fh,1)):
        for y in(A,B):
            loft(m,[(x,y,z1-.13,r,r),(x,y,.40,r,r)]); turned(m,x,y,[(.030,0),(.052,.06),(.036,.12),(.066,.32),(.050,.36),(.066,.40)],8)
            for F,u in((SX(x+o*r,o),y),(FR(y+r) if y>c else None,x)): F and (ring(b,F,R(u-.048,u+.048,z1-.40,z1-.18),[(0,.0015),(.012,.0015)]),oband(F,(u+.034,.55),(u+.034,z1-.46),.068,'guil',.002,'ff_nband'))
        for k in(-1,1):
            F=SX(x,k); a,e=A+r,B-r; joined(m,F,a,e,[(.62,.86),(z1-.44,z1-.12)],.15,.040,prof=[(0,0),(.014,.020),(.034,.012),(.05,-.016),(.064,-.018)],edge=False); ring(b,F,R(a+.075,e-.075,.80,z1-.36),[(0,.0415),(.014,.0415)]); swb('ff_sband',[(x+k*.082,A-.085),(x+k*.082,B+.085)][::k],[(.0,z1-.135),(.030,z1-.035)],'egg')
        bend(m,lambda u,v,d,x=x:(x+d,u,v),[(A-.115,z1),(B+.115,z1)],[(-.04,-.112),(.0,-.118),(.012,-.105),(.012,.105),(.0,.118),(-.04,.112)]); box(m,x-.082,x+.082,A-.085,B+.085,z1-.135,z1-.035,skip='-z,+z,-x,+x')
    for y in(A,B-.10): box(m,x0+.05,x1-.05,y-.035,y+.035,1.0,1.42,skip='-x,+x')
    E=FR(B); xa,xb=x0+.07+1.28,x1-.07-1.12; leeb(m,E,x0+.07,1,1.28,1.02,hh-.45,band=b); leeb(m,E,x1-.07,-1,1.12,1.02,fh-.16,band=b); whitework(x0+.06,x1-.06,.10,W-.16,2.06,(xa+.05,xb-.05,W-.03,.42),lin,.92,(),seed)
    for k in range(2): G=pil('ff_linen',x0+.80+.05*k,c-.02,2.22+k*.34,1.30,W-.62,.42,8+5*k,2*(-1)**k,(8,9),o=(0,.3*k)); k and frill(G)
for n_,w_ in(('bed_sat',3.1),('bed4_sat',4.1)): piece(n_,6.6,w_,3.35,src='Olympic C 76, Shipbuilder Fig. 101: panelled ends, side boards, white cover with openwork',zc=1.7)(lambda w_=w_:bed_sat('sat',w_)); far(n_)(far_bed('sat',w_,6.5,3.3,2.6,sp='ff_white_l',side=lambda a,b:_board(a,1,1.32,2.85)+_board(b,-1,1.16,2.46),drop=(-1.75,1.93,.42)))
def ped(X,x0,x1,d,Z,out):   # pedestal of drawers on a box base; out: the side that shows
    s=S[X]; m=s['w']; b=s['band']; f=FR(d); z=.24; [rect(m,SX(x,k),0,d,z,Z-.08,0.,turn=True,off=_o()) for x,k in((x0,-1),(x1,1))]; ring(m,SX(x1 if out>0 else x0,out),R(.14,d-.16,.42,Z-.24),[(0,0),(.012,.016),(.034,.016),(.05,0)]); sweep(m,[(x1,.0,0),(x1,d,0),(x0,d,0),(x0,.0,0)],[(.03,0),(.03,.17),(.012,.20),(.0,.24)],caps=False)
    rect(m,f,x0,x1,z,Z-.08,0.,turn=True); e=.10; [oband(f,(u+.030,z+.06),(u+.030,Z-.14),.060,'guil',.002,'ff_nband') for u in(x0+e/2,x1-e/2)]; [drawer(X,f,x0+e,x1-e,p,q,0.,k=False) for p,q in((z+.03,.78),(.82,1.34),(1.38,1.90),(1.98,Z-.14))]; rect(b,f,x0+e,x1-e,1.925,1.955,.003)
def kneehole(X='sat',W=3.34,D=1.56,Z=2.48,p=1.0):
    s=S[X]; m=s['w']; b=s['band']; h=W/2-.06; d=D-.08; [ped(X,*sorted((k*h,k*(h-p))),d,Z,k) for k in(-1,1)]; i=h-p; top(m,three(-W/2,W/2,D),Z,MB); g=FR(d-.07); rect(m,g,-i,i,Z-.42,Z-.08); ring(b,g,R(-i+.07,i-.07,Z-.36,Z-.14),[(0,.0015),(.014,.0015)]); rect(m,FR(.05),-i,i,.0,Z-.40,0.,turn=True); swb(b,three(-W/2,W/2,D),[(-.006,Z-.054),(-.006,Z-.036)],'flat'); return m,b,h
def dt_sat(X='sat',W=3.34):
    D,Z=1.56,2.48; k_=(3.34-W)/.84; m,b,h=kneehole(X,W,D,Z,1.-.28*k_); d=.56; x1=W/2-.07; x0=x1-.66+.13*k_; q_=1-.22*k_; z1=Z+.28; z2=z1+1.62; z3=z2+.25; C=FR(.30)
    for k in(-1,1):
        a,e=sorted((k*x0,k*x1)); v=(a+e)/2; f=FR(d)
        for p,q,dd in((Z,z1,d),(z2,z3,.44)): f=FR(dd); box(m,a,e,.02,dd,p,q,skip='-y,+z' if p>Z else '-z,-y,+z'); ring(b,f,R(a+.07,e-.07,p+.06,q-.06),[(0,.0015),(.014,.0015)])
        top(m,three(a-.02,e+.02,d+.025),z1+.02,SQ); rect(m,FR(.32),a+.02,e-.02,z1,z2); [rect(m,SX(x,q),0,.32,z1,z2,0.,turn=True) for x,q in((a+.02,-1),(e-.02,1))]
        for u in(v-.15*q_,v+.15*q_): box(m,u-.115*q_,u+.115*q_,.32,.40,z1+.02,z2,skip='-z,+z,-y'); oband(FR(.40),(u+.062*q_,z1+.12),(u+.062*q_,z2-.10),.124*q_,'guil',.003,'ff_sband'); [box(m,u-.130*q_,u+.130*q_,.32,.42,p,q,skip='-y,-z') for p,q in((z1+.02,z1+.09),(z2-.07,z2))]
    rect(m,C,-x0,x0,z2,z3); oband(C,(-x0+.05,z2+.06),(x0-.05,z2+.06),.13,'anth',.004,'ff_sband'); P=[(x1+.01,.0),(x1+.01,.45),(x0-.01,.45),(x0-.01,.31),(-x0+.01,.31),(-x0+.01,.45),(-x1-.01,.45),(-x1-.01,.0)]; sweep(m,[(x,y,z3) for x,y in P],[(0,-.01),(.02,.0),(.05,.045),(.05,.075),(.0,.09)],caps=False); poly(m,TP(z3+.09),P,0.)
    glassy(m,FR(.20),R(-x0-.03,x0+.03,z1-.06,z2+.03),.0,((0,0),(.012,.05),(.05,.055),(.075,.02),(.10,.008)),.06); box(m,-x0,x0,.02,.24,Z,z1-.06,skip='-z,-y,-x,+x'); rect(b,FR(.24),-x0+.06,x0-.06,Z+.09,Z+.105,.0015); c_=.70-.10*k_; rect('ff_white_l',TP(Z+.004),-c_,c_,.62,D+.004,sc=(1.5,1.5)); let_in([(-c_,D+.006,Z+.004),(c_,D+.006,Z+.004)],[(-c_,D+.012,Z-.26),(c_,D+.012,Z-.26)],.995,.754,None,0.,(0,.002,0))
piece('dt_sat',3.4,1.6,4.8,src='Olympic C 76, Shipbuilder Fig. 101',zc=2.4)(lambda:dt_sat()); far('dt_sat')(lambda:fbox(('ff_satin',-1.67,1.67,0,1.56,2.4,2.48,'-y,-z'),('ff_satin',-1.6,-.6,0,1.48,0,2.4,'-y,-z,+z'),('ff_satin',.6,1.6,0,1.48,0,2.4,'-y,-z,+z'),('ff_satin',-.6,.6,0,1.41,2.06,2.4,'-y,-x,+x,+z'),('ff_satin',.94,1.6,0,.42,2.48,4.75,'-y,-z'),('ff_satin',-1.6,-.94,0,.42,2.48,4.75,'-y,-z'),('ff_satin',-.94,.94,0,.3,4.3,4.75,'-y,-x,+x'),('ff_mirror',-.94,.94,0,.22,2.6,4.35,'-y,-x,+x,-z,+z')))
def wt_sat(X='sat'):
    W,D,Z=3.16,1.72,2.48; m,b,h=kneehole(X,W,D,Z,.94); ring('ff_leath',TP(Z),R(-W/2+.16,W/2-.16,.68,D-.15),[(0,.002),(.05,.002)]); rect('ff_leath',TP(Z),-W/2+.21,W/2-.21,.73,D-.20,.002,sc=(1.5,1.5)); ring('ff_gilt',TP(Z),R(-W/2+.18,W/2-.18,.70,D-.17),[(0,.004),(.008,.004)]); desk_back(X,W-.16,Z,.58); blotter(0,1.16,Z+.004,1.2,.78); inkstand(0,.76,Z+.004); paperrack(m,.96,.70,Z+.004,.70)
piece('wt_sat',3.2,1.8,3.25,src='the dressing table of Shipbuilder Fig. 101 without its glass',zc=1.6)(lambda:wt_sat()); far('wt_sat')(lambda:fbox(('ff_satin',-1.58,1.58,0,1.72,2.4,2.48,'-y,-z'),('ff_satin',-1.52,-.58,0,1.64,0,2.4,'-y,-z,+z'),('ff_satin',.58,1.52,0,1.64,0,2.4,'-y,-z,+z'),('ff_satin',-1.5,1.5,0,.58,2.48,3.1,'-y,-z'),('ff_leath',-1.36,1.36,.72,1.54,2.486,2.49,'-x,+x,-y,+y,-z')))
# ---------------- washstand with S-shaped side boards on the marble and a marble back under a cornice; Fig. 101 shows no glass over it
def sboard(m,x,k,Z,l,t=.028):   # k: the way it looks; both faces show, light rounded edge
    P=[(l,Z+.10),(l,Z+.22),(l*.975,Z+.31),(l*.91,Z+.37),(l*.83,Z+.385),(l*.70,Z+.40),(l*.655,Z+.44),(l*.52,Z+.47),(l*.41,Z+.55),(l*.34,Z+.68),(l*.27,Z+.80),(l*.17,Z+.87),(0,Z+.89)]; Q=[(0,Z),(l,Z)]+P; F=SX(x,1); brd(m,F,Q,-t,t); bend(m,F,[(l,Z)]+P,[(-.022,-t-.010),(.016,-t-.012),(.028,0),(.016,t+.012),(-.022,t+.010)],caps=False)
def ws_sat(X,W,D,Z,n,doors):
    s=S[X]; m=s['w']; b=s['band']; mb=s['marb']; h=W/2-.07; d=D-.10; f=FR(d); e=.11; z=foot_sq(X,-h,h,d); rect(m,f,-h,h,z,Z-.10,0.,turn=True)
    for k in(-1,1):
        F=SX(k*h,k); rect(m,F,0,d,z,Z-.10,0.,turn=True,off=_o()); ring(m,F,R(.17,d-.17,z+.14,Z-.66),[(0,0),(.012,.020),(.034,.012),(.05,-.004)]); ring(b,F,R(.23,d-.23,z+.20,Z-.72),[(0,.0015),(.014,.0015)]); ring(b,F,R(.17,d-.17,Z-.50,Z-.20),[(0,.0015),(.014,.0015)])
        for G,u in((F,d-e/2-.012),(F,.07),(f,k*(h-e/2-.012))): oband(G,(u+.034,z+.06),(u+.034,Z-.62),.068,'guil',.002,'ff_nband'); ring(b,G,R(u-.045,u+.045,Z-.52,Z-.18),[(0,.0015),(.012,.0015)])
    a=h-e-.03; [drawer(X,f,p+.01,q-.01,Z-.54,Z-.16,0.,k=False) for p,q in zip(np.linspace(-a,a,n*2+1),np.linspace(-a,a,n*2+1)[1:])]; [door_sat(X,f,p,q,z+.06,Z-.60,g) for p,q,g in doors(a)]
    return m,b,mb,h,d,f
def back_ws(X,W,Z,m,mb,y,h1=1.16):   # marble back in a wooden frame with an ogee head, cornice over it
    B=FR(0.); rect(mb,B,-W/2+.05,W/2-.05,Z,Z+h1,y,sc=(2.,2.)); w=W/2-.05; H_=[(w-.10,Z+.80),(w-.12,Z+.92),(w-.26,Z+.98),(w-.34,Z+1.05),(w-.60,Z+1.08)]; O_=[(w-.10,Z)]+H_+[(-u,v) for u,v in H_[::-1]]+[(-w+.10,Z)]; g=[(p,(np.clip(p[0]*1.0,-w,w) if i in(0,len(O_)-1) else (w if p[0]>w-.2 else -w if p[0]<-w+.2 else p[0]),Z if i in(0,len(O_)-1) else (p[1] if abs(p[0])>w-.13 else Z+h1))) for i,p in enumerate(O_)]; grid(m,[[B(*p,y+.03),B(*q,y+.03)] for p,q in g],[[(p[0]/4,p[1]/2),(q[0]/4,q[1]/2)] for p,q in g]); grid(m,[[B(*p,y),B(*p,y+.03)] for p in O_],[[(i*.1,0),(i*.1,.02)] for i in range(len(O_))],flip=True)
    sweep(m,[(x,yy,Z+h1) for x,yy in three(-W/2+.05,W/2-.05,.12)],[(0,-.04),(.014,-.03),(.02,.02),(.075,.085),(.085,.13),(.0,.145)]); rect(m,TP(Z+h1+.145),-W/2+.05,W/2-.05,0,.12); [rect(m,SX(k*(W/2-.05),k),0,y+.03,Z,Z+h1) for k in(-1,1)]
def ws1_sat(X='sat'):
    W,D,Z=2.5,1.66,2.60; m,b,mb,h,d,f=ws_sat(X,W,D,Z,1,lambda a:[(-a,-.004,1),(.004,a,-1)]); slabhole(mb,-W/2,W/2,0,D-.02,Z,0,.93,.60,.40,None,20,rep=2.); back_ws(X,W,Z,m,mb,.05); [sboard(m,k*(W/2-.16),-k,Z,1.22) for k in(-1,1)]; [tap('ff_nick',x,.27,Z) for x in(-.28,.28)]; [ringholder(FR(.05),x,Z+.52,.05) for x in(-.62,.62)]; soapdish(.72,.44,Z+.002)
piece('ws1_sat',2.6,1.7,4.0,src='Olympic C 76, Shipbuilder Fig. 101',zc=2.)(lambda:ws1_sat())
def ws2_sat(X='sat'):
    W,D,Z=4.0,1.75,2.62; m,b,mb,h,d,f=ws_sat(X,W,D,Z,2,lambda a:[(-a,-a/2-.004,1),(-a/2+.004,-.01,-1),(.01,a/2-.004,1),(a/2+.004,a,-1)]); hx=W/4
    for k in(-1,1): slabhole(mb,*(sorted((0,k*W/2))),0.,D-.05,Z,k*hx,.98,.58,.41,None,16,edge=False)
    sweep(mb,[(x,y,Z) for x,y in three(-W/2,W/2,D-.05)],OG,uvs=(lambda l:l/2.4,lambda v:v*.07)); back_ws(X,W,Z,m,mb,.05); [sboard(m,k*(W/2-.16),-k,Z,1.26) for k in(-1,1)]; fittings2(X,Z,hx,FR(.03))
piece('ws2_sat',4.1,1.8,4.0,src='as ws1_sat, double',zc=2.)(lambda:ws2_sat())
def far_wss(W,D,bas): return lambda:(fbox(('ff_marb',-W/2,W/2,0,D-.03,2.5,2.6,'-y,-z'),('ff_satin',-W/2+.07,W/2-.07,0,D-.1,.44,2.5,'-y,-z,+z'),('ff_satin',-W/2+.05,W/2-.05,0,.2,3.76,3.9,'-y'),('ff_marb',-W/2+.05,W/2-.05,0,.06,2.6,3.76,'-y,-z,+z')),[box('ff_satin',x-.05,x+.05,y-.05,y+.05,0,.44,skip='-z,+z') for x in(-W/2+.14,W/2-.14) for y in(.09,D-.17)],[quad('ff_satin',[(k*(W/2-.16),0,2.6),(k*(W/2-.16),1.2,2.6),(k*(W/2-.16),.6,3.04),(k*(W/2-.16),0,3.48)][::g],[(0,0)]*4) for k in(-1,1) for g in(-1,1)],[poly('ff_china',TP(2.6),oval(.55,.38,8,x,.95),.006) for x in bas])
far('ws1_sat')(far_wss(2.5,1.66,(0,))); far('ws2_sat')(far_wss(4.,1.75,(-1.,1.)))
# ---------------- sofa with a long carved top rail; the arms sweep down from it
SEC_S=[(-.085,-.030),(-.085,.020),(-.055,.036),(.045,.036),(.060,.022),(.060,-.030),(-.085,-.030)]
def rail_sat(X,W,D): s=S[X]; m=s['w']; P=three(-W/2+.09,W/2-.09,D-.06,.08); sweep(m,[(x,y,0.) for x,y in P],[(0,.94),(0,1.16)],caps=False); [sweep(s['band'],[(x,y,0.) for x,y in P],[(.002,z),(.002,z+.018)],caps=False) for z in(.965,1.10)]; rect(m,BK(.08),-W/2+.1,W/2-.1,.94,1.16)
def feet_sat(X,W,D): [leg(X,x,D-.13,.96,1,1,'reed') for x in(-W/2+.16,0.,W/2-.16)]; [taper(S[X]['w'],x,.15,.96,.055,.042) for x in(-W/2+.16,W/2-.16)]
def armo_sat(X,q,w,D):
    s=S[X]; m=s['w']; y1=D-.42; F=SX(q*(w+.02),q); bend(m,F,[tuple(p) for p in crom([(.30,2.62),(.42,2.30),(.70,2.08),(1.05,2.03),(y1,2.02)],3)]+volute(y1,1.90,.12,.05,1,1.5,8)[1:],[(-.030,-.052),(.030,-.052),(.036,0),(.030,.052),(-.030,.052),(-.030,-.052)],caps=False); loft(m,[(q*(w+.02),y1-.02,1.80,.040,.045),(q*(w+.01),y1-.08,1.46,.030,.032),(q*w,y1+.02,1.14,.046,.046)]); pil(s['cloth'],q*(w+.02),1.22,2.075,.15,.86,.12,n=(5,5),rep=s['rep'])
def sofa_sat(X='sat',W=5.86,D=2.24):
    tf=lambda a:2.72; sofa2(X,W,D,2.85,tf,SEC_S,n=8,arm=armo_sat,rail=rail_sat,feet=feet_sat); w=W/2-.14; F=BP(.40,1.36,.12); U=np.linspace(-w+.02,w-.02,9); v0,v1,h=ORB['egg']; grid('ff_sband',[[F(u,2.668,.0375),F(u,2.758,.0375)] for u in U],[[(u*h/.09,v0),(u*h/.09,v1)] for u in U],flip=True); loose(X,-w+.80,.94,1.42,1.26,64,26,'ff_satn_gold','ff_gimp_gold'); loose(X,-w+1.78,.98,1.42,1.22,58,-12,'ff_satn_rose','ff_gimp_cream')
piece('sofa_sat',5.95,2.25,2.85,src='Olympic C 76, Shipbuilder Fig. 101',zc=1.4)(lambda:sofa_sat()); far('sofa_sat')(lambda:(far_sofa2('sat',5.86,2.24,lambda a:2.76,.94,'open',(-2.77,0.,2.77))(),fcush('ff_satn_gold',-1.99,.94,1.42,1.26,64,26),fcush('ff_satn_rose',-1.01,.98,1.42,1.22,58,-12)))
tables('sat','made up in the manner of the set'); bunk('sat','bed_sat under the Pullman berth of Shipbuilder Fig. 109',lambda:bed_sat('sat',2.58,6.4,3.2,2.5),far_bunk('sat',2.58,hh=3.2,fh=2.5,sp='ff_white_l',side=lambda a,b:_board(a,1,1.32,2.75)+_board(b,-1,1.16,2.34),drop=(-1.70,1.88,.42)))
# ================ wal: walnut on curved legs, after Olympic's Georgian stateroom C 80 (Shipbuilder Fig. 103)
def knee(m,x,y,z1,ox,oy,w=.10):
    """acanthus on the knee of a curved leg: a long leaf down the front edge and one on each side, wrapped round the leg"""
    k=math.hypot(ox,oy); n=(ox/k,oy/k); t=(-n[1],n[0]); T=(0,.10,.24,.45,.68); at=lambda v,c:float(np.interp(1-v/z1,T,c))
    def F(u,v,d): r=at(v,(1.,1.14,.90,.60,.42))*w*.93; o=at(v,(0,.070,.066,.016,-.03))*w/.1; a=u/r; return x+n[0]*(o+(r+d)*cos(a))+t[0]*(r+d)*sin(a),y+n[1]*(o+(r+d)*cos(a))+t[1]*(r+d)*sin(a),v
    [leaf3(m,F,q*.028,z1*.975,z1*l,-pi/2+q*.20,g,.014) for q,l,g in((-1,.24,.034),(1,.24,.034),(0,.36,.040))]
def back_wal(X,F,h,H):   # tall back stuffed all over, the cloth carried round the edge, a cord along the seam
    s=S[X]; c=s['cloth']; r=s['rep']; w=h+.035; z0=1.52; P=[(-w*.93,z0),(-w*.31,z0),(w*.31,z0),(w*.93,z0),(w*.97,2.1),(w,H-.12),(w*.90,H-.045),(w*.5,H-.008),(0,H),(-w*.5,H-.008),(-w*.90,H-.045),(-w,H-.12),(-w*.97,2.1)]
    padded(c,F,P,r,(.5,.10),.035,.050,.78); q=P+P[:1]; l=cum(q); grid(c,[[F(*p,.035),F(*p,-.055)] for p in q],[[(p[0]/r+.5,p[1]/r+.10),(p[0]/r+.5+.09*(1 if p[0]>0 else -1),p[1]/r+.10)] for p in q]); poly(c,F,P[::-1],-.055,uvf=lambda u,v:(u/r+.5,v/r+.1)); tube(s['pipe'],[F(*p,.037) for p in P[2:]+P[:2]],.012,3,cap=False)
def front_wal(X,W,D): front_oak(X,W,D); h=W/2-.07; [knee(S[X]['w'],k*h,D-.07,1.14,k,1) for k in(-1,1)]
def door_wal(X,f,a,b,c,e,hand):   # a long bevelled looking glass with a bowed head
    s=S[X]; m=s['w']; t=.05; rect(m,f,a,b,c,e,t,turn=True,off=_o()); edged(m,f,a,b,c,e,t); u=(a+b)/2; w=(b-a)/2-.15; H_=[(w,e-.34),(w*.96,e-.26),(w*.80,e-.225),(w*.58,e-.17),(w*.30,e-.14),(0,e-.13)]; P=[(u-w,c+.20),(u+w,c+.20)]+[(u+x,z) for x,z in H_]+[(u-x,z) for x,z in H_[::-1][1:]]; glassy(m,f,P,t,((0,0),(.012,.024),(.034,.020),(.048,.002)),.05); v=b-.070 if hand>0 else a+.070; knob(s['met'],f,v,c+1.95,t,.036); key(s['met'],f,v,c+2.12,t)
def foot_wal(X,a,b,d): return foot_cab(X,a,b,d)
foot_wal.han='ring'
X_ST['wal']=dict(door=door_wal,frieze=frieze_oak,chest=foot_wal,pull=pull_oak,chair=dict(back=back_wal,front=front_wal,arm=arm_oak,leg='cab',crest=1.42,splay=.0,off=(.5,.25)),easy=dict(za=1.95,lift=.20,leg='cab',off=(.5,.25)))
reg_chairs('wal','high backed chair of Shipbuilder Fig. 103; arms made up'); rest('wal','made up in the manner of the set',z=.62)
# ---------------- bed: moulded ends raised in the middle, wavy splats in them, panels of cane at the sides, white cover with openwork
def shoulder(a,b,z0,z1,k=1.):   # from the foot of one post up, over and down the other; the middle stands higher
    r=[(a,z0),(a,z1-.48*k),(a+.030*k,z1-.36*k),(a+.140*k,z1-.31*k),(a+.170*k,z1-.13*k),(a+.225*k,z1-.03*k),(a+.32*k,z1)]; return r+[(a+b-u,v) for u,v in r[::-1]]
def caned(m,F,P,box_,t=.0,cut=None):
    """panel of cane behind a frame: P outline of the frame's inner edge line; strips of the cane picture, each a third of a foot high"""
    u0,u1,v0,v1=box_; n=max(1,round((v1-v0)/.3333)); h=(v1-v0)/n
    for i in range(n):
        for a,b,w in ((0,1,0),) if i<n-1 or not cut else ((0,1-cut[1]/h,0),(1-cut[1]/h,1,cut[0])): quad('ff_cane',[F(u0+w,v0+h*(i+a),t),F(u1-w,v0+h*(i+a),t),F(u1-w,v0+h*(i+b),t),F(u0+w,v0+h*(i+b),t)],[((u0+w)/1.333,.1255+.249*a),((u1-w)/1.333,.1255+.249*a),((u1-w)/1.333,.1255+.249*b),((u0+w)/1.333,.1255+.249*b)])
def cartouche(u0,u1,v0,v1,k=1.):   # frame of a side panel: hollow corners at the top, sides drawn in a little, soft corners below
    w=(u1-u0)/2; r=[(w-.10*k,v0),(w-.02*k,v0+.03*k),(w,v0+.10*k),(w-.035*k,v0+(v1-v0)*.40),(w-.015*k,v0+(v1-v0)*.66),(w,v1-.24*k),(w-.035*k,v1-.155*k),(w-.115*k,v1-.125*k),(w-.135*k,v1-.045*k),(w-.215*k,v1)]; c=(u0+u1)/2; return [(c+a,b) for a,b in r]+[(c-a,b) for a,b in r[::-1]]
FR3=[(-.055,-.030),(-.058,.024),(-.026,.050),(.034,.050),(.056,.022),(.056,-.030),(-.055,-.030)]
def bed_wal(X='wal',W=3.1,L=6.44,hh=3.42,fh=2.86,lin='ff_satn_gold',seed=8,splats=5):
    s=S[X]; m=s['w']; x0,x1=-L/2+.10,L/2-.10; A,B=.13,W-.14; c=W/2; Q=[(-.070,-.044),(.012,-.086),(.062,-.050),(.062,.050),(.012,.086),(-.070,.044),(-.070,-.044)]
    for x,z1,o in((x0,hh,-1),(x1,fh,1)):
        F=SX(x,1); bend(m,F,shoulder(A,B,.86,z1),Q,caps=False); [cabr(m,x,y,.90,o,q,.105,1.1) for y,q in((A,-.6),(B,1.))]; knee(m,x,B,.90,o,1.,.105)
        zp=1.34; [box(m,x-.045,x+.045,A+.04,B-.04,p,q,skip='-y,+y') for p,q in((.92,1.02),(zp,zp+.10))]; rect(m,SX(x+.012*o,o),A+.05,B-.05,1.02,zp); rect(m,SX(x-.012*o,-o),A+.05,B-.05,1.02,zp); ring(m,SX(x+.012*o,o),R(A+.13,B-.13,1.05,zp-.03),[(0,0),(.012,.020),(.034,.014),(.05,0)])
        n=splats if W<3.6 else splats+2; e=z1-.10; h=e-zp-.08; [lath(m,F,[(y,zp+.08,.044),(y,zp+.08+h*.25,.078),(y,zp+.08+h*.50,.036),(y,zp+.08+h*.75,.076),(y,e-(0 if abs(t)<.75 else .22),.052)],-.016,.016) for t in(np.arange(n)-(n-1)/2)*2/(n) for y in(c+t*(B-A-.12)/2,)]
        D=SX(x+.030*o,o); apron(m,D,[(A+.10,.70),(A+.30,.80),(A+.55,.84),(c-.30,.80),(c-.12,.74),(c,.72),(c+.12,.74),(c+.30,.80),(B-.55,.84),(B-.30,.80),(B-.10,.70)],.94,.05); sprig(m,D,c,.80,.9,.022,5,-1)
    for y in(A,B-.16): box(m,x0+.05,x1-.05,y-.030,y+.030,1.0,1.42,skip='-x,+x')
    E=FR(B); xa,xb=x0+.10+1.16,x1-.10-1.04
    for u0,u1,z1 in((x0+.10,xa,hh-.50),(xb,x1-.10,fh-.22)): P=cartouche(u0,u1,1.0,z1,.95); bend(m,E,P[::-1]+[P[-1]],FR3,caps=False); caned(m,E,P,(u0+.03,u1-.03,1.02,z1-.03),.0,(.13,.115))
    whitework(x0+.06,x1-.06,.13,W-.21,2.06,(xa+.03,xb-.03,W-.03,.40),lin,False,(x0+1.72,x1-.62),seed,tuck=1.05)
    for k in range(2): G=pil('ff_linen',x0+.80+.05*k,c-.02,2.22+k*.34,1.30,W-.62,.42,8+5*k,2*(-1)**k,(8,9),o=(0,.3*k)); k and frill(G)
for n_,w_ in(('bed_wal',3.1),('bed4_wal',4.1)): piece(n_,6.6,w_,3.45,src='Olympic C 80, Shipbuilder Fig. 103: wavy splats, side panels of cane, white cover with openwork',zc=1.7)(lambda w_=w_:bed_wal('wal',w_)); far(n_)(far_bed('wal',w_,6.44,3.4,2.8,sp='ff_white_l',ends=((.92,1.44,3.24,3.45,3.38,3,.06),(.92,1.44,2.68,2.89,2.82,3,.06)),side=lambda a,b:_cane(a+.06,a+1.20,2.92)+_cane(b-1.08,b-.06,2.64),drop=(-1.93,2.05,.40)))
def pearled(P,z,m='ff_nband'): N=offs(P,True); Q=[(x-n[0]*.004,y-n[1]*.004) for (x,y),n in zip(P,N)]; v0,v1,h=ORB['pearl']; L=.05; sweep(m,[(x,y,0.) for x,y in Q],[(0,z-.066),(.016,z-.045),(0,z-.024)],True,uvs=(lambda l:l*h/L,lambda v:v0+(v1-v0)*v),caps=False)
# ---------------- dressing table: straight front, deep drawers at the sides, carved legs; a trinket box under three glasses
def kneetab(X,W,D,Z):
    s=S[X]; m=s['w']; top(m,three(-W/2,W/2,D),Z,OG); swb('ff_nband',three(-W/2+.005,W/2-.005,D-.005),[(0,Z-.050),(.012,Z-.028),(0,Z-.006)],'pearl'); h=W/2-.10; y0=D-.10; F=FR(y0); k_=min(1.,W/3.16); lo=[(h-a*k_,z) for a,z in((0,1.62),(.10,1.66),(.20,1.60),(.45,1.62),(.74,1.60),(.80,1.70),(.84,1.86),(.94,1.98),(1.12,2.02))]+[(.12,2.02),(0,1.96)]; lo+=[(-u,z) for u,z in lo[::-1][1:]]; apron(m,F,lo,Z-.10)
    [apron(m,SX(k*h,k),[(.03,1.70),(.25,1.78),(D*.5,1.82),(D-.40,1.78),(y0,1.64)],Z-.10) for k in(-1,1)]; [ring(m,SX(k*h,k),R(.16,D-.26,1.92,Z-.18),[(0,0),(.012,.014),(.034,.012),(.046,0)]) for k in(-1,1)]; [rect(m,SX(k*(h-.80*k_),-k),.05,y0-.02,1.72,Z-.10) for k in(-1,1)]; rect(m,FR(.05),-h,h,1.72,Z-.10)
    [drawer(X,F,a,b,c,e,0.,k=False) for a,b,c,e in((h-.72*k_,h-.08,2.06,Z-.15),(h-.72*k_,h-.08,1.70,2.02),(-h+.08,-h+.72*k_,2.06,Z-.15),(-h+.08,-h+.72*k_,1.70,2.02),(-h+.84*k_,h-.84*k_,2.10,Z-.15))]
    for k in(-1,1): cabr(m,k*(h-.05),y0-.05,1.72,k*.8,1,.112); knee(m,k*(h-.05),y0-.05,1.72,k*.8,1,.112); cabr(m,k*(h-.05),.13,1.74,k,-.35,.085)
    sprig(m,F,0,2.05,.7,.012,5,-1); return m,F,h
def dt_wal(X='wal',W=3.16):
    D,Z=1.58,2.48; k_=W/3.16; m,F,h=kneetab(X,W,D,Z); zb=Z+.32; d=.50; box(m,-W/2+.16,W/2-.16,.03,d,Z,zb,skip='-z,-y'); top(m,three(-W/2+.13,W/2-.13,d+.03),zb+.035,MB); [drawer(X,FR(d),a,b,Z+.05,zb-.05,0.,k=False) for a,b in((-W/2+.22,-.50*k_),(-.50*k_+.06,.50*k_-.06),(.50*k_,W/2-.22))]; C=FR(.16); z=zb+.12
    frame3(X,C,triple(.62*k_,z,z+2.30,1.),.05,.05); bend(m,C,triple(.62*k_+.025,z,z+2.33,1.)[1:-1],[(-.02,.0),(-.02,.072),(.03,.082),(.045,.03)],caps=False); sprig(m,C,0,z+2.26,.9,.07,5,-1); box(m,-.60*k_,.60*k_,.09,.21,zb+.03,z+.02,skip='-z')
    for k in(-1,1):
        with moved(lambda V,k=k:spin(k*30,k*.66*k_,.18)(V+[k*1.08*k_,0,0])): frame3(X,FR(.18),triple(.42*k_,z+.02,z+1.98,.78),.05,.04); [box('ff_brass',-k*(.42*k_+.015)-.012,-k*(.42*k_+.015)+.012,.17,.21,q,q+.14) for q in(z+.3,z+1.3)]
        bend(m,FR(.20),volute(k*.70*k_,zb+.15,.115,.04,k,1.5,8),[(-.026,-.03),(-.026,.03),(.026,.03),(.026,-.03),(-.026,-.03)],caps=False)
piece('dt_wal',3.2,1.6,5.25,src='Olympic C 80, Shipbuilder Fig. 103',zc=2.6)(lambda:dt_wal())
far('dt_wal')(TRI['wal'](3.16))
def wt_wal(X='wal'):
    W,D,Z=3.16,1.76,2.48; m,F,h=kneetab(X,W,D,Z); ring('ff_leath',TP(Z),R(-W/2+.16,W/2-.16,.68,D-.15),[(0,.002),(.05,.002)]); rect('ff_leath',TP(Z),-W/2+.21,W/2-.21,.73,D-.20,.002,sc=(1.5,1.5)); desk_back(X,W-.2,Z,k=False); B=FR(.05); T=[(1.36,Z+.62),(1.36,Z+.72),(1.24,Z+.80),(1.02,Z+.82),(.95,Z+.90),(.55,Z+.98),(0,Z+1.0)]; brd(m,B,T+[(-u,v) for u,v in T[::-1][1:]],-.03,.0,back=False); sprig(m,B,0,Z+.76,.9,.0,5); blotter(0,1.17,Z+.004,1.2,.80); inkstand(0,.74,Z+.004); paperrack(m,.98,.70,Z+.004,.70)
piece('wt_wal',3.2,1.8,3.5,src='the dressing table of Shipbuilder Fig. 103 without its glasses',zc=1.7)(lambda:wt_wal()); far('wt_wal')(far_wt('wal',3.16,1.76,2.48,3.1))
# ---------------- washstands: panelled doors with hollow corners on short curved feet, white marble, three-arched glass
def ws1_wal(X='wal'):
    s=S[X]; m=s['w']; mb=s['marb']; W,D,Z=2.5,1.66,2.60; h=W/2-.10; d=D-.16; B=FR(0.); f=FR(d); z=foot_cab(X,-h,h,d); rect(m,f,-h,h,z,Z-.10,0.,turn=True)
    for k in(-1,1): rect(m,SX(k*h,k),0,d,z,Z-.10,0.,turn=True,off=_o()); ring(m,SX(k*h,k),ogee(.14,d-.14,z+.10,Z-.62,.12),RO); ring(m,SX(k*h,k),R(.14,d-.14,Z-.46,Z-.19),[(0,0),(.012,.014),(.032,.014),(.046,0)])
    [sdoor(X,f,a,b,z+.06,Z-.58,q) for a,b,q in((-h+.09,-.005,1),(.005,h-.09,-1))]; [drawer(X,f,a,b,Z-.52,Z-.16,0.,k=False) for a,b in((-h+.09,-.02),(.02,h-.09))]
    slabhole(mb,-W/2,W/2,.0,D-.10,Z,0,.94,.62,.41,lambda x:.055*cos(2*pi*x/W),rep=2.); splash(mb,B,-1.18,1.18,Z,.86,.50); [tap('ff_nick',x,.27,Z) for x in(-.30,.30)]; [ringholder(B,x,Z+.50,.07) for x in(-.76,.76)]; soapdish(.78,.42,Z+.002); shelf(m,-1.16,1.16,.34,Z+1.06); glass_oak(X,.92,Z+1.06)
piece('ws1_wal',2.6,1.7,5.95,src='made up in the manner of the set',zc=2.8)(lambda:ws1_wal()); far('ws1_wal')(far_ws('wal',2.5,1.62,2.60,5.8,.92))
def ws2_wal(X='wal'):
    m,mb,h,d,f,hx=ws2(X); Z=2.62; z=foot_cab(X,-h,h,d); rect(m,f,-h,h,z,Z-.52,0.,turn=True); [rect(m,SX(k*h,k),0,d,z,Z-.52,0.,turn=True) for k in(-1,1)]; [sdoor(X,f,a,b,z+.06,Z-.60,q) for a,b,q in((-h+.08,-h/2-.006,1),(-h/2+.006,-.05,-1),(.05,h/2-.006,1),(h/2+.006,h-.08,-1))]
    [ring(m,q,R(a,b,Z-.44,Z-.20),[(0,0),(.012,.014),(.032,.014),(.046,0)]) for q,a,b in((f,-h+.10,-.08),(f,.08,h-.10),(SX(h,1),.1,d-.1),(SX(-h,-1),.1,d-.1))]; [ring(m,SX(k*h,k),ogee(.12,d-.10,z+.10,Z-.64,.11),RO) for k in(-1,1)]
    B=FR(0.); splash(mb,B,-1.9,1.9,Z,.86,.50); fittings2(X,Z,hx,B); shelf(m,-1.88,1.88,.34,Z+1.06); glass_oak(X,1.5,Z+1.06,1.05)
piece('ws2_wal',4.1,1.75,5.95,src='as ws1_wal, double',zc=2.8)(lambda:ws2_wal()); far('ws2_wal')(far_ws('wal',4.,1.75,2.62,5.8,1.5,(-1.,1.)))
# ---------------- sofa of Shipbuilder Fig. 108: arms of show wood that sweep down from a small scroll at the back to a large one in front
def rail_wal(X,W,D): m=S[X]['w']; P=three(-W/2+.09,W/2-.09,D-.06,.08); sweep(m,[(x,y,0.) for x,y in P],[(-.02,.62),(.02,.63),(.03,.68),(.005,.72),(.0,.98),(.018,1.0),(.018,1.05),(0,1.07),(0,1.16)],caps=False); swb('ff_nband',P,[(.002,.755),(.002,.945)],'anth'); rect(m,BK(.08),-W/2+.1,W/2-.1,.64,1.16)
def feet_wal(X,W,D): [cabr(S[X]['w'],x,y,.66,g,q,.125,1.15) for x,g in((-W/2+.18,-.8),(W/2-.18,.8)) for y,q in((D-.15,1),(.16,-.4))]
def armo_wal(X,q,w,D):
    s=S[X]; m=s['w']; c=s['cloth']; r=s['rep']; F=SX(q*(w+.03),q); y1=D-.42; Z1=1.86; a=[(y-.0,z) for y,z in volute(.60,2.62,.045,.15,1,1.5,8,-pi*1.0)]; b=[tuple(p) for p in crom([(.60,2.77),(.78,2.52),(1.02,2.26),(1.36,2.10),(y1,Z1+.185)],3)][1:]; v=volute(y1,Z1,.185,.06,1,2.0,12)[1:]
    path=b+v; bend(m,F,[(.24,2.80),(.60,2.77)]+path,[(-.055,-.085),(.0,-.092),(.045,-.080),(.055,-.05),(.055,.05),(.045,.080),(.0,.092),(-.055,.085),(-.055,-.085)],w=(.75,.8,1.,1.05,1.05,1.,.8,.55),caps=True); [poly(m,F,[(y1+.145*cos(t)*k,Z1+.145*sin(t)) for t in np.arange(10)*pi/5],k*.045) for k in(-1,1)]; patera(m,F,y1,Z1,.055,.088,5,.02)
    e=[(.24,2.74)]+[(p[0],p[1]-.045) for p in [(.60,2.77)]+b]; P=[(.24,1.12),(y1+.02,1.12),(y1+.10,1.45),(y1+.04,Z1-.17)]+e[::-1]
    for k,dd,h in((-1,.030,.05),(1,.030,.02)): padded(c,lambda u,vv,d,k=k:F(u,vv,k*d),P[::1],r,(0,.3),dd,h,.70,(1.0,1.65)); tube('ff_gimp_gold',[F(*p,k*(dd+.012)) for p in P[2:]],.014,3,cap=False)
    loft(m,[(q*(w+.03),y1+.10,1.74,.050,.050),(q*(w+.02),y1+.08,1.45,.040,.045),(q*w,y1+.16,1.12,.060,.060)])
piece('sofa_wal',5.95,2.25,2.95,src='scroll arm of the sofa in Shipbuilder Fig. 108 (Olympic, B Deck); the rest made up',zc=1.4)(lambda:sofa2('wal',5.80,2.24,2.9,lambda a:2.74+.12*(1-abs(a)**3),SEC_W,n=10,arm=armo_wal,rail=rail_wal,feet=feet_wal,o=.1,ou=.5)); far('sofa_wal')(far_sofa2('wal',5.80,2.24,lambda a:2.74+.12*(1-abs(a)**3),.62,'roll',(-2.72,2.72),.1,.5))
piece('taboval_wal',2.4,1.6,2.45,src='round table of Shipbuilder Fig. 103, made oval',zc=1.3)(lambda:(cabtable('wal',oval(1.19,.80,24,0,.80),2.45,0,.80,ringpts(1.04,.655,.80,ANG),bow(2.02)),pearled(oval(1.19,.80,24,0,.80),2.45))); far('taboval_wal')(far_tab('wal',oval(1.19,.80,24,0,.80),2.45,.36,ringpts(.94,.56,.80,ANG)))
piece('tabround_wal',3.,3.,2.45,src='Olympic C 80, Shipbuilder Fig. 103',zc=1.3)(lambda:(cabtable('wal',oval(1.49,1.49,24,0,1.5),2.45,0,1.5,ringpts(1.34,1.34,1.5,ANG),bow(2.0)),pearled(oval(1.49,1.49,24,0,1.5),2.45),[knee('ff_walnut',x,y,2.37,x,y-1.5,.115) for x,y in ringpts(1.34,1.34,1.5,ANG)])); far('tabround_wal')(far_tab('wal',oval(1.5,1.5,24,0,1.5),2.45,.38,ringpts(1.2,1.2,1.5,ANG)))
piece('tabside_wal',1.3,1.3,2.3,src='made up in the manner of the set',zc=1.2)(lambda:tabside_cab('wal')); far('tabside_wal')(far_tab('wal',sqpts(.65,.65),2.3,.36,[(sx*.5,.65+sy*.5) for sx in(-1,1) for sy in(-1,1)]))
bunk('wal','bed_wal under the Pullman berth of Shipbuilder Fig. 109',lambda:bed_wal('wal',2.58,6.34,3.3,2.76,splats=4),far_bunk('wal',2.58,hh=3.3,fh=2.7,sp='ff_white_l',ends=((.92,1.44,3.12,3.33,3.26,3,.06),(.92,1.44,2.58,2.79,2.72,3,.06)),side=lambda a,b:_cane(a+.06,a+1.20,2.80)+_cane(b-1.08,b-.06,2.54),drop=(-1.88,2.0,.40)))
# ---------------- sitting rooms: a small settee and a glazed cabinet, plain enough for any room
SEC_W=[(-.036,-.036),(-.040,.022),(0,.044),(.040,.022),(.036,-.036)]
def rail_mah(X,W,D):
    s=S[X]; m=s['w']; P=three(-W/2+.09,W/2-.09,D-.06,.08); sweep(m,[(x,y,0.) for x,y in P],[(-.02,.94),(.014,.945),(.014,.975),(0,.985),(0,1.16)],caps=False); rect(m,BK(.08),-W/2+.1,W/2-.1,.94,1.16); s.get('line') and [ring(s['line'],q,R(a,b,1.02,1.12),[(0,.002),(.009,.002)]) for q,a,b in((FR(D-.06),-W/2+.24,W/2-.24),(SX(W/2-.09,1),.24,D-.2),(SX(-W/2+.09,-1),.24,D-.2))]
def feet_mah(X,W,D): m=S[X]['w']; [leg(X,x,D-.13,.98,1,1) for x in(-W/2+.17,0.,W/2-.17)]; [taper(m,x,.15,.98,.055,.042) for x in(-W/2+.17,W/2-.17)]
def armo_mah(X,q,w,D): m=S[X]['w']; tube(m,crom([(q*(w-.01),.31,2.20),(q*(w+.02),.75,2.18),(q*(w+.05),1.22,2.13),(q*(w+.06),D-.62,2.05),(q*(w+.05),D-.58,1.90),(q*(w+.02),D-.68,1.68),(q*w,D-.70,1.46),(q*w,D-.62,1.14)],2),[.040,.040,.040,.042,.044,.048,.054,.054,.050,.044,.040,.038,.040,.044,.052],6)
def settee(X='mah',W=4.3,D=2.16):
    s=S[X]; m=s['w']; w=W/2-.14; F=BP(.40,1.36,.12); tf=lambda a:2.70+.12*(1-abs(a)**2.4); sofa2(X,W,D,2.9,tf,SEC_W,n=10,arm=armo_mah,rail=rail_mah,feet=feet_mah)
    T=[(a*w*.62,2.93+.055*cos(a*pi/2)**.6-.045*(abs(a)>.99)) for a in np.linspace(1,-1,9)]; brd(m,F,[(u,tf(u/w)) for u in np.linspace(-w*.62,w*.62,9)]+T,-.03,.047); s.get('line') and ring(s['line'],F,[(u*.93,v+.045) for u,v in[(x,tf(x/w)) for x in np.linspace(-w*.62,w*.62,9)]]+[(u*.93,v-.04) for u,v in T],[(0,.0485),(.009,.0485)])
piece('settee_f',4.4,2.2,3.0,src='made up in the manner of the ordinary mahogany cabins (chair crests of Shipbuilder Figs. 109 and 111)',zc=1.4)(lambda:settee()); far('settee_f')(far_sofa2('mah',4.3,2.16,lambda a:2.80,.98,'open',(-1.98,0.,1.98)))
def cabinet(X='mah',W=4.,D=1.5,H=4.6,Z=2.42):
    """low cabinet: two drawers over cupboards, two glazed doors above with gathered silk behind the glass"""
    s=S[X]; m=s['w']; h=W/2-.10; d=D-.09; f=FR(d); plinth(m,-h,h,d,.28); [joined(m,SX(k*h,k),0,d,[(.28,.46),(Z-.30,Z-.10)],.16,.022,line=s.get('line'),edge=False) for k in(-1,1)]
    rect(m,f,-h-.022,h+.022,.28,Z-.10,0.); [drawer(X,f,a,b,Z-.50,Z-.16,0.) for a,b in((-h+.06,-.03),(.03,h-.06))]; doors2(X,f,-h+.06,h-.06,.34,Z-.56,.17); top(m,three(-W/2,W/2,D),Z)
    e=D-.44; g=FR(e); u=h-.02; z1=H-.28; [(rect(m,SX(k*u,k),0,e,Z,z1,0.,turn=True),ring(m,SX(k*u,k),R(.10,e-.10,Z+.14,z1-.14),[(0,0),(.012,.014),(.036,.014),(.05,0)])) for k in(-1,1)]; [rect(m,g,a,b,Z,z1,0.,turn=True) for a,b in((-u,-u+.06),(u-.06,u))]; rect(m,g,-u+.06,u-.06,Z,Z+.05); rect(m,g,-u+.06,u-.06,z1-.05,z1)
    for i,(a,b) in enumerate(((-u+.06,-.005),(.005,u-.06))):
        c,q=Z+.05,z1-.05; st=.125; [rect(m,g,x,x+st,c,q,.03,turn=True,off=_o()) for x in(a,b-st)]; [rect(m,g,a+st,b-st,p,r,.03,off=_o()) for p,r in((c,c+st),(q-st,q))]; edged(m,g,a,b,c,q,.03); ring(m,g,R(a+st,b-st,c+st,q-st),[(0,.03),(.014,.022),(.022,-.02)]); rect('pane',g,a+st,b-st,c+st,q-st,.004)
        v=(a+b)/2; lath(m,g,[(v,c+st,.011),(v,q-st,.011)],-.002,.018,back=False); [rect(m,g,a+st,b-st,t-.011,t+.011,.016) for t in(c+st+(q-c-2*st)*.33,c+st+(q-c-2*st)*.67)]
        gath('ff_satn_green',[(b-st+.04,e-.05),(a+st-.04,e-.05)],q-st+.03,c+st-.03,2.,.16,.032,sam=4); k=b-.06 if i==0 else a+.06; knob(s['met'],g,k,(c+q)/2,.03,.028); key(s['met'],g,k,(c+q)/2+.13,.03) if i==0 else 0
    cornice(m,-u,u,e,z1,.26,.09)
piece('cabinet_f',4.,1.5,4.6,src='made up in the manner of the ordinary mahogany cabins',zc=2.2)(lambda:cabinet()); far('cabinet_f')(lambda:fbox(('ff_mahog',-2.,2.,0,1.5,2.32,2.42,'-y,-z'),('ff_mahog',-1.9,1.9,0,1.41,0,2.32,'-y,-z,+z'),('ff_mahog',-1.88,1.88,0,1.06,2.42,4.4,'-y,-z,+z'),('ff_mahog',-1.97,1.97,0,1.15,4.36,4.6,'-y'),('ff_satn_green',-1.66,-.14,1.0,1.075,2.62,4.14,'-y,-x,+x,-z,+z'),('ff_satn_green',.14,1.66,1.0,1.075,2.62,4.14,'-y,-x,+x,-z,+z')))
# ================ the same in every cabin: heater, window curtains
mat('ff_cast',(.19,.125,.065),.40,.9,nrm='sf_band_n.png',ns=1.5,web=dict(k='metal',sharp=60,cut=3.)); mat('ff_rods',(.55,.50,.42),.5,web=dict(k='enamel',sharp=80,cut=3.))
@piece('heater',1.5,.5,2.05,src='electric heater of the Prometheus type, Shipbuilder 1911 Fig. 128',zc=1.1)
def _():
    m='ff_cast'; W,D,H=1.38,.44,1.98; fl=lambda v:.9541+.0449*v; c=.075; plan=lambda i:[(W/2-i,0),(W/2-i,D-i-c),(W/2-i-c,D-i),(-W/2+i+c,D-i),(-W/2+i,D-i-c),(-W/2+i,0)]
    def sw(i,prof,b): v0,v1,h=ORB[b]; L=sum(math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(prof,prof[1:])); sweep(m,[(x,y,0) for x,y in plan(i)],prof,uvs=(lambda l:l*h/L,lambda v:v0+(v1-v0)*v),caps=False)
    sw(-.02,[(0,0),(0,.15)],'flat'); sw(-.02,[(0,.15),(-.01,.165),(-.05,.215)],'laur'); sw(.03,[(0,.21),(0,H-.24)],'flat')
    F=FR(D-.03); b=W/2-.03-c+.01; z0,z1,zc=.235,H-.25,.70
    v0,v1,h=ORB['leaf']; q=[(W/2-.03+.003,D-.03-c+.003),(W/2-.03-c+.003,D-.03+.003)]; [quad(m,[(k*q[0][0],q[0][1],z0),(k*q[1][0],q[1][1],z0),(k*q[1][0],q[1][1],z1),(k*q[0][0],q[0][1],z1)],[(0,v0),(0,v1),((z1-z0)*h/.106,v1),((z1-z0)*h/.106,v0)]) for k in(-1,1)]
    rect('ff_dark',F,-b+.05,b-.05,z0+.05,z1-.05,.003); oring(F,-b,b,z0,z1,.075,'guil',.022); grid(m,[[F(*p,.0),F(*p,.022)] for p in R(-b,b,z0,z1)+[(-b,z0)]],[[(0,.96),(0,.99)]]*5); oband(F,(-b+.075,zc),(b-.075,zc),.06,'guil',.022); oband(F,(.028,zc+.06),(.028,z1-.075),.056,'guil',.022)
    n=11; Z=[zc+.10+(z1-.12-zc-.10)*i/(n-1) for i in range(n)]
    for z in Z: grid('ff_rods',[[F(x,z-.026,.004),F(x,z-.004,.017),F(x,z+.022,.006)] for x in(-b+.10,b-.10)],[[(0,0)]*3]*2)
    for i in range(5): z=z0+.11+(zc-z0-.16)*i/4; grid('ff_rods',[[F(x,z-.018,.004),F(x,z,.010),F(x,z+.018,.004)] for x in(-b+.13,b-.13)],[[(0,0)]*3]*2)
    sw(.03,[(0,H-.25),(.0,H-.225),(.03,H-.20),(.055,H-.145)],'egg'); sw(.03,[(.055,H-.145),(.075,H-.135),(.075,H-.10),(.045,H-.092)],'flat')
    A=plan(.0); B=plan(.13); B=[(x,max(y,.10)) if y>.05 else (x,.05) for x,y in B]; l=cum(A); grid('ff_gall',[[(*p,H-.095),(*q,H-.012)] for p,q in zip(A,B)],[[(v/1.1,.004),(v/1.1,.118)] for v in l]); grid('ff_dark',[[(*p,H-.105),(*q,H-.022)] for p,q in zip(A,B)],[[(0,0)]*2]*len(A)); poly(m,TP(H-.012),B,0.,uvf=lambda x,y:(x,.97))
@far('heater')
def _(): fbox(('ff_cast',-.66,.66,0,.42,0,1.96)); F=FR(.42); rect('ff_dark',F,-.52,.52,.28,1.70,.004); [rect('ff_rods',F,-.48,.48,z,z+.07,.008) for z in(.82,1.0,1.18,1.36,1.54)]
def ringson(xs,y,z,r=.05,m='ff_brass'): [tube(m,[(x+.006*(-1)**i,y+r*sin(a),z-r*.72+r*cos(a)) for a in np.linspace(0,2*pi,6)],.009,3,cap=False) for i,x in enumerate(xs)]
def crod(x0,x1,y,z,r=.024,m='ff_brass',ends=True):   # brass curtain rod with ball ends on two brackets
    tube(m,[(x0,y,z),(x1,y,z)],r,6); [ball(m,(x,y,z),(r*2.1,)*3,n=4,m=5) for x in(x0,x1)] if ends else 0; [tube(m,[(x,.0,z),(x,y,z)],r*.7,4) for x in(x0+.05,x1-.05)]
def drape(s,xo,xt,z1,zt,z0,y=.20,nf=6,sam=3,amp=.05,tie=.20,fall=.44,full=1.9,rep=1.5,m='ff_curt',lin='ff_curtl',band=True,seed=0):
    """one curtain of a pair, s its side: hung in folds from the outer edge xo to the leading edge xt, tied back at zt and falling loose below it. The hem rises towards the leading edge, because that cloth has gone the longer way round"""
    def sheet(n,H,T,dy,am):
        P=np.zeros((n+1,len(H)+len(T),3)); LT=z1-z0+.03
        for i in range(n+1):
            t=i/n; w=.5+.5*cos(2*pi*nf*t+.5*sin(5*t+seed)); arc=0.; last=None
            for j,h in enumerate(H):
                g=h**2.3; xi=xt+(xo-tie-xt)*g; a=am*(1.-.25*h)*(.55+.45*min(1,h*6)); x=xo+(xi-xo)*(t+.018*sin(2*pi*nf*t+1.)*(1-h)); yy=y+dy+a*(w-.5)*2+.055*sin(pi*h**1.6)*t+.035*h*sin(pi*t); z=z1+(zt-z1)*h+(.045*(1-(2*t-1)**2)*h**6); p=np.array((x,yy,z)); arc+=0 if last is None else np.linalg.norm((p-last)[[0,2]]); last=p; P[i,j]=p
            rest=max(.12,LT-arc)
            for j,q in enumerate(T): e=min(1.,q*1.5); x=xo-tie*t-(fall-tie)*t*e+.02*(1-t)*e; P[i,len(H)+j]=(x,y+dy+am*(1+.25*e)*(w-.5)*2+.035*(1-e)*sin(pi*t),last[2]-rest*q)
        return P
    P=sheet(nf*sam,(0,.05,.22,.42,.62,.80,.93,1.),(.16,.5,1.),0.,amp); W=abs(xo-xt)*full; U=[[(i/(nf*sam)*W/rep+.13*seed,-l/rep) for l in np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,[0,2]],axis=0),axis=1))]] for i,p in enumerate(P)]; Q=P*[s,1,1]; grid(m,Q,U,flip=s>0)
    if lin: Q=sheet(8,(0,.3,.6,.85,1.),(.4,1.),-.052,.012)*[s,1,1]; grid(lin,Q,[[(i*.2,j*.2) for j in range(7)] for i in range(9)],flip=s<0)
    if band:   # shaped band of the same cloth, corded, on a brass hook
        c=crom([(xo+.05,.03,zt+.14),(xo+.045,y+.03,zt+.10),(xo-.02,y+amp+.055,zt+.03),(xo-tie*.6,y+amp+.075,zt-.01),(xo-tie-.035,y+.03,zt+.05),(xo-tie-.01,y-amp-.03,zt+.12),(xo-.06,.05,zt+.17)],2); h=.075; q=cum(c); grid(m,[[(s*x,yy,z-h),(s*x,yy+.012,z),(s*x,yy,z+h)] for x,yy,z in c],[[(l/rep+.2,(k-1)*h/rep+.45) for k in range(3)] for l in q],flip=s>0); [grid('ff_gimp_rose',[[(s*x*1.004,yy+.004+.008*(1-abs(e)),z+k*(h-.012)+e*.014) for e in(-1,0,1)] for x,yy,z in c],[[(0,0)]*3]*len(c),flip=s>0) for k in(-1,1)]; ball('ff_brass',(s*(xo+.055),.05,zt+.15),(.035,)*3,n=4,m=6)
mat('ff_gimp_rose',(.36,.12,.11),.75,two=True,web=dict(k='cloth',sharp=80,cut=3.))
def lacec(x0,x1,z1,z0,y=.07,fold=.19,amp=.022,full=1.7,k=1.):
    """lace half curtain on a thin rod: sprigged net over a scalloped edging, gathered"""
    L=x1-x0; n=max(3,round(L/fold))*3; T=np.linspace(0,1,n+1); X=lambda t,h:(x1-L*t+.010*sin(t*37)*h,y+amp*(.5+.5*h)*sin(2*pi*n/3*t+.8*sin(9*t)),0); e=.375*k; b=.5625*k; Z=[(z0,.752,z0+e,.998)]; z=z0+e
    while z<z1-.02: q=min(z+b,z1+.05); Z.append((z,.3755,q,.3755+.373*(q-z)/b)); z=q
    for a,v0,c,v1 in Z: hz=lambda v:(z1-v)/(z1-z0); G=[[np.add(X(t,hz(a)),(0,0,a)),np.add(X(t,hz(c)),(0,0,c))] for t in T]; U=[[(t*L*full/1.5/k,v0),(t*L*full/1.5/k,v1)] for t in T]; grid('ff_lace',G,U)
    tube('ff_brass',[(x0-.03,y,z1),(x1+.03,y,z1)],.011,4); [ball('ff_brass',(x,y,z1),(.022,)*3,n=3,m=5) for x in(x0-.03,x1+.03)]
def far_curt(w,h,xo,tie=.24,lace=True,z0=-.12):
    def f():
        for s in(-1,1): z1=h+.10; Q=[[(s*xo,.2,z1),(s*.02,.2,z1)],[(s*xo,.24,h*.62),(s*.22,.24,h*.62)],[(s*xo,.24,h*.27),(s*(xo-tie),.24,h*.27)],[(s*xo,.22,z0),(s*(xo-tie*1.7),.22,z0+.2)]]; grid('ff_curt',Q,[[(.0,-i*.5),(.8,-i*.5)] for i in range(4)],flip=s<0)
        rect('ff_brass',FR(.20),-xo-.1,xo+.1,h+.125,h+.17)
        if lace: quad('ff_lace',[(w/2,.07,.0),(-w/2,.07,.0),(-w/2,.07,h*.5),(w/2,.07,h*.5)],[(0,.38),(1,.38),(1,.74),(0,.74)])
    return f
def window(w,h,nf=6,tie=.24,z0=-.12):
    xo=w/2+.16; zr=h+.15; crod(-xo-.10,xo+.10,.20,zr); [drape(s,xo,.0,zr-.085,h*.27,z0,nf=nf,seed=k,tie=tie) for k,s in enumerate((1,-1))]; [ringson([s*(.05+(xo-.08)*i/3) for i in range(4)],.20,zr+.012) for s in(-1,1)]; lacec(-w/2-.03,w/2+.03,h*.53,.02)
for n_,w_,h_,t_ in(('curt_win',1.75,2.92,'B Deck windows, 1.75 by 2.92 ft'),('curt_wina',1.83,3.58,'A Deck windows, 1.83 by 3.58 ft')): piece(n_,w_+.6,.35,h_+.3,body=(),src='curtain tied back low as in Shipbuilder Fig. 107, cloth as the bed valances; lace half curtain; for '+t_,zc=1.4)(lambda w_=w_,h_=h_:window(w_,h_)); far(n_)(far_curt(w_,h_,w_/2+.16))
def portc(w,h,z0,round_=False):   # short pair for a sidelight, drawn aside and hanging straight, lace across the lower half
    xo=w/2+.20; zr=h+.13; crod(-xo-.08,xo+.08,.17,zr,.020)
    for k,s in enumerate((1,-1)):
        P=[(s*.30,.17),(s*xo,.17)][::-1 if s>0 else 1]; P=P if s>0 else [(-.30,.17),(-xo,.17)]; gath('ff_curt',P,zr-.075,z0,1.5,.135,.075,rows=2,full=1.9,o=.37*k,sam=3); gath('ff_curtl',[(a,b-.03) for a,b in P][::-1],zr-.08,z0+.03,1.5,.30,.010,sam=2); ringson([s*(.33+(xo-.36)*i/3) for i in range(4)],.17,zr+.01,.042)
    lacec(-w/2-.02,w/2+.02,h*.52,.02,.06,.14,.018)
def far_port(w,h,z0): return lambda:([quad('ff_curt',[(b,.2,z0),(a,.2,z0),(a,.2,h+.06),(b,.2,h+.06)],[(0,0),(.5,0),(.5,1.3),(0,1.3)]) for a,b in((.30,w/2+.2),(-w/2-.2,-.30))],rect('ff_brass',FR(.17),-w/2-.28,w/2+.28,h+.11,h+.15),quad('ff_lace',[(w/2,.06,.0),(-w/2,.06,.0),(-w/2,.06,h*.5),(w/2,.06,h*.5)],[(0,.38),(1,.38),(1,.74),(0,.74)]))
piece('curt_port',2.1,.3,2.1,body=(),src='for the oblong sidelights of C Deck, 1.42 by 1.83 ft; form made up, cloth as the bed valances',zc=.9)(lambda:portc(1.42,1.83,-.16)); far('curt_port')(far_port(1.42,1.83,-.16))
piece('curt_portr',1.9,.3,1.6,body=(),src='for the round sidelights of D and E Decks, 1.2 ft across; form made up, cloth as the bed valances',zc=.6)(lambda:portc(1.2,1.2,-.22)); far('curt_portr')(far_port(1.2,1.2,-.22))
# ================ narrow pieces: the plan of D Deck of December 1911 shows wardrobes 1.5 ft wide standing in pairs, small chests and a small dressing table. One door: placed mirrored it opens the other way
for X_,t_ in(('mah','the wardrobe, chest and dressing table of the plain mahogany cabins'),('oak','the pieces of the oak set'),('wht','the pieces of the white set'),('sat','the pieces of the satinwood set'),('wal','the pieces of the walnut set')):
    r_='width after the plan of D Deck, December 1911; form: '+t_+', made narrower'; z_=dict(oak=.62,wal=.62).get(X_,.46); zt=dict(mah=(2.55,.86,2.65,6.17),oak=(2.48,.56,2.9,5.35),wht=(2.48,.50,2.8,5.1),sat=(2.48,1.18,2.5,4.7),wal=(2.48,.49,2.8,5.15))[X_]
    piece('ward15_'+X_,1.5,1.9,6.6,src=r_,zc=3.3)(lambda X_=X_:ward(X_,1.5,1.9,6.6)); far('ward15_'+X_)(far_ward(X_,1.5,1.9,6.6))
    for w_ in(2.2,1.7): n_=f'drawers{int(w_*10+.5)}_'+X_; piece(n_,w_,1.6,3.2,src=r_,zc=1.6)(lambda X_=X_,w_=w_:chest(X_,w_)); far(n_)(far_chest(X_,w_,1.6,3.2,z_))
    piece('dt26_'+X_,2.6,1.6,LIB['dt_'+X_]['h'],src=r_,zc=2.8)(lambda X_=X_:dict(mah=dt_mah,oak=lambda W:dt_oak('oak',W),wht=lambda W:dt_wht('wht',True,W),sat=lambda W:dt_sat('sat',W),wal=lambda W:dt_wal('wal',W))[X_](2.5)); far('dt26_'+X_)(far_kd(X_,2.5,*dict(wht=(.57,.44,(.50,2.80,5.2)),sat=(.47,0.,(.86,2.60,4.75)))[X_]) if X_ in('wht','sat') else TRI[X_](2.5) if X_ in TRI else lambda:(far_dt('mah',2.5,1.56,2.55,.86,2.6,6.17)(),fbox(*[('ff_mahog',*sorted((k*.70,k*1.19)),.1,1.,3.1,3.55) for k in(-1,1)])))
# ================ single pieces for every kind of cabin
def fire_f():   # white mantelpiece, slips of broken marble, brass register grate with an electric fire, fender, arched bracket clock: B-51 on Titanic
    m='ff_white'; b='ff_wband'; H=4.02; F=FR(.62); G=FR(.70)
    P=lambda i,d:three(-2.5+i,2.5-i,d); sweep(m,[(x,y,0.) for x,y in P(.30,.72)],[(0,H-.20),(.03,H-.17),(.05,H-.12),(.17,H-.09),(.21,H-.05),(.21,H),(.19,H+.02)]); poly(m,TP(H+.02),[(2.39,0),(2.39,.91),(-2.39,.91),(-2.39,0)],0.); swb(b,P(.30,.72),[(.004,H-.29),(.016,H-.205)],'dent')
    rect(m,FR(.72),-2.2,2.2,H-.30,H-.20); [rect(m,SX(k*2.2,k),0,.72,H-1.02,H-.20) for k in(-1,1)]; rect(m,F,-2.2,2.2,H-1.02,H-.30); 
    for a,e in((-2.2,-1.66),(-.58,.58),(1.66,2.2)): box(m,a,e,.60,.70,H-1.0,H-.29,skip='-y,+z'); ring(m,G,R(a+.05,e-.05,H-.93,H-.36),[(0,0),(.010,.014),(.030,0)])
    for a in(-.50,.02): oband(G,(a,H-.90),(a+.48,H-.90),.50,'anth',.004,b)
    [patera(m,G,k*1.93,H-.65,.15,.004,8,.03) for k in(-1,1)]
    for a,e in((-1.60,-.64),(.64,1.60)):   # flutes
        n=11; w=(e-a)/n; g=[]
        for i in range(n): u=a+w*i; g+=[(u+w*.10,.0),(u+w*.32,-.035),(u+w*.68,-.035),(u+w*.90,.0)]
        rect(m,F,a,e,H-.98,H-.86,.012); rect(m,F,a,e,H-.42,H-.30,.012); grid(m,[[F(u,z,d+.012) for z in(H-.86,H-.42)] for u,d in [(a,0)]+g+[(e,0)]],[[(0,0),(0,.1)]]*(4*n+2))
    sweep(m,[(x,y,0.) for x,y in P(.30,.72)],[(0,H-1.10),(.03,H-1.07),(.03,H-1.03),(0,H-1.0)],caps=False); rect(m,TP(H-1.0),-2.2,2.2,.60,.72)
    for k in(-1,1):   # jambs with a drop of leaves under a small bracket
        a,e=sorted((k*1.66,k*2.2)); box(m,a,e,.0,.62,0,H-1.08,skip='-y,-z,+z'); box(m,a-.03,e+.03,.0,.66,0,.36,skip='-y,-z'); f=FR(.62); oband(f,(k*1.93+.10,H-2.14),(k*1.93+.10,H-1.50),.20,'laur',.008,b); loft(m,[(k*1.93,.70,H-1.10,.19,.09),(k*1.93,.66,H-1.32,.17,.05),(k*1.93,.63,H-1.50,.12,.02)]); ring(m,f,R(a+.07,e-.07,.46,H-2.22),[(0,0),(.012,.014),(.034,0)])
    w=1.66; z1=H-1.08; o=[(-w,0),(-w,z1),(w,z1),(w,0)]; bend(m,FR(.50),o,[(0,.12),(-.05,.13),(-.08,.09),(-.16,.08),(-.18,.0)],caps=False); zt=z1-.17; hw=w-.17
    for a,e in((-hw-.06,-.80),(.80,hw+.06)): rect('ff_marb',FR(.50),a,e,0,zt+.06,sc=(1.6,1.6))
    rect('ff_marb',FR(.50),-.80,.80,zt-.16,zt+.06,sc=(1.6,1.6)); st='ff_grate'; g=FR(.52); gz=zt-.10; ring(st,g,R(-.86,.86,.0,gz),[(0,0),(.01,.05),(.05,.06),(.09,.03),(.11,.02)]); oring(g,-.80,.80,.0,gz-.05,.045,'pearl',.062,'ff_gband2')
    A_=[(-.75,gz-1.02)]+[(.52*cos(t),gz-1.02+.40*sin(t)) for t in np.linspace(pi,0,9)]+[(.75,gz-1.02)]; [quad(st,[g(*p,.02),g(*q,.02),g(q[0],gz-.11,.02),g(p[0],gz-.11,.02)],[(0,0)]*4) for p,q in zip(A_,A_[1:]) if q[0]-p[0]>1e-6]; bend(st,g,[(.52*cos(t),gz-1.02+.40*sin(t)) for t in np.linspace(pi,0,9)],[(-.03,.02),(0,.05),(.03,.02)],caps=False); oband(g,(-.60,gz-.50),(.60,gz-.50),.30,'anth',.024,'ff_gband2'); patera(st,g,0,gz-.34,.10,.03,8,.03)
    [rect(st,g,*sorted((k*.52,k*.75)),.0,gz-1.02,.02) for k in(-1,1)]
    for q in((SX(-.52,1),0.),(SX(.52,-1),0.)): poly('ff_dark',q[0],[(.10,.0),(.54,.0),(.54,gz-.62),(.10,gz-.62)],0.)
    rect('ff_dark',FR(.10),-.52,.52,0,gz-.6); rect('ff_dark',TP(.015),-.84,.84,.10,.60); rect('ff_dark',TP(.62),-.52,.52,.10,.62); [box('ff_iron',x-.018,x+.018,.105,.14,.62,gz-.72,skip='-y,-z,+z') for x in np.linspace(-.42,.42,6)]
    B=lambda y,z:[(x,y+.10*(1-(x/.66)**2),z) for x in np.linspace(-.66,.66,7)]; [tube(st,B(.60,z),.022,4) for z in(.72,.86,1.0,1.14)]; [lathe(st,[(.030,0),(.030,.62),(.05,.68),(.02,.76),(.034,.82),(0,.88)],(k*.68,.61,.50),6) for k in(-1,1)]
    r=np.random.default_rng(5); C_=[(-.44+.88*(i+.5)/7+.03*r.standard_normal(),.44+.05*r.random(),.70+.05*r.random(),.10) for i in range(7)]+[(-.40+.80*(i+.5)/6+.03*r.standard_normal(),.38+.06*r.random(),.83+.05*r.random(),.095) for i in range(6)]+[(-.30+.60*(i+.5)/4,.34+.05*r.random(),.96+.05*r.random(),.085) for i in range(4)]+[(-.36+.72*(i+.5)/8,.47,.76+.10*r.random(),.045) for i in range(8)]
    for i,(x,y,z,k) in enumerate(C_):
        j=1+.45*(r.random((6,3))-.5); w=r.random()*6.3; c_,s_=cos(w),sin(w); V=np.array([(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),(.2,.1,.85),(0,-.1,-.8)])*j*k; add('ff_fire' if i>16 else 'ff_coal',[(x+c_*a_-s_*b_,y+s_*a_+c_*b_,z+d_) for a_,b_,d_ in V],[(0,1,4),(1,2,4),(2,3,4),(3,0,4),(1,0,5),(2,1,5),(3,2,5),(0,3,5)],[[(0,0)]*3]*8)
    rect('ff_fire',FR(.36),-.40,.40,.68,.86)
    f=FR(.66); L=[(-.70,.62),(-.70,.20),(-.60,.10),(-.52,.16),(-.40,.28),(.40,.28),(.52,.16),(.60,.10),(.70,.20),(.70,.62)]; brd(st,f,L,-.02,.012,back=False); oband(f,(-.60,.40),(.60,.40),.14,'guil',.014,'ff_gband2')
    sweep('ff_brass',[(2.02,.70,0),(2.02,1.26,0),(-2.02,1.26,0),(-2.02,.70,0)],[(-.02,0),(.0,0),(.0,.05),(-.012,.07),(-.012,.24),(.015,.27),(.0,.30),(-.03,.30)][::1]); rect('ff_marb',TP(.02),-1.98,1.98,.49,1.24,sc=(1.6,1.6))
    c=FR(.62); z=H+.02; box('ff_mahog',-.34,.34,.40,.66,z,z+.06,skip='-z'); A=[(-.29,z+.06),(.29,z+.06),(.29,z+.44)]+[(.27*cos(t),z+.46+.25*sin(t)) for t in np.linspace(.15,pi-.15,8)]+[(-.29,z+.44)]; brd('ff_mahog',c,A,-.20,0.); ring('ff_brass',c,[(.19*cos(t),z+.44+.19*sin(t)) for t in np.arange(14)*2*pi/14],[(0,.0),(.010,.022),(.024,.010)]); n=14; poly('ff_dial',c,[(.172*cos(t),z+.44+.172*sin(t)) for t in np.arange(n)*2*pi/n],.008,uvf=lambda u,v:(u/.38+.5,(v-z-.44)/.38+.5)); [box('ff_brass',x-.03,x+.03,.42,.64,z,z+.012) for x in(-.27,.27)]
mat('ff_grate',(.44,.27,.075),.30,1.,web=dict(k='metal',sharp=60,cut=3.)); mat('ff_fire',(1,.30,.06),.9,emit=1.6,web=dict(fire=1)); mat('ff_gband2',(.44,.27,.075),.34,1.,nrm='sf_band_n.png',ns=1.3,web=dict(k='metal',sharp=60,cut=3.)); mat('ff_coal',(.022,.021,.021),.55,web=dict(k='stone',sharp=20,cut=3.)); mat('ff_dial',tex='r_clock.jpg',rough=.35,bakecol=(.80,.76,.66),web=dict(k='paint',cut=3.))
piece('fire_f',5.0,1.3,4.8,light=[(0,.95,1.15,16,(1,.42,.14),.30)],body=[(-2.5,2.5,0,.95,0,4.1),(-2.05,2.05,0,1.3,0,.4)],src='sitting room B-51 on Titanic (photograph on Wikimedia Commons)',zc=2.2)(fire_f)
far('fire_f')(lambda:fbox(('ff_white',-2.4,2.4,0,.90,3.9,4.04,'-y'),('ff_white',-2.2,2.2,0,.68,2.94,3.9,'-y,-z,+z'),('ff_white',-2.2,-1.5,0,.62,0,2.94,'-y,-z,+z'),('ff_white',1.5,2.2,0,.62,0,2.94,'-y,-z,+z'),('ff_marb',-1.5,1.5,0,.5,0,2.94,'-y,-z,+z,-x,+x'),('ff_grate',-.86,.86,.5,.56,0,2.7,'-y,-z'),('ff_dark',-.52,.52,.56,.57,.62,2.2,'-y,-z,+z,-x,+x'),('ff_brass',-2.02,2.02,1.2,1.26,0,.3,'-z'),('ff_mahog',-.3,.3,.42,.62,4.04,4.75,'-z')))
# ---------------- brass bedstead by Hoskins & Sewell: square posts with urns, a frieze of crossed bars with oval bosses, rods, mahogany side boards (Shipbuilder Fig. 111, C 15 and similar)
def bed_brass(m='ff_brass',W=3.1,L=6.5,hh=3.85,fh=3.05,down='teal',seed=9,g='ff_brass'):
    x0,x1=-L/2+.09,L/2-.09; A,B=.09,W-.09; n=3 if W<3.6 else 4; h=.40
    for x,z1 in((x0,hh),(x1,fh)):
        for y in(A,B): loft(m,[(x,y,z1+.05,.055,.055),(x,y,.34,.055,.055)]); turned(g,x,y,[(.030,0),(.050,.05),(.034,.12),(.056,.20),(.044,.34)],7); box(g,x-.068,x+.068,y-.068,y+.068,z1+.05,z1+.085,skip='-z'); turned(g,x,y,[(.050,z1+.085),(.022,z1+.12),(.028,z1+.15),(.062,z1+.24),(.040,z1+.30),(.024,z1+.33),(0,z1+.38)],7); [box(g,x-.063,x+.063,y-.063,y+.063,q,q+.05,skip='-z,+z') for q in(z1-h-.10,)]
        for q in(z1,z1-h): box(m,x-.024,x+.024,A+.05,B-.05,q-.024,q+.024,skip='-y,+y')
        box(m,x-.020,x+.020,A+.05,B-.05,1.02,1.09,skip='-y,+y'); w=(B-A-.11)/n
        for i in range(n):
            a=A+.055+w*i; c=a+w/2; zc=z1-h/2
            if i: box(m,x-.016,x+.016,a-.016,a+.016,z1-h+.02,z1-.02,skip='-z,+z')
            for k in(-1,1): F=SX(x,k); [poly(m,F,[(a+.02,zc-j*(h/2-.02)-.018),(a+w-.02,zc+j*(h/2-.02)-.018),(a+w-.02,zc+j*(h/2-.02)+.018),(a+.02,zc-j*(h/2-.02)+.018)],.010) for j in(-1,1)]; K=[(c+.125*cos(t),zc+.075*sin(t)) for t in np.arange(10)*pi/5]; add(g,[F(c,zc,.040)]+[F(*p,.012) for p in K],[(0,1+i_,1+(i_+1)%10) for i_ in range(10)],[[(0,0)]*3]*10)
        r=2*n+1; [tube(m,[(x,y,1.08),(x,y,z1-h-.02)],.018,5,cap=False) for y in np.linspace(A+.055+w/4,B-.055-w/4,r)]
    E=FR(B); wd='ff_mahog'; S_=[(x0+.06,1.0),(x1-.06,1.0),(x1-.06,1.46),(x0+2.0,1.46),(x0+1.55,1.60),(x0+1.15,1.92),(x0+.85,2.02),(x0+.06,2.06)]; brd(wd,E,S_,-.035,.035); ring('ff_line',E,[(x0+.20,1.10),(x1-.20,1.10),(x1-.20,1.36),(x0+1.96,1.36),(x0+1.46,1.52),(x0+1.08,1.82),(x0+.80,1.91),(x0+.20,1.94)],[(0,.0365),(.011,.0365)]); box(wd,x0+.06,x1-.06,A-.03,A+.03,1.0,1.46,skip='-x,+x')
    bedding(x0+.05,x1-.05,W,2.08,1.36,1.5,seed=seed,down=down); gath('ff_cret',[(x1-.08,B-.05),(x0+.08,B-.05)],1.04,.10,1.5,.30,.085,o=.1); gath('ff_cret',[(x0+.08,A+.05),(x1-.08,A+.05)],1.04,.10,1.5,.60,.05,sam=2)
for n_,w_,m_,d_ in(('bed_brass',3.1,'ff_brass','teal'),('bed4_brass',4.1,'ff_brass','navy'),('bed_brassw',3.1,'ff_white','rose')): piece(n_,6.6,w_,4.25,src='Shipbuilder 1911 Fig. 111, C 15 and similar on Olympic; makers named on p. 100'+('; white enamel with bright parts, as reported for A-1 and A-2' if m_=='ff_white' else ''),zc=1.9)(lambda w_=w_,m_=m_,d_=d_:bed_brass(m_,w_,down=d_)); far(n_)(far_bed('mah',w_,6.56,w=m_,quil='ff_down_'+d_,ends=open_br(3.85,3.05),side=side_br,band=True))
# ---------------- what hangs on the walls
@piece('mirror_f',1.7,.1,6.2,body=(),src='made up from the dressing glasses of Shipbuilder Figs. 107 to 111',zc=4.8)
def _(): F=FR(.0); m='ff_mahog'; P=oct_(-.80,.80,3.62,6.12,.22); brd(m,F,P,0.,.06,back=False,turn=True); ring('ff_line',F,oct_(-.755,.755,3.665,6.075,.20),[(0,.0615),(.010,.0615)]); glassy(m,F,oct_(-.68,.68,3.74,6.0,.17),.06)
far('mirror_f')(lambda:(fbox(('ff_mahog',-.8,.8,0,.06,3.62,6.12,'-y')),rect('ff_mirror',FR(.065),-.62,.62,3.8,5.94)))
def basket(x,z,y=.02):
    A=lambda k,h,dy:[(x+.60*k*cos(t),y+.03+dy+.42*k*max(0.,sin(t)) if sin(t)>1e-6 else y+.0,z+h) for t in np.linspace(0,pi,11)]; R_=[A(1.,.50,.0),A(.96,.30,.0),A(.78,.10,.0),A(.44,.0,.0)]; G=[[r[i] for r in R_] for i in range(11)]; grid('ff_cane',G,[[(i*.105*1.2,.1255+.249*q) for q in(1.,.62,.24,.0)] for i in range(11)]); tube('ff_wick',A(1.02,.50,.0),.028,5); tube('ff_wick',[(x-.61,y+.02,z+.50),(x+.61,y+.02,z+.50)],.024,4); Q=[(-.26,0),(.26,0),(.46,.10),(.575,.30),(.60,.50),(-.60,.50),(-.575,.30),(-.46,.10)]; poly('ff_cane',FR(y),[(x+u,z+v) for u,v in Q],0.,uvf=lambda u,v:((u-x)*.75,.1255+(v-z)*.498)); tube('ff_wick',A(.46,.0,.0),.018,3); tube('ff_brass',[(x-.02,y,z+.74),(x+.02,y+.03,z+.70)],.014,3); [tube('ff_wick',[(x,y+.02,z+.71),(x+k*.55,y+.02,z+.50)],.008,3,cap=False) for k in(-1,1)]
mat('ff_wick',(.24,.135,.055),.6,web=dict(k='wood',cut=3.))
piece('tidy',1.3,.5,4.7,body=(),src='oval basket on the wall by the bed, Shipbuilder Figs. 108 and 110',zc=4.2)(lambda:basket(0.,3.95)); far('tidy')(lambda:fbox(('ff_wick',-.5,.5,.02,.38,4.0,4.45,'-y')))
def rack(x0,x1,z,d=.92):   # hat rack over the bed: a shelf of brass lattice in a wooden frame, low lattice front, brackets
    m='ff_mahog'; w=.075; box(m,x0,x1,.0,.05,z+.02,z+.62,skip='-y'); box(m,x0,x1,d-.06,d,z,z+.07); box(m,x0,x1,d-.05,d,z+.32,z+.38); xs=np.linspace(x0+w/2,x1-w/2,3); [box(m,x-w/2,x+w/2,d-.05,d,z+.07,z+.32,skip='-z,+z') for x in xs]; [box(m,x-w/2,x+w/2,.05,d-.06,z,z+.06,skip='-y,+y') for x in xs]
    q=lambda a,b,F,v0,v1:quad('ff_mesh',[F(a,v0),F(b,v0),F(b,v1),F(a,v1)],[(a/1.33,.127),(b/1.33,.127),(b/1.33,.127+(v1-v0)*.747),(a/1.33,.127+(v1-v0)*.747)]); [q(p,r,lambda u,v:(u,d-.025,z+.07+v),0,.25) for p,r in zip(xs,xs[1:])]
    n=3; [quad('ff_mesh',[(p,.05+(d-.11)*i/n,z+.035),(r,.05+(d-.11)*i/n,z+.035),(r,.05+(d-.11)*(i+1)/n,z+.035),(p,.05+(d-.11)*(i+1)/n,z+.035)],[(p/1.33,.127),(r/1.33,.127),(r/1.33,.127+(d-.11)/n*.747),(p/1.33,.127+(d-.11)/n*.747)]) for p,r in zip(xs,xs[1:]) for i in range(n)]
    for k,x in((-1,x0),(1,x1)): brd(m,SX(x,k),[(.05,z+.02),(d,z+.02),(d,z+.38),(d-.12,z+.42),(.30,z+.60),(.05,z+.66)],-.045,.0); 
    for x in xs: brd(m,SX(x,1),[(.0,z-.42),(.05,z-.42),(.09,z-.30),(.20,z-.22),(.38,z-.17),(.55,z-.10),(.62,z),(.0,z)],-.035,.035)
mat('ff_mesh',tex='ff_open.png',rough=.3,metal=1.,alpha=True,two=True,bakecol=(.60,.44,.18),web=dict(k='metal',cut=3.,tint=(.92,.66,.29)))
piece('rack_f',4.3,.95,6.2,body=(),src='hat rack over the bed, Shipbuilder Figs. 107, 108 and 110',zc=5.4)(lambda:rack(-2.15,2.15,5.45)); far('rack_f')(lambda:fbox(('ff_mahog',-2.15,2.15,0,.92,5.45,5.52),('ff_mahog',-2.15,2.15,.87,.92,5.52,5.83,'-z'),('ff_mahog',-2.15,2.15,0,.05,5.5,6.1,'-y,-z')))
def blamp(x,z,y=.0):   # gimbal lamp by the bed: plate, arm, swinging lamp under a pleated silk shade with a fringe; the cord hangs in a loop
    k='ff_nick'; lathe_=lambda c,P,n:grid(k,[[(c[0]+r*cos(t),c[1]+h,c[2]+r*sin(t)) for r,h in P] for t in np.linspace(0,2*pi,n+1)],[[(0,0)]*len(P)]*(n+1)); lathe_((x,y,z),[(.10,0),(.10,.02),(.05,.045),(0,.05)],9); tube(k,crom([(x,y+.04,z),(x,y+.20,z-.05),(x,y+.36,z+.02),(x,y+.40,z+.14)],3),.014,5); cy=y+.40; tube(k,[(x+.10*cos(t),cy,z+.24+.10*sin(t)) for t in np.linspace(0,2*pi,11)],.010,4,cap=False); lathe(k,[(0,-.02),(.040,0),(.052,.06),(.030,.12),(.018,.16),(.018,.30)],(x,cy,z+.14),7); lathe('ff_china',[(.030,0),(.036,.05),(.020,.12),(0,.14)],(x,cy,z+.44),6)
    n=26; S_=[(.055,.66),(.16,.60),(.235,.50),(.27,.40)]; G=[[(x+r*(1.+.05*(-1)**i*(r>.06))*cos(t),cy+r*(1.+.05*(-1)**i*(r>.06))*sin(t),z+h) for r,h in S_] for i,t in enumerate(np.linspace(0,2*pi,n+1))]; grid('ff_shader',G,[[(0,0)]*4]*(n+1)); L=2*pi*.27; grid('ff_fringe',[[(x+r*cos(t),cy+r*sin(t),z+h) for r,h in((.272,.405),(.278,.27))] for t in np.linspace(0,2*pi,n//2+1)],[[(j/(n//2)*L/.55,v) for v in(1.,0.)] for j in range(n//2+1)]); tube('ff_cord',crom([(x+.05,y+.03,z-.03),(x+.10,y+.06,z-.45),(x+.02,y+.05,z-.80),(x-.10,y+.04,z-.55),(x-.12,y+.02,z-.30)],3),.010,3)
mat('ff_shader',(.46,.17,.13),.7,two=True,web=dict(k='cloth',sharp=20,cut=2.)); mat('ff_fringe',tex='lb_fringe.png',rough=.9,alpha=True,two=True,bakecol=(.45,.45,.35),web=dict(k='cloth',cut=2.)); mat('ff_cord',(.05,.045,.04),.7,web=dict(k='cloth',cut=4.))
piece('lamp_bed',.6,.75,5.2,body=(),src='swinging bedside lamp with a fringed shade, Shipbuilder Figs. 107, 108 and 110; shown unlit',zc=4.6)(lambda:blamp(0.,4.45)); far('lamp_bed')(lambda:fbox(('ff_shader',-.22,.22,.18,.62,4.80,5.1)))
def notices(x,z): [(box('ff_mahog',x-.20,x+.20,.0,.03,q,q+h,skip='-y'),rect('ff_paper',FR(.031),x-.165,x+.165,q+.035,q+h-.035),[rect('ff_dark',FR(.0315),x-.12+(i%3)*.012,x+.12-(i%2)*.03,q+h-.09-.030*i,q+h-.080-.030*i) for i in range(int((h-.13)/.03))]) for q,h in((z,.38),(z+.46,.46))]
piece('notices_f',.45,.05,5.5,body=(),src='two framed notices on the cabin wall, Shipbuilder Figs. 107 and 108; the text is not legible there and is only ruled here',zc=5.)(lambda:notices(0.,4.55))
piece('overbed_f',6.6,.95,6.2,body=(),src='hat rack, basket and lamp over a bed, as placed in Shipbuilder Figs. 108 and 110; same middle and wall as the bed, its head at -x',zc=5.)(lambda:(rack(-2.35,1.95,5.45),basket(.35,3.95),blamp(-3.0,4.15))); far('overbed_f')(lambda:fbox(('ff_mahog',-2.35,1.95,0,.92,5.45,5.52),('ff_mahog',-2.35,1.95,.87,.92,5.52,5.83,'-z'),('ff_wick',-.15,.85,.02,.38,4.0,4.45,'-y'),('ff_shader',-3.22,-2.78,.18,.62,4.50,4.8)))
@piece('fan_f',1.3,1.3,0.,body=(),src='electric fan under the ceiling, Shipbuilder Fig. 107; hang it with its origin on the ceiling',zc=-.7)
def _():
    k='ff_iron'; lathe(k,[(.14,0),(.14,-.05),(.07,-.09),(.06,-.16),(.15,-.20),(.18,-.34),(.17,-.52),(.10,-.60),(.05,-.64),(0,-.64)],(0,0,0),10)
    with moved(lean(18.,0.,-.5)):
        for i in range(4):
            a=i*pi/2+.3; c,s_=cos(a),sin(a); grid('ff_brass',[[(c*r-s_*w,s_*r+c*w,-.74+w*.45) for w in(-b,0,b)] for r,b in((.06,.04),(.20,.12),(.38,.14),(.48,.08))],[[(0,0)]*3]*4)
        ring_=lambda r,z,n=20:tube(k,[(r*cos(t),r*sin(t),z) for t in np.linspace(0,2*pi,n+1)],.010,3,cap=False); ring_(.54,-.64); ring_(.57,-.76); ring_(.52,-.88); ring_(.16,-.95,10); lathe('ff_brass',[(.05,-.66),(.06,-.72),(.05,-.80),(0,-.82)],(0,0,0),8)
        for t in np.arange(8)*pi/4: tube(k,[(.14*cos(t),.14*sin(t),-.56),(.54*cos(t+.1),.54*sin(t+.1),-.64),(.57*cos(t+.15),.57*sin(t+.15),-.76),(.52*cos(t+.2),.52*sin(t+.2),-.88),(.16*cos(t+.4),.16*sin(t+.4),-.95)],.008,3,cap=False)
far('fan_f')(lambda:(lathe('ff_iron',[(.14,0),(.16,-.3),(.10,-.6),(0,-.64)],(0,0,0),6),lathe('ff_iron',[(.55,-.74),(.55,-.80)],(0,0,0),8)))
@piece('hall_stand',3.4,1.1,6.9,src='made up: hat and umbrella stand for the cloak rooms; no photograph found',zc=3.4)
def _():
    m='ff_mahog'; F=FR(.10); W=1.62; [box(m,*sorted((k*W,k*(W-.14))),.0,.10,.0,6.55,skip='-y,-z') for k in(-1,1)]; [box(m,-W+.14,W-.14,.02,.09,a,b,skip='-y,-x,+x') for a,b in((.20,.62),(2.42,2.62),(6.28,6.57))]; T=[(W+.06,6.55),(W+.06,6.64),(W*.8,6.70),(W*.45,6.76),(0,6.86)]; brd(m,F,[(-W-.06,6.55)]+[p for p in T]+[(-u,v) for u,v in T[::-1][1:-1]],-.10,.05,back=False); rect(m,FR(.03),-W+.14,W-.14,.62,2.42,turn=True); rect(m,FR(.03),-W+.14,W-.14,2.62,6.28,turn=True)
    ring(m,FR(.03),R(-W+.20,W-.20,.68,2.36),[(0,0),(.012,.020),(.034,.012),(.05,0)]); mirr_=oct_(-.62,.62,3.35,5.95,.18); glassy(m,FR(.03),mirr_,.0,((0,0),(.012,.045),(.045,.045),(.06,.006)))
    for k in(-1,1):
        for z in(5.75,4.95,4.15): y=.03; x=k*1.08; poly('ff_brass',FR(y),[(x+.045*cos(t),z+.11*sin(t)) for t in np.arange(10)*pi/5],.014); [tube('ff_brass',crom([(x,y+.01,z+a),(x+k*.02,y+.20,z+a-.03),(x+k*.03,y+.34,z+a+b)],3),[.016,.015,.014,.013,.013,.015,.022],5) for a,b in((.05,.14),(-.05,.05))]
    d=.95; box(m,-W,W,.10,d,2.44,2.54); sweep(m,[(x,y,2.54) for x,y in three(-W,W,d)],[(0,-.10),(.03,-.07),(.03,-.02),(0,0)]); drawer('mah',FR(d-.14),-.60,.60,2.16,2.42,0.,k=False); box(m,-.62,.62,.10,d-.14,2.14,2.44,skip='-y,+z')
    [taper(m,k*(W-.10),d-.10,2.44,.055,.045,.0) for k in(-1,1)]; tube('ff_brass',[(-W+.12,.12,1.75),(-W+.12,d-.10,1.75),(W-.12,d-.10,1.75),(W-.12,.12,1.75)],.022,6); [tube('ff_brass',[(x,.10,1.75),(x,d-.10,1.75)],.016,5,cap=False) for x in np.linspace(-W+.12,W-.12,6)[1:-1]]; box(m,-W,W,.06,d-.02,.10,.22); box('ff_brass',-W+.14,W-.14,.16,d-.14,.22,.235,skip='-z'); sweep('ff_brass',[(W-.12,d-.12,0),(W-.12,.14,0),(-W+.12,.14,0),(-W+.12,d-.12,0)],[(0,.22),(-.02,.30),(0,.31),(.02,.30),(.02,.22)],True)
far('hall_stand')(lambda:fbox(('ff_mahog',-1.62,1.62,0,.10,0,6.8,'-y,-z'),('ff_mahog',-1.62,1.62,.1,.95,2.14,2.54,'-y'),('ff_mahog',-1.62,1.62,.1,.93,.1,.24,'-y'),('ff_mirror',-.6,.6,.10,.105,3.4,5.9,'-y,-x,+x,-z,+z'),('ff_mahog',-1.6,-1.5,.8,.9,.24,2.14,'-z,+z'),('ff_mahog',1.5,1.6,.8,.9,.24,2.14,'-z,+z')))
