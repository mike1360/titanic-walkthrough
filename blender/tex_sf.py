"""Textures for the first class finishes (sf_), all drawn here from numbers. No photograph is pasted anywhere.
Run: cd blender; <venv python> tex_sf.py [name ...]     names: lino oct harl trel scroll pile glass pebble band orn (default all)
Sources and grades: research/rooms/styles_first.md"""
import sys,os,math
import numpy as np,cv2
os.chdir(os.path.dirname(os.path.abspath(__file__))); _s=open('tex_deck.py').read(); exec(_s[:_s.index('# planking')])
WANT=sys.argv[1:]; ON=lambda n:not WANT or n in WANT
lin=lambda h:np.array([(int(h[i:i+2],16)/255.)**2.2 for i in(1,3,5)])     # '#RRGGBB' to linear
mix=lambda a,b,t:a*(1-t[...,None])+b*t[...,None]
blur=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def wblur(a,s):   # blur that wraps round, for repeating textures
    p=int(s*4)+2; return cv2.GaussianBlur(np.pad(a,((p,p),(p,p))+((0,0),)*(a.ndim-2),mode='wrap'),(0,0),s)[p:-p,p:-p]
# ---------------------------------------------------------------- modelling in clay: heights built from round strokes
class Clay:
    """a height field; every stroke is a row of domes, joined by the higher of the two, so overlapping leaves crease as carving does"""
    def __init__(s,w,h,wrap=(0,0)): s.w,s.h=w,h; s.H=np.zeros((h,w),'f4'); s.wrap=wrap
    def dome(s,x,y,r,z,p=.5,cut=False):
        if r<.4: return
        for ox in((0,s.w,-s.w) if s.wrap[0] else(0,)):
            for oy in((0,s.h,-s.h) if s.wrap[1] else(0,)):
                a,b=int(max(0,x+ox-r-1)),int(min(s.w,x+ox+r+2)); c,d=int(max(0,y+oy-r-1)),int(min(s.h,y+oy+r+2))
                if a>=b or c>=d: continue
                Y,X=np.ogrid[c:d,a:b]; q=1-((X-x-ox)**2+(Y-y-oy)**2)/(r*r); k=z*np.maximum(q,0)**p; w=s.H[c:d,a:b]
                if cut: w[:]=np.where(q>0,np.minimum(w,np.maximum(w-k,0)) if cut==1 else w,w);
                else: np.maximum(w,k,out=w)
    def line(s,P,r,z,p=.5,step=None):
        """stroke through points P with half widths r and heights z (numbers or lists along it)"""
        P=np.asarray(P,float); step=step or max(1.,float(np.mean(r))*.10); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(L[-1]/step)); t=np.linspace(0,L[-1],n); f=lambda v:np.interp(t,np.linspace(0,L[-1],len(np.atleast_1d(v))),np.atleast_1d(v)) if np.ndim(v) else np.full(n,float(v))
        for x,y,a,b in zip(np.interp(t,L,P[:,0]),np.interp(t,L,P[:,1]),f(r),f(z)): s.dome(x,y,a,b,p)
    def groove(s,P,r,z):
        """a cut line, r half width, z depth"""
        m=np.zeros_like(s.H); q=Clay(s.w,s.h,s.wrap); q.line(P,r,1.); s.H=np.maximum(s.H-z*q.H*(s.H>0),np.where(s.H>0,.02,0))
    def curve(s,P,r,z,k=8,**a): s.line(crom(P,k),r,z,**a)
def crom(pts,k=8):
    p=np.asarray(pts,float); q=np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o.append(p[-1]); return np.array(o)
rot=lambda a:np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])
def at(P,o,a=0.,s=1.,m=False): P=np.asarray(P,float)*[(-1 if m else 1),1]; return (P*s)@rot(a).T+np.asarray(o,float)      # place points: scale, mirror, turn, move (y runs down the page)
def leaf(C,o,a,l,w,z=1.,lobes=5,bend=0.,m=False,curl=.0):
    """acanthus leaf from o in direction a (0 = up the page), length l, half width w; bend curves it sideways"""
    s=-1 if m else 1; t=np.linspace(0,1,14); spine=np.c_[s*bend*l*t**2,-l*t]; T=np.gradient(spine,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]
    f=lambda u:np.array([np.interp(u,t,spine[:,0]),np.interp(u,t,spine[:,1])]); g=lambda u:np.array([np.interp(u,t,N[:,0]),np.interp(u,t,N[:,1])]); tg=lambda u:np.array([np.interp(u,t,T[:,0]),np.interp(u,t,T[:,1])])
    for i in range(lobes):
        u=.02+.74*i/max(lobes-1,1); k=w*(1.05-.70*(i/lobes)**1.4)*(.82 if i==0 else 1)
        for sd in(1,-1):
            p0=f(u); p1=p0+g(u)*sd*k*.55+tg(u)*k*.38; p2=p0+g(u)*sd*k*1.0+tg(u)*k*1.05; C.curve(at([p0,p1,p2],o,a),[k*.20,k*.46,k*.40,k*.13],[z*.50,z*.78,z*.90,z*.62],k=5)
    C.curve(at([f(x) for x in(0,.4,.75,1)],o,a),[w*.42,w*.36,w*.34,w*.07],[z*.72,z*.88,z,z*.75],k=6); C.curve(at([f(x) for x in(0,.4,.9)],o,a),[w*.13,w*.11,w*.05],[z*1.02,z*1.08,z*.95],k=6)
def scroll(C,o,a,r,w,z=1.,turns=1.6,m=False,tail=None,eye=1.4):
    """a volute: the eye at o, opening outwards; a: angle where it ends. returns its open end"""
    s=-1 if m else 1; th=np.linspace(0,turns*2*np.pi,int(28*turns)+2); q=(th/th[-1]); R=r*(.12+.88*q**1.05); P=np.c_[s*R*np.cos(th-th[-1]),R*np.sin(th-th[-1])]; P=at(P,o,a); C.line(P,[w*.55,w*.8,w],[z*.95,z*.85,z*.8]); C.dome(*o,w*eye,z); return P[-1]
def vase(C,x,y,rows,z,p=.5):
    """a turned body: rows of (height, radius) in pixels round x, from y"""
    Y=np.arange(C.h); r=np.interp(Y-y,[a for a,_ in rows],[b for _,b in rows],left=0,right=0)[:,None]; X=np.arange(C.w)[None]-x; np.maximum(C.H,(z*np.maximum(1-(X/np.maximum(r,1e-3))**2,0)**p*(r>.5)).astype('f4'),out=C.H)
