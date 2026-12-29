"""Reciprocating engine room, after The Shipbuilder 1911: Plate VII (elevation), Plate VIII (plan), Fig. 53 (section), Fig. 54 (engine in the erecting shop), Fig. 55 (IP cylinder), Fig. 59 (crankshaft).
X starboard, Y towards the bow, Z above the engine room floor plates (about 4.9 ft above the real tank top). Everything that turbine.py shares with this room is a function at the top; the room itself is only drawn when this file is run."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
PI=math.pi; LO=[0]   # LO: 1 while the plain distant version of a repeated shape is being drawn
def V(*a): return np.array(a,float)
def unit(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def basis(d,ref=None):
    d=unit(d); r=np.asarray(ref if ref is not None else ((0,0,1.) if abs(d[2])<.9 else (1.,0,0)),float); e=unit(r-d*(r@d)); return e,np.cross(d,e)
def sure(c): KEEP.update(range(c,CID[0]))   # drawn facing outwards: no voting needed
def bx(m,*a,**k): c=CID[0]; box(m,*a,**k); sure(c)
def turn(m,prof,p,d=(0,0,1),seg=20,a0=0.,a1=360.,ref=None,sc=(4.,4.)):
    """turned shape round any axis: prof (r,t), t along d. Faces out when it runs from the axis outwards, along, and back in"""
    seg=max(6,round(seg*.4)) if LO[0] else seg; p=np.asarray(p,float); d=unit(d); e,f=basis(d,ref); pr=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; t=np.radians(np.linspace(a0,a1,seg+1)); rm=pr[:,0].max()
    G=p+d*pr[:,1][None,:,None]+pr[:,0][None,:,None]*(np.cos(t)[:,None,None]*e+np.sin(t)[:,None,None]*f); U=np.stack([np.repeat((t*rm/sc[0])[:,None],len(pr),1),np.repeat((s/sc[1])[None],len(t),0)],-1); c=CID[0]; grid(m,G,U); sure(c)
def disc(m,p,d,r,h,seg=20,b=.0): turn(m,[(0,0),(r-b,0),(r,b),(r,h-b),(r-b,h),(0,h)] if b else [(0,0),(r,0),(r,h),(0,h)],p,d,seg)
def fillet(P,R,n=5):
    P=[np.asarray(p,float) for p in P]; o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=unit(a-b),unit(c-b); th=math.acos(max(-1,min(1,u@v)))
        if th>PI-.02: o.append(b); continue
        t=min(R/math.tan(th/2),.48*min(np.linalg.norm(a-b),np.linalg.norm(c-b))); r=t*math.tan(th/2); m=b+unit(u+v)*(r/math.sin(th/2)); p,q=b+u*t-m,b+v*t-m; w=PI-th
        for k in range(n+1): x=k/n; o.append(m+(math.sin((1-x)*w)*p+math.sin(x*w)*q)/math.sin(w))
    return o+[P[-1]]
def pipe(m,pts,r,seg=10,bend=0.,nb=5,cap=True,sc=(4.,4.)):
    if LO[0]: seg=max(4,round(seg*.4)); nb=1
    P=np.array(fillet(pts,bend,nb) if bend else pts,float); n=len(P); D=np.diff(P,axis=0); D/=np.linalg.norm(D,axis=1,keepdims=True)+1e-12; T=np.r_[D[:1],D[:-1]+D[1:],D[-1:]]; T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    u,_=basis(T[0]); r=np.broadcast_to(np.asarray(r,float),(n,)); t=np.linspace(0,2*PI,seg+1); G=np.empty((seg+1,n,3)); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    for i in range(n): u=unit(u-T[i]*(u@T[i])); w=np.cross(T[i],u); G[:,i]=P[i]+r[i]*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*w)
    U=np.stack([np.repeat((t*r.max()/sc[0])[:,None],n,1),np.repeat((L/sc[1])[None],seg+1,0)],-1); c=CID[0]; grid(m,G,U)
    if cap: add(m,G[:seg,0][::-1],[tuple(range(seg))],[[(0,0)]*seg]); add(m,G[:seg,-1],[tuple(range(seg))],[[(0,0)]*seg])
    sure(c)
def ext(m,P,F,d0,d1,caps=(1,1),sc=(4.,4.),nx=1):
    """a flat outline pushed through from d0 to d1 on surface F(u,v,d)"""
    P=[tuple(map(float,p)) for p in P]
    if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))<0: P=P[::-1]
    c0=np.mean(P,0); o=V(*F(*c0,d0)); q=np.dot(np.cross(V(*F(c0[0]+.01,c0[1],d0))-o,V(*F(c0[0],c0[1]+.01,d0))-o),V(*F(*c0,d0+(d1-d0)*.01))-o); fl=q<0
    if d1<d0: pass
    n=len(P); D=np.linspace(d0,d1,nx+1); Q=P+P[:1]; L=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(Q,Q[1:])])]; c=CID[0]
    grid(m,[[F(*p,d) for d in D] for p in Q],[[(l/sc[0],d/sc[1]) for d in D] for l in L],flip=fl)
    for d,on,rv in((d1,caps[1],fl),(d0,caps[0],not fl)):
        if on: p=P[::-1] if rv else P; add(m,[F(*x,d) for x in p],[tuple(range(n))],[[(x[0]/sc[0],x[1]/sc[1]) for x in p]])
    sure(c)
def rr(u0,u1,v0,v1,r,n=3):
    o=[]
    for cx,cy,a in((u1-r,v0+r,-90),(u1-r,v1-r,0),(u0+r,v1-r,90),(u0+r,v0+r,180)): o+=[(cx+r*math.cos(math.radians(a+90*k/n)),cy+r*math.sin(math.radians(a+90*k/n))) for k in range(n+1)]
    return o
def ngon(r,n=6,a0=0.,c=(0,0)): return [(c[0]+r*math.cos(a0+2*PI*k/n),c[1]+r*math.sin(a0+2*PI*k/n)) for k in range(n)]
def PL(p,d,ref=None):
    """a flat surface at p that faces d: u is ref, v completes it"""
    p=np.asarray(p,float); d=unit(d); e,f=basis(d,ref); return lambda u,v,w:p+e*u+f*v+d*w
def nut(m,p,d,r=.13,h=None,stud=True,a=0.):
    if LO[0] and r<.2: return
    F=PL(p,d); h=h or r*1.0; ext(m,ngon(r,6,a),F,0,h,(0,1)); stud and ext(m,ngon(r*.55,5,a),F,h,h+r*.6,(0,1))
def ringof(m,p,d,R,n,r=.12,h=None,a0=0.,stud=True,arc=360.):
    if LO[0]: return
    F=PL(p,d)
    for k in range(n): a=math.radians(a0+arc*k/n); nut(m,F(R*math.cos(a),R*math.sin(a),0),d,r,h,stud,a)
def torus(m,p,d,R,r,seg=22,sr=6,**k): turn(m,[(R+r*math.cos(a),r*math.sin(a)) for a in np.linspace(0,2*PI,sr+1)],p,d,seg,**k)
def loft(m,S,closed=True,caps=(1,1),sc=4.):
    """skin over a list of loops with the same number of points, ccw seen from the far end"""
    S=np.asarray(S,float); n=S.shape[1]; Q=np.concatenate([S,S[:,:1]],1) if closed else S; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q[0],axis=0),axis=1))]; H=np.r_[0,np.cumsum(np.linalg.norm(np.diff(S.mean(1),axis=0),axis=1))]; c=CID[0]; grid(m,Q.transpose(1,0,2),[[(l/sc,h/sc) for h in H] for l in L])
    if caps[0]: add(m,S[0][::-1],[tuple(range(n))],[[(0,0)]*n])
    if caps[1]: add(m,S[-1],[tuple(range(n))],[[(0,0)]*n])
    sure(c)
def obx(m,c,ax,h,b=0.):
    """box round c with half sizes h along three square axes; b takes the edges off"""
    e=[unit(a) for a in ax]; c=np.asarray(c,float); F=lambda u,v,w:c+e[0]*u+e[1]*v+e[2]*w; P=rr(-h[0],h[0],-h[1],h[1],b,2) if b else R(-h[0],h[0],-h[1],h[1]); ext(m,P,F,-h[2],h[2])
def stamp(g,mirror=False,ren=None,at=(0,0,0),deg=0.,to='main',drop=False,k=1.):
    """copy a group of shapes: turned about z, moved, then mirrored to the port side if asked"""
    for (gg,m),a in list(ACC.items()):
        if gg!=g or not a['v']: continue
        P=np.concatenate(a['v'])*k; t=math.radians(deg)
        if deg: P=np.c_[P[:,0]*math.cos(t)-P[:,1]*math.sin(t),P[:,0]*math.sin(t)+P[:,1]*math.cos(t),P[:,2]]
        P=P+np.asarray(at,float)
        if mirror: P=P*V(-1,1,1)
        b=ACC[(to,ren(m) if ren else m)]; o=b['n']; b['v'].append(P); b['f']+=[tuple(i+o for i in (f[::-1] if mirror else f)) for f in a['f']]; b['uv']+=[u[::-1] if mirror else u for u in a['uv']]; b['n']+=len(P); ids={}
        for c in a['c']:
            if c not in ids: ids[c]=CID[0]; CID[0]+=1; c in KEEP and KEEP.add(ids[c])
        b['c']+=[ids[c] for c in a['c']]
    if drop: [ACC.pop(k) for k in list(ACC) if k[0]==g]
# ---------------- fittings used in both rooms
def flange(m,p,d,r,R,t=.16,n=0,nr=.11,seg=24,nm='nut'):
    """a pair of bolted flanges on a pipe of radius r, middle at p"""
    p=np.asarray(p,float); d=unit(d); turn(m,[(r*.98,-t),(R,-t),(R,-.012),(R-.03,0),(R,.012),(R,t),(r*.98,t)] if R>2 else [(r*.98,-t),(R,-t),(R,t),(r*.98,t)],p,d,seg)
    if n: ringof(nm,p+d*t,d,(r+R)/2+.02,n,nr,stud=False); ringof(nm,p-d*t,-d,(r+R)/2+.02,n,nr,stud=False)
def bellows(m,p,d,r,R,w=.55,seg=36):
    """expansion joint of two thin discs riveted together at the edge (The Shipbuilder, p. 50)"""
    p=np.asarray(p,float); turn(m,[(r,-w),(r+.10,-w*.95),(r+.3,-w*.5),(R-.16,-.09),(R,-.06),(R,.06),(R-.16,.09),(r+.3,w*.5),(r+.10,w*.95),(r,w)],p,d,seg)
def handwheel(m,p,d,R,n=5,rr_=None,hub=None):
    r=rr_ or max(.035,R*.06); d=unit(d); p=np.asarray(p,float)
    if LO[0]: return torus(m,p,d,R,r,20,3)
    torus(m,p,d,R,r,max(16,int(R*24)),5); F=PL(p,d); turn(m,[(0,-R*.10),(R*.2,-R*.10),(R*.2,R*.10),(0,R*.10)],p,d,10)
    for k in range(n): a=2*PI*k/n+.3; pipe(m,[F(R*.15*math.cos(a),R*.15*math.sin(a),0),F(R*math.cos(a),R*math.sin(a),0)],r*.62,5,cap=False)
    R>.5 and nut('nut',p+d*R*.10,d,R*.12)
def offset(P,b):
    P=np.asarray(P,float); a=np.roll(P,1,0); c=np.roll(P,-1,0); u=P-a; v=c-P; u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-12; v/=np.linalg.norm(v,axis=1,keepdims=True)+1e-12; n1=np.c_[-u[:,1],u[:,0]]; n2=np.c_[-v[:,1],v[:,0]]; m=n1+n2; m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-12; return P+m*(b/np.clip((m*n1).sum(1),.45,1))[:,None]
def pad(m,P,F,d0,d1,b=.06,both=True,sc=(4.,4.)):
    """outline pushed through with the edges taken off, as a machined or cast piece has"""
    if LO[0]: return ext(m,P,F,d0,d1)
    P=np.asarray(P,float); A=sum(a[0]*c[1]-c[0]*a[1] for a,c in zip(P,np.roll(P,-1,0))); P=P if A>0 else P[::-1]; I=offset(P,b); c0=P.mean(0); s=1 if d1>d0 else -1
    L=([(I,d0)] if both else [])+[(P,d0+(b*s if both else 0)),(P,d1-b*s),(I,d1)]; S=[[F(*p,d) for p in Q] for Q,d in L]
    o=V(*F(*c0,d0)); q=np.dot(np.cross(V(*F(c0[0]+.01,c0[1],d0))-o,V(*F(c0[0],c0[1]+.01,d0))-o),V(*F(*c0,d0+(d1-d0)*.01))-o)
    loft(m,S if q>0 else [x[::-1] for x in S])
# ---------------- the main engines. Drawn for the starboard side, o = distance outboard of the shaft; the port engine is its mirror image
CX=16.9; ZS=1.15; RC=3.125; LR=13.75; EC=.42; LE=12.5
CY=dict(al=-265.6,ip=-250.0,hp=-229.8,fl=-214.1); VY=dict(al=-258.7,ip=-243.0,hp=-237.05,fl=-221.4); LAG=dict(hp=0.,ip=106.,fl=206.,al=260.)   # crank order after Halpern: degrees behind the high pressure crank
def Q(o,y,z): return V(CX+o,y,z)
def column():
    """one front or back column with its two legs, outline off Plate VII, slopes off Fig. 53; x outwards, y along the ship from the crank centre"""
    o1=lambda z:8.4-(z-2.5)*.1578; o0=lambda z:4.2-(z-2.5)*.0833; a=lambda z:np.interp(z,[2.5,2.9,9.1,11.5,13.4,14.4,17.,17.5,18.0,18.35,18.6,18.72,20.5],[5.4,5.18,3.1,2.42,2.12,2.08,1.96,2.02,2.2,2.45,2.85,3.37,3.37]); b=lambda z:0. if z>=10.7 else (math.sqrt(max(.75**2-(z-9.95)**2,0)) if z>10.17 else 3.05-(z-2.5)*(3.05-.72)/(10.17-2.5)); ZL=[2.5,2.9,4.,5.5,7.,8.5,9.4,10.17,10.4,10.58,10.7,11.5,12.4,13.4,14.4,15.7,17.,17.5,18.,18.35,18.6,18.72,20.5]
    for s in(1,-1):
        S=[]
        for z in ZL:
            A,B,i,o=a(z),b(z),o0(z),o1(z); c=.16; k=min(c,B*2.); S.append([(o-k,B,z),(o,B+k,z),(o,A-c,z),(o-c,A,z),(i+c,A,z),(i,A-c,z),(i,B+k,z),(i+k,B,z)] if s>0 else [(o-k,-B,z),(i+k,-B,z),(i,-B-k,z),(i,-A+c,z),(i+c,-A,z),(o-c,-A,z),(o,-A+c,z),(o,-B-k,z)])
        loft('cast',S)
        F=lambda u,v,d:(u,s*v,d); pad('cast',rr(3.8,9.05,2.86,5.62,.3),F,2.12,2.52,.05); G=lambda u,v,d:(u,s*v,2.52+d)
        for u,v in((4.15,3.15),(4.15,5.32),(5.5,5.36),(6.9,5.36),(8.7,3.15),(8.7,4.25),(8.7,5.32)): nut('nut',G(u,v,0),(0,0,1),.21,.2)
        for u in(4.9,6.6,8.0): ext('cast',[(5.0,2.52),(5.55,2.52),(4.95,3.6),(4.85,3.6)],lambda v,z,d,u=u:(u+d,s*v,z),-.07,.07)
    # head flange, guide face and the ribs that hold it
    F=lambda u,v,d:(u,v,d); pad('cast',rr(2.09,5.72,-3.37,3.37,.45),F,20.5,20.83,.05); pad('cast',rr(2.09,5.72,-3.37,3.37,.45),F,20.85,21.2,.05)
    for u,v in [(2.4,y) for y in(-2.6,-1.5,1.5,2.6)]+[(5.45,y) for y in(-2.7,-1.6,-.5,.5,1.6,2.7)]+[(x,s*3.1) for x in(3.4,4.4) for s in(1,-1)]: nut('nut',(u,v,20.5),(0,0,-1),.18,.16,False)
    pad('slide',rr(-.92,.92,10.4,19.75,.08),lambda u,v,d:(2.42-d,u,v),0,.36,.05)
    for y in(-.62,.62): ext('cast',[(2.40,10.6),(2.40,19.6),(o0(19.6)+.05,19.6),(o0(10.6)+.05,10.6)],lambda u,v,d,y=y:(u,y+d,v),-.07,.07)
    for z in(10.6,12.4,14.2,16.0,17.8,19.5): bx('cast',2.4,o0(z)+.05,-.86,.86,z-.06,z+.06)
def bedplate():
    """cross girders with a raised seat under every column foot and a main bearing in the middle; the space between is open to the cranks"""
    for yc in CY.values():
        for s in(1,-1):
            y0,y1=sorted((yc+s*2.98,yc+s*5.55)); F=lambda u,v,d:(CX+u,d,v)
            P=[(-9.9,-4.75),(-9.0,-.1),(-8.75,.55),(-8.8,1.7),(-9.05,1.8),(-9.05,2.12),(-3.8,2.12),(-3.8,1.2),(-2.5,1.15),(-2.5,-.5),(2.5,-.5),(2.5,1.15),(3.8,1.2),(3.8,2.12),(9.05,2.12),(9.05,1.8),(8.8,1.7),(8.75,.55),(9.0,-.1),(9.9,-4.75)]; pad('cast',P,F,y0,y1,.07)
            # bearing: lower half, white metal, keep, studs
            ym=(y0+y1)/2; turn('cast',[(1.16,-1.12),(1.95,-1.12),(1.95,1.12),(1.16,1.12)],Q(0,ym,ZS),(0,1,0),20,ref=(1,0,0)); turn('bronze',[(1.13,-1.17),(1.42,-1.17),(1.42,1.17),(1.13,1.17)],Q(0,ym,ZS),(0,1,0),24)
            pad('cast',[(-2.45,1.2),(2.45,1.2),(2.45,1.75),(1.75,2.95),(1.5,3.1),(-1.5,3.1),(-1.75,2.95),(-2.45,1.75)],F,ym-.95,ym+.95,.08); [nut('nut',Q(x,ym+q,3.1 if abs(x)<1.6 else 1.75),(0,0,1),.22,.24) for x in(-1.25,1.25) for q in(-.55,.55)]
            turn('brass',[(0,0),(.16,0),(.16,.32),(.2,.34),(.2,.42),(0,.46)],Q(0,ym,3.1),seg=10)
    for s in(-1,1):   # fore and aft girders under the plates
        F=lambda u,v,d:(CX+s*u,d,v); ext('cast',[(9.9,-4.75),(9.0,-.12),(4.7,-.12),(4.7,-4.75)],F,-271.2,-208.7); bx('cast',CX+s*4.6,CX+s*10.4,-271.4,-208.5,-4.9,-4.7)
    bx('pit',CX-4.75,CX+4.75,-271.,-209.,-4.88,-4.7)
def web(m,yc,th,s):
    e=(math.sin(th),math.cos(th)); P=[(RC+1.85*math.cos(a),1.85*math.sin(a)) for a in np.radians(np.linspace(-100,100,11))]+[(1.5,1.62)]+[(2.0*math.cos(a),2.0*math.sin(a)) for a in np.radians(np.linspace(82,278,11))]+[(1.5,-1.62)]
    pad(m,P,lambda u,v,d:Q(e[0]*u+e[1]*v,yc+s*d,ZS+e[1]*u-e[0]*v),1.02,2.70,.09)
def shaft(A,t):
    """crankshaft of one engine with the webs, eccentrics, couplings and turning wheel: everything that turns with it. t: name start of its materials"""
    S=t+'_steel'; W=t+'_web'; ys=[-276.4]; 
    for k in('al','ip','hp','fl'):
        yc=CY[k]; th=math.radians(A-LAG[k]); e=(math.sin(th),math.cos(th)); pipe(S,[Q(0,ys[-1],ZS),Q(0,yc-2.68,ZS)],1.125,28,sc=(2,2)); ys.append(yc+2.68); web(W,yc,th,1); web(W,yc,th,-1); pipe(S,[Q(RC*e[0],yc-1.05,ZS+RC*e[1]),Q(RC*e[0],yc+1.05,ZS+RC*e[1])],1.125,28,cap=False)
        for q,x in((1,.62),(-1,-.62)):   # ahead and astern eccentrics, 125 degrees either side of the crank
            f=th+q*math.radians(125); turn(W,[(1.0,-.3),(1.98,-.3),(1.98,.3),(1.0,.3)],Q(EC*math.sin(f),VY[k]+x,ZS+EC*math.cos(f)),(0,1,0),30)
    pipe(S,[Q(0,ys[-1],ZS),Q(0,-208.3,ZS)],1.125,28)
    for y in(-257.05,-240.35,-223.35): 
        turn(S,[(1.12,-.62),(1.75,-.62),(1.79,-.58),(1.79,-.03),(1.76,0),(1.79,.03),(1.79,.58),(1.75,.62),(1.12,.62)],Q(0,y,ZS),(0,1,0),32); [ringof(W,Q(0,y+s*.62,ZS),(0,s,0),1.46,9,.15,.14,stud=False) for s in(1,-1)]
    # turning wheel: 88 teeth, six arms
    y=-272.45; C=Q(0,y,ZS); K=t+'_wheel'; turn(K,[(4.2,-.40),(4.86,-.46),(4.86,.46),(4.2,.40)],C,(0,1,0),44); turn(K,[(4.2,.40),(4.2,-.40)][::1],C,(0,1,0),44); turn(K,[(1.12,-.75),(1.9,-.75),(2.1,-.5),(2.1,.5),(1.9,.75),(1.12,.75)],C,(0,1,0),28)
    for j in range(88):
        a=2*PI*j/88; w=PI/88*1.02; F=lambda u,v,d,a=a:Q(math.sin(a+u)*v,y+d,ZS+math.cos(a+u)*v); ext(K,[(-w*.55,4.84),(w*.55,4.84),(w*.30,5.2),(-w*.30,5.2)],F,-.46,.46)
    for j in range(6): a=2*PI*j/6+.2; F=lambda u,v,d,a=a:Q(math.sin(a)*v+math.cos(a)*u,y+d,ZS+math.cos(a)*v-math.sin(a)*u); ext(K,[(-.62,1.95),(.62,1.95),(.42,3.0),(.52,4.3),(-.52,4.3),(-.42,3.0)],F,-.2,.2,sc=(4,4)); ext(K,[(-.11,1.95),(.11,1.95),(.11,4.3),(-.11,4.3)],F,-.38,.38); nut(W,Q(math.sin(a+.52)*1.6,y-.75,ZS+math.cos(a+.52)*1.6),(0,-1,0),.26,.3)
def crankside(k,A,t):
    """the pieces that go up and down over one crank"""
    yc=CY[k]; th=math.radians(A-LAG[k]); p=V(RC*math.sin(th),ZS+RC*math.cos(th)); zc=p[1]+math.sqrt(LR**2-p[0]**2); d=(V(0,zc)-p)/LR; n=V(d[1],-d[0]); F=lambda u,v,w:Q(p[0]+n[0]*u+d[0]*v,yc+w,p[1]+n[1]*u+d[1]*v)
    S,B='r%s%s_steel'%(t,k),'r%s%s_bronze'%(t,k)   # connecting rod
    pad(B,rr(-1.7,1.7,-1.5,1.5,.3),F,-.93,.93,.05); pad(S,[(-1.74,-1.5),(1.74,-1.5),(1.74,-1.8),(1.05,-2.12),(-1.05,-2.12),(-1.74,-1.8)],F,-.9,.9,.05); pad(S,[(-1.74,1.5),(1.74,1.5),(1.74,1.82),(1.0,2.1),(.68,2.6),(-.68,2.6),(-1.0,2.1),(-1.74,1.82)],F,-.8,.8,.05); D=(d[0],0,d[1]); D=V(*D)
    for u in(-1.42,1.42):
        for w in(-.46,.46): pipe(S,[F(u,-2.3,w),F(u,2.1,w)],.15,8); nut(S,F(u,-1.95 if abs(u)>1.2 else -2.1,w),-D,.25,.3); nut(S,F(u,1.8,w),D,.24,.24)
    turn(S,[(.66,2.4),(.62,3.2),(.52,LR-3.1),(.54,LR-2.6)],F(0,0,0),D,18,sc=(2,2)); G=lambda u,v,w:F(w,v,u); L=LR
    pad(S,[(-1.42,L-.7),(-1.42,L-1.9),(-.62,L-3.0),(.62,L-3.0),(1.42,L-1.9),(1.42,L-.7),(.74,L-.7),(.74,L-1.45),(.5,L-1.85),(0,L-2.0),(-.5,L-1.85),(-.74,L-1.45),(-.74,L-.7)],G,-.5,.5,.05)
    for s in(1,-1):
        pad(B,rr(-.78,.78,L-.7,L+.62,.12),F,s*.74,s*1.42,.04); pad(S,rr(-.8,.8,L+.62,L+.92,.06),F,s*.76,s*1.40,.04)
        for u in(-.62,.62): nut(S,F(u,L+.92,s*1.08),D,.17,.2); pipe(S,[F(u,L-.75,s*1.08),F(u,L-1.0,s*1.08)],.1,6)
    # crosshead, slippers and piston rod
    H,I='h%s%s_steel'%(t,k),'h%s%s_bronze'%(t,k); E=lambda u,v,w:Q(u,yc+w,zc+v); pipe(H,[E(0,0,-1.52),E(0,0,1.52)],.52,20); [turn(H,[(0,0),(.36,0),(.36,.05),(0,.05)],E(0,0,s*1.52),(0,s,0),14) for s in(1,-1)]
    pad(H,rr(-1.02,1.02,-.82,.95,.14),E,-.7,.7,.05); pad(H,rr(-.62,.62,.95,1.45,.05),E,-.5,.5,.04); nut(H,E(0,1.45,0),(0,0,1),.62,.42,False)
    for s in(1,-1): bx(H,*sorted((CX+s*1.0,CX+s*1.6)),yc-.5,yc+.5,zc-.6,zc+.6); pad(H,rr(-.86,.86,-1.45,1.45,.1),lambda u,v,w:Q(s*(1.56+w),yc+u,zc+v),0,.40,.04); bx(I,*sorted((CX+s*1.96,CX+s*2.05)),yc-.82,yc+.82,zc-1.38,zc+1.38); [nut(H,E(s*1.56,v,u),(-s,0,0),.1) for v in(-1.1,1.1) for u in(-.62,.62)]
    turn(H,[(.47,1.4),(.47,10.6)],E(0,0,0),(0,0,1),22,sc=(2,2))
def valvegear(k,A,t,dl=1.75):
    """Stephenson link motion of one cylinder: two eccentric rods, a double bar link hung from the weigh shaft, the die block and the valve spindles"""
    y=VY[k]; th=math.radians(A-LAG[k]); X='e%s%s_steel'%(t,k); L='l%s%s_steel'%(t,k); S='v%s%s_steel'%(t,k); q=[]
    for s,x in((1,.62),(-1,-.62)):
        f=th+s*math.radians(125); c=V(EC*math.sin(f),ZS+EC*math.cos(f)); o=dl+s*1.9; z=c[1]+math.sqrt(LE**2-(o-c[0])**2); q.append(V(o,z)); d=(V(o,z)-c)/LE; n=V(d[1],-d[0]); F=lambda u,v,w:Q(c[0]+n[0]*u+d[0]*v,y+x+w,c[1]+n[1]*u+d[1]*v); D=V(d[0],0,d[1])
        turn(X,[(1.99,-.27),(2.3,-.27),(2.34,-.2),(2.34,.2),(2.3,.27),(1.99,.27)],F(0,0,0),(0,1,0),32); [pad(X,rr(a-.24,a+.24,-.42,.42,.06),F,-.24,.24,.03) for a in(-2.45,2.45)]; [nut(X,F(a,b,0),D*np.sign(b),.13,.16) for a in(-2.45,2.45) for b in(-.42,.42)]
        pad(X,[(-.8,2.2),(.8,2.2),(.72,2.6),(.24,3.1),(-.24,3.1),(-.72,2.6)],F,-.2,.2,.04); turn(X,[(.20,3.0),(.23,LE*.5),(.17,LE-1.0)],F(0,0,0),D,12)
        for w in(-.22,.22): ext(X,[(-.17,LE-1.15),(.17,LE-1.15),(.24,LE-.2),(.17,LE+.2),(-.17,LE+.2),(-.24,LE-.2)],F,w-.075,w+.075)
        pipe(L,[F(0,LE,-.42),F(0,LE,.42)],.12,10); [nut(X,F(0,LE,w*.42),(0,w,0),.17,.1) for w in(1,-1)]
    a,b=q; u=(a-b)/np.linalg.norm(a-b); m=(a+b)/2; v=V(-u[1],u[0]); v=v if v[1]>0 else -v; ar=lambda x,h:m+u*x+v*(h+.15*(1-(x/1.9)**2)); xs=np.linspace(-2.2,2.2,11); 
    for w in(-.36,.22): ext(L,[tuple(ar(x,-.21)) for x in xs]+[tuple(ar(x,.21)) for x in xs[::-1]],lambda o,z,d:Q(o,y+d,z),w,w+.14)
    for x in(-2.15,2.15): c=ar(x,0); bx(L,CX+c[0]-.1,CX+c[0]+.1,y-.36,y+.36,c[1]-.2,c[1]+.2)
    # weigh shaft arm and drag links
    psi=math.asin(dl/3.5); pn=V(-6.8+3.5*math.sin(psi),18.1-3.5*math.cos(psi)); c=ar(0,0); G=lambda o,z,d:Q(o,y+d,z)
    n=unit(V(pn[1]-18.1,-(pn[0]+6.8))); P=lambda f,r:(V(-6.8,18.1)*(1-f)+pn*f)+n*r; ext('steel',[tuple(P(.12,.42)),tuple(P(.12,-.42)),tuple(P(.93,-.3)),tuple(P(1.07,-.2)),tuple(P(1.07,.2)),tuple(P(.93,.3))],G,-.2,.2); turn('steel',[(.46,-.5),(.78,-.5),(.82,-.44),(.82,.44),(.78,.5),(.46,.5)],Q(-6.8,y,18.1),(0,1,0),22); pipe('steel',[Q(pn[0],y-1.5,pn[1]),Q(pn[0],y+1.5,pn[1])],.16,10); [turn('steel',[(0,-.08),(.24,-.08),(.24,.08),(0,.08)],Q(pn[0],y+w*1.5,pn[1]),(0,1,0),12) for w in(1,-1)]
    for w in(-1.05,1.05): pipe(L,[Q(pn[0],y+w,pn[1]),Q(c[0],y+w,c[1])],.115,8); [turn(L,[(0,-.13),(.26,-.13),(.26,.13),(0,.13)],Q(e[0],y+w,e[1]),(0,1,0),12) for e in(pn,c)]
    pipe(L,[Q(c[0],y-1.2,c[1]),Q(c[0],y+1.2,c[1])],.13,8)
    # die block, spindle, yoke for two valves
    i=np.interp(0,[ar(x,0)[0] for x in xs],[ar(x,0)[1] for x in xs]); bx('v%s%s_bronze'%(t,k),CX-.32,CX+.32,y-.21,y+.21,i-.24,i+.24); pad(S,rr(-.42,.42,i-.38,i+.7,.1),lambda o,z,d:Q(o,y+d,z),.42,.58,.03); pad(S,rr(-.42,.42,i-.38,i+.7,.1),lambda o,z,d:Q(o,y+d,z),-.58,-.42,.03); bx(S,CX-.3,CX+.3,y-.56,y+.56,i+.62,i+.95)
    two=k!='hp'; top=21.5
    if two: pipe(S,[Q(0,y,i+.9),Q(0,y,i+2.3)],.2,12); pad(S,[(-2.75,i+2.2),(-.45,i+2.0),(.45,i+2.0),(2.75,i+2.2),(2.75,i+2.6),(.45,i+2.85),(-.45,i+2.85),(-2.75,i+2.6)],lambda o,z,d:Q(o,y+d,z),-.2,.2,.04); [(pipe(S,[Q(o,y,i+2.5),Q(o,y,top+2)],.17,12),nut(S,Q(o,y,i+2.62),(0,0,1),.27,.26,False),nut(S,Q(o,y,i+2.18),(0,0,-1),.25,.2,False)) for o in(-2.4,2.4)]
    else: pipe(S,[Q(0,y,i+.9),Q(0,y,top+2)],.2,14)
def outline(k):
    """plan of a cylinder with its valve chest, off Plate VIII: (outboard, along the ship from the cylinder centre towards the chest)"""
    arc=lambda c,r,a0,a1,n:[(c[0]+r*math.cos(math.radians(a)),c[1]+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
    if k=='LP': return arc((0,0),4.8,180,360,25)+[(4.95,2.2),(5.2,5.9)]+[(5.2*math.cos(math.radians(a)),6.4+3.35*math.sin(math.radians(a))) for a in np.linspace(8,172,19)]+[(-5.2,5.9),(-4.95,2.2)]
    if k=='IP': return arc((0,0),4.4,195,345,21)+[(4.62,1.4),(4.72,2.4),(4.75,3.7),(4.72,8.6)]+arc((2.25,7.05),2.25,38,95,5)+[(1.1,8.85),(0,8.6),(-1.1,8.85)]+arc((-2.25,7.05),2.25,85,205,9)+[(-5.0,4.6),(-4.9,2.6),(-4.62,1.2)]
    # HP: chest aft, bump towards the outboard side where the exhaust leaves for the IP cylinder
    return arc((0,0),3.12,200,325,17)+[(2.9,1.55),(3.05,3.3),(3.7,4.3),(4.75,5.2),(4.95,6.1),(4.5,7.0),(2.35,9.15)]+arc((0,7.24),2.35,55,150,8)+[(-3.05,7.4),(-3.12,5.0),(-3.12,2.0)]
def cover(p,r,kind):
    """cylinder cover: flange with its ring of nuts, dished top, lifting boss"""
    P={'LP':[(4.75,0),(4.78,.04),(4.78,.30),(4.74,.34),(4.36,.34),(4.36,.52),(3.9,.56),(3.0,.80),(1.1,1.12),(1.0,1.16),(.95,1.36),(.62,1.56),(0,1.60)],'IP':[(4.4,0),(4.43,.04),(4.43,.36),(4.39,.4),(3.98,.4),(3.98,.62),(3.5,.68),(1.2,1.25),(1.1,1.3),(1.0,2.2),(.7,2.5),(0,2.55)],'HP':[(3.1,0),(3.13,.04),(3.13,.42),(3.09,.46),(2.7,.46),(2.7,.7),(2.3,.76),(1.0,1.2),(.95,1.25),(.85,2.1),(.55,2.35),(0,2.4)],'PV':[(1.95,0),(1.98,.03),(1.98,.3),(1.95,.33),(1.55,.33),(1.55,.46),(.4,.62),(.36,.9),(.2,1.0),(0,1.02)],'BC':[(1.15,0),(1.17,.03),(1.17,.25),(1.0,.27),(.98,1.5),(1.12,1.52),(1.14,1.55),(1.14,1.78),(1.12,1.8),(.9,1.82),(.5,2.1),(.3,2.4),(.16,2.6),(0,2.62)]}[kind]
    s=r/P[0][0]; turn('cover',[(a*s,b) for a,b in P],p,(0,0,1),int(18+r*4)); n={'LP':36,'IP':32,'HP':26,'PV':16,'BC':10}[kind]; R_={'LP':4.56,'IP':4.2,'HP':2.92,'PV':1.76,'BC':1.02}[kind]*s
    ringof('nut',V(*p)+V(0,0,{'LP':.34,'IP':.4,'HP':.46,'PV':.33,'BC':1.8}[kind]),(0,0,1),R_,n,.15 if r>2.5 else .12,.15,stud=r>2.5)
    if r>2.5: torus('steel',V(*p)+V(0,0,P[-1][1]+.28),(1,0,0),.27,.075,14,6); [ringof('brass',V(*p)+V(0,0,P[6][1]*1.0+.10),(0,0,1),r*.62,4,.13,.16,a0=20)]
def cylinder(k):
    """cylinder, valve chest, sheet steel casing over the lagging, covers and feet. k: which one"""
    yc=CY[k]; kind='LP' if k in('al','fl') else 'IP' if k=='ip' else 'HP'; s=1 if k in('al','ip') else -1; P=outline(kind); F=lambda u,v,d:Q(u,yc+s*v,d); Z0,Z1=21.45,31.1
    ext('cast',P,F,Z0,Z0+.35,(1,0)); O=offset(P,-.07) if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))>0 else offset(P,.07); nq=3
    ext('lagst',O,F,Z0+.3,Z1-.32,(0,0),sc=(4.,4.),nx=6)
    for a,b,q in((Z0+.22,Z0+.52,.13),(26.1,26.42,.10),(Z1-.42,Z1-.30,.12)): ext('band',offset(P,-q),F,a,b)
    pad('cast',offset(P,-.16),F,Z1-.30,Z1+.02,.04); cover(F(0,0,Z1),dict(LP=4.75,IP=4.4,HP=3.1)[kind],kind)
    if kind=='LP':
        W=[(4.9,5.55),(4.9,6.9),(4.5,7.8),(3.7,8.35),(-3.7,8.35),(-4.5,7.8),(-4.9,6.9),(-4.9,5.55)]; pad('cover',W,F,Z1+.02,Z1+.28,.05); [cover(F(o,6.95,Z1+.26),1.15,'BC') for o in(-2.4,2.4)]
        for (a,b),(c,d) in zip(W,W[1:]+W[:1]):
            L=math.hypot(c-a,d-b); n=max(1,int(L/.62)); nx,ny=-(d-b)/L,(c-a)/L; g=1 if (nx*(0-a)+ny*(6.9-b))>0 else -1; [nut('nut',F(a+(c-a)*(j+.5)/n+nx*g*.2,b+(d-b)*(j+.5)/n+ny*g*.2,Z1+.28),(0,0,1),.12,.12,False) for j in range(n)]
        for o in(-2.4,2.4): turn('cast',[(.18,-.95),(.42,-.95),(.42,-.55),(.66,-.5),(.66,0)],F(o,6.9,Z0),(0,0,1),16); ringof('nut',F(o,6.9,Z0-.5),(0,0,-1),.53,4,.09,.1)
    elif kind=='IP': [cover(F(o,7.0,Z1),1.95,'PV') for o in(-2.25,2.25)]; [turn('cast',[(.18,-.95),(.42,-.95),(.42,-.55),(.66,-.5),(.66,0)],F(o,7.0,Z0),(0,0,1),16) for o in(-2.4,2.4)]
    else: cover(F(0,7.24,Z1),2.15,'PV'); turn('cast',[(.2,-1.0),(.45,-1.0),(.45,-.6),(.72,-.55),(.72,0)],F(0,7.25,Z0),(0,0,1),18)
    # bottom of the cylinder: gland and studs
    turn('cast',[(.48,-1.15),(.95,-1.15),(1.0,-1.1),(1.0,-.8),(.8,-.78),(.8,-.1),(2.6,-.02),(2.6,0)],F(0,0,Z0),(0,0,1),24); turn('brass',[(.47,-1.32),(.72,-1.32),(.74,-1.15),(.47,-1.15)],F(0,0,Z0),(0,0,1),20); ringof('nut',F(0,0,Z0-1.15),(0,0,-1),.86,6,.12,.14)
    # feet on to the column heads
    r0=dict(LP=4.72,IP=4.3,HP=3.6)[kind]
    for so in(1,-1):
        G=lambda v,z,d:Q(so*d,yc+v,z); H=lambda o,z,d:Q(so*o,yc+d,z); pad('cast',rr(-3.3,3.3,21.2,21.56,.1),G,2.12,5.68,.04); [nut('nut',Q(so*5.3,yc+w,21.56),(0,0,1),.18,.18) for w in(-2.95,-2.05,-1.3,-.6,.6,1.3,2.05,2.95)]
        for w in(-2.55,-.0,2.55): pad('cast',[(3.0,21.5),(5.62,21.5),(5.62,21.9),(5.45,22.9),(r0+.35,23.7),(r0+.05,23.9),(r0-1.0,23.9)] if kind!='HP' else [(2.6,21.5),(5.62,21.5),(5.5,21.95),(4.3,23.3),(3.3,24.0),(2.6,24.0)],H,w-.16,w+.16,.03)
def engine_static():
    """everything of the starboard main engine that stays still"""
    for k in CY:
        for d in(0,180): stamp('x_col',at=(CX,CY[k],0),deg=d,to='x_e')
        cylinder(k)
    # tie beams between the column heads, with their bolted joints
    Y=sorted(CY.values())
    for a,b,j in((Y[0]+3.2,Y[1]-3.2,-260.85),(Y[1]+3.2,Y[2]-3.2,-245.3),(Y[2]+3.2,Y[3]-3.2,-226.85)):
        for s in(1,-1):
            F=lambda u,v,d:Q(s*(4.8+u),d,v); pad('cast',rr(-1.02,1.02,18.72,20.55,.28),F,a,b,.03); ext('cast',rr(-1.22,1.22,18.55,20.72,.3),F,j-.17,j+.17); 
            for u,v in((-1.12,19.1),(-1.12,20.2),(1.12,19.1),(1.12,20.2),(-.5,18.62),(.5,18.62)): nut('nut',F(u*.98,v,j+.17),(0,1,0),.12,.12); nut('nut',F(u*.98,v,j-.17),(0,-1,0),.12,.12)
    # bearers for the spindle guides
    for k,y in VY.items():
        bx('cast',CX-4.2,CX+4.2,y-.3,y+.3,18.95,19.5); [turn('bronze',[(.18,-.55),(.4,-.55),(.4,.55),(.18,.55)],Q(o,y,19.25),(0,0,1),14) for o in((-2.4,2.4) if k!='hp' else (0,))]
    # weigh shaft on the inboard side
    pipe('steel',[Q(-6.8,-260.2,18.1),Q(-6.8,-219.9,18.1)],.46,20); disc('steel',Q(-6.8,-240.25,18.1),(0,1,0),.95,.36,24); ringof('nut',Q(-6.8,-239.9,18.1),(0,1,0),.7,8,.1)
    for y in(-256.6,-244.9,-235.6,-230.4,-223.2):
        pad('cast',rr(-.72,.72,17.1,19.15,.3),lambda u,v,d:Q(-6.8+u,d,v),y-.5,y+.5,.05); turn('bronze',[(.46,-.58),(.66,-.58),(.66,.58),(.46,.58)],Q(-6.8,y,18.1),(0,1,0),18); pad('cast',[(-7.5,19.1),(-6.1,19.1),(-4.6,20.4),(-4.6,20.9),(-5.6,20.9)],lambda o,z,d:Q(o,d,z),y-.42,y+.42,.04); [nut('nut',Q(-6.8+u,y+w,17.1),(0,0,-1),.11,.13) for u in(-.52,.52) for w in(-.28,.28)]
    reverser(); turner(); steampipes(); oiling()
def reverser():
    """Brown's steam and hydraulic reversing engine, outlined with broken lines in Fig. 53 and drawn in front view on Plate VII"""
    o,y=-10.0,-232.3; F=lambda u,v,d:Q(o+u,y+d,v)
    for s in(1,-1): pad('cast',[(-1.45,0),(1.45,0),(1.45,4.35),(-1.45,4.35)],lambda u,v,d:Q(o+u,y+s*d,v),1.12,1.48,.06)
    for s in(1,-1): pad('cast',rr(-1.48,1.48,.0,4.35,.1),lambda u,v,d:Q(o+s*d,y+u,v),1.12,1.45,.05); ext('dark',rr(-.8,.8,.7,3.5,.3),lambda u,v,d:Q(o+s*d,y+u,v),1.449,1.456)
    for s in(1,-1): ext('dark',rr(-.75,.75,.7,3.5,.3),lambda u,v,d:Q(o+u,y+s*d,v),1.479,1.486)
    pad('cast',rr(-1.62,1.62,-1.62,1.62,.2),lambda u,v,d:Q(o+u,y+v,d),4.3,4.6,.05); 
    turn('cast',[(1.3,0),(1.3,.25),(1.12,.27),(1.12,.35),(1.12,5.2),(1.28,5.25),(1.28,5.5),(1.12,5.55),(1.05,6.2),(.72,6.75),(.72,7.0)],Q(o,y,4.6),(0,0,1),26); ringof('nut',Q(o,y,4.85),(0,0,1),1.22,10,.09); ringof('nut',Q(o,y,10.1),(0,0,1),1.2,10,.09)
    turn('lagst',[(.8,0),(.86,.02),(.86,3.5),(.8,3.52)],Q(o,y,11.6),(0,0,1),24); turn('cast',[(.8,0),(1.05,0),(1.05,.35),(.5,.4),(.5,.7),(.35,.85),(.16,.86)],Q(o,y,15.1),(0,0,1),24); ringof('nut',Q(o,y,15.45),(0,0,1),.88,8,.09); pipe('steel',[Q(o,y,15.8),Q(o,y,18.2)],.17,12)
    for w in(-1.05,1.05): pipe('steel',[Q(o,y+w,18.2),Q(o,y+w,7.3)],.13,10); turn('steel',[(0,-.16),(.3,-.16),(.3,.16),(0,.16)],Q(o,y+w,18.2),(0,1,0),14); pad('steel',rr(-.3,.3,-.32,.32,.08),lambda u,v,d:Q(o+u,y+w+d,7.3+v),-.2,.2,.03); pipe('steel',[Q(o,y+w,7.3),Q(o,y+w*.98,7.3)],.1,6)
    pipe('steel',[Q(o,y-1.25,18.2),Q(o,y+1.25,18.2)],.18,12); bx('steel',CX+o-.34,CX+o+.34,y-.42,y+.42,17.85,18.55)
    for w in(-.62,.62): ext('steel',[(-6.8+.1,17.65),(-6.8+.1,18.55),(o+.1,18.42),(o-.22,18.35),(o-.22,18.05),(o+.1,17.98)],lambda a,z,d:Q(a,y+d,z),w-.13,w+.13); turn('steel',[(.46,-.22),(.8,-.22),(.8,.22),(.46,.22)],Q(-6.8,y+w,18.1),(0,1,0),20)
    # steam chest, control lever with its quadrant and handle, small copper pipes
    pad('cast',rr(-.5,.5,5.4,8.4,.1),lambda u,v,d:Q(o+u,y+d,v),1.0,1.75,.05); turn('brass',[(0,0),(.42,0),(.42,.12),(.2,.14),(.2,.4),(0,.4)],Q(o,y+1.35,8.4),(0,0,1),14)
    pipe('steel',[Q(o-.1,y+1.95,7.6),Q(o-.1,y+2.0,3.5)],[.085,.07],8); turn('steel',[(0,-.2),(.24,-.2),(.24,.2),(0,.2)],Q(o-.1,y+1.9,7.6),(0,1,0),14); turn('wood',[(0,0),(.075,.02),(.1,.15),(.1,.45),(.07,.56),(0,.58)],Q(o-.1,y+2.0,2.95),(0,0,1),10); torus('brass',Q(o-.1,y+2.0,3.55),(0,0,1),.08,.03,10,5)
    F=lambda a,r,d:Q(o-.1+r*math.sin(a),y+1.72+d,7.6-r*math.cos(a)); ext('brass',[(x,2.5) for x in np.linspace(-.5,.5,9)]+[(x,2.8) for x in np.linspace(.5,-.5,9)],F,0,.07); pad('cast',[(-.62,8.1),(.42,8.1),(.30,7.2),(.95,5.2),(.95,4.95),(-1.15,4.95),(-1.15,5.2),(-.50,7.2)],lambda u,v,d:Q(o+u,y+d,v),1.48,1.66,.03)
    for q,z,w in((.6,5.9,.35),(.75,6.6,.5),(.9,7.8,.65)): pipe('copper',[Q(o+.45,y+1.4,z),Q(o+1.2,y+1.4+w*.2,z),Q(o+1.3,y+1.2+w*.2,z-1),Q(o+1.3,y+1.2+w*.2,.05)],.055,7,bend=.3,nb=4)
