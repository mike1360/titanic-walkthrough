"""Titanic's open decks: the Boat Deck with the bridge, both open ends of A Deck and B Deck, the well decks, the forecastle and the poop, with the ship's outside and the sea.
X starboard, Y forward from the staircase's forward bulkhead, Z above the Boat Deck. Decks: A -9.5, B and forecastle and poop -18.5, C -27.5, sea -60.
Places are read from the builder's 1911 plates in ship feet (blender/plans), the officers' house, the wheelhouse and the bridge from Titanic's own plan (rooms/_house.py), heights partly from the side view, fittings from period photographs (research/rooms/boatdeck2.md, prom.md)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
_solid=solid; SOLQ=[]; solid=lambda n,b:SOLQ.append((n,b))   # handed to the kit at the end, when all copies stand
ID=os.environ.get('BDID','boatdeck2')   # becomes 'boatdeck' when it takes over
rs=np.random.default_rng(4)
FAR=dict(cut=30.)
mat('plank',tex='d_plank2.jpg',nrm='d_plank2_n.png',rough=.74,ns=.5,lm=True,bakecol=(.45,.36,.26)); mat('pitchplank',tex='pm_pitch.jpg',nrm='d_plank_n.png',rough=.75,ns=.75,lm=True,bakecol=(.40,.28,.16))   # scrubbed yellow pine above (tex_boats.py; the seams hardly show in Barker's photographs), pitch pine on forecastle, poop and well decks
mat('white',tex='d_steel.jpg',nrm='d_steel_n.png',rough=.42,ns=.5,lm=True,bakecol=(.8,.79,.75)); mat('paint',(.80,.79,.75),.40); mat('roof',(.44,.42,.37),.8,lm=True); mat('farwhite',(.78,.77,.73),.5,web=dict(cut=7.)); mat('hull',(.018,.018,.020),.42,web=FAR); mat('gold',(.62,.42,.12),.4,.3,web=FAR); mat('buffp',(.55,.33,.14),.55,web=dict(cut=6.))
mat('buff',tex='d_funnel.jpg',nrm='d_funnel_n.png',rough=.5,ns=.7,web=dict(cut=6.),bakecol=(.6,.34,.13)); mat('fblack',(.022,.021,.020),.6,web=dict(cut=6.)); mat('mast',(.55,.33,.14),.55,web=dict(cut=8.))
mat('boat',(.80,.79,.75),.45,web=dict(cut=2.6,sharp=30)); mat('name',tex='d_name.png',rough=.45,alpha=True); mat('numd',tex='d_num.png',rough=.4,alpha=True); mat('wmark',tex='d_wmark2.png',rough=.45,alpha=True); mat('benchw',(.165,.092,.045),.5); mat('teakc',(.30,.185,.105),.68); mat('sign',tex='d_sign.jpg',rough=.4,bakecol=(.75,.74,.7)); mat('canvas',(.74,.72,.65),.9,web=dict(cut=2.6,sharp=60)); mat('skirt',(.050,.046,.041),.95,web=dict(cut=2.6,sharp=60))   # skirt: the dark gap under the edge of a boat's cover
mat('rope',(.30,.235,.15),.95,web=dict(cut=6.)); mat('wire',(.10,.10,.10),.5,.5,web=dict(cut=14.,spp=60)); mat('teak',(.20,.10,.045),.5); mat('teakw',(.24,.13,.06),.55); mat('railw',tex='pm_teak.jpg',nrm='pm_teak_n.png',rough=.42,ns=.5,bakecol=(.22,.11,.05),web=dict(k='wood',cut=5.)); mat('margin',tex='pm_teakw.jpg',rough=.62,bakecol=(.26,.16,.08),web=dict(k='wood',cut=6.))
mat('iron',(.03,.03,.03),.5,.4); mat('steelg',(.22,.22,.22),.4,.7); mat('brass',(.72,.53,.27),.28,1.); mat('bronze',(.085,.055,.030),.42,.55); mat('way',(.20,.19,.17),.8,web=dict(cut=6.)); mat('gloom',(.030,.024,.020),.9); mat('greyp',(.235,.23,.215),.5); mat('seam',(.30,.29,.27),.85); FARW=dict(cut=9.); mat('paintf',(.80,.79,.75),.40,web=FARW); mat('ironf',(.03,.03,.03),.5,.4,web=FARW); mat('steelf',(.22,.22,.22),.4,.7,web=FARW); mat('benchf',(.165,.092,.045),.5,web=FARW); mat('teakf',(.30,.185,.105),.68,web=FARW); mat('skin',(.3,.27,.22),.9,web=dict(cut=99.))
mat('glass',(.035,.05,.06),.06,0,two=True,bakecol=(.05,.05,.05)); mat('lampg',(.75,.76,.72),.25); mat('dish',(1.,.93,.80),.3,emit=.95); mat('grate',(.10,.09,.08),.7); mat('red',(.55,.03,.02),.3); mat('green',(.02,.30,.10),.3); mat('sea',(.03,.075,.10),.25,web=dict(noexport=1)); mat('dial',tex='d_dial.jpg',rough=.35,bakecol=(.7,.68,.6))
FL=lambda z:(lambda u,v,d:(u,v,z+d)); TS=(8.333,24)
# ---- repeated pieces are drawn once round the origin, front towards +y
LF=lambda u,v,d:(u,d,v)
def SHOW(k,far=False): GRP[0]='i_'+k+('~' if far else '')
def MAIN(): GRP[0]='main'
def put(k,x,y,z=0.,deg=0.): INST.setdefault(k,[]).append((x,y,z,deg))
def face(F,u,v=0.,d=0.):
    p=np.array(F(u,v,d),float); n=np.array(F(u,v,d+1),float)-p; return float(p[0]),float(p[1]),float(p[2]),math.degrees(math.atan2(n[1],n[0]))-90
def LN(p,q):
    """wall from p to q (feet), its face to the right hand of that way: the outside when an outline runs anticlockwise"""
    p=np.array(p[:2],float); q=np.array(q[:2],float); L=float(np.linalg.norm(q-p)); t=(q-p)/L; return (lambda u,v,d:(p[0]+t[0]*u+t[1]*d,p[1]+t[1]*u-t[0]*d,v)),L
def U(p,q,at):
    """how far along the wall p-q a place lies"""
    p=np.array(p[:2],float); q=np.array(q[:2],float); t=(q-p)/np.linalg.norm(q-p); return float((np.array(at,float)-p)@t)
def wire(p,q,r=.045,n=1,sag=0.,m='wire',seg=4):
    p,q=np.array(p,float),np.array(q,float); t=np.linspace(0,1,n+1)[:,None]; P=p+(q-p)*t; P[:,2]-=sag*4*(t*(1-t))[:,0]; tube(m,P,r,seg,cap=False)
# ---- rails: iron stanchions, rods through them, a teak hand rail where passengers lean
STN={}
def stanchion(h,bars,cap):
    """one stanchion of a kind of rail, drawn at its first use"""
    k=f'st{round(h*100)}{"t" if cap else ""}{len(bars)}'
    if k not in STN:
        STN[k]=1; o=GRP[0]; SHOW(k); lathe('paint',[(.14,0),(.14,.06),(.075,.09),(.058,.16),(.05,h*.5),(.045,h-(.12 if cap else 0))],(0,0,0),8)
        for b in bars: ball('paint',(0,0,b),(.085,.085,.075),n=4,m=8)
        if cap: box('paint',-.10,.10,-.04,.04,h-.16,h-.10)
        else: ball('paint',(0,0,h),(.095,.095,.09),n=4,m=8)
        GRP[0]=o; solid(k,[(-.12,.12,-.12,.12,0,h)])
    return k
POSTS=[]
def post(k,x,y,z,dg):
    """a post, unless one stands there already: two runs of a rail share the post at their corner"""
    if any(abs(x-a)+abs(y-b)<.25 and abs(z-c)<.3 for a,b,c in POSTS): return
    POSTS.append((x,y,z)); put(k,x,y,z,dg)
def rail(pts,z=0.,h=3.5,bars=(1.25,2.4),m='paint',gap=5.,cap=None,ends=True):
    """rail along a line of places. cap: round teak hand rail"""
    P=[np.array(p[:2],float) for p in pts]; k=stanchion(h,bars,cap)
    for i,(a,b) in enumerate(zip(P,P[1:])):
        l=float(np.linalg.norm(b-a))
        if l<.05: continue
        n=max(1,round(l/gap)); dg=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); [post(k,*(a+(b-a)*t),z,dg) for t in np.linspace(0,1,n+1)[(0 if i==0 or l>3 else 1):] if ends or 0<t<1]
        [tube(m,[(*a,z+v),(*b,z+v)],.036,5,cap=False) for v in bars]
        if not cap: tube(m,[(*a,z+h),(*b,z+h)],.055,6,cap=False)
    if cap: Q=[(*p,z+h) for p in P]; tube('railw',Q,.155 if cap==1 else cap,10,cap=True)
def railgap(P,z,gaps,**k):
    for a,b in zip(P,P[1:]):
        a,b=np.array(a[:2],float),np.array(b[:2],float); L=np.linalg.norm(b-a); u=(b-a)/L; cuts=[0.]
        for g in gaps:
            t=(np.array(g[:2])-a)@u; off=np.linalg.norm(a+u*t-np.array(g[:2])); w=g[2] if len(g)>2 and not isinstance(g[2],int) else 1.45
            if off<1.6 and -w<t<L+w: cuts+=[t-w,t+w]
        cuts=[min(max(c,0.),L) for c in cuts]+[L]; cuts=[cuts[0]]+sorted(cuts[1:-1])+[cuts[-1]]
        for i in range(0,len(cuts),2):
            if cuts[i+1]-cuts[i]>.5: rail([a+u*cuts[i],a+u*cuts[i+1]],z,**k)
def rrect(x0,x1,y0,y1,r=1.,n=5,corners=(1,1,1,1)):
    P=[]
    for (cx,cy,a0),on in zip(((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)),corners):
        if on: P+=[(cx+r*math.cos(math.radians(a0+90*k/n)),cy+r*math.sin(math.radians(a0+90*k/n))) for k in range(n+1)]
        else: P.append({0:(x1,y1),90:(x0,y1),180:(x0,y0),270:(x1,y0)}[a0])
    return P
CORN=[(0,-.55),(-.12,-.50),(-.35,-.28),(-.52,-.22),(-.52,.10),(-.42,.18),(0,.18)]
def cornice(P,z,m='paint',closed=True): sweep(m,[(*p[:2],z) for p in P[::-1]],CORN,closed=closed)
def outside(m,P,z0,z1,holes={},skip=(),skirt=True,plinth=1.6,sc=(8,10)):
    """outer walls round an anticlockwise outline. holes: side number -> [(from,to,sill,head)]. Gives back the wall frames"""
    FF=[]
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        F,L=LN(p,q); FF.append((F,L,p,q))
        if i in skip: continue
        H=holes.get(i,()); n=max(1,round(L/24)); e=np.linspace(0,L,n+1)
        for a,b in zip(e,e[1:]): wallr(m,F,a,b,z0,z1,[(max(x0,a),min(x1,b),z0+c,z0+d) for x0,x1,c,d in H if x1>a and x0<b],sc=sc)
        if skirt:
            c=[0.]+[v for h in sorted(H) if h[2]<plinth for v in h[:2]]+[L]; [slab('paint',F,a-(.04 if a==0 else 0),b+(.04 if b==L else 0),z0,z0+plinth,0,.05) for a,b in zip(c[::2],c[1::2]) if b-a>.05]
    return FF
def roofs(rects,z,m='roof',sc=(4.,2.)):
    for x0,x1,y0,y1 in rects:
        n=max(1,round((y1-y0)/24)); e=np.linspace(y0,y1,n+1); [rect(m,FL(z),x0,x1,a,b,0,sc=sc) for a,b in zip(e,e[1:])]
# ---- windows, doors and lamps on the outside walls
SHOW('arch')   # arched window of the entrances and the gymnasium: 2 ft 5 in clear, dark bronze bars
def archwin(F,w=1.225,v0=3.3,h=3.6,b=.20):
    P=arch(0,v0,w,h,12); poly('glass',F,P,.04); ring('bronze',F,P,[(-b,0),(-b,.09),(-.05,.12),(.08,.10),(.08,.03)])
    for u in(-.42,.42): slab('bronze',F,u-.045,u+.045,v0,v0+h+.1,.04,.08)
    for k in range(4): slab('bronze',F,-w,w,v0+h*(k+1)/4-.045,v0+h*(k+1)/4+.045,.04,.072)
    tube('bronze',[F(.42*math.cos(a),v0+h+.42*math.sin(a),.06) for a in np.linspace(0,np.pi,9)],.04,4,cap=False)
    for a in(45,90,135): u,v=math.cos(math.radians(a)),math.sin(math.radians(a)); tube('bronze',[F(.42*u,v0+h+.42*v,.06),F(w*u,v0+h+w*v,.06)],.04,4,cap=False)
archwin(LF)
SHOW('archg'); archwin(LF,1.15,2.7,3.8,.15)   # gymnasium and first class entrance: with their frames 2.55 to 7.8 ft over the deck (Browne's photograph, and the same as the gymnasium's windows from inside)
SHOW('lampo')   # bulkhead lamp: iron ring, glass, a hood above
def lampb(F,v=7.3):
    g=lambda m,P_:grid(m,[[F(q*math.cos(a),v+q*math.sin(a),d) for q,d in P_] for a in np.linspace(0,2*np.pi,15)],[[(0,0)]*len(P_)]*15)
    g('paint',[(.27,0),(.27,.13),(.40,.21),(.40,.29)]); g('bronze',[(.40,.27),(.45,.27),(.45,.36),(.37,.375),(.35,.33)]); g('dish',[(.36,.335),(.29,.40),(.16,.445),(.01,.46)]); tube('bronze',[F(0,v+.43,.31),F(0,v+.60,.31)],.035,5)
lampb(LF)
SHOW('port')   # round side light, brass rim
def port(F,v=5.4,r=.5):
    C=[(r*math.cos(a),v+r*math.sin(a)) for a in np.linspace(0,2*np.pi,17)]; poly('glass',F,C[:-1],.03); tube('brass',[F(*q,.05) for q in C],.075,6,cap=False)
port(LF)
SHOW('louv')
def louvre(F,v=2.,w=1.6,h=3.): slab('grate',F,-w,w,v,v+h,0,.03); frame('paint',F,-w,w,v,v+h,[(-.12,0),(-.12,.12),(0,.12),(0,.03)]); [slab('paint',F,-w,w,v+q,v+q+.12,.03,.12) for q in np.arange(.15,h-.1,.33)]
louvre(LF); MAIN()
def on(k,F,*us,v=0.):
    if k=='lampo' and abs(np.subtract(F(0.,0.,1.),F(0.,0.,0.))[0])>.9 and F(0.,7.2+v,0.)[2]>4:   # on the long sides of the houses on the Boat Deck: the white cowl of the officers' house (_house.py), open aft. Both photographs of 11 April 1912, of Captain Smith and beside the gymnasium, show it
        s=1 if F(0.,0.,1.)[0]>F(0.,0.,0.)[0] else -1
        for u in us: put('hoodlamp'+'pps'[s+1],*F(u,7.27+v,0.),-90. if s>0 else 90.)
        return
    [put(k,*face(F,u,v)) for u in us]
def shutdoor(F,c,z=0.,w=1.25,h=6.4,m='teak'):
    """a door that stays shut, with its step"""
    slab(m,F,c-w,c+w,z+.35,z+h,0,.10); frame('paint',F,c-w,c+w,z+.35,z+h,[(.20,0),(.20,.14),(.02,.16),(.02,.08)]); slab('steelg',F,c-w-.15,c+w+.15,z+.12,z+.35,0,.35)
    for a,b in((1.0,2.9),(3.3,h-.55)): frame(m,F,c-w+.3,c+w-.3,z+a,z+b,[(0,.10),(-.05,.17),(-.14,.17),(-.2,.10)])
    ball('brass',F(c+w-.22,z+3.2,.2),.09)
def steeldoor(F,c,z=0.,w=1.22,h=6.5):
    """steel door of crew and stores: rounded corners, clips"""
    P=rrect(c-w,c+w,z+.55,z+h,.35,3); poly('paint',F,P,.10); ring('paint',F,P,[(.10,0),(.10,.13),(-.10,.13),(-.10,.10)]); [tube('steelg',[F(c+s*(w-.25),z+v,.14),F(c+s*(w+.12),z+v+.12,.16)],.05,5) for s in(-1,1) for v in(1.5,3.6,5.6)]
def opening(F,a,b,h,z=0.,sill=.0,m='paint',d=-.35):
    """frame and lining of an open doorway: the room behind brings the leaf"""
    jamb(m,lambda u,v,q:F(u,v+z,q),a,b,0,h,0,d)
    for u0,u1,v0,v1 in((a-.24,a,0,h+.24),(b,b+.24,0,h+.24),(a,b,h,h+.24)): slab(m,lambda u,v,q:F(u,v+z,q),u0,u1,v0,v1,0,.12)
def way(F,c,w,h,to,z=0.,kind='door'):
    """an opening that leads into another space"""
    portal(F,c-w/2,c+w/2,h,to,z,kind)
# ================= the Boat Deck
RH=3.1; HO=9.4; HE=10.; HC=8.6; BX=46.3; RSM=2.75; HT=8.95; HAE=9.12; YA1,YA2,XA,YF=-360.,-374.2,32.,113.4   # raised roof over the lounge, officers' house, first class entrance, casing houses, then as measured in Barker's two photographs of 11 April 1912: raised roof over the smoking room, tank rooms, second class entrance; ends of the deck
NX=np.array(crom([(0,124.87),(6,124.86),(10,124.8),(13.2,124.35),(16.4,123.5),(22.7,120.65),(28,117.85),(33.8,115.75),(40,115.3),(48,115.3)],6)); nose=lambda x:float(np.interp(abs(x),NX[:,0],NX[:,1]))
def area(m,loops,z,sc=TS,step=24.,up=True):
    """flat floor inside closed outlines (outer ones and holes, even-odd), cut across the ship at every corner"""
    E=[(L[i],L[(i+1)%len(L)]) for L in loops for i in range(len(L))]; E=[(p,q) if p[1]<q[1] else (q,p) for p,q in E if abs(p[1]-q[1])>1e-6]; ys=sorted({round(float(v[1]),3) for e in E for v in e}); ys=sorted(ys+[y for y in np.arange(math.ceil(ys[0]/step)*step,ys[-1],step) if min(abs(y-k) for k in ys)>3])
    for a,b in zip(ys,ys[1:]):
        if b-a<2e-3: continue
        c=(a+b)/2; X=sorted((f(c),f(a),f(b)) for f in [(lambda y,p=p,q=q:p[0]+(q[0]-p[0])*(y-p[1])/(q[1]-p[1])) for p,q in E if p[1]<c<q[1]])
        for l,r in zip(X[::2],X[1::2]):
            n=max(1,math.ceil((r[0]-l[0])/24))
            for k in range(n): A=lambda i,j:l[j]+(r[j]-l[j])*i/n; P=[(A(k,1),a),(A(k+1,1),a),(A(k+1,2),b),(A(k,2),b)]; KEEP.add(CID[0]); quad(m,[(*p,z) for p in P][::1 if up else -1],[(p[0]/sc[0],p[1]/sc[1]) for p in P][::1 if up else -1])
bow_=[(-15.03-16.82*math.cos(t),-89.35+16.82*math.sin(t)) for t in np.radians(np.linspace(37.6,-37.6,9))]
BAY=[(28.5,-102.9),(28.5,-112.6),(31.9,-116.7),(31.9,-125.8),(28.5,-129.3),(28.5,-134.6),(31.9,-138.4),(31.9,-147.2),(28.5,-151.4),(28.5,-163.4)]
SB_=BAY[::-1][:-1]+[(28.5,-104.6),(17.5,-104.6),(17.5,-76.)]; PB_=[(-10.4,-60.),(-28.35,-60.)]+bow_+[(-x,y) for x,y in BAY]   # raised roof over the lounge and the reading room: starboard edge going forward, port edge going aft
LR=SB_+[(-10.4,-76.)]+PB_+[(-10.2,-163.4),(-10.2,-147.),(11.2,-147.),(11.2,-163.4)]; SR=rrect(-28.05,28.4,-328.7,-262.7,3.)[:12]+rrect(-28.05,27.85,-328.7,-262.7,1.2)[12:]; FH=rrect(-9.53,10.2,-308.3,-262.7,1.3,n=5,corners=(0,0,1,1))   # raised roof over the smoking room; the fan house on it, its after corners rounded
U1=[(28.3,-76.),(28.3,3.3),(22.8,3.3),(22.8,99.3),(10.05,99.3),(10.05,95.6),(-10.05,95.6),(-10.05,99.3),(-22.8,99.3),(-22.8,3.3),(-28.3,3.3),(-28.3,-28.4),(-10.4,-28.4)]+PB_+[(-19.8,-163.4),(-19.8,-175.4),(-10.2,-175.4),(-10.2,-193.9),(11.2,-193.9),(11.2,-188.8),(17.9,-188.8),(17.9,-181.5),(25.4,-181.5),(25.4,-163.4)]+SB_
Rk=lambda x0,x1,y0,y1:[(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
U2=[(23.3,-232.9),(23.3,-205.1),(-22.9,-205.1),(-22.9,-232.9)]; U3=Rk(-9.8,11.2,-254.4,-232.9); U4=Rk(-9.9,9.8,-359.7,-332.87); WELP=(-34.4,-31.6,95.1,101.95); WELS=(32.3,34.9,95.,101.45)   # tank rooms; low house over the after stairs; second class entrance
area('plank',[[(BX,YA1),(BX,108.),(-BX,108.),(-BX,YA1),(-XA,YA1),(-XA,YA2),(XA,YA2),(XA,YA1)],U1,U2,U3,SR,U4,Rk(*WELP),Rk(*WELS)],0.)
e_=[float(v) for v in np.linspace(-BX,BX,37)]
for a,b in zip(e_,e_[1:]): quad('plank',[(a,108,0),(b,108,0),(b,nose(b),0),(a,nose(a),0)],[(a/TS[0],4.5),(b/TS[0],4.5),(b/TS[0],nose(b)/24),(a/TS[0],nose(a)/24)])
# ---- raised roofs over the lounge, the reading room and the smoking room
area('plank',[LR,Rk(-6.5,7.2,-140.4,-117.)],RH); area('plank',[SR,FH],RSM)
LIP=[(0,-.45),(-.10,-.42),(-.22,-.20),(-.30,-.15),(-.30,.06),(-.2,.12),(.25,.12),(.25,0)]
def edge(P,z0,z1,close=False):
    """low plating with its half-round lip, along a line that has the outside on its right"""
    Q=P+P[:1] if close else P
    for p,q in zip(Q,Q[1:]):
        F,L=LN(p,q); n=max(1,round(L/22)); [rect('white',F,L*k/n,L*(k+1)/n,z0,z1,0,sc=(8,10)) for k in range(n)]
    sweep('paint',[(*p,z1) for p in P[::-1]],LIP,closed=close)
edge([(25.4,-163.4)]+SB_,0,RH); edge(PB_+[(-19.8,-163.4)],0,RH)
def steps(x,y,dx,dy,w=2.6,n=4,H=RH,z0=0.,g=.62,m='teakw'):
    """steep steel steps up to a raised deck; (dx,dy) points up the stair, (x,y) is the head, H the climb from z0, g the going"""
    s=(-dy,dx); T=max(.42,g*.68)
    for i in range(n):
        z=z0+H*(i+1)/(n+1); c=(x-dx*(n-i)*g,y-dy*(n-i)*g); a=[(c[0]+s[0]*q*w/2+dx*e,c[1]+s[1]*q*w/2+dy*e) for q,e in((-1,-T),(1,-T),(1,T),(-1,T))]; X=[p[0] for p in a]; Y=[p[1] for p in a]; box(m,min(X),max(X),min(Y),max(Y),z-.12,z)
    for q in(-1,1):
        o=(s[0]*q*w/2,s[1]*q*w/2); lo=(x-dx*(n+.55)*g+o[0],y-dy*(n+.55)*g+o[1]); hi=(x+o[0],y+o[1])
        V=[(*lo,z0),(lo[0]+dx*.62,lo[1]+dy*.62,z0),(*hi,z0+H-.5),(*hi,z0+H)]; k=np.cross(np.subtract(V[1],V[0]),np.subtract(V[3],V[0]))
        for e in(-.05,.05): f=(k@np.array((s[0]*e,s[1]*e,0.)))<0; KEEP.add(CID[0]); quad('paint',[(v[0]+s[0]*e,v[1]+s[1]*e,v[2]) for v in V][::-1 if f else 1],[(0,0)]*4)
        tube('paint',[(*lo,z0),(*lo,z0+3.0),(hi[0],hi[1],z0+H+3.3)]+([] if n<5 else [(hi[0]+dx*.3,hi[1]+dy*.3,z0+H+3.3),(hi[0]+dx*.3,hi[1]+dy*.3,z0+H)]),.07,6)
def rungs(x,y,z0,z1,nx,ny,w=.72,top=3.2,r=.075,zs=None):
    """vertical iron ladder; (nx,ny) points from the ladder to the climber"""
    s=(-ny,nx)
    for q in(-w,w):
        a=(x+s[0]*q,y+s[1]*q); tube('paint',[(*a,z0),(*a,z1),(*a,z1+top*.8),(a[0]-nx*.35,a[1]-ny*.35,z1+top),(a[0]-nx*1.2,a[1]-ny*1.2,z1+top),(a[0]-nx*1.5,a[1]-ny*1.5,z1+top*.8),(a[0]-nx*1.5,a[1]-ny*1.5,z1)] if top else [(*a,z0),(*a,z1)],r,6)
        for z in np.arange(z0+2.,z1,6.): tube('paint',[(*a,z),(a[0]-nx*.45,a[1]-ny*.45,z)],.05,5,cap=False)
    n=int(round((z1-z0)/1.)); [tube('paint',[(x-s[0]*w,y-s[1]*w,z),(x+s[0]*w,y+s[1]*w,z)],min(.055,r),6,cap=False) for z in zs or [z0+(z1-z0)*k/n for k in range(1,n+(1 if top else 0))]]
G1=[(28.5,-159.9,-1,0),(-28.5,-159.9,1,0),(-14.3,-60.,0,-1),(22.3,-104.6,0,-1)]
[steps(*g) for g in G1]; inn=lambda P,e,c=False:(lambda q:q+q[:1] if c else q)([tuple(np.array(p)-np.array(n)*e) for p,n in zip(P,geo.offs(np.array(P,float),c))])   # rail a little inside the lip
RR=dict(h=3.3,bars=(1.25,2.3),gap=5.5); railgap(inn([(25.4,-163.4)]+SB_,.45),RH+.02,G1,**RR); railgap(inn(PB_+[(-19.8,-163.4)],.45),RH+.02,G1,**RR)
# the raised roof over the smoking room, from Barker's two photographs: planks at 2.75, a white coaming with a deep shadow and a half round below it, broken at the steps
for p,q in zip(SR,SR[1:]+SR[:1]): F,L=LN(p,q); n=max(1,round(L/22)); [rect('white',F,L*k/n,L*(k+1)/n,0,RSM,0,sc=(8,10)) for k in range(n)]
def cuts(P,G):
    """a closed outline without its gates: the open lines between them. G: (x, y, half width)"""
    Q=[np.array(p[:2],float) for p in P]; Q.append(Q[0]); s=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(Q,Q[1:])])]; T_=s[-1]; g=[]
    for x,y,w in G:
        d=[]
        for a,b,c in zip(Q,Q[1:],s): t=float(np.clip((np.array((x,y))-a)@(b-a)/((b-a)@(b-a)),0,1)); d.append((float(np.linalg.norm(a+(b-a)*t-(x,y))),c+t*float(np.linalg.norm(b-a))))
        c=min(d)[1]; g.append((c-w,c+w))
    g.sort(); at=lambda v:tuple(float(np.interp(v%T_,s,[q[i] for q in Q])) for i in(0,1)); out=[]
    for i,(a,b) in enumerate(g): e=g[i+1][0] if i+1<len(g) else g[0][0]+T_; out.append([at(b)]+[tuple(map(float,Q[k%(len(Q)-1)])) for k,v in sorted([(k,c) for k,c in enumerate(s[:-1])]+[(k+len(Q)-1,c+T_) for k,c in enumerate(s[:-1])],key=lambda z:z[1]) if b+.02<v<e-.02]+[at(e)])
    return out
def band(m,P,prof):
    """closed section carried along an open line on the deck: prof = (inwards from the line, height)"""
    n=geo.offs(np.array(P,float),False); strip_(m,[[(p[0]-k[0]*o,p[1]-k[1]*o,z) for o,z in prof] for p,k in zip(P,n)])
def strip_(m,rows): grid(m,[list(r)+[r[0]] for r in rows],[[(0,0)]*(len(rows[0])+1)]*len(rows)); [add(m,list(rows[k]),[tuple(range(len(rows[k])))],[[(0,0)]*len(rows[k])]) for k in(0,-1)]
G2=[(15.15,-328.7,1.05),(-14.93,-328.7,1.03),(16.2,-262.7,1.05),(-16.9,-262.7,1.05)]
for P in cuts(SR,G2): band('paint',P,[(-.20,2.42),(-.20,3.21),(-.15,3.26),(.17,3.26),(.22,3.21),(.22,RSM-.02),(0.,2.42)])
for x,y,w in G2: s=1 if y<-300 else -1; box('paint',x-w,x+w,*sorted((y-s*.20,y+s*.02)),2.42,2.71); box('teakw',x-w,x+w,*sorted((y-s*.23,y+s*.02)),2.71,RSM)   # the sill of a gate
sweep('seam',[(*p,2.33) for p in SR[::-1]],[(-.012,-.10),(-.012,.09)],closed=True); sweep('paint',[(*p,2.16) for p in SR[::-1]],[(0,-.09),(-.07,-.07),(-.10,0),(-.07,.07),(0,.09)],closed=True)
def railp(P,z,h=3.35,bars=(1.25,2.28),m='paint'):
    """rail whose stanchions stand where the photographs show them; z: one height or one for each place"""
    Z=[z]*len(P) if np.isscalar(z) else list(z); k=stanchion(h,bars,None)
    for i,p in enumerate(P): a,b=P[max(0,i-1)],P[min(len(P)-1,i+1)]; put(k,float(p[0]),float(p[1]),float(Z[i]),math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])))
    [tube(m,[(*p[:2],q+v) for p,q in zip(P,Z)],r,n,cap=False) for v,r,n in [(b,.036,5) for b in bars]+[(h,.055,6)]]
sx=lambda y:28.0+.45*(y+327.9)/64.; YR=[-327.7,-322.4,-317.1,-311.8,-306.5,-301.2,-295.9,-290.6,-285.3,-280.,-274.7,-269.4,-265.2]
railp([(16.2,-328.35),(21.1,-328.35),(26.5,-328.35)]+[(sx(y),y) for y in YR]+[(27.2,-263.2),(22.3,-263.2),(17.25,-263.2)],RSM); railp([(-15.96,-328.35),(-21.17,-328.35),(-26.2,-328.35)]+[(-28.0,y) for y in YR]+[(-26.8,-263.2),(-22.4,-263.2),(-17.95,-263.2)],RSM)
railp([(x,-328.35) for x in(14.1,9.1,4.6,0.,-4.6,-9.2,-13.87)],RSM); railp([(15.15,-263.2),(10.5,-263.2)],RSM); railp([(-15.85,-263.2),(-9.8,-263.2)],RSM)
SHOW('chain')   # a length of chain with its hook, hanging by a stanchion
for k in range(11): o=np.array((.045,0,0)) if k%2 else np.array((0,.045,0)); c=np.array((0,0,-.12-.21*k)); d=np.array((0,0,.15)); tube('iron',[c+d*.7+o*.5,c+d*.4+o,c-d*.4+o,c-d*.7+o*.5,c-d*.7-o*.5,c-d*.4-o,c+d*.4-o,c+d*.7-o*.5,c+d*.7+o*.5],.022,4,cap=False)
MAIN(); put('chain',28.22,-328.0,4.95,0.)   # seen on the corner stanchion to starboard; it closed one of the gates, a guess
def asteps(x,y,s):
    """the four steps to the after raised roof (Barker, both sides): dark strings 2 ft 1 in. over all, one bent hand rail on each. y: face of the deck, s: which way the foot lies"""
    w=1.025
    for z,a in((.45,2.72),(1.0,2.03),(1.55,1.34),(2.13,.62)): box('teakw',x-w+.05,x+w-.05,*sorted((y+s*(a-.40),y+s*(a+.36))),z-.11,z)
    for q in(-1,1):
        X=x+q*(w-.05); box_=[(y+s*3.42,0.),(y+s*2.62,0.),(y+s*.02,2.08),(y+s*.02,RSM-.02),(y+s*.10,RSM-.02)]; strip_('benchw',[[(X+e,*p) for p in box_] for e in(-.055,.055)])
        L_=((.94,5.05),(1.76,3.77),(2.47,2.52),(2.75,2.14),(2.60,1.76),(2.17,1.38)) if x<0 else ((1.13,4.91),(2.09,3.55),(2.84,2.24),(3.24,1.80),(3.14,1.55),(2.55,1.40)); tube('greyp',crom([(X+q*.03,y-s*.24,RSM+3.27),(X+q*.05,y+s*.10,RSM+3.18)]+[(X+q*.06,y+s*d,z) for d,z in L_]+[(X+q*.03,y+s*1.74,1.36)],3),.058,7)
[asteps(x,y,-1 if y<-300 else 1) for x,y,w in G2]
# ---- deckhouses. Openings that lead into a room are real ones; all other windows and doors are shut
def openwall(m,p,q,z1,doors=(),plinth=1.6,dj=-.35):
    """one outside wall with openings into rooms: doors = [(place along the wall, width, height, space)]"""
    F,L=LN(p,q); H=[(c-w/2,c+w/2,-1.,h) for c,w,h,to in doors]; n=max(1,round(L/24)); e=np.linspace(0,L,n+1); [wallr(m,F,a,b,0,z1,[(max(x0,a),min(x1,b),c,d) for x0,x1,c,d in H if x1>a and x0<b],sc=(8,10)) for a,b in zip(e,e[1:])]
    x=[-.04]+[v for h in sorted(H) for v in(h[0]-.24,h[1]+.24)]+[L+.04]; [slab('paint',F,a,b,0,plinth,0,.05) for a,b in zip(x[::2],x[1::2]) if b-a>.05]
    for c,w,h,to in doors: opening(F,c-w/2,c+w/2,h,d=dj); way(F,c,w,h,to); slab('brass',F,c-w/2,c+w/2,.0,.04,dj,.02)
    return F
# the officers' house stands in rooms/_house.py, which is run further down
# first class entrance and gymnasium
ES=[-19.6,-13.5,-6.3,-.3]; EP=[-25.1,-17.7,-11.8,-6.,.3]; GY=[-38.25-6.*i for i in range(6)]   # six windows: the room inside, Browne's photograph beside the gymnasium, and The Shipbuilder's profile
F=openwall('white',(28.3,-28.4),(28.3,3.3),HE,[(28.4-26.,2.5,6.8,'stairs2')],plinth=1.3); on('archg',F,*[y+28.4 for y in ES]); on('lampo',F,28.4-9.9)
F=openwall('white',(-28.3,3.3),(-28.3,-28.4),HE); on('archg',F,*[3.3-y for y in EP]); on('lampo',F,3.3+8.9)
openwall('white',(28.3,3.3),(22.8,3.3),HE); openwall('white',(-22.8,3.3),(-28.3,3.3),HE); F=openwall('white',(-28.3,-28.4),(-10.4,-28.4),HE,[(28.3-25.4,2.5,6.8,'stairs2')]); on('lampo',F,5.4)
F=openwall('white',(28.3,-76.),(28.3,-28.4),HE,[(76-33.5,2.4,6.9,'gym')],plinth=1.3); on('archg',F,*[y+76 for y in GY]); on('lampo',F,76-47.25,v=-.44); slab('paint',F,76-34.7,76-32.3,0,.66,-.35,.05); slab('brass',F,76-34.7,76-32.3,.66,.68,-.35,.06); SOLID.append((28.3,30.72,-32.40,-32.24,.66,6.9,(0,0,0,0)))   # sill, and the leaf that stands open at its forward side (rooms/gym.py), as in Browne's photograph
for a,b in zip(GY,GY[1:]):   # white hand rail between the windows (photograph of T. W. McCawley, April 1912)
    p=[F(76+(a+b)/2+q,3.55,d) for q,d in((-1.15,0),(-1.15,.2),(1.15,.2),(1.15,0))]; tube('paint',p,.05,6)
tube('paint',[F(76+y,3.45,d) for y,d in((-36.7,0),(-36.7,.2),(-34.95,.2),(-34.95,0))],.05,6)
F=openwall('white',(-10.4,-28.4),(-10.4,-60.),HE); on('louv',F,9.,24.); shutdoor(F,16.5); F=openwall('white',(-10.4,-60.),(-10.4,-76.),HE,plinth=RH); on('louv',F,8.,v=RH-.4); F=openwall('white',(-10.4,-76.),(28.3,-76.),HE,plinth=RH); on('port',F,14.,20.,v=RH-.4); shutdoor(F,8.,RH); on('arch',F,22.55+10.4)
KX,KA,KF,KR=31.0,-35.7,-23.96,1.1; SX=31.45; arc_=lambda d:[(KX-KR+(KR-d)*math.sin(a),KA+KR-(KR-d)*math.cos(a)) for a in np.linspace(0,math.pi/2,7)]; CANO=[(28.3,KA)]+arc_(0.)+[(KX,KF),(28.3,KF)]   # the roof runs out over the two doors, with the same edge and the same rail round it. Barker's starboard picture gives the same reach
for m_,z_,k_ in(('roof',HE+.1,1),('paint',HE-.72,-1)): KEEP.add(CID[0]); add(m_,[(*p,z_) for p in CANO],[tuple(range(len(CANO)))[::k_]],[[(p[0]/4,p[1]/2) for p in CANO][::k_]])
roofs([(-28.3,28.3,-28.4,3.3),(-10.4,28.3,-76,-28.4)],HE+.1); sweep('paint',[(*p,HE) for p in ([(22.8,3.3),(-28.3,3.3),(-28.3,-28.4),(-10.4,-28.4),(-10.4,-76.),(28.3,-76.)]+CANO+[(28.3,3.3)])[::-1]],[(0,-.80),(-.28,-.78),(-.34,-.72),(-.34,-.50),(-.16,-.47),(-.16,-.33),(-.52,-.30),(-.52,.10),(-.42,.18),(0,.18)],closed=True)   # a board, a dark gap and a strip under it
rail([(22.8,3.),(28.,3.),(28.,KF-.3),(KX-.3,KF-.3),(KX-.3,KA+KR)],HE+.18,3.2,(1.6,),gap=6.); rail(arc_(.3)[::-1],HE+.18,3.2,(1.6,),ends=False); rail([(KX-KR,KA+.3),(28.,KA+.3),(28.,-75.7),(-10.1,-75.7),(-10.1,-28.1),(-28.,-28.1),(-28.,3.),(-22.8,3.)],HE+.18,3.2,(1.6,),gap=6.)
def porch(X,s,y0,yw,z=8.6,d=4.6,sign=0,ww=None):
    """entrance porch: rounded canopy on a windbreak wall at yw"""
    P=[(X,y0)]+[(X+s*(d-1.8+1.8*math.sin(a)),y0+1.8-1.8*math.cos(a)) for a in np.linspace(0,np.pi/2,6)]+[(X+s*d,yw),(X,yw)]; k=-1 if s<0 else 1
    for m,v,f in(('roof',z+.62,k),('paint',z,-k)): KEEP.add(CID[0]); add(m,[(*p,v) for p in P],[tuple(range(len(P)))[::f]],[[(p[0]/4,p[1]/4) for p in P][::f]])
    path=[(*p,z) for p in P[:-1]]; path=path if s<0 else path[::-1]; sweep('paint',path,[(0,0),(-.12,0),(-.22,.12),(-.22,.46),(-.1,.62),(0,.62)]); w_=ww or d; box('paint',*sorted((X,X+s*w_)),yw-.12,yw+.12,.0,z); tube('paint',[(X+s*(w_-.02),yw,0),(X+s*(w_-.02),yw,z)],.16 if not ww else .12,8); on('lampo',WY(yw-.12,-1),X+s*(2.3 if not ww else 1.2),v=.2)
    x0,x1=sorted((X+s*(w_+.14),X+s*(w_+(3.2 if not ww else 2.05)))); zs=(z-.55,z+.15) if not ww else (z-.80,z-.36)
    if sign is None: return
    for Y,k in((yw+.06,1),(yw-.06,-1)): a,b=(x1,x0) if k>0 else (x0,x1); quad('sign',[(a,Y,zs[0]),(b,Y,zs[0]),(b,Y,zs[1]),(a,Y,zs[1])],[(0,.5+sign*-.5),(1,.5+sign*-.5),(1,1-sign*.5),(0,1-sign*.5)])
    box('iron' if not ww else 'paint',x0-.04,x1+.04,yw-.055,yw+.055,zs[0]-.05,zs[1]+.05)
for yw in(-31.2,-24.1): box('paint',28.3,SX,yw-.12,yw+.12,.0,HE-.70); box('paint',28.3,SX+.04,yw-.17,yw+.17,0,.24); tube('paint',[(SX-.02,yw,0),(SX-.02,yw,HE-.70)],.13,8)   # two wind screens, one beside each door
box('paint',29.17,29.83,-31.52,-31.31,9.22,9.36); lathe('lampg',[(.21,.0),(.20,-.08),(.13,-.17),(0,-.20)],(29.5,-31.52,9.22),14); tube('paint',[(29.5,-31.31,9.29),(29.5,-31.75,9.29)],.05,6)   # a small dim fitting close under the roof, no bright lamp (Browne)
box('paint',31.56,32.92,-31.255,-31.145,7.38,7.94); [quad('sign',[(a,Y,7.42),(b,Y,7.42),(b,Y,7.90),(a,Y,7.90)],[(0,.5),(1,.5),(1,1),(0,1)]) for a,b,Y in((32.88,31.60,-31.14),(31.60,32.88,-31.26))]   # the white board stands out from the first of them; its words are a guess
# casing house round the third funnel, with the officers' mess, its pantry and a store against it
def shut(P,z1,win=(),z0=0.,m='white',rf=True,rl=True,skip=(),pl=1.6):
    """closed deckhouse on an outline; win: (side, how far along, kind)"""
    FF=outside(m,P,z0,z1,skip=skip,plinth=pl)
    for i,u,k in win: F=FF[i][0]; shutdoor(F,u,z0) if k=='door' else steeldoor(F,u,z0,h=min(6.5,z1-z0-.62)) if k=='steel' else on(k,F,u,v=z0)
    if rf: area('roof',[P],z1+.1,sc=(4.,2.)); cornice(P,z1)
    if rl: rail(inn(P,.3,True),z1+.18,3.2,(1.6,),gap=6.)
    return FF
shut([(11.2,-193.9),(11.2,-147.),(-10.2,-147.),(-10.2,-193.9)],HC,[(0,2.6,'door'),(0,34.,'louv'),(2,11.,'louv'),(2,40.,'door'),(2,33.5,'louv'),(3,5.,'louv'),(3,16.,'louv'),(1,10.7,'louv')])
shut([(25.4,-181.5),(25.4,-163.4),(11.2,-163.4),(11.2,-181.5)],HC,[(0,4.5,'arch'),(0,12.,'arch'),(3,9.,'arch')],skip=(2,)); shut([(17.9,-188.8),(17.9,-181.5),(11.2,-181.5),(11.2,-188.8)],HC,[(0,3.6,'door'),(3,3.2,'louv')],skip=(1,2),rl=False); shut([(-10.2,-175.4),(-10.2,-163.4),(-19.8,-163.4),(-19.8,-175.4)],HC,[(2,6.,'door'),(3,4.,'louv')],skip=(0,))
# tank rooms with the engine room's skylight between them, dome over the after stairs
DE=231.0-205.1   # way in to the engine room: a passage through the after end of the port tank room (an adjustment, the real one is not recorded)
FF=outside('white',U2,0,HT,holes={2:[(DE-1.25,DE+1.25,-1.,6.5)]}); [on('arch',FF[i][0],*u) for i,u in((0,(14.9,20.9)),(2,(6.5,12.5)),(1,(5.,11.,17.,29.,35.,41.)))]; [shutdoor(FF[i][0],u) for i,u in((0,8.9),(2,18.9))]; [on('lampo',FF[i][0],u) for i,u in((0,12.),(2,15.8))]
SLIM=[(0,-.16),(-.10,-.15),(-.20,-.06),(-.20,.05),(-.14,.10),(.14,.10)]   # the thin edge these after houses have
def slimroof(P,z,m='roof'): area(m,[P],z,sc=(4.,2.)); sweep('paint',[(*p,z-.04) for p in P[::-1]],SLIM,closed=True)
SHOW('archs'); archwin(LF,1.13,3.9,2.45); MAIN()   # the smaller arched windows of this wall
F=FF[3][0]; on('archs',F,22.9-13.6,22.9+16.2); on('port',F,22.9-19.2,22.9+19.4,v=1.35); rungs(-10.885,-233.25,0.,HT+.1,0,-1,w=.415,top=0,r=.05,zs=[1.02+1.07*k for k in range(8)]); slimroof(U2,HT+.15)
railp([(x,-232.6) for x in(-8.93,-4.35,.1,4.8,9.5,14.17,18.82)]+[(20.2,-232.6),(20.2,-229.)],HT+.16,3.35,(2.3,))   # after edge only: Barker shows no rail on the port half
outside('white',U3,0,5.,skirt=False,skip=(1,)); slimroof(U3,5.1)
opening(FF[2][0],DE-1.25,DE+1.25,6.5); steeldoor_=LN((-23.05,-232.35),(-25.45,-232.75))[0]; slab('paint',steeldoor_,0,2.35,.12,6.45,-.12,0); [tube('steelg',[steeldoor_(2.1,v,-.02),steeldoor_(2.3,v+.14,.16)],.045,5) for v in(1.6,3.6,5.6)]
rect('roof',FL(.02),-22.95,-2.,-232.55,-229.35,0); rect('white',lambda u,v,d:(u,v,7.3-d),-22.95,-2.,-232.55,-229.35,0,sc=(8,10)); rect('white',WY(-232.55,1),-22.95,-2.,0,7.3,0,sc=(8,10)); EF=WY(-229.35,-1); wallr('white',EF,-22.95,-2.,0,7.3,[(-5.3,-2.7,-1.,6.5)],sc=(8,10)); rect('white',WX(-2.,-1),-232.55,-229.35,0,7.3,0,sc=(8,10)); opening(EF,-5.3,-2.7,6.5); way(EF,-4.,2.6,6.5,'engine')
def skylight(x0,x1,y0,y1,z,h,r,n,m='paint',axis='y'):
    """glazed box: low coaming, sloping lights hinged at the ridge"""
    box(m,x0,x1,y0,y1,z,z+h,skip='+z'); xm=(x0+x1)/2; ym=(y0+y1)/2
    S=[[(x0,y0),(xm,y0),(xm,y1),(x0,y1)],[(x1,y0),(x1,y1),(xm,y1),(xm,y0)]] if axis=='y' else [[(x0,y0),(x1,y0),(x1,ym),(x0,ym)],[(x0,y1),(x0,ym),(x1,ym),(x1,y1)]]
    zf=(lambda p:z+h+(r if abs(p[0]-xm)<1e-6 else 0)) if axis=='y' else (lambda p:z+h+(r if abs(p[1]-ym)<1e-6 else 0))
    for P in S:
        V=np.array([(*p,zf(p)) for p in P]); k=np.cross(V[1]-V[0],V[2]-V[0]); V=V if k[2]>0 else V[::-1]; KEEP.add(CID[0]); quad('glass',V,[(0,0)]*4)
        lo=[v for v in V if v[2]<z+h+.01]; hi=[v for v in V if v[2]>z+h+.01]; hi=hi if np.linalg.norm(hi[0]-lo[0])<np.linalg.norm(hi[1]-lo[0]) else hi[::-1]
        for t in np.linspace(0,1,n+1): a,b=lo[0]+(lo[1]-lo[0])*t,hi[0]+(hi[1]-hi[0])*t; tube(m,[a+(0,0,.05),b+(0,0,.05)],.10,5)
        tube(m,[lo[0]+(0,0,.04),lo[1]+(0,0,.04)],.11,5)
    if axis=='y': [add(m,[(x0,y,z+h),(x1,y,z+h),(xm,y,z+h+r)],[(0,1,2) if y==y0 else (1,0,2)],[[(0,0)]*3]) for y in(y0,y1)]; tube(m,[(xm,y0,z+h+r+.05),(xm,y1,z+h+r+.05)],.14,6)
    else: [add(m,[(x,y0,z+h),(x,y1,z+h),(x,ym,z+h+r)],[(1,0,2) if x==x0 else (0,1,2)],[[(0,0)]*3]) for x in(x0,x1)]; tube(m,[(x0,ym,z+h+r+.05),(x1,ym,z+h+r+.05)],.14,6)
skylight(-9.2,10.6,-253.8,-233.5,5.1,.72,.42,6)   # over the after stairs, which climbed no higher than A Deck: low, as both photographs show
def engskl(x0=-7.7,x1=8.2,y0=-227.5,y1=-206.4,ze=11.,zt=13.4,xa=-2.35,xb=3.3):
    """engine room skylight: a white hood on posts, open below the eaves. In both photographs its lights stand open, raised above the level, two on each side with a bar in the middle"""
    z=HT+.15; box('gloom',x0+.45,x1-.45,y0+.45,y1-.45,z,ze,skip='-z'); box('paint',x0+.1,x1-.1,y0+.1,y1-.1,z,z+.35,skip='-z')
    strip_('paint',[[(x0,y,ze-.12),(x0,y,ze+.06),(xa,y,zt),(xb,y,zt),(x1,y,ze+.06),(x1,y,ze-.12)] for y in(y0,y1)])
    [box('paint',x-.08,x+.08,y-.08,y+.08,z+.3,ze) for x in(-5.35,.2,5.75) for y in(y0+.2,y1-.2)]
    [box('paint',x-.05,x+.05,y0+5.2,y1-.02,z,ze-.13) for x in(x0+.09,x1-.09)]   # the sides are closed by pale plating, except the aftermost light
    for h,o,e,t in(((-3.25,13.04),(-8.75,14.26),x0,xa),((3.85,13.30),(9.05,14.60),x1,xb)):
        ym=(y0+y1)/2; s=1 if o[0]>0 else -1
        for a,b in((y0+.05,ym-.12),(ym+.12,y1-.05)):
            V=[(*h,a),(*o,a),(*o,b),(*h,b)]; V=[(p[0],p[2],p[1]) for p in V][::s]; KEEP.add(CID[0]); quad('glass',V,[(0,0)]*4); KEEP.add(CID[0]); quad('gloom',[(x,y,z_-.05) for x,y,z_ in V[::-1]],[(0,0)]*4)
            A=lambda q,y:(q[0],y,q[1]); [tube('paint',[A(h,y),A(o,y)],.095,6) for y in(a,b)]; [tube('paint',[A(q,a),A(q,b)],.095,6) for q in(h,o)]; tube('paint',[A(h,(a+b)/2),A(o,(a+b)/2)],.075,6)
            f=lambda k:(e+(t-e)*k,ze+.06+(zt-ze-.06)*k+.04); g=[(*f(k),y) for k,y in((.10,a+.4),(.10,b-.4),(.80,b-.4),(.80,a+.4))]; g=[(p[0],p[2],p[1]) for p in g]; KEEP.add(CID[0]); quad('gloom',g if s<0 else g[::-1],[(0,0)]*4)   # the opening in the slope under it
engskl()
# platform on top of the skylight with a plain rail round it, five posts on each side: the same posts found in both photographs, x -1.8 to 2.2 and y -228.1 to -206.6. No walk leads from it to the funnel or to the fan house
box('grate',-2.0,2.45,-228.25,-206.45,14.0,14.1,skip=''); [box('paint',x-.13,x+.13,-228.3,-206.4,13.38,14.0) for x in(-1.78,.23,2.24)]
PLY=[-228.1,-222.6,-217.2,-212.,-206.65]; railp([(-1.78,y) for y in PLY],14.1,3.42,()); railp([(2.24,y) for y in PLY],14.1,3.42,()); [tube('paint',[(-1.78,y,17.52),(2.24,y,17.52)],.055,6,cap=False) for y in(PLY[0],PLY[-1])]
def dome(x,y,rx,ry,z):
    """glazed housing over a staircase dome"""
    E=lambda k,h,n=36:[(x+k*rx*math.cos(a),y+k*ry*math.sin(a),h) for a in np.linspace(0,2*np.pi,n+1)]; pr=[(1.06,z),(1.06,z+1.6),(1.12,z+1.75),(1.12,z+1.95),(1.0,z+2.)]; G=np.array([E(*p) for p in pr]).transpose(1,0,2); grid('paint',G,[[(0,0)]*5]*37); G=np.array([E(math.cos(t),z+2+3.4*math.sin(t)) for t in np.linspace(0,1.45,7)]).transpose(1,0,2); grid('lampg',G,[[(0,0)]*7]*37)
    for i in range(0,36,2): tube('paint',G[i]+np.array((0,0,.03)),.07,4,cap=False)
    for j in(2,4): tube('paint',G[:,j]+np.array((0,0,.03)),.06,4,cap=False)
dome(0.,-8.2,8.8,8.2,HE+.1)
import importlib; sys.path.insert(0,'rooms'); M_=dict(M); PR=importlib.import_module('_prom'); [M.__setitem__(k,v) for k,v in M_.items()]   # the steamer chairs of A Deck; this file's own colours stay
def cowl(h=6.,r=.8,m='paint',post=None):
    """round cowl ventilator, its mouth to +x"""
    p_=post or r*.62; c=[(0,0),(0,h*.55),(0,h*.85),(.25*r,h*1.02),(.9*r,h*1.12),(1.7*r,h*1.13)]; rr=[p_,p_,p_*1.06,max(r*.85,p_*1.1),r*1.08,r*1.3]; tube(m,[(d,0,v) for d,v in c],rr,14,cap=False); T=np.linspace(0,6.283,15); PR.toward(m,[[(x*r,q*r*math.cos(t),h*1.13+q*r*.965*math.sin(t)) for x,q in((1.70,1.27),(1.35,1.04),(.8,.84),(.35,.74))] for t in T],[[(0,0)]*4]*15,(1,0,0)); PR.toward('gloom',[[(.36*r,q*r*math.cos(t),h*1.13+q*r*.965*math.sin(t)) for q in(.75,0.)] for t in T],[[(0,0)]*2]*15,(1,0,0)); tube(m,[(1.70*r,1.29*r*math.cos(t),h*1.13+1.24*r*math.sin(t)) for t in np.linspace(0,6.283,17)],.05,5,cap=False); tube(m,[(p_*1.05*math.cos(t),p_*1.05*math.sin(t),h*.5) for t in np.linspace(0,6.283,13)],.06,5,cap=False)
SHOW('cowlb'); cowl(6.9,1.287,post=.87); SHOW('cowlt'); cowl(3.94,.80,post=.70); SHOW('cowlf'); cowl(11.85,.80,post=.66); SHOW('cowls'); cowl(8.9,.62,post=.5); MAIN(); solid('cowlf',[(-.8,.8,-.8,.8,0,6.)]); solid('cowls',[(-.6,.6,-.6,.6,0,6.)])
put('cowlb',-11.1,-229.0,HT+.12,-90.); put('cowlb',11.6,-229.0,HT+.12,-90.); [put('cowlf',s*27.6,-165.2,0.,-90.) for s in(1,-1)]; put('cowls',-25.6,-165.4,0.,-90.)   # mouths aft. The two pairs were found as mirror images in the two photographs; the small one shows to port only
# on the roof of the tank rooms, all seen in Barker's photographs, their purpose not recorded: a guess that they belong to the ventilation
strip_('paint',[[(o[0],-231.6,o[1]),(i[0],-231.6,i[1]),(i[0],-228.6,i[1]),(o[0],-228.6,o[1])] for o,i in(((-22.75,HT+.1),(-21.1,HT+.1)),((-22.72,10.83),(-21.07,10.76)),((-22.71,11.1),(-18.82,10.76)),((-22.32,12.2),(-18.8,11.46)),((-21.64,13.19),(-18.78,12.08)),((-20.9,13.63),(-18.6,12.14)),((-20.06,13.83),(-18.36,12.14)),((-19.23,13.95),(-18.18,12.14)),((-17.3,13.92),(-17.54,12.03)),((-16.66,13.61),(-16.95,11.65)),((-15.76,13.04),(-16.3,11.2)),((-14.85,12.4),(-15.75,10.86)),((-14.03,11.8),(-15.2,10.5)),((-13.31,11.18),(-14.78,10.1)),((-12.91,10.58),(-14.66,9.8)),((-12.9,HT+.1),(-14.65,HT+.1)))])   # outline read off the photograph
tube('paint',crom([(-20.75,-232.2,10.38),(-19.,-232.2,10.33),(-17.18,-232.2,10.28),(-16.54,-232.2,10.06),(-16.38,-232.2,9.7),(-16.38,-232.2,9.1)],3),.236,9); box('paint',-23.05,-18.33,-229.6,-226.6,14.5,16.); [box('paint',x-.1,x+.1,-228.2,-228.0,HT+.1,14.5) for x in(-21.67,-19.5)]; tube('paint',[(-17.74,-227.,HT+.1),(-17.74,-227.,13.)],.05,5)
for s,y0 in((1,-211.4),(-1,-211.4)): box('paint',*sorted((s*22.4,s*24.35)),y0-1.2,y0+1.2,8.35,11.9 if s>0 else 12.1); s>0 and poly('gloom',WY(y0-1.2,-1),arch(23.35,9.1,.55,.5,10),.03)
strip_('paint',[[(19.95,y,HT+.1),(19.95,y,12.8),(21.9,y,12.8),(23.05,y,11.65),(23.05,y,HT+.1)] for y in(-230.2,-226.6)]); box('paint',16.7,18.0,-229.8,-228.6,10.6,11.7); [box('paint',x-.07,x+.07,-229.3,-229.1,HT+.1,10.6) for x in(16.95,17.75)]
tube('paint',[(12.3,-228.6,10.2),(19.2,-228.6,10.2)],.33,9); [lathe('paint',[(.42,0),(.42,.9),(.62,1.05),(.62,1.35),(.35,1.6),(0,1.65)],(x,-229.4,HT+.1),12) for x in(12.7,13.9,18.9)]
# house on the raised roof over the smoking room: deck games, second class cloak room, deck store, fan room
FF=outside('white',FH,RSM,9.28,skirt=False); slimroof(FH,9.42); F1_,F7_,F13=FF[1][0],FF[7][0],FF[13][0]   # port side: u = -262.7-y; after face: u = x+8.23; starboard side: u = y+307
railp([(10.0,-294.6),(10.0,-299.8),(10.0,-304.5),(9.5,-307.75),(5.45,-308.1),(1.1,-308.1),(-1.2,-308.1),(-5.3,-308.1),(-8.95,-307.75),(-9.33,-302.9),(-9.33,-298.3),(-9.33,-293.4)],9.42,3.12,())
rungs(7.32,-308.66,RSM,9.28,0,-1,w=.45,top=0,r=.045,zs=(3.5,4.54,5.58,6.62,7.65,8.69)); put('lampo',1.56,-309.6,1.06,180.); tube('paint',[(1.56,-308.25,8.36),(1.56,-309.62,8.36)],.09,8)   # a deck lamp on a long bracket: it stands clear in the starboard picture and is hidden by the corner of the entrance in the port one, so it stands well off the wall

def vent_(F,a,b,c,e,m='grate',n=0,wd=.07):
    """small dark opening in a white frame, n slats or bars before it (upright when n is negative)"""
    slab(m,F,a,b,c,e,0,.03); frame('paint',F,a,b,c,e,[(-wd,0),(-wd,.09),(0,.09),(0,.03)]); [slab('paint',F,a,b,c+(e-c)*(k+.5)/n-.03,c+(e-c)*(k+.5)/n+.03,.03,.08) for k in range(max(0,n))]; [slab('paint',F,a+(b-a)*(k+1)/(1-n)-.03,a+(b-a)*(k+1)/(1-n)+.03,c,e,.03,.08) for k in range(max(0,-n))]
vent_(F7_,8.23-1.86,8.23-1.06,7.26,7.86,'greyp'); vent_(F7_,8.23-1.76,8.23-.90,8.45,8.65,'greyp'); tube('greyp',[(-2.66,-308.56,5.2),(-2.66,-308.56,7.0)],.22,10); [ball('greyp',(-2.66,-308.56,z),(.22,.22,.16),n=4,m=10) for z in(5.2,7.0)]; tube('iron',[(-2.6,-308.5,7.1),(-2.5,-308.4,7.5)],.05,5); [ball('paint',(x,-308.5,8.05),(.16,.2,.2),n=4,m=8) for x in(-6.35,-5.6)]   # the dark cylinder may be a fire extinguisher: a guess
box('benchw',4.0,6.02,-309.95,-308.32,RSM,5.15); box('benchw',3.92,6.12,-310.05,-308.30,5.15,5.32)   # dark chest beside the folded chairs
def leaf_(F,a,b,z0,z1): slab('paint',F,a,b,z0,z1,0,.07); frame('paint',F,a,b,z0,z1,[(.11,0),(.11,.10),(.02,.10),(.02,.07)])
def grip_(F,u,z0=5.,z1=7.): tube('iron',[F(u,z0,.17),F(u,z1,.17)],.055,6); tube('iron',[F(u,(z0+z1)/2-.1,.02),F(u,(z0+z1)/2-.1,.20)],.05,5)
for F,at,drs,gr,lm,pn in((F13,lambda y:y+307.,((-306.95,-305.05),(-302.35,-299.95)),(-307.3,-302.1),((-303.3,1.01),(-291.2,1.07)),((-292.7,-290.9),(-289.8,-287.6),(-286.9,-284.7))),(F1_,lambda y:-262.7-y,((-299.9,-297.6),),(-300.4,),((-303.,1.25),(-286.9,1.2)),((-290.5,-288.7),(-287.5,-285.8),(-284.8,-283.1)))):
    for a,b in drs: leaf_(F,*sorted((at(a),at(b))),RSM+.42,8.02)   # white doors with long dark handles
    [grip_(F,at(y)) for y in gr]; [on('lampo',F,at(y),v=v) for y,v in lm]
    for a,b in pn: vent_(F,*sorted((at(a),at(b))),3.92,6.62,'gloom',0,.10)   # three dark openings
    on('louv',F,at(-278.),v=RSM+.5); steeldoor(F,at(-268.9),RSM,h=5.9)
[slab('gloom',F13,307.-301.5,307.-300.25,z-.085,z+.085,.07,.09) for z in 7.91-.285*np.arange(6)]; [slab('iron',F13,307.+a,307.+b,c,e,0,.10) for a,b,c,e in((-299.8,-299.64,7.53,8.09),(-299.74,-299.58,4.32,4.92),(-299.0,-293.45,6.43,6.51),(-297.79,-297.67,6.11,6.34),(-278.95,-276.05,6.67,6.78))]; [slab('iron',F13,307.+a,307.+b,c,e,0,.12) for a,b,c,e in((-306.62,-306.42,8.58,8.76),(-305.3,-305.12,7.55,8.18))]; [slab('iron',F1_,-262.7-b,-262.7-a,c,e,0,.12) for a,b,c,e in((-298.73,-298.53,8.65,8.82),(-297.7,-297.54,7.3,8.2))]
slab('lampg',F13,307.-298.7,307.-293.15,6.76,8.52,0,.04); [tube('greyp' if k%2 else 'paint',[F13(307.-298.76+5.66*k/4,6.7,.09),F13(307.-298.76+5.66*k/4,8.58,.09)],.035,5) for k in range(5)]; [tube('paint',[F13(307.-298.8,6.75+1.79*k/3,.07),F13(307.-293.06,6.75+1.79*k/3,.07)],.03,5) for k in range(4)]   # light window behind white bars, two of them darker
tube('canvas',[(10.62,-293.4,9.2),(10.62,-288.6,9.17),(10.62,-284.2,9.2)],.25,8)   # something pale rolled up along the edge of the roof
# raised casing on the forward part of the roof: a hood with a cambered top, dark openings under it. Its after corners are the same points in both photographs: x 9.15 either side, y -273
x0,x1,y0,y1=-9.15,9.15,-273.,-266.; box('gloom',x0+.4,x1-.4,y0+.4,y1-.1,9.42,10.1,skip='-z'); [box('paint',x-.08,x+.08,y-.08,y+.08,9.42,10.02) for x,y in((x0+.12,y0+.12),(x0+.12,y1-.55),(x1-.12,-270.66),(x1-.12,y1-.55),(-3.05,y0+.12),(3.05,y0+.12))]
strip_('paint',[[(x0,y,9.98),(x0,y,12.02)]+[(x0+(x1-x0)*t,y,12.02+.92*(1-(2*t-1)**2)) for t in(.06,.14,.27,.42,.58,.73,.86,.94)]+[(x1,y,12.02),(x1,y,9.98)] for y in(y0,y1)])
tube('paint',[(-1.8,-300.4,10.72),(-.95,-304.6,10.68),(.45,-311.2,10.6)],[.60,.60,.62],14); tube('paint',[(.45,-311.2,10.6),(.62,-312.,10.59),(.72,-312.5,10.58)],[.62,.74,.92],14,cap=False); [box('paint',x-.62,x+.62,y-.14,y+.14,9.42,10.35) for x,y in((-1.35,-302.6),(-.5,-306.9))]   # a white pipe lying on the roof and out over its after edge
# ventilating trunks and electric fans beside the house, the starboard trunk with a cowl on a bracket
for s,x0,x1,y0,y1,z1,b0,b1 in((1,11.6,12.9,-289.5,-287.5,7.68,11.2,13.6),(-1,-13.2,-11.8,-291.6,-289.6,7.4,-14.0,-11.1)):
    box('iron',b0,b1,y0-.35,y1+.35,RSM,RSM+.16); box('paint',b0+.1,b1-.1,y0-.2,y1+.2,RSM+.16,RSM+.32); box('paint',x0,x1,y0,y1,RSM+.32,z1); [box('paint',x0-.04,x1+.04,y0-.04,y1+.04,z,z+.07,skip='') for z in(4.4,5.95)]
box('iron',12.3,12.72,-289.56,-289.48,7.12,7.26); box('paint',12.6,14.15,-289.2,-287.8,7.62,7.8); strip_('paint',[[(12.9,y,6.7),(12.9,y,7.62),(13.9,y,7.62)] for y in(-288.55,-288.45)]); put('cowlt',13.36,-288.2,7.78,-90.)
SHOW('fanb')
def fanb():
    """ship's fan and motor seen in both photographs: scroll inboard, motor outboard; +x away from the house"""
    C=[((1.52+.10*max(0.,math.sin(a)))*math.cos(a),(1.52+.10*max(0.,math.sin(a)))*math.sin(a)) for a in np.linspace(0,2*np.pi,21)]; F=lambda u,v,d:(d,u,1.58+v); [poly('paint',F if f else (lambda u,v,d:F(-u,v,d)),C[:-1],d) for d,f in((.05,0),(1.45,1))]; grid('paint',[[F(*p,d) for d in(.05,1.45)] for p in C],[[(0,0)]*2]*21); [tube('paint',[F(p*1.02,q*1.02,d) for p,q in C],.06,5,cap=False) for d in(.05,1.45)]
    turn_('paint',[(0,1.5),(.62,1.5),(.72,1.6),(.72,2.75),(.60,2.95),(.25,3.05),(0,3.05)],(0,0,1.25)); box('paint',1.7,2.9,-.62,.62,1.9,2.85); [box('iron',2.18,2.40,y-.01,y+.01,2.36,2.56) for y in(-.63,.63)]; box('paint',1.55,3.0,-.85,.85,.0,.55); [box('paint',.25,1.25,y-.18,y+.18,0,.6) for y in(-1.2,1.2)]; box('iron',1.7,2.9,-.7,.7,.55,.62)
