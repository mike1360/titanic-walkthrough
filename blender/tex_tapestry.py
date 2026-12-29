"""The Aubusson tapestry facing the staircase, D Deck reception room. Writes tex/tf_rtap.jpg and tf_rtap_n.png.
What the 1911 photograph of Olympic's room shows (Rau, Commons, 3874 px, straightened): two pairs of trees with a dark canopy, water with a pale far bank, a man in a cap leaning forward with one leg
stretched back, a hound before him; a light border with darker ornament, a rosette in the middle of the long sides and blocks at the corners.
White Star's brochure of 1911 names it "Chasse de Guise". Les Belles Chasses de Guise is the old name of the twelve Hunts of Maximilian in the Louvre; September has this man and this hound at its left edge.
So the scene is put together from the Louvre's July and September (photographs in the public domain, Wikimedia Commons), laid out and toned after the 1911 photograph. The likeness is likely, not proven.
Pictures needed in research/refs3/tap (Wikimedia Commons, not in this repository): f07.jpg = Hunt of Maximilian, July, Louvre.jpg (3556 px); f09.jpg = Hunt of Maximilian, September, Louvre.jpg (1920 px);
flat2.jpg = the tapestry in 1st Class D Deck Reception Room.jpg, corners (1013.3,1192.4) (1154.1,1223.8) (1149.9,1560) (1013.1,1575.4) pulled straight to 1360 x 1060, noise taken off."""
import cv2,numpy as np,math,sys
np.seterr(all='ignore')
R='../research/refs3/tap/'; W,H=2048,1592; IX0,IY0,IX1,IY1=167,167,1881,1425; r_=np.random.default_rng(5); AA=cv2.LINE_AA
fx=lambda x:IX0+(x-45)*1.397; fy=lambda y:IY0+(y-85)*1.4215   # from the straightened photograph (1360 x 1060) to the canvas
def rd(n): return cv2.imread(R+n)[...,::-1].astype('f4')/255
J=rd('f07.jpg'); S=rd('f09.jpg'); sk=lambda a,x0,y0,x1,y1:a[y0:y1,x0:x1].reshape(-1,3).mean(0)
J=np.clip(J*(np.array((.80,.735,.56),'f4')/sk(J,2060,600,2540,680)),0,1); S=np.clip(S*(np.array((.80,.735,.56),'f4')/sk(S,600,560,900,700))**.8,0,1)
ex=np.clip(np.minimum(J[...,0],J[...,2])-J[...,1],0,1); J[...,1]+=ex*.95; J[...,0]-=ex*.35   # July's shadows were photographed purple; they are blue-green wool
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],'f4')/255; lum=lambda a:a@np.array((.30,.59,.11),'f4'); smooth=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
Y,X=np.mgrid[:H,:W].astype('f4'); C=np.zeros((H,W,3),'f4'); C[:]=hx('#D3C294')
def noise(sx,sy,sd): n=cv2.GaussianBlur(np.random.default_rng(sd).normal(0,1,(H,W)).astype('f4'),(0,0),sigmaX=sx,sigmaY=sy); return n/n.std()
def put(src,box,dst,mask=None,feather=(18,18,18,18),flip=False,gain=1.):
    """box in source pixels -> dst in photograph units; mask(patch) gives alpha; feather left, top, right, bottom in canvas pixels"""
    global C
    x0,y0,x1,y1=box; p=src[y0:y1,x0:x1]; p=p[:,::-1] if flip else p; X0,Y0,X1,Y1=int(fx(dst[0])),int(fy(dst[1])),int(fx(dst[2])),int(fy(dst[3])); w,h=X1-X0,Y1-Y0
    p=np.clip(cv2.resize(np.ascontiguousarray(p),(w,h),interpolation=cv2.INTER_AREA if w<x1-x0 else cv2.INTER_CUBIC)*gain,0,1); a=np.ones((h,w),'f4') if mask is None else mask(p); xx,yy=np.arange(w),np.arange(h)[:,None]
    e=noise(9,9,int(X0+Y0)%97+3)[:h,:w]*7; l,t,r,b=feather
    if l: a=a*np.clip((xx+e)/l,0,1)
    if r: a=a*np.clip((w-1-xx+e)/r,0,1)
    if t: a=a*np.clip((yy+e)/t,0,1)
    if b: a=a*np.clip((h-1-yy+e)/b,0,1)
    cx0,cy0=max(0,-X0),max(0,-Y0); cx1,cy1=min(w,W-X0),min(h,H-Y0); a=a[cy0:cy1,cx0:cx1,None]; C[Y0+cy0:Y0+cy1,X0+cx0:X0+cx1]=C[Y0+cy0:Y0+cy1,X0+cx0:X0+cx1]*(1-a)+p[cy0:cy1,cx0:cx1]*a