def turner():
    """steam turning engine: two small cylinders on the aft face of the after column, a worm, a worm wheel and a second worm on the big toothed wheel (Fig. 54, Plate VII)"""
    y=-272.45; ox=6.0; yk=-270.75
    pipe('steel',[Q(ox,y,-.6),Q(ox,y,5.9)],.24,14); turn('steel',[(0,-1.25),(.42,-1.25)]+[(.42 if j%2 else .78,-1.2+j*.16) for j in range(16)]+[(.42,1.25),(0,1.25)],Q(ox,y,1.15),(0,0,1),20)
    turn('steel',[(.3,-.3),(1.42,-.3),(1.42,.3),(.3,.3)],Q(ox,y,5.1),(0,0,1),36); [ext('steel',[(-.045,1.4),(.045,1.4),(.028,1.62),(-.028,1.62)],lambda u,v,d,a=a:Q(ox+math.sin(a+u)*v,y+math.cos(a+u)*v,5.1+d+u*0),-.28,.28) for a in np.linspace(0,2*PI,45)[:-1]]
    for z in(-.75,2.7,4.5): pad('cast',rr(-.55,.55,-.55,.55,.12),lambda u,v,d:Q(ox+u,y+v,d),z,z+.4,.04)
    pad('cast',[(4.2,0),(7.6,0),(7.4,3.0),(4.4,3.0)],lambda o,z,d:Q(o,d,z),y+.75,y+1.1,.05); [bx('cast',CX+ox-.5,CX+ox+.5,y+.4,y+.8,z,z+.4) for z in(-.75,2.7)]
    # the little engine: sole plate leaning on the column, crankshaft across the ship, two cylinders
    pipe('steel',[Q(4.0,yk,5.1),Q(8.2,yk,5.1)],.15,12); turn('steel',[(0,-.8),(.26,-.8)]+[(.26 if j%2 else .42,-.75+j*.125) for j in range(13)]+[(.26,.8),(0,.8)],Q(ox,yk+.0,5.1),(1,0,0),16)
    for o in(4.55,7.65):
        for w in(-.62,.62): ext('cast',[(-1.05,4.75),(-.35,4.75),(-.28,5.5),(.02,7.7),(.35,7.7),(.35,8.0),(-.75,8.0),(-.62,7.5),(-.8,5.4),(-1.05,5.4)],lambda v,z,d:Q(o+w+d,yk+.75+v*1.0,z),-.09,.09)
        turn('cast',[(.62,0),(.62,.16),(.5,.18),(.5,.2)],Q(o,yk+.4,7.95),(0,0,1),20); turn('lagst',[(.5,.18),(.52,.2),(.52,1.35),(.5,1.37)],Q(o,yk+.4,7.95),(0,0,1),20); turn('cast',[(.5,1.35),(.64,1.35),(.64,1.52),(.3,1.62),(0,1.64)],Q(o,yk+.4,7.95),(0,0,1),20); ringof('nut',Q(o,yk+.4,9.47),(0,0,1),.56,7,.06,.06)
        q=.42; pipe('steel',[Q(o,yk+.4,8.0),Q(o,yk+.36,7.0)],.075,8); pipe('steel',[Q(o,yk+.36,7.0),Q(o,yk+(q if o<6 else -q),5.1+(.2 if o<6 else -.2))],[.09,.12],8); bx('steel',CX+o-.2,CX+o+.2,yk+.16,yk+.56,6.8,7.2); disc('steel',Q(o+.28,yk,5.1),(1,0,0),.62,.16,18); disc('steel',Q(o-.44,yk,5.1),(1,0,0),.62,.16,18)
        pad('cast',rr(-.35,.35,8.1,9.3,.08),lambda u,v,d:Q(o+u,yk+.4+d,v),.45,.95,.04)
    pad('cast',[(3.4,4.35),(8.8,4.35),(8.8,4.75),(3.4,4.75)],lambda o,z,d:Q(o,d,z),yk-.45,yk+1.25,.05); pipe('copper',[Q(4.55,yk+1.3,8.9),Q(4.55,yk+1.6,8.9),Q(6.1,yk+1.6,10.4),Q(6.1,yk+1.6,12.0)],.09,8,bend=.35); pipe('copper',[Q(7.65,yk+1.3,8.9),Q(7.65,yk+1.6,8.9),Q(6.1,yk+1.6,10.4)],.09,8,bend=.35)
    for w,o in((1,4.3),(-1,7.9)): pad('cast',[(-.25,4.4),(.25,4.4),(.2,1.0),(-.2,1.0)],lambda v,z,d:Q(o+d,yk+.6+v,z),-.18,.18,.03)
