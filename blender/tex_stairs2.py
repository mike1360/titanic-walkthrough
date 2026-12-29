"""Textures for the forward Grand Staircase halls (Boat, A, B, C Deck) and the lift lobby of D Deck. gs_* names, all drawn here.
Star floor: research/MATERIALS-FIRST.md, Part 4, "Exact drawing of the star tile". Usage: tex_stairs2.py [star cloth baize plates paint lino]"""
import math,sys; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
AA=cv2.LINE_AA; ONLY=sys.argv[1:]; want=lambda n:not ONLY or n in ONLY
def lin(h): v=np.array([int(h[i:i+2],16)/255 for i in(1,3,5)]); return np.where(v<=.04045,v/12.92,((v+.055)/1.055)**2.4)
def P8(p): return np.int32([[(round(x*16),round(y*16)) for x,y in p]])
def fill(m,p,v=255): cv2.fillPoly(m,P8(p),v,AA,4)
def mottle(n,seed): # inlaid linoleum up close: cloudy ground, cork flecks, a faint streak
    c=fbm(n,n,10,10,4,seed)-.5; f=fbm(n,n,170,170,2,seed+1)-.5; s=fbm(n,n,14,90,3,seed+2)-.5; g=np.random.default_rng(seed+3).normal(size=(n,n)).astype('f4'); g=cv2.GaussianBlur(np.tile(g,(1,1)),(0,0),1.1); g/=g.std(); return .050*c+.040*f+.018*s+.0085*g
# ---------------- the star floor: 6 x 6 ft, sixteen 18 inch squares, stars in squares (0,0) and (2,2)
if want('star'):
    N=2048; S=2; T=N//4; t=T*S; M=np.zeros((t,t),'u1'); a,b=t/3,2*t/3; h=t/2; e=t
    for P in([(0,0),(a,0),(0,a)],[(a,0),(a,a),(h,a)],[(b,0),(b,a),(h,a)]):   # a corner, and the pair on the top side
        for q in range(4):
            fill(M,P); P=[(e-y,x) for x,y in P]
    fill(M,[(h,a),(b,h),(h,b),(a,h)]); M=cv2.resize(M,(T,T),interpolation=cv2.INTER_AREA)
    m=np.zeros((N,N),'f4'); m[:T,:T]=m[2*T:3*T,2*T:3*T]=M/255.
    g=lin('#D9D3C2'); d=lin('#3A3733'); tone=np.repeat(np.repeat(np.random.default_rng(6).uniform(-.016,.016,(4,4)),T,0),T,1).astype('f4')
    w=mottle(N,21)+tone; C=g*(1+w[...,None]*1.0)*(1-m[...,None])+d*(1+2.6*mottle(N,31)[...,None])*m[...,None]
    # joints: a hairline between the squares, and a finer one round every inlaid piece
    x=np.arange(N); q=np.minimum(x%T,T-1-x%T); j=np.exp(-(q/1.15)**2).astype('f4'); J=np.maximum(j[None,:],j[:,None])
    ed=np.abs(cv2.Laplacian(cv2.GaussianBlur(m,(0,0),1.),cv2.CV_32F)); ed=np.clip(ed/ed.max()*1.3,0,1); C=C*(1-.30*J[...,None])*(1-.10*ed[...,None]); save('gs_star.jpg',C)
    n=1024; H=cv2.resize(-J*1.0-.35*ed,(n,n),interpolation=cv2.INTER_AREA)+.9*fbm(n,n,9,9,3,41)+.05*fbm(n,n,120,120,2,42); nrm('gs_star_n.png',H,.55)
if want('lino'):   # the plain floor inside the border line, and the treads: the same stuff without squares. 3 ft
    save('gs_lino.jpg',lin('#D3CCB9')*(1+mottle(1024,51)[...,None])); save('gs_line.jpg',lin('#3A3733')*(1+2.6*mottle(512,61)[...,None]))
