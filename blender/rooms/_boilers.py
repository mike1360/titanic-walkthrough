"""The six boiler rooms, all from this file; rooms/boiler6.py to boiler1.py only name the room.
After The Shipbuilder, Special Number 1911: Plate VI (elevation and plan of boiler rooms 1 and 2), Plate V (tank top, orlop, G and F Decks, traced in plans/T.json to F.json), Fig. 44 (cross section), Fig. 45 (the boilers at the works), Fig. 48 (ash hoist), Figs. 69 and 70 (telegraph and stoking indicators), text pages 44 to 49 and 64 to 66. The inquiries of 1912 for what stood where on the night (research/rooms/boilers.md).
X starboard, Y towards the bow, Z above the stokehold plates, in ship feet. True sizes from the plates up to the top of the boilers. The decks of the whole model lie 5 ft lower over the tank top than the real ones, so uptakes and casing ladders are that much shorter.
Tools and fittings come from engine.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
BZ,BR,BL,H2=8.1,7.875,8.05,10.05   # boiler: centre over the plates, radius of the plate and of the lagging, half length
TALL=5.3   # openings into the emptied bunker, higher than they were: the visitor stoops to 5.1 ft
FUR=((-4.14,4.72),(0.,2.62),(4.14,4.72)); PX=9.8; ZG,ZF,ZE,ZT=20.,24.6,31.6,60.; GAL,WAY,P1,P2,LAND=11.6,13.2,19.4,25.2,32.   # furnaces; watertight passage; undersides of the decks; gratings
flat=lambda y,a,b:[(y[0],a,b),(y[1],a,b)]
ROOM={6:dict(y=(62.5,117.65),ba=70.95,bf=108.3,ym=89.4,LE=1,door=79.2,X=(-26.85,-8.9,8.9,26.85),gx=33.,hw=[(62.5,40.,42.6),(71,39.2,42.4),(82,38.,42.),(95,36.5,41.4),(107,35.5,40.8),(117.65,33.,40.2)],
              aft=(-28.3,-14.3,17.6,33.6),fwd=(-26.5,-14.,13.5,26.5),ej=(1,-21.6,27.),hoist=(1,-34.,(-34.9,-33.1),(69.,71.2)),valley=0.,duct=24.),
      5:dict(y=(4.9,62.5),ba=16.4,bf=53.8,ym=35.05,LE=-1,door=46.3,gx=37.7,hw=[(4.9,45.,46.),(20,43.7,45.2),(35,42.6,44.4),(50,41.5,43.6),(62.5,40.2,42.6)],aft=(-33.8,-16.4,-2.4,17.,34.),fwd=(-33.5,-18.,-2.2,18.5,33.5),ej=(1,-24.4,25.05)),
      4:dict(y=(-52.1,4.9),ba=-43.,bf=-5.3,ym=-23.65,LE=1,door=-35.7,gx=37.7,hw=flat((-60,10),45.5,46.1),aft=(-33.5,-18.,-2.4,18.,33.5),fwd=(-33.5,-16.4,-2.2,17.2,30.4),ej=(-1,-24.4,24.75),hoist=(-1,34.4,(33.7,35.1),(-5.8,-3.8))),
      3:dict(y=(-109.4,-52.1),ba=-100.3,bf=-61.45,ym=-79.85,LE=-1,door=-69.2,gx=37.7,hw=flat((-110,-50),46.,46.2),aft=(-30.9,-16.4,-2.4,17.,33.5),fwd=(-33.5,-18.,-2.2,18.5,33.5),ej=(1,-24.4,25.05),hoist=(1,-35.5,(-36.4,-34.6),(-102.45,-100.25))),
      2:dict(y=(-169.55,-109.4),ba=-160.65,bf=-122.6,ym=-141.5,LE=1,door=-151.3,gx=37.7,hw=flat((-170,-109),46.,46.2),aft=(-33.5,-25.4,-2.4,17.,30.6),fwd=(-33.5,-18.,-2.2,18.5,33.5),ej=(1,-17.7,25.4),hoist=(1,34.5,(33.7,35.3),(-162.9,-160.7))),
      1:dict(y=(-205.3,-169.55),ba=None,bf=-182.6,ym=-196.37,LE=-1,door=-184.8,gx=37.7,hw=flat((-206,-169),45.2,46.),aft=(),fwd=(-33.5,-18.,-2.2,18.5,33.5),ej=None)}
rs=np.random.default_rng(14); UPZ=(0,0,1.); K={}   # K: the room being built
def hw(y,z=0.):
    a=K['hw']; t=np.interp(y,a[:,0],a[:,1]); u=np.interp(y,a[:,0],a[:,2]); return float(t+(u-t)*min(1.,max(0.,z/20.)))
# ---------------- which way a repeated piece faces, for the vote of the eyes in the kit (it takes +y for the front)
import kit as KIT
FACE=dict(bfront='-y',fdS='-y',fdO='-y',kil='+x',tele='+x',phone='+x',irons='+x',wtleaf='+x',bshell='all',stan='all',barrow='all',lumps='all',bucket='all',shovel='all'); _lk,_op=KIT.looks,KIT.orient_piece
def looks_(g,lo,hi):
    f=FACE.get(g[2:].rstrip('~')); A,B,C=_lk(g,lo,hi)
    if f=='+x': i=[1,0,2]; return [(y,x,z) for x,y,z in _lk(g,lo[i],hi[i])[0]],B,C
    back=[(x,float(lo[1]+hi[1])-y,z) for x,y,z in A]; return (back if f=='-y' else A+back if f=='all' else A),B,C
def orient_(g):
    sv=[(a,i,a['f'][i],a['uv'][i]) for k,a in ACC.items() if k[0]==g for i in range(len(a['f'])) if a['c'][i] in KEEP]; _op(g)
    for a,i,f,u in sv: a['f'][i]=f; a['uv'][i]=u   # what was drawn with a known front keeps it
KIT.looks=looks_; KIT.orient_piece=orient_
def firstnuts():
    """the first of each kind of nut lends its light to all: take one that stands in front of a lamp"""
    L=np.array([[float(v) for v in l[1:4]] for l in LIGHTS])
    for n,P in INST.items():
        if not n.startswith('nut'): continue
        def key(p,k=n[4]):
            v=L-np.array(p[:3]); d=np.linalg.norm(v,axis=1); a=math.radians(p[3]); x=dict(u=(0,0,1.),d=(0,0,-1.),h=(math.cos(a),math.sin(a),0))[k]; return float((np.where(d<2.2,99.,d)/np.clip(v@np.array(x)/d,.05,1)).min())
        P.sort(key=key)
# ---------------- plates that know which way they face
def W(m,F,u0,u1,v0,v1,holes=(),sc=(10.,24.6),mx=17.,off=(0.,0.),d=0.):
    """flat wall, floor or ceiling facing along +d of F, in pieces of at most mx feet, with holes (u0,u1,v0,v1)"""
    def cut(a,b,q):
        s=sorted({a,b,*[min(max(x,a),b) for x in q]}); o=[]
        for p,r in zip(s,s[1:]): k=max(1,math.ceil((r-p)/mx)); o+=[p+(r-p)*i/k for i in range(k)]
        return o+[b]
    us=cut(u0,u1,[x for h in holes for x in h[:2]]); vs=cut(v0,v1,[x for h in holes for x in h[2:]]); o=V(*F(u0,v0,d)); k=np.dot(np.cross(V(*F(u0+.1,v0,d))-o,V(*F(u0,v0+.1,d))-o),V(*F(u0,v0,d+.1))-o)>0
    for a,b in zip(us,us[1:]):
        for c,e in zip(vs,vs[1:]):
            if b-a<1e-4 or e-c<1e-4 or any(h[0]<(a+b)/2<h[1] and h[2]<(c+e)/2<h[3] for h in holes): continue
            q=[(a,c),(b,c),(b,e),(a,e)]; q=q if k else q[::-1]; KEEP.add(CID[0]); add(m,[F(*p,d) for p in q],[(0,1,2,3)],[[(p[0]/sc[0]+off[0],p[1]/sc[1]+off[1]) for p in q]])
FLR=lambda z:lambda u,v,d:(u,v,z+d)
CEI=lambda z:lambda u,v,d:(u,v,z-d)
def lining(m,F,a,b,c,e,d0,d1,on='lrt'):
    d0,d1=sorted((d0,d1)); 'l' in on and W(m,lambda p,q,r:F(a+r,p,q),c,e,d0,d1); 'r' in on and W(m,lambda p,q,r:F(b-r,p,q),c,e,d0,d1); 't' in on and W(m,lambda p,q,r:F(p,e-r,q),a,b,d0,d1); 'b' in on and W(m,lambda p,q,r:F(p,c+r,q),a,b,d0,d1)
def holed(m,F,P,H,d,sc=5.):
    """flat plate with outline P and holes H, facing along +d of F"""
    from mathutils.geometry import tessellate_polygon
    A=[P]+H; Q=[p for a in A for p in a]; T=tessellate_polygon([[Vector((*p,0)) for p in a] for a in A]); o=V(*F(0,0,d)); k=np.dot(np.cross(V(*F(1,0,d))-o,V(*F(0,1,d))-o),V(*F(0,0,d+1))-o)>0; f=[]
    for a,b,c in T: s=(Q[b][0]-Q[a][0])*(Q[c][1]-Q[a][1])-(Q[b][1]-Q[a][1])*(Q[c][0]-Q[a][0]); abs(s)>1e-6 and f.append((a,b,c) if (s>0)==k else (a,c,b))
    KEEP.add(CID[0]); add(m,[F(*q,d) for q in Q],f,[[(Q[i][0]/sc,Q[i][1]/sc) for i in t] for t in f])
def duct(m,S,caps=(0,0),sc=4.):
    """skin over loops of points, turned the right way round by itself"""
    S=np.asarray(S,float); c=S.mean(1); n=sum(np.cross(p-c[0],q-c[0]) for p,q in zip(S[0],np.roll(S[0],-1,0))); loft(m,S if n@(c[1]-c[0])>0 else S[:,::-1],caps=caps,sc=sc)
def gridto(m,P,U,n):
    P=np.asarray(P,float); N_=np.cross(P[1:,:-1]-P[:-1,:-1],P[:-1,1:]-P[:-1,:-1]).sum((0,1)); KEEP.add(CID[0]); grid(m,P,U,flip=bool(N_@np.asarray(n,float)<0))
def rv(m,F,pts,r=.07,d=0.,fine=False):
    """snap-head rivets, five faces each; fine ones, for the eye close by, are rounded"""
    pts=list(pts)
    if LO[0] or not pts: return
    u,v=pts[0]; o=V(*F(u,v,d)); k=np.dot(np.cross(V(*F(u+.05,v,d))-o,V(*F(u,v+.05,d))-o),V(*F(u,v,d+.05))-o)>0; P=[];f=[]
    for u,v in pts: b=len(P); P+=[F(u+r*math.cos(a),v+r*math.sin(a),d) for a in np.arange(5)*2*PI/5]+[F(u,v,d+r*.62)]; f+=[(b+i,b+(i+1)%5,b+5) if k else (b+(i+1)%5,b+i,b+5) for i in range(5)]
    if fine:
        P=[];f=[]
        for u,v in pts:
            b=len(P); P+=[F(u+q*r*math.cos(a),v+q*r*math.sin(a),d+h*r) for q,h in((1.,0.),(.72,.5)) for a in np.arange(6)*PI/3]+[F(u,v,d+r*.68)]; g=[(b+i,b+(i+1)%6,b+6+(i+1)%6) for i in range(6)]+[(b+i,b+6+(i+1)%6,b+6+i) for i in range(6)]+[(b+6+i,b+6+(i+1)%6,b+12) for i in range(6)]; f+=g if k else [t[::-1] for t in g]
    KEEP.add(CID[0]); add(m,P,f,[[(0,0)]*3]*len(f))
def heap(cx,cy,rx,ry,h,n=18,m='coal'):
    t=np.linspace(-1,1,n); a,b=np.meshgrid(t,t,indexing='ij'); q=np.hypot(a,b); k=np.clip(1-q**1.25,0,1); r1,r2=rs.random((2,n,n)); P=np.zeros((n,n,3)); P[...,0]=cx+a*rx*1.4+(r1-.5)*.13*rx; P[...,1]=cy+b*ry*1.4+(r2-.5)*.13*ry; P[...,2]=h*k*(.94+.06*np.sin(a*7+cx)*np.cos(b*6+cy))+np.where(k>0,.16*r2*np.minimum(1,k*4),-.08)-.02; gridto(m,P,P[...,:2]/2.2,UPZ)
# ---------------- one boiler: shell and mountings, furnace front, furnace door shut and open
def p_shell(h=H2):
    """lagged shell on its saddles, bare plate with two rows of rivets at the ends; stop valve, safety valves and manhole on top"""
    ax=(0,1.,0); c=(0,0,BZ); a=h-1.2; T=lambda u,v,d:((BR+d)*math.cos(u/BR),v,BZ+(BR+d)*math.sin(u/BR))
    turn('lag',[(7.86,-a),(BL,-a),(BL,a),(7.86,a)],c,ax,44,sc=(6.,6.)); turn('shell',[(7.5,-h+.5),(BR,-h+.5),(BR,-a),(BR,a),(BR,h-.5),(7.5,h-.5)],c,ax,44,sc=(6.,6.)); LO[0] or [turn('band',[(BL,t-.09),(BL+.03,t-.09),(BL+.03,t+.09),(BL,t+.09)],c,ax,44) for t in np.linspace(-a+.1,a-.1,5)]
    if h<9: turn('iron',[(BR,-.62),(BR+.03,-.34),(BR-.06,-.1),(BR-.32,.08),(BR-.72,.14),(0,.14)],(0,-h,BZ),(0,-1.,0),44,sc=(5.,5.)); [nut('nut',(x,-h-.14,z),(0,-1.,0),.19,.26,False) for x in np.arange(-6.2,6.3,1.24) for z in np.arange(BZ-6.2,BZ+6.3,1.24) if math.hypot(x,z-BZ)<6.7]
    for s in(1,-1):
        for o,t in((0,h-1.04),(.5,h-.76)): rv('bolt',T,[(2*PI*BR*(k+o)/54,s*t) for k in range(54)],.105,0.,True)
    for y in((-6.75,-.75,4.75,8.05) if h>9 else (-3.4,2.4)):
        for s in(1,-1): ext('iron',[(1.2,0),(6.1,0),(5.9,2.62),(5.,1.82),(4.,1.12),(2.6,.5),(1.2,.15)],lambda u,v,d,s=s,y=y:(s*u,y+d,v),-.2,.2); LO[0] or bx('iron',*sorted((s*1.,s*6.4)),y-.55,y+.55,0,.12)
    if LO[0]: return bx('iron',-.6,.6,-.9,.3,15.9,18.)
    y=4.6 if h>9 else 3.; disc('iron',(0,y,16.0),UPZ,1.0,.28,18,.05); ringof('nut',(0,y,16.28),UPZ,.82,10,.075,stud=False); [pipe('iron',[(x,y,16.25),(x,y,16.5),(x+.25,y,16.62)],.05,5) for x in(-.2,)]
    y=-.7; turn('cast',[(0,0),(.78,0),(.78,.16),(.5,.2),(.46,.75),(.62,.95),(.66,1.25),(.5,1.5),(.66,1.54),(.66,1.72),(.26,1.84),(.2,2.25),(0,2.25)],(0,y,15.95),seg=16); ringof('nut',(0,y,16.11),UPZ,.65,8,.07,stud=False); ringof('nut',(0,y,17.67),UPZ,.56,8,.06,stud=False); pipe('steel',[(0,y,18.1),(0,y,19.0)],.07,6); handwheel('red',(0,y,18.85),UPZ,.62,4)
    y=-3.6; pad('cast',rr(-1.0,1.0,-.42,.42,.2),lambda u,v,d:(u,y+v,15.9+d),0,.62,.06)
    for x in(-.55,.55): turn('cast',[(.36,.6),(.36,.95),(.44,1.0),(.44,1.35),(.3,1.45),(.27,2.3),(.34,2.36),(.34,2.5),(.12,2.6),(0,2.62)],(x,y,15.9),seg=12); pipe('steel',[(x,y,18.5),(x,y,18.8)],.05,5); pipe('steel',[(x-.0,y,18.72),(x*2.4,y+.4,18.72)],.04,5)
    [pipe('iron',[(x,t,16.0),(x,t,16.35),(x+.28,t,16.45),(x+.28,t,16.05)],.07,5) for x,t in((-.14,h-2.),(-.14,-h+2.))]
SBZ=[5.3,11.3,16.5]; dp=lambda z:float(np.interp(z,SBZ,[1.25,2.5,2.5]))
def p_front(lit=True):
    """end of the boiler, looking out along -y: flanged plate, stays, smokebox with its doors, three furnaces, hand holes, water gauges"""
    F=lambda u,v,d:(u,-d,v); O=(0,-1.,0); turn('iron',[(BR,-.62),(BR+.03,-.34),(BR-.06,-.1),(BR-.22,.06),(BR-.48,.14)],(0,0,BZ),O,44,sc=(5.,5.)); holed('iron',F,[((BR-.48)*math.cos(t),BZ+(BR-.48)*math.sin(t)) for t in np.arange(44)*2*PI/44],[[(fx+1.88*math.cos(t),fz+1.88*math.sin(t)) for t in np.arange(28)*2*PI/28] for fx,fz in FUR],.14)
    turn('pit',[(BR-.10,-.60),(BR-.25,-4.6),(0,-4.6)],(0,0,BZ),O,22)
    w=lambda z:float(np.interp(z,[6.95,7.3,11.2,13.3,14.4,16.5],[5.65,5.95,5.95,5.25,4.62,4.62])); S=lambda u,v,d:F(u,v,dp(v)+d)
    duct('smk',[[F(-w(z),z,.0),F(w(z),z,.0),F(w(z),z,dp(z)),F(-w(z),z,dp(z))] for z in(6.95,7.3,11.2,13.3,14.4,16.5)],(1,0)); duct('smk',[[F(-1.72,z,.1),F(1.72,z,.1),F(1.72,z,dp(z)),F(-1.72,z,dp(z))] for z in(5.3,6.98)],(1,0))
    for a,b,c in((-5.7,-2.02,7.2),(-1.88,1.88,7.2),(2.02,5.7,7.2)):
        pad('smk',rr(a,b,c,11.1,.16,2),S,0,.12,.03); m=(a+b)/2
        if LO[0]: continue
        for v in(8.0,10.3): pad('iron',rr(a+.12,b-.12,v-.13,v+.13,.05,2),S,.12,.21,.02)
        [nut('nut',S(u,v,.12),(0,-1,.2),.085,.09,False) for u,v in[(u,c+.17) for u in np.linspace(a+.3,b-.3,4)]+[(u,10.93) for u in np.linspace(a+.3,b-.3,4)]]; pipe('steel',[S(m-.55,9.15,.12),S(m-.55,9.15,.42),S(m+.55,9.15,.42),S(m+.55,9.15,.12)],.05,5,bend=.12,nb=2)
    pad('smk',rr(-1.55,1.55,5.45,6.8,.12,2),S,0,.1,.03); [pad('smk',rr(a,b,11.5,13.1,.12,2),S,0,.08,.02) for a,b in((-4.9,-1.8),(-1.6,1.6),(1.8,4.9))]; ext('iron',R(-4.85,4.85,16.38,16.62),F,-.05,2.72)
    if not LO[0]:
        rv('bolt',S,[(q*(w(z)-.13),z) for q in(1,-1) for z in np.arange(7.35,16.3,.52)]+[(u,z) for u in np.arange(-5.4,5.5,.54) for z in(11.3,)]+[(u,v) for u in np.arange(-1.62,1.7,.36) for v in(5.38,6.87)],.055,0.,True)
        for j,z in enumerate((15.0,14.35,13.7,13.05,12.4,11.7)):
            for x in np.arange(-6.6+.58*(j%2),6.7,1.16):
                if math.hypot(x,z-BZ)<6.95 and abs(x)>w(z)+.34: turn('iron',[(.29,.14),(.29,.2),(0,.22)],F(x,z,0),O,6); nut('nut',F(x,z,.2),O,.19,.26,False)
        for x in(-6.75,6.75): nut('nut',F(x,6.6,.14),O,.2,.28,False)
    for fx,fz in FUR:
        c=F(fx,fz,0); turn('iron',[(1.88,.1),(2.18,.1),(2.18,.34),(2.05,.46),(1.88,.46),(1.88,.05)],c,O,28); q=lambda u,v,d,fx=fx,fz=fz:F(fx+u,fz+v,d); rv('bolt',q,[(2.04*math.cos(t),2.04*math.sin(t)) for t in np.arange(18)*PI/9],.075,.43,True)
        turn('pit',[(1.88,.1),(1.80,-.35),(1.88,-.7),(1.80,-1.05),(1.88,-1.4),(1.80,-1.75),(0,-2.6)],c,O,20); lit and gridto('emb',[[q(j*.5*math.sqrt(1.78**2-(-1.56+.27*i)**2)*.98,-1.56+.27*i,-.30-.68*i) for j in(-2,-1,0,1,2)] for i in range(4)],[[(.5+j*.25+.13*fx,i/3.) for j in(-2,-1,0,1,2)] for i in range(4)],(0,-1.,1.)); LO[0] or [ext('iron',R(u-.045,u+.045,-.62,-.40),q,-2.3,-.06,(0,1)) for u in np.arange(-1.6,1.7,.2)]
        arc=lambda a,b,n=9:[(1.9*math.cos(t),1.9*math.sin(t)) for t in np.linspace(a,b,n)]; t1=math.asin(.95/1.9); x1=.72; k=.30
        for P in(arc(t1,PI-t1,13),arc(PI-t1,PI+.21,6)+[(-x1,-.4),(-x1,.95)],[(x1,.95),(x1,-.4)]+arc(-.21,t1,6),[(-x1,-.4),(x1,-.4),(x1,-.12),(-x1,-.12)]): KEEP.add(CID[0]); add('cfront',[q(*p,k) for p in P],[tuple(range(len(P)))],[[(p[0]/4,p[1]/4) for p in P]])
        ext('cfront',R(-2.0,2.0,-.56,-.36),q,.1,.60); lining('mouth',q,-x1,x1,-.12,.95,-.1,k,'lrtb')
        if LO[0]: continue
        for s in(1,-1):
            for v in(-.2,1.1): pad('cfront',rr(min(s*1.5,s*2.12),max(s*1.5,s*2.12),v-.11,v+.11,.04,2),q,.3,.60,.03); nut('nut',q(s*1.95,v,.6),O,.08,.1)
        pipe('steel',[q(-.3,1.86,.40),q(-.3,2.02,.62),q(.3,2.02,.62),q(.3,1.86,.40)],.05,5,bend=.1,nb=2); [bx('iron',fx+u-.04,fx+u+.04,-.34,-.26,fz-1.62,fz-.56) for u in(-1.,0.,1.)]
    if LO[0]: return
    for s in(1,-1):   # hand hole covers low down between the furnaces, water gauge to starboard of the smokebox, steam gauge to port
        p=F(s*3.08,1.82,.14); D=PL(p,O,(1.,0,0)); pad('iron',ngon(.52,12),D,0,.12,.04); pad('iron',rr(-.62,.62,-.11,.11,.04,2),D,.12,.3,.03); nut('nut',D(0,0,.3),O,.13)
    x=6.42; pipe('brass',[F(x,8.0,.14),F(x,8.0,.5),F(x,11.2,.5),F(x-.1,11.2,.1)],.07,7,bend=.12,nb=2); [(turn('brass',[(0,-.14),(.13,-.14),(.13,.14),(0,.14)],F(x,z,.62),UPZ,8),pipe('brass',[F(x,z,.62),F(x+.34,z-.05,.7)],.035,5)) for z in(8.55,10.6)]; pipe('glassg',[F(x,8.68,.64),F(x,10.46,.64)],.055,8); [pipe('brass',[F(x+a,8.62,.74),F(x+a,10.5,.74)],.02,4) for a in(-.09,.09)]
    dial(F(-6.45,10.35,.42),O,.40,2,deep=.24); pipe('copper',[F(-6.45,9.9,.3),F(-6.45,9.3,.3),F(-6.45,9.1,.1)],.035,5)
def p_doorS(lit=True):
    """furnace door, shut: baffled plate on two hinge straps, latch bar, sight holes"""
    F=lambda u,v,d:(u,-d,v); O=(0,-1.,0); pad('iron',rr(-.84,.84,-.2,1.04,.13,2),F,.32,.47,.04)
    if LO[0]: return
    for v in(.08,.76): pad('steelw',rr(-1.36,.70,v-.07,v+.07,.03,2),F,.47,.54,.015); pipe('iron',[F(-1.26,v-.14,.52),F(-1.26,v+.14,.52)],.085,7)
    pipe('steel',[F(-1.26,-.24,.52),F(-1.26,1.1,.52)],.045,6); pad('steelw',rr(.62,1.22,.34,.50,.04,2),F,.47,.60,.02); pipe('steelw',[F(.95,.42,.6),F(.95,.42,.95),F(.95,.05,1.05)],.05,6,bend=.1,nb=2)
    if lit:
        for u in(-.42,-.14,.14,.42): poly('glow',F,[(u+.055*math.cos(a),.42+.055*math.sin(a)) for a in np.arange(7)*2*PI/7],.476)
def p_doorO(lit=True):
    """furnace door, thrown open; the fire behind it"""
    F=lambda u,v,d:(u,-d,v); O=(0,-1.,0); t=math.radians(112); ca,sa=math.cos(t),math.sin(t); H=lambda u,v,d:(-1.26+ca*u-sa*d,-(.52+sa*u+ca*d),v); pad('iron',rr(.42,2.1,-.2,1.04,.13,2),H,-.05,.10,.04); pad('hot' if lit else 'iron',rr(.58,1.94,-.06,.9,.1,2),H,-.22,-.05,.03); LO[0] or [KEEP.add(CID[0]) or poly('pit',H,[(u+.055*math.cos(t),v+.055*math.sin(t)) for t in (np.arange(6)*PI/3)[::-1]],-.222) for u in np.arange(.8,1.8,.22) for v in(.12,.42,.72)]
    if not LO[0]: [pad('steelw',rr(-.1,1.95,v-.07,v+.07,.03,2),H,.10,.17,.015) for v in(.08,.76)]; pipe('steel',[F(-1.26,-.24,.52),F(-1.26,1.1,.52)],.045,6); pipe('steelw',[H(2.2,.42,.1),H(2.2,.42,.5),H(2.2,.05,.62)],.05,6,bend=.1,nb=2)
    if lit: gridto('fire',[[F(u,-.16+.09*(j%2)+.07*j,.18-j*1.1) for j in range(5)] for u in(-1.6,-.6,.4,1.6)],[[(i/3.,j/4.) for j in range(5)] for i in range(4)],UPZ); turn('fire2',[(1.72,.12),(1.72,-4.2),(0,-4.3)],(0,0,0),O,14,-6,186,ref=(1.,0,0))
    else: turn('pit',[(1.72,.12),(1.72,-4.2),(0,-4.3)],(0,0,0),O,14,-6,186,ref=(1.,0,0))
# ---------------- fittings that hang on a bulkhead: the wall is at x=0, they face +x
def p_lamp():
    """well glass lamp in an iron guard"""
    turn('gfrm',[(0,.12),(.07,.1),(.09,0),(.19,-.05),(.24,-.14),(.24,-.24),(.17,-.25)][::-1],(0,0,0),seg=10); turn('bulb',[(0,-.74),(.1,-.70),(.155,-.58),(.165,-.42),(.155,-.24)],(0,0,0),seg=9)
    if LO[0]: return
    for k in range(3): a=PI*k/3+.3; c,s=math.cos(a),math.sin(a); pipe('gfrm',[(.225*c,.225*s,-.24),(.225*c,.225*s,-.62),(.1*c,.1*s,-.82),(-.1*c,-.1*s,-.82),(-.225*c,-.225*s,-.62),(-.225*c,-.225*s,-.24)],.014,4,cap=False)
    turn('gfrm',[(.212,-.51),(.238,-.51),(.238,-.47),(.212,-.47)],(0,0,0),seg=12)
def p_lampw(): pipe('gfrm',[(0,0,.32),(.62,0,.32),(.62,0,.05)],.05,6,bend=.16,nb=3); turn('gfrm',[(0,0),(.17,0),(.17,.06),(0,.08)],(0,0,.32),(1,0,0),10); b=GRP[0]; GRP[0]='x_l'; p_lamp(); GRP[0]=b; stamp('x_l',at=(.62,0,0),to=b,drop=True)
def p_kil():
    """Kilroy's stoking indicator (Fig. 70): drum with a printed face and a gong below"""
    X=(1.,0,0); turn('pale',[(0,.06),(.66,.06),(.70,.12),(.70,.24),(.64,.28),(.64,.62),(.70,.66),(.70,.78),(.60,.80),(.58,.74)],(0,0,0),X,20); bx('iron',0,.12,-.2,.2,-.95,.95)
    if LO[0]: return
    for a in np.arange(8)*PI/4+.2: c,s=math.cos(a),math.sin(a); obx('dark',(.45,.645*c,.645*s),((1.,0,0),(0,-s,c),(0,c,s)),(.10,.05,.006))
    turn('brass',[(0,0),(.1,.0),(.3,.1),(.36,.22),(.33,.22),(0,.08)],(.42,0,-1.02),(0,0,-1.),12); pipe('gfrm',[(.35,0,.66),(.35,0,.95),(.1,0,1.1),(.1,0,2.2)],.055,6,bend=.15,nb=2); turn('brass',[(0,0),(.1,0),(.1,.14),(0,.16)],(.35,0,.62),UPZ,8)
