# The ends of the ship seen from outside: open ends of A Deck and B Deck, both well decks, forecastle and poop, the ship's side, masts and rigging. Run by boatdeck.py with its names.
# Places in ship feet from the 1911 plates, rake of masts and funnels, crow's nest and derrick from the side view; the after decks as Thomas Barker's photograph of 11 April 1912 shows them (research/rooms/prom.md).
import glob,json
A_,B_z,C_=-9.5,-18.5,-27.5
HF=np.array([(133.2,45.8),(160,43.6),(186,40.5),(198,39.3),(213,37.3),(226,35.2),(238,32.7),(244,31.5),(254,28.5),(272,22.4),(292,12.7),(299.5,8.5),(309,2.6),(312.6,0.)]); HA=np.array([(-578.7,0.),(-578.6,6.2),(-577,14.1),(-573,20.4),(-569,24.2),(-564,26.8),(-555,30.2),(-542,33.6),(-537,34.6),(-528,36.),(-510,38.6),(-492,40.5),(-471,42.1),(-450,43.6),(-430,44.8),(-415,45.8),(-380,46.3)])
HC_=np.array([(100,46.3),(133,43.2),(140,42.9),(160,41.),(186,38.9),(210,36.5),(230,33.7),(250,30.1),(270,23.3),(290,13.4),(300,7.2),(309,1.6),(312.6,0.)]); HE_=np.array([(40,46.3),(120,42.8),(140,41.3),(160,39.3),(190,35.),(210,30.7),(230,27.1),(250,18.2),(270,13.),(300,2.9),(309,.6),(312.6,0.)])
def hw(y,z=-18.5):
    """half breadth of the ship's side"""
    if y<-380:
        w=float(np.interp(y,HA[:,0],HA[:,1])); return w*(1-max(0.,min(1.,(-z-27.5)/32.5))*max(0.,min(.8,(-420-y)/190.)))
    if y<40: return BX
    up=BX if y<=124 else float(np.interp(y,[124,133.2],[BX,45.8])) if y<133.2 else float(np.interp(y,HF[:,0],HF[:,1])); c=float(np.interp(y,HC_[:,0],HC_[:,1])); e=float(np.interp(y,HE_[:,0],HE_[:,1]))
    if z>=-18.5: return up
    if z>=-27.5: return c+(up-c)*(z+27.5)/9.
    if z>=-47: return e+(c-e)*(z+47)/19.5
    return e*(1-.10*(-47-z)/19.)
HY=set(); exec(open('rooms/_hull.py').read())
def side(y0,y1,zt,n,gap=None):
    """the white part of the ship's side from zt down to the yellow line; gap: an open band (z from, to) with the deck behind it"""
    ys=np.linspace(y0,y1,n+1) if isinstance(n,int) else np.array(n,float); HY.update(round(float(y),3) for y in ys)
    if zt<=C_+4.35: return   # the bulwarks of the well decks are black up to their rail (Stuart's photograph)
    for s in(1,-1):
        for q in([[zt,gap[1]],[gap[0],-18.5,None]] if gap else [[zt,None]] if zt<=-18.4 else [[zt,-18.5,None]]): PR.toward('farwhite',[[(s*hh(y,z),y,z) for v in q for z in((v,) if v is not None else ((-18.5+edge(y))/2,edge(y)))] for y in ys],[[(0,0)]*(len(q)+(q[-1] is None))]*len(ys),(s,0,0))
GB=(B_z+3.6,-10.6); side(-380.2,-341.2,-6.07,2,gap=GB); side(-341.2,101.5,-6.07,20); side(101.5,113.4,-6.07,4,gap=GB); side(113.4,124.,-9.5,4,gap=GB); side(124.,125.3,-9.5,1); side(125.3,133.2,B_z,3); side(133.2,186.2,C_+4.3,10); side(186.2,312.6,B_z,[*np.linspace(186.2,300.,24),303.,306.,308.5,310.5,312.,312.6]); side(-414.7,-380.2,B_z,4); side(-471.,-414.7,C_+4.3,6); side(-578.7,-471.,B_z,[-578.7,-578.6,-578.2,-577.5,-576.5,-575.,-573.,-570.5,-567.5,-564.,-560.,-555.,-552.,-549.,-548.,-546.5,-544.5,-542.,-539.,-535.,-530.,-526.,-522.,-515.,-508.,-500.,-492.,-484.,-477.5,-471.])
black(sorted(HY))
# ---- windows and side lights where the deck plans have them
SEEN=set(); ZD=dict(B=-18.5,C=-27.5,D=-38.,E=-47.,F=-55.5,G=-63.5)
def pane_(s,y,z,w,h,o=.06):
    X=lambda y,z:s*(hh(y,z)+o); P=[(X(y-w/2,z),y-w/2,z),(X(y+w/2,z),y+w/2,z),(X(y+w/2,z+h),y+w/2,z+h),(X(y-w/2,z+h),y-w/2,z+h)] if h!=w and abs(h-1.83)>.02 else [(X(y+w/2*math.cos(t),z+h/2+h/2*math.sin(t)),y+w/2*math.cos(t),z+h/2+h/2*math.sin(t)) for t in np.linspace(0,2*np.pi,(9 if h==w else 13))[:-1]]; KEEP.add(CID[0]); add('glass',P if s>0 else P[::-1],[tuple(range(len(P)))],[[(0,0)]*len(P)])
for f in sorted(glob.glob('plans/build/deck[BCDEFG]*.json')):
    d=os.path.basename(f)[4]
    for r in json.load(open(f))['rooms']:
        P=np.array(r['p'],float)
        for k,a,w,sl,h in r.get('ports',[]):
            p,q=P[int(k)],P[(int(k)+1)%len(P)]; c=p+(q-p)/np.linalg.norm(q-p)*a; s=1 if c[0]>0 else -1; key=(d,s,round(c[1]))
            if abs(c[0])>hh(c[1],ZD[d]+sl)-4.5 and key not in SEEN and -577<c[1]<306: SEEN.add(key); pane_(s,c[1],ZD[d]+sl,w,h)
# the lights of the big rooms, placed as in their own models. The Shipbuilder, 1911, pp. 69 and 106: "the novel arrangement of six and four sidelights adopted in the first-class dining saloon and reception room", in double rows, and oval lights of 22 by 17 in for the first class cabins on C Deck. Height and size of the double rows are a guess
SAL_=[*[c-171.5 for c in(3.6,5.7,33.6,35.7,46.4,48.5,56.5,58.6,66.4,68.5,81.2,83.3,110.4,112.4,15.05,19.5,23.95,94.05,98.,101.95)],-53.3,-46.9,-41.3,-34.0,-24.9,-18.8,-12.6,-6.4]
BIG_=[(d,s,y,z-w/2,w,w) for s in(1,-1) for d,z,w,ys in(('D',4.45,1.35,SAL_),('D',7.10,1.35,SAL_),('D',5.84,1.24,[c+q for c in(-335.5,-344.5,-353.5,-371.5,-380.5,-389.5) for q in(-1.4,1.4)]),('F',6.02,1.2,(-140.5,-134.5,-125.5,-113.5,-89.5,-84.05,-65.5,-59.5)),('D',5.9,1.2,(136.25,142.25,*np.arange(154.25,203.,6.))),('C',6.62,1.2,(-511.5,-498.))) for y in ys]
BIG_+=[('F',1,y,5.,1.2,1.2) for y in(-26.3,-20.3,-14.3,-8.3,.7,6.7,21.7,27.7,33.7,39.7,45.7,51.7,57.7)]+[('D',-1,y,5.09,.98,.98) for y in(-324.5,-321.5,-261.5,-258.5,-252.6,-249.3)]+[('B',-1,y,3.79,1.74,2.92) for y in(-334.3,-331.4,-328.4,-319.2,-316.3,-313.,-304.1,-300.9,-297.9)]
for d,s,y,z,w,h in BIG_: None if any((d,s,round(y)+q) in SEEN for q in(-1,0,1)) else pane_(s,y,ZD[d]+z,w,h)
mat('frond',tex='d_plank.jpg',rough=.75,bakecol=(.45,.36,.26),web=dict(k='wood',cut=7.)); mat('silk',(.78,.77,.73),.5,web=dict(k='paint',cut=7.))   # stand-in floor and walls behind the open bays: the page lets a visitor pass through these two names, so they never get into the walking map
STB={-1:Rk(-34.45,-31.45,105.05,112.65),1:Rk(32.15,35.15,104.9,112.05)}   # openings of the stairs from A Deck down to B Deck (plans/prom_wells.json)
WSC=[*np.linspace(86.4,31.9,13),*np.linspace(24.9,-100.6,29)]   # the same places as in rooms/prom.py
def swp(s,yt,yf,zt,zf,y0,zc=None):
    """the plating beside an open bay, swept down in a quarter of an oval from (yt, zt) to the rail at (yf, zf); y0: where the plain plating ends; zc: a strip hides what is above it"""
    T=np.linspace(0 if zc is None else math.asin((zt-zc)/(zt-zf)),np.pi/2,14); C=[(yf+(yt-yf)*math.cos(t),zt+(zf-zt)*math.sin(t)) for t in T]
    PR.toward('farwhite',[[(s*(BX+.01),y,z) for y in np.linspace(y0,c,4)] for c,z in C],[[(0,0)]*4]*len(C),(s,0,0)); PR.toward('farwhite',[[(s*(BX+.01),y,z),(s*(BX-.20),y,z)] for y,z in C],[[(0,0)]*2]*len(C),(0,1 if yf>yt else -1,1)); PR.toward('farwhite',[[(s*(BX-.20),y,z) for y in np.linspace(y0,c,4)] for c,z in C],[[(0,0)]*4]*len(C),(-s,0,0))
