"""Lettering on Titanic's lifeboats and davits, cut out to lie on the paint: name, port of registry and house flag, the boat numbers, the maker's name on the davit arms.
Source: Francis Browne's photograph of the davit behind lifeboat 8, Titanic, 11 April 1912 (research/refs2/c_portboats.jpg). The monogram in the maker's circle cannot be read there: a guess."""
import math,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
S='/System/Library/Fonts/Supplemental/'
def text(d,x,y,t,f,fill,gap,anchor='m'):
    w=sum(d.textlength(c,font=f) for c in t)+gap*(len(t)-1); x-=w/2 if anchor=='m' else 0
    for c in t: d.text((x,y),c,font=f,fill=fill,anchor='lm'); x+=d.textlength(c,font=f)+gap
    return w
def flag(d,x,y,L,h,sg):   # swallow-tailed, hoist at x, flying to sg
    p=lambda u,v:(x+sg*u*L,y+v*h); d.polygon([p(0,0),p(1,.12),p(.80,.50),p(1,.88),p(0,1)],fill=(140,20,24,255)); cx,cy=p(.27,.5); r=h*.45
    d.polygon([(cx+(r if q%2==0 else r*.42)*math.sin(q*math.pi/5),cy-(r if q%2==0 else r*.42)*math.cos(q*math.pi/5)) for q in range(10)],fill=(243,240,230,255))
i=Image.new('RGBA',(2048,768),(60,55,50,0)); d=ImageDraw.Draw(i); k=575.   # pixels a foot
f=ImageFont.truetype(S+'Times New Roman Bold.ttf',126); ink=(24,21,18,255)
text(d,512,78,'S.S. TITANIC',f,ink,10); text(d,1024+512,78,'LIVERPOOL',f,ink,18)
flag(d,110,225,1.17*k,.43*k,1); flag(d,2048-110,225,1.17*k,.43*k,-1)
for x in(96,2048-96): d.rectangle((x-7,130,x+7,690),fill=(70,58,44,255))   # cord of the grab line
i.save('tex/d_name.png')
i=Image.new('RGBA',(2048,192),(50,38,24,0)); d=ImageDraw.Draw(i); f=ImageFont.truetype(S+'Superclarendon.ttc',150,index=0)
for n in range(1,17):
    t=str(n); g=Image.new('L',(256,192),0); e=ImageDraw.Draw(g); e.text((128,96),t,font=f,fill=255,anchor='mm'); b=g.getbbox(); g=g.crop(b); w=min(112,int(g.width*176/g.height)); g=g.resize((w,176)); m=Image.new('RGBA',(w,176),(46,33,20,255)); m.putalpha(g); i.paste(m,((n-1)*128+(128-w)//2,8),m)
i.save('tex/d_num.png')
# raised letters cast with the arm and painted with it: the face hardly differs from the paint, only a narrow light and dark edge shows. 3 ft 10 in. along the arm by 7 in.; monogram ring 5 1/2 in. across low down, then the maker's name, letters 2 in. high over 3 ft (measured in the photograph against the frame and the rope wheel; DAVIT reads clearly there, the last word is inferred from the length)
W,H=2048,320; g=Image.new('L',(W,H),0); d=ImageDraw.Draw(g); f=ImageFont.truetype(S+'DIN Condensed Bold.ttf',136); t='WELIN QUADRANT DAVIT PATENT'
d.ellipse((16,36,264,284),outline=255,width=16); d.arc((64,74,216,176),150,20,fill=255,width=16); d.arc((64,147,216,249),-30,200,fill=255,width=16)
gap=(1596-sum(d.textlength(c,font=f) for c in t))/(len(t)-1); text(d,440,164,t,f,255,gap,'l'); m=np.array(g).astype(float)/255; b=np.array(g.filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255; o=lambda q:np.roll(np.roll(b,q,0),q,1)
sh,hi=o(5)>.5,o(-4)>.5; face,dark,light=(np.array(v) for v in((219,216,208.),(142,138,129.),(243,241,234.))); M=m>.5; c=np.where(M[...,None],face,np.where(sh[...,None],dark,light)); a=(M|sh|hi)*255.; a=np.array(Image.fromarray(a.astype('u1')).filter(ImageFilter.GaussianBlur(.8))).astype(float); Image.fromarray(np.dstack([c,a]).clip(0,255).astype('u1')).save('tex/d_wmark2.png')

# ---- the boat deck as Barker's photographs of 11 April 1912 show it: 5 in. planks, scrubbed, the seams hardly darker than the wood. Same laying as d_plank.jpg (tex_deck.py), which other rooms use
import cv2
def fbm(h,w,fy,fx,o=5,seed=0,g=.5):
    q=np.random.default_rng(seed); a=np.zeros((h,w),'f4'); s=1.
    for i in range(o):
        n=q.random((max(1,int(fy*2**i)),max(1,int(fx*2**i)))).astype('f4'); n=np.pad(n,2,mode='wrap'); k=cv2.resize(n,(int(w*n.shape[1]/(n.shape[1]-4)),int(h*n.shape[0]/(n.shape[0]-4))),interpolation=cv2.INTER_CUBIC); y=int(k.shape[0]*2/n.shape[0]); x=int(k.shape[1]*2/n.shape[1]); a+=s*k[y:y+h,x:x+w]; s*=g
    a-=a.min(); return a/a.max()
r=np.random.default_rng(12); S_=2048; n=20; X=np.arange(S_)/S_*n; pi=X.astype(int); fx=X-pi; Y=np.arange(S_)/S_
tone=r.normal(0,.022,(n,3)); but=r.random(n); hue=r.normal(0,.004,(n,3)); c=np.zeros((S_,S_,3),'f4'); h=np.ones((S_,S_),'f4'); grain=cv2.GaussianBlur(fbm(S_,S_,3,240,4,3),(1,31),0); wear=fbm(S_,S_,5,7,5,4); base=np.array((.52,.432,.318))
for p in range(n):
    m=pi==p; j=((Y-but[p])%1); t=np.where(j<.52,tone[p,0],tone[p,1]); c[:,m]=(base*(1+hue[p]))*(1+t[:,None,None]); b=np.minimum(np.minimum(np.abs(j),np.abs(j-.52)),np.abs(1-j))*24; k=np.clip((b-.008)/.010,0,1); c[:,m]*=(.70+.30*k)[:,None,None]; h[:,m]*=(.6+.4*k)[:,None]
c*=(.925+.15*grain)[:,:,None]*(.93+.14*wear)[:,:,None]; e=np.minimum(fx,1-fx)*.4167*12; k=np.clip((e-.075)/.075,0,1); c*=(.66+.34*k)[None,:,None]; h*=(.55+.45*k)[None]
cv2.imwrite('tex/d_plank2.jpg',(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1')[:,:,::-1],[1,92]); H=h*1.6+grain*.45; gx=(np.roll(H,-1,1)-np.roll(H,1,1)); gy=(np.roll(H,-1,0)-np.roll(H,1,0)); v=np.dstack([-gx,gy,np.ones_like(H)]); v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite('tex/d_plank2_n.png',((v*.5+.5)*255+.5).astype('u1')[:,:,::-1])
