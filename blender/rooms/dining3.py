"""Third class dining saloon on F Deck, amidships: two rooms, one before and one abaft a watertight bulkhead, 100 ft long and the full breadth of the ship, 473 seats. Ship feet: x to starboard, y to the bow, z up from the deck.
Measured from Bedford Lemere's photograph of Olympic's forward room (NMM G10782; camera solved: eye 22.54,-112.2,5.17, pillars 6 ft apart, frames and coal shoots of Titanic's F Deck plan within 1 px) and from Fig. 118 of The Shipbuilder, June 1911. What each thing rests on: research/rooms/dining3.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *
from mathutils.geometry import delaunay_2d_cdt
SRC=open('rooms/library2.py').read(); exec(SRC[SRC.index('# --- shared ---'):SRC.index('# --- end shared ---')])   # mouldings, panels, bent sections and settle() are the ones of the other second class rooms
import geo as GEO,kit as KIT; from mathutils.kdtree import KDTree
# (from dining2.py) Which way a face looks is known for everything that is drawn on a wall, a floor or a box; only the rest is left to the vote of the eyes (settle, orient_piece), which got panels above eye height and table cloths wrong
FR=[None]; KNOWN=set(); _add=GEO.add
def add_(mat,V,F,UV,g=None):
    D=FR[0]
    if D is not None:
        P=np.asarray(V,float).reshape(-1,3); a=0.; t=0.
        for f in F: q=P[list(f)]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); a+=0. if isinstance(D,str) else float(n@D); t+=float(np.linalg.norm(n))
        if isinstance(D,str) or abs(a)>.004*t:
            if a<0: F=[tuple(f)[::-1] for f in F]; UV=[list(u)[::-1] for u in UV]
            KEEP.add(CID[0]); KNOWN.add(CID[0])
    _add(mat,V,F,UV,g)
GEO.add=add_
def facing(fn):
    def w(m,F,*a,**k):
        old=FR[0]; o=np.asarray(F(0.,0.,0.),float); FR[0]=np.asarray(F(0.,0.,1.),float)-o
        try: return fn(m,F,*a,**k)
        finally: FR[0]=old
    return w
rect,wallr,ring,run,relief=[facing(f) for f in(rect,wallr,ring,run,relief)]; _box,_op=box,KIT.orient_piece
def slab(m,F,u0,u1,v0,v1,d0,d1,**k):   # as in the kit, with its narrow sides facing outwards
    rect(m,F,u0,u1,v0,v1,d1,**k); o=np.asarray(F(0.,0.,0.),float); U,V=[np.asarray(F(*q),float)-o for q in((1.,0.,0.),(0.,1.,0.))]
    for a,b,n in(((u0,v0),(u0,v1),-U),((u1,v1),(u1,v0),U),((u1,v0),(u0,v0),-V),((u0,v1),(u1,v1),V)):
        l=math.hypot(b[0]-a[0],b[1]-a[1]); old=FR[0]; FR[0]=n; quad(m,[F(*a,d0),F(*b,d0),F(*b,d1),F(*a,d1)],[(0,0),(l/4,0),(l/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)]); FR[0]=old
def box(*a,**k):
    old=FR[0]; FR[0]='as drawn'
    try: _box(*a,**k)
    finally: FR[0]=old
def known_(g):   # the shared shapes are turned once more when the room is finished: what is known is put back afterwards, and gets no second side
    S={k:[(i,a['f'][i],a['uv'][i]) for i,c in enumerate(a['c']) if c in KNOWN] for k,a in ACC.items() if k[0]==g}; P=[]; o=KIT.add
    for k,L in S.items(): V=np.concatenate(ACC[k]['v']); P+=[V[list(f)].mean(0) for _,f,_ in L]
    t=KDTree(max(1,len(P))); [t.insert(p,i) for i,p in enumerate(P)]; t.balance()
    def few(m,V,F,UV,g_=None):
        q=np.asarray(V,float); n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); n/=np.linalg.norm(n)+1e-12; h=t.find(q.mean(0)-n*.006)
        if P and h[2]<.0006: RID.append(ROOM[0]); CID[0]+=1
        else: o(m,V,F,UV,g_)
    KIT.add=few
    try: _op(g)
    finally: KIT.add=o
    for k,L in S.items():
        for i,f,u in L: ACC[k]['f'][i]=f; ACC[k]['uv'][i]=u
KIT.orient_piece=known_
poly=facing(poly); pi=math.pi; AT=json.load(open('tex/d3_atlas.json')); AV,UVP=AT['avg'],AT['uv']; lin=lambda k:tuple((c/255)**2.2 for c in AV[k])   # average colour of a picture, as light
EN=lambda **k:dict(k='enamel',**k); WH=(.835,.805,.725)
mat('wall',tex='d3_steel.jpg',nrm='d3_steel_n.png',rough=.36,ns=.5,lm=True,bakecol=lin('steel'),web=EN()); mat('ceil',tex='d3_steel.jpg',nrm='d3_steel_n.png',rough=.42,ns=.4,lm=True,bakecol=lin('steel'),web=EN()); mat('board',tex='d3_match.jpg',nrm='d3_match_n.png',rough=.36,ns=.8,lm=True,bakecol=lin('match'),web=EN())
mat('whit',WH,.36,web=EN(cut=1.6,spp=900)); mat('whf',WH,.36,web=EN(cut=9.,sharp=60)); mat('floor',tex='d3_floor.jpg',nrm='d3_floor_n.png',rough=.52,ns=.35,lm=True,bakecol=lin('floor'),web=dict(k='paint'))
VA=lambda **k:dict(k='varnish',**k); mat('chr',tex='d3_chair.jpg',rough=.27,bakecol=lin('chair'),web=VA(cut=9.,sharp=62)); mat('top',tex='d3_chair.jpg',rough=.24,bakecol=lin('chair'),web=VA(cut=1.6)); mat('frm',(.040,.024,.015),.32,web=VA(cut=9.)); mat('iron',(.020,.018,.016),.42,.45,web=dict(k='iron',cut=9.,sharp=50))
mat('cloth',tex='d3_cloth.jpg',nrm='d3_cloth_n.png',rough=.74,ns=.7,bakecol=lin('cloth'),web=dict(k='linen',cut=1.4,sharp=62,spp=1500)); mat('post',tex='d3_poster.jpg',rough=.30,bakecol=(.35,.33,.27),web=dict(k='glaze',cut=9.)); mat('menu',tex='d3_menu.jpg',rough=.75,two=True,bakecol=(.75,.68,.52),web=dict(k='paint',cut=9.)); mat('fruit',tex='d3_fruit.jpg',rough=.30,bakecol=lin('fruit'),web=dict(k='glaze',cut=9.,sharp=60)); mat('flag',tex='d3_flag.png',rough=.2,alpha=True,two=True,bakecol=(.38,.03,.02),web=dict(k='glaze',cut=9.))
mat('ware',(.80,.79,.74),.13,web=dict(k='glaze',cut=9.,sharp=50)); mat('sauce',(.022,.010,.007),.10,web=dict(k='glaze',cut=9.)); mat('nick',(.72,.70,.66),.25,1.,web=dict(k='metal',cut=9.)); mat('hnd',(.030,.020,.015),.34,web=VA(cut=9.)); mat('brass',(.70,.50,.23),.27,1.); mat('bronze',(.14,.088,.045),.34,.85); mat('salt',(.90,.90,.88),.8,web=dict(cut=9.))
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('bulb',(1,.86,.66),.25,tex='s_glass.jpg',emit=5.)
# ---------------- the places. y forward, x to starboard, feet of the ship
HC,BZ,XS=8.40,7.57,45.40   # underside of the deck above, underside of its beams (channel bars 10 in deep), inside of the ship's side
YF,YM,YN,YS=-55.10,-109.07,-109.80,-152.22   # forward bulkhead, the two faces of the bulkhead between the saloons, pantry wall to starboard
YP,YPO,XPO=-157.50,-154.52,-33.48; YW,YX=-88.37,-135.33; XF,XG,XH,XK=20.90,-20.45,21.21,-20.44   # pantry walls to port; after face of the forward boiler casing, forward face of the after one; their sides
FA,FB_=(-11.44,12.13,-100.48),(-11.31,12.57,-123.34); WL,WF,WA=10.17,-105.75,-115.45; XA,YA=-32.06,-99.94   # the two fan rooms; outside of the stair well; the ash place
AR=[(XF,XS,YM,YF),(-XS,XG,YA,YF),(XA,XG,YM,YA),(FA[1],XF,YM,YW),(XG,FA[0],YM,YW),(FA[0],FA[1],WF,FA[2]),(FA[0],-WL,YM,WF),(WL,FA[1],YM,WF),(XH,XS,YS,YN),(-XS,XPO,YPO,YN),(XPO,XK,YP,YN),(FB_[1],XH,YX,YN),(XK,FB_[0],YX,YN),(FB_[0],FB_[1],FB_[2],WA),(WL,FB_[1],WA,YN),(FB_[0],-WL,WA,YN)]
FRM=[-100.02+3*k for k in range(-19,16)]; XGI=29.49; CH={1:[(-106.58,-103.75),(-83.15,-80.04),(-57.98,YF),(-121.41,-118.50),(-148.35,-145.30)],-1:[(-83.01,-79.74),(-58.11,YF),(-121.49,-118.56),(-148.51,-145.53)]}; WEB={1:(-73.02,-130.10),-1:(-73.02,-130.50)}; XC0,ZB=42.62,4.20; XC1=XC0-.816*ZB; AE=(36.30,-103.75,-100.80)
ZP=6.02; PT={s:[-89.52,-84.05,-65.52,-59.52,-113.52,-125.52,-134.52,-140.52] for s in(1,-1)}   # sidelights: the first four as in the two photographs of Olympic, the other four are a guess on the same pattern
S44,S4=(4.,4.),(2.13,4.); FL=lambda u,v,d:(u,v,d); GL=lambda u,v,d:(u,d,v); onw=lambda n:math.degrees(math.atan2(-n[0],n[1])); LN=.42
def hand(F): o,a,b,c=[np.asarray(F(*q),float) for q in((0.,0.,0.),(1.,0.,0.),(0.,1.,0.),(0.,0.,1.))]; return o,a-o,b-o,c-o,float(np.sign(np.cross(a-o,b-o)@(c-o)))
def raw(m,V,F,U):   # faces whose outside is known
    old=FR[0]; FR[0]='as drawn'; GEO.add(m,V,F,U); FR[0]=old
def bar(m,p,q,N,prof,caps=False,rep=4.,vs=2.):
    """a closed section (a along N, b along travel x N) from p to q"""
    p,q,N=[np.asarray(v,float) for v in(p,q,N)]; T=q-p; L=np.linalg.norm(T); T/=L; N=N-T*(N@T); N/=np.linalg.norm(N); B=np.cross(T,N); pr=np.asarray(prof,float); x,y=pr[:,0],pr[:,1]
    if (x*np.roll(y,-1)-y*np.roll(x,-1)).sum()<0: pr=pr[::-1]
    n=len(pr); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[pr,pr[:1]],axis=0),axis=1))]; V=[e+N*a+B*b for e in(p,q) for a,b in pr]; F=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; o=float(p@T)/rep; U=[[(o,s[i]/vs),(o,s[i+1]/vs),(o+L/rep,s[i+1]/vs),(o+L/rep,s[i]/vs)] for i in range(n)]
    if caps: c=[(a/vs,b/vs) for a,b in pr]; F+=[tuple(range(n,2*n)),tuple(range(n))[::-1]]; U+=[c,c[::-1]]
    raw(m,V,F,U)
def riv(F,P,r=.042,m='whf'):
    """rivet heads, all in one piece"""
    o,U,V,N,h=hand(F); A=np.arange(5)*2*pi/5+.3; c,s=np.cos(A),np.sin(A); W=[];Q=[]
    for u,v in P:
        k=len(W); b=o+U*u+V*v; W+=[b+(U*c[i]+V*s[i])*r for i in range(5)]+[b+N*r*.52+(U*c[i]+V*s[i])*r*.60 for i in range(5)]; f=[(k+i,k+(i+1)%5,k+5+(i+1)%5,k+5+i) for i in range(5)]+[tuple(k+5+i for i in range(5))]; Q+=f if h>0 else [x[::-1] for x in f]
    if Q: raw(m,W,Q,[[(0,0)]*len(f) for f in Q])
col=lambda u,a,b,st=.42:[(u,z) for z in np.linspace(a,b,max(2,int((b-a)/st)+1))]; row=lambda v,a,b,st=.6:[(u,v) for u in np.linspace(a+.12,b-.12,max(2,int((b-a)/st)+1))]
def free(a,b,gaps):   # what is left of a..b
    x=a; o=[]
    for g,h in sorted(gaps): o.append((x,g)); x=h
    return [(p,q) for p,q in o+[(x,b)] if q-p>.04]
def plates(F,a,b,holes=(),lap=6.,z1=HC,foot=True):
    """steel plating: laps with a row of rivets, an angle bar along the deck"""
    wallr('wall',F,a,b,0,z1,holes=holes,sc=S44); g=[(h[0]-.34,h[1]+.34) for h in holes if h[2]<=0]; n=max(1,round((b-a)/lap)); X=[a+(b-a)*(i+.5)/n for i in range(n)]
    for x in X:
        if all(not p-.2<x<q+.2 for p,q in g): slab('whit',F,x-.15,x+.15,.30,z1,0,.022); riv(lambda u,v,d:F(u,v,d+.022),col(x-.07,.55,z1-.2))
    if foot:
        for p,q in free(a,b,g): slab('whit',F,p,q,0,.30,0,.03); riv(lambda u,v,d:F(u,v,d+.03),row(.17,p,q))
def boards(F,a,b,holes=()):
    wallr('board',F,a,b,0,HC,holes=holes,sc=S4)
    for p,q in free(a,b,[(h[0]-.34,h[1]+.34) for h in holes if h[2]<=0]): slab('whit',F,p,q,0,.42,0,.055)
def cased(F,a,b,h,m='whf',back=LN):
    ring(m,F,[(a,-.02),(b,-.02),(b,h),(a,h)],[(-.32,0),(-.32,.045),(-.29,.07),(-.05,.07),(0,.045),(0,-.05)]); jamb(m,F,a,b,0,h,-.05,-back); quad('floor',[F(a,0,0),F(b,0,0),F(b,0,-back),F(a,0,-back)],[(a/8,0),(b/8,0),(b/8,back/8),(a/8,back/8)])
DH=6.62
# ---------------- walls
FD=lambda c,w=2.45:(c-w/2,c+w/2,0,DH); WD=[(20.4,25.0,0,6.9),(-25.0,-20.4,0,6.9)]   # the photograph was taken through the starboard one from 3 ft behind it and shows no edge: at least 4.4 ft wide and 6.8 ft high
DOORS_=[(WY(YW,-1),14.3,2.45,'dlk',-1),(WY(YW,-1),-13.3,2.45,'dlk',-1),(WY(YX,1),14.9,2.45,'dlk',1),(WY(YX,1),-13.0,2.45,'dlk',1),(WY(FA[2],-1),-.8,2.45,'dlk',-1),(WY(FB_[2],1),-.4,2.45,'dlk',1),(WY(YS,1),26.1,2.45,'dlk',-1),(WY(YP,1),-22.7,2.45,'dlk',-1),(WY(YF,-1),-27.5,3.0,'dwt',1)]
def fl(a,b,c,e): rect('floor',FL,a,b,c,e,0.,sc=(8.,8.)); rect('ceil',lambda u,v,d:(u,v,HC-d),a,b,c,e,0.,sc=S44)
[fl(*a) for a in AR]
for s in(1,-1):
    a,b=(WL,XS) if s>0 else (XA,-WL); boards(WY(YM,1),a,b,holes=[WD[0 if s>0 else 1]]); a,b=(WL,XS) if s>0 else (-XS,-WL); boards(WY(YN,-1),a,b,holes=[WD[0 if s>0 else 1]])
    plates(WX(s*WL,s),YM,WF); plates(WX(s*WL,s),WA,YN)
boards(WY(YF,-1),XF,XS); boards(WY(YF,-1),-XS,XG,holes=[FD(-27.5,3.0)]); boards(WY(YS,1),XH,XS,holes=[FD(26.1)]); boards(WY(YP,1),XPO,XK,holes=[FD(-22.7)]); boards(WX(XPO,1),YP,YPO); boards(WY(YPO,1),-XS,XPO)
plates(WY(WF,1),-WL,WL,holes=[(.35,9.55,0,6.9)]); plates(WY(WA,-1),-WL,WL,holes=[(-9.55,-.35,0,6.9)])
plates(WX(FA[1],1),FA[2],YW); plates(WX(FA[0],-1),FA[2],YW); plates(WY(FA[2],-1),FA[0],FA[1],holes=[FD(-.8)]); plates(WX(FB_[1],1),YX,FB_[2]); plates(WX(FB_[0],-1),YX,FB_[2]); plates(WY(FB_[2],1),FB_[0],FB_[1],holes=[FD(-.4)])
plates(WY(YW,-1),FA[1],XF,holes=[FD(14.3)],lap=9.); plates(WY(YW,-1),XG,FA[0],holes=[FD(-13.3)],lap=9.); plates(WY(YX,1),FB_[1],XH,holes=[FD(14.9)],lap=9.); plates(WY(YX,1),XK,FB_[0],holes=[FD(-13.0)],lap=9.)
plates(WX(XF,1),YW,YF); plates(WX(XG,-1),YW,YF); plates(WX(XH,1),YS,YX); plates(WX(XK,-1),YP,YX); plates(WX(XA,1),YM,YA,lap=2.6); plates(WY(YA,1),-XS,XA,lap=2.6)
for F,a,b in((WY(WF,1),.35,9.55),(WY(WA,-1),-9.55,-.35)): cased(F,a,b,6.9,'whf',LN); portal(lambda u,v,d,F=F:F(u,v,d-.40),a,b,6.9,'deckF',kind='open')
for F,c,w,nm,t in DOORS_: cased(F,c-w/2,c+w/2,DH); q=F(c-w/2+.02,.02,-.20); swing(nm,q[0],q[1],.02,0,w-.04,t); portal(lambda u,v,d,F=F:F(u,v,d-.40),c-w/2,c+w/2,DH,'deckF')
# ---------------- the ship's side: bare plating, frames with bracket knees, web frames, coal shoots, sidelights
def port(q):
    GRP[0]='i_port'+('' if q else '~'); F=GL; n=28 if q else 10; hoop=lambda m,prof:grid(m,[[F(r*math.cos(a),ZP+r*math.sin(a),d) for r,d in prof] for a in np.linspace(0,2*pi,n+1)],[[(a/2,i*.05) for i in range(len(prof))] for a in np.linspace(0,2*pi,n+1)])
    FR[0]=np.array((0,1.,0)); hoop('whf',[(.64,.034),(.985,.034),(1.02,.0)]); FR[0]=None; hoop('bronze',[(.585,-.09),(.565,-.01),(.590,.075),(.625,.10),(.70,.10),(.755,.075),(.765,.03)] if q else [(.575,-.05),(.60,.09),(.76,.04)]); poly('pane',F,[(.58*math.cos(t),ZP+.58*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]],-.05); hoop('whf',[(.655,.04),(.655,-.34)])
    if q:
        riv(lambda u,v,d:F(u,v,d+.034),[(.88*math.cos(t),ZP+.88*math.sin(t)) for t in np.arange(12)*pi/6+.26],.036); [box('bronze',u-.05,u+.05,.03,.13,ZP+.70,ZP+.86) for u in(-.17,.17)]; tube('bronze',[F(-.27,ZP+.80,.10),F(.27,ZP+.80,.10)],.028,6)
        for a in(-2.35,-.79): c,s=math.cos(a),math.sin(a); tube('bronze',[F(.70*c,ZP+.70*s,.09),F(.86*c,ZP+.86*s,.11)],.030,6); ball('bronze',F(.86*c,ZP+.86*s,.14),(.05,.055,.05),n=4,m=7); tube('bronze',[F(.86*c-.08*s,ZP+.86*s+.08*c,.17),F(.86*c+.08*s,ZP+.86*s-.08*c,.17)],.020,5)
[port(q) for q in(1,0)]; GRP[0]='main'; INST['port']=[(s*XS,y,0,90*s) for s in(1,-1) for y in PT[s]]
def near(s,y): return any(a-.32<y<b+.05 for a,b in CH[s]) or any(abs(y-w)<.6 for w in WEB[s]) or s>0 and AE[1]-.05<y<AE[2]+.05 or s<0 and YM<y<YA+.3
def bay(F,a,b,ys):
    if not ys: return rect('wall',F,a,b,0,HC,0.,sc=S44)
    y=ys[0]; A=[a,y-.70,y+.70,b]; B=[0,ZP-.70,ZP+.70,HC]; V=[(u,v) for v in B for u in A]; Q=[(4*j+i,4*j+i+1,4*j+i+5,4*j+i+4) for j in range(3) for i in range(3) if (i,j)!=(1,1)]   # eight fields round a square hole, its corners lie under the doubling ring
    if hand(F)[4]<0: Q=[q[::-1] for q in Q]
    raw('wall',[F(u,v,0.) for u,v in V],Q,[[(V[j][0]/4,V[j][1]/4) for j in q] for q in Q])
KN=[(1.45*math.cos(t),1.45*math.sin(t)) for t in np.linspace(pi/2,0,9)]; rv=lambda y:[(y+.17,z) for z in np.arange(.55,7.0,.55)]
for s in(1,-1):
    F=WX(s*XS,-s); ends=((YM,YF),(YS,YN)) if s>0 else ((YA,YF),(YPO,YN))
    for a,b in ends:
        X=[a]+[y for y in FRM if a+.3<y<b-.3 and not near(s,y)]+[b]; [bay(F,p,q,[y for y in PT[s] if p<y<q]) for p,q in zip(X,X[1:])]
        for y in FRM:
            if a+.3<y<b-.3 and not near(s,y):
                bar('whit',(s*XS,y,0),(s*XS,y,HC+.03),(-s,0,0),[(-.02,0),(.75,0),(.75,-s*.28),(.712,-s*.28),(.70,-s*.045),(-.02,-s*.045)]); xk=XS-.75; P=[(s*xk,BZ)]+[(s*(xk-1.45+c),BZ-1.45+e) for c,e in KN]; [poly('whit',WY(y+k*.022,k),P,0.) for k in(-1,1)]; grid('whit',[[(s*(xk-1.45+c),y+k*.022,BZ-1.45+e) for k in(-1,1)] for c,e in KN],[[(i*.07,0),(i*.07,.02)] for i in range(9)]); riv(F,rv(y))
        for y in(a+5.3,a+20.6,a+35.8): riv(F,[(y+i*.21,z) for i in range(4) for z in(2.95,3.2,3.45,3.7)] if a<y<b-1 and not any(c-1<y<e+.3 for c,e in CH[s]) else [])
    for y in WEB[s]:
        x0,x1=sorted((s*42.45,s*(XS+.02))); box('whit',x0,x1,y-.035,y+.035,0,HC+.03); x0,x1=sorted((s*42.45,s*42.83)); [box('whit',x0,x1,*sorted((y+k*.035,y+k*.075)),0,HC+.03) for k in(-1,1)]; box('whit',*sorted((s*42.41,s*42.45)),y-.17,y+.17,0,HC+.03); [riv(WY(y+k*.075,k),col(s*42.66,.4,7.4,.36)) for k in(-1,1)]
    for a,b in CH[s]:
        if s>0 and a<-103 and b>-105: ed=[(a,-1)]
        else: ed=[(a,-1)]+([(b,1)] if b<YF-.5 else [])
        P=[(s*XS,0),(s*XC1,0),(s*XC0,ZB),(s*XC0,HC),(s*XS,HC)]
        for y,k in ed: poly('wall',WY(y,k),P,0.,sc=S44); riv(WY(y,k),col(s*(XC0+.16),ZB+.2,7.45,.38)+[(s*(XC1+.20+(XC0-XC1)*t),.12+ZB*t) for t in np.linspace(0,1,12)[:-1]])
        rect('wall',WX(s*XC0,-s),a,b,ZB,HC,sc=S44); c,e=(XC0-XC1),ZB; l=math.hypot(c,e); G=lambda u,v,d:(s*(XC1+c*v/l-d*e/l),u,e*v/l+d*c/l); rect('wall',G,a,b,0,l,sc=S44); riv(WX(s*XC0,-s),col(a+.14,ZB+.15,7.45,.38)+col(b-.14,ZB+.15,7.45,.38)); riv(G,col(a+.14,.2,l-.15,.42)+col(b-.14,.2,l-.15,.42)); slab('whit',WX(s*XC0,-s),a,b,ZB-.02,ZB+.10,0,.02)
F=WY(AE[1],-1); rect('wall',WX(AE[0],-1),AE[1],AE[2],0,HC,sc=S44); rect('wall',WY(AE[2],1),AE[0],XS,0,HC,sc=S44); rect('wall',F,AE[0],XC0,0,HC,sc=S44); riv(WX(AE[0],-1),col(AE[1]+.15,.4,HC-.2)+col(AE[2]-.15,.4,HC-.2)); riv(WY(AE[2],1),col(AE[0]+.15,.4,HC-.2)+col(40.6,.4,HC-.2)); slab('whit',WX(AE[0],-1),AE[1],AE[2],0,.30,0,.03); slab('whit',WY(AE[2],1),AE[0],XS-.8,0,.30,0,.03)
# ---------------- overhead: beams, girders, pillars, ventilating trunks, pipes
def spans(y):
    o=[]
    for a,b in sorted((a,b) for a,b,c,e in AR if c<y<e):
        if o and a<=o[-1][1]+.02: o[-1][1]=max(o[-1][1],b)
        else: o.append([a,b])
    return o
for y in FRM:
    if min(abs(y-w) for w in(YM,YN))<.2: continue
    for a,b in spans(y): bar('whit',(a-.03,y,0),(b+.03,y,0),(0,1,0),[(0,HC+.03),(0,BZ),(-.29,BZ),(-.29,BZ+.035),(-.05,BZ+.052),(-.045,HC+.03)])
for y in FRM:   # each beam is held to the girder by a lug with two rivets
    for k in(1,-1):
        if any(a<XGI*k<b for a,b in spans(y)) and min(abs(y-w) for w in(YM,YN))>.2: F=WY(y-.045,-1); a,b=sorted((k*(XGI-.50),k*(XGI-.02))); slab('whit',F,a,b,7.62,7.90,0,.03); riv(lambda u,v,d:F(u,v,d+.03),[(a+.13,7.78),(b-.13,7.78)],.05)
for x in[k*v for k in(1,-1) for v in(18.0,22.4,26.8,31.2,35.6,40.0)]:   # angle bars from the bulkhead to the first beam, 4.4 ft apart: two of them stand in the photograph
    for y0,y1 in((YM,-106.07),(YN,-111.97)):
        if any(a<x-.1 and x+.35<b and c-.1<(y0+y1)/2<e+.1 for a,b,c,e in AR): bar('whit',(x,y0,0),(x,y1,0),(0,0,1.),[(HC+.03,0),(HC-.46,0),(HC-.46,.04),(HC-.05,.045),(HC-.04,.30),(HC+.03,.30)]); riv(lambda u,v,d:(u,v,HC-.04-d),[(x+.18,v) for v in np.arange(min(y0,y1)+.2,max(y0,y1)-.1,.29)],.045)
box('whit',12.2,29.2,-103.345,-103.312,7.28,7.96); box('whit',12.2,29.2,-103.312,-103.06,7.28,7.315); riv(WY(-103.345,-1),[(12.4+.41*k,7.87) for k in range(41)],.045)   # a riveted plate along the second beam, starboard side: measured
IS=lambda z0,z1,f=.24,w=.03:[(-f,z0),(f,z0),(f,z0+.04),(w,z0+.055),(w,z1-.055),(f,z1-.04),(f,z1),(-f,z1),(-f,z1-.04),(-w,z1-.055),(-w,z0+.055),(-f,z0+.04)]
for s in(1,-1):
    for a,b in((YM,YF),(YS if s>0 else YP,YN)): bar('whit',(s*XGI,a,0),(s*XGI,b,0),(-1,0,0),IS(6.87,BZ-.015))
def pillar(q):
    GRP[0]='i_pil'+('' if q else '~'); n=18 if q else 7; lathe('whit',[(.30,0),(.30,.03),(.285,.045),(.205,.05),(.186,.07),(.183,.12),(.183,6.60),(.180,6.68),(.150,6.80),(.08,6.86)] if q else [(.30,0),(.19,.05),(.183,6.62),(.09,6.86)],(0,0,0),n)
    if q: riv(FL,[(.245*math.cos(t),.245*math.sin(t)) for t in np.arange(6)*pi/3],.030); [riv(lambda u,v,d,k=k:(k*(.055+.03+d),u,v),[(0,7.24),(0,6.98)],.062) for k in(-1,1)]
    T=[(-.17,6.62),(.17,6.62),(.17,7.24)]+[(.17*math.cos(t),7.24+.20*math.sin(t)) for t in np.linspace(0,pi,9 if q else 3)[1:-1]]+[(-.17,7.24)]; [slabp('whf',WX(0,k),[(k*u,v) for u,v in T],.03,.085,.012,k=1) if q else box('whf',*sorted((k*.03,k*.085)),-.17,.17,6.62,7.42) for k in(-1,1)]
[pillar(q) for q in(1,0)]; GRP[0]='main'; YPL={1:[-100.02+6*k for k in range(7)],-1:[-94.02+6*k for k in range(6)]}; INST['pil']=[(s*XGI,y,0,0) for s in(1,-1) for y in YPL[s]]+[(s*XGI,-118.02-6*k,0,0) for k in range(6) for s in(1,-1)]
def trunk(x0,xc,yc,s,y1):
    """flat ventilating trunk of sheet iron: along the end of the casing, round its corner, then along its side. s: +1 when it goes forward, -1 when it goes aft"""
    z0,z1,W=6.70,BZ-.02,2.30; A=[(xc+W*math.sin(t),yc-s*W*math.cos(t)) for t in np.linspace(0,pi/2,9)]; O=[(x0,yc-s*W)]+A+[(xc+W,y1)]; I=[(x0,yc)]+[(xc,yc)]*9+[(xc,y1)]; L=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(O,O[1:])])]
    for z,f in((z0,-1),(z1,1)):
        FR[0]=np.array((0,0,float(f)))
        for i in range(len(O)-1): Q=[O[i],O[i+1],I[i+1]]+([I[i]] if I[i]!=I[i+1] else []); GEO.add('whit',[(*p,z) for p in Q],[tuple(range(len(Q)))],[[(p[0]/4,p[1]/4) for p in Q]])
        FR[0]=None
    P=[]
    for i,(a,b) in enumerate(zip(O,O[1:])):
        d=np.subtract(b,a)/math.dist(a,b); n=np.array((d[1],-d[0]))*s; F=lambda u,v,e,a=a,d=d,n=n:(a[0]+d[0]*u+n[0]*e,a[1]+d[1]*u+n[1]*e,v); l=math.dist(a,b); rect('whit',F,0,l,z0,z1,0.); k=max(1,round(l/.36)); riv(F,[((j+.5)*l/k,z0+.075) for j in range(k)],.030)
trunk(FA[1],XF,YW,1,YF); trunk(FB_[1],XH,YX,-1,YS)
tube('whf',[(x,-101.3,7.40) for x in np.linspace(FA[1],AE[0],14)],.135,10); [tube('whf',[(x-w,-101.3,7.40),(x+w,-101.3,7.40)],.152,10) for x,w in((14.2,.055),(18.45,.055),(23.8,.03),(26.3,.055),(33.,.055))]; [box('whf',x-.05,x+.05,-101.315,-101.285,7.53,HC+.02) for x in(14.2,18.45,26.3,33.)]; [box('whf',x-.085,x+.085,YW-2.33,YW-2.295,6.68,HC) for x in(14.6,19.7)]; [box('whf',XF+2.295,XF+2.33,y-.085,y+.085,6.68,HC) for y in(-82.9,-73.9,-64.9)]
PB=[(23.9,-58.72,7.27),(30,-58.72,7.27),(36,-58.72,7.27),(42.6,-58.72,7.27)]+[tuple(p) for p in crom([(43.3,-58.72,7.24),(43.95,-58.72,6.85),(44.14,-58.72,6.2),(44.15,-58.72,5.0),(44.15,-58.72,3.4),(44.32,-58.72,2.7),(44.62,-58.72,2.1),(44.72,-58.72,1.2),(44.72,-58.72,0.)],3)]; tube('whf',PB,.20,12)
# ---------------- lamps and hooks. The photograph shows small round lamps, about 3.4 in across, just below iron hooks under the beams, and few of them: at x 28.2, y -91 and at 27.4, about -60, one more near the side; none on the beams between. The rest repeat that spacing (guess). Hooks without lamps: on every second beam at x 28.1 and 35
def lampg(q):
    GRP[0]='i_lamp'+('' if q else '~'); n=22 if q else 7
    if q: tube('iron',[(0,.022,-.155),(.028,0,-.205),(.030,0,-.255),(0,0,-.285),(-.030,0,-.255),(-.028,0,-.205),(0,.022,-.155)],.008,5); lathe('brass',[(0,-.275),(.030,-.278),(.034,-.300),(.062,-.310),(.066,-.345),(.058,-.350)],(0,0,0),16); tube('whf',[(.02,0,-.285),(.09,.02,-.20),(.13,.05,-.08),(.14,.05,.0)],.011,5)
    lathe('bulb',[(.055,-.338),(.095,-.352),(.130,-.385),(.146,-.430),(.140,-.480),(.112,-.525),(.066,-.553),(0,-.563)] if q else [(.05,-.33),(.145,-.41),(.12,-.52),(0,-.563)],(0,0,0),n)
def bhook(q): GRP[0]='i_bhook'+('' if q else '~'); tube('iron',[(0,0,.02),(0,0,-.06),(0,.030,-.115),(0,.052,-.165),(0,.022,-.215),(0,-.035,-.208),(0,-.052,-.150)] if q else [(0,0,.02),(0,.04,-.14),(0,-.04,-.20)],.013,5 if q else 3)
[f(q) for f in(lampg,bhook) for q in(1,0)]; GRP[0]='main'; inr=lambda x,y,m=.5:any(a+m<x<b-m and c+m<y<e-m for a,b,c,e in AR)
LM=[(s*x,y) for s in(1,-1) for x,y in((28.2,-91.02),(27.4,-61.02),(41.,-91.02),(41.,-58.02),(15.4,-106.02),(5.4,-103.02),(28.2,-121.02),(27.4,-142.02),(41.,-121.02),(41.,-139.02),(15.4,-124.02),(5.4,-118.02))]+[(-27.4,-154.02)]; assert all(inr(*p) for p in LM); INST['lamp']=[(x,y-.145,BZ,0) for x,y in LM]
INST['bhook']=[(s*x,y-.145,BZ,0) for s in(1,-1) for x in(28.15,35.) for y in[-61.02-6*k for k in range(6)]+[-115.02-6*k for k in range(6)]]; INST['bhook']+=[(x,y-.145,BZ,0) for x,y in LM if not any(abs(x-a)<.2 and abs(y-.145-b)<.1 for a,b,_,_ in INST['bhook'])]; INST['lamp']=[next(((a,b,c,0) for a,b,c,_ in INST['bhook'] if abs(x-a)<.2 and abs(y-b)<.1),(x,y,z,0)) for x,y,z,_ in INST['lamp']]; print('LAMPS',len(LM),'HOOKS',len(INST['bhook']))
for x,y0,y1 in[(s*28.2,a,b) for s in(1,-1) for a,b in((-104.,YF),(-152. if s>0 else -156.,YN))]+[(s*41.0,a,b) for s in(1,-1) for a,b in((-97.5,YF),(-145.,YN))]: tube('whf',[(x+.33,y,BZ-.028) for y in np.arange(y0,y1+.1,3.)],.026,5)
for x,y in LM: lamp(x,y-.145,BZ-.72,700,(1,.87,.72),.16)
for s in(1,-1):
    for y in PT[s]: lamp(s*(XS+.02),y,ZP,260,(.93,.97,1.),.80,'AREA',h=.80,to=(s*(XS-9),y,ZP))   # in the opening itself, so that the ring shades the plating beside it
# ---------------- doors
def leaf3(nm,W,H):
    """painted door of two panels, as beside the poster in the photograph"""
    GRP[0]='i_'+nm; t=.07; a,b=.36,W-.36
    for r in((0,a,0,H),(b,W,0,H),(a,b,H-.38,H),(a,b,2.72,3.44),(a,b,0,.72)): box('whf',r[0],r[1],-t,t,r[2],r[3])
    for F in(WY(t,1),WY(-t,-1)):
        for z0,z1 in((.72,2.72),(3.44,H-.38)): ring('whf',F,R(a,b,z0,z1),[(0,0),(.02,.018),(.05,.012),(.07,-.035)]); rect('whf',F,a+.07,b-.07,z0+.07,z1-.07,-.035)
        s=1 if F(0,0,1)[1]>F(0,0,0)[1] else -1; c=F(W-.17,3.05,0); slab('brass',F,W-.25,W-.09,2.80,3.32,0,.014); tube('brass',[(c[0],c[1]+s*x,c[2]) for x in(.01,.06,.075,.10,.15,.185,.195)],[.035,.025,.045,.075,.08,.05,.0],12,cap=False)
def leafw(nm,W,H):
    """watertight door to the cooks' quarters: a stiffened steel plate held by clips"""
    GRP[0]='i_'+nm; box('whit',0,W,-.03,.03,0,H)
    for k in(-1,1):
        F=WY(k*.03,k); [slab('whit',F,0,W,z-.13,z+.13,0,.10) for z in(1.1,3.2,5.3)]; [slab('whit',F,x-.10,x+.10,0,H,0,.022) for x in(.12,W-.12)]; riv(lambda u,v,d:F(u,v,d+.022),col(.12,.3,H-.3,.5)+col(W-.12,.3,H-.3,.5),.036)
        for x in(.30,W-.30):
            for z in(.6,2.1,4.2,6.0): c=F(x,z,.03); ball('iron',c,(.06,.06,.06),n=4,m=7); p=F(x+(.28 if x>1 else -.22),z+.10,.09); tube('iron',[F(x,z,.08),p],.028,6)
