"""A la carte restaurant, B Deck, forward of the after end of the superstructure. Ship frame, feet, z = 0 at B Deck.
No photograph of Titanic's own room is known. Its shape, doors, partitions, columns, tables and chairs follow the later plan of her B Deck; what everything looked like follows The Shipbuilder (June 1911), White Star's
colour picture and two plates of Olympic's sister room by Robert Welch (H1575, May 1911; H1840, after December 1912, when that room had been widened to the port side like Titanic's). Both cameras were worked out from the
beams, the carpet seams and the columns, and every size below that no text gives was measured with them. See research/rooms/restaurant.md."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from furn import *
pi=math.pi; rs=np.random.default_rng(1404)
import kit; _mat=kit._material; _turn=kit.orient_piece; TURNED=set()
def solid(g,n0):
    """after the kit's vote: a closed shape has only one outer side, and its volume says which. The vote goes by chance rays, and what is mostly covered (the drum of the dumb waiter, half the crest of a chair) came out inside out, so black"""
    from collections import defaultdict; by=defaultdict(list); n=nt=0; done=[]; gone=set()   # n0: shapes from this number on are the second sides that the vote has just added, one face each, 2 mm behind the first
    for k,a in ACC.items():
        if k[0]!=g: continue
        V=np.concatenate(a['v']); by.clear()
        for i,c in enumerate(a['c']): by[c].append(i)
        for c,F in by.items():
            if len(F)<4 or c>=n0: continue
            W={}; E=defaultdict(int); P=[V[list(a['f'][i])] for i in F]; m=np.concatenate(P).mean(0); vol=ar=0.
            for q in P:
                w=[W.setdefault(tuple(np.round(v,3)),len(W)) for v in q]
                for x,y in zip(w,w[1:]+w[:1]):
                    if x!=y: E[(min(x,y),max(x,y))]+=1
                for t in range(1,len(q)-1): x=np.cross(q[t]-q[0],q[t+1]-q[0]); vol+=float((q[0]-m)@x)/6; ar+=float(np.linalg.norm(x))/2
            open_=sum(v==1 for v in E.values())/max(1,len(E))
            if ar<1e-7 or open_>.20 or vol>-.012*ar**1.5: continue   # measured: truly closed shapes have at most .18 of their edges open; plates, cushions and cups that are open on purpose have .29 and more
            Q=np.array([q.mean(0) for q in P]); gone|={t for t,G in by.items() if t>=n0 and np.linalg.norm(Q-V[list(a['f'][G[0]])].mean(0),axis=1).min()<.008}
            for i in F: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
            n+=1; done.append((ar,k[1],[f'{l:.2f}..{h:.2f}' for l,h in zip(np.concatenate(P).min(0),np.concatenate(P).max(0))]))
    for k,a in ACC.items():   # what has been turned needs no second side
        if k[0]!=g or not gone&set(a['c']): continue
        I=[i for i,c in enumerate(a['c']) if c not in gone]; nt+=len(a['c'])-len(I)
        for q in('f','uv','c'): a[q][:]=[a[q][i] for i in I]
    if n: print('SOLID',g,n,'closed shapes turned,',nt,'needless second sides taken away'); [print('   ',m,f'{ar:.3f}',*b) for ar,m,b in sorted(done,reverse=True)[:6]]
def _material(n,T):   # the rim of a bowl must not throw a black ring on the ceiling
    if n!='orm': return _mat(n,T)
    M[n]['emit']=1e-4; m=_mat(n,T); M[n]['emit']=0; return m
kit._material=_material; kit.orient_piece=lambda g:None if g in TURNED else (lambda n0:(_turn(g),solid(g,n0)))(CID[0])
XP,XS,YA,YF=-45.4,27.8,-338.4,-294.2; HC,HB,hb=8.30,7.80,.33; XL,XN,XM,XR=-27.84,-9.63,.07,9.67; Y1,Y2=-323.83,-308.6   # hull lining, starboard wall, after and forward wall; plaster, underside and half width of the beams; the lines of the columns
L_=lambda *c:tuple((v/255.)**2.2 for v in c); P_=lambda **k:dict(k='paint',**k); V_=lambda **k:dict(k='varnish',**k); G_=lambda **k:dict(k='metal',**k)
WAL=L_(178,150,113); GI=(.56,.38,.155); CR=L_(236,232,218)
mat('wall',tex='ra_wal.jpg',rough=.36,lm=True,bakecol=WAL,web=V_()); mat('chev',tex='ra_chev.jpg',rough=.30,lm=True,bakecol=WAL,web=V_(cut=2.)); mat('wal',tex='ra_wal.jpg',rough=.36,bakecol=WAL,web=V_(cut=2.6)); mat('walt',tex='ra_wal.jpg',rough=.36,two=True,bakecol=WAL,web=V_(cut=2.6)); mat('cove',L_(150,112,72),.24,tex='ra_wal.jpg',bakecol=WAL,web=V_(cut=3.2,tint=(.86,.80,.74))); mat('dkw',L_(118,84,54),.34,tex='ra_wal.jpg',bakecol=L_(118,84,54),web=V_(cut=3.2,tint=(.62,.55,.50)))
mat('walc',tex='ra_ornw.jpg',nrm='ra_orn_n.png',rough=.38,ns=.9,bakecol=WAL,web=V_(cut=2.)); mat('walf',tex='rr_flute.jpg',nrm='rr_flute_n.png',rough=.38,ns=.9,bakecol=WAL,web=V_(cut=2.,sharp=60,tint=(1.40,1.60,1.85))); mat('beam',tex='ra_beam.jpg',nrm='ra_beam_n.png',rough=.36,ns=.9,bakecol=WAL,web=V_(cut=3.2))
mat('gild',tex='ra_orn.jpg',nrm='ra_orn_n.png',rough=.36,metal=.72,ns=.9,bakecol=GI,web=G_(cut=2.6,env=1.5)); mat('app',tex='ra_app.png',nrm='ra_app_n.png',rough=.36,metal=.72,ns=.9,alpha=True,bakecol=GI,web=G_(env=1.5)); mat('giltp',(.66,.46,.20),.34,.75,web=G_(cut=4.,env=1.5)); mat('gal',tex='ra_gal.png',nrm='ra_gal_n.png',rough=.34,metal=.72,ns=.8,alpha=True,two=True,bakecol=GI,web=G_(env=1.5)); mat('ormb',(.64,.44,.19),.32,.80,web=G_(sharp=60,env=1.4)); mat('brass',(.70,.50,.23),.24,1.,web=G_())
mat('ceil',CR,.7,lm=True,web=P_()); mat('cmould',CR,.7,web=P_(cut=2.6)); mat('plas',tex='ra_plas.png',nrm='ra_plas_n.png',rough=.7,ns=.8,alpha=True,bakecol=CR,web=P_(cut=3.2))
mat('carpet',tex='ra_carp.jpg',nrm='ra_carp_n.png',rough=.95,ns=.8,lm=True,bakecol=L_(221,165,175),web=dict(k='pile')); mat('lino',L_(120,90,66),.5,lm=True,web=P_())
mat('tap',tex='ra_tap.jpg',nrm='ra_tap_n.png',rough=.9,ns=.7,bakecol=L_(200,190,157),web=dict(k='cloth',cut=1.6)); mat('gimp',tex='ra_gimp.jpg',nrm='ra_gimp_n.png',rough=.85,ns=.8,bakecol=L_(200,185,140),web=dict(k='cloth',cut=1.6))
mat('silk',tex='ra_silk.jpg',nrm='ra_silk_n.png',rough=.50,ns=.6,two=True,bakecol=L_(205,185,147),web=dict(k='cloth',cut=2.6))
mat('marb',tex='ra_marb.jpg',rough=.14,lm=True,bakecol=L_(190,170,165),web=dict(k='glaze')); mat('mirror',(.66,.67,.66),.02,1.,web=dict(k='mirror')); mat('ttop',tex='ra_wal.jpg',rough=.18,bakecol=L_(118,84,54),web=V_(cut=1.6,tint=(.66,.58,.52)))
LN=(.845,.82,.76); mat('cloth',tex='tf_dam.jpg',nrm='tf_dam_n.png',rough=.72,ns=.55,bakecol=LN,web=dict(cut=1.6,k='linen')); mat('napkin',tex='tf_dam.jpg',nrm='tf_dam_n.png',rough=.74,ns=.5,two=True,bakecol=LN,web=dict(k='linen',cut=9.)); mat('chinap',tex='ra_plate.jpg',rough=.12,bakecol=(.78,.77,.70),web=dict(k='glaze',cut=9.,sharp=60)); mat('chinaw',(.86,.85,.815),.14,web=dict(k='glaze')); mat('cutsilver',tex='tf_cut.png',nrm='tf_cut_n.png',rough=.20,metal=1.,ns=1.,alpha=True,two=True,bakecol=(.80,.79,.76),web=dict(cut=9.,tint=(1.08,1.18,1.32))); mat('silver',(.80,.79,.76),.18,1.,web=dict(sharp=60)); mat('silp',(.86,.85,.82),.15,1.,web=dict(sharp=60,k='metal'))
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('crys',(.80,.84,.86),.05,.80,web=dict(k='metal',sharp=14)); mat('shade',tex='ra_shade.jpg',rough=.7,emit=1.30,two=True,web=dict(glow=False)); mat('obsc',(.60,.63,.56),.35,web=dict(k='glaze')); mat('cafev',tex='ra_cafe.jpg',rough=.9,emit=1.5,two=True,web=dict(glow=False))
mat('glass',(1,1,1),.3,tex='rr_glass.jpg',emit=2.2); mat('opal',(1,.87,.68),.3,emit=2.4); mat('orm',(.64,.44,.19),.34,.80,web=G_(sharp=60,env=1.4)); mat('wax',(.86,.82,.70),.5,web=P_())
mat('bloom',tex='ra_bloom.png',rough=.75,alpha=True,two=True,bakecol=(.42,.20,.21),web=P_()); mat('leafg',(.075,.145,.045),.55,two=True); mat('frond',tex='tf_kentia.png',rough=.45,alpha=True,two=True,bakecol=(.065,.115,.036)); mat('soil',(.03,.02,.014),.95); mat('stalk',(.09,.15,.045),.6); mat('slot',(.022,.014,.010),.8); mat('card',(.84,.81,.72),.7); mat('fruit',(.50,.18,.05),.4,web=dict(sharp=70)); mat('fruitg',(.36,.33,.075),.32,web=dict(sharp=70)); mat('grape',(.10,.05,.13),.35,web=dict(sharp=80))
AFT=WY(YA,1); FWD=WY(YF,-1); HUL=WX(XP,1); STB=WX(XS,-1); CE=lambda u,v,d:(u,v,HB-d); CV=lambda u,v,d:(v,u,HB-d); PL=lambda u,v,d:(u,v,HC-d)
ROW=dict(leaf=(0,192),bead=(192,64),rope=(256,64),scroll=(320,256),laur=(576,128),egg=(704,128),ribb=(832,96),chain=(928,96)); tv=lambda r,q:1-(ROW[r][0]+(.02+.96*q)*ROW[r][1])/1024.; ln=lambda r,w:2048./ROW[r][1]*w   # carved strips in ra_orn: first pixel, height; feet to one picture length when the strip is w wide
AP=dict(crest=(0,0,660,232,.90),drop=(660,0,80,880,.115),ovt=(0,232,420,300,.66),pend=(0,536,420,270,.50),wre=(430,230,220,384,.27),ros=(430,620,200,200,.22),bow=(16,822,268,202,.42),vol=(760,20,200,200,.165))
def app(n,F,u,v,d,k=1.,m='app'):   # an applied ornament: u its middle, v its foot
    x,y,w,h,f=AP[n]; f*=k; g=f*h/w; quad(m,[F(*q,d) for q in R(u-f/2,u+f/2,v,v+g)],[(a/1024,1-b/1024) for a,b in((x,y+h),(x+w,y+h),(x+w,y),(x,y))]); return g
def inset(P):
    p=np.asarray(P,float); d=np.roll(p,-1,0)-p; L=np.hypot(*d.T); d/=L[:,None]; N=np.c_[-d[:,1],d[:,0]]; k=np.roll(N,1,0)+N; k/=np.linalg.norm(k,axis=1)[:,None]; k/=np.clip((k*N).sum(1),.3,1)[:,None]; return p,d,L,k
def gring(F,P,prof,r,w,m='gild'):   # carved band round a polygon that runs anticlockwise. prof: (inset, depth); the strip r is w wide
    p,d,L,k=inset(P); n=len(p); q0=prof[0][0]; l=ln(r,w)
    for i in range(n): j=(i+1)%n; grid(m,[[F(*(p[c]+k[c]*q),h) for q,h in prof] for c in(i,j)],[[((s*L[i]+(k[c]@d[i])*q)/l+i*.37,tv(r,1-min(1,max(0,abs(q-q0)/w)))) for q,h in prof] for s,c in((0,i),(1,j))])
def band(F,u0,u1,v0,v1,r,D=(0,.03,0),m='gild',step=2.6,l=None,o=0.):   # carved band along u
    n=max(1,math.ceil(abs(u1-u0)/step)); l=l or ln(r,abs(v1-v0)); V=np.linspace(0,1,len(D)); X=np.linspace(u0,u1,n+1); grid(m,[[F(u,v0+(v1-v0)*t,d) for t,d in zip(V,D)] for u in X],[[(u/l+o,tv(r,1-t)) for t in V] for u in X])
def dense(P,closed=False,step=3.):
    P=[np.array(p,float) for p in P]; o=[]
    for a,b in zip(P,P[1:]+(P[:1] if closed else [])): n=max(1,round(np.linalg.norm(b-a)/step)); o+=[a+(b-a)*t/n for t in range(n)]
    return [(*q,0.) for q in o+([] if closed else [P[-1]])]
