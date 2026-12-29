# The ship's side below the white, her name, anchors, rudder and stem. Run by _ends.py with its names.
# Half breadths: outer walls of the rooms on the 1911 deck plans (D, E, F, G Deck), .9 ft added for frames and plating. Profile of stem, counter and rudder: the builders' side view of 1911.
# Edge of the paint, name, openings and hawse pipe: F. G. O. Stuart's photograph of her leaving Southampton on 10 April 1912 (camera and places: research/plans/stuart.py).
HLT=[(-27.5,None),(-38.,[(-549,3.),(-547,10.5),(-544.5,17.5),(-540,26.5),(-531,32.6),(-522,35.1),(-504,37.3),(-486,39.3),(-468,40.6),(-450,41.6),(-432,42.6),(-414,43.4),(-396,44.4),(-378,45.3),(-340,46.25),(20,46.25),(42,46.),(60,45.7),(78,45.2),(96,44.6),(114,43.8),(132,42.9),(150,41.3),(168,39.5),(186,37.5),(204,34.9),(222,31.1),(240,26.7),(258,21.4),(276,15.2),(294,7.6),(306,2.3),(311.7,.3)]),
 (-47.,[(-549,.5),(-540,5.4),(-531,13.4),(-522,21.4),(-504,28.2),(-486,32.8),(-468,36.3),(-450,38.8),(-432,40.2),(-414,41.4),(-396,42.9),(-378,43.9),(-350,45.2),(-310,46.25),(0,46.25),(42,45.4),(60,45.),(78,44.7),(96,43.9),(114,43.1),(132,41.7),(150,39.9),(168,38.3),(186,35.8),(204,32.2),(222,28.),(240,23.),(258,17.8),(276,12.5),(294,6.5),(306,1.8),(311.,.3)]),
 (-55.5,[(-549,.45),(-540,2.4),(-522,11.3),(-504,19.8),(-486,26.6),(-468,31.6),(-450,35.4),(-432,38.8),(-414,41.2),(-396,42.4),(-378,44.),(-340,45.6),(-300,46.25),(0,46.25),(42,45.5),(60,45.2),(78,44.7),(96,44.),(114,42.8),(132,40.9),(150,39.),(168,36.7),(186,32.8),(204,29.4),(222,24.8),(240,20.6),(258,16.),(276,10.9),(294,5.6),(306,1.5),(310.4,.3)]),
 (-63.5,[(-549,.4),(-540,1.),(-522,6.5),(-504,13.7),(-486,19.5),(-468,24.8),(-450,29.6),(-432,34.1),(-414,37.9),(-396,39.9),(-378,42.),(-340,44.6),(-290,46.25),(-10,46.25),(42,45.4),(60,44.9),(78,44.),(96,43.),(114,41.3),(132,39.),(150,36.3),(168,33.8),(186,30.),(204,25.9),(222,22.3),(240,17.7),(258,13.9),(276,9.4),(294,4.8),(306,1.2),(309.8,.3)])]
def pch(X,Y):
    """smooth curve through the points that never overshoots them"""
    X,Y=np.array(X,float),np.array(Y,float); h=np.diff(X); d=np.diff(Y)/h; m=np.zeros(len(X)); m[0],m[-1]=d[0],d[-1]
    for i in range(1,len(X)-1): m[i]=0. if d[i-1]*d[i]<=0 else (h[i-1]+h[i])*3/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    def f(x):
        x=min(max(x,X[0]),X[-1]); i=min(max(int(np.searchsorted(X,x))-1,0),len(h)-1); t=(x-X[i])/h[i]; return float((1+2*t)*(1-t)**2*Y[i]+t*(1-t)**2*h[i]*m[i]+t*t*(3-2*t)*Y[i+1]+t*t*(t-1)*h[i]*m[i+1])
    return f
