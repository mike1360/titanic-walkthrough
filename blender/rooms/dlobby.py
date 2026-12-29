"""The lift lobby of D Deck, the last flight of the forward Grand Staircase down to E Deck, and the plain stair from there to the bath passage on F Deck.
Ship feet: x to starboard, y to the bow, z 0 is D Deck; E Deck is -9, F Deck -17.5. The wall with the clock stands at y 3.4. The reception room (rooms/recep.py) joins on at y -3.2, all the way across, and through the wells beside the stairs.
Sources and grades of every part: research/rooms/dlobby.md. Places: White Star's own plan of Titanic, December 1911. Lift fronts and pale walls: The Shipbuilder 1911, Fig. 74. Staircase: tex_fix_stair.py, the same drawing as in the reception room.
Everything of the main flight that lies aft of y -3.2 is drawn by the reception room; here it only throws its shadow."""
import sys,os,ast; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('rooms/_dining.py').read()); SK[0]='mould'
from furn import *
import styles_first as S1
YF=-3.2; XP,XS=29.5,28.95; WP,WS=18.4,18.05; YL,YB=11.85,27.05; ZC=10.5; ZE,ZG=-9.,-17.5; TX,TF=10.55,10.9   # edge to the reception room; outer walls; walls of the forward part; its corners and its end; C, E and F Deck; lift trunk
# ---------------- materials of the staircase, as in the reception room
OAK=dict(tex='oak.jpg',nrm='oak_n.png',rough=.45,ns=.5,bakecol=(.28,.155,.07))
mat('soak',**OAK,web=dict(k='varnish',cut=2.0)); mat('oakw',**OAK,lm=True,web=dict(k='varnish',cut=1.5)); mat('sflute',**OAK,web=dict(k='varnish',cut=2.4,sharp=80)); mat('soak_d',(.23,.115,.045),.42,web=dict(k='varnish')); mat('nosing',(.50,.335,.135),.46,.35,web=dict(k='enamel')); mat('sbrass',(.72,.53,.27),.3,1.,web=dict(k='metal')); mat('gilt',(.62,.41,.17),.36,.95,web=dict(k='metal',sharp=95)); mat('giltmed',(.62,.41,.17),.38,1.,nrm='orn_n.png',web=dict(k='metal'))
mat('carve',tex='orn_a.jpg',nrm='orn_n.png',rough=.45,ns=.75,bakecol=(.22,.12,.055),web=dict(k='varnish')); mat('iron',(.025,.022,.02),.42,.7,web=dict(k='iron',sharp=80)); mat('tread',tex='gs_lino.jpg',rough=.36,bakecol=(.55,.48,.35),web=dict(k='glaze',cut=1.3,tint=(.86,.80,.71))); mat('paint1',tex='painting.jpg',rough=.40,bakecol=(.18,.14,.075)); mat('cwhite',(.82,.80,.75),.6,lm=True,web=dict(k='paint')); mat('star',tex='gs_star.jpg',nrm='gs_star_n.png',rough=.30,ns=.35,lm=True,bakecol=(.58,.52,.40),web=dict(k='glaze',tint=(.96,.92,.86)))
exec(open('tex_fix_stair.py').read())
NX=dict(noexport=1); mat('blk',(.012,.011,.010),.9,web=NX); mat('x_floor',(.125,.017,.026),.9,web=NX); mat('x_white',PW,.6,web=NX)   # only for the light: what lies round the lobby
# ---------------- drawings taken over from the halls above (rooms/stairs2.py): lift fronts, gates, oak faces, settee, chair, letters. The arches, the entablature and the pediments are taller here, as Fig. 74 shows them
N={}; exec('from kit import *\nfrom furn import *\npi=math.pi',N); exec(open('tex_fix_soft.py').read(),N); N.update(BN=BN,SY=SY,TX=TX,TF=TF,DK=dict(D=(0.,HC)),BASE=BASE,DADO=DADO,CORN=CORN); N['CANE']('cane')
WF={'ring','FW','raised','casing','arnd','face','onF','cornice','leaf','piece_','post','flute','flutefar','liftfront','pil_at','gate','gbar','glat','cage','shaft','ropes','ways','lining','landing','car','cart','sofa','wchair','tub','letters','slabline'}; WC={'_ring','RB','CAS','LX','AW','AS','arc_','S5','LET','LAMPT'}; WM={'seat','hidc','cordg','shaft','steel','plates','lcart','mahog','plush','frost','lino','bulb'}
FIX=dict(liftfront=[('H0,H1=6.72,7.06','H0,H1=7.40,7.90'),('(.07,.24),(.10,.20),(.20,.20),(.24,.30),(.31,.34),(.34,.30),(.34,0)]','(.10,.24),(.15,.20),(.30,.20),(.36,.30),(.45,.34),(.50,.30),(.50,0)]'),('2.75,6.3)','2.75,6.95)'),('w,h=2.95,.80','w,h=2.95,1.22'),('R0,A=6.1,math.asin(2.95/6.1); zc=H1+.62-R0+.10','R0,A=4.177,math.asin(2.95/4.177); zc=H1+1.18-R0'),('cart(F,0.,H1+.47,.76,lo)','cart(F,0.,H1+.65,.96,lo)')],
   face=[("'pil_'+('BOAT' if deck=='BOAT' else 'A' if deck=='A' else 'B')","'pil_D'"),('.17,L-.17,z1-.64)','.17,L-.17,z1-.387,.2,.142)')],cornice=[('z1-.86','z1-.52'),('[(d,v) for v,d in CORN]','[(d*.8,v*.605) for v,d in CORN]')])
T_=open('rooms/stairs2.py').read()
for n_ in ast.parse(T_).body:
    nm=n_.name if isinstance(n_,ast.FunctionDef) else None; tg=[x.id for q in getattr(n_,'targets',()) for x in ast.walk(q) if isinstance(x,ast.Name) and isinstance(x.ctx,ast.Store)] if isinstance(n_,ast.Assign) else []
    mt=isinstance(n_,ast.Expr) and isinstance(n_.value,ast.Call) and getattr(n_.value.func,'id','')=='mat' and n_.value.args and getattr(n_.value.args[0],'value',None) in WM
    if nm in WF or set(tg)&WC or mt:
        s_=ast.get_source_segment(T_,n_)
        for a,b in FIX.get(nm,()): assert a in s_,(nm,a); s_=s_.replace(a,b)
        exec(s_,N)
LX,RB=N['LX'],N['RB']; assert not WF-set(N),WF-set(N)
def squeeze(sx,sz):   # stretch the piece that is being drawn
    for k,a in ACC.items():
        if k[0]==GRP[0]: a['v']=[np.asarray(v,float)*(sx,1,sz) for v in a['v']]
