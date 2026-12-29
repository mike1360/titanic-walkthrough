"""Textures of the twelve staterooms fitted by H. P. Mutters and Zoon of The Hague (furn_period1.py, styles_period1.py). Ornament, trimmings and most seat cloths are drawn here after the photographs. The wall silks of B-60 and B-58, the wall velvet of B-59 and
the carpets of B-57 to B-60 follow the photographs themselves: every repeat that can be seen was laid over the others and averaged, which gives the true outline at its true size (tex/p1_src_*.png, grey pictures); threads, tufts and colours are made here.
Run with the cv2 Python: python tex_period1.py [name ...]     (no name: all). Writes tex/p1_*. What is documented and what is a guess: research/rooms/period1.md

Cloth is drawn at real size, in inches. How large one picture is stands in SIZE below: divide feet by it for the uv.
Damask: figure and ground are the same silk woven two ways, so they differ in shine more than in colour. The page has no gloss map, so the normal map leans the two a few degrees apart (up and down) and gives them threads at right angles: a lamp lights
first one and then the other as you walk past, and light figure on dark ground turns into dark on light, as on the walls of B-64."""
import cv2,math,sys,os
import numpy as np
from tex_ff import pn,warp,rgb,ramp,Ink,curl,leaf,acanth,bloom,lay,crom_
T=os.path.dirname(os.path.abspath(__file__))+'/tex/'; AA=cv2.LINE_AA; pi=math.pi; sin,cos=math.sin,math.cos
SIZE=dict(em_silk=(5.2/12,5./12),em_seat=(7.11/12,8.2/12),em_cush=(6.4/12,6.4/12),em_carp=(1.4,1.4))   # feet across, feet up
def out(n,a,q=93):
    a=np.clip(a*255+.5,0,255).astype(np.uint8); cv2.imwrite(T+n,a[...,::-1] if a.shape[2]==3 else a[...,[2,1,0,3]],[cv2.IMWRITE_JPEG_QUALITY,q]); m=(a[...,:3].reshape(-1,3).mean(0)/255)**2.2; print(n,a.shape[:2],'linear mean',[round(float(x),3) for x in m],round(os.path.getsize(T+n)/1024),'KB',flush=True)