leaf3('dlk',2.41,6.56); leafw('dwt',2.96,6.56); GRP[0]='main'
# the two watertight doors between the saloons: they stand open, run back along the forward side of the bulkhead, where there is room to walk past the gear
for s,(a,b,_,h) in zip((1,-1),WD):
    for F in(WY(YM,1),WY(YN,-1)): ring('whit',F,[(a,-.02),(b,-.02),(b,h),(a,h)],[(-.42,0),(-.42,.05),(-.05,.05),(-.05,.10),(0,.10),(0,0)]); riv(lambda u,v,d:F(u,v,d+.05),[(x,z) for x in(a-.24,b+.24) for z in np.arange(.4,h,.52)]+[(x,h+.24) for x in np.arange(a,b+.1,.5)],.040)
    F=WY(YM,1); jamb('whit',F,a,b,0,h,.0,-(YM-YN)); quad('floor',[F(a,0,0),F(b,0,0),F(b,0,YN-YM),F(a,0,YN-YM)],[(a/8,0),(b/8,0),(b/8,.09),(a/8,.09)])
    G=WY(YM,1); f=lambda p,q:(p,q) if s>0 else (-q,-p); x0,x1=f(25.3,30.5); [slab('whit',G,*f(20.0,30.8),z0,z1,.10,.26) for z0,z1 in((.02,.16),(h+.10,h+.26))]; slab('whit',G,x0,x1,.16,h+.10,.16,.215); [slab('whit',G,x0+.1,x1-.1,z-.12,z+.12,.215,.31) for z in(1.2,5.4)]; riv(lambda u,v,d:G(u,v,d+.215),[(x,z) for x in(x0+.12,x1-.12) for z in np.arange(.5,h,.5)],.038)
    slab('iron',G,*f(25.52,30.45),3.18,3.24,.215,.29); [slab('iron',G,*f(20.6+.105*i,20.6+.105*i+.055),3.24,3.30,.225,.285) for i in range(47,93)]; c=G(s*25.47,0,0); [box('iron',c[0]-.07,c[0]+.07,YM+.31,YM+.53,z-.04,z+.04) for z in(2.80,3.92)]; lathe('iron',[(0,3.20),(.20,3.20),(.22,3.215),(.22,3.305),(.20,3.32),(0,3.32)],(c[0],YM+.475,0),20,mod=lambda a,k:1+.06*math.cos(20*a)*(1<k<4)); tube('iron',[(c[0],YM+.475,z) for z in(2.75,4.6,6.4,HC)],.045,8)
