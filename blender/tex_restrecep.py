"""Textures for the reception room of the restaurant (B Deck, Titanic only). rr_* names, everything drawn here with cv2 and numpy.
Patterns follow the finished drawing photographed in March 1912 (National Maritime Museum G10671); it has no colours, so every colour is ours.
run from blender/: python tex_restrecep.py [rug border cush cord dark carve cane wood flute glass letters]"""
import math,sys,numpy as np,cv2
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
pi=math.pi; ONLY=sys.argv[1:]; want=lambda n:not ONLY or n in ONLY; rg=np.random.default_rng(10671); S=lambda *c:np.array([(v/255.)**2.2 for v in c],'f4'); g_=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s)
def png(n,h,k): nrm(n,h.astype('f4'),k)
def crom(p,n=10,closed=False):
    p=[np.array(q,float) for q in p]; p=[p[-1]]+p+[p[0],p[1]] if closed else [p[0]]+p+[p[-1]]; o=[]
    for i in range(1,len(p)-2):
        a,b,c,d=p[i-1:i+3]; o+=[.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for t in np.linspace(0,1,n,endpoint=False)]
    return np.array(o if closed else o+[p[-2]])
class Lab:   # a woven design as numbers of yarns, one cell a tuft, without soft edges. joins on all sides (wrap) or only along x
    def __init__(s,w,h,wrap=(1,1)): s.w,s.h=w,h; s.m=np.zeros((h,w),'u1'); s.o=[(i*w,j*h) for i in((-1,0,1) if wrap[0] else (0,)) for j in((-1,0,1) if wrap[1] else (0,))]
    def fill(s,P,c): [cv2.fillPoly(s.m,[np.int32(np.round((np.asarray(P,float)+o)*16))],c,8,4) for o in s.o]
    def line(s,P,c,t=1,closed=False): [cv2.polylines(s.m,[np.int32(np.round((np.asarray(P,float)+o)*16))],closed,c,t,8,4) for o in s.o]
    def dot(s,x,y,r,c): t=np.linspace(0,2*pi,18)[:-1]; s.fill(np.c_[x+np.cos(t)*r,y+np.sin(t)*r],c)
def at(P,x,y,a=0.,k=1.): c,s=math.cos(a),math.sin(a); P=np.asarray(P,float); return np.c_[x+k*(P[:,0]*c-P[:,1]*s),y+k*(P[:,0]*s+P[:,1]*c)]
def fan(n,R,tip=.22,dip=.16,lo=-2.25,hi=2.25,m=9,sharp=1.):   # serrated palmette, tip up (-y)
    o=[]
    for th in np.linspace(lo,hi,n*m+1): f=(th-lo)/(hi-lo)*n%1; e=abs(2*f-1)**sharp; r=R*(1-dip*e)*(1+tip*math.exp(-(th/.30)**2))*(1-.16*(abs(th)/hi)**3); o.append((r*math.sin(th),-r*math.cos(th)))
    return o+[(0,R*.42)]
def sickle(P,w,teeth=9,saw=.30,side=1):   # long curved leaf, saw edged on one side
    C=crom(P,14); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; t=np.linspace(0,1,len(C)); f=np.sin(pi*t**.72)**.85*w; z=1-saw*((t*teeth)%1); return np.r_[C+N*(f*side*z)[:,None],(C-N*(f*side*.72)[:,None])[::-1]],C
# yarns: 0 ground, 1 second ground, 2 pale outline, 3 fawn, 4 rose, 5 light rose, 6 sage, 7 dark sage, 8 darkest
YARN=[S(62,16,26),S(92,32,40),S(203,182,142),S(168,136,96),S(150,72,78),S(188,128,118),S(122,120,82),S(82,86,58),S(34,12,17)]
def palmette(L,x,y,a,k,A=(2,3,4,5,8,6)):
    out,f1,f2,f3,dk,lf=A; q=lambda P,c:L.fill(at(P,x,y,a,k),c)
    for s in(-1,1): q([(0,.34),(s*.30,.50),(s*.62,.40),(s*.80,.10),(s*.86,-.10),(s*.72,.02),(s*.52,.14),(s*.28,.16)],out); q([(s*.06,.33),(s*.31,.45),(s*.58,.35),(s*.74,.11),(s*.52,.19),(s*.28,.21)],lf)
    q(fan(11,1.,.20,.17),out); q(fan(11,.93,.20,.15),f1); q(fan(9,.70,.26,.14),out); q(fan(9,.645,.26,.12),f2); q(fan(7,.44,.30,.10),dk); q(fan(7,.385,.30,.08),f3)
    for th in np.linspace(-1.5,1.5,7): L.line(at([(.70*math.sin(th),-.70*math.cos(th)),(.86*math.sin(th),-.86*math.cos(th))],x,y,a,k),dk,1)
    for u,v in((0,-.30),(-.13,-.16),(.13,-.16),(0,-.02)): c=at([(u,v)],x,y,a,k)[0]; L.dot(*c,max(1.2,.055*k),dk)
