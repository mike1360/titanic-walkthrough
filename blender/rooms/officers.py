"""The officers' house on the Boat Deck as Titanic had it in April 1912: Marconi rooms, captain's rooms, officers' cabins, staterooms T to Z, and the passages between them.
Ship frame: feet, x to starboard, y to the bow, z up from the Boat Deck. Layout measured from the officers' quarters plan by Bruce Beveridge (facts only); notes in research/rooms/officers.md.
PLAN=1 in the environment leaves the ceilings off, to look down into the rooms."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
sys.path.insert(1,os.path.join(sys.path[0],'rooms')); import _deckdoor
pi=math.pi; rs=np.random.default_rng(12); PLAN=bool(os.environ.get('PLAN')); HC=8.5; ZB=8.06; XO=22.35; XS=22.9; YA=3.7; YF=98.9; t_=.13; DW,DH=1.95,6.3; WW,WZ0,WZ1=.917,4.15,7.733; T6=6*4*math.sqrt(2)/12; T9=9*3*math.sqrt(2)/12
AT=json.load(open('tex/of_atlas.json'))
# ================ materials
WHITE=(.80,.785,.73); mat('wall',WHITE,.42,nrm='c_enamel_n.png',ns=.12,lm=True,web=dict(k='enamel')); mat('trim',WHITE,.38,web=dict(k='enamel',cut=2.2)); mat('ceil',(.79,.775,.72),.5,lm=True,web=dict(k='paint')); mat('beam',(.79,.775,.72),.45,web=dict(k='paint',cut=3.)); mat('steel',(.76,.75,.70),.45,lm=True,web=dict(k='paint'))
mat('lgreen',tex='fs_tile6_green.jpg',nrm='fs_tile6_n.png',ns=.35,rough=.30,lm=True,bakecol=(.30,.32,.22),web=dict(k='stone')); mat('lred',tex='fs_tile6_red.jpg',nrm='fs_tile6_n.png',ns=.35,rough=.30,lm=True,bakecol=(.42,.30,.22),web=dict(k='stone')); mat('lblack',tex='fs_tile6_black.jpg',nrm='fs_tile6_n.png',ns=.35,rough=.25,lm=True,bakecol=(.32,.30,.25),web=dict(k='stone')); mat('lframe',tex='sf_lino.jpg',rough=.34,lm=True,bakecol=(.651,.606,.500),web=dict(k='stone')); mat('lino',tex='c_lino.jpg',rough=.34,lm=True,bakecol=(.163,.046,.022),web=dict(k='stone'))
mat('carpet',tex='of_cap.jpg',nrm='c_carpet_n.png',rough=.95,ns=.7,lm=True,bakecol=(.073,.071,.034)); mat('carp2',tex='sf_trel.jpg',nrm='c_carpet_n.png',rough=.95,ns=.8,lm=True,bakecol=(.081,.152,.033),web=dict(k='pile')); mat('rug',tex='of_rug.jpg',nrm='c_carpet_n.png',rough=.95,ns=.6,bakecol=(.148,.091,.066),web=dict(k='pile',cut=.9)); mat('fringe',(.62,.54,.38),.95,web=dict(k='cloth'))
mat('mahog',tex='of_mahog.jpg',rough=.24,bakecol=(.112,.021,.0065),web=dict(k='varnish',cut=1.1)); mat('mahd',(.082,.0165,.0062),.24,web=dict(k='varnish')); mat('oakw',tex='of_oak.jpg',rough=.36,lm=True,bakecol=(.44,.263,.104),web=dict(k='varnish')); mat('oakt',tex='of_oak.jpg',rough=.34,bakecol=(.44,.263,.104),web=dict(k='varnish',cut=1.4)); mat('oakm',(.36,.205,.078),.34,web=dict(k='varnish',cut=2.))
mat('moq',tex='of_moq.jpg',nrm='of_moq_n.png',rough=.95,ns=.5,bakecol=(.075,.073,.070),web=dict(k='pile',cut=.7,tint=[.84,.80,.68])); mat('pipe',(.030,.040,.068),.8,web=dict(k='cloth')); mat('rep',tex='of_rep.jpg',rough=.92,bakecol=(.26,.046,.034),web=dict(k='cloth',cut=.6)); mat('rpipe',(.16,.030,.024),.85,web=dict(k='cloth')); mat('quilt',tex='of_quilt.jpg',nrm='of_quilt_n.png',rough=.92,ns=.8,bakecol=(.80,.78,.71),web=dict(k='linen',cut=.6)); mat('linen',tex='c_linen.jpg',nrm='c_linen_n.png',rough=.9,ns=.6,bakecol=(.75,.74,.70),web=dict(k='linen',cut=.5)); mat('blank',tex='of_blank.jpg',rough=.98,bakecol=(.745,.69,.57),web=dict(k='cloth',cut=.6))
mat('curt',tex='of_cret.jpg',rough=.88,two=True,bakecol=(.70,.62,.47),web=dict(cut=.8)); mat('cloth',(.085,.135,.088),.9,two=True,web=dict(k='cloth',cut=.9)); mat('navy',(.0085,.0105,.0190),.88,two=True,web=dict(k='cloth',cut=.6)); mat('gold',(.70,.47,.16),.4,.9); mat('canvas',(.72,.69,.60),.9,web=dict(k='canvas')); mat('leath',tex='s_leather.jpg',nrm='s_leather_n.png',rough=.42,ns=.5,bakecol=(.10,.035,.018),web=dict(k='cloth',cut=.8))
mat('brass',(.66,.46,.2),.28,1.); mat('brassp',(.74,.60,.36),.14,1.); mat('frost',(1.,.93,.80),.35,emit=1.0,two=True); mat('nickel',(.66,.65,.62),.18,1.); mat('steelb',(.60,.59,.57),.24,.95); mat('cop',(.66,.30,.14),.25,1.); mat('bronze',(.20,.120,.055),.34,.85); mat('iron',(.030,.029,.028),.5,.3,web=dict(k='iron')); mat('galv',(.42,.44,.45),.42,.75); mat('mach',(.027,.037,.032),.38,web=dict(k='paint'))
mat('china',(.84,.84,.81),.09,web=dict(k='glaze')); mat('porc',(.84,.835,.80),.12,web=dict(k='glaze')); mat('marble',tex='c_marble.jpg',rough=.12,bakecol=(.7,.67,.62),web=dict(k='stone')); mat('slate',(.0125,.0135,.0150),.34,web=dict(k='stone')); mat('ebon',(.0115,.0100,.0092),.26,web=dict(k='varnish')); mat('cable',(.017,.016,.016),.62); mat('silkw',(.055,.085,.050),.8)
mat('paper',tex='of_atlas.jpg',rough=.85,bakecol=(.78,.72,.60),web=dict(k='paint')); mat('dial',tex='of_atlas.jpg',rough=.14,bakecol=(.70,.66,.58),web=dict(k='glaze')); mat('engr',tex='of_atlas.jpg',rough=.28,bakecol=(.016,.014,.012),web=dict(k='varnish')); mat('plate',tex='of_atlas.jpg',rough=.32,metal=.75,bakecol=(.45,.29,.09)); mat('chart',tex='of_chart.jpg',rough=.85,bakecol=(.78,.70,.55),web=dict(k='paint')); mat('white',(.80,.78,.71),.85); mat('books',tex='r_books.jpg',rough=.7,bakecol=(.12,.07,.04)); mat('dark',(.013,.012,.012),.7)
mat('pane',(.85,.9,.9),.03,web=dict(clear=1)); mat('mirror',(.66,.67,.66),.02,1.); mat('shade',(1,.80,.58),.5,emit=2.1,two=True); mat('portg',(.50,.58,.64),.05,emit=.32); mat('bulb',(1,.84,.62),.4,emit=6.); mat('fire',(1,.26,.05),.9,emit=1.3,web=dict(fire=1)); mat('sash',(.72,.69,.62),.4)
# ================ frames. Facing a wall: u to the viewer's right from c, v up from z, d towards the viewer. Always right-handed, so small things face outwards without a vote
def fr(side,w,c=0.,z=0.):
    return {'W':lambda u,v,d:(w+d,c+u,z+v),'E':lambda u,v,d:(w-d,c-u,z+v),'S':lambda u,v,d:(c-u,w+d,z+v),'N':lambda u,v,d:(c+u,w-d,z+v)}[side]
L0=fr('S',0.); FL=lambda z:(lambda u,v,d:(u,v,z+d))   # FL: a level surface at height z, u = x, v = y
def put(n,side,w,c,z=0.): INST.setdefault(n,[]).append({'W':(w,c,z,-90.),'E':(w,c,z,90.),'S':(c,w,z,0.),'N':(c,w,z,180.)}[side])
def shape(n): GRP[0]='i_'+n
def main(): GRP[0]='main'
def bx(m,F,a,b,c,e,d0,d1,g=None,skip='b'):
    """box on a wall frame; skip letters f b l r t o (front, back, left, right, top, under); g: which way the grain runs, u v or d"""
    if a>b: a,b=b,a
    if c>e: c,e=e,c
    D=(b-a,e-c,abs(d1-d0)); ga=int(np.argmax(D)) if g is None else 'uvd'.index(g); s=a*1.7+c*.9+d0*.37
    C={'f':[(a,c,d1),(b,c,d1),(b,e,d1),(a,e,d1)],'b':[(b,c,d0),(a,c,d0),(a,e,d0),(b,e,d0)],'l':[(a,c,d0),(a,c,d1),(a,e,d1),(a,e,d0)],'r':[(b,c,d1),(b,c,d0),(b,e,d0),(b,e,d1)],'t':[(a,e,d1),(b,e,d1),(b,e,d0),(a,e,d0)],'o':[(a,c,d0),(b,c,d0),(b,c,d1),(a,c,d1)]}
    for i,(k,p) in enumerate(C.items()):
        if k in skip: continue
        fx=2 if k in 'fb' else 0 if k in 'lr' else 1; ax=[q for q in(0,1,2) if q!=fx]; U=ga if ga in ax else ax[0]; V=[q for q in ax if q!=U][0]; quad(m,[F(*q) for q in p],[(q[U]/4+s*.13+i*.21,q[V]/2+s*.31+i*.17) for q in p])
def rc(a,b,c,e,r,n=4):   # rectangle with round corners, anticlockwise
    P=[]
    for cx,cy,t0 in((b-r,c+r,-pi/2),(b-r,e-r,0),(a+r,e-r,pi/2),(a+r,c+r,pi)): P+=[(cx+r*math.cos(t),cy+r*math.sin(t)) for t in np.linspace(t0,t0+pi/2,n+1)]
    return P
def cel(n,x0=0,x1=1,y0=0,y1=1): a,b,c,e=AT[n]; return (a+(b-a)*x0,a+(b-a)*x1,c+(e-c)*y0,c+(e-c)*y1)
def pic(m,F,n,a,b,c,e,d=.004,**k): rect(m,F,a,b,c,e,d,uv=cel(n,**k))
def disc(m,F,u,v,r,d,n=None,seg=20,uvc=None):
    T=np.linspace(0,2*pi,seg+1)[:-1]; uv=[(0.,0.)]*seg
    if n: a,b,c,e=AT[n]; uv=[((a+b)/2+(b-a)*.49*math.cos(t),(c+e)/2+(e-c)*.49*math.sin(t)) for t in T]
    add(m,[F(u+r*math.cos(t),v+r*math.sin(t),d) for t in T],[tuple(range(seg))],[uv])
def turn(m,F,u,v,prof,seg=12):   # lathe standing out from a wall: prof (r,d) from the wall outwards
    T=np.linspace(0,2*pi,seg+1); grid(m,[[F(u+r*math.cos(t),v+r*math.sin(t),d) for r,d in prof] for t in T],[[(k*.05,t/6.3) for k in range(len(prof))] for t in T])
def up(m,F,u,d,z,prof,seg=12):   # lathe standing upright at depth d on a frame
    p=F(u,z,d); lathe(m,prof,p,seg)
def tb(m,F,P,r,seg=6,k=0,cap=True): Q=[F(*p) for p in P]; tube(m,crom(Q,k) if k else Q,r,seg,cap=cap)
def bl(m,F,p,r,n=5,m_=8): ball(m,F(*p),r,n=n,m=m_)
def fl(m,F,a,b,c,e,d=0.,w=.075,h=.035): frame(m,F,a,b,c,e,[(0,d),(0,d+h),(w*.55,d+h*1.25),(w,d)])   # panel moulding
# ================ rooms: inner faces x0 x1 y0 y1. openings where two spaces run together: (side, from, to)
RM={}; DR=[]; WN=[]
def rm(n,x0,x1,y0,y1,style='strip',floor='lgreen',opens=(),dado=None,hc=HC): RM[n]=dict(b=(x0,x1,y0,y1),st=style,fl=floor,op=list(opens),dado=dado,hc=hc)
Li,Lo=-13.1,-10.05; pc0,pc1=Li+t_,Lo-t_; sc0,sc1=-pc1,-pc0
# first class, port and starboard
rm('Z',-XO,-12.98,YA,15.37,'panel','carp2'); rm('Y',-XO,-16.08,15.63,24.67,'panel','carp2'); rm('bath',-XO,-16.08,24.93,30.2,'steel','lblack'); rm('wc',-XO,-16.08,30.75,33.77,'steel','lblack')
rm('X',-XO,Li-t_,34.03,39.17,'panel','carp2',[('N',-XO,-19.53)]); rm('Xa',-XO,-19.53,39.17,40.47,'panel','carp2',[('S',-XO,-19.53)])
rm('W',sc1+.26,XO,YA,12.37,'panel','carp2'); rm('U',sc1+.26,XO,12.63,20.02,'panel','carp2'); rm('T',sc1+.26,XO,20.28,27.82,'panel','carp2')
rm('fp',-15.82,Li-t_,15.63,33.77,'panel','lframe',[('E',15.63,18.22)]); rm('pc1',-12.72,pc1,YA,18.22,'panel','lframe',[('E',16.03,18.22),('W',15.63,18.22)]); rm('fpj',Li-t_,-12.72,15.63,18.22,'panel','lframe',[('W',15.63,18.22),('E',15.63,18.22)]); rm('cc',pc1,sc0,16.03,18.22,'panel','lframe',[('W',16.03,18.22),('E',16.03,18.22)]); rm('sc1',sc0,sc1,YA,27.82,'panel','lframe',[('W',16.03,18.22)])
# officers, port
rm('six',-19.27,Li-t_,39.43,45.97,'strip','lgreen',[('W',40.73,45.97)]); rm('sixa',-XO,-19.27,40.73,45.97,'strip','lgreen',[('E',40.73,45.97)]); rm('dp',-XO,pc0,46.23,48.97,'strip','lred',[('E',46.23,48.97)]); rm('fifth',-XO,Li-t_,49.23,57.62); rm('third',-XO,Li-t_,57.88,67.07); rm('second',-XO,Li-t_,67.33,76.27); rm('first',-XO,Li-t_,76.53,87.12); rm('chief',-XO,Li-t_,87.38,YF,'chief')
rm('cs',pc0,sc1,28.08,30.82,'strip','lred',[('N',pc0,pc1),('N',sc0,sc1)]); rm('pc2',pc0,pc1,30.82,79.27,'strip','lred',[('S',pc0,pc1),('W',46.23,48.97)]); rm('pc3',pc0,pc1,79.53,YF,'strip','lred',[('E',95.6,YF)])
# officers, starboard
rm('pantry',sc1+.26,XO,28.08,33.77,'steel','lino'); rm('smoke',sc1+.26,XO,34.03,48.97,'strip','lgreen'); rm('sp',sc1,XO,49.23,51.97,'strip','lred',[('W',49.23,51.97)]); rm('fourth',sc1+.26,XO,52.23,59.77); rm('sc2',sc0,sc1,30.82,76.17,'strip','lred',[('S',sc0,sc1),('E',49.23,51.97)])
rm('clav',sc1+.26,XO,60.03,67.07,'steel','lblack'); rm('cbed',sc1+.26,XO,67.33,76.17,'cbed','carpet'); rm('csit',sc0,XO,76.43,93.17,'oak','carpet'); rm('nav',sc0,XO,93.43,YF,'strip','lgreen')
# centre
rm('silent',-12.7,-4.55,18.9,27.5,'match','lino'); rm('marconi',-4.1,3.5-t_,18.40,27.82,'marconi','lino'); rm('mbed',3.5+t_,Lo*-1-t_,18.40,27.82,'strip','lino')
rm('lavwc',-9.92,-7.4-.08,31.08,36.5-.08,'steel','lblack'); rm('lav',-7.4+.08,-2.4-.08,31.08,41.57,'steel','lblack',[('W',36.58,41.57)]); rm('lava',-9.92,-7.32,36.58,41.57,'steel','lblack',[('E',36.58,41.57)]); rm('lavb',-2.4+.08,4.1,31.08,37.1-.08,'steel','lblack'); rm('oil',-2.4+.08,4.1,37.1+.08,41.57,'steel','lino'); rm('stew',4.3,9.92,31.08,41.57,'strip','lino')
rm('chart',-9.92,.6-.08,88.73,95.37,'strip','lgreen'); rm('pilot',.6+.08,9.92,88.73,95.37)
# doors: axis of the wall normal, its two faces, opening from-to, hinge at a or b, room side it opens into (+1 / -1 along the axis), kind
def dr(n,ax,p0,p1,a,b,hinge,into,kind='swing',h=DH,plate=None,ps=0): c=(a+b)/2; g=round(c*2)/2; c=c if kind in('shut','stairs') else g+min(.2,max(-.2,c-g)); w=DW if kind not in('open','stairs','deck') else b-a; DR.append(dict(n=n,ax=ax,p=(p0,p1),a=c-w/2,b=c+w/2,hinge=hinge,into=into,k=kind,h=h,plate=plate,ps=ps))
P=lambda c:(c-t_,c+t_)
dr('aftP','y',3.3,YA,-12.70,-10.75,'b',1,'stairs',h=6.6); dr('aftS','y',3.3,YA,10.75,12.75,'a',1,'stairs',h=6.6)
dr('Z','x',-12.98,-12.72,10.4,12.35,'a',-1,plate='LZ',ps=1); dr('Y','x',*P(-15.95),19.4,21.3,'a',-1,'hook',plate='LY',ps=1); dr('bath','x',*P(-15.95),25.5,27.4,'a',-1,plate='P13',ps=1); dr('wc','x',*P(-15.95),31.2,33.1,'a',-1,ps=1); dr('X','y',33.77,34.03,-15.25,-13.35,'b',1,plate='LX',ps=-1)
dr('six','y',45.97,46.23,-17.1,-15.2,'b',-1,'hook',plate='P8',ps=1); dr('fifth','y',48.97,49.23,-17.0,-15.1,'b',1,plate='P7',ps=-1); dr('third','x',*P(Li),58.6,60.5,'b',-1,'hook',plate='P5',ps=1); dr('second','x',*P(Li),67.6,69.5,'b',-1,plate='P4',ps=1); dr('first','x',*P(Li),76.75,78.65,'b',-1,'hook',plate='P3',ps=1); dr('chief','x',*P(Li),87.45,89.35,'b',-1,'hook',plate='P2',ps=1); dr('pc','y',*P(79.4),-12.52,-10.62,'b',1,'hook')
dr('W','x',*P(-Li),7.05,8.95,'a',1,plate='LW',ps=-1); dr('U','x',*P(-Li),16.3,18.2,'a',1,'hook',plate='LU',ps=-1); dr('T','x',*P(-Li),22.55,24.45,'a',1,plate='LT',ps=-1); dr('sc','y',*P(27.95),10.62,12.52,'a',-1,'hook',plate='P19',ps=-1)
dr('pantry','x',*P(-Li),28.33,30.23,'a',1,'hook',plate='P16',ps=-1); dr('pansmoke','y',*P(33.9),14.2,16.1,'a',1); dr('smoke','x',*P(-Li),46.3,48.2,'a',1,'hook',plate='P17',ps=-1); dr('fourth','y',51.97,52.23,16.5,18.4,'a',1,'hook',plate='P6',ps=-1); dr('clav','x',*P(-Li),61.3,63.2,'a',1,ps=-1); dr('lavbed','y',*P(67.2),13.75,15.65,'a',1,'hook'); dr('bedsit','y',*P(76.3),13.5,15.4,'a',1,'curtain'); dr('csit','y',*P(76.3),10.5,12.4,'a',-1,'hook',plate='P1',ps=-1); dr('sitnav','y',*P(93.3),11.1,13.0,'a',-1,'hook')
dr('lift','x',9.92,sc0,13.3,15.2,'a',-1,'shut',plate='P18',ps=1); dr('marconi','y',*P(27.95),-2.55,-.65,'a',-1,'hook',plate='P14',ps=1); dr('mbed','x',*P(3.5),25.25,27.15,'b',1,'hook'); dr('silent','x',-4.55,-4.1,25.2,27.1,'a',1,'silent')
dr('lav','x',pc1,-9.92,37.75,39.65,'a',1,plate='P12',ps=-1); dr('lavwc','x',-7.48,-7.32,34.45,36.35,'a',1); dr('lavb','x',-2.48,-2.32,34.4,36.3,'a',1,'hook',plate='P13',ps=-1); dr('oil','x',-2.48,-2.32,38.4,40.3,'b',1); dr('fan','y',41.57,41.83,-6.2,-4.3,'a',1,'shut'); dr('stew','x',9.92,sc0,33.15,35.05,'a',-1,plate='P15',ps=1)
# out to the deck and the wheelhouse: this file makes the inside wall, lining and leaf
dr('deckP','x',-XO-.4,-XO,*_deckdoor.OPEN[-1],'a',1,'deck',h=_deckdoor.HEAD); dr('deckS','x',XO,XO+.4,*_deckdoor.OPEN[1],'a',-1,'deck',h=_deckdoor.HEAD); dr('navw','x',Lo*-1-.13,sc0,95.7,97.6,'b',1,'wheel'); dr('chart','y',95.37,95.63,-6.4,-4.5,'a',-1,'wheel'); dr('pilot','y',95.37,95.63,5.2,7.1,'b',-1,'wheel')
for y in(90.15,8.3,20.32,26.4,32.4,35.6,44.65,53.65,62.9,71.95,77.95,84.15,96.15): WN.append(('W',y))
for y in(8.2,14.3,23.3,32.1,35.5,44.4,56.55,62.85,71.85,80.8,87.1,96.0): WN.append(('E',y))
WN.append(('N',16.25))
def holes(n,side):
    """what is cut out of one wall of a room: whole gaps, doors, windows"""
    x0,x1,y0,y1=RM[n]['b']; X=dict(W=x0,E=x1,S=y0,N=y1)[side]; ax='x' if side in 'WE' else 'y'; lo,hi=(y0,y1) if ax=='x' else (x0,x1); g=[(a,b) for s,a,b in RM[n]['op'] if s==side]; d=[(q['a'],q['b'],q['h']) for q in DR if q['ax']==ax and min(abs(q['p'][0]-X),abs(q['p'][1]-X))<.02 and lo-.01<=(q['a']+q['b'])/2<=hi+.01]; w=[]
    if side in 'WEN' and abs(abs(X)-XO)<.01 or (side=='N' and abs(X-YF)<.01): w=[(c-WW,c+WW) for s,c in WN if s==side and lo<c<hi]
    return g,d,w
def wallf(side,X): return {'W':WX(X,1),'E':WX(X,-1),'S':WY(X,1),'N':WY(X,-1)}[side]
def free(lo,hi,H):   # stretches of wall left between holes
    P=[lo];
    for a,b in sorted(H): P+=[a,b]
    P+=[hi]; return [(a,b) for a,b in zip(P[::2],P[1::2]) if b-a>.12]
def strip(F,u,z0,z1):   # cover strip over a joint between two wall boards: flat with a bead each side (paired lines in the photograph of the Marconi room)
    slab('trim',F,u-.13,u+.13,z0,z1,0,.022); [slab('trim',F,u+s*.165-.035,u+s*.165+.035,z0,z1,0,.045) for s in(-1,1)]
CORN=[(0,7.72),(.05,7.72),(.07,7.80),(.13,7.86),(.15,8.00),(.15,8.06),(0,8.06)]   # close under the beams, over the window heads
def corn(m,F,a,b): grid(m,[[F(u,v,d) for d,v in CORN] for u in(a,b)],[[(u/4,k*.06) for k in range(len(CORN))] for u in(a,b)])
BULB=[(0.,0.),(0.,-.44),(.23,-.44),(.23,-.395),(.045,-.395),(.045,0.)]
def beam(x0,x1,y,m='beam'): grid(m,[[(x,y+d,HC+v) for d,v in BULB] for x in(x0,x1)],[[(0,0)]*len(BULB)]*2,flip=True)
FSP=dict(lino=4,lblack=5)
def shell(n):
    r=RM[n]; x0,x1,y0,y1=r['b']; st=r['st']; wm={'oak':'oakw','steel':'steel','match':'steel'}.get(st,'wall'); fsc={'lframe':(4.,4.),'lino':(6,6),'carpet':(2.25,2.25),'carp2':(4,4)}.get(r['fl'],(T6,T6))
    ks=FSP.pop(r['fl'],1); [rect(r['fl'],FL(0.),x0,x1,y0+(y1-y0)*i/ks,y0+(y1-y0)*(i+1)/ks,sc=fsc) for i in range(ks)]
    if not PLAN and n!='silent': rect('ceil',lambda u,v,d:(u,v,HC),x0,x1,y0,y1)
    if not PLAN:
        k=0
        for i in range(32):
            y=YA+1.35+3.044*i
            if y0+.12<y<y1-.36: beam(x0,x1,y)
    for side in 'WESN':
        X=dict(W=x0,E=x1,S=y0,N=y1)[side]; lo,hi=(y0,y1) if side in 'WE' else (x0,x1); g,d,w=holes(n,side); F=wallf(side,X)
        if any(b-a>hi-lo-.05 for a,b in g): continue
        H=[(a,b,0,HC) for a,b in g]+[(a,b,0,h) for a,b,h in d]+[(a,b,WZ0,WZ1) for a,b in w]; wallr(wm,F,lo,hi,0,HC,H,**(dict(turn=True) if st=='oak' else {}))
        for a,b,h in d:   # a strip of wall narrower than the architrave beside a door is taken for the back of the architrave and turned round: give it a face of its own
            for p_,q_ in((lo,a),(b,hi)):
                if .02<q_-p_<.3: P_,Q_=F(p_,0,.002),F(q_,HC,.012); box(wm,*[f(P_[i],Q_[i]) for i in range(3) for f in(min,max)])
        low=free(lo,hi,[(a,b) for a,b in g]+[(a-.19,b+.19) for a,b,h in d]); high=free(lo,hi,[(a,b) for a,b in g]+[(a-.24,b+.24) for a,b,h in d]+[(a-.27,b+.27) for a,b in w]); gap=free(lo,hi,g)
        tm='oakm' if st=='oak' else 'trim'
        for a,b in low: slab({'chief':'mahd','cbed':'oakm'}.get(st,tm),F,a,b,0,.42,0,.055); slab({'chief':'mahd','cbed':'oakm'}.get(st,tm),F,a,b,.42,.47,0,.075)
        if st!='steel':
            for a,b in gap: corn(tm,F,a,b)
        if st in('strip','marconi') and hi-lo>2.6 and not(n=='marconi' and side=='S'):
            m=max(1,round((hi-lo)/3.1)); us=[lo+(hi-lo)*(i+.5)/m for i in range(m)] if m>1 or hi-lo>3.6 else []
            for u in us:
                if any(a+.3<u<b-.3 for a,b in high): strip(F,u,.47,7.72)
        if st=='panel':
            for a,b in low:
                m=max(1,round((b-a)/2.1)); wd=(b-a)/m; [fl(tm,F,a+i*wd+.14,a+(i+1)*wd-.14,.66,2.62) for i in range(m) if wd>.45]; slab(tm,F,a,b,2.80,2.88,0,.05); slab(tm,F,a,b,2.88,2.95,0,.085)
            for a,b in high:
                m=max(1,round((b-a)/2.1)); wd=(b-a)/m; [fl(tm,F,a+i*wd+.14,a+(i+1)*wd-.14,3.12,7.42) for i in range(m) if wd>.45]
        if st=='oak':
            for a,b in low:
                m=max(1,round((b-a)/1.55)); wd=(b-a)/m; [(fl('oakm',F,a+i*wd+.17,a+(i+1)*wd-.17,.70,2.72,w=.10,h=.045)) for i in range(m) if wd>.5]; slab('oakm',F,a,b,2.95,3.03,0,.06); slab('oakm',F,a,b,3.03,3.11,0,.11)
            for a,b in high:
                m=max(1,round((b-a)/1.55)); wd=(b-a)/m
                for i in range(m):
                    if wd>.5: fl('oakm',F,a+i*wd+.17,a+(i+1)*wd-.17,3.30,6.55,w=.10,h=.045); fl('oakm',F,a+i*wd+.17,a+(i+1)*wd-.17,6.72,7.46,w=.08,h=.04)
        if st in('chief','cbed'):   # a dado in polished wood, white above
            w1,w2=('mahog','mahd') if st=='chief' else ('oakt','oakm')
            for a,b in low:
                rect(w1,F,a,b,.47,2.9,.012); m=max(1,round((b-a)/2.0)); wd=(b-a)/m; [fl(w2,F,a+i*wd+.14,a+(i+1)*wd-.14,.66,2.70,.012) for i in range(m) if wd>.45]; slab(w2,F,a,b,2.9,2.98,0,.05); slab(w2,F,a,b,2.98,3.06,0,.10)
            for a,b in high: m=max(1,round((b-a)/2.0)); wd=(b-a)/m; [fl('trim',F,a+i*wd+.14,a+(i+1)*wd-.14,3.22,7.42) for i in range(m) if wd>.45]
        if st=='match':   # narrow beaded boards on the inner skin of the silent room
            for a,b in low: [slab('trim',F,u-.018,u+.018,.47,7.72,0,.02) for u in np.arange(a+.22,b-.05,.42)]
        if st=='steel':   # steel bulkhead with angle stiffeners
            for a,b in high: [bx('beam',fr(side,X,0.),*( (u,u+.035) if side in 'WN' else (-u-.035,-u)),.47,HC,0,.17) for u in np.arange(math.ceil((a+.3)/2.4)*2.4,b-.2,2.4)]
for n in RM: shell(n)
# the open end of the port corridor, where it runs into the wheelhouse
jamb('trim',lambda u,v,d:(d,u,v),95.6,YF,0,HC,pc1-.0,pc1+.4)
# ================ doors: lining, architrave both sides, leaf
def lining(q):
    F=(lambda u,v,d:(d,u,v)) if q['ax']=='x' else (lambda u,v,d:(u,d,v)); p0,p1=q['p']; a,b,h=q['a'],q['b'],q['h']; m='oakm' if q['k']=='stairs' or q['n'] in('csit','bedsit','sitnav') else 'trim'
    s0,s1=(p0+p1)/2-.012,(p0+p1)/2+.05; own=q['k']!='stairs'   # the staircase room brings lining, stops and leaf of its two doors
    if own: jamb(m,F,a,b,0,h,p0,p1)
    if own and q['k']!='curtain': [slab(m,F,x,y,0,h,s0,s1) for x,y in((a,a+.03),(b-.03,b))]; slab(m,F,a,b,h-.05,h,s0,s1)
    zs=_deckdoor.SILL if q['k']=='deck' else 0.
    if zs: box('trim',p0,p1,a,b,0,zs)   # steel sill against the sea
    if own: rect('brass' if q['k'] in('deck','wheel','silent') else 'mahd',lambda u,v,d:F(u,zs+.012,v),a,b,p0,p1)
    for p,s in((p0,-1),(p1,1)):
        if (q['k'] in('stairs','deck','wheel') and s!=ins(q)): continue
        G=lambda u,v,d,p=p,s=s:F(u,v,p+s*d); frame(m,lambda u,v,d:G(u,max(v,.0),d),a,b,-.3,h,[(-.20,0),(-.20,.05),(-.15,.075),(-.05,.05),(0,.03),(0,0)])
def ins(q): return {'aftP':1,'aftS':1,'deckP':1,'deckS':-1,'navw':1,'chart':-1,'pilot':-1}.get(q['n'],0)
for q in DR:
    if q['k']!='silent': lining(q)
    c0=(q['p'][0]+q['p'][1])/2; a,b=q['a'],q['b']; w=b-a; hp=a if q['hinge']=='a' else b; shut=(0. if hp==a else 180.) if q['ax']=='y' else (90. if hp==a else -90.)
    # which way it turns (seen from above, +1 anticlockwise) to open towards 'into'
    dirv=(1 if hp==a else -1); trn=(q['into']*dirv) if q['ax']=='y' else (-q['into']*dirv)
    at=(c0,hp) if q['ax']=='x' else (hp,c0); off=.09*q['into']; at=(at[0]+off,at[1]) if q['ax']=='x' else (at[0],at[1]+off)
    if q['k'] in('swing','wheel'): swing('door',at[0],at[1],.03,shut,w,trn)
    elif q['k']=='shut': INST.setdefault('door',[]).append((*at,.03,shut))
    elif q['k']=='hook': INST.setdefault('door',[]).append((*at,.03,shut+trn*(97 if q['n'] not in('pc','sc','csit') else 94)))
    elif q['n']=='deckP': swing('ddoorp',at[0],at[1],_deckdoor.SILL+.04,shut,w,trn)
    if q['plate']:   # name plate over the door (brass) or beside it (white enamel letter, first class)
        s=q['ps']; X=q['p'][0] if s<0 else q['p'][1]; sd={('x',-1):'E',('x',1):'W',('y',-1):'N',('y',1):'S'}[(q['ax'],s)]; G=fr(sd,X,(a+b)/2,0)
        if q['plate'][0]=='L': bx('nickel',G,-.13,.13,DH+.33,DH+.59,0,.012); pic('dial',G,q['plate'],-.12,.12,DH+.34,DH+.58,.016)
        else: pic('plate',G,q['plate'],-.55,.55,DH+.32,DH+.476,.014); bx('brass',G,-.55,.55,DH+.32,DH+.476,0,.012)
def doorleaf(m='trim',lite=False,wood='mahog'):
    w,h=DW-.04,DH-.05; box(m,0.02,w,-.062,.062,0,h)
    if lite: return
    for s in(1,-1):
        G=(lambda u,v,d:(u,-.062-d,v)) if s>0 else (lambda u,v,d:(w+.02-u,.062+d,v));
        for c,e in((.42,2.45),(3.0,5.85)): frame(m,G,.27,w-.25,c,e,[(0,0),(0,.022),(.045,.028),(.085,-.012)]); rect(m,G,.355,w-.335,c+.085,e-.085,-.0119 if 0 else .001)
        k=(w-.13) if s>0 else .15; bx(wood,G,k-.075,k+.075,3.42,4.12,0,.016,'v'); turn('brass',G,k,3.12,[(.075,0),(.075,.018),(.03,.03),(.028,.10),(.075,.13),(.085,.17),(.06,.21),(0,.22)],10); turn('brass',G,k,2.90,[(.035,0),(.035,.014),(0,.016)],8)
    [box('brass',-.012,.05,-.075,.075,z,z+.28) for z in(.75,3.0,5.2)]
shape('door'); doorleaf(); shape('door~'); doorleaf(lite=True)
def deckdoor(): _deckdoor.leaf(sys.modules['kit'],lambda u,v,d:(u,-d,v),('trim','bronze','brass','portg'))   # outer door: rooms/_deckdoor.py
shape('ddoorp'); deckdoor(); main()   # the starboard one stands open on deck and belongs to the Boat Deck
# ================ windows: opening 22 x 43 in, bronze frame, the top third hinged at its head, the lower part hinged at the side
shape('win'); a_=WW; h_=WZ1-WZ0; HT=1.18
W0=fr('S',0.,0.,WZ0)
frame('trim',W0,-a_,a_,0,h_,[(-.25,0),(-.25,.05),(-.18,.08),(-.06,.055),(0,.02),(0,0)]); jamb('trim',W0,-a_,a_,0,h_,0,-.5); bx('mahog',W0,-a_-.30,a_+.30,-.10,.0,-.42,.15,skip='')
frame('bronze',W0,-a_,a_,0,h_,[(0,-.36),(.055,-.36),(.055,-.50)]); bx('bronze',W0,-a_,a_,h_-HT-.05,h_-HT+.05,-.48,-.34)
for c,e in((.055,h_-HT-.05),(h_-HT+.05,h_-.055)):
    Q=rc(-a_+.055,a_-.055,c,e,.17,3); ring('bronze',W0,Q,[(0,-.44),(0,-.345),(.075,-.345),(.10,-.44)]); poly('pane',W0,rc(-a_+.13,a_-.13,c+.075,e-.075,.12,3),-.41)
    # the metal left in the square corners outside the rounded sash
    for sx in(-1,1):
        for sz in(-1,1): cx,cz=sx*(a_-.055),(e if sz>0 else c); add('bronze',[W0(cx,cz,-.40)]+[W0(cx-sx*.17*(1-math.sin(t)),cz-sz*.17*(1-math.cos(t)),-.40) for t in np.linspace(0,pi/2,4)],[(0,1,2,3,4) if sx*sz<0 else (0,4,3,2,1)],[[(0,0)]*5])
for z in(.35,1.2,2.05): bx('bronze',W0,-a_+.03,-a_+.09,z-.08,z+.08,-.40,-.29)
tb('brass',W0,[(-.13,.12,-.345),(-.12,.13,-.27),(0,.13,-.24),(.12,.13,-.27),(.13,.12,-.345)],.017,6,3); bx('brass',W0,a_-.17,a_-.08,1.0,1.25,-.345,-.31); tb('brass',W0,[(a_-.125,1.12,-.31),(a_-.125,1.12,-.27),(a_-.125,.92,-.25)],.016,6)
shape('win~'); bx('trim',W0,-a_-.25,-a_,-.05,h_+.25,0,.06); bx('trim',W0,a_,a_+.25,-.05,h_+.25,0,.06); bx('trim',W0,-a_,a_,h_,h_+.25,0,.06); jamb('trim',W0,-a_,a_,0,h_,0,-.5); bx('mahog',W0,-a_-.30,a_+.30,-.10,.0,-.42,.15); frame('bronze',W0,-a_,a_,0,h_,[(0,-.36),(.13,-.36),(.13,-.44)]); bx('bronze',W0,-a_,a_,h_-HT-.12,h_-HT+.12,-.48,-.34); rect('pane',W0,-a_+.1,a_-.1,.1,h_-.1,-.41)
main()
for sd,c in WN: put('win',sd,{'W':-XO,'E':XO,'N':YF}[sd],c)
def winlight(sd,c,e=85): F=fr(sd,{'W':-XO,'E':XO,'N':YF}[sd],c,0.); lamp(*F(0,5.95,-.30),e,(.86,.93,1.),1.7,'AREA',h=3.3,to=F(0,4.8,6))
for sd,c in WN: winlight(sd,c)
# ================ ceiling lights: opal bowl in a brass ring; plain white porcelain holder in the working rooms
shape('lamp'); lathe('shade',[(0,-.40),(.13,-.385),(.24,-.32),(.30,-.22),(.32,-.13)],(0,0,0),16); lathe('brass',[(.32,-.15),(.36,-.13),(.365,-.07),(.33,-.04)],(0,0,0),16); lathe('trim',[(.33,-.045),(.40,-.03),(.41,0.)],(0,0,0),16); ball('brass',(0,0,-.42),.028,n=4,m=6); [ball('brass',(.375*math.cos(t),.375*math.sin(t),-.09),.022,n=3,m=5) for t in(0,2.1,4.2)]
shape('lamp~'); lathe('shade',[(0,-.40),(.24,-.32),(.32,-.13)],(0,0,0),8); lathe('brass',[(.32,-.15),(.40,0)],(0,0,0),8)
shape('lampw'); lathe('porc',[(0,-.30),(.075,-.30),(.085,-.24),(.075,-.12),(.17,-.09),(.19,-.05),(.19,0)],(0,0,0),14); lathe('bulb',[(0,-.66),(.05,-.65),(.10,-.57),(.115,-.49),(.09,-.40),(.05,-.33),(.045,-.30)],(0,0,0),12); main()
LAMPS=[]
def light(x,y,e=62,w=False,z=HC):
    e*=1. if w else 3.1; LAMPS.append((x,y)); INST.setdefault('lampw' if w else 'lamp',[]).append((x,y,z,0.)); lamp(x,y,z-(.95 if w else .72),e,(1,.86,.66),.22)
def nb(y): k=round((y-YA-1.35)/3.044-.5)+.5; return YA+1.35+3.044*k+.1   # half way between two beams
light(-.3,23.4,285,True); light(-8.4,20.4,240,True); light(6.6,23.4,230,True)
for n,x,y,e in(('Z',-17.4,9.5,62),('Y',-18.4,20.4,55),('bath',-19,27.4,45),('wc',-19,32.2,30),('X',-17,36.4,50),('W',17.6,8,58),('U',17.6,16.4,52),('T',17.6,24,52),('fp',-14.5,21,34),('fp',-14.5,30,34),('pc1',-11.45,8.5,40),('pc1',-11.45,17.3,34),('cc',0,17.2,40),('sc1',11.57,8.5,40),('sc1',11.57,17.2,34),('sc1',11.57,24,34),('six',-17.3,42.8,54),('dp',-17.5,47.6,34),('fifth',-17.4,53.5,62),('third',-17.4,62.4,62),('second',-17.4,71.8,62),('first',-17.4,81.6,66),('chief',-17.6,93,70),('cs',-7,29.5,34),('cs',6,29.5,34),('pc2',-11.57,37,34),('pc2',-11.57,51.5,34),('pc2',-11.57,62.5,34),('pc2',-11.57,73,34),('pc3',-11.57,85,34),('pc3',-11.57,93.5,34),('pantry',17.6,30.9,55),('smoke',17.7,37.6,56),('smoke',17.7,45.6,56),('sp',17.5,50.6,34),('fourth',17.6,56,60),('sc2',11.57,37,34),('sc2',11.57,51.5,34),('sc2',11.57,64,34),('sc2',11.57,73,30),('clav',17.4,63.5,56),('cbed',17.6,71.6,62),('csit',14.4,81.2,112),('csit',17.8,89,112),('nav',16.4,96.1,55),('lavwc',-8.7,33.8,30),('lav',-4.9,37,40),('lava',-8.6,39.2,24),('lavb',.9,34.2,44),('oil',.9,39.4,34),('stew',7.2,36.4,50),('chart',-4.6,92,60),('pilot',5.2,92,56)): light(x,nb(y),e)
# ================ the Marconi instruments. Shapes from the Marconi company's Handbook of Technical Instruction (1914 printing), pages 186 to 208 and 238 to 246
def studs(F,u,v,r,d,n,a0=0.,a1=2*pi,q=.022,m='brass'):   # contact studs round a dial, angles clockwise from the top
    for a in np.linspace(a0,a1,n,endpoint=abs(a1-a0)<6.2): x,y=u+math.sin(a)*r,v+math.cos(a)*r; T=np.linspace(0,2*pi,6)[:-1]; add(m,[F(x+q*math.cos(t),y+q*math.sin(t),d+.012) for t in T]+[F(x+q*1.15*math.cos(t),y+q*1.15*math.sin(t),d) for t in T],[(0,1,2,3,4)]+[(i+5,(i+1)%5+5,(i+1)%5,i) for i in range(5)],[[(0,0)]*5]+[[(0,0)]*4]*5)
def term(F,u,v,d,k=1.): up('brass',F,u,d,v,[(.030*k,0),(.030*k,.02*k),(.014*k,.03*k),(.014*k,.075*k),(.034*k,.085*k),(.034*k,.115*k),(.012*k,.12*k),(.012*k,.14*k),(.026*k,.15*k),(.026*k,.175*k),(0,.18*k)],8)
def knob(F,u,v,r,d,h=.09,m='ebon'): turn(m,F,u,v,[(r,d),(r,d+h*.85),(r*.92,d+h),(0,d+h)],16)
def flex(F,P,r=.013,m='cable',k=6): tb(m,F,P,r,5,k,cap=False)
def tubed(m,F,u0,u1,v,d,r,seg=18): T=np.linspace(0,2*pi,seg+1); grid(m,[[F(u,v+r*math.sin(t),d+r*math.cos(t)) for u in(u0,u1)] for t in T],[[(u/4,t*r/2) for u in(u0,u1)] for t in T])   # drum lying along u
def cap_(m,F,u,v,d,r,s,seg=18): T=np.linspace(0,2*pi,seg+1)[:-1]; T=T if s>0 else T[::-1]; add(m,[F(u,v+r*math.sin(t),d+r*math.cos(t)) for t in T],[tuple(range(seg))],[[(0,0)]*seg])
def drumu(m,F,u0,u1,v,d,r,seg=18): tubed(m,F,u0,u1,v,d,r,seg); cap_(m,F,u1,v,d,r,-1,seg); cap_(m,F,u0,v,d,r,1,seg)
def condtop(F,u,z,d,cd,k=1.):   # disc condenser: brass drum, engraved ebonite disc, ebonite knob on top
    up('brass',F,u,d,z,[(.205*k,0),(.205*k,.15*k)],18); up('ebon',F,u,d,z,[(.245*k,.15*k),(.245*k,.175*k)],18); p=F(u,z+.176*k,d); T=np.linspace(0,2*pi,19)[:-1]; a,b,c,e=AT[cd]; add('engr',[(p[0]+.245*k*math.cos(t),p[1]+.245*k*math.sin(t),p[2]) for t in T],[tuple(range(18))],[[((a+b)/2+(b-a)*.49*math.cos(t+pi),(c+e)/2+(e-c)*.49*math.sin(t+pi)) for t in T]]); up('ebon',F,u,d,z+.177*k,[(.115*k,0),(.118*k,.055*k),(.105*k,.07*k),(0,.07*k)],14); up('brass',F,u,d,z+.247*k,[(.022*k,0),(.018*k,.012*k),(0,.014*k)],6)
def tuner(F,u,z,d):   # multiple tuner: teak box, ebonite top and front, three condensers, tuning switch
    w,D,h=.90,.36,.50; f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-w,w,.03,h,-D,D); bx('mahd',f,-w-.03,w+.03,0,.04,-D-.03,D+.03); bx('mahd',f,-w-.02,w+.02,h,h+.018,-D-.02,D+.02)
    quad('engr',[f(-w,h+.0185,D),f(w,h+.0185,D),f(w,h+.0185,-D),f(-w,h+.0185,-D)],R(*cel('ttop'))); quad('engr',[f(-w+.01,.06,D+.004),f(w-.01,.06,D+.004),f(w-.01,h-.01,D+.004),f(-w+.01,h-.01,D+.004)],R(*cel('tfront')))
    for i,a in enumerate((-.60,-.02,.56)): condtop(f,a,h+.018,-.10,f'cd{i}'); bx('brass',f,a+.17,a+.21,h+.02,h+.15,.05,.075); bx('brass',f,a+.16,a+.22,h+.02,h+.03,.05,.12)
    for a in(-.86,-.32,.27,.84): term(f,a,h+.018,-.24)
    up('brass',f,-.72,.22,h+.018,[(.06,0),(.06,.025),(.045,.03),(.045,.11),(.07,.12),(.07,.17),(.03,.18),(.05,.19),(.05,.22),(0,.225)],12)   # micrometer spark gap
    for a in(.08,.26,.46): bx('nickel',f,a-.03,a+.03,h+.02,h+.09,.19,.25)
    tb('nickel',f,[(.26,h+.09,.22),(.47,h+.12,.21)],.014); bl('ebon',f,(.50,h+.125,.21),.024)
    for a,n in((-.52,22),(.32,24)): studs(f,a,.255,.165,D+.004,n,.45,2*pi-.45); knob(f,a,.255,.085,D+.006,.08); turn('brass',f,a,.255,[(.02,D+.086),(.012,D+.096),(0,D+.097)],6)
    for a in(-.02,.68): studs(f,a,.40,.10,D+.004,4,-.6,.6); studs(f,a,.12,.10,D+.004,3,pi-.6,pi+.6); tb('ebon',f,[(a-.05,.36,D+.02),(a+.07,.13,D+.02)],.026,6)
    tb('nickel',f,[(-.02,.33,D+.035),(.64,.33,D+.035)],.007,4); tb('nickel',f,[(.05,.16,D+.035),(.74,.16,D+.035)],.007,4)
    g=lambda a,b,c:f(w+c,b,-a); turn('ebon',g,0,.27,[(.03,0),(.03,.07),(.10,.075),(.105,.13),(.09,.145),(0,.145)],14)   # intensifier handle on the right-hand end
def valves(F,u,z,d):   # valve receiver: two Fleming valves standing between two condensers
    w,D,h=.72,.36,.44; f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-w,w,.03,h,-D,D); bx('mahd',f,-w-.03,w+.03,0,.04,-D-.03,D+.03); bx('ebon',f,-w-.01,w+.01,h,h+.02,-D-.01,D+.01); bx('ebon',f,-w+.02,-.16,.06,h-.02,D,D+.012); studs(f,-.44,.23,.15,D+.012,20,.4,2*pi-.4); knob(f,-.44,.23,.08,D+.012,.08)
    condtop(f,-.42,h+.02,-.05,'cd3',.92); condtop(f,.44,h+.02,-.05,'cd3',.92)
    for a in(-.07,.10):
        up('ebon',f,a,-.05,h+.02,[(.055,0),(.055,.05),(.035,.06),(.035,.11),(0,.11)],10); up('brass',f,a,-.05,h+.13,[(.036,0),(.036,.05),(.0,.05)],10); up('pane',f,a,-.05,h+.18,[(.034,0),(.052,.05),(.052,.12),(.030,.17),(0,.18)],10); tb('cop',f,[(a-.018,h+.20,-.05),(a,h+.30,-.05),(a+.018,h+.20,-.05)],.006,4,3)
    for a in(-.62,-.22,.20,.64): term(f,a,h+.02,.24)
    for a in(.12,.32,.52): turn('brass',f,a,.24,[(.03,D),(.03,D+.03),(.014,D+.04),(0,D+.042)],8)
def maggie(F,u,z):   # magnetic detector, hung on the wall: two discs carrying a slow iron band past magnets and coils, under a glazed cover
    w,h,D=.80,.36,.42; f=lambda a,b,c:F(u+a,z+b,c); bx('mahog',f,-w,w,-h,h,0,D); bx('mahd',f,-w-.03,w+.03,-h-.03,-h+.02,0,D+.05); bx('mahd',f,-w-.03,w+.03,h-.02,h+.03,0,D+.05)
    frame('mahog',f,-w,w,-h+.02,h-.02,[(0,D),(0,D+.15),(.075,D+.15),(.075,D)]); rect('pane',f,-w+.07,w-.07,-h+.09,h-.09,D+.135); rect('ebon',f,-w+.07,w-.07,-h+.09,h-.09,D+.003)
    for a in(-.46,.46): turn('ebon',f,a,0,[(.205,D+.005),(.215,D+.03),(.19,D+.045),(.215,D+.06),(.205,D+.075),(0,D+.075)],22); turn('brass',f,a,0,[(.045,D+.076),(.03,D+.10),(0,D+.102)],8)
    for s in(-1,1): tb('steelb',f,[(-.46,s*.20,D+.047),(.46,s*.20,D+.047)],.009,4)   # the iron band
    for a in(-.10,.10):
        tb('cop',f,[(a-.055,.20,D+.047),(a+.055,.20,D+.047)],.030,8); tb('ebon',f,[(a-.065,.20,D+.047),(a-.05,.20,D+.047)],.045,8); tb('ebon',f,[(a+.05,.20,D+.047),(a+.065,.20,D+.047)],.045,8)
        for s in(-1,1): T=np.linspace(0,pi,8); tb('steelb',f,[(a+s*.0-.045,.15,D+.09)]+[(a-.045*math.cos(t),-.02-.045*math.sin(t),D+.09) for t in T]+[(a+.045,.15,D+.09)],.016,5)
    bx('brass',f,-.20,.20,.02,.07,D+.08,D+.115)
    for i,a in enumerate((-.36,-.12,.12,.36)): term(f,a,h+.03,D-.10,.9)
    g=lambda a,b,c:f(w+c,b,-a); tb('brass',f,[(w,.02,.2),(w+.30,.02,.2)],.018,8); tb('brass',f,[(w+.29,.12,.2),(w+.29,-.08,.2)],.014,6); [bl('brass',f,(w+.29,q,.2),.022,4,6) for q in(.12,-.08)]; bl('brass',f,(w+.29,.02,.2),.030,4,8); tb('brass',f,[(w,-.16,.28),(w+.09,-.16,.28)],.012,6); g2=lambda a,b,c:f(w+c,b,-a); turn('brass',g2,-.28,-.16,[(.04,.09),(.04,.12),(0,.12)],8)
def coil(F,u,z,d):   # ten-inch emergency coil: a long low drum in its cradle (photograph: about nine inches high)
    f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-.98,.98,.03,.20,-.40,.40); bx('mahd',f,-1.02,1.02,0,.05,-.44,.44); bx('mahd',f,-1.0,1.0,.19,.225,-.42,.42); c=.50
    drumu('ebon',f,-.70,.70,c,0,.255,26); [drumu('ebon',f,a-.035,a+.035,c,0,.325,26) for a in(-.72,.72)]; [tubed('ebon',f,a-.02,a+.02,c,0,.268,26) for a in(-.36,0,.36)]; bx('ebon',f,-.68,.68,.22,.30,-.18,.18); [tb('brass',f,[(-.74,c+q,w_),(.74,c+q,w_)],.012,6) for q,w_ in((.292,.12),(.292,-.12))]
    drumu('cop',f,-.90,-.755,c,0,.05,10); drumu('steelb',f,.755,.86,c,0,.05,10)
    for s in(-1,1):   # spark points on brass pillars on the end cheeks
        p=f(s*.72,c+.32,0); lathe('brass',[(.035,0),(.035,.015),(.016,.02),(.016,.12),(.032,.13),(.032,.18),(0,.19)],p,10); tb('brass',f,[(s*.90,c+.47,0),(s*.24,c+.47,0)],.011,6); bl('brass',f,(s*.24,c+.47,0),.026 if s>0 else .018,4,8); tb('ebon',f,[(s*.90,c+.47,0),(s*1.08,c+.47,0)],.022,8)
    bx('brass',f,-.95,-.88,.225,.74,-.045,.045); bx('steelb',f,-.865,-.848,.25,.66,-.03,.03); turn('brass',lambda a,b,q:f(-.95-q,b,a),0,.60,[(.05,0),(.05,.05),(.02,.06),(.02,.12),(.045,.13),(.045,.16),(0,.16)],10)   # hammer break
    for a in(-.55,-.35,.75,.92): term(f,a,.225,.33,1.0)
    bx('ebon',f,.42,.66,.225,.28,.24,.38); tb('brass',f,[(.54,.31,.31),(.54,.41,.36)],.014,6); bl('ebon',f,(.54,.42,.365),.03,4,8)
def billi(F,u,z,d): up('ebon',F,u,d,z,[(.085,0),(.085,.03),(.066,.035),(.066,.40),(0,.40)],12); up('brass',F,u,d,z+.40,[(.070,0),(.070,.03),(.03,.035),(.03,.07),(.05,.075),(.05,.10),(0,.10)],12); up('brass',F,u,d,z+.03,[(.072,0),(.072,.02)],12)   # tubular tuning condenser
def block(F,u,z,d,n=5,w=.62): f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-w/2-.03,w/2+.03,0,.035,-.15,.15); bx('ebon',f,-w/2,w/2,.035,.065,-.12,.12); [term(f,-w/2+.07+(w-.14)*i/(n-1),.065,q,.95) for i in range(n) for q in(-.055,.055)]
def pad(F,u,z,d,a,h=.17,cell_='form0',w=.729,l=.479):   # pad of message forms in a spring clip
    c,s=math.cos(a),math.sin(a); f=lambda x,b,y:F(u+x*c-y*s,z+b,d+x*s+y*c); bx('mahog',f,-w/2-.03,w/2+.03,0,.03,-l/2-.05,l/2+.03); bx('white',f,-w/2,w/2,.03,h,-l/2,l/2,skip='bt'); quad('paper',[f(-w/2,h,l/2),f(w/2,h,l/2),f(w/2,h,-l/2),f(-w/2,h,-l/2)],R(*cel(cell_))); [quad('white',[f(-w/2+.02*i,h*.4+.03*i,l/2+.004+.002*i),f(w/2-.015*i,h*.4+.03*i,l/2+.004+.002*i),f(w/2-.015*i,h*.4+.03*i+.01,l/2+.004),f(-w/2+.02*i,h*.4+.03*i+.01,l/2+.004)],[(0,0)]*4) for i in range(3)]; bx('iron',f,-.26,.26,h,h+.05,-l/2-.02,-l/2+.10); tb('steelb',f,[(-.24,h+.06,-l/2-.02),(.24,h+.06,-l/2-.02)],.022,6)
def mkey(F,u,z,d):   # manipulating key with its side lever
    f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-.24,.24,0,.05,-.42,.42); bx('ebon',f,-.20,.20,.05,.085,-.38,.38); [bx('brass',f,s*.10-.022,s*.10+.022,.085,.25,-.07,.05) for s in(-1,1)]; tb('brass',f,[(-.14,.21,-.01),(.14,.21,-.01)],.017,8); tb('brass',f,[(0,.21,-.34),(0,.21,.24)],.026,8); up('ebon',f,0,.29,.20,[(.03,-.03),(.03,.02),(.085,.03),(.095,.06),(.07,.085),(0,.09)],14); up('brass',f,0,-.30,.085,[(.05,0),(.05,.07),(.02,.08),(.02,.18),(.045,.19),(.045,.22),(0,.22)],10); up('brass',f,0,.12,.085,[(.045,0),(.045,.05),(.018,.06),(.018,.10),(0,.10)],8); [term(f,a,.085,-.25) for a in(-.14,.14)]; tb('steelb',f,[(.0,.235,-.18),(.0,.30,-.22),(.10,.32,-.20)],.008,4)
def phones(F,u,z,d):   # double headgear telephones, set down on the desk
    f=lambda a,b,c:F(u+a,z+b,d+c)
    for s in(-1,1): g=lambda a,b,q,s=s:f(s*.20+a,.02+q,-b); turn('ebon',g,0,0,[(.125,0),(.125,.05),(.10,.075),(.055,.08),(.05,.065),(0,.065)] if 0 else [(.125,0),(.125,.05),(.105,.075),(.045,.075),(.03,.055),(0,.055)],16); turn('nickel',g,0,0,[(.127,.012),(.127,.035)],16); tb('nickel',f,[(s*.20,.05,-.12),(s*.21,.07,-.20)],.012,5)
    tb('nickel',f,[(-.21,.07,-.18),(-.20,.10,-.40),(-.10,.12,-.55),(0,.12,-.60),(.10,.12,-.55),(.20,.10,-.40),(.21,.07,-.18)],.012,4,5); tb('leath',f,[(-.15,.12,-.52),(0,.135,-.61),(.15,.12,-.52)],.026,6,4)
    flex(f,[(-.20,.03,.13),(-.10,.02,.26),(.05,.02,.30),(.20,.03,.13)],.010,'silkw'); flex(f,[(.05,.02,.30),(.10,.02,.42),(-.05,.02,.52),(.02,.02,.62)],.012,'silkw')
def clock(F,u,z,h,m,r=.40,dial='clock',case='mahd'):   # round clock: hours, minutes
    turn(case,F,u,z,[(r*1.28,0),(r*1.28,.07),(r*1.20,.13),(r*1.05,.17),(r*1.02,.15)],28); turn('brass',F,u,z,[(r*1.05,.155),(r*1.03,.18),(r*.98,.17),(r*.97,.145)],28); disc('dial',F,u,z,r*.985,.146,dial,28)
    for a,l,w in(((h+m/60)*pi/6,.50,.040),(m*pi/30,.80,.026)):
        e=lambda x,y:(u+(x*math.cos(a)+y*math.sin(a))*r,z+(-x*math.sin(a)+y*math.cos(a))*r); add('ebon',[F(*e(x,y),.156 if l<.6 else .160) for x,y in((-w,-.14),(w,-.14),(w*1.5,l*.62),(0,l),(-w*1.5,l*.62))],[(0,1,2,3,4)],[[(0,0)]*5])
    turn('ebon',F,u,z,[(.03*r/.4,.15),(.03*r/.4,.168),(0,.17)],8)
def bracket(F,u,z,e=0,shade_=True):   # electric wall bracket: brass rose and arm, bell shade of clear glass turned upwards (photograph)
    turn('brass',F,u,z,[(.15,0),(.15,.025),(.11,.05),(.05,.07),(.04,.12)],14); tb('brass',F,[(u,z,.10),(u,z-.05,.24),(u,z-.03,.36),(u,z+.06,.40)],.022,8,4); up('brass',F,u,.40,z+.05,[(.03,0),(.055,.02),(.055,.09),(.045,.10)],10); up('bulb',F,u,.40,z+.14,[(.035,0),(.075,.07),(.085,.14),(.06,.21),(0,.235)],10)
    if shade_: up('frost',F,u,.40,z+.12,[(.055,0),(.085,.05),(.10,.13),(.13,.22),(.21,.30)],16); up('brass',F,u,.40,z+.09,[(.062,0),(.062,.04)],10)
    if e: lamp(*F(u,z+.30,.62),e,(1,.80,.58),.10)
def bell(P,r,F,m='brass'): tb(m,F,P,r,12,6); u,z,d=P[-1]; up(m,F,u,d,z-.22,[(r*2.05,0),(r*1.9,.02),(r*1.35,.10),(r*1.08,.22),(r,.24)],16); lathe('dark',[(0,.20),(r*.95,.20),(r*1.25,.09),(r*1.80,.015),(r*2.0,.002)],F(u,z-.22,d),14)
def sheets(F,u,z,d,a,n,w=.729,h=.479,cell_='form0',m=1):   # a small pile of forms lying on the desk, turned by a
    for i in range(m):
        b=a+(i*.09 if i%2 else -i*.05); c,s=math.cos(b),math.sin(b); q=[(x*c-y*s,x*s+y*c) for x,y in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]; t=z+n*.004+i*.006
        quad('paper',[F(u+x,t,d-y) for x,y in q],R(*cel(cell_)))
        if i==0:
            for k in range(4): p,r_=q[k],q[(k+1)%4]; quad('white',[F(u+p[0],z,d-p[1]),F(u+r_[0],z,d-r_[1]),F(u+r_[0],t,d-r_[1]),F(u+p[0],t,d-p[1])],[(0,0)]*4)
def battens(F,a,b,c,e,m='sash'): bx(m,F,a-.06,b+.06,c-.06,c+.03,0,.09); bx(m,F,a-.06,b+.06,e-.03,e+.06,0,.09); bx(m,F,a-.06,a+.03,c,e,0,.09); bx(m,F,b-.03,b+.06,c,e,0,.09)
def slate(F,a,b,c,e): battens(F,a,b,c,e); bx('slate',F,a,b,c,e,.09,.15); [turn('brass',F,x,y,[(.035,.15),(.03,.175),(0,.18)],8) for x in(a+.07,b-.07) for y in(c+.07,e-.07)]
def knife(F,u,z,d,open_=True,w=.09):   # double-pole knife switch
    for s in(-1,1): bx('cop',F,u+s*w-.018,u+s*w+.018,z-.20,z-.12,d,d+.09); bx('cop',F,u+s*w-.018,u+s*w+.018,z+.12,z+.20,d,d+.09); P_=[(u+s*w,z-.16,d+.07),(u+s*w,z+.16,d+.07)] if not open_ else [(u+s*w,z-.16,d+.07),(u+s*w,z+.02,d+.32)]; tb('cop',F,P_,.016,4)
    q=(z+.18,d+.09) if not open_ else (z+.03,d+.34); tb('ebon',F,[(u-w-.03,*q),(u+w+.03,*q)],.028,8); tb('ebon',F,[(u,*q),(u,q[0]+.05,q[1]+.09)],.022,6)
def fuse(F,u,z,d): [bx('cop',F,u-.035,u+.035,z+s*.17-.03,z+s*.17+.03,d,d+.06) for s in(-1,1)]; bx('porc',F,u-.045,u+.045,z-.13,z+.13,d+.03,d+.10); turn('porc',F,u,z,[(.03,d+.10),(.03,d+.15),(.045,d+.16),(.045,d+.20),(0,d+.20)],8)
def meter(F,u,z,d,i,r=.255): turn('brass',F,u,z,[(r*1.10,d),(r*1.10,d+.10),(r*1.0,d+.13),(r*.97,d+.115)],22); disc('dial',F,u,z,r*.98,d+.112,f'met{i}',22)
def board(F,u,z):   # double-panel switchboard: alternating current one side, direct current the other
    a,b,c,e=u-1.65,u+1.65,z-1.15,z+1.15; battens(F,a,b,c,e); [bx('slate',F,p,q,c,e,.09,.15) for p,q in((a,u-.012),(u+.012,b))]; [turn('brass',F,x,y,[(.035,.15),(.03,.175),(0,.18)],8) for x in(a+.07,u-.08,u+.08,b-.07) for y in(c+.07,e-.07)]
    for i,x in enumerate((-1.24,-.42,.42,1.24)): meter(F,u+x,z+.78,.15,i)
    for x in(-.83,.83): turn('brass',F,u+x,z+1.0,[(.06,.15),(.06,.18),(.03,.20)],8); tb('brass',F,[(u+x,z+1.0,.18),(u+x,z+1.05,.34),(u+x,z+1.14,.42)],.018,6,3); p=F(u+x,z+1.13,.42); lathe('brass',[(.03,0),(.05,.02),(.05,.08),(0,.08)],p,8); lathe('bulb',[(0,.08),(.05,.10),(.11,.17),(.125,.25),(.10,.33),(.05,.375),(0,.38)],p,10)
    for x in(-1.20,1.20): bx('porc',F,u+x-.05,u+x+.05,z+.10,z+.42,.15,.21); [turn('brass',F,u+x,z+q,[(.03,.21),(.025,.24),(0,.24)],6) for q in(.16,.36)]
    for x in(-.62,.62): turn('ebon',F,u+x,z+.22,[(.16,.15),(.16,.18),(.12,.19)],14); studs(F,u+x,z+.22,.14,.18,12); knob(F,u+x,z+.22,.05,.19,.10)
    for i,x in enumerate((-1.36,-1.02,-.68,-.34,.34,.68,1.02,1.36)): fuse(F,u+x,z-.55,.15) if i in(0,3,4,7) else knife(F,u+x,z-.55,.15,i in(2,))
    [bx('brass',F,u+x-.2,u+x+.2,z-1.03,z-.95,.15,.156) for x in(-.83,.83)]
def regul(F,u,z,h=.52):   # field regulator: studs and a sweeping arm on slate
    slate(F,u-h,u+h,z-h,z+h); studs(F,u,z,.32,.15,30,.5,2*pi-.5,.026); studs(F,u,z,.20,.15,3,pi-.4,pi+.4,.02); a=.9; tb('cop',F,[(u-math.sin(a)*.10,z-math.cos(a)*.10,.19),(u+math.sin(a)*.34,z+math.cos(a)*.34,.18)],.024,6); knob(F,u,z,.085,.19,.10)
def starter(F,u,z):
    slate(F,u-.62,u+.62,z-.80,z+.80); studs(F,u+.05,z-.12,.42,.15,11,-.2,1.75,.036); tb('cop',F,[(u+.05,z-.12,.20),(u+.05+.44*math.sin(.75),z-.12+.44*math.cos(.75),.20)],.026,6); knob(F,u+.05,z-.12,.07,.17,.10); tb('ebon',F,[(u+.05+.44*math.sin(.75),z-.12+.44*math.cos(.75),.20),(u+.05+.44*math.sin(.75),z-.12+.44*math.cos(.75),.38)],.035,8); [drumu('cop',F,u-.42,u-.20,z+q,.22,.055,10) for q in(.40,.20)]; bx('iron',F,u-.46,u-.16,z+.05,z+.56,.15,.19); [turn('porc',F,u+x,z+.60,[(.05,.15),(.05,.24),(0,.25)],8) for x in(.10,.28,.46)]; knife(F,u-.30,z-.45,.15,False,.07); [turn('brass',F,u+x,z-.62,[(.03,.15),(.03,.20),(0,.20)],6) for x in(.0,.18,.36)]
    for x in(-.15,.15): p=F(u+x,z+.84,.12); lathe('brass',[(.04,0),(.04,.09),(0,.09)],p,8); lathe('pane',[(.04,.09),(.08,.18),(.08,.28),(.05,.35),(0,.36)],p,10)
def marine(F,u,z):   # charging board for the emergency battery: resistance tubes, meter, lamps, switches
    slate(F,u-.72,u+.72,z-1.12,z+1.12); [tb('white' if 0 else 'porc',F,[(u-.56+i*.0862,z+.30,.215),(u-.56+i*.0862,z+.98,.215)],.028,6) for i in range(14)]; [bx('brass',F,u-.62,u+.62,y-.022,y+.022,.15,.21) for y in(z+.27,z+1.0)]
    meter(F,u,z-.06,.15,1,.17); 
    for s in(-1,1): turn('brass',F,u+s*.30,z-.06,[(.05,.15),(.05,.19),(0,.19)],8); tb('brass',F,[(u+s*.30,z-.06,.20),(u+s*.36,z-.06,.21)],.035,8); tb('bulb',F,[(u+s*.36,z-.06,.21),(u+s*.41,z-.06,.21),(u+s*.50,z-.06,.21),(u+s*.58,z-.06,.21),(u+s*.62,z-.06,.21)],[.03,.055,.07,.05,.01],10)
    [knife(F,u+x,z-.62,.15,i==1,.075) for i,x in enumerate((-.42,0,.42))]; [turn('brass',F,u+x,z-.95,[(.03,.15),(.03,.21),(0,.21)],6) for x in(-.5,-.3,-.1,.1,.3,.5)]
def smallb(F,u,z): slate(F,u-.40,u+.40,z-.46,z+.46); [turn('ebon',F,u+x,z+y,[(.10,.15),(.10,.20),(.07,.22),(.07,.18),(0,.18)],12) for x,y in((-.17,-.22),(.17,-.22))]; p=(u,z+.16); turn('brass',F,*p,[(.06,.15),(.06,.20),(.04,.22)],10); turn('bulb',F,*p,[(.04,.22),(.075,.30),(.085,.37),(.06,.44),(0,.47)],10); [turn('brass',F,u+x,z+.32,[(.025,.15),(.025,.20),(0,.20)],6) for x in(-.26,.26)]
def cuph(F,u,z,d): turn('nickel',F,u,z,[(.01,d+.001)],3) if 0 else grid('nickel',[[F(u+.17*math.cos(t)*q,z+.02+.095*math.sin(t)*q,d+.075*math.sqrt(max(0,1-q*q))*(1 if 1 else 0)+.004) for q in(1,.85,.6,.3,.0)] for t in np.linspace(0,pi,11)],[[(0,0)]*5]*11)   # shell-shaped cup handle
def drawers(F,a,b,Z,d,m='mahog',h=cuph):
    for c,e in zip(Z,Z[1:]): bx(m,F,a+.03,b-.03,c+.025,e-.025,d-.01,d+.03,'u'); h(F,(a+b)/2,(c+e)/2,d+.03) if h else 0
# ---------------- operating room: x -4.1 to 3.37, y 18.4 to 27.82. A looks aft at the instrument wall, u to port
A=fr('S',18.40); TZ=2.55
for u in(-2.85,2.35): slab('trim',WY(18.40,1),-u-.13,-u+.13,.47,7.72,0,.022); [slab('trim',WY(18.40,1),-u+s*.165-.035,-u+s*.165+.035,.47,7.72,0,.045) for s in(-1,1)]   # cover strips where the photograph has them
bx('mahog',A,-3.36,4.09,TZ-.13,TZ,.0,2.42,'u',skip='bo'); bx('mahd',A,-3.36,4.09,TZ-.17,TZ-.13,.05,2.38,skip='bt')
for a,b in((-3.30,-1.85),(1.20,2.65)): bx('mahog',A,a,b,.20,TZ-.17,.05,2.28,'v',skip='bt'); bx('mahd',A,a-.0,b,.0,.22,.05,2.22,skip='bt'); drawers(A,a,b,(.26,.92,1.58,TZ-.20),2.28)
bx('mahog',A,-1.85,1.20,TZ-.55,TZ-.17,.6,2.24,'u',skip='bt'); drawers(A,-1.80,-.32,(TZ-.52,TZ-.19),2.24); drawers(A,-.32,1.15,(TZ-.52,TZ-.19),2.24); bx('mahog',A,3.98,4.09,.0,TZ-.17,1.95,2.28,'v',skip='bt')
valves(A,-2.55,TZ,.72); tuner(A,-.72,TZ,.80); maggie(A,-.30,3.62); coil(A,1.58,TZ,.62); mkey(A,1.92,TZ,1.62); mkey(A,2.52,TZ,1.66); block(A,2.28,TZ,1.16); block(A,2.98,TZ,1.12,4,.46); [billi(A,u_,TZ,d_) for u_,d_ in((-1.55,.98),(-1.36,.98),(-1.46,.62))]; phones(A,-.45,TZ,1.72)
# valve batteries on their shelf, with the looped leads (photograph)
bx('mahog',A,-3.36,-1.42,4.60,4.68,0,.86,'u'); [ (bx('iron',A,u-.03,u+.03,4.05,4.60,0,.05),tb('iron',A,[(u,4.10,.04),(u,4.30,.30),(u,4.58,.62)],.022,6,3)) for u in(-3.05,-1.72)]
for u in(-2.88,-1.96):
    bx('mahog',A,u-.42,u+.42,4.68,5.52,.06,.80,'v'); bx('mahd',A,u-.44,u+.44,5.46,5.54,.04,.82); [bx('brass',A,u+s*.30-.02,u+s*.30+.02,5.28,5.50,.80,.825) for s in(-1,1)]; turn('ebon',A,u-.05,5.16,[(.13,.80),(.13,.86),(.09,.90),(.06,.92),(.05,1.0),(0,1.0)],12)
    flex(A,[(u-.05,5.16,.98),(u-.02,4.95,1.04),(u+.06,4.62,.94),(u+.10,4.45,.80)],.014)
_t=np.linspace(0,7.4*pi,60); flex(A,[(-2.86+.10,4.45,.80)]+[(-2.62+1.02*t/_t[-1]+.19*math.sin(t),4.26-.05*math.sin(t*.27)*3-.19*math.cos(t)*.95,.66-.10*t/_t[-1]) for t in _t]+[(-1.86,4.45,.80)],.014,k=1); flex(A,[(-2.80,4.48,.80),(-2.95,4.0,.62),(-2.86,3.5,.56),(-2.99,3.12,.70)],.014); flex(A,[(-1.88,4.48,.80),(-1.62,3.95,.58),(-1.66,3.5,.60),(-2.11,3.12,.70)],.014)
bracket(A,.30,4.95,26); flex(A,[(.30,4.90,.12),(.70,4.60,.10),(1.35,4.42,.09),(2.1,4.44,.09),(2.9,4.72,.10),(3.75,5.10,.16)],.011,'silkw'); flex(A,[(.24,4.86,.12),(.65,4.42,.10),(1.30,4.18,.09),(2.0,4.16,.09)],.011,'silkw'); flex(A,[(2.0,4.16,.09),(2.02,3.9,.09),(2.0,3.65,.10)],.011,'silkw')
frame('mahd',A,1.08,1.92,4.92,5.98,[(0,0),(0,.05),(.05,.06),(.075,.03)]); pic('paper',A,'notice',1.15,1.85,4.99,5.91,.02); rect('pane',A,1.15,1.85,4.99,5.91,.03)
clock(A,1.40,7.05,10,10,.385)
for u in(2.38,2.88): turn('ebon',A,u,3.86,[(.20,0),(.20,.03),(.17,.05),(.17,.07),(.14,.09),(.14,.11),(.11,.13),(.11,.16),(.05,.19),(.04,.26),(0,.27)],16); flex(A,[(u,3.86,.24),(u+.12,3.84,.40),(3.3,4.0,.42),(3.75,4.35,.30),(3.95,4.75,.22)],.024)
def sweepq(cu,cz,r,d,z1,u0): return [(u0,8.5,d+.10),(u0+.14,8.32,d+.08)]+[(cu+r*math.sin(t),cz+r*math.cos(t),d+.05*(1-t/1.57)) for t in np.linspace(math.asin(max(-1,(u0+.42-cu)/r)),pi/2,9)]+[(cu+r,cz-.5,d),(cu+r,z1+.8,d),(cu+r,z1,d)]
bell(sweepq(1.20,5.42,1.98,.80,3.74,1.12),.115,A,'brassp'); bell(sweepq(1.20,5.42,2.42,.72,4.02,1.52),.115,A,'brassp')
for z in(4.55,5.30): bx('brass',A,2.95,3.86,z,z+.06,.0,.60); [turn('brass',A,x,z+.03,[(.02,.60),(.02,.62),(0,.62)],6) for x in(3.0,3.8)]
[up('brass',A,u,d,8.42,[(.20,.08),(.20,.05),(.13,.0)],14) for u,d in((1.12,.90),(1.52,.82))]
for u,d,a in((2.78,2.08,.3),(2.20,2.13,-.12)): c,s=math.cos(a),math.sin(a); f=lambda x,y,q,u=u,d=d,c=c,s=s:A(u+x*c-q*s,TZ+.10+y,d+x*s+q*c); drumu('brass',f,-.22,.22,0,0,.075,12); drumu('leath',f,-.25,-.20,0,0,.092,12); drumu('leath',f,.20,.25,0,0,.092,12)   # carriers for the tubes
def basket(F,a,b,z,d0,d1,h=.28,n=7):
    for q in(z+.02,z+h): tb('wire',F,[(a,q,d0),(b,q,d0),(b,q,d1),(a,q,d1),(a,q,d0)],.012,4)
    for t in np.linspace(0,1,n): [tb('wire',F,[(a+(b-a)*t,z+h,d),(a+(b-a)*min(1,max(0,t+k*.18)),z+.02,d)],.006,3) for d in(d0,d1) for k in(-1,1)]; tb('wire',F,[(a+(b-a)*t,z+.02,d0),(a+(b-a)*t,z+.02,d1)],.006,3); [tb('wire',F,[(x,z+h,d0+(d1-d0)*t),(x,z+.02,d0+(d1-d0)*min(1,max(0,t+k*.18)))],.006,3) for x in(a,b) for k in(-1,1)]
mat('wire',(.05,.045,.04),.4,.6); basket(A,3.16,3.98,TZ,1.38,2.12,.68,9); sheets(A,3.57,TZ+.05,1.75,.1,40,cell_='form1',m=4)
pad(A,.92,TZ,1.99,.05); pad(A,1.12,TZ,1.36,.10,.15,'form1'); sheets(A,-1.28,TZ,1.86,-.10,3,w=.70,h=1.10,cell_='pv'); sheets(A,-2.62,TZ,1.72,.35,12,cell_='form1',m=4); sheets(A,-2.05,TZ,2.05,-.2,2,w=.62,h=.40,cell_='env'); sheets(A,.22,TZ,1.95,.22,2,cell_='form2')
tb('mahd',A,[(-.86,TZ+.02,2.06),(-.42,TZ+.02,2.22)],.014,6); up('china',A,-1.86,1.45,TZ,[(.11,0),(.13,.05),(.10,.14),(.05,.15),(.05,.12),(0,.12)],12); tb('mahd',A,[(-1.86,TZ+.13,1.45),(-1.74,TZ+.62,1.36)],.012,5); up('iron',A,-3.0,2.02,TZ,[(.12,0),(.12,.03),(.01,.04),(.01,.42),(0,.44)],10)
up('brass',A,3.35,.30,TZ,[(.17,0),(.18,.02),(.10,.035),(.045,.05),(.04,.14),(.06,.15),(.06,.19),(0,.19)],14); up('white',A,3.35,.30,TZ+.17,[(.038,0),(.038,.42),(.01,.44),(0,.44)],10)   # a candle: Bride wrote that they kept candles ready
for i,(u,d) in enumerate(((2.99,.55),(3.62,.55),(2.99,1.50),(3.62,1.50))): f=lambda a,b,c,u=u,d=d:A(u+a,b,d+c); bx('mahd',f,-.28,.28,.02,.92,-.42,.42); [term(f,a,.92,.0) for a in(-.12,.12)]; tb('leath',f,[(-.18,.80,.43),(-.05,.62,.50),(.08,.42,.47),(.14,.34,.43)],.022,4,3); tb('leath',f,[(-.2,.92,.2),(0,1.03,.2),(.2,.92,.2)],.02,4,3)
flex(A,[(-.30,3.30,.5),(-.40,3.12,.62),(-.62,3.06,.70)]); flex(A,[(.05,3.30,.5),(.02,3.15,.55),(-.12,3.10,.60)]); flex(A,[(-.55,3.30,.4),(-1.0,3.15,.42),(-1.25,3.08,.60)]); flex(A,[(2.62,3.05,.98),(2.7,2.75,1.2),(2.35,2.66,1.4)]); flex(A,[(1.20,3.02,1.0),(1.15,2.66,1.25),(1.45,2.65,1.40)])
W_=fr('W',-4.1); marine(W_,20.72,5.02); smallb(W_,19.28,5.35); [tb('trim',W_,[(y,8.5,.06),(y,6.2 if y>20 else 5.85,.06)],.035,8) for y in(20.52,20.92,19.28)]; bx('brass',W_,20.22,21.22,3.58,3.76,0,.012); pic('plate',W_,'mplate',20.22,21.22,3.57,3.77,.013)
flex(W_,[(19.2,4.95,.22),(19.05,4.5,.22),(18.9,4.0,.20),(18.8,3.3,.16),(18.75,2.6,.12)],.014)
E_=fr('E',3.37); frame('mahd',E_,-22.35,-20.25,4.55,5.97,[(0,0),(0,.05),(.05,.06),(.08,.03)]); pic('paper',E_,'comm',-22.27,-20.33,4.63,5.89,.02); rect('pane',E_,-22.27,-20.33,4.63,5.89,.03); clock(E_,-19.35,7.05,8,10,.385); frame('mahd',E_,-24.05,-23.45,4.75,5.5,[(0,0),(0,.03),(.03,.03),(.03,.01)]); pic('paper',E_,'cal',-24.02,-23.48,4.78,5.47,.02)
N_=fr('N',27.82); bx('galv' if 0 else 'mahd',N_,1.55,2.75,4.7,5.9,0,.28); frame('mahog',N_,1.60,2.70,4.75,5.85,[(0,.28),(0,.32),(.10,.32),(.10,.28)]); turn('brass',N_,2.62,5.3,[(.03,.32),(.03,.36),(0,.37)],8); [tb('trim',N_,[(x,8.5,.08),(x,5.9,.08)],.032,8) for x in(1.85,2.15,2.45)]
put('chair','S',22.1,.05,0.); INST['chair'][-1]=(-.05,22.05,0.,172.); put('ht','N',27.82,1.02); put('coatm','E',3.37,23.75 if 0 else 24.55)
# ================ silent room: x -12.7 to -4.55, y 18.9 to 27.5, double walls. Everything noisy lives here
SX,SY,SK_=(-12.7,-4.55),(18.9,27.5),(-10.7,-7.1,24.3,26.9)   # SK_: skylight opening in the roof
if not PLAN:
    a,b,c,e=SK_; f=lambda u,v,d:(u,v,HC)
    for x0,x1,y0,y1 in((SX[0],a,*SY),(b,SX[1],*SY),(a,b,SY[0],c),(a,b,e,SY[1])): rect('ceil',f,x0,x1,y0,y1)
    G=lambda u,v,d:(u,v,HC+d); jamb('trim',G,a,b,c,e,0,2.0,sill=True); frame('trim',G,a,b,c,e,[(-.16,0),(-.16,-.05),(0,-.05),(0,0)])
    m_=(c+e)/2; rz=lambda y:HC+2.0+.75*(1-abs(y-m_)/((e-c)/2)); [tb('trim',lambda u,v,d:(u,v,d),[(x,c,rz(c)),(x,m_,rz(m_))],.05,6) or tb('trim',lambda u,v,d:(u,v,d),[(x,e,rz(e)),(x,m_,rz(m_))],.05,6) for x in(a,a+1.2,a+2.4,b)]; tb('trim',lambda u,v,d:(u,v,d),[(a,m_,rz(m_)),(b,m_,rz(m_))],.06,6)   # six panes, three a side
    for s in(c,e): quad('pane',[(a,s,rz(s)),(b,s,rz(s)),(b,m_,rz(m_)),(a,m_,rz(m_))],R(0,1,0,1))
    for x in(a,b): add('trim',[(x,c,HC+2.0),(x,e,HC+2.0),(x,m_,rz(m_))],[(0,1,2)],[[(0,0)]*3])
    lamp((a+b)/2,m_,HC+1.7,95,(.86,.93,1.),b-a-.3,'AREA',h=e-c-.3,to=((a+b)/2,m_,0))
    for y in(20.6,23.6): [rivets('beam',lambda u,v,d:(u,v,HC-d),[(x,y+.9+q) for x in np.arange(SX[0]+.2,SX[1]-.1,.42)],.035) for q in(0,)]
# doorway: thick, splayed, with a door like a safe's
F_=lambda u,v,d:(d,u,v); a,b=next((q['a'],q['b']) for q in DR if q['n']=='silent')
for p,q in(((a,-4.1),(a+.08,-4.55)),((b,-4.1),(b-.16 if 0 else b-.02,-4.55))): quad('trim',[(p[1],p[0],0),(q[1],q[0],0),(q[1],q[0],DH),(p[1],p[0],DH)],R(0,.2,0,3))
quad('trim',[(-4.1,a,DH),(-4.1,b,DH),(-4.55,b,DH),(-4.55,a,DH)],R(0,.5,0,.2)); rect('brass',lambda u,v,d:(v,u,.012),a,b,-4.55,-4.1)
frame('trim',lambda u,v,d:(-4.1+d,u,max(v,0)),a,b,-.3,DH,[(-.20,0),(-.20,.05),(-.15,.075),(-.05,.05),(0,.03),(0,0)]); frame('steel',lambda u,v,d:(-4.55-d,u,max(v,0)),a,b,-.3,DH,[(-.14,0),(-.14,.04),(0,.04),(0,0)])
t0=math.radians(-74); hx,hy=-4.05,25.13; D_=lambda u,v,d:(hx+u*math.cos(t0)-d*math.sin(t0)*-1*-1,hy+u*math.sin(t0)+d*math.cos(t0),v)   # leaf standing open: u out from the hinge, d towards the bow
bx('trim',D_,.0,1.84,.03,DH-.04,-.02,.36,skip=''); bx('trim',D_,.12,1.72,.14,DH-.15,.36,.44,skip=''); G=D_
for F in((lambda u,v,d:D_(1.84-u,v,-.02-d)),(lambda u,v,d:D_(u,v,.44+d))): fl('trim',F,.25,1.59,.45,2.7); fl('trim',F,.25,1.59,3.1,5.8)
H_=lambda u,v,d:D_(1.84-u,v,-.02-d); turn('steelb',H_,.20,3.35,[(.10,0),(.10,.03),(.05,.05),(.045,.16),(.07,.18),(.07,.22),(0,.23)],12); tb('steelb',H_,[(.20,3.35,.19),(.38,3.12,.20),(.62,2.86,.20)],.035,8); H2=lambda u,v,d:D_(u,v,.44+d); turn('steelb',H2,1.55,3.35,[(.09,0),(.09,.03),(.05,.05),(.045,.14),(0,.15)],12); tb('steelb',H2,[(1.55,3.35,.12),(1.40,3.12,.13),(1.20,2.88,.13)],.032,8)
for z in(.9,3.1,5.3): bx('iron',H_,1.0,1.84,z-.08,z+.08,0,.035); cyl('iron',(hx-.02,hy-.03,z-.16),.06,.32,10)
[bx('cable',lambda u,v,d:D_(u,v,d),p,q,z0,z1,.44,.46) for p,q,z0,z1 in((.12,1.72,.14,.22),(.12,1.72,DH-.23,DH-.15),(.12,.20,.14,DH-.15),(1.64,1.72,.14,DH-.15))]
# ---------------- motor, alternator and disc discharger on one bed, along the starboard side
mx,mz=-5.92,1.42; Y_=lambda y,x=mx,z=mz:fr('S',y,x,z)
bx('mach',FL(0) if 0 else (lambda u,v,d:(u,d,v)),mx-.80,mx+.80,.0,.30,19.62,24.72,skip=''); [bx('mach',lambda u,v,d:(u,d,v),mx+s*.80-.07,mx+s*.80+.07,.0,.09,19.55,24.79,skip='') for s in(-1,1)]; [turn('steelb',FL(.09),mx+s*.90,y,[(.05,0),(.05,.05),(0,.06)],6) for s in(-1,1) for y in(19.8,21.2,22.7,24.5)]
def machine(y0,y1,r):   # round frame with end bells, feet, terminal box, brass plate and lifting ring
    L=y1-y0; turn('mach',Y_(y0),0,0,[(r*.34,-.04),(r*.62,-.02),(r*.90,.06),(r*.92,.14),(r,.16),(r,L-.16),(r*.92,L-.14),(r*.90,L-.06),(r*.62,L+.02),(r*.34,L+.04)],28); [turn('mach',Y_(y0),0,0,[(r*1.02,q),(r*1.035,q+.02),(r*1.035,q+.06),(r*1.02,q+.08)],28) for q in(.17,L-.25)]
    for q in(.0,L): turn('mach',Y_(y0+q-.09),0,0,[(0,0),(.17,.0),(.19,.03),(.19,.15),(.17,.18),(0,.18)],14)
    bx('mach',lambda u,v,d:(u,d,v),mx-r*.82,mx+r*.82,.30,.62,y0+.12,y1-.12,skip=''); [turn('mach',Y_(y0-.005),r*.76*math.cos(t),r*.76*math.sin(t),[(.09,0),(.09,.02),(0,.021)],8) for t in np.linspace(0,2*pi,9)[:-1]]
    c=((y0+y1)/2); T=np.linspace(0,2*pi,17); tube('mach',[(mx,c+.13*math.cos(t),mz+r+.17+.13*math.sin(t)) for t in T],.032,6,cap=False); lathe('mach',[(.08,0),(.05,.06),(0,.07)],(mx,c,mz+r-.01),8)
    g=lambda u,v,d:(mx-r*math.cos(.32+v/r)-d*math.cos(.32+v/r),c+u,mz+r*math.sin(.32+v/r)+d*math.sin(.32+v/r)); bx('brass',g,-.24,.24,0,.17,0,.014,skip='b')
    b_=lambda u,v,d:(mx-r*.55-d,c+u,mz+r*.80+v)
machine(23.10,24.50,.78); machine(21.38,22.52,.72)
turn('cop',Y_(22.86),0,0,[(0,0),(.27,0),(.27,.17),(0,.17)],24); [tb('ebon',Y_(22.86),[(.27*math.cos(t),.27*math.sin(t),.0),(.27*math.cos(t),.27*math.sin(t),.17)],.008,3) for t in np.linspace(0,2*pi,25)[:-1]]; [bx('brass',Y_(22.88),.34*math.cos(t)-.05,.34*math.cos(t)+.05,.34*math.sin(t)-.07,.34*math.sin(t)+.07,0,.12,skip='') for t in(.5,pi-.5)]   # commutator and brushes
turn('steelb',Y_(20.6),0,0,[(.075,0),(.075,4.05),(0,4.05)],12); turn('cable',Y_(20.92),0,0,[(0,0),(.20,0),(.21,.03),(.21,.22),(.20,.25),(0,.25)],18); [turn('steelb',Y_(q),0,0,[(0,0),(.22,0),(.22,.05),(0,.05)],18) for q in(20.87,21.17)]   # rubber coupling
bx('mach',lambda u,v,d:(u,d,v),mx-.18,mx+.18,.30,mz-.05,22.62,22.80,skip=''); turn('mach',Y_(22.60),0,0,[(0,0),(.17,0),(.17,.22),(0,.22)],16)
# disc discharger: ten-inch steel disc with copper studs in a thick teak box; two copper electrodes on ebonite handles through the sides. The box parts at the shaft; its top half stands on the floor beside it
bz=mz; q=lambda u,v,d:(u,d,v); bx('mahog',q,mx-.78,mx+.78,.30,.42,19.72,20.72,skip=''); [bx('mahog',q,min(mx+w_*.71,mx+w_*.78),max(mx+w_*.71,mx+w_*.78),.42,bz,19.74,20.70,'v',skip='') for w_ in(-1,1)]; [bx('mahog',q,mx-.71,mx+.71,.42,bz,c,c+.07,'v',skip='') for c in(19.74,20.63)]
[bx('ebon',q,mx+w_*.745-.10,mx+w_*.745+.10,bz-.02,bz+.09,20.05,20.29,skip='') for w_ in(-1,1)]; [bx('brass',q,mx+w_*.79-.02,mx+w_*.79+.02,bz-.20,bz-.02,y-.05,y+.05,skip='') for w_ in(-1,1) for y in(19.88,20.56)]
cx,cy=-8.02,21.02; [bx('mahog',q,cx+a_,cx+b_,.012,.70,cy+c,cy+e,'v',skip='') for a_,b_,c,e in((-.78,-.71,-.48,.48),(.71,.78,-.48,.48),(-.71,.71,-.48,-.41),(-.71,.71,.41,.48))]; bx('mahog',q,cx-.81,cx+.81,.70,.77,cy-.51,cy+.51,skip=''); [bx('brass',q,cx+w_*.79-.02,cx+w_*.79+.02,.03,.20,cy+c-.05,cy+c+.05,skip='') for w_ in(-1,1) for c in(-.34,.34)]; tb('brass',lambda u,v,d:(cx+u,cy+d,.77+v),[(-.20,.0,0),(-.20,.13,0),(.20,.13,0),(.20,.0,0)],.022,7,2)
turn('steelb',Y_(20.14),0,0,[(0,0),(.40,0),(.42,.015),(.42,.055),(.40,.07),(0,.07)],30); [turn('cop',Y_(20.14),.355*math.cos(t),.355*math.sin(t),[(.034,-.05),(.034,.12),(0,.121)],7) for t in np.linspace(0,2*pi,17)[:-1]]; [turn('cop',Y_(20.09),.355*math.cos(t),.355*math.sin(t),[(0,0),(.034,0)],7) for t in np.linspace(0,2*pi,17)[:-1]]
for s in(-1,1): f=lambda u,v,d,s=s:(mx+s*u,20.17+d,mz+v); tb('cop',f,[(.46,0,0),(.66,0,0)],.052,10); tb('ebon',f,[(.66,0,0),(1.02,0,0)],.05,10); g=lambda u,v,d,s=s:(mx+s*(1.02+d),20.17+(-u if s>0 else u)*-1,mz+v); turn('ebon',g,0,0,[(.0,-.02),(.17,-.02),(.18,.02),(.18,.10),(.16,.13),(0,.13)],16); tb('cop',f,[(.56,.05,.0),(.56,.32,.12),(.60,.62,.30)],.022,6,3)
# ---------------- starboard wall over the machines: switchboard, starter, both regulators, spiral inductance
S_=fr('E',-4.55); board(S_,-21.15,5.55); starter(S_,-23.72,5.75); regul(S_,-24.32,4.22,.50); regul(S_,-23.18,4.22,.50)
[tb('trim',S_,[(-y,8.5,.09),(-y,z,.09)],.04,8) for y,z in((20.4,6.72),(21.9,6.72),(23.72,6.70))]; [flex(S_,[(-y,4.38,.12),(-y+.05,3.7,.30),(-y+.02,3.0,.55),(-y,2.3,.80)],.03) for y in(20.2,20.45,21.8,22.1)]; flex(S_,[(-23.3,3.70,.12),(-23.4,3.2,.2),(-23.6,2.6,.6),(-23.7,2.25,1.0)],.024); flex(S_,[(-24.2,3.70,.12),(-24.0,3.2,.2),(-23.9,2.6,.6),(-23.9,2.25,1.0)],.024)
def spiral(F,u,z,d): f=lambda a,b,c:F(u+a,z+b,d+c); bx('mahog',f,-.42,.42,0,.10,-.26,.26,skip=''); up('ebon',f,0,0,.10,[(.17,0),(.17,.05),(.12,.06),(.12,.95),(.20,.96),(.20,1.06),(.15,1.07),(.15,1.14),(.06,1.15),(.06,1.50),(.25,1.51),(.26,1.56),(.25,1.61),(0,1.62)],20); T=np.linspace(0,7*2*pi,113); r=.185; P_=[f(r*math.cos(t),.17+.80*t/T[-1],r*math.sin(t)) for t in T]; Gd=[[f((r+q)*math.cos(t),.17+.80*t/T[-1]+w,(r+q)*math.sin(t)) for q,w in((-.05,-.028),(.02,-.028),(.02,.028),(-.05,.028),(-.05,-.028))] for t in T]; grid('cop',Gd,[[(0,0)]*5]*113); [up('brass',f,x,.0,.10,[(.06,0),(.06,.05),(.03,.06),(.03,.10),(.05,.11),(.05,.16),(0,.17)],10) for x in(-.33,.33)]
bx('mahog',S_,-24.95,-23.85,3.02,3.10,0,.75,'u') if 0 else None
# ---------------- aft wall: two condenser tanks, transformer, jigger, earth arrester, tuning lamp
Q=fr('S',18.90)
def cond(F,u,w=.95,h=1.72,D=1.25):   # condenser unit: glass and metal plates in oil inside a pale tank, in a dark frame on white insulators
    bx('sash',F,u-w+.10,u+w-.10,.30,h,.16,D-.06,skip='bo'); fl('sash',F,u-w+.30,u+w-.30,.50,h-.22,D-.06,.07,.03); [bx('mahd',F,u+s*(w-.05)-.07,u+s*(w-.05)+.07,.16,h+.10,D-.18,D+.0,'v',skip='') for s in(-1,1)]; [bx('mahd',F,u+s*(w-.05)-.07,u+s*(w-.05)+.07,.16,h+.10,.02,.16,'v',skip='') for s in(-1,1)]; bx('mahd',F,u-w,u+w,.16,.30,.02,D,skip='b'); bx('mahd',F,u-w,u+w,h,h+.12,.02,D,skip='b')
    [up('porc',F,u+s*(w-.06),q,0,[(.10,0),(.10,.04),(.06,.07),(.10,.10),(.10,.16)],12) for s in(-1,1) for q in(.10,D-.09)]; [up('porc',F,u+x,q,h+.12,[(.07,0),(.045,.05),(.07,.09),(.045,.13),(.05,.17),(0,.17)],10) for x in(-.5,.5) for q in(.62,)]; tb('cop',F,[(u-.5,h+.32,.62),(u+.5,h+.32,.62)],.035,8); [turn('brass',F,u+x,h+.06,[(.03,D),(.03,D+.02),(0,D+.025)],6) for x in(-.7,0,.7)]
cond(Q,11.62); cond(Q,9.60)
def trafo(F,u): bx('galv',F,u-.62,u+.62,.10,1.62,.10,1.20,skip='bo'); bx('galv',F,u-.70,u+.70,1.62,1.72,.03,1.27,skip=''); [up('steelb',F,u+x,d,1.72,[(.035,0),(.035,.03),(0,.035)],6) for x in np.linspace(-.6,.6,6) for d in(.10,1.20)]; [bx('galv',F,u+x-.02,u+x+.02,.12,1.60,1.20,1.24) for x in(-.55,.55)]; [up('porc',F,u+x,.62,1.72,[(.10,0),(.10,.05),(.06,.09),(.09,.13),(.06,.17),(.07,.22),(.03,.24),(0,.24)],12) for x in(-.30,.30)]; bx('mahd',F,u-.66,u+.66,0,.10,.05,1.22,skip='b'); tb('galv',F,[(u-.2,1.25,1.21),(u-.1,1.15,1.30),(u+.1,1.15,1.30),(u+.2,1.25,1.21)],.02,6,3)
trafo(Q,7.92)
bx('sash',Q,9.75,11.45,4.25,5.95,.12,.46,'v'); frame('mahog',Q,9.70,11.50,4.20,6.0,[(0,.10),(0,.50),(.07,.50),(.07,.46)]); bx('mahog',Q,9.80,11.40,3.22,4.15,.10,.74,'u'); fl('mahd',Q,9.88,11.32,3.30,4.07,.74); battens(Q,9.70,11.50,3.15,6.05,'trim'); [turn('ebon',Q,x,z,[(.09,.46),(.09,.50),(.05,.54),(.045,.62),(0,.62)],12) for x,z in((10.1,5.55),(10.95,5.62))]; [turn('brass',Q,x,3.68,[(.05,.74),(.05,.78),(.025,.80),(.025,.88),(.05,.89),(.05,.94),(0,.94)],10) for x in(10.0,10.4,10.8,11.2)]   # jigger: secondary above, primary below
[tb('cop',Q,[(x,2.05,.62),(x,2.5,.60),(x+.1,3.0,.80),(x+.05,3.60,.88)],.032,8,5) for x in(10.05,11.15)]; flex(Q,[(10.1,5.55,.6),(9.6,5.75,.62),(9.05,5.62,.40),(8.7,5.45,.30)],.03)
for x in(8.05,8.55): turn('porc',Q,x,5.35,[(.17,0),(.17,.03),(.09,.06),(.13,.10),(.08,.14),(.12,.18),(.07,.22),(.07,.30),(0,.30)],14); turn('brass',Q,x,5.35,[(.10,.30),(.10,.34),(.03,.36),(.03,.40),(0,.40)],10)
tb('brass',Q,[(8.14,5.35,.36),(8.46,5.35,.36)],.02,6); bx('mahog',Q,8.02,8.58,4.10,4.70,.0,.10); bx('ebon',Q,8.06,8.54,4.14,4.66,.10,.13); turn('brass',Q,8.3,4.40,[(.09,.13),(.09,.17),(.06,.19)],10); turn('bulb',Q,8.3,4.40,[(.05,.19),(.085,.27),(.095,.34),(.07,.42),(0,.45)],10); flex(Q,[(8.55,5.35,.36),(8.72,4.9,.25),(8.60,4.45,.2)],.014)   # earth arrester gaps and tuning lamp
# ---------------- port wall: aerial tuning inductance, iron-core coils, choke coils; the aerial comes down through the roof
Pw=fr('W',-12.7); bx('mahog',Pw,20.15,21.85,4.75,6.45,.10,.62,'u'); frame('mahd',Pw,20.12,21.88,4.72,6.48,[(0,.60),(0,.65),(.06,.67),(.10,.62)]); battens(Pw,20.12,21.88,4.72,6.48,'trim')
for i in range(4):
    for j in range(6): turn('brass',Pw,20.42+j*.23,5.02+i*.36,[(.045,.62),(.045,.65),(.028,.655),(.024,.63)],8)
for z in(3.72,2.62): bx('mahog',Pw,19.95,22.05,z,z+.56,.05,.60,'u'); fl('mahd',Pw,20.0,22.0,z+.04,z+.52,.60,.05,.025); bx('brass',Pw,20.8,21.2,z+.22,z+.34,.60,.612); [bx('iron',Pw,y-.04,y+.04,z-.12,z,.05,.55) for y in(20.2,21.8)]
def choke(F,u,z): bx('mahog',F,u-.34,u+.34,z-.42,z+.42,0,.09); turn('ebon',F,u,z,[(.10,.09),(.10,.50),(0,.50)],12); [turn('cop',F,u,z,[(.10,.12+i*.052),(.25,.12+i*.052),(.265,.14+i*.052),(.25,.16+i*.052),(.10,.16+i*.052)],20) for i in range(7)]
choke(Pw,23.05,5.55); choke(Pw,24.05,5.55); spiral(Pw,23.5,2.95,.42); bx('mahog',Pw,22.95,24.05,2.87,2.95,0,.84,'u'); [bx('iron',Pw,y-.03,y+.03,2.35,2.87,0,.05) for y in(23.05,23.95)]
ax_,ay_=-8.6,22.75; box('mahog',ax_-.72,ax_+.72,ay_-.72,ay_+.72,HC-.13,HC-.0,skip='+z'); lathe('ebon',[(0,-2.05),(.05,-2.05),(.05,-1.98),(.115,-1.96),(.125,-1.85),(.125,-.13)],(ax_,ay_,HC),14); lathe('brass',[(0,-2.25),(.045,-2.25),(.06,-2.18),(.06,-2.08),(.10,-2.06),(.10,-1.95),(0,-1.95)],(ax_,ay_,HC),12); lathe('ebon',[(.125,-.13),(.30,-.15),(.30,-.22),(.20,-.25),(.125,-.26)][::-1],(ax_,ay_,HC),18)
I_=lambda u,v,d:(u,v,d); tb('cable',I_,[(ax_,ay_,6.25),(ax_-.35,ay_-.10,5.85),(ax_-1.6,ay_-.45,5.55),(ax_-3.0,ay_-.95,5.75),(-12.0,21.40,5.74)],.034,6,6,cap=False); turn('ebon',Pw,21.34,5.74,[(.055,.62),(.055,.80),(.03,.82),(0,.82)],8)
flex(Pw,[(20.42,5.02,.66),(20.35,4.55,.75),(20.6,4.30,.70),(20.9,4.0,.62)],.028); flex(Pw,[(20.05,3.95,.60),(19.6,3.9,.50),(19.2,3.75,.45),(18.95,3.70,.90)],.026)
bx('cable',lambda u,v,d:(u,v,d),-8.9,-6.95,19.9,25.0,.0,.035,skip='b')   # rubber mat in front of the machines
# ================ operators' bedroom: x 3.63 to 9.92
put('bunk','E',9.92,21.60); put('sofa','W',3.63,21.62); put('burs','S',18.40,6.55); put('wdw','E',9.92,26.33); put('flc','N',27.82,6.1); put('htl','W',3.63,24.98) if 0 else None
put('coatm','S',18.40,8.0) if 0 else None
# ================ furniture as repeated shapes. Drawn on L0: back on y = 0, u to the viewer's right, d out into the room
def soft(m,p,F,a0,a1,b0,b1,c0,c1,na=16,nb=6,btn=(),crown=.07,sc=1.12,r=.07,dip=.075,side=True):
    """upholstered squab: crowned top with buttoned dimples, boxed edge, piping round top and bottom. a along, b across, c out"""
    A_=np.unique(np.r_[a0,a0+.05,np.linspace(a0+.05,a1-.05,na),a1]); B_=np.unique(np.r_[b0,b0+.05,np.linspace(b0+.05,b1-.05,nb),b1]); G=[]
    for a in A_:
        row=[]
        for b in B_:
            e=min(1,(min(a-a0,a1-a)+.0)/.22); f=min(1,(min(b-b0,b1-b)+.0)/.22); h=crown*(1-(1-e)**2)**.5*(1-(1-f)**2)**.5
            for x,y in btn: q=math.hypot(a-x,b-y); h-=dip*math.exp(-(q/.16)**2)
            row.append(F(a,b,c1+h))
        G.append(row)
    grid(m,G,[[(a/sc,b/sc) for b in B_] for a in A_])
    if side:
        P=rc(a0,a1,b0,b1,r,2); n=len(P); L=0.; E_=[]
        for i in range(n+1): E_.append(L); L+=math.dist(P[i%n],P[(i+1)%n])
        grid(m,[[F(*P[i%n],c0+(c1-c0)*t) if t in(0,1) else F(P[i%n][0]+(.025 if P[i%n][0]>(a0+a1)/2 else -.025),P[i%n][1]+(.025 if P[i%n][1]>(b0+b1)/2 else -.025),c0+(c1-c0)*t) for t in(0,.5,1)] for i in range(n+1)],[[(E_[i]/sc,(c1-c0)*t/sc) for t in(0,.5,1)] for i in range(n+1)])
        for c in(c0+.015,c1): tube(p,[F(*q,c) for q in P+[P[0]]],.021,5,cap=False)
    for x,y in btn: q=F(x,y,c1+crown-dip+.012); turn(p,lambda u,v,d,x=x,y=y:F(x+u,y+v,d),0,0,[(.040,c1+crown*.9-dip),(.032,c1+crown*.9-dip+.022),(0,c1+crown*.9-dip+.028)],7)
def cloth_(m,F,u0,u1,z0,z1,d=0.,nf=5,amp=.10,full=2.,sc=2.,nz=9,seed=1,pull=None,seg=5,flare=.25):
    """hanging cloth in real folds. pull(t): (left edge, right edge) as fractions at height t (0 top, 1 hem), for a curtain tied back"""
    r_=np.random.default_rng(seed); ph=r_.random(4)*6.3; N=nf*seg*2; G=[];Q=[]
    for i in range(nz+1):
        t=i/nz; a,b=pull(t) if pull else(0.,1.); row=[];q=[]
        for j in range(N+1):
            s=j/N; w=s+.018*math.sin(s*9+ph[0]+t*1.2)*t; A_=amp*(.55+.45*math.sin(s*5+ph[1])**2)*(1+flare*t)*(.55 if i==0 else 1); x=2*pi*nf*w+.5*math.sin(t*2.6+ph[2])*t
            row.append(F(u0+(u1-u0)*(a+(b-a)*w)+.028*math.sin(2*x)*(b-a),z1+(z0-z1)*t+(.012*math.cos(x) if i==nz else 0),d+A_*math.sin(x))); q.append((s*full*(u1-u0)/sc,(z1-z0)*(1-t)/sc))
        G.append(row);Q.append(q)
    grid(m,G,Q)
def plw(m,F,u,z,d,w,l,h,tilt=.12):   # pillow lying on a bed: u centre, w along u, l along d
    n=11; A_=[];B_=[]
    for i in range(n):
        r=[];q=[]
        for j in range(n): a,b=i/5-1,j/5-1; e=max(0,1-a**4)**.55*max(0,1-b**4)**.55; k=1+.08*abs(a*b)**3; x,y=u+a*w/2*k,d+b*l/2*k; zz=z+tilt*(-a+1)*w*.5; wr=.022*math.sin(a*8+b*5)*(1-e); r.append(F(x,zz+h*.62*e+wr,y)); q.append(F(x,zz-h*.35*e,y))
        A_.append(r);B_.append(q)
    U=[[(i/10*w/2,j/10*l/2) for j in range(n)] for i in range(n)]; grid(m,A_,U); grid(m,B_,U,flip=True)
def bedding(F,u0,u1,z,d0,d1,quilted=True,bl_=True,k=.0):
    """made-up berth: mattress edge, sheet, white counterpane, pillow, folded blanket at the foot. Pillow at the u0 end"""
    W=d1-d0; nx,ny=22,8; G=[];Q=[]; ua=u0+1.36
    for i in range(nx+1):
        u=ua+(u1-ua)*i/nx; row=[];q=[]
        for j in range(ny+1): s=j/ny; e=(1-(1-min(1,6*min(s,1-s)))**2)**.5; en=(1-(1-min(1,(u1-u)/.18))**2)**.5; row.append(F(u,z-.17+.17*e*(.35+.65*en)+.045*math.sin(pi*s)+.012*math.sin(u*5.3+s*7+k)*e+.008*math.sin(u*11-s*4)*e,d0+W*s)); q.append((.5+(s-.5)*W/4,(u1-u+.0)/6+.04))
        G.append(row);Q.append(q)
    grid('quilt' if quilted else 'linen',G,Q)
    G=[[F(u,z-.17+(.17+o)*((1-(1-min(1,6*min(s,1-s)))**2)**.5)+.045*math.sin(pi*s),d0+W*s) for s in np.linspace(0,1,ny+1)] for u,o in((ua-.05,.005),(ua,.05),(ua+.10,.058),(ua+.34,.056),(ua+.42,.045),(ua+.44,.0))]; grid('linen',G,[[(i*.12,s*W/2) for s in np.linspace(0,1,ny+1)] for i in range(6)])   # sheet turned down
    G=[[F(u,z-.20+.17*((1-(1-min(1,6*min(s,1-s)))**2)**.5)+.02*math.sin(pi*s),d0+W*s) for s in np.linspace(0,1,7)] for u in(u0,u0+.1,ua-.02)]; grid('linen',G,[[(i*.4,s*W/2) for s in np.linspace(0,1,7)] for i in range(3)])
    plw('linen',F,u0+.76,z-.02,(d0+d1)/2,1.22,min(W-.18,1.85),.52)
    if bl_:   # blanket in three folds, rounded edges, monogram on top
        a,b=u1-1.62,u1-.42; h=.055
        for i in range(3):
            y=z+.045+i*h*1.12; e=.02*math.sin(i*2.1); P=[(a+e,0),(a+e-.03,h*.5),(a+e,h),(b+e,h),(b+e+.03,h*.5),(b+e,0)]; s0,s1=d0+.10+.012*i,d1-.10-.010*i
            grid('blank',[[F(u,y+v+.03*math.sin(pi*(s-d0)/W),s) for u,v in P] for s in np.linspace(s0,s1,5)],[[(.5+(s-(d0+d1)/2)/2.6,.5+(u-(a+b)/2)/1.30+(.03 if v>h*.6 else -.03 if v<.01 else 0)) for u,v in P] for s in np.linspace(s0,s1,5)])
            for s in(s0,s1): add('blank',[F(u,y+v+.03*math.sin(pi*(s-d0)/W),s) for u,v in P],[tuple(range(6))],[[(.3+k_*.03,.1) for k_ in range(6)]])
def board_(m,F,P,d0,d1,g='u'):   # shaped board with real thickness, grain along u or v
    n=len(P); V=[F(*p,d) for d in(d0,d1) for p in P]; f=(lambda p:(p[0]/4+.13,p[1]/2+.31)) if g=='u' else (lambda p:(p[1]/4+.13,p[0]/2+.31)); add(m,V,[tuple(range(n,2*n)),tuple(range(n))[::-1]],[[f(p) for p in P],[f(p) for p in P[::-1]]])
    for i in range(n): j=(i+1)%n; add(m,[F(*P[i],d0),F(*P[j],d0),F(*P[j],d1),F(*P[i],d1)],[(0,1,2,3)],[[(P[i][0]/4,0),(P[j][0]/4,0),(P[j][0]/4,(d1-d0)/2),(P[i][0]/4,(d1-d0)/2)]])
def lee(F,u0,u1,z0,zh,zl,d0,d1,m='mahog',e=1.35):   # leeboard: high at head and foot, swept down in the middle
    P=[(u0,z0),(u1,z0),(u1,zh)]+[tuple(p) for p in crom([(u1-.18,zh),(u1-.55,zh-.04),(u1-e*.75,(zh+zl)/2),(u1-e*1.1,zl+.04),(u1-e*1.5,zl),((u0+u1)/2,zl),(u0+e*1.5,zl),(u0+e*1.1,zl+.04),(u0+e*.75,(zh+zl)/2),(u0+.55,zh-.04),(u0+.18,zh)],3)]+[(u0,zh)]
    for a,b in zip(P[2:-1],P[3:]): quad(m,[F(b[0],z0,d1),F(a[0],z0,d1),F(*a,d1),F(*b,d1)],[(q[0]/4,q[1]/2) for q in((b[0],z0),(a[0],z0),a,b)]); quad(m,[F(a[0],z0,d0),F(b[0],z0,d0),F(*b,d0),F(*a,d0)],[(q[0]/4+.4,q[1]/2) for q in((a[0],z0),(b[0],z0),b,a)])
    tube('mahd',[F(*p,(d0+d1)/2) for p in P[2:]],.062,7)
def ring_h(F,u,z,d): turn('brass',F,u,z,[(.05,d),(.05,d+.015),(.02,d+.02),(.018,d+.04)],8); T=np.linspace(-pi*.95,pi*-.05,7); tb('brass',F,[(u+.075*math.cos(t),z+.075*math.sin(t),d+.045) for t in T],.012,4)
def bed(two=False):
    F=L0; a,b=-3.05,3.05; D=2.0
    bx('mahd',F,a+.06,b-.06,0,.30,.05,D-.16,skip='bt'); bx('mahog',F,a,b,.30,1.72,.03,D-.05,'u',skip='bto')
    for i in range(2): x0,x1=a+.10+i*2.96,a+.10+i*2.96+2.94; bx('mahog',F,x0+.03,x1-.03,.42,1.12,D-.06,D-.015,'u'); fl('mahd',F,x0+.10,x1-.10,.49,1.05,D-.015,.05,.018); [cuph(F,x0+q,.80,D-.012) for q in(.8,2.14)]; turn('brass',F,(x0+x1)/2,.93,[(.035,D-.015),(.03,D+.0),(0,D+.004)],7)
    [bx('mahd',F,a,b,z,z+.05,D-.05,D,skip='b') for z in(.32,1.20,1.66)]; lee(F,a,b,1.72,2.95,2.28,D-.10,D)
    for s,h in((a,3.75),(b,3.20)):
        G=lambda u,v,d,s=s:F(s+(d if s<0 else -d),v,u); P=[(.0,.30),(D,.30),(D,h-.42)]+[tuple(p) for p in crom([(D,h-.42),(D-.10,h-.22),(D-.32,h-.10),(D/2,h),(.32,h-.10),(.10,h-.22),(0,h-.42)],3)[1:]]; board_('mahog',G,P,-.09,.0,'v'); tube('mahd',[G(*p,-.045) for p in P[2:]],.058,6); fl('mahd',G,.22,D-.22,1.95,h-.40,0,.06,.02)
    if two: return
    bedding(F,a+.02,b-.03,2.34,.06,D-.12)
shape('bed'); bed()
shape('bed~'); bx('mahog',L0,-3.05,3.05,.0,2.45,.03,1.98,'u'); [bx('mahog',L0,s-.05,s+.05,.3,h,.0,2.0,'v') for s,h in((-3.05,3.65),(3.05,3.1))]; bx('quilt',L0,-1.6,3.0,2.45,2.50,.1,1.9,skip='blro'); bx('linen',L0,-3.0,-1.6,2.45,2.68,.2,1.8); bx('blank',L0,1.4,2.6,2.50,2.66,.15,1.85)
def berth():   # first class cot berth: white enamelled head and foot with brass rail
    F=L0; a,b=-3.05,3.05; D=2.0
    for s,h in((a,3.55),(b,2.95)): G=lambda u,v,d,s=s:F(s+(d if s<0 else -d),v,u); P=[(.0,.45),(D,.45),(D,h-.30)]+[tuple(p) for p in crom([(D,h-.30),(D-.10,h-.12),(D-.30,h-.05),(D/2,h),(.30,h-.05),(.10,h-.12),(0,h-.30)],3)[1:]]; board_('mahog',G,P,-.09,.0,'v'); tube('brass',[G(*p,-.045) for p in P[2:]],.034,7); fl('mahd',G,.22,D-.22,1.75,h-.30,0,.06,.02); [bx('mahd',G,q-.07,q+.07,0,.45,-.11,.02,skip='') for q in(.09,D-.09)]
    bx('mahog',F,a,b,1.15,1.72,D-.10,D,'u',skip=''); fl('mahd',F,a+.1,b-.1,1.22,1.65,D,.05,.018); bx('linen',F,a+.03,b-.03,1.55,2.02,.04,D-.11,skip='bto'); bedding(F,a+.02,b-.03,2.34,.05,D-.11)
shape('berth'); berth()
def uberth():   # the hinged upper berth folded up against the side above the settee
    F=L0; bx('mahog',F,-3.05,3.05,4.75,6.85,.0,.55,'u',skip='b'); fl('mahd',F,-2.9,-.08,4.92,6.70,.55); fl('mahd',F,.08,2.9,4.92,6.70,.55); bx('mahd',F,-3.08,3.08,6.85,6.93,0,.60); bx('mahd',F,-3.08,3.08,4.68,4.75,0,.60); [turn('brass',F,x,4.98,[(.05,.55),(.05,.58),(.03,.60),(0,.60)],8) for x in(-2.5,2.5)]
def bunk():   # two tiers with drawers below, curtains on a brass rail to each
    F=L0; a,b=-3.05,3.05; D=2.05; bx('mahd',F,a+.06,b-.06,0,.25,.05,D-.16,skip='bt'); bx('mahog',F,a,b,.25,1.50,.03,D-.05,'u',skip='bto')
    for i in range(2): x0,x1=a+.10+i*2.96,a+.10+i*2.96+2.94; bx('mahog',F,x0+.03,x1-.03,.36,1.02,D-.06,D-.015,'u'); fl('mahd',F,x0+.10,x1-.10,.42,.96,D-.015,.05,.018); [cuph(F,x0+q,.73,D-.012) for q in(.8,2.14)]
    [bx('mahd',F,a,b,z,z+.05,D-.05,D,skip='b') for z in(.27,1.10,1.45)]
    for s in(a,b): G=lambda u,v,d,s=s:F(s+(d if s<0 else -d),v,u); bx('mahog',G,0,D,.25,2.7,-.05,.03,'v',skip=''); bx('mahog',G,0,D,4.0,5.9,-.05,.03,'v',skip=''); [bx('mahd',G,q-.06,q+.06,0,7.15,-.06,.06,'v',skip='') for q in(.07,D-.06)]
    lee(F,a,b,1.50,2.62,2.02,D-.09,D); lee(F,a,b,4.10,5.10,4.62,D-.09,D); bx('mahog',F,a,b,3.98,4.10,.03,D-.02,'u'); [bedding(F,a+.05,b-.05,z,.06,D-.12,quilted=True,bl_=(z<3),k=z) for z in(2.08,4.62)]
    for z1,z0,se in((3.86,2.16,3),(6.98,4.80,7)):
        tb('brass',F,[(a-.02,z1,D-.02),(a-.02,z1,D+.12),(b+.02,z1,D+.12),(b+.02,z1,D-.02)],.024,8); cloth_('curt',F,a+.06,a+.98,z0,z1-.05,D+.12,5,.070,4.6,seed=se,nz=7); cloth_('curt',F,b-.60,b-.06,z0,z1-.05,D+.12,3,.070,2.6,seed=se+1,nz=7); [tb('brass',F,[(x+.035*math.cos(t),z1+.0+.035*math.sin(t),D+.12+.0*t) for t in np.linspace(0,2*pi,7)],.007,3,cap=False) for x in(a+.12,a+.32,a+.52,a+.72,a+.92,b-.12,b-.34,b-.56)]
    for s in(1.62,2.28): tb('mahd',F,[(s,.02,D+.62),(s,4.70,D+.02)],.045,6)
    for i in range(4): t=(i+1)/5.2; bx('mahd',F,1.62,2.28,t*4.7,t*4.7+.05,D+.62-.60*t-.12,D+.62-.60*t+.12,skip='')
shape('bunk'); bunk()
def sofa(w,m='moq',p='pipe',arm=False,wood='mahog',wd_='mahd',back=3.22):   # bunker settee: drawers below, piped squab, buttoned back
    F=L0; D=2.25; h=w/2; bx(wd_,F,-h+.05,h-.05,0,.26,.05,D-.20,skip='bt'); bx(wood,F,-h,h,.26,1.10,.03,D-.08,'u',skip='bt'); n=max(1,round(w/3)); q=w/n
    for i in range(n): x0=-h+i*q+.06; x1=x0+q-.12; bx(wood,F,x0,x1,.36,1.00,D-.08,D-.045,'u'); fl(wd_,F,x0+.06,x1-.06,.42,.94,D-.045,.045,.016); [cuph(F,x,.72,D-.042) for x in((x0+x1)/2-q*.24,(x0+x1)/2+q*.24)]
    bx(wd_,F,-h,h,1.06,1.13,.03,D-.03,skip='b'); U=lambda a,b,c:F(a,c,b); a0,a1=(-h+.04,h-.04) if not arm else (-h+.42,h-.42)
    nb=max(2,round((a1-a0)/.95)); bs=[a0+(a1-a0)*(i+.5)/nb for i in range(nb)]; soft(m,p,U,a0,a1,.42,D-.02,1.13,1.52,int(w*6),8,[(x,1.33) for x in bs],.075)
    bk=lambda a,b,c:F(a,b,c-.10*(b-1.5)/1.7); soft(m,p,bk,a0,a1,1.48,back,.12,.40,int(w*6),10,[(x,z) for z,o in((2.05,0),(2.72,1)) for x in(bs if not o else [(s+t)/2 for s,t in zip(bs,bs[1:])]) if z<back-.3],.07); bx(wd_,F,-h,h,back+.0,back+.075,.0,.30,'u',skip='b')
    if arm:
        for s in(-1,1): E_=(-h,-h+.40) if s<0 else (h-.40,h); soft(m,p,lambda a,b,c:F(a,c,b),*E_,.10,D-.02,1.10,2.12,4,8,(),.06); bx(wood,F,E_[0]+.05,E_[1]-.05,1.13,2.10,D-.03,D-.0,'v')
    else:
        for s in(-1,1): G=(lambda u,v,d,s=s:F(s*(h-d),v,u)); P=[(.02,1.10),(D-.04,1.10),(D-.04,1.80)]+[tuple(q) for q in crom([(D-.04,1.80),(D-.16,2.02),(D-.55,2.10),(1.05,2.16),(.62,2.5),(.42,back+.02),(.02,back+.06)],3)[1:]]; board_(wood,G,P,-.02,.05,'v'); tube(wd_,[G(*q,.015) for q in P[2:]],.045,6)
shape('sofa'); sofa(6.2); shape('sofs'); sofa(3.7); shape('sofr'); sofa(6.8,'rep','rpipe',True,'oakt','oakm',3.45)
def wardrobe(w,D,h=6.75,leaves=1,wood='mahog',wd_='mahd',glass=False):
    F=L0; a,b=-w/2,w/2; bx(wd_,F,a+.03,b-.03,0,.28,.02,D-.10,skip='bt'); bx(wood,F,a,b,.28,h-.18,.0,D,'v',skip='bto'); bx(wd_,F,a-.05,b+.05,h-.18,h-.08,0,D+.06,skip='b'); bx(wd_,F,a-.10,b+.10,h-.08,h,0,D+.11,skip='b'); bx(wd_,F,a-.02,b+.02,.26,.36,0,D+.025,skip='b')
    bx(wood,F,a+.10,b-.10,.44,1.10,D-.01,D+.03,'u'); fl(wd_,F,a+.16,b-.16,.50,1.04,D+.03,.05,.018); [cuph(F,x,.80,D+.035) for x in((-.45,.45) if w>2.4 else(0,))]; bx(wd_,F,a-.02,b+.02,1.18,1.24,0,D+.025,skip='b'); q=(w-.16)/leaves
    for i in range(leaves):
        x0=a+.08+i*q+.02; x1=x0+q-.04; bx(wood,F,x0,x1,1.32,h-.28,D-.01,D+.035,'v')
        if glass and i==0: rect('mirror',F,x0+.17,x1-.17,1.52,h-.48,D+.038); frame(wd_,F,x0+.12,x1-.12,1.47,h-.43,[(0,D+.03),(0,D+.065),(.05,D+.065),(.07,D+.04)])
        else: fl(wd_,F,x0+.14,x1-.14,1.48,3.25,D+.035,.07,.022); fl(wd_,F,x0+.14,x1-.14,3.42,h-.44,D+.035,.07,.022)
        k=x1-.07 if i==0 else x0+.07; turn('brass',F,k,3.34,[(.05,D+.035),(.05,D+.05),(.02,D+.06),(.018,D+.10),(.05,D+.12),(.055,D+.15),(0,D+.165)],9); bx('brass',F,k-.02,k+.02,3.05,3.17,D+.035,D+.042)
    for s in(a,b): G=lambda u,v,d,s=s:F(s+(d if s>0 else -d),v,u); fl(wd_,G,.14,D-.14,1.48,h-.44,0,.07,.02)
shape('wd'); wardrobe(2.0,1.95); shape('wdn'); wardrobe(1.55,1.75); shape('wdw'); wardrobe(3.15,1.6,6.75,2); shape('wdm'); wardrobe(2.0,1.95,6.75,1,glass=True); shape('wdo'); wardrobe(3.3,1.9,7.2,2,'oakt','oakm',glass=True); shape('wdp'); wardrobe(3.3,1.9,7.2,2,'oakt','oakm',glass=True)
for n_,w_,d_ in(('wd~',2.0,1.95),('wdn~',1.55,1.75)): shape(n_); bx('mahog',L0,-w_/2,w_/2,0,6.75,0,d_,'v'); fl('mahd',L0,-w_/2+.2,w_/2-.2,1.4,6.4,d_)
def holed(m,F,T,cu,cd,r,z0,z1,sc=(4,2)):   # level board, outline T (u,d), with a round hole for a bowl
    k0=min(range(len(T)),key=lambda i:math.atan2(T[i][1]-cd,T[i][0]-cu)%(2*pi)); T=T[k0:]+T[:k0]; n=len(T); A0=[math.atan2(p[1]-cd,p[0]-cu) for p in T]; O=[(cu+r*math.cos(a),cd+r*math.sin(a)) for a in A0]; f=lambda p:(p[0]/sc[0]+.13,p[1]/sc[1]+.31)
    for i in range(n):
        j=(i+1)%n; quad(m,[F(p[0],z1,p[1]) for p in(O[j],O[i],T[i],T[j])],[f(p) for p in(O[j],O[i],T[i],T[j])]); quad(m,[F(p[0],z0,p[1]) for p in(O[i],O[j],T[j],T[i])],[f(p) for p in(O[i],O[j],T[j],T[i])]); quad(m,[F(T[j][0],z0,T[j][1]),F(T[i][0],z0,T[i][1]),F(T[i][0],z1,T[i][1]),F(T[j][0],z1,T[j][1])],[(.1,0),(.3,0),(.3,.05),(.1,.05)])
def rcd(a,b,c,e,r,n=4,k=3):   # round-cornered outline with points along the sides too
    P=rc(a,b,c,e,r,n); Q=[]
    for i in range(len(P)): p,q=P[i],P[(i+1)%len(P)]; m=max(1,int(math.dist(p,q)/.28)); Q+=[(p[0]+(q[0]-p[0])*t/m,p[1]+(q[1]-p[1])*t/m) for t in range(m)]
    return Q
def folder(closed=False):   # folding lavatory: water tank above, basin that lets down from the cabinet, slop can below
    F=L0; w=1.10; D=1.0; bx('mahd',F,-w+.03,w-.03,0,.22,.02,D-.08,skip='bt'); bx('mahog',F,-w,w,.22,2.16,.0,D,'v',skip='b'); [bx('mahog',F,min(q,s*w),max(q,s*w),2.16,2.45,0,D,'v',skip='b') for s,q in((-1,-.72),(1,.72))]; bx('mahog',F,-w,w,4.15,5.35,.0,.62,'u',skip='b'); [bx('mahog',F,s*w-.09*(s>0),s*w+.09*(s<0),2.45,4.15,0,.80,'v',skip='') for s in(-1,1)]; rect('mahog',F,-w+.09,w-.09,2.45,4.15,.03)
    bx('mahd',F,-w-.05,w+.05,5.35,5.44,0,.68,skip='b'); bx('mahd',F,-w-.09,w+.09,5.44,5.51,0,.73,skip='b'); [fl('mahd',F,x-.48,x+.48,.40,2.02,D,.06,.022) for x in(-.53,.53)]; [turn('brass',F,x,1.55,[(.04,D),(.04,D+.03),(.05,D+.06),(0,D+.08)],8) for x in(-.09,.09)]; fl('mahd',F,-w+.12,w-.12,4.30,5.20,.62,.06,.02)
    for z in(.62,.72,.82): [bx('dark',F,x-.22,x+.22,z,z+.035,D,D+.002) for x in(-.53,.53)]
    if closed:   # flap up: the front of the cabinet is one more panel
        bx('mahog',F,-w+.10,w-.10,2.47,4.13,.70,.785,'u',skip=''); fl('mahd',F,-w+.20,w-.20,2.60,3.98,.785,.07,.022); turn('brass',F,0,4.04,[(.035,.785),(.035,.80),(.06,.83),(.05,.86),(0,.865)],9); [bx('brass',F,s*.72-.12,s*.72+.12,2.445,2.50,.72,.80,skip='') for s in(-1,1)]; tb('mahd',F,[(-w+.12,2.46,.76),(w-.12,2.46,.76)],.03,6)
        bx('mahog',F,-.72,.72,2.16,2.45,D-.06,D-.004,'u',skip='b'); bx('mahog',F,-w+.02,w-.02,2.42,2.452,.60,D-.002,'u',skip='b')
        tb('nickel',F,[(-w+.10,2.09,D+.0),(-w+.10,2.09,D+.14),(w-.10,2.09,D+.14),(w-.10,2.09,D+.0)],.022,7); cloth_('towelm',F,-.62,.12,.84,2.12,D+.155,2,.022,1.0,sc=2.,nz=5,seed=6,flare=.3); return
    rect('mirror',F,-.80,.80,3.05,4.05,.05); frame('mahd',F,-.86,.86,2.99,4.11,[(0,.03),(0,.07),(.05,.07),(.07,.045)])
    # let-down flap with the basin in it
    holed('mahog',F,rcd(-w+.10,w-.10,.05,1.66,.10),0,.86,.60,2.45,2.56); tb('mahd',F,[(-w+.12,2.505,1.66),(w-.12,2.505,1.66)],.058,8); up('porc',F,0,.86,2.56,[(.66,.0),(.675,.03),(.65,.045),(.60,.02),(.55,-.10),(.40,-.27),(.12,-.33),(0,-.33)],26); up('nickel',F,0,.86,2.235,[(.05,.0),(.05,.012),(0,.014)],8); [tb('brass',F,[(s*(w-.12),2.60,1.50),(s*(w-.12),3.6,.50)],.010,4) for s in(-1,1)]
    turn('nickel',F,0,2.86,[(.06,.03),(.06,.06),(.035,.08),(.035,.22)],10); tb('nickel',F,[(0,2.86,.20),(0,2.88,.34),(0,2.82,.42),(0,2.76,.43)],.034,8,3); up('nickel',F,0,.16,2.90,[(.03,0),(.03,.08),(.07,.085),(.07,.11),(0,.11)],8)
    for x,m_ in((-.80,'soap'),(.80,'glass')): bx('porc',F,x-.17,x+.17,2.62,2.66,.05,.38); up('porc' if m_=='soap' else 'pane',F,x,.22,2.66,[(.13,0),(.15,.05),(.13,.05),(.11,.02),(0,.02)] if m_=='soap' else [(.0,.0),(.095,.0),(.11,.32),(.10,.32),(.088,.015)],12)
    up('soapm',F,-.80,.22,2.68,[(.09,0),(.10,.03),(.08,.06),(0,.065)],10)
    tb('nickel',F,[(-w+.10,2.09,D+.0),(-w+.10,2.09,D+.18),(w-.10,2.09,D+.18),(w-.10,2.09,D+.0)],.022,7); cloth_('towelm',F,-.70,.10,.82,2.12,D+.20,2,.028,1.0,sc=2.,nz=5,seed=5,flare=.4); cloth_('towelm',F,.22,.85,1.02,2.12,D+.20,2,.028,1.0,sc=2.,nz=5,seed=8,flare=.4)
mat('soapm',(.78,.70,.50),.35,web=dict(k='glaze')); mat('towelm',tex='c_linen.jpg',nrm='c_linen_n.png',rough=.95,ns=1.1,bakecol=(.75,.74,.70),two=True,web=dict(k='linen',cut=.7))
shape('flc'); folder(True); shape('flc~'); bx('mahog',L0,-1.1,1.1,0,2.45,0,1.0,'v'); bx('mahog',L0,-1.0,1.0,2.45,4.15,0,.79,'u'); bx('mahog',L0,-1.1,1.1,4.15,5.5,0,.65,'u'); bx('towelm',L0,-.6,.1,1.1,2.4,1.1,1.16); shape('fl'); folder(); shape('fl~'); bx('mahog',L0,-1.1,1.1,0,2.5,0,1.0,'v'); bx('mahog',L0,-1.1,1.1,4.15,5.5,0,.65,'u'); bx('porc',L0,-.9,.9,2.5,2.62,.1,1.6); rect('mirror',L0,-1.0,1.0,2.6,4.15,.05); bx('towelm',L0,-.7,.8,1.1,2.4,1.1,1.2)
def heater():   # "Prometheus" pattern electric heater: pierced iron case with glowing elements behind
    F=L0; bx('iron',F,-.56,.56,.10,1.52,.08,.46,skip='bf'); frame('iron',F,-.56,.56,.10,1.52,[(0,.40),(0,.48),(.09,.48),(.09,.42)]); rect('fire',F,-.48,.48,.20,1.42,.28); [bx('iron',F,x-.012,x+.012,.19,1.43,.40,.43) for x in np.linspace(-.40,.40,9)]; [bx('brass',F,-.47,.47,z-.014,z+.014,.43,.445) for z in(.42,.81,1.20)]; bx('iron',F,-.60,.60,1.52,1.60,.05,.51,skip='b'); tb('brass',F,[(-.50,1.66,.28),(.50,1.66,.28)],.022,6); [up('brass',F,x,.28,1.60,[(.03,0),(.02,.03),(.03,.07),(0,.09)],7) for x in(-.50,.50)]; [up('iron',F,x,y,0,[(.05,0),(.04,.10),(0,.10)],6) for x in(-.48,.48) for y in(.14,.42)]; turn('ebon',F,.38,.145,[(.035,.48),(.035,.51),(0,.52)],8)
shape('ht'); heater(); shape('ht~'); bx('iron',L0,-.58,.58,.05,1.6,.05,.42); rect('fire',L0,-.46,.46,.2,1.4,.425)
def armchair(seat='leath'):   # round-backed office armchair with turned spindles, faces +y
    I=lambda u,v,d:(u,d,v); n=13; R_=.86; T=np.linspace(-pi*.60,pi*.60,n); arc=lambda t,r,z,b=0:(r*math.sin(t),-.10-r*.92*math.cos(t)*(1 if math.cos(t)>0 else .9)+b,z)
    top=[arc(t,R_,2.52+.20*max(0,math.cos(t))**2) for t in T]; G=[[(p[0]*(1+q),p[1]*(1+q*.9),p[2]+z) for q,z in((-.07,-.04),(.07,-.04),(.085,.03),(.0,.055),(-.085,.03),(-.07,-.04))] for p in top]; grid('mahog',G,[[(i*.12,j*.05) for j in range(6)] for i in range(n)]); [add('mahog',G[k][:5],[(0,1,2,3,4)],[[(0,0)]*5]) for k in(0,-1)]
    crest_=[arc(t,R_*.985,2.70+.28*max(0,math.cos(t*1.35))**1.5) for t in np.linspace(-.95,.95,9)]; low=[(p[0],p[1],2.56+.18*max(0,math.cos(t))**2) for p,t in zip(crest_,np.linspace(-.95,.95,9))]; [grid('mahog',[[(p[0]*k,p[1]*k,p[2]) for p in (b,c)] for b,c in zip(low,crest_)],[[(i*.15,0),(i*.15,.2)] for i in range(9)],flip=(k>1)) for k in(1.035,.965)]; tube('mahog',crest_,.036,6)
    seatp=[(.80*math.cos(t)*(1.0 if math.sin(t)<0 else 1.06),.02+.76*math.sin(t),0) for t in np.linspace(0,2*pi,25)[:-1]]; grid('mahog',[[(p[0]*k,p[1]*k,z) for k,z in((.90,1.40),(1.,1.43),(1.02,1.48),(1.,1.53),(.93,1.555))] for p in seatp+[seatp[0]]],[[(i*.1,j*.04) for j in range(5)] for i in range(25)]); grid(seat,[[(p[0]*k,p[1]*k,z) for k,z in((.90,1.555),(.86,1.60),(.55,1.635),(.0,1.64))] for p in seatp+[seatp[0]]],[[(p[0]*k/2,p[1]*k/2) for k in(.90,.86,.55,0)] for p in seatp+[seatp[0]]])
    sp=[(0,.026),(.25,.022),(.5,.038),(.75,.022),(1,.026)]
    for t in np.linspace(-pi*.52,pi*.52,11): p=arc(t,.80,1.52); q=arc(t,R_,2.49+.20*max(0,math.cos(t))**2); tube('mahog',[tuple(np.array(p)*(1-s)+np.array(q)*s) for s,_ in sp],[r for _,r in sp],5,cap=False)
    for x,y in((-.52,-.42),(.52,-.42),(-.56,.52),(.56,.52)): P=[(x*(1+.30*s),y*(1+.30*s),1.42*(1-s)) for s in(0,.12,.25,.5,.72,.8,1)]; tube('mahog',P,[.045,.062,.045,.066,.048,.056,.034],8)
    for x in(-1,1): tube('mahog',[(x*.60,-.48,.62),(x*.63,.0,.62),(x*.65,.60,.62)],[.022,.036,.022],6)
    tube('mahog',[(-.62,.06,.62),(0,.06,.62),(.62,.06,.62)],[.022,.036,.022],6)
shape('chair'); armchair(); shape('chair~'); lathe('mahog',[(.0,1.40),(.80,1.42),(.82,1.52),(.76,1.56)],(0,0,0),10); lathe('leath',[(.76,1.56),(.5,1.62),(0,1.63)],(0,0,0),10); tube('mahog',[(.86*math.sin(t),-.10-.79*math.cos(t),2.58) for t in np.linspace(-1.9,1.9,9)],.07,5); [tube('mahog',[(.83*math.sin(t),-.10-.76*math.cos(t),1.5),(.86*math.sin(t),-.10-.79*math.cos(t),2.55)],.03,3) for t in np.linspace(-1.6,1.6,7)]; [tube('mahog',[(x*.52,y*.45,1.4),(x*.70,y*.62,0)],.05,4) for x in(-1,1) for y in(-1,1)]
def tub(m='rep',p='rpipe',wood='oakm'):   # deep tub easy chair
    n=15; T=np.linspace(-pi*.72,pi*.72,n); f=lambda t,r,z:(r*math.sin(t),-r*math.cos(t),z); H=lambda t:2.05+.72*(.5+.5*math.cos(t*1.25)); pr=[(1.06,.45),(1.12,1.0),(1.15,1.6),(1.17,'a'),(1.12,'b'),(1.0,'c'),(.88,'b'),(.80,'a'),(.72,1.6),(.70,1.25)]; hh=lambda q,t:{'a':H(t)-.10,'b':H(t)+.02,'c':H(t)+.07}.get(q,q if not isinstance(q,str) else 0)
    grid(m,[[f(t,r,hh(z,t)) for r,z in pr] for t in T],[[(t*1.0/.75*1.0,k*.32) for k in range(len(pr))] for t in T]); [add(m,[f(t,r,hh(z,t)) for r,z in pr],[tuple(range(len(pr)))],[[(r,(hh(z,t))/.75) for r,z in pr]]) for t in(T[0],T[-1])]; [tube(p,[f(t,r,hh(z,t)) for r,z in pr],.018,5) for t in(T[0],T[-1])]; tube(p,[f(t,1.0,H(t)+.072) for t in T],.018,5)
    I=lambda a,b,c:(a,b,c); soft(m,p,I,-.70,.70,-.66,.92,.95,1.42,8,8,(),.12,sc=.75,r=.25); bx(wood,L0,-.78,.78,.42,.95,-.60,.86,'u',skip='b'); grid(wood,[[f(t,r,z) for r,z in((1.0,.30),(1.08,.32),(1.08,.46),(1.0,.48))] for t in T],[[(t/4,k*.05) for k in range(4)] for t in T]); [lathe(wood,[(.045,0),(.055,.12),(.075,.20),(.075,.42),(0,.42)],(x,y,0),8) for x,y in((-.80,.72),(.80,.72),(-.62,-.72),(.62,-.72))]
shape('tub'); tub(); shape('easy'); tub('leath','leath','mahd')
def stool(): lathe('mahd',[(.52,0),(.52,.05),(.20,.12),(.10,.22),(.085,.9),(.13,1.0),(.10,1.12),(.40,1.22),(.42,1.30)],(0,0,0),18); lathe('moq',[(.44,1.30),(.50,1.36),(.50,1.48),(.40,1.56),(0,1.60)],(0,0,0),18); tube('pipe',[(.505*math.cos(t),.505*math.sin(t),1.36) for t in np.linspace(0,2*pi,19)],.018,5,cap=False)
shape('stool'); stool()
def bureau():   # chest of drawers with a writing flap, let down
    F=L0; w=1.27; D=1.55; bx('mahd',F,-w+.03,w-.03,0,.25,.02,D-.10,skip='bt'); bx('mahog',F,-w,w,.25,2.45,0,D,'u',skip='bt'); drawers(F,-w+.03,w-.03,(.32,.98,1.62,2.25),D); [turn('brass',F,0,z,[(.03,D+.03),(.025,D+.045),(0,D+.05)],6) for z in(.84,1.48,2.12)]; bx('mahd',F,-w-.03,w+.03,2.40,2.47,0,D+.04,skip='b')
    P=[(0,2.45),(D-.05,2.45),(.72,3.52),(0,3.52)]
    for s in(-1,1): G=lambda u,v,d,s=s:F(s*(w-d),v,u); board_('mahog',G,P,.0,.07,'v')
    bx('mahog',F,-w,w,3.50,3.58,0,.76,'u',skip=''); rect('mahog',F,-w+.07,w-.07,2.47,3.5,.04)
    for x in(-.62,-.02,.58): bx('mahd',F,x-.02,x+.02,2.47,3.5,.04,.60,'v'); 
    bx('mahd',F,-w+.07,w-.07,2.95,2.99,.04,.60); [bx('paper' if 0 else 'white',F,x-.18,x+.18,z,z+h,.08,.50) for x,z,h in((-.92,2.47,.22),(-.30,2.99,.14),(.28,2.47,.16),(.90,2.99,.25))]; bx('books',F,-.55,-.10,2.47,2.90,.10,.52)
    bx('mahog',F,-w+.08,w-.08,2.42,2.47,D,D+1.02,'u',skip=''); rect('leath',lambda u,v,d:F(u,2.472,v),-w+.20,w-.20,D+.10,D+.90,uv=(0,1.,0,.4)); [tb('brass',F,[(s*(w-.1),2.50,D+.70),(s*(w-.1),3.1,D-.45)],.009,4) for s in(-1,1)]; sheets(F,.10,2.473,D+.46,.12,5,cell_='form0'); up('china',F,.72,D+.28,2.473,[(.09,0),(.10,.05),(.08,.11),(.04,.12),(.04,.09),(0,.09)],10); tb('mahd',F,[(.30,2.49,D+.22),(.62,2.50,D+.34)],.010,5)
shape('bur'); bureau(); shape('burs'); bureau()
def pedesk(wood='mahog',wd_='mahd'):   # pedestal desk with a leather top and a low gallery of pigeonholes
    F=L0; w=1.77; D=1.70
    for s in(-1,1): a,b=(-w,-w+1.12) if s<0 else (w-1.12,w); bx(wd_,F,a+.03,b-.03,0,.20,.04,D-.10,skip='bt'); bx(wood,F,a,b,.20,2.22,.02,D-.04,'v',skip='bt'); drawers(F,a,b,(.26,.90,1.50,2.10) if 0 else (.26,.92,1.56,2.16),D-.04,wood)
    bx(wood,F,-w+1.12,w-1.12,1.92,2.22,.02,D-.05,'u',skip='bt'); drawers(F,-w+1.12,w-1.12,(1.92,2.20),D-.05,wood); bx(wood,F,-w-.05,w+.05,2.22,2.36,.0,D+.03,'u',skip='bo'); bx(wd_,F,-w-.02,w+.02,2.18,2.22,.0,D,skip='bt'); rect('leath',lambda u,v,d:F(u,2.363,v),-w+.14,w-.14,.66,D-.10,uv=(0,1.6,0,.5))
    bx(wood,F,-w+.02,w-.02,2.36,3.10,.02,.09,'u'); bx(wd_,F,-w+.02,w-.02,3.06,3.12,.02,.60); [bx(wd_,F,x-.02,x+.02,2.36,3.06,.09,.58,'v') for x in(-w+.04,-1.1,-.5,.5,1.1,w-.04)]; bx(wd_,F,-1.1,1.1,2.70,2.74,.09,.56); [bx('white',F,x-.24,x+.24,z,z+h,.12,.50) for x,z,h in((-.80,2.36,.12),(.80,2.74,.10),(.80,2.36,.18),(-.80,2.74,.16))]; bx('books',F,-1.68,-1.16,2.36,2.86,.12,.52); bx('books',F,1.16,1.62,2.36,2.92,.12,.54)
    sheets(F,-.10,2.366,1.10,.08,6,cell_='form0'); up('china',F,.62,.86,2.364,[(.13,0),(.14,.04),(.10,.12),(.05,.13),(.05,.10),(0,.10)],12); tb('mahd',F,[(.36,2.385,1.05),(.54,2.39,1.42)],.010,5); [up('brass',F,-.95,.92,2.364,[(.16,0),(.16,.02),(.06,.04),(.035,.08),(.035,.62),(.05,.66),(0,.68)],14)]; tb('brass',F,[(-.95,3.0,.92),(-.95,3.32,.94),(-.95,3.40,1.08),(-.95,3.32,1.20)],.018,6,3); up('shadeg',F,-.95,1.20,3.10,[(.27,0),(.24,.10),(.14,.20),(.06,.25)],16); up('bulb',F,-.95,1.20,3.10,[(0,-.01),(.05,.0),(.08,.07),(.05,.15),(0,.16)],8)
mat('shadeg',(.015,.105,.050),.12,two=True,web=dict(k='glaze'))
shape('desk'); pedesk(); shape('desko'); pedesk('oakt','oakm')
def dressing():   # dressing table with a swing mirror
    F=L0; w=1.25; D=1.40; bx('mahog',F,-w,w,1.72,2.40,.02,D,'u',skip='bt'); drawers(F,-w,0,(1.76,2.36),D); drawers(F,0,w,(1.76,2.36),D); bx('mahog',F,-w-.05,w+.05,2.40,2.50,.0,D+.05,'u',skip='b'); rect('marble',lambda u,v,d:F(u,2.503,v),-w+.05,w-.05,.05,D-.03,sc=(4,4))
    for x in(-w+.07,w-.07): [tb('mahog',F,[(x,1.75,y),(x,1.1,y),(x*.98,.55,y),(x*.96,.0,y)],[.075,.062,.05,.035],8) for y in(.10,D-.09)]
    [tb('mahog',F,[(s*.98,2.50,.32),(s*.98,3.2,.28),(s*.98,4.0,.24)],[.055,.040,.030],8) or bl('mahd',F,(s*.98,4.04,.24),.05) for s in(-1,1)]; P=rc(-.86,.86,2.72,4.55,.30,4); ring('mahog',F,P,[(-.10,.20),(-.10,.29),(-.02,.30),(0,.26)]); poly('mirror',F,P,.262); poly('mahog',lambda u,v,d:F(-u,v,.20-d),P,0.)
    up('nickel',F,-.75,.75,2.505,[(.05,0),(.09,.02),(.10,.08),(.07,.12),(0,.13)],10); bx('mahd',F,.45,.95,2.505,2.56,.60,.78); [bx('white',F,.47+i*.11,.52+i*.11,2.56,2.62,.62,.76) for i in range(4)]; up('pane',F,.72,.35,2.505,[(.09,0),(.11,.10),(.05,.26),(.035,.34),(.045,.36)],10)
shape('dt'); dressing()
def coat(rings=2,m='navy',cap=True,badge='gold',L=3.0,btn='brass',ring_='gold'):
    """uniform coat on a hook, seen from the front, sleeves hanging; cap on the next hook. z 0 = hook height"""
    F=L0; r_=np.random.default_rng(4); turn('brass',F,0,.06,[(.06,0),(.06,.02),(.02,.03),(.018,.12)],8); tb('brass',F,[(0,.06,.10),(0,.0,.18),(0,.03,.24)],.018,6,3); nz=13; N=26; G=[];Q=[]
    prof=[(-.02,.10,.06),(-.08,.26,.11),(-.16,.52,.17),(-.30,.66,.22),(-.60,.68,.27),(-.95,.66,.28),(-1.35,.63,.26),(-1.75,.66,.28),(-2.2,.72,.31),(-2.65,.77,.33),(-L,.79,.34)]
    for i,(z,w,dp) in enumerate(prof):
        t=i/(len(prof)-1); row=[];q=[]
        for j in range(N+1): a=pi*j/N; k=1+.10*t*math.sin(j*1.55+.6)*(1 if 3<j<N-3 else .4); row.append(F(-w*math.cos(a),z,.06+dp*max(0.,math.sin(a))**.75*k)); q.append((j/N*2,z/2))
        G.append(row);Q.append(q)
    grid(m,G,Q); row=[p for p in G[-1]]
    for s in(-1,1):   # sleeves with gold lace, lapels, collar
        P=[(s*.50,-.18,.17),(s*.72,-.50,.20),(s*.80,-1.0,.24),(s*.79,-1.5,.30),(s*.74,-2.02,.36)]; tb(m,F,P,[.15,.185,.185,.175,.165,.165,.160,.155,.15,.148,.145,.143,.142],10,3); 
        for k in range(rings): z=-1.86+.10*k; c=(s*(.752+.004*k),z,.337-.010*k); T=np.linspace(0,2*pi,11); grid(ring_,[[F(c[0]+r*math.cos(t),c[1]+dz,c[2]+r*math.sin(t)) for r,dz in((.152,-.022),(.157,0),(.152,.022))] for t in T],[[(0,0)]*3]*11,flip=True)
        add(m,[F(*p) for p in((s*.045,-1.06,.35),(s*.33,-.55,.325),(s*.40,-.42,.29),(s*.20,-.34,.29),(s*.16,-.16,.235),(s*.02,-.62,.34))],[(0,1,2,3,4,5) if s>0 else (5,4,3,2,1,0)],[[(0,0)]*6]); tb(m,F,[(s*.05,-1.05,.352),(s*.33,-.55,.33),(s*.40,-.42,.295),(s*.20,-.34,.295)],.012,4)
        for z in(-1.02,-1.34,-1.66,-1.98): bl(btn,F,(s*.17-.02,z,.345),(.036,.036,.036),4,7)
        bx(m,F,s*.42-.17,s*.42+.17,-2.06,-1.93,.27,.335)
    tb(m,F,[(-.18,-.12,.16),(-.12,-.04,.10),(0,-.01,.08),(.12,-.04,.10),(.18,-.12,.16)],.045,6,3); tb(m,F,[(.03,-1.06,.352),(.05,-1.8,.36),(.05,-L+.02,.40)],.012,4,3)
    if cap:   # peaked cap, dark cloth top, mohair band, badge
        f=lambda a,b,c:F(1.05+a,.02+b,.42+c); turn('brass',F,1.05,.10,[(.06,0),(.06,.02),(.02,.03),(.018,.22),(.03,.24),(0,.25)],8); C_=lambda a,b,c:F(1.05+a,.06+b*.92-c*.36,.30+c*.92+b*.36); T=np.linspace(0,2*pi,21)
        grid(m,[[C_(r*1.12*math.cos(t),z+(.05*max(0,math.sin(t+pi)) if r>.4 else 0),r*math.sin(t)) for r,z in((.335,.0),(.335,.13),(.37,.17),(.44,.235),(.43,.27),(.30,.285),(0,.285))] for t in T],[[(t/3,k*.1) for k in range(7)] for t in T],flip=True); grid('cable',[[C_(r*1.125*math.cos(t),z,r*math.sin(t)) for r,z in((.338,.0),(.342,.12))] for t in T],[[(0,0)]*2]*21,flip=True)
        T2=np.linspace(.35,pi-.35,11); grid('ebon',[[C_(r*1.1*math.cos(t),z-(.10 if k==2 else .05 if k==1 else 0),r*math.sin(t)) for k,(r,z) in enumerate(((.335,.02),(.45,.0),(.53,-.02)))] for t in T2],[[(0,0)]*3]*11,flip=True); bl(badge,C_,(0,.085,.355),(.055,.055,.055),4,8); tb(badge,C_,[(-.10,.03,.345),(-.075,.10,.352),(-.03,.14,.352)],.012,4,3); tb(badge,C_,[(.10,.03,.345),(.075,.10,.352),(.03,.14,.352)],.012,4,3)
        tb(badge,C_,[(.375*math.cos(t),.015-.012,.348*math.sin(t)) for t in np.linspace(.42,pi-.42,9)],.010,4)
shape('coat'); coat(2); shape('coatm'); coat(0,L=2.7); shape('coat~'); add('navy',[L0(x,z,d) for x,z,d in((-.6,-.3,.05),(-.8,-3,.05),(.8,-3,.05),(.6,-.3,.05),(-.5,-.3,.28),(-.7,-3,.36),(.7,-3,.36),(.5,-.3,.28))],[(4,5,6,7),(0,1,5,4),(3,7,6,2),(0,4,7,3)],[[(0,0)]*4]*4); bx('navy',L0,.65,1.45,-.05,.35,.05,.7)
def belt():   # cork lifebelt in canvas, folded: rows of blocks and the tapes
    for k in range(2):
        for i in range(3):
            x=-.42+i*.42; P=rc(x-.195,x+.195,-.40,.40,.07,1); z=.02+k*.20; grid('canvas',[[(q[0]*1.+(x-q[0])*t,q[1]*(1-t),z+h) for t,h in((.12,0),(0,.05),(0,.12),(.14,.175),(1.,.195))] for q in P+[P[0]]],[[(a*.09,b*.08) for b in range(5)] for a in range(len(P)+1)])
    tube('canvas',[(-.62,.0,.425),(0,.03,.43),(.66,.02,.425)],.026,4,cap=False); tube('canvas',crom([(.60,.1,.42),(.82,.25,.30),(.78,.46,.12),(.70,.62,.02)],2),.022,4,cap=False)
shape('belt'); belt()
def rug():
    rect('rug',FL(.035),-2.25,2.25,-1.125,1.125,uv=None,sc=(1,1)) if 0 else quad('rug',[(-2.25,-1.125,.035),(2.25,-1.125,.035),(2.25,1.125,.035),(-2.25,1.125,.035)],[(0,0),(0,1),(1,1),(1,0)][::1]); [quad('fringe',[(-2.25,s*1.125,.0),(2.25,s*1.125,.0),(2.25,s*1.125,.035),(-2.25,s*1.125,.035)],[(0,0)]*4) for s in(-1,1)]
    for s in(-1,1): V=[];Fc=[]; [(V.extend([(s*2.25,y,.036),(s*2.25,y+.05,.036),(s*(2.42+.02*math.sin(y*37)),y+.045+.02*math.sin(y*51),.006),(s*(2.42+.02*math.sin(y*37)),y+.012+.02*math.sin(y*51),.006)]),Fc.append((4*i,4*i+3,4*i+2,4*i+1) if s>0 else (4*i,4*i+1,4*i+2,4*i+3))) for i,y in enumerate(np.linspace(-1.11,1.06,32))]; add('fringe',V,Fc,[[(0,0)]*4]*len(Fc))
shape('rug'); rug()
def wcurt():   # pair of cretonne curtains on a brass rail over a window
    F=L0; tb('brass',F,[(-1.50,7.68,.20),(1.50,7.68,.20)],.026,8); [bl('brass',F,(s*1.52,7.68,.20),.045,4,8) or tb('brass',F,[(s*1.42,7.68,.0),(s*1.42,7.68,.20)],.018,6) for s in(-1,1)]
    for s in(-1,1): a,b=(-1.46,-.80) if s<0 else (.80,1.46); cloth_('curt',F,a,b,3.70,7.64,.20,4,.070,3.0,seed=11+s,nz=7,flare=.1,seg=4)
    [tb('brass',F,[(x,7.645+.045*math.cos(t),.20+.045*math.sin(t)) for t in np.linspace(0,2*pi,7)],.007,3,cap=False) for q in(-1.42,.84) for x in np.linspace(q,q+.58,5)]
shape('wcur'); wcurt(); shape('wcur~'); [bx('curt',L0,a,b,3.70,7.66,.14,.27) for a,b in((-1.46,-.80),(.80,1.46))]
def dcurt(m='curt',w=.92,z1=6.12):   # curtain in a doorway, pushed to the hinge side
    F=lambda u,v,d:(u,d,v); tb('brass',F,[(-w,z1,0),(w,z1,0)],.020,8); cloth_(m,F,-w+.02,-w+.36,.35,z1-.03,0,4,.070,5.2,seed=21,nz=8,flare=.1); [tb('brass',F,[(x,z1-.0+.035*math.cos(t),.035*math.sin(t)) for t in np.linspace(0,2*pi,7)],.006,3,cap=False) for x in np.linspace(-w+.05,-w+.34,5)]
shape('dcur'); dcurt(); shape('dcur~'); box('curt',-.90,-.56,-.07,.07,.35,6.1)
def portiere(): F=lambda u,v,d:(u,d,v); tb('brass',F,[(-1.05,6.26,0),(1.05,6.26,0)],.035,8); [(cloth_('cloth',F,s*.93 if s<0 else .58,-.58 if s<0 else .93,.08,6.22,0,3,.085,1.5,seed=31+s,nz=8,flare=.1)) for s in(-1,1)]
shape('port'); portiere()
shape('blamp'); bracket(L0,0,0); shape('blamp~'); up('bulb',L0,0,.40,.05,[(0,0),(.09,.10),(0,.34)],6); up('brass',L0,0,.2,-.05,[(.05,0),(.05,.08)],5)
def switch(): F=L0; turn('brass',F,0,0,[(.14,0),(.14,.02),(.11,.05),(.08,.06),(0,.065)],14); tb('brass',F,[(0,0,.06),(.02,.05,.13)],.016,5); turn('porc',F,.38,0,[(.11,0),(.11,.02),(.07,.05),(.045,.05),(.045,.07),(0,.075)],14)
shape('sw'); switch(); main()
# ================ rooms
mat('repc',tex='of_rep.jpg',rough=.92,two=True,bakecol=(.26,.046,.034),web=dict(k='cloth',cut=.8)); mat('oilk',(.024,.022,.017),.34,two=True,web=dict(k='cloth',cut=.9)); mat('cork',tex='of_cork.jpg',rough=.96,bakecol=(.42,.25,.11),web=dict(k='canvas'))
def corkmat(x0,x1,y0,y1): rect('cork',FL(.07),x0,x1,y0,y1,sc=(1,1)); [quad('cork',[(*a,0),(*b,0),(*b,.07),(*a,.07)],[(0,0),(math.dist(a,b),0),(math.dist(a,b),.07),(0,.07)]) for a,b in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0)))]
mat('tilew',tex='c_enamel.jpg',nrm='c_enamel_n.png',ns=.15,rough=.18,bakecol=(.8,.79,.74),web=dict(k='glaze')); mat('green',(.030,.085,.042),.95,web=dict(k='cloth')); mat('silver',(.80,.79,.76),.16,1.); mat('lead',(.33,.34,.35),.45,.7); mat('rubber',(.030,.028,.026),.6)
# ---------------- extra shapes: oak bed, medium settee, leather settee, baths
shape('bedo'); _m={'mahog':'oakt','mahd':'oakm'}; _b0=bx,fl,lee,board_,tube
def _sw(f): return lambda m,*a,**k: f(_m.get(m,m),*a,**k)
bx,fl,board_,tube=_sw(bx),_sw(fl),_sw(board_),_sw(tube); _l=lee; lee=lambda *a,**k:_l(*a,**{**k,'m':'oakt'}); bed(); bx,fl,lee,board_,tube=_b0
shape('sofm'); sofa(5.5); shape('sofl'); sofa(6.8,'leath','leath',True); shape('uber'); uberth()
def bathtub(captain=False):   # cast iron, white enamel, wide rolled edge; round at one end, flatter at the tap end (u+)
    L,W=2.72,1.0; n=36; T=np.linspace(0,2*pi,n+1); yc=1.06
    def O(t,k): c,s=math.cos(t),math.sin(t); p=.62 if c>0 else 1.0; return (-(L*abs(c)**p*(1 if c>0 else -1))*(1-(1-k)*.42 if k<1 else 1+(k-1)*.36)*-1,yc+W*abs(s)**(.80 if c>0 else 1.)*(1 if s>0 else -1)*k)
    pr=[(.0,.52),(.52,.52),(.70,.56),(.82,.72),(.885,1.10),(.915,1.62),(.93,1.80),(.965,1.90),(1.02,1.935),(1.075,1.90),(1.09,1.83),(1.065,1.775),(1.0,1.765),(.985,1.60),(.95,1.05),(.84,.62),(.62,.42),(.0,.40)]
    G=[[(-O(t,k)[0],O(t,k)[1],z) for k,z in pr] for t in T]; grid('porc',G,[[(j*.06,i*.05) for j in range(len(pr))] for i in range(n+1)])
    for x,y in((-1.9,.38),(-1.9,1.74),(1.9,.38),(1.9,1.74)): tube('trim',crom([(x,y,.62),(x*1.05,y+(.10 if y>1 else -.10),.40),(x*1.05,y+(.06 if y>1 else -.06),.12),(x*1.07,y+(.14 if y>1 else -.14),.03)],3),[.07,.075,.075,.07,.06,.05,.05,.055,.055,.06],7)
    lathe('nickel',[(0,.0),(.10,.0),(.11,.012),(0,.014)],(-1.95,yc,.525),12)
    if not captain:
        for s in(-1,1): f=fr('S',0.); p=(-2.60,yc+s*.24); tube('nickel',[(p[0],p[1],1.86),(p[0],p[1],2.18)],.045,8); tube('nickel',[(p[0],p[1],2.14),(p[0]+.16,p[1],2.16),(p[0]+.22,p[1],2.06)],.035,7); lathe('nickel',[(0,0),(.055,0),(.05,.05),(.02,.06),(.02,.10)],(p[0],p[1],2.18),8); [tube('nickel',[(p[0]-.10*c,p[1]-.10*q,2.30),(p[0]+.10*c,p[1]+.10*q,2.30)],.018,5) for c,q in((1,0),(0,1))]; ball('china',(p[0],p[1],2.315),.032,n=4,m=7)
        tube('nickel',[(-2.62,yc,1.86),(-2.62,yc,2.34)],.035,8); ball('nickel',(-2.62,yc,2.36),.06,n=4,m=8)
        for s in(-1,1): tube('nickel',[(-2.62,yc+s*.24,1.86),(-2.80,yc+s*.24,1.55),(-2.80,yc+s*.24,.0)],.034,7)
shape('bath'); bathtub(); shape('bathc'); bathtub(True)
def wcp():   # white pedestal pan, mahogany seat, high cistern with chain and china pull
    F=L0; up('porc',F,0,.92,0,[(.42,0),(.44,.05),(.36,.12),(.27,.35),(.28,.65),(.40,.95),(.56,1.20),(.60,1.26),(.60,1.32),(.50,1.33),(.44,1.18),(.22,.80),(0,.72)],22); tb('porc',F,[(0,.95,.45),(0,.90,.22),(0,.55,.12),(0,.0,.12)],.16,10,3); bx('porc',F,-.18,.18,1.02,1.30,.10,.40)
    T=np.linspace(0,2*pi,25); grid('mahog',[[F((.62*k)*math.cos(t),z,.94+(.70*k if math.sin(t)>0 else .62*k)*math.sin(t)) for k,z in((.60,1.40),(.60,1.35),(1.04,1.35),(1.06,1.385),(1.0,1.42),(.66,1.42),(.60,1.40))] for t in T],[[(i*.12,j*.06) for j in range(7)] for i in range(25)]); bx('mahog',F,-.55,.55,1.35,1.42,.10,.40,'u',skip=''); [turn('brass',F,s*.3,1.45,[(.05,.18),(.05,.32),(0,.32)],7) for s in(-1,1)]
    tb('nickel',F,[(0,1.15,.13),(0,3.2,.13),(0,6.15,.13)],.055,9); [bx('nickel',F,-.10,.10,z,z+.05,0,.14) for z in(2.2,4.3)]; bx('mahog',F,-.80,.80,6.15,7.05,.02,.62,'u',skip=''); bx('mahd',F,-.84,.84,7.05,7.12,0,.67,skip='b'); fl('mahd',F,-.70,.70,6.26,6.95,.62,.06,.02); tb('brass',F,[(.62,7.18,.3),(.98,7.10,.3)],.018,6); tb('brass',F,[(.97,7.08,.3),(.97,3.3,.3)],.010,4); lathe('china',[(0,0),(.05,.02),(.065,.12),(.05,.26),(.02,.30),(0,.30)],F(.97,3.0,.3),10)
    turn('china',F,-.95,2.45,[(.0,0),(.22,.0),(.22,.02)],4) if 0 else None; bx('mahd',F,-1.12,-.68,2.35,2.75,0,.06); up('white',F,-.90,.16,2.40,[(.10,-.0),(.10,.30)],10) if 0 else tb('white',F,[(-1.08,2.52,.16),(-.72,2.52,.16)],.13,12)
shape('wcp'); wcp()
def basin(w=1.10,D=1.60):   # Doulton basin in a veined marble slab on nickel brackets, mirror and glass shelf
    F=L0; z=2.62; up('porc',F,0,.86,z,[(.62,.0),(.60,-.02),(.52,-.18),(.30,-.36),(.08,-.40),(0,-.40)],26); holed('marble',F,rcd(-w,w,.0,D,.12),0,.86,.61,z-.12,z,(3,3)); bx('marble',F,-w,w,z,z+.55,.0,.09)
    for s in(-1,1): tb('nickel',F,[(s*.88,z-.13,1.42),(s*.88,z-.13,.05),(s*.88,1.70,.05)],.030,7); tb('nickel',F,[(s*.88,1.72,.05),(s*.88,2.05,.50),(s*.88,z-.14,1.30)],.026,6,4); f=(s*.34,.20); up('nickel',F,*f,z,[(.06,0),(.06,.03),(.035,.05),(.035,.22),(.05,.23),(.05,.28),(.02,.30),(.02,.34)],9); [tb('nickel',F,[(f[0]-.09*c,z+.34,f[1]-.09*q),(f[0]+.09*c,z+.34,f[1]+.09*q)],.016,5) for c,q in((1,0),(0,1))]; tb('nickel',F,[(f[0],z+.19,f[1]),(f[0]*.92,z+.21,f[1]+.22),(f[0]*.88,z+.12,f[1]+.30)],.030,7,3); bl('china',F,(f[0],z+.355,f[1]),(.035,.035,.02),3,8)
    tb('nickel',F,[(0,z-.40,.86),(0,1.75,.86),(0,1.60,.72),(0,1.75,.55),(0,1.75,.0)],.055,8,3); rect('mirror',F,-.78,.78,3.62,5.55,.05); frame('nickel',F,-.82,.82,3.58,5.59,[(0,.0),(0,.06),(.03,.07),(.05,.05)]); bx('pane',F,-.80,.80,3.40,3.425,.03,.42,skip=''); [tb('nickel',F,[(s*.72,3.39,.0),(s*.72,3.39,.40)],.016,5) for s in(-1,1)]; up('pane',F,.50,.22,3.43,[(0,.0),(.10,.0),(.115,.32),(.105,.32),(.09,.015)],12); up('china',F,-.48,.22,3.43,[(0,0),(.12,0),(.13,.10),(.11,.12),(0,.12)],12); bx('soapm',F,-.98,-.72,z+.0,z+.07,.18,.36)
shape('basin'); basin()
def chartt(w=2.80):   # chart table: shallow chart drawers, cupboards below, a chart pinned on top
    F=L0; D=1.95; bx('mahd',F,-w+.05,w-.05,0,.25,.03,D-.18,skip='bt'); bx('mahog',F,-w,w,.25,3.02,.0,D-.06,'u',skip='bt'); bx('mahog',F,-w-.05,w+.05,3.02,3.13,0,D+.02,'u',skip='bo'); bx('mahd',F,-w-.02,w+.02,2.97,3.02,0,D-.01,skip='bt'); drawers(F,-w,0,(.32,.80,1.28,1.76,2.24,2.60,2.95),D-.06,h=None); drawers(F,0,w,(.32,.80,1.28,1.76,2.24,2.60,2.95),D-.06,h=None)
    for z in(.56,1.04,1.52,2.0,2.42,2.78): [bx('brass',F,x-.12,x+.12,z-.02,z+.05,D-.03,D-.0) for x in(-w*.72,-w*.28,w*.28,w*.72)]
    c,s=math.cos(.03),math.sin(.03); q=lambda x,y:F(-.30+x*c-y*s,3.136,1.0-(x*s+y*c)); quad('chart',[q(-1.75,-.86),q(1.75,-.86),q(1.75,.86),q(-1.75,.86)],R(0,1,0,1)); [up('lead',F,x,y,3.137,[(.10,0),(.10,.10),(.03,.13),(.03,.18),(.05,.20),(0,.21)],10) for x,y in((-1.95,.28),(1.35,.28),(1.33,1.72))]
    for i in range(2): bx('ebon' if 0 else 'mahd',F,.10,1.20,3.14,3.175,1.18+i*.24,1.30+i*.24,skip='b')   # parallel rulers
    for x in(.30,.98): tb('brass',F,[(x,3.185,1.24),(x+.07,3.185,1.48)],.014,5)
    tb('brass',F,[(-.55,3.20,1.05),(-.95,3.145,1.35)],.013,5); tb('brass',F,[(-.55,3.20,1.05),(-1.02,3.145,1.16)],.013,5); bl('brass',F,(-.55,3.205,1.05),.03,4,7); tb('mahd',F,[(-.35,3.15,1.62),(.20,3.15,1.70)],.012,5); bx('books',F,1.62,2.35,3.13,3.32,.22,.78,skip=''); bx('books',F,1.70,2.42,3.32,3.46,.25,.76,skip='')
    up('brass',F,-2.38,.40,3.13,[(.20,0),(.20,.03),(.07,.06),(.04,.12),(.04,.80),(.06,.84),(0,.86)],14); tb('brass',F,[(-2.38,3.95,.40),(-2.38,4.28,.44),(-2.36,4.34,.62),(-2.34,4.22,.78)],.020,6,3); up('shadeg',F,-2.34,.78,3.98,[(.30,0),(.27,.11),(.16,.22),(.06,.27)],16); up('bulb',F,-2.34,.78,3.98,[(0,-.01),(.05,.0),(.085,.08),(.05,.17),(0,.18)],8)
shape('ctab'); chartt()
def boots(): [ (lathe('rubber',[(.15,.42),(.155,.7),(.17,1.05),(.185,1.40),(.175,1.41),(.15,1.05)],(s*.20,.30,0),10),tube('rubber',crom([(s*.20,.22,.10),(s*.20,.40,.12),(s*.21,.70,.10),(s*.22,.92,.09)],3),[.13,.14,.145,.145,.14,.135,.13,.125,.12,.09],8),tube('rubber',[(s*.20,.28,.10),(s*.20,.30,.45)],.145,9)) for s in(-1,1)]
shape('boots'); boots(); shape('oilc'); coat(0,'oilk',False,L=3.7,btn='iron')
for n_,r_n,crl in(('coat1',1,0),('coat2',1,1),('coat3',2,1),('coat4',3,1),('coat5',4,1)):
    shape(n_); coat(r_n,L=2.62)
    if crl:   # the looped top ring of the senior officers
        for s in(-1,1): z=-1.86+.10*(r_n-1); c=(s*(.752+.004*(r_n-1)+.11),z+.075,.337+.115); T=np.linspace(0,2*pi,13); grid('gold',[[L0(c[0]+(.055+q)*math.cos(t)*.75,c[1]+(.055+q)*math.sin(t),c[2]-s*0-(.055+q)*math.cos(t)*.62*s+.012) for q in(-.015,.015)] for t in T],[[(0,0)]*2]*13)
def buttons_note(): pass
shape('wcurr'); F=L0; tb('brass',F,[(-1.55,7.68,.22),(1.55,7.68,.22)],.032,8); [bl('brass',F,(s*1.58,7.68,.22),.055,4,8) or tb('brass',F,[(s*1.45,7.68,.0),(s*1.45,7.68,.22)],.020,6) for s in(-1,1)]; [cloth_('repc',F,a,b,3.35,7.64,.22,4,.080,2.8,sc=.75,seed=41+int(a>0),nz=8,flare=.1) for a,b in((-1.50,-.80),(.80,1.50))]
def plain(n,*B):
    shape(n+'~')
    for m,a,b,c,e,d0,d1 in B: bx(m,L0,a,b,c,e,d0,d1,skip='bo')
for n_,w_ in(('sofa',6.2),('sofm',5.5),('sofs',3.7)): h_=w_/2; plain(n_,('mahog',-h_,h_,0,1.12,0,2.2),('moq',-h_+.1,h_-.1,1.12,1.58,.2,2.2),('moq',-h_+.1,h_-.1,1.5,3.22,.02,.42),('mahog',-h_,-h_+.08,1.1,2.1,0,2.0),('mahog',h_-.08,h_,1.1,2.1,0,2.0),('mahog',-h_,h_,3.22,3.30,0,.32))
plain('berth',('mahog',-3.05,3.05,1.1,2.4,.03,1.98),('quilt',-1.6,3.0,2.4,2.5,.1,1.9),('linen',-3.0,-1.6,2.4,2.66,.2,1.8),('blank',1.4,2.6,2.5,2.66,.15,1.85),('mahog',-3.1,-3.0,.3,3.5,0,2.0),('mahog',3.0,3.1,.3,2.9,0,2.0))
plain('belt',('canvas',-.6,.6,.02,.42,-.40,.40)); plain('sw',('brass',-.14,.14,-.13,.13,0,.05)); plain('dt',('mahog',-1.25,1.25,1.72,2.5,0,1.42),('mirror',-.9,.9,2.7,4.5,.2,.28),*[('mahog',a,a+.1,0,1.72,b,b+.1) for a in(-1.22,1.12) for b in(.06,1.28)])
plain('oilc',('oilk',-.72,.72,-3.6,-.2,.05,.38)); plain('coat1',('navy',-.72,.72,-2.6,-.2,.05,.36),('navy',.70,1.4,-.05,.32,.05,.7)); plain('boots',*[('rubber',s*.2-.15,s*.2+.15,0,1.4,.15,.5) for s in(-1,1)],*[('rubber',s*.2-.13,s*.2+.13,0,.25,.4,1.0) for s in(-1,1)])
main()
# ---------------- small helpers for placing
def door_sw(n,side,w,c): put('sw',side,w,c,4.35)
def at(n,x,y,z=0.,deg=0.): INST.setdefault(n,[]).append((x,y,z,float(deg)))
EIN,WIN_=Li-t_,-Li+t_   # inner walls of the officers' cabins, port and starboard
# ---- first class staterooms
for y in(4.52,6.10): put('wdn','W',-XO,y)
put('sofa','W',-XO,12.15); put('uber','W',-XO,12.15); put('dt','S',YA,-16.95); put('berth','E',-12.98,6.95); put('fl','N',15.37,-17.35); put('ht','N',15.37,-14.2)
put('berth','W',-XO,18.85); put('wd','W',-XO,23.62); put('fl','S',15.63,-17.35); put('ht','E',-16.08,23.3)
put('berth','W',-XO,37.25); put('fl','N',39.17,-18.0); put('wd','N',39.17,-14.25); put('ht','S',34.03,-18.7)
put('wd','W',WIN_,4.75); put('dt','S',YA,17.65); put('berth','E',XO,7.05); put('fl','N',12.37,17.2); put('ht','W',WIN_,10.95)
put('wd','W',WIN_,13.65); put('dt','S',12.63,17.95); put('berth','E',XO,15.80); put('fl','N',20.02,17.35); put('ht','W',WIN_,19.25)
put('ht','W',WIN_,21.3); put('fl','S',20.28,17.3); put('wd','W',WIN_,26.82); put('dt','N',27.82,17.55); put('berth','E',XO,24.65)
# ---- officers
put('wdn','W',-XO,41.52); put('sofs','W',-XO,44.12); put('bur','S',39.43,-17.95); put('fl','N',45.97,-18.55); put('ht','S',39.43,-15.95); put('bed','E',EIN,42.90)
put('sofm','W',-XO,52.03); put('wdn','W',-XO,56.80); put('fl','S',49.23,-18.45); put('bur','N',57.62,-16.75); put('ht','E',EIN,50.2); put('bed','E',EIN,54.52)
put('wd','W',-XO,58.90); put('sofa','W',-XO,63.95); put('flc','S',57.88,-16.7); put('bur','N',67.07,-16.75); put('ht','N',67.07,-18.8); put('bed','E',EIN,63.95)
put('wd','W',-XO,68.35); put('sofa','W',-XO,73.15); put('flc','S',67.33,-16.7); put('bur','N',76.27,-16.75); put('ht','N',76.27,-18.8); put('bed','E',EIN,73.15); at('stool',-16.75,73.15)
put('sofa','W',-XO,79.68); put('fl','S',76.53,-18.3); put('ht','S',76.53,-16.35); put('desk','N',87.12,-20.35); at('chair',-20.35,84.55,0,5); put('wd','N',87.12,-14.25); put('bed','E',EIN,82.10)
put('sofa','W',-XO,90.55); put('fl','S',87.38,-18.3); put('ht','S',87.38,-16.57); put('desk','N',YF,-20.35); at('chair',-20.35,96.30,0,-6); [put('wdn','E',EIN,y) for y in(96.56,98.12)]; put('bed','E',EIN,92.70)
put('bed','W',WIN_,56.70); put('ht','S',52.23,15.35) if 0 else put('ht','S',52.23,15.55); put('fl','N',59.77,17.65); put('sofm','E',XO,55.02); put('wd','E',XO,58.78)
for n_,side,w,c in(('coat1','S',39.43,-14.25),('coat1','N',57.62,-19.35),('coat1','S',57.88,-19.0),('coat2','S',67.33,-19.0),('coat3','N',87.12,-16.9),('coat4','N',YF,-16.9),('coat1','N',59.77,15.98)): put(n_,side,w,c,6.05)
[at('rug',x,y,0,90) for x,y in((-17.2,54.2),(-17.2,63.4),(-17.0,71.9),(-17.2,81.8),(-17.2,92.6),(17.3,55.6),(-17.0,43.2),(5.2,92.0 if 0 else 91.9))]; at('rug',6.5,22.4,0,90)
[at('belt',x,y,6.75,d) for x,y,d in((-21.5,4.6,90),(-21.5,6.1,80),(-21.4,23.6,85),(-14.3,38.2,4),(14.3,4.7,92),(14.3,13.7,88),(14.3,26.8,90),(-21.5,41.5,90),(-21.5,56.8,94),(-21.4,58.9,88),(-21.4,68.4,90),(-14.2,86.2,3),(-14.1,96.6,90),(21.4,58.8,90),(9.2,26.0,90),(9.1,27.2,86),(5.1,32.0,90),(5.1,33.9,95),(3.9,94.4,2))]
for sd,c in WN:
    if (sd,c) in(('E',80.8),('E',87.1)): put('wcurr','E',XO,c)
    elif sd=='W' and c in(26.4,32.4) or sd=='E' and c in(32.1,62.85): continue   # bath, water closet, pantry, captain's lavatory: blinds instead
    else: put('wcur',sd,{'W':-XO,'E':XO,'N':YF}[sd],c)
def blind(sd,c,z0=6.1): F=fr(sd,{'W':-XO,'E':XO}[sd],c,0.); rect('blindm',F,-.80,.80,z0,7.66,-.20); [bx('trim',F,-.82,.82,z,z+.045,-.215,-.185,skip='') for z in(z0,)]; tb('trim',F,[(-.84,7.65,-.20),(.84,7.65,-.20)],.06,8); tb('silkw',F,[(0,z0,-.19),(0,z0-.35,-.18)],.008,4); bl('mahd',F,(0,z0-.40,-.18),(.03,.03,.05),4,7)
mat('blindm',(.80,.74,.60),.9,two=True); [blind(s_,c) for s_,c in(('W',26.4),('W',32.4),('E',32.1),('E',62.85))]
# berth lights over the pillows, switches by the doors
for side,w,c,z in(('E',-12.98,9.2,4.55),('W',-XO+0,16.7,4.55),('W',-XO,34.9 if 0 else 38.9,4.55),('E',XO,10.05,4.55),('E',XO,18.2,4.55),('E',XO,26.9,4.55),('E',EIN,45.1,4.35),('E',EIN,56.7,4.35),('E',EIN,66.1,4.35),('E',EIN,75.3,4.35),('E',EIN,84.3,4.35),('E',EIN,94.9,4.35),('W',WIN_,54.6,4.35),('N',YF,-18.2,5.3),('N',87.12,-18.3,5.3),('E',9.92,91.8,5.0)): put('blamp',side,w,c,z)
for side,w,c in(('E',-12.98,12.65),('E',-16.08,21.75),('E',-16.08,27.75),('S',34.03,-15.75),('N',45.97,-17.42),('S',49.23,-17.32),('E',EIN,58.2),('E',EIN,69.85 if 0 else 67.45),('E',EIN,76.60),('E',EIN,89.75 if 0 else 87.40),('W',WIN_,9.4),('W',WIN_,15.85),('W',WIN_,24.95),('W',WIN_,30.7),('W',WIN_,48.6),('S',52.23,18.9),('W',WIN_,63.7),('W',10.18,80.4),('S',YA,-8.0) if 0 else ('N',27.82,-.15),('W',3.63,24.7),('E',9.92,32.7),('S',93.43,13.5),('N',95.37,-3.9),('N',95.37,7.6)): door_sw('sw',side,w,c)
# curtains in doorways left on the hook
for n_ in('Y','six','third','first','chief','U','smoke','fourth','mbed'):
    q=[k for k in DR if k['n']==n_][0]; c0=(q['p'][0]+q['p'][1])/2; m_=(q['a']+q['b'])/2; hs=(-1 if q['hinge']=='a' else 1); at('dcur',*((c0,m_) if q['ax']=='x' else (m_,c0)),0,(0 if hs<0 else 180) if q['ax']=='y' else (90 if hs<0 else -90))
at('port',14.45,76.3,0,0)
# ---- first class bath and water closet
at('bath',-20.25-1.06 if 0 else -21.36,27.75,0,-90); put('wcp','W',-XO,32.2); put('ht','E',-16.08,29.3 if 0 else 28.75); at('chair',-17.3,25.9 if 0 else 29.0,0,150)
def towelrail(F,u,z,w=.85,m='nickel',sd=3): tb(m,F,[(u-w,z,.0),(u-w,z,.22),(u+w,z,.22),(u+w,z,.0)],.030,7); cloth_('towelm',F,u-w+.12,u+w*.35,z-1.75,z+.03,.245,2,.030,1.0,nz=6,seed=sd,flare=.4); cloth_('towelm',F,u-w+.12,u+w*.35,z-1.25,z+.03,.185,2,.022,1.0,nz=4,seed=sd,flare=.2)
towelrail(fr('N',30.2),-17.6,4.3); corkmat(-19.05,-17.75,26.2,28.9)
# ---- captain's lavatory: tub at the ship's side, taps at the after end, basin on the forward wall, plated rail below it (wreck)
at('bathc',XO-.03,63.25,0,90); put('wcp','S',60.03,17.8); put('basin','N',67.07,17.9); put('ht','N',67.07,20.3); towelrail(fr('N',67.07),20.35,2.25,.75)
Cc=fr('S',60.03); u0=-(XO-.03-1.06)
for i,(z,h) in enumerate(((2.95,'HOT'),(2.68,'COLD'),(2.41,'HOT'),(2.14,'COLD'))): tb('nickel',Cc,[(u0+.62-.10*i,z+.12-.03*i,.0),(u0+.60-.10*i,z+.10-.02*i,.16),(u0+.34,z+.02,.24),(u0+.05,z,.26)],.045,9,4); g=lambda a,b,c,z=z:Cc(u0+a,z+b,.30+c); turn('nickel',g,0,0,[(.085,-.06),(.085,.03),(.05,.05),(.03,.07),(.03,.16)],10); [tb('nickel',g,[(-.15*c,-.15*q,.17),(.15*c,.15*q,.17)],.020,6) for c,q in((.8,.6),(-.6,.8))]; turn('china',g,0,0,[(.05,.165),(.045,.19),(0,.20)],10)
tb('nickel',Cc,[(u0,1.95,.26),(u0,2.3,.26),(u0,3.10,.26),(u0,3.30,.28)],.060,10); tb('nickel',Cc,[(u0,3.28,.27),(u0+.05,3.75,.30),(u0+.34,4.10,.36),(u0+.60,4.05,.46),(u0+.70,3.86,.56)],.040,8,5); tb('nickel',Cc,[(u0,2.08,.26),(u0,2.10,.48),(u0,1.98,.60)],.060,9,3); up('nickel',Cc,u0+.70,.57,3.70,[(.15,.0),(.13,.05),(.05,.12),(.04,.18)],12)
F=fr('W',WIN_); bx('steel',F,64.0,66.6,.25,6.7,0,1.2,'v'); bx('trim',F,63.95,66.65,6.7,6.8,0,1.28); [fl('trim',F,a,b,c,e,1.2) for a,b in((64.12,65.24),(65.36,66.48)) for c,e in((.45,2.9),(3.1,6.5))]; [turn('nickel',F,y,3.0,[(.045,1.2),(.045,1.24),(.06,1.28),(0,1.31)],8) for y in(65.14,65.46)]; corkmat(18.6,20.1,61.9,64.6); at('chair',16.0,62.0 if 0 else 60.95,0,-20) if 0 else None
# ---- captain's bedroom
at('bedo',XO,70.45,0,90); put('desko','S',67.33,18.15); at('chair',18.1,70.0,0,175); put('ht','W',WIN_,71.95); put('coat5','N',76.17,18.6,6.05)
# ---- captain's sitting room
F=fr('W',10.18); yb=84.45
def glazed(a,b,D,z0=3.05,z1=6.75): 
    bx('oakt',F,a,b,.0,.30,.0,D-.04,'u'); bx('oakt',F,a,b,.30,2.95,.0,D,'v',skip='bt'); bx('oakt',F,a-.0,b+.0,2.95,3.05,0,D+.05,'u',skip='b'); n=2 if b-a>2 else 1; w=(b-a)/n
    for i in range(n):
        p,q=a+i*w,a+(i+1)*w; fl('oakm',F,p+.14,q-.14,.48,2.78,D,.09,.03); turn('brass',F,(q-.09) if i==0 else p+.09,2.0,[(.04,D),(.04,D+.03),(.05,D+.06),(0,D+.08)],8); frame('oakt',F,p+.03,q-.03,z0+.05,z1,[(0,D-.09),(0,D-.02),(.14,D-.02),(.16,D-.05)]); rect('pane',F,p+.15,q-.15,z0+.17,z1-.12,D-.06); [tb('oakm',F,[(x,z0+.16,D-.05),(x,z1-.12,D-.05)],.018,5) for x in((p+q)/2,)]; [tb('oakm',F,[(p+.15,z,D-.05),(q-.15,z,D-.05)],.018,5) for z in(4.25,5.45)]; turn('brass',F,(q-.10) if i==0 else p+.10,4.6,[(.035,D-.02),(.035,D+.0),(.045,D+.03),(0,D+.05)],8)
    [bx('oakt',F,x-.04,x+.04,3.05,z1+.05,.0,D-.09,'v',skip='') for x in(a+.04,b-.04)]; bx('oakt',F,a,b,z1,z1+.22,.0,D-.02,'u',skip='b'); rect('oakt',F,a,b,3.05,z1,.02)
    for k,z in enumerate((3.05,4.23,5.41)):
        if k: bx('oakt',F,a+.08,b-.08,z-.05,z,.02,D-.14,'u',skip='b')
        x=a+.12
        while x<b-.5: l=min(1.15,b-.12-x); h=.78+.14*((k*3+int(x*7))%3)/2; bx('books',F,x,x+l,z,z+h,.06,D-.36,skip='b'); x+=l+(.0 if (k+int(x*3))%4 else .22)
glazed(81.2,83.0,1.40); glazed(83.0,85.9,1.80); glazed(85.9,87.7,1.40); [bx('oakm',F,a-.05,b+.05,z,z+.09,0,d,'u',skip='b') for a,b,d in((81.2,83.0,1.46),(85.9,87.7,1.46),(83.0,85.9,1.88)) for z in(6.97,)]; [bx('oakm',F,a-.10,b+.10,7.06,7.14,0,d+.07,'u',skip='b') for a,b,d in((81.2,83.0,1.46),(85.9,87.7,1.46),(83.0,85.9,1.88))]
at('tub',11.65,79.65,0,-80); at('tub',11.65,89.35,0,-100); put('ht','S',76.43,17.7); at('wdo',XO,78.10,0,90); at('wdp',XO,91.45,0,90); at('sofr',XO,84.80,0,90); put('desko','N',93.17,15.95); at('chair',16.0,90.55,0,6); at('chair',16.05,84.8,0,-90)
box('oakt',17.45,19.15,82.95,86.65,2.38,2.48,grain='y'); box('oakt',17.6,19.0,83.1,86.5,2.12,2.38,skip='',grain='y'); [lathe('oakm',[(.055,0),(.075,.05),(.05,.18),(.085,.40),(.05,.62),(.10,1.05),(.06,1.6),(.10,1.75),(.10,2.2)],(x,y,0),12) for x in(17.72,18.88) for y in(83.2,86.4)]; box('oakm',18.25,18.35,83.2,86.4,.40,.52); [box('oakm',17.7,18.9,y-.05,y+.05,.38,.50) for y in(83.2,86.4)]
bx('mahog',fr('W',18.0,84.0,2.48),-.38,.38,0,.28,.0,.52,'u',skip=''); lathe('china',[(0,0),(.20,0),(.26,.08),(.24,.08),(.18,.03),(0,.03)],(18.2,85.2,2.48),18); quad('paper',[(17.75,85.6,2.484),(18.75,85.55,2.484),(18.78,86.3,2.484),(17.78,86.35,2.484)],R(*cel('news')))
clock(fr('S',76.43),-14.45 if 0 else -20.0,6.55,10,10,.36,'clock','oakm'); Fw=fr('N',93.17); turn('brass',Fw,18.35,5.6,[(.42,0),(.42,.08),(.36,.16),(.33,.15)],24); disc('dial',Fw,18.35,5.6,.34,.14,'baro',24)
frame('oakm',Fw,14.95,16.95,4.55,5.95,[(0,0),(0,.12),(.07,.14),(.12,.095)]); pic('paper',Fw,'sea',15.07,16.83,4.67,5.83,.09)
# ---- navigating room
put('ctab','N',YF,16.9); put('wdn','N',YF,13.25); put('sofm','E',XO,96.17); at('stool',16.6,95.6 if 0 else 95.75)
# ---- officers' smoke room
put('wdw','W',WIN_,37.9); at('easy',14.45,41.2,0,-90); at('easy',14.45,44.15,0,-78); at('sofl',XO,45.55,0,90); put('ht','S',34.03,20.15)
def table(x,y,w,deg): 
    c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg)); f=lambda u,v,d:(x+u*c-d*s,y+u*s+d*c,v); bx('mahog',f,-w,w,2.36,2.46,-w,w,'u',skip=''); bx('mahd',f,-w+.12,w-.12,2.08,2.36,-w+.12,w-.12,skip='t'); rect('green',lambda u,v,d:f(u,2.463,v),-w+.12,w-.12,-w+.12,w-.12); lathe('mahd',[(.62,0),(.62,.06),(.30,.14),(.13,.30),(.10,.8),(.17,1.2),(.11,1.5),(.10,1.9),(.30,2.08)],(x,y,0),14); return f
f=table(20.05,37.4,.88,45); [at('chair',x,y,0,math.degrees(math.atan2(y-37.4,x-20.05))+90) for x,y in((18.45,35.85),(18.45,38.95),(21.55,35.95),(21.55,38.90))]; g=table(18.2,46.0,.88,0); [at('chair',18.1,y,0,d) for y,d in((43.95,2),(48.0,180))]
for i,(u,v,a) in enumerate(((-.35,-.2,.2),(-.05,.10,.5),(.30,-.15,-.3),(.1,.45,1.2),(-.45,.40,.8),(.48,.32,2.),(-.12,-.52,.1))): c,s=math.cos(a),math.sin(a); q=[f(u+x_*c-y_*s,2.475,v+x_*s+y_*c) for x_,y_ in((-.16,-.08),(.16,-.08),(.16,.08),(-.16,.08))]; quad('white',q,[(0,0)]*4); quad('white',[(p[0],p[1],p[2]-.012) for p in q],[(0,0)]*4)
lathe('china',[(0,0),(.16,0),(.22,.07),(.20,.07),(.15,.03),(0,.03)],(18.35,46.4,2.464),16); quad('paper',[(17.55,45.35,2.468),(18.35,45.42,2.468),(18.30,46.05,2.468),(17.50,45.98,2.468)],R(*cel('news'))); clock(fr('N',48.97),17.9,6.65,10,10,.36); FS=fr('S',34.03); frame('mahd',FS,-18.6,-16.8,4.4,5.65,[(0,0),(0,.11),(.05,.12),(.09,.085)]); pic('paper',FS,'sea',-18.51,-16.89,4.49,5.56,.08)
# ---- pantry
F=fr('S',28.08); a,b=-19.9,-15.35; bx('mahd',F,a+.05,b-.05,0,.28,0,1.15); bx('trim',F,a,b,.28,2.80,0,1.25,'u',skip='bt'); [bx('lead',F,p,q,2.80,2.90,d0,d1,'u',skip='b') for p,q,d0,d1 in((a-.03,-17.2,0,1.36),(-15.7,b+.03,0,1.36),(-17.2,-15.7,0,.25),(-17.2,-15.7,1.15,1.36))]; m=4; w=(b-a)/m; [(fl('trim',F,a+i*w+.10,a+(i+1)*w-.10,.45,2.60,1.25,.07,.02),turn('brass',F,a+i*w+(w-.16 if i%2==0 else .16),1.9,[(.035,1.25),(.035,1.28),(.05,1.31),(0,1.33)],7)) for i in range(m)]
frame('lead',lambda u,v,d:F(u,2.902+d,v),-17.2,-15.7,.25,1.15,[(-.05,.0),(-.05,.012),(0,.012),(0,-.55)]); rect('lead',lambda u,v,d:F(u,2.36,v),-17.2,-15.7,.25,1.15); [ (up('nickel',F,x,.14,2.90,[(.05,0),(.05,.03),(.03,.05),(.03,.48)],8),tb('nickel',F,[(x,3.34,.14),(x,3.46,.30),(x,3.30,.48)],.034,7,3)) for x in(-16.7,-16.2)]
lathe('silver',[(0,0),(.36,0),(.38,.04),(.30,.10),(.34,.35),(.40,.8),(.34,1.12),(.20,1.22),(.06,1.26),(.06,1.34),(0,1.36)],(18.9,28.70,2.90),20); tube('silver',[(18.9,29.08,3.05),(18.9,29.25,3.05),(18.9,29.27,2.98)],.03,6)
for z in(4.55,5.55,6.45): bx('trim',F,a,b,z,z+.06,0,.72,'u'); 
def plates(x,z,k,r=.36): lathe('china',[(.0,.0)]+[q for i in range(k) for q in((r*.55,i*.035),(r,i*.035+.05),(r,i*.035+.06))]+[(r*.5,(k-1)*.035+.03),(0,(k-1)*.035+.03)],(x,28.46,z),16)
[plates(x,z,k,r) for x,z,k,r in((15.8,4.61,9,.33),(16.6,4.61,7,.33),(17.35,4.61,6,.26),(19.3,4.61,8,.33),(15.8,5.61,6,.28),(16.5,5.61,5,.28))]
for i in range(7): x=17.35+i*.34; lathe('china',[(0,0),(.09,0),(.10,.02),(.13,.20),(.12,.20),(.08,.03),(0,.03)],(x,28.42,5.61),10); tube('china',[(x+.12,28.42,5.76),(x+.19,28.42,5.72),(x+.11,28.42,5.66)],.012,4)
for x in(15.9,16.6,17.3): lathe('silver',[(0,0),(.17,0),(.21,.10),(.20,.25),(.12,.36),(.04,.40),(0,.42)],(x,28.44,6.51),12)
F=fr('S',28.08); a,b=-22.0,-20.35; bx('steel',F,a,b,0,8.4,0,.95,'v'); bx('trim',F,a+.15,b-.15,2.55,2.65,.95,1.10,'u'); [slab('trim',F,x-.05,x+.05,2.6,5.4,.95,1.05) for x in(a+.17,b-.17)]; bx('mahog',F,a+.22,b-.22,2.66,4.55,.95,.99,'v'); fl('mahd',F,a+.32,b-.32,2.8,4.4,.99); turn('brass',F,(a+b)/2,2.95,[(.05,.99),(.05,1.03),(.08,1.06),(0,1.10)],10); rect('dark',F,a+.22,b-.22,4.55,5.35,.953)   # the electric service lift from the galley decks below
F=fr('N',33.77); bx('mahog',F,17.2,21.6,2.85,2.95,0,1.10,'u'); [bx('mahd',F,x-.05,x+.05,0,2.85,.95,1.05,skip='') for x in(17.3,21.5)]; [bx('trim',F,17.2,21.6,z,z+.06,0,.65,'u') for z in(4.7,5.7)]; [bx('mahd',F,17.3+i*.62,17.36+i*.62,4.76,5.3,.05,.60,'v') for i in range(8)]; quad('linen',[(17.8,33.0,2.955),(19.2,33.0,2.955),(19.2,33.65,2.955),(17.8,33.65,2.955)],R(0,.7,0,.3)); lathe('silver',[(0,0),(.62,0),(.66,.05),(.64,.05),(.58,.02),(0,.02)],(20.4,33.2,2.955),24)
# ---- officers' lavatories, bath, oilskins
put('wcp','S',31.08,-8.7); put('basin','S',31.08,-6.05); at('bath',4.1-.02,34.10,0,90); at('chair',-1.35,31.9,0,-30); towelrail(fr('N',37.02),0.,4.3,.8); corkmat(.35,1.55,33.0,35.6)
F=fr('S',31.08); a,b=-4.75,-2.55; bx('tilew',F,a,b,.45,4.2,.0,.10,'v'); [bx('tilew',F,x-.09,x+.09,.12,4.35,.0,1.35,'v') for x in(a,b)]; bx('tilew',F,a-.09,b+.09,4.2,4.4,0,.30); grid('porc',[[F(x,z,d) for z,d in((.18,1.0),(.20,.55),(.45,.28),(1.0,.18),(2.4,.12),(4.0,.11))] for x in np.linspace(a+.09,b-.09,7)],[[(i*.1,j*.1) for j in range(6)] for i in range(7)]); [bx('iron',F,a-.05,b+.05,.0,.12,1.0+i*.17,1.10+i*.17,skip='bo') for i in range(6)]; bx('iron',F,a-.05,b+.05,0,.06,.9,2.05,skip='bo'); bx('mahog',F,a+.3,b-.3,6.2,6.9,.02,.55,'u',skip=''); tb('nickel',F,[(-3.65,6.2,.25),(-3.65,4.5,.18),(-3.65,4.2,.16)],.035,7)
F=fr('S',37.18); [at('oilc',x,37.18,6.05,0) for x in(-1.35,.35,2.05,3.45)]; bx('mahog',F,-4.0,2.2,6.0,6.24,0,.06,'u'); [at('oilc',4.1,y,6.05,90) for y in(39.4,40.9)]; bx('mahog',fr('E',4.1),-41.5,-38.6,6.0,6.24,0,.06,'u'); [at('boots',x,37.35,0,0) for x in(-1.4,.3,2.0)]; [at('boots',3.95,y,0,90) for y in(39.4,40.8)]; box('mahog',-1.6,1.4,40.45,41.5,1.40,1.50,grain='x'); [box('mahd',x-.05,x+.05,40.55,41.4,0,1.40,skip='') for x in(-1.4,1.2)]
# ---- stewards
[put('wdn','W',4.3,y) for y in(31.98,33.60)]; put('bunk','W',4.3,38.45); put('fl','E',9.92,37.9); put('sofs','N',41.57,8.05); put('ht','N',41.57,5.5) if 0 else None
# ---- chart room: chart table, locker, the two Magneta master clocks in their case
put('ctab','S',88.73,-2.78); put('wdw','S',88.73,-8.2); at('stool',-2.9,91.7); F=fr('N',95.37); bx('mahog',F,-9.85,-6.75,0,.35,0,1.3); bx('mahog',F,-9.80,-6.80,.35,2.75,0,1.35,'u',skip='bt'); [fl('mahd',F,x-.66,x+.66,.55,2.55,1.35) for x in(-9.0,-7.6)]; [turn('brass',F,x,1.6,[(.04,1.35),(.04,1.38),(.05,1.42),(0,1.44)],8) for x in(-8.40,-8.20)]; bx('mahd',F,-9.86,-6.74,2.75,2.86,0,1.42,'u',skip='b')
def master(u): bx('mahog',F,u-.62,u+.62,3.0,3.18,0,.78,'u'); bx('mahog',F,u-.55,u+.55,3.18,6.10,0,.08,'v'); [bx('mahog',F,x-.05,x+.05,3.18,6.10,.08,.62,'v',skip='b') for x in(u-.50,u+.50)]; frame('mahog',F,u-.55,u+.55,3.18,6.10,[(0,.60),(0,.68),(.09,.68),(.11,.63)]); rect('pane',F,u-.45,u+.45,3.28,6.0,.64); bx('mahd',F,u-.66,u+.66,6.10,6.20,0,.80,'u',skip='b'); board_('mahog',F,[(u-.55,6.20),(u+.55,6.20),(u+.30,6.42),(u,6.52),(u-.30,6.42)],0,.66); clock(lambda a,b,c:F(a,b,c+.12),u,5.38,10,10,.30,'clock2','brass'); tb('steelb',F,[(u,4.95,.30),(u,3.95,.32)],.012,5); turn('brass',F,u,3.86,[(0,.26),(.17,.28),(.20,.32),(.17,.36),(0,.38)],18); [tb('steelb',F,[(u+s*.26,4.98,.34),(u+s*.26,4.55,.34)],.014,5) or tb('brass',F,[(u+s*.26,4.55,.34),(u+s*.26,3.95,.34)],.07,10) for s in(-1,1)]
master(-9.02); master(-7.60)
F=fr('E',.52); [bx('mahog',F,-94.9,-91.4,z,z+.07,0,.95,'u') for z in(3.6,4.75,5.9)]; [bx('mahog',F,y-.04,y+.04,3.3,6.4,0,.95,'v',skip='') for y in(-94.9,-91.4)]
for z in(3.67,4.82):
    y=-94.8
    while y<-91.9: l=min(1.1,-91.45-y); bx('books',F,y,y+l,z,z+.92+.1*math.sin(y*9),.08,.80,skip='b'); y+=l
for i in range(9): tb('white',F,[(-94.6+i*.36,6.03+.0*i,.0),(-94.6+i*.36,6.03,.94)],.062,8)   # rolled charts
frame('mahd',fr('W',-9.92),91.5,92.22,4.75,5.62,[(0,0),(0,.03),(.03,.03),(.03,.01)]); pic('paper',fr('W',-9.92),'cal',91.53,92.19,4.78,5.59,.02)
# ---- pilot's room
put('sofm','W',.68,92.60); put('bur','S',88.73,4.05); put('fl','S',88.73,6.42); put('bed','E',9.92,91.80); put('wd','N',95.37,3.90)
# ---- handrails in the long corridors, on the casing side
for F_,y0,y1 in((fr('E',pc1),42.2,94.9),(fr('W',sc0),42.2,75.6)):
    s=-1 if F_ is not None and F_(0,0,1)[0]<F_(0,0,0)[0] else 1; a,b=(y0,y1) if s>0 else (-y1,-y0); tb('mahog',F_,[(u,3.05,.24) for u in np.linspace(a,b,int((b-a)/6)+2)],.062,8); [turn('brass',F_,u,3.0,[(.07,0),(.07,.02),(.025,.04),(.025,.20)],8) for u in np.arange(a+.4,b,4.4)]
# ================ doorways out, floor taken up, bodies
AB={q['n']:(q['a'],q['b']) for q in DR}; portal(WY(3.3,1),*AB['aftP'],6.6,'stairs2'); portal(WY(3.3,1),*AB['aftS'],6.6,'stairs2')
portal(WX(-XO-.4,1),*AB['deckP'],_deckdoor.HEAD,'boatdeck'); portal(WX(XO+.4,-1),*AB['deckS'],_deckdoor.HEAD,'boatdeck',0.,'open')
portal(WX(pc1+.4,-1),95.6,YF,HC,'boatdeck',kind='open'); portal(WX(sc0-.26,1),*AB['navw'],DH,'boatdeck'); portal(WY(95.63,-1),*AB['chart'],DH,'boatdeck'); portal(WY(95.63,-1),*AB['pilot'],DH,'boatdeck')
claim('BOAT',[(-XO,YA),(XO,YA),(XO,YF),(sc0-.13,YF),(sc0-.13,95.5),(pc1+.13,95.5),(pc1+.13,YF),(-XO,YF)])
for q in DR:   # floor in every doorway
    p0,p1=q['p']; p0,p1=(p0,p1) if q['k'] not in('stairs','deck','wheel') else (p0,p1); f=(lambda u,v:(v,u,.004)) if q['ax']=='x' else (lambda u,v:(u,v,.004)); quad('oakm' if q['k']=='stairs' else 'mahd',[f(q['a'],p0),f(q['b'],p0),f(q['b'],p1),f(q['a'],p1)],[(0,0),(.4,0),(.4,.1),(0,.1)]) if q['n']!='silent' else None
mat('stuw',(.74,.72,.66),.6,web=dict(noexport=1)); mat('stuf',(.34,.31,.25),.6,web=dict(noexport=1)); a,b,c,e=-8.7,8.7,50.4,80.6
rect('stuf',FL(0.),a,b,c,e); rect('stuw',lambda u,v,d:(u,v,HC),a,b,c,e); [rect('stuw',F_,p,q,0,HC) for F_,p,q in((WX(a,1),c,e),(WX(b,-1),c,e),(WY(c,1),a,b),(WY(e,-1),a,b),(WX(-.06,-1),54.,77.),(WX(.06,1),54.,77.),(WY(54.,-1),-.06,.06),(WY(77.,1),-.06,.06))]
[lamp(x,y,7.5,95,(1,.86,.70),.5) for x in(-4.4,4.4) for y in(54.5,61.5,68.5,76.)]
def first(n,p):
    if len(INST.get(n,[]))>1:
        INST[n].insert(0,p)
        for q in DOORS:
            if q['s']==n: q['i']+=1
RUN=[('W',a,51.0,80.0,1,('bed','berth','sofa','wd','desk','fl')),('E',b,51.0,80.0,1,('sofm','sofs','ctab','bath','bur','wdn')),('E',-.06,54.4,76.8,1,('desko','dt','wdw','wcp','basin','ht','sw','blamp','flc')),('W',.06,54.4,76.8,1,('wcurr','boots','belt','oilc','coat1'))]
WD=dict(bed=6.3,berth=6.3,sofa=6.3,wd=2.1,desk=3.7,fl=2.3,flc=2.3,oilc=2.2,sofm=5.6,sofs=3.8,ctab=5.8,bath=6.,bur=2.7,wdn=1.6,coat1=3.4,desko=3.7,dt=2.6,wdw=3.3,wcp=2.2,basin=2.3,ht=1.2,sw=1.,blamp=.8,wcurr=3.4,boots=1.,belt=1.6)
for side,w_,y,ye,_,L_ in RUN:
    for n_ in L_: put('tmp_',side,w_,y+WD[n_]/2,{'sw':4.35,'blamp':4.4,'oilc':6.05,'coat1':6.05,'belt':.0}.get(n_,0.)); first(n_,INST.pop('tmp_')[0]); y+=WD[n_]+.35
    assert y<80.5,(side,w_,y)
first('door',(4.4,71.5,.03,20.)); first('chair',(4.4,58.5,0.,0.)); first('tub',(4.4,64.5,0.,0.)); first('easy',(-4.4,65.5,0.,0.)); first('stool',(-4.4,58.5,0.,0.)); first('rug',(-4.4,72.,0.,90.)); first('dcur',(4.4,75.5,0.,0.))
SB=dict(bed=[(-3.1,3.1,0,2.05,0,3.0)],bedo=[(-3.1,3.1,0,2.05,0,3.0)],berth=[(-3.1,3.1,0,2.05,0,3.0)],bunk=[(-3.1,3.1,0,2.1,0,7.0)],sofa=[(-3.1,3.1,0,2.25,0,2.1),(-3.1,3.1,0,.5,2.1,3.3)],sofm=[(-2.75,2.75,0,2.25,0,2.1),(-2.75,2.75,0,.5,2.1,3.3)],sofs=[(-1.85,1.85,0,2.25,0,2.1),(-1.85,1.85,0,.5,2.1,3.3)],sofr=[(-3.4,3.4,0,2.25,0,2.1),(-3.4,3.4,0,.5,2.1,3.5)],sofl=[(-3.4,3.4,0,2.25,0,2.1),(-3.4,3.4,0,.5,2.1,3.3)],wd=[(-1.,1.,0,1.95,0,6.8)],wdn=[(-.78,.78,0,1.75,0,6.8)],wdw=[(-1.6,1.6,0,1.62,0,6.8)],wdo=[(-1.65,1.65,0,1.9,0,7.2)],wdp=[(-1.65,1.65,0,1.9,0,7.2)],fl=[(-1.1,1.1,0,1.0,0,5.5),(-1.0,1.0,1.0,1.66,2.2,2.6)],flc=[(-1.1,1.1,0,.90,0,5.5)],ht=[(-.58,.58,0,.5,0,1.65)],dt=[(-1.25,1.25,0,1.42,0,4.5)],bur=[(-1.27,1.27,0,1.6,0,3.6),(-1.15,1.15,1.6,2.55,2.2,2.6)],burs=[(-1.27,1.27,0,1.6,0,3.6)],desk=[(-1.8,1.8,0,1.75,0,3.1)],desko=[(-1.8,1.8,0,1.75,0,3.1)],chair=[(-.62,.62,-.72,.62,0,2.8)],stool=[(-.45,.45,-.45,.45,0,1.6)],tub=[(-1.05,1.05,-1.05,.85,0,2.6)],easy=[(-1.05,1.05,-1.05,.85,0,2.6)],bath=[(-2.9,2.9,0,2.15,0,2.0)],bathc=[(-2.9,2.9,0,2.15,0,2.0)],wcp=[(-.6,.6,0,1.6,0,1.45)],basin=[(-1.1,1.1,0,1.6,2.1,3.2)],ctab=[(-2.85,2.85,0,2.0,0,3.2)],boots=[(-.4,.4,.1,1.1,0,1.4)])
for n_,b_ in SB.items():
    if INST.get(n_): solid(n_,b_)
VIEWS={'ddr':((13.6,50.6,5.2),(22.5,50.8,3.6),60),'navd':((18.5,94.6,5.2),(10,96.6,3.4),62),'stp':((-11.8,12.,5.2),(-11.7,3.2,3.8),56),'desk':((.35,26.3,5.05),(-.55,18.4,3.95),66),'desk2':((-.9,25.9,5.3),(2.2,18.6,3.4),70),'mport':((2.6,20.6,5.2),(-4.1,23.4,4.2),70),'mfwd':((-3.2,19.9,5.4),(2.4,27.6,3.6),76),'silent':((-7.6,26.8,5.4),(-6.6,19.6,2.6),80),'silent2':((-8.3,24.6,5.3),(-11.5,19.0,3.0),82),'mbed':((4.4,27.2,5.3),(8.4,19.4,3.4),78),'plan':((0,51.2,118),(0,51.21,0),48),'planM':((-1.6,24.5,34),(-1.6,24.51,0),46),'pcor':((-11.5,31.5,5.2),(-11.6,70,4.6),74),'chief':((-15.3,88.6,5.4),(-19.4,97.5,3.0),86),'first':((-15.3,78.0,5.4),(-19.6,86.0,2.9),86),'csit':((12.0,77.3,5.4),(19.0,90.5,3.0),84),'csit2':((18.2,92.0 if 0 else 89.6,5.5),(12.0,79.5,3.2),84),'cbath':((14.6,61.3,5.5),(21.2,64.2,1.9),84),'cbed':((14.2,75.4,5.4),(20.6,69.2,2.6),84),'smoke':((16.9,48.4,5.5),(18.4,37.0,2.4),84),'smoke2':((16.6,34.7,5.5),(18.6,46.5,2.5),86),'pantry':((14.2,33.0,5.4),(19.6,28.6,3.2),84),'lavs':((-6.6,40.6,5.4),(-4.6,31.6,2.9),80),'oil':((-1.4,38.2,5.4),(2.6,40.6,3.0),86),'fpass':((-11.45,5.0,5.3),(-11.45,30,4.4),74),'aside':((13.9 if 0 else -13.9,62.9,5.4),(-20.5,60.5,3.0),88),'chart':((-.6,94.6,5.4),(-7.4,90.0,3.0),86),'clocks':((-3.4,90.6,5.3),(-8.6,95.2,4.4),70),'pilot':((3.4,94.6 if 0 else 91.0,5.4),(9.4,92.6,2.6),84),'nav':((12.2,94.0,5.4),(18.2,98.2,3.2),84),'cbath2':((17.4,66.4,5.5),(20.9,60.4,2.3),76),'bowl':((-18.3,90.6,5.4),(-18.3,87.7,2.6),56),'second':((-14.0,68.5,5.4),(-18.6,72.6,2.6),88),'U':((14.6,19.2,5.4),(19.6,13.4,2.6),86),'stew':((9.2,34.2,5.4),(5.4,39.6,2.8),86),'fourth':((17.4,52.9,5.4),(16.2,58.6,2.6),88),'wall2':((-15.4,71.6,5.4),(-17.4,67.6,2.8),84),'bunk2':((6.9,23.4,4.6),(9.3,20.4,3.2),88),'wash':((-6.6,37.6,5.4),(-3.6,31.4,2.6),80),'W':((14.0,11.6,5.4),(20.6,5.0,2.9),86)}
if not PLAN: VIEWS.pop('plan'); VIEWS.pop('planM')
eyes=[]
for n,r in RM.items():
    x0,x1,y0,y1=r['b']; m=max(1,round((y1-y0)/7)); q=max(1,round((x1-x0)/9)); eyes+=[((x0+(x1-x0)*(i+.5)/q),y0+(y1-y0)*(j+.5)/m,z) for i in range(q) for j in range(m) for z in((5.2,2.2) if (x1-x0)>1 else (5.2,))]
eyes+=[(x,y,4.) for x in(-4.4,4.4) for y in(56.,66.,75.)]
def facing(eyes,rays=2200):
    rnd=np.random.default_rng(1)
    def run(g,E,n,box=None):
        bt,own=kit._bvh(grp=g); V={}
        for e in E:
            D=rnd.normal(size=(n,3)) if box is None else box[0]+(box[1]-box[0])*rnd.random((n,3))-np.array(e); D/=np.linalg.norm(D,axis=1)[:,None]; o=kit.Vector(e)
            for d in D.tolist():
                h=bt.ray_cast(o,kit.Vector(d))
                if h[0] is not None: w=V.setdefault(own[h[2]],[0,0]); w[1]+=1; w[0]+=1 if h[1][0]*d[0]+h[1][1]*d[1]+h[1][2]*d[2]<0 else -1
        N=0; unseen=0
        for k,a in ACC.items():
            if (k[0].startswith('i_') if g is None else k[0]!=g): continue
            P=np.concatenate(a['v']); own_={}
            for i,c in enumerate(a['c']): own_.setdefault(c,[]).append(i)
            for c,I in own_.items():
                if c in KEEP: continue
                w=V.get(c)
                if w and w[1]>=3: bad=w[0]<0
                else:   # never seen: a solid thing faces outwards
                    unseen+=1; q=np.concatenate([P[list(a['f'][i])] for i in I]); m=q.mean(0); vol=0.
                    for i in I: f=P[list(a['f'][i])]-m; vol+=sum(float(np.dot(f[0],np.cross(f[t],f[t+1]))) for t in range(1,len(f)-1))
                    bad=vol<-1e-9
                if bad:
                    N+=1
                    for i in I: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
        return N,unseen
    print('FLIPPED  main',run(None,eyes,7000))
    for g in sorted({k[0] for k in ACC if k[0].startswith('i_')}): kit.orient_piece(g)
import kit; kit.orient=facing
if os.environ.get('FACING'):   # stills that paint every wrongly turned surface magenta
    _mat0=kit._material
    def _mat1(mn,T):
        m=_mat0(mn,T)
        if M[mn]['two'] or mn in('pane','stuw','stuf'): return m
        nt=m.node_tree; o=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'); a=o.inputs[0].links[0].from_socket; g,e,x=(nt.nodes.new(k) for k in('ShaderNodeNewGeometry','ShaderNodeEmission','ShaderNodeMixShader')); e.inputs[0].default_value=(1,0,1,1); e.inputs[1].default_value=1.5; nt.links.new(g.outputs['Backfacing'],x.inputs[0]); nt.links.new(a,x.inputs[1]); nt.links.new(e.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],o.inputs[0]); return m
    kit._material=_mat1
# The neighbours' light: outside every doorway that leads indoors stands a small pale lobby, for the bake only. Without it the sky would shine on the
# wheelhouse and staircase doors and turn them blue. It is not exported. Made when finish() has emptied the scene and asks for its first material.
_mat2=kit._material; _lob=[]
def lobbies():
    import bpy
    L=[(lambda u,v,d:(u,3.3-d,v),*AB['aftP'],6.6,.16),(lambda u,v,d:(u,3.3-d,v),*AB['aftS'],6.6,.16),(lambda u,v,d:(pc1+.4+d,u,v),95.6,YF,HC,.34),(lambda u,v,d:(sc0-.26-d,u,v),*AB['navw'],DH,.34),(lambda u,v,d:(u,95.63+d,v),*AB['chart'],DH,.34),(lambda u,v,d:(u,95.63+d,v),*AB['pilot'],DH,.34)]
    for F,a,b,h,k in L:
        a,b,z0,z1,D=a-.3,b+.3,-.05,h+.3,.95; Q=[(a,z0),(b,z0),(b,z1),(a,z1)]; V=[F(*q,.02) for q in Q]+[F(*q,D) for q in Q]; m=bpy.data.meshes.new('lobby'); m.from_pydata(V,[],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
        t=bpy.data.materials.new('lobby'); t.use_nodes=True; n=t.node_tree; e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.90,.75,1.); e.inputs[1].default_value=k; n.links.new(e.outputs[0],next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]); m.materials.append(t); o=bpy.data.objects.new('lobby',m); bpy.context.scene.collection.objects.link(o)
def _mat3(mn,T):
    if not _lob: _lob.append(1); lobbies()
    return _mat2(mn,T)
kit._material=_mat3
[print('BAD',k,type(k[1])) for k in ACC if not isinstance(k[1],str) or k[1] not in M]
for k in [k for k in ACC if k[0].startswith('i_') and not INST.get(k[0][2:].rstrip('~'))]: del ACC[k]   # shapes not used yet
if __name__=='__main__': finish('officers',eyes,VIEWS,[(14.8,64.3,5),(19.4,84,5),(-.3,24.5,5)],None,sky=((.62,.72,.85),1.),res=4096,exposure=1.0,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-60),fog=['#c3d3e0',.00052]))