# ---------------- walnut walls: a large panel of V-shaped veneers in a carved and gilded frame, then a narrow one, and so on (H1840: middles 3.5 ft apart; no dado rail)
E_,EH,Z0,Z1,GAP=.075,.42,3.30,7.25,.35; PFR=[(0,0),(.012,.045),(.055,.060),(.125,.042),(.165,.050),(.19,.004)]; BR=[]
def wframe(F,a,b,z0=Z0,z1=Z1): gring(F,[(a+E_,z0),(b-E_,z0),(b-E_,z1-EH),(b,z1-EH),(b,z1),(a,z1),(a,z1-EH),(a+E_,z1-EH)],PFR,'leaf',.19)
def dado(F,a,b,z0=.56,z1=3.05): ring('wal',F,[(a,z0),(b,z0),(b,z1-.20),(b-.06,z1-.15),(b-.20,z1),(a+.20,z1),(a+.06,z1-.15),(a,z1-.20)],[(0,0),(.004,.026),(.04,.034),(.07,.002)])
def wide(F,a,b,br=False,low=True,z0=Z0,z1=Z1,crest=True):
    c=(a+b)/2; wframe(F,a,b,z0,z1); y0,y1=z0+.165,z1-.165; k=(b-a)/2-E_-.165
    for s in(-1,1): rect('chev',F,*sorted((c,c+s*k)),y0,y1,.022,uv=((0,k/1.05) if s>0 else (k/1.05,0))+(0,(y1-y0)/2.1))
    if crest: app('crest',F,c,z1-.05,.058); [app('drop',F,c+s*((b-a)/2-.005),z1-EH-.04-1.265,.030) for s in(-1,1)]
    if low: dado(F,a+E_,b-E_)
    if br: BR.append((F,c))
def narrow(F,a,b,z0=.56,z1=Z1): ring('giltp',F,R(a,b,z0,z1),[(0,0),(.008,.024),(.030,.024),(.036,0)])
NW=dict(N=.68,W=2.12)
def bays(F,u0,u1,pat,br=(),low=True):
    n=len(pat); t=sum(NW[q] for q in pat); s=min(1.14,(u1-u0-GAP*(n+1))/t); g=(u1-u0-s*t)/(n+1); u=u0+g; i=0
    for q in pat:
        w=NW[q]*s
        if q=='W': wide(F,u,u+w,i in br,low); i+=1
        else: narrow(F,u,u+w,.56 if low else Z0)
        u+=w+g
W_=lambda F,a,b,holes=():wallr('wall',F,a,b,0,HB+.05,holes,turn=True)
# ---------------- partitions with oval openings, seen through from both sides
RU,RV,OZ,OW=.80,1.60,5.26,1.125; hole=lambda c:(c-RU-.075,c+RU+.075,Z0+.165,Z1-.165)
def oval(F,c):   # one face
    a,b,z0,z1=hole(c); wframe(F,c-OW,c+OW); C=[(b,z0),(b,z1),(a,z1),(a,z0)]; A=[math.atan2((z-OZ)/RV,(u-c)/RU) for u,z in C]; G=[]
    for i in range(4):
        j=(i+1)%4; t0,t1=A[i],A[j]; t1+=2*pi*(t1<t0)
        for k in range(8): f=k/8; t=t0+(t1-t0)*f; G.append(((c+RU*math.cos(t),OZ+RV*math.sin(t)),(C[i][0]+(C[j][0]-C[i][0])*f,C[i][1]+(C[j][1]-C[i][1])*f)))
    G.append(G[0]); [quad('wal',[F(*p,0) for p in(q[0],q[1],r[1],r[0])],[(p[1]/4,p[0]/2) for p in(q[0],q[1],r[1],r[0])]) for q,r in zip(G,G[1:])]
    T=np.linspace(0,2*pi,41); E=lambda t,q:(c+(RU+q)*math.cos(t),OZ+(RV+q)*math.sin(t)); L=np.r_[0,np.cumsum([math.dist(E(p,0),E(q,0)) for p,q in zip(T,T[1:])])]; pf=[(0,-.02),(-.004,.030),(.030,.056),(.066,.030),(.072,0)]
    grid('gild',[[F(*E(t,q),d) for q,d in pf] for t in T],[[(l/ln('bead',.09),tv('bead',min(1,max(0,i/4)))) for i in range(5)] for l in L]); app('crest',F,c,Z1-.05,.058); app('ovt',F,c,OZ+RV-.10,.064); app('pend',F,c,OZ-RV-.18,.064); dado(F,c-OW+E_,c+OW-E_)
def part(F,G,u0,u1,T,cs):   # F, G: its faces, T apart
    H=[hole(c) for c in cs]; [W_(f,u0,u1,H) for f in(F,G)]; t=np.linspace(0,2*pi,33)
    for c in cs: [oval(f,c) for f in(F,G)]; grid('wal',[[F(c+RU*math.cos(a),OZ+RV*math.sin(a),-T*q) for q in(0,1)] for a in t],[[(a*.3,q*T/2) for q in(0,1)] for a in t])
S0,S1=-28.15,-27.60; SA,SF=(YA,-327.5),(-302.1,YF); WG=.30; WP,WS=(XP,-39.93),(22.15,28.12); CA,CF_,CW=(-335.15,-330.95),(-299.90,-295.70),{0:-42.66,1:25.0}
part(WX(S0,-1),WX(S1,1),*SA,S1-S0,CA); part(WX(S0,-1),WX(S1,1),*SF,S1-S0,CF_); [rect('wal',WY(y,s),S0,S1,0,HB+.05,turn=True) for y,s in((SA[1],1),(SF[0],-1))]
for F in(WX(S0,-1),WX(S1,1)): narrow(F,-333.47,-332.63); BR.append((F,-333.05)); narrow(F,-329.25,-328.35); narrow(F,-337.95,-336.72); narrow(F,-298.22,-297.38); BR.append((F,-297.80)); narrow(F,-301.72,-301.30)
for i,(a,b) in enumerate((WP,WS)):
    for y in(Y1+.03,Y2): part(WY(y-WG,-1),WY(y+WG,1),a,b if y<-315 or i==0 else 28.04,2*WG,(CW[i],)); x,s=((b,1),(a,-1))[i]; rect('wal',WX(x,s),y-WG,y+WG,0,HB+.05,turn=True); [[narrow(F,CW[i]+q*(OW+.42)-.27,CW[i]+q*(OW+.42)+.27) for q in(-1,1)] for F in(WY(y-WG,-1),WY(y+WG,1))]
# ---------------- walls
D2,D3,D1=(-14.02,-10.82),(10.875,13.325),(-295.4,-292.2); DH=6.62; PY=((-334.4,-331.3,-328.4),(-319.2,-316.2,-313.1),(-304.1,-301.0,-298.0)); PZ=(3.80,6.72); PW=.875
for ys,(a,b) in zip(PY,((YA,Y1-.27),(Y1+.33,Y2-WG),(Y2+WG,YF))): W_(HUL,a,b,[(y-PW,y+PW,*PZ) for y in ys])
VX,VS,VY,VP=(19.3,21.95),21.95,-291.05,10.75; YC=-296.70; BAY=[(28.12,-323.50),(28.60,-322.30),(30.30,-319.40),(30.30,-313.00),(28.60,-310.10),(28.04,-308.90)]; WZ=(2.80,6.22); WW=2.915; WC=(-331.5,-316.2,-301.4)
W_(AFT,XP,S0); W_(AFT,S1,-10.1); W_(WX(-10.1,-1),YA,-327.2); W_(WY(-327.2,1),-10.1,-9.05); W_(WX(-9.05,1),-332.2,-327.2); W_(WY(-332.2,1),-9.05,9.2); W_(WX(9.2,-1),-332.2,-327.3); W_(WY(-327.3,1),9.2,10.3); W_(WX(10.3,1),YA,-327.3); W_(AFT,10.3,XS)
W_(STB,YA,Y1-.27,[(WC[0]-WW,WC[0]+WW,*WZ)]); W_(STB,Y2+WG,YC,[(WC[2]-WW,WC[2]+WW,*WZ)])
def seg(p,q): p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); t=(q-p)/L; n=np.array((-t[1],t[0])); return (lambda u,v,d:(*(p+t*u+n*d),v)),L   # the room to the left of p-q
for p,q in zip(BAY,BAY[1:]):
    F,L=seg(p,q); W_(F,0,L,[(L/2-WW,L/2+WW,*WZ)] if p[0]==q[0] else ())
    if 3<L<4: bays(F,.05,L-.05,'W')
    if p[0]==q[0]: BF=F; BL=L
W_(WY(YC,-1),VX[0],XS); W_(WY(-296.3,1),*VX); W_(WX(VX[0],-1),YC,-296.3); W_(WX(VS,-1),-296.3,VY,[(*D1,0,DH)]); W_(WY(VY,-1),VP,VS,[(*D3,0,DH)]); W_(WX(VP,1),YF,VY); W_(FWD,S1,VP,[(*D2,0,DH)]); W_(FWD,XP,S0)
bays(AFT,XP,S0,'WNWNWNWNWN',(1,3)); bays(AFT,S1,-10.1,'NWNWNWNWNW',(1,3)); bays(WX(-10.1,-1),YA,-327.2,'NWNWNWN',(1,)); bays(WX(-9.05,1),-332.2,-327.2,'NWN'); bays(WY(-332.2,1),-9.05,9.2,'NWNWNWNWNWN',(1,3)); bays(WX(9.2,-1),-332.2,-327.3,'NWN'); bays(WX(10.3,1),YA,-327.3,'NWNWNWN',(1,)); bays(AFT,10.3,XS,'WNWNWNWNW',(1,3))
bays(FWD,XP,S0,'WNWNWNWNWN',(1,3)); bays(FWD,S1,-15.1,'NWNWNWN',(1,)); bays(WY(YC,-1),VX[0]+.05,XS,'NWNWN',(0,)); bays(WY(VY,-1),D3[1]+.45,VS,'NWNWN'); bays(WX(VP,1),YF,VY,'W'); narrow(FWD,9.80,10.48)
for ys,(a,b) in zip(PY,((YA,Y1-.27),(Y1+.33,Y2-WG),(Y2+WG,YF))):
    l,h=ys[0]-4.875+3.0,ys[2]+4.875-3.0; bays(HUL,a,ys[0]-1.95,'N'); bays(HUL,ys[2]+1.95,b,'N'); [ring('giltp',HUL,R(m-.34,m+.34,PZ[0]-.05,PZ[1]+.05),[(0,0),(.008,.024),(.030,.024),(.036,0)]) for m in((ys[0]+ys[1])/2,(ys[1]+ys[2])/2)]; [dado(HUL,y-1.12,y+1.12,.56,3.35) for y in ys]
bays(STB,YA,WC[0]-3.85,'W'); bays(STB,WC[0]+3.85,Y1-.27,'W'); bays(STB,Y2+WG,WC[2]-3.85,'W'); [dado(STB,c+k-.88,c+k+.88,.56,2.45) for c in(WC[0],WC[2]) for k in(-1.95,0,1.95)]; [dado(BF,BL/2+k-.88,BL/2+k+.88,.56,2.45) for k in(-1.95,0,1.95)]
# the whole foot of the walls in one run, clockwise, so that the room lies to the right
FOOT=[(VS,D1[0]-.34),(VS,-296.3),(VX[0],-296.3),(VX[0],YC),(XS,YC),(XS,Y2+WG),(WS[0],Y2+WG),(WS[0],Y2-WG),(28.04,Y2-WG),*BAY[::-1][1:-1],(28.12,Y1+.33),(WS[0],Y1+.33),(WS[0],Y1-.27),(XS,Y1-.27),(XS,YA),(10.3,YA),(10.3,-327.3),(9.2,-327.3),(9.2,-332.2),(-9.05,-332.2),(-9.05,-327.2),(-10.1,-327.2),(-10.1,YA),(S1,YA),(S1,SA[1]),(S0,SA[1]),(S0,YA),(XP,YA),(XP,Y1-.27),(WP[1],Y1-.27),(WP[1],Y1+.33),(XP,Y1+.33),(XP,Y2-WG),(WP[1],Y2-WG),(WP[1],Y2+WG),(XP,Y2+WG),(XP,YF),(S0,YF),(S0,SF[0]),(S1,SF[0]),(S1,YF),(D2[0]-.34,YF)]
SK=[(0,.50),(.022,.495),(.030,.455),(.052,.43),(.055,.40)]; SB=[(.055,.40),(.062,.395),(.062,0)]
for P in(FOOT,[(D2[1]+.34,YF),(-9.6,YF)],[(9.36,YF),(VP,YF),(VP,VY)],[(D3[1]+.34,VY),(VS,VY),(VS,D1[1]+.34)]): Q=dense(P); sweep('wal',Q,SK,caps=False); sweep('dkw',Q,SB,caps=False)
# ---------------- beams and cornice: gilt rope, polished cove, reeds bound with ribbon (H1840); the same section along the walls
PB=[(0,HB),(.020,HB+.012),(.026,7.985)]; PC=[(.026,7.985),(.050,7.99),(.060,8.06),(.105,8.145),(.180,8.205),(.232,8.222)]; PR=[(.232,8.222),(.244,8.262),(.272,8.268),(.275,HC)]
x0,x1,x2,x3,x4,x5,x6,x7=XP,XL-hb,XL+hb,XN-hb,XN+hb,XM-hb,XM+hb,XR-hb; x8=XR+hb; ya,yb,yc,yd=Y1-hb,Y1+hb,Y2-hb,Y2+hb; rc=lambda a,b,c,e:[(a,c),(a,e),(b,e),(b,c)]; YV=-294.5
LOOPS=dict(A1=rc(x0,x1,YA,ya),A2=rc(x2,-10.1,YA,ya),AR=rc(-9.05,9.2,-332.2,ya),A4=rc(10.3,XS,YA,ya),B1=rc(x0,x1,yb,yc),B2=rc(x2,x3,yb,yc),B3=rc(x4,x5,yb,yc),B4=rc(x6,x7,yb,yc),B5=[(x8,yb),(x8,yc),(28.04,yc),*BAY[::-1][1:-1],(28.12,yb)],C1=rc(x0,x1,yd,YF),C2=rc(x2,x3,yd,YF),C3=rc(x4,x5,yd,YF),C4=rc(x6,x7,yd,YF),C5=[(x8,yd),(x8,YV),(VX[0],YV),(VX[0],YC),(XS,YC),(XS,yd)],V=[(VP,YF+.3),(VP,VY),(VS,VY),(VS,-296.3),(VX[0]+.3,-296.3),(VX[0]+.3,YF+.3)])
for k,P in LOOPS.items():
    Q=dense(P,True); L=sum(math.dist(p,q) for p,q in zip(P,P[1:]+P[:1])); n=max(4,round(L/1.48)); sweep('beam',Q,PB,closed=True,uvs=(lambda l,L=L,n=n:np.asarray(l)/L*n+.25,lambda t:min(1,max(0,(t-.08)/.92)))); sweep('cove',Q,PC,closed=True); sweep('gild',Q,PR,closed=True,uvs=(lambda l,L=L:np.asarray(l)/L*round(L/2.4),lambda t:tv('rope',1-min(1,max(0,t)))))
