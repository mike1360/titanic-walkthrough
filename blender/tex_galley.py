"""Textures of the first and second class galley (D Deck). Run in blender/:  <python with cv2 and numpy> tex_galley.py [iron,tops,steel,copper,scrub,teak,cheq,beam,signs,plates,food]
Drawn from scratch. Forms follow Bedford Lemere's photographs of the galleys which Henry Wilson & Co fitted in the Aquitania (1914) and the Empress of Asia (1913), National Maritime Museum G10846, G10927, G10731. Nothing is copied from a picture. ga_info.json says where each thing lies in its picture"""
import numpy as np,cv2,sys,json,math,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None; want=lambda n:not ONLY or n in ONLY; pi=math.pi
INF=json.load(open(T+'ga_info.json')) if os.path.exists(T+'ga_info.json') else {}
def per(shape,sx,sy,seed,ang=0.):
    """tileable noise, sx px long and sy px wide, turned by ang"""
    n=np.random.default_rng(seed).standard_normal(shape).astype('f4'); fy=np.fft.fftfreq(shape[0])[:,None]; fx=np.fft.rfftfreq(shape[1])[None]; a=math.radians(ang); u=fx*math.cos(a)+fy*math.sin(a); v=-fx*math.sin(a)+fy*math.cos(a); o=np.fft.irfft2(np.fft.rfft2(n)*np.exp(-2*pi**2*((u*sx)**2+(v*sy)**2)),shape); return ((o-o.mean())/o.std()).astype('f4')
