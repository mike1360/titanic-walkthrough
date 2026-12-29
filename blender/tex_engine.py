"""Engine room and turbine room textures, all drawn here: chequered floor plates, riveted casing plates, sheet steel and canvas lagging, dials, maker's plates, telegraph and regulator faces.
Letters on the plates and faces are read off The Shipbuilder 1911, Figs. 65, 69, 70 and 72. Run from blender/ with the venv python."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
FT='/System/Library/Fonts/Supplemental/'; f=lambda s,n='Arial Bold.ttf':ImageFont.truetype(FT+n,s)
# floor plates: 4 ft tile, two plates side by side, small raised lozenges at right angles to each other, countersunk screws; clean steel with a film of oil
W=2048; yy,xx=np.mgrid[:W,:W].astype('f4'); a=fbm(W,W,3,3,6,101); b=fbm(W,W,40,40,4,102); n=36
u=xx/W*n; v=yy/W*n; k=((u.astype(int)+v.astype(int))%2); fu,fv=u%1-.5,v%1-.5; p=np.where(k==0,fu+fv,fu-fv)*.7071; q=np.where(k==0,fu-fv,fu+fv)*.7071; h=np.clip(1-(np.abs(p)/.44)**2.4-(np.abs(q)/.13)**2,0,1)**.55
seam=(np.minimum(xx,W-xx)<5)|(np.minimum(yy,W-yy)<5)|(np.abs(xx-W/2)<4); rim=np.clip(np.minimum(np.minimum(xx,W-xx),np.minimum(np.minimum(yy,W-yy),np.abs(xx-W/2)))/26-.5,0,1); h*=rim
sc=np.zeros((W,W),'f4'); 
for x in(70,W//2-70,W//2+70,W-70):
    for y in(70,W//2,W-70): sc=np.maximum(sc,np.clip(1-(np.hypot(xx-x,yy-y)/19)**6,0,1))
c=np.array((.090,.092,.094))*(.62+.55*a+.22*b)[...,None]; c=c+np.array((.23,.232,.235))*(h*(.35+.65*np.clip(a*1.5-.3,0,1)))[...,None]; c=c*(1-.55*sc)[...,None]+np.array((.17,.17,.17))*(.55*sc)[...,None]; c[seam]*=.18
save('en_floor.jpg',c); nrm('en_floor_n.png',cv2.GaussianBlur(h,(0,0),2.2)*7-cv2.GaussianBlur(seam.astype('f4'),(0,0),1.5)*5-cv2.GaussianBlur(sc,(0,0),1.5)*1.5,1.)
# casing plates: 8 ft tile, cream-white paint, lapped seam up the left edge with a double row of rivets, single row along the bottom lap
W=2048; a=fbm(W,W,3,3,5,111); st=cv2.GaussianBlur(fbm(W,W,2,70,3,112),(1,121),0); h=np.zeros((W,W),'f4'); h[:,:70]+=2.2; h[-52:]+=2.2; riv=np.zeros((W,W),'f4'); pt=W/28
for cx in(18,50): d=np.hypot(xx-cx,((yy+pt/2+(cx>30)*pt/2)%pt)-pt/2); riv=np.maximum(riv,np.clip(1-(d/11.5)**2,0,1)**.5)
d=np.hypot(((xx+pt/2)%pt)-pt/2,yy-(W-26)); riv=np.maximum(riv,np.clip(1-(d/11.5)**2,0,1)**.5)
sh=cv2.GaussianBlur((riv>.02).astype('f4'),(0,0),4)-cv2.GaussianBlur((riv>.02).astype('f4'),(0,0),1.6); c=np.array((.755,.745,.690))*(.93+.07*a+.05*st)[...,None]*(1-.22*np.clip(sh,0,1))[...,None]; e=np.exp(-((xx-71)/2.5)**2)+np.exp(-((yy-(W-53))/2.5)**2); c*=(1-.30*np.clip(e,0,1))[...,None]
save('en_wall.jpg',c); nrm('en_wall_n.png',cv2.GaussianBlur(h,(0,0),1.6)+cv2.GaussianBlur(riv,(0,0),1.5)*13,.8)
# sheet steel over lagging: 4 ft tile, lapped edge with round headed screws, very slight hammer marks
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); a=fbm(W,W,9,9,4,121); h=np.zeros((W,W),'f4'); h[:,:26]+=1.6; pt=W/8; d=np.hypot(xx-13,((yy+pt/2)%pt)-pt/2); h+=np.clip(1-(d/6)**2,0,1)**.5*5; h[:6]-=1.2
nrm('en_lag_n.png',cv2.GaussianBlur(h,(0,0),1.1)+a*2.2,.9)
# canvas over lagging: 2 ft round by 4 ft along, painted; sewn seam along the pipe, overlap of each length of canvas
H,W=2048,1024; yy,xx=np.mgrid[:H,:W].astype('f4'); a=fbm(H,W,6,3,6,131); wv=np.sin(xx/W*2*np.pi*150)*np.sin(yy/H*2*np.pi*300); h=wv*.16+a*2.4; seam=np.exp(-((xx-W*.5)/9)**2); st=(np.abs((yy%26)-13-(xx-W*.5)*.55)<3.2)*(np.abs(xx-W*.5)<17); lap=np.clip((44-yy)/6,0,1); h=h+seam*2.2+cv2.GaussianBlur(st.astype('f4'),(0,0),1.6)*3.2+lap*2.6
c=np.array((.62,.605,.555))*(.90+.13*a)[...,None]*(1+.02*wv)[...,None]; c*=(1-.18*cv2.GaussianBlur(st.astype('f4'),(0,0),1.8)-.10*np.exp(-((yy-46)/4)**2)-.07*np.exp(-((np.abs(xx-W*.5)-13)/5)**2))[...,None]; save('en_canvas.jpg',c); nrm('en_canvas_n.png',cv2.GaussianBlur(h,(0,0),.9),.8)
# dials: 4 x 4 on one sheet
S=512; I=Image.new('RGB',(4*S,4*S),(236,231,216)); D=ImageDraw.Draw(I); INK=(22,20,18)
def pol(cx,cy,r,a): return (cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a)))
def gauge(i,title,sub,mx,step,minor,val,red=None,a0=135,a1=405,fmt=str):
    cx,cy=(i%4+.5)*S,(i//4+.5)*S; D.ellipse((cx-250,cy-250,cx+250,cy+250),fill=(238,234,220)); D.ellipse((cx-240,cy-240,cx+240,cy+240),outline=INK,width=4); D.arc((cx-196,cy-196,cx+196,cy+196),a0,a1,fill=INK,width=3); n=int(round(mx/minor))
    for j in range(n+1):
        a=a0+(a1-a0)*j/n; big=abs((j*minor)/step-round((j*minor)/step))<1e-6; D.line([pol(cx,cy,196,a),pol(cx,cy,230 if big else 214,a)],fill=INK,width=5 if big else 3)
        if big: x,y=pol(cx,cy,160,a); D.text((x,y),fmt(int(round(j*minor))),font=f(34,'Times New Roman Bold.ttf'),fill=INK,anchor='mm')
    if red is not None: a=a0+(a1-a0)*red/mx; D.line([pol(cx,cy,196,a),pol(cx,cy,236,a)],fill=(170,20,14),width=9)
    D.text((cx,cy+66),title,font=f(30 if len(title)<13 else 23,'Times New Roman Bold.ttf'),fill=INK,anchor='mm'); D.text((cx,cy+94),sub,font=f(17,'Times New Roman Bold.ttf'),fill=INK,anchor='mm')
    a=a0+(a1-a0)*val/mx; D.polygon([pol(cx,cy,54,a+180-9),pol(cx,cy,54,a+180+9),pol(cx,cy,9,a+90),pol(cx,cy,188,a),pol(cx,cy,9,a-90)],fill=(18,18,20)); D.ellipse((cx-19,cy-19,cx+19,cy+19),fill=(120,92,44),outline=INK,width=3)
P=' lbs.'; gauge(0,'STEAM','LBS. PER SQ. IN.',300,50,10,212,215); gauge(1,'H.P. CASING','LBS. PER SQ. IN.',300,50,10,204,215); gauge(2,'I.P. CASING','LBS. PER SQ. IN.',120,20,5,76); gauge(3,'L.P. CASING','LBS. PER SQ. IN.',50,10,2,22); gauge(4,'VACUUM','INCHES OF MERCURY',30,5,1,28.4); gauge(5,'FORCED LUB.','LBS. PER SQ. IN.',60,10,2,20); gauge(6,'MAIN FEED','LBS. PER SQ. IN.',400,50,10,245); gauge(9,'REVOLUTIONS','PER MINUTE',100,10,2,75,None,150,390); gauge(10,'TURBINE','REVOLUTIONS PER MIN.',200,20,5,165,None,150,390); gauge(12,'CO2 CONDENSER','LBS. PER SQ. IN.',1500,250,50,880); gauge(13,'CO2 EVAPORATOR','LBS. PER SQ. IN.',600,100,20,315); gauge(14,'FEED TEMP.','DEGREES FAHR.',300,50,10,226); gauge(15,'EXHAUST TO TURBINE','LBS. ABSOLUTE',30,5,1,9)
def clock(i,hh,mm):
    cx,cy=(i%4+.5)*S,(i//4+.5)*S; D.ellipse((cx-250,cy-250,cx+250,cy+250),fill=(238,234,220)); D.ellipse((cx-236,cy-236,cx+236,cy+236),outline=INK,width=5)
    for j in range(60): D.line([pol(cx,cy,218 if j%5 else 208,j*6),pol(cx,cy,230,j*6)],fill=INK,width=3 if j%5 else 7)
    for j,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')):
        im=Image.new('L',(150,70),0); ImageDraw.Draw(im).text((75,35),t,font=f(54,'Times New Roman Bold.ttf'),fill=255,anchor='mm'); ro=im.rotate(-j*30,expand=True,resample=Image.BICUBIC); x,y=pol(cx,cy,172,j*30-90); I.paste(INK,(int(x-ro.width/2),int(y-ro.height/2)),ro)
    for a,l,w in((30*(hh%12)+mm/2-90,112,15),(6*mm-90,176,10)): D.polygon([pol(cx,cy,34,a+180),pol(cx,cy,w,a+90),pol(cx,cy,l*.7,a+4),pol(cx,cy,l,a),pol(cx,cy,l*.7,a-4),pol(cx,cy,w,a-90)],fill=(18,18,20))
    D.ellipse((cx-13,cy-13,cx+13,cy+13),fill=(18,18,20)); D.text((cx,cy+72),'MAGNETA',font=f(20,'Times New Roman.ttf'),fill=INK,anchor='mm') if 0 else None
clock(7,11,20)
# plain enamel (8), counter window (11)
cx,cy=(11%4+.5)*S,(11//4+.5)*S; D.rectangle((cx-256,cy-256,cx+256,cy+256),fill=(30,28,26)); D.text((cx,cy-150),'REVOLUTION COUNTER',font=f(36),fill=(206,170,96),anchor='mm')
for j,t in enumerate('0284617'): D.rectangle((cx-228+j*66,cy-60,cx-172+j*66,cy+50),fill=(240,236,224)); D.text((cx-200+j*66,cy-4),t,font=f(84,'Times New Roman Bold.ttf'),fill=INK,anchor='mm')
D.text((cx,cy+140),'HARDING',font=f(26),fill=(206,170,96),anchor='mm') if 0 else None
I.save('tex/en_dials.jpg',quality=94)
# plates and faces, 2048 x 1024
I=Image.new('RGB',(2048,1024),(20,19,18)); D=ImageDraw.Draw(I); BR=(196,152,78); DK=(26,23,20)
def plate(x0,y0,x1,y1,L,back=BR,ink=DK,edge=True,r=14):
    D.rounded_rectangle((x0,y0,x1,y1),r,fill=back); edge and D.rounded_rectangle((x0+7,y0+7,x1-7,y1-7),r-4,outline=ink,width=3); y=y0
    for t,s,dy in L: y+=dy; D.text(((x0+x1)/2,y),t,font=f(s),fill=ink,anchor='mm')
plate(8,8,504,376,[('J & E HALL L',62,92),('DARTFORD',70,92),('ENGLAND',70,92),('MACHINE No',32,62)],DK,BR); D.rectangle((60,60,470,140),fill=DK); D.text((236,100),'J & E HALL L',font=f(62),fill=BR,anchor='mm'); D.text((448,86),'TD',font=f(30),fill=BR,anchor='mm')
plate(520,8,1016,184,[('G. & J. WEIR LTD',50,58),('CATHCART, GLASGOW',36,64)],BR,DK); plate(520,200,1016,376,[('BROWN BROTHERS & CO.',36,56),('ROSEBANK IRON WORKS, EDINBURGH',24,56)],BR,DK)
# regulator face, Fig. 70: 496 x 760
x0,y0=1032,8; D.rounded_rectangle((x0,y0,x0+496,y0+752),10,fill=(214,208,190)); cx,cy=x0+248,y0+400
for t,a in zip('FIRE EACH FURNACE',np.linspace(-133,-47,17)):
    if t==' ': continue
    im=Image.new('L',(60,60),0); ImageDraw.Draw(im).text((30,30),t,font=f(31),fill=255,anchor='mm'); ro=im.rotate(-(a+90),expand=True,resample=Image.BICUBIC); x,y=pol(cx,cy,318,a); I.paste(DK,(int(x-ro.width/2),int(y-ro.height/2)),ro)
D.text((cx,cy-284),'EVERY',font=f(22),fill=DK,anchor='mm'); D.text((cx,cy-196),'MINUTES',font=f(26),fill=DK,anchor='mm'); D.arc((cx-222,cy-222,cx+222,cy+222),-140,-40,fill=DK,width=4)
for t,a in zip((8,9,10,12,15,20,25,30),np.linspace(-136,-44,8)): D.line([pol(cx,cy,214,a),pol(cx,cy,232,a)],fill=DK,width=4); x,y=pol(cx,cy,254,a); D.text((x,y),str(t),font=f(28),fill=DK,anchor='mm')
D.rounded_rectangle((x0+36,y0+520,x0+460,y0+736),10,fill=(226,221,205),outline=DK,width=4)
for t,s,y in(('REGULATOR',52,560),("FOR KILROY'S PATENT",24,600),('STOKING INDICATORS',38,638),('EVERSHED & VIGNOLES LTD',24,682),('LONDON',22,712)): D.text((cx,y0+y),t,font=f(s),fill=DK,anchor='mm')
D.rounded_rectangle((x0+36,y0+468,x0+236,y0+510),6,fill=(226,221,205),outline=DK,width=2); D.rounded_rectangle((x0+256,y0+468,x0+460,y0+510),6,fill=(226,221,205),outline=DK,width=2); D.text((x0+136,y0+489),'WHEN NOT IN USE SWITCH OFF',font=f(12),fill=DK,anchor='mm'); D.text((x0+358,y0+489),'DO NOT REMOVE THIS COVER',font=f(12),fill=DK,anchor='mm')
# boiler room telegraph: four lit windows and their name plates, Fig. 69
for j,(t,cb,ci) in enumerate((('STOP',(186,184,172),(166,164,153)),('SLOW',(186,184,172),(166,164,153)),('HALF',(186,184,172),(166,164,153)),('FULL',(252,244,220),DK))): D.rounded_rectangle((1544,8+j*190,2040,184+j*190),16,fill=cb); D.text((1792,98+j*190),t,font=f(112),fill=ci,anchor='mm')
for j,t in enumerate(('STOP','SLOW','HALF','FULL')): D.rounded_rectangle((8+j*128,392,124+j*128,452),6,fill=DK); D.text((66+j*128,423),t,font=f(34),fill=(200,196,184),anchor='mm')
plate(520,392,1016,452,[('BOILER ROOM TELEGRAPH',30,31)],DK,BR,False,8)
for j,t in enumerate(('PORT','STARBOARD')): plate(8+j*254,468,252+j*254,548,[(t,36 if len(t)<6 else 32,41)],BR,DK)
for j,(t,w) in enumerate((('MAIN STOP VALVE',0),('THROTTLE',0),('CHANGE VALVE',0),('REVERSING',0),('CIRC. INLET',0),('BILGE INJECTION',0))): plate(520+(j%2)*250,468+(j//2)*84,762+(j%2)*250,544+(j//2)*84,[(t,24,39)],BR,DK)
plate(8,564,504,720,[('RAILTON, CAMPBELL & CRAWFORD',26,54),('FEED FILTER  LIVERPOOL',24,50)],BR,DK)
# cast letters of the filter doors, Titanic's own (Fig. 65): two round doors, 1.0 across each
def door(cx,cy,side):
    D.ellipse((cx-122,cy-122,cx+122,cy+122),fill=(66,70,66))
    for t,a in zip('S.S.TITANIC.',(-160,-152,-140,-132,-118,-105,-92,-79,-64,-49,-36,-26)):
        im=Image.new('L',(60,60),0); ImageDraw.Draw(im).text((30,30),t,font=f(32),fill=255,anchor='mm'); ro=im.rotate(-(a+90),expand=True,resample=Image.BICUBIC); x,y=pol(cx,cy+14,88,a); I.paste((212,208,194),(int(x-ro.width/2),int(y-ro.height/2)),ro)
    D.text((cx,cy+34),side,font=f(34),fill=(212,208,194),anchor='mm')
door(136,880,'PORT.'); door(392,880,'STBD.')
plate(520,730,1016,850,[('LIVERPOOL ENGINEERING',28,38),('& CONDENSER CO.  QUIGGIN',24,42)],BR,DK); plate(520,866,1016,1016,[('EVERSHED & VIGNOLES LTD',30,52),('LONDON',28,48)],DK,BR)

I.save('tex/en_plates.jpg',quality=94)