turn_=lambda m,prof,C,n=16:grid(m,[[(C[0]+h,C[1]+r*math.cos(t),C[2]+r*math.sin(t)) for r,h in prof] for t in np.linspace(0,2*np.pi,n+1)],[[(0,0)]*len(prof)]*(n+1))
fanb(); MAIN(); solid('fanb',[(0,3.05,-1.6,1.6,0,3.1)]); put('fanb',11.87,-280.5,RSM,0.); put('fanb',-11.72,-280.5,RSM,180.)
lathe('paint',[(1.06,0),(1.06,.12),(1.0,.16),(1.0,5.15),(.93,5.5),(.72,5.7),(0,5.78)],(13.55,-277.7,RSM),18)   # upright white cylinder behind the starboard fan
shut([(7.4,-262.7),(7.4,-259.8),(-7.4,-259.8),(-7.4,-262.7)],RH+5.4,[(1,4.,'louv'),(1,10.8,'louv')],skip=(3,),rl=False)
# second class entrance, its lift gear on the roof (side view)
F=openwall('white',(9.8,-359.7),(9.8,-332.87),HAE,[(359.7-350.8,2.5,6.3,'stair2f')],dj=-.18); on('arch',F,359.7-346.,359.7-338.6); on('lampo',F,359.7-342.3)
F=openwall('white',(-9.9,-332.87),(-9.9,-359.7),HAE,[(350.9-332.87,2.5,6.3,'stair2f')],dj=-.28); on('arch',F,346.-332.87,338.6-332.87); on('lampo',F,342.3-332.87)
openwall('white',(9.8,-332.87),(-9.9,-332.87),HAE); F=openwall('white',(-9.9,-359.7),(9.8,-359.7),HAE); on('port',F,4.8,15.1); slimroof(U4,HAE+.15); box('paint',-9.55,9.4,-359.3,-333.2,HAE+.15,10.0)   # a second, lower step on the roof, seen from both sides
shut([(5.5,-350.2),(5.5,-337.5),(-5.5,-337.5),(-5.5,-350.2)],16.5,[(0,3.8,'port'),(2,8.9,'port')],z0=10.,rl=False)   # lift gear (The Shipbuilder's profile)
for s in(1,-1): porch(9.8 if s>0 else -9.9,s,-353.4,-348.2,z=8.4,d=4.2,sign=None)   # no name board on these porches: Barker's starboard picture has none
# white steel box against the forward corner, with a pipe that climbs from it and turns over the roof (Barker, starboard). On no plan; a flushing tank or a locker: a guess
box('paint',10.05,11.7,-335.05,-332.7,0,.80); strip_('paint',[[(11.68,y,.42),(11.92,y,.80),(11.68,y,.80)] for y in(-335.0,-332.75)]); box('paint',9.82,11.95,-335.3,-332.7,.80,4.24); box('paint',9.72,12.12,-335.48,-332.6,4.24,4.36); box('paint',9.72,12.18,-335.54,-332.55,4.40,4.52)
tube('paint',crom([(10.8,-335.42,2.85),(10.8,-335.42,1.5),(10.79,-335.43,1.0),(10.6,-335.46,.78),(10.42,-335.5,.5),(10.38,-335.5,.05)],3),.075,7); box('paint',10.62,10.98,-335.48,-335.3,1.42,1.52); tube('paint',crom([(9.94,-332.72,4.5),(9.95,-332.72,9.1),(9.9,-332.72,9.9),(9.7,-332.72,10.4),(9.3,-332.72,10.75),(8.75,-332.72,10.88),(8.4,-332.72,10.8)],3),.085,7); lathe('paint',[(.19,0),(.19,.1),(0,.1)],(9.94,-332.72,4.52),8); tube('paint',[(8.72,-333.6,10.),(8.72,-333.6,13.6)],.09,7)
# ---- compass platform between the second and third funnels: brass work, 12 ft above the Boat Deck (The Shipbuilder p. 121)
CY=-111.; ZC=12.2; RB=5.6; edge(Rk(-6.5,7.2,-140.4,-117.),RH,RB,True); area('plank',[Rk(-6.5,7.2,-140.4,-117.)],RB); steps(7.2,-130.,-1,0,n=2,H=RB-RH,z0=RH,g=.7)   # second, lower raised piece over the lounge; the ladder to the compass stands on it
box('teakw',-3.3,3.3,CY-3.3,CY+3.3,ZC-.3,ZC); [tube('brass',[(sx*7.4,CY+sy*7.2,RH),(sx*2.9,CY+sy*2.9,ZC-.3)],.15,8) for sx in(-1,1) for sy in(-1,1)]; [lathe('brass',[(0,0),(.42,0),(.42,.08),(.2,.2)],(sx*7.4,CY+sy*7.2,RH),12) for sx in(-1,1) for sy in(-1,1)]
for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
    f=lambda s,t:(s[0]*(7.4-4.5*t),CY+s[1]*(7.2-4.3*t),RH+(ZC-.3-RH)*t); [wire(f(a,p),f(b,q),.05,1,m='brass') for p,q in((.06,.94),(.94,.06))]; wire(f(a,.5),f(b,.5),.06,1,m='brass')