# ---------------- plain blue cloth: a close wool rep. Six inches square, 24 ribs to the inch one way
if want('cloth'):
    n=1024; x=np.arange(n)/n; r=np.random.default_rng(9); k=96; yy,xx=np.meshgrid(x,x,indexing='ij'); jit=(fbm(n,n,24,6,3,3)-.5)*.5
    rib=.5+.5*np.cos(2*np.pi*(xx*k+jit)); thr=.5+.5*np.cos(2*np.pi*(yy*k*1.0+.5*np.floor(xx*k+jit+.5))); slub=fbm(n,n,60,8,3,5)-.5; fuzz=r.normal(size=(n,n)).astype('f4'); fuzz=cv2.GaussianBlur(fuzz,(0,0),.9); fuzz/=fuzz.std()
    H=(rib**.7*.7+.3*thr*rib+.16*slub+.05*fuzz).astype('f4'); sh=.70+.42*H+.10*(fbm(n,n,5,5,3,8)-.5)+.03*fuzz
    for nm,c in(('gs_seat.jpg','#3F5468'),('gs_cush.jpg','#46607A')):
        v=lin(c)*1.0; col=v*(sh/sh.mean())[...,None]; hl=np.clip((slub-.25)*3,0,1)[...,None]; col=col*(1+.18*hl); save(nm,col)
    nrm('gs_cloth_n.png',cv2.GaussianBlur(H,(0,0),.7),1.7)
# ---------------- green baize on the swing doors: felted, no weave to be seen. 1 ft
if want('baize'):
    n=1024; r=np.random.default_rng(19); f=np.zeros((n,n),'f4')
    for k in range(9000): x,y=r.integers(0,n,2); a=r.uniform(0,np.pi); l=r.uniform(8,26); b=(x+l*math.cos(a),y+l*math.sin(a)); m_=float(r.uniform(.3,1)); [cv2.line(f,(int(x+ox),int(y+oy)),(int(b[0]+ox),int(b[1]+oy)),m_,1,AA) for ox in(0,-n) for oy in(0,-n)]
    f=cv2.GaussianBlur(f,(0,0),.8); f/=f.max(); c=fbm(n,n,5,5,4,23)-.5; g=fbm(n,n,220,220,2,24)-.5
    save('gs_baize.jpg',lin('#3F5A3C')*(1+.16*c+.30*(f-f.mean())+.14*g)[...,None]); nrm('gs_baize_n.png',f*.8+.5*g+.4*c,1.4)
