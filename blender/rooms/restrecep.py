"""Reception room of the restaurant, B Deck, round the after first class staircase. Titanic only. Ship frame, feet, z = 0 at B Deck.
The one picture is a finished drawing, photographed in March 1912 (Bedford Lemere for Aldam Heaton & Co., National Maritime Museum G10671). Its
viewpoint was worked out from the columns, the shaft and the doors to the cafe: (-21.5, -247.8, 4.86), looking aft and to starboard. Walls, rug,
furniture, ceiling and lamps are measured from it; what stands behind the draughtsman goes by the later plan of B Deck (see TITANIC-DIFFERENCES.md)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from furn import *
pi=math.pi; rs=np.random.default_rng(1912)
import kit; _mat=kit._material; _turn=kit.orient_piece; TURNED=set()
def _material(n,T):   # the rim of a bowl must not throw a black ring on the ceiling: while its material is made it counts as glowing, and what glows casts no shadow in the kit
    if n!='orm': return _mat(n,T)
    M[n]['emit']=1e-4; m=_mat(n,T); M[n]['emit']=0; return m
kit._material=_material; kit.orient_piece=lambda g:None if g in TURNED else _turn(g)
XS,YA,YF,HC=28.10,-263.35,-230.05,8.40; BX,B0,B1=12.60,-254.60,-233.40; SX,SY,NX=7.50,-260.20,10.30   # ship's side walls, after and forward wall, ceiling; the staircase's own box; galley shaft; walls beside the stairs
G0,G1,GZ,GF,GA=9.32,10.38,7.50,-254.604,-255.62   # girders: sides, underside, faces of the cross girder. CROSS=False when the staircase draws its own over the columns
CROSS=True
W=(.82,.80,.75); P_=lambda **k:dict(k='paint',**k); V_=lambda **k:dict(k='varnish',**k)
mat('wall',W,.6,lm=True,web=P_()); mat('ceil',W,.6,lm=True,web=P_()); mat('wmould',W,.55,web=P_(cut=2.6)); mat('carve',tex='rr_carve.jpg',nrm='rr_carve_n.png',rough=.55,ns=.8,bakecol=(.76,.74,.69),web=P_(cut=2.6))
mat('floor',tex='gs_star.jpg',nrm='gs_star_n.png',rough=.30,ns=.35,lm=True,bakecol=(.58,.52,.40),web=dict(k='glaze',tint=(.96,.92,.86)))
mat('carpet',tex='rr_rug.jpg',nrm='rr_rug_n.png',rough=.95,ns=.7,lm=True,bakecol=(.115,.050,.040),web=dict(k='pile')); mat('carpetb',tex='rr_rugb.jpg',nrm='rr_rugb_n.png',rough=.95,ns=.7,lm=True,bakecol=(.20,.11,.07),web=dict(k='pile')); mat('rugedge',(.060,.010,.016),.95,web=dict(k='pile'))
mat('padc',(.300,.055,.062),.55,nrm='rr_cord_n.png',ns=.9,web=dict(k='cloth',cut=.7)); mat('pad',tex='rr_cush.jpg',nrm='rr_cush_n.png',rough=.52,ns=.6,bakecol=(.170,.008,.026),web=dict(k='cloth',cut=.7)); mat('cane',tex='rr_cane.png',nrm='rr_cane_n.png',rough=.46,ns=.7,alpha=True,two=True,bakecol=(.56,.40,.19),web=dict(k='enamel',cut=.9))
WAL=(0.409,0.250,0.119); mat('wal',tex='rr_wood.jpg',rough=.38,bakecol=WAL,web=V_(cut=1.6)); mat('walf',tex='rr_flute.jpg',nrm='rr_flute_n.png',rough=.40,ns=.8,bakecol=WAL,web=V_(cut=1.6,sharp=60)); mat('walc',WAL,.40,web=V_(cut=1.6,sharp=62)); mat('walt',WAL,.40,two=True,web=V_(cut=1.6,sharp=75)); mat('walk',WAL,.42,nrm='rr_carve_n.png',ns=.8,web=V_(cut=1.6)); mat('rim',(.46,.30,.155),.34,web=V_(cut=1.6)); mat('ttop',tex='rr_dark.jpg',rough=.22,bakecol=(.030,.012,.008),web=V_(cut=.9))
DK=(.085,.036,.018); mat('dkw',DK,.34,lm=True,web=V_(cut=1.6)); mat('dkm',DK,.32,web=V_(cut=1.6)); mat('dkc',DK,.36,nrm='rr_carve_n.png',ns=.9,web=V_(cut=1.6)); mat('slot',(.030,.018,.012),.8)
mat('baize',tex='gs_baize.jpg',nrm='gs_baize_n.png',rough=.95,ns=.5,bakecol=(.05,.102,.045),web=dict(k='linen',cut=1.6,tint=(.95,1.15,1.8))); mat('brass',(.70,.50,.23),.24,1.,web=dict(k='metal')); mat('gilt',(.60,.40,.17),.36,.95,web=dict(k='metal')); mat('plate',(.70,.50,.23),.30,1.,web=dict(k='enamel')); mat('bronze',(.155,.090,.042),.40,.85,web=dict(k='metal',sharp=60))   # plate: polished every day, no patina
mat('glass',(1,1,1),.3,tex='rr_glass.jpg',emit=2.2); mat('opal',(1,.87,.68),.3,emit=2.0); mat('orm',(.42,.27,.115),.36,.95,web=dict(k='metal',sharp=60)); mat('ball',(.80,.78,.72),.08,web=dict(k='enamel'))   # orm: gilt rims of the bowls
mat('frond',tex='tf_kentia.png',rough=.45,alpha=True,two=True,bakecol=(.065,.115,.036)); mat('soil',(.03,.02,.014),.95); mat('stalk',(.09,.15,.045),.6); mat('tubw',(.74,.71,.63),.45,web=P_(cut=1.6)); mat('tubg',(.60,.44,.20),.4,.8,web=dict(k='metal'))
mat('nxw',W,.6,web=dict(noexport=True)); mat('nxo',(.25,.14,.07),.5,web=dict(noexport=True)); mat('nxf',(.56,.50,.39),.5,web=dict(noexport=True))
AFT=WY(YA,1); FWD=WY(YF,-1); PORT=WX(-XS,1); STB=WX(XS,-1); SHF=WY(SY,1); SHP=WX(-SX,-1); SHS=WX(SX,1); CE=lambda u,v,d:(u,v,HC-d); FL=lambda u,v,d:(u,v,d)
ROWS={1:(0,256,1.36),2:(256,384,1.6),3:(640,128,2.08),4:(768,128,1.04)}   # carved strips in rr_carve: first pixel, height, feet to one picture length
tv=lambda r,q:1-(ROWS[r][0]+q*ROWS[r][1])/1024.
# ---------------- walls: tall panels in a carved frame, wide and narrow by turns, no dado (drawing)
PF=[(0,0),(.008,.034),(.034,.034),(.075,.058),(.108,.034),(.140,.026),(.170,.003)]
def mold(F,a,b,c,e,m='carve',foot=3,k=1.):
    """frame of a panel whose outer edge is a..b, c..e; the leaves of the top and sides, a wound ribbon along the foot"""
    for p,t,n,L,r in(((a,c),(0,1),(1,0),e-c,1),((b,e),(0,-1),(-1,0),e-c,1),((a,e),(1,0),(0,-1),b-a,1),((b,c),(-1,0),(0,1),b-a,foot)):
        G=[];U=[]; ln=ROWS[r][2]; o=(p[0]*.37+p[1]*.61)%1
        for s,sg in((0.,1),(L,-1)): G.append([F(p[0]+t[0]*(s+sg*q*k)+n[0]*q*k,p[1]+t[1]*(s+sg*q*k)+n[1]*q*k,d*k) for q,d in PF]); U.append([((s+sg*q*k)/ln+o,tv(r,min(.995,max(.005,q/.17)))) for q,d in PF])
        grid(m,G,U)
P0,P1,GAP=1.05,7.85,.27; NW={'n':1.17,'W':3.5}
def bays(F,u0,u1,pat):
    s=(u1-u0-GAP*(len(pat)+1))/sum(NW[q] for q in pat); u=u0+GAP
    for q in pat: mold(F,u,u+NW[q]*s,P0,P1); u+=NW[q]*s+GAP
D1,D2=(10.93,14.13),(23.40,26.60); DH=6.62; C0,C1,CH=-262.28,-257.52,6.92; OP=(22.86,27.14,7.69)   # corridor doors, way to the restaurant, cafe doors; the dark opening round the second
wallr('wall',AFT,-XS,-SX,0,HC); wallr('wall',AFT,SX,XS,0,HC,[(OP[0],OP[1],0,OP[2])]); wallr('wall',PORT,YA,YF,0,HC); wallr('wall',STB,YA,YF,0,HC,[(C0,C1,0,CH)]); wallr('wall',SHF,-SX,SX,0,HC); [rect('wall',F,YA,SY,0,HC) for F in(SHP,SHS)]
for s in(-1,1): wallr('wall',FWD,*sorted((s*NX,s*XS)),0,HC,[(*sorted((s*D1[0],s*D1[1])),0,DH)]); rect('wall',WX(s*NX,s),-233.2,YF,0,HC); rect('wall',WY(-233.2,1),*sorted((s*NX,s*BX)),0,HC); rect('wall',WX(s*BX,s),B1,-233.2,0,HC)
bays(AFT,-XS,-G1,'nWnWnWn'); bays(AFT,-G0,-SX,'n'); bays(AFT,SX,G0,'n'); bays(AFT,G1,OP[0]-.34,'nWnWn'); bays(PORT,YA,YF,'nWnWnWnWnWnWn'); bays(STB,C1+.42,YF,'nWnWnWnWnWn'); [bays(F,YA,SY,'W') for F in(SHP,SHS)]
bays(FWD,-XS,-D1[1]-.34,'nWnWn'); bays(FWD,D1[1]+.34,XS,'nWnWn')
for s in(-1,1): bays(WX(s*NX,s),-233.2,YF,'W'); bays(WY(-233.2,1),*sorted((s*NX,s*BX)),'W'); mold(FWD,*sorted((s*D1[0],s*D1[1])),7.06,P1)
for a,b in((-1.80,1.80),(-3.07,-2.07),(2.07,3.07),(-6.16,-3.34),(3.34,6.16),(-7.23,-6.43),(6.43,7.23)): mold(SHF,a,b,P0,P1)   # shaft: a wide panel in the middle for the bracket, then narrow, wide, narrow
for s in(-1,1):   # flat posts that carry the girders at the after wall
    a,b=sorted((s*G0,s*G1)); slab('wmould',AFT,a,b,0,GZ,0,.10); F=lambda u,v,d:AFT(u,v,d+.10); mold(F,a+.12,b-.12,P0,7.05); ring('wmould',F,R(a-.075,b+.075,7.20,GZ+.02),[(0,0),(0,.075),(.03,.08),(.05,.05),(.085,.04),(.10,0)]) if 0 else [slab('wmould',AFT,a-w,b+w,z0,z1,0,.10+w) for w,z0,z1 in((.02,7.18,7.22),(.05,7.34,7.42),(.08,7.42,GZ))]
SK=[(0,.80),(.020,.795),(.028,.765),(.048,.745),(.050,.70),(.038,.69),(.038,.62),(.055,.61),(.055,0.)]
CO1=[(0,8.0),(.035,8.0),(.040,8.035),(.060,8.045)]; CO2=[(.060,8.045),(.115,8.075),(.175,8.135),(.220,8.215),(.246,8.29),(.250,8.325)]; CO3=[(.250,8.325),(.300,8.33),(.305,8.37),(.360,8.375),(.365,8.40)]
def skirt(P): sweep('wmould',[(x,y,0) for x,y in P],SK,caps=True)
def corn(P,closed=False):
    Q=[(x,y,0) for x,y in P]; sweep('wmould',Q,CO1,closed=closed,caps=False); sweep('carve',Q,CO2,closed=closed,caps=False,uvs=(lambda L:np.asarray(L)/1.6,lambda t:tv(2,1-min(.995,max(.005,t))))); sweep('wmould',Q,CO3,closed=closed,caps=False)
pil=lambda s:[(s*G1,YA+.10),(s*G0,YA+.10)][::1 if s>0 else -1]
skirt([(XS,C0-.42),(XS,YA),(OP[1]+.34,YA)]); skirt([(OP[0]-.34,YA),(G1,YA),*pil(1),(G0,YA),(SX,YA),(SX,SY),(-SX,SY),(-SX,YA),(-G0,YA),*pil(-1),(-G1,YA),(-XS,YA),(-XS,YF),(-D1[1]-.34,YF)]); skirt([(-D1[0]+.34,YF),(-NX,YF),(-NX,-233.2),(-BX,-233.2),(-BX,B1)]); skirt([(BX,B1),(BX,-233.2),(NX,-233.2),(NX,YF),(D1[0]-.34,YF)]); skirt([(D1[1]+.34,YF),(XS,YF),(XS,C1+.42)])
corn([(-G1,B0),(-G1,YA),(-XS,YA),(-XS,YF),(-NX,YF),(-NX,-233.2),(-BX,-233.2),(-BX,B1)]); corn([(BX,B1),(BX,-233.2),(NX,-233.2),(NX,YF),(XS,YF),(XS,YA),(G1,YA),(G1,B0)]); y_=GA if CROSS else B0
corn([(G0,y_),(G0,YA),(SX,YA),(SX,SY),(-SX,SY),(-SX,YA),(-G0,YA),(-G0,y_)],closed=CROSS)
CP=CO1+CO2[1:]+CO3[1:]; [add('wmould',[(s*(G1+d),B0,z) for d,z in CP]+[(s*G1,B0,HC)],[tuple(range(len(CP)+1))],[[(0,0)]*(len(CP)+1)]) for s in(-1,1)]; [add('wmould',[(s*(BX+d),B1,z) for d,z in CP]+[(s*BX,B1,HC)],[tuple(range(len(CP)+1))],[[(0,0)]*(len(CP)+1)]) for s in(-1,1)]
# girders over the columns: two fore and aft to the posts of the after wall, one across behind the columns
for s in(-1,1):
    a,b=sorted((s*G0,s*G1)); rect('ceil',lambda u,v,d:(u,v,GZ-d),a,b,YA+.10,B0); [rect('wall',WX(s*x,q),YA,B0 if x==G1 or not CROSS else GA,GZ,8.02) for x,q in((G0,-s),(G1,s))]; [box('wmould',s*x-.02,s*x+.02,YA+.1,B0 if x==G1 else GA,GZ,GZ+.05,skip='+z') for x in(G0,G1)]
    if CROSS: continue   # the cross girder closes both ends
    e=lambda u,v,d:(u,B0-.004+d,v); rect('wall',e,a,b,GZ,8.02); rect('carve',e,a,b,8.02,8.32,.0,uv=(0,G1-G0,tv(2,.995),tv(2,.005)) if 0 else (0,(G1-G0)/1.6,tv(2,.995),tv(2,.005))); rect('wmould',e,a,b,8.32,HC)
if CROSS: F=WY(GF,1); rect('ceil',lambda u,v,d:(u,v,GZ-d),-G0,G0,GA,GF); rect('wall',F,-G1,G1,GZ,8.02); rect('wall',WY(GA,-1),-G0,G0,GZ,8.02); U_=np.linspace(-G1,G1,17); grid('carve',[[F(u,v,0) for v in(8.02,8.32)] for u in U_],[[((u+G1)/1.6,t) for t in(tv(2,.995),tv(2,.005))] for u in U_]); rect('wmould',F,-G1,G1,8.32,HC); [box('wmould',-G0,G0,y-.02,y+.02,GZ,GZ+.05,skip='+z') for y in(GA,GF-.02)]
# ---------------- ceiling: flat ribs with sunk fields (drawing); underside of the ribs level with the plain ceiling over the stairs
COF=[]; rows=lambda y0,y1,n,b=.5:[(y0+i*((y1-y0-b*(n-1))/n+b),y0+i*((y1-y0-b*(n-1))/n+b)+(y1-y0-b*(n-1))/n) for i in range(n)]
YR=[(YA+.57,-260.75),(-260.25,-257.55),(-257.05,-254.35)]+rows(-253.85,YF-.57,7); XB,XC=(13.35,20.90),(21.40,XS-.60); XA=(G1+.52,12.85); XM=[(-8.80,-3.20),(-2.70,2.70),(3.20,8.80)]; YM=(SY+.51,(GA if CROSS else B0)-.51)
for s in(-1,1): COF+=[(*sorted((s*a,s*b)),*r) for a,b in(XB,XC) for r in YR]+[(*sorted((s*XA[0],s*XA[1])),r[0],min(r[1],-255.10)) for r in YR[:3]]
COF+=[(a,b,*YM) for a,b in XM]; inr=lambda q,x0,x1,y0,y1:q[1]>x0 and q[0]<x1 and q[3]>y0 and q[2]<y1
def rib(a,b,c,e):
    a,b=sorted((a,b)); KEEP.add(CID[0]); quad('ceil',[(a,c,HC),(a,e,HC),(b,e,HC),(b,c,HC)],[(a/4,c/2),(a/4,e/2),(b/4,e/2),(b/4,c/2)])   # looks down
YE=[YA,*[q for r in YR for q in r],YF]; EB,EY=BX+.133,B0-.133
for s in(-1,1):
    X=lambda a,b,c,e,s=s:rib(s*a,s*b,c,e)
    X(XC[1],XS,YA,YF); X(XB[1],XC[0],YA,YF); X(XA[1],XB[0],YA,EY); X(EB,XB[0],EY,YF); X(G1,XA[0],YA,EY); X(NX,EB,-233.2,YF)
    [X(a,b,YE[i],YE[i+1]) for a,b in(XB,XC) for i in range(0,len(YE),2)]; [X(*XA,a,b) for a,b in((YA,YR[0][0]),(YR[0][1],YR[1][0]),(YR[1][1],YR[2][0]),(-255.10,EY))]
    X(SX,XM[2][1],YA,YM[0]); X(XM[2][1],G0,YA,YM[1]); X(XM[1][1],XM[2][0],*YM)
yg=GA if CROSS else B0; rib(-SX,SX,SY,YM[0]); rib(-G0,G0,YM[1],yg)
for a,b,c,e in COF: ring('wmould',CE,R(a,b,c,e),[(0,0),(.002,-.06),(.045,-.075),(.060,-.150),(.105,-.170),(.112,-.25)]); rect('ceil',CE,a+.110,b-.110,c+.110,e-.110,-.25)
for s in(-1,1): box('wmould',s*BX,s*(BX+.13),B0-.13,B1,8.27,HC,skip='+z'); a,b=sorted((s*G1,s*(BX+.13))); box('wmould',a,b,B0-.13,B0-.002,8.27,HC,skip='+z')
_o=lambda u,v,d:(u,v,HC+.003-d); rect('ceil',_o,-BX,BX,B0-.05,B0+.12); [rect('ceil',_o,*sorted((s*(BX-.12),s*(BX+.05))),B0,B1) for s in(-1,1)]   # hidden strips above the line where the staircase's ceiling ends, so that nothing dark shows through
# ---------------- floor: the star tiles of the staircase run on
star=lambda x,y:(x/6+.125,(y+250.4)/6+.875)
def flo(x0,x1,y0,y1,z=0.): quad('floor',[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[star(x0,y0),star(x1,y0),star(x1,y1),star(x0,y1)])
[flo(x0,x1,a,b) for x0,x1 in((-XS,-20.),(-20.,-BX),(BX,20.),(20.,XS)) for a,b in((YA,B0),(B0,-243.),(-243.,YF))]; flo(-BX,-SX,YA,B0); flo(SX,BX,YA,B0); flo(-SX,SX,SY,B0); [flo(*sorted((s*NX,s*BX)),-233.2,YF) for s in(-1,1)]
[flo(*sorted((s*D1[0],s*D1[1])),YF,YF+.36) for s in(-1,1)]; flo(OP[0],OP[1],YA-.40,YA)
def rug(x0,x1,y0,y1,h=.045,w=1.75):
    X=lambda x,y:(x,y,h); a,b,c,e=x0+w,x1-w,y0+w,y1-w; quad('carpet',[X(a,c),X(b,c),X(b,e),X(a,e)],[(0,0),(2,0),(2,5),(0,5)])
    for p,q,p2,q2 in(((x0,y0),(x1,y0),(a,c),(b,c)),((x1,y0),(x1,y1),(b,c),(b,e)),((x1,y1),(x0,y1),(b,e),(a,e)),((x0,y1),(x0,y0),(a,e),(a,c))): L=math.dist(p,q); f=lambda s:(s-1.2525)/w; quad('carpetb',[X(*p),X(*q),X(*q2),X(*p2)],[(f(0),.002),(f(L),.002),(f(L-w),.998),(f(w),.998)]); quad('rugedge',[(*p,0),(*q,0),X(*q),X(*p)],[(0,0)]*4)
RX=(15.10,26.355); RY=(-259.65,-234.395); rug(-RX[1],-RX[0],*RY); rug(RX[0],RX[1],*RY)
# ---------------- doors
CAS=[(0,-.02),(0,.045),(-.045,.075),(-.10,.055),(-.17,.055),(-.21,.080),(-.27,.095),(-.32,.075),(-.34,.0)]
fl_=lambda F:(lambda u,v,d:F(u,max(v,.004),d))
def leafd(name,w,h,face,T=.075):   # leaf hung on the z axis along +x
    def near():
        for s in(1,-1): face(lambda u,v,d,s=s:(u if s<0 else w-u,s*(T+d),v),w,h,s)
        m='dkm'; [quad(m,[(x,-T,.03),(x,T,.03),(x,T,h),(x,-T,h)],[(0,0)]*4) for x in(0,w)]; quad(m,[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)],[(0,0)]*4)
    piece(name,w,.17,h,body=())(near)
e_=lambda w,s,q:w-q if s<0 else q   # q from the free edge, on either side of the leaf
def fbaize(F,w,h,s):
    rect('dkm',F,0,w,.03,h); slab('baize',F,.05,w-.05,.92,h-.05,0,.022); slab('plate',F,.05,w-.05,.08,.88,0,.03); P=[(x,z) for x in(.10,w-.10) for z in np.arange(1.0,h-.08,.25)]+[(x,z) for z in(1.0,3.75,h-.10) for x in np.arange(.28,w-.18,.20)]
    for u,v in P: a=.026; add('brass',[F(u-a,v-a,.022),F(u+a,v-a,.022),F(u+a,v+a,.022),F(u-a,v+a,.022),F(u,v,.045)],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)],[[(0,0)]*3]*4)
    slab('plate',F,*sorted((e_(w,s,.14),e_(w,s,.40))),2.75,3.65,.02,.04)
def fdark(F,w,h,s):
    rect('dkm',F,0,w,.03,h); B=[(0,.001),(.0,.018),(.035,.045),(.07,.030),(.10,.006),(.17,.004),(.20,.022)]; ring('dkm',F,R(.20,w-.20,.30,2.40),B); ring('dkm',F,R(.20,w-.20,2.72,h-.28),B); slab('plate',F,*sorted((e_(w,s,.165),e_(w,s,.055))),2.72,3.42,0,.014); ball('brass',F(e_(w,s,.11),2.96,.13),(.062,.05,.062),n=5,m=8); ball('brass',F(e_(w,s,.11),2.96,.05),(.03,.07,.03),n=3,m=6)
LW=(D1[1]-D1[0])/2-.015; [leafd(n,LW,DH-.05,f) for n,f in(('rr_dbl',fbaize),('rr_dbr',fbaize),('rr_ddl',fdark),('rr_ddr',fdark))]
def hang(name,F,a,b,d,inward=True):   # a leaf from a to b on wall F, hinge at a
    from furn import _made,_build
    if name not in _made: _build(name,name,False)
    P,Q=np.array(F(a,0,d),float),np.array(F(b,0,d),float); N=np.array(F(a,0,d+1.),float)-P; t=Q-P; w=float(np.linalg.norm(t)); s=1 if t[0]*N[1]-t[1]*N[0]>0 else -1; swing(name,P[0],P[1],.01,math.degrees(math.atan2(t[1],t[0])),w,s if inward else -s)
for s in(-1,1):
    a,b=sorted((s*D1[0],s*D1[1])); frame('wmould',fl_(FWD),a,b,0,DH,CAS); jamb('wmould',FWD,a,b,0,DH,0,-.36); m=(a+b)/2; hang('rr_dbl',FWD,a+.01,m,-.20); hang('rr_dbr',FWD,b-.01,m,-.20); portal(FWD,a,b,DH,'deckB'); quad('slot',[FWD(m-.02,.03,-.21),FWD(m+.02,.03,-.21),FWD(m+.02,DH,-.21),FWD(m-.02,DH,-.21)],[(0,0)]*4)
# the dark opening beside the cafe doors: a screen of polished wood set back in the white frame, with the pair of doors to the restaurant in it
frame('wmould',fl_(AFT),OP[0],OP[1],0,OP[2],[(0,-.02),(0,.045),(-.05,.06),(-.08,.04)]); [mold(lambda u,v,d:AFT(u,v,d),a,b,.004,OP[2]+.33) for a,b in(())]; jamb('wmould',AFT,OP[0],OP[1],0,OP[2],0,-.16)
for a,b,r in(((OP[0]-.06,0),(OP[0]-.06,OP[2]+.06),1),((OP[1]+.06,OP[2]+.06),(OP[1]+.06,0),1),((OP[0]-.06,OP[2]+.06),(OP[1]+.06,OP[2]+.06),1)):   # carved frame like that of the panels, down to the floor
    t=np.subtract(b,a); L=float(np.hypot(*t)); t=t/L; n=np.array((-t[1],t[0])); k=1.45; e0,e1=(0. if a[1]==0 else 1.),(0. if b[1]==0 else 1.); g=[(q*k,d*k) for q,d in PF]; grid('carve',[[AFT(*(np.array(p)+n*q+t*q*sg),d) for q,d in g] for p,sg in((a,-e0),(b,e1))],[[((s*L+q*sg)/1.36/k,tv(1,min(.995,max(.005,1-q/.17/k)))) for q,d in g] for s,sg in((0,-e0),(1,e1))])
SC=lambda u,v,d:AFT(u,v,d-.16); wallr('dkw',SC,OP[0],OP[1],0,OP[2],[(D2[0],D2[1],0,DH)]); frame('dkm',fl_(SC),D2[0],D2[1],0,DH,[(0,-.02),(0,.03),(-.04,.05),(-.10,.03),(-.13,0)]); ring('dkm',SC,R(OP[0]+.22,OP[1]-.22,DH+.22,OP[2]-.14),[(0,.001),(0,.018),(.035,.045),(.07,.030),(.10,.006),(.17,.004),(.20,.022)]); [ring('dkm',SC,R(a,b,.30,DH-.15),[(0,.001),(0,.014),(.025,.03),(.05,.014),(.07,.004)]) for a,b in((OP[0]+.08,D2[0]-.17),(D2[1]+.17,OP[1]-.08))]
jamb('dkm',SC,D2[0],D2[1],0,DH,0,-.22); m=(D2[0]+D2[1])/2; hang('rr_ddl',AFT,D2[0]+.01,m,-.28); hang('rr_ddr',AFT,D2[1]-.01,m,-.28); portal(AFT,D2[0],D2[1],DH,'deckB')
# doors to the cafe: the leaves belong to the cafe. white case with carved uprights, square blocks with a rose, a long panel between them (drawing)
jamb('wmould',STB,C0,C1,0,CH,0,-.20)
for a,q in((C0,-1),(C1,1)):
    u=lambda x:a+q*x; slab('wmould',STB,*sorted((u(0),u(.40))),0,CH,0,.045); [grid('carve',[[STB(u(.10+w),z,.045+d) for w,d in PF] for z in(.86,CH)],[[(z/1.36,tv(1,min(.995,max(.005,w/.17)))) for w,d in PF] for z in(.86,CH)])]; slab('wmould',STB,*sorted((u(-.02),u(.42))),0,.86,0,.085); slab('wmould',STB,*sorted((u(-.01),u(.43))),CH,CH+.46,0,.10); c=u(.21)
    [ball('wmould',STB(c+.105*math.cos(t),CH+.23+.105*math.sin(t),.11),(.030,.062,.062),n=4,m=6) for t in np.arange(6)*pi/3]; ball('wmould',STB(c,CH+.23,.13),(.04,.05,.05),n=4,m=8)
slab('wmould',STB,C0-.01,C1+.01,CH,CH+.46,0,.055); mold(lambda u,v,d:STB(u,v,d*.8+.055),C0+.10,C1-.10,CH+.06,CH+.40,k=.55); [slab('wmould',STB,C0-w,C1+w,z0,z1,0,d) for w,z0,z1,d in((.45,CH+.46,CH+.51,.13),(.49,CH+.51,CH+.56,.17))]
portal(STB,C0,C1,CH,'cafe'); [portal(F,a,b,8.3,'afterstair',kind='open') for F,a,b in((WY(B0,-1),-BX,BX),(WX(-BX,-1),B0,B1),(WX(BX,1),B0,B1))]
claim('B',[(-XS,YA),(-SX,YA),(-SX,SY),(SX,SY),(SX,YA),(XS,YA),(XS,YF),(NX,YF),(NX,B1),(BX,B1),(BX,B0),(-BX,B0),(-BX,B1),(-NX,B1),(-NX,YF),(-XS,YF)])
# ---------------- B DECK in cut out letters and the bracket above them (drawing)
def letters(F,x,z,t=.030,m='bronze'):   # capitals of 1911 (Goudy), a large B and small capitals as in the drawing; outlines from tex_restrecep.py
    import json; from mathutils import Vector; from mathutils.geometry import tessellate_polygon
    G=json.load(open('tex/rr_letters.json')); o=np.array(F(0,0,0),float); D=lambda u,v,d:np.array(F(u,v,d),float)-o
    def out(P,ref): P=np.array(P,float); n=np.cross(P-P[0],np.roll(P,-1,0)-P[0]).sum(0); P=P if n@ref>0 else P[::-1]; KEEP.add(CID[0]); add(m,[tuple(p) for p in P],[tuple(range(len(P)))],[[(0,0)]*len(P)])
    for ch,h,gap in(('B',.46,.20),('D',.32,.045),('E',.32,.050),('C',.32,.045),('K',.32,0)):
        g=G[ch]
        for grp in g['p']:
            L=[[(x+u*h,z+v*h) for u,v in l] for l in grp]; flat=[p for l in L for p in l]; [out([F(*flat[i],t) for i in tri],D(0,0,1)) for tri in tessellate_polygon([[Vector((*p,0)) for p in l] for l in L])]
            for l in L: [out([F(*p,0),F(*q,0),F(*q,t),F(*p,t)],D(q[1]-p[1],p[0]-q[0],0)) for p,q in zip(l,l[1:]+l[:1])]
        x+=g['w']*h+gap
letters(lambda u,v,d:SHF(-u,v,d),-.96,4.50)
@piece('rr_brack',.8,.35,2.2,body=(),src='G10671: an oval light in a ribbon frame, urn above, tapering foot')
def brack(lo=False):
    m='bronze'; n=20 if not lo else 10; T=np.linspace(0,2*pi,n+1); F=lambda u,v,d:(u,d,v); P=lambda a,b,d:[(a*math.cos(t),d,b*math.sin(t)) for t in T]; tube(m,P(.265,.365,.10),.038,6 if not lo else 4,cap=False); add('opal',[(0,.17,0)]+[(.235*math.cos(t)*.72,.145,.335*math.sin(t)*.72) for t in T[:-1]]+[(.245*math.cos(t),.095,.345*math.sin(t)) for t in T[:-1]],[(0,1+i,1+(i+1)%n) for i in range(n)]+[(1+i,1+n+i,1+n+(i+1)%n,1+(i+1)%n) for i in range(n)],[[(0,0)]*3]*n+[[(0,0)]*4]*n)
    [add(m,[(x*.30,0,z) for x,z in E]+[(x*.30,.075,z) for x,z in E],[tuple(range(len(E),2*len(E)))]+[(i,(i+1)%len(E),(i+1)%len(E)+len(E),i+len(E)) for i in range(len(E))],[[(0,0)]*len(E)]+[[(0,0)]*4]*len(E)) for E in([(-1.0,-.42),(-.55,-.60),(.55,-.60),(1.0,-.42),(1.18,.0),(1.0,.46),(.45,.62),(-.45,.62),(-1.0,.46),(-1.18,0)],)]
    lathe(m,[(0,-1.13),(.035,-1.10),(.055,-1.05),(.030,-1.0),(.055,-.95),(.105,-.88),(.120,-.80),(.075,-.74),(.110,-.70),(.165,-.62),(.17,-.56),(0,-.55)],(0,.10,0),10 if not lo else 6); lathe(m,[(0,.56),(.12,.58),(.13,.64),(.06,.67),(.05,.71),(.10,.76),(.115,.84),(.085,.90),(.05,.93),(.06,.97),(.030,1.05),(0,1.10)],(0,.10,0),10 if not lo else 6)
    if lo: return
    for s in(-1,1): tube(m,crom([(s*.30,.09,-.34),(s*.38,.09,-.20),(s*.33,.09,.0),(s*.37,.09,.22),(s*.42,.09,.40),(s*.36,.09,.50),(s*.31,.09,.42)],4),np.linspace(.030,.018,25),5); tube(m,crom([(s*.17,.10,.60),(s*.24,.10,.70),(s*.20,.10,.86),(s*.25,.10,.98)],4),.018,5); [ball(m,(s*(.20+.055*i),.10,-.47-.02*i),(.045,.045,.055),n=3,m=6) for i in range(3)]
    for k in range(10): t=k*pi/5+.3; ball(m,(.265*math.cos(t),.135,.365*math.sin(t)),(.030,.022,.050),n=3,m=5,rot=np.array([[math.cos(t-pi/2),0,-math.sin(t-pi/2)],[0,1,0],[math.sin(t-pi/2),0,math.cos(t-pi/2)]]))
far('rr_brack')(lambda:brack(True)); onwall('rr_brack',SHF,0.,0.,6.38); lamp(0,SY+.42,6.38,34,(1,.80,.55),.2)
# ---------------- cut glass bowls in the ceiling, chequerwise (drawing: about 14 in across)
def bowl(lo=False):
    n=28 if not lo else 10; lathe('orm',[(.36,0),(.375,-.030),(.350,-.060),(.300,-.070),(.300,-.095),(.540,-.100),(.585,-.112),(.612,-.140),(.612,-.165),(.590,-.190),(.552,-.196)] if not lo else [(.36,0),(.35,-.06),(.30,-.09),(.60,-.12),(.60,-.18),(.55,-.196)],(0,0,0),n)
    B=[(.566,-.180),(.556,-.245),(.522,-.315),(.452,-.385),(.350,-.440),(.230,-.476),(.115,-.490)] if not lo else [(.566,-.180),(.50,-.345),(.115,-.490)]; T=np.linspace(0,2*pi,n+1); pr=np.array(B); L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; L/=L[-1]
    grid('glass',[[(r*math.cos(a),r*math.sin(a),z) for r,z in B] for a in T],[[(a/(2*pi),1-l) for l in L] for a in T])
    lathe('orm',[(.128,-.482),(.134,-.505),(.104,-.530),(.058,-.550),(.034,-.566),(0,-.570)] if not lo else [(.13,-.485),(0,-.56)],(0,0,0),12 if not lo else 6); ball('ball',(0,0,-.598),.038,n=5 if not lo else 3,m=8 if not lo else 5)
    if not lo:
        for t in np.arange(32)*pi/16: c,q=math.cos(t),math.sin(t); add('orm',[(.608*c-q*w,.608*q+c*w,z) for w,z in((-.050,-.118),(.050,-.118),(0,-.190))]+[(.640*c,.640*q,-.150)],[(0,1,3),(1,2,3),(2,0,3)],[[(0,0)]*3]*3)   # leaves cast on the rim
piece('rr_bowl',1.2,1.2,.8,body=(),src='G10671')(bowl); far('rr_bowl')(lambda:bowl(True)); LC,LE=(1,.85,.655),176; mid=lambda r:(r[0]+r[1])/2; LP=[]
for s in(-1,1): LP+=[(s*mid(XA),mid((YR[i][0],min(YR[i][1],-255.1)))) for i in(0,2)]+[(s*mid(XB),mid(YR[i])) for i in(1,3,5,7,9)]+[(s*mid(XC),mid(YR[i])) for i in(0,2,4,6,8)]+[(s*mid(XM[2]),mid(YM))]
for x,y in LP: put('rr_bowl',x,y,HC+.25); k_=abs(x)<XB[0]; lamp(x,y,HC-.90,LE*((1.30 if abs(x)<9 else .62 if y>-258 else .85) if k_ else .77 if abs(x)<XC[0] else .92),(1,.90,.74) if k_ else LC,.35)   # strengths fitted to the staircase's floor along the common line
# ---------------- Louis XVI armchairs and sofas: carved walnut frames, back and sides of cane, a loose pad of carmine silk with applied ornament
class Shell:
    """a curved back that runs round into the arms. C: half of the plan from the middle of the back to the front of the arm; tops: (share of that length, height); rk: how far the top leans out; arm: height of the arm"""
    def __init__(s,C,tops,rk,z0=1.14,arm=2.36):
        P=crom([(x,y,0) for x,y in C],8)[:,:2]; l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; s.L=l[-1]; s.l=l/l[-1]; s.P=P; T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; s.N=np.c_[T[:,1],-T[:,0]]; s.rk=rk; s.z0=z0; s.arm=arm; q=[crom([(a,b,0) for a,b in t],6)[:,:2] for t in tops]; s.t=np.vstack(q)
    def top(s,a): return float(np.interp(abs(a),s.t[:,0],s.t[:,1]))
    def at(s,a,z):
        b=abs(a); f=lambda c:float(np.interp(b,s.l,c)); k=np.clip((z-s.z0)/2.35,0,1.12)*float(np.interp(b,*s.rk)); x=f(s.P[:,0])+f(s.N[:,0])*k; y=f(s.P[:,1])+f(s.N[:,1])*k
        if b>.8: y+=(float(np.interp((z-s.z0)/(s.arm-s.z0),(.0,.18,.42,.72,1.),(1.90,1.82,1.665,1.565,1.60)))-s.P[-1,1])*((b-.8)/.2)**1.3
        return (x*(1 if a>=0 else -1),y,z)
    def cane(s,S_,m): grid('cane',[[s.at(a,s.z0+(s.top(a)-s.z0)*q) for q in np.linspace(0,1,m+1)] for a in S_],[[(a*s.L/.4167,(s.z0+(s.top(a)-s.z0)*q)/.4167) for q in np.linspace(0,1,m+1)] for a in S_])
def leafq(p,d,n,L,w,m='walt',bend=.0):   # a small pointed leaf with a midrib
    p,d,n=(np.array(q,float) for q in(p,d,n)); d/=np.linalg.norm(d)+1e-9; s=np.cross(d,n); s/=np.linalg.norm(s)+1e-9; n=np.cross(s,d); T=(0,.30,.68,1.); W=(.30,1.,.80,.0); G=[[p+d*L*t+n*(bend*t*t)-s*w*q,p+d*L*t+n*(bend*t*t+w*.55*(1-t*.6)*(t>0)),p+d*L*t+n*(bend*t*t)+s*w*q] for t,q in zip(T,W)]; grid(m,G,[[(0,0)]*3]*4)
def acan(sh,s,z0,z1,r):   # acanthus leaf that climbs the front of the arm support, five lobes on each side
    G=[]; N=12
    for i,t in enumerate(np.linspace(0,1,N)): z=z0+(z1-z0)*t; p=np.array(sh.at(s,z)); w=(.090*(1-t)**.75+.012)*(.74,.92,1.)[i%3]; o=(r+.004+.030*math.sin(pi*min(1,t*1.1+.1)))*(1. if i<N-1 else .45); G.append([p+(-w,r*.10+.018*(i%3==2),0),p+(-w*.45,o*.90,0),p+(0,o*1.14,0),p+(w*.45,o*.90,0),p+(w,r*.10+.018*(i%3==2),0)])
    grid('walt',G,[[(0,0)]*5]*N)
def fleg(x,y,h,r0,r1,tw,seg=9,flutes=7,lean=(0,0)):   # turned leg with a ring at the head, flutes, wound round when tw is set, and a small foot
    Z=np.linspace(h-.10,.17,5 if tw else 2); G=lambda R,z:[(x+lean[0]*(1-z/h)+R*math.cos(t),y+lean[1]*(1-z/h)+R*math.sin(t),z) for t in np.linspace(0,2*pi,seg+1)]; rr=lambda z:r1+(r0-r1)*(z-.17)/(h-.27)
    grid('walf',[G(rr(z),z) for z in Z],[[(j/seg*flutes+tw*(h-z),z*2) for j in range(seg+1)] for z in Z]); grid('wal',[G(R,z) for R,z in((r0*.80,h),(r0*1.28,h-.030),(r0*.92,h-.075),(r0*1.02,h-.10))],[[(j/seg*.3,k*.05) for j in range(seg+1)] for k in range(4)]); grid('wal',[G(R,z) for R,z in((r1*1.0,.17),(r1*1.38,.142),(r1*.86,.105),(r1*.98,.05),(r1*.70,.0))],[[(j/seg*.3,k*.05) for j in range(seg+1)] for k in range(5)])
PADS={}
def pad(O,c,uv,name,z0=1.21,z1=1.50,crown=.075,lo=False):   # loose pad: rounded side, a cord round the upper edge, a slightly raised top
    n=len(O); P=np.array(O,float); c=np.array(c,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[P,P[:1]],axis=0).T))]; tri=lambda q:.53+.44*abs((q/3.7)%2-1); pf=[(.965,0),(1.0,.12),(1.014,.45),(1.004,.76),(.978,.90)] if not lo else [(1.,0),(.98,1.)]; lo or PADS.setdefault(name,(P-c).round(3).tolist())
    grid('pad',[[(*(c+(P[i%n]-c)*k),z0+(z1-z0)*h) for k,h in pf] for i in range(n+1)],[[(tri(s[i]),.03+(z1-z0)*h*.9) for k,h in pf] for i in range(n+1)])
    if not lo: grid('padc',[[(*(c+(P[i%n]-c)*k),z0+(z1-z0)*h) for k,h in((.978,.88),(1.004,.94),(1.002,1.05),(.982,1.09),(.965,1.02))] for i in range(n+1)],[[(s[i]/.10,j/4) for j in range(5)] for i in range(n+1)])
    ks=(.970,.86,.66,.36) if not lo else (.98,); V=[(*(c+(p-c)*k),z1+crown*(1-((k-.0)/.97)**2.6)) for k in ks for p in P]+[(*c,z1+crown)]; m=len(ks); F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m-1) for i in range(n)]+[((m-1)*n+i,(m-1)*n+(i+1)%n,m*n) for i in range(n)]; add('pad',V,F,[[uv(V[k][0]-c[0],V[k][1]-c[1]) for k in f] for f in F])
RAIL=[(-.06,1.24),(.015,1.24),(.034,1.215),(.022,1.19)]; RAIL2=[(.022,1.19),(.026,1.145),(.022,1.095)]; RAIL3=[(.022,1.095),(.036,1.07),(.022,1.03),(-.06,1.03)]
def seatframe(sh,front,lo):
    S_=np.linspace(.93,0,6 if not lo else 3); L=[sh.at(-a,1.1)[:2] for a in S_]; path=[*front,*L,*[(-x,y) for x,y in L[-2::-1]]]; Q=[(x,y,0) for x,y in path]
    if lo: sweep('walc',Q,[(.03,1.24),(.03,1.03),(-.06,1.03)],closed=True)
    else: sweep('walc',Q,RAIL,closed=True); sweep('walk',Q,RAIL2,closed=True,uvs=(lambda l:np.asarray(l)/1.3,lambda t:tv(3,1-min(.995,max(.005,t))))); sweep('walc',Q,RAIL3,closed=True)
    p=np.array(path); N=offs([(x,y,0) for x,y in path],True); return [tuple(q) for q in p-N*.045]
def armend(sh,s,lo):
    h=sh.arm; e=np.array(sh.at(s,h)); u=lambda t:sh.z0+(h-sh.z0)*t
    if lo: tube('walc',[sh.at(s,z) for z in(h,u(.42),1.18)],.05,3,cap=False); return
    Z=[u(t) for t in(1.,.80,.56,.34,.16,.03)]; tube('wal',[sh.at(s,z) for z in Z],np.linspace(.042,.064,len(Z)),6); tube('wal',[e+(-.052,.040,-.020),e+(.052,.040,-.020)],.060,10); [(ball('walc',e+(q*.053,.040,-.020),(.016,.022,.022),n=3,m=6),tube('walc',[e+(q*.054,.040+.044*math.cos(t),-.020+.044*math.sin(t)) for t in np.linspace(0,2*pi,9)],.009,3,cap=False)) for q in(-1,1)]; leafq(e+(0,.075,.030),np.array(sh.at(s*.88,sh.top(.88)))-e+(0,0,.010),(0,.2,1),.30,.050,bend=.012); sg=1 if s>0 else -1
    x,y,_=sh.at(s,1.2); box('wal',x-.082,x+.082,y-.075,y+.088,1.005,1.262); [ball('walc',(x+a*.082,y+.006+b*.088,1.135),(.018 if a else .048,.018 if b else .048,.048),n=3,m=8) for a,b in((sg,0),(0,1))]; acan(sh,s,1.255,1.255+(h-1.255)*.62,.064)
def ribbon(P,w,n,m='walt'):   # a flat ribbon with raised edges that lies in the plane of the back; P: path (x,z), w: widths, n(x,z): depth
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]; G=[]
    for p,k,q in zip(P,N,w): G.append([(p[0]+k[0]*u*q,n(*p)+d,p[1]+k[1]*u*q) for u,d in((-1,-.012),(-.84,.024),(0,.010),(.84,.024),(1,-.012))])
    grid(m,G,[[(0,0)]*5]*len(P))
def crest(sh,span,lo):   # bow of ribbon with sprigs of leaves on the top rail (drawing)
    x,y,z=sh.at(0,sh.top(0)); y+=.052; z+=.045
    if lo: add('walc',[(-.36,y,z-.03),(-.12,y,z+.075),(.12,y,z+.075),(.36,y,z-.03)],[(0,1,2,3)],[[(0,0)]*4]); add('walc',[(-.36,y-.03,z-.03),(-.12,y-.03,z+.075),(.12,y-.03,z+.075),(.36,y-.03,z-.03)],[(3,2,1,0)],[[(0,0)]*4]); return
    D=lambda px,pz:y+.004
    for sg in(-1,1):
        C=crom([(sg*.010,0,0),(sg*.075,.062,0),(sg*.165,.082,0),(sg*.225,.040,0),(sg*.175,-.008,0),(sg*.085,-.004,0),(sg*.012,-.004,0)],3)[:,:2]; ribbon([(p,z+q) for p,q in C],np.interp(np.linspace(0,1,len(C)),(0,.2,.5,.8,1),(.014,.030,.036,.028,.012)),D)
        C=crom([(sg*.015,-.01,0),(sg*.10,-.052,0),(sg*.20,-.045,0),(sg*.29,-.085,0),(sg*.37,-.090,0)],3)[:,:2]; ribbon([(p,z+q) for p,q in C],np.interp(np.linspace(0,1,len(C)),(0,.3,.85,1),(.012,.026,.024,.004)),lambda px,pz:y+.012)
        for i,a in enumerate(np.linspace(.060,span,5)):
            p=np.array(sh.at(sg*a,sh.top(a))); q=np.array(sh.at(sg*(a+.03),sh.top(a+.03))); d=(q-p)/np.linalg.norm(q-p); L=.190-.014*i; [leafq(p+(0,.030+o,.028),d+np.array((0,.05,k)),(0,.8,.6),L,.040-.0025*i,bend=.020) for k,o in((.55,0),(-.42,.004),(.06,.020))]; i%2==1 and [ball('walc',p+d*(.05*j)+(0,.058,.050),.017,n=3,m=5) for j in(0,1)]
    ball('walc',(0,y+.024,z+.002),(.034,.030,.044),n=5,m=8); [ball('walc',(q*.020,y+.030,z+.002),(.012,.026,.040),n=4,m=6) for q in(-1,1)]
CHS=Shell([(0,.35),(.36,.37),(.62,.47),(.80,.66),(.91,.95),(.955,1.30),(.955,1.64)],[[(0,3.66),(.10,3.63),(.20,3.53),(.28,3.37),(.335,3.16)],[(.335,3.19),(.355,3.09),(.385,2.89),(.43,2.67),(.49,2.51),(.58,2.415),(.72,2.37),(1.,2.36)]],((0,.30,.45,.7,1.),(.29,.29,.20,.05,0.)))
def chair(lo=False):
    sh=CHS; k=sorted({*np.linspace(-1,1,21),-.335,.335,-.336,.336}) if not lo else (-1,-.6,-.42,-.335,-.2,0,.2,.335,.42,.6,1); sh.cane(k,5 if not lo else 1); A=np.linspace(-.335,.335,17 if not lo else 6); up=[(.290,1.14),(.296,1.75),(.316,2.4),(.332,2.9)] if not lo else [(.30,1.14),(.33,2.7)]
    tube('wal' if not lo else 'walc',[sh.at(-a,z) for a,z in up]+[sh.at(a,sh.top(a)) for a in A[(1 if not lo else 0):(-1 if not lo else None)]]+[sh.at(a,z) for a,z in up[::-1]],.052,6 if not lo else 3,cap=False)
    for s in(-1,1): tube('wal' if not lo else 'walc',[sh.at(s*a,sh.top(a)) for a in((.335,.345,.355,.37,.385,.405,.43,.46,.49,.53,.58,.65,.75,.87,1) if not lo else (.335,.385,.49,1))],.046,6 if not lo else 3,cap=not lo); armend(sh,s,lo)
    fr=[(.92,1.92),(.62,2.01),(.32,2.055),(0,2.07),(-.32,2.055),(-.62,2.01),(-.92,1.92)]; O=seatframe(sh,fr if not lo else fr[::3],lo); pad(O,(0,1.22),lambda x,y:(.25+x/4.2,.25-y/4.2),'chair',lo=lo); crest(sh,.235,lo)
    for s in(-1,1): x,y,_=sh.at(s,1.2); a,b,_=sh.at(s*.36,1.1); (fleg(x,y+.008,1.01,.072,.044,3.0),fleg(a,b+.03,1.035,.060,.037,3.0,7,7,(s*.05,-.12))) if not lo else [box('walc',p-.05,p+.05,q-.05,q+.05,0,1.03,skip='-z,+z') for p,q in((x,y),(a+s*.03,b-.04))]
piece('rr_chair',2.05,2.1,3.78,body=[(-1.0,1.0,.05,2.05,0,3.5)],src='G10671; sizes from the drawing',zc=1.9)(chair); far('rr_chair')(lambda:chair(True))
SOS=Shell([(0,.35),(.70,.35),(1.38,.36),(1.94,.43),(2.25,.63),(2.385,.95),(2.43,1.30),(2.43,1.64)],[[(0,3.52),(.17,3.49),(.34,3.42),(.49,3.31),(.60,3.17)],[(.60,3.19),(.615,3.12),(.64,2.95),(.672,2.73),(.715,2.55),(.78,2.43),(.87,2.385),(1.,2.38)]],((0,.55,.66,.8,1.),(.29,.29,.18,.05,0.)),arm=2.38)
def sofa(lo=False):
    sh=SOS; k=sorted({*np.linspace(-1,1,31),-.60,.60,-.601,.601}) if not lo else (-1,-.75,-.67,-.60,-.3,0,.3,.60,.67,.75,1); sh.cane(k,5 if not lo else 1); m='wal' if not lo else 'walc'; g=6 if not lo else 3; f=lambda x:float(np.interp(abs(x),sh.P[:,0],sh.l))*(1 if x>=0 else -1)
    tube(m,[sh.at(a,sh.top(a)) for a in(np.linspace(-.605,.605,25) if not lo else (-.60,-.3,0,.3,.60))],.052,g,cap=False); X_,Z0,ZA=1.95,2.42,1.06; sp=lambda c,n:math.copysign(abs(c)**(2/n),c); T=np.linspace(1.0,-pi-1.0,33 if not lo else 13)   # the wide oval in the middle: its upper part runs into the top rail
    tube(m,[sh.at(f(X_*sp(math.cos(t),2.5)),max(1.30,min(Z0+ZA*sp(math.sin(t),2.5 if math.sin(t)>0 else 2.1),sh.top(f(X_*sp(math.cos(t),2.5)))))) for t in T],.046,g,cap=False)
    for s in(-1,1): tube(m,[sh.at(s*a,sh.top(a)) for a in((.60,.607,.615,.627,.64,.655,.672,.692,.715,.745,.78,.83,.90,1) if not lo else (.60,.65,.72,1))],.046,g,cap=not lo); armend(sh,s,lo); lo or (tube('wal',[sh.at(s*f(1.62),z) for z in(1.14,1.45,1.78)],.036,5,cap=False),[leafq(np.array(sh.at(s*f(1.62),1.78))+(0,.05,.0),(q,.0,.75),(0,1,0),.18,.035) for q in(-1,1)],[leafq(np.array(sh.at(s*.595,3.17))+(0,.05,-.03*i),(-s*(.55+.35*i),.0,-1+.9*i),(0,1,0),.20,.040) for i in(0,1)])
    fr=[(2.39,1.92),(1.82,2.02),(1.18,2.08),(.58,2.10),(0,2.105),(-.58,2.10),(-1.18,2.08),(-1.82,2.02),(-2.39,1.92)]; O=seatframe(sh,fr if not lo else fr[::4],lo); pad(O,(0,1.22),lambda x,y:(.5+x/5.2,.75-y/4.1),'sofa',lo=lo); crest(sh,.205,lo)
    for s in(-1,1):
        x,y,_=sh.at(s,1.2); q=(s*1.95,.52); lo and [box('walc',p-.05,p+.05,r-.05,r+.05,0,1.03,skip='-z,+z') for p,r in((x,y),q)] or lo or (fleg(x,y+.008,1.01,.074,.046,3.0),fleg(*q,1.035,.062,.038,3.0,7,7,(s*.05,-.12)))
piece('rr_sofa',5.0,2.15,3.65,body=[(-2.45,2.45,.05,2.1,0,3.4)],src='G10671; sizes from the drawing',zc=1.9)(sofa); far('rr_sofa')(lambda:sofa(True))
# ---------------- tables: dark let-in top, pale rim, panelled frieze with a fluted block over every leg
def rtable(lo=False,R_=1.52,H=2.44):
    n=36 if not lo else 12; o=(0,0,0); lathe('rim',[(R_-.16,H-.135),(R_-.02,H-.115),(R_+.012,H-.075),(R_+.004,H-.030),(R_-.030,H-.006),(R_-.135,H),(R_-.142,H-.010)] if not lo else [(R_-.16,H-.135),(R_,H-.06),(R_-.03,H),(R_-.14,H)],o,n); add('ttop',[((R_-.142)*math.cos(t),(R_-.142)*math.sin(t),H-.010) for t in np.linspace(0,2*pi,n+1)[:-1]],[tuple(range(n))],[[(.5+.36*math.cos(t),.5+.72*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]])
    f=R_-.20; lathe('wal',[(f+.030,H-.135),(f+.012,H-.160),(f,H-.170),(f,H-.340),(f+.018,H-.350),(f+.026,H-.325),(f+.008,H-.385),(f-.05,H-.385)] if not lo else [(f,H-.13),(f,H-.385),(f-.05,H-.385)],o,n)
    for i in range(4):
        a=pi/4+i*pi/2; c,s=math.cos(a),math.sin(a); F=lambda u,v,d:((f+d)*c-u*s,(f+d)*s+u*c,v)
        if lo: x,y=(f-.09)*c,(f-.09)*s; box('walc',x-.055,x+.055,y-.055,y+.055,0,H-.37,skip='+z,-z'); continue
        slab('wal',F,-.125,.125,H-.385,H-.145,-.05,.035); quad('walf',[F(-.10,H-.36,.037),F(.10,H-.36,.037),F(.10,H-.17,.037),F(-.10,H-.17,.037)],[(0,0),(4,0),(4,.5),(0,.5)]); x,y=(f-.075)*c,(f-.075)*s; lathe('wal',[(.105,H-.385),(.105,H-.51),(.080,H-.53),(.055,H-.555),(.075,H-.58)],(x,y,0),8); fleg(x,y,H-.57,.082,.045,0,10,8); G=lambda u,v,d:((f+.001)*math.cos(a+pi/4+u)+d*math.cos(a+pi/4+u),(f+.001)*math.sin(a+pi/4+u)+d*math.sin(a+pi/4+u),v)
        W_=.60; U=np.linspace(-W_,W_,9); [grid('wal',[[G(u,z+w,d) for w,d in((-.010,0),(0,.010),(.010,0))] for u in U],[[(u/3,0)]*3 for u in U]) for z in(H-.325,H-.205)]; [slab('wal',G,u-.006,u+.006,H-.325,H-.205,0,.009) for u in(-W_,W_)]
piece('rr_table',2.95,2.95,2.44,body=[(-1.25,1.25,-1.25,1.25,0,2.44)],src='G10671',zc=1.6)(rtable); far('rr_table')(lambda:rtable(True))
def stable(lo=False,w=2.2,d=1.25,H=2.40):
    x,y=w/2,d/2; T=TP=lambda u,v,h:(u,v,H+h); ring('rim',T,R(-x,x,-y,y),[(.03,-.12),(.0,-.085),(-.008,-.05),(.012,-.012),(.10,0),(.106,-.010)] if not lo else [(.03,-.12),(0,-.02),(.10,0)]); rect('ttop',T,-x+.10,x-.10,-y+.10,y-.10,-.010 if not lo else -.002); b=lambda q,z0,z1,m='wal':[quad(m,[(*p,z0),(*r_,z0),(*r_,z1),(*p,z1)],[(0,0),(.5,0),(.5,.1),(0,.1)]) for p,r_ in zip(R(-x+q,x-q,-y+q,y-q),np.roll(np.array(R(-x+q,x-q,-y+q,y-q)),-1,0).tolist())]; b(.10,H-.42,H-.12)
    for s in(-1,1):
        for t in(-1,1): p,q=s*(x-.16),t*(y-.16); (box('wal',p-.075,p+.075,q-.075,q+.075,H-.44,H-.12),fleg(p,q,H-.44,.066,.038,0,9,7)) if not lo else box('walc',p-.05,p+.05,q-.05,q+.05,0,H-.12,skip='-z,+z')
    if not lo: [ring('wal',F,R(-l,l,H-.375,H-.175),[(0,0),(0,.010),(.018,.010),(.018,0)]) for F,l in((WY(-y+.10,-1),x-.36),(WY(y-.10,1),x-.36),(WX(-x+.10,-1),y-.34),(WX(x-.10,1),y-.34))]
piece('rr_tablet',2.2,1.25,2.4,body=[(-1.05,1.05,-.58,.58,0,2.4)],src='places from the later plan, form after the round table of G10671',zc=1.6)(stable); far('rr_tablet')(lambda:stable(True))
# ---------------- palms in low round tubs on bent legs (drawing: 6 ft high, tub 1.4 ft across)
def palm(lo,seed,free=None):
    r_=np.random.default_rng(seed); n=20 if not lo else 8; lathe('tubw',[(0,1.93),(.42,1.93),(.60,1.98),(.655,2.03),(.665,2.06)] if not lo else [(.42,1.93),(.66,2.05)],(0,0,0),n); lathe('walf' if 0 else 'tubw',[(.655,2.06),(.655,2.34)],(0,0,0),n); lathe('tubg',[(.665,2.34),(.70,2.37),(.70,2.42),(.665,2.45),(.61,2.45),(.60,2.38)] if not lo else [(.665,2.34),(.70,2.40),(.60,2.43)],(0,0,0),n); lathe('soil',[(.61,2.38),(0,2.42)],(0,0,0),n)
    if not lo: [box('tubg',.658*math.cos(t)-.012,.658*math.cos(t)+.012,.658*math.sin(t)-.012,.658*math.sin(t)+.012,2.075,2.325,skip='-z,+z') for t in np.arange(28)*pi/14]; lathe('tubg',[(.655,2.05),(.675,2.055),(.675,2.075),(.655,2.08)],(0,0,0),n)
    for i in range(4 if not lo else 3): a=i*2*pi/(4 if not lo else 3)+pi/4; c,s=math.cos(a),math.sin(a); C=[(.44,1.96),(.60,1.72),(.60,1.42),(.47,1.0),(.38,.55),(.42,.20),(.55,.05)] if not lo else [(.44,1.96),(.60,1.5),(.38,.5),(.55,.03)]; p=[(q*c,q*s,z) for q,z in(crom([(u,v,0) for u,v in C],3)[:,:2] if not lo else C)]; tube('tubw',p,np.linspace(.065,.030,len(p)),6 if not lo else 3); lo or ball('tubg',(.57*c,.57*s,.05),(.055,.055,.05),n=4,m=6)
    k=10 if not lo else 6
    for i in range(k):
        a=(i*2.399+r_.uniform(-.2,.2)) if free is None else free[0]+(free[1]-free[0])*((i*.618)%1); f=i/k; tp=r_.uniform(3.30,3.60)*(1-.50*f); out=(.75+.75*f)*r_.uniform(.9,1.08); ca,sa=math.cos(a),math.sin(a); C=crom([(0,2.38),(.06*out,2.4+tp*.36),(.22*out,2.4+tp*.70),(.55*out,2.4+tp*.98),(.95*out,2.4+tp*.95),(1.25*out,2.4+tp*.68)],4); m=len(C); k0=int(m*.36); P=[C[j] for j in sorted({*range(k0,m,2 if not lo else 5),m-1})]; q_=len(P); L=(.62+.14*f)*r_.uniform(.92,1.08); roll=r_.uniform(-.16,.16)
        for s_ in(-1,1): KEEP.add(CID[0]); W3=((0,0),(.52,.06),(.86,.36)) if not lo else ((0,0),(.80,.26)); vv=(.985,.42,.035) if not lo else (.985,.035); grid('frond',[[(ca*q[0]-sa*s_*w*L,sa*q[0]+ca*s_*w*L,q[1]-dz*L+s_*w*L*roll) for w,dz in W3] for q in P],[[(.015+.965*j/(q_-1),v) for v in vv] for j in range(q_)])
        lo or tube('stalk',[(ca*q[0],sa*q[0],q[1]-.010) for q in C[:m-2:2]],np.linspace(.026,.009,len(C[:m-2:2])),4)
for nm,sd,fr in(('rr_palm',3,None),('rr_palmc',5,(.12*pi,.88*pi))): piece(nm,1.4,1.4,6.0,body=[(-.62,.62,-.62,.62,0,5.)],src='G10671',zc=3.)(lambda sd=sd,fr=fr:palm(False,sd,fr)); far(nm)(lambda sd=sd,fr=fr:palm(True,sd,fr))
# ---------------- heater in a louvred case with a carved lid, one on each side of the shaft (drawing; plan)
def heat(lo=False):
    w,d,h=.82,1.06,2.80; F=WY(d,1); box('dkm',-w-.03,w+.03,0,d+.03,0,.24,skip='-z,-y'); [slab('dkm',WX(s*w,s),.0,d,.24,h,-.02,0) for s in(-1,1)]; [box('dkm',*sorted((s*w,s*(w-.13))),d-.10,d,.24,h,skip='-z,+z,-y,'+('+x' if s>0 else '-x')) for s in(-1,1)]; [box('dkm',-w+.13,w-.13,d-.10,d,a,b,skip='-y,-x,+x') for a,b in((.24,.38),(2.50,h))]
    N_=13 if not lo else 5; zz=np.linspace(.40,2.50,N_+1)
    for a,b in zip(zz,zz[1:]): quad('dkm',[(-w+.13,d-.02,a+.01),(w-.13,d-.02,a+.01),(w-.13,d-.085,b+.015),(-w+.13,d-.085,b+.015)],[(0,0),(.4,0),(.4,.05),(0,.05)]); lo or quad('dkm',[(-w+.13,d-.02,a+.01),(-w+.13,d-.055,a-.012),(w-.13,d-.055,a-.012),(w-.13,d-.02,a+.01)],[(0,0),(.05,0),(.05,.4),(0,.4)])
    Q=[(w,0,0),(w,d,0),(-w,d,0),(-w,0,0)]; sweep('dkm',Q,[(0,h-.02),(.03,h-.02),(.035,h+.01)],caps=False); sweep('dkc',Q,[(.035,h+.01),(.075,h+.04),(.100,h+.09),(.105,h+.15)],caps=False,uvs=(lambda l:np.asarray(l)/1.6,lambda t:tv(2,1-min(.995,max(.005,t))))); box('dkm',-w-.12,w+.12,0,d+.12,h+.15,h+.20,skip='-z,-y')
    if not lo: [ring('dkm',WX(s*w,s),R(.14,d-.14,.42,h-.12),[(0,.001),(0,.015),(.03,.035),(.06,.02),(.08,.003)]) for s in(-1,1)]; ring('dkm',F,R(-w+.13,w-.13,.38,2.50),[(0,.0),(-.03,.018),(-.05,0)])
for n_,s in(('rr_heat',-1),('rr_heatr',1)): piece(n_,1.74,1.12,3.04,src='G10671',zc=1.6)(heat); far(n_)(lambda:heat(True)); put(n_,s*8.62,YA+.06)   # two pieces: the free side is lit on one and in the corner on the other
# ---------------- where it all stands: near the draughtsman by the drawing, elsewhere by the later plan
def seat(name,x,y,deg,d=1.05): a=math.radians(deg); put(name,x+math.sin(a)*d,y-math.cos(a)*d,0,deg)
def to(x,y,X,Y): return math.degrees(math.atan2(-(X-x),Y-y))   # degrees that turn a seat at x,y towards X,Y
for x,y,g in((19.0,-258.4,-204),(13.75,-258.85,-112),(21.55,-261.95,0)): seat('rr_chair',x,y,g)   # the first stands free: all take their light and shade from it
for x,y,g in((-15.40,-251.25,30),(-13.95,-246.75,160),(-16.95,-258.40,204),(-18.70,-261.95,0),(-11.15,-258.45,114)): seat('rr_chair',x,y,g)   # drawn
T4=[(-21.2,-240.7),(21.24,-247.4),(21.24,-238.4)]; put('rr_table',-15.0,-249.05,0,-9); [put('rr_table',x,y) for x,y in T4]
for x,y in T4: s=1 if x>0 else -1; [seat('rr_chair',a,b,to(a,b,x,y)) for a,b in((x-s*1.35,y-2.0),(x-s*1.35,y+2.0),(x+s*2.25,y+.25))]
[seat('rr_chair',-26.95,y,-90) for y in(-255.4,-246.42,-237.4)]; [seat('rr_chair',26.95,y,90) for y in(-250.6,-243.9,-235.6)]; [seat('rr_chair',s*4.75,-258.95,s*14) for s in(-1,1)]; [seat('rr_chair',s*16.5,-231.25,180) for s in(-1,1)]
for x,y,g in((-13.90,-262.15,0),(15.30,-262.15,0),(0,-259.0,0),(-26.9,-250.85,-90),(-26.9,-242.0,-90),(26.9,-239.75,90),(-25.60,-260.80,-45),(-25.55,-232.60,-135),(25.55,-232.60,135)): seat('rr_sofa',x,y,g,1.08)
[put('rr_tablet',x,y,0,90) for x,y in((-24.55,-251.3),(-24.55,-242.5),(24.55,-240.2))]; [put('rr_palm',s*6.95,-259.25,0,s*20) for s in(-1,1)]; put('rr_palm',26.95,-247.2,0,60); [put('rr_palmc',x,y,0,g) for x,y,g in((-27.2,-262.45,-45),(-27.2,-230.95,-135),(27.2,-230.95,135))]
# ---------------- plain stand-ins for the staircase, so that light and shade are right at its edges. they stay out of the model
bow_=lambda x:-247.5-5.4*math.sqrt(max(0,1-(x/8.)**2)); bx=[-BX,-10.,-8.,*np.linspace(-7.6,7.6,9),8.,10.,BX]
for a,b in zip(bx,bx[1:]):
    ya,yb=(B1,B1) if abs(a+b)/2>10 else (-247.5,-247.5) if abs(a+b)/2>8 else (bow_(a),bow_(b)); [quad('nxw',[(a,B0,z),(a,ya,z),(b,yb,z),(b,B0,z)],[(0,0)]*4) for z in(HC+.01,9.)]; abs(a+b)/2<10 and quad('nxw',[(a,ya,HC+.01),(b,yb,HC+.01),(b,yb,9.),(a,ya,9.)],[(0,0)]*4)
for x0,x1,y0,y1 in((-28,28,-262.3,-252.8),(-28,-9.95,-252.8,B1),(9.95,28,-252.8,B1)): quad('nxw',[(x0,y0,17.95),(x1,y0,17.95),(x1,y1,17.95),(x0,y1,17.95)],[(0,0)]*4)
for x,y0,y1 in((-28,-262.3,B1),(28,-262.3,B1)): quad('nxo',[(x,y0,9.),(x,y1,9.),(x,y1,17.95),(x,y0,17.95)],[(0,0)]*4)
quad('nxo',[(-28,-262.3,9.),(28,-262.3,9.),(28,-262.3,17.95),(-28,-262.3,17.95)],[(0,0)]*4); lamp(0,-243.2,19.7,1500,(.93,.97,1.),13.,'AREA',h=12.5,to=(0,-243.2,0))
quad('nxf',[(-BX,B0,-.004),(BX,B0,-.004),(BX,B1,-.004),(-BX,B1,-.004)],[(0,0)]*4); box('nxo',-4.6,4.6,-245.5,B1,0,4.8,skip='-z'); box('nxo',-9.6,9.6,-239.5,B1,3.,7.6); quad('nxo',[(-NX,B1,0),(NX,B1,0),(NX,B1,19.),(-NX,B1,19.)],[(0,0)]*4); [quad('nxw',[(s*NX,B1,0),(s*BX,B1,0),(s*BX,B1,HC),(s*NX,B1,HC)],[(0,0)]*4) for s in(-1,1)]; [box('nxo',x-.30,x+.30,y-.30,y+.30,0,7.5,skip='-z') for x,y in((-9.85,-252.8),(0,-252.8),(9.85,-252.8),(-10,-247.5),(10,-247.5))]; quad('nxo',[(XS+.30,C0,0),(XS+.30,C1,0),(XS+.30,C1,CH),(XS+.30,C0,CH)],[(0,0)]*4)
lamp(0,-241.5,18.5,900,(.93,.97,1.),12.,'AREA',h=11.,to=(0,-241.5,0)); [lamp(s*5.,-250.7,7.,55,LC,.35) for s in(-1,1)]
c_=(-21.48,-247.81,4.86); VIEWS=dict(drawing=(c_,(c_[0]+8.75,c_[1]-4.85,c_[2]-.68),102.3),port=((-25.3,-234.,5.4),(-14.5,-262,3.2),76),stbd=((24.8,-234.5,5.4),(15.5,-263,3.4),76),mid=((-9.3,-255.4,5.3),(2.5,-260.6,4.4),72),fwd=((-18.,-262.,5.4),(-15.5,-230.,4.2),78),cafe=((15.5,-252.5,5.3),(28.1,-261.,4.4),70),chair=((-17.7,-258.2,3.9),(-19.3,-261.6,1.75),46),pad=((-19.3,-259.0,4.7),(-19.35,-261.6,1.35),42),rug=((-18.6,-255.2,5.0),(-16.6,-258.9,0),58),sofa=((-13.6,-256.7,4.6),(-14.8,-262.2,1.9),62),table=((-18.2,-250.8,4.9),(-15.0,-249.05,2.0),56),heat=((-11.9,-257.2,4.6),(-8.6,-262.8,2.3),50),lamp=((-16.6,-256.4,5.5),(-16.78,-253.4,8.2),46),corn=((-21.2,-258.2,5.6),(-22.6,-263.3,7.3),50),crest=((-13.2,-260.9,4.3),(-13.9,-262.85,3.55),24),arm=((-20.9,-260.1,3.6),(-19.7,-261.4,2.0),40),armx=((-20.35,-260.35,3.15),(-19.72,-260.98,2.36),34),armt=((-18.7,-259.6,3.3),(-19.66,-260.98,2.36),30),deck=((1.6,-255.5,5.3),(-.2,-260.2,5.0),62),baize=((-13.4,-237.2,5.3),(-12.3,-230.,3.9),66),way=((20.8,-255.2,5.3),(26.2,-263.3,3.9),64))
EYES=[(-20,-252,5.3),(-20,-238,5.),(20,-252,5.3),(20,-238,5.),(0,-256.6,5.),(-14,-257,5.),(14,-257,5.),(-24,-257,4.),(24,-257,4.),(-13.5,-232,5.),(13.5,-232,5.),(-11.5,-231.6,5.),(11.5,-231.6,5.),(-8.4,-259.8,5.5),(8.4,-259.8,5.5),(-11.6,-262.,4.6),(11.6,-262.,4.6)]
EY_=[(s*x,y,z) for s in(-1,1) for x in(11.5,14.5,18.,22.,25.5) for y in np.arange(-261.,-231.,4.) for z in(5.35,2.9) if x>13 or y<-254.8 or y>-232.9]+[(x,y,z) for x in(-8.4,-4.,0.,4.,8.4) for y in(-258.6,-256.6,-253.4) for z in(5.35,2.9)]+[(s*11.2,y,5.35) for s in(-1,1) for y in(-236.,-240.,-246.,-251.)]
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
def face_all():
    face_up(EY_)
    for n in('rr_dbl','rr_dbr','rr_ddl','rr_ddr'): TURNED.add('i_'+n); face_up([(x,q*y,z) for q in(-1,1) for x,y in((-1.4,3.4),(LW/2,3.),(LW/2,1.6),(LW+1.4,3.4)) for z in(5.4,3.2,1.2)],'i_'+n,.10)
    for n in('i_rr_heat','i_rr_heatr'): TURNED.add(n); face_up([(x,y,z) for x in(-3.,-1.,1.,3.) for y in(3.2,5.) for z in(5.4,3.4)],n,.05)
if __name__=='__main__': face_all(); finish('restrecep',EYES,VIEWS,[(-20.,-248.,5.2),(20.,-248.,5.2),(0.,-257.,5.2)],None,sky=((.6,.7,.8),.02),res=4096,exposure=1.0)
