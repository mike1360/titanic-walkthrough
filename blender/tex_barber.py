"""Textures for the barber's shops (furn_barber.py): the diagonal cross-tile floor and an atlas of what hung on the walls. All drawn here, after Greenwich G10781 (Olympic, second class barber's shop).
Run from blender/ with the venv's python."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
from PIL import Image,ImageDraw,ImageFont
lin=lambda h:np.array([((int(h[i:i+2],16)/255+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/3294 for i in(1,3,5)],'f4')
# ---- floor: 6 in tiles laid diagonally, six diagonals (4.243 ft) to the picture
W=2048; yy,xx=np.mgrid[:W,:W].astype('f4')+.5; D=W/6; p,q=xx/D,yy/D; a,b=p+q,p-q; par=(np.floor(a)+np.floor(b))%2; u,v=a-np.floor(a)-.5,b-np.floor(b)-.5; P,Q=u+v,u-v
disc=lambda cx,cy,r:np.hypot(P-cx,Q-cy)-r; d=disc(0,0,.25)
for ax,ay in((1,0),(-1,0),(0,1),(0,-1)):
    al,ac=P*ax+Q*ay,P*ay-Q*ax; bar=np.maximum(np.abs(al-.38)-.24,np.abs(ac)-.07); d=np.minimum(d,bar)
    for o,s,r in((.50,.155,.118),(.50,-.155,.118),(.665,0.,.098)): d=np.minimum(d,np.hypot(al-o,ac-s)-r)
d=np.maximum(d,-(disc(0,0,.095))); m=np.clip(.5-d*D/2/1.6,0,1); m=np.where(par>0,1-m,m); e=np.minimum(.5-np.abs(u),.5-np.abs(v)); cr,gr=lin('#D2CEC0'),lin('#49544F')
n=fbm(1024,1024,5,5,5,61); n=cv2.resize(n,(W,W)); f=fbm(1024,1024,150,150,3,62); f=cv2.resize(f,(W,W)); c=cr*(1-m[...,None])+gr*m[...,None]; c=c*(.93+.05*n+.05*f)[...,None]; c*=(1-.28*np.exp(-e*D/2.2))[...,None]
save('fb_cross.jpg',cv2.resize(c,(1024,1024),interpolation=cv2.INTER_AREA))
# ---- atlas, 1024 x 1024
S=2; I=Image.new('RGB',(1024*S,1024*S),'#6B5638'); dr=ImageDraw.Draw(I); FD='/System/Library/Fonts/Supplemental/'; ft=lambda s,n='Baskerville.ttc',i=0:ImageFont.truetype(FD+n,int(s*S),index=i); R_=np.random.default_rng(9)
B=lambda *c:tuple(int(round(v*S)) for v in c)
def ctext(x,y,t,s,col,n='Baskerville.ttc',i=0): f=ft(s,n,i); w=dr.textlength(t,font=f); dr.text((x*S-w/2,y*S),t,font=f,fill=col)
for k,(col,ink) in enumerate((('#22304E','#D9CFB2'),('#6A1D22','#E3D8BC'))):
    x=200*k; dr.rectangle(B(x,0,x+200,440),fill=col); dr.ellipse(B(x+44,26,x+156,150),fill='#E4DCC6',outline=ink,width=3*S)
    hull=[(x+66,112),(x+60,96),(x+140,90),(x+134,114)]; dr.polygon([tuple(v*S for v in p) for p in hull],fill='#2A2A2C'); dr.rectangle(B(x+74,84,x+128,94),fill='#F4EFE2')
    for j in range(4): dr.polygon([tuple(v*S for v in p) for p in((x+78+j*13,85),(x+81+j*13,62),(x+88+j*13,62),(x+85+j*13,85))],fill='#B98A4A'); dr.rectangle(B(x+81+j*13,58,x+88+j*13,64),fill='#222')
    dr.rectangle(B(x+52,112,x+148,118),fill='#7D93A0'); T=Image.new('L',(260*S,90*S),0); td=ImageDraw.Draw(T); f=ft(62,'Luminari.ttf'); td.text((4*S,6*S),'Titanic',font=f,fill=255); T=T.crop(T.getbbox()).rotate(-90,expand=True); T=T.resize((int(56*S),int(205*S))); I.paste(Image.new('RGB',T.size,ink),(int((x+100)*S-T.size[0]/2),164*S),T)
# pipes on a cream card
dr.rectangle(B(400,0,720,440),fill='#E2D8BE'); dr.rectangle(B(412,12,708,428),outline='#8A7650',width=2*S); ctext(560,24,'FINEST BRIAR',30,'#5B3A1E'); ctext(560,60,'PIPES',34,'#5B3A1E')
for r in range(5):
    for c_ in range(3):
        x,y=440+c_*92,122+r*60; col=['#4A2816','#6B3C1E','#2E1B12'][(r+c_)%3]; dr.rounded_rectangle(B(x,y,x+20,y+32),6*S,fill=col); dr.line(B(x+16,y+27,x+48,y+16,x+74,y+15),fill=col,width=7*S,joint='curve'); dr.line(B(x+52,y+16,x+76,y+15),fill='#15110F',width=5*S); dr.rectangle(B(x+48,y+12,x+53,y+20),fill='#C9C2B0'); dr.ellipse(B(x+2,y-3,x+18,y+5),fill='#1A100B')
# wallets and purses
dr.rectangle(B(720,0,1024,440),fill='#D8CDB2')
for y,t in((14,"GENTS' POCKET BOOKS"),(226,'SOVEREIGN PURSES')): dr.rectangle(B(730,y-6,1014,y+24),fill='#EDE6D2'); ctext(872,y-4,t,21,'#2B2620')
for r in range(2):
    for c_ in range(4): x,y=738+c_*70,50+r*84; col=['#2C1A12','#4B1E19','#1E1C1B','#5A3A22'][(r*2+c_)%4]; dr.rounded_rectangle(B(x,y,x+58,y+72),4*S,fill=col); dr.line(B(x+6,y+36,x+52,y+36),fill='#00000055',width=S); dr.rectangle(B(x+24,y+30,x+34,y+42),fill='#B39A5A')
for r in range(3):
    for c_ in range(5): x,y=738+c_*56,262+r*58; dr.rounded_rectangle(B(x,y+8,x+44,y+44),14*S,fill=['#3B2116','#2A2523','#5B2A20'][(r+c_)%3]); dr.arc(B(x+6,y,x+38,y+18),180,360,fill='#C2B27A',width=3*S); dr.ellipse(B(x+19,y-1,x+25,y+5),fill='#D6C68A')
# bottles on a shelf
dr.rectangle(B(0,440,512,660),fill='#1D120C')
for r in range(2):
    y=536+r*110; dr.rectangle(B(0,y,512,y+8),fill='#4A2816')
    for c_ in range(12):
        x=10+c_*42+R_.integers(-3,4); h=int(R_.integers(48,78)); w=int(R_.integers(20,30)); col=['#7A4A1C','#C9D2C8','#2F4A34','#E7E1D0','#8E2B25','#B9A06A'][int(R_.integers(0,6))]; dr.rounded_rectangle(B(x,y-h,x+w,y),4*S,fill=col); dr.rectangle(B(x+w*.33,y-h-12,x+w*.67,y-h+2),fill=col); dr.rectangle(B(x+w*.28,y-h-18,x+w*.72,y-h-10),fill='#CFC7B4'); dr.rectangle(B(x+2,y-h*.62,x+w-2,y-h*.22),fill='#EDE6D2'); dr.line(B(x+5,y-h*.45,x+w-5,y-h*.45),fill='#5B3A1E',width=2*S)
# a souvenir lifebelt
dr.rectangle(B(512,440,732,660),fill='#D8CDB2'); cx,cy=622,550; dr.ellipse(B(cx-104,cy-104,cx+104,cy+104),fill='#EFEBE0'); dr.ellipse(B(cx-62,cy-62,cx+62,cy+62),fill='#A9BDC6'); dr.polygon([tuple(v*S for v in p) for p in((cx-52,cy+18),(cx-46,cy+34),(cx+44,cy+34),(cx+54,cy+12))],fill='#26262A'); dr.rectangle(B(cx-34,cy+4,cx+32,cy+18),fill='#F2EEE2')
for j in range(4): dr.polygon([tuple(v*S for v in p) for p in((cx-28+j*15,cy+5),(cx-26+j*15,cy-20),(cx-19+j*15,cy-20),(cx-20+j*15,cy+5))],fill='#B98A4A')
for t in range(0,360,90): t+=45; q=[(cx+r*math.cos(math.radians(t+o)),cy+r*math.sin(math.radians(t+o))) for r,o in((62,-13),(104,-9),(104,9),(62,13))]; dr.polygon([tuple(v*S for v in p) for p in q],fill='#8E2B25')
f=ft(17,'Baskerville.ttc')
for word,c0 in(('R.M.S.',-90),('TITANIC',90)):
    for j,ch in enumerate(word):
        s=1 if c0<0 else -1; t=c0+s*(j-(len(word)-1)/2)*9.4; g=Image.new('L',(30*S,30*S),0); ImageDraw.Draw(g).text((15*S,15*S),ch,font=f,fill=255,anchor='mm'); g=g.rotate(-(t+90) if c0<0 else -(t-90)); I.paste(Image.new('RGB',g.size,'#22304E'),(int((cx+83*math.cos(math.radians(t)))*S-15*S),int((cy+83*math.sin(math.radians(t)))*S-15*S)),g)
# lace card
dr.rectangle(B(732,440,1024,660),fill='#EFE9D8'); dr.rectangle(B(742,450,1014,650),outline='#5B3A1E',width=2*S); ctext(878,462,'REAL',30,'#3A2A1C'); ctext(878,496,'HANDMADE',34,'#3A2A1C'); ctext(878,536,'IRISH LACE',38,'#3A2A1C')
for c_ in range(9): x=756+c_*28; [dr.ellipse(B(x-r,612-r,x+r,612+r),outline='#A79A7C',width=S) for r in(13,9,5)]
# cards of knives, combs and studs
dr.rectangle(B(0,660,512,1024),fill='#CFC3A6')
for r in range(2):
    for c_ in range(4):
        x,y=10+c_*126,670+r*178; bg=['#1F2430','#EDE6D2','#5B1E1E','#E3DAC0'][(r+c_)%4]; dk=bg[1]>'9'; dr.rectangle(B(x,y,x+114,y+166),fill=bg)
        for j in range(6):
            yy_=y+30+j*22; k=(r*4+c_)%4; col='#3A2A1C' if dk else '#D8CDA8'
            if k==0: dr.rounded_rectangle(B(x+14,yy_,x+62,yy_+9),4*S,fill='#8B6A3E'); dr.polygon([tuple(v*S for v in p) for p in((x+62,yy_),(x+100,yy_+4),(x+62,yy_+8))],fill='#C9CCD0')
            elif k==1: dr.rectangle(B(x+14,yy_,x+100,yy_+6),fill='#4A2816'); [dr.line(B(x+16+i*5,yy_+6,x+16+i*5,yy_+13),fill='#4A2816',width=S) for i in range(17)]
            elif k==2: [dr.ellipse(B(x+16+i*17,yy_,x+25+i*17,yy_+9),fill='#D9C27A') for i in range(5)]
            else: dr.line(B(x+16,yy_+4,x+98,yy_+4),fill='#1B1B1D',width=5*S); dr.line(B(x+76,yy_+4,x+98,yy_+4),fill='#C6A34E',width=5*S)
        dr.rectangle(B(x+12,y+7,x+102,y+21),fill='#C9B27A' if not dk else '#7A5A34')
# curios behind glass
dr.rectangle(B(512,660,1024,1024),fill='#2A1A11')
for r in range(3):
    y=770+r*118; dr.rectangle(B(512,y,1024,y+7),fill='#6B4326')
    for c_ in range(9):
        x=522+c_*56; k=int(R_.integers(0,5)); col=['#E9E3D3','#C6A34E','#8E2B25','#3E5A7A','#BFC4C6'][int(R_.integers(0,5))]
        if k==0: dr.ellipse(B(x,y-44,x+44,y),fill=col); dr.ellipse(B(x+8,y-36,x+36,y-8),outline='#22304E',width=2*S)
        elif k==1: dr.polygon([tuple(v*S for v in p) for p in((x+6,y),(x+2,y-40),(x+36,y-40),(x+32,y))],fill=col); dr.arc(B(x+28,y-34,x+46,y-10),-90,90,fill=col,width=4*S)
        elif k==2: dr.rectangle(B(x+2,y-60,x+40,y),fill='#6B4326'); dr.rectangle(B(x+7,y-55,x+35,y-5),fill='#D9D2BE'); dr.polygon([tuple(v*S for v in p) for p in((x+10,y-18),(x+32,y-22),(x+30,y-12),(x+12,y-12))],fill='#26262A')
        elif k==3: dr.ellipse(B(x+12,y-66,x+32,y-46),fill='#E6C9A8'); dr.polygon([tuple(v*S for v in p) for p in((x+4,y),(x+16,y-48),(x+28,y-48),(x+40,y))],fill=col)
        else: dr.rounded_rectangle(B(x,y-26,x+46,y),4*S,fill=col); dr.line(B(x+4,y-13,x+42,y-13),fill='#2A1A11',width=2*S)
A_=np.asarray(I.resize((1024,1024),Image.LANCZOS),'f4')/255; A_=np.where(A_>.04045,((A_+.055)/1.055)**2.4,A_/12.92); save('fb_goods.jpg',A_.astype('f4')[...,:3])
