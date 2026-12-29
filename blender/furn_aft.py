"""The machinery at the two ends of C Deck: the steering gear aft; the anchor windlass, its gearing, the chain pipes and the hawser drum forward; and the engines of the warping capstans, which stand in both rooms. deckrooms_aft.py sets the pieces out.
Sources and guesses: research/rooms/aft.md. The steering gear is measured from Fig. 139 of The Shipbuilder, June 1911; the forward machinery from the C Deck plate, a copy of a builder's plan and the same maker's gear for the Mauretania. Textures: tex_aft.py. All names of materials start aft_.
In the steering pieces X runs to starboard, Y forward and Z up from the rudder's axis at the deck; at() shifts that origin to the middle of a piece's back edge."""
from furn import *
from furn_service import hx
from geo import tube as _tube
def _m(n,c,r=.45,m=0,k='paint',cut=3.2,**a): w=dict(k=k,cut=cut); w.update(a.pop('web',{})); mat('aft_'+n,hx(c) if isinstance(c,str) else c,r,m,web=w,**a)
_m('paint','#5C6B5F',.40); _m('bed','#434E47',.48)                       # steering gear: dark green, a guess
_m('buff','#C2A67C',.42); _m('buffd','#8F7850',.48)                      # windlass and capstan engines: the light mast colour of Britannic's specification
_m('gear','#514F49',.40,.55,'metal'); _m('tooth','#8F8D86',.30,1.,'metal')   # cast steel under oil; the working faces of teeth
_m('steel',(.60,.60,.585),.22,1.,'metal',web=dict(sharp=46)); _m('bronze',(.50,.31,.10),.30,1.,'metal'); _m('brass',(.66,.46,.20),.24,1.,'metal',web=dict(sharp=75)); _m('copper',(.60,.29,.15),.30,1.,'metal',web=dict(sharp=75))
_m('iron','#302F2C',.5,.1); _m('dark',(.010,.010,.010),.9); _m('plate','#5E605C',.6,.1); _m('white','#DAD6C9',.45); _m('lag','#DAD4C5',.72,0,'canvas',web=dict(sharp=52))
_m('wire','#6A6250',.46,.45,'metal',nrm='aft_wire_n.png',ns=1.,web=dict(sharp=85)); _m('chain','#2F2A26',.52,.35,'metal',web=dict(sharp=65))
mat('aft_sky',(.80,.88,1.),.6,emit=1.7,two=True,web=dict(glow=False))
mat('aft_teak',tex='aft_teak.jpg',nrm='aft_teak_n.png',rough=.66,ns=.8,lm=True,bakecol=(.286,.171,.086),web=dict(k='wood'))
DAY=(.84,.92,1.)
# ================= helpers
O=np.zeros(3); TAU=2*math.pi
def at(x=0.,y=0.,z=0.): O[:]=(x,y,z)
AX=dict(x=np.array([[0,1.,0],[0,0,1],[1,0,0]]),y=np.array([[0,0,1.],[1,0,0],[0,1,0]]),z=np.eye(3))
def basis(ax):
    if isinstance(ax,str): return AX[ax]
    w=np.asarray(ax,float); w=w/np.linalg.norm(w); u=np.cross([0,0,1.],w) if abs(w[2])<.9 else np.cross([1.,0,0],w); u/=np.linalg.norm(u); return np.array([u,np.cross(w,u),w])
def turn(m,prof,c=(0,0,0),ax='z',n=14,mod=None,uv=None,arc=None,ph=0.):
    """a turned body along any axis: prof [(radius, height)] from the low end up the outside; radius 0 closes an end with one flat face"""
    B=basis(ax); c=np.asarray(c,float)+O; pr=[(float(r),float(h)) for r,h in prof]; T=np.linspace(*(arc or (ph,ph+TAU)),n+1); lo,hi=pr[0][0]==0,pr[-1][0]==0; K=range(1 if lo else 0,len(pr)-(1 if hi else 0)); f=lambda t,k:mod(t,k) if mod else 1.
    pt=lambda r,h,t:c+B[0]*(r*math.cos(t))+B[1]*(r*math.sin(t))+B[2]*h
    if len(K)>1:
        s=[0.]; [s.append(s[-1]+math.dist(pr[k],pr[k-1])) for k in list(K)[1:]]
        grid(m,[[pt(pr[k][0]*f(t,k),pr[k][1],t) for k in K] for t in T],[[uv(t,k) if uv else (s[j]/4,t*.3) for j,k in enumerate(K)] for t in T])
    for on,k,e,up in((lo,K[0],pr[0],0),(hi,K[-1],pr[-1],1)):
        if not on: continue
        V=[pt(pr[k][0]*f(t,k),pr[k][1],t) for t in T[:-1]]; N=len(V)
        if abs(e[1]-pr[k][1])<1e-6: add(m,V,[tuple(range(N))[::1 if up else -1]],[[(0,0)]*N])
        else: add(m,V+[pt(0,e[1],0)],[(i,(i+1)%N,N) if up else ((i+1)%N,i,N) for i in range(N)],[[(0,0)]*3]*N)
def prism(m,P,a,b,ax='z'):
    """an outline drawn out from a to b along an axis: (x,y) for z, (y,z) for x, (x,z) for y"""
    B=basis(ax); P=[(q[1],q[0]) for q in P] if ax=='y' else [tuple(q) for q in P]; P=P if sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1]))>0 else P[::-1]; a,b=min(a,b),max(a,b); n=len(P)
    lo,hi=([O+B[0]*p[0]+B[1]*p[1]+B[2]*h for p in P] for h in(a,b)); uv=[(p[0]/4,p[1]/4) for p in P]; add(m,hi,[tuple(range(n))],[uv]); add(m,lo,[tuple(range(n))[::-1]],[uv[::-1]])
    s=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(P,P[1:]+P[:1])])]; grid(m,[[lo[i%n],hi[i%n]] for i in range(n+1)],[[(s[i]/4,a/4),(s[i]/4,b/4)] for i in range(n+1)])
def bx(m,x0,x1,y0,y1,z0,z1,skip=''): box(m,x0+O[0],x1+O[0],y0+O[1],y1+O[1],z0+O[2],z1+O[2],skip=skip)
def pipe(m,pts,r,n=6,cap=True): _tube(m,np.asarray(pts,float)+O,r,n,cap=cap)
def bend(P,r=.4,k=3):
    """a line with its corners rounded"""
    P=[np.asarray(p,float) for p in P]; o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        la,lc=np.linalg.norm(a-b),np.linalg.norm(c-b); q=min(r,.48*la,.48*lc); s,e=b+(a-b)/la*q,b+(c-b)/lc*q; o+=[(1-t)**2*s+2*t*(1-t)*b+t*t*e for t in np.linspace(0,1,k+1)]
    return o+[P[-1]]
def bar(m,C,ends=(1,1)):
    """a forged bar of any run: at every station left top, right top, right bottom, left bottom, seen along the run"""
    C=np.asarray(C,float)+O; grid(m,[[q[0],q[1],q[2],q[3],q[0]] for q in C],[[(i*.3,j*.2) for j in range(5)] for i in range(len(C))],flip=True)
    for on,k,o in((ends[0],0,-1),(ends[1],-1,1)):
        if on: add(m,C[k],[(0,1,2,3)[::o]],[[(0,0)]*4])
def nut(m,c,r,h,ax='z',n=0):
    n=n or(6 if r>=.1 else 4); turn(m,[(r,0),(r,h),(0,h)],c,ax,n,ph=math.pi/4 if n==4 else 0.)
def nuts(m,c,R,k,r,h,ax='z',ph=0.,n=0):
    B=basis(ax); [nut(m,np.asarray(c,float)+B[0]*R*math.cos(ph+i*TAU/k)+B[1]*R*math.sin(ph+i*TAU/k),r,h,ax,n) for i in range(k)]
def helix(p,q,R,turns,k=10,ph=0.):
    p,q=np.asarray(p,float),np.asarray(q,float); B=basis(q-p); N=int(turns*k); return [p+(q-p)*i/N+B[0]*R*math.cos(ph+TAU*i/k)+B[1]*R*math.sin(ph+TAU*i/k) for i in range(N+1)]
def loop(m,P,N,r,s=6):
    """a closed ring of round bar through points that lie in a plane with normal N"""
    P=np.asarray(P,float)+O; n=len(P); N=np.asarray(N,float); T=np.roll(P,-1,0)-np.roll(P,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True); S=np.cross(T,N); a=np.linspace(0,TAU,s+1)
    grid(m,[[P[i%n]+r*(math.cos(t)*S[i%n]+math.sin(t)*N) for t in a] for i in range(n+1)],[[(i*.12,t/TAU) for t in a] for i in range(n+1)])
def wheel(m,c,ax,R,r=.04,k=4,n=14):
    B=basis(ax); c=np.asarray(c,float); p=lambda t,q:c+B[0]*q*math.cos(t)+B[1]*q*math.sin(t); loop(m,[p(t,R) for t in np.arange(n)*TAU/n],B[2],r,5); [pipe(m,[c,p(i*TAU/k,R)],r*.8,4,cap=False) for i in range(k)]; turn(m,[(0,-r*2),(r*2.4,-r*2),(r*2.4,r*2),(0,r*2)],c,ax,7)
T3=((0.,0),(.2,1),(.5,1)); T4=((0.,0),(.14,1),(.41,1),(.55,0))   # one tooth: share of the pitch, 0 root, 1 tip
def gear(m,c,ax,ro,dep,n,w,T=T3,chev=0.,rb=0.,cone=0.,arc=None,seg=None,ends=(1,1),m2=None):
    """n teeth, tips at ro, dep deep, w wide about c. chev: double helical teeth, how far the middle runs ahead in pitches. rb: inner edge of the end faces (0: closed). cone: how much smaller the far end is. arc: part of a wheel"""
    B=basis(ax); c=np.asarray(c,float)+O; a0,a1=arc or (0.,TAU); pit=(a1-a0)/n; hs=[(-w/2,0.),(0.,chev),(w/2,0.)] if chev else [(-w/2,0.),(w/2,0.)]; sg=seg or max(12,int(n*.6))
    def pt(r,t,h): r=r-cone*(h/w+.5); return c+B[0]*(r*math.cos(t))+B[1]*(r*math.sin(t))+B[2]*h
    A=[(k+f,u) for k in range(n) for f,u in T]+[(n,0)]; grid(m,[[pt(ro-dep*(1-u),a0+(k+s)*pit,h) for h,s in hs] for k,u in A],[[(k*pit*ro/4,h/2) for h,_ in hs] for k,_ in A])
    for e,h in((0,-w/2),(1,w/2)):
        if not ends[e]: continue
        V=[];F=[]; o=1 if e else -1
        for k in range(n): q=[pt(ro-dep*(1-u),a0+(k+f)*pit,h) for f,u in T]+([pt(ro-dep,a0+(k+1)*pit,h)] if len(T)==3 else []); F.append(tuple(range(len(V),len(V)+4))[::o]); V+=q
        add(m,V,F,[[(0,0)]*4]*n); S=np.linspace(a0,a1,sg+1); r0=ro-dep+.012
        if rb: grid(m2 or m,[[pt(r0,t,h),pt(rb,t,h)] for t in S],[[(t,0),(t,.2)] for t in S],flip=not e)
        else: add(m2 or m,[pt(r0,t,h) for t in S[:-1]],[tuple(range(sg))[::o]],[[(0,0)]*sg])
