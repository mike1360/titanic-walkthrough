"""Textures for furn_first.py: woods, cloths, cretonne, lace, net, cane, and the relief of moquette, counterpane and down quilt. All drawn here, nothing copied from a photograph.
Run with the cv2 Python: python tex_ff.py [name ...]. Writes tex/ff_*. Patterns are drawn after period photographs, see research/rooms/furn_first.md for which is which.
Woods: 4 ft along the grain (image across) by 2 ft. Cloths: size of one repeat is given beside each."""
import cv2,numpy as np,os,sys,math
T=os.path.dirname(os.path.abspath(__file__))+'/tex/'; N=1024; rng=np.random.default_rng(1912)
# ---------- tools that wrap round the edges
def pn(sx,sy,seed,n=N,m=None):
    """soft random field that repeats, blobs about sx wide and sy high in pixels, -1..1 or so"""
    m=m or n; r=np.random.default_rng(seed).standard_normal((m,n)); fy=np.fft.fftfreq(m)[:,None]; fx=np.fft.rfftfreq(n)[None]
    q=np.fft.irfft2(np.fft.rfft2(r)*np.exp(-2*(math.pi**2)*((fx*sx)**2+(fy*sy)**2)*.5),s=(m,n)); q-=q.mean(); return (q/(q.std()+1e-9)).astype(np.float32)