# ---------------- posters, hooks, switches
def poster(k,F,u,v,w,h):
    o,U,V,N,hd=hand(F); a,b,c,e=UVP[k][:4]; ring('frm',F,R(u-w/2,u+w/2,v-h/2,v+h/2),[(0,0),(0,.07),(.025,.09),(.095,.085),(.135,.05),(.15,.032)]); rect('post',F,u-w/2+.15,u+w/2-.15,v-h/2+.15,v+h/2-.15,.032,uv=(a,b,c,e) if hd>0 else (b,a,c,e))
asp=lambda k:UVP[k][4]/UVP[k][5]; wd=lambda k,h:(h-.30)*asp(k)+.30
for k,F,u,v,h in(('ame',WX(FA[1],1),-93.4,4.95,2.16),('aus',WY(YW,-1),17.95,5.05,2.86),('dom',WX(XF,1),-85.7,4.98,2.55),('red',WX(XF,1),-75.4,4.98,2.95),('wsp',WX(XF,1),-62.6,4.98,2.95),('wsl',WY(YF,-1),30.05,4.95,3.25),('ley',WX(XC0,-1),-81.6,5.80,2.92),
    ('wsp',WY(WF,1),-4.9,4.9,3.1),('red',WX(FA[0],-1),-94.2,4.95,2.9),('dom',WX(XG,-1),-79.,4.95,2.6),('aus',WX(XG,-1),-66.,4.95,2.8),('ame',WY(YF,-1),-36.8,4.95,2.3),
    ('wsl',WY(WA,-1),5.1,5.05,3.1),('wsp',WX(FB_[1],1),-129.,4.95,2.95),('aus',WX(FB_[0],-1),-129.,4.95,2.8),('ame',WX(XH,1),-140.5,4.95,2.3),('dom',WY(YS,1),36.5,4.95,2.6),('red',WX(XK,-1),-146.,4.95,2.9),('wsl',WY(YPO,1),-39.4,4.95,3.1)): poster(k,F,u,v,wd(k,h),h)
