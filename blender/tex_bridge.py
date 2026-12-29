"""Dials for the bridge: engine telegraph, compass card, clinometer, helm indicator."""
import math,numpy as np; from PIL import Image,ImageDraw,ImageFont,ImageFilter
F=lambda s,b=1:ImageFont.truetype('/System/Library/Fonts/Supplemental/Times New Roman%s.ttf'%(' Bold' if b else ''),s); S=1024; C=S/2; INK=(26,22,18); EN=(238,234,220)
def rtext(im,t,ang,r,size,col=INK,up=True):   # text centred at clock angle ang (0 = top), reading outwards
    f=F(size); w=Image.new('RGBA',(600,120),(0,0,0,0)); ImageDraw.Draw(w).multiline_text((300,60),t,font=f,fill=col,anchor='mm',align='center',spacing=0); a=ang if up else ang+180; w=w.rotate(-a,expand=True,resample=Image.BICUBIC); x=C+r*math.sin(math.radians(ang)); y=C-r*math.cos(math.radians(ang)); im.paste(w,(int(x-w.width/2),int(y-w.height/2)),w)
def base(): i=Image.new('RGB',(S,S),EN); return i,ImageDraw.Draw(i)
def ring(d,r,w=4,c=INK): d.ellipse((C-r,C-r,C+r,C+r),outline=c,width=w)
for w in(1,-1):   # starboard face, port face: ahead is always towards the bow
    i,d=base(); ring(d,498,6); ring(d,250,5)   # telegraph: ahead one side, astern the other
    sec=[(0,'STOP'),(36,'STAND\nBY'),(68,'DEAD\nSLOW'),(98,'SLOW'),(126,'HALF'),(154,'FULL')]
    for s in(1,-1):
        for a,t in sec[1:]: rtext(i,t,w*s*a,392,46 if '\n' in t else 58)
        for k in range(6): a=math.radians(w*s*(17,52,83,112,140,166)[k]); d.line([(C+250*math.sin(a),C-250*math.cos(a)),(C+498*math.sin(a),C-498*math.cos(a))],fill=INK,width=5)
    rtext(i,'STOP',0,392,66); rtext(i,'FIN.',180,392,40,up=False); d.ellipse((C-248,C-248,C+248,C+248),fill=EN); d.text((C+w*120,C-10),'AHEAD',font=F(52),fill=(150,24,20),anchor='mm'); d.text((C-w*120,C-10),'ASTERN',font=F(46),fill=(150,24,20),anchor='mm'); ring(d,250,5); i.save('tex/d_tele%s.jpg'%('' if w>0 else 'p'),quality=94)
for w in(1,-1):   # docking telegraph: orders to the after bridge, and its answers
    i,d=base(); ring(d,498,6); ring(d,250,5)
    for s in(1,-1):
        for a,t in((24,'SLACK\nAWAY'),(68,'LET GO\nTUG'),(112,'ALL\nCLEAR'),(156,'NOT\nCLEAR')): rtext(i,t,w*s*a,385,46)
        for q in(46,90,134): a=math.radians(w*s*q); d.line([(C+250*math.sin(a),C-250*math.cos(a)),(C+498*math.sin(a),C-498*math.cos(a))],fill=INK,width=5)
    for y0,y1 in((14,262),(762,1010)): d.line([(C,y0),(C,y1)],fill=INK,width=5)
    d.text((C,C-60),'DOCKING',font=F(60),fill=(150,24,20),anchor='mm'); d.text((C+w*110,C+40),'STBD',font=F(46),fill=INK,anchor='mm'); d.text((C-w*110,C+40),'PORT',font=F(46),fill=INK,anchor='mm'); i.save('tex/d_dock%s.jpg'%('' if w>0 else 'p'),quality=94)
i,d=base(); ring(d,500,5); ring(d,430,3)   # compass card, 32 points
for k in range(360):
    a=math.radians(k); r=(462 if k%5 else 445) if k%10 else 432; d.line([(C+r*math.sin(a),C-r*math.cos(a)),(C+498*math.sin(a),C-498*math.cos(a))],fill=INK,width=2 if k%5 else 4)
