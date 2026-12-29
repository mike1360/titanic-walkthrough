"""Titanic's open decks: the Boat Deck with the bridge, both open ends of A Deck and B Deck, the well decks, the forecastle and the poop, with the ship's outside and the sea.
X starboard, Y forward from the staircase's forward bulkhead, Z above the Boat Deck. Decks: A -9.5, B and forecastle and poop -18.5, C -27.5, sea -60.
Places are read from the builder's 1911 plates in ship feet (blender/plans), the officers' house and the bridge from Titanic's own plan, heights partly from the side view, fittings from period photographs (research/rooms/prom.md, last part)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
_solid=solid; SOLQ=[]; solid=lambda n,b:SOLQ.append((n,b))   # handed to the kit at the end, when all copies stand
rs=np.random.default_rng(4)
FAR=dict(cut=30.)
mat('plank',tex='d_plank.jpg',nrm='d_plank_n.png',rough=.72,ns=.7,lm=True,bakecol=(.45,.36,.26)); mat('pitchplank',tex='pm_pitch.jpg',nrm='d_plank_n.png',rough=.75,ns=.75,lm=True,bakecol=(.40,.28,.16))   # yellow pine above, pitch pine on forecastle, poop and well decks
mat('white',tex='d_steel.jpg',nrm='d_steel_n.png',rough=.42,ns=.5,lm=True,bakecol=(.8,.79,.75)); mat('paint',(.80,.79,.75),.40); mat('roof',(.44,.42,.37),.8,lm=True); mat('farwhite',(.78,.77,.73),.5,web=dict(cut=7.)); mat('hull',(.018,.018,.020),.42,web=FAR); mat('gold',(.62,.42,.12),.4,.3,web=FAR); mat('buffp',(.55,.33,.14),.55,web=dict(cut=6.))
mat('buff',tex='d_funnel.jpg',nrm='d_funnel_n.png',rough=.5,ns=.7,web=dict(cut=6.),bakecol=(.6,.34,.13)); mat('fblack',(.022,.021,.020),.6,web=dict(cut=6.)); mat('mast',(.55,.33,.14),.55,web=dict(cut=8.))
mat('boat',(.80,.79,.75),.45,web=dict(cut=2.6,sharp=30)); mat('name',tex='d_name.jpg',rough=.45,bakecol=(.75,.7,.68)); mat('sign',tex='d_sign.jpg',rough=.4,bakecol=(.75,.74,.7)); mat('canvas',(.66,.63,.55),.9,web=dict(cut=2.6,sharp=60))
mat('rope',(.30,.235,.15),.95,web=dict(cut=6.)); mat('wire',(.10,.10,.10),.5,.5,web=dict(cut=14.,spp=60)); mat('teak',(.20,.10,.045),.5); mat('teakw',(.24,.13,.06),.55); mat('railw',tex='pm_teak.jpg',nrm='pm_teak_n.png',rough=.42,ns=.5,bakecol=(.22,.11,.05),web=dict(k='wood',cut=5.)); mat('margin',tex='pm_teakw.jpg',rough=.62,bakecol=(.26,.16,.08),web=dict(k='wood',cut=6.))
mat('iron',(.03,.03,.03),.5,.4); mat('steelg',(.22,.22,.22),.4,.7); mat('brass',(.72,.53,.27),.28,1.); mat('bronze',(.085,.055,.030),.42,.55); mat('way',(.20,.19,.17),.8,web=dict(cut=6.)); mat('gloom',(.030,.024,.020),.9); mat('skin',(.3,.27,.22),.9,web=dict(cut=99.))
mat('glass',(.035,.05,.06),.06,0,two=True,bakecol=(.05,.05,.05)); mat('lampg',(.75,.76,.72),.25); mat('dish',(1.,.90,.72),.3,emit=1.7); mat('grate',(.10,.09,.08),.7); mat('red',(.55,.03,.02),.3); mat('green',(.02,.30,.10),.3); mat('sea',(.03,.075,.10),.25,web=dict(noexport=1)); mat('dial',tex='d_dial.jpg',rough=.35,bakecol=(.7,.68,.6))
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
def rail(pts,z=0.,h=3.5,bars=(1.25,2.4),m='paint',gap=5.,cap=None,ends=True):
    """rail along a line of places. cap: round teak hand rail"""
    P=[np.array(p[:2],float) for p in pts]; k=stanchion(h,bars,cap)
    for i,(a,b) in enumerate(zip(P,P[1:])):
        l=float(np.linalg.norm(b-a))
        if l<.05: continue
        n=max(1,round(l/gap)); dg=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])); [put(k,*(a+(b-a)*t),z,dg) for t in np.linspace(0,1,n+1)[(0 if i==0 or l>3 else 1):] if ends or 0<t<1]
        [tube(m,[(*a,z+v),(*b,z+v)],.036,5,cap=False) for v in bars]
        if not cap: tube(m,[(*a,z+h),(*b,z+h)],.055,6,cap=False)
    if cap: Q=[(*p,z+h) for p in P]; tube('railw',Q,.155,10,cap=True)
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
def archwin(F,w=1.225,v0=3.3,h=3.6):
    P=arch(0,v0,w,h,12); poly('glass',F,P,.04); ring('bronze',F,P,[(-.20,0),(-.20,.09),(-.06,.12),(.08,.10),(.08,.03)])
    for u in(-.42,.42): slab('bronze',F,u-.045,u+.045,v0,v0+h+.1,.04,.08)
    for k in range(4): slab('bronze',F,-w,w,v0+h*(k+1)/4-.045,v0+h*(k+1)/4+.045,.04,.08)
    tube('bronze',[F(.42*math.cos(a),v0+h+.42*math.sin(a),.06) for a in np.linspace(0,np.pi,9)],.04,4,cap=False)
    for a in(45,90,135): u,v=math.cos(math.radians(a)),math.sin(math.radians(a)); tube('bronze',[F(.42*u,v0+h+.42*v,.06),F(w*u,v0+h+w*v,.06)],.04,4,cap=False)
archwin(LF)
SHOW('offw')   # officers' house: 22 by 43 inches, bronze, round corners, the upper third hinged at its head and standing a little open (photograph of 1912)
def offwin(F,w=.917,v0=3.75,h=3.583):
    R_=lambda a,b,c,e,r:[(b-r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(0,np.pi/2,4)]+[(a+r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(np.pi/2,np.pi,4)]+[(a+r+r*math.cos(t),c+r+r*math.sin(t)) for t in np.linspace(np.pi,1.5*np.pi,4)]+[(b-r+r*math.cos(t),c+r+r*math.sin(t)) for t in np.linspace(1.5*np.pi,2*np.pi,4)]
    ring('bronze',F,R_(-w-.10,w+.10,v0-.10,v0+h+.10,.28),[(.06,0),(.06,.10),(0,.16),(-.12,.16),(-.12,.02)]); m=v0+h*.655; slab('bronze',F,-w,w,m-.07,m+.07,.02,.14); poly('glass',F,R_(-w,w,v0,m,.2),.03)
    t=math.radians(17); H_=h*.345-.08; G=lambda u,q,d:F(u,v0+h-.02-q*math.cos(t)+d*math.sin(t),.12+q*math.sin(t)+d*math.cos(t)); rect('glass',G,-w+.10,w-.10,.08,H_-.06,.02); frame('bronze',G,-w+.02,w-.02,0,H_,[(0,0),(0,.07),(-.11,.07),(-.11,.01)])   # q runs down from the hinge
    slab('bronze',F,-w-.05,w+.05,v0-.26,v0-.10,0,.20); [ball('bronze',F(u,v0+.25,.17),.055,n=4,m=8) for u in(-w-.02,w+.02)]
offwin(LF)
SHOW('lampo')   # bulkhead lamp: iron ring, glass, a hood above
def lampb(F,v=7.3):
    p=[F(q*math.cos(a),v+q*math.sin(a),d) for a in np.linspace(0,2*np.pi,15) for q,d in((.46,0),(.46,.32),(.36,.40))]; p=np.array(p).reshape(15,3,3); grid('paint',p,[[(0,0)]*3]*15); g=[F(q*math.cos(a),v+q*math.sin(a),d) for a in np.linspace(0,2*np.pi,15) for q,d in((.36,.40),(.30,.52),(.16,.58),(0.01,.60))]; g=np.array(g).reshape(15,4,3); grid('dish',g,[[(0,0)]*4]*15)
lampb(LF)
SHOW('port')   # round side light, brass rim
def port(F,v=5.4,r=.5):
    C=[(r*math.cos(a),v+r*math.sin(a)) for a in np.linspace(0,2*np.pi,17)]; poly('glass',F,C[:-1],.03); tube('brass',[F(*q,.05) for q in C],.075,6,cap=False)
port(LF)
SHOW('louv')
def louvre(F,v=2.,w=1.6,h=3.): slab('grate',F,-w,w,v,v+h,0,.03); frame('paint',F,-w,w,v,v+h,[(-.12,0),(-.12,.12),(0,.12),(0,.03)]); [slab('paint',F,-w,w,v+q,v+q+.12,.03,.12) for q in np.arange(.15,h-.1,.33)]
louvre(LF); MAIN()
def on(k,F,*us,v=0.): [put(k,*face(F,u,v)) for u in us]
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
RH=3.1; HO=9.4; HE=10.; HC=8.6; BX=46.3; YA1,YA2,XA,YF=-360.,-375.6,32.,113.4   # raised roofs, officers' house, entrance, casing houses; ends of the deck
NX=np.array([(0,125.5),(15,125.5),(17,125.3),(21,124.3),(24,122.9),(28,120.9),(30.7,118.9),(35,117.2),(40.6,116.1),(46.5,116.)]); nose=lambda x:float(np.interp(abs(x),NX[:,0],NX[:,1]))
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
LR=SB_+[(-10.4,-76.)]+PB_+[(-10.2,-163.4),(-10.2,-147.),(11.2,-147.),(11.2,-163.4)]; SR=rrect(-28.2,28.9,-329.1,-262.7,3.)
U1=[(28.3,-76.),(28.3,3.3),(22.8,3.3),(22.8,99.3),(10.05,99.3),(10.05,95.6),(-10.05,95.6),(-10.05,99.3),(-22.8,99.3),(-22.8,3.3),(-28.3,3.3),(-28.3,-28.4),(-10.4,-28.4)]+PB_+[(-19.8,-163.4),(-19.8,-175.4),(-10.2,-175.4),(-10.2,-193.9),(11.2,-193.9),(11.2,-188.8),(17.9,-188.8),(17.9,-181.5),(25.4,-181.5),(25.4,-163.4)]+SB_
Rk=lambda x0,x1,y0,y1:[(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
U2=[(23.3,-233.5),(23.3,-205.1),(-22.9,-205.1),(-22.9,-233.5),(-9.8,-233.5),(-9.8,-254.4),(11.2,-254.4),(11.2,-233.5)]; U4=Rk(-10.1,10.2,-359.7,-332.2); WELP=(-34.4,-31.6,95.1,101.95); WELS=(32.3,34.9,95.,101.45)
area('plank',[[(BX,YA1),(BX,108.),(-BX,108.),(-BX,YA1),(-XA,YA1),(-XA,YA2),(XA,YA2),(XA,YA1)],U1,U2,SR,U4,Rk(*WELP),Rk(*WELS)],0.)
e_=[-BX,-35,-28,-24,-17,-8.5,0,8.5,17,24,28,35,BX]
for a,b in zip(e_,e_[1:]): quad('plank',[(a,108,0),(b,108,0),(b,nose(b),0),(a,nose(a),0)],[(a/TS[0],4.5),(b/TS[0],4.5),(b/TS[0],nose(b)/24),(a/TS[0],nose(a)/24)])
# ---- raised roofs over the lounge, the reading room and the smoking room
area('plank',[LR,Rk(-6.5,7.2,-140.4,-117.)],RH); area('plank',[SR,Rk(-9.1,10.9,-307.9,-262.75)],RH)
LIP=[(0,-.45),(-.10,-.42),(-.22,-.20),(-.30,-.15),(-.30,.06),(-.2,.12),(.25,.12),(.25,0)]
def edge(P,z0,z1,close=False):
    """low plating with its half-round lip, along a line that has the outside on its right"""
    Q=P+P[:1] if close else P
    for p,q in zip(Q,Q[1:]):
        F,L=LN(p,q); n=max(1,round(L/22)); [rect('white',F,L*k/n,L*(k+1)/n,z0,z1,0,sc=(8,10)) for k in range(n)]
    sweep('paint',[(*p,z1) for p in P[::-1]],LIP,closed=close)
edge([(25.4,-163.4)]+SB_,0,RH); edge(PB_+[(-19.8,-163.4)],0,RH); edge(SR,0,RH,True)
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
def rungs(x,y,z0,z1,nx,ny,w=.72,top=3.2):
    """vertical iron ladder; (nx,ny) points from the ladder to the climber"""
    s=(-ny,nx)
    for q in(-w,w):
        a=(x+s[0]*q,y+s[1]*q); tube('paint',[(*a,z0),(*a,z1),(*a,z1+top*.8),(a[0]-nx*.35,a[1]-ny*.35,z1+top),(a[0]-nx*1.2,a[1]-ny*1.2,z1+top),(a[0]-nx*1.5,a[1]-ny*1.5,z1+top*.8),(a[0]-nx*1.5,a[1]-ny*1.5,z1)] if top else [(*a,z0),(*a,z1)],.075,6)
        for z in np.arange(z0+2.,z1,6.): tube('paint',[(*a,z),(a[0]-nx*.45,a[1]-ny*.45,z)],.05,5,cap=False)
    n=int(round((z1-z0)/1.)); [tube('iron',[(x-s[0]*w,y-s[1]*w,z0+(z1-z0)*k/n),(x+s[0]*w,y+s[1]*w,z0+(z1-z0)*k/n)],.055,6,cap=False) for k in range(1,n+1)]
G1=[(28.5,-159.9,-1,0),(-28.5,-159.9,1,0),(-14.3,-60.,0,-1),(22.3,-104.6,0,-1)]; G2=[(-15.6,-329.1,0,1),(16.3,-329.1,0,1),(-16.9,-262.7,0,-1),(16.2,-262.7,0,-1)]
[steps(*g) for g in G1+G2]; inn=lambda P,e,c=False:(lambda q:q+q[:1] if c else q)([tuple(np.array(p)-np.array(n)*e) for p,n in zip(P,geo.offs(np.array(P,float),c))])   # rail a little inside the lip
RR=dict(h=3.3,bars=(1.7,),gap=5.5); railgap(inn([(25.4,-163.4)]+SB_,.45),RH+.02,G1,**RR); railgap(inn(PB_+[(-19.8,-163.4)],.45),RH+.02,G1,**RR)
railgap(inn(SR,.45,True),RH+.02,G2,**RR)
# ---- deckhouses. Openings that lead into a room are real ones; all other windows and doors are shut
def openwall(m,p,q,z1,doors=(),plinth=1.6):
    """one outside wall with openings into rooms: doors = [(place along the wall, width, height, space)]"""
    F,L=LN(p,q); H=[(c-w/2,c+w/2,-1.,h) for c,w,h,to in doors]; n=max(1,round(L/24)); e=np.linspace(0,L,n+1); [wallr(m,F,a,b,0,z1,[(max(x0,a),min(x1,b),c,d) for x0,x1,c,d in H if x1>a and x0<b],sc=(8,10)) for a,b in zip(e,e[1:])]
    x=[-.04]+[v for h in sorted(H) for v in(h[0]-.24,h[1]+.24)]+[L+.04]; [slab('paint',F,a,b,0,plinth,0,.05) for a,b in zip(x[::2],x[1::2]) if b-a>.05]
    for c,w,h,to in doors: opening(F,c-w/2,c+w/2,h); way(F,c,w,h,to); slab('brass',F,c-w/2,c+w/2,.0,.04,-.35,.02)
    return F
# officers' house: outline of Titanic's own plan, 96 ft long; windows from its rooms
OWP=[90.15,8.3,20.32,26.4,32.4,35.6,44.65,53.65,62.9,71.95,77.95,84.15,96.15]; OWS=[8.2,14.3,23.3,32.1,35.5,44.4,56.55,62.85,71.85,80.8,87.1,96.]
F=openwall('white',(22.8,3.3),(22.8,99.3),HO,[(50.8-3.3,1.95,6.3,'officers')]); on('offw',F,*[y-3.3 for y in OWS]); on('lampo',F,*[y-3.3 for y in(17.4,41.2,54.,75.6)])
F=openwall('white',(-22.8,99.3),(-22.8,3.3),HO,[(99.3-47.6,1.95,6.3,'officers')]); on('offw',F,*[99.3-y for y in OWP]); on('lampo',F,*[99.3-y for y in(14.2,50.9,67.6,87.)])
for p,q in(((22.8,99.3),(10.05,99.3)),((-10.05,99.3),(-22.8,99.3))): F=openwall('white',p,q,HO); on('offw',F,abs(p[0]-16.25)if p[0]>0 else 16.25-10.05)
SHOW('skid')   # round side light at the foot of the wall, 8 in clear
port(LF,.88,.34); MAIN(); [put('skid',*face(LN((s*22.85,0.),(s*22.85,1.*s))[0],s*y)) for s in(1,-1) for y in(6.,18.,25.6,42.,59.6,68.,92.4)]
roofs([(-22.8,22.8,3.3,95.6),(-22.8,-10.05,95.6,99.3),(10.05,22.8,95.6,99.3)],HO+.1)
sweep('paint',[(*p,HO) for p in[(22.8,3.3),(22.8,99.3),(10.4,99.3)]][::-1],CORN); sweep('paint',[(*p,HO) for p in[(-10.4,99.3),(-22.8,99.3),(-22.8,3.3)]][::-1],CORN)
RUN=[(23.25,29.3),(-23.25,29.3)]; [rungs(x,y,0,HO+.1,math.copysign(1,x),0) for x,y in RUN]; railgap([(22.5,3.8),(22.5,99.),(-22.5,99.),(-22.5,3.8)],HO+.1,[(22.5,29.3),(-22.5,29.3)],h=3.2,bars=(1.6,),gap=6.)
box('paint',-10.4,10.4,50.3,86.8,HO,HO+3.4); cornice([(10.4,86.8),(-10.4,86.8),(-10.4,50.3),(10.4,50.3)],HO+3.4); rail([(10.1,86.5),(-10.1,86.5),(-10.1,50.6),(10.1,50.6),(10.1,86.5)],HO+3.58,3.2,(1.6,),gap=6.)
# first class entrance and gymnasium
ES=[-19.6,-13.5,-6.3,-.3]; EP=[-25.1,-17.7,-11.8,-6.,.3]; GY=[-34.5-5.35*i for i in range(8)]
F=openwall('white',(28.3,-28.4),(28.3,3.3),HE,[(28.4-26.,2.5,6.8,'stairs2')]); on('arch',F,*[y+28.4 for y in ES]); on('lampo',F,28.4-9.9)
F=openwall('white',(-28.3,3.3),(-28.3,-28.4),HE); on('arch',F,*[3.3-y for y in EP]); on('lampo',F,3.3+8.9)
openwall('white',(28.3,3.3),(22.8,3.3),HE); openwall('white',(-22.8,3.3),(-28.3,3.3),HE); F=openwall('white',(-28.3,-28.4),(-10.4,-28.4),HE,[(28.3-25.4,2.5,6.8,'stairs2')]); on('lampo',F,5.4)
F=openwall('white',(28.3,-76.),(28.3,-28.4),HE,[(76-31.25,2.6,6.9,'gym')]); on('arch',F,*[y+76 for y in GY]); on('lampo',F,76-53.2)
for a,b in zip(GY,GY[1:]):   # white hand rail between the windows (photograph of T. W. McCawley, April 1912)
    p=[F(76+(a+b)/2+q,3.55,d) for q,d in((-.85,0),(-.85,.2),(.85,.2),(.85,0))]; tube('paint',p,.05,6)
F=openwall('white',(-10.4,-28.4),(-10.4,-60.),HE); on('louv',F,9.,24.); shutdoor(F,16.5); F=openwall('white',(-10.4,-60.),(-10.4,-76.),HE,plinth=RH); on('louv',F,8.,v=RH-.4); F=openwall('white',(-10.4,-76.),(28.3,-76.),HE,plinth=RH); on('port',F,14.,20.,v=RH-.4); shutdoor(F,8.,RH)
roofs([(-28.3,28.3,-28.4,3.3),(-10.4,28.3,-76,-28.4)],HE+.1); cornice([(22.8,3.3),(-28.3,3.3),(-28.3,-28.4),(-10.4,-28.4),(-10.4,-76.),(28.3,-76.),(28.3,3.3)],HE); rail([(22.8,3.),(28.,3.),(28.,-75.7),(-10.1,-75.7),(-10.1,-28.1),(-28.,-28.1),(-28.,3.),(-22.8,3.)],HE+.18,3.2,(1.6,),gap=6.)
def porch(X,s,y0,yw,z=8.6,d=4.6,sign=0):
    """entrance porch: rounded canopy on a windbreak wall at yw"""
    P=[(X,y0)]+[(X+s*(d-1.8+1.8*math.sin(a)),y0+1.8-1.8*math.cos(a)) for a in np.linspace(0,np.pi/2,6)]+[(X+s*d,yw),(X,yw)]; k=-1 if s<0 else 1
    for m,v,f in(('roof',z+.62,k),('paint',z,-k)): KEEP.add(CID[0]); add(m,[(*p,v) for p in P],[tuple(range(len(P)))[::f]],[[(p[0]/4,p[1]/4) for p in P][::f]])
    path=[(*p,z) for p in P[:-1]]; path=path if s<0 else path[::-1]; sweep('paint',path,[(0,0),(-.12,0),(-.22,.12),(-.22,.46),(-.1,.62),(0,.62)]); box('paint',X,X+s*d,yw-.12,yw+.12,.0,z); tube('paint',[(X+s*(d-.02),yw,0),(X+s*(d-.02),yw,z)],.16,8); on('lampo',WY(yw-.12,-1),X+s*2.3,v=.2)
    x0,x1=sorted((X+s*(d+.05),X+s*(d+3.2)))
    for Y,k in((yw+.06,1),(yw-.06,-1)): a,b=(x1,x0) if k>0 else (x0,x1); quad('sign',[(a,Y,z-.55),(b,Y,z-.55),(b,Y,z+.15),(a,Y,z+.15)],[(0,.5+sign*-.5),(1,.5+sign*-.5),(1,1-sign*.5),(0,1-sign*.5)])
    box('iron',x0,x1,yw-.055,yw+.055,z-.60,z+.20)
porch(28.3,1,-33.2,-23.7)
# casing house round the third funnel, with the officers' mess, its pantry and a store against it
def shut(P,z1,win=(),z0=0.,m='white',rf=True,rl=True,skip=(),pl=1.6):
    """closed deckhouse on an outline; win: (side, how far along, kind)"""
    FF=outside(m,P,z0,z1,skip=skip,plinth=pl)
    for i,u,k in win: F=FF[i][0]; shutdoor(F,u,z0) if k=='door' else steeldoor(F,u,z0) if k=='steel' else on(k,F,u,v=z0)
    if rf: area('roof',[P],z1+.1,sc=(4.,2.)); cornice(P,z1)
    if rl: rail(inn(P,.3,True),z1+.18,3.2,(1.6,),gap=6.)
    return FF
shut([(11.2,-193.9),(11.2,-147.),(-10.2,-147.),(-10.2,-193.9)],HC,[(0,2.6,'door'),(0,34.,'louv'),(2,11.,'louv'),(2,40.,'door'),(2,33.5,'louv'),(3,5.,'louv'),(3,16.,'louv'),(1,10.7,'louv')])
shut([(25.4,-181.5),(25.4,-163.4),(11.2,-163.4),(11.2,-181.5)],HC,[(0,4.5,'arch'),(0,12.,'arch'),(3,9.,'arch')],skip=(2,)); shut([(17.9,-188.8),(17.9,-181.5),(11.2,-181.5),(11.2,-188.8)],HC,[(0,3.6,'door'),(3,3.2,'louv')],skip=(1,2),rl=False); shut([(-10.2,-175.4),(-10.2,-163.4),(-19.8,-163.4),(-19.8,-175.4)],HC,[(2,6.,'door'),(3,4.,'louv')],skip=(0,))
# tank rooms with the engine room's skylight between them, dome over the after stairs
DE=231.0-205.1   # way in to the engine room: a passage through the after end of the port tank room (an adjustment, the real one is not recorded)
FF=outside('white',U2,0,HC,holes={2:[(DE-1.25,DE+1.25,-1.,6.5)]}); [on('arch',FF[i][0],*u) for i,u in((0,(15.5,21.5)),(2,(6.5,12.5)),(1,(5.,11.,17.,29.,35.,41.)))]; [shutdoor(FF[i][0],u) for i,u in((0,9.5),(2,18.9))]; [on('lampo',FF[i][0],u) for i,u in((0,12.6),(2,15.8))]
[on('port',FF[k][0],u) for k in(4,6) for u in(4.,10.5,17.)]; on('port',FF[5][0],5.,16.); area('roof',[U2],HC+.1,sc=(4.,2.)); cornice(U2,HC); rail(inn(U2,.3,True),HC+.18,3.2,(1.6,),gap=6.)
opening(FF[2][0],DE-1.25,DE+1.25,6.5); steeldoor_=LN((-23.05,-232.35),(-25.45,-232.75))[0]; slab('paint',steeldoor_,0,2.35,.12,6.45,-.12,0); [tube('steelg',[steeldoor_(2.1,v,-.02),steeldoor_(2.3,v+.14,.16)],.045,5) for v in(1.6,3.6,5.6)]
rect('roof',FL(.02),-22.95,-2.,-232.55,-229.35,0); rect('white',lambda u,v,d:(u,v,7.3-d),-22.95,-2.,-232.55,-229.35,0,sc=(8,10)); rect('white',WY(-232.55,1),-22.95,-2.,0,7.3,0,sc=(8,10)); EF=WY(-229.35,-1); wallr('white',EF,-22.95,-2.,0,7.3,[(-5.3,-2.7,-1.,6.5)],sc=(8,10)); rect('white',WX(-2.,-1),-232.55,-229.35,0,7.3,0,sc=(8,10)); opening(EF,-5.3,-2.7,6.5); way(EF,-4.,2.6,6.5,'engine')
for x in(-19.,-8.5): put('lampo',x,-232.55,-.6,0.)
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
skylight(-9.,9.,-228.,-207.,HC+.1,3.4,2.1,7)
def dome(x,y,rx,ry,z):
    """glazed housing over a staircase dome"""
    E=lambda k,h,n=36:[(x+k*rx*math.cos(a),y+k*ry*math.sin(a),h) for a in np.linspace(0,2*np.pi,n+1)]; pr=[(1.06,z),(1.06,z+1.6),(1.12,z+1.75),(1.12,z+1.95),(1.0,z+2.)]; G=np.array([E(*p) for p in pr]).transpose(1,0,2); grid('paint',G,[[(0,0)]*5]*37); G=np.array([E(math.cos(t),z+2+3.4*math.sin(t)) for t in np.linspace(0,1.45,7)]).transpose(1,0,2); grid('lampg',G,[[(0,0)]*7]*37)
    for i in range(0,36,2): tube('paint',G[i]+np.array((0,0,.03)),.07,4,cap=False)
    for j in(2,4): tube('paint',G[:,j]+np.array((0,0,.03)),.06,4,cap=False)
dome(0.,-8.2,8.8,8.2,HE+.1); dome(.7,-243.8,8.6,7.6,HC+.1)
# house on the raised roof over the smoking room: deck games, second class cloak room, deck store, fan room
shut([(10.9,-307.9),(10.9,-262.7),(-9.1,-262.7),(-9.1,-307.9)],RH+9.,[(0,4.,'door'),(0,12.,'louv'),(0,22.6,'port'),(0,30.,'louv'),(0,39.,'steel'),(2,45.2-4.,'door'),(2,45.2-12.,'louv'),(2,22.6,'port'),(2,15.,'louv'),(2,6.,'steel'),(3,5.,'port'),(3,14.5,'door')],z0=RH)
shut([(7.4,-262.7),(7.4,-259.8),(-7.4,-259.8),(-7.4,-262.7)],RH+6.,[(1,4.,'louv'),(1,10.8,'louv')],skip=(3,),rl=False)
# second class entrance, its lift gear on the roof (side view)
F=openwall('white',(10.2,-359.7),(10.2,-332.2),HE,[(359.7-350.8,2.5,6.3,'stair2f')]); on('arch',F,359.7-346.,359.7-338.6); on('lampo',F,359.7-342.3)
F=openwall('white',(-10.1,-332.2),(-10.1,-359.7),HE,[(350.9-332.2,2.5,6.3,'stair2f')]); on('arch',F,346.-332.2,338.6-332.2); on('lampo',F,342.3-332.2)
openwall('white',(10.2,-332.2),(-10.1,-332.2),HE); F=openwall('white',(-10.1,-359.7),(10.2,-359.7),HE); on('port',F,5.,15.3); roofs([(-10.1,10.2,-359.7,-332.2)],HE+.1); cornice([(10.2,-332.2),(-10.1,-332.2),(-10.1,-359.7),(10.2,-359.7)],HE)
rail([(9.9,-332.5),(-9.8,-332.5),(-9.8,-359.4),(9.9,-359.4),(9.9,-332.5)],HE+.18,3.2,(1.6,),gap=6.); shut([(5.5,-353.),(5.5,-340.5),(-5.5,-340.5),(-5.5,-353.)],16.3,[(0,4.,'louv'),(2,4.,'louv')],z0=HE+.1,rl=False)
for s in(1,-1): porch(10.2 if s>0 else -10.1,s,-353.4,-348.2,z=8.4,d=4.2,sign=1)
# ---- compass platform between the second and third funnels: brass work, 12 ft above the Boat Deck (The Shipbuilder p. 121)
CY=-111.; ZC=12.2; RB=5.6; edge(Rk(-6.5,7.2,-140.4,-117.),RH,RB,True); area('plank',[Rk(-6.5,7.2,-140.4,-117.)],RB); steps(7.2,-130.,-1,0,n=2,H=RB-RH,z0=RH,g=.7)   # second, lower raised piece over the lounge; the ladder to the compass stands on it
box('teakw',-3.3,3.3,CY-3.3,CY+3.3,ZC-.3,ZC); [tube('brass',[(sx*7.4,CY+sy*7.2,RH),(sx*2.9,CY+sy*2.9,ZC-.3)],.15,8) for sx in(-1,1) for sy in(-1,1)]; [lathe('brass',[(0,0),(.42,0),(.42,.08),(.2,.2)],(sx*7.4,CY+sy*7.2,RH),12) for sx in(-1,1) for sy in(-1,1)]
for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
    f=lambda s,t:(s[0]*(7.4-4.5*t),CY+s[1]*(7.2-4.3*t),RH+(ZC-.3-RH)*t); [wire(f(a,p),f(b,q),.05,1,m='brass') for p,q in((.06,.94),(.94,.06))]; wire(f(a,.5),f(b,.5),.06,1,m='brass')
steps(0.,CY-3.3,0,1,w=2.8,n=9,H=ZC-RB,z0=RB,g=.58); railgap([(-3.1,CY-3.1),(3.1,CY-3.1),(3.1,CY+3.1),(-3.1,CY+3.1),(-3.1,CY-3.1)],ZC,[(0.,CY-3.1)],h=3.4,bars=(1.1,2.2),m='brass',gap=3.2)
lathe('teak',[(0,0),(.9,0),(.9,.2),(.55,.5),(.5,3.1),(.75,3.3),(0,3.4)],(0,CY,ZC),12); ball('brass',(0,CY,ZC+3.4),(.7,.7,.65)); [ball('iron',(s*1.15,CY,ZC+2.7),.32) for s in(-1,1)]
# ================= funnels: ellipse 24.5 x 19 ft, tops 80 ft above the Boat Deck, raked with the masts (side view)
RK=.185
def funnel(y,z0,real=True):
    T=80.; ey,ex=12.25,9.5; n=36; c=lambda z:y-RK*(z-5)
    def E(z,k=0.,tilt=0.): return [((ex+k)*math.cos(a),c(z)+(ey+k)*math.sin(a),z+tilt*(ey+k)*math.sin(a)*.17) for a in np.linspace(0,2*np.pi,n+1)]
    zs=[(z0,0.),(z0+13,.2),(z0+26,.4),(z0+38,.7),(T-19.,1.)]; grid('buff',np.array([E(z,0,t) for z,t in zs]).transpose(1,0,2),[[(j/n*6,z/16) for z,t in zs] for j in range(n+1)]); zs=[T-19.,T-9.5,T]; grid('fblack',np.array([E(z,.02,1.) for z in zs]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); grid('fblack',np.array([E(T,0,1.),E(T,-.8,1.),E(T-9,-.8,1.)]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); G=E(T-9,-.8,1.)[:-1]; add('fblack',G,[tuple(range(n))],[[(0,0)]*n])
    for z,k,t in((z0+.3,.35,0.),(T-19.2,.14,1.),(T-.2,.16,1.),(z0+32,.10,.5)): tube('buff' if z<T-20 else 'fblack',E(z,k*.5,t),k,6,cap=False)
    f=lambda a,z,k,o=0.:((ex+k)*math.cos(a+o),c(z)+(ey+k)*math.sin(a+o),z)
    for a,h,r in((90,T-6,.42),(82,T-14,.22),(270,T-10,.36),(62,T-24,.24),(118,T-24,.24)): q=math.radians(a); tube('buff',[f(q,z,r+.22) for z in np.linspace(z0,h,6)],r,8); [box('buff',f(q,z,0)[0]-.3,f(q,z,0)[0]+.3,f(q,z,0)[1]-.3,f(q,z,0)[1]+.3,z-.08,z+.08) for z in np.arange(z0+6,h,9)]   # steam pipes before and behind, drains at the sides
    for s in(-1,1):
        for a in(28,46):  # hairpin loops seen low on the plating
            q=math.radians(a if s>0 else 180-a); tube('buff',[f(q,z0,.25,-.03),f(q,z0+14,.25,-.03),f(q,z0+14.8,.25,0),f(q,z0+14,.25,.03),f(q,z0,.25,.03)],.12,6)
        for dy in(44,28,12,-12,-28,-44):   # guys from the lower edge of the black to the deck edge
            Y=y+dy
            if Y>90: continue
            a=math.atan2(dy*.5,30.); h=T-19.5; p=np.array((s*(ex+.1)*math.cos(a),c(h)+(ey+.1)*math.sin(a),h+ey*math.sin(a)*.17)); q=np.array((s*35.6,Y,.35)); wire(p,q,.055,3,.5,seg=5); d=(p-q)/np.linalg.norm(p-q); tube('iron',[q,q+d*2.6],.11,6); tube('iron',[q+d*.8,q+d*1.9],.16,6); box('iron',q[0]-.2,q[0]+.2,Y-.25,Y+.25,0,.4)
    if real:  # whistle on a platform forward
        F=c(52)+ey+.9; box('buff',-2.2,2.2,F-.4,F+1.9,51.8,52); [lathe('brass',[(0,0),(.36,0),(.36,.5),(.3,.6),(.42,.8),(.42,2.4),(.2,2.8),(0,2.85)],(x,F+1.,53),10) for x in(-1.2,0,1.2)]; tube('brass',[(-1.2,F+1,53.05),(1.2,F+1,53.05)],.16,6); wire((0,F+1,53),(0,F+1.4,z0+2),.10,1,m='buff')
for y,z0 in((66.8,HO+3.5),(-50.9,HE+.1),(-171.5,HC+.1),(-287.,RH+9.1)): funnel(y,z0,y>-200)
# ================= lifeboats and davits, each shape drawn once
def lifeboat(X,Y,L=30.,B=9.1,H=4.0,zk=1.25,cover=True,N=30,K=10,fine=True):
    h2=L/2; S=np.sin(np.linspace(-1,1,N+1)*np.pi/2); wid=lambda s:max(0,1-abs(s)**2.7)**.86
    def P(s,k,o=0.):   # s along (-1..1), k keel->gunwale
        p=.40+.62*abs(s)**2.2; x=B/2*wid(s)*k**p; z=zk+.55*abs(s)**7+(H+1.15*abs(s)**2.4-.55*abs(s)**7)*k; return x+o,s*h2*(.925+.075*k),z
    ks=(np.arange(K+1)/K)**1.05
    for sd in(1,-1):
        rows=[]
        for i in range(K): rows+=[[P(s,ks[i],.055 if i else .03) for s in S],[P(s,ks[i+1],.0) for s in S]]
        G=np.array(rows).transpose(1,0,2); G[:,:,0]=X+sd*G[:,:,0]; G[:,:,1]+=Y; grid('boat',G,[[(0,0)]*G.shape[1]]*len(S))
        gw=np.array([P(s,1.,.06) for s in S]); gw[:,0]=X+sd*gw[:,0]; gw[:,1]+=Y; tube('teakw',gw+np.array((0,0,-.10)),.13,6 if fine else 4,cap=False)
        if not fine: continue
        U_=np.linspace(-.86,.86,15); pts=[]   # grab line in loops
        for a,b in zip(U_,U_[1:]):
            for t in np.arange(7)/7: s=a+(b-a)*t; q=P(s,.90-.20*4*t*(1-t),.12); pts.append((X+sd*q[0],Y+q[1],q[2]))
        tube('rope',pts,.045,4,cap=False); s0,s1=.70,.93; g=[]   # name on the bow
        for i in range(5): s=s0+(s1-s0)*i/4; g.append([(X+sd*(P(s,k,.10)[0]),Y+P(s,k)[1],P(s,k)[2]) for k in(.60,.78,.95)])
        u0,u1=(0,.5) if sd>0 else (.5,1.); f=(lambda i:u1-(u1-u0)*i/4) if sd<0 else (lambda i:u0+(u1-u0)*i/4); grid('name',g,[[(f(i),v) for v in(0,.5,1.)] for i in range(5)])
    keel=[(X,Y+h2*q,zk+z) for q,z in((-1.,H+1.35),(-.985,H*.6),(-.945,.62),(-.86,.12),(-.6,-.08),(0,-.1),(.6,-.08),(.86,.12),(.945,.62),(.985,H*.6),(1.,H+1.35))]; tube('boat',keel,.17,6 if fine else 4)
    if cover:
        rows=[]
        for s in S*.985: b,_,z=P(s,1.,.10); r=.95*(1-abs(s)**3)+.12; rows.append([(X+b*t,Y+s*h2,z-.18*(abs(t)>.99)+.05+r*(1-abs(t)**1.6)) for t in((-1.,-.99,-.66,-.33,0,.33,.66,.99,1.) if fine else (-1.,-.99,0,.99,1.))])
        grid('canvas',rows,[[(0,0)]*len(rows[0])]*len(rows))
    else:
        inn_=[[(X+P(s,1.)[0]*t*.93,Y+P(s,1.)[1]*.985,P(s,1.)[2]-.12-(1.9*(1-abs(s)**4)*(1-abs(t)**3))) for t in(-1.,-.8,-.4,0,.4,.8,1.)] for s in S]; grid('boat',inn_,[[(0,0)]*7]*len(S)); [box('teakw',X-2.9*(1-(i-1.5)**2*.09),X+2.9*(1-(i-1.5)**2*.09),Y-7+i*4.6,Y-6.1+i*4.6,zk+H-.65,zk+H-.5) for i in range(4)]
def chocks(X,Y):
    for y in(-7.5,7.5):
        for s in(-1,1):
            P=[(X+s*q,z) for q,z in((.3,0),(3.6,0),(3.9,.4),(3.2,2.25),(2.2,1.6),(.9,1.22),(.3,1.12))]
            for e,f in((-.18,s<0),(.18,s>0)): KEEP.add(CID[0]); add('paint',[(p[0],Y+y+e,p[1]) for p in P],[tuple(range(7))[::-1 if f else 1]],[[(0,0)]*7])
            [quad('paint',[(P[i][0],Y+y-.18,P[i][1]),(P[(i+1)%7][0],Y+y-.18,P[(i+1)%7][1]),(P[(i+1)%7][0],Y+y+.18,P[(i+1)%7][1]),(P[i][0],Y+y+.18,P[i][1])],[(0,0)]*4) for i in range(7)]
def davit(yb,bx,bz,out=0.,fine=True):
    """Welin quadrant davit, drawn for the starboard side round its inboard foot. yb: place of the boat's ring along the ship, bx,bz: across and up; out: how far it is cranked outboard"""
    f=lambda a,z,y=0.:(a,y,z); W=.30
    for y in(-.62,.62):
        box('paint',0,8.2,y-.12,y+.12,.0,.38); box('paint',0,8.,y-.13,y+.13,3.3,3.62)
        for a in(.25,7.7): box('paint',a-.16,a+.16,y-.10,y+.10,.38,3.5)
    if fine: tube('steelg',[f(.3,2.75),f(7.7,2.75)],.17,8); tube('brass',[f(2.2+out*.5,2.75),f(3.3+out*.5,2.75)],.33,8)
    c=np.array((2.75+out*.55,3.3)); th=-out*.105; rot=lambda p:(c[0]+(p[0]*math.cos(th)-p[1]*math.sin(th)),c[1]+(p[0]*math.sin(th)+p[1]*math.cos(th)))
    def plate(L,R_,m='paint',w=W):
        L=[rot(p) for p in L]; R_=[rot(p) for p in R_]; rows=[[f(*l,-w/2),f(*r,-w/2),f(*r,w/2),f(*l,w/2),f(*l,-w/2)] for l,r in zip(L,R_)]; grid(m,rows,[[(0,0)]*5]*len(rows)); [add(m,rows[k][:4],[(0,1,2,3)],[[(0,0)]*4]) for k in(0,-1)]
    mid=crom([(0,0),(.12,3.4),(.62,7.2),(1.45,9.4),(2.35,10.15)],5 if fine else 2); T=np.gradient(mid,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]; w=np.linspace(.62,.30,len(mid))[:,None]; plate(mid+N*w,mid-N*w)
    A=np.radians(np.linspace(198,300,10 if fine else 4)); plate(np.c_[np.cos(A),np.sin(A)]*3.0,np.c_[np.cos(A),np.sin(A)]*2.55)
    if fine:
        for sg in(1,-1): plate(mid+N*(w*sg+.05),mid+N*(w*sg-.05),w=.52)
        plate(np.c_[np.cos(A),np.sin(A)]*3.04,np.c_[np.cos(A),np.sin(A)]*2.94,w=.6)
        for a in(198,249,300): d=np.array((math.cos(math.radians(a)),math.sin(math.radians(a)))); n=np.array((-d[1],d[0]))*.22; plate([d*.1+n,d*2.7+n],[d*.1-n,d*2.7-n])
    hd=np.array(f(*rot((2.45,10.0)))); ring_=np.array((bx,yb,bz)); hd2=hd+np.array((0,0,-.35)); d=ring_-hd2; d/=np.linalg.norm(d); b1=hd2+d*.75; b2=ring_-d*.7   # falls: blocks and rope
    for b in(b1,b2): box('teakw',b[0]-.17,b[0]+.17,b[1]-.27,b[1]+.27,b[2]-.42,b[2]+.42)
    for k in range(4) if fine else (0,3): o=np.array(((-.1,-.18),(.1,-.06),(-.1,.06),(.1,.18))[k]); wire(b1+np.array((*o,-.3)),b2+np.array((*o,.3)),.05,1,m='rope',seg=4 if fine else 3)
    if fine:
        wire(hd2,b1,.06,1,m='iron'); wire(b2,ring_,.06,1,m='iron'); lathe('steelg',[(0,0),(.55,0),(.62,.12),(.5,.2),(.5,.42),(.62,.5),(.55,.62),(0,.62)],f(-.55,3.15,-.5),14); bol=np.array(f(-.7,1.0,.4)); wire(b1,np.array(f(.1,8.2,.5)),.05,1,m='rope'); wire(np.array(f(.1,8.2,.5)),np.array(f(-.4,3.6,-.2)),.05,2,.15,m='rope')
        box('iron',bol[0]-.12,bol[0]+.12,bol[1]-.12,bol[1]+.12,0,1.5); tube('iron',[bol+np.array((0,-.42,0)),bol+np.array((0,.42,0))],.10,6)
        for r in(.36,.26): tube('rope',[(-1.2+r*math.cos(a),-.9+r*math.sin(a),.10+(.36-r)*.8) for a in np.linspace(0,6.283,13)],.07,5,cap=False)
    return hd