def warp(a,dx,dy):
    h,w=a.shape[:2]; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); return cv2.remap(a,(X+dx).astype(np.float32),(Y+dy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def rgb(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],np.float32)
def ramp(t,stops):
    """colour from a 0..1 field through (position, '#hex') stops"""
    t=np.clip(t,0,1); xs=[s[0] for s in stops]; C=np.array([rgb(s[1]) for s in stops]); return np.stack([np.interp(t,xs,C[:,i]) for i in range(3)],-1).astype(np.float32)
def save(name,a,q=92): a=np.clip(a*255+.5,0,255).astype(np.uint8); cv2.imwrite(T+name,a[...,::-1] if a.shape[2]==3 else a[...,[2,1,0,3]],[cv2.IMWRITE_JPEG_QUALITY,q]); print(name,a.shape,[round(float(x)) for x in a[...,:3].reshape(-1,3).mean(0)])
def relief(name,h,k):
    """normal map from a height field in pixels"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); save(name,n*.5+.5)
class Ink:
    """masks drawn twice as large and shrunk; everything drawn is repeated over the edges. Units: the repeat is 1 by 1, y down"""
    def __init__(s,n=N,ss=2,h=1.,up=True): s.n,s.S,s.h,s.up=n,n*ss,h,up; s.H=int(s.S*h); s.m=np.zeros((s.H,s.S),np.uint8)
    def poly(s,P,v=255):
        P=np.asarray(P,float)
        for a in(-1,0,1):
            for b in((-1,0,1) if s.up else (0,)):
                Q=P+[a,b*s.h]
                if Q[:,0].max()<0 or Q[:,0].min()>1 or Q[:,1].max()<0 or Q[:,1].min()>s.h: continue
                cv2.fillPoly(s.m,[np.round(Q*s.S*16).astype(np.int32)],v,cv2.LINE_AA,4)
        return s
    def line(s,P,w,w1=None,v=255):
        """stroke with a swelling width"""
        P=np.asarray(P,float); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=np.c_[-t[:,1],t[:,0]]; W=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w)) if w1 is None else np.linspace(w,w1,len(P)); return s.poly(np.r_[P+n*W[:,None]/2,(P-n*W[:,None]/2)[::-1]],v)
    def dot(s,x,y,r,v=255): a=np.linspace(0,2*np.pi,24)[:-1]; return s.poly(np.c_[x+r*np.cos(a),y+r*np.sin(a)],v)
    def out(s): return cv2.resize(s.m,(s.n,int(s.n*s.h)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def curl(x,y,r,turn,a0,hand=1,n=40,k=1.):
    """spiral that opens from its eye: turn in full circles"""
    t=np.linspace(0,1,n); a=a0+hand*t*turn*2*np.pi; q=r*(.10+.90*t**k); return np.c_[x+q*np.cos(a),y+q*np.sin(a)]
def leaf(x,y,a,l,w,bend=0.,n=14,tip=.62):
    """one leaf from its stalk; bend curves it"""
    t=np.linspace(0,1,n); u=t*l; c=bend*l*t*t; e=w*np.sin(np.pi*t**tip)*.5; P=np.r_[np.c_[u,c+e],np.c_[u,c-e][::-1]]; R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); return P@R.T+[x,y]
def acanth(x,y,a,l,w,bend=0.,lobes=5,cut=.34,n=84):
    """leaf with rounded lobes that lean to its tip, for damask and moquette"""
    t=np.linspace(0,1,n); q=np.abs(np.sin(np.pi*lobes*t))**.55; e=w*np.sin(np.pi*t**.72)*.5*(1-cut+cut*q); u=t*l+.16*w*q*np.sin(np.pi*t); c=bend*l*t*t; P=np.r_[np.c_[u,c+e],np.c_[u,c-e][::-1]]; R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); return P@R.T+[x,y]
def bloom(x,y,r,n,a0=0.,dent=.28,k=72):
    a=np.linspace(0,2*np.pi,k+1)[:-1]; q=r*(1-dent+dent*np.abs(np.cos(n*(a-a0)/2))**.7); return np.c_[x+q*np.cos(a),y+q*np.sin(a)]
def lay(base,mask,col): col=rgb(col) if isinstance(col,str) else col; m=mask[...,None]; return base*(1-m)+col*m
def weave(n=N,rib=4.,seed=5,amt=.05,m=None):
    """threads: fine ribs across with slubs"""
    m=m or n; y=np.arange(m)[:,None]; x=np.arange(n)[None]; k=round(m/rib); j=round(n/(rib*.8)); q=np.sin(2*np.pi*k*y/m)*.6+np.sin(2*np.pi*j*x/n+np.pi*(y*k/m%1>.5))*.4; return (1+amt*q+amt*.6*pn(30,1.2,seed,n,m)+amt*.5*pn(1.2,30,seed+1,n,m)).astype(np.float32)[...,None]
# ---------- woods
def mahog():
    a=pn(300,7,11)*.5+pn(420,18,12)*.7; a=warp(a,0,pn(260,90,13)*16); rib=np.sin(2*np.pi*(np.arange(N)[:,None]/N*9)+pn(200,120,14)*1.5+pn(90,20,15)*.5); fig=np.clip(pn(26,34,16)*pn(200,60,17),-1.1,1.1)
    t=.50+.13*a+.10*rib*(.6+.4*pn(180,60,18))+.045*fig+.035*pn(60,1.6,19); c=ramp(t,[(0,'#3a170d'),(.35,'#5c2917'),(.55,'#743820'),(.75,'#8a4829'),(1,'#a86238')])
    p=np.clip(pn(16,.8,20)*pn(8,.7,21)-1.7,0,1); save('ff_mahog.jpg',c*(1-.38*p[...,None])*(1+.02*pn(2,.8,22)[...,None]))
def satin():
    a=pn(420,8,41)*.5+pn(500,26,42)*.6; a=warp(a,0,pn(300,120,43)*14); rib=np.sin(2*np.pi*(np.arange(N)[:,None]/N*9)+pn(240,130,44)*1.4)
    bee=warp(pn(7,15,45),pn(60,40,46)*9,pn(60,40,47)*6); bee=np.sign(bee)*np.abs(bee)**.8*np.clip(.45+.6*pn(150,46,48),0,1.4); t=.53+.08*a+.075*rib+.075*bee+.045*pn(70,1.2,49)
    c=ramp(t,[(0,'#8f5f28'),(.3,'#ae7b38'),(.55,'#c4944d'),(.78,'#d6ab64'),(1,'#e6c483')]); save('ff_satin.jpg',c*(1+.016*pn(9,.8,50)[...,None]))
def walnut():
    X=pn(230,64,61)*24+pn(80,36,62)*4.5; a=warp(pn(520,3.4,63),0,X)*.45+warp(pn(520,11,64),0,X)*.7; t=.50+.15*a+.05*warp(pn(16,11,65)*pn(120,90,66),0,X)+.045*pn(50,1.4,67)
    c=ramp(t,[(0,'#2c1c10'),(.28,'#4a311d'),(.5,'#6b4a2d'),(.7,'#84613d'),(1,'#a28054')]); p=np.clip(pn(14,.8,69)*pn(9,.7,70)-1.7,0,1); save('ff_walnut.jpg',c*(1-.32*p[...,None]))
# ---------- marble
def cells(n,seed):
    """broken pieces that repeat: number of the piece at each pixel, and distance to its edge"""
    r=np.random.default_rng(seed); P=r.integers(0,N,(n,2)); p=256; im=np.full((N+2*p,N+2*p),255,np.uint8); Q=[(x+a*N+p,y+b*N+p,i) for i,(x,y) in enumerate(P) for a in(-1,0,1) for b in(-1,0,1) if 0<=x+a*N+p<N+2*p and 0<=y+b*N+p<N+2*p]
    for x,y,i in Q: im[y,x]=0
    _,lab=cv2.distanceTransformWithLabels(im,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(lab.max()+1,int)
    for x,y,i in Q: lut[lab[y,x]]=i
    idx=lut[lab]; e=((idx!=np.roll(idx,1,0))|(idx!=np.roll(idx,1,1))); d=cv2.distanceTransform((~e).astype(np.uint8),cv2.DIST_L2,5); c=slice(p,p+N); return idx[c,c],d[c,c]
def anne():
    """St Anne's marble of the washstand tops in Bedroom A: near black, clouded with grey, broken by white patches and short veins. Picture covers 2.5 ft. The stone is named by the sources, this drawing of it is mine"""
    X,Y=pn(90,60,201)*26+pn(26,20,202)*9,pn(80,70,203)*26+pn(24,24,204)*9; cloud=warp(pn(110,46,205)*.6+pn(40,22,206)*.35,X,Y); fine=warp(pn(9,6,207),X*.6,Y*.6); t=.36+.13*cloud+.05*fine+.02*pn(1.4,1.4,208)
    c=ramp(t,[(0,'#19191b'),(.30,'#2c2d30'),(.52,'#46474a'),(.75,'#6d6d6e'),(1,'#93928f')])
    i,d=cells(46,209); e=np.clip(1-d/2.0,0,1); v=warp(e*np.clip(pn(60,60,210)*.9+.15,0,1),X*.9,Y*.9); c=lay(c,np.clip(v*1.1,0,1)*.75,'#cfccc4')   # veins, broken off here and there
    p=warp(pn(34,20,211)*.6+pn(110,70,212)*.55+pn(8,6,213)*.18,X*.7,Y*.7); m=np.clip((p-.62)*5.,0,1)*np.clip(d/3.,.25,1); c=lay(c,np.clip((p-.30)*2.2,0,1)*(1-m)*.55,'#8d8c88'); c=lay(c,m*(.74+.12*np.clip(pn(12,9,216),-1,1)),'#d6d2c8')
    f=warp(np.abs(pn(70,40,214)),X,Y); c=lay(c,np.clip(1-f*26,0,1)*.42*np.clip(pn(90,90,215)+.4,0,1),'#b9b6ae'); save('ff_anne.jpg',c)
# ---------- cloths
def mirror(f):
    """draw a thing and its reflection about the middle of the repeat"""
    for s in(1,-1): f(lambda P,s=s:np.c_[.5+s*(np.asarray(P)[:,0]-.5),np.asarray(P)[:,1]])
def moq():
    """moquette of the mah sofa after Fig. 107: wreath round a flower basket, pairs of big C leaves, rosettes, small scrolls in the ground. Repeat 2 ft, half drop"""
    G,L,W,F,C,D=(Ink() for _ in range(6)); r=np.random.default_rng(7)
    for i in range(21):   # ground scrolls, on a loose lattice so none is left bare
        for j in range(21): x,y=(i+.5*(j%2)+.3*r.random())/21,(j+.3*r.random())/21; h=1 if (i+j)%2 else -1; G.line(curl(x,y,.021,1.2,r.random()*6.3,h,18),[.0018,.0044,.0030])
    for oy,ox in((0,0),(.5,.5)):
        for s in(1,-1):
            q=lambda P:np.c_[.5+ox+s*np.asarray(P)[:,0],np.asarray(P)[:,1]+oy]
            for k in range(13):   # wreath
                a=math.pi*(-.5+k/12.); x,y=.120*math.cos(a),.27+.128*math.sin(a); W.poly(q(leaf(x,y,a+1.95,.052,.023,.25))); W.poly(q(leaf(x,y,a+.45,.038,.018,-.2)))
                if k%2==0: F.poly(q(bloom(x+.003,y,.0165,5,k)))
            c1=curl(.262,.215,.125,.66,-2.3,1,60,.55); L.line(q(c1),[.006,.036,.040,.020,.006])   # the big C
            for k in range(5): j=16+k*8; p=c1[j]; t=c1[j+1]-c1[j-1]; a=math.atan2(t[1],t[0]); L.poly(q(acanth(p[0],p[1],a+.95,.085-.006*k,.040,-.45,3)))
            c2=curl(.215,.415,.070,1.15,2.7,-1,50); L.line(q(c2),[.004,.020,.016,.004]); L.poly(q(acanth(.235,.345,.55,.125,.052,.5))); L.poly(q(acanth(.150,.445,1.15,.105,.046,-.5,4))); W.poly(q(leaf(.285,.455,.2,.070,.026,-.4))); W.poly(q(leaf(.285,.455,1.0,.055,.022,.4)))
            C.poly(q(bloom(.335,.455,.027,6))); D.poly(q(bloom(.335,.455,.010,5))); F.poly(q(bloom(.405,.10,.024,5,.5))); D.poly(q(bloom(.405,.10,.008,5))); W.poly(q(leaf(.395,.115,2.4,.062,.022,.3))); W.poly(q(leaf(.415,.115,.8,.062,.022,-.3))); W.poly(q(leaf(.405,.08,-1.57,.05,.02)))
            W.poly(q(leaf(.0,.315,-1.0,.085,.028,.2))); W.poly(q(leaf(.0,.315,-.5,.075,.026,.3))); F.poly(q(bloom(.036,.238,.021,5))); L.poly(q(np.array([[0,.305],[.050,.300],[.037,.350],[.016,.362],[.016,.370],[.036,.380],[0,.380]])))
        F.poly(np.asarray(bloom(.5,.215,.031,6))+[ox,oy]); D.dot(.5+ox,.215+oy,.010); C.poly(np.asarray(bloom(.5,.432,.040,8))+[ox,oy]); D.dot(.5+ox,.432+oy,.014); F.dot(.5+ox,.432+oy,.007)
    g,l,w,f,c,d=(k.out() for k in(G,L,W,F,C,D)); edge=lambda m:np.clip(cv2.GaussianBlur(m,(0,0),2.2)*2.4,0,1)*(1-m)
    motif=np.maximum.reduce([l,w,f,c,d]); b=np.ones((N,N,3),np.float32)*rgb('#374331'); b=lay(b,g*(1-edge(motif)),'#616c50'); b=lay(b,edge(motif)*.8,'#20281c'); b=lay(b,l,'#b7a072'); b=lay(b,np.clip(l-cv2.erode(l,np.ones((9,9))),0,1)*.55,'#80723f')
    b=lay(b,w,'#8a9464'); b=lay(b,f,'#a04c3d'); b=lay(b,c,'#d0be91'); b=lay(b,d,'#a8743a'); pile=1+.055*pn(1.1,1.1,80)+.03*pn(5,40,81); save('ff_moq.jpg',b*pile[...,None]*weave(N,4.,82,.035))
    h=cv2.GaussianBlur(np.maximum(motif,g*.55),(0,0),1.3); relief('ff_moq_n.png',h*3.2+.28*pn(1.1,1.1,83)+.35*np.sin(2*np.pi*256*np.arange(N)[:,None]/N),.5)
def broc():
    """brocade of the oak set after the valance in C 63: leafy ribbon and big sprays, pale and silky on eau de nil. Repeat 2 ft, half drop"""
    A,B,C,S,D,Z=(Ink() for _ in range(6))
    for ox,oy in((0,0),(.5,.5)):
        for s in(1,-1):   # shadow leaves woven in the ground
            q=lambda P:np.c_[.25+ox+s*np.asarray(P)[:,0],np.asarray(P)[:,1]+oy]
            for a,l,w,b in((-1.3,.23,.10,.15),(-.75,.21,.10,.35),(-.15,.18,.085,.5),(.55,.15,.07,.5)): Z.poly(q(acanth(.0,.27,a,l,w,b,5,.3)))
        t=np.linspace(0,1,160); P=np.c_[.0+ox+.070*np.sin(2*np.pi*t),t*1.0+oy]; S.line(P,.007)   # the ribbon
        for i in range(34):
            u=(i+.5)/34; j=int(u*159); p=P[j]; a=math.atan2(*(P[min(j+1,159)]-P[max(j-1,0)])[::-1]); s=1 if i%2 else -1; A.poly(leaf(p[0],p[1],a+s*.80,.062+.012*math.sin(i*2.1),.025,s*-.25))
        x,y=.25+ox,.25+oy   # the spray
        for k,(a,l) in enumerate(((-1.57,.20),(-1.05,.17),(-2.09,.17),(-.45,.15),(-2.69,.15),(.25,.13),(2.89,.13),(1.0,.11),(2.14,.11))):
            t=np.linspace(0,1,24); b=.5*(1 if math.cos(a)>=-.01 else -1); Q=np.c_[x+l*t*np.cos(a+b*t),y+l*t*np.sin(a+b*t)]; S.line(Q,[.006,.004,.002])
            for i in range(6): j=6+i*3; p=Q[min(j,23)]; an=math.atan2(*(Q[min(j+1,23)]-Q[min(j,23)-1])[::-1]); s=1 if i%2 else -1; (B if k%2 else A).poly(leaf(p[0],p[1],an+s*.75,.048,.020,s*-.3))
            C.poly(bloom(Q[-1][0],Q[-1][1],.017 if k%2 else .024,5,k)); D.dot(Q[-1][0],Q[-1][1],.006)
        x2,y2=.25+ox,.75+oy   # a smaller spray half way
        for k,(a,l) in enumerate(((1.57,.13),(.85,.115),(2.29,.115),(.15,.10),(2.99,.10),(-1.57,.10),(-.9,.10),(-2.24,.10))):
            t=np.linspace(0,1,20); b=.5*(-1 if math.cos(a)>=-.01 else 1); Q=np.c_[x2+l*t*np.cos(a+b*t),y2+l*t*np.sin(a+b*t)]; S.line(Q,[.005,.003,.002])
            for i in range(5): j=4+i*3; p=Q[j]; an=math.atan2(*(Q[min(j+1,19)]-Q[j-1])[::-1]); s=1 if i%2 else -1; (A if k%2 else B).poly(leaf(p[0],p[1],an+s*.75,.040,.017,s*-.3))
            C.poly(bloom(Q[-1][0],Q[-1][1],.016,5,k)); D.dot(Q[-1][0],Q[-1][1],.005)
        C.poly(bloom(x2,y2,.036,7)); D.poly(bloom(x2,y2,.020,7,.4)); C.dot(x2,y2,.009)
        for dx,dy,rr in((0,0,.046),(.050,-.026,.030),(-.050,-.026,.030),(.030,.045,.027),(-.030,.045,.027)): C.poly(bloom(x+dx,y+dy,rr,6,dx*40)); D.poly(bloom(x+dx,y+dy,rr*.55,6,dx*40+.5)); C.dot(x+dx,y+dy,rr*.26)
        for k in range(3): S.line(curl(x+(k-1)*.030,y+.115+.012*abs(k-1),.020,1.1,k*2.,1 if k%2 else -1,24),[.002,.005,.003])
    a,b,c,s,d,z=(k.out() for k in(A,B,C,S,D,Z)); m=np.maximum.reduce([a,b,c,s]); g=np.ones((N,N,3),np.float32)*rgb('#8f9d8f'); g=lay(g,z*.55,'#a6b2a0'); g=lay(g,np.clip(cv2.GaussianBlur(m,(0,0),2.6)*1.9,0,1)*(1-m)*.5,'#6c7a6d')
    for q,co in((s,'#bda673'),(b,'#a8ad90'),(a,'#d2ceb6'),(c,'#e0d2b6')): g=lay(g,q,co)
    g=lay(g,d*.85,'#b97f6b'); g=lay(g,(c-cv2.erode(c,np.ones((7,7))))*.4,'#c29a80'); tw=1+.03*np.sin(2*np.pi*(np.arange(N)[None]+np.arange(N)[:,None])*170/N); save('ff_broc.jpg',g*tw[...,None]*weave(N,3.5,90,.03))
def hair():
    """horsehair seating of the cabin chairs after Fig. 109: black, with a small light spot woven in rows. Repeat .5 ft, 12 spots by 14 rows. Close ribs run across, as the hair was the weft"""
    B=Ink(); nx,ny=12,14
    for j in range(ny):
        for i in range(nx): x,y=(i+.5*(j%2)+.25)/nx,(j+.5)/ny; B.poly([(x-.016,y),(x,y-.013),(x+.016,y),(x,y+.013)])
    b=B.out(); y=np.arange(N)[:,None]; rib=np.sin(2*np.pi*y*150/N)*.5+.5; g=np.ones((N,N,3),np.float32)*rgb('#1b1714'); g=g*(1+.55*rib+.22*pn(90,1.1,97)+.12*pn(30,60,98))[...,None]; g=lay(g,b*.75*(.55+.45*rib),'#8a7c66'); save('ff_hair.jpg',cv2.resize(np.clip(g,0,1),(512,512),interpolation=cv2.INTER_AREA),94)
def acan():
    """moquette of the sofa in Fig. 108: small scrolls drawn in a light line, palmettes and sprays that fill the ground. Repeat 1 ft, half drop. Form from the photograph; the colours, purple and golden yellow, are two of the three that Mutters named for their damask, here a guess"""
    L,D,R,G,K,B,Z=(Ink() for _ in range(7)); r_=np.random.default_rng(108)
    for i in range(16):   # small curls that fill the ground
        for j in range(16): h=1 if (i+j)%2 else -1; Z.line(curl((i+.5*(j%2)+.3*r_.random())/16,(j+.3*r_.random())/16,.026,1.1,r_.random()*6.3,h,18),[.0016,.0046,.0030])
    for oy,ox in((0,0),(.5,.5)):
        for s in(1,-1):
            q=lambda P:np.c_[.5+ox+s*np.asarray(P)[:,0]*1.22,np.asarray(P)[:,1]*1.08+oy]
            for a,l,w in((1.57,.075,.030),(1.0,.070,.030),(.45,.058,.026)): D.poly(q(leaf(.410,.130,3.14159-a,l,w*1.25,0))); R.poly(q(leaf(.410,.130,3.14159-a,l*.8,w*.7,0))); L.line(q(leaf(.410,.130,3.14159-a,l*1.02,w*1.3,0)),.0032)
            for c1 in(curl(.365,.060,.044,1.05,.4,1,40,.8),curl(.352,.255,.046,1.05,-2.2,-1,40,.8)): K.line(q(c1),[.004,.018,.022,.010]); L.line(q(c1),[.0028,.0070,.0080,.0036])
            for x,y,a,l,w,b in((.390,.300,1.2,.085,.032,.3),(.330,.170,-.2,.070,.028,-.4),(.400,.030,-1.3,.080,.030,.3)): G.poly(q(acanth(x,y,a,l,w,b,4,.36))); L.line(q(leaf(x,y,a,l*.80,.0001,b)[:14]),[.0034,.0014])
            for a,l,w in((-1.57,.105,.036),(-1.05,.100,.036),(-.55,.088,.034),(-.08,.070,.030)): D.poly(q(leaf(.0,.215,a,l,w*1.25,0))); R.poly(q(leaf(.0,.215,a,l*.80,w*.70,0))); L.line(q(leaf(.0,.215,a,l*1.02,w*1.3,0)),.0034)
            for c1 in(curl(.128,.215,.062,1.05,2.4,-1,46,.8),curl(.205,.090,.052,1.10,.6,1,44,.8),curl(.100,.375,.052,1.05,-1.6,1,44,.8),curl(.235,.330,.046,1.0,2.9,-1,40,.8)): K.line(q(c1),[.004,.020,.024,.012]); L.line(q(c1),[.0030,.0074,.0084,.0040])
            for x,y,a,l,w,b in((.055,.270,.55,.120,.040,.35),(.150,.300,-.35,.110,.038,-.35),(.170,.150,-1.2,.080,.030,.4),(.060,.430,.25,.100,.034,-.35),(.270,.215,1.9,.090,.034,.4),(.300,.120,2.6,.070,.028,-.4),(.035,.060,.4,.095,.034,.4),(.245,.420,-.4,.085,.030,.4)):
                G.poly(q(acanth(x,y,a,l,w,b,4,.36))); L.line(q(leaf(x,y,a,l*.80,.0001,b)[:14]),[.0036,.0014])
            for x,y,r,n in((.250,.030,.026,5),(.330,.300,.022,5),(.155,.225,.012,5),(.040,.330,.017,6),(.150,.440,.018,5)): R.poly(q(bloom(x,y,r,n))); L.line(q(np.r_[bloom(x,y,r,n),bloom(x,y,r,n)[:1]]),.0026); B.poly(q(bloom(x,y,r*.36,5)))
            for x,y,a in((.200,.265,.9),(.090,.120,-.6),(.115,.030,2.4),(.300,.400,1.2),(.330,.200,-1.0),(.020,.395,-.7)): [D.poly(q(leaf(x,y,a+e,.036,.014,.2))) for e in(-.7,0,.7)]
    l,d,r,g,k,b,z=(z.out() for z in(L,D,R,G,K,B,Z)); c=np.ones((N,N,3),np.float32)*rgb('#5b4358'); c*=(1+.05*pn(5,5,152))[...,None]; mo=np.clip(cv2.GaussianBlur(np.maximum.reduce([l,d,r,g,k]),(0,0),3)*2.2,0,1); c=lay(c,z*(1-mo)*.8,'#836a7c'); c=lay(c,k,'#74566b'); c=lay(c,d,'#33232f'); c=lay(c,g,'#77764c'); c=lay(c,r,'#a9826a'); c=lay(c,l*.95,'#d6ba78'); c=lay(c,b,'#e0c687'); save('ff_acan.jpg',c*(1+.055*pn(1.1,1.1,153))[...,None]*weave(N,4.,154,.035))
def cret():
    """printed cretonne of the valances and curtains. The Shipbuilder Figs. 100 and 107 and cabin A-37 show a pale ground with groups of fine upright stripes and, between them, climbing sprays with dark leaves and big round flowers. Drawn as roses; colours are a guess. Repeat 1.5 ft: two garlands, the second half a drop lower"""
    L1,L2,S,R1,R2,R3,E,K,K2=(Ink() for _ in range(9)); r=np.random.default_rng(12)
    for x0 in(0.,.5):   # stripes: a ribbon of five lines
        for dx,w in((-.050,.0030),(-.036,.0030),(.036,.0030),(.050,.0030)): K.poly([(x0+dx-w/2,-.1),(x0+dx+w/2,-.1),(x0+dx+w/2,1.1),(x0+dx-w/2,1.1)])
        K2.poly([(x0-.024,-.1),(x0+.024,-.1),(x0+.024,1.1),(x0-.024,1.1)])
        for i in range(24): y=(i+.5)/24; K.poly(leaf(x0,y+.012,-np.pi/2+.55*(1 if i%2 else -1),.030,.012)); 
    def rose(x,y,f,k): 
        R1.poly(bloom(x,y,f,6,k,.16)); R2.poly(bloom(x+.05*f,y+.08*f,f*.72,5,k+.6,.20)); R3.poly(bloom(x+.08*f,y+.12*f,f*.38,5,k+.2,.25)); [E.line(curl(x,y,f*q,.34,k*2+j*2.1,1,20,1.),[.0010,.0032,.0010]) for q in(.62,.88) for j in range(3)]
        for j in range(5): z=k+j*1.257; R3.poly(leaf(x+f*.52*math.cos(z),y+f*.52*math.sin(z),z+1.9,f*.55,f*.13,.5))
    def twig(P,n,z0,z1,w=.007):
        S.line(P,[w,w*.8,w*.45]); m=len(P)-1
        for i in range(n):
            j=int((i+.7)/(n+.4)*m); p=P[j]; an=math.atan2(*(P[min(j+1,m)]-P[max(j-1,0)])[::-1]); s=1 if i%2 else -1; z=z0+(z1-z0)*i/n; q=an+s*(.75+.25*r.random()); (L1 if i%3 else L2).poly(leaf(p[0],p[1],q,.105*z,.046*z,s*-.35)); E.line(leaf(p[0],p[1],q,.090*z,.0001,s*-.35)[:14],[.0024,.001])
    for x0,y0 in((.25,0.),(.75,.5)):
        f=lambda P:np.asarray(P,float)*[1,1]+[x0,y0]; t=np.linspace(0,1,120); G=f(np.c_[.055*np.sin(2*np.pi*t+.6),1.-t]); twig(G,30,1.,1.,.0075)
        for k,(u,v,h) in enumerate(((.10,.90,1),(.33,.66,-1),(.58,.42,1),(.80,.18,-1))):   # side shoots with a bud
            q=G[int((1-v)*119)]; a=-np.pi/2+h*.85; P=np.c_[q[0]+h*np.linspace(0,1,24)*.105,q[1]-np.linspace(0,1,24)**.8*.115]; twig(P,6,.72,.45,.005); R1.poly(bloom(*P[-1],.021,5,k,.25)); R3.poly(bloom(P[-1][0],P[-1][1]+.004,.011,5,k)); [L2.poly(leaf(P[-1][0],P[-1][1]+.016,-np.pi/2+z,.030,.010)) for z in(-.6,.6)]
        for u,v,z,k in((-.012,.80,.074,.3),(.052,.690,.050,1.4),(.018,.30,.070,2.2),(-.056,.405,.047,.9),(-.030,.075,.040,2.9)): rose(x0+u,y0+v,z,k)
    l1,l2,s,r1,r2,r3,e,k1,k2=(q.out() for q in(L1,L2,S,R1,R2,R3,E,K,K2)); g=np.ones((N,N,3),np.float32)*rgb('#ebe2cb'); sh=pn(24,24,121)*.5; top=np.maximum.reduce([l1,l2,s,r1])
    for m,c in((k2*.55,'#d9cfa9'),(k1*.85,'#8d9a78'),(l2,'#8a9a6e'),(s,'#5d5b3d'),(l1,'#566b45'),(r1,'#d09a94'),(r2,'#b8646a'),(r3,'#8d3c47')): g=lay(g,np.clip(m*(1+.08*sh),0,1),c)
    g=lay(g,e*.55,'#4a3a30'); save('ff_cret.jpg',g*weave(N,3.6,122,.018))
def adam():
    """scroll damask of the white set after the painted chairs in Fig. 102 (C 84, Adams): on a dark ground one light stem climbs in curves and rolls up, left and right by turns, round a rosette; the next strip is its mirror, so the scrolls face in pairs, one half drop apart. The photograph shows scrolls, rosettes and the facing pairs; palmettes and husks between them are my filling in the manner of the style. Repeat 1.5 ft. Colours a guess: a dark rose, since reds came out dark on the plates of 1911"""
    F,M=Ink(),Ink(); an=lambda t:math.atan2(t[1],t[0])
    def cut(P,w=.0050):   # every shape keeps a thread of ground round it, as the weaver leaves one
        for s in(1,-1):
            for ox in(-1,0,1):
                for oy in(-1,0,1):
                    q=np.c_[.5+s*P[:,0]+ox,P[:,1]+oy]
                    if q[:,0].max()<0 or q[:,0].min()>1 or q[:,1].max()<0 or q[:,1].min()>1: continue
                    q=[np.round(q*F.S*16).astype(np.int32)]
                    for m,v in((F.m,255),(M.m,0)): cv2.polylines(m,q,True,0,round(w*2*F.S),cv2.LINE_AA,4); cv2.fillPoly(m,q,v,cv2.LINE_AA,4)
    def vein(L,w):
        for s in(1,-1): M.line(np.c_[.5+s*L[:,0],L[:,1]],w)
    def ribbon(P,w):
        t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; n=np.c_[-t[:,1],t[:,0]]; W=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(w)),w)[:,None]/2; return np.r_[P+n*W,(P-n*W)[::-1]]
    def frond(x,y,a,l,w,b=.3,lobes=5):   # acanthus: lobes that lean to the tip, a vein to each
        P=acanth(x,y,a,l,w,b,lobes,.46)
        if P[:,0].max()>-.003 and -.40<x<-.05 or P[:,0].min()<-.497 and -.45<x<-.10: return
        cut(acanth(x,y,a,l,w,b,lobes,.46)); R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); t=np.linspace(.04,.90,16); vein(np.c_[t*l,b*l*t*t]@R.T+[x,y],[.0044,.0018])
        for k in range(lobes):
            for h in(1,-1): t1=(k+.55)/lobes; t0=max(.02,t1-.75/lobes); e=w*math.sin(pi_*t1**.72)*.5; vein(np.array([[t0*l,b*l*t0*t0],[(t0+t1)/2*l,b*l*((t0+t1)/2)**2+h*e*.42],[t1*l+.10*w,b*l*t1*t1+h*e*.76]])@R.T+[x,y],[.0032,.0014])
    def rosette(x,y,r,k=0.,n=8):
        for f,z,wd in((1.,0.,.74),(.66,.5,.80)):
            for i in range(n): a=2*pi_*(i+z)/n+k; cut(np.c_[x+r*f*(.62*np.cos(a)+.40*np.cos(TT)*math.cos(a)-wd*.40*np.sin(TT)*math.sin(a)),y+r*f*(.62*np.sin(a)+.40*np.cos(TT)*math.sin(a)+wd*.40*np.sin(TT)*math.cos(a))],.0032); f==1. and vein(np.array([[x+r*.50*math.cos(a),y+r*.50*math.sin(a)],[x+r*.90*math.cos(a),y+r*.90*math.sin(a)]]),[.0030,.0014])
        cut(np.c_[x+r*.25*np.cos(TT),y+r*.25*np.sin(TT)],.0034); [M.dot(.5+s*x,y,r*.10) for s in(1,-1)]
    pi_=math.pi; TT=np.linspace(0,2*pi_,30)[:-1]; R0,R1=.204,.066
    # the climbing stem: two rolls in each repeat, (centre, hand). y down, the growth is upwards
    C=[(np.array([-.212,.25]),1),(np.array([-.288,.75]),-1)]
    def roll(c,h,n=150,turn=1.50,a0=.86): t=np.linspace(0,1,n); a=(pi_-a0 if h>0 else a0)+h*t*turn*2*pi_; r=R1+(R0-R1)*(1-t)**1.02; return np.c_[c[0]+r*np.cos(a),c[1]+r*np.sin(a)]
    J_=[]
    for i,(c,h) in enumerate(C):
        L=roll(c,h); T=np.gradient(L,axis=0); c2,h2=C[1-i]; up=roll(c2+[0,-1. if i==0 else 0.],h2); j0=36; p0,d0=L[j0],T[j0]/np.linalg.norm(T[j0]); p1,d1=up[0],np.gradient(up,axis=0)[0]; d1=d1/np.linalg.norm(d1); k=np.linalg.norm(p1-p0)*.95; t=np.linspace(0,1,40)[:,None]
        J_.append((2*t**3-3*t*t+1)*p0+(t**3-2*t*t+t)*k*d0+(-2*t**3+3*t*t)*p1+(t**3-t*t)*k*d1); cut(ribbon(np.r_[J_[-1],up[1:]],[.010,.022,.026,.027,.026,.024,.021,.017,.012,.007,.004]))
    for i,(c,h) in enumerate(C):
        L=roll(c,h); T=np.gradient(L,axis=0); J=J_[i]; q=lambda u,L=L,T=T:(L[int(u*149)],an(T[int(u*149)]))
        for u,sd,l,w,b,lo in((.965,1,.052,.028,.3,3),(.86,1,.064,.034,.35,3),(.75,1,.076,.040,.35,4),(.62,-1,.098,.046,.35,4),(.49,-1,.130,.060,.38,5),(.385,-1,.152,.068,.40,5),(.33,1,.088,.042,.40,4),(.47,1,.082,.040,.40,4),(.155,-1,.140,.062,.38,5),(.05,-1,.140,.062,.38,5),(.13,1,.100,.048,.40,4),(.015,1,.090,.044,.40,4)): p,a=q(u); frond(p[0],p[1],a+h*sd*.62,l,w,h*sd*b,lo)
        rosette(c[0]+.004*h,c[1],.062,.2*i)
        p,a=q(.245); z=an(J[12]-J[0]); frond(p[0],p[1],z-h*.34,.176,.076,-h*.28,5); frond(p[0],p[1],z+h*.46,.142,.062,h*.32,5)   # calyx where the next stem springs
        jm=J[25]; ta=an(J[26]-J[24]); s_=-h; st=crom_([jm,jm+[.050*math.cos(ta+s_*.8),.050*math.sin(ta+s_*.8)],jm+[.094*math.cos(ta+s_*1.05),.094*math.sin(ta+s_*1.05)],jm+[.125*math.cos(ta+s_*1.45),.125*math.sin(ta+s_*1.45)]],8); cut(ribbon(st,[.012,.010,.006])); pe,ae=st[-1],an(st[-1]-st[-3]); [cut(leaf(pe[0],pe[1],ae+z_,.056,.024,z_*.3)) for z_ in(-.75,.75,0)]; frond(jm[0],jm[1],ta+s_*.35,.080,.036,s_*.3,4)   # a tendril with a bud
    # between the pairs, on the axis: palmette on a cup, husks above it; one half drop apart
    for x0,y0 in((0.,.79),(-.5,.29)):
        for i in range(5): y=y0-.300+.036*i; [cut(leaf(x0,y,1.5708+z,.044-.0035*(4-i),.018,-z*.5),.0034) for z in(-.55,.55,0)]
        [frond(x0+sg*.014,y0-.352,(-.25 if sg>0 else pi_+.25)+z,.066-.010*abs(z),.030,-.3*sg,3) for sg in(1,-1) for z in((.75*sg),(-.35*sg))]; cut(bloom(x0,y0-.350,.022,6,.0),.0034); cut(bloom(x0,y0-.350,.010,6,.5),.0028)   # knot that the husks hang from
        for k in(3,2,1,0):
            for sg in((1,-1) if k else (1,)):
                L_=(.098,.092,.080,.062)[k]; t=np.linspace(0,1,22); ph=sg*k*(.30+.30*t**2); st=np.c_[x0+np.cumsum(np.sin(ph))*L_/22,y0-np.cumsum(np.cos(ph))*L_/22]; cut(ribbon(st,[.006,.010,.015,.019,.020,.015,.005]),.0036); vein(st[3:17],[.0028,.0014])
        cut(np.array([(x0-.030,y0),(x0+.030,y0),(x0+.023,y0+.022),(x0+.009,y0+.034),(x0+.008,y0+.052),(x0+.026,y0+.062),(x0+.026,y0+.071),(x0-.026,y0+.071),(x0-.026,y0+.062),(x0-.008,y0+.052),(x0-.009,y0+.034),(x0-.023,y0+.022)]),.0036); vein(np.array([[x0-.022,y0+.010],[x0+.022,y0+.010]]),[.003,.003])
        for sg in(1,-1): st=crom_([(x0+sg*.026,y0+.050),(x0+sg*.070,y0+.062),(x0+sg*.094,y0+.030),(x0+sg*.078,y0+.004)],8); cut(ribbon(st,[.006,.010,.007,.004]),.0036); cut(bloom(st[-1][0],st[-1][1],.013,5,.3),.0030); frond(x0+sg*.052,y0+.060,.45 if sg>0 else pi_-.45,.055,.026,.3*sg,3)
    f,m=np.clip(F.out(),0,1),np.clip(M.out(),0,1); y=np.arange(N)[:,None]; x=np.arange(N)[None]; g=np.ones((N,N,3),np.float32)*rgb('#6d2c34'); g=g*(1+.03*pn(70,70,171)+.05*np.sin(2*np.pi*(2*x+y)*128/N)+.035*pn(34,1.1,174))[...,None]
    hal=np.clip(cv2.GaussianBlur(np.roll(f,(3,2),(0,1)),(0,0),2.4)*1.6,0,1); g=lay(g,hal*.55,'#3d141b'); fig=np.ones((N,N,3),np.float32)*rgb('#d3c199'); lo=cv2.GaussianBlur(f,(0,0),7); fig=lay(fig,np.clip((.93-lo)*1.5,0,1)*.45,'#b39a70'); fig=lay(fig,m*.85,'#94704e'); fig=fig*(1+.055*np.sin(2*np.pi*y*256/N)+.03*pn(1.1,16,175))[...,None]
    save('ff_adam.jpg',lay(g,f,fig)*(1+.02*pn(1.3,1.3,172))[...,None])