def arms(m,c,ax,r0,r1,n,w,t,h=0.,ph=0.,taper=.8):
    """flat spokes: w wide, t thick along the axis"""
    B=basis(ax); c=np.asarray(c,float)+O
    for k in range(n):
        a=ph+k*TAU/n; d=B[0]*math.cos(a)+B[1]*math.sin(a); s=-B[0]*math.sin(a)+B[1]*math.cos(a); grid(m,[[c+d*r+s*(u*w*q/2)+B[2]*(h+v*t/2) for u,v in((1,1),(1,-1),(-1,-1),(-1,1),(1,1))] for r,q in((r0,1.),(r1,taper))],[[(r/4,j*.1) for j in range(5)] for r in(r0,r1)])
def bearing(m,c,ax,r,w,zb,bolts=1):
    """a pedestal bearing on a bed at height zb"""
    x,y,z=c; q0,h0=(y,x) if ax=='x' else (x,y); b=r+.24; P=[(q0-b*1.25,zb),(q0+b*1.25,zb),(q0+b*1.25,zb+.13),(q0+b,zb+.2),(q0+b,z+.03)]+[(q0+(r+.13)*math.cos(t),z+.05+(r+.13)*math.sin(t)) for t in(.35,1.1,2.04,2.79)]+[(q0-b,z+.03),(q0-b,zb+.2),(q0-b*1.25,zb+.13)]
    prism(m,P,h0-w/2,h0+w/2,ax)
    if bolts: [nut('aft_steel',(h0,q0+s*(b-.06),z+.03) if ax=='x' else (q0+s*(b-.06),h0,z+.03),.075,.1) for s in(-1,1)]
def cup(c,h=.2): turn('aft_brass',[(.03,-.06),(.085,.04),(.085,h),(0,h+.05)],c,'z',6)
def motion(c,ax,r,a,L,zg,k=1.):
    """the running parts of one cylinder: c the middle of its crank, r the throw, a where the crank stands (degrees from level), L the connecting rod, zg the gland"""
    x,y,z=c; a=math.radians(a); s,u=r*math.cos(a),r*math.sin(a); zp=z+u+math.sqrt(L*L-s*s); F=(lambda q,h,v:(x+h,y+q,v)) if ax=='x' else (lambda q,h,v:(x+q,y+h,v)); w0,q0=(x,y) if ax=='x' else (y,x); d,n=(math.cos(a),math.sin(a)),(-math.sin(a),math.cos(a))
    P=[(q0+d[0]*e+n[0]*f,z+d[1]*e+n[1]*f) for e,f in((-.36*k,-.2*k),(-.18*k,-.34*k),(r+.1*k,-.27*k),(r+.27*k,-.13*k),(r+.27*k,.13*k),(r+.1*k,.27*k),(-.18*k,.34*k),(-.36*k,.2*k))]; [prism('aft_steel',P,w0+h*.21*k,w0+h*.37*k,ax) for h in(-1,1)]
    turn('aft_steel',[(0,-.18*k),(.29*k,-.18*k),(.29*k,.18*k),(0,.18*k)],F(s,0,z+u),ax,10); pipe('aft_steel',[F(s,0,z+u),F(s/2,0,(z+u+zp)/2),F(0,0,zp)],[.15*k,.13*k,.1*k],7,cap=False)
    bx('aft_steel',x-.18*k,x+.18*k,y-.18*k,y+.18*k,zp-.2*k,zp+.24*k); turn('aft_steel',[(0,-.3*k),(.1*k,-.3*k),(.1*k,.3*k),(0,.3*k)],(x,y,zp),ax,7); pipe('aft_steel',[(x,y,zp+.2*k),(x,y,zg)],.09*k,8,cap=False); return zp
def cylinder(m,x,y,z0,z1,r,n=14,k=8):
    """a steam cylinder: foot flange, barrel, cover with its nuts, gland below"""
    turn(m,[(0,z0),(1.13*r,z0),(1.13*r,z0+.13),(.97*r,z0+.16),(.97*r,z1-.36),(1.13*r,z1-.33),(1.13*r,z1-.1),(1.08*r,z1),(0,z1)],(x,y,0),n=n); nuts('aft_steel',(x,y,z1),.93*r,k,.07,.09)
    turn('aft_steel',[(.3,z0-.3),(.3,z0-.18),(.17,z0-.17),(.17,z0)],(x,y,0),n=8)
def chest(m,x,y,z0,z1,r,n=10,k=5):
    """a piston valve chest beside its cylinder"""
    turn(m,[(0,z0),(1.18*r,z0),(1.18*r,z0+.11),(.98*r,z0+.14),(.98*r,z1-.24),(1.18*r,z1-.2),(1.18*r,z1),(0,z1)],(x,y,0),n=n); nuts('aft_steel',(x,y,z1),.9*r,k,.055,.07); turn('aft_steel',[(.17,z0-.26),(.17,z0-.14),(.09,z0-.13),(.09,z0)],(x,y,0),n=7)
def ecc(c,ax,z1,k=1.):
    """eccentric and strap on the shaft, rod and spindle up to a valve chest at z1"""
    x,y,z=c; turn('aft_gear',[(0,-.09),(.42*k,-.09),(.42*k,.09),(0,.09)],(x,y,z+.1*k),ax,10); pipe('aft_steel',[(x,y,z+.4*k),(x,y,z1-.95)],.055,5,cap=False); bx('aft_steel',x-.08,x+.08,y-.08,y+.08,z1-1.0,z1-.78); pipe('aft_steel',[(x,y,z1-.8),(x,y,z1-.2)],.045,6,cap=False)
def worm(m,c,ax,L,r0,r1,t,k=9):
    B=basis(ax); c=np.asarray(c,float); turn(m,[(0,-L/2),(r0,-L/2),(r0,L/2),(0,L/2)],c,ax,10); pipe(m,helix(c-B[2]*(L/2-.1),c+B[2]*(L/2-.1),(r0+r1)/2,t,k),(r1-r0)*.52,4)
def twin(fn):
    """draws fn and its mirror image about x=0"""
    old=GRP[0]; GRP[0]='_t'; fn(); GRP[0]=old
    for k in [k for k in ACC if k[0]=='_t']:
        a=ACC.pop(k); at_=np.r_[0,np.cumsum([len(v) for v in a['v']])]; by=defaultdict(list); [by[c].append((f,u)) for f,u,c in zip(a['f'],a['uv'],a['c'])]
        for b,c in enumerate(sorted(by)): V=np.asarray(a['v'][b]); F=[tuple(i-at_[b] for i in f) for f,_ in by[c]]; U=[u for _,u in by[c]]; add(k[1],V,F,U,old); add(k[1],V*[-1,1,1],[f[::-1] for f in F],[u[::-1] for u in U],old)
from collections import defaultdict
FIG='The Shipbuilder, June 1911, Fig. 139 (measured) and Fig. 140; pp. 121 to 124'
# ================= steering gear: rudder head, quadrant, tillers
A36=math.radians(36.2)
def _ray(a,off,S):
    """a bar lying along direction a (from forward to starboard), off to its right: stations (distance, half width, top, bottom)"""
    d,s=np.array((math.sin(a),math.cos(a))),np.array((math.cos(a),-math.sin(a))); return [[(*(d*r+s*(off+e*w)),z) for e,z in((-1,t),(1,t),(1,b),(-1,b))] for r,w,t,b in S]