def flower(C,o,r,z=1.,n=5,a=0.,eye=.28):
    for i in range(n): t=a+i*2*np.pi/n; C.line(at([(0,-r*.15),(0,-r*.55),(0,-r*.86)],o,t),[r*.10,r*.30,r*.20],[z*.7,z*.85,z*.8])
    C.dome(*o,r*eye,z*1.05)
def finishclay(H,k=1.,ao=1.,base=(.80,.765,.685)):
    """paint a height field: cream enamel that is a little darker in the hollows, and its normal map"""
    g=H; a=np.clip(1-ao*(.55*np.clip(wblur(g,9)-g,0,1)+.75*np.clip(wblur(g,3.)-g,0,1)),.30,1); return np.array(base)*a[...,None]
def ornnrm(H,k): gx=(np.roll(H,-1,1)-np.roll(H,1,1))*k; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*k; v=np.dstack([-gx,gy,np.ones_like(H)]); return v/np.linalg.norm(v,axis=2,keepdims=True)
half=lambda a:cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
# ---------------------------------------------------------------- floors
if ON('lino'):   # passages: rubber-cork linoleum tiles. 4 x 4 ft, tiles of 12 in: a large plain octagon with small dark squares at the corners, as in the gymnasium
    S=2048; yy,xx=np.mgrid[:S,:S]/(S/4.); fx,fy=xx%1,yy%1; ix,iy=xx.astype(int),yy.astype(int); q=np.random.default_rng(3)
    a=fbm(S,S,5,5,6,21); b=fbm(S,S,34,34,3,22); c=fbm(S,S,150,150,2,23); tone=q.normal(0,.020,(4,4))[iy,ix]
    ground=lin('#B0A893')*(.93+.10*a+.07*b+.05*c+tone)[...,None]; dark=lin('#33302B')*(.86+.18*b+.16*c)[...,None]
    d=np.abs(fx-np.round(fx))+np.abs(fy-np.round(fy)); k=np.clip((.158-d)*S/4/1.4+.5,0,1); C=mix(ground,dark,k); e=np.minimum(np.minimum(fx,1-fx),np.minimum(fy,1-fy)); j=np.clip(1-np.abs(e)*S/4/1.5,0,1)*(1-k)+np.clip(1-np.abs(d-.158)*S/4/1.3,0,1)*.6; C*=(1-.30*np.clip(j,0,1))[...,None]
    save('sf_lino.jpg',half(C.astype('f4')))
if ON('oct'):   # private bathrooms: Villeroy & Boch octagon no. 562, 4 x 4 ft, 7 tiles each way, small plain squares between
    S=2048; T=7; W=S/T; yy,xx=np.mgrid[:S,:S]/W; fx,fy=xx%1-.5,yy%1-.5; ix,iy=xx.astype(int)%T,yy.astype(int)%T; q=np.random.default_rng(8)
    k=(ix*2+iy*3)%4; u=np.where(k==0,fx,np.where(k==1,fy,np.where(k==2,-fx,-fy))); v=np.where(k==0,fy,np.where(k==1,-fx,np.where(k==2,-fy,fx)))     # the same mould turned four ways
    N=8; pts=np.array([((i+.5+q.uniform(-.36,.36))/N-.5+(.5/N if j%2 else 0),(j+.5+q.uniform(-.30,.30))/N-.5) for i in range(-1,N+1) for j in range(N)]); D=np.full(u.shape,9.,'f4'); E=D.copy(); I=np.zeros(u.shape,int)
    for n,(px,py) in enumerate(pts): d=np.hypot(u-px,v-py).astype('f4'); E=np.where(d<D,D,np.minimum(E,d)); I=np.where(d<D,n,I); D=np.minimum(D,d)
    g=(E-D); oc=np.maximum(np.maximum(np.abs(u),np.abs(v)),(np.abs(u)+np.abs(v))/math.sqrt(2)*1.0)    # distance to the octagon's sides (0.5 = edge)
    oc=np.maximum(np.maximum(np.abs(u),np.abs(v)),(np.abs(u)+np.abs(v))*.7071); inside=oc<.487
    ang=np.arctan2(v,u); side=np.round(ang/(np.pi/4)); along=np.where(np.isclose(np.abs(side)%2,0),0,0)+oc*np.tan(ang-side*np.pi/4)    # distance along a side
    cell=np.clip(g/.016,0,1); ring=lambda a,b:(oc>a)&(oc<b); brick=lambda n,o:np.clip((.5-np.abs((along*n+o)%1-.5))/n/.007,0,1)
    cream=lin('#D9CFBF'); blue=lin('#6E9CC6'); c=np.tile(cream,(S,S,1)); m=fbm(S,S,60,60,4,31); jit=q.normal(0,.022,len(pts))[I]
    h=.55+.45*cell; c=c*(.95+.06*m+jit)[...,None]*(.70+.30*np.clip(g/.012,0,1))[...,None]
    a,b=.402,.446; r=ring(a,b); br=brick(16,.0)*np.clip(np.minimum(oc-a,b-oc)/.007,0,1); c=np.where(r[...,None],blue*(.94+.10*m)[...,None]*(.55+.45*br)[...,None],c); h=np.where(r,.55+.45*br,h)
    r=ring(b,.487); br=brick(16,.5)*np.clip(np.minimum(oc-b,.487-oc)/.007,0,1); c=np.where(r[...,None],cream*(.97+.05*m)[...,None]*(.68+.32*br)[...,None],c); h=np.where(r,.5+.45*br,h)
    out=~inside; tx,ty=xx-np.round(xx),yy-np.round(yy); p,r_=(tx+ty)/.268,(tx-ty)/.268; e=np.maximum(np.abs(p),np.abs(r_)); sq=e<1.; gr=out&~sq      # the 3 in squares, standing on a corner
    pt=np.array([((i+.5+q.uniform(-.30,.30))/2-1+(.25 if j%2 else 0),(j+.5+q.uniform(-.26,.26))/2.-1) for i in range(-1,5) for j in range(4)])*.70; D=np.full(p.shape,9.,'f4'); E=D.copy()
    for px,py in pt: d=np.hypot(p-px,r_-py).astype('f4'); E=np.where(d<D,D,np.minimum(E,d)); D=np.minimum(D,d)
    al=np.where(np.abs(p)>np.abs(r_),r_,p); bk=lambda n,o:np.clip((.5-np.abs((al*n+o)%1-.5))/n/.022,0,1); core=cream*(.96+.06*m)[...,None]*(.70+.30*np.clip((E-D)/.045,0,1))[...,None]; ringb=blue*(.94+.10*m)[...,None]*(.55+.45*bk(4.,.0)*np.clip(np.minimum(e-.66,.86-e)/.02,0,1))[...,None]; rim=cream*(.97+.05*m)[...,None]*(.68+.32*bk(4.5,.5)*np.clip(np.minimum(e-.86,1-e)/.02,0,1))[...,None]
    t=np.where((e<.66)[...,None],core,np.where((e<.86)[...,None],ringb,rim)); c=np.where((out&sq)[...,None],t,c); c=np.where(gr[...,None],lin('#A79F90')*(.95+.1*m)[...,None],c)
    save('sf_oct.jpg',half(c.astype('f4')))