def save(n,rgb,q=92): cv2.imwrite(T+n,np.clip(rgb[...,::-1],0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,q]); m=rgb.reshape(-1,3).mean(0); INF[n.split('.')[0]]=dict(INF.get(n.split('.')[0],{}),mean=[round(float(x),1) for x in m]); print(n,rgb.shape,m.round())
def nrm(n,H,ppf,k=1.,wrap=True):
    """normal map from heights in feet"""
    d=(lambda a,ax:(np.roll(a,-1,ax)-np.roll(a,1,ax))/2) if wrap else (lambda a,ax:np.gradient(a,axis=ax)); gx,gy=d(H,1)*ppf*k,d(H,0)*ppf*k; N=np.stack([-gx,gy,np.ones_like(H)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); cv2.imwrite(T+n,np.clip((N*.5+.5)*255+.5,0,255).astype('u1')[...,::-1]); print(n)
C=lambda *c:np.array(c,'f4')[None,None]; cl=lambda x:np.clip(x,0,1)
rng=np.random.default_rng(3)
if want('iron'):   # cast iron, black-leaded and rubbed up: 2 ft square
    s=(1024,1024); v=1+.085*per(s,90,60,1)+.05*per(s,150,3,2)+.05*per(s,1.3,1.3,3); worn=cl((per(s,60,24,4)-1.2)/1.4); c=C(56,56,57)*v[...,None]+worn[...,None]*C(30,29,28); gr=cl((per(s,46,46,5)-1.7)/1.2); c+=gr[...,None]*C(12,6,0); save('ga_iron.jpg',c); nrm('ga_iron_n.png',.00055*per(s,2.2,2.2,6)+.0009*per(s,26,26,7),512)
if want('tops'):   # the top of the range: one plate for an oven bay (3.2 ft), one with two sets of ring lids for a fire bay (2 ft), 2.83 ft from the middle to the edge
    P=340; h,w=1024,2048; y,x=np.mgrid[0:h,0:w].astype('f4'); s=(h,w); base=1+.07*per(s,120,70,11)+.045*per(s,240,2.2,12)+.04*per(s,1.5,1.5,13); c=C(80,78,75)*base[...,None]; H=.0004*per(s,3,3,14); D=int(2.83*P)
    O=(8,8,int(3.2*P),D); Fb=(8+int(3.2*P)+24,8,int(2.*P),D); INF['tops']=dict(ov=[O[0]/w,(O[0]+O[2])/w,1-(O[1]+O[3])/h,1-O[1]/h],fi=[Fb[0]/w,(Fb[0]+Fb[2])/w,1-(Fb[1]+Fb[3])/h,1-Fb[1]/h])
    def tint(cx,cy,r):   # heat colours of iron: straw, brown, then blue towards the fire
        global c
        d=np.hypot(x-cx,y-cy)/(r*P); e=cl(1.25-d); c+=(e**2)[...,None]*C(-6,2,16)+(np.exp(-((d-1.02)/.17)**2)*(.7+.3*per(s,40,40,15)))[...,None]*C(26,12,-6)+(np.exp(-(d/.42)**2))[...,None]*C(20,20,22)
    def groove(m,k=1.): global c,H; b=cv2.GaussianBlur(m,(0,0),1.3); c*=(1-.80*k*cl(b*1.5))[...,None]; H-=.0045*k*b
    m=np.zeros(s,'f4')
    for q in(O,Fb): cv2.rectangle(m,(q[0],q[1]),(q[0]+q[2],q[1]+q[3]),1.,5)
    cv2.line(m,(O[0],O[1]+int(D*.52)),(O[0]+O[2],O[1]+int(D*.52)),1.,3); tint(O[0]+O[2]*.5,O[1]+D*.62,.95)
    cx=Fb[0]+Fb[2]/2
    for cy in(Fb[1]+.80*P,Fb[1]+1.98*P):
        tint(cx,cy,.78)
        for r in(.62,.47,.32,.17): cv2.circle(m,(int(cx*8),int(cy*8)),int(r*P*8),1.,3,cv2.LINE_AA,3)
        for r in(.62,.47,.32): cv2.rectangle(m,(int(cx-.032*P),int(cy+(r-.05)*P)),(int(cx+.032*P),int(cy+r*P)),1.,-1)
        cv2.rectangle(m,(int(cx-.05*P),int(cy-.018*P)),(int(cx+.05*P),int(cy+.018*P)),1.,-1)
    groove(m); sc=np.zeros(s,'f4')
    for i in range(420):
        q=(O,Fb)[int(rng.random()<.36)]; r=rng.uniform(.18,.62)*P; a=rng.uniform(0,360); p=(int(q[0]+rng.uniform(.05,.95)*q[2]),int(q[1]+rng.uniform(.1,.95)*q[3])); t=np.zeros(s,'f4') if i%60==0 else t; cv2.ellipse(t,p,(int(r),int(r)),a,0,rng.uniform(25,130),float(rng.uniform(.25,1.)),1,cv2.LINE_AA)
        if i%60==59: sc=np.maximum(sc,t)
    c+=(cv2.GaussianBlur(sc,(0,0),.8)*30)[...,None]; gr=cl((per(s,22,22,17)-1.6)/1.3); c*=(1-.38*gr)[...,None]; save('ga_tops.jpg',c); nrm('ga_tops_n.png',H,P,1.,False)
if want('steel'):   # steel rubbed bright with emery, 2 ft
    s=(1024,1024); v=1+.028*per(s,380,1.1,21)+.022*per(s,90,.9,22)+.03*per(s,150,110,23); st=cl((per(s,34,26,24)-1.5)/1.4); c=C(186,187,184)*v[...,None]*(1-.16*st[...,None]*C(.6,1.,1.5)); save('ga_steel.jpg',c); nrm('ga_steel_n.png',.00016*per(s,300,1.2,25)+.0011*per(s,70,60,26),512)
if want('copper'):   # planished copper: 4 ft along the wall of a pan, once round it
    N=1024; H=np.full((N,N),-1.,'f4'); q=19; k=N//q
    for i in range(k):
        for j in range(k):
            cx=(j+.5*(i%2)+rng.uniform(-.16,.16))*N/k; cy=(i+rng.uniform(-.16,.16))*N/k; R_=17; X=np.arange(int(cx)-R_,int(cx)+R_+1); Y=np.arange(int(cy)-R_,int(cy)+R_+1); d=((X[None]-cx)**2+(Y[:,None]-cy)**2)/(15.**2); z=rng.uniform(-.12,.12)-d; ix=np.ix_(Y%N,X%N); H[ix]=np.maximum(H[ix],z.astype('f4'))
    s=(N,N); v=1+.035*per(s,150,60,31)+.02*per(s,2,2,32)+.05*(H+.45); tar=cl((per(s,70,120,33)-.7)/1.6); c=C(208,128,88)*v[...,None]; c=c*(1-tar[...,None]*C(.22,.30,.34)); rose=cl((per(s,50,44,34)-1.3)/1.2); c=c*(1-rose[...,None]*.18)+rose[...,None]*C(30,12,10); save('ga_copper.jpg',c); nrm('ga_copper_n.png',cv2.GaussianBlur(H,(0,0),1.6)*.0019,280)
def boards(s,B,seed,joint=2,dark=.45):
    """tone for each board, the joints between them"""
    h=s[0]; t=np.zeros(s,'f4'); j=np.zeros(s,'f4'); e=np.linspace(0,h,B+1).astype(int); r=np.random.default_rng(seed)
    for a,b in zip(e,e[1:]): t[a:b]=r.uniform(-1,1); j[max(0,a-joint//2):a+joint-joint//2]=1
    return t,j,e
def wood(s,seed,col,grain,B,ln=900,joint=2):
    t,j,e=boards(s,B,seed,joint); g=np.zeros(s,'f4'); po=np.zeros(s,'f4')
    for i,(a,b) in enumerate(zip(e,e[1:])): n=.75*per((s[0],s[1]),ln,20,seed+i*7)+.5*per((s[0],s[1]),ln*.6,5,seed+i*7+1)+.3*per((s[0],s[1]),220,1.4,seed+i*7+2); g[a:b]=n[a:b]; po[a:b]=cl((per((s[0],s[1]),26,1.,seed+i*7+3)-1.7)/.9)[a:b]
    v=1+grain*g+.055*t; c=C(*col)*(v[...,None]**np.array((1.,1.12,1.35),'f4')); return c,g,po,j,e
if want('scrub'):   # sycamore table top, scrubbed white with sand and soda: 4 ft along the grain, 2 ft across
    s=(1024,2048); c,g,po,j,e=wood(s,41,(221,203,170),.030,3,900,3); wet=cl((per(s,190,90,48)-.6)/1.8); c*=(1-.05*wet)[...,None]; k=np.zeros(s,'f4')
    for i in range(520): x0,y0=rng.uniform(0,2048),rng.uniform(0,1024); a=rng.normal(pi/2,.5); L=rng.uniform(14,110); cv2.line(k,(int(x0),int(y0)),(int(x0+L*math.cos(a)),int(y0+L*math.sin(a))),float(rng.uniform(.25,.9)),1,cv2.LINE_AA)
    c*=(1-.20*k-.62*j)[...,None]; sp=cl((per(s,11,11,49)-2.7)/.8); c*=1-(sp[...,None]*C(.06,.11,.17)); save('ga_scrub.jpg',c); nrm('ga_scrub_n.png',.00042*g-.0010*k-.004*cv2.GaussianBlur(j,(0,0),1.2)-.0005*po,512)
if want('teak'):   # teak, oiled: 4 by 2 ft, one wide board
    s=(1024,2048); c,g,po,j,e=wood(s,61,(146,99,57),.105,2,1100,2); c*=(1-.34*po-.35*j)[...,None]; save('ga_teak.jpg',c); nrm('ga_teak_n.png',.00020*g-.0009*po-.002*j,512)
if want('cheq'):   # chequered plate over the drains, 1 ft square
    P=512; h=np.zeros((P*4,P*4),'f4'); q=P*4/8
    for i in range(-1,9):
        for j in range(-1,9): cx,cy=(j+.5)*q,(i+.5)*q; a=pi/4 if (i+j)%2 else -pi/4; d=.43*q; cv2.line(h,(int(cx-d*math.cos(a)),int(cy-d*math.sin(a))),(int(cx+d*math.cos(a)),int(cy+d*math.sin(a))),1.,int(.20*q),cv2.LINE_AA)
    h=cv2.resize(h,(P,P),interpolation=cv2.INTER_AREA); s=(P,P); c=C(66,65,63)*(1+.10*per(s,30,30,71)+.05*per(s,1.5,1.5,72))[...,None]; c=c*(1-h[...,None])+C(146,146,142)*(1+.05*per(s,20,3,73))[...,None]*h[...,None]; ao=cv2.GaussianBlur(h,(0,0),5); c*=(1-.30*ao*(1-h))[...,None]; save('ga_cheq.jpg',c); nrm('ga_cheq_n.png',cv2.GaussianBlur(h,(0,0),2.)*.0075,512)
if want('beam'):   # white paint on a deck beam: 2 ft along it, the whole section from the deck down one side, under the flange and up the other
    s=(512,1024); H=np.zeros(s,'f4'); c=C(232,229,218)*(1+.012*per(s,200,120,81)+.008*per(s,2,2,82))[...,None]; Y=[.055,.462,.538,.945]; m=np.zeros(s,'f4')
    for v in Y:
        for i in range(8): cv2.ellipse(m,(int((i+.5)*128),int(v*512)),(17,8),0,0,360,1.,-1,cv2.LINE_AA)
    d=cv2.GaussianBlur(m,(0,0),5); H+=.020*d; rim=cl(cv2.GaussianBlur(m,(0,0),7)-m)*1.; c*=(1-.20*rim)[...,None]; run=cl((per(s,5,120,83)-1.9)/1.2); c*=1-run[...,None]*C(.05,.10,.18); save('ga_beam.jpg',c); nrm('ga_beam_n.png',H+.0004*per(s,14,10,84),512)
# ---------------- lettering
F1,F2,F3=cv2.FONT_HERSHEY_DUPLEX,cv2.FONT_HERSHEY_COMPLEX,cv2.FONT_HERSHEY_TRIPLEX
try: from PIL import Image,ImageDraw,ImageFont
except ImportError: Image=None
FD=('/System/Library/Fonts/Supplemental/','/System/Library/Fonts/','/Library/Fonts/'); FONT={'sans':('Arial Narrow Bold.ttf','Arial Bold.ttf'),'serif':('Times New Roman Bold.ttf','Georgia Bold.ttf'),'type':('AmericanTypewriter.ttc','Courier New.ttf'),'hand':('Bradley Hand Bold.ttf','Chalkduster.ttf'),'cop':('Copperplate.ttc','Times New Roman Bold.ttf')}
F1,F2,F3,F4,F5='sans','type','serif','hand','cop'
def text(im,t,cx,cy,h,col,font=F2,th=2,w=None,left=False):
    """letters of capital height h, set in a face of the time, laid on through a mask"""
    f=next(d+n for n in FONT[font] for d in FD if os.path.exists(d+n)); k=h/.70
    for _ in range(2):
        g=ImageFont.truetype(f,int(round(k))); x0,y0,x1,y1=g.getbbox(t); tw=x1-x0
        if w and tw>w: k*=w/tw
        else: break
    b=g.getbbox('H'); M_=Image.new('L',(im.shape[1],im.shape[0]),0); ImageDraw.Draw(M_).text(((cx if left else cx-tw/2)-x0,cy-(b[1]+b[3])/2),t,font=g,fill=255); q=np.asarray(M_,'f4')/255.
    im[:]=np.maximum(im,q*col) if im.ndim==2 else im*(1-q[...,None])+np.array(col,'f4')*q[...,None]
if want('signs'):
    N=2048; im=np.full((N,N,3),236.,'f4'); H=np.zeros((N,N),'f4'); Q={}
    def put(n,x,y,w,h): Q[n]=[x/N,(x+w)/N,1-(y+h)/N,1-y/N]; return im[y:y+h,x:x+w],H[y:y+h,x:x+w]
    a,hh=put('wilson',8,8,1000,250); a[:]=(44,44,44); m=np.zeros(a.shape[:2],'f4'); cv2.rectangle(m,(12,12),(987,237),1.,8); text(m,'HENRY WILSON & CO LTD',500,78,56,1.,F1,9,880); text(m,'CORNHILL WORKS',500,146,34,1.,F1,6); text(m,'LIVERPOOL',500,200,42,1.,F1,7); a[:]=a*(1-m[...,None])+np.array((178,178,172))*m[...,None]; hh+=cv2.GaussianBlur(m,(0,0),2.)*.02
    a,_=put('slicer',1040,8,1000,250); a[:]=(238,234,222); cv2.rectangle(a,(16,16),(983,233),(120,24,18),6); cv2.rectangle(a,(30,30),(969,219),(176,136,60),2); text(a,'HENRY WILSON & CO LTD',500,92,50,(120,24,18),F5,3,860); text(a,'LIVERPOOL',500,168,40,(30,30,30),F5,3)
    a,_=put('list',8,280,700,960); a[:]=np.array((226,217,190))*(1+.02*per((960,700),60,60,91))[...,None]; ink=(44,40,46); text(a,'R.M.S. "TITANIC"',350,62,34,ink,F2,2); text(a,'KITCHEN STAFF',350,118,30,ink,F2,2); text(a,'BOAT LIST',350,166,26,ink,F2,2); r=np.random.default_rng(8); y=218
    for i in range(23):
        for x0 in(60,390):
            text(a,'%d'%(((i*2+(x0>100)*1)%16)+1),x0+16,y,15,ink,F1,1); xx=x0+62
            while xx<x0+250: L=int(r.uniform(16,62)); [cv2.line(a,(int(xx+k),int(y-r.uniform(1,7))),(int(xx+k+3),int(y+r.uniform(1,7))),(84,78,82),2,cv2.LINE_AA) for k in range(0,L,6)]; xx+=L+12
        y+=31
    [cv2.circle(a,p,11,(150,30,26),-1,cv2.LINE_AA) for p in((26,24),(674,24))]
    a,hh=put('clock',740,280,480,480); a[:]=(236,233,222); [cv2.circle(a,(240,240),r_,(20,20,20),t,cv2.LINE_AA) for r_,t in((228,4),(214,2),(196,2))]
    for i in range(60): u=i*pi/30; r0=196 if i%5 else 184; cv2.line(a,(int(240+r0*math.sin(u)),int(240-r0*math.cos(u))),(int(240+214*math.sin(u)),int(240-214*math.cos(u))),(20,20,20),3 if i%5 else 7,cv2.LINE_AA)
    for i,t in enumerate(('XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI')): u=i*pi/6; text(a,t,240+158*math.sin(u),240-158*math.cos(u),34,(20,20,20),F3,3)
    for u,L,t in((2*pi*(4+50/60)/12,104,11),(2*pi*50/60,158,7)): cv2.line(a,(int(240-26*math.sin(u)),int(240+26*math.cos(u))),(int(240+L*math.sin(u)),int(240-L*math.cos(u))),(14,14,16),t,cv2.LINE_AA)
    cv2.circle(a,(240,240),13,(14,14,16),-1,cv2.LINE_AA)
    a,_=put('gauge',1240,280,400,400); a[:]=(238,236,228); cv2.circle(a,(200,200),188,(24,24,24),4,cv2.LINE_AA)
    for i in range(41): u=math.radians(-135+i*6.75); r0=158 if i%5 else 140; cv2.line(a,(int(200+r0*math.sin(u)),int(200-r0*math.cos(u))),(int(200+176*math.sin(u)),int(200-176*math.cos(u))),(24,24,24),2 if i%5 else 5,cv2.LINE_AA)
    for i in range(9): u=math.radians(-135+i*33.75); text(a,str(i*10),200+112*math.sin(u),200-112*math.cos(u),20,(24,24,24),F1,2)
    text(a,'STEAM',200,262,18,(24,24,24),F1,2); u=math.radians(-135+6.75*21); cv2.line(a,(int(200-40*math.sin(u)),int(200+40*math.cos(u))),(int(200+150*math.sin(u)),int(200-150*math.cos(u))),(150,24,18),6,cv2.LINE_AA); cv2.circle(a,(200,200),14,(24,24,24),-1,cv2.LINE_AA)
    for i,t in enumerate(('PANTRY, PORT','PANTRY, STARBOARD','2ND CLASS PANTRY',"BAKER'S SHOP","BUTCHER'S SHOP",'GALLEY')): a,_=put('t%d'%i,740,790+i*74,500,64); a[:]=(240,238,230); cv2.rectangle(a,(4,4),(495,59),(30,30,34),2); text(a,t,250,33,26,(24,24,30),F1,2,450)
    for i,t in enumerate(('STEAM','HOT','COLD','DRAIN')): a,_=put('v%d'%i,1260,720+i*74,240,64); a[:]=(196,158,92); cv2.rectangle(a,(4,4),(235,59),(90,66,30),2); text(a,t,120,33,28,(50,34,14),F1,3)
    a,_=put('slate',8,1260,900,760); a[:]=np.array((48,51,52))*(1+.05*per((760,900),120,60,95))[...,None]; ch=(214,214,206); text(a,'2ND CLASS DINNER',450,56,36,ch,F4,2); text(a,'SUNDAY APRIL 14',450,108,27,ch,F4,2); y=168
    for t in('CONSOMME TAPIOCA','BAKED HADDOCK, SHARP SAUCE','CURRIED CHICKEN & RICE','SPRING LAMB, MINT SAUCE','ROAST TURKEY, CRANBERRY SAUCE','GREEN PEAS   PUREE TURNIPS','BOILED RICE','BOILED & ROAST POTATOES','PLUM PUDDING   WINE JELLY','COCOANUT SANDWICH','AMERICAN ICE CREAM'): text(a,t,60,y,27,ch,F4,2,800,True); y+=50
    b=per((760,900),1.6,1.6,96); a[:]=np.clip(a-(a.mean(-1)>90)[...,None]*np.clip(b,0,3)[...,None]*30,0,255)
    a,_=put('brass',960,1260,64,64); a[:]=(200,160,90); a,_=put('paper',1040,1260,200,200); a[:]=(230,222,200); INF['signs']=Q; save('ga_signs.jpg',im,94); nrm('ga_signs_n.png',H,512,1.,False)
if want('plates'):   # second class: blue Delft. The Crown pattern of the first class is tf_plate.jpg, drawn for the first class rooms
    N=768; y,x=np.mgrid[0:N*2,0:N*2].astype('f4'); x=(x-N+.5)/(N*.985); y=(y-N+.5)/(N*.985); r=np.hypot(x,y); a=np.arctan2(y,x)
    def down(c): return cv2.resize(c,(N,N),interpolation=cv2.INTER_AREA)
    lay=lambda c,m,col:c*(1-m[...,None])+np.array(col,'f4')*m[...,None]; ss=lambda d,e=.004:cl(.5-d/e)
    c=np.full((N*2,N*2,3),(244,245,243),'f4'); B1,B2,B3=(38,62,128),(74,104,168),(150,172,210); n=8; t=(a*n/(2*pi))%1-.5; w=2*pi*r/n; X=t*w; Y=r-.82; c=lay(c,ss(np.abs(r-.82)-.135,.05)*.42,B3); c=lay(c,ss(np.abs(r-.968)-.016),B1); c=lay(c,ss(np.abs(r-.672)-.008),B1); c=lay(c,ss(np.abs(r-.650)-.003),B1)
    def flower(c,X,Y,R_,k=6,seed=0): d=np.hypot(X,Y); f=np.arctan2(Y,X); e=R_*(.72+.28*np.cos(k*f+seed)); c=lay(c,ss(d-e,.012),B2); c=lay(c,ss(np.abs(d-e)-.004,.006),B1); c=lay(c,ss(d-R_*.30,.008),(238,240,240)); c=lay(c,ss(d-R_*.16,.006),B1); return lay(c,ss(np.abs(np.sin(k/2*f+seed/2))*d-.0045,.006)*(d<e)*(d>R_*.3),B1)
    def leaf(c,X,Y,ang,L,wd): u=X*math.cos(ang)+Y*math.sin(ang); v=-X*math.sin(ang)+Y*math.cos(ang); q=cl(u/L); e=wd*cl(np.sin(pi*q))**.7*((u>0)&(u<L)); c=lay(c,ss(np.abs(v)-e,.008)*(e>.001),B2); return lay(c,ss(np.abs(v)-.0035,.005)*(e>.001),B1)
    for s_ in(-1,1): c=lay(c,ss(np.abs(Y-.045*np.sin(X*s_*22.))-.0045,.006)*(np.abs(X)<.33*1.),B1); c=leaf(c,X-s_*.10,Y,.6 if s_>0 else pi-.6,.12,.024); c=leaf(c,X-s_*.12,Y,-.7 if s_>0 else pi+.7,.11,.022); c=leaf(c,X-s_*.20,Y,.95 if s_>0 else pi-.95,.09,.018)
    c=flower(c,X,Y,.095); T_=((a*n/(2*pi))+.5)%1-.5; X2=T_*w; c=flower(c,X2,Y-.02,.055,5); xx,yy=x,y
    for i,(px,py,R_) in enumerate(((0,.02,.17),(-.24,-.10,.11),(.25,-.07,.12),(-.12,.27,.10),(.16,.27,.09),(.02,-.27,.10))): c=flower(c,xx-px,yy-py,R_,6+i%2,i)
    for i in range(14): u=i*2*pi/14+.2; c=leaf(c,xx-.27*math.cos(u),yy-.27*math.sin(u),u+.5*math.sin(i*2.1),.19,.032)
    bl=cv2.GaussianBlur(c,(0,0),9); c=np.minimum(c,bl*.30+c*.70+4); im=down(c); save('ga_delft.jpg',im,94)
if want('ember'):   # a bed of glowing coke, 1.5 ft: nuts of an inch, brightest in the gaps, grey ash on some
    N=768; r=np.random.default_rng(21); y,x=np.mgrid[0:N,0:N].astype('f4'); d1=np.full((N,N),1e9,'f4'); d2=d1.copy(); tone=np.zeros((N,N),'f4')
    for i in range(460):
        cx,cy=r.uniform(0,N,2); k=r.uniform(.75,1.3); dx=np.abs(x-cx); dy=np.abs(y-cy); d=np.hypot(np.minimum(dx,N-dx),np.minimum(dy,N-dy))*k; t=r.uniform(0,1); m=d<d1; d2=np.where(m,d1,np.minimum(d2,d)); d1=np.where(m,d,d1); tone=np.where(m,t,tone)
    s=(N,N); gap=cv2.GaussianBlur(cl(1-(d2-d1)/9.).astype('f4'),(0,0),2.2); hot=cl(.50+.30*per(s,70,70,22)); h=cl(hot*(.42+.75*gap)+.16*(tone-.5)*(1-gap)+.05*per(s,4,4,23)); X=(0,.25,.5,.75,1.); c=np.stack([np.interp(h,X,v) for v in((26,96,190,246,255),(9,24,66,132,196),(6,10,14,30,92))],-1); ash=cl((1-gap)*(1.25*tone-.45)*(1.15-hot))[...,None]*.75; c=c*(1-ash)+C(104,90,82)*(.8+.2*tone)[...,None]*ash; save('ga_ember.jpg',c)
if want('rims'):   # a stack of plates from the side: one every .036 ft, along the width of the picture (4 ft), as turned work runs
    w=2048; e=np.abs(2*((np.arange(w,dtype='f4')/512./.036)%1.)-1.); s=(64,w); c=C(232,230,222)*((1.-.20*e**3)*(1-.62*cl((e-.72)/.22)))[None,:,None]*(1+.015*per(s,30,9,91))[...,None]; save('ga_rims.jpg',c); nrm('ga_rims_n.png',(np.ones((64,1),'f4')*(-.0045*e**2)[None,:]).astype('f4'),512)
if want('food'):   # 4 by 4 swatches
    N=256; im=np.zeros((N*4,N*4,3),'f4'); s=(N,N); W=dict(beef=(104,56,30),duck=(172,104,48),bird=(186,126,62),lamb=(134,78,42),crust=(198,140,72),pastry=(222,176,108),choc=(48,26,17),cream=(240,228,196),peas=(96,134,52),potato=(214,184,116),green=(112,138,70),salmon=(222,150,116),jelly=(168,52,30),pud=(58,34,22),slate=(150,146,134),rice=(236,230,210)); INF['food']={}
    for i,(n,col) in enumerate(W.items()):
        k=per(s,14,14,100+i); f=per(s,3,3,130+i); v=1+.10*k+.06*f; c=C(*col)*v[...,None]
        if n in('beef','duck','bird','lamb'): b=cl((per(s,22,10,160+i)-.5)/1.3); c=c*(1-.45*b)[...,None]+cl((k-1.4)/1.)[...,None]*C(40,24,8)
        if n in('peas','rice'):
            m=np.zeros(s,'f4'); r=np.random.default_rng(i); q=13 if n=='peas' else 7
            for z in range(1500 if n=='peas' else 3200): p=r.uniform(0,N,2); h=r.uniform(.55,1.); [(cv2.circle(m,(int(p[0]+dx),int(p[1]+dy)),q,float(h*.55),-1,cv2.LINE_AA),cv2.circle(m,(int(p[0]+dx-q*.25),int(p[1]+dy-q*.25)),int(q*.62),float(h),-1,cv2.LINE_AA)) for dx in(-N,0,N) for dy in(-N,0,N) if -q<p[0]+dx<N+q and -q<p[1]+dy<N+q]
            c=C(*col)*(.55+.60*m)[...,None]
        if n in('crust','pastry'): c*=(1-.25*cl((per(s,30,24,190+i)-.6)/1.4))[...,None]
        j,l=i//4,i%4; im[j*N:j*N+N,l*N:l*N+N]=c; e=6/(N*4); INF['food'][n]=[l/4+e,(l+1)/4-e,1-(j+1)/4+e,1-j/4-e]
    save('ga_food.jpg',im)
json.dump(INF,open(T+'ga_info.json','w'),separators=(',',':'))
