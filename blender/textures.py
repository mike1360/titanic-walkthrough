"""Carving height/normal maps from the 1911 photos, plus oak, floor and dome textures. Run from titanic/blender."""
import cv2,numpy as np,subprocess,os,sys
R='../research/refs/'; T='tex/'; rng=np.random.default_rng(7)
D=os.path.expanduser('~/repos/space-sleep'); env=dict(os.environ,HF_HUB_OFFLINE='1')
g=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def norm(a,lo=1,hi=99): l,h=np.percentile(a,[lo,hi]); return np.clip((a-l)/(h-l+1e-6),0,1)
def depth(img,tag):
    p=f'/{T}'.strip('/')+f'_{tag}.png'; o=T+f'_{tag}_d.png'
    if not os.path.exists(o):
        k=max(1,900/max(img.shape[:2])); cv2.imwrite(p,cv2.resize(img,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC))
        subprocess.run([D+'/.venv-depth/bin/python',D+'/tools/depth_map.py',p,o,'--res','1036'],env=env,check=True,stderr=subprocess.DEVNULL)
    return cv2.resize(cv2.imread(o,-1).astype('f4')/65535,(img.shape[1],img.shape[0]),interpolation=cv2.INTER_AREA)
def nmap(h,strength):  # h in px units of relief
    h=np.asarray(h,'f4')
    gx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8*strength; gy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8*strength
    n=np.dstack([-gx,gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n*.5+.5)*255).astype('u1')[:,:,::-1]
def relief(img,tag,wd=.7,wl=.3,flat=25):
    l=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype('f4')/255
    d=depth(img,tag); d=norm(d-.75*g(d,max(img.shape)/5)); lum=norm(g(l,1.0)-g(l,flat))
    return norm(wd*d+wl*lum), norm(l-g(l,flat),.5,99.5)
# --- clock wall: full panel at 130 px/ft, X -2.6..2.6, Z 9.2..18.7
c=cv2.imread(R+'r_clock.png'); H,W=c.shape[:2]
c[1070:, :110]=c[1070:, W-110:][:, ::-1]                    # foreground newel hides the lower left; mirror the right pilaster
h=np.zeros((H,W),'f4'); cav=np.full((H,W),.5,'f4')
regions=dict(fig=(172,508,516,982),tymp=(104,136,586,384),griff=(104,1062,566,1212),garL=(98,430,142,1030),garR=(538,430,582,1030),spL=(14,34,312,310),spR=(368,34,668,310),key=(292,0,378,150),capL=(0,380,106,470),capR=(564,380,676,470),ent=(104,378,564,476),shelf=(108,1008,558,1062),base=(100,1160,560,1218))
for k,(x0,y0,x1,y1) in regions.items():
    r,cv=relief(c[y0:y1,x0:x1],'clk_'+k,*((.8,.2) if k in('fig','griff') else (.5,.5))); h[y0:y1,x0:x1]=np.maximum(h[y0:y1,x0:x1],r) ; cav[y0:y1,x0:x1]=cv
st=np.full((H,W),.30,'f4'); X_,Y_=np.meshgrid(np.arange(W),np.arange(H)); rad=np.hypot(X_-340,(Y_-386))   # joinery: arch, pilasters, frame, shelf
arch=(Y_<388)&(rad<322); st[arch]=.12; ar=(Y_<388)&(rad>=236)&(rad<322); st[ar]=.42+.16*np.sin(np.clip((rad[ar]-236)/86,0,1)*np.pi)**.5
for x0,x1 in((8,100),(576,668)):
    st[386:1190,x0:x1]=.46; st[500:1150,x0+18:x1-18]=.40; st[386:470,x0-6:x1+6]=.50; st[1150:1235,max(0,x0-8):x1+8]=.52