def spindles(n,x0,y0,x1,y1,l0,l1,w,cols,al,vert=False,keep=None):
    global C
    o=C.copy()
    for x,y,l,k in zip(r_.uniform(fx(x0),fx(x1),n),r_.uniform(fy(y0),fy(y1),n),r_.uniform(l0,l1,n),r_.integers(0,len(cols),n)):
        if keep is not None and not keep(x,y): continue
        d=(0,l/2) if vert else (l/2,0); q=(w,0) if vert else (0,w); P=[(x-d[0],y-d[1]),(x+q[0],y+q[1]),(x+d[0],y+d[1]),(x-q[0],y-q[1])]; cv2.fillPoly(o,[np.int32(np.array(P)*16)],tuple(float(v) for v in cols[k]),AA,4)
    C=C*(1-al)+o*al
# sky: straw, with the pale blue hatchings of the old weavers
spindles(5200,45,85,1272,640,60,260,2.6,[hx(c) for c in('#D8C79B','#CDBB8C','#C3BD9F','#B4B9A6','#DCCFA8','#C9B27F','#A9B4AB')],.75)
sky=lum(hx('#CDBC8E')); dark=lambda lo,hi:(lambda p:smooth(sky-lum(cv2.GaussianBlur(p,(0,0),1.6)),lo,hi))
def bankmask(top,solid): return lambda p:np.maximum(dark(.03,.13)(p),smooth(np.arange(p.shape[0],dtype='f4')[:,None]/p.shape[0],top,solid)*np.ones(p.shape[:2],'f4'))
# far bank: hills and pale trees of July on both sides, no house (the photograph shows none)
put(J,(2000,650,2350,1085),(640,360,960,640),bankmask(.42,.60),(60,10,60,30)); put(J,(2835,520,3330,1085),(950,225,1290,660),bankmask(.50,.66),(60,60,0,30)); put(J,(1010,690,1545,1100),(300,370,740,650),bankmask(.40,.58),(40,30,90,30)); put(J,(300,640,700,1240),(45,255,215,790),bankmask(.10,.25),(0,20,40,30))
# the water, from September
wq=S[545:745,560:945]; put(S,(560,545,945,745),(300,590,960,820),lambda p:smooth(np.arange(p.shape[0],dtype='f4')[:,None]/p.shape[0]+.05*noise(60,3,9)[:p.shape[0],:p.shape[1]],.04,.16),(0,0,60,0)); spindles(900,470,600,950,800,40,150,1.7,[hx(c) for c in('#6F8791','#8FA09A','#E3D6AE','#5C7480','#D9CDA2')],.55)
put(J,(2010,955,2330,1085),(420,560,760,625),None,(70,14,90,16),gain=.96); put(S,(238,330,480,640),(560,468,975,640),lambda p:dark(.06,.22)(p)*.92,(60,20,60,26),flip=True,gain=1.38)
# ground
gr=(480,1112,1010,1285)
for d,f,g in(((40,740,420,880),False,1.),((330,770,700,890),True,.98),((620,775,960,900),False,.96),((900,730,1290,880),True,.92),((45,820,460,972),False,.9),((400,840,860,972),True,.88),((800,830,1290,972),False,.86)): put(S,gr,d,lambda p:smooth(np.arange(p.shape[0],dtype='f4')[:,None]/p.shape[0]+.06*noise(14,8,31)[:p.shape[0],:p.shape[1]],.02,.22),(40,0,40,0),f,g)
put(J,(3095,640,3330,1560),(1080,215,1290,800),bankmask(.45,.7),(50,70,0,40),gain=.95); put(J,(232,1610,470,2070),(1030,690,1290,940),dark(.02,.12),(40,30,0,30),gain=.95); oval=lambda p:dark(.03,.13)(p)*smooth(.93-np.hypot(np.linspace(-1,1,p.shape[1])[None],np.linspace(-1,1,p.shape[0])[:,None])+.10*noise(12,12,55)[:p.shape[0],:p.shape[1]],0,.25)
BUSH=lambda:[put(J,(232,1610,470,2070),d,oval,(0,0,0,0),f,g) for d,f,g in(((775,655,995,840),False,.86),((905,735,1090,880),True,.80),((1150,720,1300,880),False,.82),((60,760,210,900),True,.80))]
def trunk(pts,sd,ivy=70):
    """a trunk: centre line and half widths (photograph units), modelled in upright hatchings, light from the left"""
    global C
    P=np.array(pts,'f4'); ys=fy(P[:,1]); y=np.arange(int(ys[0]),int(ys[-1])); cx=np.interp(y,ys,fx(P[:,0])); hw=np.interp(y,ys,P[:,2]*1.4); wob=cv2.GaussianBlur(np.random.default_rng(sd).normal(0,1,(len(y),1)).astype('f4'),(0,0),sigmaX=1,sigmaY=14)[:,0]; cx=cx+wob/wob.std()*1.6
    m=np.zeros((H,W),'f4'); s=np.zeros((H,W),'f4'); s[y]=(X[y]-cx[:,None])/hw[:,None]; m[y]=np.clip((1-np.abs(s[y]))*hw[:,None]/1.6,0,1); pal=np.array([hx(c) for c in('#CBB984','#A08D5C','#77704A','#4C5340','#27373B','#4E6468')]); q=np.clip((s+1)/2*4.5+.55*noise(1.4,22,sd)+.75*noise(7,16,sd+1)+.35*noise(9,2.2,sd+2),0,4.999); i=q.astype(int); f=smooth(q-i,.35,.65)[...,None]; c=pal[i]*(1-f)+pal[np.minimum(i+1,5)]*f
    C=C*(1-m[...,None])+c.astype('f4')*m[...,None]
    for _ in range(ivy):   # ivy, as on the great oak of July
        t=r_.uniform(.02,.98); yy=ys[0]+(ys[-1]-ys[0])*t; k=np.interp(yy,ys,P[:,2]*1.4); xx=np.interp(yy,ys,fx(P[:,0]))+r_.uniform(-1.1,.9)*k; a0=r_.uniform(0,6.28); l=r_.uniform(9,17); g_=hx(('#7F8F62','#5F7352','#A9A468','#3F5A50','#8E9A5C')[r_.integers(0,5)]); q_=[(xx+l*math.cos(a0+d)*z,yy+l*math.sin(a0+d)*z) for d,z in((0,1.),(.55,.55),(1.25,.8),(2.2,.42),(3.14,.5),(4.08,.42),(5.03,.8),(5.73,.55))]; cv2.fillPoly(C,[np.int32(np.array(q_)*16)],tuple(float(v) for v in g_),AA,4)