BC=41.2; FY=[44.1,8.2,-28.4]; AY=[-232.2,-268.,-303.6,-338.6]; CYB=78.8
HD_={}
for far in(False,True):
    for k,q in(('dava',1),('davb',-1)): SHOW(k,far); h=davit(-q*.8,BC-36.6,1.25+4+1.0,fine=not far); HD_[k]=h+np.array((36.6-BC,q*13.7,0))
    SHOW('boat',far); lifeboat(0,0,**({} if not far else dict(N=12,K=4,fine=False))); a,b=HD_['dava'],HD_['davb']; wire(a,b,.045,8 if not far else 4,1.2)
    if not far: chocks(0,0); [wire(a+(b-a)*t+np.array((0,0,-1.2*4*t*(1-t))),a+(b-a)*t+np.array((0,0,-6.2)),.04,1,m='rope') for t in(.3,.7)]
    for k,q in(('davc',1),('davd',-1)): SHOW(k,far); h=davit(-q*.8,10.3,2.+3.2+.9,out=4.2,fine=not far); HD_[k]=h+np.array((40.6-50.9,q*11.6,0))
    SHOW('cutter',far); lifeboat(0,0,25.2,7.2,3.2,zk=2.,cover=False,**({} if not far else dict(N=12,K=4,fine=False))); wire(HD_['davc'],HD_['davd'],.045,8 if not far else 4,1.)