# ---------------- brass plates, dials and signs, one sheet of sixteenths. Row 0 at the top
if want('plates'):
    n=2048; im=Image.new('RGB',(n,n),(150,112,58)); dr=ImageDraw.Draw(im); F=lambda s,b=1:ImageFont.truetype('/System/Library/Fonts/Supplemental/'+('Times New Roman Bold.ttf' if b==1 else 'Arial Bold.ttf' if b==2 else 'Copperplate.ttc'),s)
    r=np.random.default_rng(4); a=np.asarray(im).astype('f4'); br=(fbm(n,n,300,4,3,8)-.5)[...,None]; a=a*(1+.16*br); im=Image.fromarray(a.clip(0,255).astype('u1')); dr=ImageDraw.Draw(im)
    def txt(x,y,s,f,c): w=dr.textbbox((0,0),s,font=f); dr.text((x-(w[2]+w[0])/2,y-(w[3]+w[1])/2),s,font=f,fill=c)
    dk=(34,24,14)
    for k in range(3):   # Elevator No. 1 to 3: 512 x 256 each
        x0=k*512; dr.rectangle((x0+14,14,x0+498,242),outline=dk,width=5); txt(x0+256,86,'ELEVATOR',F(70),dk); txt(x0+256,172,'No. %d'%(k+1),F(78),dk)
        for x,y in((x0+34,34),(x0+478,34),(x0+34,222),(x0+478,222)): dr.ellipse((x-9,y-9,x+9,y+9),fill=(96,70,34),outline=dk)
    x0=1536; dr.rectangle((x0+14,14,x0+498,242),outline=dk,width=4); txt(x0+256,60,'UP',F(48),dk); txt(x0+256,128,'STOP',F(40),dk); txt(x0+256,196,'DOWN',F(48),dk)
    # the little white sign at the corner of the lift trunk, read off Rau's photograph of A Deck: 7 by 3 inches, thin letters. row 1
    dr.rectangle((0,256,587,511),fill=(232,228,214)); dr.rectangle((5,261,582,506),outline=(196,190,172),width=4); txt(294,384,'ELEVATORS',F(82,2),(34,33,38))
    # a deck dial: half circle, letters E to A from left to right, 1024 x 512
    x0,y0=0,512; dr.rectangle((x0,y0,x0+1023,y0+511),fill=(238,233,216)); cx,cy=x0+512,y0+452
    dr.pieslice((cx-430,cy-430,cx+430,cy+430),180,360,outline=dk,width=8); dr.arc((cx-250,cy-250,cx+250,cy+250),180,360,fill=dk,width=5)
    for i,s in enumerate('EDCBA'):
        t=math.pi*(1-(i+.5)/5); txt(cx+340*math.cos(t),cy-340*math.sin(t),s,F(118),dk); u=math.pi*(1-i/5); dr.line((cx+250*math.cos(u),cy-250*math.sin(u),cx+430*math.cos(u),cy-430*math.sin(u)),fill=dk,width=4)
    # clear brass for whatever else needs it: 1024.., 512..
    for y in range(60): dr.line((1024,512+y*0,1024,512),fill=(150,112,58))
    # enquiry office: a plain board, row 4
    dr.rectangle((0,1024,1535,1279),fill=(26,17,10)); dr.rectangle((16,1040,1519,1263),outline=(170,132,66),width=6); txt(768,1152,'ENQUIRY OFFICE',F(136),(196,156,84)); dr.rectangle((0,1280,1535,1535),fill=(26,17,10)); dr.rectangle((16,1296,1519,1519),outline=(170,132,66),width=6); txt(768,1408,'PURSER',F(136),(196,156,84))
    a=np.asarray(im).astype('f4'); a*=1+.02*r.normal(size=(n,n,1)); im=Image.fromarray(a.clip(0,255).astype('u1')); im.save('tex/gs_plates.jpg',quality=92)
# ---------------- two landing pictures in the taste of 1911, painted for this model: ruins (A to B Deck), women bathing in a wood (B to C Deck)
def strokes(im,sets,an,dj,seed=12):
    h,w=im.shape[:2]; s_=cv2.GaussianBlur(im,(0,0),1.6); out=cv2.GaussianBlur(im,(0,0),8); rb=np.random.default_rng(seed)
    for n_,ln,wd_,jit in sets:
        xs=rb.integers(0,w,n_); ys=rb.integers(0,h,n_); da=rb.normal(0,dj,n_); cj=rb.normal(0,jit,(n_,3))*.22+rb.normal(0,jit,(n_,1)); ls=ln*rb.uniform(.6,1.2,n_)
        for x_,y_,d_,c_,l_ in zip(xs,ys,da,cj,ls): cv2.ellipse(out,(int(x_),int(y_)),(max(1,int(l_)),wd_),float(np.degrees(an[y_,x_]+d_)),0,360,[float(v) for v in s_[y_,x_]*(1+c_/110.)],-1,AA)
    return out