if ON('harl'):   # private bathrooms: linoleum tiles in a "harlequin" pattern, cream and red (seen on the wreck, by one diver's memory; the drawing of the tile is a guess): squares on their corners, 8 in from point to point, each with a line of the other colour inside its frame. 4 x 4 ft
    S=2048; T=6; yy,xx=np.mgrid[:S,:S]/(S/T); a,b=xx+yy,xx-yy; ia,ib=np.floor(a+.5),np.floor(b+.5); u,v=np.abs(a-ia),np.abs(b-ib); e=np.maximum(u,v); k=((ia+ib)%2).astype(int); m=fbm(S,S,34,34,3,24); g=fbm(S,S,150,150,2,25); n=fbm(S,S,5,5,5,26)
    A,B=lin('#D9D1BD'),lin('#8E3B2E'); w=S/T/1.4142; ln=np.clip((.036-np.abs(e-.335))*w/1.2+.5,0,1); A_=A*(.92+.09*m+.06*g+.06*n)[...,None]; B_=B*(.86+.16*m+.14*g+.08*n)[...,None]; t=np.where(k==0,ln,1-ln); C=mix(A_,B_,t); j=np.clip(1-(.5-e)*w/1.6,0,1)+.6*np.clip(1-np.abs(np.abs(e-.335)-.036)*w/1.1,0,1); C*=(1-.32*np.clip(j,0,1))[...,None]; save('sf_harl.jpg',half(C.astype('f4')))
def tuft(I,cols,seed,S=1024,var=.10,ang=None):
    """a woven pile carpet: I holds a colour number for every tuft; each tuft gets its own small difference and a soft edge"""
    h,w=I.shape; q=np.random.default_rng(seed); a=cols[I].astype('f4')*(1+q.normal(0,var,(h,w,1)))*(1+q.normal(0,var*.25,(h,w,3))); a*=(1+.05*(np.arange(w)%2)-.025)[None,:,None]; k=cv2.resize(a.astype('f4'),(S,S),interpolation=cv2.INTER_LINEAR); n=fbm(S,S,6,6,4,seed+1); f=fbm(S,S,300,300,1,seed+2); return k*(.90+.16*n+.10*f)[...,None]
if ON('trel'):   # Titanic's own stateroom carpet, after the piece in Greenwich (ZBA3038): green wool, a paler green trellis of paired husks and clusters of five round flowers. 4 x 4 ft: 7 lozenges by 8
    W,Hh=72,64; mmx,mmy=174.2/W,152.4/Hh; ss=8; C=Clay(W*ss,Hh*ss,(1,1)); T=lambda P:np.asarray(P,float)*[ss/mmx,ss/mmy]
    for cx,cy in((0,0),(.5,.5)):
        o=np.array((cx*W*ss,cy*Hh*ss)); C.dome(*o,4.6*ss/mmx,1.,p=.2); [C.dome(o[0]+dx*ss/mmx,o[1]+dy*ss/mmy,2.4*ss/mmx,1.,p=.2) for dx,dy in((4.4,0),(-4.4,0),(0,4.4),(0,-4.4))]
        for sx in(1,-1):
            for sy in(1,-1):
                for P,w in((((7.5,6.0),(12.6,12.8),(19.5,18.6),(24.6,26.0),(22.4,35.4)),(4.0,4.4,3.9,4.4,1.6)),(((8.2,5.2),(17.4,10.6),(27.4,16.1),(37.2,18.8),(46.0,13.2)),(4.0,4.2,3.9,4.2,1.6))): C.curve(T(np.array(P)*[sx,sy])+o,np.array(w)*ss/mmx,1.,p=.2,step=4)
                C.line(T(np.array(((22.6,34.),(18.8,36.6)))*[sx,sy])+o,1.7*ss/mmx,1.,p=.2,step=4); C.line(T(np.array(((45.,13.8),(47.6,17.4)))*[sx,sy])+o,1.7*ss/mmx,1.,p=.2,step=4)
    for cx in(.25,.75):
        for cy in(.25,.75):
            for dx,dy in((0,0),(7.,8.),(-7.,8.),(7.,-8.),(-7.,-8.)):
                o=T((dx,dy))+(cx*W*ss,cy*Hh*ss); C.dome(*o,3.9*ss/mmx,1.,p=.2); [C.dome(o[0]+3.6*ss/mmx*math.cos(t),o[1]+3.6*ss/mmy*math.sin(t),1.7*ss/mmx,1.,p=.2) for t in np.arange(5)*2*np.pi/5-1.57]
    m=cv2.resize((C.H>.3).astype('f4'),(W,Hh),interpolation=cv2.INTER_AREA)>.5; I=np.tile(m.astype(int),(8,7)); save('sf_trel.jpg',tuft(I,np.array([lin('#42602C'),lin('#72894B')]),41)); save('sf_treln.jpg',tuft(I,np.array([[.36,.36,.36],[.70,.69,.65]]),42))     # and the same drawn neutral, to be coloured by tint