MAIN()
for s in(1,-1):
    r=0. if s>0 else 180.
    for Y in FY+AY: put('boat',BC*s,Y,0,r); put('dava' if s>0 else 'davb',36.6*s,Y+13.7,0,r); put('davb' if s>0 else 'dava',36.6*s,Y-13.7,0,r)
    put('cutter',50.9*s,CYB,0,r); put('davc' if s>0 else 'davd',40.6*s,CYB+11.6,0,r); put('davd' if s>0 else 'davc',40.6*s,CYB-11.6,0,r)
solid('boat',[(-4.5,4.5,-14.6,14.6,0,6.4)]); [solid(k,[(-.5,8.2,-.9,.9,0,3.7),(1.8,4.6,-.4,.4,3.7,13.)]) for k in('dava','davb','davc','davd')]
def collapsible(X,Y,z=0.,n=22):   # Engelhardt: shallow decked raft with folded canvas sides
    S=np.sin(np.linspace(-1,1,n+1)*np.pi/2); b=lambda s:4.*max(0,1-abs(s)**3.4)**.8; rows=[]
    for s in S: w=b(s)+.02; y=Y+s*13.7; rows.append([(X-w*.55,y,z+.35),(X-w,y,z+1.1),(X-w,y,z+1.9),(X-w*.94,y,z+2.2),(X-w*.8,y,z+2.25),(X-w*.78,y,z+1.95),(X+w*.78,y,z+1.95),(X+w*.8,y,z+2.25),(X+w*.94,y,z+2.2),(X+w,y,z+1.9),(X+w,y,z+1.1),(X+w*.55,y,z+.35)])
    grid('boat',rows,[[(0,0)]*12]*len(rows)); [tube('teakw',[(r[k][0],r[k][1],r[k][2]) for r in rows],.10,5,cap=False) for k in(2,9)]; [box('teakw',X-3.2,X+3.2,Y+q-.35,Y+q+.35,z,z+.5) for q in(-7,7)]; [box('teakw',X-2.9,X+2.9,Y+q-.4,Y+q+.4,z+2.2,z+2.32) for q in(-8,-3,3,8)]