def hook(q):
    GRP[0]='i_hook'+('' if q else '~')
    if q: ball('iron',(0,.012,0),(.056,.022,.062),n=4,m=9); tube('iron',[(0,.02,.02),(0,.05,.10),(0,.10,.19),(0,.165,.235),(0,.195,.275)],[.017,.015,.014,.013,.013],6); ball('iron',(0,.20,.285),(.022,.022,.022),n=3,m=6); tube('iron',[(0,.02,-.02),(0,.085,-.065),(0,.13,-.045),(0,.14,.0)],[.016,.014,.013,.012],6); ball('iron',(0,.14,.01),(.020,.020,.020),n=3,m=6)
    else: box('iron',-.045,.045,.0,.03,-.05,.05,skip='-y'); tube('iron',[(0,.02,.02),(0,.10,.19),(0,.20,.28)],.018,3,cap=False)
def hbd(q): GRP[0]='i_hbd'+('' if q else '~'); box('whf',-.42,.42,.0,.06,-.13,.13,skip='-y')
[f(q) for f in(hook,hbd) for q in(1,0)]; GRP[0]='main'; INST['hook']=[]; INST['hbd']=[]
def hrow(F,us,z=5.86,d=0.): o,U,V,N,h=hand(F); INST['hook']+=[(*F(u,0,d)[:2],z,onw(N)) for u in us]
def hpair(F,u,z=5.83): o,U,V,N,h=hand(F); INST['hbd'].append((*F(u,0,0)[:2],z,onw(N))); hrow(F,(u-.22,u+.22),z,.06)
hrow(WY(YF,-1),[21.45+.71*i for i in range(9)]+[32.9+.71*i for i in range(14)]); hrow(WY(YF,-1),[-21.3-.71*i for i in range(6)]+[-39.4-.71*i for i in range(6)]+[-29.6-.71*i for i in range(6)]); hrow(WY(YM,1),[31.4+.71*i for i in range(7)]); hrow(WY(YN,-1),[25.95+.71*i for i in range(12)]+[-25.95-.71*i for i in range(12)]); hrow(WY(YS,1),[29.0+.71*i for i in range(7)]); hrow(WY(YPO,1),[-34.2-.71*i for i in range(4)])
[hpair(F,u) for F,u in((WY(YW,-1),19.95),(WX(FA[1],1),-96.6),(WX(FA[1],1),-90.4),(WX(XF,1),-82.3),(WX(XF,1),-79.2),(WX(XF,1),-71.8),(WX(XF,1),-66.),(WX(XF,1),-58.6),(WX(FA[0],-1),-97.),(WX(FA[0],-1),-91.),(WX(XG,-1),-84.),(WX(XG,-1),-73.),(WX(XG,-1),-60.),(WX(FB_[1],1),-125.4),(WX(FB_[1],1),-132.6),(WX(FB_[0],-1),-125.4),(WX(FB_[0],-1),-132.6),(WX(XH,1),-137.6),(WX(XH,1),-144.),(WX(XK,-1),-139.),(WX(XK,-1),-150.),(WY(YW,-1),-17.6),(WY(YX,1),18.6),(WY(YX,1),-17.4))]
def switch(F,u,z): slab('frm',F,u-.13,u+.13,z-.17,z+.17,0,.035); o,U,V,N,h=hand(F); c=o+U*u+V*z; tube('brass',[c+N*d for d in(.03,.06,.10,.115)],[.085,.085,.065,.0],12,cap=False); tube('ware',[c+N*.10,c+N*.16-V*.03],[.022,.018],6)
[switch(*a) for a in((WX(FA[1],1),-95.55,4.95),(WX(FA[0],-1),-95.7,4.95),(WX(FB_[1],1),-124.3,4.95),(WX(FB_[0],-1),-124.3,4.95))]
F=WY(YW,-1); tube('whf',[(16.10,YW-.13,z) for z in(0,2,4,6,6.72)],.075,8); [slab('whf',F,15.95,16.25,z-.05,z+.05,0,.05) for z in(1.2,4.9)]; C=[(16.10+.27*math.cos(t)+0,3.1+k*.74+.27*math.sin(t)) for k,T in((-1,np.linspace(pi,2*pi,8)),(1,np.linspace(0,pi,8))) for t in T]; slabp('iron',F,C,.10,.40,.07,k=2); slabp('iron',F,[(16.10+.17*math.cos(t),3.1+k*.62+.17*math.sin(t)) for k,T in((-1,np.linspace(pi,2*pi,7)),(1,np.linspace(0,pi,7))) for t in T],.40,.43,.02,k=1); box('iron',15.70,15.86,YW-.30,YW-.20,3.35,3.50)   # a black iron case on a pipe beside the locker door; the photograph does not show what it held
# ---------------- the chair 'of special design' (The Shipbuilder), from the two photographs of Olympic's room: a bent bow for back and arms, a solid curved crest on it, six flat uprights, a round seat with a stepped edge, four splayed legs, crossed stretchers and a rod to the deck
BP=np.array(crom([(0,-.80),(.30,-.745),(.56,-.585),(.73,-.36),(.80,-.10),(.835,.15),(.862,.34),(.905,.46),(.965,.50)],3)); BS=np.r_[0,np.cumsum(np.linalg.norm(np.diff(BP,axis=0),axis=1))]
def BW(s):   # point and outward direction on the bow, s feet from the middle of the back
    f=lambda a:np.array((np.interp(a,BS,BP[:,0]),np.interp(a,BS,BP[:,1]))); a=abs(s); t=f(min(a+.01,BS[-1]))-f(max(a-.01,0)); t/=np.linalg.norm(t); p=f(a); n=np.array((t[1],-t[0])); g=-1. if s<0 else 1.; return np.array((g*p[0],p[1],0.)),np.array((g*n[0],n[1],0.))
