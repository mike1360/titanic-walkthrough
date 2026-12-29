"""Turbine room, after The Engineer, 3 March 1911 (section "Turbine Room, Looking Forward", plan and elevation of the engine rooms), The Shipbuilder 1911 (Plates VII and VIII, Figs. 51, 62 to 64, 68) and Engineering, 21 October 1910 (Plate LIX, Figs. 13, 14 and 24).
X starboard, Y towards the bow, Z above the floor plates, as in engine.py, whose tools it borrows. Heights off the cross section are brought to the deck heights of the whole model by S(). What is drawn inside both() stands on both sides of the ship."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from engine import *
AX=4.4; YL=-274.5; YA=-328.2; YE=-325.65; S=lambda z:.918*(z+4.9)-4.9
ID=lambda u,v,d:(u,v,d); AL=lambda u,v,d:(u,d,v); UP=(0,0,1); BOW=(0,1,0); AFT=(0,-1,0)
def both(fn,*a):
    b=GRP[0]; GRP[0]='x_b'; fn(*a); GRP[0]=b; stamp('x_b',to=b); stamp('x_b',mirror=True,to=b,drop=True)
def mirrored(fn):
    def f(): b=GRP[0]; GRP[0]='x_m'; fn(); GRP[0]=b; stamp('x_m',mirror=True,to=b,drop=True)
    return f
def rnd(P,r,n=3):
    """rounds the corners of a closed flat outline"""
    P=[np.asarray(p,float) for p in P]; N=len(P); o=[]
    for i in range(N):
        a,b,c=P[i-1],P[i],P[(i+1)%N]; u,v=unit(a-b),unit(c-b); th=math.acos(max(-1,min(1,float(u@v))))
        if th>PI-.06: o+=[tuple(b)]*(n+1); continue
        t=min(r/math.tan(th/2),.46*min(np.linalg.norm(a-b),np.linalg.norm(c-b))); q=t*math.tan(th/2); m=b+unit(u+v)*(q/math.sin(th/2)); p,w=b+u*t-m,PI-th; k2=b+v*t-m
        o+=[tuple(m+(math.sin((1-k/n)*w)*p+math.sin(k/n*w)*k2)/math.sin(w)) for k in range(n+1)]
    return o
def loops(m,S_,caps=(0,0)):
    """loft that turns itself the right way out"""
    A=np.asarray(S_[0],float); c=A.mean(0); n=sum(np.cross(A[i]-c,A[(i+1)%len(A)]-c) for i in range(len(A))); d=np.asarray(S_[-1],float).mean(0)-c; loft(m,S_ if n@d>0 else [x[::-1] for x in S_],caps=caps)
def skin(m,F,prof,loop,caps=(0,0)):
    """loops round a shape, pushed out by o at depth d: flanges, bellows and frames that are not round. prof runs along +d, out and back in"""
    loops(m,[[F(*p,d) for p in loop(o)] for d,o in prof],caps)
def along(P,step,o=0.):
    """points at even distances round a closed outline, with the way out"""
    P=offset(P,-o) if o else np.asarray(P,float); Q=np.r_[P,P[:1]]; L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=max(3,round(L_[-1]/step)); return [(float(np.interp(s,L_,Q[:,0])),float(np.interp(s,L_,Q[:,1]))) for s in np.arange(n)*L_[-1]/n]
def sup(a,b,n,N=28): return [(a*np.sign(math.cos(t))*abs(math.cos(t))**(2/n),b*np.sign(math.sin(t))*abs(math.sin(t))**(2/n)) for t in 2*PI*np.arange(N)/N]
def rib(m,F,a,b,w,d,d0=0.):
    a,b=np.asarray(a,float),np.asarray(b,float); n=unit((b-a)[::-1]*(1,-1))*w/2; ext(m,[tuple(a+n),tuple(b+n),tuple(b-n),tuple(a-n)],F,d0,d,(0,1))
def bolts(F,P,step,d,r=.1,o=0.):
    q=np.asarray(F(0,0,1.),float)-np.asarray(F(0,0,0.),float); [nut('nut',F(*p,d),q,r,r*1.1,False) for p in along(P,step,o)]
RS=.86   # turbine shaft 20 1/2 inches thick, wing shafts 27 (The Shipbuilder, p. 56)
# ---------------- the exhaust turbine
def turbine():
    """heights and the fore end after two photographs of the casing at the works (Engineering, 21 October 1910, Figs. 13 and 14), whose cameras were solved together with the measurements of the casing: 3 pixels in 1330"""
    U=ID; O=(0,0,AX); TZ=11.4; TY=-296.5; KX=4.4
    # exhaust casing: the middle ends short of the sides to leave room for the after gland and bearing (plan)
    H=[(10.4,4.85),(11.8,6.48),(6.55,16.6),(5.8,16.95)]; pad('cast',rnd(H+[(-x,z) for x,z in H[::-1]],.25,2),AL,-314.0,-307.55,.12)
    for s in(1,-1):
        pad('cast',[(s*x,z) for x,z in [(5.7,4.85)]+H[:3]+[(5.7,16.9)]],AL,-317.6,-313.9,.12)
        M=lambda u,v,d,s=s:(s*(11.8-.4605*v+.8877*d),-307.7-u,6.48+.8877*v+.4605*d); lp=lambda o:rr(.1-o,10.5+o,.1-o,11.1+o,.75+o*.5,3)
        skin('cast',M,[(-.25,-.9),(-.25,.38),(.28,.38),(.28,0)],lp); skin('pflange',M,[(.28,0),(.28,.36),(.52,.36),(.52,0),(.8,0),(1.06,.62),(1.15,.62),(1.43,0),(1.75,0),(2.01,.62),(2.10,.62),(2.38,0),(2.4,.36),(2.62,.36),(2.62,0)],lp)
        n=V(*M(0,0,1))-V(*M(0,0,0)); [nut('nut',M(*p,d),n*q,.085,.08,False) for p in along(rr(.1,10.5,.1,11.1,.75,3),.92,.19) for d,q in((.52,1),(2.4,-1))]
        for y in(-309.4,-311.2,-315.0,-316.4): rib('cast',lambda u,v,d,s=s,y=y:(s*u,y+d,v),(6.95,16.1),(11.45,7.4),.5,.09,-.09)     # ribs that carry the slanting mouth
        # manhole and lifting eye on top, feet beside
        F=lambda u,v,d,s=s:(s*3.0+u,-310.8+v,16.95+d); B=rnd([(-.95,-1.3),(.95,-1.3),(.95,1.3),(-.95,1.3)],.6,4); pad('cast',B,F,-.02,.2,.04); bolts(F,B,.52,.2,.075,-.16); torus('steel',F(0,0,.38),(1,0,0),.2,.05,12,5)
        pad('cast',rr(*sorted((s*10.1,s*12.7)),-314.2,-308.2,.12),U,-.3,4.32,.06); [nut('nut',(s*11.9,y,4.85),UP,.2,.24) for y in(-313.3,-311.2,-309.1)]; [bx('cast',*sorted((s*12.6,s*12.95)),y-.1,y+.1,-.3,4.0) for y in(-313.4,-311.2,-309.0)]
        # guide boxes and columns for lifting the upper half
        F=lambda u,v,d,s=s:(s*KX+u,-294.55+d,v); pad('cast',rr(-1.3,1.3,6.95,9.4,.12),F,0,.8,.05); pad('cast',rr(-1.36,1.36,9.3,9.52,.06),F,0,.9,.03); pad('dark',rr(-.18,.18,7.6,8.75,.17),F,.8,.812,.002)
        for y,d in((-293.1,0),(-315.0,180)):
            c=(s*KX,y,0); turn('cast',[(.3,6.95),(.78,6.97),(.78,7.17),(.66,7.21),(.66,9.2),(.78,9.25),(.78,9.45),(.3,9.47)],c,UP,18); q=1 if d==0 else -1; [ (bx('cast',*sorted((c[0]+k*.55,c[0]+k*1.0)),y-.16,y+.16,7.25,9.15),[nut('nut',(c[0]+k*.84,y+q*.16,z),(0,q,0),.085,.09,False) for z in(7.5,8.2,8.9)]) for k in(1,-1)]
            pipe('steel',[(c[0],y,5.0),(c[0],y,25.55)],.23,14,cap=False); y<-300 and pad('cast',rr(c[0]-1.0,c[0]+1.0,7.05,9.3,.1),lambda u,v,d:(u,-314.0-d,v),0,.45,.04)
    # lagging over the ribbed barrel: sheet steel on a frame, a smooth box on the 1911 plan
    J=[(10.2,4.9),(12.25,6.85),(6.9,16.35),(5.9,16.65)]; J=rnd(J+[(-x,z) for x,z in J[::-1]],.7,4); pad('lagst',J,AL,-307.4,-299.0,.32)
    for y in(-299.75,-302.2,-304.65,-306.95): skin('band',AL,[(y-.11,0),(y-.11,.035),(y+.11,.035),(y+.11,0)],lambda o:offset(J,-o)); [nut('nut',(x,y,16.69),UP,.05,.035,False) for x in(-4.4,-1.5,1.5,4.4)]
    # joint of the two halves, with its bolts
    W=[(11.15,-317.95),(11.15,-307.3),(10.75,-307.1),(10.75,-299.1),(11.5,-298.8)]+[(8.3+3.2*math.cos(a),-297.25+3.2*math.sin(a)) for a in np.linspace(0,PI/2,8)]+[(3.2,-294.05),(3.2,-294.8)]; pad('cast',W+[(-x,y) for x,y in W[::-1]],U,4.36,4.86,.05)
    for s in(1,-1): [nut('nut',(s*(10.95 if y<-307.2 or y>-299 else 10.48),y,4.86),UP,.15,.2) for y in np.arange(-317.3,-297.2,1.02) if not -314.6<y<-307.8]; [nut('nut',(s*x,-294.33,4.86),UP,.15,.2) for x in(3.7,4.8,5.9,7.0,8.1)]; [nut('nut',(s*(8.3+2.9*math.cos(a)),-297.25+2.9*math.sin(a),4.86),UP,.15,.2) for a in(.2,.58,.96,1.34)]
    # inlet end: a trunk across, open at both sides to the pipes from the change valves (Figs. 13 and 14)
    pad('cast',rr(-10.9,10.9,-298.9,-294.75,3.0,7),U,4.86,9.3,.3); pad('cast',rr(-8.6,8.6,-298.9,-296.2,.4),U,9.0,13.5,.3); turn('cast',[(0,-10.6),(1.6,-10.5),(2.3,-10.1),(2.6,-9.4),(2.6,9.4),(2.3,10.1),(1.6,10.5),(0,10.6)],(0,TY,TZ),(1,0,0),34)
    pad('cast',rr(-6.0,6.0,4.9,11.6,.3),lambda u,v,d:(u,-295.4+d,v),0,1.0,.12)     # front wall between the inlets
    for x in(-4.75,-1.5,1.5,4.75): turn('cast',[(2.55,-.12),(3.12,-.1),(3.12,.1),(2.55,.12)],(x,TY,TZ),(1,0,0),34)
    for s in(1,-1):
        turn('cast',[(0,-5.4),(1.5,-5.3),(2.4,-4.8),(2.88,-3.9),(2.88,-.42),(3.22,-.40),(3.22,0),(2.6,0)],(s*8.6,-293.2,TZ),BOW,36); ringof('nut',(s*8.6,-293.6,TZ),AFT,3.05,26,.085,.1,stud=False)
        F=lambda u,v,d,s=s:(s*u,-294.45+d,v)
        for a,b,w,d in(((.5,7.2),(.95,9.4),.2,.4),((1.62,6.75),(2.95,9.45),.2,.4),((2.95,9.45),(1.0,10.2),.2,.4),((4.75,9.5),(4.75,11.3),.2,.4),((1.5,10.9),(1.5,11.6),.2,.4),((4.9,4.86),(4.9,7.0),.2,.35),((3.4,5.4),(3.4,7.0),.2,.35)): rib('cast',F,a,b,w,d)
        G=lambda u,v,d,s=s:(s*u,-294.75+d,v); rib('cast',G,(5.7,7.05),(8.0,7.05),.2,.35); rib('cast',G,(7.3,4.86),(7.3,9.2),.2,.35)
        for a in(.35,.85): e=V(math.cos(a),math.sin(a),0); f=V(-e[1],e[0],0); ext('cast',[(2.9,4.86),(3.3,4.86),(3.3,9.0),(2.9,9.0)],lambda u,v,d,s=s:((s*(7.9+e[0]*u+f[0]*d)),-297.75+e[1]*u+f[1]*d,v),-.1,.1)
        loops('cast',[[(s*(7.9+(3.0+o)*math.cos(a)),-297.75+(3.0+o)*math.sin(a),7.05+z) for o,z in((-.15,-.1),(.34,-.1),(.34,.1),(-.15,.1))] for a in np.linspace(-.1,PI/2+.05,9)],(1,1))
        bx('cast',*sorted((s*10.85,s*11.2)),-298.6,-297.6,6.95,7.15)
    turn('cast',[(.86,0),(2.7,0),(2.7,.52),(2.45,.64),(2.45,.42),(1.55,.42),(1.5,1.0),(RS,1.0)],(0,-294.65,AX),BOW,32); ringof('nut',(0,-294.23,AX),BOW,2.0,16,.1)
    disc('cast',(0,-294.7,10.25),BOW,.98,1.0,26,.03); disc('cast',(0,-293.7,10.25),BOW,.98,.14,26,.03); ringof('nut',(0,-293.56,10.25),BOW,.80,12,.07,.08)
    for x in(-.95,0,.95): turn('brass',[(.24,0),(.24,.12),(.13,.16),(.13,.5),(.19,.52),(.19,.68),(.05,.72),(.05,.95),(0,.95)],(x,TY,13.95),seg=12); torus('steel',(x,TY,14.81),UP,.17,.028,12,4)
    # after end: gland cover, its steam pipe and cocks
    turn('cast',[(.96,0),(2.9,0),(2.9,.5),(2.6,.62),(2.6,.42),(1.55,.42),(1.5,1.1),(RS,1.1)],(0,-314.,AX),AFT,32); ringof('nut',(0,-314.42,AX),AFT,2.1,16,.1); turn('cast',[(4.6,0),(5.0,0),(5.0,.2),(4.6,.2)],(0,-314.,AX+.45),AFT,30,0,180,ref=(1,0,0)); [nut('nut',(4.8*math.cos(a),-314.2,AX+.45+4.8*math.sin(a)),AFT,.1,.11,False) for a in np.radians(np.linspace(6,174,15))]
    for a in(32,58,90,122,148): a=math.radians(a); rib('cast',lambda u,v,d:(u,-314.-d,AX+v),(2.85*math.cos(a),2.85*math.sin(a)),(4.65*math.cos(a),4.65*math.sin(a)+.45),.2,.38)
    pipe('copper',[(-8.1,-318.,1.0),(-8.1,-318.,9.4),(-5.7,-318.,12.5),(6.6,-318.,12.5),(6.6,-318.,1.0)],.14,9,bend=.9,nb=4,cap=False); [flange('brass',(x,-318.,z),d,.14,.27,.05,0,seg=12) for x,z,d in((-8.1,5.4,UP),(6.6,6.4,UP),(0,12.5,(1,0,0)))]
    for x in(-2.9,2.9): turn('brass',[(.09,0),(.09,.2),(.15,.24),(.15,.5),(.09,.54),(.07,.9)],(x,-318.,12.4),(0,0,-1),10); pipe('steel',[(x,-318.05,12.0),(x+.3,-318.35,11.7)],.03,5)
    # lower half: ribbed barrel between two boxes, down through the floor plates
    pad('cast',rr(-10.2,10.2,-317.4,-307.4,.5),U,-.35,4.36,.05); turn('cast',[(8.5,-8.5),(8.5,0)],(0,-298.9,AX),BOW,28,0,180,ref=(1,0,0)); [turn('cast',[(8.48,-.1),(8.95,-.09),(8.95,.09),(8.48,.1)],(0,y,AX),BOW,28,0,180,ref=(1,0,0)) for y in(-300.2,-301.9,-303.6,-305.3)]; pad('cast',rr(-10.6,10.6,-298.9,-294.9,2.9,7),U,-.35,4.36,.05)
    for s in(1,-1):
        [bx('cast',*sorted((s*10.15,s*10.62)),y-.09,y+.09,-.3,4.36) for y in(-316.6,-315.2,-307.9)]; [ext('cast',[(-317.35,-.3),(-317.75,-.3),(-317.75,3.6),(-317.9,4.36),(-317.35,4.36)],lambda u,v,d,x=s*x:(x+d,u,v),-.09,.09) for x in(5.3,6.9,8.5,9.8)]
        [ext('cast',[(-295.05,-.3),(-294.7,-.3),(-294.65,2.4),(-294.15,4.36),(-295.05,4.36)],lambda u,v,d,x=s*x:(x+d,u,v),-.1,.1) for x in(3.6,5.2,6.8,8.2)]
        globe((s*7.9,-318.35,2.2),(1,0,0),.12,'bronze',up=AFT); pipe('copper',[(s*7.0,-318.35,2.2),(s*9.4,-318.35,2.2),(s*9.4,-318.35,-.2)],.1,7,bend=.3,cap=False); pipe('copper',[(s*9.0,-317.4,2.2),(s*7.0,-317.7,2.2),(s*7.0,-318.35,2.2)],.1,7,bend=.3,cap=False)
def bearing(y0,y1,w,top=6.5):
    """main bearing of the turbine on its cast pedestal, oiled under pressure"""
    y=(y0+y1)/2; pad('cast',[(-w-2.3,-.35),(w+2.3,-.35),(w+.25,3.0),(w+.25,4.35),(-w-.25,4.35),(-w-.25,3.0)],AL,y0-.2,y1+.2,.12); P=[(-w,4.4),(w,4.4),(w,5.25),(w-.8,5.32),(w-1.0,5.9),(.62,top),(-.62,top),(-w+1.0,5.9),(-w+.8,5.32),(-w,5.25)]; pad('cast',P,AL,y0,y1,.14)
    for s in(1,-1):
        n=max(2,round((y1-y0)/1.5)); [nut('nut',(s*(w-.4),q,5.27),UP,.26,.34) for q in np.linspace(y0+.6,y1-.6,n)]; turn('cast',[(RS,0),(1.5,0),(1.5,.1),(1.3,.35),(RS,.35)],(0,y1 if s>0 else y0,AX),(0,s,0),26)
        for x in(-w-.9,w+.9): ext('cast',[(0,-.3),(1.2*np.sign(x),-.3),(0,2.6)],lambda u,v,d,x=x,q=y+s*(y1-y0)*.3:(x-np.sign(x)*.25+u,q+d,v),-.09,.09)
    turn('brass',[(.3,0),(.3,.1),(.2,.14),(.2,.55),(.26,.58),(.26,.7),(0,.78)],(0,y,top-.04),seg=14); pipe('copper',[(.0,y-.8,top-.05),(.0,y-.8,top+.45),(w+.55,y-.8,top+.45),(w+.55,y-.8,.0)],.09,8,bend=.4,nb=3,cap=False); globe((w+.55,y-.8,5.0),UP,.09,'bronze',up=(1,0,0)); pipe('copper',[(-w-.55,y+.5,.0),(-w-.55,y+.5,3.6),(-w+.1,y+.5,3.6)],.13,8,bend=.3,nb=3,cap=False); turn('brass',[(.045,0),(.045,.7),(.07,.72),(.07,.95),(0,.97)],(-.5,y+.6,top-.1),seg=8)
def shafting():
    """bearings, adjusting block and governor at the fore end; bearing, turning gear and shaft at the after end"""
    pipe('steel',[(0,-296,AX),(0,-279.2,AX)],RS,28); pipe('steel',[(0,-313,AX),(0,YA-3.35,AX)],RS,30,cap=False)
    bearing(-292.2,-286.6,2.35); bearing(-321.6,-316.2,2.3); quad_=lambda P,F:pad('cast',P,F,0,.2,.03)
    pad('cast',rr(-2.35,2.35,-285.6,-278.2,.3),ID,-.35,3.0,.1); pad('cast',rr(-1.95,1.95,-285.3,-278.5,.35),ID,3.0,4.4,.08); pad('cast',[(-1.95,4.46),(1.95,4.46),(1.95,5.1),(1.2,6.15),(-1.2,6.15),(-1.95,5.1)],AL,-285.3,-278.5,.18); [nut('nut',(s*1.68,y,5.12),UP,.17,.3) for s in(1,-1) for y in(-284.7,-283.0,-281.0,-279.1)]
    F=lambda u,v,d:(u,-281.9+v,6.15+d); pad('cast',rr(-.7,.7,-1.4,1.4,.2),F,-.02,.16,.03); bolts(F,rr(-.7,.7,-1.4,1.4,.2),.5,.16,.06,-.14)
    for s in(1,-1):     # long bolts that set the rotor fore and aft
        pipe('steel',[(s*3.05,-292.4,AX),(s*3.05,-278.5,AX)],.16,10); [nut('nut',(s*3.05,y,AX),(0,q,0),.33,.36,False) for y,q in((-292.0,-1),(-290.9,1),(-286.6,1),(-285.5,-1),(-281.2,1),(-279.8,-1))]
        for y,w in((-291.45,.45),(-286.95,.3),(-285.05,.4),(-280.5,.6)): pad('cast',rr(*sorted((s*1.9,s*3.5)),3.95,4.85,.12),AL,y-w,y+w,.05)
    # ball governor, which shuts the steam off through the Brown's engine if the turbine races
    c=(0,-277.7,0); turn('cast',[(.75,3.0),(.75,3.2),(.55,3.3),(.55,5.0),(.8,5.05),(.8,5.3),(.3,5.6),(.16,5.7)],c,UP,18); pipe('steel',[(0,-277.7,5.6),(0,-277.7,8.6)],.055,8); turn('brass',[(.06,6.3),(.18,6.3),(.18,6.75),(.06,6.8)],c,UP,12); turn('steel',[(0,8.3),(.16,8.3),(.16,8.5),(0,8.55)],c,UP,10)
    for s in(1,-1): ball('bronze',(s*.82,-277.7,7.35),.25,n=9,m=14); pipe('steel',[(s*.1,-277.7,8.35),(s*.82,-277.7,7.35),(s*.14,-277.7,6.55)],.035,6)
    ext('steel',[(-.12,6.45),(1.7,6.5),(1.7,6.62),(-.12,6.68)],lambda u,v,d:(u,-277.95+d,v),-.03,.03); pipe('steel',[(1.62,-277.95,6.55),(1.62,-277.95,10.5),(.9,-276.6,16.4)],.045,6)
    # turning gear: worm wheel on the shaft, worm at its side, hand wheel on top and an electric motor
    y=-324.2; c=(0,y,AX); turn('cast',[(3.35,-.24),(3.8,-.24),(3.8,.24),(3.35,.24),(3.35,-.24)],c,BOW,48); turn('steel',[(3.79,-.2),(3.9,-.2),(3.9,.2),(3.79,.2)],c,BOW,48); turn('cast',[(RS,-.75),(1.55,-.75),(1.75,-.6),(1.75,-.3),(2.05,-.28),(2.05,.28),(1.75,.3),(1.75,.6),(1.55,.75),(RS,.75)],c,BOW,30); ringof('nut',(0,y+.28,AX),BOW,1.9,8,.1); ringof('nut',(0,y-.28,AX),AFT,1.9,8,.1)
    F=lambda u,v,d:(u,y+d,AX+v)
    for k in range(8): a=PI/4*k+.39; e=V(math.cos(a),math.sin(a)); f=V(-e[1],e[0]); ext('cast',[tuple(e*2.0+f*.42),tuple(e*3.4+f*.3),tuple(e*3.4-f*.3),tuple(e*2.0-f*.42)],F,-.13,.13)
    P=[];
    for k in range(84): a=2*PI*k/84; q=PI/84*.52; ext('steel',[(3.88*math.cos(a-q),3.88*math.sin(a-q)),(4.04*math.cos(a-q*.6),4.04*math.sin(a-q*.6)),(4.04*math.cos(a+q*.6),4.04*math.sin(a+q*.6)),(3.88*math.cos(a+q),3.88*math.sin(a+q))],F,-.19,.19)
    x=4.62; pipe('steel',[(x,y,.0),(x,y,8.1)],.13,10); [turn('steel',[(.13,0),(.5,.05),(.5,.12),(.13,.17)],(x,y,3.62+k*.27),(.12,0,1),16) for k in range(6)]; [pad('cast',rr(x-.42,x+.42,y-.42,y+.42,.1),ID,z,z+.5,.04) for z in(2.75,5.6)]; [bx('cast',3.0,x-.2,y-.75,y-.55,z,z+.4) for z in(2.8,)]; pad('cast',[(x-.7,-.3),(x+.7,-.3),(x+.35,2.75),(x-.35,2.75)],lambda u,v,d:(u,y+d,v),-.45,.45,.05); pad('cast',[(.42,0),(1.1,0),(1.1,-6.0),(.8,-6.0)],lambda u,v,d:(x+d,y+u,6.1+v),-.12,.12,.03); handwheel('steel',(x,y,7.95),UP,1.3,6); plaque((x+.43,y,5.85),(1,0,0),.5,.16,TAG(3)) if 0 else None
    turn('cast',[(0,-.22),(.62,-.22),(.62,.22),(0,.22)],(x,y+.75,6.9),BOW,18); pipe('steel',[(x,y+.3,6.9),(x,-321.4,6.9)],.09,8); turn('dkpump',[(0,-1.5),(.55,-1.5),(.62,-1.4),(.95,-1.25),(1.0,-1.1),(1.0,1.0),(.9,1.15),(.5,1.25),(.5,1.5),(0,1.5)],(x-.2,-319.9,6.9),BOW,22); [pad('cast',[(x-1.25,-.3),(x-.85,-.3),(x-.62,3.0),(x-.5,5.1),(x+.1,5.1),(x+.22,3.0),(x+.45,-.3),(x+.85,-.3),(x+.62,5.7),(x-1.02,5.7)],AL,q-.13,q+.13,.04) for q in(-320.85,-318.95)]; pad('cast',rr(x-1.25,x+.85,-321.15,-318.65,.12),ID,5.68,5.95,.04); [bx('cast',x-.8,x+.4,-320.8,-319.0,z,z+.14) for z in(2.4,)]; [bx('cast',x-1.4,x+1.0,q-.3,q+.3,-.3,.06) for q in(-320.85,-318.95)]; [nut('nut',(x+k,q+j,.06),UP,.09,.1) for k in(-1.22,.82) for q in(-320.85,-318.95) for j in(-.2,.2)]; pipe('dkpump',[(x-.2,-319.4,7.8),(x-.2,-319.4,9.4),(x-.2,-318.2,9.4),(x-.2,-318.2,15.6)],.05,6,bend=.3,nb=2,cap=False)
    # coupling to the propeller shafting and the gland in the bulkhead
    turn('steel',[(RS,-.42),(1.75,-.42),(1.78,-.38),(1.78,-.02),(1.75,0),(1.78,.02),(1.78,.38),(1.75,.42),(RS,.42)],(0,-330.3,AX),BOW,34); ringof('nut',(0,-329.88,AX),BOW,1.4,10,.17); turn('cast',[(2.4,0),(2.4,.18),(1.8,.2),(1.8,.55),(1.55,.6),(1.55,.8),(RS,.8)],(0,-331.6,AX),BOW,28); ringof('nut',(0,-331.42,AX),BOW,2.1,14,.09)
# ---------------- change valves, their levers and the pipes to turbine and condensers
CV=V(8.25,-280.7,0); BR=unit((12.5,-20.1,0.))
def changevalve():
    """piston valve on top of a deep strainer: steam in from the bulkhead, out below to the turbine or above to the condenser (The Engineer, p. 209 on; Fig. 24). The section has the bottom of the strainer at 4.7 here; since the floor of this model lies higher against the machinery than in the ship, it ends at 6.45, so that one can walk under it as one could there"""
    c=CV; turn('cast',[(0,6.45),(1.6,6.55),(2.9,6.9),(3.7,7.45),(4.2,7.48),(4.2,7.8),(4.18,7.82),(4.2,7.84),(4.2,8.16),(3.85,8.2),(3.85,17.9),(4.5,17.95),(4.5,18.35),(4.48,18.37),(4.95,18.4),(4.95,18.85),(4.65,18.9),(4.65,24.1),(5.0,24.15),(5.0,24.55),(4.98,24.57),(5.0,24.59),(5.0,24.95),(3.6,25.0),(3.3,25.15),(3.3,26.6),(3.7,26.65),(3.7,27.0),(3.68,27.02),(3.7,27.04),(3.7,27.35),(1.3,27.45),(1.05,27.9),(.6,27.95),(.55,28.4),(0,28.4)],c,UP,44)
    ringof('nut',c+V(0,0,24.95),UP,4.8,32,.13,.15); ringof('nut',c+V(0,0,27.35),UP,3.48,24,.11,.13); ringof('nut',c+V(0,0,27.68),UP,1.18,8,.09,.1,stud=False); ringof('nut',c+V(0,0,17.95),(0,0,-1),4.2,26,.13,.15,stud=False); ringof('nut',c+V(0,0,7.48),(0,0,-1),4.0,26,.11,.12,stud=False)
    for k in range(12):
        a=2*PI*k/12+.2; e=V(math.cos(a),math.sin(a),0); f=V(-e[1],e[0],0)
        if e@BR>.62 or e[1]>.72: continue
        ext('cast',[(4.6,18.9),(4.95,18.9),(4.95,24.1),(4.6,24.1)],lambda u,v,d:c+e*u+f*d+V(0,0,v),-.09,.09); ext('cast',[(3.8,8.16),(4.12,8.16),(4.12,17.95),(3.8,17.95)],lambda u,v,d:c+e*u+f*d+V(0,0,v),-.08,.08) if e[1]>-.75 else None
    turn('cast',[(3.85,14.6),(4.1,14.63),(4.1,14.85),(3.85,14.9)],c,UP,40)     # half way flange line of the strainer
    e=unit((.80,.60,0.)); turn('cast',[(0,3.7),(1.5,3.7),(1.5,4.02),(1.35,4.06),(0,4.12)],c+V(0,0,10.3),e,24); ringof('nut',c+V(0,0,10.3)+e*4.05,e,1.38,12,.09,.1); torus('steel',c+V(0,0,11.4)+e*4.16,(0,0,1),.22,.04,10,4)     # door for cleaning the strainer
    pipe('copper',[c+V(1.0,.6,6.7),c+V(1.0,.6,6.15),c+V(3.3,3.0,6.15),c+V(3.3,3.0,-.2)],.13,8,bend=.35,nb=3,cap=False)
    # steam in
    a=V(7.65,YL+.1,22.42); b=c+V(-.35,3.2,21.2); pipe('canv',[a,b],2.62,34,cap=False,sc=(2,4)); turn('pflange',[(3.1,0),(3.1,.32),(2.6,.34)],(7.65,YL,22.45),AFT,34); ringof('nut',(7.65,YL-.32,22.45),AFT,2.88,22,.09,.1,stud=False)
    # to the turbine: rises over a bellows joint as wide as a cart wheel
    p=lambda y:V(8.25+(-283.6-y)*.0365,y,11.4); pipe('canv',[p(-283.6),p(-293.3)],2.6,36,cap=False,sc=(2,4)); bellows('pflange',p(-286.55),BOW,2.6,4.0,.8,44); [flange('pflange',p(y),BOW,2.6,3.0,.11,0,seg=36) for y in(-285.35,-287.75)]; ringof('nut',p(-293.0),BOW,2.95,26,.1,.11,stud=False); turn('pflange',[(2.6,-.3),(3.2,-.3),(3.2,0),(2.6,0)],p(-292.9),BOW,36)
    # to the condenser, bending into the end of the hood
    q=lambda t:c+BR*t+V(0,0,20.85-t*.093); pipe('canv',[q(3.8),q(23.4)],2.8,38,cap=False,sc=(2,4)); d=q(1)-q(0); bellows('pflange',q(6.75),d,2.8,4.1,.8,44); [flange('pflange',q(t),d,2.8,3.2,.11,0,seg=36) for t in(5.5,8.0)]; flange('pflange',q(23.0),d,2.8,3.22,.14,26,.1,36)
    pipe('cast',[q(22.9),q(24.2),q(24.2)+V(1.0,-1.9,-.4),(22.0,-304.1,18.0)],2.8,34,bend=1.6,nb=5,cap=False); turn('cast',[(3.15,0),(3.15,.3),(2.8,.32)],(22.0,-304.0,18.0),BOW,34); ringof('nut',(22.0,-303.7,18.0),BOW,2.98,22,.09,.1,stud=False)
    # lever and its stand
    e=unit((-7.7,4.05,0.)); n=np.cross(UP,e); P=V(4.4,-278.7,29.2); F=lambda u,v,w:P+e*u+V(0,0,v)+n*w
    pad('steel',[(-4.35,-.36),(-3.6,-.42),(-1.0,-.78),(0,-.84),(1.0,-.78),(3.6,-.42),(4.3,-.36),(4.66,0),(4.3,.36),(3.6,.42),(1.0,.78),(0,.84),(-1.0,.78),(-3.6,.42),(-4.35,.36),(-4.72,0)],F,-.17,.17,.05); [turn('steel',[(0,-.42),(r,-.42),(r+.03,-.38),(r+.03,.38),(r,.42),(0,.42)],F(u,0,0),n,18) for u,r in((0,.5),(-4.35,.34),(4.3,.34))]
    for w in(-.5,.5): pad('cast',[(-1.25,-4.25),(1.25,-4.25),(.95,-3.4),(.5,0),(.3,.55),(-.3,.55),(-.5,0),(-.95,-3.4)],lambda u,v,d,w=w:F(u,v,w+d),-.12,.12,.03)
    pad('cast',rr(-1.45,1.45,-.85,.85,.1),lambda u,v,d:F(u,-4.27+d,v),0,.18,.03); [nut('nut',F(u,-4.09,w),UP,.11,.13) for u in(-1.2,1.2) for w in(-.66,.66)]
    G=lambda u,v,w:c+e*u+V(0,0,v)+n*w; pipe('steel',[c+V(0,0,28.3),c+V(0,0,29.6)],.2,12); [pad('cast',[(-1.7,27.4),(-.85,27.4),(-.3,31.1),(.3,31.1),(.85,27.4),(1.7,27.4),(.62,31.38),(-.62,31.38)],lambda u,v,d,w=w:G(u,v,w+d),-.1,.1,.03) for w in(-.85,.85)]; [bx('steel',*sorted((G(0,0,-.8)[0]+q-.05,G(0,0,-.8)[0]+q+.05)),c[1]-.05,c[1]+.05,27.5,31.1) for q in(0,)]
    pipe('steel',[F(4.3,0,0),F(4.3,-1.2,0),(.42,-276.45,24.6)],.1,8)
def brown():
    """hydraulic reversing engine of Brown Brothers' pattern on the bulkhead; one crosshead works both levers"""
    F=lambda u,v,d:(u,YL-d,v); pad('cast',rr(-1.15,1.15,13.2,24.4,.2),F,0,.45,.06); [ringof('nut',F(x,z,.45),AFT,.0,1,.1) for x in(-.95,.95) for z in(13.6,15.6,17.6,19.6,21.6,23.8)]
    c=(0,-276.45,0); turn('cast',[(0,8.8),(.5,8.82),(.72,9.0),(.72,9.4),(.55,9.45),(.55,14.6),(.78,14.65),(.78,15.1),(.4,15.2),(.35,15.6),(.15,15.65)],c,UP,20); turn('cast',[(.15,16.2),(.4,16.2),(.4,16.4),(.98,16.45),(.98,16.8),(.82,16.85)],c,UP,22); turn('lagst',[(.80,16.8),(.84,16.86),(.84,19.0),(.80,19.05)],c,UP,24); turn('cast',[(.82,19.0),(.98,19.05),(.98,19.4),(.4,19.5),(.34,19.9),(.15,19.95)],c,UP,22); ringof('nut',(0,-276.45,19.4),UP,.88,10,.065); pipe('steel',[(0,-276.45,9),(0,-276.45,24.4)],.14,12)
    [bx('cast',-.5,.5,-276.1,YL-.4,z-.2,z+.2) for z in(9.4,14.9,16.6,19.2)]; [pipe('steel',[(x,-276.45,19.4),(x,-276.45,26.6)],.09,8) for x in(-.62,.62)]; pad('cast',rr(-.85,.85,-276.75,-276.15,.1),ID,26.5,26.85,.04); bx('cast',-.3,.3,-276.2,YL,26.45,26.9)
    pad('steel',rr(-.95,.95,24.3,24.85,.1),lambda u,v,d:(u,-276.45+d,v),-.24,.24,.04); [turn('steel',[(0,-.35),(.2,-.35),(.2,.35),(0,.35)],(x,-276.45,24.6),BOW,12) for x in(-.42,.42)]
    pad('cast',rr(-.42,.42,16.9,18.9,.08),lambda u,v,d:(1.15+d,-276.45+u,v),-.35,.4,.05); pipe('steel',[(1.4,-276.45,15.9),(1.4,-276.45,20.4)],.055,7); pipe('copper',[(1.35,-276.1,18.4),(1.9,-275.6,18.4),(1.9,-275.3,24.),(1.9,-275.3,27.5)],.09,8,bend=.35,nb=3,cap=False); pipe('copper',[(-.8,-276.2,17.),(-1.5,-275.6,17.),(-1.5,-275.2,9.),(-1.5,-275.2,.1)],.07,7,bend=.35,nb=3,cap=False); pipe('copper',[(.5,-276.1,13.9),(1.45,-275.6,13.9),(1.45,-275.4,12.6),(1.45,-275.4,9.3),(.5,-276.1,9.3)],.06,7,bend=.3,nb=3,cap=False)
    pipe('steel',[(1.4,-276.45,15.95),(1.4,-275.3,15.95),(3.1,YL-.2,15.95),(3.1,YL,15.95)],.05,6); plaque((0,-277.30,18.0),AFT,.72,.26,BROWN); turn('lagst',[(.845,17.8),(.855,17.8),(.855,18.2),(.845,18.2)],c,UP,24) if 0 else None