def flat(m,z,P,s=(4.,2.),up=False,turn=False): P=P if (sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))>0)==up else P[::-1]; KEEP.add(CID[0]); add(m,[(*p,z) for p in P],[tuple(range(len(P)))],[[(p[1]/s[0],p[0]/s[1]) if turn else (p[0]/s[0],p[1]/s[1]) for p in P]])
r_=.27; RC=lambda k:(LOOPS[k][0][0]+r_,LOOPS[k][2][0]-r_,LOOPS[k][0][1]+r_,LOOPS[k][2][1]-r_)
for k in('A1','A2','AR','A4','B1','B2','B3','B4','C1','C2','C3','C4'): flat('ceil',HC,rc(*RC(k)))
flat('ceil',HC,rc(x8+r_,27.75,yb+r_,yc-r_)); flat('ceil',HC,[(27.75,-323.9),(27.75,-308.5),(30.3,-313.),(30.3,-319.4)]); flat('ceil',HC,rc(x8+r_,VX[0]-r_,yd+r_,YV-r_)); flat('ceil',HC,rc(VX[0]-r_,XS-r_,yd+r_,YC-r_)); flat('ceil',HC,rc(VP+r_,VS-r_,YF+.3+r_,VY-r_)); flat('ceil',HC,rc(VX[0]+.3+r_,VS-r_,-296.3+r_,YF+.3+r_))
SO=lambda a,b,c,e,t=False:flat('wall',HB,rc(a,b,c,e),turn=t); VT=[XP,x1,x2,x3,x4,x5,x6,x7,x8,XS]
for y in(Y1,Y2): [SO(a,b,y-hb,y+hb) for a,b in((XP,XL),(XL,XN),(XN,XR),(XR,28.1))]
for a,b in((x1,x2),(x3,x4),(x7,x8)): SO(a,b,yb,yc,True); SO(a,b,yd,YF,True)
SO(x5,x6,yb,yc,True); SO(x5,x6,yd,YF,True); SO(x1,x2,YA,ya,True); SO(-10.1,-9.05,-327.2,ya,True); SO(9.2,10.3,-327.3,ya,True); SO(VP-.75,VX[0]+.3,YV,YF+.3); SO(VX[0],VX[0]+.3,YC,YV,True)
def edging(F,u0,u1,c):   # leaves under both edges of a beam; they stop a foot before the columns (H1840)
    for s in(-1,1): a=c+s*(hb-.030); band(F,u0+.85,u1-.85,a,a-s*.085,'egg',(0,.022,.004),step=3.4)
for y in(Y1,Y2): [edging(CE,a,b,y) for a,b in((-39.33,XL),(XL,XN),(XN,XM),(XM,XR),(XR,21.7)) if y==Y1 or a not in(XN,XM)]
edging(CE,XN,XR,Y2); [edging(CV,a,b,x) for x,a,b in((XL,Y1,Y2),(XN,Y1,Y2),(XR,Y1,Y2),(XM,Y1,-314.7),(XM,-314.7,-305.5),(XL,Y2,-302.47),(XN,Y2,-299.),(XM,-305.5,-298.5),(XR,Y2,-299.))]
# ---------------- plaster: laurel along the beams, a wreath of roses round every lamp
def strip(P,w,row,closed,z=.014,L=2.):
    Q=dense(P,closed,2.6); N=offs(Q,closed); Q=np.array(Q)
    if closed: Q=np.r_[Q,Q[:1]]; N=np.r_[N,N[:1]]
    l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; k=max(1,round(l[-1]/L))/l[-1] if closed else 1/L; v=(.997,.6905); KEEP.add(CID[0]); grid('plas',[[(*(q[:2]+n*s*w/2),HC-z) for s in(1,-1)] for q,n in zip(Q,N)],[[(a*k,t) for t in v] for a in l],flip=True)
def rrect(a,b,c,e,r,n=7): return [(x+r*math.cos(t),y+r*math.sin(t)) for x,y,t0 in((a+r,c+r,-pi/2),(a+r,e-r,pi),(b-r,e-r,pi/2),(b-r,c+r,0)) for t in np.linspace(t0,t0-pi/2,n)]
for k in LOOPS:
    if k in('B5','C5'): a,b,c,e=(x8+r_,27.3,yb+r_,yc-r_) if k=='B5' else (x8+r_,XS-r_,yd+r_,YC-r_)
    elif k=='V': a,b,c,e=VP+r_,VS-r_,YF+.3+r_,VY-r_
    else: a,b,c,e=RC(k)
    strip(rc(a+.55,b-.55,c+.55,e-.55),.3125,0,True)
    if min(b-a,e-c)>9: strip(rrect(a+1.35,b-1.35,c+1.35,e-1.35,min(3.1,(e-c)/2-1.4)),.3125,0,True)
@piece('ra_wreath',6.2,6.2,.05,body=(),src='H1840: ring of plaster and a four-lobed wreath of roses round a lamp')
def wreath(lo=False):
    lathe('cmould',[(1.165,0),(1.19,-.040),(1.235,-.022),(1.275,-.042),(1.33,0)] if not lo else [(1.165,0),(1.24,-.04),(1.33,0)],(0,0,0),40 if not lo else 16)
    n=40 if not lo else 16; T=np.linspace(pi/4,pi/4+2*pi,n+1)[:-1]; P=np.array([((1.46+1.26*math.sin(2*(t-pi/4)%pi)**.62)*math.cos(t),(1.46+1.26*math.sin(2*(t-pi/4)%pi)**.62)*math.sin(t)) for t in T]); N=np.roll(P,-1,0)-np.roll(P,1,0); N/=np.linalg.norm(N,axis=1)[:,None]; N=np.c_[-N[:,1],N[:,0]]; l=np.r_[0,np.cumsum(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))]; k=round(l[-1]/2.)/l[-1]; KEEP.add(CID[0]); grid('plas',[[(*(P[i%n]+N[i%n]*s*.215),-.014) for s in(1,-1)] for i in range(n+1)],[[(l[i]*k,t) for t in(.6855,.2525)] for i in range(n+1)])
    for i in range(4): t=pi/4+i*pi/2; c,s=math.cos(t),math.sin(t); KEEP.add(CID[0]); quad('plas',[(c*r-s*w,s*r+c*w,-.017) for r,w in((1.32,.125),(2.34,.125),(2.34,-.125),(1.32,-.125))],[(.002+.5*(i%2),.248),(.498+.5*(i%2),.248),(.498+.5*(i%2),.002),(.002+.5*(i%2),.002)])
far('ra_wreath')(lambda:wreath(True))
# ---------------- bowls of cut glass in gilt metal: a ring on the ceiling, a rim on S-hooks, chains and tassels (H1840, H1575; 'chased metal gilt and crystals')
@piece('ra_bowl',1.6,1.6,1.45,body=(),src='H1840: rim 1.54 ft across at 7.55 ft, foot at 6.95 ft')
def bowl(lo=False):
    n=28 if not lo else 10; lathe('orm',[(.36,0),(.50,-.012),(.525,-.055),(.505,-.085),(.47,-.10),(.40,-.085),(.36,-.03)] if not lo else [(.36,0),(.52,-.04),(.38,-.09)],(0,0,0),n); lathe('orm',[(.700,-.715),(.745,-.700),(.775,-.735),(.775,-.775),(.745,-.800),(.712,-.808)] if not lo else [(.70,-.71),(.775,-.75),(.71,-.80)],(0,0,0),n)
    B=[(.712,-.790),(.705,-.880),(.660,-.985),(.575,-1.090),(.450,-1.180),(.300,-1.245),(.135,-1.275)] if not lo else [(.712,-.79),(.62,-1.04),(.135,-1.275)]; T=np.linspace(0,2*pi,n+1); pr=np.array(B); L=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; L/=L[-1]; grid('glass',[[(r*math.cos(a),r*math.sin(a),z) for r,z in B] for a in T],[[(a/(2*pi),1-l) for l in L] for a in T])
    lathe('orm',[(.150,-1.262),(.155,-1.290),(.105,-1.320),(.050,-1.335),(.040,-1.365),(0,-1.385)] if not lo else [(.15,-1.265),(0,-1.38)],(0,0,0),12 if not lo else 6)
    if lo: return
    for i in range(6):
        a=i*pi/3; c,s=math.cos(a),math.sin(a); tube('orm',[(c*r,s*r,z) for r,z in((.50,-.055),(.60,-.10),(.66,-.27),(.70,-.52),(.80,-.60),(.835,-.68),(.78,-.735))],(.016,.018,.018,.020,.022,.018,.012),4,cap=False); lathe('orm',[(0,-.80),(.022,-.82),(.012,-.85),(.034,-.95),(.028,-1.0),(0,-1.01)],(c*.795,s*.795,0),5)
        tube('orm',[((.79-.012*math.sin(q*pi))*math.cos(a+q*pi/3),(.79-.012*math.sin(q*pi))*math.sin(a+q*pi/3),-.80-.135*math.sin(q*pi)) for q in np.linspace(0,1,7)],.013,3,cap=False)
far('ra_bowl')(lambda:bowl(True))
mid=lambda k:((LOOPS[k][0][0]+LOOPS[k][2][0])/2,(LOOPS[k][0][1]+LOOPS[k][2][1])/2); LP=[(*mid('B2'),1.),(*mid('A1'),1.),(*mid('A2'),1.),(-4.6,-328.2,.62),(4.75,-328.2,.62),(*mid('A4'),1.),(*mid('B1'),1.),(*mid('B3'),.72),(*mid('B4'),.72),((x8+XS)/2,-316.2,1.),(*mid('C1'),1.),(*mid('C2'),1.),(*mid('C3'),.72),(*mid('C4'),.72),((x8+XS)/2,-302.4,1.),(16.2,-292.5,.34)]; LC,LE=(1,.91,.78),520
for i,(x,y,k) in enumerate(LP): put('ra_bowl',x,y,HC); i<15 and i not in(3,4) and put('ra_wreath',x,y,HC); lamp(x,y,HC-1.02,LE*k,LC,.40)
# ---------------- columns: reeded, wound with two gilt ribbons that cross (H1840: .55 ft through, one turn in 1.45 ft)
COL=[(XN,Y2,90),(XL,Y1,0),(XL,Y2,0),(XL,-302.47,0),(XN,Y1,90),(XM,Y1,-90),(XM,-314.7,0),(XM,-305.5,90),(XR,Y1,180),(XR,Y2,0),(-39.33,Y2,-90),(21.65,Y2,180)]; COW=[(-39.33,Y1,90),(XL,-326.9,0),(XN,-326.85,180),(XR,-326.9,-90),(21.73,Y1,0)]   # places from Titanic's plan. In the photographs the ribbons cross at the bow and stern side of some columns and at the ship's sides of others: the first five and the first two of the second list follow them, the rest are varied
def column(lo=False,pitch=1.52):
    lathe('dkw',[(.375,0),(.375,.265),(.350,.300),(.335,.32)] if not lo else [(.37,0),(.35,.32)],(0,0,0),20 if not lo else 8); lathe('ormb',[(.325,.32),(.345,.365),(.350,.44),(.330,.50),(.290,.525),(.285,.55),(.302,.575),(.297,.60),(.272,.62)] if not lo else [(.34,.32),(.33,.50),(.27,.62)],(0,0,0),20 if not lo else 8)
    r=lambda z:.262+.014*(z-.62)/6.62; ZS=7.08
    if lo: lathe('wal',[(.262,.62),(.276,ZS)],(0,0,0),10)
    else:
        G=[];U=[]
        for i in range(61): a=i/60*2*pi; k=1.0 if i%3 else .905; G.append([(r(z)*k*math.cos(a),r(z)*k*math.sin(a),z) for z in(.62,2.8,5.0,ZS)]); U.append([(z/4,i*.029) for z in(.62,2.8,5.0,ZS)])
        grid('walr',G,U); q=-2.2; ball('brass',(.372*math.cos(q),.372*math.sin(q),.165),(.052,.052,.052),n=3,m=8); ball('chinaw',(.392*math.cos(q),.392*math.sin(q),.165),(.040,.040,.040),n=3,m=7)
    z0,z1=.66,ZS-.03; L=(z1-z0)*math.hypot(1,2*pi*.28/pitch)
    for s in(1,-1):
        n=int(round((16 if not lo else 12)*(z1-z0)/pitch)); z=np.linspace(z0,z1,n+1); t=(z-z0)/pitch*2*pi*s+pi/2; sl=2*pi*.28/pitch; h=.066*math.hypot(1,sl)/sl; tw=0.; O=((-1,.004),(-.55,.022),(.55,.022),(1,.004)) if not lo else ((-1,.024),(1,.024)); grid('gild',[[((r(q)+d+.006*(s>0))*math.cos(a),(r(q)+d+.006*(s>0))*math.sin(a),min(ZS,max(.62,q+w*h))) for w,d in O] for q,a in zip(z,t)],[[((q-z0)/(z1-z0)*L/ln('ribb',.13)+.37*(s>0),tv('ribb',.5+w*.49)) for w,d in O] for q in z])
    lathe('ormb',[(.272,ZS),(.306,ZS+.008),(.316,ZS+.030),(.304,ZS+.055),(.288,ZS+.066),(.284,ZS+.14),(.286,ZS+.215),(.300,ZS+.235),(.292,7.34)] if not lo else [(.28,ZS),(.31,ZS+.03),(.285,ZS+.07),(.29,7.34)],(0,0,0),20 if not lo else 8); T=np.linspace(0,2*pi,(24 if not lo else 8)+1); pf=[(.292,7.34),(.345,7.375),(.392,7.44),(.405,7.50),(.385,7.54)] if not lo else [(.292,7.34),(.40,7.52)]; grid('gild',[[(q*math.cos(a),q*math.sin(a),z) for q,z in pf] for a in T],[[(a/(2*pi)*1.125,tv('egg',1-i/(len(pf)-1))) for i in range(len(pf))] for a in T])
    for h,z0,z1 in((.430,7.54,7.585),(.495,7.66,7.70),(.455,7.70,HB)): box('wal',-h,h,-h,h,z0,z1,skip='+z' if z1<HB else '+z,-z')
    for F in(WX(.44,1),WX(-.44,-1),WY(.44,1),WY(-.44,-1)): band(F,-.495,.495,7.585,7.66,'leaf',(0,.055),l=ln('leaf',.09))
