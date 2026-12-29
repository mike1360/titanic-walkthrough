"""First and second class galley on the saloon deck (D), between the two dining saloons, with its passages and the second class pantry. Ship feet: x to starboard, y to the bow, z up from the deck.
Bulkheads, doors, hoists, the spiral stair and the light and air shaft after the builder's plate of D Deck (The Shipbuilder, June 1911), the outfit after its list on pp. 102 to 108: two ranges with 96 ft of frontage and 19 ovens, four silver grills, two roasters, steam ovens, steam stockpots, hot closets, bains-marie, electric machines, all by Henry Wilson & Co, Liverpool.
No photograph of this galley is known. The look of ranges, racks, ovens and pots follows Bedford Lemere's photographs of the galleys which the same firm fitted in the Aquitania and the Empress of Asia (NMM G10846, G10927, G10928, G10731); where each thing stands is our guess, after the same firm's plan for the Mauretania. research/rooms/galley.md lists it all"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *
SRC=open('rooms/library2.py').read(); exec(SRC[SRC.index('# --- shared ---'):SRC.index('# --- end shared ---')])
import geo as GEO,kit as KIT; from mathutils.kdtree import KDTree
# Which way a face looks is known for all that is drawn on a wall, a floor or a box; only the rest is left to the vote of the eyes (as in rooms/dining2.py)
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
def to(D,fn,*a,**k):
    """draw something whose faces, taken together, look towards D"""
    old=FR[0]; FR[0]=D if isinstance(D,str) else np.asarray(D,float)
    try: return fn(*a,**k)
    finally: FR[0]=old
def facing(fn): return lambda m,F,*a,**k:to(np.asarray(F(0.,0.,1.),float)-np.asarray(F(0.,0.,0.),float),fn,m,F,*a,**k)
rect,wallr,ring,run=[facing(f) for f in(rect,wallr,ring,run)]; _box,_op=box,KIT.orient_piece; UP,DN=(0,0,1),(0,0,-1)
def slab(m,F,u0,u1,v0,v1,d0,d1,**k):   # as in the kit, with its narrow sides facing outwards
    rect(m,F,u0,u1,v0,v1,d1,**k); o=np.asarray(F(0.,0.,0.),float); U,V=[np.asarray(F(*q),float)-o for q in((1.,0.,0.),(0.,1.,0.))]
    for a,b,n in(((u0,v0),(u0,v1),-U),((u1,v1),(u1,v0),U),((u1,v0),(u0,v0),-V),((u0,v1),(u1,v1),V)):
        l=math.hypot(b[0]-a[0],b[1]-a[1]); to(n,quad,m,[F(*a,d0),F(*b,d0),F(*b,d1),F(*a,d1)],[(0,0),(l/4,0),(l/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)])
def box(*a,**k): to('as drawn',_box,*a,**k)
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
pi=math.pi; cos,sin=math.cos,math.sin; H,HT=10.22,4.95; INF=json.load(open('tex/ga_info.json')); SQ,TP,FO=INF['signs'],INF['tops'],INF['food']; lin=lambda k:tuple((c/255)**2.2 for c in INF[k]['mean']); rng=np.random.default_rng(14)
# ---------------- materials. What stands beside the ordinary rooms of the deck uses their tiles, paint and steel, so that floor and walls run on through the doors
G=lambda k,cut=9.,**q:dict(k=k,cut=cut,**q); TX=lambda n,nn=True:dict(tex=n+'.jpg',bakecol=lin(n),**(dict(nrm=n+'_n.png') if nn else {}))
mat('floor',(.17,.066,.043),.5,tex='fc_rib.jpg',nrm='fc_rib_n.png',ns=.7,lm=True,bakecol=(.17,.066,.043),web=dict(k='stone')); mat('tile',(.80,.78,.72),.12,tex='fc_tile.jpg',nrm='b_brick_n.png',ns=.45,lm=True,bakecol=(.80,.78,.72),web=dict(k='glaze')); mat('plate',(.79,.76,.69),.42,tex='fc_steel.jpg',nrm='fc_steel_n.png',ns=.9,lm=True,bakecol=(.79,.76,.69),web=dict(k='paint'))
mat('beam',rough=.42,ns=1.,web=G('paint',1.8),**TX('ga_beam')); mat('white',(.76,.75,.70),.34,web=G('paint',3.)); mat('lag',(.72,.70,.64),.62,nrm='c_linen_n.png',ns=.5,web=G('paint',3.)); mat('cove',(.19,.058,.037),.42,web=G('stone',3.)); mat('joi',(.76,.74,.67),.30,web=G('enamel'))
mat('iron',rough=.56,metal=.22,ns=.12,web=G('iron',4.),**TX('ga_iron')); mat('black',(.034,.034,.034),.5,.2,web=G('iron')); mat('tops',rough=.44,metal=.28,ns=.6,web=G('iron',2.4),**TX('ga_tops')); mat('steel',rough=.30,metal=.64,ns=.2,web=G('metal'),**TX('ga_steel')); mat('copper',rough=.26,metal=.82,ns=.7,web=G('metal',sharp=50),**TX('ga_copper'))
mat('tin',(.60,.59,.56),.34,.62,web=G('metal',sharp=50)); mat('silver',(.80,.79,.76),.30,.6,web=G('metal',sharp=60)); mat('brass',(.70,.50,.23),.27,.82,web=G('metal')); mat('blued',(.050,.056,.068),.22,.55,web=G('iron')); mat('cheq',rough=.44,metal=.35,web=G('iron',2.4),**TX('ga_cheq'))
mat('scrub',rough=.72,ns=.8,web=G('wood',4.),**TX('ga_scrub')); mat('teak',rough=.40,ns=.7,web=G('varnish',4.),**TX('ga_teak')); mat('enam',(.86,.85,.80),.13,web=G('enamel')); mat('navy',(.020,.034,.11),.16,web=G('enamel')); mat('china',(.86,.85,.82),.11,web=G('glaze'))
mat('pl1',tex='tf_plate.jpg',rough=.11,bakecol=(.74,.75,.72),web=G('glaze')); mat('rims',rough=.16,ns=.6,web=G('glaze'),**TX('ga_rims')); mat('pl2',rough=.12,web=G('glaze'),**TX('ga_delft',False)); mat('food',rough=.5,web=G('stone',sharp=60),**TX('ga_food',False)); mat('signs',rough=.36,web=G('enamel'),**TX('ga_signs')); mat('dark',(.010,.010,.010),.8,web=G('iron')); mat('linen',(.74,.72,.67),.9,tex='c_linen.jpg',nrm='c_linen_n.png',ns=.6,two=True,bakecol=(.75,.74,.70),web=G('linen'))
mat('ember',tex='ga_ember.jpg',rough=.8,emit=1.1,bakecol=lin('ga_ember')); mat('shut',(.30,.28,.25),.9,web=dict(noexport=1)); mat('bulb',(1.,.80,.54),.3,emit=7.); mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('glass',(.55,.62,.58),.06,web=G('glass')); mat('red',(.33,.028,.018),.34,web=G('enamel')); mat('coal',(.018,.018,.019),.6,web=G('iron')); mat('straw',(.46,.33,.16),.8,web=G('wood')); mat('hose',(.52,.46,.35),.9,nrm='c_linen_n.png',ns=.6,web=G('canvas'))
# ---------------- small helpers
def RR(a,b,c,e,r,n=3): return [(x+r*cos(t+k*pi/2/n),y+r*sin(t+k*pi/2/n)) for x,y,t in((b-r,c+r,-pi/2),(b-r,e-r,0.),(a+r,e-r,pi/2),(a+r,c+r,pi)) for k in range(n+1)]   # rectangle with round corners
def fillp(m,F,P,d=0.,sc=(4.,2.),uvf=None): GEO.add(m,[F(*p,d) for p in P],[tuple(range(len(P)))],[[uvf(*p) if uvf else (p[0]/sc[0],p[1]/sc[1]) for p in P]])
def lon(m,F,u,v,prof,seg=10,d0=0.): t=np.linspace(0,2*pi,seg+1); grid(m,[[F(u+r*cos(a),v+r*sin(a),d0+h) for r,h in prof] for a in t],[[(k*.05,a/6.3) for k in range(len(prof))] for a in t])   # turned work standing out from a wall
fillp,lon=facing(fillp),facing(lon); lz=lambda m,prof,c,seg=16,**k:to(UP,lathe,m,prof,c,seg,**k); lat=lambda h:(lambda u,v,d:(u,v,h+d))   # lz: turned work open below; lat: a level surface at height h
def pick(n,Q=SQ,fl=True): a,b,c,e=Q[n]; return (b,a,c,e) if fl else (a,b,c,e)
def sign(m,F,u0,u1,v0,v1,d,n): rect(m,F,u0,u1,v0,v1,d,uv=pick(n))
def wheel(m,F,u,v,d,r,n=12,t=.022,sp=4):
    a=np.linspace(0,2*pi,n+1); tube(m,[F(u+r*cos(x),v+r*sin(x),d) for x in a],t,5,cap=False); [tube(m,[F(u,v,d-.01),F(u+r*cos(x),v+r*sin(x),d)],t*.8,4,cap=False) for x in np.arange(sp)*2*pi/sp+.4]; lon(m,F,u,v,[(.035,-.10),(.035,.02),(0,.03)],6,d)
def pc(*names,far=True):
    """a repeated piece, near and far version; it stands on z 0 with its front towards +y"""
    def w(fn):
        for n in names:
            for q in((1,0) if far else (1,)): GRP[0]='i_'+n+('' if q else '~'); fn(q,n) if fn.__code__.co_argcount>1 else fn(q)
        GRP[0]='main'; return fn
    return w
def put(n,x,y,z=0.,deg=0.): INST.setdefault(n,[]).append((x,y,z,deg))
FRM=[(0,0),(0,.05),(.025,.075),(.085,.075),(.11,.05),(.11,0)]; FRf=[(0,0),(.03,.07),(.11,.06)]; FRM2=[(0,.035),(0,.055),(.02,.068),(.05,.068),(.07,.055),(.07,.035)]
def food(k,q,c,r,n=8,m_=8,rot=None): i=len(ACC[(GRP[0],'food')]['v']) if (GRP[0],'food') in ACC else 0; ball('food',c,r,n=n if q else 3,m=m_ if q else 5,rot=rot); A=ACC[(GRP[0],'food')]; a,b,e,f=FO[k]; L=len(A['uv']); nf=(n if q else 3)*(m_ if q else 5); A['uv'][L-nf:]=[[(a+(b-a)*(u*5%1.0001),e+(f-e)*(v*5%1.0001)) for u,v in U] for U in A['uv'][L-nf:]]
# ---------------- outlines (inside faces), walls, doors. Kitchen, passages, second class pantry
YA,YP=-273.75,-329.2; S1=[(-3.65,YA),(6.95,YA),(6.95,-268.25),(-3.65,-268.25)]; S2=[(-10.,-232.6),(10.,-232.6),(10.,-229.9),(-10.,-229.9)]
K=[(-45.91,-264.61),(-28.26,-264.61),(-28.26,YA),(-10.7,YA),(-10.7,-275.4),(-6.4,-275.4),(-6.4,YA),(23.89,YA),(23.89,-270.06),(28.14,-270.06),(28.14,-228.6),(10.3,-228.6),(10.3,-229.15),(-10.3,-229.15),(-10.3,-228.6),(-21.69,-228.6),(-21.69,-239.75),(-37.9,-239.75),(-37.9,-246.31),(-45.91,-246.31)]
RA=[(19.72,-318.6),(19.5,-319.4),(18.9,-320.2),(18.0,-320.68),(17.1,-320.83)]; RB=[(-28.14,-313.5),(-28.36,-314.2),(-28.85,-314.68),(-29.6,-314.86)]; RC_=[(17.1,-320.35),(18.2,-320.15),(19.,-319.55),(19.33,-318.5)]
W0=[(-44.81,YP),(-36.,YP),(-36.,-321.73),(-32.1,-321.73),(-32.1,-323.66),(-27.8,-323.66),(-27.8,YP),(-10.,YP),(-10.,-332.6),(-.35,-332.6),(-.35,YP),(23.84,YP),(23.84,-274.15),(19.72,-274.15),(19.72,-320.83),(-22.71,-320.83),(-22.71,-274.15),(-28.14,-274.15),(-28.14,-314.86),(-38.28,-314.86),(-38.28,-318.82),(-44.81,-318.82)]
W=W0[:14]+RA+W0[15:18]+RB+W0[19:]
Z0=[(-22.2,-296.2),(-22.2,-311.61),(-16.72,-311.61),(-16.72,-320.35),(17.1,-320.35),(17.1,-318.5),(19.33,-318.5),(19.33,-302.25),(-10.68,-302.25),(-10.68,-296.2)]; Z=Z0[:4]+RC_+Z0[7:]
claim('D',K,W,Z)
def edges(P,st='tile'):
    o=[]
    for a,b in zip(P,P[1:]+P[:1]): a,b=np.array(a,float),np.array(b,float); L=float(np.linalg.norm(b-a)); e=(b-a)/L; n=np.array((-e[1],e[0])); o.append(dict(a=a,e=e,n=n,L=L,F=(lambda u,v,d,a=a,e=e,n=n:(float(a[0]+e[0]*u+n[0]*d),float(a[1]+e[1]*u+n[1]*d),v)),h=[],st=st))
    for i,E in enumerate(o): p,q=o[i-1],o[(i+1)%len(o)]; cr=lambda x,y:float(x['e'][0]*y['e'][1]-x['e'][1]*y['e'][0]); E['c']=tuple(0 if abs(s)<.7 else (1 if s>0 else -1) for s in(cr(p,E),cr(E,q)))
    return o
KE,WE,ZE=edges(K),edges(W),edges(Z); KE[-1]['st']=WE[-1]['st']='hull'
def wall_at(c,n,Es=None):
    """the wall that looks along n and has the point c in front of or behind it: wall, place along it, depth behind its face"""
    c,n=np.array(c,float),np.array(n,float); L=[(abs(float((c-E['a'])@E['n'])),i,E) for i,E in enumerate(Es or KE+WE+ZE) if E['n']@n>.98 and -.2<(c-E['a'])@E['e']<E['L']+.2]; t,_,E=min(L,key=lambda q:q[:2]); return E,float((c-E['a'])@E['e']),-float((c-E['a'])@E['n'])
def lining(m,E,a,b,z0,z1,d0,d1,sill=None):
    F=E['F']; e3=np.r_[E['e'],0.]
    for p,q,D,mm in[((a,z0),(a,z1),e3,m),((b,z0),(b,z1),-e3,m),((a,z1),(b,z1),DN,m)]+([((a,z0),(b,z0),UP,sill)] if sill else []): l=math.hypot(p[0]-q[0],p[1]-q[1]); s=1. if mm=='cheq' else 4.; to(D,quad,mm,[F(*p,d0),F(*q,d0),F(*q,d1),F(*p,d1)],[(0,0),(l/s,0),(l/s,abs(d1-d0)/s),(0,abs(d1-d0)/s)])
def casing(E,a,b,h,w=.28,z0=0.,sides=1):
    F=E['F']; [slab('joi',F,x0,x1,z0,h,0,.055) for x0,x1 in((a-w,a),(b,b+w)) if x0>-.02 and x1<E['L']+.02]; x0,x1=max(0.,a-w),min(E['L'],b+w); slab('joi',F,x0,x1,h,h+w,0,.055); run('joi',F,x0-.04*(x0>0),x1+.04*(x1<E['L']),[(.055,h+w-.10),(.08,h+w-.08),(.09,h+w-.02),(.07,h+w+.03),(0,h+w+.04)])
def leafp(w):
    """a door leaf made to its opening: white, a tall panel, a plain one, a small louvre at the foot, brass plates, as on the crew's side of the neighbouring rooms"""
    n='gd%d'%round(w*100)
    if ('i_'+n,'joi') in ACC: return n
    T=.0625; z0,z1=.05,6.59; a,b=.17*w,w-.17*w
    for q in(1,0):
        GRP[0]='i_'+n+('' if q else '~'); box('joi',0,w,-T,T,z0,z1,skip='-y,+y'); f=q and w>1.6
        for s in(1,-1):
            F=WY(s*T,s); hs=[(a,b,3.55,6.10),(a,b,1.46,2.98)]; wallr('joi',F,0,w,z0,z1,hs if q else [])
            if q:
                for h_ in hs: ring('joi',F,R(*h_),[(0,0),(.025,.012),(.05,-.02),(.075,-.028)]); rect('joi',F,h_[0]+.07,h_[1]-.07,h_[2]+.07,h_[3]-.07,-.028)
            slab('brass',F,a-.02,b+.02,.14,.98,0,.012); k=w-.17; slab('brass',F,k-.075,k+.075,3.02,3.50,0,.012); lon('brass',F,k,3.32,[(.028,0),(.024,.10),(.066,.13),(.060,.18),(0,.195)],8 if q else 5,.012)
            if q and f: [lon('brass',F,x,z,[(.013,0),(.008,.006),(0,.007)],5,.012) for x in(a+.03,b-.03) for z in(.19,.93)]
    GRP[0]='main'; return n
