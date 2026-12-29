"""C Deck's enclosed second class promenade, both sides of the library with the passage across its forward end. Ship frame (x to starboard, y to the bow, feet), z = 0 at C Deck.
84 ft long, twelve sliding windows a side. "The covered corridor" outside the library, which the passengers left to the children (Beesley, 1912).
The open well deck aft of y -414.7 is drawn with the Boat Deck. Sources and guesses: research/rooms/promc.md"""
import sys,os,json; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from _prom import *
H,BB,SX=8.70,7.87,45.3; YF,YA=-327.6,-414.35; XI=SX-.13   # undersides of B Deck's plating and beams, inner face of the shell; partitions; face of the casing round the windows
mat('drape',tex='lb_silk.jpg',rough=.45,two=True,bakecol=(.29,.35,.30),web=W_('cloth',cut=.7)); mat('ballr',(.42,.045,.035),.35); mat('ballb',(.62,.55,.40),.38)
FR=[-206.7-3.0277*k for k in range(40,69)]; WIN=[-349.1,-353.5,-357.9,-362.2,-380.0,-384.3,-388.7,-393.1,-397.3,-401.4,-405.6,-409.7]; GD=[-367.0,-375.2]; HW_,Z0,HH=1.2,4.72,2.8
XH,XN,XT={-1:30.5,1:30.5},24.9,{-1:32.1,1:33.7}; T0,T1={-1:-389.3,1:-388.6},{-1:-398.3,1:-397.8}; R1_,R2_=.7,.6; XB,YB1,YB2=10.75,-332.85,-339.7   # library side, narrow part, hatch trunk; its ends; stair house forward
ME,WE=43.3,44.05
def floorline(s,i=0.): return [(0,YF),(0,YB1-i),(XB-i,YB1-i),(XB-i,YB2-i),(XH[s]-i,YB2-i),(XH[s]-i,T0[s]-i),(XT[s]-i,T0[s]-i),(XT[s]-i,T1[s]+i),(XN,T1[s]+i),(XN,YA)]
# ------------------------------------------------ deck, deckhead, beams
for s in(-1,1):
    V=floorline(s,.32)
    for ya,yb,xa,xb,o in cells(V,np.arange(-336,-412,-24.),lambda y:ME,YF,YA): P=[(s*xa,ya),(s*xb,yb),(s*o,yb),(s*o,ya)]; KEEP.add(CID[0]); quad('plank',[(*p,0.) for p in P][::1 if s>0 else -1],[(p[0]/TS[0],p[1]/TS[1]) for p in P][::1 if s>0 else -1])
    for b,a in zip([-414.35,-385,-356],[-385,-356,YF]): rect('margin',FL(.0),s*ME,s*WE,b,a,0,turn=True,sc=(4.,2.)); rect('way',FL(-.02),s*WE,s*SX,b,a,0)
    for ya,yb,xa,xb,o in cells(V,FR,lambda y:SX,YF,YA):
        k=(ya-24.23)/3.0275; P=[(s*xa,ya),(s*xb,yb-.015),(s*o,yb-.015),(s*o,ya)]; k0=math.floor(k+1e-3); v=lambda y:k0*.5+(y-(24.23+k0*3.0275))/6.055; KEEP.add(CID[0]); quad('head',[(*p,H) for p in P][::-1 if s>0 else 1],[(p[0]/6.055,v(p[1])) for p in P][::-1 if s>0 else 1])
    for y in FR[1:]: chan(s*[xa for ya,yb,xa,xb,o in cells(V,[],lambda y:SX,YF,YA) if yb-1e-6<=y<=ya+1e-6][-1],s*(XI+.02),y,H,BB)
    toward('skin',[[(0,YF+.4,8.95),(s*(SX+.3),YF+.4,8.95)],[(0,YA-.4,8.95),(s*(SX+.3),YA-.4,8.95)]],[[(0,0)]*2]*2,(0,0,1))
