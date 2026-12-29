"""F Deck, starboard side: the swimming bath and the Turkish baths of Titanic, second version.
Ship feet: x to starboard, y to the bow, z 0 is F Deck. Rooms and doors: plan of the completed ship, measured only (plans/edits/F.json). Cooling room: the photograph of Titanic's own room (Commons, SFA022806845), The Shipbuilder 1911, p. 84, the surviving Pilkington tiles. Swimming bath: the photograph Commons SFA022806878, The Shipbuilder's plate of 1911. Electric bath: The Shipbuilder, Figs. 132 and 133. Shampooing rooms: Olympic's blade douche, 1911. Of the hot, temperate and steam rooms no picture is known: their finish is a guess. Notes: research/rooms/baths.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
import kit; TURNED=set(); _turn=kit.orient_piece; kit.orient_piece=lambda g:None if g in TURNED else _turn(g)
rs=np.random.default_rng(5); pi=math.pi
def hx(h): c=[int(h[i:i+2],16)/255 for i in(1,3,5)]; return tuple(round(((v+.055)/1.055)**2.4 if v>.04 else v/12.92,4) for v in c)
# ---------------- materials
WH=hx('#E4E1D6'); TK=dict(tex='tb_teak.jpg',nrm='tb_teak_n.png',ns=.6,bakecol=(.24,.155,.095))
mat('white',WH,.42,lm=True,web=dict(k='paint')); mat('whitet',WH,.40,web=dict(k='paint')); mat('rail',hx('#EAE8DF'),.3,web=dict(k='enamel')); mat('teak',**TK,rough=.40,lm=True,web=dict(k='varnish')); mat('teakt',**TK,rough=.38,web=dict(k='varnish',cut=2.)); mat('teakw',**TK,rough=.38,web=dict(k='varnish',cut=2.,wet=1)); mat('nickelw',(.62,.62,.60),.22,1,web=dict(k='metal',wet=1)); mat('teakd',hx('#4B2A19'),.34,web=dict(k='varnish'))
mat('cope',hx('#6E2E20'),.26,web=dict(k='glaze',wet=1)); mat('doorr',hx('#6B3021'),.36,web=dict(k='varnish')); mat('brick',tex='b_brick.jpg',nrm='b_brick_n.png',rough=.16,ns=.6,lm=True,web=dict(wet=1,k='glaze'),bakecol=(.8,.8,.75)); mat('marble',tex='b_marble.jpg',rough=.2,lm=True,web=dict(wet=1,k='glaze'),bakecol=(.78,.77,.74)); mat('marblet',tex='b_marble.jpg',rough=.2,web=dict(wet=1,k='glaze'),bakecol=(.78,.77,.74))
mat('oct',tex='tb_oct.jpg',nrm='tb_oct_n.png',rough=.38,ns=.7,lm=True,web=dict(k='glaze'),bakecol=(.55,.51,.43)); mat('gauge',tex='b_gauge2.jpg',rough=.25,web=dict(wet=1,k='glaze'),bakecol=(.85,.85,.82)); mat('check',tex='b_check.jpg',nrm='b_check_n.png',rough=.34,ns=.4,lm=True,web=dict(k='glaze')); mat('lino',tex='sf_lino.jpg',rough=.34,lm=True,web=dict(k='stone'),bakecol=(.651,.606,.5)); mat('green',hx('#2C5A50'),.18,web=dict(k='glaze'))
mat('tile',tex='tb_tile.jpg',nrm='tb_tile_n.png',rough=.15,ns=.6,lm=True,web=dict(k='glaze'),bakecol=(.45,.56,.57)); mat('tilet',tex='tb_tile.jpg',nrm='tb_tile_n.png',rough=.15,ns=.6,web=dict(k='glaze'),bakecol=(.45,.56,.57)); mat('band',tex='tb_band.jpg',nrm='tb_band_n.png',rough=.15,ns=.6,lm=True,web=dict(k='glaze'),bakecol=(.12,.20,.30)); mat('bandt',tex='tb_band.jpg',nrm='tb_band_n.png',rough=.15,ns=.6,web=dict(k='glaze'),bakecol=(.12,.20,.30)); mat('cfloor',tex='tb_floor.jpg',nrm='tb_floor_n.png',rough=.26,ns=.5,lm=True,web=dict(k='glaze'),bakecol=(.17,.22,.28))
mat('carve',tex='tb_carve.jpg',nrm='tb_carve_n.png',rough=.46,ns=1.,web=dict(k='varnish'),bakecol=(.22,.14,.085)); mat('dport',(.55,.36,.22),.5,emit=.05,two=True); mat('shbox',hx('#2E1B12'),.6,two=True); mat('strapw',tex='tb_dado.jpg',nrm='tb_dado_n.png',rough=.44,ns=1.,web=dict(k='varnish'),bakecol=(.20,.13,.08)); mat('star',tex='tb_star.jpg',nrm='tb_star_n.png',rough=.44,ns=1.,web=dict(k='varnish'),bakecol=(.20,.13,.08)); mat('gstar',hx('#C89A4C'),.44,.40,nrm='tb_star_n.png',ns=.9,web=dict(k='metal'),bakecol=(.52,.34,.13)); mat('gilt',hx('#CFA257'),.40,.42,web=dict(k='metal'),bakecol=(.55,.36,.14)); mat('ceil',hx('#8A4B3B'),.6,lm=True,web=dict(k='paint')); mat('lattice',tex='tb_lattice.png',nrm='tb_lattice_n.png',rough=.5,alpha=True,two=True,web=dict(k='varnish'),bakecol=(.18,.115,.07))
mat('inlay',tex='tb_inlay.jpg',rough=.32,web=dict(k='varnish'),bakecol=(.34,.29,.22)); mat('tside',tex='tb_tside.jpg',rough=.32,web=dict(k='varnish'),bakecol=(.36,.30,.22)); mat('pearl',hx('#E3DECB'),.22,web=dict(k='glaze')); mat('ctop',tex='tb_ctop.jpg',rough=.88,web=dict(k='cloth'),bakecol=(.33,.13,.075)); mat('val',tex='tb_val.jpg',rough=.88,web=dict(k='cloth'),bakecol=(.60,.50,.36)); mat('vale',tex='tb_vale.jpg',rough=.88,web=dict(k='cloth'),bakecol=(.56,.46,.34)); mat('crail',tex='tb_crail.jpg',rough=.34,web=dict(k='varnish'),bakecol=(.22,.17,.12)); mat('cleg',tex='tb_cleg.jpg',rough=.34,web=dict(k='varnish'),bakecol=(.12,.08,.05)); mat('sail',hx('#D6CBAC'),.9,web=dict(k='cloth')); mat('terra',hx('#A0634A'),.9,web=dict(k='cloth')); mat('linen',hx('#EDE8DC'),.9,web=dict(k='linen')); mat('canvas',tex='tb_canvas.jpg',rough=.88,two=True,web=dict(k='cloth'),bakecol=(.58,.50,.36)); mat('curt',tex='tb_drape.jpg',rough=.9,two=True,web=dict(k='cloth'),bakecol=(.12,.055,.045)); mat('towel',hx('#E9E5DA'),.92,two=True,web=dict(k='linen'))
mat('brass',(.74,.56,.30),.28,.7,web=dict(k='metal')); mat('nickel',(.62,.62,.60),.22,1,web=dict(k='metal')); mat('bronze',hx('#5B4426'),.42,.8,web=dict(k='metal')); mat('copper',(.68,.35,.2),.3,.9,web=dict(k='metal')); mat('iron',(.03,.028,.026),.5,.6,web=dict(k='iron')); mat('dark',(.02,.017,.014),.8); mat('mirror',(.85,.87,.87),.03,1,web=dict(k='mirror')); mat('leath',hx('#3A2A22'),.5,web=dict(k='cloth'))
mat('sky',(.80,.90,1.),.4,emit=7.,two=True); mat('bulb',(1,.80,.55),.4,emit=9.,two=True); mat('lampg',(1,.82,.58),.35,emit=6.,two=True); mat('dimg',(1,.62,.32),.5,emit=.16,two=True)
W1=(1,.84,.64); W2=(1,.83,.64)
# ---------------- helpers
def put(n,*P): INST.setdefault(n,[]).extend(P)
def fl(m,x0,x1,y0,y1,z=0.,sc=2.,cut=12.,up=True):
    X=np.linspace(x0,x1,max(1,round((x1-x0)/cut))+1); Y=np.linspace(y0,y1,max(1,round((y1-y0)/cut))+1)
    for a,b in zip(X,X[1:]):
        for c,e in zip(Y,Y[1:]): q=[(a,c),(b,c),(b,e),(a,e)][::1 if up else -1]; quad(m,[(*p,z) for p in q],[(p[0]/sc,p[1]/sc) for p in q])
ce=lambda *a,**k:fl(*a,**k,up=False)
def edge(p,q): p,q=np.array(p,float),np.array(q,float); L=float(np.linalg.norm(q-p)); U=(q-p)/L; N=np.array([-U[1],U[0]]); return (lambda u,v,d:(p[0]+U[0]*u+N[0]*d,p[1]+U[1]*u+N[1]*d,v)),L,p,U,N
def shell(P,h,doors=(),parts=(('white',0.,99.),),sc=(2.,2.)):
    """walls of an outline that runs anticlockwise. doors (x,y,w,h) find their own wall. parts: material from height to height"""
    o=[]
    for i in range(len(P)):
        F,L,p,U,N=edge(P[i],P[(i+1)%len(P)]); hs=[]
        for x,y,w,h_ in doors:
            s,t=np.dot((x-p[0],y-p[1]),U),np.dot((x-p[0],y-p[1]),N)
            if abs(t)<.45 and .3<s<L-.3: hs.append((s-w/2,s+w/2,0.,h_))
        for m,a,b in parts: wallr(m,F,0,L,a,min(b,h),hs,sc=sc)
        o.append((F,L,hs))
    return o
def segs(L,hs,m=0.): e=[0.]+[q for h in sorted(hs) for q in(h[0]-m,h[1]+m)]+[L]; return [(a,b) for a,b in zip(e[::2],e[1::2]) if b-a>.08]
CASE=[(-.32,0),(-.32,.08),(-.27,.11),(-.06,.09),(0,.05),(0,0)]
def way(p,q,w,h,m='whitet',fl_='marblet',ends=(1,1),case=CASE):
    """lining of an opening from p to q, the middles of its two ends, with a casing on both walls"""
    F0,L,p,U,N=edge(p,q); N=N*w/2; q=p+U*L; a,b,c,d=p-N,q-N,q+N,p+N; Z=lambda v,z:(v[0],v[1],z)
    quad(m,[Z(a,0),Z(b,0),Z(b,h),Z(a,h)],[(0,0),(L/4,0),(L/4,h/2),(0,h/2)]); quad(m,[Z(d,0),Z(c,0),Z(c,h),Z(d,h)],[(0,0),(L/4,0),(L/4,h/2),(0,h/2)]); quad(m,[Z(a,h),Z(b,h),Z(c,h),Z(d,h)],[(0,0),(L/4,0),(L/4,1),(0,1)]); quad(fl_,[Z(a,.004),Z(b,.004),Z(c,.004),Z(d,.004)],[(0,0),(L/3,0),(L/3,w/3),(0,w/3)]); n=N/(w/2)
    if ends[0]: frame(m,lambda u,v,e:(p[0]+n[0]*u-U[0]*e,p[1]+n[1]*u-U[1]*e,v),-w/2,w/2,0,h,case)
    if ends[1]: frame(m,lambda u,v,e:(q[0]+n[0]*u+U[0]*e,q[1]+n[1]*u+U[1]*e,v),-w/2,w/2,0,h,case)
def drape(p,q,z0,z1,n=6,amp=.10,m='curt',rodto=None):
    """cloth hanging in folds from p to q; the rod goes on to rodto"""
    F,L,p,U,N=edge(p,q); T=np.linspace(0,1,n*8+1); V=np.linspace(0,1,6); G=[[tuple(p+U*L*a+N*amp*(np.sin(2*pi*n*a)*(1-.2*v)+.3*v*np.sin(pi*n*a+1.3*v)))+(z1+(z0-z1)*v,) for v in V] for a in T]; grid(m,G,[[(a,(z1-z0)*(1-v)) for v in V] for a in T])
    if rodto is not None: r=np.array(rodto,float); rod('brass',(*p,z1+.07),(*r,z1+.07),.035,8); [tube('brass',[(p[0]+U[0]*L*a+N[0]*.06*math.cos(t),p[1]+U[1]*L*a+N[1]*.06*math.cos(t),z1+.05+.06*math.sin(t)) for t in np.linspace(0,2*pi,9)],.012,4,cap=False) for a in np.linspace(.04,.96,n+1)]
def lbox(m,x0,x1,y0,y1,z0,z1,skip='',step=1.6):   # a long beam in short pieces: light is kept at the corners, and those at the ends are buried
    ax=0 if x1-x0>y1-y0 else 1; e=np.linspace(*((x0,x1) if ax==0 else (y0,y1)),max(1,round(((x1-x0) if ax==0 else (y1-y0))/step))+1); n=len(e)-1
    for i in range(n):
        sk=[t for t in skip.split(',') if t and t[1]!='xy'[ax]]+[t for t,w in(('-'+'xy'[ax],i==0),('+'+'xy'[ax],i==n-1)) if not w or t in skip]
        box(m,*((e[i],e[i+1],y0,y1) if ax==0 else (x0,x1,e[i],e[i+1])),z0,z1,skip=','.join(sk))
def lining(F,a,b,h,d0,d1,m='teakt'):   # inside of a doorway, grain upright
    for u in(a,b): quad(m,[F(u,0,d0),F(u,h,d0),F(u,h,d1),F(u,0,d1)],[(0,0),(h/4,0),(h/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)])
    quad(m,[F(a,h,d0),F(b,h,d0),F(b,h,d1),F(a,h,d1)],[(0,0),((b-a)/4,0),((b-a)/4,.2),(0,.2)])
def ubox(m,x0,x1,y0,y1,z0,z1,su=1.,v=(0.,1.),top=False):
    C=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    for p,q in zip(C,C[1:]+C[:1]): l=math.hypot(q[0]-p[0],q[1]-p[1])/su; quad(m,[(*p,z0),(*q,z0),(*q,z1),(*p,z1)],[(0,v[0]),(l,v[0]),(l,v[1]),(0,v[1])])
    if top: quad(m,[(*p,z1) for p in C],[(p[0]/su,p[1]/su) for p in C])
def cusp(w,h,n=7,m=7,am=.17):   # head of an arch cut into lobes, from right to left, above its springing
    P=[]; x=9.
    for i in range(n*m+1): t=pi*i/(n*m); r=1-am*(1-abs(math.sin(n*t))**.7); x=min(x-1e-4,w*r*math.cos(t)); P.append((x,h*r*math.sin(t)**.92*(1+.10*math.sin(t)**8)))
    return P
def lobed(m,F,c,w,z,h,u0,u1,v0,v1,d,d1,n=7,am=.17,bead=None,sc=(1.,1.)):   # board with such an arch cut out, and the thickness of its edge
    P=[(c-w,z),(c+w,z)]+[(c+a,z+b) for a,b in cusp(w,h,n,7,am)]; around(m,F,P,u0,u1,v0,v1,d,sc=sc); T=P[2:]
    for a,b in [((c+w,z),T[0])]+list(zip(T,T[1:]))+[(T[-1],(c-w,z))]:
        if math.dist(a,b)>1e-3: quad('teakt',[F(*a,d),F(*b,d),F(*b,d1),F(*a,d1)],[(0,0),(.05,0),(.05,.2),(0,.2)])
    if bead: tube('teakt',[F(a,b,d+.01) for a,b in T],bead,5,cap=False)
def corbel(F,u,zt,k=1.,d0=0.):   # stepped bracket with small pendants
    for w,d,a,b in((.46,.50,-.08,0),(.38,.43,-.25,-.08),(.28,.32,-.42,-.25),(.17,.20,-.57,-.42)): slab('teakt',F,u-w/2*k,u+w/2*k,zt+a*k,zt+b*k,d0,d0+d*k); quad('teakt',[F(u-w/2*k,zt+a*k,d0),F(u+w/2*k,zt+a*k,d0),F(u+w/2*k,zt+a*k,d0+d*k),F(u-w/2*k,zt+a*k,d0+d*k)],[(0,0),(.1,0),(.1,.2),(0,.2)])
    for w,d,z in((.33,.38,-.27),(.23,.27,-.44),(.12,.15,-.59)): [ball('teakd',F(u+s*w/2*k,zt+z*k,d0+d*k),.042*k,n=4,m=6) for s in(-1,1)]
RB=[(0,0),(0,.05),(.04,.075),(.10,.045),(.14,.015),(.15,0)]
def light(x,y,z,e,col=W1,r=.16): put('blight',(x,y,z,0)); lamp(x,y,z-.42,e,col,r)
GRP[0]='i_blight'; lathe('brass',[(0,0),(.27,0),(.29,-.05),(.24,-.09)],(0,0,0),14); lathe('bulb',[(.22,-.07),(.21,-.17),(.14,-.25),(0,-.29)],(0,0,0),12); [tube('brass',[(math.cos(a)*q*.25,math.sin(a)*q*.25,-.06-.28*math.sqrt(max(0,1-q*q*.95))) for q in np.linspace(-1,1,9)],.013,4) for a in(0,pi/2)]
GRP[0]='i_port'; F=WX(0,-1); r=.50; C=lambda q,n=24:[(q*math.cos(a),q*math.sin(a)) for a in np.linspace(0,2*pi,n+1)]
grid('brass',[[F(q*math.cos(a),q*math.sin(a),e) for q,e in((r+.24,0),(r+.24,.10),(r+.18,.16),(r+.05,.16),(r,.10),(r,.02))] for a in np.linspace(0,2*pi,25)],[[(0,0)]*6]*25); poly('sky',F,C(r)[:-1],.03); [ball('brass',F((r+.3)*math.cos(a),(r+.3)*math.sin(a),.12),.085,n=4,m=6) for a in(.5,2.6)]; [ball('brass',F((r+.14)*math.cos(a*.785),(r+.14)*math.sin(a*.785),.16),.028,n=3,m=5) for a in range(8)]
GRP[0]='i_frame'; box('whitet',-.49,0,-.035,.035,0,9.42,skip='+x,-x,-z'); box('whitet',-.55,-.49,-.035,.24,0,9.42,skip='-z'); c=[(-.52-1.55*(1-math.cos(t)),8.0+1.36*math.sin(t)) for t in np.linspace(0,pi/2,9)]; pts=[(-.50,8.0)]+c+[(-2.07,9.42),(-.50,9.42)]
for dy in(-.03,.03): add('whitet',[(a,dy,b) for a,b in pts],[tuple(range(len(pts)))],[[(0,0)]*len(pts)])
grid('whitet',[[(a,-.10,b),(a,.14,b)] for a,b in c],[[(0,0)]*2]*9); [box('whitet',-.49,-.44,.05+.11*k,.09+.11*k,z-.02,z+.02) for k in(0,1) for z in(1.,3.,5.,7.)]
GRP[0]='main'
def stiff(x,y,deg,h): put('stiff%d'%round(h*10),(x,y,0,deg))
for h in(10.,):
    GRP[0]='i_stiff%d'%round(h*10); box('whitet',-.035,.035,-.46,0,0,h,skip='+y,-y,-z,+z'); box('whitet',-.035,.24,-.52,-.46,0,h,skip='-z,+z'); add('whitet',[(.0,-.5,0),(.0,-1.05,0),(.0,-1.05,.12),(.0,-.62,.75),(.0,-.5,1.15)],[(0,1,2,3,4)],[[(0,0)]*5]); add('whitet',[(.05,-.5,0),(.05,-1.05,0),(.05,-1.05,.12),(.05,-.62,.75),(.05,-.5,1.15)],[(4,3,2,1,0)],[[(0,0)]*5]); GRP[0]='main'
# ================= SWIMMING BATH
IX0,IX1,IY0,IY1=28.42,41.78,25.56,54.92; ZB,ZL,WZ,cop,g=-7.40,-2.33,-1.40,.58,.32; PX0,PY0,PY1,HX,HP,CF=18.65,14.95,62.2,45.0,10.,22.30; OC=7/6.; BZ,GZ,XP,XS,YS=9.0,8.72,27.46,42.4,60.5
for r in((PX0,34.90,PY0,17.65),(PX0,HX,17.65,IY0-cop),(PX0,IX0-cop,IY0-cop,IY1+cop),(IX1+cop,HX,IY0-cop,IY1+cop),(PX0,HX,IY1+cop,YS),(PX0,XS,YS,PY1)): fl('oct',*r,sc=OC)
for r in((PX0,34.90,PY0,17.65),(PX0,HX,17.65,YS),(PX0,XS,YS,PY1)): ce('white',*r,z=HP,cut=10.6)
ring_=lambda e:[(IX0-e,IY0-e),(IX1+e,IY0-e),(IX1+e,IY1+e),(IX0-e,IY1+e)]
def tank(m,e0,z0,e1,z1,sc=(2.,2.)):
    a,b=ring_(e0),ring_(e1)
    for i in range(4):
        p,q,r_,s=a[i],a[(i+1)%4],b[(i+1)%4],b[i]; k_=i%2; n=3 if k_ else 1; f=lambda A,B,t:tuple(A[j]+(B[j]-A[j])*t for j in(0,1))
        for k in range(n): P=[f(p,q,k/n),f(p,q,(k+1)/n),f(s,r_,(k+1)/n),f(s,r_,k/n)]; quad(m,[(*P[0],z0),(*P[1],z0),(*P[2],z1),(*P[3],z1)],[(P[0][k_]/sc[0],z0/sc[1]),(P[1][k_]/sc[0],z0/sc[1]),(P[2][k_]/sc[0],(z1+abs(e1-e0))/sc[1]),(P[3][k_]/sc[0],(z1+abs(e1-e0))/sc[1])])
tank('brick',0,ZB,0,ZL-.55); tank('marble',g,ZL,g,-.38,(3,3)); tank('cope',0.,ZL,g,ZL); RP=[(*p,0) for p in ring_(0)]
sweep('cope',RP,[(.01,ZL-.57),(-.05,ZL-.55),(-.10,ZL-.40),(-.10,ZL-.14),(-.07,ZL-.03),(0,ZL)],closed=True); sweep('cope',RP,[(g+.01,-.42),(.05,-.42),(.0,-.37),(-.02,-.22),(.01,-.06),(.08,.05),(.20,.075),(.25,.075),(.27,.05),(.29,.075),(.36,.075),(.38,.05),(.40,.075),(cop-.08,.075),(cop,.0)],closed=True); box('cope',IX0+.05,IX1-.05,IY1+.02,IY1+.24,.05,.28,skip='-z')
for k in range(3): a=IY0+10*k; quad('brick',[(IX0,a,ZB),(IX1,a,ZB),(IX1,a+10,ZB),(IX0,a+10,ZB)],[(a/2,IX0/2),(a/2,IX1/2),(a/2+5,IX1/2),(a/2+5,IX0/2)])
for x in np.linspace(IX0+.12,IX1-.12,5): box('cope',x-.11,x+.11,IY0,IY1,ZB,ZB+.012,skip='-z,-x,+x,-y,+y')
for F,a,b in((WY(IY1,-1),IX0,39.35),(WY(IY0,1),IX0,39.35)): rect('cope',F,a,b,ZB,ZB+.13,.012)
Ff,GF=WY(IY1,-1),WY(IY1+g,-1); GB=WY(IY1-.14,-1); rect('gauge',GB,32.26,32.74,ZB,ZB+7,0,uv=(0,1,0,1)); rect('whitet',GB,32.26,32.74,ZB+7,.28,0); box('whitet',32.26,32.74,IY1-.139,IY1-.10,ZB,.28,skip='-z,-y')
slab('bronze',GF,33.25,37.0,-.80,-.50,0,.13); [slab('dark',GF,33.40+.36*k,33.63+.36*k,-.69,-.61,.13,.134) for k in range(10)]   # the dark bar under the coaming
for F,a,b in((GF,IX0,39.25),(WY(IY0-g,1),IX0,39.25),(WX(IX0-g,1),IY0,IY1),(WX(IX1+g,-1),IY0+5.6,IY1-5.6)):   # thin rail over the ledge
    rod('nickelw',F(a,ZL+.42,.17),F(b,ZL+.42,.17),.032,7); [(rod('nickelw',F(u,ZL+.42,.0),F(u,ZL+.42,.17),.022,5),ball('nickelw',F(u,ZL+.42,.17),.055,n=4,m=6)) for u in np.linspace(a+.3,b-.3,max(3,round((b-a)/4)))]
R9,RUN,SX=7.4/9,.66,39.40   # marble steps in both outboard corners, nine risers, teak on the treads
for s,ye in((1,IY1+g),(-1,IY0-g)):
    for i in range(8):
        z=-(i+1)*R9; a,b=ye-s*(.08+i*RUN),ye-s*(.08+(i+1)*RUN); x1=IX1+(g if z>ZL else 0)-.012; lo,hi=min(a,b),max(a,b)
        box('marblet',SX,x1,lo-.06*(s>0),hi+.06*(s<0),z-.17,z); box('teakw',SX+.20,x1-.06,*((lo+.10,hi+.02) if s>0 else (lo-.02,hi-.10)),z-.03,z+.045,grain='x'); box('teakw',SX+.05,x1-.01,*((lo-.085,lo+.10) if s>0 else (hi-.10,hi+.085)),z-.185,z+.045,grain='x'); quad('cope',[(SX+.03,b,z-R9),(x1,b,z-R9),(x1,b,z-.17),(SX+.03,b,z-.17)],[(0,0),(1,0),(1,.3),(0,.3)]); quad('marblet',[(SX+.03,a,ZB),(SX+.03,b,ZB),(SX+.03,b,z-.17),(SX+.03,a,z-.17)],[(a/3,ZB/3),(b/3,ZB/3),(b/3,z/3),(a/3,z/3)])
GRP[0]='i_std'; lathe('rail',[(.10,.06),(.05,.12),(.040,.95),(.075,.99),(.040,1.04),(.040,1.92),(.075,1.97),(.040,2.02),(.040,2.90)],(0,0,0),8); lathe('cope',[(.12,0),(.12,.10),(.055,.17)],(0,0,0),8); GRP[0]='main'
def guard(X,ys,rx,z=0.):
    put('std',*[(X,y,z,0) for y in ys]); y0,y1=ys[0],ys[-1]; [rod('rail',(X,y0,z+v),(X,y1,z+v),.036,7) for v in(.99,1.97)]; SOLID.append((X-.06,X+.06,y0,y1,0,2.9,(0,0,0,0))); H=X+rx
    if abs(rx)>.05: [tube('rail',[(X,y,z+2.78),(X+rx*.35,y,z+2.93),(H,y,z+3.04)],.036,6) for y in ys]
    a=crom([(H,y0-.45,z+.03),(H,y0-.52,z+1.2),(H,y0-.72,z+2.42),(H,y0-.70,z+2.86),(H,y0-.45,z+3.08),(H,y0+.20,z+3.13)],4).tolist(); b=[(p[0],y0+y1-p[1],p[2]) for p in a][::-1]; r=[.05+.032*min(1,i/12) for i in range(len(a))]; tube('teakd',a+b,r+r[::-1],9)
PIL=[23.2+6*k for k in range(6)]; guard(XP,[25.1,32.2,38.2,44.2,50.2,55.3],.27); guard(42.57,[25.0,27.1,31.2,35.3,39.4,43.4,47.5,51.6,55.7],0.,.0)
GRP[0]='i_stan'; lathe('rail',[(.205,.16),(.205,GZ-.10),(.24,GZ-.08),(.24,GZ)],(0,0,0),18); lathe('cope',[(.255,0),(.255,.16),(.205,.17)],(0,0,0),18); GRP[0]='main'; put('stan',*[(XP,y,0,0) for y in PIL]); solid('stan',[(-.2,.2,-.2,.2,0,GZ)])
lbox('whitet',XP-.04,XP+.04,PY0,PY1,GZ+.06,9.40,skip='-y,+y,+z'); lbox('whitet',XP-.25,XP+.25,PY0,PY1,GZ,GZ+.06,skip='-y,+y'); c=[(PY1-.02-1.6*(1-math.cos(t)),7.12+1.6*math.sin(t)) for t in np.linspace(0,pi/2,9)]; [add('whitet',[(X,PY1-.01,GZ+.02)]+[(X,a,b) for a,b in c],[tuple(range(10))[::d]],[[(0,0)]*10]) for X,d in((XP-.035,1),(XP+.035,-1))]; grid('whitet',[[(XP-.12,a,b),(XP+.12,a,b)] for a,b in c],[[(0,0)]*2]*9)
GRP[0]='i_pbeam'; lbox('whitet',PX0,HX,-.035,.035,BZ+.06,HP,skip='+z,-z,-x,+x'); lbox('whitet',PX0,HX,-.035,.25,BZ,BZ+.06,skip='-x,+x'); GRP[0]='i_pframe'; box('whitet',-.90,0,-.035,.035,0,BZ,skip='+x,-x,-z,+z'); box('whitet',-.97,-.90,-.035,.24,0,6.95,skip='-z'); c=[(-.94-1.75*(1-math.cos(t)),6.95+(BZ-6.95)*math.sin(t)) for t in np.linspace(0,pi/2,11)]; pts=[(-.90,6.95)]+c+[(-.90,BZ)]
for dy in(-.035,.035): add('whitet',[(a,dy,b) for a,b in pts],[tuple(range(len(pts)))],[[(0,0)]*len(pts)])
grid('whitet',[[(a,-.10,b),(a,.14,b)] for a,b in c],[[(0,0)]*2]*11); [box('whitet',-.90,-.85,.05+.11*k,.09+.11*k,z-.02,z+.02) for k in(0,1) for z in(1.,3.,5.,7.)]
GRP[0]='main'; FY=[17.2+3*k for k in range(15)]; put('pbeam',*[(0,y,0,0) for y in FY[1:]]); lbox('whitet',PX0,34.90,FY[0]-.035,FY[0]+.035,BZ+.06,HP,skip='+z,-z,-x,+x'); lbox('whitet',PX0,34.90,FY[0]-.035,FY[0]+.25,BZ,BZ+.06,skip='-x,+x'); put('pframe',*[(HX,y,0,0) for y in FY[1:]])
S=WX(HX,-1); wallr('white',S,17.65,38.7,0,HP); wallr('white',S,38.7,YS,0,HP); put('port',*[(HX,21.7+6*k,5.6,0) for k in range(7)]); [lamp(HX-.7,21.7+6*k,5.6,150,(.78,.88,1.),1.1,'AREA',h=1.1,to=(30,21.7+6*k,1.5)) for k in range(7)]
SF=(27.37,29.85,32.37,35.1,37.33); FB=WY(PY1,-1); DE=(22.75,25.05,0,6.62); wallr('white',FB,PX0,XS,0,HP,[DE]); jamb('whitet',FB,*DE,0,-.46); frame('whitet',FB,*DE,[(-.20,0),(-.20,.07),(0,.07),(0,0)]); GRP[0]='i_wtdoor'; box('whitet',0,DE[1]-DE[0]-.04,-.035,.035,.06,6.56); [box('whitet',a_,b_,s_*.035-.03,s_*.035+.03,.06,6.56) for a_,b_ in((0,.16),(DE[1]-DE[0]-.20,DE[1]-DE[0]-.04)) for s_ in(-1,1)]; [box('whitet',.16,DE[1]-DE[0]-.20,s_*.035-.03,s_*.035+.03,c_,c_+.16) for c_ in(.06,2.15,4.30,6.40) for s_ in(-1,1)]; [ball('whitet',(q,s_*.07,z_),.03,n=3,m=6) for q in(.08,DE[1]-DE[0]-.12) for z_ in np.arange(.4,6.4,.55) for s_ in(-1,1)]; [box('dark',DE[1]-DE[0]-.62,DE[1]-DE[0]-.18,s_*.11-.03,s_*.11+.03,3.42,3.50) for s_ in(-1,1)]; GRP[0]='main'; swing('wtdoor',DE[1]-.02,PY1+.20,0,180,DE[1]-DE[0]-.04,1); quad('oct',[(DE[0],PY1,.002),(DE[1],PY1,.002),(DE[1],PY1+.46,.002),(DE[0],PY1+.46,.002)],[(DE[0]/OC,PY1/OC),(DE[1]/OC,PY1/OC),(DE[1]/OC,(PY1+.46)/OC),(DE[0]/OC,(PY1+.46)/OC)]); [stiff(x,PY1,0,10.) for x in SF]; slab('whitet',FB,39.67,39.77,1.1,8.3,0,.06)
rivets('whitet',FB,[(x+q,z) for x in SF for q in(-.16,) for z in np.arange(.5,8.9,.55)]+[(x,z) for x in np.arange(25.8,42.2,.5) for z in(.95,1.35)],.035)
for x in(26.05,27.02): rod('rail',(x-.42,PY1-.10,1.90),(x+.10,PY1-.10,1.90),.045,8); rod('dark',(x,PY1-.10,1.90),(x,PY1-.12,2.52),.022,6); rod('dark',(x-.16,PY1-.12,2.54),(x+.16,PY1-.12,2.54),.035,6); ball('rail',(x,PY1-.10,1.90),.085,n=5,m=8)
AB=WY(PY0,1); DA=(30.675,33.125,0,6.62); wallr('white',AB,PX0,34.90,0,HP,[DA]); jamb('whitet',AB,*DA,0,-.42); frame('teakt',AB,*DA,CASE); quad('oct',[(DA[0],PY0-.42,.002),(DA[1],PY0-.42,.002),(DA[1],PY0,.002),(DA[0],PY0,.002)],[(DA[0]/OC,(PY0-.42)/OC),(DA[1]/OC,(PY0-.42)/OC),(DA[1]/OC,PY0/OC),(DA[0]/OC,PY0/OC)]); [stiff(x,PY0,180,10.) for x in(25.4,28.3)]
F=WX(34.90,-1); wallr('white',F,PY0,17.65,0,HP); wallr('white',WY(17.65,1),34.90,HX,0,HP); wallr('white',WX(XS,-1),YS,PY1,0,HP); C2=WY(YS,-1); wallr('white',C2,XS,HX,0,HP)
slab('whitet',C2,XS,XS+.12,0,HP,0,.05); rivets('whitet',C2,[(u,z) for u in(XS+.25,43.95) for z in np.arange(.3,8.9,.42)],.03,0); C2=FB; cx,cz=40.87,6.73; tube('bronze',[C2(cx+.70*math.cos(a),cz+.70*math.sin(a),.06) for a in np.linspace(0,2*pi,33)],.075,7,cap=False); poly('pearl',C2,[(cx+.67*math.cos(a),cz+.67*math.sin(a)) for a in np.linspace(0,2*pi,32,endpoint=False)],.045); [slab('bronze',C2,a,b,c,e,.045,.052) for a,b,c,e in((cx-.64,cx+.64,cz-.008,cz+.008),(cx-.008,cx+.008,cz-.64,cz+.64))]; [ball('bronze',C2(cx,cz+q,.08),(.09,.07,.11),n=5,m=8) for q in(-.84,.82)]
# dressing boxes: thirteen, white frames, dark louvred doors (photograph); two needle showers at the after end (plan)
CY=np.array([61.2-2.87*(13-i) for i in range(14)]); wallr('white',WX(PX0,1),PY0,38.6,0,HP); wallr('white',WX(PX0,1),38.6,PY1,0,HP); hw=.545
for i,y in enumerate(CY):
    if 0<i<13: box('white',PX0,CF-.1,y-.045,y+.045,.33,6.49,skip='-x')
    a,b=(y-(hw if i else .55),y+(hw if i<13 else 1.0)); box('whitet',CF-.12,CF+.10,a,b,.45,6.49,skip='+z'); box('doorr',CF-.10,CF+.05,a,b,0,.45,skip='-z')
lbox('whitet',CF-.16,CF+.15,CY[0]-.55,PY1,6.49,6.82); lbox('whitet',CF-.13,CF+.19,CY[0]-.58,PY1,6.82,6.90)
GRP[0]='i_bdoor'; F=lambda u,v,d:(u,d,v); w=1.74
for a,b in((0,.24),(w-.24,w)): box('doorr',a,b,-.07,.07,.10,6.43)
for a,b in((.10,.58),(3.05,3.35),(6.15,6.43)): box('doorr',.24,w-.24,-.06,.06,a,b)
for z0,n in((.60,18),(3.37,20)): [quad('doorr',[(.24,-.05,z0+k*.134),(w-.24,-.05,z0+k*.134),(w-.24,.05,z0+k*.134+.115),(.24,.05,z0+k*.134+.115)],[(0,0),(.4,0),(.4,.05),(0,.05)]) for k in range(n)]
for s in(-1,1): box('pearl',w-.18,w-.07,*sorted((s*.07,s*.088)),4.33,4.68); ball('dark',(w-.12,s*.115,3.2),.055,n=5,m=8)
GRP[0]='i_box'; box('teakt',.02,1.3,-1.42,1.42,1.40,1.50); [box('teakt',.1,.2,y-.05,y+.05,0,1.40) for y in(-1.2,1.2)]+[box('teakt',1.1,1.2,y-.05,y+.05,0,1.40) for y in(-1.2,1.2)]; F=WX(0,1); rect('mirror',F,-.55,.55,3.9,5.4,.05); frame('teakt',F,-.55,.55,3.9,5.4,[(-.13,0),(-.13,.07),(0,.07),(0,.04)]); [tube('brass',[(0,q,5.0),(.2,q,4.95),(.25,q,5.1)],.022,5) for q in(-1.15,1.15)]; grid('towel',[[(.25+.5*k,-1.15+.85*a,1.51+.13*math.sin(k*pi)**.4*math.sin(a*pi)**.3) for a in np.linspace(0,1,7)] for k in np.linspace(0,1,7)],[[(0,0)]*7]*7); GRP[0]='main'
for i in range(13): swing('bdoor',CF,float(CY[i]+hw+.025),0,90,1.74,1); put('box',(PX0,float((CY[i]+CY[i+1])/2),0,0))
solid('box',[(0,1.3,-1.42,1.42,0,1.5)])
for y0,y1 in((PY0,18.70),(18.95,23.28)):
    if y0<16: box('brick',PX0,CF,18.72,18.93,0,6.6,skip='-x')
    else: rect('brick',WY(23.29,-1),PX0,CF,0,6.6,0,sc=(2,2)); box('whitet',PX0,CF,23.30,23.45,6.2,6.6,skip='-x')
    rect('brick',WX(PX0,1),y0,y1,0,6.6,.03,sc=(2,2)); 
    if y0<16: rect('brick',WY(PY0,1),PX0,CF,0,6.6,.03,sc=(2,2))
    m=(y0+y1)/2; quad('marble',[(PX0,y0,.03),(CF,y0,.03),(CF,y1,.03),(PX0,y1,.03)],[(0,0),(1.5,0),(1.5,1.3),(0,1.3)]); box('marblet',CF-.12,CF+.2,y0,y1,0,.34); x=PX0+.95
    for a in(-1.9,-.95,0,.95,1.9): rod('nickel',(x+.95-1.30*math.cos(a),m+1.30*math.sin(a),.05),(x+.95-1.30*math.cos(a),m+1.30*math.sin(a),6.3),.045,7)
    for z in(1.2,2.0,2.8,3.6,4.4,5.2): tube('nickel',[(x+.95-1.24*math.cos(a),m+1.24*math.sin(a),z) for a in np.linspace(-1.95,1.95,17)],.035,6)
    tube('nickel',crom([(x-.35,m,6.3),(x-.25,m,6.9),(x+.6,m,7.05),(x+.95,m,6.85)],5),.055,8); lathe('nickel',[(.06,.12),(.12,.06),(.45,.0),(.45,-.05),(0,-.06)],(x+.95,m,6.72),20); [lathe('brass',[(0,0),(.15,0),(.15,.05),(0,.09)],(PX0+.2,m+q,3.9),10) for q in(-.45,.45)]; drape((CF+.05,y0+.12),(CF+.05,y0+1.35),.45,6.35,5,.10,m='towel',rodto=(CF+.05,y1))
GRP[0]='i_plight'; lathe('whitet',[(0,0),(.13,0),(.14,-.03),(.10,-.07),(.085,-.17),(.07,-.20)],(0,0,0),12); ball('bulb',(0,0,-.31),(.115,.115,.135),n=7,m=12); GRP[0]='main'
def plight(x,y,e): put('plight',(x,y,BZ,0)); lamp(x,y,BZ-.56,e,W1,.13)
for k in range(7): plight(28.70,17.2+6*k,250); k and plight(41.25,17.2+6*k,215)
for x in(32.58,37.44): plight(x,59.2,190)
for x,y in((21.1,17.),(21.1,21.2)): light(x,y,HP,110)
for x,m_ in((18.95,.13),(19.3,.09)): rod('whitet',(x,PY0,8.78),(x,PY1,8.78),m_,10)
portal(WY(PY0-.05,1),DA[0],DA[1],6.62,'deckF2'); portal(WY(62.62,-1),DE[0],DE[1],6.62,'deckF2')
# ================= COOLING ROOM
# sizes read in the photograph with the camera of 25 December (research/rooms/baths.md). The outline handed to the deck (claim, portals at the end) still has the pier at 21.7 / -17.2
X0,X1,XB,YA,YB,XS_,YS_,YF=13.1,28.9,20.32,-27.8,-15.93,17.75,3.1,7.8; ZD,ZT,ZM,ZP,ZO=2.84,8.61,8.93,9.35,8.58   # XB, YB: corner of the pier; ZD dado, ZO underside of the beam on the posts, ZM underside of the ceiling beams
BW,TR,ZR_,ZH,AX,CL=.995,1.948,3.57,7.715,28.43,-23.88   # tile band with its two green edges, repeat of all wall tiles, height of a rosette, foot of the band under the cornice, face of the beam on the posts, front of the dressing rooms
for r in((X0,X1,YB,YS_),(XB,X1,YA,YB),(XS_,X1,YS_,YF)): fl('cfloor',*r,sc=2.126); ce('ceil',*r,z=ZP,cut=7.)
def straps(F,p,q,z0,z1): rect('strapw',F,p,q,z0,z1,.012,uv=(0,max(1,round((q-p)*1.4375/(z1-z0))),0,1))   # pattern of the pier (photograph), one unit .80 x 1.15 ft; on the other panels a guess
def dado(F,a,b,h=ZD,pan=None):
    rect('teak',F,a,b,0,h,0.); slab('teakt',F,a,b,0,.40,0,.09); slab('teakt',F,a,b,h-.13,h+.02,0,.14); slab('teakt',F,a,b,h-.23,h-.13,0,.06); w=b-a; n=max(1,round(w/2.0)); e=np.linspace(a,b,n+1)
    if pan: p,q,z0,z1=pan; frame('teakt',F,p-.13,q+.13,z0-.13,z1+.13,[(u*.76,d) for u,d in RB]); straps(F,p,q,z0,z1); return
    if w<.5: return
    for i in range(n): p,q=e[i]+.13,e[i+1]-.13; frame('teakt',F,p,q,.56,h-.38,RB); q-p>.6 and straps(F,p+.17,q-.17,.73,h-.55)
def vband(F,u,z0=ZD,z1=ZT,flip=False,m='band'): v=lambda z:.25+(z-ZR_)/TR; rect(m,F,u,u+BW,z0,z1,0,uv=((1,0) if flip else (0,1))+(v(z0),v(z1)))   # every upright band has its rosettes at the same heights (photograph)
def hband(F,a,b,z0=ZH,z1=ZT): c,k=(a+b)/2,(z1-z0)/BW; quad('band',[F(a,z0,0),F(b,z0,0),F(b,z1,0),F(a,z1,0)],[(0,.25+(c-a)/TR),(0,.25-(b-c)/TR),(k,.25-(b-c)/TR),(k,.25+(c-a)/TR)])
def field(F,a,b,z0,z1,m='tile'): c=(a+b)/2; rect(m,F,a,b,z0,z1,0,uv=((a-c)/TR,(b-c)/TR,0,(z1-z0)/TR))
def panel(F,a,b,z0=ZD,z1=ZT): vband(F,a,z0,z1); vband(F,b-BW,z0,z1,True); b-a>2*BW+.05 and (field(F,a+BW,b-BW,z0,ZH),hband(F,a+BW,b-BW,ZH,z1))
def strip(F,a,b,z0=ZD,z1=ZT,carved=True):
    slab('teakt',F,a,b,z0,z1,0,.07); w=b-a
    if carved and w>.3: rect('carve',F,a+w/2-.15,a+w/2+.15,z0+.08,z1-.08,.074,uv=(0,1,0,(z1-z0)/.6))
def corn(F,a,b,ma=0,mb=0):   # ma, mb 1: an outer corner at that end
    grid('gilt',[[F(u+k*d,ZT+v,d) for v,d in((-.02,0),(-.02,.08),(.05,.12),(.09,.09),(.19,.13),(.25,.22),(.32,.25),(.32,0))] for u,k in((a,-ma),(b,mb))],[[(0,0)]*8]*2); rect('gstar',F,a-.02*ma,b+.02*mb,ZM,ZP,.02,uv=(a,b,0,ZP-ZM)); n=max(1,round((b-a)/.125)); e=np.linspace(a,b,n+1)
    for i in range(n): u=(e[i]+e[i+1])/2; quad('gilt',[F(u-.024,ZT+.10,.20),F(u+.024,ZT+.10,.20),F(u+.042,ZT+.24,.235),F(u-.042,ZT+.24,.235)],[(0,0)]*4)
IW,PW,BS,AW,OW,FW,SW,DW=WX(X0,1),WY(YB,1),WX(XB,1),WY(YA,1),WX(X1,-1),WY(YF,-1),WX(XS_,1),WY(YS_,-1)
# outboard wall (photograph): posts of eight sides, set against the wall, 6 ft apart, a carved screen in each bay. From the post: plain tiles, a tile band, the dark upright of the screen; in the last bay the band stands next to the post
def stripe(F,a,b,z1=ZT): c=(a+b)/2; field(F,a,c-BW/2,ZD,z1); field(F,c+BW/2,b,ZD,z1); vband(F,c-BW/2,z1=z1)
PO=[-21.98,-15.98,-9.98,-3.98,1.82]; WI=[-12.98,-6.98,-18.98,-.98]; PD,PH=.474,.263; LD=(2.675,5.125,0,6.5)   # the fifth post stands .2 ft short of its place: the doorway of the corridor begins at 2.1
for y in WI:
    dado(OW,y-2.76,min(y+2.76,1.58)); [slab('teakt',OW,*sorted((y+s*1.02,y+s*1.245)),ZD,ZO,0,.05) for s in(-1,1)]; field(OW,y-1.02,y+1.02,ZD,5.49); vband(OW,y+1.245,z1=ZO); field(OW,y+2.24,min(y+2.76,1.58),ZD,ZO)
    if y>-18: vband(OW,y-2.24,z1=ZO,flip=True); field(OW,y-2.76,y-2.24,ZD,ZO)
    else: field(OW,y-1.8725,y-1.245,ZD,ZO); vband(OW,y-2.8675,z1=ZO,flip=True)
dado(OW,-23.84,-22.22); field(OW,-22.74,-22.22,ZD,ZO); vband(OW,-23.735,z1=ZO); slab('teakt',OW,-23.90,-23.735,ZD,ZO,0,.05); dado(OW,YA,-23.92); panel(OW,YA,-23.92,z1=ZO); dado(OW,5.675,YF); panel(OW,5.675,YF,z1=ZO)
# beam over the posts
for a,b in((YA,-16.),(-16.,-4.),(-4.,YF)): rect('teak',WX(AX,-1),a,b,ZO,ZM,0,sc=(4,2)); quad('teak',[(AX,a,ZO),(X1,a,ZO),(X1,b,ZO),(AX,b,ZO)],[(a/4,0),(a/4,.24),(b/4,.24),(b/4,0)]); rect('gstar',WX(AX,-1),a,b,ZM,ZP,-.01,uv=(a,b,0,.6))
for z,h in((ZO-.01,.05),(ZM-.07,.06)): box('gilt',AX-.05,AX+.02,YA,YF,z,z+h,skip='+x,-y,+y')
def octo(m,a,b,z0,z1,at=0.):   # ring of a post: side, cut corner, front, cut corner, side; a, b: how far it stands out at the lower and the upper edge
    S=lambda e:[(0,-PH-e),(-PD-e+.14+.586*e,-PH-e),(-PD-e,-PH-e+.14+.586*e),(-PD-e,PH+e-.14-.586*e),(-PD-e+.14+.586*e,PH+e),(0,PH+e)]; P,Q=S(a),S(b)
    for i in range(5):
        w=math.dist(P[i],P[i+1])/2; W=math.dist(Q[i],Q[i+1])/2; uv=[(.5-w/.48,z0+at),(.5+w/.48,z0+at),(.5+W/.48,z1+at),(.5-W/.48,z1+at)] if m=='carve' else [(z0/4,.1*i),(z0/4,.1*i+w),(z1/4,.1*i+W),(z1/4,.1*i)]
        quad(m,[(*P[i+1],z0),(*P[i],z0),(*Q[i],z1),(*Q[i+1],z1)],uv)
GRP[0]='i_post'
for a,b,z0,z1 in((.035,.035,0,.42),(.035,.018,.42,.45),(.018,.018,.45,.55),(.018,0,.55,.60),(0,.02,6.72,6.74),(.02,.02,6.74,6.79),(.02,.008,6.79,6.81),(.008,.008,6.81,6.92),(.008,.04,6.92,6.94),(.04,.04,6.94,6.98),(.165,.18,8.05,8.07),(.18,.18,8.07,8.13),(.03,.03,8.13,ZO)): octo('teakt',a,b,z0,z1)
for z0,z1 in((.60,2.2),(2.2,3.7),(3.7,5.0),(5.0,6.02),(6.26,6.72)): octo('carve',0,0,z0,z1)
for a,b,z0,z1 in((0,.02,6.02,6.035),(.02,.02,6.035,6.07),(.02,.006,6.07,6.085),(.006,.006,6.085,6.195),(.006,.02,6.195,6.21),(.02,.02,6.21,6.245),(.02,0,6.245,6.26)): octo('teakd',a,b,z0,z1)
cp=[(.035,6.98),(.080,7.08),(.127,7.20),(.151,7.34),(.142,7.50),(.122,7.62),(.101,7.77),(.112,7.88),(.153,7.99),(.165,8.05)]   # carved cap, swelling twice
for (a,z0),(b,z1) in zip(cp,cp[1:]): octo('carve',a,b,z0,z1,-.02)
GRP[0]='main'; put('post',*[(X1,y,0,0) for y in PO[1:4]+PO[:1]+PO[4:]]); solid('post',[(-.48,0,-.27,.27,0,8.)]); [rect('teak',OW,y-.31,2.13 if y>0 else y+.31,0,ZO,-.012) for y in PO]   # strip behind each post: panels and post only touch, and light came through the hair line between them
def under(F,a,b,z,d,m='teakt'): quad(m,[F(a,z,0),F(b,z,0),F(b,z,d),F(a,z,d)],[(0,0),(.1,0),(.1,.1),(0,.1)])
def tiers(F,u,zt):   # bracket: a shelf with teeth, below it three rows of small upright rolls that step back to the wall (photograph)
    slab('teakt',F,u-.222,u+.222,zt-.10,zt,0,.37); under(F,u-.222,u+.222,zt-.10,.37)
    for i in range(6): slab('teakt',F,u-.216+.074*i,u-.170+.074*i,zt-.095,zt-.01,.37,.395)
    for s in(-1,1): [slab('teakt',F,*sorted((u+s*.222,u+s*.242)),zt-.095,zt-.01,.05+.085*i,.10+.085*i) for i in range(4)] if 0 else [quad('teakt',[F(u+s*.243,zt-.095,.045+.085*i),F(u+s*.243,zt-.095,.095+.085*i),F(u+s*.243,zt-.01,.095+.085*i),F(u+s*.243,zt-.01,.045+.085*i)],[(0,0),(.05,0),(.05,.05),(0,.05)]) for i in range(4)]
    for d,a,b,k in((.20,.12,.30,2),(.10,.31,.49,1),(.05,.50,.68,0)):
        slab('teakt',F,u-.19,u+.19,zt-b,zt-a,0,d); under(F,u-.19,u+.19,zt-b,d); [rod('teakt',F(u-.156+.078*i,zt-b,d),F(u-.156+.078*i,zt-a,d),.036,6) for i in range(5)]; [rod('teakt',F(u+s*.19,zt-b,d-.05-.08*i),F(u+s*.19,zt-a,d-.05-.08*i),.036,6) for s in(-1,1) for i in range(k)]
def lob(m,F,c,w0,z0,w,z,h,u0,u1,v1,d,d1,n,am,bead):   # board with a lobed arch; its opening is wider at the foot, where the board stands on the brackets
    T=[(c+w0,z0),(c+w,z)]+[(c+a,z+b) for a,b in cusp(w,h,n,7,am)]+[(c-w,z),(c-w0,z0)]; P=[(c-w0,z0),(c+w0,z0)]+T; around(m,F,P,u0,u1,z0,v1,d,sc=(.54,.54)); around('teakd',F,P,u0,u1,z0,v1,d-.02)   # fine carving, stars .27 ft apart (photograph: no large figure on these boards); dark board behind, so that no light shines through the seams
    for a,b in zip(T,T[1:]):
        if math.dist(a,b)>1e-3: quad('teakt',[F(*a,d),F(*b,d),F(*b,d1),F(*a,d1)],[(0,0),(.05,0),(.05,.2),(0,.2)])
    tube('teakt',[F(a,b,d+.01) for a,b in T[1:-1]],bead,5,cap=False)
# dark box behind the screen: drawn from both sides, or one looks through the lattice at the white steel of the ship's side
GRP[0]='i_screen'; F=WX(0,-1); q=1.02; rect('shbox',F,-q,q,5.49,ZO,-.30); [quad('shbox',[F(s*q,5.49,-.30),F(s*q,ZO,-.30),F(s*q,ZO,.02),F(s*q,5.49,.02)],[(0,0)]*4) for s in(-1,1)]; quad('shbox',[F(-q,ZO,-.3),F(q,ZO,-.3),F(q,ZO,.02),F(-q,ZO,.02)],[(0,0)]*4); quad('shbox',[F(-q,5.49,-.3),F(q,5.49,-.3),F(q,5.49,.02),F(-q,5.49,.02)],[(0,0)]*4)
tube('brass',[F(.5*math.cos(a),7.1+.5*math.sin(a),-.24) for a in np.linspace(0,2*pi,21)],.05,6,cap=False); poly('dport',F,[(.46*math.cos(a),7.1+.46*math.sin(a)) for a in np.linspace(0,2*pi,20,endpoint=False)],-.26)
slab('teakt',F,-q,q,5.49,5.85,.02,.11); under(F,-q,q,5.49,.11); [slab('teakt',F,*sorted((s*.86,s*q)),5.85,ZO,0,.13) for s in(-1,1)]; rect('lattice',F,-.86,.86,5.85,6.36,.08,uv=(-.448,.448,-.133,.133)); slab('teakt',F,-.86,.86,6.36,6.46,.04,.09); slab('teakt',F,-.86,.86,6.46,6.61,.05,.12); quad('lattice',[F(a,b,.07) for a,b in((-.86,6.61),(.86,6.61),(.86,ZO),(-.86,ZO))],[((a+b)/1.878,(b-a)/1.878) for a,b in((-.86,0),(.86,0),(.86,ZO-6.61),(-.86,ZO-6.61))])   # screens: straight below, cells of .24 ft; in the arch turned by 45 degrees, cells of .166 ft (best fit to the photograph in two bays, t/cool/latfit.py)

[ball('pearl',F(.2533*i,6.535,.12),.037,n=4,m=7) for i in range(-3,4)]; [ball('pearl',F(-u,6.535+.225*k,.075),.034,n=4,m=7) for u in(.507,.76) for k in(1,2,3)]; tube('brass',[F(-.27+.045*math.cos(a),6.95+.045*math.sin(a),.10) for a in np.linspace(0,2*pi,11)],.013,5,cap=False)   # pale studs: a row, and two columns on the after side only, with a small ring (photograph)
ZA=6.60; lob('star',F,0,1.22,ZA,1.17,7.10,1.073,-1.447,1.447,ZO,.36,.24,7,.10,.024); [lob('star',F,s*2.37,.42,ZA,.37,7.05,1.10,*sorted((s*1.447,s*2.737)),ZO,.36,.24,5,.12,.020) for s in(-1,1)]
for s in(-1,1): tiers(F,s*1.447,ZA); slab('teakt',F,s*1.447-.065,s*1.447+.065,ZA,ZO,.35,.41); slab('teakt',F,s*1.447-.10,s*1.447+.10,ZA,ZA+.12,.35,.44); ball('pearl',F(s*1.42,6.80,.42),.036,n=4,m=7)
GRP[0]='main'; put('screen',*[(X1,y,0,0) for y in WI])
# doors under small gilt half domes
def grille(F,c,z,d=.17):   # bracket of a door hood: four rows of small pale spindles between dark bars, a knob below (its outer half is at the edge of the photograph)
    for k in range(4): slab('teakd',F,c-.23,c+.23,z-.02-.19*k,z+.02-.19*k,0,d); under(F,c-.23,c+.23,z-.02-.19*k,d,'teakd'); quad('teakd',[F(c-.23,z+.02-.19*k,0),F(c+.23,z+.02-.19*k,0),F(c+.23,z+.02-.19*k,d),F(c-.23,z+.02-.19*k,d)],[(0,0)]*4)
    for k in range(3): [rod('pearl',F(c-.18+.12*i,z-.17-.19*k,d-.04),F(c-.18+.12*i,z-.02-.19*k,d-.04),.026,6) for i in range(4)]; [rod('pearl',F(c+s*.18,z-.17-.19*k,d-.12),F(c+s*.18,z-.02-.19*k,d-.12),.026,6) for s in(-1,1)]
    ball('teakd',F(c,z-.66,d/2),.07,n=5,m=8)
def bdoor(F,a,b,h=6.5,zt=ZT,right=.55,left=.55,br=1.84,L=2.32):   # br: from the middle of the door to its brackets
    c=(a+b)/2; frame('teakt',F,a,b,0,h,[(-.50,0),(-.50,.13),(-.44,.17),(-.10,.17),(-.05,.13),(0,.10),(0,0)]); rect('teak',F,a-left,b+right,h+.48,zt,.0); [rect('teak',F,p,q,0,zt,0) for p,q in((a-left,a-.02),(b+.02,b+right))]; [rect('carve',F,x-.13,x+.13,.35,h-.05,.176,uv=(0,1,0,(h-.4)/.52)) for x in(a-.27,b+.27)]
    r=1.28; zz=7.02; k=(zt-.06-zz)/1.40; pf=[(1.0,0),(1.0,.10),(1.08,.14),(1.06,.24),(.98,.30),(1.0,.42),(.95,.62),(.80,.82),(.55,.98),(.28,1.10),(.12,1.22),(.05,1.34),(0,1.40)]; T=np.linspace(0,pi,25)
    grid('teakt',[[F(c+s*(L-e),z,d) for z,d,e in((6.86,.02,.13),(6.86,.30,.13),(6.90,.36,.08),(6.96,.46,.02),(6.965,.50,0.),(7.02,.50,0.),(7.02,.02,0.))] for s in(-1,1)],[[(s*L/4,.1*i) for i in range(7)] for s in(-1,1)]); [add('teakt',[F(c+s*(L-e),z,d) for z,d,e in((6.86,.0,.13),(6.86,.30,.13),(6.90,.36,.08),(6.96,.46,.02),(6.965,.50,0.),(7.02,.50,0.),(7.02,.0,0.))],[tuple(range(7))[::s]],[[(.05*i,.02*i) for i in range(7)][::1]]) for s in(-1,1)]
    grid('gstar',[[F(c+math.cos(t)*q*r,zz+z*k,.10+math.sin(t)*q*r*.66) for q,z in pf[5:]] for t in T],[[(t*1.1,z) for q,z in pf[5:]] for t in T]); grid('gilt',[[F(c+math.cos(t)*q*r,zz+z*k,.10+math.sin(t)*q*r*.66) for q,z in pf[:6]] for t in T],[[(0,0)]*6]*25)
    for i in range(9): t=pi*(i+.5)/9; tube('gilt',[F(c+math.cos(t)*q*r*1.012,zz+z*k,.10+math.sin(t)*q*r*.67) for q,z in pf[5:12]],.026,5)
    add('gstar',[F(c+math.cos(t)*r,zz-.01,.10+math.sin(t)*r*.66) for t in T],[tuple(range(25))],[[(math.cos(t)*r,math.sin(t)*r*.66) for t in T]]); [grille(F,c+s*br,6.57) for s in(-1,1)]; [(ring('teakt',F,[(c+s*(br-.16)+.21*math.cos(t),8.02+.21*math.sin(t)) for t in np.linspace(0,2*pi,21)[:-1]],[(-.05,0),(-.05,.05),(0,.04),(.03,0)]),ball('teakt',F(c+s*(br-.16),8.02,.01),.07,n=5,m=8)) for s in(-1,1)]
def leaf(w,h):
    for s in(-1,1):
        G=lambda u,v,e,s=s:(u,s*(.085+e),v); rect('teakt',G,0,w,0,h,0,turn=True); p,q=.30,w-.30; frame('teakt',G,p,q,.40,2.55,RB); rect('star',G,p+.17,q-.17,.57,2.38,.012,uv=(-(q-p-.34)/2+.25,(q-p-.34)/2+.25,0,1.81)); P=arch(w/2,2.9,w/2-.32,1.75,12,.16); ring('teakt',G,P,[(-.10,0),(-.10,.05),(0,.075),(.06,.04),(.08,0)]); poly('carve',G,P,.012,uvf=lambda a,b:((a-w/2)/.9+.5,b/.9)); ball('brass',(w-.15,s*.17,3.05),.075,n=5,m=8)
    for a,b,c,e in((0,0,0,h),(w,w,0,h),(0,w,h,h)): quad('teakt',[(a,-.085,c),(b,.085 if a==b else -.085,c),(b,.085,e),(a,.085 if a!=b else -.085,e)],[(0,0),(.1,0),(.1,1),(0,1)])
GRP[0]='i_tleaf'; leaf(2.40,6.44); GRP[0]='main'; bdoor(OW,*LD[:2],zt=ZO,br=1.38,L=1.62)
MD=(14.175,16.625,0,6.5); KD=(15.375,17.825,0,6.5); bdoor(DW,*MD[:2],right=.55,left=.55); rect('teak',DW,X0,MD[0]-.55,0,ZT,0,turn=True); rect('teak',DW,MD[1]+.55,XS_,0,ZT,0,turn=True); lining(DW,MD[0],MD[1],6.5,0,-.36); fl('marblet',MD[0],MD[1],YS_,YS_+.36,.003,3.); swing('tleaf',MD[0]+.025,YS_+.16,0,0,2.4,-1)
dado(PW,X0,14.825); vband(PW,X0); field(PW,X0+BW,14.825,ZD,ZT); bdoor(PW,*KD[:2]); lining(PW,KD[0],KD[1],6.5,0,-1.39); lining(PW,KD[0],KD[1],6.5,-1.39,-3.07); fl('marblet',KD[0],KD[1],-19.0,YB,.003,3.); swing('tleaf',KD[0]+.025,-17.32,0,0,2.4,1)   # the leaf stays at the doorway of the deck
rect('teak',PW,18.375,19.005,0,ZT,0,turn=True); frame('teakt',PW,18.44,18.94,.5,2.5,RB); frame('teakt',PW,18.44,18.94,2.9,7.9,RB); vband(PW,19.005,flip=True); strip(PW,20.0,XB); dado(PW,18.72,XB,pan=(19.09,19.89,1.0,2.15)); [box('teakt',XB-.01,XB+d,YB-.01,YB+d,z0,z1,skip='-x,-y') for d,z0,z1 in((.09,0,.40),(.06,ZD-.23,ZD-.13),(.14,ZD-.13,ZD+.02))]   # seen in the photograph: wood, one tile band over a carved panel, a plain corner strip; the cap of the dado runs round the corner and ends beside the door
strip(BS,-16.38,YB); dado(BS,CL+.1,YB); panel(BS,CL+.1,-16.38)
lining(OW,LD[0],LD[1],6.5,0,-.40); fl('marblet',X1,X1+.40,LD[0],LD[1],.003,3.); swing('tleaf',X1+.20,LD[0]+.025,0,90,2.4,-1)
# inboard wall with the drinking fountain
Q=[-14.27,-9.44,-4.61,.22]   # not in the photograph: as before, a guess
for y in Q: strip(IW,y-.33,y+.33); rect('teak',IW,y-.33,y+.33,0,ZD,0,turn=True); slab('teakt',IW,y-.33,y+.33,0,.40,0,.09); frame('teakt',IW,y-.27,y+.27,.5,2.45,RB)
dado(IW,YB,Q[0]-.33); stripe(IW,YB,Q[0]-.33)
for a,b in((Q[0]+.33,Q[1]-.33),(Q[1]+.33,Q[2]-.33),(Q[3]+.33,YS_)): dado(IW,a,b); panel(IW,a,b)
fx0,fx1,fu=Q[2]+.33,-1.76,(Q[2]+.33-1.76)/2; dado(IW,fx1,Q[3]-.33); stripe(IW,fx1,Q[3]-.33)
FD=.95; FF=WX(X0+FD,1); P=arch(fu,3.35,.72,1.55,16,.16); around('teak',FF,P,fx0,fx1,0,ZT,0.,sc=(4,2))
for Y,s in((fx0,-1),(fx1,1)): G=WY(Y,s); rect('teak',G,X0,X0+FD,0,ZT,0,turn=True); frame('teakt',G,X0+.18,X0+FD-.15,.5,2.6,RB); frame('teakt',G,X0+.18,X0+FD-.15,3.,7.9,RB); rect('carve',G,X0+.35,X0+FD-.32,3.17,7.73,.01,uv=(0,1,0,7.5))
n=17; grid('bandt',[[(X0+FD-d,fu+.72*math.cos(t),3.35+1.55+.72*math.sin(t)*(1+.16*math.sin(t)**6)) for d in(0,.90)] for t in np.linspace(0,pi,n)],[[(d,i/(n-1)*1.15) for d in(0,1)] for i in range(n)])
for s in(-1,1): quad('bandt',[(X0+FD,fu+s*.72,3.35),(X0+.05,fu+s*.72,3.35),(X0+.05,fu+s*.72,4.9),(X0+FD,fu+s*.72,4.9)],[(0,0),(1,0),(1,.78),(0,.78)])
poly('tilet',WX(X0+.05,1),arch(fu,3.0,.74,1.9,14,.16),0.,uvf=lambda a,b:((a-fu)/2,b/2+.26)); ring('gilt',FF,P,[(-.09,0),(-.09,.05),(-.03,.07),(0,.04),(0,0)]); [ball('gilt',FF(fu+.86*math.cos(t),4.9+.86*math.sin(t)*(1+.16*math.sin(t)**6),.03),.055,n=4,m=6) for t in np.linspace(0,pi,13)]
bx=X0+FD+.30; lathe('marblet',[(0,-.62),(.25,-.60),(.45,-.46),(.76,-.22),(1.06,-.08),(1.11,.02),(1.07,.08),(.96,.06),(.68,-.10),(.32,-.22),(0,-.25)],(bx,fu,3.32),32); lathe('marblet',[(.42,0),(.42,.14),(.32,.2),(.22,.5),(.18,1.6),(.26,2.0),(.36,2.35),(.30,2.75)],(bx,fu,0),18); lathe('brass',[(0,-.24),(.09,-.235),(.09,-.22),(0,-.215)],(bx,fu,3.32),10)
lathe('brass',[(0,0),(.17,0),(.17,.05),(.08,.1),(.07,.2),(.12,.28),(.06,.38),(0,.4)],(X0+.28,fu,4.35),14); tube('brass',crom([(X0+.28,fu,4.5),(X0+.50,fu,4.60),(X0+.64,fu,4.42)],4),.045,8)
C=[(fu+.46*math.cos(a),6.75+.46*math.sin(a)) for a in np.linspace(0,2*pi,25)[:-1]]; poly('star',FF,C,.03,uvf=lambda a,b:(.25+(a-fu)*.55,.25+(b-6.75)*.55)); ring('gilt',FF,C,[(-.09,0),(-.09,.07),(-.02,.07),(0,.03)]); frame('teakt',FF,fx0+.2,fx1-.2,.35,2.35,RB); rect('star',FF,fx0+.37,fx1-.37,.52,2.18,.012,uv=(-.63,1.13,-.2,1.46)); [(rect('carve',FF,a,b,3.0,8.0,.012,uv=(0,1,0,8.1)),frame('teakt',FF,a,b,3.0,8.0,[(-.05,0),(-.05,.05),(0,.05),(0,0)])) for a,b in((fx0+.08,fx0+.36),(fx1-.36,fx1-.08))]
# forward wall and the step beside the lobby
for a,b in((17.75,21.2),(21.6,25.05),(25.45,28.9)): dado(FW,a,b); panel(FW,a,b)
for a,b in((21.2,21.6),(25.05,25.45)): strip(FW,a,b); rect('teak',FW,a,b,0,ZD,0,turn=True)
dado(SW,YS_,YF); panel(SW,YS_+.2,YF-.2); strip(SW,YS_,YS_+.2,carved=False); strip(SW,YF-.2,YF,carved=False)
for q in((IW,YB,fx0),(IW,fx1,YS_),(PW,X0,XB,0,1),(BS,YA,YB,0,1),(AW,XB,X1),(FW,XS_,X1),(SW,YS_,YF,1,0),(DW,X0,XS_,0,1)): corn(*q)
corn(FF,fx0,fx1,1,1); corn(WY(fx0,-1),X0,X0+FD,0,1); corn(WY(fx1,1),X0,X0+FD,0,1)
# after end: three dressing rooms behind turned columns, with curtains (photograph, plan). The front stands where the photograph has it, so the rooms are 3.9 ft deep
CC=(23.37,25.95,28.54); dado(BS,YA,CL-.1); panel(BS,YA,CL-.1)
for a,b in((XB+.03,23.13),(23.60,25.53),(26.0,X1-.02)): dado(AW,a,b)
for a,b in((23.13,23.60),(25.53,26.0)): strip(AW,a,b); rect('teak',AW,a,b,0,ZD,0,turn=True)   # upright of wood behind each partition: the second one is in the photograph
for a,b in((XB,20.665),(21.66,23.13),(23.60,25.53),(26.0,27.56),(28.555,X1)): field(AW,a,b,ZD,ZH if b-a>.5 else ZT); b-a>.5 and hband(AW,a,b)
vband(AW,20.665); vband(AW,27.56,flip=True)
e=[XB,*CC[:2],X1]
for i,(a,b) in enumerate(zip(e,e[1:])):
    b_=CC[2]-.02 if i==2 else b; c=(a+b_)/2; w=(b_-a)/2-.17
    for d in(0,-.06): P=[(c-w,6.27),(c+w,6.27)]+[(c+x,6.27+y) for x,y in cusp(w,.335,9,5,.13)]; around('teakt',WY(CL+.03+d,1),P,a,b,6.27,6.73,0.)
    for (x0,y0),(x1,y1) in zip(P[2:],P[3:]): quad('teakt',[(x0,CL+.03,y0),(x1,CL+.03,y1),(x1,CL-.03,y1),(x0,CL-.03,y0)],[(0,0),(.05,0),(.05,.03),(0,.03)])
    box('teakt',a+.1,b-.1,YA+.02,YA+1.35,1.30,1.42); box('terra',a+.14,b-.14,YA+.05,YA+1.32,1.42,1.60); box('teakt',a+.1,b-.1,YA+1.25,YA+1.33,0,1.30)
box('teakt',XB,X1,CL-.12,CL+.12,6.73,6.97); box('teakt',XB,X1,CL-.18,CL+.18,6.97,7.09); GRP[0]='i_ccol'; lathe('teakd',[(.20,0),(.20,.20),(.15,.26),(.18,.33),(.145,.40),(.14,3.2),(.135,5.93),(.175,5.98),(.18,6.04),(.145,6.10),(.14,6.34),(.18,6.40),(.24,6.50),(.24,6.73)],(0,0,0),16); GRP[0]='main'; put('ccol',*[(x,CL,0,0) for x in CC]); solid('ccol',[(-.13,.13,-.13,.13,0,6.7)])
for x in CC[:2]:
    for s in(-1,1):
        F=WX(x+s*.05,s); rect('teak',F,YA,CL-.08,0,6.76,0,turn=True); [frame('teakt',F,a,b,c,d,RB) for a,b in((-26.95,-24.55),) for c,d in((.47,2.72),(2.97,6.42))]   # one tall panel over a low one (photograph)
    box('teakt',x-.10,x+.10,YA,CL,6.76,6.90)
def hang(P,z0,z1,rod_,cords=(1,1)):   # curtain along the points P: a pale cord on the upright edge, half round tabs beside it .64 ft apart (photograph; tex_couch.py)
    P=np.array(P,float); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; tri=lambda t:t if t<.2 else .8-abs((t-.2)%1.2-.6); U=[tri(t) if cords[0] else 1-tri(l[-1]-t) if cords[1] else .35+.3*abs(t%1.2/.6-1) for t in l]; V=np.linspace(0,1,8); m=P.mean(0); grid('curt',[[(*(m+(p-m)*(1-.10*v*(1-v))+[0,.02*math.sin(9*v+k)]),z1+(z0-z1)*v) for v in V] for k,p in enumerate(P)],[[(u,(z1-z0)*(1-v)/.644) for v in V] for u in U])
    rod('brass',(rod_[0],CL-.24,z1+.05),(rod_[1],CL-.24,z1+.05),.03,8); [tube('brass',[(x,CL-.24+.055*math.cos(t),z1+.035+.055*math.sin(t)) for t in np.linspace(0,2*pi,9)],.011,4,cap=False) for x in np.linspace(P[:,0].min()+.04,P[:,0].max()-.04,6)]
wave=lambda a,b,n,k=12: [(a+(b-a)*t,CL-.24+.085*math.sin(2*pi*n*t)) for t in np.linspace(0,1,n*k+1)]
# every sheet runs from port to starboard, so that its front looks into the room. Second room: pleats, and before them a flat fold with the cord; first room: two curtains whose cords meet, .09 ft apart
hang(wave(23.715,24.62,4),.10,6.60,(23.42,25.90),(1,0)); hang([(24.241,CL-.11),(24.30,CL-.105),(24.40,CL-.11),(24.52,CL-.125),(24.66,CL-.16)],.10,6.60,(24.4,24.42),(1,0))
hang(wave(27.831,28.51,3),.10,6.60,(26.0,28.86),(1,0)); hang(wave(27.456,27.745,1),.10,6.60,(26.0,26.02),(0,1)); hang(wave(20.42,21.30,4),.10,6.60,(20.34,23.32),(0,1)); [hang([(a+(b-a)*t,CL-.34-.012*math.sin(pi*t)) for t in np.linspace(0,1,6)],.10,6.60,(26.0,26.02),(0,0)) for a,b in((27.70,27.99),(23.41,23.80))]   # cloth behind the cords: in the photograph it is dark between them and beside the column
# ceiling: gilt beams with two rows of small stalactites, three feet apart; short square lanterns of white glass hang close behind every beam (photograph)
def beam(LB):
    quad('gstar',[(0,-.15,ZM),(LB,-.15,ZM),(LB,.15,ZM),(0,.15,ZM)],[(0,.1),(LB,.1),(LB,.4),(0,.4)]); n=round(LB/.123)
    for s in(-1,1):
        quad('gilt',[(0,s*.15,ZM),(LB,s*.15,ZM),(LB,s*.15,ZP),(0,s*.15,ZP)],[(0,0)]*4)
        for y0,y1,z0,z1 in((.15,.20,9.17,9.22),(.15,.27,9.30,ZP)): quad('gilt',[(0,s*y1,z0),(LB,s*y1,z0),(LB,s*y1,z1),(0,s*y1,z1)],[(0,0)]*4); quad('gilt',[(0,s*y0,z0),(LB,s*y0,z0),(LB,s*y1,z0),(0,s*y1,z0)],[(0,0)]*4)
        for z0,h,dd in((ZM,.24,.075),(9.20,.12,.10)):
            for i in range(n):
                x=(i+.5)*LB/n; a,b=.044,.022; y=s*.15; q=[(x-a,y+s*dd,z0+h),(x+a,y+s*dd,z0+h),(x+b,y+s*dd*.42,z0),(x-b,y+s*dd*.42,z0),(x-a,y,z0+h),(x+a,y,z0+h),(x+b,y,z0),(x-b,y,z0)]; add('gilt',q,[(0,1,2,3),(1,5,6,2),(4,0,3,7),(3,2,6,7)],[[(0,0)]*4]*4)
BY=[-25.81+3*k for k in range(12)]
for nb,x0,ys,k in(('beam',XB,BY[:4],3),('beamw',X0,BY[4:10],6),('beamf',XS_,BY[10:],4)): L=(AX-x0)/k; GRP[0]='i_'+nb; beam(L); GRP[0]='main'; put(nb,*[(AX-L*(j+1),y,0,0) for y in ys for j in range(k)])
GRP[0]='i_lamp'; rod('bronze',(0,0,0),(0,0,-.40),.020,6); lathe('bronze',[(.08,0),(.08,-.03),(.025,-.06)],(0,0,0),10); H_=.187   # square lantern, sides along the ship: white glass .31 ft wide and .29 high in a thin bronze cage, a shallow glass pyramid and a knob below
box('bronze',-.21,.21,-.21,.21,-.415,-.390); box('bronze',-.12,.12,-.12,.12,-.390,-.360,skip='-z'); box('lampg',-.153,.153,-.153,.153,-.72,-.428); [box('bronze',a*H_-.011,a*H_+.011,b*H_-.011,b*H_+.011,-.745,-.415,skip='-z,+z') for a in(-1,1) for b in(-1,1)]
for z in(-.50,-.745): [rod('bronze',(a*H_,b*H_,z),(c*H_,d*H_,z),.010,4) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
S4=[(-.15,-.15),(.15,-.15),(.15,.15),(-.15,.15)]; [add('lampg',[(*S4[i],-.752),(*S4[(i+1)%4],-.752),(0,0,-.87)],[(0,1,2)],[[(0,0)]*3]) for i in range(4)]; [rod('bronze',(a*H_,b*H_,-.745),(a*.02,b*.02,-.885),.011,4) for a in(-1,1) for b in(-1,1)]; ball('bronze',(0,0,-.905),.034,n=5,m=8); ball('bronze',(0,0,-.96),.018,n=4,m=6)
GRP[0]='main'; LQ=[(23.89,y-.46) for y in BY]+[(17.6,y-.46) for y in BY[4:10]]   # the row at 23.89 is in the photograph (five of them), the row over the port side is a guess
for x,y in LQ: put('lamp',(x,y,ZP,0)); lamp(x,y,ZP-.574,205,W2,.13)
# ---- furniture. Places and sizes: the photograph of Titanic's own room, read with the camera of 25 December (research/rooms/baths.md)
HW,RI=.965,.28   # couch: head at x 0, foot at x LC. The end rises steeply and is turned over at the top (photograph)
def couch(g,LC):
    GRP[0]=g; ZV,ZR,y1=1.15,.97,HW-.14; X3=(.22,LC/2,LC-.115); BR=[(0,0),(.40,0),(.39,-.05),(.29,-.07),(.22,-.13),(.13,-.15),(.07,-.25),(0,-.25)]
    for x in X3:
        for y in(-y1,y1): [rect('cleg',F_,a_-.11,a_+.11,u*ZR,v*ZR,0.,uv=(0,1,u,v)) for u,v in((0,.22),(.22,.6),(.6,1)) for F_,a_ in((WY(y+.11,1),x),(WY(y-.11,-1),x),(WX(x+.11,1),y),(WX(x-.11,-1),y))]
    br=lambda F,u,s:poly('crail',F,[(u+s*a,ZR+b) for a,b in(BR if s>0 else BR[::-1])],-.012,uvf=lambda p,q:(2*p,(q-ZR)/.16))   # small fretted brackets beside the legs, no arch
    for s in(-1,1): [br(WY(s*(HW-.03),s),x+t*.11,t) for x in X3 for t in(-1,1) if 0<x+t*.4<LC]
    [br(WX(LC-.005,1),-t*(y1-.11),t) for t in(-1,1)]
    [quad('crail',[(0,s*(HW-.03),ZR),(LC,s*(HW-.03),ZR),(LC,s*(HW-.03),ZV),(0,s*(HW-.03),ZV)][::s],[(0,0),(2*LC,0),(2*LC,1),(0,1)][::s]) for s in(1,-1)]; [quad('crail',[(x_,-HW+.03,ZR),(x_,HW-.03,ZR),(x_,HW-.03,ZV),(x_,-HW+.03,ZV)][::d_],[(0,0),(4*HW-.12,0),(4*HW-.12,1),(0,1)][::d_]) for x_,d_ in((LC,1),(0,-1))]
    quad('teakd',[(0,-HW+.03,ZR),(LC,-HW+.03,ZR),(LC,HW-.03,ZR),(0,HW-.03,ZR)],[(0,0)]*4); quad('teakd',[(0,-HW,ZV),(LC+.02,-HW,ZV),(LC+.02,HW,ZV),(0,HW,ZV)],[(0,0)]*4)
    T=[(LC+.02,1.445),(LC+.02-RI,1.455),(LC-1.4,1.46),(LC-2.7,1.46),(LC-3.9,1.46)]+[tuple(q) for q in crom([(1.55,1.46),(1.10,1.50),(.76,1.70),(.55,2.00),(.455,2.22)],3)]+[(.36,2.51)]   # upper side, foot to head
    B=[(LC+.02,ZV),(LC+.02-RI,ZV),(LC-1.4,ZV),(LC-2.7,ZV),(LC-3.9,ZV)]+[tuple(q) for q in crom([(1.55,ZV),(1.02,ZV+.02),(.58,1.36),(.30,1.74),(.19,1.97)],3)]+[(.10,2.16)]; E=[T[-1],(.31,2.55),(.20,2.57),(.02,2.545),(0.,2.40),(0.,2.22),(.05,2.21),B[-1]]; n=len(T); sl=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(T),axis=0),axis=1))]; sh=6.52-LC; YC=[-HW,-HW+.12,-HW+.25,-.45,-.15,.15,.45,HW-.25,HW-.12,HW]
    for s in(-1,1):
        for i in range(n-1):
            m_=lambda j,t:(B[j][0]*(1-t)+T[j][0]*t,s*HW,B[j][1]*(1-t)+T[j][1]*t); [quad('val',[m_(i,t),m_(i+1,t),m_(i+1,t+.5),m_(i,t+.5)][::s],[(sl[i]/1.83,t),(sl[i+1]/1.83,t),(sl[i+1]/1.83,t+.5),(sl[i]/1.83,t+.5)][::s]) for t in(0,.5)]   # in two halves: a corner inside the edge cord gets no light
        add('val',[(a,s*HW,b) for a,b in E],[tuple(range(8))[::-s]],[[((sl[-1]+.36-a)/1.83,.1+(b-2.1)/.6) for a,b in E]])
        tube('linen',[(a,s*HW,b) for a,b in T],.022,5); tube('linen',[(a,s*HW,b) for a,b in B+E[::-1]],.018,5); add('teakt',[(a,s*(HW-.04),b) for a,b in B[4:]]+[(0,s*(HW-.04),ZV)],[tuple(range(n-3))[::-s]],[[(a/4,b/4) for a,b in B[4:]]+[(0,.28)]])
    for p_,q_,d_ in((0,5,0.),(5,n-1,sh)): grid('ctop',[[(T[i][0],y,T[i][1]+.045*(1-abs(y/HW)**4)*(0 if i in(0,n-1) else .5 if i==1 else 1)) for y in YC] for i in range(p_,q_+1)],[[((y+HW)/(2*HW),(sl[i]+d_)/7.7) for y in YC] for i in range(p_,q_+1)])   # one cloth with its woven border (tex_couch.py); the shorter port couch leaves out a piece of the plain middle
    quad('vale',[(LC+.02,-HW,ZV),(LC+.02,HW,ZV),(LC+.02,HW,1.445),(LC+.02,-HW,1.445)],[(0,0),(1,0),(1,1),(0,1)]); [tube('linen',[(LC+.02,-HW,z),(LC+.02,HW,z)],.022,5) for z in(ZV,1.445)]; tube('linen',[(.36,-HW,2.51),(.36,HW,2.51)],.022,5)
    grid('ctop',[[(a,y,b) for y in(-HW,-.32,.32,HW)] for a,b in E],[[((y+HW)/(2*HW),(sl[-1]+sh+l_)/7.7) for y in(-HW,-.32,.32,HW)] for l_ in np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(E),axis=0),axis=1))]]); quad('teakd',[(.10,-HW,2.16),(.10,HW,2.16),(0,HW,ZV),(0,-HW,ZV)],[(0,0)]*4)
couch('i_couch',6.52); couch('i_couchp',5.51); GRP[0]='i_bolster'; e_=np.linspace(0,pi/2,7); tube('linen',[(0,v,0) for v in np.r_[-.95+.26*(1-np.cos(e_)),.95-.26*(1-np.cos(e_[::-1]))]],[max(.03,.357*math.sin(a)) for a in np.r_[e_,e_[::-1]]],22); GRP[0]='main'
CO=[(28.78,-2.20,0,179.8),(28.78,-6.86,0,180.54),(28.78,-12.36,0,178.75)]; CP=[(13.25,-11.68,0,-.83),(13.25,-6.50,0,.6)]; put('couch',*CO); put('couchp',*CP)   # the foot of the port couches is measured; their head would stand .9 ft behind the port wall of the plan, so they are shorter
put('bolster',(27.62,-1.80,1.787,3),(27.69,-7.14,1.787,6),(27.40,-12.28,1.787,0),(14.42,-11.66,1.787,-2),(14.36,-6.46,1.787,4))
for g_,l_ in(('couch',6.52),('couchp',5.51)): solid(g_,[(0,l_,-HW,HW,0,1.5),(0,1.7,-HW,HW,1.4,2.5)])
GRP[0]='i_table'; R_,LF=.62,2*.62*math.sin(pi/8); lathe('teakd',[(0,1.80),(R_-.01,1.80),(R_+.02,1.88),(R_+.10,1.915),(.93,1.935),(.95,1.945),(.95,1.975),(.935,1.985),(0,1.985)],(0,0,0),8)   # plain polished top, 1.9 ft over the corners (photograph); sides: tex_table.py
for i in range(8):
    F,l,*_=edge((R_*math.cos((i+1)*pi/4),R_*math.sin((i+1)*pi/4)),(R_*math.cos(i*pi/4),R_*math.sin(i*pi/4))); H_=l/2; around('tside',F,[(H_-.125,0),(H_+.125,0)]+[(H_+a,b) for a,b in((.125,.55),(.125,.93),(.105,.99),(.052,1.045),(0,1.11),(-.052,1.045),(-.105,.99),(-.125,.93),(-.125,.55))],0,l,0,1.80,0.,sc=(l,1.80)); quad('dark',[F(H_-.19,0,-.10),F(H_+.19,0,-.10),F(H_+.19,1.14,-.10),F(H_-.19,1.14,-.10)],[(0,0)]*4)
GRP[0]='main'; TB=[(27.55,-4.55,8),(27.62,-9.73,27),(27.80,-14.76,20),(14.07,-14.3,30),(21.08,6.45,50)]; put('table',*[(x,y,0,t) for x,y,t in TB]); solid('table',[(-.8,.8,-.8,.8,0,2.)])
def coffee(x,y,z,t=0.):
    r=lambda a,b:(x+a*math.cos(t)-b*math.sin(t),y+a*math.sin(t)+b*math.cos(t)); q=r(0,.16); lathe('copper',[(0,0),(.15,0),(.16,.02),(.09,.06),(.13,.14),(.15,.23),(.11,.36),(.055,.47),(.045,.56),(.08,.59),(.05,.62),(.02,.72),(0,.74)],(*q,z),14); tube('copper',crom([(*r(.11,.16),z+.19),(*r(.25,.16),z+.28),(*r(.30,.16),z+.48),(*r(.36,.16),z+.55)],4),.022,6); tube('copper',crom([(*r(-.06,.16),z+.53),(*r(-.22,.16),z+.45),(*r(-.20,.16),z+.26),(*r(-.13,.16),z+.20)],4),.018,6)
    for a,b in((.22,-.16),(-.16,-.20)): q=r(a,b); lathe('rail',[(0,.012),(.05,.012),(.08,.08),(.085,.12),(.07,.115),(.045,.04)],(*q,z),10); lathe('copper',[(0,0),(.12,0),(.135,.018),(0,.012)],(*q,z),12)
coffee(27.55,-4.55,1.985,.6); coffee(14.07,-14.3,1.985,2.6); boxF=lambda m,x,y,t,a,b,z0,z1:(lambda c,s:[quad(m,[(x+p*c-q*s,y+p*s+q*c,z) for p,q,z in f],[(0,0)]*4) for f in([(-a,-b,z1),(a,-b,z1),(a,b,z1),(-a,b,z1)],[(-a,-b,z0),(a,-b,z0),(a,-b,z1),(-a,-b,z1)],[(a,-b,z0),(a,b,z0),(a,b,z1),(a,-b,z1)],[(a,b,z0),(-a,b,z0),(-a,b,z1),(a,b,z1)],[(-a,b,z0),(-a,-b,z0),(-a,-b,z1),(-a,b,z1)])])(math.cos(t),math.sin(t))
boxF('leath',21.04,6.42,.4,.26,.18,1.984,2.07); boxF('linen',21.04,6.42,.4,.25,.17,1.995,2.06)
def plank(x,p,q,a,b):   # a board from p to q (length, height), half as thick as a, half as deep as b
    d=np.array(q,float)-p; d/=np.linalg.norm(d); n=np.array([-d[1],d[0]])*b; C_=[tuple(np.array(e)+k*n) for e in(p,q) for k in(-1,1)]; V=[(x+i*a,*c) for i in(-1,1) for c in C_]; [quad('teakt',[V[i] for i in f],[(0,0),(.12,0),(.12,L_),(0,L_)]) for L_ in(.7,) for f in((0,1,3,2),(4,6,7,5),(0,2,6,4),(1,5,7,3),(0,4,5,1),(2,3,7,6))]
def bent(x,P,a,b):   # the same along a bent line P; every piece has its own faces, so that a dark place behind the sling does not darken the free end
    P=np.array(P,float); T_=np.gradient(P,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.c_[-T_[:,1],T_[:,0]]*b; at=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]/3.5
    R_4=[[(x-a,*(p-n)),(x+a,*(p-n)),(x+a,*(p+n)),(x-a,*(p+n))] for p,n in zip(P,N_)]
    for A_,B_,u0,u1 in zip(R_4[:-1],R_4[1:],at[:-1],at[1:]): [quad('teakt',[A_[(i+1)%4],A_[i],B_[i],B_[(i+1)%4]],[(.12,u0),(0,u0),(0,u1),(.12,u1)]) for i in range(4)]
    quad('teakt',R_4[0],[(0,0),(.05,0),(.05,.05),(0,.05)])
GRP[0]='i_cchair'; w=.725   # folding chair, one shape fitted to the two chairs of the photograph: a plain sling, the cover with the double line over it, steep back posts, curled arms on short struts that lean back, front legs that lean forward. Sitter looks along +y
for s in(-1,1):
    bent(s*.77,[(-1.753,2.469),(-1.648,2.27),(-1.36,1.76),(-1.043,1.221),(-.665,.62),(-.256,-.01)],.045,.063); plank(s*.77,(.585,1.16),(.985,.0),.045,.062); tube('teakt',[(s*(w-.06),1.10,1.10),(s*(w-.06),.62,1.04),(s*(w-.06),-1.30,.04)],.050,7)
    AR=[(-1.29,1.75,.055),(-.95,1.61,.072),(-.62,1.55,.088),(-.28,1.54,.090),(.10,1.585,.088),(.45,1.65,.088),(.78,1.70,.090),(.97,1.69,.092),(1.06,1.62,.090),(1.04,1.55,.082),(.95,1.54,.066)]; Q_=crom([(s*.84,a_,b_) for a_,b_,_ in AR],4); tube('teakt',Q_,np.interp(np.linspace(0,1,len(Q_)),np.linspace(0,1,len(AR)),[r_ for *_,r_ in AR]).tolist(),9); tube('teakt',[(s*.84,.79,1.66),(s*.835,.68,1.32),(s*.81,.62,1.06)],[.098,.088,.075],8)
for a,b,r in((-1.30,.09,.038),(-.28,.12,.038),(.915,.20,.038),(.62,1.05,.045),(1.10,1.10,.05),(-1.66,2.41,.045)): rod('teakt',(-w-.04,a,b),(w+.04,a,b),r,7)
rod('sail',(-w+.02,1.10,1.10),(w-.02,1.10,1.10),.098,10); rod('sail',(-w+.02,-1.63,2.395),(w-.02,-1.63,2.395),.060,10)
def cloth_(P,X,sag,uv): c=crom(P,3); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]; L_/=L_[-1]; grid('canvas',[[(x,a,b-sag*(1-(x/w)**2)*math.sin(pi*t)) for x in X] for (a,b),t in zip(c,L_)],[[uv(x,1-t) for x in X] for t in L_])
cloth_([(-1.60,2.42),(-1.38,2.13),(-1.23,1.96),(-.98,1.72),(-.65,1.46),(-.17,1.22),(.30,1.11),(.75,1.09),(1.08,1.15)],[-.745,-.40,0.,.40,.745],.04,lambda x,t:(.5+.40*x,.12+.76*t)); GRP[0]='i_ccover'   # the sling: plain part of the same cloth. The cover is a piece of its own with another chair first in its list: the thin cloth lets light through to the sling, the light measured under it does not
cloth_([(-1.60,2.452),(-1.30,2.14),(-.95,1.87),(-.55,1.63),(-.10,1.43),(.40,1.265),(.80,1.215),(1.10,1.202)],[-w,-.575,-.30,0.,.30,.645,w],.06,lambda x,t:(float(np.interp(x,[-w,-.575,.645,w],[0,.0791,.9209,1])),t)); GRP[0]='main'
def chair_(x,y,d): c,s=math.cos(math.radians(d)),math.sin(math.radians(d)); return (x-1.10*c,y-1.10*s,0,d-90)   # x, y: middle of the front rail; d: where the sitter looks, 0 to starboard, 90 to the bow
CH=[chair_(23.44,-9.49,175.1),chair_(23.74,-14.33,151.9),chair_(23.23,-4.30,176),chair_(17.25,-8.94,1)]; CH+=[(19.10,5.75,0,188),(23.12,5.75,0,174),(26.6,5.95,0,162),(26.85,.95,0,94)]; put('cchair',*CH); put('ccover',CH[2],*CH[:2],*CH[3:]); solid('cchair',[(-.90,.90,-1.75,1.2,0,1.6)])   # the first four stand where the photograph has them
# weighing machine with a chair (plan): form a guess. The plan puts it at y .0 to 1.6 when scaled from the after wall, 1.7 to 3.3 from the forward wall; here .75 to 2.35, which leaves 1.9 ft of way past the third couch
box('teakt',19.6,22.5,.75,2.35,0,.34); box('brass',19.56,22.54,.71,2.39,.30,.36); box('teakt',19.85,21.25,.90,2.20,1.40,1.55); box('leath',19.90,21.20,.96,2.14,1.55,1.68); [rod('teakt',(x,y,.34),(x,y,1.42),.06,8) for x in(19.95,21.15) for y in(1.00,2.10)]; [rod('teakt',(x,2.15,1.5),(x,2.32,3.45),.055,8) for x in(19.95,21.15)]; box('leath',19.98,21.12,2.18,2.26,1.95,3.30); rod('teakt',(19.9,2.31,3.45),(21.2,2.31,3.45),.07,8); [tube('teakt',crom([(x,2.20,2.45),(x,1.50,2.5),(x,1.05,2.4),(x,1.02,1.5)],4),.05,7) for x in(19.93,21.17)]
box('teakt',21.75,22.25,1.30,1.80,.34,3.3); rod('brass',(22.0,1.55,3.3),(22.0,1.55,4.35),.06,10); box('brass',21.90,22.10,.55,2.35,4.30,4.42); lathe('brass',[(0,0),(.16,0),(.16,.12),(0,.14)],(22.0,.95,4.08),14); lathe('brass',[(0,0),(.20,0),(.20,.10),(.05,.14),(0,.14)],(22.0,2.20,3.95),14); SOLID.append((19.6,22.5,.75,2.35,0,3.4,(0,0,0,0)))
# dressing table under the third screen (photograph): white cloth to the wall with nothing on it but a folded towel, box with three drawers, tilting eight sided mirror between two slender dark posts
dy,DL=-19.50,2.55; FD_=WX(27.12,-1); box('teakt',27.04,28.76,-21.66,dy+DL,2.41,2.51); box('teakt',27.04,28.39,dy-DL,-21.66,2.41,2.51,skip='+y'); box('linen',27.07,28.37,-20.80,dy+DL-.04,2.51,2.545)
for a,b in((dy-DL+.06,dy-.95),(dy+.95,dy+DL-.06)): box('teak',27.12,28.72 if a>-21 else 28.37,a,b,.22,2.41); [(frame('teakt',FD_,a+.07,b-.07,z0,z0+.60,[(0,0),(0,.035),(.05,.035),(.07,.01)]),rect('star',FD_,a+.15,b-.15,z0+.08,z0+.52,.012,uv=(0,(b-a-.3)/.99,.03,.47)),ball('brass',FD_((a+b)/2,z0+.30,.06),.045,n=5,m=8)) for z0 in(.32,.99,1.66)]; [ball('teakd',(X,Y,.11),.11,n=5,m=8) for X in(27.27,28.24) for Y in(a+.13,b-.13)]
P=[(dy-.87,1.72),(dy+.87,1.72)]+[(dy+x,1.72+y) for x,y in cusp(.87,.45,7,5,.16)]; around('star',FD_,P,dy-.95,dy+.95,1.72,2.41,0.,sc=(1,1)); BX=(-20.37,-19.64,-18.18,-17.49); box('teakt',27.99,28.74,BX[0],BX[3],2.51,2.89); [(frame('teakt',WX(27.99,-1),a+.03,b-.03,2.585,2.855,[(0,0),(0,.02),(.03,.02),(.04,0)]),ball('brass',(27.96,(a+b)/2,2.72),.026,n=4,m=6)) for a,b in zip(BX,BX[1:])]
my,mz,mx=-18.995,4.177,28.38; T_=lambda u,v,d:(mx-d+(v-mz)*.11,u,v); K_c=[(-.09,-.06),(-.06,-.09),(.06,-.09),(.09,-.06),(.09,.06),(.06,.09),(-.06,.09),(-.09,.06)]
for s in(-1,1):
    Y_=my+s*1.075; [quad('teakd',[(mx+a,Y_+b,z0),(mx+c,Y_+d,z0),(mx+c,Y_+d,z1),(mx+a,Y_+b,z1)],[(0,z0),(.1,z0),(.1,z1),(0,z1)]) for (a,b),(c,d) in zip(K_c,K_c[1:]+K_c[:1]) for z0,z1 in((2.89,3.11),(3.11,4.1),(4.1,5.10),(5.10,5.155)) if abs(a-c)*abs(b-d)<1e-6 or z1-z0<.5]; [quad('pearl',[(mx+a,Y_+b,z0),(mx+c,Y_+d,z0),(mx+c,Y_+d,z1),(mx+a,Y_+b,z1)],[(0,0)]*4) for (a,b),(c,d) in zip(K_c,K_c[1:]+K_c[:1]) for z0,z1 in((3.11,4.1),(4.1,5.10)) if abs(a-c)*abs(b-d)>1e-6]   # pale line down each cut corner, short of both ends
    [rect('crail',F_,a_-.013,a_+.013,3.10,5.09,.003,sc=(.5,.0749),off=(0,.173-(a_-.013)/.0749),turn=True) for F_,a_ in((WX(mx-.09,-1),Y_),(WX(mx+.09,1),Y_),(WY(Y_+.09,1),mx),(WY(Y_-.09,-1),mx))]; ubox('teakd',mx-.108,mx+.108,Y_-.108,Y_+.108,5.155,5.205,1.,(0,1),True); lathe('teakd',[(.075,0),(.05,.03),(.05,.05)],(mx,Y_,5.205),10); ball('teakd',(mx,Y_,5.325),.098,n=8,m=12)
P=[(my+a*.785,mz+b*1.155) for a,b in((-.503,-1),(.503,-1),(1,-.581),(1,.581),(.503,1),(-.503,1),(-1,.581),(-1,-.581))]; poly('mirror',T_,P,.0); ring('teakt',T_,P,[(-.12,-.04),(-.12,.04),(-.07,.06),(-.02,.05),(0,.012)]); poly('teakt',T_,[(my+(a-my)*1.15,mz+(b-mz)*1.10) for a,b in P],-.045); [rod('brass',(mx,my+s*.88,mz),(mx,my+s*.99,mz),.03,6) for s in(-1,1)]
[boxF('towel',27.72,-20.06,.12+k*.05,.125-k*.008,.19-k*.01,2.546+k*.047,2.591+k*.047) for k in(0,1)]; SOLID.append((27.05,28.8,dy-DL,dy+DL,0,3.,(0,0,0,0)))
portal(WY(3.43,-1),MD[0],MD[1],6.5,'deckF3'); portal(WY(-18.97,1),KD[0],KD[1],6.5,'deckF3')
# ================= LOBBY AND PASSAGE (finish of the passages round them, a guess)
LB_=[(29.3,2.3),(33.2,2.3),(33.2,YF),(29.3,YF)]; PS=[(29.3,YA),(32.3,YA),(32.3,1.95),(29.3,1.95)]; HL=8.4; AR=(30.8,2.3,2.5,6.7)
def plain(R_,h):   # white boards with cover strips, teak rail
    for F,L,hs in R_:
        for a,b in segs(L,hs,.30): slab('teakt',F,a,b,0,.42,0,.05); slab('teakt',F,a,b,3.05,3.30,0,.10); slab('whitet',F,a,b,h-.30,h,0,.09); n=max(1,round((b-a)/2.7)); [slab('whitet',F,u-.06,u+.06,.42,3.05,0,.035) or slab('whitet',F,u-.06,u+.06,3.30,h-.30,0,.035) for u in np.linspace(a,b,n+1)[1:-1]]
plain(shell(LB_,HL,[(X1+.4,3.9,2.45,6.5),(31.2,YF,3.,6.5),AR]),HL); plain(shell(PS,HL,[(30.8,YA,2.6,6.6),(32.3,-13.,2.6,6.6),(32.3,-23.4,2.6,6.6),(32.3,.70,2.2,6.6),(30.8,1.95,2.5,6.7)]),HL)
for r in((29.3,33.2,2.3,YF),(29.3,32.3,YA,1.95)): fl('lino',*r,sc=4.); ce('white',*r,z=HL)
frame('teakt',WX(29.3,1),2.675,5.125,0,6.5,CASE); way((30.8,1.95),(30.8,2.3),2.5,6.7,fl_='lino'); F=WY(YF,-1); jamb('whitet',F,29.7,32.7,0,6.5,0,-.32); frame('whitet',F,29.7,32.7,0,6.5,[(-.34,0),(-.34,.10),(-.02,.10),(0,.07),(0,0)]); rivets('whitet',F,[(x,z) for x in(29.52,32.88) for z in np.arange(.3,6.7,.42)],.035,.10); fl('lino',29.7,32.7,YF,YF+.32,.002,4.); portal(WY(YF+.30,-1),29.7,32.7,6.5,'deckF2',kind='open')
for x,y,e in((31.2,5.2,95),(30.8,-3.5,95),(30.8,-10.5,95),(30.8,-18.,95),(30.8,-25.,95)): light(x,y,HL,e,W2)
# openings with curtains (drawn as waved lines on the plan)
way((30.8,YA),(30.8,-28.4),2.6,6.6,'teakt'); drape((29.62,-28.1),(30.55,-28.1),.10,6.35,5,.09,rodto=(32.08,-28.1))
for y in(-13.,-23.4): way((32.3,y),(32.7,y),2.6,6.6,'teakt'); drape((32.5,y-1.18),(32.5,y-.28),.10,6.35,5,.09,rodto=(32.5,y+1.28))
way((32.3,.70),(33.55,.70),2.2,6.6,'teakt','lino'); drape((32.9,-.28),(32.9,.42),.10,6.35,4,.09,rodto=(32.9,1.78)); way((35.7,-42.7),(35.7,-43.1),2.8,6.6,'teakt'); drape((34.42,-42.9),(35.4,-42.9),.10,6.35,5,.09,rodto=(37.08,-42.9))
# ================= SHAMPOOING ROOMS: painted steel, marble slab, needle shower, basin (after Olympic's blade douche, 1911)
S1_=[(32.7,-17.2),(45.4,-17.2),(45.4,-6.9),(37.75,-6.9),(37.75,-9.85),(32.7,-9.85)]; S2_=[(32.7,YA),(45.4,YA),(45.4,-17.6),(32.7,-17.6)]; shell(S1_,HP,[(32.7,-13.,2.6,6.6)]); shell(S2_,HP,[(32.7,-23.4,2.6,6.6)])
for r in((32.7,45.4,-17.2,-9.85),(37.75,45.4,-9.85,-6.9),(32.7,45.4,YA,-17.6)): fl('oct',*r,sc=OC); ce('white',*r,z=HP)
put('frame',*[(45.4,y,0,0) for y in(-24.8,-21.8,-18.8,-15.8,-12.8,-9.8)]); put('port',*[(45.4,y,5.6,0) for y in(-26.3,-20.3,-14.3,-8.3)]); [lamp(44.7,y,5.6,70,(.78,.88,1.),1.1,'AREA',h=1.1,to=(36,y,1.5)) for y in(-26.3,-20.3,-14.3,-8.3)]
for y in(-24.8,-21.8,-18.8,-15.8,-12.8): lbox('whitet',32.7,45.4,y-.035,y+.035,9.42,HP,skip='+z,-z,-x,+x'); lbox('whitet',32.7,45.4,y-.035,y+.25,9.36,9.42,skip='-x,+x')
for x in(35.4,38.6,41.8): stiff(x,-17.6,0,10.); stiff(x,-17.2,180,10.); stiff(x,YA,180,10.)
GRP[0]='i_slab'; o=[(-2.8,-1.),(2.8,-1.),(2.8,1.),(-2.8,1.)]; ubox('marblet',-2.8,2.8,-1.,1.,2.30,2.62,3.,(0,.1)); C=lambda k:[(x*(1-k/2.8),y*(1-k)) for x,y in o]
for a,b,z0,z1 in((0.,.12,2.62,2.62),(.12,.20,2.62,2.52)): [quad('marblet',[(*C(a)[i],z0),(*C(a)[(i+1)%4],z0),(*C(b)[(i+1)%4],z1),(*C(b)[i],z1)],[(0,0),(1,0),(1,.05),(0,.05)]) for i in range(4)]
quad('marblet',[(*p,2.52) for p in C(.20)],[(p[0]/3,p[1]/3) for p in C(.20)]); quad('marblet',[(*p,2.30) for p in o],[(p[0]/3,p[1]/3) for p in o]); [box('marblet',x-.16,x+.16,-.78,.78,0,2.30) for x in(-1.9,1.9)]; box('teakt',2.0,2.5,-.55,.55,2.55,2.78); GRP[0]='i_blade'
rod('nickel',(-2.6,0,6.7),(2.4,0,6.7),.065,9); [rod('nickel',(x,0,6.7),(x,0,9.4),.045,7) for x in(-2.4,2.2)]
for x in(-1.9,-.95,0.,.95,1.9): lathe('nickel',[(.09,-.10),(.10,0),(.09,.10)],(x,0,6.7),10); rod('nickel',(x,0,6.62),(x,0,6.38),.04,7); quad('nickel',[(x-.05,0,6.40),(x+.05,0,6.40),(x+.24,0,6.10),(x-.24,0,6.10)],[(0,0)]*4); quad('nickel',[(x+.05,.05,6.40),(x-.05,.05,6.40),(x-.24,.03,6.10),(x+.24,.03,6.10)],[(0,0)]*4); rod('brass',(x,0,6.52),(x,.16,6.52),.018,5)
GRP[0]='i_needle'; box('marblet',-1.7,1.7,-1.7,1.7,0,.28); quad('dark',[(-.16,-.16,.283),(.16,-.16,.283),(.16,.16,.283),(-.16,.16,.283)],[(0,0)]*4)
for a in(.9,2.0,3.14,4.28,5.38): rod('nickel',(1.32*math.cos(a),1.32*math.sin(a),.28),(1.32*math.cos(a),1.32*math.sin(a),6.5),.05,7)
for z in(1.1,1.9,2.7,3.5,4.3,5.1,5.9): tube('nickel',[(1.25*math.cos(a),1.25*math.sin(a),z) for a in np.linspace(.85,5.43,25)],.036,6)
tube('nickel',crom([(-1.32,0,6.5),(-1.25,0,7.0),(-.5,0,7.2),(0,0,7.0)],5),.055,8); lathe('nickel',[(.06,.12),(.12,.06),(.48,.0),(.48,-.05),(0,-.06)],(0,0,6.88),20); [lathe('brass',[(0,0),(.13,0),(.13,.05),(0,.09)],(-1.55,q,3.6),10) for q in(-.4,.4)]
GRP[0]='i_basin'; box('marblet',-.85,.85,-1.1,0,2.42,2.62); lathe('marblet',[(.55,.0),(.50,-.10),(.30,-.30),(0,-.36)],(0,-.55,2.625),20); rect('marblet',WY(0,-1),-.85,.85,2.62,3.5,.06); [tube('nickel',[(q,-.12,2.62),(q,-.12,3.0),(q,-.38,3.05),(q,-.40,2.96)],.032,6) for q in(-.3,.3)]; [tube('iron',crom([(q,-.05,1.5),(q,-.5,1.8),(q,-.95,2.40)],4),.05,6) for q in(-.6,.6)]; rect('mirror',WY(0,-1),-.55,.55,4.2,5.8,.05); frame('whitet',WY(0,-1),-.55,.55,4.2,5.8,[(-.08,0),(-.08,.06),(0,.06),(0,.04)]); GRP[0]='i_hose'
lathe('nickel',[(.34,0),(.34,.05),(.10,.12),(.04,.2),(.04,4.4),(.09,4.45),(0,4.5)],(0,0,0),12); tube('leath',[(.42*math.cos(t),.05+.055*t/pi,3.95+.42*math.sin(t)) for t in np.linspace(0,6*pi,58)],.045,6); tube('nickel',[(-.42,.38,3.95),(-.42,.40,3.5),(-.40,.40,3.2)],[.04,.045,.06],8); GRP[0]='main'
put('slab',(41.8,-8.75,0,0),(41.8,-19.55,0,0)); put('blade',(41.8,-8.75,0,0),(41.8,-19.55,0,0)); put('needle',(42.9,-15.35,0,180),(42.9,-25.9,0,180)); put('basin',(37.75,-8.55,0,90),(37.5,-17.6,0,0)); put('hose',(38.6,-16.4,0,20),(38.4,-26.9,0,20)); solid('slab',[(-2.8,2.8,-1,1,0,2.6)]); solid('needle',[(-1.4,-1.2,-1.,1.,0,6.),(-1.,.9,1.2,1.35,0,6.),(-1.,.9,-1.35,-1.2,0,6.)]); solid('basin',[(-.85,.85,-1.1,0,1.5,2.7)]); solid('hose',[(-.3,.3,-.3,.3,0,4.4)])
for y0,y1,x in((-17.15,-16.85,34.0),(-27.7,-27.4,34.0)): box('teakt',x,x+3.2,y0,y1,1.35,1.48); [box('teakt',u,u+.1,y0,y1,0,1.35) for u in(x+.1,x+3.)]
for x,y,e in((36.2,-14.3,165),(41.8,-11.3,190),(36.2,-23.3,165),(41.8,-23.3,190)): light(x,y,HP if y!=-11.3 else HP,e)
# ================= ELECTRIC BATH: panelled couch, hinged hood with rows of lamps, arc lamps at the corners (The Shipbuilder, Figs. 132 and 133)
EB=[(33.55,-.5),(45.3,-.5),(45.3,YF),(33.55,YF)]; plain(shell(EB,HP,[(33.55,.70,2.2,6.6)]),HP); fl('oct',33.55,45.3,-.5,YF,sc=OC); ce('white',33.55,45.3,-.5,YF,z=HP); put('frame',(45.3,2.2,0,0),(45.3,5.2,0,0)); put('port',(45.3,.7,5.6,0),(45.3,6.7,5.6,0)); [lamp(44.6,y,5.6,60,(.78,.88,1.),1.1,'AREA',h=1.1,to=(36,y,1.5)) for y in(.7,6.7)]
for y in(2.2,5.2): lbox('whitet',33.55,45.3,y-.035,y+.035,9.42,HP,skip='+z,-z,-x,+x'); lbox('whitet',33.55,45.3,y-.035,y+.25,9.36,9.42,skip='-x,+x')
ex0,ex1,ey0,ey1=36.9,42.1,2.35,4.75; box('teakt',ex0,ex1,ey0,ey1,.95,2.0,skip='-z'); box('teakt',ex0-.06,ex1+.06,ey0-.06,ey1+.06,1.92,2.04); box('leath',ex0+.08,ex1-.08,ey0+.08,ey1-.08,2.04,2.17)
for F,a,b in((WY(ey0,-1),ex0,ex1),(WY(ey1,1),ex0,ex1)): c=(a+b)/2; [frame('teakt',F,p,q,1.08,1.82,RB) for p,q in((a+.2,c-.1),(c+.1,b-.2))]; P=[(a+.35,.55),(b-.35,.55)]+[(c+x,.55+y) for x,y in cusp((b-a)/2-.35,.34,5,8,.10)]; around('teakt',F,P,a,b,.55,.95,0.)
for F in(WX(ex0,-1),WX(ex1,1)): frame('teakt',F,ey0+.2,ey1-.2,1.08,1.82,RB)
for x in(ex0+.12,ex1-.12):
    for y in(ey0+.12,ey1-.12): s,t=(1 if x>39 else -1),(1 if y>3.5 else -1); tube('teakt',[(x,y,1.0),(x,y,.55),(x+s*.03,y+t*.03,.22),(x+s*.13,y+t*.13,0)],[.12,.12,.10,.11],8)
    rod('teakt',(x,ey0+.12,.42),(x,ey1-.12,.42),.05,7)
rod('teakt',(ex0+.12,3.55,.42),(ex1-.12,3.55,.42),.05,7); H=lambda x,t:(lambda y,z,p:(x,ey1+y*math.cos(p)-z*math.sin(p),2.04+y*math.sin(p)+z*math.cos(p)))(-1.2+1.2*math.cos(t),1.35*max(math.sin(t),0)**.6,-math.radians(100)); T=np.linspace(0,pi,19); Hx=np.linspace(ex0+.5,ex1,8)
for m,k in(('whitet',1.),('leath',1.035)): grid(m,[[tuple(np.array(H(x,pi/2))*0+np.array(H(x,t))+(np.array(H(x,t))-np.array(H(x,0))*.5-np.array(H(x,pi))*.5)*(k-1)) for t in T] for x in Hx],[[(x/2,t/2) for t in T] for x in Hx])
tube('teakt',[H(ex0+.5,t) for t in T],.05,6); tube('teakt',[H(ex1,t) for t in T],.05,6); [rod('teakt',H(ex0+.5,t),H(ex1,t),.05,6) for t in(0,pi)]; add('whitet',[H(ex1-.02,t) for t in T],[tuple(range(19))],[[(0,0)]*19]); add('leath',[H(ex1+.03,t) for t in T],[tuple(range(19))],[[(0,0)]*19])
for i in range(5):
    for t in np.linspace(.42,2.72,5): p,q=np.array(H(ex0+1.05+.86*i,t)),(np.array(H(ex0+1.05+.86*i,0))+np.array(H(ex0+1.05+.86*i,pi)))/2; n=(q-p)/np.linalg.norm(q-p); rod('brass',tuple(p),tuple(p+n*.10),.05,8); ball('bulb',tuple(p+n*.19),.095,n=6,m=8)
q=[(ex0-.06,2.04),(ex0-1.25,2.85)]; add('teakt',[(q[0][0],ey0+.3,q[0][1]),(q[0][0],ey1-.3,q[0][1]),(q[1][0],ey1-.3,q[1][1]),(q[1][0],ey0+.3,q[1][1])],[(0,1,2,3)],[[(0,0),(.5,0),(.5,.7),(0,.7)]]); add('leath',[(q[0][0],ey0+.38,q[0][1]+.10),(q[0][0],ey1-.38,q[0][1]+.10),(q[1][0]+.05,ey1-.38,q[1][1]+.10),(q[1][0]+.05,ey0+.38,q[1][1]+.10)],[(3,2,1,0)],[[(0,0)]*4]); tube('leath',[(ex0-.75,y,2.80) for y in np.linspace(ey0+.45,ey1-.45,9)],[.05,.15,.19,.2,.2,.2,.19,.15,.05],10); [rod('teakt',(ex0-1.2,y,2.82),(ex0-.05,y,.95),.035,6) for y in(ey0+.35,ey1-.35)]
GRP[0]='i_arc'; box('iron',-.20,.20,-.15,.15,.0,1.0); lathe('iron',[(.17,1.0),(.17,1.42),(.19,1.44),(.19,1.62),(.10,1.68),(0,1.70)],(0,0,0),14); tube('brass',[(.13*math.cos(a),.16,.45+.13*math.sin(a)) for a in np.linspace(0,2*pi,17)],.02,5,cap=False); poly('pearl',WY(.15,1),[(.12*math.cos(a),.45+.12*math.sin(a)) for a in np.linspace(0,2*pi,16,endpoint=False)],.006); [box('brass',s*.21-.015,s*.21+.015,-.05,.05,.1,.9) for s in(-1,1)]; GRP[0]='main'; put('arc',(ex0+.55,ey0-.24,.62,180),(ex1-.55,ey0-.24,.62,180),(ex0+.7,ey1+.24,.62,0),(ex1-.7,ey1+.24,.62,0)); SOLID.append((ex0-1.2,ex1,ey0-.35,ey1+.35,0,2.3,(0,0,0,0)))
slab('marblet',WY(YF,-1),35.0,36.5,3.6,5.6,0,.12); [lathe('brass',[(0,0),(.05,0)],(0,0,0),3) if 0 else tube('brass',[WY(YF,-1)(35.42+.66*(k%2),5.1-.0*k,.14+.0) if 0 else WY(YF,-1)(35.40+.70*(k%2)+.2*math.cos(a),5.05+.2*math.sin(a),.15) for a in np.linspace(0,2*pi,17)],.022,5,cap=False) for k in range(2)]; [(rod('brass',WY(YF,-1)(35.3+.3*k,4.3,.12),WY(YF,-1)(35.3+.3*k,4.52,.40),.022,5),ball('iron',WY(YF,-1)(35.3+.3*k,4.54,.42),.045,n=4,m=6)) for k in range(4)]
light(39.3,-.0+1.2,HP,170); light(39.3,6.7,HP,120)
# ================= TEMPERATE, HOT AND STEAM ROOMS, their two lobbies (places and seats from the plan, finish a guess)
HH=8.6; TE=[(33.3,-42.7),(45.4,-42.7),(45.4,-28.4),(21.7,-28.4),(21.7,-39.2),(33.3,-39.2)]; AL=[(29.95,-42.75),(32.95,-42.75),(32.95,-40.2),(29.95,-40.2)]; HO=[(30.4,-54.4),(38.4,-54.4),(38.4,-43.1),(30.4,-43.1)]; SL=[(38.8,-45.95),(42.,-45.95),(42.,-43.1),(38.8,-43.1)]; SR=[(38.8,-54.5),(45.3,-54.5),(45.3,-46.3),(38.8,-46.3)]
for P_,D in((TE,[(30.8,-28.4,2.6,6.6),(35.7,-42.7,2.8,6.6),(40.4,-42.7,2.3,6.5),(33.3,-41.4,2.3,6.5)]),(AL,[(29.95,-41.4,2.3,6.5),(32.95,-41.4,2.3,6.5)]),(HO,[(35.7,-43.1,2.8,6.6)]),(SL,[(40.4,-43.1,2.3,6.5),(40.4,-45.95,2.3,6.5)]),(SR,[(40.4,-46.3,2.3,6.5)])):
    for F,L,hs in shell(P_,HH,D,(('brick',0,5.6),('white',5.95,99))): 
        for a,b in segs(L,[(p,q) for p,q,_,_ in hs]): slab('green',F,a,b,5.6,5.95,0,.03); slab('whitet',F,a,b,5.95,6.03,0,.05); slab('green',F,a,b,0,.35,0,.03)
        for h in hs: rect('white',F,h[0],h[1],h[3],h[3]+.0001,0) if 0 else 0
for r in((21.7,45.4,-39.2,-28.4),(33.3,45.4,-42.7,-39.2),(29.95,32.95,-42.75,-40.2),(30.4,38.4,-54.4,-43.1),(38.8,42.,-45.95,-43.1),(38.8,45.3,-54.5,-46.3)): fl('check',*r); ce('white',*r,z=HH)
for p,q,e in(((40.4,-42.7),(40.4,-43.1),(1,1)),((40.4,-45.95),(40.4,-46.3),(1,1)),((32.95,-41.4),(33.3,-41.4),(1,1)),((29.58,-41.4),(29.95,-41.4),(0,1))): way(p,q,2.3,6.5,'teakt',ends=e)
GRP[0]='i_hleaf'; w,h=2.25,6.45
for s in(-1,1):
    G=lambda u,v,e,s=s:(u,s*(.08+e),v); wallr('teakt',G,0,w,0,h,[(.45,w-.45,3.4,5.6)],0,turn=True); frame('teakt',G,.32,w-.32,.45,2.9,RB); frame('teakt',G,.45,w-.45,3.4,5.6,[(-.10,0),(-.10,.04),(0,.03),(0,-.06)]); rod('brass',(w-.2,s*.20,2.95),(w-.2,s*.20,3.75),.03,6); [rod('brass',(w-.2,s*.08,z),(w-.2,s*.20,z),.02,5) for z in(3.0,3.7)]
rect('pearl',WY(0,1),.45,w-.45,3.4,5.6,0); rect('pearl',WY(-.012,-1),.45,w-.45,3.4,5.6,0); [quad('teakt',[(a,-.08,c),(b,.08 if a==b else -.08,c),(b,.08,e),(a,.08 if a!=b else -.08,e)],[(0,0),(.1,0),(.1,1),(0,1)]) for a,b,c,e in((0,0,0,h),(w,w,0,h),(0,w,h,h))]; GRP[0]='main'
swing('hleaf',39.275,-42.9,0,0,2.25,1); swing('hleaf',39.275,-46.12,0,0,2.25,1); swing('hleaf',33.12,-42.525,0,90,2.25,1); swing('hleaf',29.77,-42.525,0,90,2.25,-1); portal(WX(29.6,1),-42.55,-40.25,6.5,'deckF3')
GRP[0]='i_lounge'; c=crom([(-2.85,1.42),(-1.2,1.36),(.7,1.40),(1.55,1.85),(2.75,2.75)],5)   # slatted couch of teak, head at +y
for a,b in c: box('teakt',-.95,.95,a-.075,a+.075,b,b+.055)
for s in(-1,1): tube('teakt',[(s*.88,a,b-.05) for a,b in c],.065,6); [rod('teakt',(s*.88,a,0),(s*.88,a,b),.075,7) for a,b in((-2.6,1.36),(.9,1.45),(2.45,2.45))]; rod('teakt',(s*.88,-2.6,.5),(s*.88,2.45,.5),.045,6)
GRP[0]='i_slchair'; c=crom([(1.05,1.42),(.2,1.36),(-.45,1.45),(-.95,2.5),(-1.25,3.45)],5)
for a,b in c: box('teakt',-.86,.86,a-.06,a+.06,b,b+.05)
for s in(-1,1): tube('teakt',[(s*.80,a,b-.05) for a,b in c],.06,6); [rod('teakt',(s*.80,a,0),(s*.80,a,b),.065,7) for a,b in((.95,1.4),(-.55,1.6))]; tube('teakt',crom([(s*.92,-.85,2.3),(s*.95,.1,2.25),(s*.95,.95,2.22)],4),.055,6); rod('teakt',(s*.90,.85,1.3),(s*.94,.85,2.2),.045,6)
GRP[0]='main'; put('lounge',(22.75,-36.5,0,0),(43.85,-39.4,0,180),(31.45,-51.2,0,180)); put('slchair',(26.6,-37.9,0,0),(31.65,-37.9,0,0),(23.2,-30.2,0,180),(27.7,-30.2,0,180),(34.8,-30.2,0,180),(39.0,-30.2,0,180),(31.9,-45.9,0,-90),(37.0,-52.9,0,60)); solid('lounge',[(-.95,.95,-2.9,2.8,0,1.6)]); solid('slchair',[(-.95,.95,-1.2,1.1,0,1.9)])
box('white',42.3,45.4,-31.3,-28.4,0,HH,skip='+x,+y,-z,+z'); rivets('whitet',WX(42.3,-1),[(y,z) for y in(-31.1,-28.6) for z in np.arange(.4,8.4,.5)],.035); rivets('whitet',WY(-31.3,-1),[(x,z) for x in(42.5,45.2) for z in np.arange(.4,8.4,.5)],.035)
F=WX(30.4,1)
for a,b,c,e in((-47.6,-44.0,6.2,7.8),(-53.6,-49.6,6.2,7.8)): slab('dark',F,a,b,c,e,0,.02); frame('brass',F,a,b,c,e,[(-.10,0),(-.10,.07),(0,.07),(0,.02)]); [slab('brass',F,a,b,z,z+.05,.02,.07) for z in np.arange(c+.12,e-.05,.16)]
for x in(39.05,39.95): box('teakt',x-.06,x+.06,-54.3,-48.4,.0,1.40) if 0 else [box('teakt',x-.06,x+.06,y-.06,y+.06,0,1.42) for y in(-54.2,-51.4,-48.6)]
[box('teakt',38.86+.2*k,38.99+.2*k,-54.4,-48.3,1.42,1.52,grain='y') for k in range(7)]; [rod('copper',(39.2+.55*k,-54.3,.35),(39.2+.55*k,-48.4,.35),.06,8) for k in range(2)]; box('marblet',43.55,45.3,-54.5,-46.9,0,1.30,skip='+x,-y,-z'); [box('teakt',43.50+.21*k,43.64+.21*k,-54.4,-47.0,1.32,1.42,grain='y') for k in range(8)]; SOLID+=[(38.8,40.25,-54.5,-48.3,0,1.5,(0,0,0,0)),(43.5,45.3,-54.5,-46.9,0,1.4,(0,0,0,0))]
for x,y,e in((25.,-33.8,190),(31.,-33.8,170),(37.,-34.8,190),(42.,-37.2,150),(31.4,-41.5,60),(34.4,-47.2,150),(34.4,-51.8,130),(40.4,-44.5,60),(42.,-50.6,170)): light(x,y,HH,e,W2)
# ================= outlines of the rooms, places to look from
claim('F',[(18.65,14.95),(34.90,14.95),(34.90,17.65),(45.05,17.65),(44.75,60.5),(42.4,60.5),(42.4,62.2),(18.65,62.2)],[(13.1,-17.2),(21.7,-17.2),(21.7,-27.8),(28.9,-27.8),(28.9,7.8),(17.75,7.8),(17.75,3.1),(13.1,3.1)],LB_,PS,EB,S1_,S2_,TE,AL,HO,SL,SR)
EY=[(x,y,z) for x,ys in((25.2,(16.5,24,33,42,51,60)),(34.,(16.3,20.5,58)),(43.6,(20.5,32,44,56.5)),(38.5,(20.5,58.)),(30.,(20.,58.,60.5))) for y in ys for z in(5.4,2.4)]+[(x,y,z) for x in(31,37) for y in(28,40,51.5) for z in(-1.2,-4.,-6.2,3.)]+[(39.2,y,z) for y in(30.,50.) for z in(-2.,-5.)]+[(21.8,float((a+b)/2),4.2) for a,b in zip(CY,CY[1:])]+[(21.9,17.2,4.5),(21.9,21.4,4.5)]
EY+=[(x,y,z) for x in(15.6,19.4) for y in(-14.9,-12.4,-8.,-3.6,.0,2.4) for z in(5.4,3.)]+[(x,y,z) for x in(22.4,26.2) for y in(-16.2,-12.4,-8.,-3.6,.0,2.4) for z in(5.4,3.)]+[(x,y,1.1) for x,y in((19.6,-14.9),(20.5,-12.4),(20.4,-8.),(20.4,-3.6),(19.,.2),(24.4,.2),(15.6,-15.2),(15.6,-3.6),(15.6,1.),(25.6,-17.9),(25.6,-20.2),(22.6,-10.9),(21.4,-17.4),(21.4,-21.8))]+[(x,y,z) for x in(19.2,23.6,27.4) for y in(4.2,6.6) for z in(5.4,2.4)]+[(x,y,z) for x in(21.8,24.6,27.2) for y in(-25.4,) for z in(5.4,2.6)]+[(x,y,z) for x in(21.6,24.4,26.6) for y in(-22.8,) for z in(5.4,2.4)]+[(x,y,z) for x in(21.5,24.,26.4) for y in(-20.6,-18.2) for z in(5.4,2.4)]+[(16.6,-18.4,4.),(16.6,-16.6,4.),(15.4,3.3,4.),(24.6,-9.3,7.9),(24.6,-3.3,7.9),(18.4,-9.3,7.9),(24.5,-21.3,7.9),(22.6,5.5,7.9),(27.6,-3.2,5.),(27.6,-7.,5.),(27.4,-13.,5.),(27.4,-10.,7.4),(24.4,-25.4,7.9),(21.6,-25.4,7.9)]
EY+=[(31.2,y,5.) for y in(7.4,4.6)]+[(30.8,y,z) for y in(1.,-4.,-9.,-14.,-19.,-24.,-27.2) for z in(5.4,2.2)]+[(x,y,z) for x,y in((34.4,-15.),(34.6,-11.),(38.6,-12.3),(44.,-11.3),(39.5,-15.6),(34.4,-25.6),(34.4,-20.),(38.6,-22.6),(44.,-22.2),(35.,.6),(39.5,.6),(43.8,1.),(43.8,6.6),(35.,6.2),(39.5,7.1),(24.8,-33.8),(29.,-33.8),(33.5,-33.8),(37.,-36.5),(41.2,-34.5),(41.4,-40.),(35.,-41.),(24.4,-38.6),(31.4,-41.5),(34.2,-44.4),(35.6,-49.),(34.,-53.6),(40.4,-44.5),(41.8,-48.),(41.8,-53.2)) for z in(5.4,2.6)]+[(30.8,-28.1,4.),(35.7,-42.9,4.),(40.4,-42.9,4.),(40.4,-46.1,4.),(33.1,-41.4,4.),(32.5,-13.,4.),(32.5,-23.4,4.),(32.9,.7,4.),(30.8,2.1,4.),(29.1,3.9,4.)]
EYES=[(x,y,5.2) for x in(-41,-32,-23,-14,-4,5,14,24) for y in(-333,-319,-304)]
EY_=[(x,y,z) for x in np.arange(-44.,28.,3.4) for y in np.arange(-337.,-295.,3.5) for z in(5.35,3.0) if not(-10.4<x<-8.9 and y<-327) and not(9.<x<10.5 and y<-327) and not(-9.1<x<9.3 and y<-332) and not(-10<x<9.7 and y>-299.8)]+[(x,-292.8,5.) for x in(12.,16.,20.)]+[(-2.8,-296.8,5.4),(3.,-296.8,5.4)]
def face_up(E,grp=None,kmin=.02):
    """the kit turns a part when a chance ray meets it; thin ribs and mouldings are missed that way, and the page draws no backs. Here each part is sighted on purpose from the places E. grp: a single piece"""
    from mathutils import Vector; import kit; from collections import defaultdict
    mine=(lambda g:not g.startswith('i_')) if grp is None else (lambda g:g==grp); E=[Vector(e) for e in E]; bt,own=kit._bvh(grp=grp); FL=[(k,i) for k,a in ACC.items() if mine(k[0]) for i in range(len(a['f']))]; VV={k:np.concatenate(a['v']) for k,a in ACC.items() if mine(k[0])}; by=defaultdict(list); flip=set(); lost=[]
    for j,c in enumerate(own): by[c].append(j)
    for c,F in by.items():
        if c in KEEP: continue
        f=b=0.; G=[]
        for j in F: k,i=FL[j]; q=VV[k][list(ACC[k]['f'][i])]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); a=float(np.linalg.norm(n)); a>1e-9 and G.append((a,q,n/a))
        G.sort(key=lambda g:-g[0])
        for a,q,n in G[:10]:
            m=q.mean(0)
            for p in(m,*[m*.25+v*.75 for v in q[:4]]):
                P=Vector(p)
                for e in sorted(E,key=lambda e:(e-P).length_squared)[:16]:
                    d=P-e; l=d.length; d/=l; k=float(n[0]*d.x+n[1]*d.y+n[2]*d.z)
                    if abs(k)<kmin: continue
                    h=bt.ray_cast(e,d,l+.01)
                    if h[0] is None or h[3]<l-.003: continue
                    if k<0: f-=k
                    else: b+=k
        if f+b==0: lost.append(c); continue
        KEEP.add(c); b>f and flip.add(c)
    n=0
    for k,a in ACC.items():
        if not mine(k[0]): continue
        for i,q in enumerate(a['f']):
            if a['c'][i] in flip: a['f'][i]=q[::-1]; a['uv'][i]=a['uv'][i][::-1]; n+=1
    print('FACED',grp or 'room',len(by),'parts, turned',len(flip),'parts',n,'faces, seen from nowhere',len(lost))
VIEWS=dict(ph_cool=((15.22,1.57,4.40),(21.74,-8.49,3.87),43.6),cool2=((26.4,-15.6,5.4),(14.5,.5,4.0),74),cool3=((23.4,6.9,5.4),(18.5,-12.,4.4),72),couch=((22.0,-9.6,4.6),(27.4,-12.6,1.7),52),cub=((22.9,-16.6,5.3),(25.6,-28.,4.3),66),tile=((23.6,-9.2,5.4),(28.9,-11.2,5.4),62),ph_pool=((33.8,18.2,5.7),(33.8,28.2,4.58),48),pool2=((25.1,58.6,5.6),(36.,34.,.2),74),box=((27.6,19.2,5.4),(21.,29.,3.2),70),elec=((35.0,.1,5.4),(40.2,4.9,2.6),66),sham=((33.6,-11.2,5.4),(43.2,-14.4,2.8),70),temp=((23.6,-32.6,5.4),(38.,-36.2,3.),74),hot=((37.6,-44.2,5.4),(31.6,-53.4,2.6),72),steam=((44.,-46.9,5.4),(39.8,-54.,2.4),70),pass_=((31.6,7.2,5.4),(30.7,-14.,4.5),64),fount=((20.2,-5.4,5.0),(13.6,-2.8,3.5),58),dress=((22.6,-16.6,5.2),(28.4,-19.3,3.3),56),top=((22.6,-11.2,4.9),(26.3,-12.5,1.4),50),arch=((22.4,-10.4,5.2),(28.9,-14.6,6.7),46),pier=((20.4,-10.2,5.4),(19.0,-15.9,5.4),66),steps=((33.,37.,3.6),(41.,54.,-3.4),58),ceil=((19.6,-12.,4.6),(24.,-3.,8.6),70))
if os.environ.get('PV'): VIEWS.update({k:tuple(tuple(x) if isinstance(x,list) else x for x in v) for k,v in __import__('json').loads(os.environ['PV']).items()})
def shapes():
    """shapes that stand on a wall or hang from the ceiling are sighted from the side of the room only"""
    A=[k*pi/4 for k in range(8)]; HALF=dict(post=(-1,0),screen=(-1,0),frame=(-1,0),port=(-1,0),basin=(0,-1),blight=(0,0),lamp=(0,0),beam=None,pbeam=None,stiff100=(0,-1),box=(1,0))
    for g in['i_'+n for n in HALF]:
        P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g]); lo,hi=P.min(0),P.max(0); c=(lo+hi)/2; R=float(np.linalg.norm(hi-lo))/2+1.2; n=g[2:]; h=HALF.get(n,(0,0)) or (0,0); E=[]
        if n in('beam','pbeam'): E=[(x,s*q,lo[2]-w) for x in np.linspace(lo[0],hi[0],5) for s in(-1,1) for q,w in((1.1,.5),(.5,1.2),(1.0,-.35))]
        else:
            for q in(.75,1.05,1.6):
                for a in A:
                    v=(math.cos(a),math.sin(a))
                    if h!=(0,0) and v[0]*h[0]+v[1]*h[1]<.3: continue
                    for z in(lo[2]-.6 if lo[2]>4 or n in('blight','lamp') else lo[2]+.3,c[2],hi[2]+.5): E.append((c[0]+v[0]*R*q,c[1]+v[1]*R*q,z))
            for z in np.linspace(lo[2]+.2,hi[2]-.2,6) if hi[2]-lo[2]>3 else (): E+=[(c[0]+math.cos(a)*2.2,c[1]+math.sin(a)*2.2,z) for a in A if h==(0,0) or math.cos(a)*h[0]+math.sin(a)*h[1]>.3]
        TURNED.add(g); face_up(E,g,.04)
if __name__=='__main__': face_up(EY); shapes(); finish('baths',EY,VIEWS,[(35.,20.8,4.6),(35.,40.,2.6),(21.5,-8.,5.),(25.2,-20.5,5.),(30.8,-12.,5.),(39.,-12.6,5.),(35.,-34.,5.),(35.,-49.,5.)],None,sky=((.6,.7,.8),.02),res=4096,exposure=1.0,extra=dict(water=dict(z=WZ,rect=[IX0-g,IX1+g,IY0-g,IY1+g],floor=ZB)))
