"""Textures of the second class dining saloon (D Deck). Run in blender/:  <geovenv python> tex_dining2.py [oak,mahog,chair,carve,floor,ceil,hide,ware,linen]
Drawn from scratch. Shapes follow Bedford Lemere's photograph of Olympic's room (NMM G10775, flattened with the solved camera) and Fig. 114 of The Shipbuilder, June 1911. Nothing is copied from a picture."""
import numpy as np,cv2,sys,json,math,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None; want=lambda n:not ONLY or n in ONLY; pi=math.pi
def per(shape,sx,sy,seed,ang=0.):
    """tileable noise, sx px long and sy px wide, turned by ang"""
    n=np.random.default_rng(seed).standard_normal(shape).astype('f4'); fy=np.fft.fftfreq(shape[0])[:,None]; fx=np.fft.rfftfreq(shape[1])[None]; a=math.radians(ang); u=fx*math.cos(a)+fy*math.sin(a); v=-fx*math.sin(a)+fy*math.cos(a); o=np.fft.irfft2(np.fft.rfft2(n)*np.exp(-2*pi**2*((u*sx)**2+(v*sy)**2)),shape); return ((o-o.mean())/o.std()).astype('f4')
def save(n,rgb,q=93): cv2.imwrite(T+n,np.clip(rgb[...,::-1],0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,q]); print(n,rgb.shape,'mean',rgb.reshape(-1,3).mean(0).round())
def nrm(n,H,ppf,k=1.,wrap=True):
    """normal map from heights in feet"""
    d=(lambda a,ax:(np.roll(a,-1,ax)-np.roll(a,1,ax))/2) if wrap else (lambda a,ax:np.gradient(a,axis=ax)); gx,gy=d(H,1)*ppf*k,d(H,0)*ppf*k; N=np.stack([-gx,gy,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); cv2.imwrite(T+n,np.clip((N*.5+.5)*255+.5,0,255).astype('u1')[...,::-1]); print(n)
def oak(h,w,ppf,seed=1,col=(158,114,67),ray=1.):
    """quarter-sawn oak, the grain along x: straight lines of the yearly rings, fine dark pores, and the bright flakes of the silver grain lying a little across"""
    k=ppf/512.; g=.6*per((h,w),900*k,13*k,seed)+.5*per((h,w),700*k,4.5*k,seed+1)+.35*per((h,w),240*k,1.4*k,seed+2); tone=per((h,w),420*k,110*k,seed+3)
    f=per((h,w),19*k,2.5*k,seed+4,16)+.75*per((h,w),10*k,1.8*k,seed+5,-12)+1.0*per((h,w),260*k,60*k,seed+6); fl=np.clip((f-1.75)/.7,0,1)*ray; p=np.clip((per((h,w),30*k,1.0*k,seed+7)-1.55)/.9,0,1); p2=np.clip((per((h,w),12*k,.8*k,seed+8)-1.9)/.8,0,1)
    v=1+.040*g+.045*tone; c=np.array(col,'f4')[None,None]*v[...,None]; c*=1+fl[...,None]*np.array((.10,.12,.15)); c*=1-(.30*p+.22*p2)[...,None]*np.array((.8,1.,1.1)); return c,-(p+.7*p2)*.0011+fl*.0004
def mahog(h,w,ppf,seed=11,col=(101,49,27)):
    """polished mahogany, the grain along x: long quiet stripes, short dark pores, a faint ripple across"""
    k=ppf/512.; g=.7*per((h,w),900*k,26*k,seed)+.45*per((h,w),500*k,7*k,seed+1)+.25*per((h,w),200*k,1.6*k,seed+2); rip=per((h,w),16*k,90*k,seed+3,7)*np.clip(per((h,w),300*k,120*k,seed+4),0,1.5); p=np.clip((per((h,w),17*k,.95*k,seed+5)-1.75)/.9,0,1); v=1+.085*g+.045*rip; c=np.array(col,'f4')[None,None]*(v[...,None]**np.array((1.,1.25,1.4))); return c*(1-.42*p)[...,None],-p*.0008
def crom(P,k=8):
    P=np.asarray(P,float); n=len(P); o=[]
    for i in range(n-1):
        a,b,c,d=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]; o+=[.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3) for t in np.arange(k)/k]
    return np.array(o+[P[-1]])
