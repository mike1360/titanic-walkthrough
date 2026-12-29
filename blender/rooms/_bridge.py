# The bridge, from the 1911 Boat Deck plan: a sheltered front 27 ft wide with nine windows, open to the wings, and the wheelhouse 18 ft behind it.
# Titanic's wheelhouse front was flat; the plan shows Olympic's curved one. Fittings follow written descriptions; their exact form is by eye.
N0=nose(0); BW=13.7; WF=N0-18.; WA=85.6; WW=14.; ZT=8.5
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
T=.13; e5=[(-11.6+i*4.64+.35,-11.6+(i+1)*4.64-.35,4.1,7.3) for i in range(5)]
both(lambda u,v,d:(u,WF+T,v),lambda u,v,d:(u,WF-T,v),-WW,WW,0,HO,e5)
for u in [-11.6+i*4.64 for i in range(1,5)]: slab2('wlm',lambda u,v,d:(u,WF+d,v),u-.175,u+.175,4.3,7.1,-.165,.165)   # posts between the windows
for a,b,c,e in e5: panes(lambda u,v,d:(u,WF+d,v),a+.02,b-.02,c+.05,e-.05,1,fr=.16,d=(-.2,.2)); [slab2('b_teakw',lambda u,v,d:(u,WF-.22-d,v),a+.05,b-.05,e-.02-.12*q,e+.05-.12*q,.0,.12) for q in range(5)]   # blinds, drawn up
RY0,RY1,RX=N0-30.2,N0-26.7,11.3   # recessed doorways
for s in(1,-1):
    X=lambda x,o:(lambda u,v,d:(s*x+o,u,v))
    for a,b in((WA,RY0),(RY1,WF)):
        both(X(WW,T),X(WW,-T),a,b,0,HO,[(RY1+2.2,WF-2.2,4.1,7.3)] if b==WF else [])
    panes(lambda u,v,d:(s*WW+d,u,v),RY1+2.2,WF-2.2,4.15,7.25,2,fr=.16,d=(-.2,.2))
    for y in(RY0,RY1): both(lambda u,v,d:(u,y+T,v),lambda u,v,d:(u,y-T,v),*sorted((s*(RX-T),s*(WW+T))),0,HO,[])
    both(X(RX,T),X(RX,-T),RY0,RY1,0,HO,[(RY0+.35,RY1-.35,.0,6.9)]); jamb('mahog',lambda u,v,d:(s*RX+d,u,v),RY0+.35,RY1-.35,0,6.9,-.2,.2)
    # door leaf standing open against the forward side
    y=RY0+.42; box('mahog',*sorted((s*(RX-2.75),s*(RX-.1))),y-.075,y+.075,.12,6.8); [frame('mahog',lambda u,v,d:(u,y+.08+d,v),*sorted((s*(RX-2.45),s*(RX-.4))),c,e,[(0,0),(.0,.05),(.10,.05),(.16,0)]) for c,e in((.6,3.2),)]; quad('pane',[(s*(RX-2.35),y+.09,3.9),(s*(RX-.5),y+.09,3.9),(s*(RX-.5),y+.09,6.3),(s*(RX-2.35),y+.09,6.3)],[(0,0)]*4); ball('b_brass',(s*(RX-2.5),y+.17,3.3),.10)