HLT.append((-78.,[(y,max(.3,w-.8*(dict(HLT[-2][1]).get(y,w)-w)*14.5/8)) for y,w in HLT[-1][1]]))   # below G Deck, for the bow that the curve lifts out of the water
HLF=[pch(*zip(*t)) for z,t in HLT[1:]]; HLZ=[z for z,t in HLT]
CTR=lambda y:float(np.interp(y,[-578.7,-571.2,-560.,-549.],[-21.7,-28.8,-33.2,-37.3]))   # underside of the counter on the middle line
EDG_=[(-578.7,5.8),(-534,5.2),(-471,4.5),(-414.7,4.3),(-380,4.15),(-300,4.1),(94,4.1),(133.2,4.3),(186.2,4.5),(199.5,4.65),(240,4.8),(273,5.1),(299,5.7),(312.6,6.1)]; edge=lambda y:C_+float(np.interp(y,*zip(*EDG_)))   # upper edge of the black
YE=lambda z:312.6-max(0.,-27.5-z)*.0778   # the stem leans back a little on its way down
def tuck(y,z):
    """rounded section of the counter, and of the hull just before it, above its lowest line"""
    c=CTR(y) if y<=-549. else -37.3-(y+549.)*.55; zt=float(np.interp(y,[-578.7,-565.,-549.],[-18.5,-21.,-27.5])); t=(z-c)/(zt-c); return 0. if t<=0 else float(np.interp(y,HA[:,0],HA[:,1]))*(1-(1-min(1.,t))**2.5)**.4
def hh(y,z):
    """half breadth of the plating at any height"""
    if y<=-549.: return tuck(y,z)
    if z>=-27.5: return hw(y,z)
    w=max(0.,pch(HLZ[::-1],[f(y) for f in HLF][::-1]+[hw(y,-27.5)])(max(z,-78.))); return max(w,tuck(y,z)) if y<-522. else w
def black(ys):
    top=lambda y:min(edge(y),C_+4.3) if 133.2<=y<=186.2 or -471.<=y<=-414.7 else edge(y)
    ZR=[None,-27.5,-30.5,-34.,-38.,-42.5,-47.,-51.,-55.5,-60.,-64.,-70.,-78.]
    def lean(y,z): return y-(312.6-YE(z))*max(0.,(y-270.)/42.6)**2
    def col(y,s):
        t0=top(y)-.5
        if y<=-549.: c=CTR(y); return [(s*hh(y,c+(t0-c)*k),y,c+(t0-c)*k) for k in[(1-j/11.)**1.8 for j in range(12)]]
        return [(s*max(hh(lean(y,z),z),.3 if y>300 else 0.),lean(y,z),z) for z in[t0]+ZR[1:]]
    for s in(1,-1):
        A=[y for y in ys if y>=-549.]; G=[col(y,s) for y in A]; c=CTR(-549.); k0=[c+(top(-549.)-.5-c)*k for k in[(1-j/11.)**1.8 for j in range(12)]]
        G[0]=[(s*max(.4,hh(-549.,z)),-549.,z) for z in[top(-549.)-.5]+ZR[1:]]; PR.toward('hull',G,[[(0,0)]*len(G[0])]*len(G),(s,0,0))
        B=[y for y in ys if y<=-549.]; G=[col(y,s) for y in B]; PR.toward('hull',G,[[(0,0)]*len(G[0])]*len(G),(s,0,-.5))
        PR.toward('gold',[[(s*(hh(y,z)+.03),y,z) for z in(top(y),top(y)-.5)] for y in ys],[[(0,0)]*2]*len(ys),(s,0,0))
    PR.toward('hull',[[(x,lean(312.6,z)+.02,z) for x in(-.3,.3)] for z in[top(312.)]+ZR[1:]],[[(0,0)]*2]*len(ZR),(0,1,0))
    R=[(-551.,-37.3),(-552.7,-45.3),(-557.1,-52.3),(-561.5,-59.3),(-563.2,-62.8),(-563.6,-70.)]   # the rudder, as far as it stands out of the water
    [PR.toward('hull',[[(s*.45,-548.9,z),(s*.12,y,z)] for y,z in R],[[(0,0)]*2]*len(R),(s,0,0)) for s in(1,-1)]; PR.toward('hull',[[(-.12,y,z),(.12,y,z)] for y,z in R],[[(0,0)]*2]*len(R),(0,-1,0)); tube('hull',[(0,-549.6,-36.6),(0,-549.6,-70.)],.62,10)
