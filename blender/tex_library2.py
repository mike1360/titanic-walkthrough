"""Textures of the second class library (prefix lb_). Run from blender/: python tex_library2.py [name,name]
The carpet is not invented: its repeat was read from the period photograph of Olympic's room (Bedford Lemere negative, National Maritime Museum G10777, public domain).
The floor was flattened with the camera worked out from the room's own plan, eleven repeats were laid on each other and averaged (tex/lb_carpet_src.npy keeps the result).
It came out 24.2 by 27.6 in, which is the ordinary 27 in width of a Wilton carpet within two per cent. The fan of the tapestry was read the same way from a chair back and then redrawn."""
import numpy as np,cv2,sys,os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex')+'/'
def fld(h,w,sy,sx,seed=0):
    """seamless soft noise, sy and sx = smoothing in pixels, mean 0, spread 1"""
    n=np.random.default_rng(seed).normal(size=(h,w)); fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.fftfreq(w)[None]; f=np.fft.ifft2(np.fft.fft2(n)*np.exp(-2*np.pi**2*((fy*sy)**2+(fx*sx)**2))).real; f-=f.mean(); return f/f.std()
def blur(a,s):
    a=np.asarray(a,float); q=lambda z:np.fft.ifft2(np.fft.fft2(z)*np.exp(-2*np.pi**2*((np.fft.fftfreq(a.shape[0])[:,None]*s)**2+(np.fft.fftfreq(a.shape[1])[None]*s)**2))).real
    return q(a) if a.ndim==2 else np.stack([q(a[...,i]) for i in range(a.shape[2])],-1)
