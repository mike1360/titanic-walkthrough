"""B Deck's covered open promenades. Ship frame (x to starboard, y to the bow, feet), z = 0 at B Deck.
Forward, first class: the two strips beside the front block of cabins, with the stairs up to A Deck. Aft, second class: beside the forward second class entrance and the smoking room, from the restaurant's and the Café Parisien's after walls to the end of A Deck above.
The private promenades of the parlour suites belong to the suites. The parts open to the sky are drawn with the Boat Deck. Joins: y 124.5 and y -380.2. Sources and guesses: research/rooms/promb.md"""
import sys,os,json; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from _prom import *
H,BB,SX=8.70,7.87,46.2; YF,YW,YC,YA=124.5,100.92,-339.75,-380.2   # undersides of A Deck's plating and beams, inner face of the side; open end, wall across, café's after wall, open end
FF=[119.49+3.023,119.49,116.47,113.44,110.42,107.40,104.37,101.6]; FA=[-206.7-3.0277*k for k in range(44,58)]   # beams stand on the ship's frames, as on A Deck
FIT=json.load(open('plans/flights_fit.json')); G_=lambda k:sorted((abs(FIT[k]['x0']),abs(FIT[k]['x1'])))+[FIT[k]['y0'],FIT[k]['y1']]; UPW={-1:G_('fl_ba_p'),1:G_('fl_ba_s')}
XE,XS=28.3,32.4; V1=[(31.6,YF),(31.6,YW),(SX,YW)]   # house sides: entrance, smoking room; forward cabins
fil=[(XS-1.25+1.25*math.cos(a),-359.0-1.25+1.25*math.sin(a)) for a in np.radians(np.linspace(90,0,6))]; V2=[(SX,YC),(XE,YC),(XE,-359.0)]+fil+[(XS,YA)]
ME,WE=44.2,44.95
# ------------------------------------------------ deck, deckhead, beams
for s in(-1,1):
    for V,y0,y1,B,hole in((V1,YF,YW,FF,UPW[s]),(V2,YC,YA,FA,None)):
        ys=list(np.arange(120,96,-24.))+[-363.75]
        for ya,yb,xa,xb,o in cells(V[:-1] if V is V1 else V[1:],ys,lambda y:ME,y0,y1): P=[(s*xa,ya),(s*xb,yb),(s*o,yb),(s*o,ya)]; KEEP.add(CID[0]); quad('plank',[(*p,0.) for p in P][::1 if s>0 else -1],[(p[0]/TS[0],p[1]/TS[1]) for p in P][::1 if s>0 else -1])
        rect('margin',FL(.0),s*ME,s*WE,y1,y0,0,turn=True,sc=(4.,2.)); rect('way',FL(-.02),s*WE,s*SX,y1,y0,0)
        for ya,yb,xa,xb,o in cells(V[:-1] if V is V1 else V[1:],B,lambda y:SX,y0,y1,hole):
            k=(ya-24.23)/3.0275; P=[(s*xa,ya),(s*xb,yb-.015),(s*o,yb-.015),(s*o,ya)]; k0=math.floor(k+1e-3); v=lambda y:k0*.5+(y-(24.23+k0*3.0275))/6.055; KEEP.add(CID[0]); quad('head',[(*p,H) for p in P][::-1 if s>0 else 1],[(p[0]/6.055,v(p[1])) for p in P][::-1 if s>0 else 1])
        for y in B:
            x0=[xa for ya,yb,xa,xb,o in cells(V[:-1] if V is V1 else V[1:],[],lambda y:SX,y0,y1) if yb-1e-6<=y<=ya+1e-6][-1]
            if hole and hole[2]-.1<y<hole[3]+.1: x0=hole[1]+.04
            chan(s*x0,s*(SX-.12),y,H,BB)
        # the edge of A Deck: one straight upper edge to the opening
        ED=[(SX-.13,H-.012),(SX-.13,BB-.01),(SX+.05,BB-.01),(SX+.05,9.02)]; a,b=(y0,YW) if V is V1 else (y0,y1); Y=np.linspace(a,b,5); grid('beam',[[(s*x,y,z) for x,z in ED] for y in Y],[[(y/4,j*.1) for j in range(4)] for y in Y]); rivets('paint',WX(s*(SX-.13),-s),[(y,8.02) for y in np.arange(b+.3,a-.1,1.514)],.036)
        G=lambda a,b,c,d:rect('plank',FL(-.012),s*a,s*b,c,d,0,sc=TS); G(XS,SX,YA-.4,YA) if V is V2 else G(31.6,SX,YF,YF+.4)
    # carlings round the opening of the stairs, where the cut beams end
    x0,x1,y0,y1=UPW[s]; grid('beam',[[(s*x,y,z) for x,z in((x1,H+.3),(x1,BB),(x1+.05,BB),(x1+.05,H))] for y in(y0-.05,(y0+y1)/2,y1+.05)],[[(y/4,j*.1) for j in range(4)] for y in(0,1,2)])
    for y,d in((y0,-1),(y1,1)): grid('beam',[[(s*x,y+d*e,z) for e,z in((0,H+.3),(0,BB),(.05,BB),(.05,H))] for x in(x0-.1,x1+.05)],[[(x,j*.1) for j in range(4)] for x in(0,1)])