for s in(1,-1):   # A Deck: the forward screen with its 42 windows a side, open bays aft of it, with the house wall seen through them
    F=(lambda s:lambda u,v,d:(s*(BX+d),u,v))(s); e=[-102.9,*[(a+b)/2 for a,b in zip(sorted(WSC),sorted(WSC)[1:])],88.7]; swp(s,88.7,98.3,-.30,-5.90,88.7,-1.14); swp(s,-102.4,-112.,-.30,-5.90,-102.9,-1.14); swp(s,101.9,110.4,-10.60,B_z+3.6,101.5); swp(s,-341.5,-348.5,-10.60,B_z+3.6,-341.2)
    for w,a,b in zip(sorted(WSC),e,e[1:]): KEEP.add(CID[0]); [(KEEP.add(CID[0]),rect('farwhite',(lambda u,v,d:F(u,v,d)) if s>0 else (lambda u,v,d:F(-u,v,d)),*(p if s>0 else (-p[1],-p[0])),z0,z1)) for p,z0,z1 in(((a,b),-6.07,-5.70),((a,b),-2.62,.1),((a,w-1.29),-5.70,-2.62),((w+1.29,b),-5.70,-2.62))]; pane_(s,w,-5.70,2.58,3.08,-.12)
    PR.toward('farwhite',[[(s*28.,y,z) for z in(-9.5,0)] for y in np.linspace(-358.2,113.4,12)],[[(0,0)]*2]*12,(s,0,0)); [(KEEP.add(CID[0]),rect('frond',FL(A_-.02),*sorted((s*28.,s*46.)),a,b,sc=TS)) for a,b in zip(range(-360,-112,31),range(-329,-81,31))]; area('frond',[Rk(*sorted((s*28.,s*46.)),40.,113.4),STB[s]],A_-.02);   # with the stairs down to B Deck left open
    [PR.toward('farwhite',[[(s*(BX+.02),y,z) for z in(-1.14,.02)] for y in np.linspace(a,b,6)],[[(0,0)]*2]*6,(s,0,0)) for a,b in((-380.2+20.2,-102.9),(88.7,113.4))]
    for y in[107.42,98.35,*[24.23-9.07857*k for k in range(15,25)],-199.2,-201.7,*np.arange(-206.7,-353,-9.083),-359.6]: box('farwhite',*sorted((s*(BX-.44),s*(BX-.03))),y-.16,y+.16,-6.07,-1.1)
    [PR.toward('hull',[[(s*(BX+.03),y,z) for z in(z0,z1)] for y in(y0,y1)],[[(0,0)]*2]*2,(s,0,0)) for y0,y1,z0,z1 in((89.,91.,A_+.52,A_+1.46),(104.5,107.2,B_z+.5,B_z+1.7))]   # two small openings at the foot of the bulwarks (Stuart); what they are for is not known, to port as mirror
    for y in(110.42,116.47,-355.06,-364.14,-373.22,-379.28): box('farwhite',*sorted((s*(BX-.40),s*(BX-.04))),y-.16,y+.16,B_z+3.6,-10.5)   # B Deck
    CW=[(BX-.2,88.1),(43.,89.56),(39.8,91.1),(35.6,91.2),(28.,91.3)]; PR.toward('farwhite',[[(s*x,y,z) for z in(A_,-6.4,-3.2,-.02)] for x,y in CW],[[(0,0)]*4]*5,(0,1,0))   # the weather wall across the deck (rooms/prom.py), with its window and the open doorway
    for x0,y0,x1,y1,z0,z1 in((44.35,88.95,41.65,90.22,A_+3.8,A_+6.88),(38.,91.2,35.,91.28,A_+.05,A_+6.7)): PR.toward('frond' if z0<A_+1 else 'glass',[[(s*x0,y0+.05,z) for z in(z0,z1)],[(s*x1,y1+.05,z) for z in(z0,z1)]],[[(0,0)]*2]*2,(0,1,0))
    for y in(-335.3,*np.linspace(-331.04,-262.14,16)): pane_(s,y,B_z+4.1,2.3,2.95) if s>0 else None   # Café Parisien
    for y in(-349.1,-353.5,-357.9,-362.2,-380.,-384.3,-388.7,-393.1,-397.3,-401.4,-405.6,-409.7): pane_(s,y,C_+4.8,2.4,2.8)   # second class promenade
    PR.toward('farwhite',[[(s*32.2,y,z) for z in(B_z,A_)] for y in(-380.2,-339.4)],[[(0,0)]*2]*2,(s,0,0)); 
    # what shows through the open bays of B Deck while the promenades (rooms/promb.py) are not drawn: house wall, floor, underside, wall across, inner face of the side; all of it just behind the faces that room has
    for a,b,x,ye,o in((-380.2,-341.2,28.,-339.4,-1),(101.5,124.,30.5,100.5,1)):
        lo,hi=min(b if o>0 else a,ye),max(b if o>0 else a,ye); q=lambda f,n:PR.toward('silk',f,[[(0,0)]*len(f[0])]*len(f),n)
        q([[(s*x,y,z) for z in np.linspace(B_z,A_,4)] for y in np.linspace(lo,hi,9)],(s,0,0)); q([[(X,ye,z) for z in np.linspace(B_z,A_,4)] for X in np.linspace(s*x,s*BX,6)],(0,o,0)); area('silk',[Rk(*sorted((s*x,s*BX)),lo,hi)]+([STB[s]] if o>0 else []),A_-.23,up=False); q([[(s*(BX-.06),y,z) for z in(B_z,B_z+3.6)] for y in np.linspace(a,b,4)],(-s,0,0))
        KEEP.add(CID[0]); rect('frond',FL(B_z-.02),*sorted((s*x,s*(BX-.05))),lo,hi,sc=TS); box('farwhite',*sorted((s*(BX-.30),s*(BX+.05))),a,b,B_z+3.56,B_z+3.70)
    PR.toward('farwhite',[[(s*(BX-.06),y,z) for z in(A_,-6.07)] for y in(60.,74.,88.,101.,113.4)],[[(0,0)]*2]*5,(-s,0,0))   # inner face of the A Deck screen near its open end
    for w,a,b in zip(sorted(WSC),e,e[1:]):
        if w>60: [(KEEP.add(CID[0]),rect('farwhite',(lambda u,v,d:F(-u,v,d-.06)) if s>0 else (lambda u,v,d:F(u,v,d-.06)),*((-p[1],-p[0]) if s>0 else p),z0,z1)) for p,z0,z1 in(((a,b),-6.07,-5.70),((a,b),-2.62,.0),((a,w-1.29),-5.70,-2.62),((w+1.29,b),-5.70,-2.62))]
# ---- After dark, and seen from outside, the page draws none of the neighbouring rooms. What this deck looks into is closed here in plain form, always a little behind the faces those rooms have, under names that never enter the walking map
def pf(m,P,n): PR.toward(m,[P[:2],[P[3],P[2]]],[[(0,0)]*2]*2,n)
def hollow(x0,x1,y0,y1,z0,z1,open_):
    """inside of a dark room: floor, ceiling and the walls but for those named in open_ (E W N S)"""
    KEEP.add(CID[0]); rect('frond',FL(z0),x0,x1,y0,y1,sc=TS); pf('silk',[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],(0,0,-1))
    for k,P,n in(('W',[(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)],(1,0,0)),('E',[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],(-1,0,0)),('S',[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],(0,1,0)),('N',[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],(0,-1,0))):
        if k not in open_: pf('silk',P,n)