def rosette(L,x,y,k,n=8,A=(2,5,4,8,3),a=0.):
    t=np.linspace(0,2*pi,n*10+1)[:-1]; f=lambda R,d:np.c_[x+k*R*(1-d*np.abs(np.sin(n*(t+a)/2))**1.4)*np.cos(t),y+k*R*(1-d*np.abs(np.sin(n*(t+a)/2))**1.4)*np.sin(t)]; L.fill(f(1.,.22),A[0]); L.fill(f(.88,.20),A[1]); L.fill(f(.62,.18),A[2]); L.dot(x,y,k*.34,A[3]); L.dot(x,y,k*.17,A[4])
def leafy(L,P,w,A=(2,6,7),teeth=9,side=1,vein=True): O,C=sickle(P,w,teeth,.30,side); L.fill(O,A[0]); O2,_=sickle(P,w-2.2,teeth,.24,side); L.fill(O2,A[1]); vein and L.line(C[4:-6],A[2],1)
def sprig(L,x,y,a,k,A=(2,6,3)):
    for d,r in((0,1.),(-.8,.72),(.8,.72)): t=np.linspace(0,pi,9); P=[(0,0)]+[(.26*r*math.sin(q),-r*(1-math.cos(q))/2-.02) for q in t]+[(-.26*r*math.sin(q),-r*(1-math.cos(q))/2-.02) for q in t[::-1]]; L.fill(at(P,x,y,a+d,k),A[0]); L.fill(at(np.array(P)*.76+(0,-.09*r),x,y,a+d,k),A[1])
def weave(L,px,n,seed,yarn=YARN,ks=.22,flat=False):
    """tufts from the design: each cell a small round head of yarn, no two dyed quite alike, with streaks along the weft"""
    m=L.m; h,w=m.shape; q=np.random.default_rng(seed); c=np.stack(yarn)[m]; c=c*(1+q.normal(0,.070,(h,w,1))+.05*(fbm(h,w,40,3,3,seed)-.5)[...,None]+.09*(fbm(h,w,4,4,3,seed+1)-.5)[...,None]).astype('f4'); C=np.repeat(np.repeat(c,px,0),px,1)
    y,x=np.mgrid[0:h*px,0:w*px]; u=((x+.5)/px%1-.5); v=((y+.5)/px%1-.5); t=np.clip(1-(u*u+v*v)*2.3,0,1); H=t.astype('f4')*(1+np.repeat(np.repeat(q.normal(0,.22,(h,w)),px,0),px,1)).astype('f4'); C*=(1-ks+ks*1.5*t)[...,None].astype('f4'); save(n+'.jpg',C); png(n+'_n.png',cv2.GaussianBlur(H,(0,0),.7),.9); return C