mat('walr',tex='ra_wal.jpg',rough=.34,bakecol=WAL,web=V_(cut=3.,sharp=50))
def shaft(name,pitch,at):   # the square top must stay square to the ship: quarter turns only
    piece(name,1.,1.,HB,body=[(-.36,.36,-.36,.36,0,HB)],src='H1840',zc=5.)(lambda:column(False,pitch)); far(name)(lambda:column(True,pitch)); [put(name,x,y,0,g) for x,y,g in at]
shaft('ra_standcol',1.52,COL); shaft('ra_standcow',2.20,COW)   # one turn in 1.52 ft on the free columns, 2.2 ft on two that stand at partitions (H1840, 1212 and 1056 px)
# ---------------- candle brackets, 'cast and finely chased in brass and gilt, and holding candle lamps' (H1840: three candles, 2.57 ft high)
@piece('ra_brack',1.25,.62,2.6,body=(),light=[(0,.62,.42,62,(1,.86,.68),.16)],src='H1840')
def brack(lo=False):
    q=not lo; m='ormb'; F=WY(.055,1); lathe(m,[(0,-.66),(.045,-.62),(.028,-.55),(.085,-.44),(.140,-.27),(.120,-.12),(.055,-.02),(.040,.20),(.070,.32),(.045,.42),(.092,.56),(.108,.66),(.050,.73),(0,.80)] if q else [(0,-.66),(.14,-.27),(.04,.2),(.10,.62),(0,.8)],(0,.115,0),8 if q else 5); app('bow',F,0,.78,.05,1.15)
    for i,(x,y,z,o) in enumerate(((-.50,.24,.10,0),(0,.50,.02,0),(.50,.24,.10,0))):
        d=np.array((x,y,0)); C=[(.0,.115,-.20),(x*.38,.115+(y-.115)*.38,-.33),(x*.80,.115+(y-.115)*.80,-.24),(x*1.02,.115+(y-.115)*1.02,-.04),(x,y,z)]; tube(m,crom(C,4) if q else C[::2],np.linspace(.030,.020,17) if q else .028,6 if q else 3,cap=False); lathe(m,[(.015,z),(.085,z+.035),(.095,z+.06),(.045,z+.07),(.045,z+.13),(.032,z+.14)] if q else [(.02,z),(.09,z+.05),(.03,z+.12)],(x,y,0),8 if q else 5); lathe('wax',[(.031,z+.13),(.031,z+.42),(0,z+.425)] if q else [(.031,z+.12),(.031,z+.42)],(x,y,0),7 if q else 4); lathe('opal',[(.010,z+.42),(.036,z+.47),(.028,z+.54),(0,z+.62)],(x,y,0),6 if q else 4)
    if q:   # a double ribbon hangs from the foot
        for s in(1,-1): tube(m,[(s*.062*math.sin(t*pi*3),.06+.012*s*math.cos(t*pi*3),-.64-t*.60) for t in np.linspace(0,1,16)],.017,4,cap=False)
        ball(m,(0,.06,-1.27),(.030,.03,.05),n=4,m=6); [ball(m,(s*.10,.13,-.30+.12*k),(.055,.05,.06),n=3,m=6) for s in(-1,1) for k in(0,1)]
far('ra_brack')(lambda:brack(True))
for F,c in BR: onwall('ra_brack',F,c,.022,6.02)
# ---------------- windows: three to the Cafe Parisien, 'divided into squares by ornamental metal bars'; to port the ship's own windows
def bars(F,a,b,z0,z1,d,nu,nv,r=.011,ros=True):
    U=[a+(b-a)*i/nu for i in range(1,nu)]; V=[z0+(z1-z0)*i/nv for i in range(1,nv)]; [slab('giltp',F,u-r,u+r,z0,z1,d-.012,d+.012) for u in U]; [slab('giltp',F,a,b,v-r,v+r,d-.012,d+.013) for v in V]; ros and [app('ros',F,u,v-.045,d+.018,.41) for u in U for v in V]
def bigwin(F,c,D):
    a,b=c-WW,c+WW; z0,z1=WZ; jamb('wal',F,a,b,z0,z1,0,-D,True); gring(F,R(a-.19,b+.19,z0-.19,z1+.19),PFR,'leaf',.19); g=-.45*D; w=(2*WW-2*.13)/3
    for i in range(3):
        l=a+i*(w+.13); ring('wal',F,R(l,l+w,z0,z1),[(0,g-.05),(0,g+.045),(.045,g+.05),(.065,g+.02),(.070,g-.02)]); bars(F,l+.07,l+w-.07,z0+.07,z1-.07,g+.01,3,5)
        if i: slab('wal',F,l-.13,l,z0,z1,g-.05,g+.085)
    quad('pane',[F(*q,g-.012) for q in R(a,b,z0,z1)],[(0,0)]*4); n=5; quad('cafev',[F(*q,-.985*D) for q in R(a,b,z0,z1)],[(1,0),(0,0),(0,1),(1,1)])
bigwin(STB,WC[0],.26); bigwin(STB,WC[2],.26); bigwin(BF,BL/2,.42)
for c,x in((WC[0],XS),(WC[1],30.3),(WC[2],XS)): lamp(x+.02,c,4.6,75,(1,.95,.86),5.2,'AREA',h=3.,to=(x-6,c,3.9))
HD=.80
for ys in PY:
    for y in ys:
        a,b=y-PW,y+PW; z0,z1=PZ; jamb('wal',HUL,a,b,z0,z1,0,-.22,True); jamb('cmould',HUL,a,b,z0,z1,-.22,-HD,True); gring(HUL,R(a-.13,b+.13,z0-.13,z1+.13),[(0,0),(.010,.030),(.05,.044),(.105,.030),(.13,.002)],'bead',.13); ring('wal',HUL,R(a,b,z0,z1),[(0,-.20),(0,-.10),(.045,-.095),(.062,-.13),(.066,-.18)]); bars(HUL,a+.066,b-.066,z0+.066,z1-.066,-.145,3,5); quad('pane',[HUL(*q,-.16) for q in R(a,b,z0,z1)],[(0,0)]*4)
        ring('brass',HUL,R(a,b,z0,z1),[(0,-HD),(0,-HD+.07),(.07,-HD+.075),(.10,-HD+.03)]); quad('pane',[HUL(*q,-HD+.02) for q in R(a,b,z0,z1)],[(0,0)]*4); lamp(XP-HD+.12,y,(z0+z1)/2,135,(.93,.97,1.),1.6,'AREA',h=2.7,to=(XP+3,y,4.6))
# curtains of 'plain fawn silk having flowered borders and richly embroidered pelmets', tied back
def curt(F,u0,u1,lead,z1=7.42,zt=3.15,d0=.15):   # lead +1: the border and the free edge are at u1
    n=30; Z=(z1,6.2,4.9,3.9,zt+.12,zt-.10,2.3,1.2,.06); K=(1.,.97,.84,.62,.40,.40,.56,.68,.72); a,b=(u0,u1) if lead>0 else (u1,u0); G=[];U=[]
    for i in range(n+1):
        s=i/n; f=math.cos(2*pi*6*s+.6)*.5+math.cos(2*pi*2.5*s)*.18; G.append([F(a+(b-a)*k*(s**.9),z,d0+(.030+.060*(1-abs(k-.7)*.5))*f+(.05 if .3<k<.5 else 0)) for j,(z,k) in enumerate(zip(Z,K))]); U.append([((1-s)*.5,z/2) for z in Z])
    grid('silk',G,U); w=(b-a)*.40; grid('gimp',[[F(a+w*1.04*q,zt+v+.03*math.sin(q*pi)*-1,d0+.115+.02*math.sin(q*pi)) for v in(-.055,.055)] for q in np.linspace(0,1,7)],[[(q*3,v) for v in(0,1)] for q in np.linspace(0,1,7)]); lathe('gimp',[(0,zt-.62),(.035,zt-.60),(.050,zt-.30),(.030,zt-.27),(.040,zt-.22),(.012,zt-.17),(.010,zt-.02)],F(a+w*.93,0,d0+.17),7)
def pelmet(F,u0,u1,z1=7.66,h=.86,D=.27):   # two garlands to every scallop; a carved and gilded cornice above
    L=u1-u0; n=max(2,round(L/1.9)); N=n*10; H=lambda t:h*(.84+.16*abs(math.sin(pi*n*t))**.7); W=lambda t:D+.016*math.cos(t*6*pi*n); X=[(u0+L*j/N,W(j/N),H(j/N)) for j in range(N+1)]
    for j in range(N): (a,d,q),(b,e,r)=X[j],X[j+1]; k=(j%10)/10; quad('silk',[F(a,z1-q,d),F(b,z1-r,e),F(b,z1,D),F(a,z1,D)],[(.501+k*.498,.502),(.501+(k+.1)*.498,.502),(.501+(k+.1)*.498,.998),(.501+k*.498,.998)])
    [quad('silk',[F(u,z1-H(0),0),F(u,z1-H(0),D),F(u,z1,D),F(u,z1,0)],[(.30,.1),(.43,.1),(.43,.5),(.30,.5)]) for u in(u0,u1)]; grid('gimp',[[F(u,z1-q+v,d+.007) for v in(-.055,.018)] for u,d,q in X],[[(L*j/N/.20,v) for v in(0,1)] for j in range(N+1)])
    Q=dense([(u0-.03,0),(u0-.03,D+.03),(u1+.03,D+.03),(u1+.03,0)],step=2.6); K=-offs(Q); l=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(Q,Q[1:])])]; pf=((0,0),(.05,.045),(.10,.030),(.13,.055),(.14,0)); grid('gild',[[F(p[0]+k[0]*w,z1-.02+v,p[1]+k[1]*w) for v,w in pf] for p,k in zip(Q,K)],[[(a/ln('leaf',.15),tv('leaf',1-i/4)) for i in range(5)] for a in l])
def drape(F,a,b,p=.0): pelmet(F,a,b); w=1.15; curt(F,a+.06,a+.06+w,1); curt(F,b-.06-w,b-.06,-1)
[drape(STB,c-3.72,c+3.72) for c in(WC[0],WC[2])]; drape(BF,.10,BL-.10); [drape(HUL,ys[0]-1.80,ys[2]+1.80) for ys in PY]
# ---------------- carpet: strips 27 inches wide laid athwart the ship, joined edge to edge (H1840)
def rug(a,b,c,e): KEEP.add(CID[0]); quad('carpet',[(a,c,0),(b,c,0),(b,e,0),(a,e,0)],[(x/2.73,y/2.25) for x,y in((a,c),(b,c),(b,e),(a,e))])
for a,b in((XP,S0+.27),(S0+.27,-10.1)): rug(a,b,YA,Y1)
rug(-10.1,10.3,-327.3,Y1); rug(-9.1,9.25,-332.2,-327.3); rug(10.3,XS,YA,Y1)
for a,b in((XP,S0+.27),(S0+.27,-9.6),(-9.6,9.7),(9.7,XS)): rug(a,b,Y1,Y2)
rug(XP,S0+.27,Y2,YF); rug(S0+.27,-9.6,Y2,YF); rug(-9.6,9.7,Y2,-299.0); rug(9.36,19.3,Y2,YF); rug(19.3,XS,Y2,YC+.2); rug(19.3,VS,YC+.2,YF); rug(VP,VS,YF,VY); KEEP.add(CID[0]); P=[(XS,-324.0),(28.6,-322.3),(30.32,-319.4),(30.32,-313.0),(28.6,-310.1),(XS,-308.6)]; add('carpet',[(*p,0) for p in P],[(0,1,4,5),(1,2,3,4)],[[(P[i][0]/2.73,P[i][1]/2.25) for i in f] for f in((0,1,4,5),(1,2,3,4))])
flat('lino',.0,rc(-9.5,9.3,-299.0,YF),up=True)
[flat('dkw',.012,rc(a,b,c,e),up=True) for a,b,c,e in((*D2,YF-.04,YF+1.10),(*D3,VY-.04,VY+1.0),(VS-.04,VS+1.0,*D1))]
# ---------------- doors: walnut, with a round-headed light of obscured glass behind gilt bars (H1575 shows such doors to the pantry)
def leafd(name,w,h,face,T=.075):
    def near():
        for s in(1,-1): face(lambda u,v,d,s=s:(u if s<0 else w-u,s*(T+d),v),w,h,s)
        [quad('wal',[(x,-T,.03),(x,T,.03),(x,T,h),(x,-T,h)],[(0,0),(.05,0),(.05,2),(0,2)]) for x in(0,w)]; quad('wal',[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)],[(0,0)]*4)
    piece(name,w,.17,h,body=())(near)
