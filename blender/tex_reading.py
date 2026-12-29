"""Textures for the reading and writing room. Run from ship/blender with the space-sleep venv.
Carved bands: relief recovered from William H. Rau's 1911 photograph of Olympic's room (public domain, Library of Congress, item 2002721299), straightened crops in research/refs/rd_orn.
Everything woven, painted or printed is drawn here from scratch."""
import cv2,numpy as np,sys,os
R='../research/refs/rd_orn/'; T='tex/'
g=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s>0 else a
norm=lambda a,lo=1,hi=99:np.clip((a-np.percentile(a,lo))/(np.percentile(a,hi)-np.percentile(a,lo)+1e-6),0,1)
def lin(r,gg,b): return np.array([(v/255.)**2.2 for v in(r,gg,b)])       # colours given as they look on a screen
def save(n,c,q=93): c=(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1'); cv2.imwrite(T+n,c[:,:,::-1] if c.ndim==3 else c,[1,q])
def savea(n,c,a): c=(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1'); cv2.imwrite(T+n,np.dstack([c[:,:,::-1],(np.clip(a,0,1)*255).astype('u1')]))
def nmap(h,k):      # h in pixels of relief
    h=np.asarray(h,'f4'); gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*k; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*k; n=np.dstack([-gx,gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype('u1')[:,:,::-1]
def nwrap(h,k,p=8): return nmap(np.pad(h,p,mode='wrap'),k)[p:-p,p:-p]
def fbm(H,W,fy,fx,o=5,seed=0,gain=.5):   # tileable noise
    r=np.random.default_rng(seed); out=np.zeros((H,W),'f4'); a=1.
    for k in range(o):
        ny,nx=max(1,int(fy*2**k)),max(1,int(fx*2**k)); m=r.normal(size=(ny,nx)).astype('f4'); m=np.pad(m,3,mode='wrap'); u=cv2.resize(m,None,fx=W/nx,fy=H/ny,interpolation=cv2.INTER_CUBIC); y0,x0=int(3*H/ny),int(3*W/nx); out+=a*u[y0:y0+H,x0:x0+W]; a*=gain
    return out/out.std()
def sfs(I,ang,flat=60,eps=.004,wl=.25,pre=1.2):
    """linear shape from shading: brightness read as slope towards the light at image angle ang"""
    I=I.astype('f4')/255; I=g(I,pre); I=I-g(I,flat); P=60; J=np.pad(I,P,mode='reflect'); H,W=J.shape; fy=np.fft.fftfreq(H)[:,None]; fx=np.fft.fftfreq(W)[None]; a=np.radians(ang); D=-2j*np.pi*(np.cos(a)*fx-np.sin(a)*fy)
    h=np.real(np.fft.ifft2(np.fft.fft2(J)*np.conj(D)/(np.abs(D)**2+eps)))[P:-P,P:-P].astype('f4'); h=h-g(h,flat); h/=h.std()+1e-6; return h*(1-wl)+wl*I/(I.std()+1e-6)
only=sys.argv[1:]; want=lambda n:not only or n in only
WHITE=lin(238,235,226)
# ------------------------------------------------------------------ carved ornament atlas, 2048 px = 6 ft (341 px per foot)
def loop(h,p,n,W,H):
    """n copies of the period p (px) of a band, sewn with a soft seam, resized to W x H"""
    b=max(4,int(p*.12)); t=h[:,:p].copy(); w=np.linspace(0,1,b)[None]; t[:,:b]=t[:,:b]*w+h[:,p:p+b]*(1-w); s=np.hstack([t]*n); return cv2.resize(s,(W,H),interpolation=cv2.INTER_AREA)
def period(h,lo,hi):
    a=h-h.mean(); best=max(range(lo,hi),key=lambda p:float((a[:,:-p]*a[:,p:]).sum()/np.sqrt((a[:,:-p]**2).sum()*(a[:,p:]**2).sum()))); return best
def poly(img,P,v,ss=1): cv2.fillPoly(img,[np.round(np.asarray(P)*16).astype('i4')],v,cv2.LINE_AA,4)
# ------------------------------------------------------------------ carving with strokes: everything is a rounded, tapering stroke on a height map
def cr(P,k=8):
    p=np.asarray(P,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[p[-1]])
def stroke(H,P,w,v=1.,k=8,smooth=True,pw=1.):
    """a rounded, tapering bar along P, added by maximum. w: width in px, a number or evenly spaced values"""
    P=cr(P,k) if smooth else np.asarray(P,float); seg=np.linalg.norm(np.diff(P,axis=0),axis=1); L=np.r_[0,np.cumsum(seg)]; wm=np.max(w); n=max(2,int(L[-1]/max(1.,wm*.10))+1); q=np.linspace(0,L[-1],n); X=np.interp(q,L,P[:,0]); Y=np.interp(q,L,P[:,1]); W=np.full(n,float(w)) if np.isscalar(w) else np.interp(q/L[-1],np.linspace(0,1,len(w)),w)
    x0=int(max(0,X.min()-wm)); x1=int(min(H.shape[1],X.max()+wm+2)); y0=int(max(0,Y.min()-wm)); y1=int(min(H.shape[0],Y.max()+wm+2))
    if x1-x0<2 or y1-y0<2: return
    D=np.zeros((y1-y0,x1-x0),'f4'); sub=H[y0:y1,x0:x1]
    for f in(1.,.93,.82,.68,.52,.34,.15):
        for i in range(n): cv2.circle(D,(int(round((X[i]-x0)*16)),int(round((Y[i]-y0)*16))),max(8,int(W[i]*f*8)),float(v*(1.02-f*f)**.5*pw),-1,cv2.LINE_AA,4)
    np.maximum(sub,D,out=sub)
def spiral(x,y,r,a0,turn,s,n=40): t=np.linspace(0,1,n); a=a0+s*turn*2*np.pi*t; q=r*(1-.88*t**.8); return np.c_[x+q*np.cos(a),y+q*np.sin(a)]
def lfe(H,x,y,l,a,w,v=1.,bend=0.): t=np.linspace(0,1,9); A=a+bend*t; stroke(H,np.c_[x+l*t*np.cos(A),y+l*t*np.sin(A)],(w*.25,w,w*.85,w*.45,2),v,4)
def acan(H,x,y,l,a,w,v=1.,bend=0.,n=4):   # leaf with side lobes
    t=np.linspace(0,1,9); A=a+bend*t; P=np.c_[x+l*t*np.cos(A),y+l*t*np.sin(A)]; stroke(H,P,(w*.5,w*.6,w*.4,2),v,4)
    for i in range(1,n+1):
        q=P[min(8,int(i*7/n))]; 
        for s in(-1,1): lfe(H,q[0],q[1],l*(.46-.06*i),A[min(8,int(i*7/n))]+s*.75,w*.52,v*.86,-s*.5)
def bloom(H,x,y,r,v=1.,n=5,a0=0.):
    for i in range(n): a=a0+i*2*np.pi/n; cv2.ellipse(H,(int((x+r*.55*np.cos(a))*16),int((y+r*.55*np.sin(a))*16)),(int(r*.52*16),int(r*.38*16)),np.degrees(a),0,360,float(v*.8),-1,cv2.LINE_AA,4); cv2.ellipse(H,(int((x+r*.6*np.cos(a))*16),int((y+r*.6*np.sin(a))*16)),(int(r*.34*16),int(r*.2*16)),np.degrees(a),0,360,float(v*.62),-1,cv2.LINE_AA,4)
    cv2.circle(H,(int(x*16),int(y*16)),int(r*.26*16),float(v),-1,cv2.LINE_AA,4)
def atlas():
    A=np.zeros((2048,2048),'f4'); amp=np.zeros_like(A); rd=lambda n:cv2.imread(R+n+'.png',0); info={}
    def put(n,h,x,y,k): H,W=h.shape; A[y:y+H,x:x+W]=h; amp[y:y+H,x:x+W]=k; info[n]=(x,y,W,H)
    f=rd('frieze'); h=sfs(f[18:352,:1400],-55,50); p=period(h[:,:],600,900); print('frieze period ft',p/400); h=norm(loop(h[:, 8:],p,3,2048,316),.5,99.5); m=np.ones_like(h); e=np.linspace(0,1,18)[:,None]; h[:18]*=e; h[-18:]*=e[::-1]; put('frieze',h,0,0,15)
    c=rd('corn')[2:150,:1000]; h=sfs(c,-70,40,wl=.45); p=period(h,150,290); print('cornice period ft',p/500); n=int(round(6/(p/500))); put('corn',norm(loop(h[:,8:],p,n,2048,102)),0,328,8)
    c=rd('frame')[28:104,:]; h=sfs(c,-60,30,wl=.4); p=period(h,200,420); print('frame period ft',p/500); n=int(round(6/(p/500))); h=norm(loop(h[:,20:],p,n,2048,52),3,97); u=np.linspace(-1,1,52)[:,None]; h=h*.85+.45*np.sqrt(np.clip(1-u*u,0,1)); put('frame',h,0,442,9)
    c=rd('mbA')[24:66,300:]; h=sfs(c,-60,25,wl=.4); p=period(h,60,130); print('shelf band period ft',p/400); n=int(round(6/(p/400))); h=norm(loop(h,p,n,2048,40)); put('leaf',h,0,506,6)
    c=rd('mbC')[8:88,900:]; h=sfs(c,-60,30,wl=.45); p=period(h,250,480); print('shell band period ft',p/400); n=int(round(6/(p/400))); put('shell',norm(loop(h,p,n,2048,68)),0,556,8)
    # beam fascia: groups of six ventilating slots with a small patera between them (seven groups to 6 ft), and a lattice grille; drawn
    f=np.zeros((120,2048),'f4'); G=2048/7.
    for i in range(7):
        x0=G*(i+.5)
        for j in range(6): x=x0+(j-2.5)*13.6; cv2.line(f,(int(x*16),int(43*16)),(int(x*16),int(77*16)),1.,9,cv2.LINE_AA,4)
    slot=f.copy(); f=-1.*f
    for i in range(7):
        x=G*i if i else 0
        for xx in((x,2048) if i==0 else (x,)):
            yy,XX=np.mgrid[0:120,0:2048].astype('f4'); r=np.hypot(XX-xx,yy-60); t=np.arctan2(yy-60,XX-xx); f+=np.clip(1-np.abs(r-17)/3.5,0,1)*.5+np.clip(1-r/14,0,1)**.5*(.35+.25*np.cos(6*t))*(r<14)
    put('fascia',f,0,636,5); info['slot']=slot
    yy,xx=np.mgrid[0:112,0:2048].astype('f4'); s=2048/112.; a=np.abs(((xx+yy*1.0)/s)%1-.5); b=np.abs(((xx-yy*1.0)/s)%1-.5); L=np.minimum(a,b); lat=np.clip((.17-L)/.10,0,1); put('lattice',lat,0,768,5); info['lat']=lat
    # flat leaf strip for the capitals, brackets and wherever a carved bead runs: small water-leaf, drawn
    w=np.zeros((64,2048),'f4'); n=48
    for i in range(n+1):
        x=2048/n*i; P=[]; 
        for q in(1.,.72,.42): t=np.linspace(0,np.pi,24); poly(w,[(x+np.cos(a)*19*q,62-np.sin(a)**.8*56*q) for a in t],float(.45+.55*(1-q)+.2)); 
        cv2.line(w,(int(x*16),int(8*16)),(int(x*16),int(62*16)),.25,2,cv2.LINE_AA,4)
    put('wleaf',g(w,1.2),0,892,6)
    # --- single pieces
    r=rd('rosette'); h=norm(sfs(r,-55,60,wl=.5,pre=2.2)); d=(h+h[::-1]+h[:,::-1]+h[::-1,::-1])/4; d=(d+d.T)/2; yy,xx=np.mgrid[-1:1:392j,-1:1:392j]; m=np.clip((1-np.maximum(abs(xx),abs(yy)))/.14,0,1); d=np.clip((d-np.percentile(d,25))*1.6,0,1)*m; put('rosette',cv2.resize(d.astype('f4'),(190,190),interpolation=cv2.INTER_AREA),0,968,11)
    c=rd('crest')[10:166,90:1680]; h=sfs(c,-60,60,wl=.4); h=norm((h+h[:,::-1])/2*1.); H,W=h.shape; xx=np.abs(np.linspace(-1,1,W)); top=np.interp(xx,[0,.10,.2,.34,.5,.7,.9,1],[.34,.10,.02,.04,.36,.70,.9,.97]); yy=np.linspace(0,1,H)[:,None]; m=np.clip((yy-top[None])*14,0,1); put('crest',cv2.resize((h*.9+.12)*m,(1240,122),interpolation=cv2.INTER_AREA),200,968,9); info['crestm']=cv2.resize(m.astype('f4'),(1240,122),interpolation=cv2.INTER_AREA)
    c=rd('door')[418:556,20:1124]; h=sfs(c,-75,40,wl=.5); h=norm(h+h[:,::-1]); H,W=h.shape; e=np.minimum(np.linspace(0,1,H)*8,(1-np.linspace(0,1,H))*8).clip(0,1)[:,None]; put('head',cv2.resize((h*e).astype('f4'),(1430,190),interpolation=cv2.INTER_CUBIC),0,1170,8)
    for n,k,sz in(('drop',18,(290,640)),('tablet',14,(560,206))):
        c=rd(n); d=cv2.imread(R+n+'_d.png',-1).astype('f4')/65535; d=cv2.resize(d,(c.shape[1],c.shape[0]),interpolation=cv2.INTER_AREA)
        if n=='drop':
            c=c[22:884,64:-44]; d=d[22:884,64:-44]; H,W=d.shape; l=g(np.repeat(np.median(d[:,:26],1)[:,None],W,1).astype('f4'),12); r=g(np.repeat(np.median(d[:,-34:],1)[:,None],W,1).astype('f4'),12); t=np.linspace(0,1,W)[None]; d=d-(l*(1-t)+r*t); d[:250,:60]=0; d=np.where(d<0,0,d); d=d/g(np.maximum(g(d,60),.03),30)*.12   # evens out the depth so that the small flowers count as well as the fruit
            h=np.clip((d-.10)/.62,0,1)
        else: c=c[48:326,150:920]; d=d[48:326,150:920]; h=d-g(d,90); h=np.clip((norm(h,35,99.6)-.16)/.84,0,1)
        dt=norm(sfs(c,-40,18,wl=.5)); h=np.clip(np.sqrt(h)*(.62+.6*dt),0,1.1)*np.clip(h*9,0,1); x=0 if n=='drop' else 310; put(n,cv2.resize(h.astype('f4'),sz,interpolation=cv2.INTER_AREA),x,1370,k)
    c=rd('swag'); d=cv2.imread(R+'swag_d.png',-1).astype('f4')/65535; d=cv2.resize(d,(1616,527),interpolation=cv2.INTER_AREA); yy,xx=np.mgrid[0:527,0:1616].astype('f4'); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(171,171)); op=g(cv2.morphologyEx(g(d,2),cv2.MORPH_OPEN,k),25); h=np.clip((d-op)/.20-.12,0,1)
    el=((xx-812)/(1.72*330))**2+((yy-650)/(1.30*330*1.0))**2; out=np.clip((el-1.0)*30,0,1); X=np.abs(xx-808)/330; hang=np.interp(X,[0,.55,1.0,1.5,2.0,2.2],[326,330,350,372,330,290]); band=np.clip((np.interp(X,[0,.6,1.,1.5,2.,2.25],[36,52,74,96,80,30])-np.abs(yy-hang))/14,0,1); lum=c.astype('f4'); lum=norm(g(lum,1)-g(lum,26),30,99.6); dt=norm(sfs(c,-40,16,wl=.5))
    fr=np.sqrt(h)*(.55+.65*dt)*np.clip(h*8,0,1)*band*out*((X>.98)|(yy<300)); fr[:,:60]=0; fr[:,-60:]=0; rb=np.zeros_like(fr)
    for S in(-1,1):   # leaves and buds along the top of the mirror, then the ribbon, drawn over the photographed line
        for q in np.linspace(.05,1.2,15): lfe(rb,808+S*q*330,np.interp(q,[0,.55,1.0,1.3],[300,306,336,372])-6,52,(0 if S>0 else np.pi)+S*(-.55+.35*(int(q*13)%3)),20,.7); bloom(rb,808+S*(q+.03)*330,np.interp(q,[0,.55,1.0,1.3],[300,306,336,372]),15,.8) if int(q*13)%2 else None
        stroke(rb,[(808,232),(808+S*60,214),(808+S*150,196),(808+S*225,176),(808+S*252,196),(808+S*200,214),(808+S*120,214),(808+S*40,238)],(12,18,24,14,24,16,10),.62); stroke(rb,[(808,238),(808+S*110,246),(808+S*200,226),(808+S*285,240),(808+S*350,205),(808+S*392,168)],(10,16,20,16,22,6),.55)
    stroke(rb,[(806,176),(812,215),(808,262)],(30,24,36),.9); fr=np.maximum(fr,rb*(.8+.25*dt)); put('swag',cv2.resize(fr[150:470,90:1530].astype('f4'),(1180,262),interpolation=cv2.INTER_AREA),868,1370,16)
    # hood: raised oval with its spray of leaves, from the photograph
    c=rd('hood')[60:420,360:1010]; h=norm(g(c.astype('f4'),1.3)-g(c.astype('f4'),40),2,99.6); H,W=h.shape; yy,xx=np.mgrid[-1:1:H*1j,-1:1:W*1j]; ov=np.sqrt(np.clip(1-((xx-.02)/.235)**2-((yy+.02)/.50)**2,0,1)); fan=np.clip((.99-np.hypot(xx,yy))*4,0,1); put('hood',cv2.resize((np.clip(h-.20,0,1)*1.25*fan*(ov<=0)+ov*.9).astype('f4'),(560,310),interpolation=cv2.INTER_AREA),310,1600,9)
    # paint: white enamel, a little deeper in the hollows; slots black behind their wires
    occ=np.clip(g(A*amp,6)-A*amp,0,9); cav=np.exp(-occ*.085); cav*=np.exp(-np.clip(g(A*amp,2)-A*amp,0,9)*.09); col=WHITE[None,None]*cav[...,None]
    y,hh=info['fascia'][1],120; col[y:y+hh]*=(1-.96*info['slot'])[...,None]; y=info['lattice'][1]; L=info['lat']; col[y:y+112]=col[y:y+112]*L[...,None]+lin(38,34,30)*(1-L[...,None])
    save('rd_orn.jpg',col,95); B=g(A,.8)*amp; cv2.imwrite(T+'rd_orn_n.png',nmap(B,1.)); np.save(T+'rd_orn_h.npy',A.astype('f2')); import json; json.dump({k:v for k,v in info.items() if isinstance(v,tuple)},open(T+'rd_orn.json','w')); print({k:v for k,v in info.items() if isinstance(v,tuple)})
if want('orn'): atlas()

# ------------------------------------------------------------------ ceiling plaster, cut out. One 2048 x 1024 sheet: left the cartouche round a lamp (1024 px = 7.6 ft at the big lamps, 5.6 at the small), right the scroll ornament of the ceiling lines, 3.25 x 3.15 ft
def rose():
    S3=2; N=1024*S3; q=N/7.6
    def spray(H,cx,cy,k,ang,parts='all'):
        """the ornament on the ceiling lines, traced from the photograph in its own pixels (330 = 1 ft, centre line 545, foot 880); k: scale, ang: turned clockwise"""
        ca,sa=np.cos(np.radians(ang)),np.sin(np.radians(ang)); M=lambda x,y:(cx+k*((x-545)*ca-(y-880)*sa),cy+k*((x-545)*sa+(y-880)*ca)); W=lambda *w:[x*k for x in w]
        st=lambda P,w,v=.9:stroke(H,[M(*p) for p in P],W(*w),v,6)
        def lf(x,y,l,a,w,v=.9,bend=0.): p=M(x,y); lfe(H,p[0],p[1],l*k,np.radians(a+ang),w*k,v,bend)
        def bl(x,y,r,v=1.,n=5): p=M(x,y); bloom(H,p[0],p[1],r*k,v,n,x*.1+np.radians(ang))
        for S in(-1,1):
            m=lambda P:[(545+S*(x-545),y) for x,y in P]
            if parts=='all':
                st(m([(553,792),(575,828),(620,862),(680,852),(728,808),(757,742),(770,684),(764,628),(742,584),(706,556),(668,552),(646,572),(650,600),(668,604)]),(10,34,44,36,24,20,18,17,16,16,14,14,18,16)); st(m([(566,800),(620,838),(672,832),(716,790),(742,728)]),(4,12,14,10,4),.55)
                st(m([(556,806),(572,772),(590,742),(614,742),(622,764),(606,782),(592,770)]),(12,18,20,18,14,12,10)); [lf(545+S*(x-545),y,l,90-S*(90-a),w,.95,S*b) for x,y,l,a,w,b in((740,742,74,-62,24,-.6),(762,700,66,-80,20,.7),(700,838,70,-40,24,-.7),(650,868,60,-20,22,-.5),(752,800,60,-30,20,-.8))]
                st(m([(768,640),(792,612),(826,592),(856,606),(862,632),(846,642)]),(10,24,38,34,22,8)); [lf(545+S*(x-545),y,46,90-S*(90-a),18,.8,S*.6) for x,y,a in((812,600,60),(836,604,75),(784,630,-80))]
                for i in range(8): x=752+i*25; y=808-24*np.sin(min(1.,i/3.)*1.4)+max(0,i-4)*1.5; p=M(545+S*(x-545),y); stroke(H,[M(545+S*(x-545)-8,y),M(545+S*(x-545)+8,y+2)],W(23-1.7*i,20-1.7*i),.85,2)
                [lf(545+S*(x-545),y,l,90-S*(90-a),w,1.,S*b) for x,y,l,a,w,b in((700,872,130,2,44,-.12),(690,884,120,14,34,-.4),(716,856,120,-10,30,.3),(740,890,90,24,22,-.6))]; lf(545+S*60,712,74,90-S*(90+75),24,.9,S*.5)
            st(m([(556,470),(572,432),(606,408),(648,410),(690,436),(708,424),(702,404)]),(10,22,34,38,24,16,18)); st(m([(700,432),(698,482),(676,528),(646,552),(626,540),(634,518),(650,520)]),(10,18,22,20,18,16,14)); [lf(545+S*(x-545),y,48,90-S*(90-a),16,.85,S*b) for x,y,a,b in((620,412,72,.5),(650,418,64,.5),(676,430,50,.5),(600,420,95,.4))]
            [lf(545+S*(x-545),y,l,90-S*(90-a),w,.85,S*b) for x,y,l,a,w,b in((590,392,50,-52,16,-.6),(560,250,120,-38,20,-.5),(570,300,150,-12,22,-.4),(620,330,74,-28,20,.5),(600,215,76,-52,18,.5),(640,215,110,-14,20,-.3),(560,150,70,-30,16,-.6),(552,120,60,-72,14,.4),(575,345,86,22,18,-.6))]
            [bl(545+S*(x-545),y,r) for x,y,r in((592,276,40),(650,306,28),(626,232,24),(690,234,20),(574,150,22),(622,360,18))]
        if parts=='all': lf(545,690,86,-90,26,1.); 
        st([(545,520),(545,440)],(8,14),.8); lf(545,440,64,-90,24,.95); [bl(x,y,r,1.,n) for x,y,r,n in((540,308,44,6),(522,352,22,5),(545,212,26,5),(536,104,20,5),(545,488,12,5))]; st([(545,480),(545,60)],(9,8,3),.6)
    def fin(H,out): h=cv2.resize(H,out,interpolation=cv2.INTER_AREA); A=np.clip(h*6,0,1); h=g(h,.6); occ=np.clip(g(h*16,5)-h*16,0,9); return lin(240,238,231)[None,None]*np.exp(-occ*.07)[...,None]*(.84+.16*np.clip(h,0,1)[...,None]),A,h*15
    # the scroll ornament and its reeded line
    B=np.zeros((1040*S3,1072*S3),'f4')
    for x0,x1 in((-20,296),(794,1092)):
        for i in range(4): stroke(B,[(x0*S3,(838+17*i)*S3),(x1*S3,(838+17*i)*S3)],15.5*S3,.62,1,False)
    for x in(62,1010): [stroke(B,[((x-26+j*15)*S3,902*S3),((x+22+j*15)*S3,828*S3)],13*S3,.86,1,False) for j in(0,1)]
    spray(B,545*S3,880*S3,S3,0); c2,a2,h2=fin(B,(1024,int(1040*1024/1072)))
    # the cartouche: a lobed frame of two mouldings, scrolls and leaves, the flower crown on each axis and a small sprig on each diagonal
    H=np.zeros((N,N),'f4'); c0=N/2; t=np.linspace(0,2*np.pi,721)
    for rr,w,v in((0,17,.95),(-.13,6,.5),(-.30,12,.8),(-.40,5,.5)): r=1.80+rr+.42*np.abs(np.sin(2*t))**.8; stroke(H,np.c_[c0+r*q*np.cos(t),c0-r*q*np.sin(t)],w*S3*.9,v,1,False)
    for i in range(4):
        an=i*90; r=np.radians(an); spray(H,c0+1.72*q*np.sin(r),c0-1.72*q*np.cos(r),q/330.*1.02*.98,an,'crown') if 0 else None
        d=1.72-.98; spray(H,c0+d*q*np.sin(r),c0-d*q*np.cos(r),q/330.,an,'crown')
        for S in(-1,1):
            f=lambda x,y:(c0+q*(S*x*np.cos(r)+y*np.sin(r)),c0+q*(S*x*np.sin(r)-y*np.cos(r))); F=lambda P:[f(*p) for p in P]; k=q/330.
            stroke(H,F([(.20,1.52),(.34,1.72),(.62,1.86),(.92,1.80),(1.12,1.62),(1.10,1.44),(.96,1.42),(.94,1.54)]),[x*k for x in(10,26,34,34,26,18,16,14)],.95); stroke(H,F([(1.04,1.72),(1.30,1.90),(1.52,1.98),(1.72,1.96),(1.80,1.84),(1.70,1.76)]),[x*k for x in(8,24,34,30,22,14)],.95)
            for x,y,l,a,w,b in((.44,1.80,.44,70,24,.7),(.72,1.90,.44,55,24,.7),(1.0,1.82,.42,40,22,.7),(1.36,1.94,.40,62,22,.6),(1.58,1.98,.34,30,20,.7),(.98,1.56,.34,-100,20,-.6),(.56,1.62,.30,-80,18,-.6)):
                p,p2=f(x,y),f(x+.1*np.cos(np.radians(a)),y+.1*np.sin(np.radians(a))); lfe(H,p[0],p[1],l*q,np.arctan2(p2[1]-p[1],p2[0]-p[0]),w*k*1.2,.85,-S*b)
        r2=r+np.pi/4; p=(c0+2.06*q*np.sin(r2),c0-2.06*q*np.cos(r2)); 
        for a_,l in((-38,.62),(0,.50),(38,.62)):
            aa=r2-np.pi/2+np.radians(a_); e=(p[0]+l*q*np.cos(aa),p[1]+l*q*np.sin(aa)); stroke(H,[p,e],(7*k*1.3,5*k),.6,2); bloom(H,e[0],e[1],.075*q,.9); [lfe(H,p[0]+l*q*u*np.cos(aa),p[1]+l*q*u*np.sin(aa),.24*q,aa+z,14*k*1.2,.75) for u,z in((.35,.8),(.45,-.8),(.7,.7),(.8,-.7))]
    c1,a1,h1=fin(H,(1024,1024)); hh=c2.shape[0]
    CC=np.ones((1024,2048,3))*lin(236,234,226); AA=np.zeros((1024,2048)); HH=np.zeros((1024,2048),'f4'); CC[:,:1024]=c1; AA[:,:1024]=a1; HH[:,:1024]=h1; CC[:hh,1024:]=c2; AA[:hh,1024:]=a2; HH[:hh,1024:]=h2*1.3; savea('rd_rose.png',CC,AA); cv2.imwrite(T+'rd_rose_n.png',nmap(HH,1.)); print('rose sheet',hh)
if want('rose'): rose()

# ------------------------------------------------------------------ woven and printed cloths
class Cloth:
    """paints shapes on a tile that repeats both ways; x,y in tile units 0..1 (x across, y up the cloth)"""
    def __init__(s,W,H,col,ss=2): s.W,s.H,s.ss=W*ss,H*ss,ss; s.c=np.ones((s.H,s.W,3),'f4')*np.asarray(col,'f4'); s.asp=W/H
    def poly(s,P,col,a=1.,soft=0.):
        P=np.asarray(P,float); q=np.c_[P[:,0]*s.W,(1-P[:,1])*s.H]
        for dx in(-s.W,0,s.W):
            for dy in(-s.H,0,s.H):
                r=q+[dx,dy]; x0,y0=np.floor(r.min(0)-3-4*soft).astype(int); x1,y1=np.ceil(r.max(0)+3+4*soft).astype(int); x0,y0=max(0,x0),max(0,y0); x1,y1=min(s.W,x1),min(s.H,y1)
                if x1-x0<1 or y1-y0<1: continue
                m=np.zeros((y1-y0,x1-x0),'f4'); cv2.fillPoly(m,[np.round((r-[x0,y0])*16).astype('i4')],1.,cv2.LINE_AA,4); m=g(m,soft)*a; s.c[y0:y1,x0:x1]=s.c[y0:y1,x0:x1]*(1-m[...,None])+np.asarray(col,'f4')*m[...,None]
    def line(s,P,w,col,a=1.):   # w in tile widths, may taper
        P=cr(P,6); n=len(P); W=np.full(n,w) if np.isscalar(w) else np.interp(np.linspace(0,1,n),np.linspace(0,1,len(w)),w); d=np.gradient(P*[1,1/s.asp],axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; nn=np.c_[-d[:,1],d[:,0]*s.asp]*W[:,None]/2; s.poly(np.r_[P+nn,(P-nn)[::-1]],col,a)
    def pt(s,x,y,r,a): return np.array([x+r*np.cos(a),y+r*np.sin(a)*s.asp])
    def leaf(s,x,y,l,a,w,cd,cl,bend=0.,al=1.):   # one half darker, a pale rib
        t=np.linspace(0,1,12); A=a+bend*t; m=np.c_[x+l*t*np.cos(A),y+l*t*np.sin(A)*s.asp]; h=np.sin(np.pi*t**.75)*w/2; nx,ny=-np.sin(A),np.cos(A)*s.asp; u=m+np.c_[nx,ny]*h[:,None]; v=m-np.c_[nx,ny]*h[:,None]; s.poly(np.r_[m,u[::-1]],cl,al); s.poly(np.r_[m,v[::-1]],cd,al)
    def petal(s,x,y,r,a,sp,col,al=1.,notch=.0): t=np.linspace(-1,1,13); R_=r*(1-.55*np.abs(t)**3-notch*np.exp(-(t/.18)**2)); s.poly(np.r_[[[x,y]],np.c_[x+R_*np.cos(a+sp*t),y+R_*np.sin(a+sp*t)*s.asp]],col,al)
    def flower(s,x,y,r,cs,n=6,a0=0.,notch=.12):   # open flower: petals dark, mid, light, then a stamened eye
        for k in range(n):
            a=a0+k*2*np.pi/n; s.petal(x,y,r,a,np.pi/n*1.12,cs[0],1.,notch); s.petal(x,y,r*.93,a+.05,np.pi/n*.86,cs[1],1.,notch); s.petal(x,y,r*.62,a+.10,np.pi/n*.5,cs[2])
        t=np.linspace(0,2*np.pi,14); s.poly(np.c_[x+r*.24*np.cos(t),y+r*.24*np.sin(t)*s.asp],cs[3]); s.poly(np.c_[x+r*.11*np.cos(t),y+r*.11*np.sin(t)*s.asp],cs[0])
    def rose(s,x,y,r,cs,a0=0.):   # full rose: outer petals, cup, folded heart
        for k in range(7): a=a0+k*2*np.pi/7; s.petal(x,y,r,a,.62,cs[0]); s.petal(x,y,r*.95,a+.07,.50,cs[1])
        for q,n,c0,c1 in((.74,6,cs[0],cs[2]),(.54,5,cs[0],cs[1]),(.36,4,cs[3],cs[2])):
            for k in range(n): a=a0*1.7+q*5+k*2*np.pi/n; s.petal(x,y,r*q,a,3.6/n,c0); s.petal(x,y,r*q*.90,a+.12,2.9/n,c1)
        for k in range(3): a=a0+k*2.1; s.petal(x,y,r*.2,a,.9,cs[3]); s.petal(x+.01*r,y,r*.15,a+.2,.6,cs[0])
    def done(s): return cv2.resize(s.c,(s.W//s.ss,s.H//s.ss),interpolation=cv2.INTER_AREA)
def satin(c,seed,amt=.035,warp=.55):   # the fine ribs and slubs of a woven silk
    H,W=c.shape[:2]; r=np.random.default_rng(seed); weft=np.cumsum(r.normal(size=(H,1)),0)*0+r.normal(size=(H,1)); n=np.repeat(weft,W,1)*.6+fbm(H,W,H/3,14,2,seed)*.55+np.repeat(r.normal(size=(1,W)),H,0)*warp; return c*(1+amt*n[...,None])
STRAW=lin(236,221,178); IVORY=lin(240,230,204); TEAL=lin(34,92,92)
def floral():
    """easy chairs and settees: garlands of roses and anemones, sprigs, and an upright quiver of flowers tied with ribbon (Rau photograph). Tile 1.8 ft wide, 1.5 ft high"""
    G0=lin(222,201,150); P=Cloth(1024,853,G0); rs=np.random.default_rng(3); K=1.425
    so=lambda c,k=.20:[x*(1-k)+G0*k for x in c]
    pink=so([lin(204,132,122),lin(236,184,170),lin(249,220,206),lin(184,96,92)],.08); cream=so([lin(214,190,146),lin(249,241,218),lin(255,251,238),lin(198,152,84)],.03); blue=so([lin(132,150,158),lin(180,196,200),lin(218,226,222),lin(228,204,128)],.12); plum=so([lin(112,62,72),lin(156,98,100),lin(198,146,138),lin(92,44,54)],.12); gn=so((lin(108,116,70),lin(150,156,98)),.18); gd=so((lin(80,94,62),lin(122,132,84)),.12); tn=(lin(200,180,126),lin(212,192,140))
    def leaves(x,y,n,l,w,a0,sp,c,seed): r=np.random.default_rng(seed); [P.leaf(x,y,l*r.uniform(.7,1.1),a0+sp*(k/(n-1)-.5) if n>1 else a0,w*r.uniform(.8,1.1),c[0],c[1],r.uniform(-.5,.5)) for k in range(n)]
    def stem(p,w=.004,c=gd): P.line(p,(w,w,w*.5),c[0])
    for x,y,a in((.20,.50,1.7),(.80,.52,1.4),(.30,.93,-1.4),(.72,.94,-1.8),(.27,.12,1.2),(.74,.10,1.9)): leaves(x,y,7,.095,.020,a,2.2,tn,int(x*99))   # tone on tone sprays in the ground
    X,Y=.5,.165; Z=lambda v:Y+v*K
    for s in(-1,1):
        for k in range(3): stem([(X,Z(.13)),(X+s*(.05+.03*k),Z(.17)),(X+s*(.10+.045*k),Z(.20))],.004); P.leaf(X+s*(.03+.03*k),Z(.14+.01*k),.10,np.pi/2-s*(1.25-.25*k),.024,gd[0],gn[1],-s*.6)
        P.line([(X,Z(.06)),(X+s*.05,Z(.10)),(X+s*.11,Z(.085)),(X+s*.13,Z(.04)),(X+s*.08,Z(.02)),(X+s*.12,Z(-.03))],(.006,.016,.018,.016,.012,.004),lin(208,176,116)); P.line([(X,Z(.063)),(X+s*.05,Z(.103)),(X+s*.11,Z(.088)),(X+s*.13,Z(.043))],(.003,.007,.007,.004),lin(244,228,182))
    P.poly([(X-.020,Z(.135)),(X+.020,Z(.135)),(X+.008,Z(-.075)),(X-.008,Z(-.075))],lin(194,166,112)); P.poly([(X-.012,Z(.135)),(X+.004,Z(.135)),(X+.001,Z(-.07)),(X-.005,Z(-.07))],lin(234,216,168)); [P.poly([(X-.020+.0017*i,Z(.12-.026*i)),(X+.020-.0017*i,Z(.128-.026*i)),(X+.019-.0017*i,Z(.120-.026*i)),(X-.019+.0017*i,Z(.112-.026*i))],lin(170,138,88)) for i in range(7)]
    t=np.linspace(0,2*np.pi,16); P.poly(np.c_[X+.012*np.cos(t),Z(-.085)+.016*np.sin(t)],lin(204,174,116))
    P.poly([(X-.034,Z(.165)),(X+.034,Z(.165)),(X+.024,Z(.130)),(X-.024,Z(.130))],lin(200,168,112)); P.poly([(X-.034,Z(.168)),(X+.034,Z(.168)),(X+.034,Z(.156)),(X-.034,Z(.156))],lin(242,226,180))
    for k in range(-3,4): P.line([(X+.007*k,Z(.165)),(X+.012*k,Z(.205)),(X+.019*k,Z(.255+.01*(k%2)))],(.007,.013,.005),lin(220,198,150) if k%2 else lin(248,238,204))
    for x,y,r,c,f in((X-.052,.145,.040,cream,0),(X+.050,.150,.042,cream,0),(X,.118,.052,pink,1),(X-.085,.10,.030,blue,0),(X+.088,.105,.030,blue,0)): leaves(x,Z(y),5,r*1.5,.018,(np.pi/2 if x==X else (0 if x>X else np.pi)),2.6,gn,int(r*999+x*77)); (P.rose if f else P.flower)(x,Z(y),r,c,a0=x*9)
    for s in(-1,1):   # dark blossoms thrown out on stalks
        for x,y,r in((X+s*.185,.16,.037),(X+s*.205,-.02,.037)): stem([(X+s*.085,Z(.08)),(X+s*.14,Z((.08+y)/2)),(x-s*r,Z(y))],.0045); leaves(x,Z(y),5,.055,.016,np.pi/2-s*.3,4.,gd,int((y+1)*77)); P.flower(x,Z(y),r,plum,8,x*7,.2); P.leaf(x+s*.02,Z(y+.04),.04,np.pi/2-s*.8,.014,*gd); P.flower(x+s*.045,Z(y+.066),.013,pink,5)
    for s in(-1,1):   # garland across the top in two swags
        pts=cr([(X,.775),(X+s*.10,.710),(X+s*.22,.690),(X+s*.34,.715),(X+s*.47,.80)],5)
        for (dx,dy,r) in((.12,-.085,.018),(.27,-.085,.020),(.40,-.065,.017)): stem([(X+s*dx,.70),(X+s*(dx+.01),.67+dy*.4),(X+s*(dx+.012),.70+dy)],.0035); P.flower(X+s*(dx+.012),.70+dy,r,pink if r>.018 else cream,5,dx*20)
        for i,p in enumerate(pts[::2]): leaves(p[0],p[1],5,.060,.020,-np.pi/2+rs.uniform(-.8,.8),3.6,gn if i%2 else gd,i+9)
        for (q,r,c,f) in((.06,.034,cream,0),(.18,.046,cream,0),(.33,.052,pink,1),(.48,.050,cream,0),(.62,.046,blue,0),(.76,.052,cream,0),(.90,.036,pink,0)): p=pts[int(q*(len(pts)-1))]; (P.rose if f else P.flower)(p[0]+rs.uniform(-.01,.01),p[1]+rs.uniform(-.014,.014),r,c,a0=q*8+s)
    for i in range(7): y=.07+i*.078; x=.0+.024*np.sin(i*1.7); leaves(x,y,4,.050,.014,np.pi/2+(.8 if i%2 else -.8),3.2,gn,i+40); (P.rose if i==3 else P.flower)(x,y,(.024,.030,.036,.052,.036,.028,.020)[i],(pink,cream,blue,pink,cream,pink,cream)[i],a0=i)   # climbing sprigs between the quivers
    def bunch(x,y,q,seed,main=pink):   # a loose bunch: rose, open flowers round it, buds on stalks, leaves behind
        r=np.random.default_rng(seed); a0=r.uniform(0,6.3)
        for k in range(6): a=a0+k*1.05+r.uniform(-.2,.2); P.leaf(x+.018*q*np.cos(a),y+.02*q*np.sin(a),.085*q*r.uniform(.8,1.15),a,.026*q,*(gd if k%2 else gn),r.uniform(-.6,.6))
        for k in range(4): a=a0+.5+k*1.57+r.uniform(-.3,.3); l=.085*q*r.uniform(.9,1.2); u,v=x+l*np.cos(a),y+l*1.2*np.sin(a); stem([(x,y),((x+u)/2+.008,(y+v)/2),(u,v)],.0035); P.flower(u,v,.016*q*r.uniform(.8,1.2),(cream,blue,pink,cream)[k],5,a); leaves(u,v,3,.034*q,.012*q,a,2.2,gn,seed+k)
        for k in range(4): a=a0+k*1.57+r.uniform(-.25,.25); u,v=x+.052*q*np.cos(a),y+.062*q*np.sin(a); P.flower(u,v,.034*q*r.uniform(.85,1.15),(cream,blue,cream,pink)[k] if main is pink else (pink,cream,blue,cream)[k],6,a)
        P.rose(x,y,.047*q,main,a0)
    for i,(x,y,q,m) in enumerate(((.205,.505,1.0,pink),(.795,.515,1.0,cream),(.18,.925,.92,cream),(.80,.935,.95,pink),(.5,.565,.62,cream),(.225,.055,.62,pink),(.775,.045,.62,cream),(.345,.60,.42,cream),(.655,.60,.42,pink),(.12,.33,.45,cream),(.88,.34,.45,pink))): bunch(x,y,q,60+i,m)
    c=P.done(); save('rd_floral.jpg',satin(c,5,.028))
if want('floral'): floral()
def laurel():
    """the oval-backed chairs: laurel sprays crossing in a trellis, tied with ribbon bows (Rau and Welch photographs). Nodes .68 ft apart and half a step lower in between; sheet 1.36 x 1.07 ft"""
    P=Cloth(1024,806,lin(234,223,194),2); lf=(lin(158,152,106),lin(186,178,130)); rb=(lin(253,247,228),lin(204,184,140)); U=.25; V=.5; rs=np.random.default_rng(41)
    def node(x,y):
        for s in(-1,1):
            for up in(1,-1):   # sprays of paired leaves, two growing up from the knot and two hanging from it
                f=.86 if up>0 else .70; e=(x+s*U*f,y+up*V*f); P.line([(x+s*.010,y+up*.03),((x+e[0])/2+s*.010,(y+e[1])/2),e],(.0040,.0034,.002),lf[0]); a=np.arctan2(up*V/P.asp,s*U); n=6 if up>0 else 5
                for i in range(n):
                    q=.20+i*(.76/n); px,py=x+(e[0]-x)*q,y+(e[1]-y)*q
                    for z in(-1,1): P.leaf(px+z*.004,py,(.092-.005*i)*rs.uniform(.9,1.08),a+z*(.72-.05*i)+rs.uniform(-.08,.08),.031*rs.uniform(.9,1.1),lf[0],lf[1],-z*.35)
                P.leaf(e[0],e[1],.070,a,.026,*lf)
        for s in(-1,1):
            P.line([(x,y),(x+s*.040,y+.052),(x+s*.092,y+.056),(x+s*.100,y+.004),(x+s*.052,y-.016),(x,y)],(.010,.026,.030,.026,.018,.008),rb[1]); P.line([(x,y+.004),(x+s*.040,y+.057),(x+s*.088,y+.060),(x+s*.096,y+.014)],(.006,.016,.017,.010),rb[0])
            P.line([(x,y),(x+s*.026,y-.062),(x+s*.046,y-.118),(x+s*.030,y-.170),(x+s*.052,y-.222)],(.010,.020,.019,.020,.008),rb[1]); P.line([(x,y),(x+s*.025,y-.062),(x+s*.044,y-.118),(x+s*.029,y-.166)],(.005,.012,.012,.006),rb[0])
        t=np.linspace(0,2*np.pi,14); P.poly(np.c_[x+.017*np.cos(t),y+.020*np.sin(t)],rb[0]); P.poly(np.c_[x+.010*np.cos(t),y-.004+.011*np.sin(t)],rb[1]); [P.leaf(x+d,y-.05,.10,-np.pi/2+d*7,.022,*lf) for d in(-.012,.012)]
    for x,y in((.0,.0),(.5,.0),(.25,.5),(.75,.5)): node(x,y)
    c=P.done(); save('rd_laurel.jpg',satin(c,8,.030))
if want('laurel'): laurel()

# ------------------------------------------------------------------ pile fabrics
def velvet():
    """cotton velvet, near-plain: fine pile rows and soft crushed lights. Tile 1 ft"""
    n=512; row=np.sin(np.arange(n)/n*2*np.pi*64)[:,None]*.5; f=fbm(n,n,3,4,4,3)*.5+fbm(n,n,70,50,2,5)*.35+row*.18; save('rd_velvet.jpg',lin(95,129,122)*(1+.13*f[...,None]).clip(.5,1.8)); h=fbm(n,n,130,90,1,7)*.6+row*.8; cv2.imwrite(T+'rd_velvet_n.png',nwrap(h,.8))
if want('velvet'): velvet()
def carpet():
    """plain rose pile carpet, brushed this way and that: soft light and dark patches where the pile lies differently (Rau photograph). Tile 9 ft"""
    n=1024; a=fbm(n,n,5,7,5,11,.62); b=fbm(n,n,9,3,4,12,.6); t=fbm(n,n,340,340,1,13); m=np.tanh(a*.8+b*.45)*.17+t*.055; c=lin(171,97,101)[None,None]*(1+m)[...,None]; c=c*(1+.05*np.tanh(a)[...,None]*np.array([-.2,.4,.6])); save('rd_carpet.jpg',c)
    y,x=np.mgrid[0:512,0:512]; h=fbm(512,512,110,110,2,14)*.8; cv2.imwrite(T+'rd_carpet_n.png',nwrap(h,1.3))   # tile 1.2 ft
if want('carpet'): carpet()
def rug():
    """hearth rug, Persian style: close all-over field of small sprigs on indigo, broad border between striped guards (layout from the photographs, colours a guess). 7.2 x 5.0 ft without the fringe"""
    W,H=2048,1422; k=W/7.2; P=Cloth(W,H,lin(38,44,66),1); red,iv,gold,gr,blu,rose_=lin(122,54,46),lin(206,190,156),lin(168,130,80),lin(92,100,78),lin(78,94,112),lin(168,112,94); asp=W/H
    def rec(x0,y0,x1,y1,c): P.c[int(y0*k):int(y1*k),int(x0*k):int(x1*k)]=c
    rec(0,0,7.2,5.0,lin(86,40,36)); B=.92; rec(.10,.10,7.1,4.94-.02,red)
    F=lambda x,y:(x/7.2,1-y/5.)
    rs=np.random.default_rng(6)
    # field
    rec(B,B,7.2-B,5.-B,lin(36,42,62)); nx,ny=26,15; dx,dy=(7.2-2*B)/nx,(5.-2*B)/ny
    for j in range(ny):
        for i in range(nx):
            x,y=B+(i+.5)*dx,B+(j+.5)*dy; f=(i+j)%2; u,v=F(x,y); c=[red,rose_,gold,blu][(i*3+j*5)%4]
            for a in(np.pi/4,3*np.pi/4,5*np.pi/4,7*np.pi/4): P.leaf(u,v,.0175,a+(.5 if f else -.5),.0052,gr*.8,gr*1.25,.9 if f else -.9)
            if f: P.flower(u,v,.0088,[c*.7,c,iv,gold],6,i*.5)
            else: P.flower(u,v,.0066,[iv*.75,iv,c,red],5,j*.7)
            e=F(x+dx/2,y+dy/2); P.flower(e[0],e[1],.0034,[iv*.8,iv,iv,red],4,.6) if i<nx-1 and j<ny-1 else None; e=F(x+dx/2,y); P.leaf(e[0]-.004,e[1],.009,0,.0036,iv*.8,iv) if i<nx-1 else None
    # border: guards and a wandering vine with big palmettes
    def band(d0,d1,c): rec(d0,d0,7.2-d0,d1,c); rec(d0,5-d1,7.2-d0,5-d0,c); rec(d0,d0,d1,5-d0,c); rec(7.2-d1,d0,7.2-d0,5-d0,c)
    band(.10,.13,iv*.8); band(.13,.24,lin(40,46,66)); band(.24,.27,gold); band(.75,.78,gold); band(.78,.89,lin(40,46,66)); band(.89,.92,iv*.8)
    sides=[((.27,.51),(6.93,.51),(0,1)),((.27,4.49),(6.93,4.49),(0,-1)),((.51,.27),(.51,4.73),(1,0)),((6.69,.27),(6.69,4.73),(-1,0))]
    for p,q,nv in sides:
        L=np.hypot(q[0]-p[0],q[1]-p[1]); m=int(round(L/.42)); T_=np.linspace(0,1,m*6+1); pts=[F(p[0]+(q[0]-p[0])*t+nv[0]*.11*np.sin(t*m*np.pi),p[1]+(q[1]-p[1])*t+nv[1]*.11*np.sin(t*m*np.pi)) for t in T_]; P.line(pts,.0022,gr*1.2)
        for i in range(m):
            t=(i+.5)/m; s=(-1)**i; x,y=p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t; u,v=F(x-nv[0]*.06*s,y-nv[1]*.06*s); c=[lin(40,46,66),gold,blu][i%3]
            for a in np.linspace(0,2*np.pi,7)[:-1]: P.leaf(u,v,.021,a,.0062,gr*.8,gr*1.3,.5)
            P.flower(u,v,.0150,[c*.75,c,iv,red],7,i); 
            for z in(-1,1): e=F(x+(q[0]-p[0])/L*.21*z+nv[0]*.10*s,y+(q[1]-p[1])/L*.21*z+nv[1]*.10*s); P.flower(e[0],e[1],.0062,[iv*.75,iv,rose_,red],5,i+z)
        for d in(.185,.835):
            off=(d-.51); n_=int(L/.105)
            for i in range(n_): t=(i+.5)/n_; e=F(p[0]+(q[0]-p[0])*t+nv[0]*off,p[1]+(q[1]-p[1])*t+nv[1]*off); P.flower(e[0],e[1],.0040,[[red,gold,iv][i%3]*.8,[red,gold,iv][i%3],iv,red],4,.78) if .1<t*L+.2<L+.1 else None
    c=P.done(); y,x=np.mgrid[0:H,0:W]; kn=.5+.5*np.cos(x*2*np.pi/3.4)*np.cos(y*2*np.pi/3.4); c=c*(1+.10*fbm(H,W,9,3,3,8)*np.exp(-0)*.6)[...,None]; ab=(1+.055*fbm(H,W,60,2,3,9))[...,None]; c=c*ab*(.86+.20*kn)[...,None]; c=cv2.GaussianBlur(c.astype('f4'),(0,0),.7); save('rd_rug.jpg',c)
if want('rug'): rug()
def cloth():
    """table cloths: daisies and pointed ogees woven light on a darker ground, scalloped at the edge (Rau photograph). Left half: repeat, .5 x .55 ft per figure; right: the border with its dark ribbon band, cut out"""
    n=1024; gd,li,dk=lin(236,228,208),lin(192,174,148),lin(206,190,164); P=Cloth(n,n,gd,2); m=6
    for j in range(m*2):
        for i in range(m):
            x,y=(i+.5*(j%2))/m,(j+.5)/(2*m)*1.; r=1/m
            for s in(-1,1): P.line([(x,y-r*.46),(x+s*r*.24,y-r*.30),(x+s*r*.44,y),(x+s*r*.24,y+r*.30),(x,y+r*.46)],.0100,li); P.line([(x,y-r*.33),(x+s*r*.20,y-r*.18),(x+s*r*.27,y),(x+s*r*.20,y+r*.18),(x,y+r*.33)],.0034,li*.94)
            if j%2: [P.leaf(x+.008*np.cos(a),y+.008*np.sin(a),.030,a,.0125,li,li) for a in np.arange(8)*np.pi/4]; t=np.linspace(0,6.3,12); P.poly(np.c_[x+.006*np.cos(t),y+.006*np.sin(t)],li)
            else: [P.leaf(x,y-r*.16+k*.012,.030-.004*k,np.pi/2+z*(1.0-.22*k),.010,li,li,-z*.7) for k in range(3) for z in(-1,1)]; P.leaf(x,y-.01,.055,np.pi/2,.012,li,li)
    c=P.done(); c=satin(c,12,.03,.8); y,x=np.mgrid[0:n,0:n]; c=c*(1-.11*((np.sin(x*2*np.pi/6)>.2)&(np.sin(y*2*np.pi/6)>.2)))[...,None]
    # border strip, 1.42 ft along and .84 ft high: foot of the cloth, narrow dark ribbon with a pointed edge on both sides (Welch), lace border with a small scalloped edge
    lc,ho=lin(238,231,212),lin(178,158,132); Q=Cloth(1024,1024,lin(112,40,52),2); T_=np.linspace(0,np.pi,12)
    Q.poly([(-.01,.475),(1.01,.475),(1.01,1.01),(-.01,1.01)],lc); Q.poly([(-.01,-.01),(1.01,-.01),(1.01,.285),(-.01,.285)],lc)
    for i in range(20):
        x=(i+.5)/20; Q.poly(np.r_[[[x-.0255,.48]],np.c_[x-.0255*np.cos(T_),.476-.034*np.sin(T_)],[[x+.0255,.48]]],lc); Q.poly(np.r_[[[x-.0255,.28]],np.c_[x-.0255*np.cos(T_),.284+.034*np.sin(T_)],[[x+.0255,.28]]],lc); [Q.poly(np.c_[x+.006*np.cos(T_*2),y+.007*np.sin(T_*2)],ho) for y in(.462,.298)]
    for j in range(4):   # the cloth's own figures run down to the ribbon, at the same size as on the cloth (rows .142 ft apart)
        for i in range(6):
            x,y=(i+.5*(j%2))/5,1.005-.169*j; r=.2; q=1.69
            if y<.55: continue
            for s in(-1,1): Q.line([(x,y-r*.46*q),(x+s*r*.24,y-r*.30*q),(x+s*r*.44,y),(x+s*r*.24,y+r*.30*q),(x,y+r*.46*q)],.0118,li); Q.line([(x,y-r*.33*q),(x+s*r*.20,y-r*.18*q),(x+s*r*.27,y),(x+s*r*.20,y+r*.18*q),(x,y+r*.33*q)],.0050,dk)
            [Q.leaf(x+.0094*np.cos(a),y+.0159*np.sin(a),.035,a,.0145,li,li) for a in np.arange(8)*np.pi/4]
    Q.poly([(-.01,.470),(1.01,.470),(1.01,.505),(-.01,.505)],lc)
    Q.poly([(-.01,.001),(1.01,.001),(1.01,.262),(-.01,.262)],lc)
    for i in range(10):   # lace border: small rings between ladders
        x=(i+.5)/10
        for r1,r2,c_ in((.034,.062,li),(.026,.050,lc),(.012,.024,ho)): Q.poly(np.c_[x+r1*np.cos(T_*2),.165+r2*np.sin(T_*2)],c_)
        for k in range(4): y=.105+k*.040; Q.poly([(x+.043,y-.010),(x+.057,y-.010),(x+.057,y+.012),(x+.043,y+.012)],ho)
    for y in(.268,.072): Q.poly([(-.01,y-.004),(1.01,y-.004),(1.01,y+.004),(-.01,y+.004)],li)
    for i in range(40): x=(i+.5)/40; Q.poly(np.c_[x+.0042*np.cos(T_*2),.250+.006*np.sin(T_*2)],ho); Q.poly(np.c_[x+.0042*np.cos(T_*2),.088+.006*np.sin(T_*2)],ho)
    b=Q.done(); yy,xx=np.mgrid[0:1024,0:1024]/1024.; v=1-yy; net=1-.10*((np.sin(xx*2*np.pi*170)>.2)&(np.sin(yy*2*np.pi*102)>.2)); rib=(v>.32)&(v<.44); b=satin(b,15,.03,.8)*np.where(rib,1,net)[...,None]; al=np.ones((1024,1024),'f4'); A=np.zeros((2048,2048),'f4')
    for i in range(20): x=(i+.5)/20; p=np.r_[[[x-.0255,.07]],np.c_[x-.0255*np.cos(T_),.052-.036*np.sin(T_)],[[x+.0255,.07]]]; cv2.fillPoly(A,[np.round(np.c_[p[:,0]*2048,(1-p[:,1])*2048]*16).astype('i4')],1.,cv2.LINE_AA,4)
    A=cv2.resize(A,(1024,1024),interpolation=cv2.INTER_AREA); al=np.where(v<.06,A,1.); savea('rd_lace.png',b,al); save('rd_cloth.jpg',c)
if want('cloth'): cloth()

# ------------------------------------------------------------------ wood, stone, tile, small things
def mahog():
    """French polished mahogany, grain along U. 2048 x 512 px would be plenty; 1024 x 512 = 2.4 x 1.2 ft"""
    H,W=512,1024; yy=np.arange(H)[:,None]/H; f=fbm(H,W,170,3,3,21); m=fbm(H,W,26,2,4,22); b=fbm(H,W,4,1.2 if 0 else 2,4,23); rib=np.sin(2*np.pi*(yy*9+b*.35+m*.06)); po=np.clip(fbm(H,W,250,26,1,24)-1.0,0,2); fig=np.clip(fbm(H,W,3,16,3,25),-2,2); v=np.clip(.50+.055*rib+.05*f+.055*m+.10*b+.09*fig-.16*po,0,1)[...,None]; save('rd_mahog.jpg',lin(50,19,13)*(1-v)+lin(122,54,32)*v)
if want('mahog'): mahog()
def hearth():
    """chimneypiece slips of dark red marble, and the glazed bricks of the fire cheeks"""
    n=512; w=fbm(n,n,3,3,5,31); u=fbm(n,n,4,4,5,32); y,x=np.mgrid[0:n,0:n]/n; a=np.abs(np.sin(2*np.pi*(x*1+y*2+w*.28))); vein=np.exp(-a*18); br=fbm(n,n,9,9,4,33); c=lin(84,40,36)*(1+.35*np.tanh(u)[...,None]); k=np.clip(br-.7,0,1)[...,None]; c=c*(1-k)+lin(150,104,92)*k; k=np.clip(-br-.8,0,1)[...,None]; c=c*(1-k)+lin(38,20,20)*k; c=c*(1-.7*vein[...,None])+lin(198,178,164)*vein[...,None]*.7; save('rd_marble.jpg',c)
    H=np.zeros((n,n),'f4'); c=np.ones((n,n,3),'f4')*lin(196,176,150); r=np.random.default_rng(34)   # tile 1.5 ft x 1.5 ft: bricks .75 x .25
    for j in range(6):
        for i in range(-1,3):
            x0=(i*.5+(.25 if j%2 else 0))*n; y0=j*n/6; q=5; p=[(x0+q,y0+q),(x0+n*.5-q,y0+q),(x0+n*.5-q,y0+n/6-q),(x0+q,y0+n/6-q)]; m=np.zeros((n,n),'f4'); cv2.fillPoly(m,[np.round(np.array(p)*16).astype('i4')],1.,cv2.LINE_AA,4); tint=lin(140+r.uniform(-14,14),70+r.uniform(-8,8),50+r.uniform(-6,6)); c=c*(1-m[...,None])+tint*m[...,None]; H=np.maximum(H,m)
    c=c*(1+.10*fbm(n,n,30,30,3,35)[...,None]); save('rd_brick.jpg',c); cv2.imwrite(T+'rd_brick_n.png',nwrap(g(H,2.2)*6+fbm(n,n,14,14,2,36)*.25,1.))
if want('hearth'): hearth()
def bowl():
    """lamp bowl of threaded crystal beads, seen lit from inside: rows round the bowl. U one eighth of the way round, V from the rim (top) to the foot"""
    H,W=512,512; y,x=np.mgrid[0:H,0:W].astype('f4'); rows=17; cols=14; ry=y/H*rows; j=np.floor(ry); fx=(x/W*cols+(j%2)*.5)%1-.5; fy=ry-j-.5; r=np.hypot(fx*1.0,fy*1.12); b=np.sqrt(np.clip(1-(r/.52)**2,0,1)); hi=np.exp(-((fx+.14)**2+(fy+.16)**2)/.012); v=np.where(r<.5,.40+.38*b+.42*hi+.16*np.exp(-((fx-.16)**2+(fy-.18)**2)/.006),.13+.10*np.clip((.62-r)/.12,0,1)); glow=np.interp(y/H,[0,.25,.6,1],[.72,.95,1.05,1.0]); c=np.array([1.,.88,.68])[None,None]*(v*glow)[...,None]; rg=np.random.default_rng(41).uniform(.62,1.18,(rows+1,cols+2)); ci=np.floor(x/W*cols+(j%2)*.5).astype(int)%cols; c=c*rg[j.astype(int),ci][...,None]; save('rd_bowl.jpg',c*.84)
if want('bowl'): bowl()
def trims():
    """cut-out trimmings: upper half the chair fringe (gimp braid, two rows of knots, small tassels; 1024 px = 1.2 ft), lower half the knotted cotton ends of the hearth rug (1024 px = 1.2 ft)"""
    S_=2; W,H=1024*S_,512*S_; A=np.zeros((H,W),'f4'); C_=np.ones((H,W,3),'f4')*lin(150,150,118); te=[lin(92,126,118),lin(134,162,150),lin(62,92,86)]; pa=[lin(214,200,156),lin(240,230,198),lin(160,146,104)]
    def P(p,c,a=1.): m=np.zeros((H,W),'f4'); cv2.fillPoly(m,[np.round(np.asarray(p)*S_*16).astype('i4')],1.,cv2.LINE_AA,4); C_[:]=C_*(1-m[...,None])+c*m[...,None]; np.maximum(A,m,out=A)
    def O(x,y,rx,ry,c): t=np.linspace(0,2*np.pi,18); P(np.c_[x+rx*np.cos(t),y+ry*np.sin(t)],c)
    P([(0,2),(1024,2),(1024,56),(0,56)],te[2])
    for i in range(65): x=i*16.; O(x,16,9,13,te[0]); O(x-1.5,13,6,9,te[1]); O(x+8,40,8,12,te[0]); O(x+6.5,37,5,8,te[1])
    for i in range(65): x=i*16.; O(x,66,6.5,6.5,pa[2]); O(x-1,64.5,5,5,pa[1]); O(x+8,82,6.5,6.5,pa[2]); O(x+7,80.5,5,5,pa[1])
    for i in range(33):
        x=i*32.; y=92+(10 if i%2 else 0); P([(x-9,y-10),(x+9,y-10),(x+2,y+10),(x-2,y+10)],pa[0]); O(x,y+12,8,8,te[0]); O(x-1.5,y+10.5,5,5,te[1]); P([(x-6.5,y+18),(x+6.5,y+18),(x+14,y+66),(x-14,y+66)],te[0]); 
        for k in range(-3,4): P([(x+k*1.8-1,y+20),(x+k*1.8+.6,y+20),(x+k*3.9+1.2,y+66+3*(k%2)),(x+k*3.9-1.2,y+66)],te[1] if k%2 else te[2])
        P([(x-7,y+20),(x+7,y+20),(x+7,y+25),(x-7,y+25)],pa[0])
    r=np.random.default_rng(51); P([(0,258),(1024,258),(1024,276),(0,276)],lin(206,196,172))
    for i in range(65):
        x=i*16.; O(x,280,7,9,lin(216,206,184)); 
        for k in range(5):
            x1=x+r.uniform(-10,10); y1=r.uniform(400,500); xm=(x+x1)/2+r.uniform(-14,14); q=cr([(x+k-2,284),(xm,340+r.uniform(-20,20)),(x1+r.uniform(-9,9),y1-30),(x1,y1)],5); w=np.interp(np.linspace(0,1,len(q)),[0,1],[2.6,1.8]); P(np.r_[q+np.c_[w,0*w],(q-np.c_[w,0*w])[::-1]],lin(*(np.array([232,224,204])*r.uniform(.80,1.03))))
    c=cv2.resize(C_,(1024,512),interpolation=cv2.INTER_AREA); a=cv2.resize(A,(1024,512),interpolation=cv2.INTER_AREA); savea('rd_trim.png',c,a)
    n=64; y,x=np.mgrid[0:n,0:n]/n; t=(x+y)%.5/.5; v=np.sqrt(np.clip(1-(2*t-1)**2,0,1)); save('rd_cord.jpg',lin(196,180,132)*(.45+.75*v)[...,None]*1.05)
if want('trims'): trims()
def small():
    """paper and print: one 1024 sheet. White Star writing paper as on surviving letters (heading redrawn), envelopes, blotter, dial, bell push, magazines and book backs"""
    from PIL import Image,ImageDraw,ImageFont
    F=lambda n,s:ImageFont.truetype('/System/Library/Fonts/Supplemental/'+n,s); im=Image.new('RGB',(1024,1024),(236,230,214)); d=ImageDraw.Draw(im); ct=lambda x,y,t,f,c:d.text((x-d.textlength(t,font=f)/2,y),t,font=f,fill=c)
    def flag(x,y,k): d.line([(x,y-6*k),(x,y+26*k)],fill=(90,70,40),width=max(1,int(1.6*k))); d.polygon([(x,y-4*k),(x+34*k,y+2*k),(x+26*k,y+7*k),(x+34*k,y+12*k),(x,y+17*k)],fill=(172,34,40)); s=[(x+11*k+np.cos(a)*(5.2*k if i%2==0 else 2.2*k),y+6.6*k+np.sin(a)*(5.2*k if i%2==0 else 2.2*k)) for i,a in enumerate(np.linspace(-np.pi/2,1.5*np.pi,11)[:-1])]; d.polygon(s,fill=(245,240,230))
    # sheet 0..380 x 0..500: letter paper, 4.5 x 6 in
    d.rectangle([0,0,379,499],fill=(243,238,224)); flag(150,34,1.35); ct(190,84,'On board R.M.S. "Titanic"',F('Times New Roman Italic.ttf',25),(34,42,88)); d.text((300,128),'191',font=F('Times New Roman Italic.ttf',19),fill=(34,42,88))
    # written sheet
    d.rectangle([384,0,763,499],fill=(243,238,224)); flag(534,34,1.35); ct(574,84,'On board R.M.S. "Titanic"',F('Times New Roman Italic.ttf',25),(34,42,88)); d.text((690,133),'191',font=F('Times New Roman Italic.ttf',19),fill=(34,42,88)); sc=F('SnellRoundhand.ttc',27) if os.path.exists('/System/Library/Fonts/Supplemental/SnellRoundhand.ttc') else F('Times New Roman Italic.ttf',24)
    for i,t in enumerate(('April 12th','My dear Alice,','We are having a very','smooth passage and the','ship is as steady as a','house. I am writing this','at a little table in the','window with the sea','going by.')): d.text((400 if i else 572,128+i*37),t,font=sc,fill=(44,46,74))
    d.text((718,126),'2',font=sc,fill=(44,46,74))
    d.rectangle([768,0,1023,180],fill=(240,234,218)); flag(784,22,1.0); d.line([(768,0),(896,96),(1023,0)],fill=(206,198,180),width=2)   # envelope back
    d.rectangle([768,184,1023,364],fill=(240,234,218)); d.rectangle([980,196,1012,238],fill=(168,40,44)); [d.text((800,262+i*30),t,font=F('SnellRoundhand.ttc',24) if os.path.exists('/System/Library/Fonts/Supplemental/SnellRoundhand.ttc') else sc,fill=(44,46,74)) for i,t in enumerate(('Mrs. H. Archer','14 Elm Row, Bath'))]
    d.rectangle([768,368,1023,499],fill=(214,140,132))   # pink blotting paper
    # dial 0..255 x 504..759
    d.rectangle([0,504,255,759],fill=(58,34,22)); d.ellipse([4,508,251,755],fill=(196,160,92)); d.ellipse([12,516,243,747],fill=(238,232,214)); cx,cy=127.5,631.5
    for i in range(60): a=i*np.pi/30; r0=98 if i%5 else 93; d.line([(cx+r0*np.sin(a),cy-r0*np.cos(a)),(cx+104*np.sin(a),cy-104*np.cos(a))],fill=(30,26,26),width=1 if i%5 else 3)
    for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
        a=i*np.pi/6; q=Image.new('L',(60,40)); e=ImageDraw.Draw(q); f=F('Times New Roman Bold.ttf',27); w=e.textlength(t,font=f); e.text(((60-w)/2,3),t,font=f,fill=255); q=q.rotate(-np.degrees(a),expand=True,resample=Image.BICUBIC); x,y=cx+76*np.sin(a)-q.width/2,cy-76*np.cos(a)-q.height/2; im.paste((28,24,26),(int(x),int(y)),q)
    d.ellipse([cx-20,cy-20,cx+20,cy+20],outline=(150,130,90),width=2)
    for a,l,w in((np.radians(312),50,7),(np.radians(150),84,5)): d.line([(cx-12*np.sin(a),cy+12*np.cos(a)),(cx+l*np.sin(a),cy-l*np.cos(a))],fill=(24,22,30),width=w)
    d.ellipse([cx-6,cy-6,cx+6,cy+6],fill=(24,22,30))
    # bell push, magazine covers (own designs), passenger list, books
    d.rectangle([260,504,383,627],fill=(196,156,84)); d.ellipse([264,508,379,623],fill=(214,178,104)); d.ellipse([276,520,367,611],fill=(176,134,66)); d.ellipse([296,540,347,591],fill=(240,234,216)); d.rectangle([260,632,383,759],fill=(240,234,216)); d.rectangle([268,640,375,751],outline=(60,50,44),width=3); ct(321,676,'BELL',F('Times New Roman Bold.ttf',24),(50,44,40))
    for x,c,t,s in((388,(196,64,48),'THE SPHERE','APRIL 1912'),(552,(226,214,184),'THE GRAPHIC','6 APRIL 1912'),(716,(60,86,92),'THE STRAND','MAGAZINE')): d.rectangle([x,504,x+159,714],fill=c); d.rectangle([x+7,511,x+152,707],outline=(238,230,208) if sum(c)<500 else (90,60,44),width=2); q=(240,232,212) if sum(c)<500 else (90,40,34); ct(x+80,522,t,F('Times New Roman Bold.ttf',19),q); d.ellipse([x+36,560,x+124,662],fill=tuple(int(v*.72+20) for v in c)); d.ellipse([x+50,574,x+110,650],fill=tuple(min(255,int(v*.6+100)) for v in c)); ct(x+80,676,s,F('Times New Roman.ttf',17),q)
    d.rectangle([880,504,1023,714],fill=(236,226,198)); flag(934,524,1.5); [ct(952,580+i*22,t,F('Times New Roman Bold.ttf',15 if i else 18),(92,34,36)) for i,t in enumerate(('LIST OF','FIRST CLASS','PASSENGERS','R.M.S. "TITANIC"'))]; d.rectangle([886,510,1017,708],outline=(150,60,56),width=2)
    r=np.random.default_rng(61); x=0
    while x<1024:   # book backs along the bottom, 764..1023
        w=int(r.integers(24,46)); c=[(88,36,30),(40,62,50),(44,50,78),(104,72,40),(70,40,58),(36,34,34),(122,54,40)][int(r.integers(0,7))]; d.rectangle([x,764,x+w-1,1023],fill=c); d.line([(x,764),(x,1023)],fill=tuple(int(v*.5) for v in c),width=2)
        for yy_ in(790,800,850,860,980,990): d.line([(x+3,yy_),(x+w-4,yy_)],fill=(196,158,86),width=1)
        d.rectangle([x+4,808,x+w-5,842],fill=tuple(int(v*.55) for v in c)); d.line([(x+8,820),(x+w-9,820)],fill=(206,170,96),width=2); d.line([(x+8,830),(x+w-9,830)],fill=(206,170,96),width=1); x+=w
    im.save(T+'rd_small.jpg',quality=94)
if want('small'): small()
def curt():
    """window curtains (Welch photograph): plain silk with one lighter figured band about half a foot under the heading and another above the hem. 1.6 ft across x 7.9 ft from hem to heading; the leaf pattern is drawn after the look of the photograph"""
    W,H=1024,4096; k=W/1.6; M_=np.zeros((H,W),'f4'); G=np.zeros((H,W),'f4')
    def band(y0,up):   # y0: upper edge in feet from the heading; one repeat = a pair of feathered scrolls round a palmette
        a=int(y0*k); b=int((y0+.86)*k); G[a:b]=1; X=lambda x:x*W
        def S(P,w,v=1.):
            for o in(-W,0,W): stroke(M_,[(x*W+o,a+y*k) for x,y in P],[q*k for q in w] if np.iterable(w) else w*k,v,8)
        for y in(.03,.075,.62,.665,.84): cv2.line(M_,(0,int(a+y*k)),(W,int(a+y*k)),1.,max(2,int(.013*k)))
        for c in(0.,.5):
            for s in(-1,1):
                S([(c+s*.02,.58),(c+s*.10,.52),(c+s*.17,.36),(c+s*.13,.20),(c+s*.07,.20),(c+s*.06,.29),(c+s*.10,.31)],(.036,.048,.044,.032,.020))
                for i in range(8): t=i/7; x=c+s*(.035+.175*t); y=.545-.42*t**1.25; S([(x,y),(x+s*.030,y+.045),(x+s*.050,y+.115-.05*t)],(.030,.044,.008),.9)       # feathers on the outside of the scroll
                for i in range(4): t=i/3; S([(c+s*(.012+.012*i),.50-.05*i),(c+s*(.022+.020*i),.40-.05*i),(c+s*(.018+.030*i),.27-.045*i)],(.020,.030,.007),.95)
            S([(c,.56),(c,.36),(c,.12)],(.024,.044,.010)); cv2.circle(M_,(int(c*W),int(a+.565*k)),int(.026*k),1.,-1); cv2.circle(M_,(int(c*W+W) if c==0 else int(c*W),int(a+.565*k)),int(.026*k),1.,-1)
        for i in range(8):
            c=(i+.5)/8
            for j in range(5): t=(j-2)*.42; S([(c,.81),(c+math_sin(t)*.020,.81-.045),(c+math_sin(t)*.046,.81-.10*np.cos(t)-.01)],(.012,.019,.006),.9)
        for i in range(16): cv2.circle(M_,(int((i+.5)/16*W),int(a+.752*k)) if i%2 else (int((i+.5)/16*W),int(a+.70*k)),int(.010*k),1.,-1)
    band(.50,1); band(7.9-.62-.86,0); M_=g(M_,1.4).clip(0,1); c=lin(194,120,126)[None,None]*np.ones((H,W,1)); c=c*(1+.06*g(G,3))[...,None]; f=lin(233,190,180); m=(M_*.86)[...,None]; c=c*(1-m)+f*m
    c=c*(1+.05*fbm(H,W,900,9,2,71)*.6+.045*np.repeat(np.random.default_rng(72).normal(size=(1,W)),H,0))[...,None]; e=nmap(M_*2.,1.)[:,:,1].astype('f4')/255-.5; c=c*(1+.55*e)[...,None]; save('rd_curt.jpg',cv2.resize(c.astype('f4'),(512,2048),interpolation=cv2.INTER_AREA))
def math_sin(t): return float(np.sin(t))
if want('curt'): curt()
def grille():
    """pierced heating grille along the foot of the walls (Welch photograph): fret along the top, narrow upright slots, a round boss about every .9 ft. 3.6 x .6 ft, U tiles"""
    W,H=2048,342; k=W/3.6; h=np.ones((H,W),'f4')*.55; ho=np.zeros((H,W),'f4'); R_=lambda a,x0,x1,y0,y1,v:a.__setitem__((slice(int(y0*k),int(y1*k)),slice(int(x0*k),int(x1*k))),v)
    R_(h,0,3.6,0,.045,1.); R_(h,0,3.6,.155,.175,.9); R_(h,0,3.6,.53,.60,1.)
    n=40; p=3.6/n
    for i in range(n):   # running fret
        x=i*p*k
        for q in(((.012,.142),(.012,.062),(.074,.062),(.074,.120),(.040,.120),(.040,.092)),): cv2.polylines(h,[np.array([(x+a*k,b*k) for a,b in q]).round().astype('i4')],False,1.,5,cv2.LINE_AA); 
    fr=np.zeros((H,W),bool); fr[int(.05*k):int(.15*k)]=True; ho[fr&(h<.7)]=1
    m=80; p=3.6/m
    for i in range(m):
        c=(i+.5)*p
        if abs(c%.9-.45)<.082: continue
        cv2.rectangle(ho,(int((c-.0115)*k),int(.215*k)),(int((c+.0115)*k),int(.495*k)),1.,-1); cv2.circle(ho,(int(c*k),int(.215*k)),int(.0115*k),1.,-1); cv2.circle(ho,(int(c*k),int(.495*k)),int(.0115*k),1.,-1)
    for i in range(4):
        x=(i+.5)*.9*k; y=.355*k
        for r,v in((.066,1.25),(.052,.8),(.040,1.3),(.018,1.6)): cv2.circle(h,(int(x),int(y)),int(r*k),v,-1,cv2.LINE_AA)
        for a in np.linspace(0,2*np.pi,9)[:-1]: cv2.circle(h,(int(x+.058*k*np.cos(a)),int(y+.058*k*np.sin(a))),int(.011*k),1.5,-1,cv2.LINE_AA)
    h=g(h,1.6); ho=g(ho,.8); c=lin(92,72,50)*(.55+.62*h)[...,None]*(1+.08*fbm(H,W,8,40,4,81))[...,None]; c=c*(1-ho[...,None])+lin(16,14,13)*ho[...,None]; e=nmap((h-ho*1.6)*7,1.); c=c*(1+.7*(e[:,:,1].astype('f4')/255-.5))[...,None]; save('rd_grille.jpg',c)
if want('grille'): grille()
def inlay():
    """inlaid strips of the settees and flower stands (Welch photograph): 1024 px = 2 ft. Top to bottom: 0-97 rail with flutes and round flowers; 104-201 leg with light stringing; 208-463 left, lattice panel (.5 ft square); right of it a sunk panel with a husk drop"""
    S=2; W,H=1024*S,512*S; k=512*S; rs=np.random.default_rng(91); gr=fbm(H,W,60,5,5,92); C=lin(104,50,32)[None,None]*(1+.16*gr+.05*fbm(H,W,300,6,2,93))[...,None]; sat=lin(204,160,96); dk=lin(44,22,16); gn=lin(120,122,74)
    def P(p,c,a=1.): m=np.zeros((H,W),'f4'); cv2.fillPoly(m,[np.round(np.asarray(p)*16*S).astype('i4')],1.,cv2.LINE_AA,4); m=(m*a)[...,None]; C[:]=C*(1-m)+np.asarray(c)*(1+.10*gr[...,None])*m
    def O(x,y,r,c,ry=None): t=np.linspace(0,2*np.pi,28); P(np.c_[x+r*np.cos(t),y+(ry or r)*np.sin(t)],c)
    B=lambda x0,x1,y0,y1,c:P([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],c)
    B(0,1024,6,9,sat); B(0,1024,88,91,sat); B(0,1024,9,88,lin(120,62,38))
    for i in range(4):
        c=128+i*256; O(c,48.5,31,sat); O(c,48.5,27,dk*1.6); [O(c+15*np.cos(a),48.5+15*np.sin(a),9.5,lin(226,190,128)) for a in np.linspace(0,2*np.pi,7)[:-1]]; O(c,48.5,8,gn)
        for j in range(11): x=c+46+j*16.4; B(x-5.4,x+5.4,20,77,dk); O(x,20,5.4,dk); B(x-3.6,x+3.6,22,77,sat); O(x,22,3.6,sat); O(x,77,5.4,dk,3)
    B(0,1024,116,119,sat); B(0,1024,186,189,sat)
    B(0,256,208,464,lin(112,58,36)); B(8,248,216,219,sat); B(8,248,453,456,sat); B(8,11,216,456,sat); B(245,248,216,456,sat)
    for i in range(-5,6):
        for s in(-1,1):
            for (o,c,w) in((0,sat,5),): 
                p=np.array([(128+i*44+t*s,336+t) for t in(-116,116)],float); a,b=p; lo=max(16,min(a[0],b[0])); hi=min(240,max(a[0],b[0]))
                if lo<hi: f=lambda x:(x,336+(x-128-i*44)*s); u,v=f(lo),f(hi); P([(u[0],u[1]-w),(v[0],v[1]-w),(v[0],v[1]+w),(u[0],u[1]+w)],c)
    for i in range(-2,3):
        for j in range(-2,3): O(128+i*44,336+j*44,7,gn if (i+j)%2 else lin(226,190,128))
    B(272,528,208,464,lin(112,58,36)); O(400,336,96,sat,100); O(400,336,92,lin(96,46,30),96); [O(400,262+i*20,9-i*.7,lin(222,182,116),12) for i in range(8)]; [O(400+s*12,270+i*20,5,gn,9) for i in range(7) for s in(-1,1)]; O(400,252,12,sat)
    B(0,1024,467,512,lin(98,46,30))   # flutes of the chair rails, 24 in 2 ft
    for i in range(24):
        x=(i+.5)*1024/24; B(x-13,x+13,477,504,lin(40,18,13)); O(x,477,13,lin(40,18,13),5); B(x-12,x-3,478,503,lin(66,30,20)); B(x+13,x+17,474,506,lin(176,104,70)); B(x-20,x-16,474,506,lin(126,66,42))
    B(0,1024,467,471,lin(134,74,48)); B(0,1024,508,512,lin(60,28,19))
    save('rd_inlay.jpg',cv2.resize(C.astype('f4'),(1024,512),interpolation=cv2.INTER_AREA))
if want('inlay'): inlay()
def frond():
    """feather palm leaf for the stands (Welch photograph): narrow leaflets with air between them. U along the rib, V across"""
    S=3; W,H=1024,384; A=np.zeros((H*S,W*S),'f4'); C=np.ones((H*S,W*S,3),'f4')*lin(58,84,40); r=np.random.default_rng(61); n=21
    def P(p,c): p=np.round(np.asarray(p)*[W*S,H*S]*16).astype('i4'); cv2.fillPoly(A,[p],1.,cv2.LINE_AA,4); m=np.zeros((H*S,W*S),'f4'); cv2.fillPoly(m,[p],1.,cv2.LINE_AA,4); C[:]=C*(1-m[...,None])+np.asarray(c)*m[...,None]
    P([(0,.485),(.96,.496),(.96,.504),(0,.515)],lin(96,112,58))
    for i in range(n):
        for s in(-1,1):
            u=.03+.93*(i+.25*s)/n; t=i/(n-1); sl=.085+.10*t+r.uniform(-.012,.012); l=.485*r.uniform(.93,1.); w=.0125*(1-.35*t); q=np.linspace(0,1,12); x=u+sl*q**1.15; y=.5+s*l*q; ww=w*np.sin(np.pi*(.12+.88*q))**.55*(1-.25*q); k=r.uniform(.86,1.16); a=np.c_[x-ww,y]; b=np.c_[x+ww,y]; m=np.c_[x,y]
            P(np.r_[a,m[::-1]],lin(62,92,44)*k); P(np.r_[m,b[::-1]],lin(88,120,60)*k)
    al=cv2.resize(A,(W,H),interpolation=cv2.INTER_AREA); c=cv2.resize(C,(W,H),interpolation=cv2.INTER_AREA); savea('rd_frond.png',c,np.clip(al*1.25,0,1))
if want('frond'): frond()