steps(0.,CY-3.3,0,1,w=2.8,n=9,H=ZC-RB,z0=RB,g=.58); railgap([(-3.1,CY-3.1),(3.1,CY-3.1),(3.1,CY+3.1),(-3.1,CY+3.1),(-3.1,CY-3.1)],ZC,[(0.,CY-3.1)],h=3.4,bars=(1.1,2.2),m='brass',gap=3.2)
lathe('teak',[(0,0),(.9,0),(.9,.2),(.55,.5),(.5,3.1),(.75,3.3),(0,3.4)],(0,CY,ZC),12); ball('brass',(0,CY,ZC+3.4),(.7,.7,.65)); [ball('iron',(s*1.15,CY,ZC+2.7),.32) for s in(-1,1)]
# ================= funnels: ellipse 24.5 x 19 ft, tops 70 ft above the Boat Deck, raked with the masts (side view)
RK=.2017; TF,FB,FX,FYA,TL=69.94,17.84,9.49,12.26,.1514   # rake; top above the deck, depth of the black, half axes, slope of the rim: solved from Barker's two photographs together; the departure photograph gives the same rake and height. The Shipbuilder's profile draws them 8 ft taller, which no photograph bears out
TFN={66.43:67.4,-50.65:69.5,-170.31:70.3,-288.12:69.7}   # tops over the deck at each funnel: the four tops stood level while the deck rises towards the bow (Stuart, 10 April 1912; the page lifts the hull by its curve when she is seen from outside)
def funnel(y,z0,real=True):
    T=TFN[y]; ey,ex=FYA,FX; n=36; c=lambda z:y-RK*(z-5); four=y<-200
    def E(z,k=0.,tilt=0.): return [((ex+k)*math.cos(a),c(z)+(ey+k)*math.sin(a),z+tilt*(ey+k)*math.sin(a)*TL) for a in np.linspace(0,2*np.pi,n+1)]
    zs=[(z0,0.),(z0+12,.25),(z0+24,.55),(T-FB-6.,.85),(T-FB,1.)]; grid('buff',np.array([E(z,0,t) for z,t in zs]).transpose(1,0,2),[[(j/n*6,z/16) for z,t in zs] for j in range(n+1)]); zs=[T-FB,T-FB/2,T]; grid('fblack',np.array([E(z,.02,1.) for z in zs]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); grid('fblack',np.array([E(T,0,1.),E(T,-.8,1.),E(T-9,-.8,1.)]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); G=E(T-9,-.8,1.)[:-1]; add('fblack',G,[tuple(range(n))],[[(0,0)]*n])
    for z,k,t in((z0+.2,.22,0.),(T-FB-.1,.11,1.),(T-.2,.16,1.),(z0+27,.07,.6)): tube('buff' if z<T-FB else 'fblack',E(z,k*.5,t),k,6,cap=False)
    f=lambda a,z,k,o=0.:((ex+k)*math.cos(a+o),c(z)+(ey+k)*math.sin(a+o),z)
    def pipe(a,zt,r,cl=(),gap=.0,seg=8):   # upright pipe on the plating, its clamps, black above the edge of the black
        q=math.radians(a); zb_=T-FB+TL*ey*math.sin(q); L=[z for z in np.linspace(z0,min(zt,zb_),5)]; tube('buff',[f(q,z,r+gap) for z in L],r,seg,cap=zt<=zb_); zt>zb_ and tube('fblack',[f(q,z,r+gap) for z in(zb_,zt)],r,seg)
        for z in cl: p=f(q,z,r+gap); tube('buff' if z<zb_ else 'fblack',[(p[0],p[1],z-.09),(p[0],p[1],z+.09)],r+.13,seg)
    CL=[z for z in np.arange(z0+8.,T-12.,14.)]
    pipe(90,T-8.,.42,CL); pipe(80,T-14.,.22)   # before the funnel (The Shipbuilder's profile); behind it as the photographs show the third and the fourth, the first and second drawn like the third
    if four:
        pipe(-91.6,T-10.,.88,(16.9,17.6,31.,45.)); q=math.radians(-91.6); p=f(q,14.6,.88); tube('buff',[p,(p[0]+1.35,p[1]-.1,14.6)],.62,10); ball('buff',(p[0]+1.35,p[1]-.1,14.6),(.55,.62,.86),n=6,m=10); [pipe(a,T-10.,.12,(),.06,6) for a in(-64.,-62.1)]
        d=crom([(-6.55,-278.35,z0),(-6.55,-278.55,14.4),(-6.5,-279.2,15.9),(-6.3,-280.6,16.7),(-6.,-283.,16.9)],3); tube('paint',d,1.28,12)   # pale trunk with a round elbow at the port bow of the fourth funnel
    else:
        pipe(-89.,T-10.,.66,CL)
        for a,zt,h in((-137.,34.1,8.8),(-108.4,29.2,7.9),(-47.,34.1,10.6)):   # hairpin loops low on the after plating
            q,h=math.radians(a),math.radians(h); s_=.5*float(np.linalg.norm(np.subtract(f(q+h,20,.2),f(q-h,20,.2)))); zc=zt-.2-s_; tube('buff',[f(q-h,z0,.2),f(q-h,zc,.2)]+[f(q-h*math.cos(t),zc+s_*math.sin(t),.2) for t in np.linspace(.35,np.pi-.35,7)]+[f(q+h,zc,.2),f(q+h,z0,.2)],.20,6)
    for s in(-1,1):
        for a,Y,X_,sg in GUYS[int(y)]:   # guys from the lower edge of the black to the foot of the davit frames: where they start from The Shipbuilder's profile, where they end from the lines in both photographs
            a=math.radians(a); h=T-FB-.6; p=np.array((s*(ex+.1)*math.cos(a),c(h)+(ey+.1)*math.sin(a),h+TL*ey*math.sin(a))); q=np.array((s*X_,Y,.35)); wire(p,q,.068,7,sg,seg=5); d=(p-q)-np.array((0,0,4*sg)); d=d/np.linalg.norm(d); tube('iron',[q,q+d*2.6],.11,6); tube('iron',[q+d*.8,q+d*1.9],.16,6); box('iron',q[0]-.2,q[0]+.2,Y-.25,Y+.25,0,.4)
    if real:  # whistle on a platform forward, at the lower edge of the black: the first and second funnel
        F=c(52)+ey+.9; box('buff',-2.2,2.2,F-.4,F+1.9,51.8,52); [lathe('brass',[(0,0),(.36,0),(.36,.5),(.3,.6),(.42,.8),(.42,2.4),(.2,2.8),(0,2.85)],(x,F+1.,53),10) for x in(-1.2,0,1.2)]; tube('brass',[(-1.2,F+1,53.05),(1.2,F+1,53.05)],.16,6); wire((0,F+1,53),(0,F+1.4,z0+2),.10,1,m='buff')
GUYS={66:[(-52,29.6,39.4,.8),(-28,39.9,39.4,.8),(-6,55.9,39.4,.8),(14.5,72.4,39.4,.8),(37,87.4,39.4,.8),(61,101.8,39.4,.8)],-50:[(-52,-93.2,43.7,.8),(-28,-71.4,43.7,.8),(-6,-56.6,43.7,.8),(14.5,-47.3,43.7,.8),(37,-37.,39.4,.8),(61,-10.7,39.4,.8)],-170:[(-52,-209.6,43.7,.5),(-28,-191.2,43.7,.5),(-6,-181.5,43.7,.6),(14.5,-165.6,43.7,.6),(37,-152.9,43.7,.6),(61,-135.8,43.7,.6)],-288:[(-51,-349.2,39.1,1.48),(-29,-317.3,40.1,1.29),(-6,-289.5,39.4,1.2),(-25,-282.4,39.4,.37),(28,-257.,38.6,1.23),(62,-222.,39.8,.52)]}   # angle on the funnel, foot along and across, sag
for y,z0 in((66.43,HO+3.5),(-50.65,HE+.1),(-170.31,HC+.1),(-288.12,9.42)): funnel(y,z0,y>-100)
# ================= lifeboats and davits, each shape drawn once
# Davits after the maker's drawings of 1910 for these ships (Engineering, 1 July 1910: research/refs4) and the photographs taken on Titanic on 11 April 1912 (Barker, Browne)
def lifeboat(X,Y,L=30.,B=9.1,H=4.0,zk=1.07,N=30,K=10,fine=True,ring=14.):
    """clinker boat under its canvas cover: a tent over a ridge, laced down below the gunwale"""
    h2=L/2; S=np.sin(np.linspace(-1,1,N+1)*np.pi/2); wid=lambda s:max(0,1-abs(s)**2.7)**.86
    def P(s,k,o=0.):   # s along (-1..1), k keel->gunwale
        p=.40+.62*abs(s)**2.2; x=B/2*wid(s)*k**p; z=zk+.55*abs(s)**7+(H+1.15*abs(s)**2.4-.55*abs(s)**7)*k; return x+o,s*h2*(.925+.075*k),z
    ks=(np.arange(K+1)/K)**1.05
    for sd in(1,-1):
        rows=[]
        for i in range(K): rows+=[[P(s,ks[i],.055 if i else .03) for s in S],[P(s,ks[i+1],.0) for s in S]]
        G=np.array(rows).transpose(1,0,2); G[:,:,0]=X+sd*G[:,:,0]; G[:,:,1]+=Y; grid('boat',G,[[(0,0)]*G.shape[1]]*len(S))
        if fine:
            U_=np.linspace(-.905,.905,10); pts=[]   # grab line in even loops, 3 ft from one to the next and nearly a foot deep, hung below the cover (measured on boats 13 and 14 in Barker's photographs)
            for a,b in zip(U_,U_[1:]):
                for t in np.arange(8)/8: s=a+(b-a)*t; q=P(s,.865-.22*4*t*(1-t),.10); pts.append((X+sd*q[0],Y+q[1],q[2]))
            tube('rope',pts,.032,4,cap=False)
            s0,s1=.80,.905; g=[]   # name and flag beside the stem, cut out and laid on the planks (Browne's photograph of boat 8)
            for i in range(5): s=s0+(s1-s0)*i/4; g.append([(X+sd*(P(s,k,.085)[0]),Y+P(s,k)[1],P(s,k)[2]) for k in(.56,.655,.75,.845)])
            u0,u1=(0,.5) if sd>0 else (.5,1.); f=(lambda i:u1-(u1-u0)*i/4) if sd<0 else (lambda i:u0+(u1-u0)*i/4); grid('name',g,[[(f(i),v) for v in(0,1/3,2/3,1.)] for i in range(5)])
        else: tube('rope',[(X+sd*q[0],Y+q[1],q[2]) for a in np.linspace(-.905,.704,9) for t in(0,1/3,2/3) for q in[P(a+.2011*t,.865-.22*4*t*(1-t),.10)]],.045,3,cap=False)
        # the white edge of the cover hangs a little below the gunwale; under it a dark gap a third of a foot deep, crossed by the lashings a foot apart (measured on boats 13 to 16)
        E_=[[(X+sd*x,Y+y,z+o) for (x,y,z),o in((P(s,1.,.13),.06),(P(s,1.,.185),.02),(P(s,1.,.185),-.20),(P(s,1.,.13),-.20))] for s in S]; grid('canvas',E_,[[(0,0)]*4]*len(S)); grid('skirt',[[(X+sd*x,Y+y,z+o) for (x,y,z),o in((P(s,1.,.15),-.19),(P(s,.91,.135),0.),(P(s,.87,.10),.02*math.sin(s*46)))] for s in S],[[(0,0)]*3]*len(S))
        if fine:
            for y in np.arange(-h2+1.1,h2-1.,.99):
                s=y/h2; a,b=P(s,1.,.20),P(s,.862,.12); tube('rope',[(X+sd*a[0],Y+a[1],a[2]-.17),(X+sd*b[0],Y+b[1]+.05,b[2])],.024,3,cap=False)
    keel=[(X,Y+h2*q,zk+z) for q,z in((-1.,H+1.35),(-.985,H*.6),(-.945,.62),(-.86,.12),(-.6,-.08),(0,-.1),(.6,-.08),(.86,.12),(.945,.62),(.985,H*.6),(1.,H+1.35))]; tube('boat',keel,.17,6 if fine else 4)
    T_=(-1.,-.72,-.36,-.05,.05,.36,.72,1.) if fine else (-1.,-.05,.05,1.); rows=[]
    for s in S:
        b,yy,z=P(s,1.,.13); r=(1.02*(1-abs(s)**5)+.30); rows.append([(X+b*t,Y+yy,z+.06+(r*(1-abs(t))/.95 if abs(t)>.05 else r)-.10*(4*abs(t)*(1-abs(t)))*(1-abs(s)**4)) for t in T_])
    grid('canvas',rows,[[(0,0)]*len(T_)]*len(rows))
    return zk+H+1.15*(ring/h2)**2.4   # height of the gunwale at the lifting rings
def halfchock(X,Y,i0=.35,top=None,hz=.856):
    """the shaped chock under the inboard bilge: these boats had none outboard (maker's drawings, photographs)"""
    P_=top or [(i0,0),(4.85,0),(4.85,.22),(4.48,.50),(4.36,.95),(4.40,1.50),(4.68,1.86),(4.67,2.36),(4.25,2.36),(3.72,2.08),(3.2,1.93),(2.2,1.58),(1.0,1.25),(i0,1.16)]; P_=[(a,b*hz) for a,b in P_]; n=len(P_)   # hz: the boat lies a little lower than the maker drew it (photographs)
    for y in(-7.,7.):
        C=(2.0,.6)
        for e,f in((-.16,1),(.16,0)):
            for i in range(n): p,q=P_[i],P_[(i+1)%n]; KEEP.add(CID[0]); t=[(X-C[0],Y+y+e,C[1]),(X-p[0],Y+y+e,p[1]),(X-q[0],Y+y+e,q[1])]; add('paint',t if f else t[::-1],[(0,1,2)],[[(0,0)]*3])
        for i in range(n): p,q=P_[i],P_[(i+1)%n]; KEEP.add(CID[0]); quad('paint',[(X-p[0],Y+y-.16,p[1]),(X-p[0],Y+y+.16,p[1]),(X-q[0],Y+y+.16,q[1]),(X-q[0],Y+y-.16,q[1])],[(0,0)]*4)
        box('teakw',X-.42,X+.39,Y+y-.35,Y+y+.35,0,.98)   # block under the keel
def gripe(X,Y,xg,zg,xd):
    """lashing from the gunwale to the deck: a strop, then a chain with a slip"""
    a=np.array((X-xg,Y,zg)); b=np.array((X-xd,Y,.12)); d=(b-a)/np.linalg.norm(b-a); L=np.linalg.norm(b-a); wire(a+np.array((.38,0,.05)),a,.05,1,m='rope'); wire(a,a+d*1.15,.05,1,m='rope'); s=1.15; k=0
    while s<L-1.2:
        l=.42 if k!=5 else .75; c=a+d*(s+l/2); w=.085; o=np.array((w,0,0)) if k%2 else np.array((0,w,0)); Q=[c-d*l/2+o*.5,c-d*l*.32+o,c+d*l*.32+o,c+d*l/2+o*.5,c+d*l/2-o*.5,c+d*l*.32-o,c-d*l*.32-o,c-d*l/2-o*.5,c-d*l/2+o*.5]; tube('steelg',Q,.030,4,cap=False); s+=l-.07; k+=1
    e=lambda t:b-d*t; tube('iron',[e(L-s+.05),e(.98),e(.96),e(.42),e(.40),e(0.)],[.05,.05,.12,.12,.05,.05],8); lathe('iron',[(.17,0),(.17,.03),(.10,.09),(.06,.17),(0,.18)],(b[0],b[1],0),8)   # bottle screw and its eye on the deck
def guard():
    """low rail of three bars on the deck under the inner bilge, from chock to chock (Barker, port side; Rau's Olympic)"""
    [tube('paint',[(-3.62,-a,z),(-3.62,a,z)],.034,5,cap=False) for z,a in((.33,6.5),(.87,6.5),(1.32,5.55))]; tube('paint',[(-3.62,0,0),(-3.62,0,1.34)],.045,6)
    for q in(-1,1): tube('paint',[(-3.80,5.55*q,0),(-3.44,5.55*q,1.36)],.05,6); tube('paint',[(-3.70,6.5*q,0),(-3.62,6.5*q,1.5)],.035,5)

EX=46.35; CYR=66.5   # outer end of the davit frames: the ship's side. In the davits' own drawing a = across the ship, outboard positive, from there; y = along the ship from the middle of the frame; z = above the deck
def turn(m,prof,C,n=16,ax=1):
    """body of rotation round an axis along the ship (ax 1) or across it (ax 0): prof = (radius, place along the axis)"""
    R=[]
    for t in np.linspace(0,2*np.pi,n+1): c,s=math.cos(t),math.sin(t); R.append([(C[0]+r*c,C[1]+h,C[2]+r*s) if ax==1 else (C[0]+h,C[1]+r*c,C[2]+r*s) for r,h in prof])
    grid(m,R,[[(0,0)]*len(prof)]*(n+1))
def strip(m,rows,cap=True):
    """closed section carried along a row of places, ends shut"""
    grid(m,[list(r)+[r[0]] for r in rows],[[(0,0)]*(len(rows[0])+1)]*len(rows))
    if cap: [add(m,list(rows[k]),[tuple(range(len(rows[k])))],[[(0,0)]*len(rows[k])]) for k in(0,-1)]
LEAN=.235; PIV=lambda th:-(3.658-3.27*th)   # the toothed quadrant rolls along its rack (radius 3.27 ft to the middle of the teeth), so the pivot travels outboard as the arm leans
RC=np.array([(-.10,0,.735),(.10,0,.64),(.32,0,.56),(.62,0,.505),(.95,0,.495),(2.0,.01,.47),(2.92,.03,.445),(4.1,.13,.42),(5.59,.27,.39),(7.07,.48,.36),(8.30,.75,.325),(9.43,1.17,.29),(10.22,1.74,.265),(10.45,2.33,.25)])   # up the arm: height over the pivot, bend along the ship, half width (bend from the maker's Fig. 2; lean, reach and widths from Barker's two photographs, where the two arms of a pair lie over one another, and from the davit behind boat 8)
def holed(out,holes):
    """flat shape with windows in it, cut into triangles. out runs counter-clockwise; returns all corners, the triangles, and the loops"""
    ar=lambda L:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(L,L[1:]+L[:1])); out=out if ar(out)>0 else out[::-1]; holes=[h if ar(h)<0 else h[::-1] for h in holes]; V=[tuple(p) for L in[out]+holes for p in L]; loops=[]; n=0
    for L in[out]+holes: loops.append(list(range(n,n+len(L)))); n+=len(L)
    x=lambda a,b,c:(V[b][0]-V[a][0])*(V[c][1]-V[a][1])-(V[b][1]-V[a][1])*(V[c][0]-V[a][0]); hit=lambda a,b,c,d:len({a,b,c,d})==4 and x(a,b,c)*x(a,b,d)<0 and x(c,d,a)*x(c,d,b)<0; R=list(loops[0])
    for h in loops[1:]:
        E=[(L[i],L[(i+1)%len(L)]) for L in[R]+loops[1:] for i in range(len(L))]; o=sorted((math.dist(V[a],V[b]),a,j) for a in h for j,b in enumerate(R) if not any(hit(a,b,c,d) for c,d in E)); _,a,j=o[0]; k=h.index(a); R=R[:j+1]+h[k:]+h[:k+1]+R[j:]
    F=[]
    while len(R)>3:
        best=None
        for i in range(len(R)):
            a,b,c=R[i-1],R[i],R[(i+1)%len(R)]
            if x(a,b,c)<=1e-9 or any(x(a,b,p)>=-1e-9 and x(b,c,p)>=-1e-9 and x(c,a,p)>=-1e-9 for p in R if p not in(a,b,c) and V[p] not in(V[a],V[b],V[c])): continue
            l=math.dist(V[a],V[c]); best=(l,i) if best is None or l<best[0] else best
        i=best[1]; F.append((R[i-1],R[i],R[(i+1)%len(R)])); del R[i]
    return V,F+[tuple(R)],loops
QI=[(-.735,-.10),(-.95,-.40),(-2.38,-2.23),(-2.44,-2.36)]; QO=[(.735,-.10),(.90,-.37),(2.449,-1.689),(2.43,-2.25)]   # outer edges of the two legs, across and up from the pivot in the arm's own frame: the maker's Fig. 1 seen from the other side; both photographs agree within .1 ft
QW=[[(-.36,-.64),(-.37,-2.5),(-.47,-2.77),(-.80,-2.88),(-1.56,-2.55),(-1.82,-2.36),(-1.88,-2.18),(-1.80,-2.0),(-.60,-.62),(-.46,-.55)],[(.30,-.57),(.42,-.52),(.62,-.60),(1.88,-1.66),(1.98,-2.0),(1.88,-2.24),(1.2,-2.67),(.52,-2.87),(.26,-2.76),(.16,-2.45),(.22,-.72)]]   # the two windows (photographs)
QWF=[[(-.36,-.62),(-.39,-2.72),(-.80,-2.88),(-1.84,-2.34),(-1.84,-2.04),(-.56,-.58)],[(.24,-.60),(.56,-.55),(1.94,-1.74),(1.92,-2.2),(.52,-2.87),(.18,-2.6)]]
def davarm(q,th,zr,fine=True):
    """one davit: arm with its toothed quadrant, screw, rope wheel, falls and bollard. q: which way along the ship its boat lies"""
    pm,im=('paint','iron') if fine else ('paintf','ironf'); ap=PIV(th); U_=np.array((math.sin(th),0,math.cos(th))); V=np.array((math.cos(th),0,-math.sin(th))); Yq=np.array((0,q*1.,0)); O=np.array((ap,q*.70,3.45)); at=lambda v,r,y=0.:O+V*v+U_*r+Yq*y
    T=np.r_[0,.02,.045,.075,.11,np.linspace(.17,1,12)] if fine else np.array([0,.035,.10,.24,.40,.55,.69,.80,.89,.96,1.]); C=crom([tuple(p) for p in RC],6); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(C)[:,:2],axis=0),axis=1))]; C=np.array([np.interp(T*d[-1],d,np.array(C)[:,i]) for i in range(3)]).T
    D=np.gradient(C[:,:2],axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True); rows=[]
    for (r,c,w),(dr,dc) in zip(C,D):
        N=(-U_*dc+Yq*dr); o=at(0,r,c); b=.245-.03*(r/10); t=.115; k=.05
        rows.append([o+V*u+N*n for u,n in(((w,-b),(w,b),(w-t,b),(w-t-.04,k),(-w+t+.04,k),(-w+t,b),(-w,b),(-w,-b),(-w+t,-b),(-w+t+.04,-k),(w-t-.04,-k),(w-t,-b)))])
    strip(pm,rows); hd=at(0,C[-1][0],C[-1][1])
    if fine:
        W_=[]   # monogram and the maker's name, raised letters reading up the arm (the davit behind boat 8, 11 April 1912): 3 ft 10 in. by 7 in.
        for r in np.linspace(1.81,5.61,12):
            i=min(int(np.searchsorted(C[:,0],r)),len(C)-1); f_=(r-C[i-1,0])/(C[i,0]-C[i-1,0]); c=C[i-1,1]+(C[i,1]-C[i-1,1])*f_; dr,dc=D[i-1]+(D[i]-D[i-1])*f_; N=(-U_*dc+Yq*dr); W_.append([at(0,r,c)-N*.058+V*(-q*(v-.5)*.594) for v in(0,1)])
        KEEP.add(CID[0]); grid('wmark',W_,[[(k/11,v) for v in(0,1)] for k in range(12)])
    if not fine: ball(pm,hd,(.25,.17,.24),n=4,m=7)
    else: ball('paint',hd,(.25,.17,.24),n=6,m=10); turn('paint',[(.10,-.09),(.24,-.09),(.24,.09),(.10,.09)],hd+np.array((0,q*.22,-.05)),12,ax=0)
    # quadrant, one casting with the arm: a plate with two windows, broad raised edges along its two legs, a rib down the middle, and the toothed rim
    pol=lambda r,f,y:O+(-U_*math.cos(f)+V*math.sin(f))*r+np.array((0,y,0)); vu=lambda p,y:O+V*p[0]+U_*p[1]+np.array((0,y,0)); A=np.linspace(-.80,.80,17 if fine else 8)
    ED=[]   # the raised edges of the legs; the plate ends in the middle of them
    for L_,sg in((QI,1),(QO,-1)):
        L_=np.array(L_); M_=[]
        for i in range(len(L_)):
            n_=[np.array((-(b-a)[1],(b-a)[0]))*sg/np.linalg.norm(b-a) for a,b in zip(L_[max(i-1,0):i+1],L_[max(i-1,0)+1:i+2]) if len(b)]; m_=sum(n_)/len(n_); M_.append(m_/(m_@m_) if i else np.array((sg*1.,0.)))
        ED.append((L_,M_)); strip(pm,[[vu(p,-.245),vu(p,.245),vu(p+m_*.115,.245),vu(p+m_*.115,-.245)] for p,m_ in zip(L_,M_)])
    (Li,Mi),(Lo,Mo)=ED; P2,F2,LP=holed([tuple(p+m_*.055+(0,.04*(k==0))) for k,(p,m_) in enumerate(zip(Li[:3],Mi))]+[(3.05*math.sin(f),-3.05*math.cos(f)) for f in A[1:-1]]+[(2.36,-2.0)]+[tuple(p+m_*.055+(0,.04*(k==0))) for k,(p,m_) in enumerate(zip(Lo[:3],Mo))][::-1],QW if fine else QWF); n2=len(P2); t2=.09
    add(pm,[tuple(vu(p,-t2)) for p in P2]+[tuple(vu(p,t2)) for p in P2],[f for f in F2]+[tuple(k+n2 for k in f[::-1]) for f in F2]+[(a,a+n2,b+n2,b) for L in LP for a,b in zip(L,L[1:]+L[:1])],[[(0,0)]*3]*(2*len(F2))+[[(0,0)]*4]*n2)
    strip(pm,[[vu((v+w,u),y) for w,y in((-.03,-.185),(-.03,.185),(.03,.185),(.03,-.185))] for v,u in((-.07,-.40),(-.11,-2.97))])
    strip(pm,[[pol(2.93,f,-.2),pol(3.21,f,-.2),pol(3.21,f,.2),pol(2.93,f,.2)] for f in A]); turn(pm,[(0,-.16),(.33,-.16),(.33,.16),(0,.16)],O,14 if fine else 9)
    if not fine: strip('steelf',[[pol(3.20,f,-.17),pol(3.33,f,-.17),pol(3.33,f,.17),pol(3.20,f,.17)] for f in A])
    else:
        for f in np.arange(-14,15)*.0544: p=pol(3.20,f,0); n=(pol(4,f,0)-pol(3,f,0)); t_=np.array((n[2],0,-n[0])); strip('steelg',[[p+t_*.052+np.array((0,y,0)),p-t_*.052+np.array((0,y,0)),p-t_*.03+n*.165+np.array((0,y,0)),p+t_*.03+n*.165+np.array((0,y,0))] for y in(-.17,.17)])
    # screw in its canvas sleeves, the nut that carries the pivot (Browne's photograph of the davit behind boat 8)
    ys=q*.33; box(pm,ap-.43,ap+.43,min(ys-.32*q,ys+.34*q),max(ys-.32*q,ys+.34*q),3.05,3.85)
    for a0,a1 in((-6.12,ap-.50),(ap+.50,-.38)):
        if a1-a0>.3: turn('canvas',[(.12,a0),(.30,a0+.02),(.345,a0+.22),(.33,(a0+a1)/2-.4),(.35,(a0+a1)/2+.3),(.335,a1-.25),(.30,a1-.02),(.12,a1)] if fine else [(.12,a0),(.335,a0+.12),(.34,(a0+a1)/2),(.335,a1-.12),(.12,a1)],np.array((0,ys,3.45)),12 if fine else 8,ax=0)
    if fine: turn('steelg',[(.13,-6.3),(.13,-.25)],np.array((0,ys,3.45)),8,ax=0); [box('paint',ap-.46,ap+.46,*sorted((ys-.325*q,ys+.365*q)),z-.03,z+.03) for z in(3.03,3.87)]
    # rope wheel at the inboard end, on a bracket of the frame
    W=np.array((-6.72,q*1.82,3.98)); turn(pm,[(.06,-.12),(.14,-.14),(.17,-.08),(.31,-.06),(.35,-.125),(.50,-.125),(.505,-.075),(.41,-.02),(.41,.02),(.505,.075),(.50,.125),(.35,.125),(.31,.06),(.17,.08),(.14,.14),(.06,.12)] if fine else [(0,-.10),(.33,-.07),(.35,-.125),(.505,-.10),(.42,0),(.505,.10),(.35,.125),(.33,.07),(0,.10)],W,24 if fine else 13)
    turn(pm,[(0,-.20),(.075,-.20),(.075,.20),(0,.20)],W,8 if fine else 5); lo,hi=sorted((q*.45,q*1.57)); box(pm,-6.62,-6.44,lo,hi,2.45,3.05); box(pm,-6.98,-6.42,*sorted((q*1.48,q*1.66)),2.42,4.2); box(pm,-6.62,-6.44,lo,hi,3.3,3.9)
    for t in np.arange(5)*2*np.pi/5+.3:
        for y in(-.075,.075) if fine else (): turn('greyp',[(0,-.006),(.045,-.006),(.045,.006),(0,.006)],W+np.array((.24*math.cos(t),y,.24*math.sin(t))),7)
        for y in() if fine else (-.095,.095): add('greyp',[tuple(W+np.array((.22*math.cos(t)+.05*math.cos(a_),y,.22*math.sin(t)+.05*math.sin(a_)))) for a_ in np.arange(6)*np.pi/3*(1 if y<0 else -1)],[tuple(range(6))],[[(0,0)]*6])
    # falls: hung plumb from the head, three-fold, with round white cheeks
    B1=hd+np.array((-.20,q*.22,-1.23)); B2=np.array((B1[0]-.05,B1[1],zr+.55)); n_=16 if fine else 9
    def oval(m_,prof,C_,w_,h_): grid(m_,[[(C_[0]+r*w_*math.cos(t),C_[1]+y,C_[2]+r*h_*math.sin(t)) for r,y in prof] for t in np.linspace(0,2*np.pi,n_+1)],[[(0,0)]*len(prof)]*(n_+1))
    for B,w_,h_ in((B1,.33,.62),(B2,.26,.43)):
        for y in(-.25,.25): oval(pm,[(0,y-.035),(.93,y-.035),(1.,y),(.93,y+.035),(0,y+.035)] if fine else [(0,y-.035),(1.,y-.02),(1.,y+.02),(0,y+.035)],B,w_,h_)
        oval(im,[(.80,-.22),(.80,.22)],B,w_,h_)
        if fine: turn('iron',[(0,-.31),(.07,-.31),(.07,.31),(0,.31)],B,8); [oval('iron',[(.80,y),(.95,y)],B,w_,h_) for y in(-.085,.085)]
    for y in(-.15,0.,.15):
        for s in(-1,1): wire(B1+np.array((s*.27,y,0)),B2+np.array((s*.21,y,0)),.046 if fine else .05,1,m='rope',seg=5 if fine else 3)
    if fine: tube('iron',[hd+np.array((0,q*.22,-.12)),B1+np.array((0,0,.57))],.05,6); tube('iron',[B2+np.array((0,0,-.3)),np.array((B2[0],B2[1],zr))],.05,6); turn('iron',[(.10,-.03),(.16,-.03),(.16,.03),(.10,.03)],np.array((B2[0],B2[1],zr+.12)),10)
    else: tube('ironf',[hd+np.array((0,q*.22,-.12)),B1+np.array((0,0,.57))],.06,3,cap=False); tube('ironf',[B2+np.array((0,0,-.3)),np.array((B2[0],B2[1],zr))],.06,3,cap=False)
    # hauling part: over the wheel, down to the bollard
    BL=np.array((-5.85,q*1.82,0.)); p0=B1+np.array((-.20,.13*q,-.08)); v=np.array((W[0]-p0[0],0,W[2]-p0[2])); b_=math.atan2(-v[0],-v[2]); arc=[W+np.array((.44*math.cos(t),0,.44*math.sin(t))) for t in np.linspace(math.pi-b_,1.62*math.pi,7 if fine else 3)]
    wire(p0,arc[0],.05 if fine else .06,3 if fine else 1,.10,m='rope',seg=5 if fine else 3); tube('rope',arc,.05,5 if fine else 3,cap=False); wire(arc[-1],BL+np.array((-.18,0,1.02)),.05,2 if fine else 1,.04,m='rope',seg=5 if fine else 3)
    box(im,BL[0]-.36,BL[0]+.36,BL[1]-.27,BL[1]+.27,0,.07); lathe(im,[(.24,0),(.24,.10),(.165,.16),(.165,1.18),(.20,1.24),(.19,1.31),(0,1.33)],tuple(BL),12 if fine else 7)
    turn(im,[(0,-.60),(.25,-.60),(.25,-.52),(.15,-.46),(.15,.46),(.25,.52),(.25,.60),(0,.60)],BL+np.array((0,0,.80)),12 if fine else 6)
    if fine:
        for z,r in((.98,.215),(1.06,.22),(1.13,.215)): tube('rope',[BL+np.array((r*math.cos(t),r*math.sin(t),z+.02*math.sin(t))) for t in np.linspace(0,6.283,13)],.048,5,cap=False)
        for y,z in((-.32,.80),(.32,.80),(-.42,.80),(.42,.80)): tube('rope',[BL+np.array((.20*math.cos(t),y,z+.20*math.sin(t))) for t in np.linspace(0,6.283,11)],.048,5,cap=False)
    else: lathe('rope',[(.16,.93),(.255,.96),(.255,1.15),(.16,1.18)],tuple(BL),7); [turn('rope',[(.15,a_),(.24,a_+.02),(.24,a_+.16),(.15,a_+.18)],BL+np.array((0,0,.80)),7) for a_ in(-.46,.28)]
    if 1:
        f=lambda t,dx=0.,dz=0.,dy=0.: p0+(arc[0]-p0)*t+np.array((dx,q*dy,dz)); h=f(.205)   # the rest of the fall: led up along the hauling part from the bollard, hitched over it a fifth of the way down and dropped behind the arm into the boat (Barker, both sides; Rau's Olympic of 1911 shows the same)
        tube('rope',crom([BL+np.array((.10,-.14*q,1.2)),arc[0]+np.array((.10,-.12*q,-.35)),f(.90,.02,-.12,-.10),f(.72,.03,-.24,-.10),f(.54,.03,-.26,-.09),f(.40,.02,-.15,-.09),f(.31,.0,-.03,-.09),f(.25,.02,.07,-.02),h+np.array((.13,.03*q,.03)),h+np.array((.30,.05*q,-.10)),h+np.array((.40,.06*q,-.42)),h+np.array((.50,.08*q,-1.3)),h+np.array((.66,.10*q,-2.7)),np.array((h[0]+.9,h[1]+.14*q,zr+.35))],2 if fine else 1),.046 if fine else .052,5 if fine else 3,cap=False)
    return hd+np.array((0,q*.22,.05))