def ring():
    """cloth of the satinwood set after the chair in Fig. 101 (C 76): light ring garlands about 4 in across, set close in staggered rows on a darker ground. That drawing is retouched, so the flowers in the rings are my reading of it. Repeat 1 ft: 8 rings. Colours a guess"""
    A,B,C,D,S,V=(Ink() for _ in range(6)); tau=2*math.pi; r_=np.random.default_rng(76)
    def cut(m,P,w=.0040):   # a thread of ground stays round every leaf
        for a in(-1,0,1):
            for b in(-1,0,1):
                q=np.asarray(P)+[a,b]
                if q[:,0].max()<0 or q[:,0].min()>1 or q[:,1].max()<0 or q[:,1].min()>1: continue
                q=[np.round(q*A.S*16).astype(np.int32)]
                for k in(A,B,C,D,V): cv2.polylines(k.m,q,True,0,round(w*2*A.S),cv2.LINE_AA,4); cv2.fillPoly(k.m,q,255 if k is m else 0,cv2.LINE_AA,4)
    Q=[(x,y) for j,y in enumerate((.125,.375,.625,.875)) for x in((.25,.75) if j%2==0 else (0.,.5))]
    for x,y in Q:   # ground: a fine sprig in the gaps left and right of each ring
        for z in(-.6,0,.6): S.poly(leaf(x+.25,y+.030,-1.5708+z,.060,.016,z*.4))
    for x,y in Q: t=np.linspace(0,tau,90); S.line(np.c_[x+.136*np.cos(t),y+.136*np.sin(t)],.0060)
    for n,(x,y) in enumerate(Q):
        for i in range(30):   # leaves in pairs along the ring, running both ways from the bottom to the bow of flowers at the top
            u=(i+.5)/30; a=tau/4+tau*u; h=1 if u<.5 else -1; d=a+h*tau/4; px,py=x+.136*math.cos(a),y+.136*math.sin(a); s=1 if i%2 else -1; l=leaf(px,py,d+s*h*.62,.058+.004*r_.random(),.029,-s*h*.25); cut(A if s*h>0 else B,l); V.line(leaf(px,py,d+s*h*.62,.044,.0001,-s*h*.25)[:14],[.0030,.0012])
        for a,f in((-tau/4,.031),(-tau/4-.36,.023),(-tau/4+.36,.023),(tau/8,.021),(tau*3/8,.021),(tau*5/8+.12,.019),(tau*7/8-.12,.019),(tau/4,.024)):
            px,py=x+.136*math.cos(a),y+.136*math.sin(a)
            for i in range(5): z=a+tau*i/5; cut(C,np.c_[px+f*(.50*math.cos(z)+.50*np.cos(E_:=np.linspace(0,tau,16)[:-1])),py+f*(.50*math.sin(z)+.50*np.sin(E_))],.0024)
            cut(D,np.c_[px+f*.26*np.cos(E_),py+f*.26*np.sin(E_)],.0020)
        for i in range(8): z=tau*i/8; cut(C if i%2==0 else B,leaf(x+.010*math.cos(z),y+.010*math.sin(z),z,.052 if i%2==0 else .036,.019 if i%2==0 else .012),.0030)   # small star flower in the middle
        cut(D,np.c_[x+.0095*np.cos(E_),y+.0095*np.sin(E_)],.0024)
    a,b,c,d,s,v=(np.clip(k.out(),0,1) for k in(A,B,C,D,S,V)); yy=np.arange(N)[:,None]; xx=np.arange(N)[None]; f=np.maximum.reduce([a,b,c,d]); g=np.ones((N,N,3),np.float32)*rgb('#3d5560'); g=g*(1+.035*pn(80,80,181)+.060*np.sin(tau*yy*112/N)+.03*pn(30,1.4,182))[...,None]; g=lay(g,s*.7,'#5c7680')
    g=lay(g,np.clip(cv2.GaussianBlur(np.roll(f,(3,2),(0,1)),(0,0),2.2)*1.5,0,1)*.5,'#1f3038'); fi=np.zeros((N,N,3),np.float32)
    for m,k in((a,'#d8cfae'),(b,'#a9b08f'),(c,'#d9b3a0'),(d,'#b98a4a')): fi+=m[...,None]*rgb(k)
    fi/=np.maximum(a+b+c+d,1e-3)[...,None]; fi=lay(fi,v*.6,'#8a8464'); fi=fi*(1+.045*np.sin(tau*(xx+2*yy)*96/N)+.03*pn(1.2,14,183))[...,None]; save('ff_ring.jpg',lay(g,f,fi)*(1+.02*pn(1.3,1.3,184))[...,None])