if ON('scroll'):   # the other stateroom carpets: a small all-over leaf scroll, tone on tone, drawn neutral and coloured on the page by tint. 4 x 4 ft, 4 repeats of 12 in
    W=128; ss=8; S=W*ss; C=Clay(S,S,(1,1)); D=Clay(S,S,(1,1)); u=S/12.
    for ox,oy,m in((0.4,0,False),(12.4,6,True)):   # a half drop, every other scroll turned the other way
        s=-1 if m else 1; o=np.array((ox,oy),float)*u; g=lambda P:np.asarray(P,float)*[s*u,u]+o
        C.curve(g([(0,3),(1.6,1.6),(3.4,2.0),(3.8,3.6),(2.7,4.4),(2.0,3.6),(2.6,3.0)]),[.10*u,.13*u,.16*u],1.,p=.2,step=5); C.curve(g([(1.2,1.8),(1.0,.4),(2.2,-.8),(3.4,-.3),(3.0,.6)]),[.10*u,.14*u,.13*u],1.,p=.2,step=5); C.curve(g([(3.5,2.2),(4.6,1.4),(5.6,1.9)]),[.12*u,.08*u],1.,p=.2,step=5)
        for x,y,a,l in((.6,2.5,-2.3,1.1),(1.9,1.5,.35,1.2),(3.9,2.9,1.5,1.2),(2.9,4.5,2.7,1.0),(1.3,.4,-1.4,1.1),(2.3,-.8,.2,1.0),(4.6,1.4,.5,1.1),(5.5,1.9,1.9,1.0),(3.2,3.9,-2.2,.7)):
            a=a*s; d=np.array((math.sin(a),-math.cos(a))); p=g([(x,y)])[0]; C.line([p,p+d*l*.45*u,p+d*l*u],[.10*u,.34*u,.05*u],1.,p=.2,step=5)
        p=g([(2.6,3.2)])[0]; [D.dome(p[0]+.42*u*math.cos(t),p[1]+.42*u*math.sin(t),.30*u,1.,p=.2) for t in np.arange(5)*2*np.pi/5]; p=g([(3.1,.3)])[0]; [D.dome(p[0]+.34*u*math.cos(t),p[1]+.34*u*math.sin(t),.25*u,1.,p=.2) for t in np.arange(5)*2*np.pi/5]
    dn=lambda q:cv2.resize((q.H>.3).astype('f4'),(W,W),interpolation=cv2.INTER_AREA)>.5; I=np.where(dn(D),2,dn(C).astype(int)); save('sf_scroll.jpg',tuft(np.tile(I,(4,4)),np.array([[.36,.36,.36],[.60,.60,.58],[.68,.67,.62]]),51))

if ON('pile'):   # plain cut pile, neutral, coloured on the page by tint: the plain dark carpet of the A Deck cabins (Shipbuilder Fig. 107). 4 x 4 ft, woven in strips 24 in wide here (27 in in life)
    S=1024; q=np.random.default_rng(61); a=cv2.resize((1+q.normal(0,.11,(352,352,1))*np.ones(3)).astype('f4'),(S,S),interpolation=cv2.INTER_LINEAR); n=fbm(S,S,5,5,5,62); d=fbm(S,S,3,22,3,63); x=np.arange(S)/S*2%1; seam=1-.10*np.clip(1-np.minimum(x,1-x)*S/2/1.6,0,1); save('sf_pile.jpg',(.50*a*(.86+.17*n+.12*d)[...,None]*seam[None,:,None]).astype('f4'))
if ON('glass'):   # cut glass lit from inside: a plain rim, rows of diamonds, flutes running down to the point. 8 diamonds wide; the top of the picture is the rim
    W,Hh=1024,1024; y,x=np.mgrid[:Hh,:W]; x=x/W*8; y=y/Hh; lo,hi=.13,.80; r=(y-lo)/(hi-lo)*7; a,b=x+r,x-r; ia,ib=np.floor(a),np.floor(b); p,q_=a-ia-.5,b-ib-.5; e=np.maximum(np.abs(p),np.abs(q_)); f=np.where(np.abs(p)>np.abs(q_),np.where(p>0,.98,.58),np.where(q_>0,.74,.88)); rnd=np.random.default_rng(65).uniform(-.12,.12,(64,64)); f=f+rnd[ia.astype(int)%16+16*0,(ib.astype(int)%16)]
    f=np.where(e<.17,1.05,f); f=f-.34*np.clip(1-(.5-e)/.055,0,1); fl=np.abs((x*1.5)%1-.5)*2; low=.50+.52*fl**.7-.25*np.clip(1-fl/.12,0,1); t=np.where(y<lo,.66+.20*np.sin(y/lo*3.1),np.where(y<hi,f,low)); for_=np.clip(1-np.abs(y-lo)/.010,0,1)+np.clip(1-np.abs(y-hi)/.010,0,1); t=t*(1-.35*np.clip(for_,0,1))*(.80+.28*np.exp(-((y-.42)/.27)**2)); t=cv2.GaussianBlur(t.astype('f4'),(0,0),1.1); c=np.stack([t**.92,t,t**1.10],-1); save('sf_glass.jpg',half(np.clip(c,0,1).astype('f4')))
if ON('pebble'):   # pebble-dash between the timbers of the private promenades: small rounded stones thrown on wet mortar, warm grey-buff. 2 x 2 ft
    S=1024; q=np.random.default_rng(71); C=Clay(S,S,(1,1)); T=np.zeros((S,S),'f4'); tone=np.zeros((S,S,3),'f4'); n=5200; xy=q.uniform(0,S,(n,2)); r=q.gamma(9,.62,n)+2.6
    pal=[lin(h) for h in('#C9BDA6','#B8AA90','#A6977E','#D3CABA','#9C8F7B','#BFAE8E')]
    for (x,y),k in zip(xy,r): C.dome(x,y,k,.45+.07*k,.5)
    I=np.zeros((S,S),int); D=np.full((S,S),9.,'f4')
    for i,((x,y),k) in enumerate(zip(xy,r)):
        for ox in(-S,0,S):
            for oy in(-S,0,S):
                a,b,c_,d=int(max(0,x+ox-k-1)),int(min(S,x+ox+k+2)),int(max(0,y+oy-k-1)),int(min(S,y+oy+k+2))
                if a>=b or c_>=d: continue
                Y,X=np.ogrid[c_:d,a:b]; e=((X-x-ox)**2+(Y-y-oy)**2)/(k*k); w=(1-e)*k>(1-np.minimum(D[c_:d,a:b],1))*6; w&=e<1; D[c_:d,a:b]=np.where(w,e,D[c_:d,a:b]); I[c_:d,a:b]=np.where(w,i+1,I[c_:d,a:b])
    cols=np.vstack([lin('#A59A86')[None],np.array([pal[j] for j in q.integers(0,6,n)])*q.uniform(.86,1.10,(n,1))]); H=C.H; ao=1-np.clip(1.5*(wblur(H,5)-H),0,.62); sh=1+.22*(np.roll(H,2,0)-np.roll(H,-2,0)); save('sf_pebble.jpg',(cols[I]*(ao*sh)[...,None]*1.02).astype('f4'))
