"""Textures of the first class smoking room. Run from blender/: python tex_smoking.py [part ...]
Drawn here in numpy, except that the shapes of the inlay and of three windows are traced from two photographs of Olympic's room that are out of
copyright: William Rau's plate of 1911 (Library of Congress, signed on the negative) and Robert Welch's of 1911 (died 1936). The tracings are tex/sm_t_*.png. All colours are mine."""
import numpy as np,cv2,json,os,sys,math
os.chdir(os.path.dirname(os.path.abspath(__file__)))
PART=sys.argv[1:] or ['wood','mop','carve','glass','bay','floor','leather','ply','misc','run']
AT=json.load(open('tex/sm_atlas.json')) if os.path.exists('tex/sm_atlas.json') else {}
rng=np.random.default_rng(1912)
def fbm(h,w,fy,fx,o=5,seed=0,g=.5):
    q=np.random.default_rng(seed); a=np.zeros((h,w),'f4'); s=1.
    for i in range(o):
        n=q.random((max(1,int(fy*2**i)),max(1,int(fx*2**i)))).astype('f4'); n=np.pad(n,2,mode='wrap'); k=cv2.resize(n,(int(w*n.shape[1]/(n.shape[1]-4)),int(h*n.shape[0]/(n.shape[0]-4))),interpolation=cv2.INTER_CUBIC); y=int(k.shape[0]*2/n.shape[0]); x=int(k.shape[1]*2/n.shape[1]); a+=s*k[y:y+h,x:x+w]; s*=g
    a-=a.min(); return a/a.max()
def save(n,c,q=93): cv2.imwrite('tex/'+n,(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1')[:,:,::-1],[1,q])      # c linear
def saves(n,c,q=93): cv2.imwrite('tex/'+n,(np.clip(c,0,1)*255+.5).astype('u1')[:,:,::-1],[1,q])                 # c already as seen (sRGB)
def nrm(n,h,k,wrap=True):
    if wrap: gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k
    else: gy,gx=np.gradient(h); gx=gx*2*k; gy=gy*2*k
    v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite('tex/'+n,((v*.5+.5)*255+.5).astype('u1')[:,:,::-1])
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
T=lambda n:cv2.imread(f'tex/sm_t_{n}.png',0).astype('f4')/255
def crom(P,k=10,closed=False):
    p=np.asarray(P,float); q=np.r_[p[-1:],p,p[:2]] if closed else np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not closed: o.append(p[-1])
    return np.array(o)
def line(m,P,w,v=1.,s=1,k=10,closed=False,straight=False):
    """soft-edged stroke: P points, w width or (start,middle,end)"""
    p=(np.asarray(P,float) if straight else crom(P,k,closed))*s; n=len(p); W=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w))*s
    for i in range(n-1+int(closed)): a,b=p[i],p[(i+1)%n]; cv2.line(m,tuple(int(round(x*16)) for x in a),tuple(int(round(x*16)) for x in b),v,max(1,int(round((W[i]+W[(i+1)%n])/2))),cv2.LINE_AA,4)
def fill(m,P,v=1.,s=1,smooth=True,k=8): p=(crom(P,k,True) if smooth else np.asarray(P,float))*s; cv2.fillPoly(m,[np.round(p*16).astype(int)],v,cv2.LINE_AA,4)
def region(sheet,name,x,y,w,h,W,H): AT[name]=[sheet,round(x/W,5),round((x+w)/W,5),round(1-(y+h)/H,5),round(1-y/H,5)]      # left,right,bottom,top
def keep(): json.dump(AT,open('tex/sm_atlas.json','w'),indent=0)
# ---------------------------------------------------------------- Cuban mahogany, polished: 4 ft along the grain (u) by 2 ft
def mahog(h,w,seed=0,ppf=512,vert=False):
    """linear colour; grain along x (or y if vert)"""
    if vert: return np.transpose(mahog(w,h,seed,ppf),(1,0,2))
    fy=h/ppf; fx=w/ppf; a=fbm(h,w,max(1,fy*2.2),max(1,fx*.5),4,seed+1); rib=fbm(h,w,max(2,fy*9),max(1,fx*.6),3,seed+2); fine=cv2.GaussianBlur(fbm(h,w,max(8,fy*120),max(2,fx*6),3,seed+3),(int(ppf*.06)|1,1),0); por=np.random.default_rng(seed+4).random((h,w)).astype('f4'); por=cv2.GaussianBlur((por>.9965).astype('f4'),(int(ppf*.075)|1,1),ppf*.017); por/=max(por.max(),1e-6)
    t=.42*a+.40*rib+.18*fine; t=(t-t.mean())/t.std()*.20+.5; t=np.clip(t,0,1)[...,None]; c=np.array((.070,.0155,.0068))*(1-t)+np.array((.262,.082,.036))*t; return (c*(1-.40*por[...,None])).astype('f4')
if 'wood' in PART:
    save('sm_mahog.jpg',mahog(1024,2048,20)*1.0)
    # figured veneer for the plain fields: curl across a feathered crotch, 2 ft square
    n=1024; yy,xx=np.mgrid[:n,:n].astype('f4')/n; wv=fbm(n,n,3,3,4,31); f=np.sin((yy*3.0+np.abs(xx-.5)*1.7+wv*1.1)*2*np.pi*2.2)*.5+.5; f=f*.5+.5*fbm(n,n,4,46,3,33); st=fbm(n,n,3,120,3,34); f=np.clip((f-.5)*.9+.5,0,1)*.8+.2*st; f=np.clip(.43+(f-f.mean())*.42,0,1)[...,None]; save('sm_flame.jpg',np.array((.082,.018,.0078))*(1-f)+np.array((.268,.082,.034))*f)
# ---------------------------------------------------------------- mother of pearl
def pearl(m,seed,ppf):
    """nacre cut in small pieces: each piece has its own sheen. m mask 0..1, returns linear colour"""
    h,w=m.shape; q=np.random.default_rng(seed); st=max(6,int(ppf*.062)); gy,gx=np.mgrid[0:h+st:st,0:w+st:st]; P=np.stack([gx+q.uniform(-.42,.42,gx.shape)*st,gy+q.uniform(-.42,.42,gx.shape)*st],-1).reshape(-1,2); from scipy.spatial import cKDTree; yy,xx=np.mgrid[:h,:w]; d,i=cKDTree(P).query(np.stack([xx,yy],-1).reshape(-1,2),k=2); I=i[:,0].reshape(h,w); e=(d[:,1]-d[:,0]).reshape(h,w)
    hue=q.random(len(P))[I]*6.283+fbm(h,w,h/ppf*5,w/ppf*5,3,seed+1)*5; br=(.80+.30*q.random(len(P)))[I]; wave=fbm(h,w,h/ppf*22,w/ppf*9,3,seed+2); c=np.stack([.66+.085*np.cos(hue),.665+.06*np.cos(hue-2.0),.615+.11*np.cos(hue-4.1)],-1)*(br*(.80+.36*wave))[...,None]; c*=(.72+.28*np.clip(e/1.6,0,1))[...,None]; return c
def inlay(m,seed,ppf,vert=True):
    w=mahog(*m.shape,seed+50,ppf,vert)*.82; p=pearl(m,seed,ppf); e=np.clip(G(m,1.2),0,1); k=np.clip(m,0,1)[...,None]; return w*(1-k)*(1-.35*np.clip(e*(1-m)*2,0,1))[...,None]+p*k
if 'mop' in PART:
    W=H=2048; S=np.zeros((H,W,3),'f4'); S[:]=mahog(H,W,77,300,True)*.82; ppf=300; k=[0]
    def put(n,m,x,y,vert=True): h,w=m.shape; S[y:y+h,x:x+w]=inlay(m,k[0]*7+3,ppf,vert); region('mop',n,x+1,y+1,w-2,h-2,W,H); k[0]+=1
    put('arab',T('arab'),0,0); put('strip_lo',T('strip_lo'),450,0); put('strip_mid',T('strip_mid'),672,0); put('anthem',T('anthem'),672,512); put('pfrieze',T('frieze'),894,0,False); put('stubfr',T('stubfr'),672,790,False)
    # slanted blocks: eight to 2.04 ft (pitch .255), leaning right; the rope: pitch .13
    m=np.zeros((78*4,612*4),'f4')
    for i in range(-1,10): x=(i+.16)*76.5; fill(m,[(x-6,66),(x+45,66),(x+63,12),(x+12,12)],1.,4,False)
    put('blocks',cv2.resize(m,(612,78),interpolation=cv2.INTER_AREA),1230,0,False)
    m=np.zeros((48*4,624*4),'f4')
    for i in range(-2,18): x=i*39; fill(m,[(x+14,42),(x+36,42),(x+30,30),(x+24,6),(x+4,6),(x+8,18)],1.,4)
    put('rope',cv2.resize(m,(624,48),interpolation=cv2.INTER_AREA),1230,90,False)
    # fire wall strip: rosette oval and palmette by turns, .37 ft wide, repeats every .62 ft
    s=4; w,h=111,186; U=np.zeros((h*3*s,w*s),'f4')
    for j in range(-1,4):
        y=j*h
        for sg in(1,-1):
            f=lambda P:[(55.5+sg*a,y+b) for a,b in P]
            line(U,f([(4,-6),(34,8),(46,40),(40,74),(22,92),(6,100)]),(5,8,5),1.,s); line(U,f([(6,100),(26,108),(43,128),(44,152),(30,170),(10,180)]),(5,7,5),1.,s); line(U,f([(44,30),(52,22),(49,12)]),(3,5,6),1.,s); line(U,f([(43,146),(51,156),(48,166)]),(3,5,6),1.,s); line(U,f([(8,126),(20,122),(30,134),(24,148),(14,144)]),(3,5,7),1.,s)
        for a in range(8): t=a*np.pi/4; cv2.ellipse(U,((55.5+15*math.cos(t))*s.__int__(),(y+46+17*math.sin(t))*s.__int__()) if 0 else (int((55.5+15*math.cos(t))*s),int((y+46+17*math.sin(t))*s)),(int(11*s),int(6.5*s)),math.degrees(t),0,360,1.,-1,cv2.LINE_AA)
        cv2.circle(U,(int(55.5*s),int((y+46)*s)),int(7*s),1.,-1,cv2.LINE_AA); fill(U,[(55.5,y+108),(66,y+128),(60,y+150),(55.5,y+158),(51,y+150),(45,y+128)],1.,s)
    put('firestrip',cv2.resize(U,(w,h*3),interpolation=cv2.INTER_AREA),1230,150); 
    # bay strip and spandrel: a running stem with leaves, .6 ft wide
    s=4; w,h=150,600; U=np.zeros((h*s,w*s),'f4')
    for sg in(1,-1):
        f=lambda P:[(75+sg*a,b) for a,b in P]
        for y in(0,150,300,450):
            line(U,f([(2,y+146),(38,y+128),(60,y+92),(50,y+52),(24,y+46),(16,y+68),(28,y+82)]),(4,10,9),1.,s); line(U,f([(54,y+100),(66,y+116),(62,y+134)]),(4,7,8),1.,s); line(U,f([(56,y+60),(66,y+42),(60,y+26),(48,y+24)]),(4,8,8),1.,s); line(U,f([(10,y+140),(22,y+112),(16,y+98)]),(5,8,4),1.,s); cv2.circle(U,(int((75+sg*27)*s),int((y+72)*s)),int(9*s),1.,-1,cv2.LINE_AA)
    for y in(0,150,300,450): fill(U,[(75,y+6),(84,y+26),(80,y+44),(75,y+50),(70,y+44),(66,y+26)],1.,s); fill(U,[(75,y+88),(82,y+104),(75,y+122),(68,y+104)],1.,s)
    put('baystrip',cv2.resize(U,(w,h),interpolation=cv2.INTER_AREA),1360,150)
    s=4; w,h=330,300; U=np.zeros((h*s,w*s),'f4')      # spandrel, filled corner at top left
    line(U,[(14,18),(80,14),(150,20),(190,44),(180,74),(150,72),(148,52)],(12,16,12),1.,s); line(U,[(18,14),(16,80),(24,150),(48,188),(78,178),(74,148),(54,150)],(12,16,12),1.,s); line(U,[(20,20),(70,62),(96,104),(84,130)],(10,18,8),1.,s); line(U,[(60,54),(100,48),(126,66)],(10,14,6),1.,s); line(U,[(190,30),(240,18),(300,16)],(12,12,4),1.,s); line(U,[(30,170),(18,230),(16,282)],(12,12,4),1.,s); cv2.circle(U,(166*s,60*s),14*s,1.,-1,cv2.LINE_AA); cv2.circle(U,(64*s,166*s),14*s,1.,-1,cv2.LINE_AA)
    put('spandrel',cv2.resize(U,(w,h),interpolation=cv2.INTER_AREA),1530,150)
    # plain patches: one pearl disc for studs and escutcheons
    m=np.zeros((60,60),'f4'); cv2.circle(m,(30,30),26,1.,-1,cv2.LINE_AA); put('disc',m,1870,0)
    save('sm_mop.jpg',S,94); keep()
# ---------------------------------------------------------------- carved mahogany: heights, a normal sheet, and the wood darkened in the hollows
class Carve:
    def __init__(s,w,h,k=2): s.k=k; s.w,s.h=w,h; s.H=np.zeros((h*k,w*k),'f4')
    def put(s,m,x0,y0,w,h,flat=False,groove=0):
        """m: small mask; adds a rounded body w px across, h high"""
        d=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,3); t=np.clip(d/max(w,1),0,1); z=h*(np.minimum(1,t*2.2) if flat else np.sqrt(1-(1-t)**2)); R=s.H[y0:y0+m.shape[0],x0:x0+m.shape[1]]
        if groove: g=G(cv2.dilate(m,np.ones((3,3)),iterations=int(groove*s.k)),1.); R[:]=R*(1-g*.75)
        np.maximum(R,z,out=R)
    def _roi(s,P,pad): a=np.floor(P.min(0)-pad).astype(int); b=np.ceil(P.max(0)+pad).astype(int); a=np.maximum(a,0); b=np.minimum(b,(s.w*s.k,s.h*s.k)); return a,b
    def st(s,P,w,h=1.,flat=False,groove=0,straight=False,closed=False):
        p=(np.asarray(P,float) if straight else crom(P,10,closed))*s.k; mw=float(np.max(w))*s.k; a,b=s._roi(p,mw+4)
        if (b-a).min()<2: return
        m=np.zeros((b[1]-a[1],b[0]-a[0]),'f4'); line(m,p-a,np.atleast_1d(w)*s.k,1.,1,straight=True,closed=closed); s.put(m,a[0],a[1],mw/2,h,flat,groove)
    def ball(s,x,y,rx,ry=None,h=1.,ang=0,add=0.):
        k=s.k; ry=ry or rx; r=max(rx,ry)*k+2; x*=k; y*=k; x0,x1=max(0,int(x-r)),min(s.H.shape[1],int(x+r)+1); y0,y1=max(0,int(y-r)),min(s.H.shape[0],int(y+r)+1)
        if x1<=x0 or y1<=y0: return
        yy,xx=np.mgrid[y0:y1,x0:x1]; c,q=math.cos(ang),math.sin(ang); u=((xx-x)*c+(yy-y)*q)/(rx*k); v=(-(xx-x)*q+(yy-y)*c)/(ry*k); z=np.sqrt(np.clip(1-u*u-v*v,0,1)); R=s.H[y0:y1,x0:x1]; np.maximum(R,np.where(z>0,add+h*z,0),out=R)
    def leaf(s,P,w,h=1.,lobes=5,vein=.45):
        p=crom(P,12)*s.k; n=len(p); t=np.linspace(0,1,n); d=np.gradient(p,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; N=np.c_[-d[:,1],d[:,0]]; W=w*s.k/2*np.sin(np.pi*np.clip(t,0,1)**.62)**.8*(1+.30*np.sin(t*lobes*2*np.pi+4)*(1-t*.5)); W=np.maximum(W,.2)
        q=np.r_[p+N*W[:,None],(p-N*W[:,None])[::-1]]; a,b=s._roi(q,5)
        if (b-a).min()<2: return
        m=np.zeros((b[1]-a[1],b[0]-a[0]),'f4'); cv2.fillPoly(m,[np.round((q-a)*16).astype(int)],1.,cv2.LINE_AA,4); d2=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,3); z=np.sqrt(np.clip(1-(1-np.clip(d2/(w*s.k*.34),0,1))**2,0,1)); v=np.zeros_like(m); line(v,p-a,(3,3,1),1.,1,straight=True)
        for i in range(1,lobes*2): j=int(n*i/(lobes*2+.5)); [line(v,[p[j]-a,p[min(n-1,j+int(n*.10))]-a+sg*N[j]*W[j]*.92],(2,1),1.,1,straight=True) for sg in(1,-1)]
        z=h*np.clip(z-vein*G(v,.9),0,1)*(m>.5); R=s.H[a[1]:b[1],a[0]:b[0]]; np.maximum(R,z,out=R)
    def rose(s,x,y,r,h=1.,n=6):
        s.ball(x,y,r,r,h*.45)
        for ring,rr,k in((.70,.36,n),(.36,.30,n-1)):
            for i in range(k): t=(i+.5*(ring<.5))*2*np.pi/k; s.ball(x+math.cos(t)*r*ring,y+math.sin(t)*r*ring,r*rr*1.15,r*rr*.8,h*(.8 if ring>.5 else 1.),t+np.pi/2)
        s.ball(x,y,r*.20,r*.20,h*1.05)
    def done(s): return cv2.resize(s.H,(s.w,s.h),interpolation=cv2.INTER_AREA)