# unseen lid: A Deck above, out to its own edges, also over the hollow houses
for ya,yb,o in((125.2,99.,SX+.1),(-338.6,-386.4,SX+.1)):
    for s in(-1,1):
        h=UPW[s]; Y=sorted({ya,yb,*(h[2:] if yb<h[2]<ya else ())},reverse=True)
        for p,q in zip(Y,Y[1:]):
            for xa,xb in(((0,h[0]),(h[1],o)) if h[2]<(p+q)/2<h[3] else ((0,o),)): toward('skin',[[(s*xa,p,8.95),(s*xb,p,8.95)],[(s*xa,q,8.95),(s*xb,q,8.95)]],[[(0,0)]*2]*2,(0,0,1))
# ------------------------------------------------ ship's side: bulwark, rail, stays, pillars, plating that sweeps down
PW=[110.42,116.47]; PQ=[-355.06,-364.14,-373.22,-379.28]; GT=[(113.44,4.5),(-350.6,2.9),(-359.4,2.9)]   # pillars; gangway doors
for s in(-1,1):
    F=WX(s*SX,-s)
    for a,b in((YF,YW),(YC,YA)):
        n=max(1,round((a-b)/20)); Y=np.linspace(a,b,n+1); [rect('white',F,q,p,-.02,3.44,0,sc=(8,10)) for p,q in zip(Y,Y[1:])]
        Y=np.linspace(a,b,max(2,round((a-b)/10)+1)); grid('railw',[[(s*(SX+x),y,3.60+z) for x,z in CAP+CAP[:1]] for y in Y],[[(y/4,j*.05) for j in range(len(CAP)+1)] for y in Y]); rivets('paint',F,[(y,3.27) for y in np.arange(b+.4,a-.2,3.0275/2)],.040); rect('skin',F,b,a,-.35,3.55,-.30)
    for yt,yf,yb,j in((101.9,110.4,YW,1),(-341.5,-348.5,YC,-1)):
        sweepin(s,SX+.02,yt,yf,BB+.02,3.45,yb-.3*j); rect('white',F,*sorted((yb-.3*j,yt)),3.44,H,-.0195,sc=(8,10)); rect('skin',F,*sorted((yb-.3*j,yt-.05*j)),3.4,H+.2,-.12)
post_=lambda far=False:post(far,hd=H,bd=BB,hw=.105); SHOW('post'); post_(); SHOW('post',1); post_(True); SHOW('stay'); stay(); SHOW('stay',1); stay(True); MAIN(); PL=lambda s,y:(s*SX,y,0.,0. if s>0 else 180.)
clear=lambda y:min(abs(y-p) for p in PW+PQ)>.5 and all(abs(y-c)>w/2+.35 for c,w in GT)
INST['post']=[PL(s,y) for s in(1,-1) for y in PW+PQ]; INST['stay']=[PL(s,y) for s in(1,-1) for y in FF+FA if y<YF and clear(y)]
for k,w in(('gatea',4.5),('gateb',2.9)): SHOW(k); gate(w); MAIN(); INST[k]=[PL(s,c) for s in(1,-1) for c,v in GT if v==w]
# ------------------------------------------------ house walls
KIND=dict(cab=(wcab,1.75,3.8,2.92,{}),six=(win6,2.0,3.2,3.1,{}),pair=(twin,4.3,3.36,3.04,{})); W=Walls(H,KIND); D=lambda c,**k:{**dict(w=2.6,h=6.4),**k,'c':c}
for s in(-1,1):
    P=s<0
    W.seg(s,V1[0],V1[1],[('cab',y) for y in(105.3,111.4,117.4)],rail=2.8); W.seg(s,V1[1],V1[2],[('cab',39.7)],rail=2.8)
    W.seg(s,(SX,YC),(XE,YC),(),() if P else [D(36.48,w=1.93,h=6.8,to='cafe',lf='leafp',mat='paint',mt=False)])
    W.seg(s,(XE,YC),(XE,-359.0),[('six',-343.5)],[D(y,to='stair2f',sign=1,hinge=j) for j,y in enumerate((-348.2,-355.7) if P else (-347.5,-355.6))])
    W.seg(s,(XE,-359.0),(XS-1.25,-359.0)); grid('white',[[(s*x,y,z) for z in np.linspace(0,H,6)] for x,y in fil],[[(k*.05,z/10) for z in np.linspace(0,H,6)] for k in range(6)]); grid('paint',[[(s*(x+.045*math.cos(a)),y+.045*math.sin(a),z) for z in(0,.32)] for (x,y),a in zip(fil,np.radians(np.linspace(90,0,6)))],[[(0,0)]*2]*6)
    W.seg(s,(XS,-360.25),(XS,YA),[('pair',-364.35),('pair',-373.35)])
