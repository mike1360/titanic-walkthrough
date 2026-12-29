"""Boiler room textures: worked iron, chequered floor plates, coal, sooty paint."""
import re,math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
W=1024; yy,xx=np.mgrid[:W,:W]
a=fbm(W,W,4,4,6,31); b=fbm(W,W,20,20,4,32); st=cv2.GaussianBlur(fbm(W,W,2,60,3,33),(1,91),0)
save('k_iron.jpg',np.array((.085,.078,.072))*(.55+.7*a+.35*b)[...,None]+np.array((.16,.075,.03))*np.clip((b*a-.42)*2.2,0,1)[...,None]*.5); nrm('k_iron_n.png',cv2.GaussianBlur(b*2+fbm(W,W,90,90,2,34),(0,0),1.2),1.3)
save('k_shell.jpg',np.array((.13,.125,.12))*(.6+.5*a+.35*st)[...,None]); 
# floor plates: raised diamond lozenges, 4 ft tile
h=np.zeros((W,W),'f4'); n=16; u=xx/W*n; v=yy/W*n; k=((u.astype(int)+v.astype(int))%2); fu,fv=u%1-.5,v%1-.5; p=np.where(k==0,np.abs(fu+fv)*1.1,np.abs(fu-fv)*1.1); q=np.where(k==0,np.abs(fu-fv),np.abs(fu+fv)); h=np.clip(1-(p/.62)**2-(q/.15)**2,0,1)**.5; edge=(np.minimum(xx,W-1-xx)<5)|(np.minimum(yy,W-1-yy)<5)
c=np.array((.075,.070,.066))*(.45+.75*a+.3*b)[...,None]; c=c*(1-.0*h[...,None])+np.array((.17,.165,.16))*(h*.55*np.clip(a*1.6-.4,0,1))[...,None]; c[edge]*=.25; save('k_plate.jpg',c); nrm('k_plate_n.png',cv2.GaussianBlur(h,(0,0),1.5)*3-edge*2.,1.1)
# coal: cellular lumps
r2=np.random.default_rng(8); m=520; P=r2.random((m,2))*W; best=np.full((W,W),1e9,'f4'); idx=np.zeros((W,W),int); sec=best.copy()
for i,(x,y) in enumerate(P):
    dx=np.abs(xx-x); dx=np.minimum(dx,W-dx); dy=np.abs(yy-y); dy=np.minimum(dy,W-dy); d=np.sqrt(dx*dx+dy*dy)*(.8+.4*((i*37%17)/17)); m_=d<best; sec=np.where(m_,best,np.minimum(sec,d)); idx=np.where(m_,i,idx); best=np.where(m_,d,best)