# ---------------- condensers
def smooth(P,k=3):
    """a soft line through all the points of an open outline"""
    P=np.asarray(P,float); Q=np.r_[2*P[:1]-P[1:2],P,2*P[-1:]-P[-2:-1]]; o=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for j in range(k): s=j/k; o.append(tuple(.5*(2*b+(c-a)*s+(2*a-5*b+4*c-d)*s*s+(3*b-a-3*c+d)*s**3)))
    return o+[tuple(P[-1])]
PEAR=[(22.1,3.1)]+smooth([(26.7,3.1),(27.6,4.2),(28.65,6.),(29.5,7.95),(30.15,10.15),(30.4,12.4),(30.15,14.2),(29.5,15.4)],2)+[(23.+6.45*math.cos(a),16.5+5.5*math.sin(a)) for a in np.linspace(.06,PI/2,11)]+[(17.,22.),(17.,15.3)]+smooth([(17.3,14.5),(17.75,12.45),(18.45,9.7),(19.5,6.95),(20.8,4.7)],2)
def condenser():
    """pear-shaped shell of riveted plates, wide where the steam comes in at the side and narrow at the bottom, with a bolted water box on each end (Fig. 62; The Engineer, Figs. 4 and 5)"""
    F=lambda u,v,d:(u,-304.0-d,v); LP=lambda o:offset(PEAR,-o); ext('shell',PEAR,F,0,13.3,(1,1),(6.65,6.65))
    for d in(.13,13.17): skin('cast',F,[(d-.16,0),(d-.16,.2),(d+.16,.2),(d+.16,0)],LP)
    for d in(3.4,6.55,9.9): skin('shell',F,[(d-.05,0),(d-.05,.3),(d+.05,.3),(d+.05,0)],LP)
    UB=rnd([(19.05,7.3),(28.65,7.3),(29.75,10.6),(29.9,13.5),(18.1,13.5),(18.4,10.4)],.8,4); LB=rnd([(22.35,3.4),(26.5,3.4),(28.2,6.5),(20.3,6.5)],.75,4)
    for y0,s,dp in((-304.0,1,1.9),(-317.3,-1,2.6)):
        G=lambda u,v,d,y0=y0,s=s:(u,y0+s*d,v)
        for B,k in((UB,1.),(LB,.82)):
            pad('cast',offset(B,-.34),G,0,.2,.04); pad('cast',offset(B,-.34),G,.22,.42,.04); pad('cast',offset(B,.06),G,.4,dp*k,.42 if k==1 else .3); bolts(G,B,.55,.42,.1,.15)
        for z in(9.4,11.5): bx('cast',19.4,28.9,*sorted((y0+s*(dp-.1),y0+s*(dp+.16))),z-.08,z+.08)
        for x,z in((21.4,10.45),(26.9,10.45),(24.2,8.3),(24.2,12.6)): disc('cast',G(x,z,dp-.03),(0,s,0),.62,.2,18,.03); ringof('nut',G(x,z,dp+.17),(0,s,0),.48,8,.055,.06,stud=False)
        for x,z in((18.6,17.4),(26.6,18.2)): disc('cast',G(x,z,0),(0,s,0),.62,.3,18,.03); ringof('nut',G(x,z,.3),(0,s,0),.48,8,.06,.07,stud=False)
    for y in(-306.0,-310.65,-315.3):
        for z in(9.,13.1): x=float(np.interp(z,[7.9,10.15,12.4,14.4],[29.45,30.2,30.5,30.2])); disc('cast',(x-.12,y,z),(1,0,.0 if z>10 else -.3),.55,.34,18,.03); ringof('nut',(x+.22,y,z-(.1 if z<10 else 0)),(1,0,.0 if z>10 else -.3),.42,8,.055,.06,stud=False)
    for y in(-305.2,-310.65,-316.1): ext('cast',[(20.2,-.3),(29.1,-.3),(29.1,1.35),(28.0,4.6),(27.45,4.3),(26.7,3.2),(22.1,3.2),(20.85,4.8),(20.3,5.4),(20.2,1.35)],lambda u,v,d,y=y:(u,y+d,v),-.09,.09); bx('cast',20.2,29.1,y-.35,y+.35,1.28,1.38)
    for x in(20.3,29.0): bx('cast',x-.06,x+.06,-316.4,-304.9,-.3,1.35)
    turn('cast',[(1.25,3.2),(1.25,1.95),(1.55,1.93),(1.55,1.62),(1.53,1.6),(1.55,1.58),(1.55,1.3),(1.0,1.28),(1.0,-.3)],(24.4,-310.65,0),(0,0,1),24) if 0 else pipe('cast',[(24.4,-309.0,3.2),(24.4,-309.0,-.3)],1.1,22,cap=False); flange('cast',(24.4,-309.0,1.75),UP,1.1,1.45,.16,14,.08,24)
    # eduction trunk from the slanting mouth of the turbine up over the top into the hood; sluice valve frame between the two
    st=[((8.9,17.75),(14.05,7.8),-307.95,-318.05),((10.7,19.5),(14.65,8.75),-307.0,-317.9),((12.55,20.75),(15.3,11.3),-306.1,-317.7),((14.6,21.65),(16.0,13.9),-305.1,-317.5),((17.05,22.0),(17.05,15.3),-304.05,-317.25)]
    LL=[]
    for T,B,a,b in st: T,B=V(*T),V(*B); e=unit(T-B); LL.append([(B[0]+e[0]*v,u,B[1]+e[1]*v) for u,v in rr(b,a,0,float(np.linalg.norm(T-B)),.7,3)])
    n=16; A=np.asarray(LL); s=np.linalg.norm(np.diff(A,axis=1),axis=2)[0]; loops('shell',LL)
    F=lambda u,v,d:(16.05+d,u,v); lp=lambda o:rr(-317.45-o,-304.3+o,14.9-o,22.0+o,.6,3); skin('cast',F,[(-.55,0),(-.55,.42),(-.33,.42),(-.33,.12),(.33,.12),(.33,.42),(.55,.42),(.55,0)],lp); [nut('nut',F(u,v,q*.55),(q,0,0),.09,.1,False) for u,v in along(rr(-317.45,-304.3,14.9,22.0,.6,3),.9,.25) for q in(1,-1) if v>21 or q<0]
    pad('cast',rr(-317.9,-303.85,15.0,21.9,.3),lambda u,v,d:(16.05+d,u,v),-.2,.2,.05) if 0 else None
    for y in(-315.4,-306.3): pad('cast',rr(15.7,16.4,y-.35,y+.35,.08),ID,22.1,22.95,.04); pipe('steel',[(16.05,y,22.9),(16.05,y,23.35)],.12,8)
    pipe('steel',[(16.05,-315.6,22.75),(16.05,-303.0,22.75)],.09,8); turn('dkpump',[(0,-.75),(.4,-.75),(.55,-.6),(.55,.6),(.4,.75),(0,.75)],(16.05,-302.3,22.5),BOW,18); bx('cast',15.4,16.7,-303.7,-301.7,21.75,21.95); bx('cast',15.95,16.15,-304.3,-301.7,20.9,21.8)
    # circulating water out: from the top of the forward water box to the ship's side through a taper and two valves
    P=[(27.0,-302.2,11.6),(27.0,-299.3,11.6),(27.85,-296.0,17.6),(27.85,-285.2,17.6),(34.4,-285.2,17.6)]; pipe('cast',P,1.86,28,bend=2.5,nb=6,cap=False); turn('cast',[(2.2,-.25),(2.2,0),(1.86,0)],(27.0,-302.0,11.6),BOW,28); ringof('nut',(27.0,-302.0,11.6),BOW,2.04,16,.09,.1,stud=False); flange('cast',(27.85,-291.0,17.6),BOW,1.86,2.25,.14,20,.09,28); flange('cast',(33.9,-285.2,17.6),(1,0,0),1.86,2.25,.14,20,.09,28)
    loops('cast',[[(x,-285.2+u,17.6+v) for u,v in sup(a,b,k)] for x,a,b,k in((34.0,1.86,1.86,2),(35.6,2.05,1.82,2.3),(37.6,2.55,1.7,3),(39.4,2.95,1.6,5))]); G=lambda u,v,d:(39.4+d,-285.2+u,17.6+v); [skin('cast',G,[(a,0),(a,.3),(a+.2,.3),(a+.2,0)],lambda o:rr(-2.95-o,2.95+o,-1.6-o,1.6+o,.4,3)) for a in(0,.22,3.9)]; bolts(G,rr(-2.95,2.95,-1.6,1.6,.4,3),.62,.42,.085,.15); pad('cast',rr(-2.95,2.95,-1.6,1.6,.4,3),G,.4,6.3,.08)
    for y in(-283.7,-286.7): turn('cast',[(1.4,19.1),(1.4,19.5),(1.65,19.52),(1.65,19.85),(.6,20.1),(.45,20.6),(.2,20.65)],(41.6,y,0),UP,26); ringof('nut',(41.6,y,19.85),UP,1.5,14,.08,.09); pipe('steel',[(41.6,y,20.6),(41.6,y,21.9)],.1,8); handwheel('steel',(41.6,y,21.5),UP,1.0,6)
    bx('frame',26.0,45.,-288.0,-287.7,15.0,15.5) if 0 else None