class Carver:
    """a relief drawn stroke by stroke, like gouge cuts. Places in feet from the lower left corner of the motif"""
    def __init__(s,h,w,ppf): s.H=np.zeros((h,w),'f4'); s.k=ppf; s.o=(0.,0.); s.wrap=False
    def at(s,x,y): s.o=(x,y); return s   # px of the lower left corner
    def px(s,P): P=np.asarray(P,float); return np.stack([s.o[0]+P[...,0]*s.k,s.o[1]-P[...,1]*s.k],-1)
    def stroke(s,P,W,h=.03,crease=0.,over=True,flat=0.,smooth=8,cut=False):
        """P: places, W: half widths (feet) at those places. A rounded ridge, with a groove along the middle if crease>0; over: lies on top of what is there, with a dark line round it; cut: sunk instead of raised"""
        P=np.asarray(P,float); W=np.asarray(W,float); W=np.full(len(P),float(W)) if W.ndim==0 else W; Q=crom(P,smooth) if smooth and len(P)>2 else P; w_=np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(W)),W)*s.k; Q=s.px(Q); m=w_.max()*1.5+3; h_,wd=s.H.shape
        x0,x1=int(max(0,Q[:,0].min()-m)),int(min(wd,Q[:,0].max()+m)); y0,y1=int(max(0,Q[:,1].min()-m)),int(min(h_,Q[:,1].max()+m))
        if x1<=x0 or y1<=y0: return s
        yy,xx=np.mgrid[y0:y1,x0:x1].astype('f4'); R=np.full(xx.shape,9.,'f4')
        for a,b,wa,wb in zip(Q[:-1],Q[1:],w_[:-1],w_[1:]):
            q=m+2; i0,i1=int(max(x0,min(a[0],b[0])-q)),int(min(x1,max(a[0],b[0])+q)); j0,j1=int(max(y0,min(a[1],b[1])-q)),int(min(y1,max(a[1],b[1])+q))
            if i1<=i0 or j1<=j0: continue
            X=xx[j0-y0:j1-y0,i0-x0:i1-x0]; Y=yy[j0-y0:j1-y0,i0-x0:i1-x0]; d=b-a; L=float(d@d)+1e-9; t=np.clip(((X-a[0])*d[0]+(Y-a[1])*d[1])/L,0,1); r=np.hypot(X-a[0]-t*d[0],Y-a[1]-t*d[1])/np.maximum(wa+(wb-wa)*t,.35); R[j0-y0:j1-y0,i0-x0:i1-x0]=np.minimum(R[j0-y0:j1-y0,i0-x0:i1-x0],r)
        z=h*np.clip(1-np.maximum((R-flat)/(1-flat),0)**2,0,1)**.55
        if crease: z=z-crease*np.exp(-(R/.20)**2)*(R<1)
        w=s.H[y0:y1,x0:x1]
        if cut: w[:]=np.where(R<1,np.minimum(w,-z),w)
        elif over: g=np.clip((R-1)/.38,0,1); w[:]=np.where(R<1,np.maximum(z,w*.35),np.where(R<1.38,np.minimum(w,w*(.35+.65*g)),w))
        else: w[:]=np.maximum(w,z)
        return s
    def leaf(s,a,b,bend=0.,w=.03,h=.03,crease=.010,tip=.25,over=True):
        """a leaf from a to b, bowed sideways by bend, widest before the middle. tip>=.7: a lobe that grows wider to a round end"""
        a,b=np.array(a,float),np.array(b,float); d=b-a; n=np.array((-d[1],d[0])); L=np.hypot(*d); e=1-w*.9/L if tip>=.7 else 1.; P=[a+d*t*e+n*bend*4*t*(1-t) for t in np.linspace(0,1,7)]; T=np.linspace(0,1,9); return s.stroke(P,[w*(.22+.78*t**.8) for t in T] if tip>=.7 else [w*max(.10,math.sin(pi*(.10+.88*t)**.80)**.85) for t in T],h,crease,over)
    def spiral(s,c,r,turns=1.6,w=.022,h=.03,a0=0.,d=1,end=.28,crease=.006,eye=True):
        T=np.linspace(0,1,int(14*turns)+4); P=[(c[0]+r*(1-(1-end)*t)*math.cos(a0+d*2*pi*turns*t),c[1]+r*(1-(1-end)*t)*math.sin(a0+d*2*pi*turns*t)) for t in T]; s.stroke(P,w*(1-.55*np.linspace(0,1,8)),h,crease,smooth=0); return s.ball(c,r*end*.95,h*1.25) if eye else s
    def ball(s,c,r,h=.03,ry=None,flat=0.):
        ry=ry or r; x,y=s.px(c); rx,ry=r*s.k,ry*s.k; x0,x1,y0,y1=[int(v) for v in(max(0,x-rx*1.4-2),min(s.H.shape[1],x+rx*1.4+3),max(0,y-ry*1.4-2),min(s.H.shape[0],y+ry*1.4+3))]
        if x1<=x0 or y1<=y0: return s
        yy,xx=np.mgrid[y0:y1,x0:x1]; R=np.hypot((xx-x)/rx,(yy-y)/ry); z=h*np.clip(1-np.maximum((R-flat)/(1-flat),0)**2,0,1)**.5; w=s.H[y0:y1,x0:x1]; w[:]=np.where(R<1,np.maximum(z,w*.4),np.where(R<1.3,w*np.clip((R-1)/.3,.4,1),w)); return s
    def flower(s,c,r,n=6,h=.03,a0=.3):
        """a rose: heart-shaped petals round a button"""
        x,y=s.px(c); q=r*s.k; x0,x1,y0,y1=[int(v) for v in(max(0,x-q*1.3-2),min(s.H.shape[1],x+q*1.3+3),max(0,y-q*1.3-2),min(s.H.shape[0],y+q*1.3+3))]
        if x1<=x0 or y1<=y0: return s
        yy,xx=np.mgrid[y0:y1,x0:x1]; R=np.hypot(xx-x,yy-y)/q; t=np.arctan2(y-yy,xx-x)-a0; k=np.abs(np.cos(n*t/2)); e=.70+.30*k**.55-.10*np.exp(-((1-k)/.02)**2)*0; m=np.exp(-((k-1)/.035)**2); E=e-.05*m; f=np.clip(R/E,0,1); z=h*(.30+.70*np.sin(pi*np.clip(f*.92+.06,0,1))**.7)*(.35+.65*k**.5)-h*.30*m*(f>.35); w=s.H[y0:y1,x0:x1]; w[:]=np.where(R<E,np.maximum(z,w*.3),np.where(R<E*1.22,w*np.clip((R/E-1)/.22,.4,1),w)); return s.ball(c,r*.27,h*1.15)
    def acan(s,a,b,w=.10,h=.035,n=4,curl=1.):
        """acanthus: a mid rib with pairs of lobes that curl outwards"""
        a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d); u=d/L; m=np.array((-u[1],u[0]))
        for i in range(n):
            t=.08+.80*i/n; k=math.sin(pi*(.30+.55*t)); p=a+d*t
            for q in(-1,1): e=p+u*L*(.30-.05*i/n)+m*q*w*k; s.stroke([p,p+u*L*.13+m*q*w*k*.45,e,e+m*q*w*.10-u*L*.045*curl],[w*.05,w*.20,w*.19,w*.09],h*(.75+.25*t),.006)
        return s.stroke([a,a+d*.5,b],[w*.16,w*.15,w*.12],h,.004).ball(b,w*.17,h*1.1)
