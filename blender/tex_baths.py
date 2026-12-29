"""Pictures for the second version of the baths (prefix tb_; the b_ pictures of the first version stay as they are, some are used again). Drawn from scratch, nothing copied.
Field tile: after the six Pilkington tiles sold at Woolley & Wallis and the panel on the wreck: stacked palmettes on a cobalt foot with a crescent, half a step lower in every second row, hanging leaf and S-leaf between them. 24 x 12 in, tiles 6 in.
Border: measured on the photograph of Titanic's room: rosette with eight dotted petals every 24 in, half way between a flower in profile; 6 in edging strips on both sides, dark and light mixed."""
import os,math,numpy as np,cv2
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex/'); pi=np.pi
def save(n,a,q=91): a=np.clip(a,0,255).astype('u1'); cv2.imwrite(T+n,cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA if a.shape[2]==4 else cv2.COLOR_RGB2BGR),[1,q] if n.endswith('jpg') else [16,9])
def nz(w,h,sc,seed):
    r=np.random.default_rng(seed).standard_normal((h,w)).astype('f4'); f=np.fft.rfft2(r); ky=np.fft.fftfreq(h)[:,None]; kx=np.fft.rfftfreq(w)[None]; a=np.fft.irfft2(f*np.exp(-2*(pi*sc)**2*(kx**2+ky**2)),s=(h,w)).astype('f4'); return (a-a.mean())/(a.std()+1e-9)