def nm(n,h,k=1.,tx=0.,ty=0.,q=None):
    """normal map from heights in pixels, wrapping round. tx, ty: a lean added to it (to the right, upwards)"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; v=np.dstack([-dx+tx,dy+ty,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); out(n,(v*.5+.5).astype(np.float32),q or 95)
class Pen:
    """a mask drawn in inches on a repeat of W by H inches, y down; what crosses an edge comes in again on the other side"""
    def __init__(s,W,H,w=1024,h=None,ss=3,wrap=True): s.W,s.H,s.w,s.h,s.ss,s.wrap=W,H,w,h or w,ss,wrap; s.k=np.array([s.w*ss/W,s.h*ss/H]); s.m=np.zeros((s.h*ss,s.w*ss),np.uint8)
    def _at(s,P):
        P=np.asarray(P,float); r=(-1,0,1) if s.wrap else (0,)
        for a in r:
            for b in r:
                q=P+[a*s.W,b*s.H]
                if q[:,0].max()>-.5 and q[:,0].min()<s.W+.5 and q[:,1].max()>-.5 and q[:,1].min()<s.H+.5: yield np.round(q*s.k*16).astype(np.int32)
    def fill(s,P,v=255):
        for q in s._at(P): cv2.fillPoly(s.m,[q],v,AA,4)
        return s
    def line(s,P,w,v=255,closed=False):
        for q in s._at(P): cv2.polylines(s.m,[q],closed,v,max(1,int(round(w*s.k.mean()))),AA,4)
        return s
    def cut(s,P,g,v=255): s.line(P,2*g,0,True); return s.fill(P,v)       # a shape with a thin gap round it, so that overlapping leaves stay apart
    def dot(s,x,y,r,v=255): a=np.linspace(0,2*pi,28)[:-1]; return s.fill(np.c_[x+r*np.cos(a),y+r*np.sin(a)],v)
    def out(s): return cv2.resize(s.m,(s.w,s.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def sw(P,w):
    """a stroke that swells: outline of path P with widths w along it"""
    P=np.asarray(P,float); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=np.c_[-t[:,1],t[:,0]]; W=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w)); return np.r_[P+n*W[:,None]/2,(P-n*W[:,None]/2)[::-1]]
def flip(P,W=None): P=np.array(P,float); P[:,0]=(W or 0)-P[:,0]; return P[::-1]
def yarn(w,h,nx,ny,seed=1):
    """fine threads: (upright ones, level ones), each -1..1, nx and ny threads across the picture, every thread a little its own tone"""
    r=np.random.default_rng(seed); x=(np.arange(w)+.5)/w*nx; y=(np.arange(h)+.5)/h*ny; a=np.cos(2*pi*x)*.75+.5*r.normal(size=nx)[np.floor(x).astype(int)%nx]; b=np.cos(2*pi*y)*.75+.5*r.normal(size=ny)[np.floor(y).astype(int)%ny]; return np.tile(a[None].astype(np.float32),(h,1)),np.tile(b[:,None].astype(np.float32),(1,w))
def damask(n,f,ground,figure,W,H,lean=(.085,-.115),side=(0.,0.),ends=74,picks=58,amt=.055,emb=1.1,extra=None):
    """silk damask from the mask f (1 where the figure is). lean: how far ground and figure tip up or down, side: the same sideways. ends, picks: threads to the inch"""
    h,w=f.shape; up,lv=yarn(w,h,max(8,round(ends*W/2)),max(8,round(picks*H/2))); g=cv2.GaussianBlur(f,(0,0),.7)
    tone=1+amt*(up*(1-g)+lv*g)+.018*pn(70,2.,31,w,h)*(1-g)+.012*pn(2.,60,32,w,h); edge=np.clip(cv2.GaussianBlur(f,(0,0),3.)-f,0,1)*(1-f); c=lay(np.ones((h,w,3),np.float32)*rgb(ground),g,figure)
    if extra is not None: c=extra(c)
    c=c*tone[...,None]*(1-.16*edge)[...,None]; out(f'p1_{n}.jpg',c)
    ht=cv2.GaussianBlur(f,(0,0),1.6)*emb+.16*up*(1-g)+.16*lv*g; nm(f'p1_{n}_n.png',ht.astype(np.float32),.8,side[0]*(1-g)+side[1]*g,lean[0]*(1-g)+lean[1]*g)
def tufts(M,cells,cols,n,seed=3,dirt=.05,px=1024):
    """cut pile: the pattern as the loom makes it, one colour to a tuft. M: list of masks in order, cols: ground first"""
    c=np.ones((cells,cells,3),np.float32)*rgb(cols[0])
    for m,k in zip(M,cols[1:]): q=(cv2.resize(m,(cells,cells),interpolation=cv2.INTER_AREA)>.45).astype(np.float32); c=lay(c,q,k)
    r=np.random.default_rng(seed); c=c*(1+.045*r.normal(size=(cells,cells,1)).astype(np.float32)); big=cv2.resize(np.pad(c,((1,1),(1,1),(0,0)),mode='wrap'),None,fx=px/cells,fy=px/cells,interpolation=cv2.INTER_CUBIC); o=int(round(px/cells)); big=big[o:o+px,o:o+px]
    jx,jy=pn(5,5,seed+1,px,px)*1.6,pn(5,5,seed+2,px,px)*1.6; big=warp(big.astype(np.float32),jx,jy); y,x=np.mgrid[0:px,0:px].astype(np.float32); u=(x+jx)*cells/px; v=(y+jy)*cells/px; t=np.abs(np.sin(pi*u))**.6*np.abs(np.sin(pi*v))**.6
    out(n,big*(.80+.27*t+dirt*pn(1.2,1.2,seed+4,px,px)*.8+.02*pn(90,60,seed+5,px,px))[...,None],91)
# ================ relief: composition ornament stuck on the panelling, plaster, chased brass
class Rel:
    """a height picture built from raised shapes. Units: pixels"""
    def __init__(s,w,h): s.h=np.zeros((h,w),np.float32); s.a=np.zeros((h,w),np.float32)
    def add(s,P,r,z=1.,base=0.,cutin=0.,grow=.6):
        """raise outline P: rounded over r pixels from its edge up to height z; cutin: a groove left round it in what is already there"""
        P=np.asarray(P,float); H,W=s.h.shape; p=4; x0,y0=np.maximum(np.floor(P.min(0)).astype(int)-p,0); x1,y1=np.minimum(np.ceil(P.max(0)).astype(int)+p,(W,H))
        if x1<=x0 or y1<=y0: return s
        q=3; m=np.zeros(((y1-y0)*q,(x1-x0)*q),np.uint8); cv2.fillPoly(m,[np.round((P-[x0,y0])*q*16).astype(np.int32)],255,AA,4); d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,5)/q; e=np.clip(d/r,0,1); dome=(z*np.sqrt(1-(1-e)**2)).astype(np.float32)
        dome=cv2.resize(dome,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA); m=cv2.resize(m,(x1-x0,y1-y0),interpolation=cv2.INTER_AREA).astype(np.float32)/255; S=(slice(y0,y1),slice(x0,x1)); old=s.h[S]
        if cutin: old=old*(1-cutin*np.clip(cv2.GaussianBlur(m,(0,0),1.6)*1.6,0,1)*(m<.99))
        s.h[S]=np.maximum(old,(base*m+dome)); s.a[S]=np.maximum(s.a[S],np.clip(cv2.GaussianBlur(m,(0,0),grow)*1.7,0,1)); return s
    def stroke(s,P,w,z=.8,base=0.,**k): return s.add(sw(P,w),max(1.2,np.max(w)*.42),z,base,**k)
    def ball(s,x,y,r,z=1.,base=0.,ry=None,**k): a=np.linspace(0,2*pi,30)[:-1]; return s.add(np.c_[x+r*np.cos(a),y+(ry or r)*np.sin(a)],r,z*r*.55,base,**k)
    def ringr(s,x,y,r,w,z=.8,base=0.): a=np.linspace(0,2*pi,72); H,W=s.h.shape; y0,x0=np.mgrid[0:H,0:W].astype(np.float32); d=np.abs(np.hypot(x0-x,y0-y)-r); e=np.clip(1-d/(w/2),0,1); s.h=np.maximum(s.h,base*(e>0)+z*np.sqrt(1-(1-e)**2)); s.a=np.maximum(s.a,np.clip((w/2-d)+.5,0,1)); return s
    def vein(s,P,w,z): m=np.zeros(s.h.shape,np.uint8); cv2.polylines(m,[np.round(np.asarray(P,float)*16).astype(np.int32)],False,255,1,AA,4); s.h-=z*np.clip(cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),w)*w*2.2,0,1); return s
    def shade(s,col,cav=.30,blur=3.,hi=.05):
        """colour with dust in the hollows"""
        b=cv2.GaussianBlur(s.h,(0,0),blur); b2=cv2.GaussianBlur(s.h,(0,0),blur*3); q=np.clip((b-s.h)*cav,0,.55)+np.clip((b2-s.h)*cav*.35,0,.3); l=np.clip((s.h-b)*hi,0,.12); return np.clip((np.ones((*s.h.shape,3),np.float32)*rgb(col))*(1-q+l)[...,None],0,1)
    def paste(s,o,x,y): h,w=o.h.shape; S=(slice(y,y+h),slice(x,x+w)); s.h[S]=np.maximum(s.h[S],o.h); s.a[S]=np.maximum(s.a[S],o.a); return s
def petal(x,y,a,l,w,k=.64,n=18):
    """petal or honeysuckle lobe: narrow at the stalk, round at the end"""
    t=np.linspace(0,1,n); h=np.where(t<k,np.sin(pi/2*np.minimum(t/k,1))**1.25,np.sqrt(np.clip(1-((t-k)/(1-k))**2,0,1)))*w/2; return rot(np.r_[np.c_[t*l,h],np.c_[t*l,-h][::-1]],a,x,y)
def rot(P,a,x=0.,y=0.,s=1.): P=np.asarray(P,float)*s; c,q=cos(a),sin(a); return np.c_[x+P[:,0]*c-P[:,1]*q,y+P[:,0]*q+P[:,1]*c]
# ---------------- running mouldings, all on one sheet. One picture is 1.06 ft along; each row is a moulding of its own height. ROWS: name -> (top, bottom) in pixels of 1024
PXF=1024/1.06; ROWS={}; _y=6
for _n,_h in(('flute',.345),('dent',.110),('bead',.050),('rope',.060),('leaf',.070),('egg',.100),('guil',.120),('laurel',.100)): _p=round(_h*PXF); ROWS[_n]=(_y,_y+_p); _y+=_p+9
def trimh():
    N=1024; H=np.zeros((N,N),np.float32); x=np.arange(N,dtype=np.float32)
    def put(n,h): a,b=ROWS[n]; k=b-a; assert h.shape==(k,N),(n,h.shape,k); H[a:b]=h; H[max(0,a-4):a]=h[:1]; H[b:b+5]=h[-1:]
    def yy(n): a,b=ROWS[n]; return (np.arange(b-a,dtype=np.float32)+.5)/(b-a)
    # upright flutes with round ends, a fine raised edge round each and a thin rib between two
    a,b=ROWS['flute']; k=b-a; p=N/8; X=(x%p)-p/2; Y=np.arange(k,dtype=np.float32)+.5; r=p*.235; yc=np.clip(Y,r+k*.055,k-r-k*.055); d=np.hypot(X[None],(Y-yc)[:,None])-r; hol=-np.sqrt(np.clip(1-(np.clip(d+r,0,r)/r)**2,0,1))*r*.62*(d<0); rim=np.exp(-((d-3.2)/2.2)**2)*2.6; rib=np.exp(-((np.abs(X[None])-p/2)/2.6)**2)*2.2*((Y>k*.10)&(Y<k*.90))[:,None]; put('flute',hol+rim+rib)
    p=N/12; X=(x%p); Y=yy('dent'); e=lambda d,w:np.clip(d/w,0,1); put('dent',9.*e(np.minimum(X-p*.20,p*.98-X),2.5)[None]*e(np.minimum(Y-.10,.88-Y)*106,2.5)[:,None])
    a,b=ROWS['bead']; k=b-a; p=N/20; X=(x%p)-p/2; Y=(np.arange(k)+.5-k/2)[:,None]; r=k*.46; put('bead',np.sqrt(np.clip(r*r-X[None]**2-Y**2,0,None)).astype(np.float32))
    a,b=ROWS['rope']; k=b-a; p=N/10; X=(x%p)-p/2; Y=(np.arange(k)+.5-k/2)[:,None]; r=k*.44; long=np.sqrt(np.clip(1-((np.abs(X[None])-0)/(p*.30))**2,0,1))*np.sqrt(np.clip(r*r-Y**2,0,None)); q=np.minimum(np.abs(np.abs(X)-p*.385),99)[None]; reel=np.sqrt(np.clip((r*.80)**2-Y**2,0,None))*np.clip(1-(q/(p*.050))**2,0,1)**.5; put('rope',np.maximum(long,reel).astype(np.float32))
    a,b=ROWS['leaf']; k=b-a; R=Rel(N,k); p=N/16
    for i in range(-1,17): c=(i+.5)*p; R.add([(c-p*.46,2),(c+p*.46,2),(c+p*.44,k*.45),(c+p*.24,k*.78),(c,k-3),(c-p*.24,k*.78),(c-p*.44,k*.45)],p*.30,7.); R.vein([(c,4),(c,k*.86)],1.6,4.); R.add(leaf(c+p/2,2,pi/2,k*.80,p*.26),p*.10,3.4)
    put('leaf',R.h)
    a,b=ROWS['egg']; k=b-a; R=Rel(N,k); p=N/8
    for i in range(-1,9):
        c=(i+.5)*p; t=np.linspace(0,2*pi,50); E=np.c_[c+p*.40*np.sin(t),k*.42-k*.50*np.cos(t)]; R.add(E,p*.10,7.); R.h[...]=R.h; I=np.c_[c+p*.31*np.sin(t),k*.40-k*.43*np.cos(t)]; m=np.zeros((k,N),np.uint8); cv2.fillPoly(m,[np.round(I*16).astype(np.int32)],255,AA,4); R.h*=1-.8*cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),1.2); R.add(np.c_[c+p*.235*np.sin(t),k*.37-k*.36*np.cos(t)],p*.235,16.); R.add([(c+p*.5-4,3),(c+p*.5+4,3),(c+p*.5+7,k*.70),(c+p*.5,k-4),(c+p*.5-7,k*.70)],5,7.)
    put('egg',R.h)
    a,b=ROWS['guil']; k=b-a; p=N/8; X,Y=np.meshgrid(x,np.arange(k)+.5-k/2); g=np.zeros((k,N),np.float32)
    for j,(ph,s) in enumerate(((0,1),(pi,1))):
        yc=k*.27*np.sin(2*pi*X/(2*p)+ph); sl=np.cos(np.arctan(k*.27*2*pi/(2*p)*np.cos(2*pi*X/(2*p)+ph))); d=np.abs(Y-yc)*sl; w=k*.115; band=np.sqrt(np.clip(1-(d/w)**2,0,1))*6.5-2.6*np.exp(-(d/(w*.32))**2); over=(np.cos(2*pi*X/(2*p)+ph)>0)*1.6; g=np.maximum(g,np.where(d<w,band+over,0))
    for i in range(9): c=i*p+p/2; g=np.maximum(g,np.sqrt(np.clip((k*.13)**2-(X-c)**2-Y**2,0,None))*.8)
    put('guil',g)
    a,b=ROWS['laurel']; k=b-a; R=Rel(N,k); p=N/14; Yt=(np.arange(k)+.5-k/2)/(k/2); tor=np.sqrt(np.clip(1-Yt**2,0,1))*10
    for i in range(-2,17):
        for s,o in((0,0.),(-1,.5),(1,.5)): R.add(leaf((i+o)*p,k*(.5+.27*s),s*.16,p*1.42,k*.30),k*.13,5.,cutin=.6)
        for s in(-1,1): R.ball((i+.95)*p,k*(.5+.14*s),k*.055,1.6,3.)
    put('laurel',R.h+tor[:,None])
    return H
def trim():
    h=trimh(); nm('p1_trim_n.png',cv2.GaussianBlur(h,(0,0),.8),.62); r=Rel(1024,1024); r.h=h
    out('p1_em_trim.jpg',r.shade('#cfcec7',.035,3.4,.012),93)
def griffin(R,x,y,k=1.,s=1,z=1.):
    """griffin lying down, looking to the right (s=-1: to the left) with a garland in its beak, wings raised behind: traced by eye from the panel over the door of B-64. (x,y) is the place of its forefoot, about 250 k long and 175 k high"""
    f=lambda P:np.c_[x+s*k*(np.asarray(P,float)[:,0]-402),y+k*(np.asarray(P,float)[:,1]-228)]; c=lambda P,n=7:f(crom_(P,n)); a=lambda P,r,h,**q:R.add(c(P),r*k,h*z*k,**q); st=lambda P,w,h,b=0.,**q:R.stroke(c(P),np.array(w)*k,h*z*k,b*k,**q)
    st([(180,196),(163,186),(150,193),(150,209),(163,215),(172,206),(165,199)],(9,8,7.5,7,6,5,5),4.); R.add(f(petal(166,200,2.4,15,9)),3*k,3.4*z*k)   # tail
    st([(300,196),(330,206),(352,217),(378,222),(396,223)],(18,14,10,9,6),4.)   # far foreleg
    for i in range(7):   # wing: long feathers one under the other, the topmost longest
        tx,ty=[(186,70),(181,88),(183,105),(190,120),(201,133),(215,144),(231,152)][i]; Q=crom_([(284,160-i*.6),((284+tx)/2+4-i,(156+ty)/2+9-i*.4),(tx,ty)],9); R.stroke(f(Q),np.array((9,14,15,14,9))*k,(6.4-.5*i)*z*k,(9.-1.1*i)*k,cutin=.5); R.vein(f(Q[4:]),1.3*k,1.6*k)
    a([(176,200),(174,184),(190,171),(214,166),(244,163),(266,155),(281,136),(290,114),(296,92),(302,76),(311,64),(322,59),(333,62),(342,70),(350,79),(355,92),(347,90),(339,89),(333,97),(335,112),(341,130),(346,150),(345,171),(337,191),(322,205),(298,211),(268,212),(238,212),(206,216),(186,212),(176,200)],24,13.)
    a([(178,200),(180,182),(198,172),(218,174),(230,188),(226,204),(210,214),(190,213),(178,200)],14,8.,base=6*k,cutin=.35); st([(198,206),(214,219),(232,224),(246,225)],(18,13,9,7),6.,3.)   # haunch, hind foot
    for r,(q,m,l) in enumerate(((0,5,19),(1,4,17),(2,3,15))):   # small feathers of the shoulder
        for i in range(m): R.add(f(petal(286-q*13-i*2.,166-q*11-i*8.,pi+.62-.05*i,l+3,11)),4*k,4.2*z*k,(9.-q)*k,cutin=.45)
    for i in range(5):   # ruffled neck
        for j in range(3): R.add(f(petal(302+j*11-i*1.6,92+i*17+j*3,pi/2+.35-.35*j,17,9.5)),3.4*k,2.6*z*k,(10.5+.5*(j==1))*k,cutin=.4)
    st([(328,176),(337,197),(350,212),(376,221),(401,224)],(24,18,12.5,11,8),7.5,3.,cutin=.4); [R.vein(f([(390+3*j,219+j*2.5),(402,221+j*2.5)]),1.1*k,1.4*k) for j in(0,1)]
    R.add(f(leaf(312,66,-pi*.66,20,9)),3*k,5*z*k); R.add(f(leaf(320,61,-pi*.56,17,8)),3*k,5*z*k); R.ball(*f([(331,73)])[0],2.8*k,1.4,10*k); R.vein(c([(336,84),(344,84),(352,88)],5),1.*k,2.*k); R.vein(c([(322,70),(330,67),(338,71)],5),1.1*k,2.*k)
def anthemion(R,x,y,w,h,z=1.,n=9):
    """honeysuckle palmette standing on y"""
    k=h/10.; b=y-h*.15; m=(n-1)/2
    for i in sorted(range(n),key=lambda i:-abs(i-m)): q=(i-m)/m; a=-pi/2+q*1.28; l=h*(.84-.34*abs(q)**1.3); P=petal(0,0,0,l,h*.150*(1-.12*abs(q))); P[:,1]+=np.sign(q)*.16*l*(P[:,0]/l)**2*abs(q); R.add(rot(P,a,x,b),k*.70,1.05*z*k,.25*k,cutin=.45); R.vein(rot(np.c_[np.linspace(.35,.8,6)*l,np.sign(q)*.16*l*np.linspace(.35,.8,6)**2*abs(q)],a,x,b),.16*k,.34*z*k)
    C=np.array(crom_([(.1,-.7),(2.0,-1.35),(3.6,-1.0),(4.2,-1.9),(3.5,-2.7),(2.7,-2.2),(3.1,-1.7)],7))
    for s in(-1,1): R.stroke(np.c_[x+s*C[:,0]*k*w/h*1.25,y+C[:,1]*k],np.array((.9,.95,.85,.75,.7,.6))*k,.85*z*k,.3*k,cutin=.4)
    R.ball(x,b,.95*k,1.3,.5*k); R.add([(x-w*.46,y),(x+w*.46,y),(x+w*.42,y-.55*k),(x-w*.42,y-.55*k)],.3*k,.7*z*k)
def husks(R,x,y0,y1,n,w,z=1.,w1=None):
    """hanging chain of bell flowers, getting smaller downwards"""
    p=(y1-y0)/n
    for i in range(n):
        k=(1-.38*i/n)*w; y=y0+p*i
        for s in(-1,1): R.add(leaf(x,y,pi/2-s*.42,p*1.12,k*.40,s*-.25),k*.13,k*.17*z,cutin=.25)
        R.add(leaf(x,y+p*.08,pi/2,p*1.0,k*.30),k*.10,k*.20*z); R.ball(x,y,k*.10,1.1,k*.05)
def rosette(R,x,y,r,n=8,z=1.,rows=2,point=False):
    for j in range(rows):
        q=r*(1-.38*j); f=(lambda *a:leaf(*a)) if point else (lambda *a:petal(*a,.60))
        for i in range(n): a=2*pi*(i+.5*j)/n; P=f(x+.10*q*cos(a),y+.10*q*sin(a),a,q*.90,q*2*pi/n*(.80 if j==0 else .74)); R.add(P,q*.17,r*.115*z,r*.085*j,cutin=.5); R.vein([(x+q*.30*cos(a),y+q*.30*sin(a)),(x+q*.72*cos(a),y+q*.72*sin(a))],max(.8,r*.022),r*.05*z)
    R.ball(x,y,r*.19,1.3,r*.17*z)
def scrolls(R,x,y,k,s=1,up=-1,z=1.):
    """pair of the C scrolls that sit back to back round a medallion"""
    for h in(-1,1): R.stroke(np.c_[x+h*k*np.array(crom_([(.05,0),(.42,.16),(.86,.06),(.98,.46),(.70,.72),(.44,.52),(.60,.36)],7))[:,0],y+up*k*np.array(crom_([(.05,0),(.42,.16),(.86,.06),(.98,.46),(.70,.72),(.44,.52),(.60,.36)],7))[:,1]],np.array((.10,.17,.15,.13,.11,.10))*k,.12*k*z); R.ball(x+h*k*.62,y+up*k*.48,k*.085,1.1)
def orn():
    """ornament of B-64 with clear ground, bright metal mounts and painted relief on one sheet of 1024 px. Where things are and how large: ORN"""
    N=1024; G=Rel(N,N); W=Rel(N,N)   # G: gilt metal, W: painted a shade lighter than the wall
    griffin(G,266,186,1.0); t=np.linspace(0,1,14); X=214+298*t; Y=52+102*np.sin(t*pi/2)**1.12   # over the door: griffin and half the garland, 480 px to the foot; the other half is the same, turned round
    for i in range(13):
        a=math.atan2(Y[i+1]-Y[i],X[i+1]-X[i]); q=.80+.24*t[i]; [G.add(petal(X[i],Y[i],a+s*.55,35*q,15*q,.52),4.,5.2,.5,cutin=.45) for s in(-1,1)]; G.ball(X[i]+3,Y[i],4*q,1.2,3.)
    rosette(G,512,156,25,8,1.4); G.h[:200,512:]=0; G.a[:200,512:]=0
    G.ringr(690,530,42,6,5.); G.add(np.c_[690+40*np.cos(np.linspace(0,2*pi,60)),530+40*np.sin(np.linspace(0,2*pi,60))],3,1.6); rosette(G,690,530,38,9,1.3); anthemion(G,640,184,118,172,1.2)
    def drop(R,x,y,z=1.):   # beside the door: patera, scrolls, husks. 500 px to the foot
        rosette(R,x,y+40,31,8,1.3*z); R.ringr(x,y+40,36,5,4.*z); scrolls(R,x,y+92,34,up=1,z=z); R.stroke([(x,y+84),(x,y+170)],(5,7,5),3.*z); R.add(petal(x,y+96,pi/2,66,22,.4),7,6.*z,cutin=.3); scrolls(R,x,y+176,38,up=-1,z=z); R.ball(x,y+182,9,1.1); R.add(petal(x,y+190,pi/2,46,19,.4),6,6.*z); [R.add(petal(x,y+196,pi/2-s*.8,34,13,.4),4,5.*z,cutin=.3) for s in(-1,1)]
        husks(R,x,y+236,y+486,9,46,z); scrolls(R,x,y+498,34,up=1,z=z); R.add(petal(x,y+496,pi/2,60,20,.35),6,6.*z,cutin=.3)
    drop(G,800,4); drop(W,912,4)
    x,y=212,372; w=182   # the door leaf: arch of leaves, medallion between scrolls, tassels. 330 px to the foot
    for s in(-1,1):
        a=np.linspace(-pi/2,0,15)
        for i in range(14): p=(x+s*w*cos(a[i]),y+w*.96*sin(a[i])); q=(x+s*w*cos(a[i+1]),y+w*.96*sin(a[i+1])); an=math.atan2(q[1]-p[1],q[0]-p[0]); [W.add(petal(*p,an+h*.58,26,11,.5),3,4.,cutin=.4) for h in(-1,1)]
        husks(W,x+s*w,y+4,y+300,13,27); W.add(leaf(x+s*w,y+298,pi/2,26,9),3,3.)
    W.ringr(x,y+4,48,7,5.); W.ringr(x,y+4,40,2.5,2.); W.add(np.c_[x+36*np.cos(np.linspace(0,2*pi,40)),y+4+36*np.sin(np.linspace(0,2*pi,40))],3,.8)
    W.stroke(crom_([(x-4,y+30),(x-3,y+14),(x-8,y+2),(x-3,y-12),(x+1,y-20)],6),(12,10,13,10,8),5.4,.8); W.ball(x+2,y-22,6,1.2,.8); W.stroke(crom_([(x-3,y-10),(x+12,y-6),(x+17,y-18)],5),(5,4,3),3.6,.8); W.stroke(crom_([(x-6,y-6),(x-18,y+4),(x-15,y+18)],5),(5,4,3),3.6,.8); W.stroke(crom_([(x+2,y+30),(x+9,y+16),(x+4,y+0)],5),(5,6,4),3.2,.8)   # small dancing figure
    for a in range(4):
        an=a*pi/2; c=lambda P:rot(P,an,x,y+4)
        for s in(-1,1): P=np.array(crom_([(50,0),(60,s*8),(78,s*5),(88,s*22),(74,s*34),(62,s*24),(70,s*16)],7)); W.stroke(c(P),(4,7,6,5.5,5,4),4.6); W.ball(*c([(74,s*24)])[0],4,1.)
        if a!=1:
            for i in range(6): [W.add(c(petal(88+i*12,0,s*.55,16,7,.5)),2.,3.2,cutin=.3) for s in(-1,1)]
            W.add(c(leaf(160,0,0,20,7)),2.4,3.)
    for s in(-1,0,1): husks(W,x+s*26,y+98,y+98+(74 if s else 104),5,19); W.stroke(crom_([(x-40,y+92),(x-13,y+100),(x,y+92),(x+13,y+100),(x+40,y+92)],6),(4,5,5,5,4),3.4)
    x,y=575,240; W.ringr(x,y,28,5,4.4); W.ringr(x,y,18,4,3.2); W.ball(x,y,8,1.2)   # lock rail: disc between two feathery palms
    for s in(-1,1):
        for i in range(9): p=(x+s*(36+i*16.5),y); [W.add(petal(*p,(0 if s>0 else pi)+h*(.95-.05*i),35*(1-.055*i),9.5,.55),2.6,3.6,cutin=.35) for h in(-1,1)]
        W.stroke([(x+s*30,y),(x+s*192,y)],(4,4,2),3.)
    x,y=530,370; W.add(np.c_[x+78*np.cos(np.linspace(0,2*pi,80)),y+78*np.sin(np.linspace(0,2*pi,80))],3,2.); W.ringr(x,y,70,9,6.,2.); W.ringr(x,y,57,3,2.4,2.)   # round patera of the frieze on its own ground, .33 ft across
    for i in range(16): W.add(petal(x+16*cos(i*pi/8),y+16*sin(i*pi/8),i*pi/8,37,16,.66),5.,6.,2.,cutin=.5)
    W.ringr(x,y,15,5,4.4,2.); W.ball(x,y,9,1.3,2.)
    x,y=690,402; W.ringr(x,y,60,8,6.); W.ringr(x,y,49,3,2.6); rosette(W,x,y,42,8,1.3,3)   # plaster medallion, .4 ft
    def rinceau(R,x,y,k=1.,z=1.,n=3):   # running scroll of leaves with a flower in every turn, n turns of 150 k
        for i in range(n):
            s=1 if i%2 else -1; T=np.linspace(0,1,34); a=s*(pi*.92-T*pi*1.95); r=(66-50*T)*k; cx=x+(75+150*i)*k; S=np.c_[cx-r*np.cos(a)*1.02,y+r*np.sin(a)*.92]; R.stroke(S,np.array((8,8.5,7.5,6.5,5,4))*k,5.*z*k)
            for j in(3,8,13,18,23): t_=S[j+1]-S[j-1]; an=math.atan2(t_[1],t_[0]); [R.add(acanth(*S[j],an+h*.72,(40-j*.8)*k,(20-.3*j)*k,-h*.4,4,.3),4.4*k,5.*z*k,cutin=.35) for h in(-1,1)]
            rosette(R,cx+2*k,y,17*k,7,1.4*z)
            if i<n-1: q=crom_([(cx+48*k,y+s*46*k),(cx+75*k,y+s*22*k),(cx+90*k,y-s*10*k)],6); R.stroke(q,np.array((6,8,7))*k,4.6*z*k)
    rinceau(W,440,800,1.02); 
    x0,y0=6,1018   # a quarter of the wreath round the ceiling lamp, centre at the lower left corner, 260 px to the foot
    for i in range(8):
        a=-(i+.5)*pi/16; p=np.array([x0,y0])+212*np.array([cos(a),sin(a)]); R=W; q=a+pi/2; [R.add(acanth(*p,(q if s>0 else q+pi)+s*.0+h*.55,46,21,-h*.35,4,.3),4.5,5.,cutin=.35) for s,h in((-1,-1),(-1,1))]; R.ball(*p,5,1.2,3.)
        if i%2: rosette(R,*(np.array([x0,y0])+262*np.array([cos(a),sin(a)])),18,7,1.4); [R.stroke(crom_([p,p+34*np.array([cos(a+h*.5),sin(a+h*.5)]),np.array([x0,y0])+(250)*np.array([cos(a+h*.12),sin(a+h*.12)])],6),(5,6,4),4.) for h in(-1,1)]
    A=np.linspace(-pi/2-.05,.05,60); [W.stroke(np.c_[x0+r*np.cos(A),y0+r*np.sin(A)],(w_,w_),h_) for r,w_,h_ in((176,9,6.),(164,4,3.),(292,6,5.))]; W.h[1019:]=0; W.a[1019:]=0; W.h[:,:6]*=(np.arange(N)<710)[:,None]; W.a[:,:6]*=(np.arange(N)<710)[:,None]
    x,y=560,935   # corner foliage of the compartment over the bed: palmette between two leafy scrolls, .9 by .5 ft at 300 px
    anthemion(W,x,y+62,96,128,1.1,7)
    for s in(-1,1):
        S=np.array(crom_([(0,58),(46,66),(92,48),(112,6),(84,-26),(52,-6),(66,18)],8)); S[:,0]*=s; S+=[x,y]; W.stroke(S,(9,11,10,8.5,7,6,5),6.)
        for j in(5,11,17,23,29): t_=S[j+1]-S[j-1]; an=math.atan2(t_[1],t_[0]); [W.add(acanth(*S[j],an+h*.8,44-j*.5,21,-h*.4,4,.3),4.6,5.4,cutin=.35) for h in(-1,1)]
        rosette(W,x+s*70,y+6,15,7,1.4)
    x,y=940,848   # back plate of the wall light, 340 px to the foot
    o=np.array([(0,-172),(12,-150),(22,-128),(50,-104),(46,-84),(62,-66),(58,-34),(56,0),(60,34),(48,60),(38,84),(44,104),(26,122),(14,148),(0,172)],float); O=np.array(crom_(o,6)); G.add(np.r_[O,flip(O)]+[x,y],10,7.); t=np.linspace(0,2*pi,60); G.add(np.c_[x+36*np.cos(t),y+4+56*np.sin(t)],16,8.,6.,cutin=.5); anthemion(G,x,y-60,64,100,1.4,7)
    for s in(-1,1): G.stroke(np.array(crom_([(6*s,66),(30*s,72),(38*s,92),(20*s,104),(14*s,88)],7))+[x,y],(6,8,7,6,5),5.,6.); G.stroke(np.array(crom_([(4*s,-66),(30*s,-60),(44*s,-78),(26*s,-90)],7))+[x,y],(6,8,7,5),5.,6.)
    [G.add(petal(x,y+92,pi/2+q,62-abs(q)*24,17,.4),4.5,5.,7.,cutin=.3) for q in(-.5,.5,0)]
    c=W.shade('#e6e4dc',.05,2.6,.02); g=G.shade('#a5782f',.07,2.6,.03); q=G.shade('#cfcabd',.07,2.6,.03); g[672:,870:]=q[672:,870:];   # the wall light is silvered
    m=(G.a>0.001)[...,None]; col=np.where(m,g,c); a=np.maximum(G.a,W.a); h=np.maximum(G.h,W.h)
    out('p1_em_orn.png',np.dstack([col,a])); nm('p1_em_orn_n.png',cv2.GaussianBlur(h,(0,0),.7),.80)
# ================ Empire, B-64 and C-67
def em_silk():
    """laurel lattice of the wall silk and the curtains: a thick spray of narrow leaves runs down to the right over one of broad leaves. One diamond, 5.0 by 5.1 in, measured against the door"""
    W,H=5.0,5.1; P=Pen(W,H,768,784,ss=3); L=math.hypot(W,H); g=.030; r=np.random.default_rng(5)
    B=np.array([W,-H])/L; aB=math.atan2(B[1],B[0]); n=9; nB=np.array([-B[1],B[0]])
    P.line([np.array([0,H])-B,np.array([0,H])+B*(L+1)],.115)
    for i in range(n):   # broad leaves, growing up to the right
        p=np.array([0,H])+B*L*(i+.3)/n
        for s in(-1,1): q=p+B*(.36 if s>0 else 0.)+nB*s*.05; P.cut(acanth(q[0],q[1],aB+s*(.90+.05*r.normal()),1.04,.66,-s*.10,2,.20),g); P.line([q+rot([(.10,0),(.68,0)],aB+s*.90)[k] for k in(0,1)],.028,0)
    A=np.array([-W,-H])/L; aA=math.atan2(A[1],A[0]); nA=np.array([-A[1],A[0]]); n=13
    P.line([np.array([W,H])*1.1,np.array([W,H])*-.1],.62,0); P.line([np.array([W,H])*1.1,np.array([W,H])*-.1],.10)   # the ground shows on both sides of the upper stem
    for i in range(n):   # narrow leaves, growing up to the left, their points standing clear
        p=np.array([W,H])+A*L*i/n
        for s in(1,-1): q=p+A*(.27 if s>0 else 0.)+nA*.03*s; a=aA+s*(.74+.06*r.normal()); l=1.14+.06*r.normal(); P.cut(leaf(q[0],q[1],a,l,.33,-s*.16,16,.72),g); P.line(rot([(.12,-s*.002),(.5,-s*.03),(.78,-s*.08)],a,*q),.024,0)
    f=P.out(); damask('em_silk',f,'#93303a','#812632',W,H)
def em_seat():
    """cloth of the sofa and chairs: a net of six-sided cells, flat top and bottom, 4.1 in across, drawn with a double line and a chain of dashes between; in every cell a pale disc of eight lobes with a dark star. Two cells high: 7.11 by 8.2 in"""
    a=4.1; S=a/3**.5; W,H=3*S,2*a; L=Pen(W,H); D=Pen(W,H); C=[(0,0),(0,a),(1.5*S,a/2),(1.5*S,1.5*a)]
    for x,y in C:
        V=[(x+S*cos(k*pi/3),y+S*sin(k*pi/3)) for k in range(6)]; L.line(V,.50,255,True)
    for x,y in C:
        V=np.array([(x+S*cos(k*pi/3),y+S*sin(k*pi/3)) for k in range(6)]); L.line(V,.31,0,True)
    for x,y in C:
        V=np.array([(x+S*cos(k*pi/3),y+S*sin(k*pi/3)) for k in range(6)])
        for k in range(3):
            p,q=V[k],V[(k+1)%6]; t=(q-p)/S; an=math.atan2(t[1],t[0])
            for j in range(7): c=p+t*S*(j+.5)/7; L.fill(rot([(-.105,0),(-.05,-.055),(.05,-.055),(.105,0),(.05,.055),(-.05,.055)],an,*c))
        for v in V[:2]: L.dot(*v,.135)
        t=np.linspace(0,2*pi,97)[:-1]; r=1.10+.115*np.abs(np.cos(4*t))**.6; D.fill(np.c_[x+r*np.cos(t),y+r*np.sin(t)])
        D.line(np.c_[x+.96*np.cos(t),y+.96*np.sin(t)],.045,0,True)
        for k in range(8): D.cut(petal(x+.30*cos(k*pi/4),y+.30*sin(k*pi/4),k*pi/4,.56,.30,.55),.0,0); D.line(np.array([(x,y)])+[[.42*cos(k*pi/4),.42*sin(k*pi/4)],[.70*cos(k*pi/4),.70*sin(k*pi/4)]],.05,160); D.dot(x+.83*cos((k+.5)*pi/4),y+.83*sin((k+.5)*pi/4),.055,0)
        D.dot(x,y,.27,0); D.dot(x,y,.20)
    l,d=L.out(),D.out(); damask('em_seat',np.maximum(l,d),'#6b2129','#c8b27e',W,H,(.05,-.07),(0,0),60,46,.075,1.5,lambda c:lay(c,cv2.GaussianBlur(d,(0,0),.7),'#dccfa8'))
def em_cush():
    """pale satin of the loose cushion: wheels of curved feathery strokes, plain discs between. 6.4 in"""
    W=6.4; P=Pen(W,W,768)
    for x,y in((0,0),):
        for i in range(28):
            a=2*pi*i/28; p=lambda r,b:(x+r*cos(a+b),y+r*sin(a+b)); P.fill(sw(crom_([p(1.0,0),p(1.5,.05),p(2.0,.17),p(2.42,.36)],6),(.05,.20,.25,.05)))
        for i in range(16): a=2*pi*i/16; P.fill(petal(x+.38*cos(a),y+.38*sin(a),a,.52,.17))
        P.dot(x,y,.26)
    P.dot(W/2,W/2,.86); P.line([(W/2+.70*cos(t),W/2+.70*sin(t)) for t in np.linspace(0,2*pi,60)],.035,0,True)
    f=P.out(); damask('em_cush',f,'#cdb27c','#e9ddbd',W,W,(.06,-.10),(0,0),84,70,.035,1.)
def em_carp():
    """cut pile carpet, pale on pale: a flower of four broad and four small leaves every 16.8 in, a smaller one half way. One picture is 1.4 ft"""
    W=16.8; A=Pen(W,W,1200,ss=1); B=Pen(W,W,1200,ss=1)
    def big(x,y,k):
        for i in range(4):
            a=i*pi/2; [A.fill(petal(x+k*1.05*cos(a),y+k*1.05*sin(a),a+h,k*1.55*(1 if h==0 else .82),k*.62,.55)) for h in(-.62,0,.62)]; A.line([(x+k*.55*cos(a),y+k*.55*sin(a)),(x+k*1.4*cos(a),y+k*1.4*sin(a))],k*.22)
            b=a+pi/4; [A.fill(petal(x+k*.75*cos(b),y+k*.75*sin(b),b+h,k*1.05,k*.42,.55)) for h in(-.36,.36)]; A.fill(np.array([(x+k*r*cos(a+q),y+k*r*sin(a+q)) for r,q in((.18,0),(.62,-.52),(.80,0),(.62,.52))]))
    big(0,0,1.); k=.80
    for i in range(4): a=i*pi/2; x=y=W/2; [B.fill(petal(x+k*.45*cos(a),y+k*.45*sin(a),a+h,k*1.65*(1 if h==0 else .72),k*.66,.55)) for h in(-.66,0,.66)]; b=a+pi/4; B.fill(petal(x+k*.35*cos(b),y+k*.35*sin(b),b,k*.95,k*.40,.55))
    B.dot(W/2,W/2,k*.24,0); m=np.maximum(A.out(),B.out()); q=(cv2.resize(m,(150,150),interpolation=cv2.INTER_AREA)>.45).astype(np.float32); print('tufts in the figure',q.sum()); tufts([m],150,['#b3a797','#ddd3c1'],'p1_em_carp.jpg',11); pile('p1_carp_n.png',150)
def pile(n,cells,px=1024,seed=11,k=.7):
    """relief of cut pile: a rounded tuft in every cell, leaning a little to one side"""
    jx,jy=pn(5,5,seed+1,px,px)*1.6,pn(5,5,seed+2,px,px)*1.6; y,x=np.mgrid[0:px,0:px].astype(np.float32); t=np.abs(np.sin(pi*(x+jx)*cells/px))**.6*np.abs(np.sin(pi*(y+jy)*cells/px))**.6; nm(n,(2.4*t+.55*pn(1.3,1.3,seed+4,px,px)+.7*pn(26,20,seed+6,px,px)).astype(np.float32),k,0,.03)
# ================ shared by several rooms: trimmings, lace, pleats, wood
PASS={}; _y=4
for _n,_h in(('gimp',.050),('tie',.180),('tass',.115),('gall',.150),('inter',.290),('bull',.170)): _p=round(_h*PXF); PASS[_n]=(_y,_y+_p); _y+=_p+8
MD_INTER=(514,693)
def pass_():
    """braids and fringes in old gold silk, 1.06 ft along, on clear ground. Rows: PASS, name -> (top, bottom) in pixels"""
    N=1024; H=np.zeros((N,N),np.float32); A=np.zeros((N,N),np.float32); K=np.ones((N,N),np.float32); x=np.arange(N,dtype=np.float32); r=np.random.default_rng(8)
    def cord(y0,yc,w,p,s=1,z=1.):   # twisted cord
        y=np.arange(int(yc-w/2)-1,int(yc+w/2)+2); t=(y-yc)/(w/2); q=np.clip(1-t*t,0,1)**.5; tw=.62+.38*np.abs(np.sin(pi*(x[None]/p+s*t[:,None]*.55))); h=q[:,None]*tw*w*.42*z; Y=y0+y; ok=(Y>=0)&(Y<N); H[Y[ok]]=np.maximum(H[Y[ok]],h[ok]); A[Y[ok]]=np.maximum(A[Y[ok]],(np.abs(t)<1.02)[ok,None]*1.); K[Y[ok]]=np.where((np.abs(t)<1)[ok,None],(.80+.25*tw)[ok],K[Y[ok]])
    def web(y0,a,b,h0=2.,rib=5.,seed=1): # flat woven tape
        y=np.arange(a,b); q=h0+.8*np.sin(2*pi*x/rib)[None]*np.where((y//3)%2==0,1,-1)[:,None]; H[y0+a:y0+b]=np.maximum(H[y0+a:y0+b],q); A[y0+a:y0+b]=1; K[y0+a:y0+b]=.86+.06*np.sin(2*pi*x/rib)[None]*np.where((y//3)%2==0,1,-1)[:,None]+.03*pn(20,2,seed,N,b-a)
    def threads(y0,a,b,p,seed,rag=6,twist=0.):   # hanging fringe
        k=int(N/p); w=N/k; y=np.arange(a,b); l=(b-a)-rag*np.abs(np.random.default_rng(seed).normal(size=k))-1; i=(x//w).astype(int)%k; u=(x%w)/w*2-1; t=(y-a)[:,None]; sway=0; q=np.clip(1-u**2,0,1)**.5; m=(t<l[i][None])*(np.abs(u)<.93)[None]; tw=1-(.35*np.abs(np.sin(pi*(t/9.+u[None]*.5))) if twist else .12*np.sin(t*.9+i[None]*2.1)); S=slice(y0+a,y0+b); H[S]=np.maximum(H[S],m*q[None]*w*.34*tw); A[S]=np.maximum(A[S],m); K[S]=np.where(m>0,(.62+.40*q[None])*(.92+.16*np.random.default_rng(seed+1).random(k)[i][None])*tw,K[S])
    y0,y1=PASS['gimp']; h=y1-y0; [cord(y0,h*c,h*.46,N/48,s) for c,s in((.26,1),(.74,-1))]
    y0,y1=PASS['tie']; web(y0,4,112,2.,6.,4); [cord(y0,c,13,N/64,s,1.) for c,s in((8,1),(106,1))]; [cord(y0,c,8,N/80,s) for c,s in((22,-1),(92,-1))]
    Z=np.abs(((x/ (N/16))%1)*2-1); yy=np.arange(PASS['tie'][1]-y0)[:,None]
    for o,c in((0,1.),(9,.7),(-9,.7)): d=np.abs(yy-(36+42*Z[None]+o)); w=np.clip(1-(d/3.6)**2,0,1)**.5; H[y0:y1]=np.maximum(H[y0:y1],w*5.5*c+(w>0)*2); K[y0:y1]=np.where(w>.1,.90+.22*w,K[y0:y1])
    threads(y0,110,y1-y0,N/104,6,5)
    y0,y1=PASS['tass']; cord(y0,8,14,N/60,1); cord(y0,20,9,N/80,-1); p=N/18
    for i in range(18):
        c=(i+.5)*p; Y,X=np.mgrid[0:y1-y0,0:N].astype(np.float32); dx=(X-c); S=slice(y0,y1)
        for cy,rw,rh,z in((34,3.2,12,1.),(50,10.5,9.5,1.)): q=np.clip(1-(dx/rw)**2-((Y-cy)/rh)**2,0,1)**.5; H[S]=np.maximum(H[S],q*rw*.9); A[S]=np.maximum(A[S],(q>0)*1.); K[S]=np.where(q>0,.80+.22*q,K[S])
        w=8+7.5*np.clip((Y-54)/46,0,1); q=np.clip(1-(dx/w)**2,0,1)**.5*(Y>54)*(Y<100+3*np.sin(dx*1.3+i)); st=np.abs(np.sin(dx*1.15+.06*(Y-54)*np.sign(dx))); H[S]=np.maximum(H[S],q*(6+3*st)); A[S]=np.maximum(A[S],(q>.05)*1.); K[S]=np.where(q>.05,(.60+.42*st)*(.75+.3*q),K[S])
    y0,y1=PASS['gall']; h=y1-y0; web(y0,3,h-3,2.,5.,9); [cord(y0,c,12,N/70,s) for c,s in((8,1),(h-8,-1))]; [cord(y0,c,6,N/90,s) for c,s in((20,1),(h-20,-1))]; R=Rel(N,h); n=8; p=N/n
    for i in range(-1,n+1):
        s=1 if i%2 else -1; c=(i+.5)*p; T=np.linspace(0,1,20); a=s*(pi-T*pi*1.75); q=np.c_[c-(44-27*T)*np.cos(a)*1.25,h/2+(44-27*T)*np.sin(a)*.86]; R.stroke(q,(7,9,8,6),5.); [R.add(petal(*q[j],math.atan2(*(q[j+1]-q[j-1])[::-1])+g*.8,30-j*.7,13),4.,5.,cutin=.3) for j in(3,8,13) for g in(-1,1)]; R.ball(c,h/2,8,1.)
    m=np.clip(R.a,0,1); H[y0:y1]=np.maximum(H[y0:y1],R.h+m*2.5); K[y0:y1]=K[y0:y1]*(1-m)+m*(1.03+.05*np.sin(x*.9)[None])
    y0,y1=PASS['bull']; h=y1-y0; cord(y0,9,15,N/60,1); web(y0,14,34,2,5,12); cord(y0,38,9,N/80,-1); threads(y0,40,h,N/58,21,8,1.)
    y0,y1=MD_INTER; h=y1-y0; yy=np.arange(h,dtype=np.float32)[:,None]; e=39; S=slice(y0,y1)      # B-57, B-63: two woven edges with a row of tiny holes, between them two pairs of cords that cross
    web(y0,3,e,2.2,5.,31); web(y0,h-e,h-3,2.2,5.,32); [cord(y0,c,8,N/84,s) for c,s in((5,1),(e-3,-1),(h-e+3,1),(h-5,-1))]
    for c in(e*.52,h-e*.52): q=np.hypot((x[None]%(N/48))-N/96,yy-c); H[S]+=np.clip(1-np.abs(q-5.8)/2.4,0,1)*2.6; H[S]=np.where(q<3.4,0,H[S]); A[S]=np.where(q<3.4,0.,A[S])
    p=N/8; a_=h/2-e+6
    for s in(-1,1):
        for o in(-5.4,5.4): f=h/2+s*a_*np.sin(pi*x/p); sl=s*a_*pi/p*np.cos(pi*x/p); d=(yy-f[None])/np.sqrt(1+sl[None]**2)-o; q=np.clip(1-(d/5.8)**2,0,1)**.5; tw=.66+.34*np.abs(np.sin(pi*(x[None]/9.5+s*d/11.))); hh=(3.4+3.2*s*np.cos(pi*x/p)[None]+q*5.4*tw)*(q>.05); K[S]=np.where((q>.05)&(hh>H[S]),.74+.32*tw*q,K[S]); H[S]=np.maximum(H[S],hh); A[S]=np.maximum(A[S],(q>.05)*1.)
    c=(np.ones((N,N,3),np.float32)*rgb('#b9995a'))*K[...,None]; b=cv2.GaussianBlur(H,(0,0),2.2); c*=(1-np.clip((b-H)*.05,0,.35))[...,None]; ti=slice(*PASS['tie']); c[ti]=c[ti]*np.array([1.12,1.20,1.48],np.float32); c[S]=c[S]*np.array([1.10,1.17,1.42],np.float32)   # the ties are paler, like silver; the wall braid is a pale old gold
    A=np.clip(cv2.GaussianBlur(A,(0,0),.6)*1.1,0,1); q=cv2.dilate(c,np.ones((5,5),np.uint8)); c=np.where(A[...,None]>.35,c,q); out('p1_pass.png',np.dstack([c,A])); nm('p1_pass_n.png',cv2.GaussianBlur(H,(0,0),.6),.7)
def lace():
    """white linen cover of the sofa's end: crochet all round, a round of crochet let into the middle. 2.2 ft square"""
    N=1024; ppi=N/26.4; Y,X=np.mgrid[0:N,0:N].astype(np.float32); d=np.minimum(np.minimum(X,N-1-X),np.minimum(Y,N-1-Y)); al=np.ones((N,N),np.float32); t=np.ones((N,N),np.float32); n=13; p=N/n; b=165   # d: distance to the edge
    u=np.where(np.minimum(X,N-1-X)<np.minimum(Y,N-1-Y),Y,X); s=((u/p)%1)-.5; edge=30*(1-np.sqrt(np.clip(1-(s/.52)**2,0,1))); inb=(d<b); mesh=11.; gx=np.abs(((X/mesh)%1)-.5)*mesh; gy=np.abs(((Y/mesh)%1)-.5)*mesh; net=(gx>mesh/2-1.65)|(gy>mesh/2-1.65); al=np.where(inb,net*1.,1.); al=np.where(d<edge,0,al); al=np.where((d>=edge)&(d<edge+7),1.,al); al=np.where((d>b-9)&(d<b),1.,al); al=np.where((d>b-22)&(d<b-14),1.,al)
    def disc(cx,cy,r,m=None):
        q=np.hypot(X-cx,Y-cy); a=np.arctan2(Y-cy,X-cx); f=r*(.86+.14*np.abs(np.cos(3*a))); on=q<f; hole=(np.abs(q-r*.52)<r*.10)&(np.abs(np.sin(6*a))>.55); hole|=q<r*.12; al[on]=1.; al[on&hole]=0.; t[on]=(1.-.10*np.abs(np.sin(12*a))*(q>r*.6))[on]
    for i in range(n):
        c=(i+.5)*p
        for e in(48,): [disc(*q,25) for q in((c,e),(c,N-e),(e,c),(N-e,c)) if e<c<N-e or True]
        c=i*p
        if b<c<N-b: [disc(*q,21) for q in((c,102),(c,N-102),(102,c),(N-102,c))]
    q=np.hypot((X-N/2)/1.18,(Y-N/2)); a=np.arctan2(Y-N/2,(X-N/2)/1.18); R=150.; on=q<R; al=np.where(on,net*1.,al); al=np.where((np.abs(q-R)<7)|(np.abs(q-R*.80)<4),1.,al)   # the round in the middle
    pet=np.abs(np.cos(4*a))**.7*R*.70; al=np.where((q<pet)&(q>R*.16),1.,al); al=np.where((q<pet*.72)&(q>R*.30)&(np.abs(np.sin(4*a))<.16),0.,al); al=np.where((q<R*.13)&(q>R*.06),1.,al)
    for i in range(16): c=(N/2+1.18*R*.905*cos(i*pi/8),N/2+R*.905*sin(i*pi/8)); z=np.hypot(X-c[0],Y-c[1]); al=np.where((z<11)&(z>4),1.,al)
    th=.045*np.sin(2*pi*X/3.3)*np.sin(2*pi*Y/3.3)+.03*pn(1.3,1.3,3,N,N)+.02*pn(40,1.5,4,N,N)+.02*pn(1.5,40,5,N,N); lin=(d>b); st=np.where((np.abs(d-b-12)<1.6)&((X+Y)%9<5),.80,1.); c=np.ones((N,N,3),np.float32)*rgb('#ece6d8')*(np.where(lin,1.+.5*th,.95+th*1.4)*st*t)[...,None]; out('p1_lace.png',np.dstack([c,cv2.GaussianBlur(al.astype(np.float32),(0,0),.55)]))
