"""Textures for the working side of the ship (furn_service.py): painted steel with rivets, composition floor, pine, deal, white wall tile, ribbed tile, octagon tile, wire mesh, and three atlases (signs, goods, folded things).
All drawn here; no photograph is used. Run from blender/ with the venv's python. Sizes in feet are given with each one."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); A=lambda *c:np.array(c,'f4')
lin=lambda h:np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(1,3,5)],'f4')
G=lambda a,s:cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),s)[W:2*W,W:2*W] if a.shape==(W,W) else cv2.GaussianBlur(a,(0,0),s)
R_=np.random.default_rng(41); F_='/System/Library/Fonts/Supplemental/'; font=lambda s,n='Arial Bold.ttf',i=0:ImageFont.truetype(F_+n,s,index=i)
# ---- painted steel, 4 x 4 ft (256 pixels to the foot): a flange 3 in wide along the left edge with one row of rivets 6 in apart, the rest plain plate
a=fbm(W,W,3,3,5,7); st=cv2.GaussianBlur(fbm(W,W,2,90,3,8),(1,61),0); c=lin('#E6E4DB')*(.965+.035*a+.03*st)[...,None]; h=np.zeros((W,W),'f4'); h[:,:64]=8.
d=np.hypot(xx-32,((yy+64)%128)-64); ri=14.; cap=np.clip(1-(d/ri)**2,0,1)**.62; h+=cap*8.5; ao=np.exp(-np.clip(d-ri+1,0,99)/5.)*(d>ri-2); up=((yy+64)%128-64)/ri
c*=(1-.20*ao)[...,None]; c*=(1+.09*np.clip(-up,-1,1)*(d<ri))[...,None]; e=np.exp(-np.abs(xx-65.5)/2.2)*(xx>=63); c*=(1-.22*e)[...,None]; c*=(1+.05*np.exp(-np.abs(xx-61)/1.6))[...,None]
save('fc_steel.jpg',c); nrm('fc_steel_n.png',G(h,1.15),.5)
# ---- red-brown composition floor, 4 x 4 ft: trowelled, fine sawdust grain
a=fbm(W,W,4,4,5,17); b=fbm(W,W,120,120,3,18); s=G((R_.random((W,W))>.985).astype('f4'),.8); s2=G((R_.random((W,W))>.988).astype('f4'),.9); t=fbm(W,W,9,14,4,19)
c=lin('#7E4534')*(.86+.20*a+.10*b+.06*t)[...,None]; c=c*(1-.35*np.clip(s*2.6,0,1))[...,None]+lin('#C08A62')*(.16*np.clip(s2*2.6,0,1))[...,None]; save('fc_comp.jpg',c)
# ---- wood helpers
def wood(cols,seed,rings=11,pore=.10,wob=.8,w=W,h=W,long=2.0,ribbon=0.):
    """grain runs along x, rings of uneven width with a slow drift, fine fibre over them. cols: light, dark"""
    q=np.random.default_rng(seed); Y=(np.arange(h)/h)[:,None]*np.ones((1,w)); n1=fbm(h,w,1.6,.9*long,3,seed); n2=fbm(h,w,5,1.6*long,3,seed+1); pos=np.clip(Y+(n1-.5)*wob*.16+(n2-.5)*wob*.030,-.3,1.3); e=np.cumsum(q.uniform(.45,1.6,int(rings*2.2)+4)); e=(e-e[0])/(e[-1]-e[0])*1.6-.3; g=np.interp(pos,e,np.arange(len(e))); v=g%1; ring=np.where(v<.80,(v/.80)**2.6,1-(v-.80)/.20); st=q.uniform(.55,1.,len(e)+1)[g.astype(int)]
    f=cv2.GaussianBlur(cv2.resize(q.random((h,max(4,w//40))).astype('f4'),(w,h),interpolation=cv2.INTER_LINEAR),(0,0),.8); f2=cv2.GaussianBlur(cv2.resize(q.random((max(8,h//5),max(4,w//90))).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC),(0,0),1.); k=np.clip(.10+.50*ring*st+.30*(f-.5)+.26*(f2-.5),0,1); c=cols[0]*(1-k[...,None])+cols[1]*k[...,None]; p=cv2.resize(q.random((h,max(8,w//14))).astype('f4'),(w,h),interpolation=cv2.INTER_LINEAR); c=c*(1-pore*np.clip((p-.80)*6,0,1))[...,None]
    if ribbon: c=c*(1-ribbon/2+ribbon*fbm(h,w,3,22,3,seed+9))[...,None]
    return c*(.95+.10*n1)[...,None]
# ---- polished pine matching, 4 x 4 ft, twelve boards 4 in wide running up and down, V joints with a bead
n=12; bw=W/n; c=np.zeros((W,W,3),'f4'); hh=np.zeros((W,W),'f4')
for i in range(n):
    x0,x1=round(i*bw),round((i+1)*bw); q=wood((lin('#D3AE80')*(1+R_.normal(0,.045)),lin('#A57C50')*(1+R_.normal(0,.05))),100+i*7,rings=R_.choice([3.2,4.5,6.]),pore=.05,wob=2.2,w=W+90,h=x1-x0,long=1.); k=np.linspace(0,1,90)[None,:,None]; q[:,:90]=q[:,:90]*k+q[:,W:]*(1-k); q=np.roll(q[:,:W],int(R_.integers(0,W)),1)   # joins up and down
    c[:,x0:x1]=np.transpose(q,(1,0,2))[::-1]; u=(xx[0,x0:x1]-x0+.5); w_=x1-x0; e=np.minimum(u,w_-u); g=np.clip(e/5.,0,1); bead=np.exp(-((u-13)/2.0)**2); hh[:,x0:x1]=(g*7-3.0*bead)[None]; c[:,x0:x1]*=((.30+.70*np.clip(e/4.2,0,1))*(1-.30*bead))[None,:,None]
for _ in range(9):   # knots
    x,y=R_.integers(0,W),R_.integers(40,W-40); d=np.hypot((xx-x)*1.0,(yy-y)*.72)/R_.uniform(5,10); m=(np.floor(xx/bw)==np.floor(x/bw)); k=np.clip(1.25-d,0,1)*m; c=c*(1-.62*k[...,None])+lin('#6B3A1A')*(.45*k[...,None])
save('fc_pine.jpg',c); nrm('fc_pine_n.png',cv2.GaussianBlur(hh,(3,3),0),.5)
# ---- scrubbed deal, grain along the texture's width: 4 ft by 2 ft
save('fc_deal.jpg',wood((lin('#DCC59B'),lin('#B38B58')),301,rings=30,pore=.04,wob=.75,long=.8))
# ---- white glazed wall tile 6 in by 3 in in running bond, 2 x 2 ft: the pattern of the Turkish bath's b_brick.jpg (so its normal map fits), in a cleaner white
q=cv2.cvtColor(cv2.imread('tex/b_brick.jpg'),cv2.COLOR_BGR2RGB).astype('f4')/255; q=np.where(q<=.04045,q/12.92,((q+.055)/1.055)**2.4).mean(2); q=cv2.resize(q,(W,W),interpolation=cv2.INTER_AREA); q/=np.median(q); jo=np.clip((.90-q)/.22,0,1); a=fbm(W,W,5,5,4,71)
save('fc_tile.jpg',lin('#EAE7DE')*((1+(np.clip(q,.86,1.08)-1)*.55+.03*(a-.5))*(1-.34*jo))[...,None])
# ---- ribbed galley tile, 4 x 4 ft: tiles 6 in square, ribs turned in every other one
N=8; s=W//N; i,j=(xx//s).astype(int),(yy//s).astype(int); fx,fy=xx%s,yy%s; q=(i+j)%2; t=np.where(q==0,fx,fy); rib=.5+.5*np.cos((t-4)/(s-8)*2*np.pi*9); e=np.minimum(np.minimum(fx,s-1-fx),np.minimum(fy,s-1-fy)); k=np.clip((e-2.)/2.,0,1); tone=R_.normal(0,.075,(N,N))[j,i]; hue=R_.normal(0,.03,(N,N))[j,i]; b=fbm(W,W,60,60,3,55)
c=lin('#7A4A39')*np.dstack([1+tone+hue,1+tone,1+tone-hue])*(.72+.34*rib*k+.12*b)[...,None]; c=c*k[...,None]+lin('#4A4038')*(1-k[...,None]); save('fc_rib.jpg',c); nrm('fc_rib_n.png',cv2.GaussianBlur((rib*3.4*k+k*2).astype('f4'),(0,0),.8),.5)
# ---- octagon and dot floor, 4 x 4 ft: octagons 4 in across the flats
N=12; s=W/N; u,v=(xx/s)%1-.5,(yy/s)%1-.5; di=(np.abs(u)+np.abs(v)); oct_=np.maximum(np.maximum(np.abs(u),np.abs(v))-.482,(di-.705)/1.414); u2,v2=((xx/s+.5)%1-.5),((yy/s+.5)%1-.5); dot=(np.abs(u2)+np.abs(v2)-.262)/1.414; px=1/s; ko=np.clip(-oct_/px/1.4,0,1); kd=np.clip(-dot/px/1.4,0,1); ti=R_.normal(0,.035,(N,N)); T=ti[(yy/s).astype(int)%N,(xx/s).astype(int)%N]; b=fbm(W,W,40,40,3,66)
c=lin('#8E897C')*np.ones((W,W,1),'f4'); c=c*(1-ko[...,None])+lin('#D9D3C2')*((1+T+.05*(b-.5))*ko)[...,None]; c=c*(1-kd[...,None])+lin('#6E3228')*((1+.10*(b-.5))*kd)[...,None]; save('fc_oct.jpg',c)
# ---- wire mesh with see-through openings: 1 ft square, diamonds 1 1/2 in wide
S=512; y,x=np.mgrid[:S,:S].astype('f4')/S*8; w1=np.abs((x+y)%1-.5); w2=np.abs((x-y)%1-.5); al=np.clip((np.maximum(w1,w2)-.405)/.03,0,1); sh=.80+.45*np.maximum((w1-.43),(w2-.43))/.07; col=np.clip(np.array((206,203,193))*sh[...,None],0,255); cv2.imwrite('tex/fc_mesh.png',np.dstack([col[:,:,::-1],al*255]).astype('u1'))
# ================= signs: 1024 x 1024
im=Image.new('RGB',(W,W),(231,229,220)); d=ImageDraw.Draw(im); K=(24,22,21)
SIGNS=['FIREMEN','TRIMMERS','SEAMEN','GREASERS','STEWARDS','WAITERS','COOKS','BAKERS','BUTCHERS','PLATE WASHERS','ENGINEERS','ENGINEERS\' MESS','CREW MESS','LAVATORY','CREW W.C.','BATHS','LINEN','STORES','POST OFFICE','HOSPITAL','SURGERY','LAMP ROOM','FIRE HOSE','EMERGENCY DOOR','THIRD CLASS','CREW ONLY','PURSER\'S OFFICE','BAGGAGE','GALLEY','PANTRY','BAKERY','BARBER','MASTER AT ARMS','CARPENTER','QUARTERMASTERS','CHIEF STEWARD','NO ADMITTANCE','W.T. DOOR','COLD STORES','WAY OUT']   # 4 across, 10 down, each 256 x 48
for k,t in enumerate(SIGNS):
    x,y=k%4*256,k//4*48; d.rectangle((x,y,x+255,y+47),fill=(240,238,230)); d.rounded_rectangle((x+5,y+5,x+250,y+42),5,outline=K,width=2); f=34
    while d.textlength(t,font=font(f,'Arial Narrow Bold.ttf'))>206: f-=1
    d.text((x+128,y+24),t,font=font(f,'Arial Narrow Bold.ttf'),fill=K,anchor='mm'); [d.ellipse((x+q-3,y+21,x+q+3,y+27),fill=(120,116,104)) for q in(14,241)]
y=480; d.rectangle((0,y,1023,y+127),fill=(236,234,226))   # crew space plate: the words the Act of 1894 asks for, and figures
d.text((320,y+24),'CERTIFIED TO ACCOMMODATE',font=font(40,'Arial Narrow Bold.ttf'),fill=K,anchor='mm'); d.text((840,y+24),'SEAMEN',font=font(40,'Arial Narrow Bold.ttf'),fill=K,anchor='mm')
for k in range(10): d.text((k*64+32,y+90),str(k),font=font(58,'Arial Narrow Bold.ttf'),fill=K,anchor='mm')
d.rectangle((640,y+52,1023,y+127),fill=(34,36,40)); d.text((832,y+78),'WATERTIGHT DOOR',font=font(34,'Arial Narrow Bold.ttf'),fill=(236,234,226),anchor='mm'); d.text((832,y+110),'KEEP CLEAR',font=font(24,'Arial Narrow Bold.ttf'),fill=(236,234,226),anchor='mm')
def arc_text(cx,cy,r,t,f,a0,a1,fill,out=True):
    for k,ch in enumerate(t):
        a=math.radians(a0+(a1-a0)*(k+.5)/len(t)); s=Image.new('L',(f*2,f*2),0); ImageDraw.Draw(s).text((f,f),ch,font=font(f,'Arial Narrow Bold.ttf'),fill=255,anchor='mm'); g=s.rotate(-math.degrees(a)-(90 if out else -90),resample=Image.BICUBIC); im.paste(fill,(int(cx+r*math.cos(a)-f),int(cy+r*math.sin(a)-f)),g)
# clock 256 square at 0,608
x,y=0,608; d.rectangle((x,y,x+255,y+255),fill=(60,58,54)); d.ellipse((x+3,y+3,x+252,y+252),fill=(243,241,233)); d.ellipse((x+12,y+12,x+243,y+243),outline=K,width=2)
for k in range(60): a=k*math.pi/30; r0=108 if k%5 else 102; d.line([(x+128+q*math.sin(a),y+128-q*math.cos(a)) for q in(r0,114)],fill=K,width=2 if k%5 else 5)
for k,t in enumerate('XII I II III IIII V VI VII VIII IX X XI'.split()): a=k*math.pi/6; s=Image.new('L',(80,80),0); ImageDraw.Draw(s).text((40,40),t,font=font(23,'Times New Roman Bold.ttf'),fill=255,anchor='mm'); g=s.rotate(-math.degrees(a),resample=Image.BICUBIC); im.paste(K,(int(x+128+82*math.sin(a)-40),int(y+128-82*math.cos(a)-40)),g)
d.text((x+128,y+168),'MAGNETA',font=font(13,'Arial Narrow Bold.ttf'),fill=(90,86,78),anchor='mm')
for a,l,w_ in((-60+5,60,8),(60,92,5)): a=math.radians(a); d.line([(x+128-14*math.sin(a),y+128+14*math.cos(a)),(x+128+l*math.sin(a),y+128-l*math.cos(a))],fill=K,width=w_)
d.ellipse((x+121,y+121,x+135,y+135),fill=K)
# telephone plate 256 square at 256,608 (words read from The Shipbuilder's picture)
x,y=256,608; d.rectangle((x,y,x+255,y+255),fill=(150,122,66)); d.ellipse((x+2,y+2,x+253,y+253),fill=(196,164,96)); d.ellipse((x+64,y+64,x+191,y+191),fill=(172,140,76)); arc_text(x+128,y+128,107,'TO CALL DISTANT STATION PRESS PLUNGER',19,-200,20,(52,38,16)); arc_text(x+128,y+128,84,'ALFRED GRAHAM & Co LONDON',17,-196,16,(52,38,16)); arc_text(x+128,y+128,106,'PATENT NAVY PHONE',19,140,40,(52,38,16),False)
# printed sheet 192 x 256 at 512,608: a heading and lines that cannot be read, no invented menu
x,y=512,608; d.rectangle((x,y,x+191,y+255),fill=(242,238,224)); d.text((x+96,y+30),'R.M.S. "TITANIC"',font=font(19,'Times New Roman Bold.ttf'),fill=(40,34,30),anchor='mm'); d.text((x+96,y+52),'APRIL 10, 1912',font=font(12,'Times New Roman Bold.ttf'),fill=(40,34,30),anchor='mm')
for k in range(15): w_=int(R_.integers(38,74)); d.line((x+96-w_,y+76+k*11,x+96+w_,y+76+k*11),fill=(150,142,130),width=3)
# notice 192 x 128 at 704,608, dial 128 at 896,608, switch plate
x,y=704,608; d.rectangle((x,y,x+191,y+127),fill=(238,234,220)); d.rectangle((x+5,y+5,x+186,y+122),outline=(60,54,46),width=2); d.text((x+96,y+24),'NOTICE',font=font(24,'Times New Roman Bold.ttf'),fill=K,anchor='mm'); [d.line((x+20,y+46+k*13,x+172-int(R_.integers(0,40)),y+46+k*13),fill=(128,122,110),width=3) for k in range(6)]
x,y=896,608; d.rectangle((x,y,x+127,y+127),fill=(120,96,52)); d.ellipse((x+4,y+4,x+123,y+123),fill=(240,237,226)); [d.line([(x+64+q*math.cos(a),y+64+q*math.sin(a)) for q in(40,52)],fill=K,width=3) for a in np.linspace(math.radians(140),math.radians(400),11)]; d.line((x+64,y+64,x+88,y+34),fill=(130,24,18),width=4); d.ellipse((x+58,y+58,x+70,y+70),fill=K)
# HOIST-type cast plate, eye test, small brass labels
x,y=704,736; d.rounded_rectangle((x+2,y+2,x+189,y+61),28,fill=(226,223,212),outline=(150,146,136),width=4); d.text((x+96,y+32),'DECK PLATE',font=font(26,'Arial Narrow Bold.ttf'),fill=(70,66,60),anchor='mm')
x,y=896,736; d.rectangle((x,y,x+127,y+127),fill=(244,242,234)); [d.text((x+64,y+16+k*21+(6 if k else 0)),t,font=font(s_,'Arial Bold.ttf'),fill=K,anchor='mm') for k,(t,s_) in enumerate((('E',30),('F P',22),('T O Z',16),('L P E D',12),('P E C F D',9)))]
x,y=704,800; d.rectangle((x,y,x+191,y+63),fill=(186,150,84)); d.rectangle((x+4,y+4,x+187,y+59),outline=(96,72,34),width=2); d.text((x+96,y+32),'STEWARD',font=font(28,'Arial Narrow Bold.ttf'),fill=(50,36,18),anchor='mm')
# switchboard and list of extension names 1024 x 160 at 0,864: ledgers' backs
y=864; x=0; cl=[(92,30,26),(38,52,44),(30,38,62),(112,82,44),(60,40,28),(24,24,26)]
while x<1024:
    w_=int(R_.integers(22,46)); q=cl[int(R_.integers(0,6))]; top=int(R_.integers(0,34)); d.rectangle((x,y,x+w_,1023),fill=(20,17,15)); d.rectangle((x+1,y+top,x+w_-1,1023),fill=q); d.rectangle((x+1,y+top,x+3,1023),fill=tuple(int(v*.6) for v in q)); d.rectangle((x+w_-3,y+top,x+w_-1,1023),fill=tuple(int(v*.6) for v in q)); [d.line((x+1,y+top+k,x+w_-1,y+top+k),fill=(176,140,74),width=2) for k in(10,16,120)]; d.rectangle((x+4,y+top+34,x+w_-4,y+top+62),fill=(206,186,146)); x+=w_
im.save('tex/fc_signs.jpg',quality=94)
# ================= goods: 1024 x 1024. crates 256 x 192 (4 across, 4 down), then tins, sacks, barrel head, letters
deal=(np.clip(cv2.resize(wood((lin('#D2B184'),lin('#A67C4A')),410,rings=20,pore=.06,wob=.8,long=.8),(1024,768)),0,1)**(1/2.2)*255).astype('u1'); im=Image.new('RGB',(W,W),(120,100,70)); im.paste(Image.fromarray(deal),(0,0)); d=ImageDraw.Draw(im); INK=(38,32,30)
def stencil(x,y,L,ink=INK,al=215,fn='Rockwell.ttc',ix=2):
    s=Image.new('L',(256,192),0); q=ImageDraw.Draw(s)
    for t,cy,f in L:
        while q.textlength(t,font=font(f,fn,ix))>226: f-=1
        q.text((128,cy),t,font=font(f,fn,ix),fill=al,anchor='mm')
    g=np.array(s,'f4'); n_=cv2.resize(np.random.default_rng(x+y).random((96,128)).astype('f4'),(256,192)); g*=np.clip(1.25-.6*n_,0,1); im.paste(ink,(x,y),Image.fromarray(g.astype('u1')))
CR=[[('C. G. HIBBERT & Co',46,30),('BOTTLED BEER',94,32),('"TITANIC"',142,34)],[('OAKLEY & WATLING',44,28),('SOUTHAMPTON',84,24),('LEMONS',136,44)],[('PALETHORPES',60,34),('SAUSAGES',122,40)],[('R.M.S. TITANIC',58,34),('STORES',124,48)],
    [('EGGS',72,66),('360  WITH CARE',142,26)],[('MINERAL WATERS',62,30),('THIS SIDE UP',124,34)],[('CHINA',68,56),('WITH CARE',134,34)],[('BUTTER',66,50),('56 LBS',134,40)],
    [('SOAP',64,60),('W.S.L.',134,38)],[('ORANGES',72,46),('OAKLEY & WATLING',136,24)],[('TEA',62,70),('CHINA BLACK',136,28)],[('WHITE STAR LINE',56,30),('SOUTHAMPTON',96,26),('R.M.S. TITANIC',140,28)]]
for k,L in enumerate(CR): stencil(k%4*256,k//4*192,L)
for k in range(12):   # joints between the boards of each face
    x,y=k%4*256,k//4*192; [d.line((x,y+q,x+255,y+q),fill=(70,48,26),width=3) for q in(64,128)]; [d.ellipse((x+a_-2,y+b_-2,x+a_+2,y+b_+2),fill=(60,48,40)) for a_ in(10,246) for b_ in(18,46,82,110,146,174)]
# tins and jars 128 x 96 at y 576 (8 across, 2 down): plain grocer's labels with the thing named, no maker
TI=[('PEACHES',(196,60,40),(246,226,170)),('TOMATOES',(168,30,26),(240,230,200)),('COFFEE',(60,34,22),(222,180,96)),('BISCUITS',(28,56,92),(236,222,180)),('COCOA',(92,40,24),(238,214,160)),('MUSTARD',(214,164,40),(60,24,16)),('GREEN PEAS',(40,84,52),(238,230,196)),('SARDINES',(196,186,160),(32,48,80)),('ASPARAGUS',(230,222,196),(40,88,56)),('SALT',(44,66,110),(240,238,228)),('PEPPER',(120,30,28),(238,226,190)),('RICE',(226,216,188),(110,40,30)),('MARMALADE',(222,128,36),(70,26,14)),('PICKLES',(66,82,40),(236,226,180)),('STARCH',(44,60,120),(240,240,236)),('CANDLES',(214,204,176),(60,50,44))]
for k,(t,a_,b_) in enumerate(TI):
    x,y=k%8*128,576+k//8*96; d.rectangle((x,y,x+127,y+95),fill=a_); d.rectangle((x,y,x+127,y+7),fill=(178,176,168)); d.rectangle((x,y+88,x+127,y+95),fill=(150,148,142)); d.rounded_rectangle((x+10,y+26,x+117,y+68),6,outline=b_,width=2); f=26
    while d.textlength(t,font=font(f,'Rockwell.ttc',2))>96: f-=1
    d.text((x+64,y+47),t,font=font(f,'Rockwell.ttc',2),fill=b_,anchor='mm'); d.line((x+30,y+17,x+97,y+17),fill=b_,width=2); d.line((x+30,y+78,x+97,y+78),fill=b_,width=2)
# sack fronts 256 x 256 at y 768: hessian flour, potatoes, canvas mail, barrel head
def weave(x,y,w,h,c1,c2,p,seed):
    q=np.random.default_rng(seed); Y,X=np.mgrid[:h,:w]; t=.5+.25*np.sin(X*2*np.pi/p)+.25*np.sin(Y*2*np.pi/p)+q.normal(0,.10,(h,w))+.22*(cv2.resize(q.random((8,8)).astype('f4'),(w,h),interpolation=cv2.INTER_CUBIC)-.5); im.paste(Image.fromarray(np.clip(np.array(c1)*(1-t[...,None])+np.array(c2)*t[...,None],0,255).astype('u1')),(x,y))
weave(0,768,256,256,(146,118,78),(186,156,108),4,1); weave(256,768,256,256,(150,120,80),(180,150,104),4,2); weave(512,768,256,256,(196,186,160),(214,205,182),3,3)
def paint(x,y,L,ink,al=200):
    s=Image.new('L',(256,256),0); q=ImageDraw.Draw(s); [q.text((128,cy),t,font=font(f,'Rockwell.ttc',2),fill=al,anchor='mm') for t,cy,f in L]; im.paste(ink,(x,y),s.filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(.8)))
paint(0,768,[('FLOUR',100,54),('140 LBS',158,34)],(40,48,88)); paint(256,768,[('POTATOES',116,38),('112 LBS',162,30)],(70,34,24)); paint(512,768,[('ROYAL MAIL',104,30),('G P O',156,44)],(40,34,30))
s=Image.fromarray(deal[:256,:256]).convert('RGB'); q=ImageDraw.Draw(s); [q.line((0,k,255,k),fill=(72,50,28),width=2) for k in(42,84,128,172,214)]; q.text((128,104),'PORTER',font=font(40,'Rockwell.ttc',2),fill=(44,26,18),anchor='mm'); q.text((128,150),'36 GALLS',font=font(26,'Rockwell.ttc',2),fill=(44,26,18),anchor='mm'); im.paste(s,(768,768)); im.save('tex/fc_goods.jpg',quality=94)
# ================= folded and stacked things: 1024 x 1024, bands that repeat across; each band 1/8 high = 128 pixels
o=np.zeros((W,W,3),'f4')
def folds(y,h,base,n,w,alt=None,every=0,gap=5,seed=1,round_=.5):
    """fronts of folded stacks: n layers to the band, stacks w pixels wide"""
    q=np.random.default_rng(seed); v=(np.arange(h)[:,None]+.5)/h*n; u=np.arange(W)[None,:]; si=(u//w).astype(int); wob=q.normal(0,.12,(n+2,W//w+2)); V=v+wob[v.astype(int)[:,0]][:,si[0]]*.35+.05*np.sin(u/37.); f=V%1; L=V.astype(int); s_=np.sin(np.pi*np.clip(f,0,1))**round_; t=.40+.62*s_+.05*(f<.5); fu=u%w; e=np.minimum(fu,w-1-fu); edge=np.clip(e/gap,0,1)**.6; c_=np.ones((h,W,1),'f4')*base
    if alt is not None: c_=np.where(((L+si)%every==0)[...,None]&((fu>w*.16)&(fu<w*.24)|(fu>w*.76)&(fu<w*.84))[...,None],alt,c_)
    jig=1+q.normal(0,.05,(n+2,W//w+2))[np.clip(L,0,n+1),np.broadcast_to(si,L.shape)]; o[y:y+h]=c_*(t*edge*jig)[...,None]
folds(0,128,lin('#EFECE3'),9,128,seed=1); folds(128,128,lin('#8E8B84'),5,128,lin('#7A2A26'),2,seed=2); folds(256,128,lin('#EDE9DF'),7,128,lin('#33527E'),1,seed=3); folds(384,128,lin('#E9E4D6'),16,96,seed=4,round_=.3)   # sheets, grey blankets, towels with a stripe, paper
v=np.arange(128)[:,None]; u=np.arange(W)[None,:]; tk=((u%32)<14)|(((u%32)>18)&((u%32)<21))|(((u%32)>25)&((u%32)<27)); o[512:640]=np.where((~tk)[...,None],lin('#D9D2C0'),lin('#50627C'))*(.93+.07*np.cos(v*1.6)*np.cos(u*1.6))[...,None]   # mattress ticking
bl=fbm(128,W,16,90,3,77); o[640:704]=(lin('#7C7A74')*(.90+.2*bl[:64])[...,None]); o[704:768]=(lin('#ECE8DC')*(.93+.09*bl[64:])[...,None])   # blanket cloth, white cloth
# plates on edge in a rack 1024 x 128 at 768, and cup rims from above are modelled
f=(u%22)/22.; r=np.sin(np.pi*f)**.5; o[768:896]=lin('#EEECE4')*((.30+.75*r)*(.82+.18*np.sin(v/128*np.pi)))[...,None]; o[768:896][:, :]=np.where((np.abs(v-20)<2)[...,None]&(f>.2)[...,None],lin('#8C2F28')*.9,o[768:896])
# letters in pigeonholes, 1024 x 128 at 896
q=np.random.default_rng(9); im=Image.new('RGB',(W,128),(34,24,16)); d=ImageDraw.Draw(im)
for k in range(8):
    x=k*128; n_=int(q.integers(5,15)); yb=124
    for j in range(n_): cc=[(238,232,214),(222,206,172),(206,214,220),(232,224,204),(196,172,132)][int(q.integers(0,5))]; a_,b_=x+6+int(q.integers(0,12)),x+122-int(q.integers(0,16)); d.rectangle((a_,yb-6,b_,yb),fill=cc); d.line((a_,yb,b_,yb),fill=tuple(int(z*.55) for z in cc)); yb-=7
o[896:]=(np.array(im,'f4')/255)**2.2
save('fc_folds.jpg',o); print('done')