t=r2.normal(0,1,(m,3)); dx=((xx-P[idx,0]+W/2)%W-W/2)/30; dy=((yy-P[idx,1]+W/2)%W-W/2)/30; hh=np.clip((sec-best)/9,0,1)*.9+(t[idx,0]*dx+t[idx,1]*dy)*.32
save('k_coal.jpg',np.array((.020,.020,.022))*(.6+.9*np.clip((sec-best)/9,0,1)+.35*t[idx,2])[...,None]); nrm('k_coal_n.png',cv2.GaussianBlur(hh.astype('f4'),(0,0),1.)*6,1.)
# sooty white paint: 10 ft tall tile, darker near the floor
g=fbm(W,W,5,5,5,51); dr=cv2.GaussianBlur((np.random.default_rng(5).random((W,W))>.99997).astype('f4'),(3,3),0); dr=cv2.filter2D(dr,-1,np.r_[np.zeros(161),np.linspace(1,0,160)][:,None].astype('f4')); dr=np.clip(cv2.GaussianBlur(dr,(13,13),0)*5,0,1)
soot=np.clip(1-(1-yy/W)*1.5,0,1)**1.3; t=np.clip(.10+.62*soot+1.1*(g-.5)*(.35+soot),0,.88); c=np.array((.46,.485,.475))*(.86+.14*b)[...,None]; c=c*(1-t)[...,None]+np.array((.045,.042,.040))*t[...,None]; c=c*(1-.55*dr)[...,None]+np.array((.20,.10,.045))*(.55*dr)[...,None]; seam=np.exp(-((yy-W*.44)/2.2)**2)+np.exp(-((xx-W*.5)/2.2)**2); c=c*(1-.55*np.clip(seam,0,1))[...,None]; save('k_soot.jpg',c)
# fire: white-hot coals
f=fbm(W,W,9,9,5,40); f=np.clip((f-.3)/.5,0,1); save('k_fire.jpg',np.dstack([.62+.38*f,.10+.46*f**1.3,.008+.13*f**3]))
from PIL import Image,ImageDraw,ImageFont
i=Image.new('RGB',(512,1024),(26,25,24)); d=ImageDraw.Draw(i); F=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',92)
for k,(t_,c_,o_) in enumerate((('STOP',(70,14,10),0),('SLOW',(16,26,60),0),('HALF',(18,44,24),0),('FULL',(252,244,220),1))): d.rounded_rectangle((60,60+k*235,452,235+k*235),18,fill=c_); d.text((256,148+k*235),t_,font=F,fill=(20,18,16) if o_ else (150,140,120),anchor='mm')
i.save('tex/k_tele.jpg',quality=93)
i=Image.new('RGB',(512,512),(228,222,204)); d=ImageDraw.Draw(i); f2=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',46); d.ellipse((6,6,506,506),outline=(20,20,20),width=8)
for k in range(0,13): a_=math.radians(135+k*22.5); d.line([(256+x_*math.cos(a_),256+x_*math.sin(a_)) for x_ in(190,235)],fill=(20,20,20),width=7); (k%3==0) and d.text((256+150*math.cos(a_),256+150*math.sin(a_)),str(k*25),font=f2,fill=(20,20,20),anchor='mm')
a_=math.radians(135+215/25*22.5); d.line([(256-40*math.cos(a_),256-40*math.sin(a_)),(256+185*math.cos(a_),256+185*math.sin(a_))],fill=(150,20,16),width=10); d.ellipse((238,238,274,274),fill=(20,20,20)); i.save('tex/k_gauge.jpg',quality=93)

i=Image.new('RGB',(1024,1024),(236,231,214)); d=ImageDraw.Draw(i); L=('FULL','HALF','SLOW','DEAD SLOW','STAND BY','STOP','FINISHED','DEAD SLOW','SLOW','HALF','FULL'); n=len(L); F1=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',46); F2=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',58)
for k,t_ in enumerate(L):
    a0=-210+k*240/n; a1=a0+240/n; m=(a0+a1)/2; [d.line([(512+r_*math.cos(math.radians(a_)),512+r_*math.sin(math.radians(a_))) for r_ in(215,500)],fill=(20,20,20),width=6) for a_ in(a0,a1)]
    w_=t_.split(' ') if ' ' in t_ else [t_]; im=Image.new('L',(260,120),0); q=ImageDraw.Draw(im); f_=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',26 if t_=='FINISHED' else 38); [q.text((130,60+(j-(len(w_)-1)/2)*42),w,font=f_,fill=255,anchor='mm') for j,w in enumerate(w_)]; ro=im.rotate(-(m+90),expand=True,resample=Image.BICUBIC); x=512+405*math.cos(math.radians(m)); y=512+405*math.sin(math.radians(m)); i.paste((20,18,16),(int(x-ro.width/2),int(y-ro.height/2)),ro)
d.ellipse((16,16,1008,1008),outline=(20,20,20),width=10); d.arc((300,300,724,724),150,390,fill=(20,20,20),width=6); d.text((330,800),'AHEAD',font=F2,fill=(20,18,16),anchor='mm'); d.text((694,800),'ASTERN',font=F2,fill=(20,18,16),anchor='mm'); i.resize((512,512),Image.LANCZOS).save('tex/d_dial.jpg',quality=93)