RC_=lambda a,b:[(-a,-b),(a,-b),(a,b),(-a,b)]; TR=lambda a:[(-a,-a*.6),(a,-a*.6),(0,a)]; HX=lambda a,b:[(a*math.cos(t),b*math.sin(t)) for t in np.arange(6)*pi/3]
def chair(q):
    GRP[0]='i_chair'+('' if q else '~'); n=22 if q else 7; A=np.linspace(0,2*pi,n+1); RR=[(0,1.402),(.25,1.405),(.46,1.425),(.60,1.452),(.685,1.458)] if q else [(0,1.42),(.685,1.455)]; e=lambda f:np.array((math.sin(f),-math.cos(f),0.)); up=np.array((0,0,1.))
    FR[0]=up; grid('chr',[[(r*math.cos(a),r*math.sin(a),z) for r,z in RR] for a in A],[[(r*math.cos(a)/4+.31,r*math.sin(a)/2+.4) for r,z in RR] for a in A]); FR[0]=None
    lathe('chr',[(.685,1.458),(.722,1.448),(.738,1.425),(.736,1.400),(.708,1.385),(.702,1.368),(.726,1.350),(.728,1.322),(.705,1.302),(.50,1.30)] if q else [(.685,1.455),(.735,1.42),(.70,1.30)],(0,0,0),n)
    S=np.linspace(-BS[-1],BS[-1],35 if q else 7); PN=[BW(s) for s in S]; zz=lambda s:2.165-.045*np.clip((abs(s)-1.35)/.2,0,1); loft('chr',[p+up*zz(s) for (p,_),s in zip(PN,S)],[k for _,k in PN],OV(.084,.045,8) if q else RC_(.075,.036),caps=True,tw=None)
    zt=lambda a:2.62+.008*math.cos(min(a,.45)*3) if a<.45 else 2.20+.42*(1-min((a-.45)/.55,1.))**2.1; G=[];U=[]; S=np.r_[np.linspace(-1.,-.45,8 if q else 3),(np.linspace(-.35,.35,7) if q else []),np.linspace(.45,1.,8 if q else 3)]
    for s in S:
        p,k=BW(s); z=zt(abs(s)); w=.075*(z-2.19)/.43; c=[(-.034,2.185),(-.030+w,z-.02),(-.012+w,z),(.030+w,z+.006),(.070+w,z-.012),(.066+w,z-.045),(.036+w,z-.062),(.036,2.185)] if q else [(-.034,2.185),(-.02+w,z),(.06+w,z-.01),(.036,2.185)]; c=c+c[:1]; G.append([p+k*o+up*max(h,2.18) for o,h in c]); U.append([(s/4+.2,h/2+.3*(j>len(c)/2)) for j,(o,h) in enumerate(c)])
    grid('chr',G,U); f_=[math.radians(a) for a in((-34,-20.4,-6.8,6.8,20.4,34) if q else(-28,0,28))]
    for f in f_: bar('chr',e(f)*.655+up*1.43,e(f)*.79+up*2.15,(math.cos(f),math.sin(f),0),RC_(.044,.017) if q else TR(.05))
    for f in(-55,55): f=math.radians(f); bar('chr',e(f)*.67+up*1.40,e(f)*.80+up*2.15,(math.cos(f),math.sin(f),0),RC_(.080,.024) if q else TR(.07))
    for s in(-1,1):
        P=[(s*x,y,z) for x,y,z in((.712,.02,1.33),(.775,.07,1.52),(.803,.15,1.76),(.826,.24,1.98),(.848,.31,2.14))]; loft('chr',P,(0,1.,0),OV(.092,.030,6),caps=False,tw=[1.1,.95,.85,.95,1.15]) if q else bar('chr',P[0],P[-1],(0,1.,0),TR(.08))
        for L in([(.43,.43,1.31),(.475,.475,.85),(.52,.52,.40),(.565,.565,0)],[(.43,-.43,1.31),(.455,-.465,.85),(.50,-.525,.40),(.60,-.66,0)]):
            P=[(s*x,y,z) for x,y,z in L]; loft('chr',P,(1.,0,0),RC_(.076,.076),caps=False,tw=[1.,.90,.78,.70]) if q else bar('chr',P[0],P[-1],(1.,0,0),TR(.075))
            if q: c=np.array((s*L[2][0],L[2][1]*1.0,.47)); d=np.array((c[0],c[1],0)); d/=np.linalg.norm(d); bar('chr',c,d*.10+up*.47,(-d[1],d[0],0),RC_(.054,.020))
    if q: lathe('chr',[(0,.43),(.095,.43),(.115,.45),(.115,.49),(.095,.512),(.03,.52),(0,.52)],(0,0,0),12); lathe('iron',[(.022,.44),(.022,.045),(.06,.035),(.105,.03),(.11,0)],(0,0,0),8); ball('ware',(0,-.880,2.415),(.056,.013,.036),n=4,m=10)