def davframe(fine=True):
    """the cast frame two neighbouring davits share: feet, end posts with their gussets, top bar, rack, and the crank"""
    pm,sg=('paint','steelg') if fine else ('paintf','steelf'); F=lambda e,z,y:(-e,y,z); W=.50
    box(pm,-6.55,0,-.58,.58,0,.08); [box(pm,a0,a1,-1.2,1.2,0,.115) for a0,a1 in((-.98,.02),(-6.57,-5.62))]
    for a0,a1 in((-.98,0),(-6.55,-5.62)) if fine else (): [lathe('paint',[(.085,.11),(.085,.18),(.04,.22),(0,.22)],(a,y,0),6) for a in(a0+.2,a1-.2) for y in(-1.0,-.72,.72,1.0)]
    out=[((.05,.08),(.32,.08)),((.05,3.9),(.32,3.76)),((.12,4.13),(.37,3.88)),((.34,4.27),(.46,3.92)),((6.16,4.27),(6.04,3.92)),((6.38,4.13),(6.13,3.88)),((6.45,3.9),(6.18,3.76)),((6.45,.08),(6.18,.08))]
    strip(pm,[[F(*o,-W),F(*o,W),F(*i,W),F(*i,-W)] for o,i in out])
    for s in(-1,1):
        y0,y1=sorted((s*.385,s*(W-.006))); box(pm,-6.4,-.1,*sorted((s*.38,s*(W-.012))),.08,.62)
        for m_ in(0,1):
            e=(lambda v:6.5-v) if m_ else (lambda v:v); P_=[(.30,3.2),(.52,3.2),(1.30,.6),(1.02,.6)]; strip(pm,[[F(e(a),z,y0),F(e(b),z,y0),F(e(b),z,y1),F(e(a),z,y1)] for a,b,z in((.30,.50,3.3),(.62,.86,2.0),(.98,1.28,.9),(1.0,1.5,.6))[::1 if fine else 3]])
        box(pm,-5.75,-.75,*sorted((s*.51,s*.91)),0,.105)   # rack the quadrant rolls on
        if not fine: box(sg,-5.65,-.8,*sorted((s*.56,s*.86)),.10,.20)
        for a in np.arange(-5.6,-.85,.178) if fine else (): box(sg,a-.045,a+.045,*sorted((s*.54,s*.88)),.10,.25)
        for z in(3.45,): turn(pm,[(0,-6.68),(.30,-6.68),(.30,-6.40),(0,-6.40)],np.array((0,s*.33,z)),12 if fine else 8,ax=0)
    turn(sg,[(0,-6.95),(.16,-6.95),(.30,-6.88),(.34,-6.70),(.30,-6.62),(0,-6.62)],np.array((0,0,3.12)),14 if fine else 8,ax=0); tube(sg,[(-6.95,0,3.12),(-7.42,0,3.12)],.075,8 if fine else 4); box(pm,-7.02,-6.42,-.16,.16,2.35,3.12)
    box(sg,-7.46,-7.36,-.09,.09,2.05,3.75); tube(sg,[(-7.42,0,2.14),(-8.15,0,2.14)],.065,8 if fine else 4); fine and ball('steelg',(-7.41,0,3.72),(.10,.12,.12),n=4,m=8)