# ---------------- wing shafts and their thrust blocks
def thrust():
    """shaft of the wing propeller: fourteen collars in two groups of seven, each against its own horseshoe on two long screws (Fig. 60; The Shipbuilder, p. 56)"""
    X=lambda y:16.9+(YL-y)*.0149; Zs=lambda y:1.15+(YL-y)*.0084; x=X(-287); z=Zs(-287); pipe('steel',[(X(YL),YL,Zs(YL)),(X(YA),YA,Zs(YA))],1.125,28,cap=False); pad('cast',rr(x-2.85,x+2.85,-298.2,-275.5,.2),ID,-.35,.35,.06)
    for s in(1,-1): pad('cast',rr(*sorted((x+s*2.2,x+s*2.85)),-298.0,-275.7,.1),ID,.35,.95,.04); pipe('steel',[(x+s*2.5,-297.9,1.55),(x+s*2.5,-275.8,1.55)],.12,8)
    arc=[(2.0*math.cos(a),2.0*math.sin(a)) for a in np.linspace(-.02,PI+.02,13)]+[(-2.0,-.55),(-1.17,-.55)]+[(1.17*math.cos(a),1.17*math.sin(a)) for a in np.linspace(PI,0,11)]+[(1.17,-.55),(2.0,-.55)]
    for y0 in(-295.9,-285.0):
        for k in range(7):
            y=y0+k*1.06; turn('steel',[(1.12,-.14),(1.66,-.14),(1.70,-.1),(1.70,.1),(1.66,.14),(1.12,.14)],(x,y,z),BOW,28); q=y+.53
            if k==6: continue
            ext('cast',arc,lambda u,v,d:(x+u,q+d,z+v),-.24,.24); turn('bronze',[(1.13,-.31),(1.6,-.31),(1.6,.31),(1.13,.31)],(x,q,z),BOW,18,-90,90,ref=(0,0,1))
            for s in(1,-1): pad('cast',rr(*sorted((x+s*1.85,x+s*2.85)),1.2,1.95,.1),AL,q-.24,q+.24,.03); [nut('nut',(x+s*2.5,q+j*.24,1.55),(0,j,0),.2,.19,False) for j in(1,-1)]
            pipe('copper',[(x+.0,q,z+2.0),(x,q,z+2.45)],.03,5,cap=False); turn('brass',[(.09,0),(.09,.12),(.05,.16)],(x,q,z+1.98),UP,8)
        pipe('copper',[(x,y0-.2,z+2.45),(x,y0+6.6,z+2.45)],.05,6)
    def plummer(y,w=.95):
        a,b=X(y),Zs(y); pad('cast',[(a-2.3,-.35),(a+2.3,-.35),(a+1.95,.3),(a+1.95,b-.05),(a-1.95,b-.05),(a-1.95,.3)],AL,y-w,y+w,.06); pad('cast',[(a-1.95,b+.02),(a+1.95,b+.02),(a+1.95,b+.5),(a+1.35,b+.62),(a+.75,b+1.42),(a-.75,b+1.42),(a-1.35,b+.62),(a-1.95,b+.5)],AL,y-w,y+w,.08); [nut('nut',(a+s*1.62,y+q*w*.55,b+.52),UP,.19,.26) for s in(1,-1) for q in(1,-1)]; turn('brass',[(.2,0),(.2,.1),(.13,.13),(.13,.42),(0,.46)],(a,y,b+1.4),UP,12); pipe('copper',[(a,y+.3,b+1.4),(a,y+.3,b+1.75),(a+2.1,y+.3,b+1.75),(a+2.1,y+.3,-.2)],.05,6,bend=.25,nb=2,cap=False)
    for y in(-286.95,-276.3,-297.4): plummer(y,.62)
    for y in(-303.4,-313.8): plummer(y)
    for y in(-300.0,-318.3): turn('steel',[(1.12,-.5),(1.7,-.5),(1.73,-.46),(1.73,-.02),(1.70,0),(1.73,.02),(1.73,.46),(1.7,.5),(1.12,.5)],(X(y),y,Zs(y)),BOW,32); [ringof('nut',(X(y),y+q*.5,Zs(y)),(0,q,0),1.36,9,.16) for q in(1,-1)]
    turn('cast',[(2.5,0),(2.5,.18),(1.85,.2),(1.85,.5),(1.6,.55),(1.6,.8),(1.12,.8)],(X(YA),YA,Zs(YA)),BOW,28); ringof('nut',(X(YA),YA+.18,Zs(YA)),BOW,2.18,14,.09); turn('cast',[(2.5,0),(2.5,.18),(1.85,.2),(1.85,.4),(1.12,.4)],(X(YL),YL,Zs(YL)),AFT,28)