# ---------- openwork: four bands in one picture, transparent where the holes are. Across 1.5 ft. Rows from the top: lace edging .375 ft, net .5625 ft, cane .375 ft, brass gallery .1875 ft
def openwork():
    n=N; col=np.ones((n,n,3),np.float32)*rgb('#efe9da'); al=np.zeros((n,n),np.float32)
    A=Ink(n,2,.25,False); H=Ink(n,2,.25,False); k=6; w=1/k   # lace edging, scallops down
    for i in range(k):
        x=(i+.5)*w; a=np.linspace(0,np.pi,30); A.poly(np.r_[[(x-w/2,-.02),(x+w/2,-.02)],np.c_[x+np.cos(a)*w*.5,.150+np.sin(a)*.088]])
    for i in range(k):
        x=(i+.5)*w; a=np.linspace(0,np.pi,30)
        for q in np.linspace(.25,np.pi-.25,8): H.dot(x+math.cos(q)*w*.38,.150+math.sin(q)*.066,.0052)
        for q in range(8): b=q*np.pi/4; H.poly(leaf(x+.010*math.cos(b),.128+.010*math.sin(b),b,.030,.0135))
        for y in(.018,.034): [H.dot(x+(j-4)*w/9,y,.0046) for j in range(9)]
        for s in(-1,1): H.poly(leaf(x+s*w*.5,.075,1.57,.040,.012)); H.poly(leaf(x+s*w*.30,.062,1.57-s*.6,.026,.010)); H.dot(x+s*w*.5,.135,.006); H.dot(x+s*w*.5,.155,.005)
        H.dot(x,.066,.007); H.dot(x-w*.12,.078,.0045); H.dot(x+w*.12,.078,.0045)
    al[:256]=np.clip(A.out()*1.02-H.out(),0,1)
    h=384; y,x=np.mgrid[0:h,0:n].astype(np.float32); c=10.667; d1=np.abs(((x+y)/c)%1-.5)*2; d2=np.abs(((x-y)/c)%1-.5)*2; net=np.clip((np.maximum(d1,d2)-.70)*6,0,1); B=Ink(n,2,.375)   # net with sprigs and a wavy sprig line
    for i in range(4):
        for j in range(2):
            u,v=(i+(j%2)*.5+.25)/4,(j+.5)*.1875
            for q in range(6): B.poly(leaf(u,v,q*np.pi/3+.5,.034,.016))
            B.dot(u,v,.010); [B.poly(leaf(u+.125,v+.09,-1.57+q,.022,.009)) for q in(-.7,0,.7)]
    al[256:640]=np.maximum(net,B.out())
    c=32; y,x=y[:256],x[:256]; X,Y=(x%c)-c/2,(y%c)-c/2   # six way cane: pairs up and across, one each way on the slant
    st=lambda d,w:np.clip((w-np.abs(d))*1.2,0,1); up=np.maximum(st(X-9,2.6),st(X+9,2.6)); ac=np.maximum(st(Y-9,2.6),st(Y+9,2.6)); D1=((x+y)%c)-c/2; D2=((x-y)%c)-c/2; dg=np.maximum(st((np.abs(D1)-16),2.3),st((np.abs(D2)-16),2.3)); cane=np.maximum(np.maximum(up,ac),dg); al[640:896]=cane
    base=ramp(.55+.12*pn(3,30,140,n,256)+.1*pn(60,60,141,n,256),[(0,'#a87d42'),(.5,'#c79f5f'),(1,'#dcbd84')]); over=np.where((dg>.5)[...,None],base*.93,np.where((ac>up)[...,None],base*1.02,base)); col[640:896]=over*(1-.35*(1-cane))[...,None]
    G=Ink(n,2,.125,False); k=32   # pierced brass gallery: base strip, columns, small arches under the rail
    G.poly([(-.1,.002),(1.1,.002),(1.1,.022),(-.1,.022)]); G.poly([(-.1,.104),(1.1,.104),(1.1,.125),(-.1,.125)])
    for i in range(k+1): u=i/k; G.poly([(u-.0036,.02),(u+.0036,.02),(u+.0036,.106),(u-.0036,.106)]); G.dot(u,.062,.0068); a=np.linspace(0,np.pi,14); G.line(np.c_[u+.5/k+np.cos(a)*.5/k,.046-np.sin(a)*.020],.0060)
    al[896:]=G.out(); col[896:]=np.float32(rgb('#c9a052'))*(1+.05*pn(20,2,143,n,128))[...,None]
    th=1+.05*pn(1.3,1.3,142); col[:640]*=th[:640,:,None]; save('ff_open.png',np.dstack([col,al]))