[chair(q) for q in(1,0)]; GRP[0]='main'
# ---------------- tables. 1.95 ft for each place, tops 2.2 ft wide: both measured in the photograph. The two rows nearest the camera, the pitch of the rows (8.1 ft) and the long table by the fan room are measured, the other places follow them, and the sum is the 473 of The Shipbuilder
TH,SP,TW=2.46,1.95,2.20; TB=[]; T_=lambda n,x,y,d=0,skip=(),kind='':TB.append(dict(n=n,x=x,y=y,d=d,skip=set(skip),k=kind)); XI,XO=25.36,37.75   # middle of the inner rows (four a side) and of the outer rows (six a side)
for y in(-102.5,-94.2,-86.1,-77.85,-69.7,-61.5): T_(4,XI,y)
for y in(-86.1,-77.85,-69.7,-61.5): T_(4,-XI,y)
for s in(1,-1):
    T_(6,s*XO,-92.9); T_(6,s*XO,-85.05 if s>0 else -84.9,skip=[(1,i) for i in((4,5) if s>0 else(0,1))]); T_(6,s*XO,-76.8 if s>0 else -76.45); T_(6,s*XO,-69.5 if s>0 else -69.4); T_(6,s*XO,-61.4 if s>0 else -61.45); T_(7,s*17.6,-98.6,90,kind='tea' if s>0 else ''); T_(10,s*17.6,-122.05,90)
    for y in(-115.4,-123.38,-131.35,-139.33,-147.3): T_(4,s*XI,y)
    for y in(-115.1,-124.8,-133.6,-141.5): T_(6,s*XO,y,skip=[(1,0)] if s<0 and y==-133.6 else [])
    T_(4,s*35.42,-148.8)
T_(7,-28.72,-101.35,90,kind='bare'); T_(4,5.1,-116.62,skip=[(1,i) for i in range(4)])   # the bare table stands where Fig. 118 shows one, beside the ash place; a short one against the back of the stairs, with places on one side
CHR=[]; fwd=lambda a:np.array((-math.sin(math.radians(a)),math.cos(math.radians(a))))
for t in TB:
    for i in range(t['n']):
        o=(i+.5-t['n']/2)*SP
        for k in(-1,1):
            if (k,i) in t['skip']: continue
            CHR.append((t['x']+o,t['y']+k*2.35,0 if k<0 else 180,t['k']) if t['d']==0 else (t['x']+k*2.35,t['y']+o,90*k,t['k']))
print('SEATS',len(CHR),'TABLES',len(TB)); assert len(CHR)==473
OB=[(s*XGI-.19,y-.19,s*XGI+.19,y+.19) for s in(1,-1) for y in YPL[s]+[-118.02-6*k for k in range(6)]]+[(*sorted((s*39.95,s*XS)),a,b) for s in(1,-1) for a,b in CH[s]]+[(*sorted((s*42.4,s*XS)),y-.17,y+.17) for s in(1,-1) for y in WEB[s]]+[(AE[0],XS,AE[1],AE[2])]; OB=[(o[0],o[2],o[1],o[3]) if i<len(INST['pil']) else o for i,o in enumerate(OB)]
bad=[]
for i,(x,y,a,_) in enumerate(CHR):
    f=fwd(a); c=np.array((x,y))-f*.08; hx_,hy=(.80,.80); b=(c[0]-hx_,c[0]+hx_,c[1]-hy,c[1]+hy)
    if not any(p-.01<=b[0]+.05 and b[1]-.05<=q+.01 and r-.01<=b[2]+.05 and b[3]-.05<=e+.01 for p,q,r,e in AR) and not all(any(p<=u<=q and r<=v<=e for p,q,r,e in AR) for u in b[:2] for v in b[2:]): bad.append(('wall',i,x,y))
    bad+=[('thing',i,round(x,1),round(y,1)) for p,q,r,e in OB if b[0]<q-.03 and b[1]>p+.03 and b[2]<e-.03 and b[3]>r+.03]; bad+=[('chair',i,j) for j,(u,v,_,_) in enumerate(CHR[:i]) if abs(u-x)<1.55 and abs(v-y)<1.55]
print('IN THE WAY',bad)
def fall(V,closed,q,z0,seed,D=.36):
    """the hanging part of a cloth along the table edge V (counter-clockwise): short at the sides, a point at each corner"""
    V=np.asarray(V,float); n=len(V); r=.03; ds=.32 if q else 2.4; k=5 if q else 2; P=[];N=[];C=[]; I=list(range(n if closed else n-1)); dr=lambda i:(V[(i+1)%n]-V[i])/np.linalg.norm(V[(i+1)%n]-V[i]); nr=lambda d:np.array((d[1],-d[0]))
    for i in I:
        a,b=V[i],V[(i+1)%n]; d=dr(i); nn=nr(d); ca=closed or i>0; cb=closed or i<n-2
        if ca: pn=nr(dr((i-1)%n)); c=a+d*r-nn*r; C.append(len(P)+k//2); P+=[c+r*(pn*math.cos(t)+nn*math.sin(t)) for t in np.linspace(0,pi/2,k+1)]; N+=[pn*math.cos(t)+nn*math.sin(t) for t in np.linspace(0,pi/2,k+1)]
        else: P.append(a); N.append(nn)
        e=b-(d*r if cb else 0); s0=P[-1]; L=np.linalg.norm(e-s0); m=max(1,round(L/ds)); ts=np.linspace(0,1,m+1)[1:(m if cb else m+1)]
        if q and L>1.2: ts=np.unique(np.r_[ts,[u/L for u in(.12,.26,.42)]*(1 if ca else 0),[1-u/L for u in(.42,.26,.12)]*(1 if cb else 0)])
        P+=[s0+(e-s0)*t for t in ts]; N+=[nn]*len(ts)
    if closed: P.append(P[0]); N.append(N[0])
    P,N=np.array(P),np.array(N); S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; per=S[-1]; g=np.random.default_rng(seed); ph=g.random(4)*6.3; c=np.min([np.minimum(np.abs(S-S[j]),per-np.abs(S-S[j]) if closed else 99) for j in C],0) if C else np.full(len(S),9.); rn=lambda l:max(1,round(per/l))*2*pi/per; w=.5*np.sin(S*rn(2.3)+ph[0])+.35*np.sin(S*rn(1.3)+ph[1]); f=np.exp(-(c/.13)**2); h=np.exp(-((c-.33)/.13)**2); dp=D*(1+.95*np.exp(-(c/.24)**1.6)+.05*w); G=[];U=[]
    for i in range(len(P)): L=[];W=[]; [(L.append((*(P[i]+N[i]*(.020*(1-math.exp(-40*t))+t**1.3*(.085*f[i]-.012*h[i]+.012*w[i]+.012))),z0-dp[i]*t)),W.append((S[i]/4+seed*.17,.775-dp[i]*t/4))) for t in((0,.05,.22,.6,1.) if q else(0,.08,1.))]; G.append(L); U.append(W)
    KEEP.add(CID[0]); KNOWN.add(CID[0]); grid('cloth',G,U,flip=True)
def cloth(x0,x1,q,seed,l=1,r=1,dz=0.):
    h=TW/2; z=TH+dz; rect('cloth',lambda u,v,d:(u,v,z+d),x0,x1,-h,h,0,uv=(x0/4+seed*.17,x1/4+seed*.17,.5-h/4,.5+h/4)); c=[(x0,-h),(x1,-h),(x1,h),(x0,h)]
    if l and r: fall(c,True,q,z,seed)
    elif l: fall([c[2],c[3],c[0],c[1]],False,q,z,seed)
    else: fall([c[0],c[1],c[2],c[3]],False,q,z,seed)
def table(nm,n,q,bare=0):
    GRP[0]='i_'+nm+('' if q else '~'); L=n*SP-.06; parts=2 if n>8 else 1; w=L/parts; box('top',-L/2+.01,L/2-.01,-TW/2+.01,TW/2-.01,2.33,2.45 if not bare else TH,skip='' if bare else '+z')
    if not bare: [cloth(-L/2+i*w-(.20 if i else 0),-L/2+(i+1)*w+(.20 if i<parts-1 else 0),q,i+n,i==0,i==parts-1,.008*(i%2)) for i in range(parts)]
    [box('top',-L/2+.25,L/2-.25,s*.80-.05,s*.80+.05,2.14,2.33,skip='+z') for s in(-1,1)]; m=max(2,round(L/4.6))
    for x in((np.arange(m)+.5)/m-.5)*L:   # cast iron foot: a column on four clawed legs, from Fig. 118
        lathe('iron',[(.20,2.33),(.19,2.29),(.10,2.24),(.075,2.12),(.070,1.25),(.095,1.20),(.095,1.14),(.078,1.10),(.085,.98),(.115,.90),(.10,.80),(.05,.72),(0,.70)] if q else [(.15,2.33),(.07,2.15),(.08,.90),(0,.72)],(x,0,0),10 if q else 4); box('top',x-.08,x+.08,-.92,.92,2.22,2.33,skip='+z')
        for a in range(4): t=a*pi/2+pi/4; c,s=math.cos(t),math.sin(t); pr=[(.06,.93),(.17,.95),(.285,.84),(.325,.62),(.335,.38),(.375,.18),(.47,.05)]; loft('iron',[(x+c*r,s*r,z) for r,z in(pr if q else pr[1::2]+pr[-1:])],(-s,c,0),OV(.058,.045,6 if q else 3),tw=[1.1,1.25,1.15,.95,.8,.9,1.3]); ball('iron',(x+c*.50,s*.50,.045),(.075,.075,.045),n=3,m=6) if q else None
TY=dict(t4=(4,0),t6=(6,0),t7=(7,0),t10=(10,0),t7b=(7,1)); [table(k,n,q,b) for k,(n,b) in TY.items() for q in(1,0)]; GRP[0]='main'
for k in TY: INST[k]=[]
for t in TB: INST[f"t{t['n']}"+('b' if t['k']=='bare' else '')].append((t['x'],t['y'],0,t['d']))
g=np.random.default_rng(5); INST['chair']=[(x,y,0,a+g.uniform(-1.6,1.6)) for x,y,a,_ in CHR]; PLC=[(*(np.array((x,y))+fwd(a)*1.25),TH+.002,a,k) for x,y,a,k in CHR]; INST['cov']=[(*p[:3],p[3]+g.uniform(-1.2,1.2)) for p in PLC if p[4]=='']; INST['tea']=[p[:4] for p in PLC if p[4]=='tea']
# ---------------- what lies on the tables, from the photograph: knife and fork with dark handles, a spoon, a second fork laid across, a tumbler; dishes of fruit, sauce bottles, salt, mustard and white jugs down the middle. No plates and no napkins: the stewards brought the plates
flat=lambda m,x0,x1,y0,y1,z=.008:raw(m,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(0,1,2,3)],[[(0,0)]*4])
def cutlery(q,fx=.335,cross=True):
    if not q: flat('hnd',-fx-.03,-fx+.03,.10,.40); flat('nick',-fx-.035,-fx+.035,.40,.74); flat('hnd',fx-.03,fx+.03,.08,.42); flat('nick',fx-.03,fx+.03,.42,.86); flat('nick',fx+.12,fx+.18,.12,.68); cross and flat('nick',-.21,.21,.745,.795); return
    bar('hnd',(-fx,.10,.016),(-fx,.40,.016),(1,0,0),HX(.027,.013),caps=True); bar('nick',(-fx,.40,.014),(-fx,.55,.014),(1,0,0),HX(.013,.007)); box('nick',-fx-.042,-fx+.042,.545,.592,.010,.020); [bar('nick',(-fx+x,.59,.015),(-fx+x*.92,.745,.022),(1,0,0),TR(.0085)) for x in(-.035,-.0117,.0117,.035)]
    bar('hnd',(fx,.08,.016),(fx,.42,.016),(1,0,0),HX(.028,.013),caps=True); bar('nick',(fx,.42,.013),(fx,.80,.013),(1,0,0),RC_(.031,.004),caps=True); bar('nick',(fx-.004,.80,.013),(fx+.008,.865,.013),(1,0,0),RC_(.020,.004),caps=True)
    x=fx+.15; bar('nick',(x,.12,.014),(x,.50,.014),(1,0,0),RC_(.017,.005),caps=True); ball('nick',(x,.60,.024),(.058,.105,.018),n=4,m=9)
    if cross: bar('nick',(.21,.77,.013),(-.055,.77,.013),(0,1,0),RC_(.015,.005),caps=True); box('nick',-.09,-.05,.733,.807,.009,.018); [bar('nick',(-.09,.77+d,.014),(-.215,.77+d*.95,.020),(0,1,0),TR(.0085)) for d in(-.028,0,.028)]