W.place()
for s in(-1,1):   # teak plank along the houses, scupper pipes in the corners, one pipe under the beams
    for V in(V1,V2): sweep('margin',[(s*x,y,.0) for x,y in V],[(0,.030),(-.62,.030),(-.62,.0)] if s>0 else [(0,.030),(.62,.030),(.62,0.)],caps=False)
    for x,y in((31.98,101.3),(XE+.35,-340.1),(XE+.35,-358.65)): tube('paint',[(s*x,y,.02),(s*x,y,H)],.13,8,cap=False); [lathe('paint',[(.13,0),(.19,.02),(.19,.14),(.13,.16)],(s*x,y,z),8) for z in(.9,5.2)]
    pipe('paint',[(s*34.6,YC,7.55),(s*34.6,-358,7.55),(s*34.6,-376.3,7.55),(s*34.6,-377.1,7.62),(s*34.6,-377.5,8.0),(s*34.6,-377.6,H)],.20,[4,13,22,31],1.38); pipe('paint',[(s*36.3,YW,7.5),(s*36.3,112,7.5),(s*36.3,119.9,7.5),(s*36.3,120.6,7.57),(s*36.3,120.95,7.9),(s*36.3,121.,H)],.17,[5,14],1.4)
    for x,(a,b),B in((37.9,(YC,YA),FA),(41.,(YF,YW),FF)): tube('iron',[(s*x,a,BB-.045),(s*x,b,BB-.045)],.045,6,cap=False); [box('paint',s*x-.075,s*x+.075,y-.10,y-.03,BB-.10,BB) for y in B]
# ------------------------------------------------ lamps
bay=[(p+q)/2 for B in(FF,FA) for p,q in zip(B,B[1:])]; near=lambda y:min(bay,key=lambda b:abs(b-y))
INST['lamp']=[(s*x,near(y),H,0.) for s in(1,-1) for x,y in((38.9,-343.),(38.9,-352.),(38.9,-361.),(38.9,-370.),(38.9,-378.),(32.6,-353.5),(39.,118.),(39.,106.))]; SHOW('lamp'); lamplit(); SHOW('lamp',1); lamplit(True); SHOW('wlamp'); walllamp(); SHOW('wlamp',1); walllamp(True); MAIN()
INST['wlamp']=[(s*XE,-351.95 if s<0 else -351.55,5.9,0. if s>0 else 180.) for s in(1,-1)]+[(s*XS,-369.6,5.9,0. if s>0 else 180.) for s in(1,-1)]
# ------------------------------------------------ stairs up to A Deck
CLIMB=[]
for s,up in((-1,'fl_ba_p'),(1,'fl_ba_s')):
    R=9.0; x0,x1,y0,y1=UPW[s]; Wd=x1-x0; L=y1-y0; xc=s*(x0+x1)/2; nm='st'+up[-1]; SHOW(nm); SL.flight('ladder',Wd,L,R); MAIN(); INST[nm]=[(xc,y1,0.,180.)]
    a=max(0.,L-R/3); Q=[(0,a-1.4,0),(0,a-.35,.4),(0,L-.5,R-.6),(0,L+.15,R),(0,L+1.5,R)]; CLIMB.append(dict(id=up,kind='ladder',to='prom',p=[[round(xc-x,2),round(y1-y,2),z] for x,y,z in Q]))
    solid(nm,[(k*Wd/2-.06,k*Wd/2+.06,a+j*(L-a)/6,a+(j+1)*(L-a)/6,j*R/6,j*R/6+3.) for k in(-1,1) for j in range(6)]); PORTALS.append(dict(c=[round(xc,3),round((y0+y1)/2,3),R],u=[0.,-1.],n=[0,0,-1],w=round(Wd,2),h=round(L,2),to='prom',k='well',id=up))
    C=[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)]; [quad('paint',[(*p,H-.02),(*q,H-.02),(*q,9.02),(*p,9.02)],[(0,0)]*4) for p,q in zip(C,C[1:]+C[:1])]; [box('paint',*sorted((s*(x0-.08),s*(x1+.08))),*r,H-.10,H+.005) for r in((y0-.09,y0),(y1,y1+.09))]; [box('paint',*sorted((s*a_,s*b_)),y0,y1,H-.10,H+.005) for a_,b_ in((x0-.08,x0),(x1,x1+.08))]