def lf(lo=False): N.update(AW=1.64,AS=5.16); N['liftfront'](lo)
AW2=1.52
def pw(lo=False): (N['flutefar'] if lo else N['flute'])(7.40,.58,.16); rename(GRP[0],None,0.,sflute='mould',soak='mould')   # the same pilaster, painted
SRC74='The Shipbuilder 1911, Fig. 74: the lifts on D Deck'
piece('liftcar',5.4,6.,7.,body=(),light=[(0,3.,5.75,30,(1,.82,.60),.12)],src='The Shipbuilder 1911, p. 106')(N['car']); far('liftcar')(lambda:N['car'](True))
for n_,w_,d_,h_,f_ in(('liftfrontD',21.1,.4,9.3,lf),('gateD',1.62,.06,6.78,lambda lo=False:N['gate'](lo,1.62,5.16)),('shaft',6.1,7.,8.6,N['shaft']),('ropes',.3,.1,8.6,N['ropes']),('gate',1.50,.06,6.42,N['gate']),('gbar',.05,.04,6.3,N['gbar']),('glat',4.4,.05,6.3,N['glat']),('pil_D',.7,.25,9.28,lambda lo=False:(N['flutefar'] if lo else N['flute'])(9.28)),('pil_W',.7,.25,7.4,pw)): piece(n_,w_,d_,h_,body=(),src=SRC74)(f_); far(n_)(lambda f_=f_:f_(True))
for n_,L_ in(('set5',5.2),('set6',6.4)): piece(n_,L_,2.4,2.95,src='places: plan of December 1911; form and blue cloth as in the halls above')(lambda L_=L_:N['sofa'](L_)); far(n_)(lambda L_=L_:N['sofa'](L_,True))
piece('tub',2.1,2.1,2.75,body=[(-1.,1.,-1.,.95,0,2.6)],src='as in the halls above')(N['tub']); far('tub')(lambda:N['tub'](True))
def hathook(lo=False):   # a double brass hook for hat and coat
    if lo: box('sbrass',-.05,.05,0,.32,-.1,.1); return
    lathe_y=lambda pr:grid('sbrass',[[(r_*math.cos(t),h,r_*math.sin(t)*1.6) for r_,h in pr] for t in np.linspace(0,2*pi,11)],[[(0,0)]*len(pr)]*11); lathe_y([(.085,0),(.080,.02),(.05,.035),(0,.04)])
    tube('sbrass',crom([(0,.03,.05),(0,.14,.05),(0,.29,.13),(0,.36,.27)],4),[.024]*12+[.02],6) if 0 else tube('sbrass',crom([(0,.03,.05),(0,.14,.05),(0,.29,.13),(0,.36,.27)],4),.022,6); tube('sbrass',crom([(0,.03,-.05),(0,.12,-.10),(0,.20,-.08),(0,.22,.02)],4),.020,6); ball('sbrass',(0,.365,.30),.042,n=5,m=8); ball('sbrass',(0,.222,.04),.034,n=4,m=8)
piece('hathook',.2,.4,.5,body=(),src='hooks on this bulkhead: proposed in the notes from the maiden voyage of Olympic, June 1911; their form is a guess')(hathook); far('hathook')(lambda:hathook(True))
# ---------------- the staircase above D Deck. Kept: what stands forward of the reception room's edge
GRP[0]='st'; flightD(.6); w=BN['wallF']
for s in(-1,1): pedestal(s*10,-5.9,-.75,3.23,.36); sqcol(s*10,-5.9,3.23,9.25)
for k_ in(('foot',1),('foot',-1),('footc',)):   # the foot of the main flight belongs to the reception room
    n_=_PC[k_]; INST.pop(n_,None); [ACC.pop(k,None) for k in list(ACC) if k[0] in('i_'+n_,f'i_{n_}~')]
for n_ in [v for k,v in _PC.items() if v in INST]:
    c_=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]=='i_'+n_]).mean(0); INST[n_][:]=[p for p in INST[n_] if p[1]+c_[0]*math.sin(math.radians(p[3]))+c_[1]*math.cos(math.radians(p[3]))>=YF]
    if not INST[n_]: INST.pop(n_); [ACC.pop(k,None) for k in list(ACC) if k[0] in('i_'+n_,f'i_{n_}~')]
SOLID[:]=[b for b in SOLID if b[6][1]>=YF]
rect('oakw',w,-10.55,10.55,-4.3,ZC,turn=True); BN['painting'](ZL)
for s in(-1,1): quad('oak',[(s*10,YF-SY,ZC-1.25),(s*10,0,ZC-1.25),(s*10,0,ZC),(s*10,YF-SY,ZC)],[(0,0),(1.65,0),(1.65,.5),(0,.5)]); quad('oak',[(s*10,YF-SY,ZC-1.25),(s*10.6,YF-SY,ZC-1.25),(s*10.6,0,ZC-1.25),(s*10,0,ZC-1.25)],[(0,0),(0,.3),(1.65,.3),(1.65,0)])
rename('st','main',SY,white='mould'); GRP[0]='main'
for k in [k for k in ACC if k[0]=='main']:   # split off what lies aft of the edge
    a=ACC[k]; V=np.concatenate(a['v']); keep=[i for i,f in enumerate(a['f']) if V[list(f)][:,1].mean()>=YF]; out=sorted(set(range(len(a['f'])))-set(keep))
    if not out: continue
    M.setdefault(k[1]+'_x',dict(M[k[1]],lm=False,web=dict(NX))); FF,UU=a['f'],a['uv']; ACC.pop(k)
    for I_,m_ in((keep,k[1]),(out,k[1]+'_x')):
        for i in I_: add(m_,V[list(FF[i])],[tuple(range(len(FF[i])))],[UU[i]])
quad('cwhite',[(-10,-4.2,ZC+.04),(10,-4.2,ZC+.04),(10,-2.5,ZC+.04),(-10,-2.5,ZC+.04)],[(0,0),(5,0),(5,.4),(0,.4)])   # the strip of C Deck overhead that neither of the two openings shows
LP.append((0.,.45,6.27,0.))   # the bowl under the half landing (Rau's photograph)
# the wall under the half landing, read off the right edge of Rau's photograph: a tall framed panel with carved sides and a festoon over it, flat strips and tall panels beside it
GRP[0]='st'; hs=BN['hsweep']; pnl=BN['panel']; ZD=-6*9/17.
ring('oak',w,R(-1.95,1.95,-.62,5.02),[(0,0),(0,.08),(.07,.12),(.15,.06),(.20,.03)]); ring('oak',w,R(-1.45,1.45,-.10,4.80),[(-.06,0),(-.06,.07),(.02,.09),(.10,.03),(.14,.02)]); slab('oak',w,-2.1,2.1,-.80,-.62,0,.20); quad('oak',[w(-1.31,.04,.022),w(1.31,.04,.022),w(1.31,4.66,.022),w(-1.31,4.66,.022)],[(.1,.02),(.1,1.33),(1.25,1.33),(1.25,.02)])
for s in(-1,1): a_,b_=sorted((s*1.50,s*1.76)); relief('carve',w,(a_,b_,-.05,4.75),BN['ornH'][0:1024,0:190],.10,(0,190/2048,0,1),24)
def festoon(F,w_,z0,sag,hw,amp,base):   # a garland of leaves and fruit hanging in a curve between two bows: the carved drop of the pilasters, bent and mirrored
    H_=BN['ornH'][0:1024,208:440]; n,m=34,9
    for s in(-1,1):
        G,T=[],[]
        for i in range(n+1):
            t_=i/n; u=s*w_*(1-t_); v=z0-sag*(1-(1-t_)**2); du,dv=-s*w_,-sag*2*(1-t_); l=math.hypot(du,dv); nx,nz=-dv/l*s,du/l*s; row,uv=[],[]
            for j in range(m+1):
                q=j/m*2-1; k=hw*(.62+.38*math.sin(pi/2*min(1,t_*1.25))); y_=int(min(1023,20+t_*960)); x_=int(min(231,(q+1)/2*231)); d=base+amp*float(H_[y_,x_])*(1-q**6); row.append(F(u+nx*q*k,v+nz*q*k,d)); uv.append(((208+x_)/2048,1-y_/1024))
            G.append(row); T.append(uv)
        grid('carve',G if s>0 else G[::-1],T if s>0 else T[::-1])