# ------------------------------------------------ ship's side: shell with twelve windows, casing between, two gangway doors
SHOW('sash'); sash(hw=HW_,z0=Z0,h=HH); SHOW('sash',1); sash(True,hw=HW_,z0=Z0,h=HH); SHOW('sasho'); sash(down=True,hw=HW_,z0=Z0,h=HH); SHOW('sasho',1); sash(True,down=True,hw=HW_,z0=Z0,h=HH); SHOW('shell'); shelldoor(); MAIN(); PL=lambda s,y,o=0.:(s*(SX-o),y,0.,0. if s>0 else 180.); LOW={(-1,2),(-1,8),(1,5)}
INST['sash']=[PL(s,y) for s in(1,-1) for i,y in enumerate(WIN) if (s,i) not in LOW]; INST['sasho']=[PL(s,WIN[i]) for s,i in sorted(LOW)]; INST['shell']=[PL(s,y,.13) for s in(1,-1) for y in GD]
for s in(-1,1):
    F=WX(s*XI,-s); W_s=sorted(WIN); G=[W_s[0]]+W_s; cut=[YA]+[(p+q)/2 for p,q in zip(W_s,W_s[1:])]+[YF]
    for w,p,q in zip(W_s,cut,cut[1:]):
        for a,b in((p,q),) if q-p<20 else ((p,(p+q)/2),((p+q)/2,q)): wallr('white',F,a,b,0,H,[(w-HW_,w+HW_,Z0,Z0+HH)] if a<w<b else [],sc=(8,10))
        wallr('skin',lambda u,v,d:F(u,v,d-.32),p,q,-.2,H+.2,[(w-HW_+.02,w+HW_-.02,Z0+.02,Z0+HH-.02)])
    for y in cut[1:-1]:
        if min(abs(y-g) for g in GD)>2.6: slab('paint',F,y-.15,y+.15,.36,H,0,.035)   # cover strip over the joint of two plates
    for y in(-346.6,-342.2,-337.8,-333.4,-329.,-412.2): slab('paint',F,y-.15,y+.15,.36,H,0,.035)
    e=[YA]+[v for g in sorted(GD) for v in(g-1.96,g+1.96)]+[YF]; [slab('paint',F,a,b,0,.36,0,.05) for a,b in zip(e[::2],e[1::2])]; slab('paint',F,YA,-377.6,Z0+HH+.12,Z0+HH+.20,0,.05); slab('paint',F,-364.6,-346.7,Z0+HH+.12,Z0+HH+.20,0,.05)
KNOB=HW_+.145; SHOW('crank'); crank(); MAIN(); INST['crank']=[(s*(XI-.085),y+s*KNOB,Z0+.66,180. if s>0 else 0.) for s,y in((-1,WIN[8]),(1,WIN[5]))]
# ------------------------------------------------ house walls
KIND=dict(six=(win6,2.0,3.2,3.1,{}),lib=(twin,4.3,3.36,3.04,dict(drape='drape'))); W=Walls(H,KIND); D=lambda c,**k:{**dict(w=2.6,h=6.4),**k,'c':c}
for s in(-1,1):
    P=s<0; C=lambda c,**k:D(c,w=k.pop('w',2.45),h=6.5,to='deckC',lf='leafp',mat='paint',mt=False,**k)
    W.seg(s,(SX,YF),(0,YF),(),[C(26.15)] if P else [C(38.49),C(30.4,w=2.4),C(26.12)])
    W.seg(s,(0,YB1),(XB-R1_,YB1)); bend(s,XB-R1_,YB1-R1_,R1_,90,0,H); W.seg(s,(XB,YB1-R1_),(XB,YB2)); W.seg(s,(XB,YB2),(XH[s]-R1_,YB2)); bend(s,XH[s]-R1_,YB2-R1_,R1_,90,0,H)
    W.seg(s,(XH[s],YB2-R1_),(XH[s],T0[s]),[('lib',y) for y in(-363.8,-372.8,-381.8)],[D(y,to='stair2f',sign=1,hinge=j) for j,y in enumerate((-348.15,-355.3) if P else (-347.2,-355.25))])
    W.seg(s,(XH[s],T0[s]),(XT[s]-R2_,T0[s])); bend(s,XT[s]-R2_,T0[s]-R2_,R2_,90,0,H); W.seg(s,(XT[s],T0[s]-R2_),(XT[s],T1[s]+R2_)); bend(s,XT[s]-R2_,T1[s]+R2_,R2_,0,-90,H); W.seg(s,(XT[s]-R2_,T1[s]),(XN,T1[s]))
    W.seg(s,(XN,T1[s]),(XN,YA),(),[D(-409.3 if P else -408.4,to='stair2a',sign=1)]); W.seg(s,(XN,YA),(SX,YA),(),[D(37.,w=2.45,h=6.5,to='boatdeck',hinge=1)])
    F=lambda u,v,d,s=s:(s*(XT[s]+d),T0[s]-u,v); [slab('paint',F,u-.12,u+.12,.36,H,0,.03) for u in(1.6,4.5,7.4)]; [rivets('paint',F,[(u,z) for z in np.arange(.7,H-.2,.5)],.030,.05) for u in(1.6,4.5,7.4)]   # seams of the hatch trunk