def pleat(n='p1_pleat.jpg',col='#f6d3b2',pl=32,w=512,h=256,edge='#caa877'):
    """silk of the lamp shades in fine pleats, lit from inside. The picture carries the colour of the light"""
    x=np.arange(w,dtype=np.float32); j=np.interp(x,np.linspace(0,w,pl+1),np.linspace(0,pl,pl+1)+np.r_[0,.16*np.random.default_rng(2).normal(size=pl-1),0]); u=j%1; k=.62+.38*np.where(u<.72,np.sin(pi/2*u/.72)**.6,1-1.2*(u-.72)/.28*.8); y=np.linspace(0,1,h)[:,None]; g=.80+.30*np.exp(-((y-.58)/.34)**2); c=np.ones((h,w,3),np.float32)*rgb(col)*(k[None]*g*(1+.02*pn(1.2,14,6,w,h)))[...,None]; c[:7]*=.62; c[-9:]*=.55; out(n,c,92)
def pleat_em(): pleat('p1_pleat_em.jpg','#c4483a',28,256,128)
def cut():
    """cut glass of the ceiling bowls, lit from inside: a band of small diamonds, long flutes and a star. Across: once round. Up: from the middle of the bowl to its rim"""
    w,h=1024,512; Y,X=np.mgrid[0:h,0:w].astype(np.float32); u=X/w*32; v=1-Y/h; f=.78+.22*np.abs(np.cos(pi*X/w*16))**.5; a=(u+v*22)%1; b=(u-v*22)%1; d=np.minimum(np.minimum(a,1-a),np.minimum(b,1-b)); dia=.62+.75*np.clip(d/.30,0,1)*(.75+.35*(a>b)); st=.60+.55*np.abs(((X/w*24)%1)-.5)*2; m1=np.clip((v-.52)/.01,0,1)*np.clip((.90-v)/.01,0,1); m0=np.clip((.16-v)/.01,0,1); k=f*(1-m1-m0)+dia*m1+st*m0; k=np.where((np.abs(v-.52)<.010)|(np.abs(v-.90)<.010)|(np.abs(v-.16)<.008),.55,k); c=np.ones((h,w,3),np.float32)*rgb('#ffe6c2')*(k*(.86+.16*pn(40,40,5,w,h)*.3))[...,None]; out('p1_cut.jpg',c,92)