if want('paint'):
    W,Hh=1000,1230; X,Y=np.meshgrid(np.arange(W)/W,np.arange(Hh)/Hh); R3=lambda *c:np.array(c,'f4')
    def soft(m,s): return cv2.GaussianBlur(m,(0,0),s)
    def lay(im,m,c): im[:]=im*(1-m[...,None])+c*m[...,None]
    def mask(*polys,s=1.2):
        m=np.zeros((Hh,W),'u1'); [fill(m,[(x*W,y*Hh) for x,y in P]) for P in polys]; return soft(m.astype('f4')/255,s)
    def tree(im,cx,cy,rx,ry,dark,light,seed,dens=.46):   # masses of leaves with light on the upper left
        q=((X-cx)/rx)**2+((Y-cy)/ry)**2; n_=fbm(Hh,W,26,22,4,seed); m=soft(((n_+.55*(1-q))>(1-dens)).astype('f4')*(q<1.25),1.6); l=np.clip((fbm(Hh,W,40,34,3,seed+7)-.42)*2.2,0,1)*np.clip(.75-((X-cx)/rx*.5+(Y-cy)/ry*.7),0,1); lay(im,m,(dark*(1-l[...,None])+light*l[...,None]))
    def trunk(im,P,w0,w1,c):
        P=np.array(P,float); m=np.zeros((Hh,W),'u1')
        for i in range(24): t=i/23; k=t*(len(P)-1); j=min(int(k),len(P)-2); p=P[j]+(P[j+1]-P[j])*(k-j); cv2.circle(m,(int(p[0]*W),int(p[1]*Hh)),max(1,int((w0+(w1-w0)*t)*W)),255,-1,AA)
        lay(im,soft(m.astype('f4')/255,1.),c)
    def varnish(im,seed): im=im*(1-.42*np.clip(np.hypot((X-.5)*1.25,(Y-.5)*1.1)-.30,0,1)[...,None])*R3(1.03,.97,.80); return np.clip(im+(.010*(fbm(Hh,W,220,180,2,seed)-.5))[...,None],0,1)
    # --- ruins: a broken round temple and three columns of a portico against an evening sky, two small figures with a goat
    sky=R3(.34,.40,.42)*(1-Y[...,None])+R3(.95,.72,.40)*Y[...,None]; g=np.exp(-((X-.40)**2/.10+(Y-.58)**2/.035))[...,None]; im=sky*.62+R3(.95,.70,.36)*g*.42; cl=np.clip(fbm(Hh,W,7,4,5,3)-.52,0,1)*2.2; im=im*(1-.35*cl[...,None])+R3(.80,.62,.42)*.35*cl[...,None]
    hill=.60+.035*np.sin(X*6+1)+.02*np.sin(X*17); lay(im,soft((Y>hill).astype('f4'),2),R3(.27,.30,.30)); hill=.645+.03*np.sin(X*4+3.2)+.012*np.sin(X*23); lay(im,soft((Y>hill).astype('f4'),2),R3(.20,.21,.15)); gr=.70+.03*np.sin(X*5-.6); G=R3(.30,.24,.12)*(1.15-.9*(Y-.7)[...,None])+R3(.22,.16,.06)*(fbm(Hh,W,40,12,3,14)-.4)[...,None]; lay(im,soft((Y>gr).astype('f4'),2),G)
    st,sh=R3(.70,.56,.37),R3(.24,.19,.14)
    def col(x,y0,y1,w,broken=0.):   # a fluted shaft lit from the left
        for i in range(12): a,b=x-w+2*w*i/12,x-w+2*w*(i+1)/12; t=i/11; c=st*(1-t)**.8+sh*t; c=c*(1.08 if i%2 else .90); lay(im,mask([(a,y0),(b,y0),(b,y1-broken*(i/12)),(a,y1-broken*((i-1)/12))],s=.8),c)
        lay(im,mask([(x-w*1.4,y0),(x+w*1.4,y0),(x+w*1.4,y0+.02),(x-w*1.4,y0+.02)]),st*.72)
        if not broken: lay(im,mask([(x-w,y1),(x+w,y1),(x+w*1.6,y1-.045),(x-w*1.6,y1-.045)]),st*.86)
    for x in(.61,.74,.87): col(x,.78,.30,.030)
    lay(im,mask([(.555,.255),(.93,.255),(.93,.212),(.90,.205),(.80,.198),(.72,.206),(.63,.200),(.555,.214)]),st*.80); lay(im,mask([(.54,.205),(.72,.206),(.80,.198),(.94,.205),(.94,.190),(.83,.172),(.70,.180),(.62,.168),(.54,.186)]),st*.98)
    col(.47,.80,.52,.032,.05)
    ar=[(.045,.80),(.045,.46)]+[(.17-.125*math.cos(t),.46-.115*math.sin(t)) for t in np.linspace(0,np.pi,20)]+[(.295,.46),(.295,.80),(.245,.80),(.245,.47)]+[(.17+.075*math.cos(t),.47-.075*math.sin(t)) for t in np.linspace(0,np.pi,20)]+[(.095,.80)]; lay(im,mask(ar),st*.66); lay(im,mask([(.045,.80),(.045,.46),(.068,.40),(.068,.80)]),st*.95)
    tree(im,.07,.33,.17,.13,R3(.075,.085,.035),R3(.34,.30,.10),5,.52); trunk(im,[(.02,.80),(.05,.62),(.07,.40)],.012,.005,R3(.10,.08,.045)); tree(im,.93,.16,.12,.08,R3(.08,.09,.04),R3(.30,.27,.10),15,.40); tree(im,.30,.76,.10,.035,R3(.09,.095,.04),R3(.30,.27,.10),25,.5); tree(im,.68,.80,.16,.03,R3(.09,.09,.04),R3(.32,.28,.10),35,.5)
    for x,y,w,h in((.38,.86,.09,.035),(.55,.90,.12,.04),(.18,.88,.07,.025)): lay(im,mask([(x,y),(x+w,y-.006),(x+w,y+h),(x,y+h)]),st*.62); lay(im,mask([(x,y),(x+w,y-.006),(x+w*.9,y-.018),(x+w*.12,y-.013)]),st*.95)
    for x,c in((.345,R3(.55,.20,.12)),(.385,R3(.18,.25,.33))): lay(im,mask([(x-.012,.845),(x+.013,.845),(x+.008,.800),(x-.007,.800)]),c); cv2.circle(im,(int(x*W),int(.793*Hh)),7,(.50,.36,.24),-1,AA)
    an=fbm(Hh,W,4,3,2,9)*1.6-.5; an=np.where(Y>gr,an*.3,an); save('gs_ruins.jpg',varnish(strokes(im,((5200,22,8,9),(12000,12,5,8),(20000,7,3,6)),an,.45,3),77))
    # --- a pool in a wood, evening light through the trees, three small bathers and a red cloth on the bank
    im=np.ones((Hh,W,3),'f4')*R3(.10,.115,.055); g=np.exp(-((X-.56)**2/.030+(Y-.36)**2/.055))[...,None]; im=im+R3(.86,.70,.36)*g*.95; cl=fbm(Hh,W,30,26,4,4)[...,None]; im=im*(.55+.9*cl)
    pool=((X-.52)/.47)**2+((Y-.745)/.095)**2; ref=np.clip(1-abs(X-.56)/.22,0,1)[...,None]; wat=R3(.13,.165,.13)*(1-ref*.8)+R3(.80,.66,.36)*ref*.8; wat=wat*(.82+.42*fbm(Hh,W,90,8,3,6)[...,None]); bank=soft((Y>.655+.012*np.sin(X*9)).astype('f4'),2); lay(im,bank,R3(.205,.185,.070)*(.6+.9*fbm(Hh,W,50,20,3,16)[...,None])); lay(im,soft((pool<1).astype('f4'),2),wat)
    for x,w,b,k in((.12,.030,.02,1),(.27,.018,-.03,2),(.40,.010,.02,3),(.74,.014,-.02,4),(.86,.032,.03,5)): trunk(im,[(x,.72),(x+b,.45),(x+b*2.2,.14)],w,w*.5,R3(.085,.066,.036)); trunk(im,[(x-w*.45,.72),(x+b-w*.4,.45),(x+b*2.2-w*.2,.14)],w*.28,w*.14,R3(.34,.27,.13))
    for cx,cy,rx,ry,sd,dn in((.16,.17,.34,.20,41,.56),(.84,.16,.34,.20,42,.56),(.50,.05,.55,.10,43,.55),(.05,.48,.14,.12,44,.46),(.95,.50,.13,.12,45,.46),(.30,.63,.16,.035,46,.5),(.80,.64,.18,.035,47,.5)): tree(im,cx,cy,rx,ry,R3(.055,.072,.026),R3(.38,.36,.11),sd,dn)
    sk,ss=R3(.80,.60,.42),R3(.46,.29,.18)
    def nymph(x,y,s,lean,arms,hair):   # small, seen from behind or the side, no more than a few touches
        q=lambda a,b:(x+(a+lean*b)*s,y-b*s); lay(im,mask([q(-.16,0),q(.17,0),q(.21,.30),q(.12,.55),q(.20,.86),q(.07,.98),q(-.07,.98),q(-.18,.84),q(-.10,.55),q(-.20,.28)],s=1.4),sk); lay(im,mask([q(.05,0),q(.17,0),q(.21,.30),q(.12,.55),q(.20,.86),q(.10,.92),q(.05,.5)],s=2.),ss)
        for a in arms: p=[q(*c) for c in a]; m=np.zeros((Hh,W),'u1'); cv2.polylines(m,P8([(u*W,v*Hh) for u,v in p]),False,255,max(2,int(.10*s*W)),AA,4); lay(im,soft(m.astype('f4')/255,1.),sk*.96)
        c=q(.02,1.14); cv2.ellipse(im,(int(c[0]*W),int(c[1]*Hh)),(int(.095*s*W),int(.125*s*W)),0,0,360,[float(v) for v in sk*.98],-1,AA); c=q(.03,1.20); cv2.ellipse(im,(int(c[0]*W),int(c[1]*Hh)),(int(.115*s*W),int(.115*s*W)),0,0,360,[float(v) for v in hair],-1,AA)
    nymph(.44,.775,.085,.10,([(-.14,.86),(-.36,.70),(-.30,.42)],[(.14,.86),(.34,1.06),(.16,1.24)]),R3(.24,.12,.05)); nymph(.545,.790,.078,-.08,([(.15,.86),(.42,.78),(.62,.60)],[(-.14,.85),(-.28,.60),(-.12,.36)]),R3(.42,.25,.08)); nymph(.29,.845,.090,.30,([(-.14,.84),(-.34,.50),(-.40,.06)],),R3(.12,.07,.035))
    lay(im,mask([(.19,.872),(.36,.866),(.41,.893),(.24,.905),(.16,.893)],s=2.),R3(.52,.11,.07)); lay(im,mask([(.36,.872),(.45,.868),(.49,.886),(.40,.895)],s=2.),R3(.70,.62,.46)); lay(im,mask([(.40,.785),(.62,.785),(.62,.80),(.40,.80)],s=5.),R3(.62,.52,.32)*.8)
    an=fbm(Hh,W,4,3,2,19)*2.2-.4; an=np.where(pool<1,an*.10,an); save('gs_nymphs.jpg',varnish(strokes(im,((4200,20,8,9),(11000,11,5,8),(24000,6,3,6)),an,.5,5),78))