SHOW('coll'); collapsible(0,0); SHOW('coll',1); collapsible(0,0,n=10); MAIN(); solid('coll',[(-4.,4.,-13.4,13.4,0,2.4)])
for s in(1,-1): put('coll',36.2*s,CYB); put('coll',17.*s,66.5,HO+.1)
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
EDGE=dict(h=3.6,bars=(.95,1.55,2.15,2.75),cap=1,gap=4.6)   # open rail with a round teak hand rail
for s in(1,-1):
    X=46.1*s; w=lambda a,b:[(X,a),(X,b)] if s>0 else [(X,b),(X,a)]   # outside on the right
    bulwark(w(-216.4,-44.2)); bulwark(w(91.6,108.6)); [rail(w(a,b),0,**EDGE) for a,b in((-359.7,-354.4),(24.,28.3),(60.,66.))]
    for a,b in((-354.4,-216.4),(-44.2,24.),(28.3,60.),(66.,91.6)): rail(w(a,b),0,1.6,(.8,),gap=8)
    box('paint',X-.18,X+.18,-360,113.4,0,.22); rail([(32*s,-359.8),(46.1*s,-359.8)],0,**EDGE); rail([(31.8*s,-375.4),(31.8*s,-359.8)],0,**EDGE)
    # barriers between the promenades: officers and first class, first class and engineers, engineers and second class
    for y,x0,x1 in((34.,22.8,30.4),(34.,33.4,36.4),(-196.5,11.2 if s>0 else 10.2,30.4),(-196.5,33.4,45.9),(-227.3,23.3 if s>0 else 22.9,30.4),(-227.3,33.4,36.4)): rail([(x0*s,y),(x1*s,y)],0,3.5,(1.2,2.3))
    for y in(34.,-196.5,-227.3): rail([(30.4*s,y),(30.4*s,y-2.8)],0,3.4,(.4,1.2,2.3),gap=2.8)   # the gate stands open