CELL=lambda k,row:(k/4+.012,(1-row)/2+.02,(k+1)/4-.012,(2-row)/2-.02)   # sheet of the telegraph: row 0 dark, row 1 lit
def p_tele():
    """boiler room telegraph (Fig. 69): cast case with four windows on each of two faces, so that it is read from both ends of the stokehold"""
    pad('pale',[(0,-.74),(.34,-.74),(1.06,-.02),(1.06,.02),(.34,.74),(0,.74)],lambda u,v,d:(u,v,d),0,3.86,.04); pad('pale',[(0,-.80),(.38,-.80),(1.14,0),(.38,.80),(0,.80)],lambda u,v,d:(u,v,3.86+d),0,.14,.04); pad('pale',rr(.02,.62,-.42,.42,.05,2),lambda u,v,d:(u,v,-.62+d),0,.62,.03)
    for s in(1,-1):
        d=unit((1.,s*1.,0)); e,u,n=face(d); c=V(.70,s*.38,0)
        for k in range(4):
            z=3.36-k*.94; q=lambda a,b,w:c+e*a+UPZ_*(z+b)+n*w; on=k==3; x0,y0,x1,y1=CELL(k,int(on)); KEEP.add(CID[0]); quad('teleon' if on else 'tele',[q(-.36,-.36,.02),q(.36,-.36,.02),q(.36,.36,.02),q(-.36,.36,.02)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
            if not LO[0]: [ext('pale',P,q,0,.09,(0,1)) for P in(R(-.45,.45,.36,.44),R(-.45,.45,-.44,-.36),R(-.45,-.36,-.36,.36),R(.36,.45,-.36,.36))]
    LO[0] or [pipe('gfrm',[(.32,y,-.62),(.32,y,-1.0),(.12,y,-1.2),(.12,y,-1.9)],.05,6,bend=.14,nb=2) for y in(-.22,0,.22)]; turn('brass',[(0,0),(.12,0),(.34,.12),(.4,.26),(.37,.26),(0,.1)],(.42,0,4.3),(0,0,-1.),12)
UPZ_=V(0,0,1.)
def p_phone():
    """loud speaking telephone in its case under a metal hood"""
    pad('pale',rr(-.42,.42,-.55,.55,.08),lambda u,v,d:(d,u,v),0,.36,.03); turn('brass',[(.1,0),(.1,.12),(.26,.34),(.24,.34),(.07,.13)],(.36,0,.12),(1.,0,.15),12); [pipe('brass',[(.3,s*.42,.3),(.42,s*.56,.1),(.5,s*.56,-.25)],.055,6,bend=.1,nb=2) for s in(1,-1)]; [turn('brass',[(0,0),(.13,0),(.16,.08),(0,.1)],(.5,s*.56,-.25),(0,0,-1.),8) for s in(1,-1)]
    gridto('lad',[[(1.05*math.sin(t)+.02,y,1.25*math.cos(t)+.1) for y in(-.85,.85)] for t in np.linspace(0,1.5,7)],[[(0,0)]*2]*7,(.6,0,1.)); gridto('lad',[[(1.03*math.sin(t)+.02,y,1.23*math.cos(t)+.1) for y in(-.85,.85)] for t in np.linspace(0,1.5,7)],[[(0,0)]*2]*7,(-.6,0,-1.)); handwheel('brass',(.36,.28,-.35),(1.,0,0),.12,2)
# ---------------- trimmers' and firemen's gear, standing on the plates round the origin
def p_barrow():
    T=[(-1.5,-1.15,2.3),(1.7,-1.15,2.3),(1.7,1.15,2.3),(-1.5,1.15,2.3)]; B=[(-.9,-.75,1.),(1.,-.75,1.),(1.,.75,1.),(-.9,.75,1.)]; duct('iron',[B,T],(1,0)); I=[(x*.96,y*.95,z) for x,y,z in T]; duct('iron',[I,[(x*.94,y*.92,z+.05) for x,y,z in B]]); LO[0] or [pipe('steelw',[T[i],T[(i+1)%4]],.055,5) for i in range(4)]
    for s in(1,-1): pipe('ash',[(2.05,s*.42,.72),(-1.2,s*.9,1.1),(-3.2,s*1.02,1.95)],.085,6); pipe('iron',[(-1.,s*.8,1.),(-1.15,s*.92,0)],.06,5)
    turn('iron',[(.60,-.10),(.70,-.10),(.70,.10),(.60,.10),(.60,-.10)],(2.1,0,.70),(0,1.,0),16); pipe('steel',[(2.1,-.42,.70),(2.1,.42,.70)],.06,6); LO[0] or [pipe('iron',[(2.1,0,.7),(2.1+.62*math.cos(t),0,.7+.62*math.sin(t))],.035,4) for t in np.arange(6)*PI/3]
    r=np.random.default_rng(3).random((9,8)); gridto('coal',[[(-1.42+3.04*i/8,-1.06+2.12*j/7,2.12+.85*math.sin(PI*i/8)*math.sin(PI*j/7)+.17*r[i,j]) for j in range(8)] for i in range(9)],[[(i*.17,j*.14) for j in range(8)] for i in range(9)],UPZ)
def p_lumps():
    r=np.random.default_rng(11)
    for k in range(6 if LO[0] else 15): a,d,q=r.uniform(0,6.28),1.5*math.sqrt(r.random()),r.uniform(.05,.17); c=CID[0]; ball('coal',(d*math.cos(a),d*math.sin(a),q*.5),(q*1.25,q*.85,q*.75),n=3,m=5); sure(c)
def p_shovel():
    """broad stoking shovel lying on the plates, blade towards +x"""
    pipe('ash',[(-2.1,0,.13),(.15,0,.10)],.06,6); pipe('ash',[(-2.12,-.26,.13),(-2.12,.26,.13)],.055,6); P=[[(.05+t*1.35,w*(.52 if t>.1 else .28),.05+abs(w)**2*.16+.05*t) for w in(-1,-.5,0,.5,1)] for t in(0,.2,.6,1.)]; gridto('steelw',P,[[(0,0)]*5]*4,UPZ); gridto('iron',[[(x,y,z-.03) for x,y,z in q] for q in P],[[(0,0)]*5]*4,(0,0,-1.))
def p_irons():
    """slice, pricker and rake leaning against a bulkhead at x=0"""
    for y,h,k in((-.55,9.4,0),(0,8.7,1),(.5,9.0,2)): pipe('steelw',[(1.5,y,.05),(.12,y+.12,h)],.055,6); pipe('steelw',[(.12,y+.12,h),(.06,y+.12,h+.3),(.06,y+.34,h+.34),(.10,y+.34,h+.05)],.05,5); k==0 and bx('steelw',1.36,1.7,y-.16,y+.16,.0,.06); k==2 and bx('steelw',1.42,1.56,y-.45,y+.45,.0,.3)
    pipe('iron',[(0,-1.,6.6),(.55,-1.,6.6),(.55,1.,6.6),(0,1.,6.6)],.05,5,bend=.12,nb=2)
def p_manhole():
    """cover of a manhole in the stokehold plates, with two lifting rings"""
    pad('steelw',rr(-1.12,1.12,-.86,.86,.22),lambda u,v,d:(u,v,d),0,.022,.02); pad('iron',rr(-1.,1.,-.74,.74,.16),lambda u,v,d:(u,v,d),.022,.05,.02); LO[0] or [(torus('steelw',(x,0,.075),(0,0,1.),.15,.025,12,4),nut('nut',(q,.0,.05),UPZ,.06,.03,False)) for x,q in((-.6,-.86),(.6,.86))]
def p_bucket(): turn('iron',[(0,0),(.55,0),(.70,1.45),(.74,1.45),(.74,1.5),(.68,1.5),(.54,.12),(0,.12)],(0,0,0),seg=14); disc('ash2',(0,0,.9),UPZ,.60,.12,12); LO[0] or pipe('steel',[(-.72,0,1.4),(-.5,0,2.0),(.5,0,2.0),(.72,0,1.4)],.03,5,bend=.4,nb=3)
def p_leaf():
    """leaf of a watertight door. Origin in the middle of its lower edge when shut, the bulkhead behind it at x=0, facing +x"""
    f=lambda u,v,d:(d,u,v); a,h=1.365,6.1; pad('leaf',rr(-a-.16,a+.16,0,h+.33,.08),f,.26,.42,.03); [pad('leaf',rr(-a+.02,a-.02,v-.1,v+.1,.03),f,.42,.58,.03) for v in np.linspace(.18,h+.13,5)]; [pad('leaf',rr(x-.08,x+.08,.08,h+.23,.03),f,.42,.58,.03) for x in(-a+.1,-.45,.45,a-.1)]; ext('steel',R(-.13,.13,0,h+.28),f,.42,.72)
    LO[0] or [ext('steel',R(-.13,.13,v,v+.075),f,.72,.80,(0,1)) for v in np.arange(.08,h+.23,.155)]
TUNNEL=os.path.exists(os.path.dirname(os.path.abspath(__file__))+'/tunnels.py')   # the firemen's passage: until it is built its door is down
def dropdoor(F,u0,z0,deg,hand=1,w=2.73,h=6.1,up=True):
    """vertical drop door (Fig. 21): guides on both sides, clutch box, oil cylinder, hand gear; the leaf hangs above as a piece of its own"""
    f=lambda u,v,d:F(u0+u,z0+v,d); a=w/2; o=V(*f(0,0,1))-V(*f(0,0,0)); n=V(*f(1,0,0))-V(*f(0,0,0)); T=2*h+.75; q=lambda u1,u2,v1,v2:R(min(u1,u2),max(u1,u2),v1,v2)
    for s in(1,-1): pad('cast',q(s*(a+.02),s*(a+.62),-.02,T),f,0,.18,.03); pad('cast',q(s*(a+.26),s*(a+.62),-.02,T),f,.18,.62,.04); pad('cast',q(s*(a-.02),s*(a+.62),-.02,T),f,.62,.74,.03); [nut('nut',f(s*(a+.44),v,.74),o,.07,.07,False) for v in np.arange(.4,2*h+.5,.8)]; pad('cast',rr(s*(a+.36)-.16,s*(a+.36)+.16,h+.72,h+1.28,.08),f,.74,1.24,.03)
    pad('cast',rr(-a-.62,a+.62,T,T+.35,.05),f,0,.74,.04); lining('cast',f,-a,a,0,h,.02,-.34); c=h+1.0; turn('steel',[(.0,-.14),(.27,-.14),(.27,.14),(0,.14)],f(0,c,1.02),n,14); pipe('steel',[f(-hand*(a+.5),c,1.02),f(hand*(a+1.3),c,1.02)],.075,9)
    x=hand*(a+1.15); pad('cast',rr(x-.42,x+.42,c-.5,c+.5,.1),f,.45,1.5,.05); turn('cast',[(0,0),(.36,0),(.36,.5),(.28,.56),(0,.56)],f(x+hand*.42,c,1.02),n*hand,16); ringof('nut',f(x+hand*.98,c,1.02),n*hand,.2,5,.04)
    pipe('steel',[f(x,c-.45,1.02),f(x,3.3,1.02)],.06,8); pad('cast',rr(x-.2,x+.2,3.0,3.5,.06),f,0,1.2,.03); pipe('steel',[f(x,3.25,1.0),f(x,3.25,1.62)],.055,7); pipe('steel',[f(x,3.25,1.55),f(x,3.95,1.55)],.05,6); turn('ash',[(0,0),(.07,0),(.085,.2),(.07,.4),(0,.42)],f(x,3.95,1.5),o,8)
    y=-hand*(a+1.05); turn('cast',[(0,0),(.26,0),(.26,.12),(.2,.15),(.2,2.6),(.26,2.63),(.26,2.8),(.1,2.85),(.1,2.95),(0,2.95)],f(y,h-1.4,.55),UPZ,12); pipe('steel',[f(y,h+1.5,.55),f(y,h+3.4,.55)],.055,7); pipe('copper',[f(y,h-1.45,.55),f(y,h-1.8,.55),f(y+hand*.42,h-1.8,.55),f(y+hand*.42,h+1.2,.55),f(y+hand*.1,h+1.2,.55)],.035,5,bend=.2,nb=2); [pad('cast',rr(y-.2,y+.2,v-.1,v+.1,.03),f,0,.4,.02) for v in(h-1.1,h+.9)]; ext('steel',R(min(y,-hand*.3),max(y,-hand*.3),h+3.3,h+3.48),f,.45,.62)
    p=f(0,h+.12 if up else 0.,0); INST.setdefault('wtleaf',[]).append((float(p[0]),float(p[1]),float(p[2]),deg)); up and K['drop'].append(dict(s='wtleaf',i=len(INST['wtleaf'])-1,dz=-round(h+.12,3)))
def wlamp(x,y,z,deg,e=None): a=math.radians(deg); e=K['e'] if e is None else e; INST.setdefault('lampw',[]).append((x,y,z,deg)); e and lamp(x+.62*math.cos(a),y+.62*math.sin(a),z-1.0,e,(1,.87,.69),.16)
def plamp(x,y,z,e=None,top=None): e=K['e'] if e is None else e; INST.setdefault('lampp',[]).append((x,y,z,0.)); e and lamp(x,y,z-1.0,e,(1,.87,.69),.16); pipe('gfrm',[(x,y,z+.1),(x,y,top or z+1.2)],.03,5,cap=False)
# ---------------- materials: black iron, coal dust and heat; clean only where hands and shovels keep it so
def mats_():
    engine_mats(); kp=lambda **k:dict(k='paint',**k); km=lambda **k:dict(k='metal',**k)
    mat('plate',tex='k_plate.jpg',nrm='k_plate_n.png',rough=.52,metal=.35,ns=.9,lm=True,bakecol=(.10,.09,.085),web=km()); mat('tread',tex='k_plate.jpg',nrm='k_plate_n.png',rough=.52,metal=.35,ns=.9,bakecol=(.10,.09,.085),web=km(cut=2.4)); mat('floor',tex='k_plate.jpg',nrm='k_plate_n.png',rough=.52,metal=.35,ns=.9,lm=True,bakecol=(.10,.09,.085),web=km())
    mat('iron',tex='bo_iron.jpg',nrm='k_iron_n.png',rough=.55,metal=.35,ns=.6,web=dict(k='iron',cut=2.4),bakecol=(.10,.09,.08)); mat('smk',tex='bo_iron.jpg',nrm='k_iron_n.png',rough=.72,metal=.12,ns=.7,web=dict(k='iron',cut=2.4),bakecol=(.10,.09,.08)); mat('upt',tex='bo_iron.jpg',nrm='k_iron_n.png',rough=.78,metal=.1,ns=.5,web=dict(k='iron',cut=3.4),bakecol=(.10,.09,.08))
    mat('shell',tex='bo_shell.jpg',nrm='k_iron_n.png',rough=.5,metal=.35,ns=.35,web=dict(k='iron',cut=2.6),bakecol=(.12,.115,.11)); mat('lag',tex='bo_shell.jpg',nrm='k_iron_n.png',rough=.44,metal=.4,ns=.22,web=dict(k='iron',cut=3.2),bakecol=(.12,.115,.11)); mat('band',(.15,.145,.138),.42,.6,web=km(cut=3.2)); mat('bolt',(.10,.095,.09),.45,.5,web=km()); mat('cfront',(.052,.049,.046),.46,.35,web=dict(k='iron',cut=2.4)); mat('leaf',(.060,.058,.055),.5,.3,web=dict(k='iron',cut=2.4))
    mat('pit',(.030,.027,.026),.9,web=kp()); mat('hot',(.050,.018,.007),.75,web=dict(k='iron')); mat('mouth',(.17,.058,.018),.8,web=dict(k='iron')); mat('emb',(1,1,1),.8,tex='bo_ember.jpg',emit=1.3,two=True,web=dict(fire=1)); mat('glow',(1,.22,.03),.8,emit=2.6,two=True,web=dict(fire=1)); mat('fire',(1,.55,.2),.8,tex='k_fire.jpg',emit=3.4,two=True,web=dict(fire=1)); mat('fire2',(1,.26,.04),.8,emit=1.25,two=True,web=dict(fire=1)); mat('bulb',(1,.80,.55),.4,emit=9.,two=True)
    mat('coal',tex='k_coal.jpg',nrm='k_coal_n.png',rough=.42,ns=1.2,web=dict(k='stone',cut=1.6),bakecol=(.025,.025,.027)); mat('ash',(.20,.13,.07),.7,web=dict(k='wood')); mat('ash2',(.20,.185,.17),.95,web=dict(k='stone')); mat('steelw',(.27,.26,.25),.38,.85,web=km()); mat('pale',(.205,.195,.165),.5,web=kp(cut=2.4)); mat('red',(.26,.022,.013),.45,web=kp()); mat('glassg',(.35,.42,.38),.08,web=dict(k='glaze')); mat('dark',(.008,.008,.008),.95,web=kp(cut=8.))
    mat('tele',tex='bo_tele.jpg',rough=.25,bakecol=(.10,.07,.06),web=dict(k='glaze')); mat('teleon',tex='bo_tele.jpg',rough=.3,emit=1.7,bakecol=(.8,.74,.6),web=dict(glow=False)); mat('kil',tex='bo_kil.jpg',rough=.4,bakecol=(.42,.40,.33),web=dict(k='glaze'))
    mat('side',tex='bo_side.jpg',rough=.62,lm=True,bakecol=(.085,.078,.068),web=kp()); mat('case',tex='bo_case.jpg',rough=.6,lm=True,bakecol=(.40,.385,.34),web=kp()); mat('ceil',(.095,.090,.083),.8,lm=True,web=kp()); mat('frm',(.048,.045,.042),.6,web=kp(cut=3.6)); mat('scorch',tex='bo_scorch.jpg',nrm='bo_scorch_n.png',rough=.52,metal=.18,ns=.8,bakecol=(.05,.047,.045),web=km(cut=1.4)); mat('vent',(.090,.086,.079),.55,.15,web=kp(cut=3.4))
    mat('lagp',tex='bo_canvas.jpg',nrm='en_canvas_n.png',rough=.85,ns=.6,bakecol=(.22,.20,.175),web=dict(k='canvas',cut=2.8)); mat('canv',tex='bo_canvas.jpg',nrm='en_canvas_n.png',rough=.85,ns=.6,bakecol=(.22,.20,.175),web=dict(k='canvas',cut=2.6))
    mat('cast',(.066,.064,.060),.5,.25,web=dict(k='iron',cut=2.6)); mat('pump',(.13,.14,.125),.45,.1,web=kp(cut=2.4)); mat('nut',(.17,.163,.155),.42,.7,web=km(sharp=30)); mat('steel',(.40,.39,.375),.32,.9,web=km(cut=2.6)); mat('brass',(.46,.32,.135),.36,.9,web=km(cut=3.4)); mat('copper',(.40,.20,.105),.40,.9,web=km()); mat('lagst',(.24,.245,.245),.42,.7,web=km(cut=2.4)); mat('frame',(.24,.232,.21),.55,web=kp(cut=3.6))
    mat('wire',(.20,.195,.185),.48,.6,two=True,web=km(cut=4.6,sharp=170,spp=160)); mat('gfrm',(.060,.058,.054),.55,.2,web=kp(cut=4.6,spp=160)); mat('lad',(.070,.068,.063),.52,.2,web=kp(cut=3.)); mat('rail',(.34,.33,.315),.32,.85,web=km(cut=4.6))
# ---------------- places in the room
def Y_(d): return K['yL']-K['LE']*d      # d: feet from the boiler front under the long uptake, towards the funnel
def E_(e): return K['yS']+K['sS']*e      # e: feet out from the other boiler front
def uptakes():
    """one flat trunk from each smokebox: over the boilers from one end, straight up from the other, narrowing until all of them stand side by side under the funnel (Plate VI, Fig. 44)"""
    X=K['X']; n=len(X); T=[-7.,-4.3,-1.6,1.6,4.3,7.] if n==5 else [-7.,-3.5,0,3.5,7.]; g=K['dd']-20.25; L=lambda i,p:(X[i]-4.6+(T[i]-X[i]+4.6)*p,X[i]+4.6+(T[i+1]-X[i]-4.6)*p)
    LONG=[(.3,16.4,-2.5,16.5,0.),(1.,16.5,-1.4,18.0,.03),(2.6,17.1,1.2,18.8,.10),(6.6+.35*g,19.4,5.+.35*g,21.3,.28),(11.+.8*g,22.,9.2+.8*g,23.9,.48),(13.4+g,23.4,11.7+g,24.7,.58),(17.6+g,25.9,15.6+g,28.,.80),(21.5+g,28.4,19.6+g,31.1,.97),(25.+.3*g,31.,22.6+g,33.3,1.)]
    SHORT=[(0.,16.5,2.5,16.5,0.),(1.,19.,4.,18.6,.15),(2.2,22.,6.2,21.6,.42),(3.6,25.5,8.6,24.8,.72),(4.9,29.,11.5,27.6,.97),(5.2,31.5,14.,29.8,1.)] if K['n']>1 else [(0.,16.5,2.5,16.5,0.),(.6,18.9,3.2,18.5,.2),(1.4,22.,4.4,21.6,.6),(2.4,25.4,5.3,24.9,.93),(4.9,29.,11.5,27.6,1.),(5.2,31.5,14.,29.8,1.)]
    for i in range(n):
        for fn,S in((Y_,LONG),(E_,SHORT))[0 if K['n']>1 else 1:]:
            Q=[[(L(i,p)[0],fn(a),za),(L(i,p)[1],fn(a),za),(L(i,p)[1],fn(b),zb),(L(i,p)[0],fn(b),zb)] for a,za,b,zb,p in S]; duct('upt',Q,(0,0))
            for q,r in zip(Q,Q[1:]): m=[(np.asarray(a)+np.asarray(b))/2 for a,b in zip(q,r)]; pipe('upt',m+m[:1],.10,4,cap=False)
            pipe('upt',Q[1]+Q[1][:1],.12,4,cap=False)
    a,b=((Y_(22.6+g),K['yb']+K['LE']*.3) if K['n']>1 else (E_(5.),K['yb']-.3)); s=1 if b>a else -1; P=[(0,33.2),(.4,30.4),(9.,30.2),(10.5,31.5),(abs(b-a),31.5),(abs(b-a),ZT),(0,ZT)]; ext('upt',P,lambda u,v,d:(d,a+s*u,v),-7.,7.,(1,1),nx=4)
    for z in(35.2,41.,46.8,52.6,58.4): pipe('upt',[(x,y,z) for x,y in((-7.05,a-s*.05),(7.05,a-s*.05),(7.05,b),(-7.05,b),(-7.05,a-s*.05))],.12,4,cap=False)
def boilers():
    X=K['X']; n=K['n']; lit=n>1; h=H2 if n>1 else 5.875; ym=K['ym']; FR=[]
    rep('bshell',lambda:p_shell(h),[(x,ym,0,0.) for x in X],solids=[(-7.75,7.75,-h,h,4.9,11.4),(-7.3,7.3,-h,h,3.4,4.9),(-6.3,6.3,-h,h,1.5,3.4),(-4.6,4.6,-h,h,.2,1.5),(-7.0,7.0,-h,h,11.4,12.9),(-5.8,5.8,-h,h,12.9,14.6),(-3.6,3.6,-h,h,14.6,16.2)])
    FR=[(x,ym+h,0,180.) for x in X]+([(x,ym-h,0,0.) for x in X] if n>1 else [])
    rep('bfront',lambda:p_front(lit),FR,solids=[(-6.,6.,-2.5,.6,6.95,16.5),(-1.72,1.72,-1.7,.6,5.3,6.95),(-6.5,6.5,-.62,.6,.4,6.95),(-7.6,7.6,-.12,.6,5.,11.4)])
    O=K['open']; S=[];U=[]
    for i,x in enumerate(X):
        for e in((1,-1) if n>1 else(1,)):
            for j,(fx,fz) in enumerate(FUR):
                p=(x-e*fx,ym+e*h,fz,180. if e>0 else 0.); o=(i,e,j) in O; (U if o else S).append(p)
                if o and lit: lamp(p[0],p[1]-e*.1,fz+.45,400,(1,.42,.13),1.2,'AREA',h=1.1,to=(p[0],p[1]+e*8.,fz-.4)); lamp(p[0],p[1]+e*1.5,fz+.35,170,(1,.45,.16),.45)
    rep('fdS',lambda:p_doorS(lit),S); rep('fdO',lambda:p_doorO(lit),U)
def mainsteam():
    """two main steam pipes, thicker from room to room towards the engines, one side of the boilers each; every boiler joins through its own stop valve"""
    n=K['n']; r={6:.50,5:.60,4:.70,3:.78,2:.85,1:.85}[n]; xm=17.9 if n==6 else 10.75; y0,y1=K['y0f'],K['bf']; z=17.2; v=K['ym']-.7
    for s in(1,-1):
        pipe('lagp',[(s*xm,y0,z),(s*xm,y1,z)],r,14,cap=False,sc=(3.,3.)); L=y1-y0; [flange('cast',(s*xm,y0+L*q,z),(0,1.,0),r,r+.32,.13,10,.07,18) for q in((.14,.5,.86) if n>1 else (.3,.8))]
        for q in(.07,.36,.64,.93): y=y0+L*q; [pipe('gfrm',[(s*xm+a,y,z),(s*xm+a,y,ZF)],.045,5,cap=False) for a in(-r-.06,r+.06)]; pipe('gfrm',[(s*xm-r-.06,y,z),(s*xm-r*.75,y,z-r*.8),(s*xm,y,z-r-.06),(s*xm+r*.75,y,z-r*.8),(s*xm+r+.06,y,z)],.05,5,cap=False)
    for x in K['X']:
        s=1 if x>=0 else -1; o=abs(x)>30; P=[(x,v,17.0),(x,v+2.1,17.0),(s*xm,v+2.1,17.1)] if o else [(x,v,17.0),(s*xm,v,17.1)]; pipe('lagp',P,.34,10,bend=.7,nb=4,cap=False,sc=(3.,3.)); q=P[-1]; d=1 if q[0]>x else -1; flange('cast',(q[0]-d*(r+.75),q[1],17.09),(1.,0,0),.34,.60,.09,8,.05,14)
    for Y,s in K['fronts']:   # auxiliary steam and feed mains along the bunkers, above the gallery
        w=K['duct']-2.2
        for z_,q,a in((18.4,.55,.24),(19.15,.42,.16)): pipe('lagp',[(-w,Y+s*q,z_),(w,Y+s*q,z_)],a,9,cap=False,sc=(3.,3.)); [flange('cast',(x,Y+s*q,z_),(1.,0,0),a,a+.16,.06,0,seg=12) for x in(-w*.55,.6,w*.55)]
    if n==1:   # emergency stop valves ahead of the engine room bulkhead (page 49)
        for s in(1,-1): p=V(s*xm,y0+2.4,z); turn('cast',[(r,-1.5),(r+.5,-1.5),(r+.5,-1.25),(r+.1,-1.2),(1.35,-.75),(1.5,0),(1.35,.75),(r+.1,1.2),(r+.5,1.25),(r+.5,1.5),(r,1.5)],p,(0,1.,0),20); turn('cast',[(.9,1.),(.9,1.9),(1.15,1.95),(1.15,2.2),(.4,2.4),(.36,3.1),(0,3.1)],p,UPZ,16); ringof('nut',p+UPZ_*2.2,UPZ,1.0,10,.07,stud=False); pipe('steel',[p+UPZ_*3.,p+UPZ_*4.2],.09,6); handwheel('red',p+UPZ_*4.0,UPZ,.95,5)
# ---------------- bunker fronts
def front(Y,s,xs,extra=(),empty=(),shut=()):
    """bulkhead of a cross bunker: plating on stiffeners, sliding doors with coal behind them, trunks that blow air down to the fires, lamps, indicators"""
    F=WY(Y,s); xw=max(hw(Y),hw(Y,20.))+.2; OP=lambda x:TALL if x in empty else 3.1; H=[(x-1.3,x+1.3,0.,OP(x)) for x in xs]; W('side',F,-xw,xw,0,ZF,H+list(extra)); busy=[(a-.35,b+.35,e+.35) for a,b,_,e in extra]+K['gear'][s]
    for u in np.arange(-xw+1.2,xw-.4,2.65):
        z0=0.
        for x in xs: z0=OP(x)+4.3 if abs(u-x)<1.85 else z0
        for a,b,e in busy: z0=max(z0,e) if a<u<b else z0
        if -12.2<u<-6.7: continue
        ext('frm',R(u-.035,u+.035,z0,ZF),F,0,.36,(0,1)); ext('frm',R(u-.035,u+.15,z0,ZF),F,.33,.37,(0,1))
    for x in xs:
        c=x in empty; op=OP(x); k=rs.uniform(2.55,3.0) if not c else op-.05; k=0. if x in shut else k; lining('iron',F,x-1.3,x+1.3,0,op,-.35,.02); pad('iron',rr(x-1.48,x+1.48,k,k+3.4,.05,2),F,.07,.17,.03); [pad('iron',rr(x-1.36,x+1.36,k+v-.1,k+v+.1,.03,2),F,.17,.30,.03) for v in(.25,1.7,3.15)]
        for q in(-1.62,1.62): pad('iron',rr(x+q-.17,x+q+.17,0,op+(3.8 if c else 4.1),.03,2),F,0,.34,.03); [nut('nut',F(x+q,v,.34),(0,s*1.,0),.055,.05,False) for v in np.arange(.5,7.,1.3)]
        tp=op+(3.7 if c else 4.); pad('iron',rr(x-1.8,x+1.8,tp,tp+.3,.03,2),F,0,.36,.03); turn('iron',[(0,-.07),(.26,-.07),(.20,0),(.26,.07),(0,.07)],F(x,tp-.05,.5),(1.,0,0),12); [pipe('steelw',[F(x+a,b0,.5),F(x+a,b1,.5)],.028,4) for a,b0,b1 in((-.0,k+3.35,tp-.2),(.24,op+.3,tp-.1))]
        if x in empty or x in shut: continue
        W('dark',WY(Y-s*2.6,s),x-2.3,x+2.3,0,4.2); [W('dark',WX(x+q*2.3,-q),*sorted((Y-s*2.6,Y-s*.36)),0,4.2) for q in(1,-1)]; W('dark',CEI(4.2),x-2.3,x+2.3,*sorted((Y-s*2.6,Y-s*.36))); W('dark',WY(Y-s*.36,-s),x-2.3,x+2.3,0,4.2,[(x-1.3,x+1.3,0,3.1)]); heap(x+rs.uniform(-.2,.2),Y+s*.15,1.35,2.15+rs.uniform(-.2,.35),2.45+rs.uniform(-.3,.25))
    x0=K['duct']; xo=min(41.,hw(Y)-1.5)   # ventilation trunks from the fans on F Deck
    for q in(1,-1):
        D=lambda x,z,d:F(q*x,z,d); duct('vent',[[D(x0-a,z,.02),D(x0+a,z,.02),D(x0+a,z,d),D(x0-a,z,d)] for z,a,d in((ZF,1.65,3.),(14.2,1.65,3.),(12.2,2.5,1.7),(10.85,3.4,1.02))]); duct('vent',[[D(x,8.2,.02),D(x,10.9,.02),D(x,10.9,1.),D(x,8.2,1.)] for x in(K['dx'],x0,xo)],(1,1))
        for z in(21.6,17.9,14.2): m=[D(x0-1.67,z,.02),D(x0-1.67,z,3.02),D(x0+1.67,z,3.02),D(x0+1.67,z,.02)]; pipe('vent',m,.07,4,cap=False)
        for x in np.arange(K['dx']+3.,xo,6.5):
            m=[D(x,8.17,.02),D(x,8.17,1.03),D(x,10.93,1.03),D(x,10.93,.02)]; pipe('vent',m,.06,4,cap=False); u=x-2.2
            if all(abs(q*u-a)>3. for a in xs) and u-1.2>K['dx'] and all(not(a-1.2<q*u<b+1.2) for a,b,_ in busy): duct('vent',[[D(u-a,z,.05),D(u+a,z,.05),D(u+a,z,d),D(u-a,z,d)] for z,a,d in((8.22,1.,.92),(7.5,1.,.95),(6.7,1.3,1.3))]); W('dark',lambda a,b,d:D(a,6.76-d,b),u-1.2,u+1.2,.1,1.24)
    for i,x in enumerate(K['kx'][s]): d=1.0 if abs(x)>K['dx']-.3 else 0.; p=F(x,9.55,d); INST.setdefault('kil',[]).append((p[0],p[1],p[2],90.*s)); D=PL(F(x,9.55,d+.745),(0,s*1.,0),(-s*1.,0,0)); k=(i*2+(s>0)*1)%6; cx,cy=(k%4+.5)/4,1-(k//4+.5)/2; poly('kil',D,[(.60*math.cos(a),.60*math.sin(a)) for a in np.arange(20)*PI/10],0,uvf=lambda u,v:(cx+u/.62*.118,cy+v/.62*.236))
    [wlamp(x,Y+s*(1.05 if abs(x)>K['dx']-.3 else .1),9.2 if abs(x)>K['dx']-.3 else 9.7,90*s) for x in K['lx'][s]]
def post():
    if LO[0]: return stanchion()
    turn('rail',[(0,0),(.15,0),(.15,.05),(.06,.09),(.045,.14),(.045,1.46),(.105,1.55),(.045,1.64),(.045,2.9),(.115,3.0),(0,3.115)],(0,0,0),seg=8)
def gallery(Y,s,lower,upper):
    """grated gallery along the bunker front with the ladder up from the plates, and the first steps of the way over the boilers"""
    F=WY(Y,s); w=K['duct']-2.1; xv=K['valley']; xr=(6.2 if K['n']<6 else -3.6) if s<0 else w; a,b=-12.7,(max(-4.7,xv+1.6) if K['n']<6 or s>0 else -3.6); y=lambda d:Y+s*d; G=lambda x0,x1,d0,d1,**k:grating(x0,x1,*sorted((y(d0),y(d1))),GAL,'x',**k); h=[(-9.1,-6.9,*sorted((y(.0),y(2.2))))] if lower else []
    G(-w,a,.02,2.5); G(a,b,.02,4.5,holes=h); b<xr and G(b,xr,.02,2.5); vw=(xv-1.2,xv+1.2)
    guard([(-w,y(.1)),(-w,y(2.45)),(a,y(2.45)),(a+.05,y(4.45))]+([(vw[0],y(4.45))] if K['n']>1 else [(b-.05,y(4.45)),(b-.05,y(2.45)),(xr,y(2.45)),(xr,y(.1))]),GAL); K['n']>1 and guard([(vw[1],y(4.45)),(b-.05,y(4.45))]+([(b,y(2.45)),(xr,y(2.45))] if b<xr else [(b-.05,y(2.45))])+[(xr,y(.1))],GAL)
    guard([(-9.1,y(.1)),(-9.1,y(2.2)),(-6.9,y(2.2))],GAL); vladder((-8.,y(.42)),0,GAL,(0,s)) if lower else None
    for x in np.arange(-w+1.,xr,5.6): ext('frm',[(0,-.1),(2.4,-.1),(2.4,-.35),(.25,-2.4),(0,-2.4)],lambda u,v,d,x=x:(x+d,y(u),GAL-.16+v),-.03,.03)
    if upper: vladder((-10.9,y(.42)),GAL,P1,(0,s))
def overboilers():
    """grated way in the valley between two boilers, from gallery to gallery"""
    xv=K['valley']; a,b=K['ba']+4.5,K['bf']-4.5; x0,x1=xv-1.2,xv+1.2; n=3; q=1.05
    for s,y in((1,a),(-1,b)):
        for k in range(n): grating(x0,x1,*sorted((y+s*q*k,y+s*q*(k+1))),GAL+(WAY-GAL)*(k+1)/n if k<n-1 else WAY,'x')
        [guard([(x,y),(x,y+s*q*(n-1))],GAL+.8,ends=(0,1)) for x in(x0+.05,x1-.05)]
    grating(x0,x1,a+q*n,b-q*n,WAY); [guard([(x,a+q*(n-1)),(x,b-q*(n-1))],WAY) for x in(x0+.05,x1-.05)]; [bx('gfrm',xv-2.6,xv+2.6,y-.07,y+.07,WAY-.62,WAY-.28) for y in np.arange(K['ym']-8.,K['ym']+8.1,4.)]
def rods(P,z0,z1): [pipe('gfrm',[(x,y,z0),(x,y,z1)],.045,5,cap=False) for x,y in P]
def casingladders():
    """from the bunker front over the smokeboxes, then up beside and above the sloping uptake to E Deck: port side, as Plate VI draws it for boiler room 2"""
    dd=K['dd']; LE=K['LE']; Y=K['bf'] if LE>0 else K['ba']; s=-LE; y=lambda d:Y_(d); a0,a1,b0,b1=dd-18.45,dd-11.15,dd-8.75,dd-1.35; up=(0.,s*1.); w=1.9; so=lambda *q:sorted(q)
    grating(-12.2,-6.2,*so(Y+s*.02,y(a0)),P1,'x',holes=[(-12.1,-9.7,*so(Y+s*.02,Y+s*2.2))]); guard([(-6.25,Y+s*.1),(-6.25,y(a0)),(-7.45,y(a0))],P1); guard([(-12.15,Y+s*2.2),(-12.15,y(a0)),(-9.55,y(a0))],P1); guard([(-12.1,Y+s*2.2),(-9.7,Y+s*2.2)],P1); rods([(x,Y+s*q) for x in(-12.2,-6.2) for q in(4.6,abs(y(a0)-Y)-.3)],P1-.2,ZF)
    ladder((-8.5,y(a0)),up,a1-a0,P1,P2,w); grating(-9.9,-7.1,*so(y(a1),y(b0)),P2,'x'); guard([(-7.15,y(a1+.1)),(-7.15,y(b0-.1))],P2); guard([(-9.85,y(a1+.1)),(-9.85,y(b0-.1))],P2); rods([(x,y(q)) for x in(-9.9,-7.1) for q in(a1,b0)],P2-.2,ZE+.4)
    ladder((-8.5,y(b0)),up,b1-b0,P2,LAND,w); grating(-9.9,-7.1,*so(y(b1),y(dd+2.45)),LAND,'x'); guard([(-7.15,y(b1+.1)),(-7.15,y(dd+2.4)),(-9.8,y(dd+2.4))],LAND); [ext('frm',[(0,-.1),(2.6,-.1),(2.6,-.3),(.25,-1.9),(0,-1.9)],lambda u,v,d,q=q:(-9.9+u,y(q)+d,LAND-.16+v),-.03,.03) for q in(b1+.3,dd+2.2)]
def casing():
    """underside of the wing bunkers and of F Deck, the openings of the casing on F and E Decks, the shaft above them"""
    a,b=K['y0f'],K['bf']; gx=K['gx']; yb=K['yb']; X2=max(hw(a,20.),hw(b,20.),hw((a+b)/2,20.))+.3; f=Y_(2.6) if K['n']>1 else E_(-.6); e=Y_(K['dE']) if K['n']>1 else E_(3.2); fy=sorted((f,yb)); ey=sorted((e,yb)); t=1 if yb>f else -1; FX=22.; EX=9.9
    YR=K['bf'] if t<0 else a; ry=sorted((f,YR)); RX=(-12.6,-5.8); RZ=26.3; one=K['n']==1; W('ceil',CEI(ZF),-gx,gx,a,b,[(-FX,FX,*fy)]+([] if one else [(*RX,*ry)])); one or [W('ceil',CEI(RZ),*RX,*ry),W('case',WX(RX[0],1),*ry,ZF,RZ,sc=(12.,12.)),W('case',WX(RX[1],-1),*ry,ZF,RZ,sc=(12.,12.)),W('case',WY(YR,1 if f>YR else -1),*RX,ZF,RZ,sc=(12.,12.))]; [W('ceil',CEI(ZG),*sorted((q*gx,q*X2)),a,b) for q in(1,-1)]; [W('side',WX(q*gx,-q),a,b,ZG,ZF) for q in(1,-1)]
    B=K['bf'] if t>0 else K['ba'] or a; W('side',FLR(ZF-.03),-FX,FX,*sorted((B,yb)))   # crown of the bunker between the casing and the watertight bulkhead
    [W('case',WX(q*FX,-q),*fy,ZF,ZE,sc=(12.,12.)) for q in(1,-1)]; W('case',WY(f,t),-FX,FX,ZF,ZE,() if one else [(*RX,ZF,RZ)],sc=(12.,12.)); W('case',WY(yb,-t),-FX,FX,ZF-.03,ZE,sc=(12.,12.)); W('ceil',CEI(ZE),-FX,FX,*fy,[(-EX,EX,*ey)])
    d=K['door']; w=1.225; D=(d-w,d+w,LAND,LAND+6.62); W('case',WX(-EX,1),*ey,LAND,ZT,[D],sc=(12.,12.)); W('case',WX(EX,-1),*ey,ZE,ZT,sc=(12.,12.)); W('case',WY(e,t),-EX,EX,ZE,ZT,sc=(12.,12.)); W('case',WY(yb,-t),-EX,EX,ZE,ZT,sc=(12.,12.)); W('dark',CEI(ZT),-EX,EX,*ey)
    steeldoor(WX(-EX,1),*D,'deckE'); GRP[0]='i_sdoor'; doorleaf(2*w,6.6); GRP[0]='main'
    for z,x,y in((ZF,FX,fy),(ZE,EX,ey)): c=f if z==ZF else e; [bx('frm',*q,z-.02,z+.5) for q in((-x-.06,-x+.02,*y),(x-.02,x+.06,*y),*(((-x,x,c-.05,c+.05),) if one or z==ZE else ((-x,RX[0],c-.05,c+.05),(RX[1],x,c-.05,c+.05))))]
    one or bx('frm',RX[0],RX[1],f-.04,f+.04,RZ,RZ+.4)
    for y in np.arange(a+2.9,b-.5,5.9):
        for p,q in(((-gx,-FX-.1),(FX+.1,gx)) if fy[0]-.1<y<fy[1]+.1 else ((-gx,gx),) if one else ((-gx,RX[0]),(RX[1],gx))): bx('frm',p,q,y-.04,y+.04,ZF-.85,ZF); bx('frm',p,q,y-.2,y+.2,ZF-.88,ZF-.82)
        for q in(1,-1): bx('frm',*sorted((q*(gx-.2),q*X2)),y-.04,y+.04,ZG-.8,ZG)
    for x in(-gx+.1,-FX-.1,FX+.1,gx-.1): bx('frm',x-.05,x+.05,a,b,ZF-1.2,ZF)
    for y in np.arange(fy[0]+1.4,fy[1]-.4,2.95):   # beams of E Deck over the upper platform
        for p,q in(((-FX,-EX-.06),(EX+.06,FX)) if ey[0]-.2<y<ey[1]+.2 else ((-FX,FX),)): bx('frm',p,q,y-.03,y+.03,ZE-.48,ZE); bx('frm',p,q,y-.16,y+.16,ZE-.5,ZE-.45)
    for y in np.arange(ey[0]+1.5,ey[1]-.5,3.): [bx('frm',*sorted((q*EX,q*(EX-.3))),y-.03,y+.03,ZE,ZT) for q in(1,-1) if not(q<0 and abs(y-d)<1.7)]
def hull(y0,y1,sides=(1,-1),z1=ZG):
    """ship's side with a frame every 3 ft and a deep web frame at every third"""
    for s in sides:
        W('side',lambda u,v,d:(s*(hw(u,v)-d),u,v),y0,y1,0,z1,mx=9.)
        for k,y in enumerate(np.arange(y0+1.4,y1-.3,3.)):
            w=k%3==1; q=2.5 if w else .83; P=[(0,0),(q+1.4,0),(q,2.),(q,z1),(0,z1)]; ext('frm',P,lambda u,v,d,s=s,y=y:(s*(hw(y,v)-u),y+d,v),-.03,.03); ext('frm',R(-.22,.22,2.,z1) if w else R(-.03,.26,2.,z1),lambda u,v,d,s=s,y=y,q=q:(s*(hw(y,v)-q-d),y+u,v),0,.05)
def passage(Y,yb,to):
    """watertight passage through a bunker; the thresholds of two rooms meet on the bulkhead"""
    a,b=sorted((Y,yb)); s=1 if Y>yb else -1; x0,x1=PX-2.9,PX+2.9; c=9.1; W('plate',FLR(0),x0,x1,a,b,sc=(4,4)); W('ceil',CEI(c),x0,x1,a,b); W('side',WX(x0,1),a,b,0,c); W('side',WX(x1,-1),a,b,0,c)
    for y in np.arange(a+1.2,b-.4,2.5): [bx('frm',*sorted((x,x+q*.34)),y-.035,y+.035,0,c) for x,q in((x0,1),(x1,-1))]; bx('frm',x0,x1,y-.035,y+.035,c-.4,c)
    [pipe('lagp',[(x0+.62,a,z),(x0+.62,b,z)],r,9,cap=False,sc=(3.,3.)) for z,r in((8.35,.24),(7.75,.16))]; pipe('lagp',[(x1-.6,a,8.3),(x1-.6,b,8.3)],.2,9,cap=False,sc=(3.,3.)); [bx('cast',*q,yb+s*.02 if s>0 else yb-.42,yb+.42 if s>0 else yb-.02,*z) for q,z in(((x0,x0+.3),(0,c)),((x1-.3,x1),(0,c)),((x0,x1),(c-.32,c)))]
    portal(WY(yb,s),x0+.1,x1-.1,c-.1,to,0.,'door'); plamp(PX+.4,(a+b)/2,c-.55,K['e']*.45,c)
def pumproom(Y,yb):
    """pump room beside the passage, a compartment of its own that keeps coal dust out (page 47): one duplex pump of the builders' pattern for ash ejectors and ballast"""
    x0,x1=.5,6.5; a,b=sorted((Y,yb)); s=1; c=9.1; D=(2.3,5.1,0,6.7); W('plate',FLR(0),x0,x1,a,b,sc=(4,4)); W('ceil',CEI(c),x0,x1,a,b); W('side',WX(x0,1),a,b,0,c); W('side',WX(x1,-1),a,b,0,c); W('side',WY(yb+.2,1),x0,x1,0,c); W('side',WY(Y-.35,-1),x0,x1,0,c,[D]); lining('iron',WY(Y,1),*D,-.35,.03); F=WY(Y,1); [pad('iron',rr(*q,.03,2),F,.0,.12,.03) for q in((D[0]-.3,D[0],0,7.),(D[1],D[1]+.3,0,7.),(D[0]-.3,D[1]+.3,6.7,7.))]; bx('iron',D[0],D[1],Y-.35,Y+.03,0,.05)
    y=yb+2.9; b_=GRP[0]; GRP[0]='x_d'; duplex(6.6); GRP[0]=b_; stamp('x_d',at=(3.2,y,.35),deg=90,to='main',drop=True); bx('iron',.8,5.8,y-1.25,y+1.25,0,.36); SOLID.append((.9,5.7,y-1.2,y+1.3,0,7.4,(0.,0.,0.,0.)))
    for x,m,r in((1.0,'lagp',.26),(1.75,'iron',.2),(6.0,'lagp',.2)): pipe(m,[(x,yb+.65,0),(x,yb+.65,c)],r,9,cap=False,sc=(3.,3.))
    for k in range(3): p=(x1-.75,yb+4.6+k*1.05,2.2); pad('pump',rr(p[1]-.4,p[1]+.4,0,1.5,.08),lambda u,v,d:(x1-d,u,v),0,1.1,.05); turn('pump',[(0,0),(.32,0),(.32,.14),(.14,.2),(.12,.7),(0,.7)],(p[0],p[1],1.5),seg=12); handwheel('red' if k==1 else 'steelw',(p[0],p[1],2.25),UPZ,.33,4)
    dial((x1-.12,yb+5.2,5.6),(-1.,0,0),.34,1); dial((x1-.12,yb+6.1,5.6),(-1.,0,0),.34,3); plamp(3.6,Y-1.6,c-.5,K['e']*.55,c)
# ---------------- ash gear, trunks, bunkers, lobby
def vlad(p,z0,z1,n,w=1.3,over=0.):
    n=unit((*n,0.)); e=V(-n[1],n[0],0); P=lambda u,d,z:V(*p,0)+e*u+n*d+V(0,0,z)
    for q in(1,-1): ext('lad',R(-.12,.12,z0,z1+over),lambda d,z,b,q=q:P(q*w/2+b,d,z),-.03,.03)
    for z in np.arange(z0+1.,z1+.05,1.): pipe('rail',[P(-w/2,0,z),P(w/2,0,z)],.045,5,cap=False)
def well(id,c,u,w,h,p): PORTALS.append(dict(c=[*c,23.5],u=u,n=[0,0,-1],w=w,h=h,to='deckF',k='well',id=id)); K['climbs'].append(dict(id=id,kind='ladder',to='deckF',p=[[round(float(v),2) for v in q] for q in p]))
def sheave(p,d,r):
    F=PL(p,d); turn('cast',[(r*.70,-.10),(r,-.10),(r,-.05),(r*.84,0),(r,.05),(r,.10),(r*.70,.10),(r*.70,-.10)],p,d,18); turn('steelw',[(0,-.16),(.10,-.16),(.10,.16),(0,.16)],p,d,10)
    for a in np.arange(5)*2*PI/5: c,s_=math.cos(a),math.sin(a); ext('cast',[(c*.08-s_*.05,s_*.08+c*.05),(c*.08+s_*.05,s_*.08-c*.05),(c*r*.74+s_*.05,s_*r*.74-c*.05),(c*r*.74-s_*.05,s_*r*.74+c*.05)][::-1],F,-.05,.05)
def ashhoist():
    """ash hoist for use in port (page 49, Fig. 48): steam cylinder on the bulkhead, wire over a sheave into the trunk; the trunk runs through the bunker up to F Deck and carries the emergency ladder"""
    s,xh,(x0,x1),(y0,y1)=K['hoist']; Y=K['ba'] if s>0 else K['bf']; F=WY(Y,s); q=1 if xh>0 else -1; yf=y0 if s>0 else y1; yc=(y0+y1)/2; so=lambda *a:sorted(a); m=(x0+x1)/2
    W('side',WX(x0,1),*so(yf,Y),0,23.5); W('side',WX(x1,-1),*so(yf,Y),0,23.5); W('side',WY(yf,s),x0,x1,0,23.5); W('side',WY(Y-s*.06,-s),x0,x1,7.,23.5); lining('iron',F,x0,x1,0,7.,-.06,.03,'t'); [pad('iron',rr(*r,.03,2),F,0,.10,.03) for r in((x0-.28,x0,0,7.28),(x1,x1+.28,0,7.28),(x0-.28,x1+.28,7.,7.28))]
    xl=(x0+.24) if q<0 else (x1-.24); vlad((xl,yc),0,23.3,(-q,0)); xc=xl-q*.78; well({6:'fl_tr6_fg',4:'fl_tr4_fg',3:'fl_tr3_fg',2:'fl_tr2_fg'}[K['n']],(m,yc),[q*1.,0.],round(y1-y0,2),round(x1-x0,2),[(m,Y+s*2.2,0),(xc,yc,.25),(xc,yc,23.2),({4:34.1,2:39.2}.get(K['n'],m+q*3.05),yc+(2.6 if K['n']==4 else 0.),23.5)])   # head of the ladder: a free standing place on F Deck, clear of the closed shaft beside trunk 4 and the guard at trunk 2
   
    x=xh-q*2.55; pad('cast',rr(x-.62,x+.62,.9,1.15,.05),F,0,1.35,.04); turn('cast',[(0,0),(.62,0),(.62,.18),(.46,.22),(.46,3.6),(.62,3.64),(.62,3.85),(.2,3.95),(.18,4.2),(0,4.2)],F(x,1.15,.72),UPZ,16); ringof('nut',F(x,5.0,.72),UPZ,.53,8,.05,stud=False); pipe('steel',[F(x,5.2,.72),F(x,6.6,.72)],.10,7); [pipe('steel',[F(x+a,4.9,.72),F(x+a,7.9,.72)],.055,6) for a in(-.5,.5)]; pad('cast',rr(x-.75,x+.75,7.75,8.1,.05),F,0,1.05,.04)
    sheave(F(x,6.75,.72),(0,s*1.,0),.44); sheave(F(xh-q*1.25,7.72,.72),(0,s*1.,0),.38); pipe('steel',[F(x+.38*q,6.8,.72),F(xh-q*1.5,7.95,.72)],.025,4); pad('cast',rr(xh-q*1.25-.12,xh-q*1.25+.12,7.3,8.1,.03),F,0,.6,.02)
    turn('steelw',[(.34,0),(.5,.0),(.52,.14),(.34,.16)],F(x,8.1,.55),UPZ,14); pipe('steel',[F(x-q*.62,1.5,.72),F(x-q*.62,3.4,.72),F(x-q*1.0,5.6,1.15)],.05,6); turn('ash',[(0,0),(.07,0),(.08,.3),(0,.42)],F(x-q*1.0,5.6,1.15),(-q*.25,s*.25,1.),7); pipe('copper',[F(x-q*.45,1.4,.72),F(x-q*.9,1.4,.4),F(x-q*.9,7.9,.2)],.06,6,bend=.2,nb=2); SOLID.append((*so(x-.8,x+.8),*so(Y,Y+s*1.3),0,8.,(0.,0.,0.,0.)))
    b=F(xh+q*1.9,0,1.5); turn('canv',[(0,.03),(.62,.03),(.74,.5),(.72,1.6),(.60,2.05),(.66,2.15),(.56,2.15),(.5,1.7),(0,1.62)],b,UPZ,12,sc=(2.,2.)); pipe('steel',[(b[0]-.6,b[1],2.1),(b[0]-.1,b[1],2.9),(b[0]+.1,b[1],2.9),(b[0]+.6,b[1],2.1)],.03,4); disc('ash2',(b[0],b[1],1.6),UPZ,.52,.16,10); K['gear'][s]+=[(min(x-.9,xh-2.),max(x+.9,xh+2.),23.4)]
def ejectors():
    """See's ash ejector (page 47): hopper, water jet at 150 lb from the pump room, pipe leaning outboard and up to the ship's side"""
    s=K['ej'][0]; Y=K['ba'] if s>0 else K['bf']; F=WY(Y,s)
    for x in K['ej'][1:]:
        q=1 if x>0 else -1; duct('iron',[[F(x-.5,1.2,.3),F(x+.5,1.2,.3),F(x+.5,1.2,1.2),F(x-.5,1.2,1.2)],[F(x-1.2,3.5,.06),F(x+1.2,3.5,.06),F(x+1.2,2.9,2.1),F(x-1.2,2.9,2.1)]],(1,0)); T=[F(x-1.2,3.5,.06),F(x+1.2,3.5,.06),F(x+1.2,2.9,2.1),F(x-1.2,2.9,2.1)]; pipe('steelw',T+T[:1],.06,5,cap=False); gridto('ash2',[[F(x+a,2.75-.24*d_-.5*(1-abs(a)),d_) for d_ in(.1,.8,1.4,2.)] for a in(-1.08,-.4,.4,1.08)],[[(0,0)]*4]*4,UPZ)
        in_=abs(x)<21; P=[F(x,1.3,.75),F(x,.62,.75),F(x+q*1.3,.62,.95)]+([F(x+q*2.2,1.3,1.5),F(q*27.5,10.6,1.5),F(q*36.5,19.6,1.5)] if in_ else [F(x+q*2.0,1.4,1.5),F(q*min(38.5,abs(x)+9.),19.6,1.5)]); pipe('iron',P,.30,10,bend=.5,nb=3); a,b=V(*P[-2]),V(*P[-1]); d=unit(b-a); [flange('iron',a+(b-a)*t,d,.30,.48,.09,6,.045,12) for t in(.12,.5,.84)]; in_ and flange('iron',(V(*P[3])+V(*P[4]))/2,unit(V(*P[4])-V(*P[3])),.30,.48,.09,6,.045,12)
        for t in np.linspace(.03,.42,5): c=V(*P[3])+(V(*P[4])-V(*P[3]))*t; c[2]<6.2 and SOLID.append((c[0]-.55,c[0]+.55,c[1]-.33,c[1]+.33,max(0,c[2]-.7),c[2]+.7,(0.,0.,0.,0.)))
        SOLID.append((x-1.25,x+1.25,*sorted((Y,Y+s*2.15)),0,3.5,(0.,0.,0.,0.))); pipe('iron',[F(x-q*2.1,.45,.5),F(x,.62,.75)],.15,8); globe(F(x-q*1.45,.5,.6),(1.,0,0),.15,'cast',UPZ,'red'); dial(F(x-q*1.75,4.5,.14),(0,s*1.,0),.26,1); K['gear'][s]+=[(x-1.4,x+1.4,3.8)]
def bunker5():
    """the starboard forward bunker, trimmed empty by Saturday 13 April because its coal was on fire; the bulkhead to boiler room 6 shows the heat, and the ship's side shows where the sea came in"""
    x0,y0,y1=12.9,K['bf']+.34,62.2; X=hw(58,20)+1; W('plate',FLR(0),x0,X,y0,y1,sc=(4,4)); W('side',WX(x0,1),y0,y1,0,ZG); W('side',WY(y0,1),x0,X,0,ZG,[(x-1.3,x+1.3,0,TALL) for x in(18.5,33.5)]); W('ceil',CEI(ZG),x0,X,y0,y1); hull(y0,y1,(1,)); hull(y1-.05,K['yb'],(1,)) if False else None
    n,m=56,40; f=lambda x,z:y1-.30*math.exp(-((x-24)/8.5)**2-((z-3.)/3.4)**2)+.26*math.exp(-((x-25)/9.)**2-((z-10.5)/4.)**2); U=np.linspace(x0,X,n); Z=np.linspace(0,ZG,m); gridto('scorch',[[(x,f(x,z),z) for z in Z] for x in U],[[((x-x0)/29.2,z/ZG) for z in Z] for x in U],(0,-1.,0))
    for z in(5.4,10.8,16.2): rv('bolt',lambda u,v,d:(u,f(u,v)-d,v),[(u,z+o) for o in(-.12,.12) for u in np.arange(x0+.3,X-1.5,.42)],.06,0.,True)
    for u in np.arange(x0+2.2,X-1.,5.3): rv('bolt',lambda a,v,d:(a,f(a,v)-d,v),[(u,v) for v in np.arange(.5,ZG-.3,.5)],.06,0.,True)
    for u in np.arange(x0+1.2,X-1,2.65): any(abs(u-x)<1.9 for x in(18.5,33.5)) or ext('frm',R(u-.035,u+.035,0,ZG),WY(y0,1),0,.34,(0,1))
    heap(39.2,60.4,1.7,1.,.7,12); heap(15.2,60.9,1.3,.8,.5,12); [INST['lumps'].append((x,y,0,a)) for x,y,a in((22.,58.5,20),(29.5,56.2,140),(35.,59.5,250))]; plamp(23.5,57.,10.4,K['e']*.85,ZG); plamp(36.,57.,10.4,K['e']*.55,ZG)
def lobby6():
    """forward end of the room: watertight door, a short tunnel with four steps, a second watertight door in the bulkhead, beyond it the firemen's passage; at the side the trunk up to F Deck"""
    a,b=-5.2,5.6; y0,y1=K['bf']+.34,K['yf']; c=15.9; T=(108.75,110.35,0,6.8); W('side',WY(y0,1),a,b,0,c,[(-.665,2.065,0,6.1)]); W('side',WX(a,1),y0,y1,0,c,[T]); W('side',WX(b,-1),y0,y1,0,c); W('ceil',CEI(c),a,b,y0,y1); W('side',WY(y1,-1),a,b,0,c,[(-.665,2.065,2.2,8.3)]); W('plate',FLR(0),a,b,K['bf'],113.,sc=(4,4)); S=(113.,114.1,115.2,116.3)
    for k,y in enumerate(S): z=.55*(k+1); e=S[k+1] if k<3 else y1; W('plate',FLR(z),a,b,y,e,sc=(4,4)); W('iron',WY(y,-1),a,b,z-.55,z,mx=99); ext('steelw',R(a,b,z-.10,z+.012),WY(y,-1),-.12,.03)
    for x,q in((a,1),(b,-1)):
        for y in np.arange(y0+3.1,y1-.5,2.9): bx('frm',*sorted((x,x+q*.36)),y-.035,y+.035,0,c)
        pipe('rail',[(x+q*.55,112.4,2.9),(x+q*.55,116.4,5.1)],.05,6); [pipe('rail',[(x+q*.55,y,z),(x+q*.55,y,z+2.9)],.04,5) for y,z in((112.5,0),(116.3,2.2))]
    [pipe('lagp',[(b-.6,y0,z),(b-.6,y1,z)],r,9,cap=False,sc=(3.,3.)) for z,r in((11.2,.26),(10.4,.18),(9.8,.12))]; [pipe('lagp',[(a+.6,110.9,z),(a+.6,y1,z)],r,9,cap=False,sc=(3.,3.)) for z,r in((12.4,.3),(11.5,.18))]
    for x in np.arange(a+1.1,b,2.2): abs(x-.7)>2.3 and bx('frm',x-.035,x+.035,y1-.36,y1,2.2,c)
    dropdoor(WY(y1,-1),.7,2.2,-90.,-1,up=TUNNEL); portal(WY(y1,-1),-.665,2.065,6.1,'tank',2.2); plamp(-2.6,113.2,c-3.2,K['e']*.8,c); lining('iron',WX(a,1),*T,-.2,.03,'lrt')
    x0,x1,ya,yb=-7.4,a-.2,108.5,110.5; W('plate',FLR(0),x0,a,ya,yb,sc=(4,4)); W('side',WX(x0,1),ya,yb,0,23.5); W('side',WX(x1,-1),ya,yb,0,23.5,[T]); W('side',WY(ya,1),x0,x1,0,23.5); W('side',WY(yb,-1),x0,x1,0,23.5); vlad((-6.4,yb-.26),0,23.3,(0,-1)); grating(x0+.02,x1-.02,ya,ya+1.05,23.46); plamp(-6.95,108.95,13.,K['e']*.12,23.4)
    well('fl_bh6_fg',(-6.4,109.5),[0.,-1.],2.,2.,[(-4.2,109.6,0),(-6.3,109.55,.2),(-6.4,109.55,23.2),(-4.2,109.3,23.5)])
# ---------------- the whole room
def gearlists(n):
    """what hangs where on the two bunker fronts: telegraph, telephone, stoking indicators, lamps, tools"""
    six=n==6; K['kx']={1:(-26.85,-5.4,14.6,26.85) if six else (-34.6,-17.3,0.,17.3,34.6),-1:(-26.85,-5.2,8.9,26.85) if six else (-34.6,-17.3,0.,17.3,34.6)}; K['lx']={1:(-30.4,-18.,-12.45,20.8,30.4) if six else (-37.2,-21.3,-13.3,14.7,23.4,37.2),-1:(-30.4,-18.,-12.45,11.,30.4) if six else (-37.2,-21.3,-13.3,3.6,23.4,37.2)}; K['tx']={1:-.95 if six else -5.35,-1:6.4 if six else -5.35}; K['ph']=(1,14.1) if n>1 else (-1,15.3)
    K['gear']={s:[(K['tx'][s]-1.,K['tx'][s]+1.,11.),(K['ph'][1]-.9,K['ph'][1]+.9,7.)][:2 if s==K['ph'][0] else 1] for s in(1,-1)}; xd=.7 if six else PX; K['gear'][-1]+=[(xd-3.6,xd+4.2,14.)]; K['xd']=xd
def things(n):
    I=lambda k:INST.setdefault(k,[])
    for Y,s in K['fronts']:
        x=K['tx'][s]; I('tele').append((x,Y+s*.02,5.9,90.*s)); I('irons').append((-10.7,Y+s*.02,0,90.*s)); xs=K['aft'] if s>0 else K['fwd']
        if s==K['ph'][0]: I('phone').append((K['ph'][1],Y+s*.02,5.2,90.*s))
        for i,x in enumerate(xs):
            if n==5 and s<0 and x>12: continue
            d=2.9+.5*(i%3); a=(35,160,-70,200,110)[(i+n)%5]; I('shovel').append((x+(1.9 if i%2 else -1.9),Y+s*d,0,a)); I('lumps').append((x+.3,Y+s*(3.4+.4*(i%2)),0,a*2.)); (i+n)%2 or I('lumps').append((x-3.,Y+s*5.2,0,a+90.))
        B={1:((-21.5,3.7,170),(23.2,3.3,15)),-1:((-26.2,3.3,10),(25.6,3.6,195)) if n>4 else ((-22.6,3.5,190),(14.6,3.0,4))}[s]; B=[(x-(3.2 if x<0 else 3.8),q,d) for x,q,d in B] if n==2 and s>0 else B; I('barrow').extend([(x,Y+s*q,0,float(d)) for x,q,d in B])
        I('bucket').extend([(x,Y+s*q,0,40.*k) for k,(x,q) in enumerate(((-30.6,2.5),(-31.9,3.4),(28.4,3.2) if n==2 else (20.3,4.2)) if s>0 else ((14.7,2.6) if n>4 else (21.9,2.4),(-13.6,2.5)))])
    rep('tele',p_tele,INST['tele']); rep('phone',p_phone,INST['phone']); rep('irons',p_irons,INST['irons'],solids=[(0,1.6,-1.,1.,0,9.)]); rep('shovel',p_shovel,INST['shovel'],False); rep('lumps',p_lumps,INST['lumps']); rep('barrow',p_barrow,INST['barrow'],solids=[(-1.6,2.8,-1.2,1.2,0,3.2),(-3.3,-1.6,-1.1,1.1,0,2.1)]); rep('bucket',p_bucket,INST['bucket'],solids=[(-.75,.75,-.75,.75,0,1.6)]); rep('kil',p_kil,INST['kil']); rep('manhole',p_manhole,[(25.4 if n==6 else 29.3,(K['bf']+K['ym']+(H2 if n>1 else 5.875))/2-.3,0.,4.)]+([(-19.,(K['ba']+K['ym']-H2)/2+.4,0.,-3.)] if n>1 else []))
OPEN={6:{(0,1,1),(1,-1,0),(1,1,2),(2,1,0),(2,-1,1),(3,1,1),(0,-1,2)},5:{(0,1,1),(1,-1,1),(2,1,2),(2,-1,2),(3,1,1),(4,-1,0),(1,1,0)},4:{(0,-1,1),(1,1,1),(2,1,0),(2,-1,1),(3,-1,2),(4,1,1)},3:{(0,1,2),(1,-1,1),(1,1,1-1),(2,1,1),(3,-1,0),(3,1,1),(4,-1,1)},2:{(0,-1,1),(1,1,1),(2,-1,0),(2,1,1),(3,1,2),(4,-1,1),(4,1,0)},1:{(1,1,0),(3,1,2)}}
def room(n):
    K.clear(); K.update(ROOM[n]); r=K; r['n']=n; r['yf']=r['y'][1]; r['y0']=r['y'][0]; r['hw']=np.array(r['hw']); r['X']=r.get('X',(-34.6,-17.3,0.,17.3,34.6)); r['valley']=r.get('valley',-8.65); r['duct']=r.get('duct',28.); r['dx']=13.6 if n==6 else 15.; r['drop']=[]; r['climbs']=[]; r['open']=OPEN[n]; r['e']=1500.
    h=H2 if n>1 else 5.875; ym,LE=r['ym'],r['LE']; r['yL'],r['yS'],r['sS']=ym+LE*h,(ym-LE*h if n>1 else ym+h),(-LE if n>1 else 1); r['yb']=r['y'][0 if LE>0 else 1]; r['dd']=abs(r['yL']-r['door']) if n>1 else 20.25; r['dE']=min({6:13.25,5:16.2,4:14.5,3:10.6,2:10.75,1:0}[n],r['dd']-8.4); r['fronts']=[(r['ba'],1),(r['bf'],-1)][0 if n>1 else 1:]; r['y0f']=r['ba'] if n>1 else r['y0']; mats_(); gearlists(n); INST['lumps']=[]
    a,b=r['y0f'],r['bf']; X2=max(hw(a),hw(b),hw((a+b)/2))+.2; W('plate',FLR(0),-X2,X2,a,b,sc=(4,4),mx=14.); hull(a,b); boilers(); uptakes(); mainsteam()
    if n>1: ejectors()
    if 'hoist' in r: ashhoist()
    hs=lambda s:[(r['hoist'][2][0],r['hoist'][2][1],0,7.)] if 'hoist' in r and r['hoist'][0]==s else []
    if n>1: front(r['ba'],1,r['aft'],[(PX-2.9,PX+2.9,0,9.1),(2.3,5.1,0,6.7)]+hs(1)); passage(r['ba'],r['y0'],f'boiler{n-1}'); pumproom(r['ba'],r['y0'])
    else:
        D=(7.435,10.165,.3,6.4); F=WY(r['y0'],1); xw=hw(a,20.)+.2; W('side',F,-xw,xw,0,ZF,[D]); [ext('frm',R(u-.035,u+.035,0,ZF),F,0,.4,(0,1)) for u in np.arange(-xw+1.2,xw-.4,2.65) if not 6.6<u<11.]; lining('cast',F,*D,-.42,.03,'lrtb'); [pad('cast',rr(*q,.03,2),F,0,.16,.03) for q in((7.1,7.435,.0,6.75),(10.165,10.5,.0,6.75),(7.1,10.5,6.4,6.75))]; portal(F,D[0],D[1],6.1,'engine',.3); [wlamp(x,r['y0']+.05,z,90.) for x,z in((12.6,8.6),(-8.65,9.6))]
    xd=r['xd']; front(r['bf'],-1,r['fwd'],[(xd-1.365,xd+1.365,0,6.1)]+hs(-1),(18.5,33.5) if n==5 else ()); dropdoor(WY(r['bf'],-1),xd,0,-90.)
    if n<6: passage(r['bf'],r['yf'],f'boiler{n+1}'); W('side',WY(r['bf']+.34,1),PX-2.9,PX+2.9,0,9.1,[(xd-1.365,xd+1.365,0,6.1)])
    else: lobby6()
    if n==5: bunker5(); wlamp(20.75,r['bf']-.03,7.6,-90.,r['e']*.5)
    for Y,s in r['fronts']: gallery(Y,s,True,n==1 or (s<0)==(LE>0))
    casing(); casingladders() if n>1 else ladders1()
    if n>1: overboilers()
    for s in(1,-1):   # pillars, only in the outer passes: the plan has them in the inner ones too, where a visitor has to walk
        x=s*(17.875 if n==6 else 25.95); [pipe('frm',[(x,ym+q,0),(x,ym+q,ZF)],.27,8,cap=False,sc=(3.,3.)) for q in((-8.6,0,8.6) if n>1 else (-4.6,4.6))]
    things(n); V_=r['valley']; d=lambda q:Y_(q); e=r['e']
    if n>1: [plamp(V_,ym+q,12.35,e*.42,WAY) for q in(-6.2,6.2)]; [plamp(x,ym+q,19.7,e*.6,ZF) for x,q in((V_+2.1,-4.),(V_+2.1,5.),(-24.,1.),(24.,-1.))]; dd=r['dd']; [wlamp(-9.85,y,z,0.,e*.26) for y,z in((d(dd+2.2),39.),(d(r['dE']+1.2),35.5))]; plamp(-15.5,d(8.),30.4,e*.5,ZE); plamp(6.6,d(4.6),30.4,e*.5,ZE)
    else: [plamp(x,y,z,e*.6,t) for x,y,z,t in((-13.,-174.8,30.4,ZE),(12.,-176.,30.4,ZE),(-24.,-196.,19.7,ZF),(8.6,-196.,19.7,ZF))]; wlamp(-9.85,-181.7,39.,0.,e*.26)
    xd=r['xd']; plamp(xd-2.7,r['bf']-3.4,12.,e*.7,ZF)   # a lamp in front of the drop door
    outline(n); nuts(); firstnuts(); rep('stan',post,STAN); rep('lampp',p_lamp,INST['lampp']); rep('lampw',p_lampw,INST['lampw']); rep('wtleaf',p_leaf,INST['wtleaf']); GRP[0]='main'
    SF=(r['bf']+ym+h)/2; SA=(r['ba']+ym-h)/2 if n>1 else SF; views=look(n,SF,SA,h); E=[(x,y,z) for x in np.arange(-37,38,7.4) for y in {SF,SA} for z in(1.8,5.4,14.)]+[(V_,ym+q,z) for q in(-9,-3,3,9) for z in(5.,18.5)]+[(-V_,ym+q,5.) for q in(-9,0,9)]+[(-8.5,d(q),z) for q,z in((2.,24.5),(10.,31.),(20.,37.5))]+[(12,d(12.),29.),(-14,d(12.),29.)]+([(24,58,5),(34,58,6)] if n==5 else [])
    count(); P=[(3.4,SF,6.),(V_,ym,18.)] if n>1 else [(3.4,SF,6.),(-13.,-176.,29.)]
    for q in PORTALS:
        if q['k']=='door' and q['to']!='deckE': q['dark']=1   # for the page: while the next room is not there, darkness and not a white door
    finish(f'boiler{n}',E,views,P,None,sky=((0.,0.,0.),0.),exposure=1.6,extra=dict(far=140,bg='#0b0908',climbs=r['climbs'],drops=r['drop']))
def ladders1():
    """boiler room 1: up the bunker front onto its top, then a sloping ladder to the landing at E Deck"""
    z=ZF-.03; Y=K['bf']; ladder((-8.5,-174.1),(0,-1.),7.7,z,LAND,1.9); grating(-9.9,-7.1,-187.0,-181.8,LAND,'x'); guard([(-7.15,-181.9),(-7.15,-186.95),(-9.8,-186.95)],LAND); guard([(-21.6,Y+.1),(-12.1,Y+.1)],z); guard([(-9.7,Y+.1),(-7.4,Y+.1),(-7.4,-179.)],z); under(-22.,22.,Y,K['yb'],z); [ext('frm',[(0,-.1),(2.6,-.1),(2.6,-.3),(.25,-1.9),(0,-1.9)],lambda u,v,d,q=q:(-9.9+u,q+d,LAND-.16+v),-.03,.03) for q in(-182.2,-186.6)]
def outline(n):
    r=K; y0,y1=r['y']; T=[(-hw(y0),y0),(hw(y0),y0),(hw((y0+y1)/2),(y0+y1)/2),(hw(y1),y1),(-hw(y1),y1),(-hw((y0+y1)/2),(y0+y1)/2)]; claim('T',T); claim('O',[(x+(1 if x>0 else -1)*.6,y) for x,y in T])
    bx_=lambda x0,x1,a,b:[(x0,a),(x1,a),(x1,b),(x0,b)]; G={6:(-19,19,70.5,108.2),5:(-28.1,27.1,16.4,53.4),4:(-37.7,37.7,-42.4,-3.4),3:(-37.7,37.7,-100.1,-62.5),2:(-37.7,37.7,-158.4,-121.6),1:(-37.7,37.7,-198.9,-181.6)}[n]; Fd={6:(-10,9.7,62.7,93),5:(-17.5,18.1,27.5,62),4:(-20.4,20.2,-45.7,-18.8),3:(-20,20,-88,-60.9),2:(-19.9,20.7,-162.8,-135.5),1:(-19.6,20.7,-190.6,-176.1)}[n]; Ed={6:(62.5,86.2),5:(41.2,62.5),4:(-52.1,-28.1),3:(-79.3,-52.1),2:(-169.55,-142.2),1:(-186.1,-169.55)}[n]; claim('G',bx_(*G)); claim('F',bx_(*Fd)); claim('E',bx_(-10.1,10.1,*Ed))
import atexit
def count():
    T={}
    for (g,m),a in ACC.items(): t=sum(len(f)-2 for f in a['f']); k=len(INST.get(g[2:].rstrip('~'),())) if g.startswith('i_') else 1; T.setdefault(g,[0,k])[0]+=t
    t='TRIS near',sum(a*b for g,(a,b) in T.items() if not g.endswith('~')),'main',T['main'][0],'; '.join(f'{g[2:]} {a}x{b}' for g,(a,b) in sorted(T.items(),key=lambda q:-q[1][0]*q[1][1]) if g!='main' and a*b>2500); atexit.register(print,*t)
def look(n,SF,SA,h):
    r=K; ym=r['ym']; xv=r['valley']; L=r['LE']; SL,SS=(SF,SA) if L>0 else (SA,SF); s=-L; dd=r['dd']; xd=r['xd']; e=5.35; v=dict(stoke=((-31,SF+.6,e),(6,SF-.8,5.4),86),fires=((5.2 if n==6 else 3.2,r['bf']-1.6,e),(-8,ym+h,5.2),86),door=((xd-7.5,SF-2.2,e),(xd+.4,r['bf'],6.6),84),gal=((-r['duct']+6.5,r['bf']-1.5,GAL+e),(8,SF-3,11.5),88),up=((3.,SF+1.,e),(-3.,ym-2*L,34),92))
    if n>1: v.update(aft=((31,SA-.4,e),(-6,SA+.7,5.6),86),way=((xv,ym-7.6,WAY+e),(xv+.6,ym+8,17.2),88),case=((-8.5,Y_(.6),P1+e),(-6.5,Y_(16),29.5),90),land=((-8.6,Y_(dd+1.7),LAND+e),(-6,Y_(4),24),92),pas=((xv,ym-h-1.,e),(xv,ym+6,6.2),80),back=((-3.,SA+1.6,e),(8.6,r['ba'],5.2),84))
    else: v.update(eng=((8.65,-188.,e),(8.75,-205,5.),80),case=((-8.5,-172.6,ZF+e),(-7,-190,31),90),land=((-8.6,-186.2,LAND+e),(-6,-172,26),92))
    if n==6: v.update(lobby=((-3.,110.4,e),(2.2,117.4,7.4),84),lob2=((4.6,116.6,2.2+e),(-3,108,5.),84),hoist=((-27.6,76.6,e),(-33.4,70.6,4.6),80),pump=((3.7,72.4,e),(3.2,64.6,3.8),84))
    i,q,j=sorted(r['open'])[0]; xo=r['X'][i]-q*FUR[j][0]; yo=ym+q*h; v.update(fire=((xo+q*.3,yo+q*5.4,5.2),(xo,yo,FUR[j][1]+.1),66),front=((r['X'][-2]+2.6,SF+1.2,e),(r['X'][-2]-.4,ym+h,7.2),88))
    if n==5: v.update(bunk=((21.,54.9,e),(25.5,62.2,5.6),92),leak=((23.5,60.6,e),(40.5,57.5,3.4),86),empty=((18.5,47.6,4.6),(19.5,58,3.2),70))
    if n in(4,3,2): x=r['hoist'][1]; o=r['hoist'][0]; Y=r['ba'] if o>0 else r['bf']; v.update(hoist=((x*.82,Y+o*5.6,e),(x*.985,Y,4.6),82))
    return v