def glass_(q,x,y): lathe('pane',[(0,.016),(.085,.014),(.096,.0),(.101,.03),(.112,.20),(.123,.368),(.115,.368),(.104,.20),(.092,.05),(0,.045)] if q else [(.095,0),(.122,.368)],(x,y,0),20 if q else 5,mod=(lambda a,k:1-.035*(1-abs(math.cos(5*a)))*(2<k<5)) if q else None)
def cover(q): GRP[0]='i_cov'+('' if q else '~'); cutlery(q); glass_(q,.74,.45)
def decal(c,n,w,h,up=(0,0,1.)):   # the red flag, a hair in front of the ware
    n=np.asarray(n,float); n/=np.linalg.norm(n); u=np.cross(up,n); u/=np.linalg.norm(u); v=np.cross(n,u); c=np.asarray(c,float)+n*.006; raw('flag',[c-u*w-v*h,c+u*w-v*h,c+u*w+v*h,c-u*w+v*h],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]])
def tea(q):
    """a place laid for tea: plate, knife, fork, spoon, cup and saucer"""
    GRP[0]='i_tea'+('' if q else '~'); n=28 if q else 8; cutlery(q,.365,False); glass_(q,.80,.42)
    lathe('ware',[(0,.022),(.165,.022),(.205,.032),(.285,.060),(.300,.068),(.297,.055),(.20,.016),(.16,0),(0,0)] if q else [(0,.02),(.18,.022),(.30,.066),(.17,0)],(0,.40,0),n); X,Y=.68,.93; lathe('ware',[(0,.020),(.085,.020),(.12,.030),(.195,.052),(.205,.060),(.20,.046),(.10,.010),(.09,0),(0,0)] if q else [(0,.02),(.20,.055),(.09,0)],(X,Y,0),n); lathe('ware',[(0,.030),(.070,.030),(.078,.045),(.115,.085),(.142,.160),(.150,.235),(.143,.236),(.134,.160),(.105,.095),(.05,.062),(0,.060)] if q else [(.07,.03),(.115,.085),(.15,.235),(.11,.10),(0,.06)],(X,Y,0),n)
    if q: tube('ware',crom([(X+.138,Y,.205),(X+.215,Y,.215),(X+.235,Y,.160),(X+.190,Y,.105),(X+.118,Y,.095)],3),.014,6); decal((0,.40,.022),(0,0,1.),.055,.034,(0,1.,0)); decal((X,Y-.1365,.150),(0,-1.,.26),.050,.031)
def fruitd(q):
    """fluted white dish of apples"""
    GRP[0]='i_dish'+('' if q else '~'); n=40 if q else 9; f=(lambda a,k:1+.020*math.cos(20*a)*(0<k<4)) if q else None; lathe('ware',[(0,0),(.255,0),(.285,.03),(.320,.12),(.342,.205),(.330,.212),(.300,.12),(.262,.045),(0,.04)] if q else [(.255,0),(.34,.205),(.26,.05),(0,.04)],(0,0,0),n,mod=f); q and decal((0,-.327,.11),(0,-1.,-.24),.042,.026)
    r=np.random.default_rng(3); A=[(.19*math.cos(i*2*pi/5+.3),.19*math.sin(i*2*pi/5+.3),.165) for i in range(5)]+[(.03,.02,.30),(-.02,0,.13)]
    for i,c in enumerate(A if q else A[:5]):
        R_=.112+r.uniform(-.008,.008); a0=r.uniform(0,6.3); n1,m1=(8,12) if q else (3,4); T=np.linspace(0,pi,n1+1); pf=lambda t:(R_*math.sin(t)*(1+.05*math.sin(t)),-R_*.90*math.cos(t)-(.030*math.exp(-((pi-t)/.35)**2) if q else 0)); tl=np.array((r.uniform(-.4,.4),r.uniform(-.4,.4),1.)); tl/=np.linalg.norm(tl); ux=np.cross((0,1.,0),tl); ux/=np.linalg.norm(ux); uy=np.cross(tl,ux); grid('fruit',[[np.array(c)+ux*pf(t)[0]*math.cos(b+a0)+uy*pf(t)[0]*math.sin(b+a0)+tl*pf(t)[1] for t in T] for b in np.linspace(0,2*pi,m1+1)],[[(.01+.48*j/m1,.02+.96*i_/n1) for i_ in range(n1+1)] for j in range(m1+1)])
        if q: tube('hnd',[np.array(c)+tl*R_*.78,np.array(c)+tl*R_*1.12+ux*.02],.006,4)
def jug(q):
    GRP[0]='i_jug'+('' if q else '~'); md=(lambda a,k:1+(.30*math.exp(-(((a+pi)%(2*pi)-pi)/.38)**2) if 7<=k<=11 else .10*math.exp(-(((a+pi)%(2*pi)-pi)/.40)**2) if k in(6,12) else 0)) if q else None
    lathe('ware',[(0,0),(.150,0),(.160,.02),(.196,.09),(.222,.20),(.214,.32),(.176,.43),(.160,.50),(.164,.555),(.178,.60),(.170,.604),(.152,.55),(.148,.50),(.16,.42),(0,.40)] if q else [(.15,0),(.22,.20),(.16,.50),(.178,.60),(0,.45)],(0,0,0),30 if q else 7,mod=md); tube('ware',crom([(-.160,0,.520),(-.255,0,.560),(-.325,0,.470),(-.305,0,.300),(-.205,0,.170)],4 if q else 1),.027 if q else .024,8 if q else 3)
def bottle(q): GRP[0]='i_bot'+('' if q else '~'); lathe('sauce',[(0,0),(.090,0),(.104,.02),(.106,.05),(.106,.235),(.094,.280),(.055,.325),(.043,.350),(.043,.385),(.054,.392),(.054,.408),(0,.410)] if q else [(.10,0),(.106,.24),(.045,.34),(.05,.41)],(0,0,0),16 if q else 5); lathe('ware',[(.030,.405),(.066,.418),(.078,.436),(.070,.456),(.036,.470),(0,.474)] if q else [(.07,.41),(0,.47)],(0,0,0),12 if q else 4)
def salts(q):
    GRP[0]='i_salt'+('' if q else '~'); lathe('ware',[(0,0),(.075,0),(.086,.018),(.093,.095),(.084,.100),(.076,.060),(0,.060)] if q else [(.08,0),(.092,.10),(0,.06)],(0,0,0),16 if q else 5); q and lathe('salt',[(0,.082),(.04,.078),(.080,.066)],(0,0,0),12)
    x=.24; lathe('ware',[(0,0),(.070,0),(.078,.02),(.078,.135),(.083,.145),(.078,.155),(.05,.185),(.016,.200),(.022,.222),(0,.235)] if q else [(.075,0),(.08,.15),(0,.23)],(x,.05,0),14 if q else 5)