CRW=[(-30.,-1),(30.5,1)]; railgap([(-31.8,-375.4),(31.8,-375.4)],0,[(x,-375.4,1.0) for x,s in CRW],h=3.6,bars=(.95,1.55,2.15,2.75),cap=1,gap=4.6); [steps(x,-375.7,0,1,w=1.8,n=12,H=9.5,z0=-9.5,g=.2,m='iron') for x,s in CRW]   # two steep crew ladders to the after end of A Deck
rail([(WELP[0]-.15,WELP[2]-.15),(WELP[0]-.15,WELP[3]+.15),(WELP[1]+.15,WELP[3]+.15),(WELP[1]+.15,WELP[2]-.15)],0,3.5,(1.25,2.4),cap=1,gap=3.6); rail([(WELS[0]-.15,WELS[2]-.15),(WELS[0]-.15,WELS[3]+.15),(WELS[1]+.15,WELS[3]+.15),(WELS[1]+.15,WELS[2]-.15)],0,3.5,(1.25,2.4),cap=1,gap=3.6)   # round the openings of the companionways: one comes up at the after side
for x0,x1,y0,y1 in(WELP,WELS):
    for p,q in(((x0,y0),(x1,y0)),((x1,y0),(x1,y1)),((x1,y1),(x0,y1)),((x0,y1),(x0,y0))): F,L=LN(q,p); slab('paint',F,-.12,L+.12,-.33,.16,-.12,.0)   # coaming