P1,N1,E1,W1=(0,-1),(0,1),(1,0),(-1,0)   # way into this room: aft, forward, to starboard, to port
DL=[((-19.37,-227.49),P1,2.45,6.62,'deckD',2,0),((24.24,-227.59),P1,2.45,6.62,'deckD',2,0),((-28.64,-281.),E1,2.45,6.62,'deckD',1,0),((-28.52,-310.97),E1,2.45,6.62,'deckD',1,1),((-22.32,-294.365),W1,2.45,6.62,'deckD',1,0),((-27.96,-327.46),E1,2.45,6.62,'deckD',1,1),((29.5,-233.2),W1,2.45,6.62,'deckD',1,1),((-38.3,-242.),E1,2.3,6.62,'deckD',1,1),((28.55,-244.7),W1,2.45,6.62,'deckD',1,0),((28.68,-265.8),W1,2.45,6.62,'deckD',1,1),((28.57,-254.6),W1,2.45,6.62,'deckD',1,0),((-31.,-265.02),N1,2.45,6.62,'deckD',1,1),((-41.5,-265.07),N1,2.45,6.62,'deckD',1,0),((19.25,-276.2),E1,2.45,6.62,'deckD',1,1),((19.32,-284.7),E1,2.45,6.62,'deckD',1,0),((-22.43,-280.2),W1,2.45,6.62,'deckD',1,1),((-22.1,-318.4),W1,2.45,6.62,'deckD',1,0),((-43.,-318.35),P1,2.2,6.62,'deckD',1,1),((19.3,-299.1),E1,2.45,6.62,'deckD',1,0),((19.3,-291.7),E1,2.45,6.62,'deckD',1,1),((-.22,-330.93),W1,2.75,6.62,'deckD',1,1),((-33.9,-321.73),N1,2.78,6.9,'deckD',0,0),((-8.55,-275.4),N1,2.5,6.9,'deckD',0,0)]+[((x,-329.6),N1,2.45,6.62,'dining2',0,0) for x in(-23.6,-12.7,13.4,21.7)]
OPN=[]
for c,n,w,h,to_,lv,hg in DL:
    E,u,t=wall_at(c,n); assert -.05<t<1.6,(c,t); a,b=u-w/2,u+w/2; E['h'].append((a,b,0.,h)); F=E['F']; T_=max(t,.0); OPN.append((c,n,w)); portal(lambda u,v,d,F=F,T_=T_:F(u,v,d-T_),a,b,h,to_,kind='door' if lv or to_=='dining2' else 'open')
    if T_>.02: lining('joi',E,a,b,0.,h,0.,-T_,'cheq')
    rect('shut',F,a,b,0,h,-T_-.9); lining('shut',E,a,b,0,h,-T_-.001,-T_-.9,'shut')   # keeps the sky out while the light is measured; the page never sees it
    casing(E,a,b,h); dg=math.degrees(math.atan2(E['e'][1],E['e'][0])); y=-min(.14,T_*.5)
    if lv==1: k=leafp(round(w-.05,2)); p=F(b-.025 if hg else a+.025,0,y); swing(k,p[0],p[1],0,dg+180*hg,w-.05,-1 if hg else 1)
    if lv==2: k=leafp(round(w/2-.03,2)); p,r=F(a+.025,0,y),F(b-.025,0,y); swing(k,p[0],p[1],0,dg,w/2-.03,1); swing(k,r[0],r[1],0,dg+180,w/2-.03,-1)
def through(ca,na,cb,w,h,lv=0,z0=0.,hg=0,cas=True):
    """an opening between two of my own rooms"""
    A,u,_=wall_at(ca,na); B,v,_=wall_at(cb,(-na[0],-na[1])); A['h'].append((u-w/2,u+w/2,z0,h)); B['h'].append((v-w/2,v+w/2,z0,h)); d=abs(float((B['a']-A['a'])@A['n'])); lining('joi',A,u-w/2,u+w/2,z0,h,0.,-d,'cheq' if z0==0 else 'steel'); [casing(E,x-w/2,x+w/2,h,z0=z0) for E,x in((A,u),(B,v)) if cas]; F=A['F']; dg=math.degrees(math.atan2(A['e'][1],A['e'][0])); y=-d/2
    if lv==1: k=leafp(round(w-.05,2)); p=F(u+w/2-.025 if hg else u-w/2+.025,0,y); swing(k,p[0],p[1],0,dg+180*hg,w-.05,-1 if hg else 1)
    if lv==2: k=leafp(round(w/2-.03,2)); p,r=F(u-w/2+.025,0,y),F(u+w/2-.025,0,y); swing(k,p[0],p[1],0,dg,w/2-.03,1); swing(k,r[0],r[1],0,dg+180,w/2-.03,-1)
    return A,u,d
through((-25.45,YA),N1,(-25.45,-274.15),4.8,6.62,2); through((20.94,YA),N1,(20.94,-274.15),2.2,6.62,1); through((-22.2,-309.8),E1,(-22.71,-309.8),2.45,6.62,1); WIN=(-11.5,-3.75,4.0,11.75)
WN=[through((x,-320.35),N1,(x,-320.83),3.7,5.85,z0=3.12) for x in WIN]
def ends(L,hs,z,pad=0.):
    """the stretches of a wall that are free at height z"""
    x=0.; o=[]
    for a,b,c,e in sorted(h for h in hs if h[2]<=z<h[3]): o+=[(x,a-pad)] if a-pad>x+.05 else []; x=max(x,b+pad)
    return o+([(x,L)] if L>x+.05 else [])
PORTS=[]
def port(E,u,v=5.7,r=.52):
    F=E['F']; t=np.linspace(0,2*pi,25); s=1.1; E['h'].append((u-s,u+s,v-s,v+s)); PORTS.append((E,u,v)); sq=lambda a:(cos(a)/max(abs(cos(a)),abs(sin(a)))*s,sin(a)/max(abs(cos(a)),abs(sin(a)))*s); T=sorted(set(t.tolist())|{pi/4+k*pi/2 for k in range(4)}); D=np.asarray(F(0,0,1),float)-np.asarray(F(0,0,0),float)
    to(D,grid,'white',[[F(u+(r+.02)*cos(a),v+(r+.02)*sin(a),0),F(u+sq(a)[0],v+sq(a)[1],0)] for a in T],[[(0,0),(0,0)]]*len(T)); grid('white',[[F(u+(r+.02)*cos(a),v+(r+.02)*sin(a),d) for d in(0,-.55)] for a in t],[[(0,0),(0,0)]]*len(t)); lon('brass',F,u,v,[(r-.05,-.05),(r-.05,.05),(r-.02,.075),(r+.10,.08),(r+.14,.05),(r+.14,0)],24); fillp('pane',F,[(u+(r-.03)*cos(a),v+(r-.03)*sin(a)) for a in t[:-1]],-.02)
    rod('brass',F(u-.22,v+r+.20,.09),F(u+.22,v+r+.20,.09),.05,8); [lon('brass',F,u+(r+.09)*cos(a),v+(r+.09)*sin(a),[(.05,.05),(.05,.16),(.025,.17),(.025,.24),(0,.25)],6) for a in(.5,-.5)]; lon('iron',F,u,v+r*2+.34,[(0,.02),(r,.02),(r+.03,.05),(r+.03,.10),(r-.06,.12),(0,.13)],20)   # the iron deadlight, swung open
for E,Y in((KE[-1],(-249.5,-252.5,-258.5,-261.5)),(WE[-1],(-321.5,-324.5))): [port(E,E['a'][1]-y if E['e'][1]<0 else y-E['a'][1]) for y in Y]
def wallr(m,F,u0,u1,v0,v1,holes=(),d=0.,**k):   # as in the kit, but a stretch without holes stays in one piece: no edge in its light at the height of the door heads
    us=sorted({u0,u1,*[min(max(x,u0),u1) for h in holes for x in h[:2]]}); vs=sorted({v0,v1,*[min(max(x,v0),v1) for h in holes for x in h[2:]]}); C_=[]
    for a,b in zip(us,us[1:]):
        L=[]
        for c,e in zip(vs,vs[1:]):
            if any(h[0]<(a+b)/2<h[1] and h[2]<(c+e)/2<h[3] for h in holes): continue
            if L and L[-1][1]==c: L[-1][1]=e
            else: L.append([c,e])
        if C_ and C_[-1][1]==a and C_[-1][2]==L: C_[-1][1]=b
        else: C_.append([a,b,L])
    for a,b,L in C_: [rect(m,F,a,b,c,e,d,**k) for c,e in L]
def wall(E):
    F,L,hs,(ca,cb)=E['F'],E['L'],E['h'],E['c']; f=lambda a,b:[(h[0],h[1],max(h[2],a),min(h[3],b)) for h in hs if h[2]<b and h[3]>a]; hull=E['st']=='hull'
    if hull: wallr('plate',F,0,L,0,H,hs,0,sc=(4,4))
    else: wallr('tile',F,0,L,0,HT,f(0,HT),0,sc=(2,2)); wallr('plate',F,0,L,HT,H,f(HT,H),0,sc=(4,4))
    for m,z,pr in(('cove',.1,[(.02,.36),(.05,.14),(.15,0.)]),('cove',HT,[(0,HT-.08),(.035,HT-.06),(.055,HT+.02),(.03,HT+.07),(0,HT+.08)])):
        if z==HT and hull: continue
        for a,b in ends(L,hs,z,.28): run(m,F,a,b,pr,ca if a<.01 and ca else 1e-9,cb if b>L-.01 and cb else 1e-9)
    run('white',F,0,L,[(0,H-.36),(.03,H-.36),(.035,H-.05),(.30,H-.035),(.30,H)],ca or 1e-9,cb or 1e-9)   # the angle bar that joins bulkhead and deck
for E in KE+WE+ZE: wall(E)
for E in(KE[-1],WE[-1]):   # frames of the ship's side
    F=E['F']; [box('white',*sorted((F(u-.03,0,0)[0],F(u-.03,0,.50)[0])),*sorted((F(u-.03,0,0)[1],F(u+.03,0,0)[1])),0,H-.4) or box('white',*sorted((F(u,0,.46)[0],F(u,0,.50)[0])),*sorted((F(u-.14,0,0)[1],F(u+.14,0,0)[1])),0,H-.4) for y in np.arange(-230.,-331.,-3.) for u in[abs(E['a'][1]-y)] if min(E['a'][1],E['a'][1]+E['e'][1]*E['L'])+.4<y<max(E['a'][1],E['a'][1]+E['e'][1]*E['L'])-.4]
def strips(Ps,mx=32.):
    """an outline with holes, cut into strips between the corners"""
    ys=sorted({round(p[1],3) for P in Ps for p in P}); o=[]
    ys=[y for a,b in zip(ys,ys[1:]) for y in np.linspace(a,b,max(1,round((b-a)/mx))+1)[:-1].tolist()]+ys[-1:]
    for y0,y1 in zip(ys,ys[1:]):
        X=[]; ym=(y0+y1)/2
        for P in Ps:
            for a,b in zip(P,P[1:]+P[:1]):
                if (a[1]-ym)*(b[1]-ym)<0: g=lambda y,a=a,b=b:a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]); X.append((g(ym),g(y0),g(y1)))
        X.sort()
        for l,r in zip(X[::2],X[1::2]):
            n=max(1,round((r[0]-l[0])/mx)); o+=[[(l[1]+(r[1]-l[1])*i/n,y0),(l[1]+(r[1]-l[1])*(i+1)/n,y0),(l[2]+(r[2]-l[2])*(i+1)/n,y1),(l[2]+(r[2]-l[2])*i/n,y1)] for i in range(n)]
    return o
FILL=[W0[14:15]+RA[::-1],W0[18:19]+RB[::-1],[(17.1,-318.5)]+RC_]
for m,z,D,hl in(('floor',0.,UP,([],[],[])),('plate',H,DN,([S1,S2],[],[]))):
    for P,h in zip((K,W0,Z0),hl): [to(D,quad,m,[(*p,z) for p in q],[(p[0]/4,p[1]/4) for p in q]) for q in strips([P]+h)]
    for P in FILL: to(D,GEO.add,m,[(*p,z) for p in P],[tuple(range(len(P)))],[[(p[0]/4,p[1]/4) for p in P]])
def spans(P,y,hl=()): X=sorted(a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]) for Q in[P,*hl] for a,b in zip(Q,Q[1:]+Q[:1]) if (a[1]-y)*(b[1]-y)<0); return list(zip(X[::2],X[1::2]))
def beam_(p,q,dp=.75,fl=.15):   # bulb section: web and flange, riveted to the deck
    p,q=np.array(p,float),np.array(q,float); L=float(np.linalg.norm(q-p)); e=(q-p)/L; n=np.array((-e[1],e[0])); pr=[(-.025,H),(-.025,H-dp+.05),(-fl,H-dp+.05),(-fl,H-dp),(fl,H-dp),(fl,H-dp+.05),(.025,H-dp+.05),(.025,H)]; s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(pr),axis=0).T))]; s/=s[-1]; to(DN,grid,'beam',[[(*(c+n*d),z) for d,z in pr] for c in(p,q)],[[((c@e)/2,v) for v in s] for c in(p,q)])
for y in np.arange(-230.,-332.5,-3.):
    for P,h in((K,(S1,S2)),(W,()),(Z,())):
        for a,b in spans(P,y+.013,h):
            if b-a>1.2: beam_((a+.01,y),(b-.01,y))
for x,y0,y1 in((-9.8,YA,-229.15),(9.8,YA,-229.15),(24.6,-270.06,-228.6),(-24.6,-264.61,-239.75)): beam_((x,y0+.02),(x,y1-.02),1.02,.24)
# light and air: two shafts go up through the decks. The after one is called "light and air to galley" on the plate of C Deck
for P in(S1,S2):
    (x0,y0),(x1,y1)=P[0],P[2]; ZT=34.
    for F,L in((WY(y0,1),(x0,x1)),(WY(y1,-1),(x0,x1)),(WX(x0,1),(y0,y1)),(WX(x1,-1),(y0,y1))): [rect('plate',F,*L,a,b,0,sc=(4,4)) for a,b in((H,18.),(18.,26.),(26.,ZT))]
    rect('pane',lambda u,v,d:(u,v,ZT-d),x0,x1,y0,y1,0.); [box('white',x-.05,x+.05,y0,y1,ZT-.3,ZT-.05) for x in np.linspace(x0,x1,5)[1:-1]]; ring('white',lambda u,v,d:(u,v,H-d),R(x0-.18,x1+.18,max(y0-.18,YA),y1+.18) if y0>YA else R(x0-.18,x1+.18,y0,y1+.18),[(0,0),(0,.05),(.18,.05)]); [rod('white',(x,y0,H+.12),(x,y1,H+.12),.028,5) for x in np.arange(x0+.45,x1-.2,.55)]
    lamp((x0+x1)/2,(y0+y1)/2,17.5,520 if P is S1 else 330,(.90,.95,1.),x1-x0-.6,'AREA',h=y1-y0-.5,to=((x0+x1)/2,(y0+y1)/2+.001,0))
