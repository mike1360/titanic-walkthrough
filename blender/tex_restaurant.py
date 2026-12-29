"""Textures for the restaurant on B Deck. ra_* names. Drawn here with cv2 and numpy, from the photographs of Olympic's room (Robert Welch, 1911 and 1912/13, National Museums NI, H1575 and H1840).
ra_trace_carpet.png and ra_trace_tapestry.png are tracings, not drawings: the floor and a chair back of H1840 were flattened with the camera worked out from the columns, the seams and the beams;
all the pieces of one repeat that can be seen were laid over each other (carpet 2.73 x 2.25 ft, chair cloth .564 x .597 ft). The photographs have no colours: those follow The Shipbuilder (1911) and the company's colour picture.
run from blender/: python tex_restaurant.py [carp tap wood chev orn beam plas silk marb shade plate cafe gal]"""
import math,sys,os,numpy as np,cv2
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')].replace('from PIL import Image,ImageDraw,ImageFont',''))
pi=math.pi; ONLY=sys.argv[1:]; want=lambda n:not ONLY or n in ONLY; S=lambda *c:np.array([(v/255.)**2.2 for v in c],'f4'); g_=lambda a,s,sy=None:cv2.GaussianBlur(a.astype('f4'),(0,0),s,sigmaY=s if sy is None else sy)
hx=lambda h:S(*(int(h[i:i+2],16) for i in(1,3,5))); mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]; sm=lambda e0,e1,x:(lambda t:t*t*(3-2*t))(np.clip((x-e0)/(e1-e0),0,1))
def wrapblur(a,s): p=int(4*s)+2; q=np.pad(a.astype('f4'),p,mode='wrap'); return cv2.GaussianBlur(q,(0,0),s)[p:-p,p:-p]
def ramp(t,*st):   # st: (place, colour)
    o=np.zeros(t.shape+(3,),'f4')
    for k in range(3): o[...,k]=np.interp(t,[a for a,_ in st],[c[k] for _,c in st])
    return o
def leafp(x,y,a,L,w,n=9): t=np.linspace(0,1,n); f=w*np.sin(pi*t**.8)**.9; c,s=math.cos(a),math.sin(a); P=np.r_[np.c_[t*L,f],np.c_[t*L,-f][::-1]]; return np.c_[x+P[:,0]*c-P[:,1]*s,y+P[:,0]*s+P[:,1]*c]
def rosep(im,x,y,r,z=1.,a=0.):   # an open rose in low relief, petals over each other
    for k,(q,n) in enumerate(((1.,6),(.74,5),(.48,4),(.25,3))):
        for i in range(n): t=a+k*.5+i*2*pi/n; cv2.circle(im,(int((x+math.cos(t)*r*q*.55)*8),int((y+math.sin(t)*r*q*.55)*8)),int(r*q*.52*8),z*(.45+.14*k+.05*(i%2)),-1,cv2.LINE_AA,3)
    cv2.circle(im,(int(x*8),int(y*8)),int(r*.13*8),z*1.05,-1,cv2.LINE_AA,3)