def tpot(q): GRP[0]='i_tpot'+('' if q else '~'); lathe('ware',[(0,0),(.16,0),(.17,.02),(.235,.12),(.255,.24),(.225,.36),(.14,.44),(.135,.46),(.10,.49),(.03,.51),(.022,.53),(.036,.555),(.022,.575),(0,.58)] if q else [(.16,0),(.255,.24),(.13,.45),(0,.57)],(0,0,0),26 if q else 7); q and (tube('ware',crom([(.22,0,.14),(.34,0,.20),(.38,0,.34),(.45,0,.43)],4),np.linspace(.055,.024,13),8),tube('ware',crom([(-.19,0,.40),(-.33,0,.42),(-.375,0,.28),(-.235,0,.13)],4),.025,7),decal((0,-.250,.25),(0,-1.,0),.07,.043))
def loaf(q):
    GRP[0]='i_loaf'+('' if q else '~'); box('top',-.56,.52,-.26,.26,0,.05); H=[(-.15,.05),(.15,.05),(.17,.17),(.20,.24),(.17,.32),(.08,.37),(-.08,.37),(-.17,.32),(-.20,.24),(-.17,.17)]; o=lambda k:[(b*k,z) for b,z in H]
    raw('fruit',[(x,b,z) for x in(-.10,.42) for b,z in H],[(i,10+i,10+(i+1)%10,(i+1)%10)[::-1] for i in range(10)],[[(.55+.4*((i+a)%10)/10,.1+.8*b) for a,b in((0,0),(0,1),(1,1),(1,0))][::-1] for i in range(10)]); raw('fruit',[(.42,b,z) for b,z in H],[tuple(range(10))],[[(.75+b,z*2) for b,z in H]]); raw('crumb',[(-.10,b,z) for b,z in H],[tuple(range(10))[::-1]],[[(0,0)]*10])
    if q:
        for i in range(3): x=-.30-.075*i; P=[np.array((x-(z-.05)*.85,b*.98,.05+(z-.05)*.55)) for b,z in H]; d=np.array((.045*.55,0,.045*.85)); raw('crumb',[p+d for p in P],[tuple(range(10))],[[(0,0)]*10]); raw('fruit',P+[p+d for p in P],[(j,(j+1)%10,10+(j+1)%10,10+j) for j in range(10)],[[(.6,.1),(.7,.1),(.7,.2),(.6,.2)]]*10)
mat('crumb',(.70,.58,.38),.85,web=dict(k='cloth',cut=9.))
def menuc(q): GRP[0]='i_mlie'+('' if q else '~'); raw('menu',[(-.215,-.336,.008),(.215,-.336,.008),(.215,.336,.010),(-.215,.336,.010)],[(0,1,2,3)],[[(0,0),(1,0),(1,1),(0,1)]])
def menus(q): GRP[0]='i_mst'+('' if q else '~'); F=lambda u,v,s:(u,.10+v*.34+s*.004,.004+v*.94-s*.0015); FR[0]=np.array((0,-1.,.35)); quad('menu',[F(-.215,0,-1),F(.215,0,-1),F(.215,.672,-1),F(-.215,.672,-1)],[(0,0),(1,0),(1,1),(0,1)]); FR[0]=np.array((0,1.,-.35)); quad('salt',[F(.215,0,1),F(-.215,0,1),F(-.215,.672,1),F(.215,.672,1)],[(0,0)]*4); FR[0]=None
[f(q) for f in(cover,tea,fruitd,jug,bottle,salts,tpot,loaf,menuc,menus) for q in(1,0)]; GRP[0]='main'
for k in('dish','jug','bot','salt','tpot','loaf','mlie','mst'): INST[k]=[]
for j,t in enumerate(TB):
    if t['k']=='bare': continue
    n=t['n']; m=max(1,n//2); L=n*SP; ax=math.radians(t['d']); pl=lambda k,u,v,a,z=0.:INST[k].append((t['x']+u*math.cos(ax)-v*math.sin(ax),t['y']+u*math.sin(ax)+v*math.cos(ax),TH+.002+z,a+t['d']))
    if t['k']=='tea':
        for i,u in enumerate((-3.9,0.,3.9)): pl('loaf',u,0,8*(i-1)); pl('tpot',u+1.95,0.,(25,-160,30)[i]) if u<3.8 else None
        pl('jug',-5.85,0,150); pl('jug',5.85,0,20); pl('mst',1.95,-.52,0); [pl('salt',u,0.,0) for u in(-1.95-.95,1.95+.95)]; continue
    for i in range(m):
        c=(i-(m-1)/2)*L/m; pl('dish',c-.62,.02*(-1)**i,j*47+i*70); pl('bot',c+.22,.12,0); pl('salt',c+.62,-.10,(j*31)%40-20)
        if (i+j)%2==0: pl('jug',c+1.32,.03,(j*67+i*140)%360)
        elif (j+i)%5==1: pl('mlie',c+1.36,.0,(0 if t['d']==0 else 90)+(8 if j%2 else -7))
[INST.pop(k) for k in list(INST) if not INST[k]]; print('PLACED',{k:len(v) for k,v in INST.items()})
# ---------------- walking into things; the floor this space takes from the deck
for nm,b in dict(chair=[(-.84,.84,-.86,.62,0,2.65)],pil=[(-.22,.22,-.22,.22,0,7.4)],**{k:[(-(n*SP-.06)/2,(n*SP-.06)/2,-TW/2,TW/2,0,2.46)] for k,(n,_) in TY.items()}).items(): solid(nm,b)
claim('F',[(-45.32,-55.0),(-45.32,-99.80),(-32.18,-99.80),(-32.18,-109.30),(-10.02,-109.30),(-10.02,-106.18),(10.02,-106.18),(10.02,-109.30),(45.6,-109.30),(45.6,-55.0),(20.80,-55.0),(20.80,-88.12),(11.95,-88.12),(11.95,-100.30),(-11.26,-100.30),(-11.26,-88.12),(-20.35,-88.12),(-20.35,-55.0)],[(-45.6,-109.55),(-45.6,-154.70),(-33.62,-154.70),(-33.62,-157.8),(-20.30,-157.8),(-20.30,-135.60),(-11.13,-135.60),(-11.13,-123.60),(12.40,-123.60),(12.40,-135.60),(21.06,-135.60),(21.06,-152.45),(45.9,-152.45),(45.9,-109.55),(10.02,-109.55),(10.02,-115.02),(-10.02,-115.02),(-10.02,-109.55)])
OT=[(t['x']-(t['n']*SP/2+.3 if t['d']==0 else 3.3),t['x']+(t['n']*SP/2+.3 if t['d']==0 else 3.3),t['y']-(3.3 if t['d']==0 else t['n']*SP/2+.3),t['y']+(3.3 if t['d']==0 else t['n']*SP/2+.3)) for t in TB]; TT=[(t['x']-(t['n']*SP/2+.3 if t['d']==0 else 1.4),t['x']+(t['n']*SP/2+.3 if t['d']==0 else 1.4),t['y']-(1.4 if t['d']==0 else t['n']*SP/2+.3),t['y']+(1.4 if t['d']==0 else t['n']*SP/2+.3)) for t in TB]; ins=lambda x,y,L:any(a<x<b and c<y<e for a,b,c,e in L); TK=[(FA[1],XF+2.6,YW-2.6,YW),(XF,XF+2.6,YW,YF),(FB_[1],XH+2.6,YX,YX+2.6),(XH,XH+2.6,YS,YX)]; r=np.random.default_rng(4); EY=[]
for _ in range(9000):
    x,y=r.uniform(-45,45),r.uniform(-157,-55.5); z=(1.0,3.7,5.3,7.1)[int(r.integers(4))]
    if not inr(x,y,.45) or ins(x,y,OB) or any(a-.3<x<b+.3 and c-.3<y<e+.3 for a,b,c,e in OB) or (z<1.5 and ins(x,y,OT)) or (z>6.4 and ins(x,y,TK)) or min((abs(x-a)+abs(y-b)+(0 if c==z else 9) for a,b,c in EY),default=9)<4.2: continue
    EY.append((x,y,z))
    if len(EY)>=420: break
print('EYES',len(EY))
C0=(22.536,-112.18,5.165); VIEWS=dict(ph=(C0,(C0[0]+.36,C0[1]+10,C0[2]),91.0),fwd=((30.9,-106.9,5.4),(24,-60,3.6),72),port=((-12.7,-107.9,4.4),(-31,-86,4.2),66),aft=((-30.6,-112.,5.4),(-26,-150,3.4),74),chair=((30.6,-81.9,4.3),(26.2,-85.4,2.1),52),lay=((23.6,-98.2,4.6),(24.8,-102.3,2.3),58),tea=((14.0,-96.2,4.6),(17.9,-98.4,2.4),60),side=((36.5,-88.9,5.3),(45,-74,4.4),70),door=((26.4,-117.6,5.4),(22.5,-109.8,3.6),66),stair=((9.,-121.2,5.4),(-6,-114,3.6),76),stairf=((-3.5,-101.4,5.4),(6,-107,4.),84),post=((16.2,-94.4,5.2),(17.4,-88.4,4.6),62),pan=((24.,-134.9,5.3),(27.,-152.,4.4),70),head=((26.6,-84.6,5.3),(30.5,-79.5,7.3),66),ash=((-24.2,-107.6,5.3),(-31,-97,3.),70),lamp=((26.6,-93.6,5.6),(28.2,-91.1,7.25),36))
settle(EY)
if os.environ.get('FAR'):   # look at the light versions from close by
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('dining3',EY,VIEWS,[(30.8,-81.4,5.2),(-24.6,-97.2,5.2),(30.8,-128.,5.2),(-30.8,-135.6,5.2)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-4.5),fog=['#c3d3e0',.00052]))