# ---------------- the two ranges: islands of 24 ft, fired and used from both sides (2 x 2 x 24 = 96 ft of frontage). Five oven bays and four fires a side; one bay is a hot closet, which leaves the 19 ovens of the list
NOS=[(0,2.62),(.05,2.62),(.13,2.66),(.17,2.74),(.15,2.82),(.09,2.865),(0,2.875)]; NOF=[(0,2.62),(.15,2.70),(.12,2.86),(0,2.875)]; FY=WY(2.80,1)
def topp(k,w): a,b,c,e=TP[k]; to(UP,quad,'tops',[(-w,0,2.86),(w,0,2.86),(w,2.83,2.86),(-w,2.83,2.86)],[(a,e),(b,e),(b,c),(a,c)])
def bay(q,w,hs,k): wallr('iron',FY,-w,w,.34,2.64,hs) if q else rect('iron',FY,-w+.02,w-.02,.40,2.58); run('steel',FY,-w,w,NOS if q else NOF,1e-9,1e-9); topp(k,w)
def door_(q,a,b,c,e,r=.09,hang=True,lat_=True):
    """cast door in a polished frame, hung at its foot, latch at the top"""
    ring('steel',FY,RR(a,b,c,e,r+.05) if q else R(a,b,c,e),FRM if q else FRf); a+=.11; b-=.11; c+=.11; e-=.11; fillp('iron',FY,RR(a,b,c,e,r) if q else R(a,b,c,e),.035); m=(a+b)/2; k=(b-a)*.27
    if q:
        ring('steel',FY,RR(a+.10,b-.10,c+.12,e-.10,.07),FRM2)
        if hang: [(slab('steel',FY,x-.06,x+.06,c-.02,c+(e-c)*.56,.068,.092),lon('steel',FY,x,c+(e-c)*.56,[(.10,0),(.10,.03),(0,.034)],10,.066),rod('steel',FY(x-.15,c-.02,.10),FY(x+.15,c-.02,.10),.045,7)) for x in(m-k,m+k)]
        if lat_: lon('steel',FY,m,e-.20,[(.08,0),(.08,.03),(.035,.05),(.035,.15),(0,.16)],10,.066); rod('steel',FY(m-.22,e-.20,.21),FY(m+.22,e-.20,.21),.028,6)
@pc('ov')
def _(q):
    bay(q,1.6,[(-1.16,1.16,.80,2.34)],'ov'); door_(q,-1.24,1.24,.72,2.42); slab('iron',FY,-.55,.55,.42,.64,0,.03)
    if q: lon('brass',FY,0,.53,[(.028,0),(.028,.05),(.055,.07),(.055,.10),(0,.12)],8,.03); [lon('steel',FY,x,z,[(.028,0),(.02,.014),(0,.016)],5) for x in(-1.46,1.46) for z in(.55,1.1,1.65,2.2)]
@pc('fi')
def _(q):
    bay(q,1.,[(-.50,.50,1.58,2.34),(-.62,.62,.52,1.30)],'fi'); door_(q,-.57,.57,1.50,2.42,.05,False,False); door_(q,-.69,.69,.44,1.38,.05,True,False); rect('ember',FY,-.42,.42,1.415,1.465,.004,sc=(1.5,1.5))
    lon('steel',FY,0,1.96,[(.24,0),(.24,.02),(.19,.045),(.06,.05),(.06,.10),(.045,.12),(0,.125)] if q else [(.24,0),(.2,.05),(0,.08)],14 if q else 6,.04)
    if q:
        for t in np.arange(6)*pi/3: e=np.array((cos(t),sin(t))); s=np.array((-e[1],e[0])); fillp('ember',FY,[(*(np.array((0,1.96))+e*r+s*w),) for r,w in((.10,-.016),(.175,-.03),(.175,.03),(.10,.016))],.0935)
        tube('steel',[FY(.40,1.76,.05),FY(.40,1.78,.17),FY(.40,2.14,.17),FY(.40,2.16,.05)],.022,6); [slab('steel',FY,-.55,-.36,z-.04,z+.04,.05,.08) for z in(1.72,2.20)]; slab('steel',FY,-.30,.30,.70,.84,.035,.06); lon('brass',FY,0,.77,[(.05,0),(.05,.03),(0,.04)],8,.06)
@pc('hc',far=False)
def _(q):   # hot closet bay: two sliding doors with upright handles
    bay(q,1.6,[(-1.44,1.44,.60,2.36)],'ov')
    for s in(-1,1): a,b=sorted((s*.02,s*1.48)); ring('steel',FY,R(a,b,.54,2.42),FRM if q else FRf); rect('blued',FY,a+.10,b-.10,.64,2.32,.03); q and tube('brass',[FY(s*.24,1.2,.03),FY(s*.24,1.22,.16),FY(s*.24,1.78,.16),FY(s*.24,1.80,.03)],.025,6)
@pc('bm')
def _(q):   # the forward end: bain-marie over a hot closet, for sauces, soups and vegetables
    F=WY(2.45,1); rect('iron',F,-2.8,2.8,.34,2.64); [rect('iron',WX(s*2.8,s),0,2.45,.34,2.64) for s in(-1,1)]; [run('steel',f,a,b,NOS if q else NOF,1e-9,1e-9) for f,a,b in((F,-2.8,2.8),(WX(2.8,1),0,2.45),(WX(-2.8,-1),0,2.45))]; T=lat(2.86); rect('steel',T,-2.8,2.8,0,2.45,.004)
    for x in(-1.85,0,1.85):
        ring('steel',F,RR(x-.84,x+.84,.56,2.32,.07) if q else R(x-.84,x+.84,.56,2.32),FRM if q else FRf); rect('blued',F,x-.74,x+.74,.66,2.22,.03); q and tube('brass',[F(x+.5,1.2,.03),F(x+.5,1.22,.17),F(x+.5,1.78,.17),F(x+.5,1.80,.03)],.026,6)
    ring('steel',T,R(-2.6,2.6,.22,2.28),[(0,0),(0,.07),(.05,.085),(.08,.07),(.08,.01)] if q else [(0,0),(.04,.08),(.08,.01)])
    for i,x in enumerate((-1.70,0,1.70)):
        for y in(.74,1.76):
            a,b,c,e=x-.78,x+.78,y-.45,y+.45; ring('tin',T,RR(a,b,c,e,.08) if q else R(a,b,c,e),[(0,.01),(0,.13),(.03,.16),(.26,.22)] if q else [(0,.01),(.26,.22)]); rect('tin',T,a+.26,b-.26,c+.26,e-.26,.22) if q else rect('tin',T,a+.26,b-.26,c+.26,e-.26,.22)
            if q: tube('brass',[(x-.16,y,3.07),(x-.13,y,3.19),(x+.13,y,3.19),(x+.16,y,3.07)],.02,6)
    if q: tube('lag',[(2.62,.2,2.9),(2.62,.2,4.2),(2.62,-.5,4.2)],.07,8); wheel('brass',WY(.2,1),2.62,3.6,.16,.14); lon('brass',WY(.2,1),2.62,3.6,[(.05,0),(.05,.16)],6)
def fid(x0,x1,y0,y1): box('steel',x0,x1,y0,y1,3.02,3.26)
def island(cx):
    y0,y1=-263.,-239.; F=WY(y0,-1); box('black',cx-2.62,cx+2.62,y0+.16,-236.62,0,.34,skip='-z,+z'); rect('iron',F,cx-2.8,cx+2.8,.34,2.64); [ring('steel',F,RR(a,b,.62,2.36,.10),FRM) for a,b in((cx-2.55,cx-.12),(cx+.12,cx+2.55))]; run('steel',F,cx-2.8,cx+2.8,NOS,1e-9,1e-9); sign('signs',F,cx-.98,cx+.98,2.40,2.60,.006,'wilson') if False else None
    for sx in(-1,1):
        lz('steel',[(.13,.34),(.13,2.62),(.16,2.72),(.10,2.87),(0,2.875)],(cx+sx*2.8,y0,0),10)
        for o in(2.45,.46): fid(cx+sx*o-.018,cx+sx*o+.018,y0+.16,y1-.1); [lz('steel',[(.07,0),(.07,.03),(.03,.08),(.048,.17),(.03,.24),(.05,.29),(.05,.41),(0,.45)],(cx+sx*o,y,2.86),7) for y in np.arange(y0+.18,y1,2.96)]
        for k in range(5): y=y0+.16 if k==0 else y0+k*5.2-1.; a,b=sorted((cx+sx*.46,cx+sx*2.45)); fid(a,b,y-.018,y+.018)
        for y in np.arange(y0+.6,-236.2,2.62): tube('steel',[(cx+sx*2.90,y,2.50),(cx+sx*3.24,y,2.70)],.034,6); ball('brass',(cx+sx*3.24,y,2.70),.085,n=5,m=8)
    P=RR(cx-3.24,cx+3.24,y0-.44,-235.98,.45,4); tube('steel',[(*p,2.70) for p in P+P[:1]],.055,8,cap=False)
    # the trunk that takes the heat away, white riveted plate with gratings, and the cover of the drain on each side
    dn=lambda u,v,d:(u,v,8.15-d); Y=np.linspace(-264.4,-228.7,7)
    for a,b in zip(Y,Y[1:]): rect('plate',dn,cx-1.2,cx+1.2,a,b,0,sc=(4,4)); [rect('plate',WX(cx+s*1.2,s),a,b,8.15,9.15,0,sc=(4,4)) for s in(-1,1)]; box('white',cx-1.26,cx+1.26,a-.05,a+.05,8.09,9.15)
    rect('plate',WY(Y[0],-1),cx-1.2,cx+1.2,8.15,9.15,0,sc=(4,4)); rect('plate',lat(9.15),cx-1.2,cx+1.2,Y[0],Y[-1],0,sc=(4,4))
    for y in(-255.5,-246.5,-237.5): rect('dark',dn,cx-.8,cx+.8,y-1.1,y+1.1,.004); ring('white',dn,R(cx-.92,cx+.92,y-1.22,y+1.22),[(0,0),(0,.05),(.12,.05),(.12,.004)]); [box('white',cx-.8,cx+.8,y+t-.03,y+t+.03,8.10,8.135) for t in np.arange(-.9,1.,.3)]
for cx in(-9.8,9.8):
    island(cx); put('bm',cx,-239.)
    for sx in(-1,1):
        s=0.
        for i in range(9): n,w=(('ov',3.2),('fi',2.))[i%2]; put('hc' if cx>0 and sx>0 and i==4 else n,cx,-239.-s-w/2,0,-90*sx); s+=w
# ---------------- what hangs and stands over them
@pc('rk')
def _(q):
    L,B=4.15,1.62
    for z in(6.55,7.45):
        sweep('steel',[(*p,z) for p in RR(-L,L,-B,B,.45,3 if q else 1)],[(-.02,0),(.02,0),(.02,.24),(-.02,.24),(-.02,0)],closed=True); [box('steel',-L+.08,L-.08,y-.055,y+.055,z+.03,z+.055) for y in np.linspace(-B+.2,B-.2,7 if q else 4)]
        if q: [box('steel',x-.04,x+.04,-B,B,z+.005,z+.03) for x in(-3.,0,3.)]
    for x in(-3.2,3.2):
        for y in(-B,B): box('steel',x-.05,x+.05,y-.035,y-.02 if y<0 else y+.035,6.5,H-.76)
@pc('hk')
def _(q): tube('steel',[(0,0,.05),(0,.05,.02),(0,.06,-.10),(0,.0,-.14),(0,-.04,-.09)],.011,4,cap=False); tube('steel',[(0,0,-.10),(0,0,-1.02)],.014,4,cap=False); lathe('tin',[(0,-1.20),(.09,-1.17),(.14,-1.06),(.15,-1.0)],(0,.11,0),9 if q else 5)
@pc('hs')
def _(q): tube('steel',[(0,0,.05),(0,.05,.02),(0,.06,-.10),(0,.0,-.14),(0,-.04,-.09)],.011,4,cap=False); tube('steel',[(0,0,-.10),(0,0,-.98)],.014,4,cap=False); lon('tin',WY(-.01,1),0,-1.13,[(0,0),(.17,0),(.18,.02),(.16,.02),(0,.004)],11 if q else 6)
def pan_(q,r,h,lid,long):
    s=(16 if r<.4 else 18 if r<.5 else 24) if q else 7; lathe('copper',[(0,0),(r*.92,0),(r*.985,.035),(r,.10),(r,h-.02),(r+.022,h),(r+.022,h+.022)] if q else [(0,0),(r,.03),(r,h)],(0,0,0),s)
    if lid: lathe('copper',[(r+.032,h+.015),(r+.032,h+.05),(r*.86,h+.075),(r*.80,h+.10),(r*.25,h+.135),(0,h+.14)] if q else [(r+.03,h),(0,h+.12)],(0,0,0),s); q and tube('iron',[(-.13,0,h+.12),(-.10,0,h+.24),(.10,0,h+.24),(.13,0,h+.12)],.018,5)
    else: lathe('tin',[(r+.022,h+.022),(r-.012,h+.018),(r-.018,.04),(0,.03)] if q else [(r,h),(r-.02,.04),(0,.04)],(0,0,0),s)
    if long: tube('iron',[(r-.01,0,h-.10),(r+.25,0,h-.03),(r+.75+r*.5,0,h+.12)],[.040,.026,.034],6 if q else 3); q and slab('iron',WX(r-.01,1),-.07,.07,h-.22,h-.02,0,.03)
    else: [tube('brass',[(k*(r-.01),-.13,h-.12),(k*(r+.13),-.12,h-.10),(k*(r+.13),.12,h-.10),(k*(r-.01),.13,h-.12)],.022,5 if q else 3) for k in(-1,1)]
PAN=dict(p1=(.42,.46,1,1),p2=(.30,.34,0,1),p3=(.52,.24,1,1),p4=(.56,.80,1,0),p5=(.36,.40,1,1),p6=(.68,.62,0,0))
@pc(*PAN)
def _(q,n): pan_(q,*PAN[n])
@pc('fk')
def _(q):   # fish kettle
    P=OV(1.05,.42,18 if q else 8); E_=lambda k,z:[(x*k,y*k,z) for x,y in P+P[:1]]; to(UP,grid,'copper',[E_(1.,.0),E_(1.,.48),E_(1.03,.50)] ,[[(0,0)]*(len(P)+1)]*3) if False else grid('copper',np.array([E_(.97,0),E_(1.,.04),E_(1.,.48),E_(1.03,.50),E_(1.03,.53),E_(.9,.57),E_(.3,.63)]),[[(j*.06,k*.12) for j in range(len(P)+1)] for k in range(7)]); fillp('copper',lat(.63),[(x*.3,y*.3) for x,y in P]); [tube('brass',[(k*1.02,-.14,.36),(k*1.17,-.12,.38),(k*1.17,.12,.38),(k*1.02,.14,.36)],.024,5 if q else 3) for k in(-1,1)]; tube('brass',[(-.16,0,.62),(-.12,0,.75),(.12,0,.75),(.16,0,.62)],.022,5)
@pc('ml')
def _(q): lathe('copper',[(.30,0),(.31,.03),(.27,.05),(.255,.20),(.20,.30),(.17,.42),(.10,.47),(.05,.45),(0,.40)] if q else [(.31,0),(.25,.2),(.12,.46),(0,.42)],(0,0,0),24 if q else 6,mod=(lambda a,k:1+.07*cos(6*a)*(k in(3,4,5,6))) if q else None)   # jelly mould
for cx in(-9.8,9.8):
    for y in(-246.5,-255.5):
        put('rk',cx,y,0,90)
        for sx in(-1,1):
            for i,t in enumerate(np.arange(-3.6,3.7,.9)): put('hk' if (i*7+int(y)+sx)%3 else 'hs',cx+sx*1.66,y+t,6.52,90*sx+180)
            for i,t in enumerate((-3.35,-2.2,-1.1,.05,1.15,2.3,3.4)): put(('p1','p5','p2','p1','p3','p5','p1')[(i+int(abs(y)+sx+cx))%7],cx+sx*.86,y+t,7.505,rng.uniform(-25,25)+90*sx)
            for i,t in enumerate((-3.1,-1.4,.4,1.7,3.3)): put(('ml','p2','ml','p3','ml')[(i+(sx>0)+int(abs(y)))%5],cx+sx*.90,y+t,6.605,rng.uniform(-40,40)-90*sx)