def crom_(P,k=8):
    p=np.asarray(P,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; return np.array([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(q,q[1:],q[2:],q[3:]) for t in np.arange(k)/k]+[p[-1]])
def leaf3(im,x,y,a,L,w,z,vein=.10):   # a leaf with a rounded back and a rib
    for k,(q,dz) in enumerate(((1.,0),(.72,.07),(.42,.12),(.10,.12+vein))): cv2.fillPoly(im,[np.int32(leafp(x+math.cos(a)*L*.03*k,y+math.sin(a)*L*.03*k,a,L*(1-.05*k),w*q)*8)],z+dz,cv2.LINE_AA,3)
def cord(im,P,w,z):   # a round band along a path
    for q,dz in((1.,0),(.66,.09),(.30,.13)): cv2.polylines(im,[np.int32(np.asarray(P,float)*8)],False,z+dz,max(1,int(w*q)),cv2.LINE_AA,3)
def ballp(im,x,y,r,z): [cv2.circle(im,(int(x*8),int(y*8)),int(r*q*8),z+dz,-1,cv2.LINE_AA,3) for q,dz in((1.,0),(.72,.12),(.40,.2))]
if want('carp'):   # Axminster, 27 in wide strips: 192 tufts across, 256 to the repeat. four shades of one rose
    t=cv2.imread('tex/ra_trace_carpet.png',0).astype('f4'); t=cv2.resize(t,(256,192),interpolation=cv2.INTER_AREA); t=t+.8*(t-wrapblur(t,1.3)); lo=wrapblur(t,9); t=t-.8*(lo-lo.mean()); q=np.random.default_rng(27); rm=t.mean(1,keepdims=True); rm=wrapblur(np.repeat(rm,256,1),8); t=t-.85*(rm-rm.mean()); a,b,c=np.percentile(t,(37,60,87)); m=np.digitize(t,(a,b,c)); m=cv2.medianBlur(np.pad(m.astype('u1'),4,mode='wrap'),3)[4:-4,4:-4]
    # paler and cooler than rose du Barri itself (#C4777C): under the yellow light of the lamps the page shows it as that
    Y=np.stack([hx('#D3919D'),hx('#DBA1AC'),hx('#E5B3BC'),hx('#ECC4C6')]); C=Y[m]*(1+q.normal(0,.045,(192,256,1))+.06*(fbm(192,256,3,4,3,3)-.5)[...,None]).astype('f4'); k=4; C=np.repeat(np.repeat(C,k,0),k,1); h,w=192*k,256*k
    y,x=np.mgrid[0:h,0:w]; u=(x+.5)/k%1-.5; v=(y+.5)/k%1-.5; d=np.clip(1-(u*u+v*v)*2.2,0,1); H=d*(1+np.repeat(np.repeat(q.normal(0,.2,(192,256)),k,0),k,1))+.10*np.repeat(np.repeat(m,k,0),k,1); C*=(.80+.28*d)[...,None]; e=np.minimum(np.arange(h),h-1-np.arange(h))[:,None]; se=np.exp(-(e/2.2)**2); C*=(1-.24*se)[...,None]; H=H*(1-.8*se); save('ra_carp.jpg',C.astype('f4')); nrm('ra_carp_n.png',g_(H,.7),.8); print('carpet mean',(C.mean((0,1))**(1/2.2)*255).round())
if want('tap'):   # chair cloth: rose sprays on straw green, woven with fine upright ribs
    t=(cv2.imread('tex/ra_trace_tapestry.png',0).astype('f4')-128)/1.9; h0,w0=t.shape; W,Hh=133.,141.; t=cv2.resize(np.tile(t,(1,1)),(640,680),interpolation=cv2.INTER_CUBIC); h,w=t.shape; y,x=np.mgrid[0:h,0:w]; x=(x+.5)/w*W; y=(y+.5)/h*Hh; dk=np.clip((-t-1.2)/21,0,1)**.62; lt=np.clip((t-1.)/7,0,1)
    P=np.zeros((h,w),'f4'); R=P.copy()   # P: petals, R: how much of the dark is rose rather than leaf
    for ox,oy in((0,0),(W/2,Hh/2)):
        dx=(x-ox+W/2+20)%W-W/2-20; dy=(y-oy+Hh/2-12)%Hh-Hh/2+12; E=lambda cx,cy,rx,ry,s=.22:1-sm(1-s,1+s,np.sqrt(((dx-cx)/rx)**2+((dy-cy)/ry)**2))
        big=E(-3,1.5,14.5,13.5); leafc=E(12.5,-7,11,11.5,.15); low=E(-15,28,11,9.5); P=np.maximum(P,np.maximum(big*(1-leafc),low)*.95); R=np.maximum(R,np.maximum(big*(1-leafc),low))
        for cx,cy,rx,ry in((-15.5,48,7,6),(43,47,8,4),(-26,-24,11,4.5),(45,-24,6,5),(-47,9,6,5),(-36,13,5,4),(-52,18,5,4)): e=E(cx,cy,rx,ry,.3); R=np.maximum(R,e); P=np.maximum(P,.25*e*(dk>.10))
    G=hx('#D6CDA9'); C=mix(np.broadcast_to(G,(h,w,3)),hx('#E9CDBF'),np.clip(P*(.55+.6*lt),0,1)); rose=ramp(dk,(0,G),(.18,hx('#D9A79C')),(.45,hx('#BE6C74')),(.75,hx('#9C4452')),(1,hx('#7A2C3B'))); leaf=ramp(dk,(0,G),(.18,hx('#B9B78B')),(.42,hx('#8A9868')),(.75,hx('#647648')),(1,hx('#48592F'))); D=mix(leaf,rose,R); a=sm(.03,.22,dk)*.76; C=mix(C,D,a)   # quiet tones, says The Shipbuilder
    n=48; rb=.5+.5*np.cos((np.arange(w)[None,:]+.5)/w*n*2*pi); wf=.5+.5*np.cos((np.arange(h)[:,None]+.5)/h*170*2*pi); C=C*(.90+.12*rb+.03*wf*rb+.05*(fbm(h,w,60,5,3,8)-.5))[...,None]; save('ra_tap.jpg',C); nrm('ra_tap_n.png',(np.sqrt(np.clip(rb,0,1))*(.85+.15*wf)).astype('f4')*np.ones((h,w),'f4'),1.1); print('cloth mean',(C.mean((0,1))**(1/2.2)*255).round())
def walnut(h,w,seed,fy=78.,cur=1.):   # grain along x: light French walnut, cloudy, with fine lines that come and go, broad soft streaks and a wavy figure across them
    b=fbm(h,w,5,1.1,4,seed); wv=np.arange(h)[:,None]/h*fy+10*b+2.2*fbm(h,w,5,3,3,seed+1); env=sm(.38,.72,fbm(h,w,7,1.6,3,seed+6)); r_=.5+.5*np.sin(wv*2*pi); r2=.5+.5*np.sin(wv*.115*2*pi+1.); r3=.5+.5*np.sin(wv*.30*2*pi+.4); fine=fbm(h,w,260,5,3,seed+2); cloud=fbm(h,w,3,2.0,4,seed+3); fl=fbm(h,w,5,30,3,seed+4); pore=np.clip((fbm(h,w,420,16,2,seed+5)-.66)*4.5,0,1)
    c=S(197,169,132)*(1-.20*r_**2.*(.15+.95*env)-.30*r2**3*(.25+.9*b)-.13*r3**3*env)[...,None]*(.84+.20*fine+.34*(cloud-.5)+.17*cur*(fl-.5))[...,None]; c=c*(1-.26*pore[...,None])*np.array((1,.985,.96),'f4'); return c*np.array((1.,.975,.93),'f4')**(1.5*b[...,None]+1.2*r2[...,None]**3)
if want('wood'): c=walnut(1024,2048,101); save('ra_wal.jpg',c); print('walnut mean',(c.mean((0,1))**(1/2.2)*255).round())
if want('chev'):   # half of a large panel, 1.05 x 2.1 ft: veneers laid at 45 degrees, falling towards the middle joint at u=0
    h,w=1024,512; y,x=np.mgrid[0:h,0:w].astype('f4'); X=(x+.5)/w*1.05; Y=(h-.5-y)/h*2.1; q=((Y-X)/.42)%5; k=q.astype(int); f=q-k; o=np.zeros((h,w,3),'f4'); big=walnut(700,900,140,56.,1.5)
    for i in range(5): al=((X/1.05*560)+i*61).astype(int)%900; ac=(f*130+i*135+4).astype(int)%700; m=k==i; o[m]=big[ac[m],al[m]]*(1.10,.90,1.02,.84,.97)[i]*(.93+.14*(X[m]/1.05))[...,None]
    e=np.minimum(f,1-f); o*=(1-.27*np.exp(-(e/.010)**2)-.34*np.exp(-(x/1.6)**2))[...,None]; save('ra_chev.jpg',o)
ROW=dict(leaf=(0,192),bead=(192,64),rope=(256,64),scroll=(320,256),laur=(576,128),egg=(704,128),ribb=(832,96),chain=(928,96))
if want('orn'):   # carved strips, each joins end to end over 2048 px: frame of the large panels, pearls, rope, running scroll with roses, husks, egg and leaf, pleated ribbon, chain of the chair backs
    W=2048; H=np.zeros((1024,W),'f4'); x=np.arange(W)[None,:].astype('f4'); V=lambda n:(np.arange(ROW[n][1])[:,None].astype('f4')+.5)/ROW[n][1]; up=lambda e,k:np.clip(e*k,0,1)
    def put(n,z): a,h=ROW[n]; H[a:a+h]=np.broadcast_to(z,(h,W))
    fl=lambda v,c,w,k=3:up(1-np.abs(v-c)/w,k)
    v=V('leaf'); p=128.; s=((x/p)%1-.5)*2; t=np.clip((v-.17)/.50,0,1); wd=.90*np.sqrt(np.clip(1-((t-.44)/.62)**2,0,1)); e=np.abs(s)/(wd+1e-3); inn=((v>.17)&(v<.67)).astype('f4'); lf=np.clip(1-e**2.2,0,1)**.55*(1-.42*np.exp(-(s/.10)**2))*(1-.25*np.abs(np.sin((t*2.4+np.abs(s)*.9)*pi))); s2=((x/p+.5)%1-.5)*2; dt=np.clip(1-np.abs(s2)/(.20*t+.02),0,1)*.55; put('leaf',np.maximum(np.maximum(lf,dt)*inn,np.maximum.reduce([.95*fl(v,.075,.075),.55*fl(v,.72,.04),.90*fl(v,.86,.10)])*np.ones_like(x)))
    v=V('bead'); s=((x/64)%1-.5)*2; put('bead',np.maximum(np.clip(1-s**2-((v-.5)*2.05)**2,0,1)**.5,.25*np.clip(1-((v-.5)*2.4)**2,0,1)))
    v=V('rope'); r_=np.sqrt(np.clip(1-((v-.5)*2)**2,0,1)); put('rope',r_*(.45+.55*np.abs(np.sin(((x/64)+(v-.5)*.9)*pi))**.6))
    v=V('scroll'); p=409.6; o=np.zeros((256,W),'f4')   # two bands that cross and leave round eyes, each filled with a rose
    X=(x/p); A=.33; c1=.5+A*np.sin(X*2*pi); c2=.5-A*np.sin(X*2*pi); over=(np.floor(X*2)%2==0)
    for c,q in((c1,over),(c2,~over)):
        d=(v-c)/np.sqrt(1+(A*2*pi*np.cos(X*2*pi)*256/p)**2); b=np.clip(1-np.abs(d)/.085,0,1); z=np.minimum(b*3,1)*(.62+.30*np.abs(np.abs(d)/.085-.55)/.55)+.16*q*(b>0); o=np.maximum(o,z*(b>0))
    for k in(0,1):
        X2=((X*2+.5)%1-.5)*p/2/256; rr=np.sqrt(X2**2+(v-.5)**2); th=np.arctan2(v-.5,X2); ro=np.clip(1-(rr/(.205*(.84+.16*np.cos(6*th))))**2,0,1)**.5*(.55+.35*np.abs(np.cos(3*th))**.5)+.35*np.clip(1-(rr/.045)**2,0,1); o=np.maximum(o,ro)
    put('scroll',np.maximum(o,np.maximum(.85*fl(v,.025,.045),.85*fl(v,.975,.045))*np.ones_like(x)))
    a=np.zeros((128,W),'f4')   # laurel bound with a crossed ribbon: rail and uprights of the chairs
    for i in range(43):
        X=i*W/43
        for d in(-W,0,W): [leaf3(a,X+d,64+s_*5,s_*t,L,wd,z) for s_ in(1,-1) for t,L,wd,z in((.60,66,11,.34),(.24,74,10,.50))]; i%3==0 and [ballp(a,X+d+22,64+s_*20,6,.62) for s_ in(1,-1)]
    for X in(256,768,1280,1792): [cord(a,[(X-34*s_,12),(X+34*s_,116)],13,.74) for s_ in(1,-1)]
    a=np.maximum(a,.80*np.maximum(fl(v:=V('laur'),.03,.05),fl(v,.97,.05))*np.ones_like(x)); put('laur',a)
    v=V('egg'); p=128.; s=((x/p)%1-.5)*2; eg=np.clip(1-(s/.60)**2-((v-.46)/.42)**2,0,1)**.5; sh=np.clip(1-np.abs(np.sqrt((s/.80)**2+((v-.42)/.55)**2)-1)/.16,0,1)*(v<.9)*.7; dt=np.clip(1-np.abs(((x/p+.5)%1-.5)*2)/.10,0,1)*.6*(v>.15); put('egg',np.maximum(np.maximum(eg,sh),np.maximum(dt,.8*fl(v,.96,.05)*np.ones_like(x))))
    v=V('ribb'); q=np.random.default_rng(5); wd=q.uniform(20,64,60); wd=wd[:int(np.searchsorted(np.cumsum(wd),W))]; ed=np.r_[0,np.cumsum(wd)/wd.sum()*W]; am=q.uniform(.45,1.,len(wd)); X=(x+(v-.5)*34+3*np.sin(x/90.))%W; k=np.clip(np.searchsorted(ed,X,side='right')-1,0,len(wd)-1); s=(X-ed[k])/wd[k]*(wd.sum()/W); put('ribb',(.46+.36*am[k]*(1-np.abs(2*np.clip(s,0,1)-1)**5)*(.70+.30*np.clip(s,0,1)))*np.clip(np.minimum(v,1-v)*16+.25,0,1))   # a flat band in irregular pleats
    v=V('chain'); p=64.; X=x/p; o=np.zeros((96,W),'f4')
    for sg,ph in((1,0),(-1,.5)): c=.5+.27*np.sin(X*2*pi)*sg; b=np.clip(1-np.abs((v-c)/np.sqrt(1+(.27*2*pi*np.cos(X*2*pi)*96/p*.7)**2))/.12,0,1); o=np.maximum(o,np.minimum(b*2.5,1)*(.7+.25*((np.floor(X*2)%2==0)==(sg>0))))
    put('chain',np.maximum(o,.9*np.maximum(fl(v,.03,.06),fl(v,.97,.06))*np.ones_like(x)))
    H=g_(H,1.3); ao=np.clip(1-(g_(H,12)-H)*1.25,.30,1.08)*np.clip(1-(g_(H,4)-H)*1.4,.45,1.05); wear=fbm(1024,W,24,40,4,5)
    C=mix(np.broadcast_to(hx('#7A5626'),(1024,W,3)),hx('#CDA45C'),np.clip(ao*1.02-.10,0,1))*(.92+.14*wear)[...,None]; save('ra_orn.jpg',C); nrm('ra_orn_n.png',H,6.5)
    C=mix(np.broadcast_to(hx('#624C33'),(1024,W,3)),hx('#BEA27C'),np.clip(ao*1.02-.06,0,1))*(.88+.22*fbm(1024,W,90,6,4,6))[...,None]; save('ra_ornw.jpg',C)
if want('beam'):   # side of a beam, 1.48 ft of it: six walnut reeds, bound with crossed ribbons under a gilt rose. foot at the bottom
    w,h=2048,256; y,x=np.mgrid[0:h,0:w].astype('f4'); v=(y+.5)/h; r_=np.abs(np.sin(v*6*pi))**.6; H=r_*.55; X=x-w/2; cr=np.zeros((h,w),'f4')
    for s in(1,-1): cr=np.maximum(cr,np.clip(1-np.abs(X-s*(y-h/2)*1.35)/20,0,1)**.4)
    rr=np.hypot(X*.86,(y-h/2)); th=np.arctan2(y-h/2,X*.86); lob=np.clip(1-(rr/(96*(.84+.16*np.cos(8*th))))**2,0,1)**.5; ro=lob*(.7+.3*np.abs(np.cos(4*th))**.5)+.5*np.clip(1-(rr/28)**2,0,1); gm=np.clip(np.maximum(cr*3,(lob>.02)*1.),0,1); H=np.maximum(H,np.maximum(cr*.95,(ro+.35)*(lob>.02))); H=g_(H,1.4); ao=np.clip(1-(g_(H,9)-H)*1.3,.3,1.08)
    wd=walnut(h,w,160,14.)*.90; C=mix(wd*np.clip(ao,.3,1.05)[...,None],mix(np.broadcast_to(hx('#7A5626'),(h,w,3)),hx('#D0A860'),np.clip(ao*1.05-.1,0,1)),g_(gm,.8)); save('ra_beam.jpg',C); nrm('ra_beam_n.png',H,6.)
if want('plas'):   # raised plaster, 1024 px to the foot. top 320 rows: a garland of laurel; next 448: roses and leaves of the wreath round a lamp; last 256: two sprigs of 1 ft. The upper edge is the side of the lamp
    W=2048; o=np.zeros((1024,W),'f4'); q=np.random.default_rng(6); lf=lambda x,y,a,L,w,z:[leaf3(o,x+d,y,a,L,w,z,.12) for d in(-W,0,W)]; ro=lambda x,y,r,z,a:[rosep(o,x+d,y,r,z,a) for d in(-W,0,W)]
    for i in range(36):
        X=i*W/36
        for s in(1,-1): lf(X+q.uniform(-4,4)+(24 if s>0 else 0),160+s*6,s*(.74+q.uniform(-.06,.06)),118,19,.36); lf(X+q.uniform(-4,4)+(24 if s>0 else 0),160+s*4,s*(.28+q.uniform(-.05,.05)),124,17,.56)
        if i%3==0: [ballp(o,X+30+d+13*math.cos(t),160+13*math.sin(t),11,.74) for d in(-W,0,W) for t in(0,2.1,4.2)]
    for i in range(44): X=i*W/44; s=1 if i%2 else -1; [lf(X+q.uniform(-14,14),544+s*q.uniform(8,40),s*q.uniform(.35,1.35)+(pi if q.random()<.35 else 0),q.uniform(112,168),q.uniform(24,34),q.uniform(.24,.42)) for s in(1,-1)]
    for i in range(16): X=64+i*128; r=(78,50,66,46)[i%4]; y=544+(-22,40,16,-46)[i%4]; ro(X,y,r,.86,i*.7); ro(X+64,1088-y+(0 if i%2 else 10),30,.74,i); lf(X+30,1088-y,q.uniform(0,6.3),92,24,.44)
    for h in(0,1):
        x0=h*1024
        for i in range(11): x=x0+90+i*78; L=118-7.0*i; [leaf3(o,x,896+s*5,s*(.62-.02*i),L,19-1.0*i,.36+.03*(i%2),.12) for s in(1,-1)]
        leaf3(o,x0+930,896,0,84,13,.5,.12); [rosep(o,x0+x,y,r,.85,x) for x,y,r in((78,896,56),(196,868,34),(214,928,30),(330,900,24))]
    al=(o>.03).astype('u1'); H=g_(o,1.5); gy=np.gradient(g_(o,2.4),axis=0); sh=np.clip(1+gy*11.,.30,1.22)*np.clip(1-(g_(H,13)-H)*1.35,.36,1.08)*np.clip(1-(g_(H,3)-H)*1.5,.5,1.05)
    sk=np.zeros_like(al); [np.maximum(sk,np.roll(al,d,0),out=sk) for d in(3,6,8)]; sk=np.maximum(sk,cv2.dilate(al,np.ones((5,5),'u1'))); C=hx('#ECE8DA')*np.where(al>0,np.clip(sh,.30,1.10),.62)[...,None]**np.array((1,1.03,1.08),'f4'); A=np.clip(g_(sk,1.)*1.7-.35,0,1)
    cv2.imwrite('tex/ra_plas.png',np.dstack([(np.clip(C,0,1)**(1/2.2)*255)[:,:,::-1],A*255]).astype('u1')); nrm('ra_plas_n.png',H,7.)
def flower(C,H,x,y,r,cols,a=0.):   # an embroidered rose: rounds of satin stitch from dark to light
    for k,(q,n) in enumerate(((1.,7),(.72,6),(.46,4),(.24,3))):
        for i in range(n): t=a+k*.6+i*2*pi/n; p=(int((x+math.cos(t)*r*q*.52)*8),int((y+math.sin(t)*r*q*.52)*8)); cv2.circle(C,p,int(r*q*.52*8),tuple(float(v) for v in cols[(k+i%2)%len(cols)]),-1,cv2.LINE_AA,3); cv2.circle(H,p,int(r*q*.50*8),.5+.12*k,-1,cv2.LINE_AA,3)
def sprayl(C,H,x,y,a,L,w,col,z=.4): P=[np.int32(leafp(x,y,a,L,w)*8)]; cv2.fillPoly(C,P,tuple(float(v) for v in col),cv2.LINE_AA,3); cv2.fillPoly(H,P,z,cv2.LINE_AA,3)
RO=[hx('#A9606A'),hx('#C98489'),hx('#D9A4A0'),hx('#B9767A')]; GR=[hx('#7C8A5E'),hx('#96A074'),hx('#616E46')]
if want('silk'):   # left half: curtain, 2 x 2 ft, plain fawn silk with a flowered border along u=0. right half: pelmet, 2 x 1 ft, twice above each other
    N=1024; C=np.zeros((N,2*N,3),'f4'); C[:]=hx('#CDB993'); H=np.zeros((N,2*N),'f4'); q=np.random.default_rng(9); k=N/2.
    C[:]*=(.93+.10*fbm(N,2*N,5,190,3,4)+.05*fbm(N,2*N,300,8,3,5))[...,None]; A=np.ascontiguousarray(C[:,:N]); h=np.zeros((N,N),'f4')
    c0=.30*k; A[:,int(.055*k):int(.545*k)]*=np.array((1.05,1.06,1.10),'f4')
    for a,b,c in((.045,.060,GR[0]),(.075,.082,RO[0]),(.518,.525,RO[0]),(.540,.555,GR[0])): A[:,int(a*k):int(b*k)]=c; h[:,int(a*k):int(b*k)]=.35
    st=lambda y:c0+.085*k*math.sin(y/N*2*pi*2); [cv2.line(A,(int(st(y)),y),(int(st(y+4)),y+4),tuple(float(v) for v in GR[2]),4,cv2.LINE_AA) for y in range(-4,N+4,4)]
    for i in range(24):
        y=i*N/24; s=1 if i%2 else -1
        for d in(-N,0,N): sprayl(A,h,st(y),y+d,(.15 if s>0 else pi-.15)+q.uniform(-.5,.5),q.uniform(44,64),q.uniform(8,11),GR[i%3])
    for i in range(8):
        y=(i+.5)*N/8; r=(40,25)[i%2]
        for d in(-N,0,N): flower(A,h,st(y),y+d,r,RO,i); flower(A,h,st(y)-(46 if i%4<2 else -46),y+d+34,14,RO[1:],i)
    C[:,:N]=A; H[:,:N]=h
    B=np.ascontiguousarray(C[:N//2,N:]); h=np.zeros((N//2,N),'f4'); M=N//2   # pelmet: bows, swags of roses and hanging sprigs, a cord line along the top and foot
    for a,b,c in((8,16,RO[0]),(22,27,GR[0]),(M-60,M-55,GR[0]),(M-48,M-40,RO[0])): B[a:b]=c; h[a:b]=.4
    for j in(0,1,2):
        X=j*N/2.; Y=95
        for s in(-1,1):
            P=crom_=np.array([(X+s*(8+34*math.sin(t)*(1.2-.2*t)),Y-20*math.sin(2*t)) for t in np.linspace(0,pi,14)]); cv2.polylines(B,[np.int32(P*8)],False,tuple(float(v) for v in RO[0]),9,cv2.LINE_AA,3); cv2.polylines(h,[np.int32(P*8)],False,.6,9,cv2.LINE_AA,3)
            T=np.linspace(0,1,22); Q=np.c_[X+s*T*N/4,Y+10+150*(1-(1-T)**2)]
            for i,(x_,y_) in enumerate(Q): sprayl(B,h,x_,y_,q.uniform(0,2*pi),q.uniform(26,42),q.uniform(6,9),GR[i%3]); i%3==1 and flower(B,h,x_,y_,(24,17,20)[i%3 if 0 else (i//3)%3],RO,i)
        for i in range(9): y_=Y+30+i*22; [sprayl(B,h,X,y_,pi/2+s*.75,34-2*i,7,GR[(i+(s>0))%3]) for s in(-1,1)]; i%3==0 and flower(B,h,X,y_,16-i,RO[1:],i)
    C[:M,N:]=B; C[M:,N:]=B; H[:M,N:]=h; H[M:,N:]=h; stitch=.5+.5*np.sin((np.arange(2*N)[None,:]*.55+np.arange(N)[:,None])*2*pi/5.); C*=(1-.16*(H>.02)*stitch)[...,None]; sha=np.clip(1-(g_(H,5)-H*.4)*.55,.55,1.02); C*=sha[...,None]; save('ra_silk.jpg',C); nrm('ra_silk_n.png',g_(H,.9)+.10*fbm(N,2*N,4,220,2,6)+.06*stitch*(H>.02),2.2)
if want('marb'):   # fleur de peche: pale grey rose, clouded, with torn violet brown veins
    N=1024; w1,w2=fbm(N,N,3,3,5,51),fbm(N,N,3,3,5,52); y,x=np.mgrid[0:N,0:N].astype('f4'); mp=lambda im,k:cv2.remap(im.astype('f4'),((x+(w1-.5)*k)%N).astype('f4'),((y+(w2-.5)*k)%N).astype('f4'),cv2.INTER_LINEAR); n1=mp(fbm(N,N,4,4,5,53),380); n2=mp(fbm(N,N,8,8,5,54),260); n3=fbm(N,N,3,3,4,55); v1=np.clip(1-np.abs(n1-.5)/.050,0,1)**1.4; v2=np.clip(1-np.abs(n2-.5)/.022,0,1)**1.3; pt=sm(.56,.74,n3)
    C=ramp(n1,(.2,hx('#D9CBC5')),(.45,hx('#C6B2AC')),(.62,hx('#B79F9C')),(.85,hx('#CDBBB3'))); C=mix(C,hx('#8E6D72'),.62*pt*sm(.3,.7,n2)); C=mix(C,hx('#6E4F56'),.80*v1*(.35+.65*sm(.35,.6,n3))); C=mix(C,hx('#7F6167'),.60*v2); C=mix(C,hx('#EDE4DD'),.55*np.clip(1-np.abs(n2-.62)/.012,0,1)); save('ra_marb.jpg',C)
if want('shade'):   # pleated rose silk, lit from inside. foot at the bottom
    w,h=1024,256; u=np.arange(w)[None,:]/w*64; pl=u%1; v=1-(np.arange(h)[:,None]+.5)/h; L_=.60+.55*np.sin(pi*np.clip(v*.9+.08,0,1))**1.2; C=ramp(np.broadcast_to(np.clip(.25+.6*pl+.12*fbm(h,w,3,60,3,3),0,1),(h,w)).copy(),(0,hx('#B4545C')),(.45,hx('#DB7B79')),(1,hx('#F1A698')))*L_[...,None]; C[-9:]*=np.array((.80,.62,.60),'f4'); C[:7]*=np.array((.80,.62,.60),'f4'); save('ra_shade.jpg',C)
if want('plate'):   # the restaurant's own service, Royal Crown Derby no. 575573 of 1910: gold line, gold band, fourteen open chaplets of laurel hung with festoons and pale ribbons, the letters of the Oceanic Steam Navigation Company in the middle
    N=2048; Z=N/2; R_=Z*.995; y,x=np.mgrid[0:N,0:N].astype('f4'); r=np.hypot(x-Z+.5,y-Z+.5)/R_; t=np.arctan2(y-Z,x-Z); C=np.zeros((N,N,3),'f4'); C[:]=hx('#F5F2EA'); C*=(1-.07*np.exp(-((r-.665)/.012)**2)+.03*np.exp(-((r-.69)/.012)**2))[...,None]; gd=hx('#C2933F'); ky=.5+.5*np.sign(np.sin(t*112))*np.sign(np.sin((r-.895)/.060*4*pi)); tx=(.86+.20*ky)[...,None]
    for a,b,q in((.988,1.004,1.),(.896,.954,tx)): m=sm(a-.0015,a+.0015,r)*(1-sm(b-.0015,b+.0015,r)); C=mix(C,np.broadcast_to(gd*q,(N,N,3)),m)
    LF,LD,RB,RO_=[tuple(float(v) for v in hx(h)) for h in('#4B8650','#2E5F37','#BCC77E','#77753A')]; at=lambda q,a:(Z+q*R_*math.sin(a),Z-q*R_*math.cos(a))
    def lv(px,py,a,L,w):
        for k,c in((1.,LD),(.72,LF)): cv2.fillPoly(C,[np.int32(leafp(px+math.cos(a)*L*(1-k)*.4,py+math.sin(a)*L*(1-k)*.4,a,L*(.6+.4*k),w*k)*8)],c,cv2.LINE_AA,3)
    def spray(P,L,w,sp):   # pairs of leaves along a path, pointing back towards its start
        P=np.asarray(P,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.arange(sp*.5,l[-1],sp)
        for d in q: X=np.interp(d,l,P[:,0]); Y=np.interp(d,l,P[:,1]); X2=np.interp(d+2,l,P[:,0]); Y2=np.interp(d+2,l,P[:,1]); a=math.atan2(Y2-Y,X2-X) if d+2<l[-1] else a; [lv(X,Y,a+s*.66,L,w) for s in(1,-1)]
    def band(P,w): P=[np.int32(crom_(P,8)*8)]; cv2.polylines(C,P,False,RO_,int(w+5),cv2.LINE_AA,3); cv2.polylines(C,P,False,RB,int(w),cv2.LINE_AA,3)
    st=2*pi/14
    for i in range(14):
        a=i*st; T=np.linspace(0,1,40); spray([at(.868-.128*math.sin(pi*q)**.70,a+st*(.045+.91*q)) for q in T[:21]],30,7.0,25); spray([at(.868-.128*math.sin(pi*q)**.70,a+st*(.045+.91*q)) for q in T[:19:-1]],30,7.0,25)
    for i in range(14):
        a=i*st
        for s in(1,-1): spray([at(.800+.068*math.cos(q),a+s*.050*math.sin(q)) for q in np.linspace(.12,2.72,30)],27,7.0,23); band([at(.866,a+s*.012),at(.880,a+s*.036),at(.868,a+s*.060),at(.874,a+s*.082),at(.858,a+s*.104),at(.866,a+s*.128)],8); band([at(.868,a),at(.842,a+s*.026),at(.834,a+s*.010),at(.862,a)],6)
        cv2.circle(C,tuple(int(v*8) for v in at(.868,a)),60,RO_,-1,cv2.LINE_AA,3); cv2.circle(C,tuple(int(v*8) for v in at(.868,a)),40,RB,-1,cv2.LINE_AA,3)
    k=R_*.105
    for s in(1,-1): spray([(Z+s*k*1.05*math.sin(q),Z-k*.98*math.cos(q)) for q in np.linspace(.02,2.70,32)],27,7.5,20); band([(Z+s*4,Z-k*1.0),(Z+s*k*.34,Z-k*1.12),(Z+s*k*.62,Z-k*1.02),(Z+s*k*.92,Z-k*1.12)],7); band([(Z,Z-k*1.),(Z+s*k*.10,Z-k*1.20),(Z+s*k*.22,Z-k*1.12),(Z,Z-k*1.)],6)
    # the letters: each has its own dark line round it, so that they read as woven through one another
    X=lambda a,b:(Z+a*k,Z+.04*k+b*k); PL=tuple(float(v) for v in hx('#F5F2EA'))
    def let(P,w,n=8): P=[np.int32(np.asarray(crom_([X(*p) for p in P],n) if len(P)>2 else [X(*p) for p in P])*8)]; cv2.polylines(C,P,False,RO_,int(w+6),cv2.LINE_AA,3); cv2.polylines(C,P,False,RB,int(w),cv2.LINE_AA,3)
    for a,b,c in((.82,.60,RO_),(.79,.57,RB),(.56,.50,RO_),(.53,.47,PL)): cv2.ellipse(C,tuple(int(v*8) for v in X(0,0)),(int(a*k*8),int(b*k*8)),0,0,360,c,-1,cv2.LINE_AA,3)
    nl=lambda s: (let([(s*.25,-.72),(s*.25,.72)],9),[let([(s*.25-.09,q),(s*.25+.09,q)],5) for q in(-.73,.73)])
    nl(-1); nl(1); let([(.42,-.20),(.26,-.36),(-.06,-.38),(-.35,-.22),(-.18,-.05),(.14,.05),(.37,.21),(.16,.38),(-.18,.40),(-.46,.31),(-.62,.45)],9); let([(-.25,-.62),(.25,.62)],9); let([(-.25,.20),(-.25,.60)],9); let([(.25,-.60),(.25,-.18)],9)
    save('ra_plate.jpg',cv2.resize(C,(1024,1024),interpolation=cv2.INTER_AREA))
if want('cafe'):   # what one sees through the inner windows: our own Cafe Parisien (out/cafe_win.jpg), a little soft, as through a net
    a=cv2.imread('out/cafe_win.jpg').astype('f4')/255; h,w=a.shape[:2]; a=a[int(.10*h):int(.90*h),int(.10*w):int(.95*w)]; a=cv2.resize(cv2.GaussianBlur(a,(0,0),1.1),(1024,600)); a=np.clip(a**.95,0,1)*.88+.02
    # the ivory net of the cafe's photograph hangs right behind the glass, lit from the cafe: painted over the view, for on the page a net can not be both clear and bright
    n=cv2.imread('tex/cp_net.png',-1).astype('f4')/255; n=np.tile(cv2.resize(n,(342,600),interpolation=cv2.INTER_AREA),(1,3,1))[:,:1024]; lu=n[...,:3].mean(-1); g0=float(np.median(lu)); sp=np.clip((lu-g0-.05)/(float(np.percentile(lu,99.7))-g0-.05),0,1)*n[...,3]; on=np.clip(cv2.GaussianBlur(n[...,3],(0,0),1.2),0,1)
    fo=.80+.20*np.sin(np.arange(1024)/1024*2*pi*13+1.2*np.sin(np.arange(1024)/1024*2*pi*3))[None,:]; iv=np.array((.70,.765,.79),'f4'); q=(.33*on*fo)[...,None]; a=a*(1-q)+iv*q; q=(.72*sp)[...,None]; a=a*(1-q)+iv*1.16*q; cv2.imwrite('tex/ra_cafe.jpg',(np.clip(a,0,1)*255).astype('u1'),[1,90])
if want('gal'):   # pierced gilt gallery round the marble tops: .60 ft long, .15 high
    w,h=512,128; y,x=np.mgrid[0:h,0:w].astype('f4'); s=((x/64)%1-.5)*64; hol=np.clip((1-np.sqrt((s/19)**2+(np.clip(np.abs(y-64)-17,0,99)/19)**2))*8,0,1); A=1-hol; H=g_(A,2.)*.8+.3*(np.abs(y-8)<6)+.3*(np.abs(y-120)<6); C=mix(np.broadcast_to(hx('#8A6530'),(h,w,3)),hx('#D6B06A'),np.clip(1-(g_(H,7)-H)*1.4,0,1)); cv2.imwrite('tex/ra_gal.png',np.dstack([(np.clip(C,0,1)**(1/2.2)*255)[:,:,::-1],A*255]).astype('u1')); nrm('ra_gal_n.png',H,3.)
if want('app'):   # carved and gilded ornaments that lie on the walnut: crest of the large panels, drop of husks, bow and pendant of the ovals, wreath, rose, ribbon bow
    o=np.zeros((1024,1024),'f4'); q=np.random.default_rng(11)
    cx,cy=320,168   # crest: a shell between two sprays that arch down to the sides
    for s in(1,-1):
        T=np.linspace(0,1,15); Q=np.c_[cx+s*(58+T*238),cy-66*np.sin(T*2.3+.42)+44+T*T*20]
        cord(o,Q,9,.25)
        for i,(x,y) in enumerate(Q[:-1]): t=math.atan2(Q[i+1][1]-y,Q[i+1][0]-x); [leaf3(o,x,y,t+k*.62*s,(66-2.2*i),13,.30+.04*(i%3)) for k in(1,-1)]
        for i in(1,4,7,10): x,y=Q[i]; rosep(o,x,y-4,25-i,.92,i)
        x,y=Q[-1]; leaf3(o,x,y,(0 if s>0 else pi)+s*.35,46,14,.42); cord(o,[(cx+s*(34+20*math.cos(t)*(1-t/9)),cy+16+20*math.sin(t)*(1-t/9)) for t in np.linspace(-1.2,5.2,26)],11,.55)
    [leaf3(o,cx,cy+30,-pi/2+a,150-46*abs(a)**1.4,19,.58+.03*(i%2)) for i,a in enumerate(np.linspace(-1.25,1.25,9))]; ballp(o,cx,cy+28,20,.75)
    for i in range(8):   # drop of husks
        y=26+i*105; k=1-.055*i; [leaf3(o,700,y,pi/2+a,(98 if a==0 else 82)*k,(15 if a==0 else 12)*k,z) for a,z in((.34,.42),(-.34,.42),(0,.55))]; ballp(o,700,y,11*k,.6)
    ballp(o,700,862,8,.6)
    cx,cy=210,400   # ovals, above: a bow with a palmette
    for s in(1,-1): cord(o,[(cx+s*(8+74*math.sin(t)),cy-52*math.sin(2*t)*.8-6*t) for t in np.linspace(0,pi,24)],17,.45); cord(o,crom_([(cx+s*10,cy+8),(cx+s*70,cy+34),(cx+s*110,cy+16),(cx+s*160,cy+52),(cx+s*196,cy+96)]),13,.38); leaf3(o,cx+s*196,cy+92,pi/2,34,11,.4)
    [leaf3(o,cx,cy-20,-pi/2+a,132-34*abs(a)**1.3,17,.55+.03*(i%2)) for i,a in enumerate(np.linspace(-1.05,1.05,7))]; ballp(o,cx,cy,19,.75)
    cx,cy=210,580   # ovals, below: a pendant
    for s in(1,-1): cord(o,[(cx+s*(58+34*math.cos(t)*(1-t/10)),cy+20+34*math.sin(t)*(1-t/10)) for t in np.linspace(-2.6,4.2,28)],15,.42); cord(o,crom_([(cx+s*96,cy+2),(cx+s*150,cy-14),(cx+s*200,cy-30)]),12,.4); leaf3(o,cx+s*94,cy+30,.5 if s>0 else pi-.5,64,15,.4)
    [leaf3(o,cx,cy-4,pi/2+a,196-90*abs(a)**1.2,19,.55+.03*(i%2)) for i,a in enumerate(np.linspace(-.8,.8,5))]; ballp(o,cx,cy,20,.75); ballp(o,cx,790,11,.6)
    cx,cy=540,430   # wreath of laurel on a ribbon
    [cord(o,[(cx+s*4,238),(cx+s*30,300),(cx+s*46,352)],11,.36) for s in(1,-1)]
    for i in range(22): t=pi/2+(i/22)*2*pi; r=72; x,y=cx+r*math.cos(t),cy+r*1.06*math.sin(t); d=t+(pi/2 if i<11 else -pi/2)+pi; [leaf3(o,x,y,d+k*.55,46,10,.42+.05*(i%2)) for k in(1,-1)]
    [cord(o,crom_([(cx+s*4,cy+84),(cx+s*30,cy+112),(cx+s*18,cy+142),(cx+s*44,cy+172)]),13,.46) for s in(1,-1)]; [leaf3(o,cx,240,pi/2+a,58,13,.55) for a in(-.6,0,.6)]; rosep(o,cx,cy+80,22,1.)
    cx,cy=530,720; [leaf3(o,cx,cy,i*pi/4+pi/8,96,19,.30) for i in range(8)]; [leaf3(o,cx,cy,i*pi/4,90,24,.45) for i in range(8)]; ballp(o,cx,cy,26,.70)   # rose
    cx,cy=150,890   # bow of ribbon over the brackets
    for s in(1,-1): cord(o,[(cx+s*(8+104*math.sin(t)),cy-62*math.sin(2*t)*.8) for t in np.linspace(0,pi,28)],21,.45); cord(o,crom_([(cx+s*8,cy+6),(cx+s*44,cy+44),(cx+s*34,cy+80),(cx+s*78,cy+124)]),17,.38)
    ballp(o,cx,cy,22,.7)
    cx,cy=860,120; cv2.circle(o,(cx,cy),92,.16,-1,cv2.LINE_AA); T=np.linspace(0,1,90); [cv2.circle(o,(int((cx+(80*(1-t)**.85+9)*math.cos(t*2.35*2*pi-1.2))*8),int((cy+(80*(1-t)**.85+9)*math.sin(t*2.35*2*pi-1.2))*8)),int((9-3.5*t)*8),.55+.2*t,-1,cv2.LINE_AA,3) for t in T]; ballp(o,cx,cy,15,.7)   # scroll at the end of a chair's arm
    al=(o>.03).astype('f4'); H=g_(o,1.5); ao=np.clip(1-(g_(H,9)-H)*1.25,.28,1.08)*np.clip(1-(g_(H,3)-H)*1.5,.45,1.06); C=mix(np.broadcast_to(hx('#76521F'),(1024,1024,3)),hx('#D2AA62'),np.clip(ao*1.04-.12,0,1)); A=np.clip(g_(al,1.)*1.8-.4,0,1); cv2.imwrite('tex/ra_app.png',np.dstack([(np.clip(C,0,1)**(1/2.2)*255)[:,:,::-1],A*255]).astype('u1')); nrm('ra_app_n.png',H,6.)
if want('gimp'):   # braid that covers the tacks of the upholstery, .20 ft of it
    w,h=512,96; y,x=np.mgrid[0:h,0:w].astype('f4'); v=(y+.5)/h; t=np.abs(np.sin(x/w*pi*10))**.7*(np.abs(v-.5)<.40); H=np.maximum(t*.8,((np.abs(v-.08)<.07)|(np.abs(v-.92)<.07))*1.); H=g_(H,1.6); ao=np.clip(1-(g_(H,7)-H)*1.3,.4,1.05); save('ra_gimp.jpg',mix(np.broadcast_to(hx('#8C7B4E'),(h,w,3)),hx('#DCCFA2'),np.clip(ao*1.1-.15,0,1))); nrm('ra_gimp_n.png',H,4.)
if want('bloom'):   # flowers for the tables, seen from above: two roses, a daisy, rose leaves
    N=512; C=np.zeros((2*N,2*N,3),'f4'); A=np.zeros((2*N,2*N),'f4'); q=np.random.default_rng(3); mul=lambda c,k:tuple(float(min(1,v*k)) for v in c)
    def dot(x,y,r,c,a=True): cv2.circle(C,(int(x*8),int(y*8)),int(r*8),c,-1,cv2.LINE_AA,3); a and cv2.circle(A,(int(x*8),int(y*8)),int(r*8),1.,-1,cv2.LINE_AA,3)
    for ox,cs in((0,('#D98A96','#E3A0A6','#CF7583')),(N,('#C9707F','#D98A93','#B65B6C'))):
        cx=ox+N/2; cy=N/2; R_=N*.46
        for k,(r,n) in enumerate(((1.,6),(.82,5),(.64,5),(.47,4),(.31,3),(.17,3))):
            for i in range(n): t=k*.55+i*2*pi/n+q.uniform(-.12,.12); a=R_*r*.50; x,y=cx+math.cos(t)*R_*r*.50,cy+math.sin(t)*R_*r*.50; c=hx(cs[(i+k)%2]); f=.80+.07*k if k<4 else .92-.10*(k-3); dot(x,y,a,mul(c,.46*f)); dot(x+math.cos(t)*a*.02,y+math.sin(t)*a*.02,a*.93,mul(c,.86*f)); dot(x+math.cos(t)*a*.16,y+math.sin(t)*a*.16,a*.74,mul(c,1.04*f)); dot(x+math.cos(t)*a*.34,y+math.sin(t)*a*.34,a*.48,mul(c,1.18*f))
        dot(cx,cy,R_*.07,mul(hx(cs[2]),.45))
    cx,cy=N/2,N*1.5
    for w_,c in((1.12,(.42,.43,.40)),(1.,(.90,.89,.84))):
        for i in range(17): t=i*2*pi/17; P=np.int32(leafp(cx+18*math.cos(t),cy+18*math.sin(t),t,N*.44,25*w_)*8); cv2.fillPoly(C,[P],c,cv2.LINE_AA,3); cv2.fillPoly(A,[P],1.,cv2.LINE_AA,3)
    for i in range(17): t=i*2*pi/17; [cv2.line(C,(int(cx+60*math.cos(t+d)),int(cy+60*math.sin(t+d))),(int(cx+N*.38*math.cos(t+d*.7)),int(cy+N*.38*math.sin(t+d*.7))),(.70,.70,.66),2,cv2.LINE_AA) for d in(-.045,.045)]
    dot(cx,cy,54,(.50,.27,.03)); dot(cx-5,cy-5,44,(.80,.52,.07)); [dot(cx+q.uniform(-34,34),cy+q.uniform(-34,34),4,(.92,.68,.16)) for _ in range(60)]
    cx,cy=N*1.5,N*1.5
    for a,L in((.0,.47),(1.05,.45),(2.1,.46),(3.14,.47),(4.2,.45),(5.25,.46)):
        P=lambda k,w:np.int32(leafp(cx+12*math.cos(a),cy+12*math.sin(a),a,N*L*k,w)*8); [(cv2.fillPoly(C,[P(k,w)],c,cv2.LINE_AA,3),cv2.fillPoly(A,[P(k,w)],1.,cv2.LINE_AA,3)) for k,w,c in((1.,62,(.030,.060,.018)),(.96,56,(.070,.135,.040)),(.90,30,(.10,.18,.055)))]
        cv2.line(C,(int(cx),int(cy)),(int(cx+N*L*.92*math.cos(a)),int(cy+N*L*.92*math.sin(a))),(.17,.25,.09),4,cv2.LINE_AA); [cv2.line(C,(int(cx+N*L*j*math.cos(a)),int(cy+N*L*j*math.sin(a))),(int(cx+N*L*j*math.cos(a)+44*math.cos(a+e)),int(cy+N*L*j*math.sin(a)+44*math.sin(a+e))),(.13,.21,.07),2,cv2.LINE_AA) for j in(.25,.42,.60,.76) for e in(.75,-.75)]
    im=np.dstack([(np.clip(C/np.maximum(g_(A,.6),.35)[...,None]*np.clip(g_(A,.6),0,1)[...,None],0,1)**(1/2.2)*255)[:,:,::-1],A*255]); al=im[...,3:]/255; soft=cv2.GaussianBlur(im[...,:3]*al,(0,0),9)/np.maximum(cv2.GaussianBlur(al[...,0],(0,0),9),1e-3)[...,None]; im[...,:3]=im[...,:3]*al+soft*(1-al); cv2.imwrite('tex/ra_bloom.png',cv2.resize(np.clip(im,0,255),(N,N),interpolation=cv2.INTER_AREA).astype('u1'))