if want('rug'):   # field of the rug: one tile 3.905 ft across and 4.362 ft along, 512 x 512 tufts. half of the width of the field, five to its length
    L=Lab(512,512)
    def oval(cx,cy,rx,ry,a,t0,t1,n=30,k=1.): return at([(k*rx*math.cos(t)*(1+.07*math.cos(3*t+a)),k*ry*math.sin(t)*(1+.06*math.sin(2*t))) for t in np.linspace(t0,t1,n)],cx,cy,a)
    G=[(262,196,100,66,.35,2.2,5.6,1),(500,70,92,70,-.7,-.9,2.4,-1),(410,250,66,54,1.1,.2,3.4,1),(60,262,84,62,.9,3.5,6.9,-1),(250,430,96,64,-.35,.4,3.9,1),(96,452-512,70,52,.2,1.2,4.4,-1),(470,420,64,78,.5,3.3,6.6,1)]
    for cx,cy,rx,ry,a,t0,t1,s in G: L.fill(oval(cx,cy,rx,ry,a,0,2*pi,40),1)
    stems=[[(112,120),(170,112),(236,104),(300,70),(372,108)],[(112,120),(96,190),(150,236),(182,300),(118,360)],[(118,360),(190,372),(262,340),(330,330),(384,356)],[(384,356),(340,300),(330,230),(350,160),(372,108)],[(372,108),(440,140),(520,168),(580,150),(624,120)],[(384,356),(440,340),(500,330),(560,350),(630,360)],[(118,360),(150,430),(120,500),(90,560),(112,632)],[(384,356),(390,430),(350,500),(340,560),(372,620)]]
    for cx,cy,rx,ry,a,t0,t1,s in G: P=oval(cx,cy,rx,ry,a,t1-.1,t0+2*pi+.1); L.line(P,2,5); L.line(P,7,2)
    for P in stems: C=crom(P,12); L.line(C,2,5); L.line(C,7,2)
    for i,(cx,cy,rx,ry,a,t0,t1,s) in enumerate(G): P=[tuple(q) for q in oval(cx,cy,rx,ry,a,t0,t1,7)]; c=np.array((cx,cy)); P[0]=tuple(c+(np.array(P[0])-c)*1.22); P[-1]=tuple(c+(np.array(P[-1])-c)*1.30); leafy(L,P,25-3*(i%3),(2,6,7) if i%2==0 else (2,3,4),11,1)
    for P,w,s in(([(300,20),(330,6),(356,18),(362,44)],10,1),([(196,250),(226,284),(272,292),(306,276)],12,-1),([(20,60),(44,34),(80,36),(100,58)],11,1),([(430,470),(462,496),(500,494),(522,468)],12,-1),([(316,400),(330,430),(322,466),(296,486)],11,-1),([(24,360),(4,392),(8,430),(34,446)],11,1),([(454,190),(474,214),(504,216),(526,196)],10,-1),([(170,40),(190,16),(222,14),(244,34)],10,1)): leafy(L,P,w,(2,3,7) if s>0 else (2,6,7),7,s)
    palmette(L,112,116,.35,82); palmette(L,384,360,pi+.45,78,(2,4,3,5,8,6)); palmette(L,372,104,-.6,56,(2,3,5,4,8,7)); palmette(L,116,362,2.6,54,(2,5,4,3,8,6))
    for x,y,k,n in((262,196,27,8),(500,70,26,8),(410,246,20,7),(58,262,23,7),(252,432,26,8),(470,424,22,7),(96,-62,19,7),(236,104,14,6),(182,300,14,6),(330,326,13,6),(336,226,12,6),(500,332,14,6),(500,164,13,6),(140,470,13,6),(376,450,12,6)): rosette(L,x,y,k,n,(2,5,4,8,3) if k>16 else (2,3,4,8,2))
    for x,y,a,k in((300,140,.5,25),(196,420,-2.2,22),(452,150,2.4,22),(14,330,-.6,20),(292,262,3.0,22),(36,120,1.6,22),(420,418,.3,20),(238,346,2.0,20),(160,186,-1.2,22),(440,300,.8,22),(560-512,500,2.8,22),(320,470,-.4,20),(210,60,.2,20),(434,24,1.2,20)): sprig(L,x,y,a,k,(2,6,3) if k>21 else (2,4,5))
    weave(L,4,'rr_rug',1)