_zt=lambda r:6.38-.155*(r-1.7)      # top of the quadrant's arms: down from the hub to the rim
SL=[(.2,1.2,4.9),(1.2,2.1,6.6),(2.1,3.,8.2),(3.,3.8,9.7),(3.8,4.8,11.3),(4.8,6.6,11.8),(6.6,8.2,11.),(8.2,10.,9.9),(10.,11.6,8.1),(11.6,12.9,5.6)]
@piece('steer_quadrant_stand',23.6,15.8,8.6,[(-2.6,2.6,0,5.8,0,8.2)]+[(-w,w,a+2.9,b+2.9,0,6.4) for a,b,w in SL],src=FIG+': quadrant 12 ft 10 in to the tips of the teeth, about 63 teeth, spring links, working tiller below, spare tiller above')
def _():
    at(0,2.9); P,G,S='aft_paint','aft_gear','aft_steel'
    prism('aft_bed',[(-2.45,-2.2),(-1.9,-2.8),(1.9,-2.8),(2.45,-2.2),(2.45,2.),(1.6,2.6),(.6,2.87),(-.6,2.87),(-1.6,2.6),(-2.45,2.)],0,.17); prism(P,[(-2.5,.17),(2.5,.17),(2.1,2.5),(1.85,2.75),(-1.85,2.75),(-2.1,2.5)],-1.5,1.5,'x'); turn(P,[(1.6,2.7),(1.55,2.95),(1.05,3.02)],n=18)
    for s in(-1,1):
        bx(P,s*1.5,s*1.78,-2.0,2.0,.45,2.5); [nut(S,(s*1.78,y,z),.21,.2,(s,0,0)) for y in(-1.66,1.66) for z in(.85,1.48,2.12)]
        bx(P,s*.03,s*1.2,-2.45,-1.5,5.2,6.5); [nut(S,(s*1.2,-2.12,z),.17,.17,(s,0,0)) for z in(5.43,5.85,6.27)]
    turn(S,[(1.,2.9),(1.,3.2)],n=18); turn(G,[(1.02,3.17),(1.78,3.17),(1.78,4.12),(1.74,4.15),(1.78,4.18),(1.78,5.13)],n=18); turn(P,[(1.78,5.13),(1.88,5.16),(1.88,6.56),(1.74,6.6)],n=18); turn(G,[(1.74,6.6),(1.74,7.82),(1.66,7.93),(1.02,7.93)],n=18); turn(S,[(1.,7.9),(1.,8.12),(.93,8.18),(0,8.18)],n=18)
    # quadrant: five arms, rim, teeth
    for a in(-A36,0.,A36): bar(P,_ray(a,0,[(r,w,_zt(r),_zt(r)-.3) for r,w in((1.5,1.2),(2.3,.98),(3.2,.86),(9.9,.70),(11.1,.86),(12.1,1.5))])); bar(P,_ray(a,0,[(1.7,.17,_zt(1.7)-.3,5.2),(12.08,.17,_zt(12.08)-.3,3.62)]))
    for s in(-1,1): a=s*math.radians(60.3); bar(P,_ray(a,s*.89,[(r,w,_zt(r),_zt(r)-.3) for r,w in((.4,1.05),(1.9,.72),(3.,.59),(10.2,.59),(11.4,.72),(12.05,.95))])); bar(P,_ray(a,s*1.33,[(1.2,.15,_zt(1.2)+.13,5.1),(11.9,.15,_zt(12.)+.13,3.55)])); bar(P,_ray(a,s*.45,[(1.7,.13,_zt(1.7)-.3,5.3),(12.0,.13,_zt(12.)-.3,3.7)]))
    q=math.radians(65.5); arc=(math.pi/2-q,math.pi/2+q); gear('aft_tooth',(0,0,4.125),'z',12.83,.335,63,1.37,T4,rb=12.03,arc=arc,seg=28,m2=P); turn(P,[(12.03,4.81),(12.03,3.44)],arc=arc,n=28); [bar(P,_ray(s*math.radians(60.3),s*1.27,[(11.3,.22,4.86,3.44),(12.44,.22,4.81,3.44)])) for s in(-1,1)]   # the rim ends in the edge of the outer arm
    # working tiller: two forged arms and the tie bar between them
    for s,z in((-1,3.68),(1,4.62)): bar(G,_ray(s*A36,0,[(1.5,1.0,z+.5,z-.5),(2.6,.74,z+.44,z-.46),(6.,.56,4.05+.12*(s>0),3.3),(10.2,.46,4.3,3.42),(10.7,.8,4.32,3.4),(11.45,.72,4.32,3.4)]))
    bx(G,-4.5,4.5,4.95,6.2,3.02,3.3); [nut(S,(s*x,y,3.3),.15,.16) for s in(-1,1) for x,y in((3.35,5.2),(3.35,5.95),(4.3,5.95))]
    def spring(p,e):   # lug on the quadrant, eye on the tiller
        p,e=np.asarray(p,float),np.asarray(e,float); w=(e-p)/np.linalg.norm(e-p); L=np.linalg.norm(e-p); f=lambda t:p+w*t; m=L/2+.05; pipe(S,[p,e],.12,7,cap=False)
        [turn(S,[(0,-.42),(.27,-.42),(.27,.42),(0,.42)],q_,'z',9) for q_ in(p,e)]; pipe(G,helix(f(m-1.62),f(m+1.62),.57,8.5,7),.112,5); [turn(G,[(0,-.07),(.74,-.07),(.74,.07),(0,.07)],f(m+o),w,12) for o in(-1.78,1.78)]; nut(S,f(m+1.85),.24,.24,w); nut(S,f(m-1.85),.24,.24,-w)
    for s in(-1,1): spring((s*.6,10.56,3.95),(s*5.86,9.55,3.95)); spring((s*10.13,4.95,3.95),(s*6.72,9.0,3.95)); bx(P,s*.3,s*.92,10.25,10.95,3.55,5.0); bar(P,_ray(s*math.radians(63.2),0,[(10.9,.42,4.9,3.55),(11.9,.42,4.8,3.55)]))
    # spare tiller above
    bar(G,_ray(0.,0,[(1.2,1.28,7.88,6.62),(2.1,1.24,7.86,6.6),(3.4,1.1,7.5,6.4),(10.2,.74,6.06,5.62),(11.7,.70,5.92,5.52),(12.05,.46,5.88,5.52)])); bx(P,-.46,.46,9.1,10.05,4.9,5.62); [nut(S,(s*.46,9.57,5.27),.29,.24,(s,0,0)) for s in(-1,1)]; [turn('aft_dark',[(.125,z),(0,z)],(x,y,0),n=8) for x in(-.33,.33) for y,z in((10.72,6.016),(11.42,5.95))]
    turn('aft_iron',[(0,8.18),(.3,8.18),(.3,8.44),(.2,8.52),(0,8.52)],n=9); pipe('aft_iron',bend([(.28,-.1,8.32),(1.3,-.7,8.32),(1.3,-.7,8.72)],.2,2),.04,5)   # transmitter of the electric helm indicator
@far('steer_quadrant_stand')
def _():
    at(0,2.9); P,G='aft_paint','aft_gear'; bx(P,-2.3,2.3,-2.5,2.6,0,2.75,skip='-z'); turn(P,[(1.8,2.7),(1.8,6.6),(1.7,7.9),(0,7.9)],n=7); [bar(P,_ray(math.radians(a),0,[(1.7,.8,6.3,5.3),(12.,.8,4.8,3.6)],),(0,1)) for a in(-62,-36,36,62)]; turn('aft_tooth',[(12.1,3.44),(12.7,3.44),(12.7,4.81),(12.1,4.81)],arc=(math.pi/2-1.143,math.pi/2+1.143),n=6); bar(G,_ray(0.,0,[(1.5,1.2,7.8,6.6),(12.,.7,5.9,5.5)]),(0,1))
# ================= one steering engine: the port one; the other is its mirror image
X3=((-14.7,90.),(-11.58,210.),(-7.1,330.)); XV=(-13.24,-10.15,-5.64)
@piece('steer_engine_stand',16.4,9.6,9.7,[(-8.2,8.2,2.4,9.0,0,9.6),(-1.9,8.2,0,2.5,0,6.9)],src=FIG+': three cylinders 17 by 18 in, double helical gearing of 87 to 18 and 55 to 19 teeth, bronze pinion')
def _():
    at(8.25,-10.35); P,G,S='aft_paint','aft_gear','aft_steel'; Y,Z=16.5,2.0; J=(-3.08,13.35,0)
    prism('aft_bed',[(13.2,.35),(18.78,.35),(18.78,.62),(18.6,.68),(18.55,1.38),(18.45,1.45),(13.6,1.45),(13.5,1.38),(13.45,.68),(13.2,.62)],-16.4,-1.7,'x'); [nut(S,(x,18.68,.62),.085,.1) for x in(-15.6,-12.2,-10.4,-6.4,-2.6)]
    # shaft, cranks, bearings, eccentrics
    for a,b in((-16.45,-14.96),(-14.44,-11.84),(-11.32,-7.36),(-6.84,-5.2)): turn(S,[(0,a),(.3,a),(.3,b),(0,b)],(0,Y,Z),'x',10)
    for x in(-15.95,-13.8,-12.55,-10.75,-8.2,-6.2): bearing(P,(x,Y,Z),'x',.3,.42,1.45); cup((x,Y,Z+.5),.16)
    for x,a in X3: motion((x,Y,Z),'x',.75,a,3.0,7.0); prism('aft_dark',[(x-.42,15.8),(x+.42,15.8),(x+.42,17.35),(x-.42,17.35)],1.44,1.456)
    for x in XV: ecc((x,Y,Z),'x',7.2,1.); chest(P,x,Y,7.2,9.5,.62,10,5)
    # columns: cast iron behind, wrought steel in front, arches between
    for x,_a in X3:
        prism(P,[(13.5,1.45),(15.72,1.45),(15.72,2.5),(15.85,3.3),(15.85,7.27),(14.7,7.27),(14.55,4.4),(14.0,2.6),(13.5,1.8)],x-.54,x+.54,'x'); bx(S,x-.3,x+.3,15.85,15.95,3.9,6.5,skip='-y'); bx(S,x-.24,x+.24,15.95,16.34,{90.:5.55,210.:4.35,330.:4.35}[_a],{90.:5.95,210.:4.75,330.:4.75}[_a])
        pipe(S,[(x,18.05,1.5),(x,17.72,7.27)],.15,10,cap=False); turn(P,[(.42,1.45),(.42,1.57),(.25,1.72),(.16,1.75)],(x,18.05,0),n=10); turn(P,[(.16,6.95),(.24,6.98),(.36,7.14),(.36,7.27)],(x,17.72,0),n=10); cylinder(P,x,Y,7.27,9.62,1.,14,8)
    for a,b in((-14.2,-12.1),(-11.05,-7.6)): m=(b-a)/2; r=min(.85,m*.9); q=[(b-r+r*math.cos(t),5.85+r*math.sin(t)) for t in(0,.55,1.1,1.571)]+[(a+r-r*math.cos(t),5.85+r*math.sin(t)) for t in(1.571,1.1,.55,0)]; prism(P,[(a,7.27)]+q[::-1]+[(b,7.27)],14.95,15.6,'y')
    for x,v in((-14.7,XV[0]),(-11.58,XV[1]),(-7.1,XV[2])): bx(P,x+.6,v,Y-.42,Y+.42,7.6,9.25)
    # valve chest with the flange for the economic valve, steam and exhaust pipes to the three valves
    E=(-10.2,18.35); turn(P,[(0,7.12),(.62,7.12),(.62,7.24),(.52,7.28),(.52,9.06),(.62,9.1),(.62,9.2),(0,9.2)],(*E,0),n=12); turn(P,[(.6,.3),(.6,.78),(.8,.8),(.8,.98),(0,.98)],(*E,8.17),'y',14); nuts(S,(E[0],E[1]+.98,8.17),.68,6,.06,.08,'y'); bx(P,-10.55,-9.85,17.3,17.9,7.7,8.7)
    turn(P,[(.5,.98),(.5,1.1),(.42,1.12),(.42,1.5),(.3,1.6),(0,1.6)],(*E,8.17),'y',12); pipe('aft_brass',[(E[0],E[1]+1.55,8.17),(E[0],E[1]+1.8,8.17)],.06,6)
    for z in(8.58,7.73):
        for v,o in((XV[0],-1),(XV[2],1)): pipe(P,bend([(v,17.0,z),(v,18.35,z),(E[0]+o*.45,18.35,z)],.5,3),.2,9,cap=False); [turn(P,[(0,-.06),(.32,-.06),(.32,.06),(0,.06)],c,ax,8) for c,ax in(((E[0]+o*.75,18.35,z),'x'),((v,17.25,z),'y'))]
    pipe(S,[(E[0],E[1],7.15),(E[0],E[1],6.2)],.05,6); bx('aft_brass',E[0]-.09,E[0]+.09,E[1]-.09,E[1]+.09,5.95,6.25)
    # spur gear, second shaft, bevel gear, quadrant pinion
    C=(-9.5,13.4,3.9); gear('aft_tooth',(-9.5,Y,Z),'x',.66,.17,18,.79,T3,chev=-.5); gear('aft_tooth',C,'x',3.0,.19,87,.79,T3,chev=.5,rb=2.5,seg=36,m2=G); turn(G,[(2.5,.36),(2.5,-.36)],C,'x',36); arms(G,C,'x',.6,2.55,6,.72,.34,ph=.26); turn(G,[(0,-.5),(.78,-.5),(.78,.5),(0,.5)],C,'x',14)
    turn(S,[(0,-12.3),(.4,-12.3),(.4,-5.),(0,-5.)],(0,13.4,3.9),'x',12)
    for x in(-11.58,-7.15): bx(P,x-.48,x+.48,12.78,14.75,3.3,3.9); turn(P,[(0,-.5),(.68,-.5),(.68,.5),(0,.5)],(x,13.4,3.9),'x',12); [nut(S,(x,13.4+o*.52,4.33),.09,.16) for o in(-1,1)]; cup((x,13.4,4.66),.2)
    gear('aft_tooth',(-5.6,13.4,3.9),'x',1.08,.24,19,1.15,T3,chev=.5,cone=.33); gear('aft_tooth',(J[0],J[1],3.04),'z',2.98,.32,55,.40,T3,chev=.5,cone=.93,ends=(0,0)); turn(G,[(1.75,2.5),(2.75,2.45),(2.98,2.55),(2.98,2.86)],J,n=28); turn(G,[(2.03,3.2),(1.85,3.27),(1.72,3.02),(.85,3.08),(.72,3.46),(.46,3.5)],J,n=16)
    [turn('aft_dark',[(1.58,3.055),(1.02,3.082)],J,arc=(a+.12,a+.92),n=3) for a in np.arange(6)*TAU/6]
    gear('aft_bronze',(J[0],J[1],4.12),'z',1.167,.33,14,1.26,T4); turn(S,[(.46,3.4),(.46,4.95)],J,n=12); turn('aft_bed',[(1.2,.35),(1.2,.55),(.85,.75),(.75,2.2),(.6,2.5)],J,n=14)
    prism(P,[(16.35,1.45),(18.42,1.45),(18.34,2.2),(18.0,3.7),(17.3,4.9),(16.3,5.7),(15.0,6.0),(13.35,6.0),(13.35,4.8),(15.0,4.8),(15.75,4.45),(16.2,3.6)],-4.05,-2.15,'x'); turn(P,[(0,4.8),(.95,4.8),(.95,5.95),(.88,6.02),(.62,6.02),(.62,6.14),(0,6.14)],J,n=16); nuts(S,(J[0],J[1],6.02),.76,6,.07,.1); cup((J[0],J[1],6.2),.2)
    prism(P,[(-6.56,4.65),(-6.4,4.65),(-6.25,5.0),(-4.35,5.0),(-4.2,4.65),(-4.04,4.65),(-4.04,6.15),(-4.2,6.15),(-4.35,5.85),(-6.25,5.85),(-6.4,6.15),(-6.56,6.15)],14.5,15.4,'y')
    for x in(-14.0,-10.9,-6.4): bx('aft_brass',x-.18,x+.18,17.62,17.76,6.55,6.8); [pipe('aft_copper',bend([(x+o*.1,17.69,6.55),(x+o*.1,17.69,5.),(x+o*.25,17.1,2.75)],.3,1),.02,3,cap=False) for o in(-1,1)]   # drip oil boxes
