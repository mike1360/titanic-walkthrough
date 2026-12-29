"""Cabin textures: carpet, tapestry, walnut, linen, checked pillows, coverlet, painted panels."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); fine=np.random.default_rng(3).random((W,W)).astype('f4'); weave=.5+.25*np.sin(xx*math.pi/2)*1+.25*np.sin(yy*math.pi/2)
def star(cx,cy,R,n=5,rot=0.,sharp=.5):
    dx=(xx-cx+W/2)%W-W/2; dy=(yy-cy+W/2)%W-W/2; d=np.hypot(dx,dy); a=np.arctan2(dy,dx)+rot; e=R*(sharp+(1-sharp)*np.abs(np.cos(a*n/2))**1.5); return np.clip((e-d)/2.5,0,1),d
def mix(c,m,k): return c*(1-m[...,None])+np.array(k)*m[...,None]
# crimson carpet with scattered star flowers (B-64 plate): 4 ft tile
c=np.ones((W,W,3),'f4')*np.array((.215,.012,.018))*(.72+.35*fbm(W,W,6,6,4,1)+.25*fine)[...,None]; q=np.random.default_rng(4); pts=[]
for i in range(8):
    for j in range(8): pts.append((((j+.5*(i%2)+.25)*128+q.uniform(-14,14))%W,(i+.5)*128+q.uniform(-14,14),q.integers(0,3)))
for x,y,k in pts:
    R=(34,26,20)[k]; m,d=star(x,y,R,(6,5,6)[k],q.uniform(0,3),.34); c=mix(c,m*.92,((.50,.52,.36),(.42,.36,.20),(.36,.44,.38))[k]); m2=np.clip((R*.26-d)/2,0,1); c=mix(c,m2,(.30,.05,.03))
    for a in (q.uniform(0,6.28,2)): m,_=star(x+R*1.25*math.cos(a),y+R*1.25*math.sin(a),9,2,a,.25); c=mix(c,m*.8,(.10,.16,.09))
c*=(.80+.20*weave)[...,None]; save('c_carpet.jpg',c); nrm('c_carpet_n.png',cv2.GaussianBlur(fine,(0,0),1.1)*2.2+weave*.35,1.)
# tapestry: symmetric scrolling damask in crimson, green and cream: 1.6 ft tile
S=W//2; h=np.zeros((S*2,S),'u1'); g=np.zeros_like(h); b=np.zeros_like(h)
def spiral(im,cx,cy,r,t,s,w):
    P=[(cx+s*r*(1-k/60)*math.cos(t+k*.13),cy+r*(1-k/60)*math.sin(t+k*.13)) for k in range(50)]; cv2.polylines(im,[np.int32(np.array(P)*8)],False,255,w,cv2.LINE_AA,3)
for oy,ox in((0,0),(S,S)):
    for y0 in(oy-2*S,oy,oy+2*S):
        X=lambda x:abs(ox-x) if ox else x
        s=-1 if ox else 1
        for (a1,a2,r_,t_,w_) in((110,150,96,2.6,13),(250,300,120,.6,15),(150,440,84,4.,12),(330,90,64,1.4,10),(60,620,70,2.,10)): spiral(h,X(a1),y0+a2,r_,t_,s,w_)
        for (a1,a2,l,an) in((190,200,60,.6),(300,210,54,-.5),(90,330,58,1.2),(210,380,62,.2),(340,360,56,2.),(120,540,50,.4),(40,240,46,1.5),(400,480,44,2.4)): cv2.ellipse(g,(int(X(a1)),y0+a2),(l,17),math.degrees(an)*s,0,360,255,-1,cv2.LINE_AA)
        for k in range(8): a=k*math.pi/4; cv2.ellipse(b,(int(X(0)+66*math.cos(a)),int(y0+S*.8+66*math.sin(a))),(46,20),math.degrees(a),0,360,255,-1,cv2.LINE_AA)
        cv2.circle(h,(int(X(0)),int(y0+S*.8)),26,255,-1,cv2.LINE_AA)
f=lambda m:np.hstack([m[:, ::-1],m]).astype('f4')/255
c=np.ones((W,W,3),'f4')*np.array((.17,.018,.022)); c=mix(c,f(g)*.92,(.12,.17,.10)); c=mix(c,f(h)*.95,(.58,.50,.36)); c=mix(c,f(b)*.95,(.40,.08,.07)); c*=(.70+.35*weave+.2*fine)[...,None]; save('c_tapestry.jpg',c); nrm('c_tapestry_n.png',weave*.8+(f(h)+f(g)+f(b))*1.2+fine*.4,.8)
# walnut: 3 ft along the grain (v) by 1.5
u=xx/W; a=fbm(W,W,1.5,7,5,7); g_=fbm(W,W,2,46,4,8); rg=.5+.5*np.sin((u*9+a*5.5)*2*math.pi); t=np.clip(.45*rg+.35*g_+.2*a,0,1); c=np.array((.062,.024,.011))*(1-t)[...,None]+np.array((.255,.110,.046))*t[...,None]; por=(cv2.GaussianBlur((np.random.default_rng(9).random((W,W))>.988).astype('f4'),(1,17),0)*5).clip(0,1); c*=(1-.45*por)[...,None]; save('c_walnut.jpg',c)
# burr panel for the beds and wardrobe
a=fbm(W,W,7,7,6,17,.62); t=np.clip(.5+.5*np.sin(a*26),0,1)*.45+a*.55; save('c_burr.jpg',np.array((.10,.040,.017))*(1-t)[...,None]+np.array((.36,.170,.070))*t[...,None])
# linen, curtain
fo=fbm(W,W,3,3,5,20); save('c_linen.jpg',np.array((.80,.785,.74))*(.90+.10*fo+.03*weave)[...,None]); nrm('c_linen_n.png',cv2.GaussianBlur(fbm(W,W,5,5,5,21),(0,0),3)*14+weave*.12,1.)
c=np.ones((W,W,3),'f4')*np.array((.13,.055,.030))*(.8+.3*weave+.2*fine)[...,None]; m=(f(h)*.35); c=mix(c,m,(.24,.12,.06)); save('c_curtain.jpg',c)
# painted panels: nearly flat enamel with brush marks
b_=cv2.GaussianBlur(fbm(W,W,2,70,3,23),(1,61),0); save('c_enamel.jpg',np.array((.79,.745,.655))*(.955+.045*fo+.02*b_)[...,None]); save('c_white.jpg',np.array((.74,.735,.70))*(.93+.07*fo+.03*b_)[...,None]); nrm('c_enamel_n.png',b_*1.6+fbm(W,W,12,12,3,25)*.8,1.)
# checked pillow (Byron photograph): 1 ft tile of small gingham
n=16; k=((xx//(W/n/2))%2)+((yy//(W/n/2))%2); c=np.array((.80,.79,.75))*np.ones((W,W,1)); lev=np.array([0,.62,.97])[k.astype(int)].astype('f4'); c=mix(c,cv2.GaussianBlur(lev,(0,0),1.5),(.045,.055,.12)); c*=(.88+.14*weave)[...,None]; save('c_check.jpg',c)
# dark patterned coverlet: 2 ft tile
c=np.ones((W,W,3),'f4')*np.array((.022,.026,.040)); X_=np.abs((xx/W*2)%1-.5); Y_=np.abs((yy/W*2)%1-.5); d=X_+Y_
for r0,w_,k in((.40,.022,(.30,.27,.20)),(.30,.012,(.26,.10,.07)),(.16,.030,(.30,.27,.20))): c=mix(c,np.clip((w_-np.abs(d-r0))/.006,0,1),k)
c=mix(c,np.roll(f(g),0)*.55,(.16,.17,.12)); c=mix(c,f(h)*.45,(.24,.20,.14)); c*=(.75+.35*weave+.2*fine)[...,None]; save('c_cover.jpg',c)
# lino: dark red-brown
a=fbm(W,W,5,5,6,30); save('c_lino.jpg',np.array((.12,.040,.026))*(.7+.45*a+.15*fine)[...,None]); 
# marble top
a=fbm(W,W,2.5,2.5,6,41); v=np.exp(-np.abs(a-.5)*46)+.5*np.exp(-np.abs(fbm(W,W,4,3,5,42)-.5)*60); save('c_marble.jpg',np.array((.74,.70,.655))*(1-.42*np.clip(v,0,1)*np.array(1.))[...,None]+0)
i=Image.new('RGB',(512,256),(214,206,184)); d=ImageDraw.Draw(i); d.rectangle((8,8,503,247),outline=(60,50,30),width=5); d.text((256,128),'G 60',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',120),fill=(24,22,18),anchor='mm') if 0 else d.text((256,128),'4 BERTHS',font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',84),fill=(24,22,18),anchor='mm'); i.save('tex/c_plate.jpg',quality=92)
import glob; T=[cv2.resize(cv2.imread(f),(480,480)) for f in('tex/c_carpet.jpg','tex/c_tapestry.jpg','tex/c_walnut.jpg','tex/c_burr.jpg','tex/c_check.jpg','tex/c_cover.jpg','tex/c_curtain.jpg','tex/c_marble.jpg')]; cv2.imwrite('out/tx.jpg',np.vstack([np.hstack(T[:4]),np.hstack(T[4:])]))