TOPS=[('p1',1.5,-1.4),('p4',1.25,-4.3),('p2',1.9,-6.6),('p1',1.6,-9.6),('p6',1.4,-12.1),('p5',1.75,-14.5),('p3',1.45,-17.1),('p1',1.7,-19.9),('p4',1.3,-22.3),('p2',2.0,-3.6),('p5',1.0,-10.6),('p2',.95,-15.6)]
USED=[(-8.3,.45,-256.3,1.2),(11.4,.45,-243.6,1.2)]+[(cx,.5,y,.4) for cx in(-9.8,9.8) for y in(-242.,-251.,-260.)]
for cx in(-9.8,9.8):
    for sx in(-1,1):
        for i,(n,o,y) in enumerate(TOPS):
            X,Y_=cx+sx*o,-239.+y+rng.uniform(-.3,.3)-.25*(sx+1); r_=PAN[n][0]+.1
            if (i*5+int(cx)+3*sx)%4 and all(math.hypot(max(abs(X-a)-b,0),max(abs(Y_-c)-d,0))>r_ for a,b,c,d in USED): USED.append((X,r_,Y_,r_)); put(n,X,Y_,2.865,rng.uniform(-35,35)+(0 if sx>0 else 180))
put('fk',-8.3,-256.3,2.865,86); put('fk',11.4,-243.6,2.865,92)
for cx in(-9.8,9.8): F=WY(-242.35+.024,1); sign('signs',F,cx+.42,cx+1.42,7.445,7.695,.012,'wilson'); slab('iron',F,cx+.40,cx+1.44,7.43,7.71,0,.010)
# ---------------- roasters and silver grills against the casing
@pc('rst')
def _(q):   # electric roaster: an upright fire behind bars, three spits before it, turned by a motor on the side
    box('iron',-2.5,2.5,0,.50,0,6.1,skip='-y'); [box('iron',*sorted((s*2.5,s*2.26)),.50,2.1,0,6.1,skip='-y') for s in(-1,1)]; box('iron',-2.26,2.26,.50,1.95,0,1.1,skip='-y,-x,+x'); quad('iron',[(-2.26,.5,5.9),(2.26,.5,5.9),(2.26,2.1,5.4),(-2.26,2.1,5.4)],[(0,0),(1.1,0),(1.1,.8),(0,.8)]); box('steel',-2.52,2.52,2.10,2.15,5.35,5.85); rect('iron',lat(6.1),-2.5,2.5,.5,2.1,0)
    rect('ember',WY(.51,1),-2.05,2.05,1.45,4.95,sc=(1.5,1.5)); [box('black',x-.04,x+.04,.56,.68,1.35,5.05) for x in np.linspace(-2.05,2.05,14 if q else 8)]; [box('black',-2.2,2.2,.66,.74,z-.04,z+.04) for z in(1.6,2.7,3.8,4.85)]
    box('tin',-2.15,2.15,.85,1.98,1.10,1.30); F=WY(1.95,1); [ring('steel',F,R(a,b,.30,.92),FRM if q else FRf) for a,b in((-2.1,-.1),(.1,2.1))]; [rect('blued',F,a+.1,b-.1,.40,.82,.03) for a,b in((-2.1,-.1),(.1,2.1))]
    for z in(2.2,3.2,4.2): tube('steel',[(-2.26,1.45,z),(2.72,1.45,z)],.036,6)
    [food('beef',q,(x,1.45,2.2),(.62,.40,.38),10,12) for x in(-1.1,1.0)]; [food('duck',q,(x,1.45,3.2),(.36,.25,.25)) for x in(-1.6,-.6,.45,1.5)]; [food('bird',q,(x,1.45,4.2),(.30,.23,.23)) for x in(-1.75,-1.,-.2,.6,1.4)]
    if q: [ball('food',(x+k*.27,1.45+.12,z-.06),(.12,.05,.05),n=4,m=6) for z,X in((3.2,(-1.6,-.6,.45,1.5)),(4.2,(-1.75,-1.,-.2,.6,1.4))) for x in X for k in(-1,1)]
    G_=WX(2.5,1)
    for z in(2.2,3.2,4.2): lon('steel',G_,1.45,z,[(.30,.10),(.30,.17),(.26,.17),(.24,.13),(.09,.13),(.09,.22),(0,.22)] if q else [(.30,.10),(.30,.17),(0,.17)],16 if q else 7)
    [box('black',2.61,2.66,1.45+s*.29-.02,1.45+s*.29+.02,1.1,4.2) for s in(-1,1)]; to(E1+(0,),lathe,'iron',[(0,-.34),(.30,-.34),(.33,-.28),(.33,.28),(.30,.34),(0,.34)],(2.86,1.45,.95),12 if q else 6); box('iron',2.5,2.95,1.1,1.8,.45,.62); slab('brass',WX(3.19,1),1.30,1.60,.86,1.04,0,.012)
@pc('grl')
def _(q):   # silver grill: sloping bars over a bed of fire
    F=WY(2.05,1); box('iron',-1.24,1.24,0,2.05,0,2.62,skip='-y,+y,+z'); wallr('iron',F,-1.24,1.24,0,2.62,[(-.95,.95,.45,1.95)]); ring('steel',F,RR(-1.02,1.02,.38,2.02,.10) if q else R(-1.02,1.02,.38,2.02),FRM if q else FRf); rect('iron',F,-.92,.92,.48,1.92,.03); rect('ember',F,-.8,.8,2.18,2.26,.004,sc=(1.5,1.5)); q and tube('steel',[F(-.3,1.62,.03),F(-.28,1.62,.18),F(.28,1.62,.18),F(.3,1.62,.03)],.028,6)
    to(UP,quad,'ember',[(-1.1,.45,3.02),(1.1,.45,3.02),(1.1,1.95,2.66),(-1.1,1.95,2.66)],[(0,0),(1.47,0),(1.47,1.03),(0,1.03)]); [add('iron',[(s*x,.3,2.6),(s*x,2.05,2.6),(s*x,2.05,2.92),(s*x,.3,3.42)],[(0,1,2,3)],[[(0,0),(.4,0),(.4,.1),(0,.3)]]) for s in(-1,1) for x in(1.24,1.12)]; [add('steel',[(s*1.12,.3,3.42),(s*1.24,.3,3.42),(s*1.24,2.05,2.92),(s*1.12,2.05,2.92)],[(0,1,2,3)],[[(0,0),(.1,0),(.1,.5),(0,.5)]]) for s in(-1,1)]
    [tube('silver',[(x,.42,3.30),(x,2.0,2.86)],.026,5 if q else 3,cap=False) for x in np.linspace(-1.02,1.02,17 if q else 9)]; [tube('steel',[(-1.12,y,z),(1.12,y,z)],.03,5) for y,z in((.45,3.26),(1.95,2.84))]; box('steel',-1.24,1.24,2.05,2.28,2.55,2.62); box('steel',-1.24,1.24,2.26,2.28,2.55,2.72)
    rect('steel',WY(.02,1),-1.24,1.24,2.6,5.3,0); box('steel',-1.24,1.24,.02,.75,5.30,5.34); box('steel',-1.24,1.24,.72,.75,5.34,5.48); [food('lamb',q,(x,y,3.42-(y-.3)*.28+.02),(.24,.15,.055),5,9) for x,y in((-.6,.9),(.1,1.35),(.65,.85))]
for x in(-7.72,7.72): put('rst',x,-229.15,0,180)
for x in(-3.80,-1.27,1.27,3.80): put('grl',x,-229.15,0,180)
[lamp(x,-231.9,3.1,26,(1.,.40,.13),.5) for x in(-7.72,7.72)]; [lamp(x,-231.0,3.9,9,(1.,.40,.13),.4) for x in(-2.5,2.5)]
# ---------------- steam: stockpots, a tilting kettle, ovens, along the after bulkhead
def feet(m,r,z,n=3): [tube(m,[(r*cos(a),r*sin(a),z),(r*1.10*cos(a),r*1.10*sin(a),z*.45),(r*1.02*cos(a),r*1.02*sin(a),0)],[.13,.075,.11],6) for a in np.arange(n)*2*pi/n+pi/2+.5]
@pc('stk')
def _(q):
    r=1.38; s=26 if q else 9; lathe('steel',[(0,.62),(r*.8,.64),(r,.80),(r+.03,.86),(r+.03,.96),(r,1.),(r,2.86),(r+.04,2.90),(r+.05,3.),(r-.02,3.04)] if q else [(0,.62),(r,.85),(r,3.02)],(0,0,0),s); lathe('steel',[(r+.06,3.03),(r+.07,3.10),(r*.93,3.17),(r*.62,3.34),(r*.25,3.43),(0,3.45)] if q else [(r+.06,3.04),(r*.6,3.34),(0,3.45)],(0,0,0),s); feet('iron',r*.86,.72); lon('brass',WY(r-.04,1),0,1.05,[(.10,0),(.10,.10),(.06,.12),(.06,.42),(0,.43)],10)
    if q: tube('brass',[(0,r+.28,1.08),(0,r+.28,.80)],.055,8); tube('brass',[(-.13,r+.28,1.22),(.13,r+.28,1.22)],.026,6); tube('steel',[(-.30,.9,3.30),(-.26,1.12,3.46),(.26,1.12,3.46),(.30,.9,3.30)],.03,6); [box('steel',*sorted((s_*(r-.02),s_*(r+.10))),-.10,.10,2.9,3.12) for s_ in(-1,1)]; lon('brass',WY(-r*.2,1),r+.32,1.9,[(.05,-.1),(.05,.16)],6)
    tube('lag',[(r+.32,-.28,1.0),(r+.32,-.28,3.6),(r+.32,-1.1,3.6)],.085,7 if q else 4); q and tube('lag',[(r-.05,-.28,1.),(r+.32,-.28,1.)],.085,7); q and wheel('brass',WY(-.28,1),r+.32,2.6,.2,.15)
@pc('tlt')
def _(q):   # tilting kettle on two frames, with hand wheel and worm
    r=1.15; s=24 if q else 9; lathe('copper',[(0,1.35),(r*.45,1.39),(r*.8,1.62),(r*.97,2.02),(r,2.4),(r,2.95),(r+.05,2.99),(r+.05,3.06)] if q else [(0,1.35),(r*.8,1.62),(r,2.4),(r,3.05)],(0,0,0),s); lathe('tin',[(r+.05,3.06),(r-.03,3.05),(r-.03,2.4),(r*.77,1.68),(0,1.41)] if q else [(r,3.05),(r*.8,1.7),(0,1.42)],(0,0,0),s); lz('food',[(r-.04,2.62),(0,2.62)],(0,0,0),s,uv=None) if False else None
    for k in(-1,1): [tube('iron',[(k*1.42,y,0),(k*1.42,y*.25,2.5)],.085,7 if q else 4) for y in(-.62,.62)]; tube('iron',[(k*1.42,-.45,.55),(k*1.42,.45,.55)],.05,5); tube('steel',[(k*1.10,0,2.55),(k*1.62,0,2.55)],.11,8 if q else 5); box('iron',k*1.42-.10,k*1.42+.10,-.2,.2,2.38,2.74)
    if q: lon('iron',WX(1.56,1),0,2.55,[(.34,0),(.34,.09),(.12,.10),(0,.12)],16); wheel('brass',WY(.62,1),1.62,2.05,.12,.26,14); tube('steel',[(1.62,-.3,2.17),(1.62,.72,2.05)],.03,6)
@pc('sto')
def _(q):   # steam oven, two tiers, doors held by crossed bars and a hand wheel
    F=WY(2.1,1); box('iron',-1.42,1.42,0,2.1,.28,5.55,skip='-y'); [box('iron',x-.12,x+.12,y-.12,y+.12,0,.28) for x in(-1.25,1.25) for y in(.2,1.92)]; [box('steel',-1.46,1.46,2.06,2.13,z-.07,z+.07) for z in(.36,2.92,5.48)]
    for z in(.62,3.18):
        slab('iron',F,-1.12,1.12,z,z+2.0,0,.16); ring('steel',F,R(-1.12,1.12,z,z+2.0),[(0,.16),(0,.20),(.12,.20),(.13,.16)]); 
        for t in(-.62,.62): m=(0,z+1.); u=np.array((cos(t),sin(t))); s=np.array((-u[1],u[0])); add('steel',[F(*(np.array(m)+u*a+s*b),d) for d in(.21,.27) for a,b in((-1.42,-.075),(1.42,-.075),(1.42,.075),(-1.42,.075))],[(4,5,6,7),(0,1,5,4),(2,3,7,6),(1,2,6,5),(3,0,4,7)],[[(0,0),(.6,0),(.6,.05),(0,.05)]]*5)
        lon('steel',F,0,z+1.,[(.16,.26),(.16,.33),(.07,.36),(.07,.56),(0,.57)],10 if q else 6); wheel('steel',F,0,z+1.,.50,.32,16 if q else 7,.028)
        if q: [lon('steel',F,x,z+y,[(.07,0),(.07,.30),(.045,.31),(.045,.36),(0,.37)],8) for x in(-1.24,1.24) for y in(.28,1.72)]; tube('brass',[F(.92,z+.12,.1),F(.92,z+.12,.32),F(.92,z-.02,.36)],.035,6)
    box('tin',-1.3,1.3,2.13,2.5,.10,.22); tube('lag',[(-1.1,.5,5.5),(-1.1,.5,8.62)],.09,8 if q else 4); q and [tube('brass',[(.85,1.62,5.52),(.85,1.62,5.74)],.035,7),lon('brass',WY(1.66,1),.85,5.90,[(0,-.09),(.19,-.09),(.19,.05),(.175,.07),(.165,.045)],18),lon('china',WY(1.66,1),.85,5.90,[(.168,.044),(0,.046)],18),slab('dark',WY(1.66,1),.842,.858,5.87,6.02,.052,.058),[rod('dark',WY(1.66,1)(.85+.122*cos(a),5.90+.122*sin(a),.052),WY(1.66,1)(.85+.152*cos(a),5.90+.152*sin(a),.052),.0045,3) for a in np.linspace(-.7,pi+.7,9)]]
for x in(-4.05,-.55,2.95): put('stk',x,-271.95,0,0)
put('tlt',6.55,-271.9,0,0); [put('sto',x,YA,0,0) for x in(9.85,12.95,16.05)]
tube('lag',[(-6.2,YA+.35,8.62),(18.6,YA+.35,8.62)],.12,8); [tube('lag',[(x,YA+.35,8.62),(x,YA+.35,3.6)],.085,7) for x in(-5.75,-2.25,1.25)]
# ---------------- tables, dressers, sinks
def cup(F,x,z,d): lon('brass',F,x,z,[(.115,0),(.11,.045),(.06,.075),(0,.08)],8,d)
TB=dict(tb=(8.,3.2),ts=(8.,2.6),tw=(6.,2.4))
@pc(*TB)
def _(q,n):
    L,D=TB[n]; l,d=L/2,D/2; box('scrub',-l,l,-d,d,2.66,2.86,grain='x')
    for s in(-1,1):
        F=WY(s*(d-.14),s); rect('teak',F,-l+.14,l-.14,2.14,2.66); [slab('teak',F,x-.88,x+.88,2.22,2.58,0,.035) for x in np.arange(-(L-2)/2+.0,(L-2)/2+.1,2.0)] if q else None; [cup(F,x,2.42,.035) for x in np.arange(-(L-2)/2,(L-2)/2+.1,2.0)] if q else None; rect('teak',WX(s*(l-.14),s),-d+.14,d-.14,2.14,2.66)
        for x in((-l+.30,0,l-.30) if L>7 else(-l+.3,l-.3)): box('teak',x-.13,x+.13,s*(d-.30)-.13,s*(d-.30)+.13,0,2.20,skip='-z,+z')
    for y in np.linspace(-d+.42,d-.42,5 if q else 3): box('scrub',-l+.25,l-.25,y-.22,y+.22,.58,.66,grain='x')
