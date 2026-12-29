"""Carved oak ornament of the first class lounge: one picture that holds seven pieces, with a height map from which rooms/lounge.py builds real relief.
Drawn by eye after Robert Welch's 1911 photograph of Olympic's lounge (the pier on its right hand side): head and foot of a narrow panel, head and foot of a pilaster, crest and foot of a wide panel, crest over a door. Our own drawing, simpler than the real carving."""
exec(open('tex_fix.py').read())
Q=440; WA,HA=2048,2048; HT=np.zeros((HA,WA),'f4'); BOX={}
class Piece:
    def __init__(s,name,x,y,w,h): s.o=(x,y); s.W,s.H=int(w*Q),int(h*Q); s.h=np.zeros((s.H,s.W),'f4'); BOX[name]=(x,y,s.W,s.H); s.name=name
    def put(s,P,r,k=1.,z=0.,cuts=()):   # one rounded piece of carving. P outline in feet, r how far the rounding runs in from the edge, k its height against r, z how high it lies
        P=np.array(P)*Q; a=np.floor(P.min(0)-4).astype(int); b=np.ceil(P.max(0)+4).astype(int); a=np.maximum(a,0); b=np.minimum(b,(s.W,s.H))
        if (b-a).min()<3: return
        m=np.zeros((b[1]-a[1],b[0]-a[0]),'u1'); fill(m,P-a); d=np.minimum(cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5)/(r*Q),1); e=np.sqrt(np.clip(1-(1-d)**2,0,1))*r*Q*k+z*Q
        for c,w,dp in cuts: g=np.zeros_like(m); line(g,np.array(c)*Q-a,max(1,w*Q)); e-=cv2.GaussianBlur(g.astype('f4')/255,(0,0),1.)*dp*Q
        w=s.h[a[1]:b[1],a[0]:b[0]]; np.copyto(w,np.maximum(e,.6)+cv2.GaussianBlur(w,(0,0),5)*.62,where=m>127)
    def bar(s,P,w0,w1,k=1.,z=.0,gad=0.,n=9):   # scroll band. gad: spacing of the flutes cut across it
        P=np.array(crom2(P,n)); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]; w=np.interp(np.linspace(0,1,len(P)),[0,.5,1],[w0,max(w0,w1)*1.02,w1])[:,None]/2; t=np.linspace(0,pi,9)[1:-1]; cap=lambda i,sg:[tuple(P[i]+sg*T[i]*w[i]*math.sin(q)+N[i]*w[i]*math.cos(q)*sg) for q in t]; O=[tuple(x) for x in P+N*w]+cap(-1,1)+[tuple(x) for x in (P-N*w)[::-1]]+cap(0,-1); cuts=[]
        if gad: L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; cuts=[([tuple(P[i]+N[i]*w[i]*.92-T[i]*w[i]*.35),tuple(P[i]+N[i]*w[i]*.3),tuple(P[i]-N[i]*w[i]*.92-T[i]*w[i]*.45)],.012,.014) for i in(int(np.searchsorted(L,q)) for q in np.arange(gad,L[-1]-gad*.4,gad))]
        else: cuts=[([tuple(x) for x in P[2:-2]],.010,.010)] if min(w0,w1)>.05 else []
        s.put(O,max(w0,w1)/2,k,z,cuts)
    def vol(s,x,y,r,a,sg=1,turn=1.15,z=.01): s.bar(spiral(x,y,r,a,sg,turn,.84,18),r*.52,r*.26,1.,z,n=2); s.put([(x+r*.24*math.cos(t),y+r*.24*math.sin(t)) for t in np.linspace(0,2*pi,16)],r*.24,1.1,z+.012)
    def leaf(s,x,y,l,w,a,b=0.,z=.0,lob=3):   # acanthus leaf with a vein
        t=np.linspace(0,1,70); C=np.array([(q*l,b*l*q*q) for q in t]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; f=(t*lob)%1; e=np.sin(pi*t**.72)**.75*((.66+.34*np.where(f<.8,(f/.8)**.7,(1-f)/.2)) if lob else 1.); e[-1]=0; Z=np.r_[C+N*(w*e)[:,None]+T*(w*.4*e)[:,None],(C-N*(w*e)[:,None]+T*(w*.4*e)[:,None])[::-1]]; c,si=math.cos(a),math.sin(a); g=lambda p:(x+p[0]*c-p[1]*si,y+p[0]*si+p[1]*c); s.put([g(p) for p in Z],w*.8,.85,z,[([g(p) for p in C[4:-6]],.010,.012)]+([([g(C[i]),g(C[min(i+9,69)]+N[i]*sg*w*.62)],.006,.007) for i in(12,28,44) for sg in(1,-1)] if l>.16 else []))
    def shell(s,x,y,r,a0,a1,n=7,z=.0):
        for i,t in enumerate(sorted(np.linspace(a0,a1,n),key=lambda q:-abs(q-(a0+a1)/2))): l=r*(1-.14*abs(t-(a0+a1)/2)/abs(a1-a0)*2); d=(a1-a0)/(n-1)*.50; s.put([(x+.12*r*math.cos(t),y+.12*r*math.sin(t))]+[(x+l*q*math.cos(t+d*e),y+l*q*math.sin(t+d*e)) for q,e in((.80,-1.),(.94,-.75),(1.0,-.25),(1.0,.25),(.94,.75),(.80,1.))],r*d*.75,1.0,z)
        for sg in(-1,1): s.vol(x+sg*r*.26,y+r*.05,r*.24,pi/2,sg,1.0,z+.02)
    def rose(s,x,y,r,z=.012):
        for k,n,o in((1.,5,0.),(.62,5,.6)):
            for i in range(n): t=o+i*2*pi/n; s.put([(x+r*k*(.55*math.cos(t)+.48*math.cos(q)),y+r*k*(.55*math.sin(t)+.48*math.sin(q))) for q in np.linspace(0,2*pi,14)],r*k*.40,.8,z+(1-k)*.03)
        s.put([(x+r*.2*math.cos(q),y+r*.2*math.sin(q)) for q in np.linspace(0,2*pi,12)],r*.2,1.,z+.03)
    def spray(s,P,n,l=.075,w=.018,z=.0):   # thin stem with small leaves
        P=crom2(P,8); s.bar(P,.014,.009,1.,z,n=1); [s.leaf(*P[int((i+.6)/n*(len(P)-1))],l*(1-.3*i/n),w,math.atan2(P[min(len(P)-1,int((i+.6)/n*(len(P)-1))+1)][1]-P[int((i+.6)/n*(len(P)-1))][1],P[min(len(P)-1,int((i+.6)/n*(len(P)-1))+1)][0]-P[int((i+.6)/n*(len(P)-1))][0])+(.8 if i%2 else -.8),0,z,0) for i in range(n)]
    def done(s): x,y=s.o; HT[y:y+s.H,x:x+s.W]=np.maximum(HT[y:y+s.H,x:x+s.W],s.h)
# ---- head of a narrow panel. traced coordinates: pixels of the enlarged photograph, .00485 ft each
f=.00485; c=lambda P,ox=70,oy=20:[((x-ox)*f,(y-oy)*f) for x,y in P]; p1=lambda x,y,ox=70,oy=20:((x-ox)*f,(y-oy)*f)
A=Piece('head',0,0,2.06,1.98)
A.bar(c([(112,430),(112,400),(120,372)]),.040,.050); A.bar(c([(428,430),(428,340),(436,300)]),.040,.050)
A.bar(c([(92,352),(128,336),(142,300),(122,272),(106,262)]),.070,.050,1.,.0); A.vol(*p1(96,372),.060,-1.2,1); A.leaf(*p1(132,330),.20,.050,1.9,.3); A.leaf(*p1(120,275),.17,.045,-2.4,.3); A.leaf(*p1(136,300),.15,.040,.5,-.4)
A.bar(c([(438,300),(420,262),(424,222),(452,196),(470,190)]),.060,.075,1.,.0); A.vol(*p1(456,212),.070,-.9,1); A.leaf(*p1(424,240),.19,.050,2.6,.3); A.leaf(*p1(430,285),.18,.045,1.2,-.3); A.leaf(*p1(448,196),.17,.040,.2,.3)
A.spray(c([(160,395),(195,360),(215,310),(232,275)]),6); A.spray(c([(300,250),(300,300),(330,330),(385,322)]),7); A.spray(c([(240,300),(262,330),(300,322)]),4); A.spray(c([(395,250),(410,215),(396,190)]),3)
A.bar(c([(150,243),(124,214),(128,164),(172,106),(248,66),(330,52),(400,60),(444,84),(462,70),(486,42)]),.170,.200,.62,.0,.085); A.bar(c([(444,86),(470,64),(488,44)]),.110,.050,1.,.03)
A.vol(*p1(158,236),.085,2.2,-1,1.2,.03); A.vol(*p1(482,42),.050,.4,-1,1.,.03); A.vol(*p1(97,124),.075,-.2,-1,1.1,.02); A.leaf(*p1(112,128),.30,.060,-.95,.25,.01); A.leaf(*p1(180,92),.22,.045,2.5,.3); A.leaf(*p1(258,52),.20,.045,3.0,.3)
A.spray(c([(120,80),(150,66),(190,72),(215,58)]),5,.07); A.rose(*p1(162,78),.045)
A.bar(c([(404,92),(440,108),(444,146),(414,170)]),.110,.085,.9,.03,.07); A.vol(*p1(412,152),.085,1.2,1,1.2,.04); A.leaf(*p1(440,120),.22,.060,.9,.4,.03)
A.bar(c([(292,62),(272,100),(292,134),(330,150),(334,192),(300,220),(262,210)]),.090,.070,1.,.035); A.vol(*p1(272,200),.080,.4,-1,1.2,.045); [A.leaf(*p1(x,y),l,.050,a,b,.03) for x,y,l,a,b in((300,140),(.28),(2.7),(.3),(0)) and ((300,140,.28,2.7,.3),(330,150,.24,-.3,.4),(334,180,.26,.6,.4),(310,215,.22,1.5,-.3),(280,110,.24,2.4,.4),(296,75,.22,.5,.4),(262,212,.20,2.6,-.3))]
A.spray(c([(170,190),(200,170),(240,168),(262,150)]),6); A.spray(c([(350,120),(372,140),(376,190),(352,208)]),6); A.rose(*p1(238,262),.105); A.rose(*p1(364,266),.110); A.rose(*p1(206,182),.060); [A.leaf(*p1(x,y),l,.032,a,.2) for x,y,l,a in((222,250,.13,3.0),(256,280,.13,.9),(340,250,.13,-2.6),(392,272,.13,.2),(372,296,.12,1.4),(228,288,.12,2.0))]; A.done()
# ---- foot of a narrow panel, .0047 ft to the pixel
f=.0047; B=Piece('foot',914,0,2.05,1.78); g=lambda *a:c(a,62,0) ; h=lambda x,y:p1(x,y,62,0)
B.bar(g((96,0),(98,30),(84,52)),.040,.055); B.bar(g((440,0),(440,24),(430,48)),.040,.055); B.bar(g((82,48),(118,62),(124,98),(106,130),(84,146)),.055,.070); B.vol(*h(86,60),.060,-1.2,1); B.vol(*h(90,142),.055,2.4,1); [B.leaf(*h(x,y),l,.045,a,b) for x,y,l,a,b in((120,80,.20,.2,.4),(112,120,.18,.8,-.4),(84,30,.16,-2.2,.3),(116,60,.17,-.9,.3))]
B.bar(g((430,48),(456,76),(448,106),(418,122),(386,150),(378,196),(398,236),(428,250)),.070,.095,1.,.0,.0); B.vol(*h(432,66),.070,-.8,1); B.vol(*h(420,150),.095,-1.4,1,1.2,.02); B.vol(*h(420,262),.080,-2.2,1,1.1,.02); [B.leaf(*h(x,y),l,.050,a,b,.01) for x,y,l,a,b in((380,170,.25,2.7,.3),(384,212,.24,2.3,-.3),(400,238,.20,1.3,.3),(452,92,.20,-.4,.4),(452,112,.22,.6,.4),(440,150,.20,-.3,.4))]; B.rose(*h(474,172),.075)
B.spray(g((172,150),(166,110),(176,76),(160,62)),5); B.spray(g((330,190),(320,140),(346,92),(380,72)),7); B.spray(g((236,170),(232,120),(256,100)),4); B.spray(g((280,250),(300,210),(296,180)),4)
B.bar(g((142,158),(112,166),(108,208),(136,262),(196,316),(266,342),(338,342),(392,322),(420,284)),.160,.150,.62,.0,.085); B.vol(*h(138,176),.080,-1.2,1,1.2,.03); B.vol(*h(410,292),.070,.6,-1,1.1,.03); B.bar(g((200,320),(150,328),(110,346),(90,338)),.070,.050,1.,.0); B.vol(*h(98,330),.080,1.0,1,1.2,.01); B.bar(g((388,326),(430,330),(462,344)),.055,.045,1.,.0); B.vol(*h(468,336),.060,1.2,-1,1.1,.01); B.leaf(*h(112,300),.26,.055,-1.9,.3); B.leaf(*h(140,280),.22,.050,2.6,.3)
B.bar(g((188,196),(216,184),(250,204),(252,242),(222,262),(196,248)),.080,.060,1.,.035); B.vol(*h(214,228),.075,1.6,1,1.2,.045); [B.leaf(*h(x,y),l,.048,a,b,.03) for x,y,l,a,b in((250,210,.24,-.5,.4),(252,240,.24,.7,-.3),(196,196,.22,3.6,.3),(216,184,.20,-1.2,.4),(290,262,.22,-.2,.4),(300,300,.20,-1.0,.4))]
B.rose(*h(236,132),.085); B.rose(*h(300,172),.070); B.rose(*h(330,262),.080); [B.leaf(*h(x,y),l,.030,a,.2) for x,y,l,a in((250,120,.12,-.6),(222,144,.12,2.4),(316,170,.11,.1),(346,250,.12,-.7),(342,284,.12,1.0),(286,184,.11,2.7))]; B.done()
# ---- pilaster: head and foot
f=.0041; C=Piece('phead',1770,1424,.46*1.36,1.42); g=lambda *a:c(a,38,72); h=lambda x,y:p1(x,y,38,72)
C.bar(g((42,166),(46,118),(72,92),(112,80),(152,92),(180,118),(184,166)),.030,.030); C.shell(*h(113,146),.200,-pi+.25,-.25,8,.01)
C.bar(g((72,176),(52,204),(58,250),(92,290),(128,304)),.075,.060,1.,.0); C.bar(g((158,300),(176,262),(170,216),(140,190),(150,170)),.080,.055,1.,.02); C.vol(*h(86,186),.055,-1.4,1); C.vol(*h(140,176),.045,1.8,-1); [C.leaf(*h(x,y),l,.050,a,b,.02) for x,y,l,a,b in((78,200,.30,.9,.3),(100,204,.30,1.1,.3),(122,204,.30,1.4,.2),(142,212,.28,1.7,-.2),(166,196,.22,-.8,.4),(172,250,.20,.3,.4),(60,240,.18,2.6,.4),(74,276,.20,2.1,-.3))]
C.leaf(*h(114,300),.16,.045,pi/2,0,.01); C.spray(g((112,322),(96,350),(66,352),(56,392)),6,.07); C.spray(g((116,322),(132,350),(160,352),(172,398)),6,.07); C.rose(*h(114,338),.050); C.done()
f=.0037; D=Piece('pfoot',1770,800,.62,1.36); g=lambda *a:c(a,34,36); h=lambda x,y:p1(x,y,34,36)
D.spray(g((50,60),(62,92),(84,96)),4,.07); D.spray(g((184,56),(172,92),(150,98)),4,.07); D.spray(g((116,100),(108,70),(120,46)),4,.07); D.vol(*h(118,120),.075,-1.0,1); D.leaf(*h(118,104),.20,.045,-1.2,.3); D.leaf(*h(130,120),.18,.045,-.2,.3)
D.bar(g((84,150),(76,180),(98,206),(136,204),(156,176),(148,148)),.070,.060,1.,.0); D.vol(*h(96,160),.055,2.6,1,1.1,.02); [D.leaf(*h(x,y),l,.045,a,b,.02) for x,y,l,a,b in((112,150,.24,.8,.3),(130,150,.22,1.2,.3),(152,160,.20,-.4,.4),(82,196,.18,2.5,.3),(160,190,.18,.6,.4))]
D.bar(g((58,250),(52,282),(68,312),(96,326),(118,340)),.075,.050,1.,.0); D.bar(g((180,250),(186,282),(170,312),(142,326),(118,340)),.075,.050,1.,.0); D.vol(*h(72,250),.055,2.8,1); D.vol(*h(166,250),.055,.4,-1); D.shell(*h(118,312),.235,-pi+.12,-.12,8,.015); D.leaf(*h(118,340),.17,.050,pi/2); [D.leaf(*h(118+s*18,338),.15,.036,pi/2-s*.75,s*-.2) for s in(-1,1)]; D.done()
# ---- crest and foot of a wide panel, crest over a door
def mirror(p): p.h=np.maximum(p.h,p.h[:,::-1])
E=Piece('crest',0,1424,1.90,1.25); X=.95
for s in(-1,1): E.bar([(X+s*.93,1.02),(X+s*.80,.90),(X+s*.62,.86),(X+s*.48,.74),(X+s*.40,.60)],.045,.075); E.vol(X+s*.42,.52,.095,pi/2-s*.4,s,1.2,.02); [E.leaf(X+s*x,y,l,.055,(0 if s>0 else pi)+s*a,s*b,.01) for x,y,l,a,b in((.50,.66,.30,.05,.3),(.62,.84,.28,-.45,.35),(.36,.62,.26,1.0,-.3),(.50,.46,.26,-.9,.3),(.76,.92,.20,.6,.3))]; E.bar([(X+s*.10,.86),(X+s*.26,.80),(X+s*.32,.66),(X+s*.24,.54)],.055,.060,1.,.02)
E.shell(X,.58,.46,-pi+.10,-.10,9,.03); E.leaf(X,.70,.42,.090,pi/2,0,.03); [E.leaf(X+s*.05,.78,.30,.055,pi/2-s*.55,-s*.2,.02) for s in(-1,1)]; E.done()
G_=Piece('wfoot',900,1424,1.90,1.02); X=.95
for s in(-1,1): G_.bar([(X+s*.93,.40),(X+s*.70,.60),(X+s*.46,.68),(X+s*.26,.62)],.045,.070); G_.vol(X+s*.30,.52,.090,pi/2,-s,1.2,.02); [G_.leaf(X+s*x,y,l,.050,(0 if s>0 else pi)+s*a,s*b,.01) for x,y,l,a,b in((.40,.68,.30,-.35,-.3),(.34,.70,.26,.35,.3),(.24,.44,.24,-1.0,.3),(.60,.62,.24,.5,.3))]; G_.spray([(X+s*.10,.30),(X+s*.20,.18),(X+s*.34,.16)],5,.07)
[G_.leaf(X,.62,.34,.070,a,0,.02) for a in(-pi/2,-pi/2+.55,-pi/2-.55)]; G_.rose(X,.60,.150,.03); [G_.rose(X+s*.21,.72,.075,.02) for s in(-1,1)]; [G_.leaf(X+s*.03,.70,.24,.050,pi/2-s*.5,0,.0) for s in(-1,1)]; G_.done()
K_=Piece('door',880,880,2.0,1.22); X=1.0
for s in(-1,1): K_.bar([(X+s*.96,1.02),(X+s*.80,.80),(X+s*.56,.72),(X+s*.40,.56),(X+s*.42,.40)],.060,.100,1.,.0,.075); K_.vol(X+s*.50,.36,.110,pi/2+s*1.2,s,1.2,.02); K_.vol(X+s*.90,1.02,.080,-pi/2,s,1.1,.01); [K_.leaf(X+s*x,y,l,.055,(0 if s>0 else pi)+s*a,s*b,.01) for x,y,l,a,b in((.62,.70,.32,-.55,.35),(.78,.82,.26,-.15,.4),(.46,.62,.30,.8,-.3),(.52,.28,.26,-1.1,.3),(.36,.72,.28,.5,.3))]; K_.rose(X+s*.27,.80,.085,.03); K_.spray([(X+s*.14,.92),(X+s*.34,1.00),(X+s*.56,.94),(X+s*.70,1.02)],6,.08)
K_.shell(X,.50,.44,-pi+.05,-.05,9,.03); K_.put([(X+.17*math.cos(t),.66+.21*math.sin(t)) for t in np.linspace(0,2*pi,24)],.06,.9,.03); K_.rose(X,.66,.105,.075); [K_.leaf(X,.84,.26,.055,pi/2+a,0,.01) for a in(-.6,0,.6)]; K_.done()
# ---- colour, normals, heights
h=cv2.GaussianBlur(HT,(0,0),1.1); al=(cv2.GaussianBlur((HT>.3).astype('f4'),(0,0),.8)); oc=np.clip((cv2.GaussianBlur(h,(0,0),7)-h)/9,0,1); oc2=np.clip((cv2.GaussianBlur(h,(0,0),18)-h)/22,0,1); dy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8; ri=np.clip((h-cv2.GaussianBlur(h,(0,0),5))/7,0,1)
gr=fbm(HA,WA,6,90,4,111)*.5+fbm(HA,WA,20,300,3,112)*.5; col=hx('#B2916C')*np.ones((HA,WA,3))*(1+.07*gr)[...,None]*np.clip(1-.62*oc-.38*oc2+.16*np.clip(dy,-1.5,1.5)+.10*ri,.22,1.35)[...,None]; rgb=np.clip(col,0,1)**(1/2.2); rgb=np.where(al[...,None]>.02,rgb,(np.array((0x8A,0x68,0x46))/255.)); cv2.imwrite('tex/tf_locarv.png',(np.dstack([rgb[:,:,::-1],np.clip(al*1.3,0,1)])*255+.5).astype('u1')); nrm('tf_locarv_n.png',h*.62,1.); np.save('tex/tf_locarv_h.npy',np.clip(HT[::2,::2]/Q*1000,0,255).astype('u1')); import json; json.dump(dict(size=[WA,HA],px=Q,box=BOX),open('tex/tf_locarv.json','w')); print({k:v for k,v in BOX.items()},float(HT.max()/Q))