e_=lambda w,s,q:w-q if s<0 else q   # q from the free edge, on either side of the leaf
def fleaf(F,w,h,s,glass=True):
    c=w/2; g=.21; z=2.95; hw=w/2-g
    if glass:
        A=arch(c,z,hw,h-.32-z-hw,10); rect('wal',F,0,w,.03,z-.01,turn=True); around('wal',F,A,0,w,z-.01,h,0); poly('obsc',F,A,-.03,uvf=lambda u,v:(u/4,v/4)); ring('gild',F,A,[(.045,-.03),(.030,.022),(0,.030),(-.045,.012),(-.055,0)]); [slab('giltp',F,c+k*hw*.36-.010,c+k*hw*.36+.010,z,h-.32-hw*(1-.93),-.03,-.008) for k in(-1,1)]; [slab('giltp',F,c-hw,c+hw,v-.010,v+.010,-.03,-.007) for v in(z+1.0,z+2.0)]
    else: rect('wal',F,0,w,.03,h,turn=True); gring(F,R(g-.04,w-g+.04,z,h-.26),[(q,d*.7) for q,d in PFR],'leaf',.19); k=hw-.13; [rect('chev',F,*sorted((c,c+q*k)),z+.16,h-.42,.018,uv=((0,k/1.05) if q>0 else (k/1.05,0))+(0,(h-.58-z)/2.1)) for q in(-1,1)]
    ring('giltp',F,R(g-.02,w-g+.02,.42,2.62),[(0,0),(.008,.024),(.030,.024),(.036,0)]); slab('brass',F,.07,w-.07,.06,.34,0,.010); u=e_(w,s,.115); slab('brass',F,u-.055,u+.055,2.70,3.45,0,.012); ball('brass',F(u,3.0,.13),(.060,.05,.060),n=5,m=8); ball('brass',F(u,3.0,.05),(.028,.07,.028),n=3,m=6)
LW=1.585; leafd('ra_doorl',LW,DH-.05,fleaf); leafd('ra_doorr',LW,DH-.05,fleaf); leafd('ra_doors',D3[1]-D3[0]-.03,DH-.05,lambda F,w,h,s:fleaf(F,w,h,s,False))
def hang(name,F,a,b,d,inward=True):   # a leaf from a to b on wall F, hinge at a
    from furn import _made,_build
    if name not in _made: _build(name,name,False)
    P,Q=np.array(F(a,0,d),float),np.array(F(b,0,d),float); N=np.array(F(a,0,d+1.),float)-P; t=Q-P; w=float(np.linalg.norm(t)); s=1 if t[0]*N[1]-t[1]*N[0]>0 else -1; swing(name,P[0],P[1],.01,math.degrees(math.atan2(t[1],t[0])),w,s if inward else -s)
CAS=[(0,-.02),(0,.050),(-.045,.075),(-.095,.050),(-.165,.050),(-.205,.078),(-.27,.092),(-.32,.070),(-.34,.0)]; fl_=lambda F:(lambda u,v,d:F(u,max(v,.004),d))
for F,(a,b),D in((WX(VS,-1),D1,1.0),(FWD,D2,1.08),(WY(VY,-1),D3,.98)):
    frame('wal',fl_(F),a,b,0,DH,CAS); jamb('wal',F,a,b,0,DH,0,-D); m=(a+b)/2; q=D-.72; portal(lambda u,v,d,F=F:F(u,v,d-.35),a,b,DH,'deckB'); gring(F,R(a-.20,b+.20,7.06,7.62),[(k_*.55,d_*.7) for k_,d_ in PFR],'leaf',.105); [rect('chev',F,*sorted((m,m+k*(m-a+.10))),7.155,7.525,.014,uv=((0,(m-a+.1)/1.05) if k>0 else ((m-a+.1)/1.05,0))+(.1,.28)) for k in(-1,1)]
    if b-a>3: hang('ra_doorl',F,a+.01,m,-.22); hang('ra_doorr',F,b-.01,m,-.22); quad('slot',[F(m-.02,.03,-.23),F(m+.02,.03,-.23),F(m+.02,DH,-.23),F(m-.02,DH,-.23)],[(0,0)]*4)
    else: hang('ra_doors',F,a+.015,b,-.22)
# the screen that Thomas Andrews asked for after Olympic's first voyage, so that nobody at table sees behind the buffet (note 11, June 1911); the plan has one beside each pair of doors
for F in(WX(-15.06,-1),WX(-14.94,1)): rect('wal',F,-298.10,YF,0,6.70,turn=True); bays(lambda u,v,d,F=F:F(u,v*.905 if v>3 else v,d),-298.10,YF+.02,'NW')
box('wal',-15.12,-14.88,-298.26,-298.04,0,6.86,skip='-z'); box('wal',-15.10,-14.90,-298.1,YF,6.70,6.80,skip='-z'); box('ormb',-15.15,-14.85,-298.30,-298.0,6.86,6.92,skip='-z'); lathe('ormb',[(.05,6.92),(.035,6.97),(.10,7.05),(.115,7.13),(.07,7.22),(.03,7.27),(0,7.34)],(-15,-298.15,0),10); [app('ros',WY(-298.27,-1),-15.,z,.012,.9) for z in(6.05,)]
# ---------------- buffet: marble of fleur de peche on a walnut counter, five round-headed mirrors behind it (H1575; the plan gives length, front and rounded ends)
CZ=3.25; FB=WY(-299.33,-1); q5=np.linspace(0,pi/2,6); CP=[(-9.60,YF),*[(-8.45-1.15*math.cos(t),-298.18-1.15*math.sin(t)) for t in q5],*[(8.21+1.15*math.sin(t),-298.18-1.15*math.cos(t)) for t in q5],(9.36,YF)]; Q=dense(CP,step=2.8)
sweep('dkw',Q,[(0,.46),(.045,.44),(.055,.40),(.055,0)],caps=False); sweep('wal',Q,[(0,2.72),(0,.46)],caps=False); band_=lambda r,w:(lambda l:np.asarray(l)/ln(r,w)); sweep('gild',Q,[(.0,2.70),(.022,2.715),(.022,2.955),(.0,2.97)],caps=False,uvs=(band_('scroll',.27),lambda t:tv('scroll',1-min(1,max(0,t))))); sweep('gild',Q,[(.0,2.97),(.030,3.0),(.075,3.07),(.085,3.12)],caps=False,uvs=(band_('egg',.17),lambda t:tv('egg',1-min(1,max(0,t))))); sweep('marb',Q,[(.0,3.115),(.105,3.12),(.130,3.15),(.130,3.20),(.112,3.24),(.085,CZ)],caps=False)
mv=(2.6,2.6)
flat('marb',CZ,rc(-8.45,-2.9,-299.415,-298.0),mv,True); flat('marb',CZ,rc(-2.9,2.66,-299.415,-298.0),mv,True); flat('marb',CZ,rc(2.66,8.21,-299.415,-298.0),mv,True)
for s,cx in((-1,-8.45),(1,8.21)): R_=1.235; flat('marb',CZ,[(cx,-298.0),(cx,-298.18),*[(cx+s*R_*math.sin(t),-298.18-R_*math.cos(t)) for t in q5],(cx+s*R_,-298.0)],mv,True); flat('marb',CZ,rc(*sorted((cx,cx+s*R_)),-298.0,YF),mv,True); rect('dkw',WX(cx,-s),-298.0,YF,0,CZ)
rect('dkw',WY(-298.0,1),-8.45,8.21,0,CZ); XB=[-8.42,-5.09,-1.76,1.57,4.90,8.18]
for x in XB:
    slab('wal',FB,x-.17,x+.17,.46,3.10,0,.11,turn=True); app('ros',FB,x,2.72,.125,1.12); app('wre',FB,x,2.12,.130,1.15); G=lambda u,v,d:FB(u,v,d+.112); quad('walf',[G(x-.105,.62,0),G(x+.105,.62,0),G(x+.105,2.08,0),G(x-.105,2.08,0)],[(0,0),(4,0),(4,1.5),(0,1.5)]); ring('giltp',G,R(x-.13,x+.13,.58,2.12),[(0,0),(.006,.012),(.018,.012),(.024,0)]); slab('dkw',FB,x-.19,x+.19,0,.46,.05,.13)
for a,b in zip(XB,XB[1:]):
    a+=.30; b-=.30; n=.20; z0,z1=.66,2.56; P=[(a+n,z0),(b-n,z0),(b-n,z0+n),(b,z0+n),(b,z1-n),(b-n,z1-n),(b-n,z1),(a+n,z1),(a+n,z1-n),(a,z1-n),(a,z0+n),(a+n,z0+n)]; gring(FB,P,[(0,0),(.010,.028),(.045,.040),(.080,.026),(.095,.002)],'bead',.095); c=(a+b)/2; k=(b-a)/2-n-.10; [rect('chev',FB,*sorted((c,c+s*k)),z0+.11,z1-.11,.018,uv=((0,k/1.05) if s>0 else (k/1.05,0))+(0,(z1-z0-.22)/2.1)) for s in(-1,1)]; [app('ros',FB,x,z-.05,.02,.45) for x in(a+n/2,b-n/2) for z in(z0+n/2,z1-n/2)]
SX0,SX1,SY_=-7.10,7.20,-295.95; FS=WY(SY_,-1); rect('wall',FS,SX0,SX1,0,3.12,turn=True); [rect('wal',WX(x,s),SY_,YF,0,3.12) for x,s in((SX0,-1),(SX1,1))]; sweep('marb',dense([(SX0,YF),(SX0,SY_),(SX1,SY_),(SX1,YF)]),[(0,3.10),(.07,3.115),(.09,3.15),(.09,3.20),(.06,CZ)],caps=False); [flat('marb',CZ,rc(a,b,SY_-.06,YF),mv,True) for a,b in((SX0-.06,.05),(.05,SX1+.06))]
for i in range(6): a=SX0+(SX1-SX0)/6*i; ring('wal',FS,R(a+.14,a+2.24,.45,2.95),[(0,0),(.004,.024),(.04,.032),(.07,.002)]); ball('brass',FS(a+(2.05 if i%2==0 else .33),2.0,.05),.045,n=4,m=6)
AC=[SX0+1.43+2.86*i for i in range(5)]; AW,A0,AS=1.21,3.40,6.02
for c in AC:
    A=arch(c,A0,AW,AS-A0,16); around('wal',FWD,A,c-1.43,c+1.43,CZ,7.60,.10); poly('mirror',FWD,A,.035,uvf=lambda u,v:(0,0)); ring('wal',FWD,A,[(.0,.035),(0,.125),(-.05,.150),(-.105,.140),(-.125,.10)]); gring(FWD,A,[(.0,.13),(.012,.140),(.030,.10),(.034,.036)],'bead',.034); D_=.050; k=AW/3
    [slab('giltp',FWD,u-.012,u+.012,A0,AS,.036,D_+.01) for u in(c-k,c+k)]; [slab('giltp',FWD,c-AW+.03,c+AW-.03,v-.012,v+.012,.036,D_+.012) for v in(4.62,5.82)]; tube('giltp',[FWD(c+k*math.cos(t),AS+k*math.sin(t),D_) for t in np.linspace(0,pi,13)],.013,4,cap=False); slab('giltp',FWD,c-.012,c+.012,AS+k,AS+AW-.02,.036,D_+.01)
for m in [(a+b)/2 for a,b in zip(AC,AC[1:])]:
    r_a=AW+.22; P=[(m,AS+.30)]+[(m+1.43+r_a*math.cos(t),AS+r_a*math.sin(t)) for t in np.linspace(pi*.90,pi*.56,6)]+[(m-1.43+r_a*math.cos(t),AS+r_a*math.sin(t)) for t in np.linspace(pi*.44,pi*.10,6)]; ring('giltp',lambda u,v,d:FWD(u,v,d+.10),P,[(0,0),(.006,.020),(.024,.020),(.030,0)])
for a,b in((-9.72,SX0),(SX1,9.48)): bays(FWD,a+.10,b-.02,'W',(),False)
[quad('wal',[(x,YF,CZ),(x,YF-.10,CZ),(x,YF-.10,7.6),(x,YF,7.6)],[(0,0),(.05,0),(.05,2),(0,2)]) for x in(SX0,SX1)]; quad('wal',[(SX0,YF,7.6),(SX1,YF,7.6),(SX1,YF-.10,7.6),(SX0,YF-.10,7.6)],[(0,0)]*4); lamp(-2.4,-296.7,7.0,60,LC,.3); lamp(2.6,-296.7,7.0,60,LC,.3)
# ---------------- dumb waiters round two of the columns: 'the elegant dumb waiters encircling the columns' (Shipbuilder; H1575 measured: 2.74 ft across, marble at 3.1 ft)
@piece('ra_standw',2.74,2.74,3.35,body=[(-1.2,1.2,-1.2,1.2,0,3.3),(-1.35,1.35,-.75,.75,0,3.3),(-.75,.75,-1.35,1.35,0,3.3)],src='H1575',zc=2.6)
def waiter(lo=False):
    q=not lo; n=40 if q else 12; ZT=3.10; CF=lambda r:(lambda u,v,d:((r+d)*math.cos(u/r),(r+d)*math.sin(u/r),v))
    lathe('dkw',[(1.285,0),(1.285,.37),(1.262,.40)] if q else [(1.28,0),(1.27,.40)],(0,0,0),n); lathe('wal',[(1.262,.40),(1.268,.44),(1.235,.475),(1.228,.52),(1.20,.545),(1.02,.55),(.28,.55)] if q else [(1.26,.40),(1.20,.55),(.28,.55)],(0,0,0),n)
    lathe('marb',[(.262,ZT),(1.33,ZT),(1.362,ZT-.022),(1.370,ZT-.055),(1.352,ZT-.095),(1.24,ZT-.105)] if q else [(.262,ZT),(1.36,ZT),(1.34,ZT-.10),(1.2,ZT-.1)],(0,0,0),n); lathe('wal',[(1.24,ZT-.105),(1.225,ZT-.14),(1.205,ZT-.15),(1.205,ZT-.47),(1.225,ZT-.48),(1.232,ZT-.51),(1.19,ZT-.53),(.28,ZT-.53)] if q else [(1.21,ZT-.10),(1.21,ZT-.52),(.28,ZT-.53)],(0,0,0),n)
    for i in range(4):   # gallery open at four places, frieze of running scrolls between square blocks with a rose, posts with a wreath
        a=pi/4+i*pi/2; r=1.265; U=np.linspace(a+.17,a+pi/2-.17,11 if q else 4); grid('gal',[[(r*math.cos(t),r*math.sin(t),z) for z in(ZT,ZT+.235)] for t in U],[[(t*r/.70,z) for z in(.02,.98)] for t in U]); 
        if q: [tube('ormb',[(r*math.cos(t),r*math.sin(t),ZT),(r*math.cos(t),r*math.sin(t),ZT+.25)],.016,5) for t in(U[0],U[-1])]; band(CF(1.206),1.206*(a+.17),1.206*(a+pi/2-.17),ZT-.445,ZT-.175,'scroll',(0,.026,.026,0),step=.22)
        c,s=math.cos(a),math.sin(a); F=lambda u,v,d:((1.19+d)*c-u*s,(1.19+d)*s+u*c,v); slab('wal',F,-.155,.155,ZT-.53,ZT-.115,-.10,.075); slab('wal',F,-.03,.03,.55,ZT-.53,-.92,-.10)
        slab('wal',F,-.115,.115,.55,ZT-.53,-.12,.045)
        if q: app('ros',F,0,ZT-.43,.080,1.05); app('wre',F,0,ZT-1.02,.060,1.02); G=lambda u,v,d:F(u,v,d+.047); quad('walf',[G(-.085,.66,0),G(.085,.66,0),G(.085,ZT-1.08,0),G(-.085,ZT-1.08,0)],[(0,0),(4,0),(4,1.5),(0,1.5)])
        for z in((1.13,1.63,2.10) if q else (1.4,2.0)):   # shelves with a moulded front
            V=np.linspace(a+.10,a+pi/2-.10,8 if q else 3); grid('wal',[[(k*math.cos(t),k*math.sin(t),z) for k in(.28,1.12)] for t in V],[[(t*.3,k/2) for k in(.28,1.12)] for t in V]); grid('wal',[[((1.12+d)*math.cos(t),(1.12+d)*math.sin(t),z+v) for d,v in((0,0),(.022,-.02),(.022,-.05),(0,-.075),(-.10,-.075))] for t in V],[[(t*.3,v) for v in(0,.01,.02,.03,.08)] for t in V])
        if q:   # what stands ready in them (guess)
            m=a+pi/4; P=lambda k,o:(k*math.cos(m+o),k*math.sin(m+o)); stack(*P(.76,-.36),1.13,5); stack(*P(.76,.36),1.13,4,.30); [lathe('silver',[(.0,1.63),(.13,1.64),(.15,1.72),(.12,1.80),(.03,1.85),(0,1.90)],(*P(.78,o),0),8) for o in((-.4,.1) if i%2 else (.35,))]; stack(*P(.80,.44),1.63,3,.21) if i%2==0 else None