CYB=83.45; BC=45.87; HB=17.; FY=[51.8,17.8,-16.2]; AY=[-235.1,-269.1,-303.1,-337.15]   # 34 ft from boat to boat (side plan of 1911); the after boats and frames, their reach over the side and their height solved from Barker's two photographs; the cutter shares a frame with the first lifeboat, as the maker drew it
HD_={}; RY=HB-3.03; CX=50.9; CL=.6615; XF=lambda s,Y,q:(EX*s,Y,0,0. if s>0 else 180.); ZKB=1.07
ZR=ZKB+4.+1.15*(RY/15)**2.4+.42; ZC_=2.+3.2+1.15*(11.6/12.6)**2.4+.42
for far in(False,True):
    fn=dict() if not far else dict(N=12,K=10,fine=False)
    for k,q,th,z in(('dava',-1,LEAN,ZR),('davb',1,LEAN,ZR),('davc',-1,CL,ZC_),('davd',1,CL,ZC_)): SHOW(k,far); HD_[k]=davarm(q,th,z,fine=not far)
    SHOW('boat',far); lifeboat(0,0,**fn); a,b=[HD_[k]+np.array((EX-BC,-q*HB,0)) for k,q in(('dava',-1),('davb',1))]; wire(a,b,.04,10 if not far else 4,.45)
    if not far: halfchock(0,0); [gripe(0,y,4.42,4.94,5.05) for y in(-6.,6.)]; guard()
    SHOW('cutter',far); lifeboat(0,0,25.2,7.2,3.2,zk=2.,ring=11.6,**fn); a,b=[HD_[k]+np.array((EX-CX,-q*14.65,0)) for k,q in(('davc',-1),('davd',1))]; wire(a,b,.04,10 if not far else 4,.45)
