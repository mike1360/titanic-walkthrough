"""Pictures for the third class dining saloon: floor of Litosilo, painted steel, matchboarding, chair wood, table cloth, fruit, the flag on the ware, the posters and the bill of fare.
The posters are drawn here, in the manner of the time: the photograph shows which lines they were for and how large they were, not what they looked like in colour."""
import numpy as np,cv2,math,json,os
from PIL import Image,ImageDraw,ImageFont
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex','')
def noise(h,w,sy,sx,seed):   # soft noise that repeats without a seam, spread 1
    r=np.random.default_rng(seed).standard_normal((h,w)); fy=np.fft.fftfreq(h)[:,None]; fx=np.fft.fftfreq(w)[None]; n=np.fft.ifft2(np.fft.fft2(r)*np.exp(-2*(math.pi**2)*((fy*sy)**2+(fx*sx)**2))).real; n-=n.mean(); return n/n.std()
def nrm(h,k,f): gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2*k; n=np.stack([-gx,gy,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); cv2.imwrite(T+f,np.clip((n*.5+.5)*255,0,255).astype('u1')[...,::-1])
def save(a,f,q=92): cv2.imwrite(T+f,np.clip(a,0,255).astype('u1')[...,::-1],[1,q])
hx=lambda s:np.array([int(s[i:i+2],16) for i in(0,2,4)],float)
AV={}
# floor, 8 ft: a composition laid in one piece and trowelled smooth, dull red-brown, with a fine speckle of sawdust
n=2048; b=hx('85503F'); k=1+.020*noise(n,n,150,150,1)+.018*noise(n,n,34,60,2)+.022*noise(n,n,5,7,3)+.030*noise(n,n,1.1,1.1,4); a=b*k[...,None]; sp=noise(n,n,1.3,2.6,5); a=np.where((sp>2.35)[...,None],a*.80+hx('C79A78')*.20,a); a=np.where((sp<-2.5)[...,None],a*.72,a)
save(a,'d3_floor.jpg',90); nrm(.9*noise(n,n,70,90,6)*6+.35*noise(n,n,2.2,2.2,7),.10,'d3_floor_n.png'); AV['floor']=a.mean((0,1)).tolist()
# painted steel, 4 ft: enamel put on with a brush, the strokes up and down
n=1024; h=.55*noise(n,n,46,1.6,11)+.5*noise(n,n,16,5,12)+1.5*noise(n,n,60,60,13); a=hx('ECE8DD')*(1+.007*noise(n,n,120,90,14)+.004*noise(n,n,30,1.5,15))[...,None]; save(a,'d3_steel.jpg'); nrm(h,.055,'d3_steel_n.png'); AV['steel']=a.mean((0,1)).tolist()
# matchboarding, 6 boards of .355 ft across, painted: a V joint with a bead beside it
W=6*170; H=1024; x=np.arange(W)%170; d=np.minimum(x,170-x); g=-9.*np.clip(1-d/5.,0,1); q=np.abs(x-15.); bead=3.*np.sqrt(np.clip(1-(q/7.)**2,0,1)); bead-=2.6*np.clip(1-np.abs(q-8.5)/2.,0,1); hh=np.tile(g+bead,(H,1))+.35*noise(H,W,60,1.8,21)+.5*noise(H,W,40,40,22)
sh=1-.23*np.clip(1-d/3.,0,1)-.10*np.clip(1-np.abs(q-8.5)/1.8,0,1); bt=np.repeat(1+.006*np.random.default_rng(3).standard_normal(6),170); a=hx('EAE6DB')*(np.tile(sh*bt,(H,1))*(1+.006*noise(H,W,120,60,23)))[...,None]; a=cv2.resize(a,(1024,1024),interpolation=cv2.INTER_AREA); save(a,'d3_match.jpg'); nrm(cv2.resize(hh,(1024,1024),interpolation=cv2.INTER_AREA),.30,'d3_match_n.png'); AV['match']=a.mean((0,1)).tolist()
# chair wood, 4 x 2 ft, the grain along the picture: dark, stained and polished
h,w=1024,2048; g=.55*noise(h,w,3.2,260,31)+.42*noise(h,w,1.2,90,32)+.5*noise(h,w,26,420,33); t=np.clip(.5+.20*g,0,1)[...,None]; a=hx('2B1810')*(1-t)+hx('5E3823')*t; p=noise(h,w,.8,15,34); a*=(1-.22*np.clip(p-1.5,0,1))[...,None]; save(a,'d3_chair.jpg'); AV['chair']=a.mean((0,1)).tolist()
# table cloth, 4 x 4 ft: plain white linen with the creases of the press
n=1024; u=np.arange(n); L=np.zeros((n,n)); C=np.ones((n,n))
for c,ax in((512,0),(180,1),(692,1)):
    dd=(u-c).astype(float); r=2.4*np.exp(-(dd/2.2)**2)-.0; s=.018*np.exp(-((dd-3)/3.)**2)-.010*np.exp(-((dd+3)/3.)**2)
    L+=(r[:,None] if ax==0 else r[None]); C-=(s[:,None] if ax==0 else s[None])
wv=np.sin(u*2*math.pi/4)[None]*.5+np.sin(u*2*math.pi/4+1)[:,None]*.5; a=hx('F3F1EA')*(C*(1+.006*noise(n,n,.8,3,41)+.006*noise(n,n,3,.8,42)))[...,None]; save(a,'d3_cloth.jpg'); nrm(L+.10*wv+.16*noise(n,n,1,3,43)+.16*noise(n,n,3,1,44)+1.6*noise(n,n,38,46,45),.30,'d3_cloth_n.png'); AV['cloth']=a.mean((0,1)).tolist()
# fruit: apple (left half) and crust of bread (right half)
n=512; yy=np.linspace(0,1,n)[:,None]; st=noise(n,n,60,3.,51); r=np.clip(.66+.12*st+.25*np.sin(yy*3.1),0,1)[...,None]; ap=hx('B98A2E')*(1-r)+hx('6E1410')*r; e=np.clip((np.abs(yy-.5)-.40)/.10,0,1)[...,None]; ap=ap*(1-e*.7)+hx('8E8A36')*e*.7; dt=noise(n,n,1.3,1.3,52); ap=np.where((dt>2.3)[...,None],ap*.6+hx('D8B46A')*.4,ap); cr=hx('8C5C33')*(1+.10*noise(n,n,30,30,53)+.06*noise(n,n,3,3,54))[...,None]; save(np.hstack([ap,cr]),'d3_fruit.jpg'); AV['fruit']=hx('7A2A18').tolist()
# the company's flag, red with a white star, as it stands on the ware
im=Image.new('RGBA',(1024,640),(170,34,26,0)); d=ImageDraw.Draw(im); P=[(120,60),(930,230),(740,330),(930,420),(120,590)]; d.polygon(P,fill=(168,32,26,255)); d.line([(98,30),(98,620)],fill=(168,32,26,255),width=16); c=(330,325); d.polygon([(c[0]+(125 if i%2==0 else 50)*math.sin(i*math.pi/5),c[1]-(125 if i%2==0 else 50)*math.cos(i*math.pi/5)) for i in range(10)],fill=(243,240,232,255)); im.resize((256,160),Image.LANCZOS).save(T+'d3_flag.png')
# ---------------- a steamer in perspective: x to the bow, y to one side, z up from the water, feet
def rgb(s): return tuple(int(v) for v in (hx(s) if isinstance(s,str) else s))
class Sea:
    def __init__(s,w,h,S=3): s.w,s.h,s.S=w,h,S; s.im=np.zeros((h*S,w*S,3),np.uint8)
    def poly(s,P,c): cv2.fillPoly(s.im,[np.round(np.asarray(P)*16*s.S).astype(np.int32)],rgb(c),cv2.LINE_AA,4)
    def line(s,P,c,t): cv2.polylines(s.im,[np.round(np.asarray(P)*16*s.S).astype(np.int32)],False,rgb(c),max(1,int(round(t*s.S))),cv2.LINE_AA,4)
    def blend(s,mask,c): m=np.clip(mask,0,1)[...,None]; s.im[:]=(s.im*(1-m)+np.array(rgb(c))*m).astype('u1')
def sky(S,yh,top,low,cl,seed,cov=.35):
    H,W=S.im.shape[:2]; y=int(yh*S.S); t=np.linspace(0,1,y)[:,None,None]**.8; S.im[:y]=(hx(top)*(1-t)+hx(low)*t).astype('u1')
    m=.7*noise(y,W,22*S.S,75*S.S,seed)+.5*noise(y,W,8*S.S,26*S.S,seed+1); t=np.linspace(0,1,y)[:,None]
    for lv,c,k in((cov,cl[0],.75),(cov+.55,cl[1],.8),(cov+1.1,cl[2],.8)): a=np.clip((m-lv)*5,0,1)*k; S.im[:y]=(S.im[:y]*(1-a[...,None])+hx(c)*a[...,None]).astype('u1')
def sea(S,yh,far,near,dark,light,seed,n=1500):
    H,W=S.im.shape[:2]; y=int(yh*S.S); t=np.linspace(0,1,H-y)[:,None,None]**.7; S.im[y:]=(hx(far)*(1-t)+hx(near)*t).astype('u1'); r=np.random.default_rng(seed)
    for i in np.sort(r.random(n)**1.6): yy=yh+2+i*(S.h-yh); q=(yy-yh)/(S.h-yh); l=4+70*q*r.uniform(.4,1.4); x=r.uniform(-20,S.w); th=.5+5.*q*r.uniform(.4,1.2); a=[(x+l*u,yy+th*math.sin(u*math.pi)*(-.7)) for u in np.linspace(0,1,7)]+[(x+l*u,yy+th*math.sin(u*math.pi)*.45) for u in np.linspace(1,0,7)]; S.poly(a,dark if r.random()<.58 else light)
def ship(S,sp,C,Q,x0,x1,yh,smoke=None,wind=-1.,lt=(.35,.62,.70)):
    L,B,D=sp['L'],sp['B'],sp['D']; C=np.array(C,float); Q=np.array(Q,float); d=np.array([Q[0]-C[0],Q[1]-C[1],0.]); d/=np.linalg.norm(d); r=np.array([d[1],-d[0],0.]); lt=np.array(lt); lt=lt*[1,np.sign(C[1]),1]; lt/=np.linalg.norm(lt); X=lambda s:(s-.5)*L; raw=lambda P:(lambda p:np.c_[(p@r)/(p@d),-p[:,2]/(p@d)])(np.asarray(P,float).reshape(-1,3)-C)
    e=raw([(X(1),0,D),(X(0),0,D)]); f=(x1-x0)/abs(e[0,0]-e[1,0]); xc=x0-f*min(e[:,0]); pj=lambda P:raw(P)*f+[xc,yh]; sd=np.sign(C[1]); sc=lambda P:f/float((np.asarray(P,float)-C)@d)
    def face(P,c,n=None):
        P=np.asarray(P,float)
        if n is None: n=np.cross(P[1]-P[0],P[2]-P[0]); n=n/(np.linalg.norm(n)+1e-9); n=n if n@(C-P[0])>0 else -n
        elif n@(C-P.mean(0))<=0: return
        S.poly(pj(P),np.clip(hx(c)*(.60+.48*max(0.,float(n@lt)))+(6 if float(n@lt)>.6 else 0),0,255))
    hb=lambda s:B/2*(1-np.clip((s-.70)/.30,0,1)**2.0)*np.sqrt(np.clip(1-np.clip((.17-s)/.17,0,1)**2.2,0,1)); hw=lambda s:B/2*(1-np.clip((s-.60)/.39,0,1)**1.55)*(1-np.clip((.27-s)/.225,0,1)**1.7)
    fc,po=sp.get('fc',.14),sp.get('po',.10); zt=lambda s:D*(1+.20*np.clip((s-.5)/.5,0,1)**2.3+.10*np.clip((.5-s)/.5,0,1)**2.2+(fc if s>.865 else 0)+(po if s<.105 else 0)); zl=lambda s:.52*D*np.clip((.055-s)/.055,0,1)**.7
    st=np.unique(np.r_[np.linspace(0,1,54),.1049,.1051,.8649,.8651]); pt=lambda s,w:(X(s)+(sp.get('rake',0.)*D*w*(s>.93)*(s-.93)/.07),sd*(hw(s)*(1-w**.75)+hb(s)*w**.75),zl(s)+(zt(s)-zl(s))*w)
    if smoke:   # behind the ship
        m=np.zeros(S.im.shape[:2],np.float32); q=np.random.default_rng(5)
        for s in sp['fun']:
            z=sp['fz']
            for i in range(26): u=i/25; c=pj([(X(s)-wind*0+wind*u*L*.62+q.normal(0,3),-sd*u*L*.10,z+6+u**.55*L*.085+q.normal(0,3+9*u))])[0]; cv2.circle(m,(int(c[0]*S.S),int(c[1]*S.S)),max(2,int((5+u*L*.034)*sc((X(s),0,z))*S.S*q.uniform(.7,1.2))),float(.75*(1-u)**.7+.08),-1)
        S.blend(cv2.GaussianBlur(m,(0,0),2.6*S.S)*.85,smoke)
    S.poly(pj([(X(s),hb(s)*.98,zt(s)-2) for s in st]+[(X(s),-hb(s)*.98,zt(s)-2) for s in st[::-1]]),'B89A72')
    LV=[(0,.10,sp.get('boot','7E2A22'))]+[(a,b,sp.get('hull','23262C')) for a,b in((.10,.45),(.45,.80),(.80,1.))]
    for a,b in zip(st,st[1:]):
        for w0,w1,c in LV: P=[pt(a,w0),pt(b,w0),pt(b,w1),pt(a,w1)]; face(P,c)
    for w,c,t in((.94,sp.get('band','C9A24A'),1.5),(1.,'E9E4D6',1.4)): S.line(pj([pt(s,w) for s in st if s>.004]),c,t*sc((0,sd*B/2,D)))
    for w in sp.get('ports',(.60,.76)):
        for s in np.arange(.13,.90,15./L): p=pj([pt(s,w)])[0]; cv2.circle(S.im,(int(p[0]*S.S),int(p[1]*S.S)),max(1,int(1.05*sc(pt(s,w))*S.S)),rgb('D9C48E'),-1,cv2.LINE_AA)
    for s0,s1,z0,z1,q,c in sp['sup']:
        hwd=q*B/2; bow=C[0]>X(s1); xe=X(s1) if bow else X(s0); y=sd*hwd; k=max(1,int((s1-s0)*L/60))
        for i in range(k): a=X(s0+(s1-s0)*i/k); b=X(s0+(s1-s0)*(i+1)/k); face([(a,y,z0),(b,y,z0),(b,y,z1),(a,y,z1)],c)
        if bow or C[0]<X(s0): face([(xe,-hwd,z0),(xe,hwd,z0),(xe,hwd,z1),(xe,-hwd,z1)],c)
        S.line(pj([(X(s0),y,z1),(X(s1),y,z1),*([(X(s1),-y,z1)] if bow else [])]),'F6F2E6',1.1*sc((0,y,z1)))
        zz=z0+(z1-z0)*.52
        for x in np.arange(X(s0)+7,X(s1)-5,10.5): h_=(z1-z0)*.17; S.poly(pj([(x-1.7,y*1.002,zz-h_),(x+1.7,y*1.002,zz-h_),(x+1.7,y*1.002,zz+h_),(x-1.7,y*1.002,zz+h_)]),'4A5560')
    bz=sp['sup'][-1][3] if sp.get('boats') is None else sp['boats'][0]
    if sp.get('boats'):
        for s in np.arange(*sp['boats'][1]): x=X(s); y=sd*B*.47; S.poly(pj([(x-15,y,bz+7),(x-12,y,bz+2.5),(x+12,y,bz+2.5),(x+15,y,bz+7)]),'EDE6D2'); S.line(pj([(x-15,y,bz+7),(x+15,y,bz+7)]),'8A6A44',1.2*sc((x,y,bz)))
    for s,h,zb,rk in sorted(sp['mast'],key=lambda m:-abs(X(m[0])-C[0])):
        a,b=(X(s),0,zb),(X(s)-rk*h,0,zb+h); S.line(pj([a,b]),'9A7440',2.2*sc(a)); S.line(pj([b,(X(s)+(.115 if s>.5 else -.115)*L,0,zt(min(max(s+(.115 if s>.5 else -.115),0),1)))]),'3A3630',.55*sc(a)); [S.line(pj([(X(s)-rk*h*.8,0,zb+h*.8),(X(s)+o,sd*B*.42,zb)]),'3A3630',.45*sc(a)) for o in(-10,-4,4)]
    M=[(X(s)-rk*h,0,zb+h) for s,h,zb,rk in sorted(sp['mast'])]; [S.line(pj([a,b]),'4A463E',.5*sc(a)) for a,b in zip(M,M[1:])]
    for s in sorted(sp['fun'],key=lambda q:-abs(X(q)-C[0])):
        R=sp['fr']; zb=sp['fb']; z1=sp['fz']; A=np.linspace(0,2*np.pi,25); pc=lambda a,z:(X(s)-.10*(z-zb)+R*1.2*math.cos(a),R*math.sin(a),z)
        for v0,v1,c in sp['fc_']:
            for a,b in zip(A,A[1:]): m=(a+b)/2; face([pc(a,zb+(z1-zb)*v0),pc(b,zb+(z1-zb)*v0),pc(b,zb+(z1-zb)*v1),pc(a,zb+(z1-zb)*v1)],c,np.array((math.cos(m),math.sin(m),0.)))
    r2=np.random.default_rng(9)   # foam along the side and at the stem
    for s in np.linspace(.99,.03,150):
        p=pj([(X(s)+r2.normal(0,3),sd*(hw(min(s,.985))+r2.uniform(0,5)+(1-s)*10),0)])[0]; k=sc((X(s),0,0)); q=1+2.6*math.exp(-((1-s)/.05)**2)+1.2*math.exp(-(s/.08)**2); S.poly([(p[0]+k*q*r2.uniform(3,9)*math.cos(t),p[1]+k*q*r2.uniform(.7,1.7)*math.sin(t)) for t in np.linspace(0,2*np.pi,9)[:-1]],'F4F2EA' if r2.random()<.75 else 'BFD0D0')
    return pj
def star(d,c,r,col): d.polygon([(c[0]+(r if i%2==0 else r*.40)*math.sin(i*math.pi/5),c[1]-(r if i%2==0 else r*.40)*math.cos(i*math.pi/5)) for i in range(10)],fill=col)
FT='/System/Library/Fonts/Supplemental/'; 
def font(n,s):
    for f,i in dict(clar=(('SuperClarendon.ttc',5),('Rockwell.ttc',2)),copp=(('Copperplate.ttc',1),('Copperplate.ttc',0)),bod=(('Bodoni 72.ttc',2),('Didot.ttc',1)),bodi=(('Bodoni 72.ttc',1),('Baskerville.ttc',2)),grot=(('Arial Narrow Bold.ttf',0),('Arial Bold.ttf',0)))[n]:
        try: return ImageFont.truetype(FT+f,s,index=i)
        except Exception: pass
    return ImageFont.load_default(s)
def text(d,s,c,w,h,fn,col,sh=None,track=.06):   # letters fitted into a box w wide and h high round the point c
    f=font(fn,200); g=[d.textlength(ch,font=f) for ch in s]; W=sum(g)+200*track*(len(s)-1); bb=f.getbbox('H'); k=min(w/W,h/(bb[3]-bb[1])); f=font(fn,max(6,int(200*k))); g=[d.textlength(ch,font=f) for ch in s]; tr=f.size*track; x=c[0]-(sum(g)+tr*(len(s)-1))/2; bb=f.getbbox('H'); y=c[1]-(bb[1]+bb[3])/2
    for ch,q in zip(s,g):
        if sh: d.text((x+f.size*.045,y+f.size*.05),ch,font=f,fill=sh)
        d.text((x,y),ch,font=f,fill=col); x+=q+tr
def done(S,flat=1):   # flat washes and a little grain, like a printed lithograph
    a=cv2.resize(S.im,(S.w,S.h),interpolation=cv2.INTER_AREA); a=cv2.edgePreservingFilter(a,flags=1,sigma_s=7,sigma_r=.16) if flat else a; g=noise(S.h,S.w,.9,.9,77); a=a*(1+.022*g[...,None]); return Image.fromarray(np.clip(a,0,255).astype('u1'))
W_,BL='F3EFE3','20232A'
OLY=dict(L=882,B=93,D=46,fun=(.715,.585,.452,.318),fr=11.5,fb=66,fz=134,fc_=((0,.76,'CF9550'),(.76,1.,'1D1C1E')),mast=((.865,150,54,.09),(.125,150,50,.09)),sup=((.155,.805,46,55,.97,W_),(.20,.785,55,64,.95,W_),(.27,.765,64,72,.62,W_),(.725,.775,72,79,.55,W_)),boats=(64,(.24,.76,.045)),ports=(.42,.58,.74,.88))
MED=dict(L=550,B=63,D=33,fun=(.545,),fr=8.2,fb=52,fz=108,fc_=((0,.76,'CF9550'),(.76,1.,'1D1C1E')),mast=((.86,112,36,.05),(.70,112,34,.05),(.31,112,34,.05),(.145,112,36,.05)),sup=((.40,.665,33,42,.92,W_),(.43,.64,42,50,.8,W_),(.585,.635,50,57,.6,W_)),boats=(50,(.44,.63,.055)),ports=(.62,.80),band='E9E4D6')
LEY=dict(MED,fc_=((0,.72,'C4544A'),(.72,1.,'1D1C1E')),L=552,fr=8.8)
AME=dict(MED,L=535,B=63,D=34,fun=(.60,.46),fr=9.5,fz=106,fc_=((0,.58,BL),(.58,.74,'F0ECE0'),(.74,1.,BL)),mast=((.82,110,38,.10),(.24,110,36,.10)),sup=((.18,.84,34,42,.95,W_),(.30,.73,42,50,.8,W_),(.655,.71,50,57,.6,W_)),boats=(50,(.32,.70,.06)))
RED=dict(AME,L=605,B=70,D=38,fun=(.59,.47),fb=56,fz=118,fr=10,mast=((.86,118,42,.06),(.73,118,40,.06),(.28,118,40,.06),(.15,118,42,.06)),sup=((.25,.76,38,47,.95,W_),(.32,.72,47,56,.85,W_),(.64,.70,56,63,.6,W_)),boats=(56,(.34,.68,.055)))
DOM=dict(MED,L=500,B=59,fc_=((0,.52,'B23A2E'),(.52,.72,'F0ECE0'),(.72,1.,'1D1C1E')),mast=((.80,108,36,.08),(.24,108,34,.08)))
PO={}
def flagW(d,x,y,w):   # red swallow-tail with a white star
    d.polygon([(x,y),(x+w,y+w*.14),(x+w*.76,y+w*.30),(x+w,y+w*.46),(x,y+w*.60)],fill=rgb('B0251E')); star(d,(x+w*.27,y+w*.30),w*.15,rgb('F6F2E8'))
def frame_(im,b,c): ImageDraw.Draw(im).rectangle([0,0,im.width-1,im.height-1],outline=rgb(c),width=b)
# White Star Line: the great new steamer coming up at evening
S=Sea(1035,900); sky(S,560,'6E93AE','F0CF9A',('F3DDB8','EFC48E','D98F66'),3,.25); sea(S,560,'86A6A6','1F4A58','173B49','7FA8A4',4); ship(S,OLY,(640,470,34),(120,0,0),120,930,560,smoke='5B5148',wind=-1); im=done(S); d=ImageDraw.Draw(im); d.rectangle([0,0,1035,118],fill=rgb('1D2B33')); text(d,'WHITE STAR LINE',(517,60),900,64,'clar',rgb('F2E9D2')); d.rectangle([0,812,1035,900],fill=rgb('1D2B33')); text(d,'OCEAN SERVICES',(517,856),640,38,'copp',rgb('E7C98E'),track=.16); flagW(d,60,150,120); d.line([(58,146),(58,250)],fill=rgb('6A5636'),width=5); frame_(im,12,'E7D9B8'); PO['wsl']=im
# Australia via Capetown
S=Sea(690,780); sky(S,440,'3F7FA8','F6E2B0',('FBF3DC','F4DDA6','EFC57C'),13,.45); r=np.random.default_rng(2); S.poly([(0,440),(0,392),(60,372),(118,330),(150,326),(300,327),(338,330),(372,362),(430,388),(520,410),(600,424),(690,430),(690,440)],'8E93A6'); S.poly([(0,440),(0,420),(90,408),(190,416),(300,428),(420,436),(420,440)],'6E7F86'); sea(S,440,'5FA3AE','17606E','0F4C5A','8CCBC6',14); ship(S,MED,(430,-330,26),(60,0,0),70,640,440,smoke='7A6A58',wind=-1); im=done(S); d=ImageDraw.Draw(im); text(d,'WHITE STAR LINE',(345,58),560,40,'copp',rgb('FBF2DA'),track=.10); d.rectangle([0,632,690,780],fill=rgb('F1E4C2')); text(d,'AUSTRALIA',(345,676),600,56,'clar',rgb('9E2A20'),track=.05); text(d,'via CAPETOWN.',(345,740),440,34,'bod',rgb('1E3A4A'),track=.05); frame_(im,10,'F1E4C2'); PO['aus']=im
# Leyland Line: a narrow picture in a dark ground
S=Sea(456,600); sky(S,350,'7C97A0','E9DDBE',('F3EAD2','E3D2A8','C9B48A'),23,.2); sea(S,350,'7F9C96','2E5552','23443F','A9C2B4',24,900); ship(S,LEY,(620,310,24),(40,0,0),40,430,350,smoke='5A5048',wind=-1); im0=done(S); im=Image.new('RGB',(660,885),rgb('26201C')); im.paste(im0,(102,150)); d=ImageDraw.Draw(im); text(d,'LEYLAND LINE',(330,84),470,46,'clar',rgb('E9D9AE'),track=.08); text(d,'LIVERPOOL',(330,800),300,28,'copp',rgb('C9B27E'),track=.14); d.rectangle([96,144,563,755],outline=rgb('C9B27E'),width=4); PO['ley']=im
# American Line: a picture in a wide mount
S=Sea(610,330); sky(S,200,'8FB0BE','F3E6C6',('F8F0DC','EBDDBA','D8C79C'),33,.3); sea(S,200,'8DB0AC','2F6470','214E5A','B5CFC8',34,900); ship(S,AME,(300,620,26),(0,0,0),50,560,200,smoke='4E4A48',wind=-1); im0=done(S); im=Image.new('RGB',(870,555),rgb('E9E0C8')); im.paste(im0,(130,86)); d=ImageDraw.Draw(im); d.rectangle([122,78,747,423],outline=rgb('8A6A3A'),width=3); text(d,'AMERICAN LINE',(435,484),520,46,'bod',rgb('20324A'),track=.14); PO['ame']=im
# Red Star Line, a tall sheet
S=Sea(600,870); sky(S,520,'E8B36A','F7E6BE',('F9EBC8','F2CF8C','E79A56'),43,.1); sea(S,520,'D9B27A','35606A','2A4E58','E7C88E',44); ship(S,RED,(700,190,30),(150,0,0),110,500,520,smoke='6A5444',wind=-1); im=done(S); d=ImageDraw.Draw(im); d.rectangle([0,0,600,120],fill=rgb('A2241C')); text(d,'RED STAR LINE',(300,62),510,50,'clar',rgb('F7EBCB'),track=.05); d.rectangle([0,772,600,870],fill=rgb('F1E4C2')); text(d,'ANTWERP',(300,821),330,36,'copp',rgb('A2241C'),track=.18); star(d,(76,190),40,rgb('A2241C')); frame_(im,10,'F1E4C2'); PO['red']=im
# Dominion Line
S=Sea(870,600); sky(S,350,'4F7C9A','DDE6DC',('F2F2E8','DCE4E0','B9CBD0'),53,.1); S.poly([(480,350),(520,322),(600,300),(680,308),(760,286),(870,296),(870,350)],'7D8E86'); sea(S,350,'7FA6B0','1F4C66','183E56','A7C6CC',54); ship(S,DOM,(-300,480,24),(-20,0,0),130,740,350,smoke='56504C',wind=1.); im=done(S); d=ImageDraw.Draw(im); d.rectangle([0,506,870,600],fill=rgb('F1E9D2')); text(d,'DOMINION LINE',(435,554),620,52,'clar',rgb('1E3A5A'),track=.08); frame_(im,10,'F1E9D2'); PO['dom']=im
# White Star Line, a tall sheet with the steamer close by
S=Sea(660,900); sky(S,610,'2F5F86','CFE0DC',('F6F3E6','DDE6E0','B4CBD2'),63,.15); sea(S,610,'6F9CA6','123E52','0D3144','9CC2C2',64); ship(S,OLY,(560,170,30),(250,0,0),-60,600,610,smoke='4A4642',wind=-1); im=done(S); d=ImageDraw.Draw(im); d.rectangle([0,0,660,140],fill=rgb('F1E4C2')); text(d,'WHITE STAR LINE',(330,58),560,46,'clar',rgb('9E2A20'),track=.03); text(d,'ROYAL & UNITED STATES MAIL STEAMERS',(330,110),540,20,'copp',rgb('26333C'),track=.06); flagW(d,58,180,96); d.line([(56,176),(56,262)],fill=rgb('6A5636'),width=4); frame_(im,10,'F1E4C2'); PO['wsp']=im
# the bill of fare of 14 April 1912, set anew after the card that survives
S=Sea(700,320,3); sky(S,225,'A9A9A9','E4E4E4',('F0F0F0','D8D8D8','C6C6C6'),73,.4); sea(S,225,'B4B4B4','6E6E6E','5A5A5A','CFCFCF',74,700); ship(S,OLY,(560,520,34),(60,0,0),90,610,225,smoke='7E7E7E',wind=-1); g=np.asarray(done(S)).mean(-1)/255.; ink=(1-g)[...,None]; card=hx('EADFC6'); pic=Image.fromarray(np.clip(card*(1-ink*.98)+hx('1F3A78')*ink*.98,0,255).astype('u1'))
im=Image.new('RGB',(800,1250),rgb('EADFC6')); d=ImageDraw.Draw(im); BU,K=rgb('1F3A78'),rgb('23211F'); text(d,'WHITE STAR LINE.',(400,36),500,30,'clar',BU,track=.04); im.paste(pic,(50,66)); text(d,'R.M.S. "TITANIC."',(170,424),260,20,'copp',K,track=.02); text(d,'APRIL 14, 1912.',(640,424),220,20,'copp',K,track=.02); text(d,'THIRD CLASS.',(400,466),370,24,'copp',K,track=.22)
y=504
for q,ls in(('BREAKFAST.',('OATMEAL PORRIDGE & MILK','SMOKED HERRINGS, JACKET POTATOES','HAM & EGGS','FRESH BREAD & BUTTER','MARMALADE|SWEDISH BREAD','TEA|COFFEE')),('DINNER.',('RICE SOUP','FRESH BREAD|CABIN BISCUITS','ROAST BEEF, BROWN GRAVY','SWEET CORN|BOILED POTATOES','PLUM PUDDING, SWEET SAUCE','FRUIT')),('TEA.',('COLD MEAT','CHEESE|PICKLES','FRESH BREAD & BUTTER','STEWED FIGS & RICE','TEA')),('SUPPER.',('GRUEL|CABIN BISCUITS|CHEESE',))):
    text(d,q,(400,y),300,22,'copp',K,track=.08); text(d,q,(401,y),300,22,'copp',K,track=.08); y+=30
    for l in ls:
        p=l.split('|'); X_=dict([(1,(400,)),(2,(235,555)),(3,(170,390,630))])[len(p)]; [text(d,s,(x,y),600 if len(p)==1 else 260,16.5,'copp',K,track=.03) for s,x in zip(p,X_)]; y+=26.5
    y+=9
f=font('bod',22); [d.text((400-d.textlength(l,font=f)/2,y+2+i*25),l,font=f,fill=BU) for i,l in enumerate(('Any complaint respecting the Food supplied, want of attention','or incivility, should be at once reported to the Purser or Chief','Steward. For purposes of identification, each Steward wears a','numbered badge on the arm.'))]
g=noise(1250,800,90,90,81)*.010+noise(1250,800,1,1,82)*.012; im=Image.fromarray(np.clip(np.asarray(im)*(1+g[...,None]),0,255).astype('u1')); PO['menu']=im
R1=['wsl','wsp','ley','red']; R2=['aus','ame','dom']; A=Image.new('RGB',(3072,1728),(120,110,95)); J={}; x=6
def put(k,x,y,im): A.paste(im,(x,y)); J[k]=[x/3072,(x+im.width)/3072,1-(y+im.height)/1728,1-y/1728,im.width,im.height]
for k in R1: put(k,x,6,PO[k]); x+=PO[k].width+8
x=6
for k in R2: put(k,x,914+6,PO[k]); x+=PO[k].width+8
A.save(T+'d3_poster.jpg',quality=91); PO['menu'].resize((656,1025),Image.LANCZOS).save(T+'d3_menu.jpg',quality=92); json.dump(dict(uv=J,avg=AV),open(T+'d3_atlas.json','w')); print({k:np.round(v).astype(int).tolist() for k,v in AV.items()})