# ------------------------------------------------ seats and chairs of the second class
rs=np.random.default_rng(7); CH=[];R0=[];R1=[]
def row(s,y0,n,rug={},p=2.02):
    for k in range(n): c=(s*(XS+1.86+float(rs.normal(0,.05))),y0-p*k,0.,(0. if s>0 else 180.)+float(rs.normal(0,1.3))); CH.append(c); (rug.get(k)==0 and R0.append(c)); (rug.get(k)==1 and R1.append(c))
row(1,-361.7,4,{1:0}); row(-1,-371.4,4,{0:1,2:0})
INST['chairf']=stack(42.1,YC,-90.,3,3)+stack(-40.4,YC,-90.,4,3)
with narrow(.885):
    for k,f in(('chair',chair),('chairf',chairf),('rug',lambda far=False:rug(0,far)),('rugf',lambda far=False:rug(1,far))): SHOW(k); f(); SHOW(k,1); f(True)
SHOW('bench'); bench(); SHOW('bench',1); bench(far=True); MAIN(); INST['chair'],INST['rug'],INST['rugf']=CH,R0,R1; INST['bench']=[(XS+1.02,-374.3,0.,0.),(-XS-1.02,-364.9,0.,180.)]
for k in('chair','chairf','bench'): solid(k,SOL[k])
# ------------------------------------------------ joins, light, cameras
for s in(-1,1): portal(WY(YF,-1),*sorted((s*31.65,s*46.15)),H,'boatdeck',kind='open'); portal(WY(YA,1),*sorted((s*(XS+.05),s*46.15)),H,'boatdeck',kind='open')
claim('B',*[[(s*x,y) for x,y in V]+[(s*SX,V[-1][1] if V is V2 else V[0][1])] for s in(1,-1) for V in(V1,V2)])
quad('sea',[(-2500,-2500,-41.5),(2500,-2500,-41.5),(2500,2500,-41.5),(-2500,2500,-41.5)],[(0,0)]*4)
S_=np.array((-.62,.35,.70)); lamp(*(S_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*x,y,z) for s in(1,-1) for x,z in((36.5,5.4),(43.4,5.2),(39.,1.2),(37.5,7.3)) for y in(103,109,115,121,-343,-349,-355,-362,-369,-376)]+[(s*31.,y,5.) for s in(1,-1) for y in(-343,-350,-356)]+[(s*50,y,6.) for s in(1,-1) for y in(104,108,112,-341,-345,-349)]+[(s*35.4,y,z) for s in(1,-1) for y in(103,109,115) for z in(2.,5.)]
VIEWS=dict(sa=((42.6,-378.6,5.4),(33.5,-352,4.6),76),sf=((38.6,-341.6,5.4),(37.6,-368,4.4),76),pa=((-42.6,-378.6,5.4),(-33.5,-352,4.6),76),en=((40.6,-352,5.4),(28.6,-351.4,4.4),74),wn=((37.2,-368.6,5.2),(32.6,-374.6,3.6),60),gt=((38.4,-353.6,5.),(46.2,-357.6,3.4),64),cv=((-36.,-351.6,5.4),(-46.4,-343.4,5.4),72),fs=((43.,123.4,5.4),(33.,104,4.4),78),fp=((-43.6,122.8,5.4),(-34.,103,4.6),78),fw=((41.4,102.2,5.4),(37.4,126,4.2),78),st=((-40.8,-341.8+.2,5.2),(-36.6,-339.8,2.4),70),bn=((-36.4,-361.2,3.9),(-33.2,-366.4,1.5),52),sg=((33.2,-348.2,5.4),(28.4,-347.4,6.4),52),lamps=((38.,-366,5.),(33.6,-371,7.2),62))
VIEWS.update({k:(tuple(v[0]),tuple(v[1]),v[2]) for k,v in json.loads(os.environ.get('PV','{}')).items()})
EYE=[[-46.3,0,YA,YC,0,9.4,3.6],[0,46.3,YA,YC,0,9.4,4.4],[-46.3,0,YW,YF,0,9.4,2.6],[0,46.3,YW,YF,0,9.4,3.2]]
# each side, and the open and the closed stretches, have their own light
[split(k,lambda p:side(p)+('f' if p[1]>0 else '')) for k in('post','stay','gatea','gateb')]; [split(k,side) for k in KIND]
if __name__=='__main__': finish('promb',eyes,VIEWS,[(39.,-362,5.4),(-39.,-362,5.4),(39.,112,5.4),(-39.,112,5.4)],None,sky=((1,1,1),1.,'d_sky.hdr'),res=2048,exposure=float(os.environ.get('PXE',.62)),extra=dict(climbs=CLIMB,eye=EYE,lampn=.35,sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-41.5),fog=['#c3d3e0',.00052]))