SHOW('davf'); davframe(); SHOW('davf',1); davframe(False)
MAIN()
for s in(1,-1):
    r=0. if s>0 else 180.; f,a=('dava','davb') if s>0 else ('davb','dava'); fc,ac=('davc','davd') if s>0 else ('davd','davc')
    for Y in FY+AY: put('boat',BC*s,Y,0,r); put(f,EX*s,Y+HB,0,r); put(a,EX*s,Y-HB,0,r)
    put('cutter',CX*s,CYB,0,r); put(fc,EX*s,CYB+14.65,0,r); put(ac,EX*s,CYB-14.65,0,r)
    for i,Y in enumerate([CYB]+FY+AY):
        n=2*i+(1 if s>0 else 2); L,B,H,zk=(25.2,7.2,3.2,2.) if i==0 else (30.,9.1,4.,ZKB); xc=CX if i==0 else BC
        def P(t,k): p=.40+.62*t**2.2; w=max(0,1-t**2.7)**.86; return B/2*w*k**p+.10,t*L/2*(.925+.075*k),zk+.55*t**7+(H+1.15*t**2.4-.55*t**7)*k
        for sd in(1,-1):
            q=[[(s*(xc+sd*P(t,k)[0]),Y+s*P(t,k)[1],P(t,k)[2]) for k in(.745,.83)] for t in(.925,.938)]; u0,u1=(n-1)/16,n/16; KEEP.add(CID[0]); (a0,a1),(b0,b1)=q; Q=[a0,b0,b1,a1] if sd>0 else [b0,a0,a1,b1]; quad('numd',Q,[(u0,0),(u1,0),(u1,1),(u0,1)])
    FR=[CYB+14.65]+[y+HB for y in FY]+[FY[-1]-HB]+[y+HB for y in AY]+[AY[-1]-HB]; [put('davf',EX*s,y,0,r) for y in FR]