trunk(((300,205,17),(296,330,16),(274,440,15),(252,560,14),(238,640,15),(232,740,18),(218,812,30)),21,55); trunk(((205,215,20),(200,330,21),(184,470,22),(174,620,18),(166,735,22),(142,800,32),(110,872,50)),22,90)
trunk(((1014,205,14),(1010,360,14),(1001,480,14),(993,600,16),(990,720,20),(1008,830,42)),23,50); trunk(((926,190,15),(944,330,14),(957,450,14),(967,560,17),(974,690,23),(964,765,36),(940,845,66)),24,80); trunk(((1226,150,15),(1234,300,17),(1241,470,20),(1242,640,22),(1238,820,34)),25,60); BUSH()
# branches running up into the leaves
for a,b,w in(((300,330),(345,232),9),((345,232),(330,190),7),((205,330),(150,215),10),((205,345),(238,300),7),((944,330),(880,200),8),((1010,250),(1085,190),9),((930,225),(960,120),8),((1008,370),(1040,300),6)): cv2.line(C,(int(fx(a[0])),int(fy(a[1]))),(int(fx(b[0])),int(fy(b[1]))),tuple(float(v) for v in hx('#5A5438')),int(w*1.5),AA)
# the canopy of July's oak
def leafmask(edge):   # solid above, only the dark leaves below
    return lambda p:np.maximum(smooth(sky-.02-lum(cv2.GaussianBlur(p,(0,0),1.2)),.02,.12),1-smooth(np.arange(p.shape[0],dtype='f4')[:,None]/p.shape[0]+.05*noise(26,20,44)[:p.shape[0],:p.shape[1]],edge-.16,edge))