# ---------------------------------------------------------------- mouldings: one atlas of running strips, 1 ft long, used white (sf_band), in wood (sf_bandw) and with one normal map
SB=170.  # working pixels to the inch along a strip
def prof(h,parts):
    """a plain moulding from its section: parts (height in, kind, relief in, relief at the end). returns relief in inches at 240 rows"""
    y=np.linspace(0,h,400); z=np.zeros(400); a=0
    for l,k,z0,z1 in parts:
        t=np.clip((y-a)/l,0,1); m=(y>=a)&(y<=a+l+1e-6)
        f=dict(flat=lambda:z0+0*t,bead=lambda:z0+(z1-z0)*np.sqrt(np.clip(1-(2*t-1)**2,0,1)),cove=lambda:z0+(z1-z0)*(1-np.sqrt(np.clip(1-t**2,0,1))),ovolo=lambda:z0+(z1-z0)*np.sqrt(np.clip(1-(1-t)**2,0,1)),ogee=lambda:z0+(z1-z0)*(3*t**2-2*t**3),slope=lambda:z0+(z1-z0)*t)[k](); z=np.where(m,f,z); a+=l
    return z
def run(h,f):   # a carved strip: f draws on clay, h inches high, 12 in long, wrapping round
    C=Clay(int(12*SB),int(h*SB),(1,0)); f(C,SB); return C.H
def egg(C,s):
    for i in range(8):
        x=(i+.5)*1.5*s; h=C.h/s
        C.line([(x-.52*s,.05*s),(x-.55*s,.45*s),(x-.36*s,(h-.28)*s),(x,(h-.10)*s),(x+.36*s,(h-.28)*s),(x+.55*s,.45*s),(x+.52*s,.05*s)],.085*s,.13,p=.5)
        for y,r in((.30,.36),(.42,.37),(.55,.345),(.68,.29),(.78,.22)): C.dome(x,y*s,r*s,.25*r/.37+.04,p=.55)
        C.line([(x+.75*s,.05*s),(x+.75*s,(h-.14)*s)],[.10*s,.07*s,.02*s],[.10,.14,.08])
def leaft(C,s):
    h=C.h/s
    for i in range(12):
        x=(i+.5)*s
        for m in(1,-1): C.line([(x+m*.04*s,.06*s),(x+m*.22*s,.32*s),(x+m*.27*s,.58*s),(x+m*.10*s,(h-.16)*s),(x,(h-.07)*s)],[.10*s,.15*s,.14*s,.08*s,.03*s],[.12,.16,.17,.13,.09])
        C.groove([(x,.05*s),(x,(h-.2)*s)],.035*s,.09); C.line([(x+.5*s,.04*s),(x+.5*s,(h-.12)*s)],[.09*s,.06*s,.02*s],[.11,.10,.05])
def pearl(C,s):
    for i in range(24): C.dome((i+.5)*.5*s,C.h/2,.205*s,.20)
def guil(C,s):
    h=C.h; x=np.linspace(0,12*s,1500)
    for k in(0,1):
        for z,w in((.13,.20),): C.line(np.c_[x,h/2+(h*.5-.24*s)*np.sin(np.pi*x/(1.5*s)+k*np.pi)],w*s,z,p=.35,step=2)
    for k in(0,1): C.groove(np.c_[x,h/2+(h*.5-.24*s)*np.sin(np.pi*x/(1.5*s)+k*np.pi)],.05*s,.07)
    for i in range(8): flower(C,((i+.5)*1.5*s,h/2),.40*s,.17,6)
def dent(C,s):
    X=(np.arange(C.w)/s)%1; m=(X>.17)&(X<.83); y=np.arange(C.h)/s; C.H[:]=np.where(m[None]&(y[:,None]<C.h/s-.12),.32,0.); C.H[:]=np.maximum(C.H,np.where(y[:,None]<.10,.32,0))
def anthem(C,s):
    h=C.h/s
    for i in range(2):
        o=np.array(((i*6+1.5)*s,(h-1.25)*s))      # palmette
        for a,l,w in((0,3.0,.30),(.38,2.75,.27),(-.38,2.75,.27),(.78,2.3,.25),(-.78,2.3,.25),(1.2,1.8,.22),(-1.2,1.8,.22)): d=np.array((math.sin(a),-math.cos(a))); n=np.array((math.cos(a),math.sin(a)))*np.sign(a); C.curve([o+d*.35*s,o+d*l*.6*s,o+d*l*s+n*.16*l*s],[.10*s,w*s,w*.85*s],[.14,.20,.24])
        C.dome(*(o+[0,.05*s]),.34*s,.26); p=np.array(((i*6+4.5)*s,(h-1.35)*s))   # lotus bud
        for a,l,w in((0,2.7,.40),(.5,2.35,.26),(-.5,2.35,.26),(.95,1.5,.20),(-.95,1.5,.20)): d=np.array((math.sin(a),-math.cos(a))); C.curve([p+d*.3*s,p+d*l*.55*s,p+d*l*s],[.10*s,w*s,.06*s],[.14,.22,.16])
        C.dome(*p,.28*s,.24)
        for q,m in((o,1),(p,1)):   # scrolls that tie them together
            for m in(1,-1): C.curve([q+[m*.25*s,.25*s],q+[m*1.0*s,.62*s],q+[m*1.75*s,.30*s],q+[m*1.70*s,-.30*s],q+[m*1.22*s,-.22*s],q+[m*1.32*s,.08*s]],[.10*s,.13*s,.12*s,.10*s,.08*s,.08*s],[.15,.17,.17,.16,.15,.18])
def ribbon(C,s):
    h=C.h; C.line([(0,h/2),(12*s,h/2)],.13*s,.10,step=3)
    for i in range(6):
        x=i*2*s; C.curve([(x-.1*s,h*.88),(x+.35*s,h*.5),(x+.95*s,h*.13),(x+1.3*s,h*.5),(x+2.1*s,h*.88)],[.05*s,.15*s,.10*s,.15*s,.05*s],[.10,.22,.16,.20,.10])
def laurel(C,s):
    h=C.h; C.line([(0,h/2),(12*s,h/2)],.07*s,.08,step=3)
    for i in range(12):
        x=i*s
        for m in(1,-1): C.line([(x,h/2),(x+.50*s,h/2+m*.26*s),(x+1.12*s,h/2+m*.40*s)],[.06*s,.21*s,.03*s],[.12,.20,.10])
        C.line([(x+.3*s,h/2),(x+.85*s,h/2),(x+1.4*s,h/2)],[.05*s,.18*s,.03*s],[.15,.25,.12]); C.dome(x+.42*s,h/2+.42*s*(1 if i%2 else -1),.11*s,.22)
