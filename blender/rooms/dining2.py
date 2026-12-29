"""Second class dining saloon on the saloon deck (D), just abaft the galley: 71 ft long, the full breadth of the ship, 394 seats. Ship feet: x to starboard, y to the bow, z up from the deck.
Measured from Bedford Lemere's photograph of Olympic's room, 1911 (NMM G10775; camera solved: eye 36.96,-332.48,5.08, 28 corners of floor tiles within 1.1 px on average), from Fig. 114 of The Shipbuilder, June 1911 (window panelling) and from the artist's view looking forward. What each thing rests on: research/making/dining2.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *
from mathutils.geometry import delaunay_2d_cdt
SRC=open('rooms/library2.py').read(); exec(SRC[SRC.index('# --- shared ---'):SRC.index('# --- end shared ---')])   # mouldings, panels, bent sections and settle() are the ones of the other second class rooms
import geo as GEO,kit as KIT; from mathutils.kdtree import KDTree
# Which way a face looks is known for everything that is drawn on a wall, a floor or a box; only the rest is left to the vote of the eyes (settle, orient_piece), which got panels above eye height and table cloths wrong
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
pi=math.pi; HC=9.8; AV=json.load(open('tex/ds_avg.json')); RC=json.load(open('tex/ds_carve.json')); CH_=np.load('tex/ds_carve_h.npy').astype('f4'); SH=np.load('tex/ds_chair_h.npy').astype('f4'); lin=lambda k:tuple((c/255)**2.2 for c in AV[k])   # average colour of a picture, as light
W_=lambda spp=1500,**k:dict(k='varnish',spp=spp,**k)   # spp: samples for the light of each corner. Few rays that find a very bright spot of oak near a lamp or a window tint single corners red, and one corner tints two feet of a long moulding. Corners are few, so this costs little
OT=dict(tex='ds_oak.jpg',nrm='ds_oak_n.png',bakecol=lin('oak')); mat('oakw',rough=.40,ns=.5,lm=True,web=W_(spp=3000),**OT); mat('oak',rough=.36,ns=.5,web=W_(cut=3.7,spp=3000),**OT); mat('oakf',rough=.36,ns=.5,web=W_(cut=9.,sharp=46,spp=3000),**OT)
mat('carv',tex='ds_carve.jpg',nrm='ds_carve_n.png',rough=.38,ns=1.,bakecol=lin('carve'),web=W_(cut=2.6,sharp=64,spp=3000)); mat('skirt',(.052,.029,.018),.42,web=W_(cut=3.)); mat('mah',tex='ds_mahog.jpg',rough=.27,bakecol=lin('mahog'),web=W_(cut=9.,sharp=48)); mat('chr',tex='ds_chair.jpg',nrm='ds_chair_n.png',rough=.29,ns=.9,bakecol=lin('chair'),web=W_(cut=9.,sharp=75))
mat('hide',tex='ds_hide.jpg',nrm='ds_hide_n.png',rough=.46,ns=.8,bakecol=lin('hide'),web=dict(k='glaze',cut=9.,sharp=70,spp=1500)); mat('iron',(.052,.040,.030),.42,.55,web=dict(k='iron',cut=9.,sharp=50)); LT=dict(tex='ds_linen.jpg',nrm='ds_linen_n.png',bakecol=lin('linen')); mat('cloth',rough=.74,ns=.5,web=dict(k='linen',cut=1.4,sharp=62,spp=1500),**LT); mat('napk',rough=.74,ns=.4,two=True,web=dict(k='linen',cut=9.,sharp=30,spp=1500),**LT)
mat('ceil',tex='ds_ceil.jpg',nrm='ds_ceil_n.png',rough=.6,ns=.8,lm=True,bakecol=lin('ceil')); mat('plast',(.82,.795,.73),.55,web=dict(k='paint',cut=2.4)); mat('floor',tex='ds_floor.jpg',rough=.36,lm=True,bakecol=lin('floor'),web=W_()); mat('steel',(.70,.70,.665),.5,two=True,web=dict(k='paint',cut=3.)); mat('mirror',(.66,.67,.66),.02,1.,web=dict(k='mirror'))
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('bulb',(1,.86,.66),.25,tex='s_glass.jpg',emit=5.); mat('bronze',(.12,.075,.04),.36,.85); mat('brass',(.70,.50,.23),.27,1.); mat('silver',(.80,.79,.76),.20,1.,web=dict(sharp=60)); mat('cut',tex='tf_cut.png',nrm='tf_cut_n.png',rough=.30,metal=.55,ns=1.,alpha=True,two=True,bakecol=(.80,.79,.76),web=dict(cut=9.))
mat('ware',tex='ds_ware.jpg',nrm='ds_ware_n.png',rough=.42,ns=.7,bakecol=(.32,.15,.03),web=dict(k='glaze',cut=9.,sharp=60)); mat('leaff',tex='ds_ware.jpg',rough=.55,two=True,bakecol=(.05,.10,.02),web=dict(cut=9.)); mat('petal',(.80,.62,.60),.7,web=dict(cut=9.)); mat('petaly',(.86,.66,.16),.7,web=dict(cut=9.)); mat('china',(.86,.85,.82),.12,web=dict(k='glaze',cut=9.)); mat('blue',(.045,.085,.26),.14,web=dict(k='glaze',cut=9.)); mat('ivory',(.80,.77,.66),.22,web=dict(k='glaze')); mat('ebony',(.010,.009,.009),.25,web=W_()); mat('menu',tex='ds_menu.jpg',rough=.7,two=True,web=dict(k='paint',cut=9.)); mat('book',(.045,.012,.014),.5,web=dict(cut=9.))
XH=43.9; XB={1:10.8,-1:10.5}; XC={1:24.8,-1:24.6}; XK={1:32.0,-1:31.8}; YO={1:-396.3,-1:-396.8}; YF,YB,YR,YK,YA=-329.95,-361.9,-361.0,-385.3,-402.1   # ship's side, casing forward (stairs), casing aft (hatch) inboard and outboard, outer after wall; forward wall, after face of the forward casing, its niche, hatch casing, after wall
BAYS=(-335.5,-344.5,-353.5,-371.5,-380.5,-389.5); rng=np.random.default_rng(12); GL=lambda u,v,d:(u,d,v)
# ---------------- carving
uvr=lambda n,fl=False:(RC[n][1],RC[n][0],*RC[n][2:4]) if fl else tuple(RC[n][:4])
def hmap(n,fl=False): a,b,c,e=RC[n][:4]; h=CH_[int(round((1-e)*1024)):int(round((1-c)*1024)),int(round(a*1024)):int(round(b*1024))]; return h[:,::-1] if fl else h
def car(n,F,u0,u1,v0,v1,d,q=1,step=.040,k=1.5,fl=False):
    """one carved motif: real relief near by, its picture far away"""
    if q: h=hmap(n,fl); relief('carv',F,(u0,u1,v0,v1),h,k,uvr(n,fl),max(2.,step*1.12*h.shape[1]/(u1-u0)),base=d)
    else: rect('carv',F,u0,u1,v0,v1,d,uv=uvr(n,fl))
strip=lambda n,F,a,b,v0,v1,d,rep=5.,o=0.:rect('carv',F,a,b,v0,v1,d,uv=(a/rep+o,b/rep+o,*RC[n][2:4]))
# ---------------- walls. heights from Fig. 114 and the photograph
SKP=[(0,0),(.09,0),(.09,.50),(.075,.58),(.045,.66),(.04,.70),(0,.70)]; RLP=[(0,2.50),(.05,2.50),(.065,2.56),(.11,2.60),(.135,2.66),(.135,2.71),(.10,2.75),(.05,2.80),(0,2.80)]; FSP=[(0,7.86),(.025,7.86),(.055,7.90),(.055,7.93),(.02,7.97),(0,7.97)]; ARP=[(0,8.43),(.05,8.43),(.07,8.46),(.05,8.50),(.02,8.51)]; CNP=[(0,9.09),(.05,9.09),(.06,9.15),(.11,9.20),(.12,9.28),(.16,9.36),(.24,9.44),(.255,9.52),(.31,9.58),(.35,9.68),(.36,9.80)]; BO=[(0,0),(0,.04),(.03,.068),(.07,.055),(.095,.018),(.13,.010)]
def lay(a,b,w1=2.5,w2=1.35,st=.42):
    """wide and narrow panels by turns between u=a and b, as the photograph shows them"""
    L=b-a; best=(9,None)
    for n in range(1,14,2):
        for w in(0,1): S=[w1 if (i+w)%2 else w2 for i in range(n)]; k=(L-st*(n+1))/sum(S); best=min(best,(abs(math.log(k))+.01*(1-w) if k>.05 else 9,(k,S)))
    if best[0]>1.2: return []
    k,S=best[1]; o=[]; x=a+st
    for w in S: o.append((x,x+w*k)); x+=w*k+st
    return o
def wall(F,a,b,ea=1,eb=1,holes=(),gaps=(),pan=None,ug=(),dad=True,top=True,pz=(3.04,7.76)):
    """oak wall from u=a to b. holes (a,b,z0,z1); gaps: stretches without skirting, rail and panels; ug: without upper panels only; pan: the upper panels, if they are known"""
    S=[]; x=a; e0=ea
    for g0,g1 in [*sorted(gaps),(b,b)]:
        if g0-x>.03: S.append((x,g0,e0,eb if g0==b else 0))
        x=g1; e0=0
    P=[]
    for x0,x1,p,q in S:
        run('skirt',F,x0,x1,SKP,p,q); run('oak',F,x0,x1,RLP,p,q); n=max(1,round((x1-x0)/3.0)); w=(x1-x0-.30*(n+1))/n
        if dad and w>.35: P+=[(x0+.30+i*(w+.30),x0+.30+i*(w+.30)+w,.92,2.24,0) for i in range(n)]
        if pan is None:
            y=x0
            for g0,g1 in [*[g for g in sorted(ug) if x0<=g[0]<x1],(x1,x1)]:
                P+=[(c,e,*pz,1) for c,e in lay(y,g0)] if g0-y>.9 else []; y=g1
    P+=[(c,e,*pz,1) for c,e in pan or ()]; wallr('oakw',F,a,b,0,HC,holes=[*holes,*[p[:4] for p in P]],turn=True)
    for u0,u1,v0,v1,up in P: rect('oakw',F,u0,u1,v0,v1,0.,off=tuple(rng.random(2)),turn=bool(up)); ring('oak',F,R(u0,u1,v0,v1),BO)
    if top: frieze(F,a,b,ea,eb)
def frieze(F,a,b,ea,eb): run('oak',F,a,b,FSP,ea,eb); run('oak',F,a,b,ARP,ea,eb); strip('arch',F,a,b,8.51,9.09,.02); run('oak',F,a,b,CNP,ea,eb)
def brk(F,a,b,dd,z0):
    """a part of the wall that stands forward by dd, with frieze and cornice carried round it"""
    G=lambda u,v,d:F(u,v,d+dd); L=lambda w,v,d:F(a-d,v,w); Q=lambda w,v,d:F(b+d,v,w); rect('oak',G,a,b,z0,9.1); quad('oak',[F(a,z0,0),F(b,z0,0),F(b,z0,dd),F(a,z0,dd)],[(0,0),(1,0),(1,.2),(0,.2)])
    for f in(L,Q): rect('oak',f,0,dd,z0,9.1); strip('arch',f,0,dd,8.51,9.09,.02); run('oak',f,0,dd,ARP,1,-1); run('oak',f,0,dd,CNP,1,-1)
    strip('arch',G,a,b,8.51,9.09,.02); run('oak',G,a,b,ARP,-1,-1); run('oak',G,a,b,CNP,-1,-1); return G
def colm(m,F,u,d,z0,z1,r,seg=14,rings=()):
    """round column standing before wall F"""
    x,y,_=F(u,0,d); pr=[(r*1.30,z0),(r*1.30,z0+.03),(r*1.12,z0+.055),(r*1.2,z0+.085),(r*1.0,z0+.12)]
    for z in rings: pr+=[(r*.99,z-.05),(r*1.14,z-.03),(r*1.14,z+.03),(r*.99,z+.05)]
    lathe(m,pr+[(r*.93,z1-.20),(r*1.10,z1-.17),(r*1.10,z1-.13),(r*.95,z1-.11),(r*1.05,z1-.07),(r*1.32,z1)],(x,y,0),seg)
def hoop(m,F,c,prof,n=24): grid(m,[[F(c[0]+r*math.cos(a),c[1]+r*math.sin(a),d) for r,d in prof] for a in np.linspace(0,2*pi,n+1)],[[(a/2,i*.05) for i in range(len(prof))] for a in np.linspace(0,2*pi,n+1)])
# ---------------- the double windows between their columns (Fig. 114), 12 of them
def octa(u,v,w,h,c): return [(u-w+c,v-h),(u+w-c,v-h),(u+w,v-h+c),(u+w,v+h-c),(u+w-c,v+h),(u-w+c,v+h),(u-w,v+h-c),(u-w,v-h+c)]
def octwall(m,F,P,u0,u1,v0,v1,d):   # a board with an eight-sided opening
    f=lambda *Q:add(m,[F(*x,d) for x in Q],[tuple(range(len(Q)))],[[(x[1]/4+.1,x[0]/2) for x in Q]]); p=P
    f((p[0][0],v0),(p[1][0],v0),p[1],p[0]); f((p[1][0],v0),(u1,v0),(u1,p[2][1]),p[2],p[1]); f(p[2],(u1,p[2][1]),(u1,p[3][1]),p[3]); f(p[3],(u1,p[3][1]),(u1,v1),(p[4][0],v1),p[4]); f(p[5],p[4],(p[4][0],v1),(p[5][0],v1)); f((u0,p[6][1]),p[6],p[5],(p[5][0],v1),(u0,v1)); f((u0,p[7][1]),p[7],p[6],(u0,p[6][1])); f((u0,v0),(p[0][0],v0),p[0],p[7],(u0,p[7][1]))
LU,LZ,PR=1.40,5.84,.62   # middle of each light, its height, radius of the sidelight behind
def window(q):
    F=GL; m='oakf'; GRP[0]='i_win'+('' if q else '~'); B=3.3
    for s in(-1,1):
        u0,u1=sorted((s*.17,s*2.50)); P=octa(s*LU,LZ,.80,1.0,.31); octwall(m,F,P,u0,u1,4.36,7.28,-.42)
        ring(m,F,P,[(-.03,-.42),(-.03,-.375),(.02,-.35),(.09,-.36),(.13,-.385),(.13,-.47)] if q else [(-.03,-.42),(.02,-.35),(.13,-.385),(.13,-.47)]); poly('pane',F,octa(s*LU,LZ,.68,.88,.27),-.455)
        [slab('brass',F,s*LU-.12,s*LU+.12,z-.035,z+.035,-.37,-.31) for z in(LZ-.94,LZ+.94)]
        for u in(u0,u1): quad(m,[F(u,4.36,-.42),F(u,4.36,0),F(u,7.28,0),F(u,7.28,-.42)],[(0,0),(0,.21),(.73,.21),(.73,0)])
        quad(m,[F(u0,7.28,-.42),F(u1,7.28,-.42),F(u1,7.28,0),F(u0,7.28,0)],[(0,0),(.6,0),(.6,.21),(0,.21)])
        a,b=sorted((s*2.50,s*B)); rect(m,F,a,b,4.35,7.28,0,turn=True); slab(m,F,s*2.88-.34,s*2.88+.34,4.35,4.55,0,.32); slab(m,F,s*2.88-.34,s*2.88+.34,7.10,7.28,0,.32); slab(m,F,s*2.88-.37,s*2.88+.37,7.28,7.43,0,.38)
        [colm(m,F,s*(2.88+x),.165,4.55,7.10,.115,14 if q else 6,(5.02,6.62) if q else ()) for x in(-.165,.165)]
        slab(m,F,s*2.88-.39,s*2.88+.39,7.43,8.05,0,.28); car('shield',F,s*2.88-.39,s*2.88+.39,7.45,8.03,.285,q); a,b=sorted((s*1.36,s*2.49)); slab(m,F,a,b,7.43,8.05,0,.07); car('wleaf',F,a,b,7.46,8.02,.075,q,fl=s<0); a,b=sorted((s*.19,s*1.36)); slab(m,F,a,b,7.43,8.05,0,.19); car('wroll',F,a,b,7.45,8.03,.195,q,fl=s<0); slab(m,F,s*2.88-.43,s*2.88+.43,8.045,8.205,0,.36)
        ring('oak',F,R(*sorted((s*.36,s*2.48)),3.02,3.78),BO if q else BO[:3]+BO[-1:])
    rect(m,F,-.17,.17,4.35,7.28,0,turn=True); rect(m,F,-B,B,7.28,7.43,0.); slab(m,F,-.19,.19,4.35,4.55,0,.30); slab(m,F,-.19,.19,7.10,7.28,0,.30); slab(m,F,-.21,.21,7.28,7.43,0,.38); colm(m,F,0,.15,4.55,7.10,.13,14 if q else 6,(5.02,6.62) if q else ()); slab(m,F,-.19,.19,7.43,8.05,0,.30); car('cons',F,-.16,.16,7.45,8.03,.305,q)
    slab(m,F,-B,B,8.05,8.20,0,.20); run(m,F,-B,B,[(0,8.20),(.26,8.20),(.31,8.24),(.31,8.29),(0,8.31)],0,0); run(m,F,-B,B,[(0,3.95),(.10,3.95),(.14,4.0),(.26,4.05),(.35,4.13),(.39,4.23),(.39,4.31),(.36,4.35),(.30,4.36),(-.42,4.36)] if q else [(0,3.95),(.14,3.98),(.38,4.16),(.38,4.34),(-.42,4.36)],0,0)
    if q: [slab(m,F,x-.026,x+.026,8.075,8.185,.20,.232) for x in np.linspace(-B+.05,B-.05,83)]
    else: strip('dent',F,-B,B,8.05,8.20,.205)
    for x in(-2.88,0,2.88):
        slab(m,F,x-.19,x+.19,3.90,4.33,.08,.36); car('brk',F,x-.20,x+.20,3.88,4.35,.365,q); slab(m,F,x-.16,x+.16,3.79,3.90,0,.16)
        if q:
            r=np.random.default_rng(3); [ball(m,F(x+u+r.uniform(-.01,.01),z,.07-.02*k),(.046,.046,.046),n=3,m=5) for k,(n,z) in enumerate(((3,3.72),(4,3.65),(3,3.575),(4,3.505),(3,3.435),(2,3.37),(1,3.305))) for u in (np.arange(n)-(n-1)/2)*.075]; [ball(m,F(x+s*.13,3.755,.05),(.07,.035,.045),n=3,m=5) for s in(-1,1)]
        else: ball(m,F(x,3.56,.04),(.13,.06,.22),n=3,m=6)
def hull(q):
    """what lies behind each light: the white steel of the ship's side and the round sidelight"""
    F=GL; GRP[0]='i_hull'+('' if q else '~'); n=24 if q else 12
    for s in(-1,1):
        u,(v0,v1)=s*LU,(4.78,6.90); a,b=u-.86,u+.86; [quad('steel',[F(*p,-.46),F(*k,-.46),F(*k,-1.70),F(*p,-1.70)],[(0,0)]*4) for p,k in(((a,v0),(b,v0)),((b,v0),(b,v1)),((b,v1),(a,v1)),((a,v1),(a,v0)))]
        A=sorted([*np.linspace(-pi,pi,n+1),*[math.atan2(z-LZ,x-u) for x in(a,b) for z in(v0,v1)]]); C=[(u+PR*math.cos(t),LZ+PR*math.sin(t)) for t in A]; E=[]
        for t in A: c,k=math.cos(t),math.sin(t); r=min((((b if c>0 else a)-u)/c) if abs(c)>1e-6 else 9,(((v1 if k>0 else v0)-LZ)/k) if abs(k)>1e-6 else 9); E.append((u+r*c,LZ+r*k))
        [quad('steel',[F(*C[i],-1.70),F(*E[i],-1.70),F(*E[i+1],-1.70),F(*C[i+1],-1.70)],[(0,0)]*4) for i in range(len(A)-1)]; hoop('bronze',F,(u,LZ),[(PR-.02,-1.76),(PR-.05,-1.66),(PR,-1.61),(PR+.09,-1.61),(PR+.13,-1.65),(PR+.13,-1.70)] if q else [(PR-.04,-1.75),(PR-.04,-1.62),(PR+.13,-1.66)],n); poly('pane',F,[(u+(PR-.02)*math.cos(t),LZ+(PR-.02)*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]],-1.68); hoop('steel',F,(u,LZ),[(PR,-1.70),(PR,-1.90)],n)
        if q: [ball('bronze',F(u+(PR+.065)*math.cos(t),LZ+(PR+.065)*math.sin(t),-1.60),(.025,.018,.025),n=3,m=5) for t in np.arange(8)*pi/4+.4]