put(J,(300,262,1010,620),(40,70,420,300),leafmask(.62),(0,0,30,8),gain=.93); put(J,(1010,262,1560,560),(330,70,650,285),leafmask(.55),(40,0,40,8),gain=.9); put(J,(1995,262,2620,650),(560,60,900,262),leafmask(.5),(50,0,30,8),gain=.9); put(J,(2560,262,3330,600),(830,70,1290,250),leafmask(.60),(50,0,0,8),gain=.9); put(J,(1995,330,2620,650),(150,150,520,300),dark(.10,.22),(20,30,30,8),True,.8); put(J,(2100,380,2720,650),(640,150,900,255),dark(.10,.22),(20,24,30,8),False,.8)
# September's hunter and hound
D=np.array(((1950,75),(1975,60),(2012,60),(2045,80),(2050,108),(2036,128),(2038,150),(2030,168),(2022,182),(2034,205),(2044,240),(2040,262),(2052,262),(2058,232),(2080,203),(2098,186),(2114,168),(2130,182),(2150,205),(2152,218),(2142,236),(2152,262),(2170,274),(2192,288),(2210,312),(2200,335),(2232,328),(2265,343),(2290,370),(2290,398),(2262,400),(2250,404),(2230,404),(2214,380),(2190,390),(2168,414),(2140,430),(2130,445),(2134,470),(2155,512),(2184,550),(2190,574),(2160,580),(2125,592),(2090,594),(2060,574),(2042,535),(2036,492),(2016,445),(2004,420),(1990,440),(1980,480),(1975,545),(1990,582),(1978,602),(1932,602),(1920,580),(1880,585),(1820,590),(1770,570),(1735,560),(1715,590),(1700,618),(1697,500),(1720,445),(1752,415),(1768,355),(1776,310),(1768,278),(1782,245),(1805,228),(1825,200),(1842,170),(1838,140),(1850,112),(1880,98),(1925,103),(1950,92)),'f4')
D=np.c_[96+(D[:,0]-1643)/1.2574,739+D[:,1]/1.2574]; k=1.325; T=np.float32([[k,0,fx(418)-k*380],[0,k,fy(452)-k*788]]); fg=cv2.warpAffine(S,T,(W,H),flags=cv2.INTER_CUBIC); fg=np.clip(fg+.7*(fg-cv2.GaussianBlur(fg,(0,0),2.2)),0,1); m=np.zeros((H,W),'u1'); cv2.fillPoly(m,[np.int32((D*k+T[:,2])*16)],255,AA,4); m=cv2.GaussianBlur(m,(0,0),1.8).astype('f4')/255
# the photograph shows pale stockings below the knee and a dark cap (red comes out dark on a plate of 1911): only the stockings are recoloured
red=smooth(fg[...,0]-fg[...,1]*1.25,.02,.12); yk=T[1,2]+k*(739+400/1.2574); low=smooth(Y,yk-3,yk+5); v=fg.max(2); st=(v**.75)[...,None]*hx('#E2D6B4')*1.12; w_=(red*low*(X<T[0,2]+k*(96+(1990-1643)/1.2574)))[...,None]; fg=np.clip(fg*(1-w_)+st*w_,0,1); btw=np.zeros((H,W),'u1'); Q=np.array(((1762,470),(1800,425),(1835,400),(1860,440),(1905,450),(1922,500),(1925,585),(1880,582),(1760,575),(1735,545)),'f4'); Q=np.c_[96+(Q[:,0]-1643)/1.2574,739+Q[:,1]/1.2574]; cv2.fillPoly(btw,[np.int32(Q*k+T[:,2])],255); btw=cv2.GaussianBlur(btw,(0,0),6).astype('f4')[...,None]/255; fg=fg*(1-.42*btw)
C=C*(1-m[...,None])+fg*m[...,None]
# plants before the feet
fgm=lambda p:smooth(np.arange(p.shape[0],dtype='f4')[:,None]/p.shape[0]+.10*noise(9,12,71)[:p.shape[0],:p.shape[1]],.18,.46)
put(J,(240,2085,1115,2282),(45,858,520,976),fgm,(0,0,60,0),gain=.86); put(J,(2800,2120,3325,2275),(840,850,1290,976),fgm,(80,0,0,0),gain=.80); put(J,(240,2085,1115,2282),(430,872,930,976),fgm,(60,0,60,0),True,.82)
# ---- tone after the photograph: broad light and dark only
ph=cv2.imread(R+'flat2.jpg',0).astype('f4'); M=np.float32([[1.397,0,IX0-45*1.397],[0,1.4215,IY0-85*1.4215]]); ph=cv2.warpAffine(ph,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); inn=np.zeros((H,W),bool); inn[IY0:IY1,IX0:IX1]=1
def eq(a): lo,hi=np.percentile(a[inn],(3,97)); return np.clip((a-lo)/(hi-lo),0,1)
def low_(a,s): b=np.where(inn,a,0).astype('f4'); return cv2.GaussianBlur(b,(0,0),s)/np.maximum(cv2.GaussianBlur(inn.astype('f4'),(0,0),s),1e-3)
orth=C[...,1]*.55+C[...,2]*.45; g=((low_(eq(ph),24)+.22)/(low_(eq(orth),24)+.22))**.62; g=np.clip(g,.60,1.45); g=g*(1-.75*cv2.GaussianBlur(m,(0,0),6))+.75*cv2.GaussianBlur(m,(0,0),6); C=np.clip(C*g[...,None],0,1)
# ---- wools: one level of sharpness everywhere, forty dyes, muted greens, blues and tans
C=np.clip(C+.55*(C-cv2.GaussianBlur(C,(0,0),2.4)),0,1); h_=noise(1.1,7,81)*.030+noise(.9,2.2,82)*.016; C=np.clip(C*(1+h_[...,None]*1.2),0,1); gy=lum(C)[...,None]; C=np.clip(gy+(C-gy)*.90,0,1); C=cv2.medianBlur((C*255).astype('u1'),3).astype('f4')/255
q=C[inn]; cv2.setRNGSeed(3); _,_,cen=cv2.kmeans(q[::37],44,None,(3,30,.001),2,cv2.KMEANS_PP_CENTERS); f=C.reshape(-1,3); lab=np.concatenate([((f[i:i+200000,None]-cen[None])**2).sum(-1).argmin(1) for i in range(0,len(f),200000)]); C=cen[lab].reshape(H,W,3).astype('f4')*.72+C*.28
# ---- border: light ground with red scrolls, as the photograph has it (light with darker ornament) and White Star's picture (red and gold)
B=np.zeros((H,W,3),'f4'); B[:]=hx('#C2A268'); B*=(1+.05*noise(1.2,8,91)+.035*noise(30,30,92))[...,None]; RD,DK,GN,LT=hx('#8A3A32'),hx('#4A2622'),hx('#5F6B4A'),hx('#E2CF9C'); K=2; lay={n:np.zeros((H*K,W*K),'u1') for n in('b','r','d','g','l')}
def leaf(x,y,l,w,a,b=0.):
    t=np.linspace(0,1,14); u=t*l; o=np.sin(t*math.pi)**.8*w; c=b*l*np.sin(t*math.pi)*.5; L=np.r_[np.c_[u,c+o],np.c_[u[::-1],(c-o)[::-1]]]; q=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); return L@q.T+(x,y)