# ---------------- pumps and evaporators, drawn standing at the origin
def circ():
    """circulating pump of the builders' own make (Fig. 63): gunmetal casing split along the shaft, driven by a small open compound engine. The engine lies towards +y, the water leaves towards -x"""
    A=6.05; n=34; L=[]
    for i in range(n+1):      # the casing winds round the shaft and widens towards the outlet
        f=i/n; a=math.radians(237-f*335); ro=np.interp(f,[0,.17,.44,.7,.88,1.],[3.3,3.5,3.5,3.66,4.0,4.1]); w=np.interp(f,[0,.44,.7,1.],[.58,.82,1.0,1.2]); q=[(1.3,-w*.98),(ro-w*1.1,-w)]+[(ro-w*1.1+w*1.1*math.cos(b),w*math.sin(b)) for b in np.linspace(-1.25,1.25,7)]+[(ro-w*1.1,w),(1.3,w*.98)]; L.append([(r_*math.cos(a),y,A+r_*math.sin(a)) for r_,y in q])
    loops('gunm',L,(1,1)); d=unit((-.807,0,-.589)); c=V(-2.02,0,1.54); pipe('gunm',[(1.5,0,3.15),(-.35,0,2.55),c],1.24,24,bend=1.4,nb=5); turn('gunm',[(1.2,-.5),(1.27,-.24),(1.52,-.22),(1.52,0),(1.2,0)],c,d,26); ringof('nut',c-d*.22,-d,1.39,14,.07,.08,stud=False)
    for s in(1,-1):          # water reaches the wheel from both sides
        loops('gunm',[[(u,s*v,A+z) for u,v in rr(-h,h,.4,y,min(.5,(y-.4)*.45),4)] for z,h,y in((1.3,.5,1.0),(1.18,.95,1.35),(.78,1.32,1.78),(0,1.5,1.98),(-1.5,1.5,2.2),(-3.0,1.5,2.4),(-4.1,1.48,2.42))],(1,1)); turn('gunm',[(.62,1.9),(.62,2.28),(.45,2.32),(.45,2.5),(.2,2.52)],(0,0,A),(0,s,0),20); ringof('nut',(0,s*2.3,A),(0,s,0),.53,6,.06,.1); disc('gunm',(0,s*2.3,A-2.1),(0,s,0),.62,.14,18,.03) if s<0 else None
    loops('gunm',[[(u,v,z) for u,v in rr(-h,h,-y,y,min(.6,h*.6),4)] for z,h,y in((2.1,1.49,2.43),(1.35,1.46,2.38),(.75,1.2,1.95),(.36,.7,1.25),(.18,.25,.5))],(1,1))
    turn('gunm',[(1.25,1.5),(1.25,2.62),(1.55,2.64),(1.55,2.84),(1.2,2.84)],(0,0,1.42),BOW,26); ringof('nut',(0,2.64,1.42),AFT,1.42,14,.07,.08,stud=False)
    skin('gunm',ID,[(A-.12,0),(A-.12,.24),(A+.12,.24),(A+.12,0)],lambda o:rnd([(-3.45-o,-.6-o*.4),(-1.45-o,-.72-o),(-1.45-o,-1.9-o),(1.45+o,-1.9-o),(1.45+o,-.86-o),(3.6+o,-.8-o*.4),(3.6+o,.8+o*.4),(1.45+o,.86+o),(1.45+o,1.9+o),(-1.45-o,1.9+o),(-1.45-o,.72+o),(-3.45-o,.6+o*.4)],.12,2),(1,1)); [nut('nut',(x,y,A+.12),UP,.07,.09) for x,y in((3.72,.5),(3.72,-.5),(-3.57,.4),(-3.57,-.4),(1.58,1.2),(1.58,-1.2),(-1.58,1.2),(-1.58,-1.2),(1.0,2.02),(-1.0,2.02),(1.0,-2.02),(-1.0,-2.02),(2.6,.95),(2.6,-.95),(-2.5,.85),(-2.5,-.85))]
    for s in(1,-1): pipe('copper',[(0,s*.35,A+3.1),(0,s*1.3,A+2.75),(0,s*1.95,A+1.9),(0,s*2.15,A+.6)],.045,6,bend=.35,nb=3,cap=False)
    turn('brass',[(.1,0),(.1,.2),(.16,.23),(.16,.36),(.05,.4),(0,.4)],(0,0,A+3.44),UP,10); bx('gunm',-1.25,1.25,-2.95,-2.3,2.95,3.1); [bx('pump',*sorted((s*.8,s*1.2)),-2.95,-2.5,0,2.95) for s in(1,-1)]; [nut('nut',(x,-2.72,3.1),UP,.08,.1) for x in(-1.,1.)]
    # seat and bed
    [bx('pump',*sorted((s*1.62,s*1.72)),2.95,9.5,0,4.4) for s in(1,-1)]; [bx('pump',-1.7,1.7,y-.05,y+.05,3.0,4.4) for y in(3.0,5.6,9.45)]; [ext('pump',[(1.7*s,0),(2.45*s,0),(1.7*s,4.3)],AL,y-.05,y+.05) for s in(1,-1) for y in(3.2,5.6,9.2)]; pad('pump',rr(-2.1,2.1,2.25,9.6,.1),ID,4.38,4.6,.04); pad('pump',rr(-1.7,1.7,2.3,9.5,.15),ID,4.6,5.2,.06); [nut('nut',(s*1.88,y,4.6),UP,.09,.11) for s in(1,-1) for y in np.arange(2.6,9.5,1.3)]
    pipe('steel',[(0,1.6,A),(0,9.35,A)],.19,12); turn('steel',[(0,-.2),(.6,-.2),(.6,-.02),(.58,0),(.6,.02),(.6,.2),(0,.2)],(0,2.76,A),BOW,20); turn('pump',[(.19,-.1),(.8,-.1),(.8,.1),(.19,.1)],(0,3.3,A),BOW,24); turn('steel',[(.8,-.13),(.98,-.13),(.98,.13),(.8,.13)],(0,3.3,A),BOW,28)
    for y in(3.85,6.5,9.05): pad('pump',[(-.8,5.18),(.8,5.18),(.66,5.95),(.36,6.6),(-.36,6.6),(-.66,5.95)],AL,y-.3,y+.3,.05); [nut('nut',(s*.5,y,6.38),UP,.1,.16) for s in(1,-1)]; turn('brass',[(.09,0),(.09,.2),(0,.24)],(0,y,6.6),UP,8)
    for y,a in((5.2,.75),(7.75,.75+PI)):
        sy,cz=.62*math.sin(a),.62*math.cos(a); pin=(sy,y,A+cz); e=V(math.sin(a),math.cos(a)); f=V(e[1],-e[0])
        for q in(-.36,.36): ext('steel',[tuple(e*(-.55)+f*.34),tuple(e*(-.55)-f*.34),tuple(e*.86-f*.3),tuple(e*.86+f*.3)],lambda u,v,d,y=y+q:(u,y+d,A+v),-.1,.1)
        turn('steel',[(0,-.4),(.18,-.4),(.18,.4),(0,.4)],pin,BOW,12); zc=A+cz+math.sqrt(2.55**2-sy*sy); turn('bronze',[(.18,-.22),(.34,-.22),(.34,.22),(.18,.22)],pin,BOW,14); [nut('nut',(pin[0]+s*.27,y,pin[2]-.3),(0,0,-1),.08,.1) for s in(1,-1)]; pipe('steel',[pin,(0,y,zc)],[.17,.11],9,cap=False); pad('steel',rr(-.3,.3,zc-.25,zc+.3,.06),AL,y-.24,y+.24,.03); pipe('steel',[(0,y,zc+.2),(0,y,10.8)],.12,10,cap=False); pad('steel',rr(-.62,-.28,zc-.42,zc+.42,.04),AL,y-.3,y+.3,.03); turn('brass',[(.3,-.3),(.3,0),(.17,.02)][::-1],(0,y,10.7),(0,0,-1),12)
        pad('pump',[(-1.75,5.18),(-.85,5.18),(-.68,8.0),(-.64,10.75),(-1.0,10.75),(-1.12,9.0)],AL,y-.4,y+.4,.05); pad('slide',rr(-.66,-.6,7.6,9.7,.01),AL,y-.34,y+.34,.01)
    for y in(3.95,6.5,9.05): pipe('steel',[(1.3,y,5.2),(1.3,y,10.75)],.13,10,cap=False); [nut('nut',(1.3,y,z),(0,0,q),.18,.2,False) for z,q in((5.2,1),(10.7,-1))]
    pad('pump',rr(-1.2,1.55,3.75,9.75,.35,3),ID,10.7,12.35,.1); [(turn('pump',[(r+.12,12.3),(r+.12,12.5),(r+.08,12.55),(r*.4,12.6),(r*.35,12.72),(0,12.74)],(0,y,0),UP,22),ringof('nut',(0,y,12.5),UP,r,n,.06,.07)) for y,r,n in((5.2,1.06,14),(7.75,.72,10),(9.15,.42,7))]
    F=lambda u,v,d:(1.55+d,u,v); pad('pump',rr(5.5,7.5,10.95,12.05,.12),F,0,.35,.04); globe((1.75,8.6,11.6),BOW,.13,'pump',up=(1,0,0)); [turn('brass',[(.07,0),(.07,.14),(.04,.18),(.04,.32),(0,.34)],F(y,10.95,0),(1,0,0),8) for y in(4.6,8.3)]
    bx('brass',-1.35,-1.18,4.6,8.4,9.95,10.3); [pipe('copper',[(-1.26,y,9.95),(-1.2,y,8.3),(-.9,y,7.0)],.02,4,cap=False) for y in(4.8,5.6,7.35,8.15)]
    for y,x in((4.3,.62),(9.15,.0)): pipe('steel',[(x*.3,y,A+.2),(x*.2,y,8.7),(0,y,10.75)],.06,7,cap=False); turn('steel',[(.2,-.12),(.5,-.12),(.5,.12),(.2,.12)],(.12,y,A+.1),BOW,14)
def airpump():
    """Weir "Dual" air pump (Fig. 64): one steam cylinder over the first barrel, a rocking beam works the second. The barrels, gunmetal under the paint, stand on the tank top, below the plates"""
    pad('pump',rr(-1.95,1.95,-5.75,1.95,1.9,5),ID,-4.8,-4.35,.06); pad('pump',rr(-1.95,1.95,-5.75,1.95,1.9,5),ID,-1.5,-1.0,.06)
    for y in(0,-3.8):
        turn('pump',[(1.9,-4.35),(1.9,-4.12),(1.6,-4.08),(1.6,-1.78),(1.9,-1.74),(1.9,-1.5)],(0,y,0),UP,30); disc('pump',(1.45,y,-2.85),(1,0,0),.78,.42,20,.03); ringof('nut',(1.87,y,-2.85),(1,0,0),.65,10,.055,.06,stud=False)
        turn('brass',[(.52,-1.0),(.52,-.72),(.3,-.68),(.3,-.35),(.17,-.3)],(0,y,0),UP,14); [nut('nut',(1.76*math.cos(a),y+1.76*math.sin(a),-1.0),UP,.085,.1) for a in np.linspace(0,2*PI,14,endpoint=False) if abs(y+1.76*math.sin(a)+1.9)>.7]
    for x in(-1.2,1.2):
        for y in(-1.15,1.15): pipe('steel',[(x,y,-1.0),(x,y,3.2)],.13,9,cap=False); nut('nut',(x,y,-1.0),UP,.2,.2,False)
    turn('pump',[(.2,2.95),(.9,3.0),(1.55,3.05),(1.55,3.3),(1.2,3.34)],(0,0,0),UP,26); turn('pale',[(1.2,3.32),(1.25,3.36),(1.25,5.0),(1.2,5.04)],(0,0,0),UP,28); turn('band',[(1.25,4.1),(1.27,4.11),(1.27,4.25),(1.25,4.26)],(0,0,0),UP,28); turn('pump',[(1.2,5.0),(1.42,5.02),(1.42,5.24),(.35,5.4),(.28,5.56),(0,5.58)],(0,0,0),UP,26); ringof('nut',(0,0,5.24),UP,1.28,12,.065,.075,stud=False)
    pipe('steel',[(0,0,-.7),(0,0,3.05)],.16,12,cap=False); pipe('steel',[(0,-3.8,-.7),(0,-3.8,.95)],.16,12,cap=False)
    for x in(-.42,.42): pad('steel',[(.42,.62),(.55,.9),(.42,1.18),(-1.0,1.38),(-1.9,1.46),(-2.8,1.38),(-4.22,1.18),(-4.35,.9),(-4.22,.62),(-2.8,.42),(-1.9,.34),(-1.0,.42)],lambda u,v,d,x=x:(x+d,u,v),-.09,.09,.03)
    for y,r in((0,.2),(-1.9,.26),(-3.8,.2)): turn('steel',[(0,-.66),(r,-.66),(r+.02,-.62),(r+.02,.62),(r,.66),(0,.66)],(0,y,.9),(1,0,0),14)
    for x in(-.95,.95): pad('pump',[(-3.0,-1.0),(-.8,-1.0),(-1.55,1.3),(-2.25,1.3)],lambda u,v,d,x=x:(x+d,u,v),-.1,.1,.03)
    pad('pump',rr(-3.0,-.8,-1.0,-.85,.02),lambda u,v,d:(d,u,v),-1.05,1.05,.02)
    turn('pump',[(0,-.8),(.56,-.8),(.56,-.64),(.42,-.62),(.42,.62),(.56,.64),(.56,.8),(0,.8)],(1.35,-1.35,4.0),BOW,18); bx('pump',.6,1.2,-1.6,-1.0,3.6,4.4); [ringof('nut',(1.35,-1.35+q*.8,4.0),(0,q,0),.46,8,.05,.05,stud=False) for q in(1,-1)]; [pipe('steel',[(x,y,-.9),(x,y,3.5)],.05,6,cap=False) for x,y in((1.35,-1.7),(1.05,-1.45))]; globe((1.35,-1.35,4.75),UP,.13,'pump',up=(1,0,0))
    pipe('pump',[(1.15,-2.75,-1.0),(1.15,-2.75,.5),(1.15,-1.05,.5),(1.15,-1.05,-1.0)],.36,14,bend=.8,nb=5,cap=False); [turn('pump',[(.36,0),(.6,0),(.6,.12),(.36,.12)],(1.15,y,-1.0),UP,14) for y in(-2.75,-1.05)]