[(window(q),hull(q)) for q in(1,0)]; GRP[0]='main'; INST['win']=[(s*XH,y,0,90*s) for y in BAYS[1:]+BAYS[:1] for s in(1,-1)]; INST['hull']=INST['win'][:]
# ---------------- pillars of iron cased in oak, 9 ft apart
def pillar(q):
    GRP[0]='i_pil'+('' if q else '~'); S=lambda h:[(-h,-h,0),(h,-h,0),(h,h,0),(-h,h,0)]; m='oakf'; sweep('skirt',S(.58),SKP if q else [(0,0),(.09,0),(.09,.55),(0,.70)],closed=True); sweep(m,S(.58),[(0,.70),(0,2.30)],closed=True); sweep(m,S(.58),[(0,2.30),(.03,2.32),(.05,2.38),(.10,2.44),(.11,2.52),(.11,2.62),(.07,2.68),(-.10,2.71),(-.57,2.71)] if q else [(0,2.30),(.11,2.46),(.11,2.64),(-.57,2.71)],closed=True)
    n=26 if q else 9; lathe(m,[(.55,2.71),(.55,2.76),(.52,2.80),(.47,2.83),(.49,2.88),(.46,2.93),(.405,2.96),(.40,3.1),(.395,6.0),(.375,8.0),(.375,8.04),(.42,8.07),(.42,8.12),(.385,8.15),(.385,8.19),(.46,8.22),(.50,8.28)] if q else [(.55,2.71),(.52,2.80),(.40,2.96),(.375,8.05),(.50,8.28)],(0,0,0),n)
    sweep(m,S(.55),[(-.32,8.27),(0,8.27),(.02,8.33),(.08,8.40),(.14,8.46),(.15,8.55),(.15,8.62),(.08,8.66),(-.05,8.66)] if q else [(-.32,8.27),(.15,8.48),(.15,8.62),(-.05,8.66)],closed=True)
    for k in range(4):
        c,s=math.cos(k*pi/2),math.sin(k*pi/2); T=lambda u,o,v:(u*c-o*s,u*s+o*c,v); hw=lambda t:.50+.13*t+.045*math.sin(pi*t); FB=lambda u,v,d:(lambda t:T(u*2*hw(t),hw(t)+d,v))((v-8.66)/.54); FP=lambda u,v,d:T(u,.58+d,v)
        car('blk',FB,-.5,.5,8.66,9.20,0.,1,.045 if q else .16,k=1.6)
        if q: ring(m,FP,R(-.38,.38,.90,2.12),[(0,0),(0,.02),(.025,.035),(.055,.03),(.08,0)])