if want('border'):   # edge of the rug: 1.75 ft wide and 1.75 ft along, 256 tufts each way. outer plain band, light line, flowers, light line, dotted guard next to the field. row 0 is the field's side
    L=Lab(256,256,(1,0)); f=256/1.75; L.m[:]=0; Y=lambda v:256-v*f   # v feet from the outer edge
    r=lambda a,b,c:L.fill([(-300,Y(a)),(600,Y(a)),(600,Y(b)),(-300,Y(b))],c); r(.90,.955,2); r(.955,1.55,3); r(1.55,1.585,2); r(1.585,1.715,2); r(1.715,1.75,8)
    c=Y(1.2525); L.line([(x,c+8*math.sin(x/256*4*pi)) for x in range(-10,270,4)],7,2)
    rosette(L,0,c,33,8,(2,5,4,8,3)); rosette(L,128,c,26,7,(2,4,5,8,2)); t=np.linspace(0,2*pi,24)[:-1]
    for x in(64,192): L.fill(np.c_[x+25*np.cos(t),c+15*np.sin(t)],2); L.fill(np.c_[x+22*np.cos(t),c+12*np.sin(t)],6 if x==64 else 7); L.line([(x-15,c),(x+15,c)],2,1)
    for x,s in((34,1),(94,-1),(162,1),(222,-1)): sprig(L,x,c+s*16,.5*pi*(1 if s>0 else -1)+(0 if s>0 else 0),15,(2,7,6)); sprig(L,x+4,c-s*20,-.4*pi*(1 if s>0 else -1),13,(2,4,5))
    for i in range(16): x=8+i*16; L.fill([(x-5,Y(1.62)),(x+4,Y(1.625)),(x+5,Y(1.67)),(x-3,Y(1.68))],8 if i%2 else 4)
    L.m[int(Y(.88)):]=np.where(L.m[int(Y(.88)):]==0,9,L.m[int(Y(.88)):]); weave(L,4,'rr_rugb',5,YARN+[S(74,21,31)])
