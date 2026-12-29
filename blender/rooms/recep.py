"""First-class reception room, D Deck, with the foot of the forward Grand Staircase. Ship feet: x to starboard, y to the bow, z 0 is D Deck.
Heights, plasterwork, columns, wicker and the staircase from William Rau's photograph of Olympic's room, 1911, solved again with the staircase in its true place; windows, columns and beams from it and from the plate in The Shipbuilder, 1911.
Sofas, tables, chairs and the piano stand where White Star's own plan of Titanic, December 1911, draws them. Textiles: research/MATERIALS-FIRST.md 1.2."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('rooms/_dining.py').read()); SK[0]='mould'   # white down to the carpet (1913 photograph)
YA,YF,XH,CB,YC=-57.5,-3.2,44.7,10.2,-29.6; ZC=10.5; XP,XS=29.5,28.95   # after wall (shared with the saloon), forward edge, ship's side, casing: half width and forward wall. The room is open to the lift lobby from x -XP to XS
LOBBY=os.path.exists(f'{HERE}/../web_next/public/dlobby/room.json')   # is the lift lobby on the page as a space of its own? until then a plain stand-in is drawn at the end of this file. Once it is there this room has to be lit again
UPPER=not os.path.exists(f'{HERE}/../web_next/public/stairs2/room.json')   # until the new staircase (stairs2) is on the page, the hall on C Deck and the flight above it are drawn here too, as they were in the first version of this room. The page hands the visitor over on that flight. With stairs2 this switches itself off and the room has to be lit again
print('C Deck hall:','stand-in drawn here' if UPPER else 'a space of its own'); print('lift lobby:','a space of its own' if LOBBY else 'stand-in drawn here')
mat('carpet',tex='tf_rcarp.jpg',nrm='tf_rcarp_n.png',rough=.96,ns=.8,lm=True,bakecol=(.125,.017,.026),web=dict(k='pile')); mat('rug',tex='tf_rrug.jpg',nrm='tf_rrug_n.png',rough=.95,ns=.7,bakecol=(.10,.045,.045),web=dict(k='pile',cut=1.)); mat('lino',tex='tf_lino.jpg',rough=.30,bakecol=(.115,.085,.115),web=dict(k='glaze')); mat('tapes',tex='tf_rtap.jpg',nrm='tf_rtap_n.png',rough=.95,ns=.7,bakecol=(.17,.13,.075),web=dict(cut=.8,k='linen')); mat('sign',tex='s_sign.jpg',rough=.5);
exec(open('tex_fix_soft.py').read()); CANE('cane'); mat('ttop',(.60,.55,.43),.22,web=dict(k='varnish'))
CG=(.115,.19,.10); mat('hidc',tex='tf_rcush.jpg',nrm='tf_rcush_n.png',rough=.88,ns=.8,two=True,bakecol=CG,web=dict(k='linen',cut=9.)); mat('sofa',tex='tf_rsofa.jpg',nrm='tf_rsofa_n.png',rough=.80,ns=.8,bakecol=(.13,.19,.10),web=dict(k='linen',cut=1.6,sharp=50)); mat('velt',tex='tf_velv_t.jpg',nrm='tf_velv_n.png',rough=.88,ns=.18,bakecol=(.43,.24,.15),web=dict(k='pile',cut=9.)); mat('velb',tex='tf_velv_b.jpg',nrm='tf_velv_n.png',rough=.88,ns=.18,bakecol=(.17,.25,.26),web=dict(k='pile',cut=9.))
[mat('cord'+q,tex=f'tf_cord_{q}.jpg',nrm='tf_cord_n.png',rough=.75,ns=.8,bakecol=b,web=dict(k='linen',cut=9.,sharp=70)) for q,b in(('g',(.10,.17,.08)),('t',(.40,.20,.11)),('b',(.20,.28,.34)))]
mat('ebony',(.018,.014,.012),.16); mat('ivory',(.80,.77,.68),.35)
# ---------------- the staircase. Same materials as the halls above (rooms/stairs2.py)
OAK=dict(tex='oak.jpg',nrm='oak_n.png',rough=.45,ns=.5,bakecol=(.28,.155,.07))
mat('soak',**OAK,web=dict(k='varnish',cut=2.0)); mat('oakw',**OAK,lm=True,web=dict(k='varnish',cut=1.5)); mat('sflute',**OAK,web=dict(k='varnish',cut=2.4,sharp=80)); mat('soak_d',(.23,.115,.045),.42,web=dict(k='varnish')); mat('nosing',(.50,.335,.135),.46,.35,web=dict(k='enamel')); mat('sbrass',(.72,.53,.27),.3,1.,web=dict(k='metal')); mat('gilt',(.62,.41,.17),.36,.95,web=dict(k='metal',sharp=95)); mat('giltmed',(.62,.41,.17),.38,1.,nrm='orn_n.png',web=dict(k='metal'))
mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45,ns=.75,bakecol=(.22,.12,.055),web=dict(k='varnish')); mat('iron',(.025,.022,.02),.42,.7,web=dict(k='iron',sharp=80)); mat('tread',tex='gs_lino.jpg',rough=.36,bakecol=(.55,.48,.35),web=dict(k='glaze',cut=1.3,tint=(.86,.80,.71))); mat('paint1',tex='painting.jpg',rough=.40,bakecol=(.18,.14,.075)); mat('cwhite',(.82,.80,.75),.6,lm=True,web=dict(k='paint')); mat('star',tex='gs_star.jpg',nrm='gs_star_n.png',rough=.30,ns=.35,lm=True,bakecol=(.58,.52,.40),web=dict(k='glaze',tint=(.96,.92,.86)))
exec(open('tex_fix_stair.py').read())
GRP[0]='st'; flightD(.6); wellrail(.6); w=BN['wallF']; rect('oakw',w,-10.55,10.55,-.7,ZC,turn=True); BN['painting'](ZL)   # the wall under the clock, with the picture on the half landing
for s in(-1,1):   # edges of the opening in the floor
    quad('oak',[(s*10,-15.8,-.7),(s*10,0,-.7),(s*10,0,0),(s*10,-15.8,0)],[(0,0),(3.4,0),(3.4,.3),(0,.3)]); quad('oak',[(s*10,-17.2,ZC-1.25),(s*10,0,ZC-1.25),(s*10,0,ZC),(s*10,-17.2,ZC)],[(0,0),(3.4,0),(3.4,.5),(0,.5)]); quad('oak',[(s*10,-6.4,ZC-1.25),(s*10.6,-6.4,ZC-1.25),(s*10.6,0,ZC-1.25),(s*10,0,ZC-1.25)],[(0,0),(0,.3),(1.6,.3),(1.6,0)])
quad('oak',[(-10,-15.8,-.7),(10,-15.8,-.7),(10,-15.8,0),(-10,-15.8,0)],[(0,0),(5,0),(5,.3),(0,.3)])
# the well in the ceiling: its after edge swells out over the foot of the flight from column to column. White moulding towards the room, oak towards the stairs
XE=np.linspace(-10,10,33); PW_=[(0,9.22),(.09,9.19),(.15,9.27),(.15,9.40),(.05,9.46),(.03,9.60),(.13,9.68),(.20,9.76),(.20,9.80)]; PO_=[(0,9.22),(.09,9.19),(.15,9.27),(.15,9.40),(.05,9.46),(.03,9.62),(.03,9.86),(.12,9.92),(.19,10.02),(.19,10.14),(.07,10.22),(.04,10.5)]
grid('white',[[(x,edgeD(x)-.18-d,z) for d,z in PW_] for x in XE],[[(x/4,z/2) for d,z in PW_] for x in XE]); grid('oak',[[(x,edgeD(x)+.18+d,z) for d,z in PO_] for x in XE],[[(x/4,z/2) for d,z in PO_] for x in XE]); grid('oak',[[(x,edgeD(x)+q,9.22) for q in(-.18,.18)] for x in XE],[[(x/4,q) for q in(0,.18)] for x in XE])
rename('st','main',SY,white='mould'); GRP[0]='main'
if UPPER:   # C Deck, drawn with the patterns of the old staircase so that the two agree step for step
    ZB=19.5; mat('floorc',tex='floorA.jpg',rough=.27,lm=True,bakecol=(.55,.48,.36),web=dict(k='glaze')); mat('dimglass',(.75,.70,.52),.3,emit=.22,web=dict(glow=False)); GRP[0]='st'
    BN['stairs'](ZC,.5,lod=.5); BN['painting'](ZC+6.); BN['lowerwell'](ZC,8.38,.5); rect('oakw',w,-10.55,10.55,ZC,ZB+8.4,turn=True)
    [BN['wall2'](F,a,b,ZC,ZB-.55,n,dr=d) for F,a,b,n,d in((w,-28,-10.55,4,(1,)),(w,10.55,28,4,(2,)),(BN['stbF'],0,33,7,(1,5)),(BN['prtF'],-33,0,7,(1,5)),(BN['aftF'],-28,-7.6,4,(1,)),(BN['aftF'],7.6,28,4,(2,)),(BN['aftF'],-7.6,7.6,3,(1,)))]
    quad('oak',[(-10,-13.5,ZB-.7),(10,-13.5,ZB-.7),(10,-13.5,ZB),(-10,-13.5,ZB)],[(0,0),(5,0),(5,.3),(0,.3)]); quad('oak',[(-12,-14.2,ZB),(12,-14.2,ZB),(12,-14.2,ZB+8.4),(-12,-14.2,ZB+8.4)],[(0,0),(0,6),(4,6),(4,0)]); quad('cwhite',[(-12,-14.2,ZB+8.4),(-12,0,ZB+8.4),(12,0,ZB+8.4),(12,-14.2,ZB+8.4)],[(0,0)]*4)
    for s in(-1,1): quad('oak',[(s*10,-13.5,ZB-.7),(s*10,0,ZB-.7),(s*10,0,ZB),(s*10,-13.5,ZB)],[(0,0),(3.4,0),(3.4,.3),(0,.3)]); quad('oak',[(s*12,-14.2,ZB),(s*12,0,ZB),(s*12,0,ZB+8.4),(s*12,-14.2,ZB+8.4)],[(0,0),(0,3.5),(4,3.5),(4,0)]); quad('tread',[(s*12,-14.2,ZB+.01),(s*10,-14.2,ZB+.01),(s*10,0,ZB+.01),(s*12,0,ZB+.01)],[(0,0)]*4)
    for m,z,uv in(('floorc',ZC,lambda a,b:((a+28)/56,(b+33)/33)),('cwhite',ZB-.6,lambda a,b:(a/4,b/4))):   # floor and ceiling, with the well cut out
        for a,b,c,e in((-28,-10,-33,0),(10,28,-33,0),(-10,10,-33,-13.5)): quad(m,[(a,c,z),(b,c,z),(b,e,z),(a,e,z)],[uv(*q) for q in((a,c),(b,c),(b,e),(a,e))])
    PUR=lambda u,v,d:(28-.16-d,-18.86+u,v); fr_=lambda a,b,c,e:[(a,c),(b,c),(b,e),(a,e)]   # the purser's window, starboard side
    slab('soak',PUR,-3.2,3.2,ZC,ZC+3.5,0,1.1); slab('soak_d',PUR,-3.35,3.35,ZC+3.5,ZC+3.66,0,1.35); [ring('soak',lambda u,v,d:PUR(u,v,1.1+d),fr_(a,a+1.9,ZC+.4,ZC+3.2),[(-.12,0),(-.12,.05),(-.03,.06),(0,.01)]) for a in(-3.05,-.95,1.15)]; rect('dark',PUR,-3.,3.,ZC+3.66,ZC+7.2,.02); ring('soak',PUR,fr_(-3.,3.,ZC+3.66,ZC+7.2),[(-.3,0),(-.3,.22),(-.1,.28),(0,.2),(0,0)]); [tube('sbrass',[PUR(u,ZC+3.66,.12),PUR(u,ZC+7.2,.12)],.03,5) for u in np.arange(-2.85,2.9,.3) if abs(u)>.75]; [tube('sbrass',[PUR(a,v,.12),PUR(b,v,.12)],.04,5) for v in(ZC+4.9,ZC+7.05) for a,b in((-3,-.75),(.75,3))]
    LP.extend([(s*x,y+SY,ZB-.6,0.) for s in(-1,1) for x,y in((15,-6),(22.5,-6),(15,-14.5),(22.5,-14.5),(15,-22.5),(22.5,-22.5),(15,-29.5),(22.5,-29.5),(5,-22.5),(5,-29.5))]+[(s*6,-9+SY,ZB+8.4,0.) for s in(-1,1)])
    box('dark',-28.6,28.6,.35,.6,HC+.3,ZB+8.6); box('dark',-28.6,28.6,-33.8,-33.4,HC+.3,ZB); [box('dark',*sorted((s*28.4,s*28.8)),-33.5,.5,ZC-.3,ZB) for s in(-1,1)]; add('dark',[(-28.6,-33.6,ZB-.3),(28.6,-33.6,ZB-.3),(28.6,-14.4,ZB-.3),(-28.6,-14.4,ZB-.3)],[(0,1,2,3),(3,2,1,0)],[[(0,0)]*4]*2)
    rename('st','main',SY,white='mould',daylight='dimglass',crystal='gilt',lampglow='bulb'); GRP[0]='main'
grid('cwhite',[[(x,edgeD(x)+SY+.1,ZC-.04),(x,-10.1,ZC-.04)] for x in XE],[[(x/4,0),(x/4,1)] for x in XE])   # the underside of C Deck between that edge and the well above it
# ---------------- floor, ceiling, beams, columns
UV=lambda a,b:(a/2.044,-b/1.798)   # the tile holds two repeats each way, 1.02 by .90 ft
f=lambda a,b,c,e:quad('carpet',[(a,c,0),(b,c,0),(b,e,0),(a,e,0)],[UV(*p) for p in((a,c),(b,c),(b,e),(a,e))])
YW,YE=-12.4,-14.4   # after edge of the opening in the floor; the furthest the well in the ceiling reaches aft
f(-XH,XH,YC,YW); [f(*sorted((s*CB,s*XH)),YA,YC) for s in(-1,1)]; [f(*sorted((s*10,s*XH)),YW,YF) for s in(-1,1)]; quad('rug',[(-4.6,-24.4,.02),(4.6,-24.4,.02),(4.6,-18.2,.02),(-4.6,-18.2,.02)],[(0,0),(0,1),(1,1),(1,0)])
g=lambda a,b,c,e:rect('ceil',lambda u,v,d:(u,v,HC),a,b,c,e)
g(-XH,XH,YC,YE); [g(*sorted((s*CB,s*XH)),YA,YC) for s in(-1,1)]; [g(*sorted((s*10,s*XH)),YE,YF) for s in(-1,1)]; grid('ceil',[[(x,YE,HC),(x,edgeD(x)+SY-.2,HC)] for x in XE],[[(x/4,0),(x/4,.3)] for x in XE])
PX,PY=9.7,9.55; LY=[-7.25-PY*k for k in range(6)]; lattice((-9.4,9.4,YC,YE+.1),[-4.85,4.85],LY[1:3],PX,PY)
for s in(-1,1): lattice(tuple(sorted((s*10.62,s*29.88)))+(YA,YF),[s*15.4,s*25.1],LY,PX,PY); lattice(tuple(sorted((s*31.12,s*XH)))+(YA,YF),[s*37.7],LY,PX,PY)
CY=[-11.7,-20.6,-30.1,-39.4,-48.8]   # columns: the first two from the photograph, all from the plate, whose feet run a little short
for s in(-1,1): [col4(s*30.5,y) for y in CY]; col4(s*10.3,CY[1]); beam((s*30.5,YA),(s*30.5,YF)); beam((s*10,YC),(s*10,-12.8))
LP.append((0.,.45,6.27,0.))   # under the half landing, seen in the photograph
# ---------------- walls
def both(F,f): f(F); f(mir(F))
def wall(F,a,b,holes=(),arches=()):
    e=sorted([(c-w-.35,c+w+.35,(c,w,z0,z1)) for c,w,z0,z1 in arches]); u=a
    for p,q,A in e: P=arch(A[0],A[2],A[1],A[3]-A[2]-A[1],16); wallr('wall',F,u,p,0,HC,holes) if p>u+.01 else None; around('wall',F,P,p,q,0,HC,0); u=q
    wallr('wall',F,u,b,0,HC,holes)
WY_=[-53.3,-46.9,-41.3,-34.0,-24.9,-18.8,-12.6,-6.4]; YK=-29.45   # leaded windows in the ship's side, and the short wall that stands out between them
def side(F):
    A=[(c,1.35,3.0,8.4) for c in WY_]; wall(F,YA,YF,arches=A); dado(F,YA,YF); corn(F,YA,YF); [awin(F,c,w) for c,w,_,_ in A]; [flute(F,c,.33) for c in(-56.2,-50.1,-44.1,-38.9,-36.4,-22.5,-15.7,-9.5)]; [shellu(F,c,1.0) for c in(YK-1.75,YK+1.75)]
    box_=lambda m,a,b,q,e,h0,h1:box(m,*sorted((F(0,0,a)[0],F(0,0,b)[0])),q,e,h0,h1); box_('mould',0,4.6,YK-.3,YK+.3,0,HC-.7); [grid('mould',[[(F(0,0,u)[0],YK+v,z) for u,v in[(q,-.3-d) for q in(0,1.5,3.,4.6+d)]+[(4.6+d,0)]+[(q,.3+d) for q in(4.6+d,3.,1.5,0)]] for d,z in P_],[[(q/3,z/3) for q in(0,1.5,3.,4.6,4.9,5.2,6.8,8.3,9.8)] for d,z in P_]) for P_ in([(.12,0),(.12,.44),(.06,.53),(0,.56)],[(0,2.42),(.06,2.46),(.08,2.54),(.16,2.60),(.17,2.72),(.12,2.77),(0,2.79)],[(0,HC-.84),(.07,HC-.80),(.09,HC-.62),(.15,HC-.50),(.15,HC-.02)])]; G=lambda k:(lambda u,v,d:(F(0,0,u)[0],YK+k*(.3+d),v)); [panel(G(k),.7,4.0) for k in(-1,1)]
both(lambda u,v,d:(XH-d,u,v),side)
for s in(-1,1): [lamp(s*(XH-.45),y,5.8,34,(.95,.97,.86),4.,'AREA',h=4.8,to=(s*(XH-9),y,4.4)) for y in(-50.1,-41.3,-21.8,-9.5)]
# after wall, onto the dining saloon: grilled doors and glazed arches (rooms/_dining.py)
for s in(-1,1): endwall(lambda u,v,d,s=s:(s*u,YA+d,v),s,YA,XH)
doorleaf('swr',DW/2-.03,DH-.03); [lamp(s*x,YA-.5,5.7,e,(1,.86,.68),w,'AREA',h=5.2,to=(s*x,YA+9,3.6)) for s in(-1,1) for x,w,e in((21.5,7.2,26),(31.3,7.6,26))]
# forward wall beside the opening to the lifts
for s,x0 in((-1,XP),(1,XS)):
    F=lambda u,v,d,s=s:(s*u,YF-d,v); rect('wall',F,x0,XH,0,HC); dado(F,x0,XH); corn(F,x0,XH); shellu(F,37.1,1.6); [panel(F,a,b) for a,b in((x0+1.7,34.2),(40.0,43.0))]; [flute(F,c,.33) for c in(x0+.55,34.9,39.3,43.9)]
def cas(F,L): rect('wall',F,0,L,0,HC); dado(F,0,L); corn(F,0,L); [shellu(F,c,1.6) for c in(5.2,14.2,23.2)]; [panel(F,a,b) for a,b in((.8,3.0),(7.6,11.8),(16.6,20.8),(25.6,27.3))]
both(lambda u,v,d:(CB+d,YC-u,v),lambda F:cas(F,YC-YA))
F=lambda u,v,d:(u,YC+d,v); rect('wall',F,-CB,CB,0,HC); dado(F,-CB,CB); corn(F,-CB,CB); [shellu(F,s*5.75,1.5) for s in(-1,1)]; [flute(F,s*8.4,.33) for s in(-1,1)]; rect('tapes',F,-3.4,3.4,3.3,8.6,.10,uv=(1,0,0,1)); ring('mould',F,R(-3.4,3.4,3.3,8.6),[(-.26,0),(-.26,.10),(-.13,.17),(0,.08),(0,.05)])
# ---------------- candelabrum on the stair post, and the deck signs
cx,cy=0,-14.6; zt=RD+3.21
box('soak',cx-.40,cx+.40,cy-.40,cy+.40,zt,zt+.12,grain='x'); box('soak',cx-.29,cx+.29,cy-.29,cy+.29,zt+.12,zt+1.36,grain='z'); [box('soak',cx-q,cx+q,cy-q,cy+q,zt+a,zt+b,grain='x') for q,a,b in((.34,.12,.24),(.33,1.24,1.34),(.40,1.34,1.46))]
for i_ in range(4): F_4=lambda u,v,d,i=i_:[(cx+u,cy-d,v),(cx+d,cy+u,v),(cx-u,cy+d,v),(cx-d,cy-u,v)][i]; KEEP.add(CID[0]); rect('oguil',F_4,-.22,.22,zt+.30,zt+1.20,.295,uv=(0,1,0,.9))
zt+=1.46; lathe('gilt',[(.30,0),(.30,.08),(.18,.14),(.09,.26),(.14,.38),(.29,.60),(.33,.80),(.25,.96),(.13,1.04),(.17,1.14),(.08,1.26),(.06,2.2),(.13,2.3),(0,2.38)],(cx,cy,zt),24)
for k in range(21):   # 21 lights, as the sale of Olympic's fittings in 1935 counted them: twelve below, eight above and one on top. the arrangement is our reading of the photograph
    up=k<12; a=k*2*pi/12 if up else (k-12+.5)*2*pi/8; rr_=1.12 if up else .66; zz=zt+(1.62 if up else 1.98); c,s_=math.cos(a),math.sin(a)
    if k==20: rr_=0; zz=zt+2.34
    else: tube('gilt',crom([(cx,cy,zt+1.18),(cx+c*rr_*.35,cy+s_*rr_*.35,zt+1.36),(cx+c*rr_*.70,cy+s_*rr_*.70,zt+1.06),(cx+c*rr_*.98,cy+s_*rr_*.98,zz-.36),(cx+c*rr_,cy+s_*rr_,zz)],5),.026,6)
    q=(cx+c*rr_,cy+s_*rr_,zz); lathe('gilt',[(0,-.02),(.10,0),(.11,.05),(.04,.06)],q,9); lathe('ivory',[(.036,.05),(.036,.34),(0,.34)],q,7); lathe('bulb',[(0,.34),(.042,.41),(.03,.50),(0,.58)],q,6)
lamp(cx,cy,zt+2.95,26,(1,.78,.52),.5)
[lamp(s*5.,-8.6,8.8,34,(1,.80,.56),.6) for s in(-1,1)]; UPPER or lamp(0,-4.4,ZC+8.2,520,(1,.84,.62),13.,'AREA',h=10.,to=(0,-4.4,0))   # the candelabrum's glow on the flight overhead, and the lamplight that falls from C Deck
for s in(-1,1):   # D DECK, on a board that hangs from the beam: 1.55 by .5 ft in the photograph
    for q in(1,-1): KEEP.add(CID[0]); y0=-25.3; p=[(s*10+q*.04,y0-.78*q,8.62),(s*10+q*.04,y0+.78*q,8.62),(s*10+q*.04,y0+.78*q,9.12),(s*10+q*.04,y0-.78*q,9.12)]; quad('sign',p,[(0,0),(1,0),(1,1),(0,1)])
    box('dark',s*10-.035,s*10+.035,y0-.79,y0+.79,8.60,9.13)
# ---------------- wicker, tables, sofas. Shapes from Rau's 1911 photograph of Olympic's room
def wchair(lo=False,name='chairw',wing=False):   # padded cane tub chair, band for band after two chairs that stand clear in Rau's photograph; wing=True is the tall winged one that stands by the sofa
    GRP[0]='i_'+name+('~' if lo else ''); sm=lambda q:(lambda q:q*q*(3-2*q))(min(1,max(0,q))); T0=2.45; T=np.linspace(-T0,T0,13 if lo else 37); sq=lambda c:math.copysign(abs(c)**.55,c); base=lambda t,k=1.:(1.0*k*sq(math.sin(t)),-.96*k*sq(math.cos(t)))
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
    GRP[0]='main'
def wtable(name,w,l,lo):   # cane table with a dull polished top let into a metal rim
    GRP[0]='i_'+name+('~' if lo else ''); z=2.38; n=16 if lo else 40; O=[(w/2*math.cos(t),l/2*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]; KEEP.add(CID[0]); add('ttop',[(*p,z) for p in O],[tuple(range(n))],[[(p[0]/4,p[1]/2) for p in O]]); tube('sbrass',[(*p,z-.03) for p in O+[O[0]]],.040,4 if lo else 6,cap=False); Q=[(p[0]*.95,p[1]*.95) for p in O]+[(O[0][0]*.95,O[0][1]*.95)]; X=lambda v,k=1.:[(q[0]*k,q[1]*k,v) for q in Q]
    cpanel('cw',X(z-.05),X(z-.30,.99)); cpanel('cl',X(z-.30,.99),X(z-.60,.97),(.47,1.),fit=True)
    if not lo: crail('cr',X(z-.30,.995),.026,6); crail('cr',X(z-.62,.97),.045,7)
    for a,b in((-1,-1),(1,-1),(1,1),(-1,1)): u,d=a*w*.325,b*l*.325; crail('cr',[(u,d,z-.35),(u*1.03,d*1.03,1.3),(u*1.12,d*1.12,.5),(u*1.22,d*1.22,.03)],[.070,.062,.052,.050],4 if lo else 8)
    if not lo:   # curved braces from leg to leg
        c_=[(a*w*.335,b*l*.335) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; [crail('cr',crom([(*p,1.15),(p[0]*.80+q[0]*.20,p[1]*.80+q[1]*.20,1.60),(p[0]*.5+q[0]*.5,p[1]*.5+q[1]*.5,1.72),(p[0]*.20+q[0]*.80,p[1]*.20+q[1]*.80,1.60),(*q,1.15)],3),.028,5) for p,q in zip(c_,c_[1:]+c_[:1])]
    GRP[0]='main'
def settee(lo):   # the deep Chesterfield, without buttons, in floral wool damask: rolled back and arms, one long stuffed seat, two loose cushions
    GRP[0]='i_set~' if lo else 'i_set'; S=(1.75,1.75); h=2.62; ny=10 if lo else 34
    # the back, arms and roll are one profile carried round three sides: outside, roll, inside
    C=crom([(-h,1.02),(-h,.2),(-h,-.55),(-h+.22,-1.02),(-h+.75,-1.16),(0,-1.18),(h-.75,-1.16),(h-.22,-1.02),(h,-.55),(h,.2),(h,1.02)],2 if lo else 4); s_=spread(C); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; N*=np.sign((N*(np.array((0,.3))-C[:,:2])).sum(1))[:,None]; bk=lambda i:min(1,max(0,(-C[i][1]-.35)/.65)); bk2=lambda i:(lambda q:q*q*(3-2*q))(bk(i)); H=[2.02+.36*bk2(i) for i in range(len(C))]
    r=.235; an=np.linspace(-.35*pi,1.12*pi,5 if lo else 11); prof=lambda i:[(.0,.34),(.02,1.1),(.05,H[i]-r*1.6)]+[(.20-r*math.cos(a)*1.08,H[i]-r+r*math.sin(a)) for a in an]+[(.44+.05*bk2(i),H[i]-r*2.1),(.50+.08*bk2(i),1.34)]
    G=[[(*(C[i][:2]+N[i]*d),z) for d,z in prof(i)] for i in range(len(C))]; L=[spread([(d,z,0) for d,z in prof(i)]) for i in range(len(C))]; grid('sofa',G,[[(s_[i]/S[0],L[i][j]/S[1]) for j in range(len(G[0]))] for i in range(len(C))],flip=True)
    for k,s in((0,-1),(-1,1)):   # the fronts of the arms: a scroll, corded round
        p=prof(0); c_=np.array(C[k][:2]); n_=N[k]; F=[(c_[0]+n_[0]*d,c_[1]+.012,z) for d,z in p]+[(c_[0]+n_[0]*.50,c_[1]+.012,.34)]; add('sofa',F,[tuple(range(len(F)))],[[(q[0]/S[0],q[2]/S[1]) for q in F]]); cord('cordg',[(q[0],q[1]+.006,q[2]) for q in F],.019) if not lo else None
    w_=h-.47; cushion('sofa',rbox(-w_,w_,-.68,1.08,.10,2 if lo else 4,0.,3 if lo else 10),1.02,1.42,crown=.10,S=S,off=(.1,.2),pipe='cordg',pr=.019,lo=lo,soft=.08); grid('sofa',[[(x,1.03,z) for z in(.32,1.04)] for x in(-w_-.05,0,w_+.05)],[[(x/S[0],z/S[1]) for z in(.32,1.04)] for x in(-w_-.05,0,w_+.05)])
    pad('sofa',lambda u,v,d:(u,-.60+.10*(1.45-v)+d,v),np.linspace(-w_,w_,3 if lo else 17),1.36,2.02,S,.10,5,off=(.3,.1),lo=lo)
    # two loose cushions, terracotta and blue, as in White Star's picture
    for x,y,z,a,m_,p_,t in((-1.62,-.30,1.52,-.38,'velt','cordt',.30),(-.92,-.34,1.52,.26,'velb','cordb',.22)):
        ca,sa=math.cos(a),math.sin(a); b=.95; q=lambda u,v,d:(x+u*ca-(d*ca*0+(d*math.cos(t)-v*math.sin(t)))*sa,y+u*sa+(d*math.cos(t)-v*math.sin(t))*ca+.10,z+.02+v*math.cos(t)+d*math.sin(t)); e=np.linspace(-1,1,5 if lo else 11); fz=lambda u,v:.20*(max(0,1-abs(u)**2.4)*max(0,1-abs(v)**2.4))**.55; sh=lambda u,v:(u*b/2*(1-.07*(1-v*v)),b/2+v*b/2*(1-.07*(1-u*u)))
        for sg in(1,-1): grid(m_,[[q(*sh(u,v),sg*fz(u,v)) for v in e] for u in e],[[(u*.5,v*.5) for v in e] for u in e],flip=sg<0)
        if not lo: R_=[(u,-1) for u in e]+[(1,v) for v in e[1:]]+[(u,1) for u in e[::-1][1:]]+[(-1,v) for v in e[::-1][1:]]; cord(p_,[q(*sh(u,v),0) for u,v in R_],.020)
    [lathe('oakc',[(.115,.36),(.125,.30),(.075,.24),(.105,.17),(.060,.10),(.050,.09)] if not lo else [(.11,.36),(.06,.09)],(u,d,0),10 if not lo else 5) for u in(-h+.2,h-.2) for d in(-.9,.86)]; [lathe('sbrass',[(.052,.10),(.056,.085),(.03,.075),(.045,.06),(.045,.0)],(u,d,0),8) for u in(-h+.2,h-.2) for d in(-.9,.86)] if not lo else None; GRP[0]='main'
for lo in(False,True): wchair(lo); wchair(lo,'chairg',True); wtable('tabler',2.75,2.75,lo); wtable('tableo',2.7,1.5,lo); settee(lo)
# places from White Star's plan of Titanic, December 1911, read in feet: (fore and aft, across). Its feet run about 4 in the hundred short, so Y stretches them
Y=lambda g:-57.1+(g+57.3)*1.04; rj=np.random.default_rng(8); INST.update(chairw=[],tabler=[],tableo=[],set=[]); face=lambda x,y,tx,ty:math.degrees(math.atan2(-(tx-x),ty-y))
def ch(g,x,tg,tx,m='chairw'): x=max(-XH+1.24,min(XH-1.24,x)); INST[m].append((x,Y(g),0.,face(x,Y(g),tx,Y(tg))+rj.uniform(-6,6)))
def tab(g,x,C): INST['tabler'].append((x,Y(g),0.,0.)); [ch(a,b,g,x) for a,b in C]
def sofa(g,x,deg,o=None,x_=None,y_=None): INST['set'].append((x if x_ is None else x_,Y(g) if y_ is None else y_,0.,deg)); (INST['tableo'].append((o[1],Y(o[0]),0.,o[2])) if o else None)
SX=XH-1.35
# port side
sofa(-54.7,-42.7,-135.+180.,x_=-42.4,y_=-55.2); sofa(-44.5,-43.9,-90.,x_=-SX); sofa(-17.5,-43.7,-90.,x_=-SX); sofa(-7.7,-42.,-135.,x_=-42.3,y_=-5.6); sofa(-55.6,-30.,0.,(-52.6,-30.,0.),y_=YA+1.35); sofa(-37.8,-25.6,-62.,(-35.6,-24.1,28.))
tab(-35.5,-41.5,[(-37.6,-43.6),(-33.7,-43.4)]); tab(-26.5,-41.6,[(-28.6,-43.6),(-24.6,-43.4),(-28.3,-39.3),(-24.4,-39.8)]); tab(-43.4,-30.4,[(-45.4,-32.6),(-41.,-32.4),(-45.5,-28.3),(-41.2,-28.3)]); tab(-35.2,-34.,[(-37.9,-35.6),(-33.2,-36.),(-35.4,-31.3)]); tab(-26.4,-30.3,[(-28.7,-32.4),(-24.2,-32.3),(-28.6,-28.2),(-24.1,-28.4)]); tab(-17.7,-33.5,[(-20.3,-35.4),(-15.4,-35.5),(-17.6,-30.6)])
[ch(*c) for c in((-50.8,-43.4,-50.8,0),(-12.4,-43.4,-12.4,0),(-50.2,-39.2,-48.3,-38.1),(-46.4,-39.6,-48.3,-38.1),(-48.3,-36.2,-48.3,-38.1),(-42.2,-38.3,-42.2,0),(-55.2,-36.8,0,-36.8),(-55.2,-22.4,0,-22.4),(-55.2,-18.4,0,-18.4),(-6.6,-35.6,-50,-35.6),(-6.6,-32.1,-50,-32.1),(-34.,-22.6,-36.4,-24.8),(-49.5,-23.5,-49.5,0),(-43.6,-23.4,-43.6,0),(-26.4,-23.4,-26.4,0),(-11.6,-28.8,-11.6,0),(-10.3,-22.9,-10.3,0),(-19.1,-24.1,-17.7,-22.9),(-16.1,-24.1,-17.7,-22.9),(-17.9,-21.,-17.7,-22.9))]
# starboard side, with the piano in the forward corner
sofa(-54.,43.3,45.-180.+180.+0.,x_=42.4,y_=-55.2); INST['set'][-1]=(42.4,-55.2,0.,45.); INST['set'][0]=(-42.4,-55.2,0.,-45.); sofa(-44.3,44.7,90.,x_=SX); sofa(-16.8,44.6,90.,x_=SX); sofa(-55.,28.9,0.,(-52.,28.8,0.),y_=YA+1.35); sofa(-37.8,26.7,62.,(-35.6,24.3,-28.))
tab(-35.2,42.7,[(-37.5,44.),(-32.8,44.)]); tab(-25.8,42.3,[(-27.9,40.2),(-23.4,40.6),(-28.2,44.),(-23.3,44.)]); tab(-42.8,31.2,[(-44.9,29.),(-40.6,29.),(-44.9,33.8),(-40.3,33.3)]); tab(-35.,34.6,[(-35.1,31.9),(-37.5,36.4),(-32.6,35.9)]); tab(-25.8,31.,[(-27.9,28.7),(-23.5,28.9),(-28.3,33.1),(-23.4,33.3)]); tab(-17.4,35.2,[(-17.6,32.4),(-20.,36.4),(-15.2,36.9)])
[ch(*c) for c in((-55.2,18.8,0,18.8),(-55.,23.1,0,23.1),(-55.,34.9,0,34.9),(-51.2,36.6,-50.4,38.4),(-51.6,39.9,-50.4,38.4),(-48.5,39.,-50.4,38.4),(-42.,39.6,-42.,0),(-48.9,43.5,-48.9,0),(-49.3,23.8,-49.3,0),(-43.3,23.6,-43.3,0),(-26.,23.5,-26.,0),(-9.3,23.2,-9.3,0),(-33.5,23.1,-36.,25.4),(-17.5,21.4,-17.6,23.3),(-19.4,24.4,-17.6,23.3),(-15.8,24.4,-17.6,23.3),(-11.7,29.5,-11.7,0),(-6.6,32.4,-50,32.4),(-6.6,35.6,-50,35.6))]
INST['set'].append((-.5,YC+1.25,0.,0.)); [INST['chairw'].append((x,YC+1.3,0.,0.)) for x in(-8.9,-5.7)]; INST['chairg']=[(x,YC+1.3,0.,0.) for x in(4.7,8.5)]
print('SEATS chairs',len(INST['chairw'])+2,'sofas',len(INST['set']),'tables',len(INST['tabler']),len(INST['tableo']))
solid('chairw',[(-1.0,1.0,-1.0,1.0,0,1.5),(-1.0,1.0,-1.05,-.72,1.5,2.65)]); solid('chairg',[(-1.0,1.0,-1.0,1.0,0,1.5),(-1.0,1.0,-1.05,-.72,1.5,3.6)]); solid('tabler',[(-1.3,1.3,-1.3,1.3,0,2.4)]); solid('tableo',[(-1.3,1.3,-.7,.7,0,2.4)]); solid('set',[(-2.7,2.7,-1.15,1.05,0,1.6),(-2.7,2.7,-1.2,-.70,1.5,2.4)])
for n_,x_,y_ in(('chairw',23.8,-48.8),('chairg',8.5,-28.),('tabler',31.,-24.3),('tableo',28.8,-51.6),('set',26.7,-36.8)): INST[n_].sort(key=lambda p:math.hypot(p[0]-x_,p[1]-y_))   # all copies take the light of the first one: let that be a piece that stands in the open
PO=(41.5,-8.1,176.); G=place(*PO)
O=[(-2.4,2.2),(2.4,2.2),(2.4,.2)]+crom([(2.4,.2),(2.0,-1.3),(.9,-2.4),(-.2,-3.9),(-1.4,-4.6),(-2.4,-3.9)],5).tolist()[1:]; n=len(O); KEEP.add(CID[0]); add('ebony',[G(*p,3.35) for p in O],[tuple(range(n))[::-1] if (O[1][0]-O[0][0])*(O[2][1]-O[1][1])-(O[1][1]-O[0][1])*(O[2][0]-O[1][0])<0 else tuple(range(n))],[[(0,0)]*n]); grid('ebony',[[G(*p,2.1),G(*p,3.35)] for p in O+[O[0]]],[[(0,0),(0,1)]]*(n+1)); add('ebony',[G(*p,2.1) for p in O],[tuple(range(n))],[[(0,0)]*n])
A=place(0,0,0); [turned('ebony',G(u,d,0),G(u,d,2.1),((0,.10),(.1,.07),(.5,.16),(.9,.2),(1,.2)),8) for u,d in((-2.,1.7),(2.,1.7),(-1.2,-3.6))]
for a,b,c_,d_,z0,z1,m_ in((-2.4,2.4,2.2,3.0,2.1,2.35,'ebony'),(-2.1,2.1,2.25,2.9,2.35,2.44,'ivory')): P=[G(a,c_,z0),G(b,c_,z0),G(b,d_,z0),G(a,d_,z0),G(a,c_,z1),G(b,c_,z1),G(b,d_,z1),G(a,d_,z1)]; [quad(m_,[P[i] for i in f_],[(0,0)]*4) for f_ in((4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(3,2,1,0))]
for k in range(21):
    if k%7 in(0,1,3,4,5): u=-2.0+k*.2; P=[G(u+.07,2.25,2.49),G(u+.17,2.25,2.49),G(u+.17,2.6,2.49),G(u+.07,2.6,2.49)]; KEEP.add(CID[0]); quad('dark',P,[(0,0)]*4)
x,y,_=G(0,4.4,0); lathe('oakc',[(0,1.5),(.6,1.5),(.6,1.62)],(x,y,0),16); lathe('leather',[(.60,1.62),(.5,1.75),(0,1.8)],(x,y,0),16); lathe('oakc',[(.5,0),(.12,.2),(.10,1.5)],(x,y,0),10)
SOLID.append((-2.4,2.4,-4.2,3.0,0,3.35,(PO[0],PO[1],0.,PO[2])))
AVOID[0]=lambda x,y:(abs(x)>XH-.25 or y<YA+.25 or y>YF-.25 and abs(x)>29 or abs(x)<CB+.3 and y<YC+.3 or any(math.hypot(abs(x)-a,y-b)<.85 for a,b in[(30.5,c) for c in CY]+[(10.3,CY[1])]) or abs(x)>XH-4.9 and abs(y-YK)<.7 or 9.2<abs(x)<10.6 and y>-13.2)
for x,y in((25.0,-56.1),(-25.4,-56.1),(39.4,-31.8),(-39.4,-31.8),(12.6,-28.2),(-12.6,-28.2),(27.9,-19.3),(-27.9,-19.3),(29.2,-4.7),(-28.9,-4.9)): palm(x,y,6.4)
# ---------------- what lies towards the bow: the lift lobby and, through the wells beside the stairs, the hall on E Deck. A plain stand-in until rooms/dlobby.py is a space of its own. Its measures are in research/rooms/dlobby.md
if not LOBBY:
    YL=11.85; [quad('star',[(a,YF,0),(b,YF,0),(b,YL,0),(a,YL,0)],[((x-10.55)/6,(y+3.2)/6) for x,y in((a,YF),(b,YF),(b,YL),(a,YL))]) for a,b in((-XP,-10),(10,XS))]
    for s,x0 in((-1,XP),(1,XS)):
        g(*sorted((s*10,s*x0)),YF,YL); lattice(tuple(sorted((s*10.62,s*x0)))+(YF,YL),[s*15.4,s*25.1],[YF+5.6],PX,PY); col4(s*16.2,-1.1); beam((s*10.6,-1.1),(s*x0,-1.1))
        both_=lambda F,a,b,P,S,T:(rect('wall',F,a,b,0,HC),dado(F,a,b),corn(F,a,b),[panel(F,*q) for q in P],[shellu(F,q,1.6) for q in S],[flute(F,q,.33) for q in T]); both_(lambda u,v,d:(s*(x0-d),u,v),YF,YL,((-1.2,1.6),(7.4,10.6)),(4.4,),(-2.3,2.1,6.7)); both_(lambda u,v,d:(s*u,YL-d,v),10.55,x0,((11.6,15.2),(24.6,x0-1.)),(19.9,),(16.6,23.2))
        GRP[0]='st'; BN['wall2'](lambda u,v,d:(s*(10.55+d),u,v),0,YL-SY,0,9.1,2); rect('oakw',lambda u,v,d:(s*(10.55+d),u,v),0,YL-SY,9.1,HC); rename('st','main',SY); GRP[0]='main'; quad('soak',[(s*10,YF,-.7),(s*10,SY,-.7),(s*10,SY,0),(s*10,YF,0)],[(0,0),(1.7,0),(1.7,.3),(0,.3)])
    # down: six steps inwards on each side to a landing, then one straight flight aft to E Deck
    GRP[0]='st'; r_=.53; z1=-6*r_; [box('oak',*sorted((s*a,s*b)),-6.3,0,z,t,grain='y') if 0 else None for s in(-1,1) for a,b,z,t in()]
    for s in(-1,1):
        for i in range(6): x=9.7-i; z=-r_*(i+1); quad('tread',[(s*x,-6.3,z),(s*(x-1.),-6.3,z),(s*(x-1.),0,z),(s*x,0,z)],[(0,0),(.25,0),(.25,1.6),(0,1.6)]); quad('oak',[(s*x,-6.3,z),(s*x,0,z),(s*x,0,z+r_),(s*x,-6.3,z+r_)],[(0,0),(1.6,0),(1.6,.25),(0,.25)]); quad('nosing',[(s*(x-.0),-6.3,z+r_+.004),(s*(x+.1),-6.3,z+r_+.004),(s*(x+.1),0,z+r_+.004),(s*x,0,z+r_+.004)],[(0,0),(.1,0),(.1,1),(0,1)])
        P=[(s*x,-6.3,-r_*(9.7-x)-.1) for x in np.linspace(9.3,4.9,8)]; balus(P if s>0 else P[::-1],3.0,.80,2.35,-.75,ends=(.05,.05),lod=.5); pedestal(s*4.6,-6.3,z1-.6,z1+3.6,.30); P=[(s*3.3,-6.5-t,z1-.529*t/.9) for t in np.linspace(.1,8.8,8)]; balus(P if s<0 else P[::-1],3.0,.78,2.32,-.62,ends=(.05,.05),lod=.5); pedestal(s*3.3,-15.6,-9.,-5.6,.30)
    quad('tread',[(-4.7,-6.3,z1),(4.7,-6.3,z1),(4.7,0,z1),(-4.7,0,z1)],[(-1,-1.5),(1,-1.5),(1,0),(-1,0)])
    for i in range(11): y=-6.3-.9*i; z=z1-.529*(i+1); quad('oak',[(-3.2,y,z),(3.2,y,z),(3.2,y,z+.529),(-3.2,y,z+.529)],[(0,0),(1.7,0),(1.7,.25),(0,.25)]); quad('nosing',[(-3.2,y,z+.533),(3.2,y,z+.533),(3.2,y+.1,z+.533),(-3.2,y+.1,z+.533)],[(0,0),(1,0),(1,.1),(0,.1)]); quad('tread',[(-3.2,y-.9,z),(3.2,y-.9,z),(3.2,y,z),(-3.2,y,z)],[(0,0),(1.7,0),(1.7,.22),(0,.22)]) if i<10 else None
    [BN['panel'](w,*sorted((s*a,s*b)),z0,z3) for s in(-1,1) for a,b in((.35,2.3),(2.6,4.5),(4.9,7.4),(7.7,10.2)) for z0,z3 in((.7,2.9),(3.3,6.1))]; rect('oakw',w,-10.55,10.55,-9.,-.7,turn=True); rename('st','main',SY); GRP[0]='main'
    E0=-22.; quad('star',[(-10.6,E0,-9.),(10.6,E0,-9.),(10.6,SY,-9.),(-10.6,SY,-9.)],[(x/6,y/6) for x,y in((-10.6,E0),(10.6,E0),(10.6,SY),(-10.6,SY))]); [rect('mould',lambda u,v,d:(s*(10.6-d),u,v),E0,SY,-9,-.7) for s in(-1,1)]; [panel(lambda u,v,d,s=s:(s*(10.6-d),u,v),a,a+4.6,-8.2,-1.6) for s in(-1,1) for a in(E0+.6,E0+6.,E0+11.4,E0+16.8)]; rect('mould',lambda u,v,d:(u,E0+d,v),-10.6,10.6,-9,-.7); [panel(lambda u,v,d:(u,E0+d,v),a,a+4.4,-8.2,-1.6) for a in(-10.,-4.9,.3,5.5)]; rect('cwhite',lambda u,v,d:(u,v,-.72),-10.6,10.6,E0,YW); [lamp(s*6.5,-17.5,-1.7,60,(1,.80,.56),.4) for s in(-1,1)]; LP.extend([(s*6.5,-17.5,-.72,0.) for s in(-1,1)])
lamps(56)
# backing
Bk=lambda *a:box('dark',*a); YB=YF+.2 if LOBBY else 12.3
[Bk(*sorted((s*(XH+.4),s*(XH+.8))),YA,YF+.6,-.5,HC+.6) for s in(-1,1)]; [Bk(*sorted((s*(x0+.02),s*(XH+.6))),YF+.2,YF+.6,-.5,HC+.6) for s,x0 in((-1,XP),(1,XS))]
for s in(-1,1): add('dark',[(s*10.3,YA,HC+.35),(s*(XH+.6),YA,HC+.35),(s*(XH+.6),YB,HC+.35),(s*10.3,YB,HC+.35)],[(0,1,2,3),(3,2,1,0)],[[(0,0)]*4]*2)
add('dark',[(-10.3,YC-.3,HC+.35),(10.3,YC-.3,HC+.35),(10.3,YE,HC+.35),(-10.3,YE,HC+.35)],[(0,1,2,3),(3,2,1,0)],[[(0,0)]*4]*2); Bk(-10.4,10.4,SY+.05,SY+.3,-.7,ZC)
# ---------------- the page: floor kept free by the deck builder, and the doorways
claim('D',[(-XH-.9,-57.0),(XH+.9,-57.0),(XH+.9,YF),(-XH-.9,YF)])
for s in(-1,1): portal(lambda u,v,d:(u,YA+d,v),s*XD[s]-DW/2,s*XD[s]+DW/2,DH,'saloon'); [portal(lambda u,v,d:(u,YA+d,v),s*x-AW-.15,s*x+AW+.15,5.6,'saloon',z=2.76,kind='open') for x in FA]
if not UPPER: PORTALS.append(dict(c=[0.,-3.35,ZC],u=[0.,1.],n=[0.,0.,-1.],w=20.,h=13.5,to='stairs',k='well'))   # up to C Deck
if LOBBY: portal(lambda u,v,d:(u,YF-d,v),-XP,XS,13.3,'dlobby',z=-3.7,kind='open'); PORTALS.append(dict(c=[0.,-8.15,0.],u=[0.,1.],n=[0.,0.,1.],w=20.,h=8.5,to='dlobby',k='well'))   # to the lifts, and down
eyes=[(s*x,y,z) for s in(-1,1) for x in(13.2,20.4,27.5,33.6,41.) for y in(-54.,-46.,-36.,-26.,-17.,-7.) for z in(3.6,7.2)]+[(x,y,z) for x in(-7,0,7) for y in(-27.5,-18.5) for z in(4.5,8.)]+[(s*2,y,z) for s in(-1,1) for y,z in((.5,12.),(-5.6,10.),(-9.6,8.),(-13.,6.))]+[(s*x,.4,z) for s in(-1,1) for x,z in((7,13.),(9.5,14.8),(7,4.),(9.5,5.))]+[(s*8.6,-6.6,z) for s in(-1,1) for z in(4,7)]+[(s*8.6,-6.6,-3.5) for s in(-1,1)]+([(s*x,y,z) for s in(-1,1) for x in(13,20,26) for y in(1.,8.) for z in(3.6,7.)]+[(s*2,y,z) for s in(-1,1) for y,z in((1.,2.),(-5.,.4),(-9.,-2.4),(-13.,-4.2))]+[(s*x,y,z) for s in(-1,1) for x in(5.,9.) for y in(-20.,-14.) for z in(-6.,-3.)]+[(s*7.,.6,2.5) for s in(-1,1)] if not LOBBY else [])
if UPPER: eyes+=[(s*x,y+SY,ZC+z) for s in(-1,1) for x in(13,20,26) for y in(-4,-12,-20,-30) for z in(3,7)]+[(x,y+SY,ZC+4) for x in(-5,5) for y in(-20,-29)]+[(s*2,y+SY,z) for s in(-1,1) for y,z in((-3,20.),(-9,18.),(-13,16.))]+[(s*x,-3+SY,z) for s in(-1,1) for x,z in((7,22.),(9.,24.))]+[(s*9.3,-10+SY,z) for s in(-1,1) for z in(14,16,22,25)]+[(s*11.5,-8+SY,ZB+4) for s in(-1,1)]
VIEWS=dict(photo=((42.7,-15.6,5.3),(8,-17.1,5.0),64),stair=((5.,-27.3,5.4),(-1.5,-5,5.6),84),sal=((26,-33,5.4),(23,-58,4.8),80),tap=((4,-18.5,5.4),(-1,-30,5.2),82),side=((-22,-11,5.4),(-42,-33,4.8),84),h13=((36.6,-3.9,5.2),(33.6,-30,4.6),64),lob=((-17,-13,5.4),(-14,9,4.8),84),land=((3.4,-13.,5.8),(0,3,9.6),74))
if __name__=='__main__': finish('recep',eyes,VIEWS,[(20.4,-34,5.),(-20.4,-20,5.),(4,-22,5.),(-20,-16.6,ZC+5.) if UPPER else (5.,1.,12.)],lambda:None,sky=((.02,.02,.02),.0),res=3072,exposure=2.4,sharp=30)
