"""Textures of the second and third class cabins, corridors, stairs and lavatories. Every picture here is drawn by this file; nothing is pasted in.
python tex_fs.py [tile moq curt cover quilt wood small floor]    (no names: all of them)

THE CROSS TILE, for anyone who lays it
  fs_tile_green / _red / _black .jpg   framed tile, 9 in module: a 6 in tile with a border 1 1/2 in wide in the colour of its cross; colours change places from one module to the next
  fs_tile6_green / _red / _black .jpg  the 6 in tile alone, edge to edge
  Both are drawn LAID DIAGONALLY, at 45 degrees to the walls, as every photograph of Olympic that can be measured shows them (Greenwich G10776, G10781, G10783, G10784).
  One picture covers 3.182 ft square (framed) or 2.828 ft square (6 in): divide feet by that for the uv, e.g. rect('floor',F,...,sc=(TILE9,TILE9)). Normal maps fs_tile_n.png and fs_tile6_n.png fit the same uv."""
import cv2,math,sys,os,json
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__))); AA=cv2.LINE_AA; TILE9=9*3*math.sqrt(2)/12; TILE6=6*4*math.sqrt(2)/12
want=sys.argv[1:]; on=lambda k:not want or k in want
AVG='tex/fs_avg.json'; avg=json.load(open(AVG)) if os.path.exists(AVG) else {}
def lin(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],'f4')**2.2
def save(n,c,q=93):
    c=np.clip(c,0,1); avg[n]=[round(float(v),4) for v in c.reshape(-1,c.shape[-1])[:,:3].mean(0)]; json.dump(avg,open(AVG,'w'),indent=0,sort_keys=True)
    cv2.imwrite('tex/'+n,(c**(1/2.2)*255+.5).astype('u1')[:,:,::-1],[1,q]); print(n,c.shape[:2],avg[n],flush=True)
def nmap(n,h,k,tilt=None):
    """normal map from a height picture that wraps round; tilt: (x,y) slope added flat, for pieces that do not lie quite level"""
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; v=np.dstack([-gx,gy,np.ones_like(h)])
    if tilt is not None: v[...,0]+=tilt[0]; v[...,1]+=tilt[1]
    v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite('tex/'+n,((v*.5+.5)*255+.5).astype('u1')[:,:,::-1]); print(n,h.shape,flush=True)
def noise(n,r0,seed,ax=1.,ay=1.,width=.7,m=None):
    """soft noise that wraps round, mean 0, spread 1. r0: waves across the picture; ax, ay: stretch (a large ax means long streaks along x)"""
    m=m or n; f=np.fft.fftfreq(n)*n; g=np.fft.fftfreq(m)*m; fx,fy=np.meshgrid(g*ax,f*ay); r=np.hypot(fx,fy)+1e-6; w=np.exp(-.5*(np.log(r/r0)/width)**2); w[0,0]=0
    q=np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=(n,m)))*w).real; return ((q-q.mean())/q.std()).astype('f4')
def crom(p,k=8):
    p=np.asarray(p,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o+[p[-1]])