# ---------- reliefs without colour
def spread(rows=2048):
    """white damask bed cover of the White Star Line, the whole of it, redrawn from surviving ones (purserslocker.co.uk): garter and star in seeded strapwork, shells, leaf sprays, key border with a star in each corner, lozenge trellis to the edge.
    Picture = 7.2 ft from the head (left) to the foot, 4.5 ft from the wall (bottom) to the front. The top of the badge points to the head. Relief only; sizes in inches from the middle: a to the right of the badge, b towards the head"""
    from PIL import Image,ImageDraw,ImageFont
    k=38.; W,H=int(86.4*k),int(54*k); C,F,V=(np.zeros((H,W),np.uint8) for _ in range(3)); px=lambda P:np.round(np.c_[(43.2-np.asarray(P,float)[:,1])*k,(27-np.asarray(P,float)[:,0])*k]*16).astype(np.int32)
    cord=lambda P,w=.17,cl=False:cv2.polylines(C,[px(P)],cl,255,max(1,round(w*k)),cv2.LINE_AA,4)
    vein=lambda P,w=.10:cv2.polylines(V,[px(P)],False,255,max(1,round(w*k)),cv2.LINE_AA,4)
    def fill(P,out=.12): cv2.fillPoly(F,[px(P)],255,cv2.LINE_AA,4); out and cord(P,out,True)
    def wipe(q,on=None,v=0): [cv2.fillPoly(m,[q],v,cv2.LINE_8,4) for m in(on or (C,F,V))]
    circ=lambda r,x=0,y=0,n=140:np.c_[x+r*np.cos(np.linspace(0,2*np.pi,n)),y+r*np.sin(np.linspace(0,2*np.pi,n))]; star=lambda R,x=0,y=0:np.array([(x+(R if i%2==0 else R*.40)*math.sin(i*math.pi/5),y+(R if i%2==0 else R*.40)*math.cos(i*math.pi/5)) for i in range(10)])
    # garter, letters, star
    for r,w in((8.6,.20),(8.15,.10),(6.15,.10),(5.75,.20)): cord(circ(r),w)
    fill(star(4.5),.17); fo=ImageFont.truetype('/System/Library/Fonts/Supplemental/SuperClarendon.ttc',150,index=2); T_='WHITE STAR LINE'; adv=[fo.getlength(c)+(16 if c!=' ' else -8) for c in T_]; th=-126.; per=208./sum(adv)
    for c,ad in zip(T_,adv):
        an=math.radians(th+ad*per/2); th+=ad*per
        if c==' ': continue
        im=Image.new('L',(260,260)); ImageDraw.Draw(im).text((130,200),c,255,font=fo,anchor='ms'); q=1.42/108.   # inches for one pixel of the letter
        u,r_=np.array([math.sin(an),math.cos(an)]),np.array([math.cos(an),-math.sin(an)]); f=lambda i,j:(lambda p:(np.array([(43.2-p[1])*k,(27-p[0])*k])))(u*6.46+r_*(i-130)*q+u*(200-j)*q)
        o=f(0,0); M_=np.c_[f(1,0)-o,f(0,1)-o,o].astype(np.float64); L=cv2.warpAffine(np.array(im),M_,(W,H),flags=cv2.INTER_AREA); F[:]=np.maximum(F,L); C[:]=np.maximum(C,cv2.morphologyEx(L,cv2.MORPH_GRADIENT,np.ones((3,3),np.uint8)))
    pol=lambda r,d:np.array([r*math.sin(math.radians(d)),r*math.cos(math.radians(d))])
    for d in(94,104,114): cord(circ(.27,*pol(7.15,d),n=20),.13)
    fr=lambda d,P:np.array([pol(7.15,d)+p[0]*np.array([math.cos(math.radians(d)),-math.sin(math.radians(d))])+p[1]*np.array([math.sin(math.radians(d)),math.cos(math.radians(d))]) for p in P])   # x along the strap, y outwards
    t=np.linspace(0,1,24)[:,None]; q=(1-t)**2*fr(124,[(0,1.2)])[0]+2*t*(1-t)*fr(128,[(0,4.4)])[0]+t*t*fr(139,[(0,4.9)])[0]; n=np.gradient(q,axis=0); n=np.c_[-n[:,1],n[:,0]]/np.linalg.norm(n,axis=1)[:,None]; w=1.10-.25*t; TAIL=np.r_[q+n*w,(q-n*w)[::-1]]
    # strapwork round it, seeded
    s=11.2; Q=[(s,s-4.6),(s-2.0,s-4.6),(s-2.0,s-2.0),(s-4.6,s-2.0),(s-4.6,s)]; fq=lambda o:[(a*(1-o/s)*sx,b*(1-o/s)*sy) for sx,sy,z in((1,1,1),(-1,1,-1),(-1,-1,1),(1,-1,-1)) for a,b in Q[::z]]
    cord(fq(0),.20,True); cord(fq(.42),.10,True); cord(fq(1.05),.17,True); Z=np.zeros((H,W),np.uint8); wipe(px(fq(1.25)),(Z,),255); wipe(px(circ(8.85)),(Z,)); wipe(px(TAIL),(Z,))
    a=(27-(np.arange(H)[:,None]+.5)/k).astype(np.float32); b=(43.2-(np.arange(W)[None]+.5)/k).astype(np.float32); ro=np.floor(b/.40); sd=np.exp(-((((a/.54+.5*(ro%2))%1-.5)*.54/.15)**2+(((b/.40)%1-.5)*.40/.085)**2))
    sy4=[(1,1),(-1,1),(-1,-1),(1,-1)]
    for sx,sy in sy4:
        f=lambda P:np.asarray(P,float)*[sx,sy]
        for i in range(7): z=math.pi/4+(i-3)*.36; fill(f(leaf(s-2.3+.55*math.cos(z),s-2.3+.55*math.sin(z),z,3.7-.25*abs(i-3),1.05,0,16,.8)),.11)   # shells
        cord(f(circ(.42,s-2.3,s-2.3,24)),.15)
        # stems that run out to the head and to the foot, with leaves
        G=crom_([(1.2,11.6),(2.6,14.6),(6.8,16.0),(11.0,17.8),(12.7,21.8),(10.4,25.4),(7.0,25.2),(6.6,22.6),(8.4,21.9)],10); cord(f(G),.17); T=np.gradient(G,axis=0)
        for i,(j,l,w,h) in enumerate(((9,3.2,1.3,-1),(16,3.4,1.4,1),(25,3.6,1.5,-1),(33,3.3,1.4,1),(42,3.2,1.4,-1),(50,3.0,1.2,1),(57,2.6,1.1,-1))): z=math.atan2(T[j][1],T[j][0])+h*.85; fill(f(acanth(G[j][0],G[j][1],z,l,w,h*-.25,4,.30)),.11); vein(f(leaf(G[j][0],G[j][1],z,l*.85,.0001,h*-.25)[:14]))
        for r in(.95,.50): cord(f(bloom(9.2,21.6,r,6)),.12,True)
        H_=crom_([(.6,17.),(2.0,20.),(1.2,23.8),(3.2,27.4),(6.2,28.8),(9.6,28.2)],8); cord(f(H_),.14); T=np.gradient(H_,axis=0); [fill(f(leaf(H_[j][0],H_[j][1],math.atan2(T[j][1],T[j][0])+h*.8,2.3,.9,h*-.3)),.10) for j,h in((8,1),(14,-1),(20,1),(26,-1),(33,1),(39,-1))]
        [fill(f(leaf(12.6,4.2*q_,(.5 if q_ else 0.),1.6,.7)),.09) for q_ in(0,1)]
        # corner: star in a lobed field, two paterae
        ca,cb=16.95,33.2; [cord(f(circ(r,ca-4.1,cb-2.1,40)),w) for r,w in((1.55,.16),(1.2,.09),(.30,.12))]; [cord(f([(ca-4.1+.4*math.cos(z),cb-2.1+.4*math.sin(z)),(ca-4.1+1.15*math.cos(z),cb-2.1+1.15*math.sin(z))]),.09) for z in np.arange(8)*math.pi/4]; cord(f(curl(ca-3.2,cb-5.2,1.5,1.1,2.2,1,40)),.13); cord(f(curl(ca-7.0,cb-2.6,1.2,1.1,-.6,-1,40)),.13)
    for sy in(1,-1): f=lambda P:np.asarray(P,float)*[1,sy]; [(fill(f(acanth(0,12.0,math.pi/2+z,5.4-.8*abs(z)*1.6,1.5,-z*.35,5,.30)),.12),vein(f(leaf(0,12.0,math.pi/2+z,4.4-.8*abs(z)*1.6,.0001,-z*.35)[:14]))) for z in(-1.15,-.6,0,.6,1.15)]; cord(f(circ(.8,0,12.,30)),.16); fill(star(1.5,0,27.6*sy),.12)
    # the strap: its tail hangs out through a loop, then the buckle
    e,d0=q[-1],q[-1]-q[-2]; a0=math.atan2(d0[1],d0[0]); wipe(px(TAIL*1.0)); [(wipe(px(leaf(e[0],e[1],a0+z,2.6,1.0))),fill(leaf(e[0],e[1],a0+z,2.4,.80),.10)) for z in(-1.1,1.1,-.55,.55,0)]; fill(TAIL,.16); cord(q+n*(w-.32),.08); cord(q-n*(w-.32),.08)
    B=[(-1.5,-1.9),(-.5,-2.2),(0,-1.9),(.5,-2.2),(1.5,-1.9),(1.75,0),(1.5,1.9),(.5,2.2),(0,1.9),(-.5,2.2),(-1.5,1.9),(-1.75,0)]
    P=fr(126,[(-1.0,-1.45),(1.0,-1.45),(1.05,1.55),(-1.05,1.55)]); wipe(px(P)); fill(P,.16); [cord(fr(126,[(-1.,y),(1.,y)]),.09) for y in(-1.12,1.22)]; cord(circ(.24,*fr(126,[(0,.1)])[0],n=20),.12)
    P=fr(151,B); wipe(px(P)); fill(P,.18); I_=fr(151,[(x*.58,y*.64) for x,y in B]); wipe(px(I_)); cord(I_,.13,True); cord(fr(151,[(-1.75,0),(1.35,0)]),.24)
    # key border
    def key(p0,d,up,n,step):
        for i in range(n): o=np.array(p0)+np.array(d)*step*i; q=step/5.; cv2.polylines(F,[px([o+np.array(d)*x*q+np.array(up)*y*q for x,y in((0,0),(0,4),(4,4),(4,1.15),(1.6,1.15),(1.6,2.7),(2.7,2.7))])],False,255,round(.30*k),cv2.LINE_AA,4)
        cv2.polylines(F,[px([np.array(p0),np.array(p0)+np.array(d)*step*n])],False,255,round(.30*k),cv2.LINE_AA,4)
    na,nb=9,20; ia,ib=13.4,30.0; sa,sb=2*ia/na,2*ib/nb
    for g in(1,-1): key((-ia*g,(31.95)*g),(g,0),(0,g),na,sa); key((15.70*g,ib*g),(0,-g),(g,0),nb,sb)
    R4=lambda x,y:[(x,y),(-x,y),(-x,-y),(x,-y)]; [cord(R4(15.2+o,31.45+o),w,True) for o,w in((0,.18),(-.45,.10),(3.55,.18),(4.0,.10))]
    X_=np.zeros((H,W),np.uint8)
    for sx,sy in sy4:   # the lobed fields wipe out what is under them
        an=np.linspace(0,2*np.pi,121)[:-1]; r=2.75+.62*np.abs(np.cos(2*an))**.6; P=np.c_[16.95*sx+r*np.cos(an),33.2*sy+r*np.sin(an)]
        wipe(px(P)); wipe(px(P),(X_,),255)
        cord(P,.20,True); cord(np.c_[16.95*sx+r*.86*np.cos(an),33.2*sy+r*.86*np.sin(an)],.09,True); fill(star(1.95,16.95*sx,33.2*sy),.13)
    # trellis to the edge
    p=1.8; tri=lambda q:np.abs((q/p)%1-.5)*p; e=lambda d,o,w:np.exp(-((d-o)/w)**2); d1,d2=.5*p-tri(a+b),.5*p-tri(a-b); la=np.maximum(e(d1,.17,.075),e(d2,.17,.075)); u,v=(((a+b)/p)%1-.5)*p,(((a-b)/p)%1-.5)*p; la=np.maximum(la,np.maximum(np.exp(-((u/.42)**2+(v/.10)**2)),np.exp(-((v/.42)**2+(u/.10)**2)))*.9); la=np.maximum(la,np.exp(-((d1**2+d2**2)/.19**2)))
    ou=((np.abs(a)>19.35)|(np.abs(b)>35.6)).astype(np.float32)
    g=lambda m,s_:cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),s_*k); d=cv2.distanceTransform((F>127).astype(np.uint8),cv2.DIST_L2,5)/k; h=np.maximum.reduce([.062*g(C,.045),.052*np.sqrt(np.clip(d/.30,0,1))-.030*g(V,.04),.040*sd*(Z>0),.046*la*ou*(X_<128)]); h=cv2.GaussianBlur(h.astype(np.float32),(0,0),.030*k)
    h=cv2.resize(h,(2048,rows),interpolation=cv2.INTER_AREA); pk=cv2.GaussianBlur(h,(0,0),9); h=h+pk*.16*pn(7,10*rows/2048,151,2048,rows)   # the cloth draws in a little beside the raised work
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5/(86.4/2048); dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5/(54/rows); n=np.dstack([-dx,dy,np.ones_like(h)*1.15]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n*.5+.5
def crom_(P,k=8):
    """smooth curve through points"""
    P=np.asarray(P,float); Q=np.r_[[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]; o=[]
    for i in range(1,len(Q)-2):
        for t in np.linspace(0,1,k,endpoint=False): a,b,c,d=Q[i-1:i+3]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[P[-1]])
def quilt(cols=1195,rows=768):
    """down quilt, whole, after B 57, B 58 and C 64: two channels round the edge, then lobes round two medallions, puckered at the stitching. 1 by 1 = the whole quilt, long side across"""
    W,H=1024,1024; UX,UY=5.6,3.6; y,x=np.mgrid[0:H,0:W].astype(np.float32); L=np.zeros((H,W),np.uint8)   # stitch lines drawn in feet
    P=lambda pts:[np.round(np.array(pts)*[W/UX*16,H/UY*16]).astype(np.int32)]; ln=lambda pts,cl=False:cv2.polylines(L,P(pts),cl,255,3,cv2.LINE_AA,4)
    for d in(.30,.62): ln([(d,d),(UX-d,d),(UX-d,UY-d),(d,UY-d)],True)
    for sx in(0,1):
        for sy in(0,1): f=lambda a,b:(UX-a if sx else a,UY-b if sy else b); ln([f(0,0),f(.62,.62)])
    t=np.linspace(0,2*np.pi,90); C=((1.71,1.8),(3.89,1.8))
    for cx,cy in C:
        ln(np.c_[cx+.36*np.cos(t),cy+.36*np.sin(t)],True)
        for k in range(8): a=k*np.pi/4+np.pi/8; ln(crv([(cx+.36*math.cos(a),cy+.36*math.sin(a)),(cx+.70*math.cos(a+.16),cy+.70*math.sin(a+.16)),(cx+1.09*np.clip(1.18*math.cos(a),-1,1),cy+1.18*np.clip(1.18*math.sin(a),-1,1))]))
        for k in range(8): a=k*np.pi/4; b=[(cx+1.02*math.cos(a+q),cy+1.02*math.sin(a+q)) for q in(-.27,0,.27)]; ln(crv([b[0],((b[1][0]-cx)*.80+cx,(b[1][1]-cy)*.80+cy),b[2]]))
    ln([(2.8,.62),(2.8,2.98)])
    y1=np.minimum(np.minimum(x,W-x)*UX/W,np.minimum(y,H-y)*UY/H)*W/UX; d=cv2.distanceTransform((L<90).astype(np.uint8),cv2.DIST_L2,5); d=np.minimum(d,y1*.8); puff=np.sqrt(np.clip(d/52,0,1))*30; gy,gx=np.gradient(cv2.GaussianBlur(d.astype(np.float32),(0,0),7)); an=np.arctan2(gy,gx)
    tang=(-np.sin(an)*x+np.cos(an)*y); pk=np.sin(tang/7.+pn(30,30,160)*2.4)*np.exp(-d/16.)*2.6+np.sin(tang/14.+pn(50,50,161)*2.6)*np.exp(-d/34.)*2.4; h=cv2.GaussianBlur((puff+pk+1.2*pn(36,36,162)).astype(np.float32),(0,0),1.5); w,k=cols,.55; h=cv2.resize(h,(w,rows),interpolation=cv2.INTER_AREA); dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k*w/W; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k*rows/H; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return n*.5+.5
def crv(p,k=12):
    p=np.asarray(p,float); t=np.linspace(0,1,k*2)[:,None]; return (1-t)**2*p[0]+2*t*(1-t)*(2*p[1]-(p[0]+p[2])/2)+t*t*p[2]
def bed():
    """relief of the bedding in one picture of 2048 px, 284 px to the foot: above, 1280 rows, the bed cover; below left, 1195 by 768 px, the down quilt; the rest is flat"""
    a=np.ones((2048,2048,3),np.float32)*[.5,.5,1.]; a[:1280]=spread(1280); a[1280:,:1195]=quilt(); save('ff_bed_n.png',a)
def oldspread(): save('ff_spread_n.png',spread())   # only for rooms lit before the two were joined
ALL=dict(anne=anne,mahog=mahog,satin=satin,walnut=walnut,moq=moq,broc=broc,adam=adam,ring=ring,hair=hair,acan=acan,cret=cret,openwork=openwork,bed=bed)
if __name__=='__main__':
    for k in sys.argv[1:] or ALL: (ALL.get(k) or globals()[k])()