def nzu(W,H,sc,seed,k=4): return cv2.resize(nz(W//k,H//k,sc/k,seed),(W,H),interpolation=cv2.INTER_CUBIC)
def nrm(n,h,st):   # height -> normals, wraps round
    p=np.pad(h.astype('f4'),1,mode='wrap'); dx=(p[1:-1,2:]-p[1:-1,:-2])*st; dy=(p[2:,1:-1]-p[:-2,1:-1])*st; l=np.sqrt(dx*dx+dy*dy+1); save(n,np.stack([(-dx/l)*127.5+127.5,(dy/l)*127.5+127.5,(1/l)*127.5+127.5],2))
lerp=lambda a,b,t:np.asarray(a,'f4')*(1-t[...,None])+np.asarray(b,'f4')*t[...,None]; ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
class Cv:
    def __init__(s,w,h,k): s.w,s.h,s.k=w,h,k; s.W,s.H=int(round(w*k)),int(round(h*k)); s.L={}
    def lay(s,n):
        if n not in s.L: s.L[n]=np.zeros((s.H,s.W),'u1')
        return s.L[n]
    def off(s,P,m=.4):
        P=np.asarray(P,float); lo,hi=P.min(0),P.max(0)
        for dx in(-s.w,0,s.w):
            for dy in(-s.h,0,s.h):
                if hi[0]+dx<-m or lo[0]+dx>s.w+m or hi[1]+dy<-m or lo[1]+dy>s.h+m: continue
                yield np.round(np.stack([(P[:,0]+dx)*s.k,(s.h-P[:,1]-dy)*s.k],1)*16).astype(np.int32)
    def fill(s,P,**v):
        for q in s.off(P):
            for n,x in v.items(): cv2.fillPoly(s.lay(n),[q],int(x),cv2.LINE_AA,4)
    def line(s,P,w,closed=False,**v):
        for q in s.off(P):
            for n,x in v.items(): cv2.polylines(s.lay(n),[q],closed,int(x),max(1,int(round(w*s.k))),cv2.LINE_AA,4)
def crv(p,n=22):
    p=np.asarray(p,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]; o+=[.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.arange(n)/n]
    return np.array(o+[p[-1]])
def leaf(p,w,nt=6,serr=.3,pw=.8,n=70):
    S=crv(p,n); G=np.gradient(S,axis=0); G/=np.linalg.norm(G,axis=1,keepdims=True)+1e-9; N=np.c_[-G[:,1],G[:,0]]; t=np.linspace(0,1,len(S)); W=w*np.sin(pi*t**pw)**.75; f=t*nt-np.floor(t*nt); r=W*(1-serr*(1-f)); r[-1]=0; a=(w*serr*.55*f*(t<.97))[:,None]*G
    return np.r_[S+N*r[:,None]+a,(S-N*r[:,None]+a)[::-1]],S,N,W,t
ci=lambda x,y,r,n=28:np.c_[x+r*np.cos(np.linspace(0,2*pi,n,endpoint=False)),y+r*np.sin(np.linspace(0,2*pi,n,endpoint=False))]
# ================= field tiles
INK=.042
def fieldtiles():
    c=Cv(24,24,2048/24*2); rs=np.random.default_rng(3); [c.lay(n) for n in('tur','cob','vio','ink')]
    def sh(P,ink=INK,**v): d=dict(tur=0,cob=0,vio=0,ink=0); d.update(v); c.fill(P,**d); c.line(P,ink,True,ink=255)
    def lf(p,w,nt=6,serr=.3,side=1,cob=210,pw=.8,tip=.80):
        P,S,N,W,t=leaf(p,w,nt,serr,pw); sh(P,tur=255); e=t>.12; a,b=(S+N*(side*W*.45)[:,None])[e],(S+N*(side*W*.93)[:,None])[e]; c.fill(np.r_[a,b[::-1]],cob=cob); e=t>tip; c.fill(np.r_[(S+N*W[:,None]*.8)[e],(S-N*W[:,None]*.8)[e][::-1]],cob=cob)
        c.line(P,INK,True,ink=255); return S,N,W,t
    def alm(S,W,a,b,k=.36):
        i,j=int(a*(len(S)-1)),int(b*(len(S)-1)); q=[S[i],S[(i+j)//2],S[j]]; w=W[(i+j)//2]*k; sh(leaf(q,w,1,0.,1.)[0],INK*.8); c.fill(leaf([q[0]*.8+q[1]*.2,q[1],q[2]*.8+q[1]*.2],w*.62,1,0.,1.)[0],vio=255)
    def stem(p,w=.15): S=crv(p); c.line(S,w+.085,ink=255); c.line(S,w,tur=0,cob=0,vio=0,ink=0)
    def twig(p,w=.30,cob=120): S=crv(p); c.line(S,w+.085,ink=255); c.line(S,w,tur=255,cob=0,vio=0,ink=0); c.line(S+[.05,-.05],w*.4,cob=cob)
    def bl(x,y,r=.36,a=0.):
        P=[ci(x+.56*r*np.cos(a+i*2*pi/5+pi/2),y+.56*r*np.sin(a+i*2*pi/5+pi/2),r*.47,18) for i in range(5)]
        for q in P: c.fill(q,tur=0,cob=0,vio=0,ink=0); c.line(q,INK*.8,True,ink=255)
        for q in P: c.fill(ci(*(q.mean(0)*.93+np.array([x,y])*.07),r*.36,16),ink=0)
        c.fill(ci(x,y,r*.36,16),vio=200,cob=150,ink=0); c.line(ci(x,y,r*.36,16),INK*.8,True,ink=255)
    def palm(x0,y0,bold):
        j=lambda a=.05:rs.normal(0,a,2); Q=lambda p,q=1:[(x0+q*a+j(.03)[0],y0+b+j(.03)[1]) for a,b in p]; cb=int(150+90*bold)
        for q in(-1,1):   # beside the foot: hanging leaf, arch, S-leaf (X counted from the neighbour's tile edge)
            Z=lambda p:Q([(9-a,b) for a,b in p],q)
            twig(Z([(1.35,2.0),(1.6,.9),(1.85,-.1),(2.62,-1.5)]),.24,cb); lf(Z([(1.75,3.7),(.95,3.85),(.55,4.75),(.02,5.05)]),.33,4,.25,q,cb); S,N,W,t=lf(Z([(2.3,4.7),(2.12,3.3),(1.15,2.05),(-.45,1.05)]),.82,10,.30,-q,cb+20,.7,.55); lf(Z([(1.45,1.95),(2.2,2.05),(3.0,1.70)]),.25,3,.2,q,cb)
            twig(Z([(2.0,3.9),(2.1,4.75),(2.55,5.3),(3.1,5.0),(3.45,4.3)]),.27,cb); lf(Z([(2.5,5.25),(3.0,5.4),(3.6,5.05)]),.17,2,.2,q,cb); S,N,W,t=lf(Z([(3.3,4.55),(4.15,3.0),(5.25,1.3),(6.2,-.45)]),1.02,10,.27,-q,cb); stem([S[int(.30*len(S))],S[int(.55*len(S))],S[int(.80*len(S))]],.12)
            for e in((4.05,2.2),(5.0,2.75)): lp=leaf(Z([(4.2,3.35),((4.2+e[0])/2+(.12 if e[0]>4.5 else -.1),2.95),e]),.2,1,0.)[0]; sh(lp,INK*.8); c.fill(leaf(Z([(4.2,3.15),((4.2+e[0])/2+(.12 if e[0]>4.5 else -.1),2.9),(e[0],e[1]+.12)]),.10,1,0.)[0],vio=255)
            bl(*Z([(4.95,1.95)])[0]); bl(*Z([(5.45,.72)])[0],.33)
            twig(Q([(.45,1.15),(1.7,.52),(2.9,-.12),(4.15,-.5),(4.85,-1.25)],q),.30,cb); lf(Q([(1.75,.55),(2.2,.95),(2.55,.8)],q),.17,2,.2,q,cb)
        LB=[]
        c.fill(np.c_[x0+1.75*np.cos(np.linspace(0,2*pi,40)),y0+7.45+1.9*np.sin(np.linspace(0,2*pi,40))],tur=255,ink=0,cob=0,vio=0)
        for p,w in((((.25,6.1),(2.1,6.75),(3.85,7.75)),.66),(((.25,6.5),(1.75,7.7),(3.35,9.45)),.68),(((.12,6.8),(1.25,8.7),(2.4,10.85)),.68)):
            for q in(-1,1): LB.append((*lf(Q(p,q),w,7,.30,q,cb,1.05),w))
        LB.append((*lf(Q([(0,7.),(0,9.4),(0,11.85)]),.74,8,.30,1,cb,1.1),.74)); c.fill(np.c_[x0+1.35*np.cos(np.linspace(0,2*pi,40)),y0+7.5+1.35*np.sin(np.linspace(0,2*pi,40))],tur=255,ink=0,cob=0,vio=0)
        for S,N,W,t,w in LB: alm(S,W,.55,.90,.42)
        for p,w in((((.15,3.1),(1.6,4.75),(3.3,5.80)),.66),(((.15,2.45),(1.5,3.35),(3.05,4.05)),.62)):
            for q in(-1,1): S,N,W,t=lf(Q(p,q),w,7,.30,-q,cb,.95); alm(S,W,.60,.92,.40)
        c.fill(np.array(Q([(-.55,2.5),(.55,2.5),(.95,4.2),(.6,5.6),(-.6,5.6),(-.95,4.2)])),tur=255,ink=0,cob=0,vio=0)
        for a,b in((0,9.0),(.72,8.5),(-.72,8.5),(1.38,7.84),(-1.38,7.84),(2.0,6.72),(-2.0,6.72)): stem(Q([(a*.12,6.2),(a*.62,6.2+(b-6.2)*.55),(a,b)]),.13)
        for a,b in((0,4.15),(1.25,3.3),(-1.25,3.3),(1.65,4.95),(-1.65,4.95)): stem(Q([(a*.1,2.5),(a*.55,2.5+(b-2.5)*.6),(a,b)]),.13)
        for a,b in((0,9.0),(.72,8.5),(-.72,8.5),(1.38,7.84),(-1.38,7.84),(2.0,6.72),(-2.0,6.72)): bl(*Q([(a,b)])[0],.37,rs.uniform(0,1))
        for a,b in((0,4.15),(1.25,3.3),(-1.25,3.3),(1.65,4.95),(-1.65,4.95)): bl(*Q([(a,b)])[0],.42 if a==0 else .37,rs.uniform(0,1))
        for i in range(9): a=i*2*pi/9; q=ci(x0+.56*np.cos(a),y0+6.02+.56*np.sin(a),.27,18); c.fill(q,tur=0,cob=0,ink=0,vio=0); c.line(q,INK,True,ink=255); c.fill(ci(x0+.56*np.cos(a),y0+6.02+.56*np.sin(a),.19,16),tur=255,cob=250)
        c.fill(ci(x0,y0+6.02,.36),tur=0,cob=0,vio=0,ink=0); c.line(ci(x0,y0+6.02,.36),INK,True,ink=255); c.fill(ci(x0,y0+6.02,.17),tur=255,cob=250)
        H=[(0,2.62),(.42,2.5),(.72,2.12),(1.0,1.9),(1.36,1.86),(1.5,1.55),(1.28,1.28),(.95,1.32),(.72,1.02),(.66,.74),(.42,.62),(.2,.42),(0,.12)]; H=np.array(Q(H)+[(2*x0-a,b) for a,b in Q(H)[::-1]]); sh(H,INK,tur=255,cob=235)
        an=np.linspace(-pi*1.28,pi*.28,30); R_=np.c_[x0+.44*np.cos(an),y0+1.86+.44*np.sin(an)]; c.line(R_,.22,ink=255); c.line(R_,.14,tur=0,cob=0,ink=0,vio=0); c.fill(ci(x0,y0+1.96,.25),tur=255,cob=120,ink=0); c.line(ci(x0,y0+1.96,.25),INK,True,ink=255)
        for q in(-1,1): an=np.linspace(0,1.6*pi,16); c.line(np.c_[x0+q*(.22-.13*np.cos(an)*(1-an/9)),y0+.72+.15*np.sin(an)*(1-an/9)],.045,tur=60,cob=0)
    palm(0,0,.45); palm(12,6,.95); palm(0,12,.75); palm(12,18,.25)
    W=H=2048; g=lambda n,s:cv2.resize(cv2.GaussianBlur(c.lay(n),(0,0),s) if s else c.lay(n),(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
    tur,cob,vio,ink,pool=g('tur',4),g('cob',8),g('vio',2.5),g('ink',1.2),g('ink',26); n1,n2,n3=nzu(W,H,40,1),nzu(W,H,9,2),nz(W,H,2.2,4); var=np.zeros((H,W),'f4'); cv_=np.zeros((H,W),'f4'); wv=np.zeros((H,W),'f4'); tx=np.zeros((H,W),'f4'); ty=np.zeros((H,W),'f4'); s=W//4; e=round(3*W/24)
    for i in range(4):
        for k in range(4):
            y=slice(i*s,(i+1)*s); a=(k*s+e)%W; X=np.arange(a,a+s)%W; var[y][:,X]=rs.uniform(-.22,.16); cv_[y][:,X]=rs.uniform(-.25,.25); wv[y][:,X]=rs.normal(0,3.2); tx[y][:,X]=rs.normal(0,1); ty[y][:,X]=rs.normal(0,1)
    d=np.clip(.30+.95*pool+.10*n1+.10*n2+.6*var,0,1); tq=lerp((146,205,214),(34,140,178),d); wh=np.array((226,219,207),'f4')+(wv+2.2*n1+1.1*n3)[...,None]; col=wh*(1-(tur*np.clip(.92+var,.55,1.))[...,None])+tq*(tur*np.clip(.92+var,.55,1.))[...,None]
    halo=np.clip(cv2.GaussianBlur(tur,(0,0),7)-tur,0,1)*.35; col=col*(1-halo[...,None])+np.array((150,200,208))*halo[...,None]; cc=np.clip(cob*(.88+cv_+.12*n2),0,1)*np.clip(tur*1.3,0,1); col=lerp(np.zeros(3),(1,1,1),np.ones((H,W),'f4'))*col*(1-cc[...,None])+lerp((52,96,178),(24,58,140),np.clip(.4+pool+.2*n2,0,1))*cc[...,None]; v=vio*.85; col=col*(1-v[...,None])+np.array((88,96,168))*v[...,None]; k=np.clip(ink*1.05,0,1)*np.clip(.86+.10*n2,0,1); col=col*(1-k[...,None])+np.array((58,80,46))*k[...,None]
    lab=np.full((H,W),255,'u1'); p=rs.integers(0,W,(26000,2)); lab[p[:,1],p[:,0]]=0; L=cv2.distanceTransformWithLabels(lab,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)[1]; cr=((L!=np.roll(L,1,0))|(L!=np.roll(L,1,1))).astype('f4'); col*=1-(cr*.055)[...,None]
    o=col.copy(); ed=np.ones((H,W),'f4')*99
    for i in range(4):   # each tile set a hair out of place
        for q in range(4): a=(q*s+e); X=np.arange(a,a+s); dx,dy=rs.integers(-2,3,2); o[np.ix_(np.arange(i*s,(i+1)*s),X%W)]=col[np.ix_(np.clip(np.arange(i*s,(i+1)*s)+dy,0,H-1),(X+dx)%W)]
    x=np.abs((np.arange(W)-e+s/2)%s-s/2); y=np.abs((np.arange(H)+s/2)%s-s/2); ed=np.minimum(x[None],y[:,None]); gr=1-ss(1.3,2.7,ed); o=o*(1-.16*(1-ss(2,9,ed)))[...,None]; o=o*(1-gr[...,None])+np.array((196,188,172))*gr[...,None]; save('tb_tile.jpg',o,90)
    hh=ss(1,9,ed)*3.2+.5*n1+.25*n2-.25*ink*3; X=(np.arange(W)-e)%s/s-.5; Y=np.arange(H)%s/s-.5; hh=hh+(tx*X[None]+ty*Y[:,None])*2.2; nrm('tb_tile_n.png',cv2.resize(hh,(1024,1024),interpolation=cv2.INTER_AREA),.32)
# ================= border strip, u across .90 ft (edging 1.3 in, tile 8.2 in, edging), v along 24 in
def border():
    w=10.8; c=Cv(w,24,2048/24*2); N=['wht','tur','grn','red','ink']; [c.lay(n) for n in N]; rs=np.random.default_rng(8); I=.05
    def sh(P,n,ink=I): c.fill(P,**{k:(255 if k==n else 0) for k in N}); c.line(P,ink,True,ink=255)
    def lf(p,wd,nt,n='wht',vein='tur',serr=.22): P,S,Nn,W,t=leaf(p,wd,nt,serr); sh(P,n); e=(t>.15)&(t<.9); c.fill(np.r_[(S+Nn*W[:,None]*.30)[e],(S-Nn*W[:,None]*.30)[e][::-1]],**{k:(255 if k==vein else 0) for k in N}); return S
    def st(p,wd=.16): S=crv(p); c.line(S,wd+.09,ink=255); c.line(S,wd,**{k:(255 if k=='wht' else 0) for k in N})
    m=w/2; fy=18.
    for q in(-1,1):   # stems and saz leaves from the rosette round to the flower
        F=lambda p:[(a,6+q*(b-6)) for a,b in p]
        st(F([(m-1.6,8.9),(2.7,10.6),(3.0,12.8),(4.6,14.4),(6.4,15.2)])); st(F([(m+1.9,8.6),(8.3,10.0),(8.4,11.6),(7.4,12.9)]))
        lf(F([(8.9,8.4),(8.9,10.6),(7.6,12.6),(5.4,13.6)]),.62,9); lf(F([(2.0,9.4),(1.95,11.6),(2.5,13.6),(3.6,15.6)]),.52,8); lf(F([(6.6,13.8),(7.8,14.4),(9.1,14.2)]),.36,4,'tur','wht')
        lf(F([(4.2,9.4),(3.7,10.6),(4.0,11.6)]),.34,4,'tur','wht'); lf(F([(7.1,9.3),(7.3,10.3),(6.8,11.2)]),.32,4,'tur','wht'); lf(F([(8.9,11.9),(9.15,13.2),(8.6,14.6)]),.36,5); lf(F([(1.75,8.2),(1.9,9.0),(1.75,9.9)]),.26,3,'tur','wht'); lf(F([(2.1,15.0),(2.2,16.2),(1.75,17.6)]),.40,5,'tur','wht'); lf(F([(1.62,14.6),(1.60,15.4),(1.72,16.3)]),.2,2)
        G=F([(5.25,12.0)])[0]; an=np.linspace(0,2*pi,90,endpoint=False); r=1.62*(1+.26*np.cos(5*an+q*.6)+.05*np.sin(15*an)); sh(np.c_[G[0]+r*np.cos(an),G[1]+r*np.sin(an)],'grn')
        for a in(-.75,.75,0): lf([(G[0],G[1]-q*.85),(G[0]+.55*np.sin(a),G[1]+q*.05),(G[0]+1.25*np.sin(a),G[1]+q*1.15)],.30,1,'wht','tur' if a==0 else 'wht',0.)
        for a in(-1.9,1.9,2.7,-2.7): lf([(G[0],G[1]),(G[0]+.5*np.sin(a),G[1]+q*.5*np.cos(a)),(G[0]+1.35*np.sin(a),G[1]+q*1.3*np.cos(a))],.09,1,'wht','wht',0.)
        for a,b in F([(2.75,8.75),(8.35,9.15),(3.35,13.9),(7.55,14.75),(9.1,16.2)][:4]): [sh(ci(a+.21*np.cos(i*2*pi/5),b+.21*np.sin(i*2*pi/5),.17,14),'wht',I*.7) for i in range(5)]; c.fill(ci(a,b,.12,12),red=255,wht=0)
    y=6.; [sh(ci(m+2.05*np.cos(i*pi/4),y+2.05*np.sin(i*pi/4),.80,30),'wht') for i in range(8)]; sh(ci(m,y,1.62,40),'wht'); sh(ci(m,y,1.30,40),'tur')
    for i in range(8): a=i*pi/4; c.fill(ci(m+2.12*np.cos(a),y+2.12*np.sin(a),.235,18),red=255,wht=0,ink=0); c.line(np.array([(m+.55*np.cos(a+.39),y+.55*np.sin(a+.39)),(m+1.2*np.cos(a+.39),y+1.2*np.sin(a+.39))]),.07,wht=255,tur=0)
    sh(ci(m,y,.52,24),'wht'); c.fill(ci(m,y,.23,18),red=255,wht=0)
    X=w-1.3-.35   # flower in profile, its base at the outer edge
    for a in np.r_[np.linspace(.56,1.44,9)[::2],np.linspace(.56,1.44,9)[1::2]]: A=a*pi; d=np.array([np.cos(A),np.sin(A)]); lf([np.array([X,fy])+d*1.2,np.array([X,fy])+d*2.7+np.array([-d[1],d[0]])*.1,np.array([X,fy])+d*(4.7-abs(a-1)*1.2)],.62,5,'wht','tur',.25)
    A=np.linspace(.5,1.5,40)*pi; sh(np.r_[np.c_[X+1.85*np.cos(A),fy+1.85*np.sin(A)],np.c_[X+1.05*np.cos(A),fy+1.05*np.sin(A)][::-1]],'wht'); [c.fill(ci(X+1.45*np.cos(a),fy+1.45*np.sin(a),.135,14),red=255,wht=0) for a in np.linspace(.55,1.45,11)*pi]
    sh(ci(X,fy,1.0,30),'tur'); t=np.linspace(0,1,24); D=np.c_[X+.35-1.15*t,fy+.36*np.sin(pi*t**.62)]; c.fill(np.r_[D,np.c_[D[:,0],2*fy-D[:,1]][::-1]],red=255,wht=0,tur=0,ink=0)
    W0=round(w*2048/24); H=2048; g=lambda n,s:cv2.resize(cv2.GaussianBlur(c.lay(n),(0,0),s),(W0,H),interpolation=cv2.INTER_AREA).astype('f4')/255
    L={n:g(n,2.2 if n!='ink' else 1.2) for n in N}; pool=g('ink',22); n1,n2=nzu(W0,H,38,21),nzu(W0,H,7,22); col=lerp((36,84,140),(20,54,104),np.clip(.45+.5*pool+.16*n1+.14*n2,0,1))
    for n,a,b in(('wht',(228,224,212),(206,212,210)),('tur',(98,182,196),(40,138,166)),('grn',(64,122,92),(30,84,62)),('red',(172,58,42),(150,44,34)),('ink',(16,30,46),(16,30,46))): q=np.clip(L[n],0,1); col=col*(1-q[...,None])+lerp(a,b,np.clip(.35+.8*pool+.14*n2,0,1))*q[...,None]
    k=2048/24; ex=round(1.3*k); hgt=np.zeros((H,W0),'f4'); hgt+=2.4*n1*.12
    TN=[(30,62,54),(58,96,84),(24,50,46),(40,76,66),(86,122,108),(27,57,51),(50,88,76),(21,46,43)]
    for sd in(0,1):
        for i in range(4):
            y0,y1=i*512,(i+1)*512; b=np.array(TN[(i*3+sd*5)%8],'f4'); xs=slice(0,ex) if sd==0 else slice(W0-ex,W0); xx=np.linspace(-1,1,ex); r=np.sqrt(np.clip(1-.92*xx*xx,0,1)); col[y0:y1,xs]=b*(1+.10*n2[y0:y1,xs]+.10*n1[y0:y1,xs])[...,None]*(.80+.34*r)[None,:,None]; hgt[y0:y1,xs]=7*r
        if sd: col[:,W0-ex:]=np.roll(col[:,W0-ex:],128,0)
        for i in range(4): y=(i*512+(0 if sd==0 else 128))%H; col[y:y+3,(slice(0,ex) if sd==0 else slice(W0-ex,W0))]=(188,182,166); hgt[y:y+3,(slice(0,ex) if sd==0 else slice(W0-ex,W0))]=0
        x=ex if sd==0 else W0-ex; col[:,x-2:x+2]=(188,182,166); hgt[:,x-2:x+2]=-1
    for i in range(3): y=(round((i*8+2)*k))%H; col[y:y+3,ex:W0-ex]=col[y:y+3,ex:W0-ex]*.45+np.array((176,176,166))*.55; hgt[y:y+3,ex:W0-ex]=-1
    save('tb_band.jpg',cv2.resize(col,(1024,2048),interpolation=cv2.INTER_AREA),91); nrm('tb_band_n.png',cv2.resize(hgt,(512,1024),interpolation=cv2.INTER_AREA),.34)
# ================= floor of the cooling room: cells of 1 ft, white on blue and blue on white in turn
def floor():
    N=1024; k=2; M=N*k; y,x=np.mgrid[0:M,0:M].astype('f4')/M*2; cx,cy=np.floor(x),np.floor(y); u,v=(x-cx)*2-1,(y-cy)*2-1; odd=((cx+cy)%2).astype('f4'); r=np.hypot(u,v); a=np.arctan2(v,u); qf=.74*(1+.17*np.cos(4*a)-.05*np.cos(8*a)+.035*np.cos(16*a)); st=.50/(np.abs(np.cos(2*a))**.62*.62+.40); st=.52*np.minimum(1,(.36/(np.abs(np.sin(2*a))*.78+.22)))   # four points
    e=lambda d:ss(-.012,.012,d); q=e(qf-r); s=e(st-r); ring=q*(1-e(qf-.075-r)); m=q*(1-s); m=np.where(odd>0,1-m,m); fr=1-ss(.014,.026,np.minimum(1-np.abs(u),1-np.abs(v))); crn=e(.30-np.hypot(1-np.abs(u),1-np.abs(v))); m=np.where(crn>0,m*(1-crn)+np.where(odd>0,0.,1.)*crn,m); ln=np.where(odd>0,1-ring,ring); m=np.clip(m,0,1)
    m=cv2.resize(m.astype('f4'),(N,N),interpolation=cv2.INTER_AREA); fr=cv2.resize(fr.astype('f4'),(N,N),interpolation=cv2.INTER_AREA); n1,n2=nz(N,N,26,31),nz(N,N,3,32); col=lerp((50,78,114),(172,184,182),m)*(1+.05*n1+.035*n2)[...,None]; col=col*(1-.75*fr[...,None])+np.array((186,192,188))*.75*fr[...,None]
    j=np.minimum(np.abs((np.arange(N)+128)%256-128)[None],np.abs((np.arange(N)+128)%256-128)[:,None]).astype('f4'); g=1-ss(.6,1.8,j); col=col*(1-.45*g[...,None]); save('tb_floor.jpg',col,90); nrm('tb_floor_n.png',ss(.5,6,j)*2.2+.22*n1+.10*n2,.30)
# ================= surround of the pool: octagons with raised crazy paving, a blue line inside a mosaic edge (Mettlach 562)
def octo():
    N=1024; k=N/14.; y,x=np.mgrid[0:N,0:N].astype('f4')/k; u,v=np.abs((x%7)-3.5),np.abs((y%7)-3.5); oc=np.maximum(np.maximum(u,v),(u+v)/2**.5)   # apothem distance
    ap=3.5; ins=ap-oc; rs=np.random.default_rng(5); lab=np.full((N*3,N*3),255,'u1'); p=(rs.random((150,2))*N).astype(int)
    for a in range(3):
        for b in range(3): lab[p[:,1]+a*N,p[:,0]+b*N]=0
    d,L=cv2.distanceTransformWithLabels(lab,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); L=L[N:2*N,N:2*N]; E=((L!=np.roll(L,1,0))|(L!=np.roll(L,1,1))|(L!=np.roll(np.roll(L,1,0),1,1))); dist=cv2.distanceTransform(np.tile((~E).astype('u1'),(3,3)),cv2.DIST_L2,5)[N:2*N,N:2*N]
    n1,n2=nz(N,N,30,41),nz(N,N,2,42); inoct=ss(0,.05,ins); cell=ss(1.5,6,dist); col=lerp((168,156,136),(209,198,178),cell)*(1+.03*n1+.025*n2)[...,None]; tone=np.random.default_rng(6).normal(0,.035,L.max()+1)[L]; col*=(1+tone)[...,None]
    mos=(ins<.52)&(ins>.04); mg=np.minimum(np.abs((x*3+.5)%1-.5),np.abs((y*3+.5)%1-.5)); mc=lerp((176,166,148),(212,203,186),ss(.04,.12,mg)); col=np.where(mos[...,None],mc,col); bl=ss(.50,.55,ins)*(1-ss(.68,.73,ins)); col=col*(1-bl[...,None])+np.array((92,122,160))*bl[...,None]*(1+.05*n2)[...,None]
    sq=ins<=0.; col=np.where(sq[...,None],np.array((138,152,168))*(1+.04*n1+.04*n2)[...,None],col); g=1-ss(.02,.055,np.abs(ins)); g=np.maximum(g,(1-ss(.02,.055,np.minimum(3.5-u,3.5-v)))); col=col*(1-g[...,None])+np.array((128,120,106))*g[...,None]; save('tb_oct.jpg',col,90); nrm('tb_oct_n.png',(cell*4+np.where(mos,ss(.03,.14,mg)*2,0))*inoct-3*g+.15*n2,.30)
# ================= carving and joinery
def an_(W,H,sx,sy,seed):   # threads along x
    r=np.random.default_rng(seed).standard_normal((H,W)).astype('f4'); f=np.fft.rfft2(r); ky=np.fft.fftfreq(H)[:,None]; kx=np.fft.rfftfreq(W)[None]; a=np.fft.irfft2(f*np.exp(-2*pi**2*((sx*kx)**2+(sy*ky)**2)),s=(H,W)).astype('f4'); return a/(a.std()+1e-9)
def grain(W,H,seed,a=(149,102,65),b=(92,57,33)):   # teak: straight threads along x, quiet long figure, short dark pores
    y=np.arange(H)[:,None]/H; big=an_(W,H,W*.16,H*.10,seed); f=np.sin(2*pi*(y*9+.85*big)); f=np.sign(f)*np.abs(f)**.6; f1,f2,f3=an_(W,H,W*.10,.9,seed+1),an_(W,H,W*.05,2.6,seed+2),an_(W,H,W*.2,9,seed+3); po=ss(1.55,2.4,an_(W,H,13,.75,seed+4)); t=np.clip(.46+.13*f+.085*f1+.10*f2+.10*f3,0,1); c=lerp(a,b,t)*(1-.34*po)[...,None]; return c,f1*.5+f2*.4-po*2.2
def teak(): c,h=grain(2048,1024,50); save('tb_teak.jpg',c,91); nrm('tb_teak_n.png',cv2.resize(h,(1024,512),interpolation=cv2.INTER_AREA),.12)
def rnd(m,w): d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5); t=np.clip(d/w,0,1); return np.sqrt(1-(1-t)**2)
def carve():   # two running stems that cross, with leaves and flowers all over, 6 x 12 in
    c=Cv(6,12,170); y=np.linspace(-1,13,240); X=lambda t,s:3+s*1.55*np.sin(t*pi/3)
    def lfs(q,ang,ln,w,nt=4,bend=.18): d=np.array([np.cos(ang),np.sin(ang)]); n=np.array([-d[1],d[0]]); P=leaf([q,q+d*ln*.5+n*bend*ln,q+d*ln],w,nt,.24)[0]; c.line(P,.075,True,a=0); c.fill(P,a=255); c.line(np.array([q+d*ln*.14,q+d*ln*.5+n*bend*ln,q+d*ln*.86]),.05,a=70)
    for s in(1,-1):
        for k in range(4):   # leaves outside the belly of the stems and up and down inside it
            yc=1.5+3*k; q=np.array([X(yc,s),yc]); o=1. if q[0]>3 else -1.
            for ang,ln,w,b in((.95,1.55,.36,-.2),(-.95,1.55,.36,.2)): lfs(q+[0,.1*np.sign(ang)],ang if o>0 else pi-ang,ln,w,5,b*o)
            for ang,ln,w,b in((2.45,1.25,.28,.2),(-2.45,1.25,.28,-.2)): lfs(q,ang if o>0 else pi-ang,ln,w,4,b*o)
    for s in(1,-1): S=np.c_[X(y,s),y]; c.line(S,.40,a=0); c.line(S,.27,a=255); c.line(S,.05,a=120)
    for k in range(4):
        yc=3*k; [c.fill(ci(3+.40*np.cos(t),yc+.40*np.sin(t),.31,18),a=0) for t in np.arange(8)*pi/4]; [c.fill(leaf([(3,yc),(3+.3*np.cos(t),yc+.3*np.sin(t)),(3+.72*np.cos(t),yc+.72*np.sin(t))],.24,1,0.,.9)[0],a=255) for t in np.arange(8)*pi/4]; c.line(ci(3,yc,.2),.06,True,a=60); c.fill(ci(3,yc,.13),a=255)
        yc+=1.5; [lfs(np.array([3,yc]),t,.95,.27,3,.0) for t in(pi/2,-pi/2,pi/2+1.05,pi/2-1.05,-pi/2+1.05,-pi/2-1.05)]; c.fill(ci(3,yc,.17),a=255)
    for x in(.12,5.88): c.line([(x,-1),(x,13)],.12,a=255); [c.fill(ci(x+(.30 if x<3 else -.30),.25+.5*t,.11,12),a=235) for t in range(24)]
    a=cv2.resize(c.lay('a'),(512,1024),interpolation=cv2.INTER_AREA); h=cv2.GaussianBlur(rnd(a,12)*(.45+.55*a/255.),(0,0),1.0); g,f=[np.rot90(q)[:1024,:512].copy() for q in grain(1024,1024,60,(188,136,84),(142,92,50))]; lo=np.rot90(grain(1024,1024,63,(98,60,33),(70,40,21))[0])[:1024,:512].copy(); t=ss(.12,.6,h)[...,None]; save('tb_carve.jpg',lo*(1-t)+g*t*(.78+.27*h)[...,None],91); nrm('tb_carve_n.png',h*13+f*.4,.42)
def star():   # strapwork of eight pointed stars, 12 in square, 2 x 2 stars
    N=1024; y,x=np.mgrid[0:N,0:N].astype('f4')/N*2; H=np.zeros((N,N),'f4'); top=np.zeros((N,N),'f4')
    for i,th in enumerate((0,pi/4,pi/2,3*pi/4)):
        d=x*np.cos(th)+y*np.sin(th); p=1. if i%2==0 else 2**.5/2; 
        for off in(.292/1.,-.292/1.) if i%2==0 else(.207,-.207): e=np.abs((d-off+p/2)%p-p/2); h=np.sqrt(np.clip(1-(e/.052)**2,0,1)); w=.5+.5*np.sin(2*pi*(x*np.sin(th)-y*np.cos(th))/(1 if i%2==0 else 2**.5/2)*2+off*9); H=np.maximum(H,h*(.72+.28*w)*(h>0)); 
    u,v=np.abs((x%1)-.5),np.abs((y%1)-.5); ro=np.maximum(np.maximum(u,v),(u+v)/2**.5); b=np.sqrt(np.clip(1-(ro/.10)**2,0,1))*.8; H=np.maximum(H,b); u,v=np.abs(((x+.5)%1)-.5),np.abs(((y+.5)%1)-.5); H=np.maximum(H,np.sqrt(np.clip(1-(np.hypot(u,v)/.08)**2,0,1))*.7)
    g,f=grain(N,N,70,(168,112,64),(124,76,40)); lo,_=grain(N,N,73,(92,55,30),(66,38,20)); t=ss(.08,.5,H)[...,None]; save('tb_star.jpg',lo*(1-t)+g*t*(.82+.22*H)[...,None],91); nrm('tb_star_n.png',H*16+f*.4,.42)
def lattice():   # turned beads and spindles of a Cairo screen, 12 in
    N=1024; y,x=np.mgrid[0:N,0:N].astype('f4')/N*8; u,v=x%1-.5,y%1-.5; h=np.zeros((N,N),'f4'); r=np.hypot(u,v); h=np.maximum(h,np.sqrt(np.clip(1-(r/.27)**2,0,1)))
    for a,b in((u,v),(v,u)): w=.085+.05*np.cos(4*pi*b)**2; h=np.maximum(h,.8*np.sqrt(np.clip(1-(a/w)**2,0,1)))
    c=np.hypot(np.abs(u)-.5,np.abs(v)-.5); h=np.maximum(h,.8*np.sqrt(np.clip(1-(c/.15)**2,0,1)))
    for s in(1,-1): d=np.abs(u-s*v)/2**.5; h=np.maximum(h,.6*np.sqrt(np.clip(1-(d/.05)**2,0,1)))
    g,f=grain(N,N,80,(126,78,42),(84,48,24)); al=ss(.05,.35,h); col=g*(.45+.65*h)[...,None]; save('tb_lattice.png',np.dstack([col,al*255])); nrm('tb_lattice_n.png',h*18,.42)
def inlay():   # mother of pearl, bone, ebony and red wood, 12 in: upper 5/8 stars, lower 3/8 zigzag
    N=1024; y,x=np.mgrid[0:N,0:N].astype('f4')/N; col=np.zeros((N,N,3),'f4'); P,B,E,R_=(222,220,206),(206,188,150),(40,26,18),(112,54,30); n1,n2=nz(N,N,18,91),nz(N,N,2.5,92)
    k=8.; u,v=(x*k)%1-.5,(y*k)%1-.5; a,b=np.abs(u),np.abs(v); s1=np.minimum(np.maximum(a,b)*1.0,(a+b)/2**.5); s8=np.maximum(np.minimum(np.maximum(a,b),(a+b)/2**.5),0); tri=(np.floor((u+v)*8)+np.floor((u-v)*8))%2
    c=np.where((tri>0)[...,None],np.array(B),np.array(E)); c=np.where((s8<.335)[...,None],np.array(E),c); c=np.where((s8<.30)[...,None],np.array(P),c); c=np.where((s8<.17)[...,None],np.array(R_),c); c=np.where((s8<.13)[...,None],np.array(P),c); c=np.where((np.maximum(a,b)>.47)[...,None],np.array(B),c)
    zy=(y-.625)/.375; q=(zy*3)%1; z=np.abs(((x*16)%1)-.5)*2; zz=((q+z*.5)%.5)/.5; d=np.where((zz<.36)[...,None],np.array(P),np.where((zz<.68)[...,None],np.array(E),np.array(R_))); d=np.where(((q<.05)|(q>.95))[...,None],np.array(B),d); col=np.where((y>.625)[...,None],d,c).astype('f4'); sh=(np.array(col).sum(2)>560); col*=(1+.05*n1*(1+sh)+.03*n2)[...,None]; col[...,0]+=6*n1*sh; col[...,2]-=6*n1*sh; save('tb_inlay.jpg',cv2.GaussianBlur(col,(0,0),.7),91)
def cloths():
    N=1024; TE,CR,DK=(164,101,76),(224,210,180),(92,40,30); c=Cv(12,12,2*N/12); [c.lay(n) for n in('cr','dk')]
    c.fill([(0,0),(12,0),(12,4.6),(0,4.6)],cr=255)   # side band, 4.6 in high
    for i in range(3):
        x=2+4*i; D=lambda w,h:[(x-w,2.3),(x,2.3-h),(x+w,2.3),(x,2.3+h)]; c.fill(D(1.15,1.55),cr=0,dk=255); c.fill(D(.80,1.08),cr=255,dk=0); c.fill(D(.42,.58),cr=0,dk=255)
        for s in(-1,1):
            X=x+2; Y=2.3+s*1.05; c.fill(leaf([(X,2.3+s*.12),(X-.55,2.3+s*.7),(X-.32,2.3+s*1.6)],.24,1,0.)[0],dk=255,cr=0); c.fill(leaf([(X,2.3+s*.12),(X+.55,2.3+s*.7),(X+.32,2.3+s*1.6)],.24,1,0.)[0],dk=255,cr=0); c.fill(leaf([(X,2.3+s*.3),(X,2.3+s*.9),(X,2.3+s*1.5)],.15,1,0.)[0],dk=255,cr=0)
        c.fill(ci(x+2,2.3,.2),dk=255,cr=0)
    for y in(.22,4.38): c.line([(-1,y),(13,y)],.12,dk=255,cr=0)
    # border of the top, 6 to 9 in: two pale lines with paired knots (photograph)
    for y in(6.62,7.42): c.line([(-1,y),(13,y)],.24,cr=255)
    for x in(3.,9.):
        for q,y,d in((-1,6.62,-1),(1,7.42,1)): c.fill([(x+q*.42+.86*math.cos(a),y+d*max(0,math.sin(a))*.62) for a in np.linspace(0,pi,14)],cr=255)
    for x in(0.,6.,12.): c.fill([(x-.45,6.5),(x+.45,6.5),(x+.45,7.54),(x-.45,7.54)],cr=255); c.fill([(x-.22,6.76),(x+.22,6.76),(x+.22,7.28),(x-.22,7.28)],cr=0)
    pass; g=lambda n:cv2.resize(cv2.GaussianBlur(c.lay(n),(0,0),1.6),(N,N),interpolation=cv2.INTER_AREA).astype('f4')/255; yy,xx=np.mgrid[0:N,0:N]; wv=.5+.5*np.sin(xx*2*pi/6)*np.sin(yy*2*pi/6); n1,n2=nz(N,N,22,101),nz(N,N,1.4,102); col=np.ones((N,N,3),'f4')*np.array(TE); a,b=g('cr'),g('dk'); col=col*(1-a[...,None])+np.array(CR)*a[...,None]; col=col*(1-b[...,None])+np.array(DK)*b[...,None]; save('tb_couch.jpg',col*(.90+.12*wv+.035*n1+.05*n2)[...,None],91); nrm('tb_couch_n.png',wv*1.0+n2*.35,.22)
    # canvas of the chairs, 1.5 x 4 ft, whole picture
    c=Cv(18,48,64); L=c.lay('dk'); L[:]=0
    for q in(0,1):   # two dark lines with paired knots, squares linked at the corners (photograph)
        X=lambda x:x if q==0 else 18-x; [c.line([(X(x),-1),(X(x),49)],.27,dk=255) for x in(1.75,2.55)]
        for i in range(7):
            y=6+6*i
            for d,x,k in((-1,1.75,-.45),(1,2.55,.45)): c.fill([(X(x+d*max(0,math.sin(a))*.78),y+k+.95*math.cos(a)) for a in np.linspace(0,pi,16)],dk=255)
        for y0 in(2.6,45.4):
            for a,b in((2.15,0),(1.35,-.8),(2.95,.8)): R=[(X(a+u*.62),y0+(b+v*.62)*(1 if y0<9 else -1)) for u,v in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))]; c.line(R,.26,dk=255)
    for y0,d in((2.2,1),(45.8,-1)):
        for k in(0,.8): c.line([(3.2,y0+d*k),(14.8,y0+d*k)],.27,dk=255)
        for x in(7.6,10.4): [c.fill([(x+q*.4+.85*math.cos(a),y0+(d*.8 if q>0 else 0)+(d if q>0 else -d)*max(0,math.sin(a))*.75) for a in np.linspace(0,pi,14)],dk=255) for q in(-1,1)]
    dk=cv2.resize(cv2.GaussianBlur(c.lay('dk'),(0,0),1.2),(512,1024),interpolation=cv2.INTER_AREA).astype('f4')/255; yy,xx=np.mgrid[0:1024,0:512]; wv=.5+.5*np.sin(xx*2*pi/5)*np.sin(yy*2*pi/5); n1,n2=nz(512,1024,30,111),nz(512,1024,1.3,112); col=lerp((213,199,168),(78,54,38),dk)*(.92+.10*wv+.03*n1+.04*n2)[...,None]; save('tb_canvas.jpg',col,90)
    # curtain of the dressing rooms: dark cloth, pale braid with square knots down both edges. u whole width, v 1 ft
    yy,xx=np.mgrid[0:512,0:512].astype('f4')/512; n1,n2=nz(512,512,16,121),nz(512,512,1.2,122); col=np.ones((512,512,3),'f4')*np.array((96,42,34)); e=np.minimum(xx,1-xx); br=(ss(.030,.034,e)*(1-ss(.040,.044,e))+ss(.056,.060,e)*(1-ss(.066,.070,e))); vv=(yy*2.5)%1; kn=((e>.018)&(e<.082)&(np.abs(vv-.5)<.13)&~((e>.040)&(e<.060)&(np.abs(vv-.5)<.045))).astype('f4'); m=np.clip(br+kn,0,1); col=col*(1-m[...,None])+np.array((218,204,172))*m[...,None]; wv=.5+.5*np.sin(yy*2*pi*128); save('tb_curt.jpg',col*(.90+.08*wv+.05*n1+.05*n2)[...,None],91)
if __name__=='__main__':
    import sys
    for f in(fieldtiles,border,floor,octo,teak,carve,star,lattice,inlay,cloths):
        if len(sys.argv)<2 or f.__name__ in sys.argv[1:]: f(); print(f.__name__,flush=True)