@far('steer_engine_stand')
def _():
    at(8.25,-10.35); P='aft_paint'; bx('aft_bed',-16.4,-1.7,13.3,18.7,.3,1.45,skip='-z'); [turn(P,[(1.1,7.3),(1.1,9.6),(0,9.6)],(x,16.5,0),n=6) for x,_ in X3]; [bx(P,x-.5,x+.5,14.7,15.8,1.45,7.3,skip='-z,+z') for x,_ in X3]; turn('aft_gear',[(0,-.35),(2.9,-.35),(2.9,.35),(0,.35)],(-9.5,13.4,3.9),'x',7); turn('aft_gear',[(2.9,2.6),(2.0,3.2),(0,3.2)],(-3.08,13.35,0),n=7); bx(P,-4.,-2.2,13.,17.5,4.8,6.); bx(P,-13.4,-5.4,17.2,18.6,7.6,8.7)
# ================= what joins the two engines to the bridge
@piece('steer_control_stand',33.8,24.9,8.72,[(-16.9,16.9,11.95,19.2,0,2.7),(9.6,10.8,.1,5.,0,1.2),(-10.8,-9.6,.1,5.,0,1.2)],src=FIG+': base plates, adjusting screws, control shafting, hand gear in the middle; the telemotor receivers and their levers')
def _():
    at(0,-1.2); P,G,S='aft_paint','aft_gear','aft_steel'
    def half():
        bx('aft_bed',1.42,16.85,13.15,19.5,0,.35,skip='-z'); [nut(S,(x,19.33,.35),.09,.1) for x in(2.4,6.6,11.,15.2)]
        for x in(4.4,8.63,13.2): prism(P,[(19.42,0),(20.08,0),(19.92,.95),(19.42,.95)],x-.36,x+.36,'x'); turn(S,[(.17,18.6),(.12,18.7),(.17,18.8),(.12,18.9),(.17,19.),(.12,19.1),(.17,19.2),(.17,19.45)],(x,0,.6),'y',7); nut(S,(x,19.95,.6),.2,.2,'y',4)
        for x in(2.,6.1,10.2): prism(P,[(19.62,0),(20.35,0),(20.3,.2),(19.45,2.1),(19.4,2.62),(18.82,2.62),(18.82,2.2),(19.2,1.8),(19.62,.5)],x-.16,x+.16,'x'); turn(P,[(0,-.22),(.26,-.22),(.26,.22),(0,.22)],(x,19.1,2.4),'x',9); cup((x,19.1,2.68),.12)
        turn(S,[(.09,.8),(.09,10.75),(0,10.75)],(0,19.1,2.4),'x',8); pipe(S,[(10.55,19.1,2.4),(10.55,18.36,2.44)],.065,5); pipe(S,[(10.55,18.36,2.44),(10.22,18.36,5.98)],.04,6); turn('aft_brass',[(0,-.25),(.075,-.25),(.075,.25),(0,.25)],(10.38,18.36,4.2),'z',6)
        pipe(S,[(1.25,19.1,2.4),(1.25,19.28,1.25)],.065,5); pipe(S,[(1.25,19.28,1.25),(1.25,8.55,.62)],.05,6); pipe(S,[(1.25,8.02,1.8),(1.25,8.55,.62)],.065,5); turn(S,[(0,1.1),(.085,1.1),(.085,11.25),(0,11.25)],(0,8.02,1.8),'x',8)
        for x in(1.9,11.): prism(P,[(7.25,0),(8.8,0),(8.72,.12),(8.3,1.5),(8.24,2.06),(7.8,2.06),(7.74,1.5),(7.32,.12)],x-.16,x+.16,'x')
        T=(10.2,0,.75); pipe(S,[(10.2,8.02,1.8),(10.2,7.5,.75)],.07,5); turn(P,[(0,4.35),(.4,4.35),(.4,4.5),(.3,4.53),(.3,6.57),(.4,6.6),(.4,6.75),(0,6.75)],T,'y',12); turn('aft_bronze',[(0,2.35),(.26,2.35),(.26,2.5),(.18,2.53),(.18,4.35)],T,'y',10); pipe(S,[(10.2,6.7,.75),(10.2,7.5,.75)],.06,6); pipe(S,[(10.2,1.35,.75),(10.2,2.4,.75)],.05,6)
        [prism(P,[(9.75,0),(10.65,0),(10.45,.5),(9.95,.5)],y-.13,y+.13,'y') for y in(2.9,4.75,6.45)]
        for i,y in enumerate((2.7,3.9)): pipe('aft_copper',bend([(10.2,y,.93),(10.2,y,1.12),(9.45-.12*i,y,1.12),(9.45-.12*i,y,.07),(9.45-.12*i,9.05+.12*i,.07),(.62+.12*i,9.05+.12*i,.07),(.62+.12*i,20.1,.07),(.62+.12*i,20.1,8.72)],.12,1),.035,5,cap=False)   # the two pipes from the wheelhouse
        for x,r,z,m in((9.72,.2,7.42,'aft_lag'),(10.72,.29,7.42,'aft_lag')): pipe(m,bend([(x+(10.2-x)*.6,19.5,8.1),(x,20.0,8.1),(x,20.15,z),(x,26.05,z)],.35,3),r,8,cap=False); turn(P,[(0,25.86),(r+.16,25.86),(r+.16,25.98),(0,25.98)],(x,0,z),'y',10)
    twin(half); [prism(P,[(18.7,0),(20.3,0),(20.2,.16),(19.95,1.9),(19.9,2.72),(18.82,2.72),(18.78,1.9)],x-.13,x+.13,'x') for x in(-.72,.72)]; bx(P,-.6,.6,19.5,19.9,1.5,1.72)
    turn(S,[(.09,-.85),(.09,.85)],(0,19.1,2.4),'x',8); gear('aft_bronze',(0,19.1,2.4),'x',.5,.09,20,.22); worm(S,(0,19.74,2.4),'z',.7,.1,.18,3); pipe(S,[(0,19.74,1.72),(0,19.74,8.72)],.06,8,cap=False); wheel('aft_brass',(0,19.74,3.2),'z',.55,.04,4); turn(P,[(.07,8.4),(.2,8.42),(.32,8.6),(.32,8.72)],(0,19.74,0),n=10)
@far('steer_control_stand')
def _():
    at(0,-1.2); [(bx('aft_bed',*sorted((s*1.4,s*16.85)),13.15,19.5,0,.35,skip='-z'),bx('aft_steel',*sorted((s*.8,s*10.7)),19.,19.2,2.3,2.5),bx('aft_paint',*sorted((s*9.9,s*10.5)),2.4,6.75,.4,1.1)) for s in(-1,1)]