# name: (rows on the page, height in inches, relief)
P2=[(.14,'flat',.03,0),(.14,'ovolo',.0,.16),(.05,'flat',.10,0),(.20,'bead',.06,.17),(.05,'flat',.03,0),(.20,'bead',.06,.17),(.05,'flat',.05,0),(.17,'slope',.10,0.)]
BANDS=[('flat',48,1.0,prof(1.,[(1.,'flat',.0,0)])),
 ('bead2',72,1.0,prof(1.0,P2)),
 ('ogee',84,1.4,prof(1.4,[(.12,'flat',.05,0),(.22,'bead',.05,.20),(.08,'flat',.06,0),(.62,'ogee',.10,.42),(.10,'flat',.44,0),(.26,'ovolo',.10,.36)][::1])),
 ('reed',108,4.4,prof(4.4,[(.35,'flat',.10,0),(.12,'flat',.0,0)]+[(.46,'bead',.02,.20),(.06,'flat',.0,0)]*6+[(.35,'cove',.05,.3),(.46,'flat',.32,0)])),
 ('step',80,2.2,prof(2.2,[(.10,'flat',.05,0),(.30,'ovolo',.05,.36),(.36,'flat',.38,0),(.10,'slope',.38,.2),(.12,'bead',.20,.30),(.40,'ogee',.22,.12),(.36,'flat',.12,0),(.14,'bead',.10,.22),(.32,'cove',.10,.0)])),
 ('egg',88,1.2,run(1.2,egg)),('leaf',80,1.1,run(1.1,leaft)),('pearl',42,.5,run(.5,pearl)),('guil',92,1.8,run(1.8,guil)),('dent',84,1.4,run(1.4,dent)),('anth',128,4.6,run(4.6,anthem)),('rib',50,.75,run(.75,ribbon)),('laur',56,1.2,run(1.2,laurel))] if ON('band') else []
def packband():
    import json
    S=1024; col=np.zeros((S,S),'f4'); N=np.zeros((S,S,3),'f4'); N[...,2]=1; col[:]=1; y=0; R={}
    for n,px,h,z in BANDS:
        z=np.repeat(z[:,None],64,1) if z.ndim==1 else z; z=z.astype('f4'); big=cv2.resize(z,(2*S,px*4),interpolation=cv2.INTER_AREA if z.shape[0]>px*4 else cv2.INTER_LINEAR); sx,sy=2*S/12.,px*4/h
        p=40; q=np.pad(big,((p,p),(p,p)),mode='wrap'); q[:p]=q[p]; q[-p:]=q[-p-1]; gx=(np.roll(q,-1,1)-np.roll(q,1,1))/2*sx; gy=(np.roll(q,-1,0)-np.roll(q,1,0))/2*sy; v=np.dstack([-gx,gy,np.ones_like(q)]); v/=np.linalg.norm(v,axis=2,keepdims=True)
        kk=1.55 if n in('egg','leaf','pearl','guil','anth','rib','laur') else 1.; ao=1-kk*np.clip(2.6*(cv2.GaussianBlur(q,(0,0),sigmaX=.10*sx,sigmaY=.10*sy)-q),0,.62/kk)-kk*np.clip(.9*(cv2.GaussianBlur(q,(0,0),sigmaX=.28*sx,sigmaY=.28*sy)-q),0,.30)+np.clip(.5*(q-cv2.GaussianBlur(q,(0,0),sigmaX=.12*sx,sigmaY=.12*sy)),0,.06)
        f=lambda a:cv2.resize(a[p:-p,p:-p],(S,px),interpolation=cv2.INTER_AREA); col[y:y+px]=f(ao.astype('f4')); N[y:y+px]=f(v.astype('f4')); R[n]=[round(1-(y+px-1)/S,5),round(1-(y+1)/S,5),h/12.]; y+=px+(1 if y+px<S else 0)
    print('band rows used',y); J=json.load(open('tex/sf_atlas.json')) if os.path.exists('tex/sf_atlas.json') else {}; J['band']=R; json.dump(J,open('tex/sf_atlas.json','w')); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite('tex/sf_band_n.png',((N*.5+.5)*255+.5).astype('u1')[:,:,::-1])
    save('sf_band.jpg',np.array((.80,.765,.685))*np.clip(col,.25,1.05)[...,None])
    g=fbm(S,S,150,3,4,61); g2=fbm(S,S,420,7,3,62); g3=fbm(S,S,22,2,3,63); w=np.array((.36,.215,.112))*(.62+.42*g+.28*g2+.24*g3)[...,None]*np.array([1,1,1]); save('sf_bandw.jpg',w*np.clip(col,.22,1.05)[...,None])
if ON('band'): packband()

# ---------------------------------------------------------------- carved and composition ornaments: one atlas with cut-out edges, white; coloured by tint for wood
OS=80.  # working pixels to the inch, twice the final 40 PK
ORN={}
def orn(name,w,h,rel=.34):
    def d(f): ORN[name]=(f,w,h,rel); return f
    return d
def G(C,m=False): return lambda x,y:np.array((C.w/2+(-x if m else x)*OS,C.h/2+y*OS))
def bow(C,g,x,y,k=1.,tails=True,z=.8):
    """ribbon bow"""
    s=OS*k
    for m in(1,-1):
        for P in([(0,0),(.55,-.62),(1.35,-.72),(1.55,-.18),(.85,.10),(0,0)],): C.curve([g(x+m*a*k,y+b*k) for a,b in P],[.10*s,.20*s,.24*s,.20*s,.15*s,.08*s],[z*.7,z*.95,z,z*.9,z*.75,z*.6])
        if tails: C.curve([g(x+m*a*k,y+b*k) for a,b in[(0,.05),(.45,.55),(.55,1.15),(1.05,1.55),(1.0,2.1)]],[.10*s,.17*s,.15*s,.19*s,.10*s],[z*.7,z*.9,z*.65,z*.85,z*.6])
    C.dome(*g(x,y),.24*s,z*1.05)
