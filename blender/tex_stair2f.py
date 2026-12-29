"""Surfaces of the second class staircases (stair2f, stair2a). Every picture is drawn here; nothing is copied from a photograph.
  s2_oak.jpg     quarter-sawn oak, waxed to a mid golden brown (about #9C7448, a guess in shade): 4 x 2 ft, grain along the width
  s2_cret.jpg    small patterned cover of the wicker chairs, 1 x 1 ft. The figure follows Bedford Lemere's photograph G10776, the colours are a guess
  s2_tread.jpg   dark covering of the steps, 2 x 2 ft
  s2_door.jpg    obscured glass in the upper half of the smoking room door, 1.72 x 2.83 ft, measured in the same photograph
  s2_grl.png     the metal grille in front of it with its relief (s2_grl_n.png). Bright metal: Robert Welch's photograph H1502, taken from inside the smoking room. That it is brass is a guess
  s2_sign.jpg    the white box signs with black letters
  s2_pic.jpg     the lit picture on E Deck (a guess)"""
import numpy as np, cv2, os, math, json, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; rng=np.random.default_rng(1912)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def noise(h,w,sy,sx,seed,wrap=True):
    """smooth noise that joins at the edges, sy and sx the size of its waves in pixels"""
    r=np.random.default_rng(seed); ny,nx=max(2,round(h/sy)),max(2,round(w/sx)); a=r.standard_normal((ny,nx)).astype('f4'); a=np.pad(a,((3,3),(3,3)),mode='wrap'); fy,fx=h/ny,w/nx
    b=cv2.resize(a,(round((nx+6)*fx),round((ny+6)*fy)),interpolation=cv2.INTER_CUBIC); y0,x0=round(3*fy),round(3*fx); b=b[y0:y0+h,x0:x0+w]; return (b-b.mean())/(b.std()+1e-6)
def save(n,a,q=93):
    a=np.clip(a,0,255); cv2.imwrite(T+n,a.astype('u1')[...,::-1],[1,q]); c=a.reshape(-1,3).mean(0)/255; AV[n]=[round(float(v),4) for v in np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)]
AV={}
def oak(W=2048,H=1024):
    px=W/4.   # pixels to the foot
    Y,X=np.mgrid[0:H,0:W].astype('f4')
    warp=noise(H,W,160,1500,1)*9+noise(H,W,60,700,2)*2.2                      # the grain wanders a little along the board
    v=(Y+warp)%H
    ringp=np.cumsum(np.abs(.55+.45*np.interp(np.arange(H),np.linspace(0,H,60),np.random.default_rng(3).random(60)))); ringp*=round(ringp[-1]/9.5)/ringp[-1]   # growth rings, about a quarter of an inch apart, closer and wider by turns
    ph=np.interp(v.ravel(),np.arange(H+1),np.r_[0,ringp]).reshape(H,W); saw=ph%1.; ring_=np.where(saw<.72,saw/.72,(1-saw)/.28)             # slow rise, quick fall
    k=noise(H,W,14,900,4); f1=noise(H,W,2.2,260,5); f2=noise(H,W,1.3,60,6); broad=noise(H,W,230,1900,7)
    L=1.+.050*(ring_-.5)*(1+.4*k)+.030*k+.030*f1+.018*f2+.045*broad
    # open pores: short dark strokes, thickest on the early wood of every ring
    big=np.zeros((H,W),'f4'); r=np.random.default_rng(8); n=30000; xs=r.integers(0,W,n); ys=r.integers(0,H,n); keep=(saw[ys,xs]>.66)|(r.random(n)<.22); ls=r.gamma(2.2,9,n)+5
    for x,y,l,d in zip(xs[keep],ys[keep],ls[keep],r.uniform(.35,1.,n)[keep]):
        for ox in(0,-W): cv2.line(big,(int(x+ox),int(y)),(int(x+ox+l),int(y+r.integers(-1,2)*(l>26))),float(d),1,cv2.LINE_AA)
    L-=.20*cv2.GaussianBlur(big,(3,1),.6)
    # the ray figure of quarter-sawn wood: pale silky ribbons that cross the grain at a slant, in drifts
    q=.34; a=noise(H,W,74,8.5,11); b=noise(H,W,20,24,12); sh=((X+Y*q+noise(H,W,120,300,16)*9)%W).astype('f4'); F=cv2.remap(a*.80+b*.52,sh,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP); drift=noise(H,W,150,420,13)
    ray=1/(1+np.exp(-(F-1.42+.50*np.clip(drift,-1.4,1.2))*7)); ray*=(.62+.38*noise(H,W,1.6,22,14)).clip(.15,1.25)*(1-.55*cv2.GaussianBlur(big,(3,1),.6)); ray=cv2.GaussianBlur(ray,(0,0),.7).clip(0,1); L+=.055*ray
    base=hx('#a07849'); dark=hx('#6e4a26'); warm=hx('#b8894f'); t=(L-.80)/.40; t=t.clip(0,1)[...,None]; C=dark*(1-t)+base*t*2*(t<.5)+0; C=np.where(t<.5,dark+(base-dark)*t*2,base+(warm-base)*(t-.5)*2)
    tone=noise(H,W,300,1700,15)[...,None]; C=C*(1+tone*np.array([.012,.0,-.022])); C=C+(hx('#c9a56c')-C)*(.23*ray[...,None]); save('s2_oak.jpg',C,94); return C