def mahog():
    """dark polished mahogany: ribbon stripe with a fiddle mottle, 4 ft along the grain by 2 ft"""
    N=1024; Y=np.arange(N)[:,None]/N; a=warp(pn(330,6,111)*.45+pn(460,16,112)*.6,0*Y,pn(260,90,113)*13); rib=np.sin(2*pi*Y*13+pn(220,120,114)*1.7+pn(90,20,115)*.5); mot=warp(pn(9,26,116),pn(70,40,117)*8,pn(60,40,118)*5); mot=np.sign(mot)*np.abs(mot)**.85*np.clip(.35+.6*pn(150,60,119),0,1.3); t=.48+.11*a+.10*rib+.085*mot+.03*pn(60,1.5,120); c=ramp(t,[(0,'#25100b'),(.3,'#421b11'),(.52,'#5c2919'),(.74,'#773a22'),(1,'#98532f')])
    p=np.clip(pn(15,.8,121)*pn(8,.7,122)-1.7,0,1); out('p1_mahog.jpg',c*(1-.40*p[...,None])*(1+.02*pn(2,.8,123)[...,None]))
def em_pelm():
    """pelmet of the canopy: plain stuff a tone darker than the silk, braid along the top and in scallops that end in little scrolls, a dark band under it, braid and a short fringe along the edge. One period: half a wide scallop, a small one, half a wide one: 1.44 by .80 ft"""
    w,h=1024,569; F=w/1.44; X=np.arange(w)/F; c1,c2=.545,.895; q=lambda x:np.where(x<c1,(x/c1),np.where(x<c2,np.abs((x-(c1+c2)/2)/((c2-c1)/2)),(1.44-x)/(1.44-c2))); u=q(X); small=(X>c1)&(X<c2)
    low=np.where(small,.560+.070*np.sqrt(np.clip(1-u**2,0,1)),.560+.160*np.sqrt(np.clip(1-u**2.4,0,1))); Y,XX=np.mgrid[0:h,0:w].astype(np.float32)/F; r=Rel(w,h)
    f=.5+.5*np.cos(XX*F*.55); fr=(Y>low[None])&(Y<low[None]+.036+.006*np.sin(XX*260)*np.sin(XX*77)); al=((Y<low[None])|(fr&(f>.22))).astype(np.float32); base=np.ones((h,w,3),np.float32)*rgb('#7f2a35'); rib=np.sin(2*pi*Y*F/4.2)*.035+np.sin(2*pi*XX*F/3.6)*.02+.02*pn(60,1.4,41,w,h)+.02*pn(1.4,60,42,w,h)
    U=[];
    for a,b,d in((-c1,c1,.590),(c1,c2,.520),(c2,1.44+c1,.590)):   # the inner braid
        k=(b-a)/2; m=(a+b)/2; e=k-.040; t=np.linspace(-1,1,41); C=np.c_[m+e*np.sin(t*pi/2),(.455+(d-.455)*np.cos(t*pi/2)**.72)]; S=[np.c_[m+s*(e-.030+.032*np.cos(v)),.432+.034*np.sin(v)-.006*v] for s in(-1,1) for v in[np.linspace(.35,-pi*1.35,16)]]; U.append((C,S))
    dark=np.zeros((h,w),np.float32); in_=np.zeros((h,w),np.uint8)
    for C,S in U: cv2.fillPoly(in_,[np.round(np.r_[C,[(C[-1,0]+.05,.40),(C[-1,0]+.05,-.1),(C[0,0]-.05,-.1),(C[0,0]-.05,.40)]]*F*16).astype(np.int32)],255,AA,4)
    dark=1-in_.astype(np.float32)/255; col=lay(base,dark*(Y<low[None]),'#3f141b')*(1+rib)[...,None]
    def braid(P,wd,seed=0):   # two rows of small beads along a path
        P=np.asarray(P,float)*F; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=int(s[-1]/(wd*F*.52)); t=(np.arange(n)+.5)/n*s[-1]; p=np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]; g=np.gradient(p,axis=0); g/=np.linalg.norm(g,axis=1,keepdims=True)+1e-9
        for (x,y),(gx,gy) in zip(p,g):
            for k in(-1,1): c=(x-gy*k*wd*F*.25,y+gx*k*wd*F*.25); r.add(rot([(wd*F*.27*cos(v),wd*F*.21*sin(v)) for v in np.linspace(0,2*pi,13)[:-1]],math.atan2(gy,gx)+.5*k,*c),wd*F*.2,4.,1.5)
    for C,S in U: braid(C,.026); [braid(s_,.022) for s_ in S]
    braid([(-.02,.052),(1.46,.052)],.032); braid(np.c_[X[::6],low[::6]-.018],.034)
    for x in(c1,c2): r.ball(x*F,.330*F,.027*F,1.2,2.); r.ringr(x*F,.330*F,.017*F,5,3.,5.)
    g=np.clip(r.a,0,1)*(Y<low[None]+.004); fg=(fr&(Y>low[None]))*1.; gold=rgb('#bb9c60'); k=cv2.GaussianBlur(r.h,(0,0),2.); sh=np.clip(1-(k-r.h)*.10,.45,1.1); col=col*(1-.45*np.clip(cv2.GaussianBlur(g,(0,0),4.)-g,0,1))[...,None]; col=lay(col,g,gold*1.)*np.where(g>.4,sh,1.)[...,None]; col=lay(col,fg.astype(np.float32),gold*.86)*np.where(fg>0,.70+.35*f,1.)[...,None]
    fold=0; nb=cv2.GaussianBlur(r.h,(0,0),.7)+.35*np.sin(2*pi*Y*F/4.2)*(1-g); out('p1_em_pelm.png',np.dstack([np.clip(col,0,1),cv2.GaussianBlur(al,(0,0),.6)])); nm('p1_em_pelm_n.png',nb.astype(np.float32),.7)
# ================ patterns recovered from the photographs of March 1912
def src(n,w,h,blur=0.):
    """a recovered pattern, 0 dark to 1 light, brought to w by h without a seam"""
    a=cv2.imread(T+f'p1_src_{n}.png',0).astype(np.float32)/255; H,W=a.shape; p=12; a=np.pad(a,p,mode='wrap'); a=cv2.GaussianBlur(a,(0,0),blur) if blur else a; kx,ky=w/W,h/H; x,y=np.meshgrid((np.arange(w)+.5)/kx-.5+p,(np.arange(h)+.5)/ky-.5+p); return cv2.remap(a,x.astype(np.float32),y.astype(np.float32),cv2.INTER_CUBIC)
def step(a,t,k): q=np.clip((a-t)*k+.5,0,1); return (q*q*(3-2*q)).astype(np.float32)
def crisp(a,t,k,s=1.6): return step(cv2.GaussianBlur(step(a,t,k),(0,0),s),.5,2.6)      # smooth outlines, as a point paper draws them
def qa_silk():
    """B-60: large damask of palmettes, scrolling acanthus and a scale ground, 24 by 26.9 in; light figure on a darker ground of the same silk. Gold for B-60, purple for C-65"""
    f=crisp(src('qa',1024,1152,.8),.50,5.); damask('qa_silk',f,'#b48e49','#dcc181',24.,26.9,(.075,-.105),(0,0),40,34,.050,1.2); up,lv=yarn(1024,1152,480,456); g=cv2.GaussianBlur(f,(0,0),.7); c=lay(np.ones((1152,1024,3),np.float32)*rgb('#573a58'),g,'#8b6689')*(1+.05*(up*(1-g)+lv*g)+.018*pn(70,2.,31,1024,1152)*(1-g))[...,None]; out('p1_qa_silk2.jpg',c)