def steampipes():
    ex=-9.25; z=26.4
    # exhaust to the turbine: branches from both low pressure cylinders, growing from about 4 to 5 ft across, bending down to the bulkhead
    pad('cast',rr(-220.25,-215.55,z-2.35,z+2.35,.5),lambda y,v,d:Q(-d,y,v),5.0,5.45,.05); ringof('nut',Q(-5.45,-217.9,z),(-1,0,0),2.17,18,.11,.12,a0=10)
    pipe('canv',[Q(-3.2,-217.9,z),Q(ex,-217.9,z),Q(ex,-258.1,z)],2.03,30,bend=2.8,nb=8,cap=False,sc=(2,4)); turn('canv',[(2.03,0),(2.03,.6),(2.62,3.0)],Q(ex,-259.3,z),(0,-1,0),32,sc=(2,4)); pipe('canv',[Q(ex,-262.2,z),Q(ex,-264.0,z),Q(ex,-275.4,z-3.7)],2.62,34,bend=6,nb=6,cap=False,sc=(2,4))
    pad('cast',rr(-264.65,-259.95,z-2.35,z+2.35,.5),lambda y,v,d:Q(-d,y,v),5.0,5.45,.05); ringof('nut',Q(-5.45,-262.3,z),(-1,0,0),2.17,18,.11,.12,a0=10); pipe('canv',[Q(-5.4,-262.3,z),Q(-8.2,-262.3,z)],2.03,30,cap=False,sc=(2,4))
    for y in(-223.0,-235.9,-247.2): flange('pflange',Q(ex,y,z),(0,1,0),2.03,2.38,.13,20,.09,32)
    bellows('pflange',Q(ex,-258.7,z),(0,1,0),2.03,3.5,.62,40); [flange('pflange',Q(ex,-258.7+s*.95,z),(0,1,0),2.03,2.38,.10,0,.09,32) for s in(1,-1)]
    d=V(0,-11.4,-3.7); d/=np.linalg.norm(d); P=lambda y:Q(ex,y,z-3.7*(-264.0-y)/11.4); flange('pflange',P(-265.4),d,2.62,2.98,.13,24,.09,34); bellows('pflange',P(-272.35),d,2.62,4.2,.8,44); [flange('pflange',P(-272.35)+d*s*1.05,d,2.62,2.98,.1,0,.09,34) for s in(1,-1)]
    # intermediate to low pressure: two pipes on the outboard side from one casting
    bk=lambda e:[(4.62,-246.5-e),(6.0,-246.45-e)]+[(5.95+(2.5+e)*math.sin(a),-243.62-(2.75+e)*math.cos(a)) for a in np.linspace(.35,PI-.35,9)]+[(6.0,-240.8+e),(4.62,-240.75+e)]; pad('cast',bk(0),lambda o,y,v:Q(o,y,v),22.4,30.1,.12); [pad('cast',bk(.24),lambda o,y,v:Q(o,y,v),a,a+.2,.04) for a in(22.3,26.2,30.0)]; pad('cast',rr(-246.75,-240.5,22.2,30.4,.4),lambda y,v,dd:Q(dd,y,v),4.62,4.95,.04)
    for h in(28.6,24.0):
        for a,b,c,q in((-245.9,-254.0,-257.2,1),(-241.3,-225.6,-222.3,-1)):
            pipe('canv',[Q(7.15,a,h),Q(7.15,c,h),Q(3.4,c,h)],1.2,22,bend=1.75,nb=7,cap=False,sc=(2,4)); m=(-254.4,-225.1)[q<0]; bellows('pflange',Q(7.15,m,h),(0,1,0),1.2,1.95,.42,30); [flange('pflange',Q(7.15,m+s*.62,h),(0,1,0),1.2,1.48,.08,0,.09,24) for s in(1,-1)]; flange('pflange',Q(7.15,(-247.3,-236.5)[q<0],h),(0,1,0),1.2,1.5,.10,14,.08,24); turn('cast',[(1.2,0),(1.62,0),(1.62,.3),(1.2,.3)],Q(5.0,c,h),(1,0,0),24); ringof('nut',Q(5.3,c,h),(1,0,0),1.42,12,.09)
    # high to intermediate
    n=V(.72,-.69); pad('cast',rr(-1.7,1.7,24.6,28.0,.4),lambda u,v,dd:Q(3.75+.69*u+.72*dd,-237.75+.72*u-.69*dd,v),0,.35,.05); pipe('canv',[Q(2.2,-236.3,26.3),Q(5.45,-239.4,26.3),Q(5.45,-243.0,26.3)],1.35,22,bend=2.2,cap=False,sc=(2,4)); bellows('pflange',Q(5.45,-240.0,26.3),(0,1,0),1.35,2.0,.34,28)
    # main steam: stop valve on the bulkhead, separator under it, expansion joint, tapering pipe, throttle valve on the high pressure chest
    s0=Q(-8.2,-208.2,23.0); th=Q(-5.75,-236.4,23.0); a=s0+V(0,-1.5,0); b=th+V(-.35,3.2,0); u=unit(b-a); pipe('canv',[a,a+u*3.2,b,th+V(0,.9,0)],[1.08,1.08,.98,.98],22,cap=False,sc=(2,4)); flange('pflange',a+u*.2,u,1.05,1.42,.12,12,.1); bellows('pflange',a+u*1.5,u,1.08,1.7,.42,28); [flange('pflange',a+u*q,u,1.08,1.42,.10,12,.1) for q in(.75,2.35,11.6)]; flange('pflange',b+V(0,.3,0),u,.98,1.35,.12,12,.1)
    turn('cast',[(0,-2.0),(1.0,-1.95),(1.55,-1.5),(1.62,-1.1),(1.62,1.0),(1.9,1.02),(1.9,1.45),(1.5,1.5),(1.35,1.75),(.55,2.0),(.5,2.3),(.3,2.32),(0,2.32)],s0,(0,0,1),28); ringof('nut',s0+V(0,0,1.45),(0,0,1),1.74,14,.11); disc('cast',s0+V(0,1.4,0),(0,1,0),1.1,1.3,22); flange('pflange',s0+V(0,2.0,0),(0,1,0),1.1,1.5,.13,12,.1)
    for q in(-.75,.75): pipe('steel',[s0+V(q,0,1.5),s0+V(q,0,3.9)],.1,8)
    bx('steel',s0[0]-.95,s0[0]+.95,s0[1]-.2,s0[1]+.2,s0[2]+3.75,s0[2]+4.05); pipe('steel',[s0+V(0,0,2.2),s0+V(0,0,4.9)],.12,10); handwheel('steel',s0+V(0,0,4.75),(0,0,1),.95,6)
    turn('lagst',[(0,-9.7),(1.0,-9.65),(1.6,-9.1),(1.72,-8.6),(1.72,-1.9),(1.5,-1.75)],s0,(0,0,1),28); [turn('band',[(1.72,z0),(1.76,z0),(1.76,z0+.22),(1.72,z0+.22)],s0,(0,0,1),28) for z0 in(-8.4,-5.2,-2.3)]; pipe('copper',[s0+V(0,0,-9.6),s0+V(0,0,-11.0),s0+V(3.4,.25,-11.5),s0+V(3.4,.25,-23.0)],.14,8,bend=.5)
    turn('cast',[(0,-1.75),(1.0,-1.7),(1.38,-1.3),(1.42,-.9),(1.42,1.2),(1.7,1.22),(1.7,1.6),(1.3,1.65),(.5,1.95),(.45,2.3),(0,2.32)],th,(0,0,1),26); ringof('nut',th+V(0,0,1.6),(0,0,1),1.55,12,.1); pipe('steel',[th+V(0,0,2.2),th+V(0,0,4.1)],.11,10); disc('cast',th+V(1.2,0,0),(1,0,0),1.35,1.3,24); pad('cast',rr(-238.2,-234.6,21.5,24.5,.3),lambda y,v,dd:Q(-dd,y,v),3.0,3.5,.05); bx('steel',th[0]-1.0,th[0]+.2,th[1]-.1,th[1]+.1,th[2]+3.7,th[2]+3.95)
def oiling():
    """sight-feed lubricators, copper oil pipes, drains, indicator and relief gear"""
    for k,yc in CY.items():
        kind='LP' if k in('al','fl') else 'IP' if k=='ip' else 'HP'; r=dict(LP=4.8,IP=4.4,HP=3.12)[kind]; q=1 if k in('al','ip') else -1
        for s in(1,-1):
            xo=lambda z:s*(8.4-(z-2.5)*.1578+.06); zb=15.4; o=xo(zb)
            bx('brass',*sorted((CX+o,CX+o+s*.38)),yc-.72,yc+.72,zb,zb+.42); bx('cast',*sorted((CX+o-s*.05,CX+o+s*.42)),yc-.8,yc+.8,zb-.08,zb)
            for j in range(5): y=yc-.56+j*.28; turn('brass',[(.07,.42),(.07,.62),(.04,.68),(0,.69)],Q(o+s*.19,y,zb),(0,0,1),6)
            for j,(y1,z1) in enumerate(((-3.5,4.6),(-2.75,7.4),(-.25,10.9),(2.75,7.4),(3.5,4.6))):
                y=yc-.56+j*.28; x=xo(zb)+s*.05; pipe('copper',[Q(xo(zb)+s*.12,y,zb-.05),Q(xo(zb-1.2)+s*.03,y,zb-1.2),Q(xo(z1+1.4)+s*.03,yc+y1,z1+1.4),Q(xo(z1)+s*.03,yc+y1,z1)],.034,5,bend=.5,nb=2,cap=False)
            if s>0: pipe('copper',[Q(4.4,yc-q*3.6,21.3),Q(6.45,yc-q*3.6,21.3),Q(6.45,yc-q*3.6,18.0)],.09,7,bend=.4,nb=3,cap=False); turn('brass',[(0,-.2),(.16,-.2),(.2,0),(.16,.2),(0,.2)],Q(6.45,yc-q*3.6,19.7),(0,0,1),9); handwheel('steel',Q(6.95,yc-q*3.6,19.7),(1,0,0),.22,4); pipe('steel',[Q(6.5,yc-q*3.6,19.7),Q(6.95,yc-q*3.6,19.7)],.035,5)
        # indicator pipe up the side of the cylinder, as in Fig. 54, with its cocks; relief valves top and bottom
        a=math.radians(-90-q*0-38); 
        for s in(1,-1):
            c=(s*math.sin(math.radians(52))*(r+.17),-q*math.cos(math.radians(52))*(r+.17)); n=unit(V(c[0],c[1],0)); p=lambda z,e=0.:Q(c[0]+n[0]*e,yc+c[1]+n[1]*e,z); pipe('steel',[p(30.3,-.2),p(30.3,.16),p(22.5,.16),p(22.5,-.2)],.055,7,bend=.2,nb=3); [turn('brass',[(0,-.14),(.13,-.14),(.13,.14),(0,.14)],p(z,.16),n,7) for z in(30.0,26.4,22.8)]; pipe('steel',[p(26.4,.25),p(26.4,.62)],.03,5); turn('brass',[(0,0),(.07,0),(.07,.12),(0,.12)],p(26.4,.45),n,8)
            b=(s*math.sin(math.radians(28))*(r+.06),-q*math.cos(math.radians(28))*(r+.06)); n2=unit(V(b[0],b[1],0)); [turn('brass',[(.24,0),(.24,.1),(.15,.12),(.15,.5),(.2,.52),(.2,.62),(.05,.66),(0,.8)],Q(b[0],yc+b[1],z),n2,8) for z in(22.9,29.6)]
    pipe('copper',[Q(6.45,-269.4,18.0),Q(6.45,-209.5,18.0),Q(6.45,-209.5,.0)],.12,8,bend=.5,nb=3)
def engines(A=226.,B=100.):
    """both main engines: A and B are the crank angles of the starboard and port high pressure cranks, degrees past top, turning outboard over the top"""
    GRP[0]='x_col'; column(); GRP[0]='x_e'; bedplate(); engine_static(); GRP[0]='main'; stamp('x_e'); stamp('x_e',mirror=True); [ACC.pop(k) for k in list(ACC) if k[0] in('x_e','x_col')]
    for t,a,mir in(('s',A,False),('p',B,True)):
        GRP[0]='x_m'; shaft(a,'c'+t); [(crankside(k,a,t),valvegear(k,a,t)) for k in CY]; GRP[0]='main'; stamp('x_m',mirror=mir,drop=True)