@pc('dr')
def _(q):   # dresser: cupboards and drawers of teak, sycamore top, two shelves with a bar in front of what stands on them
    F=WY(1.62,1); w=2.6; box('teak',-w,w,0,1.62,.30,2.90,skip='-y,+y,-z'); box('black',-w+.1,w-.1,.05,1.45,0,.30,skip='-y,-z,+z'); rect('teak',F,-w,w,.30,2.90); box('scrub',-w-.05,w+.05,0,1.75,2.90,3.04,skip='-y',grain='x'); rect('teak',WY(.03,1),-w,w,3.04,6.75)
    for i in range(3):
        a=-w+.08+i*1.70; b=a+1.62; slab('teak',F,a,b,2.38,2.82,0,.04); cup(F,(a+b)/2,2.62,.04) if q else None
        if q: ring('teak',F,R(a,b,.40,2.30),[(0,0),(0,.05),(.20,.05),(.22,.02)]); rect('teak',F,a+.22,b-.22,.62,2.08,.02,turn=True); lon('brass',F,b-.12,1.4,[(.02,.05),(.02,.10),(.045,.12),(.045,.15),(0,.17)],7)
        else: slab('teak',F,a,b,.40,2.30,0,.05)
    for z in(4.25,5.45,6.70): box('teak',*((-w+.1,w-.1) if z<6.6 else(-w-.04,w+.04)),.03,1.0 if z<6.6 else 1.05,z,z+.08,skip='-y,-x,+x' if z<6.6 else '-y',grain='x')
    [box('teak',*sorted((s*w,s*(w-.10))),.03,1.0,3.04,6.70,skip='-y,-z') for s in(-1,1)]; [box('teak',-w+.1,w-.1,.95,1.0,z,z+.10,grain='x') for z in(4.60,5.80)]; q and [tube('brass',[(x,.98,4.25),(x,1.0,4.16),(x,1.06,4.10),(x,1.10,4.17)],.013,4) for x in np.arange(-2.3,2.4,.46)]
@pc('sn')
def _(q):   # double sink of teak lined with lead, taps on the wall, draining board
    w=2.6; F=WY(1.95,1); box('teak',-w,w,0,1.95,1.62,2.92,skip='-y,+z'); [box('teak',x-.12,x+.12,y-.12,y+.12,0,1.62,skip='-z,+z') for x in(-w+.15,0,w-.15) for y in(.2,1.75)]; T=lat(2.92); hs=[(-w+.15,-.95,.25,1.75),(-.75,.90,.25,1.75)]; wallr('teak',T,-w,w,0,1.95,hs)
    for a,b,c,e in hs: [rect('zinc',f,u0,u1,1.90,2.92) for f,u0,u1 in((WY(c,1),a,b),(WY(e,-1),a,b),(WX(a,1),c,e),(WX(b,-1),c,e))]; rect('zinc',lat(1.90),a,b,c,e); rect('water',lat(2.45),a,b,c,e) if q else None
    [box('teak',1.05+i*.21,1.13+i*.21,.2,1.8,2.92,2.96) for i in range(7)] if q else None
    for x in(-1.65,.1):
        for k,s in enumerate((-.24,.24)): tube('brass',[(x+s,.02,3.95),(x+s,.42,3.95),(x+s,.55,3.88),(x+s,.55,3.72)],.045,7 if q else 4); q and [lz('brass',[(.055,0),(.055,.12),(.02,.14),(.02,.22)],(x+s,.36,3.96),7),tube('brass',[(x+s-.12,.36,4.17),(x+s+.12,.36,4.17)],.022,5)]
    tube('lag',[(-2.2,.10,3.95),(1.0,.10,3.95)],.06,6)
mat('zinc',(.40,.41,.41),.38,.75,web=G('metal')); mat('water',(.20,.24,.24),.05,web=G('glass'))
@pc('hcl')
def _(q):   # hot closet for plates and dishes, steam-heated
    F=WY(1.95,1); w=2.6; box('iron',-w,w,0,1.95,.22,2.95,skip='-y,+y'); rect('iron',F,-w,w,.22,2.95); box('steel',-w-.05,w+.05,0,2.02,2.95,3.02,skip='-y'); [lz('steel',[(.09,0),(.09,.22)],(x,y,0),8) for x in(-w+.2,w-.2) for y in(.3,1.7)]
    for s in(-1,0,1): x=s*1.70; ring('steel',F,RR(x-.80,x+.80,.45,2.72,.08) if q else R(x-.80,x+.80,.45,2.72),FRM if q else FRf); rect('blued',F,x-.70,x+.70,.55,2.62,.03); q and tube('brass',[F(x+.5,1.35,.03),F(x+.5,1.37,.16),F(x+.5,1.95,.16),F(x+.5,1.97,.03)],.026,6)
    box('steel',-w,w,.03,1.0,4.55,4.60,skip='-y'); [tube('steel',[(x,.95,3.02),(x,.95,4.55)],.045,6) for x in(-w+.1,w-.1)]; tube('lag',[(w-.35,.14,3.02),(w-.35,.14,8.7)],.075,7 if q else 4); q and wheel('brass',WY(.14,1),w-.35,5.6,.18,.14)
def ovs(m,L,a,b,n=20,c=(0.,0.),u=0.):   # oval ware: outlines (scale, height) one above the other
    P=OV(a,b,n); P=P+P[:1]; grid(m,[[(c[0]+(x*cos(u)-y*sin(u))*k,c[1]+(x*sin(u)+y*cos(u))*k,z) for x,y in P] for k,z in L],[[(j*.07,i*.1) for j in range(n+1)] for i in range(len(L))])
mat('marb',(.66,.64,.60),.22,tex='c_marble.jpg',bakecol=(.70,.665,.625),web=G('stone'))
@pc('slc')
def _(q):   # hand slicer with its flywheel, for ham and cold meat
    box('enam',-.95,.95,-.55,.55,0,.15); box('enam',-.30,.34,-.42,.10,.15,1.10); slab('red',WY(.55,1),-.95,.95,.03,.12,0,.006); sign('signs',WY(.10,1),-.29,.33,.86,1.02,.004,'slicer'); box('steel',-.90,.30,.14,.52,.42,.47); food('lamb',q,(-.38,.32,.74),(.44,.20,.26),8,10); lon('steel',WX(.36,1),.20,.72,[(0,0),(.50,.0),(.52,.02),(.50,.035),(.16,.05),(.14,.08),(0,.085)],28 if q else 9)
    wheel('red',WX(.98,1),-.12,.86,0.,.66,22 if q else 9,.036,6); tube('steel',[(.36,-.12,.86),(1.04,-.12,.86)],.045,7); tube('teak',[(1.0,.30,1.36),(1.30,.30,1.36)],.05,7)
@pc('mnc')
def _(q):   # electric mincer
    box('iron',-.75,1.35,-.35,.35,0,.12); to((1,0,0),lathe,'iron',[(0,-.55),(.24,-.55),(.26,-.5),(.26,.45),(0,.45)],(.0,0,.72),14 if q else 7) if False else tube('tin',[(-.62,0,.72),(.35,0,.72)],.25,14 if q else 7); tube('tin',[(-.72,0,.72),(-.60,0,.72)],.33,14 if q else 7); lathe('tin',[(.16,.92),(.18,1.25),(.46,1.55),(.48,1.58),(.44,1.57),(.15,1.24),(.13,.95)],(-.1,0,0),16 if q else 7); box('iron',-.25,.25,-.2,.2,.12,.5); tube('iron',[(.55,0,.60),(1.30,0,.60)],.34,14 if q else 7); box('iron',.5,1.35,-.3,.3,.12,.35); slab('brass',WY(.35,1),.78,1.08,.52,.70,0,.006)
    if q: tube('black',[(.35,0,.72),(.60,0,.66)],.07,7); lathe('enam',[(0,0),(.34,0),(.42,.16),(.44,.17),(.40,.17),(.32,.03),(0,.03)],(-.95,0,.0),16); food('jelly',q,(-.95,0,.12),(.30,.30,.13))
@pc('mix')
def _(q):   # whisking machine
    box('iron',-.62,.62,-.75,.75,0,.18); box('iron',-.22,.22,-.72,-.32,.18,4.9); box('iron',-.16,.16,-.35,.42,4.15,4.62); tube('iron',[(-.60,-.52,4.95),(.60,-.52,4.95)],.30,12 if q else 6); lon('iron',WX(.60,1),-.52,4.95,[(.42,0),(.42,.10),(.08,.11),(.08,.02)],14 if q else 7); [box('iron',s*.70-.05,s*.70+.05,-.40,.30,2.55,2.67) for s in(-1,1)]; box('iron',-.75,.75,-.45,-.32,2.52,2.70)
    lathe('copper',[(0,1.62),(.30,1.65),(.58,1.92),(.68,2.35),(.70,2.78),(.74,2.80),(.74,2.83)],(0,.22,0),20 if q else 8); lathe('tin',[(.74,2.83),(.67,2.80),(.65,2.35),(.55,1.95),(.28,1.69),(0,1.66)],(0,.22,0),20 if q else 8); tube('steel',[(0,.22,4.2),(0,.22,3.0)],.05,7)
    if q: [tube('steel',[(0,.22,3.05),(.26*cos(a),.22+.26*sin(a),2.55),(.22*cos(a),.22+.22*sin(a),2.05),(0,.22,1.86)],.010,4,cap=False) for a in np.arange(8)*pi/4]; slab('brass',WY(-.32,1),-.14,.14,3.3,3.55,0,.01); wheel('steel',WX(.22,1),-.5,3.0,.25,.24)
@pc('frz')
def _(q):   # ice cream freezer: the can turns in a tub of ice and salt
    s=22 if q else 8; lathe('teak',[(0,.0),(.80,0),(.94,1.9),(.86,1.9),(.84,1.75),(0,1.75)],(0,0,0),s); [lathe('brass',[(.80+.0737*z+.004,z),(.80+.0737*z+.018,z+.01),(.80+.0737*(z+.12)+.018,z+.11),(.80+.0737*(z+.12)+.004,z+.12)],(0,0,0),s) for z in(.25,.95,1.6)]; lathe('tin',[(.52,1.75),(.52,2.15),(.56,2.17),(.56,2.24),(.12,2.30),(.12,2.5),(0,2.5)],(0,0,0),s); box('iron',-1.0,1.0,-.10,.10,2.42,2.60); [box('iron',k*1.0-.06,k*1.0+.06,-.12,.12,0,2.6) for k in(-1,1)]; lon('iron',WY(.12,1),0,2.51,[(.30,0),(.30,.09),(.06,.10),(.06,.22),(0,.22)],16 if q else 7); tube('iron',[(.40,-.05,2.85),(1.02,-.05,2.85)],.24,12 if q else 6)
@pc('tri')
def _(q):   # triturating machine: a marble mortar with a pestle driven from above, for purees
    s=20 if q else 8; box('iron',-.70,.70,-.72,.70,0,.16); lathe('iron',[(.46,.16),(.40,.6),(.44,1.35),(.60,1.45),(.60,1.52),(0,1.52)],(0,.12,0),s); lathe('marb',[(0,1.52),(.46,1.52),(.62,1.85),(.68,2.36),(.66,2.40),(.56,2.40),(.50,2.0),(.26,1.72),(0,1.70)],(0,.12,0),s); box('iron',-.15,.15,-.70,-.46,.16,4.3); box('iron',-.12,.12,-.6,.24,3.85,4.15); tube('steel',[(0,.12,4.2),(0,.12,2.7)],.045,7); lathe('teak',[(0,1.78),(.17,1.84),(.19,2.1),(.12,2.3),(.10,2.75),(0,2.75)],(0,.12,0),12 if q else 6); lon('iron',WX(.15,1),-.58,4.0,[(.42,0),(.42,.10),(.06,.11),(0,.11)],16 if q else 7)
@pc('blk')
def _(q):   # chopping block of beech, end grain up, bound with iron
    lathe('scrub',[(0,.62),(.98,.62),(1.02,.7),(1.02,2.42),(.97,2.50),(0,2.47)],(0,0,0),26 if q else 9,uv=None) if False else lathe('scrub',[(0,.62),(.98,.62),(1.02,.7),(1.02,2.42),(.97,2.50),(0,2.47)],(0,0,0),26 if q else 9); [lathe('iron',[(1.025,z),(1.04,z+.01),(1.04,z+.13),(1.025,z+.14)],(0,0,0),26 if q else 9) for z in(.9,2.0)]; [box('teak',.62*cos(a)-.13,.62*cos(a)+.13,.62*sin(a)-.13,.62*sin(a)+.13,0,.64,skip='-z,+z') for a in(pi/2,pi/2+2.094,pi/2+4.189)]
    if q: add('steel',[(-.55,.1,2.49),(.05,-.12,2.49),(.12,.10,2.49),(-.46,.32,2.49),(-.55,.1,2.53),(.05,-.12,2.53),(.12,.10,2.50),(-.46,.32,2.50)],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(3,0,4,7),(2,3,7,6)],[[(0,0),(.15,0),(.15,.05),(0,.05)]]*5); tube('teak',[(.05,-.02,2.53),(.58,-.22,2.55)],[.04,.05],7); food('jelly',q,(.25,.45,2.62),(.36,.24,.17),8,10)
# ---------------- pantry pieces
@pc('prs')
def _(q):   # hot press and carving table: polished iron panels, bright top, dishes let into it, steam inside
    w,d=4.,1.4; [lz('steel',[(.13,0),(.13,.12),(.09,.18),(.09,2.70),(.13,2.78),(.13,2.86)],(sx*(w-.13),sy*(d-.13),0),10 if q else 5) for sx in(-1,1) for sy in(-1,1)]; box('steel',-w-.03,w+.03,-d-.03,d+.03,2.86,2.96)
    for s in(-1,1):
        F=WY(s*(d-.12),s); rect('iron',F,-w+.13,w-.13,.25,2.86); rect('iron',WX(s*(w-.12),s),-d+.13,d-.13,.25,2.86)
        for k in range(4): a=-w+.26+k*1.88; ring('steel',F,RR(a,a+1.80,.40,2.72,.07) if q else R(a,a+1.80,.40,2.72),FRM if q else FRf); rect('blued',F,a+.1,a+1.70,.50,2.62,.03); q and tube('brass',[F(a+(1.50 if k%2==0 else .30),y_,z_) for y_,z_ in((1.3,.03),(1.32,.16),(1.86,.16),(1.88,.03))],.024,6)
    n=36 if q else 8
    for x,y in((-2.55,.0),(2.55,.0)): ovs('tin',[(1.10,2.962),(1.10,3.0),(1.03,3.02),(1.0,2.985)],1.05,.78,n,(x,y)); ovs('silver',[(1.,2.985),(1.,3.06),(.93,3.30),(.76,3.52),(.45,3.68),(.0,3.74)],1.02,.75,n,(x,y)); q and tube('silver',[(x-.20,y,3.68),(x-.17,y,3.86),(x+.17,y,3.86),(x+.20,y,3.68)],.028,6)
    for x in(-.85,0,.85):
        for y in(-.62,.62): lathe('tin',[(.40,2.96),(.40,3.02),(.36,3.05),(.34,3.08),(.12,3.18),(0,3.19)],(x*1.02,y,0),n,); q and lz('steel',[(.02,3.18),(.05,3.26),(0,3.30)],(x*1.02,y,0),7)
@pc('hp')
def _(q):   # plate warmer under the serving windows
    w=3.74; F=WY(2.05,1); rect('iron',F,-w,w,.25,2.92); box('black',-w,w,.1,1.95,0,.25,skip='-y,-z,+z'); [rect('iron',WX(s*w,s),0,2.05,.25,2.92) for s in(-1,1)]; box('steel',-w,w,0,2.20,2.92,3.02,skip='-y')
    for k in range(4): a=-w+.05+k*1.86; ring('steel',F,RR(a,a+1.78,.42,2.76,.07) if q else R(a,a+1.78,.42,2.76),FRM if q else FRf); rect('blued',F,a+.1,a+1.68,.52,2.66,.03); q and tube('brass',[F(a+(1.48 if k%2==0 else .30),y_,z_) for y_,z_ in((1.3,.03),(1.32,.16),(1.86,.16),(1.88,.03))],.024,6)