for c,w,x in((( -33.,98.525,0.),2.8,0),((33.6,98.225,0.),2.6,1)): PORTALS.append(dict(c=list(c),u=[0,-1],n=[0,0,1],w=w,h=6.85 if not x else 6.45,to='prom',k='well'))
# ================= things on the deck
import importlib; sys.path.insert(0,'rooms'); M_=dict(M); PR=importlib.import_module('_prom'); [M.__setitem__(k,v) for k,v in M_.items()]   # the steamer chairs of A Deck; this file's own colours stay
MAIN(); SHOW('chair'); PR.chair(); SHOW('chair',1); PR.chair(True); SHOW('chairf'); PR.chairf(); SHOW('chairf',1); PR.chairf(True); MAIN(); solid('chair',PR.SOL['chair']); solid('chairf',PR.SOL['chairf'])
SHOW('bench')
def bench(L=7.5):
    """teak slats on cast supports with scrolled arms, front to +y"""
    F=lambda u,d,v:(u,d,v); prof=[(-.10,1.42),(.18,1.36),(.46,1.36),(.74,1.38),(1.02,1.42),(1.3,1.42)]; back=[(-.24,1.75),(-.32,2.05),(-.42,2.35),(-.54,2.65),(-.66,2.95)]
    [box('teakw',-L/2,L/2,d-w,d+w,v-t,v+t) for P_,w,t in((prof,.12,.04),(back,.04,.12)) for d,v in P_]
    for u in(-L/2+.3,0,L/2-.3): tube('iron',[F(u,d,v) for d,v in crom([(-.85,0),(-.55,.35),(-.25,.9),(-.18,1.35),(-.42,2.2),(-.78,3.1)],3)],.06,5); tube('iron',[F(u,d,v) for d,v in crom([(1.45,0),(1.2,.3),(1.35,.8),(1.2,1.3),(.5,1.28),(-.15,1.3)],3)],.06,5); tube('iron',[F(u,d,v) for d,v in crom([(-.2,.7),(.3,.45),(.8,.6),(1.2,.35)],3)],.045,5)
    for u in(-L/2+.3,L/2-.3): tube('iron',[F(u,d,v) for d,v in crom([(-.45,2.25),(.2,2.4),(1.,2.3),(1.35,2.05),(1.2,1.8),(1.0,1.95)],4)],.06,5); tube('iron',[F(u,.45+.28*math.cos(t),1.85+.28*math.sin(t)) for t in np.linspace(0,6.283,13)],.045,5,cap=False)