fil=lambda n,P:cv2.fillPoly(lay[n],[np.int32(P*K*16)],255,AA,4)
def ros(x,y,r):
    for q in range(8): fil('r',leaf(x,y,r,r*.24,q*math.pi/4)); 
    for q in range(8): fil('g',leaf(x,y,r*.62,r*.13,q*math.pi/4+.39))
    cv2.circle(lay['l'],(int(x*K),int(y*K)),int(r*.26*K),255,-1,AA); cv2.circle(lay['d'],(int(x*K),int(y*K)),int(r*.11*K),255,-1,AA)
def scroll(x,y,a,sg,r):   # one unit of a running acanthus scroll
    t=np.linspace(0,4.6,40); q=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); e=r*(.78-.135*t); P=np.c_[e*np.cos(t-2.6),sg*e*np.sin(t-2.6)]@q.T+(x,y)
    for i in range(len(P)-1): cv2.line(lay['r'],tuple(np.int32(P[i]*K)),tuple(np.int32(P[i+1]*K)),255,max(2,int(r*(.17-.0022*i)*K)),AA)
    for tt,l,w,o,n in((.1,.62,.13,-1.1,'r'),(.9,.66,.14,-.9,'g'),(1.7,.60,.13,-.8,'r'),(2.5,.52,.12,-.8,'g'),(3.4,.36,.10,-.6,'r')):
        e=r*(.78-.135*tt); p=np.array((e*math.cos(tt-2.6),sg*e*math.sin(tt-2.6))); d=tt-2.6+math.pi/2+o; fil(n,leaf(*(q@p+(x,y)),l*r,w*r,a+sg*d,.3*sg))
    cv2.circle(lay['r'],(int(P[-1,0]*K),int(P[-1,1]*K)),int(r*.17*K),255,-1,AA); cv2.circle(lay['l'],(int(P[-1,0]*K),int(P[-1,1]*K)),int(r*.07*K),255,-1,AA)