def strap(L,kind):
    """the band under the windows: centre oval, C scrolls with a leaf between, straps that interlace"""
    c=Carve(int(L*240),132); m=c.w/2; f=lambda P,sx,sy:[(m+sx*a,66-sy*b) for a,b in P]; st0,lf0=c.st,c.leaf; c.st=lambda P,w,*a,**k:st0(P,np.atleast_1d(w)*1.35,*a,**k); c.leaf=lambda P,w,*a,**k:lf0(P,w*1.35,*a,**k)
    c.st([(m+36*math.cos(t),66+54*math.sin(t)) for t in np.linspace(0,2*np.pi,25)[:-1]],9,.9,closed=True)
    for i in range(18): t=i*np.pi/9; c.st([(m+13*math.cos(t),66+19*math.sin(t)),(m+28*math.cos(t),66+43*math.sin(t))],(4,8),.7,straight=True)
    c.rose(m,66,13,.95,5)
    def pair(x0,sx,k=1.):   # two C scrolls back to back with a leaf in the middle
        for sy in(1,-1):
            c.st(f([(x0+2,8),(x0+18,34),(x0+46,52),(x0+80,46),(x0+92,22),(x0+76,9),(x0+60,22),(x0+70,32)],sx,sy),(6,11,8),.95); c.leaf(f([(x0+40,50),(x0+60,38),(x0+66,22)],sx,sy),15,.8,3); c.ball(m+sx*(x0+70),66-sy*24,6,6,1.); c.leaf(f([(x0+90,40),(x0+104,52),(x0+112,38)],sx,sy),13,.8,3)
        c.leaf(f([(x0+62,0),(x0+90,0),(x0+138,0)],sx,1),36,1.,4); c.ball(m+sx*(x0+58),66,9,9,1.)
    def cs(x0,sx):          # small C scrolls beside the oval
        for sy in(1,-1): c.st(f([(x0,18),(x0+14,44),(x0+32,52),(x0+46,40),(x0+38,28),(x0+29,36)],sx,sy),(6,9,6),.9); c.leaf(f([(x0+10,6),(x0+26,18),(x0+44,18)],sx,sy),13,.75,3)
    def lace(x0,sx,end):    # strap: comes in straight, crosses, loops back
        for sy in(1,-1): c.st(f([(x0,44),(x0+30,44),(x0+48,26),(x0+66,26)],sx,sy),7,.7,True,straight=True)
        w=74 if end else 60
        for sy in(1,-1): c.st(f([(x0+62,sy*26),(x0+82,sy*10),(x0+100,-sy*14),(x0+126,-sy*33),(x0+148,-sy*22),(x0+154,0)],sx,1),10,.92,groove=2 if sy<0 else 0)
        for sy in(1,-1): c.leaf(f([(x0+74,34),(x0+96,50),(x0+130,54)],sx,sy),20,.8,4); c.leaf(f([(x0+154,18),(x0+150,42),(x0+134,56)],sx,sy),12,.7,3)
    for sx in(1,-1):
        if kind=='P': cs(40,sx); lace(8,sx,1)
        elif kind=='F': cs(38,sx); pair(66,sx); lace(178,sx,1)
        else: cs(38,sx); pair(66,sx); lace(188,sx,0); 
        if kind=='S':
            for sy in(1,-1): c.st(f([(330,sy*-6),(352,sy*18),(376,sy*32),(398,sy*18),(402,0)],sx,1),10,.92,groove=2 if sy<0 else 0)
            pair(396,sx); lace(512,sx,1)
    return c.done()