@piece('steer_sky_stand',11.8,5.5,3.1,(),[(-3.,2.75,1.6,170,DAY,1.),(3.,2.75,1.6,170,DAY,1.)],'the poop plate and the outside model: skylights stand over both steering engines, whose cylinders are taller than the deck (Fig. 139); the casing under them is a guess')
def _():
    at(); W='aft_white'; t=.09; X,D,c,g=5.9,5.5,2.1,.8   # kept a little inside the skylight that the outside model carries on the poop
    for a in((-X,X,0,t),(-X,X,D-t,D),(-X,-X+t,t,D-t),(X-t,X,t,D-t)): bx(W,*a,-.16,c+.02)
    for y in(1.4,2.75,4.1): bx(W,-X+.05,-X+.3,y-.05,y+.05,-.1,c-.05); bx(W,X-.3,X-.05,y-.05,y+.05,-.1,c-.05)
    for s,y0 in((1,0.),(-1,D)):
        P=lambda x,v,d=0.:(x,y0+s*(v*D/2),c+g*v+d); n=5; quad('aft_sky',[P(-X+.05,0),P(X-.05,0),P(X-.05,1),P(-X+.05,1)],[(0,0)]*4)
        for i in range(n+1): x=(-X+.05)*(1-2*i/n); bar(W,[[P(x-.07,v,-.01),P(x+.07,v,-.01),P(x+.07,v,-.16),P(x-.07,v,-.16)] for v in(0,1)],(0,0))
        [rod(W,P(-X+.05,v,-.2),P(X-.05,v,-.2),.022,4) for v in(.25,.5,.75)]
    bx(W,-X+.05,X-.05,D/2-.12,D/2+.12,c+g-.2,c+g+.02)
# ================= warping capstan engines, used at both ends of the ship
def cengine(M='aft_buff'):
    """two cylinders on a bed, crankshaft along x at 1.9 ft, driving by bevel wheels a short upright shaft at the origin with a spur pinion on it"""
    G,S='aft_gear','aft_steel'; z=1.9; prism(M,[(-1.55,-1.45),(-1.25,-1.75),(7.9,-1.75),(8.2,-1.45),(8.2,1.45),(7.9,1.75),(-1.25,1.75),(-1.55,1.45)],0,.45); [nut(S,(x,y,.45),.08,.1) for x in(1.3,4.8,7.9) for y in(-1.6,1.6)]
    for x,a in((2.95,35.),(6.7,-55.)):
        cylinder(M,x,0,4.8,6.5,.95,12,6); motion((x,0,z),'x',.58,a,2.0,4.55,.85); [turn(M,[(.36,.45),(.21,.68),(.19,4.5),(.3,4.8)],(x,s*1.14,0),n=10) for s in(-1,1)]
    for x in(1.95,4.0,5.65,7.72): bearing(M,(x,0,z),'x',.23,.42,.45,0)
    for a,b in((.98,2.72),(3.18,6.47),(6.93,8.05)): turn(S,[(0,a),(.23,a),(.23,b),(0,b)],(0,0,z),'x',8)
    for x in(4.45,5.2): chest(M,x,0,4.75,6.35,.38,9,4); ecc((x,0,z),'x',4.75,.85)
    bx(M,3.8,5.85,-.3,.3,4.95,6.15); turn(M,[(.26,.2),(.26,.62),(.4,.64),(.4,.76),(0,.76)],(4.83,0,5.5),'y',10); pipe(S,[(4.83,.7,5.5),(4.83,1.3,5.5)],.045,6); wheel('aft_brass',(4.83,1.3,5.5),'y',.42,.035,3,11)
    for x,r in((4.5,.16),(5.15,.22)): pipe('aft_lag',bend([(x,-.3,5.7),(x,-.85,5.7),(x,-.85,8.72)],.35,2),r,8,cap=False); turn(M,[(r,8.5),(r+.14,8.52),(r+.14,8.62),(r,8.64)],(x,-.85,0),n=8)
    gear(G,(0,0,1.32),'z',1.42,.17,34,.17,T3,cone=.42,ends=(0,1),seg=16); turn(G,[(0,.95),(1.15,1.0),(1.42,1.08),(1.42,1.25)],n=20); gear(G,(1.21,0,z),(-1,0,0),.69,.14,16,.42,T3,cone=.18); turn(S,[(.24,.45),(.24,2.6)],n=8); turn(M,[(.7,.45),(.6,.8),(.32,.94)],n=10); gear(G,(0,0,2.05),'z',1.07,.19,18,.46,T3)
    bx(M,-.3,.3,-1.75,-1.42,.45,2.92); bx(M,-.27,.27,-1.6,.1,2.5,2.9); turn(M,[(0,2.42),(.42,2.42),(.42,3.),(0,3.)],n=9); cup((0,0,3.06),.18)
def cspindle(x,y,M='aft_buff'):
    """the spur wheel on the capstan's spindle, and the spindle up to its bush in the deck above"""
    G='aft_gear'; c=(x,y,0); gear('aft_tooth',(x,y,2.02),'z',2.24,.19,40,.44,T3,rb=1.72,seg=24,m2=G); turn(G,[(1.72,2.24),(1.72,1.8)],c,n=26); arms(G,(x,y,2.02),'z',.5,1.76,6,.6,.3); turn(G,[(.34,1.6),(.7,1.62),(.7,2.42),(.36,2.46)],c,n=12)
    turn('aft_steel',[(.35,1.2),(.35,8.72)],c,n=10); turn(M,[(.35,5.1),(.64,5.12),(.64,5.5),(.35,5.52)],c,n=12); nuts('aft_steel',(x,y,5.5),.5,4,.06,.08); turn(M,[(.35,7.55),(.8,7.6),(.86,8.3),(1.25,8.36),(1.25,8.72)],c,n=14); turn(M,[(1.3,0),(1.3,.18),(.78,.3),(.62,1.18),(.35,1.24)],c,n=12)
def cfar(M='aft_buff'):
    bx(M,-1.5,8.1,-1.6,1.6,0,.45,skip='-z'); [turn(M,[(1.,4.8),(1.,6.5),(0,6.5)],(x,0,0),n=6) for x in(2.95,6.7)]; bx(M,2.5,7.2,-.9,.9,.5,4.8,skip='-z,+z'); turn('aft_gear',[(1.4,.9),(1.4,2.3),(0,2.3)],n=6)
NAP='builder\'s plan and C Deck plate (place, order of the wheels, two cylinders); the Mauretania\'s capstan engine by the same maker, Napier Brothers (form)'
@piece('capst_gear_stand',13.7,3.6,8.72,[(-2.2,6.75,0,3.6,0,6.6),(-6.9,-2.2,-.45,4.05,0,2.4),(-5.1,-4.1,1.3,2.3,0,8.7)],src=NAP)
def _(): at(-1.4,1.8); cengine(); cspindle(-3.22,0)
@far('capst_gear_stand')
def _(): at(-1.4,1.8); cfar(); turn('aft_gear',[(2.2,1.8),(2.2,2.24),(0,2.24)],(-3.22,0,0),n=7); turn('aft_steel',[(.35,2.2),(.35,8.72)],(-3.22,0,0),n=5)
@piece('capst_side_stand',10.5,7.3,8.72,[(-4.9,4.9,0,3.6,0,6.6),(-5.6,-1.,2.7,7.3,0,2.4),(-3.8,-2.8,4.5,5.5,0,8.7)],src=NAP)
def _(): at(-3.3,1.8); cengine(); cspindle(0,3.22)
@far('capst_side_stand')
def _(): at(-3.3,1.8); cfar(); turn('aft_gear',[(2.2,1.8),(2.2,2.24),(0,2.24)],(0,3.22,0),n=7); turn('aft_steel',[(.35,2.2),(.35,8.72)],(0,3.22,0),n=5)
@piece('capst_drum_stand',4.4,6.7,4.0,[(-2.1,2.1,0,4.3,0,4.),(-1.1,1.1,4.2,6.7,0,2.4)],src='C Deck plate: one capstan at each end of the ship stands on C Deck itself, its gear box beside it; whelps and proportions after the photographs of the deck capstans')
def _():
    at(0,2.2); M,G='aft_buff','aft_gear'; turn(M,[(2.15,0),(2.15,.24),(1.95,.34),(1.9,.95),(1.6,1.05)],n=20); nuts('aft_steel',(0,0,.24),2.05,8,.08,.1); q=[(1.55,1.05),(1.5,1.25),(1.12,1.62),(.93,2.2),(.93,2.95),(1.06,3.3),(1.5,3.58),(1.5,3.75)]; turn('aft_iron',q,n=20)
    for a in np.arange(8)*TAU/8: d,w=np.array((math.cos(a),math.sin(a))),np.array((-math.sin(a),math.cos(a))); bar('aft_iron',[[(*(d*(R+o)+w*h),z) for o,h in((.1,-.17),(.1,.17),(-.1,.2),(-.1,-.2))] for R,z in((1.5,1.24),(1.14,1.6),(.94,2.2),(.94,2.95),(1.08,3.3),(1.44,3.56))])
    turn('aft_brass',[(1.5,3.75),(1.42,3.86),(.8,3.95),(0,3.95)],n=18); [bx('aft_dark',1.49*math.cos(a)-.09,1.49*math.cos(a)+.09,1.49*math.sin(a)-.09,1.49*math.sin(a)+.09,3.6,3.73,skip='-z,+z') for a in np.arange(8)*TAU/8]
    prism(M,[(-1.,0),(1.,0),(1.,1.7),(.65,2.35),(-.65,2.35),(-1.,1.7)],1.75,4.1,'y'); turn(M,[(.42,4.1),(.42,4.25),(0,4.25)],(0,0,1.9),'y',10); turn('aft_steel',[(.22,4.2),(.22,4.5),(0,4.5)],(0,0,1.9),'y',8); [nut('aft_steel',(x,y,.0),.1,.12) for x in(-1.12,1.12) for y in(2.4,3.6)]; cup((0,3.,2.4),.2)
@far('capst_drum_stand')
def _(): at(0,2.2); turn('aft_buff',[(2.1,0),(1.95,1.),(1.05,2.),(1.05,3.),(1.5,3.7),(0,3.9)],n=7); bx('aft_buff',-1.,1.,1.6,4.1,0,2.2,skip='-z')
@piece('aft_shaft_stand',4.,1.3,2.4,src='joins the gear boxes; a guess')
def _():
    at(0,.65); turn('aft_steel',[(0,-2.),(.21,-2.),(.21,2.),(0,2.)],(0,0,1.9),'x',9); [turn('aft_gear',[(0,-.12),(.42,-.12),(.42,.12),(0,.12)],(x,0,1.9),'x',10) for x in(-1.75,1.75)]; bearing('aft_buff',(0,0,1.9),'x',.21,.5,.3); bx('aft_buffd',-.5,.5,-.6,.6,0,.3,skip='-z'); cup((0,0,2.36),.16)