if want('cush'):   # loose seat pads: carmine silk with ornament cut out in a darker silk and edged with cord, traced from the near chair of the drawing. upper half the sofa (5.2 x 2.05 ft), lower left the armchair (2.1 x 2.1 ft), lower right plain silk
    N=2048; K=500; C=np.zeros((N,N,3),'f4'); H=np.zeros((N,N),'f4'); base,dark,cordc,inner=S(120,15,42),S(50,8,22),S(152,58,68),S(134,22,49)
    ribs=lambda h,w,k:(.5+.5*np.sin(np.arange(h)[:,None]*2*pi/k+.6*fbm(h,w,3,8,3,7)*6)); sl=np.clip((fbm(N,N,300,5,3,3)-.62)*3,0,1); C[:]=base; C*=(.92+.12*ribs(N,N,5)*1.+.12*sl)[...,None]; H+=.18*ribs(N,N,5)+.25*sl
    CH=[(.879,.665),(.61,.746),(.316,.79),(0,.805),(-.316,.79),(-.61,.746),(-.879,.665),(-.912,.432),(-.898,-.063),(-.825,-.397),(-.645,-.673),(-.344,-.806),(0,-.825),(.344,-.806),(.645,-.673),(.825,-.397),(.898,-.063),(.912,.432)]; SW=1.482   # outline of the pad as modelled; the sofa is the same with SW more on each side
    def layer(x0,y0,w,h,fx,fy,sofa):
        W_,H_=int(fx*K),int(fy*K); T=lambda P:np.int32([[((x+fx/2)*K*8,(y+fy/2)*K*8) for x,y in P]]); A=np.zeros((H_,W_),'u1'); V=A.copy(); m=A.copy(); sh=lambda x:x+(SW if x>0 else -SW if x<0 else 0) if sofa else x
        cv2.fillPoly(m,T(crom([(sh(x),y) for x,y in CH if not(sofa and x==0)],8,True)),255,cv2.LINE_AA,3); D=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K; yy,xx=np.mgrid[0:H_,0:W_].astype('f4'); X=(xx/K-fx/2); Y=yy/K-fy/2; ax=np.abs(X)-(SW if sofa else 0)
        rnd=lambda o,r:np.abs(cv2.distanceTransform((D<=o+r).astype('u1'),cv2.DIST_L2,cv2.DIST_MASK_PRECISE)/K-r); wide=.021+.010*np.clip((ax-.40)/.2,0,1)*np.clip((Y-.20)/.2,0,1); line=lambda P,t:cv2.polylines(A,T(P),False,255,max(1,int(t*K)),cv2.LINE_AA,3); fill=lambda P,q=A:cv2.fillPoly(q,T(P),255,cv2.LINE_AA,3)
        band=np.clip((wide-rnd(.185,.24))*K*.8+.5,0,1); thin=np.clip((.0085-rnd(.262,.20))*K*.8+.5,0,1)*np.clip((.13-Y)*40+.5,0,1)
        def bush(x,y,k=1.):   # tuft of slender leaves that rises from the front line
            for rnk,n,hi,q in((0,11,1.02,1.),(1,6,.82,.60)):
                for t in np.linspace(-hi,hi,n):
                    L=float(np.interp(abs(t),(0,.5,.9,1.2),(.43,.355,.250,.185)))*k*q; w=.0245*k*(1.15 if rnk else 1.); P=[(w*((u/.72)**.85 if u<.72 else math.sqrt(max(0,1-((u-.72)/.28)**2))),u) for u in(.02,.15,.3,.45,.6,.72,.8,.87,.93,.97,.99,1.)]; bend=.10*t*k; ca,sa=math.sin(t),-math.cos(t); O=lambda u,d:(x+ca*u*L+(-sa)*d+bend*u*u*.6,y+sa*u*L+ca*d+abs(bend)*u*u*.35); fill([O(u,d) for d,u in P]+[O(u,-d) for d,u in P[::-1]]); cv2.polylines(V,T([O(.12,0),O(.5,0),O(.86,0)]),False,255,max(1,int(.0055*K)),cv2.LINE_AA,3)
            fill(at([(-.075,0),(-.05,-.055),(0,-.075),(.05,-.055),(.075,0),(.04,.02),(-.04,.02)],x,y,0,k))
        key=[(.402,.508),(.238,.515),(.247,.312),(.394,.303),(.382,.432),(.284,.440)]
        for q in(-1,1):
            o=(lambda P,q=q:[(q*(x+SW),y) for x,y in P]) if sofa else (lambda P,q=q:[(q*x,y) for x,y in P]); v=crom([(.640,.505),(.585,.548),(.510,.575),(.448,.545),(.425,.470),(.458,.402),(.522,.398),(.550,.442),(.517,.477)],10)
            for i,(p0,p1) in enumerate(zip(v,v[1:])): line(o([p0,p1]),.046-.022*i/len(v))
            fill(o([(.508+.030*math.cos(t),.470+.030*math.sin(t)) for t in np.linspace(0,2*pi,20)])); line(o(list(crom([(.648,.13),(.640,.235),(.590,.318),(.520,.318),(.452,.300),(.408,.345),(.392,.430),(.395,.508)],10))+key[1:]),.0165)
            if sofa: line([(q*x*1.05,y+.055) for x,y in [(.402,.575),(.402,.508)]+key[1:]],.0165)
        bush(0,.628 if not sofa else .662,1. if not sofa else 1.08); a=np.maximum(np.maximum(A.astype('f4')/255,band),thin); I=np.clip((D-.20)*30,0,1); rs_=lambda q:cv2.resize(q.astype('f4'),(w,h),interpolation=cv2.INTER_AREA); a,i,v=rs_(a),rs_(I),rs_(V.astype('f4')/255)
        s=np.s_[y0:y0+h,x0:x0+w]; e=np.clip(g_(a,1.7)*(1-g_(a,1.7))*4.4-.60,0,1)*(1-a); st=.5+.5*np.sin((np.arange(w)[None,:]+np.arange(h)[:,None]*.6)*2*pi/4.2); c=C[s]; c=c*(1-.55*i[...,None])+(inner*(.93+.12*ribs(h,w,5))[...,None])*.55*i[...,None]; c=c*(1-a[...,None])+dark*(.84+.30*st)[...,None]*a[...,None]; c=c*(1-.75*e[...,None])+cordc*.75*e[...,None]; c=c*(1-.55*(v*a)[...,None])+cordc*.55*(v*a)[...,None]; C[s]=c; H[s]+=.9*g_(a,1.1)*(1+.12*st)+.8*e-.35*v*a
    layer(0,1024,1024,1024,2.1,2.1,False); layer(0,0,2048,1024,5.2,2.05,True); C*=(1+.05*(fbm(N,N,5,5,3,9)-.5))[...,None]; save('rr_cush.jpg',C); png('rr_cush_n.png',g_(H,.7),1.1)
if want('cord'):   # twisted cord round the pads, one turn
    N=64; y,x=np.mgrid[0:N,0:N]/N; png('rr_cord_n.png',np.tile(np.sqrt(np.abs(np.sin((x+y*.9)*pi*2))),(1,1)),5.)