if 'carve' in PART:
    W,H=2048,1024; A=np.zeros((H,W),'f4'); q=np.random.default_rng(5)
    def put(n,h,x,y): A[y:y+h.shape[0],x:x+h.shape[1]]=h; region('carve',n,x+1,y+1,h.shape[1]-2,h.shape[0]-2,W,H)
    put('band_s',strap(5.7,'S'),0,0); put('band_f',strap(2.8,'F'),1372,0); put('band_p',strap(1.4,'P'),0,136)
    # frieze over the fireplace: roses in running scrolls, half of 10.3 ft (mirrored at the middle, a shell there)
    c=Carve(1236,168); 
    for i in range(5):
        x=150+i*222; sy=1 if i%2 else -1; y=84+sy*6; g=lambda P:[(x+a,y+sy*b) for a,b in P]
        c.st(g([(-150,-60),(-96,-70),(-40,-66),(14,-62),(56,-34),(62,8),(40,46),(0,58),(-38,40),(-50,4),(-34,-26),(-6,-32)]),(9,14,9),.9); c.rose(x,y+sy*4,27,1.,7)
        for P,w in(([(-140,-58),(-120,-20),(-86,-10)],34),([(-96,-68),(-74,-34),(-52,-36)],26),([(56,-36),(92,-20),(112,16)],34),([(60,6),(86,30),(82,62)],30),([(40,46),(60,66),(94,64)],24),([(-38,40),(-66,54),(-96,36)],30),([(-50,2),(-78,6),(-98,28)],22)): c.leaf(g(P),w,.85,4)
    for i in range(9): t=np.pi/2*(i/8)*1.0; c.leaf([(4,150),(4+46*math.sin(t),150-60*math.cos(t)),(6+84*math.sin(t),150-128*math.cos(t))],20,1.,2)
    c.ball(0,150,20,14,1.); put('frieze',c.done(),340,136)
    # festoon of fruit and flowers with ribbon ends, 2.15 ft
    c=Carve(516,124); f=lambda t:(26+464*t,30+4*62*t*(1-t))
    for i in range(150):
        t=q.beta(1.6,1.6); x,y=f(t); s_=1.25*math.sin(np.pi*t)**.6; r=q.uniform(6,11); x+=q.normal(0,3); y+=q.normal(0,12*s_)
        if i%3==0: a=q.uniform(0,6.28); c.leaf([(x,y),(x+14*math.cos(a),y+14*math.sin(a)),(x+27*math.cos(a+.3),y+27*math.sin(a+.3))],15,.6,3)
        elif i%7==1: c.rose(x,y,r*1.35,.95,5)
        else: c.ball(x,y,r,r*q.uniform(.8,1.),q.uniform(.7,1.),q.uniform(0,3))
    for x,sg in((26,1),(490,-1)):
        for P in([(x,26),(x-sg*16,8),(x-sg*22,22),(x,28)],[(x,26),(x+sg*20,6),(x+sg*30,18),(x,28)],[(x,28),(x-sg*8,60),(x-sg*16,84),(x-sg*6,112)],[(x,28),(x+sg*12,52),(x+sg*2,80),(x+sg*12,104)]): c.st(P,(5,9,5),.8)
        c.ball(x,27,8,8,1.)
    put('swag',c.done(),0,310)
    # apron of a niche: a basket of leaves, 1.5 x .5 ft
    c=Carve(360,120)
    for sx in(1,-1):
        f=lambda P:[(180+sx*a,60+b) for a,b in P]
        c.st(f([(6,38),(52,44),(96,30),(130,0),(120,-32),(88,-36),(72,-14),(88,0)]),(8,12,7),.9); c.leaf(f([(96,28),(130,36),(164,20)]),26,.85,4); c.leaf(f([(130,-6),(156,-18),(166,-44)]),22,.8,4); c.leaf(f([(58,42),(44,14),(56,-20)]),24,.85,4); c.leaf(f([(10,40),(24,4),(16,-40)]),24,.9,4)
    for i in range(16): c.ball(180+q.normal(0,20),56+q.normal(0,13),q.uniform(6,10),None,1.)
    put('apron',c.done(),520,310)
    # narrow leaf frieze for the niches and doorcase, 2.8 x .3 ft
    c=Carve(672,72)
    for i in range(7):
        x=48+i*96
        for sx in(1,-1): g=lambda P:[(x+sx*a,36+b) for a,b in P]; c.st(g([(4,26),(26,22),(42,2),(32,-20),(14,-18),(16,-4)]),(5,8,5),.9); c.leaf(g([(30,18),(44,24),(52,10)]),13,.7,3)
        c.leaf([(x,32),(x,8),(x,-28+36)],18,1.,3); c.rose(x,42,8,1.,5)
    put('nfrieze',c.done(),884,310)
    # egg and tongue: ten to 2 ft
    c=Carve(480,40,3)
    for i in range(-1,11): x=24+i*48; c.st([(x-19,4),(x-17,24),(x,36),(x+17,24),(x+19,4)],5,.8); c.ball(x,15,12,16,1.); c.st([(x+24,2),(x+24,38)],(5,3),.9,straight=True)
    put('egg',c.done(),1560,310)
    # capital wrap: two rows of acanthus, eight leaves round
    c=Carve(640,200)
    for row,(y0,y1,w) in enumerate(((198,84,74),(150,16,66))):
        for i in range(-1,9): x=(i+.5*row)*80+20; c.H*=1.; c.leaf([(x,y0),(x,(y0+y1)/2),(x,y1)],w,.72+.28*(1-row),5,.55); c.ball(x,y1+9,17,8,1.0 if row==0 else .8)
    put('cap',c.done(),0,440)
    # collar band of the columns
    c=Carve(480,84)
    for i in range(5):
        x=i*120
        for sx in(1,-1): g=lambda P:[(x+sx*a,42+b) for a,b in P]; c.st(g([(4,30),(34,26),(52,2),(36,-24),(16,-18),(20,0)]),(6,9,6),.9); c.leaf(g([(40,24),(54,30),(62,14)]),16,.75,3); c.leaf(g([(10,-30),(28,-34),(46,-30)]),14,.75,3)
        c.rose(x,44,14,1.,6); c.rose(x+60,42,9,.9,5)
    put('collar',c.done(),644,440)
    # hanging fruit with bows (lying on its side: top at the left), .6 x 4.6 ft
    c=Carve(1104,144); c.st([(0,72),(1090,72)],5,.5,straight=True)
    def bunch(x,n,sx,sy):
        for i in range(n):
            a=q.uniform(0,6.28); r=q.uniform(0,1)**.6; u,v=x+sx*r*math.cos(a),72+sy*r*math.sin(a)
            if i%3==0: c.leaf([(u,v),(u+18*math.cos(a),v+18*math.sin(a)),(u+34*math.cos(a+.3),v+34*math.sin(a+.3))],20,.55,3)
            elif i%8==1: c.rose(u,v,15,.95,5)
            else: c.ball(u,v,q.uniform(9,14),None,q.uniform(.75,1.))
    def bow(x):
        for sy in(1,-1): c.st([(x,72),(x-26,72+sy*30),(x-4,72+sy*52),(x+8,72+sy*26),(x,72)],(5,9,5),.8); c.st([(x,72),(x+26,72+sy*20),(x+38,72+sy*44),(x+54,72+sy*40)],(5,8,4),.75)
        c.ball(x,72,9,9,1.)
    bow(60); bunch(200,64,84,38); bow(372); bow(440); bunch(560,52,66,36); bow(720); bow(790); bunch(900,44,56,34)
    for sy in(1,-1): c.st([(960,72),(1000,72+sy*14),(1040,72+sy*8),(1080,72+sy*22)],(5,10,8),.75)
    put('drop',c.done(),0,650)
    # upright carved strip beside the picture, .45 x 5.2 ft (on its side)
    c=Carve(1248,108)
    for i in range(7):
        x=90+i*178; c.rose(x,54,23,1.,7)
        for sy in(1,-1):
            g=lambda P:[(x+a,54+sy*b) for a,b in P]; c.st(g([(-34,6),(-30,34),(0,44),(32,34),(40,8)]),(6,9,6),.85); c.st(g([(40,8),(66,26),(98,34),(122,20),(110,8),(100,18)]),(6,9,6),.85); c.leaf(g([(44,4),(72,8),(98,4)]),18,.9,4); c.leaf(g([(100,30),(118,42),(140,38)]),16,.75,3)
        c.leaf([(x+146,54),(x+124,54),(x+100,54)],26,.95,4)
    put('vstrip',c.done(),0,800)
    # cartouche for the pediments, 2.0 x .95 ft
    c=Carve(480,228)
    for sx in(1,-1):
        f=lambda P:[(240+sx*a,b) for a,b in P]
        c.st(f([(18,28),(58,20),(74,60),(52,100),(68,150),(40,188),(0,200)]),(12,17,10),.95); c.st(f([(72,58),(112,70),(132,110),(108,132),(92,112),(106,104)]),(9,15,8),.9); c.st(f([(66,150),(110,146),(150,166),(196,188),(230,176),(222,158),(208,168)]),(9,15,8),.9); c.leaf(f([(120,90),(150,120),(190,150)]),30,.8,4); c.leaf(f([(60,20),(90,10),(106,40)]),24,.85,4); c.leaf(f([(100,176),(150,204),(200,212)]),24,.7,4)
    c.ball(240,112,42,60,1.); c.st([(240+50*math.cos(t),112+70*math.sin(t)) for t in np.linspace(0,2*np.pi,25)[:-1]],9,.9,closed=True)
    for i in range(7): t=(i-3)*.42; c.leaf([(240,40),(240+18*math.sin(t),40-14*math.cos(t)),(240+36*math.sin(t),40-32*math.cos(t))],13,1.,2)
    put('cart',c.done(),1130,440)
    # shell and leaf for the brackets on the pillars, 1 x 1 ft
    c=Carve(200,200)
    for i in range(11): t=(i-5)*.30; c.leaf([(100,150),(100+44*math.sin(t),150-60*math.cos(t)),(100+86*math.sin(t),150-122*math.cos(t))],25,1.,1,.3)
    for sx in(1,-1): c.st([(100,160),(100+sx*50,170),(100+sx*80,140),(100+sx*62,122),(100+sx*50,138)],(9,13,7),1.); c.leaf([(100+sx*10,166),(100+sx*50,188),(100+sx*92,180)],24,.8,4)
    c.ball(100,156,18,13,1.); put('shell',c.done(),1620,440)
    # console: acanthus above, reeds with a bead string below, .7 x 1 ft
    c=Carve(168,240)
    for i in range(-2,3): c.leaf([(84+i*30,6),(84+i*33,64),(84+i*26,122)],36,1.-.08*abs(i),5,.5)
    for i in range(-3,4):
        if i: c.st([(84+i*21,128),(84+i*21,214)],17,.75,straight=True)
    for i in range(8): c.ball(84,136+i*11,7,6,1.)
    for i in range(-2,3): c.ball(84+i*32,226,17,10,1.)
    put('console',c.done(),1840,440)
    # vase of fruit and leaves for the middle of the swag over the mirrors, 2.0 x .7 ft
    c=Carve(480,168)
    for i in range(110):
        x=q.normal(240,58); y=70+q.normal(0,22)+abs(x-240)*.12; a=q.uniform(0,6.28); (c.leaf([(x,y),(x+16*math.cos(a),y+16*math.sin(a)),(x+30*math.cos(a),y+30*math.sin(a))],18,.6,3) if i%3==0 else c.ball(x,y,q.uniform(8,13),None,q.uniform(.75,1.)))
    for sx in(1,-1): c.st([(240+sx*80,60),(240+sx*140,30),(240+sx*200,34),(240+sx*226,60),(240+sx*200,70)],(8,12,6),.85); c.leaf([(240+sx*100,90),(240+sx*150,110),(240+sx*206,104)],30,.8,5)
    put('vase',c.done(),1300,650)
    nh=G(A,.7); nrm('sm_carve_n.png',nh,11.,False); cav=np.clip(nh-G(nh,7),-.5,.5); w=mahog(H,W,91,240)*1.05; k=np.clip(.52+.42*np.clip(nh,0,1)+.75*cav,.16,1.35)[...,None]; save('sm_carve.jpg',w*k*1.38,94)
    # the pieces that hang free on plain wood once more, cut out along their outline (with a narrow edge of shaded wood): no oblong shows round them
    C=(np.clip(w*k*1.38,0,1)**(1/2.2)*255+.5).astype('u1'); NN=cv2.imread('tex/sm_carve_n.png'); W2,H2=1120,540; O=np.zeros((H2,W2,4),'u1'); O2=np.full((H2,W2,3),(255,128,128),'u1'); B=nh>.045; B=cv2.dilate(B.astype('f4'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); O[...,:3]=np.median(C.reshape(-1,3),0)[::-1]
    for n_,(x,y,w_,h_,X,Y) in dict(drop=(0,650,1112,146,2,2),swag=(0,310,516,128,2,152),cart=(1130,440,480,228,2,300),vase=(1300,650,480,168,530,152),shell=(1620,440,200,200,530,330)).items():
        O[Y:Y+h_,X:X+w_,:3]=C[y:y+h_,x:x+w_,::-1]*(1-.5*np.clip(cv2.distanceTransform((nh[y:y+h_,x:x+w_]<=.045).astype('u1'),cv2.DIST_L2,3)/3.5,0,1))[...,None]; O[Y:Y+h_,X:X+w_,3]=(G(B[y:y+h_,x:x+w_].astype('f4'),1.)*255).astype('u1'); O2[Y:Y+h_,X:X+w_]=NN[y:y+h_,x:x+w_]; o_=AT[n_]; u0=o_[1]*W-x; v0=(1-o_[4])*H-y; region('carvec','c_'+n_,X+u0,Y+v0,(o_[2]-o_[1])*W,(o_[4]-o_[3])*H,W2,H2)
    cv2.imwrite('tex/sm_carvec.png',O,[cv2.IMWRITE_PNG_COMPRESSION,9]); cv2.imwrite('tex/sm_carvec_n.png',O2); keep()

# ---------------------------------------------------------------- painted glass (colours as seen, sRGB)
LEAD=np.array((.060,.056,.050))
def lut(L,cols,lo=.40):
    """tone of the old plate -> colour. below lo lead; then the listed colours from dark to light"""
    x=np.r_[0,lo*.72,np.linspace(lo+.06,1.05,len(cols))]; C=np.array([LEAD*.6,LEAD,*cols]); return np.stack([np.interp(L,x,C[:,i]) for i in range(3)],-1)
def pmask(h,w,P,smooth=True,soft=2.): m=np.zeros((h,w),'f4'); fill(m,P,1.,1,smooth); return G(m,soft)[...,None] if soft else m[...,None]
def tint(L,base,regs,lo=.40):
    o=lut(L,base,lo)
    for r in regs: P,c=r[:2]; k=pmask(*L.shape,P,len(r)<3 or r[2]); o=o*(1-k)+lut(L,c,lo)*k
    return o
class Pane:
    def __init__(s,w,h,k=2,bg=(.8,.86,.86)): s.w,s.h,s.k=w,h,k; s.C=np.ones((h*k,w*k,3),'f4')*np.array(bg,'f4'); s.L=np.zeros((h*k,w*k),'f4'); s.n=[fbm(h*k,w*k,h/14,w/60,4,71),fbm(h*k,w*k,h/90,w/9,4,72)]; s.r=np.random.default_rng(w+h)
    def poly(s,P,c,smooth=True,lead=3.5,streak=0,amt=.26,edge=14,dk=.22,c2=None,ax=1,vary=.05):
        k=s.k; p=(crom(P,8,True) if smooth else np.asarray(P,float))*k; a=np.maximum(np.floor(p.min(0)-3).astype(int),0); b=np.minimum(np.ceil(p.max(0)+3).astype(int),(s.w*k,s.h*k))
        if (b-a).min()<1: return
        m=np.zeros((b[1]-a[1],b[0]-a[0]),'f4'); cv2.fillPoly(m,[np.round((p-a)*16).astype(int)],1.,cv2.LINE_AA,4); R=(slice(a[1],b[1]),slice(a[0],b[0])); c=np.array(c,'f4')*(1+s.r.uniform(-vary,vary)); col=np.ones((*m.shape,3),'f4')*c
        if c2 is not None: t=np.linspace(0,1,m.shape[1-ax]); t=t[:,None] if ax else t[None,:]; col=c*(1-t[...,None])+np.array(c2,'f4')*t[...,None]; col=np.broadcast_to(col,(*m.shape,3)).copy()
        d=cv2.distanceTransform((m>.5).astype('u1'),cv2.DIST_L2,3)/k; col*=(1-amt/2+amt*s.n[streak][R])[...,None]*(1-dk+dk*np.clip(d/edge,0,1))[...,None]; s.C[R]=s.C[R]*(1-m[...,None])+col*m[...,None]
        s.L[R]*=1-m
        if lead: line(s.L,p,lead*k,1.,1,straight=True,closed=True)
    def ln(s,P,w=3.5,straight=False): line(s.L,P,w,1.,s.k,straight=straight)
    def tr(s,P,w=1.6,c=(.25,.16,.10),a=.7,soft=.8,straight=False):
        m=np.zeros(s.L.shape,'f4'); line(m,P,w,1.,s.k,straight=straight); m=G(m,soft*s.k)[...,None]*a; s.C[:]=s.C*(1-m)+np.array(c,'f4')*m
    def lite(s,P,w=3,c=(1.,.98,.9),a=.5,soft=1.6): s.tr(P,w,c,a,soft)
    def paste(s,img,P,at=(0,0),lead=3.5,sc=1.,flip=False,rot=0,c0=(0,0)):
        """a piece of another pane (420 x 1000 frame): outline P in that frame, moved by at"""
        M=np.array([[sc*(-1 if flip else 1)*math.cos(rot),-sc*math.sin(rot)],[sc*(-1 if flip else 1)*math.sin(rot),sc*math.cos(rot)]]); o=np.array(at,float); k=s.k; A=np.c_[M*k,(o-M@np.array(c0,float))*k]; w=cv2.warpAffine(img.astype('f4'),A.astype('f8'),(s.w*k,s.h*k),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); p=(crom(P,8,True)@M.T+(o-M@np.array(c0,float))); m=np.zeros(s.L.shape,'f4'); fill(m,p*k,1.,1,False); s.L[:]*=1-m; m=m[...,None]; s.C[:]=s.C*(1-m)+w*m; line(s.L,p,lead,1.,k,straight=True,closed=True) if lead else 0
    def done(s):
        L=np.clip(s.L,0,1)[...,None]; c=s.C*(1-L)+LEAD*L; return np.clip(cv2.resize(c,(s.w,s.h),interpolation=cv2.INTER_AREA),0,1)
def bricks(p,x0,x1,y0,y1,rh,bw,c,lead=2.6,seed=0):
    q=np.random.default_rng(seed); y=y0; i=0
    while y<y1-2:
        h=min(rh,y1-y); x=x0-(bw*.5 if i%2 else 0)
        while x<x1-1: a,b=max(x,x0),min(x+bw,x1); p.poly([(a,y),(b,y),(b,y+h),(a,y+h)],np.array(c)*q.uniform(.86,1.08),False,lead,0,.3,8,.12); x+=bw
        y+=rh; i+=1
SKIN=[(.62,.40,.28),(.86,.64,.48),(.97,.84,.70),(1.,.94,.84)]; CREAM=[(.52,.43,.30),(.80,.72,.54),(.94,.90,.74),(1.,.98,.88)]; SKYB=[(.17,.30,.50),(.38,.55,.70),(.76,.84,.80),(.97,.95,.80)]; HAIR=[(.22,.10,.05),(.45,.23,.10),(.70,.42,.18),(.85,.62,.32)]
def border(o,L):   # the strip of small pieces round a figure
    k=1-pmask(*L.shape,[(44,64),(384,64),(384,934),(44,934)],False,0); q=lut(L,[(.42,.40,.20),(.72,.66,.34),(.92,.86,.58),(.98,.95,.78)]); return o*(1-k)+q*k
def fig_sculpt(pal=0):
    L=T('sculpt')*255/200; q=G(pmask(1000,420,[(140,125),(205,125),(208,160),(190,190),(150,190),(132,160)])[...,0],3); L=L*(1-q)+np.clip(.90+(L-G(L,14))*3.2,.35,1.05)*q; robe=[[(.46,.22,.20),(.74,.46,.38),(.90,.70,.58),(.98,.88,.78)],[(.20,.26,.42),(.42,.52,.66),(.68,.76,.82),(.90,.93,.92)]][pal]
    sky=[[(.13,.24,.42),(.30,.47,.62),(.64,.77,.78),(.95,.94,.80)],[(.20,.33,.40),(.45,.60,.58),(.80,.84,.68),(.98,.94,.74)]][pal]
    o=tint(L,sky,[([(45,215),(110,190),(110,330),(45,330)],[(.10,.22,.16),(.24,.40,.28),(.50,.62,.42),(.8,.85,.6)],False),
        ([(125,232),(165,248),(195,228),(225,260),(238,320),(250,430),(252,700),(245,860),(225,905),(150,925),(105,905),(45,900),(45,640),(52,520),(50,400),(56,300),(85,245)],robe),
        ([(62,335),(92,360),(100,440),(118,520),(134,580),(116,582),(88,545),(66,515),(52,440)],SKIN),([(242,345),(280,430),(275,470),(254,430)],SKIN),([(100,870),(128,880),(128,905),(95,908)],SKIN),
        ([(128,120),(168,96),(212,120),(214,150),(196,180),(182,225),(160,245),(128,222),(118,160)],SKIN),([(120,190),(114,150),(130,108),(168,94),(210,112),(218,140),(200,138),(180,118),(156,128),(144,160),(134,200)],HAIR),
        ([(262,190),(275,150),(300,132),(322,150),(320,180),(345,215),(352,255),(330,265),(330,330),(325,360),(312,430),(290,440),(283,360),(262,340),(250,280)],[(.60,.58,.50),(.80,.79,.70),(.95,.94,.86),(1.,1.,.95)]),([(318,362),(362,485),(256,510),(284,440),(310,430)],[(.36,.42,.40),(.58,.64,.58),(.80,.84,.74),(.94,.95,.86)]),
        ([(256,512),(362,512),(362,722),(294,726),(290,860),(270,918),(248,918),(256,700)],[(.36,.32,.40),(.56,.52,.60),(.78,.74,.76),(.93,.90,.88)],False),([(296,728),(362,722),(362,930),(272,930),(292,862)],[(.40,.36,.26),(.62,.56,.40),(.82,.76,.58),(.95,.91,.76)],False),([(45,900),(140,925),(240,905),(262,930),(45,932)],[(.10,.16,.08),(.25,.36,.16),(.5,.6,.3),(.8,.8,.5)],False)])
    return border(o,L)
def fig_lyre(pal=0):
    L=T('lyre')*255/200; robe=[[(.52,.36,.12),(.80,.62,.28),(.94,.82,.50),(.99,.94,.74)],[(.30,.40,.26),(.54,.64,.42),(.78,.84,.62),(.94,.96,.82)]][pal]; mant=[[(.10,.17,.40),(.22,.33,.60),(.42,.54,.76),(.7,.78,.88)],[(.42,.08,.09),(.66,.18,.16),(.84,.42,.34),(.95,.7,.6)]][pal]
    o=tint(L,[(.16,.26,.34),(.36,.52,.58),(.74,.82,.72),(.98,.94,.74)],[([(45,440),(125,470),(120,930),(45,930)],[(.07,.16,.13),(.20,.36,.26),(.52,.68,.56),(.9,.94,.8)],False),([(360,430),(385,430),(385,930),(340,930)],[(.06,.13,.08),(.16,.28,.14),(.4,.5,.25),(.8,.8,.5)],False),
        ([(80,325),(120,265),(180,215),(215,240),(200,300),(150,350),(140,420),(125,465),(95,465),(75,400)],[(.55,.50,.44),(.80,.77,.68),(.95,.93,.85),(1.,1.,.96)]),([(150,410),(235,425),(330,500),(330,660),(300,800),(290,905),(180,915),(100,920),(130,870),(122,700),(135,520)],robe),([(235,425),(320,430),(326,500),(322,640),(318,740),(295,802),(262,740),(240,660)],mant),([(235,425),(318,440),(318,566),(236,566)],mant,False),([(325,340),(362,360),(358,640),(350,740),(345,900),(290,905),(300,745),(325,560)],[(.44,.24,.20),(.70,.44,.34),(.86,.66,.52),(.96,.86,.74)]),
        ([(188,300),(225,235),(256,215),(262,255),(262,322),(225,370),(190,350)],mant),([(142,345),(190,345),(190,405),(145,412)],mant),([(192,365),(250,330),(330,340),(330,400),(290,432),(230,415)],[(.40,.25,.09),(.64,.44,.18),(.85,.68,.36),(.97,.88,.62)]),
        ([(255,155),(286,158),(284,200),(290,310),(238,325),(262,260)],[(.40,.25,.09),(.68,.47,.18),(.88,.70,.36),(.97,.88,.62)]),([(300,140),(336,140),(346,200),(338,315),(285,320),(305,270),(318,200)],[(.40,.25,.09),(.68,.47,.18),(.88,.70,.36),(.97,.88,.62)]),
        ([(166,140),(180,120),(215,130),(225,180),(212,225),(192,232),(186,205),(166,185)],SKIN),([(166,128),(195,96),(240,96),(262,130),(264,205),(240,212),(225,180),(210,140),(190,126),(172,150)],HAIR)])
    return border(o,L)
def flipfig(o): return o[:,::-1]
def base_from(o,bg):   # keep the border of a real pane, empty the middle
    p=Pane(420,1000,2); p.C[:]=cv2.resize(o.astype('f4'),(840,2000),interpolation=cv2.INTER_LINEAR); p.poly([(46,66),(382,66),(382,932),(46,932)],bg,False,0); return p
def reframe(p,o): r=p.done(); k=pmask(1000,420,[(46,66),(382,66),(382,932),(46,932)],False,.8); return r*k+o*(1-k)
def fig_music(cs):
    p=base_from(cs,(.80,.87,.86)); bricks(p,226,383,66,745,58,104,(.80,.77,.70),2.6,4); p.poly([(46,66),(226,66),(226,330),(46,330)],(.62,.78,.86),False,3,1,.3,30,.1,(.93,.93,.78)); p.poly([(46,330),(140,300),(150,560),(46,600)],(.62,.70,.46),False,3,0,.4)
    p.poly([(46,470),(130,450),(150,700),(110,840),(46,900)],(.36,.09,.10),True,3.5,1,.7,18,.4); [p.tr([(60+i*17,470),(64+i*15,640),(58+i*11,850)],3,(.12,.02,.03),.6,2) for i in range(5)]
    p.poly([(46,820),(383,742),(383,932),(46,932)],(.20,.22,.26),False,3); [p.ln([(383-i*62,742+i*14),(383-i*62-90,932)],2.2,True) for i in range(6)]; [p.ln([(46,850+j*30),(383,775+j*42)],2.2,True) for j in range(3)]; p.poly([(286,430),(312,430),(318,752),(292,758)],(.25,.17,.11),False,3)
    W_=(.93,.90,.80); R1=[(198,212),(150,236),(126,300),(124,360),(150,440),(142,560),(138,690),(104,820),(58,900),(120,922),(210,914),(292,922),(304,890),(296,740),(304,560),(276,440),(296,330),(262,246),(230,212)]; p.poly(R1,W_,True,4,0,.22,26,.34,(.90,.84,.74))
    for a,b,c_ in(((176,440),(160,650),(84,896)),((200,440),(192,660),(140,905)),((220,440),(222,680),(198,905)),((240,440),(254,680),(248,905)),((258,440),(280,640),(284,905))): p.tr([a,((a[0]+b[0])/2-4,540),b,((b[0]+c_[0])/2+6,790),c_],(2,5,9),(.50,.44,.52),.55,2.2); p.lite([(a[0]+8,a[1]),(b[0]+10,b[1]),(c_[0]+14,c_[1])],5)
    p.poly([(150,430),(214,452),(276,428),(280,452),(214,478),(148,456)],(.78,.56,.20),True,3); p.poly([(150,240),(200,226),(262,250),(272,330),(214,440),(152,432),(128,340)],(.44,.56,.70),True,3.5,0,.3,20,.35); [p.tr([(170+i*22,250),(168+i*20,340),(176+i*16,424)],(2,4,3),(.16,.22,.36),.5,2) for i in range(5)]
    p.poly([(126,330),(150,316),(210,322),(262,330),(272,344),(256,354),(200,352),(146,362)],(.93,.76,.62),True,3.5,0,.12); p.poly([(296,330),(312,360),(318,398),(300,420),(284,412),(290,380),(280,346)],(.93,.76,.62),True,3.5,0,.12)
    p.paste(cs,[(160,247),(128,222),(114,160),(128,110),(168,93),(212,112),(220,150),(200,190),(188,224)],(212,170),3.5,.86,False,.16,(168,172))
    p.poly([(238,206),(246,200),(338,352),(356,372),(330,388),(322,366)],(.34,.17,.07),True,3.5); [p.tr([(250+i*24,226+i*40),(262+i*24,218+i*40)],4,(.95,.78,.35),.95,.5) for i in range(4)]; p.poly([(246,322),(272,318),(282,338),(268,352),(246,346)],(.95,.79,.65),True,2.6); p.poly([(290,398),(316,392),(322,410),(304,424),(288,416)],(.95,.79,.65),True,2.6)
    p.ln([(46,335),(383,335)],4,True); p.ln([(46,642),(383,642)],4,True); return reframe(p,cs)
def fig_dance(cl):
    p=base_from(cl,(.84,.88,.80)); bricks(p,46,383,66,345,70,68,(.80,.87,.80),3,9); p.poly([(46,345),(383,345),(383,745),(46,745)],(.09,.23,.33),False,3.5,1,.8); [p.tr([(60+i*26,345),(66+i*26,560),(60+i*26,745)],5,(.03,.09,.16),.6,3) for i in range(13)]
    p.poly([(46,745),(383,745),(383,932),(46,932)],(.23,.15,.12),False,3.5); [p.ln([(46+i*84-20,932),(80+i*66,745)],2.2,True) for i in range(6)]; [p.ln([(46,y),(383,y)],2.2,True) for y in(790,850)]
    p.poly([(164,770),(190,768),(178,850),(160,890),(146,914),(120,914),(128,896),(150,868)],(.94,.77,.62),True,3.5,0,.12); p.poly([(238,770),(268,766),(252,830),(240,866),(236,886),(206,884),(214,868),(232,840)],(.94,.77,.62),True,3.5,0,.12)
    p.poly([(200,430),(256,430),(300,520),(352,498),(382,540),(366,612),(318,650),(306,770),(250,792),(170,796),(96,768),(56,742),(70,668),(50,600),(62,548),(118,556),(160,500)],(.90,.52,.30),True,4,0,.3,26,.4,(.96,.78,.48))
    for P in([(208,440),(160,560),(80,600)],[(212,440),(170,620),(74,700)],[(218,440),(186,640),(110,762)],[(226,440),(208,640),(176,790)],[(236,440),(248,640),(240,788)],[(244,440),(280,620),(296,768)],[(250,440),(300,560),(360,600)],[(252,440),(310,530),(372,540)]): p.tr(P,(2,7,11),(.52,.18,.10),.55,2.6); p.lite([(a+9,b+6) for a,b in P],5,(1.,.93,.70),.5)
    p.poly([(182,262),(232,244),(280,262),(276,340),(262,430),(200,430),(186,340)],(.96,.90,.74),True,3.5,0,.24,20,.3); [p.tr([(200+i*17,262),(202+i*15,340),(206+i*12,425)],(2,3,2),(.6,.45,.3),.5,1.8) for i in range(5)]; p.poly([(196,412),(262,412),(266,442),(196,442)],(.36,.16,.36),True,3)
    p.poly([(184,264),(150,300),(118,350),(82,430),(74,466),(98,498),(116,500),(112,470),(108,448),(148,372),(190,318)],(.95,.79,.64),True,3.5,0,.12); p.poly([(278,262),(312,304),(342,366),(362,426),(350,468),(328,492),(314,480),(334,436),(312,376),(272,322)],(.95,.79,.64),True,3.5,0,.12)
    p.poly([(76,470),(100,500),(120,552),(72,562),(52,520)],(.96,.80,.52),True,3); p.poly([(352,466),(376,494),(380,520),(336,512),(326,492)],(.96,.80,.52),True,3)
    p.paste(cl,[(210,240),(184,206),(162,180),(164,130),(196,94),(242,94),(266,132),(266,206),(238,226)],(230,168),3.5,.92,True,-.10,(212,168)); [cv2.circle(p.C,(int((206+i*9)*2),int((118+abs(i-3)*3)*2)),9,(.90,.35,.35) if i%2 else (.98,.86,.5),-1,cv2.LINE_AA) for i in range(7)]
    p.ln([(46,335),(383,335)],4,True); p.ln([(46,642),(383,642)],4,True); return reframe(p,cl)
def fig_paint():       # the lyre player turned round, a palette and brushes in her hands
    o=flipfig(fig_lyre(1)); p=Pane(420,1000,2); p.C[:]=cv2.resize(o.astype('f4'),(840,2000)); p.poly([(68,128),(132,128),(158,190),(180,250),(176,322),(66,322),(58,240)],(.24,.40,.56),True,3,1,.3,8,0)
    for i,(x,y) in enumerate(((84,150),(102,138),(122,146),(140,160))): p.ln([(118+i*5,345),(x,y+26)],3.2,True); p.poly([(x-5,y+24),(x-3,y-4),(x+4,y-6),(x+6,y+24)],[(.75,.15,.12),(.16,.36,.66),(.92,.72,.2),(.95,.93,.85)][i],True,2)
    p.poly([(64,372),(88,338),(150,326),(210,340),(236,374),(214,410),(166,414),(140,398),(110,418),(74,408)],(.78,.55,.28),True,4,0,.25); [p.poly([(x+10*math.cos(t),y+8*math.sin(t)) for t in np.linspace(0,6.28,8)[:-1]],c,True,1.6) for x,y,c in((92,362,(.80,.14,.12)),(120,350,(.95,.74,.18)),(150,346,(.18,.40,.70)),(180,352,(.24,.52,.26)),(206,372,(.96,.95,.88)))]
    p.poly([(176,384),(206,380),(214,398),(190,408),(172,400)],(.95,.79,.65),True,2.4); p.ln([(6,331),(414,331)],4,True); p.ln([(6,642),(414,642)],4,True); r=p.done(); return r
def fig_arch():        # the sculptor turned round, a small domed temple in place of the statue
    o=flipfig(fig_sculpt(1)); p=Pane(420,1000,2); p.C[:]=cv2.resize(o.astype('f4'),(840,2000)); p.poly([(58,170),(80,140),(112,130),(146,140),(166,170),(174,250),(172,380),(164,508),(58,508)],(.30,.47,.60),False,3,1,.3,8,0,(.90,.88,.68))
    st=(.93,.90,.80); p.poly([(60,478),(164,478),(164,508),(60,508)],st,False,3); p.poly([(68,456),(156,456),(156,478),(68,478)],np.array(st)*.95,False,3); [p.poly([(x,330),(x+11,330),(x+12,456),(x-1,456)],st,False,2.4,0,.1,4,.3) for x in(74,95,117,139)]; p.poly([(66,310),(158,310),(158,330),(66,330)],np.array(st)*.96,False,3); p.poly([(76,310),(80,268),(96,236),(112,226),(128,236),(144,268),(148,310)],(.38,.58,.56),True,3.2); [p.tr([(112,228),(112+i*16,262),(112+i*17,308)],2,(.1,.2,.2),.6,.8) for i in(-1.5,-.5,.5,1.5)]; p.poly([(106,204),(118,204),(119,228),(105,228)],st,False,2.4); p.tr([(112,204),(112,184)],3,(.8,.6,.2),.9,.5)
    p.ln([(6,330),(414,330)],4,True); p.ln([(6,636),(414,636)],4,True); return p.done()

ROND=[(.40,.46,.34),(.68,.73,.55),(.91,.92,.74),(.98,.97,.86)]; LEAF=[(.085,.20,.36),(.21,.40,.55),(.74,.77,.46),(.97,.95,.76)]; ROSE=[(.42,.11,.13),(.76,.36,.32),(.96,.76,.62),(1.,.93,.84)]; GOLD=[(.42,.30,.08),(.80,.62,.22),(.95,.84,.46),(.99,.95,.75)]
def ship_ground():
    """the port window as photographed: leading and painting are the plate's, colours mine. 1920 x 1890 px, 300 to the foot, centre x 960"""
    L=T('ship')*255/200; H,W=L.shape; X=lambda a:960+(a-680)*1.5; Y=lambda b:b*1.5-30; o=lut(L,ROND,.46)
    head=[(X(a),Y(b)) for a,b in((118,362),(165,358),(230,322),(330,232),(420,165),(520,125),(610,106),(680,104),(750,106),(840,126),(940,168),(1040,240),(1130,322),(1200,362),(1212,366),(1212,1186),(118,1186))]
    k=pmask(H,W,head,False,2.); o=o*(1-k)+lut(L,LEAF,.52)*k
    for a,b in((568,178),(388,262),(258,388),(202,552),(197,737),(258,900),(385,1030),(203,1083),(566,1115),(770,180),(948,262),(1078,395),(1137,560),(1140,745),(1075,905),(942,1033),(1133,1092),(765,1115)): m=np.zeros((H,W),'f4'); cv2.circle(m,(int(X(a)),int(Y(b))),46,1.,-1,cv2.LINE_AA); m=G(m,2)[...,None]; o=o*(1-m)+lut(L,ROSE)*m
    m=np.zeros((H,W),'f4'); line(m,[*head,head[0]],13,1.,1,straight=True); m=G(m,1.5)[...,None]; return o*(1-m)+lut(L,GOLD)*m
def med_port():
    L=(T('ship')*255/200)[945-630:945+630,960-630:960+630]; SAIL=[(.52,.40,.24),(.80,.70,.50),(.95,.90,.74),(1.,.98,.89)]; RED=[(.42,.06,.06),(.70,.14,.11),(.92,.72,.62),(1.,.96,.90)]
    o=tint(L,[(.16,.25,.44),(.36,.50,.68),(.70,.80,.82),(.98,.93,.74)],[([(60,870),(1200,870),(1200,1260),(60,1260)],[(.06,.22,.26),(.16,.40,.42),(.44,.66,.62),(.88,.93,.80)],False),([(70,625),(190,640),(175,770),(232,850),(150,872),(70,860)],[(.42,.24,.12),(.68,.46,.26),(.88,.72,.48),(.98,.92,.74)]),
        ([(350,180),(440,375),(528,555),(670,868),(520,815),(355,808),(336,735),(362,610),(372,420)],SAIL),([(704,195),(790,415),(838,540),(830,640),(786,830),(675,868),(632,735),(668,620),(698,440)],SAIL),([(848,555),(948,850),(806,815)],SAIL),([(872,538),(1064,840),(950,840)],SAIL),([(176,462),(290,640),(352,812),(300,782),(148,776),(200,640),(204,545)],SAIL),
        ([(372,158),(470,175),(560,195),(580,240),(620,305),(684,345),(676,374),(632,330),(630,405),(604,412),(606,330),(520,300),(480,255),(505,228),(370,205)],RED),([(700,186),(800,195),(890,235),(915,300),(1020,350),(1035,415),(1005,420),(985,350),(975,470),(950,470),(930,370),(850,290),(845,240),(712,228)],[(.10,.20,.46),(.32,.44,.68),(.90,.86,.70),(1.,.97,.86)]),([(200,440),(310,440),(352,510),(352,552),(330,548),(320,480),(200,478)],[(.50,.30,.05),(.82,.60,.16),(.96,.84,.46),(1.,.95,.76)]),([(284,545),(350,590),(352,618),(290,606)],RED),([(536,362),(600,420),(636,545),(600,470),(538,410)],RED),([(860,432),(905,462),(928,540),(890,515),(856,490)],RED),
        ([(236,872),(395,935),(560,945),(735,935),(880,898),(820,1000),(520,992),(250,952)],[(.20,.085,.04),(.36,.17,.08),(.56,.31,.16),(.8,.6,.4)]),([(170,785),(240,800),(380,850),(600,900),(720,880),(985,870),(985,882),(735,936),(560,948),(395,936),(240,876)],[(.34,.17,.05),(.66,.42,.14),(.90,.72,.36),(.99,.92,.70)]),([(600,898),(705,880),(712,934),(600,945)],[(.12,.26,.16),(.30,.48,.28),(.66,.78,.5),(.95,.95,.8)])],.46)
    for a,b in((400,325),(405,480),(440,562),(385,655),(468,655),(405,738),(490,740),(570,750),(430,772),(596,812),(364,565)): m=np.zeros(L.shape,'f4'); cv2.rectangle(m,(a-8,b-21),(a+8,b+21),1.,-1); cv2.rectangle(m,(a-20,b-9),(a+20,b+9),1.,-1); m=(G(m,2.5)*np.clip((L-.45)*6,0,1)*np.clip((.93-L)*7,0,1))[...,None]*.9; o=o*(1-m)+np.array((.74,.17,.13))*m
    return cv2.resize(o[72:1188,72:1188],(680,680),interpolation=cv2.INTER_AREA)
def seascape(p,hz,sky,sea,seed,W=680,H=680,n=9,lead=3):
    q=np.random.default_rng(seed); p.poly([(-5,-5),(W+5,-5),(W+5,H+5),(-5,H+5)],sky[0],False,0)
    y=-10
    for i in range(n):   # cloud bands, bluer above, paler to the horizon
        h=hz/n*q.uniform(.8,1.3); t=min(1,max(0,y/hz)); c=np.array(sky[0])*(1-t)+np.array(sky[1])*t; c=c if i%2 else c*.80+np.array((1.,.97,.86))*.20; P=[(-10,y)]+[(W*j/6,y+q.uniform(-h*.35,h*.35)) for j in range(1,6)]+[(W+10,y)]; p.poly([*P,(W+10,hz+4),(-10,hz+4)],c,False if 0 else True,lead,1 if i%3==0 else 0,.34,40,.10); y+=h
    for i in range(3): x,yy=q.uniform(W*.1,W*.9),q.uniform(hz*.15,hz*.75); w=q.uniform(70,130)*W/680; e=H/680*(.62 if H<600 else 1); p.poly([(x-w,yy),(x-w*.6,yy-24*e),(x-w*.1,yy-34*e),(x+w*.4,yy-22*e),(x+w,yy+2*e),(x+w*.3,yy+14*e),(x-w*.5,yy+12*e)],np.array((.97,.95,.88))*q.uniform(.86,1.),True,lead,0,.24)
def waves(p,y0,sea,seed,W=680,H=680,rows=6,lead=3):
    q=np.random.default_rng(seed); y=y0; r=0
    while y<H:
        d=(16+r*9)*H/680; w=W/(4.2-.3*min(r,6)); x=-w*q.uniform(.1,.9)
        while x<W+w: c=np.array(sea[0])*(1-r/rows)+np.array(sea[1])*(r/rows) if r<rows else np.array(sea[1]); p.poly([(x,y+d*.5),(x+w*.35,y-d*.15),(x+w*.7,y+d*.1),(x+w*1.02,y+d*.55),(x+w,y+d*2.2),(x,y+d*2.2)],c*q.uniform(.82,1.16),True,lead,0,.5,10,.2); p.lite([(x+w*.15,y+d*.35),(x+w*.45,y+d*.02),(x+w*.8,y+d*.3)],3.5,(.95,.98,.9),.55,1.4); x+=w
        y+=d; r+=1
def ring_glass(p,r0=334,w=17,c=(.93,.80,.42),cx=340,cy=340,n=26):
    m=np.zeros(p.L.shape,'f4'); yy,xx=np.mgrid[:p.h*p.k,:p.w*p.k]/float(p.k); d=np.hypot(xx-cx,yy-cy); k=np.clip((d-(r0-w))*2,0,1)*np.clip((r0-d)*2,0,1); p.L*=1-k; p.C[:]=p.C*(1-k[...,None])+(np.array(c)*(.85+.3*p.n[0][...,None]))*k[...,None]
    for rr in(r0-w,): p.L[:]=np.maximum(p.L,np.clip(2.2-np.abs(d-rr),0,1))
    for i in range(n): a=i*2*np.pi/n+.1; p.ln([(cx+(r0-w)*math.cos(a),cy+(r0-w)*math.sin(a)),(cx+r0*math.cos(a),cy+r0*math.sin(a))],3,True)
def sail(p,P,c,cross=None,seams=5): p.poly(P,c,True,4,1,.22,34,.26); a,b,c_,d=[np.array(P[i],float) for i in(0,2,4,6)] if len(P)>=8 else [np.array(x,float) for x in P[:4]]; [p.tr([a+(b-a)*t,(a+(b-a)*t+d+(c_-d)*t)/2+(4,0),d+(c_-d)*t],1.8,(.52,.40,.26),.55,.8) for t in np.linspace(0,1,seams+2)[1:-1]]
def flag(p,x,y,l,c1,c2,sg=1,w=13): 
    top=[(x,y),(x+sg*l*.25,y-10),(x+sg*l*.5,y+4),(x+sg*l*.75,y-8),(x+sg*l,y+6)]; p.poly([*top,*[(a,b+w*(1-.12*i)) for i,(a,b) in enumerate(top)][::-1]],c1,True,3,0,.1); p.tr([(a,b+w*.5) for a,b in top],w*.30,c2,.95,.6)
def med_aft():         # a great ship of about 1500 under courses and topsails: the subject is what the photographs show, the drawing is mine
    p=Pane(680,680,2); seascape(p,452,((.36,.56,.74),(.96,.90,.68)),0,31); p.poly([(-5,430),(70,404),(120,414),(170,396),(240,424),(330,432),(330,456),(-5,456)],(.52,.60,.62),True,3); waves(p,446,((.20,.48,.50),(.08,.28,.40)),7)
    br=(.38,.20,.10); go=(.86,.64,.24); wh=(.96,.92,.80)
    for x0,x1,y0,y1 in((196,190,500,196),(300,306,500,84),(438,448,500,118)): p.poly([(x0-6,y0),(x1-3,y1),(x1+3,y1),(x0+6,y0)],br,False,3)
    p.poly([(520,440),(622,352),(628,360),(536,456)],br,False,3)
    sail(p,[(240,120),(306,126),(368,118),(380,160),(392,210),(312,200),(226,212),(236,166)],wh); sail(p,[(214,230),(306,238),(404,228),(420,290),(424,352),(310,336),(192,356),(202,292)],wh); sail(p,[(396,150),(446,156),(500,148),(508,184),(518,226),(452,218),(384,226),(392,190)],wh); sail(p,[(378,246),(450,252),(524,244),(540,298),(546,350),(456,338),(364,350),(374,300)],wh)
    p.poly([(250,276),(262,276),(262,262),(276,262),(276,276),(330,276),(330,290),(276,290),(276,322),(262,322),(262,290),(250,290)],wh,False,0) if 0 else None
    for x,y,s_ in((306,284,30),(452,292,24)): p.poly([(x-s_*.26,y-s_),(x+s_*.26,y-s_),(x+s_*.26,y-s_*.26),(x+s_,y-s_*.26),(x+s_,y+s_*.26),(x+s_*.26,y+s_*.26),(x+s_*.26,y+s_),(x-s_*.26,y+s_),(x-s_*.26,y+s_*.26),(x-s_,y+s_*.26),(x-s_,y-s_*.26),(x-s_*.26,y-s_*.26)],(.74,.16,.12),False,2.6)
    p.poly([(120,214),(196,300),(250,392),(150,384),(108,390)],np.array(wh)*.97,True,4,1,.2); p.ln([(104,196),(256,396)],4)
    p.poly([(94,372),(196,384),(206,430),(420,440),(470,404),(560,398),(552,430),(520,482),(476,528),(200,532),(140,500),(110,440)],(.42,.20,.09),True,4,0,.3,20,.4); p.poly([(98,376),(196,388),(204,414),(108,404)],go,False,3); p.poly([(470,406),(556,400),(546,424),(470,428)],go,False,3); p.poly([(116,446),(206,452),(420,462),(536,440),(528,456),(420,480),(206,470),(122,464)],go,True,3)
    for i in range(7): p.poly([(140+i*11,410),(147+i*11,410),(147+i*11,426),(140+i*11,426)],(.12,.10,.10),False,1.4)
    for i in range(9): cv2.circle(p.C,(int((226+i*32)*2),int(494*2)),11,(.12,.09,.08),-1,cv2.LINE_AA)
    for a,b in(((306,120),(150,440)),((306,120),(400,440)),((448,140),(520,410)),((448,140),(622,352)),((306,120),(448,140))): p.tr([a,b],1.6,(.12,.08,.05),.9,.4,True)
    flag(p,306,72,150,(.78,.16,.13),(.96,.90,.76)); flag(p,448,106,130,(.18,.32,.62),(.96,.86,.5)); flag(p,190,188,70,(.92,.72,.26),(.70,.16,.12))
    for y in(506,): p.lite([(110,y+20),(220,y+30),(360,y+26),(500,y+20),(560,y+8)],7,(1.,1.,.95),.9,1.6)
    p.ln([(0,224),(680,224)],5,True); p.ln([(0,496),(680,496)],5,True); ring_glass(p); return p.done()
def med_stb():         # my own subject, no photograph shows this window: a Norse ship
    p=Pane(680,680,2); seascape(p,440,((.42,.50,.70),(.98,.82,.56)),0,55); p.poly([(420,360),(470,300),(520,322),(560,262),(620,310),(690,290),(690,446),(420,446)],(.40,.42,.56),True,3.5,0,.3,20,.25,(.62,.60,.58)); p.poly([(560,262),(590,290),(570,306),(548,290)],(.95,.95,.95),True,2.6); waves(p,434,((.24,.46,.56),(.06,.24,.36)),17)
    p.poly([(322,128),(330,128),(334,500),(320,500)],(.40,.22,.10),False,3); st=[(.92,.88,.76),(.74,.18,.13)]
    P=lambda t,v:(168+t*320+(18*math.sin(v*np.pi))*(1-0*t),156+v*236+math.sin(t*np.pi)*(-16+34*v))
    for i in range(8): a,b=i/8,(i+1)/8; p.poly([P(a,v) for v in np.linspace(0,1,7)]+[P(b,v) for v in np.linspace(1,0,7)],st[i%2],False,3,1,.24,30,.2)
    p.ln([(156,150),(328,136),(500,152)],7); p.poly([(94,330),(110,322),(120,350),(118,420),(160,452),(330,470),(500,452),(548,410),(552,336),(538,300),(560,288),(588,306),(578,326),(580,400),(552,470),(500,512),(330,528),(160,512),(100,462),(88,400)],(.44,.23,.10),True,4,0,.3,20,.4); [p.tr([(108,430+i*20),(200,474+i*14),(330,484+i*14),(470,472+i*14),(560,424+i*16)],2,(.16,.07,.03),.8,.8) for i in range(3)]
    for i in range(9): x=160+i*42; y=452+14*math.sin((i+.5)/9*np.pi); c=[(.80,.18,.14),(.94,.76,.30),(.20,.38,.62)][i%3]; p.poly([(x+19*math.cos(t),y+19*math.sin(t)) for t in np.linspace(0,2*np.pi,15)[:-1]],c,True,3); cv2.circle(p.C,(int(x*2),int(y*2)),9,(.92,.88,.7),-1,cv2.LINE_AA)
    for i in range(8): x=176+i*42; p.ln([(x,478),(x-34,566)],3.4,True)
    for a,b in(((326,130),(112,330)),((326,130),(560,300))): p.tr([a,b],1.6,(.12,.08,.05),.9,.4,True)
    flag(p,326,112,110,(.92,.72,.26),(.70,.16,.12)); p.lite([(90,500),(220,536),(360,540),(500,528),(590,486)],7,(1.,1.,.95),.85,1.6); p.ln([(0,224),(680,224)],5,True); p.ln([(0,488),(680,488)],5,True); ring_glass(p); return p.done()
def roundel(p,x,y,r,q):
    c=np.array([(.96,.98,.84),(.92,.97,.88),(.98,.96,.80)][q.integers(3)])*q.uniform(.95,1.03); p.poly([(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(0,2*np.pi,19)[:-1]],c,True,r*.10,0,.10,r*.5,.10); a=q.uniform(0,6.28); u,v=x+r*.14*math.cos(a),y+r*.14*math.sin(a)
    for f in(.30,.52,.74): p.tr([(u+(x-u)*f+r*f*math.cos(t+a),v+(y-v)*f+r*f*math.sin(t+a)) for t in np.linspace(0,4.6+f,14)],1.1,(.50,.56,.40),.34,.5)
    cv2.circle(p.C,(int(u*p.k),int(v*p.k)),max(2,int(r*.13*p.k)),(.62,.68,.50),-1,cv2.LINE_AA); cv2.circle(p.C,(int((u-r*.05)*p.k),int((v-r*.05)*p.k)),max(1,int(r*.06*p.k)),(1.,1.,.95),-1,cv2.LINE_AA)
def figsur(seed):      # border of a figure window with its fanlight, 2.9 x 6.3 ft at 215 px/ft: x -1.45..1.45, z 4.80..11.10
    S_=215; p=Pane(624,1355,2,(.82,.85,.68)); p.C*=(.90+.2*p.n[1])[...,None]; X=lambda x:(x+1.45)*S_; Y=lambda z:(11.10-z)*S_; q=np.random.default_rng(seed); R=.158*S_
    for x in(-1.2,1.2):
        for i in range(12): z=5.06+i*.402; roundel(p,X(x),Y(z),R,q); p.ln([(X(x)-R*1.3,Y(z+.201)),(X(x)+R*1.3,Y(z+.201))],2,True)
    for z in(5.06,9.482):
        for i in range(1,6): x=-1.2+i*.40; roundel(p,X(x),Y(z),R,q); p.ln([(X(x-.2),Y(z)-R*1.3),(X(x-.2),Y(z)+R*1.3)],2,True)
    zc=9.97; p.poly([(X(-1.45),0),(X(1.45),0),(X(1.45),Y(zc)),(X(-1.45),Y(zc))],(.80,.84,.66),False,0)
    for i in range(8): t=np.pi*(i+.55)/8.1; roundel(p,X(.885*math.cos(t)),Y(zc+.885*math.sin(t)),.150*S_,q)
    for r0,r1,n,c in((.60,.72,9,(.93,.80,.42)),): 
        for i in range(n): a,b=np.pi*i/n,np.pi*(i+1)/n; p.poly([(X(r1*math.cos(t)),Y(zc+r1*math.sin(t))) for t in np.linspace(a,b,6)]+[(X(r0*math.cos(t)),Y(zc+r0*math.sin(t))) for t in np.linspace(b,a,6)],c,False,3)
    p.poly([(X(.60*math.cos(t)),Y(zc+.60*math.sin(t))) for t in np.linspace(0,np.pi,20)],(.24,.42,.56),False,3,0,.3)
    for sg in(1,-1):
        f=lambda P:[(X(sg*a),Y(zc+b)) for a,b in P]; p.poly(f([(.06,.10),(.10,.26),(.17,.38),(.27,.40),(.36,.34),(.30,.30),(.27,.22),(.20,.13)]),(.94,.92,.72),True,3); p.poly(f([(.22,.12),(.30,.24),(.38,.31),(.47,.28),(.51,.18),(.45,.17),(.40,.08),(.30,.05)]),(.86,.88,.62),True,3); p.poly(f([(.30,.02),(.40,.07),(.50,.10),(.56,.02)]),(.94,.90,.70),True,3); p.poly(f([(.27,.40),(.36,.36),(.44,.34),(.42,.42),(.34,.47)]),(.74,.30,.26),True,3)
    p.poly([(X(a),Y(zc+b)) for a,b in((0,.14),(.075,.28),(.06,.42),(0,.55),(-.06,.42),(-.075,.28))],(.97,.94,.78),True,3); p.poly([(X(.13*math.cos(t)),Y(zc+.13*math.sin(t))) for t in np.linspace(0,np.pi,9)],(.90,.72,.34),False,3); return p.done()
def scene(p,kind,seed,w,h):
    """little landscapes for the lights of the bays (all mine; the photographs only show that there were landscapes)"""
    hz=h*.62; q=np.random.default_rng(seed); u=w/100; day=[((.40,.60,.76),(.97,.90,.70)),((.50,.62,.76),(.98,.80,.56)),((.44,.66,.72),(.95,.94,.78))][seed%3]; seascape(p,hz,day,0,seed,w,h,5,2); hill=lambda P,c:p.poly([(a*w,b*h) for a,b in P],c,True,2.4)
    if kind in(0,1,4,6,7): waves(p,hz-2,((.30,.54,.56),(.10,.32,.42)),seed,w,h,4,2)
    if kind==0: hill([(.0,.60),(.2,.50),(.42,.52),(.55,.62),(.4,.70),(0,.74)],(.44,.42,.30)); p.poly([(.20*w,.52*h),(.24*w,.30*h),(.32*w,.30*h),(.36*w,.52*h)],(.95,.93,.86),False,2.4); p.poly([(.215*w,.43*h),(.235*w,.36*h),(.325*w,.36*h),(.345*w,.43*h)],(.76,.20,.15),False,2); p.poly([(.24*w,.30*h),(.28*w,.23*h),(.32*w,.30*h)],(.30,.24,.20),False,2)
    if kind in(1,7): x=.5*w; p.poly([(x-22*u,.62*h),(x+24*u,.60*h),(x+16*u,.69*h),(x-14*u,.69*h)],(.40,.18,.09),True,2.6); p.poly([(x-2*u,.58*h),(x-2*u,.26*h),(x-24*u,.56*h)],(.96,.92,.80),True,2.4); p.poly([(x+2*u,.58*h),(x+2*u,.22*h),(x+26*u,.57*h)],(.86,.50,.26) if kind==1 else (.95,.90,.76),True,2.4)
    if kind==2: hill([(0,.56),(.3,.46),(.6,.54),(1,.44),(1,1),(0,1)],(.34,.48,.26)); hill([(0,.80),(.4,.68),(1,.76),(1,1),(0,1)],(.50,.58,.28)); p.poly([(.54*w,.56*h),(.57*w,.34*h),(.68*w,.34*h),(.71*w,.56*h)],(.92,.88,.78),False,2.4); p.poly([(.56*w,.34*h),(.625*w,.27*h),(.69*w,.34*h)],(.42,.18,.12),False,2); [p.ln([(.625*w,.345*h),(.625*w+22*u*math.cos(t),.345*h+22*u*math.sin(t))],3.,True) for t in(.6,2.17,3.74,5.31)]
    if kind==3: hill([(0,.50),(.22,.30),(.40,.46),(.62,.26),(.86,.44),(1,.38),(1,.66),(0,.66)],(.46,.50,.64)); hill([(0,.62),(.5,.56),(1,.62),(1,1),(0,1)],(.30,.44,.24)); [p.poly([((x-.10)*w,.70*h),(x*w,.36*h),((x+.10)*w,.70*h)],(.14,.32,.20),True,2.4) for x in(.16,.32,.84)]; p.poly([(.44*w,.72*h),(.56*w,.62*h),(.70*w,.72*h),(.62*w,1.*h),(.36*w,1.*h)],(.56,.72,.76),True,2.4)
    if kind==4: hill([(.40,.64),(.52,.44),(.80,.40),(1.02,.46),(1.02,.72),(.5,.70)],(.50,.44,.34)); [p.poly([(a*w,.44*h),(a*w,b*h),((a+.09)*w,b*h),((a+.09)*w,.44*h)],(.82,.74,.58),False,2.4) for a,b in((.54,.28),(.66,.20),(.80,.26))]; p.poly([(.62*w,.44*h),(.62*w,.33*h),(.90*w,.33*h),(.90*w,.44*h)],(.76,.68,.54),False,2.4)
    if kind==5: hill([(0,.60),(.3,.54),(1,.58),(1,1),(0,1)],(.42,.54,.26)); p.poly([(.30*w,.62*h),(.30*w,.50*h),(.62*w,.50*h),(.62*w,.62*h)],(.94,.90,.80),False,2.4); p.poly([(.26*w,.50*h),(.36*w,.40*h),(.58*w,.40*h),(.66*w,.50*h)],(.62,.30,.18),False,2.4); p.poly([(.70*w,.64*h),(.68*w,.40*h),(.80*w,.24*h),(.94*w,.40*h),(.90*w,.60*h)],(.24,.42,.20),True,2.4); p.poly([(.10*w,h),(.40*w,.66*h),(.50*w,.66*h),(.46*w,h)],(.86,.78,.56),True,2.4)
    if kind==6: hill([(0,.56),(.12,.40),(.30,.48),(.38,.60),(0,.66)],(.52,.40,.34)); hill([(1,.52),(.86,.44),(.74,.58),(1,.66)],(.44,.46,.50)); [cv2.ellipse(p.C,(int(x*w*p.k),int(y*h*p.k)),(int(5*u*p.k),int(1.6*u*p.k)),20,0,360,(.98,.98,.94),-1,cv2.LINE_AA) for x,y in((.44,.28),(.60,.22),(.70,.34),(.52,.40))]
def casement(w,h,kind,seed,tall=True):
    """a leaded light of the bays: pale quarries, a border of little strips, dark corner squares, an eight sided picture in a dark band"""
    p=Pane(w,h,2,(.90,.92,.80)); q=np.random.default_rng(seed); b=.115*w; n=7 if tall else 2; m=4 if tall else 5
    for i in range(m):
        for j in range(n): x0,x1=b+(w-2*b)*i/m,b+(w-2*b)*(i+1)/m; y0,y1=b+(h-2*b)*j/n,b+(h-2*b)*(j+1)/n; p.poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],np.array([(.90,.93,.83),(.93,.93,.80),(.86,.92,.86)][q.integers(3)])*q.uniform(.94,1.03),False,2.2,0,.12,8,.05)
    for i in range(5 if tall else 6): k=5 if tall else 6; [p.poly([(b+(w-2*b)*i/k,y),(b+(w-2*b)*(i+1)/k,y),(b+(w-2*b)*(i+1)/k,y+b),(b+(w-2*b)*i/k,y+b)],np.array((.93,.84,.52) if (i%2)==0 else (.74,.84,.70))*q.uniform(.95,1.03),False,2.4,0,.16,8,.06) for y in(0,h-b)]
    k=9 if tall else 3
    for j in range(k): [p.poly([(x,b+(h-2*b)*j/k),(x+b,b+(h-2*b)*j/k),(x+b,b+(h-2*b)*(j+1)/k),(x,b+(h-2*b)*(j+1)/k)],np.array((.93,.84,.52) if (j%2)==0 else (.74,.84,.70))*q.uniform(.95,1.03),False,2.4,0,.16,8,.06) for x in(0,w-b)]
    for x in(0,w-b):
        for y in(0,h-b): p.poly([(x,y),(x+b,y),(x+b,y+b),(x,y+b)],(.50,.10,.10),False,3)
    cx,cy=w/2,h/2; a,c=(.36*w,.235*h) if tall else (.27*w,.30*h); oct_=lambda k:[(cx-a*k,cy-c*k*.55),(cx-a*k*.55,cy-c*k),(cx+a*k*.55,cy-c*k),(cx+a*k,cy-c*k*.55),(cx+a*k,cy+c*k*.55),(cx+a*k*.55,cy+c*k),(cx-a*k*.55,cy+c*k),(cx-a*k,cy+c*k*.55)]
    p.poly(oct_(1.0),(.16,.30,.44),False,3.4); K=.86; sw,sh=int(2*a*K),int(2*c*K); s_=Pane(sw,sh,2); scene(s_,kind,seed,sw,sh); im=s_.C*(1-np.clip(s_.L,0,1)[...,None])+LEAD*np.clip(s_.L,0,1)[...,None]; full=np.zeros_like(p.C); x0,y0=int((cx-sw/2)*2),int((cy-sh/2)*2); full[y0:y0+sh*2,x0:x0+sw*2]=im[:sh*2,:sw*2]; m_=np.zeros(p.L.shape,'f4'); fill(m_,np.array(oct_(K))*2,1.,1,False); p.C[:]=p.C*(1-m_[...,None])+full*m_[...,None]; p.L*=1-m_; line(p.L,oct_(K),3,1.,2,straight=True,closed=True)
    [p.ln([(0,cy+sg*.0+dy),(cx-a,cy+dy)],2.4,True) or p.ln([(cx+a,cy+dy),(w,cy+dy)],2.4,True) for sg,dy in((0,0),)]; return p.done()