DM=22/12
def stack(x,y,z,n,r=.36,lo=False):   # plates in a pile: every rim stands clear of the next, with a dark gap between
    P=[(r*.55,z),(r*.93,z+.036)]
    for k in range(n): q=z+.048+.03*k; P+=[(r,q),(r,q+.009),(r*.90,q+.013)]+([(r*.90,q+.026)] if k<n-1 else []) if not lo else ([(r*.985,q)] if k in(0,n-1) else [])
    m=16 if not lo else 10; lathe('chinaw',P[:-1] if not lo else P,(x,y,0),m); t_=np.linspace(0,2*pi,17)[:-1]; add('chinap',[(x+r*math.cos(t),y+r*math.sin(t),z+.058+.03*(n-1)) for t in t_],[tuple(range(16))],[[(.5+.487*math.cos(t),.5+.487*math.sin(t)) for t in t_]])
def mitre(F,lo):   # napkin folded as a bishop's mitre; White Star's picture of the laid room shows standing napkins
    m=6 if lo else 12; T=np.linspace(0,2*pi,m+1); x=lambda t,k:.185*k*math.cos(t); y=lambda t,k:.118*k*math.sin(t)*(abs(math.sin(t))**.25); top=lambda t:.255+.265*abs(math.sin(t))**1.35; Z=(0,.42,1.) if not lo else (0,1.); KEEP.add(CID[0]); grid('napkin',[[F(x(t,1-.10*z**2),y(t,1+.10*z-.34*z*z),.045+z*top(t)) for z in Z] for t in T],[[(t*.155/DM,z*top(t)/DM) for z in Z] for t in T])
TH=2.46
def lid(m,Q,uv,n):   # flat piece that closes the middle of a cushion or a plate; n: the way it faces. A surface that runs to a single point takes a false, dark light there
    Q=[np.array(q,float) for q in Q]; k=len(Q)//3; t=np.cross(Q[k]-Q[0],Q[2*k]-Q[0])@np.array(n,float)
    if t<0: Q,uv=Q[::-1],uv[::-1]
    KEEP.add(CID[0]); add(m,[tuple(q) for q in Q],[tuple(range(len(Q)))],[list(uv)])
def setting(x,y,a,lo,tight=False):   # a cover: plate of the restaurant's own service, napkin, silver, two glasses, side plate
    F=lambda u,d,v:(x+u*math.cos(a)-d*math.sin(a),y+u*math.sin(a)+d*math.cos(a),TH+v)
    def plate(u,d,r,n):
        T=np.linspace(0,2*pi,n+1); KEEP.add(CID[0]); pr=((.14,.014),(.66,.018),(1.,.052)) if n>8 else ((.16,.024),(1.,.045)); k0,z0=pr[0]; lid('chinap',[F(u+k0*r*math.cos(t),d+k0*r*math.sin(t),z0) for t in T[:-1]],[(.5+k0*.489*math.cos(t),.5+k0*.489*math.sin(t)) for t in T[:-1]],(0,0,1)); KEEP.add(CID[0]); grid('chinap',[[F(u+k*r*math.cos(t),d+k*r*math.sin(t),z) for k,z in pr] for t in T],[[(.5+k*.489*math.cos(t),.5+k*.489*math.sin(t)) for k,z in pr] for t in T])
    plate(0,0,.345 if tight else .40,22 if not lo else 8); mitre(F,lo)
    if lo: return
    for j,(u,k,L) in enumerate(((-.385,0,.56),(.385,1,.58)) if tight else ((-.50,0,.64),(-.60,0,.58),(.50,1,.70),(.60,2,.60))): KEEP.add(CID[0]); h=.008+.002*j; b0=-.40 if tight else -.36; quad('cutsilver',[F(u-.125,b0,h),F(u+.125,b0,h),F(u+.125,b0+L,h+.006),F(u-.125,b0+L,h+.006)],[(k/4,0),((k+1)/4,0),((k+1)/4,1),(k/4,1)])
    lathe('pane',[(.075,.010),(.014,.03),(.013,.20),(.066,.26),(.085,.35),(.074,.46)],F(*((.20,.50) if tight else (.40,.44)),0),7)
    if not tight: lathe('pane',[(.064,.010),(.013,.03),(.012,.17),(.060,.22),(.070,.36)],F(.60,.34,0),6); plate(-.56,.44,.24,14)
def tlamp(x,y,lo,z=TH):   # 'crystal standard lamps with rose-coloured shades illuminate each table' (Shipbuilder); shape after White Star's colour picture
    c=(x,y,z); lathe('crys',[(.215,0),(.205,.030),(.095,.075),(.050,.12),(.090,.20),(.108,.28),(.060,.38),(.042,.43),(.070,.49),(.036,.56),(.030,.66)] if not lo else [(.21,0),(.06,.09),(.10,.28),(.03,.66)],c,8 if not lo else 5); n=24 if not lo else 9; KEEP.add(CID[0]); grid('shade',[[(x+r*math.cos(t),y+r*math.sin(t),z+h) for r,h in((.385,.66),(.300,.88),(.205,1.10))[::1 if not lo else 2]] for t in np.linspace(0,2*pi,n+1)],[[(k/n,v) for v in((.01,.5,.99)[::1 if not lo else 2])] for k in range(n+1)])
    if not lo: lathe('ormb',[(.030,.64),(.046,.66),(.030,.68),(.016,.70),(.016,1.06),(.040,1.09),(.018,1.12),(.026,1.15),(0,1.175)],c,6)
def posy(x,y,lo,z=TH,k=1.):   # pink roses and white daisies, as a passenger remembered them
    g=np.random.default_rng(int(abs(x*7+y*13))%97+3); lathe('crys',[(.080*k,0),(.075*k,.02),(.028*k,.05),(.026*k,.10),(.070*k,.18),(.082*k,.25),(.112*k,.32)] if not lo else [(.07*k,0),(.03*k,.06),(.11*k,.32)],(x,y,z),8 if not lo else 4)
    def bloom(c,n,r,cell,m,h):
        c=np.array(c,float); n=np.array(n,float); n/=np.linalg.norm(n); u=np.cross(n,(.31,.12,1.)); u/=np.linalg.norm(u); v=np.cross(n,u); a0=g.uniform(0,6.3); T=[a0+j*2*pi/m for j in range(m)]; cx,cy=((.25,.75),(.75,.75),(.25,.25),(.75,.25))[cell]; add('bloom',[c+n*h*r]+[c+(u*math.cos(t)+v*math.sin(t))*r for t in T],[(0,1+j,1+(j+1)%m) for j in range(m)],[[(cx,cy)]+[(cx+.245*math.cos(t),cy+.245*math.sin(t)) for t in(T[j],T[(j+1)%m])] for j in range(m)])
    P=[(0,0,0),(1,.085,0),(2,.095,2),(3,.10,1),(4,.095,0),(5,.10,2),(6,.175,1),(7,.18,0),(8,.18,2),(9,.18,1),(10,.18,0),(11,.18,2)] if not lo else [(0,0,0),(1,.12,1),(2,.13,0),(3,.13,2)]
    for i,q,c in P: a=i*2.4+.3 if q<.15 else i*pi/3+.2; r=(.074,.074,.066)[c]*(1. if not lo else 1.4); bloom((x+q*k*math.cos(a),y+q*k*math.sin(a),z+(.475-3.4*q*q+g.uniform(-.012,.014))*k),(math.cos(a)*q*5.2,math.sin(a)*q*5.2,1.),r*k,c,6 if not lo else 5,.30)
    if not lo: [bloom((x+.13*k*math.cos(a),y+.13*k*math.sin(a),z+.325*k),(math.cos(a)*.35,math.sin(a)*.35,1.),.175*k,3,6,-.22) for a in(.4,2.5,4.6)]