bw=IX0
def vine(x0,y0,x1,y1,n):   # rinceau: a wavy stem, a curling branch with a flower in every bend
    L=math.hypot(x1-x0,y1-y0); a=math.atan2(y1-y0,x1-x0); q=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); p=L/n; A=33.; at=lambda u,v:q@np.array((u,v))+(x0,y0); u=np.linspace(0,L,n*16+1); S_=np.array([at(t,A*math.sin(math.pi*t/p)) for t in u])
    for i in range(len(S_)-1): cv2.line(lay['r'],tuple(np.int32(S_[i]*K)),tuple(np.int32(S_[i+1]*K)),255,int(9*K),AA)
    for i in range(n):
        sg=1 if i%2 else -1; c=np.array(((i+.5)*p,sg*10.)); t=np.linspace(0,5.4,36); e=39-5.6*t; V=np.array([at(c[0]+e_*math.cos(t_-2.9),c[1]+sg*e_*math.sin(t_-2.9)) for e_,t_ in zip(e,t)])
        for j in range(len(V)-1): cv2.line(lay['r'],tuple(np.int32(V[j]*K)),tuple(np.int32(V[j+1]*K)),255,max(3,int((8.5-.13*j)*K)),AA)
        for tt,l,w,o,nm in((.5,30,7.5,-.75,'b'),(1.3,32,8,-.7,'g'),(2.1,30,8,-.7,'b'),(2.9,27,7,-.65,'g'),(3.7,21,6,-.6,'b')):
            e_=39-5.6*tt; z_=tt-2.9; pt=at(c[0]+e_*math.cos(z_),c[1]+sg*e_*math.sin(z_)); fil(nm,leaf(*pt,l,w,a+sg*(z_+math.pi/2+o),.35*sg))
        for h in range(6): fil('r',leaf(*at(*c),15,4.6,h*math.pi/3+i))
        for nm,rr in(('l',5.5),('d',2.4)): cv2.circle(lay[nm],tuple(int(v*K) for v in at(*c)),int(rr*K),255,-1,AA)
        w_=at((i+1)*p,0); [fil('b',leaf(*w_,26,6.5,a+sg*d,.3*sg)) for d in(.5,2.2)]; [fil('g',leaf(*w_,22,6,a-sg*d,-.3*sg)) for d in(.9,2.6)]