@piece('steer_sheave_stand',3.4,2.4,1.1,src='Fig. 139 shows four holes in the end of the spare tiller, and p. 122 says the warping capstans could work it; the leading sheaves and the wire are a guess')
def _():
    at(-.4,1.2); G='aft_gear'; prism('aft_bed',[(-1.1,-.7),(1.1,-.7),(1.1,.7),(-1.1,.7)],0,.12); turn(G,[(.7,.3),(.7,.38),(.52,.47),(.52,.57),(.7,.66),(.7,.74),(0,.74)],n=16); turn('aft_steel',[(.16,.1),(.16,.95),(0,.95)],n=8); bx('aft_bed',-1.05,1.05,-.17,.17,.8,.92); [bx('aft_bed',s*.88,s*1.05,-.17,.17,.12,.8) for s in(-1,1)]; [nut('aft_steel',(x,y,.12),.08,.1) for x in(-.95,.95) for y in(-.55,.55)]
    for i,z in enumerate((.11,.3,.47)): loop('aft_wire',[(1.65+(.62-.05*i)*math.cos(t),.1+(.78-.05*i)*math.sin(t),z) for t in np.arange(14)*TAU/14],(0,0,1),.1,5)
# ================= the anchor windlass
XC=2.85; XW,XK=4.75,8.1   # crankshafts, cable wheels, foremost capstans: feet from the centre line
BRI='The Shipbuilder p. 125 and Engineering 1914 (gearing, coupled engines); builder\'s plan (four cylinders on one bed, cross shafts); Mauretania drawing (form)'
@piece('windlass_stand',19.2,13.5,8.72,[(-9.6,9.6,0,2.95,0,3.9),(-4.45,4.45,2.9,11.1,0,6.7),(-5.6,5.6,11.,13.5,0,3.6),(4.4,5.2,6.4,7.9,0,8.7),(-5.2,-4.4,6.4,7.9,0,8.7)],src=BRI)
def _():
    at(); M,G,S='aft_buff','aft_gear','aft_steel'; ys,zs,yf,zf=1.45,1.4,12.2,2.85
    prism(M,[(0,0),(2.9,0),(2.9,.36),(2.7,.5),(.2,.5),(0,.36)],-9.5,9.5,'x'); prism(M,[(-4.4,0),(4.4,0),(4.4,.4),(4.22,.55),(-4.22,.55),(-4.4,.4)],2.95,11.05,'y'); bx(M,-5.4,5.4,11.05,13.45,0,.4,skip='-z,-y')
    def half():
        turn(S,[(.25,0),(.25,9.35),(0,9.35)],(0,ys,zs),'x',10); [bearing(M,(x,ys,zs),'x',.25,w,.5) for x,w in((1.45,.45),(3.45,.45),(6.05,.45),(7.3,.9),(9.0,.4))]; [cup((x,ys,zs+.45),.16) for x in(1.45,3.45,6.05,9.)]
        worm('aft_tooth',(XW,ys,zs),'x',1.95,.42,.62,4); bx(M,3.75,5.75,.6,2.3,.5,.78,skip='-z')
        turn(G,[(.25,.22),(.47,.22),(.47,.44),(.36,.46),(.36,.62),(.47,.64),(.47,.92),(.25,.92)],(0,ys,zs),'x',10); pipe(S,bend([(.54,.62,.5),(.54,.62,1.3),(.7,.3,3.7)],.3,2),.05,6); turn('aft_brass',[(0,-.18),(.075,-.12),(.075,.16),(0,.2)],(.71,.27,3.86),'z',7)   # claw clutch between the two halves and its lever
        gear(G,(XC-.48,ys,zs),'x',.62,.12,20,.28,T3,cone=.28); gear(G,(XC,ys+.48,zs),(0,-1,0),.62,.12,20,.28,T3,cone=.28)
        for a,b in((1.95,5.08),(5.52,8.78),(9.22,12.95)): turn(S,[(0,a),(.27,a),(.27,b),(0,b)],(XC,0,zs),'y',9)
        [bearing(M,(XC,y,zs),'y',.27,.45,.55) for y in(4.35,6.25,8.05,9.95)]; bearing(M,(XC,2.55,zs),'y',.27,.36,.5); bearing(M,(XC,11.3,zs),'y',.27,.36,.4); bearing(M,(XC,13.1,zs),'y',.27,.36,.4)
        for y,a in((5.3,40.),(9.0,-50.)): cylinder(M,XC,y,4.85,6.65,1.,14,8); motion((XC,y,zs),'y',.58,a,2.15,4.6,.95); [turn(M,[(.4,.55),(.25,.8),(.22,4.5),(.34,4.85)],(x,y,0),n=10) for x in(XC-1.22,XC+1.22)]
        for y in(6.75,7.55): chest(M,XC,y,4.8,6.5,.4,9,4); ecc((XC,y,zs),'y',4.8,.9)
        bx(M,XC-.32,XC+.32,6.1,8.2,5.0,6.3); bx(M,XC,4.5,6.9,7.4,5.15,5.85)
        turn(M,[(0,4.72),(.52,4.72),(.52,4.86),(.4,4.9),(.4,6.02),(.52,6.06),(.52,6.2),(0,6.2)],(4.75,7.15,0),n=12); nuts(S,(4.75,7.15,6.2),.43,6,.055,.07); pipe(S,[(4.75,7.15,3.6),(4.75,7.15,4.8)],.05,6,cap=False); pipe(S,[(4.75,7.15,6.2),(4.75,7.15,8.72)],.05,6,cap=False); wheel('aft_brass',(4.75,7.15,3.62),'z',.48,.04,4); turn(M,[(.06,8.5),(.22,8.55),(.22,8.72)],(4.75,7.15,0),n=8)
        worm('aft_tooth',(XC,yf,zs),'y',1.25,.3,.44,3); gear('aft_bronze',(XC,yf,zf),'x',1.08,.13,30,.42,T3,rb=.85,m2=G); turn(G,[(0,-.12),(.86,-.12),(.86,.12),(0,.12)],(XC,yf,zf),'x',16); turn(G,[(0,-.36),(.38,-.36),(.38,.36),(0,.36)],(XC,yf,zf),'x',10)
        turn(S,[(.2,0),(.2,5.62),(0,5.62)],(0,yf,zf),'x',9); gear(G,(5.425,yf,zf),'x',.63,.13,18,.45,T3,cone=.09)
        for x in(1.3,4.45): prism(M,[(yf-.85,.4),(yf+.85,.4),(yf+.36,zf),(yf+.24,zf+.3),(yf-.24,zf+.3),(yf-.36,zf)],x-.2,x+.2,'x'); cup((x,yf,zf+.36),.16)
        [nut(S,(x,y,z),.09,.11) for x,y,z in((1.,.12,.36),(4.7,.12,.36),(8.4,.12,.36),(2.2,2.78,.36),(6.8,2.78,.36),(4.3,3.7,.4),(4.3,10.4,.4),(5.2,13.2,.4))]
    twin(half); prism(M,[(-.42,.3),(.42,.3),(.42,1.9),(.25,2.35),(-.25,2.35),(-.42,1.9)],-.35,.8,'y'); cup((0,.25,2.36),.16)   # gear case of the shaft to the small capstan
@far('windlass_stand')
def _():
    at(); M='aft_buff'; bx(M,-9.5,9.5,0,2.9,0,.5,skip='-z'); bx(M,-4.4,4.4,2.95,11.,0,.55,skip='-z'); bx('aft_steel',-9.3,9.3,1.2,1.7,1.15,1.65); bx('aft_steel',-5.6,5.6,12.,12.4,2.65,3.05)
    for s in(-1,1): [turn(M,[(1.05,4.8),(1.05,6.6),(0,6.6)],(s*XC,y,0),n=5) for y in(5.3,9.)]; bx(M,s*XC-1.3,s*XC+1.3,5.,9.3,.5,4.8,skip='-z,+z,-x' if s>0 else '-z,+z,+x')
@piece('cable_gear_stand',7.2,7.2,8.72,src='The Shipbuilder p. 125: each cable drum on an upright spindle carried down to the shelter deck, with a large wheel on its lower end; gun-metal rim as on the Britannic')
def _():
    c=(0,3.6,0); at(); G,M,S='aft_gear','aft_buff','aft_steel'; gear('aft_bronze',(0,3.6,1.4),'z',3.6,.16,64,.7,T3,rb=3.28,seg=36); turn(G,[(3.3,1.72),(2.8,1.72),(2.8,1.08),(3.3,1.08)],c,n=36); arms(G,(0,3.6,1.4),'z',.85,2.86,8,.95,.44,taper=.72); turn(G,[(.6,.92),(1.12,.98),(1.12,1.95),(.95,2.1),(.6,2.16)],c,n=16)
    turn(S,[(.58,.6),(.58,8.72)],c,n=14); turn(M,[(.58,5.5),(.98,5.53),(.98,6.13),(.58,6.16)],c,n=14); nuts(S,(0,3.6,6.13),.8,8,.075,.1); turn(M,[(.58,7.5),(1.1,7.56),(1.18,8.25),(1.65,8.32),(1.65,8.72)],c,n=16); turn(M,[(1.7,0),(1.7,.2),(1.12,.32),(.86,.88),(.6,.94)],c,n=16); nuts(S,(0,3.6,.2),1.5,8,.09,.11)
@far('cable_gear_stand')
def _(): at(); turn('aft_gear',[(3.5,1.05),(3.55,1.7),(0,1.8)],(0,3.6,0),n=10); turn('aft_steel',[(.58,1.8),(.58,8.72)],(0,3.6,0),n=6)
@piece('capst_wheel_stand',5.9,5.9,8.72,src='The Shipbuilder p. 125: the two foremost capstans are worked by worm and bevel gearing from the windlass engines')
def _():
    c=(0,2.95,0); at(); G,M,S='aft_gear','aft_buff','aft_steel'; gear('aft_tooth',(0,2.95,2.2965),'z',2.9,.24,60,.093,T3,cone=.45,ends=(0,0)); turn(G,[(2.25,1.8),(2.7,1.8),(2.9,1.92),(2.9,2.26)],c,n=30); turn(G,[(2.44,2.33),(2.28,2.33),(2.25,1.8)],c,n=30); arms(G,(0,2.95,2.),'z',.6,2.3,6,.8,.34,ph=.3); turn(G,[(.42,1.5),(.86,1.55),(.86,2.4),(.7,2.52),(.42,2.56)],c,n=14)
    turn(S,[(.42,1.2),(.42,8.72)],c,n=12); turn(M,[(.42,5.3),(.74,5.33),(.74,5.75),(.42,5.78)],c,n=12); nuts(S,(0,2.95,5.75),.58,6,.065,.09); turn(M,[(.42,7.55),(.86,7.6),(.93,8.3),(1.35,8.36),(1.35,8.72)],c,n=14); turn(M,[(1.45,0),(1.45,.18),(.92,.3),(.68,1.4),(.42,1.46)],c,n=14); nuts(S,(0,2.95,.18),1.27,6,.085,.1)
