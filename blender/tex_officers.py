"""Textures of the officers' quarters and Marconi rooms. Every picture is drawn by this file; nothing is pasted in.
python tex_officers.py [wood moq quilt cret rug cap rep blank chart atlas sheet cork flags]     (no names: all of them)
Real sizes: wood 4 x 2 ft, grain along u. moquette 1.5 ft square. counterpane: one picture is the whole cover, 4 ft wide (u) by 6 ft long (v). cretonne 2 ft square. rug: the whole rug.
captain's carpet 2.25 ft (27 in, one loom width) square. rep .75 ft square. chart 3.6 x 1.8 ft. atlas: places in tex/of_atlas.json."""
import cv2,math,sys,os,json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
os.chdir(os.path.dirname(os.path.abspath(__file__))); AA=cv2.LINE_AA; want=sys.argv[1:]; on=lambda k:not want or k in want
FD='/System/Library/Fonts/Supplemental/'
def font(n,s,i=0): return ImageFont.truetype(FD+n if os.path.exists(FD+n) else '/System/Library/Fonts/'+n,int(s),index=i)
def lin(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)],'f4')**2.2
AVG={}
def save(n,c,q=93):
    c=np.clip(c,0,1); AVG[n]=[round(float(v),4) for v in c.reshape(-1,3).mean(0)]; cv2.imwrite('tex/'+n,(c**(1/2.2)*255+.5).astype('u1')[:,:,::-1],[1,q]); print(n,c.shape[:2],AVG[n],flush=True)
def nmap(n,h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite('tex/'+n,((v*.5+.5)*255+.5).astype('u1')[:,:,::-1]); print(n,h.shape,flush=True)
def noise(n,r0,seed,ax=1.,ay=1.,width=.7,m=None):
    m=m or n; f=np.fft.fftfreq(n)*n; g=np.fft.fftfreq(m)*m; fx,fy=np.meshgrid(g*ax,f*ay); r=np.hypot(fx,fy)+1e-6; w=np.exp(-.5*(np.log(r/r0)/width)**2); w[0,0]=0
    q=np.fft.ifft2(np.fft.fft2(np.random.default_rng(seed).normal(size=(n,m)))*w).real; return ((q-q.mean())/q.std()).astype('f4')
def crom(p,k=8,closed=False):
    p=np.asarray(p,float); q=np.r_[p[-1:],p,p[:2]] if closed else np.r_[2*p[:1]-p[1:2],p,2*p[-1:]-p[-2:-1]]; o=[]
    for i in range(len(q)-3):
        a,b,c,d=q[i:i+4]
        for t in np.arange(k)/k: o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o if closed else o+[p[-1]])