def tread(N=512):
    a=noise(N,N,3,3,21)*.6+noise(N,N,9,9,22)*.5+noise(N,N,40,40,23)*.5; C=hx('#6a5844')*(1+.055*a[...,None]); fl=noise(N,N,2,2,24)>2.35; C[fl]=C[fl]*.55+hx('#8a7858')*.45; save('s2_tread.jpg',C)
# ---------------- the chair covers: an all-over small figure in cream on grey green, a leaf cup between two pairs of scrolls, set in rows that are moved by half, with a small rose at each heart
def cret(N=1024,S=3):
    n=N*S; g=np.zeros((n,n,3),'f4'); g[:]=hx('#757b62'); cream=np.zeros((n,n),'f4'); rose=np.zeros((n,n),'f4'); leaf=np.zeros((n,n),'f4'); u=n/12.   # one inch
    def spiral(m,c,r0,r1,a0,a1,w,mir=1):
        t=np.linspace(0,1,40); r=r0+(r1-r0)*t; a=a0+(a1-a0)*t; P=np.c_[c[0]+mir*r*np.cos(a),c[1]-r*np.sin(a)]; [cv2.line(m,tuple(int(v) for v in P[i]),tuple(int(v) for v in P[i+1]),1.,max(1,int(w*(1-.45*t[i]))),cv2.LINE_AA) for i in range(39)]
    def drop(m,c,l,w,a):
        t=np.linspace(0,2*np.pi,30); x=np.sin(t)*w*(.55+.45*np.cos(t)); y=-np.cos(t)*l; ca,sa=math.cos(a),math.sin(a); cv2.fillPoly(m,[np.int32(np.c_[c[0]+x*ca-y*sa,c[1]+x*sa+y*ca])],1.,cv2.LINE_AA)
    st=1.2*u; rows=10; u=u*.80
    for j in range(-1,rows+1):
        for i in range(-1,rows+2):
            cx=(i+.5*(j%2))*st; cy=(j+.5)*st; w=.075*u
            for s in(-1,1):
                spiral(cream,(cx+s*.36*u,cy+.13*u),.05*u,.25*u,2.2,2.2+2*np.pi*1.05,w,s); spiral(cream,(cx+s*.30*u,cy-.38*u),.03*u,.17*u,-2.1,-2.1-2*np.pi*.95,w*.8,s); drop(leaf,(cx+s*.60*u,cy-.20*u),.17*u,.075*u,s*.7); drop(cream,(cx+s*.16*u,cy-.10*u),.19*u,.055*u,-s*.35)
            drop(cream,(cx,cy-.20*u),.24*u,.065*u,0.); cv2.circle(rose,(int(cx),int(cy+.22*u)),int(.115*u),1.,-1,cv2.LINE_AA); cv2.circle(cream,(int(cx),int(cy+.22*u)),int(.04*u),1.,-1,cv2.LINE_AA); drop(leaf,(cx,cy+.47*u),.12*u,.06*u,np.pi)
            for k in range(3): cv2.circle(cream,(int(cx+(k-1)*.12*u),int(cy-.60*u)),int(.028*u),1.,-1,cv2.LINE_AA)
    dn=lambda m:cv2.resize(m,(N,N),interpolation=cv2.INTER_AREA); C=cv2.resize(g,(N,N)); 
    for m,c in((leaf,'#4c5a40'),(rose,'#a06a60'),(cream,'#cdc4a4')): k=dn(m)[...,None]*.94; C=C*(1-k)+hx(c)*k
    Y,X=np.mgrid[0:N,0:N]; weave=1+.030*np.sin(X*np.pi/2)*np.sign(np.sin(Y*np.pi/2))+.022*noise(N,N,1.5,14,31)+.022*noise(N,N,14,1.5,32)+.02*noise(N,N,90,90,33); save('s2_cret.jpg',C*weave[...,None])