def evaporator():
    """Quiggin evaporator (Fig. 68): cast iron shell lagged in hair felt under galvanized sheet, bolted door towards +y"""
    turn('pump',[(1.0,.42),(2.1,.45),(2.25,.55),(2.25,.72),(2.18,.76)],(0,0,0),UP,36); turn('galvs',[(2.16,.74),(2.2,.8),(2.2,4.72),(1.87,5.72),(1.85,5.76)],(0,0,0),UP,36); turn('pump',[(1.85,5.72),(2.14,5.74),(2.14,5.90),(2.12,5.92),(2.14,5.94),(2.14,6.1),(1.8,6.14)],(0,0,0),UP,36); ringof('nut',(0,0,6.1),UP,2.0,24,.065,.075,stud=False)
    turn('galvs',[(1.80,6.12),(1.85,6.18),(1.85,9.86),(1.88,9.88),(1.88,9.95),(1.8,9.97),(1.76,9.9),(0,9.9)],(0,0,0),UP,36); [turn('band',[(r,z),(r+.02,z+.01),(r+.02,z+.13),(r,z+.14)],(0,0,0),UP,36) for r,z in((2.2,2.75),(2.2,4.5),(1.85,7.85))]
    for a in(45,135,225,315): a=math.radians(a); e=V(math.cos(a),math.sin(a),0); f=V(-e[1],e[0],0); ext('pump',[(1.35,0),(2.45,0),(2.45,.12),(2.2,.6),(1.6,.6)],lambda u,v,d:e*u+f*d+V(0,0,v),-.32,.32)
    G=lambda u,v,d:(-u,d,v); pad('pump',rr(-1.45,1.45,1.2,4.55,.3,3),G,.9,2.42,.06); pad('pump',rr(-1.56,1.56,1.08,4.67,.34,3),G,2.36,2.52,.03); B=rr(-1.54,1.54,1.1,4.65,.34,4); skin('pump',G,[(2.54,0),(2.66,0),(2.69,-.05),(2.70,-.24),(2.77,-.36),(2.84,-.62),(2.87,-1.0)],lambda o:rr(-1.54-o,1.54+o,1.1-o,4.65+o,max(.06,.34+o),4),(0,1)); bolts(G,B,.42,2.69,.055,-.13); KEEP.add(CID[0]); o=[(.44*math.cos(a),.22*math.sin(a)) for a in np.linspace(0,2*PI,28,endpoint=False)]; loops('brass',[[G(u,2.95+v,d) for u,v in o] for d in(2.86,2.905)]); add('ovalp',[G(u,2.95+v,2.905) for u,v in o],[tuple(range(28))[::-1]],[[(.5+u/.88,.5+v/.44) for u,v in o][::-1]]); [turn('steel',[(0,-.2),(.07,-.2),(.07,.2),(0,.2)],G(1.72,z,2.5),UP,8) for z in(1.7,4.05)]
    turn('pump',[(0,.32),(.42,.32),(.48,.26),(.48,0)][::-1],(0,2.12,.72),BOW,16); ringof('nut',(0,2.44,.72),BOW,.34,6,.05,.05,stud=False)
    for x in(-1.05,-.62,-.19):
        y=math.sqrt(1.85**2-x*x)+.26; turn('bronze',[(.17,-.24),(.17,.2),(.1,.26),(.06,.4)],(x,y,9.1),UP,10); pipe('bronze',[(x,y-.3,9.1),(x,y,9.1)],.09,7); handwheel('brass',(x,y,9.62),UP,.21,4); pipe('steel',[(x,y,9.5),(x,y,6.75)],.028,5); handwheel('brass',(x,y,6.85),UP,.21,4)
    pipe('bronze',[(-1.2,1.85,9.1),(-.05,1.95,9.1)],.12,8)
    turn('pump',[(.62,0),(.62,.14),(.45,.17),(.45,.7)],(1.7,.0,8.8),(1,0,0),16); pipe('pump',[(2.0,0,8.8),(2.55,0,8.8),(2.55,0,9.9)],.45,16,bend=.5,nb=5,cap=False); turn('pump',[(.45,9.9),(.7,9.92),(.7,10.12),(.3,10.3),(.12,10.34)],(2.55,0,0),UP,18); pipe('steel',[(2.55,0,10.3),(2.55,0,10.75)],.06,7); handwheel('brass',(2.55,0,10.65),UP,.32,5)
    dial((.62,1.80,7.95),(.33,.94,0),.24,0); torus('copper',(.95,1.72,7.3),(.45,.9,0),.2,.035,16,6); pipe('copper',[(.75,1.8,7.7),(.78,1.8,7.3)],.035,6); pipe('copper',[(1.15,1.62,7.3),(1.5,1.4,7.1),(1.6,1.4,5.6),(2.0,1.35,5.2),(2.0,1.35,4.4)],.05,7,bend=.3,nb=3,cap=False)
    pad('pump',rr(-.42,.42,2.6,3.9,.1),lambda u,v,d:(2.1+d,u,v),0,.75,.05); turn('pump',[(.32,0),(.32,.1),(.12,.16),(.12,.3),(0,.3)],(2.5,0,3.9),UP,12); pipe('copper',[(2.5,0,2.6),(2.5,0,1.6),(2.0,0,1.6)],.08,7,bend=.25,nb=2,cap=False); pipe('bulbg',[(-2.02,1.2,2.6),(-2.02,1.2,4.2)],.04,6); [turn('brass',[(.08,-.13),(.08,.13)],(-2.02,1.2,z),UP,8) for z in(2.55,4.25)]; [pipe('brass',[(-1.85,1.05,z),(-2.02,1.2,z)],.05,6) for z in(2.55,4.25)]
    globe((-2.45,.6,.95),(1,0,0),.13,'bronze',up=BOW); pipe('bronze',[(-2.0,.6,.95),(-2.75,.6,.95),(-2.75,.6,-.1)],.12,8,bend=.25,nb=2,cap=False)
def oilcooler():
    """cooler of the forced lubrication: salt water in tubes, oil round them"""
    turn('pump',[(0,.0),(1.05,.0),(1.05,.18),(.86,.22),(.86,.75),(1.06,.78),(1.06,1.06),(.84,1.08)],(0,0,0),UP,26); turn('pump',[(.84,1.05),(.84,6.2)],(0,0,0),UP,26); turn('pump',[(.84,6.18),(1.06,6.2),(1.06,6.34),(1.04,6.36),(1.06,6.38),(1.06,6.52),(.9,6.55),(.86,6.95),(.5,7.2),(0,7.25)],(0,0,0),UP,26); ringof('nut',(0,0,6.52),UP,.97,14,.055,.06,stud=False); ringof('nut',(0,0,1.06),UP,.97,14,.055,.06,stud=False)
    for z,q in((1.75,1),(5.5,1)): turn('pump',[(.3,.7),(.3,1.1),(.48,1.12),(.48,1.3),(.26,1.3)],(0,0,z),(1,0,0),14); pipe('copper',[(1.25,0,z),(1.7,0,z),(1.7,0,z-1.2 if z>3 else -.2)],.24,10,bend=.4,nb=3,cap=False)
    for y in(-.45,.45): turn('brass',[(.05,0),(.05,.5),(0,.52)],(.7,y,3.5),(1,0,0),8)
    pipe('pump',[(0,.7,.55),(0,1.4,.55),(0,1.4,-.2)],.28,10,bend=.4,nb=3,cap=False)
def distiller():
    """still: steam in at the top, cooling water round the coils, fresh water out below"""
    turn('pump',[(0,-2.3),(.55,-2.2),(.8,-1.9),(1.0,-1.88),(1.0,-1.6),(.78,-1.58)],(0,0,0),UP,24); turn('copper',[(.78,-1.6),(.78,1.6)],(0,0,0),UP,26); turn('pump',[(.78,1.58),(1.0,1.6),(1.0,1.88),(.8,1.9),(.6,2.25),(0,2.4)],(0,0,0),UP,24); ringof('nut',(0,0,1.88),UP,.9,12,.05,.055,stud=False); [turn('band',[(.78,z),(.81,z+.01),(.81,z+.12),(.78,z+.13)],(0,0,0),UP,26) for z in(-.8,.7)]
    for z in(-1.0,1.0): bx('pump',-.7,.7,-1.9,-.5,z-.08,z+.08); torus('pump',(0,0,z),UP,.86,.09,24,5)
    turn('brass',[(.2,0),(.2,.4),(.12,.45),(.12,.8)],(.0,.6,-1.95),(0,0,-1),10)
# ---------------- wings, tanks, pipes
def wings():
    for s in(1,-1):
        P=[(s*35.5,-294.6),(s*35.5,-302.4)]
    rep('pcirA',circ,[(35.5,-294.6,0,0.),(-35.5,-302.4,0,180.)],solids=[(-3.6,4.2,-1.25,1.25,1.2,9.6),(-1.6,1.6,-2.95,2.9,0,7.4),(-2.15,1.8,2.2,9.8,0,12.7)]); rep('pcirB',mirrored(circ),[(-35.5,-294.6,0,0.),(35.5,-302.4,0,180.)],solids=[(-4.2,3.6,-1.25,1.25,1.2,9.6),(-1.6,1.6,-2.95,2.9,0,7.4),(-1.8,2.15,2.2,9.8,0,12.7)])
    A=[(-318.0,0),(-302.4,0)]; rep('pairA',airpump,[(14.1,y,0,0.) for y,_ in A],solids=[(-1.7,1.9,-5.5,1.6,0,5.5)]); rep('pairB',mirrored(airpump),[(-14.1,y,0,0.) for y,_ in A],solids=[(-1.9,1.7,-5.5,1.6,0,5.5)])
    rep('pdup',lambda:duplex(dome=False),[(22.5,-288.1,0,0.),(29.1,-288.1,0,180.),(-22.5,-288.1,0,180.),(-29.1,-288.1,0,0.)],solids=[(-1.0,1.05,-2.1,2.1,0,7.0)]); rep('pevf',scaled(duplex,.62),[(38.0,-317.6,0,180.)],solids=[(-.62,.66,-1.3,1.75,0,4.4)])
    rep('peva',evaporator,[(22.95,-325.9,0,0.),(29.3,-325.9,0,0.),(35.35,-325.9,0,0.)],solids=[(-2.2,2.2,-2.2,2.2,0,10.),(-1.7,1.7,1.,2.8,1.0,4.7),(2.1,2.9,-.5,.5,2.6,4.0)]); rep('pdis',distiller,[(26.15,-326.2,12.2,0.),(32.4,-326.2,12.2,0.)],solids=[(-1.,1.,-1.,1.,-2.3,2.4)])
    rep('poil',scaled(single,.55),[(-36.2,-326.2,0,90.),(-33.3,-326.2,0,90.),(-30.4,-326.2,0,90.)],solids=[(-.72,1.45,-.75,.75,0,5.8)]); rep('pcool',oilcooler,[(-26.9,-326.0,0,0.),(-23.6,-326.0,0,0.)],solids=[(-1.05,1.8,-1.05,1.4,0,7.2)])
    for x,y in((14.1,-318.0),(14.1,-302.4),(-14.1,-318.0),(-14.1,-302.4)): plaque((x,y-1.252,4.55),AFT,.9,.3,WEIR)
    for s in(1,-1):      # tanks that take the condensate, abaft the bulkhead
        x0,x1=sorted((s*22.2,s*30.4)); tank('pump',x0,x1,-282.6,-276.9,.35,8.9); [bx('pump',x0+.1,x1-.1,y,y+.4,0,.35) for y in(-282.3,-279.9,-277.5)]; F=lambda u,v,d:(s*26.3+u,-279.7+v,8.95+d); pad('pump',rr(-1.1,1.1,-.85,.85,.5,4),F,0,.18,.04); bolts(F,rr(-1.1,1.1,-.85,.85,.5,4),.55,.18,.06,-.14)
        q=s*22.2; y=-282.6; [turn('brass',[(.07,-.12),(.07,.12)],(q+s*.9,y-.2,z),UP,8) for z in(2.2,7.0)]; pipe('bulbg',[(q+s*.9,y-.2,2.2),(q+s*.9,y-.2,7.0)],.035,6); [pipe('brass',[(q+s*.9,y,z),(q+s*.9,y-.2,z)],.045,6) for z in(2.2,7.0)]
        turn('pump',[(.62,8.9),(.62,9.05),(.85,9.08),(1.0,9.9),(1.05,9.9),(1.05,9.98),(.98,9.98)],(s*23.9,-280.4,0),UP,20); pipe('canv',[(s*23.9,-280.4,13.4),(s*23.9,-280.4,9.4)],.32,12,cap=False); pipe('canv',[(s*23.9,-280.4,13.3),(s*23.9,-290.8,13.3),(s*23.9,-290.8,0)],.32,12,bend=.9,nb=4,cap=False) if 0 else None
def wingpipes():
    # circulating water: sea inlet chest, suction pipe under the engine, delivery to the lower water box
    for y,a in((-282.0,1),(-314.9,-1)):
        turn('pump',[(0,-2.35),(1.3,-2.25),(1.7,-1.9),(1.7,1.9),(1.3,2.25),(0,2.35)],(36.0,y,1.65),(1,0,0),28); turn('pump',[(1.05,2.9),(1.05,3.55),(1.35,3.57),(1.35,3.85),(.5,4.05),(.42,4.6),(.2,4.65)],(35.0,y,0),UP,22); ringof('nut',(35.0,y,3.85),UP,1.2,10,.08,.09); pipe('steel',[(35.0,y,4.6),(35.0,y,6.1)],.1,8); handwheel('steel',(35.0,y,5.6),UP,1.05,6); pipe('pump',[(37.6,y,1.5),(39.6,y,1.1),(42.5,y,.2)],1.35,20,bend=1.,cap=False); [ringof('nut',(36.0+q*2.27,y,1.65),(q,0,0),1.0,10,.07,.07,stud=False) for q in(1,-1)]
        y1,y2=(-291.76,-283.4) if a>0 else(-305.24,-313.5); pipe('pump',[(35.5,y1,1.5),(35.5,y2,1.5)],1.27,22,cap=False); [flange('pump',(35.5,q,1.5),BOW,1.27,1.62,.13,14,.07,22) for q in(y1+a*.13,y2-a*.2)]
        plaque((35.0,y+.0,2.95),(0,a*.0001,1),.9,.3,TAG(4)) if 0 else None
    D=[[(33.5,-294.6,1.55),(32.5,-294.6,.9),(31.6,-294.6,.9),(28.9,-294.8,.9),(25.6,-297.6,.9),(23.0,-300.0,2.2),(22.9,-302.6,4.8)],[(33.5,-302.4,1.55),(32.5,-302.4,.9),(31.6,-302.4,.9),(29.9,-301.5,.9),(27.8,-299.7,1.4),(26.0,-299.9,3.2),(25.9,-302.6,4.8)]]
    for k,P in enumerate(D): pipe('pump',P,1.22,22,bend=1.2,nb=5,cap=False); turn('pump',[(1.55,0),(1.55,.26),(1.22,.28)],(P[-1][0],-302.35,4.8),BOW,22); ringof('nut',(P[-1][0],-302.09,4.8),BOW,1.4,12,.075,.08,stud=False)
    d=unit((-3.3,-2.8,0)); c=V(27.2,-296.23,.9); bellows('pflange',c,d,1.22,1.95,.45,30); [flange('pump',c+d*q,d,1.22,1.55,.08,0,seg=24) for q in(-.72,.72)]
    # steam and exhaust of the pumping engines, overhead under G Deck
    pipe('canv',[(38.9,YL,13.35),(38.9,-318.5,13.35)],.42,16,cap=False,sc=(2,4)); pipe('canv',[(31.6,YL,13.5),(31.6,-300.2,13.5),(29.9,-303.4,13.9)],.34,14,bend=1.2,nb=4,cap=False,sc=(2,4)); [flange('pflange',(38.9,y,13.35),BOW,.42,.68,.09,8,.05,18) for y in(-277.,-289.,-300.,-311.)]; [flange('pflange',(31.6,y,13.5),BOW,.34,.56,.08,0,seg=16) for y in(-279.,-292.)]
    for y in(-286.0,-311.0): b=1 if y>-300 else -1; pipe('canv',[(38.9,y,13.35),(37.5,y,13.35),(37.5,y,11.6),(37.05,y,11.6)],.2,10,bend=.4,nb=3,cap=False); globe((38.1,y,13.35),(1,0,0),.17,'cast',up=(0,0,-1.),wheel='brass')
    for y,z in((-289.4,12.6),(-307.6,12.6)): pipe('canv',[(35.0,y,12.6),(35.0,y,13.5),(31.6,y,13.5)] if y>-300 else [(35.0,y,12.6),(35.0,y,13.5),(32.2,y,13.5),(32.2,-300.6,13.5),(31.6,-299.6,13.5)],.24,10,bend=.45,nb=3,cap=False); turn('pump',[(.24,0),(.46,0),(.46,.14),(.24,.14)],(35.0,y,12.6),UP,14)
    for y in np.arange(-277.5,-317.,-6.): bx('frame',31.0,39.6,y-.05,y+.05,13.95,14.03); [bx('frame',q-.03,q+.03,y-.05,y+.05,12.9 if q>38 else 13.1,14.25) for q in(31.15,32.05,38.4,39.4)]
    # drains and bilge lines along the ship's side, drum on the bulkhead
    pipe('galv',[(39.6,YL,8.9),(39.6,-300.,8.9),(38.2,-326.,8.9)],.22,9,cap=False); pipe('galv',[(39.7,YL,8.2),(39.7,-300.,8.2),(38.3,-326.,8.2)],.14,8,cap=False)
    turn('canv',[(1.85,-2.95),(1.85,2.95)],(19.1,-277.5,18.3),(1,0,0),30,sc=(2,4)); [turn('pflange',[(0,3.55),(.9,3.5),(1.7,3.3),(1.85,3.25),(2.15,3.24),(2.15,2.92),(1.84,2.9)][::-1] if q<0 else [(1.84,2.9),(2.15,2.92),(2.15,3.24),(1.85,3.25),(1.7,3.3),(.9,3.5),(0,3.55)],(19.1,-277.5,18.3),(1,0,0) if q>0 else(-1,0,0),30) for q in(1,)]; turn('pflange',[(1.84,2.9),(2.15,2.92),(2.15,3.24),(1.85,3.25),(1.7,3.3),(.9,3.5),(0,3.55)],(19.1,-277.5,18.3),(-1,0,0),30); [ringof('nut',(19.1+q*3.24,-277.5,18.3),(q,0,0),2.0,18,.08,.09,stud=False) for q in(1,-1)]; [bx('cast',x-.12,x+.12,-277.8,YL,16.1,16.5) for x in(17.4,20.8)]
    for x in(20.4,20.95): pipe('copper',[(x,YA+.3,-.2),(x,YA+.3,14.0)],.09,7,cap=False)