for n,L,w,c in((16,250,5.6,(120,110,95)),(8,300,11,(70,62,52)),(4,390,11.25,INK)):
    for k in range(n):
        a=k*2*math.pi/n+(math.pi/n if n>4 else 0); b=math.radians(w); P=lambda q,r:(C+r*math.sin(q),C-r*math.cos(q)); d.polygon([P(a,L),P(a+b,L*.33),(C,C)],fill=c); d.polygon([P(a,L),P(a-b,L*.33),(C,C)],fill=EN,outline=c)
for a,t in zip(range(0,360,45),('N','NE','E','SE','S','SW','W','NW')): rtext(i,t,a,408 if len(t)<2 else 380,54 if len(t)<2 else 44)
i.save('tex/d_compass.jpg',quality=94)
i=Image.new('RGB',(1024,512),EN); d=ImageDraw.Draw(i)   # clinometer: arc 512 px radius hung from the top edge
for k in range(-40,41):
    a=math.radians(k*1.5); r=430 if k%5 else 400; d.line([(512+r*math.sin(a),20+r*math.cos(a)),(512+470*math.sin(a),20+470*math.cos(a))],fill=INK,width=3 if k%5 else 6)
    if k%10==0: d.text((512+366*math.sin(a),20+366*math.cos(a)),str(abs(k)),font=F(44),fill=INK,anchor='mm')
d.text((512,150),'PORT        STARBOARD',font=F(40),fill=INK,anchor='mm'); d.line([(512,20),(512,440)],fill=(150,24,20),width=7); i.save('tex/d_clino.jpg',quality=94)
i,d=base(); ring(d,498,6)
for k in range(-40,41,5):
    a=k*2.2; q=math.radians(a); d.line([(C+400*math.sin(q),C-400*math.cos(q)),(C+490*math.sin(q),C-490*math.cos(q))],fill=INK,width=8 if k%10==0 else 4)
    if k%10==0: rtext(i,str(abs(k)),a,340,64)
d.text((C,C+150),'HELM',font=F(80),fill=INK,anchor='mm'); i.save('tex/d_helm0.jpg',quality=94)   # without its pointer, which the page draws
d.polygon([(C-14,C+40),(C+14,C+40),(C+4,C-300),(C-4,C-300)],fill=(150,24,20)); d.ellipse((C-34,C-34,C+34,C+34),fill=INK); i.save('tex/d_helm.jpg',quality=94)
i,d=base(); ring(d,498,6)   # list indicator: a dial like a clock
for k in range(-20,21):
    a=k*5; q=math.radians(a); r=430 if k%5 else 400; d.line([(C+r*math.sin(q),C-r*math.cos(q)),(C+490*math.sin(q),C-490*math.cos(q))],fill=INK,width=4 if k%5 else 8)
    if k%5==0: rtext(i,str(abs(k)),a,330,70)
d.text((C-190,C+130),'PORT',font=F(58),fill=INK,anchor='mm'); d.text((C+190,C+130),'STBD',font=F(58),fill=INK,anchor='mm'); d.text((C,C+260),'LIST',font=F(70),fill=INK,anchor='mm'); d.polygon([(C-12,C+50),(C+12,C+50),(C+3,C-380),(C-3,C-380)],fill=(150,24,20)); d.ellipse((C-32,C-32,C+32,C+32),fill=INK); i.save('tex/d_list.jpg',quality=94)
r=np.random.default_rng(4); W,H=1024,420; n=np.array(Image.fromarray((r.random((14,30))*255).astype('u1')).resize((W,H),Image.BICUBIC))/255.; a=np.array((24,27,25))[None,None]+(n[:,:,None]*16); i=Image.fromarray(a.clip(0,255).astype('u1')); m=Image.new('L',(W,H),0); d=ImageDraw.Draw(m); f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Bradley Hand Bold.ttf',250); d.text((512,215),'N 71°',font=f,fill=225,anchor='mm'); g=r.random((H,W)); m=Image.fromarray((np.array(m)*(.55+.45*g)).astype('u1')).filter(ImageFilter.GaussianBlur(1.2)); i.paste((228,226,214),(0,0),m); i.save('tex/d_course.jpg',quality=94)