def hx(s): return np.array([int(s[i:i+2],16) for i in(1,3,5)],float)/255
def warp(a,dy,dx):
    h,w=a.shape[:2]; y,x=np.mgrid[0:h,0:w].astype('f4'); return cv2.remap(a.astype('f4'),((x+dx)%w).astype('f4'),((y+dy)%h).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
def save(n,c,q=93): cv2.imwrite(T+n,(np.clip(c,0,1)[...,::-1]*255+.5).astype('u1'),[1,q]); print(n,c.shape)
def normal(n,h,k):
    """height map (in pixels of its own size, times k) to a normal map"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*k; N=np.stack([-dx,dy,np.ones_like(h)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); cv2.imwrite(T+n,((N*.5+.5)[...,::-1]*255+.5).astype('u1')); print(n)
def ramp(t,stops):
    """colour from a value: stops [(value,'#hex')...]"""
    v=[s[0] for s in stops]; c=np.array([hx(s[1]) for s in stops]); return np.stack([np.interp(t,v,c[:,i]) for i in range(3)],-1)
def smooth(a,lo,hi): t=np.clip((a-lo)/(hi-lo),0,1); return t*t*(3-2*t)

def carpet():
    """27 in Wilton, cut pile. The averaged photograph gives light and dark; four yarns stand for it as a Wilton would weave it, tuft by tuft"""
    u=np.load(T+'lb_carpet_src.npy'); S,TT=216,256   # rows along the length, tufts across the 27 in width
    u=(u-u.mean())/u.std(); F=np.fft.fft2(u); q=np.exp(-2*np.pi**2*((np.fft.fftfreq(u.shape[0])[:,None]*4.2)**2+(np.fft.fftfreq(u.shape[1])[None]*3.2)**2)); u=np.fft.ifft2(F*q/(q*q+.10)).real; u/=u.std(); u=u-.55*blur(u,46); u=u/u.std()+.16*np.maximum(u-blur(u,9),0)*2.4
    g=cv2.resize(np.pad(u,8,mode='wrap'),None,fx=TT/u.shape[1],fy=S/u.shape[0],interpolation=cv2.INTER_AREA); k=round(8*TT/u.shape[1]),round(8*S/u.shape[0]); g=g[k[1]:k[1]+S,k[0]:k[0]+TT]
    Y=[hx('#5b4133'),hx('#755140'),hx('#8e634a'),hx('#a77d5c')]; idx=np.digitize(g,[-.34,.42,1.22]); rng=np.random.default_rng(3)
    P=5; H,W=S*P,TT*P; c=np.stack(Y)[idx]; c=np.repeat(np.repeat(c,P,0),P,1); c=c*.55+blur(c,2.2)*.45     # the pile leans over, so edges soften
    yy,xx=np.mgrid[0:H,0:W]; j=rng.normal(0,1,(S,TT)); tuft=np.repeat(np.repeat(j,P,0),P,1); dome=np.cos((xx%P-(P-1)/2)/P*np.pi)*np.cos((yy%P-(P-1)/2)/P*np.pi); fib=fld(H,W,1.1,.8,5)
    v=1+.045*tuft+.13*(dome-.62)+.055*fib+.03*fld(H,W,90,140,6)+.022*fld(H,W,3,60,7); c=c*v[...,None]*np.array([1.,.985,.97])
    c=np.rot90(c,2).transpose(1,0,2); save('lb_carpet.jpg',c); h=dome*.9+.5*tuft+.8*fib; normal('lb_carpet_n.png',np.rot90(h,2).T.copy(),.34)

def fan(W=1024,nx=4,ny=4):
    """the tapestry of the chairs, read from the back of the nearest chair in the photograph: 53 fans were laid on each other and averaged, and these outlines were
    moved until a blurred drawing agreed with that average (correlation .97). A palmette of a split crown and three pairs of lobes stands on a bell-shaped foot in a six-sided net;
    the net's slanting sides are single bands, its upright sides are pointed ovals with a middle tone inside. Returns figure, net and oval filling as soft masks"""
    K=3; w=W*K; a=w/nx; r=w/ny; F=np.zeros((w,w),'u1'); G=F.copy(); O=F.copy(); D=F.copy(); sy=r/.86   # heights are given with the rows .86 apart, whatever the cloth measures
    def curve(P,k=14):   # smooth closed outline through points
        p=np.asarray(P,float); o=[]
        for i in range(len(p)):
            A,B,C,E=p[i-1],p[i],p[(i+1)%len(p)],p[(i+2)%len(p)]
            for t in np.arange(k)/k: o.append(.5*(2*B+(C-A)*t+(2*A-5*B+4*C-E)*t*t+(3*B-A-3*C+E)*t**3))
        return np.array(o)
    mir=lambda P:[(-x,y) for x,y in P][::-1]; both=lambda P:P+[(-x,y) for x,y in P[1:-1]][::-1]
    top=both([(0,.03),(.037,.074),(.112,.160),(.173,.240),(.209,.312),(.194,.368),(.125,.418),(.045,.420),(0,.398)])
    slit=both([(0,.086),(.018,.20),(.044,.286),(.040,.330),(.016,.358),(0,.361)])
    up=[(.012,-.006),(.114,.004),(.212,.032),(.300,.086),(.350,.150),(.362,.208),(.328,.262),(.275,.262),(.226,.190),(.154,.122),(.075,.058),(.012,.034)]
    mid=[(.010,-.046),(.116,-.046),(.216,-.032),(.310,-.004),(.366,-.034),(.356,-.082),(.297,-.118),(.216,-.120),(.122,-.107),(.010,-.112)]
    low=[(.008,-.142),(.121,-.164),(.215,-.165),(.300,-.157),(.338,-.206),(.314,-.254),(.236,-.262),(.155,-.238),(.060,-.202),(.008,-.192)]
    core=[(.030,.07),(.036,-.094),(.028,-.202),(.026,-.262)]; core=core+mir(core); foot=both([(0,-.237),(.052,-.266),(.100,-.322),(.155,-.372),(.250,-.392),(.262,-.418),(.170,-.436),(.080,-.406),(0,-.374)])
    t0,t1,wd,wl,bul=.609,.280,.064,.044,.079; t2=t0-.86
    def put(img,P,X,Y):
        q=np.asarray(P,float); q=np.c_[X+q[:,0]*a,Y-q[:,1]*sy]
        for oy in(-w,0,w):
            for ox in(-w,0,w):
                z=q+[ox,oy]
                if z[:,0].max()<0 or z[:,0].min()>w or z[:,1].max()<0 or z[:,1].min()>w: continue
                cv2.fillPoly(img,[(z*16).round().astype('i4').reshape(-1,1,2)],255,cv2.LINE_AA,4)
    A,B=np.array([0,t0]),np.array([.5,t1]); n=np.array([A[1]-B[1],B[0]-A[0]]); n=n/np.hypot(*n)*wd/2; th=np.linspace(0,1,41); y=t1+(t2-t1)*th; bx=bul*np.sin(np.pi*th)
    for i in range(ny):
        for k in range(nx):
            X=(k+.25+(.5 if i%2 else 0))*a; Y=(i+.5)*r
            for s in(1,-1): put(G,np.array([A+n,B+n,B-n,A-n])*[s,1],X,Y); put(G,np.r_[np.c_[.5+s*bx+wl/2,y],np.c_[.5+s*bx-wl/2,y][::-1]],X,Y)
            put(O,np.r_[np.c_[.5+bx,y],np.c_[.5-bx,y][::-1]],X,Y)
            for P in(top,up,mir(up),mid,mir(mid),low,mir(low),foot): put(F,curve(P),X,Y)
            put(F,core,X,Y); put(D,curve(slit),X,Y)
    dn=lambda m:cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA)/255.
    f,g,o,d=dn(F),dn(G),dn(O),dn(D); f=np.clip(f-d,0,1); g=np.clip(g-f,0,1); return f,g,np.clip(o-g-f,0,1)
