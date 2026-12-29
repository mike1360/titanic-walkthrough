"""Second sheet for the new rooms: lounge carpet and upholstery, ivy, the White Star route map and the ship poster. Run after tex_rooms.py. Coastlines: Natural Earth, public domain."""
import json,sys; src=open('tex_rooms.py').read(); exec(src[:src.index('# --- lounge carpet')]); f=lambda m:m.astype('f4')/255
H=W//2
def half(fn):   # design half a repeat; mirrored across the middle and dropped by half
    im=np.zeros((W,H),'u1'); 
    for oy in(-W,0,W): fn(im,0,oy,1); fn(im,H,oy+W//2,-1)
    return np.hstack([im,im[:,::-1]])
L=lambda im,cx,cy,l,w,an,s:cv2.fillPoly(im,[leafp(cx,cy,l,w,an if s>0 else math.pi-an)],255,cv2.LINE_AA,3)
def fl(im,x,y,r,n=7,a0=0.):
    for k in range(n): a=k*6.283/n-1.57+a0; cv2.ellipse(im,(int((x+r*.62*math.cos(a))*8),int((y+r*.62*math.sin(a))*8)),(int(r*.46*8),int(r*.27*8)),math.degrees(a),0,360,255,-1,cv2.LINE_AA,3)
def scr(im,x,y,r,t,s,w,turn=1.25): cv2.polylines(im,[spiralp(x,y,r,t,s,turn)],False,255,w,cv2.LINE_AA,3)
def leaves(im,x,y,s):
    X=lambda q:x+s*q
    for q,v,l,w,an in((0,150,170,34,.9),(0,240,190,34,.35),(0,330,150,30,-.2),(0,-190,150,30,-.7),(0,-280,150,28,-1.05),(150,60,110,24,.2),(170,-70,120,26,-.5),(210,250,110,24,1.2),(230,-230,110,24,-1.3),(330,120,110,24,1.1),(360,-20,110,24,-.4),(300,340,90,20,.3),(330,-330,100,22,.6),(430,200,80,18,-1.),(430,-150,80,18,.8)): L(im,X(q),y+v,l,w,an,s)
def blooms(im,x,y,s): X=lambda q:x+s*q; fl(im,x,y,132,9); fl(im,x,y-400,70,7); fl(im,X(255),y+150,72,6); fl(im,X(285),y-140,60,6,.4); fl(im,X(150),y+400,54,5); fl(im,X(420),y+30,48,5); fl(im,X(410),y-300,44,5)
def stems(im,x,y,s): X=lambda q:x+s*q; cv2.line(im,(x,y-512),(x,y+512),255,9,cv2.LINE_AA); [scr(im,X(a),y+b,r,t,s,w) for a,b,r,t,w in((190,110,150,2.8,13),(215,-150,135,2.4,12),(340,300,110,.4,11),(340,-370,100,3.6,10),(120,-330,80,1.,9))]
def eyes_(im,x,y,s): X=lambda q:x+s*q; [cv2.circle(im,(int(X(a)),int(y+b)),r,255,-1,cv2.LINE_AA) for a,b,r in((0,0,34),(0,-400,18),(255,150,18),(285,-140,15),(150,400,13),(420,30,12))]
A,Bm,S_,E_=half(leaves),half(blooms),half(stems),half(eyes_)
c=np.ones((W,W,3),'f4')*np.array((.60,.545,.40)); c=mix(c,f(S_)*.9,(.22,.23,.12)); c=mix(c,f(A)*.95,(.060,.098,.056)); ring_=cv2.dilate(Bm,np.ones((9,9)))-Bm; c=mix(c,f(ring_)*.9,(.60,.545,.40)); c=mix(c,f(Bm)*.95,(.050,.082,.052)); c=mix(c,f(E_),(.38,.14,.09)); c*=(.76+.30*weave+.12*fine)[...,None]; save('r_moq.jpg',c); nrm('r_moq_n.png',weave*.8+f(np.maximum(A,Bm))*1.6,1.)
c=np.ones((W,W,3),'f4')*np.array((.075,.110,.056)); c=mix(c,f(A)*.62,(.150,.165,.076)); c=mix(c,f(S_)*.70,(.235,.195,.092)); c=mix(c,f(Bm)*.60,(.205,.185,.090)); c=mix(c,f(E_)*.7,(.30,.22,.11)); m=fbm(W,W,4,4,4,51); c*=(.62+.3*weave+.2*fine+.18*m)[...,None]; save('r_rug.jpg',c)
# ivy: five pointed lobes
S=512; T=np.zeros((S,S,3),'f4'); AL=np.zeros((S,S),'u1'); O=[(0,-112),(20,-62),(34,-46),(96,-52),(62,-8),(58,10),(74,62),(30,46),(8,40)]; O=O+[(-x,y) for x,y in O[::-1]]
def smooth(P): p=np.array(P,float); q=np.r_[p[-1:],p,p[:2]]; return np.array([.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(q,q[1:],q[2:],q[3:]) for t in np.arange(6)/6])
for i,(k,rib) in enumerate((((.045,.105,.030),(.20,.27,.13)),((.075,.150,.040),(.24,.32,.15)),((.035,.080,.028),(.16,.22,.11)),((.115,.175,.055),(.30,.36,.18)))):
    ox,oy=(i%2)*256+128,(i//2)*256+122; m=np.zeros((S,S),'u1'); cv2.fillPoly(m,[np.int32((smooth(O)*(1.02,1.)+(ox,oy))*8)],255,cv2.LINE_AA,3); v=np.zeros((S,S),'u1'); [cv2.line(v,(ox,oy+40),(ox+int(a*.86),oy+int(b*.86)),255,3,cv2.LINE_AA) for a,b in((0,-112),(96,-52),(-96,-52),(74,62),(-74,62))]; cv2.line(m,(ox,oy+36),(ox,oy+126),255,6)
    cc=np.ones((S,S,3),'f4')*np.array(k)*(.75+.5*fbm(S,S,8,8,4,70+i))[...,None]; cc=mix(cc,f(v)*.6,rib); T=np.where(m[...,None]>0,cc,T); AL=np.maximum(AL,m)
bl=cv2.dilate(T.astype('f4'),np.ones((9,9))); T=np.where(AL[...,None]>0,T,bl); cv2.imwrite('tex/r_ivy.png',np.dstack([(np.clip(T,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],np.where(AL>120,255,0).astype('u1')]))
B1='/System/Library/Fonts/Supplemental/'; F=lambda n,s_:ImageFont.truetype(B1+n,s_)
# the route map (Rau photograph): Mercator, Americas at the left edge, land dark, tracks as thin lines
WM,HM=1024,1240; i=Image.new('RGB',(WM,HM),(222,212,186)); d=ImageDraw.Draw(i); y0,y1=70,1040; mer=lambda la:math.log(math.tan(math.pi/4+math.radians(max(-72,min(78,la)))/2)); a,b=mer(78),mer(-62)
P=lambda lo,la:(40+((lo+170)%360)/360*(WM-80),y0+(a-mer(la))/(a-b)*(y1-y0))
for ft in json.load(open(sys.argv[1]))['features']:
    g=ft['geometry']; 
    for poly_ in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
        q=[p for p in poly_[0]]
        if min(p[1] for p in q)<-62: continue
        X=[((p[0]+170)%360) for p in q]; 
        if max(X)-min(X)>300: # crosses the edge: draw twice
            for sh in(0,360): d.polygon([(40+((x if x>180 else x+360)-sh)/360*(WM-80),P(0,p[1])[1]) for x,p in zip(X,q)],fill=(132,96,62),outline=(70,48,30))
        else: d.polygon([P(*p[:2]) for p in q],fill=(132,96,62),outline=(70,48,30))
d.rectangle((0,0,39,HM),fill=(222,212,186)); d.rectangle((WM-39,0,WM,HM),fill=(222,212,186))
for lo in range(-170,191,15): x=40+(lo+170)/360*(WM-80); d.line((x,y0,x,y1),fill=(168,154,124))
for la in range(-60,76,15): y=P(0,la)[1]; d.line((40,y,WM-40,y),fill=(168,154,124))
def trk(*p):
    for (a1,b1),(a2,b2) in zip(p,p[1:]): d.line([P(a1+(a2-a1)*t/16,b1+(b2-b1)*t/16) for t in range(17)],fill=(150,30,22),width=4)
trk((-4,49.5),(-30,48),(-50,42),(-73.5,40.4)); trk((-6,51.5),(-30,50.5),(-52,44),(-70.5,42.4)); trk((-6,51.5),(-30,54),(-55,52),(-64,49)); trk((-6,49),(-12,40),(-18,15),(-5,-8),(17,-34.5),(60,-42),(115,-40),(140,-40),(151,-34)); trk((151,-34),(165,-40),(174.5,-41)); trk((-6,49),(-10,37),(-5.5,36),(3,39.5),(9,43.5)); trk((-71,42),(-40,38),(-9,37.5)); trk((174.9,-42),(179,-50),(189,-54)); trk((-170,-54),(-110,-57),(-68,-56.5),(-42,-24),(-17,28),(-6,49))
for (lo,la),t in(((-28,28),'ATLANTIC\nOCEAN'),((78,-18),'INDIAN OCEAN'),((-140,18),'PACIFIC\nOCEAN')): d.multiline_text(P(lo,la),t,font=F('Arial Narrow.ttf',19),fill=(40,30,22),anchor='mm',align='center')
d.rectangle((38,y0,WM-38,y1),outline=(40,30,22),width=4); d.rectangle((26,y0-12,WM-26,y1+12),outline=(40,30,22),width=2)
for t,y,s in(('TRACKS',1096,40),('OF',1140,22),('WHITE STAR LINE STEAMERS',1184,40)): d.text((WM/2,y),t,font=F('Arial Black.ttf',s),fill=(30,22,18),anchor='mm')
i.save('tex/r_map.jpg',quality=93)
# the poster: words as in the photograph, the ship our own drawing
WP,HP=1100,1200; yy2,xx2=np.mgrid[:HP,:WP].astype('f4'); sk=fbm(HP,WP,4,3,6,33); t=np.clip(yy2/760,0,1); c=np.array((.17,.25,.34))*(1-t)[...,None]+np.array((.58,.47,.33))*t[...,None]; c=c*(.80+.35*sk)[...,None]; se=fbm(HP,WP,34,7,5,34); c=np.where((yy2>735)[...,None],np.array((.035,.095,.105))*(.6+1.0*se**1.5)[...,None]+(np.clip(se-.70,0,1)*1.5)[...,None],c)
i=Image.fromarray((np.clip(c,0,1)**(1/2.2)*255).astype('u1')).resize((WP*2,HP*2)); d=ImageDraw.Draw(i); g=lambda *p:[(x*2,y*2) for x,y in p]
# hull from the stern at the left to a tall stem at the right
sheer=lambda x:660-58*((x-120)/860)**1.6; xs=np.linspace(120,985,40); wl=lambda x:738+30*(np.maximum(x-120,0)/860)**1.4
d.polygon(g(*[(x,sheer(x)) for x in xs],(968,wl(968)),*[(x,wl(x)) for x in xs[::-1][2:]],(150,730)),fill=(22,20,22)); d.line(g(*[(x,sheer(x)+7) for x in xs]),fill=(196,158,84),width=5); d.polygon(g(*[(x,wl(x)-9) for x in xs[1:-2]],*[(x,wl(x)) for x in xs[::-1][2:-1]]),fill=(110,32,24))
for k,(xa,xb,h0,h1) in enumerate(((190,860,0,22),(215,800,22,42),(240,770,42,58))): sc=lambda x:.72+.5*(x-120)/860; d.polygon(g((xa,sheer(xa)-h0*sc(xa)),(xb,sheer(xb)-h0*sc(xb)),(xb,sheer(xb)-h1*sc(xb)),(xa,sheer(xa)-h1*sc(xa))),fill=(232-k*8,226-k*8,208-k*8)); [d.rectangle(g((x,sheer(x)-(h0+13)*sc(x)),(x+4,sheer(x)-(h0+6)*sc(x))),fill=(60,58,56)) for x in np.arange(xa+8,xb-8,11)]
for x,h_ in((300,128),(432,142),(572,158),(716,176)):
    w=17+(x-300)*.018; y=sheer(x)-54; d.polygon(g((x-w-12,y-h_),(x+w-12,y-h_),(x+w,y),(x-w,y)),fill=(196,140,72)); d.polygon(g((x-w-12,y-h_),(x+w-12,y-h_),(x+w-9.5,y-h_*.76),(x-w-9.5,y-h_*.76)),fill=(20,18,18)); 
    if x>320 or 1: [d.ellipse(g((x-30-q*13-r,y-h_-10-q*7-r),(x-30-q*13+r,y-h_-10-q*7+r)),fill=(118-q*2,106-q*2,96-q*2)) for q in range(9) for r in(9+q*2.3,)] if x<700 else None
for x,h_ in((225,210),(890,300)): d.line(g((x,sheer(x)),(x-16,sheer(x)-h_)),fill=(120,84,44),width=8)
d.line(g((209,450),(874,302)),fill=(50,44,40),width=2)
i=i.resize((WP,HP),Image.LANCZOS); a=np.asarray(i).astype('f4'); a[735:,:]=a[735:,:]*(1-.0); fo=np.clip((fbm(HP,WP,30,9,5,35)-.55)*4,0,1)*np.exp(-((yy2-wl(xx2)-4)/11)**2)*(xx2>130)*(xx2<1000); a=a*(1-fo[...,None])+np.array((225,228,222))*fo[...,None]; i=Image.fromarray(a.astype('u1')); d=ImageDraw.Draw(i)
for t_,y,s_ in(('WHITE  STAR  LINE',74,84),('“OLYMPIC”  &  “TITANIC”',1010,66),('LARGEST  STEAMERS  IN  THE  WORLD',1096,44)): d.text((WP/2+3,y+3),t_,font=F('Georgia Bold.ttf',s_),fill=(30,20,14),anchor='mm'); d.text((WP/2,y),t_,font=F('Georgia Bold.ttf',s_),fill=(226,206,150),anchor='mm')
i.save('tex/r_poster.jpg',quality=93)
T=[cv2.resize(cv2.imread(q),(620,620)) for q in('tex/r_moq.jpg','tex/r_rug.jpg','tex/r_ivy.png','tex/r_map.jpg','tex/r_poster.jpg')]; cv2.imwrite('out/tx.jpg',np.hstack(T))
# later tunings, kept with their sources: middle-toned carpet, brown wicker, clock face, palm court trellis
a=(cv2.imread('tex/r_rug.jpg')/255.)**2.2; g=a.mean(2,keepdims=True); a=a*.72+g*np.array((.80,1.0,1.02))*.28; cv2.imwrite('tex/r_rug2.jpg',(np.clip(a*1.65,0,1)**(1/2.2)*255).astype('u1'),[1,93])
g=cv2.imread('tex/r_wick.jpg').astype('f4').mean(2,keepdims=True)/255; cv2.imwrite('tex/r_wickb.jpg',np.clip(g**1.25*np.array([74,118,168])*1.15,0,255).astype('u1'),[1,93])
i=Image.new('RGB',(1024,1024),(238,233,216)); d=ImageDraw.Draw(i)
for k,t in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')): q=k*math.pi/6; m=Image.new('L',(330,170),0); ImageDraw.Draw(m).text((165,85),t,font=F('Times New Roman Bold.ttf',118),fill=255,anchor='mm'); m=m.rotate(-k*30,expand=True,resample=3); i.paste((22,20,18),(int(512+370*math.sin(q)-m.width/2),int(512-370*math.cos(q)-m.height/2)),m)
for k in range(60): q=k*math.pi/30; r0=462 if k%5 else 446; d.line([(512+r0*math.sin(q),512-r0*math.cos(q)),(512+484*math.sin(q),512-484*math.cos(q))],fill=(22,20,18),width=5)
for q,l,w in((math.radians(305),230,20),(math.radians(60),340,13)): d.line([(512-40*math.sin(q),512+40*math.cos(q)),(512+l*math.sin(q),512-l*math.cos(q))],fill=(18,18,26),width=w)
d.ellipse((490,490,534,534),fill=(18,18,26)); i.save('tex/r_clock.jpg',quality=93)
# trellis: white laths, two layers, over a shaded green field. 1.4 ft tile, 4 x 4
s=256; a=np.abs((xx%s)-s/2); b=np.abs((yy%s)-s/2); lw=26; A_=np.clip((lw-a)/2,0,1); B_=np.clip((lw-b)/2,0,1); blur=lambda m,o:np.roll(cv2.GaussianBlur(np.tile(m,(3,3)),(0,0),13)[W:2*W,W:2*W],(o,o),(0,1)); sh=np.clip(1-.62*np.maximum(blur(A_,14),blur(B_,14)),0,1); c=np.array((.115,.165,.095))*(.75+.35*fbm(W,W,5,5,5,95))[...,None]*sh[...,None]; wood=(.90+.08*fbm(W,W,60,3,3,96))[...,None]; c=mix(c,B_,1.)*1.; c=np.where(B_[...,None]>0,c*0+np.array((.70,.69,.62))*wood*(1-.35*blur(A_,10)*(1-A_))[...,None]*B_[...,None]+c*0,np.array((.115,.165,.095))*(.75+.35*fbm(W,W,5,5,5,95))[...,None]*sh[...,None]); c=mix(c,A_,1.) if 0 else np.where(A_[...,None]>0,np.array((.76,.75,.68))*wood*(.75+.25*A_[...,None]),c); save('r_trel.jpg',c); nrm('r_trel_n.png',cv2.GaussianBlur(np.maximum(A_*1.,B_*.6),(0,0),2.)*6,1.)