def oakcarve(H,ppf,base,k=1.):
    """colour of a carving: polish on the high places, brown wax left in the deep ones"""
    b=cv2.GaussianBlur(H,(0,0),ppf*.020); b2=cv2.GaussianBlur(H,(0,0),ppf*.006); cav=np.clip((b-H)/.016,0,1)*.62+np.clip((b2-H)/.006,0,1)*.30; hi=np.clip((H-b)/.020,0,1); return base*(1-np.clip(cav*k,0,.78))[...,None]**np.array((.92,1.08,1.2))*(1+.13*hi)[...,None]
def look(n,H,rgb,ppf):   # a quick lit picture, for the eye only
    gx,gy=np.gradient(H,axis=1)*ppf,np.gradient(H,axis=0)*ppf; N=np.stack([-gx,gy,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); L=np.array((-.45,.62,.64)); s=np.clip(N@L,0,1); q=np.clip((N@np.array((-.25,.36,.90))),0,1)**40; cv2.imwrite(n,np.clip(rgb*(.35+.95*s)[...,None]+130*q[...,None],0,255)[...,::-1].astype('u1'),[1,90])
AV={}; LOOK=os.environ.get('LOOK','out/')
if want('oak'):
    c,h=oak(1024,2048,512.); c=c*1.06; save('ds_oak.jpg',c); nrm('ds_oak_n.png',h,512.,.9); AV['oak']=c.reshape(-1,3).mean(0).tolist()
if want('mahog'):
    c,h=mahog(1024,1024,512.); c=c*np.array((1.17,1.2,1.2)); save('ds_mahog.jpg',c); AV['mahog']=c.reshape(-1,3).mean(0).tolist()
# ---------------- the carved side of the chair back: half of it, unrolled. Lines traced from the nearest chair in the photograph after unrolling it on the shape of the model
if want('chair'):
    K=1024/1.55; Hh=int(1.45*K)//4*4; C=Carver(Hh,1024,K); C.at(0,Hh); f=lambda P:[((x-706)/726.,2.95-y/726.-1.50) for x,y in P]; px=lambda W:np.array(W,float)/726.; S=lambda P,W,h=.026,cr=.007:C.stroke(f(P),px(W),h,cr)
    S([(706,560),(760,552),(812,552),(845,578),(838,640),(817,720),(806,800),(803,915),(803,1050)],21,.012,0)                         # flat strap round the two openings
    C.stroke(f([(700,545),(700,380),(700,140),(700,-20)]),px([9,8,6,4]),.013,0)                                                        # ridge up the middle
    S([(808,300),(824,262),(856,244),(890,233),(916,206),(911,171),(886,157),(865,172),(868,196),(884,201)],[5,9,11,11,10,9,6]); C.ball(f([(882,186)])[0],.013,.030)
    S([(792,300),(797,240),(830,182),(880,132),(913,86),(916,38),(901,-6)],[7,13,16,15,12,8,5]); S([(780,300),(777,240),(796,180),(831,124),(849,78),(843,32),(836,-8)],[7,13,16,14,11,7,5]); S([(768,300),(752,250),(747,200),(761,140),(777,90),(774,48),(756,29),(741,46),(751,63)],[7,12,14,13,11,9,6,5])
    S([(838,325),(862,300),(890,302),(909,330),(919,365),(938,388),(953,380)],[4,14,16,14,10,7,4]); S([(806,320),(785,300),(755,300),(732,325),(722,365),(712,388)],[4,14,16,14,9,4])
    S([(925,514),(902,452),(873,392),(838,350),(800,341),(771,362),(767,390),(785,403),(797,391)],[3,9,16,20,20,16,11,6],.030); S([(906,482),(868,441),(836,406),(812,374)],[3,6,6,3],.034,0); S([(914,492),(882,432),(851,396)],[3,5,3],.034,0)
    S([(925,514),(890,479),(845,451),(795,440),(754,449),(734,479),(737,510),(725,523)],[3,10,17,19,17,12,7,4],.031)
    S([(1012,505),(1004,445),(985,410),(960,404),(943,426),(951,457),(973,463),(983,444)],[7,12,13,12,10,8,5],.031); C.ball(f([(967,438)])[0],.014,.034)
    S([(952,558),(915,590),(890,640),(870,690),(843,722),(838,742)],[4,9,10,8,7,3],.024); S([(940,583),(924,630),(913,680),(915,712)],[3,7,8,10],.026); S([(906,735),(878,765),(856,786),(850,820),(838,848)],[9,12,8,6,3],.024); S([(862,800),(890,806),(912,832),(906,870),(886,912),(878,960)],[3,7,9,8,6,3],.024); S([(892,925),(912,955),(916,995),(900,1025)],[3,6,6,3],.02)
    S([(866,508),(882,533),(914,521),(950,541)],[13,15,8,6],.028)
    g=lambda P,W,h=.022:C.stroke([(x,z-1.50) for x,z in P],W,h,.005)                                                                    # the long stems that run out along the arms
    g([(.335,2.205),(.42,2.178),(.52,2.185),(.63,2.235),(.76,2.255),(.90,2.235),(1.05,2.215),(1.20,2.235),(1.33,2.265),(1.43,2.27)],[.009,.010,.011,.012,.012,.011,.010,.010,.008,.004]); g([(.36,2.215),(.42,2.262),(.52,2.285),(.64,2.262),(.78,2.222),(.92,2.212),(1.07,2.240),(1.22,2.262),(1.38,2.245)],[.005,.010,.011,.011,.010,.010,.010,.009,.004]); g([(.55,2.195),(.70,2.197),(.86,2.255),(1.02,2.262),(1.17,2.205),(1.32,2.225)],[.004,.008,.009,.009,.008,.004])
    [C.ball((x,z-1.5),.014,.026,.011) for x,z in((.70,2.228),(.985,2.238),(1.13,2.232))]
    c,_=mahog(Hh,1024,K,31); c=oakcarve(C.H,K,c,1.05)*np.array((1.17,1.2,1.2)); save('ds_chair.jpg',c); nrm('ds_chair_n.png',C.H+_,K,.85,False); np.save(T+'ds_chair_h.npy',C.H.astype('f2')); look(LOOK+'l_chair.jpg',np.c_[C.H[:,::-1],C.H],np.concatenate([c[:,::-1],c],1),K); AV['chair']=c.reshape(-1,3).mean(0).tolist()
# ---------------- oak carving, one sheet, 409.6 px to the foot, 5 ft wide. Strips over the whole width repeat
if want('carve'):
    K=409.6; C=Carver(2048,2048,K); H=C.H; yy,xx=np.mgrid[0:2048,0:2048].astype('f4'); C.wrap=True; RC={}
    def reg(n,x,y,w,h): RC[n]=[x/2048,(x+w*K)/2048,1-(y+h*K)/2048,1-y/2048,w,h]; return C.at(x,y+h*K)
    # 1. the frieze under the cornice: round-headed niches, each with a spray of leaves, between narrow notched piers. Ten to five feet
    reg('arch',0,0,5.,.52); U=(xx/K+.25)%.5-.25+0; V=.52-yy/K; b=(yy<.52*K); ins=(np.abs(U)<.135)&(V>.035)&(V<.335)|(np.hypot(U,V-.335)<.135)&(V>=.335); rim=((np.abs(U)<.158)&(V>.018)&(V<.335)|(np.hypot(U,V-.335)<.158)&(V>=.335))&~ins; H[b&ins]=-.034; H[b&rim]=.007
    N=Carver(int(.52*K),int(.27*K)+1,K); N.at(.135*K,.52*K); N.stroke([(0,.045),(0,.44)],[.010,.006],.026,.003)
    for i in range(6): [N.leaf((0,.055+.056*i),(q*(.112 if i<5 else .085),.055+.056*i+.105),q*.10,.019,.027,.006) for q in(-1,1)]
    N.leaf((0,.36),(0,.462),0,.020,.029,.006)
    for i in range(-1,11):
        x0=int(round((i*.5+0-.135)*K)); w=N.H.shape[1]; a,b_=max(0,x0),min(2048,x0+w)
        if b_>a: q=N.H[:,a-x0:b_-x0]; s_=H[0:N.H.shape[0],a:b_]; s_[:]=np.where(q>.0005,-.034+q,s_)
    for i in range(11):
        for q in(-1,1): C.at(0,.52*K).stroke([(i*.5-.25+q*.024,.05),(i*.5-.25+q*.024,.235)],.0145,.020,cut=True,smooth=0)
        C.stroke([(i*.5-.25,.29),(i*.5-.25,.455)],[.006,.016],.026,cut=True,smooth=0)
    # 2. small upright blocks (dentils), seventy to five feet
    reg('dent',0,220,5.,.16); q=(yy>=220)&(yy<220+.16*K); v=.16-(yy-220)/K; u=(xx/K/ (5/70))%1; H[q]=0; H[q&(u>.18)&(u<.82)&(v>.030)&(v<.135)]=.022
    # 3. the band over each window: flat leaves and a pointed drop, then a scroll with two roses
    reg('wleaf',4,304,1.28,.50); C.leaf((.64,.25),(.36,.25),0,.055,.036,0).leaf((.64,.25),(.92,.25),0,.055,.036,0); [C.stroke([(.64-.30,.25),(.64,.25+s_*.085),(.64+.30,.25)],.010,.020,0,smooth=0) for s_ in(-1,1)]; C.ball((.64,.25),.030,.046)
    for q_ in(-1,1):
        C.stroke([(.64+q_*.30,.25),(.64+q_*.60,.25)],[.012,.007],.024,.003,smooth=0)
        for i,(x,L,u_,w_) in enumerate(((.10,.20,.185,.046),(.26,.19,.165,.042),(.41,.16,.130,.036))): [C.leaf((.64+q_*x,.25+s_*(.085 if i==0 else .03)),(.64+q_*(x+L),.25+s_*u_),-q_*s_*.16,w_,.032,.009) for s_ in(-1,1)]
    reg('wroll',540,304,1.28,.50); C.stroke([(1.25,.10),(1.12,.045),(.98,.06),(.88,.13),(.78,.06),(.62,.03),(.44,.035),(.28,.05)],[.008,.014,.016,.016,.018,.018,.016,.012],.024,.005); C.spiral((.34,.255),.205,1.15,.034,.034,-pi/2,-1,.44,.009,False); C.flower((.345,.262),.098,6,.036); C.spiral((1.045,.265),.140,1.15,.026,.032,-.5,1,.42,.008,False); C.flower((1.045,.265),.060,5,.034)
    [C.leaf(a,b,k,w,.030,.007,.4) for a,b,k,w in(((.60,.06),(.74,.24),-.14,.042),((.66,.05),(.86,.33),.10,.042),((.72,.10),(.70,.42),-.12,.040),((.78,.12),(.84,.45),.12,.036),((.58,.12),(.60,.36),.12,.036),((.56,.40),(.74,.46),.12,.026),((.16,.42),(.03,.30),.14,.032),((.12,.12),(.03,.05),-.1,.028),((1.18,.40),(1.26,.30),-.1,.026),((.90,.46),(1.02,.44),.1,.022))]; [C.ball((x,y),.022,.034) for x,y in((.64,.20),(.79,.28),(.69,.31))]
    # 4. strapwork shield over a pair of columns, scroll console over a single one, leaf under the sill, leaf block over the pillars
    reg('shield',1084,304,.75,.50); [C.spiral((.375+a*.285,.25+b*.165),.062,1.3,.020,.030,(pi/2 if b>0 else -pi/2),(a*b)*-1,.3,.005) for a in(-1,1) for b in(-1,1)]; [C.stroke([(.375+a*.225,.25-.165),(.375+a*.255,.25-.06),(.375+a*.255,.25+.06),(.375+a*.225,.25+.165)],.018,.026,.004) for a in(-1,1)]; [C.stroke([(.375-.24,.25+b*.225),(.375-.10,.25+b*.185),(.375,.25+b*.200),(.375+.10,.25+b*.185),(.375+.24,.25+b*.225)],[.010,.018,.024,.018,.010],.026,.004) for b in(-1,1)]; C.ball((.375,.25),.185,.020,.115,.86); C.ball((.375,.25),.150,.046,.080); [C.leaf((.375+a*.33,.25),(.375+a*.36,.25+b*.09),0,.018,.024) for a in(-1,1) for b in(-1,1)]
    reg('cons',1400,304,.32,.50); C.spiral((.13,.40),.075,1.4,.022,.034,.0,1,.3); C.stroke([(.205,.40),(.22,.30),(.17,.20),(.13,.13)],[.022,.030,.028,.018],.032,.007); C.spiral((.19,.095),.055,1.2,.017,.030,pi,-1,.3); C.leaf((.10,.30),(.05,.10),.12,.026,.026); C.leaf((.25,.28),(.29,.12),-.1,.022,.026)
    reg('brk',1542,304,.38,.50); C.acan((.19,.02),(.19,.44),.155,.040,4,1.4)
    reg('blk',1708,304,.82,.50); C.acan((.41,.02),(.41,.43),.170,.042,4,1.3); [C.spiral((.41+a*.315,.385),.075,1.35,.024,.036,(pi if a>0 else 0),-a,.3) for a in(-1,1)]; [C.leaf((.41+a*.26,.02),(.41+a*.33,.30),-a*.12,.050,.032,.008) for a in(-1,1)]; [C.leaf((.41+a*.36,.02),(.41+a*.395,.22),-a*.05,.028,.026,.006) for a in(-1,1)]
    # 5. over the doors: a pointed lozenge in a frame between feathered leaves
    def loz(w):
        m=w/2; [C.stroke([(m-.19,.275),(m,.275+s_*.135),(m+.19,.275)],.016,.026,0,smooth=0) for s_ in(-1,1)]; C.stroke([(m-.10,.275),(m+.10,.275)],[.006,.050,.006],.036,0,smooth=0)
        n=int((m-.26)/.125)
        for a in(-1,1):
            C.stroke([(m+a*.20,.275),(m+a*(m-.03),.275)],[.013,.008],.026,.004,smooth=0)
            for i in range(n+1):
                x=m+a*(.215+.125*i); [C.leaf((x,.275),(x+a*.135,.275+s_*.165),-a*s_*.10,.036,.030,.008,.3) for s_ in(-1,1)]
        [C.leaf((m+a*.05,.275+s_*.22),(m+a*.20,.275+s_*.17),a*s_*.05,.024,.024,.005) for a in(-1,1) for s_ in(-1,1)]
    reg('lozw',4,524,1.90,.55); loz(1.90); reg('lozn',794,524,1.35,.55); loz(1.35)
    reg('strap',1356,524,1.66,.55); [C.stroke([(.06,.275),(.24,.275+s_*.17),(.52,.275+s_*.17),(.70,.275),(.83,.275-s_*.10),(.96,.275),(1.14,.275+s_*.17),(1.42,.275+s_*.17),(1.60,.275)],.021,.024,.006) for s_ in(-1,1)]; [C.flower((x,.275),.085,6,.032) for x in(.38,1.28)]; C.ball((.83,.275),.040,.034); [C.leaf((x,.275+s_*.06),(x,.275+s_*.23),0,.024,.024) for x in(.05,.83,1.61) for s_ in(-1,1)]
    # 6. sideboard rail: half circles with a fan of leaves (nulling), six to five feet
    reg('null',0,768,5.,.58)
    for i in range(-1,7):
        c0=((i+.5)*5/6,.045); C.stroke([(c0[0]+.385*math.cos(t),c0[1]+.44*math.sin(t)) for t in np.linspace(0,pi,19)],.024,.030,.007,smooth=0); [C.leaf((c0[0]+.055*math.cos(t),c0[1]+.055*math.sin(t)),(c0[0]+.335*math.cos(t),c0[1]+.385*math.sin(t)),0,.050,.034,.012,.8) for t in np.linspace(.16,pi-.16,7)]; C.ball(c0,.060,.040); x=i*5/6; C.leaf((x,.10),(x,.52),0,.045,.030,.009,.4); [C.leaf((x,.20),(x+q*.085,.50),q*.10,.026,.026,.006) for q in(-1,1)]
    # 7. head of a cupboard panel: a shell in a round arch, leaves in the corners
    reg('cup',4,1030,1.0,.62); C.stroke([(.5+.44*math.cos(t),.05+.44*math.sin(t)) for t in np.linspace(0,pi,25)],.026,.030,.007,smooth=0); [C.leaf((.5+.05*math.cos(t),.06+.05*math.sin(t)),(.5+.375*math.cos(t),.06+.375*math.sin(t)),0,.056,.034,.010,.9) for t in np.linspace(.12,pi-.12,9)]; C.ball((.5,.06),.060,.044); [C.acan((.5+a*.36,.40),(.5+a*.46,.57),.055,.028,3) for a in(-1,1)]; [C.leaf((.5+a*.30,.50),(.5+a*.10,.585),a*.08,.028,.026) for a in(-1,1)]
    # 8. pilaster: a chain of interlaced straps with roses
    reg('pil',430,1030,.40,2.40); 
    for s_ in(-1,1): C.stroke([(.20+s_*.125*math.sin(2*pi*(y-.05)/.92),y) for y in np.linspace(.05,2.35,60)],.020,.026,.006,smooth=0)
    [C.flower((.20,.05+.23+.46*i),.070,6,.034) for i in range(5)]; [C.ball((.20,.05+.46*i),.026,.036) for i in range(6)]; [C.leaf((.20+a*.15,.05+.46*i+b*.02),(.20+a*.165,.05+.46*i+b*.13),0,.020,.024) for i in range(6) for a in(-1,1) for b in(-1,1)]
    # 9. a long carved field with a shield in the middle and scrolls to both sides (over the mirrors), and one for the piano
    def field(w,h,r):
        m=w/2; y=h*.5; C.ball((m,y),.17,.022,h*.36,.85); C.ball((m,y),.13,.046,h*.26); [C.spiral((m+a*.21,y+b*h*.30),.050,1.2,.017,.028,(pi/2 if b>0 else -pi/2),-a*b,.3,.004) for a in(-1,1) for b in(-1,1)]
        for a in(-1,1):
            n=int((m-.28)/(2.05*r)); x=m+a*.26; side=1
            for i in range(n):
                cx=m+a*(.30+r+(2.05*r)*i); C.spiral((cx,y+side*h*.02),r*.92,1.2,.030,.032,(pi if a>0 else 0)+(0 if side>0 else 0),side*-a,.42,.008,False); C.flower((cx,y+side*h*.02),r*.42,6,.034); [C.leaf((cx+a*r*q1,y-side*h*q2),(cx+a*r*q3,y-side*h*q4),a*side*b_,w_,.028,.007,.4) for q1,q2,q3,q4,b_,w_ in((-.9,.30,-.25,.44,.14,.030),(-.2,.42,.55,.40,-.12,.030),(.75,.30,1.15,.02,.14,.032),(.6,-.36,1.1,-.42,-.1,.026))]; side=-side
            ex=m+a*(.30+2.05*r*n+.02); (C.leaf((ex,y),(m+a*(m-.03),y+h*.16),-a*.10,.034,.028),C.leaf((ex,y),(m+a*(m-.03),y-h*.16),a*.10,.034,.028)) if m-.03>.30+2.05*r*n+.06 else None
    reg('tymp',612,1030,3.0,.60); field(3.0,.60,.255); reg('pian',612,1290,2.0,.90); field(2.0,.90,.34)
    reg('rose',1450,1290,.60,.60); C.ball((.30,.30),.285,.018,None,.90); C.flower((.30,.30),.235,8,.036); C.flower((.30,.30),.115,8,.046)
    reg('swag',1710,1290,.80,.60); C.stroke([(.08,.50),(.22,.26),(.40,.17),(.58,.26),(.72,.50)],[.02,.05,.075,.05,.02],.030,0); r_=np.random.default_rng(5); [C.ball((.08+.64*t+r_.uniform(-.012,.012),.50-.33*math.sin(pi*t)+r_.uniform(-.035,.035)),r_.uniform(.018,.032),.050) for t in np.linspace(.04,.96,34)]; [C.leaf((x,.50),(x+q*.05,.32),0,.024,.030) for x in(.08,.72) for q in(-1,1)]
    H+=per(H.shape,3,1.2,77)*.00035; c,h=oak(2048,2048,K,41,(156,112,65),.6); c=np.clip(oakcarve(H,K,c)*1.08,0,255); save('ds_carve.jpg',c); nrm('ds_carve_n.png',H+h,K,.9); np.save(T+'ds_carve_h.npy',H[::2,::2].astype('f2')); json.dump(RC,open(T+'ds_carve.json','w')); look(LOOK+'l_carve.jpg',H[::2,::2],c[::2,::2],K/2); AV['carve']=c.reshape(-1,3).mean(0).tolist()
# ---------------- linoleum tiles one foot square, laid cornerwise; light and dark change places from tile to tile. Every line measured on the flattened floor of the photograph
if want('floor'):
    n=4; W=2048; L=n*math.sqrt(2.); K=W/L; q=(np.arange(W*2)+.5)/(2*K); x,y=np.meshgrid(q,q); a=(x+y)/math.sqrt(2.); b=(x-y)/math.sqrt(2.); ia,ib=np.floor(a+.5),np.floor(b+.5); a-=ia; b-=ib; dark=((ia+ib).astype(int)%2).astype(bool); A,B=np.abs(a),np.abs(b); M,m_=np.maximum(A,B),np.minimum(A,B); w1,w2,nk=.093,.094,.040; sx,sy=(a+b)/math.sqrt(2.),(a-b)/math.sqrt(2.); Q=np.maximum(np.abs(sx),np.abs(sy))   # Q: the little square stands square to the ship
    strap=(M>.5-w1)|((Q>.123)&(Q<.217))|((m_<w2/2)&(Q>=.217)); strap|=(M>.5-w1-nk)&(m_>.5-w1-nk)|(M>.5-w1-nk)&(m_<w2/2+nk); s=strap^dark; s=cv2.resize(s.astype('f4'),(W,W),interpolation=cv2.INTER_AREA); dk=cv2.resize(dark.astype('f4'),(W,W),interpolation=cv2.INTER_AREA)
    buff,brown=np.array((186,172,143.)),np.array((121,102,77.)); g=1+.030*per((W,W),30,26,51)+.022*per((W,W),5,4,52)+.018*per((W,W),1.1,1.1,53); fl=np.clip(per((W,W),7,2.2,54,35)-1.4,0,1)*.05; c=(buff*(1-s[...,None])+brown*s[...,None])*(g-fl*(1-2*s*.4))[...,None]; e=np.abs(cv2.GaussianBlur(s,(0,0),1.6)-cv2.GaussianBlur(s,(0,0),4)); c*=(1-.10*np.clip(e*2.5,0,1))[...,None]; tone=np.random.default_rng(3).uniform(-.030,.030,(16,16)); lab=((ia.astype(int)%8)+(ib.astype(int)%8)*8)[::2,::2]; tv=np.random.default_rng(4).uniform(-.028,.028,64)[lab]; c*=(1+tv)[...,None]; edge=cv2.resize((M>.4965).astype('f4'),(W,W),interpolation=cv2.INTER_AREA); c*=(1-.22*edge)[...,None]; save('ds_floor.jpg',c,92); AV['floor']=c.reshape(-1,3).mean(0).tolist()
# ---------------- plaster strapwork of the ceiling, two by two squares: every line between two crosses swells into a half circle, alternately from the sides and from above and below
if want('ceil'):
    W=1024; K=W/2.; yy,xx=(np.mgrid[0:W,0:W]+.5)/K; D=np.full((W,W),9.); R0=.272; st=[]
    for i in range(-1,3):
        for j in range(-1,3):
            if (i+j)%2==0: st+=[('v',i,j),('v',i+1,j,-1)]   # square with bulges from left and right
            else: st+=[('h',i,j),('h',i,j+1,-1)]
    def seg(p,q):
        global D; d=np.array(q)-p; L=d@d; t=np.clip(((xx-p[0])*d[0]+(yy-p[1])*d[1])/L,0,1); D=np.minimum(D,np.hypot(xx-p[0]-t*d[0],yy-p[1]-t*d[1]))
    def arc(c,s,ax): 
        global D; side=((xx-c[0])*s if ax=='v' else (yy-c[1])*s)>=0; D=np.where(side,np.minimum(D,np.abs(np.hypot(xx-c[0],yy-c[1])-R0)),D)
    for t in st:
        k,i,j=t[:3]; s=t[3] if len(t)>3 else 1
        if k=='v': seg((i,j),(i,j+.5-R0)); seg((i,j+.5+R0),(i,j+1)); arc((i,j+.5),s,'v')
        else: seg((i,j),(i+.5-R0,j)); seg((i+.5+R0,j),(i+1,j)); arc((i+.5,j),s,'h')
    for i in range(-1,3):
        for j in range(-1,3): seg((i+R0,j+.5),(i+1-R0,j+.5)) if (i+j)%2==0 else seg((i+.5,j+R0),(i+.5,j+1-R0))
    w=.052; r=D/w; H=.055*np.clip((1.12-r)/.30,0,1)-.010*np.exp(-((r-.35)/.16)**2)*(r<1); H=cv2.GaussianBlur(H.astype('f4'),(0,0),1.4); out=np.clip((D-w)/.085,0,1); tg=np.tanh(np.gradient(H,axis=1)*K*.9); mk=(r<1).astype('f4'); cs=np.clip(cv2.GaussianBlur(np.roll(mk,-int(.034*K),1),(0,0),6)-mk,0,1); c=np.array((240,237,229.))[None,None]*(1-.10*(1-out)**2*(D>w*.95))[...,None]*(1-.05*np.exp(-((r-.35)/.18)**2)*(r<1))[...,None]*(1+.040*np.clip(-tg,0,1)-.13*np.clip(tg,0,1)-.085*cs)[...,None]*(1+.010*per((W,W),60,60,61))[...,None]; c[r<.9]*=1.02; save('ds_ceil.jpg',c); nrm('ds_ceil_n.png',H,K/1.6*1.6,.8); AV['ceil']=c.reshape(-1,3).mean(0).tolist()
# ---------------- red hide of the seats, softly creased and darker where it is handled
if want('hide'):
    W=1024; n1=per((W,W),170,150,71); n2=per((W,W),40,36,72); g=per((W,W),2.2,2.,73); cr=np.clip(1-np.abs(per((W,W),26,9,74,25))*3.2,0,1)*np.clip(per((W,W),120,90,75),0,1.4)*.5+np.clip(1-np.abs(per((W,W),24,8,76,-40))*3.4,0,1)*np.clip(per((W,W),110,100,77),0,1.4)*.5; c=np.array((136,48,33.))[None,None]*(1+.075*n1+.035*n2+.045*g-.13*cr)[...,None]**np.array((1.,1.12,1.15)); save('ds_hide.jpg',c); nrm('ds_hide_n.png',(-cr*.0022+g*.00035).astype('f4'),700.,.9); AV['hide']=c.reshape(-1,3).mean(0).tolist()
# ---------------- plain table linen: a fine linen weave with the creases of the mangle, and red-brown lettering is left out because no cloth of this room survives
if want('linen'):
    W=1024; x=np.arange(W); wv=(np.sin(2*pi*x/4.)[None]*np.sin(2*pi*x/4.)[:,None]); th=per((W,W),90,1.1,81)+per((W,W),1.1,90,82); so=per((W,W),190,170,83); f=np.zeros((W,W),'f4'); d=np.abs((x+.5)-W/2); f-=np.exp(-(d/2.2)**2)[None]; f-=np.exp(-(d/2.2)**2)[:,None]*.8; sh=np.exp(-(np.clip((x+.5)-W/2,0,None)/16.)**1.)*((x+.5)>W/2); c=np.array((238,234,223.))[None,None]*(1+.0028*th+.012*so+.008*wv+.020*f-.016*sh[None]-.012*sh[:,None])[...,None]; save('ds_linen.jpg',c); nrm('ds_linen_n.png',(wv*.00035+th*.00010-f*.0009).astype('f4'),340.,1.); AV['linen']=c.reshape(-1,3).mean(0).tolist()
# ---------------- one sheet for what stands on the tables: pineapple, orange, grape bloom, apple, pear, leaf
if want('ware'):
    W=512; o=np.zeros((W,W*2,3)); yy,xx=np.mgrid[0:W,0:W]/W
    u,v=xx*13,yy*9; a=(u+v)%1-.5; b=(u-v)%1-.5; r=np.maximum(np.abs(a),np.abs(b)); e=np.hypot(a,b); ce=np.exp(-(e/.10)**2); ed=np.clip((r-.38)/.10,0,1); q=np.array((186,122,40.))[None,None]*(1-.55*ed)[...,None]*(1+.10*per((W,W),40,40,91))[...,None]; q=q*(1-ce[...,None]*.55)+np.array((92,84,40.))*ed[...,None]*.35; o[:,:W]=q
    def tile(i,j,col,s1,seed): o[j*256:(j+1)*256,W+i*256:W+(i+1)*256]=np.array(col,float)[None,None]*(1+s1*per((256,256),14,14,seed)+.03*per((256,256),1.5,1.5,seed+1))[...,None]
    tile(0,0,(214,121,30),.05,92); tile(1,0,(78,24,44),.18,94); tile(0,1,(176,164,72),.10,96); tile(1,1,(64,88,40),.10,98); save('ds_ware.jpg',o); h=np.zeros((W,W*2),'f4'); h[:,:W]=(np.clip(.5-r,0,.3)*.05-ce*.006); nrm('ds_ware_n.png',cv2.GaussianBlur(h,(0,0),1.2),512.,.7)

if want('menu'):   # menu card: the words of the second class dinner of 14 April 1912, set afresh; and an open hymn book for the piano
    from PIL import Image,ImageDraw,ImageFont
    W,Hh=1024,768; im=Image.new('RGB',(W,Hh),(238,231,214)); d=ImageDraw.Draw(im); fp='/System/Library/Fonts/Supplemental/'; F=lambda n,s_,i=0:ImageFont.truetype(fp+n,s_,index=i); mid=lambda y,t,f,x=256,c=(34,28,30):d.text((x-d.textlength(t,font=f)/2,y),t,font=f,fill=c)
    d.rectangle((16,16,495,751),outline=(150,120,60),width=3); d.polygon([(256,34),(256,86),(306,72),(286,60),(306,48)],fill=(176,30,34)); d.line((256,32,256,104),fill=(60,50,40),width=3); star=[(276+(9 if k%2==0 else 4)*math.sin(k*pi/5),60-(9 if k%2==0 else 4)*math.cos(k*pi/5)) for k in range(10)]; d.polygon(star,fill=(246,242,230)); b1,b2,b3=F('Baskerville.ttc',25),F('Baskerville.ttc',19),F('Baskerville.ttc',31); mid(110,'TRIPLE SCREW STEAMER "TITANIC."',b2); mid(138,'2ND CLASS',b2); mid(162,'APRIL 14, 1912.',b2); mid(192,'DINNER.',b3)
    y=240
    for t in('CONSOMM\u00c9 TAPIOCA','','BAKED HADDOCK, SHARP SAUCE','','CURRIED CHICKEN & RICE','SPRING LAMB, MINT SAUCE','ROAST TURKEY, CRANBERRY SAUCE','','GREEN PEAS     PUR\u00c9E TURNIPS','BOILED RICE','BOILED & ROAST POTATOES','','PLUM PUDDING','WINE JELLY     COCOANUT SANDWICH','AMERICAN ICE CREAM','NUTS ASSORTED','FRESH FRUIT','CHEESE     BISCUITS','','COFFEE'):
        if t: mid(y,t,F('Baskerville.ttc',21)); y+=28
        else: y+=11
    d.rectangle((512,0,1024,768),fill=(233,224,202)); d.line((768,0,768,768),fill=(170,156,128),width=5); g=F('Baskerville.ttc',21); s2=F('Baskerville.ttc',14)
    for x0,t in((640,'LEAD, KINDLY LIGHT'),(896,'ETERNAL FATHER')):
        mid(26,t,F('Baskerville.ttc',20),x0); r_=np.random.default_rng(len(t))
        for k in range(8):
            y0=74+k*84; [d.line((x0-108,y0+i*6,x0+108,y0+i*6),fill=(90,80,70),width=1) for i in range(5)]; [d.line((x0-108+54*i,y0,x0-108+54*i,y0+24),fill=(70,60,52),width=2) for i in range(5)]
            for i in range(14): xx_=x0-98+15*i; yy_=y0+int(r_.integers(0,9))*3-1; d.ellipse((xx_-4,yy_-3,xx_+4,yy_+3),fill=(40,34,32)); d.line((xx_+4,yy_,xx_+4,yy_-18),fill=(40,34,32),width=1)
            [d.line((x0-104,y0+38+9*i,x0+104-20*int(r_.integers(0,3)),y0+38+9*i),fill=(150,138,118),width=2) for i in range(3)]
    a_=np.asarray(im).astype('f4'); a_*=(1+.012*per((Hh,W),60,60,95)+.010*per((Hh,W),1.4,1.4,96))[...,None]; save('ds_menu.jpg',a_)
p=T+'ds_avg.json'; J=json.load(open(p)) if os.path.exists(p) else {}; J.update(AV); json.dump(J,open(p,'w'))