bench(); SHOW('bench',1); [box('teakw',-3.75,3.75,d-w,d+w,v-t,v+t) for d,v,w,t in((.6,1.38,.72,.05),(-.45,2.35,.10,.62))]; [box('iron',u-.05,u+.05,-.6,1.4,0,1.32) for u in(-3.45,0,3.45)]; MAIN(); solid('bench',[(-3.8,3.8,-.9,1.5,0,3.1)])
def seat(x,y,out,z=0.): put('bench',x,y,z,{(0,1):0.,(1,0):-90.,(-1,0):90.,(0,-1):180.}[out])
for s in(1,-1):
    for y in(-107.7,-156.): seat(29.6*s,y,(s,0))
    seat(33.*s,-121.2,(s,0)); seat(33.*s,-142.8,(s,0)); seat(29.9*s,-290.,(s,0)); seat(24.4*s,-212.8,(s,0))
seat(29.4,-55.9,(1,0)); seat(-29.4,-70.,(-1,0)); seat(-7.,-330.2,(0,-1)); seat(8.,-330.2,(0,-1)); seat(12.,-343.,(1,0)); seat(-11.9,-342.,(-1,0))   # one seat against the after face of the raised roof (Barker)
for y in(-280.,-292.): seat(12.,y,(1,0),RH); seat(-10.2,y,(-1,0),RH)
[put('chairf',-26.6+2.02*i,-329.3-.62*j,0,-90.) for i in range(5) for j in range(3)]   # folded chairs in five stacks beside the steps (Barker, 11 April 1912)
for s in(1,-1):
    for y0,n in((-79.,3),(-112.,2),(-178.,4),(-198.5,2)):
        for k in range(n): put('chair',(33. if y0>-170 else 28.)*s+(2. if y0==-112. else 0)*s,y0-3.2*k,0,(0. if s>0 else 180.)+float(rs.normal(0,3)))
for s in(1,-1): x0,x1=sorted((22.95*s,24.7*s)); box('teakw',x0,x1,35.,42.2,.12,1.55); box('teak',x0-.05,x1+.05,34.95,42.25,1.55,1.66)   # seat lockers by the first class gate
SHOW('winch')
def winch():
    """electric boat winch: motor, gear case, two warping ends"""
    box('iron',-1.5,1.5,-1.9,1.9,0,.35); K=[(.9*math.cos(a),.9*math.sin(a)) for a in np.linspace(0,2*np.pi,15)]; g=lambda x0,x1,r,z,m,y=0.:(grid(m,[[(x,y+p*r/.9,z+q*r/.9) for x in(x0,x1)] for p,q in K],[[(0,0)]*2]*15),[add(m,[(x,y+p*r/.9,z+q*r/.9) for p,q in K[:-1]],[tuple(range(14))],[[(0,0)]*14]) for x in(x0,x1)])
    g(-1.0,.9,.85,1.35,'steelg',.75); box('steelg',-.45,.45,-1.6,.2,.35,2.2); g(-1.35,1.35,.16,1.5,'steelg',-.75)
    for s in(-1,1): grid('iron',[[(s*(.6+x),-.75+r*p/.9,1.5+r*q/.9) for x,r in((0,.62),(.12,.42),(.55,.36),(.9,.52),(.95,.55),(.95,0.))] for p,q in K],[[(0,0)]*6]*15)
winch(); MAIN(); solid('winch',[(-1.7,1.7,-1.9,1.9,0,2.3)]); [put('winch',x,y,0,d) for x,y,d in((26.,9.7,0),(-26.,9.7,180),(14.5,-237.,90),(-14.5,-237.,-90))]
SHOW('sound')
def sounder():
    """motor-driven sounding machine of Lord Kelvin's pattern under its case"""
    lathe('iron',[(0,0),(.7,0),(.7,.12),(.3,.3),(.22,1.9),(.5,2.2),(0,2.2)],(0,0,0),12); box('teak',-.75,.75,-.55,.55,2.2,3.5); box('teakw',-.82,.82,-.62,.62,3.5,3.62); tube('brass',[(-.5,.56,2.9),(.5,.56,2.9)],.10,8)
sounder(); MAIN(); solid('sound',[(-.8,.8,-.7,.7,0,3.7)]); [put('sound',s*43.,71.6,0,-90*s) for s in(1,-1)]; [tube('teakw',[(s*45.,64.,3.9),(s*45.,86.,3.9)],[.16,.11],8) for s in(1,-1)]   # with the spar along the rail
SHOW('fan')
def fan():   # Sirocco fan with its motor (Shipbuilder Fig. 120), +x away from the house
    F=lambda u,v,d:(d,u,2.6+v); C=[(1.9*math.cos(a),1.9*math.sin(a)) for a in np.linspace(0,2*np.pi,25)]; C=[(p*(1+.16*max(0,math.sin(a/2))),q*(1+.16*max(0,math.sin(a/2)))) for (p,q),a in zip(C,np.linspace(0,2*np.pi,25))]; [poly('paint',F,C[:-1],d) for d in(0,1.7)]; grid('paint',[[F(*p,d) for d in(0,1.7)] for p in C],[[(0,0)]*2]*25); tube('paint',[F(p*.55,q*.55,1.75) for p,q in C],.12,6,cap=False); poly('grate',F,[(p*.52,q*.52) for p,q in C[:-1]],1.73); box('paint',0,1.7,-2.2,2.2,0,.8)
    lathe('steelg',[(0,0),(.95,0),(1.05,.2),(1.05,1.6),(.95,1.8),(0,1.8)],(3.2,0,.9),16); box('paint',2.,4.4,-1.3,1.3,0,.9)