def linen(O,corners,D,seed,lo):   # damask cloth: O its edge on the table, anticlockwise; it hangs in folds, deepest at the four corners of the cloth, to about a foot from the carpet (White Star's picture)
    O=np.array(O,float); n=len(O); S_=np.r_[0,np.cumsum(np.linalg.norm(np.roll(O,-1,0)-O,axis=1))]; per=S_[-1]; t=np.roll(O,-1,0)-np.roll(O,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; N=np.c_[t[:,1],-t[:,0]]; g=np.random.default_rng(seed); ph=g.random(3)*6.3; c=np.min([np.minimum(np.abs(S_[:-1]-k),per-np.abs(S_[:-1]-k)) for k in corners],0); k1,k2=round(per/.78)*2*pi/per,round(per/1.35)*2*pi/per; w=.55*np.sin(S_[:-1]*k1+ph[0])+.45*np.sin(S_[:-1]*k2+ph[1]); f=np.exp(-(c/.24)**2); dp=D*(1+.26*np.exp(-(c/.42)**2)); T=(0,.035,.32,.68,1.) if not lo else (0,.06,1.); G=[];U=[]
    for i in range(n+1): j=i%n; G.append([(*(O[j]+N[j]*(.014*(q>0)+.03*q+q**1.2*(.15*f[j]+.068*w[j]))),TH-dp[j]*q) for q in T]); U.append([(S_[i]/DM+seed*.17,-dp[j]*q/DM) for q in T])
    KEEP.add(CID[0]); grid('cloth',G,U,flip=True); m=O.mean(0); K=(1.,.62,.0) if not lo else (1.,0.); KEEP.add(CID[0]); grid('cloth',[[(*(m+(O[i%n]-m)*k),TH) for k in K] for i in range(n+1)],[[((m+(O[i%n]-m)*k)[0]/DM+seed*.31,(m+(O[i%n]-m)*k)[1]/DM) for k in K] for i in range(n+1)])
def oround(r,n): return [(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
def orect(w,l,n,r=.05):   # n points round a rectangle, three of them at each corner
    x,y=w/2,l/2; P=[]; C=[(x,-y),(x,y),(-x,y),(-x,-y)]; per=2*(w+l)
    for i in range(4):
        a,b=np.array(C[i]),np.array(C[(i+1)%4]); d=(b-a)/np.linalg.norm(b-a); p=np.array(C[i-1]); e=(p-a)/np.linalg.norm(p-a); P+=[a+e*r,a+(e+d)*r*.29]; L=np.linalg.norm(b-a)-2*r; m=max(1,round(L/per*(n-12))); P+=[a+d*r+d*L*k/m for k in range(m)]
    return [tuple(p) for p in P]
TT={}
def ttype(name,kind,w,l,seats,lamp_=(0,0),fl=(0,.42)):   # a laid table for so many; seats: (x,y,facing) of the chairs' middles, facing in radians
    TT[name]=seats
    def draw(lo=False):
        n=(48 if kind=='o' else 50) if not lo else 16; O=oround(w/2,n) if kind=='o' else orect(w,l,n); sd=len(TT); per=pi*w if kind=='o' else 2*(w+l); linen(O,[per/8+per/4*k for k in range(4)] if kind=='o' else [0,l,l+w,2*l+w],1.42,sd,lo)
        ti=kind=='o' and (len(seats)>4 or w<2.3)
        for x,y,a in seats: fx,fy=-math.sin(a),math.cos(a); e=(w/2-(.43 if ti else .50)) if kind=='o' else ((l/2 if abs(fy)>.5 else w/2)-.47); px,py=(-fx*e,-fy*e) if kind=='o' else ((x,-fy*e) if abs(fy)>.5 else (-fx*e,y)); setting(px,py,a,lo,ti)
        tlamp(*lamp_,lo); posy(*fl,lo)
    hw,hl=w/2-.04,(w if kind=='o' else l)/2-.04; body=[(-hw,hw,-hl*.72,hl*.72,0,TH+.6),(-hw*.72,hw*.72,-hl,hl,0,TH+.6)] if kind=='o' else [(-hw,hw,-hl,hl,0,TH+.6)]
    piece(name,w+.4,(w if kind=='o' else l)+.4,TH+1.2,body=body,light=[(lamp_[0],lamp_[1],TH+.90,13,(1,.67,.55),.11)],src='plan; H1840; White Star colour picture',zc=2.6)(draw); far(name)(lambda:draw(True))
ring_=lambda n,d,o=0.:[(d*math.cos(o+2*pi*i/n),d*math.sin(o+2*pi*i/n),math.atan2(math.cos(o+2*pi*i/n),-math.sin(o+2*pi*i/n))) for i in range(n)]
for n,k in((6,'ra_table6'),(5,'ra_table5'),(4,'ra_table4')): ttype(k,'o',2.60,0,ring_(n,2.46),(0,0),(.30,.33) if n!=4 else (.36,.36))
ttype('ra_tables4','o',2.10,0,ring_(4,2.24),(0,0),(.36,.36)); ttype('ra_tables3','o',2.10,0,[q for i,q in enumerate(ring_(4,2.24)) if i!=1],(0,0),(0,.60))
ttype('ra_table2','r',1.50,2.50,[(0,-2.16,0.),(0,2.16,pi)],(-.27,.03),(.40,-.03)); ttype('ra_tablef','r',2.50,3.20,[(x,y,a) for x,a in((-2.16,-pi/2),(2.16,pi/2)) for y in(-.86,.86)],(0,.0),(0,.55)); ttype('ra_table1','r',2.50,1.60,[(0,-1.72,0.)],(-.78,.25),(.72,.30))
# ---------------- chairs: 'similar light French walnut, carved and waxed', in 'Aubusson tapestry in quiet tones, representing a treillage of roses' (Shipbuilder); form and sizes from H1840
# measured on three chairs of H1840 with the worked-out camera: hind feet 1.22 apart, front feet 1.57, 1.29 from front to back; rail 1.03 to 1.17, arms 2.23, back 3.06; the back is bent round the sitter by a third of a foot
def outline(n): return [(.985*math.copysign(abs(math.cos(t))**.72,math.cos(t)),1.23+.83*math.copysign(abs(math.sin(t))**.72,math.sin(t))) for t in np.linspace(pi/2,pi/2-2*pi,n+1)[:-1]]
BKH=[(0,3.06),(.30,3.055),(.52,3.03),(.665,2.97),(.748,2.87),(.785,2.73),(.800,2.52),(.815,2.28),(.818,2.065),(.735,2.05),(.722,1.965),(.660,1.885),(.52,1.815),(.28,1.775)]; mir=lambda H,f:(H+[f]+[(-x,z) for x,z in H[:0:-1]])[::-1]; BACK=mir(BKH,(0,1.765)); BACL=mir([BKH[i] for i in(0,2,4,6,8,9,12)],(0,1.765))
YB=lambda x,z:.52-(z-1.0)*.20+.33*(abs(x)/.8)**2
def bar(m,P,w,h,ax=None,row=None,k=4.,up=None):   # a bar of oblong section along a path: w across, h upright to the path. ax: the fixed direction across; without it, level and square to the path. up: how much of its height leans with the back of the chair (1: all, 0: none)
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; n=len(P); w=np.broadcast_to(np.asarray(w,float),n); h=np.broadcast_to(np.asarray(h,float),n); G=[];U=[]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i_,(p,t,s,b,c) in enumerate(zip(P,T,l,w,h)):
        a=np.cross(t,(0,0,1.)) if ax is None else np.array(ax,float)-np.dot(ax,t)*t; a/=np.linalg.norm(a); d=np.cross(a,t)
        if up is not None: d=np.array((0,-.196,.98))*up[i_]+d*(1-up[i_]); d/=np.linalg.norm(d)
        G.append([p+a*b/2*i+d*c/2*j for i,j in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]); U.append([(s/ln(row,.12),tv(row,q)) for q in(0,1,0,1,0)] if row else [(s/k,e*.05) for e in range(5)])
    grid(m,G,U)
def chair(lo=False):
    q=not lo; c=np.array((0,1.23)); S_=[np.array(p) for p in outline(20 if q else 10)]; n=len(S_); B=BACK if q else BACL; F=lambda u,v,d:(u,YB(u,v)+d,v); tu=lambda x,y:(x/.564,y/.597); X_=(1.,0,0); l=np.r_[0,np.cumsum([math.dist(S_[i],S_[(i+1)%n]) for i in range(n)])]
    pf=[(.985,1.19),(1.026,1.28),(1.030,1.40),(.988,1.52),(.86,1.622),(.60,1.718),(.30,1.782),(.08,1.799)] if q else [(.99,1.17),(1.02,1.42),(.80,1.65),(.12,1.79)]; G=[];U=[]   # deep sprung seat with a rounded edge
    for i in range(n+1):
        p=S_[i%n]; e=p-c; L=np.linalg.norm(e); d=e/L; pts=[(*(c+e*k),z) for k,z in pf]; s=L*pf[-1][0]+np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(pts[::-1],pts[-2::-1])])][::-1]; G.append(pts); U.append([tu(d[0]*r,d[1]*r+.09) for r in s])
    grid('tap',G,U); lid('tap',[g[-1] for g in G[:n]],[u[-1] for u in U[:n]],(0,0,1)); rg=lambda m,pf,uv:grid(m,[[(*(c+(S_[i%n]-c)*k),z) for k,z in pf] for i in range(n+1)],[[uv(l[i],j) for j in range(len(pf))] for i in range(n+1)])
    if q: rg('gimp',[(1.004,1.165),(1.014,1.215)],lambda s,j:(s/.20,j)); rg('walc',[(1.0,1.168),(1.020,1.152),(1.014,1.045),(.955,1.028)],lambda s,j:(s/ln('laur',.125),tv('laur',(.99,.93,.07,.01)[j])))
    else: rg('wal',[(1.01,1.17),(1.0,1.03)],lambda s,j:(s/4,j*.1))
    if q: gring(F,B,[(0,-.045),(0,.038),(.014,.052),(.100,.044)],'chain',.10,'walc'); gring(F,B,[(0,-.045),(.100,-.050)],'chain',.10,'walc')
    else: gring(F,B,[(.10,-.050),(0,-.045),(0,.045),(.10,.045)],'chain',.10,'walc')
    p,_,_,k=inset(B); In=p+k*.095; m=np.array((0,2.43)); nb=len(B)
    for sg,pf in((1,((1.,.038),(.90,.088),(.55,.118),(.12,.127)) if q else ((1.,.04),(.6,.11),(.12,.118))),(-1,((1.,-.045),(.6,-.072),(.12,-.079)) if q else ((1.,-.045),(.12,-.077)))): lid('tap',[F(*(m+(In[i]-m)*pf[-1][0]),pf[-1][1]) for i in range(nb)],[tu(sg*(m+(In[i]-m)*pf[-1][0])[0],(m+(In[i]-m)*pf[-1][0])[1]+.05) for i in range(nb)],(0,sg,.2*sg)); grid('tap',[[F(*(m+(In[i%nb]-m)*r),d) for r,d in pf] for i in range(nb+1)],[[tu(sg*(m+(In[i%nb]-m)*r)[0],(m+(In[i%nb]-m)*r)[1]+.05) for r,d in pf] for i in range(nb+1)])
    if q:
        I2=p+k*.130; g=np.r_[0,np.cumsum([math.dist(In[i],In[(i+1)%nb]) for i in range(nb)])]; grid('gimp',[[F(*In[i%nb],.050),F(*I2[i%nb],.066)] for i in range(nb+1)],[[(g[i]/.20,v) for v in(0,1)] for i in range(nb+1)])
        fx=lambda i,j:(i/3-.5)*(.62+.28*j/3); fz=lambda j:1.55+.29*j/3
        for sg in(1,-1):   # the carved foot of the back, front and rear; several faces, for its corners lie hidden in the cushion and the frame and would take a false light
            for i in range(3):
                for j in range(3): c4=((i,j),(i+1,j),(i+1,j+1),(i,j+1))[::-sg]; KEEP.add(CID[0]); quad('walc',[(fx(a,b),YB(fx(a,b),fz(b))+.032*sg,fz(b)) for a,b in c4],[(a*.14,tv('leaf',b/3)) for a,b in c4])
    for s in(-1,1):
        A=[(s*.790,YB(.79,2.57)+.005,2.57),(s*.806,.655,2.445),(s*.842,.81,2.322),(s*.900,1.04,2.245),(s*.955,1.28,2.222),(s*.985,1.50,2.232)]; W=[(s*.985,1.40,2.18),(s*.985,1.385,2.03),(s*.975,1.425,1.84),(s*.962,1.51,1.66),(s*.955,1.57,1.46)]; ST=[(s*.776,YB(.776,2.10),2.10),(s*.765,YB(.765,1.84),1.84),(s*.748,YB(.748,1.62)+.02,1.62),(s*.735,.765,1.42)]
        if lo: bar('wal',[A[0],A[2],A[5]],.10,(.26,.17,.13),X_,up=(1,.3,0)); bar('wal',[W[0],W[4]],.08,(.09,.16),X_); bar('wal',[ST[0],ST[3]],.10,.10,X_); [bar('wal',[(s*x,y,1.04),(s*x,y,0)],.10,.10,X_) for x,y in((.785,1.78),(.61,.49))]; continue
        A=crom(A,2); bar('wal',A,np.interp(np.linspace(0,1,len(A)),(0,.4,1),(.085,.105,.122)),np.interp(np.linspace(0,1,len(A)),(0,.2,.42,.7,1),(.27,.215,.165,.135,.128)),X_,up=np.interp(np.linspace(0,1,len(A)),(0,.1,.45),(1,1,0))); add('wal',[(s*.79+i*.0425,YB(.79,2.57)+.004-.196*j*.135,2.57+.98*j*.135) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))],[(0,1,2,3)],[[(0,0),(.02,0),(.02,.07),(0,.07)]]); bar('walc',ST,(.105,.105,.110,.125),(.085,.085,.095,.125),X_,'laur'); W=crom(W,2)[::2] if 0 else W; bar('walc',W,(.078,.078,.082,.088,.092),(.085,.088,.105,.140,.170),X_,'laur')
        T=np.linspace(0,2*pi,11); v=[(1.555+.082*math.cos(t),2.222+.082*math.sin(t)) for t in T]; grid('wal',[[(s*.985+w,y,z) for w in(-.066,.066)] for y,z in v],[[(t*.05,w) for w in(0,.05)] for t in T])
        for w in(-1,1): add('wal',[(s*.985+w*.066,y,z) for y,z in v[:-1]],[tuple(range(10))],[[(.5+.02*math.cos(t),.5+.02*math.sin(t)) for t in T[:-1]]]); app('vol',lambda a,b,d,w=w:(s*.985+w*(.066+d),a,b),1.555,2.222-.0825,.004,1.,'appw')
        x,y=s*.785,1.79; box('walc',x-.078,x+.078,y-.075,y+.088,1.022,1.178,skip='-z,-y'); app('ros',WY(y+.090,1),x,1.030,0,.64,'appw'); app('ros',WX(x+s*.080,s),y+.006,1.030,0,.64,'appw'); legl(x,y-.01,7); legl(s*.61,.49,6); box('wal',s*.61-.066,s*.61+.066,.424,.556,1.024,1.176,skip='-z,+y'); bar('wal',[(s*.785,1.78,.262),(s*.07,1.20,.300)],.082,.064); bar('wal',[(s*.61,.49,.262),(s*.07,1.07,.300)],.082,.064)
    if q: lathe('wal',[(.118,.262),(.120,.338),(.092,.372),(0,.380)],(0,1.135,0),8,uv=None); app('ros',lambda u,v,d:(u,1.135+v,.384+d),0,-.11,0,1.,'appw')
mat('appw',tex='ra_app.png',nrm='ra_app_n.png',rough=.40,ns=.9,alpha=True,bakecol=WAL,web=V_(cut=2.,tint=(.73,.76,1.25)))
def legl(x,y,g):   # carved head, shaft of wound flutes, a ball and a small foot
    T=np.linspace(0,2*pi,g+1); f=lambda m,pf,uv:grid(m,[[(x+r*math.cos(t),y+r*math.sin(t),z) for r,z in pf] for t in T],[[uv(t/(2*pi),j,z) for j,(r,z) in enumerate(pf)] for t in T])
    f('walc',[(.062,1.035),(.086,.965),(.080,.875),(.054,.785)],lambda a,j,z:(a*5/16,tv('egg',(0,.25,.6,1)[j]))); f('walf',[(.056,.79),(.046,.325)],lambda a,j,z:(a*6+9*z,z*1.6)); f('wal',[(.045,.33),(.074,.272),(.068,.205),(.045,.165),(.039,0)],lambda a,j,z:(a*.1,z*.3))
piece('ra_chair',2.1,2.15,3.06,body=[(-.92,.92,.15,1.98,0,2.9)],src='H1840; Shipbuilder',zc=1.8)(chair); far('ra_chair')(lambda:chair(True))
# ---------------- bare tables without chairs on the plan: here the walnut can be seen that the cloths hide (form of the tables in H1840)
def side(name,w,d,H=2.46):
    def draw(lo=False):
        q=not lo; x,y=w/2,d/2; T=lambda u,v,h:(u,v+y,H+h); ring('ttop',T,R(-x,x,-y,y),[(.03,-.075),(.0,-.055),(-.006,-.03),(.010,-.004),(.03,0)] if q else [(.02,-.07),(0,-.01),(.03,0)]); rect('ttop',T,-x+.03,x-.03,-y+.03,y-.03,0)
        for F,l in((WY(d-.07,1),x-.07),(WY(.07,-1),x-.07),(WX(x-.07,1),y-.07),(WX(-x+.07,-1),y-.07)):
            o=0 if F(0,0,0)[1] in(d-.07,.07) else y; rect('wal',F,o-l,o+l,H-.46,H-.07); q and l>.5 and ring('wal',F,R(o-l+.22,o+l-.22,H-.40,H-.13),[(0,0),(.003,.020),(.028,.026),(.045,.002)]); q and [slab('wal',F,o+s*(l-.085)-.085,o+s*(l-.085)+.085,H-.50,H-.075,0,.022) for s in(-1,1)]
        for s in(-1,1):
            for t in(.155,d-.155): c=(s*(x-.155),t,0); lathe('wal',[(.080,H-.50),(.055,H-.53),(.050,H-.56),(.082,H-.60),(.078,H-.70)] if q else [(.08,H-.46),(.07,H-.7)],c,8 if q else 4); lathe('walf',[(.066,H-.70),(.045,.10)],c,8 if q else 4,uv=None); q and lathe('ormb',[(.052,.10),(.056,.05),(.045,0)],c,8)
        posy(-w*.22,y,lo,H,1.25)
    piece(name,w,d,H,body=[(-w/2,w/2,0,d,0,H+.4)],src='places from the plan, form from H1840',zc=1.8)(draw); far(name)(lambda:draw(True))