def mains():
    """lagged mains under F Deck and across the after end; the exhaust of the two emergency dynamos comes down the casing"""
    c=lambda P,r,b=1.,n=16:pipe('canv',P,r,n,bend=b,nb=5,cap=False,sc=(2,4))
    c([(27.6,YL,21.6),(27.6,-326.7,21.6),(17.6,-326.7,21.6),(17.6,YA,21.6)],.7,1.6,20); [flange('pflange',(27.6,y,21.6),BOW,.7,1.0,.1,10,.06,20) for y in(-277.,-287.2,-290.,-302.,-314.)]; c([(-27.4,YL,21.75),(-27.4,-321.0,21.75),(-14.,-326.9,21.75),(-14.,YA,21.75)],.45,1.6); [flange('pflange',(-27.4,y,21.75),BOW,.45,.72,.09,8,.05,16) for y in(-278.,-290.,-302.,-314.)]
    c([(-19.6,-317.2,16.3),(-19.6,-320.7,16.3),(19.6,-320.7,16.3),(19.6,-317.2,16.3)],.67,1.5,20); [flange('pflange',(x,-320.7,16.3),(1,0,0),.67,.98,.1,10,.06,20) for x in(-15.2,0.,15.2)]
    c([(9.15,-278.6,84.),(9.15,-278.6,29.9),(19.7,-278.6,29.9),(19.7,-288.6,29.9),(19.7,-288.6,21.6),(27.6,-288.6,21.6)],.55,1.3); turn('cast',[(.6,-1.0),(.95,-1.0),(.95,-.8),(.7,-.76),(.95,-.4),(1.0,0),(.95,.4),(.7,.76),(.95,.8),(.95,1.0),(.6,1.0)],(19.7,-288.6,26.6),UP,20); turn('cast',[(.6,.8),(.6,1.2),(.85,1.22),(.85,1.4),(.3,1.55),(.25,1.9),(0,1.9)],(19.7,-288.6,26.6),(-1,0,0),18); pipe('steel',[(17.9,-288.6,26.6),(17.1,-288.6,26.6)],.08,8); handwheel('steel',(17.3,-288.6,26.6),(1,0,0),.8,5)
    pipe('copper',[(-22.,-319.6,13.4),(24.,-319.6,13.4)],.2,10,cap=False)
    # oil: tank high up on the casing with its fall and return pipes (ten minutes' supply, The Shipbuilder p. 56)
    tank('pump',-19.9,-14.4,-325.3,-322.9,26.3,30.0); [pipe('copper',P,r,8,bend=.5,nb=3,cap=False) for P,r in(([(-18.6,-324.4,26.3),(-18.6,-324.4,17.6),(-18.6,-327.0,17.0),(-24.9,-327.2,8.4),(-24.9,-327.2,5.5),(-25.2,-326.0,5.5)],.17),([(-16.2,-324.4,26.3),(-16.2,-324.4,18.2),(-3.1,-323.0,12.0),(-2.85,-319.7,9.0),(-2.85,-319.7,7.0)],.12),([(-15.4,-322.9,28.6),(-15.4,-322.4,28.6),(-15.4,-322.4,27.0)],.09))]; pipe('bulbg',[(-17.2,-322.72,26.9),(-17.2,-322.72,29.4)],.04,6); [turn('brass',[(.08,-.12),(.08,.12)],(-17.2,-322.72,z),UP,8) for z in(26.8,29.5)]; [pipe('brass',[(-17.2,-322.9,z),(-17.2,-322.72,z)],.05,6) for z in(26.8,29.5)]; bx('frame',-20.4,-14.0,-325.6,-322.7,26.05,26.3); [bx('frame',x-.1,x+.1,YE,-322.7,25.2,26.05) for x in(-19.6,-14.7)]
    # evaporators: steam in, vapour to the stills, fresh water away
    pipe('canv',[(20.6,-327.6,12.),(20.6,-327.6,7.4),(37.6,-327.6,7.4)],.2,10,bend=.6,nb=3,cap=False)
    for x in(22.95,29.3,35.35):
        d=26.15 if x<29 else 32.4; pipe('copper',[(x+2.55,-325.9,10.1),(x+2.55,-325.9,9.9)],.3,10); pipe('copper',[(x+1.9,-325.9,8.8),(x+2.55,-326.6,8.8),(x+2.55,-327.2,8.8),(x+2.55,-327.2,14.45),(d,-327.2,14.45),(d,-326.2,14.5)] if abs(x+2.55-d)>.6 else [(x+2.55,-326.2,8.8),(x+2.55,-327.3,8.8),(x+2.55,-327.3,14.3),(d,-326.2,14.4)],.17,9,bend=.35,nb=3,cap=False)
    for d in(26.15,32.4): pipe('copper',[(d,-325.6,9.0),(d,-325.6,6.9),(d+.35,-327.4,6.9),(d+.35,-327.4,.0)],.08,7,bend=.3,nb=3,cap=False)
    # oil pumps and coolers: suction and delivery along the bulkhead
    pipe('copper',[(-37.4,-327.3,6.4),(-24.9,-327.3,6.4)],.18,9); pipe('copper',[(-37.4,-327.5,1.0),(-23.6,-327.5,1.0)],.18,9); [pipe('copper',[(x,-327.3,6.4),(x,-326.6,6.4),(x,-326.4,5.5)],.1,7,bend=.3,nb=2,cap=False) for x in(-36.2,-33.3,-30.4)]
# ---------------- lifting gear, girders and pillars
def lifting():
    """girders at F Deck height with the four screws that raise the upper casing, driven by one electric motor; chain blocks under E Deck"""
    I=lambda y,z0,z1,x:[(bx('frame',-x,x,y+q*.62-.05,y+q*.62+.05,z0,z1),[bx('frame',-x,x,*sorted((y+q*.62,y+q*1.0)),z,z+.07) for z in(z0,z1-.07)]) for q in(1,-1)]
    I(-315.0,24.1,25.55,14.9); I(-293.1,22.6,23.75,21.); [(bx('frame',s*13.2+q*.5-.04,s*13.2+q*.5+.04,-315.25,-314.75,24.2,31.0),nut('nut',(s*13.2+q*.55,-315.0,z),(q,0,0),.07,.06,False)) for s in(1,-1) for q in(1,-1) for z in(30.45,)]
    for s in(1,-1):
        bx('frame',*sorted((s*6.35-.05,s*6.35+.05)),-316.5,-292.0,24.1,25.55); [bx('frame',s*6.35-.38,s*6.35+.38,-316.5,-292.0,z,z+.08) for z in(24.05,25.5)]
        for y,z in((-315.0,25.55),(-293.1,23.75)):
            c=(s*4.4,y,0); pad('cast',rr(s*4.4-1.35,s*4.4+1.35,y-1.35,y+1.35,.15),ID,z,z+.14,.03); turn('cast',[(1.25,z+.1),(1.05,z+.35),(1.0,25.95),(1.5,26.0),(1.55,26.1),(1.55,26.95),(1.45,27.1),(.62,27.3),(.55,27.7),(.3,27.75)],c,UP,26); pipe('steel',[(c[0],y,25.4),(c[0],y,29.6)],.24,14); [turn('steel',[(.24,0),(.27,.03),(.24,.06)],(c[0],y,27.8+k*.12),UP,10) for k in range(14)]
            pad('cast',rr(y-.6,y+.6,26.05,27.0,.12),lambda u,v,d:(s*(4.4+1.3)+s*d,u,v),0,.8,.05)
        pipe('steel',[(s*6.1,-315.6,26.55),(s*6.1,-292.5,26.55)],.1,8); [pad('cast',rr(s*6.1-.24,s*6.1+.24,25.55,26.85,.06),AL,y-.2,y+.2,.03) for y in(-310.5,-305.2,-300.0)]
        # chain block on the girder under E Deck
        for y in(-312.4,-298.2):
            x=s*13.2; F=lambda u,v,d:(x+d,y+u,v); [ext('dkpump',[(-.95,31.0),(.95,31.0),(.8,30.1),(-.8,30.1)],F,*sorted((q*.42,q*.48))) for q in(1,-1)]; turn('dkpump',[(0,-.35),(.42,-.35),(.48,-.28),(.48,.28),(.42,.35),(0,.35)],F(0,29.4,0),(1,0,0),18); pipe('steel',[F(0,30.2,0),F(0,29.8,0)],.07,6); pipe('steel',[F(-.2,29.2,0),F(0,27.7,0)],.035,5); pipe('steel',[F(.2,29.2,0),F(0,27.7,0)],.035,5); pad('dkpump',rr(-.2,.2,27.2,27.75,.05),F,-.12,.12,.03); pipe('steel',[F(0,27.2,0),F(0,27.0,0),F(.17,26.85,0),F(.17,26.6,0),F(0,26.45,0),F(-.18,26.6,0),F(-.2,26.75,0)],[.06,.06,.065,.07,.07,.06,.03],7); [pipe('steel',[F(q,29.3,.36),F(q,25.4,.36)],.018,4) for q in(-.32,.32)]
        bx('frame',s*13.2-.05,s*13.2+.05,YE,YL,29.9+1.05,31.6); bx('frame',s*13.2-.42,s*13.2+.42,YE,YL,30.9,31.0)
    y=-303.9; bx('frame',-6.3,6.3,y-1.5,y+1.5,25.55,25.68); turn('dkpump',[(0,-1.3),(.5,-1.3),(.62,-1.15),(1.0,-.95),(1.05,-.8),(1.05,.8),(1.0,.95),(.62,1.15),(.5,1.3),(0,1.3)],(-1.4,y,26.85),(1,0,0),26); pad('dkpump',rr(-2.4,-.4,y-1.1,y+1.1,.08),ID,25.68,26.1,.03); pipe('steel',[(-6.3,y,26.85),(6.3,y,26.85)],.11,9); turn('cast',[(.11,-.16),(1.15,-.16),(1.15,.16),(.11,.16)],(1.6,y,26.85),(1,0,0),28); pad('cast',rr(1.05,2.15,y-.5,y+.5,.08),ID,25.68,26.4,.04); [turn('cast',[(0,-.2),(.52,-.2),(.52,.2),(0,.2)],(s*6.1,y,26.7),(1,0,0),16) for s in(1,-1)]; pad('dkpump',rr(-.55,.55,26.2,27.6,.06),lambda u,v,d:(3.6+u,y+d,v),-.3,.3,.03); bx('frame',3.4,3.8,y-.2,y+.2,25.68,26.2)
def duct(m,P,F,d0,d1): ext(m,P,F,d0,d1,(1,1),(4,4)); [skin('band',F,[(d-.05,0),(d-.05,.13),(d+.05,.13),(d+.05,0)],lambda o:offset(P,-o)) for d in np.linspace(d0,d1,max(2,round(abs(d1-d0)/6)+1))[1:-1]]
def fan():
    """one electric Sirocco fan of 30 inches airs the wings (The Shipbuilder, p. 66). Where it stood and how its trunks ran is not known"""
    c=V(-18.3,-277.0,26.55); F=lambda u,v,d:(c[0]+u,c[1]+d,c[2]+v); rr_=lambda q:1.62+.62*(q+PI/2)/(1.5*PI); P=[(1.05,3.1),(-.45,3.1)]+[(-rr_(q)*math.cos(q),rr_(q)*math.sin(q)) for q in np.linspace(PI*.18,-PI*.98,24)]
    A=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); P=P if A>0 else P[::-1]; ext('galvs',P,F,-.85,.85,(1,1),(4,4)); [skin('band',F,[(q-.03,0),(q-.03,.1),(q+.03,.1),(q+.03,0)],lambda o:offset(P,-o)) for q in(-.82,.82)]
    turn('band',[(.98,.84),(1.12,.86),(1.16,1.1),(1.08,1.12),(.98,.9)],c,AFT,28); disc('dark',c+V(0,-.851,0),AFT,1.0,.004,28,.001); [turn('band',[(q,.95),(q+.02,.96),(q,.97)],c,AFT,24) for q in(.3,.62,.9)]; bx('band',c[0]-1.05,c[0]+1.05,c[1]-.98,c[1]-.95,c[2]-.02,c[2]+.02); bx('band',c[0]-.02,c[0]+.02,c[1]-.98,c[1]-.95,c[2]-1.05,c[2]+1.05); disc('steel',c+V(0,-.92,0),AFT,.16,.12,12,.02)
    turn('dkpump',[(0,.95),(.5,.95),(.62,1.05),(.62,1.75),(.5,1.85),(0,1.85)],c,BOW,20); bx('dkpump',c[0]-.6,c[0]+.6,c[1]+1.0,c[1]+1.8,24.25,26.1); [bx('frame',c[0]+q-.08,c[0]+q+.08,c[1]-.95,c[1]+1.9,24.05,24.3) for q in(-1.5,1.5)]; [ext('frame',[(q*1.2,24.3),(q*1.7,24.3),(q*1.35,26.4),(q*1.2,26.4)][::q],lambda u,v,d,y=y:(c[0]+u,y+d,v),-.04,.04) for q in(1,-1) for y in(c[1]-.9,c[1]+.9)]
    X=lambda u,v,d:(d,u,v); z0,z1=29.68,30.72; duct('galvs',R(-275.95,-274.75,z0,z1),X,-20.2,20.2); duct('galvs',R(c[0]-.45,c[0]+1.05,-277.85,-275.9),ID,29.62,30.6)
    for s in(1,-1):
        x0,x1=sorted((s*18.65,s*20.2)); duct('galvs',R(x0,x1,-275.5,-274.62),ID,11.2,29.7); a,b=sorted((s*18.65,s*41.2)); Q=R(-275.52,-274.6,11.15,12.35); ext('galvs',Q,X,a,b,(1,1),(4,4)); [skin('band',X,[(d-.05,0),(d-.05,.12),(d+.05,.12),(d+.05,0)],lambda o:offset(Q,-o)) for d in(s*25.5,s*32.)]
        Y=[-274.6,-283.,-291.,-300.,-309.,-318.,-321.5]; h=lambda y:HX_(11.8,y)-2.12; loops('galvs',[[(s*(h(y)-1.35),y,11.15),(s*h(y),y,11.15),(s*h(y),y,12.35),(s*(h(y)-1.35),y,12.35)] for y in Y],(0,1)); [bx('band',*sorted((s*(h(y)-1.45),s*(h(y)+.08))),y-.05,y+.05,z,z+.1) for y in Y[1:-1] for z in(11.05,12.35)]; [bx('band',*sorted((s*(h(y)-1.47),s*(h(y)-1.35))),y-.05,y+.05,11.05,12.45) for y in Y[1:-1]]
        for y in(-287.,-297.5,-307.,-317.): x=s*(h(y)-.68); bx('band',x-.5,x+.5,y-.75,y+.75,10.72,11.16); bx('dark',x-.42,x+.42,y-.67,y+.67,10.70,10.75); [bx('band',x-.42,x+.42,y+k-.02,y+k+.02,10.66,10.74) for k in(-.45,-.15,.15,.45)]
def gauges():
    F=WY(YL,-1); pad('cast',rr(-1.35,2.35,4.0,7.7,.12),F,.02,.12,.03); pad('cast',rr(-1.25,2.25,4.1,7.6,.1),F,.12,.2,.03); [nut('nut',F(x,z,.12),AFT,.06,.06,False) for x in(-1.2,2.2) for z in(4.15,7.55)]
    for x,z,r,i in((-.65,6.55,.44,15),(.5,6.55,.44,4),(1.65,6.55,.44,10),(-.1,5.1,.36,5),(1.1,5.1,.36,14)): dial(F(x,z,.2),AFT,r,i); pipe('copper',[F(x,z-r-.02,.3),F(x,3.4,.3),F(x,3.4,.05)],.035,6,bend=.15,nb=2,cap=False)
    for s in(1,-1): plaque((s*33.62,-282.0,1.75),(-s,0,0),.95,.3,TAG(4)); plaque((s*33.62,-314.9,1.75),(-s,0,0),.95,.3,TAG(4)); plaque((s*4.38,-279.9,10.6),(-s,0,0),1.05,.33,TAG(2))