[pillar(q) for q in(1,0)]; GRP[0]='main'
PIL=[(s*24.9,y) for y in(-344.5,-335.5,-353.5,-362.5,-371.5,-380.5) for s in(1,-1)]+[(s*9.8,y) for y in(-371.5,-380.5,-389.5) for s in(1,-1)]+[(s*9.8,-362.62) for s in(1,-1)]; INST['pil']=[(x,y,0,0) for x,y in PIL]
def beam(x,y0,y1):
    pr=[(.75,9.8),(.75,9.56),(.775,9.54),(.775,9.46),(.75,9.44),(.75,9.26),(.70,9.20)]; sweep('oak',[(x,y0,0),(x,y1,0)],[(-d,z) for d,z in pr]+pr[::-1],caps=False); [sweep('plast',[(x,y0,0),(x,y1,0)],[(k*d,z) for d,z in((.93,9.795),(.915,9.76),(.85,9.695),(.775,9.655),(.75,9.63))],caps=False) for k in(-1,1)]
for s in(1,-1): beam(s*24.9,YF,YA); beam(s*9.8,YB,YA)   # the outer ones run on along the hatch casing
# ---------------- floor and ceiling
T4=4*math.sqrt(2); fl=lambda x0,x1,y0,y1:rect('floor',lambda u,v,d:(u,v,d),x0,x1,y0,y1,0.,uv=((x0-33.043)/T4,(x1-33.043)/T4,(y0+339.97)/T4,(y1+339.97)/T4))   # the corner of a tile at 33.75,-339.97 and the pattern on both sides of it are read off the photograph
AR=[(XB[1],XH,YK,YF),(-XH,-XB[-1],YK,YF),(-XB[-1],XB[1],YK,YB),(-3.4,3.4,YB,YR),(-XC[-1],XC[1],YA,YK),(XK[1],XH,YO[1],YK),(-XH,-XK[-1],YO[-1],YK)]; [fl(*a) for a in AR]
def ce(x0,x1,y0,y1):   # plaster strapwork, whole squares between the beams
    CX=[(24.9,XH,25.82,1.612),(9.8,24.9,11.15,1.606),(-9.8,9.8,-8.9,1.618),(-24.9,-9.8,-11.15,-1.606),(-XH,-24.9,-25.82,-1.612)]
    for a,b,o,p in CX:
        u,v=max(a,x0),min(b,x1)
        if v-u>.02: rect('ceil',lambda q,w,d:(q,w,HC-d),u,v,y0,y1,0.,uv=((u-o)/2/p,(v-o)/2/p,(y0+330.31)/3.16,(y1+330.31)/3.16))
[ce(*a) for a in AR if a[3]!=YR]; lathe('bronze',[(0,.012),(.08,.012),(.095,.004),(.145,.004),(.16,.014),(.255,.014),(.27,.004),(.30,.002)],(33.57,-343.36,0),18)   # a round metal plate in the floor, half under the cloth: it is there in the photograph
# ---------------- walls round the room
DV={1:(13.4,21.7),-1:(-12.7,-23.6)}; DH=6.62
for s in(1,-1):
    a,b=(XB[1],XH) if s>0 else (-XH,-XB[-1]); D=[(c-1.225,c+1.225) for c in DV[s]]; wall(WY(YF,-1),a,b,holes=[(*d,0,DH) for d in D],gaps=[(d[0]-.40,d[1]+.40) for d in D])
    wall(WX(s*XH,-s),-363.3,YF,holes=[(c-3.3,c+3.3,3.95,7.43) for c in BAYS[:3]],ug=[(c-3.3,c+3.3) for c in BAYS[:3]]); wall(WX(s*XH,-s),YO[s],-365.0,holes=[(c-3.3,c+3.3,3.95,7.43) for c in BAYS[3:]],ug=[(c-3.3,c+3.3) for c in BAYS[3:]])
    # the web frame that stands out from the ship's side, cased like a short wall, with a shelf before it
    f=lambda a,b:(a,b) if s>0 else (-b,-a); E=lambda p,q:(p,q) if s>0 else (q,p); a,b=f(39.9,XH); wall(WY(-363.3,1),a,b,*E(-1,1),pan=[f(40.45,43.45)],dad=False); wall(WY(-365.0,-1),a,b,*E(-1,1),pan=[f(40.45,43.45)]); wall(WX(s*39.9,-s),-365.0,-363.3,-1,-1,pan=[(-364.62,-363.68)],pz=(3.04,7.76))
    G=WY(-363.3,1); a,b=f(40.05,XH); rect('oak',G,a,b,.70,2.88,.96); [rect('oak',WX(x,-s if x*s<42 else s),-363.3,-362.34,0,2.88) for x in(s*40.05,)]; slab('skirt',G,a,b,0,.70,0,.99); [ring('oak',lambda u,v,d:G(u,v,d+.96),R(*f(40.05+.20+1.82*i,40.05+.20+1.82*i+1.62),.92,2.66),BO) for i in(0,1)]; run('oak',G,a,b,[(0,2.88),(1.0,2.88),(1.05,2.91),(1.07,2.96),(1.05,3.0),(0,3.01)],*E(0,1))
    # hatch casing
    a,b=f(XC[s],XK[s]); wall(WY(YK,1),a,b,-1,-1); wall(WX(s*XC[s],-s),YA,YK,1,-1); wall(WX(s*XK[s],s),YO[s],YK,1,-1)
    P=[(32.32,33.38),(33.81,36.15),(36.64,38.09),(38.57,41.25),(41.70,43.48)]; wall(WY(YO[s],1),*f(XK[s],XH),pan=[f(*p) for p in P])
# ---------------- doorways
AP=[(-.40,0),(-.40,.07),(-.36,.10),(-.30,.085),(-.24,.06),(-.12,.06),(-.07,.10),(-.02,.10),(0,.06),(0,-.085),(.07,-.09),(.07,-.142),(0,-.145)]
def cased(F,a,b,h,back=-.42):
    ring('oak',F,[(a,-.02),(b,-.02),(b,h),(a,h)],AP); jamb('oak',F,a,b,0,h,-.10,back); quad('skirt',[F(a,.006,0),F(b,.006,0),F(b,.006,back),F(a,.006,back)],[(0,0),(1,0),(1,.2),(0,.2)])
def leafd(nm,W,H,z0,z1,cols=3,rows=3):
    """a door leaf, hinge on the z axis: panes above, one fielded panel below, brass plates"""
    GRP[0]='i_'+nm; t=.075; m='oakf'; st=.34; a,b=st,W-st; zl=2.32
    for r in((0,a,0,H),(b,W,0,H),(a,b,z1,H),(a,b,zl,z0),(a,b,0,.72)): box(m,r[0],r[1],-t,t,r[2],r[3])
    for F in(WY(t,1),WY(-t,-1)):
        ring(m,F,R(a,b,z0,z1),[(0,0),(.02,.02),(.05,.018),(.065,-.02),(.065,-.06)]); panel(m,F,a,b,.72,zl,d=0,prof=[(0,0),(.02,.025),(.06,.02),(.085,-.03)],field=.16,rise=.03)
        slab('brass',F,W-.27,W-.09,3.0,4.05,0,.012); ring('brass',F,R(W-.27,W-.09,3.0,4.05),[(0,.012),(.012,.02),(.03,.014)]); slab('brass',F,W-.26,W-.10,2.40,2.84,0,.012); c=F(W-.18,2.62,0); s=1 if F(0,0,1)[1]>c[1] else -1; tube('brass',[(c[0],c[1]+s*x,c[2]) for x in(.01,.09,.10,.13,.19,.225,.235)],[.045,.03,.05,.085,.09,.06,.0],12,cap=False); slab('brass',F,.05,W-.05,.03,.55,0,.008)
    [box(m,a+(b-a)*k/cols-.026,a+(b-a)*k/cols+.026,-.05,.05,z0,z1) for k in range(1,cols)]; [box(m,a,b,-.05,.05,z0+(z1-z0)*k/rows-.026,z0+(z1-z0)*k/rows+.026) for k in range(1,rows)]; rect('pane',WY(0,1),a,b,z0,z1); GRP[0]='main'
LEAF2F=False   # the leaves to the forward staircase are hung by the staircase (stair2f.py, s2da). True hangs mine, should the saloon ever be shown without it
LEAF2F and leafd('dst',2.56,6.56,2.95,6.14)
leafd('dhl',2.345,6.56,2.95,6.14); leafd('dsv',2.41,6.58,4.35,6.0,1,1)
def porch(F,c,w2,h,dd,z0=7.3):
    """doorway between pairs of columns under a carved frieze: a lozenge between leaves, divided by brackets"""
    a,b=c-w2-1.20,c+w2+1.20; G=brk(F,a,b,dd,z0); cased(F,c-w2,c+w2,h); rect('oak',F,c-w2,c+w2,h+.38,z0,.02)
    for s in(-1,1):
        p,q=sorted((c+s*(w2+.10),c+s*(w2+1.14))); slab('skirt',F,p-.02,q+.02,0,.70,0,dd+.02); slab('oakf',F,p,q,.70,2.50,0,dd-.02); slab('oakf',F,p-.04,q+.04,2.50,2.74,0,dd+.03); slab('oakf',F,p+.03,q-.03,2.74,2.88,0,dd-.05); ring('oakf',lambda u,v,d:F(u,v,d+dd-.02),R(p+.14,q-.14,.90,2.32),BO); slab('oakf',F,p,q,7.10,7.30,0,dd-.02); [colm('oakf',F,c+s*(w2+x),dd*.52,2.88,7.10,.175,18,(4.0,)) for x in(.36,.88)]
    w=b-a; k=(w-4*.27)/(1.12*2+1.72); x=a
    for i,(n,l) in enumerate((('brk',.27),('lozn',1.12*k),('brk',.27),('lozw',1.72*k),('brk',.27),('lozn',1.12*k),('brk',.27))):
        if n=='brk': slab('oakf',G,x,x+l,7.33,7.88,0,.09)
        car(n,G,x+(.02 if n=='brk' else .05),x+l-(.02 if n=='brk' else .05),7.36,7.86,.095 if n=='brk' else .006,1,.05); x+=l
    BD=[(0,7.90),(.05,7.90),(.09,7.95),(.09,8.02),(.14,8.07),(.14,8.13),(.05,8.17),(0,8.18)]; run('oak',G,a,b,BD,-1,-1); [run('oak',f,0,dd,BD,1,-1) for f in(lambda w,v,d:F(a-d,v,w),lambda w,v,d:F(b+d,v,w))]