@pc('urn')
def _(q):   # coffee, hot water and milk
    F=WY(1.62,1); w=2.6; box('teak',-w,w,0,1.62,.25,2.62,skip='-y,+y,-z'); rect('teak',F,-w,w,.25,2.62); box('steel',-w-.04,w+.04,0,1.75,2.62,2.70,skip='-y'); box('steel',-2.3,2.3,1.75,2.15,2.40,2.45); s=24 if q else 9
    for k in range(4): a=-w+.08+k*1.28; ring('teak',F,R(a,a+1.20,.38,2.48),[(0,0),(0,.05),(.18,.05),(.20,.02)] if q else [(0,0),(.05,.05)]); q and lon('brass',F,a+(1.08 if k%2==0 else .12),1.5,[(.02,.05),(.045,.10),(.045,.13),(0,.15)],7)
    for x,r,h in((-1.72,.52,1.75),(0,.62,2.25),(1.72,.52,1.75)):
        z=3.10; lathe('silver',[(0,z),(r*.80,z+.02),(r*.97,z+.18),(r,z+.4),(r,z+h-.25),(r+.03,z+h-.2),(r+.03,z+h-.12),(r*.9,z+h-.03),(r*.62,z+h+.16),(r*.25,z+h+.26),(.05,z+h+.28),(.05,z+h+.34),(.08,z+h+.42),(0,z+h+.47)] if q else [(0,z),(r,z+.3),(r,z+h-.2),(r*.6,z+h+.15),(0,z+h+.45)],(x,.82,0),s); [tube('silver',[(x+r*.7*cos(a),.82+r*.7*sin(a),z+.08),(x+r*1.0*cos(a),.82+r*1.0*sin(a),z-.1),(x+r*.85*cos(a),.82+r*.85*sin(a),2.70)],[.035,.045,.05],6) for a in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
        tube('silver',[(x,.82+r-.03,z+.30),(x,.82+r+.30,z+.30)],.045,7); q and [tube('silver',[(x,.82+r+.26,z+.30),(x,.82+r+.26,z+.12)],.032,6),tube('teak',[(x-.10,.82+r+.22,z+.42),(x+.10,.82+r+.22,z+.42)],.026,6),tube('glass',[(x+.22,.82+r*.93,z+.35),(x+.22,.82+r*.93,z+h-.35)],.018,5)]
    tube('lag',[(-w+.2,.12,3.4),(w-.2,.12,3.4)],.06,6); tube('lag',[(w-.2,.12,3.4),(w-.2,.12,8.7)],.06,6)
@pc('ice')
def _(q):   # cold cupboard
    F=WY(1.95,1); w=2.6; box('teak',-w,w,0,1.95,.2,6.6,skip='-y,+y,-z'); rect('teak',F,-w,w,.2,6.6); box('teak',-w-.08,w+.08,0,2.08,6.6,6.75,skip='-y')
    for x in(-1.28,1.28):
        for z0,z1 in((.42,3.1),(3.35,6.4)):
            slab('teak',F,x-1.14,x+1.14,z0,z1,0,.12); q and ring('teak',F,R(x-.90,x+.90,z0+.24,z1-.24),[(0,.12),(.04,.15),(.09,.125)]); k=-1 if x>0 else 1; slab('brass',F,x+k*.98-.07,x+k*.98+.07,(z0+z1)/2-.22,(z0+z1)/2+.22,.12,.15); q and [tube('brass',[F(x+k*1.05,(z0+z1)/2,.15),F(x+k*.95,(z0+z1)/2,.26),F(x+k*.62,(z0+z1)/2,.24)],.032,6)]+[slab('brass',F,*sorted((x-k*1.16,x-k*.66)),z-.07,z+.07,.12,.145) for z in(z0+.35,z1-.35)]
@pc('lok')
def _(q):   # lockers
    F=WY(1.5,1); box('joi',-2.6,2.6,0,1.5,.1,6.4,skip='-y,+y'); rect('joi',F,-2.6,2.6,.1,6.4)
    for k in range(4): a=-2.55+k*1.28; slab('joi',F,a,a+1.24,.2,6.3,0,.045); q and [lon('brass',F,a+1.10,3.4,[(.03,.045),(.03,.08),(.05,.10),(0,.13)],7)]+[slab('dark',F,a+.35,a+.89,z,z+.04,.045,.047) for z in(5.6,5.7,5.8)]
@pc('prk')
def _(q):   # plate rack on the wall over the sinks: upright bars, plates on edge
    [box('teak',-2.6,2.6,y0,y1,z,z+.06,grain='x') for z in(4.62,5.62) for y0,y1 in((.03,.14),(.42,.53),(.80,.91))]; [box('teak',*sorted((s*2.6,s*2.52)),.0,.92,4.5,6.62) for s in(-1,1)]; [box('teak',-2.6,2.6,y0,y1,6.52,6.60,grain='x') for y0,y1 in((.03,.14),(.80,.91))]
    if q: [tube('scrub',[(x,.86,z),(x,.86,z+.98)],.022,5,cap=False) for z in(4.66,5.60) for x in np.arange(-2.4,2.5,.30)]
    for z,o in((4.68,0),(5.68,1)):
        for i,x in enumerate(np.arange(-2.25,2.3,.30 if q else .6)):
            if (i*3+o)%11: lon('china',lambda u,v,d,x=x:(x+d-.10*(v-z),u,v),.47,z+.42,[(0,.0),(.24,.0),(.41,.045),(.41,.06),(.24,.02),(0,.02)] if q else [(0,0),(.41,.05),(0,.02)],14 if q else 6)
@pc('cr')
def _(q):   # wooden rack under the deck, hung with cups and jugs
    z=7.0; [box('teak',-4.,4.,y-.05,y+.05,z,z+.09,grain='x') for y in(-1.1,-.55,0,.55,1.1)]; [box('teak',x-.05,x+.05,-1.15,1.15,z+.09,z+.16) for x in(-3.9,-1.3,1.3,3.9)]; [tube('brass',[(x,y,z),(x,y,H-.74)],.028,6 if q else 4,cap=False) for x in(-3.9,-1.3,1.3,3.9) for y in(-1.1,1.1)]
    for i,x in enumerate(np.arange(-3.7,3.8,.44)):
        for y in(-1.1,-.0,1.1):
            j=(i+int(y*3))%6==0; r,h=(.17,.44) if j else (.13,.22); zz=z-.10-h; lathe('china',[(0,zz),(r*.6,zz),(r*.95,zz+h*.45),(r,zz+h),(r-.012,zz+h),(r*.55,zz+.03),(0,zz+.03)] if q else [(0,zz),(r*.7,zz),(r,zz+h),(0,zz+h*.6)],(x,y,0),9 if q else 4); q and [tube('china',[(x+r*.9,y,zz+h*.8),(x+r+.09,y,zz+h*.75),(x+r*.8,y,zz+h*.25)],.016,4,cap=False),tube('brass',[(x+r+.05,y,z),(x+r+.10,y,z-.12),(x+r+.05,y,z-.2)],.010,3,cap=False)]
def plate_(m,q,r,c=(0.,0.,0.),n=20):
    t=np.linspace(0,2*pi,(n if q else 8)+1); L=[(r,.062),(r*.985,.066),(r*.70,.026),(r*.64,.014),(0,.014)] if q else [(r,.06),(r*.66,.014),(0,.014)]; to(UP,grid,m,[[(c[0]+k*cos(a),c[1]+k*sin(a),c[2]+z) for k,z in L] for a in t],[[(.5+.5*k/r*cos(a),.5+.5*k/r*sin(a)) for k,z in L] for a in t])
@pc('st1','st2','sm2')
def _(q,n):   # stacks of plates: first class (Crown pattern), second class (Delft), small second class
    r,m,k=dict(st1=(.41,'pl1',8),st2=(.41,'pl2',9),sm2=(.29,'pl2',7))[n]; s=18 if q else 8; h=.036*(k-1); lathe('china',[(0,0),(r*.6,0),(r-.006,.024)],(0,0,0),s); lathe('rims',[(r-.006,.024),(r-.006,h+.058)],(0,0,0),s); plate_(m,q,r,(0,0,h+.002),18)
@pc('dc')
def _(q): ovs('silver',[(1.02,0),(1.02,.03),(1.,.05),(.96,.20),(.84,.38),(.60,.52),(.30,.58),(0,.60)] if q else [(1.,0),(.9,.3),(.5,.54),(0,.6)],.62,.43,24 if q else 8); tube('silver',[(-.17,0,.55),(-.14,0,.72),(.14,0,.72),(.17,0,.55)],.024,6 if q else 3)   # dish cover
@pc('bas')
def _(q): lathe('enam',[(0,0),(.40,0),(.62,.34),(.68,.36),(.68,.375),(.60,.36),(.38,.03),(0,.03)] if q else [(0,0),(.4,0),(.68,.37),(.38,.04),(0,.04)],(0,0,0),22 if q else 8); q and lathe('navy',[(.665,.352),(.69,.36),(.69,.38),(.665,.384)],(0,0,0),22)
@pc('jug')
def _(q): lathe('enam',[(0,0),(.26,0),(.28,.04),(.24,.55),(.19,.80),(.21,.92),(.20,.92),(.17,.80),(.22,.5),(.24,.05),(0,.03)] if q else [(0,0),(.27,.02),(.2,.9),(.17,.8),(0,.1)],(0,0,0),16 if q else 6); tube('enam',[(.20,0,.84),(.42,0,.78),(.42,0,.40),(.25,0,.28)],.028,6 if q else 3)
def dish(q,a=.92,b=.58): ovs('silver',[(0,.03),(.72,.03),(.80,.06),(1.,.10),(1.,.12),(.80,.09),(.72,.055),(0,.055)] if q else [(0,.03),(1.,.11),(.7,.06),(0,.06)],a,b,24 if q else 8)
def bowl(q): lathe('enam',[(0,0),(.32,0),(.50,.18),(.56,.40),(.58,.41),(.54,.40),(.47,.20),(.30,.03),(0,.03)] if q else [(0,0),(.35,0),(.56,.4),(.3,.05),(0,.05)],(0,0,0),20 if q else 8); q and lathe('navy',[(.56,.392),(.59,.40),(.59,.418),(.56,.425)],(0,0,0),20)
@pc('f1')
def _(q): dish(q,1.15,.62); [food('lamb',q,(x,y,.28),(.46,.21,.20),10,12) for x,y in((-.42,-.12),(.44,.14))]; [tube('china',[(x+k*.36,y,.27),(x+k*.72,y+.04,.30)],[.05,.035],6) for x,y,k in((-.42,-.12,-1),(.44,.14,1))]
@pc('f2')
def _(q): dish(q,1.0,.68); food('bird',q,(0,0,.44),(.54,.40,.38),12,14); [food('bird',q,(x,y,.40),(.34,.12,.12),6,8) for x,y in((.34,.30),(.34,-.30))]; [food('green',q,(cos(a)*.78,sin(a)*.50,.13),(.13,.09,.06),4,6) for a in np.arange(9)*.7]
@pc('f3')
def _(q): bowl(q); food('peas',q,(0,0,.30),(.49,.49,.16),8,14)
@pc('f4')
def _(q): bowl(q); r=np.random.default_rng(5); [food('potato',q,(x,y,z),(.115,.10,.09),5,7) for x,y,z in[(.30*cos(a)*k,.30*sin(a)*k,.34+.06*(1.2-k)) for k in(1.15,.55,.0) for a in np.arange(max(1,int(9*k)))*2*pi/max(1,int(9*k))]]
@pc('f5')
def _(q): box('scrub',-1.0,1.0,-.45,.45,0,.09,grain='x'); [(food('slate',q,(-.05,y,.19),(.62,.15,.11),10,10),add('food',[(.52,y,.16),(.84,y-.15,.17),(.78,y,.17),(.84,y+.15,.17)],[(0,1,2),(0,2,3)],[[(.80,.10)]*3]*2)) for y in(-.22,.16)]
@pc('f6')
def _(q): lathe('silver',[(0,0),(.50,.02),(.54,.05),(.50,.045),(0,.03)],(0,0,0),20 if q else 8); lathe('jel',[(0,.04),(.36,.04),(.34,.20),(.27,.27),(.24,.40),(.15,.47),(.13,.56),(0,.58)] if q else [(0,.04),(.36,.04),(.25,.35),(0,.57)],(0,0,0),30 if q else 7,mod=(lambda a,k:1+.06*cos(10*a)*(k in(2,3,4,5))) if q else None)
@pc('f7')
def _(q): box('steel',-1.0,1.0,-.62,.62,0,.05); [food('crust',q,(x,y,.20),(.27,.145,.16),7,10) for x in(-.66,0,.66) for y in(-.32,0,.32)]
@pc('f8')
def _(q): dish(q,.95,.55); [(food('pud',q,(x,0,.29),(.27,.27,.24),8,12),q and food('green',q,(x,0,.54),(.07,.04,.03),3,5)) for x in(-.52,.02,.56)]
@pc('f9')
def _(q): bowl(q); food('rice',q,(0,0,.32),(.48,.48,.20),8,14)
mat('jel',(.13,.010,.008),.08,web=G('glass'))
@pc('brd')
def _(q): box('scrub',-.75,.75,-.42,.42,0,.08,grain='x'); add('steel',[(-.5,.02,.084),(.12,.10,.084),(.12,.18,.084),(-.42,.14,.084)],[(0,1,2,3)],[[(0,0),(.15,0),(.15,.03),(0,.03)]]); tube('teak',[(.12,.14,.10),(.52,.20,.10)],[.03,.038],6)
@pc('scl')
def _(q): box('iron',-.62,.62,-.30,.30,0,.10); tube('iron',[(0,0,.1),(0,0,.52)],.07,7); box('brass',-.62,.62,-.03,.03,.50,.57); [lathe('brass',[(0,.62),(.18,.62),(.32,.70),(.33,.71),(.30,.70),(.17,.64),(0,.64)],(k*.55,0,0),16 if q else 7) for k in(-1,1)]; q and [cyl('brass',(.55+x,y,.64),r,h,10) for x,y,r,h in((-.06,.05,.08,.15),(.09,-.03,.06,.11),(.05,.10,.045,.08))]
@pc('twl',far=False)
def _(q):   # a cloth over the rail of the range
    P=[(-.075,-1.0),(-.072,-.6),(-.068,-.2),(-.062,.0),(-.04,.052),(0,.068),(.04,.052),(.062,.0),(.07,-.3),(.075,-.75),(.08,-1.25)]; U=np.linspace(-.62,.62,15); grid('linen',[[(u*(1-.04*abs(z)),y+(.030*sin(u*9.)+.016*sin(u*21+1))*min(1.,abs(min(z,0.))*1.6)*(1 if y>0 else -1),z) for y,z in P] for u in U],[[(u/2,z/2+(.0 if y<0 else .5)) for y,z in P] for u in U])
@pc('phn')
def _(q):   # Graham's telephone: drawn from the usual wall sets of the time
    F=WY(0,1); slab('teak',F,-.40,.40,4.30,5.72,0,.07); slab('teak',F,-.32,.32,4.50,5.10,.07,.34); [lon('brass',F,x,5.46,[(.15,.12),(.14,.16),(.09,.20),(0,.21)],14 if q else 7) for x in(-.17,.17)]; lon('ebon',F,0,4.95,[(.05,.34),(.04,.46),(.045,.50),(.15,.62),(.14,.62),(.03,.50),(0,.50)],14 if q else 7); tube('ebon',[(-.46,.17,4.55),(-.46,.17,5.12)],[.055,.048],8); lz('ebon',[(.048,5.12),(.11,5.22),(.11,5.25),(0,5.25)],(-.46,.17,0),10); q and [tube('brass',[(-.38,.12,5.04),(-.46,.26,5.04)],.018,4),tube('navy',[(-.46,.17,4.55),(-.44,.18,4.2),(-.30,.17,4.12),(-.20,.16,4.3),(-.18,.15,4.5)],.016,4)]
mat('ebon',(.012,.011,.011),.28,web=G('varnish'))
@pc('swt',far=False)
def _(q): lon('brass',WY(0,1),0,5.05,[(.13,0),(.13,.05),(.10,.09),(.03,.10),(.03,.14),(0,.145)],12); tube('white',[(0,.06,5.18),(0,.06,H-.1)],.035,5,cap=False)
@pc('hos',far=True)
def _(q):   # fire hose on its hook, valve above
    F=WY(0,1); n=26 if q else 10; [tube('hose',[(.50*r_*sin(a),.12+.10*k,4.35+.95*r_*cos(a)) for a in np.linspace(0,2*pi,n)],.055,6 if q else 4,cap=False) for k,r_ in((0,1.),(1,.94),(2,.86),(1,.80))]; slab('teak',F,-.16,.16,5.0,5.5,0,.44); tube('brass',[(.0,.45,3.35),(.10,.45,2.55)],[.07,.035],8); lon('brass',F,.75,6.0,[(.12,0),(.12,.25),(.09,.28),(.09,.45),(0,.46)],10); wheel('red',WX(.75,1),.62,6.0,.0,.22); tube('white',[(.75,.18,6.1),(.75,.18,H-.1)],.08,7)
@pc('pil')
def _(q): lathe('white',[(.27,.46),(.27,8.85),(.40,9.12),(.40,9.2)],(0,0,0),16 if q else 8); lathe('cove',[(.42,0),(.42,.08),(.33,.13),(.285,.20),(.285,.46),(.27,.47)],(0,0,0),16 if q else 8)
@pc('pir')
def _(q): lathe('white',[(.27,2.95),(.27,8.15)],(0,0,0),16 if q else 8); lathe('steel',[(.38,2.86),(.38,2.92),(.29,2.98),(.29,3.05)],(0,0,0),16 if q else 8)
@pc('grt')
def _(q): rect('dark',lat(.004),-.4285,.4285,-.52,.52,.0); [box('black',x-.035,x+.035,-.55,.55,.004,.022,skip='-z') for x in np.linspace(-.5,.5,8)]; ring('black',lat(0.),R(-.62,.62,-.62,.62),[(0,0),(.0,.02),(.08,.02),(.08,.004)])
def lamp_(q):   # white tube from the deck, china holder, bare globe: as in the pantry of the Olympic
    GRP[0]='i_lmp'+('' if q else '~'); s=12 if q else 6; lathe('white',[(0,0),(.17,0),(.16,-.03),(.03,-.07)],(0,0,0),s); tube('white',[(0,0,-.03),(0,0,-1.12)],.032,7 if q else 4,cap=False); lathe('china',[(.032,-1.06),(.10,-1.08),(.115,-1.16),(.105,-1.22),(.062,-1.25),(.066,-1.34),(.05,-1.345)],(0,0,0),s); lathe('bulb',[(.046,-1.33),(.056,-1.38),(.095,-1.47),(.10,-1.54),(.078,-1.61),(.03,-1.65),(0,-1.655)],(0,0,0),s); GRP[0]='main'
[lamp_(q) for q in(1,0)]
# ---------------- where it all stands (our guess, after the same firm's plan for the Mauretania)
def on(x,y,deg):
    c,s=cos(math.radians(deg)),sin(math.radians(deg)); return lambda n,u,v,z,d=0.:put(n,round(x+u*c-v*s,3),round(y+u*s+v*c,3),z,deg+d)
def shelf_(what):   # what stands on a dresser keeps between its sides: handles look to the front, and a row that is too wide is spaced anew
    pts=lambda k:np.concatenate([np.asarray(c,float).reshape(-1,3) for c in ACC[k]['v']]); V=pts(('i_dr','teak')); W=np.abs(V[np.abs(V[:,2]-4.33)<.003][:,0]).max()-.02; Q_={}; o=[]
    def ext(w): P=np.concatenate([pts(k) for k in ACC if k[0]=='i_'+w[0]]); a=math.radians(w[4]); X=P[:,0]*cos(a)-P[:,1]*sin(a); return X.min(),X.max()
    for w in what: w=list(w)+[0.]*(5-len(w)); Q_.setdefault((w[3],round(w[2]*2)),[]).append(w)
    for L in Q_.values():
        L.sort(key=lambda w:w[1]); E=[ext(w) for w in L]
        if any(w[1]+a<-W or w[1]+b>W for w,(a,b) in zip(L,E)) or any(L[i][1]+E[i][1]>L[i+1][1]+E[i+1][0]+.02 for i in range(len(L)-1)):
            for w in L:
                a,b=ext(w[:4]+[0.])
                if max(-a,b)>1.35*min(-a,b): w[4]=90.+(6. if w[1]<0 else -6.)
            E=[ext(w) for w in L]; n=len(L)
            while sum(b-a for a,b in E)>2*W-.02*(len(L)+1): L.pop(); E.pop()
            g=(2*W-sum(b-a for a,b in E))/(len(L)+1); x=-W
            for w,(a,b) in zip(L,E): x+=g; w[1]=x-a; x+=b-a
            print('shelf line spaced anew',L[0][0],n,'to',len(L),'W',round(W,2))
        o+=L
    return o
def set_(n,x,y,deg,*what):
    put(n,x,y,0,deg); f=on(x,y,deg); [f(*w) for w in(shelf_(what) if n=='dr' else what)]
TT=2.862; SH=(3.045,4.335,5.535)
# middle aisle: dishing-up table by the pantry end, two work tables
set_('prs',0,-240.6,90); set_('tb',0,-250.2,90,('f1',-2.6,.3,TT),('f3',-.6,-.7,TT),('f4',.9,.8,TT),('scl',2.7,-.5,TT),('brd',.6,-.6,TT,12),('bas',-2.3,-.5,.665),('p4',-.4,.3,.665),('bas',1.6,-.3,.665),('p6',2.9,.4,.665))
set_('tb',0,-259.6,90,('f2',-2.5,.1,TT),('f8',-.2,.7,TT),('brd',.4,-.7,TT,-8),('f9',2.0,.6,TT),('jug',3.2,-.7,TT,40),('f3',2.6,-.6,TT),('p5',-2.4,.2,.665),('bas',-.6,-.4,.665),('bas',1.5,.3,.665),('p1',3.,-.2,.665,70))
# side rows
set_('ts',-17.6,-245.4,90,('f5',-2.4,.1,TT),('bas',-.4,.3,TT),('brd',1.4,-.4,TT,5),('jug',3.1,.5,TT),('p6',-2.4,0,.665),('bas',.2,.1,.665),('p4',2.5,0,.665)); set_('ts',-17.6,-254.4,90,('f4',-2.8,.2,TT),('brd',-1.,-.4,TT,-6),('bas',1.,.3,TT),('p3',2.8,-.2,TT,60),('bas',-1.8,0,.665),('p1',.6,.1,.665,30),('ml',2.4,.2,.665))
set_('ts',17.6,-245.4,90,('dc',-2.9,.0,TT),('dc',-1.4,.0,TT),('dc',.1,.0,TT),('st1',1.7,.4,TT),('st1',1.7,-.5,TT),('st1',2.7,.0,TT),('dc',-2.,0,.665),('st2',.8,.2,.665),('st2',1.9,-.2,.665)); set_('ts',17.6,-254.4,90,('f6',-2.8,.2,TT),('f6',-1.7,-.4,TT),('f7',.4,.3,TT),('ml',2.6,.5,TT),('ml',3.2,-.3,TT),('bas',-1.5,0,.665),('p6',1.2,0,.665),('bas',2.8,.2,.665))
# port wing: machines on and beside the bench, two big tables, sink and table under the sidelights, chopping blocks
set_('tw',-31.7,-240.97,180,('slc',1.6,-.15,TT),('mnc',-1.6,-.15,TT)); put('mix',-26.95,-240.75,0,180); put('tri',-24.85,-240.75,0,180); put('frz',-22.75,-241.0,0,180)
set_('tb',-30.5,-247.1,0,('f7',-2.7,.4,TT),('f7',-.4,.4,TT),('brd',1.6,-.5,TT,4),('bas',3.,.4,TT),('bas',-2.4,.2,.665),('p6',.2,0,.665),('bas',2.4,-.2,.665)); set_('tb',-30.5,-253.9,0,('f6',-3.,.5,TT),('f6',-1.9,-.4,TT),('f6',-.8,.5,TT),('jug',.5,-.4,TT,20),('bas',1.7,.3,TT),('brd',3.,-.5,TT,-5),('p4',-1.8,.1,.665),('p5',.6,.2,.665),('bas',2.5,0,.665))
put('blk',-37.4,-251.2,0,30); put('blk',-37.4,-256.3,0,200); set_('sn',-45.4,-250.2,-90,('bas',1.9,1.0,2.965)); set_('tw',-44.2,-259.3,-90,('jug',-2.2,.2,TT),('bas',-.9,-.1,TT),('f4',.6,.2,TT),('p6',2.,.0,TT),('p6',-1.4,0,.665),('p4',1.5,0,.665))
PANS=[(n,-2.1+i*.84,.55,SH[0],a) for i,(n,a) in enumerate((('p4',0),('p5',0),('p1',90),('p5',30),('ml',0),('p4',0)))]+[(n,-2.1+i*.84,.50,SH[1],a) for i,(n,a) in enumerate((('p2',90),('ml',0),('p5',0),('ml',20),('p2',90),('p5',0)))]+[(n,-2.2+i*.72,.50,SH[2],a) for i,(n,a) in enumerate((('bas',0),('ml',0),('p2',95),('jug',60),('ml',0),('bas',0)))]
def CH(a,b,c): return [(a,-2.1+i*.92,.55,SH[0]) for i in range(5)]+[(b,-2.15+i*.70,.48,SH[1]) for i in range(7)]+[(c,-2.1+i*.84,.50,SH[2]) for i in range(6)]
set_('dr',-40.55,-246.31,180,*PANS); set_('dr',-19.85,YA,0,*PANS); set_('dr',-14.3,YA,0,*PANS); set_('dr',28.14,-238.9,90,*CH('st1','st1','dc')); set_('dr',28.14,-249.65,90,*CH('st1','dc','st1')); set_('dr',28.14,-260.2,90,*PANS)
set_('hcl',-14.2,-228.6,180,*[('dc',-1.9+i*1.27,.75,3.025) for i in range(4)],*[('dc',-1.9+i*1.27,.52,4.605) for i in range(4)]); set_('hcl',13.6,-228.6,180,*[('st1',-2.0+i*.95,.8,3.025) for i in range(4)],*[('dc',-1.9+i*1.27,.52,4.605) for i in range(4)]); put('sn',19.4,-228.6,0,180)
for x,y in((24.6,-242.),(24.6,-251.),(24.6,-260.),(24.6,-268.6),(-24.6,-251.),(-24.6,-260.),(-9.8,-269.),(9.8,-269.),(-24.2,-305.),(-9.8,-305.),(9.8,-305.),(-9.8,-314.),(9.8,-314.)): put('pil',x,y)
for cx in(-9.8,9.8): [put('pir',cx,y) for y in(-242.,-251.,-260.)]
for x,y,d in((-6.56,-247.3,90),(6.56,-251.8,90),(-13.04,-256.2,90),(13.04,-246.4,90),(-6.56,-259.0,90)): put('twl',x,y,2.70,d)
box('white',-45.91,-41.0,-254.03,-253.97,0,H-.76,skip='-x,-z'); box('white',-41.03,-40.97,-254.18,-253.82,0,H-.76,skip='-z')   # the plate frame that the plan draws at the ship's side
# hoists. The one marked H stands over the engineers' pantry on E Deck; the other under the scullery of the restaurant on B Deck: the electric lift of The Shipbuilder, p. 114
def hoist(x0,x1,y0,y1,w,z0,z1,elec):
    F=WY(y1,1); m=(x0+x1)/2; wallr('plate',F,x0,x1,0,H,[(m-w/2,m+w/2,z0,z1)],0,sc=(4,4)); [rect('plate',WX(x,s),y0,y1,0,H,0,sc=(4,4)) for x,s in((x0,-1),(x1,1))]
    if elec: rect('plate',WY(y0,-1),x0,x1,0,H,0,sc=(4,4))
    for a,b,c,e in((m-w/2-.16,m-w/2,z0-.16,z1+.16),(m+w/2,m+w/2+.16,z0-.16,z1+.16),(m-w/2,m+w/2,z1,z1+.16)): slab('steel',F,a,b,c,e,0,.05)
    box('steel',m-w/2-.25,m+w/2+.25,y1,y1+.42,z0-.10,z0,skip='-y'); D=2.17 if elec else 1.7; f=lambda u,v,d:F(u,v,d-D); rect('joi',f,m-w/2,m+w/2,z0,z1,0); [rect('joi',WX(x,s),y1-D,y1,z0,z1,0) for x,s in((m-w/2,1),(m+w/2,-1))]; rect('joi',lat(z0),m-w/2,m+w/2,y1-D,y1,0); rect('joi',lambda u,v,d:(u,v,z1-d),m-w/2,m+w/2,y1-D,y1,0); box('joi',m-w/2,m+w/2,y1-D,y1-.25,(z0+z1)/2-.02,(z0+z1)/2+.02)
    slab('joi',F,m-w/2-.02,m+w/2+.02,z1+.18,z1+.18+(z1-z0)*.96,.03,.08); [box('steel',m+s*(w/2+.09)-.03,m+s*(w/2+.09)+.03,y1+.05,y1+.09,z0,z1+.2+(z1-z0)) for s in(-1,1)]; tube('brass',[F(m-.22,z1+.38,.08),F(m-.20,z1+.38,.20),F(m+.20,z1+.38,.20),F(m+.22,z1+.38,.08)],.026,6)
    if elec: slab('brass',F,m+w/2+.22,m+w/2+.44,4.3,4.9,0,.03); [lon('ebon',F,m+w/2+.33,z,[(.06,.03),(.05,.06),(0,.07)],8) for z in(4.45,4.75)]; put('st1',m-.2,y1-.9,z0+.002); put('dc',m,y1-1.1,(z0+z1)/2+.022)
    else: [tube('hose',[(m+w/2+.32,y1+.10,2.2),(m+w/2+.32,y1+.10,H-.1)],.03,5,cap=False)]; put('f4',m,y1-.75,z0+.002)
hoist(-38.1,-35.0,-264.61,-261.8,1.9,2.9,5.4,False); hoist(-21.6,-18.9,-264.6,-261.6,1.58,2.9,5.4,True)
# drains: channels beside the ranges under chequered covers, gratings by the pots
def cover(x0,x1,y0,y1): to(UP,quad,'cheq',[(x0,y0,.014),(x1,y0,.014),(x1,y1,.014),(x0,y1,.014)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]); [box('black',a,b,c,e,0,.018,skip='-z') for a,b,c,e in((x0-.05,x0,y0-.05,y1+.05),(x1,x1+.05,y0-.05,y1+.05),(x0,x1,y0-.05,y0),(x0,x1,y1,y1+.05))]
for cx in(-9.8,9.8): [cover(*sorted((cx+s*3.42,cx+s*4.10)),-265.6,-235.4) for s in(-1,1)]
cover(-15.,15.,-267.0,-266.3); [put('grt',x,y) for x,y in((-2.3,-269.2),(1.2,-269.2),(4.75,-269.2),(12.95,-270.4),(-42.9,-247.9),(19.4,-232.0),(-19.2,-299.4),(-13.6,-299.4))]
# on the walls
def hang(c,n): E,u,_=wall_at(c,n); return E['F'],u
def stand(nm,c,n): E,u,_=wall_at(c,n); p=E['F'](u,0,0); put(nm,p[0],p[1],0,math.degrees(math.atan2(-E['n'][0],E['n'][1])))
F,u=hang((-28.26,-268.7),E1); slab('teak',F,u-1.15,u+1.15,4.15,6.75,0,.07); ring('teak',F,R(u-1.22,u+1.22,4.08,6.82),[(0,0),(0,.11),(.10,.11),(.13,.07)]); sign('signs',F,u-.62,u+.62,4.55,6.25,.075,'list')
F,u=hang((-21.69,-236.2),E1); slab('teak',F,u-1.42,u+1.42,3.95,6.35,0,.06); sign('signs',F,u-1.30,u+1.30,4.06,6.24,.064,'slate'); F,u=hang((-21.69,-233.7),E1); lon('teak',F,u,7.1,[(.72,0),(.72,.16),(.66,.20),(.60,.17)],28); fillp('signs',F,[(u+.61*cos(a),7.1+.61*sin(a)) for a in np.linspace(0,2*pi,33)[:-1]],.165,uvf=lambda p,z:((SQ['clock'][0]+SQ['clock'][1])/2-(p-u)/.61*.4708*(SQ['clock'][1]-SQ['clock'][0]),(SQ['clock'][2]+SQ['clock'][3])/2+(z-7.1)/.61*.4708*(SQ['clock'][3]-SQ['clock'][2])))
for c,n,t in(((-21.69,-231.6),E1,'t0'),((28.14,-230.6),W1,'t1'),((19.72,-280.6),W1,None),((-22.2,-306.9),E1,'t3'),((-28.26,-271.6),E1,'t2')):
    if t: stand('phn',c,n); F,u=hang(c,n); slab('enam',F,u-.52,u+.52,5.88,6.02,0,.02); sign('signs',F,u-.50,u+.50,5.89,6.01,.023,t)
[stand('swt',c,n) for c,n in(((-21.69,-229.6),E1),((22.4,-228.6),P1),((28.14,-243.1),W1),((-28.14,-279.3),E1),((23.84,-281.),W1),((-22.2,-307.9),E1),((-28.26,-272.9),E1),((-25.6,YP),N1),((15.2,YP),N1),((-38.28,-316.4),W1))]
@pc('apr',far=False)
def _(q):   # aprons and a cloth on pegs
    slab('teak',WY(0,1),-1.25,1.25,6.0,6.28,0,.07)
    for i,x in enumerate((-.85,0,.85)):
        lon('teak',WY(0,1),x,6.14,[(.03,.07),(.03,.28),(.055,.30),(.055,.34),(0,.35)],7); w,z1=((.34,2.75),(.30,3.0),(.36,2.6))[i]; Z=np.linspace(6.12,z1,9); grid('linen',[[(x+w*u*(.22+.78*min(1.,(6.12-z)/1.1)**.7),.13+.045*sin(u*11+i*2+z*.7)*min(1,(6.2-z)/1.)+.03*sin(u*23+i)+.05*(1-abs(u)),z) for z in Z] for u in np.linspace(-1,1,17)],[[(u*w/2+i*.3,z/2) for z in Z] for u in np.linspace(-1,1,17)])
stand('apr',(-28.26,-266.05),E1)
[stand('hos',c,n) for c,n in(((-28.14,-291.),E1),((23.84,-306.),W1))]
# passages and second class pantry
set_('tw',-18.2,-328.0,0,('st2',-2.3,.1,TT),('st2',-1.3,-.2,TT),('dc',.4,0,TT),('dc',1.9,.1,TT),('sm2',-.5,.3,TT)); put('lok',-40.6,YP,0,0)
for x in(-4.6,4.6): put('prs',x,-311.5); put('cr',x,-311.5)
set_('dr',-7.7,-302.25,180,*CH('st2','sm2','st2')); set_('urn',-2.2,-302.25,180); set_('dr',3.4,-302.25,180,*CH('sm2','st2','sm2')); set_('dr',15.4,-302.25,180,*CH('st2','st2','sm2')); set_('dr',-22.2,-302.6,-90,*CH('sm2','st2','dc'))
@pc('egb')
def _(q):   # automatic egg boiler: baskets on toothed rods rise by themselves when the time is up
    box('silver',-.95,.95,-.40,.40,.10,.85); [cyl('steel',(x,y,0),.05,.10,6) for x in(-.8,.8) for y in(-.3,.3)]; [(box('steel',x-.03,x+.03,-.36,-.30,.85,1.75),lon('enam',WY(-.30,1),x,1.52,[(.15,0),(.15,.05),(.13,.06),(0,.06)],14 if q else 6),tube('steel',[(x+.20,-.33,.85),(x+.20,-.33,1.45),(x+.20,.0,1.45),(x+.20,.0,.9)],.018,4)) for x in(-.60,0,.60)]
@pc('hpl')
def _(q): lathe('iron',[(0,0),(.46,0),(.50,.04),(.50,.17),(.47,.20),(0,.20)],(0,0,0),20 if q else 7); q and [lathe('steel',[(r,.20),(r+.01,.206),(r+.02,.20)],(0,0,0),20) for r in(.15,.30)]   # electric hot plate
set_('tw',9.4,-303.5,180,('egb',-1.7,-.3,TT),('hpl',.4,0,TT),('hpl',1.7,0,TT),('p2',1.7,0,TT+.2,50),('bas',0,0,.665)); put('hcl',19.33,-310.5,0,90); [on(19.33,-310.5,90)('st2',-2.0+i*.95,.8,3.025) for i in range(4)]
put('ice',-16.72,-315.0,0,-90); [put('sn',x,-296.2,0,180) for x in(-19.2,-13.6)]; [put('prk',x,-296.2,0,180) for x in(-19.2,-13.6)]
for i,x in enumerate(WIN): set_('hp',x+(0 if i<2 else 0),-320.35,0,('st2',-1.9,.95,3.025),('st2',-.9,.8,3.025),('sm2',.2,1.0,3.025),('dc',1.7,.95,3.025))
for (A,u,d),x in zip(WN,WIN):   # serving windows: steel sill, sash of teak and glass pushed up
    F=A['F']; box('steel',x-1.95,x+1.95,-321.75,-320.83,3.06,3.12); box('teak',x-1.85,x+1.85,-320.63,-320.55,5.55,5.70); [box('teak',x+k*1.80-.05,x+k*1.80+.05,-320.63,-320.55,5.55,5.85) for k in(-1,1)]
# pipes: white, lagged, held by straps, with valves; and the mains that run through the passages
PI=[]
def pipe(P,r=.10,m='lag',seg=8): tube(m,P,r,seg); [PI.append((p,q,r)) for p,q in zip(P,P[1:])]
pipe([(-21.4,-228.95,8.95),(-10.75,-228.95,8.95)],.11); pipe([(11.2,-228.95,8.95),(27.8,-228.95,8.95),(27.8,-269.7,8.95)],.11); pipe([(11.2,-228.9,9.18),(27.95,-228.9,9.18)],.05,'white',6); pipe([(-37.6,-240.05,8.9),(-22.,-240.05,8.9)],.10); pipe([(-45.2,-264.2,8.7),(-28.6,-264.2,8.7)],.10); pipe([(-22.4,YA+.32,8.75),(-10.95,YA+.32,8.75)],.11)
for x0,x1,o in((-27.8,-27.8,0),(-27.45,-27.45,1)): pipe([(x0,-274.4,9.0-.02*o),(x1,-313.2,9.0-.02*o)],(.11,.06)[o],('lag','white')[o],(8,6)[o])
for x,r,m in((23.5,.12,'lag'),(23.2,.06,'white')): pipe([(x,-274.4,9.0),(x,-316.4,9.0)],r,m); pipe([(x,-316.8,9.0),(x,-328.8,9.0)],r,m)
for y,r,m in((-328.85,.12,'lag'),(-328.5,.06,'white')): pipe([(-27.4,y,9.0),(-10.3,y,9.0)],r,m); pipe([(-.1,y,9.0),(22.9,y,9.0)],r,m)
pipe([(-10.3,-302.6,8.9),(18.9,-302.6,8.9)],.11); pipe([(-21.9,-296.55,8.9),(-11.,-296.55,8.9)],.10)
for p,q,r in PI:
    p,q=np.array(p),np.array(q); L=np.linalg.norm(q-p)
    for t in np.arange(2.2,L-1.,6.): c=p+(q-p)*t/L; h=.16; ax=abs(q-p).argmax(); box('white',*[v for i in range(2) for v in((c[i]-.05,c[i]+.05) if i==ax else (c[i]-r-.03,c[i]+r+.03))],c[2]-r-.03,c[2]+r+.03); box('white',c[0]-.03,c[0]+.03,c[1]-.03,c[1]+.03,c[2]+r,H-.02,skip='-z,+z')
# door across the starboard passage
for y,s in((-316.5,1),(-316.7,-1)):
    F=WY(y,s); wallr('plate',F,19.72,23.84,0,H,[(20.56,23.01,0,6.62)],0,sc=(4,4)); E_=dict(F=F,L=99.,e=np.array((1.,0.))); [slab('joi',F,a,b,0,6.62,0,.05) for a,b in((20.30,20.56),(23.01,23.27))]; slab('joi',F,20.30,23.27,6.62,6.88,0,.05)
[to(D,quad,'joi',P,[(0,0),(1.6,0),(1.6,.05),(0,.05)]) for D,P in((( 1,0,0),[(20.56,-316.5,0),(20.56,-316.5,6.62),(20.56,-316.7,6.62),(20.56,-316.7,0)]),((-1,0,0),[(23.01,-316.5,0),(23.01,-316.5,6.62),(23.01,-316.7,6.62),(23.01,-316.7,0)]),((0,0,-1),[(20.56,-316.5,6.62),(23.01,-316.5,6.62),(23.01,-316.7,6.62),(20.56,-316.7,6.62)]))]; swing(leafp(2.40),20.585,-316.6,0,0,2.40,1)
# ---------------- lamps
LM=[(0,-237.5),(0,-246.5),(0,-255.5),(0,-264.5)]+[(s*x,y) for s in(-1,1) for x,Y in((14.7,(-234.5,-243.5,-252.5,-261.5,-270.5)),(4.6,(-234.5,))) for y in Y]+[(22.,y) for y in(-234.5,-246.5,-255.5,-267.5)]+[(-26.,-244.8),(-34.,-243.5),(-25.6,-255.5),(-34.,-250.5),(-42.,-249.5),(-42.,-258.5),(-32.,-258.5),(-25.5,-267.5)]
LM+=[(x,y) for x in(-13.,-4.6,4.6,13.2) for y in(-306.5,-315.5)]+[(-18.8,-300.5),(-17.6,-308.2)]+[(-25.4,y) for y in(-279.5,-288.5,-297.5,-309.5,-318.5)]+[(-33.6,-318.5),(-41.2,-324.5)]+[(x,-324.5) for x in(-24.6,-16.,-7.,2.,11.,20.5)]+[(21.8,y) for y in(-279.5,-288.5,-297.5,-306.5,-313.6)]+[(-5.2,-331.2)]
INST['lmp']=[(x,y,H-.001,0) for x,y in LM]; [lamp(x,y,H-1.50,250,(1.,.84,.64),.12) for x,y in LM]; print('LAMPS',len(LM))
for E,u,v in PORTS: p=E['F'](u,v,-.75); q=E['F'](u,v-1.2,8.); lamp(*p,46,(.92,.96,1.),1.1,'AREA',h=1.1,to=q)
# ---------------- walking into things, places to look from
SB=dict(ov=[(-1.6,1.6,0,3.3,0,3.3)],fi=[(-1.,1.,0,3.3,0,3.3)],hc=[(-1.6,1.6,0,3.3,0,3.3)],bm=[(-3.3,3.3,0,3.05,0,3.2)],rst=[(-2.55,3.3,0,2.2,0,6.1)],grl=[(-1.27,1.27,0,2.3,0,5.4)],stk=[(-1.5,1.8,-1.5,1.7,0,3.5)],tlt=[(-1.6,2.05,-1.3,1.3,0,3.2)],sto=[(-1.46,1.46,0,2.5,0,5.6)],tb=[(-4.,4.,-1.6,1.6,0,2.9)],ts=[(-4.,4.,-1.3,1.3,0,2.9)],tw=[(-3.,3.,-1.2,1.2,0,2.9)],dr=[(-2.65,2.65,0,1.75,0,6.75)],sn=[(-2.6,2.6,0,1.95,0,3.)],hcl=[(-2.65,2.65,0,2.02,0,4.6)],mix=[(-.95,.95,-.85,.95,0,5.)],frz=[(-1.1,1.1,-.95,.95,0,2.9)],tri=[(-.7,.7,-.75,.8,0,4.3)],blk=[(-1.05,1.05,-1.05,1.05,0,2.6)],prs=[(-4.03,4.03,-1.43,1.43,0,3.)],hp=[(-3.75,3.75,0,2.2,0,3.05)],urn=[(-2.65,2.65,0,2.15,0,5.6)],ice=[(-2.68,2.68,0,2.2,0,6.7)],lok=[(-2.6,2.6,0,1.55,0,6.4)],pil=[(-.34,.34,-.34,.34,0,9.)])
BX=[]
for n,L in SB.items():
    solid(n,L)
    for x,y,z,d in INST[n]:
        c,s=round(cos(math.radians(d))),round(sin(math.radians(d)))
        if abs(d%90)<1:
            for a,b,e,f,_,h in L: X=sorted((x+a*c-e*s,x+b*c-f*s)); Y=sorted((y+a*s+e*c,y+b*s+f*c)); BX.append((*X,*Y))
        else: BX.append((x-1.05,x+1.05,y-1.05,y+1.05))
BX+=[(-38.1,-35.,-264.61,-261.4),(-21.6,-18.9,-264.6,-261.2),(-45.91,-41.,-254.2,-253.8),(19.72,23.84,-316.8,-316.4)]
def inside(P,x,y): return sum((a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0] for a,b in zip(P,P[1:]+P[:1]))%2==1
def free(x,y,r=.8): return any(all(inside(P,x+i*r,y+j*r) for i in(-1,0,1) for j in(-1,0,1)) for P in(K,W,Z)) and not any(a-r<x<b+r and c-r<y<e+r for a,b,c,e in BX)
EY=[(x+.13,y,z) for x in np.arange(-45.,28.,1.9) for y in np.arange(-331.8,-228.,1.9) if free(x,y) for z in((1.3,5.35) if int(x*10+y*10)%2 else (3.3,7.6))]+[((a+b)/2,(c+d_)/2,z) for P in(S1,S2) for (a,c),(b,d_) in[(P[0],P[2])] for z in(12.,20.,29.)]; print('EYES',len(EY))
VIEWS=dict(shelf=((-14.3,-268.4,5.0),(-14.3,-273.4,4.3),72),chin=((25.0,-243.8,5.3),(27.6,-239.,4.6),78),gau=((11.4,-267.8,5.6),(11.4,-273.,4.6),70),stk=((-7.7,-306.2,4.6),(-7.7,-302.6,3.6),62),front=((-4.6,-251.2,4.2),(-7.,-251.,1.7),82),sto=((9.2,-265.6,5.3),(13.6,-273.7,2.9),80),urn=((-1.6,-308.6,5.3),(-2.6,-302.3,3.6),78),sinks=((-16.2,-303.6,5.3),(-17.,-296.2,3.8),86),lifts=((-26.8,-256.0,5.3),(-26.4,-263.6,3.8),92),west=((-31.4,-316.2,5.3),(-42.,-326.,3.6),82),spiral=((-6.6,-267.6,5.3),(-8.8,-276.,4.),70),bench=((-31.7,-244.6,5.2),(-31.7,-240.,3.3),76),pf=((-5.2,-313.6,5.3),(-7.4,-311.4,2.9),70),oven=((-5.6,-250.6,4.9),(-8.6,-252.2,2.1),86),grill=((1.2,-234.4,5.1),(1.6,-229.6,3.),84),aisle=((4.4,-232.9,5.4),(3.,-262,3.6),74),rng=((14.6,-240.2,5.3),(9.8,-249.6,2.4),70),fwd=((-14.4,-268.6,5.5),(-6.,-231,3.9),76),roast=((3.4,-238.2,5.3),(-6.4,-229.6,3.2),74),steam=((-3.,-262.9,5.4),(9.5,-273.4,3.2),78),wing=((-23.2,-262.2,5.4),(-42.,-245.,3.2),76),mach=((-29.4,-244.2,5.2),(-27.4,-239.9,3.),88),stbd=((21.6,-266.6,5.4),(23.5,-238,4.),76),pantry=((-13.4,-307.9,5.4),(8.,-314.6,3.5),80),pantry2=((13.4,-305.8,5.4),(-6.,-303.6,3.8),78),pass_=((-24.4,-325.2,5.4),(14.,-323.9,4.3),74),port=((-25.6,-275.9,5.3),(-25.2,-310,4.2),70),top=((-14.6,-251.4,5.3),(-9.4,-255.2,3.),64),floor=((14.9,-236.9,5.2),(13.6,-241.2,0),66),sky=((1.6,-268.3,5.3),(1.65,-271.3,10.),86),list=((-24.6,-267.2,5.3),(-28.26,-269.2,5.1),62))
settle(EY)
if os.environ.get('FAR'):
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
tri_=lambda g:sum(len(f)-2 for k,a in ACC.items() if k[0]==g for f in a['f']); BIG_=sorted(((tri_('i_'+n)*len(v),n,tri_('i_'+n),tri_('i_'+n+'~'),len(v)) for n,v in INST.items()),reverse=True); print('PIECES all near',sum(b[0] for b in BIG_),'all far',sum(b[3]*b[4] or b[0] for b in BIG_),'main',tri_('main')); print(' '.join(f'{n}:{a}/{f}x{c}' for _,n,a,f,c in BIG_[:34]))
finish('galley',EY,VIEWS,[(4.6,-250,5.2),(-22.9,-252.,5.2),(0,-316.6,5.2),(0,-324.8,5.2)],None,sky=((.62,.74,.86),1.0),res=4096,exposure=1.0,sharp=36,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-22),fog=['#c3d3e0',.00052]))
