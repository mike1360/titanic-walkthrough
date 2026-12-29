# The bridge: a sheltered front 27 ft wide with nine windows, open to the wings, and Titanic's own wheelhouse 16 ft behind it, 20 ft wide with a flat front (Olympic's was wider and curved).
# Sizes from the 1911 plate and from what is written about Titanic's officers' house (research/rooms/officers.md, prom.md); fittings follow written descriptions, their exact form is by eye.
N0=nose(0); BW=13.5; WF=109.3; WA=95.6; WW=10.05; ZT=8.5
for m_ in('brass','teak','teakw','iron'): M['b_'+m_]=dict(M[m_])   # own copies, so that the file keeps small parts precise
mat('wpaint',(.83,.815,.775),.5,web=dict(k='paint',cut=1.1,spp=1500)); mat('wlm',(.83,.815,.775),.5,web=dict(k='paint',cut=.8,spp=5000)); mat('tele',tex='d_tele.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('dock',tex='d_dock.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('dockp',tex='d_dockp.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('telep',tex='d_telep.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('card',tex='d_compass.jpg',rough=.3,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('listd',tex='d_list.jpg',rough=.25,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('course',tex='d_course.jpg',rough=.8,bakecol=(.1,.1,.1)); mat('helmd',tex='d_helm.jpg',rough=.25,two=True,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('clockf',tex='dial.jpg',rough=.25,bakecol=(.75,.73,.68),web=dict(k='glaze'))
mat('mahog',(.17,.062,.028),.26,web=dict(k='varnish',cut=1.)); mat('pane',(.30,.36,.36),.03,0,alpha=False,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('paper',(.80,.76,.64),.9); mat('leather',(.05,.035,.03),.55); mat('bulbw',(1.,.80,.55),emit=5.)
for n_ in('w1','w2'): mat(n_+'_teak',(.20,.085,.036),.27,web=dict(k='varnish')); mat(n_+'_brass',(.72,.53,.27),.2,1.,web=dict(k='metal'))
for n_ in range(5): mat(f'th{n_}_brass',(.72,.53,.27),.2,1.,web=dict(k='metal'))
def disc(m,F,u,v,r,d,rim=None,n=36,flip=1):
    C=[(u+r*math.cos(a),v+r*math.sin(a)) for a in np.linspace(0,2*np.pi,n+1)[:-1]]; poly(m,F,C,d,uvf=lambda p,q:(.5+flip*(p-u)/(2*r),.5+(q-v)/(2*r)))
    if rim: tube(rim,[F(*c,d) for c in C+C[:1]],r*.075,8,cap=False)
def drum(m,F,u,v,r,d0,d1,n=36): grid(m,[[F(u+r*math.cos(a),v+r*math.sin(a),d) for d in(d0,d1)] for a in np.linspace(0,2*np.pi,n+1)],[[(0,0)]*2]*(n+1))
def panes(F,u0,u1,v0,v1,n,fr=.13,d=(-.10,.10),m='b_teak'):   # a row of framed windows
    e=np.linspace(u0,u1,n+1); [slab2(m,F,a-fr,a+fr,v0,v1,*d) for a in e]; [slab2(m,F,u0-fr,u1+fr,v-.09,v+.09,d[0]-.05,d[1]+.05) for v in(v0,v1)]
    for a,b in zip(e,e[1:]): quad('pane',[F(a+fr,v0+.09,0),F(b-fr,v0+.09,0),F(b-fr,v1-.09,0),F(a+fr,v1-.09,0)],[(0,0)]*4)
def slab2(m,F,a,b,c,e,d0,d1): slab(m,F,a,b,c,e,d0,d1); rect(m,F,a,b,c,e,d0)
# ---- shelter
FR=lambda u,v,d:(u,nose(u)+d,v)   # follows the slight curve of the front
panes(FR,-13.5,13.5,4.45,7.85,9)
sweep('wpaint',[(x,nose(x),0) for x in np.linspace(-BW,BW,13)],[(-.1,7.93),(.1,7.93),(.1,ZT+.1),(-.1,ZT+.1),(-.1,7.93)])
for s in(1,-1):
    y0,y1=N0-8.5,nose(BW); 
    for d in(-.09,.09): wallr('wlm',(lambda d0:lambda u,v,d:(s*BW+d0,u,v))(d),y0,y1,0,ZT,[(y0+1.6,y1-1.2,4.45,7.85)])
    panes(lambda u,v,d:(s*BW+d,u,v),y0+1.6,y1-1.2,4.45,7.85,2); box('wpaint',s*BW-.14,s*BW+.14,y0-.12,y0+.12,0,ZT)
    slab('mahog',lambda u,v,d:(s*(BW-.1-d),u,v),y0+1.9,y1-1.6,3.45,3.6,0,1.3); [tube('b_brass',[(s*(BW-.12),y,2.4),(s*(BW-1.1),y,3.42)],.045,6) for y in(y0+2.3,y1-2.)]   # fold-down table
    for y in np.linspace(WF+1.4,N0-8.5,3): tube('wpaint',[(s*BW,y,0),(s*BW,y,ZT)],.13,10) if y<N0-9 else None
top=[(x,nose(x)+.35) for x in np.linspace(-BW-.5,BW+.5,13)]; OUT=[(-BW-.5,WF)]+top+[(BW+.5,WF)]
add('wpaint',[(*p,ZT) for p in OUT],[tuple(range(len(OUT)))],[[(p[0]/4,p[1]/4) for p in OUT]]); add('roof',[(*p,ZT+.55) for p in OUT],[tuple(range(len(OUT)))],[[(p[0]/4,p[1]/4) for p in OUT]]); cornice(OUT[::-1],ZT+.45)
for y in np.arange(WF+2.2,N0-1,2.6): box('wpaint',-BW,BW,y-.13,y+.13,ZT-.42,ZT)
rail([(-BW-.2,WF)]+[(x,y-.5) for x,y in top[::2]]+[(BW+.2,WF)],ZT+.6,3.3,(1.6,),gap=5.)
# ---- telegraphs: brass pedestal, drum with a dial each side, a lever each side. Lever parts are separate so that they can be moved
MOVE={}
def tele(k,x,y,ord_):
    lathe('b_brass',[(0,0),(.78,0),(.80,.07),(.76,.16),(.60,.22),(.42,.42),(.30,.75),(.22,1.2),(.19,1.9),(.21,2.5),(.30,2.72),(.36,2.86),(.30,2.96),(.24,3.02),(0,3.02)],(x,y,0),32); [ball('b_brass',(x+.66*math.cos(a),y+.66*math.sin(a),.15),.06,n=4,m=8) for a in np.arange(0,6.28,np.pi/3)]
    zc=3.62; 
    for sg in(1,-1): F=(lambda sg:lambda u,v,d:(x+sg*d,y+u,zc+v))(sg); drum('b_brass',F,0,0,.70,-.01,.26); disc(('dock' if k==1 else 'tele')+('' if sg>0 else 'p'),F,0,0,.64,.265,None,flip=sg); tube('b_brass',[F(.67*math.cos(a),.67*math.sin(a),.27) for a in np.linspace(0,2*np.pi,41)],.055,8,cap=False); ball('b_brass',F(0,0,.30),.10,n=8,m=12)
    a=ord_; dy,dz=math.sin(a),math.cos(a); m=f'th{k}_brass'
    for sg in(1,-1): tube(m,[(x+sg*.36,y-dy*.12,zc-dz*.12),(x+sg*.36,y+dy*.55,zc+dz*.55),(x+sg*.40,y+dy*.92,zc+dz*.92)],.045,8); tube(m,[(x+sg*.33,y+dy*.30,zc+dz*.30),(x+sg*.33,y+dy*.60,zc+dz*.60)],.07,6)
    tube(m,[(x-.62,y+dy*.92,zc+dz*.92),(x+.62,y+dy*.92,zc+dz*.92)],.075,10); [ball(m,(x+q,y+dy*.92,zc+dz*.92),.12,n=8,m=12) for q in(-.62,.62)]
    lathe('b_brass',[(.0,.66),(.20,.68),(.22,.80),(.14,.92),(.05,1.0),(0,1.02)],(x,y,zc),16); MOVE[m]=dict(p=[x,y,zc],a=[1,0,0],at=a)
FULL=math.radians(154)
for k,(x,o) in enumerate(((-11.9,FULL),(-8.1,math.radians(24)),(-3.4,0),(7.9,0),(11.4,FULL))): tele(k,x,N0-3.2,o)
# ---- wheels. Axis runs fore and aft; helmsman stands aft of it
def wheel(n,x,y,z,r):
    P=lambda q,a,d=0.:(x+q*math.sin(a),y+d,z+q*math.cos(a)); t=n+'_teak'; b=n+'_brass'; A=np.linspace(0,2*np.pi,49)
    grid(t,[[P(q,a,d) for q,d in((r*.62,-.09),(r*.62,.09),(r*.70,.13),(r*.80,.09),(r*.80,-.09),(r*.70,-.13),(r*.62,-.09))] for a in A],[[(a*r/2,j*.1) for j in range(7)] for a in A]); [tube(b,[P(r*.71,a,d) for a in A],.03,6,cap=False) for d in(-.135,.135)]
    for a in np.arange(0,6.28,np.pi/4): S=[P(q*r,a) for q in(.08,.16,.24,.34,.44,.54,.64,.80,.84,.90,.96,1.0,1.03)]; tube(t,S,[.07,.085,.055,.075,.09,.06,.06,.06,.05,.075,.085,.065,.03],10)
    drumF=lambda u,v,d:(x+u,y+d,z+v); drum(b,drumF,0,0,r*.13,-.16,.16); disc(b,lambda u,v,d:(x+u,y-.16,z+v),0,0,r*.13,0); ball(b,(x,y-.17,z),.09); tube(b,[P(r*.90,0,-.1),P(r*.90,0,.1)],.09,8)   # king spoke marked in brass
    MOVE[t]=MOVE[b]=dict(p=[x,y,z],a=[0,1,0],at=0)
def grating(x0,x1,y0,y1,z=.16):
    box('b_teakw',x0,x1,y0,y0+.18,0,z+.02); box('b_teakw',x0,x1,y1-.18,y1,0,z+.02); box('b_teakw',x0,x0+.18,y0,y1,0,z+.02); box('b_teakw',x1-.18,x1,y0,y1,0,z+.02); [box('b_teakw',a,a+.11,y0,y1,.03,z) for a in np.arange(x0+.34,x1-.2,.27)]; [box('b_teakw',x0,x1,b,b+.11,.0,z-.05) for b in np.arange(y0+.34,y1-.2,.27)]
def binnacle(x,y,lamps=True):
    lathe('mahog',[(0,0),(.95,0),(.95,.14),(.82,.24),(.72,.34),(.66,.8),(.62,2.),(.66,2.5),(.80,2.72),(.84,2.86),(.80,2.92),(0,2.92)],(x,y,0),8); lathe('b_brass',[(.80,2.92),(.86,2.95),(.86,3.10),(.80,3.18),(.74,3.42),(.70,3.46),(.64,3.46)],(x,y,0),32); add('card',[(x+.64*math.cos(a),y+.64*math.sin(a),3.36) for a in np.linspace(0,2*np.pi,37)[:-1]],[tuple(range(36))],[[(.5+.5*math.cos(a),.5+.5*math.sin(a)) for a in np.linspace(0,2*np.pi,37)[:-1]]])
    H=[[(x+.70*math.cos(p)*math.cos(t),y+.70*math.sin(t) if 0 else y+.70*math.cos(p)*math.sin(t),3.46+.80*math.sin(p)) for p in np.linspace(0,np.pi/2,9)] for t in np.linspace(math.radians(-38),math.radians(218),29)]; grid('b_brass',H,[[(0,0)]*9]*29); grid('b_brass',[[tuple(np.array(q)*.0+np.array((x+(q[0]-x)*.97,y+(q[1]-y)*.97,3.46+(q[2]-3.46)*.97))) for q in r] for r in H],[[(0,0)]*9]*29,flip=True)   # hood, open towards the helmsman
    for s in(1,-1): ball('b_iron',(x+s*1.30,y,2.95),.36,n=12,m=20); box('b_brass',min(x+s*.75,x+s*1.3),max(x+s*.75,x+s*1.3),y-.10,y+.10,2.48,2.58); tube('b_brass',[(x+s*.72,y+.28,3.25),(x+s*.98,y+.28,3.25)],.05,6); lathe('b_brass',[(0,3.0),(.13,3.0),(.13,3.55),(.07,3.68),(0,3.70)],(x+s*1.04,y+.28,0),12)
binnacle(0,N0-2.6)
lathe('b_brass',[(0,0),(.72,0),(.72,.10),(.52,.22),(.30,.5),(.24,1.2),(.24,2.4),(.36,2.62),(.36,2.75),(0,2.75)],(0,N0-6.,0),24); box('b_brass',-.24,.24,N0-6.35,N0-5.65,2.75,3.55); drum('b_brass',lambda u,v,d:(u,N0-6.35-d,3.2+v),0,0,.16,0,.35); wheel('w2',0,N0-6.85,3.2,1.75); grating(-2.2,2.2,N0-11.,N0-7.7)
HI=lambda u,v,d:(u,N0-4.4-d,ZT-1.05+v); drum('b_brass',HI,0,0,.55,-.12,.03); disc('helmd',HI,0,0,.5,.04,'b_brass'); tube('b_brass',[(0,N0-4.35,ZT-.5),(0,N0-4.35,ZT)],.05,6)   # helm indicator hung from the ceiling
lathe('b_brass',[(0,.62),(.10,.60),(.22,.52),(.30,.36),(.36,.12),(.46,0),(.40,0),(.30,.10),(0,.2)],(0,nose(0)+.62,8.35),28); tube('b_brass',[(0,nose(0)+.1,9.05),(0,nose(0)+.62,9.05),(0,nose(0)+.62,8.95)],.045,6)   # ship's bell outside the centre window
# ---- wheelhouse
def both(F,F2,u0,u1,v0,v1,holes): wallr('wlm',F,u0,u1,v0,v1,holes); wallr('wlm',F2,u0,u1,v0,v1,holes)
T=.13; e5=[(u-1.42,u+1.42,4.05,7.45) for u in(-7.6,-3.8,0.,3.8,7.6)]; DW=(99.55,101.65); SWN=[(102.95,105.65),(105.95,108.65)]   # five front windows, a solid teak door and two windows on each side
both(lambda u,v,d:(u,WF+T,v),lambda u,v,d:(u,WF-T,v),-WW,WW,0,HO,e5)
for a,b,c,e in e5: panes(lambda u,v,d:(u,WF+d,v),a+.10,b-.10,c+.10,e-.10,1,fr=.13,d=(-.2,.2)); [slab2('b_teakw',lambda u,v,d:(u,WF-.22-d,v),a+.05,b-.05,e-.02-.12*q,e+.05-.12*q,.0,.12) for q in range(5)]   # blinds, drawn up
for s in(1,-1):
    X=lambda x,o:(lambda u,v,d:(s*x+o,u,v)); H=[(*DW,-1.,6.9)]+[(a,b,4.05,7.45) for a,b in SWN]
    wallr('wlm',X(WW,s*T),99.3,WF+T,0,HO,H); wallr('wlm',X(WW,-s*T),WA+.1,WF-T,0,HO,H+[(95.6,98.9,-1.,8.5) if s<0 else (95.675,97.625,-1.,6.3)])   # outside only ahead of the officers' house, inside all along
    for a,b in SWN: panes(lambda u,v,d:(s*WW+d,u,v),a+.10,b-.10,4.15,7.35,1,fr=.13,d=(-.2,.2))
    jamb('mahog',lambda u,v,d:(s*WW+d,u,v),*DW,0,6.9,-.2,.2); D_=lambda u,v,d:(s*(WW+.30+d),u,v); a,b=DW[0]-2.12,DW[0]-.05
    LF_,_=LN((s*(WW+.2),DW[0]+.04),(s*(WW+2.25),DW[0]-.10)); slab2('mahog',LF_,0,2.05,.12,6.8,-.075,.075); [frame('mahog',lambda u,v,d,k=k:LF_(u,v,k*(.075+d)),.25,1.8,c,e,[(0,0),(.0,.05),(.10,.05),(.16,0)]) for k in(1,-1) for c,e in((.6,3.2),(3.7,6.4))]; ball('b_brass',LF_(1.86,3.3,.17),.10); ball('b_brass',LF_(1.86,3.3,-.17),.10)   # solid door, standing open against the officers' house
    box('b_teakw',s*WW-T-.1,s*WW+T+.1,*DW,-.0,.10)
box('b_teakw',-WW-T,WW+T,WF-T-.05,WF+T+.05,-.0,.28)
AWF=lambda u,v,d:(u,WA+.10,v); wallr('wlm',AWF,-WW,WW,0,HO,[(-6.425,-4.475,-1.,6.3),(5.175,7.125,-1.,6.3)])
for F,c,w,h,k in((WX(-WW+T,1),97.25,3.3,8.5,'open'),(WX(WW-T,-1),96.65,1.95,6.3,'door'),(WY(WA+.1,1),-5.45,1.95,6.3,'door'),(WY(WA+.1,1),6.15,1.95,6.3,'door')): way(F,c,w,h,'officers',kind=k); [slab('mahog',F,a,b,p,q,0,.05) for a,b,p,q in((c-w/2-.18,c-w/2,0,h+.18),(c+w/2,c+w/2+.18,0,h+.18),(c-w/2,c+w/2,h,h+.18))]
rect('wlm',lambda u,v,d:(u,v,ZT+.3),-WW,WW,WA,WF); rect('roof',lambda u,v,d:(u,v,HO+.1),-WW-.3,WW+.3,99.3,WF+.3); [box('wpaint',-WW,WW,y-.14,y+.14,ZT-.12,ZT+.3) for y in np.arange(WA+2.,WF-.5,2.6)]; sweep('paint',[(*p,HO) for p in((WW+T,99.8),(WW+T,WF+T),(-WW-T,WF+T),(-WW-T,99.8))][::-1],CORN); rail([(WW,99.6),(WW,WF-.2),(-WW,WF-.2),(-WW,99.6)],HO+.18,3.2,(1.6,),gap=5.)
for F,a,b,cs in((lambda u,v,d:(u,WF-T-d,v),-WW+T,WW-T,()),(lambda u,v,d:(u,WA+.10+d,v),-WW+T,WW-T,((-6.65,-4.25),(4.95,7.35))),(lambda u,v,d:((WW-T-d),u,v),WA+.1,WF-T,((95.4,97.85),(DW[0]-.05,DW[1]+.05))),(lambda u,v,d:(-(WW-T-d),u,v),WA+.1,WF-T,((95.4,99.1),(DW[0]-.05,DW[1]+.05)))):   # panelled dado, broken at the doors
    e=[a]+[v for c in cs for v in c]+[b]
    for p,q in zip(e[::2],e[1::2]):
        if q-p>.3: slab('mahog',F,p,q,0,.55,0,.06); slab('mahog',F,p,q,3.45,3.62,0,.09); [slab('wpaint',F,u-.05,u+.05,.55,3.45,0,.045) for u in np.arange(p+.3,q,.62)]
# main wheel, telemotor and steering compass
YW=102.7
lathe('b_brass',[(0,0),(.95,0),(.95,.12),(.80,.22),(.62,.30),(.52,.6),(.46,1.4),(.50,2.0),(.62,2.2),(.62,2.36),(0,2.36)],(0,YW,0),32); box('b_brass',-.62,.62,YW-.52,YW+.62,2.36,3.55); grid('b_brass',[[(-.62,YW+.05-.57*math.cos(a),3.55+.30*math.sin(a)),(.62,YW+.05-.57*math.cos(a),3.55+.30*math.sin(a))] for a in np.linspace(0,np.pi,13)],[[(0,0)]*2]*13)
[tube('b_brass',[(s*.42,YW+.3,0),(s*.42,YW+.3,2.4)],.10,12) for s in(1,-1)]; [disc('gauge' if 'gauge' in M else 'helmd',lambda u,v,d:(s*(.63+d),YW+.05+u,3.0+v),0,0,.24,.02,'b_brass',flip=s) for s in(1,-1)]
drum('b_brass',lambda u,v,d:(u,YW-.52-d,3.05+v),0,0,.19,0,.42); wheel('w1',0,YW-1.0,3.05,1.75); grating(-2.4,2.4,YW-5.,YW-1.9,.34); binnacle(0,YW+2.7)
# aft wall: clock, clinometer, telephones, watertight door switch, bells
AW=lambda u,v,d:(u,WA+.10+d,v)
for u_ in(1.2,2.9): drum('b_brass',AW,u_,6.4,.62,0,.2); disc('clockf',AW,u_,6.4,.56,.21,'b_brass',flip=-1)   # two clocks: Hichens, British inquiry 944
FW=lambda u,v,d:(u,WF-T-d,v); drum('b_brass',FW,0,7.92,.40,0,.18); disc('listd',FW,0,7.92,.36,.19,'b_brass',flip=1)   # list indicator, "a little instrument like a clock", in front of the compass
slab('mahog',FW,1.0,3.0,7.50,8.34,0,.09); rect('course',FW,1.08,2.92,7.58,8.26,.095,uv=(0,1,0,1)); tube('b_brass',[FW(2.,8.36,0),FW(2.,8.40,.35),FW(2.,8.30,.42)],.03,6); lathe('b_brass',[(.0,.10),(.07,.09),(.15,0)],FW(2.,8.20,.42),12)   # course board and its small light
for i in range(4):   # loud-speaking telephones: forecastle, crow's nest, engine room, after bridge
    u=-3.7+i*1.2; slab('mahog',AW,u-.5,u+.5,4.1,6.2,0,.12); drum('b_brass',AW,u,5.45,.30,.12,.42); disc('b_brass',AW,u,5.45,.30,.42); P=[AW(u,5.45,.42),AW(u,5.45,.60),AW(u,5.40,.78),AW(u,5.32,.98)]; tube('b_brass',P,[.09,.10,.17,.29],16,cap=False); tube('leather',[AW(u-.34,5.5,.2),AW(u-.42,4.9,.3),AW(u-.3,4.5,.25)],.035,6); lathe('b_brass',[(.0,0),(.15,.0),(.17,.12),(.1,.3),(0,.3)],AW(u-.3,4.3,.27),12); drum('b_brass',AW,u+.28,4.42,.10,.12,.2); disc('b_brass',AW,u+.28,4.42,.10,.2); slab('paper',AW,u-.36,u+.36,5.95,6.1,.12,.13); drum('b_brass',AW,u+.18,6.5,.16,0,.14); disc('b_brass',AW,u+.18,6.5,.16,.14); drum('b_brass',AW,u-.18,6.5,.16,0,.14); disc('b_brass',AW,u-.18,6.5,.16,.14)
BW_=lambda u,v,d:(u,WF+T+d,v); u=3.3; slab('mahog',BW_,u-.55,u+.55,2.35,3.75,0,.12); drum('b_brass',BW_,u,3.05,.36,.12,.30); disc('steelg',BW_,u,3.05,.36,.30); tube('b_brass',[BW_(u,3.05,.30),BW_(u,3.05,.50)],.09,10); tube('b_brass',[BW_(u,3.05,.46),BW_(u+.36,3.40,.46)],.05,8); ball('b_teak',BW_(u+.42,3.46,.46),.10,n=8,m=12); slab('b_brass',BW_,u-.36,u+.36,2.45,2.62,.12,.14)   # watertight doors: the lever was on the bridge (Olliver, Boxhall)
for u,r in((1.2,.42),(2.9,.42)): drum('b_brass',AW,u,4.95,r,0,.22); disc('gauge' if 'gauge' in M else 'helmd',AW,u,4.95,r*.9,.23,'b_brass')
slab('mahog',AW,7.5,9.8,4.0,6.6,0,.08); slab('paper',AW,7.65,8.6,4.4,6.3,.08,.085); slab('paper',AW,8.75,9.65,4.9,6.3,.08,.085)
# starboard side: log desk under the windows; lockers for flags (port) and signals (starboard) in the front corners. After wall, port end: submarine signal receiver
E0,E1=102.3,106.6; xw=WW-T-.02; box('mahog',xw-2.4,xw,E0,E1,3.2,3.38); box('mahog',xw-2.25,xw,E0+.15,E1-.1,2.5,3.2); [box('mahog',x-.12,x+.12,y-.12,y+.12,0,2.5) for x in(xw-2.1,xw-.25) for y in(E0+.3,E1-.3)]; [(box('mahog',xw-2.30,xw-2.25,E0+.3+q*1.3,E0+1.5+q*1.3,2.62,3.1),ball('b_brass',(xw-2.36,E0+.9+q*1.3,2.86),.07)) for q in range(3)]
box('leather',xw-2.,xw-.7,E0+.9,E0+2.7,3.38,3.42); [box('paper',xw-1.95,xw-.75,E0+.96+q*.86,E0+1.78+q*.86,3.42,3.50) for q in(0,1)]; lathe('b_brass',[(0,0),(.22,0),(.22,.05),(.06,.12),(.05,.5),(.12,.6),(0,.6)],(xw-.6,E0+3.4,3.38),16)
for s in(1,-1):
    x0,x1=sorted((s*xw,s*(xw-2.3))); box('mahog',x0,x1,107.1,WF-T-.02,0,3.42); box('mahog',x0-.05*(s<0),x1+.05*(s>0),107.0,WF-T-.02,3.42,3.52); F=WY(107.1,-1)
    if s<0: [rect('leather',F,x0+.14+i*.52,x0+.58+i*.52,.35+j*.6,.83+j*.6,.004) for i in range(4) for j in range(5)]   # pigeon holes for the flags
    else: [(frame('mahog',F,x0+.12+i*1.05,x0+1.1+i*1.05,.35,3.2,[(0,0),(0,.05),(.12,.05),(.16,0)]),ball('b_brass',F(x0+(.95 if i==0 else 1.32),1.9,.08),.06)) for i in range(2)]
SW_=AW; slab('mahog',SW_,-8.9,-7.5,4.0,5.6,0,.5); [drum('b_brass',SW_,-8.5+q*.6,5.2,.17,.5,.6) or disc('leather',SW_,-8.5+q*.6,5.2,.17,.6) for q in(0,1)]; [tube('leather',[SW_(-8.6+q*.8,4.3,.5),SW_(-8.6+q*.8,3.9,.75),SW_(-8.6+q*.8,3.75,.55)],.03,5) for q in(0,1)]
for x in(-5.2,5.2): y=(WA+WF)/2; drum('b_brass',lambda u,v,d:(x+u,y+v,ZT+.3-d),0,0,.42,0,.22); ball('bulbw',(x,y,ZT+.0),.27,n=8,m=16); lamp(x,y,ZT-.7,120,r=.25)

# ---- front of the bridge, wing cabs built out over the side, and the screens behind the wings
NF=[(x,nose(x)) for x in(41.,40.6,35.,30.7,28.,24.,21.,17.,15.,0.,-15.,-17.,-21.,-24.,-28.,-30.7,-35.,-40.6,-41.)]; bulwark(NF,0,4.38,gap=5.2)
for s in(1,-1):
    x0,x1,y0,y1=41.,47.7,108.7,115.8; cs=lambda x:s*x
    plating([(s*22.8,103.2),(s*22.8,109.7),(s*41.,109.7)] if s<0 else [(s*41.,109.7),(s*22.8,109.7),(s*22.8,103.2)],0,7.6); box('paint',s*22.8-.14,s*22.8+.14,103.1,103.34,0,7.7)
    box('teakw',*sorted((s*46.1,s*(x1+.1))),y0-.1,y1+.1,-.30,.02); [box('paint',*sorted((s*46.2,s*x1)),y-.12,y+.12,-1.6,-.30) for y in(y0+.3,(y0+y1)/2,y1-.3)]
    P=[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)]; P=P if s>0 else P[::-1]
    for i,(p,q) in enumerate(zip(P,P[1:])):
        F,L=LN(p,q); F2,_=LN(q,p); w=(L-.5)/2; Hs=[(.2+k*(w+.1),.2+k*(w+.1)+w,4.35,7.25) for k in(0,1)]; wallr('wlm',F,0,L,0,8.4,Hs); wallr('wlm',lambda u,v,d:F2(L-u,v,.16+d),0,L,0,8.4,Hs)
        for a,b,c,e in Hs: panes(lambda u,v,d:F(u,v,d-.08),a+.08,b-.08,c+.08,e-.08,1,fr=.12,d=(-.14,.14))
        slab('paint',F,0,L,0,.5,0,.06); slab('paint',F,0,L,3.95,4.15,0,.10)
    box('paint',*sorted((s*(x0-.45),s*(x1+.5))),y0-.5,y1+.5,8.4,8.75); box('roof',*sorted((s*(x0-.35),s*(x1+.4))),y0-.4,y1+.4,8.75,8.80,skip='-z'); [box('paint',s*x0-.13,s*x0+.13,y-.13,y+.13,0,8.4) for y in(y0+.1,y1-.1)]
    lathe('b_brass',[(0,0),(.34,0),(.34,.10),(.10,.18),(.08,.9),(.30,1.0),(.36,1.12),(.36,1.75),(.22,2.05),(.08,2.15),(0,2.2)],(s*45.4,113.2,8.8),16); lathe('lampg',[(.37,1.14),(.37,1.73)],(s*45.4,113.2,8.8),16)   # Morse lamp on the cab
    box('green' if s>0 else 'red',*sorted((s*(x1+.12),s*(x1+.95))),y0+2.7,y0+3.8,1.6,2.9); box('paint',*sorted((s*(x1+.02),s*(x1+1.5))),y0+.6,y0+5.0,1.3,1.5); box('paint',*sorted((s*(x1+.02),s*(x1+1.5))),y0+.5,y0+.7,1.5,3.4)
