"""Textures for the D Deck reception room and dining saloon. s_* names. The floor, beams, columns and tapestry are traced from 1911 photographs."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
rg=np.random.default_rng(5); AA=cv2.LINE_AA
def P8(p): return np.int32([[(x*16,y*16) for x,y in p]])
def line(m,p,w,v=255): cv2.polylines(m,P8(p),False,v,max(1,int(round(w))),AA,4)
def fill(m,p,v=255): cv2.fillPoly(m,P8(p),v,AA,4)
def rnd(m,r,p=2.):   # rounded relief from a mask
    d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5); t=np.clip(d/r,0,1); return cv2.GaussianBlur((1-(1-t)**p)**(1/p),(0,0),.9)
def spiral(cx,cy,r,a,s=1,turn=1.1,k=.8,n=36): return [(cx+r*(1-k*q)*math.cos(a+s*turn*6.283*q),cy+r*(1-k*q)*math.sin(a+s*turn*6.283*q)) for q in np.linspace(0,1,n)]
def crom2(p,n=8):
    p=[np.array(q,float) for q in p]; p=[p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        for t in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return o+[tuple(p[-2])]
def leaf(cx,cy,l,w,an): c,s=math.cos(an),math.sin(an); t=np.linspace(0,1,14); return [(cx+a*c-b*s,cy+a*s+b*c) for a,b in [(q*l,w*math.sin(math.pi*q**.75)) for q in t]+[(q*l,-w*math.sin(math.pi*q**.75)) for q in t[::-1]]]
def plaster(n,H,k,base=(.83,.81,.76),ao=.5):
    H=H.astype('f4'); nrm(n+'_n.png',H*k,1.); cav=np.clip((cv2.GaussianBlur(H,(0,0),7)-H)*1.6,0,1); c=np.array(base)*(1-ao*cav)[...,None]; save(n+'.jpg',c)
def strokes(im,sets,an,dj,seed=12):   # work a picture over in short strokes
    h,w=im.shape[:2]; src=cv2.GaussianBlur(im,(0,0),2.2); out=cv2.GaussianBlur(im,(0,0),9); rb=np.random.default_rng(seed)
    for n_,ln,wd_,jit in sets:
        xs=rb.integers(0,w,n_); ys=rb.integers(0,h,n_); da=rb.normal(0,dj,n_); cj=rb.normal(0,jit,(n_,3))*.22+rb.normal(0,jit,(n_,1)); ls=ln*rb.uniform(.6,1.2,n_)
        for x_,y_,d_,c_,l_ in zip(xs,ys,da,cj,ls): cv2.ellipse(out,(int(x_),int(y_)),(max(1,int(l_)),wd_),float(np.degrees(an[y_,x_]+d_)),0,360,[float(v) for v in src[y_,x_]*(1+c_/110.)],-1,cv2.LINE_AA)
    return out
# ---------------- saloon floor: the linoleum traced from the straightened 1911 photograph. one repeat, 1.82 ft
W=1024; S=2; N=W*S; line_=np.zeros((N,N),'u1'); inner=np.zeros((N,N),'u1'); star=np.zeros((N,N),'u1')
Q=[(.37,0),(.44,.075),(.44,.177),(.385,.21),(.262,.20),(.258,.335),(.19,.40),(.09,.40),(0,.325)]; C1=[(.37,.0),(.315,.06),(.30,.12),(.33,.165),(.37,.135),(.355,.09)]; C2=[(.262,.20),(.19,.205),(.155,.25),(.16,.295),(.205,.295),(.21,.25)]
def wrap(f):
    for ox in(-1,0,1):
        for oy in(-1,0,1): f(ox,oy)
T=lambda p,ox,oy,cx=.5,cy=.5:[((cx+ox+x)*N,(cy+oy-y)*N) for x,y in p]
full=[(sx*x,sy*y) for sx,sy,rev in((1,1,0),(-1,1,1),(-1,-1,0),(1,-1,1)) for x,y in(Q[::-1] if rev else Q)]
def cart(ox,oy):
    fill(inner,T(full,ox,oy)); lw=.044*N; line(line_,T(full+full[:1],ox,oy),lw)
    for sx in(1,-1):
        for sy in(1,-1): [line(line_,T([(sx*x,sy*y) for x,y in crom2(c,6)],ox,oy),lw*.86) for c in(C1,C2)]
    fill(line_,T([(.028,0),(0,.028),(-.028,0),(0,-.028)],ox,oy))
    for sy in(1,-1): [fill(line_,T([(x*sx,sy*y) for x,y in((0,.33),(.055,.30),(.05,.265),(.02,.28),(.0,.23))],ox,oy)) for sx in(1,-1)]
    for a,b in((.018,.125),(.07,.02)): fill(line_,T([(-a,-b),(a,-b),(a,b),(-a,b)],ox,oy,0,.5))
    fill(line_,T([(-.12,-.02),(.12,-.02),(.12,.02),(-.12,.02)],ox,oy,.5,0))
    sq=[(0,.235),(.09,.165),(.175,.145),(.185,.08),(.265,0)]; st=[(sx*x,sy*y) for sx,sy,rev in((1,1,0),(1,-1,1),(-1,-1,0),(-1,1,1)) for x,y in(sq[::-1] if rev else sq)]; fill(star,T(st,ox,oy,0,0)); line(line_,T(st+st[:1],ox,oy,0,0),.040*N)
    for a in range(4): an=math.pi/4+a*math.pi/2; c,s=math.cos(an),math.sin(an); f=lambda u,v:(u*c-v*s,u*s+v*c); fill(line_,T([f(.045,-.02),f(.13,-.028),f(.13,.028),f(.045,.02)],ox,oy,0,0))
    fill(line_,T([(.03,0),(0,.03),(-.03,0),(0,-.03)],ox,oy,0,0))
wrap(cart); d=lambda m:cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255
a=fbm(W,W,7,7,5,41); b=fbm(W,W,60,60,3,42); c=np.array((.56,.385,.185))*(.86+.28*a)[...,None]; m=d(inner)[...,None]*.85; c=c*(1-m)+np.array((.44,.225,.095))*(.80+.40*a)[...,None]*m; m=d(star)[...,None]*.7; c=c*(1-m)+np.array((.62,.45,.23))*(.86+.28*a)[...,None]*m; m=d(line_)[...,None]*.93; c=c*(1-m)+np.array((.135,.045,.028))*(.8+.4*b)[...,None]*m; save('s_lino.jpg',c*(.92+.16*b)[...,None])
# ---------------- reception carpet: dark crimson, small scrolled medallions in an ogee net (1911 and 1913 photographs). 2.4 ft
W=1024; A=np.zeros((W,W),'u1'); B=A.copy(); D_=A.copy()
def og(ox,oy):
    for cx,cy in((.5,.5),(0,0)):
        c=lambda x,y:((cx+ox+x)*W,(cy+oy+y)*W)
        for s in(1,-1):
            p=[c(s*.25*math.sin(math.pi*(t+.5))**1. if 0 else s*(.125+.125*math.cos(2*math.pi*t)),t*.5) for t in np.linspace(-1,1,60)]; line(A,p,15)
            for q in(1,-1): line(B,[c(s*x,q*y) for x,y in crom2([(.02,.03),(.05,.10),(.10,.11),(.12,.07),(.09,.045),(.07,.07)],7)],12); fill(D_,[c(s*(x/W),q*(y/W)) for x,y in leaf(20,120,80,20,.9)])
        cv2.circle(B,tuple(int(v) for v in c(0,0)),20,255,-1,AA); [cv2.circle(D_,tuple(int(v) for v in c(.055*math.cos(k*math.pi/4),.055*math.sin(k*math.pi/4))),13,255,-1,AA) for k in range(8)]
wrap(og); f=lambda m:m.astype('f4')/255; yy,xx=np.mgrid[:W,:W].astype('f4'); tuft=.80+.25*rg.random((W//2,W//2)).repeat(2,0).repeat(2,1).astype('f4'); c=np.array((.125,.017,.020))*np.ones((W,W,1)); 
for m,k,q in((A,(.045,.010,.018),.85),(B,(.27,.155,.06),.62),(D_,(.085,.115,.055),.75)): c=c*(1-q*f(m)[...,None])+np.array(k)*q*f(m)[...,None]
save('s_carpet.jpg',c*(tuft*(.85+.3*fbm(W,W,5,5,4,51)))[...,None]); nrm('s_carpet_n.png',cv2.GaussianBlur(tuft.astype('f4'),(0,0),.8)*2.2,1.)
# ---------------- rug at the foot of the stairs (both 1911 colour drawings). 6 x 9
rw,rh=1024,1536; c=np.zeros((rh,rw,3),'f4'); c[:]=(.075,.02,.03)
for i,(q,k) in enumerate(((18,(.40,.26,.13)),(34,(.10,.03,.04)),(74,(.28,.055,.045)),(160,(.45,.31,.17)),(176,(.055,.06,.10)),(214,(.30,.07,.05)),(300,(.07,.02,.035)))): c[q:rh-q,q:rw-q]=k
O_=np.zeros((rh,rw),'u1'); L_=O_.copy()
for t in np.arange(0,1,.5/9): pass
def border(q,w,step,m):
    for x in np.arange(q+step/2,rw-q,step):
        for y in(q+w/2,rh-q-w/2): line(m,spiral(x,y,w*.33,0,1 if int(x/step)%2 else -1,.9),w*.09); fill(m,leaf(x+w*.2,y,w*.5,w*.12,.5))
    for y in np.arange(q+step/2,rh-q,step):
        for x in(q+w/2,rw-q-w/2): line(m,spiral(x,y,w*.33,1.57,1 if int(y/step)%2 else -1,.9),w*.09); fill(m,leaf(x,y+w*.2,w*.5,w*.12,2.0))
border(80,78,74,O_); border(218,78,74,L_)
for i in range(46): x,y=rg.uniform(330,rw//2),rg.uniform(330,rh//2); s=rg.choice([-1,1]); r=rg.uniform(16,42); a=rg.uniform(0,6.28); [line(L_,[(rw*mx+(1-2*mx)*u,rh*my+(1-2*my)*v) for u,v in spiral(x,y,r,a,s)],6) for mx in(0,1) for my in(0,1)]
c=c*(1-.8*f(O_)[...,None])+np.array((.16,.03,.035))*.8*f(O_)[...,None]; c=c*(1-.75*f(L_)[...,None])+np.array((.45,.31,.17))*.75*f(L_)[...,None]; save('s_rug.jpg',c*(.78+.3*rg.random((rh,rw))+.0)[...,None])
# ---------------- leather, oxblood brown, rubbed lighter in places
W=1024; a=fbm(W,W,5,5,5,61); g=fbm(W,W,150,150,2,62); cr=np.abs(fbm(W,W,46,46,3,63)-.5); c=np.array((.115,.030,.018))*(1-a)[...,None]+np.array((.30,.095,.045))*a[...,None]; save('s_leather.jpg',c*(.80+.30*g)[...,None]*(1-.35*np.clip(1-cr*26,0,1))[...,None]); nrm('s_leather_n.png',(g*1.1+np.clip(cr*14,0,1)*.9+a*1.),1.)
# green figured cushion of the reception chairs
A=np.zeros((512,512),'u1')
def sc(ox,oy):
    for cx,cy in((128,128),(384,384),(384,128),(128,384)):
        for s in(1,-1): line(A,[(cx+ox*512+s*x,cy+oy*512+y) for x,y in crom2([(0,-90),(30,-55),(70,-50),(75,-85),(45,-85),(50,-62)],6)],11); line(A,[(cx+ox*512+s*x,cy+oy*512+y) for x,y in crom2([(0,-20),(50,0),(95,40),(70,80),(35,60),(55,40)],6)],11); fill(A,[(cx+ox*512+s*x,cy+oy*512+y) for x,y in leaf(0,95,60,14,-.6)])
wrap(sc); m=f(A)[...,None]; nz=(.82+.3*rg.random((512,512)))[...,None]; save('s_green.jpg',(np.array((.042,.098,.052))*(1-m)+np.array((.017,.042,.026))*m)*nz)
# ---------------- plaster ornament. heights 0..1
def pair(h,w,fn):
    m=np.zeros((h*2,w*2),'u1'); fn(m); return m
# beam band: rose and scrolled anthemion alternating, 2.44 ft long, .58 high
w,h=2048,488; m=np.zeros((h,w),'u1'); H=np.zeros((h,w),'f4')
def acan(cx,s):
    line(m,spiral(cx+s*108,h/2+34,84,-1.9 if s>0 else math.pi+1.9,s,1.15,.82),24); fill(m,leaf(cx+s*96,h/2+30,74,26,-.4 if s>0 else math.pi+.4)); fill(m,leaf(cx+s*4,h/2+112,190,20,-math.pi/2+s*.42)); fill(m,leaf(cx+s*4,h/2+112,205,18,-math.pi/2+s*.17)); cv2.circle(m,(int(cx+s*148),int(h/2-86)),20,255,-1,AA); fill(m,leaf(cx+s*40,h/2+90,120,17,-.35 if s>0 else math.pi+.35))
[acan(512+k*0,s) for k in(0,) for s in(1,-1)]; m[:]=m; H=np.maximum(H,rnd(m,15)); m2=np.zeros_like(m)
for k in range(6): a=k*math.pi/3; cv2.circle(m2,(int(1536+68*math.cos(a)),int(h/2+68*math.sin(a))),42,255,-1,AA)
R2=rnd(m2,30)*.8; m3=np.zeros_like(m)
for k in range(6): a=k*math.pi/3+.52; cv2.circle(m3,(int(1536+34*math.cos(a)),int(h/2+34*math.sin(a))),23,255,-1,AA)
R3=rnd(m3,18)*.5+(m3>0)*.45; m4=np.zeros_like(m); cv2.circle(m4,(1536,h//2),15,255,-1,AA); H=np.maximum(H,np.maximum(R2,np.maximum(R3,rnd(m4,14)*1.15))); H=np.maximum(*[cv2.warpAffine(H,np.float32([[kx,0,c-kx*c],[0,1.38,h/2*(1-1.38)]]),(w,h))*(np.abs(np.arange(w)-c)<500)[None,:] for c,kx in((512,2.0),(1536,1.42))]); plaster('s_band',cv2.resize(H,(1024,244),interpolation=cv2.INTER_AREA),7.)
# column scales: tall pointed tongues, each row stepped half a scale over the last, on .72 x 1.55 ft
w,h=512,1100; H=np.zeros((h,w),'f4'); rows=5; cw=w/4.; rh_=h/rows
for r in range(rows):
    for k in range(-1,6):
        x0=k*cw-(cw/2 if r%2 else 0); m=np.zeros((h,w),'u1'); y=r*rh_-rh_*.18; g_=6; q=np.linspace(0,1,12); L_=[(x0+g_+(cw/2-g_)*(1-math.cos(t*math.pi/2)),y+rh_*.62*(1-t)**1.15*1.) for t in q]; R_=[(2*x0+cw-a,b) for a,b in L_[::-1]]; fill(m,[(x0+g_,y+rh_*1.6)]+L_+R_+[(x0+cw-g_,y+rh_*1.6)]); H=np.where(m>127,.16+rnd(m,17)*.66+.16*np.clip((y+rh_*1.2-np.arange(h))/rh_,0,1)[:,None],H)
plaster('s_scale',H,8.,ao=.9)
# strapwork panel on the column feet, 1 x 1.75 ft
w,h=512,896; m=np.zeros((h,w),'u1')
for s in(1,-1):
    X=lambda p:[(w/2+s*x,y) for x,y in p]; line(m,X(crom2([(0,70),(70,80),(120,110),(165,118),(188,95)],8)),20); line(m,X(crom2([(188,95),(196,170),(150,200),(120,250),(150,300),(176,330),(150,370),(118,430),(150,500),(180,540),(150,580),(120,650),(160,700),(192,740)],7)),20); line(m,X(crom2([(192,740),(150,770),(90,770),(50,810),(0,815)],7)),20)
    for y in(330,540): cv2.circle(m,(int(w/2+s*122),y),15,255,-1,AA)
H=rnd(m,9)*.8; m2=np.zeros_like(m); fill(m2,[(w/2-62,200),(w/2+62,200),(w/2+62,700),(w/2-62,700)]); d_=cv2.distanceTransform((m2>127).astype('u1'),cv2.DIST_L2,5); H=np.maximum(H,np.clip(d_/46,0,1)*.95); [cv2.circle(H,(w//2,y),17,.9,-1,AA) for y in(128,768)]; plaster('s_strap',cv2.GaussianBlur(H,(0,0),1.2),7.)
# guilloche strip, .56 x 1.12 ft repeat
w,h=512,1024; H=np.zeros((h,w),'f4')
for k in range(-1,3):
    cy=k*512+256; m=np.zeros((h,w),'u1'); cv2.circle(m,(256,cy),150,255,34,AA); cv2.circle(m,(256,cy),62,255,20,AA)
    for s in(1,-1):
        line(m,crom2([(256+s*20,cy+256-60),(256+s*110,cy+256-86),(256+s*186,cy+256),(256+s*110,cy+256+86),(256+s*20,cy+256+60)],8),28); fill(m,leaf(256+s*20,cy+256,150,28,0 if s>0 else math.pi)); [fill(m,leaf(256,cy,56,15,a*1.0472+.5)) for a in range(6)]; line(m,spiral(256+s*200,cy+120,36,0,s),15); line(m,spiral(256+s*200,cy-120,36,0,-s),15)
    H=np.maximum(H,rnd(m,12))
plaster('s_guil',cv2.resize(H,(256,512),interpolation=cv2.INTER_AREA),4.5)
# shell with its arch and spandrels, 3.2 wide x 1.9 high (spring line at the foot)
w,h=1344,798; H=np.zeros((h,w),'f4'); cx,cy=w/2,h-6; yy,xx=np.mgrid[:h,:w].astype('f4'); r=np.hypot(xx-cx,yy-cy); an=np.arctan2(cy-yy,xx-cx); R0=520
k=13; ph=(an/math.pi*k)%1; rib=np.abs(ph-.5)*2; edge=430+34*np.sqrt(np.clip(1-(rib)**2,0,1)); sh=(r<edge)*(np.clip(1-rib**2.2,0,1)*.62*np.clip(r/120,0,1)+.30-.25*(1-np.clip(r/430,0,1))); H=np.where(r<R0,np.clip(sh,0,1),0); bowl=np.where(r<96,.75*np.sqrt(np.clip(1-(r/96)**2,0,1)),0); H=np.maximum(H,bowl)
m=np.zeros((h,w),'u1')
for s in(1,-1):
    X=lambda x:cx+s*x; line(m,spiral(X(560),120,72,2. if s>0 else 1.14,s,1.1),19); cv2.circle(m,(int(X(560)),120),30,255,-1,AA); fill(m,leaf(X(500),70,150,22,math.pi if s>0 else 0)); line(m,spiral(X(600),330,48,-1. if s>0 else 4.1,-s,1.),16); fill(m,leaf(X(620),430,130,20,math.pi/2)); line(m,spiral(X(610),600,40,0,s,1.),14); fill(m,leaf(X(590),220,90,18,math.pi/2)); fill(m,leaf(X(330),46,110,17,math.pi if s>0 else 0))
H=np.where((r>R0+66),np.maximum(H,rnd(m,10)*.8),H); plaster('s_shell',cv2.resize(H,(1008,600),interpolation=cv2.INTER_AREA),9.)
# lamp square, 3.3 ft: broken cartouche round the bowl
w=1024; m=np.zeros((w,w),'u1')
for q in range(4):
    a=q*math.pi/2; c_,s_=math.cos(a),math.sin(a); F=lambda p:[(w/2+x*c_-y*s_,w/2+x*s_+y*c_) for x,y in p]
    for s in(1,-1): line(m,F([(x,s*y) for x,y in crom2([(300,0),(300,90),(330,140),(300,185),(255,170),(262,135)],8)]),25); line(m,F([(x,s*y) for x,y in crom2([(255,170),(235,205),(215,215)],6)]),25); fill(m,F(leaf(330,s*120,80,20,s*.9))); fill(m,F([(x,s*y) for x,y in((338,6),(382,38),(370,84),(338,56))]))
    fill(m,F(leaf(300,0,110,30,0)))
H=rnd(m,13); yy,xx=np.mgrid[:w,:w].astype('f4'); r=np.hypot(xx-w/2,yy-w/2); H=np.maximum(H,np.where((r>205)&(r<255),np.sqrt(np.clip(1-((r-230)/25)**2,0,1))*.8,0)); plaster('s_lampsq',H,8.)
# bead rib strip: .56 ft long x .17 wide
w,h=512,156; H=np.zeros((h,w),'f4'); yy,xx=np.mgrid[:h,:w].astype('f4'); v=np.abs(yy-h/2)/(h/2); H=np.where(v>.42,.55*np.sqrt(np.clip(1-((v-.70)/.28)**2,0,1)),0)
for k in range(3): cx=(k+.5)*w/3; q=np.clip(1-((xx-cx)/52)**2-((yy-h/2)/30)**2,0,1); H=np.maximum(H,.95*np.sqrt(q))
plaster('s_bead',H,13.,ao=1.7)
# oak carving: lion mask in scrolling strapwork, 2.2 x 2.7
w,h=880,1080; m=np.zeros((h,w),'u1')
for s in(1,-1):
    X=lambda x:w/2+s*x
    for x,y,r_,a,t in((230,170,110,2.6,1),(290,420,80,-2.,-1),(260,700,96,2.4,1),(150,930,86,-2.4,-1),(110,120,60,0,-1),(330,900,60,2.,1)): line(m,[(w/2+s*(q[0]),q[1]) for q in spiral(x,y,r_,a,t,1.15)],26)
    for x,y,l,wd,a in((120,250,170,30,.9),(250,560,150,28,-1.2),(300,250,140,26,1.4),(60,830,150,30,.8),(200,800,140,26,1.6),(330,640,150,24,1.3),(60,60,150,26,.35),(330,1010,120,22,-2.6)): fill(m,[(w/2+s*q[0],q[1]) for q in leaf(x,y,l,wd,a)])
H=rnd(m,16)*.62; yy,xx=np.mgrid[:h,:w].astype('f4'); U=(xx-w/2)/150; V=(yy-h/2+20)/185
ring_=np.exp(-((np.hypot(U,V)-1.28)/.07)**2)*.5; H=np.where(np.hypot(U,V)<1.36,ring_+.05,H); an=np.arctan2(V,U); mane=np.where(np.hypot(U,V)<1.18,.45*np.sqrt(np.clip(1-(np.hypot(U,V)/1.2)**2,0,1))+.13*np.sin(an*17+np.hypot(U,V)*7)*(np.hypot(U,V)>.55),0)
g2=lambda x,y,a,b,k:k*np.exp(-(((np.abs(U) if x else U)-x)/a)**2-((V-y)/b)**2); face=.55*np.sqrt(np.clip(1-(U/.70)**2-(V/.80)**2,0,1))+g2(0,.12,.13,.42,.22)+g2(.24,.36,.20,.16,.22)-g2(.30,-.14,.13,.075,.30)+g2(.28,-.30,.20,.06,.18)-g2(0,.55,.26,.045,.28)+g2(0,.72,.2,.12,.12)+g2(.62,-.62,.13,.15,.42); H=np.maximum(H,np.maximum(mane,np.where(np.hypot(U/.75,V/.85)<1,face+.16,0))); H=np.clip(H,0,1.2)
np.save(HERE_T+'s_lion_h.npy',H.astype('f4')) if 'HERE_T' in globals() else np.save('tex/s_lion_h.npy',H.astype('f4'))
ok=np.tile(cv2.imread('tex/oak.jpg'),(2,1,1))[:h,:w].astype('f4')/255; cav=np.clip((cv2.GaussianBlur(H.astype('f4'),(0,0),8)-H)*1.5,0,1); cv2.imwrite('tex/s_lion.jpg',np.clip(ok*(.92-.62*cav+.25*np.clip(H,0,1))[...,None]*255,0,255).astype('u1'),[1,93]); nrm('s_lion_n.png',H*16,1.)
# ---------------- leaded windows (1911 colour plate): heavy leading, a border of ringed roundels, strapwork and scrolls round an oval. 1.75 x 3.3 ft
def lead(n,w,h,wide):
    k=2; W_,H_=w*k,h*k; m=np.zeros((H_,W_),'u1'); lw=17; b=int((.105 if wide else .15)*W_); cx,cy=W_/2,H_/2; yy,xx=np.mgrid[:H_,:W_].astype('f4'); vv=fbm(H_,W_,5,3,4,71); iw,ih=W_/2-b,H_/2-b
    # straight strapwork: a pattern of stepped bars and lozenges, mirrored four ways
    A=((( .0,.0),(.0,1.)),((0,.86),(.30,.93),(.30,1.)),((.30,.93),(.62,.80),(1.,.80)),((.62,.80),(.62,1.)),((.62,.80),(.80,.62),(1.,.62)),((.80,.62),(.62,.50),(1.,.40)),((.62,.50),(.86,.32),(1.,.28)),((.86,.32),(.86,.0)),((.86,.14),(1.,.14)),((.0,.70),(.24,.76),(.62,.80)),((.62,.80),(.50,.64),(.62,.50)))
    for sx in(1,-1):
        for sy in(1,-1):
            X=lambda p:[(cx+sx*u*iw,cy+sy*v*ih) for u,v in p]; [line(m,X(p),lw*.8) for p in A]
            sc=min(iw,ih*.62); C=lambda p:[(cx+sx*u*iw,cy+sy*v*ih) for u,v in crom2(p,8)]
            line(m,C([(0,.60),(.22,.70),(.44,.64),(.48,.52),(.34,.47),(.26,.55)]),lw); line(m,C([(.48,.52),(.70,.44),(.80,.30),(.70,.20),(.58,.25),(.62,.33)]),lw); line(m,C([(.70,.20),(.76,.10),(.70,0)]),lw); line(m,C([(0,.92),(.14,.88),(.18,.80),(.08,.76),(0,.80)]),lw*.8)
    a,bb=.56*iw,(.40 if wide else .36)*ih; e=np.hypot((xx-cx)/a,(yy-cy)/bb); m[e<1.05]=0; g=np.empty((H_,W_,3),'f4'); idx=(np.floor((xx-b)/70)*7+np.floor((yy-b)/90)*13).astype(int)%5; g[:]=np.array([(.86,.89,.78),(.78,.86,.74),(.90,.89,.80),(.82,.87,.80),(.88,.85,.70)],'f4')[idx]
    g=np.where((e<1.)[...,None],np.array((.92,.91,.80),'f4'),g); g=np.where((e<.30)[...,None],np.array((.83,.66,.32),'f4'),g); g=np.where(((e>.78)&(e<1.))[...,None],np.array((.84,.87,.70),'f4'),g)
    for r_ in(1.05,.80,.46,.30): cv2.ellipse(m,(int(cx*16),int(cy*16)),(int(a*r_*16),int(bb*r_*16)),0,0,360,255,int(lw if r_>1 else lw*.8),AA,4)
    el=lambda t,q:(cx+a*q*math.cos(t),cy+bb*q*math.sin(t))
    for i in range(16): t=i*math.pi/8; line(m,[el(t,.80),el(t,1.05)],lw*.8)
    for i in range(8): t=i*math.pi/4; line(m,crom2([el(t+.39,.46),el(t+.16,.60),el(t,.80),el(t-.16,.60),el(t-.39,.46)],6),lw*.75)
    line(m,[el(0,.30),el(math.pi,.30)],lw*.7); line(m,[el(math.pi/2,.30),el(-math.pi/2,.30)],lw*.7)
    bd=(xx<b)|(xx>W_-b)|(yy<b)|(yy>H_-b); m[bd]=0; g=np.where(bd[...,None],np.array((.84,.85,.68),'f4'),g); cv2.rectangle(m,(b,b),(W_-b,H_-b),255,lw)
    def sq(x,y): c=(int(x+b/2),int(y+b/2)); cv2.rectangle(m,(int(x),int(y)),(int(x+b),int(y+b)),255,int(lw*.6)); cv2.circle(m,c,int(b*.33),255,int(lw*.8),AA); cv2.circle(g,c,int(b*.30),(.92,.92,.84),-1); cv2.circle(g,c,int(b*.12),(.76,.50,.16),-1); cv2.circle(m,c,int(b*.13),255,int(lw*.5),AA)
    nx=max(1,round((W_-2*b)/b)); ny=round((H_-2*b)/b); [sq(b+i*(W_-2*b)/nx,y) for i in range(nx) for y in(0,H_-b)]; [sq(x,b+i*(H_-2*b)/ny) for i in range(ny) for x in(0,W_-b)]; [sq(x,y) for x in(0,W_-b) for y in(0,H_-b)]; cv2.rectangle(m,(0,0),(W_-1,H_-1),255,lw*2)
    L=cv2.GaussianBlur(m,(0,0),1.).astype('f4')/255; c=g*(.74+.40*vv)[...,None]*(.90+.16*fbm(H_,W_,60,40,2,72))[...,None]; c=c*(1-L[...,None])+np.array((.012,.012,.013))*L[...,None]; save(n+'.jpg',cv2.resize(c.astype('f4'),(w,h),interpolation=cv2.INTER_AREA))
lead('s_lead1',512,1088,False); lead('s_lead2',768,1088,True)
# ---------------- the tapestry, straightened out of the 1911 photograph, coloured from White Star's drawing, rewoven
a=cv2.imread('../research/refs2/d_recep2.jpg'); w,h=1536,1194; t=cv2.warpPerspective(a,cv2.getPerspectiveTransform(np.float32([(501.5,589),(572,603.5),(572,775),(501.5,781.5)]),np.float32([(0,0),(w,0),(w,h),(0,h)])),(w,h),flags=cv2.INTER_CUBIC); g=cv2.GaussianBlur(cv2.cvtColor(t,cv2.COLOR_BGR2GRAY),(0,0),4).astype('f4'); lo,hi=np.percentile(g,(1,99)); g=np.clip((g-lo)/(hi-lo),0,1); g=np.clip(cv2.createCLAHE(3.,(4,4)).apply((g*255).astype('u1')).astype('f4')/255,0,1); yy,xx=np.mgrid[:h,:w].astype('f4'); X,Y=xx/w,yy/h
det=fbm(h,w,60,70,3,81)-.5; leafy=fbm(h,w,34,44,3,82)-.5; g2_=np.clip(g+.34*leafy*(g<.55)+.16*det,0,1)
def ramp(g,ks): P=np.linspace(0,1,len(ks)); return np.dstack([np.interp(g,P,[k[i] for k in ks]) for i in range(3)])
wood=ramp(g2_,((.020,.030,.040),(.045,.075,.070),(.12,.17,.10),(.34,.34,.18),(.62,.55,.34),(.74,.67,.47))); warm=ramp(g2_,((.05,.025,.02),(.17,.075,.045),(.42,.20,.11),(.66,.44,.27),(.80,.66,.46),(.85,.75,.58)))
fig=np.exp(-((X-.285)/.13)**4-((Y-.62)/.24)**4)*.75; low=np.clip((Y-.70)*4,0,1)*.35; k=np.clip(fig+low*.4,0,1)[...,None]; c=wood*(1-k)+warm*k; c=strokes((np.clip(c,0,1)*255).astype('f4'),((5000,20,7,9),(26000,11,4,11),(60000,6,2,13)),np.where(g2_<.5,1.1,.25)+2.2*(fbm(h,w,30,40,2,88)-.5),.45,5)/255
bx=.062; by=.082; bd=np.minimum(np.minimum(X,1-X)/bx,np.minimum(Y,1-Y)/by); O_=np.zeros((h,w),'u1'); rr=np.random.default_rng(9)
for x in np.arange(60,w-40,104):
    for y in(by*h/2,h-by*h/2): s=1 if int(x/104)%2 else -1; line(O_,spiral(x,y,34,0,s,1.),8); fill(O_,leaf(x+18,y,56,13,.5*s))
for y in np.arange(150,h-120,104):
    for x in(bx*w/2,w-bx*w/2): s=1 if int(y/104)%2 else -1; line(O_,spiral(x,y,34,1.57,s,1.),8); fill(O_,leaf(x,y+18,56,13,1.57+.5*s))
o=O_.astype('f4')[...,None]/255; bc=np.array((.50,.255,.10))*(1-o)+(np.array((.16,.08,.06)))*o; bc=bc*(.85+.3*fbm(h,w,8,8,3,84))[...,None]; q=(bd<1)[...,None]; c=np.where(q,bc,c); e=(np.abs(bd-1)<.10)|(bd<.12); c=np.where(e[...,None],np.array((.10,.05,.04)),c)
wv=(.80+.20*np.sin(yy*math.pi/2.5))*(.90+.18*np.random.default_rng(4).random((h,w))); save('s_tap.jpg',c*wv[...,None]*.92)
# ---------------- landing picture: a dark evening landscape, invented (the real subjects are not recorded in our sources)
w,h=896,1100; yy,xx=np.mgrid[:h,:w].astype('f4'); X,Y=xx/w,yy/h; cl=fbm(h,w,5,3,6,91); sky=ramp(np.clip(Y*1.7+.35*(cl-.5),0,1),((.05,.085,.12),(.12,.16,.18),(.34,.30,.22),(.72,.50,.24),(.86,.66,.34))); sky*=(.72+.55*cl)[...,None]; c=sky
hz=.56; hill=lambda y0,amp,sd,fq:y0-amp*(fbm(1,w,1,fq,4,sd)[0]-.4)
for y0,am,sd,fq,col in((.55,.09,92,4,(.16,.17,.16)),(.575,.05,93,6,(.075,.09,.07))): c=np.where((Y>hill(y0,am,sd,fq)[None,:])[...,None],np.array(col)*(.8+.5*fbm(h,w,30,20,3,sd))[...,None],c)
rf=c[np.clip((2*.60*h-yy).astype(int),0,h-1),np.clip(xx+7*np.sin(yy*.35),0,w-1).astype(int)]*.62; c=np.where((Y>.60)[...,None],rf*(.75+.4*fbm(h,w,90,4,2,94))[...,None],c); c=np.where((Y>(.80+.05*np.sin(X*5)+.07*(X-.3)-.05*fbm(1,w,1,9,4,95)[0][None,:]))[...,None],np.array((.040,.036,.018))*(.5+1.2*fbm(h,w,60,40,3,96))[...,None],c)
tr=np.zeros((h,w),'u1'); r_=np.random.default_rng(12)
for x0,yt,s in((150,250,1.),(250,330,.75),(800,360,.8)):
    line(tr,crom2([(x0,h*.9),(x0+12*s,h*.7),(x0-8*s,h*.5),(x0+10,yt+60)],8),20*s)
    for _ in range(int(560*s)): a=r_.uniform(0,6.28); q=r_.random()**.6; cv2.circle(tr,(int(x0+175*s*q*math.cos(a)),int(yt+100*s+165*s*q*math.sin(a))),int(r_.uniform(5,15)),255,-1,AA)
m=cv2.GaussianBlur(tr,(0,0),1.5).astype('f4')[...,None]/255; c=c*(1-m)+np.array((.040,.045,.020))*(.5+1.3*fbm(h,w,50,40,3,97))[...,None]*m; im=(np.clip(c,0,1)**(1/2.2)*255).astype('u1'); im=cv2.bilateralFilter(cv2.medianBlur(im[:,:,::-1],7),11,38,7)
im=im.astype('f4')*(.90+.16*fbm(h,w,240,120,2,98))[...,None]*np.array((.60,.74,.80))*(1-.45*np.hypot((X-.5)*1.2,Y-.5)**1.5)[...,None]; out=strokes(np.clip(im*1.12,0,255),((2600,46,13,5),(9000,26,6,6),(30000,13,2,7)),fbm(h,w,300,160,3,77)*1.6-.8,.25); im=cv2.GaussianBlur(out,(0,0),.8); cv2.imwrite('tex/painting.jpg',np.clip(im,0,255).astype('u1'),[1,92])
for n,f in(('s_ostrap','s_strap'),('s_oguil','s_guil'),('s_oband','s_band')):
    q=cv2.imread('tex/'+f+'.jpg').astype('f4').mean(2); q=q/np.percentile(q,80); h,w=q.shape; ok=np.tile(cv2.imread('tex/oak.jpg'),(2,2,1))[:h,:w].astype('f4'); hi=cv2.GaussianBlur(q,(0,0),1); cv2.imwrite(f'tex/{n}.jpg',np.clip(ok*(np.clip(hi,.0,1.1)**2.6)[...,None]*1.02,0,255).astype('u1'),[1,93])
w,h=512,512; yy,xx=np.mgrid[:h,:w].astype('f4'); rb_=np.abs(np.sin(xx/w*math.pi*8)); q=.52+.48*rb_**.7; q=np.where(yy>h*.86,.55+.45*np.abs(np.sin(xx/w*math.pi*16)),q); q=np.where(np.abs(yy-h*.86)<7,.35,q); save('s_glass.jpg',(q*(.88+.12*np.cos((xx/w-.5)*math.pi)))[...,None]*np.array((1.,.87,.68)))
q=.60+.40*np.abs(np.sin(xx/w*math.pi*24))**.8; q=np.where((yy<h*.07)|(yy>h*.93),.35,q); q=np.where((yy>h*.0)&(yy<h*.05),.75*(np.sin(xx/w*math.pi*90)>0)+.15,q); save('s_pleat.jpg',q[...,None]*np.array((.46,.055,.03)))
for a,b in(('r_wick.jpg','s_wick.jpg'),('r_open.png','s_open.png')):
    q=cv2.imread('tex/'+a,cv2.IMREAD_UNCHANGED).astype('f4'); q[...,:3]*=np.array((.68,.86,.97)); cv2.imwrite('tex/'+b,np.clip(q,0,255).astype('u1'))
names=['s_lino.jpg','s_carpet.jpg','s_rug.jpg','s_leather.jpg','s_green.jpg','s_band.jpg','s_scale.jpg','s_strap.jpg','s_guil.jpg','s_shell.jpg','s_lampsq.jpg','s_bead.jpg','s_lion.jpg','s_lead1.jpg','s_lead2.jpg','s_tap.jpg','painting.jpg','s_ostrap.jpg','s_oguil.jpg','s_oband.jpg','s_glass.jpg','s_pleat.jpg','s_sign.jpg']; T_=[cv2.imread('tex/'+n) for n in names]; T_=[cv2.copyMakeBorder(cv2.resize(i,None,fx=(q:=min(396/i.shape[1],396/i.shape[0])),fy=q,interpolation=cv2.INTER_AREA),0,400-int(round(i.shape[0]*q)),0,400-int(round(i.shape[1]*q)),cv2.BORDER_CONSTANT,value=(60,60,60)) for i in T_]+[np.full((400,400,3),60,'u1')]*1; cv2.imwrite('out/s_sheet.jpg',np.vstack([np.hstack(T_[i:i+6]) for i in range(0,24,6)]))

im=Image.new('RGB',(720,240),(236,231,216)); d=ImageDraw.Draw(im); F_=ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc',150); d.text((360,122),'D. DECK',(28,24,22),F_,anchor='mm'); d.rectangle((8,8,711,231),outline=(60,52,44),width=5); im.save('tex/s_sign.jpg',quality=93)