@far('capst_wheel_stand')
def _(): at(); turn('aft_gear',[(2.85,1.85),(2.9,2.25),(0,2.35)],(0,2.95,0),n=9); turn('aft_steel',[(.42,2.3),(.42,8.72)],(0,2.95,0),n=5)
# ---- the chain on its way down to the locker
def link(p,w,s):
    """one studded link at true size about p: 3 3/8 in bar, 20 1/4 in long, 12 1/8 in wide; w along the chain, s across it"""
    w,s=np.asarray(w,float),np.asarray(s,float); r,h,l=.1406,.365,.338; Q=[p+w*(e*(l+h*math.sin(t)))+s*(e*h*math.cos(t)) for e in(1,-1) for t in np.linspace(0,math.pi,6)]; loop('aft_chain',Q,np.cross(w,s),r,6); pipe('aft_chain',[p-s*.29,p-s*.1,p+s*.1,p+s*.29],[.13,.085,.085,.13],5,cap=False)
CP=(np.array((0,5.75,0.)),np.array((0,1.05,8.72)))
@piece('cable_pipe_stand',2.6,7.2,8.72,[(-1.,1.,4.2,6.9,0,8.7),(-1.,1.,2.4,4.3,2.5,8.7)],src='builder\'s plan: a chain pipe on each side leads down and forward through C Deck; links by the rule of the same firm, Hingley, for the Mauretania (six bars long, 3.6 wide); the sighting door is a guess')
def _():
    at(); a,b=CP; L=np.linalg.norm(b-a); w=(b-a)/L; M='aft_buff'; B=basis(w); ro,ri=.92,.84; B=np.array([[1.,0,0],np.cross(w,[1.,0,0]),w]); f=lambda r,t,s:a+B[0]*r*math.cos(t)+B[1]*r*math.sin(t)+w*s; s0,s1=2.5,6.0; m,o=.35,.92   # the door: from s0 to s1 up the pipe, o either side of m round it
    cut=lambda z:lambda r,t:(z-B[1][2]*r*math.sin(t))/w[2]; lo,hi=cut(.03),cut(8.69); q=lambda s,r,t:s(r,t) if callable(s) else s   # the ends are cut level with floor and ceiling
    G=lambda r,T,S,fl:grid(M,[[f(r,t,q(s,r,t))+O for s in S] for t in T],[[(t,q(s,r,t)/4) for s in S] for t in T],flip=fl); full=np.linspace(0,TAU,17); C=np.linspace(m+o,m-o+TAU,13)
    G(ro,full,(lo,s0),0); G(ro,full,(s1,hi),0); G(ro,C,(s0,s1),0); G(ri,full,(lo,s0),1); G(ri,full,(s1,hi),1); G(ri,C,(s0,s1),1)
    for e,h in((lo,1),(hi,-1)): V=[f(.9,t,e(.9,t))+(0,0,h*.075 if h>0 else -.03) for t in full[:-1]]; add('aft_dark',V,[tuple(range(16))[::h]],[[(0,0)]*16])
    for t in(m-o,m+o): pipe(M,[f(.9,t,s0-.03),f(.9,t,s1+.03)],.075,5)
    for s in(s0,s1): pipe(M,[f(.9,t,s) for t in np.linspace(m-o,m+o,6)],.075,5)
    for s in(1.4,7.6): turn(M,[(ro,-.1),(ro+.17,-.1),(ro+.17,.1),(ro,.1)],a+w*s,w,16)
    prism(M,[(-1.25,4.4),(1.25,4.4),(1.25,7.1),(-1.25,7.1)],0,.1); prism(M,[(-1.2,-.2),(1.2,-.2),(1.2,2.4),(-1.2,2.4)],8.6,8.72); [nut('aft_steel',(x,y,.1),.09,.1) for x in(-1.1,1.1) for y in(4.6,6.9)]
    for i in range(6): t=.5+(i%2)*math.pi/2; link(a+w*(1.75+1.125*i)-B[1]*.35,w,B[0]*math.cos(t)+B[1]*math.sin(t))
@far('cable_pipe_stand')
def _(): at(); a,b=CP; _tube('aft_buff',[a,b],.92,7); bx('aft_dark',.5,.97,3.2,4.4,2.4,4.6,skip='-x,-z,+z,-y')
@piece('windlass_pipes_stand',44.,14.5,8.,(),src='steam and exhaust to the windlass engines; their run is a guess')
def _():
    at()
    for r,x0,z0,y,z,x1 in((.21,5.15,5.75,13.05,7.55,19.4),(.31,5.15,5.2,13.95,7.45,18.4)):
        pipe('aft_lag',bend([(x0-.2,13.45,z0),(6.1,y,z0),(6.1,y,z),(x1,y,z),(x1,.08,z)],.7,3),r,8,cap=False); [turn('aft_buff',[(0,-.07),(r+.13,-.07),(r+.13,.07),(0,.07)],c,ax,9) for c,ax in(((12.,y,z),'x'),((x1,6.,z),'y'),((x1,.12,z),'y'))]; [bx('aft_white',c[0]-.05,c[0]+.05,c[1]-.05,c[1]+.05,z+r,8.0) for c in((9.,y),(15.5,y),(x1,9.),(x1,3.))]
# ---- the drum of the centre anchor's hawser
ZD,YD=3.65,12.
@piece('hawser_drum_stand',12.,18.5,8.72,[(-5.6,5.6,YD-3.5,YD+3.5,0,7.1),(-5.,-4.2,YD+3.4,YD+6.4,0,2.2),(4.2,5.,YD+3.4,YD+6.4,0,2.2),(2.4,3.3,-.6,YD-3.4,0,1.9),(-3.4,-2.6,YD-4.1,YD-3.4,0,4.4)],src='The Shipbuilder p. 125: large grooved drum right forward on the shelter deck, driven through worm gear by one of the windlass engines, for 175 fathoms of 9 1/2 in wire; place from the C Deck plate, size between the plate, the builder\'s plan and what 1,050 ft of rope takes up')
def _():
    at(); M,G,S='aft_buff','aft_gear','aft_steel'; c=(0,YD,ZD); prism('aft_plate',[(-6.,7.7),(-5.6,7.3),(5.6,7.3),(6.,7.7),(6.,18.0),(5.6,18.4),(-5.6,18.4),(-6.,18.)],0,.03); loop('aft_plate',[(-6.,7.7,.04),(-5.6,7.3,.04),(5.6,7.3,.04),(6.,7.7,.04),(6.,18.,.04),(5.6,18.4,.04),(-5.6,18.4,.04),(-6.,18.,.04)],(0,0,1),.07,5)
    # wire: nineteen turns of the third layer, five of a fourth on top at the starboard end
    rw,p=.126,.2578; X=[(-2.32+p*k,2.88) for k in range(14)]+[(-2.32+p*(k+.5),3.10) for k in range(13,18)]+[(2.33,2.93)]; q=[]; v=[]
    for k,(x,rc) in enumerate(X): e=x-p/2 if not k else (x+X[k-1][0])/2; q+=[(rc if not k else min(rc,X[k-1][1]+.05),e),(rc+.111,x-.076),(rc+.111,x+.076)]; v+=[k/2,k/2+.14,k/2+.36]
    turn('aft_wire',q+[(X[-1][1],X[-1][0]+p/2)],c,'x',30,uv=lambda t,k:(t*11/TAU,(v+[len(X)/2])[k]))   # every turn a round of its own, sharp valleys between
    pipe('aft_wire',[(1.02,YD+math.sin(t)*3.1,ZD+math.cos(t)*3.1) for t in(-.5,-.25,0)]+[(1.02,YD+1.,ZD+3.12),(1.0,YD+3.,ZD+3.9),(1.0,YD+4.2,ZD+4.62),(1.,YD+4.6,8.72)],rw,7); turn(M,[(.24,8.1),(.3,8.4),(.62,8.5),(.62,8.72)],(1.,YD+4.55,0),n=12)
    for s in(-1,1):
        P=[(2.3,2.46),(3.42,2.46),(3.42,2.6),(.7,2.6)]; turn(M,[(r,s*h) for r,h in(P if s>0 else P[::-1])],c,'x',34); arms(M,(s*2.67,YD,ZD),'x',.7,3.3,8,.15,.14,ph=.39,taper=1.); e=sorted((s*2.6,s*3.35)); turn(M,[(.7,e[0]),(.7,e[1])],c,'x',14)
        x=s*4.6; prism(M,[(YD-3.,.03),(YD+3.,.03),(YD+3.,.3),(YD+.75,3.),(YD-.75,3.),(YD-3.,.3)],x-.28,x+.28,'x'); bearing(M,(x,YD,ZD),'x',.36,1.05,3.0); cup((x,YD,ZD+.55),.2); prism('aft_dark',[(YD-1.25,.45),(YD+1.25,.45),(YD+.42,2.35),(YD-.42,2.35)],x-.285,x+.285,'x'); [nut(S,(x+o*.2*0,YD+y,.3),.1,.13) for o in(1,) for y in(-2.75,2.75)]
        bar(M,[[(x-.17,YD+.5,3.35),(x+.17,YD+.5,3.35),(x+.17,YD+.4,2.85),(x-.17,YD+.4,2.85)],[(x-.17,YD+6.2,.75),(x+.17,YD+6.2,.75),(x+.17,YD+6.2,.2),(x-.17,YD+6.2,.2)]]); bx(M,x-.35,x+.35,YD+5.9,YD+6.4,.03,.85)
    turn(S,[(0,-5.35),(.36,-5.35),(.36,5.35),(0,5.35)],c,'x',12)
    # worm wheel, worm and the shaft from the starboard engine
    w=(XC+.02,YD,ZD); gear('aft_bronze',w,'x',1.96,.15,44,.38,T3,rb=1.66,seg=26); turn(G,[(1.68,.17),(1.45,.17),(1.45,-.17),(1.68,-.17)],w,'x',26); arms(G,w,'x',.5,1.5,6,.5,.26); turn(G,[(.36,-.26),(.72,-.26),(.72,.3),(.36,.3)],w,'x',14)
    worm('aft_tooth',(XC,YD,1.38),'y',1.3,.28,.42,3); bx(M,2.72,3.5,YD-1.7,YD+1.7,.03,.4,skip='-z'); [bearing(M,(XC+.12,YD+y,1.38),'y',.2,.42,.4) for y in(-1.15,1.15)]; pipe(S,[(XC,-.35,1.4),(XC,YD+1.5,1.38)],.17,9); turn(G,[(0,-.4),(.42,-.4),(.42,.2),(0,.2)],(XC,-.1,1.4),'y',11); bearing(M,(XC,4.0,1.4),'y',.18,.45,.35); bx('aft_buffd',XC-.6,XC+.6,3.6,4.4,0,.35,skip='-z')
    # band brake on the port side
    turn(M,[(.36,-3.5),(.74,-3.5),(.74,-3.3),(2.2,-3.3),(2.2,-2.62)],c,'x',30); arc=(-.35,5.35); turn(S,[(2.255,-3.24),(2.255,-2.78)],c,'x',26,arc=arc); turn(S,[(2.21,-3.24),(2.255,-3.24)][::-1],c,'x',26,arc=arc)
    g=lambda t,r:(-3.01,YD+r*math.cos(t),ZD+r*math.sin(t)); [bx(S,-3.2,-2.82,g(t,2.36)[1]-.1,g(t,2.36)[1]+.1,g(t,2.36)[2]-.14,g(t,2.36)[2]+.14) for t in arc]; pipe(S,[(-3.01,YD-3.75,2.6),(-3.01,YD-3.75,4.3)],.06,7); turn(M,[(.4,.03),(.4,.2),(.2,.35),(.15,2.5),(.26,2.6),(.26,2.75),(0,2.75)],(-3.01,YD-3.75,0),n=10); wheel('aft_brass',(-3.01,YD-3.75,4.2),'z',.55,.045,4); pipe(S,[(-3.01,YD-3.75,2.3),(-3.01,YD+2.2,2.6)],.05,6)
