"""Turbine room textures that the engine room does not have: riveted, painted shell plates of the condensers and galvanized sheet over the evaporators' hair felt. Drawn here, no pictures used. Run from blender/ with the venv python."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
# shell plates: 6.65 ft tile (half a condenser), lapped and double riveted along the left edge, single riveted angle along the bottom edge
W=2048; yy,xx=np.mgrid[:W,:W].astype('f4'); a=fbm(W,W,3,3,5,211); b=fbm(W,W,2,2,3,212); st=cv2.GaussianBlur(fbm(W,W,70,2,3,213),(121,1),0); h=np.zeros((W,W),'f4'); h[:,:96]+=2.4; h[-64:]+=2.4; riv=np.zeros((W,W),'f4'); pt=W/16
for cx in(26,70): d=np.hypot(xx-cx,((yy+pt/2+(cx>40)*pt/2)%pt)-pt/2); riv=np.maximum(riv,np.clip(1-(d/20)**2,0,1)**.5)
d=np.hypot(((xx+pt/2)%pt)-pt/2,yy-(W-32)); riv=np.maximum(riv,np.clip(1-(d/20)**2,0,1)**.5)
m=(riv>.02).astype('f4'); sh=np.clip(cv2.GaussianBlur(m,(0,0),6)-m*.9,0,1); e=np.exp(-((xx-97)/3.2)**2)+np.exp(-((yy-(W-65))/3.2)**2)
c=np.array((.262,.286,.262))*(.90+.13*a+.05*(st-.5))[...,None]*(1-.30*sh)[...,None]*(1-.34*np.clip(e,0,1))[...,None]*(1+.10*m*riv)[...,None]
save('tu_shell.jpg',c); nrm('tu_shell_n.png',cv2.GaussianBlur(h,(0,0),1.8)+cv2.GaussianBlur(riv,(0,0),2)*19+(b-.5)*26,.8)
# galvanized sheet: 4 ft tile, crystals of about an inch, each with its own shade and faint feathering, a lapped seam with small round headed screws
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); R=np.random.default_rng(214); n=2600; p=R.random((n,2))*W; f3=np.ones((3*W//2,3*W//2),'u1'); q=np.concatenate([p+np.array((i,j))*W for i in(-1,0,1) for j in(-1,0,1)]); ids=np.tile(np.arange(n),9); k=((q[:,0]>-W/4)&(q[:,0]<W*1.25)&(q[:,1]>-W/4)&(q[:,1]<W*1.25)); q=(q[k]+W/4).astype(int); ids=ids[k]
lab=np.zeros(f3.shape,'i4'); f3[q[:,1],q[:,0]]=0; lab[q[:,1],q[:,0]]=ids; _,L=cv2.distanceTransformWithLabels(f3,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros(L.max()+1,'i4'); lut[L[q[:,1],q[:,0]]]=lab[q[:,1],q[:,0]]; I=lut[L][W//4:W//4+W,W//4:W//4+W]
sd=R.random(n); an=R.random(n)*2*np.pi; ph=R.random(n)*6; w=sd[I]; fe=np.sin((xx*np.cos(an[I])+yy*np.sin(an[I]))*.55+ph[I]); a=fbm(W,W,4,4,4,215); g=.40+.13*w+.018*fe+.07*(a-.5); g=cv2.GaussianBlur(g.astype('f4'),(0,0),.8); pt=W/10; d=np.hypot(xx-16,((yy+pt/2)%pt)-pt/2); s=np.clip(1-(d/7)**2,0,1)**.5; h=np.zeros((W,W),'f4'); h[:,:32]+=1.6; ed=np.exp(-((xx-33)/2.)**2)
c=np.dstack([g*.985,g,g*1.02])*(1-.35*ed)[...,None]*(1-.2*np.clip(cv2.GaussianBlur((s>.02).astype('f4'),(0,0),3)-(s>.02),0,1))[...,None]; save('tu_galv.jpg',c); nrm('tu_galv_n.png',cv2.GaussianBlur(h,(0,0),1.1)+cv2.GaussianBlur(s,(0,0),1)*5+(a-.5)*7,.8)
# gunmetal as it comes from the sand mould, gone brown in warm damp air: 3 ft tile
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); a=fbm(W,W,3,3,5,221); b=fbm(W,W,9,9,4,222); g=fbm(W,W,90,90,3,223); R=np.random.default_rng(224); pits=np.zeros((W,W),'f4')
for x,y,r in zip(R.integers(0,W,420),R.integers(0,W,420),R.random(420)*2.2+.8): cv2.circle(pits,(int(x),int(y)),int(round(r)),1.,-1)
pits=cv2.GaussianBlur(pits,(0,0),1.); m=np.clip(.5+(a-.5)*1.1+(b-.5)*.5,0,1)[...,None]; dark=np.array((.232,.163,.087)); warm=np.array((.335,.236,.122)); c=dark*(1-m)+warm*m; c=c*(.92+.16*g)[...,None]*(1-.35*pits)[...,None]; v=np.clip((b-.62)*5,0,1)[...,None]*.05; c=c*(1-v)+np.array((.16,.19,.14))*v
save('tu_gunm.jpg',c); nrm('tu_gunm_n.png',(g-.5)*2.6+(b-.5)*7-pits*1.3,.8)
# oval maker's plate on the evaporator doors. The photograph shows its place and shape; the lettering cannot be read there
from PIL import Image,ImageDraw,ImageFont
P=Image.new('RGB',(1024,512),(34,27,18)); D=ImageDraw.Draw(P); D.ellipse((6,6,1017,505),fill=(150,112,58)); D.ellipse((20,20,1003,491),fill=(38,30,21)); D.ellipse((34,34,989,477),outline=(150,112,58),width=5)
def ft(s):
    for f in('/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf','/System/Library/Fonts/Supplemental/Georgia Bold.ttf'):
        try: return ImageFont.truetype(f,s)
        except OSError: pass
    return ImageFont.load_default()
for t_,y,s in(("QUIGGIN'S",118,74),('EVAPORATOR',198,82),('LIVERPOOL ENGINEERING',290,50),('& CONDENSER Co. Ltd.',352,46)): f=ft(s); w=D.textlength(t_,font=f); D.text((512-w/2+2,y+3-s/2),t_,font=f,fill=(12,9,6)); D.text((512-w/2,y-s/2),t_,font=f,fill=(186,146,84))
P.resize((512,256),Image.LANCZOS).save('../blender/tex/tu_oval.jpg',quality=92)