hollow(-22.2,-9.86,27.5,98.97,-.03,8.55,'E')                      # passage and cabins to port behind the wheelhouse (rooms/officers.py)
STA=HW['STA']; Z1=-.10; EY=-358.21; ES=-368.06                                     # after end of A Deck (rooms/prom.py): two bays, between them the fan house with its flat after wall
rect('frond',FL(A_-.02),-32.4,32.4,YA2-.3,EY+.3,sc=TS); KEEP.add(CID[0]-1); pf('silk',[(-32.4,YA2-.3,Z1),(32.4,YA2-.3,Z1),(32.4,EY,Z1),(-32.4,EY,Z1)],(0,0,-1)); pf('silk',[(-15.31,ES,A_),(15.31,ES,A_),(15.31,ES,Z1),(-15.31,ES,Z1)],(0,-1,0))
AW=lambda u,v,d:(u,ES-.01-d,A_+v)
for x,z0,w,h in((12.6,2.,1.6,5.33),(-12.6,2.,1.6,5.33),*[(x,5.6,1.5,1.4) for x in(-9.6,-7.2,-4.8,7.6,9.9)]): pf('glass',[AW(x-w/2,z0,0),AW(x+w/2,z0,0),AW(x+w/2,z0+h,0),AW(x-w/2,z0+h,0)],(0,-1,0))
for s in(1,-1):
    pf('silk',[(s*15.31,ES,A_),(s*15.31,EY,A_),(s*15.31,EY,Z1),(s*15.31,ES,Z1)],(s,0,0)); [pf('silk',[(s*a,EY,A_+z0),(s*b,EY,A_+z0),(s*b,EY,Z1),(s*a,EY,Z1)],(0,-1,0)) for a,b,z0 in((15.31,17.,0),(17.,25.6,7.3),(25.6,32.31,0))]
    pf('glass',[(s*27.4,EY-.01,A_+.75),(s*30.4,EY-.01,A_+.75),(s*30.4,EY-.01,A_+7.45),(s*27.4,EY-.01,A_+7.45)],(0,-1,0)); pf('silk',[(s*32.31,EY,A_),(s*32.31,-327.75,A_),(s*32.31,-327.75,Z1),(s*32.31,EY,Z1)],(s,0,0)); pf('silk',[(s*28.,-327.75,A_),(s*32.31,-327.75,A_),(s*32.31,-327.75,Z1),(s*28.,-327.75,Z1)],(0,1,0))
    hollow(*sorted((s*11.5,s*35.)),EY,-325.,A_-.06,-.15,'S')        # the two verandahs
    [box('silk',s*x-.07,s*x+.07,y-.07,y+.07,A_,Z1,skip='-z,+z') for x,y in((31.4,YA2+.7),(21.6,YA2+.7),(9.4,YA2+.7),(31.4,-360.4))]
    for y,w,z0,z1,x in[(y,3.28,3.87,8.07,28.) for y in(-106.5,-119.,-123.5,-140.5,-145.1,-157.8)]+[(y,2.5,2.,7.33,28.) for y in(-234.6,-243.6)]+[(y,2.5,3.2,8.06,28.) for y in(-269.6,-286.4,-303.,-319.6)]+[(y,4.5,3.2,8.06,28.) for y in(-275.,-280.9,-308.3,-314.3)]+[(y,w,.75,7.45,32.31) for y,w in((-333.8,3.),(-339.1,4.2),(-344.6,4.2),(-350.1,3.))]:   # windows of lounge, entrance, smoking room and verandahs
        X=s*(x+.012); pf('glass',[(X,y-w/2,A_+z0),(X,y+w/2,A_+z0),(X,y+w/2,A_+z1),(X,y-w/2,A_+z1)],(s,0,0))
    area('silk',[Rk(*sorted((s*28.,s*46.2)),-360.,-112.)],Z1,up=False); area('silk',[Rk(*sorted((s*28.,s*46.2)),40.,113.4),Rk(*STA[s])],Z1,up=False)
    # the stairs beside the bridge, down to A Deck: lean copies inside the treads, strings and rails which the promenade has
    x0,x1,y0,y1=STA[s]; W,L,xc=x1-x0,y1-y0,(x0+x1)/2; R_=9.5; a=max(0.,L-R_/3); N_=round(R_/.75); at=lambda z:a+(L-.32-a)*z/R_; xi=W/2-.25; tr=lambda x,y,z:(xc-x,y1-y,A_+z)
    for i in range(1,N_): z=i*R_/N_; y=at(z); KEEP.add(CID[0]); box('frond',xc-xi,xc+xi,y1-(y+.26),y1-(y-.28),A_+z-.095,A_+z-.02)
    for q in(-1,1):
        for x,n in((xi+.05,-q),(xi+.10,q)): pf('silk',[tr(q*x,at(0)-.24,0),tr(q*x,at(0)+.24,0),tr(q*x,at(R_)+.24,R_-.03),tr(q*x,at(R_)-.24,R_-.03)],(n,0,0))
        x=q*(W/2-.025); tube('silk',[tr(x,at(2.1)-.98,2.1),tr(x,L-.12,R_+2.94)],.035,6); tube('silk',[tr(x,L+.10,R_),tr(x,L+.10,R_+3.)],.025,6)
# ---- small helpers for these decks
def floor_(y0,y1,z,m='pitchplank',f=lambda y:hw(y),n=None):
    ys=np.linspace(y0,y1,n or max(1,round((y1-y0)/8))+1)
    for a,b in zip(ys,ys[1:]):
        A,B2=f(a)-.05,f(b)-.05; k=max(1,math.ceil(max(A,B2)*2/24)); [(KEEP.add(CID[0]),quad(m,[(-A+2*A*i/k,a,z),(-A+2*A*(i+1)/k,a,z),(-B2+2*B2*(i+1)/k,b,z),(-B2+2*B2*i/k,b,z)],[((-A+2*A*i/k)/TS[0],a/TS[1]),((-A+2*A*(i+1)/k)/TS[0],a/TS[1]),((-B2+2*B2*(i+1)/k)/TS[0],b/TS[1]),((-B2+2*B2*i/k)/TS[0],b/TS[1])])) for i in range(k)]
def under(x0,x1,y0,y1,z,ys=(),X=None):
    """white underside of the deck above, with its beams"""
    n=max(1,round((x1-x0)/16)); e=np.linspace(x0,x1,n+1); [PR.toward('head',[[(a,y0,z-.30),(b,y0,z-.30)],[(a,y1,z-.30),(b,y1,z-.30)]],[[(a/6.055,y0/6.055),(b/6.055,y0/6.055)],[(a/6.055,y1/6.055),(b/6.055,y1/6.055)]],(0,0,-1)) for a,b in zip(e,e[1:])]
    beams(ys,z,(lambda y:(x0,x1)) if X is None else X)
def beams(ys,z,X):
    for y in ys:
        a,b=X(y); m=max(1,round((b-a)/3.2)); pr=[(0,-.31),(0,-1.13),(-.29,-1.13),(-.29,-1.085),(-.05,-1.085),(-.05,-.31)]; q=np.linspace(a,b,m+1); grid('beam',[[(x,y+d,z+v) for d,v in pr] for x in q],[[(x/4,j*.1) for j in range(6)] for x in q])
def wallh(p,q,z,h,win=(),doors=(),m='white',to=None):
    """house wall on a lower deck: win = [(place, kind)] real windows, doors = [(place, w, h, space)] ways into rooms"""
    F0,L=LN(p,q); F=lambda u,v,d:F0(u,v+z,d); H=[(u-w/2,u+w/2,-1.,dh) for u,w,dh,to in doors]+[(u-CW[k][0]/2,u+CW[k][0]/2,CW[k][1],CW[k][1]+CW[k][2]) for u,k in win]; n=max(1,round(L/24)); e=np.linspace(0,L,n+1); [wallr(m,F,a,b,0,h,[(max(x0,a),min(x1,b),c,d) for x0,x1,c,d in H if x1>a and x0<b],sc=(8,10)) for a,b in zip(e,e[1:])]
    x=[0.]+[v for h_ in sorted(H) if h_[2]<0 for v in(h_[0]-.24,h_[1]+.24)]+[L]; [slab('paint',F,a,b,0,.35,0,.05) for a,b in zip(x[::2],x[1::2]) if b-a>.05]
    [on(k,F,u) for u,k in win]
    for u,w,dh,to in doors: opening(F,u-w/2,u+w/2,dh); way(F,u,w,dh,to); slab('brass',F,u-w/2,u+w/2,.0,.04,-.35,.02)
    return F
def great(F,w,z0,h,far=False,r=.80,nx=8,nz=4):
    """great window with round upper corners, 8 by 4 panes: after wall of the second class smoking room, as the photograph RMG G10778 shows it from inside on Olympic"""
    a,z1=w/2,z0+h; t=np.linspace(0,math.pi/2,4 if far else 9); P=[(-a,z0),(a,z0)]+[(a-r+r*math.cos(v),z1-r+r*math.sin(v)) for v in t]+[(-a+r-r*math.sin(v),z1-r+r*math.cos(v)) for v in t]
    for k in(1,-1): c0=CID[0]; A=[(k*(a-r+r*math.cos(v)),z1-r+r*math.sin(v)) for v in t]; G_=[[F(k*a,z1,0)]*len(A),[F(u,v,0) for u,v in A]]; PR.toward('white',G_,[[(q[0]/8,q[2]/10) for q in g] for g in G_],np.subtract(F(0,0,1.),F(0,0,0)))
    poly('glass',F,P,-.15); ring('teakv',F,P,[(0,-.055),(.02,-.04),(.10,-.04),(.125,-.065),(.13,-.15)] if not far else [(0,-.05),(.13,-.05),(.13,-.15)]); ring('paint',F,P,[(0,0),(0,-.06)]); b=.024
    top=lambda u:z1 if abs(u)<=a-r else z1-r+math.sqrt(max(0,r*r-(abs(u)-a+r)**2)); lim=lambda v:0 if v<=z1-r else r-math.sqrt(max(0,r*r-(v-z1+r)**2))
    for i in range(1,nx): u=-a+w*i/nx; slab('teakv',F,u-b,u+b,z0,top(u)-.02,-.15,-.075)
    for q in(.20,.50,.815): v=z0+h*q; slab('teakv',F,-a+lim(v)+.02,a-lim(v)-.02,v-b,v+b,-.15,-.079)
    if not far: ring('paint',F,P,[(-.17,0),(-.17,.045),(-.12,.075),(-.03,.075),(.0,.04),(0,-.04)]); slab('paint',F,-a-.22,a+.22,z0-.13,z0-.03,0,.12)