def lunette(w,h):      # fish scale leading round an oval
    p=Pane(w,h,2,(.88,.91,.78)); q=np.random.default_rng(3); r=w/17
    for j in range(7):
        y=h-j*r*.92
        for i in range(-1,19): x=(i+.5*(j%2))*r; p.poly([(x-r/2,y+2),(x-r/2,y-r*.45),(x-r*.36,y-r*.86),(x,y-r*1.02),(x+r*.36,y-r*.86),(x+r/2,y-r*.45),(x+r/2,y+2)],np.array([(.90,.93,.80),(.94,.90,.70),(.80,.89,.80)][q.integers(3)])*q.uniform(.92,1.04),False,2.2,0,.16,8,.14)
    p.poly([(w/2+w*.085*math.cos(t),h*.60+h*.24*math.sin(t)) for t in np.linspace(0,2*np.pi,17)[:-1]],(.94,.80,.40),True,3.4); p.poly([(w/2+w*.05*math.cos(t),h*.60+h*.15*math.sin(t)) for t in np.linspace(0,2*np.pi,13)[:-1]],(.74,.22,.18),True,2.6); p.ln([(w*.33,0),(w*.33,h)],2.4,True); p.ln([(w*.67,0),(w*.67,h)],2.4,True); return p.done()
def niche(which,cl):   # 1.5 x 3.3 ft, round head; 400 x 880 px. The photographs show a sunburst over a scene to port and a seated figure under foliage to starboard; no more can be read, so the drawing is mine
    w,h=400,880; p=Pane(w,h,2)
    if which==0:
        p.poly([(-5,-5),(w+5,-5),(w+5,h+5),(-5,h+5)],(.93,.86,.62),False,0)
        for i in range(17): a=np.pi*(i/17)+np.pi; b=np.pi*((i+1)/17)+np.pi; p.poly([(200+40*math.cos(a),330+40*math.sin(a)),(200+520*math.cos(a),330+520*math.sin(a)),(200+520*math.cos(b),330+520*math.sin(b)),(200+40*math.cos(b),330+40*math.sin(b))],(.98,.90,.62) if i%2 else (.90,.66,.36),False,2.6)
        p.poly([(-5,300),(60,250),(140,280),(200,240),(280,282),(350,252),(405,300),(405,390),(-5,390)],(.94,.93,.90),True,3.4); p.poly([(-5,360),(80,320),(180,350),(300,316),(405,360),(405,430),(-5,430)],(.62,.68,.80),True,3.4); q=Pane(w,h-420,2); waves(q,10,((.30,.54,.58),(.05,.22,.34)),44,w,h-420,5,3); p.C[840:]=q.C; p.L[840:]=q.L
        p.poly([(96,560),(150,600),(280,604),(330,560),(316,640),(270,676),(150,676),(112,640)],(.44,.21,.09),True,4,0,.3,14,.4); p.poly([(206,590),(212,590),(214,380),(204,380)],(.36,.19,.09),False,3); sail(p,[(120,410),(206,400),(296,412),(304,470),(300,540),(208,524),(112,542),(116,470)],(.95,.90,.76)); flag(p,208,376,80,(.76,.17,.13),(.95,.88,.7))
    else:
        p.poly([(-5,-5),(w+5,-5),(w+5,h+5),(-5,h+5)],(.40,.60,.70),False,0,0,.3,10,0,(.94,.90,.70)); r=np.random.default_rng(6)
        for i in range(60): x,y=r.uniform(0,w),r.uniform(-10,330); p.poly([(x+r.uniform(18,34)*math.cos(t),y+r.uniform(14,26)*math.sin(t)) for t in np.linspace(0,2*np.pi,8)[:-1]],[(.22,.42,.22),(.36,.54,.26),(.54,.64,.32),(.95,.78,.74)][r.integers(4)],True,2.4)
        p.poly([(300,340),(330,330),(350,560),(372,720),(300,720),(316,560)],(.40,.26,.16),True,3); p.poly([(-5,640),(120,612),(405,640),(405,885),(-5,885)],(.40,.52,.26),True,3)
        p.poly([(150,430),(250,410),(292,470),(300,590),(270,640),(150,640),(60,700),(70,820),(220,860),(300,840),(330,700),(320,560)],(.93,.88,.74),True,4,0,.26,24,.36); p.poly([(150,560),(260,560),(300,600),(312,720),(290,838),(200,850),(80,816),(74,706),(110,620)],(.52,.36,.44),True,4,0,.3,24,.4); [p.tr([(250-i*22,580),(220-i*24,680),(230-i*30,830)],(2,6,9),(.26,.10,.22),.55,2.4) for i in range(6)]
        p.poly([(92,520),(170,488),(236,500),(240,536),(170,560),(96,556)],(.80,.56,.24),True,3.5); [p.tr([(60,512+i*5),(230,512+i*5)],1.2,(.3,.15,.05),.8,.4) for i in range(3)]; p.poly([(20,500),(96,516),(96,534),(24,520)],(.50,.28,.10),True,3); p.poly([(180,470),(236,470),(226,520),(180,528),(150,520)],(.95,.79,.65),True,2.6)
        p.paste(cl,[(188,234),(160,186),(160,130),(196,94),(244,94),(266,132),(266,208),(244,246)],(206,392),3.5,1.0,False,-.12,(212,200))
    b=[]; 
    for i in range(12): [p.poly([(x,250+i*52),(x+26,250+i*52),(x+26,302+i*52),(x,302+i*52)],(.92,.82,.48) if i%2 else (.55,.70,.62),False,2.6) for x in(0,w-26)]
    for i in range(9): a=np.pi*(1+i/9); c_=np.pi*(1+(i+1)/9); p.poly([(200+r_*math.cos(t),200+r_*math.sin(t)) for r_,t in((200,a),(200,(a+c_)/2),(200,c_),(174,c_),(174,(a+c_)/2),(174,a))],(.92,.82,.48) if i%2 else (.55,.70,.62),False,2.6)
    for i in range(6): p.poly([(26+i*58,h-26),(84+i*58,h-26),(84+i*58,h),(26+i*58,h)],(.92,.82,.48) if i%2 else (.55,.70,.62),False,2.6)
    p.ln([(0,300),(w,300)],4,True); p.ln([(0,600),(w,600)],4,True); return p.done()
