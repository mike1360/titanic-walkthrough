"""Textures for the corrected first class dining saloon. tf_* names.
Floor: traced again, by averaging every repeat that can be seen in the straightened 1911 photograph of Olympic (Underwood). Colours: pieces of Titanic's own floor on the sea bed.
Leather, red silk and oak: White Star's own colour picture of about 1911, and surviving chairs from Olympic. Damask: a first class White Star napkin of about 1910. China: the Crown pattern, raised from the wreck."""
exec(open('tex_fix.py').read())
only=sys.argv[1:]; do=lambda n:not only or n in only
# ---------------- the floor. one repeat is 1.82 ft. a quarter is drawn from the middle of a panel (0,0) to the middle of a star (.5,.5) and mirrored
if do('lino'):
    W=1024; N=W*4; OUT=[(0,.410),(.036,.4375),(.186,.4375),(.200,.425),(.262,.362),(.262,.236),(.405,.236),(.4385,.205),(.4385,.078),(.383,.022),(.383,-.01)]; IN=[(.336,-.01),(.336,.016),(.318,.022),(.285,.055),(.285,.112),(.312,.140),(.342,.140),(.342,.103),(.333,.094),(.333,.073),(.347,.064),(.358,.066),(.387,.097),(.387,.187),(.158,.187),(.122,.222),(.122,.283),(.155,.313),(.180,.310),(.180,.277),(.170,.255),(.177,.238),(.205,.236),(.212,.245),(.212,.345),(.162,.387),(.056,.387),(.026,.360),(.022,.348),(.052,.341),(.059,.328),(.049,.307),(.031,.308),(.020,.300),(.024,.281),(0,.262)]
    LN=[OUT+IN,[(0,-.001),(.025,-.001),(0,.025)],[(.425,-.01),(.425,0),(.443,.018),(.455,.029),(.480,.031),(.480,.118),(.500,.139),(.51,.139),(.51,-.01)],[(-.01,.465),(0,.465),(.014,.478),(.100,.478),(.118,.496),(.118,.51),(-.01,.51)],[(.51,.473),(.5,.473),(.473,.5),(.473,.51),(.51,.51)]]
    ST=[(.51,.245),(.5,.245),(.440,.298),(.325,.298),(.325,.402),(.232,.495),(.232,.51),(.51,.51)]; PT=[(.51,.308),(.5,.308),(.455,.341),(.420,.343),(.415,.361),(.419,.381),(.455,.413),(.471,.419),(.480,.419),(.480,.440),(.474,.448),(.450,.449),(.445,.455),(.445,.474),(.421,.478),(.417,.465),(.404,.447),(.375,.419),(.355,.419),(.353,.440),(.341,.447),(.325,.451),(.283,.495),(.283,.51),(.51,.51)]
    def quarter(polys,v=255):
        m=np.zeros((N//2+8,N//2+8),'u1'); [fill(m,[(x*N,y*N) for x,y in p],v) for p in polys]; m=m[:N//2,:N//2]; t=np.block([[m[::-1,::-1],m[::-1]],[m[:,::-1],m]]); return cv2.resize(t,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255
    ln=quarter(LN); st=quarter([ST]); pt=quarter([PT]); red=np.maximum(ln,st*(1-pt)); ins=np.zeros((N//2+8,N//2+8),'u1'); fill(ins,[(x*N,y*N) for x,y in [(-.01,-.01),(.36,-.01),(.36,.04),(.41,.09),(.41,.21),(.24,.21),(.24,.355),(.19,.41),(-.01,.41)]]); m=ins[:N//2,:N//2]; ins=cv2.resize(np.block([[m[::-1,::-1],m[::-1]],[m[:,::-1],m]]),(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255
    # inlaid linoleum: ground cork in every colour, a slow cloudiness in the big panels, which the photograph shows
    g=fbm(W,W,90,90,3,41); f=np.random.default_rng(3).normal(0,1,(W,W)).astype('f4'); f=cv2.GaussianBlur(f,(0,0),.9,borderType=cv2.BORDER_REFLECT); f/=f.std(); cl=fbm(W,W,9,9,5,42)
    B1,B2,RD,OC=hx('#2C4A6E'),hx('#34567C'),hx('#8E3B2E'),hx('#C79A45'); c=mixc(np.ones((W,W,3))*B2,np.ones((W,W,3))*B1*(.78+.44*cl)[...,None],ins); c=mixc(c,np.ones((W,W,3))*RD,red); c=mixc(c,np.ones((W,W,3))*OC,pt*st)
    c*=(1+.055*f+.16*(g-.5))[...,None]; e=cv2.GaussianBlur(np.maximum(red,pt*st),(0,0),1.1); e=np.clip(4*e*(1-e),0,1)**3; c*=(1-.10*e)[...,None]; save('tf_lino.jpg',c)
# ---------------- green leather. one tile is 1.056 ft, twelve nails
def hide(W,H,seed,n):   # fine pebbled grain with a few soft creases; new, so no cracks and no wear
    d1,w1,_=cells(W,n,seed,.95,H); big=fbm(H,W,5,round(5*W/H),4,seed+2); peb=np.clip(w1/.16,0,1)**.7; q=fbm(H,W,26,round(26*W/H),3,seed+5); q2=fbm(H,W,14,round(14*W/H),3,seed+7); ms=np.clip((fbm(H,W,5,round(5*W/H),3,seed+8)-.42)*3.5,0,1); cr=np.exp(-((q-.5)/.030)**2)*ms*.8+np.exp(-((q2-.47)/.022)**2)*(1-ms)*.5; cr=cv2.GaussianBlur(cr.astype('f4'),(0,0),1.2); fi=np.random.default_rng(seed).normal(0,1,(H,W)).astype('f4'); fi=cv2.GaussianBlur(fi,(0,0),1.); return peb,cr,big,fi/fi.std()
GRN=hx('#4F6B52')*np.array((1.18,.86,1.05))   # a step towards the print's own #69705E: under the page's warm lamps the plain #4F6B52 came out like green paint
if do('hide'):
    W=1024; peb,cr,big,fi=hide(W,W,7,150); h=.30*peb-.26*cr+.04*fi+1.1*big; nrm('tf_hide_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.7)*2.6,1.); c=GRN*((.80+.26*peb)*(.80+.40*big)*(1-.12*cr)*(1+.025*fi))[...,None]; c=c*(1-.05*big[...,None])+np.array((.10,.15,.06))*.05*big[...,None]; save('tf_hide.jpg',c)
    # the boxed edge: tacked down by a row of nails near the lower edge, so the leather is pulled into small folds between them. .27 ft high
    H=256; peb,cr,big,fi=hide(W,H,17,150); X=(np.arange(W)+.5)/W*12; Y=1-(np.arange(H)+.5)/H; U=np.abs((X%1)-.5)*2; V=Y[:,None]; pull=np.where(V>.16,np.clip(1-(V-.16)/.60,0,1)**1.7,np.exp(-((V-.16)/.09)**2)*.7+.3); jit=np.interp(X,np.arange(13),np.r_[(q:=np.random.default_rng(5).uniform(.6,1.3,12)),q[0]]); fold=(1-U[None,:]**1.6)*pull*jit[None,:]; pit=np.exp(-((U[None,:]-1)/.30)**2-((V-.16)/.13)**2)
    h=.30*peb-.2*cr+.04*fi+.5*big+3.4*fold-3.0*np.exp(-((U[None,:]-1)/.36)**2)*pull; nrm('tf_hidee_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.8)*1.5,1.); s=(.80+.26*peb)*(.86+.28*big)*(1-.10*cr)*(1-.34*np.exp(-((U[None,:]-1)/.42)**2)*pull+.10*fold); c=GRN*s[...,None]; save('tf_hidee.jpg',c)
    # the same strip with its nails painted on, for chairs across the room
    m=np.zeros((H*4,W*4),'u1'); [disc(m,(k+.0)*W*4/12,(1-.16)*H*4,W*4/12*.17) for k in range(13)]; m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; hi=np.zeros((H*4,W*4),'u1'); [disc(hi,(k-.03)*W*4/12,(1-.195)*H*4,W*4/12*.075) for k in range(14)]; hi=cv2.resize(hi,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; c=mixc(c,np.ones((H,W,3))*np.array((.36,.22,.075)),m); c=mixc(c,np.ones((H,W,3))*np.array((.85,.62,.28)),hi); save('tf_hiden.jpg',c)
# ---------------- oak. one foot across the grain (u), two feet along it (v)
def oakgrain(W,H,seed,flake=1.):
    X=np.linspace(0,1,W,endpoint=False)[None,:]; w=fbm(H,W,2,3,4,seed)*.55+fbm(H,W,1,7,3,seed+1)*.12; rings=(X*15+w*3.2)%1; early=np.clip(1-rings/.34,0,1)**1.3; r_=np.random.default_rng(seed); po=np.zeros((H,W),'f4')
    for _ in range(15000):
        x=int(r_.integers(0,W)); y=int(r_.integers(0,H)); 
        if r_.random()>.15+.85*early[y,x]: continue
        L=int(r_.uniform(8,46)); cv2.line(po,(x,y),(x+int(r_.integers(-1,2)),min(H-1,y+L)),float(r_.uniform(.4,1)),1)
    fl=np.zeros((H,W),'f4')
    for _ in range(int(210*flake)):   # the silvery flecks of quarter-sawn oak
        x=r_.integers(0,W); y=r_.integers(0,H); L=r_.uniform(14,70); cv2.ellipse(fl,(int(x),int(y)),(int(L),int(r_.uniform(1.5,4))),float(r_.normal(0,13)),0,360,float(r_.uniform(.35,1)),-1)
    fl=cv2.GaussianBlur(fl,(0,0),1.); ton=cv2.GaussianBlur(fbm(H,W,2,140,3,seed+3),(1,41),0); return early,cv2.GaussianBlur(po,(3,5),0),fl,ton,fbm(H,W,3,3,3,seed+4)
if do('oak'):
    W,H=1024,2048; e,po,fl,ton,cl=oakgrain(W,H,11); s=(.80+.22*(1-e))*(.80+.40*ton)*(.86+.28*cl)*(1-.42*po)*(1+.20*fl); c=hx('#8A5630')*(s/s.mean())[...,None]; save('tf_oak.jpg',c.transpose(1,0,2)); nrm('tf_oak_n.png',cv2.GaussianBlur((-.8*po+.12*fl-.18*e).astype('f4'),(0,0),.7).T*1.5,1.)
    f_=np.abs(np.sin(pi*(np.arange(H//2)+.5)/(H//2)*30))**.6; nrm('tf_oakf_n.png',np.tile(f_[:,None],(1,64)).astype('f4')*7.,1.)   # flutes round the thick of the leg
    # wall panelling and sideboards: the older sheet, brought down from honey to the red-brown of the company picture
    for a_,b_,q_ in(('r_oak','tf_oakw',1.5),): x=(cv2.imread(f'tex/{a_}.jpg')[:,:,::-1]/255.)**2.2; l=x.mean(2); s=(l/l.mean())**q_; save(b_+'.jpg',hx('#7E5636')*(s/s.mean())[...,None]*(x/l[...,None]/(x/l[...,None]).mean((0,1)))**.6)
    k=hx('#7E5636')/np.array((.27,.155,.07))
    for n_ in('ostrap','oguil','oband','lion'): x=(cv2.imread(f'tex/s_{n_}.jpg')[:,:,::-1]/255.)**2.2; save(f'tf_{n_}.jpg',x*k)
if do('white'):   # plaster ornament, a touch warmer: #EFEBDF
    k=np.array((.845,.815,.735))/np.array((.83,.81,.76))
    for n_ in('bead','band','scale','strap','guil','shell','lampsq'): x=(cv2.imread(f'tex/s_{n_}.jpg')[:,:,::-1]/255.)**2.2; save(f'tf_{n_}.jpg',x*k)
# ---------------- damask, after a first class napkin: five-pointed stars in a half-drop, a deep border of leafy scrolls. one tile is 22 in square
def acan(m,P,w0,w1,side=1,n=9,L=62,eye=0):   # a leafy scroll: stem, broad curling acanthus lobes on its outer side, a fan of lobes in the eye
    P=np.array(P,float); T=np.gradient(P,axis=0); an=lambda q:math.atan2(T[q][1],T[q][0])
    for i in range(n):
        q=int((i+.5)/n*(len(P)-1)*.86); f=1-.45*i/n; k=(-1 if i%2 else 1); l=L*f*(1. if k>0 else .74); lf=leaf(P[q][0],P[q][1],l,l*.17,an(q)+side*k*(.62 if k>0 else .75),side*k*.55); fill(m,lf); line(m,lf,3,0,True)
        l2=l*.62; lf=leaf(P[q][0],P[q][1],l2,l2*.17,an(q)+side*k*.18,side*k*.35); fill(m,lf)
    taper(m,P,w0,w1)
    if eye:
        e=P[-1]; a=an(-1); [fill(m,leaf(e[0],e[1],eye*(1-.09*abs(j-2)),eye*.15,a+side*(-1.5+.62*j),side*.45)) for j in range(6)]; disc(m,e[0],e[1],eye*.17)
def damask(border):
    S=2; W=1024; m=np.zeros((W*S,W*S),'u1'); u=W*S/22   # pixels to the inch
    def d(ox,oy):
        for j in range(16):
            y=(j+.5)*1.375*u
            if border and y>W*S-6.4*u: continue
            for i in range(8): fill(m,star5((i+.25+.5*(j%2))*2.75*u+ox,y+oy,.42*u))
    wrapd(d,W*S)
    if border:
        b=W*S; 
        def e(ox,_):
            for s in(0,1):   # two mirrored scrolls to the tile
                f=lambda x,y:((x*u if not s else b-x*u)+ox,b-y*u); sg=1 if s else -1
                A=[f(x,y) for x,y in crom2([(0,2.9),(1.5,2.4),(3.2,1.35),(5.0,1.15),(6.7,1.95),(7.1,3.5),(6.1,4.6),(4.9,4.4),(4.5,3.5)],10)]; acan(m,A,17,9,-sg,11,196,150)
                B=[f(x,y) for x,y in crom2([(6.5,1.75),(8.0,1.15),(9.5,1.4),(10.3,2.5),(9.8,3.5),(8.9,3.5)],10)]; acan(m,B,14,8,-sg,8,150,104)
                C=[f(x,y) for x,y in crom2([(1.5,2.4),(1.0,3.5),(1.5,4.6),(2.6,4.6),(2.9,3.9)],10)]; acan(m,C,12,7,sg,6,118,84)
            c=(b/2+ox,b-2.9*u); fill(m,leaf(c[0],c[1]+1.2*u,2.6*u,.55*u,-pi/2)); [fill(m,leaf(c[0],c[1]+1.2*u,2.0*u,.38*u,-pi/2+q*.55,q*.25)) for q in(-1,1)]; c=(ox,b-2.6*u); [fill(m,leaf(c[0],c[1]+.9*u,1.9*u,.36*u,-pi/2+q*.5,q*.2)) for q in(-1,0,1)]
        wrapd(lambda ox,oy:e(ox,oy) if oy==0 else None,b); line(m,[(0,b-.52*u),(b,b-.52*u)],10); line(m,[(0,b-.30*u),(b,b-.30*u)],4)
    return cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255
if do('dam'):
    W=1024; h1,_=threads(W,341,341,3,slub=.6,kind='satin'); h2,_=threads(W,341,341,3,slub=.6,kind='weft'); wx=cv2.GaussianBlur(fbm(W,W,2,300,2,5),(1,25),0); wy=cv2.GaussianBlur(fbm(W,W,300,2,2,6),(25,1),0); wx-=wx.mean(); wy-=wy.mean()
    for n_,bd in(('tf_dam',0),('tf_damb',1)):
        m=damask(bd); s=(1-.115*m)*(1+.045*wx*(1-m)+.045*wy*(1-.4*m)); 
        if bd: s[-14:]*=.985; s[-15:-13]*=.93
        save(n_+'.jpg',np.array((.845,.82,.76))*s[...,None]); nrm(n_+'_n.png',(h1*(1-m)+h2*m)*.42+.28*cv2.GaussianBlur(m,(0,0),1.),1.)
# ---------------- a dinner plate in the Crown pattern: scalloped gilt edge, border of brown scrolls on turquoise panels, house flag and ribbon at the top
if do('plate'):
    W=1024; S=3; N=W*S; c0=N/2; R=N*.492; br=np.zeros((N,N),'u1'); tq=np.zeros((N,N),'u1'); gd=np.zeros((N,N),'u1'); rd=np.zeros((N,N),'u1'); wh=np.zeros((N,N),'u1'); pol=lambda r,a:(c0+R*r*math.cos(a),c0+R*r*math.sin(a))
    sc=lambda a:1-.022*abs(math.cos(6*a))**6; T=np.linspace(0,2*pi,1441); ringp=lambda r:[pol(r*sc(t),t) for t in T]
    line(gd,ringp(.985),.022*R); line(gd,ringp(.775),.007*R); line(br,ringp(.955),.005*R); line(br,ringp(.795),.005*R)
    for k in range(12):
        a=k*pi/6+pi/12; P=lambda u,v:pol((.875+v),a+u)   # one bay of the border: a small crown between scrolls
        fill(tq,[P(u,.066*math.sin(pi*min(1,max(0,(u+.235)/.47)))**.5) for u in np.linspace(-.235,.235,40)]+[P(u,-.066*math.sin(pi*min(1,max(0,(u+.235)/.47)))**.5) for u in np.linspace(.235,-.235,40)])
        [line(br,[P(u,s*.066*math.sin(pi*min(1,max(0,(u+.235)/.47)))**.5) for u in np.linspace(-.235,.235,40)],.006*R) for s in(-1,1)]
        fill(br,[P(x,y) for x,y in((-.055,-.030),(.055,-.030),(.066,.022),(.034,.002),(.0,.040),(-.034,.002),(-.066,.022))]); fill(gd,[P(x,y) for x,y in((-.040,-.021),(.040,-.021),(.044,-.008),(-.044,-.008))])
        for s in(-1,1):
            line(br,[P(s*(.150+.052*(1-.72*q)*math.cos(7.2*q)),.033*(1-.72*q)*math.sin(7.2*q)) for q in np.linspace(0,1,40)],.008*R); line(br,[P(s*(.085+.03*q),-.02+.045*q*q) for q in np.linspace(0,1,9)],.006*R); [fill(br,[P(s*(.205+.022*math.cos(t)),q*.026+.011*math.sin(t)) for t in np.linspace(0,2*pi,14)]) for q in(-1,1)]
        [disc(br,*P(pi/12,v),.009*R) for v in(-.045,0,.045)]; line(br,[P(pi/12,v) for v in(-.07,.07)],.004*R)
    fx,fy=c0,c0-R*.60; f=lambda x,y:(fx+x*R,fy+y*R); fill(rd,[f(-.105,-.075),f(.115,-.055),f(.075,-.005),f(.115,.045),f(-.105,.045)]); fill(wh,star5(*f(-.045,-.014),.036*R)); line(br,[f(-.110,-.095),f(-.110,.085)],.007*R); fill(br,[f(x,.105+.018*math.sin(9*x)) for x in np.linspace(-.17,.17,20)]+[f(x,.140+.018*math.sin(9*x)) for x in np.linspace(.17,-.17,20)])
    g=lambda m:cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255; X,Y=np.meshgrid(np.linspace(-1,1,W),np.linspace(-1,1,W)); c=np.ones((W,W,3))*np.array((.86,.85,.815)); c=mixc(c,np.ones((W,W,3))*hx('#5FB0A8'),g(tq)*.92); c=mixc(c,np.ones((W,W,3))*hx('#7A5230'),g(br)); c=mixc(c,np.ones((W,W,3))*hx('#B8934A')*1.05,g(gd)); c=mixc(c,np.ones((W,W,3))*hx('#A8242A'),g(rd)); c=mixc(c,np.ones((W,W,3))*np.array((.86,.85,.815)),g(wh)); save('tf_plate.jpg',c)
# ---------------- crimson silk lamp shade, gathered into pleats, with a frill at the top and a fringe at the foot. lit from inside
if do('shade'):
    W,H=2048,512; n=72; X=(np.arange(W)+.5)/W*n; V=1-(np.arange(H)+.5)/H; r_=np.random.default_rng(4); j=r_.normal(0,.16,n+1); j[-1]=j[0]; Xj=X+np.interp(X,np.arange(n+1),j); f=np.abs(np.sin(pi*Xj)); d=r_.uniform(.72,1.1,n)[X.astype(int)%n]; pl=.30+.70*f**.8*d; vert=.62+.75*np.exp(-((V-.42)/.30)**2); s=pl[None,:]*vert[:,None]*(1+.05*fbm(H,W,200,20,2,8))
    fr=V<.13; t_=np.abs(np.sin(pi*X*4.5)); s=np.where(fr[:,None],(.18+.62*t_**2)[None,:]*(.55+.45*V[:,None]/.13),s); s*=np.where((V>.125)&(V<.165),.42,1.)[:,None]; tp=V>.90; s=np.where(tp[:,None],(.35+.65*np.abs(np.sin(pi*(Xj+.25))))[None,:]*.62,s); s*=np.where((V>.875)&(V<.90),.40,1.)[:,None]
    col=hx('#9B2F35')*.88+hx('#8A4A38')*.12; warm=np.clip(s-.75,0,1)[...,None]; save('tf_shade.jpg',col*s[...,None]*1.25+warm*np.array((.16,.050,.016)))   # the lamp inside is warm, so the crimson leans a little to brown
# ---------------- forks, knives and spoons, cut out of silver: four strips side by side, handles down
if do('cut'):
    W,H=512,1024; S=4; m=np.zeros((H*S,W*S),'u1'); u=W*S/4; h=H*S; q=lambda k,x,y:((k+.5+x)*u,h*(1-y))
    hd=lambda k,w=.075,y1=.62:fill(m,[q(k,s*a,b) for s in(-1,1) for a,b in ((lambda L:L if s<0 else L[::-1])([(.0,.015),(.15,.03),(.17,.09),(.12,.22),(w*.55,.40),(w*.5,y1)]))])
    hd(0); fill(m,[q(0,x,y) for x,y in((-.04,.60),(.04,.60),(.16,.70),(.17,.78),(-.17,.78),(-.16,.70))]); [fill(m,[q(0,x0-.028,.77),q(0,x0+.028,.77),q(0,x0+.016,.985),q(0,x0-.016,.985)]) for x0 in(-.142,-.047,.047,.142)]
    fill(m,[q(1,x,y) for x,y in((-.10,.02),(.10,.02),(.115,.10),(.085,.40),(.075,.42),(.13,.45),(.145,.70),(.10,.90),(-.02,.985),(-.075,.94),(-.075,.42),(-.085,.40),(-.115,.10))])
    hd(2); fill(m,[q(2,.20*math.sin(t),.80+.185*math.cos(t)) for t in np.linspace(0,2*pi,40)]); hd(3,.07,.70); fill(m,[q(3,.15*math.sin(t),.86+.125*math.cos(t)) for t in np.linspace(0,2*pi,40)])
    a=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA); d=cv2.distanceTransform((a>127).astype('u1'),cv2.DIST_L2,5); hh=np.clip(d/9,0,1); hh=(1-(1-hh)**2)**.5; yy,xx=np.mgrid[0:H,0:W]
    for k,cy,ry in((2,.80,.17),(3,.86,.115)): e=1-(((xx/W*4-k-.5)/(.18 if k==2 else .135))**2+((1-yy/H-cy)/ry)**2); hh=hh-1.3*np.clip(e,0,1)**.8*(e>0)
    nrm('tf_cut_n.png',cv2.GaussianBlur(hh.astype('f4'),(0,0),1.2)*4.,1.); c=np.dstack([np.full((H,W),v) for v in(212,222,228)]).astype('u1'); cv2.imwrite('tex/tf_cut.png',np.dstack([c,a]))