CW=dict(cwA=(2.05,3.,4.3),cwB=(1.75,3.8,2.92),cwT=(4.2,3.36,3.04),cwG=(6.,3.30,3.20))   # cwT, cwG: twin window and great window of the second class smoking room
for k,(w,z0,h) in CW.items(): f=PR.twin if k=='cwT' else great if k=='cwG' else PR.wcab; SHOW(k); f(LF,w,z0,h); SHOW(k,1); f(LF,w,z0,h,True)
SHOW('pil')   # white pillar under a deck, 8.4 ft
lathe('paint',[(.20,0),(.20,.12),(.14,.2),(.14,8.2),(.22,8.34),(.22,8.42)],(0,0,0),10); MAIN(); solid('pil',[(-.2,.2,-.2,.2,0,8.4)])
RL=dict(h=3.6,bars=(.95,1.55,2.15,2.75),cap=1,gap=4.6); RW=dict(h=3.6,bars=(.95,1.8,2.7),gap=5.2)   # with a teak hand rail where passengers walk; plain iron one elsewhere
# ================= A Deck, forward end under the bridge
FA=[(BX,113.4),(BX,124.),(45.3,125.3)]; area('plank',[Rk(-BX+.05,BX-.05,113.4,124.)],A_); quad('plank',[(-BX+.05,124,A_),(BX-.05,124,A_),(45.2,125.25,A_),(-45.2,125.25,A_)],[(x/TS[0],y/TS[1]) for x,y in((-BX,124),(BX,124),(45.2,125.25),(-45.2,125.25))])
bulwark(FA+[(-x,y) for x,y in FA[::-1]],A_,3.6); wallh((31.,113.5),(-31.,113.5),A_,9.3,[(31-x,'cwA') for x in(24.8,19.2,12.,8.45,3.7,-3.7,-8.45,-12.,-19.2,-24.8)]); [put('lampo',*face(lambda u,v,d:(u,113.5+d,v),x,A_)) for x in(-22.,-6.08,6.08,22.)]
xe=[-BX,-40.6,-35,-30.7,-28,-24,-21,-17,-15,0,15,17,21,24,28,30.7,35,40.6,BX]
for a,b in zip(xe,xe[1:]): PR.toward('head',[[(a,113.4,-.30),(b,113.4,-.30)],[(a,nose(a),-.30),(b,nose(b),-.30)]],[[(a/6.055,0),(b/6.055,0)],[(a/6.055,(nose(a)-113.4)/6.055),(b/6.055,(nose(b)-113.4)/6.055)]],(0,0,-1))
for y in(115.06,118.09,121.12,124.14): m=max(x for x in np.linspace(0,BX,400) if nose(x)>=y+.2); beams((y,),0.,lambda y,m=m:(-m,m))
plating([(x,nose(x)) for x in xe[::-1]],-1.14,-.02); [put('pil',x,min(nose(x),124.4)-.7,A_) for x in(-44.6,-36.,-9.25,0.,9.25,36.,44.6)]
for s in(1,-1): way(WY(113.4,1),s*38.6,15.2,9.2,'prom',A_,'open')
seat(-15.5,114.9,(0,1),A_); seat(15.5,114.9,(0,1),A_)
# ================= B Deck, open strip before the front of the house
quad('plank',[(-46.2,124.4,B_z),(46.2,124.4,B_z),(45.8,133.2,B_z),(-45.8,133.2,B_z)],[(x/TS[0],y/TS[1]) for x,y in((-46.2,124.4),(46.2,124.4),(45.8,133.2),(-45.8,133.2))]); XG=-11.78
bulwark([(46.2,124.6),(45.8,133.2),(XG+1.6,133.2)],B_z,3.6,gap=5.4); bulwark([(XG-1.6,133.2),(-45.8,133.2),(-46.2,124.6)],B_z,3.6,gap=5.4)
wallh((31.6,124.4),(-31.6,124.4),B_z,9.,[(31.6-x,'cwB') for x in(26.3,18.1,6.3,-6.3,-18.1,-26.3)],[(31.6-x,3.6,6.5,'deckB1') for x in(12.45,-12.45)]); [put('lampo',*face(lambda u,v,d:(u,124.4+d,v),x,B_z)) for x in(-22.2,-9.4,9.4,22.2)]
PR.toward('white',[[(x,125.3,z) for z in(A_-1.14,A_)] for x in(-45.3,45.3)],[[(0,0)]*2]*2,(0,1,0)); under(-46.,46.,124.4,125.3,A_)
for s in(1,-1): way(WY(124.5,1),s*38.9,14.5,8.7,'promb',B_z,'open')
# ================= forward well deck
steps(XG,133.3,0,-1,w=3.,n=12,H=9.,z0=C_,g=.48); 
floor_(133.2,191.6,C_,f=lambda y:hw(y,C_)); PR.toward('white',[[(k*(hw(133.2,z)-.2),133.2,z) for z in(C_,B_z+.2)] for k in np.linspace(-1.,1.,5)],[[(x/8,z/10) for z in(C_,B_z)] for x in np.linspace(-45.,45.,5)],(0,1,0)); [put('port',*face(lambda u,v,d:(u,133.2+d,v),x,C_)) for x in(-38.5,-31,-24,-5.5,5.5,24,31,38.5)]; [put('lampo',*face(lambda u,v,d:(u,133.2+d,v),x,C_)) for x in(-18.,18.)]
def wellside(ys,z=C_,h=4.3):
    """bulwark of a well deck: lower band in the brown of the masts"""
    for s in(1,-1):
        P=[(s*hw(y,z+2.),y) for y in ys]; P=P if s>0 else P[::-1]; [PR.toward(m,[[(s*(hw(y,z+v)-.12),y,z+v) for v in(a,b)] for y in ys],[[(y/8,v/10) for v in(a,b)] for y in ys],(-s,0,0)) for m,a,b in(('white',1.7,h-.1),('buffp',0,1.7))]; sweep('paint',[(*p,z+h) for p in P],CAPR)
        P=[(s*(min(hw(y,z),hw(y,z+2.))-.05),y) for y in ys]; P=P if s>0 else P[::-1]
        for p,q in zip(P,P[1:]): F,L=LN(q,p); n=max(1,int(L/6)); [put('bst',*face(F,L*(k+.5)/n,z,.12)) for k in range(n)]
wellside([133.2,140,150,160,170,180,186.2])
def swoop(yc,d,zt,zb,l,h):
    """plating that sweeps down from the deck above to the bulwark of the well deck"""
    T=np.linspace(0,1,9); c=[(yc+d*l*t,zb+(zt-zb)*(1-math.sin(t*np.pi/2))) for t in T]
    for s in(1,-1):
        for o,v in((0,s),(-.12,-s)): PR.toward('farwhite',[[(s*(hw(y,z_)+o),y,z_) for z_ in(z,-18.5 if z>-18.45>zb else (z+zb)/2,zb if o==0 else zb-.4)] for y,z in c],[[(0,0)]*3]*9,(v,0,0))
        PR.toward('paint',[[(s*(hw(y,z)+.05),y,z),(s*(hw(y,z)-.17),y,z)] for y,z in c],[[(0,0)]*2]*9,(0,d,1))
swoop(133.2,1,B_z+3.6,C_+4.3,11.,0); swoop(186.2,-1,B_z,C_+4.3,6.,0)
def hatch(x0,x1,y0,y1,z,h):
    """cargo hatch: coaming, canvas cover with battens and wedges"""
    box('paint',x0,x1,y0,y1,z,z+h,skip='-z,+z'); box('canvas',x0-.12,x1+.12,y0-.12,y1+.12,z+h-.35,z+h+.18,skip='-z'); [box('iron',*k,z+h-.42,z+h-.30) for k in((x0-.2,x1+.2,y0-.2,y0-.10),(x0-.2,x1+.2,y1+.10,y1+.2),(x0-.2,x0-.10,y0-.2,y1+.2),(x1+.10,x1+.2,y0-.2,y1+.2))]
    [box('canvas',x0-.05,x1+.05,y-.18,y+.18,z+h+.18,z+h+.24,skip='-z') for y in np.arange(y0+2.2,y1-1,2.6)]; [box('teakw',x-.10,x+.10,y-.30,y+.30,z+h-.60,z+h-.42) for y in(y0-.12,y1+.12) for x in np.arange(x0+1,x1,2.)]
hatch(-9.9,10.1,170.,186.,C_,3.2); hatch(-9.9,10.1,148.6,160.3,C_,3.2); [put('winch',x,143.,C_,90.) for x in(-4.2,3.8)]
SHOW('crane')
def crane(lf=26.):
    """electric cargo crane: big round drum with rungs, canvas over the machinery, jib to +x"""
    n=22; lathe('farwhite',[(2.75,0),(2.75,.3),(2.55,.35),(2.55,5.1),(2.8,5.2),(2.8,5.5),(2.2,5.6),(0,5.6)],(0,0,0),n); [tube('paint',[(-.6,-2.5,z),(-.6,-2.85,z),(.6,-2.85,z),(.6,-2.5,z)],.05,5) for z in np.arange(.9,5.2,.9)]; C=[(2.1,0),(2.3,1.),(2.1,3.),(1.4,4.2),(.6,4.8),(0,4.9)]; lathe('canvas',C,(-.3,0,5.6),16); hd=np.array((lf,0,17.))
    [tube('paint',[(1.6,o,7.2),(lf*.5,o*.75,11.9),hd+(0,o*.25,0)],[.26,.30,.2],6) for o in(-1.3,1.3)]; [tube('paint',[(1.6+(lf-1.6)*t,1.3*(1-.75*t),7.2+9.8*t),(1.6+(lf-1.6)*(t+.12),-1.3*(1-.75*t),7.2+9.8*(t+.12))],.07,4,cap=False) for t in np.arange(.05,.85,.14)]; wire((-.2,0,10.6),hd,.07,1); wire((-.2,.4,10.4),(lf*.55,0,12.4),.05,1); lathe('steelg',[(0,-.55),(.55,-.4),(.55,.4),(0,.55)],hd,8); wire(hd,hd-(0,0,6.),.06,1); lathe('iron',[(0,-.45),(.30,-.36),(.42,0),(.30,.36),(0,.45)],hd-(0,0,6.4),10); q=hd-(0,0,7.5); tube('iron',[hd-(0,0,6.8),q+(0,0,.25)]+[q+(.27*math.sin(t),0,.27*math.cos(t)-.02) for t in np.linspace(.3,4.4,9)],.075,6)