solid('boat',[(-4.5,4.5,-14.6,14.6,0,6.4)]); solid('davf',[(-6.6,0.,-.6,.6,0,4.3),(-7.5,-6.6,-.2,.2,0,3.7)])
for k,q in(('dava',-1),('davb',1),('davc',-1),('davd',1)): solid(k,[(-7.3,-6.4,*sorted((q*.5,q*2.0)),2.4,4.5),(-6.3,-5.4,*sorted((q*1.2,q*2.45)),0,1.3)])
def collapsible(X,Y,z=0.,n=22):   # Engelhardt: shallow decked raft with folded canvas sides
    S=np.sin(np.linspace(-1,1,n+1)*np.pi/2); b=lambda s:4.*max(0,1-abs(s)**3.4)**.8; rows=[]
    for s in S: w=b(s)+.02; y=Y+s*13.7; rows.append([(X-w*.55,y,z+.35),(X-w,y,z+1.1),(X-w,y,z+1.9),(X-w*.94,y,z+2.2),(X-w*.8,y,z+2.25),(X-w*.78,y,z+1.95),(X+w*.78,y,z+1.95),(X+w*.8,y,z+2.25),(X+w*.94,y,z+2.2),(X+w,y,z+1.9),(X+w,y,z+1.1),(X+w*.55,y,z+.35)])
    grid('boat',rows,[[(0,0)]*12]*len(rows)); [tube('teakw',[(r[k][0],r[k][1],r[k][2]) for r in rows],.10,5,cap=False) for k in(2,9)]; [box('teakw',X-3.2,X+3.2,Y+q-.35,Y+q+.35,z,z+.5) for q in(-7,7)]; [box('teakw',X-2.9,X+2.9,Y+q-.4,Y+q+.4,z+2.2,z+2.32) for q in(-8,-3,3,8)]
SHOW('coll'); collapsible(0,0); SHOW('coll',1); collapsible(0,0,n=10); MAIN(); solid('coll',[(-4.,4.,-13.4,13.4,0,2.4)])
for s in(1,-1): put('coll',34.*s,77.8); put('coll',17.*s,CYR,HO+.1)
# ================= the deck edge
CAPR=[(-.42,-.02),(-.44,-.09),(-.40,-.165),(-.28,-.19),(.10,-.19),(.17,-.15),(.19,-.08),(.15,-.02),(.02,.0),(-.28,.0)]; CAPR=CAPR+CAPR[:1]   # teak rail as on A Deck
SHOW('bst')   # plate stay inside a bulwark, drawn with the plating at y = 0
for x,f in((-.02,1),(.02,0)): KEEP.add(CID[0]); quad('paint',[(x,0,0),(x,.33,0),(x,.33,2.7),(x,0,3.3)][::1 if not f else -1],[(0,0)]*4)
KEEP.add(CID[0]); quad('paint',[(.11,.34,0),(-.11,.34,0),(-.11,.34,2.7),(.11,.34,2.7)],[(0,0)]*4); quad('paint',[(-.11,.33,0),(.11,.33,0),(.11,.33,2.7),(-.11,.33,2.7)],[(0,0)]*4); MAIN()
def plating(P,z0,z1,m='white',th=.12,zo=None,outer=True):
    """standing plates along a line that has the outside on its right: outer and inner face and the top edge"""
    for p,q in zip(P,P[1:]):
        F,L=LN(p,q); F2,_=LN(q,p); n=max(1,round(L/24))
        for k in range(n):
            a,b=L*k/n,L*(k+1)/n
            if outer: KEEP.add(CID[0]); rect(m,F,a,b,z0 if zo is None else zo,z1,0,sc=(8,10))
            KEEP.add(CID[0]); rect(m,F2,L-b,L-a,z0,z1,th,sc=(8,10))
        quad('paint',[F(0,z1,0),F(L,z1,0),F(L,z1,-th),F(0,z1,-th)],[(0,0)]*4)
def bulwark(P,z=0.,h=3.6,m='white',cap='railw',gap=6.05,zo=None,outer=True):
    plating(P,z,z+h-.17,m,zo=zo,outer=outer); sweep(cap,[(*p,z+h) for p in P],CAPR)
    for p,q in zip(P,P[1:]):
        F,L=LN(q,p); n=int(L/gap); [put('bst',*face(F,L*(k+.5)/n,z,.12)) for k in range(n)] if n else None
EDGE=dict(h=3.42,bars=(.90,1.50,2.10,2.70),cap=.13,gap=4.6)   # open rail with a round teak hand rail
def nearrail(s):
    """round the after end of the deck, as it stands in front of both of Barker's cameras: a broad hand rail as white as the bars, which turn the corner without a stanchion; to port the corner stanchion is bent and the first bay after it has only its hand rail"""
    X=32.02*s; xr=31.77*s; ya=YA2+.2; k=stanchion(3.42,EDGE['bars'],1); [post(k,x*s,-359.1,0,0.) for x in(33.17,37.5,41.8,46.1)]; [post(k,X,y,0,90.) for y in np.linspace(-363.9,ya,5)]
    for v in EDGE['bars']: [tube('paint',Q,.036,5,cap=False) for Q in([[(46.1*s,-359.1,v),(X,-359.1,v),(X,ya,v)]] if s>0 else [[(-46.1,-359.1,v),(-32.7,-359.1,v)],[(X,-363.9,v),(X,ya,v)]])]
    tube('paint',[(46.1*s,-359.1,3.42),(xr,-359.1,3.42),(xr,ya,3.42)],.14,10,cap=True)
    if s<0: tube('paint',crom([(-31.85,-359.,3.4),(-31.77,-359.,3.2),(-32.04,-359.,2.8),(-32.31,-359.,2.38),(-32.23,-359.,1.8),(-32.15,-359.,.9),(-32.13,-359.,.0)],2),.055,6)
for s in(1,-1):
    X=46.1*s; w=lambda a,b:[(X,a),(X,b)] if s>0 else [(X,b),(X,a)]   # outside on the right
    bulwark(w(-216.4,-44.2)); bulwark(w(70.9,108.6),h=3.95); FC=[y+HB for y in FY]+[FY[-1]-HB]+[y+HB for y in AY]+[AY[-1]-HB]; [rail(w(max(a,-359.1),min(b,70.9)),0,**EDGE) for y in FC for a,b in((y-1.95 if y not in(FC[3],FC[-1]) else y-10.7 if y==FC[3] else -359.1,y-.56),(y+.56,y+1.95 if y!=FC[4] else -216.4))]
    box('paint',X-.18,X+.18,-360,108.3,0,.22); nearrail(s); rail([(39.7*s,FY[-1]-HB-.8),(46.1*s,FY[-1]-HB-.8)],0,3.06,(.72,1.5,2.26),gap=2.9)   # and one across the deck behind the last frame of the forward group (photographs beside the gymnasium and at boat 8)
    # barriers between the promenades: officers and first class, first class and engineers, engineers and second class
    for y,x0,x1 in((34.,33.4,36.4),(34.,22.8,30.4),(-196.5,11.2 if s>0 else 10.2,30.4),(-196.5,33.4,45.9),(-227.3,23.3 if s>0 else 22.9,30.4)): rail([(x0*s,y),(x1*s,y)],0,3.5,(1.2,2.3))
    rail([(x*s,-227.3) for x in(33.4,35.55,38.55,41.55)],0,3.5,(1.2,2.3)); a_,b_=sorted((34.92*s,36.5*s)); box('teakw',a_,b_,-227.50,-227.42,2.12,3.38)   # the board: seen to starboard, 1.6 x 1.3 ft, its words cannot be read. To port people hide the place
    for q0,q1,z0,z1 in((a_,b_,2.12,2.21),(a_,b_,3.29,3.38),(a_,a_+.09,2.21,3.29),(b_-.09,b_,2.21,3.29)): box('teakw',q0,q1,-227.535,-227.50,z0,z1)
    [box('iron',x_-.04,x_+.04,-227.42,-227.36,3.05,3.50) for x_ in(a_+.25,b_-.25)]
    for y in(34.,-196.5,-227.3): rail([(30.4*s,y),(30.4*s,y-2.8)],0,3.4,(.4,1.2,2.3),gap=2.8)   # the gate stands open
CRW=[(-30.,-1),(30.5,1)]; railgap([(-32.02,YA2+.2),(32.02,YA2+.2)],0,[(x,YA2+.2,1.0) for x,s in CRW],h=3.42,bars=(.90,1.50,2.10,2.70),cap=.13,gap=4.6); [steps(x,YA2-.1,0,1,w=1.8,n=12,H=9.5,z0=-9.5,g=.2,m='iron') for x,s in CRW]   # two steep crew ladders to the after end of A Deck
# the stairs down to A Deck: their bulwarks stand in rooms/_house.py
for x0,x1,y0,y1 in(WELP,WELS):
    for p,q in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): F,L=LN(q,p); slab('paint',F,-.12,L+.12,-.33,.16,-.12,.0)   # coaming
for c,w,x in((( -33.,98.525,0.),2.8,0),((33.6,98.225,0.),2.6,1)): PORTALS.append(dict(c=list(c),u=[0,-1],n=[0,0,1],w=w,h=6.85 if not x else 6.45,to='prom',k='well',id='fl_ab_fs' if x else 'fl_ab_fp'))
# ================= things on the deck
# the steamer chairs come from A Deck (rooms/_prom.py, read in further up)
MAIN(); SHOW('chair'); PR.chair(); SHOW('chair',1); PR.chair(True); MAIN(); solid('chair',PR.SOL['chair']);
SHOW('bench')
def bench(L=8.0):
    """cast ends with scrolled arms, long slats; back at y = 0, front towards +y (measured from Barker's two photographs: 8 ft 1 in. over all, seat 15 in., back 31 in. high)"""
    F=lambda u,d,v:(u,d,v); S_=[(.22,1.17),(.47,1.13),(.73,1.13),(.99,1.16),(1.24,1.21)]; B_=[(.02,1.45),(-.05,1.69),(-.13,1.93),(-.22,2.17)]
    [box('benchw',-L/2,L/2,d-.105,d+.105,v-.035,v+.035) for d,v in S_]; tube('benchw',[(-L/2,1.49,1.20),(L/2,1.49,1.20)],.075,10); tube('benchw',[(-L/2,-.34,2.54),(L/2,-.34,2.54)],.075,10)
    for d,v in B_+[(-.305,2.41)]: q=np.array((-.38,.92))*.085; n=np.array((.92,.38))*.03; o=np.array((d,v)); R=[o-q-n,o+q-n,o+q+n,o-q+n]; strip('benchw',[[F(u,*p) for p in R] for u in(-L/2,L/2)])
    for u in(-L/2+.02,0.,L/2-.02):
        T=lambda P_,r=.042,m=6,n=3:tube('iron',[F(u,d,v) for d,v in crom(P_,n)],r,m)
        T([(-.36,2.60),(-.22,2.03),(-.04,1.40),(-.02,1.08)]); T([(-.02,1.08),(-.10,.70),(-.24,.32),(-.42,.03)]); T([(1.55,1.16),(1.62,.95),(1.44,.70),(1.34,.42),(1.42,.18),(1.58,.03)]); T([(-.02,1.08),(.45,1.05),(1.0,1.07),(1.52,1.14)],.05); T([(1.38,.52),(1.10,.70),(.78,.66),(.52,.48),(.22,.42),(-.16,.52)],.036); T([(1.30,.98),(1.12,.84),(1.24,.74),(1.36,.84)],.03,5)
        if u: T([(-.24,2.02),(.12,2.06),(.60,1.97),(1.02,1.90),(1.36,1.84),(1.54,1.66),(1.46,1.44),(1.26,1.40),(1.16,1.54),(1.27,1.66),(1.38,1.58)],.045,6,4); T([(.20,2.02),(.34,1.74),(.56,1.58),(.76,1.66),(.74,1.84),(.58,1.86),(.54,1.74)],.032,5,4); T([(1.30,1.40),(1.36,1.28),(1.30,1.18)],.036)
def benchfar(L=8.0):
    """the same seat from afar: every slat and the outline of the cast ends, a tenth of the triangles"""
    for d,v in((.22,1.17),(.47,1.13),(.73,1.13),(.99,1.16),(1.24,1.21)): strip('benchf',[[(u,d-.105,v-.035),(u,d+.105,v-.035),(u,d+.105,v+.035),(u,d-.105,v+.035)] for u in(-L/2,L/2)])
    for d,v in((.02,1.45),(-.05,1.69),(-.13,1.93),(-.22,2.17),(-.305,2.41)): q=np.array((-.38,.92))*.085; n=np.array((.92,.38))*.03; o=np.array((d,v)); strip('benchf',[[(u,*p) for p in(o-q-n,o+q-n,o+q+n,o-q+n)] for u in(-L/2,L/2)])
    tube('benchf',[(-L/2,1.49,1.20),(L/2,1.49,1.20)],.075,5); tube('benchf',[(-L/2,-.34,2.54),(L/2,-.34,2.54)],.075,5)
    for u in(-L/2+.02,0.,L/2-.02):
        T=lambda P_,r=.045,m=4:tube('ironf',[(u,d,v) for d,v in P_],r,m,cap=False)
        T([(-.36,2.60),(-.04,1.40),(-.02,1.08),(-.14,.55),(-.42,.03)]); T([(1.55,1.16),(1.62,.95),(1.34,.42),(1.58,.03)]); T([(-.02,1.08),(.75,1.05),(1.52,1.14)],.05); T([(1.38,.52),(.94,.68),(.36,.44),(-.16,.52)],.036,3)
        if u: T([(-.24,2.02),(.60,1.97),(1.36,1.84),(1.54,1.64),(1.36,1.41),(1.16,1.54),(1.30,1.66)],.05); T([(.20,2.02),(.40,1.68),(.72,1.64),(.68,1.86),(.54,1.76)],.036,3)