W.place()
for s in(-1,1):
    pts=[(s*x,y,.0) for x,y in floorline(s)[1:]]; sweep('margin',pts,[(0,.030),(-.62,.030),(-.62,.0)] if s>0 else [(0,.030),(.62,.030),(.62,0.)],caps=False)
    for x,y in((XB+.35,YB2+.35),(XH[s]+.32,T0[s]+.35),(XN+.35,T1[s]-.35),(XN+.35,YA+.35)): tube('paint',[(s*x,y,.02),(s*x,y,H)],.13,8,cap=False); [lathe('paint',[(.13,0),(.19,.02),(.19,.14),(.13,.16)],(s*x,y,z),8) for z in(.9,5.2)]
    pipe('paint',[(s*35.6,YF,7.5),(s*35.6,-360,7.5),(s*35.6,-390,7.5),(s*35.6,YA,7.5)],.24,[5+9.1*k for k in range(10)],1.35); pipe('paint',[(s*36.35,YF,7.56),(s*36.35,-370,7.56),(s*36.35,YA,7.56)],.13,[8+13.*k for k in range(7)],1.45)
    x=41.4; tube('iron',[(s*x,YF,BB-.045),(s*x,YA,BB-.045)],.045,6,cap=False); [box('paint',s*x-.075,s*x+.075,y-.10,y-.03,BB-.10,BB) for y in FR[1:]]
# ------------------------------------------------ lamps
bay=[(p+q)/2 for p,q in zip(FR,FR[1:])]; near=lambda y:min(bay,key=lambda b:abs(b-y)); INST['lamp']=[(s*x,near(y),H,0.) for s in(1,-1) for x,y in[(38.9,y) for y in np.arange(-344.5,-413,-9.083)]+[(38.9,-331),(27.,-332.),(15.,-335.)]+[(29.,-406.)]]+[(0.,-329.3,H,0.)]
SHOW('lamp'); lamplit(); SHOW('lamp',1); lamplit(True); SHOW('wlamp'); walllamp(); SHOW('wlamp',1); walllamp(True); MAIN(); INST['wlamp']=[(s*XH[s],-351.7 if s<0 else -351.2,5.9,0. if s>0 else 180.) for s in(1,-1)]
# ------------------------------------------------ seats, chairs put away, what the children left
SHOW('bench'); bench(); SHOW('bench',1); bench(far=True); MAIN(); INST['bench']=[(s*(XH[s]+1.02),y,0.,0. if s>0 else 180.) for s,y in((1,-363.8),(1,-381.8),(-1,-372.8))]
INST['chairf']=stack(29.4,T1[1],-90.,3,3)+stack(-28.4,T1[-1],-90.,2,3); R0=[(-(XH[-1]+1.9),y,0.,180.+a) for y,a in((-380.3,1.2),(-382.4,-.8),(-384.6,.6))]; INST['chair']=R0; INST['rugf']=[R0[1]]
with narrow(.885):
    for k,f in(('chair',chair),('chairf',chairf),('rugf',lambda far=False:rug(1,far))): SHOW(k); f(); SHOW(k,1); f(True)