if want('dark'):   # dark polished table top: fine figure, almost black
    h,w=512,1024; b=fbm(h,w,5,1.2,4,71); wv=np.arange(h)[:,None]/h*17+5*b+1.4*fbm(h,w,3,2,3,73); r_=.5+.5*np.sin(wv*2*pi); fine=fbm(h,w,190,6,3,75); save('rr_dark.jpg',S(62,30,20)*(1-(.50*r_**2*(.4+.8*b))[...,None])*(.80+.40*fine)[...,None])
if want('carve'):   # carved and painted mouldings, 2048 px long. rows from the top: ribbon and leaf (.17 ft high, 1.36 ft long), acanthus cove (.26 ft, 1.387 ft), leaf and dart (.13 ft, 2.08 ft), pearls (.065 ft, 1.04 ft), plain
    W,Hh=2048,1024; H=np.zeros((Hh,W),'f4'); x=np.arange(W)[None,:].astype('f4'); up=lambda e,k:np.clip(e*k,0,1)
    def row(y0,h): return (np.arange(h)[:,None].astype('f4')+.5)/h   # 0 top, 1 foot
    # the frame of the wall panels: two fillets, a small moulding cut into upright leaves (.085 ft from one to the next), two fillets
    h=256; v=row(0,h); fl=lambda c,w,k=3:up(1-np.abs(v-c)/w,k); p=128.; s=((x/p)%1-.5)*2; t=np.clip((v-.20)/.44,0,1); w=.86*np.sqrt(np.clip(1-((t-.40)/.66)**2,0,1)); e=np.abs(s)/(w+1e-3); inn=((v>.20)&(v<.64)).astype('f4'); lf=np.clip(1-e**2.4,0,1)**.6*(1-.34*np.exp(-(s/.09)**2))*(1-.18*np.abs(np.sin((t*2.2+np.abs(s)*.8)*pi))); s2=((x/p+.5)%1-.5)*2; dt=np.clip(1-np.abs(s2)/(.16*t+.02),0,1)*.45; cy=.30+.45*np.sin(np.clip(t,0,1)*pi*.5)
    H[:h]=np.maximum(np.maximum(lf*cy*1.15,dt*cy)*inn,np.maximum.reduce([.80*fl(.05,.05),.62*fl(.145,.040),.66*fl(.70,.05),.46*fl(.80,.035),.28*fl(.93,.09)])*np.ones_like(x))
    # cornice: a round member wrapped in long leaves that run outwards from a flower and meet the next pair tip to tip. 2048 px = 1.6 ft
    h=384; v=row(0,h); q=np.abs((x/2048.)%1-.5)*2; q=1-q; r_=(v-.5)/.41; reed=np.sqrt(np.clip(1-r_**2,0,1)); u_=np.abs(r_); wob=.10*np.sin(q*4*pi); r2=r_-wob*(1-u_); n=8.; ph=q*n-1.45*np.abs(r2)**.80; rd=np.abs(np.sin(pi*ph))**.55; lobe=(.42+.58*rd)*(1-.20*(.5+.5*np.cos(ph*6*pi))*np.clip(u_*1.6,0,1)); vein=np.exp(-(r2/.075)**2); scal=np.clip((1.02-.16*(1-rd)-u_)*9,0,1); ends=np.clip((1.0-q)*16,.25,1)
    H[256:256+h]=reed*(.40+.60*lobe*ends-.28*vein)*scal+.10*reed; d=np.sqrt((((x/2048.)%1-.0+.5)%1-.5)**2*(1.6/.30)**2+(v-.5)**2); th=np.arctan2(v-.5,(((x/2048.)%1+.5)%1-.5)*(1.6/.30)); fr=.37*(.78+.22*np.abs(np.cos(3*th))**.7); fw=np.clip(1-(d/fr)**2,0,1)**.5*(.66+.34*np.abs(np.cos(3*th))**.6)+.35*np.clip(1-(d/.09)**2,0,1); H[256:256+h]=np.where(d<fr,.55+.55*fw,H[256:256+h]); H[256:256+h]=np.maximum(H[256:256+h],up(np.maximum(1-v/.045,1-(1-v)/.045),2)*.62*np.ones_like(x))
    # foot of the panels: a ribbon wound slantwise round a reed
    h=128; v=row(0,h); reed=np.sqrt(np.clip(1-((v-.48)/.36)**2,0,1)); p=170.6667; s=((x+(v-.48)*h*1.1)/p)%1; lf=np.clip(1-(np.abs(s-.36)/.27)**1.7,0,1); rib=np.clip(1-np.abs(s-.84)/.12,0,1)**.35; H[640:768]=np.maximum(.24*reed+.62*lf*reed-.16*np.exp(-((s-.36)/.035)**2)*lf+.42*rib*reed,np.maximum(.70*up(1-np.abs(v-.05)/.06,3),.6*up(1-np.abs(v-.95)/.06,3))*np.ones_like(x))
    h=128; v=row(0,h); p=128.; s=((x/p)%1-.5)*2; H[768:896]=np.clip(1-(s/.86)**2-((v-.5)*2/.92)**2,0,1)**.5
    H=g_(H,1.4); ao=np.clip(1-(g_(H,14)-H)*1.35,.34,1.05)*np.clip(1-(g_(H,4)-H)*1.3,.5,1.04); ao[896:]=1; wh=np.array((.82,.80,.75),'f4'); C=wh[None,None]*ao[...,None]**np.array((1.,1.03,1.12),'f4'); save('rr_carve.jpg',C); png('rr_carve_n.png',H,7.)