box('b_teakw',-WW,WW,WF-T-.05,WF+T+.05,-.0,.28)
wallr('wlm',lambda u,v,d:(u,WA+.10,v),-WW,WW,0,HO)
rect('wlm',lambda u,v,d:(u,v,ZT+.3),-WW,WW,WA,WF); rect('roof',lambda u,v,d:(u,v,HO+.1),-WW-.3,WW+.3,WA,WF+.3); [box('wpaint',-WW,WW,y-.14,y+.14,ZT-.12,ZT+.3) for y in np.arange(WA+2.,WF-.5,2.6)]
IN=[(-WW+T,WA+.1),(-WW+T,RY0-T),(-RX+T,RY0-T)]
for F,a,b in((lambda u,v,d:(u,WF-T-d,v),-WW+T,WW-T),(lambda u,v,d:(u,WA+.10+d,v),-WW+T,WW-T),*[(lambda u,v,d,s=s:(s*(WW-T-d),u,v),RY1+T,WF-T) for s in(1,-1)],*[(lambda u,v,d,s=s:(s*(WW-T-d),u,v),WA+.1,RY0-T) for s in(1,-1)]): slab('mahog',F,a,b,0,.55,0,.06); slab('mahog',F,a,b,3.45,3.62,0,.09); [slab('wpaint',F,u-.05,u+.05,.55,3.45,0,.045) for u in np.arange(a+.6,b,.62)]
# main wheel, telemotor and steering compass
YW=WF-6.6
lathe('b_brass',[(0,0),(.95,0),(.95,.12),(.80,.22),(.62,.30),(.52,.6),(.46,1.4),(.50,2.0),(.62,2.2),(.62,2.36),(0,2.36)],(0,YW,0),32); box('b_brass',-.62,.62,YW-.52,YW+.62,2.36,3.55); grid('b_brass',[[(-.62,YW+.05-.57*math.cos(a),3.55+.30*math.sin(a)),(.62,YW+.05-.57*math.cos(a),3.55+.30*math.sin(a))] for a in np.linspace(0,np.pi,13)],[[(0,0)]*2]*13)
[tube('b_brass',[(s*.42,YW+.3,0),(s*.42,YW+.3,2.4)],.10,12) for s in(1,-1)]; [disc('gauge' if 'gauge' in M else 'helmd',lambda u,v,d:(s*(.63+d),YW+.05+u,3.0+v),0,0,.24,.02,'b_brass',flip=s) for s in(1,-1)]
drum('b_brass',lambda u,v,d:(u,YW-.52-d,3.05+v),0,0,.19,0,.42); wheel('w1',0,YW-1.0,3.05,1.75); grating(-2.4,2.4,YW-5.,YW-1.9,.34); binnacle(0,YW+2.7)
# aft wall: clock, clinometer, telephones, watertight door switch, bells
AW=lambda u,v,d:(u,WA+.10+d,v)
for u_ in(-.85,.85): drum('b_brass',AW,u_,6.4,.62,0,.2); disc('clockf',AW,u_,6.4,.56,.21,'b_brass',flip=-1)   # two clocks: Hichens, British inquiry 944
FW=lambda u,v,d:(u,WF-T-d,v); drum('b_brass',FW,0,7.92,.40,0,.18); disc('listd',FW,0,7.92,.36,.19,'b_brass',flip=1)   # list indicator, "a little instrument like a clock", in front of the compass
slab('mahog',FW,1.0,3.0,7.50,8.34,0,.09); rect('course',FW,1.08,2.92,7.58,8.26,.095,uv=(0,1,0,1)); tube('b_brass',[FW(2.,8.36,0),FW(2.,8.40,.35),FW(2.,8.30,.42)],.03,6); lathe('b_brass',[(.0,.10),(.07,.09),(.15,0)],FW(2.,8.20,.42),12)   # course board and its small light
for i in range(4):   # loud-speaking telephones: forecastle, crow's nest, engine room, after bridge
    u=-9.6+i*1.5; slab('mahog',AW,u-.5,u+.5,4.1,6.2,0,.12); drum('b_brass',AW,u,5.45,.30,.12,.42); disc('b_brass',AW,u,5.45,.30,.42); P=[AW(u,5.45,.42),AW(u,5.45,.60),AW(u,5.40,.78),AW(u,5.32,.98)]; tube('b_brass',P,[.09,.10,.17,.29],16,cap=False); tube('leather',[AW(u-.34,5.5,.2),AW(u-.42,4.9,.3),AW(u-.3,4.5,.25)],.035,6); lathe('b_brass',[(.0,0),(.15,.0),(.17,.12),(.1,.3),(0,.3)],AW(u-.3,4.3,.27),12); drum('b_brass',AW,u+.28,4.42,.10,.12,.2); disc('b_brass',AW,u+.28,4.42,.10,.2); slab('paper',AW,u-.36,u+.36,5.95,6.1,.12,.13); drum('b_brass',AW,u+.18,6.5,.16,0,.14); disc('b_brass',AW,u+.18,6.5,.16,.14); drum('b_brass',AW,u-.18,6.5,.16,0,.14); disc('b_brass',AW,u-.18,6.5,.16,.14)