if 'glass' in PART:
    S=np.zeros((2048,2048,3),'f4'); S[:]=LEAD
    def put(n,im,x,y,sh='glassA'): S[y:y+im.shape[0],x:x+im.shape[1]]=im; region(sh,n,x+1,y+1,im.shape[1]-2,im.shape[0]-2,S.shape[1],S.shape[0])
    put('ship',cv2.resize(ship_ground(),(1376,1355),interpolation=cv2.INTER_AREA),0,0); put('figsur',figsur(2),1384,0); [put(n,f(),i*683,1364) for i,(n,f) in enumerate((('med_port',med_port),('med_aft',med_aft),('med_stb',med_stb)))]; saves('sm_glassA.jpg',S,94)
    S=np.zeros((2048,2048,3),'f4'); S[:]=LEAD; cs,cl=fig_sculpt(),fig_lyre(); im=lambda a:cv2.resize(a,(408,970),interpolation=cv2.INTER_AREA)
    for i,(n,a) in enumerate((('f_sculpt',cs),('f_lyre',cl),('f_music',fig_music(cs)),('f_dance',fig_dance(cl)),('f_paint',fig_paint()))): put(n,im(a),i*410,0,'glassB')
    put('f_arch',im(fig_arch()),0,976,'glassB'); put('niche0',niche(0,cl),410,976,'glassB'); put('niche1',niche(1,cl),812,976,'glassB'); put('case0',casement(400,800,0,21),1216,976,'glassB'); put('case1',casement(400,800,2,22),1620,976,'glassB'); put('top0',casement(400,232,1,23,False),1216,1782,'glassB'); put('top1',casement(400,232,3,24,False),1620,1782,'glassB'); saves('sm_glassB.jpg',S,94); keep()