# ---- letters: plain strokes in yellow, cut into the plates
def glyph(ch,t=.13):
    w=dict(T=.74,I=t,A=.80,N=.74,C=.74,L=.62,V=.80,E=.62,R=.70,P=.68,O=.80)[ch]; R=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; arc=lambda cx,cy,rx,ry,a0,a1,n:[[(cx+(rx-k*t)*math.cos(a),cy+(ry-k*t)*math.sin(a)) for a in np.radians(np.linspace(a0,a1,n+1))] for k in(0,1)]
    strip=lambda q:[[q[0][i],q[0][i+1],q[1][i+1],q[1][i]] for i in range(len(q[0])-1)]
    if ch=='T': P=[R(0,w,1-t,1),R(w/2-t/2,w/2+t/2,0,1-t)]
    elif ch=='I': P=[R(0,t,0,1)]
    elif ch=='A': P=[[(0,0),(t*1.1,0),(w/2+t*.45,1),(w/2-t*.55,1)],[(w-t*1.1,0),(w,0),(w/2+t*.55,1),(w/2-t*.45,1)],R(w*.24,w*.76,.26,.26+t*.9)]
    elif ch=='V': P=[[(0,1),(t*1.1,1),(w/2+t*.45,0),(w/2-t*.55,0)],[(w-t*1.1,1),(w,1),(w/2+t*.55,0),(w/2-t*.45,0)]]
    elif ch=='N': P=[R(0,t,0,1),R(w-t,w,0,1),[(t*.2,1),(t*1.35,1),(w-t*.2,0),(w-t*1.35,0)]]
    elif ch=='C': P=strip(arc(w/2,.5,w/2,.5,48,312,14))
    elif ch=='O': P=strip(arc(w/2,.5,w/2,.5,0,360,18))
    elif ch=='L': P=[R(0,t,0,1),R(t,w,0,t)]
    elif ch=='E': P=[R(0,t,0,1),R(t,w,0,t),R(t,w,1-t,1),R(t,w*.86,.46,.46+t)]
    elif ch in'PR': P=[R(0,t,0,1)]+strip([[(t,1),(w*.62,1)]+[(w*.62+(w*.38)*math.sin(a),.74+.26*math.cos(a)) for a in np.radians((30,60,90,120,150))]+[(w*.62,.48),(t,.48)],[(t,1-t),(w*.62,1-t)]+[(w*.62+(w*.38-t)*math.sin(a),.74+(.26-t)*math.cos(a)) for a in np.radians((30,60,90,120,150))]+[(w*.62,.48+t),(t,.48+t)]])+([[(w*.42,.5),(w*.42+t*1.1,.5),(w,0),(w-t*1.15,0)]] if ch=='R' else [])
    return w,P
def write(txt,F,h,at=None,pitch=None,gap=.42):
    """letters of height h; F(u,v) gives the place on the plating and the way out; at: middles of the letters"""
    if at is None:
        w=[glyph(c)[0]*h for c in txt]; tot=sum(w)+gap*h*(len(txt)-1); u=-tot/2; at=[]
        for x in w: at.append(u+x/2); u+=x+gap*h
    for ch,u in zip(txt,at):
        w,P=glyph(ch)
        for q in P:
            V=[F(u+(x-w/2)*h,(y-.5)*h) for x,y in q]; n=np.mean([v[1] for v in V],0); KEEP.add(CID[0]); p=[tuple(np.array(v[0],float)) for v in V]; c=np.cross(np.subtract(p[1],p[0]),np.subtract(p[2],p[0])); add('nameg',p if np.dot(c,n)>0 else p[::-1],[(0,1,2,3)],[[(0,0)]*4])
mat('nameg',(.50,.36,.085),.55,web=FAR)
def out(s,y,z,e=.045):
    """a point on the plating and the way out from it"""
    d=.6; a=np.array((s*hh(y,z),y,z)); ty=np.array((s*(hh(y+d,z)-hh(y-d,z)),2*d,0.)); tz=np.array((s*(hh(y,z+d)-hh(y,z-d)),0.,2*d)); n=np.cross(ty,tz)*s; n/=np.linalg.norm(n); n=n if n[0]*s>0 else -n; return a+n*e,n,ty/np.linalg.norm(ty),tz/np.linalg.norm(tz)