def fill(m,p,v=255): cv2.fillPoly(m,[np.int32(np.asarray(p)*16)],v,AA,4)
def line(m,p,w,v=255,closed=False): cv2.polylines(m,[np.int32(np.asarray(p)*16)],closed,v,max(1,int(round(w))),AA,4)
def mix(c,m,k): return c*(1-m[...,None])+np.asarray(k)*m[...,None]
def down(a,s): return cv2.resize(a,(a.shape[1]//s,a.shape[0]//s),interpolation=cv2.INTER_AREA)
def sheet(names,o,w=480,cols=4):
    T=[cv2.resize(cv2.imread('tex/'+n),(w,w),interpolation=cv2.INTER_AREA) for n in names]
    while len(T)%cols: T.append(np.zeros((w,w,3),'u1'))
    cv2.imwrite(o,np.vstack([np.hstack(T[i:i+cols]) for i in range(0,len(T),cols)]),[1,92])

# ================ the cross tile
def cross():
    """outline of the cross in units of the 6 in tile, centre 0: average of the eight halves of two surviving Olympic tiles (15 x 15 cm), measured from their photographs"""
    side=crom([(.0905,.3205),(.108,.3325),(.125,.3395),(.145,.3413),(.165,.339),(.185,.332),(.2,.3225),(.2155,.3085)],6); mid=crom([(.2155,.3085),(.235,.3245),(.255,.340),(.275,.349),(.295,.354),(.315,.3558),(.335,.3548),(.3525,.3525)],6)
    t0=math.atan2((.3205-.2496)/.0991,.0905/.1273); el=[(.1273*math.cos(t),.2496+.0991*math.sin(t)) for t in np.linspace(-math.pi/2,t0,26)]   # the bite: an ellipse
    half=np.array(el+list(side[1:])+list(mid[1:])); up=np.r_[(half*[-1,1])[::-1],half[1:]]; return np.concatenate([up@np.array([[c,-s],[s,c]]) for c,s in((1,0),(0,1),(-1,0),(0,-1))])
def crossfield(N=1800):
    """signed distance to the cut line in inches, positive inside the cross"""
    m=np.zeros((N,N),'u1'); fill(m,(cross()*[1,-1]+.5)*N); cv2.circle(m,(N*8,N*8),int(.0855*N*16),0,-1,AA,4); b=(m>127).astype('u1'); return (cv2.distanceTransform(b,cv2.DIST_L2,5)-cv2.distanceTransform(1-b,cv2.DIST_L2,5))*6/N
def tiles(framed,W=1024,SS=3):
    """pieces of one repeat, laid at 45 degrees: which colour (0 light, 1 dark), how far from the nearest joint (in), and a number for each cut piece"""
    n,mod=(3,9.) if framed else (4,6.); S=n*mod*math.sqrt(2); N=W*SS; y,x=np.mgrid[:N,:N].astype('f4'); x=(x+.5)/N*S; y=(y+.5)/N*S; p=(x+y)/math.sqrt(2); q=(x-y)/math.sqrt(2)
    i=np.floor(p/mod); j=np.floor(q/mod); u=p-(i+.5)*mod; v=q-(j+.5)*mod; D=crossfield(); F=lambda a:(a/6+.5)*D.shape[0]-.5
    d=cv2.remap(D,F(u),F(v),cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=-9.); r=np.maximum(np.abs(u),np.abs(v)); odd=((i+j)%2).astype('i4'); incross=d>0; inframe=r>3.
    dark=odd^(incross|inframe).astype('i4'); joint=np.minimum(np.abs(d),mod/2-r)
    if framed: joint=np.minimum(joint,np.abs(r-3.))
    a=((i+j)%(2*n)).astype('i4'); b=((i-j)%(2*n)).astype('i4'); piece=(a*2*n+b)*3+incross+2*inframe; return dark,joint,piece,S
PAL=dict(green=('#cdcaab','#35503b'),red=('#cdc7ab','#8c2f28'),black=('#cfcbb8','#2a2a28'))
if on('tile'):
    for framed,name in((1,'fs_tile'),(0,'fs_tile6')):
        W=1024; SS=3; dark,joint,piece,S=tiles(framed,W,SS); g=np.random.default_rng(5+framed); K=piece.max()+1; tone=g.normal(0,.022,K).astype('f4'); px=S/(W*SS)
        gr=np.exp(-(joint/.024)**2); gr=down(gr.astype('f4'),SS); D_=down(dark.astype('f4'),SS); t_=down(tone[piece],SS)
        mot=noise(W,9,1)*.012+noise(W,60,2)*.010+noise(W,300,3,width=.4)*.022   # calendered rubber and cork: close, faintly clouded
        fl=(np.random.default_rng(8).random((W,W))>.9925).astype('f4')*np.random.default_rng(9).random((W,W)); fl=np.clip(cv2.GaussianBlur(fl,(0,0),.55)*2.2,0,1)   # pale grains, plain in the dark tiles
        for c,(a,b) in PAL.items():
            col=mix(np.ones((W,W,3),'f4')*lin(a),D_,lin(b)); col*=(1+t_+mot)[...,None]; col=mix(col,fl*(.05+.30*D_),lin(a)*.8); col*=(1-gr*(.42-.12*D_))[...,None]; save(f'{name}_{c}.jpg',col,94)
        tx=g.normal(0,.0075,K).astype('f4'); ty=g.normal(0,.0075,K).astype('f4'); part=piece-(piece%3 if framed else 0); nmap(f'{name}_n.png',-gr*.5+noise(W,40,4)*.018,1.,(down(tx[part],SS),down(ty[part],SS)))
    sheet(['fs_tile_green.jpg','fs_tile_red.jpg','fs_tile_black.jpg','fs_tile_n.png','fs_tile6_green.jpg','fs_tile6_red.jpg','fs_tile6_black.jpg','fs_tile6_n.png'],'out/fs_tex_tile.jpg')

# ================ pieces for drawing pattern
class Pat:
    """a repeating picture drawn as masks; everything put on it wraps round at the edges. coordinates 0..1 (y down)"""
    def __init__(s,w,h=None,names='a',ar=1.): s.w=w; s.h=h or w; s.m={k:np.zeros((s.h,s.w),'u1') for k in names.split()}; s.wrapx=s.wrapy=True
    def _each(s,p):
        p=np.asarray(p,float)*s.w
        for ox in((-1,0,1) if s.wrapx else (0,)):
            for oy in((-1,0,1) if s.wrapy else (0,)):
                q=p+[ox*s.w,oy*s.h]
                if q[:,0].max()>-40 and q[:,0].min()<s.w+40 and q[:,1].max()>-40 and q[:,1].min()<s.h+40: yield q
    def fill(s,k,p,off=()):
        for q in s._each(p):
            for n in k.split(): fill(s.m[n],q)
            for n in off: fill(s.m[n],q,0)
    def line(s,k,p,w,closed=False,off=()):
        for q in s._each(p):
            for n in k.split(): line(s.m[n],q,w*s.w,255,closed)
            for n in off: line(s.m[n],q,w*s.w,0,closed)
def leaf(x,y,l,w,an,bend=0.,n=16,p=.75):
    """pointed leaf from (x,y), length l, half width w, direction an (radians, 0 to the right, clockwise on the page), bent along its length"""
    t=np.linspace(0,1,n); wd=w*np.sin(np.pi*t**p); a=np.r_[t*l,(t*l)[::-1]]; b=np.r_[wd,-wd[::-1]]+bend*l*(np.r_[t,t[::-1]]**2); c,s=math.cos(an),math.sin(an); return np.c_[x+a*c-b*s,y+a*s+b*c]
def taper(p,w0,w1,w2=None):
    """ribbon along a path, its half width running w0 -> w1 (middle) -> w2"""
    p=np.asarray(p,float); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-12; n=np.c_[-t[:,1],t[:,0]]; q=np.linspace(0,1,len(p)); w=np.interp(q,(0,.5,1),(w0,w1,w0 if w2 is None else w2))[:,None]; return np.r_[p+n*w,(p-n*w)[::-1]]
def curl(x,y,r,a,s=1,turn=1.15,k=.82,n=40): q=np.linspace(0,1,n); g=a+s*turn*2*np.pi*q; return np.c_[x+r*(1-k*q)*np.cos(g),y+r*(1-k*q)*np.sin(g)]
def flower(x,y,r,n,w,a0=0.,p=.62): return [leaf(x,y,r,w,a0+2*np.pi*i/n,p=p) for i in range(n)]
def disc(x,y,r,n=28,ry=None): t=np.linspace(0,2*np.pi,n,endpoint=False); return np.c_[x+r*np.cos(t),y+(ry or r)*np.sin(t)]
def pile(m,cells,thr=.46): 
    """the pattern as the loom makes it: one colour to a tuft"""
    q=cv2.resize(m,(cells,cells),interpolation=cv2.INTER_AREA).astype('f4')/255; return (q>thr).astype('f4')

# ================ moquette of the second class sofas: 1.75 ft repeat
# after the cloth in Bedford Lemere's photographs of E-89 and E-90 (serrated palmettes on forked stems, tied curls, laurel wreaths, ribbed baskets on a garland, feathery leaves, ragged poppies, a pale scribble over the whole ground),
# in the colours of the company's colour plate: navy, cream, small touches of red. The arrangement is ours.
def fillers(P,keys,rmin,place,sym,seed=1,limit=900,res=512,gap=.006):
    """put small motifs into whatever ground is still bare, largest gap first"""
    g=np.random.default_rng(seed); pad=res//4; n=0
    while n<limit:
        u=np.zeros((res*P.h//P.w,res),'u1')
        for k in P.m: u=np.maximum(u,cv2.resize(P.m[k],(res,u.shape[0]),interpolation=cv2.INTER_AREA))
        q=np.pad((u<70).astype('u1'),pad,mode='wrap'); d=cv2.distanceTransform(q,cv2.DIST_L2,3)[pad:-pad,pad:-pad]/res; d=d+g.random(d.shape)*.001; i=np.unravel_index(d.argmax(),d.shape); r=d[i]-gap
        if r<rmin: break
        x,y=(i[1]+.5)/res,(i[0]+.5)/res; m=place(r,g)   # motif drawn round 0,0
        for sx,ox,oy,*sy in sym:
            sy=sy[0] if sy else 1
            for k,p,w in m:
                p=np.asarray(p)*[sx,sy]+[sx*x+ox,sy*y+oy]
                if w: P.line(k,p,w)
                else: P.fill(k,p)
        n+=1
    return n
if on('moq'):
    P=Pat(2048,names='faint cream red'); LW=.0042
    def mir(cx,cy,f):
        for s in(1,-1): f(lambda q:np.asarray(q)*[s,1]+[cx,cy])
    def palmette(cx,cy):
        for i in range(9):
            a=-1.45+2.9*i/8; l=.105-.030*abs(a)/1.45; P.fill('cream',leaf(cx,cy,l,.0125,a-math.pi/2,p=1.9)); P.fill('red',leaf(cx+.42*l*math.sin(a),cy-.42*l*math.cos(a),l*.66,.0066,a-math.pi/2,p=1.5),('cream',))
        for i in range(5): a=-1.1+2.2*i/4; P.line('red',[(cx,cy),(cx+.030*math.sin(a),cy-.030*math.cos(a))],LW,off=('cream',))
        P.fill('cream',disc(cx,cy+.002,.019)); P.fill('red',disc(cx,cy+.002,.0085),('cream',))
        def s(X):   # the forked stem, dark, with three leaves at each foot
            st=crom([(.006,.018),(.018,.040),(.046,.036),(.062,.060),(.058,.094),(.040,.112)],7); P.fill('red',X(taper(st,.0045,.0062,.0022))); br=crom([(.061,.062),(.082,.082),(.106,.078)],6); P.fill('red',X(taper(br,.0040,.0040,.0020)))
            for x,y,l,a in((.066,.080,.052,1.25),(.082,.082,.050,.72),(.104,.079,.036,-.35)): P.fill('red',X(leaf(x,y,l,.0095,a,.15,p=1.3)))
            P.fill('cream',X(taper(crom([(.010,.046),(.022,.086),(.010,.128),(-.0,.142)],7),.0022,.0055,.0022)))
            P.line('cream',X(st+[.010,-.004]),LW)
        mir(cx,cy,s)
        def t(X): P.fill('red',X(taper(crom([(.010,-.150),(.030,-.128),(.062,-.132),(.078,-.156),(.066,-.174),(.052,-.162)],7),.0022,.0062,.0018))); P.line('cream',X(crom([(.012,-.142),(.032,-.119),(.066,-.122),(.088,-.150)],7)),LW)
        mir(cx,cy,t)
        for i in range(3): P.fill('red' if i%2==0 else 'cream',[(cx-.016,cy-.170+i*.009),(cx+.016,cy-.170+i*.009),(cx+.016,cy-.164+i*.009),(cx-.016,cy-.164+i*.009)])
    def wreath(cx,cy,rx=.118,ry=.132,n=26):
        P.line('cream',disc(cx,cy,rx,70,ry),LW,True)
        for i in range(n):
            t=2*math.pi*(i+.5)/n; x,y=cx+rx*math.cos(t),cy-ry*math.sin(t); up=math.atan2(-ry*math.cos(t),-rx*math.sin(t)); s=1 if math.cos(t)>0 else -1; up=up if s>0 else up+math.pi
            P.fill('red',leaf(x,y,.034,.0075,up+s*.62,p=1.1)); P.fill('cream',leaf(x,y,.030,.0066,up-s*.72,p=1.1))
        for i in range(7): a=2*math.pi*i/7-math.pi/2; P.fill('cream',disc(cx+.026*math.cos(a),cy+.026*math.sin(a),.0175,14)); 
        for i in range(7): a=2*math.pi*(i+.5)/7-math.pi/2; P.line('red',[(cx+.012*math.cos(a),cy+.012*math.sin(a)),(cx+.036*math.cos(a),cy+.036*math.sin(a))],LW,off=('cream',))
        P.fill('red',disc(cx,cy,.0135),('cream',)); P.fill('cream',disc(cx,cy,.0050),('red',))
        P.fill('red',leaf(cx,cy-.050,.034,.0075,-math.pi/2,p=1.2)); P.fill('red',leaf(cx,cy+.050,.034,.0075,math.pi/2,p=1.2))
        def s(X):
            P.fill('cream',X(taper(crom([(.004,-.052),(.030,-.062),(.050,-.086),(.040,-.104),(.026,-.096)],7),.0016,.0046,.0016))); P.fill('cream',X(taper(crom([(.004,.056),(.034,.062),(.062,.044),(.072,.014),(.058,.004),(.052,.018)],7),.0016,.0050,.0016))); P.fill('red',X(leaf(.052,-.030,.034,.0066,-.9,.2)))
            P.fill('cream',X(taper(curl(.026,.152,.024,2.6,-1,1.05),.0022,.0060,.0016))); P.fill('red',X(leaf(.006,.142,.040,.0076,.95,-.2)))
        mir(cx,cy,s)
    def basket(cx,cy,s=.066):
        rim=[(cx-s,cy-.40*s),(cx+s,cy-.40*s),(cx+.95*s,cy-.12*s),(cx-.95*s,cy-.12*s)]; bowl=crom([(cx-.84*s,cy-.12*s),(cx-.60*s,cy+.34*s),(cx-.34*s,cy+.66*s),(cx+.34*s,cy+.66*s),(cx+.60*s,cy+.34*s),(cx+.84*s,cy-.12*s)],6); P.fill('cream',bowl); P.fill('cream',rim)
        P.line('red',[(cx-.9*s,cy-.10*s),(cx+.9*s,cy-.10*s)],LW,off=('cream',))
        for q in np.linspace(-.8,.8,8): P.line('red',[(cx+q*s,cy-.36*s),(cx+q*s*.98,cy-.18*s)],LW*1.1,off=('cream',))
        for q in np.linspace(-.66,.66,6): P.fill('red',taper([(cx+q*s,cy+.02*s),(cx+q*.86*s,cy+.3*s),(cx+q*.62*s,cy+.58*s)],.0016,.0052,.0016),('cream',))
        def g(X):
            P.fill('red',X(taper(crom([(.0,.070),(.018,.054),(.034,.074),(.052,.060),(.072,.078),(.094,.060),(.106,.034),(.096,.018)],7),.0050,.0062,.0018))); P.line('cream',X(crom([(.0,.082),(.020,.066),(.036,.087),(.056,.074),(.076,.092),(.104,.074),(.120,.040)],7)),LW)
            for x,l,a in((.0,.050,-1.571),(.020,.052,-1.20),(.040,.042,-.80)): P.fill('cream',X(leaf(x,-.026,l,.0088,a,p=1.3))); P.line('red',X([(x,-.026),(x+.7*l*math.cos(a),-.026+.7*l*math.sin(a))]),LW*.9,off=('cream',))
            P.fill('red',X(leaf(.050,.088,.036,.0072,1.0,.2)))
        mir(cx,cy,g)
    def feather(X,p,w,n):   # long pale leaf, scalloped, dark along one edge, with a drawn midrib
        p=np.asarray(p); t=np.gradient(p,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); nn=np.c_[-t[:,1],t[:,0]]; q=np.linspace(0,1,len(p)); env=np.sin(math.pi*q**.8)**.8; sc=1+.28*np.abs(np.sin(q*n*math.pi)); a=p+nn*(w*env*sc)[:,None]; b=p-nn*(w*.62*env)[:,None]
        P.fill('red',X(np.r_[a+nn*(.0045*env)[:,None],p[::-1]])); P.fill('cream',X(np.r_[a,b[::-1]]),('red',)); P.line('red',X(p[2:-3]),LW*.9,off=('cream',))
        for i in np.linspace(.18,.82,n).__iter__(): k=int(i*len(p)); P.line('faint',X([p[k],p[min(k+int(.09*len(p)),len(p)-1)]+nn[k]*w*env[k]*.80]),LW*.8,off=('cream',))
    def poppy(cx,cy,s,an):
        R_=np.array([[math.cos(an),math.sin(an)],[-math.sin(an),math.cos(an)]]); X=lambda q:np.asarray(q)@R_*s+[cx,cy]
        for i in range(9): a=-2.2+4.4*i/8; P.fill('red',X(leaf(.55*math.sin(a),-.55*math.cos(a),.62,.17,a-math.pi/2+.25*(1 if i%2 else -1),p=1.3)))
        for a in(-1.5,-.5,.5,1.5): P.fill('cream',X(disc(.42*math.sin(a),-.42*math.cos(a),.42,20)),('red',))
        for a in(-1.0,0,1.0): P.line('red',X([(.30*math.sin(a),-.30*math.cos(a)),(.82*math.sin(a),-.82*math.cos(a))]),LW*.9,off=('cream',))
        for i in range(7): a=-1.2+2.4*i/6; P.fill('red',X(leaf(0,.02,.52,.075,a-math.pi/2,p=1.3)),('cream',))
        P.fill('cream',X(disc(0,.10,.15,14))); P.fill('cream',X(taper(crom([(0,.35),(.10,.9),(-.05,1.5),(-.35,1.9)],8),.05,.05,.02))); P.fill('red',X(leaf(.05,.8,.75,.14,.35,.25,p=1.2))); P.fill('cream',X(leaf(.0,1.05,.70,.12,2.7,-.2,p=1.2)))
    for cx,cy in((0.,0.),(.5,.5)):
        palmette(cx,cy+.105); wreath(cx,cy+.470); basket(cx,cy+.800)
        def s(X):
            feather(X,crom([(.150,.300),(.182,.240),(.176,.172),(.146,.112),(.150,.060)],10),.030,6); feather(X,crom([(.166,.318),(.224,.300),(.262,.244),(.262,.184),(.226,.150)],10),.026,6)
            P.fill('red',X(taper(crom([(.150,.318),(.128,.300),(.120,.268)],6),.0016,.0050,.0016))); [P.fill('red',X(leaf(x,y,l,.0082,a,.2,p=1.2))) for x,y,l,a in((.160,.326,.045,1.9),(.176,.328,.045,1.1))]
        mir(cx,cy,s); poppy(cx+.248,cy+.425,.056,.30); poppy(cx-.248,cy+.425,.056,-.30)
    SY=[(1,0,0),(-1,0,0),(1,.5,.5),(-1,.5,.5)]
    def big(r,g):
        a=g.uniform(0,6.28); s=g.choice((-1,1)); c=curl(0,0,r*.92,a,s,1.25,.80,34); o=[('cream',taper(c,.0014,min(.0052,r*.16),.0016),0)]
        for q in(.30,.62): i=int(q*34); d=c[i]/np.linalg.norm(c[i]); o.append(('red' if g.random()<.42 else 'cream',leaf(c[i][0]*.92,c[i][1]*.92,r*.62,r*.13,math.atan2(d[1],d[0])+s*.9,p=1.1),0))
        return o
    n1=fillers(P,'',.0215,big,SY,3)
    def tiny(r,g): a=g.uniform(0,6.28); s=g.choice((-1,1)); r=min(r+.004,.019); return [('faint',curl(0,0,r,a,s,1.15,.75,20),LW*1.05)]
    n2=fillers(P,'',.0052,tiny,SY,5,2600,512,.0030); print('fillers',n1,n2)
    C=512; W=1024; k=W//C; fa,cr,rd=[pile(P.m[q],C,.42) for q in('faint','cream','red')]; g=np.random.default_rng(4); U=lambda a:np.repeat(np.repeat(a,k,0),k,1)
    cr=cr*(1-rd); fa=fa*(1-cr)*(1-rd); print('cover: faint %.2f cream %.2f red %.2f'%(fa.mean(),cr.mean(),rd.mean()))
    col=np.ones((C,C,3),'f4')*lin('#2a3852'); col=mix(col,fa,lin('#4c5d78')); col=mix(col,cr,lin('#cfc4a6')); col=mix(col,rd,lin('#8a352c')); col*=(1+g.normal(0,.085,(C,C,1)))*(1+.04*noise(C,5,6))[...,None]; col=U(col)
    lean=cv2.GaussianBlur(g.normal(0,1.,(C,C)).astype('f4'),(0,0),.7); lean=cv2.resize(lean,(W,W),interpolation=cv2.INTER_CUBIC); fig=np.maximum(cr,rd)+.35*fa; hgt=cv2.GaussianBlur(U(fig.astype('f4')),(0,0),2.4)
    y,x=np.mgrid[:W,:W]; rib=.5+.5*np.cos(y*math.pi*2/8.); save('fs_moq.jpg',col*(.93+.07*rib)[...,None],90); nmap('fs_moq_n.png',lean*.42+hgt*1.3+rib*.22,1.)
    cv2.imwrite('out/fs_tex_moq.jpg',np.vstack([np.hstack([cv2.imread('tex/fs_moq.jpg')]*2)]*2)[:1500,:1500],[1,92])

# ================ cretonne of the second class berth curtains: 2 ft repeat
# after the cloth in E-89 and E-90 (scaled pomegranates in a wavy band, curling flame-shaped petals, willow leaves on winding stems, ragged flowers), coloured from the company plate: cream ground, red flowers, grey-green leaves
if on('curt'):
    P=Pat(2048,names='flame flame2 band scale cut leaf red pink')
    def over(k,p,gap=None):   # lay a shape over what is there, with a thin bare line round it
        if gap is not None: P.fill('cut',gap,[q for q in P.m if q!='cut'])
        P.fill(k,p,[q for q in P.m if q!=k])
    BD=crom([(0,-.56),(.12,-.40),(.26,-.16),(.27,.10),(.17,.33),(0,.43)],9); BD=np.r_[BD,(BD*[-1,1])[::-1][1:-1]]
    def pome(cx,cy,s,an):
        """pomegranate, point up before it is turned; s: its height"""
        c,q=math.cos(an),math.sin(an); X=lambda p:np.asarray(p,float)*s@np.array([[c,q],[-q,c]])+[cx,cy]
        for sg in(1,-1):   # flames from the foot, curling out and over
            for i,(l,a,b) in enumerate(((1.30,.15,2.3),(1.20,.55,2.1),(1.02,.98,1.9),(.84,1.45,1.6),(.66,1.95,1.2))):
                t=np.linspace(0,1,22); th=a+b*t**1.5; path=np.c_[sg*np.cumsum(np.sin(th))*l/22,.36-np.cumsum(np.cos(th))*l/22]; over('flame' if i%2 else 'flame2',X(taper(path,.045,.095,.004)),X(taper(path,.063,.115,.012))); P.line('cut',X(path[2:-4]),.0018)
        for i,a in enumerate((-.62,-.22,.22,.62)): over('flame2' if i%3 else 'flame',X(leaf(0,.36,.50,.075,math.pi/2+a,.25*np.sign(a),p=1.35)),X(leaf(0,.36,.53,.090,math.pi/2+a,.25*np.sign(a),p=1.35)))
        L=BD*1.24; t=np.gradient(L,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True)+1e-9; nn=np.c_[-t[:,1],t[:,0]]; arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(L,axis=0),axis=1))]; k=np.linspace(0,arc[-1],300); I=lambda v:np.c_[np.interp(k,arc,v[:,0]),np.interp(k,arc,v[:,1])]; wav=I(L)+I(nn)*(.040*np.sin(k/arc[-1]*2*math.pi*13))[:,None]
        P.fill('cut',X(BD*1.42),[q for q in P.m if q!='cut']); P.line('band',X(wav),.0052,True); P.line('band',X(I(L)-I(nn)*(.040*np.sin(k/arc[-1]*2*math.pi*13))[:,None]),.0022,True)
        body=Pat(P.w,names='a'); body.fill('a',X(BD)); tri=Pat(P.w,names='a'); g=.0145
        for j in range(int(1.3*s/g)+4):
            for i in range(int(.9*s/g)+4): x=-.45*s+(i+.5*(j%2))*g; y=-.62*s+j*g*.82; p=np.array([(x-g*.47,y+g*.36),(x,y-g*.42),(x+g*.47,y+g*.36)])/s; tri.fill('a',X(p))
        P.m['scale']=np.maximum(P.m['scale'],np.minimum(body.m['a'],tri.m['a'])); P.line('band',X(BD),.0034,True)
    def spray(p,n,l,w,s0=1,st=.0036,a0=.60):
        """a winding stem with willow leaves left and right"""
        p=crom(p,14); P.fill('leaf',taper(p,st*.8,st,st*.35),('cut',)); d=np.gradient(p,axis=0); a=np.arctan2(d[:,1],d[:,0])
        for i,q in enumerate(np.linspace(.05,.97,n)):
            j=min(int(q*len(p)),len(p)-1); sd=s0*(1 if i%2 else -1); e=.70+.30*math.sin(math.pi*q)+.12*(i%3==0); an=a[j]+sd*(a0+.22*(i%3==1)); lf=leaf(p[j,0],p[j,1],l*e,w*e,an,-.14*sd,p=.95); over('leaf',lf); P.line('cut',[p[j]+l*e*f_*np.array([math.cos(an-.10*sd*f_),math.sin(an-.10*sd*f_)]) for f_ in(.18,.40,.62)],.0010)
        P.fill('leaf',leaf(p[-1,0],p[-1,1],l*.8,w*.8,a[-1]))
    def bloom(x,y,r,an):
        for i in range(5): a=an+2*math.pi*(i+.5)/5; over('leaf',leaf(x+r*.55*math.cos(a),y+r*.55*math.sin(a),r*.62,r*.13,a))
        for i in range(5):
            a=an+2*math.pi*i/5; over('red',leaf(x,y,r,r*.40,a,p=1.35),leaf(x,y,r*1.05,r*.46,a,p=1.35))
            for q in(-.26,.26): over('red',leaf(x+r*.60*math.cos(a+q*.6),y+r*.60*math.sin(a+q*.6),r*.52,r*.15,a+q*1.5,p=1.1))
        for i in range(5):
            a=an+2*math.pi*i/5
            for q in(-.22,0,.22): P.line('pink',[(x+.24*r*math.cos(a+q),y+.24*r*math.sin(a+q)),(x+(.78-abs(q))*r*math.cos(a+q*.8),y+(.78-abs(q))*r*math.sin(a+q*.8))],.0022)
        over('cut',disc(x,y,r*.18,16)); over('red',disc(x,y,r*.10,12))
    def bud(x,y,r,a):
        for q in(-.66,.66): over('leaf',leaf(x,y,r*.62,r*.15,a+q,p=.9))
        over('red',leaf(x,y,r,r*.36,a,p=.95),leaf(x,y,r*1.05,r*.44,a,p=.95)); [over('red',leaf(x,y,r*.98,r*.17,a+q,-.25*np.sign(q),p=1.3)) for q in(-.36,.36)]; [P.line('pink',[(x+.25*r*math.cos(a+q),y+.25*r*math.sin(a+q)),(x+.80*r*math.cos(a+q*.6),y+.80*r*math.sin(a+q*.6))],.0018) for q in(-.15,.15)]
    for F in(1,-1):   # second column: the first turned over and dropped half a repeat
        ox,oy=(0,0) if F>0 else (.5,.5); G=lambda *p:[(F*x+ox,y+oy) for x,y in p]
        x,y=G((.02,.215))[0]; pome(x,y,.27,F*.28); x,y=G((-.055,.690))[0]; pome(x,y,.215,-F*.55)
    for F in(1,-1):
        ox,oy=(0,0) if F>0 else (.5,.5); G=lambda *p:[(F*x+ox,y+oy) for x,y in p]; A=lambda a:a if F>0 else math.pi-a
        spray(G((.135,.98),(.235,.84),(.245,.68),(.175,.55),(.205,.40),(.275,.30),(.265,.14),(.200,.02)),19,.090,.0165,F); spray(G((.235,.84),(.10,.86),(.0,.93),(-.09,.90),(-.13,.82)),8,.074,.0140,-F); spray(G((.175,.55),(.09,.50),(.0,.52),(-.08,.47)),7,.072,.0140,F); spray(G((.275,.30),(.34,.36),(.37,.46)),5,.070,.0140,F)
        for (x,y),r,a in(((.250,.755),.062,.3),((-.01,.515),.056,1.0),((.262,.225),.058,.7)): x,y=G((x,y))[0]; bloom(x,y,r,a)
        for (x,y),r,a in(((-.13,.82),.060,-1.9),((-.08,.47),.056,-2.6),((.37,.46),.054,1.0),((.16,.965),.050,2.4)): x,y=G((x,y))[0]; bud(x,y,r,A(a))
    def sprig(r,g):
        a=g.uniform(0,6.28); c,s=math.cos(a),math.sin(a)
        if r<.026: return [('leaf',leaf(-r*1.0*c,-r*1.0*s,r*2.0,min(r*.40,.0125),a,.12),0)]
        r=min(r,.060); st=crom([(-r*.95*c,-r*.95*s),(-.1*r*c+.12*r*s,-.1*r*s-.12*r*c),(r*.55*c,r*.55*s)],6); o=[('leaf',taper(st,.0022,.0024,.0010),0)]
        return o+[('leaf',leaf(st[i][0],st[i][1],r*l,r*.20,a+q,-.12*np.sign(q),p=.95),0) for i,q,l in((2,.62,.82),(5,-.66,.90),(8,.58,.86),(11,-.35,.72))]
    print('sprigs',fillers(P,'',.0150,sprig,[(1,0,0),(-1,.5,.5)],7,160,512,.0045))
    W=1024; f={k:down(m,2).astype('f4')/255 for k,m in P.m.items()}; g=np.random.default_rng(6); base=lin('#eee5c9'); col=np.ones((W,W,3),'f4')*base; bl=noise(W,150,11)
    for k,h in(('flame2','#c2bf97'),('flame','#a5a97d'),('scale','#b09c5c'),('band','#8c9160'),('leaf','#66714a'),('red','#a8433a'),('pink','#dda68c')): col=mix(col,f[k]*(1-.05*(1+bl).clip(0,2)),lin(h))
    y,x=np.mgrid[:W,:W]; th=.5+.25*np.sin(x*math.pi/2)+.25*np.sin(y*math.pi/2); col*=(.955+.045*th+g.normal(0,.012,(W,W)))[...,None]; print('bare ground %.2f'%(1-np.clip(sum(f[k] for k in f if k not in('cut','pink')),0,1).mean())); save('fs_curt.jpg',col,91); cv2.imwrite('out/fs_tex_curt.jpg',np.vstack([np.hstack([cv2.imread('tex/fs_curt.jpg')]*2)]*2)[:1500,:1500],[1,92])

# ================ the third class coverlet of 1911: 4.6 by 6.9 ft, one picture for the whole cloth
# after the surviving red and cream company coverlet dated 1911 (private collection, photographs credited in the notes). The parts are the same: belt round the burgee, daisies, five-petalled flowers and leaf sprays on a finely striped ground,
# two leaf borders between zigzags, a lozenge edge with the date in a small box. The drawing and its arrangement are new.
def letters(m,txt,cx,cy,r,a0,a1,size,font='/System/Library/Fonts/Supplemental/Rockwell.ttc',idx=2,v=255):
    """capitals round the outside of a circle, a0 to a1 in degrees clockwise from the top"""
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype(font,size,index=idx) if font.endswith('ttc') else ImageFont.truetype(font,size); wd=[f.getlength(c) if c!=' ' else size*.42 for c in txt]; tot=sum(wd); at=0
    for c,w in zip(txt,wd):
        a=math.radians(a0+(a1-a0)*(at+w/2)/tot); at+=w
        if c==' ': continue
        im=Image.new('L',(size*2,size*2),0); ImageDraw.Draw(im).text((size,size),c,font=f,fill=255,anchor='mm'); im=np.array(im.rotate(-math.degrees(a),resample=Image.BICUBIC)); x,y=int(cx+r*math.sin(a)-size),int(cy-r*math.cos(a)-size); q=m[y:y+2*size,x:x+2*size]; q[:]=np.maximum(q,im) if v else np.minimum(q,255-im)
def garter(fig,cut,cx,cy,R,W,star_only=False):
    """belt and buckle round the company's burgee (or its star). cx,cy,R in units of the width W"""
    C=lambda r,w,m=fig,v=255:cv2.circle(m,(int(cx*W*16),int(cy*W*16)),int(r*W*16),v,max(1,int(w*W)),AA,4); lw=.036*R
    C(R,lw); C(R*.71,lw); letters(fig,'WHITE STAR LINE',cx*W,cy*W,R*.846*W,-112,92,int(R*.272*W)); L=lambda *p:[(cx+R*x,cy+R*y) for x,y in p]; F=lambda m,p,v=255:fill(m,np.asarray(L(*p))*W,v)
    for a in(103,120): cv2.circle(fig,(int((cx+.855*R*math.sin(math.radians(a)))*W),int((cy-.855*R*math.cos(math.radians(a)))*W)),int(.026*R*W),255,-1,AA)
    # below: the keeper with the loose end hanging from it, and to the left the buckle with its tongue
    A=lambda a,r:(r*math.sin(math.radians(a)),-r*math.cos(math.radians(a))); arcs=lambda r,a0,a1,n=8:np.array(L(*[A(q,r) for q in np.linspace(a0,a1,n)]))*W
    F(fig,[A(q,1.12) for q in range(172,240,4)]+[A(q,.60) for q in range(238,170,-4)],0); [line(fig,arcs(r,a0,a1),lw*W) for r in(1.0,.71) for a0,a1 in((172,178),(197,213),(233,241))]
    kp=[A(178,1.07),A(178,.63),A(197,.63),A(197,1.07)]; F(fig,kp); [[cv2.circle(cut,tuple(int(v*W*16) for v in L(A(q,r))[0]),int(.018*R*W*16),255,-1,AA,4) for q in(181,184.5,188,191.5,194.5)] for r in(.69,.78,.87,.96)]
    end=[A(179,1.07),A(176.5,1.17),A(180,1.26),A(184,1.23),A(187.5,1.36),A(191,1.23),A(195,1.26),A(198.5,1.17),A(196,1.07)]; F(fig,crom(end,5)); F(cut,crom([A(182.5,1.10),A(182,1.17),A(187.5,1.26),A(193,1.17),A(192.5,1.10)],5)); F(fig,crom([A(185,1.10),A(187.5,1.22),A(190,1.10)],5)); F(cut,[A(186.6,1.11),A(187.5,1.17),A(188.4,1.11)])
    bk=[A(211,1.12),A(218,1.16),A(225,1.16),A(232,1.12),A(233.5,1.0),A(231.5,.855),A(234.5,.71),A(233,.585),A(224,.55),A(213,.55),A(206,.585),A(207,.71),A(211,.855),A(209.5,1.0)]; F(fig,bk,0); F(cut,bk,0); line(fig,np.array(L(*bk))*W,.048*R*W,255,True); line(fig,arcs(.855,204,227,5),.034*R*W); F(fig,[A(224,.93),A(232.5,.855),A(224,.78)])
    s5=lambda x,y,r,rot=0:[(x+(r if i%2==0 else r*.40)*math.sin(rot+math.pi*i/5),y-(r if i%2==0 else r*.40)*math.cos(rot+math.pi*i/5)) for i in range(10)]
    if star_only: F(fig,s5(0,0,.50,.12)); return
    line(fig,np.array(L((-.42,-.34),(-.20,.46)))*W,.042*R*W); cv2.circle(fig,tuple(int(v*W*16) for v in L((-.43,-.38))[0]),int(.040*R*W*16),255,-1,AA,4)   # the staff
    top=crom([(-.36,-.33),(-.16,-.27),(.06,-.36),(.28,-.31),(.52,-.40)],6); bot=crom([(.50,.02),(.30,.03),(.10,.10),(-.08,.06),(-.235,.14)],6); F(fig,list(top)+[(.24,-.17)]+list(bot)); F(cut,s5(-.02,-.10,.155,.18))
if on('cover'):
    W,HH=2048,3072; P=Pat(W,HH,names='fig cut block'); P.wrapx=P.wrapy=False; fig,cut,blk=(P.m[k] for k in('fig','cut','block')); Y1=1.5; g=np.random.default_rng(11)
    def rng(d,v,m): cv2.rectangle(m,(int(d*W),int(d*W)),(W-1-int(d*W),HH-1-int(d*W)),v,-1)
    E0,E1,E2,E3,E4,E5=.050,.062,.128,.142,.206,.222   # edge band | zigzag | first border | zigzag | second border | zigzag | field
    rng(E1,255,fig); rng(E2,0,fig); rng(E3,255,fig); rng(E4,0,fig); rng(0,255,blk); rng(E5,0,blk)
    def zig(d,amp,n,w,v=255,m=fig):   # zigzag along a rectangle d in from the edge
        a,b=d,1-d; c,e=d,Y1-d; q=[]
        for (x0,y0),(x1,y1) in(((a,c),(b,c)),((b,c),(b,e)),((b,e),(a,e)),((a,e),(a,c))):
            l=abs(x1-x0)+abs(y1-y0); k=max(2,round(l/n)); nx,ny=(y1-y0)/l,-(x1-x0)/l
            for i in range(k): q+=[(x0+(x1-x0)*(i+f_)/k+nx*amp*s_,y0+(y1-y0)*(i+f_)/k+ny*amp*s_) for f_,s_ in((0,-1),(.5,1))]
        line(m,np.array(q)*W,w*W,v,True)
    for d in(E1,E3): zig(d+.0005,.0030,.0125,.0060)
    for d in(E2,E4): zig(d-.0005,.0030,.0125,.0060)
    zig((E0+E1)/2-.001,.0024,.0125,.0022); zig((E2+E3)/2,.0024,.0125,.0022); zig((E4+E5)/2+.001,.0024,.0125,.0022); zig(E5-.001,.0022,.0125,.0014)
    # lozenge edge
    nx,ny=round((1-E0)/E0*.80),round((Y1-E0)/E0*.80); 
    def loz(cx,cy,s):
        D=lambda r:[(cx+r*s,cy),(cx,cy+r*s),(cx-r*s,cy),(cx,cy-r*s)]; P.fill('fig',D(.46)); P.fill('cut',D(.20))
        for a in(1,-1):
            for b in(1,-1): P.fill('fig',[(cx+a*.50*s,cy+b*.18*s),(cx+a*.18*s,cy+b*.50*s),(cx+a*.30*s,cy+b*.50*s),(cx+a*.50*s,cy+b*.30*s)])
    s=E0*.98; k=round((1-s)/s)
    for i in range(k+1):
        x=s/2+(1-s)*i/k; loz(x,s/2,s); loz(x,Y1-s/2,s)
    k=round((Y1-s)/s)
    for i in range(1,k): y=s/2+(Y1-s)*i/k; loz(s/2,y,s); loz(1-s/2,y,s)
    # leaf borders: pale on red
    def lobed(x,y,l,a,m='cut',v='fig'):
        for q,f_ in((0,1.),(.62,.80),(-.62,.80),(1.18,.56),(-1.18,.56)): P.fill(m,leaf(x,y,l*f_,l*.17,a+q,p=1.15))
        P.fill(m,disc(x+.22*l*math.cos(a),y+.22*l*math.sin(a),l*.23,16))
        for q,f_ in((0,.86),(.62,.62),(-.62,.62),(1.18,.40),(-1.18,.40)): P.line(v,[(x,y),(x+l*f_*math.cos(a+q),y+l*f_*math.sin(a+q))],.0013,off=(m,))
    def daisy(x,y,r,n=9,m='cut',v='fig'):
        for p in flower(x,y,r,n,r*.30,.3,p=1.35): P.fill(m,p)
        P.fill(v,disc(x,y,r*.30,14),(m,)); P.fill(m,disc(x,y,r*.17,12),(v,) if 0 else ())
    def band(d0,d1,per):
        c=(d0+d1)/2; h=(d1-d0)/2; a,b=c,1-c; t,e=c,Y1-c
        for (x0,y0),(x1,y1) in(((a,t),(b,t)),((b,t),(b,e)),((b,e),(a,e)),((a,e),(a,t))):
            l=abs(x1-x0)+abs(y1-y0); n=round(l/per); ux,uy=(x1-x0)/l,(y1-y0)/l; an=math.atan2(uy,ux); G=lambda u,v:(x0+ux*u-uy*v,y0+uy*u+ux*v); st=[]
            for i in range(n):
                u=l*(i)/n; q=l/n; s_=1 if i%2 else -1
                lobed(*G(u-.026,-s_*h*.46),h*1.72,an+s_*.50); daisy(*G(u+q*.49,s_*h*.40),h*.56); daisy(*G(u+q*.70,-s_*h*.42),h*.52,8)
                for du,dv,ll,aa in((.36,-.74,.42,.10),(.46,-.42,.40,-.35),(.27,.70,.40,.25),(.70,.62,.40,.55),(.78,.22,.36,.15),(.86,-.78,.34,-.3)): P.fill('cut',leaf(*G(u+q*du,s_*h*dv),h*ll*1.15,h*.17,an+s_*aa,p=.8))
                st+=[G(u,0),G(u+q*.5,s_*h*.10)]
            P.line('cut',crom(st,6),.0018)
    band(E1+.006,E2-.006,.103); band(E3+.006,E4-.006,.099)
    # the field: right half drawn, then mirrored
    MR=[(1,0,0),(-1,1,0)]
    def two(f):
        for s_ in(1,-1):
            for t_ in(1,-1): f(lambda q:np.asarray(q)*[s_,t_]+[.5,.75])
    def bigdaisy(X,x,y,r):
        for p in flower(x,y,r,12,r*.165,.13,p=1.5): P.fill('fig',X(p)); 
        for i in range(12): a=.13+2*math.pi*(i+.5)/12; P.line('cut',X([(x+.36*r*math.cos(a),y+.36*r*math.sin(a)),(x+.74*r*math.cos(a),y+.74*r*math.sin(a))]),.0014)
        P.fill('cut',X(disc(x,y,r*.36,20))); P.fill('fig',X(disc(x,y,r*.24,16)),('cut',))
    def five(X,x,y,r,a=0.):
        for p in flower(x,y,r,5,r*.30,a,p=1.0): P.fill('fig',X(p))
        P.line('cut',X(disc(x,y,r*.22,14)),.0014,True); [P.line('cut',X([(x+.26*r*math.cos(a+1.2566*i),y+.26*r*math.sin(a+1.2566*i)),(x+.70*r*math.cos(a+1.2566*i),y+.70*r*math.sin(a+1.2566*i))]),.0011) for i in range(5)]
    def twig(X,p,n,l,w,sd=1):
        p=crom(p,10); P.line('fig',X(p),.0022); d=np.gradient(p,axis=0); a=np.arctan2(d[:,1],d[:,0])
        for i,q in enumerate(np.linspace(.14,.96,n)):
            j=int(q*(len(p)-1)); s_=sd*(1 if i%2 else -1); b=a[j]+s_*.72; lf=leaf(p[j,0],p[j,1],l,w,b,-.12*s_,p=.9); P.fill('fig',X(lf)); P.line('cut',X([p[j]+.18*l*np.array([math.cos(b),math.sin(b)]),p[j]+.78*l*np.array([math.cos(b-.10*s_),math.sin(b-.10*s_)])]),.0011)
        P.fill('fig',X(leaf(p[-1,0],p[-1,1],l,w,a[-1],p=.9)))
    def bell(X,x,y,r,a):
        for q in(-.42,0,.42): P.fill('fig',X(leaf(x,y,r,r*.17,a+q,-.3*q,p=1.0)))
        P.line('cut',X([(x+.3*r*math.cos(a+.2),y+.3*r*math.sin(a+.2)),(x+.75*r*math.cos(a+.2),y+.75*r*math.sin(a+.2))]),.0011)
    def quarter(X):   # measured from the middle: x across, y down
        bigdaisy(X,.205,.455,.043); bigdaisy(X,.105,.330,.040); bigdaisy(X,.222,.205,.041)
        five(X,.110,.462,.027,.3); five(X,.176,.300,.027,1.); five(X,.140,.232,.026,.5); five(X,.236,.060,.026,.2)
        twig(X,[(.115,.375),(.150,.410),(.150,.460),(.135,.500)],6,.034,.0062); twig(X,[(.205,.410),(.215,.370),(.245,.330),(.240,.280)],6,.035,.0064,-1); twig(X,[(.222,.160),(.240,.120),(.215,.095),(.200,.075)],5,.034,.0062); twig(X,[(.105,.288),(.075,.262),(.060,.230),(.030,.222)],5,.034,.0064,-1); twig(X,[(.060,.330),(.035,.372),(.040,.42),(.066,.462)],6,.034,.0062)
        st=crom([(.180,.350),(.165,.368),(.170,.392)],8); P.line('fig',X(st),.0020); [bell(X,x,y,.026,a) for x,y,a in((.170,.390,1.7),(.182,.352,.2),(.186,.374,.9))]
        [bell(X,x,y,.024,a) for x,y,a in((.030,.468,2.4),(.022,.488,1.7),(.252,.250,-.5))]
    two(quarter); X0=lambda q:np.asarray(q)+[.5,.75]
    for s_ in(1,-1): bigdaisy(X0,0,s_*.455,.042); five(X0,0,s_*.335,.030,.31*s_)
    R_=.158; cv2.circle(blk,(W//2,HH//2),int((R_*1.10)*W),255,-1)
    def bit(r,g_):
        a=g_.uniform(0,6.28); r=min(r,.030); c,q=math.cos(a),math.sin(a)
        if r<.0135: return [('fig',leaf(-r*c,-r*q,2*r,min(.0066,r*.42),a,.15,p=.9),0)]
        return [('fig',[(-r*c,-r*q),(.35*r*c,.35*r*q)],.0020),('fig',leaf(.25*r*c,.25*r*q,r*.95,r*.21,a,.1,p=.9),0)]+[('fig',leaf(k_*r*c,k_*r*q,r*.92,r*.20,a+t_,-.2*np.sign(t_),p=.9),0) for k_,t_ in((-.55,.72),(-.30,-.78),(.0,.60))]
    print('leaves',fillers(P,'',.0105,bit,[(1,0,0),(-1,1,0),(1,0,1.5,-1),(-1,1,1.5,-1)],3,120,512,.0045))
    c_=(W//2,HH//2); cv2.circle(fig,c_,int(R_*1.07*W),0,-1); cv2.circle(cut,c_,int(R_*1.07*W),0,-1); garter(fig,cut,.5,.75,R_,W)
    bx=(.468,Y1-E0+.006,.532,Y1-.012); [cv2.rectangle(m,(int(bx[0]*W),int(bx[1]*W)),(int(bx[2]*W),int(bx[3]*W)),v,-1) for m,v in((fig,0),(cut,0))]; cv2.rectangle(fig,(int(bx[0]*W),int(bx[1]*W)),(int(bx[2]*W),int(bx[3]*W)),255,5,AA)
    from PIL import Image,ImageDraw,ImageFont; t=Image.fromarray(fig); ImageDraw.Draw(t).text(((bx[0]+bx[2])/2*W,(bx[1]+bx[3])/2*W),'1911',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Rockwell.ttc',44,index=2),fill=255,anchor='mm'); fig=np.array(t)
    y,x=np.mgrid[:HH,:W].astype('f4'); red=(fig>127)&~(cut>127); ph=((x+y*.86)/W/.0140)%1; field=(x>E5*W)&(x<W-E5*W)&(y>E5*W)&(y<HH-E5*W); band_=(x>E1*W)&(x<W-E1*W)&(y>E1*W)&(y<HH-E1*W)&~field; v=red.astype('f4'); v=np.where(field&~red&(ph<.105),.86,v); v=np.where(field&red&(ph<.10),.55,v); v=np.where(band_&red&(ph<.11),.62,v); mk=down(v.astype('f4'),2); w,h=W//2,HH//2
    gx=np.random.default_rng(2).normal(0,1,(h,w)).astype('f4'); fl=cv2.GaussianBlur(gx,(1,5),0)*1.6*.035*mk+cv2.GaussianBlur(gx,(5,1),0)*1.6*.022*(1-mk); y,x=np.mgrid[:h,:w]; rep=.965+.035*np.cos(y*math.pi*2/3.)
    col=mix(np.ones((h,w,3),'f4')*lin('#e3d9c6'),mk,lin('#b2373c')); col*=((1+fl)*rep)[...,None]; edge=np.clip(cv2.GaussianBlur(mk,(0,0),1.6)-mk,0,1); col*=(1-.22*edge)[...,None]; save('fs_cover.jpg',col,92); cv2.imwrite('out/fs_tex_cover.jpg',cv2.imread('tex/fs_cover.jpg'))

# ================ the white embossed counterpane of the second class berths: 4.6 by 6.9 ft, same uv as the coverlet
# after the surviving company counterpane (white damask, belt round a star, fans, pip lattice, stepped bands, leaves); E-90 shows a faint raised figure of this kind on the lower berth
if on('quilt'):
    W,HH=1024,1536; H=np.zeros((HH,W),'f4'); z=lambda:np.zeros((HH,W),'u1'); y,x=np.mgrid[:HH,:W].astype('f4'); u=x/W; v=y/W; cx,cy=.5,.75
    def up(m,h,r=3.): d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5); return h*np.clip(d/r,0,1)**.6   # padded: rises from its edge
    m=z(); q=z(); garter(m,q,cx,cy,.150,W,True); m[q>127]=0; bel=up(m,1.,2.5)
    du,dv=np.abs(u-cx),np.abs(v-cy); r=np.hypot(du,dv); s8=lambda a:np.minimum(np.minimum(np.floor(a/.022)*.022,9),9)
    dia=np.floor(du/.022)*.022*.9+np.floor(dv/.022)*.022*.62   # stepped lozenge round the belt
    pips=((np.floor(x/7)+np.floor(y/7))%2==0)&(np.hypot(x%7-3,y%7-3)<2.4); reg=(dia<.300)&(r>.166); H+=np.where(reg,pips*.75,0)
    for a in(.300,.330): H+=.9*np.exp(-((dia-a-.012)/.0085)**2)
    B=Pat(W,HH,names='a b c'); B.wrapx=B.wrapy=False
    def fan_(x0,y0,R,a):
        for i in range(9): t=a-1.15+2.3*i/8; B.fill('a',leaf(x0+R*.34*math.cos(t),y0+R*.34*math.sin(t),R*.66,R*.105,t,p=1.5))
        B.fill('a',disc(x0,y0,R*.28,20))
    for sx in(1,-1):
        fan_(cx+sx*.150*1.38,cy,.105,0 if sx>0 else math.pi)
        for sy in(1,-1):
            for (x0,y0,l,a) in((.300,.140,.080,.5),(.330,.205,.085,1.0),(.285,.250,.075,1.7),(.395,.120,.070,.1),(.230,.330,.080,1.2),(.160,.360,.075,1.75),(.380,.330,.090,.7),(.300,.420,.080,1.4),(.110,.440,.070,1.0),(.410,.440,.075,1.5),(.210,.500,.085,.4),(.060,.520,.07,1.8)):
                for k,(da,f_) in enumerate(((0,1.),(.55,.78),(-.55,.78))): t=a+da; B.fill('b',leaf(cx+sx*x0,cy+sy*y0,l*f_,l*.17,math.atan2(sy*math.sin(t),sx*math.cos(t)),.1*sx*sy,p=1.))
            st=crom([(.10,.40),(.20,.42),(.30,.36),(.34,.24),(.42,.15)],10); B.line('c',np.array([(cx+sx*a,cy+sy*b) for a,b in st]),.006); st=crom([(.06,.56),(.18,.54),(.30,.50),(.40,.40),(.44,.30)],10); B.line('c',np.array([(cx+sx*a,cy+sy*b) for a,b in st]),.006)
    for sy in(1,-1): fan_(cx,cy+sy*.265,.110,sy*math.pi/2)
    H+=up(B.m['a'],1.,4)+up(B.m['b'],1.05,5)+up(B.m['c'],.8,3)
    e=np.minimum(np.minimum(u,1-u),np.minimum(v,1.5-v)); H=np.where(e<.115,0,H); H+=np.where((e>.030)&(e<.085),pips*.75,0)
    for a in(.018,.097,.112): H+=.9*np.exp(-((e-a)/.0045)**2)
    H=np.maximum(H*np.where(r<.168,0,1),0)+bel; g=np.random.default_rng(3); H=cv2.GaussianBlur(H,(0,0),1.1); w2=.5+.25*np.sin(x*math.pi/1.5)+.25*np.sin(y*math.pi/1.5); soft=noise(HH,7,5,m=W)*.7
    nmap('fs_quilt_n.png',H*1.15+soft*.55+g.random((HH,W)).astype('f4')*.16,1.); cav=np.clip(cv2.GaussianBlur(H,(0,0),4)-H,0,1); lit=np.roll(H,-2,0)-np.roll(H,2,0)
    c=lin('#f0ede4')*(1-.10*cav-.030*np.clip(lit,-1,1)+.012*soft+.02*(w2-.5))[...,None]; save('fs_quilt.jpg',np.clip(c,0,1),93)
    n=cv2.imread('tex/fs_quilt_n.png').astype('f4')/255*2-1; n=n[:,:,::-1]; l=np.array([-.55,.45,.70]); sh=np.clip((n*l/np.linalg.norm(l)).sum(2),0,1); cv2.imwrite('out/fs_tex_quilt.jpg',np.clip(cv2.imread('tex/fs_quilt.jpg')*sh[...,None]*1.25,0,255))

# ================ mahogany, french polished and gone dark: 4 ft along the grain (u) by 2 ft (v)
if on('wood'):
    W=1024; g=np.random.default_rng(21); y,x=np.mgrid[:W,:W].astype('f4')/W
    warp=noise(W,2.2,31,ax=2.2)*.030+noise(W,6,32,ax=4.)*.008; q=y+warp; ringy=.5+.5*np.sin(q*2*math.pi*9+noise(W,2,33,ax=3.)*1.5); fine=noise(W,70,34,ax=26.); fine2=noise(W,170,35,ax=30.)
    rib=np.clip(noise(W,8,36,ax=1.8,ay=1.),-2,2)*np.clip(noise(W,2.5,37)*.5+.35,0,1)   # ribbon figure, in patches
    pore=(g.random((W,W))>.9905).astype('f4'); pore=np.clip(cv2.GaussianBlur(np.tile(pore,(1,3)),(31,1),5.5)[:,W:2*W]*9,0,1)
    t=np.clip(.40+.20*(ringy-.5)+.085*fine+.045*fine2+.085*rib,0,1); a,b,c_=lin('#250f09'),lin('#4a2216'),lin('#6c3621')
    col=np.where((t<.5)[...,None],a+(b-a)*(t/.5)[...,None],b+(c_-b)*((t-.5)/.5)[...,None]).astype('f4'); col*=(1-.42*pore)[...,None]; save('fs_mahog.jpg',col,92)

# ================ small cloths, one sheet of 1024 by 512: check pillow (left half, 1.9 by 1.9 ft), towel (next quarter, .95 ft wide by 1.9 long, striped ends below), ticking (last quarter, top half), grey blanket with its stripe (last quarter, bottom half)
if on('small'):
    H,W=512,1024; y,x=np.mgrid[:H,:W].astype('f4'); g=np.random.default_rng(5); col=np.zeros((H,W,3),'f4'); th=.5+.25*np.sin(x*math.pi/1.5)+.25*np.sin(y*math.pi/1.5); wh=lin('#ece8de'); fl=cv2.GaussianBlur(g.normal(0,1,(H,W)).astype('f4'),(3,1),0)*.028+cv2.GaussianBlur(g.normal(0,1,(H,W)).astype('f4'),(1,3),0)*.028
    n=512/26.; sq=lambda a:np.clip((np.abs(((a/n)%1)-.5)-.25)*n+.5,0,1); k=(sq(x)+sq(y))/2; lev=np.where(k>.75,.94,np.where(k>.25,.50,.0)); lev=cv2.GaussianBlur(lev.astype('f4'),(0,0),.6); A=mix(np.ones((H,W,3),'f4')*wh,lev,lin('#33425f')); col[:,:512]=A[:,:512]
    T=np.ones((H,W,3),'f4')*lin('#efece4'); d=np.minimum(y,1e9)
    for a,b in((398,424),(434,440),(384,389)): T=mix(T,((y>=a)&(y<b)).astype('f4'),lin('#a8332f'))
    hk=.5+.5*np.sin(x*math.pi/2)*np.sin(y*math.pi/2); T*=(.93+.07*hk)[...,None]; fr=(y>478); T=np.where(fr[...,None],T*(.45+.55*((x%5)>1.3))[...,None],T); col[:,512:768]=T[:,512:768]
    K=np.ones((H,W,3),'f4')*lin('#e4dcc8')
    for p_,w_,h in((0,3,'#3d4a66'),(6,1.4,'#3d4a66'),(10,1.4,'#3d4a66')): K=mix(K,(((x-768)%21>=p_)&((x-768)%21<p_+w_)).astype('f4'),lin(h))
    col[:256,768:]=K[:256,768:]; B=np.ones((H,W,3),'f4')*lin('#77756c'); B*=(1+.10*noise(H,60,8,m=H)[:, :1].repeat(W,1)*0+cv2.GaussianBlur(g.normal(0,1,(H,W)).astype('f4'),(3,3),0)*.16+cv2.GaussianBlur(g.normal(0,1,(H,W)).astype('f4'),(0,0),9)*.5)[...,None]
    for a,b in((470,482),(488,494)): B=mix(B,((y>=a)&(y<b)).astype('f4'),lin('#2e3a55'))
    col[256:,768:]=B[256:,768:]; col*=(1+fl+.05*(th-.5))[...,None]; save('fs_small.jpg',col,93)

# ================ floors: plain red-brown linoleum, 6 ft by 6 ft with the seam of the sheet along one side; small white tile with black corners for the lavatories, 4 ft
if on('floor'):
    W=1024; g=np.random.default_rng(9); y,x=np.mgrid[:W,:W].astype('f4'); m=noise(W,5,41)*.045+noise(W,26,42)*.040+noise(W,190,43,width=.5)*.050; wear=noise(W,3,44)*.05; c=lin('#7d402c')*(1+m+wear)[...,None]; fl=np.clip(cv2.GaussianBlur((g.random((W,W))>.994).astype('f4'),(0,0),.7)*3,0,1); c=mix(c,fl*.28,lin('#b5795a')); fd=np.clip(cv2.GaussianBlur((g.random((W,W))>.994).astype('f4'),(0,0),.7)*3,0,1); c=mix(c,fd*.35,lin('#4a2015'))
    d=np.minimum(x,W-x); c*=(1-.62*np.exp(-(d/1.3)**2)-.10*np.exp(-(d/9)**2))[...,None]; save('fs_lino.jpg',c,90)
    n=12; S=2; N=W*S; y,x=np.mgrid[:N,:N].astype('f4'); u=x/N*n; v=y/N*n; i,j=np.floor(u),np.floor(v); a,b=np.abs(u-i-.5),np.abs(v-j-.5); cut=.30; oct_=np.minimum(np.minimum(.5-a,.5-b),(1-cut/1.0-(a+b))/1.414); ii,jj=np.round(u),np.round(v); dot=(cut/1.0-(np.abs(u-ii)+np.abs(v-jj)))/1.414; gr=.018; O=np.clip((oct_-gr)/.008+.5,0,1); K=np.clip((dot-gr)/.008+.5,0,1); tn=g.normal(0,.030,(n,n)).astype('f4')[j.astype(int)%n,i.astype(int)%n]
    c=np.ones((N,N,3),'f4')*lin('#a29d90'); c=mix(c,O,lin('#e6e2d6')); c*=(1+tn*O)[...,None]; c=mix(c,K,lin('#2b2a2a')); c=cv2.resize(c,(W,W),interpolation=cv2.INTER_AREA); c*=(1+noise(W,6,45)*.012+noise(W,150,46)*.012)[...,None]; save('fs_lavtile.jpg',c,91)
    sheet(['fs_mahog.jpg','fs_small.jpg','fs_lino.jpg','fs_lavtile.jpg'],'out/fs_tex_rest.jpg',760,2)
