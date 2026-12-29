"""Boat deck textures and the sky, drawn from scratch."""
import numpy as np,cv2; from PIL import Image,ImageDraw,ImageFont
r=np.random.default_rng(12)
def fbm(h,w,fy,fx,o=5,seed=0,g=.5):
    q=np.random.default_rng(seed); a=np.zeros((h,w),'f4'); s=1.
    for i in range(o):
        n=q.random((max(1,int(fy*2**i)),max(1,int(fx*2**i)))).astype('f4'); n=np.pad(n,2,mode='wrap'); k=cv2.resize(n,(int(w*n.shape[1]/(n.shape[1]-4)),int(h*n.shape[0]/(n.shape[0]-4))),interpolation=cv2.INTER_CUBIC); y=int(k.shape[0]*2/n.shape[0]); x=int(k.shape[1]*2/n.shape[1]); a+=s*k[y:y+h,x:x+w]; s*=g
    a-=a.min(); return a/a.max()
def save(n,c): cv2.imwrite('tex/'+n,(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1')[:,:,::-1],[1,93])
def nrm(n,h,k):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*k; gy=(np.roll(h,-1,0)-np.roll(h,1,0))*k; v=np.dstack([-gx,gy,np.ones_like(h)]); v/=np.linalg.norm(v,axis=2,keepdims=True); cv2.imwrite('tex/'+n,((v*.5+.5)*255+.5).astype('u1')[:,:,::-1])
# planking: 20 planks over 8 ft across (u), 24 ft along (v)
S=2048; n=20; X=np.arange(S)/S*n; pi=X.astype(int); fx=X-pi; Y=np.arange(S)/S
tone=r.normal(0,.075,(n,3)); but=r.random(n); c=np.zeros((S,S,3),'f4'); h=np.ones((S,S),'f4')
grain=cv2.GaussianBlur(fbm(S,S,3,240,4,3),(1,31),0); grain2=fbm(S,S,14,30,5,4); base=np.array((.50,.405,.285))
for p in range(n):
    m=pi==p; j=((Y-but[p])%1); seg=(j<.52).astype(int); t=np.where(seg,tone[p,0],tone[p,1])
    c[:,m]=base*(1+t[:,None,None])
    b=np.minimum(np.abs(j),np.abs(j-.52))*24; b=np.minimum(b,np.abs(1-j)*24); k=np.clip((b-.012)/.012,0,1); c[:,m]*=(.25+.75*k)[:,None,None]; h[:,m]*=(.5+.5*k)[:,None]
c*=(.80+.40*grain)[:,:,None]*(.86+.28*grain2)[:,:,None]
e=np.minimum(fx,1-fx)*.4*12; k=np.clip((e-.11)/.07,0,1); c=c*(k[None,:,None])+np.array((.035,.031,.028))*(1-k[None,:,None]); h*=(.45+.55*k)[None]
save('d_plank.jpg',c); nrm('d_plank_n.png',h*3+grain*.6,1.)
# painted steel: faint streaks, plate seams every 8 ft with rivets (tile 8 x 10 ft)
W=1024; a=fbm(W,W,3,3,5,7); st=cv2.GaussianBlur(fbm(W,W,2,90,3,8),(1,61),0); c=np.array((.80,.795,.755))*(.95+.06*a+.05*st)[:,:,None]; h=np.zeros((W,W),'f4'); h[:,:10]=1; yy,xx=np.mgrid[:W,:W]
for u in(26,): 
    d=np.hypot(xx-u,((yy+16)%32)-16); h+=np.clip(1-(d/6)**2,0,1)*1.6
save('d_steel.jpg',c); nrm('d_steel_n.png',cv2.GaussianBlur(h,(0,0),1.2),1.6)
# funnel plating: tile 12 ft round x 16 ft up
a=fbm(W,W,4,4,5,9); st=cv2.GaussianBlur(fbm(W,W,2,70,3,10),(1,121),0); c=np.array((.60,.335,.125))*(.90+.12*a+.12*st)[:,:,None]; h=np.zeros((W,W),'f4'); h[:,:14]=1; h[:12]=np.maximum(h[:12],1)
for u in(22,): h+=np.clip(1-(np.hypot(xx-u,((yy+10)%20)-10)/5)**2,0,1)*1.5
for v in(20,): h+=np.clip(1-(np.hypot(((xx+10)%20)-10,yy-v)/5)**2,0,1)*1.5
c*=(1-.16*cv2.GaussianBlur((h>1.2).astype('f4'),(0,0),2))[:,:,None]; save('d_funnel.jpg',c); nrm('d_funnel_n.png',cv2.GaussianBlur(h,(0,0),1.1),1.7)
# lifeboat bow marks (left half, right half) and door signs
f=lambda s,z=0:ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf',s)
i=Image.new('RGB',(2048,768),(231,230,225)); d=ImageDraw.Draw(i)
import math
for k,t in((0,'S.S. TITANIC'),(1024,'LIVERPOOL')):
    d.text((k+512,190),t,font=f(150),fill=(28,24,20),anchor='mm'); x,y=k+350,330; d.polygon([(x,y),(x+340,y+60),(x+230,y+150),(x+340,y+250),(x,y+300)],fill=(158,28,30)); cx,cy=x+112,y+150; d.polygon([(cx+(72 if q%2==0 else 28)*math.sin(q*math.pi/5),cy-(72 if q%2==0 else 28)*math.cos(q*math.pi/5)) for q in range(10)],fill=(245,243,236))
i.save('tex/d_name.jpg',quality=93)
i=Image.new('RGB',(1024,256),(232,230,220)); d=ImageDraw.Draw(i)
for k,t in((0,'1ST CLASS ENTRANCE'),(128,'2ND CLASS ENTRANCE')): d.rectangle((6,k+6,1017,k+121),outline=(30,28,26),width=6); d.text((512,k+66),t,font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',74),fill=(24,22,20),anchor='mm')
i.save('tex/d_sign.jpg',quality=93)
# sky: centre column looks to starboard (+X), left of it towards the bow (+Y). Sun on the port bow
H,W=2048,4096; el=(np.pi/2-(np.arange(H)+.5)/H*np.pi)[:,None]; az=((.5-(np.arange(W)+.5)/W)*2*np.pi)[None]; dx=np.cos(el)*np.cos(az); dy=np.cos(el)*np.sin(az); dz=np.broadcast_to(np.sin(el),dx.shape)
s=np.array((-.62,.35,.70)); s/=np.linalg.norm(s); mu=np.clip(dx*s[0]+dy*s[1]+dz*s[2],-1,1); up=np.clip(dz,0,1)
t=(1-up)**3.2; C=(np.array((.13,.27,.56))*(1-t[...,None])+np.array((.66,.77,.88))*t[...,None])*(1+.35*np.clip(mu,0,1)**3)[...,None]+np.array((1.,.93,.8))*(np.clip(mu,0,1)**60*.7+np.clip(mu,0,1)**900*6)[...,None]
N=fbm(2048,2048,5,5,8,21,.55).astype('f4'); N2=fbm(2048,2048,3,9,7,22,.52).astype('f4'); z=np.maximum(dz,.012)+.10; px,py=(dx/z).astype('f4'),(dy/z).astype('f4')
sm=lambda A,k,ox=0,oy=0:cv2.remap(A,((px*k+ox)*2048%2048).astype('f4'),((py*k+oy)*2048%2048).astype('f4'),cv2.INTER_LINEAR,borderMode=cv2.BORDER_WRAP)
a=sm(N,.075); l=sm(N,.075,-.012*s[0],.0-.012*s[1]); cov=np.clip((a-.585)/.17,0,1); cov=cov*cov*(3-2*cov); lit=np.clip(.62+(a-l)*5.5+.35*(1-cov),.60,1.3); far=np.clip(dz/.05,0,1); cl=np.array((1.22,1.18,1.12))*lit[...,None]*(.8+.5*np.clip(mu,0,1)**4)[...,None]+np.array((.10,.13,.18))
ci=np.clip((sm(N2,.05,.3,.1)-.52)/.4,0,1)**1.4*.42; C=C*(1-ci[...,None])+np.array((1.05,1.07,1.1))*ci[...,None]; q=(cov*.93*far)[...,None]; C=C*(1-q)+cl*q
hz=np.exp(-np.clip(dz,0,1)/.035)[...,None]*.75; C=C*(1-hz)+np.array((.80,.86,.91))*hz; b=np.clip(-dz/.004,0,1)[...,None]; C=C*(1-b)+np.array((.055,.115,.15))*b
cv2.imwrite('tex/d_sky.hdr',cv2.resize(C.astype('f4'),(2048,1024),interpolation=cv2.INTER_AREA)[:,:,::-1]); cv2.imwrite('../web/public/tex/d_sky.jpg',(np.clip(C/2.,0,1)**(1/2.2)*255+.5+r.random(C.shape)-.5).clip(0,255).astype('u1')[:,:,::-1],[1,91]); print(C.min(),C.max(),C[:1024].mean((0,1)))