MAIN()
for k in('chair','chairf','bench'): solid(k,SOL[k])
SHOW('ball'); ballp(); MAIN(); INST['ball']=[(39.6,-371.6,.0,20.)]
SHOW('hoop'); r=1.18; th=math.radians(14); P=[(.045+(r+r*math.sin(a))*math.sin(th),r*math.cos(a),.03+(r+r*math.sin(a))*math.cos(th)) for a in np.linspace(0,2*pi,33)]; tube('beech',P,.034,6,cap=False); tube('beech',[(.62,1.45,.03),(.05,1.75,1.9)],.028,6); MAIN(); INST['hoop']=[(XH[1]+.05,-376.9,0.,0.)]   # leaning on the library wall, its stick beside it
# ------------------------------------------------ light, cameras
claim('C',*[[(s*x,y) for x,y in floorline(s)]+[(s*SX,YA),(s*SX,YF)] for s in(1,-1)])
quad('sea',[(-2500,-2500,-32.5),(2500,-2500,-32.5),(2500,2500,-32.5),(-2500,2500,-32.5)],[(0,0)]*4)
for s in(-1,1):   # the sky through the windows, as a light in each opening: the same as the sky itself gives, only stronger and without its grain
    for y in WIN: lamp(s*(SX-.40),y,Z0+HH/2,50,(.90,.95,1.) if s>0 else (.95,.97,1.),2.2,'AREA',h=2.6,to=(0,y,Z0+HH/2-3.))
for x,y in((0.,-329.9),(15.,-335.),(-15.,-335.),(27.,-332.),(-27.,-332.)): lamp(x,y,7.3,16,(1.,.80,.56),.35)   # the passage has no window, so its lamps burn by day
S_=np.array((-.62,.35,.70)); lamp(*(S_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*x,y,z) for s in(1,-1) for x,z in((35.4,5.4),(41.6,5.2),(38.,1.2),(37.2,7.2)) for y in range(-412,-328,9)]+[(s*x,y,5.) for s in(1,-1) for x in(0,6,14,24,31) for y in(-329.5,-331.5)]+[(s*x,-336.6,z) for s in(1,-1) for x in(13,20,28) for z in(2.,5.4)]+[(s*28.4,y,z) for s in(1,-1) for y in(-401,-406,-411) for z in(2.,5.4)]
VIEWS=dict(sf=((41.6,-411.6,5.4),(36.6,-380,4.6),74),sa=((37.6,-342.,5.4),(38.6,-372,4.4),74),pa=((-41.8,-342.,5.4),(-37.2,-372,4.4),74),pf=((-38.6,-411.6,5.4),(-38.2,-380,4.6),74),cr=((-41.,-331.,5.4),(0.,-333.,4.4),72),cr2=((26.5,-337.6,5.4),(2.,-328.6,4.6),76),en=((41.2,-351.4,5.4),(30.6,-351.,4.6),74),win=((40.8,-385.6,5.4),(45.3,-385.9,5.4),64),lib=((36.4,-369.4,5.),(30.6,-373.6,4.2),62),gd=((39.4,-371.,5.2),(45.3,-371.,3.8),74),toy=((41.6,-374.6,4.6),(33.,-374.6,1.3),62),aft=((38.4,-401.4,5.4),(31.,-414.,4.4),76))
VIEWS.update({k:(tuple(v[0]),tuple(v[1]),v[2]) for k,v in json.loads(os.environ.get('PV','{}')).items()})
EYE=[[-46,46,YA,YF,0,9.4,2.6],[-46,0,YA,YB2,0,9.4,2.2],[-30.4,30.4,YB2,YF,0,9.4,3.6]]
# each side, and the open and the closed stretches, have their own light
[split(k,side) for k in('sash','sasho','shell','lib')]
if __name__=='__main__': finish('promc',eyes,VIEWS,[(38.,-360,5.4),(-38.,-360,5.4),(37.,-400,5.4),(-37.,-400,5.4),(0.,-330.3,5.4)],None,sky=((1,1,1),1.,'d_sky.hdr'),res=2048,exposure=float(os.environ.get('PXE',1.5)),extra=dict(eye=EYE,lampn=.35,sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-32.5),fog=['#c3d3e0',.00052]))
