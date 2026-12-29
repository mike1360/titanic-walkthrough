"""Mesh helpers. Units feet: X starboard, Y forward (forward bulkhead at 0, room at negative Y), Z above A Deck."""
import numpy as np
from collections import defaultdict
ACC=defaultdict(lambda:dict(v=[],f=[],uv=[],n=0,c=[])); CID=[0]; GRP=['main']; ROOM=[-1]; RID=[]   # RID: piece number -> what ROOM[0] was when the piece was drawn (deck sections)
def add(mat,V,F,UV,g=None):
    """V nx3, F list of index tuples, UV list matching loops of F"""
    a=ACC[(g or GRP[0],mat)]; V=np.asarray(V,float).reshape(-1,3)
    if not np.isfinite(V).all(): raise ValueError(f'a corner without a place in {mat}, room {ROOM[0]}')
    a['v'].append(V); o=a['n']; a['f']+= [tuple(i+o for i in f) for f in F]; a['uv']+=UV; a['n']+=len(V); a['c']+=[CID[0]]*len(F); RID.append(ROOM[0]); CID[0]+=1
def grid(mat,P,UV,g=None,flip=False):
    P=np.asarray(P,float); UV=np.asarray(UV,float); m,n=P.shape[:2]; F=[];U=[]
    for i in range(m-1):
        for j in range(n-1):
            q=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
            if flip:q=q[::-1]
            F.append(tuple(a*n+b for a,b in q)); U.append([tuple(UV[a,b]) for a,b in q])
    add(mat,P,F,U,g)
def quad(mat,p,uv,g=None): add(mat,p,[(0,1,2,3)],[[tuple(x) for x in uv]],g)
def box(mat,x0,x1,y0,y1,z0,z1,g=None,skip='',grain=None):
    x0,x1=sorted((x0,x1));y0,y1=sorted((y0,y1));z0,z1=sorted((z0,z1)); d=(x1-x0,y1-y0,z1-z0); ga=int(np.argmax(d)) if grain is None else 'xyz'.index(grain)
    C={'-x':[(x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1)],'+x':[(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],'-y':[(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],
       '+y':[(x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1)],'-z':[(x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0)],'+z':[(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]}
    for k,p in C.items():
        if k in skip.split(','): continue
        ax=[i for i in range(3) if i!='xyz'.index(k[1])]; u=ga if ga in ax else ax[0]; v=[i for i in ax if i!=u][0]; s=(x0*1.7+y0*.9+z0*.37)
        quad(mat,p,[(q[u]/4+s*.13,q[v]/2+s*.31) for q in p],g)
def offs(path,closed=False):
    """mitred horizontal normals for a 3D path (n points right of travel)"""
    p=np.asarray(path,float)[:,:2]; n=len(p)
    d=(np.roll(p,-1,0)-p) if closed else np.diff(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-12; N=np.c_[d[:,1],-d[:,0]]
    if closed: a,b=np.roll(N,1,0),N
    else: a,b=np.r_[N[:1],N],np.r_[N,N[-1:]]
    m=a+b; m/=np.linalg.norm(m,axis=1,keepdims=True)+1e-12; c=np.clip((m*b).sum(1),.35,1); return m/c[:,None]
def sweep(mat,path,prof,closed=False,g=None,uvs=None,caps=True,flip=False):
    """prof: (d,v): d to the right of travel, v up. Counter-clockwise seen along travel -> outward faces."""
    P=np.asarray(path,float); N=offs(P,closed); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    if closed: P=np.r_[P,P[:1]];N=np.r_[N,N[:1]]; L=np.r_[L,L[-1]+np.linalg.norm(P[-1]-P[-2])]
    pr=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]
    G=np.stack([np.c_[P[:,0]+N[:,0]*d,P[:,1]+N[:,1]*d,P[:,2]+v] for d,v in pr],1)
    o=(P[0].sum()*.37)%1; UV=np.stack([np.c_[L/4+o,np.full(len(L),x/2+o)] for x in s],1) if uvs is None else np.stack([np.c_[uvs[0](L),np.full(len(L),uvs[1](x/s[-1]))] for x in s],1)
    grid(mat,G,UV,g,flip)
    if caps and not closed:
        for k,r in((0,not flip),(-1,flip)):
            idx=list(range(len(pr))); idx=idx if r else idx[::-1]; add(mat,G[k],[tuple(idx)],[[(pr[i][0]/2,pr[i][1]/2) for i in idx]],g)
def ring(mat,F,poly,prof,g=None):
    """moulding round a closed 2D polygon (ccw) on surface F(u,v,d); prof: (inset,d)"""
    p=np.asarray(poly,float); d=np.roll(p,-1,0)-p; d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.c_[-d[:,1],d[:,0]]; a=np.roll(N,1,0); m=a+N; m/=np.linalg.norm(m,axis=1,keepdims=True); m/=np.clip((m*N).sum(1),.3,1)[:,None]
    n=len(p); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[p,p[:1]],axis=0),axis=1))]; s=np.r_[0,np.cumsum([np.hypot(*(np.subtract(prof[i+1],prof[i]))) for i in range(len(prof)-1)])]
    for i in range(n):
        j=(i+1)%n
        G=[[F(*(p[k]+m[k]*q),h) for q,h in prof] for k in(i,j)]; U=[[(l/4+i*.27,x/2+i*.41) for x in s] for l in(L[i],L[i+1])]; grid(mat,G,U,g)
