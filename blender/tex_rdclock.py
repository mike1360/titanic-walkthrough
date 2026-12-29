"""Dial plate of the reading room clock, after Rau 1911: silvered hour ring with black Roman hours, matted centre, brass plate with cast scrolls in the lower corners. -> tex/rd_dial.png (.60 ft wide, .81 high)"""
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
W,H=900,1215; S=W/.60; rng=np.random.default_rng(5); cx,cy,r=W/2,H-(.786-.30)*S,.285*S
yy,xx=np.mgrid[0:H,0:W].astype('f4'); n=lambda s,a:cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),s)*s*a*3.5
base=np.zeros((H,W,3),'f4')+np.array([150,112,52],'f4'); base*=(1+n(1.2,.03)+n(40,.03))[...,None]   # brass, RGB
im=Image.fromarray(np.clip(base,0,255).astype('u1')); d=ImageDraw.Draw(im)
def scr(x,y,R,s,t0,turn=1.5,w=13):   # a cast scroll: dark edge, light back
    T=np.linspace(0,1,60); P=[(x+s*R*(1-.8*t)*np.cos(t0+turn*2*np.pi*t),y+R*(1-.8*t)*np.sin(t0+turn*2*np.pi*t)) for t in T]
    for q,c in((w+7,(70,48,20)),(w,(196,154,82)),(w*.4,(232,200,130))): d.line(P,fill=c,width=int(q),joint='curve')
for s in(-1,1):
    x=cx+s*W*.365; scr(x,H-W*.115,W*.085,s,np.pi*.5); scr(cx+s*W*.17,H-W*.055,W*.050,s,np.pi*1.1); scr(x+s*W*.03,H-W*.245,W*.045,-s,0)
    for k in range(5): a=-np.pi/2+s*(k-2)*.42; L=W*.075; p=(x,H-W*.115); d.line([p,(p[0]+L*np.cos(a),p[1]+L*np.sin(a))],fill=(214,174,100),width=9)
scr(cx,H-W*.045,W*.040,1,0)
d.ellipse([cx-r-6,cy-r-6,cx+r+6,cy+r+6],fill=(92,66,30)); d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(186,184,174)); d.ellipse([cx-r*.655,cy-r*.655,cx+r*.655,cy+r*.655],fill=(80,60,30)); d.ellipse([cx-r*.64,cy-r*.64,cx+r*.64,cy+r*.64],fill=(134,104,56))
for k in(.985,.915): d.ellipse([cx-r*k,cy-r*k,cx+r*k,cy+r*k],outline=(24,22,20),width=3)
for i in range(60):
    a=i*np.pi/30; q=.985 if i%5 else 1.; d.line([(cx+r*.915*np.sin(a),cy-r*.915*np.cos(a)),(cx+r*q*np.sin(a),cy-r*q*np.cos(a))],fill=(24,22,20),width=4 if i%5 else 9)
F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf',int(r*.27))
for i,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
    b=F.getbbox(t); g=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8),0); ImageDraw.Draw(g).text((4-b[0],4-b[1]),t,fill=255,font=F); g=g.resize((int(g.width*.78),int(r*.225))); g=g.rotate(-i*30,expand=True,resample=Image.BICUBIC); a=i*np.pi/6; x,y=cx+r*.785*np.sin(a),cy-r*.785*np.cos(a); im.paste((20,18,17),(int(x-g.width/2),int(y-g.height/2)),g)
a=np.asarray(im).astype('f4'); q=np.hypot(xx-cx,yy-cy); a[q<r*.64]*=(1+n(1.,.10))[q<r*.64][:,None]; a[(q>r*.66)&(q<r)]*=(1+n(1.5,.02)+n(60,.04))[(q>r*.66)&(q<r)][:,None]
Image.fromarray(np.clip(a,0,255).astype('u1')).save('tex/rd_dial.png'); print('dial',W,H)
