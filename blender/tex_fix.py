"""Shared drawing helpers for the corrected first class cloths, leathers and floors (tex_fix_*.py). Run those files from this folder.
Colours are given as the sRGB values suggested in research/MATERIALS-FIRST.md; hx() turns one into the linear value the save() function wants."""
import math,os,sys
import numpy as np,cv2
_s=open('tex_deck.py').read(); exec(_s[:_s.index('# planking')])
AA=cv2.LINE_AA; pi=math.pi
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])**2.2
mixc=lambda a,b,m:a*(1-m[...,None])+b*m[...,None]
def P8(p): return np.int32([[(x*16,y*16) for x,y in p]])
def fill(m,p,v=255): cv2.fillPoly(m,P8(p),v,AA,4)
def line(m,p,w,v=255,closed=False): cv2.polylines(m,P8(p),closed,v,max(1,int(round(w))),AA,4)
def disc(m,x,y,r,v=255): cv2.circle(m,(int(x*16),int(y*16)),int(r*16),v,-1,AA,4)
def crom2(p,n=8):
    p=[np.array(q,float) for q in p]; p=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(p[-2])]
def spiral(cx,cy,r,a,s=1,turn=1.1,k=.8,n=36): return [(cx+r*(1-k*q)*math.cos(a+s*turn*6.283*q),cy+r*(1-k*q)*math.sin(a+s*turn*6.283*q)) for q in np.linspace(0,1,n)]
def taper(m,P,w0,w1,v=255):   # a stroke whose width runs from w0 to w1
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]; w=np.linspace(w0,w1,len(P))[:,None]/2; fill(m,[tuple(q) for q in np.r_[P+N*w,(P-N*w)[::-1]]],v); disc(m,*P[0],w0/2,v); disc(m,*P[-1],w1/2,v)
def leaf(cx,cy,l,w,an,bend=0.):   # pointed leaf from its stalk, bent to one side
    t=np.linspace(0,1,16); C=np.array([(q*l,bend*l*q*q) for q in t]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; h=(w*np.sin(pi*t**.75))[:,None]; Q=np.r_[C+N*h,(C-N*h)[::-1]]; c,s=math.cos(an),math.sin(an); return [(cx+a*c-b*s,cy+a*s+b*c) for a,b in Q]
def star5(x,y,r,a=-pi/2,k=.40): return [(x+r*(1 if i%2==0 else k)*math.cos(a+i*pi/5),y+r*(1 if i%2==0 else k)*math.sin(a+i*pi/5)) for i in range(10)]
def wrapd(f,W,H=None):   # draw something nine times so that it joins up at the edges
    H=H or W
    for ox in(-W,0,W):
        for oy in(-H,0,H): f(ox,oy)
def cells(W,n,seed=1,j=.8,H=None,m=None):
    """an even scatter of cells that repeats at the edges: returns distance to the nearest point, distance to the cell wall (both in cells) and the cell number"""
    from scipy.spatial import cKDTree
    H=H or W; m=m or round(n*H/W); r_=np.random.default_rng(seed); gx,gy=np.meshgrid(np.arange(n),np.arange(m)); P=np.c_[(gx.ravel()+.5*(gy.ravel()%2)+.25+(r_.random(n*m)-.5)*j)/n,(gy.ravel()+.5+(r_.random(n*m)-.5)*j)/m]%1; o=np.array([(a,b) for a in(-1,0,1) for b in(-1,0,1)]); Q=(P[None]+o[:,None]).reshape(-1,2)*np.array((n,m)); id_=np.tile(np.arange(n*m),9); k=((Q[:,0]>-2)&(Q[:,0]<n+2)&(Q[:,1]>-2)&(Q[:,1]<m+2)); Q,id_=Q[k],id_[k]
    X,Y=np.meshgrid((np.arange(W)+.5)/W*n,(np.arange(H)+.5)/H*m); d,i=cKDTree(Q).query(np.c_[X.ravel(),Y.ravel()],k=2,workers=4); return d[:,0].reshape(H,W).astype('f4'),((d[:,1]-d[:,0])/2).reshape(H,W).astype('f4'),id_[i[:,0]].reshape(H,W)
def blur(a,s): return cv2.GaussianBlur(np.pad(a,int(4*s+2),mode='wrap') if a.ndim==2 else a,(0,0),s)[int(4*s+2):-int(4*s+2),int(4*s+2):-int(4*s+2)] if a.ndim==2 else cv2.GaussianBlur(a,(0,0),s)
def tufts(col,n,seed=1,shade=.16,m=None,wob=.30):
    """cut wool pile: every tuft takes one colour from the drawing, as on an Axminster loom, and stands up as a small soft bump. col: linear picture; n tufts across. Returns colour and height"""
    H,W=col.shape[:2]; m=m or round(n*H/W); r_=np.random.default_rng(seed); q=cv2.resize(col.astype('f4'),(n,m),interpolation=cv2.INTER_AREA); X,Y=np.meshgrid((np.arange(W)+.5)/W*n,(np.arange(H)+.5)/H*m); z_=max(1.,W/n*.42); w_=[blur(r_.normal(0,1,(H,W)).astype('f4'),z_) for _ in(0,1)]; X=X+w_[0]/w_[0].std()*wob; Y=Y+w_[1]/w_[1].std()*wob; X%=n; Y%=m; jx=r_.normal(0,.13,(m,n)); jy=r_.normal(0,.13,(m,n)); i=np.clip(X.astype(int),0,n-1); k=np.clip(Y.astype(int),0,m-1); u=X-i-.5-jx[k,i]; v=Y-k-.5-jy[k,i]; h=np.clip(1-(u*u+v*v)/.40,0,1).astype('f4')**.6; t=r_.normal(0,.055,(m,n))[k,i]; fr=np.random.default_rng(seed+1).normal(0,1,(H,W)).astype('f4'); fr=cv2.GaussianBlur(fr,(0,0),.8); return q[k,i]*((1+t)*(1-shade*1.6+shade*2.2*h)*(1+.05*fr))[...,None],h+.10*fr
def threads(W,nx,ny,seed=1,H=None,slub=.35,kind='plain'):
    """woven ground with nx warp and ny weft threads across the tile: height, and where the warp lies on top. Some threads are a little thicker than others"""
    H=H or W; r_=np.random.default_rng(seed); X=(np.arange(W)+.5)/W*nx; Y=(np.arange(H)+.5)/H*ny; ix=X.astype(int); iy=Y.astype(int); a=np.abs(np.sin(pi*X))**.7*(1+slub*r_.normal(0,.35,nx))[ix]; b=np.abs(np.sin(pi*Y))**.7*(1+slub*r_.normal(0,.35,ny))[iy]; IX,IY=np.meshgrid(ix,iy); A,B=np.meshgrid(a,b)
    over={'plain':(IX+IY)%2==0,'twill':(IX+IY)%4<2,'satin':(IX*3+IY)%5!=0,'weft':(IX*3+IY)%5==0}[kind]; return np.where(over,A*(.65+.35*B),B*(.65+.35*A)).astype('f4'),over
def sheet(names,out,n=4,s=460):
    T=[]
    for f in names: a=cv2.imread('tex/'+f); k=s/max(a.shape[:2]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); T.append(cv2.copyMakeBorder(a,0,s+6-a.shape[0],0,s+6-a.shape[1],cv2.BORDER_CONSTANT,value=(60,60,60)))
    T+=[T[0]*0]*(-len(T)%n); cv2.imwrite(out,np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]))