def pillars_():
    c=lambda x,y,r,z0,z1:(turn('frame',[(r+.36,0),(r+.36,.14),(r+.06,.24),(r,.45),(r,z1-z0-.45),(r+.06,z1-z0-.24),(r+.36,z1-z0-.14),(r+.36,z1-z0)],(x,y,z0),UP,24),ringof('nut',(x,y,z0+.14),UP,r+.2,10,.07,.08,stud=False))
    for s in(1,-1): c(s*13.2,-296.0,.95,0,30.9); c(s*32.75,-298.7,.78,0,14.2)
# ---------------- plating
ZH=[-.4,0,4,8,15.5,23.2]; HF=[41.5,41.7,43.2,44.25,44.9,45.3]; HA=[36.9,37.2,40.4,42.3,43.8,44.4]
def HX_(z,y): t=min(1,max(0,(YL-y)/(YL-YA))); return float(np.interp(z,ZH,HF)*(1-t)+np.interp(z,ZH,HA)*t)
GP,GS=-33.55,29.95; GY=(-288.65,-288.0); PO=-41.6; FP,FS=-21.05,21.44; XS=9.87; YB=(-291.0,-292.5); YT=-276.9; XC,YC=-3.4,-281.0; TOP=85.
DOOR_E=(-8.3,-5.7,32.,38.5); DOOR_D=(-4.3,-1.7,41.,47.5); WD=4.42; DY=12.2
def shell():
    L=WY(YL,-1); K=WY(YA,1); sc=(8,8); W=lambda F,a,b,c,e,h=():wallr('wall',F,a,b,c,e,h,sc=sc)
    def fr(F,a,b,z0,z1,dp=.42,skip=()):      # stiffeners every 3 ft
        for q in np.arange(math.ceil(a/3)*3+1.5,b-.2,3.):
            if any(i<q<j for i,j in skip): continue
            P=[F(q-.04,0,0),F(q+.04,0,dp)]; bx('frame',*sorted((P[0][0],P[1][0])),*sorted((P[0][1],P[1][1])),z0,z1)
    W(L,-44.9,44.9,0,15.2,[(WD-1.365,WD+1.365,.3,6.4)]); W(L,PO,45.2,15.2,23.3); W(L,FP,FS,23.3,31.8); fr(L,-44,44,0,15.2,skip=[(WD-2.2,WD+2.2),(-1.3,1.3)]); fr(L,PO,45,15.2,23.3,skip=[(-11,-4.4),(4.4,11),(-1.3,1.3)]); fr(L,FP,FS,23.3,31.8,skip=[(-1.3,1.3)])
    W(K,-44,44,0,15.2,[(-8.6,8.6,0,7.8),(DY-1.365,DY+1.365,.3,6.4)]); W(K,-28.55,GS,15.2,23.3); fr(K,-44,44,7.9,15.2,skip=[(DY-2.9,DY+3.4)]); fr(K,-44,-9,0,7.9); fr(K,9.4,44,0,7.9,skip=[(DY-2.9,DY+3.4)]); fr(K,-28.5,GS,15.2,23.3); E=WY(YE,1); W(E,FP,FS,23.3,31.8); fr(E,FP,FS,23.3,31.8); rect('ceil',lambda u,v,d:(u,v,23.3),FP,FS,YA,YE,sc=sc)
    # recess for the coupling of the centre shaft, under the orlop deck
    R_=-331.6; W(WY(R_,1),-8.05,8.05,-.3,7.8); [quad('wall',[(s*9.2,YA,-.3),(s*8.05,R_,-.3),(s*8.05,R_,7.8),(s*9.2,YA,7.8)],[(0,0),(.45,0),(.45,1),(0,1)]) for s in(1,-1)]; rect('ceil',lambda u,v,d:(u,v,7.8),-9.2,9.2,R_,YA,sc=sc); [quad('wall',[(s*8.6,YA,0),(s*9.2,YA,0),(s*9.2,YA,7.8),(s*8.6,YA,7.8)],[(0,0),(.07,0),(.07,1),(0,1)]) for s in(1,-1) if 0]; bx('frame',-9.2,9.2,YA-.05,YA+.4,7.72,7.82); fr(WY(R_,1),-8,8,-.3,7.8)
    # ship's side
    ys=np.linspace(YL,YA,10)
    for s in(1,-1):
        zs=[-.3,2,4,6,8,11,15.2]; J=[(a,b,c,d) for a,b in zip(zs,zs[1:]) for c,d in zip(ys,ys[1:])]
        if s>0: J+=[(a,b,c,d) for a,b in((15.2,19.),(19.,23.3)) for c,d in((YL,-281.),(-281.,GY[1]))]
        for a,b,c,d in J: quad('side',[(s*HX_(a,c),c,a),(s*HX_(a,d),d,a),(s*HX_(b,d),d,b),(s*HX_(b,c),c,b)],[(c/8,a/8),(d/8,a/8),(d/8,b/8),(c/8,b/8)])
        for y in np.arange(YL-1.5,YA+.4,-3.):
            web_=min(abs(y-q) for q in(-282.0,-291.0,-300.0,-309.0,-318.0))<.6; dp=1.9 if web_ else .6; F=lambda x,z,d,y=y:(s*x,y+d,z); H=lambda z:HX_(z,y); ext('frame',[(H(z)+.02,z) for z in(-.3,4,8,15)]+[(H(z)-(dp if z<14 else max(dp,1.6)),z) for z in(15,13.2,8,4,-.3)],F,-.035,.035); ext('frame',[(H(z)-dp,z) for z in(-.3,4,8,13.2)]+[(H(z)-dp-.05,z) for z in(13.2,8,4,-.3)],F,-(.3 if web_ else .14),(.3 if web_ else .10))
        for z in(4.,8.5): loops('frame',[[(s*(HX_(z,y)-a),y,z+b) for a,b in((0,0),(1.05,-.32),(1.05,-.24),(0,.08))] for y in(YL,YA)])
        # G Deck over the wings, with its beams
        x0=GS if s>0 else -GP; y1=GY[1] if s>0 else GY[0]; rect('ceil',lambda u,v,d:(s*u,v,15.0),x0,44.9,YA,y1,sc=sc); s<0 and rect('ceil',lambda u,v,d:(-u,v,15.0),28.55,x0,YA,-322.04,sc=sc); s<0 and rect('ceil',lambda u,v,d:(-u,v,15.0),-PO,44.9,y1,YL,sc=sc)
        for y in np.arange(YL-1.5,YA+.4,-3.):
            a=x0 if y<y1 else(-PO if s<0 else None)
            if s<0 and y<-322.04: a=28.55
            if a: h=HX_(15,y)-.1; bx('frame',*sorted((s*a,s*h)),y-.035,y+.035,14.25,15.0); bx('frame',*sorted((s*a,s*h)),y-.16,y+.08,14.2,14.26)
        # F Deck: from the casing to the wall round the opening in G Deck
        x1=44.95 if s>0 else -PO; X=FS if s>0 else -FP; rect('ceil',lambda u,v,d:(s*u,v,23.1),X,x0,YA,YL,sc=sc); rect('ceil',lambda u,v,d:(s*u,v,23.1),x0,x1+.3,y1,YL,sc=sc)
        for y in np.arange(YL-1.5,YA+.4,-3.): e=(x1 if y>y1 else x0)-.02; bx('frame',*sorted((s*X,s*e)),y-.035,y+.035,22.35,23.1); bx('frame',*sorted((s*X,s*e)),y-.16,y+.08,22.3,22.36)
        bx('frame',*sorted((s*(X-.10),s*(X+.03))),YE,YL,22.3,23.6)
        # casing walls between G and F, and between F and E
        w=WX(s*x0,-s); W(w,-322.04 if s<0 else YA,y1,15.2,23.3); fr(w,-322.04 if s<0 else YA,y1,15.2,23.3); bx('frame',*sorted((s*(x0-.12),s*x0)),-322.04 if s<0 else YA,y1,13.9,15.5); q=WY(y1,1); W(q,*sorted((s*x0,s*(x1+.3))),15.2,23.3); fr(q,*sorted((s*x0,s*x1)),15.2,23.3); bx('frame',*sorted((s*x0,s*(x1+.2))),y1,y1+.12,13.9,15.5)
        w=WX(s*X,-s); W(w,YE,YL,23.3,31.8); fr(w,YE,YL,23.3,31.8,.32)
    W(WY(-322.04,1),GP,-28.55,15.2,23.3); W(WX(-28.55,1),YA,-322.04,15.2,23.3); w=WX(PO,1); W(w,GY[0],YL,15.2,23.3); fr(w,GY[0],YL,15.2,23.3); bx('frame',PO,PO+.12,GY[0],YL,13.9,15.5)
    # E Deck round the shaft, with its beams
    [rect('ceil',lambda u,v,d:(u,v,31.6),*q,sc=sc) for q in((FP,-XS,YE,YL),(XS,FS,YE,YL),(-XS,XS,YE,YB[0]),(-XS,XS,YT,YL))]
    for y in np.arange(YL-1.5,YE,-3.):
        for a,b in([(FP,-XS),(XS,FS)] if YB[0]<y<YT else [(FP,FS)]): bx('frame',a,b,y-.035,y+.035,30.85,31.6); bx('frame',a,b,y-.17,y+.08,30.8,30.86)
    for s in(1,-1): bx('frame',*sorted((s*(XS-.02),s*(XS+.1))),YB[0],YT,30.6,32.1)
    for y in(YB[0],YT): bx('frame',-XS,XS,*sorted((y,y+(.1 if y>-280 else -.1))),30.6,32.1 if y>-280 else 31.9)
    # shaft from E Deck to the foot of the fourth funnel; its port forward corner belongs to the galley stair
    a,b=YB; W(WY(a,1),-XS,XS,31.6,40.9,[DOOR_E]); W(WY(YT,-1),-XS,XS,31.6,40.9); [W(WX(s*XS,-s),a,YT,31.6,40.9) for s in(1,-1)]; bx('frame',-XS,XS,b,a+.02,40.7,40.9); rect('ceil',lambda u,v,d:(u,v,40.9),-XS,XC,YC,YT,sc=sc)
    W(WY(b,1),-XS,XS,40.7,TOP,[DOOR_D]); W(WX(XS,-1),b,YT,40.9,TOP); W(WX(-XS,1),b,YC,40.9,TOP); W(WY(YC,-1),-XS,XC,40.9,TOP); W(WX(XC,1),YC,YT,40.9,TOP); W(WY(YT,-1),XC,XS,40.9,TOP)
    fr(WY(a,1),-XS,XS,31.7,40.7,.3,[(-8.6,-5.4)]); fr(WY(b,1),-XS,XS,41.,TOP,.3,[(-4.6,-1.4)]); fr(WX(XS,-1),b,YT,41.,TOP,.3); fr(WX(-XS,1),b,YC,41.,TOP,.3); fr(WY(YT,-1),XC,XS,41.,TOP,.3); [fr(WX(s*XS,-s),a,YT,31.7,40.7,.3) for s in(1,-1)]
    for z in(51.5,60.5,69.5,79.): bx('frame',-XS,XS,b,b+.42,z-.1,z); bx('frame',XS-.42,XS,b,YT,z-.1,z); bx('frame',-XS,-XS+.42,b,YC,z-.1,z); bx('frame',XC,XS,YT-.42,YT,z-.1,z)
    for d,to,F in((DOOR_E,'deckE',WY(a,1)),(DOOR_D,'deckD',WY(b,1))): steeldoor(F,*d,to,-1)
    # the fourth funnel, open to the sky: the shaft widens into its oval
    O=[(z,a_,b_,n,y) for z,a_,b_,n,y in((TOP-.02,XS,7.8,14,-284.7),(TOP+1.5,XS,8.6,7,-284.8),(TOP+3.5,9.75,10.6,4,-285.),(TOP+5.5,9.5,12.25,2,-285.),(TOP+61.,9.5,12.25,2,-292.))]; Q_=[[(u,y+v,z) for u,v in sup(a_,b_,n,40)] for z,a_,b_,n,y in O]; loft('flue',[q[::-1] for q in Q_],caps=(0,0))
    for k in range(1,9): t=k/9; z=TOP+5.5+t*55.5; y=-285.-7.*t; loft('flue',[[(u,y+v,zz) for u,v in sup(9.5-o,12.25-o,2,32)] for zz,o in((z-.08,.3),(z+.08,.3))],caps=(0,0))
    KEEP.add(CID[0]); add('skyg',[(u,-292.+v,TOP+60.8) for u,v in sup(9.45,12.2,2,32)],[tuple(range(31,-1,-1))],[[(0,0)]*32]); pipe('flue',[(2.4,-291.6,TOP+3.),(2.4,-298.6,TOP+60.)],1.15,18,cap=False)
    vladder((8.2,YT-.35),41.,TOP,(0,-1)) if 0 else None
    # floor plates: open over the wing shafts and round the air pumps
    H=[]
    for s in(1,-1):
        X=lambda a,b:sorted((s*a,s*b)); H+=[(*X(14.35,20.05),-298.3,-275.4),(*X(15.75,19.7),YA,-298.3),(*X(12.05,16.0),-324.2,-315.9),(*X(12.05,16.0),-308.6,-300.3)]
        for a,b,c,d in((14.35,20.05,-298.3,-275.4),(15.75,19.7,YA,-298.3),(12.05,15.75,-324.2,-315.9),(12.05,15.75,-308.6,-300.3)): e=.05; [bx('gfrm',*X(x-e,x+e),c,d,-.32,.012) for x in(a,b)]; [bx('gfrm',*X(a,b),y-e,y+e,-.32,.012) for y in(c,d)]
        guard([(s*11.95,-318.4),(s*11.95,-323.75),(s*15.6,-323.75)],0.); guard([(s*11.3,-300.2),(s*15.3,-300.2)],0.); fence((s*14.3,-298.4),(s*14.3,-275.3),0.,3.1); fence((s*20.1,-298.4),(s*20.1,-275.3),0.,3.1); fence((s*19.75,-298.4),(s*19.75,-328.2),0.,2.9); fence((s*15.7,-323.8),(s*15.7,-328.2),0.,2.6); fence((s*14.3,-298.4),(s*15.7,-300.2),0.,3.1)
    for a,b in zip(ys[::1],ys[1:]): chequer(-HX_(0,a)-.1,HX_(0,a)+.1,b,a,0.,H)
    chequer(-9.2,9.2,-331.6,YA,0.); rect('pit',lambda u,v,d:(u,v,-4.82),-37,37,-331.6,YL,sc=(8,8)); [rect('pit',WX(s*36.9,-s),-331.6,YL,-4.82,-.2,sc=(8,8)) for s in(1,-1)]; rect('pit',WY(YL+.02,-1),-37,37,-4.82,.1,sc=(8,8)); rect('pit',WY(-331.6,1),-37,37,-4.82,-.2,sc=(8,8))
    # watertight door from the engine room: its frame on this side (guides and gear are on the other)
    F=lambda u,v,d:(WD+u,YL-d,.3+v); a=1.365; [pad('cast',rr(*sorted((q*a,q*(a+.42))),-.34,6.5,.03),F,0,.78,.04) for q in(1,-1)]; pad('cast',rr(-a-.42,a+.42,6.1,6.55,.03),F,0,.78,.04); pad('cast',rr(-a-.42,a+.42,-.34,0,.02),F,0,.78,.03); [nut('nut',F(q*(a+.21),z,.78),AFT,.07,.07,False) for q in(1,-1) for z in np.arange(.3,6.2,.75)]; portal(L,WD-a,WD+a,6.1,'engine',.3)
    wtshut(K,DY,.3,up=6.22); portal(K,DY-1.365,DY+1.365,6.1,'dynamo',.3,kind='open'); g=BOW; pad('dkpump',rr(DY+3.3-.26,DY+3.3+.26,8.55,9.15,.05),K,0,.26,.03); turn('brass',[(.36,.10),(.37,.14),(.34,.24),(.22,.33),(.06,.36),(.05,.40),(0,.41)],K(DY+3.3,8.2,0),g,20); pipe('galv',[K(DY+3.3,9.1,.13),K(DY+3.3,15.1,.13)],.05,6)