for s,cy in((1,-353.3),(-1,-353.5)):
    F=WX(s*XB[s],s); mir=(-361.50,-360.36); N=[(-359.95,-357.98),(-357.56,-356.15),(-350.38,-349.05)]; wall(F,YB,YF,-1,1,holes=[(cy-1.3,cy+1.3,0,6.6)],gaps=[(cy-2.5,cy+2.5)],pan=N+lay(-349.05,YF)); porch(F,cy,1.3,6.6,.56); P=arch(-360.93,3.04,.55,4.18,14); poly('mirror',F,P,.03,uvf=lambda u,v:(u,v)); ring('oakf',F,P,[(-.03,0),(-.03,.06),(.02,.085),(.06,.06),(.07,.02)]); slab('oakf',F,-361.0,-360.86,7.66,7.86,0,.12)
    if LEAF2F: swing('dst',s*(XB[s]-.20),cy-1.28,.02,90,2.56,s)
    portal(WX(s*(XB[s]-.30),s),cy-1.3,cy+1.3,6.6,'stair2f'); hoop('ebony',F,(cy+2.70,4.35),[(0,.035),(.045,.03),(.05,0)],10); hoop('brass',F,(cy+2.70,4.35),[(.05,.02),(.075,.02),(.09,0)],14)
CA=-.575; WA=2.375; FA_=WY(YA,1); wall(FA_,-XC[-1],XC[1],holes=[(CA-WA,CA+WA,0,6.6)],gaps=[(-XC[-1],XC[1])],pan=[]); porch(FA_,CA,WA,6.6,.50); swing('dhl',CA-WA+.02,YA-.24,.02,0,2.345,-1); swing('dhl',CA+WA-.02,YA-.24,.02,180,2.345,1); portal(WY(YA-.40,1),CA-WA,CA+WA,6.6,'stair2a')
for s in(1,-1):
    for c in DV[s]: cased(WY(YF,-1),c-1.225,c+1.225,DH); slab('oak',WY(YF,-1),c-1.70,c+1.70,DH+.40,DH+.50,0,.16); swing('dsv',c-1.205,YF+.22,.02,0,2.41,1); portal(WY(YF+.35,-1),c-1.225,c+1.225,DH,'galley')
# ---------------- after face of the forward casing: two landscape mirrors and the piano in a niche between them
FB_=WY(YB,-1); NW,NZ=3.4,7.42; wall(FB_,-XB[-1],XB[1],-1,-1,holes=[(-NW,NW,0,NZ)],gaps=[(-NW,NW)],pan=[])
bead=lambda F,a,b,z0,z1,d=.012:ring('oakf',lambda u,v,q:F(u,v,q+d),R(a,b,z0,z1),[(-.04,-d),(-.04,.028),(-.015,.04),(.012,.028),(.016,0)])   # the small bead round a carved panel
for s in(-1,1):
    c=s*6.28; ring('oakf',FB_,R(c-2.12,c+2.12,4.14,6.76),[(0,0),(0,.05),(.04,.09),(.10,.075),(.14,.045),(.17,.03),(.17,.02)]); rect('mirror',FB_,c-1.95,c+1.95,4.31,6.59,.022); O=crom([(-2.30,6.90),(-1.7,7.02),(-.9,7.28),(0,7.62),(.9,7.28),(1.7,7.02),(2.30,6.90)],4); loft('oakf',[FB_(c+u,z,.07) for u,z in O],FB_(0,0,1)-np.array(FB_(0,0,0)),[(-.07,-.05),(.05,-.05),(.09,0),(.05,.05),(-.07,.05)]); car('tymp',FB_,c-.90,c+.90,6.80,7.19,.012,1,.05); [(car('pil',FB_,*sorted((c+s2*2.28,c+s2*2.60)),3.2,6.70,.012,1,.08),bead(FB_,*sorted((c+s2*2.28,c+s2*2.60)),3.2,6.70)) for s2 in(-1,1)]; [ring('oak',FB_,R(c+q*1.0-.96,c+q*1.0+.96,3.02,3.92),BO) for q in(-1,1)]
FR_=WY(YR,-1); rect('oakw',FR_,-NW,NW,0,NZ,turn=True); [rect('oak',WX(s*NW,-s),YB,YR,0,NZ,turn=True) for s in(-1,1)]; quad('oak',[FR_(-NW,NZ,0),FR_(NW,NZ,0),FR_(NW,NZ,.9),FR_(-NW,NZ,.9)],[(0,0),(1.7,0),(1.7,.4),(0,.4)]); run('skirt',FR_,-NW,NW,SKP,1,1); run('oak',FR_,-NW,NW,RLP,1,1); ring('oakf',FR_,R(-2.75,2.75,4.35,6.35),BO); car('pian',FR_,-1.55,1.55,4.70,6.05,.012,1,.072); bead(FR_,-1.55,1.55,4.70,6.05)
O=[(-NW,6.30)]+[(NW*.985*math.cos(t),6.42+.86*math.sin(t)) for t in np.linspace(pi,0,17)]+[(NW,6.30)]; loft('oakf',[FB_(u,z,-.06) for u,z in O],FB_(0,0,1)-np.array(FB_(0,0,0)),[(-.10,-.06),(.08,-.06),(.12,0),(.08,.06),(-.10,.06)]); T_=O[1:-1]; [quad('oak',[FB_(*T_[i],-.02),FB_(*T_[i+1],-.02),FB_(T_[i+1][0],NZ,-.02),FB_(T_[i][0],NZ,-.02)],[(p[0]/4,p[1]/2) for p in(T_[i],T_[i+1],(T_[i+1][0],NZ),(T_[i][0],NZ))]) for i in range(len(T_)-1)]
def piano():
    """upright piano in carved oak, 'made to a special design'. Its shape is a guess"""
    F=lambda u,v,d:(u,YR-.06-d,v); m='oakf'; W=2.36; box(m,-W,W,YR-1.22,YR-.06,.18,4.12,skip='-y'); slab('skirt',F,-W-.03,W+.03,0,.18,0,1.20); run(m,F,-W,W,[(0,4.12),(1.16,4.12),(1.22,4.15),(1.25,4.20),(1.22,4.25),(0,4.27)],0,0)
    rect(m,F,-W,W,.18,2.28,1.16); rect('oak',F,-W,W,2.75,4.12,1.16); [ring(m,lambda u,v,d:F(u,v,d+1.16),R(a,b,.42,2.05),BO) for a,b in((-2.12,-1.05),(-.90,.90),(1.05,2.12))]; car('pian',lambda u,v,d:F(u,v,d+1.165),-.96,.96,2.98,3.92,0,1,.066); bead(lambda u,v,d:F(u,v,d+1.16),-.96,.96,2.98,3.92,.006); [ring(m,lambda u,v,d:F(u,v,d+1.16),R(a,b,2.92,3.96),BO) for a,b in((-2.16,-1.12),(1.12,2.16))]; [car('rose',lambda u,v,d:F(u,v,d+1.17),x-.50,x+.50,2.94,3.94,0,1,.066) for x in(-1.64,1.64)]
    box(m,-W,W,YR-2.10,YR-1.22,2.22,2.42); [box(m,*sorted((s*W,s*(W-.17))),YR-2.10,YR-1.22,2.42,2.78) for s in(-1,1)]; [lathe(m,[(.13,2.22),(.13,2.12),(.08,2.08),(.115,1.98),(.07,1.88),(.10,1.55),(.115,1.25),(.06,.75),(.09,.68),(.06,.60),(.10,.50),(.10,.34)],(s*(W-.15),YR-1.93,0),14) for s in(-1,1)]; [box(m,*sorted((s*(W-.30),s*W)),YR-2.10,YR-1.20,0,.34) for s in(-1,1)]
    K=W-.20; rect('ivory',lambda u,v,d:(u,v,2.545+d),-K,K,YR-2.04,YR-1.55); quad('ivory',[(-K,YR-2.04,2.47),(K,YR-2.04,2.47),(K,YR-2.04,2.545),(-K,YR-2.04,2.545)],[(0,0)]*4); w=2*K/52; [quad('ebony',[(x-.0035,YR-2.04,2.547),(x+.0035,YR-2.04,2.547),(x+.0035,YR-1.55,2.547),(x-.0035,YR-1.55,2.547)],[(0,0)]*4) for x in -K+w*np.arange(1,52)]; [box('ebony',-K+w*(i+1)-.021,-K+w*(i+1)+.021,YR-1.86,YR-1.55,2.545,2.59,skip='-z,+y') for i in range(51) if (i+5)%7 not in(1,4)]; box(m,-K,K,YR-1.55,YR-1.22,2.42,2.75,skip='+y')
    MD=lambda u,v,d:(u,YR-1.50+.17*v-d,2.765+v); slab(m,MD,-.80,.80,0,.62,-.025,.02); slab(m,MD,-.80,.80,-.005,.03,.02,.085); [quad('menu',[MD(a,.035,.05),MD(b,.035,.03),MD(b,.86,.03),MD(a,.86,.05)],[(c,0),(e,0),(e,1),(c,1)]) for a,b,c,e in((-.60,0,.5,.75),)]; [quad('menu',[MD(a,.035,.03),MD(b,.035,.05),MD(b,.86,.05),MD(a,.86,.03)],[(c,0),(e,0),(e,1),(c,1)]) for a,b,c,e in((0,.60,.75,1.),)]; [box('brass',x-.05,x+.05,YR-1.55,YR-1.22,.20,.24) for x in(-.14,.14)]
    [box('book',1.5+.03*k,2.05+.02*k,YR-.86,YR-.46,4.28+.075*k,4.345+.075*k) for k in range(4)]; box('book',-1.9,-1.35,YR-.9,YR-.5,4.28,4.345)
    y=YR-3.42; box('mah',-1.75,1.75,y-.52,y+.52,1.40,1.56); box('hide',-1.70,1.70,y-.48,y+.48,1.56,1.66); [lathe('mah',[(.09,1.40),(.09,1.28),(.055,1.24),(.08,1.16),(.05,1.08),(.075,.80),(.045,.36),(.07,.30),(.05,.22),(.075,.10),(.06,0)],(a*1.60,y+b*.38,0),12) for a in(-1,1) for b in(-1,1)]; box('mah',-1.6,1.6,y-.04,y+.04,.30,.40)