@far('hawser_drum_stand')
def _():
    at(); c=(0,YD,ZD); turn('aft_wire',[(2.95,-2.45),(2.95,2.45)],c,'x',9); [turn('aft_buff',[(0,s*2.53-.08),(3.4,s*2.53-.08),(3.4,s*2.53+.08),(0,s*2.53+.08)],c,'x',9) for s in(-1,1)]; [prism('aft_buff',[(YD-3.,0),(YD+3.,0),(YD+.7,4.2),(YD-.7,4.2)],s*4.6-.4,s*4.6+.4,'x') for s in(-1,1)]; turn('aft_steel',[(.36,-5.3),(.36,5.3)],c,'x',5)
@piece('bollards_stand',6.3,2.5,3.25,[(-3.,3.,.1,2.4,0,3.2)],src='builder\'s plan: a pair of bollards on C Deck at each side of the windlass; posts 18 in across')
def _():
    at(0,1.25); M='aft_iron'; prism(M,[(-3.1,-.8),(-2.7,-1.2),(2.7,-1.2),(3.1,-.8),(3.1,.8),(2.7,1.2),(-2.7,1.2),(-3.1,.8)],0,.2)
    for x in(-1.75,1.75): turn(M,[(1.02,.2),(1.02,.32),(.8,.48),(.75,1.),(.75,2.55),(.92,2.7),(.92,3.02),(.72,3.2),(0,3.22)],(x,0,0),n=18); nuts('aft_steel',(x,0,.32),.92,6,.06,.05)
    [nut('aft_steel',(x,y,.2),.09,.11) for x in(-2.75,0,2.75) for y in(-1.,1.)]
@far('bollards_stand')
def _(): at(0,1.25); bx('aft_iron',-3.,3.,-1.1,1.1,0,.2,skip='-z'); [turn('aft_iron',[(.75,.2),(.75,2.6),(.9,3.),(0,3.2)],(x,0,0),n=7) for x in(-1.75,1.75)]
@piece('crane_post_stand',2.8,2.8,8.72,[(-1.1,1.1,.3,2.5,0,8.7)],src='C Deck plate and builder\'s plan: the post of the anchor crane comes down to C Deck; form a guess')
def _():
    at(0,1.4); M='aft_white'; prism(M,[(-1.3,-1.3),(1.3,-1.3),(1.3,1.3),(-1.3,1.3)],0,.12); turn(M,[(1.15,.12),(1.15,.26),(.8,.34),(.75,.6),(.72,8.1),(.95,8.2),(.95,8.45),(1.25,8.5),(1.25,8.72)],n=18); nuts('aft_steel',(0,0,.26),1.,8,.09,.11); [bx(M,x0,x1,y0,y1,.12,1.5) for x0,x1,y0,y1 in((-1.1,-.7,-.05,.05),(.7,1.1,-.05,.05),(-.05,.05,-1.1,-.7),(-.05,.05,.7,1.1))]
@piece('thermotank_stand',4.,6.6,8.72,[(-1.7,1.7,.2,6.6,0,6.5)],src='C Deck plate: a round vessel with a casing beside the starboard capstan engine, read by a modern draughtsman as a thermotank; form a guess')
def _():
    at(0,4.9); W='aft_lag'; turn(W,[(0,.5),(1.6,.5),(1.6,5.5),(1.25,5.95),(.62,6.15)],n=20); turn('aft_white',[(.62,6.1),(.62,8.72)],n=14); [turn('aft_brass',[(1.615,z-.05),(1.615,z+.05)],n=20) for z in(.9,3.,5.1)]; [bx('aft_iron',x-.13,x+.13,y-.13,y+.13,0,.55) for x in(-1.,1.) for y in(-1.,1.)]
    turn('aft_white',[(0,-.5),(1.15,-.5),(1.15,.5),(0,.5)],(0,-3.2,1.75),'x',18); bx('aft_white',-.5,.5,-3.1,-1.3,2.1,2.9); turn('aft_iron',[(0,.5),(.52,.5),(.52,1.3),(.4,1.42),(0,1.42)],(0,-3.2,1.75),'x',12); bx('aft_iron',-.6,1.5,-3.8,-2.6,0,.62,skip='-z'); [pipe('aft_copper',bend([(x,1.35,1.2+h),(x,1.75,1.2+h),(x,1.75,8.72)],.2,2),.06,6) for x,h in((-.3,0),(.1,.5))]; wheel('aft_brass',(-.3,1.75,2.4),'y',.16,.02,3,9)
@far('thermotank_stand')
def _(): at(0,4.9); turn('aft_lag',[(1.6,.4),(1.6,5.6),(.6,6.1),(.6,8.72)],n=7); bx('aft_white',-.5,.5,-4.3,-1.3,.6,2.9)
# ---- the bulkhead between windlass and drum
BW=(-18.05,17.9); BD=((-10.4,-7.9),(8.3,10.8))
@piece('aft_bulk_stand',36.2,.6,8.72,[(BW[0],BD[0][0],.2,.4,0,8.7),(BD[0][1],BD[1][0],.2,.4,0,8.7),(BD[1][1],BW[1],.2,.4,0,8.7)],src='C Deck plate and builder\'s plan: a line from side to side here, with the deck planks stopping short of it on both sides; the doorways are a guess, neither plan shows one')
def _():
    at(0,.3); W='aft_white'; t=.035; z=6.5; H=8.72; E=[BW[0]]+[v for q in BD for v in q]+[BW[1]]
    for x0,x1 in zip(E[::2],E[1::2]): bx(W,x0,x1,-t,t,0,H,skip='-z,+z'); bx('aft_buffd',x0,x1,-.14,.14,0,.16,skip='-z')
    [bx(W,x-.035,x+.035,t,.27,0,H,skip='-z,+z,-y') for x in np.arange(-17.,17.8,2.5) if not any(a-.2<x<b+.2 for a,b in BD) and abs(x-XC)>.6]
    for (a,b),s in zip(BD,(-1,1)):   # the doors stand open against the forward side
        bx(W,a,b,-t,t,z,H,skip='-z,+z'); [bx(W,x-.09,x+.09,-.1,.1,0,z+.09) for x in(a,b)]; bx(W,a,b,-.1,.1,z-.09,z+.09); e=a if s<0 else b; f=lambda u,v:sorted((e-s*u,e-s*v))
        bx(W,*f(-.02,.05),.12,2.5,.1,z-.12); [bx('aft_iron',*f(.05,.09),.2,2.4,h-.1,h+.1) for h in(1.2,5.2)]; pipe('aft_brass',[(e-s*.05,2.25,3.4),(e-s*.2,2.25,3.4),(e-s*.2,1.95,3.4)],.03,5)
    turn(W,[(.18,-.16),(.52,-.16),(.52,.16),(.18,.16)],(XC,0,1.4),'y',14); nuts('aft_steel',(XC,-.16,1.4),.4,6,.05,.06,(0,-1,0))
@far('aft_bulk_stand')
def _():
    at(0,.3); E=[BW[0]]+[v for q in BD for v in q]+[BW[1]]; [bx('aft_white',x0,x1,-.05,.05,0,8.72,skip='-z,+z') for x0,x1 in zip(E[::2],E[1::2])]; [bx('aft_white',a,b,-.05,.05,6.5,8.72,skip='+z') for a,b in BD]
@far('steer_sky_stand')
def _():
    at(); X,D,c,g=5.9,5.5,2.1,.8; [bx('aft_white',*a,-.16,c) for a in((-X,X,0,.09),(-X,X,D-.09,D),(-X,-X+.09,.09,D-.09),(X-.09,X,.09,D-.09))]; [quad('aft_sky',[(-s*X,y,c),(s*X,y,c),(s*X,D/2,c+g),(-s*X,D/2,c+g)],[(0,0)]*4) for s,y in((1,0),(-1,D))]
@far('aft_shaft_stand')
def _(): at(0,.65); turn('aft_steel',[(.21,-2.),(.21,2.)],(0,0,1.9),'x',5); bx('aft_buff',-.25,.25,-.45,.45,0,2.3,skip='-z')
@far('steer_sheave_stand')
def _(): at(-.4,1.2); turn('aft_gear',[(.7,.3),(.7,.74),(0,.74)],n=8); turn('aft_wire',[(.72,0),(.72,.55),(0,.55)],(1.65,.1,0),n=7)
@far('windlass_pipes_stand')
def _(): at(); [pipe('aft_lag',[(5,13.45,z0),(6.1,y,z0),(6.1,y,z),(x1,y,z),(x1,.08,z)],r,5,cap=False) for r,z0,y,z,x1 in((.21,5.75,13.05,7.55,19.4),(.31,5.2,13.95,7.45,18.4))]
@far('crane_post_stand')
def _(): at(0,1.4); turn('aft_white',[(.75,0),(.72,8.72)],n=8)
