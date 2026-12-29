"""Boiler room with five double-ended boilers, after The Shipbuilder 1911 Fig. 44 (cross section), Plate VI (plan and side view of rooms 1 and 2) and Fig. 45 (the boilers at the works).
X starboard from the centreline, Y forward from the after bulkhead, Z above the stokehold plates."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
rs=np.random.default_rng(6); LY=57.; HX=45.; HC=21.3; BF,BB=18.5,38.5; BZ=8.2; BR=7.88; CX=[-35,-17.5,0,17.5,35]; BK=9.5
mat('plate',tex='k_plate.jpg',nrm='k_plate_n.png',rough=.52,metal=.35,ns=.9,lm=True,bakecol=(.10,.09,.085)); mat('iron',tex='k_iron.jpg',nrm='k_iron_n.png',rough=.55,metal=.35,ns=.6,web=dict(cut=2.),bakecol=(.10,.09,.08)); mat('shell',tex='k_shell.jpg',nrm='k_iron_n.png',rough=.55,metal=.3,ns=.35,web=dict(cut=2.2),bakecol=(.12,.115,.11)); mat('bolt',(.10,.095,.09),.45,.5)
mat('coal',tex='k_coal.jpg',nrm='k_coal_n.png',rough=.42,ns=1.2,web=dict(cut=1.6),bakecol=(.025,.025,.027)); mat('soot',tex='k_soot.jpg',rough=.7,lm=True,bakecol=(.36,.35,.32)); mat('frame',(.20,.205,.20),.6,bakecol=(.27,.25,.22)); mat('ceil',(.30,.29,.27),.8,lm=True); mat('pipe',(.55,.53,.47),.75); mat('steel',(.42,.41,.40),.32,.9); mat('brass',(.66,.46,.2),.3,1.); mat('copper',(.55,.27,.14),.35,1.); mat('dark',(.010,.009,.009),.9)
mat('fire',(1,.55,.2),.8,tex='k_fire.jpg',emit=9.,two=True,web=dict(fire=1)); mat('glow',(1,.22,.03),.8,emit=2.6,two=True,web=dict(fire=1)); mat('bulb',(1,.80,.55),.4,emit=9.,two=True); mat('tele',tex='k_tele.jpg',rough=.3,emit=1.4); mat('gauge',tex='k_gauge.jpg',rough=.3,bakecol=(.7,.68,.6)); mat('wood',(.20,.12,.06),.7); mat('glassg',(.35,.42,.38),.1); mat('red',(.42,.03,.02),.45)
# ---------------- shell of the room
def flr(x0,x1,y0,y1,z=0.):
    for a in np.arange(x0,x1-.01,16):
        for b in np.arange(y0,y1-.01,12): rect('plate',lambda u,v,d:(u,v,z),a,min(a+16,x1),b,min(b+12,y1),sc=(4,4))
flr(-HX,HX,0,LY); flr(7.5,13.5,-9,0); flr(7.5,13.5,LY,LY+9)
for a in np.arange(-HX,HX-.1,18): rect('ceil',lambda u,v,d:(u,v,HC),a,min(a+18,HX),0,LY)
for x in np.arange(-42,43,6.): box('frame',x-.05,x+.05,0,LY,HC-1.3,HC,skip='+z,-y,+y'); box('frame',x-.3,x+.3,0,LY,HC-1.35,HC-1.25,skip='-y,+y')
for x,s in((-HX,1),(HX,-1)):
    for a in np.arange(0,LY-.1,19): rect('soot',WX(x,s),a,a+19,0,HC,sc=(10,HC))
    for y in np.arange(1.5,LY,3.): box('frame',x,x+s*.9,y-.05,y+.05,0,HC); box('frame',x+s*.85,x+s*.95,y-.05,y+.28,0,HC)
DX=10.5; DO=(DX-2.6,DX+2.6,0.05,7.2)   # watertight door, starboard of the centreline (tank top plan, Plate V)
def ends(Y,s):
    """bulkhead, coal bunkers either side of a passage, watertight door"""
    F=WY(Y,s); wallr('soot',F,DX-3.,DX+3.,0,HC,[DO],sc=(10,HC)); 
    front=Y+s*BK; G=WY(front,s); hatch=[(x-1.35,x+1.35,.0,3.3) for x in(-35,-26,-17.5,-9,1.5,17.5,26,35)]
    for a,b in((-HX,-24),(-24,0),(0,DX-3.),(DX+3.,24),(24,HX)): wallr('soot',G,a,b,0,HC,hatch,sc=(10,HC))
    for sg in(-1,1): 
        a,b=sorted((Y,front)); rect('soot',WX(DX+sg*3.,-sg),a,b,0,HC,sc=(10,HC)); [rivets('bolt',WX(DX+sg*3.,-sg),[(y,z) for z in np.arange(.8,HC,.7)],.07) for y in(a+.4,b-.3)]
        for y in np.linspace(a+2,b-2,3): box('frame',DX+sg*3.,DX+sg*2.65,y-.05,y+.05,0,HC)
    for x in np.arange(-42,43,3.):
        if abs(x-DX)<3.4 or min(abs(x-h[0]-1.35) for h in hatch)<1.6: 
            if abs(x-DX)>=3.4: box('frame',x-.05,x+.05,*sorted((front,front+s*.5)),3.7,HC)
            continue
        box('frame',x-.05,x+.05,*sorted((front,front+s*.5)),0,HC)
    for z in(3.45,10.4): rivets('bolt',G,[(x,z) for x in np.arange(-44.5,44.6,.75) if abs(x-DX)>3.2],.075)
    for h in hatch:   # bunker door: opening, slide, coal running out
        c=(h[0]+h[1])/2; jamb('iron',G,*h,0,-.35); frame('iron',G,*h,[(-.32,0),(-.32,.14),(0,.14),(0,0)]); slab('iron',G,h[0]-.05,h[1]+.05,3.35+rs.uniform(-.8,.2),6.6,.10,.2); [slab('iron',G,q-.12,q+.12,.0,6.9,.0,.30) for q in(h[0]-.25,h[1]+.25)]; tube('steel',[G(c,6.4,.25),G(c,9.6,.25)],.05,6)
        heap(c,front-s*.6,1.55,2.5,2.3,s)
    # door leaf held up in its guides, gearing
    slab('iron',F,DO[0]-.3,DO[1]+.3,DO[3]+.15,DO[3]+7.1,.12,.32); [slab('iron',F,DO[0]-.3,DO[1]+.3,DO[3]+q,DO[3]+q+.25,.32,.5) for q in(.4,2.4,4.4,6.6)]; [slab('frame',F,q-.22,q+.22,0,DO[3]+7.4,0,.55) for q in(DO[0]-.42,DO[1]+.42)]; tube('steel',[F(DX,DO[3]+7,.5),F(DX,HC-1,.5)],.13,8); rivets('bolt',F,[(DX+x,DO[3]+q) for x in np.arange(-2.6,2.7,.52) for q in(1.4,3.4,5.6)],.08,.32); jamb('iron',F,*DO,0,-.5)
    # the next room, just the short passage through its bunkers
    y2=Y-s*9; [rect('soot',WX(DX+sg*3.,-sg),*sorted((Y-s*.5,y2)),0,9,sc=(10,HC)) for sg in(-1,1)]; rect('ceil',lambda u,v,d:(u,v,9.),DX-3,DX+3,*sorted((Y-s*.5,y2))); rect('dark',WY(y2,s),DX-3,DX+3,0,9)
def heap(cx,cy,rx,ry,h,s=1,n=26):
    X=np.linspace(-1,1,n); r=rs.random((n,n)); r2=rs.random((n,n)); P=[]; 
    for i,a in enumerate(X):
        row=[]
        for j,b in enumerate(X): d=math.hypot(a,b); k=max(0,1-d**1.25); row.append((cx+a*rx*1.5+(r[i,j]-.5)*.16,cy+b*ry*1.5+(r2[i,j]-.5)*.16,h*k*(.95+.05*math.sin(a*7+cx)*math.cos(b*6+cy))+(.13*r2[i,j]*min(1,k*4) if k>0 else -.06)-.03))
        P.append(row)
    grid('coal',P,[[(p[0]/2.2,p[1]/2.2) for p in q] for q in P])
def lumps(cx,cy,r,n):
    for _ in range(n): a,d=rs.uniform(0,6.283),r*math.sqrt(rs.random()); q=rs.uniform(.05,.17); th,ps=rs.uniform(0,3,2); c_,s_=math.cos(th),math.sin(th); ball('coal',(cx+d*math.cos(a),cy+d*math.sin(a),q*.55),(q*1.2,q*.8,q*.75),n=3,m=5,rot=[[c_,-s_,0],[s_,c_,0],[0,0,1]])
ends(0,1); ends(LY,-1)
# ---------------- boilers
OPEN={(0,1,1),(1,1,0),(3,1,2),(4,1,1),(1,-1,2),(2,-1,1),(3,-1,0),(2,1,0)}   # (boiler, end, furnace) with the fire door open
def boiler(i,X):
    # shell, butt straps, rivet rows
    t=np.linspace(0,2*np.pi,49); ys=np.linspace(BF+.55,BB-.55,6); grid('shell',[[(X+BR*math.cos(a),y,BZ+BR*math.sin(a)) for y in ys] for a in t],[[(a*BR/6,y/6) for y in ys] for a in t])
    for y in(BF+7.,BB-7.): grid('shell',[[(X+(BR+r)*math.cos(a),y+q,BZ+(BR+r)*math.sin(a)) for q,r in((-.7,0),(-.7,.10),(.7,.10),(.7,0))] for a in t],[[(a*BR/6,q) for q in(0,.02,.25,.27)] for a in t])
    for a in(math.radians(35),math.radians(145)):
        T=lambda u,v,d:(X+(BR+d)*math.cos(a+u/BR),v,BZ+(BR+d)*math.sin(a+u/BR)); slab('shell',T,-1.1,1.1,BF+1,BB-1,0,.12); rivets('bolt',T,[(u,y) for u in(-.85,-.45,.45,.85) for y in np.arange(BF+1.4,BB-1.2,1.1)],.13,.12)
    for y in(BF+4,BF+10,BB-4): # saddles
        for s in(-1,1): add('iron',[(X+s*q,y+e,z) for e in(-.2,.2) for q,z in((1.2,0),(5.6,0),(5.3,2.45),(3.2,1.1),(1.2,.45))],[(0,1,2,3,4),(9,8,7,6,5)]+[(k,k+5,(k+1)%5+5,(k+1)%5) for k in range(5)],[[(0,0)]*5]*2+[[(0,0)]*4]*5)
    lathe('iron',[(0,0),(.9,0),(.9,.25),(.45,.35),(.45,1.3),(.8,1.4),(.8,1.6),(0,1.6)],(X,28.5,BZ+BR-.05),16); 
    for y in(24.,33.): lathe('brass',[(0,0),(.3,0),(.3,.9),(.42,1.),(.42,1.5),(.15,1.9),(0,1.9)],(X+1.8,y,BZ+BR-.3),10)
    for e,(Yf,s) in enumerate(((BF,-1),(BB,1))):
        k_=1 if s>0 else -1; F=lambda u,v,d,Yf=Yf,s=s:(X+u,Yf+s*d,BZ+v); circ=lambda r,n=49,cx=0.,cz=0.:[(cx+r*math.cos(a),cz+r*math.sin(a)) for a in np.linspace(0,2*np.pi,n)]
        # dished flange and end plate
        pr=[(BR,-.55),(BR+.02,-.25),(BR-.10,-.05),(BR-.32,.07),(BR-.60,.10),(BR-.75,.10)]; grid('iron',[[F(r*math.cos(a),r*math.sin(a),d) for r,d in pr] for a in t],[[(a*BR/4,q*.2) for q in range(6)] for a in t]); grid('iron',[[F(q*math.cos(a),q*math.sin(a),.10) for q in np.linspace(.02,BR-.74,9)] for a in t],[[(q*math.cos(a)/4,q*math.sin(a)/4) for q in np.linspace(.02,BR-.74,9)] for a in t]); T=lambda u,v,d:(X+(BR+d)*math.cos(u),v,BZ+(BR+d)*math.sin(u))
        rv=[(a) for a in np.linspace(0,2*np.pi,97)[:-1]]
        for a in rv: ball('bolt',(X+(BR+.02)*math.cos(a),Yf-s*.75,BZ+(BR+.02)*math.sin(a)),.12,n=3,m=6)
        rivets('bolt',F,[(r*math.cos(a+o),r*math.sin(a+o)) for r,o in((BR-.42,0),) for a in rv[::1]],.11,.09)
        # stay bolts above the smokebox
        for z,w in((6.75,2),(6.15,3),(5.5,4)): 
            for q in np.arange(-w,w+.1,1.): ball('bolt',F(q*1.12,z,.18),(.26,.16,.26),n=3,m=6); ball('steel',F(q*1.12,z,.36),(.12,.14,.12),n=3,m=6)
        # smokebox with its doors, narrowing into the uptake
        zz=[(-.55,5.35,1.5),(4.4,5.35,1.7),(5.4,4.4,2.0)]; 
        W_=[(-5.3,-.6),(5.3,-.6),(5.3,3.6),(4.4,4.75),(-4.4,4.75),(-5.3,3.6)]; add('iron',[F(*p,1.55) for p in W_],[tuple(range(6))],[[(p[0]/4,p[1]/4) for p in W_]]); [quad('iron',[F(*p,.1),F(*q,.1),F(*q,1.55),F(*p,1.55)],[(p[0]/4,0),(q[0]/4,0),(q[0]/4,.36),(p[0]/4,.36)]) for p,q in zip(W_,W_[1:]+W_[:1])]
        for a,b in((-5.0,-1.75),(-1.6,1.6),(1.75,5.0)):
            top_=3.45 if abs(a+b)>1 else 4.45; slab('iron',F,a,b,-.42,top_,1.55,1.68); frame('iron',F,a+.0,b-.0,-.42,top_,[(0,.0+1.68),(.0,1.78),(.22,1.78),(.22,1.68)]); rivets('bolt',F,[(u,v) for u in np.arange(a+.12,b,.5) for v in(-.30,top_-.12)]+[(u,v) for v in np.arange(.2,top_-.3,.5) for u in(a+.11,b-.11)],.06,1.78)
            for v in(.35,top_-.9): tube('steel',[F(a+.1,v,1.86),F(b-.1,v,1.86)],.07,6); ball('steel',F((a+b)/2,v,1.95),.15,n=4,m=8)
        # uptake: a flat trunk from the smokebox leaning in towards the funnel
        u1=-X*.22; A=[F(-4.4,4.75,.3),F(4.4,4.75,.3),F(4.4,4.75,1.55),F(-4.4,4.75,1.55)]; B_=[(X-3.4+u1,Yf-s*4.2,HC),(X+3.4+u1,Yf-s*4.2,HC),(X+3.4+u1,Yf-s*2.2,HC),(X-3.4+u1,Yf-s*2.2,HC)]
        for a in range(4): b=(a+1)%4; quad('iron',[A[a],A[b],B_[b],B_[a]],[(0,0),(1.5,0),(1.4,2.4),(.1,2.4)])
        for q in(.33,.66): tube('iron',[np.array(A[a%4])*(1-q)+np.array(B_[a%4])*q for a in range(5)],.13,4,cap=False)
        # three furnaces: centre one lowest
        for j,(fx,fz) in enumerate(((-4.15,-2.95),(0,-4.85),(4.15,-2.95))):
            R0=1.92; op=(i,k_,j) in OPEN; FF=lambda u,v,d:F(fx+u,fz+v,d); C=lambda r,n=33,a0=0.,a1=2*np.pi:[(r*math.cos(a),r*math.sin(a)) for a in np.linspace(a0,a1,n)]
            grid('iron',[[FF(p[0]*r,p[1]*r,d) for r,d in((R0+.30,.10),(R0+.30,.42),(R0+.18,.52),(R0-.12,.52),(R0-.12,.30))] for p in C(1.)],[[(q*.3,k*.1) for k in range(5)] for q in range(33)]); rivets('bolt',FF,C(R0+.05,21)[:-1],.085,.52)
            # ash pit below, fire door above, dead plate between
            pit=C(R0-.12,17,np.pi*1.08,np.pi*1.92); poly('dark',FF,pit,-.9 if 0 else .16); poly('glow',FF,[(p[0]*.93,-.62+(p[1]+.62)*.32) for p in pit],.18); [slab('iron',FF,q-.05,q+.05,-R0*math.sqrt(max(0,1-(q/R0)**2))+.1,-.55,.20,.30) for q in(-1.1,-.55,0,.55,1.1)]
            up=C(R0-.12,17,-.10,np.pi+.10); 
            if op:
                poly('fire',FF,C(1.22,21)[:-1],-.0+.14); grid('iron',[[FF(p[0]*r,p[1]*r+.0,d) for r,d in((1.8,.44),(1.25,.44),(1.22,.15))] for p in C(1.,25)],[[(q*.3,k*.2) for k in range(3)] for q in range(25)])
                sg=-1 if fx<=0 else 1; H=lambda u,v,d:FF(sg*(1.55+d),v,.62+u); P=[(.0+1.35*(1+math.cos(a))*.95,1.35*math.sin(a)) for a in np.linspace(0,2*np.pi,21)]; [poly('iron',H,P[:-1],d) for d in(0,.16)]; grid('iron',[[H(*p,d) for d in(0,.16)] for p in P],[[(0,0)]*2]*21); [tube('steel',[FF(sg*1.75,v,.5),H(1.6,v,.08)],.09,6) for v in(-.6,.6)]
                lamp(*FF(0,.1,.9),100,(1,.50,.20),.9,'AREA',h=1.4,to=FF(0,-.35,8)); lamp(*FF(0,.2,1.4),30,(1,.52,.22),.5)
            else:
                poly('iron',FF,C(R0-.12,33)[:-1],.40,(3,3)) if 0 else poly('iron',FF,up,.36,(3,3)); slab('iron',FF,-1.3,1.3,-.34,1.05,.36,.52); frame('iron',FF,-1.3,1.3,-.34,1.05,[(0,.52),(0,.62),(.16,.62),(.16,.52)]); [tube('steel',[FF(-1.72,v,.58),FF(1.15,v,.62)],.075,6) for v in(-.05,.75)]; tube('steel',[FF(1.35,-.3,.62),FF(1.35,1.0,.62)],.07,6); ball('steel',FF(1.35,.35,.74),.13,n=4,m=8)
                for u in np.linspace(-.6,.6,5): 
                    for v in(.2,.5): poly('glow',FF,[(u+.05*math.cos(a),v+.05*math.sin(a)) for a in np.linspace(0,6.283,7)[:-1]],.53)
            slab('iron',FF,-R0+.05,R0-.05,-.62,-.44,.1,.75)
        # water gauges and pressure gauge
        for u in(-6.2,6.2): tube('brass',[F(u,-.4,.25),F(u,2.6,.25)],.09,6); tube('glassg',[F(u,.3,.55),F(u,2.0,.55)],.08,8); [ball('brass',F(u,v,.45),.16,n=4,m=8) for v in(.2,2.1)]
        poly('gauge',F,[(5.9+.42*math.cos(a),3.6+.42*math.sin(a)) for a in np.linspace(0,2*np.pi,25)[:-1]],.42,uvf=lambda u,v:(.5+(u-5.9)/.86,.5+(v-3.6)/.86)); tube('brass',[F(5.9+.45*math.cos(a),3.6+.45*math.sin(a),.40) for a in np.linspace(0,2*np.pi,25)],.06,6,cap=False)
for i,X in enumerate(CX): boiler(i,X)
# ---------------- overhead: steam mains, valves, ventilation trunks, ladders
for y,r in((21.5,.62),(35.5,.62)): tube('pipe',[(x,y,18.6) for x in np.linspace(-41,41,9)],r,14); [tube('steel',[(x-.12,y,18.6),(x+.12,y,18.6)],r+.28,16) for x in(-30,-11,9,26)]; [(tube('pipe',[(X,28.5,BZ+BR+1.4),(X,28.5,18.2),(X,y+(1 if y<28 else -1)*.0,18.6)],.34,10)) for X in CX]
for X in CX: 
    for y in(24.8,32.2): lathe('iron',[(0,0),(.55,0),(.55,.7),(.3,.9),(.3,1.3),(0,1.3)],(X,y,17.4),10); tube('red',[(X+.75*math.cos(a),y+.75*math.sin(a),18.95) for a in np.linspace(0,2*np.pi,15)],.07,5,cap=False); [tube('red',[(X,y,18.95),(X+.75*math.cos(a),y+.75*math.sin(a),18.95)],.05,4) for a in(0,2.09,4.19)]; tube('steel',[(X,y,18.6),(X,y,19.)],.07,6)
for y,s in((14.,1),(43.,-1)):
    for x in(-26.2,-8.7,8.7,26.2):   # fan trunks blowing down into the firing space
        box('frame',x-1.5,x+1.5,y-1.1,y+1.1,14.2,HC,skip='+z,-z'); box('dark',x-1.4,x+1.4,y-1.,y+1.,14.6,14.7); [box('frame',x-1.5,x+1.5,y+q-.04,y+q+.04,14.1,14.6) for q in(-.7,-.35,0,.35,.7)]; rivets('bolt',WY(y-s*1.1,-s),[(x+q,z) for q in(-1.3,1.3) for z in np.arange(14.6,HC,.8)],.07)
    for r_,z,q in((.24,16.8,2.9),(.15,17.4,3.5),(.15,16.2,3.4)): tube('pipe',[(x,y-s*q,z) for x in np.linspace(-43,43,7)],r_,8)
def cagelamp(x,y,z):
    tube('steel',[(x,y,z+.55),(x,y,HC)],.05,5); lathe('frame',[(0,.6),(.22,.55),(.95,.1),(1.0,0),(.92,0),(.2,.45)],(x,y,z),18); ball('bulb',(x,y,z+.02),(.20,.20,.27),n=8,m=10); [tube('steel',[(x+.30*math.cos(a)*math.sin(t),y+.30*math.sin(a)*math.sin(t),z+.1-.42*math.cos(t)) for t in np.linspace(1.9,0,7)],.02,4) for a in np.arange(0,6.28,1.05)]; lamp(x,y,z-.5,1700,(1,.90,.74),.16)
for y in(14.,43.): [cagelamp(x,y,11.6) for x in(-35,-17.5,0,17.5,35)]
for y in(4.7,LY-4.7): cagelamp(DX,y,8.6)
for x in(-26.2,-8.7,8.7,26.2): lamp(x,28.5,16.,900,(1,.90,.74),.3)
def ladder(x,y,s):
    for q in(-.75,.75): tube('steel',[(x+q,y,0),(x+q,y+s*1.6,HC)],.08,6)
    for k in range(1,21): t=k/21; tube('steel',[(x-.75,y+s*1.6*t,HC*t),(x+.75,y+s*1.6*t,HC*t)],.05,5)
ladder(41.6,10.8,-.55); ladder(-41.6,LY-10.8,.55); box('dark',40.4,42.8,9.6,11.2,HC-.05,HC+.0,skip='+z')
# stokehold telegraph, firing indicators, ash hoist
def tele(x,y,s,z=8.8):
    F=WY(y,s); slab('iron',F,x-.75,x+.75,z-.4,z+2.6,0,.55); rect('tele',F,x-.62,x+.62,z-.2,z+2.4,.57,uv=(1,0,0,1) if s>0 else (0,1,0,1)); [ball('steel',F(x+a,z+b,.5),.13,n=4,m=8) for a in(-.78,.78) for b in(-.1,.7,1.5,2.3)]; tube('pipe',[F(x,z+2.6,.3),F(x,HC-1.3,.3)],.10,6); lathe('brass',[(0,0),(.34,0),(.30,.16),(.16,.28),(0,.30)],F(x+1.15,z+1.9,.35),14)
tele(5.2,BK+.02,1); tele(-5.2,LY-BK-.02,-1)
for y,s in((BK+.02,1),(LY-BK-.02,-1)):
    F=WY(y,s)
    for X in CX: 
        X=X+(4.6 if abs(X)>1 else -7.6); X=min(max(X,-40),40); C=[(X+.62*math.cos(a),9.4+.62*math.sin(a)) for a in np.linspace(0,2*np.pi,23)]; poly('gauge',F,C[:-1],.42,uvf=lambda u,v:(.5+(u-X)/1.3,.5+(v-9.4)/1.3)) if 0 else poly('frame',F,C[:-1],.42); grid('brass',[[F(*p,d) for d in(0,.46)] for p in C],[[(0,0)]*2]*23); slab('glassg',F,X-.34,X+.34,9.1,9.7,.42,.46); tube('pipe',[F(X,10.,.2),F(X,HC-1.4,.2)],.07,5)
def hoist(x,y,s):
    F=WY(y,s); tube('iron',[F(x,0.4,.8),F(x,7.,.8)],.55,14); tube('steel',[F(x,7.,.8),F(x,9.6,.8)],.16,8); [tube('steel',[F(x+q,7,.8),F(x+q,16.4,.8)],.10,6) for q in(-.6,.6)]; slab('iron',F,x-.9,x+.9,16.2,17.6,.3,1.3); lathe('iron',[(0,0),(.95,0),(.95,.2),(0,.2)],F(x,0,.8),14); wire=[F(x+.4,17.,1.0),F(x+2.6,17.,1.2)]; tube('steel',wire,.04,5); C=[F(x+2.6+.5*math.cos(a),17.+.5*math.sin(a),1.2) for a in np.linspace(0,2*np.pi,17)]; tube('steel',C,.09,6,cap=False); tube('steel',[F(x+3.1,17.,1.2),F(x+3.1,5.2,1.2)],.04,5); lathe('iron',[(0,0),(.95,0),(1.05,.3),(1.05,2.5),(.9,2.6),(.9,2.4),(0,2.3)],np.array(F(x+3.1,2.2,1.9)),16); [tube('steel',[F(x+3.1+q,4.75,1.9),F(x+3.1,5.3,1.2)],.05,5) for q in(-.95,.95)]
hoist(-23.6,BK+.02,1)   # aft port side, as in boiler room 3
def ejector(x,sg):   # hopper, water jet valve, pipe leaning outboard
    F=WY(BK+.02,1); T=[(x-1.15,1.9),(x+1.15,1.9)]; top=[F(x-1.2,3.5,.1),F(x+1.2,3.5,.1),F(x+1.2,2.9,2.1),F(x-1.2,2.9,2.1)]; bot=[F(x-.5,1.2,.3),F(x+.5,1.2,.3),F(x+.5,1.2,1.2),F(x-.5,1.2,1.2)]
    for i in range(4): j=(i+1)%4; [(KEEP.add(CID[0]),quad('iron',q,[(0,0),(.5,0),(.5,.6),(0,.6)])) for q in((bot[i],bot[j],top[j],top[i]),(top[i],top[j],bot[j],bot[i]))]; tube('iron',[top[i],top[j]],.07,6)
    quad('dark',[F(x-.9,2.3,.25),F(x+.9,2.3,.25),F(x+.9,2.1,1.7),F(x-.9,2.1,1.7)],[(0,0)]*4)
    tube('iron',[F(x,1.3,.75),F(x,.55,.75),F(x+sg*.7,.5,.75)],.36,12); tube('iron',[F(x+sg*.7,.5,.75),F(x+sg*1.5,1.1,.62),F(x+sg*2.0,3.2,.55),F(x+sg*2.9,HC-1.,.55)],.30,12)
    for z,k in((3.2,2.0),(8.,2.24),(13.,2.5)): tube('steel',[F(x+sg*k,z-.12,.55),F(x+sg*(k+.012),z+.12,.55)],.46,12)
    tube('pipe',[F(x-sg*2.,.4,.5),F(x,.5,.75)],.16,8); C=[F(x-sg*1.4+.34*math.cos(a),1.55,.6+.34*math.sin(a)) for a in np.linspace(0,2*np.pi,15)]; tube('steel',C,.045,6,cap=False); tube('steel',[F(x-sg*1.4,.4,.6),F(x-sg*1.4,1.55,.6)],.05,6); tube('steel',[C[0],C[7]],.03,4)
ejector(-30.6,-1); ejector(30.6,1)
# ---------------- tools, barrows, ash
def shovel(p,q,m='wood'): 
    p,q=np.array(p,float),np.array(q,float); d=(q-p)/np.linalg.norm(q-p); tube(m,[p,p+(q-p)*.72],.06,6); n=np.cross(d,[0,0,1.]); n/=np.linalg.norm(n)+1e-9; u=np.cross(n,d); a=p+(q-p)*.70; P=[[a+d*t*1.35+n*w*(.50 if t>.1 else .30)+u*(abs(w)**2*.12) for w in(-1,-.5,0,.5,1)] for t in(0,.2,.6,1.)]; grid('steel',P,[[(0,0)]*5]*4); grid('steel',[[v-u*.03 for v in r] for r in P],[[(0,0)]*5]*4,flip=True); tube(m,[p-n*.28,p+n*.28],.06,6)
for x,y,dx,dy in((-31.6,12.,1.5,.9),(-12.6,13.,-1.3,.8),(15.,12.6,1.,1.2),(29.6,44.6,1.4,-.7),(-14.,45.4,-1.2,-.8)): shovel((x,y,.12),(x+dx*2.2,y+dy*1.1,.12))
for x,y,s in((-22.2,BK+.55,1),(24.4,BK+.55,1),(-29.8,LY-BK-.55,-1)): shovel((x,y,4.4),(x+.25,y+s*1.2,.1))
for x,y,s,L in((3.7,BK+.6,1,9.),(4.1,BK+.6,1,8.4),(4.6,BK+.7,1,9.2),(-4.,LY-BK-.6,-1,9.),(-4.5,LY-BK-.6,-1,8.6)): tube('steel',[(x,y+s*.9,.05),(x+.12,y+.0,L)],.055,6); box('steel',x-.35,x+.35,y+s*.8,y+s*1.,.0,.35)
def barrow(x,y,deg,load=True):
    a=math.radians(deg); f=lambda u,v,z:(x+u*math.cos(a)-v*math.sin(a),y+u*math.sin(a)+v*math.cos(a),z); T=[f(*p) for p in((-1.5,-1.15,2.3),(1.7,-1.15,2.3),(1.7,1.15,2.3),(-1.5,1.15,2.3))]; B_=[f(*p) for p in((-.9,-.75,1.),(1.,-.75,1.),(1.,.75,1.),(-.9,.75,1.))]
    for i in range(4): j=(i+1)%4; quad('iron',[B_[i],B_[j],T[j],T[i]],[(0,0),(.6,0),(.6,.4),(0,.4)]); tube('iron',[T[i],T[j]],.06,5)
    quad('iron',B_[::-1],[(0,0)]*4); [tube('wood',[f(2.,s*.45,.8),f(-1.2,s*.9,1.),f(-3.2,s*1.05,1.9)],.08,6) for s in(-1,1)]; [tube('iron',[f(-1.,s*.8,1.),f(-1.1,s*.9,0)],.07,6) for s in(-1,1)]; tube('iron',[f(2.15+.7*math.cos(t),0,.72+.7*math.sin(t)) for t in np.linspace(0,6.283,19)],.10,6,cap=False); tube('steel',[f(2.15,-.45,.72),f(2.15,.45,.72)],.07,6); [tube('steel',[f(2.15,0,.72),f(2.15+.7*math.cos(t),0,.72+.7*math.sin(t))],.04,4) for t in np.arange(0,6.28,1.05)]
    P=[[f(-1.45+3.1*i/9,-1.1+2.2*j/7,2.1+.9*math.sin(math.pi*i/9)*math.sin(math.pi*j/7)+rs.uniform(0,.16)) for j in range(8)] for i in range(10)]; grid('coal',P,[[(p[0]/2.2,p[1]/2.2) for p in q] for q in P])
barrow(-6.8,12.6,200); barrow(22.6,13.,15); barrow(-4.6,44.4,170)
for x,y in((-28.3,13.2),(5.4,13.8),(-10.6,44.2)): lathe('iron',[(0,.05),(.62,.05),(.75,1.4),(.80,1.4),(.72,.95),(0,.9)],(x,y,0),14)
heap(0.4,BF-2.2,1.6,1.1,.55); heap(-17.2,BF-2.4,1.5,1.,.5); heap(16.8,BB+2.4,1.7,1.1,.6); heap(-34.8,BB+2.3,1.4,1.,.5); heap(35.4,BF-2.2,1.5,1.,.5)
for x in np.arange(-38,39,9.5): lumps(x,13.4,3.4,13); lumps(x,44.,3.2,11)
eyes=[(x,y,z) for x in np.arange(-41,42,5.5) for y in(13.6,43.4) for z in(5.4,1.6)]+[(x,y,z) for x in(-26.2,-8.7,8.7,26.2) for y in(22,28.5,35) for z in(5.,2.,17.)]+[(DX,y,5) for y in(-6,-2,3,6,LY-6,LY-3,LY+3,LY+6)]+[(x,y,16.) for x in(-35,-17,0,17,35) for y in(11.5,45.5)]+[(x,y,HC-2.) for x in(-22,-4,4,22,40) for y in(12,28.5,45)]
VIEWS=dict(aisle=((-24,12.6,5.35),(14,17.5,5.2),74),front=((-2.5,11.4,5.4),(1.5,18.5,6.2),84),door=((9.,15.6,5.3),(DX,0,5.6),72),ash=((-24.5,15.6,5.3),(-31,9,4.2),74),gap=((8.75,12.,5.3),(8.7,40,6.),74),up=((14,12.4,5.3),(-6,20,15),80),coal=((-13,16,5.3),(-23,9,4.6),74),fore=((30,43.6,5.3),(-10,42,5.),74))
if __name__=='__main__': finish('boiler',eyes,VIEWS,[(-16,14,5.),(16,43,5.)],lambda:walkgrid(-44,44,-8,65,(-24,13.,0),N=4,rad=.68,skip=('coal',),step=.5,layers=1),sky=((0,0,0),0.),res=3072,exposure=1.6)
