"""Textures for the Cafe Parisien (B Deck). cp_* names, all drawn here. The cane patterns follow the photograph of Titanic's own cafe, 1912."""
import math,sys; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
AA=cv2.LINE_AA; rg=np.random.default_rng(1912); f=lambda m:m.astype('f4')/255; ONLY=sys.argv[1:]
def want(n): return not ONLY or n in ONLY
def P8(p): return np.int32([[(x*16,y*16) for x,y in p]])
def line(m,p,w,v=255): cv2.polylines(m,P8(p),False,v,max(1,int(round(w))),AA,4)
def fill(m,p,v=255): cv2.fillPoly(m,P8(p),v,AA,4)
def crom2(p,n=8,closed=False):
    p=[np.array(q,float) for q in p]; p=[p[-1]]+p+[p[0],p[1]] if closed else [p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o if closed else o+[tuple(p[-2])]
def rgba(n,c,a,w=None):   # colour kept to 64 steps and alpha to 32, which halves the file; w: width to save at
    q=np.dstack([(np.clip(c,0,1)**(1/2.2)*255)[:,:,::-1],a]).astype('f4')
    if w: q=cv2.resize(q,(w,w*q.shape[0]//q.shape[1]),interpolation=cv2.INTER_AREA)
    q[...,:3]=np.round(q[...,:3]/4)*4; q[...,3]=np.round(q[...,3]/8.226)*8.226; q[...,:3][q[...,3]<1]=np.round(q[...,:3][q[...,3]<1]/16)*16; cv2.imwrite('tex/'+n,np.clip(q+.5,0,255).astype('u1'),[cv2.IMWRITE_PNG_COMPRESSION,9])
# ---------------- ivy: eight open sprigs, sixteen single leaves and four young shoots on one sheet
if want('ivy'):
    N=2048; C=np.zeros((N,N,3),'f4'); A=np.zeros((N,N),'f4')
    HLF=[(0,1.0),(.10,.74),(.17,.60),(.34,.70),(.56,.76),(.50,.54),(.44,.36),(.60,.20),(.66,-.04),(.46,-.10),(.24,-.17),(.07,-.05)]; HRT=[(0,1.0),(.16,.72),(.34,.48),(.44,.22),(.40,-.02),(.22,-.13),(.06,-.03)]
    VE=[[(0,0),(0,.95)],[(0,.02),(.30,.40),(.53,.72)],[(0,.02),(-.30,.40),(-.53,.72)],[(0,0),(.32,.06),(.62,-.02)],[(0,0),(-.32,.06),(-.62,-.02)]]+[[(0,.30+.17*k),(s*.13,.45+.16*k)] for k in range(3) for s in(1,-1)]
    def shape(heart):   # outline of a five lobed leaf, tip up, stalk at the origin, size about 1; no two quite alike
        H=HRT if heart else HLF; w,l,t=rg.uniform(.84,1.12),rg.uniform(.78,1.10),rg.uniform(.88,1.12); g=lambda x,y:(x*w*(l if .3<y<.8 and x>.3 else 1),(y*t if y>.8 else y)+rg.normal(0,.012)); return crom2([g(x,y) for x,y in H]+[(-p,q) for p,q in(g(x,y) for x,y in H[:0:-1])],6,True)
    def leaf(cx,cy,s,an,tone,young=0.,heart=False,sq=1.,clip=None):
        """one leaf into C,A: s size in px, an direction of the tip (0 = up), sq foreshortening across"""
        r=int(s*1.25)+6; k=3; w=2*r*k; M=np.zeros((w,w),'u1'); V=np.zeros((w,w),'u1'); H=np.zeros((w,w),'u1'); c_,s_=math.cos(an),math.sin(an); T=lambda p:[((r+(x*sq*c_+y*s_)*s)*k,(r-(-x*sq*s_+y*c_)*s)*k) for x,y in p]
        fill(M,T(shape(heart))); [line(V,T(v),max(1.5,s*.026*k*(1 if i==0 else .7 if i<5 else .4))) for i,v in enumerate(VE if not heart else VE[:1]+VE[5:])]; fill(H,T([(0,-.3),(0,1.1),(1,1.1),(1,-.3)]))
        d=lambda m:cv2.resize(m,(2*r,2*r),interpolation=cv2.INTER_AREA).astype('f4')/255; m,v,h=d(M),d(V),d(H); dist=cv2.distanceTransform((M>127).astype('u1'),cv2.DIST_L2,5); dist=cv2.resize(dist,(2*r,2*r),interpolation=cv2.INTER_AREA)/(s*k)
        base=np.array((.040,.100,.030))*(1-young)+np.array((.16,.25,.060))*young; q=base*tone; n_=fbm(2*r,2*r,5,5,3,int(rg.integers(1e6)))
        col=q[None,None]*(.74+.52*h+.34*n_)[...,None]; col=col*(1-.55*v[...,None])+np.array((.24,.31,.14))*.55*v[...,None]*(.6+.5*tone); e=np.clip(1-dist/.05,0,1)[...,None]; col=col*(1-.30*e)
        x0,y0=int(round(cx))-r,int(round(cy))-r; ys=slice(max(0,y0),min(N,y0+2*r)); xs=slice(max(0,x0),min(N,x0+2*r)); ly=slice(ys.start-y0,ys.stop-y0); lx=slice(xs.start-x0,xs.stop-x0); m=m.copy()
        if clip: x_,y_=np.meshgrid(np.arange(xs.start,xs.stop),np.arange(ys.start,ys.stop)); m[ly,lx]*=((x_>=clip[0])&(x_<clip[1])&(y_>=clip[2])&(y_<clip[3]))
        sh_=cv2.GaussianBlur(m,(0,0),s*.10); sh_=np.roll(sh_,(int(s*.07),int(s*.05)),(0,1)); a=m[ly,lx][...,None]; C[ys,xs]*=(1-.55*sh_[ly,lx][...,None]*(1-a)); C[ys,xs]=C[ys,xs]*(1-a)+col[ly,lx]*a; A[ys,xs]=np.maximum(A[ys,xs],a[...,0])   # with a soft shadow on whatever is underneath
    def stem(p,w,clip):
        M=np.zeros((N,N),'u1'); line(M,p,w); M[:clip[2]]=0; M[clip[3]:]=0; M[:,:clip[0]]=0; M[:,clip[1]:]=0; m=f(M)[...,None]; C[:]=C*(1-m)+np.array((.115,.080,.036))*m; A[:]=np.maximum(A,m[...,0])
    tone=lambda:float(rg.choice([.62,.85,1.05,1.3,1.75],p=[.16,.26,.28,.20,.10]))
    for k in range(8):   # sprigs: the twig starts at the middle of the lower edge; six to eight leaves on their stalks, light between them
        x0,y0=(k%4)*512,(k//4)*512; cl=(x0+5,x0+507,y0+5,y0+507); b_=rg.uniform(-90,90); P=[(x0+256+b_*math.sin(t*2.2),y0+507-t*370) for t in np.linspace(0,1,9)]; stem(P,6,cl); L=[]
        for i in range(1,9):
            if i>2 and rg.random()<.12: continue
            sd=1 if (i+k)%2 else -1; bx,by=P[i]; l=rg.uniform(40,130)*(1 if i<8 else .3); an=sd*rg.uniform(.7,1.7); s=rg.uniform(88,138)*(1-.25*(i>6)); ex=min(max(bx+l*math.sin(an),x0+s*.75),x0+512-s*.75); ey=min(max(by-l*math.cos(an)*.6,y0+s*.8),y0+512-s*.8); stem([(bx,by),((bx+ex)/2,(by+ey)/2-10),(ex,ey)],3.2,cl); L.append((ex,ey,s,sd*rg.uniform(.5,2.5)))
        rg.shuffle(L)
        for ex,ey,s,an in L: leaf(ex,ey,s,an,tone(),rg.uniform(.25,.8) if rg.random()<.12 else 0.,rg.random()<.10,rg.uniform(.60,1.),cl)
    for k in range(16):  # single leaves, tip up, the end of the stalk at the lower edge
        x0,y0=(k%8)*256,1024+(k//8)*256; cl=(x0+4,x0+252,y0+4,y0+252); stem([(x0+128,y0+190),(x0+128+rg.uniform(-14,14),y0+222),(x0+128,y0+252)],4,cl); leaf(x0+128,y0+194,154,0,(1.,.7,1.3,.9,1.6,.8,1.1,.6,1.2,.95,1.45,.75,1.,1.35,.85,1.15)[k],(0,0,0,0,.3,0,0,0,0,0,.65,0,0,.15,0,0)[k],k in(6,13),1.,cl)
    for k in range(4):   # young shoots, thinning out to the tip
        x0,y0=k*512,1536; cl=(x0+5,x0+507,y0+5,y0+507); b_=rg.uniform(40,100)*(-1)**k; P=[(x0+256+b_*math.sin(t*3.6),y0+507-t*455) for t in np.linspace(0,1,15)]; stem(P,5,cl); L=[]
        for i in range(1,15):
            sd=1 if i%2 else -1; bx,by=P[i]; q=1-i/19; l=rg.uniform(40,85)*q; an=sd*rg.uniform(.7,1.5); ex,ey=bx+l*math.sin(an),by-l*math.cos(an)*.7; s=rg.uniform(62,84)*q; ex=min(max(ex,x0+s*.75),x0+512-s*.75); ey=max(ey,y0+s); stem([(bx,by),(ex,ey)],3,cl); L.append((ex,ey,s,sd*rg.uniform(.5,1.9),i))
        rg.shuffle(L)
        for ex,ey,s,an,i in L: leaf(ex,ey,s,an,rg.uniform(.9,1.5),min(1,max(0,(i-7)/9+rg.normal(0,.12))),rg.random()<.12,rg.uniform(.65,1.),cl)
    # carry the leaf colour past its edge so no pale fringe shows
    B=C.copy(); W_=(A>.5).astype('f4')
    for s in(2,5,12,30): g=cv2.GaussianBlur(B*W_[...,None],(0,0),s); w=cv2.GaussianBlur(W_,(0,0),s); F=w>.02; q=np.where(F[...,None],g/np.maximum(w,1e-4)[...,None],0); h=(W_<.5)&F; B[h]=q[h]; W_=np.maximum(W_,F.astype('f4'))
    rgba('cp_ivy.png',B,np.clip((A-.15)/.6,0,1)*255)
# ---------------- cane: the back of an armchair, of a side chair, an arm, and bands. Atlas in sixteenths, row 0 at the top
if want('cane'):
    N=2048; Hh=np.zeros((N,N),'f4'); A=np.zeros((N,N),'f4'); yy,xx=np.mgrid[:N,:N].astype('f4')
    def rod(p,r,h=1.,lift=0.):   # a round cane along a line: height adds up, the higher one wins
        p=np.array(p,'f4'); x0,y0=p.min(0)-r-2; x1,y1=p.max(0)+r+3; ys=slice(max(0,int(y0)),min(N,int(y1))); xs=slice(max(0,int(x0)),min(N,int(x1))); X=xx[ys,xs]; Y=yy[ys,xs]; D=np.full(X.shape,1e9,'f4')
        for a,b in zip(p,p[1:]): d=b-a; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/(d@d+1e-9),0,1); D=np.minimum(D,np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1]))
        z=np.sqrt(np.clip(1-(D/r)**2,0,1))*h*.6+lift; m=D<r; Hh[ys,xs]=np.where(m,np.maximum(Hh[ys,xs],z),Hh[ys,xs]); A[ys,xs]=np.maximum(A[ys,xs],np.clip(r-D+.5,0,1))
    def weave(x0,x1,y,n=3,r=5.5,step=22,lift=.15):   # a band of weavers going over and under the stakes
        for k in range(n):
            yk=y+(k-(n-1)/2)*r*1.9; X=np.arange(x0,x1+1,step/2.); Z=[lift+.32*math.cos(math.pi*(x-x0)/step+k*math.pi) for x in X]
            for a,b,za,zb in zip(X,X[1:],Z,Z[1:]): rod([(a,yk),(b,yk)],r,1.,max(0,(za+zb)/2))
    def stakes(x0,x1,y0,y1,step,r,j=0.):
        n=max(1,round((x1-x0)/step)); return [(rod([(x+rg.normal(0,j),y0),(x+rg.normal(0,j),y1)],r),x)[1] for x in np.linspace(x0,x1,n+1)]
    # A: armchair back, 1024 x 1024 at (0,0): three panels, the middle one close set with three small openings near the top, the sides of six canes in pairs with as much air as cane, crossing one another above the first band
    x0,x1,y0,y1=0,1024,0,1024; a,b=318,706; BAND=[]
    stakes(a+22,b-22,0,1024,23.5,11.4); [rod([(x,0),(x,1024)],17,1.25) for x in(a,b)]
    def duo(p,q): d=np.array(q,float)-p; n=np.array((d[1],-d[0]))/np.hypot(*d)*7.; [rod([tuple(np.array(p)+n*k),tuple(np.array(q)+n*k)],6.,1.,.05*(k>0)) for k in(-1,1)]
    for s,e in((0,a),(b,1024)):
        X=np.linspace(s+34,e-34,6)
        for x in X: duo((x,214),(x,1024)); [rod([(x,214),(float(np.clip(x+d*56,s+10,e-10)),30)],7.,1.,.05*(d+1)) for d in(-1,1)]
        for y in(214,426,640,852,1006): weave(s,e,y,2,7.,25); BAND.append((s,e,y))
        weave(s,e,30,2,6.,25)
    weave(a,b,30,2,6.,23.5); [weave(a,b,y,1,4.5,23.5,.08) for y in(426,852,1006)]
    for k in range(3): cx=(a+b)/2+(k-1)*118; q=(np.abs(xx-cx)<30)&(np.abs(yy-150)<54); A[q]=0; Hh[q]=0; [rod([(cx+u,150+v),(cx+u2,150+v2)],6.5,1.,.2) for u,v,u2,v2 in((-32,-55,32,-55),(-32,55,32,55),(-32,0,32,0),(0,-55,0,55))]
    # B: side chair back, 1024 x 1024 at (1024,0): close set canes with a small woven diamond
    o=1024; stakes(o+14,o+1010,0,1024,24.9,12.2); [weave(o,o+1024,y,1,4.2,24.9,.06) for y in(300,560,820)]
    for k in range(-6,7):
        w=int(6-abs(k)); y=230+k*13.5
        if w>0: X=np.arange(-w*2,w*2+1)*12.4; [rod([(o+512+a_,y),(o+512+b_,y)],7.4,1.,.55 if (i+k)%2 else .12) for i,(a_,b_) in enumerate(zip(X,X[1:]))]
    for s in(1,-1): rod([(o+512-s*185,230),(o+512,230-88),(o+512+s*185,230),(o+512,230+88),(o+512-s*185,230)],5.,1.,.5)
    # C: under the arm, 1024 x 512 at (0,1024): slots, a close middle with three openings, slots
    y0,y1=1024,1536; a,b=330,694; stakes(a+22,b-22,y0,y1,23.,11.2); [rod([(x,y0),(x,y1)],16,1.25) for x in(a,b)]
    for s,e in((0,a),(b,1024)): stakes(s+28,e-28,y0,y1,52,10.5); weave(s,e,1250,2,7.,26); BAND.append((s,e,1250))
    [weave(0,1024,y,4,6.5,38,.1) for y in(1480,1512)]; weave(0,1024,1040,2,6.,38)
    for k in range(3): cx=(a+b)/2+(k-1)*70; q=(np.abs(xx-cx)<19)&(np.abs(yy-1130)<50); A[q]=0; Hh[q]=0
    # D: apron and seat edge, close basket weave, 1024 x 512 at (1024,1024), repeats across
    for j in range(22):
        y=1024+12+j*23.4; X=np.arange(1024,2049,32.); [rod([(x,y),(x+32,y)],11.2,1.,.45 if (i+j)%2 else 0.) for i,x in enumerate(X[:-1])]
    [rod([(1024+16+32*i,1024),(1024+16+32*i,1536)],7.,1.,.12) for i in range(32)]
    # E: wrapped cane for the frames, the bottom quarter, 2048 x 512: U runs round the pole, V along it. Slanting turns of split cane
    t=((yy-1536)/512*42+xx/2048*1.)%1; u=np.abs(t-.5)*2; q=yy>=1536; Hh[q]=(.38+.22*np.sqrt(np.clip(1-u**3,0,1)))[q]; A[q]=1
    # colour: pale natural cane, darker in the hollows, every stake its own tone
    ton=np.interp(xx[0],np.arange(0,N+24,24),rg.normal(0,.055,N//24+2)); g=cv2.GaussianBlur(Hh,(0,0),7); cav=np.clip((g-Hh)*2.0+.42*(Hh<.16),0,1); fine=fbm(N,N,30,90,4,7); tint=fbm(N,N,5,5,3,8)
    c=np.array((.70,.575,.375))*(1+ton[None,:,None])*(.86+.22*fine)[...,None]*(.92+.16*tint)[...,None]; c=c*(1-.72*cav)[...,None]; c=c+(np.clip(Hh-.45,0,1)*.10)[...,None]
    for s,e,y in BAND: q=(np.abs(yy-y)<17)&(xx>=s)&(xx<e); c[q]*=.52   # the bands across the open canes read much darker than the canes
    B=np.where((A>.4)[...,None],c,0); W_=(A>.4).astype('f4')
    for s in(2,6): g=cv2.GaussianBlur(B*W_[...,None],(0,0),s); w=cv2.GaussianBlur(W_,(0,0),s); F=w>.02; q=np.where(F[...,None],g/np.maximum(w,1e-4)[...,None],0); h=(W_<.5)&F; B[h]=q[h]*.8; W_=np.maximum(W_,F.astype('f4'))
    B[W_<.5]=np.array((.35,.28,.18)); B*=np.array((1.30,1.42,1.66)); rgba('cp_cane.png',B,np.clip(A,0,1)*255,1536); nrm('cp_cane_n.png',cv2.GaussianBlur(Hh,(0,0),1.1)*6.,1.)
# ---------------- pine deck planks, 8 across 3 ft, 12 ft along
if want('plank'):
    W,Hh=1024,2048; n=8; X=np.arange(W)/W*n; pi_=X.astype(int); fx=X-pi_; Y=np.arange(Hh)/Hh; c=np.zeros((Hh,W,3),'f4'); h=np.ones((Hh,W),'f4'); g1=cv2.GaussianBlur(fbm(Hh,W,3,150,4,3),(1,41),0); g2=fbm(Hh,W,5,20,5,4)
    for p in range(n):
        m=pi_==p; b_=(p*.37+.13*(p%3))%1; j=np.minimum(np.abs(Y-b_),1-np.abs(Y-b_))*12; t=rg.normal(0,.045); warp=(xx_:=np.arange(m.sum())/m.sum()); k=np.clip((j-.010)/.012,0,1)
        c[:,m]=np.array((.80,.695,.535))*(1+t*.8); c[:,m]*=(.35+.65*k)[:,None,None]; h[:,m]*=(.6+.4*k)[:,None]
    # the odd small knot
    for _ in range(9):
        kx,ky=rg.uniform(0,W),rg.uniform(0,Hh); r_=rg.uniform(3,7); y_,x_=np.mgrid[:Hh,:W]; d=np.hypot((x_-kx),(y_-ky)/1.7); w=np.clip(1-d/r_,0,1)[...,None]; c=c*(1-.55*w)+np.array((.20,.10,.045))*.55*w; ring_=np.exp(-((d-r_*1.6)/(r_*.8))**2)[...,None]; c*=1-.12*ring_
    c*=(.82+.34*g1)[...,None]*(.90+.20*g2)[...,None]; e=np.minimum(fx,1-fx)*.375*12; k=np.clip((e-.035)/.05,0,1); c=c*(.30+.70*k)[None,:,None]; h*=(.45+.55*k)[None]; save('cp_plank.jpg',c); nrm('cp_plank_n.png',h*2.4+g1*.7,1.)
# ---------------- ribbed runner, one foot square, ribs fore and aft
if want('run'):
    W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); n=28; rb=.5-.5*np.cos(xx/W*n*2*math.pi); tw=.5-.5*np.cos((yy/W*60+np.floor(xx/W*n)*.5)*2*math.pi); fz=rg.random((W,W)).astype('f4'); fz=cv2.GaussianBlur(fz,(0,0),1.); fz=(fz-fz.mean())/fz.std()
    H=np.clip(rb,0,1)**.7*(.72+.28*tw); c=np.array((.272,.292,.200))*(.45+.75*H)[...,None]*(1+.10*fz)[...,None]*(.86+.28*fbm(W,W,4,4,4,31))[...,None]; save('cp_run.jpg',c); nrm('cp_run_n.png',cv2.GaussianBlur(H+.10*fz,(0,0),1.2)*5.,1.)
# ---------------- cushion cloth: plain close weave, 4 in square
if want('cush'):
    W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); n=96; u,v=xx/W*n,yy/W*n; ck=(np.floor(u)+np.floor(v))%2; wa=np.sin(np.pi*(u%1))**.6; we=np.sin(np.pi*(v%1))**.6; H=np.where(ck>0,wa*(.75+.25*we),we*(.75+.25*wa)); s=fbm(W,W,2,40,3,5)*.5+fbm(W,W,40,2,3,6)*.5
    c=np.array((.045,.085,.045))*(.45+.70*H)[...,None]*(.80+.42*s)[...,None]; save('cp_cush.jpg',c); nrm('cp_cush_n.png',cv2.GaussianBlur(H,(0,0),1.)*3.4,1.)
if len(ONLY)==0: cv2.imwrite('out/tex_cafe.jpg',np.hstack([cv2.resize(cv2.imread('tex/'+q),(700,700),interpolation=cv2.INTER_AREA) for q in('cp_ivy.png','cp_cane.png','cp_plank.jpg','cp_run.jpg','cp_cush.jpg')]))   # a look at them side by side
# ---------------- frieze of interlaced ovals, seven to the repeat (2.05 ft) and .57 ft high
if want('friz'):   # hoops cut from thin board, laid over the photograph H1733: 3.5 in from hoop to hoop, each 7 in wide and 6.8 in high, so that it just touches the next but one
    W,Hh=1536,436; yy,xx=np.mgrid[:Hh,:W].astype('f4'); H=np.zeros((Hh,W),'f4'); k=W/2.05; n_=7
    for i in range(-2,n_+2):
        cx=(i+.5)*W/n_; a_,b_=.265*k,.254*k; q=np.sqrt(((xx-cx)/a_)**2+((yy-Hh/2)/b_)**2); g=np.hypot((xx-cx)/a_**2,(yy-Hh/2)/b_**2)/np.maximum(q,1e-3); d=np.abs(q-1)/np.maximum(g,1e-6); r_=.028*k; H=np.maximum(H,np.clip((r_-d)/(.0045*k),0,1))
    sh=np.roll(cv2.GaussianBlur(H,(0,0),6),(11,5),(0,1)); on=np.clip(H*1.6,0,1)[...,None]; gr=np.array((.52,.55,.46))*(1-.62*np.clip(sh*1.5,0,1))[...,None]; c=gr*(1-on)+np.array((.82,.81,.76))*(.90+.10*H)[...,None]*on; save('cp_friz.jpg',c); nrm('cp_friz_n.png',cv2.GaussianBlur(H,(0,0),1.6)*9.,1.)
# ---------------- pierced metal: the cover of the heating pipe along the foot of the walls (1 ft by 6 in), and the grilles in the radiator cases (6 in square)
if want('grat'):
    N=1024; M=np.zeros((N//2,N),'u1')
    for j in range(7):
        for i in range(-1,8): x=(i+.5*(j%2))*N/7+22; y=(j+.5)*N/14; fill(M,[(x,y-15),(x+92,y-15),(x+92,y+15),(x,y+15)])
    g=cv2.GaussianBlur(f(M),(0,0),2.2); n=cv2.GaussianBlur(rg.random((N//2,N)).astype('f4'),(0,0),3); n=(n-.5)*.5; c=np.array((.40,.345,.25))*(1+n)[...,None]*(1-g)[...,None]+np.array((.012,.011,.010))*g[...,None]; save('cp_grat.jpg',c); nrm('cp_grat_n.png',(1-g)*5.,1.)
if want('gril'):   # dark panel pierced in a close basket pattern (H1733): rows of larger holes with two rows of fine weave between them, .15 ft across and .17 ft down
    N=512; H=np.ones((N,N),'f4')*.55; yy,xx=np.mgrid[:N,:N].astype('f4'); p=N/4.
    def hole(cx,cy,a,b):
        global H
        for ox in(-N,0,N):
            for oy in(-N,0,N): d=((xx-cx-ox)/a)**2+((yy-cy-oy)/b)**2; H=np.where(d<1,np.minimum(H,0.),H)
    for i in range(4):
        for j_ in range(4):
            x,y=(i+.5)*p,(j_+.5)*p; hole(x,y,.27*p,.17*p); [hole(x+u*p,y+v*p,.10*p,.09*p) for u in(-.25,.25) for v in(-.42,.42)]; hole(x+.5*p,y,.10*p,.13*p); [hole(x+u*p,y+v*p,.08*p,.08*p) for u in(0,.5) for v in(.32,-.32)]
    s=.5+.5*np.sin(xx/p*8*np.pi)*np.sin(yy/p*8*np.pi); g=cv2.GaussianBlur(H,(0,0),2.2)/.55; on=np.clip(g*1.35-.2,0,1)[...,None]; save('cp_gril.jpg',np.array((.40,.30,.18))*(.62+.38*s)[...,None]*on+np.array((.010,.009,.008))*(1-on)); nrm('cp_gril_n.png',(g+.18*s)*7.,1.)
# ---------------- what shows through the restaurant's windows until the restaurant is built: a dusky room with rose shaded lamps
if want('inside'):
    r2=np.random.default_rng(1); yy,xx=np.mgrid[:512,:1024].astype('f4'); c=np.zeros((512,1024,3),'f4')+np.array((.10,.055,.028),'f4')*(1.25-.7*yy/512)[...,None]
    for _ in range(16): x,y=r2.random()*1024,(.05+.5*r2.random())*512; c+=np.exp(-(((xx-x)/26)**2+((yy-y)/20)**2))[...,None]*np.array((1,.62,.30),'f4')*.55
    save('cp_inside.jpg',cv2.GaussianBlur(c,(0,0),6))
# ---------------- net curtain with worked sprigs and a scalloped hem: 2 ft wide, 3.6 ft drop. The page cannot draw a net half open, so its ground has the tone of thin net before a dim room
if want('net'):
    W,Hh=1024,1843; S=2; M=np.zeros((Hh*S,W*S),'u1'); k=W*S/2.; L_=lambda p,w:[line(M,[((x+o)*k,y*k) for x,y in p],w) for o in(-2,0,2)]; D_=lambda p:[fill(M,[((x+o)*k,y*k) for x,y in p]) for o in(-2,0,2)]
    def petal(cx,cy,l,w,an): c_,s_=math.cos(an),math.sin(an); t=np.linspace(0,1,12); D_([(cx+a*c_-b*s_,cy+a*s_+b*c_) for a,b in [(q*l,w*math.sin(math.pi*q**.8)) for q in t]+[(q*l,-w*math.sin(math.pi*q**.8)) for q in t[::-1]]])
    def sprig(cx,cy,s,fl=1): L_(crom2([(cx-.16*s*fl,cy+.20*s),(cx-.05*s*fl,cy+.05*s),(cx+.02*s*fl,cy-.10*s),(cx+.12*s*fl,cy-.20*s)],8),9*s); [petal(cx+a*s*fl,cy+b*s,.085*s,.026*s,q if fl>0 else math.pi-q) for a,b,q in((-.10,.11,-2.4),(-.07,.07,.1),(.0,-.03,-2.6),(.0,-.05,-.2),(.06,-.14,-2.8),(.10,-.18,-.4))]; [petal(cx+.13*s*fl,cy-.23*s,.055*s,.02*s,j*math.pi/3) for j in range(6)]
    for r_ in range(5): [sprig(.25+.5*c_+(.25 if r_%2 else 0),.35+r_*.48,.55,1 if (c_+r_)%2 else -1) for c_ in range(4)]
    for c_ in range(4): cx=.25+.5*c_; [petal(cx,3.00,.17,.045,-math.pi/2+a) for a in np.linspace(-1.2,1.2,7)]; L_([(cx+.25*math.cos(t),3.16+.13*math.sin(t)) for t in np.linspace(math.pi,0,20)],14); L_([(cx+.17*math.cos(t),3.17+.10*math.sin(t)) for t in np.linspace(math.pi,0,20)],8); [petal(cx+.25,3.12,.10,.03,-math.pi/2+a) for a in(-.6,0,.6)]
    hem=lambda x:3.34+.085*abs(math.sin(math.pi*x/.25)); L_([(x,hem(x)-.02) for x in np.linspace(0,2,400)],15); L_([(x,hem(x)-.07) for x in np.linspace(0,2,400)],7); m=cv2.resize(M,(W,Hh),interpolation=cv2.INTER_AREA).astype('f4')/255
    yy,xx=np.mgrid[:Hh,:W].astype('f4'); s=6.4; g=np.maximum(np.abs(((xx+yy)/s)%1-.5),np.abs(((xx-yy)/s)%1-.5))*2; net=np.clip((g-.62)/.3,0,1); H=np.array([hem(x/W*2)*W/2 for x in range(W)]); A=(yy<H[None]).astype('f4'); c=np.array((.46,.44,.385))*(.80+.20*net)[...,None]; c=c*(1-m[...,None])+np.array((.80,.78,.72))*m[...,None]*(.90+.10*fbm(Hh,W,200,60,2,9))[...,None]; rgba('cp_net.png',c,A*255)
if want('oak'):   # pale waxed oak for tables, stand and dressers: our own lounge oak, lightened and with less red in it, since the photograph shows it nearly as light as the cane
    o=(cv2.imread('tex/r_oak.jpg')[:,:,::-1].astype('f4')/255)**2.2; m=o.reshape(-1,3).mean(0); l=o.mean(2,keepdims=True)/m.mean(); o=np.array((.66,.545,.375))*(l**.62)*(o/m/np.maximum(l,.05))**.5; cv2.imwrite('tex/cp_oak.jpg',(np.clip(o,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],[1,90])