festoon(w,1.30,5.78,.52,.17,.13,.02)
for s in(-1,1): relief('carve',w,(s*1.30-.15,s*1.30+.15,5.20,5.94),BN['ornH'][0:330,208:440],.12,(208/2048,440/2048,1-330/1024,1.),12)
for s in(-1,1):
    for a,b in((2.15,2.72),(2.92,3.49)): p,q=sorted((s*a,s*b)); slab('oak',w,p,q,ZD+.6,5.9,0,.09); slab('oak',w,p-.05,q+.05,5.62,5.9,0,.14); slab('oak',w,p-.05,q+.05,ZD+.5,ZD+1.0,0,.13)
    for a,b,c,e in((3.75,5.75,-1.25,5.8),(6.05,8.0,.05,5.8),(8.3,10.05,.75,5.8)): pnl(w,*sorted((s*a,s*b)),c,e)
hs('oak',w,-4.7,4.7,ZD,BASE); hs('oak',w,-10.5,10.5,5.98,[(0,0),(.03,.07),(.10,.10),(.18,.06),(.22,0)]); [pnl(w,a,b,ZD+.75,-1.0) for a,b in((-1.9,-.1),(.1,1.9))]
for s in(-1,1):   # a raking skirting where the steps meet the wall
    P=[(s*4.6,ZD-.5),(s*9.9,-.45),(s*9.9,.55),(s*4.6,ZD+.55+.05)]; add('oak',[w(*p,.05) for p in P]+[w(*p,0.) for p in P],[(0,1,2,3),(3,2,6,7)],[[(p[0]/4,p[1]/2) for p in P]]*2)