side('ra_tablew',2.70,1.20); side('ra_tablen',2.05,.85)
# ---------------- palms in brass-bound walnut tubs (the plan has four small circles beside the columns; that they are palms is a guess)
def palm(lo,seed):
    r_=np.random.default_rng(seed); n=20 if not lo else 8; lathe('wal',[(.50,.02),(.61,1.36)],(0,0,0),n); [lathe('brass',[(.50+.082*z-.004,z),(.50+.082*z+.018,z+.01),(.50+.082*(z+w)+.018,z+w-.01),(.50+.082*(z+w)-.004,z+w)],(0,0,0),n) for z,w in(((.10,.13),(1.04,.12)) if not lo else ())]; lathe('brass',[(.605,1.34),(.640,1.37),(.635,1.42),(.575,1.42),(.565,1.33)] if not lo else [(.61,1.34),(.63,1.42),(.565,1.35)],(0,0,0),n); lathe('soil',[(.57,1.34),(0,1.38)],(0,0,0),n)
    if not lo: [ball('brass',((.605*math.cos(t),.605*math.sin(t),.98)),(.05,.05,.05),n=4,m=6) for t in(0,pi)]; [tube('brass',[(s*(.645+.010*math.sin(a)),.105*math.cos(a),.86+.105*math.sin(a)) for a in np.linspace(0,2*pi,13)],.012,4,cap=False) for s in(-1,1)]
    k=11 if not lo else 6
    for i in range(k):
        a=i*2.399+r_.uniform(-.2,.2); f=i/k; tp=r_.uniform(3.9,4.3)*(1-.50*f); out=(.75+.75*f)*r_.uniform(.9,1.08); ca,sa=math.cos(a),math.sin(a); C=crom([(0,1.34),(.06*out,1.36+tp*.36),(.22*out,1.36+tp*.70),(.55*out,1.36+tp*.98),(.95*out,1.36+tp*.95),(1.25*out,1.36+tp*.68)],4); m=len(C); k0=int(m*.36); P=[C[j] for j in sorted({*range(k0,m,2 if not lo else 5),m-1})]; q_=len(P); L=(.62+.14*f)*r_.uniform(.92,1.08); roll=r_.uniform(-.16,.16)
        for s_ in(-1,1): KEEP.add(CID[0]); W3=((0,0),(.52,.06),(.86,.36)) if not lo else ((0,0),(.80,.26)); vv=(.985,.42,.035) if not lo else (.985,.035); grid('frond',[[(ca*q[0]-sa*s_*w*L,sa*q[0]+ca*s_*w*L,q[1]-dz*L+s_*w*L*roll) for w,dz in W3] for q in P],[[(.015+.965*j/(q_-1),v) for v in vv] for j in range(q_)])
        lo or tube('stalk',[(ca*q[0],sa*q[0],q[1]-.010) for q in C[:m-2:2]],np.linspace(.026,.009,len(C[:m-2:2])),4)
piece('ra_palm',1.35,1.35,6.,body=[(-.58,.58,-.58,.58,0,5.)],src='plan',zc=3.)(lambda:palm(False,3)); far('ra_palm')(lambda:palm(True,3))
for i,(x,y) in enumerate(((-11.96,-323.8),(-11.96,-308.56),(15.4,-323.8),(15.4,-308.56))): put('ra_palm',x,y,0,i*77)
[put('ra_standw',XR,y) for y in(Y1,Y2)]
# ---------------- on the buffet: 'the lower part for cutlery, the upper for silver' (Shipbuilder p. 77); the pieces themselves are guesses
@piece('ra_stand_fruit',.9,.9,1.2,body=(),zc=1.)
def fruit(lo=False):
    n=14 if not lo else 6; lathe('silver',[(.24,0),(.23,.03),(.08,.07),(.05,.16),(.085,.24),(.04,.34),(.05,.50),(.16,.56),(.40,.63),(.43,.67),(.40,.665),(.10,.60),(0,.59)] if not lo else [(.24,0),(.05,.10),(.05,.50),(.42,.66),(0,.60)],(0,0,0),n); r=np.random.default_rng(8)
    for i in range(9 if not lo else 4): a=i*2.4; q=.26*(i/9)**.5; ball(('fruit','fruit','fruitg')[i%3],(q*math.cos(a),q*math.sin(a),.80-.35*q+.05*(i%2)),(.115,.120,.105)[i%3],n=7 if not lo else 3,m=12 if not lo else 6)
    if not lo: [ball('grape',(.33*math.cos(t)+r.uniform(-.05,.05),.33*math.sin(t)+r.uniform(-.05,.05),.70-.045*j),.042,n=4,m=7) for t in(.8,3.9) for j in range(7)]
far('ra_stand_fruit')(lambda:fruit(True))
@piece('ra_stand_urn',.9,.6,1.1,body=(),zc=1.)
def urn(lo=False):
    n=12 if not lo else 6
    for x,k in((-.22,1.),(.24,.66)):
        lathe('silp',[(r*k,z*k) for r,z in((.17,0),(.16,.03),(.09,.06),(.10,.10),(.20,.24),(.235,.42),(.19,.60),(.12,.74),(.125,.80),(.07,.88),(.02,.93),(.035,.98),(0,1.02))] if not lo else [(.16*k,0),(.09*k,.07*k),(.23*k,.4*k),(.12*k,.76*k),(0,1.*k)],(x,0,0),n)
        if not lo: tube('silp',crom([(x-.20*k,0,.26*k),(x-.36*k,0,.38*k),(x-.38*k,0,.60*k),(x-.46*k,0,.74*k)],3),np.linspace(.042*k,.022*k,10),6); tube('silp',crom([(x+.13*k,0,.72*k),(x+.33*k,0,.72*k),(x+.36*k,0,.45*k),(x+.21*k,0,.30*k)],3),.018*k,5)
far('ra_stand_urn')(lambda:urn(True))
@piece('ra_stand_plates',1.7,.8,.5,body=(),zc=1.)
def piles(lo=False): stack(-.42,0,0,11,.36,lo); stack(.42,.04,0,8,.30,lo)
@piece('ra_stand_wine',.8,.8,1.3,body=(),zc=1.)
def cooler(lo=False): n=14 if not lo else 6; lathe('silp',[(.20,0),(.21,.03),(.26,.10),(.34,.58),(.37,.62),(.34,.63),(.31,.58),(.0,.50)],(0,0,0),n); mt='leafg'; lathe('bott',[(.12,.45),(.12,.78),(.045,.98),(.042,1.16)],(.05,.02,0),8 if not lo else 5); lathe('giltp',[(.046,.98),(.050,1.20),(0,1.21)],(.05,.02,0),8 if not lo else 5)
mat('bott',(.012,.030,.014),.08,web=dict(k='glaze'))
for n_,x,y,g in(('ra_stand_fruit',-6.75,-298.72,0),('ra_stand_plates',-3.42,-298.75,0),('ra_stand_urn',-.1,-298.70,0),('ra_stand_wine',3.25,-298.72,0),('ra_stand_fruit',6.55,-298.72,40),('ra_stand_plates',-5.4,-295.05,0),('ra_stand_urn',-2.3,-295.1,180),('ra_stand_urn',3.0,-295.1,180),('ra_stand_plates',5.6,-295.05,0)): put(n_,x,y,CZ,g)
# ---------------- where it all stands: by the plan
def tab(name,x,y,deg=0,chairs=None):
    put(name,x,y,0,deg); a=math.radians(deg)
    for i,(u,v,t) in enumerate(TT[name]):
        if chairs is not None and i not in chairs: continue
        cx,cy=x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a); g=t+a; put('ra_chair',cx+math.sin(g)*1.07,cy-math.cos(g)*1.07,0,math.degrees(g))
# the first of each kind lends its light to all the others: it has to stand free, away from the walls
for x,y,n,g in((-18.68,-316.21,'s4',45),(9.83,-316.13,'6',0),(-9.55,-316.32,'6',0),(-27.67,-316.13,'6',0),(-36.34,-331.21,'6',30),(-36.34,-300.61,'6',30),(20.39,-316.13,'6',30),(-18.98,-330.14,'5',90),(-18.98,-301.79,'5',-90),(-36.23,-321.07,'4',0),(-36.23,-310.73,'4',0),(24.23,-301.35,'4',0),(.07,-316.34,'s4',45),(17.4,-330.5,'s4',0),(-4.6,-309.06,'s3',180),(4.79,-309.06,'s3',180),(15.37,-302.53,'s3',0)): tab('ra_table'+n,x,y,g)
T2=[(-18.76,-322.03,90),(-27.9,-325.37,90),(-43.8,-335.08,0),(-44.30,-316.16,0),(-44.10,-298.0,0),(-36.86,-337.45,90),(-36.37,-295.22,90),(-29.51,-335.1,0),(-29.4,-297.83,0),(-27.9,-307.08,90),(-26.17,-334.9,0),(-26.36,-297.67,0),(-18.9,-310.29,90),(-18.82,-295.26,90),(-11.39,-334.91,0),(-7.88,-328.74,0),(.18,-322.2,90),(7.94,-328.74,0),(11.78,-334.1,0),(26.34,-334.1,0),(24.72,-325.2,90),(24.94,-322.3,90),(25.0,-310.2,90),(24.56,-307.1,90),(28.97,-316.2,0)]
for x,y,g in T2: tab('ra_table2',x,y,g)
tab('ra_tablef',.1,-329.9); [tab('ra_table1',x,y,g) for x,y,g in((0,-307.45,0),(-43.72,-325.29,0),(-43.77,-307.05,180),(-21.94,-336.95,90),(-15.06,-336.95,-90),(16.06,-336.95,90),(23.57,-336.95,-90))]
onwall('ra_tablew',WX(S0,-1),-329.37,.55); onwall('ra_tablew',WX(S1,1),-329.35,.55); onwall('ra_tablen',WY(Y1+.33,1),-43.6,.12); onwall('ra_tablen',WY(Y2-WG,-1),-43.6,.12)
claim('B',[(XP,YA),(-10.1,YA),(-10.1,-327.2),(-9.05,-327.2),(-9.05,-332.2),(9.2,-332.2),(9.2,-327.3),(10.3,-327.3),(10.3,YA),(XS,YA),(XS,-324.3),(28.6,-322.3),(30.0,-319.9),(30.65,-316.2),(30.0,-312.6),(28.6,-310.1),(XS,-308.1),(XS,YC),(VX[0],YC),(VX[0],-296.3),(VS,-296.3),(VS,VY),(VP,VY),(VP,YF),(XP,YF)])
# ---------------- views, places from which the parts are sighted
VIEWS=dict(welch12=((-41.63,-331.23,5.10),(-35.09,-323.67,4.82),67.9),welch11=((-19.72,-335.26,4.86),(-16.4,-325.83,4.74),65.7),all1=((-31.5,-336.5,5.4),(-8.,-306.,4.0),78),all2=((25.5,-298.6,5.4),(-6.,-322.,3.6),78),buffet=((3.6,-312.2,5.4),(-1.6,-297.,4.2),76),bay=((14.4,-319.6,5.4),(29.5,-315.6,4.4),70),port=((-31.6,-307.4,5.4),(-45.4,-316.8,4.2),76),recess=((3.9,-318.4,5.4),(-1.,-331.6,3.8),74),chair=((-21.7,-314.2,3.9),(-20.0,-317.2,2.0),46),chairb=((-16.2,-320.9,4.2),(-17.2,-317.9,2.1),44),cover=((-20.2,-314.3,4.7),(-18.68,-316.21,2.7),46),panel=((-32.8,-298.6,5.2),(-31.6,-294.2,4.9),52),oval=((-23.2,-300.6,5.2),(-27.6,-297.6,5.0),52),col=((-11.9,-311.3,5.4),(-9.63,-308.6,5.2),46),cap=((-12.2,-311.6,5.7),(-9.63,-308.6,7.6),44),base=((-11.6,-311.0,3.6),(-9.63,-308.6,.5),40),waiter=((6.3,-312.0,4.9),(9.5,-308.8,2.2),56),lamp=((-21.6,-320.3,5.4),(-18.7,-316.2,7.7),58),carpet=((-23.4,-319.4,5.2),(-22.6,-316.6,0),58),window=((20.6,-303.2,5.3),(27.8,-301.4,4.7),62),pelmet=((23.6,-303.4,5.6),(27.8,-303.6,6.9),40),door=((-12.6,-303.6,5.3),(-12.6,-294.2,4.0),62),vest=((15.6,-298.8,5.3),(21.0,-291.5,4.0),76),mirror=((-2.8,-301.9,5.4),(-2.8,-294.2,5.0),70),brack=((-33.6,-335.2,5.4),(-33.2,-338.4,6.0),46),seat=((-22.6,-318.5,3.1),(-20.35,-317.9,1.6),50),posy=((-19.6,-314.9,3.9),(-18.45,-315.95,2.75),34),wreath=((-22.2,-313.5,5.4),(-18.7,-316.2,8.3),74),side=((-24.4,-331.8,4.6),(-26.6,-329.3,2.0),54))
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
def face_all():
    face_up(EY_)
    for n in('ra_doorl','ra_doorr','ra_doors'): TURNED.add('i_'+n); face_up([(x,q*y,z) for q in(-1,1) for x,y in((-1.4,3.4),(LW/2,3.),(LW/2,1.6),(LW+1.4,3.4)) for z in(5.4,3.2,1.2)],'i_'+n,.10)
if __name__=='__main__': face_all(); finish('restaurant',EYES,VIEWS,[(-32.,-316.,5.2),(0.,-310.,5.2),(17.,-319.,5.2),(-18.,-326.,5.2)],None,sky=((.6,.7,.8),.02),res=4096,exposure=1.0,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-41.5),fog=['#c3d3e0',.00052]))