bench(); SHOW('bench',1); benchfar(); MAIN(); solid('bench',[(-4.05,4.05,-.5,1.6,0,2.6)])
SHOW('stack')
def stack(N=12,far=False,sl=2):
    """a dozen folded deck chairs one behind the other, front to +y at y = 0 (Barker, port side: 21 in. wide, 3 ft 8 in. high, about 6 ft deep). sl: how many of them have their slats drawn"""
    q=np.random.default_rng(21); m=('teakf' if far else 'teakc') if sl<3 else ('benchf' if far else 'benchw'); bx=(lambda x0,x1,y0,y1,z0,z1:strip(m,[[(x,y0,z0),(x,y1,z0),(x,y1,z1),(x,y0,z1)] for x in(x0,x1)])) if far else (lambda *a:box(m,*a))
    for k in range(N):
        y=-.50*k; dx,dz=(0,0) if k==0 else (float(q.normal(0,.035)),float(q.uniform(-.05,.22))); lean=.05; Y=lambda z:y-lean*z
        for s in(-1,1): strip(m,[[(dx+s*.80-.045,Y(z)-.06,z+dz*(z>.1)),(dx+s*.80+.045,Y(z)-.06,z+dz*(z>.1)),(dx+s*.80+.045,Y(z)+.06,z+dz*(z>.1)),(dx+s*.80-.045,Y(z)+.06,z+dz*(z>.1))] for z in((.0,3.44) if far else (.0,1.1,3.44))])
        A=[(u,3.44+.20*(1-(u/.80)**2)) for u in np.linspace(-.80,.80,5 if far else 9)]; strip(m,[[(dx+u,Y(3.4)-.04,3.24+dz),(dx+u,Y(3.4)+.05,3.24+dz),(dx+u,Y(3.4)+.05,t+dz),(dx+u,Y(3.4)-.04,t+dz)] for u,t in A])
        if k<sl or not far: bx(dx-.80,dx+.80,Y(2.82)-.05,Y(2.82)+.06,2.73+dz,2.91+dz); bx(dx-.74,dx+.74,Y(1.1)+.02,Y(1.1)+.13,1.02+dz,1.16+dz)
        if k<sl:
            for i in range(7): u=-.60+.20*i+.10*(k%2 if sl>2 else 0); bx(dx+u-.055,dx+u+.055,Y(3.1)-.015,Y(3.1)+.02,2.9+dz,3.27+dz); bx(dx+u-.055,dx+u+.055,Y(2.1)-.01,Y(2.1)+.03,1.50+dz,2.75+dz)
            bx(dx-.74,dx+.74,Y(1.5)-.03,Y(1.5)+.05,1.46+dz,1.58+dz); bx(dx-.70,dx+.70,Y(.3)+.10,Y(.3)+.18,.24,.34)
        for s in(-1,1):
            a=float(q.uniform(-.25,.35)); L_=[(dx+s*.62,Y(1.1)+.12,1.1+dz),(dx+s*.70,Y(.6)+.17,.55),(dx+s*.72,Y(0)+.16,.0)]; A_=[(dx+s*.88,Y(2.2)-.02,2.1+dz),(dx+s*.93,Y(3.)-.10,3.0+dz),(dx+s*.86,Y(3.6)-.18-a*.3,3.66+dz),(dx+s*(.62-a),Y(3.8)-.30,3.88+dz),(dx+s*(.44-a),Y(3.8)-.36,3.84+dz)]
            if sl>2: A_=[(dx+s*.86,Y(z)-.03-.05*j,z+dz) for j,z in enumerate((2.0,2.7,3.3,3.55+.1*a))]   # darker chairs with straight arms on the raised deck
            tube(m,L_[::2] if far else L_,.055 if far else .052,3 if far else 5,cap=not far); tube(m,A_[:4] if far else crom(A_,3),.055 if far else .05,3 if far else 6,cap=not far)
stack(); SHOW('stack',1); stack(far=True); SHOW('stackr'); stack(4,sl=4); SHOW('stackr',1); stack(4,True,4); MAIN(); solid('stack',[(-.95,.95,-6.1,.25,0,3.7)]); solid('stackr',[(-.95,.95,-1.9,.25,0,3.7)])
def seat(x,y,out,z=0.): put('bench',x,y,z,{(0,1):0.,(1,0):-90.,(-1,0):90.,(0,-1):180.}[out])
for s in(1,-1):
    for y in(-107.7,-156.): seat(29.6*s,y,(s,0))
    seat(33.*s,-121.2,(s,0)); seat(33.*s,-142.8,(s,0)); seat(24.4*s,-212.8,(s,0))   # none beside the raised roof aft: bare deck there in both of Barker's pictures
seat(-29.4,-70.,(-1,0)); seat(22.2,-329.42,(0,-1)); seat(-10.7,-337.8,(-1,0)); seat(27.1,-297.7,(-1,0),RSM)   # Barker: one seat against the after face of the raised roof, one beside the second class entrance to port, one on the raised roof with its back to the starboard rail
[put('stack',x,-336.3-.27*i,0,180.) for i,x in enumerate((-26.07,-24.05,-22.0,-19.95,-17.9))]; [put('stackr',-6.80+2.08*i,-323.1+.07*(i*5%3-1),RSM,180.+.8*(i*7%3-1)) for i in range(8)]   # folded chairs: five stacks beside the steps, and a row inside the after rail of the raised deck. Its two ends are solved from Barker's two photographs (feet hidden by the edge of the deck in both, so it stands well clear of the house); eight of the same width fill it
for s in(1,-1):
    for y0,n in((-79.,3),(-112.,2)):
        for k in range(n): put('chair',(33. if y0>-170 else 28.)*s+(2. if y0==-112. else 0)*s,y0-3.2*k,0,(0. if s>0 else 180.)+float(rs.normal(0,3)))
SHOW('winch')
def winch():
    """electric boat winch: motor, gear case, two warping ends"""
    box('iron',-1.5,1.5,-1.9,1.9,0,.35); K=[(.9*math.cos(a),.9*math.sin(a)) for a in np.linspace(0,2*np.pi,15)]; g=lambda x0,x1,r,z,m,y=0.:(grid(m,[[(x,y+p*r/.9,z+q*r/.9) for x in(x0,x1)] for p,q in K],[[(0,0)]*2]*15),[add(m,[(x,y+p*r/.9,z+q*r/.9) for p,q in K[:-1]],[tuple(range(14))],[[(0,0)]*14]) for x in(x0,x1)])
    g(-1.0,.9,.85,1.35,'steelg',.75); box('steelg',-.45,.45,-1.6,.2,.35,2.2); g(-1.35,1.35,.16,1.5,'steelg',-.75)
    for s in(-1,1): grid('iron',[[(s*(.6+x),-.75+r*p/.9,1.5+r*q/.9) for x,r in((0,.62),(.12,.42),(.55,.36),(.9,.52),(.95,.55),(.95,0.))] for p,q in K],[[(0,0)]*6]*15)
winch(); MAIN(); solid('winch',[(-1.7,1.7,-1.9,1.9,0,2.3)])   # those abaft the tank rooms are drawn further down
[tube('teakw',[(s*45.,73.8,4.15),(s*45.,95.4,4.15)],[.16,.13],8) for s in(1,-1)]   # with the spar along the rail
SHOW('fan')
def fan():   # Sirocco fan with its motor (Shipbuilder Fig. 120), +x away from the house
    F=lambda u,v,d:(d,u,2.6+v); C=[(1.9*math.cos(a),1.9*math.sin(a)) for a in np.linspace(0,2*np.pi,25)]; C=[(p*(1+.16*max(0,math.sin(a/2))),q*(1+.16*max(0,math.sin(a/2)))) for (p,q),a in zip(C,np.linspace(0,2*np.pi,25))]; [poly('paint',F,C[:-1],d) for d in(0,1.7)]; grid('paint',[[F(*p,d) for d in(0,1.7)] for p in C],[[(0,0)]*2]*25); tube('paint',[F(p*.55,q*.55,1.75) for p,q in C],.12,6,cap=False); poly('grate',F,[(p*.52,q*.52) for p,q in C[:-1]],1.73); box('paint',0,1.7,-2.2,2.2,0,.8)
    lathe('steelg',[(0,0),(.95,0),(1.05,.2),(1.05,1.6),(.95,1.8),(0,1.8)],(3.2,0,.9),16); box('paint',2.,4.4,-1.3,1.3,0,.9)
fan(); MAIN(); solid('fan',[(0,4.4,-2.3,2.3,0,4.9)]); [put('fan',x,y,z,d) for x,y,z,d in((-11.2,-90.,RH,180),(17.,-92.,RH,0),(12.,-152.5,RH,0),(-11.,-152.5,RH,180),(-10.6,-37.,0,180),(11.9,-191.5,0,0))]
SHOW('cowl'); cowl(5.5,.85); MAIN(); solid('cowl',[(-.6,.6,-.6,.6,0,5.)]); [put('cowl',x,y,z,90.) for x,y,z in((14,-70,HE+.1),(-6.2,45.4,HO+.1),(6.2,45.4,HO+.1))]   # there were five more, on the gymnasium and the casing house. Barker's pictures show sky and bare funnel there
s=1; x0,x1=8.6,17.3; F=WY(87.6,1)   # large white hooded ventilator before the first funnel, its mouth forward: to starboard only (departure photograph)
PR.toward('paint',[[(x,y,z) for x in(x0,x1)] for y,z in((82.6,HO+.1),(82.6,HO+4.2),(84.6,HO+8.0),(87.6,HO+8.0))],[[(0,0)]*2]*4,(0,-1,.6)); [KEEP.add(CID[0]) or add('paint',[(x,82.6,HO+.1),(x,87.6,HO+.1),(x,87.6,HO+8.0),(x,84.6,HO+8.0),(x,82.6,HO+4.2)],[(0,1,2,3,4) if x==x1 else (4,3,2,1,0)],[[(0,0)]*5]) for x in(x0,x1)]
a,b=9.6,15.3; wallr('paint',F,x0,x1,HO+.1,HO+8.0,[(a,b,HO+4.1,HO+6.3)]); rect('gloom',WY(86.4,1),a-.3,b+.3,HO+3.8,HO+6.6,0); jamb('paint',F,a,b,HO+4.1,HO+6.3,0,-1.2); frame('paint',F,x0,x1,HO+.1,HO+8.0,[(0,0),(0,.10),(-.16,.10),(-.16,0)])
[rail([(22.4*s,84.6),(22.4*s,98.9),(10.4*s,98.9)],HO+.18,3.2,(1.6,),gap=4.8) for s in(1,-1)]   # rail round the fore end of the roof (photographs of 10 and 11 April 1912)
HW=dict(globals()); exec(open('rooms/_house.py').read(),HW); HW['house_all'](); [HW['winch'](s*14.65,-237.,s) for s in(1,-1)]; [tube('iron',[(s*a,-235.6,.4),(s*b,-235.6,6.4)],.075,6) for s in(1,-1) for a,b in((12.1,11.7),(14.7,14.35))]; MOVE,N0,WF,WA,disc=[HW[k] for k in('MOVE','N0','WF','WA','_disc')]   # officers' house, wheelhouse and bridge, with names of their own
exec(open('rooms/_ends.py').read())
quad('sea',[(-2500,-2500,-60),(2500,-2500,-60),(2500,2500,-60),(-2500,2500,-60)],[(0,0)]*4)
s_=np.array((-.62,.35,.70)); lamp(*(s_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*33,y,z) for s in(1,-1) for y in range(-355,104,17) for z in(5.4,1.)]+[(s*x,y,8.) for s in(1,-1) for x in(20,14) for y in(-90,-105,-130,-150,-275,-300,-320)]+[(x,y,z) for x in(-60,60) for y in range(-520,300,45) for z in(-20,4)]+[(x,y,40) for x in(-32,0,32) for y in range(-540,300,30)]+[(x,y,5.4) for x in(-40,-30,-18,18,30,40) for y in(111.5,115)]+[(x,-368,5) for x in(-25,0,25)]+[(s*14,y,14.) for s in(1,-1) for y in(10,30,-15,-60,-170,-215,-240,-345)]+[(0,y,92.) for y in(56,-62,-182,-298)]+[(s*38.5,104,5) for s in(1,-1)]
eyes+=[(0,-222.,20.),(0,-245.,17.),(9.,-250.,9.),(-9.,-250.,9.),(6.,-257.,9.),(-6.,-257.,9.),(20.,-247.,6.),(-20.,-247.,6.),(6.,-306.,11.5),(-6.,-306.,11.5),(20.,-218.,13.),(-16.,-218.,13.),(11.4,-338.,7.),(-12.,-331.,5.),(12.,-331.,5.),(16.,-284.,5.),(-17.,-284.,5.),(3.,-330.6,2.),(0.,-200.,19.),(24.,-228.,14.),(-26.,-222.,12.),(0.,-261.,6.)]
eyes+=[(x,y,5.4) for x in(-9,0,9) for y in(N0-6,N0-13,WF-2.5,WF-9)]+[(x,WF+3,3) for x in(-6,6)]+[(s*16,102,5) for s in(1,-1)]+[(s*44.4,112.,5.2) for s in(1,-1)]+[(-14.,-231.,5.),(-5.,-231.,5.),(0,-100.,9.),(0,-100.,16.),(12.,-130.,9.),(-12.,-130.,9.)]
eyes+=[(x,y,A_+5.4) for x in(-40,-20,0,20,40) for y in(119.,)]+[(x,129.,B_z+5.4) for x in(-40,-20,0,20,40)]+[(x,y,C_+5.) for x in(-34,-13,13,34) for y in(137,165,179)]+[(x,y,C_+5.) for x in(-11.2,11.2) for y in(188.8,190.)]+[(x,y,B_z+5.4) for x in(-24,-10,10,24) for y in(192,210)]+[(x,y,B_z+5.4) for x in(-10,10) for y in(236,250,265,280)]+[(0,298,B_z+7.)]
eyes+=[(s*x,y,A_+5.4) for s in(1,-1) for x,y in((40,-370),(20,-380),(15,-392),(6,-410))]+[(s*x,y,B_z+5.) for s in(1,-1) for x,y in((39,-385),(39,-405),(28,-405),(12.5,-399),(12.5,-420),(0,-398.5),(20,-410))]+[(s*x,y,C_+5.) for s in(1,-1) for x,y in((35,-420),(20,-433),(20,-450),(35,-465),(22,-476),(18,-484))]+[(35.,-482.,C_+5.)]+[(s*x,y,B_z+5.4) for s in(1,-1) for x,y in((18,-476),(30,-500),(12,-508),(24,-522),(20,-539.4),(8,-549),(20,-560),(4,-572))]+[(s*x,-539.4,B_z+14.5) for s in(1,-1) for x in(4,20,34)]
eyes+=HW['HEYES']
for n_,b in SOLQ:
    if INST.get(n_): _solid(n_,b)
VIEWS=dict(gymdoor=((36,-42,5.4),(28,-31,4.5),70),br1=((0,N0-14.,5.6),(0,N0,4.6),84),br2=((9,WF+2,5.6),(-12,N0-2,3.6),80),wh1=((0,WA+3.2,5.6),(0,WF,4.8),86),wh2=((8.4,WF-2.6,5.8),(-6,WA,4.4),88),wh3=((-8.4,WF-3,5.8),(8,WA+4,4.),88),brf=((30,N0+22,2),(0,N0-6,5),62),fwd=((-20,150,-22),(18,192,-18),74),wing=((30,113,5.4),(46,112.5,4.6),76),wing2=((25,101,5.4),(16,108,4.5),84),aft=((24,-452,-21.8),(-8,-414,-13),84),poop=((12,-500,-13),(-6,-540,-11),80),nest=((NC[0],NC[1]+1.2,ZN+5.4),(0,310,-10),80),nest2=((16,222,-2),(0,NC[1],14),70),roof=((36,62,14),(17,48,9),80),stern=((-24,-562,-13),(-6,-530,-9),76),aft2=((16,-393,-4),(26,-376,-1.4),84),prom=((32,-96,5.4),(35,-20,7.5),72),rau=((25,-373,5.6),(18,-260,14),68),bark=((-23.5,-352,5.9),(-24.5,-250,7.5),62),boats=((31.5,-48,5.4),(43,-6,5.),70),port=((-32,-16,5.4),(-37,64,6),70),wells=((-29,92,5.4),(-33.5,99,0.),84),bow=((0,204,-12.8),(0,290,-16),76),funnel=((-31,-150,5.4),(-4,-60,40),76),over=((150,150,70),(0,-60,0),60),high=((-160,-420,110),(0,-60,0),62),low=((210,250,10),(0,60,-5),50),davit=((32.,-12.5,5.),(41,-13,6),62),afend=((-30,118,-4.1),(20,122,-4.6),84),bfwd=((-36,128.5,-13.1),(10,127,-14.5),84),baft=((40,-388,-13.1),(10,-410,-14.),84),recess=((-24,-473,-22.1),(-12,-486,-23),84),deck5=((38,-362,5.4),(-30,-345,3.4),76),comp=((13,-137,8.),(0,-111,12),76),houses=((-31,-222,5.4),(-14,-196,5),84),eng=((-21.5,-231.0,5.4),(-4,-230.4,3.6),80),officers=((31,72,5.4),(23,40,4.6),72),gate=((31,20,5.4),(26,44,2.6),70),dock=((6,-538.5,ZB+5.4),(-14,-541,ZB+1),84),fore2=((-24,262,-13),(4,250,-17),72))
if os.environ.get('PV'): VIEWS.update({k:tuple(tuple(x) if isinstance(x,list) else x for x in v) for k,v in __import__('json').loads(os.environ['PV']).items()})
VIEWS.update(HW['HVIEWS'])
def nav(): return None
if __name__=='__main__': finish(ID,eyes,VIEWS,[(33,-60,6.),(-33,-60,6.),(0,N0-10,5.6),(0,WF-6,5.6)],nav,sky=((1,1,1),1.,'d_sky.hdr'),res=4096,exposure=.62,extra=dict(move=MOVE,eye=[[-13.4,13.4,WF+.3,N0-.4,0,8.6,1.75],[-9.9,9.9,WA,WF-.2,0,8.8,3.1],[-22.8,-2.,-232.6,-229.3,0,7.3,3.4]],sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-60),fog=['#c3d3e0',.00052]))