# ---------------- down to E Deck: six steps inwards from each side to a landing, then eleven aft in one straight flight without a rail in the middle
DR=9/17.; DX=9.7; XN=3.62; YW=-6.3; GW=.9; NW=11; YT=YW-GW*(NW-1)
dn=lambda x:-(DX-x)*DR
for s in(-1,1):
    P=[(s*x,-5.9,dn(x)-.72) for x in np.linspace(9.02,5.0,9)]+[(s*4.7,-5.9,ZD-.17),(s*4.42,-5.9,ZD-.25),(s*4.15,-5.9,ZD-.28),(s*(XN+.3),-5.9,ZD-.28)]; P=P[::-1] if s>0 else P; balus(P,2.95,.78,2.32,-.62,strips=[2.6],ends=(.06,.1),lod=.6)
    p=crom([(9.70,3.30),(9.52,3.24),(9.38,2.96),(9.30,2.45),(9.20,2.00),(9.02,dn(9.02)-.72+2.95)],5); pr=np.array(BN['RAIL']); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; n_=np.c_[-T[:,1],T[:,0]]; n_*=np.sign((n_@[.3,.95]).sum())   # the swan's neck at the post
    G=[[(s*(q[0]+m[0]*(v-.19)),-5.9+d,q[1]-.02+m[1]*(v-.19)) for d,v in pr] for q,m in zip(p,n_)]; grid('oak',G if s>0 else G[::-1],[[(i*.05,j*.05) for j in range(len(pr))] for i in range(len(p))])
    pedestal(s*XN,-5.9,ZD-.75,ZD+3.45,.30); finial(s*XN,-5.9,ZD+3.45,.95)
    P=[(s*XN,YW+.1-GW*t,ZD-DR*t) for t in np.linspace(.12,NW-1.35,10)]; l=GW*(NW-1.47); balus(P,3.0,.78,2.32,-.55,strips=[l*.5],ends=(.06,.06),lod=.6); pedestal(s*XN,YT+.02,ZE,ZE+3.95,.30); finial(s*XN,YT+.02,ZE+3.95,.95)
    for i in range(6):   # nosings: the deck's own edge at 9.7, then five treads and the landing
        x=DX-i; z=-i*DR; x1=x-1.; q=lambda X,Y,Z:(s*X,Y,Z); fl=(lambda p:p) if s>0 else (lambda p:p[::-1]); e=(-6.02,0.)
        quad('oak',fl([q(x+.09,e[0],z-DR),q(x+.09,e[1],z-DR),q(x+.09,e[1],z-.08),q(x+.09,e[0],z-.08)]),[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('nosing',fl([q(x,e[0],z-.075),q(x,e[1],z-.075),q(x,e[1],z),q(x,e[0],z)]),[(0,0),(1,0),(1,.1),(0,.1)]); quad('nosing',fl([q(x+.1,e[0],z+.003),q(x,e[0],z+.003),q(x,e[1],z+.003),q(x+.1,e[1],z+.003)]),[(0,0),(1,0),(1,.1),(0,.1)])
        if i<5: quad('tread',fl([q(x+.09,e[1],z-DR),q(x+.09,e[0],z-DR),q(x1+.09,e[0],z-DR),q(x1+.09,e[1],z-DR)]),[(x/4,0),(x/4,-1.5),(x1/4,-1.5),(x1/4,0)])
quad('tread',[(-4.79,-6.21,ZD),(4.79,-6.21,ZD),(4.79,0,ZD),(-4.79,0,ZD)],[(-1.2,-1.55),(1.2,-1.55),(1.2,0),(-1.2,0)])
for k in range(NW):
    e=XN-.12; y=YW-GW*k; z=ZD-DR*k; quad('oak',[(-e,y+.09,z-DR),(e,y+.09,z-DR),(e,y+.09,z-.08),(-e,y+.09,z-.08)],[(0,0),(1.7,0),(1.7,.25),(0,.25)]); quad('nosing',[(-e,y,z-.075),(e,y,z-.075),(e,y,z),(-e,y,z)],[(0,0),(1,0),(1,.1),(0,.1)]); quad('nosing',[(-e,y,z+.003),(e,y,z+.003),(e,y+.1,z+.003),(-e,y+.1,z+.003)],[(0,0),(1,0),(1,.1),(0,.1)])
    if k<NW-1: quad('tread',[(-e,y-GW+.09,z-DR),(e,y-GW+.09,z-DR),(e,y+.09,z-DR),(-e,y+.09,z-DR)],[(-e/4,(y-GW)/4),(e/4,(y-GW)/4),(e/4,y/4),(-e/4,y/4)])
rename('st','main',SY); GRP[0]='main'
zb=lambda y:ZD-DR*(-2.8-y)/GW-.45; zs=lambda y:zb(y)-.02   # the line under the strings of the wide flight; its underside
for s in(-1,1):   # panelled oak closes the space below the strings
    F=WX(s*3.80,s); ya=-2.7 if s>0 else -5.8; poly('oakw',F,[(-11.72,ZE),(ya,ZE),(ya,zb(ya)),(-11.72,zb(-11.72))],0.,uvf=lambda u,v:(v/4,u/2)); hs('soak',F,-11.6,ya,ZE,BASE)
    for a,b in((-9.3,-7.7),(-7.4,-5.95),(-5.5,-3.1))[:2 if s<0 else 3]: ring('soak',F,[(a,-8.3),(b,-8.3),(b,zb(b)-.32),(a,zb(a)-.32)],RB)
for a,b in((-10.,10.),): quad('soak',[(a,-12.4,-.7),(b,-12.4,-.7),(b,-12.4,0),(a,-12.4,0)],[(0,0),(5,0),(5,.3),(0,.3)])   # edges of the opening in D Deck
for s in(-1,1): quad('soak',[(s*10,-12.4,-.7),(s*10,-2.6,-.7),(s*10,-2.6,0),(s*10,-12.4,0)],[(0,0),(2.5,0),(2.5,.3),(0,.3)])
def pit(c,y,z1,z0):   # the way goes on down: dark plating below the gate, so that nobody looks under it into the hall behind
    [quad('shaft',P,[(0,0),(1,0),(1,1),(0,1)]) for P in([(c-3.05,y,z0),(c+3.05,y,z0),(c+3.05,y,z1),(c-3.05,y,z1)],[(c-3.05,y,z0),(c-3.05,y+7,z0),(c-3.05,y+7,z1),(c-3.05,y,z1)],[(c+3.05,y,z0),(c+3.05,y+7,z0),(c+3.05,y+7,z1),(c+3.05,y,z1)],[(c-3.05,y,z0),(c+3.05,y,z0),(c+3.05,y+7,z0),(c-3.05,y+7,z0)])]
# ---------------- the lifts. The middle cage waits here, as in Fig. 74; behind the other two gates one looks into the empty ways
F=WY(TF,1); xs=[-TX]+[v for c in LX for v in(c-2.05,c+2.05)]+[TX]
for c in LX: N['arnd'](F,arch(c,0.,1.64,5.16,14),c-2.05,c+2.05,0.,7.4,0)
[rect('oakw',F,a,b,0.,7.4,turn=True) for a,b in zip(xs[::2],xs[1::2])]; rect('oakw',F,-TX,TX,7.4,HC,turn=True); BN['friezeband'](F,-TX+.1,TX-.1,HC-.387,.2,.142); put('liftfrontD',0.,TF,0.)
LIFTS=dict(cars=[],gates=[],ropes=[],decks=[['A',28.5],['B',19.5],['C',10.5],['D',0.],['E',-9.]],over=dict(to='stairs2',dz=-28.5,z=4.9)); N.update(AW=1.64,AS=5.16)
for k,z in((1,0.),(0,28.5),(2,10.5)): N['cage'](k,z,LIFTS)
LIFTS['ropes']=N['ways']((28.5,19.5,10.5,1.5,-7.5,-16.5),-12.,(36.7,27.5,18.5,9.5,-1.,-10.),20.)
for z0,z1,aw,sp in((28.5,37.5,1.52,4.92),(19.5,28.5,1.52,4.92),(10.5,19.5,1.52,4.92),(0.,10.5,1.64,5.16),(-9.,0.,1.52,4.92)): N['lining'](z0,z1,aw,sp)
LIFTS['gates']+=N['landing']('gateD',0.,1.64,1.62)
for c in LX: quad('tread',[(c-1.64,10.40,.006),(c+1.64,10.40,.006),(c+1.64,TF,.006),(c-1.64,TF,.006)],[(0,0),(1,0),(1,.2),(0,.2)])
# their landing on E Deck: the plan shows the three lifts opening on the cross passage there. No picture is known: a plain white front with the same gates is a guess
LIFTS['gates']+=N['landing']('gate',ZE,1.52,1.50); LYE=11.05
for c in LX:
    LFE=WY(TF,1); LPE=arch(c,ZE,1.52,4.92,14); KEEP.add(CID[0]) if 0 else None; around('cwhite',LFE,LPE,c-2.3,c+2.3,ZE,ZE+7.6,0); N['ring']('mould',LFE,LPE,[(-.30,0),(-.28,.07),(-.05,.09),(0,.05),(0,-.34)])
    quad('tread',[(c-2.3,10.40,ZE+.006),(c+2.3,10.40,ZE+.006),(c+2.3,LYE+.3,ZE+.006),(c-2.3,LYE+.3,ZE+.006)],[(0,0),(1.5,0),(1.5,.3),(0,.3)]); lamp(c,13.6,ZE+6.9,14.,(1,.86,.68),.3)
    portal(WY(LYE,-1),*sorted((c-1.95,c+1.95)),7.2,'deckE',z=ZE,kind='open')
for p,q in(((-TX,SY),(-TX,TF)),((TX,TF),(TX,SY))): N['face'](p,q,'D',bay=3.6)
N['cornice']([(-TX,SY),(-TX,TF),(TX,TF),(TX,SY)],HC,closed=False); [N['post'](s*(TX-.14),y,0.,HC-.52,.16) for s in(-1,1) for y in(SY+.15,TF-.14)]
for s in(-1,1): P=[(s*(TX+d*.8),SY,HC-.52+v*.605) for v,d in CORN]; P=P+[(s*TX,SY,HC-.52+CORN[-1][0]*.605),(s*TX,SY,HC-.52)]; KEEP.add(CID[0]); P=P if s<0 else P[::-1]; add('soak',P,[tuple(range(len(P)))],[[(p[2]/4,p[0]/2) for p in P]])
[N['letters'](F,'D DECK',5.2,5.55) for F in(WX(TX,1),lambda u,v,d:(-TX-d,10.4-u,v))]
# ---------------- floor: the star pattern of the halls above. The rows are set so that one lies in front of the lifts, as in Fig. 74
D_=[(-XP,YF),(-10,YF),(-10,-2.62),(-9.79,-2.62),(-9.79,SY),(-TX,SY),(-TX,TF),(TX,TF),(TX,SY),(9.79,SY),(9.79,-2.62),(10,-2.62),(10,YF),(XS,YF),(XS,YL),(WS,YL),(WS,YB),(-WP,YB),(-WP,YL),(-XP,YL)]
star_=lambda x,y:(x/6+.125,(y-12.4)/6+.875); add('star',[(x,y,0.) for x,y in D_],[tuple(range(len(D_)))],[[star_(*p) for p in D_]])
for a,b in((-XP,-10.36),(10.36,XS)): box('sbrass',a,b,YF-.05,YF+.05,-.02,.016,skip='-z')   # a brass strip where the carpet of the reception room begins
# ---------------- ceiling: the plaster strapwork of the reception room carried on, lamp for lamp
C_=[(-XP,YF),(-10.6,YF),(-10.6,SY),(-TX,SY),(-TX,TF),(TX,TF),(TX,SY),(10.6,SY),(10.6,YF)]+D_[13:]; add('ceil',[(x,y,HC) for x,y in C_][::-1],[tuple(range(len(C_)))],[[(x/4,y/2) for x,y in C_][::-1]])
PX,PY=9.7,9.55; LY=[-7.25+PY*k for k in(1,2,3)]
for s,x1,x2 in((-1,WP,XP),(1,WS,XS)): lattice((*sorted((s*10.62,s*x1)),YF,YB),[s*15.4],LY,PX,PY); lattice((*sorted((s*x1,s*x2)),YF,YL),[s*25.1],LY[:1],PX,PY)
lattice((-9.3,9.3,TF,YB),[-4.85,4.85],[14.2,23.75],PX,PY)
for s,x in((-1,WP+.62),(1,WS+.62)): beam((s*x,2.88),(s*x,YL)); box('mould',s*x-.56,s*x+.56,2.84,2.90,9.10,HC); [col4(s*x,y) for y in(3.5,9.7)]
for s in(-1,1):
    beam((s*9.95,TF),(s*9.95,YB)); box('mould',s*9.95-.56,s*9.95+.56,TF-.02,TF+.04,9.10,HC); col4(s*9.95,18.8)
    F=WX(s*10.6,s); slab('mould',F,YF,SY,9.25,9.32,0,.05); rect('band',F,YF,SY,9.30,9.72,.03,uv=(YF/2.44,SY/2.44,.1,.9)); slab('mould',F,YF,SY,9.70,HC,0,.09)   # the white beam that runs over the side of the stairs, with roses and scrolls (Rau's photograph)
# ---------------- the pale walls: fluted pilasters in pairs, tall plain panels and a deep entablature (Fig. 74)
ENT=([(7.40,0),(7.40,.17),(7.56,.17),(7.56,.20),(7.74,.20),(7.78,.26),(7.86,.29),(7.90,.29),(7.92,0)],[(8.58,0),(8.58,.08),(8.67,.11),(8.68,.05),(9.22,.05),(9.26,.15),(9.34,.17),(9.35,.25),(9.50,.29),(9.56,.37),(9.68,.43),(HC,.43)])
ell=lambda c:[(c-3.,-.02),(c+3.,-.02)]+[(c+3.*math.cos(t),5.6+1.5*math.sin(t)) for t in np.linspace(0,pi,21)]   # an arched opening as a flat ellipse, 6 ft wide and 7.1 high
def pale(p,q,doors=(),arches=(),pil=(),pan=(),ext=(0,0)):
    F,L=F_(p,q); wallr('wall',F,0,L,0,HC,[(a,b,0,h) for a,b,h in doors]+[(c-3.4,c+3.4,0,7.4) for c in arches]); cut=sorted([(a-.42,b+.42) for a,b,h in doors]+[(c-3.3,c+3.3) for c in arches]); u=0.
    for c in arches:
        P=ell(c); around('wall',F,P,c-3.4,c+3.4,0.,7.4,0.); ring('mould',F,P,[(-.30,0),(-.30,.09),(-.22,.15),(-.10,.12),(-.04,.08),(0,.05),(0,-.16)]); slab('mould',F,c-.17,c+.17,7.02,7.4,0,.20)
        A=ACC[('main','wall')]; n0=len(A['f']); B=P[2:]; [quad('wall',[F(a[0],a[1],-.16),F(b[0],b[1],-.16),F(b[0],7.4,-.16),F(a[0],7.4,-.16)],[(a[0]/4,a[1]/2),(b[0]/4,b[1]/2),(b[0]/4,3.7),(a[0]/4,3.7)]) for a,b in zip(B,B[1:])]   # its back, for whoever looks in from the vestibule
        V=np.concatenate(A['v']); o_=np.asarray(F(0,0,0),float)-np.asarray(F(0,0,1.),float)
        for i in range(n0,len(A['f'])):
            v_=V[list(A['f'][i])]
            if np.dot(np.cross(v_[1]-v_[0],v_[2]-v_[0]),o_)<0: A['f'][i]=A['f'][i][::-1]; A['uv'][i]=A['uv'][i][::-1]
        KEEP.update(A['c'][n0:])
    for a,b in cut+[(L,L)]:
        if a-u>.05: slab('mould',F,u,a,0,.42,0,.08); slab('mould',F,u,a,.42,.54,0,.11)
        u=max(u,b)
    for a,b in pan: ring('mould',F,R(a,b,.95,6.98),PN); ring('mould',F,R(a+.36,b-.36,1.31,6.62),[(0,0),(0,.03),(.04,.04),(.08,0)]) if b-a>1.5 else None
    for c in pil: [onwall('pil_W',F,c+s*.47) for s in(-1,1)]
    n=max(1,round(L/2.44)); e0,e1=ext; rect('band',F,-e0,L+e1,8.68,9.22,.052,uv=(0,n*(L+e0+e1)/L,0,1)); return F,L
F1,_=pale((-XP,YL),(-XP,YF),doors=((4.45,9.25,6.62),),pil=(2.65,11.05),pan=((.35,1.75),(12.05,14.4)))
F2,_=pale((XS,YF),(XS,YL),doors=((5.8,10.6,6.62),),pil=(4.0,12.4),pan=((.65,3.0),(13.3,14.7)))
F3,_=pale((XS,YL),(WS,YL),pil=(5.45,),pan=((.55,4.45),(6.45,10.4)),ext=(0,.05)); F7,_=pale((-WP,YL),(-XP,YL),pil=(5.55,),pan=((.5,4.55),(6.55,10.55)),ext=(.05,0))
F4,_=pale((WS,YL),(WS,YB),arches=(8.35,),pil=(4.0,12.7),pan=((.45,3.0),(13.7,14.75)),ext=(.05,0)); F6,_=pale((-WP,YB),(-WP,YL),arches=(6.85,),pil=(2.5,11.2),pan=((.45,1.5),(12.2,14.75)),ext=(0,.05))
F5,L5=pale((WS,YB),(-WP,YB),pil=(8.1,14.7,21.4,28.0),pan=((.5,3.6),(3.95,7.1),(9.1,13.7),(15.7,20.4),(22.4,27.0),(29.0,32.3),(32.65,35.95)))
PWL=[(XS,YF),(XS,YL),(WS,YL),(WS,YB),(-WP,YB),(-WP,YL),(-XP,YL),(-XP,YF)]
for pr in ENT: sweep('mould',[(x,y,0.) for x,y in PWL][::-1],[(d,v) for v,d in pr][::-1],closed=False,caps=True)
def hang(name,F,a,b,z,d=-.09,inward=True):   # a leaf hung at u=a, shut against u=b
    P,Q=np.array(F(a,z,d),float),np.array(F(b,z,d),float); n_=np.array(F(a,z,d+1.),float)-P; t=Q-P; w_=float(np.linalg.norm(t)); s=1 if t[0]*n_[1]-t[1]*n_[0]>0 else -1; swing(name,P[0],P[1],P[2],math.degrees(math.atan2(t[1],t[0])),w_,s if inward else -s)
doorleaf('vdoor',2.36,6.58)
for F,a,b in((F1,4.45,9.25),(F2,5.8,10.6)): cased(F,a,b,6.62,d0=-.16); m_=(a+b)/2; hang('vdoor',F,a+.02,m_-.02,0.); hang('vdoor',F,b-.02,m_+.02,0.)
for a,b in((10.2,12.9),(23.2,25.9)):   # hooks for hats and coats, over the chairs, on the wall that faces the lifts
    slab('mahogd',F5,a,b,5.32,5.62,.0,.07); [onwall('hathook',F5,a+.3+i*(b-a-.6)/5,.07,5.47) for i in range(6)]
# ---------------- seats, where the plan of December 1911 draws them
for n_,x in(('set6',-11.25),('set5',-.5),('set6',11.8)): put(n_,x,YB-.25,0.,180.)
put('set6',-24.0,YL-.25,0.,180.); put('set6',23.6,YL-.25,0.,180.)
for x,d in((-16.4,176),(-5.7,183),(5.5,178)): put('tub',x,25.3,0.,d)
# ---------------- E Deck: the hall at the foot of the stairs, finished like the passage it opens on
G=lambda F,z:(lambda u,v,d:F(u,v+z,d)); HE=8.38; li=lambda x,y:(x/4,y/4)
E_=[(-9.7,-19.8),(10.1,-19.8),(10.1,-2.7),(3.8,-2.7),(3.8,-11.8),(-3.8,-11.8),(-3.8,-11.69),(-9.7,-11.69)]; add('sf_lino',[(x,y,ZE) for x,y in E_],[tuple(range(8))],[[li(*p) for p in E_]])
quad('sf_white',[(-9.7,-12.4,-.62),(10.1,-12.4,-.62),(10.1,-19.8,-.62),(-9.7,-19.8,-.62)],[(0,0),(1,0),(1,1),(0,1)])
Fa,La=F_((-9.7,-19.8),(10.1,-19.8)); Fb,Lb=F_((10.1,-19.8),(10.1,-2.7)); Fc,Lc=F_((-9.7,.2),(-9.7,-19.8))
S1.w_corr(G(Fa,ZE),La,HE,[]); S1.w_corr(G(Fb,ZE),Lb,HE,[(.3,7.3,0.,6.9,'open')]); S1.w_corr(G(Fc,ZE),Lc,HE,[(16.15,18.65,0.,6.62,'door')])
jamb('sf_wh',G(Fb,ZE),.3,7.3,0,6.9,.05,-.14); jamb('sf_wh',G(Fc,ZE),16.15,18.65,0,6.62,.05,-.32); [slab('sf_wh',G(Fc,ZE),a,b,c,e,-.31,-.20) for a,b,c,e in((16.15,16.27,0,6.62),(18.53,18.65,0,6.62),(16.15,18.65,6.50,6.62))]; N['piece_']('door_f'); hang('door_f',G(Fc,ZE),16.17,18.60,0.,-.14)
box('sf_wh',-10.02,-9.66,-12.4,-2.6,-.74,-.62)   # the top of the port wall, seen from above through the well
F=WY(-2.70,-1); P=[(3.8,ZE),(10.1,ZE),(10.1,-.62),(9.9,-1.2),(4.7,-3.86),(3.8,-3.95)]; poly('sf_white',F,P,0.); ring('sf_wh',F,[(4.35,-8.2),(6.75,-8.2),(6.75,-3.3),(4.35,-4.55)],[(0,0),(0,.03),(.05,.045),(.10,.0)]); ring('sf_wh',F,[(7.2,-8.2),(9.6,-8.2),(9.6,-1.85),(7.2,-3.05)],[(0,0),(0,.03),(.05,.045),(.10,.0)]); slab('sf_wh',F,3.8,10.1,ZE,ZE+.42,0,.05)
quad('soak',[(10,-2.6,-.7),(10.12,-2.6,-.7),(10.12,-12.4,-.7),(10,-12.4,-.7)],[(0,0)]*4)
for x in(-5.4,5.4): put('lamp_fcorr',x,-16.,-.62,lit=False); lamp(x,-16.,-.62-1.42,125,S1.GL,.2)
# ---------------- down to F Deck: eight steps towards the bow, a half landing, eleven to starboard
def steps(n,p0,go,z0,lo,hi,ax):   # nosing k at p0 + k go, height z0 - k rise; the flight falls towards + along the axis ax
    ri=(17.5-9.)/19; T=lambda p,q,z:(q,p,z) if ax else (p,q,z)
    for k in range(n):
        p=p0+k*go; z=z0-k*ri; quad('sf_wh',[T(p-.09,lo,z-ri),T(p-.09,hi,z-ri),T(p-.09,hi,z-.08),T(p-.09,lo,z-.08)],[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('nosing',[T(p,lo,z-.075),T(p,hi,z-.075),T(p,hi,z),T(p,lo,z)],[(0,0),(1,0),(1,.1),(0,.1)]); quad('nosing',[T(p-.1,lo,z+.003),T(p,lo,z+.003),T(p,hi,z+.003),T(p-.1,hi,z+.003)],[(0,0),(0,.1),(1,.1),(1,0)])
        if k<n-1: quad('tread',[T(p-.09,lo,z-ri),T(p+go-.09,lo,z-ri),T(p+go-.09,hi,z-ri),T(p-.09,hi,z-ri)],[(p/4,lo/4),((p+go)/4,lo/4),((p+go)/4,hi/4),(p/4,hi/4)])
RI=8.5/19; ZH=ZE-8*RI; steps(8,-11.6,.84,ZE,-9.7,-3.8,1); steps(11,-3.5,.86,ZH,-5.8,.2,0)
quad('sf_lino',[(-9.7,-5.81,ZH),(-3.5,-5.81,ZH),(-3.5,.2,ZH),(-9.7,.2,ZH)],[li(-9.7,-5.81),li(-3.5,-5.81),li(-3.5,.2),li(-9.7,.2)]); quad('sf_lino',[(5.0,-5.8,ZG),(6.0,-5.8,ZG),(6.0,.2,ZG),(5.0,.2,ZG)],[li(5.0,-5.8),li(6,-5.8),li(6,.2),li(5.0,.2)])
Wh='sf_white'; poly(Wh,WX(-9.7,1),[(-11.75,ZE),(-11.75,-9.7),(-5.8,ZH-.1),(.2,ZH-.1),(.2,ZE)],0.); poly(Wh,WX(-3.80,-1),[(-11.72,ZE),(-11.72,-9.6),(-5.8,ZH-.1),(-5.8,ZE)],0.)
poly(Wh,WY(-5.8,1),[(-3.8,ZH-.1),(-3.4,ZH-.1),(5.2,ZG-.1),(6.0,ZG-.1),(6.0,-9.62),(3.4,-9.62),(3.4,zs(-5.8)+.1),(-3.8,zs(-5.8)+.1)],0.)
poly(Wh,WY(.2,-1),[(-9.7,ZH-.1),(-3.4,ZH-.1),(5.2,ZG-.1),(6.0,ZG-.1),(6.0,-9.62),(3.4,-9.62),(3.4,-3.7),(-4.7,-3.7),(-9.7,-1.15)],0.)
poly(Wh,WX(3.4,-1),[(-5.8,-9.62),(.2,-9.62),(.2,-3.7),(-2.8,-3.7),(-5.8,zs(-5.8)+.02)],0.); quad(Wh,[(3.4,-5.8,-9.62),(3.4,.2,-9.62),(6.0,.2,-9.62),(6.0,-5.8,-9.62)],[(0,0),(1,0),(1,1),(0,1)])
quad('cwhite',[(-3.5,-5.8,zs(-5.8)),(-3.5,-2.8,zs(-2.8)),(3.5,-2.8,zs(-2.8)),(3.5,-5.8,zs(-5.8))],[(0,0),(1,0),(1,1),(0,1)]); quad('cwhite',[(-4.7,-2.8,-3.72),(-4.7,.25,-3.72),(3.5,.25,-3.72),(3.5,-2.8,-3.72)],[(0,0),(1,0),(1,1),(0,1)])   # what one sees overhead: the undersides of the flights
quad('cwhite',[(-9.75,-2.8,-1.05),(-9.75,.25,-1.05),(-4.7,.25,-3.72),(-4.7,-2.8,-3.72)],[(0,0),(1,0),(1,1),(0,1)])
quad(Wh,[(-9.74,.26,-3.2),(-9.74,-2.64,-3.2),(-9.74,-2.64,-.3),(-9.74,.26,-.3)],[(0,0),(1,0),(1,1),(0,1)]); box('sf_wh',-3.86,-3.78,-5.86,-5.77,ZH+.4,ZE+.02)
Fd,Ld=F_((6.0,-5.8),(6.0,.2)); S1.w_corr(G(Fd,ZG),Ld,7.88,[(.7,5.1,0.,6.9,'open')]); jamb('sf_wh',G(Fd,ZG),.7,5.1,0,6.9,.05,-.10)
for F,a,b in((WX(-9.7,1),-11.6,-5.72),(WX(-3.8,-1),-11.6,-5.85)): poly('sf_wh',F,[(a,ZE-.55),(b,ZE-.55-(b-a)*RI/.84),(b,ZE+.32-(b-a)*RI/.84),(a,ZE+.32)],.04); poly('sf_wh',F,[(a,ZE-.55),(b,ZE-.55-(b-a)*RI/.84),(b,ZE+.32-(b-a)*RI/.84),(a,ZE+.32)],0.)   # raking skirtings
for F in(WY(-5.8,1),WY(.2,-1)): poly('sf_wh',F,[(-3.5,ZH-.6),(5.1,ZG-.6),(5.1,ZG+.32),(-3.5,ZH+.32)],.04)
slab('sf_wh',WY(.2,-1),-9.7,-3.5,ZH,ZH+.42,0,.05); slab('sf_wh',WX(-9.7,1),-5.72,.2,ZH,ZH+.42,0,.05); slab('sf_wh',WX(-9.7,1),-11.7,.2,ZE-.14,ZE+.02,0,.06); slab('sf_wh',WX(-3.8,-1),-11.6,-5.8,ZE-.14,ZE+.0,0,.06)
def grip(P,F):   # a round handrail on brackets along a wall: P in the wall's own measures, .21 ft out
    Q=[F(u,v,.21) for u,v in P]; tube('sf_mat',Q,.072,8); (u0,v0),(u1,v1)=P[1],P[-2]; n=max(2,round(math.hypot(u1-u0,v1-v0)/2.6)+1)
    for t in np.linspace(.06,.94,n): u,v=u0+(u1-u0)*t,v0+(v1-v0)*t; S1.disc('sf_nick',F,u,v-.15,[(.085,0),(.08,.02),(.04,.035),(0,.04)],9); tube('sf_nick',[F(u,v-.15,.03),F(u,v-.16,.16),F(u,v-.11,.21),F(u,v-.05,.21)],.02,5)
sl=RI/.84; [grip([(-12.3,ZE+2.85),(-11.8,ZE+2.85),(b,ZE+2.85-(b+11.8)*sl),(b+.35,ZE+2.85-(b+11.8)*sl)],F) for F,b in((WX(-9.7,1),-5.5),(WX(-3.8,-1),-6.2))]; sl=RI/.86; [grip([(a-.35,ZH+2.85),(a,ZH+2.85),(5.2,ZH+2.85-(5.2-a)*sl),(5.55,ZH+2.85-(5.2-a)*sl)],F) for F,a in((WY(.2,-1),-3.6),(WY(-5.8,1),-3.3))]
def wlamp(F,u,z,e=42):
    o=np.array(F(u,z,0.),float); n=np.array(F(u,z,1.),float)-o; put('lamp_fwall',*o,math.degrees(math.atan2(-n[0],n[1])),lit=False); q=o+n*.42; lamp(q[0],q[1],z+6.02,e,S1.GL,.1)
wlamp(WY(.2,-1),-6.7,ZH); wlamp(WY(.2,-1),2.6,-16.2)
# ---------------- light. The lamps of the reception room shine in from aft; its floor, ceiling and walls stand here unseen, and so does everything that keeps light out of closed spaces
lamps(56); LQ=[(s*x,y) for s in(-1,1) for x in(15.4,25.1,37.7) for y in(-7.25,-16.8,-26.35)]+[(s*4.85,y) for s in(-1,1) for y in(-16.8,-26.35)]; [lamp(x,y,HC-1.05,56,(1,.80,.56),.32) for x,y in LQ]
lamp(0.,-14.6,6.66,26,(1,.78,.52),.5); [lamp(s*5.,-8.6,8.8,34,(1,.80,.56),.6) for s in(-1,1)]; lamp(0,-4.4,ZC+8.2,520,(1,.84,.62),13.,'AREA',h=10.,to=(0,-4.4,0))
flat_=lambda m,z,*Q:[quad(m,[(a,c,z),(b,c,z),(b,e,z),(a,e,z)],[(0,0)]*4) for a,b,c,e in Q]
flat_('x_floor',-.01,(-44.7,-10,-57.5,YF),(10,44.7,-57.5,YF),(-10,10,-57.5,-12.4)); flat_('x_white',HC,(-44.7,-10,-57.5,YF),(10,44.7,-57.5,YF),(-10,10,-57.5,-13.8)); flat_('x_white',ZC,(-45,-10,-58,13),(10,45,-58,13),(-10,10,-58,-10.1),(-11,11,3.5,13)); flat_('blk',HC+.4,(-30.5,30.5,3.6,28.5))
[quad('x_white',[(x,-57.5,0),(x,YF,0),(x,YF,HC),(x,-57.5,HC)],[(0,0)]*4) for x in(-44.7,44.7)]; [quad('x_white',[(a,y,0),(b,y,0),(b,y,HC),(a,y,HC)],[(0,0)]*4) for a,b,y in((-44.7,44.7,-57.5),(-10.2,10.2,-29.6),(-45,-XP,YF),(XS,45,YF))]
[quad('blk',[(a,c,0-.3),(b,e,-.3),(b,e,HC+.5),(a,c,HC+.5)],[(0,0)]*4) for a,b,c,e in((-XP-.6,-XP-.6,YF,YL+.6),(XS+.6,XS+.6,YF,YL+.6),(-WP-.6,-WP-.6,YL+.6,YB+.6),(WS+.6,WS+.6,YL+.6,YB+.6),(-XP-.6,-WP-.6,YL+.6,YL+.6),(WS+.6,XS+.6,YL+.6,YL+.6),(-WP-.6,WS+.6,YB+.6,YB+.6))]
flat_('blk',ZG-.3,(-12,8,-13,2)); flat_('blk',-9.35,(3.9,10.4,-12,3),(-10,3.8,-20.2,-11.9)); quad('x_white',[(10.7,-20,ZE),(10.7,-12,ZE),(10.7,-12,-.6),(10.7,-20,-.6)],[(0,0)]*4); quad('x_white',[(6.6,-6,ZG),(6.6,.4,ZG),(6.6,.4,-9.6),(6.6,-6,-9.6)],[(0,0)]*4)
# ---------------- the page: floor kept free by the deck builder, and the doorways
claim('D',[(-XP,YF),(XS,YF),(XS,YL),(WS,YL),(WS,YB),(-WP,YB),(-WP,YL),(-XP,YL)]); claim('E',[(-9.7,-19.8),(10.1,-19.8),(10.1,2.7),(-9.7,2.7)],[(-10.6,3.0),(10.6,3.0),(10.6,11.05),(-10.6,11.05)]); claim('F',[(-10.6,-11.9),(-3.7,-11.9),(-3.7,-6.0),(6.0,-6.0),(6.0,.2),(-10.6,.2)])
back=lambda F,k:(lambda u,v,d:F(u,v,d-k))
portal(back(F1,.15),4.45,9.25,6.62,'deckD'); portal(back(F2,.15),5.8,10.6,6.62,'deckD'); portal(back(F6,.2),3.85,9.85,7.4,'deckD',kind='open'); portal(back(F4,.15),5.35,11.35,7.4,'deckD',kind='open')
portal(Fb,.3,7.3,6.9,'deckE',z=ZE,kind='open'); portal(Fc,16.15,18.65,6.62,'deckE',z=ZE); portal(Fd,.7,5.1,6.9,'deckF',z=ZG,kind='open')
portal(lambda u,v,d:(u,YF+d,v),-XP,XS,13.3,'recep',z=-3.7,kind='open'); PORTALS.append(dict(c=[0.,-8.15,0.],u=[0.,1.],n=[0.,0.,-1.],w=20.,h=8.5,to='recep',k='well'))   # the reception room: upright from below the landing to the ceiling, and lying in the opening of the floor
# ---------------- standing places from which every surface must look right
eyes=[(s*x,y,z) for s in(-1,1) for x in(13.2,21.8,26.5) for y in(-1.6,1.,7.) for z in(3.6,7.2)]+[(s*x,y,z) for s in(-1,1) for x,y in((14,14),(14,20),(14.5,24),(6,14),(5.5,22),(12,16.5)) for z in(3.6,7.4)]+[(0,y,z) for y in(13.5,20,23.5) for z in(4.,7.5)]
eyes+=[(s*x,y,z) for s in(-1,1) for x,y,z in((2,.6,1.6),(3,-1.6,1.),(7,.4,3.),(7,-1.2,.6),(9,.6,4.6),(2,-6,-.6),(2,-10,-3.),(1.5,-13.5,-4.),(6,-16,-3.6),(7.5,-18.4,-5.),(2,-18.6,-4),(8.5,-8,3.),(7.6,-5,1.5),(12.5,-7,5.),(20,-9,5.),(5,-20,5.),(2,-.6,10.8),(7.4,0,13.),(8.,.3,11.4))]+[(0,-1.4,2.2),(0,.6,10.6)]
eyes+=[(6.9,-8,-4),(7.5,-5,-2),(6.5,-10.5,-6),(8.8,-4,-6),(-6.6,-10,-4.6),(-6.6,-8,-7.),(-6.6,-4,-7.4),(-6.6,-2.6,-10),(-8.4,-1.2,-8),(-5,-1.4,-9),(-1.6,-2.8,-8.6),(1.6,-2.8,-10.5),(3.2,-2.8,-12.2),(5.4,-2.8,-13),(5.5,-1.2,-15),(5.5,-4.6,-15),(-6.4,-12.6,-5)]
VIEWS=dict(f74=((0.,25.2,4.5),(0,10.9,5.3),80),wing=((13.6,20.6,5.3),(23.5,5,4.2),84),lift=((-15.8,17.6,5.3),(-3.,11.,4.6),84),port=((-13.,-1.2,5.3),(-25,11.5,4.4),88),down=((15.6,1.4,5.3),(4.2,-.6,-.6),78),pan=((.6,-3.0,2.0),(-.3,3.4,1.7),92),hall=((9.6,-18.4,-3.7),(-3.4,-8,-4.6),88),base=((-6.6,-15.6,-3.7),(-6.4,-6,-9.6),84),foot=((5.4,-3.6,-12.2),(-5.6,-1.8,-9.6),88),well=((14.4,-9.4,5.3),(5.,-5.6,-7.),70),fwd=((-13.8,12.4,5.3),(-2,27,3.6),86),arch=((12.,22.8,5.3),(18.05,19.6,4.4),86),vl=((9.,-9.,-3.6),(4.5,-2.6,-4.0),34),fest=((0.,-3.2,1.2),(0.,3.4,4.9),40))
if __name__=='__main__': finish('dlobby',eyes,VIEWS,[(-14.,14.,5.),(22.,3.5,5.),(4.6,-15.4,-4.)],lambda:None,sky=((.02,.02,.02),.0),res=3072,exposure=2.4,sharp=30,extra=dict(lifts=LIFTS))