def tap():
    """woven furnishing cloth, 28 threads to the inch: a ribbed ground in green, the figure in long floats of a lighter weft; 8.4 in across by 7.8 in high for four fans each way"""
    W=1024; F,G,O=fan(W); n=256; rng=np.random.default_rng(8)
    yy,xx=np.mgrid[0:W,0:W]; ends=np.repeat(rng.normal(0,1,n),W//n)[None]; picks=np.repeat(rng.normal(0,1,n),W//n)[:,None]
    P=W/n; warpw=np.cos((xx%P-(P-1)/2)/P*np.pi); weft=np.cos((yy%P-(P-1)/2)/P*np.pi); twill=((xx//4+yy//4)%4==0)*1.     # warp-faced ground, weft floats in the figure
    st=lambda m,lo=.3,hi=.7:smooth(np.repeat(np.repeat(cv2.resize(m,(n*2,n*2),interpolation=cv2.INTER_AREA),2,0),2,1),lo,hi)   # the figure steps from thread to thread
    fs=st(F); gs=st(G,.32,.72)*(1-fs); os_=st(O)*(1-fs)*(1-gs)*(((yy//4)%2==0)*.62+.16)   # the ovals show every other weft
    c=hx('#4f6a4f')*(1+.05*ends+.10*(warpw-.6)-.10*twill)[...,None]; net=hx('#a3a47c')*(1+.05*picks+.10*(weft-.6))[...,None]; fig=hx('#b4b28a')*(1+.045*picks+.12*(weft-.6))[...,None]
    c=c*(1-gs[...,None])+net*gs[...,None]; c=c*(1-os_[...,None])+net*os_[...,None]; c=c*(1-fs[...,None])+fig*fs[...,None]; c=c*(1+.03*fld(W,W,60,60,4))[...,None]; save('lb_tap.jpg',c,94)
    u=np.maximum(np.maximum(fs,gs),os_); h=(fs*1.1+gs*.9+os_*.4)*1.6+warpw*.5*(1-u)+weft*.6*u-.5*twill*(1-u); normal('lb_tap_n.png',blur(h,.6),.5)

def sycamore():
    """figured sycamore, quarter cut and polished: cream, with the ripple that runs across the grain. 2 ft wide, 4 ft high"""
    H,W=1536,768; base=fld(H,W,520,14,1)*.26+fld(H,W,340,2.6,2)*.36; d=fld(H,W,260,50,3)*9; rip=fld(H,W,3.1,40,4)+.5*fld(H,W,6,60,5); amp=smooth(fld(H,W,170,70,6),-1.6,1.9)
    rip=warp(rip,d,0*d); t=.53+.075*base+.050*rip*amp+.018*fld(H,W,240,140,8); pore=smooth(fld(H,W,26,.7,7),1.7,3.4)*.10; t=t-pore
    c=ramp(t,[(.0,'#bca57c'),(.28,'#d2c09a'),(.5,'#ddd0ae'),(.72,'#e8dfc4'),(1.,'#f1ebd6')]); save('lb_syc.jpg',np.rot90(c),93)
    c=ramp(t*.8+.1,[(.0,'#d8cfb8'),(.28,'#e6dfcc'),(.5,'#efeadb'),(.72,'#f5f1e6'),(1.,'#faf8f0')]); save('lb_sycw.jpg',np.rot90(c),92)   # the columns: Beesley, who sat here, remembered them as white
def mahogany():
    """Cuban or Honduras mahogany, French polished: 2 ft wide, 4 ft high, grain upright, ribbon figure and dark pores"""
    H,W=1536,768; d=fld(H,W,260,90,11)*22+fld(H,W,90,40,12)*5; g=fld(H,W,520,7,13)*.6+fld(H,W,330,2.4,14)*.5; g=warp(g,0*d,d); rib=fld(H,W,300,34,15); rip=fld(H,W,7,28,16)*smooth(fld(H,W,130,60,17),-.4,1.6); cloud=fld(H,W,170,110,18)
    t=.5+.12*g+.085*rib+.07*rip+.05*cloud; pore=smooth(warp(fld(H,W,16,.62,19),0*d,d),1.35,2.6); t=t-.26*pore
    c=ramp(t,[(.0,'#2b130c'),(.25,'#472318'),(.45,'#603424'),(.6,'#734330'),(.8,'#8b593f'),(1.,'#a37253')]); save('lb_mahog.jpg',np.rot90(c),93)
def silk():
    """plain silk with its slub, grey green as in the coloured brochure"""
    W=768; yy,xx=np.mgrid[0:W,0:W]; s=fld(W,W,1.0,70,21)*.5+fld(W,W,.8,26,22)*.4; e=fld(W,W,120,.8,23)*.35; t=.5+.055*s+.04*e+.03*fld(W,W,90,90,24); c=ramp(t,[(.0,'#59655c'),(.4,'#87958a'),(.55,'#98a69a'),(1.,'#c2ccbf')]); save('lb_silk.jpg',c,92)
def egg():
    """egg and dart, one foot long (seven eggs) by .22 ft high, as light and shade plus relief"""
    W,H=1792,384; n=7; yy,xx=np.mgrid[0:H,0:W].astype(float); u=((xx/W*n)%1-.5)*2; v=1-yy/H   # v up
    def ball(cx,cy,rx,ry,y=v,x=u): r=((x-cx)/rx)**2+((y-cy)/ry)**2; return np.sqrt(np.clip(1-r,0,1))
    hh=np.zeros((H,W)); eg=ball(0,.60,.52,.46); eg=np.where(v>.86,eg*smooth(1.02-v,.0,.12),eg); r=((u)/.74)**2+((v-.62)/.62)**2; shell=smooth(1-abs(np.sqrt(r)-.93)/.11,0,1)*.62; dart=np.clip(1-abs(abs(u)-1)/(.045+.17*np.clip(v-.1,0,1)),0,1)*smooth(v,.1,.2)*.7
    hh=np.maximum.reduce([eg,shell,dart*.9]); hh=np.maximum(hh,smooth(v,.90,.97)*.75); hh=np.maximum(hh,smooth(.06-v,0,.05)*.55); hh=blur(hh,1.6); ao=np.clip(1-(blur(hh,16)-hh)*1.15,.42,1.08); ao=ao*.8+.2*np.clip(1-(blur(hh,5)-hh)*2,.4,1.1)
    c=hx('#e0d2ab')*(ao*(1+.015*fld(H,W,3,90,31)))[...,None]*np.stack([np.ones_like(ao),.5+.5*ao**.12,.25+.75*ao**.3],-1); save('lb_egg.jpg',c,93); normal('lb_egg_n.png',hh,13.)
def orn():
    """carvings as height maps for relief(): 'crest' the basket with laurel sprays over each window, 'swag' the swags over the doors, 'scroll' the volute beside the crest"""
    from math import cos,sin,pi
    def leaf(im,x,y,deg,l,w,h=.8):   # a carved laurel leaf with a midrib
        q=np.radians(deg); r=int(l*1.3); X0,X1,Y0,Y1=max(int(x-r),0),min(int(x+r),im.shape[1]),max(int(y-r),0),min(int(y+r),im.shape[0]); yy,xx=np.mgrid[Y0:Y1,X0:X1]; a=(xx-x)*cos(q)-(yy-y)*sin(q); b=(xx-x)*sin(q)+(yy-y)*cos(q); t=np.clip(a/l,0,1); wd=w*np.sin(np.pi*t**.8)+1e-6; s=np.clip(1-abs(b)/wd,0,1); z=np.sqrt(s)*(1-.35*np.exp(-(b/(w*.12))**2))*h*(a>0)*(a<l); im[Y0:Y1,X0:X1]=np.maximum(im[Y0:Y1,X0:X1],z)
    def crom_(p,k=12):
        o=[]; p=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]
        for i in range(len(p)-3):
            a,b,c,d=p[i:i+4]; o+=[tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)) for t in np.arange(k)/k]
        return o
    def blob(im,x,y,rx,ry,h): yy,xx=np.mgrid[0:im.shape[0],0:im.shape[1]]; im[:]=np.maximum(im,h*np.sqrt(np.clip(1-((xx-x)/rx)**2-((yy-y)/ry)**2,0,1)))
    def stroke(im,P,w,h):
        m=np.full(im.shape,255,'u1'); cv2.polylines(m,[np.array(P,'i4').reshape(-1,1,2)],False,0,1); d=cv2.distanceTransform(m,cv2.DIST_L2,5); im[:]=np.maximum(im,h*np.sqrt(np.clip(1-(d/w)**2,0,1)))
    rng=np.random.default_rng(5)
    # crest 1024 x 340
    im=np.zeros((340,1024))
    for s in(-1,1):
        P=[(512+s*(20+t*440),232-95*sin(t*2.2)+t*t*120) for t in np.linspace(0,1,30)]; stroke(im,P,6,.45)
        for i,(x,y) in enumerate(P[2:]):
            d=np.degrees(np.arctan2(-(P[i+2][1]-P[i+1][1]),P[i+2][0]-P[i+1][0]))
            for sd in(-1,1): leaf(im,x,y,d+sd*(38+rng.uniform(-8,8)),44+rng.uniform(-6,10)-i*.5,12,.62+.2*rng.uniform())
            if i%4==1: blob(im,x+rng.uniform(-6,6),y+22*(-1)**i,8,8,.75)
        P=[(512+s*(26+t*135),150-105*t+58*t*t*t) for t in np.linspace(0,1,14)]; stroke(im,P,5,.45)
        for i,(x,y) in enumerate(P[1:]):
            d=np.degrees(np.arctan2(-(P[i+1][1]-P[i][1]),P[i+1][0]-P[i][0]))
            for sd in(-1,1): leaf(im,x,y,d+sd*(48+rng.uniform(-10,10)),34+rng.uniform(-6,8),11,.72)
        for i in range(5): leaf(im,512+s*30,250,(180 if s<0 else 0)+s*(-12+i*16),70+i*4,14,.8)
    b=np.zeros_like(im); yy,xx=np.mgrid[0:340,0:1024]; t=np.clip((yy-100)/170,0,1); w=78*np.sqrt(np.clip(1-(t*.92)**2.2,0,1)); body=np.sqrt(np.clip(1-((xx-512)/np.maximum(w,1))**2,0,1))*(yy>100)*(yy<268); weave=.88+.12*np.sin((xx+yy)*.33)*np.sin((xx-yy)*.33); b=np.maximum(b,body*weave); im=np.maximum(im,b)
    blob(im,512,99,86,11,1.); blob(im,512,276,40,12,.9)
    for k in range(11): blob(im,512+rng.uniform(-58,58),84+rng.uniform(-22,8),17,16,.9+.1*rng.uniform())
    crest=im
    # swag 1400 x 300: three swags of husks hung from rosettes
    im=np.zeros((300,1400))
    for k in range(3):
        x0=70+k*420; P=[(x0+t*420,70+150*(1-(2*t-1)**2)) for t in np.linspace(0,1,40)]
        for i,(x,y) in enumerate(P):
            r=5+9*sin(pi*i/39); blob(im,x,y,r,r*.9,.5); d=np.degrees(np.arctan2(-(P[min(i+1,39)][1]-P[max(i-1,0)][1]),420/39*2)); L=26+14*sin(pi*i/39); leaf(im,x,y,d+34,L,9,.9); leaf(im,x,y,d-34,L,9,.9)
        P2=[(x0,85+t*150) for t in np.linspace(0,1,8)]
    for k in range(4):
        x0=70+k*420; blob(im,x0,62,34,34,.7)
        for a in range(8): leaf(im,x0,62,a*45,38,13,1.)
        blob(im,x0,62,9,9,1.1)
        for i in range(6): leaf(im,x0,100+i*24,-60,30,10,.8); leaf(im,x0,100+i*24,-120,30,10,.8)
    swag=im
    # scroll 460 x 300: the volute that ends the frieze moulding beside the crest
    im=np.zeros((300,460)); th=np.linspace(0,5.4*pi/2*1.25,150); P=[(370-(66-5.6*q)*cos(q+pi*.5),88-(66-5.6*q)*sin(q+pi*.5)) for q in th]; stroke(im,P,11,.9); blob(im,370,88,17,17,1.)
    P=[(370,22),(330,40),(296,90),(262,150),(215,182),(150,190),(95,176),(70,150),(84,128),(108,132)]; q=np.array(P,float); from numpy import interp; P=crom_(q); stroke(im,P,12,.8)
    for i in range(4): leaf(im,232-i*30,176+i*3,200+i*6,74,16,.75)
    scroll=im
    np.savez_compressed(T+'lb_orn.npz',crest=blur(crest,1.2).astype('f4'),swag=blur(swag,1.2).astype('f4'),scroll=blur(scroll,1.2).astype('f4')); print('lb_orn.npz')
def fringe():
    """silk fringe for the pelmets: a woven heading with twisted cords hanging from it, half a foot long by .1 ft"""
    W,H=1024,256; im=np.zeros((H,W,4)); yy,xx=np.mgrid[0:H,0:W].astype(float); n=26; p=W/n; ph=(xx/p)%1; k=np.floor(xx/p).astype(int); rng=np.random.default_rng(6); L=rng.uniform(.93,1.,n)[k%n]; two=((k%2)==0)
    tw=.5+.5*np.sin(2*np.pi*(yy/15+ph*1.1)); half=.34+.10*smooth(yy/H,.72,.92); a=(abs(ph-.5)<half)&(yy/H<L); sh=np.sqrt(np.clip(1-((ph-.5)/half)**2,0,1)); c=np.where(two[...,None],hx('#8b9a8d'),hx('#c9c39f'))*(.45+.4*sh+.3*tw*sh)[...,None]
    head=yy<44; hc=hx('#a5ae9c')*(.62+.45*(.5+.5*np.sin(2*np.pi*(xx/16+np.floor(yy/11)*.5))))[...,None]; c=np.where(head[...,None],hc,c); a=a|head; im[...,:3]=c; im[...,3]=a; cv2.imwrite(T+'lb_fringe.png',(np.clip(im[...,[2,1,0,3]],0,1)*255+.5).astype('u1')); print('lb_fringe.png')
def rinc():
    """running scroll of acanthus for the friezes over the doors, as a height map"""
    from math import cos,sin,pi
    H,W=300,1500; im=np.zeros((H,W)); Yg,Xg=np.mgrid[0:H,0:W]
    def stroke(P,w,h):
        m=np.full((H,W),255,'u1'); cv2.polylines(m,[np.array(P,'i4').reshape(-1,1,2)],False,0,1); d=cv2.distanceTransform(m,cv2.DIST_L2,5); im[:]=np.maximum(im,h*np.sqrt(np.clip(1-(d/w)**2,0,1)))
    def leaf(x,y,deg,l,w,h=.8,curl=0.):
        q=np.radians(deg); a=(Xg-x)*cos(q)-(Yg-y)*sin(q); b=(Xg-x)*sin(q)+(Yg-y)*cos(q); b=b-curl*(a/l)**2*l; t=np.clip(a/l,0,1); wd=w*np.sin(np.pi*t**.7)*(1+.18*np.sin(t*24))+1e-6; z=np.sqrt(np.clip(1-abs(b)/wd,0,1))*(1-.4*np.exp(-(b/(w*.11))**2))*h*(a>0)*(a<l); im[:]=np.maximum(im,z)
    def blob(x,y,r,h): im[:]=np.maximum(im,h*np.sqrt(np.clip(1-((Xg-x)**2+(Yg-y)**2)/r**2,0,1)))
    for s in(-1,1):
        stem=[(750+s*(36+672*t),150-66*sin(2*pi*t*1.0)*(1-.12*t)) for t in np.linspace(0,1,90)]; stroke(stem,9,.62)
        for k,(t0,up) in enumerate(((.05,1),(.53,-1))):   # a tendril curls into each bend and ends in a flower
            cx=750+s*(36+672*(t0+.215)); cy=150+up*22; R0=70; th=np.linspace(-.15*pi,3.3*pi,120); P=[(cx-s*(R0*(1-.215*(t+.47)/pi))*cos(t),cy+up*(R0*(1-.215*(t+.47)/pi))*sin(t)) for t in th]; stroke(P,7.5,.6)
            fx,fy=cx+s*3,cy+up*3
            for a in range(7): leaf(fx,fy,a*360/7+10,33,14,.95)
            blob(fx,fy,10,1.1)
            for i in range(6,62,13):
                x,y=P[i]; dx,dy=P[i+1][0]-x,P[i+1][1]-y; d=np.degrees(np.arctan2(-dy,dx)); leaf(x,y,d+up*s*46,46-i*.2,14,.78,.15*up*s)
        for i in range(4,86,9):
            x,y=stem[i]; dx,dy=stem[i+1][0]-x,stem[i+1][1]-y; d=np.degrees(np.arctan2(-dy,dx)); sd=1 if (i//9)%2 else -1; leaf(x,y,d+sd*40,64,17,.8,-.12*sd); leaf(x,y,d-sd*30,44,13,.7,.12*sd)
        for i in range(3): leaf(750+s*20,150,(0 if s>0 else 180)+s*(-40+i*40),58,17,.9)
    blob(750,150,30,1.); [leaf(750,150,a*45+22,52,17,.95) for a in range(8)]; blob(750,150,12,1.15)
    np.savez_compressed(T+'lb_rinc.npz',rinc=blur(im,1.3).astype('f4')); print('lb_rinc.npz')
def books():
    """forty eight bindings side by side, cloth and leather, for the shelves"""
    W,H=2048,512; im=np.zeros((H,W,3)); rng=np.random.default_rng(12); C=['#5b1f1c','#263b2c','#26304a','#6b4a2a','#7c5b36','#40291d','#1f1e22','#7a2d22','#4a5236','#6f6a58','#3a2740','#84663c']; n=48; w=W/n; font=cv2.FONT_HERSHEY_TRIPLEX
    for i in range(n):
        a,b=int(i*w),int((i+1)*w); c=hx(C[rng.integers(len(C))]); c=(c.mean()*.34+c*.66)*rng.uniform(.8,1.12); x=np.linspace(-1,1,b-a); sh=.55+.5*np.sqrt(np.clip(1-x*x*.92,0,1)); p=np.ones((H,b-a,3))*c*sh[None,:,None]; p*=(1+.05*np.random.default_rng(i).normal(size=(H,b-a)))[...,None]; gold=hx('#a8813c')*sh[None,:,None]; k=rng.integers(4)
        for y in([.08,.22,.38,.62,.8,.93] if k==0 else [.1,.14,.86,.9] if k==1 else [.07,.3,.92] if k==2 else [.12,.88]): y=int(y*H); p[y:y+4]=gold; 
        if k in(0,2): y0,y1=int(.24*H),int(.37*H); p[y0:y1]=hx('#2a1512' if rng.random()<.5 else '#1c2a22')*sh[None,:,None]
        for r in range(3): y=int((.265+.035*r)*H) if k in(0,2) else int((.3+.04*r)*H); l=int((b-a)*rng.uniform(.4,.75)); o=((b-a)-l)//2; q=p[y:y+7,o:o+l]; m=(np.random.default_rng(i*7+r).random((1,l))>.3)[...,None]; q[:]=q*(1-m)+gold[:,o:o+l]*m
        im[:,a:b]=p; im[:,a:a+1]*=.35
    save('lb_books.jpg',im,92)
if __name__=='__main__':
    w=sys.argv[1].split(',') if len(sys.argv)>1 else 'carpet tap sycamore mahogany silk egg orn fringe rinc books'.split()
    for n in w: globals()[n]()
    import json,glob; AV={}
    for f in sorted(glob.glob(T+'lb_*.jpg'))+[T+'lb_fringe.png']:   # average colour of each sheet, linear, for the room's light
        a=cv2.imread(f,cv2.IMREAD_UNCHANGED)/255.; m=a[...,3]>.5 if a.shape[2]==4 else np.ones(a.shape[:2],bool); q=a[...,2::-1][m]; AV[os.path.basename(f)]=[round(float(v),4) for v in np.where(q<.04045,q/12.92,((q+.055)/1.055)**2.4).mean(0)]
    json.dump(AV,open(T+'lb_avg.json','w')); print(AV)