def l6_silk():
    """B-58: ovals with a bunch of flowers, a wreath of leaves below, swags of beads; every other row is turned about. 6 by 16 in, darker figure on light, the ring round each oval in a tone between"""
    a=src('l6',576,1536,.6); f=1-crisp(a,.40,6.,1.1); m=step(-cv2.GaussianBlur(a,(0,0),5.),-.60,14.)*(1-f); Y,X=np.mgrid[0:1536,0:576]; hat=((X+Y)//2%3==0)*.55+.25
    def ring(c): return lay(c,(m*hat).astype(np.float32),'#b89b5c')
    damask('l6_silk',f,'#dfcb95','#ab8a49',6.,16.,(.080,-.105),(0,0),84,64,.045,1.0,ring)
def nap(w,h,seed,k=1.): return (.5*pn(1.5,1.5,seed,w,h)+.35*pn(3.,2.,seed+1,w,h)+.5*pn(60,40,seed+2,w,h)*k).astype(np.float32)
def velours(n,f,ground,pile,W,H,ribs=22,emb=2.2,seed=61,extra=None,lean=(-.05,.07)):
    """figured velvet: pile stands where f is 1, a ribbed silk or wool ground shows elsewhere"""
    h,w=f.shape; g=cv2.GaussianBlur(f,(0,0),.9); y=np.arange(h)[:,None]*np.ones((1,w)); rib=np.sin(2*pi*y/h*round(ribs*H)); x=np.arange(w)[None]*np.ones((h,1)); fl=np.sin(2*pi*x/w*round(30*W)); N_=nap(w,h,seed); e=np.clip(cv2.GaussianBlur(f,(0,0),4.)-.5,-.5,.5)
    c=lay(np.ones((h,w,3),np.float32)*rgb(ground)*(1+.075*rib+.03*fl)[...,None],g,'#000000')+g[...,None]*(np.ones((h,w,3),np.float32)*rgb(pile))*(1+.16*N_-.22*e)[...,None]; c=c if extra is None else extra(c); out(f'p1_{n}.jpg',np.clip(c*(1+.02*pn(90,60,seed+5,w,h))[...,None],0,1).astype(np.float32),92)
    nm(f'p1_{n}_n.png',(cv2.GaussianBlur(f,(0,0),2.2)*emb*2.2+.55*N_*g+.20*rib*(1-g)).astype(np.float32),.8,0*g,lean[0]*(1-g)+lean[1]*g)
def od_velv():
    """B-59: Utrecht velvet, dense flowers and curling leaves in dark pile on a light ground, 27 by 20.3 in"""
    f=1-crisp(src('od',1536,1152,.7),.47,5.,1.3); velours('od_velv',f,'#a8915a','#474528',27.,20.3)
def floor_(n,srcn,cx,cy,rx,ry,cols,W,H,t=(.47,),seed=11,flipv=False,px=1024,py=None,w0=None):
    """a carpet from a recovered pattern: cx by cy tufts to a repeat, rx by ry repeats to a picture of W by H inches"""
    a=src(srcn,cx*8,cy*8,.5); q=cv2.resize(a,(cx,cy),interpolation=cv2.INTER_AREA); q=(q-q.min())/(np.ptp(q)+1e-6); q=np.tile(q,(ry,rx)); C,R_=cx*rx,cy*ry; py=py or px; c=np.ones((R_,C,3),np.float32)*rgb(cols[0])
    for lim,k in zip(t,cols[1:]): c=lay(c,(q<lim).astype(np.float32),k)
    r=np.random.default_rng(seed); c=c*(1+.045*r.normal(size=(R_,C,1)).astype(np.float32)); jx,jy=pn(5,5,seed+1,px,py)*1.6,pn(5,5,seed+2,px,py)*1.6; y,x=np.mgrid[0:py,0:px].astype(np.float32); u=(x+jx)*C/px; v=(y+jy)*R_/py; b=np.pad(c,((2,2),(2,2),(0,0)),mode='wrap'); big=cv2.remap(b,(u-.5+2).astype(np.float32),(v-.5+2).astype(np.float32),cv2.INTER_LINEAR); T_=np.abs(np.sin(pi*u))**.6*np.abs(np.sin(pi*v))**.6
    out(n,big*(.80+.27*T_+.04*pn(1.2,1.2,seed+4,px,py)+.02*pn(90,60,seed+5,px,py))[...,None],91); print('   tufts',C,R_,'dark',round(float((q<t[0]).mean()),2))
def carps():
    """the carpets of B-60, B-58, B-59, B-57: pattern from the photographs, colours a guess: two tones of one colour, as in the period rooms"""
    floor_('p1_qa_carp.jpg','qac',36,36,4,4,['#c8b999','#93805c','#84714f'],16,16,(.50,.30),21); floor_('p1_l6_carp.jpg','l6c',18,18,8,8,['#b7a988','#7f7253'],16,16,(.42,),31); floor_('p1_od_carp.jpg','odc',88,74,2,2,['#7d6d47','#61563a','#484029'],19.6,16.5,(.57,.36),41,px=1280,py=1080)
    for n,cols,sd in(('p1_do_carp.jpg',['#4a4a35','#7b7551','#2a2b20','#8f8760'],51),('p1_ds_carp.jpg',['#99998d','#bdbbaa','#74766f','#c9c6b4'],55)): lozenge(n,cols,sd)
def lozenge(n,cols,seed,px=1024):
    """B-57: small flowers of four light petals, between them dark eyes in a light ring; 1.5 in, set diagonally. 16 tufts to a repeat, 8 repeats (12 in) to a picture"""
    k=16; Y,X=np.mgrid[0:k,0:k]; c=np.zeros((k,k),int)
    def put_(cx,cy,P,v):
        for x,y in P: c[(cy+y)%k,(cx+x)%k]=v
    for cx,cy in((4,4),(12,12)): put_(cx,cy,[(2,-1),(3,-2),(2,-2),(-2,1),(-3,2),(-2,2),(-1,-2),(-2,-3),(-2,-2),(1,2),(2,3),(2,2)],3); put_(cx,cy,[(0,0),(1,0),(0,1),(-1,0),(0,-1)],2)
    for cx,cy in((12,4),(4,12)): put_(cx,cy,[(-3,-1),(-3,0),(-3,1),(3,-1),(3,0),(3,1),(-1,-3),(0,-3),(1,-3),(-1,3),(0,3),(1,3),(-2,-2),(2,2),(-2,2),(2,-2)],1); put_(cx,cy,[(-1,-1),(0,-1),(1,-1),(-1,0),(1,0),(-1,1),(0,1),(1,1),(-2,0),(2,0),(0,-2),(0,2)],2); put_(cx,cy,[(0,0)],1)
    c=np.tile(c,(8,8)); C=c.shape[0]; col=np.array([rgb(q) for q in cols],np.float32)[c]; r=np.random.default_rng(seed); col=col*(1+.05*r.normal(size=(C,C,1)).astype(np.float32)); jx,jy=pn(5,5,seed+1,px,px)*1.4,pn(5,5,seed+2,px,px)*1.4; y,x=np.mgrid[0:px,0:px].astype(np.float32); u=(x+jx)*C/px; v=(y+jy)*C/px; b=np.pad(col,((2,2),(2,2),(0,0)),mode='wrap'); big=cv2.remap(b,(u+1.5).astype(np.float32),(v+1.5).astype(np.float32),cv2.INTER_LINEAR); t=np.abs(np.sin(pi*u))**.6*np.abs(np.sin(pi*v))**.6; out(n,big*(.80+.27*t+.04*pn(1.2,1.2,seed+4,px,px)+.02*pn(90,60,seed+5,px,px))[...,None],91)
# ================ seat cloths and cushions, drawn from the enlarged photographs
def ribbed(f,W,p=.14):
    """leaves shaded with fine ribs that follow their outline, as on the pressed velvet of B-60"""
    k=f.shape[1]/W; d=cv2.distanceTransform((f>.5).astype(np.uint8),cv2.DIST_L2,5)/k; return .5+.5*np.cos(2*pi*d/p)
def qa_velv():
    """B-60, sofa and chairs: pressed velvet. Curling leaves and flowers all over, almost touching, filled with ribs that follow their edge; the ground pressed flat and shining in the narrow lanes between. 10 by 12 in, half drop, the two sides alike"""
    W,H=10.,12.; w,h=768,922; P=Pen(W,H,w,h); g=.055
    def M_(q,cx,s): q=np.array(q,float).copy(); q[:,0]=cx+s*q[:,0]; return q if s>0 else q[::-1]
    for cx,cy in((0,0),(W/2,H/2)):
        for s_ in(1,-1):      # fill first, large leaves later: what is drawn later lies on top
            L=[((2.35,-4.9),1.15,1.9,1.15,.15),((1.0,-4.3),.35,1.7,1.0,.2),((3.5,-3.6),2.3,1.7,1.0,-.2),((3.6,2.9),1.2,1.8,1.1,-.2),((1.6,4.3),-.2,1.8,1.1,.25),((2.9,4.4),.9,1.6,1.0,.2),
               ((.25,1.4),1.05,2.9,1.5,.22),((1.55,1.9),.55,2.3,1.3,.28),((3.05,.2),-.25,2.0,1.35,-.3),((2.8,-1.3),-1.0,2.1,1.3,-.28),((1.5,-1.9),-1.9,2.0,1.25,-.22),((.6,-.7),-2.35,1.4,1.0,-.2),((.35,.2),-.65,2.3,1.35,.3)]
            for (x,y),a_,l,wd,bd in L: P.cut(M_(acanth(x,cy+y,a_,l,wd,bd,4,.26),cx,s_),g)
            P.cut(M_(sw(crom_([(.12,cy+1.2),(1.0,cy+1.7),(2.3,cy+1.5),(3.0,cy+.3),(2.4,cy-.9),(1.35,cy-.75),(1.15,cy+.05),(1.75,cy+.35)],9),(.10,.34,.46,.46,.40,.30,.22,.10)),cx,s_),g); P.cut(bloom(cx+s_*1.78,cy-.02,.50,6,.3,.24),g); P.dot(cx+s_*1.78,cy-.02,.17,0)
        for a_,l,wd in((-pi/2+.95,1.9,1.0),(-pi/2-.95,1.9,1.0),(-pi/2+.48,2.4,1.05),(-pi/2-.48,2.4,1.05),(-pi/2,2.9,1.2)): P.cut(acanth(cx,cy-1.9,a_,l,wd,0.,4,.24),g)
        P.cut(bloom(cx,cy+2.6,.85,8,.2,.2),g); P.dot(cx,cy+2.6,.24,0); P.cut(leaf(cx,cy+1.5,-pi/2,1.7,.9),g); P.cut(leaf(cx,cy+3.4,pi/2,1.3,.7),g)
    f=P.out(); rb=ribbed(f,W,.135); F=np.clip(cv2.GaussianBlur(f,(0,0),.8),0,1); N_=nap(w,h,71); c=lay(np.ones((h,w,3),np.float32)*rgb('#b8a06a')*(1+.03*N_)[...,None],F,'#000000')+F[...,None]*rgb('#806a3c')*(.80+.40*rb+.12*N_)[...,None]; print('figure',round(float(f.mean()),2)); out('p1_qa_velv.jpg',c.astype(np.float32),92); nm('p1_qa_velv_n.png',(F*3.2+1.5*rb*F+.5*N_*F).astype(np.float32),.7,0*F,.075*(1-F)-.05*F)
def l6_velv():
    """B-58, sofa and chairs: a trellis of leafy ribbon with two small sprigs in every diamond, fine level ribs on the ground. 3.4 by 4.6 in"""
    W,H=3.4,4.6; A=Pen(W,H,512,692); B=Pen(W,H,512,692)
    for s in(-1,1):
        L=math.hypot(W,H); t=np.array([s*W,H])/L; n_=np.array([-t[1],t[0]]); o=np.array([0 if s>0 else W,0.]); A.line([o-t,o+t*(L+1)],.05); A.line([o-t+n_*.15,o+t*(L+1)+n_*.15],.030); A.line([o-t-n_*.15,o+t*(L+1)-n_*.15],.030); m=18
        for i in range(m): p=o+t*L*(i+.5)/m; a=math.atan2(t[1],t[0]); [A.fill(petal(*(p+n_*k*.01),a+k*.75,.26,.10)) for k in(-1,1)]
    for x,y in((W/2,0),(0,H/2)):
        for q,e in((-.42,1),(.42,-1)):
            c=(x+q,y+q*.25); B.line(crom_([(c[0]-e*.05,c[1]+.42),(c[0]+e*.03,c[1]+.1),(c[0],c[1]-.12)],6),.035); B.fill(bloom(c[0],c[1]-.22,.15,5,.2,.3)); [B.fill(petal(c[0]+e*.0,c[1]+.12+k*.10,-pi/2+k2*.95,.27,.10)) for k,k2 in((0,1),(0,-1),(1.4,1),(1.4,-1))]
    a,b=A.out(),B.out(); f=np.maximum(a,b); velours('l6_velv',f,'#d3c49c','#86754a',W,H,14,1.5,81)
def l6_cush():
    """B-58, loose cushions: white silk with a lattice of laurel sprays, small roses where they cross and beside them. 5.2 in"""
    W=5.2; A=Pen(W,W,640); B=Pen(W,W,640); r=np.random.default_rng(4)
    for s in(-1,1):
        t=np.array([s,1.])/2**.5; n_=np.array([-t[1],t[0]]); L=W*2**.5; o=np.array([0 if s>0 else W,0.]); m=26; A.line([o-t,o+t*(L+1)],.022)
        for i in range(m): p=o+t*L*(i+.3)/m; a=math.atan2(t[1],t[0]); [A.fill(leaf(p[0],p[1],a+k*(.55+.08*r.normal()),.40,.125,k*.1)) for k in(-1,1)]
    for x,y in((0,0),(W/2,W/2)):
        for q in range(7): a=q*2*pi/7+.4; c=(x+.62*cos(a)*(.7+.4*(q%2)),y+.62*sin(a)*(.7+.4*(q%2))); B.fill(bloom(*c,.17,5,a,.25)); B.dot(*c,.05,0); [A.fill(leaf(c[0],c[1],a+k,.34,.12)) for k in(-.7,.6)]
    a,b=cv2.GaussianBlur(A.out(),(0,0),.6),cv2.GaussianBlur(B.out(),(0,0),.6); up,lv=yarn(640,640,220,190); c=lay(lay(np.ones((640,640,3),np.float32)*rgb('#efe7d3')*(1+.02*up+.015*lv)[...,None],a,'#a69a6e'),b,'#b98f7c'); out('p1_l6_cush.jpg',c*(1+.012*pn(60,2,6,640,640))[...,None],93)
def od_tap():
    """B-59, tub chair and sofa: flower baskets hung in a frame of thin scrolling line, pale on a dark ground. 11 by 13 in, half drop"""
    W,H=11.,13.; A=Pen(W,H,768,908); B=Pen(W,H,768,908)
    def ring_(x,y,r,n=5,a0=.2): A.line(bloom(x,y,r,n,a0,.28),.055,255,True); A.dot(x,y,r*.28)
    def motif(cx,cy):
        q=[(cx-1.05,cy-.55),(cx+1.05,cy-.55),(cx+.62,cy+.55),(cx-.62,cy+.55)]; A.line(q,.075,255,True)
        for i in range(-4,9): A.line([(max(cx-1.0,min(cx+1.0,cx-1.6+i*.42)),cy-.55),(max(cx-.6,min(cx+.6,cx-.9+i*.42-.35)),cy+.55)],.035); A.line([(max(cx-1.0,min(cx+1.0,cx-1.6+i*.42)),cy-.55),(max(cx-.6,min(cx+.6,cx-.9+i*.42+.55)),cy+.55)],.035)
        for x,y,r in((-1.15,-1.05,.42),(-.35,-1.35,.50),(.55,-1.30,.46),(1.25,-.95,.38),(-.05,-2.05,.36),(-1.75,-.35,.30),(1.80,-.30,.30)): ring_(cx+x,cy+y,r)
        for s in(-1,1):
            for x,y,a,l in((-.95,-1.75,-2.2,.75),(-1.75,-.95,-2.8,.8),(-2.05,-.2,2.7,.7),(-.35,-2.4,-1.8,.7)): A.line(leaf(cx-s*x if s<0 else cx+x,cy+y,a if s>0 else pi-a,l,.30,.1),.05,255,True)
            A.line(crom_([(cx,cy+.80),(cx+s*.9,cy+.95),(cx+s*1.5,cy+.55),(cx+s*1.35,cy+1.25),(cx+s*.65,cy+1.55),(cx,cy+1.35)],8),.075); [A.line([(cx+s*u,cy+1.28+.12*abs(u)),(cx+s*u*1.12,cy+1.0)],.04) for u in(.25,.5,.75,1.0)]
            A.line(crom_([(cx,cy+1.6),(cx+s*.42,cy+1.95),(cx+s*.30,cy+2.45),(cx,cy+2.75)],8),.065); A.line(crom_([(cx+s*.1,cy+2.1),(cx+s*.75,cy+2.35),(cx+s*.95,cy+2.05)],6),.05)
            # the line that frames it and ties the baskets together
            B.line(crom_([(cx+s*W/2,cy-H/2+3.1),(cx+s*(W/2-.9),cy-H/2+3.6),(cx+s*(W/2-1.9),cy-H/2+3.3),(cx+s*(W/2-2.1),cy-2.1),(cx+s*3.0,cy-1.2),(cx+s*2.9,cy+.3),(cx+s*3.3,cy+1.2),(cx+s*2.6,cy+2.2),(cx+s*1.7,cy+2.6),(cx+s*1.5,cy+3.4),(cx+s*.7,cy+3.9),(cx,cy+3.55)],10),.075)
            B.line(crom_([(cx+s*3.3,cy+1.2),(cx+s*3.8,cy+1.0),(cx+s*3.7,cy+.6),(cx+s*3.4,cy+.75)],8),.055); ring_(cx+s*2.2,cy+3.15,.26)
    motif(W/2-2.75,H/2-3.4); motif(W/2+2.75,H-3.4+0.)
    for x,y in((W/2-2.75,H/2-3.4+W*.0+5.55),(W/2+2.75,H-3.4+5.55)):      # a small nosegay in the gap between two baskets
        ring_(x,y,.40,6); [ring_(x+s*.72,y+.35,.27) for s in(-1,1)]; [A.line(leaf(x+s*.30,y-.35,-pi/2+s*.55,.85,.30,s*.1),.05,255,True) for s in(-1,1)]; A.line([(x,y+.40),(x,y+1.25)],.05); [A.line(crom_([(x,y+.95),(x+s*.45,y+.95),(x+s*.62,y+1.25),(x+s*.35,y+1.35)],6),.05) for s in(-1,1)]
    f=np.maximum(A.out(),B.out()); g=1-f; velours('od_tap',g,'#d2c194','#4d432b',W,H,18,1.6,91)
def do_seat():
    """B-57, chairs and sofa: dark velvet with a net of six-sided cells .98 in across, light lines, a small ring of petals in each. 1.70 by 1.96 in"""
    a=.98; S=a/3**.5; W,H=3*S,2*a; L=Pen(W,H,384,444); C=[(0,0),(0,a),(1.5*S,a/2),(1.5*S,1.5*a)]
    for x,y in C: L.line([(x+S*cos(k*pi/3),y+S*sin(k*pi/3)) for k in range(6)],.060,255,True); L.line([(x+.185*cos(t),y+.215*sin(t)) for t in np.linspace(0,2*pi,25)[:-1]],.055,205,True); [L.dot(x+.30*cos(k*pi/3+.52),y+.32*sin(k*pi/3+.52),.030,120) for k in range(6)]
    f=1-L.out(); velours('do_seat',f,'#97895a','#2f3323',W,H,30,1.3,101)
def twig(P,x,y,a,k=1.,v=255):
    """a sprig: two leaves, a stalk and three buds"""
    q=lambda u,w:(x+k*(u*cos(a)-w*sin(a)),y+k*(u*sin(a)+w*cos(a))); P.line([q(-.30,0),q(.12,0)],.035*k,v); [P.fill(leaf(*q(-.12,0),a+s*.95,.30*k,.12*k,s*.1),v) for s in(-1,1)]; [P.dot(*q(u,w),.062*k,v) for u,w in((.20,0),(.10,.13),(.10,-.13))]
def do_cush():
    """B-57, cushion: white silk with pairs of small sprigs where the lines of a fine lattice cross. 2.9 by 2.6 in"""
    W,H=2.9,2.6; A=Pen(W,H,448,400); B=Pen(W,H,448,400); [B.line([(0 if s>0 else W,-.0),(W if s>0 else 0,H)],.022) for s in(1,-1)]
    for x,y in((0,0),(W/2,H/2)): twig(A,x-.20,y+.03,-2.2,1.05); twig(A,x+.24,y+.0,-.75,1.05)
    a,b=cv2.GaussianBlur(A.out(),(0,0),.6),cv2.GaussianBlur(B.out(),(0,0),.7); up,lv=yarn(448,400,122,96); c=lay(lay(np.ones((400,448,3),np.float32)*rgb('#ece4cf')*(1+.02*up+.018*lv)[...,None],b*.45,'#b3a888'),a,'#7d7a5a'); out('p1_do_cush.jpg',c,93)
def ds_seat():
    """B-63, chairs and sofa: pale stuff with a tiny sprig. 1.5 by 1.7 in"""
    W,H=1.5,1.7; A=Pen(W,H,384,436); [twig(A,x,y,a,.85) for x,y,a in((.375,.42,-1.2),(1.125,1.27,-1.9))]; a=cv2.GaussianBlur(A.out(),(0,0),.7); up,lv=yarn(384,436,56,60); c=lay(np.ones((436,384,3),np.float32)*rgb('#d6d1c2')*(1+.035*up+.035*lv)[...,None],a,'#a3a294'); out('p1_ds_seat.jpg',c*(1+.02*pn(1.4,1.4,7,384,436))[...,None],93)
def ds_cush():
    """B-63, cushion: a white lattice with a dark square in every opening. 1.2 in"""
    W=1.2; A=Pen(W,W,256); [A.fill([(x+.20*cos(t),y+.20*sin(t)) for t in(0,pi/2,pi,3*pi/2)]) for x,y in((0,0),(W/2,W/2),(W/2,0),(0,W/2))]; a=cv2.GaussianBlur(A.out(),(0,0),.7); up,lv=yarn(256,256,48,42); out('p1_ds_cush.jpg',lay(np.ones((256,256,3),np.float32)*rgb('#ddd8c8')*(1+.03*up+.03*lv)[...,None],a,'#2f3638'),93)
def qa_cush():
    """B-60, the light cushion: damask with the drawing of the walls at half the size, much paler. 12 by 13.4 in"""
    f=crisp(src('qa',768,860,.8),.50,5.); damask('qa_cush',f,'#d3c194','#ece1bf',12.,13.4,(.075,-.105),(0,0),60,50,.045,1.1)
def shade_():
    """plain silk of the lamp shades with the light behind it: brightest at the height of the bulb, slubs in the thread. The last eighth is a brighter glass"""
    w=256; r=np.random.default_rng(8); Y,X=np.mgrid[0:w,0:w].astype(np.float32)/w; g=.62+.38*np.exp(-((Y-.58)/.30)**2)-.16*np.abs(X*2-1)**3; t=pn(1.2,26,3,w,w)*.030+pn(26,1.2,4,w,w)*.030; out('p1_shade.jpg',np.clip((np.ones((w,w,3),np.float32)*np.array([1.,.80,.50],np.float32))*(g+t)[...,None]**np.array([.8,1.,1.25],np.float32),0,1).astype(np.float32),92)
def lace_od():
    """B-59: linen cover of the sofa's end with a crocheted border in scallops; let into its middle a six-sided piece of strapwork, a star of interlaced bands. 2.2 ft square"""
    N=1024; S=2; M_=N*S; Y,X=np.mgrid[0:N,0:N].astype(np.float32); d=np.minimum(np.minimum(X,N-1-X),np.minimum(Y,N-1-Y)); b=104; mesh=10.; gx=np.abs(((X/mesh)%1)-.5)*mesh; gy=np.abs(((Y/mesh)%1)-.5)*mesh; net=(gx>mesh/2-1.5)|(gy>mesh/2-1.5); al=np.where(d<b,0,1.); n=16; p=N/n
    def ring_(cx,cy,r,w): q=np.hypot(X-cx,Y-cy); a=np.arctan2(Y-cy,X-cx); return (np.abs(q-r)<w)|((q<r)&(np.abs(np.sin(4*a))*q<1.6))|(q<r*.30)
    for i in range(n):
        c=(i+.5)*p
        for q in((c,34),(c,N-34),(34,c),(N-34,c)): al=np.where(ring_(*q,27,3.4),1.,al)
        for q in((c,77),(c,N-77),(77,c),(N-77,c)): al=np.where(ring_(*q,17,2.6),1.,al)
    al=np.where((np.abs(d-58)<2.2)|((d>b-11)&(d<b)),1.,al)
    k=N/2.2; H=[(0,-.41),(.31,-.24),(.31,.24),(0,.41),(-.31,.24),(-.31,-.24)]; P=lambda V,z=1.:[(M_/2+x*z*k*S,M_/2+y*z*k*S) for x,y in V]; I=np.zeros((M_,M_),np.uint8); L=lambda V,w,v,c=True:cv2.polylines(I,[np.round(np.array(V)*16).astype(np.int32)],c,v,w,cv2.LINE_AA,4)
    hexm=np.zeros((M_,M_),np.uint8); cv2.fillPoly(hexm,[np.round(np.array(P(H))*16).astype(np.int32)],255,cv2.LINE_AA,4); L(P(H,.97),30,255); L(P(H,.80),9,255)
    for z,V in((1.,[(0,-.31),(.215,.10),(-.215,.10)]),(1.,[(0,.31),(-.215,-.10),(.215,-.10)]),(1.,[(-.10,-.20),(.10,-.20),(.10,.20),(-.10,.20)]),(1.,[(.20*cos(t),.15*sin(t)) for t in np.linspace(0,2*pi,40)[:-1]])): L(P(V,z),30,0); L(P(V,z),19,255); L(P(V,z),4,150)
    f=lambda a:cv2.resize(a,(N,N),interpolation=cv2.INTER_AREA).astype(np.float32)/255; hx,I_=f(hexm),f(I); al=np.where(hx>.5,1.,al)
    th=.045*np.sin(2*pi*X/3.3)*np.sin(2*pi*Y/3.3)+.03*pn(1.3,1.3,3,N,N)+.02*pn(40,1.5,4,N,N)+.02*pn(1.5,40,5,N,N); lin=(d>b)&(hx<.5); st=np.where((np.abs(d-b-12)<1.6)&((X+Y)%9<5),.80,1.); c=lay(np.ones((N,N,3),np.float32)*rgb('#ece6d8'),np.clip(hx*(1-I_)-.0,0,1),'#a99c80')*(np.where(lin,1.+.5*th,.94+th*1.4)*st*(1-.30*np.clip(cv2.GaussianBlur(I_,(0,0),3.)-I_,0,1)*hx))[...,None]; out('p1_lace_od.png',np.dstack([c,cv2.GaussianBlur(al.astype(np.float32),(0,0),.55)]))
def od_cush():
    """B-59: the pale cushion at the open end, cream silk with faint scattered flowers (10 in); the dark one at the raised end, small flowers close together (7 in)"""
    W=10.; A=Pen(W,W,640); B=Pen(W,W,640); r=np.random.default_rng(12)
    for x,y,a in((2.2,2.0,.4),(7.2,3.3,2.2),(4.6,7.2,3.6),(9.2,8.4,5.0),(1.2,6.0,1.2)):
        A.line(bloom(x,y,.80,6,a,.24),.06,255,True); A.line(bloom(x,y,.42,6,a+.5,.22),.05,255,True); A.dot(x,y,.14); q=crom_([(x+.8*cos(a),y+.8*sin(a)),(x+1.7*cos(a+.35),y+1.7*sin(a+.35)),(x+2.3*cos(a-.1),y+2.3*sin(a-.1))],6); B.line(q,.07); e=(x+2.5*cos(a-.1),y+2.5*sin(a-.1)); A.line(bloom(*e,.36,5,a,.25),.05,255,True)
        for t,k in((.35,1),(.62,-1),(.8,1)): i=int(t*(len(q)-1)); B.fill(leaf(q[i][0],q[i][1],a+k*1.0,.78,.32,.1*k))
        for k in(-1,1): B.fill(leaf(x-.7*cos(a+k*.5),y-.7*sin(a+k*.5),a+pi+k*.5,.8,.34,.1*k))
    a,b=cv2.GaussianBlur(A.out(),(0,0),.9),cv2.GaussianBlur(B.out(),(0,0),.9); up,lv=yarn(640,640,420,360); c=lay(lay(np.ones((640,640,3),np.float32)*rgb('#ebe2cc')*(1+.018*up+.015*lv)[...,None],b*.55,'#b9b28e'),a*.75,'#b08a6e'); out('p1_od_cush.jpg',c*(1+.012*pn(60,2,6,640,640))[...,None],92); nm('p1_od_cush_n.png',(cv2.GaussianBlur(np.maximum(a,b),(0,0),1.2)*1.0+.10*up+.10*lv).astype(np.float32),.8)
    W=7.; A=Pen(W,W,512); B=Pen(W,W,512); D=Pen(W,W,512); r=np.random.default_rng(31); n=6
    for i in range(n):
        for j in range(n):
            x,y=(i+.5+(.5 if j%2 else 0))*W/n+.10*r.normal(),(j+.5)*W/n+.10*r.normal(); a=r.random()*6.28; q=(.40,.27,.33)[(i*2+j)%3]; m=5+(i+j)%3
            B.line(crom_([(x,y),(x+.42*cos(a+1),y+.42*sin(a+1)),(x+.86*cos(a+.5),y+.86*sin(a+.5))],5),.05); [B.fill(leaf(x+q*.9*cos(a+t),y+q*.9*sin(a+t),a+t,.42,.19,.1*(-1)**k)) for k,t in enumerate((1.6,2.9,4.2,5.5))]
            D.fill(bloom(x,y,q,m,a,.22)); A.line(bloom(x,y,q,m,a,.22),.035,255,True); A.line(bloom(x,y,q*.52,m,a+.4,.2),.03,255,True); A.dot(x,y,.06)
    a,b,e=[cv2.GaussianBlur(z.out(),(0,0),.8) for z in(A,B,D)]; N_=nap(512,512,71); c=lay(lay(lay(np.ones((512,512,3),np.float32)*rgb('#343020'),b,'#6d6a45'),e,'#836a45'),a,'#c0ac78'); out('p1_od_cush2.jpg',np.clip(c*(1+.07*N_)[...,None],0,1),92)
# ================ the other woods, 4 ft along the grain by 2 ft
def grain(n,stops,seed,fig=1.,pores=.4,ray=0.,rip=0.,w=1024,h=512,line=1.):
    """n: name; stops: colours from dark to light; fig: strength of the figure; ray: silver grain of quartered oak; rip: ripple across the grain, as in sycamore"""
    Y=np.arange(h)[:,None]/h; a=warp(pn(330,6,seed,w,h)*.45+pn(460,14,seed+1,w,h)*.6,(0*Y*np.ones((h,w))).astype(np.float32),(pn(260,90,seed+2,w,h)*9).astype(np.float32)); rib=np.sin(2*pi*Y*11+pn(220,110,seed+3,w,h)*1.7+pn(90,20,seed+4,w,h)*.5); t=.50+(.12*a+.07*rib*fig+.03*pn(60,1.5,seed+5,w,h))*line
    if rip: t=t+rip*warp(pn(7,40,seed+6,w,h),(pn(70,40,seed+7,w,h)*6).astype(np.float32),(pn(60,40,seed+8,w,h)*4).astype(np.float32))*np.clip(.6+.5*pn(160,80,seed+9,w,h),0,1.3)
    c=ramp(t.astype(np.float32),stops)
    if ray:
        r=np.clip(warp(pn(26,2.6,seed+10,w,h),(pn(50,30,seed+11,w,h)*5).astype(np.float32),(pn(40,30,seed+12,w,h)*5).astype(np.float32))*1.4+.7*pn(150,60,seed+13,w,h)-.95,0,1); c=c*(1+ray*r[...,None])
    p=np.clip(pn(20,.8,seed+14,w,h)*pn(9,.7,seed+15,w,h)-1.5,0,1); out(f'p1_{n}.jpg',np.clip(c*(1-pores*p[...,None])*(1+.02*pn(2,.8,seed+16,w,h)[...,None]),0,1).astype(np.float32),92)
def oak_(n,stops,seed,w=1024,h=512):
    """oak sawn on the quarter, as in the doors and panels of B-59: fine straight grain with short dark pores, and here and there the pale flecks of its rays lying across it"""
    wv=(pn(420,60,seed,w,h)*5).astype(np.float32); z=(0*wv).astype(np.float32); L=warp(pn(300,1.6,seed+1,w,h)*.55+pn(180,4,seed+2,w,h)*.55+pn(500,16,seed+3,w,h)*.75,z,wv); t=(.50+.085*L+.05*pn(420,70,seed+4,w,h)).astype(np.float32)
    f=np.clip(warp(pn(9,2.6,seed+5,w,h),z,(pn(40,40,seed+6,w,h)*3).astype(np.float32))*.62+.55*pn(200,60,seed+7,w,h)-.95,0,.8); c=ramp(t,stops)*(1+.24*f[...,None])
    p=np.clip(warp(pn(9,.75,seed+8,w,h),z,wv)-1.05+.25*pn(260,9,seed+9,w,h),0,1); out(f'p1_{n}.jpg',np.clip(c*(1-.30*p[...,None])*(1+.015*pn(1.5,1.,seed+10,w,h)[...,None]),0,1).astype(np.float32),93)
def woods():
    """satin mahogany of B-58; light oak of B-57, the same oak fumed for B-59; grey sycamore of B-63"""
    grain('satm',[(0,'#40200f'),(.3,'#623319'),(.52,'#7c4526'),(.76,'#945a34'),(1,'#ad7347')],141,1.,.25,0.,.05)
    oak_('oak',[(0,'#8a6a42'),(.3,'#ab8758'),(.52,'#c19d6b'),(.76,'#cdac7c'),(1,'#dabb8f')],161); oak_('oakd',[(0,'#2b1d12'),(.3,'#3f2b1d'),(.52,'#4c3524'),(.76,'#57402c'),(1,'#664c36')],161)
    grain('syc',[(0,'#8f897c'),(.3,'#a7a193'),(.52,'#b6b0a2'),(.76,'#c4beb1'),(1,'#d3cdc1')],181,.35,.12,0.,.10,line=.8)
def l6_bord():
    """front border of the seats of B-58: the same trellis with light and dark changed over"""
    a=cv2.imread(T+'p1_l6_velv.jpg').astype(np.float32)/255; g=a.mean(2); f=np.clip((g-g.min())/(np.percentile(g,95)-g.min()),0,1); c=lay(np.ones((*g.shape,3),np.float32)*rgb('#8f7f52'),1-f,'#e2d6b4'); out('p1_l6_bord.jpg',c*(1+.03*nap(g.shape[1],g.shape[0],83))[...,None],92)
# ================ ornament of B-58: painted garlands, bows, drops, consoles, all on one sheet, 480 px to the foot
L6O=dict(over=(8,8,944,228),crown=(8,240,632,460),drop=(644,240,769,912),cons=(780,240,943,586),cryst=(950,240,1012,696),span=(8,470,228,690),ros=(240,470,284,514),oval=(296,470,612,642),swag=(8,700,392,812),reed=(400,700,554,806),sprig=(560,700,640,796),arab=(8,820,464,888),brass=(480,820,640,980))
def rose(F,x,y,r,z=1.,seed=0):
    """a painted rose: cupped petals round a tight heart"""
    g=np.random.default_rng(seed); a0=g.random()*6
    for j,(q,n,h) in enumerate(((1.,6,0.),(.72,5,3.),(.46,4,6.))):
        for i in range(n): a=a0+j*.6+2*pi*i/n; F.add(petal(x+.16*r*q*cos(a),y+.16*r*q*sin(a),a,r*q*.95,r*q*1.05,.72),max(1.6,r*.26*q),r*.20*z,h*r/18,cutin=.45)
    F.ball(x,y,r*.20,1.2,r*.5)
def spray_(L,F,P,w,n,rs=(),z=1.,seed=1,wide=1.):
    """leaves and roses along the path P. w: length of the leaves along the way, rs: [(where 0..1, radius)] of the roses"""
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s/=s[-1]; g=np.random.default_rng(seed); at=lambda t:np.array([np.interp(t,s,P[:,k]) for k in(0,1)]); L.stroke(P,(2.6,3.4,2.6),2.4*z)
    for i in range(n):
        t=(i+.5)/n; p=at(t); q=at(min(1,t+.02))-at(max(0,t-.02)); a=math.atan2(q[1],q[0]); l=float(np.interp(t,np.linspace(0,1,len(w)),w))*(.85+.3*g.random())
        for h in(-1,1): L.add(leaf(*p,a+h*(.75+.35*g.random()),l,l*.42*wide,h*.12),l*.12,l*.10*z,cutin=.4); 
        i%2 or L.vein([p,p+l*.7*np.array([cos(a+.9),sin(a+.9)])],1.,1.2)
    for k,(t,r) in enumerate(rs): rose(F,*at(t),r,z,seed+k)
def l6_orn():
    N=1024; col=np.zeros((N,N,3),np.float32); al=np.zeros((N,N),np.float32); ht=np.zeros((N,N),np.float32); LE,RO,CR='#7a6030','#b0905a','#e9dfc6'
    def part(n,draw,cols=(LE,RO),cav=.07):
        a,b,c,d=L6O[n]; w,h=c-a,d-b; A,B=Rel(w,h),Rel(w,h); draw(A,B,w,h); q=A.shade(cols[0],cav,2.2,.03); r=B.shade(cols[1],cav,2.2,.03); m=np.clip(B.a,0,1)[...,None]; col[b:d,a:c]=q*(1-m)+r*m; al[b:d,a:c]=np.maximum(A.a,B.a); ht[b:d,a:c]=np.where(B.a>.4,np.maximum(A.h,B.h),A.h)
    def over(A,B,w,h):      # wreath in the middle, a swag to either side, a sprig hanging at the ends
        cx=w/2; t=np.linspace(-pi/2,1.5*pi,60); spray_(A,B,np.c_[cx+66*np.cos(t),h*.50+72*np.sin(t)],(26,30,26),22,[(.0,15),(.13,13),(.33,16),(.50,20),(.67,16),(.87,13)],seed=3)
        for s in(-1,1):
            P=np.array(crom_([(cx+s*66,h*.44),(cx+s*130,h*.70),(cx+s*205,h*.80),(cx+s*285,h*.62),(cx+s*350,h*.40),(cx+s*418,h*.16)],8)); spray_(A,B,P,(24,34,40,34,24),17,[(.18,14),(.36,18),(.47,21),(.60,16),(.80,13),(.97,15)],seed=11+s)
            spray_(A,B,[(cx+s*418,h*.16),(cx+s*424,h*.40),(cx+s*420,h*.74)],(28,26,16),6,[(.30,12)],seed=21+s); A.stroke(crom_([(cx+s*418,h*.16),(cx+s*400,h*.05),(cx+s*436,h*.04),(cx+s*420,h*.15)],6),(3,5,5,3),3.)
    def crown(A,B,w,h):      # over the arch: a bunch of roses, sprays running down the curve on both sides
        cx,cy=w/2,96+312.
        for s in(-1,1):
            t=np.linspace(.10,.86,30); P=np.c_[cx+s*312*np.sin(t),cy-312*np.cos(t)]; spray_(A,B,P,(58,50,40,26,16),12,[(.16,18),(.36,14)],seed=31+s,wide=1.1); R_=np.array(crom_([(cx+s*30,78),(cx+s*78,40),(cx+s*112,62),(cx+s*86,88)],7)); A.stroke(R_,(9,13,12,7),5.,1.,cutin=.3)
        for i,a in enumerate(np.linspace(-pi*.95,-pi*.05,9)): A.add(leaf(cx+20*cos(a),84+12*sin(a),a,62,25,.1),7,7.,2.,cutin=.4)
        for x,y,r in((-44,74,22),(44,74,22),(0,50,25),(-24,98,18),(24,98,18),(0,86,21)): rose(B,cx+x,y,r,1.2,int(x+50))
    def drop(A,B,w,h):      # ribbon wreath on top, then leaves and berries that dwindle downwards
        cx=w/2; t=np.linspace(-pi/2,1.5*pi,50); spray_(A,B,np.c_[cx+31*np.cos(t),64+34*np.sin(t)],(20,20),14,[(.25,8),(.5,10),(.75,8)],seed=41)
        for s in(-1,1): A.stroke(crom_([(cx,28),(cx+s*22,8),(cx+s*42,16),(cx+s*24,32),(cx+s*4,28)],6),(5,8,8,7,4),4.); A.stroke(crom_([(cx+s*22,92),(cx+s*44,120),(cx+s*30,150),(cx+s*46,178)],7),(8,9,8,3),4.,cutin=.3)
        A.stroke([(cx,98),(cx,h-12)],(3,3,2),2.4)
        for i in range(17):
            y=106+i*31.; k=1-.62*i/17; [A.add(leaf(cx,y,pi/2-s*.55,50*k,20*k,-s*.2),5*k,5*k,1.,cutin=.4) for s in(-1,1)]; A.add(leaf(cx,y+4,pi/2,46*k,15*k),4*k,6*k,2.,cutin=.3); i%3==1 and rose(B,cx,y+4,13*k,1.1,60+i)
    def cons(A,B,w,h):      # front of the bracket: ribbed roll above, a ring with a swag of cloth, waist, leaf below
        cx=w/2; A.add([(cx-62,6),(cx+62,6),(cx+66,30),(cx+66,176),(cx+52,214),(cx+44,268),(cx+50,h-12),(cx-50,h-12),(cx-44,268),(cx-52,214),(cx-66,176),(cx-66,30)],9,8.)
        for k in(-2,-1,0,1,2): A.stroke([(cx+k*22,12),(cx+k*22,150),(cx+k*17,212),(cx+k*13,h-20)],(11,13,11,8),6.,7.,cutin=.6)
        for y in(26,): A.stroke([(cx-64,y),(cx+64,y)],(8,8),5.,10.)
        t=np.linspace(0,pi,24); B.stroke(np.c_[cx+54*np.cos(t),128+58*np.sin(t)],(7,16,20,16,7),9.,12.,cutin=.3); B.stroke(np.c_[cx+44*np.cos(t),126+34*np.sin(t)],(5,9,11,9,5),7.,12.,cutin=.3); B.stroke([(cx-60,124),(cx+60,124)],(8,8),7.,13.); [B.ball(cx+q*56,124,10,1.2,12.) for q in(-1,1)]
        for q in(-.5,.5,0): B.add(petal(cx,h-66,pi/2+q,58-abs(q)*22,24,.45),6,8.,9.,cutin=.4)
    def cryst(A,B,w,h):      # a chain of cut drops
        cx=w/2; y=6
        for i in range(6): l=74-i*5; k=1-.07*i; A.add([(cx,y+8),(cx+15*k,y+l*.36),(cx+12*k,y+l*.72),(cx,y+l),(cx-12*k,y+l*.72),(cx-15*k,y+l*.36)],8*k,9.); A.vein([(cx,y+10),(cx,y+l-3)],1.6,3.); A.vein([(cx-14*k,y+l*.38),(cx+14*k,y+l*.38)],1.4,2.6); [A.add(leaf(cx,y+4,pi/2-q*.9,26*k,11*k,-q*.2),3,5.,3.,cutin=.4) for q in(-1,1)]; B.ball(cx,y+4,5,1.2,6.); y+=l+1
    def span(A,B,w,h):      # corner filled with a fine lattice (upper left corner; the arch cuts it off below right)
        P=[(4,4),(w-8,4)]+[(w*1.02-(w*.96)*sin(t),h*1.02-(h*.96)*cos(t)) for t in np.linspace(.02,pi/2-.02,16)]+[(4,h-8)]; A.add(P,3,1.2)
        for i in range(-24,48): A.vein([(i*13,0),(i*13-h,h)],1.1,1.); A.vein([(i*13-h,0),(i*13,h)],1.1,1.)
        B.stroke(P+[P[0]],(5,5),3.,1.)
    def ros(A,B,w,h): A.add([(1,1),(w-1,1),(w-1,h-1),(1,h-1)],2,2.); rosette(B,w/2,h/2,17,6,1.,2)
    def oval_(A,B,w,h):      # dark pierced oval in the soffit
        t=np.linspace(0,2*pi,70)[:-1]; A.add(np.c_[w/2+(w/2-4)*np.cos(t),h/2+(h/2-4)*np.sin(t)],6,5.)
        for i in range(24): a=2*pi*i/24; A.add(petal(w/2+44*cos(a),h/2+24*sin(a),math.atan2((h/2)*sin(a),(w/2)*cos(a)),92-26*abs(sin(a)),19,.6),5,7.,3.,cutin=.6)
        B.add(np.c_[w/2+36*np.cos(t),h/2+20*np.sin(t)],9,8.,6.); [B.add(petal(w/2,h/2,2*pi*i/8,30,13),3,4.,9.,cutin=.4) for i in range(8)]
    def swag_(A,B,w,h):
        P=crom_([(4,14),(60,62),(130,86),(w/2,92),(w-130,86),(w-60,62),(w-4,14)],8); spray_(A,B,P,(20,26,28,26,20),24,[(.03,11),(.28,9),(.5,13),(.72,9),(.97,11)],seed=71)
    def reed(A,B,w,h): [A.stroke([(4,h/2+k*15),(w-4,h/2+k*15)],(11,12,12,11),6.,cutin=.4) for k in(-2,-1,0,1,2)]; [B.stroke([(w/2+q*24-10,4),(w/2+q*24+10,h-4)],(12,13,12),5.,7.,cutin=.4) for q in(-1,0,1)]
    def sprig(A,B,w,h): [A.add(leaf(w/2,h-6,-pi/2+q,78-abs(q)*26,25,q*.15),5,6.,cutin=.4) for q in(-.72,.72,0)]
    def arab(A,B,w,h):
        cy=h/2
        for s in(-1,1):
            for i in range(3): x=w/2+s*(30+i*66); r=22-i*2.; t=np.linspace(0,1,24); q=(1 if i%2 else -1); a=q*(pi*.9-t*pi*1.8); R_=np.c_[x+s*(33-(r*(1-.6*t))*np.cos(a)),cy+(r*(1-.6*t))*np.sin(a)]; A.stroke(R_,(4,5,4.5,3.5,3),3.); [A.add(leaf(*R_[j],a[j]*s+1.2*q,16,7),2.,2.4,cutin=.3) for j in(5,11,16)]
        A.ringr(w/2,cy,20,6,3.4); rosette(A,w/2,cy,14,6,1.)
    def brass(A,B,w,h):      # pierced plate of the bed ends
        A.stroke([(4,4),(w-4,4),(w-4,h-4),(4,h-4),(4,4)],(7,7),5.); A.ringr(w/2,h/2,50,9,6.); rosette(B,w/2,h/2,40,8,1.3); [A.stroke([(w/2+52*cos(a),h/2+52*sin(a)),(w/2+104*cos(a),h/2+104*sin(a))],(6,6),4.) for a in(pi/4,3*pi/4,-pi/4,-3*pi/4)]; [A.ringr(w/2+q*58,h/2,14,5,4.) for q in(-1,1)]; [A.ringr(w/2,h/2+q*62,12,5,4.) for q in(-1,1)]
    G='#8f7440'; part('over',over); part('crown',crown); part('drop',drop); part('cons',cons,('#efe5cd','#a08450')); part('cryst',cryst,('#b9a980','#7a6030')); part('span',span,('#ddd0ae','#7a6030')); part('ros',ros,('#6b5429','#b79a5e')); part('oval',oval_,('#5b4825','#a1834a')); part('swag',swag_); part('reed',reed,(CR,'#d9ccab')); part('sprig',sprig,('#5b4825','#a1834a')); part('arab',arab,('#cdbd93','#cdbd93')); part('brass',brass,('#b88f45','#c9a154'))
    out('p1_l6_orn.png',np.dstack([col,al])); nm('p1_l6_orn_n.png',cv2.GaussianBlur(ht,(0,0),.7),.75)
L6B=dict(dash=(4,41),rope=(50,137),flut=(146,264),arab=(273,413))      # rows of p1_l6_band.jpg, one foot along
def l6_band():
    """running ornament of B-58, one foot along: a dark line broken by two pearls, a gilt rope, the short flutes over the doors, a painted scroll"""
    w,h=1024,420; D,C=Rel(w,h),Rel(w,h); a,b=L6B['dash']; m=(a+b)/2
    for k in range(-1,9): x=k*128; D.add([(x+4,m-6),(x+14,m-10),(x+70,m-10),(x+80,m-6),(x+80,m+6),(x+70,m+10),(x+14,m+10),(x+4,m+6)],9,7.); [C.ball(x+q,m,9,1.3) for q in(95,117)]
    a,b=L6B['rope']; k=b-a; m=(a+b)/2; [D.stroke(crom_([(i*51.2-30,b-6),(i*51.2+6,m+12),(i*51.2+22,m-12),(i*51.2+58,a+6)],7),(14,34,34,14),14.,cutin=.45) for i in range(-2,22)]
    a,b=L6B['flut']; R=Rel(w,b-a); [R.add([(x,16),(x+30,16),(x+30,b-a-16),(x,b-a-16)],12,8.) for x in np.arange(20)*51.2+10.6]; C.h[a:b]=np.maximum(C.h[a:b],9-R.h*1.); C.a[a:b]=1
    a,b=L6B['arab']; m=(a+b)/2; [C.stroke([(-8,y),(w+8,y)],(6,6),4.) for y in(a+6,b-6)]
    X=np.linspace(-20,w+20,140); D.stroke(np.c_[X,m+44*np.sin(2*pi*X/512)],(6,6),5.)
    for i in range(-1,5):
        x=i*256+128; q=1 if i%2==0 else -1; t=np.linspace(0,1,34); an=q*(pi/3-t*2.5*pi); r=43*(1-.74*t); P=np.c_[x+r*np.cos(an),m+r*np.sin(an)-q*4*t]; D.stroke(P,(5,8,7,6,5,7),5.,cutin=.3); rosette(D,*P[-1],11,6,.8)
        for j in(5,11,17): D.add(leaf(*P[j],an[j]-q*.6,26-j*.5,11,-q*.15),4.,4.,cutin=.3)
        for e in(-86,-60,70,96): D.add(leaf(x+e,m+44*sin(2*pi*(x+e)/512),q*(.9 if e<0 else -.9)+(0 if e>0 else pi),24,10,0),4.,4.,cutin=.3)
    A=C.shade('#efe5cd',.05,3.,.015); B=D.shade('#6d5426',.05,2.,.06); q=np.clip(D.a,0,1)[...,None]; c=A*(1-q)+B*q; a,b=L6B['flut']; g=np.clip(R.h/8,0,1)[...,None]; c[a:b]*=1-.42*g*np.array([.8,1.,1.25],np.float32); out('p1_l6_band.jpg',np.clip(c,0,1),93); nm('p1_l6_band_n.png',cv2.GaussianBlur(np.maximum(C.h,D.h),(0,0),.8),.6)
def l6_trim(): r=Rel(1024,1024); r.h=trimh(); out('p1_l6_trim.jpg',r.shade('#f0e6ce',.035,3.4,.012),93)
def shadew():
    """white silk of the small shades of B-58 with the light behind it and a festoon painted on each panel"""
    w=256; Y,X=np.mgrid[0:w,0:w].astype(np.float32)/w; g=.66+.36*np.exp(-((Y-.52)/.32)**2)-.12*np.abs(X*2-1)**3; t=pn(1.2,26,3,w,w)*.025+pn(26,1.2,4,w,w)*.025; R=Rel(w,w); spray_(R,R,crom_([(14,118),(60,166),(128,186),(196,166),(242,118)],8),(13,17,19,17,13),15,[(.5,11),(.24,8),(.76,8)],seed=5); a=np.clip(R.a,0,1)*.42; c=(np.ones((w,w,3),np.float32)*np.array([1.,.86,.62],np.float32))*(g+t)[...,None]; out('p1_shadew.jpg',np.clip(c*(1-a[...,None]*np.array([.55,.75,.95],np.float32)),0,1).astype(np.float32),92)
def pleatw(): pleat('p1_pleatw.jpg','#ffe6c4',36,512,256,'#e8d0a8')
# ================ second ornament sheet: carved wood of the Queen Anne and the Dutch rooms, silvered light plates. One picture for all, every part in the colour of its room
def cart(G,x,y,k=1.,z=1.):
    """rococo plate of a wall light: a shell on top, C scrolls down both sides, a leaf below. About 150 k wide and 210 k high"""
    o=np.array([(0,-86),(20,-84),(40,-70),(50,-48),(42,-30),(52,-10),(62,14),(54,40),(36,54),(30,72),(16,92),(0,106)],float); O=np.array(crom_(o,6))*k; G.add(np.r_[O,flip(O)]+[x,y],11*k,7*k*z)
    for i in range(7): q=(i-3)/3; G.add(petal(x,y-34*k,-pi/2+q*1.05,(58-10*abs(q))*k,17*k,.72),5*k,6*k*z,5*k,cutin=.5)
    for h in(-1,1):
        f=lambda P:np.array(crom_(P,8))*[h*k,k]+[x,y]
        G.stroke(f([(12,-28),(38,-34),(58,-54),(74,-46),(66,-28),(54,-34)]),np.array((7,11,12,10,8,6))*k,6.5*k*z,5*k,cutin=.35); G.stroke(f([(56,-30),(70,-4),(66,26),(44,44),(30,34),(40,22)]),np.array((7,11,13,11,8,6))*k,6.5*k*z,5*k,cutin=.35); G.stroke(f([(40,46),(32,66),(16,84),(8,74),(16,64)]),np.array((6,10,9,7,5))*k,6*k*z,5*k,cutin=.35)
        G.add(acanth(x+h*30*k,y+4*k,pi/2-h*.9,46*k,22*k,h*.3,4,.3),5*k,5*k*z,6*k,cutin=.35)
    G.add(np.c_[x+20*k*np.cos(np.linspace(0,2*pi,40)),y+2*k+27*k*np.sin(np.linspace(0,2*pi,40))],10*k,7*k*z,7*k,cutin=.5); [G.add(petal(x,y+38*k,pi/2+q,(62-abs(q)*30)*k,16*k,.4),4.5*k,5*k*z,6*k,cutin=.35) for q in(-.55,.55,0)]
O2=dict(qa_span=(8,8,188,168),qa_cons=(200,8,310,268),qa_oval=(8,180,188,300),cart=(320,8,490,240))      # parts of p1_orn2.png: left, top, right, bottom
def orn2():
    N=1024; B={}
    def part(n,col,draw,cav=.06,hi=.03):
        a,b,c,d=O2[n]; R=Rel(c-a,d-b); draw(R,c-a,d-b); B[n]=(R,R.shade(col,cav,2.6,hi))
    def span(R,w,h):      # leaf in the corner over the hollow of a panel: grows out of the arc into the corner (top left)
        R.add(acanth(w*.78,h*.84,-pi+.72,172,96,.0,5,.30),13,11.,cutin=.3); R.vein([(w*.74,h*.80),(w*.20,h*.20)],2.4,5.)
        for a,l,q in((-pi+.18,132,.26),(-pi/2-.16,118,-.26)): R.add(acanth(w*.80,h*.86,a,l,50,q,4,.30),8,8.,cutin=.4)
        R.ball(w*.80,h*.86,15,1.2,4.)
    def cons(R,w,h):      # scroll seen from the side: big roll above, small one below, a leaf down its front
        S=np.array(crom_([(58,52),(72,42),(64,26),(42,24),(24,44),(26,78),(46,112),(66,150),(74,190),(62,222),(40,228),(30,212),(42,200),(52,208)],8)); R.stroke(S,(8,11,15,19,23,25,25,24,22,18,14,11,9,7),12.,cutin=.3); R.stroke(S[8:-12],(3,5,5,4),5.,11.); R.ball(56,46,8,1.3,6.)
        for y,l,a in((84,56,.35),(122,60,.25),(160,50,.2)): R.add(acanth(38+(y-84)*.35,y-22,pi/2-a,l,30,.25,4,.3),6,7.,10.,cutin=.4)
        for y,l in((96,40),(134,40),(170,34)): R.add(acanth(26+(y-84)*.35,y,pi/2+.95,l,20,-.35,3,.3),5,6.,2.,cutin=.3)
        R.add(leaf(62,236,pi/2+.1,22,16),5,6.)
    def oval_(R,w,h):
        t=np.linspace(0,2*pi,60)[:-1]; R.add(np.c_[w/2+80*np.cos(t),h/2+52*np.sin(t)],4,3.)
        for i in range(16): a=(i+.5)*pi/8; R.add(petal(w/2+30*cos(a),h/2+18*sin(a),math.atan2(52*sin(a),80*cos(a)),44-10*abs(sin(a)),17,.6),5,8.,2.,cutin=.5)
        for i in range(12): a=i*pi/6; R.add(petal(w/2+8*cos(a),h/2+6*sin(a),math.atan2(.7*sin(a),cos(a)),34-9*abs(sin(a)),13,.6),4,7.,7.,cutin=.5)
        R.ball(w/2,h/2,12,1.2,12.,9.)
    part('qa_span','#5a2a1c',span); part('qa_cons','#5a2a1c',cons); part('qa_oval','#5a2a1c',oval_); part('cart','#cfcabd',lambda R,w,h:cart(R,w/2,h*.44,1.05))
    for f in ORN2: f(part)
    col=np.zeros((N,N,3),np.float32); a=np.zeros((N,N),np.float32); h=np.zeros((N,N),np.float32)
    for n,(R,c) in B.items(): x0,y0,x1,y1=O2[n]; col[y0:y1,x0:x1]=c; a[y0:y1,x0:x1]=R.a; h[y0:y1,x0:x1]=R.h
    out('p1_orn2.png',np.dstack([col,a])); nm('p1_orn2_n.png',cv2.GaussianBlur(h,(0,0),.7),.80)
ORN2=[]
# ---------------- the Old Dutch rooms: oak carving (lion masks, strapwork, drops, flutes, scrolls) and the engraved lock
O2.update(od_lion=(8,310,178,490),od_strap=(186,310,322,470),od_pend=(330,310,382,550),od_flut=(390,310,520,470),od_scr=(528,310,748,440),od_lock=(756,310,1016,440),od_cap=(528,450,748,510),od_band=(8,500,322,556))
OAKD='#4c3322'
def od_orn(part):
    def lion(R,w,h):      # lion's head with a full mane, as on the uprights of the panelling and beside the door
        c=np.array((w/2,h*.47))
        for n,r,l,wd,b,z,o in((19,40,46,21,0.,7.,.0),(16,33,37,19,4.,8.,.5),(12,27,26,17,8.,8.,.0)):
            for i in range(n): a=2*pi*(i+o)/n; q=1.06 if sin(a)>0 else .93; R.add(leaf(c[0]+r*cos(a),c[1]+r*1.02*sin(a),a,l*q,wd,.28*(1 if cos(a)>0 else -1)),6,z,b,cutin=.5)
        t=np.linspace(0,2*pi,40)[:-1]; R.add(np.c_[c[0]+34*np.cos(t)*(1-.10*np.sin(t)),c[1]+2+41*np.sin(t)],20,15.,12.,cutin=.6)
        for s in(-1,1):
            R.add(np.c_[c[0]+s*31+9*np.cos(t),c[1]-29+11*np.sin(t)],6,8.,14.,cutin=.4); R.ball(c[0]+s*31,c[1]-29,4,-.0,15.)
            R.stroke(crom_([(c[0]+s*4,c[1]-9),(c[0]+s*12,c[1]-18),(c[0]+s*24,c[1]-13),(c[0]+s*28,c[1]-5)],6),(9,12,10,6),6.5,22.,cutin=.3); R.ball(c[0]+s*16,c[1]-4,6.5,1.1,20.,4.6,cutin=.75); R.vein([(c[0]+s*16-3,c[1]-4),(c[0]+s*16+3,c[1]-4)],1.4,5.)
            R.ball(c[0]+s*10,c[1]+19,12.5,1.25,22.,10.5,cutin=.35); R.add(leaf(c[0]+s*20,c[1]+8,pi/2+s*-.25,26,13,s*-.3),5,5.,20.,cutin=.3)
        R.add([(c[0]-7,c[1]-16),(c[0]+7,c[1]-16),(c[0]+6,c[1]+2),(c[0]+10.5,c[1]+10),(c[0]+4,c[1]+15.5),(c[0]-4,c[1]+15.5),(c[0]-10.5,c[1]+10),(c[0]-6,c[1]+2)],7,10.,26.,cutin=.3); R.add(np.c_[c[0]+17*np.cos(t[:20]),c[1]+27+7*np.sin(t[:20])],4,1.,3.); R.add(np.c_[c[0]+12*np.cos(t),c[1]+38+8*np.sin(t)],7,8.,20.,cutin=.4); R.vein([(c[0]-16,c[1]+27),(c[0],c[1]+31),(c[0]+16,c[1]+27)],2.2,9.); [R.vein([(c[0]+s*(5+k*3.4),c[1]+16+k*2.),(c[0]+s*(9+k*4.),c[1]+18+k*2.6)],.9,1.6) for s in(-1,1) for k in range(3)]
        [R.vein([(c[0]+x,c[1]-34),(c[0]+x*.6,c[1]-20)],1.4,3.5) for x in(-9,0,9)]
    def strap(R,w,h):      # three pegs, then fretted strapwork that ends in a point over the flutes
        [R.ball(w*q,13,7.5,1.7,0.) for q in(.2,.5,.8)]; R.stroke([(3,29),(w-3,29)],7,4.)
        for s in(-1,1):
            f=lambda P:np.array(crom_(P,8))*[s,1]+[w/2,0]
            R.stroke(f([(0,46),(20,40),(44,42),(58,54),(56,74),(38,80),(28,68),(38,60)]),(11,13,14,14,13,12,10,8),7.,cutin=.4); R.stroke(f([(58,42),(60,92),(46,112),(26,108),(22,92),(34,88)]),(10,12,13,12,10,8),6.,cutin=.4); R.stroke(f([(20,82),(8,96),(12,120),(3,150)]),(9,11,11,5),6.5,1.,cutin=.4); R.ball(w/2+s*38,70,5,1.4,4.)
        R.add(petal(w/2,40,pi/2,60,24,.55),8,9.,2.,cutin=.5); R.ball(w/2,104,8,1.5,4.)
    def pend(R,w,h):      # turned drop that hangs in front of the flutes
        P=[(0,8),(16,10),(18,18),(8,26),(9,34),(19,48),(22,66),(17,92),(10,120),(6,140),(13,148),(13,156),(6,164),(5,186),(9,196),(5,206),(2,232)]; q=np.array([(w/2+a,b) for a,b in P]+[(w/2-a,b) for a,b in P[::-1]],float); R.add(q,18,15.,3.); [R.vein([(w/2-22,y),(w/2+22,y)],1.6,4.) for y in(26,144,160,196)]
    def flut(R,w,h):      # four flutes with round ends
        R.add([(0,0),(w,0),(w,h),(0,h)],1.5,1.,7.)
        for i in range(4):
            x=w*(i+.5)/4; r=w/4*.36; y0,x0=np.mgrid[0:h,0:w].astype(np.float32); d=np.hypot(x0+.5-x,np.maximum(0,np.maximum(10+r-y0,y0-(h-10-r)))); R.h-=np.sqrt(np.clip(1-(d/r)**2,0,1)).astype(np.float32)*9.
    def scr(R,w,h):      # pierced bracket: a rail on top, a big C scroll, a leaf that runs out (upper left corner)
        R.add([(0,0),(w,0),(w,14),(0,14)],4,5.); R.add([(0,0),(14,0),(14,h),(0,h)],4,5.)
        R.stroke(crom_([(14,118),(40,112),(66,92),(78,64),(66,38),(42,34),(30,52),(42,68),(56,60)],8),(12,17,20,22,20,18,15,12,9),9.,cutin=.4); R.stroke(crom_([(74,72),(98,44),(130,30),(160,34),(172,50),(160,62),(146,54)],8),(9,16,18,16,14,12,8),8.,cutin=.4); R.stroke(crom_([(150,26),(180,18),(214,12)],6),(9,8,4),5.); R.add(acanth(76,66,.55,44,24,.4,4,.3),5,6.,4.,cutin=.4); R.ball(46,55,8,1.4,5.)
    def lock(R,w,h):      # engraved plate of the door lock, shaped at both ends
        c=h/2; o=[(130,-50),(176,-46),(186,-30),(206,-36),(222,-20),(214,-8),(238,0)]; O=np.array(crom_(o,6)); O[:,0]-=130; T=np.r_[O,flip(O*[1,1])*[1,1]]; P=np.r_[O,O[::-1]*[1,-1],O*[-1,-1],O[::-1]*[-1,1]]+[w/2,c]; R.add(P,5,5.)
        for s in(-1,1):
            for q in(-1,1): R.stroke(np.array(crom_([(14,-34),(44,-36),(66,-22),(62,-8),(46,-8),(44,-20)],7))*[s,q]+[w/2,c],(4,6,7,6,5,4),2.6,4.,cutin=.3)
            R.add(petal(w/2+s*70,c,0 if s>0 else pi,32,18,.55),6,3.,4.,cutin=.4)
        R.ringr(w/2,c,25,7,3.,4.)
    def cap_(R,w,h):      # band of small leaves, for capitals and rails
        n=10; [R.add(petal(w*(i+.5)/n,h-4,-pi/2,h-10,w/n*.96,.62),6,7.,1.,cutin=.5) for i in range(n)]; [R.vein([(w*(i+.5)/n,h-8),(w*(i+.5)/n,14)],1.5,2.6) for i in range(n)]; R.stroke([(0,h-4),(w,h-4)],7,6.); R.stroke([(0,5),(w,5)],7,6.)
    def band_(R,w,h):      # running strapwork with bosses, two to the picture
        R.add([(0,0),(w,0),(w,h),(0,h)],1.5,1.,1.); [R.stroke([(0,y),(w,y)],6,4.,2.) for y in(4,h-4)]
        for i in(-1,0,1,2):
            x=w*(i+.5)/2; R.ringr(x,h/2,15,7,4.,2.); R.ball(x,h/2,7,1.2,3.); [R.stroke(np.array(crom_([(x+18,h/2),(x+44,h/2-s*14),(x+w/4,h/2),(x+w/2-44,h/2+s*14),(x+w/2-18,h/2)],7)),6,3.4,2.,cutin=.4) for s in(-1,1)]
    for n,f,c in(('od_lion',lion,OAKD),('od_strap',strap,OAKD),('od_pend',pend,OAKD),('od_flut',flut,OAKD),('od_scr',scr,OAKD),('od_cap',cap_,OAKD),('od_band',band_,OAKD)): part(n,c,f,.05,.03)
    part('od_lock','#a9a497',lock,.10,.03)
ORN2.append(od_orn)
# ---------------- the two modern Dutch rooms: carved chain beside the doors, inlays, braid rosette, stencils of the ceiling
O2.update(md_round=(760,452,862,554),md_fan=(870,452,972,554),md_scroll=(0,566,1024,622),md_lun=(0,628,1024,718),md_edge=(0,724,1024,760),do_chain=(8,770,383,850),ds_chain=(8,858,383,938),md_ring=(8,946,383,1006),md_ros=(392,770,552,930),md_inl=(392,936,476,1020),md_plaq=(560,770,845,896),md_strap=(560,904,860,1020),md_med=(870,770,1016,916),ds_sq=(870,924,950,1004),ds_fan=(480,940,552,1012))
STEN='#6f6138'
def md_orn(part):
    def flat(f):      # painted or let in: no relief
        def g(R,w,h): f(R,w,h); R.h[:]=0
        return g
    def round_(R,w,h):      # inlay in the crest of the chairs: two rings joined by four spokes
        R.ringr(w/2,h/2,44,7); R.ringr(w/2,h/2,15,6); [R.stroke([(w/2+17*cos(a),h/2+17*sin(a)),(w/2+42*cos(a),h/2+42*sin(a))],6) for a in np.arange(4)*pi/2+pi/4]
    def fan(R,w,h):      # quarter shell in the bracket of the lobby (corner lower left)
        k=w/102; [R.add(petal(3*k,h-3*k,-a,w*.98,19*k,.80),5*k,6.*k,2.,cutin=.4) for a in np.linspace(.09,pi/2-.09,7)]; R.ball(4*k,h-4*k,17*k,1.1,7.*k)
    def scroll(R,w,h):      # running S-scrolls with small leaves between two lines
        [R.stroke([(0,y),(w,y)],3.2) for y in(2.5,h-2.5)]; k=w/16
        for i in range(-1,17):
            x=i*k; s=1 if i%2 else -1; f=lambda P:np.array(crom_([(x+a*k,h/2+s*b*h) for a,b in P],6)); R.stroke(f([(.05,.10),(.10,-.20),(.30,-.27),(.44,-.06),(.56,.16),(.76,.25),(.92,.10),(.82,-.04)]),(3,5,7,7,6,4,3)); R.add(petal(x+.40*k,h/2-s*.05*h,-s*1.1,17,9),3); R.add(petal(x+.62*k,h/2+s*.10*h,pi-s*1.0,17,9),3); R.ball(x+.17*k,h/2+s*.02*h,3.4); R.ball(x+.97*k,h/2-s*.20*h,3.)
    def lun(R,w,h):      # half rounds side by side, in each a pair of leaves, small palmettes in the gaps
        k=w/8; [R.stroke([(0,y),(w,y)],3.2) for y in(2.5,h-2.5)]
        for i in range(-1,9):
            c=(i+.5)*k; t=np.linspace(pi,2*pi,26); R.stroke(np.c_[c+k*.47*np.cos(t),h-7+(h-19)*np.sin(t)],5.5); R.stroke(np.c_[c+k*.30*np.cos(t),h-7+(h-40)*np.sin(t)],3.); [R.add(petal(c+s*3,h-9,-pi/2+s*q,l,15),4) for s in(-1,1) for q,l in((.34,40),(1.05,38))]; R.add(petal(c,h-8,-pi/2,48,12),4); [R.add(petal(c+k/2,7,pi/2+q,30-abs(q)*8,9),3) for q in(-.7,0,.7)]
    def edge(R,w,h):      # thin line with small waves running along it
        R.stroke([(0,3),(w,3)],3.4); k=w/20
        for i in range(-1,21): x=i*k; R.stroke(crom_([(x,6),(x+k*.22,h*.62),(x+k*.55,h*.80),(x+k*.80,h*.58),(x+k*.66,h*.38),(x+k*.50,h*.50)],6),(3,5,6,5,4,3)); R.add(petal(x+k*.86,h*.46,-.5,14,7),3)
    def chain(R,w,h):      # carved discs that hang under one another, a tulip below. The upper end is on the left
        c=h/2
        for x,r in((37,31),(105,29),(170,27),(232,25),(290,21)): R.ringr(x,c,r-3,8,5.,2.); R.ball(x,c,r-10,.55,3.); [R.add(petal(x+r+1,c+s*3,s*.72,17,10),4,5.,1.) for s in(-1,1)]; [R.add(petal(x+r+5,c+s*3,pi-s*.72,17,10),4,5.,1.) for s in(-1,1)]
        [R.add(petal(314,c,q,44-abs(q)*16,16),5,7.,1.,cutin=.4) for q in(-.55,.55,0)]; R.ball(364,c,6,1.2)
    def ring6(R,w,h): [(R.ringr(w*(i+.5)/6,h/2,21,5),R.ball(w*(i+.5)/6,h/2,6)) for i in range(6)]; [R.stroke([(w*i/6-8,h/2),(w*i/6+8,h/2)],4) for i in range(1,6)]
    def ros(R,w,h):      # where two braids meet: four round knots, a small one between them, loops all round
        c=w/2; R.add([(16,16),(w-16,16),(w-16,h-16),(16,h-16)],5,3.)
        for sx in(-1,1):
            for sy in(-1,1):
                x,y=c+sx*32,c+sy*32; R.ball(x,y,31,.50,4.,cutin=.6); t=np.linspace(0,2*pi*2.6,70); R.vein(np.c_[x+(4+t*1.55)*np.cos(t*sx),y+(4+t*1.55)*np.sin(t*sx)],2.0,7.)
        R.ball(c,c,13,1.0,9.,cutin=.6); [(R.ringr(16+(w-32)*(i+.5)/6,y,9,5,4.,1.),R.ringr(y,16+(w-32)*(i+.5)/6,9,5,4.,1.)) for i in range(6) for y in(9,w-9)]; [R.ringr(x,y,10,5,4.,1.) for x in(11,w-11) for y in(11,w-11)]
        for a in range(4): x,y=c+40*cos(a*pi/2),c+40*sin(a*pi/2); yy,xx=np.mgrid[0:h,0:w]; R.a[np.hypot(xx-x-12*cos(a*pi/2),yy-y-12*sin(a*pi/2))<6.5]=0
    def inl(R,w,h):      # small square flower let into the doors
        c=w/2; [R.add(petal(c+7*cos(a),c+7*sin(a),a,29,20,.6),4) for a in np.arange(4)*pi/2+pi/4]; [R.ball(c+30*cos(a),c+30*sin(a),4.5) for a in np.arange(4)*pi/2]; R.ringr(c,c,8,4); [R.ball(x,y,4.) for x in(6,w-6) for y in(6,w-6)]
    def plaq(R,w,h):      # dark tablet, an arabesque left out of it, small scrolls at its corners
        R.add([(26,16),(w-26,16),(w-26,h-16),(26,h-16)],3); q=Rel(w,h); c=np.array((w/2,h/2)); q.ringr(w/2,h/2,17,5); [q.add(petal(w/2+4*cos(a),h/2+4*sin(a),a,14,8),3) for a in np.arange(6)*pi/3]
        for sx in(-1,1):
            for sy in(-1,1): q.stroke(np.array(crom_([(18,4),(36,24),(58,22),(66,6),(52,4),(48,12)],7))*[sx,sy]+c,(3,5,6,5,4,3)); q.stroke(np.array(crom_([(60,18),(80,30),(98,18),(92,6),(80,10)],7))*[sx,sy]+c,(3,5,6,5,3)); q.add(petal(c[0]+sx*30,c[1]+sy*12,(0 if sx>0 else pi)+sx*sy*.9,18,9),3)
        q.stroke([(34,24),(w-34,24)],2.5); q.stroke([(34,h-24),(w-34,h-24)],2.5); q.stroke([(34,24),(34,h-24)],2.5); q.stroke([(w-34,24),(w-34,h-24)],2.5); R.a*=1-q.a
        for sx in(-1,1):
            for sy in(-1,1): R.stroke(np.array(crom_([(w/2-24,h/2-14),(w/2-8,h/2-6),(w/2-6,h/2-22),(w/2-18,h/2-24)],6))*[sx,sy]+c,(3,5,5,3))
    def strap(R,w,h):      # interlaced strapwork: an oval, a lozenge and loops
        c=np.array((w/2,h/2)); t=np.linspace(0,2*pi,70); R.stroke(np.c_[c[0]+58*np.cos(t),c[1]+44*np.sin(t)],5.); R.stroke(np.c_[c[0]+40*np.cos(t),c[1]+28*np.sin(t)],3.); R.stroke(np.array([(-30,0),(0,-19),(30,0),(0,19),(-30,0)])+c,4.); [R.add(petal(*c,a,20,9),3) for a in np.arange(4)*pi/2]
        for s in(-1,1): R.stroke(np.array(crom_([(50,-24),(78,-46),(116,-34),(132,0),(116,34),(78,46),(50,24)],8))*[s,1]+c,5.); R.stroke(np.array(crom_([(62,0),(84,-22),(108,-14),(112,0),(108,14),(84,22),(62,0)],8))*[s,1]+c,3.); R.add(petal(c[0]+s*134,c[1],0 if s>0 else pi,14,12),3); [R.add(petal(c[0]+s*92,c[1],a,15,8),3) for a in np.arange(4)*pi/2]
    def med(R,w,h):      # square rosette that joins the two scroll bands
        c=w/2; [R.stroke(P,4.5) for P in([(3,3),(w-3,3)],[(3,w-3),(w-3,w-3)],[(3,3),(3,w-3)],[(w-3,3),(w-3,w-3)])]; R.ringr(c,c,52,5); R.ringr(c,c,20,4); [R.add(petal(c+20*cos(a),c+20*sin(a),a,30,17,.6),3) for a in np.arange(8)*pi/4]; R.ball(c,c,8); [R.stroke(np.array(crom_([(44,26),(62,34),(62,60),(48,62),(50,50)],6))*[sx,sy]+[c,c],(3,5,5,3)) for sx in(-1,1) for sy in(-1,1)]
    def sq(R,w,h): R.add([(8,8),(w-8,8),(w-8,h-8),(8,h-8)],2); q=Rel(w,h); [q.add(petal(w/2+4*cos(a),h/2+4*sin(a),a,24,15,.6),3) for a in np.arange(4)*pi/2+pi/4]; q.ringr(w/2,h/2,7,3); R.a*=1-q.a
    for n,f,c in(('md_round',round_,'#ead2a0'),('md_scroll',scroll,STEN),('md_lun',lun,STEN),('md_edge',edge,STEN),('md_ring',ring6,'#ead2a0'),('md_inl',inl,'#ead2a0'),('md_plaq',plaq,'#5e5632'),('md_strap',strap,STEN),('md_med',med,STEN),('ds_sq',sq,'#4a4230')): part(n,c,flat(f),.0,.0)
    part('do_chain','#c09760',chain,.055,.03); part('ds_chain','#b4ae9f',chain,.055,.03); part('md_ros','#cbb27c',ros,.05,.03); part('md_fan','#c09760',fan,.055,.03); part('ds_fan','#b4ae9f',fan,.055,.03)
ORN2.append(md_orn)
def xband(n,a,b,seed,dark,w=1024,h=64,p=.42):
    """cross banding: a strip of veneer with the grain across it, light and dark pieces side by side, a black string on either edge. One foot along"""
    r=np.random.default_rng(seed); t=np.zeros(w,np.float32); x=0
    while x<w: k=int(r.integers(7,20)); t[x:x+k]=(.55+.45*r.random()) if r.random()<p else .30*r.random(); x+=k
    t=cv2.GaussianBlur(np.tile(t,(h,1)),(0,0),1.1); c=np.ones((h,w,3),np.float32)*rgb(a); c=lay(c,t,b)*(1+.10*pn(1.3,40,seed+1,w,h)+.05*pn(3.5,60,seed+2,w,h))[...,None]; y=np.arange(h); e=np.clip(np.minimum(y,h-1-y)-5.5,0,1)[:,None,None]; out(f'p1_{n}.jpg',(c*e+np.float32(rgb(dark))*(1-e)).astype(np.float32),93)
def md_bands(): xband('ash','#474a2e','#8f9366',211,'#1d1a12'); xband('rosb','#331a13','#744533',213,'#17100d')
def velvp(n,col,seed,w=512):
    """plain velvet by the yard, 1.5 ft: hardly any pattern, only the pile that has been stroked this way and that, and faint lines of the weave"""
    c=np.ones((w,w,3),np.float32)*rgb(col); out(f'p1_{n}.jpg',c*(1+.030*pn(110,70,seed,w,w)+.035*pn(26,34,seed+1,w,w)+.060*pn(1.4,1.6,seed+2,w,w)+.022*pn(1.2,90,seed+3,w,w))[...,None],92)
def relief(n,src,k=.9,nx=60,ny=60,sg=1.,m=.8):
    """normal map of a woven stuff from its own picture: the figure stands up or lies down a little, the threads show"""
    a=cv2.imread(T+src).astype(np.float32)[...,::-1]/255; h,w=a.shape[:2]; g=cv2.GaussianBlur(a.mean(2),(0,0),1.1); g=(g-g.min())/(np.ptp(g)+1e-6); up,lv=yarn(w,h,nx,ny,5); nm(f'p1_{n}_n.png',(sg*g*k*2.2+.26*up*(1-g)+.26*lv*g).astype(np.float32),m)
def md_rel(): relief('do_cush','p1_do_cush.jpg',1.,122,96,-1.); relief('ds_seat','p1_ds_seat.jpg',1.,56,60,-1.); relief('ds_cush','p1_ds_cush.jpg',1.1,48,42,1.)
def md_wood():
    xband('ashb','#474a2e','#8f9366',215,'#474a2e',h=32); xband('rosbb','#331a13','#744533',217,'#331a13',h=32)
    grain('ashp',[(0,'#4a4c32'),(.3,'#5f6342'),(.52,'#71754f'),(.76,'#83865f'),(1,'#979a72')],231,1.1,.30,0.,.06,w=512,h=256); grain('rosp',[(0,'#1d0d0a'),(.3,'#351a13'),(.52,'#4a2820'),(.76,'#5f362a'),(1,'#764737')],233,1.5,.30,0.,.10,w=512,h=256)
def md_var():
    """the same woods with the light falling across their grain: a shade darker, for the pieces of a field laid the other way"""
    for n,k in(('oak',(.80,.78,.75)),('syc',(.79,.78,.76))): a=cv2.imread(T+f'p1_{n}.jpg')[...,::-1].astype(np.float32)/255; a=cv2.resize(np.roll(a,(131,377),(0,1)),(768,384),interpolation=cv2.INTER_AREA); out(f'p1_{n}b.jpg',a*np.float32(k)**(1/1.),92)
    a=cv2.imread(T+'p1_rosp.jpg')[...,::-1].astype(np.float32)/255; out('p1_rosr.jpg',np.clip(np.roll(a,(77,201),(0,1))*np.float32((1.22,1.24,1.20)),0,1),92)
def md_lead():
    """leaded light of the Modern Dutch room on Olympic (H1586), 1.75 by 3.07 ft: clear panes in lead, four lozenges with four clear dots in the corners, a pendant above, a band with a cross below. The panes are cut out, so the sea is seen through them. Colours of the glass: a guess"""
    w,h=640,1024; ss=3; W,H=w*ss,h*ss; L=np.zeros((H,W),np.uint8); G=np.zeros((H,W),np.uint8); B=np.zeros((H,W),np.uint8); X=lambda u:u*W; Y=lambda v:(1-v)*H; pt=lambda P:np.round(np.array([(X(u),Y(v)) for u,v in P])*16).astype(np.int32); lead=.0092*W
    def line(M,P,k=1.,closed=False): cv2.polylines(M,[pt(P)],closed,255,max(1,int(round(lead*k))),AA,4)
    def fill(M,P,c=255): cv2.fillPoly(M,[pt(P)],c,AA,4)
    for u in(.047,.157,.387,.613,.843,.953): line(L,[(u,0),(u,1)])
    for v in(.829,.659,.484,.310,.132): line(L,[(.157,v),(.843,v)])
    for v in(.745,.572,.397,.221): [line(L,[(a,v),(b,v)]) for a,b in((.047,.157),(.843,.953))]
    line(L,[(0,.006),(1,.006)],1.6); line(L,[(0,.994),(1,.994)],1.6); line(L,[(.006,0),(.006,1)],1.6); line(L,[(.994,0),(.994,1)],1.6); line(L,[(.0,.132),(1,.132)]); line(L,[(0,.118),(1,.118)],.8)
    dl=lambda cu,cv,a,b:[(cu-a,cv),(cu,cv-b),(cu+a,cv),(cu,cv+b)]
    for cu,cv in((.102,.880),(.898,.880),(.102,.066),(.898,.066)):
        fill(B,dl(cu,cv,.048,.036)); line(L,dl(cu,cv,.050,.038),.8,True)
        for a,b in((.021,0),(-.021,0),(0,.0135),(0,-.0135)): cv2.ellipse(B,(int(X(cu+a)),int(Y(cv+b))),(int(.0085*W),int(.0085*W)),0,0,360,0,-1,AA)
    [line(L,[(a,v),(b,v)]) for v in(.829,.925) for a,b in((0,.157),(.843,1))]
    for s_ in(-1,1): line(L,[(.157 if s_<0 else .843,.086),(.5+s_*.125,.086),(.5-s_*.105,.026)],.9); line(L,[(.157 if s_<0 else .843,.046),(.5+s_*.125,.046),(.5-s_*.105,.106)],.9)
    fill(B,dl(.5,.066,.030,.022)); [fill(G,[(.5+q*.045,.066),(.5+q*.105,.044),(.5+q*.150,.066),(.5+q*.105,.088)][::q]) for q in(-1,1)]; [line(L,[(.5+q*.045,.066),(.5+q*.105,.044),(.5+q*.150,.066),(.5+q*.105,.088)],.7,True) for q in(-1,1)]
    line(L,[(.5,1.),(.5,.62)],.7); line(L,[(.387,.945),(.613,.945)],.7); line(L,[(.387,.905),(.613,.905)],.7)      # the pendant: husks and scrolls on a string
    for v,a,b,M in((.868,.050,.016,B),(.835,.030,.012,G),(.735,.022,.022,B),(.700,.012,.012,G)): fill(M,dl(.5,v,a,b)); line(L,dl(.5,v,a,b),.55,True)
    for q in(-1,1):
        C=crom_([(.5,.812),(.5+q*.040,.806),(.5+q*.075,.785),(.5+q*.070,.760),(.5+q*.040,.752),(.5+q*.020,.764)],6); line(L,[tuple(c) for c in C],.9); fill(G,[(.5,.818),(.5+q*.030,.838),(.5+q*.070,.832),(.5+q*.045,.812)][::q]); line(L,[(.5,.818),(.5+q*.030,.838),(.5+q*.070,.832),(.5+q*.045,.812)],.5,True)
    d=lambda M:cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; l,g,b=d(L),d(G),d(B); a=np.clip(np.maximum(l*1.25,np.maximum(g,b)),0,1); n=1+.10*pn(26,5,611,w,h)+.05*pn(3,60,612,w,h)
    c=np.ones((h,w,3),np.float32)*rgb('#3a3c3d'); c=lay(c,np.clip(b,0,1),'#2f6f86'); c=lay(c,np.clip(g,0,1),'#c08a2e'); c=lay(c,np.clip(l,0,1),'#33373a')*np.clip(n,.7,1.3)[...,None]; out('p1_lead.png',np.dstack([np.clip(c,0,1),a]).astype(np.float32))
def md_velv(): velvp('do_velv','#3b4634',221); velvp('ds_velv','#465358',223)
def frillshade(n,silk,dark,edge):
    """silk shade of the modern Dutch lamps, lit from within. From below: a gathered frill, a braid, a pleated band, a braid, a plain dome in panels. Two panels of the dome to the picture"""
    w,h=512,512; y=1-(np.arange(h)+.5)/h; x=(np.arange(w)+.5)/w; g=pn(7,90,231,w,h); k=np.zeros((h,w),np.float32); Y=np.tile(y[:,None],(1,w)); fr=np.clip(1-Y/.34,0,1); fold=np.abs(np.sin(pi*(x[None]*9+.55*np.sin(x*4*pi)[None]*fr+.25*g)))
    k=np.where(Y<.34,.62+.36*fold*(1-.35*fr)+.05*g,np.where(Y<.62,.72+.24*np.abs(np.sin(pi*x*30))[None],.90-.10*np.abs(2*((x*2)%1)-1)[None]**6)); k=k*(.80+.28*np.clip(np.sin(pi*np.clip(Y*1.02,0,1)),0,1)); c=np.ones((h,w,3),np.float32)*rgb(dark); c=lay(c,np.clip(k,0,1).astype(np.float32),silk); c*=(1+.030*pn(1.2,40,232,w,h)+.03*pn(60,1.3,233,w,h))[...,None]
    for a,b in((.32,.365),(.60,.645),(.0,.018)): m=((Y>a)&(Y<b))[...,None]; tw=(.70+.30*np.abs(np.sin(pi*(x*64+Y[:, :1]*40)))[...,None]); c=np.where(m,np.float32(rgb(edge))*tw,c)
    c=np.where((np.abs(((x*2)%1)-.0)<.012)[None,:,None]&(Y>.645)[...,None],np.float32(rgb(edge))*.8,c); out(f'p1_{n}.jpg',c.astype(np.float32),93)
def md_shade(): frillshade('do_shade','#f2dfa6','#a98d4c','#c9a867'); frillshade('ds_shade','#ffe9cf','#c79d86','#d9bfa0'); shade_ds()
def shade_ds():
    """shade of B-63, lit from within: three smooth skirts of pale silk one over the other, the lowest figured with small sprays, a narrow braid at every edge. One third of the way round to the picture"""
    w,h=512,512; y=1-(np.arange(h)+.5)/h; x=(np.arange(w)+.5)/w; Y=np.tile(y[:,None],(1,w)); X=np.tile(x[None],(h,1)); P=Pen(6.,2.05,512,164,3); r=np.random.default_rng(8)
    for i in range(6):
        cx,cy=.5+i,.80+.28*(i%2); [P.fill(petal(cx,cy,a+.3*i,.24,.17)) for a in np.arange(5)*2*pi/5]; P.dot(cx,cy,.05,0)
        for s in(-1,1): P.line(crom_([(cx+s*.12,cy+.12),(cx+s*.30,cy+.34),(cx+s*.52,cy+.36)],5),.035); [P.fill(leaf(cx+s*(.20+.13*k),cy+.24+.09*k,(.5 if s>0 else pi-.5)+s*.9*(k%2-.5)*2,.22,.09,0.)) for k in range(3)]
        [P.dot(cx+.5+u,.42+v+.25*(i%2),.045) for u,v in((0,0),(.10,.07),(-.10,.07),(0,.14))]
    fig=np.zeros((h,w),np.float32); f=P.out().astype(np.float32); f=f/max(1.,f.max()); fig[h-164:]=cv2.GaussianBlur(f,(0,0),.8)
    k=np.where(Y<.32,.80+.10*np.clip(Y/.32,0,1),np.where(Y<.62,.86-.10*np.abs(2*((X*4)%1)-1)**8,.93-.10*np.abs(2*((X*4)%1)-1)**8)); k=k*(1+.020*pn(1.2,40,232,w,h)+.03*pn(60,1.3,233,w,h)); c=np.ones((h,w,3),np.float32)*rgb('#a97f5f'); c=lay(c,np.clip(k,0,1).astype(np.float32),'#ffeccd'); c=lay(c,fig*.42,'#b98a63')
    for a,b in((.355,.385),(.632,.665),(.0,.022)): m=((Y>a)&(Y<b))[...,None]; c=np.where(m,np.float32(rgb('#f3dcb4'))*(.72+.28*np.abs(np.sin(pi*(X*64+Y*40)))[...,None]),c)
    for a in(.350,.628): c*=(1-.30*np.clip(1-np.abs(Y-a+.03)/.035,0,1))[...,None]      # shadow under the edge above
    out('p1_ds_shade.jpg',c.astype(np.float32),93)
def nap_():
    """the nap of plain velvet: fine pile that has been stroked this way and that"""
    w=512; h=.9*pn(1.6,1.6,121,w,w)+.5*pn(3.2,2.2,122,w,w); nm('p1_nap_n.png',h.astype(np.float32),.62,.10*pn(70,46,123,w,w).astype(np.float32),.12*pn(54,80,124,w,w).astype(np.float32))

ALL=dict(md_lead=md_lead,md_var=md_var,md_rel=md_rel,md_wood=md_wood,md_bands=md_bands,md_velv=md_velv,md_shade=md_shade,lace_od=lace_od,od_cush=od_cush,trim=trim,orn=orn,em_silk=em_silk,em_seat=em_seat,em_cush=em_cush,em_carp=em_carp,em_pelm=em_pelm,pass_=pass_,lace=lace,pleat=pleat,pleat_em=pleat_em,mahog=mahog,cut=cut,qa_silk=qa_silk,qa_velv=qa_velv,l6_silk=l6_silk,l6_velv=l6_velv,l6_cush=l6_cush,od_velv=od_velv,od_tap=od_tap,carps=carps,do_seat=do_seat,do_cush=do_cush,ds_seat=ds_seat,ds_cush=ds_cush,nap=nap_,orn2=orn2,qa_cush=qa_cush,shade=shade_,woods=woods,l6_bord=l6_bord,l6_orn=l6_orn,l6_band=l6_band,l6_trim=l6_trim,shadew=shadew,pleatw=pleatw)
if __name__=='__main__':
    for k in sys.argv[1:] or ALL: ALL[k]()