if 'bay' in PART:
    S=np.zeros((1024,2048,3),'f4'); S[:]=LEAD
    def put(n,im,x,y,sh='bay'): S[y:y+im.shape[0],x:x+im.shape[1]]=im; region(sh,n,x+1,y+1,im.shape[1]-2,im.shape[0]-2,S.shape[1],S.shape[0])
    for i,(k,k2) in enumerate(((3,6),(4,0),(5,7),(6,5))): put(f'case{i+2}',cv2.resize(casement(400,800,k,31+i),(330,660),interpolation=cv2.INTER_AREA),i*334,0); put(f'top{i+2}',cv2.resize(casement(400,232,k2,41+i,False),(330,191),interpolation=cv2.INTER_AREA),i*334,664)
    put('lunette',lunette(700,226),1340,0)
    # burning coal for the grate (it shines like the glass): cool and nearly black on the left, hot on the right
    from scipy.spatial import cKDTree
    n=512; q=np.random.default_rng(9); P=q.uniform(-20,n+20,(230,2)); yy,xx=np.mgrid[:n,:n].astype('f4'); wx,wy=fbm(n,n,5,5,4,11)*26,fbm(n,n,5,5,4,12)*26; d,i=cKDTree(P).query(np.stack([xx+wx-13,yy+wy-13],-1).reshape(-1,2),k=2); e=(d[:,1]-d[:,0]).reshape(n,n); tn=q.uniform(.45,1.5,230)[i[:,0]].reshape(n,n); h=np.clip(xx/n*1.15-.05+.5*(fbm(n,n,4,4,4,13)-.5),0,1); g=np.clip(1-e/(3.+13*h),0,1)*np.clip(h*1.6,0,1); ash=fbm(n,n,30,30,4,14)
    o=np.array((.020,.017,.016))*(tn*(.6+.9*ash))[...,None]+np.array((.42,.045,.006))*(h**2.2*tn*.9)[...,None]+np.stack([.72*g**.8,.155*g**1.4,.012*g**2.3],-1)+np.array((.22,.20,.03))*(g**4*h)[...,None]; put('ember',np.clip(o,0,1)**(1/2.2),1345,300)
    # silk shade of the writing table lamps, 40 pleats, lit from inside, and its knotted fringe (form after Rau's plate, colour my own)
    h,w=134,1000; u=(np.arange(w)+.5)/w*40; pl=.5+.5*np.cos(2*np.pi*u); v=((np.arange(h)+.5)/h)[:,None]; gl=np.exp(-((v-.62)/.42)**2); wv=fbm(h,w,60,300,2,21); k=((.42+.62*gl)*(.70+.34*pl[None])*(.93+.14*wv))[...,None]; c=np.array((1.,.74,.40))*k+np.array((.10,.10,.10))*(gl*pl[None])[...,None]*k; c[:6]*=.55; c[-5:]*=.6; put('shade',np.clip(c,0,1)**(1/2.2),4,862)
    h,w=44,800; q=np.random.default_rng(4); th=np.abs(np.sin(np.pi*(np.arange(w)+.5)/w*220))**.7; tn=np.repeat(q.uniform(.7,1.15,220),4)[:w]; v=(np.arange(h)+.5)/h; k=(th*tn)[None]*np.where(v<.22,1.05,.80-.25*v)[:,None]; k[int(.20*h):int(.27*h)]*=.45; c=np.array((.60,.36,.13))*k[...,None]; put('fringe',np.clip(c,0,1)**(1/2.2),1020,862); saves('sm_bay.jpg',S,94); keep()