def engine_mats():
    mat('cast',(.335,.350,.318),.42,.0,web=dict(k='paint',cut=2.4)); mat('lagst',(.46,.482,.495),.30,.8,nrm='en_lag_n.png',ns=.5,web=dict(k='metal',cut=2.4)); mat('band',(.40,.41,.41),.28,.9,web=dict(k='metal',cut=2.4)); mat('cover',(.305,.319,.291),.38,.0,web=dict(k='paint',cut=2.)); mat('slide',(.60,.60,.585),.20,1.,web=dict(k='metal',cut=2.4))
    mat('steel',(.60,.60,.585),.22,1.,web=dict(k='metal',cut=2.4)); mat('nut',(.42,.42,.41),.32,1.,web=dict(k='metal',sharp=30)); mat('bronze',(.50,.31,.10),.30,1.,web=dict(k='metal')); mat('brass',(.66,.46,.20),.24,1.,web=dict(k='metal')); mat('copper',(.60,.29,.15),.28,1.,web=dict(k='metal')); mat('dark',(.02,.02,.02),.8); mat('wood',(.16,.07,.03),.4,web=dict(k='varnish'))
    mat('canv',tex='en_canvas.jpg',nrm='en_canvas_n.png',rough=.78,ns=.6,bakecol=(.60,.585,.54),web=dict(k='canvas',cut=2.6)); mat('pit',(.075,.072,.066),.30,.2,web=dict(k='paint',cut=3.)); mat('pflange',(.30,.31,.285),.40,web=dict(k='paint',cut=2.4))
    mat('pump',(.215,.235,.215),.40,web=dict(k='paint',cut=2.4)); mat('hallg',(.030,.062,.045),.30,web=dict(k='enamel',cut=2.4)); mat('dkpump',(.030,.030,.030),.35,web=dict(k='paint',cut=2.4)); mat('pale',(.52,.52,.49),.42,web=dict(k='paint',cut=2.4))
    mat('floor',tex='en_floor.jpg',nrm='en_floor_n.png',rough=.38,metal=.55,ns=.8,lm=True,bakecol=(.16,.16,.16),web=dict(k='metal')); mat('tread',tex='en_floor.jpg',nrm='en_floor_n.png',rough=.38,metal=.55,ns=.8,bakecol=(.16,.16,.16),web=dict(k='metal',cut=2.4)); mat('wire',(.46,.46,.455),.34,.9,two=True,web=dict(k='metal',cut=4.6,sharp=170,spp=160,env=2.)); mat('gfrm',(.105,.108,.108),.42,.3,web=dict(k='paint',cut=4.6,spp=160)); mat('rail',(.68,.68,.665),.20,1.,web=dict(k='metal',cut=4.6,env=2.)); mat('lad',(.13,.138,.135),.40,.1,web=dict(k='paint',cut=3.))
    mat('wall',tex='en_wall.jpg',nrm='en_wall_n.png',rough=.45,ns=.7,lm=True,bakecol=(.74,.73,.68),web=dict(k='paint')); mat('side',(.70,.69,.645),.5,lm=True,web=dict(k='paint')); mat('ceil',(.74,.735,.695),.55,lm=True,web=dict(k='paint')); mat('frame',(.72,.71,.665),.5,web=dict(k='paint',cut=3.6))
    mat('bulb',(1,.82,.58),.4,emit=9.,two=True); mat('dial',tex='en_dials.jpg',rough=.22,bakecol=(.8,.77,.7),web=dict(k='glaze')); mat('plates',tex='en_plates.jpg',rough=.34,metal=.25,bakecol=(.4,.33,.2),web=dict(k='metal')); mat('litp',tex='en_plates.jpg',rough=.3,emit=1.25,web=dict(glow=False)); mat('tele',tex='d_tele.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('telep',tex='d_telep.jpg',rough=.22,bakecol=(.75,.73,.68),web=dict(k='glaze')); mat('galv',(.46,.47,.47),.42,.75,web=dict(k='metal',cut=2.6)); mat('red',(.40,.028,.018),.4,web=dict(k='paint'))
    for n in list({m for _,m in ACC}):
        if n in M: continue
        s=n.split('_')[-1]; b={'steel':(.64,.64,.625),'web':(.56,.56,.545),'wheel':(.20,.21,.19),'bronze':(.56,.35,.12)}[s]; mat(n,b,.42 if s=='wheel' else .27 if s=='web' else .22,0. if s=='wheel' else 1.,web=dict(k='paint' if s=='wheel' else 'metal',cut=2.4,env=1. if s=='wheel' else 1.9))
    for n in('steel','slide','nut','bronze','brass','copper','band','lagst','galv'): M[n]['web']['env']=1.9     # the page dims reflections by the light that falls on a thing
    for n,s in M.items():   # surface kinds of the page: clean, newly polished metal, not the worn sort
        if s['metal']>=.7 and n not in('galv','tread'): s['web']['k']='glaze' if n in('lagst','nut','bronze','brass','copper') or n.endswith('_bronze') else 'glass'
    for n in('cast','cover','pump','canv','pflange','lagst','frame'): M[n]['web']['spp']=700
    for n in('brass','copper','bronze'): M[n]['web']['cut']=3.4
# ---------------- floors, gratings, rails and ladders. The bars are 'wire', which the page lets feet pass, so every floor also gets a plain unseen box
STAN=[]
def under(x0,x1,y0,y1,z,t=.1): SOLID.append((x0,x1,y0,y1,z-t,z,(0.,0.,0.,0.)))
def fence(p,q,z0,z1): SOLID.append((0.,math.hypot(q[0]-p[0],q[1]-p[1]),-.03,.03,z0,z1,(p[0],p[1],0.,math.degrees(math.atan2(q[1]-p[1],q[0]-p[0])))))
def cells(x0,x1,y0,y1,holes):
    ys=sorted({y0,y1,*[min(max(q,y0),y1) for h in holes for q in h[2:]]})
    for c,d in zip(ys,ys[1:]):
        S=[(x0,x1)]
        for h in holes:
            if h[2]<(c+d)/2<h[3]: S=[t for a,b in S for t in((a,min(b,h[0])),(max(a,h[1]),b)) if t[1]-t[0]>.03]
        for a,b in S: yield a,b,c,d
def grating(x0,x1,y0,y1,z,ax='y',holes=(),edges='xXyY'):
    """bars 2 in apart with a flat bar round the edge and bearers below; holes (x0,x1,y0,y1) for the ladders"""
    I=ax=='y'; w,h=.034,.075; A=(x0,x1,y0,y1) if I else (y0,y1,x0,x1); H=[q if I else (q[2],q[3],q[0],q[1]) for q in holes]; n=max(2,int((A[1]-A[0])/.165)); P=[];F=[]
    for k in range(n):
        a=A[0]+(A[1]-A[0])*(k+.5)/n; S=[(A[2],A[3])]
        for q in H:
            if q[0]<a<q[1]: S=[t for c,d in S for t in((c,min(d,q[2])),(max(c,q[3]),d)) if t[1]-t[0]>.05]
        for c,d in S:
            b=len(P); v=[(a-w,c,z-h),(a,c,z),(a+w,c,z-h),(a-w,d,z-h),(a,d,z),(a+w,d,z-h)]; P+=v if I else [(q[1],q[0],q[2]) for q in v]; f=[(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]; F+=f if I else [t[::-1] for t in f]
    KEEP.add(CID[0]); add('wire',P,F,[[(0,0)]*4]*len(F)); t=.05
    for e,b in(('x',(x0,x0+t,y0,y1)),('X',(x1-t,x1,y0,y1)),('y',(x0,x1,y0,y0+t)),('Y',(x0,x1,y1-t,y1))): e in edges and bx('gfrm',*b,z-.26,z+.012)
    for q in holes: [bx('gfrm',*b,z-.26,z+.012) for b in((q[0]-t,q[0],q[2],q[3]),(q[1],q[1]+t,q[2],q[3]),(q[0],q[1],q[2]-t,q[2]),(q[0],q[1],q[3],q[3]+t))]
    L=A[3]-A[2]; m=max(1,round(L/4.2))
    for j in range(1,m):
        b=A[2]+L*j/m; S=[(A[0],A[1])]
        for q in H:
            if q[2]<b<q[3]: S=[t_ for c,d in S for t_ in((c,min(d,q[0])),(max(c,q[1]),d)) if t_[1]-t_[0]>.05]
        for c,d in S: bx('gfrm',*((c,d,b-t/2,b+t/2) if I else (b-t/2,b+t/2,c,d)),z-.26,z-h)
    for c in cells(x0,x1,y0,y1,holes): under(*c,z)
def chequer(x0,x1,y0,y1,z,holes=(),m='floor'):
    for a,b,c,d in cells(x0,x1,y0,y1,holes):
        for p in np.arange(a,b-.01,16):
            for q in np.arange(c,d-.01,16): rect(m,lambda u,v,w:(u,v,z),p,min(p+16,b),q,min(q+16,d),sc=(4,4))
def guard(P,z,gap=4.6,ends=(1,1),mid=True):
    """steel handrail through ball stanchions along the points P, with an unseen fence"""
    for p,q in zip(P,P[1:]):
        L=math.dist(p,q); n=max(1,math.ceil(L/gap)); pipe('rail',[(*p,z+3.0),(*q,z+3.0)],.05,6); mid and pipe('rail',[(*p,z+1.55),(*q,z+1.55)],.036,5); fence(p,q,z,z+3.25)
        for k in range(n): STAN.append((p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n,z,0.))
    STAN.append((*P[-1],z,0.))
    if not ends[0]: STAN.remove((*P[0],z,0.))
    if not ends[1]: STAN.pop()
def stanchion():
    if LO[0]: c=CID[0]; tube('rail',[(0,0,0),(0,0,3.0)],.05,4,cap=False); [ball('rail',(0,0,z),.11,n=3,m=4) for z in(1.55,3.0)]; KEEP.update(range(c,CID[0])); return
    turn('rail',[(0,0),(.15,0),(.15,.05),(.07,.09),(.045,.14),(.045,1.46),(.09,1.5),(.105,1.55),(.09,1.6),(.045,1.64),(.045,2.9),(.095,2.94),(.115,3.0),(.095,3.06),(0,3.115)],(0,0,0),seg=8)
    LO[0] or [nut('nut',(.105*math.cos(a),.105*math.sin(a),.05),(0,0,1),.028,.03,False) for a in(.8,2.4,4.,5.6)]
def ladder(p,d,run,z0,z1,w=2.1,hand=(1,1),over=.0,clear=0.):
    """ship's ladder: foot at p (x,y), climbing along d to a platform edge after run feet; steel sides, chequered treads, a rail each side"""
    d=unit((*d,0.))[:2]; n=math.ceil((z1-z0)/.93); r=(z1-z0)/n; g=run/n; P=lambda s,u,z:(p[0]+d[0]*s+d[1]*u,p[1]+d[1]*s-d[0]*u,z); m=(z1-z0)/run; a,b=.34,.44
    for q in(1,-1): ext('lad',[(-a,z0),(b,z0),(run+.02,z1-m*b),(run+.02,z1+.02),(run-a,z1+.02)],lambda s,z,e,q=q:P(s,q*(w/2+e),z),0,.055)
    for k in range(1,n):
        z=z0+r*k; c=P(g*k+.06,0,z); X=w/2; Y=.37
        F=lambda u,v,e:P(g*k+.06+v,u,z+e); add('tread',[F(-X,-Y,0),F(X,-Y,0),F(X,Y,0),F(-X,Y,0)],[(0,1,2,3)],[[(0,0),(X/2,0),(X/2,Y/2),(0,Y/2)]]); KEEP.add(CID[0]-1); add('lad',[F(-X,-Y,-.09),F(X,-Y,-.09),F(X,-Y,0),F(-X,-Y,0),F(-X,Y,-.09),F(X,Y,-.09),F(X,Y,0),F(-X,Y,0)],[(0,1,2,3),(5,4,7,6),(0,4,5,1)],[[(0,0)]*4]*3); KEEP.add(CID[0]-1)
        for q in(1,-1): e=P(g*(k-.5)+.06,q*(X+.03),0); f=P(g*(k+.5)+.06,q*(X+.03),0); fence(e,f,z-.2,z+3.4)
    for q in(1,-1):
        if not hand[q<0]: continue
        u=q*(w/2+.03); pipe('rail',[P(-.25,u,z0+2.35),P(.1,u,z0+2.95),P(run-.05,u,z1+2.95),P(run+.12,u,z1+3.0)],.046,6,bend=.25,nb=2)
        for f in(.04,.36,.68): s=run*f; pipe('rail',[P(s,u,z0+m*s+.1),P(s,u,z0+m*s+2.97)],.036,5,cap=False)
    LO[0] or [nut('nut',P(g*k+.06,q*(w/2+.055),z0+r*k-.05),(d[1]*q,-d[0]*q,0),.045,.03,False) for k in range(1,n) for q in(1,-1)]
# ---------------- lamps, dials, plates, valves, watertight doors
LAMPS=[]
def pendant():
    """well glass lamp with a brass guard, hung from the plating above"""
    turn('brass',[(0,0),(.05,-.02),(.05,-.2),(.16,-.24),(.20,-.30),(.20,-.40),(.155,-.42)][::-1],(0,0,0),seg=14); bx('brass',-.18,.18,-.05,.05,-.03,.0)
    turn('bulb',[(0,-.86),(.08,-.84),(.13,-.76),(.15,-.62),(.145,-.42)],(0,0,0),seg=12)
    if LO[0]: return
    for k in range(4): a=PI*k/4+.3; pipe('brass',[(.20*math.cos(a),.20*math.sin(a),-.40),(.205*math.cos(a),.205*math.sin(a),-.74),(.10*math.cos(a),.10*math.sin(a),-.92),(-.10*math.cos(a),-.10*math.sin(a),-.92),(-.205*math.cos(a),-.205*math.sin(a),-.74),(-.20*math.cos(a),-.20*math.sin(a),-.40)],.0125,4,cap=False)
    for z in(-.56,-.74): torus('brass',(0,0,z),(0,0,1),.205,.012,16,4)
def bracket():
    """the same lamp on a cast arm from a bulkhead; the wall is at x=0 and the arm runs along +x"""
    turn('brass',[(0,0),(.2,0),(.2,.05),(.08,.09),(0,.09)],(0,0,0),(1,0,0),14); pipe('brass',[(.05,0,0),(.5,0,.12),(.5,0,-.05)],.045,7,bend=.14,nb=3); LO[0] or [nut('nut',(.05,.14*math.cos(a),.14*math.sin(a)),(1,0,0),.03,.03,False) for a in(.8,2.4,4.,5.6)]
    b=GRP[0]; GRP[0]='x_p'; pendant(); GRP[0]=b; stamp('x_p',at=(.5,0,.05),to=b,drop=True)
def hang(x,y,z,e=170,**k): INST.setdefault('lampd',[]).append((x,y,z,0.)); e and lamp(x,y,z-.95,e,(1,.86,.67),.16)
def wall_lamp(x,y,z,deg,e=170): a=math.radians(deg); INST.setdefault('lampw',[]).append((x,y,z,deg)); e and lamp(x+.55*math.cos(a),y+.55*math.sin(a),z-.95,e,(1,.86,.67),.16)
def face(d,up=(0,0,1.)): d=unit(d); u=unit(np.asarray(up,float)-d*(np.asarray(up,float)@d)); return np.cross(u,d),u,d      # right, up and towards the reader, for lettering
def dial(p,d,r,i,rim='brass',deep=.18,up=(0,0,1.)):
    """gauge no. i of the sheet of dials, in a brass case"""
    e,u,d=face(d,up); p=np.asarray(p,float); n=22; a=[2*PI*k/n for k in range(n)]; cx,cy=(i%4+.5)/4,1-(i//4+.5)/4; KEEP.add(CID[0]); add('dial',[p+(e*math.cos(t)+u*math.sin(t))*r+d*.03 for t in a],[tuple(range(n))],[[(cx+.1215*math.cos(t),cy+.1215*math.sin(t)) for t in a]])
    turn(rim,[(r*.97,.02),(r*.985,.055),(r*1.05,.075),(r*1.13,.05),(r*1.15,0),(r*1.13,-deep)],p,d,22); turn(rim,[(0,.05),(.02,.05),(.02,0)][::-1],p,d,6)
def plaque(p,d,w,h,b,m='plates',up=(0,0,1.),t=.03):
    """a maker's plate or a printed face; b = its rectangle on the sheet in pixels"""
    e,u,d=face(d,up); p=np.asarray(p,float); q=lambda x,y,z:p+e*x*w/2+u*y*h/2+d*z; x0,y0,x1,y1=b[0]/2048,1-b[3]/1024,b[2]/2048,1-b[1]/1024; KEEP.add(CID[0]); quad(m,[q(-1,-1,t),q(1,-1,t),q(1,1,t),q(-1,1,t)],[(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    F=lambda a,c,z:q(a,c,z); ext('brass' if m!='bulbf' else 'dark',R(-1,1,-1,1),F,0,t*.98,(0,0))
HALL=(8,8,504,376); WEIR=(520,8,1016,184); BROWN=(520,200,1016,376); KIL=(1032,8,1528,760); TEL=(1544,8,2040,754); BRT=(520,392,1016,452); PORT_=(8,468,252,548); STBD_=(262,468,506,548); RCC=(8,564,504,720); QUIG=(520,730,1016,850); EV=(520,866,1016,1016); TAG=lambda j:(520+(j%2)*250,468+(j//2)*84,762+(j%2)*250,544+(j//2)*84)
def globe(p,d,r=.16,m='cast',up=(0,0,1.),wheel='brass'):
    """a stop valve on a pipe that runs along d"""
    p=np.asarray(p,float); d=unit(d); up=unit(up); turn(m,[(r*1.1,-r*2.1),(r*1.7,-r*2.1),(r*1.7,-r*1.75),(r*1.1,-r*1.7),(r*1.5,-r*.8),(r*1.65,0),(r*1.5,r*.8),(r*1.1,r*1.7),(r*1.7,r*1.75),(r*1.7,r*2.1),(r*1.1,r*2.1)],p,d,14); turn(m,[(r*1.0,r*1.1),(r*1.0,r*1.9),(r*1.4,r*1.95),(r*1.4,r*2.3),(r*.5,r*2.45),(r*.45,r*3.),(0,r*3.)],p,up,12); pipe('steel',[p+up*r*3,p+up*r*4.6],r*.16,6); handwheel(wheel,p+up*r*4.4,up,r*1.5,4)
def wtdoor(F,u0,z0,w=2.73,h=6.1,hand=1,top=None):
    """drop door in a bulkhead, held up in its guides; F(u,v,d) with d into the room. Guides, rack, clutch box, oil cylinder and hand gear"""
    f=lambda u,v,d:F(u0+u,z0+v,d); a=w/2
    for s in(1,-1): pad('cast',[(s*(a+.02),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a+.02),2*h+.75)],f,0,.18,.03); pad('cast',[(s*(a+.26),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a+.26),2*h+.75)],f,.18,.62,.04); pad('cast',[(s*(a-.02),-.3),(s*(a+.62),-.3),(s*(a+.62),2*h+.75),(s*(a-.02),2*h+.75)],f,.62,.74,.03); [nut('nut',f(s*(a+.44),v,.74),unit(V(*f(0,0,1))-V(*f(0,0,0))),.07,.07,False) for v in np.arange(.4,2*h+.5,.8)]
    pad('cast',rr(-a-.62,a+.62,2*h+.75,2*h+1.1,.05),f,0,.74,.04); pad('cast',rr(-a-.1,a+.1,-.32,.0,.03),f,.02,.62,.03); jamb('cast',f,-a,a,0,h,.02,-.75,True)
    pad('cast',rr(-a-.16,a+.16,h+.12,2*h+.45,.08),f,.26,.42,.03); [pad('cast',rr(-a+.02,a-.02,v-.1,v+.1,.03),f,.42,.58,.03) for v in np.linspace(h+.3,2*h+.25,5)]; [pad('cast',rr(x-.08,x+.08,h+.2,2*h+.35,.03),f,.42,.58,.03) for x in(-a+.1,-.45,.45,a-.1)]
    bx_=lambda m,u1,u2,v1,v2,d1,d2:ext(m,R(u1,u2,v1,v2),f,d1,d2); bx_('steel',-.13,.13,h+.12,2*h+.4,.42,.72)
    for v in np.arange(h+.2,2*h+.35,.155): bx_('steel',-.13,.13,v,v+.075,.72,.80)
    c=h+1.0; n=V(*f(1,0,0))-V(*f(0,0,0)); o=V(*f(0,0,1))-V(*f(0,0,0)); turn('steel',[(.2 if k%2 else .27,-.14+.0*k) for k in range(1)]+[(.27,-.14),(.27,.14),(.2,.14)],f(0,c,1.02),n,14); pipe('steel',[f(-a-.5,c,1.02),f(a+1.3,c,1.02)] if hand>0 else [f(a+.5,c,1.02),f(-a-1.3,c,1.02)],.075,9)
    for s in(1,-1): pad('cast',rr(s*(a+.36)-.16,s*(a+.36)+.16,c-.28,c+.28,.08),f,.74,1.24,.03)
    x=hand*(a+1.15); pad('cast',rr(x-.42,x+.42,c-.5,c+.5,.1),f,.45,1.5,.05); turn('cast',[(0,0),(.36,0),(.36,.5),(.28,.56),(0,.56)],f(x+hand*.42,c,1.02),n*hand,16); ringof('nut',f(x+hand*.9,c,1.02),n*hand,.2,5,.035)
    pipe('steel',[f(x,c-.45,1.02),f(x,3.3,1.02)],.06,8); pad('cast',rr(x-.2,x+.2,3.0,3.5,.06),f,0,1.2,.03); pipe('steel',[f(x,3.25,1.0),f(x,3.25,1.62)],.055,7); pipe('steel',[f(x,3.25,1.55),f(x,3.95,1.55)],.05,6); turn('wood',[(0,0),(.07,0),(.085,.2),(.07,.4),(0,.42)],f(x,3.95,1.5),o,8)
    y=-hand*(a+1.05); turn('cast',[(0,0),(.26,0),(.26,.12),(.2,.15),(.2,2.6),(.26,2.63),(.26,2.8),(.1,2.85),(.1,2.95),(0,2.95)],f(y,h-1.4,.55),(0,0,1),14); pipe('steel',[f(y,h+1.5,.55),f(y,h+3.4,.55)],.055,7); pipe('copper',[f(y,h-1.45,.55),f(y,h-1.8,.55),f(y+hand*.42,h-1.8,.55),f(y+hand*.42,h+1.2,.55),f(y+hand*.1,h+1.2,.55)],.035,5,bend=.2,nb=2); [pad('cast',rr(y-.2,y+.2,v-.1,v+.1,.03),f,0,.4,.02) for v in(h-1.1,h+.9)]
    ext('steel',R(min(y,-hand*.3),max(y,-hand*.3),h+3.3,h+3.48),f,.45,.62)
# ---------------- pumps and other auxiliary machinery, each drawn standing at the origin with its working side towards +x
def rep(name,fn,places,far=True,solids=()):
    """a repeated shape with a plain distant version"""
    GRP[0]='i_'+name; fn(); 
    if far: LO[0]=1; GRP[0]='i_'+name+'~'; fn(); LO[0]=0
    GRP[0]='main'; INST[name]=[(*p,0.) if len(p)==3 else p for p in places]; solids and solid(name,solids)
def weir(chest=True):
    """one Weir direct acting pump (Fig. 67): steam cylinder in its casing on four steel columns over the pump barrel"""
    Z=(0,0,1); turn('pump',[(1.36,0),(1.36,.12),(1.28,.2),(.74,.55),(.62,.95),(.62,1.5),(.96,1.95),(1.0,2.1),(1.0,3.75),(1.22,3.78),(1.22,4.1),(.5,4.12),(.48,4.3),(.3,4.32)],(0,0,0),seg=20); ringof('nut',(0,0,.13),Z,1.24,8,.07,stud=False); ringof('nut',(0,0,4.1),Z,1.1,12,.07); turn('brass',[(.3,4.3),(.3,4.52),(.15,4.55)],(0,0,0),seg=12)
    for x in(-.74,.74):
        for y in(-.74,.74): pipe('steel',[(x,y,4.1),(x,y,7.4)],.1,8,cap=False); nut('nut',(x,y,4.1),Z,.16,.12,False)
    pipe('steel',[(0,0,4.5),(0,0,7.3)],.13,10,cap=False); pad('steel',rr(-.28,.28,5.5,6.0,.06),lambda u,v,d:(u,d,v),-.24,.24,.03); pad('steel',[(-.1,5.62),(1.35,5.66),(1.35,5.84),(-.1,5.88)],lambda u,v,d:(u,d+.3,v),-.05,.05,.02)
    turn('pump',[(.14,7.15),(.9,7.2),(1.04,7.3),(1.04,7.6),(.93,7.62)],(0,0,0),seg=20); turn('lagst',[(.92,7.58),(.95,7.62),(.95,9.96),(.92,10.)],(0,0,0),seg=22); turn('band',[(.95,8.72),(.965,8.73),(.965,8.87),(.95,8.88)],(0,0,0),seg=22); turn('pump',[(.93,9.98),(1.05,10.),(1.05,10.24),(.3,10.4),(.27,10.6),(0,10.62)],(0,0,0),seg=20); ringof('nut',(0,0,10.24),Z,.92,10,.065,.07,stud=False)
    turn('pump',[(0,-.98),(.48,-.98),(.48,-.80),(.36,-.78),(.36,.78),(.48,.80),(.48,.98),(0,.98)],(1.34,0,8.35),(0,1,0),14); pad('pump',rr(-.5,.5,7.8,8.9,.1),lambda u,v,d:(.8+d,u,v),0,.4,.04); [ringof('nut',(1.34,q*.98,8.35),(0,q,0),.38,6,.05,.05,stud=False) for q in(1,-1)]
    for x,y,a,b in((1.5,.34,4.2,7.95),(1.18,-.45,4.2,7.95)): pipe('steel',[(x,y,a),(x,y,b)],.05,6,cap=False)
    turn('brass',[(0,0),(.12,0),(.12,.2),(.16,.22),(.16,.34),(0,.36)],(1.5,.34,5.6),seg=8); LO[0] or globe((1.34,0,9.05),(1,0,0),.12,'cast')
def feedpair():
    b=GRP[0]; GRP[0]='x_w'; weir(); GRP[0]=b; [stamp('x_w',at=(0,y,0),to=b,drop=y>0) for y in(-2.68,2.68)]
    for y in(-2.68,2.68): turn('pump',[(.62,0),(.62,1.4),(.9,1.42),(.9,1.6)],(.7,y,3.0),(1,0,0),16)
    pad('pump',rr(-3.6,3.6,2.35,3.6,.4,4),lambda u,v,d:(2.25+d,u,v),0,1.3,.08); pad('pump',rr(-3.5,3.5,2.35,3.5,.1),lambda u,v,d:(u*0+2.3+v*0+(v-2.35)*1.05,u,3.6+d),0,.12,.03)
    for k in range(6): y=-2.9+k*1.16; turn('pump',[(.34,0),(.34,.12),(.2,.16),(.2,.34),(.1,.36)],(2.9,y,3.72),seg=12); pipe('steel',[(2.9,y,4.0),(2.9,y,4.42)],.05,6); pipe('brass',[(2.9,y-.24,4.4),(2.9,y+.24,4.4)],.04,5); ringof('nut',(2.9,y,3.84),(0,0,1),.27,5,.04,.04,stud=False)
    for y in(-2.7,-1.4,1.4,2.7): turn('pump',[(.36,2.4),(.36,2.0),(.55,1.98),(.55,1.72),(.30,1.7)],(2.9,y,0),seg=14); pipe('canv',[(2.9,y,1.75),(2.9,y,.0)],.3,12,cap=False); ringof('nut',(2.9,y,1.98),(0,0,1),.46,6,.045,.05,stud=False)
    pad('pump',rr(-1.0,1.0,4.1,6.35,.28,4),lambda u,v,d:(1.45+d,u,v),0,.95,.07); pad('pump',rr(-.8,.8,3.5,4.2,.1),lambda u,v,d:(1.6+d,u,v),0,.8,.04)
    for y in(-.47,.47):
        for z in(4.75,5.7): turn('pump',[(0,0),(.38,0),(.38,.12),(.2,.18),(.16,.3),(0,.3)][::-1][::-1],(2.4,y,z),(1,0,0),14); ringof('nut',(2.52,y,z),(1,0,0),.3,6,.045,.05,stud=False); pipe('steel',[(2.62,y-.2,z-.2),(2.72,y+.2,z+.2)],.03,5)
    pipe('steel',[(1.34,-1.7,8.35),(1.34,1.7,8.35)],.07,7,cap=False); pipe('copper',[(1.34,-2.68,9.5),(1.34,-2.68,10.9),(1.34,-1.9,11.2),(1.34,1.9,11.35),(1.34,2.68,11.0),(1.34,2.68,9.5)],.1,9,bend=.5,nb=4); torus('copper',(1.24,-1.9,10.72),(1,0,0),.44,.1,18,7)
    LO[0] or [plaque((2.25+1.3,-1.45,2.98),(1,0,0),1.0,.36,WEIR),plaque((.955,1.9,9.4),(1,0,0),.0001,.0001,WEIR)][:1]
def single():
    """hotwell and oil pumps: one Weir pump with its own valve chest"""
    weir(); turn('pump',[(.6,0),(.6,.9)],(.7,0,3.0),(1,0,0),14); pad('pump',rr(-.95,.95,2.3,3.7,.2),lambda u,v,d:(1.55+d,u,v),0,1.1,.06)
    for y in(-.45,.45): turn('pump',[(.36,0),(.36,.12),(.18,.17),(.18,.4),(.08,.42)],(2.1,y,3.7),seg=12); ringof('nut',(2.1,y,3.82),(0,0,1),.28,5,.04,.04,stud=False); handwheel('brass',(2.1,y,4.35),(0,0,1),.22,4); pipe('canv',[(2.1,y,2.3),(2.1,y,0)],.2,9,cap=False)
    LO[0] or plaque((2.65,0,3.0),(1,0,0),1.0,.36,WEIR)
def scaled(fn,k):
    def f(): b=GRP[0]; GRP[0]='x_k'; fn(); GRP[0]=b; stamp('x_k',to=b,k=k,drop=True)
    return f
def duplex(h=7.4,dome=True):
    """vertical duplex pump of the builders' own pattern: two steam cylinders over two pump barrels in one block, copper air vessel beside them"""
    pad('pump',rr(-1.0,1.0,-2.1,2.1,.12),lambda u,v,d:(u,v,d),0,.22,.05); pad('pump',rr(-1.95,1.95,.2,2.35,.22),lambda u,v,d:(-.8+d,u,v),0,1.7,.07); pad('pump',rr(-1.0,1.0,-2.1,2.1,.2),lambda u,v,d:(u,v,2.35+d),0,.2,.05)
    for y in(-1.45,-.48,.48,1.45): turn('pump',[(0,.16),(.10,.16),(.10,.1),(.36,.08),(.38,.05),(.38,0)][::-1],(.9,y,1.6),(1,0,0),14); ringof('nut',(.99,y,1.6),(1,0,0),.29,6,.04,.05,stud=False)
    for y in(-1.45,1.45): turn('pump',[(.3,0),(.3,.3),(.46,.32),(.46,.45),(0,.46)],(.9,y,.72),(1,0,0),12)
    for y in(-1.0,1.0):
        turn('brass',[(.34,2.55),(.34,2.75),(.15,2.78)],(0,y,0),seg=12); pipe('steel',[(0,y,2.7),(0,y,4.75)],.11,8,cap=False); pad('steel',rr(-.24,.24,-.2,.2,.05),lambda u,v,d,y=y:(u,y+d,3.75+v),-.2,.2,.02); turn('pump',[(.2,4.62),(.78,4.7),(.78,4.92),(.64,4.94)],(0,y,0),seg=18); turn('lagst',[(.63,4.9),(.65,4.95),(.65,6.6),(.63,6.64)],(0,y,0),seg=18); turn('pump',[(.64,6.62),(.76,6.64),(.76,6.84),(.25,6.95),(.22,7.08),(0,7.1)],(0,y,0),seg=18); ringof('nut',(0,y,6.84),(0,0,1),.66,8,.05,.05,stud=False)
        for x in(-.62,.62):
            for w in(-.62,.62): pipe('steel',[(x*.95,y+w*.95,2.5),(x*.95,y+w*.95,4.75)],.07,6,cap=False)
        pipe('steel',[(0,y,3.75),(.75,y*.75,3.75),(.75,y*.75,4.9)],.05,5)
    pad('pump',rr(-1.15,1.15,5.15,6.3,.12),lambda u,v,d:(.55+d,u,v),0,.55,.05); globe((.85,0,6.55),(0,1,0),.12,'cast')
    if dome: turn('pump',[(.4,2.55),(.4,2.75),(.2,2.8),(.2,2.95)],(-.45,2.45,0),seg=12); bx('pump',-.8,-.1,1.9,2.85,1.9,2.55); turn('copper',[(.2,2.95),(.36,3.1),(.38,3.3),(.38,h-1.0),(.33,h-.7),(.2,h-.5),(0,h-.42)],(-.45,2.45,0),seg=14)
def filt():
    """feed filter (Fig. 65): a riveted cylinder lying fore and aft, bolted door at the after end, valve chest on top"""
    B=(0,-1,0); O=(0,0,2.5); turn('pump',[(0,-3.15),(.7,-3.05),(1.1,-2.8),(1.2,-2.5),(1.2,2.45),(1.43,2.47),(1.43,2.72),(0,2.72)],O,B,30); turn('pale',[(1.45,2.74),(1.45,2.95),(1.0,2.95),(.98,2.86),(.0,2.90)],O,B,30); ringof('nut',(0,-2.95,2.5),B,1.26,20,.075,.09); torus('steel',(0,-2.9,4.05),(1,0,0),.13,.04,10,5)
    for y in(-1.7,1.7): pad('pump',[(-1.3,0),(1.3,0),(1.05,1.75),(.6,1.42),(0,1.3),(-.6,1.42),(-1.05,1.75)],lambda u,v,d,y=y:(u,y+d,v),-.18,.18,.04)
    pad('pump',rr(-.55,.55,-1.5,1.7,.15),lambda u,v,d:(u,v,3.55+d),0,1.25,.06)
    for y in(-.85,1.05): turn('pump',[(.6,0),(.6,.16),(.46,.18),(.46,.5),(.62,.52),(.62,.7),(.3,.78),(.26,1.1),(.12,1.12)],(0,y,4.8),seg=16); ringof('nut',(0,y,5.5),(0,0,1),.53,8,.045,.05,stud=False); pipe('steel',[(0,y,5.8),(0,y,6.5)],.07,7); handwheel('steel',(0,y,6.42),(0,0,1),.5,5); [flange('pump',(s*.9,y,4.2),(1,0,0),.36,.58,.09,0) for s in(1,-1)]; pipe('pump',[(-.9,y,4.2),(.9,y,4.2)],.36,14,cap=False)
def hall():
    """Hall CO2 machine (Fig. 72): two machines on one box bed, flywheel at the +y end, compressors at the other"""
    G=lambda u,v,d:(d,u,v); pad('hallg',[(-7.0,0),(5.9,0),(5.9,2.7),(5.6,2.95),(-6.7,2.95),(-7.0,2.7)],G,-3.45,3.45,.1); pad('hallg',rr(-7.1,6.0,2.86,3.08,.05),G,-3.55,3.55,.03)
    for s in(1,-1):
        X=lambda u,v,d,s=s:(s*(3.45+d),u,v); [nut('nut',X(y,2.72,0),(s,0,0),.055,.06,False) for y in np.arange(-6.6,5.6,.62)]; [(turn('hallg',[(0,.12),(.5,.12),(.56,.08),(.56,0)][::-1],X(y,1.25,0),(s,0,0),18),ringof('nut',X(y,1.25,.1),(s,0,0),.45,8,.04,.05,stud=False)) for y in(-4.7,4.3)]
        LO[0] or plaque(X(-.6,1.75,0),(s,0,0),2.3,1.7,HALL)
        x=s*2.05   # one machine: crank, crosshead, lagged steam cylinder, steel compressor
        turn('lagst',[(.98,0),(1.0,.04),(1.0,2.0),(.98,2.04)],(x,-1.15,4.35),(0,-1,0),22); [(turn('hallg',[(.4,-.16),(1.12,-.16),(1.14,-.12),(1.14,.06),(.98,.1)] if q<0 else [(.98,-.1),(1.14,-.06),(1.14,.12),(1.12,.16),(.4,.16),(.35,.4),(.16,.42)],(x,y,4.35),(0,-1,0),22),ringof('nut',(x,y+(.16 if q<0 else -.16),4.35),(0,-q,0),.99,9,.055,.07,stud=False)) for y,q in((-1.15,-1),(-3.19,1))]
        turn('hallg',[(.30,0),(.30,.35),(.42,.4),(.42,.5),(.16,.55)],(x,-1.0,4.35),(0,1,0),12); pipe('steel',[(x,-.6,4.35),(x,1.2,4.35)],.12,9,cap=False); pad('steel',rr(-.32,.32,.95,1.55,.08),lambda u,v,d:(x+u,v,4.35+d),-.3,.3,.04)
        a=.9*s; pin=(x,3.55+.62*math.cos(a),4.35+.62*math.sin(a)); pipe('steel',[(x,1.3,4.35),pin],[.09,.14],8); turn('bronze',[(.2,-.2),(.36,-.2),(.36,.2),(.2,.2)],pin,(1,0,0),14); pipe('steel',[(pin[0]-.36,*pin[1:]),(pin[0]+.36,*pin[1:])],.2,12)
        for w in(-.34,.34): d=unit(V(0,pin[1]-3.55,pin[2]-4.35)); n=np.cross((1,0,0),d); ext('steel',[(-.5,-.34),(.85,-.28),(.95,0),(.85,.28),(-.5,.34)],lambda u,v,e,w=w:V(x+w+e,3.55,4.35)+d*u+n*v,-.11,.11)
        for q in(-.78,.78): pad('hallg',[(-.62,3.0),(.62,3.0),(.42,4.1),(.42,4.75),(.25,4.92),(-.25,4.92),(-.42,4.75),(-.42,4.1)],lambda u,v,d,q=q:(x+q+d,3.55+u,v),-.24,.24,.05); turn('bronze',[(.28,-.27),(.34,-.27),(.34,.27),(.28,.27)],(x+q,3.55,4.35),(1,0,0),14)
        for q in(-.55,.55): pad('hallg',[(-.95,3.05),(2.3,3.05),(2.3,3.75),(-.95,3.75)],lambda v,z,d,q=q:(x+q+d,v,z),-.1,.1,.03)
        pipe('steel',[(x,-3.6,4.35),(x,-4.9,4.35)],.1,8,cap=False); pad('steel',rr(-.45,.45,3.85,4.85,.05),lambda u,v,d:(x+u,-4.85-d,v),0,1.75,.05); nut('steel',(x,-6.6,4.35),(0,-1,0),.33,.34,False); pad('hallg',rr(-.34,.34,3.05,3.88,.05),lambda u,v,d:(x+u,-5.2-d,v),0,1.0,.03)
        for q in(-5.2,-5.75,-6.25): turn('steel',[(.19,0),(.19,.16),(.13,.18),(.13,.4),(.07,.42),(.07,.55),(0,.55)],(x,q,4.85),seg=8)
        turn('hallg',[(.42,0),(.42,.55),(.55,.6),(.55,.75),(.2,.85),(.14,1.0),(0,1.0)],(x,-2.2,5.2),seg=14); LO[0] or [handwheel('brass',(x+s*.75,-2.2,5.6),(s,0,0),.34,5),pipe('steel',[(x+s*.4,-2.2,5.6),(x+s*.75,-2.2,5.6)],.05,6)]
        pipe('copper',[(x+s*.2,-6.0,4.0),(x+s*.95,-6.1,4.0),(x+s*.95,-6.1,3.3),(x+s*.95,-3.6,3.3)],.075,7,bend=.3,nb=3); pipe('copper',[(x-s*.2,-6.3,3.9),(x-s*.2,-7.35,3.6),(x-s*.2,-7.35,1.6),(x-s*.2,-7.0,1.6)],.075,7,bend=.35,nb=3)
    turn('hallg',[(.55,-.42),(2.05,-.42),(2.05,-.5),(2.4,-.5),(2.42,-.46),(2.42,.46),(2.4,.5),(2.05,.5),(2.05,.42),(.55,.42)],(0,3.55,4.35),(1,0,0),36); [ext('dark',R(-.05,.05,q-.13,q+.13),lambda u,v,d,a=a:(d,3.55+math.cos(a+u)*v,4.35+math.sin(a+u)*v),-.505,.505) for a in np.linspace(0,2*PI,29)[:-1] for q in(2.22,)] if not LO[0] else None; turn('hallg',[(.28,-.6),(.55,-.6),(.55,.6),(.28,.6)],(0,3.55,4.35),(1,0,0),16); pipe('steel',[(-3.35,3.55,4.35),(3.35,3.55,4.35)],.26,12)
    pipe('canv',[(-2.05,-2.75,5.3),(-2.05,-2.75,6.35),(2.05,-2.75,6.35),(2.05,-2.75,5.3)],.36,14,bend=.75,nb=5,cap=False,sc=(2,4)); [flange('pflange',(x,-2.75,6.35),(1,0,0),.36,.56,.07,0,seg=16) for x in(-1.0,1.0)]
    for x in(-2.55,-1.55): turn('dkpump',[(0,0),(.46,0),(.46,.12),(.4,.16),(.4,3.1),(.33,3.4),(.18,3.58),(0,3.64)],(x,6.55,1.5),seg=16)
    pad('hallg',rr(-3.2,-.9,.0,1.5,.08),lambda u,v,d:(u,6.0+d,v),0,1.1,.05)
    for x in(1.0,2.2): turn('brass',[(.32,0),(.32,.1),(.24,.12),(.24,1.0),(.32,1.02),(.32,1.12),(.12,1.18),(0,1.2)],(x,6.4,1.1),seg=14); pipe('steel',[(x,6.4,2.2),(x,6.4,3.0),(x,5.6,3.3)],.05,6)
    pad('hallg',rr(.5,2.7,0,1.1,.06),lambda u,v,d:(u,6.0+d,v),0,.8,.04)
def auxcond():
    """auxiliary condenser: a cast iron shell lying fore and aft, 3,600 sq ft of brass tubes, water boxes bolted on both ends"""
    O=(0,0,3.6); turn('pump',[(2.45,-4.6),(2.45,4.6)],O,(0,1,0),36,sc=(2,4)); [turn('pump',[(2.45,y-.09),(2.62,y-.07),(2.62,y+.07),(2.45,y+.09)],O,(0,1,0),36) for y in(-2.3,0,2.3)]
    for s in(1,-1): turn('pump',[(2.45,4.55),(2.8,4.56),(2.8,4.72),(2.78,4.74),(2.8,4.76),(2.8,4.92),(2.5,4.94),(2.46,5.5),(2.25,5.68),(1.2,5.86),(0,5.9)],O,(0,s,0),36); ringof('nut',(0,s*4.92,3.6),(0,s,0),2.66,28,.075,.08,stud=False); turn('pump',[(0,.14),(.62,.14),(.66,.1),(.66,0)][::-1],(0,s*5.86,3.6),(0,s,0),18); ringof('nut',(0,s*5.98,3.6),(0,s,0),.55,10,.05,.05,stud=False)
    for y in(-3.2,3.2): pad('pump',[(-2.2,0),(2.2,0),(2.0,2.2),(1.5,1.75),(0,1.2),(-1.5,1.75),(-2.0,2.2)],lambda u,v,d,y=y:(u,y+d,v),-.22,.22,.05)
    pad('pump',rr(-1.2,1.2,-1.9,1.9,.3),lambda u,v,d:(u,v,d),5.75,6.7,.05); pad('pump',rr(-1.4,1.4,-2.1,2.1,.3),lambda u,v,d:(u,v,d),6.55,6.75,.03)
def centrifugal(k=1.):
    """circulating pump: snail shaped casing with a small steam engine on the same bed"""
    t=np.linspace(0,1.75*PI,26); ro=lambda a:1.35+.42*a/PI
    for q in(-1,1): pad('pump',[(ro(a)*math.cos(a+PI/2),2.35+ro(a)*math.sin(a+PI/2)) for a in t]+[(ro(t[-1])+.1,2.35),(.4,2.35)],lambda u,v,d,q=q:(u,q*d,v),0,.62,.18)
    turn('pump',[(.75,.55),(.75,.9),(.95,.92),(.95,1.1),(0,1.1)],(0,0,2.35),(0,-1,0),20); ringof('nut',(0,-1.1,2.35),(0,-1,0),.85,10,.05,.06,stud=False); pad('pump',rr(-1.6,1.6,-1.0,4.2,.15),lambda u,v,d:(u,v,d),0,.5,.05); pipe('steel',[(0,.6,2.35),(0,3.7,2.35)],.13,10); turn('hallg',[(.13,-.16),(.95,-.16),(.95,.16),(.13,.16)],(0,1.1,2.35),(0,1,0),24)
    for y in(2.0,3.4): [ext('pump',[(-.95,.5),(-.6,.5),(-.35,4.3),(-.6,4.3)],lambda u,v,d,y=y,q=q:(q*u,y+d,v),-.14,.14) for q in(1,-1)]; turn('steel',[(0,-.18),(.5,-.18),(.5,.18),(0,.18)],(0,y-.35,2.35),(0,1,0),14)
    for y,rr_ in((2.0,.5),(3.4,.66)): turn('pump',[(rr_*.6,0),(rr_+.1,.03),(rr_+.1,.2),(rr_,.22)],(0,y,4.3),seg=18); turn('lagst',[(rr_,.2),(rr_,1.5)],(0,y,4.3),seg=18); turn('pump',[(rr_,1.48),(rr_+.1,1.5),(rr_+.1,1.7),(.2,1.8),(0,1.82)],(0,y,4.3),seg=18); ringof('nut',(0,y,6.0),(0,0,1),rr_,8,.045,.05,stud=False); pipe('steel',[(0,y,4.4),(.12,y-.1,2.5)],.08,7,cap=False)
def tank(m,x0,x1,y0,y1,z0,z1,step=1.9):
    """riveted plate tank with angle corners, manhole and gauge glass"""
    bx(m,x0,x1,y0,y1,z0,z1); t=.045
    for a,b in((x0,y0),(x1,y0),(x1,y1),(x0,y1)): bx(m,a-(t if a==x0 else .22),a+(.22 if a==x0 else t),b-(t if b==y0 else .22),b+(.22 if b==y0 else t),z0,z1+t)
    for z in(z0+.1,z1-.1): bx(m,x0-t,x1+t,y0-t,y1+t,z-.1,z+.1)
    [rivets('nut',WX(X,q),[(y,z) for y in np.arange(y0+.12,y1,.42) for z in(z0+.1,z1-.1)],.035,t) for X,q in((x0,-1),(x1,1))]; [rivets('nut',WY(Y,q),[(x,z) for x in np.arange(x0+.12,x1,.42) for z in(z0+.1,z1-.1)],.035,t) for Y,q in((y0,-1),(y1,1))]
# ---------------- the room
YK,YL=-205.72,-274.5; YP=(-253.72,-238.72,-223.72); KD,LD=8.8,4.42; HX=lambda z:float(np.interp(z,[-.4,0,4,8,15.5],[41.5,41.7,43.2,44.25,44.9])); DH=6.1
def shell():
    K=WY(YK,-1); L=WY(YL,1); W=[(0,15.2,44.9),(15.2,23.3,28.2),(23.3,31.8,26.1),(31.8,41,22.6)]
    for F,c in((K,KD),(L,LD)):
        for z0,z1,x in W: wallr('wall',F,-x,x,z0,z1,[(c-1.365,c+1.365,.3,.3+DH)] if z0==0 else [],sc=(8,8))
        for z0,z1,x in W:
            for q in np.arange(-math.floor(x/3)*3+1.5,x,3.):
                if abs(q-c)<2.4 and z0==0: continue
                bx('frame',*sorted((q-.04,q+.04)),*sorted((F(0,0,0)[1],F(0,0,.42)[1])),z0,z1)
    for s in(1,-1):
        for z0,z1,x in W[1:]:
            a=dict(((15.2,-262.7),(23.3,-259.3),(31.8,-267.4))).get(z0); q=15.5 if z0<20 else z0+.2; h=[(a-1.3,a+1.3,q,q+6.5)] if a else []
            if z0==23.3 and s>0: h.append((-217.8,-215.2,23.5,30.0))
            wallr('wall',WX(s*x,-s),YL,YK,z0,z1,h,sc=(8,8))
            for y in np.arange(YL+1.8,YK,3.):
                if any(b[0]-.25<y<b[1]+.25 for b in h): continue
                bx('frame',*sorted((s*x,s*(x-.32))),y-.04,y+.04,z0,z1)
        for z,x0,x1 in((23.1,26.1,28.2),(31.6,22.6,26.1),(40.6,10.,22.6)): rect('ceil',lambda u,v,d:(s*u,v,z),x0,x1,YL,YK,sc=(8,8)); bx('frame',*sorted((s*(x0-.03),s*(x0+.10))),YL,YK,z-(.03 if z<24 else .55),z+.5)
        # ship's side with frames and two stringers, G deck above the wings
        zs=[-.3,2,4,6,8,11,15.0]; ys=np.linspace(YL,YK,9); [quad('side',[(s*HX(a),c,a),(s*HX(a),d,a),(s*HX(b),d,b),(s*HX(b),c,b)],[(c/8,a/8),(d/8,a/8),(d/8,b/8),(c/8,b/8)]) for a,b in zip(zs,zs[1:]) for c,d in zip(ys,ys[1:])]
        for y in np.arange(YL+1.5,YK,3.): F=lambda x,z,d,y=y:(s*x,y+d,z); ext('frame',[(HX(z)+.02,z) for z in(-.3,4,8,15)]+[(HX(z)-(.55 if z<14 else 1.5),z) for z in(15,13.2,8,4,-.3)],F,-.035,.035); ext('frame',[(HX(z)-.55,z) for z in(-.3,4,8,13.2)]+[(HX(z)-.60,z) for z in(13.2,8,4,-.3)],F,-.14,.10)
        for z in(4.,8.5): x=HX(z); ext('frame',[(x,z),(x-1.25,z-.35),(x-1.25,z-.27),(x,z+.08)],lambda a,b,d:(s*a,d,b),YL,YK)
        if s>0: rect('ceil',lambda u,v,d:(u,v,15.0),28.2,44.9,YL,YK,sc=(8,8))
        else: rect('ceil',lambda u,v,d:(-u,v,15.0),28.2,44.9,-237.7,YK,sc=(8,8))
        for y in np.arange(YL+1.5,YK,3.):
            if s<0 and y<-237.7: continue
            bx('frame',*sorted((s*28.2,s*44.8)),y-.035,y+.035,14.25,15.0); bx('frame',*sorted((s*28.2,s*44.8)),y-.16,y+.08,14.2,14.26)
        bx('frame',*sorted((s*28.2,s*28.32)),YL,YK,13.9,15.5)
    rect('ceil',lambda u,v,d:(u,v,40.6),-10,10,YL,-229,sc=(8,8))
    for y in np.arange(YL+1.5,YK,3.):   # channel beams of D Deck
        for a,b in([(-22.6,22.6)] if y<-229 else [(-22.6,-10),(10,22.6)]): bx('frame',a,b,y-.035,y+.035,39.85,40.6); bx('frame',a,b,y-.17,y+.08,39.8,39.86)
    for x in(-16.9,0.,16.9): bx('frame',x-.04,x+.04,YL,YK if x else -229.,38.75,39.8); bx('frame',x-.36,x+.36,YL,YK if x else -229.,38.7,38.78)
    # refrigerating flat on the port side at orlop level, with the doors of the brine pump room
    x=-28.7; O=WY(-237.7,1); D=[(-35.93-1.3,-35.93+1.3,8.0,14.5),(-30.95-1.3,-30.95+1.3,8.0,14.5)]
    wallr('wall',WX(x,1),YL,-237.7,8.0,15.2,sc=(8,8)); wallr('wall',O,-44.7,x,8.0,15.2,D,sc=(8,8)); rect('ceil',lambda u,v,d:(u,v,7.6),-44.4,x,YL,-237.7,sc=(8,8)); bx('frame',x-.02,x+.1,YL,-237.7,7.0,8.1); bx('frame',-44.3,x,-237.72,-237.6,7.0,8.1)
    for y in np.arange(YL+1.5,-238,3.): bx('frame',-44.3,x,y-.035,y+.035,7.05,7.6)
    for d in D: steeldoor(O,*d,'orlop',-1)
    for s in(1,-1):   # doors of the casing: stores and workshop on G Deck, F Deck, and the emergency door on E Deck
        for x,y,z,to in((28.2,-262.7,15.5,'deckG'),(26.1,-259.3,23.5,'deckF'),(22.6,-267.4,32.,'deckE'))+(((26.1,-216.5,23.5,'deckF'),) if s>0 else ()): steeldoor(WX(s*x,-s),y-1.3,y+1.3,z,z+6.5,to,-s)
    # floor plates, open over the cranks
    H=[]
    for s in(1,-1):
        X=lambda a,b:sorted((s*(CX+a),s*(CX+b))); H+=[(*X(-9.05,9.05),-271.4,-208.6),(*X(-5.7,5.7),-273.7,-271.4)]
        for a,b,o in[(-260.05,-255.55,4.9),(-244.45,-235.35,4.9),(-224.25,-219.65,4.9)]+[(y-2.98,y+2.98,5.5) for y in CY.values()]:
            for q in(1,-1):
                u=X(q*o,q*9.05); chequer(*u,a,b,0.); e=s*(CX+q*o); bx('gfrm',e-.03,e+.03,a,b,-.3,.012); guard([(s*(CX+q*(o+.12)),a+.12),(s*(CX+q*(o+.12)),b-.12)],0.)
        for q in(1,-1): e=s*(CX+q*9.05); bx('gfrm',e-.03,e+.03,-271.4,-208.6,-.3,.0)
        guard([(s*11.1,-271.6),(s*11.1,-274.4)],0.); guard([(s*24.7,-271.6),(s*24.7,-274.4)],0.); guard([(s*8.3,-208.2),(s*25.5,-208.2)],0.)
        bx('gfrm',*X(-5.7,5.7),-273.73,-273.67,-.3,0.)
    chequer(-41.75,41.75,YL,YK,0.,H)
    for c,F,q in((KD,K,-3.35),(LD,L,-3.35)):
        wtdoor(F,c,.3); g=unit(V(*F(0,0,1))-V(*F(0,0,0))); pad('dkpump',rr(c+q-.26,c+q+.26,8.55,9.15,.05),F,0,.26,.03); turn('brass',[(.36,.10),(.37,.14),(.34,.24),(.22,.33),(.06,.36),(.05,.40),(0,.41)],F(c+q,8.2,0),g,20); pipe('galv',[F(c+q,9.1,.13),F(c+q,15.1,.13)],.05,6)     # electric bell that rings before the door drops (p. 26)
    portal(K,KD-1.365,KD+1.365,DH,'boiler1',.3); portal(L,LD-1.365,LD+1.365,DH,'turbine',.3)
    for s in(1,-1):   # glands of the shafts and flanges of the exhaust pipes on the after bulkhead
        turn('cast',[(2.6,0),(2.6,.18),(1.9,.2),(1.9,.45),(1.7,.5),(1.7,.75),(1.14,.75)],(s*CX,YL,ZS),(0,1,0),28); ringof('nut',(s*CX,YL+.18,ZS),(0,1,0),2.25,14,.09); turn('pflange',[(3.1,0),(3.1,.35),(2.62,.35)],(s*7.65,YL,22.85),(0,1,0),34); ringof('nut',(s*7.65,YL+.35,22.85),(0,1,0),2.88,22,.09,stud=False)
def steeldoor(F,a,b,c,e,to,turn_=1):
    """opening of a riveted steel door: lining, frame, and the leaf (a repeated shape that swings outwards)"""
    k=CID[0]; jamb('frame',F,a,b,c,e,0,-.4,True); frame('frame',F,a,b,c,e,[(-.24,.0),(-.24,.06),(.0,.06),(.0,.0)]); p,q=V(*F(a,c,-.25)),V(*F(b,c,-.25)); d=q-p; g=math.degrees(math.atan2(d[1],d[0])); (swing('sdoor',float(p[0]),float(p[1]),c,g,b-a,turn_),portal(F,a,b,e-c,to,c)) if to else (INST.setdefault('sdoor',[]).append((float(p[0]),float(p[1]),c,g)),rect('dark',F,a,b,c,e,-.42)); bx('steel',*sorted((F(a,0,0)[0],F(b,0,-.4)[0])),*sorted((F(a,0,0)[1],F(b,0,-.4)[1])),c-.02,c+.012)
def doorleaf(w=2.6,h=6.5):
    """hinge on the z axis, running along +x when shut"""
    bx('frame',.03,w-.03,-.05,.05,.05,h-.04)
    for s in(1,-1):
        for z in(.55,h/2,h-.55): pad('frame',rr(.10,w-.10,z-.09,z+.09,.02,2)[::s],lambda u,v,d:(u,s*(.052+d),v),0,.035,.014); [turn('frame',[(.045,0),(.03,.03),(0,.035)],(x,s*.085,z),(0,s,0),6) for x in np.arange(.3,w-.1,.4)]
        turn('brass',[(.12,0),(.12,.03),(.05,.05),(.05,.2),(0,.2)],(w-.35,s*.05,2.95),(0,s,0),10); pipe('brass',[(w-.32,s*.2,2.95),(w-.85,s*.2,2.95)],[.045,.035],7)
        for z in(1.15,h-1.15): pipe('steel',[(w-.28,s*.04,z),(w-.28,s*.2,z),(w-.62,s*.2,z-.12)],.035,5)
    for z in(.9,h-.9): turn('steel',[(.06,-.2),(.06,.2)],(.0,0,z),seg=8)
def uptop():
    """light and air shaft from D Deck to the skylight, with the engineers' stair up its sides"""
    Y0,Y1=-229.0,-204.6; T=88.; X=8.45; G=grating
    D=(-228.6,-226.0,79.2,85.7)     # the way out: through the port tank room beside the shaft, whose own doors to the deck are on the 1911 Boat Deck plan
    for s in(1,-1): wallr('wall',WX(s*10,-s),Y0,Y1,40.6,T,[D] if s<0 else [],sc=(8,8)); [bx('frame',*sorted((s*10,s*9.7)),y-.04,y+.04,41,z) for y in np.arange(Y0+1.5,Y1,3.) for z in [78.8 if s<0 and D[0]-.3<y<D[1]+.3 else T]]
    wallr('wall',WY(Y1,-1),-10,10,40.6,T,sc=(8,8)); wallr('wall',WY(Y0,1),-10,10,40.6,T,sc=(8,8)); rect('ceil',lambda u,v,d:(u,v,41.0),-10,10,YK,Y1,sc=(8,8)); [bx('frame',x-.04,x+.04,*sorted((q,q-k*.3)),41,T) for q,k in((Y1,1),(Y0,-1)) for x in np.arange(-9,9.1,3.)]
    # skylight: two glazed slopes over the hatch
    a,b,c,d=-7.,7.,-223.,-206.; [rect('ceil',lambda u,v,w:(u,v,T),*q,sc=(8,8)) for q in((-10,a,Y0,Y1),(b,10,Y0,Y1),(a,b,Y0,c),(a,b,d,Y1))]
    for s in(1,-1):
        P=lambda u,v,w=0:(s*(7.-u),v,T+1.6+u*.42+w); quad('skyg',[P(0,c),P(0,d),P(7,d),P(7,c)],[(0,0),(1,0),(1,1),(0,1)]); [ext('frame',[(0,-.02),(7,-.02),(7,-.3),(0,-.3)],lambda u,w,e,y=y:(P(u,y+e,w)),-.05,.05) for y in np.linspace(c,d,9)]
        bx('frame',*sorted((s*7,s*7.1)),c,d,T-.4,T+1.7)
    for y in(c,d): ext('frame',[(-7.1,T-.4),(7.1,T-.4),(7.1,T+1.6),(0,T+4.6),(-7.1,T+1.6)],lambda u,w,e:(u,y+e,w),-.05,.05)
    bx('frame',-.12,.12,c,d,T+4.1,T+4.5); [bx('steel',-7,7,y-.04,y+.04,T+1.5,T+1.58) for y in(-218.,-211.)]
    lamp(0,-214.5,T+1.2,5200,(.86,.93,1.),13.,'AREA',h=16.,to=(0,-214.5,0))
    # stairs
    ladder((-X,-219.0),(0,-1),7.6,30.1,41.); G(-9.95,9.95,Y0+.05,-226.6,41.,'x'); guard([(-X+1.15,-226.62),(X-1.15,-226.62)],41.)
    ladder((X,-226.6),(0,1),7.5,41.,51.5); G(X-1.3,9.95,-219.1,-216.9,51.5); guard([(X-1.28,-219.1),(X-1.28,-216.9)],51.5)
    ladder((X,-216.9),(0,1),6.4,51.5,60.5); G(-9.95,9.95,-210.5,-207.6,60.5,'x'); guard([(-X+1.15,-210.48),(X-1.15,-210.48)],60.5); guard([(-9.9,-207.62),(9.9,-207.62)],60.5)
    ladder((-X,-210.5),(0,-1),6.4,60.5,69.5); G(-9.95,-X+1.3,-219.1,-216.9,69.5); guard([(-X+1.28,-216.9),(-X+1.28,-219.1)],69.5)
    ladder((-X,-219.1),(0,-1),6.8,69.5,79.); G(-9.95,9.95,Y0+.05,-225.9,79.,'x'); guard([(-X+1.15,-225.92),(9.9,-225.92)],79.)
    steeldoor(WX(-10,1),*D,None)
def pillars():
    """three centreline pillars from the floor to D Deck with a girder half way, and one in each wing under G Deck (Fig. 53, Plates VII and VIII)"""
    c=lambda x,y,r,z0,z1:turn('frame',[(r+.32,0),(r+.32,.12),(r+.05,.2),(r,.4),(r,z1-z0-.4),(r+.05,z1-z0-.2),(r+.32,z1-z0-.12),(r+.32,z1-z0)],(x,y,z0),seg=20)
    for y in YP:
        c(0,y,.52,0,20.55); c(0,y,.46,22.1,38.7); [ringof('nut',(0,y,z),(0,0,1),.68,8,.06,.07,stud=False) for z in(.12,22.22)]
        for s in(1,-1):
            c(s*28.45,y,.52,0,14.2); ringof('nut',(s*28.45,y,.12),(0,0,1),.68,8,.06,.07,stud=False)
        # cross girder just aft of the pillars, between the engines, with bracket plates
        bx('frame',-9.0,9.0,y-1.15,y-1.05,18.75,20.5); [bx('frame',-9.0,9.0,y-1.35,y-.85,z,z+.08) for z in(18.7,20.45)]; [ext('frame',[(.5,18.7),(3.2,18.7),(.5,16.4)],lambda u,v,d,s=s:(s*u,y-.9+d,v),-.05,.05) for s in(1,-1) if s>0 or y!=YP[0]]     # none over the foot of the ladder
    bx('frame',-.05,.05,YL,-233.6,20.6,21.95); [bx('frame',-.42,.42,YL,-233.6,z,z+.08) for z in(20.55,21.9)]
def vladder(p,z0,z1,n,w=1.45):
    """upright ladder at p with its back towards n"""
    n=unit((*n,0.)); e=V(-n[1],n[0],0); P=lambda u,d,z:V(*p,0)+e*u+n*d+V(0,0,z)
    for q in(1,-1): ext('lad',R(-.14,.14,z0,z1+3.2),lambda d,z,b,q=q:P(q*w/2+b,d,z),-.03,.03)
    for z in np.arange(z0+1.,z1+.05,1.): pipe('rail',[P(-w/2,0,z),P(w/2,0,z)],.05,6,cap=False)
def floors():
    """gratings and ladders. Heights and places along the ship off Plate VII; how far each lies from the centreline is worked out from what is free"""
    Z=11.7; G=grating
    # from the plates to the middle gratings, on the centreline between the pillars
    ladder((0,-226.4),(0,-1),8.0,0.,Z); ladder((0,-242.4),(0,-1),8.0,0.,Z)
    G(-2.4,2.4,-237.9,-234.4,Z,'x'); G(-2.4,2.4,-257.0,-250.4,Z,'x',[(-.8,.8,-254.5,-252.95)])
    for s in(1,-1):
        X=lambda a,b:sorted((s*a,s*b)); g=lambda P,z,**k:guard([(s*x,y) for x,y in P],z,**k); st=[-261.6,-246.0,-218.2]; bk=lambda x,y0,y1,z,cut:[g([(x,a),(x,b)],z) for a,b in cut]
        G(*X(2.4,5.1),-271.4,-208.9,Z); G(*X(5.1,24.3),-257.2,-254.7,Z,'x'); G(*X(5.1,24.3),-226.7,-224.4,Z,'x'); G(*X(24.3,27.3),-257.2,-246.6,Z); G(*X(24.3,27.3),-241.4,-208.9,Z)
        # rails: the open well, the outer edge of the gallery, the passages through the engines
        g([(1.2,-234.42),(2.42,-234.42),(2.42,-211.7)],Z); g([(1.2,-250.42),(2.42,-250.42),(2.42,-237.92)],Z); g([(2.42,-257.02),(2.42,-268.28)],Z); s>0 and [guard([(-2.4,y),(2.4,y)],Z) for y in(-237.92,-268.28)]; g([(-.8,-257.0),(2.42,-257.0)] if s>0 else [(3.05,-257.0),(3.06,-257.0)],Z)
        E=[(-268.3,-262.7),(-260.5,-257.2),(-254.7,-247.1),(-244.9,-226.7),(-224.4,-219.3),(-217.1,-211.7)]; bk(5.12,0,0,Z,E)
        for y in(-257.2,-254.7,-226.7,-224.4): g([(5.15,y),(24.25,y)],Z)
        bk(24.32,0,0,Z,[(-254.7,-246.6),(-241.4,-226.7),(-224.4,-211.7)]); bk(27.28,0,0,Z,[(-256.9,-246.6),(-241.4,-208.95)]); g([(24.32,-241.4),(27.28,-241.4)],Z); g([(24.32,-257.2),(25.0,-257.2)],Z); g([(24.32,-246.62),(24.7,-246.62)],Z)
        # small platforms beside the crossheads, three steps up
        for y in st:
            ladder((s*5.12,y),(s,0),2.2,Z,14.6,w=2.0); G(*X(7.3,9.6),y-1.1,y+1.1,14.6,'x'); g([(7.4,y-1.1),(9.58,y-1.1),(9.58,y+1.1),(7.4,y+1.1)],14.6)
        # wing ladder, and the way up to F Deck by two flights
        ladder((s*25.9,-238.4),(0,-1),8.2,0.,Z); GL=15.5; ladder((s*26.1,-256.9),(0,-1),2.8,Z,GL,w=2.0); G(*X(24.2,28.17),-264.5,-259.7,GL); g([(28.1,-264.48),(26.05,-264.48)],GL); g([(24.22,-264.48),(24.22,-259.72),(25.0,-259.72)],GL); g([(27.2,-259.72),(28.1,-259.72)],GL)     # G Deck; Plate VII has this landing at 17.3, where the deck lies about 2 ft higher against the engines
        ladder((s*25.1,-264.5),(0,-1),5.7,GL,23.5,w=1.75); F=23.5; G(*X(22.2,26.05),-274.4,-270.2,F,'x'); G(*X(22.2,24.15),-270.2,-263.9,F); G(*X(22.2,26.05),-263.9,-257.7,F,'x'); g([(24.17,-270.2),(24.17,-263.9),(26.0,-263.9)],F); g([(22.22,-270.2),(22.22,-257.72),(26.0,-257.72)],F); g([(22.22,-274.35),(22.22,-270.2)],F)
        # upper gratings over the exhaust pipes and round the cylinder tops
        U=30.1; G(*X(8.4,11.7),-270.4,-210.9,U,holes=[(*X(8.4,9.55),-226.6,-219.0)] if 0 else ()); G(*X(11.7,22.3),-209.1,-206.0,U,'x'); g([(11.72,-270.4),(11.72,-209.1),(22.28,-209.1)],U); g([(8.38,-270.4),(8.38,-238.0)],U); g([(8.38,-235.3),(8.38,-227.1 if s<0 else -210.9)],U); g([(22.28,-209.1),(22.28,-206.05)],U)
        bx('tread',*X(17.9,18.95),-274.3,-270.45,30.98,31.05); bx('lad',*X(18.9,18.95),-274.3,-270.45,30.1,31.98); bx('lad',*X(17.9,17.95),-274.3,-270.45,30.1,30.98); G(*X(18.95,22.5),-274.3,-270.4,32.,'x',edges='xXy'); G(*X(20.2,22.5),-270.4,-265.9,32.); g([(12.6,-270.42),(17.9,-270.42)],U); g([(18.95,-270.42),(20.18,-270.42),(20.18,-265.92),(22.45,-265.92)],32.)
    G(-24.3,24.3,-271.4,-268.3,Z,'x',[(2.4,5.1,-271.4,-268.3),(-5.1,-2.4,-271.4,-268.3)],edges='yY'); [G(*sorted((s*24.3,s*27.3)),-271.4,-268.3,Z) for s in(1,-1)]; guard([(-27.28,-268.3),(-27.28,-271.38),(27.28,-271.38),(27.28,-268.3)],Z); [guard([(s*5.15,-268.3),(s*27.28,-268.3)],Z) for s in(1,-1)]
    G(-24.3,24.3,-211.7,-208.9,Z,'x',[(2.4,5.1,-211.7,-208.9),(-5.1,-2.4,-211.7,-208.9)],edges='yY'); guard([(-24.3,-208.92),(24.3,-208.92)],Z); guard([(-2.4,-211.72),(2.4,-211.72)],Z); [guard([(s*5.15,-211.72),(s*24.3,-211.72)],Z) for s in(1,-1)]; [guard([(s*24.35,-208.92),(s*27.28,-208.92)],Z) for s in(1,-1)]
    # up beside the after pillar to the landing on the centre girder, on to the upper gratings
    ladder((-1.95,-255.45),(0,-1),7.7,Z,22.1); G(-3.3,3.3,-265.2,-233.6,22.1,holes=[(-3.1,-.8,-263.15,-257.3),(-.75,.75,-254.45,-253.0),(-.75,.75,-239.45,-238.0)]); guard([(3.28,-265.18),(3.28,-233.62),(-3.28,-233.62),(-3.28,-265.18),(.4,-265.18)],22.1); guard([(2.6,-265.18),(3.28,-265.18)],22.1); guard([(-.78,-263.15),(-.78,-257.28),(-3.2,-257.28)],22.1)
    ladder((1.5,-264.8),(0,-1),5.5,22.1,30.1); U=30.1; T=[(3.65,5.55,-207.85,-206.0),(-5.55,-3.65,-207.85,-206.0)]
    G(-17.9,17.9,-274.3,-270.4,U,'x'); guard([(-8.4,-270.42),(.4,-270.42)],U); guard([(2.6,-270.42),(8.4,-270.42)],U); G(-11.7,11.7,-210.9,-206.0,U,'x',T); guard([(-7.2,-210.92),(8.4,-210.92)],U); G(-8.4,-7.2,-227.1,-210.9,U,edges='xyY'); guard([(-7.22,-210.9),(-7.22,-227.08),(-8.38,-227.08)],U); G(-8.4,8.4,-238.0,-235.3,U,'x',[(-.75,.75,-239.4,-237.95)]); [guard([(-8.35,y),(8.35,y)],U) for y in(-238.02,-235.28)]
    # by the forward door on F Deck, starboard: a landing and an upright ladder
    G(22.4,26.05,-219.6,-213.8,23.5); guard([(24.0,-213.82),(22.42,-213.82),(22.42,-219.58),(26.0,-219.58)],23.5); guard([(25.7,-213.82),(26.0,-213.82)],23.5); vladder((24.85,-213.55),11.7,23.5,(0,1))
    # refrigerating flat
    G(-37.6,-28.8,-237.6,-233.2,8.0,'x'); ladder((-33.9,-227.5),(0,-1),5.7,0.,8.0); guard([(-32.75,-233.22),(-28.85,-233.22),(-28.85,-237.6)],8.); guard([(-35.05,-233.22),(-37.58,-233.22),(-37.58,-237.6)],8.)
def telegraph(x,y,k=1.,order=math.radians(154),bell=True):
    """engine telegraph on a brass pillar with a dial on each side, as on the bridge; an arrow for the order and one for the reply"""
    c=lambda r,z:(r*k,z*k); turn('brass',[c(.72,0),c(.74,.07),c(.70,.15),c(.40,.36),c(.25,.8),c(.19,1.4),c(.17,2.6),c(.20,3.6),c(.30,3.86),c(.34,3.96),c(.26,4.06)],(x,y,0),seg=22); z=4.75*k; r=.70*k
    turn('brass',[(0,-.24*k),(r*1.10,-.24*k),(r*1.14,-.20*k),(r*1.14,.20*k),(r*1.10,.24*k),(0,.24*k)],(x,y,z),(0,1,0),36)
    for s,m in((-1,'tele'),(1,'telep')):
        e,u,d=face((0,s,0)); p=V(x,y+s*.245*k,z); a=[2*PI*j/36 for j in range(36)]; KEEP.add(CID[0]); add(m,[p+(e*math.cos(t)+u*math.sin(t))*r for t in a],[tuple(range(36))],[[(.5+.5*math.cos(t),.5+.5*math.sin(t)) for t in a]]); torus('brass',p,d,r*1.03,.045*k,30,6)
        for t,mm,w in((order,'dark',.05),(order,'red',.034)): q=t if s<0 else -t; D=e*math.sin(q)+u*math.cos(q); N=np.cross(d,D); h=.03 if mm=='dark' else .045; f=lambda a_,b_,c_:p+D*b_+N*a_+d*c_; ext(mm,[(-w*k,-.2*k),(w*k,-.2*k),(w*.5*k,.44*k),(w*1.9*k,.44*k),(0,.64*k),(-w*1.9*k,.44*k),(-w*.5*k,.44*k)] if mm=='dark' else [(-w*k,-.14*k),(w*k,-.14*k),(0,.40*k)],f,0,h)
        turn('brass',[(.075*k,0),(.075*k,.07),(0,.09)],p,d,10)
    turn('brass',[(.22*k,z+.72*k),(.22*k,z+.84*k),(.12*k,z+.92*k),(.1*k,z+1.0*k)],(x,y,0),seg=14); bell and turn('brass',[(.30*k,0),(.29*k,.06*k),(.22*k,.18*k),(.08*k,.24*k),(0,.25*k)],(x,y,z+1.0*k),seg=16)
def lever(x,y,tag,s,lean=.16):
    """hand lever in a brass quadrant on a cast stand, worked towards and away from the engine"""
    pad('cast',rr(-.34,.34,-.55,.55,.08),lambda u,v,d:(x+u,y+v,d),0,.12,.03); pad('cast',[(-.42,.12),(.42,.12),(.24,1.2),(.52,2.0),(-.52,2.0),(-.24,1.2)],lambda u,v,d:(x+d,y+u,v),-.09,.09,.03)
    for q in(-.13,.13): ext('brass',[(.72*math.sin(a),1.3+.72*math.cos(a)) for a in np.linspace(-.75,.75,9)]+[(.60*math.sin(a),1.3+.60*math.cos(a)) for a in np.linspace(.75,-.75,9)],lambda u,v,d,q=q:(x+q+d,y+u,v),-.02,.02)
    f=lambda r,w=0:(x+w,y+r*math.sin(lean),1.3+r*math.cos(lean)); pipe('steel',[f(-.2),f(1.75)],[.06,.045],8); turn('brass',[(0,-.12),(.13,-.12),(.13,.12),(0,.12)],f(0),(1,0,0),12); d=V(*f(1))-V(*f(0)); turn('wood',[(0,0),(.055,0),(.08,.12),(.075,.34),(.05,.44),(0,.45)],f(1.75),d,10); pipe('steel',[f(1.05,.09),f(1.85,.09)],.02,5)
    plaque((x-s*.42,y,.72),(-s,0,0),.72,.22,TAG(tag))
def platform():
    """the starting platform: floor plates between the two engines at the forward end"""
    # gauge board hung between the galleries, facing aft
    y=-224.95; B=lambda u,v,d:(u,y-d,8.35+v); pad('board',rr(-3.35,3.35,-1.12,1.12,.12),B,-.16,0,.04); ring('brass',B,rr(-3.35,3.35,-1.12,1.12,.12)[::1],[(-.03,-.05),(-.03,.05),(.09,.05),(.11,.0)])
    A=(0,-1,0); D=lambda x,z,r,i:dial(B(x,z,.02),A,r,i)
    D(0,.36,.50,7); D(0,-.66,.33,4)
    for s in(-1,1):
        for x,z,r,i in((.98,.42,.36,0),(1.86,.42,.36,1),(2.74,.42,.36,2),(.98,-.46,.36,3),(1.86,-.46,.36,15),(2.74,-.46,.36,9)): D(s*x,z,r,i)
        plaque(B(s*1.86,.96,0),A,.86,.17,PORT_ if s<0 else STBD_)
        pipe('steel',[(s*2.9,y+.08,9.4),(s*2.9,y+.08,11.5)],.05,6); pipe('steel',[(s*.75,y+.08,9.4),(s*.75,y+.08,11.5)],.05,6)
        for k,x in enumerate((.98,1.86,2.74)):   # copper pipes behind the board, one to each gauge
            for j,z,q in((0,8.77,0.),(1,7.89,.17)): turn('brass',[(.10,0),(.10,.08),(.06,.10),(.06,.17)],(s*(x+q),y+.16,z),(0,1,0),8); pipe('copper',[(s*(x+q),y+.3,z),(s*(x+q),y+.42,z),(s*(x+q),y+.42,9.72+k*.12+j*.36),(s*(3.55+k*.13+j*.42),y+.42,9.72+k*.12+j*.36),(s*(3.55+k*.13+j*.42),y+.42,11.4)],.028,5,bend=.15,nb=2,cap=False)
        bx('board',*sorted((s*3.2,s*2.9)),y+.16,y+.24,7.35,9.35); bx('brass',*sorted((s*3.05,s*.35)),y+.40,y+.46,9.5,9.56)
        # revolution counters under the board, main and emergency telegraphs
        pad('dkpump',rr(-.55,.55,-.27,.27,.06),lambda u,v,d:(s*1.95+u,y-d,6.92+v),-.2,.05,.03); e=B(s*1.95,-1.43,.055); quad('dial',[(e[0]-.46,e[1],e[2]-.12),(e[0]+.46,e[1],e[2]-.12),(e[0]+.46,e[1],e[2]+.15),(e[0]-.46,e[1],e[2]+.15)],[((3+.03)/4,1-(2+.70)/4),((3+.97)/4,1-(2+.70)/4),((3+.97)/4,1-(2+.18)/4),((3+.03)/4,1-(2+.18)/4)]); KEEP.add(CID[0]-1)
        for x,k in((1.95,1.),(3.85,.82)):
            telegraph(s*x,-222.3,k); pipe('brass',[(s*x,-222.3,5.9*k),(s*x,-222.3,10.9),(s*(.52+.12*(k<1)),-222.3,10.9),(s*(.52+.12*(k<1)),-223.2,10.9),(s*(.62+.12*(k<1)),-223.4,20.2)],.035,6,bend=.2,nb=2,cap=False)
        # levers by the reversing engine, wheel for the main stop valve with its shaft going up
        lever(s*4.55,-229.3,1,s); lever(s*4.55,-231.1,2,s,-.2); plaque((s*6.95,-230.63+.0,4.42),(0,1,0),.86,.2,TAG(3)); plaque((s*6.9,-230.68,2.2),(0,1,0),1.5,.54,BROWN)
        x=5.75; pad('cast',rr(-.45,.45,-.5,.5,.08),lambda u,v,d:(s*x+u,-217.0+v,d),0,.14,.03); pad('cast',[(-.36,.14),(.36,.14),(.2,2.6),(.26,3.9),(-.26,3.9),(-.2,2.6)],lambda u,v,d:(s*x+d,-217.0+u,v),-.2,.2,.04); handwheel('steel',(s*(x-.42),-217.0,3.4),(-s,0,0),.95,6); pipe('steel',[(s*(x-.6),-217.0,3.4),(s*(x+.2),-217.0,3.4)],.07,8); plaque((s*(x-.22),-217.0,1.6),(-s,0,0),.62,.2,TAG(0))
        pipe('steel',[(s*x,-217.0,3.9),(s*x,-217.0,21.3)],.07,8,cap=False); pad('cast',rr(-.28,.28,-.28,.28,.08),lambda u,v,d:(s*x+u,-217.0+v,d),21.2,21.75,.05); pipe('steel',[(s*x,-217.0,21.5),(s*x,-209.0,21.5)],.07,8,cap=False); pad('cast',rr(-.26,.26,-.26,.26,.08),lambda u,v,d:(s*x+u,-208.9+v,d),21.25,21.75,.05); pipe('steel',[(s*x,-208.9,21.6),(s*x,-208.9,27.8),(s*7.9,-208.6,27.8)],.07,8,bend=.3,nb=3,cap=False)
    # boiler room telegraph and Kilroy's regulator on the forward side of the pillar, facing the forward bulkhead
    y=-222.95; pad('frame',rr(-1.95,1.95,5.0,7.35,.08),lambda u,v,d:(u,y-.12+d,v),0,.06,.02)
    F=lambda u,v,d:(1.05-u,y+d,6.25+v)     # u to the reader's right
    pad('pale',rr(-.52,.52,-1.02,1.02,.08),F,0,.42,.04); pad('pale',rr(-.40,.40,-1.42,-1.05,.05),F,0,.36,.03); plaque(F(0,-1.24,.36),(0,1,0),.70,.09,BRT)
    for k in range(4):
        z=.74-k*.46; pad('pale',rr(-.44,.14,z-.18,z+.18,.05),F,.42,.52,.03); y0=8+k*190; plaque(F(-.15,z,.515),(0,1,0),.46,.25,(1544,y0,2040,y0+176),'litp' if k==3 else 'plates',t=.012); plaque(F(.32,z,.425),(0,1,0),.24,.10,(8+k*128,392,124+k*128,452),t=.012); [turn('brass',[(.05,0),(.05,.05),(0,.06)],F(a,z+b,.515),(0,1,0),6) for a in(-.40,.10) for b in(-.15,.15)]
    [turn('dkpump',[(.10,0),(.10,-.22),(.07,-.24),(.07,-.34)],F(x,-1.42,.18),(0,0,1),8) for x in(-.18,.18)]
    F=lambda u,v,d:(-1.05-u,y+d,6.25+v); pad('pale',rr(-.55,.55,-.88,.88,.04),F,0,.40,.03); plaque(F(0,0,.40),(0,1,0),1.06,1.62,KIL,t=.012); a=math.radians(24); ext('dark',[(-.028,-.08),(.028,-.08),(.016,.52),(-.016,.52)],lambda u,v,d:F(u*math.cos(a)+v*math.sin(a),-.045+v*math.cos(a)-u*math.sin(a),.42+d),0,.025); turn('brass',[(.05,0),(.05,.05),(0,.06)],F(0,-.045,.42),(0,1,0),10); [turn('dkpump',[(.09,0),(.09,-.2),(.06,-.22),(.06,-.32)],F(x,-.88,.18),(0,0,1),8) for x in(-.15,.15)]
    # three loud speaking telephones in a row on the forward bulkhead, and the desk for the log
    for x in(-3.4,-2.0,-.6):
        P=lambda u,v,d,x=x:(x-u,YK-d,5.0+v); G_=(0,-1,0); pad('wood',rr(-.42,.42,-.85,.85,.05),P,.36,.46,.02); pad('dkpump',rr(-.26,.26,-.1,.5,.06),P,.46,.74,.04); turn('brass',[(.05,.0),(.07,.12),(.14,.24),(.30,.32),(.31,.34),(.28,.33),(.12,.26),(.0,.2)],P(0,.22,.74),G_,16); turn('brass',[(.16,0),(.16,.07),(.12,.1),(0,.1)],P(0,.64,.46),G_,12); [pipe('dkpump',[P(q*.2,0,.6),P(q*.34,-.25,.66),P(q*.34,-.6,.6)],.035,5,bend=.12,nb=3) for q in(1,-1)]; [turn('brass',[(.10,0),(.10,.12),(.05,.16),(0,.16)],P(q*.34,-.62,.52),G_,10) for q in(1,-1)]
        bx('red' if x<-3 else 'dkpump',x-.06,x+.06,YK-.52,YK-.46,5.38,5.46)
    for q in(-3.75,-3.05,-2.35,-1.65,-.95,-.25): bx('frame',q-.03,q+.03,YK-.36,YK,4.3,5.7)
    x,y=-3.4,-212.6; pad('board',rr(-1.05,1.05,-.62,.62,.05),lambda u,v,d:(x+u,y+v,3.55+v*.22+d),0,.1,.03); [bx('board',x+a-.07,x+a+.07,y+b-.07,y+b+.07,0,3.5+b*.22) for a in(-.92,.92) for b in(-.5,.5)]; pad('board',rr(-.98,.98,-.56,.56,.03),lambda u,v,d:(x+u,y+v,d),2.75,3.3,.02)
    for q in(-1,1): ext('paper',[(0,-.34),(.58,-.34),(.58,.34),(0,.34)],lambda u,v,d,q=q:(x-.1+q*u,y+v,3.665+v*.22+.025*math.sin(u*5)+d),0,.02)
    ext('wood',[(-.012,0),(.012,0),(.012,.5),(-.012,.5)],lambda u,v,d:(x+.72+v*.12,y-.2+v+u,3.63+d+(v-.2)*.22),0,.025)
    # the two small steam cylinders on the middle pillar of Fig. 53, taken to be the engines that shift the throttle valves, and their shafts
    y=YP[1]
    for s in(1,-1):
        c=s*.98; turn('pump',[(.42,0),(.42,.12),(.30,.16),(.30,3.7),(.44,3.74),(.44,3.95)],(c,y,.35),seg=16); turn('lagst',[(.40,4.35),(.43,4.4),(.43,6.6),(.40,6.65)],(c,y,.9),seg=16); turn('pump',[(.42,6.6),(.52,6.62),(.52,6.8),(.30,7.0),(.14,7.12),(.12,7.3),(0,7.3)],(c,y,.9),seg=16); pad('pump',rr(-1.2,1.2,-.5,.5,.1),lambda u,v,d:(s*1.05+u*.95,y+v,4.3+d),0,.9,.05); pad('pump',rr(-.8,.8,-.6,.6,.1),lambda u,v,d:(s*.95+u,y+v,d),0,.36,.04); pipe('steel',[(c,y,8.1),(c,y,18.6)],.075,8); pipe('copper',[(c+s*.35,y+.3,5.6),(c+s*.9,y+.3,5.6),(c+s*.9,y+.3,1.2),(c+s*.4,y+.3,1.2)],.045,6,bend=.2,nb=2)
        r=lambda u,v,d:(s*u,y+1.0+d,v); pipe('steel',[(c,y+1.0,18.3),(s*10.5,y+1.0,18.3)],.11,10); [bx('cast',*sorted((s*(q-.14),s*(q+.14))),y+.8,y+1.2,18.1,18.75) for q in(1.9,5.6,8.7)]; ext('steel',[(-.12,-1.1),(.12,-1.1),(.17,0),(0,.2),(-.17,0)],lambda u,v,d:(c+d,y+1.0+v,18.3+u),-.06,.06); ext('steel',[(-.17,0),(.17,0),(.1,1.2),(-.1,1.2)],lambda u,v,d:(s*10.4+d,y+1.0+v,18.3+u),-.06,.06); pipe('steel',[(s*10.4,y+2.15,18.3),(s*10.4,y+2.3,26.75)],.07,7)
        ext('steel',[(-.1,-.1),(.1,-.1),(.1,.1),(-.1,.1)],lambda u,v,d:(s*(10.35+d),-236.45+u,26.8+v),0,.9)
def forward():
    """heaters and trunks against the forward bulkhead (Plate VII, Figs. 53 and 66)"""
    # contact heater, high up on its bracket
    c=(0,-208.55,0); turn('pump',[(.9,40.9),(2.2,40.95),(2.75,41.3),(3.0,42.0),(3.0,42.3)],c,seg=34); turn('lagst',[(2.96,42.2),(2.98,42.25),(2.98,49.9),(2.96,50.0)],c,seg=36,sc=(4,4)); [turn('band',[(2.98,z),(3.0,z+.01),(3.0,z+.13),(2.98,z+.14)],c,seg=36) for z in(44.6,47.2)]; turn('pump',[(2.98,49.95),(3.14,49.97),(3.14,50.25),(2.98,50.3),(2.7,51.1),(1.9,51.85),(.9,52.25),(0,52.35)],c,seg=36); ringof('nut',(0,-208.55,50.25),(0,0,1),3.06,30,.05,.06,stud=False)
    for x in(-2.1,0,2.1): ext('frame',[(YK,40.9),(-211.4,40.9),(-211.4,40.0),(YK,35.6)],lambda u,v,d,x=x:(x+d,u,v),-.06,.06)
    bx('frame',-2.9,2.9,-211.6,YK,40.75,40.95)
    F=lambda u,v,d:(-2.75-d,-208.7+u,45.2+v); pad('pump',rr(-1.35,1.35,-1.5,1.5,.25),F,-.6,.55,.06); ringof('nut',F(0,0,.55),(-1,0,0),1.2,14,.06,.07,stud=False); pipe('steel',[F(.2,.3,.5),F(.2,.3,1.1),F(.2,.6,2.7)],.09,8); ball('dkpump',F(.2,.65,3.0),.52,n=8,m=14)
    turn('pump',[(1.05,0),(1.05,.25),(.85,.3),(.85,1.7)],(2.8,-208.7,48.3),(1,0,0),18); pipe('canv',[(4.4,-208.7,48.3),(5.5,-208.7,48.3),(5.5,-206.4,48.3),(5.5,-206.4,40.0)],.62,14,bend=.8,nb=4,sc=(2,4)); turn('pump',[(.3,0),(.3,.5),(.5,.55),(.5,.8),(.25,.9)],(.9,-209.3,52.0),seg=12); torus('steel',(.9,-209.3,53.1),(0,0,1),.2,.04,12,5); [torus('steel',(.9,-209.3,53.0+k*.13),(0,0,1),.19,.035,10,4) for k in range(8)]; globe((-1.2,-209.6,52.4),(0,1,0),.16,'pump')
    # surface heater on a bracket over the way through
    c=(0,0,9.75); [turn(m,p,(0,-209.4,9.75),(0,1,0),30) for m,p in(('lagst',[(1.55,-2.15),(1.58,-2.1),(1.58,2.1),(1.55,2.15)]),('band',[(1.58,-.1),(1.6,-.09),(1.6,.09),(1.58,.1)]))]
    for s in(1,-1): turn('pump',[(1.56,2.1),(1.82,2.12),(1.82,2.42),(1.55,2.45),(1.4,2.75),(.8,3.0),(0,3.08)],(0,-209.4,9.75),(0,s,0),30); ringof('nut',(0,-209.4+s*2.42,9.75),(0,s,0),1.7,20,.06,.07,stud=False)
    for x in(-1.3,1.3): ext('frame',[(YK,8.3),(-211.4,8.3),(-211.4,8.12),(YK,5.9)],lambda u,v,d,x=x:(x+d,u,v),-.05,.05)
    # fresh air trunks from the fan in the skylight, down the bulkhead to the starting platform (p. 66)
    for s in(1,-1):
        P=[(s*4.6,-206.95,87.95),(s*4.6,-206.95,10.35),(s*4.6,-216.6,10.35),(s*4.6,-218.6,9.3)]; pipe('galv',P,.82,18,bend=1.5,nb=6,cap=False,sc=(4,4)); [turn('galv',[(.82,-.06),(.92,-.05),(.92,.05),(.82,.06)],(s*4.6,-206.95,z),seg=18) for z in np.arange(14,83,6.)]; [turn('galv',[(.82,-.06),(.92,-.05),(.92,.05),(.82,.06)],(s*4.6,y,10.35),(0,1,0),18) for y in(-209.2,-213.8)]; d=unit((0,-2.0,-1.05)); turn('galv',[(.82,-.1),(1.0,.35),(1.28,.62),(1.30,.66),(1.24,.64),(.96,.36),(.78,-.1)],P[-1],d,18)
        [bx('frame',s*4.6-1.0,s*4.6+1.0,-206.2,YK,z,z+.12) for z in(18,28,38,)]
def wings():
    """pumps, heaters, filters and tanks in the wings, set out from Plate VIII (scan 326); a few stand a foot or so off the plan so that people can pass"""
    rep('pfeed',feedpair,[(39.6,-222.7,0,180.),(39.6,-211.2,0,180.),(-39.6,-221.8,0,0.),(-39.6,-210.1,0,0.)],solids=[(-1.3,1.6,-4.0,4.0,0,10.6),(1.5,3.5,-3.6,3.6,1.7,4.4)])
    rep('phot',scaled(single,.86),[(39.8,-235.2,0,180.),(39.8,-229.4,0,180.),(-39.8,-234.4,0,0.),(-39.8,-228.8,0,0.)],solids=[(-1.1,1.2,-1.1,1.1,0,9.1),(1.1,2.3,-.82,.82,0,3.9)])
    rep('pdup',duplex,[(31.0,-268.5,0,180.),(-30.3,-234.7,0,0.),(-30.3,-220.7,0,0.),(31.0,-259.5,0,180.),(39.1,-268.5,0,180.),(39.1,-259.5,0,180.),(30.6,-250.6,0,180.),(32.1,-239.1,0,180.)],solids=[(-1.0,1.05,-2.1,2.85,0,7.0)])
    rep('psml',scaled(duplex,.75),[(35.6,-240.9,0,180.),(-39.9,-255.2,0,0.)],solids=[(-.75,.8,-1.6,2.1,0,5.3)])
    rep('poil',scaled(single,.55),[(30.6,-227.0,0,180.),(30.6,-223.9,0,180.),(30.6,-220.8,0,180.)],solids=[(-.72,1.45,-.75,.75,0,5.8)])
    rep('pfil',filt,[(-33.0,-209.0,0,0.),(-30.0,-209.0,0,0.),(30.2,-209.0,0,0.),(33.2,-209.0,0,0.)],solids=[(-1.44,1.44,-3.0,3.1,0,5.9)])
    rep('phall',hall,[(-33.8,-264.1,0,0.),(-34.1,-247.3,0,0.)],far=False,solids=[(-3.5,3.5,-7.1,6.0,0,5.6),(-3.0,2.9,6.0,7.2,0,4.9)])
    rep('pcon',auxcond,[(39.6,-244.4,0,0.)],far=False,solids=[(-2.7,2.7,-5.9,5.9,0,6.6)]); rep('pcir',centrifugal,[(34.7,-249.6,0,0.)],far=False,solids=[(-1.6,1.6,-1.1,4.2,0,6.0)])
    # letters on the doors of the four feed filters (Fig. 65: S.S. TITANIC and PORT or STBD.)
    for x,cx in((-33.,136),(-30.,136),(30.2,392),(33.2,392)):
        a=[2*PI*j/40 for j in range(40)]; KEEP.add(CID[0]); add('plates',[(x+.96*math.cos(t),-209-2.905,2.5+.96*math.sin(t)) for t in a],[tuple(range(40))],[[((cx+122*math.cos(t))/2048,1-(880-122*math.sin(t))/1024) for t in a]])
    # hotwell tanks, riveted, with gauge glasses
    for x0,x1,y0,y1 in((-40.9,-36.6,-233.0,-230.0),(36.6,40.9,-233.9,-230.8)):
        tank('pump',x0,x1,y0,y1,.3,5.2); s=1 if x0>0 else -1; q=x0 if s>0 else x1; y=(y0+y1)/2; [bx('pump',*sorted((x0+.1,x1-.1)),y0+.1+k*(y1-y0-.5),y0+.4+k*(y1-y0-.5),0,.3) for k in(0,1)]; pipe('bulbg',[(q-s*.18,y,1.6),(q-s*.18,y,4.4)],.035,6); [turn('brass',[(.07,-.12),(.07,.12)],(q-s*.18,y,z),(0,0,1),8) for z in(1.55,4.45)]; [pipe('brass',[(q,y,z),(q-s*.18,y,z)],.045,6) for z in(1.55,4.45)]; pipe('canv',[(x1-.9 if s>0 else x0+.9,y,5.2),(x1-.9 if s>0 else x0+.9,y,12.9)],.24,10,cap=False)
    # overhead mains, lagged in canvas, with branches to the pumps
    for s in(1,-1):
        y1=YK-.05; y0=YL+.05 if s>0 else -230.2; x=s*34.9; s<0 and [pipe(m,[(q,y0,z),(q,y0-.01,z),(q,y0-r*1.6,z),(q,y0-r*1.6,15.0)],r,n,bend=r*1.5,nb=4,cap=False,sc=(2,4)) for m,q,z,r,n in(('canv',x,12.75,.42,14),('canv',s*33.4,13.1,.24,10),('copper',s*32.6,13.25,.13,8))]     # they rise through G Deck short of the ladder there
        pipe('canv',[(x,y0,12.75),(x,y1,12.75)],.42,14,cap=False,sc=(2,4)); pipe('canv',[(s*33.4,y0,13.1),(s*33.4,y1,13.1)],.24,10,cap=False,sc=(2,4)); pipe('copper',[(s*32.6,y0,13.25),(s*32.6,y1,13.25)],.13,8,cap=False)
        [flange('pflange',(x,y,12.75),(0,1,0),.42,.68,.09,8,seg=18) for y in np.arange(-268 if s>0 else -226,-207,12.)]
        for y in np.arange(y0+3,y1-2,6.): bx('frame',*sorted((s*32.3,s*35.6)),y-.05,y+.05,13.42,13.5); [bx('frame',*sorted((s*(q-.03),s*(q+.03))),y-.05,y+.05,12.3 if q in(34.4,35.4) else 12.9,14.25) for q in(32.35,34.4,35.4)]
        for y in((-222.7,-211.2) if s>0 else(-221.8,-210.1)): pipe('canv',[(x,y,12.75),(s*38.26,y,12.75),(s*38.26,y,11.3)],.2,10,bend=.45,nb=4,cap=False); globe((s*36.6,y,12.75),(s,0,0),.17,'cast',up=(0,0,-1.),wheel='brass')
        for y in((-235.2,-229.4) if s>0 else(-234.4,-228.8)): pipe('canv',[(s*33.4,-228.8 if s<0 else y,13.1),(s*38.65,-228.8 if s<0 else y,13.1),(s*38.65,y,13.1),(s*38.65,y,8.2),(s*38.65,y,7.2)] if y<-230 and s<0 else [(s*33.4,y,13.1),(s*38.65,y,13.1),(s*38.65,y,8.2),(s*38.65,y,7.2)],.13,8,bend=.35,nb=3,cap=False)
        for y in(-209.85,-207.95): pipe('pump',[(s*34.15,y,4.2),(s*35.3,y,4.2),(s*35.3,y,.0)],.34,12,bend=.5,nb=4,cap=False); disc('gfrm',(s*35.3,y,0),(0,0,1),.62,.05,16)
    for y in(-268.5,-259.5): pipe('copper',[(32.6,y,13.25),(31.5,y,13.25),(30.45,y,12.9),(30.45,y,5.95)],.1,7,bend=.3,nb=3,cap=False); pipe('copper',[(34.9,y,12.75),(38.55,y,12.75),(38.55,y,5.95)],.1,7,bend=.3,nb=3,cap=False)
    pipe('copper',[(32.6,-250.6,13.25),(30.05,-250.6,13.25),(30.05,-250.6,5.95)],.1,7,bend=.3,nb=3,cap=False)
    # auxiliary condenser: exhaust in from above, circulating water from the pump and out through the ship's side
    pipe('canv',[(39.6,-244.4,6.7),(39.6,-244.4,14.9)],.95,18,cap=False,sc=(2,4)); flange('pflange',(39.6,-244.4,6.75),(0,0,1),.95,1.4,.14,12,seg=24); pipe('pump',[(34.7,-250.75,2.35),(34.7,-251.9,2.35),(37.2,-251.9,2.35),(39.6,-251.9,2.7),(39.6,-250.35,3.2)],.62,16,bend=.8,nb=4,cap=False); pipe('pump',[(39.6,-238.4,3.6),(39.6,-237.4,3.6),(39.6,-237.4,5.6),(43.2,-237.4,5.6)],.6,16,bend=.7,nb=4,cap=False)
    # brine pipes of the refrigerating machines rise through the orlop flat, galvanized
    for x,y in((-33.8,-264.1),(-34.1,-247.3)):
        for dx in(1.0,2.2): pipe('galv',[(x+dx,y+5.6,3.3),(x+dx,y+5.6,7.6)],.13,8,cap=False)
        for dx in(-2.55,-1.55): pipe('copper',[(x+dx,y+6.55,5.1),(x+dx,y+6.55,7.6)],.06,6,cap=False)
        pipe('canv',[(x,y-2.75,6.35),(x,y-2.75,7.6)],.3,12,cap=False)
    for x,r in((-41.0,.16),(-40.5,.16),(-40.0,.1)): pipe('galv',[(x,YL+.05,6.75),(x,-237.8,6.75)],r,8,cap=False)
def gear():
    """electric lifting gear over each engine (p. 55): a trolley on the deck girder with its motor, chain and hook, parked between two cylinders"""
    for s in(1,-1):
        c=(s*16.9,-222.2,38.7); F=lambda u,v,d:(c[0]+d,c[1]+u,c[2]+v)
        for q in(1,-1):
            ext('dkpump',[(-1.5,.1),(1.5,.1),(1.2,-1.1),(-1.2,-1.1)],F,*sorted((q*.42,q*.48))); [turn('steel',[(0,-.05),(.30,-.05),(.30,.05),(0,.05)],F(u,.18,q*.30),(1,0,0),14) for u in(-1.0,1.0)]
        turn('dkpump',[(0,-1.0),(.45,-1.0),(.5,-.9),(.5,.9),(.45,1.0),(0,1.0)],F(0,-.95,0),(1,0,0),18); turn('dkpump',[(0,0),(.55,0),(.62,.1),(.62,.95),(.5,1.1),(0,1.12)],F(0,-.95,1.0),(1,0,0),18); turn('cast',[(0,0),(.7,0),(.7,.32),(0,.34)],F(0,-.95,-1.34),(1,0,0),20)
        for q in(-.18,.18): pipe('steel',[F(0,-1.4,q),F(0,-3.3,q)],.045,6)
        pad('red',[(-.4,-3.1),(.4,-3.1),(.32,-3.9),(-.32,-3.9)],F,-.16,.16,.04); turn('steel',[(0,-.2),(.24,-.2),(.24,.2),(0,.2)],F(0,-3.4,0),(1,0,0),12); pipe('steel',[F(0,-3.9,0),F(0,-4.2,0),F(.26,-4.45,0),F(.26,-4.8,0),F(0,-5.05,0),F(-.28,-4.85,0),F(-.3,-4.62,0)],[.09,.09,.10,.11,.11,.09,.05],8)
        # hand chain down to the gratings
        for q in(-.12,.12): pipe('steel',[F(1.7,-.9,q),F(1.7,-5.6,q)],.022,4)
        turn('cast',[(.30,-.07),(.38,-.07),(.38,.07),(.30,.07)],F(1.7,-.9,0),(1,0,0),14); pipe('steel',[F(1.7,-.9,0),F(1.0,-.9,0)],.05,6)
def lights():
    """electric lamps in well glasses at every level; places are guesses"""
    h=hang; w=wall_lamp
    for y in(-231.0,-214.5,-247.5,-262.0): [h(x,y,11.4,520) for x in(3.75,-3.75)]                              # under the middle galleries
    for y in(-253.2,-267.0,-240.5,-227.5,-216.0): [h(s*34.0,y,14.2,760) for s in(1,-1) if s>0 or y>-237.]; h(29.3,y,14.2,460) if y in(-267.,-240.5) else None      # wings
    for y in(-270.5,-256.0,-243.0): h(-30.0,y,7.0,330); h(-39.2,y,7.0,260)                                     # under the orlop flat
    for s in(1,-1):
        for y in(-262.5,-234.5,-216.0): h(s*25.8,y,11.4,440)                                                 # under the outer galleries
        for y in(-256.0,-225.55): h(s*16.9,y,11.4,420)                                                       # over the crankshafts, under the ways through
        for y in(-254.65,-239.65,-224.65): h(s*5.2,y,18.7,720)
        for y in(-268.,-252.,-238.,-222.,-210.): h(s*12.5,y,39.8,520)
        for y in(-262.,-243.,-218.): h(s*21.6,y,39.8,330)
        w(s*28.1,-259.6,21.9,180 if s>0 else 0,420); w(s*28.1,-246.,21.8,180 if s>0 else 0,420); w(s*28.1,-226.,21.8,180 if s>0 else 0,420); w(s*26.0,-256.4,30.0,180 if s>0 else 0,260); w(s*22.5,-271.8,38.6,180 if s>0 else 0,150)
        w(s*14.5,YL+.0,9.6,90,460); w(s*19.0,YK,9.0,270,460); w(s*31.5,YK,10.8,270,400); w(s*13.6,YK,26.8,270,420); w(s*15.5,YL,27.5,90,420)
    w(26.0,-219.4,30.0,180,240); w(-9.9,-227.6,48.6,0,120); w(9.9,-227.6,48.6,180,120); w(9.9,-218.0,58.6,180,120); w(-9.9,-209.,67.6,0,120); w(9.9,-209.,67.6,180,120); w(-9.9,-218.,76.6,0,120); w(-5.0,-229.,86.0,90,120)
def outline_():
    T=[(-41.75,YL),(41.75,YL),(41.75,YK),(-41.75,YK)]; claim('T',T); claim('O',[(-44.25,-237.7),(-28.7,-237.7),(-28.7,YL),(44.25,YL),(44.25,YK),(-44.25,YK)])
    for d,x in(('G',28.2),('F',26.1),('E',22.6)): claim(d,[(-x,YL),(x,YL),(x,YK),(-x,YK)])
    for d in('D','C','B','A','BOAT'): claim(d,[(-10,-229.),(10,-229.),(10,-204.6),(-10,-204.6)])
def nuts():
    """hexagon nuts of the main group become repeats, one shape for each size and direction, so that far ones can be drawn as plain lumps. Nuts at a slant stay as they are"""
    A=ACC.pop(('main','nut')); V_=np.concatenate(A['v']); at={}
    for i,c in enumerate(A['c']): at.setdefault(c,[]).append(i)
    N=[]
    for c,I in at.items():
        ids=sorted({v for i in I for v in A['f'][i]}); P=V_[ids]
        if len(I)==6 and len(ids)==14: b=P[0::2][:6]; t=P[1::2][:6]; p=b.mean(0); ax=t.mean(0)-p; h=np.linalg.norm(ax); N.append(dict(p=p,d=ax/h,h=h,r=float(np.linalg.norm(b[0]-p)),st=False,I=list(I)))
        else: N[-1]['I']+=I; N[-1]['st']|=len(I)==5 and len(ids)==12
    S=(.045,.065,.09,.12,.155,.20); CL={}; keep=[]
    for q in N:
        z=q['d'][2]; k='u' if z>.999 else 'd' if z<-.999 else 'h' if abs(z)<.02 else None
        if not k: keep+=q['I']; continue
        j=int(np.argmin([abs(math.log(q['r']/r)) for r in S])); CL.setdefault((j,k,bool(q['st'])),[]).append((*(float(v) for v in q['p']),round(math.degrees(math.atan2(q['d'][1],q['d'][0])),1) if k=='h' else 0.))
    if keep:
        ids=sorted({v for i in keep for v in A['f'][i]}); w={v:j for j,v in enumerate(ids)}; KEEP.add(CID[0]); add('nut',V_[ids],[tuple(w[v] for v in A['f'][i]) for i in keep],[A['uv'][i] for i in keep])
    for (j,k,st),PL_ in sorted(CL.items()):
        n=f'nut{j}{k}{int(st)}'; r=S[j]; d=dict(u=(0,0,1),d=(0,0,-1),h=(1,0,0))[k]; GRP[0]='i_'+n; nut('nut',(0,0,0),d,r,r,st); GRP[0]='i_'+n+'~'; F=PL((0,0,0),d)
        if r>.1: ext('nut',ngon(r*.93,4,.5),F,0,r*(1.25 if st else 1.),(0,1))
        else: c=CID[0]; b=[F(*p,0) for p in ngon(r,3,.5)]; add('nut',[*b,F(0,0,r*1.5)],[(0,1,3),(1,2,3),(2,0,3)],[[(0,0)]*3]*3); sure(c)
        GRP[0]='main'; PL_.sort(key=lambda p:abs(p[2]-33)); INST[n]=PL_
    print('NUTS',len(N),'in',len(CL),'shapes,',len(keep),'faces left')
if __name__=='__main__':
    engines(); shell(); pillars(); floors(); uptop(); platform(); forward(); wings(); gear(); lights(); outline_()
    GRP[0]='i_sdoor'; doorleaf(); GRP[0]='main'
    nuts(); rep('stan',stanchion,STAN); rep('lampd',pendant,INST['lampd']); rep('lampw',bracket,INST['lampw'])
    mat('skyg',(.80,.88,1.),.6,emit=2.4,two=True,web=dict(glow=False)); mat('board',(.13,.055,.022),.34,web=dict(k='varnish',cut=2.4)); mat('paper',(.80,.76,.66),.8,two=True); mat('bulbg',(.62,.72,.70),.08,web=dict(k='glaze')); engine_mats()
    E=[(0,-219,6),(0,-248,6),(0,-266,6),(0,-220,16),(0,-250,17),(0,-245,27),(0,-225,27),(0,-260,36),(0,-225,36),(20,-250,37),(-20,-250,37),(20,-215,37),(-20,-215,37),(8.8,-207,4),(8.8,-207,9),(20,-207,5),(-20,-207,5),(4.4,-273,6),(20,-273,6),(-20,-273,6),(34.5,-225,6),(34.5,-262,6),(-34.5,-225,6),(-36,-256,5.6),(-31,-271,5),(27,-240,9),(-27,-240,9),(24.4,-262,21),(-24.4,-262,21),(25,-216.5,27),(-24,-261,28),(24,-261,28),(21,-268,36),(-21,-268,36),(-34,-235.5,12),(0,-218,46),(0,-222,58),(0,-222,66),(0,-222,76),(0,-216,82)]
    VIEWS=dict(
      start=((-3.5,-236.6,5.35),(.6,-222,8.2),86), board=((0,-213.4,5.35),(0,-240,7.2),84), heart=((-3.7,-262.5,17.0),(4,-225,15),82), side=((-27.4,-237,5.35),(-12,-252,7),86),
      wing=((33.5,-272,5.35),(35,-225,6),84), ice=((-29.2,-239.6,5.35),(-36,-262,3.6),80), top=((9.8,-268.5,35.45),(13,-225,30.5),86), above=((0,-272.4,35.45),(0,-215,27),88), shaft=((0,-227.6,46.35),(0,-211,56),92), well=((-6,-226.4,84.35),(3,-216,60),92),
      door=((8.8,-207.0,5.35),(3,-230,7),88), pump=((33.4,-217.2,5.35),(39.6,-210.6,5),84), k=((0,-232.5,17.0),(0,-206,12),88), over=((-26.4,-232.0,16.9),(-15.5,-228.4,12.5),86), fdeck=((-23.2,-272.6,28.85),(-14,-240,27),86), high=((20.9,-271.8,37.35),(6,-235,30),88))
    P=[(0,-217,7),(0,-249,14),(33.5,-245,7),(-33.5,-231,7),(10.2,-240,35)]
    finish('engine',E,VIEWS,P,None,sky=((.60,.72,.95),.02),exposure=1.28,extra=dict(far=140,bg='#15120e'))