mx=(IX0+IX1)/2
for y in(bw*.53,H-bw*.53): vine(mx-74,y,IX0+4,y,7); vine(mx+74,y,IX1-4,y,7)
for x in(bw*.53,W-bw*.53): vine(x,(IY0+IY1)/2,x,IY0+4,6); vine(x,(IY0+IY1)/2,x,IY1-4,6)
for x in((IX0+IX1)/2,): [ros(x,y,62) for y in(bw*.52,H-bw*.52)]
z=lambda n:cv2.resize(lay[n],(W,H),interpolation=cv2.INTER_AREA).astype('f4')[...,None]/255; sh=(1+.10*noise(1.2,8,93))[...,None]
for n,c in(('b',hx('#A0552F')),('g',GN),('r',RD),('l',LT),('d',DK)): a=z(n); B=B*(1-a)+c*sh*a
cor=((X<bw)|(X>W-bw))&((Y<bw)|(Y>H-bw)); B=np.where(cor[...,None],RD*sh,B); lay={n:np.zeros((H*K,W*K),'u1') for n in('r','d','g','l')}
for x in(bw*.52,W-bw*.52):
    for y in(bw*.52,H-bw*.52):
        for q in range(8): fil('l',leaf(x,y,58,15,q*math.pi/4)); fil('g',leaf(x,y,40,8,q*math.pi/4+.39))
        cv2.circle(lay['d'],(int(x*K),int(y*K)),int(13*K),255,-1,AA)
for n,c in(('l',hx('#CBAE74')),('g',GN),('d',DK)): a=z(n); B=B*(1-a)+c*sh*a
e=np.minimum(np.minimum(X,W-1-X),np.minimum(Y,H-1-Y)); inx=np.maximum(np.maximum(IX0-X,X-IX1+1),np.maximum(IY0-Y,Y-IY1+1))   # distance outwards from the picture
for a,b,c in((0,13,DK),(13,24,RD),(24,29,hx('#D9C184'))): B=np.where(((e>=a)&(e<b))[...,None],c*sh,B)
for a,b,c in((0,6,DK),(6,15,hx('#D9C184')),(15,24,RD),(24,28,DK)): B=np.where(((inx>a)&(inx<=b)&(e>=29))[...,None],c*sh,B)
C=np.where(inn[...,None],C,B)
# ---- the weave: ribs run along the piece (Aubusson pieces were woven lying on their side)
rib=np.abs(np.sin(math.pi*Y/4.))**.8; tk=.5+.5*np.sin(math.pi*X/2.6+math.pi*np.floor(Y/4)); lin=(np.clip(C,0,1)**2.2)*((.80+.24*rib)*(.96+.06*tk))[...,None]; out=np.clip(lin*(sys.argv[1:] and float(sys.argv[1]) or 1.),0,1)**(1/2.2); cv2.imwrite('tex/tf_rtap.jpg',(out[...,::-1]*255+.5).astype('u1'),[1,92])
ht=rib*2.2+tk*.5; gx=cv2.Sobel(ht.astype('f4'),cv2.CV_32F,1,0,ksize=3)/8; gy_=cv2.Sobel(ht.astype('f4'),cv2.CV_32F,0,1,ksize=3)/8; n=np.dstack([-gx,gy_,np.ones_like(gx)*1.]); n/=np.linalg.norm(n,axis=2,keepdims=True); cv2.imwrite('tex/tf_rtap_n.png',((n[...,::-1]*.5+.5)*255).astype('u1'))
o=out; org=(np.clip(o[...,1]*.55+o[...,2]*.45,0,1)*255).astype('u1'); a=cv2.resize((o[...,::-1]*255).astype('u1'),(1280,995),interpolation=cv2.INTER_AREA); b=cv2.GaussianBlur(cv2.resize(org,(1360,1060),interpolation=cv2.INTER_AREA),(0,0),5.5); f=cv2.imread(R+'flat2.jpg',0); st=np.vstack([cv2.resize(cv2.convertScaleAbs(f,alpha=1.25,beta=-10),(640,498)),cv2.resize(cv2.convertScaleAbs(b,alpha=1.1),(640,497))]); cv2.imwrite('out/tapestry.jpg',np.hstack([a,cv2.cvtColor(st,cv2.COLOR_GRAY2BGR)]),[1,88])