NMY=[261.3,264.,266.3,268.8,271.,273.,275.]; NMZ=lambda y:-25.05+.018*(y-261.3)   # middles of the letters as the photograph shows them
for s in(1,-1): write('TITANIC',lambda u,v,s=s:out(s,(u if s>0 else NMY[0]+NMY[-1]-u),NMZ(268.)+v)[:2],1.5,NMY)
def astern(z,n=60):
    """the plating round the stern at height z, from port to starboard, with the length along it"""
    lo,hi=-578.7,-549.
    for _ in range(40): m=(lo+hi)/2; lo,hi=(lo,m) if hh(m,z)>0 else (m,hi)
    ys=hi+(-549.-hi)*np.linspace(0,1,n)**2; R=np.array([(hh(y,z),y) for y in ys]); R[0]=(0.,hi); L=np.r_[0,np.cumsum(np.hypot(*np.diff(R,axis=0).T))]; return R,L
def sternpt(u,z):
    R,L=astern(z); s=1 if u>=0 else -1; return np.array((s*np.interp(abs(u),L,R[:,0]),np.interp(abs(u),L,R[:,1]),z))
def sternF(z0):
    def F(u,v):
        p=sternpt(u,z0+v); a=sternpt(u+.3,z0+v)-sternpt(u-.3,z0+v); b=sternpt(u,z0+v+.2)-sternpt(u,z0+v-.2); n=np.cross(a,b); n/=np.linalg.norm(n); n=n if n[1]<0 else -n; return p+n*.05,n
    return F
write('TITANIC',sternF(-23.6),1.35,gap=.62); write('LIVERPOOL',sternF(-25.7),1.,gap=.55)
# ---- openings for mooring lines, hawse pipes with the anchors, the pipe of the centre anchor in the stem
def lip(s,y,z,a,b,r,m='hull',deep=True):
    p,n,ty,tz=out(s,y,z,.02); K=np.linspace(0,2*np.pi,21); tube(m,[tuple(p+ty*a*math.cos(t)+tz*b*math.sin(t)+n*r*.4) for t in K],r,7,cap=False)
    if deep: KEEP.add(CID[0]); q=[tuple(p+ty*a*math.cos(t)+tz*b*math.sin(t)+n*.03) for t in K[:-1]]; c=np.cross(np.subtract(q[5],q[0]),np.subtract(q[10],q[0])); add('gloom',q if np.dot(c,n)>0 else q[::-1],[tuple(range(20))],[[(0,0)]*20])
    return p,n,ty,tz
for s in(1,-1):
    for y,z in((255.,-25.6),(280.5,-24.7),(185.6,-26.2),(137.1,-26.4),(-418.7,-25.9),(-469.8,-25.9),(-546.6,-25.4),(-562.4,-25.1)): lip(s,y,z,1.05,.72,.17)
    p,n,ty,tz=lip(s,296.6,-32.3,2.6,3.4,.30); ty=ty*1.; X=lambda u,v,w:tuple(p+ty*u+tz*v+n*w)   # stockless anchor, 7 3/4 tons, home in its pipe: crown and flukes outside
    def slab_(P0,P1,m='iron'):
        k=len(P0); V=[X(*q) for q in P0]+[X(*q) for q in P1]; add(m,V,[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(k)],[[(0,0)]*k]*2+[[(0,0)]*4]*k)
    slab_([(-3.1,-3.0,.05),(3.1,-3.0,.05),(3.1,-1.6,.05),(-3.1,-1.6,.05)],[(-2.7,-2.8,1.7),(2.7,-2.8,1.7),(2.7,-1.8,1.5),(-2.7,-1.8,1.5)]); slab_([(-.65,-1.7,.05),(.65,-1.7,.05),(.6,1.6,.05),(-.6,1.6,.05)],[(-.55,-1.7,1.1),(.55,-1.7,1.1),(.5,1.2,.3),(-.5,1.2,.3)])
    for q in(-1,1): slab_([(q*2.95,-1.7,.3),(q*1.35,-1.7,.3),(q*1.75,2.5,.3),(q*2.15,2.9,.3)][::q],[(q*2.75,-1.7,1.35),(q*1.5,-1.7,1.35),(q*1.85,2.2,.75),(q*2.05,2.6,.7)][::q])
tube('hull',[(1.15*math.cos(t),312.75+.25*math.sin(t)-.1,-28.6+1.75*math.sin(t)) for t in np.linspace(0,2*np.pi,19)],.48,8,cap=False); poly('gloom',lambda u,v,d:(-u,312.95+d,-28.6+v),[(.95*math.cos(t),1.5*math.sin(t)) for t in np.linspace(0,2*np.pi,17)[:-1]],0)