R=lambda u0,u1,v0,v1:[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]
def lathe(mat,prof,c,seg=24,g=None,mod=None,uv=None):
    t=np.linspace(0,2*np.pi,seg+1); pr=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]
    G=np.array([[(c[0]+np.cos(a)*r*(mod(a,k) if mod else 1),c[1]+np.sin(a)*r*(mod(a,k) if mod else 1),c[2]+z) for k,(r,z) in enumerate(pr)] for a in t])
    U=np.array([[(s[k]/4,a/(2*np.pi)*.9+.1*c[0]) for k in range(len(pr))] for a in t]); grid(mat,G,U,g)
def tube(mat,pts,r,seg=6,g=None,flat=None,cap=True):
    P=np.asarray(pts,float); n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-12
    u=np.cross(T[0],[0,0,1.] if abs(T[0][2])<.9 else [1.,0,0]); u/=np.linalg.norm(u); r=np.broadcast_to(r,(n,)); G=[]
    for i in range(n):
        u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-12; w=np.cross(T[i],u); G.append([P[i]+r[i]*(np.cos(a)*u+np.sin(a)*w) for a in np.linspace(0,2*np.pi,seg+1)])
    grid(mat,G,[[(i*.05,j/seg) for j in range(seg+1)] for i in range(n)],g,flip=True)
    if cap:
        for k,f in((0,1),(-1,0)):
            idx=list(range(seg)); add(mat,G[k][:seg],[tuple(idx if f else idx[::-1])],[[(0,0)]*seg],g)
def ball(mat,c,r,g=None,n=6,m=8,rot=None):
    r=np.broadcast_to(r,(3,)); th=np.linspace(0,np.pi,n+1); ph=np.linspace(0,2*np.pi,m+1)
    G=np.array([[(np.sin(a)*np.cos(b)*r[0],np.sin(a)*np.sin(b)*r[1],-np.cos(a)*r[2]) for a in th] for b in ph])
    if rot is not None: G=G@np.asarray(rot).T
    grid(mat,G+np.asarray(c),[[(i/n*.2,j/m*.2) for i in range(n+1)] for j in range(m+1)],g)
def crom(pts,k=5,closed=False):
    p=np.asarray(pts,float); q=np.r_[p[-1:],p,p[:2]] if closed else np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed:o.append(p[-1])
    return np.array(o)
def relief(mat,F,rect,H,depth,uvrect,step,g=None,base=0.):
    """displaced grid on F over rect(u0,u1,v0,v1) from height array H (row 0 = top) with atlas uv rect (left,right,bottom,top)"""
    u0,u1,v0,v1=rect; h,w=H.shape; ni=max(2,int(w/step)); nj=max(2,int(h/step)); a=np.linspace(0,1,ni+1); b=np.linspace(0,1,nj+1)
    X=(a*(w-1)).astype(int); Y=((1-b)*(h-1)).astype(int)
    P=[[F(u0+(u1-u0)*s,v0+(v1-v0)*t,base+depth*float(H[Y[j],X[i]])) for j,t in enumerate(b)] for i,s in enumerate(a)]
    U=[[(uvrect[0]+(uvrect[1]-uvrect[0])*s,uvrect[2]+(uvrect[3]-uvrect[2])*t) for t in b] for s in a]; grid(mat,P,U,g)