if want('cane'):   # chair caning in the usual six ways: pairs of upright and level strands and two slanting ones round eight cornered holes, 5/8 in from hole to hole. 8 x 8 holes = .4167 ft
    N=1024; p=N/8; Z=np.zeros((N,N),'f4'); A=np.zeros((N,N),'f4'); T_=np.zeros((N,N),'f4'); y,x=np.mgrid[0:N,0:N].astype('f4')
    def strand(d,along,w,z,seed):   # d distance from the middle of the strand, flat ribbon with a round edge that dips where it goes under
        m=np.clip((w-np.abs(d))*1.2,0,1); hh=(np.sqrt(np.clip(1-(d/w)**2,0,1))*.35+z+.30*np.sin(along*2*pi/p)); return m,hh,.90+.16*np.sin(along*2*pi/(p*4)+seed*1.7)+.05*np.sin(d*1.9+seed)
    dd=lambda u:(u+p/2)%p-p/2
    for (u,al,w,z,k) in((dd(x+y-p/2),(x-y)/2,p*.086*1.414,.0,1),(dd(x-y-p/2),(x+y)/2,p*.086*1.414,.25,2)): m,hh,t=strand(u,al,w,z,k); q=(m>0)&(hh>Z-.0); A=np.maximum(A,m); T_=np.where(q&(m>.3),t,T_); Z=np.where(q,np.maximum(Z,hh*m),Z)
    for off,z,k in((-.085,.75,3),(.085,.80,4)):
        for hv in(0,1): u=dd((x if hv else y)-p/2-off*p*1.35); al=y if hv else x; m,hh,t=strand(u,al+(p/2 if hv else 0),p*.070,z,k+hv); q=hh>Z; A=np.maximum(A,m); T_=np.where(q&(m>.3),t,T_); Z=np.where(q&(m>.05),np.maximum(Z,hh*m),Z)
    col=S(226,198,148)[None,None]*(T_[...,None]**np.array((1,1.15,1.5),'f4'))*(.60+.40*np.clip(Z/1.15,0,1))[...,None]*(.94+.12*fbm(N,N,6,60,3,5))[...,None]; a=np.clip(A,0,1); f_=cv2.inpaint((np.clip(col,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],(a<.35).astype('u1'),3,cv2.INPAINT_TELEA)
    f_=np.where((a<.12)[...,None],np.array((112,134,150),'u1'),f_).astype('u1')   # the holes carry a dim tone: from afar, where the page can no longer cut them out, the cane shows as a mixture of straw and shade
    q=np.dstack([f_,(a*255).astype('u1')]); cv2.imwrite('tex/rr_cane.png',cv2.resize(q,(512,512),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_PNG_COMPRESSION,9]); png('rr_cane_n.png',cv2.resize(g_(Z,1.5),(512,512),interpolation=cv2.INTER_AREA),2.2); print('cane cover',a.mean())
if want('wood'):   # light French walnut, waxed: grain along x, 4 x 2 ft
    h,w=1024,2048; b=fbm(h,w,7,1.2,4,31); wv=np.arange(h)[:,None]/h*34+5.5*b+2.2*fbm(h,w,3,2,3,33); ring_=.5+.5*np.sin(wv*2*pi); fine=fbm(h,w,260,6,3,35); pore=np.clip((fbm(h,w,420,26,2,37)-.66)*4.5,0,1); c=S(184,148,106)*(1-(.36*ring_**2.2*(.5+.8*b))[...,None])*(.86+.26*fine)[...,None]; c=c*(1-.42*pore[...,None])*np.array((1,.985,.96),'f4'); save('rr_wood.jpg',c)
if want('flute'):   # one flute of a turned leg, joins sideways: hollow with a narrow fillet
    N=128; u=(np.arange(N)+.5)/N; hol=np.sqrt(np.clip(1-((u-.5)/.40)**2,0,1)); H=np.repeat((1-hol)[None,:].astype('f4'),N,0); c=S(190,152,108)*(.40+.62*H)[...,None]; save('rr_flute.jpg',c); png('rr_flute_n.png',g_(H,1.),14.)

if want('glass'):   # cut glass bowl of the ceiling lamps, unrolled: rim at the top, once round = six fields of slanting net between notched ribs, gadroons round the foot
    w,h=1536,512; y,x=np.mgrid[0:h,0:w].astype('f4'); u=x/w*6; v=y/h; f=(u%1); a=x/w*30; k=v*8.2+1.0*v*v; n1=np.abs(((a+k)%1)-.5)*2; n2=np.abs(((a-k)%1)-.5)*2; net=np.minimum(1-n1,1-n2); cut=np.clip(1-net/.13,0,1); pil=np.clip(net/.9,0,1); H=.5*pil-.5*cut
    d=np.minimum(f,1-f); rb=d<.050; H=np.where(rb,.35+.35*np.abs(np.sin(v*46*pi/2))*np.clip(1-d/.05,0,1)**.5,H); H=np.where((d>=.050)&(d<.068),-.45,H); g=v>.70; gd=np.abs(np.sin(x/w*36*pi)); H=np.where(g,.75*gd**.6-.35,H); H=np.where(np.abs(v-.70)<.012,-.4,H); H=g_(H,1.3)
    L_=(.60+.60*np.clip(H+.1,-.6,1))*(1.06-.22*v)*(.95+.10*fbm(h,w,12,18,3,3)); c=S(255,236,200)[None,None]*np.clip(L_,0,1.12)[...,None]**np.array((1,1.10,1.35),'f4'); save('rr_glass.jpg',c); png('rr_glass_n.png',H,3.5)
if want('letters'):   # outlines of the capitals on the shaft: Goudy Bookletter 1911, a free copy of a face of 1911, traced into short straight edges. unit: height of a capital
    import json; from PIL import Image,ImageDraw,ImageFont
    F=ImageFont.truetype('../web_next/node_modules/@fontsource/goudy-bookletter-1911/files/goudy-bookletter-1911-latin-400-normal.woff',1400); a,b,c,d=F.getbbox('E',anchor='ls'); H=-b; O={}
    for ch in 'BDECK':
        im=Image.new('L',(1500,1500),0); ImageDraw.Draw(im).text((100,1200),ch,font=F,fill=255,anchor='ls'); L,T=cv2.findContours((np.array(im)>127).astype('u1'),cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); P=[]; x0=min(l[:,0,0].min() for l in L); x1=max(l[:,0,0].max() for l in L)
        ar=lambda p:sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))
        def run(l,sg): p=[[round(float(x-x0)/H,4),round(float(1200-y)/H,4)] for x,y in cv2.approxPolyDP(l,5.,True)[:,0]]; return p if ar(p)*sg>0 else p[::-1]
        for i,l in enumerate(L):
            if T[0][i][3]<0: P.append([run(l,1)]+[run(L[j],-1) for j in range(len(L)) if T[0][j][3]==i])
        O[ch]=dict(w=round(float(x1-x0)/H,4),p=P); print(ch,O[ch]['w'],[[len(l) for l in g] for g in P])
    json.dump(O,open('tex/rr_letters.json','w'),separators=(',',':'))