def wtshut(F,u0,z0,w=2.73,h=6.1,hand=-1,up=0.):
    """the same drop door as in the engine room; up: how far its leaf is raised"""
    f=lambda u,v,d:F(u0+u,z0+v,d); a=w/2; o=unit(V(*f(0,0,1))-V(*f(0,0,0))); e=unit(V(*f(1,0,0))-V(*f(0,0,0)))
    for s in(1,-1): pad('cast',[(s*(a+.02),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a+.02),2*h+.75)],f,0,.18,.03); pad('cast',[(s*(a+.26),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a+.26),2*h+.75)],f,.18,.62,.04); pad('cast',[(s*(a-.02),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a-.02),2*h+.75)],f,.62,.74,.03); [nut('nut',f(s*(a+.44),v,.74),o,.07,.07,False) for v in np.arange(.4,2*h+.5,.8)]
    pad('cast',rr(-a-.62,a+.62,2*h+.75,2*h+1.1,.05),f,0,.74,.04); pad('cast',rr(-a-.1,a+.1,-.32,.0,.03),f,.02,.62,.03); pad('cast',rr(-a-.16,a+.16,up-.05,up+h+.3,.08),f,.26,.42,.03); [pad('cast',rr(-a+.02,a-.02,up+v-.1,up+v+.1,.03),f,.42,.58,.03) for v in np.linspace(.15,h+.1,5)]; [pad('cast',rr(x-.08,x+.08,up+.05,up+h+.2,.03),f,.42,.58,.03) for x in(-a+.1,-.45,.45,a-.1)]
    B=lambda m,u1,u2,v1,v2,d1,d2:ext(m,R(u1,u2,v1,v2),f,d1,d2); B('steel',-.13,.13,up,up+h+.9,.42,.72); [B('steel',-.13,.13,up+v,up+v+.075,.72,.80) for v in np.arange(.1,h+.8,.155)]
    c=h+1.0; turn('steel',[(.27,-.14),(.27,.14),(.2,.14)],f(0,c,1.02),e,14); pipe('steel',[f(-hand*(a+.5),c,1.02),f(hand*(a+1.3),c,1.02)],.075,9); [pad('cast',rr(s*(a+.36)-.16,s*(a+.36)+.16,c-.28,c+.28,.08),f,.74,1.24,.03) for s in(1,-1)]
    x=hand*(a+1.15); pad('cast',rr(x-.42,x+.42,c-.5,c+.5,.1),f,.45,1.5,.05); turn('cast',[(0,0),(.36,0),(.36,.5),(.28,.56),(0,.56)],f(x+hand*.42,c,1.02),e*hand,16); pipe('steel',[f(x,c-.45,1.02),f(x,3.3,1.02)],.06,8); pad('cast',rr(x-.2,x+.2,3.0,3.5,.06),f,0,1.2,.03); pipe('steel',[f(x,3.25,1.0),f(x,3.25,1.62)],.055,7); pipe('steel',[f(x,3.25,1.55),f(x,3.95,1.55)],.05,6); turn('wood',[(0,0),(.07,0),(.085,.2),(.07,.4),(0,.42)],f(x,3.95,1.5),o,8)
    y=-hand*(a+1.05); turn('cast',[(0,0),(.26,0),(.26,.12),(.2,.15),(.2,2.6),(.26,2.63),(.26,2.8),(.1,2.85),(.1,2.95),(0,2.95)],f(y,h-1.4,.55),UP,14); pipe('steel',[f(y,h+1.5,.55),f(y,h+3.4,.55)],.055,7); pipe('copper',[f(y,h-1.45,.55),f(y,h-1.8,.55),f(y+hand*.42,h-1.8,.55),f(y+hand*.42,h+1.2,.55),f(y+hand*.1,h+1.2,.55)],.035,5,bend=.2,nb=2); [pad('cast',rr(y-.2,y+.2,v-.1,v+.1,.03),f,0,.4,.02) for v in(h-1.1,h+.9)]
# ---------------- gratings and ladders; none are drawn on the plans, so all of this is a guess
def floors():
    G=grating
    for s in(1,-1):
        X=lambda a,b:sorted((s*a,s*b)); g=lambda P,z,**k:guard([(s*x,y) for x,y in P],z,**k); sgn=s
        # over the thrust block
        G(*X(12.5,20.5),-286.2,-283.65,3.9,'x'); ladder((s*13.45,-281.25),(0,-1),2.4,0.,3.9,w=1.75); ladder((s*13.45,-288.6),(0,1),2.4,0.,3.9,w=1.75); ladder((s*22.9,-284.92),(-s,0),2.4,0.,3.9,w=1.9); g([(14.5,-283.67),(20.45,-283.67)],3.9); g([(14.5,-286.18),(20.45,-286.18)],3.9); g([(12.52,-286.15),(12.52,-283.7)],3.9)
        # over the circulating water pipes beside the condenser
        G(*X(29.4,31.75),-304.6,-293.7,2.9); ladder((s*30.55,-292.0),(0,-1),1.7,0.,2.9,w=1.9); ladder((s*30.55,-306.3),(0,1),1.7,0.,2.9,w=1.9); g([(31.72,-304.5),(31.72,-293.8)],2.9); g([(29.42,-304.5),(29.42,-295.9 if s<0 else -293.8)],2.9)
        # over the wing shaft at the after end
        G(*X(15.9,20.5),-323.0,-321.1,3.4,'x'); G(*X(15.9,18.6),-326.25,-323.0,3.4,'x'); ladder((s*22.9,-322.05),(-s,0),2.4,0.,3.4,w=1.8); ladder((s*13.5,-325.03),(s,0),2.4,0.,3.4,w=1.9); g([(15.92,-324.2),(15.92,-321.12),(20.45,-321.12)],3.4); g([(16.0,-326.23),(18.58,-326.23),(18.58,-323.02),(20.45,-323.02)],3.4)
        ladder((s*6.3,-326.9),(-s,0),4.5,0.,6.2,w=1.9)
    G(-1.8,1.8,-327.9,-325.9,6.2,'x'); [guard([(-1.78,y),(1.78,y)],6.2) for y in(-327.88,-325.92)]
    # port side: two flights up to the gratings at F Deck
    M=13.; ladder((-29.5,-294.8),(1,0),6.8,2.9,M,w=2.0); G(-22.7,-18.6,-293.4,-290.0,M,'x'); G(-22.7,-20.4,-295.95,-293.4,M,'x'); guard([(-18.62,-290.9),(-18.62,-293.38),(-20.42,-293.38),(-20.42,-295.93),(-22.68,-295.93)],M); guard([(-22.68,-293.65),(-22.68,-290.02),(-21.05,-290.02)],M); ladder((-19.97,-290.7),(0,1),7.5,M,24.,w=1.86); [pipe('steel',[(x,y,M-.2),(x,y,22.4)],.06,6) for x,y in((-22.62,-295.85),(-22.62,-290.1))]
    U=24.; G(-20.95,-15.3,-283.2,-274.9,U); G(-18.6,-15.3,-291.0,-283.2,U); G(-20.95,-15.3,-322.4,-291.0,U); G(15.3,21.35,-322.4,-290.2,U); G(15.3,18.8,-290.2,-280.2,U); G(FP+.1,FS-.1,-325.55,-322.4,U,'x'); G(-15.3,15.3,-291.0,-287.4,U,'x'); G(3.1,10.4,-287.4,-286.05,U,'x'); G(-3.1,3.1,-287.4,-279.3,U)
    guard([(-15.32,-322.4),(-15.32,-291.0)],U); guard([(15.32,-322.4),(15.32,-291.0)],U); guard([(-15.32,-287.42),(-15.32,-279.4)],U); guard([(-3.08,-279.32),(-3.08,-287.42),(-15.32,-287.42)],U); guard([(3.08,-279.32),(3.08,-286.07),(10.38,-286.07),(10.38,-287.42),(15.32,-287.42),(15.32,-280.22),(18.78,-280.22),(18.78,-290.2),(21.32,-290.2)],U)
    guard([(-15.3,-291.0),(15.3,-291.0)],U); guard([(-15.3,-322.42),(15.3,-322.42)],U); guard([(-3.05,-279.32),(3.05,-279.32)],U); guard([(-20.9,-291.0),(-18.6,-291.0),(-18.6,-283.2)],U)
    # up to the doors on E Deck and D Deck
    ladder((8.2,-287.15),(-1,0),5.45,U,32.); G(-9.8,2.75,-290.9,-287.6,32.,'x'); G(.6,2.75,-287.6,-286.05,32.,'x'); G(-9.8,-5.6,-287.6,-280.9,32.); guard([(2.73,-288.25),(2.73,-290.88)],32.); guard([(2.73,-286.07),(.62,-286.07),(.62,-287.62),(-5.62,-287.62),(-5.62,-280.92),(-9.75,-280.92)],32.); ladder((-8.5,-283.5),(0,-1),5.5,32.,41.,w=1.85); G(-9.8,9.8,-292.4,-289.0,41.,'x'); guard([(9.75,-289.02),(-7.45,-289.02)],41.)
# ---------------- light, outline
def lights():
    h=hang; w=wall_lamp
    for s in(1,-1):
        X=180 if s>0 else 0
        for y in(-279.0,-289.5,-300.5,-309.5,-319.0): h(s*34.0,y,14.2,620)
        h(s*23.0,-292.6 if s>0 else -297.6,22.3,420); h(s*13.4,-287.2,16.6,420) if 0 else None
        w(s*14.4,YL,10.2,270,380); w(15.2 if s>0 else -12.2,YA,8.6,90,460); w(s*31.97,-298.7,9.5,180 if s>0 else 0,250); h(s*26.2,-321.35,10.3,640); pipe('steel',[(s*26.2,-321.35,10.25),(s*26.2,-321.35,22.9)],.045,6,cap=False); w(s*24.6,YA,16.4,90,420) if s<0 else None
        for y in(-318.0,-303.5,-289.0,-277.5): h(s*17.9,y,30.8,520)
        for y in(-320.5,-307.4,-299.3): h(s*8.6,y,30.8,560)
        h(s*8.2,-291.8,23.4,300); w(s*17.62,-311.0,12.45,180 if s>0 else 0,420); w(s*4.40,-281.6,10.2,180 if s>0 else 0,420); w(s*11.0,-296.9,8.3,0 if s>0 else 180,340); w(s*5.4,YA,9.7,90,640); h(s*4.0,-293.4,23.0,0) if 0 else None
    w(0,YL,12.2,270,0) if 0 else None; h(0,-289.0,23.6,420); w(20.4,YA,13.6,90,380); w(-9.8,-284.5,38.6,0,260); w(9.8,-290.0,46.8,180,220); w(3.0,YT,30.0,270,220); w(1.7,YL,8.8,270,240)
    lamp(0,-287.0,TOP+30.,2600,(.80,.90,1.),9.,'AREA',h=9.,to=(0,-284.7,0))
def outline_():
    claim('T',[(-37.82,-274.23),(-37.82,-298.74),(-34.24,-327.98),(-9.29,-327.98),(-7.87,-330.08),(-7.87,-331.78),(9.05,-331.78),(10.92,-327.82),(35.44,-327.82),(39.91,-291.09),(39.91,-274.23)]); claim('O',[(-44.4,-274.0),(-44.4,-279.04),(-42.3,-328.3),(42.3,-328.3),(44.4,-279.04),(44.4,-274.0)])
    claim('G',[(-33.55,-322.04),(-28.55,-322.04),(-28.55,-327.34),(29.88,-327.34),(29.88,-288.03),(45.08,-288.03),(45.08,-274.0),(-41.81,-274.0),(-41.81,-288.65),(-33.55,-288.65)]); claim('F',[(-21.05,-325.65),(21.44,-325.65),(21.44,-274.0),(-21.05,-274.0)]); claim('E',[(-9.88,-290.95),(9.87,-290.95),(9.87,-276.8),(-9.88,-276.8)])
    for d in('D','C','B','A','BOAT'): claim(d,[(-9.9,-292.55),(9.9,-292.55),(9.9,-276.85),(-3.4,-276.85),(-3.4,-280.95),(-9.9,-280.95)])
if __name__=='__main__':
    turbine(); shafting(); both(changevalve); brown(); both(condenser); both(thrust); wings(); both(wingpipes); mains(); lifting(); fan(); gauges(); pillars_(); shell(); floors(); lights(); outline_()
    GRP[0]='i_sdoor'; doorleaf(); GRP[0]='main'
    nuts(); rep('stan',stanchion,STAN); rep('lampd',pendant,INST['lampd']); rep('lampw',bracket,INST['lampw'])
    mat('skyg',(.80,.88,1.),.6,emit=2.0,two=True,web=dict(glow=False)); mat('bulbg',(.62,.72,.70),.08,web=dict(k='glaze')); mat('shell',tex='tu_shell.jpg',nrm='tu_shell_n.png',rough=.42,ns=.8,bakecol=(.262,.286,.262),web=dict(k='paint',cut=2.6)); mat('galvs',tex='tu_galv.jpg',nrm='tu_galv_n.png',rough=.46,metal=.32,ns=.6,bakecol=(.45,.46,.46),web=dict(k='metal',cut=2.6,env=1.8)); mat('ovalp',tex='tu_oval.jpg',rough=.42,metal=.3,bakecol=(.2,.16,.11),web=dict(k='metal')); mat('gunm',tex='tu_gunm.jpg',nrm='tu_gunm_n.png',ns=.35,rough=.58,metal=.5,bakecol=(.28,.198,.105),web=dict(k='metal',cut=2.6,env=1.2)); mat('flue',(.20,.165,.135),.75,lm=True,two=True,web=dict(k='paint')); engine_mats()
    E=[(8.2,-290.4,46.6),(4.4,-276.4,6),(0,-276,6),(13.4,-279.5,6),(-13.4,-279.5,6),(8,-289.5,6),(-8,-289.5,6),(26,-284.3,6),(-26,-284.3,6),(31.4,-288,6),(-31.4,-288,6),(30.5,-298,8.5),(-30.5,-298,8.5),(30.8,-312,6),(-30.8,-312,6),(26,-321.8,6),(-26,-321.8,6),(9.5,-325.5,6),(-9.5,-325.5,6),(0,-326.9,11.8),(-20.5,-291.2,18.6),(18,-300,29.6),(-18,-300,29.6),(18,-318,29.6),(-18,-318,29.6),(0,-324,29.6),(0,-289,29.6),(0,-283,29.6),(12,-289,29.6),(-12,-289,29.6),(0,-289,37.6),(7.8,-284,37.6),(0,-290.5,46.6),(0,-285,60),(0,-285,75),(0,-286,100),(0,-300,20),(0,-309,21),(25,-297,13),(-25,-297,13)]
    VIEWS=dict(
      start=((4.42,-276.4,5.35),(1.0,-290,6.6),92), lane=((5.2,-286.6,5.35),(5.9,-281,9.2),84), cv2=((21.8,-292.6,5.35),(17.2,-291.6,2.4),84), back=((2.9,-283.6,5.35),(.4,-274.5,6.4),88), front=((-6.6,-291.6,5.35),(3.5,-296.5,9.5),92), bay=((13.6,-285.0,9.25),(3,-297,8.5),90), over=((-15.7,-292.0,29.35),(4,-307,12.5),86), after=((-15.7,-321.5,29.35),(3,-303,14),86), aftfl=((9.6,-327.2,5.35),(-1.5,-318,6.5),90), bridge=((0,-327.0,11.55),(0,-312,8.5),92),
      pumpside=((-31.0,-296.0,8.25),(-36.5,-301.5,5.2),84), evd=((29.3,-320.6,5.35),(29.3,-324,4.4),72), inl=((-6.9,-289.4,5.35),(-2.4,-295,8.4),92), cond2=((26.6,-290.6,5.35),(25.2,-302,10.),88),
      cond=((30.5,-301.0,8.25),(26,-318,9),92), pumps=((-30.6,-308.2,5.35),(-36,-298,6.2),92), wingf=((31.3,-284.2,5.35),(33.5,-300,7),90), evap=((26.8,-321.4,5.35),(30.6,-327,5.2),92), oil=((-24.3,-321.6,5.35),(-31.5,-327,4.2),88), valves=((0,-290.4,29.35),(0,-276,26),92), thrustv=((23.4,-284.5,5.35),(15.6,-292,2.2),88), shaftup=((-6.5,-289.6,37.35),(1.5,-282,60),96), f_all=((17.0,-281.4,29.35),(-6,-306,17),88), fanv=((-16.4,-284.0,29.35),(-18.6,-276.5,26.8),88), dplat=((8.0,-290.4,46.35),(-3,-281,26),92), dyn=((8.6,-321.6,5.35),(13.4,-328.2,5.5),90), stairp=((-31.4,-289.6,5.35),(-21.5,-292.6,11),88),
      doorm=((9.6,-322.6,5.35),(12.4,-328.2,4.6),86), pumpw=((30.6,-296.4,8.25),(34.0,-303.6,5.6),88), i_mouth=((-7.0,-322.5,10.5),(-13.5,-314,13),70), i_mouth2=((-9.5,-303.0,17.5),(-13.0,-311,11.5),80), i_trunk=((20.5,-321.5,18.6),(12.5,-312,19),85), i_wing=((2.5,-324.0,20.5),(24,-306,16),90), i_well=((10.2,-325.6,5.35),(15,-319,-2.5),85), i_well2=((12.6,-298.9,5.35),(14.6,-305,-2.5),85), i_box=((26.0,-287.0,12.5),(27.0,-302,13),80))
    P=[(4.,-289.5,6),(-31.,-298,8),(31.,-298,8),(0,-303,22),(0,-290,34)]
    finish('turbine',E,VIEWS,P,None,sky=((.60,.72,.95),.02),exposure=1.25,extra=dict(far=140,bg='#15120e'))