BW_=lambda u,v,d:(u,WF+T+d,v); u=3.3; slab('mahog',BW_,u-.55,u+.55,2.35,3.75,0,.12); drum('b_brass',BW_,u,3.05,.36,.12,.30); disc('steelg',BW_,u,3.05,.36,.30); tube('b_brass',[BW_(u,3.05,.30),BW_(u,3.05,.50)],.09,10); tube('b_brass',[BW_(u,3.05,.46),BW_(u+.36,3.40,.46)],.05,8); ball('b_teak',BW_(u+.42,3.46,.46),.10,n=8,m=12); slab('b_brass',BW_,u-.36,u+.36,2.45,2.62,.12,.14)   # watertight doors: the lever was on the bridge (Olliver, Boxhall)
for u,r in((3.4,.42),(-3.2,.42)): drum('b_brass',AW,u,5.6,r,0,.22); disc('gauge' if 'gauge' in M else 'helmd',AW,u,5.6,r*.9,.23,'b_brass')
slab('mahog',AW,8.4,11.2,4.0,6.6,0,.08); slab('paper',AW,8.6,9.7,4.4,6.3,.08,.085); slab('paper',AW,9.9,11.,4.9,6.3,.08,.085)
# starboard after corner: log desk. Port side: submarine signal receiver
D0,D1=8.6,13.7; box('mahog',D0,D1,WA+.12,WA+2.6,3.2,3.38); box('mahog',D0+.15,D1-.1,WA+.12,WA+2.4,2.5,3.2); [box('mahog',x-.12,x+.12,y-.12,y+.12,0,2.5) for x in(D0+.3,D1-.3) for y in(WA+.4,WA+2.2)]; [(slab('mahog',lambda u,v,d:(u,WA+2.4+d,v),D0+.35+q*1.65,D0+1.8+q*1.65,2.62,3.1,0,.04),ball('b_brass',(D0+1.07+q*1.65,WA+2.5,2.86),.07)) for q in range(3)]
box('leather',9.6,11.4,WA+.9,WA+2.2,3.38,3.42); [box('paper',9.66+q*.86,10.48+q*.86,WA+.95,WA+2.15,3.42,3.50) for q in(0,1)]; lathe('b_brass',[(0,0),(.22,0),(.22,.05),(.06,.12),(.05,.5),(.12,.6),(0,.6)],(12.6,WA+1.,3.38),16)
SW_=lambda u,v,d:(-WW+T+d,u,v); slab('mahog',SW_,RY1+.5,RY1+1.9,4.0,5.6,0,.5); [drum('b_brass',SW_,RY1+.9+q*.6,5.2,.17,.5,.6) or disc('leather',SW_,RY1+.9+q*.6,5.2,.17,.6) for q in(0,1)]; [tube('leather',[SW_(RY1+.8+q*.8,4.3,.5),SW_(RY1+.8+q*.8,3.9,.75),SW_(RY1+.8+q*.8,3.75,.55)],.03,5) for q in(0,1)]
for x in(-6.5,6.5): y=(WA+WF)/2; drum('b_brass',lambda u,v,d:(x+u,y+v,ZT+.3-d),0,0,.42,0,.22); ball('bulbw',(x,y,ZT+.0),.27,n=8,m=16); lamp(x,y,ZT-.7,120,r=.25)