piano()
# ---------------- after wall: one sideboard from the door to the ship's hatch casing on each side, with carved cupboards on it
def jewel(F,u,z,w=.375,h=.45,k=.17):   # square pointed boss under a small round arch
    p=[F(u-w,z-h,0.),F(u+w,z-h,0.),F(u+w,z+h,0.),F(u-w,z+h,0.),F(u,z,k)]; [add('oakf',[p[i],p[(i+1)%4],p[4]],[(0,1,2)],[[(.1*i+u,.1),(.1*i+.19+u,.1),(.1*i+.1+u,.25)]]) for i in range(4)]; A=arch(u,z-h-.07,w+.07,2*h-.14,8); ring('oakf',F,A,[(-.045,0),(-.045,.03),(-.02,.045),(.01,.03),(.015,0)])
def sideboard(s):
    F=lambda u,v,d:(s*u,YA+d,v); a,b=(3.12 if s>0 else 4.25),XC[s]; D0=1.72; m='oakf'; FR=lambda u,v,d:F(u,v,d+D0); slab('skirt',F,a+.06,b,0,.36,0,D0-.06); rect('oak',FR,a,b,.36,2.95); quad('oak',[F(a,.36,0),F(a,.36,D0),F(a,2.95,D0),F(a,2.95,0)],[(0,0),(0,.8),(.6,.8),(.6,0)]); strip('null',FR,a,b,2.36,2.93,.012)
    n=round((b-a)/2.05); w=(b-a)/n
    for i in range(n):
        x=a+i*w; car('pil',FR,x+.03,x+.27,.44,2.30,.01,0); ring(m,FR,R(x+.33,x+w-.05,.52,2.28),BO); (car('cup',FR,x+.50,x+w-.22,1.36,2.14,.012,1,.075) if i%2 else car('rose',FR,x+w/2+.14-.42,x+w/2+.14+.42,.98,1.82,.012,1,.075))
    run('oak',F,a,b,[(0,2.95),(D0+.05,2.95),(D0+.12,2.98),(D0+.14,3.02),(D0+.12,3.06),(D0+.06,3.08),(0,3.08)],0,0); rect('oak',F,a,b,3.08,7.86,.012,turn=True)
    def cup(u0,u1,cols):
        d=.92; G=lambda u,v,q:F(u,v,q+d); slab('oak',F,u0,u1,3.08,7.20,0,d,turn=True); run(m,F,u0,u1,[(d,7.10),(d+.04,7.10),(d+.07,7.16),(d+.13,7.22),(d+.13,7.29),(d+.17,7.33),(d+.17,7.38),(0,7.40)],0,0); [quad(m,[F(u,7.10,0),F(u,7.10,d+.1),F(u,7.39,d+.17),F(u,7.39,0)],[(0,0)]*4) for u in(u0-.002,u1+.002)]
        [jewel(G,c,z) for c in cols for z in(6.37,5.09,3.81)]; [ring(m,G,R(g[0]-.52,g[-1]+.52,3.16,7.04),[(-.01,0),(-.01,.03),(.02,.045),(.045,.02),(.05,0)]) for g in(cols[k:k+3] for k in range(0,len(cols),3))]; [ball('brass',G(g[-1]+.47,5.05,.03),(.03,.03,.05),n=4,m=8) for g in(cols[k:k+3] for k in range(0,len(cols),3))]
    cup(5.70,9.10,[6.33,7.40,8.47]); cup(17.05,23.75 if s>0 else 23.55,[17.70,18.77,19.84,20.96,22.03,23.10])
    # the looking glass between them, behind a canopy on turned columns
    u0,u1=9.95,16.25; rect('mirror',F,u0+.62,u1-.62,4.10,6.40,.03); ring(m,F,R(u0+.46,u1-.46,3.94,6.56),[(0,.012),(0,.06),(.05,.09),(.11,.06),(.16,.035)]); d=.92; slab('oak',F,u0,u1,6.62,7.20,0,d); G=lambda u,v,q:F(u,v,q+d); car('tymp',G,(u0+u1)/2-1.55,(u0+u1)/2+1.55,6.64,7.16,.008,1,.05); [car('lozn',G,x-.72,x+.72,6.64,7.16,.008,1,.05) for x in(u0+.82,u1-.82)]; [slab(m,G,x-.09,x+.09,6.62,7.18,-.02,.045) for x in(u0+.08,u0+1.57,u1-1.57,u1-.08)]; run(m,F,u0,u1,[(.05,6.60),(d+.02,6.60),(d+.055,6.625),(d+.055,6.655),(d+.03,6.685),(d,6.69)],0,0)
    run(m,F,u0,u1,[(d,7.16),(d+.04,7.16),(d+.07,7.20),(d+.13,7.24),(d+.13,7.30),(d+.17,7.34),(d+.17,7.38),(0,7.40)],0,0); [colm(m,F,x,d-.16,3.08,6.62,.105,14,(4.2,)) for x in(u0+.16,u0+2.18,u1-2.18,u1-.16)]
    [rect('oak',F,p,q,3.3,7.0,.02,turn=True) or ring(m,F,R(p,q,3.3,7.1),[(0,.012),(0,.05),(.04,.07),(.09,.02)]) for p,q in((a+.35,5.45),(23.95,b-.12)) if q-p>.45]
[sideboard(s) for s in(1,-1)]
# ---------------- the revolving chair: back and arms one bent board of mahogany. s runs along it from the middle of the back, z up; outline laid over two chairs of the photograph
ARM=crom([(0,-.80),(.28,-.775),(.50,-.68),(.69,-.50),(.80,-.25),(.845,.02),(.865,.32)],8); RING=.745; SA=np.r_[0,np.cumsum(np.linalg.norm(np.diff(ARM,axis=0),axis=1))]
def P3(s,z):
    s,z=np.broadcast_arrays(np.asarray(s,float),np.asarray(z,float)); a=np.abs(s); sg=np.where(s<0,-1.,1.); th=a/RING*.93; t=np.clip((z-1.50)/.62,0,1); t=t*t*(3-2*t); lean=np.clip((z-2.1)/.8,0,1)*.10*np.clip(1-a/.95,0,1); return np.stack([sg*(RING*np.sin(th)*(1-t)+np.interp(a,SA,ARM[:,0])*t),-RING*np.cos(th)*(1-t)+np.interp(a,SA,ARM[:,1])*t-lean,z],-1)
def N3(s,z): n=np.cross(P3(np.add(s,.012),z)-P3(np.add(s,-.012),z),P3(s,np.add(z,.012))-P3(s,np.add(z,-.012))); n/=np.linalg.norm(n,axis=-1,keepdims=True); p=P3(s,z); g=np.sign(-(n[...,:2]*p[...,:2]).sum(-1)); return n*np.where(g==0,1,g)[...,None]
SHO=[(.455,2.80),(.445,2.70),(.462,2.58),(.53,2.46),(.66,2.375),(.85,2.32),(1.05,2.30),(1.25,2.32),(1.40,2.37),(1.47,2.36)]; LOW=[(1.50,2.28),(1.46,2.20),(1.36,2.165),(1.20,2.15),(1.0,2.14),(.80,2.13),(.65,2.09),(.52,2.01),(.43,1.90),(.415,1.76),(.45,1.63),(.52,1.54)]; SLOT=crom([(.065,2.09),(.095,2.145),(.13,2.08),(.122,1.86),(.10,1.61),(.04,1.61),(.048,1.86)],2,True)
def inpoly(P,Q):
    r=np.zeros(len(Q),bool)
    for (x0,y0),(x1,y1) in zip(P,np.roll(P,-1,0)): r^=((y0>Q[:,1])!=(y1>Q[:,1]))&(Q[:,0]<(x1-x0)*(Q[:,1]-y0)/((y1-y0) or 1e-12)+x0)
    return r
def far_(P,Q):
    o=np.full(len(Q),9.)
    for a,b in zip(P,np.roll(P,-1,0)): d=b-a; t=np.clip(((Q-a)@d)/(d@d+1e-12),0,1); o=np.minimum(o,np.linalg.norm(Q-a-t[:,None]*d,axis=1))
    return o