def husks(C,P,r0,r1,n,z=.85):
    """a string of bell husks along a path"""
    P=np.asarray(P,float); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    for i in range(n):
        t=(i+.1)/n*L[-1]; e=min(t+L[-1]/n*1.08,L[-1]); a=np.array([np.interp(t,L,P[:,0]),np.interp(t,L,P[:,1])]); b=np.array([np.interp(e,L,P[:,0]),np.interp(e,L,P[:,1])]); r=r0+(r1-r0)*i/max(n-1,1); d=b-a; N=np.array((-d[1],d[0]))/(np.hypot(*d)+1e-6)
        for m in(1,-1): C.line([a,a+d*.42+N*m*r*.55,b+N*m*r*1.0],[r*.24,r*.50,r*.12],[z*.7,z*.9,z*.6])
        C.line([a,a+d*.55,b+d*.06],[r*.26,r*.46,r*.10],[z*.8,z,z*.7]); C.dome(*a,r*.30,z)
@orn('rose',3,3)
def _(C):
    g=G(C); o=g(0,0)
    for i in range(4): leaf(C,o,i*math.pi/2+math.pi/4,1.42*OS,.46*OS,.62,3)
    for i in range(4): leaf(C,o,i*math.pi/2,1.12*OS,.46*OS,.86,3)
    flower(C,o,.46*OS,1.,6)
def full(C,o,a,l,w,z=1.,n=4,bend=0.,m=False):
    """a fleshy leaf: a rounded body under the lobes, for ornament that has to read from across a room"""
    s=-1 if m else 1; C.curve(at([(s*bend*l*t*t,-l*t) for t in(0,.25,.55,.85,.97)],o,a),[w*.30,w*.66,w*.70,w*.34,w*.08],[z*.55,z*.80,z*.82,z*.70,z*.5],k=5); leaf(C,o,a,l,w,z,n,bend,m)
@orn('chute',8,9,.32)
def _(C):   # the hanging ornament of the narrow panels of "Bedroom A" (Shipbuilder Fig. 99): a leafy crest, two scrolls that make a heart, sprigs at the sides, a tail of husks
    g=G(C)
    for m in(1,-1):
        k=m<0; q=lambda P:[g(m*x,y) for x,y in P]
        C.curve(q([(.20,-2.70),(1.0,-3.10),(1.95,-2.80),(2.32,-1.95),(1.95,-1.0),(1.15,.15),(.25,1.35)]),[.12*OS,.26*OS,.33*OS,.34*OS,.30*OS,.26*OS,.12*OS],[.7,.85,.95,.95,.9,.85,.7])      # the big scroll, running down into the V
        C.curve(q([(.12,-2.45),(.72,-2.25),(1.20,-1.55),(1.0,-.74),(.50,-.70),(.55,-1.15)]),[.10*OS,.18*OS,.19*OS,.18*OS,.15*OS,.20*OS],[.6,.7,.7,.7,.65,.85])                          # the small one inside
        full(C,g(m*2.05,-2.55),m*1.25,1.80*OS,.55*OS,.80,4,bend=-.30,m=k); full(C,g(m*2.15,-1.75),m*2.10,1.90*OS,.58*OS,.80,4,bend=.22,m=k); C.dome(*g(m*3.70,-3.15),.17*OS,.8)
        full(C,g(m*1.75,-.55),m*2.62,1.55*OS,.46*OS,.72,3,bend=.18,m=k); full(C,g(m*.18,-2.9),m*.90,1.45*OS,.50*OS,.85,4,bend=-.15,m=k)
    full(C,g(0,-2.65),0,1.7*OS,.62*OS,.98,4); flower(C,g(0,-2.30),.62*OS,1.05,6); full(C,g(0,-1.6),math.pi,1.8*OS,.48*OS,.78,3); C.dome(*g(0,1.35),.32*OS,1.)
    husks(C,[g(0,1.40),g(0,4.25)],.62*OS,.26*OS,5,.95)
    for m in(1,-1): full(C,g(m*.1,1.65),m*2.05,1.15*OS,.36*OS,.72,3,bend=-.2,m=m<0); full(C,g(m*.08,2.5),m*2.15,.85*OS,.27*OS,.66,3,bend=-.2,m=m<0)
@orn('sprig',7,7,.34)
def _(C):   # leaves over the two ends of a hollowed panel corner: the corner of the panel is .7 in from the top and the left, the hollow has 2.4 in radius
    for sw in(False,True):
        f=(lambda x,y:np.array((y*OS,x*OS))) if sw else(lambda x,y:np.array((x*OS,y*OS))); L=lambda x,y,a,l,w,z,n,b=0.: full(C,f(x,y),(math.pi*1.5-a if sw else a),l*OS,w*OS,z,n,bend=-b if sw else b)
        C.curve([f(*p) for p in((3.10,1.15),(2.62,1.22),(2.30,.90),(2.42,.52),(2.85,.46),(2.95,.80))],[.13*OS,.21*OS,.24*OS,.22*OS,.18*OS,.22*OS],[.7,.85,.95,.95,.85,1.0])
        L(2.95,.80,math.pi/2,2.6 if not sw else 3.5,.72,.98,5,.05); L(3.0,.85,math.pi/2-.62,1.5,.46,.82,3,.12); L(3.0,.85,math.pi/2+.60,1.5,.46,.82,3,-.12)
@orn('mid',5.6,2.2,.30)
def _(C):   # small flower with a leaf to each side, set on the thin lines of the panels over the doors
    g=G(C)
    for m in(1,-1): full(C,g(m*.25,0),m*math.pi/2,2.4*OS,.50*OS,.85,5,m=m<0); full(C,g(m*.2,-.1),m*.62,1.0*OS,.36*OS,.8,3,m=m<0); full(C,g(m*.2,.1),m*2.52,.9*OS,.34*OS,.75,3,m=m<0)
    full(C,g(0,-.1),0,.98*OS,.38*OS,.9,3); flower(C,g(0,0),.52*OS,1.05,5)
@orn('strap',1.7,12.8,.22)
def _(C):   # the band of the gilt passage straps (surviving piece from Olympic): crossed bell flowers and rings, linked
    g=G(C); [C.line([g(m*.74,-6.4),g(m*.74,6.4)],.085*OS,.55,p=.3) for m in(1,-1)]
    for i in range(4):
        y=-4.8+3.2*i
        for a in(0,math.pi): C.line([g(0,y),g(0,y+(-.30 if a==0 else .30)),g(0,y+(-.72 if a==0 else .72))],[.12*OS,.22*OS,.27*OS],[.8,.95,.85]); C.line([g(-.20,y+(-.80 if a==0 else .80)),g(.20,y+(-.80 if a==0 else .80))],.08*OS,.7)
        for m in(1,-1): C.line([g(0,y),g(m*.25,y),g(m*.48,y)],[.12*OS,.17*OS,.19*OS],[.8,.9,.8])
        C.dome(*g(0,y),.18*OS,1.05); t=np.linspace(0,2*np.pi,50)
        for c in(-1.28,1.28):
            if abs(y+c)<6.2: C.line([g(.30*math.cos(a),y+c+.42*math.sin(a)) for a in t],.125*OS,.85)
        if i<3: C.line([g(-.34,y+1.36),g(.34,y+1.84)],.11*OS,.8); C.line([g(.34,y+1.36),g(-.34,y+1.84)],.11*OS,.8)