crane(); SHOW('crane',1); lathe('farwhite',[(2.6,0),(2.6,5.4),(0,5.5)],(0,0,0),10); lathe('canvas',[(2.2,0),(1.4,4.),(0,4.9)],(-.3,0,5.6),8); [tube('paint',[(1.6,o,7.2),(26.,o*.25,17.)],.26,4,cap=False) for o in(-1.3,1.3)]; MAIN(); solid('crane',[(-2.7,2.7,-2.7,2.7,0,10.)])
for x,y,z,a in((-23,142,C_,68),(23,142,C_,112),(-37.8,-372.5,A_,-62),(37.8,-372.5,A_,-118),(-25.4,-421.4,C_,-75),(25.6,-421.4,C_,-105),(-24.3,-483.,B_z,78),(25.1,-482.,B_z,102)): put('crane',x,y,z,a)
# houses under the break of the forecastle
Q=[(-38.9,186.4),(-15.,186.4),(-15.,191.6),(-7.5,191.6),(-7.5,188.5),(7.5,188.5),(7.5,191.6),(15.4,191.6),(15.4,186.4),(38.9,186.4)]
FF=[wallh(Q[0],Q[1],C_,8.7,doors=[(38.9-29.48,2.45,6.5,'deckC1')]),wallh(Q[1],Q[2],C_,8.7,doors=[(189.5-186.4,2.45,6.5,'stair3')]),wallh(Q[2],Q[3],C_,8.7,doors=[(15-10.7,2.45,6.5,'deckC1')]),wallh(Q[3],Q[4],C_,8.7),wallh(Q[4],Q[5],C_,8.7),wallh(Q[5],Q[6],C_,8.7),wallh(Q[6],Q[7],C_,8.7,doors=[(10.2-7.5,2.45,6.5,'deckC1')]),wallh(Q[7],Q[8],C_,8.7,doors=[(191.6-189.46,2.45,6.5,'stair3')]),wallh(Q[8],Q[9],C_,8.7)]
[steeldoor(FF[i],u) for i,u in((0,38.9-36.4),(8,27.05-15.4),(8,31.59-15.4),(4,7.5+4.09),(4,7.5-4.81))]; [on('port',FF[i],u) for i,u in((0,4.9),(0,14.),(8,6.5),(8,20.5),(4,7.5))]; [on('lampo',FF[i],u) for i,u in((4,2.6-.7),(0,11.8),(8,9.),(2,1.6),(6,6.2))]
under(-38.4,38.4,186.2,191.6,B_z,(188.2,191.2),lambda y:(-38.,38.)); PR.toward('white',[[(x,186.2,z) for z in(B_z-1.14,B_z+.05)] for x in(-40.4,40.4)],[[(0,0)]*2]*2,(0,-1,0))
[PR.toward('farwhite',[[(s*(hw(y,z)-.05),y,z) for z in(C_,B_z)] for y in(186.2,191.6)],[[(0,0)]*2]*2,(-s,0,0)) for s in(1,-1)]
for x in(-17.58,17.25): steps(x,186.1,0,1,w=2.9,n=12,H=9.,z0=C_,g=.46)
# ================= forecastle
floor_(186.2,312.2,B_z,f=lambda y:hw(y),n=18); railgap([(-hw(186.5)+.3,186.5),(hw(186.5)-.3,186.5)],B_z,[(-17.58,186.5),(17.25,186.5)],**RW)
for s in(1,-1):
    P=[(s*(hw(y)-.3),y) for y in(186.5,198,213,226,238,254,272,283,292,299.5)]; rail(P,B_z,**RW); PW=[(37.8*s,197.5),(7.1*s,226.3)]; PR.toward('paint',[[(*p,B_z+z) for z in(0,3.4)] for p in PW],[[(0,0)]*2]*2,(0,1,0)); PR.toward('paint',[[(p[0],p[1]-.12,B_z+z) for z in(0,3.4)] for p in PW],[[(0,0)]*2]*2,(0,-1,0)); tube('paint',[(p[0],p[1]-.06,B_z+3.42) for p in PW],.16,6); 
    for t in np.linspace(.08,.92,7): x,y=np.array(PW[0])+(np.array(PW[1])-PW[0])*t; [PR.toward('paint',[[(x,y-.1,B_z),(x,y-.1,B_z+3.1)],[(x,y-1.7,B_z),(x,y-.35,B_z+3.1)]],[[(0,0)]*2]*2,(v,0,0)) for v in(1,-1)]
    for k,(a,b) in enumerate(zip([299.5,303,306.5,309.5,312.2],[303,306.5,309.5,312.2])): pp=[(s*hw(a),a),(s*hw(b),b)]; plating(pp if s>0 else pp[::-1],B_z,B_z+3.5,'farwhite')   # solid bulwark round the stem
hatch(-7.,7.,226.4,237.8,B_z,2.4); box('iron',-9.2,9.2,188.4,199.,B_z,B_z+.10,skip='-z'); box('iron',-4.4,4.4,214.,226.3,B_z,B_z+.10,skip='-z')
SHOW('swinch')
def steamwinch():
    """steam cargo winch: two cylinders, crank shaft with warping ends, main barrel"""
    box('iron',-1.7,1.7,-3.6,3.4,0,.45); K=[(math.cos(a),math.sin(a)) for a in np.linspace(0,2*np.pi,15)]; g=lambda x0,x1,r,y,z,m:(grid(m,[[(x,y+p*r,z+q*r) for x in(x0,x1)] for p,q in K],[[(0,0)]*2]*15),[add(m,[(x,y+p*r,z+q*r) for p,q in K[:-1]],[tuple(range(14))],[[(0,0)]*14]) for x in(x0,x1)])
    [box('iron',s*2.-.12,s*2.+.12,-1.6,3.2,.45,2.6) for s in(-1,1)]; g(-1.8,1.8,.62,1.7,1.9,'steelg'); g(-2.05,-1.75,1.35,1.7,1.9,'iron'); g(-3.1,3.1,.18,-.4,2.1,'steelg'); [g(*sorted((s*2.3,s*3.1)),.48,-.4,2.1,'iron') for s in(-1,1)]; [(tube('iron',[(s*1.45,-3.5,1.3),(s*1.45,-1.7,1.6)],.48,10),tube('steelg',[(s*1.45,-1.7,1.6),(s*1.45,-.5,2.05)],.10,6)) for s in(-1,1)]
steamwinch(); MAIN(); solid('swinch',[(-3.1,3.1,-3.6,3.4,0,3.2)]); put('swinch',-4.6,193.6,B_z+.1,-90.); put('swinch',4.6,193.6,B_z+.1,-90.); put('swinch',.2,220.4,B_z+.1,-90.)
SHOW('caps'); lathe('hull',[(1.75,0),(1.75,.35),(1.1,.6),(.86,1.4),(.95,2.6),(1.35,3.1),(1.45,3.3),(1.2,3.6),(0,3.7)],(0,0,0),18); [box('hull',1.0*math.cos(a)-.1,1.0*math.cos(a)+.1,1.0*math.sin(a)-.1,1.0*math.sin(a)+.1,.7,2.8) for a in np.arange(0,6.28,np.pi/3)]; SHOW('boll'); box('hull',-.95,.95,-2.6,2.6,0,.14); [lathe('hull',[(0,0),(.75,0),(.62,.3),(.62,2.),(.85,2.3),(.85,2.6),(0,2.7)],(0,q,.1),12) for q in(-1.5,1.5)]
SHOW('cowlb'); cowl(7.,1.2,'farwhite'); MAIN(); solid('caps',[(-1.4,1.4,-1.4,1.4,0,3.7)]); solid('boll',[(-.9,.9,-2.5,2.5,0,2.7)]); solid('cowlb',[(-.8,.8,-.8,.8,0,6.)])
[put('caps',x,y,B_z) for x,y in((-12.6,243.2),(12.6,243.2),(-8.5,270.2),(7.3,270.2),(-22.,-527.3),(21.5,-528.2),(-14.3,-554.9),(14.1,-555.5))]
for y in(205,219,249,262,-492,-517,-548):
    for s in(1,-1): dy=.5; t=math.degrees(math.atan2(hw(y+dy)-hw(y-dy),2*dy)); put('boll',s*(hw(y)-3.4),y,B_z,-t*s)
[put('cowlb',x,y,B_z,d) for x,y,d in((-12.5,205.,90),(12.5,205.,90),(-14.,232.,90),(14.,232.,90),(3.6,243.,90),(-17.5,-488.,90),(17.5,-488.,90),(-11.,-512.,90),(11.,-512.,90),(0.,-523.5,90))]
skylight(-2.2,2.2,203.2,209.,B_z,1.5,.8,4,'farwhite')   # Titanic had a skylight here where Olympic had a bent vent
for s in(1,-1):   # cable holders, brake gear, anchor cables with their compressors
    x=-5.1 if s<0 else 4.1; box('iron',x-3.4,x+3.4,252.2,259.8,B_z,B_z+.12,skip='-z'); lathe('hull',[(2.2,0),(2.2,.5),(1.35,.9),(1.35,2.1),(2.1,2.5),(2.1,2.9),(1.,3.1),(1.,3.6),(0,3.7)],(x,255.3,B_z+.1),18); lathe('steelg',[(.5,0),(.5,2.6),(.9,2.7),(.9,2.85),(0,2.9)],(x+s*.2,259.,B_z+.1),10)
    for i,y in enumerate(np.arange(258.2,290.6,1.05)):   # studded links, every other one on edge
        a=(1 if i%2 else 0); u=x+(s*4.6-x)*(y-258.2)/32.4; q=[(u+.42*math.cos(t)*(1-a),y+.68*math.sin(t),B_z+.55+.42*math.cos(t)*a) for t in np.linspace(0,2*np.pi,9)]; tube('hull',q,.15,5,cap=False)
    box('hull',x+(s*4.6-x)*.45-1.,x+(s*4.6-x)*.45+1.,271.6,274.4,B_z,B_z+.35,skip='-z'); lathe('hull',[(1.05,0),(1.05,.5),(.7,.62),(.7,.1)],(s*4.7,291.4,B_z),14); 