st[392:1050,104:572]=.24; st[486:1004,142:542]=.50
for k in range(24): st[486+k:1004-k,142+k:542-k]=.50-.006*k
st[508:982,172:516]=.10; st[380:414,100:566]=.62; st[414:440,122:556]=.52; st[440:478,132:548]=.44; st[1008:1062,108:560]=.60; st[1062:1160,112:556]=.20; st[1160:1216,96:562]=.44
amp=np.full((H,W),.30,'f4'); amp[508:982,172:516]=.50; amp[1062:1160,104:566]=.34; amp[380:478,100:566]=.12; amp[1008:1062,108:560]=.08; amp[0:150,292:378]=.38
st=g(st,1.1); st[0:3]=.12; st[-3:]=.12; relief_h=h; h=np.clip(st+amp*g(h,.8),0,1.1); np.save(T+'clock_h.npy',h)
S=3; hb=cv2.resize(relief_h*.55+h*.45,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC)
cv2.imwrite(T+'clock_n.png',nmap(g(hb,1.2)*26,1.0)); cv2.imwrite(T+'clock_c.png',(cv2.resize(cav,None,fx=S,fy=S,interpolation=cv2.INTER_CUBIC).clip(0,1)*255).astype('u1'))
# --- ornament atlas 2048x1024: newel strip, centre newel strip, medallion, rail band, frieze
at=np.zeros((1024,2048),'f4'); ac=np.full((1024,2048),.5,'f4')
def put(name,x,y,w,hh,tag,wd,wl,flat):
    i=cv2.imread(R+name)
    if tag in('rail','frz'):   # level the band, then mirror half of it so the pattern repeats without a seam
        sl={'rail':-.0100,'frz':-.0135}[tag]; H_,W_=i.shape[:2]; yy,xx=np.mgrid[:H_,:W_].astype('f4'); i=cv2.remap(i,xx,yy+sl*(xx-W_/2),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); i=i[:,W_//2:]; i=np.hstack([i,i[:,::-1]])
    i=cv2.resize(i,(w,hh),interpolation=cv2.INTER_CUBIC); r,cv=relief(i,tag,wd,wl,flat); at[y:y+hh,x:x+w]=r; ac[y:y+hh,x:x+w]=cv
put('r_newel.png',0,0,190,1024,'newel',.25,.75,30); put('r_newelc.png',200,0,240,1024,'newelc',.5,.5,30)
put('r_med.png',460,0,330,512,'med',.3,.7,40); put('r_rail.png',460,540,1588,96,'rail',.0,1.,20); put('r_frieze.png',460,660,1588,96,'frz',.0,1.,20)
np.save(T+'orn_h.npy',at); cv2.imwrite(T+'orn_n.png',nmap(g(at,1.)*14,1.)); cv2.imwrite(T+'orn_c.png',(ac*255).astype('u1'))
# --- oak: tileable, grain along U. 2048 px = 4 ft along grain, 2 ft across (1024)
def tn(w,hh,sx,sy):  # tileable noise by FFT
    f=np.fft.rfft2(rng.normal(size=(hh,w))); fy=np.fft.fftfreq(hh)[:,None]; fx=np.fft.rfftfreq(w)[None]; f*=np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2)); a=np.fft.irfft2(f,(hh,w)); return (a/a.std()).astype('f4')
w,hh=2048,1024; fine=tn(w,hh,90,.9); mid=tn(w,hh,160,5); big=tn(w,hh,300,60); pores=tn(w,hh,22,.7)
yy=np.arange(hh)[:,None]/hh; ring=np.sin(2*np.pi*(yy*22+big*.55+mid*.10)); ray=tn(w,hh,16,3.5); ray=np.clip((ray-1.35)/1.2,0,1)
v=.5+.055*fine+.05*mid+.07*big+.06*ring-.20*np.clip(pores-1.1,0,2)+.10*ray
dark=np.array([.150,.072,.028]);light=np.array([.43,.245,.112]); t=np.clip(v,0,1)[...,None]; col=dark*(1-t)+light*t
srgb=lambda a:(np.clip(a,0,1)**(1/2.2)*255).astype('u1'); cv2.imwrite(T+'oak.jpg',srgb(col)[:,:,::-1],[1,93])
cv2.imwrite(T+'oak_r.jpg',(np.clip(.42-.10*fine*.3+.18*np.clip(pores-1.1,0,2)-.08*ray,0,1)*255).astype('u1')); cv2.imwrite(T+'oak_n.png',nmap(g(v,0.8)*6,1.))
# --- carved oak colours: oak tint x cavity
for n in('clock','orn'):
    ca=cv2.imread(T+n+'_c.png',0).astype('f4')/255; o=np.tile(cv2.imread(T+'oak.jpg'),(5,3,1))[:ca.shape[0],:ca.shape[1]] if n=='orn' else np.tile(cv2.rotate(cv2.imread(T+'oak.jpg'),0),(3,4,1))[:ca.shape[0],:ca.shape[1]]
    cv2.imwrite(T+n+'_a.jpg',np.clip(g(o.astype('f4'),1.5)*((.62+.72*ca)*(1 if n=='orn' else cv2.resize(np.clip(.66+.75*np.load(T+'clock_h.npy'),.6,1.02),(ca.shape[1],ca.shape[0]))))[...,None],0,255).astype('u1'),[1,93])
# clock dial, straight from the photo
d=c[632:752,286:410]; cv2.imwrite(T+'dial_photo.png',cv2.resize(d,(512,512),interpolation=cv2.INTER_CUBIC))
prev=[cv2.resize(cv2.imread(T+f),(int(1000*cv2.imread(T+f).shape[1]/cv2.imread(T+f).shape[0]),1000)) for f in('clock_a.jpg','clock_n.png','orn_a.jpg')]; cv2.imwrite(T+'_prev.jpg',np.hstack(prev+[cv2.resize(cv2.imread(T+'oak.jpg'),(2000,1000))[:,:900]]))