fan(); MAIN(); solid('fan',[(0,4.4,-2.3,2.3,0,4.9)]); [put('fan',x,y,z,d) for x,y,z,d in((-11.2,-90.,RH,180),(17.,-92.,RH,0),(12.,-152.5,RH,0),(-11.,-152.5,RH,180),(11.7,-272.,RH,0),(-9.9,-297.,RH,180),(-10.6,-37.,0,180),(-10.6,-248.5,0,180),(12.,-249.,0,0),(11.9,-191.5,0,0))]
def cowl(h=6.,r=.8,m='paint'):
    """round cowl ventilator, its mouth to +x"""
    c=[(0,0),(0,h*.55),(0,h*.85),(.25*r,h*1.02),(.9*r,h*1.12),(1.7*r,h*1.13)]; rr=[r*.62,r*.62,r*.66,r*.85,r*1.08,r*1.3]; tube(m,[(d,0,v) for d,v in c],rr,14,cap=False); T=np.linspace(0,6.283,15); PR.toward(m,[[(x*r,q*r*math.cos(t),h*1.13+q*r*.965*math.sin(t)) for x,q in((1.70,1.27),(1.35,1.04),(.8,.84),(.35,.74))] for t in T],[[(0,0)]*4]*15,(1,0,0)); PR.toward('gloom',[[(.36*r,q*r*math.cos(t),h*1.13+q*r*.965*math.sin(t)) for q in(.75,0.)] for t in T],[[(0,0)]*2]*15,(1,0,0)); tube(m,[(1.70*r,1.29*r*math.cos(t),h*1.13+1.24*r*math.sin(t)) for t in np.linspace(0,6.283,17)],.05,5,cap=False); tube(m,[(.62*r*1.05*math.cos(t),.62*r*1.05*math.sin(t),h*.5) for t in np.linspace(0,6.283,13)],.06,5,cap=False)
SHOW('cowl'); cowl(5.5,.85); MAIN(); solid('cowl',[(-.6,.6,-.6,.6,0,5.)]); [put('cowl',x,y,z,90.) for x,y,z in((14,-70,HE+.1),(24,-70,HE+.1),(-8,-150.5,HC+.1),(8,-150.5,HC+.1),(-8,-190.5,HC+.1),(8.5,-190.5,HC+.1),(-15.5,33,HO+.1),(15.5,33,HO+.1),(-16.,94.,HO+.1),(16.,94.,HO+.1),(-6.5,-265.5,RH+9.1),(8.,-265.5,RH+9.1),(-6.5,-305.,RH+9.1),(8.,-305.,RH+9.1))]
exec(open('rooms/_bridge_new.py').read())
exec(open('rooms/_ends.py').read())
quad('sea',[(-2500,-2500,-60),(2500,-2500,-60),(2500,2500,-60),(-2500,2500,-60)],[(0,0)]*4)
s_=np.array((-.62,.35,.70)); lamp(*(s_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*33,y,z) for s in(1,-1) for y in range(-355,104,17) for z in(5.4,1.)]+[(s*x,y,8.) for s in(1,-1) for x in(20,14) for y in(-90,-105,-130,-150,-275,-300,-320)]+[(x,y,z) for x in(-60,60) for y in range(-520,300,45) for z in(-20,4)]+[(x,y,40) for x in(-32,0,32) for y in range(-540,300,30)]+[(x,y,5.4) for x in(-40,-30,-18,18,30,40) for y in(111.5,115)]+[(x,-368,5) for x in(-25,0,25)]+[(s*14,y,14.) for s in(1,-1) for y in(10,30,-15,-60,-170,-215,-240,-345)]+[(0,y,92.) for y in(56,-62,-182,-298)]+[(s*38.5,104,5) for s in(1,-1)]
eyes+=[(x,y,5.4) for x in(-9,0,9) for y in(N0-6,N0-13,WF-2.5,WF-9)]+[(x,WF+3,3) for x in(-6,6)]+[(s*16,102,5) for s in(1,-1)]+[(s*44.4,112.,5.2) for s in(1,-1)]+[(-14.,-231.,5.),(-5.,-231.,5.),(0,-100.,9.),(0,-100.,16.),(12.,-130.,9.),(-12.,-130.,9.)]
eyes+=[(x,y,A_+5.4) for x in(-40,-20,0,20,40) for y in(119.,)]+[(x,129.,B_z+5.4) for x in(-40,-20,0,20,40)]+[(x,y,C_+5.) for x in(-34,-13,13,34) for y in(137,165,179)]+[(x,y,C_+5.) for x in(-11.2,11.2) for y in(188.8,190.)]+[(x,189.,C_+5.) for x in(-34,0,34)]+[(x,y,B_z+5.4) for x in(-24,-10,10,24) for y in(192,210)]+[(x,y,B_z+5.4) for x in(-10,10) for y in(236,250,265,280)]+[(0,298,B_z+7.)]
eyes+=[(s*x,y,A_+5.4) for s in(1,-1) for x,y in((40,-370),(20,-380),(15,-392),(6,-410))]+[(s*x,y,B_z+5.) for s in(1,-1) for x,y in((39,-385),(39,-405),(28,-405),(12.5,-399),(12.5,-420),(0,-398.5),(20,-410))]+[(s*x,y,C_+5.) for s in(1,-1) for x,y in((35,-420),(20,-433),(20,-450),(35,-465),(22,-476),(35,-482),(18,-484))]+[(s*x,y,B_z+5.4) for s in(1,-1) for x,y in((18,-476),(30,-500),(12,-508),(24,-522),(20,-539.4),(8,-549),(20,-560),(4,-572))]+[(s*x,-539.4,B_z+14.5) for s in(1,-1) for x in(4,20,34)]
for n_,b in SOLQ:
    if INST.get(n_): _solid(n_,b)
VIEWS=dict(gymdoor=((36,-42,5.4),(28,-31,4.5),70),br1=((0,N0-14.,5.6),(0,N0,4.6),84),br2=((9,WF+2,5.6),(-12,N0-2,3.6),80),wh1=((0,WA+3.2,5.6),(0,WF,4.8),86),wh2=((8.4,WF-2.6,5.8),(-6,WA,4.4),88),wh3=((-8.4,WF-3,5.8),(8,WA+4,4.),88),brf=((30,N0+22,2),(0,N0-6,5),62),fwd=((-20,150,-22),(18,192,-18),74),wing=((30,113,5.4),(46,112.5,4.6),76),wing2=((25,101,5.4),(16,108,4.5),84),aft=((24,-452,-21.8),(-8,-414,-13),84),poop=((12,-500,-13),(-6,-540,-11),80),nest=((NC[0],NC[1]+1.2,ZN+5.4),(0,310,-10),80),nest2=((16,222,-2),(0,NC[1],14),70),roof=((36,62,14),(17,48,9),80),stern=((-24,-562,-13),(-6,-530,-9),76),aft2=((16,-393,-4),(26,-376,-1.4),84),prom=((32,-96,5.4),(35,-20,7.5),72),rau=((25,-373,5.6),(18,-260,14),68),bark=((-23.5,-352,5.9),(-24.5,-250,7.5),62),boats=((31.5,-48,5.4),(43,-6,5.),70),port=((-32,-16,5.4),(-37,64,6),70),wells=((-29,92,5.4),(-33.5,99,0.),84),bow=((0,204,-12.8),(0,290,-16),76),funnel=((-31,-150,5.4),(-4,-60,40),76),over=((150,150,70),(0,-60,0),60),high=((-160,-420,110),(0,-60,0),62),low=((210,250,10),(0,60,-5),50),davit=((32.,-12.5,5.),(41,-13,6),62),afend=((-30,118,-4.1),(20,122,-4.6),84),bfwd=((-36,128.5,-13.1),(10,127,-14.5),84),baft=((40,-388,-13.1),(10,-410,-14.),84),recess=((-24,-473,-22.1),(-12,-486,-23),84),deck5=((38,-362,5.4),(-30,-345,3.4),76),comp=((13,-137,8.),(0,-111,12),76),houses=((-31,-222,5.4),(-14,-196,5),84),eng=((-21.5,-231.0,5.4),(-4,-230.4,3.6),80),officers=((31,72,5.4),(23,40,4.6),72),gate=((31,20,5.4),(26,44,2.6),70),dock=((6,-538.5,ZB+5.4),(-14,-541,ZB+1),84),fore2=((-24,262,-13),(4,250,-17),72))
if os.environ.get('PV'): VIEWS.update({k:tuple(tuple(x) if isinstance(x,list) else x for x in v) for k,v in __import__('json').loads(os.environ['PV']).items()})
def nav(): return None
if __name__=='__main__': finish('boatdeck',eyes,VIEWS,[(33,-60,6.),(-33,-60,6.),(0,N0-10,5.6),(0,WF-6,5.6)],nav,sky=((1,1,1),1.,'d_sky.hdr'),res=4096,exposure=.62,extra=dict(move=MOVE,eye=[[-13.4,13.4,WF+.3,N0-.4,0,8.6,1.75],[-9.9,9.9,WA,WF-.2,0,8.8,3.1],[-22.8,-2.,-232.6,-229.3,0,7.3,3.4]],sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-60),fog=['#c3d3e0',.00052]))