# ---------------------------------------------------------------- floor: linoleum tiles set cornerwise, 16 in, shape measured from Rau's plate (20 tiles averaged). 1.886 ft repeat
SR=lambda *c:(np.array(c,'f4')/255)**2.2
if 'floor' in PART:
    n=2048; y,x=np.mgrid[:n,:n].astype('f4')/n*2-1; o=np.abs(x)+np.abs(y)>1; a=np.where(o,x-np.sign(x),x); b=np.where(o,y-np.sign(y),y); r=np.hypot(a,b); t=np.degrees(np.arctan2(np.abs(b),np.abs(a))); t=np.minimum(t,90-t); s1=np.abs(a)+np.abs(b)
    quat=np.interp(t,[0,3,8,13.8,18,27,35.8,41,45],[.66,.625,.575,.546,.512,.470,.444,.405,.354]); star=np.interp(t,[0,4,10,17,26,35,41,45],[.395,.372,.340,.309,.268,.233,.202,.177]); m=np.zeros((n,n),'f4'); m[s1>.785]=1; m[r<quat]=1; m[r<star]=0; m[r<.125]=1; m=np.where(o,1-m,m); m=cv2.resize(G(m,1.),(1024,1024),interpolation=cv2.INTER_AREA)
    k=1024; mo=fbm(k,k,60,60,3,101); mo2=fbm(k,k,5,5,4,102); red=SR(152,64,50); blu=SR(46,96,110); c=red*m[...,None]+blu*(1-m[...,None]); c*=(.86+.20*mo+.12*(mo2-.5))[...,None]; e=cv2.resize((np.abs(s1-1)<.0045).astype('f4'),(k,k),interpolation=cv2.INTER_AREA)[...,None]; save('sm_floor.jpg',c*(1-.55*e),93)
# ---------------------------------------------------------------- embossed leather, delicate green. The pattern is the real one: one repeat (about 11 1/2 x 13 in) taken from the side of the winged settee in
# William Rau's plate of 1911 (Library of Congress, public domain). 'trace' finds the repeat by matching the plate with itself, straightens it and takes the mean of the two to four repeats that can be seen; it needs the
# plate at 8000 x 6039 px (its path in RAU_PLATE) and writes tex/sm_leather_h.png. 'leather' makes colour and relief from that. The colours are not from the plate: "a delicate green", White Star's brochure of 1911
if 'trace' in PART:
    from scipy.optimize import least_squares
    x0,y0=1500,3900; g=cv2.cvtColor(cv2.imread(os.environ['RAU_PLATE']),cv2.COLOR_BGR2GRAY).astype('f4')[y0:,x0:3000]; mask=np.array([(66,372),(160,352),(300,362),(420,372),(520,420),(562,500),(552,580),(518,660),(480,730),(462,790),(468,850),(478,905),(484,960),(480,1010),(158,1010),(148,960),(110,700)],float); mask=np.c_[1560+mask[:,0]/.44444-x0,3250+mask[:,1]/.44444-y0]
    M=np.zeros(g.shape,'u1'); cv2.fillPoly(M,[mask.astype(np.int32)],255); D=cv2.distanceTransform(M,cv2.DIST_L2,5); f_=(M>0).astype('f4'); lp=lambda a,q:cv2.GaussianBlur(a,(0,0),q); h=g-lp(g*f_,70)/np.maximum(lp(f_,70),1e-3); h=h/np.maximum(np.sqrt(lp(h*h*f_,90)/np.maximum(lp(f_,90),1e-3)),3); h=lp(h,1.5); A=[];B=[];T=[]
    for v,t in(((637,-50),(1,0)),((-12,752),(0,1))):
        for cy in range(80,g.shape[0]-80,45):
            for cx in range(80,g.shape[1]-80,45):
                r,q=62,70; X,Y=cx+v[0],cy+v[1]
                if D[cy,cx]<r*.9 or X-r-q<0 or Y-r-q<0 or X+r+q>=g.shape[1] or Y+r+q>=g.shape[0]: continue
                _,m,_,l=cv2.minMaxLoc(cv2.matchTemplate(h[Y-r-q:Y+r+q,X-r-q:X+r+q],h[cy-r:cy+r,cx-r:cx+r],cv2.TM_CCOEFF_NORMED)); ex,ey=X-q+l[0],Y-q+l[1]
                if m>.42 and D[int(ey),int(ex)]>r*.7: A.append((cx,cy)); B.append((ex,ey)); T.append(t)
    A,B,T=(np.array(a,float) for a in(A,B,T)); c0=np.array([600.,1000.])
    def hom(p,X): X=(X-c0)/700.; w=1+p[6]*X[:,0]+p[7]*X[:,1]; return np.c_[(p[0]*X[:,0]+p[1]*X[:,1])/w,(p[3]*X[:,0]+p[4]*X[:,1])/w]
    p=least_squares(lambda p:((hom(p,B)-hom(p,A)-T)*40).ravel(),[1.1,0,0,.07,.93,0,0,0],loss='soft_l1',f_scale=.6).x; Hi=np.linalg.inv(np.array([[p[0],p[1],0],[p[3],p[4],0],[p[6],p[7],1.]])@np.array([[1/700,0,-c0[0]/700],[0,1/700,-c0[1]/700],[0,0,1]])); N=1024
    u,v=np.meshgrid((np.arange(N)+.5)/N,(np.arange(N)+.5)/N); num=np.zeros((N,N),'f4'); den=num+1e-6; cov=num*0
    for i in range(-4,5):
        for k in range(-4,5):
            a,b=u+i,v+k; w=Hi[2,0]*a+Hi[2,1]*b+Hi[2,2]; X=((Hi[0,0]*a+Hi[0,1]*b+Hi[0,2])/w).astype('f4'); Y=((Hi[1,0]*a+Hi[1,1]*b+Hi[1,2])/w).astype('f4'); q=np.where(w>0,cv2.remap(np.minimum(D,140).astype('f4'),X,Y,cv2.INTER_LINEAR,borderValue=0),0)**2; num+=q*cv2.remap(h,X,Y,cv2.INTER_CUBIC,borderValue=0); den+=q; cov+=q>0
    t=num/den; print('repeats found',len(A),'seen per spot',cov.min(),round(float(cov.mean()),1),cov.max()); T9=np.tile(t,(3,3)); sd=np.sqrt(lp(T9*T9,110))[N:2*N,N:2*N]; t=(T9-lp(T9,110))[N:2*N,N:2*N]/sd; cv2.imwrite('tex/sm_leather_h.png',np.clip(t*48+128,0,255).astype('u1'))
if 'leather' in PART:   # one colour. In Rau's plate the figure is a soft ridge that catches the lamps (light to dark 1.44 on the back of the settee, almost nothing on the polished seats), so the colour differs little and the relief does the rest
    t=cv2.imread('tex/sm_leather_h.png',0).astype('f4'); n=len(t); t=(t-128)/48; W9=lambda a,q:cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),q)[n:2*n,n:2*n]; t=t+.5*(t-W9(t,7)); h=np.clip(.5+.27*W9(t,1.5),0,1); h=.55*h+.45*h*h*(3-2*h); soft=W9(h,1.2); st=fbm(n,n,230,230,2,9); wr=fbm(n,n,4,4,4,12)
    nrm('sm_leather_n.png',(soft+st*.05)*3.4,1.5); cav=np.clip(soft-W9(soft,12),-.5,.5); k=np.clip(.10+.80*soft+.22*cav,0,1)[...,None]; c=(SR(109,131,106)*(1-k)+SR(155,175,147)*k)*(.90+.12*wr+.08*st)[...,None]; save('sm_leather.jpg',c,93); g=(c@np.array([.2126,.7152,.0722]))**(1/2.2); print('leather mean',np.round(c.mean((0,1))**(1/2.2)*255),'90:10 as seen',round(float(np.percentile(g,90)/np.percentile(g,10)),2))

