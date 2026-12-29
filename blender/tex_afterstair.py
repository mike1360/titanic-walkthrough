"""Textures of the after first class staircase. Run from ship/blender with the space-sleep venv: python tex_afterstair.py [dome carve dial]
as_dome.jpg    one sixth of the glass dome (four of its 24 bays): the leading measured in Robert Welch's photograph H1579 of Olympic, 1911, and drawn anew; above the festoons, where the photograph ends, a guess
as_carve.*     carving of the clock wall. The spandrel's relief and its shading are taken from the same photograph (Welch died in 1936: public domain; Wikimedia Commons), straightened; leaf bands and console leaf are drawn
as_dial.jpg    the clock's white dial"""
import cv2,numpy as np,sys,json,math
T='tex/'; REF='../research/refs/aft_welch.jpg'; only=sys.argv[1:]; want=lambda n:not only or n in only
g=lambda a,s:cv2.GaussianBlur(a,(0,0),s) if s>0 else a
norm=lambda a,lo=1,hi=99:np.clip((a-np.percentile(a,lo))/(np.percentile(a,hi)-np.percentile(a,lo)+1e-6),0,1)
lin=lambda r,gg,b:np.array([(v/255.)**2.2 for v in(r,gg,b)],'f4')
def save(n,c,q=93): c=(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1'); cv2.imwrite(T+n,c[:,:,::-1] if c.ndim==3 else c,[1,q])
def nmap(h,k): h=np.asarray(h,'f4'); gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*k; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*k; n=np.dstack([-gx,gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype('u1')[:,:,::-1]
def cr(P,k=8):
    p=np.asarray(P,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[p[-1]])
def stroke(H,P,w,v=1.,k=8):   # a rounded tapering bar on a height map
    P=cr(P,k); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; wm=np.max(w); n=max(2,int(L[-1]/max(1.,wm*.10))+1); q=np.linspace(0,L[-1],n); X=np.interp(q,L,P[:,0]); Y=np.interp(q,L,P[:,1]); W=np.full(n,float(w)) if np.isscalar(w) else np.interp(q/L[-1],np.linspace(0,1,len(w)),w); D=np.zeros_like(H)
    for f in(1.,.9,.75,.55,.32):
        for i in range(n): cv2.circle(D,(int(round(X[i]*16)),int(round(Y[i]*16))),max(8,int(W[i]*f*8)),float(v*(1.02-f*f)**.5),-1,cv2.LINE_AA,4)
    np.maximum(H,D,out=H)
# ------------------------------------------------------------------ the dome
def dome(W=2048,H=2048,PH=75.,ss=2):
    A,HH=8.6,3.47; w,h=W*ss,H*ss; M=np.zeros((h,w),'u1'); X=lambda p:np.c_[p[:,0]/60*w,(PH-p[:,1])/PH*h]; rd=math.pi/180
    def sc(ph): f=np.radians(ph); return w/60/(A*np.cos(f)*rd),h/PH/(np.hypot(A*np.sin(f),HH*np.cos(f))*rd)     # px per foot across and up
    def bar(P,wd,close=False):
        P=np.asarray(P,float); P=np.r_[P,P[:1]] if close else P; L=np.r_[0,np.cumsum(np.hypot(np.diff(P[:,0]),np.diff(P[:,1])))]; q=np.unique(np.r_[L,np.arange(0,L[-1],.25)]); P=np.c_[np.interp(q,L,P[:,0]),np.interp(q,L,P[:,1])]; W_=np.interp(q/L[-1],np.linspace(0,1,len(wd)),wd) if not np.isscalar(wd) else np.full(len(P),wd); sx,sy=sc(P[:,1]); p=X(P)
        for off in(-w,0,w):
            for i in range(len(p)-1):
                d=p[i+1]-p[i]; t=np.array([d[0]/sx[i],d[1]/sy[i]]); l=np.hypot(*t)
                if l<1e-9: continue
                n=np.array([-t[1],t[0]])/l; a=n*np.array([sx[i],sy[i]])*W_[i]/2; b=n*np.array([sx[i+1],sy[i+1]])*W_[i+1]/2; cv2.fillPoly(M,[np.round(np.array([p[i]-a,p[i]+a,p[i+1]+b,p[i+1]-b])*16+[off*16,0]).astype('i4')],255,cv2.LINE_AA,4)
            for i in range(len(p)): cv2.ellipse(M,(int((p[i][0]+off)*16),int(p[i][1]*16)),(int(sx[i]*W_[i]*8),int(sy[i]*W_[i]*8)),0,0,360,255,-1,cv2.LINE_AA,4)
    def ft(c,dx,dy): sx,sy=sc(c[1]); return (c[0]+dx*sx*60/w,c[1]+dy*sy*PH/h)      # a place so many feet to the side of and above c
    def oval(c,rx,ry,wd): t=np.linspace(0,2*np.pi,61); bar(np.c_[c[0]+rx*np.cos(t),c[1]+ry*np.sin(t)],wd)
    def disc(c,rx,ry=None): sx,sy=sc(c[1]); p=X(np.array([c],float))[0]; [cv2.ellipse(M,(int((p[0]+o)*16),int(p[1]*16)),(int(rx*sx*16),int((ry or rx)*sy*16)),0,0,360,255,-1,cv2.LINE_AA,4) for o in(-w,0,w)]
    def curl(c,s,r=.13,up=1): t=np.linspace(0,1,30); a=np.pi*(1.05-2.35*t); q=r*(1-.70*t); bar([ft(c,s*(r*1.25+q[i]*np.cos(a[i])),q[i]*np.sin(a[i])) for i in range(30)],np.linspace(.075,.035,30)); disc(ft(c,s*(r*1.25+.30*r*np.cos(a[-1])),.30*r*np.sin(a[-1])),.035)
    def leafy(P,wd=.05,step=.25,ln=.17,side=(1,-1)):      # a stem set with pairs of small curled leaves
        P=cr(P,10); bar(P,wd); sx,sy=sc(P[:,1]); f=np.c_[P[:,0]*w/60/sx,P[:,1]*h/PH/sy]; L=np.r_[0,np.cumsum(np.hypot(*np.diff(f,axis=0).T))]
        for l in np.arange(step*.5,L[-1],step):
            c=(np.interp(l,L,P[:,0]),np.interp(l,L,P[:,1])); i=min(len(P)-2,int(np.searchsorted(L,l))); t=f[min(i+1,len(P)-1)]-f[max(i-1,0)]; t/=np.hypot(*t)+1e-9
            for s in side: n=np.array([-t[1],t[0]])*s; q=cr([(0,0),(.40,.42),(.78,.62),(1.02,.40),(.92,.18)],4); bar([ft(c,*(ln*(n*a+t*b))) for a,b in q],[.05,.075,.06,.045,.03])
    bar([(0,.35),(60,.35)],.085)
    for k in range(4):
        c=7.5+15*k; kind='cocq'[k]; bar([(c-7.5,0),(c-7.5,PH)],[.078,.06])                                             # rib
        bar([(c-7.5-2.0,3.7),(c-7.5+2.0,3.7)],.045); [bar([(c-7.5+s*2.0,0),(c-7.5+s*2.0,5.2)],.045) for s in(-1,1)]     # the little box at its foot
        ear=lambda s,x1:[(c+s*5.5,5.2),(c+s*5.35,5.55),(c+s*5.0,5.75),(c+s*4.85,6.6),(c+s*4.55,7.4),(c+s*3.9,7.75),(c+s*x1,7.8)]
        L0=(c,50.2)
        if kind=='c':
            oval((c,6.35),2.55,5.7,.056); [bar(cr(ear(s,2.55),6),.045) for s in(-1,1)]; bar([(c,12.),(c,31.)],.035)
            leafy([(c,31.),(c,34.),(c,38.),(c,41.2)],.05,.26,.13); disc((c,31.),.05,.07); [curl((c,36.2),s,.09) for s in(-1,1)]
            for s in(-1,1): leafy([(c,41.2),(c+s*.8,44.5),(c+s*2.2,48.6),(c+s*4.3,51.2),(c+s*7.5,52.),(c+s*11.2,51.6),(c+s*15,50.3)],.05,.25,.15)
        else:
            [bar(cr([(c+s*.25,9.6),(c+s*.5,8.6),(c+s*1.1,7.75),(c+s*2.6,7.65)]+ear(s,3.9)[::-1][1:],6),.045) for s in(-1,1)]; [disc((c+s*.35,10.2),.065) for s in(-1,1)]; disc((c,9.7),.06)
            if kind=='o': bar([(c,10.),(c,19.9)],.04); oval((c,29.9),4.45,10.,.062); [oval((c+s*5.95,30.6),1.2,1.45,.042) for s in(-1,1)]
            else:
                bar([(c,10.),(c,21.9)],.04); q=[]
                for sx_,sy_ in((1,-1),(1,1),(-1,1),(-1,-1)):
                    e=[(c+sx_*2.6,30.85+sy_*9.),(c+sx_*2.75,30.85+sy_*7.7),(c+sx_*3.4,30.85+sy_*6.75),(c+sx_*4.5,30.85+sy_*6.45)]; e=[tuple(v) for v in cr(e,6)]; q+=e if (sx_*sy_<0) else e[::-1]
                bar(q,.062,True); [oval((c+s*5.95,31.4),1.2,1.45,.042) for s in(-1,1)]
            leafy([(c,40.),(c,43.),(c,46.4),(c,49.8)],.05,.26,.12); [curl((c,47.),s,.125) for s in(-1,1)]; [bar(cr([(c,50.),(c+s*1.,52.2),(c+s*2.,52.6)],6),[.07,.05,.03]) for s in(-1,1)]; bar([(c,50.),(c,54.)],[.08,.02])
    bar([(0,68.),(60,68.)],.05); bar([(0,73.6),(60,73.6)],.08)                                                           # above the festoons nothing is known: two rings
    [oval((c,70.8),2.9,2.6,.04) for c in(7.5,22.5,37.5,52.5)]
    m=cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; r=np.random.default_rng(5); cl=np.zeros((H,W),'f4')
    for s,a in((9,1.),(5,.6)): q=r.normal(size=(s,s)).astype('f4'); q=np.pad(q,((0,0),(0,1)),mode='wrap'); cl+=a*cv2.resize(q,(W+W//s,H),interpolation=cv2.INTER_CUBIC)[:,:W]
    cl/=cl.std(); glass=lin(240,243,238)[None,None]*(1+.035*cl[...,None])*(1-.16*g(m,14)[...,None]); lead=lin(52,47,42)[None,None]; save('as_dome.jpg',glass*(1-m[...,None])+lead*m[...,None],92); return m
# ------------------------------------------------------------------ carving
def carve(prev=None):
    I=cv2.imread(REF,0); k=I.shape[1]/1500; J=[-11.054537919176951,-13.469286516572906,4.7204812750989715,.44510939515627646,1118.0216893796276,716.7090720603182,507.9046164727361]; x0,y0,z0,yaw,f,cx,cy=J; S=290
    def flat(u0,u1,z0_,z1,d):
        W,H=int(round((u1-u0)*S)),int(round((z1-z0_)*S)); U,Z=np.meshgrid(u0+(np.arange(W)+.5)/S,z1-(np.arange(H)+.5)/S); dx,dy=U-x0,-d-y0; fw=dx*np.cos(yaw)+dy*np.sin(yaw); rt=dx*np.sin(yaw)-dy*np.cos(yaw); return cv2.remap(I,((cx+f*rt/fw)*k).astype('f4'),((cy-f*(Z-z0)/fw)*k).astype('f4'),cv2.INTER_CUBIC).astype('f4')/255,U,Z
    U0,U1,Z0,Z1=-2.47,-.17,5.29,7.99; P,U,Z=flat(U0,U1,Z0,Z1,.25); H=np.zeros((1024,2048),'f4'); C=np.full((1024,2048),.62,'f4')
    # what is carving and what is plain board: carving has many edges
    e=g(np.hypot(cv2.Sobel(g(P,1.6),cv2.CV_32F,1,0),cv2.Sobel(g(P,1.6),cv2.CV_32F,0,1)),7); m=(e>.115).astype('u1'); r=np.hypot(U,Z-5.3); lim=(r>2.50)&(U>-2.41)&(Z<7.86); m[~lim]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(19,19))); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(2,(9,9))); n,L,st,_=cv2.connectedComponentsWithStats(m); keep=[i for i in range(1,n) if st[i,4]>1500]; m=np.isin(L,keep).astype('u1')
    dist=cv2.distanceTransform(m,cv2.DIST_L2,5); body=np.clip(dist/13,0,1)**.6; loc=P-g(P,26); sd=np.sqrt(g(loc*loc,40))+.03; dk=g(loc/sd,1.0); fine=(P-g(P,6)); h=np.clip(.55+.27*dk,0,1.1)*body+.35*fine*body; h=np.where(m>0,np.clip(.18*body+.82*h,0,1.1),0)
    hh,ww=P.shape; H[:hh,:ww]=g(h,.8); mf=g(m.astype('f4'),1.5); C[:hh,:ww]=.62*(1-mf)+mf*np.clip(.50+.30*g(loc/sd,.7)+.10*np.clip(fine*6,-1,1),.13,1.02)
    # a soft shadow on the board round the carving
    C[:hh,:ww]*=1-.30*g(m.astype('f4'),9)*(1-mf); np.save(T+'as_carve_m.npy',m)
    # the console over the arch: two channels of overlapping leaves between three ribs, 1.45 ft unrolled (x 700..960, y 0..652), top at the top
    K=np.zeros((652,260),'f4')
    for x in(14,130,246): stroke(K,[(x,0),(x,652)],22,.62)
    for c in(72,188):
        for j,y in enumerate(np.linspace(20,600,9)):
            v=.95-.02*j; stroke(K,[(c,y-34),(c,y+44)],(26,34,10),v)
            for s in(-1,1): stroke(K,[(c+s*4,y-14),(c+s*22,y+2),(c+s*39,y+34),(c+s*41,y+52)],(10,22,18,4),v*.86); stroke(K,[(c+s*3,y-44),(c+s*18,y-30),(c+s*33,y-4)],(8,16,4),v*.70)
        cv2.line(K,(c,0),(c,652),.35,2,cv2.LINE_AA)
    H[0:652,700:960]=g(K,1.); C[0:652,700:960]=.30+.52*norm(g(K,1.2))
    # husks: a bud with two outer leaves (x 1000..1200, y 0..380), for the drops of the clock
    B=np.zeros((380,200),'f4'); stroke(B,[(100,20),(100,180),(100,350)],(30,120,40),1.); [stroke(B,[(100+s*16,30),(100+s*66,130),(100+s*62,250),(100+s*28,330)],(30,52,46,8),.86) for s in(-1,1)]; [cv2.line(B,(100+s,40),(100+s*30,330),.55,2,cv2.LINE_AA) for s in(-1,0,1)]
    H[0:380,1000:1200]=g(B,1.2); C[0:380,1000:1200]=.28+.55*norm(g(B,1.5))
    # bands that repeat along the sheet: laurel round the arch, a twisted bead, a white guilloche, eggs and darts
    def band(y,h,fn,per,white=False):
        n=2048//per; s=np.zeros((h+0,per*3),'f4'); fn(s,per,h); one=s[:,per:2*per]; b=np.tile(one,(1,n+1))[:,:2048]; H[y:y+h]=b; H[y-2:y]=b[:1]; H[y+h:y+h+2]=b[-1:]; q=.36+.50*norm(g(b,.8)); q=.60+.34*norm(g(b,1.)) if white else q; C[y:y+h]=q; C[y-2:y]=q[:1]; C[y+h:y+h+2]=q[-1:]
    def laurel(s,p,h):
        for i in range(-1,5):
            x=i*p*1.; [stroke(s,[(x,h/2),(x+p*.55,h/2+q*h*.16),(x+p*1.05,h/2+q*h*.40)],(6,h*.36,3),.95-.12*(q>0)) for q in(-1,1)]; stroke(s,[(x+p*.35,h/2),(x+p*1.2,h/2)],(5,h*.24,3),1.)
    def rope(s,p,h): [stroke(s,[(i*p-p*.42,h-4),(i*p+p*.42,4)],p*.86,1.) for i in range(-1,5)]
    def guil(s,p,h):
        for i in range(-1,5):
            x=i*p; stroke(s,[(x,h*.84),(x+p*.25,h*.62),(x+p*.5,h*.2),(x+p*.75,h*.2),(x+p,h*.62),(x+p*1.1,h*.84)],h*.20,.9); cv2.circle(s,(int(x+p*.62),int(h*.62)),int(h*.17),.7,-1,cv2.LINE_AA)
    def egg(s,p,h):
        for i in range(-1,5): x=i*p+p/2; stroke(s,[(x,h*.1),(x,h*.5),(x,h*.86)],(p*.5,p*.62,p*.2),1.); [stroke(s,[(x+q*p*.42,2),(x+q*p*.40,h*.5),(x+q*p*.10,h-3)],(5,6,4),.72) for q in(-1,1)]; stroke(s,[(x+p/2,h*.2),(x+p/2,h*.95)],(3,7,2),.8)
    band(800,64,laurel,32); band(868,40,rope,32); band(912,64,guil,64,True); band(980,40,egg,32)
    np.save(T+'as_carve_h.npy',H.astype('f4')); n=nmap(H*20,1.6); cv2.imwrite(T+'as_carve_n.png',n); oak=lin(152,115,78); rng=np.random.default_rng(3); gr=cv2.resize(rng.normal(size=(1024,90)).astype('f4'),(2048,1024),interpolation=cv2.INTER_CUBIC); gr=g(gr,1.); col=oak[None,None]*(C/.62)[...,None]**1.55*(1+.03*gr/gr.std())[...,None]; wh=lin(236,233,224)[None,None]*(C/.94)[...,None]**1.2; col[908:978]=wh[908:978]; save('as_carve.jpg',col,94); return P,m,H,col
def frieze(n=8,W=256,H=192):
    """the band on the oak beams: broad acanthus leaves with turned-over tips on a rounded moulding, slim water leaves between them, after the photograph of Olympic's after staircase of about 1920; the single leaf is drawn"""
    a=np.zeros((H,W*3),'f4'); v=np.zeros_like(a)
    for p in range(-1,4):
        x=W*(p+.5); y=H-6
        for s in(1,-1):
            for y0,ex,ey,w,h in((y-2,112,y-52,44,.62),(y-26,104,y-88,44,.70),(y-52,88,y-122,42,.78),(y-80,66,y-148,38,.86)):   # pointed lobes that rise and bend outward, each over the one below
                P=[(x+s*4,y0),(x+s*ex*.30,y0-(y0-ey)*.50),(x+s*ex*.66,y0-(y0-ey)*.86),(x+s*ex,ey+4)]; f=np.zeros_like(a); stroke(f,P,(16,w,w*.80,5),h); stroke(f,[(x+s*ex*.40,y0-(y0-ey)*.62),(x+s*ex*.62,y0-(y0-ey)*.62),(x+s*ex*.80,y0-(y0-ey)*.58)],(12,18,4),h*.92); edge=cv2.dilate((f>.05).astype('u1'),np.ones((5,5),'u1')); a[:]=np.where(f>.05,f,np.where(edge>0,a*.45,a)); stroke(v,P,(3,6,5,2),1.)
            stroke(a,[(x+s*126,y+2),(x+s*116,y-52),(x+s*122,y-104),(x+s*128,y-128)],(16,18,12,6),.50)
        stroke(a,[(x,y+4),(x,y-70),(x,40)],(26,20,14),1.02); stroke(v,[(x-5,y),(x-4,60)],3,.8); stroke(v,[(x+5,y),(x+4,60)],3,.8)
        f=np.zeros_like(a); stroke(f,[(x-50,40),(x-30,20),(x,12),(x+30,20),(x+50,40)],(8,30,40,30,8),1.22); a[:]=np.where(f>.05,f,a); [stroke(v,[(x+q*.55,14),(x+q,34)],4,.9) for q in(-34,-18,0,18,34)]
        stroke(a,[(x-W/2,y+2),(x-W/2,y-60),(x-W/2,34)],(26,24,8),.74); stroke(v,[(x-W/2,y),(x-W/2,50)],4,.8)
    a=a[:,W:2*W]; v=v[:,W:2*W]; a=np.clip(a-.30*v,0,None); a=g(np.tile(a,(1,3)),1.2)[:,W:2*W]; t=np.linspace(-1,1,H)[:,None]; R_=np.tile(a,(1,n)); T_=np.tile(R_,(1,3)); K=W*n
    cv2.imwrite(T+'as_frz_n.png',nmap(T_*26,1.5)[:,K:2*K]); cav=np.clip(1-1.25*np.clip(g(T_,9)-T_+.10,0,None),0,1)[:,K:2*K]*(.34+.66*np.clip(R_/.55,0,1)); oak=lin(152,115,78); rng=np.random.default_rng(5); gr=cv2.resize(rng.normal(size=(H,60)).astype('f4'),(K,H),interpolation=cv2.INTER_CUBIC); save('as_frz.jpg',oak[None,None]*(cav*(1+.05*gr))[:,:,None])
def dial(n=512):
    from PIL import Image,ImageDraw,ImageFont
    s=4; N=n*s; im=Image.new('RGB',(N,N),(238,235,224)); d=ImageDraw.Draw(im); c=N/2; ink=(28,25,24); R=N/2
    for i in range(60):
        a=math.radians(i*6); r0,r1=R*.90,R*(.955 if i%5 else .965); w=s*(1.6 if i%5 else 4); d.line([(c+r0*math.sin(a),c-r0*math.cos(a)),(c+r1*math.sin(a),c-r1*math.cos(a))],fill=ink,width=int(w))
    for r in(.895,.97): d.ellipse([c-R*r,c-R*r,c+R*r,c+R*r],outline=ink,width=s*2)
    F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf',int(N*.135))
    for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
        q=Image.new('L',(int(N*.34),int(N*.22)),0); e=ImageDraw.Draw(q); b=e.textbbox((0,0),t,font=F); e.text((q.width/2-(b[0]+b[2])/2,q.height/2-(b[1]+b[3])/2),t,font=F,fill=255); q=q.resize((int(q.width*.80),int(q.height*1.25)),Image.LANCZOS); q=q.rotate(-i*30,resample=Image.BICUBIC,expand=True); a=math.radians(i*30); r=R*.725; im.paste(ink,(int(c+r*math.sin(a)-q.width/2),int(c-r*math.cos(a)-q.height/2)),q)
    im=im.resize((n,n),Image.LANCZOS); a=np.asarray(im).astype('f4'); y,x=np.mgrid[0:n,0:n]; r=np.hypot(x-n/2,y-n/2)/(n/2); a*=(1-.10*np.clip((r-.80)/.2,0,1))[...,None]; cv2.imwrite(T+'as_dial.jpg',a[:,:,::-1],[1,93])
if __name__=='__main__':
    if want('dome'): dome()
    if want('carve'): carve()
    if want('frieze'): frieze()
    if want('dial'): dial()
    print('textures written',only or 'all')