def cret2():   # the same figure half the size on a dark ground: in the photograph the covers are dark with a small pale pattern
    a=cv2.imread(T+'s2_cret.jpg').astype('f4'); l=a.mean(2); lo,hi=np.percentile(l,(4,97)); k=np.clip((l-lo)/(hi-lo),0,1)[...,None]**1.25; c=np.array((0x2b,0x3e,0x35),'f4')*(1-k)+np.array((0x63,0x84,0x8a),'f4')*k; h=cv2.resize(c,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); cv2.imwrite(T+'s2_cret2.jpg',np.tile(h,(2,2,1)),[1,93]); print('cret2 mean',((h.mean((0,1))[::-1]/255)**2.2).round(3))
# ---------------- door glass. u to the right, v up, feet from the middle of the opening (1.72 x 2.83)
def door(S=640):
    W,H=1.72,2.83; w,h=int(W*S),int(H*S); w-=w%4; h-=h%4; q=3; wq,hq=w*q,h*q; M=np.zeros((hq,wq),'f4'); P=lambda u,v:(int((u/W+.5)*wq),int((.5-v/H)*hq)); px=wq/W
    def line(p,r=.011): [cv2.line(M,P(*a),P(*b),1.,max(1,int(r*2*px)),cv2.LINE_AA) for a,b in zip(p,p[1:])]
    def sp(c,r0,r1,a0,a1,r=.011,sx=1,sy=1,dot=0): t=np.linspace(0,1,48); line([(c[0]+sx*(r0+(r1-r0)*x)*math.cos(a0+(a1-a0)*x),c[1]+sy*(r0+(r1-r0)*x)*math.sin(a0+(a1-a0)*x)) for x in t],r); dot and cv2.circle(M,P(c[0]+sx*r0*math.cos(a0),c[1]+sy*r0*math.sin(a0)),int(dot*px),1.,-1,cv2.LINE_AA)
    X,Y=.86,1.415; el=lambda a,b,r:line([(a*math.cos(t),b*math.sin(t)) for t in np.linspace(0,2*np.pi,121)],r)
    el(.43,.735,.018); el(.345,.60,.012); [cv2.circle(M,P(0,s*.67),int(.045*px),1.,-1,cv2.LINE_AA) for s in(-1,1)]
    for sy in(-1,1):
        line([(-X,sy*1.10),(X,sy*1.10)],.010); line([(-X,sy*1.375),(X,sy*1.375)],.010)
        for sx in(-1,1):
            # corner: a square within a square
            for a in(.05,.085): line([(sx*(X-.30+a),sy*(1.10+a*.8)),(sx*(X-.02-a*.4),sy*(1.10+a*.8)),(sx*(X-.02-a*.4),sy*(1.375-a*.8)),(sx*(X-.30+a),sy*(1.375-a*.8)),(sx*(X-.30+a),sy*(1.10+a*.8))],.008)
            # band over the oval: two pairs of scrolls back to back
            for c in(.17,.40): [sp((sx*c,sy*(1.237+k*.062)),.012,.062,0,k*4.9,.011,sx,sy,.02) for k in(-1,1)]
            line([(0,sy*1.12),(0,sy*1.35)],.010); sp((sx*.012,sy*1.30),.008,.05,1.2,4.6,.009,sx,sy); sp((sx*.012,sy*1.20),.008,.042,1.2,4.4,.009,sx,sy); line([(sx*.285,sy*1.10),(sx*.285,sy*1.375)],.008); line([(sx*.52,sy*1.10),(sx*.52,sy*1.375)],.008)
            # interlaced oblongs above and below the oval
            line([(0,sy*.93),(sx*.33,sy*.93)],.010); line([(sx*.10,sy*.80),(sx*.10,sy*1.03),(sx*.26,sy*1.03),(sx*.26,sy*.80),(sx*.10,sy*.80)],.010); line([(sx*.18,sy*.93),(sx*.18,sy*.865),(sx*.36,sy*.865),(sx*.36,sy*.99),(sx*.44,sy*.99),(sx*.44,sy*.62)],.010)
            line([(sx*.66,sy*1.10),(sx*.66,sy*.30)],.008); line([(sx*.80,-sy*.0),(sx*.80,sy*1.10)],.008); line([(sx*.77,sy*.86),(sx*.83,sy*.86)],.02)
            # scrolls at the side of the oval
            sp((sx*.585,sy*.10),.015,.085,.4,5.6,.014,sx,sy,.030); sp((sx*.60,sy*.255),.012,.07,-1.2,-6.0,.012,sx,sy,.024); sp((sx*.735,sy*.07),.010,.055,2.6,-2.4,.011,sx,sy,.02); line([(sx*.43,sy*.02),(sx*.52,sy*.02)],.016); line([(sx*.44,sy*.17),(sx*.53,sy*.20)],.013); sp((sx*.70,sy*.22),.01,.05,3.4,-1.0,.010,sx,sy,.016)
    line([(-X+.008,-Y+.008),(X-.008,-Y+.008),(X-.008,Y-.008),(-X+.008,Y-.008),(-X+.008,-Y+.008)],.014)
    m=cv2.resize(M,(w,h),interpolation=cv2.INTER_AREA)[...,None]
    y,x=np.mgrid[0:h,0:w].astype('f4'); u=(x/w-.5)*W; v=(.5-y/h)*H; band=.5+.5*np.sin(u*9.2+1.2)*.6+.18*np.sin(u*23+.4); g=noise(h,w,7,7,41)*.012+noise(h,w,60,30,42)*.016; G=hx('#e9e2cd')*(.80+.17*band[...,None]+g[...,None]); inside=((u/.345)**2+(v/.60)**2<1)[...,None]; G=np.where(inside,G*1.045+3,G)
    rib=(1+.055*np.sin(u*2*np.pi/.043))[...,None]; G=np.where(inside,G,G*rib); sh=cv2.GaussianBlur(np.roll(m[...,0],(5,4),(0,1)),(0,0),4)[...,None]; save('s2_door.jpg',G*.80*(1-.30*sh))
    # the grille: round wire and flat bars, bright, with a darker tone in the hollows
    k=2; D=cv2.distanceTransform((M>.5).astype('u1'),cv2.DIST_L2,5); R=cv2.dilate(D,np.ones((int(.05*px)|1,)*2,'u1')); hgt=np.where(M>.5,np.sqrt(np.clip(1-(1-np.clip(D/np.maximum(R,1),0,1))**2,0,1))*R,0).astype('f4'); hgt=cv2.resize(hgt,(w//k,h//k),interpolation=cv2.INTER_AREA); al=cv2.resize(M,(w//k,h//k),interpolation=cv2.INTER_AREA)
    gy,gx=np.gradient(cv2.GaussianBlur(hgt,(0,0),.7)*.55); n=np.dstack([-gx,gy,np.ones_like(gx)]); n/=np.linalg.norm(n,axis=2,keepdims=True); cv2.imwrite(T+'s2_grl_n.png',((n*.5+.5)*255).round().astype('u1')[...,::-1])
    t=np.clip(hgt/(.014*px),0,1)[...,None]; g=noise(h//k,w//k,5,5,43)[...,None]; C=hx('#6f5228')*(1-t)+hx('#c9a560')*t; C=C*(1+.05*g); cv2.imwrite(T+'s2_grl.png',np.dstack([np.clip(C,0,255)[...,::-1],np.clip(al*1.25,0,1)*255]).astype('u1')); AV['s2_grl.png']=[.42,.28,.11]
def sign():
    from PIL import Image,ImageDraw,ImageFont
    T_=['SMOKING ROOM','B DECK ELEVATOR','C. DECK.','C DECK ELEVATOR','BOAT DECK','D DECK ELEVATOR','DINING SALOON','E DECK ELEVATOR','E. DECK.','F DECK ELEVATOR','F. DECK.','LIBRARY','B. DECK.','D. DECK.','LETTERS','NEXT CLEARANCE']; W,H=1024,1024; im=Image.new('RGB',(W,H),(236,231,216)); d=ImageDraw.Draw(im); F='/System/Library/Fonts/Supplemental/'
    fn=next(f for f in(F+'Arial Narrow Bold.ttf',F+'Arial Bold.ttf') if os.path.exists(f))
    for i,t in enumerate(T_):
        x0,y0=(i%2)*512,(i//2)*128; short=t.endswith('DECK.')
        if short:   # C Deck photograph: the letter of the deck a quarter taller than the word, all of them well apart
            L_=t.replace(' ',''); G_=[ImageFont.truetype(F+'Arial Bold.ttf',122 if k==0 else 96) for k in range(len(L_))]; W_=[d.textlength(q,font=g) for q,g in zip(L_,G_)]; gap=(470-sum(W_))/(len(L_)-1); x=x0+21.
            for q,g,w in zip(L_,G_,W_): b=g.getbbox('H'); d.text((x,y0+64-(b[1]+b[3])/2),q,font=g,fill=(24,22,20)); x+=w+gap
            continue
        s=86 if short else 62; f=ImageFont.truetype(F+'Arial Bold.ttf' if short else fn,s)
        while d.textlength(t,font=f)>470: s-=2; f=ImageFont.truetype(fn,s)
        l=d.textlength(t,font=f); b=f.getbbox(t); d.text((x0+256-l/2,y0+64-(b[1]+b[3])/2),t,font=f,fill=(24,22,20))
    a=np.asarray(im).astype(float); a*=(1+.004*noise(H,W,160,160,51))[...,None]; save('s2_sign.jpg',a)
    json.dump({t:[(i%2)/2,(i%2)/2+.5,1-(i//2+1)/8,1-(i//2)/8] for i,t in enumerate(T_)},open(T+'s2_sign.json','w'))
def pic(W=1024,H=640):
    """evening at sea seen from a deck: a soft painted transparency. Drawn, no copy of any picture"""
    y,x=np.mgrid[0:H,0:W].astype('f4'); t=y/H; hz=.60; sky=hx('#56708c')*(1-t[...,None]/hz)+hx('#f0c98a')*(t[...,None]/hz); sun=np.exp(-(((x-W*.62)/150)**2+((y-H*.555)/62)**2))[...,None]; sky=sky*(1-.7*sun)+hx('#ffe9b8')*.7*sun
    c=noise(H,W,26,190,61)*.6+noise(H,W,10,70,62)*.4; cm=(1/(1+np.exp(-(c-.35)*4))*np.exp(-((t-.34)/.20)**2))[...,None]; sky=sky*(1-.42*cm)+hx('#d98f6e')*.42*cm
    s=((t-hz)/(1-hz)).clip(0,1); wv=noise(H,W,3,60,63)*(1-s)+noise(H,W,9,120,64)*s; sea=hx('#7c8c8e')*(1-s[...,None])+hx('#2d4a58')*s[...,None]; gl=np.exp(-((x-W*.62)/(40+170*s))**2)*(wv>.35); sea=sea*(1+.10*wv[...,None]); sea=sea*(1-.55*gl[...,None])+hx('#ffdca0')*.55*gl[...,None]; C=np.where(t[...,None]<hz,sky,sea).astype('f4')
    def sail(cx,by,s,col):   # a smack under sail far off
        for P in([(0,-1.0),(0,-.12),(-.52,-.12)],[(.04,-.92),(.04,-.14),(.42,-.14)],[(-.55,-.08),(.5,-.08),(.36,.05),(-.42,.05)]): cv2.fillPoly(C,[np.int32([(cx+a*s,by+b*s) for a,b in P])],[float(v) for v in col],cv2.LINE_AA)
    sail(260,int(H*.625),74,hx('#54423a')); sail(850,int(H*.61),34,hx('#6d5a50')); C=cv2.GaussianBlur(C,(0,0),1.1); C*=(1+.007*noise(H,W,2,2,66))[...,None]; save('s2_pic.jpg',C)
def rail():
    """the same oak for the handrails, darkened by hands and polish (about #7D5836, shade a guess)"""
    a=cv2.imread(T+'s2_oak.jpg')[:,:,::-1].astype('f4'); a=cv2.resize(a,(1024,512),interpolation=cv2.INTER_AREA); m=a.reshape(-1,3).mean(0); save('s2_rail.jpg',hx('#7a5534')*(a/m)**1.15)
def obs(n=512):
    """obscured (rolled) glass with lamplight behind it, 1 x 1 ft, tiles in both directions. Drawn"""
    from scipy.ndimage import gaussian_filter as g
    r=np.random.default_rng(77); f=lambda a,b,k:(lambda q:q/q.std())(g(r.standard_normal((n,n)),(a,b),mode='wrap')); h=f(13,7,1)*.9+f(5,3.4,2)*.55+f(28,22,3)*.8; dx=np.roll(h,-1,1)-np.roll(h,1,1); dy=np.roll(h,-1,0)-np.roll(h,1,0); L=1+.155*dx+.085*dy+.028*f(60,60,4)+.008*f(1,1,5); L=L.clip(.86,1.10)
    save('s2_obs.jpg',hx('#e4e0cd')*L[...,None])
def room():   # the finished smoking room as its two windows show it (view.sh smoke2 .3 wp,ws)
    for q in 'ps':
        a=cv2.imread(f'out/smoke2_w{q}.jpg').astype('f4'); a=cv2.resize(a,(1024,640),interpolation=cv2.INTER_AREA); m=a.mean(); save(f's2_room_{q}.jpg',np.clip((m+(a-m)*1.10)*.96,0,255)[...,::-1],90)
if __name__=='__main__':
    want=sys.argv[1:]; [f() for n,f in dict(room=room,oak=oak,tread=tread,cret=cret,cret2=cret2,door=door,sign=sign,pic=pic,obs=obs,rail=rail).items() if not want or n in want]
    old=json.load(open(T+'s2_avg.json')) if os.path.exists(T+'s2_avg.json') else {}; json.dump({**old,**AV},open(T+'s2_avg.json','w')); print(AV)