def fill(m,p,v=255): cv2.fillPoly(m,[np.int32(np.asarray(p)*16)],v,AA,4)
def line(m,p,w,v=255,closed=False): cv2.polylines(m,[np.int32(np.asarray(p)*16)],closed,v,max(1,int(round(w))),AA,4)
def mix(c,m,k): m=m.astype('f4')/(255. if m.dtype==np.uint8 else 1.); return c*(1-m[...,None])+np.asarray(k)*m[...,None]
def down(a,s): return cv2.resize(a,(a.shape[1]//s,a.shape[0]//s),interpolation=cv2.INTER_AREA)
def blur(a,s): return cv2.GaussianBlur(a.astype('f4'),(0,0),s,borderType=cv2.BORDER_WRAP if 0 else cv2.BORDER_REFLECT)
def wrapd(N,f):
    """draws f(mask,dx,dy) nine times so that shapes crossing an edge come in at the other side"""
    m=np.zeros((N,N),'u1')
    for a in(-N,0,N):
        for b in(-N,0,N): f(m,a,b)
    return m

if on('wood'):   # grain runs along u
    N=1024
    def wood(n,base,dark,light,seed,ribbon,pore,ray=0.,amp=1.):
        a=noise(N,6,seed,9.,1.,.6); b=noise(N,44,seed+1,22.,1.,.5); y=np.arange(N)[:,None]/N; wob=noise(N,2.2,seed+2,1.6,1.,.5)*.022
        rib=np.sin(2*np.pi*(y+wob)*7+1.1*noise(N,3,seed+3,4.,1.))*ribbon; chat=noise(N,8,seed+4,.75,1.9,.45)*.038*(ribbon>.2)   # stripe figure and the cross mottle that makes polished mahogany flash
        t=np.clip(.5+amp*(.17*a+.12*b+.20*rib)+chat,0,1)[...,None]; c=lin(dark)*(1-t)+lin(light)*t; c=c*.45+lin(base)*(.55+.55*(t-.5)*1.2)
        p=noise(N,230,seed+5,20.,1.,.35); c*=1-(np.clip(p-1.0,0,1)*pore)[...,None]
        if ray:   # medullary ray, the silver figure of quartered oak
            r=noise(N,40,seed+6,.55,1.7,.30)+.5*noise(N,90,seed+7,.6,1.5,.4); r=np.clip(r-1.35,0,.7)*np.clip(.55+.5*noise(N,3,seed+8,2.,1.),0,1); c=c*(1-r[...,None]*ray)+lin('#D3B285')*r[...,None]*ray
        save(n,c)
    wood('of_mahog.jpg','#583021','#3B1E14','#754631',11,.62,.38); wood('of_oak.jpg','#B28D5C','#A07C4C','#C4A070',31,.15,.30,.46,.52)

if on('moq'):   # settee covering: navy wool pile with a cream scroll, half-drop
    N=1024; SS=2; W=N*SS
    def scrolls(P,w):
        def f(m,a,b):
            for q,k in P: line(m,q*W+[a,b],w*k*SS)
        return f
    mir=lambda p:np.asarray(p)*[-1,1]+[1,0]; hd=lambda p:np.asarray(p)+[.5,.5]
    og=crom([(.5,.0),(.62,.10),(.80,.17),(.93,.30),(.965,.5),(.93,.70),(.80,.83),(.62,.90),(.5,1.)],10)   # ogee frame
    sc=[(og,5.),(mir(og),5.)]
    def curl(x,y,r,a0,t,s): T=np.linspace(0,1,40); return np.c_[x+r*(1-.86*T)*np.cos(a0+s*t*2*np.pi*T),y+r*(1-.86*T)*np.sin(a0+s*t*2*np.pi*T)]
    for s in(1,-1):
        for x,y,r,a0,q in((.115,.27,.075,2.6,1),(.17,.44,.062,3.4,-1),(.10,.62,.060,-2.2,-1)): c=curl(.5+x,y,r,a0,1.35,q); sc.append((c if s>0 else mir(c),4.))
    LV=[]
    def leaf(x,y,l,a,w):
        t=np.linspace(0,1,12); h=w*np.sin(np.pi*t**.8); P=np.r_[np.c_[t*l,h],np.c_[t*l,-h][::-1]]; c,s=math.cos(a),math.sin(a); return P@np.array([[c,s],[-s,c]])+[x,y]
    for s in(1,-1):
        for x,y,l,a,w in((.0,.40,.17,-1.2,.030),(.0,.42,.15,-.62,.026),(.0,.46,.13,-.08,.022),(.0,.62,.11,.55,.018),(.02,.72,.12,.95,.018),(.25,.20,.09,-.5,.014),(.33,.72,.08,.6,.013)): q=leaf(.5+x,y,l,a,w); LV.append(q if s>0 else mir(q))
    LV+=[leaf(.5,.46,.26,-np.pi/2,.034)]
    def leaves(m,a,b): [fill(m,q*W+[a,b]) for q in LV]; [cv2.circle(m,(int(W*x+a),int(W*y+b)),int(W*r),255,-1,AA) for x,y,r in((.5,.52,.030),(.5,.80,.016),(.5,.86,.011),(.5,.14,.012))]
    def both(f): return np.maximum(wrapd(W,f),wrapd(W,lambda m,a,b:f(m,a+W//2,b+W//2)))
    thin=both(scrolls(sc,1.)); lv=both(leaves); vein=both(lambda m,a,b:[line(m,np.array([q[0],q[len(q)//2]])*W+[a,b],2.4*SS) for q in LV]); fig=down(np.maximum(thin,cv2.subtract(lv,vein)),SS).astype('f4')/255
    y,x=np.mgrid[:N,:N]; rib=.5+.5*np.sin(2*np.pi*y*128/N); tuft=.5+.5*np.sin(2*np.pi*x*160/N+np.pi*(y*128//N%2)); fig=cv2.resize(cv2.resize(fig,(256,256),interpolation=cv2.INTER_AREA),(N,N),interpolation=cv2.INTER_LINEAR)*.5+fig*.5
    nap=noise(N,6,51)*.05+noise(N,60,52)*.05+noise(N,220,53)*.06; g=lin('#22304A')*(1+1.6*nap[...,None]); k=lin('#CFC2A0')*(1+nap[...,None]); c=g*(1-fig[...,None])+k*fig[...,None]; c*=(.80+.20*(rib*.6+tuft*.4))[...,None]
    save('of_moq.jpg',c); nmap('of_moq_n.png',blur((1-fig)*2.2,2.)+(rib*tuft)*.55+noise(N,200,54)*.10,.55)

if on('quilt'):   # white woven counterpane, pattern raised in the weave
    N=1024; SS=2; W,H=N*SS,int(N*1.5)*SS; h=np.zeros((H,W),'f4'); y,x=np.mgrid[:H,:W].astype('f4'); X=x/W*4-2; Y=y/H*6-3   # feet from the middle
    d=np.minimum(np.abs(((X+Y)/.30)%1-.5),np.abs(((X-Y)/.30)%1-.5))*2; fieldp=np.clip(d*2.2,0,1)**.5   # small diamonds
    m=np.zeros((H,W),'u1'); P=lambda u,v:(np.array([u,v],float).T/[4,6]+.5)*[W,H]; ft=W/4.
    disk=np.zeros((H,W),'u1'); cv2.circle(disk,(W//2,H//2),int(.92*ft),255,-1,AA)
    ringm=np.zeros((H,W),'u1'); cv2.circle(ringm,(W//2,H//2),int(.70*ft),255,int(.20*ft),AA)   # garter
    for r in(.585,.815): cv2.circle(m,(W//2,H//2),int(r*ft),255,int(.018*ft),AA)
    star=[(.47*(1 if i%2==0 else .40)*math.sin(i*math.pi/5),-.47*(1 if i%2==0 else .40)*math.cos(i*math.pi/5)) for i in range(10)]; s=np.zeros((H,W),'u1'); fill(s,P(*np.array(star).T))
    tail=np.zeros((H,W),'u1'); fill(tail,P(*np.array([(-.13,.78),(.13,.78),(.10,1.30),(0,1.42),(-.10,1.30)]).T)); bk=np.zeros((H,W),'u1'); line(bk,P(*np.array([(-.17,.60),(.17,.60),(.17,.82),(-.17,.82)]).T),.030*ft,closed=True)
    im=Image.new('L',(W,H),0); dr=ImageDraw.Draw(im); f=font('Baskerville.ttc',.155*ft,1); t='WHITE STAR LINE'; tt=Image.new('L',(W,H),0)
    for i,ch in enumerate(t):   # lettering round the belt
        a=(i-(len(t)-1)/2)*.225; g=Image.new('L',(int(.3*ft),)*2,0); ImageDraw.Draw(g).text((g.width/2,g.height/2),ch,255,font=f,anchor='mm'); g=g.rotate(-math.degrees(a),resample=3); tt.paste(255,(int(W/2+.70*ft*math.sin(a)-g.width/2),int(H/2-.70*ft*math.cos(a)-g.height/2)),g)
    let=np.array(tt); bor=np.zeros((H,W),'u1')
    for q in(1.40,1.86): cv2.rectangle(bor,tuple(int(v) for v in P(-q,-q-1.)),tuple(int(v) for v in P(q,q+1.)),255,int(.05*ft),AA)
    wave=np.zeros((H,W),'u1')
    for sx in(-1,1): T=np.linspace(-2.6,2.6,400); line(wave,P(sx*1.63+.12*np.sin(T*2*np.pi/.65),T),.055*ft); [cv2.circle(wave,tuple(int(v) for v in P(sx*1.63-.10*sx*(1 if (i%2) else -1)*sx,-2.6+.1625+i*.325)),int(.05*ft),255,-1,AA) for i in range(16)]
    for sy in(-1,1): T=np.linspace(-1.63,1.63,300); line(wave,P(T,sy*2.63+.12*np.sin(T*2*np.pi/.65)),.055*ft); [cv2.circle(wave,tuple(int(v) for v in P(-1.63+.1625+i*.325,sy*2.63+.10*(1 if i%2 else -1))),int(.05*ft),255,-1,AA) for i in range(10)]
    band=((np.maximum(np.abs(X)/1.,np.abs(Y)-1.)>1.40)&(np.maximum(np.abs(X),np.abs(Y)-1.)<1.86)); f_=lambda a:a.astype('f4')/255
    h=fieldp*.55; h=np.where(band,.18,h); h=np.where(np.maximum(np.abs(X),np.abs(Y)-1.)>1.86,.35+.35*(np.sin(Y*2*np.pi/.12)*np.sin(X*2*np.pi/.12)>0),h); h=h*(1-f_(disk))+f_(disk)*.12; h=h*(1-f_(ringm))+f_(ringm)*.50; h=np.maximum(h,f_(m)*.95); h=np.maximum(h*(1-f_(s)),f_(s)*1.); h=np.maximum(h*(1-f_(tail)),f_(tail)*.55); h=np.maximum(h,f_(bk)); h=np.where(let>100,1.,h); h=np.maximum(h,f_(np.maximum(bor,wave))*.9)
    h=down(h,SS); cord=np.sin(np.mgrid[:h.shape[0],:N][0]*2*np.pi*200/N)*.5+.5; hb=blur(h,1.6); ao=np.clip(blur(h,9)-hb,-.4,.6); c=lin('#F1EEE5')[None,None]*(1-.42*np.clip(ao,0,1)+.05*np.clip(-ao,0,1))[...,None]*(1-.05*cord*(h<.5))[...,None]*(1+.012*noise(h.shape[0],5,61,m=N))[...,None]
    save('of_quilt.jpg',c,94); nmap('of_quilt_n.png',hb*3.4+cord*.22*(h<.5),.85)

if on('cret'):   # printed cretonne for curtains: roses and small blue flowers on cream
    N=1024; SS=2; W=N*SS; L={}; rs=np.random.default_rng(7)
    def lay(k,f): L[k]=np.maximum(L.get(k,np.zeros((W,W),'u1')),wrapd(W,f))
    st=[crom([(.10,1.02),(.16,.86),(.30,.76),(.36,.62),(.28,.48),(.36,.34),(.52,.26),(.56,.12),(.50,-.02)],12),crom([(.60,1.02),(.66,.86),(.80,.76),(.86,.62),(.78,.48),(.86,.34),(1.02,.26),(1.06,.12),(1.0,-.02)],12),crom([(.30,.76),(.44,.80),(.50,.90)],8),crom([(.28,.48),(.14,.44),(.08,.34)],8),crom([(.80,.76),(.94,.80),(1.0,.90)],8),crom([(.78,.48),(.64,.44),(.58,.34)],8),crom([(.52,.26),(.66,.24),(.74,.14)],8),crom([(1.02,.26),(1.16,.24),(1.24,.14)],8)]
    lay('stem',lambda m,a,b:[line(m,q*W+[a,b],3.2*SS) for q in st])
    def leafp(x,y,l,a,w=.36): t=np.linspace(0,1,14); h=l*w*np.sin(np.pi*t**.75)*(1+.10*np.sin(t*38)); P=np.r_[np.c_[t*l,h],np.c_[t*l,-h][::-1]]; c,s=math.cos(a),math.sin(a); return P@np.array([[c,s],[-s,c]])+[x,y]
    lv=[]
    for q in st:
        n=max(3,len(q)//13)
        for i in np.linspace(.12,.9,n): j=int(i*(len(q)-2)); t=q[j+1]-q[j]; a=math.atan2(t[1],t[0]); [lv.append((leafp(*q[j],rs.uniform(.055,.082),a+z*rs.uniform(.6,1.1)),rs.random()<.45)) for z in(1,-1)]
    lay('leaf',lambda m,a,b:[fill(m,q*W+[a,b]) for q,k in lv if not k]); lay('leaf2',lambda m,a,b:[fill(m,q*W+[a,b]) for q,k in lv if k]); lay('vein',lambda m,a,b:[line(m,np.array([q[0],q[len(q)//2]])*W+[a,b],1.5*SS) for q,k in lv])
    roses=[(.50,.90,.070),(.08,.34,.066),(.0,.90,.070),(.58,.34,.066),(.36,.62,.052),(.86,.62,.052)];
    def petal(cx,cy,r,a,k): T=np.linspace(0,2*np.pi,24); u=np.c_[np.cos(T)*k,np.sin(T)*k*.92]*r; c,s=math.cos(a),math.sin(a); return u@np.array([[c,s],[-s,c]])+[cx+math.cos(a)*r*(1-k)*1.02,cy+math.sin(a)*r*(1-k)*1.02]
    lay('r1',lambda m,a,b:[fill(m,petal(x,y,r,i*2*np.pi/6+.3,.55)*W+[a,b]) for x,y,r in roses for i in range(6)]); lay('r2',lambda m,a,b:[fill(m,petal(x,y,r*.70,i*2*np.pi/5+.8,.56)*W+[a,b]) for x,y,r in roses for i in range(5)]); lay('r3',lambda m,a,b:[fill(m,petal(x,y,r*.40,i*2*np.pi/4,.6)*W+[a,b]) for x,y,r in roses for i in range(4)])
    lay('rl',lambda m,a,b:[line(m,petal(x,y,r*q,i*2*np.pi/n+o,.55)[2:15]*W+[a,b],1.5*SS) for x,y,r in roses for q,n,o in((1.,6,.3),(.7,5,.8),(.4,4,0)) for i in range(n)])
    blue=[(.74,.14),(.24,.14),(.18,.60),(.68,.60),(.44,.46),(.94,.46),(.30,.92),(.80,.92),(.20,.24),(.70,.26)]; lay('b1',lambda m,a,b:[cv2.circle(m,(int((x+.017*math.cos(t))*W+a),int((y+.017*math.sin(t))*W+b)),int(.0125*W),255,-1,AA) for x,y in blue for t in np.linspace(0,2*np.pi,6)[:-1]]); lay('b2',lambda m,a,b:[cv2.circle(m,(int(x*W+a),int(y*W+b)),int(.0075*W),255,-1,AA) for x,y in blue])
    c=np.ones((N,N,3),'f4')*lin('#EADFC6'); D={k:down(v,SS) for k,v in L.items()}
    for k,h,o in(('stem','#7C8A5A',1),('leaf','#71875C',1),('leaf2','#93A274',1),('vein','#56694A',.55),('r1','#D79C98',1),('r2','#C67A7A',1),('r3','#A9545C',1),('rl','#8F4550',.5),('b1','#7488A8',1),('b2','#D9B45A',1)): c=mix(c,(D[k].astype('f4')/255*o),lin(h))
    y,x=np.mgrid[:N,:N]; wv=(np.sin(2*np.pi*x*240/N)*.5+.5)*.05+(np.sin(2*np.pi*y*200/N)*.5+.5)*.07; c*=(1.05-wv+.03*noise(N,120,71,1.,.2)*.5)[...,None]; save('of_cret.jpg',c)

def tufts(c,N,M,seed,n=96,k=.16):
    y,x=np.mgrid[:M,:N]; t=(np.sin(np.pi*x*n*2/N)**2*np.sin(np.pi*y*n*2*M/N/M)**2) if 0 else (.5+.5*np.sin(2*np.pi*x*n/N))*(.5+.5*np.sin(2*np.pi*y*n*(M/N)/M)); return c*(1-k+k*1.6*t+.05*noise(M,70,seed,m=N)+.03*noise(M,5,seed+1,m=N))[...,None]
if on('rug'):   # bedside rug, Axminster in a Persian manner: 2.25 x 4.5 ft
    N,M=512,1024; SS=2; W,H=N*SS,M*SS; c=np.ones((H,W,3),'f4')*lin('#6E2424'); px=W/2.25; pt=lambda u,v:(np.array([u,v],float).T+[1.125,2.25])*px
    def box_(q,col): x0,x1,y0,y1=1.125-q,-1.125+q,2.25-q,-2.25+q; c[int((q)*px):int(H-q*px),int(q*px):int(W-q*px)]=lin(col)
    for q,k in((0,'#1F2A3E'),(.10,'#CDB98C'),(.125,'#1F2A3E'),(.36,'#CDB98C'),(.385,'#6E2424')): box_(q,k)
    m=np.zeros((H,W),'u1'); g=np.zeros((H,W),'u1'); b=np.zeros((H,W),'u1'); e=np.zeros((H,W),'u1')
    def flower(M_,u,v,r,n=8,a=0): [fill(M_,pt(u+r*.62*math.cos(t+a)+r*.34*np.cos(np.linspace(0,6.28,14)),v+r*.62*math.sin(t+a)+r*.34*np.sin(np.linspace(0,6.28,14)))) for t in np.linspace(0,2*np.pi,n+1)[:-1]]
    per=[(s*.885,v) for s in(-1,1) for v in np.arange(-1.95,2.0,.325)]+[(u,s*2.01) for s in(-1,1) for u in np.arange(-.65,.7,.325)]
    for i,(u,v) in enumerate(per): flower(m if i%2 else g,u,v,.095,6 if i%2 else 8); cv2.circle(e,tuple(int(q) for q in pt(u,v)),int(.028*px),255,-1,AA)
    med=[(math.cos(t)*(.50+.05*math.cos(8*t)),math.sin(t)*(.86+.08*math.cos(8*t))) for t in np.linspace(0,2*np.pi,160)]; fill(b,pt(*np.array(med).T)); line(m,pt(*np.array(med).T),.022*px,closed=True)
    for s in(-1,1): fill(b,pt([0,.13,0,-.13],[s*1.0,s*1.16,s*1.38,s*1.16])); line(m,pt([0,.13,0,-.13],[s*1.0,s*1.16,s*1.38,s*1.16]),.018*px,closed=True); flower(g,0,s*1.18,.07,5)
    flower(m,0,0,.24,8); flower(g,0,0,.14,8,.4); cv2.circle(e,tuple(int(q) for q in pt(0,0)),int(.05*px),255,-1,AA)
    for sx in(-1,1):
        for sy in(-1,1):
            q=crom([(sx*.64,sy*1.74),(sx*.40,sy*1.62),(sx*.52,sy*1.36),(sx*.62,sy*1.05),(sx*.60,sy*.72)],10); line(g,pt(*q.T),.018*px); [flower(m,*q[i],.058,6) for i in(0,12,24,34)]; [flower(g,q[i][0]-sx*.09,q[i][1],.036,5) for i in(6,18,30)]
            q=crom([(sx*.20,sy*.92),(sx*.30,sy*1.28),(sx*.16,sy*1.58)],10); line(g,pt(*q.T),.014*px); [flower(m,*q[i],.045,5) for i in(8,19)]
            flower(m,sx*.27,sy*.40,.07,6); flower(g,sx*.13,sy*.62,.05,6)
    for k,h in((b,'#25334B'),(g,'#7F8C62'),(m,'#D2BE93'),(e,'#A9583C')): c=mix(c,k,lin(h))
    c=down(c,SS); lo=cv2.resize(cv2.resize(c,(N//4,M//4),interpolation=cv2.INTER_AREA),(N,M),interpolation=cv2.INTER_NEAREST); save('of_rug.jpg',tufts(c*.45+lo*.55,N,M,81,108,.20))
if on('cap'):   # captain's sitting room: Brussels body carpet, 27 in wide, small trellis and rosette on moss green
    N=1024; SS=2; W=N*SS; n=4
    def tr(m,a,b):
        for i in range(-1,2*n+1): T=np.linspace(0,1,120); [line(m,np.c_[T,(i/n+s*T+.012*np.sin(T*2*np.pi*n*2))]*W+[a,b],5*SS) for s in(1,-1)] if (a==0 and b==0) else 0
    t1=np.zeros((W,W),'u1')
    for i in range(-n-1,2*n+2): T=np.linspace(-.02,1.02,200); [line(t1,np.c_[T,i/n+s*T+.010*np.sin(T*2*np.pi*n*2)]*W,5*SS) for s in(1,-1)]
    C1=[(i/n,j/n) for i in range(n) for j in range(n)]; C2=[((i+.5)/n,(j+.5)/n) for i in range(n) for j in range(n)]; C0=[((i+.5)/n,j/n) for i in range(n) for j in range(n)]+[(i/n,(j+.5)/n) for i in range(n) for j in range(n)]
    def fl(P,r,k,q): return lambda m,a,b:[cv2.ellipse(m,(int((x+r*.6*math.cos(t))*W+a),int((y+r*.6*math.sin(t))*W+b)),(int(r*q*W),int(r*q*.62*W)),math.degrees(t),0,360,255,-1,AA) for x,y in P for t in np.linspace(0,2*np.pi,k+1)[:-1]]
    ros=wrapd(W,fl(C0,.030,8,.5)); eye=wrapd(W,lambda m,a,b:[cv2.circle(m,(int(x*W+a),int(y*W+b)),int(.009*W),255,-1,AA) for x,y in C0]); sm=wrapd(W,fl(C1+C2,.013,4,.62))
    c=np.ones((W,W,3),'f4')*lin('#3F4B35'); c=mix(c,t1,lin('#6C7650')); c=mix(c,sm,lin('#B79F6B')); c=mix(c,ros,lin('#8E3B34')); c=mix(c,eye,lin('#D8C79A')); c=down(c,SS); lo=cv2.resize(cv2.resize(c,(N//4,N//4),interpolation=cv2.INTER_AREA),(N,N),interpolation=cv2.INTER_NEAREST); c=tufts(c*.4+lo*.6,N,N,91,200,.20); c[:,:3]*=.80; c[:,-3:]*=.80; save('of_cap.jpg',c)
if on('rep'):   # red rep with a woven trellis, captain's easy chairs
    N=512; SS=4; W=N*SS; n=4; t=np.zeros((W,W),'u1')
    for i in range(-n-1,2*n+2): [line(t,np.array([(0,i/n),(1,i/n+s)])*W,6*SS) for s in(1,-1)]
    d=wrapd(W,lambda m,a,b:[fill(m,np.array([(x-.030,y),(x,y-.030),(x+.030,y),(x,y+.030)])*W+[a,b]) for i in range(n) for j in range(n) for x,y in(((i+.5)/n,j/n),(i/n,(j+.5)/n))]); c=np.ones((W,W,3),'f4')*lin('#8E3A36'); c=mix(c,t,lin('#6A2424')); c=mix(c,d,lin('#C08A62')); c=down(c,SS); y=np.mgrid[:N,:N][0]; c*=(.86+.18*(np.sin(2*np.pi*y*64/N)*.5+.5)+.03*noise(N,60,95,.2,1.))[...,None]; save('of_rep.jpg',c)
if on('blank'):   # cream wool blanket, pale blue monogram and end stripes: whole blanket end, 4 ft (u) x 2 ft (v)
    N=1024; M=512; c=np.ones((M,N,3),'f4')*lin('#E7DDC7'); m=np.zeros((M,N),'u1')
    for y,w in((392,10),(418,22),(444,10)): cv2.line(m,(0,y),(N,y),255,w)
    im=Image.new('L',(N,M),0); d=ImageDraw.Draw(im); f=font('Baskerville.ttc',150,1); d.text((N/2-46,196),'W',255,font=f,anchor='mm'); d.text((N/2+4,214),'S',255,font=f,anchor='mm'); d.text((N/2+58,196),'L',255,font=f,anchor='mm'); d.ellipse((N/2-150,56,N/2+150,356),outline=255,width=7); m=np.maximum(m,np.array(im)); c=mix(c,blur(m,1.2)/255*.92,lin('#8FA6BC')); c*=(1+.07*noise(M,60,98,1.,1.,m=N)+.05*noise(M,14,99,m=N))[...,None]; save('of_blank.jpg',c)

if on('chart'):   # track chart of the North Atlantic, Mercator, 78 W to 2 E, 36 N to 56 N. Coasts drawn from memory of their latitudes and longitudes, good to about a quarter of a degree
    W,H=2048,1024; SS=2; X0,X1=-79.,3.; my=lambda la:math.log(math.tan(math.pi/4+math.radians(la)/2)); s=(W-80)/(X1-X0); hh=(my(57.2)-my(34.5))*180/math.pi*s; k=min(1,(H-80)/hh); X=lambda lo:(40+(lo-X0)*s)*SS; Yc=lambda la:(H/2+(my(46.8)-my(la))*180/math.pi*s)*SS
    im=Image.new('RGB',(W*SS,H*SS),(236,226,203)); d=ImageDraw.Draw(im); INK=(52,46,42); P=lambda L:[(X(b),Yc(a)) for a,b in L]
    NA=[(57.5,-61.8),(56,-60.5),(54,-57),(52.3,-55.7),(51.5,-57),(50.2,-61),(50.2,-66.4),(48.9,-69),(48.4,-69.3),(49.2,-66),(48.8,-64.2),(47.9,-65.2),(47.1,-65),(46.1,-63.8),(45.8,-62.6),(45.65,-61.5),(46.3,-61.3),(47.03,-60.4),(45.95,-59.8),(45.3,-61),(44.6,-63.5),(43.4,-65.6),(43.8,-66.15),(44.7,-65.8),(45.4,-64.4),(45.2,-66),(44.9,-67),(44.25,-68.3),(44.1,-69),(43.6,-70.2),(42.65,-70.6),(42.3,-71),(41.8,-70.5),(42.05,-70.2),(41.7,-69.95),(41.5,-70.8),(41.4,-71.4),(41.25,-72.9),(40.8,-73.7),(41.07,-71.85),(40.6,-73.5),(40.45,-74),(39.75,-74.1),(38.93,-74.9),(39.3,-75.4),(38.8,-75.1),(37.9,-75.35),(37.1,-75.97),(38.6,-76.3),(36.93,-76),(35.25,-75.5),(34.6,-76.6),(33.5,-79.5),(33.5,-82),(57.5,-82)]
    NF=[(46.65,-53.07),(46.82,-54.2),(47.25,-53.97),(46.87,-55.7),(47.5,-55.2),(47.55,-56),(47.55,-57.4),(47.62,-59.3),(48.4,-58.6),(49.1,-58.2),(50.7,-57.3),(51.5,-56),(51.64,-55.42),(50,-56.6),(49.6,-55.5),(49.7,-54.2),(49.25,-53.5),(48.7,-53.08),(48.2,-53.4),(47.8,-52.79),(47.52,-52.62)]
    IR=[(55.38,-7.37),(55.22,-6.15),(54.65,-5.5),(54,-6.1),(53.35,-6.1),(52.17,-6.36),(52.12,-6.93),(51.8,-8.25),(51.6,-8.53),(51.42,-9.5),(51.45,-9.82),(51.6,-10.2),(52.1,-10.47),(52.6,-9.9),(53.2,-9.3),(53.4,-10.23),(53.97,-10.2),(54.3,-10),(54.3,-8.6),(54.65,-8.75),(55.15,-8.28)]
    GB=[(50.07,-5.72),(49.96,-5.2),(50.22,-3.64),(50.6,-3.4),(50.51,-2.46),(50.7,-1.9),(50.58,-1.3),(50.73,-.79),(50.74,.25),(50.9,.97),(51.13,1.37),(51.5,.7),(52.1,1.6),(52.9,1.3),(52.9,.2),(54.1,-.1),(55,-1.4),(55.8,-2),(56,-3.2),(57.5,-1.8),(57.5,-5.8),(56,-5.6),(55.3,-5.75),(55.6,-4.7),(54.63,-4.86),(54.9,-3.4),(54.5,-3.6),(54.1,-2.9),(53.4,-3.05),(53.3,-4.65),(52.76,-4.8),(52.3,-4.2),(52.03,-5.07),(51.9,-5.3),(51.55,-4.3),(51.4,-3.2),(51.6,-2.7),(51.2,-4.1),(51.02,-4.53),(50.55,-5.04)]
    FR=[(51.05,3.6),(51.05,2),(50.87,1.58),(49.93,1.08),(49.5,.1),(49.35,-1.1),(49.7,-1.27),(49.66,-1.62),(49.73,-1.94),(48.84,-1.6),(48.65,-2),(48.87,-3),(48.46,-5.1),(47.8,-4.37),(47.3,-3.2),(47.2,-2.2),(46.15,-1.25),(45.6,-1.2),(43.45,-1.6),(43.47,-3.8),(43.77,-7.9),(42.9,-9.27),(42.1,-8.9),(41.15,-8.7),(38.78,-9.5),(37.02,-9),(37,-7),(36,-5.6),(36.7,-3),(37.6,-.8),(39,0),(41,1),(42.5,3.6)]
    AZ=[[(38.6,-28.8),(38.6,-28.3),(38.35,-28.2),(38.4,-28.7)],[(37.9,-25.85),(37.85,-25.1),(37.7,-25.2),(37.75,-25.8)],[(39.5,-31.3),(39.5,-31.1),(39.35,-31.2)],[(38.8,-27.4),(38.75,-27),(38.6,-27.2)]]
    for L in(NA,NF,IR,GB,FR,*AZ):
        q=P(L)
        for w,cc in((22*SS,(223,213,190)),(9*SS,(214,203,178))): d.line(q+[q[0]],fill=cc,width=w,joint='curve')
        d.polygon(q,fill=(226,214,184)); d.line(q+[q[0]],fill=INK,width=2*SS,joint='curve')
    for lo in range(-78,3,2): d.line([(X(lo),Yc(57)),(X(lo),Yc(35))],fill=(120,110,98) if lo%10==0 else (190,179,158),width=SS)
    for la in range(36,57): d.line([(X(X0),Yc(la)),(X(X1),Yc(la))],fill=(120,110,98) if la%5==0 else (190,179,158),width=SS)
    x0,x1,y0,y1=X(-78.6),X(2.6),Yc(56.6),Yc(35.2)
    for o in(0,14): d.rectangle((x0-o*SS,y0-o*SS,x1+o*SS,y1+o*SS),outline=INK,width=2*SS)
    for lo in np.arange(-78,2.5,.5): d.rectangle((X(lo),y1+3*SS,X(lo+.25),y1+9*SS),fill=INK); d.rectangle((X(lo),y0-9*SS,X(lo+.25),y0-3*SS),fill=INK)
    f=font('Times New Roman.ttf',15*SS); f2=font('Times New Roman Italic.ttf',19*SS); f3=font('Times New Roman.ttf',34*SS); f4=font('Times New Roman.ttf',9*SS)
    for lo in range(-75,1,5): d.text((X(lo),y1-14*SS),f'{abs(lo)}°',INK,font=f,anchor='mm')
    for la in range(36,57,2): d.text((X(-77.6),Yc(la)-9*SS),f'{la}°',INK,font=f,anchor='mm')
    for t,la,lo in(('Newfoundland',48.9,-56),('Nova Scotia',45.3,-63.6),('Ireland',53.3,-8),('France',47,1),('England',52.4,-1.4),('Spain',42,-5)): d.text((X(lo),Yc(la)),t,INK,font=f2 if t!='Nova Scotia' else f,anchor='mm')
    for t,la,lo in(('Cape Race',46.25,-51.7),('Cape Cod',42.2,-68.2),('Sandy Hook',40.1,-72.2),('Fastnet',50.9,-11.6),('Bishop Rock',49.3,-7.6),('Cherbourg',50,-2.9),('Queenstown',51.2,-7.2),('Grand Banks',45.2,-51.2),('Azores',39.3,-27.4),('Sable I.',44.3,-59.4)): d.text((X(lo),Yc(la)),t,INK,font=f,anchor='mm')
    d.text((X(-30),Yc(54.4)),'NORTH  ATLANTIC  OCEAN',INK,font=f3,anchor='mm'); d.text((X(-30),Yc(53.1)),'Track Chart for Steam Vessels',INK,font=f2,anchor='mm'); r=np.random.default_rng(3)
    for _ in range(560):   # soundings, thickest on the banks
        a=r.integers(3); la,lo=(r.normal(45.3,1.6),r.normal(-51.5,2.2)) if a==0 else (r.normal(43.3,1.2),r.normal(-64,4)) if a==1 else (r.normal(49.5,2),r.normal(-8.5,2.6))
        if 36<la<56 and -76<lo<1: d.text((X(lo),Yc(la)),str(int(r.integers(22,190))),(96,88,80),font=f4,anchor='mm')
    for cx,cy,R_ in((-38,40.3,92),(-19,41.6,70),(-60.5,38.6,64)):
        q=(X(cx),Yc(cy)); [d.ellipse((q[0]-R_*SS*g,q[1]-R_*SS*g,q[0]+R_*SS*g,q[1]+R_*SS*g),outline=INK,width=SS) for g in(1,.9,.55)]
        for i in range(128):
            a=i*2*np.pi/128; g=1 if i%16==0 else .82 if i%4==0 else .90; d.line([(q[0]+math.sin(a)*R_*SS*.98*(g if i%16 else 0),q[1]-math.cos(a)*R_*SS*.98*(g if i%16 else 0)),(q[0]+math.sin(a)*R_*SS,q[1]-math.cos(a)*R_*SS)],fill=INK,width=SS)
        d.polygon([(q[0],q[1]-R_*SS*1.16),(q[0]-7*SS,q[1]-R_*SS*.98),(q[0]+7*SS,q[1]-R_*SS*.98)],fill=INK)
    PEN=(44,58,96); gc=[]; a0,b0,a1,b1=[math.radians(v) for v in(51.25,-9.6,42.,-47.)]; v0=np.array([math.cos(a0)*math.cos(b0),math.cos(a0)*math.sin(b0),math.sin(a0)]); v1=np.array([math.cos(a1)*math.cos(b1),math.cos(a1)*math.sin(b1),math.sin(a1)]); om=math.acos(v0@v1)
    for t in np.linspace(0,1,40): v=(math.sin((1-t)*om)*v0+math.sin(t*om)*v1)/math.sin(om); gc.append((math.degrees(math.asin(v[2])),math.degrees(math.atan2(v[1],v[0]))))
    d.line(P([(50.7,-1.4),(49.75,-1.65),(49.95,-5.4),(51.75,-8.2),(51.25,-9.6)]+gc+[(41.0,-60.),(40.6,-69.6),(40.45,-73.8)]),fill=PEN,width=2*SS)
    for la,lo in((50.1,-20.7),(47.4,-33.2),(43.0,-44.5)): q=(X(lo),Yc(la)); d.ellipse((q[0]-5*SS,q[1]-5*SS,q[0]+5*SS,q[1]+5*SS),outline=PEN,width=2*SS)
    for lo in(-49,-49.8,-50.4,-51): q=(X(lo),Yc(42)); [d.line([(q[0]-4*SS,q[1]-g*4*SS),(q[0]+4*SS,q[1]+g*4*SS)],fill=(150,52,40),width=2*SS) for g in(1,-1)]
    d.text((X(-50),Yc(41.35)),'ice',(150,52,40),font=font('SnellRoundhand.ttc',22*SS),anchor='mm')
    c=(np.asarray(im.resize((W,H),Image.LANCZOS)).astype('f4')/255)**2.2; c*=(1+.02*noise(H,4,5,m=W)+.012*noise(H,200,6,m=W))[...,None]; save('of_chart.jpg',c,94)

if on('atlas'):
    N=2048; SS=2; im=Image.new('RGB',(N*SS,N*SS),(28,26,25)); d=ImageDraw.Draw(im); AT={}; INK=(38,32,30); BK=(27,25,24); WH=(214,209,196); T=lambda *a:tuple(int(round(v*SS)) for v in a)
    def cell(n,x,y,w,h,bg=None):
        AT[n]=(x,y,w,h)
        if bg: d.rectangle(T(x,y,x+w,y+h),fill=bg)
        return x,y,w,h
    def txt(x,y,s,f,c=INK,a='mm',**k): d.text(T(x,y),s,c,font=f,anchor=a,**k)
    F=lambda n,s,i=0:font(n,s*SS,i); TNR='Times New Roman.ttf'; TNB='Times New Roman Bold.ttf'; SN='SnellRoundhand.ttc'; CG='Copperplate.ttc'; GS='GillSans.ttc'; BS='Baskerville.ttc'
    def arcs(s,f,cx,cy,r,a0,a1,c,inside=False):   # lettering round a circle, angles clockwise from the top
        n=len(s);
        for i,ch in enumerate(s):
            a=a0+(a1-a0)*(i+.5)/n; b=f.getbbox('M'); q=int((b[3]-b[1])*2.4)+8; g=Image.new('L',(q,q),0); ImageDraw.Draw(g).text((q/2,q/2),ch,255,font=f,anchor='mm'); g=g.rotate(-math.degrees(a)+(180 if inside else 0),resample=3); im.paste(c,(int(cx*SS+math.sin(a)*r*SS-q/2),int(cy*SS-math.cos(a)*r*SS-q/2)),g)
    # clock faces, hands are modelled
    for n,x,w,mk in(('clock',0,512,None),('clock2',512,384,'MAGNETA')):
        cell(n,x,0,w,w,(240,236,224)); c=x+w/2; r=w/2; [d.ellipse(T(c-r*q,r-r*q,c+r*q,r+r*q),outline=INK,width=int(r*.008*SS)) for q in(.955,.90)]
        for i in range(60):
            a=i*math.pi/30; q=.90; p=.955; d.line(T(c+math.sin(a)*r*q,r-math.cos(a)*r*q,c+math.sin(a)*r*p,r-math.cos(a)*r*p),fill=INK,width=int(r*(.028 if i%5==0 else .010)*SS))
        for i,s in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
            a=i*math.pi/6; f=F(TNB,r*.235); b=f.getbbox(s); q=int(max(b[2],b[3])*1.7); g=Image.new('L',(q,q),0); ImageDraw.Draw(g).text((q/2,q/2),s,255,font=f,anchor='mm'); g=g.resize((int(q*.78),q)).rotate(-math.degrees(a),resample=3,expand=True); im.paste(INK,(int((c+math.sin(a)*r*.735)*SS-g.width/2),int((r-math.cos(a)*r*.735)*SS-g.height/2)),g)
        if mk: txt(c,r*.72,mk,F(CG,r*.085)); txt(c,r*1.30,'LONDON',F(CG,r*.055))
    # wall chart of ships expected in range, North Atlantic
    x,y,w,h=cell('comm',900,0,760,512,(232,224,204)); txt(x+w/2,24,'MARCONI TELEGRAPH-COMMUNICATION CHART',F(TNB,19)); txt(x+w/2,46,'NORTH ATLANTIC.   APRIL, 1912',F(TNR,15)); gx0,gx1,gy0,gy1=x+44,x+w-44,64,h-34
    for i in range(31): q=gy0+(gy1-gy0)*i/30; d.line(T(gx0,q,gx1,q),fill=(168,158,138),width=1 if i%5 else SS); (txt(gx0-14,q,str(i or 1),F(TNR,9)) if i%5==0 else 0)
    for i in range(15): q=gx0+(gx1-gx0)*i/14; d.line(T(q,gy0,q,gy1),fill=(168,158,138),width=SS if i%2 else 1); txt(q,gy1+11,f'{i*5+3}°',F(TNR,9))
    r=np.random.default_rng(5)
    for i in range(64):
        t=r.uniform(-6,30); sp=r.uniform(5.2,10); a=(gx0,gy0+(gy1-gy0)*t/30); b=(gx1,gy0+(gy1-gy0)*(t+sp)/30); a,b=(a,b) if i%2 else ((gx1,a[1]),(gx0,b[1])); lo,hi=sorted(((a[1],a[0]),(b[1],b[0]))); f0=max(0,(gy0-lo[0])/(hi[0]-lo[0])); f1=min(1,(gy1-lo[0])/(hi[0]-lo[0]))
        if f1>f0: d.line(T(lo[1]+(hi[1]-lo[1])*f0,lo[0]+(hi[0]-lo[0])*f0,lo[1]+(hi[1]-lo[1])*f1,lo[0]+(hi[0]-lo[0])*f1),fill=INK if i%3 else (120,44,36),width=SS)
    d.rectangle(T(gx0,gy0,gx1,gy1),outline=INK,width=2*SS)
    # half-moon meters of the switchboard: white lower... scale on a dark face
    for i,(s,m) in enumerate((('AMPERES',80),('VOLTS',150),('AMPERES',40),('VOLTS',500))):
        x,y,w,h=cell(f'met{i}',1664+(i%2)*192,(i//2)*192,188,188,(24,23,22)); c=x+w/2; q=y+h/2; d.pieslice(T(c-84,q-84,c+84,q+84),0,180,fill=(238,233,220)); d.ellipse(T(c-86,q-86,c+86,q+86),outline=(120,96,56),width=5*SS); txt(c,q-28,s,F(GS,14),WH); d.line(T(c-84,q,c+84,q),fill=(120,96,56),width=2*SS)
        for j in range(41): a=math.pi*(.06+.88*j/40); r0,r1=72,(58 if j%10==0 else 65); d.line(T(c-math.cos(a)*r0,q+math.sin(a)*r0,c-math.cos(a)*r1,q+math.sin(a)*r1),fill=INK,width=SS*(2 if j%10==0 else 1)); (txt(c-math.cos(a)*46,q+math.sin(a)*46,str(int(m*j/40)),F(GS,11)) if j%10==0 else 0)
        a=math.pi*(.06+.88*(.62,.70,.55,.66)[i]); d.line(T(c-math.cos(a)*10,q+math.sin(a)*10,c-math.cos(a)*70,q+math.sin(a)*70),fill=(150,40,30),width=2*SS)
    # message forms, 8 3/4 x 5 3/4 in
    def form(n,x,y,lines=None,off='R.M.S. "TITANIC"  OFFICE',to='',hand=SN):
        x,y,w,h=cell(n,x,y,480,316,(236,229,209)); d.rectangle(T(x+8,y+8,x+w-8,y+h-8),outline=INK,width=SS); txt(x+w/2,y+22,"THE MARCONI INTERNATIONAL MARINE COMMUNICATION COMPANY, LTD.",F(TNB,11.5)); txt(x+w/2,y+36,'WATERGATE HOUSE, YORK BUILDINGS, ADELPHI, LONDON, W.C.',F(TNR,8.5)); txt(x+18,y+52,'No.',F(TNR,10),a='lm'); txt(x+w/2,y+53,off,F(TNB,12)); txt(x+w-70,y+52,'19 12.',F(TNR,10),a='lm'); d.line(T(x+8,y+64,x+w-8,y+64),fill=INK,width=SS); d.line(T(x+w-150,y+64,x+w-150,y+124),fill=INK,width=SS); d.line(T(x+8,y+94,x+w-150,y+94),fill=INK,width=SS)
        [d.line(T(q,y+64,q,y+94),fill=INK,width=SS) for q in(x+90,x+170,x+240)]
        for q,s in((x+14,'Prefix'),(x+96,'Code'),(x+176,'Words'),(x+246,'Office of Origin')): txt(q,y+72,s,F(TNR,8),a='lm')
        for i,s in enumerate(('Marconi Charge','Other Line Charge','Delivery Charge','Total')): txt(x+w-144,y+73+i*13,s,F(TNR,8),a='lm'); d.line(T(x+w-70,y+78+i*13,x+w-14,y+78+i*13),fill=(120,112,100),width=1)
        txt(x+14,y+103,'Service Instructions',F(TNR,8),a='lm'); d.line(T(x+8,y+124,x+w-8,y+124),fill=INK,width=SS); txt(x+16,y+138,'To',F(TNB,12),a='lm')
        for i in range(7): d.line(T(x+16,y+148+i*23,x+w-16,y+148+i*23),fill=(150,140,122),width=1)
        txt(x+w/2,y+h-14,'READ THE CONDITIONS PRINTED ON THE BACK OF THE FORM.',F(TNR,8)); q=(44,48,84)
        if to: txt(x+48,y+137,to,F(hand,19),q,'lm')
        for i,s in enumerate(lines or ()): txt(x+30+(i%2)*4,y+160+i*23,s,F(hand,19),q,'lm')
    form('form0',0,512); form('form1',480,512,['Arriving New York Wednesday','fine passage all well','love to everyone'],to='Mother')
    form('form2',960,512,['Westbound steamers report bergs growlers','and field ice in 42° N from 49° to 51° W','12th April    Compliments','                                            Barr'],to='Captain  "Titanic"')
    x,y,w,h=cell('pv',1440,512,296,470,(233,226,208)); txt(x+w/2,y+18,"PROCÈS-VERBAL",F(TNB,14)); txt(x+w/2,y+34,'R.M.S. "TITANIC"        CODE  M.G.Y.',F(TNR,9)); X_=[x+10,x+62,x+112,x+162,x+w-10]
    [d.line(T(q,y+46,q,y+h-12),fill=INK,width=SS) for q in X_]; [d.line(T(x+10,y+46+i*18,x+w-10,y+46+i*18),fill=(150,140,122) if i>1 else INK,width=1 if i>1 else SS) for i in range(24)]
    for q,s in zip(X_,('Time','From','To','Communications')): txt(q+4,y+55,s,F(TNR,9),a='lm')
    r=np.random.default_rng(12); C=['MGY','MKC','MCE','MPA','MRA','MWL','DFT','MBC','MGN']; S=['T.R.  strength good','Nil here','Sent 4 msgs','Rec 2 msgs','Q.R.M. from land stn','Exchange time rush','Stand by','G.M.  position given','Calling, no reply','Sent 1 S.G.']; hh=8*60+5
    for i in range(20): hh+=int(r.integers(4,24)); a=C[int(r.integers(1,9))]; [txt(q+5,y+73+i*18,s,F(SN,12.5),(44,48,84),'lm') for q,s in zip(X_,(f'{hh//60}.{hh%60:02d}',*(('MGY',a) if i%2 else (a,'MGY')),S[int(r.integers(10))]))]
    x,y,w,h=cell('notice',1740,512,300,412,(238,232,216)); txt(x+w/2,y+26,"MARCONI'S WIRELESS",F(TNB,17)); txt(x+w/2,y+46,'TELEGRAPH COMPANY, LTD.',F(TNB,14)); txt(x+w/2,y+72,'INSTRUCTIONS TO OPERATORS',F(TNB,12)); r=np.random.default_rng(2)
    for p in range(6):
        for l in range(4): yy=y+96+p*51+l*10; n=(w-40)*(1 if l<3 else r.uniform(.3,.8)); xx=x+20; xx0=xx; d.rectangle(T(xx+(8 if l==0 else 0),yy,xx+n,yy+3.2),fill=(136,128,116)); [d.rectangle(T(q,yy-1,q+2.4,yy+4),fill=(238,232,216)) for q in np.cumsum(r.uniform(9,26,24))+xx]
    # engraved ebonite of the multiple tuner: top and front
    f8=F(GS,13); x,y,w,h=cell('ttop',0,832,900,330,BK); [txt(q,154,s,f8,WH) if 0 else txt(q,y+118,s,f8,WH) for q,s in((150,'AERIAL'),(395,'INTERMEDIATE'),(640,'DETECTOR'),(835,'EARTH'))]
    [txt(330,y+212+i*17,s,f8,WH) for i,s in enumerate(("MARCONI'S WIRELESS",'TELEGRAPH CO. LTD.','LONDON'))]; txt(470,y+232,'"STD. BI."',f8,WH); txt(690,y+232,'"TUNE"',f8,WH); txt(800,y+232,'PATENT',f8,WH); txt(800,y+248,'No. 12960/07',f8,WH)
    x,y,w,h=cell('tfront',0,1166,900,240,BK)
    for c,t,n in((190,'AERIAL TUNING INDUCTANCE',22),(610,'TUNING SWITCH',24)):
        arcs(t,F(GS,10),c,y+120,64,-.058*len(t),.058*len(t),WH); [d.line(T(c+math.sin(a)*40,y+120-math.cos(a)*40,c+math.sin(a)*52,y+120-math.cos(a)*52),fill=WH,width=SS) for a in np.linspace(1.2,2*np.pi-1.2,n)]
    # condenser and switch discs
    for i,s in enumerate(('AERIAL TUNING','INTERMEDIATE TUNING','DETECTOR TUNING','')):
        x,y,w,h=cell(f'cd{i}',904+i*224,1000,220,220,BK); c=x+110; q=y+110; d.ellipse(T(c-108,q-108,c+108,q+108),fill=(150,122,74)); d.ellipse(T(c-103,q-103,c+103,q+103),fill=BK)
        for j in range(91): a=-math.pi/2+math.pi*j/90; g=(86 if j%10==0 else 92 if j%5==0 else 95); d.line(T(c+math.sin(a)*100,q-math.cos(a)*100,c+math.sin(a)*g,q-math.cos(a)*g),fill=WH,width=SS); (txt(c+math.sin(a)*77,q-math.cos(a)*77,str(j*2),F(GS,9.5),WH) if j%10==0 else 0)
        if s: arcs(s,F(GS,9.5),c,q,42,-.088*len(s),.088*len(s),WH); arcs('CONDENSER'[::-1],F(GS,10.5),c,q,40,math.pi-.7,math.pi+.7,WH,True)
    # letters for the first class doors: white enamel, blue figures
    for i,s in enumerate('TUWXYZ'): x,y,w,h=cell('L'+s,904+i*100,1226,96,96,(238,236,228)); d.ellipse(T(x+3,y+3,x+93,y+93),outline=(38,52,92),width=4*SS); txt(x+48,y+49,s,F(BS,58,1),(38,52,92))
    # engraved brass plates, letters filled with black wax
    pl=["OFFICERS' ENTRANCE",'CAPTAIN','CHIEF OFFICER','FIRST OFFICER','SECOND OFFICER','THIRD OFFICER','FOURTH OFFICER','FIFTH OFFICER','SIXTH OFFICER','CHART ROOM','PILOT','NAVIGATING ROOM',"OFFICERS' LAVATORY",'BATH ROOM','MARCONI ROOM','STEWARDS',"OFFICERS' PANTRY","OFFICERS' SMOKE ROOM",'LIFT GEAR ROOM','PRIVATE']
    for i,s in enumerate(pl):
        x,y,w,h=cell('P'+str(i),(i%3)*300,1410+(i//3)*46,296,42,(186,150,86)); f=F(GS,20,0); L=d.textlength(s,font=f)/SS; txt(x+w/2,y+h/2+1,s,f if L<270 else F(GS,20*270/L),(34,26,20)); [d.ellipse(T(q-4,y+h/2-4,q+4,y+h/2+4),fill=(120,92,48)) for q in(x+9,x+w-9)]
    # open log book, two pages
    x,y,w,h=cell('log',904,1330,620,420,(233,226,206)); d.line(T(x+w/2,y,x+w/2,y+h),fill=(150,138,116),width=3*SS); r=np.random.default_rng(9)
    for s in(0,1):
        a=x+14+s*w/2; b=a+w/2-28; txt((a+b)/2,y+20,'S.S. "TITANIC"   from SOUTHAMPTON towards NEW YORK' if s==0 else 'REMARKS        April 1912',F(TNR,10)); [d.line(T(a,y+38+i*17,b,y+38+i*17),fill=(168,150,130),width=1) for i in range(22)]
        for q in ((0,30,70,110,160,205,250) if s==0 else (0,)): d.line(T(a+q,y+34,a+q,y+h-14),fill=(168,80,70),width=SS)
        for i in range(20):
            if s==0: [txt(a+q+6,y+47+i*17,v,F(SN,12),(40,40,60),'lm') for q,v in((2,str(i%12+1)),(34,str(int(r.integers(20,23)))),(74,str(int(r.integers(0,9)))),(114,'S 62 W'),(164,('SW','WSW','W','NW')[int(r.integers(4))]),(210,str(int(r.integers(2,5)))))]
            elif i%4<2 and i<16: txt(a+8,y+47+i*17,('Fine clear weather, smooth sea','Rounds made and all correct','Light westerly wind, cloudy','Clocks altered for longitude','Boat covers examined','Compasses compared','Pumps, wells sounded','Lights burning brightly')[(i//4)*2+i%4],F(SN,14),(40,40,60),'lm')
    # calendar, barometer, picture, newspaper, books of rules
    x,y,w,h=cell('cal',1530,1226,240,300,(240,234,220)); txt(x+w/2,y+36,'APRIL',F(BS,40,1),(130,36,30)); txt(x+w/2,y+68,'1912',F(BS,22,1)); [txt(x+28+i*31,y+96,s,F(GS,13),(130,36,30) if i==0 else INK) for i,s in enumerate('SMTWTFS')]; [txt(x+28+((k+1)%7)*31,y+122+((k+1)//7)*30,str(k+1),F(BS,20,1),(130,36,30) if (k+1)%7==0 else INK) for k in range(30)]
    x,y,w,h=cell('baro',1774,1226,268,268,(240,236,224)); c,q=x+134,y+134; [d.ellipse(T(c-g,q-g,c+g,q+g),outline=INK,width=SS*2) for g in(126,104)]
    for j in range(61): a=-2.3+4.6*j/60; g=112 if j%10 else 104; d.line(T(c+math.sin(a)*124,q-math.cos(a)*124,c+math.sin(a)*g,q-math.cos(a)*g),fill=INK,width=SS*(1 if j%10 else 2)); (txt(c+math.sin(a)*92,q-math.cos(a)*92,str(28+j//20) if j%20==0 else '5',F(TNR,18 if j%20==0 else 12)) if j%10==0 else 0)
    for a,s in((-1.75,'STORMY'),(-1.0,'RAIN'),(0,'CHANGE'),(1.0,'FAIR'),(1.75,'VERY DRY')): arcs(s,F(TNB,13),c,q,70,a-.045*len(s)*1.5,a+.045*len(s)*1.5,INK)
    d.line(T(c-math.sin(.55)*24,q+math.cos(.55)*24,c+math.sin(.55)*88,q-math.cos(.55)*88),fill=(30,40,80),width=4*SS); d.ellipse(T(c-7,q-7,c+7,q+7),fill=(150,122,74))
    x,y,w,h=cell('news',1530,1530,250,350,(222,214,194)); txt(x+w/2,y+26,'The Atlantic Daily Bulletin',F('Bodoni 72.ttc',19)); d.line(T(x+10,y+42,x+w-10,y+42),fill=INK,width=2*SS); txt(x+w/2,y+52,'R.M.S. TITANIC',F(TNR,9)); r=np.random.default_rng(6)
    for co in range(3):
        for l in range(44): xx=x+12+co*78; yy=y+64+l*6.2; (d.rectangle(T(xx,yy,xx+(70 if l%11 else 46),yy+(2.2 if l%11 else 3.6)),fill=(118,110,100) if l%11 else INK) if not(co==1 and 6<l<20) else 0)
    d.rectangle(T(x+92,y+104,x+158,y+184),fill=(168,160,144)); d.polygon(T(x+96,y+170,x+154,y+170,x+150,y+156,x+140,y+156,x+138,y+136,x+110,y+136,x+108,y+156,x+98,y+156),fill=(90,84,78))
    x,y,w,h=cell('sea',1784,1498,258,190); pic=np.zeros((h*SS,w*SS,3),'f4'); yy=np.linspace(0,1,h*SS)[:,None]; sky=(yy<.55); pic[:]=np.where(sky[...,None],np.array([.72,.76,.76])*(1-.15*(1-yy/.55))[...,None]+np.array([.12,.08,.0])*(yy/.55)[...,None],np.array([.30,.42,.44])*(1.15-.5*(yy-.55)/.45)[...,None]); n1=noise(w*SS,7,21,4.,1.,m=w*SS)[:h*SS]; pic+=n1[...,None]*np.where(sky[...,None],.05,.045); hh=Image.fromarray((np.clip(pic,0,1)*255).astype('u1')); hd=ImageDraw.Draw(hh); q=lambda *a:[(a[i]*w*SS,a[i+1]*h*SS) for i in range(0,len(a),2)]
    hd.polygon(q(.24,.60,.74,.60,.80,.52,.22,.545),fill=(38,34,36)); [hd.line(q(a,.55,a,b),fill=(52,42,36),width=2*SS) for a,b in((.34,.14),(.48,.08),(.62,.16))]; [hd.polygon(q(a-l,.50-k*.115,a+l*1.15,.51-k*.115,a+l*.92,.40-k*.115,a-l*.85,.395-k*.115),fill=(236-8*k,228-6*k,206)) for a,l,n in((.34,.055,3),(.48,.065,3),(.62,.055,3)) for k in range(n)]; hd.polygon(q(.76,.50,.88,.52,.70,.24),fill=(226,218,196)); im.paste(hh,T(x,y))
    x,y,w,h=cell('book',1784,1692,258,180,(58,30,28)); d.rectangle(T(x+10,y+10,x+w-10,y+h-10),outline=(184,150,86),width=2*SS); txt(x+w/2,y+60,'INTERNATIONAL CODE',F(BS,17,1),(196,162,94)); txt(x+w/2,y+86,'OF SIGNALS',F(BS,17,1),(196,162,94))
    x,y,w,h=cell('white',1880,1880,160,160,(238,233,220)); cell('ebon',1700,1886,60,60,BK); x,y,w,h=cell('mplate',904,1756,300,60,(186,150,86)); txt(x+w/2,y+20,"MARCONI'S WIRELESS TELEGRAPH CO LTD",F(GS,13),(34,26,20)); txt(x+w/2,y+42,'LONDON   No. 1086',F(GS,13),(34,26,20))
    x,y,w,h=cell('env',1210,1756,310,190,(226,214,186)); d.line(T(x,y,x+w/2,y+h*.52,x+w,y),fill=(176,160,130),width=2*SS)
    x,y,w,h=cell('tag',904,1822,300,190,(236,230,214)); txt(x+w/2,y+30,'WHITE STAR LINE',F(BS,24,1),(130,36,30)); txt(x+w/2,y+58,'RULES AND REGULATIONS',F(BS,15,1)); [d.rectangle(T(x+20,y+78+i*11,x+w-20-(i%4==3)*90,y+81+i*11),fill=(150,142,130)) for i in range(9)]
    c=(np.asarray(im.resize((N,N),Image.LANCZOS)).astype('f4')/255)**2.2; save('of_atlas.jpg',c,95); json.dump({k:[a/N,(a+w)/N,1-(b+h)/N,1-b/N] for k,(a,b,w,h) in AT.items()},open('tex/of_atlas.json','w'),separators=(',',':'))

if on('cork'):   # pressed cork granules of about 4 mm, one repeat = 1 ft
    N=512; R=np.random.default_rng(12); n=5200; q=R.random((n,2))*N; m=np.full((3*N,3*N),255,'u1')
    for a in range(3):
        for b in range(3): m[np.clip((q[:,1]+b*N).astype(int),0,3*N-1),np.clip((q[:,0]+a*N).astype(int),0,3*N-1)]=0
    _,lab=cv2.distanceTransformWithLabels(m,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lab=lab[N:2*N,N:2*N]; t=(np.sin(lab*12.9898)*43758.5453)%1; u=(np.sin(lab*78.233)*12543.123)%1
    A,B,D=lin('#c9a677'),lin('#a98052'),lin('#5f452e'); c=A*(1-t[...,None])+B*t[...,None]; k=(u>.93)[...,None]; c=c*(1-k)+D*k; e=(cv2.Laplacian(cv2.GaussianBlur(lab.astype('f4')%977,(0,0),.6),cv2.CV_32F)!=0); c=c*(.92+.10*noise(N,40,5)[...,None]*.5); save('of_cork.jpg',cv2.GaussianBlur(c.astype('f4'),(0,0),.7))

if on('sheet') or not want:
    L=['of_mahog.jpg','of_oak.jpg','of_moq.jpg','of_quilt.jpg','of_cret.jpg','of_rug.jpg','of_cap.jpg','of_rep.jpg','of_blank.jpg','of_moq_n.png','of_quilt_n.png','of_chart.jpg']; L=[cv2.resize(cv2.imread('tex/'+n),(420,420),interpolation=cv2.INTER_AREA) for n in L if os.path.exists('tex/'+n)]; L+=[np.zeros((420,420,3),'u1')]*(-len(L)%4); cv2.imwrite('out/of_sheet.jpg',np.vstack([np.hstack(L[i:i+4]) for i in range(0,len(L),4)]),[1,90])

if on('flags'):   # ends of the rolled signal flags in the wheelhouse locker: International Code of 1901, wool bunting, hoist of canvas. 8 x 5 cells; the last four hold 36 letter plates
    C=192; S=2; BC={k:lin(v) for k,v in dict(r='#A9222B',b='#1E3673',y='#DDAA34',w='#E9E4D3',k='#24221F',c='#CDBF9C').items()}
    def flag(l,u,v):   # u from hoist to fly, v from head to foot; which colour is there
        x,y=u-.5,v-.5; r=np.hypot(x*1.3,y); f={'A':lambda:np.where(u<.5,'w','b'),'B':lambda:np.full(u.shape,'r'),'C':lambda:np.where(np.hypot((u-.35)*1.3,y)<.17,'r','w'),'D':lambda:np.where(np.hypot((u-.35)*1.3,y)<.17,'w','b'),'E':lambda:np.where(u<.33,'r',np.where(u<.66,'w','b')),
          'F':lambda:np.where((abs(y)<.10)|(abs(u-.4)<.09),'w','r'),'G':lambda:np.where(u<.5,'y','b'),'H':lambda:np.where(u<.5,'w','r'),'I':lambda:np.where(r<.27,'b','y'),'J':lambda:np.where(abs(y)<.167,'w','b'),'K':lambda:np.where(u<.5,'y','b'),'L':lambda:np.where((u<.5)==(v<.5),'y','b'),'M':lambda:np.where(abs(abs(x)-abs(y))<.12,'w','b'),
          'N':lambda:np.where((np.floor(u*4)+np.floor(v*4))%2<1,'b','w'),'O':lambda:np.where(u>v,'r','y'),'P':lambda:np.where((abs(x)<.2)&(abs(y)<.2),'w','b'),'Q':lambda:np.full(u.shape,'y'),'R':lambda:np.where((abs(x)<.09)|(abs(y)<.11),'y','r'),'S':lambda:np.where((abs(x)<.2)&(abs(y)<.2),'b','w'),'T':lambda:np.where(u<.33,'r',np.where(u<.66,'w','b')),
          'U':lambda:np.where((u<.5)==(v<.5),'r','w'),'V':lambda:np.where(abs(abs(x)-abs(y))<.12,'r','w'),'W':lambda:np.where((abs(x)<.17)&(abs(y)<.17),'r',np.where((abs(x)<.33)&(abs(y)<.33),'w','b')),'X':lambda:np.where((abs(x)<.09)|(abs(y)<.11),'b','w'),'Y':lambda:np.where((np.floor((u+v)*5)%2)<1,'y','r'),
          'Z':lambda:np.where(abs(x)>abs(y),np.where(x<0,'k','b'),np.where(y<0,'y','r')),'code':lambda:np.where((np.floor(u*5)%2)<1,'r','w'),'star':lambda:np.where(np.hypot((u-.45)*1.3,y)<.16,'w','r'),'jack':lambda:np.where((u<.5)&(v<.5),np.where((abs(u-.25)<.05)|(abs(v-.25)<.05),'r',np.where((abs(u-.25)<.09)|(abs(v-.25)<.09),'w','b')),'r'),
          'blue':lambda:np.where((u<.5)&(v<.5),np.where((abs(u-.25)<.05)|(abs(v-.25)<.05),'r',np.where((abs(u-.25)<.09)|(abs(v-.25)<.09),'w','b')),'b'),'us':lambda:np.where((u<.4)&(v<.54),'b',np.where((np.floor(v*13)%2)<1,'r','w')),'pilot':lambda:np.where((abs(x)<.32)&(abs(y)<.30),'r','w')}[l](); return f
    NAMES=[*'ABCDEFGHIJKLMNOPQRSTUVWXYZ','code','star','jack','blue','us','pilot','P','code','J','B']; LAB=[*'ABCDEFGHIJKLMNOPQRSTUVWXYZ','CODE','W.S.L.','ENSIGN','R.N.R.','U.S.A.','PILOT','P','CODE','J','B']
    N=C*S; sheet=np.zeros((5*C,8*C,3),'f4'); yy,xx=np.mgrid[0:N,0:N].astype('f4'); X=(xx+.5)/N*2-1; Y=(yy+.5)/N*2-1
    for i,l in enumerate(NAMES):
        rg=np.random.default_rng(300+i); ph=rg.uniform(0,6.28); a=np.arctan2(Y,X); wob=sum(rg.normal(0,.030/k)*np.cos(k*a+rg.uniform(0,6.28)) for k in(2,3,4,5)); r=np.hypot(X-rg.normal(0,.03),Y-rg.normal(0,.03))/.94*(1+wob); T=rg.uniform(3.0,4.1); sg=1 if i%2 else -1; r=r*(1+.045*noise(N,5,500+i)*np.clip(r*1.6,0,1)*np.clip((1.05-r)*4,0,1))
        q=r*T-sg*(a+ph)/6.2832; turn=np.floor(q); fr=q-turn; u=np.clip(1-((turn+sg*(a+ph)/6.2832+.5)/T)**2,0,1); lay=fr<.5; e=np.where(lay,fr*2,fr*2-1)   # two thick folds to each turn
        k=flag(l,u.astype('f4')*.98+.01,np.where(lay,.25,.75)+0*u); col=np.zeros((N,N,3),'f4')
        for n_,c_ in BC.items(): col[k==n_]=c_
        col[u<.035]=BC['c']; h=1-abs(e*2-1)**2.6; w=noise(N,150,900+i)*.05+noise(N,60,930+i,3.,1.)*.05; sh=.30+.70*h; lit=.94+.16*np.clip((e-.5)*2,-1,1)*(-(Y/np.maximum(r,.05))*.9-.3*(X/np.maximum(r,.05)))
        col=col*(sh*lit*(1+w))[...,None]*(1-.45*np.clip((r-.80)/.2,0,1)**2)[...,None]; col[r>1.02]*=.25; y0,x0=i//8*C,i%8*C; sheet[y0:y0+C,x0:x0+C]=down(col,S)
    im=Image.new('RGB',(4*C*4,C*4),(233,228,212)); d=ImageDraw.Draw(im); w_,h_=4*C*4/12,C*4/3
    for i,t in enumerate(LAB):
        cx,cy=(i%12+.5)*w_,(i//12+.5)*h_; f=font('Arial Narrow Bold.ttf',150 if len(t)==1 else 62); d.text((cx,cy),t,fill=(28,26,24),font=f,anchor='mm'); d.rectangle((i%12*w_+14,i//12*h_+14,(i%12+1)*w_-14,(i//12+1)*h_-14),outline=(120,104,80),width=5)
    lab=np.asarray(im.resize((4*C,C),Image.LANCZOS)).astype('f4')/255; sheet[4*C:,4*C:]=lab**2.2; save('of_flags.jpg',sheet)
