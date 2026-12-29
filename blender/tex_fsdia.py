"""The carpet of the second class rooms on E Deck that could be sold as first class: small figure after the photograph of Olympic's E-89 (Commons, public domain).
Measured there: a dark net of diamonds about 1.3 in wide and nearly square, a small four-petalled flower in each. The colours are not known: dull red and fawn are a guess. Repeat 1.75 ft = 16 diamonds."""
import numpy as np,cv2,os
H=os.path.dirname(os.path.abspath(__file__)); N=1024; Q=12; M=16*Q; rng=np.random.default_rng(12)     # Q stitches to one diamond
y,x=np.mgrid[0:M,0:M]; u=(x%Q)+.5; v=(y%Q)+.5
def cell(u,v):     # distance from the middle of the nearest diamond, in stitches; middles at (6,6) and (0,0)
    best=None
    for cx,cy in((6,6),(0,0),(12,0),(0,12),(12,12)):
        d=np.abs(u-cx)+np.abs(v-cy); b=(d,u-cx,v-cy)
        best=b if best is None else tuple(np.where(d<best[0],p,q) for p,q in zip(b,best))
    return best
d,a,b=cell(u,v); net=(d>5.2)|((d>4.9)&(b>0)); r=np.hypot(a,b); flower=(~net)&(((np.abs(a)<1.3)&(np.abs(b)<3.7)&(np.abs(b)>.9))|((np.abs(b)<1.3)&(np.abs(a)<3.7)&(np.abs(a)>.9))); eye=(np.abs(a)<.9)&(np.abs(b)<.9)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])**2.2
G,D=hx('#7A3B32'),hx('#33191A'); F=G*.55+hx('#A98A68')*.45
c=np.where(net[...,None],D,np.where(flower[...,None],F,G)); c=np.where(eye[...,None],D*.5+G*.5,c)
c=c*(1+rng.normal(0,.055,(M,M,1)))     # each tuft of wool takes the dye a little differently
t=np.linspace(0,M,N,endpoint=False); i=t.astype(int); fr=t-i
C=c[i][:,i]; h=np.sin(np.pi*np.clip(fr,0,1))**.6; hh=np.outer(h,np.sqrt(h)); C=C*(.62+.46*hh[...,None])
n=rng.normal(0,1,(N,N)); n=cv2.GaussianBlur(np.tile(n,(3,3)),(0,0),1.1)[N:2*N,N:2*N]; n/=n.std(); C=C*(1+.05*n[...,None])
w=rng.normal(0,1,(16,16)); w=cv2.resize(np.tile(w,(3,3)),(3*N,3*N),interpolation=cv2.INTER_CUBIC)[N:2*N,N:2*N]; C=C*(1+.035*w[...,None])     # tread
print('mean colour',np.round(C.mean((0,1)),3).tolist())
cv2.imwrite(H+'/tex/fs_carpdia.jpg',(np.clip(C,0,1)[...,::-1]**(1/2.2)*255+.5).astype('uint8'),[1,93])
z=(hh+.12*n)*2.2; gx=(np.roll(z,-1,1)-np.roll(z,1,1))/2; gy=(np.roll(z,-1,0)-np.roll(z,1,0))/2; k=np.dstack([-gx,gy,np.ones_like(z)*1.6]); k/=np.linalg.norm(k,axis=2,keepdims=True); cv2.imwrite(H+'/tex/fs_carpdia_n.png',((k[...,::-1]*.5+.5)*255).astype('uint8'))