@orn('foot',3.6,7.4,.42)
def _(C):   # its foot: an acanthus leaf hanging from four knuckles, in three tiers, with a point
    g=G(C); C.line([g(0,-3.1),g(0,3.3)],[.34*OS,.36*OS,.16*OS],[.8,.7,.5])
    for y,l,w,x in((1.35,2.2,.62,.35),(-.45,2.3,.72,.62),(-2.3,2.3,.76,.72)):
        for m in(1,-1): leaf(C,g(m*x*.6,y),m*(math.pi-.42),l*OS,w*OS,.92,4,bend=.16,m=m<0)
    leaf(C,g(0,-1.2),math.pi,4.5*OS,.62*OS,1.,6)
    for x in(-1.28,-.48,.48,1.28): C.line([g(x,-3.25),g(x*.96,-2.55),g(x*.80,-1.7)],[.30*OS,.24*OS,.10*OS],[1.02,.9,.6])
@orn('block',3.8,2.1,.40)
def _(C):   # the square block between them: two leaves curling away from the middle
    g=G(C)
    for m in(1,-1):
        k=m<0; q=lambda P:[g(m*x,y) for x,y in P]; C.curve(q([(.15,.78),(.75,.60),(1.32,.12),(1.40,-.42),(.98,-.62),(.70,-.28)]),[.16*OS,.27*OS,.29*OS,.24*OS,.20*OS,.24*OS],[.8,.95,1.,.95,.85,.95]); full(C,g(m*.9,.55),m*1.70,.95*OS,.42*OS,.8,3,m=k); full(C,g(m*.22,.75),m*.32,1.45*OS,.40*OS,.85,4,bend=.2,m=k); C.dome(*g(m*1.62,-.75),.16*OS,.7)
    C.dome(*g(0,.66),.30*OS,1.); C.line([g(0,.5),g(0,-.80)],[.22*OS,.13*OS],[.9,.7])
def packorn():
    import json
    S,SH=1024,512; J=json.load(open('tex/sf_atlas.json')) if os.path.exists('tex/sf_atlas.json') else {}; base=np.array((.80,.765,.685)); col=np.tile(base,(SH,S,1)).astype('f4'); al=np.zeros((SH,S),'f4'); N=np.zeros((SH,S,3),'f4'); N[...,2]=1; R={}
    it=[]; 
    for n,(f,w,h,rel) in ORN.items():
        C=Clay(int(w*OS),int(h*OS)); f(C); H=C.H*rel; turn=h>12; it.append((n,np.rot90(H) if turn else H,w,h,turn)); 
    FS=28*PK; sh=sorted(it,key=lambda t:-t[1].shape[0]); x=y=row=2; free=[]
    for n,H,w,h,turn in sh:
        a,b=int(round(H.shape[1]/OS*FS)),int(round(H.shape[0]/OS*FS))
        for k,(fx,fy,fw,fh) in enumerate(sorted(free,key=lambda r:r[2]*r[3])):
            if fw>=a+4 and fh>=b+4: free.remove((fx,fy,fw,fh)); px,py=fx,fy; free+=[r for r in((fx+a+4,fy,fw-a-4,b+4),(fx,fy+b+4,fw,fh-b-4)) if r[2]>30 and r[3]>30]; break
        else:
            if x+a+4>S: free.append((x,y,S-x,row)); x=2; y+=row; row=0
            if x==2: row=b+4
            px,py=x,y; free.append((x,y+b+4,a+4,row-b-4)) if row-b-4>30 else 0; x+=a+4
        if py+b>SH: print('NO ROOM',n,px,py,a,b); continue
        q=np.pad(H,24); gx=(np.roll(q,-1,1)-np.roll(q,1,1))/2*OS; gy=(np.roll(q,-1,0)-np.roll(q,1,0))/2*OS; q2=blur(q,1.); gx=(np.roll(q2,-1,1)-np.roll(q2,1,1))/2*OS; gy=(np.roll(q2,-1,0)-np.roll(q2,1,0))/2*OS; v=np.dstack([-gx,gy,np.ones_like(q)]); v/=np.linalg.norm(v,axis=2,keepdims=True)
        ao=1-np.clip(3.2*(blur(q,.07*OS)-q),0,.6)-np.clip(1.5*(blur(q,.2*OS)-q),0,.35)-.16*np.clip(1-q/(.45*q.max()),0,1); m=(q>.012).astype('f4'); f=lambda a_:cv2.resize(a_[24:-24,24:-24].astype('f4'),(a,b),interpolation=cv2.INTER_AREA); A=f(m); ao=np.where(m>0,ao,1.); k=np.clip(f(ao*m)/np.maximum(A,1e-3),.25,1.05); col[py:py+b,px:px+a]=np.where(A[...,None]>.02,base*k[...,None],base); al[py:py+b,px:px+a]=A; vv=np.stack([f(v[...,i]*m) for i in range(3)],-1); vv[...,2]+=1e-3; N[py:py+b,px:px+a]=np.where(A[...,None]>.02,vv/np.maximum(np.linalg.norm(vv,axis=2,keepdims=True),1e-3),N[py:py+b,px:px+a])
        R[n]=[round(px/S,5),round((px+a)/S,5),round(1-(py+b)/SH,5),round(1-py/SH,5),w/12.,h/12.,int(turn)]
    J['orn']=R; json.dump(J,open('tex/sf_atlas.json','w')); print('ornaments',len(R),'of',len(ORN),'down to',y+row)
    c=(np.clip(col,0,1)**(1/2.2)*255+.5).astype('u1')[:,:,::-1]; cv2.imwrite('tex/sf_orn.png',np.dstack([c,(np.clip(al,0,1)*255+.5).astype('u1')])); cv2.imwrite('tex/sf_orn_n.png',((N*.5+.5)*255+.5).astype('u1')[:,:,::-1])
PK=1.42
if ON('orn'): packorn()
# ---------------------------------------------------------------- figured veneer, quarter matched: the page is one panel, its figure mirrored left to right and top to bottom. Neutral brown, coloured by tint