# ---------------- the small sign beside the lifts on A Deck: white plate, black letters (Rau's photograph shows ELEV; the rest stands behind a column)
if want('sign'):
    from PIL import Image,ImageDraw,ImageFont
    W_,H_=1024,300; I_=Image.new('L',(W_*2,H_*2),236); D_=ImageDraw.Draw(I_); F_=None
    for p_ in('/System/Library/Fonts/Supplemental/Arial Bold.ttf','/System/Library/Fonts/Helvetica.ttc'):
        try: F_=ImageFont.truetype(p_,268); break
        except OSError: pass
    t_='ELEVATORS'; w_=sum(D_.textlength(c,font=F_)+14 for c in t_)-14; x_=(W_*2-w_)/2
    for c in t_: D_.text((x_,H_*2*.5),c,font=F_,fill=22,anchor='lm'); x_+=D_.textlength(c,font=F_)+14
    a_=np.asarray(I_.resize((W_,H_),Image.LANCZOS)).astype('f4')/255; n_=fbm(H_,W_,6,20,3,77)-.5; v_=np.where(a_<=.04045,a_/12.92,((a_+.055)/1.055)**2.4)*(1+.05*n_); save('gs_elev.jpg',np.dstack([v_*1.0,v_*.975,v_*.90]))

# ---------------- the ironwork of the dome, measured in Rau's photograph of the Boat Deck and the picture taken before 1914: 24 ribs, small ovals on the rim in every other bay, ovals and octagons in turn between them.
# What lies above the middle of the large panels cannot be seen in any picture: the lines there run on to two plain rings. The drawing is polar: a turn is a turn round the rim, the middle is the crown of the dome.
if want('dome'):
    from PIL import Image,ImageDraw
    N_=4096; HD,AD=4.,10.; ph_=np.linspace(0,np.pi/2,2001); S_=np.r_[0,np.cumsum(np.hypot(AD*np.sin(ph_[1:]),HD*np.cos(ph_[1:]))*np.diff(ph_))]; sz=lambda z:float(np.interp(np.arcsin(z/HD),ph_,S_)); ST=S_[-1]
    I_=Image.new('L',(N_,N_),0); D_=ImageDraw.Draw(I_)
    def pt(n,s): r=(1-s/ST)*(N_/2-8); a=2*np.pi*n/24; return (N_/2+r*np.cos(a),N_/2-r*np.sin(a))
    def ln(P,w):
        Q=[]
        for (n0,s0),(n1,s1) in zip(P,P[1:]): k=max(1,int(abs(n1-n0)*40)); Q+=[pt(n0+(n1-n0)*i/k,s0+(s1-s0)*i/k) for i in range(k)]
        Q.append(pt(*P[-1])); w=int(w*2); D_.line(Q,fill=255,width=w,joint='curve'); [D_.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=255) for x,y in(Q[0],Q[-1])]
    el=lambda n,s,a,b,m=48:[(n+a*np.cos(t),s+b*np.sin(t)) for t in np.linspace(0,2*np.pi,m)]
    ri=lambda s:max(.05,1-s/ST); s0,s1=sz(1.27),sz(2.75); sm=(s0+s1)/2; hh=(s1-s0)/2; top=ST*.70; crown=ST*.85; TH,RB_=6.,15.
    for r_,w in((0.,17),(top,10),(crown,12)): ln([(n,r_) for n in np.linspace(0,24,241)],w)
    for k in range(24):
        ln([(k+.5,0),(k+.5,crown)],RB_); ln([(k+.40,0),(k+.40,.20),(k+.60,.20),(k+.60,0)],TH); ln(el(k+.5,sm,.055/ri(sm)*.9,.15),TH)
        if k%2:   # small oval on the rim, a line of leaves above it
            ln(el(k,.385,.125,.365),TH+1)
            for q in(-1,1): ln([(k+q*.125,.38),(k+q*.27,.38),(k+q*.27,.46),(k+q*.33,.46),(k+q*.33,.38),(k+q*.40,.38),(k+q*.40,.20)],TH)
            a_,b_=sz(1.86),sz(3.05); ln([(k,.75),(k,top)],TH)
            for i in range(9):
                s=a_+(b_-a_)*i/8; w=.10*(.55+.45*i/8)/ri(s)
                for q in(-1,1): ln([(k,s),(k+q*w*.7,s+.10),(k+q*w,s+.24)],TH+1.5)
        else:
            for q in(-1,1): ln([(k+q*.40,.20),(k+q*.40,.58),(k+q*.25,.62),(k+q*.22,.66),(k+q*.19,.76),(k+q*.16,.80),(k,.80)],TH)
            for q in(-1,1): ln(el(k+q*.035,.86,.03,.05,16),TH)
            ln([(k,.80),(k,s0)],TH); ln([(k,s1),(k,top)],TH); a_=.31
            if k%4==2: ln(el(k,sm,a_,hh,72),TH+1)
            else:   # octagon with hollow corners
                c_,d_=.10,.30; P=[]
                for qx,qy in((1,-1),(1,1),(-1,1),(-1,-1)):
                    A_=[(k+qx*(a_-c_*np.sin(t)),sm+qy*(hh-d_*np.cos(t))) for t in np.linspace(0,np.pi/2,7)]; P+=A_ if qx*qy>0 else A_[::-1]
                ln(P+[P[0]],TH+1)
            for q in(-1,1): ln([(k+q*a_,sm),(k+q*(.5-.055/ri(sm)*.9),sm)],TH)
    m_=np.asarray(I_.resize((2048,2048),Image.LANCZOS)).astype('f4')[:,:,None]/255; n_=fbm(2048,2048,5,5,4,91)-.5; lin=lambda c:np.array([(v/255.)**2.2 for v in c],'f4'); save('gs_dome.jpg',(lin((250,247,238))*(1+.10*n_[:,:,None]))*(1-m_)+lin((50,45,38))*m_)