box('iron',-1.4,1.4,288.2,291.2,B_z,B_z+.35,skip='-z'); lathe('farwhite',[(1.1,0),(1.1,.6),(.62,1.),(.55,8.6),(.7,9.),(0,9.2)],(0,289.7,B_z+.3),14); hd=np.array((0,301.6,B_z+13.2)); [tube('farwhite',[(o,290.2,B_z+2.),hd+(o*.2,0,0)],.28,6) for o in(-.8,.8)]; wire((0,289.7,B_z+9.4),hd,.09,1); wire(hd,hd-(0,.2,9.),.07,1)   # crane for the spare anchor
PR.toward('iron',[[(-hw(y)*.72,y,B_z+.04),(hw(y)*.72,y,B_z+.04)] for y in(293.4,299,304.6)],[[(0,0)]*2]*3,(0,0,1)); tube('hull',[(0,294.6,B_z+.9),(0,303.4,B_z+.9)],.5,8); [tube('hull',[(0,303.,B_z+.9),(s*2.1,301.6,B_z+1.),(s*2.9,298.4,B_z+1.3)],[.62,.55,.2],8) for s in(1,-1)]; tube('hull',[(-1.9,295.,B_z+.9),(1.9,295.,B_z+.9)],.24,6)   # the centre anchor in its bed
tube('farwhite',[(0,310.2,B_z),(0,310.8,B_z+13.)],[.16,.09],8)   # jackstaff
# ================= after end of A Deck
A2=[(32.5,-380.2),(46.25,-380.2),(46.25,-360.),(32.,-360.),(32.,YA2),(-32.,YA2),(-32.,-360.),(-46.25,-360.),(-46.25,-380.2),(-32.5,-380.2),(-32.5,-389.3),(-25.6,-389.3),(-25.6,-402.),(-10.,-402.),(-10.,-425.5),(10.,-425.5),(10.,-402.),(25.6,-402.),(25.6,-389.3),(32.5,-389.3)]   # its after edge lies on the walls of the house below, bar and lavatory included
area('plank',[A2],A_); [bulwark([(s*BX,-380.2),(s*BX,-360.)] if s>0 else [(s*BX,-360.),(s*BX,-380.2)],A_,3.6,outer=False) for s in(1,-1)]
EDG=[(-46.2,-380.),(-32.3,-380.),(-32.3,-389.1),(-25.4,-389.1),(-25.4,-401.8),(-9.8,-401.8),(-9.8,-425.3),(9.8,-425.3),(9.8,-401.8),(25.4,-401.8),(25.4,-389.1),(32.3,-389.1),(32.3,-380.),(46.2,-380.)]
LAB=[(-21.75,-401.8,1.),(22.15,-401.8,1.)]; railgap(EDG,A_,LAB,**RL); [steps(x,-402.1,0,1,w=1.8,n=11,H=9.,z0=B_z,g=.2,m='iron') for x in(-21.75,22.15)]
for p,q in zip([(-46.25,-380.2),(-32.5,-380.2),(-32.5,-389.3),(-25.6,-389.3),(-25.6,-402.),(-10.,-402.),(-10.,-425.5),(10.,-425.5),(10.,-402.),(25.6,-402.),(25.6,-389.3),(32.5,-389.3),(32.5,-380.2)],[(-32.5,-380.2),(-32.5,-389.3),(-25.6,-389.3),(-25.6,-402.),(-10.,-402.),(-10.,-425.5),(10.,-425.5),(10.,-402.),(25.6,-402.),(25.6,-389.3),(32.5,-389.3),(32.5,-380.2),(46.25,-380.2)]): plating([p,q],A_-1.14,A_+.02)
way(WY(YA2,-1),0.,64.,9.2,'prom',A_,'open')
for s in(1,-1): way(WY(-360.,-1),s*39.15,14.1,9.2,'prom',A_,'open'); way(WX(s*32.,s),(YA2-360.)/2,-360.-YA2,9.2,'prom',A_,'open')
[seat(x,y,o,A_) for x,y,o in((0.,-424.,(0,1)),(-8.4,-412.,(1,0)),(8.4,-412.,(-1,0)),(-16.6,-396.6,(0,1)),(16.6,-396.6,(0,1)),(-28.2,-384.7,(0,1)),(28.2,-384.7,(0,1)),(-8.4,-420.,(1,0)))]
# ================= after end of B Deck
HB=[(32.4,-380.2),(32.4,-389.2),(25.5,-389.2),(25.5,-401.9),(15.2,-401.9),(15.2,-395.),(-15.2,-395.),(-15.2,-401.9),(-25.5,-401.9),(-25.5,-389.2),(-32.4,-389.2),(-32.4,-380.2)]; SH=Rk(-9.9,9.9,-428.7,-402.3)
B2=[(23.,-415.4),(45.9,-415.4),(46.2,-380.2),(32.4,-380.2)]+HB[1:-1]+[(-32.4,-380.2),(-46.2,-380.2),(-45.9,-415.4),(-23.,-415.4),(-13.8,-430.),(-12.,-431.5),(12.,-431.5),(13.8,-430.)]
area('plank',[B2,SH],B_z); area('farwhite',[B2,SH],B_z-.32,up=False); [bulwark([(s*45.9,-415.4),(s*46.2,-380.2)] if s>0 else [(s*46.2,-380.2),(s*45.9,-415.4)],B_z,3.6) for s in(1,-1)]
for p,q in zip([(-45.9,-415.4),(-23.,-415.4),(-13.8,-430.),(-12.,-431.5),(12.,-431.5),(13.8,-430.),(23.,-415.4)],[(-23.,-415.4),(-13.8,-430.),(-12.,-431.5),(12.,-431.5),(13.8,-430.),(23.,-415.4),(45.9,-415.4)]): plating([p,q],B_z-1.14,B_z+.02)
WSA=[(-16.42,-426.06,(.846,.533)),(16.62,-426.56,(-.858,.514))]; railgap([(-45.7,-415.2),(-22.9,-415.2),(-13.7,-429.8),(-11.9,-431.3),(11.9,-431.3),(13.7,-429.8),(22.9,-415.2),(45.7,-415.2)],B_z,[(x,y,1.75) for x,y,_ in WSA],**RL)
def housewalls(P,z,h,D={},W={}):
    """walls round an outline that runs with the outside on its right"""
    return [wallh(p,q,z,h,W.get(i,()),D.get(i,())) for i,(p,q) in enumerate(zip(P,P[1:]))]