# ---------------------------------------------------------------- my own Plymouth Harbour, oils: 6.06 x 2.80 ft
if 'ply' in PART:
    W,H=1024,473; p=Pane(W,H,2); hz=300; yy,xx=np.mgrid[:H*2,:W*2]/2.; t=np.clip(yy/hz,0,1)[...,None]; sky=np.array((.42,.57,.71))*(1-t**.8)+np.array((.96,.88,.72))*t**.8; cl=fbm(H*2,W*2,3.2,3.4,6,61,.55); cl=np.clip((cl-.46)*3.2,0,1)*np.clip(1.15-t[...,0]*.55,0,1); sh=np.clip(np.roll(cl,-22,0)-cl*.4,0,1); cc=np.array((1.,.95,.84))*(1-sh[...,None]*.42)+np.array((-.10,-.08,.02))*sh[...,None]; p.C[:]=sky*(1-cl[...,None]*.92)+cc*cl[...,None]*.92
    hill=lambda P,c,c2=None,s=True:p.poly(P,c,s,0,0,.18,8,.10,c2)
    hill([(-20,268),(60,246),(150,236),(230,250),(300,272),(360,290),(420,302),(-20,304)],(.44,.52,.58),(.56,.60,.58)); hill([(-20,284),(40,272),(120,268),(200,282),(260,302),(-20,304)],(.33,.42,.36),(.44,.50,.38)); hill([(392,296),(410,282),(436,278),(458,284),(480,300)],(.42,.46,.42),(.60,.56,.44))
    hill([(520,303),(560,284),(620,262),(700,250),(800,244),(900,236),(1050,226),(1050,306),(520,306)],(.42,.52,.30),(.52,.56,.36)); hill([(600,304),(640,290),(720,284),(820,286),(920,280),(1050,276),(1050,308),(600,308)],(.78,.72,.60),(.62,.56,.46))
    q=np.random.default_rng(3)
    for i in range(26): x=640+i*13+q.uniform(-2,2); h=q.uniform(12,24); y=252-i*.55; c=np.array([(.90,.86,.76),(.80,.74,.66),(.86,.78,.64)][q.integers(3)]); p.poly([(x,y),(x,y-h),(x+12,y-h),(x+12,y)],c,False,0); p.poly([(x-1,y-h),(x+6,y-h-5),(x+13,y-h)],(.46,.42,.46),False,0); [p.poly([(x+2+j*4,y-h+4+k*6),(x+4+j*4,y-h+4+k*6),(x+4+j*4,y-h+7+k*6),(x+2+j*4,y-h+7+k*6)],(.42,.40,.42),False,0) for j in range(3) for k in range(int(h//7))]
    p.poly([(700,262),(703,214),(713,214),(716,262)],(.92,.88,.80),False,0); [p.poly([(701.5+k*.4,250-k*16),(702.3+k*.4,241-k*16),(713.6-k*.4,241-k*16),(714.4-k*.4,250-k*16)],(.70,.24,.18),False,0) for k in range(2)]; p.poly([(702,214),(708,202),(714,214)],(.36,.34,.36),False,0); p.poly([(699,216),(717,216),(717,213),(699,213)],(.40,.36,.34),False,0)
    p.poly([(900,284),(906,246),(960,240),(1030,238),(1030,290)],(.70,.64,.54),False,0,0,.2,8,.1,(.52,.48,.42)); [p.poly([(908+i*13,246-i*.5),(908+i*13,240-i*.5),(914+i*13,240-i*.5),(914+i*13,246-i*.5)],(.72,.66,.56),False,0) for i in range(10)]
    # water: long broken bands
    t=np.clip((yy-hz)/(H-hz),0,1)[...,None]; wv=fbm(H*2,W*2,46,6,4,63)[...,None]; sea=np.array((.66,.72,.68))*(1-t)+np.array((.18,.35,.38))*t; sea=sea*(.80+.45*wv)+np.array((.42,.32,.16))*np.clip(wv-.62,0,1)*2.2*(1-t*.4); k=(yy>hz)[...,None]; p.C[:]=np.where(k,sea,p.C); gl=np.exp(-((xx-470)/150)**2)[...,None]*np.clip(wv-.42,0,1)*2.6; p.C[:]=np.where(k,p.C*(1-gl*.7)+np.array((1.,.93,.74))*gl*.7,p.C)
    def refl(x0,x1,y,h,c,a=.6): m=np.zeros(p.L.shape,'f4'); m[int(y*2):int((y+h)*2),int(x0*2):int(x1*2)]=1; m=cv2.GaussianBlur(m,(0,0),5)*np.clip(1-(yy-y)/h,0,1)*(.45+.8*wv[...,0]); p.C[:]=p.C*(1-m[...,None]*a)+np.array(c)*m[...,None]*a
    def lugger(x,y,s,c1,c2,hull=(.16,.15,.17)):
        refl(x-40*s,x+44*s,y+6*s,70*s,np.array(c1)*.7,.8); p.poly([(x-4*s,y-74*s),(x-4*s,y-12*s),(x-20*s,y-10*s),(x-50*s,y-13*s),(x-44*s,y-60*s),(x-34*s,y-104*s),(x-20*s,y-90*s)],c1,False,0,1,.25,14,.22); p.poly([(x-7*s,y-80*s),(x-31*s,y-106*s),(x-5*s,y-124*s)],np.array(c1)*1.08,False,0); p.poly([(x+5*s,y-92*s),(x+18*s,y-52*s),(x+31*s,y-12*s),(x+5*s,y-14*s)],np.array(c1)*.84,False,0,1,.25,14,.2); p.poly([(x+7*s,y-104*s),(x+30*s,y-54*s),(x+62*s,y-10*s),(x+36*s,y-14*s),(x+22*s,y-50*s)],c2,False,0); p.poly([(x-54*s,y-6*s),(x-44*s,y+8*s),(x+44*s,y+9*s),(x+66*s,y-9*s),(x+40*s,y-3*s),(x-30*s,y-2*s)],hull,True,0); p.tr([(x-1*s,y-130*s),(x,y)],2.2*s,(.22,.14,.09),.95,.4,True); p.lite([(x-50*s,y-4*s),(x,y-1*s),(x+60*s,y-8*s)],1.6*s,(.95,.9,.7),.8,.5)
    # a barque at anchor, the tender, two luggers, a skiff
    x,y=300,322; refl(x-70,x+80,y+4,60,(.30,.30,.32),.7); p.poly([(x-78,y-14),(x-66,y+4),(x+60,y+5),(x+84,y-18),(x+40,y-10),(x-40,y-9)],(.18,.17,.18),True,0); p.lite([(x-74,y-9),(x,y-4),(x+76,y-13)],2,(.95,.92,.82),.9,.5); [p.tr([(x+d,y-8),(x+d+1,y-h)],2,(.30,.22,.16),.95,.4,True) for d,h in((-46,96),(-2,116),(38,104))]; [p.tr([(x+d-w,y-h),(x+d+w,y-h+1)],1.6,(.34,.26,.2),.9,.4,True) for d,hh in((-46,96),(-2,116),(38,104)) for w,h in((22,hh*.42),(18,hh*.62),(13,hh*.82))]; [p.poly([(x+d-w,y-h),(x+d+w,y-h),(x+d+w*.9,y-h+5),(x+d-w*.9,y-h+4)],(.90,.86,.76),False,0) for d,hh in((-46,96),(-2,116)) for w,h in((22,hh*.42),(18,hh*.62))]; p.tr([(x+82,y-18),(x+118,y-34)],2,(.3,.22,.16),.95,.4,True); [p.tr([a,b],.8,(.25,.2,.18),.6,.4,True) for a,b in(((x-2,y-116),(x-46,y-12)),((x-2,y-116),(x+38,y-12)),((x+38,y-104),(x+116,y-33)),((x-46,y-96),(x-78,y-14)))]
    x,y=560,330; refl(x-60,x+60,y+4,50,(.28,.27,.27),.7); p.poly([(x-66,y-12),(x-58,y+6),(x+58,y+6),(x+70,y-13)],(.13,.13,.15),False,0); p.poly([(x-50,y-24),(x-50,y-11),(x+44,y-11),(x+44,y-24)],(.93,.90,.82),False,0); p.poly([(x-6,y-24),(x-5,y-54),(x+9,y-54),(x+10,y-24)],(.82,.60,.30),False,0); p.poly([(x-5,y-54),(x-5,y-62),(x+9,y-62),(x+9,y-54)],(.12,.12,.13),False,0); [p.tr([(x+2-i*18,y-66-i*7),(x-12-i*20,y-74-i*7)],12+i*4,(.52,.50,.50),.5-.06*i,5) for i in range(5)]; p.tr([(x+40,y-24),(x+41,y-70)],1.8,(.3,.2,.14),.9,.4,True)
    lugger(808,356,1.25,(.62,.28,.16),(.86,.76,.58)); lugger(150,366,.95,(.80,.64,.42),(.90,.84,.70)); lugger(676,322,.42,(.70,.40,.24),(.86,.78,.6)); lugger(420,316,.34,(.90,.84,.70),(.92,.88,.78))
    x,y=470,404; refl(x-34,x+34,y+3,26,(.2,.16,.12),.7); p.poly([(x-40,y-6),(x-30,y+6),(x+30,y+7),(x+44,y-8),(x+4,y-2)],(.34,.20,.12),True,0); p.poly([(x-6,y-24),(x-12,y-3),(x+7,y-3),(x+3,y-24)],(.18,.20,.28),True,0); cv2.circle(p.C,(int((x-1)*2),int((y-28)*2)),8,(.72,.50,.38),-1,cv2.LINE_AA); p.tr([(x-2,y-14),(x-44,y+8)],1.8,(.5,.36,.2),.9,.4,True)
    [p.tr([(a-5,b-2),(a,b),(a+6,b-3)],1.6,(.98,.98,.94),.9,.4) for a,b in((520,250),(540,236),(610,200),(380,230),(250,180),(720,180),(90,200))]
    B=np.clip(cv2.resize(p.C,(2048,946),interpolation=cv2.INTER_AREA),0,1); O=B.copy(); q=np.random.default_rng(12); g=G(B.mean(-1),4); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); im=(O*255).astype('u1').copy(); hh=np.zeros((946,2048),'f4')
    for size,num in((34,9000),(18,20000),(7,46000)):      # brush strokes, large to small, keeping to the drawing
        det=np.abs(B-cv2.GaussianBlur(B,(0,0),size*.5)).mean(-1)
        for i in range(num):
            x,y=q.integers(2048),q.integers(946); 
            if det[y,x]>(.03 if size>20 else .055 if size>10 else 9) or (size<10 and det[y,x]<.004 and q.random()<.7): continue
            a=math.atan2(gx[y,x],-gy[y,x]) if abs(gx[y,x])+abs(gy[y,x])>.06 else (q.normal(0,.12) if y>600 else q.normal(-.12,.22)); l=size*q.uniform(.8,1.8)*(1.5 if y>620 else 1); c=np.clip(B[y,x]*q.uniform(.95,1.05)+q.normal(0,.008,3),0,1); P=(int(x-l*math.cos(a)/2),int(y-l*math.sin(a)/2)),(int(x+l*math.cos(a)/2),int(y+l*math.sin(a)/2)); w_=max(1,int(size*.34)); cv2.line(im,*P,tuple(int(v*255) for v in c),w_,cv2.LINE_AA)
    im=im.astype('f4')/255; ln_=G(im.mean(-1),.8)-G(im.mean(-1),2.4); im=np.clip(im*(1+ln_[...,None]*1.2),0,1); saves('sm_ply.jpg',im,94)
# ---------------------------------------------------------------- marble (3 ft repeat) and odds and ends
if 'misc' in PART:
    n=1024; a=fbm(n,n,3,3,6,81); b=fbm(n,n,5,4,6,82); v=np.abs(a-.5+(b-.5)*.35); v2=np.abs(fbm(n,n,4,5,6,83)-.52); c=np.array((.80,.785,.755))*(.92+.10*fbm(n,n,6,6,5,84))[...,None]; k=(np.clip(1-v/.012,0,1)*.62*np.clip(b*2.2-.7,0,1)+np.clip(1-v/.055,0,1)*.20)[...,None]; k2=(np.clip(1-v2/.006,0,1)*.40*np.clip(a*2-.7,0,1))[...,None]; c=c*(1-k)+np.array((.30,.30,.31))*k; c=c*(1-k2)+np.array((.42,.37,.31))*k2; save('sm_marble.jpg',c)
    W,H=2048,1024; S=np.zeros((H,W,3),'f4')+.02; N=np.zeros((H,W),'f4')
    def put(nm,im,x,y,h=None): S[y:y+im.shape[0],x:x+im.shape[1]]=im; region('misc',nm,x+1,y+1,im.shape[1]-2,im.shape[0]-2,W,H)
    # skirting grille, 5 x .5 ft (four repeats): slots in groups with a knob, a pierced quatrefoil between
    w,h=1000,100; m=np.zeros((h*3,w*3),'f4'); kn=np.zeros_like(m)
    for i in range(4):
        x=i*250
        for j in range(9): u=x+22+j*17; cv2.line(m,(int(u*3),int(30*3)),(int(u*3),int(70*3)),1.,int(7*3),cv2.LINE_AA)
        cv2.circle(kn,(int((x+90)*3),int(50*3)),int(9*3),1.,-1,cv2.LINE_AA)
        for a in range(4): t=a*np.pi/2+np.pi/4; cv2.circle(m,(int((x+212+11*math.cos(t))*3),int((50+11*math.sin(t))*3)),int(9*3),1.,-1,cv2.LINE_AA)
        cv2.rectangle(kn,(int((x+186)*3),int(22*3)),(int((x+238)*3),int(78*3)),.6,int(3*3))
    m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA)[...,None]; kn=cv2.resize(kn,(w,h),interpolation=cv2.INTER_AREA)[...,None]; base=np.array((.50,.43,.30))*(.85+.2*fbm(h,w,2,20,3,5))[...,None]; put('skirt',(base*(1+.35*kn))*(1-m)+np.array((.012,.010,.008))*m,0,0)
    # pierced gallery of the stands, 2 ft x .17
    w,h=800,68; m=np.zeros((h,w),'f4')
    for i in range(20): x=i*40; cv2.ellipse(m,(x+20,34),(13,15),0,0,360,1.,-1,cv2.LINE_AA); cv2.circle(m,(x,34),5,1.,-1,cv2.LINE_AA)
    put('gallery',(mahog(h,w,7,400)*1.1)*(1-m[...,None])+.004*m[...,None],1010,0)
    # notice board: baize with papers, 2.3 x 2.9 ft
    w,h=460,580; o=SR(52,76,50)*(.85+.3*fbm(h,w,90,90,2,6))[...,None]; q=np.random.default_rng(2)
    for (x,y,a,b) in((30,34,180,240),(250,34,180,150),(250,206,180,220),(30,300,180,130),(60,452,150,100),(250,452,170,96)):
        o[y:y+b,x:x+a]=np.array((.74,.70,.58))*q.uniform(.92,1.04); o[y+b:y+b+3,x+3:x+a+3]*=.5; cv2.rectangle(o,(x+8,y+8),(x+a-8,y+b-8),(.30,.24,.18),1); o[y+18:y+30,x+a//4:x+3*a//4]=(.10,.08,.07)
        for j in range(int((b-50)/9)): l=q.uniform(.55,.95); o[y+40+j*9:y+43+j*9,x+18:x+18+int((a-36)*l)]=(.22,.19,.16)
    put('notice',o,0,110)
    # clock dial
    w=240; o=np.zeros((w,w,3),'f4')+np.array((.80,.78,.70)); yy,xx=np.mgrid[:w,:w]; r=np.hypot(xx-120,yy-120); o[r>112]=(.40,.28,.09); o[(r>104)&(r<106)]=(.05,.05,.05)
    for i in range(12): a=i*np.pi/6; cv2.line(o,(int(120+78*math.sin(a)),int(120-78*math.cos(a))),(int(120+98*math.sin(a)),int(120-98*math.cos(a))),(.03,.03,.03),7 if i%3==0 else 4,cv2.LINE_AA)
    cv2.line(o,(120,120),(120+38,120+34),(.02,.02,.04),7,cv2.LINE_AA); cv2.line(o,(120,120),(120-10,120-84),(.02,.02,.04),4,cv2.LINE_AA); cv2.circle(o,(120,120),7,(.02,.02,.04),-1); put('dial',o,470,110)
    # bed of burning coal, 3 x 1.4 ft
    w,h=512,240; q=np.random.default_rng(9); P=q.uniform(0,1,(150,2))*np.array((w,h)); yy,xx=np.mgrid[:h,:w]; from scipy.spatial import cKDTree; d,i=cKDTree(P).query(np.stack([xx,yy],-1).reshape(-1,2),k=2); I=i[:,0].reshape(h,w); e=(d[:,1]-d[:,0]).reshape(h,w); heat=np.clip(1.15-np.abs(yy/h-.55)*1.6-np.abs(xx/w-.5)*1.3,0,1)*(.4+.9*fbm(h,w,3,6,4,10)); g=np.clip(1-e/9,0,1)*heat; tn=q.uniform(.5,1.4,150)[I]; o=np.array((.022,.018,.016))*tn[...,None]*(1+np.clip(e/14,0,1))[...,None]+np.stack([1.0*g**.8,.30*g**1.5,.045*g**2.4],-1)*1.0+np.stack([.55*heat**2.2,.10*heat**3,.01*heat**4],-1)*np.clip(1.3-tn,0,1)[...,None]; put('coal',o,720,110)
    # labels for bottles: eight, .28 ft each
    w,h=1024,128; o=np.zeros((h,w,3),'f4'); q=np.random.default_rng(4)
    for i in range(8):
        c=[(.80,.76,.62),(.10,.18,.10),(.72,.62,.34),(.34,.05,.05),(.82,.80,.74),(.09,.10,.20),(.76,.70,.50),(.60,.46,.16)][i]; o[:,i*128:(i+1)*128]=c; k=(.06,.05,.05) if sum(c)>.8 else (.72,.62,.34); cv2.rectangle(o,(i*128+8,8),(i*128+119,119),k,3); cv2.ellipse(o,(i*128+64,44),(34,18),0,0,360,k,3,cv2.LINE_AA)
        for j in range(4): l=q.integers(22,46); cv2.line(o,(i*128+64-l,76+j*11),(i*128+64+l,76+j*11),k,3 if j else 6)
    put('labels',o,470,370)
    # playing cards, a newspaper, a book spine row
    o=np.zeros((128,384,3),'f4')+.75; 
    for i in range(4): x=i*96; cv2.rectangle(o,(x+2,2),(x+93,125),(.05,.05,.05),1); col=(.62,.03,.03) if i%2 else (.02,.02,.02); [cv2.circle(o,(x+a,b),9,col,-1,cv2.LINE_AA) for a,b in((28,30),(68,30),(48,64),(28,98),(68,98))[:(5,3,4,2)[i]]]
    put('cards',o,1500,370); save('sm_misc.jpg',S,94); keep()
# ---------------------------------------------------------------- patterns that run on without end, each repeating over the width of the sheet: heater grille 5 ft, slanted pearl blocks 2.04 ft, pearl rope 2.08 ft, brass nails on a leather band 3.2 ft
if 'run' in PART:
    S=np.zeros((512,1024,3),'f4'); R={}
    def row(n,im,y): h=im.shape[0]; S[max(0,y-6):y]=im[:1]; S[y:y+h]=im; S[y+h:y+h+6]=im[-1:]; R[n]=['run',0.,1.,round(1-(y+h-1)/512,5),round(1-(y+1)/512,5)]
    A=cv2.imread('tex/sm_misc.jpg')[:,:,::-1].astype('f4')/255; B=cv2.imread('tex/sm_mop.jpg')[:,:,::-1].astype('f4')/255
    row('r_skirt',cv2.resize(A[1:99,0:1000],(1024,128),interpolation=cv2.INTER_CUBIC),0); row('r_blocks',cv2.resize(B[2:76,1230:1842],(1024,124),interpolation=cv2.INTER_CUBIC),142); row('r_rope',cv2.resize(B[92:136,1230:1854],(1024,72),interpolation=cv2.INTER_CUBIC),280)
    k=4; h,w=40*k,32*k; y,x=np.mgrid[:h,:w].astype('f4'); u=(x+.5)/w*2-1; v=((y+.5)-h/2)/(w/2); q=np.hypot(u,v)/.60; hh=np.sqrt(np.clip(1-q*q,0,1)); li=np.clip(.30+.75*hh-.42*u*0-.55*v*(q<1),0,1.5); br=np.array((.62,.45,.20))*li[...,None]+np.exp(-((u+.18)**2+(v+.22)**2)/.018)[...,None]*.55
    base=np.array((.40,.49,.39))*(.80+.10*np.cos(v*3.2))[...,None]*(1-.45*np.exp(-np.clip(q-1,0,9)*7)*(q>=1))[...,None]; t=np.clip((1-q)*14,0,1)[...,None]; o=cv2.resize(base*(1-t)+br*t,(32,40),interpolation=cv2.INTER_AREA); row('r_nail',np.tile(o,(1,32,1)),366)
    saves('sm_run.jpg',S,94); AT.update(R); json.dump(AT,open('tex/sm_atlas.json','w'),indent=0)