def sheet(m,out,holes,step,fn,uvf,dens=None):
    """a board cut to an outline with openings, in small triangles, bent and carved by fn(u,v)"""
    out=np.asarray(out,float); lo,hi=out.min(0),out.max(0); G=np.array([(9.,9.)]+[(x+(step/2 if j%2 else 0),y) for j,y in enumerate(np.arange(lo[1]+step/2,hi[1],step*.87)) for x in np.arange(lo[0]+step/2,hi[0],step)]); I_=np.array([True]+[j%3==0 and (i+j//3)%3==0 for j,y in enumerate(np.arange(lo[1]+step/2,hi[1],step*.87)) for i,x in enumerate(np.arange(lo[0]+step/2,hi[0],step))]); ok=inpoly(out,G)&(far_(out,G)>step*.5)&(True if dens is None else I_|dens(G))
    for h in holes: ok&=~inpoly(h,G)&(far_(h,G)>step*.5)
    V=[];E=[]
    for p in(out,*holes): n0=len(V); V+=[tuple(q) for q in p]; E+=[(n0+i,n0+(i+1)%len(p)) for i in range(len(p))]
    vo,_,fo,*_=delaunay_2d_cdt([Vector(v) for v in V+[tuple(g) for g in G[ok]]],E,[],0,1e-6); vo=np.array([tuple(v) for v in vo]); T=np.array([tuple(f) for f in fo]); c=vo[T].mean(1); k=inpoly(out,c)
    for h in holes: k&=~inpoly(h,c)
    U=[uvf(*v) for v in vo]; GEO.add(m,fn(vo[:,0],vo[:,1]),[tuple(int(i) for i in t) for t in T[k]],[[U[i] for i in t] for t in T[k]])
KS=1024/1.55; SHZ=SH.shape[0]/KS
def carved(s,z): return SH[np.clip(((1.50+SHZ-z)*KS).astype(int),0,SH.shape[0]-1),np.clip((np.abs(s)*KS).astype(int),0,1023)]
def boxb(a,r): k=2*r+1; f=lambda b:(lambda c:(c[k:]-c[:-k])/k)(np.cumsum(np.pad(b,((r+1,r),(0,0)),'edge'),0)); return f(f(a.astype('f8')).T).T
DT=np.abs(SH-boxb(SH,16)); DT_=np.quantile(DT[::4,::4],.58); detail=lambda G:DT[np.clip(((1.50+SHZ-G[:,1])*KS).astype(int),0,SH.shape[0]-1),np.clip((np.abs(G[:,0])*KS).astype(int),0,1023)]>DT_
def dome(m,r,z0,h,nr,na,kx=1.5): T=np.linspace(0,1,nr+1)**.8; grid(m,[[(r*t*math.cos(a),r*t*math.sin(a),z0+h*(1-t**3.4)) for t in T] for a in np.linspace(0,2*pi,na+1)],[[(r*t*math.cos(a)/kx+.5,r*t*math.sin(a)/kx+.5) for t in T] for a in np.linspace(0,2*pi,na+1)])
def chair(q):
    GRP[0]='i_chair'+('' if q else '~'); k=3 if q else 1; hf=[(.46,2.86)]+[tuple(p) for p in crom(SHO,k)[::(1 if q else 2)]]+[tuple(p) for p in crom(LOW,k)[::(1 if q else 2)]]; hf=hf+([] if hf[-1][1]<1.545 else [(.52,1.54)]); hf=hf if q else [(.46,2.86),(.445,2.68),(.55,2.45),(.85,2.33),(1.25,2.33),(1.47,2.34),(1.36,2.16),(.95,2.14),(.55,2.03),(.415,1.78),(.52,1.54)]; out=np.array([(0.,1.54)]+hf[::-1]+[(0.,2.865)]+[(-s,z) for s,z in hf]); H=[np.array(SLOT),np.array([(-s,z) for s,z in SLOT])[::-1]] if q else []; t=.036 if q else .012
    uvf=lambda s,z:(abs(s)/1.55,(z-1.50)/SHZ); FR[0]=np.array((0,1.,0)); sheet('chr',out,H,.046 if q else 9.,lambda s,z:P3(s,z)+N3(s,z)*(t+(carved(s,z)*1.05 if q else 0))[...,None] if q else P3(s,z)+N3(s,z)*t,uvf,detail if q else None); FR[0]=np.array((0,-1.,0)); sheet('mah',out,H,.24 if q else 9.,lambda s,z:P3(s,z)-N3(s,z)*t,lambda s,z:(s/2+.3,z/2+.12)); FR[0]=None
    for p in(out,*H) if q else (): c=np.r_[p,p[:1]]; A,B=P3(c[:,0],c[:,1]),N3(c[:,0],c[:,1]); grid('mah',[[a+b*t,a-b*t] for a,b in zip(A,B)],[[(i*.02,0),(i*.02,.04)] for i in range(len(c))])
    for s in(1,-1):   # the thick rounded rail that runs from the top corner down the shoulder and out to the hand, its scroll, and the post under it
        p=crom(SHO,2 if q else 1)[::(1 if q else 3)]; a=s*(p[:,0]-np.interp(p[:,0],[.45,.60,.8],[.035,.02,0])); z=p[:,1]-np.interp(p[:,0],[.45,.60,.8],[0.,.02,.035]); loft('mah',P3(a,z),N3(a,z),OV(.088,.052,8 if q else 3),tw=[.80,.95,1.,1.,1.05,1.12,1.2,1.15],caps=q)
        o=P3(s*1.475,2.3); lathe('mah',[(0,2.425),(.045,2.42),(.080,2.385),(.088,2.32),(.078,2.24),(.055,2.16),(.03,2.12),(0,2.115)],(o[0],o[1],0),8) if q else None
        b=np.array([(1.33,2.20),(1.355,2.05),(1.33,1.88),(1.25,1.70),(1.15,1.54)]); b=crom(b,2) if q else b[::2]; loft('mah',P3(s*b[:,0],b[:,1]),N3(s*b[:,0],b[:,1]),OV(.076,.084,6 if q else 3),tw=[1.2,1.0,.86,.92,1.15],caps=q)
        if q:
            o=P3(s*1.385,2.3)+N3(s*1.385,2.3)*.075; lathe('mah',[(0,2.40),(.03,2.395),(.052,2.36),(.055,2.30),(.045,2.22),(.02,2.16),(0,2.155)],(o[0],o[1],0),7); o,n=P3(s*.455,2.785),N3(s*.455,2.785); loft('mah',[o-n*.06,o+n*.10],(0,0,1.),OV(.056,.056,8),caps=True); ball('mah',o+n*.10,(.026,.026,.026),n=3,m=5); th=np.linspace(0,1.9*2*pi,17); e=np.cross(n,(0,0,1.)); e/=np.linalg.norm(e); tube('mah',[o+n*.104+(e*math.cos(v)+np.array((0,0,1.))*math.sin(v))*(.048-.00225*i) for i,v in enumerate(th)],.0075,3)
    u=np.linspace(-.50,.50,9 if q else 3); zc=2.862+.026*np.cos(pi*u); loft('mah',P3(u,zc),N3(u,zc),[(-.062,-.030),(.066,-.034),(.082,-.012),(.080,.012),(.050,.032),(-.045,.032),(-.066,.010)] if q else [(-.062,-.03),(.08,-.02),(.05,.032),(-.05,.032)])
    if q: o=P3(0,2.915)+N3(0,2.9)*.055; ball('china',o,(.062,.028,.026),n=3,m=10); lathe('mah',[(.30,1.36),(.70,1.36),(.780,1.39),(.788,1.45),(.763,1.482),(.785,1.51),(.755,1.555),(.690,1.56)],(0,0,0),24); a=np.linspace(0,2*pi,25); tube('hide',[(.690*math.cos(v),.690*math.sin(v),1.562) for v in a],.013,3,cap=False)
    else: lathe('mah',[(.780,1.39),(.780,1.52),(.670,1.56)],(0,0,0),8)
    dome('hide',.685,1.558,.095,3 if q else 1,24 if q else 8)
    f=lambda a,k:1-(.15*max(0,math.cos(8*a)) if 4<k<7 else 0)   # bronzed iron: a short fluted column on three lion's feet that begin in a scroll, read off the chair in the middle of the photograph
    lathe('iron',[(.30,1.35),(.17,1.31),(.115,1.27),(.150,1.23),(.118,1.19),(.118,1.18),(.118,.94),(.118,.92),(.160,.885),(.150,.85),(.115,.80),(.105,.58),(.06,.42),(.045,.34),(0,.30)] if q else [(.28,1.33),(.12,1.24),(.12,.60),(.0,.32)],(0,0,0),16 if q else 5,mod=f if q else None)
    for i in range(3):
        a=pi/2+i*2*pi/3; e=np.array((math.cos(a),math.sin(a),0)); n=np.array((-math.sin(a),math.cos(a),0)); p=[(.09,.84),(.175,.80),(.190,.66),(.155,.50),(.185,.36),(.290,.25),(.41,.165),(.53,.085)]; c=p if q else np.array(p)[[1,4,7]]; loft('iron',[e*r+np.array((0,0,z)) for r,z in c],n,OV(.072,.060,6 if q else 3),tw=[.8,1.15,1.0,.88,1.0,1.15,1.35,1.3])
        if q: [ball('iron',e*r+n*o+np.array((0,0,z)),v,n=3,m=m_) for r,o,z,v,m_ in((.215,0,.755,(.068,.068,.072),7),(.595,0,.044,(.046,.046,.044),5),(.575,.066,.040,(.044,.044,.040),5),(.575,-.066,.040,(.044,.044,.040),5))]
[chair(q) for q in(1,0)]; GRP[0]='main'
# ---------------- tables and linen
TH,TW=2.46,3.0
def skirt(V,closed,q,z0,seed,D=1.43):
    """the hanging part of a cloth along the table edge V (counter-clockwise): one deep fold at each corner, shallow ones between"""
    V=np.asarray(V,float); n=len(V); r=.03; ds=.22 if q else 1.6; k=5 if q else 2; P=[];N=[];C=[]; pn=None; I=list(range(n if closed else n-1)); dr=lambda i:(V[(i+1)%n]-V[i])/np.linalg.norm(V[(i+1)%n]-V[i]); nr=lambda d:np.array((d[1],-d[0]))
    for i in I:
        a,b=V[i],V[(i+1)%n]; d=dr(i); nn=nr(d); ca=closed or i>0; cb=closed or i<n-2
        if ca: pn=nr(dr((i-1)%n)); c=a+d*r-nn*r; C.append(len(P)+k//2); P+=[c+r*(pn*math.cos(t)+nn*math.sin(t)) for t in np.linspace(0,pi/2,k+1)]; N+=[pn*math.cos(t)+nn*math.sin(t) for t in np.linspace(0,pi/2,k+1)]
        else: P.append(a); N.append(nn)
        e=b-(d*r if cb else 0); s0=P[-1]; m=max(1,round(np.linalg.norm(e-s0)/ds)); P+=[s0+(e-s0)*t for t in np.linspace(0,1,m+1)[1:(m if cb else m+1)]]; N+=[nn]*(m-1 if cb else m)
    if closed: P.append(P[0]); N.append(N[0])
    P,N=np.array(P),np.array(N); S=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; per=S[-1]; g=np.random.default_rng(seed); ph=g.random(4)*6.3; c=np.min([np.minimum(np.abs(S-S[j]),per-np.abs(S-S[j]) if closed else 99) for j in C],0) if C else np.full(len(S),9.); rn=lambda l:max(1,round(per/l))*2*pi/per; w=.5*np.sin(S*rn(1.3)+ph[0])+.35*np.sin(S*rn(.74)+ph[1])+.3*np.sin(S*rn(2.7)+ph[2]); f=np.exp(-(c/.17)**2); h=np.exp(-((c-.42)/.17)**2); sd=1-np.exp(-(c/.5)**2); dp=D*(1+.34*np.exp(-(c/.26)**2)); G=[];U=[]
    for i in range(len(P)): L=[]; W=[]; [(L.append((*(P[i]+N[i]*(.022*(1-math.exp(-40*t))+t**1.25*(.20*f[i]-.045*h[i]+.055*w[i]*sd[i]+.025))),z0-dp[i]*t)),W.append((S[i]/3+seed*.17,-dp[i]*t/3))) for t in((0,.04,.16,.40,.70,1.) if q else(0,.05,1.))]; G.append(L); U.append(W)
    KEEP.add(CID[0]); KNOWN.add(CID[0]); grid('cloth',G,U,flip=True)
def cloth(x0,x1,q,seed,l=1,r=1,dz=0.):
    h=TW/2; z=TH+dz; n=max(1,round((x1-x0)/1.4)) if q else 1; rect('cloth',lambda u,v,d:(u,v,z+d),x0,x1,-h,h,0,uv=(x0/3+seed*.17,x1/3+seed*.17,0,1)); c=[(x0,-h),(x1,-h),(x1,h),(x0,h)]
    if l and r: skirt(c,True,q,z,seed)
    elif l: skirt([c[2],c[3],c[0],c[1]],False,q,z,seed)
    elif r: skirt([c[0],c[1],c[2],c[3]],False,q,z,seed)
    else: skirt([c[0],c[1]],False,q,z,seed); skirt([c[2],c[3]],False,q,z,seed+1)
def table(nm,L,q,parts=1):
    GRP[0]='i_'+nm+('' if q else '~'); w=L/parts; [cloth(-L/2+i*w-(.20 if i else 0),-L/2+(i+1)*w+(.20 if i<parts-1 else 0),q,i+len(nm),i==0,i==parts-1,.008*(i%2)) for i in range(parts)]; n=max(2,round(L/5))
    for x in((np.arange(n)+.5)/n-.5)*L if L>4 else(0,):
        lathe('iron',[(.16,.30),(.10,.36),(.075,.44),(.075,1.5),(.0,1.5)] if q else [(.10,.30),(.075,1.4)],(x,0,0),10 if q else 4)
        for a in(0,1,2,3) if q else (0,2): t=a*pi/2+pi/4; c,s=math.cos(t),math.sin(t); loft('iron',[(x+c*r*.7,s*r*1.25,z) for r,z in((.08,.40),(.30,.24),(.62,.10),(.80,.04))[::(1 if q else 3)]],(-s,c,0),OV(.05,.035,6 if q else 3))
LL=30.8; PT=1.915; TY=dict(ta=(7.72,1),tb=(7.45,1),tc=(3.75,1),tl=(LL,4)); [table(n,L,q,p) for n,(L,p) in TY.items() for q in(1,0)]; GRP[0]='main'
TAB=dict(ta=[],tb=[],tc=[],tl=[]); CHR=[]; seat=lambda x,y,a:CHR.append((x,y,0,a))
for s in(1,-1):
    for y in(-344.5,-335.5,-353.5,-362.5,-371.5,-380.5): TAB['ta'].append((s*29.74,y,0,0)); [seat(s*x,y+t*2.3,90+90*t) for x in(30.695,32.645,28.745,26.795) for t in(-1,1)]
    for y in BAYS: TAB['tb'].append((s*39.675,y,0,0)); [seat(s*x,y+t*2.3,90+90*t) for x in(38.95,37.0,40.85,42.75) for t in(-1,1)]
    TAB['tc'].append((s*37.8,-362.5,0,0)); [seat(s*x,-362.5+t*2.3,90+90*t) for x in(37.0,38.95) for t in(-1,1)]
LONG=[(s*17.7,y) for y in(-348.8,-382.2) for s in(1,-1)]+[(s*5.7,-382.2) for s in(1,-1)]
for x,y in LONG: TAB['tl'].append((x,y,0,90)); [seat(x+t*2.3,y+(i-7.5)*PT,90*t) for i in range(16) for t in(-1,1)]
[seat(s*5.7,-382.2+LL/2+.80,180) for s in(1,-1)]; print('SEATS',len(CHR)); assert len(CHR)==394
fwd=lambda a:(-math.sin(math.radians(a)),math.cos(math.radians(a))); COV=[(x+fwd(a)[0]*.80,y+fwd(a)[1]*.80,TH,a) for x,y,_,a in CHR]; g=np.random.default_rng(8)   # a few chairs at the ends are left turned, as people leave them: the seat goes round on its column
def turned_(x,y,a):
    if abs(abs(x)-26.795)<.01 and (round(y*10)+(271 if x>0 else -271))%5==0: return a+(38 if x*(a-90)<0 else -38)
    if abs(abs(x)-20.0)<.01 and abs(y+348.8-7.5*PT)<.01 or abs(abs(x)-3.4)<.01 and abs(y+382.2+7.5*PT)<.01: return a+(44 if y>-360 else -44)*(1 if a<0 else -1)
    return a+g.uniform(-2.2,2.2)
INST['chair']=[(x,y,0,turned_(x,y,a)) for x,y,_,a in CHR]; INST.update(TAB); INST['cov']=[(x,y,z,a+g.uniform(-1.5,1.5)) for x,y,z,a in COV]
# ---------------- what lies on the tables
CP=lambda k,u,y,L,a=0.,h=.010:(KEEP.add(CID[0]),quad('cut',[(u+c*math.cos(a)-e*math.sin(a),y+c*math.sin(a)+e*math.cos(a),h+.006*(e>0)) for c,e in((-.125,0),(.125,0),(.125,L),(-.125,L))],[(k/4,0),((k+1)/4,0),((k+1)/4,1),(k/4,1)]))
def cover(q):
    """one place: folded napkin, knives, forks and spoon, fruit spoon and fork across, a tumbler. No plates: the stewards brought them"""
    GRP[0]='i_cov'+('' if q else '~'); y0=.60; A=np.array((0,y0+.03,.50))
    for lay_,k in((0,1.),(1,.93))[:2 if q else 1]:
        for s in(-1,1):
            B=np.array((0,y0-.17*k,.004+.03*lay_)); C=np.array((s*.31*k,y0+.17,.004+.02*lay_)); n=np.cross(B-A,C-A); n/=np.linalg.norm(n); n*=np.sign(n[0]*s); m=5 if q else 1; V=np.linspace(0,1,m+1); FR[0]=n*(1-2*lay_); grid('napk',[[A*(1-v)*1.+(B*(1-u)+C*u)*v+n*((.030 if q else 0)*math.sin(pi*u)*math.sin(pi*v**.8)+(.016*math.exp(-((1-v)/.10)**2) if q else 0)-.018*lay_) for v in V] for u in V],[[(u*.09+.12,v*.16+.1+.3*lay_) for v in V] for u in V]); FR[0]=None
    [CP(k,u,y,L,h=.008+.002*j) for j,(k,u,y,L) in enumerate(((0,-.42,.16,.62),(0,-.55,.20,.56),(1,.42,.12,.70),(1,.54,.16,.64),(2,.67,.18,.60)))]; CP(3,-.24,1.00,.50,-pi/2,.010); CP(0,.24,1.12,.48,pi/2,.012)
    lathe('pane',[(.070,.012),(.080,.03),(.100,.35),(.092,.35),(.072,.05)] if q else [(.078,.01),(.100,.35)],(.46,1.06,0),14 if q else 5)
TL=dict(orange=(.5,.5),grape=(.75,.5),pear=(.5,0),leaf=(.75,0))
def fruit(t,c,r,n=6,m=9,mt='ware'):
    u,v=TL[t]; r=np.broadcast_to(r,(3,)); grid(mt,[[(c[0]+r[0]*math.sin(a)*math.cos(b),c[1]+r[1]*math.sin(a)*math.sin(b),c[2]-r[2]*math.cos(a)) for a in np.linspace(0,pi,n+1)] for b in np.linspace(0,2*pi,m+1)],[[(u+.02+.21*j/m,v+.04+.42*i/n) for i in range(n+1)] for j in range(m+1)])
def leaf2(c,a,L,h,w=.05,k=2):   # a narrow leaf that bends over
    e=np.array((math.cos(a),math.sin(a),0)); n=np.array((-math.sin(a),math.cos(a),0)); T=np.linspace(0,1,k+1); grid('leaff',[[np.array(c)+e*L*(t**1.6)+np.array((0,0,h*(t-.35*t*t*(L>h)))) + n*q*w*(1-t)**.6*(.6+t) for q in(-1,1)] for t in T],[[(.86+q*.06,.06+.36*t) for q in(-1,1)] for t in T])
def dish(q):
    """standing pineapple among fruit on a low glass dish"""
    GRP[0]='i_dish'+('' if q else '~'); n=18 if q else 7; lathe('silver',[(.20,0),(.20,.02),(.08,.05),(.06,.12),(.12,.16),(.42,.24),(.46,.29),(.44,.29),(.10,.19),(0,.185)] if q else [(.20,0),(.06,.10),(.45,.28),(0,.19)],(0,0,0),n); Z=np.linspace(0,1,8 if q else 4); m=14 if q else 6; rp=lambda t:.205*math.sin(pi*(.17+.70*t))**.6; grid('ware',[[(rp(t)*math.cos(a),rp(t)*math.sin(a),.24+.66*t) for t in Z] for a in np.linspace(0,2*pi,m+1)],[[(.01+.48*j/m,t) for t in Z] for j in range(m+1)])
    r=np.random.default_rng(6)
    for i in range(22 if q else 6): t=i/22 if q else i/6; leaf2((0,0,.86+.08*t),i*2.4,.26*(1-t)+.03,.20+.30*t,.040 if q else .07,3 if q else 1)
    F=[('orange',0,.115),('pear',1.15,.12),('orange',2.2,.118),('pear',3.35,.125),('orange',4.4,.112),('pear',5.35,.12)]
    for k,a,s in F: fruit(k,(.315*math.cos(a),.315*math.sin(a),.345),(s,s,s*(1.0 if k=='orange' else 1.12)),7 if q else 3,10 if q else 5)
    if q: [fruit('grape',(.44*math.cos(a+w*.35)+.02*math.cos(j),.44*math.sin(a+w*.35)+.02*math.sin(j),.33-.055*lv),(.042,.042,.046),4,6) for a in(.6,3.8) for lv,(k_,w0) in enumerate(((4,1.),(3,.8),(2,.5),(1,0.))) for j,w in enumerate(np.linspace(-w0,w0,k_))]
    else: [fruit('grape',(.45*math.cos(a),.45*math.sin(a),.27),(.10,.10,.13),3,5) for a in(.6,3.8)]
def carafe(q): GRP[0]='i_caf'+('' if q else '~'); n=20 if q else 6; lathe('pane',[(.200,.012),(.222,.05),(.205,.16),(.13,.36),(.062,.52),(.055,.62),(.060,.72),(.098,.80),(.088,.80),(.050,.70)] if q else [(.21,.01),(.21,.10),(.06,.52),(.095,.80)],(0,0,0),n,mod=(lambda a,k:1+.025*math.cos(10*a)*(0<k<6)) if q else None)
def caster(q):   # salt and pepper, cut glass with plated tops
    GRP[0]='i_cas'+('' if q else '~')
    for x in(-.10,.10): lathe('china' if not q else 'pane',[(.062,.0),(.066,.03),(.050,.17)],(x,0,0),10 if q else 4); lathe('silver',[(.054,.165),(.056,.19),(.048,.235),(.02,.265),(.022,.28),(0,.295)] if q else [(.054,.165),(0,.29)],(x,0,0),10 if q else 4); lathe('china',[(0,.02),(.045,.02),(.040,.12),(0,.12)],(x,0,0),8) if q else None
def vase(q):
    """tall flower vase, as in the drawing in The Shipbuilder (Fig. 113): daffodils and carnations, the flowers of April"""
    GRP[0]='i_vas'+('' if q else '~'); lathe('silver',[(.17,0),(.17,.02),(.09,.05),(.045,.10),(.040,.18),(.055,.24),(.060,.45),(.085,.72),(.13,.86),(.12,.86),(.05,.60),(0,.58)] if q else [(.17,0),(.04,.12),(.055,.4),(.13,.86)],(0,0,0),16 if q else 5); r=np.random.default_rng(4)
    for i in range(15 if q else 5):
        a=i*2.4; rr=.30*((i+.6)/15)**.5 if q else .20*(i>0); c=(rr*math.cos(a),rr*math.sin(a),1.26-.9*rr*rr*3+r.uniform(-.05,.05)); tube('leaff',[(0,0,.80),(c[0]*.5,c[1]*.5,1.02),c],.008,3,cap=False) if q else None; ball('petaly' if i%3==0 else 'petal',c,(.075,.075,.055) if q else (.13,.13,.10),n=4 if q else 3,m=8 if q else 5)
    for i in range(12 if q else 4): leaf2((0,0,.82),i*2.4+.8,.30,.34,.035 if q else .08,3 if q else 1)
def menu(q):
    GRP[0]='i_men'+('' if q else '~')
    for s in(1,-1): FR[0]=np.array((0,-s,0.)); quad('menu',[(-s*.17,-s*.05,.03),(s*.17,-s*.05,.03),(s*.17,-s*.002,.54),(-s*.17,-s*.002,.54)],[(0,0),(.5,0),(.5,1),(0,1)])
    FR[0]=None
    if q: box('silver',-.19,.19,-.065,.065,0,.03)
[f(q) for f in(cover,dish,carafe,caster,vase,menu) for q in(1,0)]; GRP[0]='main'
for k in('dish','caf','cas','vas','men'): INST[k]=[]
def deck_(x,y,ax,items):   # ax 0: table athwart the ship, 1: along it
    for k,t,a in items: p=(x+t,y) if ax==0 else (x,y+t); INST[k].append((*p,TH+.004,a+90*ax))
for n,Y in(('ta',1),('tb',0)):
    for i,(x,y,_,_) in enumerate(TAB[n]): s=1 if x>0 else -1; o=(-.12*s if Y else .15*s); deck_(x,y,0,[('vas' if (i%3==2) else 'dish',o,i*40),('caf',o-1.95,0),('caf',o+1.98,0),('cas',o-1.30,8),('cas',o+1.32,-6),('men',o+2.75*(1 if i%2 else -1),12*(1 if i%2 else -1)),('men',o-.92,-10)])
for x,y,_,_ in TAB['tc']: deck_(x,y,0,[('dish',.18*(1 if x>0 else -1),20),('caf',-1.35,0),('cas',1.35,8)])
for i,(x,y,_,_) in enumerate(TAB['tl']): deck_(x,y,1,[t for k in range(4) for t in(('dish' if k%2==i%2 else 'vas',(k-1.5)*4*PT,k*50+i*20),('caf',(k-1.5)*4*PT-1.92,0),('cas',(k-1.5)*4*PT+1.10,5),('men',(k-1.5)*4*PT+2.0,14*(1 if k%2 else -1)))]+[('caf',LL/2-.45,0)])
# plates, coffee pots and glasses on the sideboard
def plates(q):
    GRP[0]='i_plt'+('' if q else '~'); n=26 if q else 9
    for k in range(9 if q else 3): z=k*(.042 if q else .14); lathe('china',[(.0,z+.004),(.20,z+.004),(.27,z+.03),(.39,z+.062),(.395,z+.07),(.27,z+.042),(.20,z+.02),(0,z+.018)] if q else [(.20,z),(.39,z+.07)],(0,0,0),n)
    z=(.042*8 if q else .28); lathe('blue',[(.275,z+.045),(.365,z+.0635)],(0,0,.003),n); lathe('blue',[(0,z+.0215),(.10,z+.0215)],(0,0,.002),n)
def pot(q):
    GRP[0]='i_pot'+('' if q else '~'); lathe('silver',[(.19,0),(.20,.03),(.15,.07),(.24,.20),(.27,.34),(.23,.52),(.15,.66),(.13,.74),(.155,.76),(.12,.84),(.04,.90),(.03,.93),(.045,.97),(0,1.0)] if q else [(.19,0),(.27,.34),(.13,.74),(0,.98)],(0,0,0),20 if q else 7)
    if q: tube('silver',crom([(.22,0,.30),(.36,0,.36),(.42,0,.55),(.50,0,.68)],4),np.linspace(.055,.022,13),8); tube('ebony',crom([(-.20,0,.60),(-.38,0,.62),(-.42,0,.42),(-.25,0,.24)],4),.022,6)
[f(q) for f in(plates,pot) for q in(1,0)]; GRP[0]='main'; SZ=3.085; INST['plt']=[(s*x,YA+1.25,SZ,0) for x in(11.0,11.95,15.2) for s in(1,-1)]+[(s*x,YA+1.33,SZ,0) for x in(4.75,18.2,20.0) for s in(1,-1)]; INST['pot']=[(s*x,YA+1.2,SZ,(200 if s>0 else -20)+i*14) for i,x in enumerate((12.95,13.75)) for s in(1,-1)]; INST['caf']+=[(s*x,YA+1.35,SZ,0) for x in(16.5,21.7,22.4,8.0) for s in(1,-1)]; INST['dish']+=[(s*x,YA+1.36,SZ,30*s) for x in(9.52,) for s in(1,-1)]
# ---------------- cut-glass acorns under the ceiling, about 180 of them, 4 ft apart and set like the spots on dice
def lampp(q):
    GRP[0]='i_lamp'+('' if q else '~'); n=22 if q else 6; lathe('bronze',[(.175,0),(.18,-.015),(.165,-.04),(.10,-.06),(.055,-.085),(.055,-.11)] if q else [(.18,0),(.06,-.09)],(0,0,0),n); lathe('bronze',[(.055,-.10),(.13,-.13),(.185,-.19),(.205,-.26),(.195,-.275),(.17,-.24)] if q else [(.055,-.09),(.20,-.26)],(0,0,0),40 if q else 6,mod=(lambda a,k:1+.075*math.cos(8*a)*(k>1)) if q else None); lathe('bulb',[(.165,-.225),(.190,-.32),(.185,-.42),(.150,-.52),(.095,-.60),(.040,-.645),(.018,-.685),(0,-.70)] if q else [(.17,-.24),(.185,-.42),(.095,-.60),(0,-.69)],(0,0,0),32 if q else 6,mod=(lambda a,k:1+.035*math.cos(16*a)*(1-k/8)) if q else None)
[lampp(q) for q in(1,0)]; GRP[0]='main'; LM=[]
YL=[-335.5-4.5*k for k in range(-1,15)]; room=lambda x,y:any(a+.7<x<b-.7 and c+.7<y<e-.7 for a,b,c,e in AR) and not(abs(x)>39.2 and -366<y<-362.3)
for s in(1,-1):
    for i,x in enumerate((26.30,30.37,34.44,38.51,42.58)): LM+=[(s*x,y) for k,y in enumerate(YL) if (k+1)%2==i%2]
    for i,x in enumerate((13.55,17.6,21.65)): LM+=[(s*x,y) for k,y in enumerate(YL) if k%2==(i+1)%2]
LM+=[(x,y) for i,x in enumerate((-8.1,-4.05,0,4.05,8.1)) for k,y in enumerate(YL) if (k+1)%2==i%2]; LM=[p for p in LM if room(*p) and not(abs(p[0])>31 and p[1]<-395.4) and not(abs(p[0])<11 and p[1]>YB-.6) and not(abs(abs(p[0])-9.8)<.9) and p[1]<YF-1.1]; LM.sort(key=lambda p:abs(p[0]-30.4)+abs(p[1]+349)); INST['lamp']=[(x,y,HC,0) for x,y in LM]; print('LAMPS',len(LM))
for x,y in LM: a=abs(x); lamp(x+(1 if x>0 else -1)*(.3 if abs(a-26.3)<.01 else -.3 if abs(a-8.1)<.01 else 0),y,HC-.95,88,(1,.87,.72),.18)   # where a lamp hangs close to a beam its light starts .3 ft further off, so that the oak there does not glare
for s in(1,-1):
    for y in BAYS:
        for k in(-1,1): lamp(s*(XH+.66),y+k*LU,LZ+.1,110,(.93,.97,1.),1.3,'AREA',h=1.7,to=(s*(XH-9),y+k*LU,LZ-2.4))
# ---------------- walking into things, the rooms next door
for nm,b in dict(chair=[(-.84,.84,-.86,.34,0,2.9)],pil=[(-.66,.66,-.66,.66,0,2.72),(-.42,.42,-.42,.42,2.7,8.6)],plt=[(-.38,.38,-.38,.38,0,.4)],**{n:[(-L/2,L/2,-1.5,1.5,0,2.46)] for n,(L,_) in TY.items()}).items(): solid(nm,b)
claim('D',[(-44.04,-329.88),(-44.04,-396.88),(-31.56,-396.88),(-31.56,-387.46),(-24.86,-387.46),(-24.86,-402.43),(-3.45,-402.43),(1.8,-402.43),(2.48,-402.16),(25.1,-402.16),(25.1,-387.25),(31.32,-387.25),(31.98,-387.63),(31.98,-396.35),(44.24,-396.35),(44.24,-329.53),(10.77,-329.53),(10.77,-360.05),(10.21,-360.49),(-10.14,-360.49),(-10.44,-360.19),(-10.44,-329.88)])
EY=[(s*x,y,z) for s in(1,-1) for x,Y in((35.1,(-332,-340,-349,-358,-367,-376,-384,-394)),(42.3,(-331.2,-340,-349,-358,-367,-376,-385,-394.3)),(22.9,(-332,-341,-350,-359,-365.5,-374,-383,-392,-399)),(12.7,(-332,-341,-347,-357,-365.5,-374,-383,-392,-399)),(29,(-331.5,-340,-349,-358,-367,-376,-384.2))) for y in Y for z in(1.2,3.6,5.3,7.4)]+[(x,y,z) for x in(-1.5,1.5) for y in(-364.9,-372,-380,-390,-399) for z in(1.2,3.6,5.3,7.4)]+[(x,-365.4,z) for x in(-8,-3.,3.,8) for z in(1.2,3.,5.3,7.4)]+[(s*x,-399.2,z) for s in(1,-1) for x in(4.,8.,13.,18.5,23.6) for z in(1.2,2.6,5.,7.)]
C0=(36.955,-332.478,5.079); VIEWS=dict(ph=(C0,(C0[0]-3.622,C0[1]-9.298,C0[2]-.658),90.8),art=((0,-399.4,5.6),(0,-362,5.0),68),aft=((-1.0,-364.2,5.5),(-.6,-402,4.6),74),side=((13.2,-392.4,5.2),(12.5,-402.1,4.7),84),win=((36.6,-344.5,5.4),(43.9,-344.5,5.3),62),piano=((1.2,-372.4,5.3),(0,-361,4.0),70),door=((20.5,-351.2,5.2),(10.8,-353.8,4.3),58),stbd=((22.8,-333.6,5.5),(34,-372,3.7),78),port=((-22.6,-398.6,5.6),(-16.5,-352,4.2),80),chairs=((34.95,-339.6,4.9),(31.2,-342.6,2.1),50),cover=((33.6,-341.4,4.7),(31.3,-343.5,2.5),42),fwd=((12.9,-344,5.4),(18,-329.9,4.),74),web=((35.2,-357.6,5.4),(42.6,-363.6,4.3),66),floor=((35.1,-346,5.3),(34.6,-340.9,0),60),ceil=((22.9,-357,5.2),(34,-349,9.8),66))
settle(EY)
if os.environ.get('FAR'):   # look at the light versions from close by
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('dining2',EY,VIEWS,[(35.1,-349,5.2),(0,-380,5.2),(-22.9,-355,5.2),(12.7,-392,5.2)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-22),fog=['#c3d3e0',.00052]))