BA=[(-32.4,-380.2),(-32.4,-389.2),(-25.5,-389.2),(-25.5,-401.9),(-15.2,-401.9),(-15.2,-395.),(15.2,-395.),(15.2,-401.9),(25.5,-401.9),(25.5,-389.2),(32.4,-389.2),(32.4,-380.2)]
W4=housewalls(BA,B_z,9.,{5:[(15.2-.38,2.65,6.5,'smoke2')]},{0:[(2.2,'cwT')],10:[(6.8,'cwT')],5:[(15.2-8.15,'cwG'),(15.2+7.40,'cwG')]}); [on('port',W4[i],u) for i,u in((3,8.2),(7,2.2),(2,4.),(2,9.),(8,4.),(8,9.))]; [on('lampo',W4[i],u) for i,u in((5,11.75),(5,17.95),(3,6.),(7,4.6),(0,6.6),(10,2.4))]
for s in(1,-1): hatch(*sorted((s*25.8,s*32.2)),-397.,-389.4,B_z,3.2)
SA=housewalls([(-9.9,-402.3),(-9.9,-428.7),(9.9,-428.7),(9.9,-402.3),(-9.9,-402.3)],B_z,9.,{0:[(410.2-402.3,2.6,6.4,'stair2a')],2:[(428.7-409.5,2.6,6.4,'stair2a')]}); [on('arch',SA[i],*u) for i,u in((0,(14.5,21.5)),(2,(5.,12.)))]; on('port',SA[1],5.,14.8); [on('lampo',SA[i],u) for i,u in((0,11.),(2,15.8),(1,9.9),(3,9.9))]
for s in(1,-1): way(WY(-380.2,-1),s*39.3,13.7,8.7,'promb',B_z,'open'); [seat(s*k,y,(o*s,0),B_z) for k,y,o in((33.8,-384.6,1),(44.2,-398.,-1),(27.,-407.2,1),(11.4,-420.4,1))]
for x0,x1,y0,y1 in((-32.4,32.4,-389.2,-380.2),(-25.5,25.5,-401.9,-389.2),(-9.9,9.9,-425.4,-401.9)): under(x0,x1,y0,y1,A_,np.arange(y0+1.5,y1,3.03))   # A Deck above
[put('pil',x*s,y,B_z,0.) for s in(1,-1) for x,y in((43.8,-381.4),(31.,-385.8),(23.8,-397.8))]
# ================= after well deck
for x,y,(dx,dy) in WSA:   # the two short stairs stand square to the slanting edge
    a=math.degrees(math.atan2(dy,dx))-90; k='ws'+('p' if x<0 else 's'); n=12; g=.46; T=.42; t=np.array((dx,dy)); t/=np.linalg.norm(t); sd=np.array((-t[1],t[0]))
    for i in range(n):
        z=C_+9.*(i+1)/(n+1); c=np.array((x,y))-t*(n-i)*g; V=[(*(c+sd*q*1.45+t*e),zz) for zz in(z-.12,z) for q,e in((-1,-T),(1,-T),(1,T),(-1,T))]; add('teakw',V,[(4,5,6,7),(3,2,1,0),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[[(0,0)]*4]*6)
    for q in(-1.45,1.45):
        lo=np.array((x,y))-t*(n+.55)*g+sd*q; hi=np.array((x,y))+sd*q; V=[(*lo,C_),(*(lo+t*.62),C_),(*hi,B_z-.5),(*hi,B_z)]
        for e in(-.05,.05): PR.toward('paint',[[V[0]+np.array((*(sd*e),0)),V[1]+np.array((*(sd*e),0))],[V[3]+np.array((*(sd*e),0)),V[2]+np.array((*(sd*e),0))]],[[(0,0)]*2]*2,(*(sd*e),0))
        tube('paint',[(*lo,C_),(*lo,C_+3.),(*hi,B_z+3.3),(*(hi+t*.3),B_z+3.3),(*(hi+t*.3),B_z)],.07,6)
floor_(-486.4,-414.7,C_,f=lambda y:hw(y,C_)); wellside([-471.,-460,-450,-440,-430,-420,-414.7]); swoop(-414.7,-1,B_z+3.6,C_+4.3,9.,0); swoop(-471.,1,B_z,C_+4.3,6.,0)
CA=[(-44.6,-414.7),(-24.4,-414.7),(-12.4,-430.3),(12.4,-430.3),(24.4,-414.7),(44.6,-414.7)]; W5=housewalls(CA,C_,8.7,{0:[(44.6-37.,2.45,6.5,'promc')],4:[(37.-24.4,2.45,6.5,'promc')]}); steeldoor(W5[1],17.7,w=.95); steeldoor(W5[3],2.,w=.95); [on('port',W5[i],u) for i,u in((0,3.),(0,12.5),(0,17.),(4,3.4),(4,7.6),(4,17.6))]; [on('lampo',W5[i],u) for i,u in((0,9.8),(4,10.3),(2,3.),(2,21.8))]
under(-45.4,45.4,-415.4,-414.7,B_z); hatch(-8.9,9.5,-441.2,-430.4,C_,3.2); hatch(-8.7,9.6,-469.9,-460.3,C_,3.2); put('winch',.3,-449.5,C_,90.)
SE=housewalls([(14.5,-486.4),(14.5,-470.6),(-14.,-470.6),(-14.,-486.4)],C_,8.7,{0:[(486.4-477.5,4.5,6.5,'stair3')],1:[(14.5-12.,2.45,6.5,'stair3'),(26.5,2.45,6.5,'stair3')],2:[(478.-470.6,4.5,6.5,'stair3')]}); on('port',SE[1],10.,18.5); on('lampo',SE[1],6.2,22.6); on('lampo',SE[0],3.4); on('lampo',SE[2],13.6)
TB=housewalls([(-14.,-486.4),(-30.3,-486.4),(-30.3,-478.5),(-39.6,-478.5)],C_,8.7,{1:[(486.4-482.9,2.45,6.5,'deckC5')]}); wallh((40.6,-486.4),(14.5,-486.4),C_,8.7); [on('port',TB[0],u) for u in(4.,10.)]; on('port',LN((40.6,-486.4),(14.5,-486.4))[0],6.,12.,18.,v=C_); on('lampo',LN((40.6,-486.4),(14.5,-486.4))[0],9.,21.,v=C_)
under(-41.8,41.8,-486.4,-471.,B_z,(-474.,-477.03,-480.06,-483.09),lambda y:(-41.,41.)); PR.toward('white',[[(x,-471.,z) for z in(B_z-1.14,B_z+.05)] for x in(-42.,42.)],[[(0,0)]*2]*2,(0,1,0)); [put('pil',x,-471.6,C_) for x in(-33.,-19.5,20.,33.)]
[PR.toward('farwhite',[[(s*hw(y,z)-s*.05,y,z) for z in(C_,B_z)] for y in(-486.4,-471.)],[[(0,0)]*2]*2,(-s,0,0)) for s in(1,-1)]
box('farwhite',28.,33.,-485.,-480.,C_+.4,C_+4.6)   # white tank seen in the recess (Barker)
for x in(-22.5,23.35): steps(x,-470.9,0,-1,w=2.8,n=12,H=9.,z0=C_,g=.47)
# ================= poop
floor_(-576.,-471.,B_z,f=lambda y:hw(y),n=18); railgap([(hw(-471.4)-.3,-471.4),(-hw(-471.4)+.3,-471.4)],B_z,[(-22.5,-471.4),(23.35,-471.4)],**RW)
sty=[-471.4,-492,-510,-528,-542,-555,-564,-569,-573,-576,-577.6]; PP=[(hw(y)-.3,y) for y in sty]; rail(PP+[(-x,y) for x,y in PP[::-1]],B_z,**RW); put('winch',0.,-475.4,B_z,90.)
[skylight(x0,x1,-534.6,-528.8,B_z,2.0,.9,5,'farwhite','x') for x0,x1 in((-16.6,-4.5),(4.,16.1))]
for y in(-497.,-505.,-513.):
    for x in(-6.5,6.5): seat(x,y+1.,(0,1),B_z); seat(x,y-1.,(0,-1),B_z)   # benches back to back for the third class (Barker)
ZB=B_z+8.8; XB=36.6   # docking bridge over the whole width, its ends over the supports
DB=[(XB,-541.7),(XB,-537.1),(8.1,-537.1),(8.1,-532.),(-8.1,-532.),(-8.1,-537.1),(-XB,-537.1),(-XB,-541.7)]; area('plank',[DB],ZB); area('farwhite',[DB],ZB-.06,up=False); plating(DB+DB[:1],ZB-.8,ZB-.02,'farwhite',.05); [box('farwhite',x-.12,x+.12,-541.6,-537.2,ZB-.55,ZB-.05,skip='+z') for x in np.linspace(-34,34,15)]
[tube('farwhite',[(x,y,B_z),(x,y,ZB-.1)],.20,8) for x in(-33.,-24.,-15.,-7.4,7.4,16.6,24.,33.) for y in(-541.2,-537.6)]; [tube('farwhite',[(x,-532.4,B_z),(x,-532.4,ZB-.1)],.20,8) for x in(-7.4,0.,7.4)]; railgap([(p[0]-.15*np.sign(p[0]),p[1]+(.15 if p[1]<-541 else -.15)) for p in DB+DB[:1]],ZB,[(0.,-541.55,1.1)],**RL)
steps(0.,-541.9,0,1,w=2.,n=11,H=8.8,z0=B_z,g=.34,m='iron')
SHOW('dtel')   # docking telegraph and steering stand of the after bridge
lathe('brass',[(.78,0),(.80,.07),(.60,.22),(.30,.75),(.19,1.9),(.30,2.72),(.36,2.86),(.24,3.02),(0,3.02)],(0,0,0),18); K=[(.70*math.cos(a),.70*math.sin(a)) for a in np.linspace(0,2*np.pi,25)]; grid('brass',[[(x,p,3.62+q) for x in(-.26,.26)] for p,q in K],[[(0,0)]*2]*25); [disc('dock',lambda u,v,d,s=s:(s*(.27+d),u,3.62+v),0,0,.62,0,'brass',flip=s,n=24) for s in(1,-1)]; [tube('brass',[(s*.36,0,3.62),(s*.40,-.25,4.55)],.045,6) for s in(-1,1)]
SHOW('dstand'); lathe('brass',[(.72,0),(.72,.10),(.30,.5),(.24,2.4),(.36,2.62),(0,2.75)],(0,0,0),16); box('brass',-.24,.24,-.35,.35,2.7,3.5); W3=[(1.6*math.sin(a),1.6*math.cos(a)) for a in np.linspace(0,2*np.pi,33)]; tube('teak',[(p*.72,-.85,3.2+q*.72) for p,q in W3],.10,6,cap=False); [tube('teak',[(0,-.85,3.2),(1.6*math.sin(a),-.85,3.2+1.6*math.cos(a))],[.07,.045],6) for a in np.arange(0,6.28,np.pi/4)]; tube('brass',[(0,-.3,3.2),(0,-1.05,3.2)],.12,8)
SHOW('dbin'); lathe('teak',[(.9,0),(.9,.2),(.55,.5),(.5,2.7),(.72,2.9),(0,2.95)],(0,0,0),12); lathe('brass',[(.72,2.9),(.74,3.3),(.6,3.8),(.3,4.15),(0,4.2)],(0,0,0),16); [ball('iron',(s*1.0,0,3.),.30) for s in(-1,1)]; MAIN(); solid('dtel',[(-.8,.8,-.8,.8,0,4.6)]); solid('dstand',[(-1.6,1.6,-1.2,.6,0,4.8)]); solid('dbin',[(-1.,1.,-.9,.9,0,4.2)])
put('dtel',-5.2,-534.6,ZB); put('dtel',5.2,-534.6,ZB); put('dstand',0.,-536.4,ZB,180.); put('dbin',1.4,-533.8,ZB)
SHOW('lifering'); tube('canvas',[(1.05*math.cos(a),0,1.05*math.sin(a)) for a in np.linspace(0,2*np.pi,25)],.24,8,cap=False); [tube('red',[(1.05*math.cos(b+t),0,1.05*math.sin(b+t)) for t in(-.12,0,.12)],.255,8,cap=False) for b in np.arange(.785,6.3,np.pi/2)]; MAIN(); [put('lifering',x,-537.0,ZB+1.9,0.) for x in(-25.9,-15.6,21.,28.)]   # places measured from Barker's photograph
# small companion down to the steering gear: a hood with its door on the side towards the middle line, drawn so on the poop plan; its plain white front shows in Barker's photograph; drawn and on no plan below; kept shut
box('farwhite',13.05,16.05,-545.4,-537.9,B_z,B_z+6.7,skip='-z'); box('teakw',12.95,16.15,-541.9,-537.75,B_z+6.7,B_z+6.95); shutdoor(WX(13.05,-1),-539.45,B_z,.95,6.3)
box('iron',-1.,1.,-567.8,-565.4,B_z,B_z+.2,skip='-z'); tube('farwhite',[(0,-566.6,B_z),(0,-574.5,B_z+27.)],[.30,.12],8); ball('gold',(0,-574.6,B_z+27.2),.3)
# ================= masts, crow's nest, derrick, aerial, stays
RKM=.185
def mast(y,z0,zt,r0=1.5,r1=.42): pts=np.linspace(0,1,10); tube('mast',[(0,y-RKM*(zt-z0)*t,z0+(zt-z0)*t) for t in pts],r0+(r1-r0)*pts,16); return lambda z:(0,y-RKM*(z-z0),z)
m1=mast(199.,B_z,139.); m2=mast(-402.7,A_,140.5,1.35); ZN=21.2; q=m1(ZN); rm=lambda z:1.5-1.08*(z-B_z)/157.5   # heads of the masts, the white nest and its height: Stuart's photograph of 10 April 1912 (research/plans/stuart.py); the builders' side view draws the masts 5 ft taller
NC=np.array((0,q[1]+rm(ZN)+.55)); NA=np.linspace(math.radians(-38),math.radians(218),25); CG=[[(NC[0]+r_*math.cos(a),NC[1]+r_*math.sin(a),ZN+z) for r_,z in((1.5,-1.1),(2.45,0),(2.55,4.75))] for a in NA]
PR.toward('paint',CG,[[(0,0)]*3]*25,(0,1,0)); PR.toward('paint',[[(NC[0]+(a-NC[0])*.95,NC[1]+(b-NC[1])*.95,c) for a,b,c in r[1:]] for r in CG],[[(0,0)]*2]*25,(0,-1,0)); tube('teakw',[r[2] for r in CG],.10,6); poly('paint',lambda u,v,d:(-u,v,ZN-1.1-d),[(-NC[0]-1.5*math.cos(a),NC[1]+1.5*math.sin(a)) for a in np.linspace(2*np.pi,0,25)[:-1]],0); KEEP.add(CID[0]); poly('teakw',FL(ZN-.02),[(NC[0]+2.42*math.cos(a),NC[1]+2.42*math.sin(a)) for a in NA],0)
for z in np.arange(B_z+1.2,ZN+1.,1.): c=m1(z); tube('iron',[(-.55,c[1]+.72,z),(.55,c[1]+.72,z)],.05,5,cap=False)   # the ladder ran inside the mast; its rungs are seen only on the climb
for s in(-1,1): tube('iron',[(s*.55,m1(z)[1]+.72,z) for z in(B_z,ZN+1.)],.05,5,cap=False)
b_=m1(ZN+6.6); lathe('brass',[(.0,.62),(.12,.60),(.28,.50),(.38,.32),(.46,.08),(.60,0),(.50,0),(.38,.10),(0,.2)],(0,b_[1]-rm(ZN+6.6)-.85,ZN+6.2),18); tube('brass',[(0,b_[1],ZN+7.),(0,b_[1]-rm(27.8)-.85,ZN+7.),(0,b_[1]-rm(27.8)-.85,ZN+6.8)],.05,6)   # bell: on Titanic at the after side of the mast
l_=m1(31.5); box('brass',-.45,.45,l_[1]+rm(31.5),l_[1]+rm(31.5)+1.,31.,32.6); box('lampg',-.36,.36,l_[1]+rm(31.5)+1.,l_[1]+rm(31.5)+1.04,31.2,32.4); box('iron',-.6,.6,l_[1]+rm(31.5)-.1,l_[1]+rm(31.5)+1.2,30.8,31.)   # masthead light
d0=np.array((0,196.8,B_z+3.)); d1=np.array((0,145.6,31.)); tube('mast',[d0,(d0+d1)/2,d1],[.5,.62,.36],10); wire(d1,m1(75.),.08,1); wire(d1-(0,0,.4),d1-(0,-.6,9.),.07,1); box('teakw',-.3,.3,d1[1]+.2,d1[1]+1.,21.2,22.6)   # cargo derrick on the foremast
for m,ys,zz,X in((m1,(188.,184.,180.),62.,lambda y:hw(y)),(m2,(-411.,-416.,-421.,-426.),70.,lambda y:45.6)):
    for s in(1,-1):
        for k,y in enumerate(ys): wire(m(zz-k*1.5),(s*(X(y)-.6),y,(C_+4.) if m is m1 or y<-415 else B_z+3.6),.07,1)
        lad=np.linspace(.06,.86,26); p0,p1=np.array((s*(X(ys[0])-.6),ys[0],(C_+4.) if m is m1 else B_z+3.6)),np.array(m(zz)); r0,r1=np.array((s*(X(ys[1])-.6),ys[1],(C_+4.) if m is m1 or ys[1]<-415 else B_z+3.6)),np.array(m(zz-1.5)); [wire(p0+(p1-p0)*t,r0+(r1-r0)*t,.03,1,seg=3) for t in lad]   # ratlines
        wire(m(118.),(s*45.4,(138. if m is m1 else -432.),(C_+4.3)),.06,1); wire(m(96.),(s*45.,(141.5 if m is m1 else -436.),(C_+4.3)),.06,1)
wire(m1(136.),(0,311.2,B_z+3.6),.07,3,1.); wire(m1(112.),(0,310.6,B_z+3.6),.07,3,1.); wire(m1(80.),(0,285.,B_z+.4),.07,3,1.); wire(m2(135.5),(0,-566.,B_z+4.),.07,3,1.); wire(m1(112.),(0,66.43-RK*(TFN[66.43]-5)+FYA,TFN[66.43]+TL*FYA),.06,4,2.); wire(m2(120.),(0,-288.12-RK*(TFN[-288.12]-5)-FYA,TFN[-288.12]-TL*FYA),.06,4,2.)
for y,z,h in((-305.2,9.5,130.),(-307.7,9.5,99.),(-355.,10.,66.)):   # stays of the mainmast to the fan house and to the second class entrance (The Shipbuilder's profile); the black rigging screws of the first two stand out in Barker's port picture
    p=np.array((.5,y,z)); q_=np.array(m2(h)); wire(p,q_,.065,6,2.5); d=q_-p-np.array((0,0,10.)); d=d/np.linalg.norm(d); tube('iron',[p,p+d*3.4],.10,6); tube('iron',[p+d*1.1,p+d*3.1],.19,8)
A,B_=np.array(m1(134.)),np.array(m2(135.5))
A2_=np.array((0.,A[1]-9.,125.)); B2_=np.array((0.,B_[1]+9.,126.5))   # the after end of the spreader on the foremast reads 14 ft under the masthead and 17 ft wide in Barker's starboard picture; the mainmast is drawn like it
for x in(-7.8,-2.6,2.6,7.8): wire(A2_+np.array((x,0,0)),B2_+np.array((x,0,0)),.035,14,9.)
for p,c in((A,A2_),(B_,B2_)): tube('teakw',[c+np.array((-8.4,0,0)),c+np.array((8.4,0,0))],.14,6); [wire(p,c+np.array((x,0,0)),.04) for x in(-7.8,7.8)]
mat('flagr',(.42,.035,.05),.9,two=True); mat('flagw',(.78,.76,.70),.9,two=True); mat('flagb',(.025,.04,.13),.9,two=True)   # a small flag at the fore: seen in the same picture, its pattern cannot be read; the flag of the country one sails to was flown there
fl_=lambda a,b:(m1(138.4)[0]-.45-5.6*a,m1(138.4)[1]+.55*math.sin(a*6.5+.4)*a**.6,138.4-3.3*b-.55*a*a-.12*math.sin(a*7.)); U_f=np.linspace(0,1,11)
for i in range(13): a0=.4 if i<7 else 0.; U=U_f[U_f>=a0-1e-6]; grid('flagr' if i%2==0 else 'flagw',[[fl_(a,(i+k)/13) for k in(0,1)] for a in U],[[(0,0)]*2]*len(U))
grid('flagb',[[fl_(a,7/13*b) for b in(0,.5,1)] for a in U_f[U_f<=.4+1e-6]],[[(0,0)]*3]*5); [quad('flagw',[(lambda p:(p[0],p[1]-.03,p[2]))(fl_(.035+.33*(i+.5+dx)/8,7/13*(j+.5+dz)/6)) for dx,dz in((-.2,-.2),(.2,-.2),(.2,.2),(-.2,.2))],[(0,0)]*4) for i in range(8) for j in range(6) if i*6+j<46]
for x in(-2.6,2.6): wire((x,36.,A2_[2]+(B2_[2]-A2_[2])*(A2_[1]-36.)/(A2_[1]-B2_[1])-9.*4*((A2_[1]-36.)/(A2_[1]-B2_[1]))*(1-(A2_[1]-36.)/(A2_[1]-B2_[1]))),(-8.6+x*.012,22.75,HO+2.72),.035,3,0.)   # both leads come together on the insulator over the silent room (rooms/_house.py)
print('NEST',q,'cage',NC)
