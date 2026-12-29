"""Textures for the corrected first class lounge, A Deck. tf_lo* names.
Velvet, carpet and cushion patterns: measured in Robert Welch's 1911 photograph of Olympic's lounge (velvet repeat 2.06 ft across, carpet repeat 2.5 ft along strips 27 inches wide).
Green of the velvet: described by a passenger on board Titanic, 11 April 1912. Every exact shade is a guess. All drawings are our own."""
exec(open('tex_fix.py').read())
only=sys.argv[1:]; do=lambda n:not only or n in only; r_=np.random.default_rng(12)
one=lambda h,w,c:np.ones((h,w,3))*hx(c)
# ---------------- figured velvet: cut pile (dark) and loop pile (middle tone) on a satin ground. h runs from the axis of the scrolls (0) to the axis of the pomegranate (1.028), v down
if do('velv'):
    W,H=1536,2048; K=2; w,h=W//2*K,H*K; AXP=1.028; VT=2.60; sx,sy=w/AXP,h/VT; V0=-.10; dk=np.zeros((h,w),'u1'); md=dk.copy()
    def put(P,k):   # k: d cut pile, m loop pile, g back to the ground. drawn three times so that the cloth repeats up and down
        for o in(-VT,0,VT): Q=[(x*sx,(y+o-V0)*sy) for x,y in P]; fill(dk,Q,255 if k=='d' else 0); fill(md,Q,255 if k=='m' else 0)
    S=lambda k,P,a,b=None,n=8:put(stroke(crom2(P,n),a,a if b is None else b),k)
    def stroke(P,a,b): P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]; q=np.interp(np.linspace(0,1,len(P)),[0,.08,.92,1],[.35,1,1,.35])[:,None]*np.linspace(a,b,len(P))[:,None]/2; return [tuple(x) for x in np.r_[P+N*q,(P-N*q)[::-1]]]
    def lob(cx,cy,l,w,an,bend=0.,n=4,k=.42):   # acanthus: the edge steps forward in lobes
        t=np.linspace(0,1,90); C=np.array([(q*l,bend*l*q*q) for q in t]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; f=(t*n)%1; e=np.sin(pi*t**.72)**.75*(1-k+k*np.where(f<.80,(f/.80)**.7,(1-f)/.20)); e[-1]=0; Q=np.r_[C+N*(w*e)[:,None]+T*(w*.35*e)[:,None],(C-N*(w*e)[:,None]+T*(w*.35*e)[:,None])[::-1]]; c,s_=math.cos(an),math.sin(an); return [(cx+a*c-b*s_,cy+a*s_+b*c) for a,b in Q]
    def L(k,x,y,l,b,a,bend=0.):
        big=l>=.098; put(lob(x,y,l,b*1.12,a,bend,4 if l>.15 else 3) if big else leaf(x,y,l,b,a,bend),k)
        if big: c,s_=math.cos(a),math.sin(a); S('g',[(x+u*l*c-bend*l*u*u*s_,y+u*l*s_+bend*l*u*u*c) for u in(.12,.35,.6,.82)],.0065,.004)
    def pet(k,x,y,l,be,a,sc=.07,n=3):   # broad petal with a scalloped end
        q=np.linspace(-1,1,40); r=l*(.80+.20*np.sqrt(np.clip(np.cos(q*pi/2),0,1)))*(1+sc*np.cos(q*n*pi)); P=[(x,y)]+[(x+r_*math.cos(a+be*(q_*(.55+.45*1))),y+r_*math.sin(a+be*q_)) for q_,r_ in zip(q,r)]; put(P,k); [S('g',[(x+l*.34*math.cos(a+b*be),y+l*.34*math.sin(a+b*be)),(x+l*.80*math.cos(a+b*1.25*be),y+l*.80*math.sin(a+b*1.25*be))],.006,.004) for b in(-.36,0,.36)]
    D=lambda k,x,y,r,ry=None:put([(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,2*pi,28)],k); G=.0075
    def bloom(k,x,y,r,n,a=0.,eye='g',er=.26):   # round flower of separate petals
        for i in range(n): t=a+i*2*pi/n; put([(x+r*(.60+.42*math.cos(q))*math.cos(t)-r*(pi/n*.92)*.62*math.sin(q)*math.sin(t),y+r*(.60+.42*math.cos(q))*math.sin(t)+r*(pi/n*.92)*.62*math.sin(q)*math.cos(t)) for q in np.linspace(0,2*pi,18)],k); 
        D(k,x,y,r*.45); [S('g',[(x+r*.30*math.cos(t),y+r*.30*math.sin(t)),(x+r*.62*math.cos(t),y+r*.62*math.sin(t))],G*.9) for t in a+(np.arange(n)+0.)*2*pi/n]; D(eye,x,y,r*er)
    # 1 C scroll with leaf lobes
    out=[(.250,.318),(.236,.300),(.138,.298),(.062,.35),(.027,.425),(.013,.50),(.027,.592),(.054,.668),(.107,.744),(.16,.797),(.228,.842),(.310,.880)]; inn=[(.300,.846),(.23,.785),(.17,.735),(.12,.68),(.085,.60),(.072,.50),(.098,.425),(.150,.365),(.19,.345),(.250,.318)]
    put(crom2(out,6)+crom2(inn,6),'d'); [L('d',x,y,l,.020,a,b) for x,y,l,a,b in((.095,.42,.085,-.35,.5),(.080,.49,.075,-.10,.6),(.088,.60,.080,.15,-.5),(.12,.675,.085,.35,-.5),(.175,.735,.085,.45,-.5))]; S('g',[(.20,.320),(.115,.345),(.058,.42),(.043,.50),(.056,.59),(.085,.67),(.135,.74),(.20,.795),(.27,.845)],.009)
    # 2 eye of the scroll, veined leaf below it
    D('d',.222,.500,.098); D('g',.190,.500,.046,.072); D('m',.192,.505,.024,.046); S('g',[(.262,.425),(.296,.480),(.292,.540),(.258,.585)],.010); L('m',.245,.800,.26,.062,-2.10,.28); S('g',[(.236,.785),(.190,.715),(.150,.640),(.128,.590)],.008); [S('g',[(.20+q*.05,.73+q*.09),(.225+q*.05,.690+q*.09)],.006) for q in(-1.,0,1.)]; [S('g',[(.19+q*.05,.73+q*.09),(.155+q*.05,.725+q*.09)],.006) for q in(-1.,0,1.)]
    # 3 dark wing between scroll and star flower
    put(crom2([(.236,.372),(.335,.372),(.41,.357),(.494,.342),(.575,.385),(.500,.425),(.433,.486),(.395,.562),(.380,.653),(.372,.728),(.345,.815),(.27,.790),(.206,.728),(.213,.622),(.297,.577),(.318,.50),(.244,.425),(.236,.372)],6),'d'); [bloom('g',x,y,.048,5,a,'d',.30) for x,y,a in((.372,.440,.2),(.335,.588,.6),(.285,.742,.1))]; [L('d',x,y,.10,.026,a,b) for x,y,a,b in((.500,.350,-.20,.5),(.470,.430,.25,-.6),(.402,.560,.25,-.5),(.384,.680,.35,-.5))]; [S('g',P,.007) for P in([(.430,.385),(.480,.370),(.540,.383)],[(.360,.660),(.352,.720),(.330,.780)],[(.270,.395),(.310,.420),(.325,.460)])]
    # 4 petals, round leaf, trefoil
    [L('d',.440+.030*math.cos(t),.744+.030*math.sin(t),.055,.022,t) for t in np.arange(5)*2*pi/5+.3]; D('d',.440,.744,.012); D('d',.524,.842,.052,.066); S('g',[(.500,.800),(.524,.845),(.548,.892)],.007); [S('g',[(.524,.845),(.524+a,.822)],.006) for a in(.034,-.034)]; S('d',[(.496,.885),(.450,.905),(.390,.895),(.330,.872)],.014,.022)
    for x,y in((.236,.972),(.365,.986)): D('d',x,y,.060); S('g',[(x-.020,y-.036),(x,y),(x+.018,y+.036)],.007)
    D('m',.280,1.092,.058); S('m',[(.29,.875),(.300,.96),(.290,1.05)],.016); D('d',.301,1.015,.020)
    # 5 leafy spear and palmette on the axis of the scrolls
    S('d',[(0,.845),(0,.95),(0,1.055)],.016); [L('d',0,y,.070,.017,-pi/2+a,b) for y in(.905,.950,.995,1.040) for a,b in((.62,-.4),)]; L('d',0,.905,.075,.018,-pi/2)
    for t,l in((-pi/2,.225),(-1.10,.215),(-.66,.195),(-.22,.180),(.18,.150)): L('m',0,1.300 if t>-1.2 else 1.29,l,.034,t,.10); S('g',[(.03*math.cos(t),1.29+.03*math.sin(t)),(l*.85*math.cos(t),1.29+l*.85*math.sin(t))],.006)
    D('d',0,1.300,.030); [L('d',.02,1.335,.11,.022,a,b) for a,b in((.55,-.4),(1.15,-.3))]
    # 6 tall plume scroll above, 7 cluster of small leaves, thin ribbon
    put(crom2([(.285,-.075),(.259,-.014),(.251,.092),(.266,.183),(.312,.259),(.380,.292),(.456,.276),(.470,.238),(.433,.206),(.403,.138),(.395,.062),(.403,-.030),(.440,-.082),(.360,-.110),(.285,-.075)],6),'d'); bloom('g',.332,.035,.050,5,.4,'d',.30); [L('d',.268,y,.085,.022,a,.5) for y,a in((.020,-2.55),(.110,-2.75),(.200,2.95))]; S('g',[(.300,.105),(.318,.180),(.365,.240),(.425,.252)],.009); [S('g',[(.325+q*.03,.185+q*.03),(.372+q*.02,.170+q*.04)],.006) for q in(0,1,2)]; [L('d',.436,y,.070,.018,a,-.4) for y,a in((-.05,-.5),(.02,-.1),(.10,.25))]
    for x,y,a in((0,-.035,-pi/2),(.055,-.015,-.95),(.105,.010,-.6),(.030,.040,-1.3),(.078,.062,-.75),(0,.085,-pi/2),(.042,.110,-1.1),(.012,.150,-1.4)): L('d',x,y+.045,.062,.021,a)
    [D('d',x,y,.012) for x,y in((0,.190),(.030,.165),(.075,.120),(.118,.070))]; S('m',[(.120,-.020),(.183,.070),(.215,.085),(.250,.077)],.013)
    # 8 acanthus leaf pointing to the scrolls
    S('d',[(.850,.100),(.760,.150),(.660,.165),(.560,.120),(.480,.090)],.050,.014); [L('d',x,y,l,.026,a,b) for x,y,l,a,b in((.80,.130,.10,-2.5,.5),(.80,.140,.11,2.2,-.5),(.72,.160,.12,-2.6,.5),(.72,.165,.12,2.35,-.5),(.64,.160,.11,-2.7,.5),(.64,.165,.11,2.5,-.5),(.57,.125,.08,-2.8,.4),(.57,.130,.08,2.7,-.4),(.86,.110,.09,-.6,.4))]; S('g',[(.840,.104),(.760,.148),(.660,.162),(.570,.124)],.007)
    # 9 axis of the pomegranate: drops, dots, rays, the big flower
    X=AXP; L('d',X-.110,.060,.115,.040,pi/2); S('g',[(X-.110,.085),(X-.110,.145)],.006); S('d',[(X-.110,.068),(X-.085,.020),(X-.030,-.005),(X,-.010)],.012); L('d',X,-.020,.120,.034,pi/2)
    [D('d',X-a,y,.020) for a,y in((0,.198),(.044,.222),(.092,.252))]; [S('m',[(X-a,y),(X-a*2.0,y+.150)],.007) for a,y in((0,.225),(.044,.250),(.092,.282),(.022,.245),(.068,.270))]
    for t,l,b in((pi/2,.205,.36),(2.32,.250,.35),(-2.36,.262,.36),(3.12,.275,.36),(-pi/2,.190,.36)): pet('d',X,.665,l,b,t); 
    D('m',X,.665,.072); D('g',X,.665,.052); D('d',X,.665,.036); D('g',X,.665,.014); [D('d',X+.062*math.cos(t),.665+.062*math.sin(t),.009) for t in np.arange(12)*pi/6+pi/12]
    # 10 rose, star flower, sprig
    [pet('m',.790,.380,.140,.50,a,.06) for a in np.arange(6)*pi/3+.2]; [pet('m',.790,.380,.085,.60,a,.05) for a in np.arange(5)*2*pi/5+.7]; [S('d',[(.790+r*math.cos(t),.380+r*math.sin(t)) for t in np.linspace(b,b+1.5,7)],.008) for r,b in((.058,.2),(.066,2.3),(.060,4.4),(.090,1.2),(.094,3.4),(.088,5.5))]; D('d',.790,.380,.026); [L('m',.790+.115*math.cos(t),.380+.115*math.sin(t),.075,.024,t) for t in(-2.4,-.9,.5,2.0)]; D('g',.790,.380,.012)
    for t in np.arange(6)*pi/3+.26: put(leaf(.650+.012*math.cos(t),.607+.012*math.sin(t),.132,.044,t),'m'); S('d',[(.650+.03*math.cos(t),.607+.03*math.sin(t)),(.650+.095*math.cos(t),.607+.095*math.sin(t))],.012,.006)
    D('d',.650,.607,.030); D('g',.650,.607,.012); S('m',[(.690,.700),(.725,.780),(.700,.880),(.610,.930)],.012); [L('m',.728,.790,.080,.026,a) for a in(-.4,.7,1.7)]; [L('m',.668,.905,.075,.024,a) for a in(.6,2.3)]
    # 11 bowl of leaves under the flower
    put(crom2([(.600,.925),(.655,1.010),(.750,1.082),(.865,1.128),(1.03,1.150),(1.03,1.092),(.970,1.082),(.875,1.060),(.775,1.010),(.690,.950),(.600,.925)],6),'d'); [L('d',x,y,.085,.024,a,.4) for x,y,a in((.660,1.010,2.3),(.750,1.075,2.0),(.860,1.120,1.8))]; S('g',[(.650,.965),(.745,1.045),(.860,1.095),(.980,1.118)],.008)
    put(crom2([(.785,.870),(.800,.945),(.860,1.020),(.955,1.062),(.990,1.040),(.940,.985),(.880,.920),(.785,.870)],6),'d'); S('g',[(.815,.905),(.860,.975),(.930,1.030)],.007); D('d',X,.985,.066,.080); D('g',X,.985,.040,.052); D('m',X,.985,.020,.028); [D('d',X-.090,y,.019) for y in(.935,.985,1.030)]
    # 12 below the bowl: buds, a pale cartouche, garland
    D('d',X,1.180,.017); [D('d',X-a,y,.023,.028) for a,y in((.062,1.240),(.200,1.222),(.330,1.320),(.130,1.590))]; D('d',X,1.625,.024,.030); [S('d',[(X-.062,1.24),(X-.130,1.215),(X-.200,1.222),(X-.275,1.262),(X-.330,1.320)],.010)]
    D('m',X,1.450,.215,.155); D('g',X,1.450,.180,.124); [L('d',X-.012,1.455,.120,.030,a,b) for a,b in((-2.55,.4),(2.95,-.4))]; S('d',[(X,1.400),(X,1.470),(X,1.540)],.014); L('d',X,1.440,.075,.022,-pi/2); [D('d',X-.198*math.cos(t),1.45+.140*math.sin(t),.010) for t in np.linspace(-1.2,1.2,7)]
    S('m',[(.500,1.150),(.545,1.255),(.605,1.340),(.665,1.425),(.700,1.500)],.014); [L('m',x,y,.075,.024,a) for x,y,a in((.520,1.195,.1),(.540,1.245,2.5),(.590,1.315,.2),(.610,1.350,2.6),(.655,1.415,.3),(.680,1.455,2.7))]; bloom('d',.620,1.352,.058,5,.3,'g',.36); bloom('d',.490,1.130,.050,5,.9,'g',.34); bloom('m',.710,1.530,.062,6,.2,'d',.30)
    put_=put; put=lambda P,k:put_([(x,y-.20) for x,y in P],k)
    # 13 seen on the rolled arm: trellis diamond with leafy scrolls on the axis of the scrolls, two hanging ribbons round a pale drop on the other axis, a dark garland below
    for P,a,b in(([(.235,2.020),(.150,2.060),(.090,1.990),(.105,1.900),(.180,1.850),(.255,1.880),(.262,1.945),(.215,1.965)],.030,.060),([(.225,2.040),(.330,2.075),(.420,2.040),(.455,1.960),(.415,1.895),(.345,1.900),(.330,1.955),(.365,1.975)],.034,.050),([(.030,1.905),(.060,1.830),(.045,1.750),(0,1.705)],.040,.022),([(.440,2.110),(.505,2.190),(.500,2.290),(.430,2.350),(.360,2.330),(.350,2.275),(.390,2.260)],.052,.034)): S('d',P,a,b)
    [L('d',x,y,l,.026,a,b) for x,y,l,a,b in((.115,1.905,.09,-2.6,.4),(.165,1.855,.10,-1.7,.5),(.235,1.860,.10,-.9,.4),(.100,1.985,.09,2.7,-.4),(.340,2.070,.10,.9,.4),(.440,2.000,.10,.1,.5),(.430,1.905,.09,-.8,.4),(.500,2.200,.10,-.1,.5),(.485,2.310,.09,.8,.4),(.055,1.820,.09,-.3,.4),(.040,1.760,.08,-.9,.3))]
    q=[(0,1.985),(.180,2.150),(0,2.315)]; put([(0,1.965),(.205,2.150),(0,2.335)],'d'); put([(0,1.995),(.170,2.150),(0,2.305)],'g')
    for i in range(-4,5):
        for a in(-1,1): t=i*.0365; P=[(t+a*(y-2.15)*1.10,y) for y in np.linspace(1.98,2.32,60)]; P=[p for p in P if 0<=p[0]+.01 and abs(p[0])/.166+abs(p[1]-2.15)/.151<1.]; len(P)>3 and S('d',P,.0085,n=2)
    S('d',[(.030,2.350),(.120,2.390),(.215,2.375),(.290,2.415)],.024,.030); L('d',0,2.345,.115,.034,pi/2)
    S('d',[(X-.025,1.880),(X-.075,1.985),(X-.120,2.105),(X-.155,2.250)],.050,.092); [D('g',X-a,y,.022,.027) for a,y in((.068,1.985),(.105,2.085),(.138,2.185))]; put([(X-.215,2.225),(X-.150,2.200),(X-.095,2.240),(X-.120,2.290),(X-.150,2.255),(X-.180,2.300)],'d')
    D('m',X,2.060,.045,.095); D('g',X,2.070,.028,.070); L('d',X,1.900,.110,.022,pi/2); S('d',[(X-.050,1.900),(X-.140,1.880),(X-.230,1.930),(X-.290,2.030),(X-.370,2.065)],.018,.034); [L('d',X-a,y,.085,.022,b,.4) for a,y,b in((.300,2.040,2.4),(.365,2.065,-2.8),(.225,1.930,-2.2))]
    g_=crom2([(0,2.490),(.140,2.520),(.270,2.480),(.400,2.500),(.520,2.550),(.640,2.505),(.760,2.460),(.900,2.490),(1.028,2.540)],8); S('d',[(x,y) for x,y in g_],.022,n=2)
    for i,(x,y) in enumerate(((.060,2.500),(.190,2.515),(.315,2.480),(.440,2.520),(.560,2.545),(.685,2.480),(.810,2.465),(.930,2.505))): bloom('d',x,y,.060+.010*(i%2),5+(i%3==0),i*.9,'g',.30); [L('d',x+.045*math.cos(a),y+.045*math.sin(a),.085,.024,a,.3) for a in(i*1.3+.5,i*1.3+3.4)]
    bloom('d',X,2.530,.078,7,.2,'g',.30); [L('d',x,y,.080,.022,a,.4) for x,y,a in((.13,2.560,1.2),(.38,2.555,1.7),(.62,2.590,1.4),(.86,2.540,1.9),(.25,2.430,-1.5),(.50,2.470,-1.3),(.74,2.410,-1.7))]
    put=put_
    # big leaves rising on both sides of the palmette. this middle part is our own: the photograph does not show it
    S('d',[(.020,1.400),(.120,1.500),(.270,1.530),(.400,1.450),(.440,1.330),(.390,1.240),(.310,1.245)],.030,.050); [L('d',x,y,l,.046,a,b) for x,y,l,a,b in((.110,1.490,.17,-.95,.4),(.150,1.510,.16,1.05,-.5),(.255,1.530,.17,-1.35,.4),(.290,1.530,.17,.75,-.4),(.385,1.465,.16,-2.35,-.4),(.405,1.440,.17,.35,-.5),(.440,1.330,.14,-.15,-.4))]; pet('d',.330,1.262,.090,.62,2.7,.08); pet('d',.325,1.262,.078,.55,1.4,.08)
    S('m',[(.300,1.575),(.420,1.640),(.560,1.620),(.660,1.560)],.014); [L('m',x,y,.110,.036,a,.3) for x,y,a in((.330,1.595,1.9),(.410,1.637,.9),(.500,1.630,-1.2),(.560,1.620,1.0),(.620,1.590,-1.3))]
    [pet('m',X-.010,1.725,l,b,t,.07) for t,l,b in((-2.3,.150,.40),(3.05,.165,.42),(2.15,.140,.42))]; D('d',X,1.725,.040); D('g',X,1.725,.016)
    # small filling in the open ground
    for x,y,a in((.780,1.700,-.8),(.620,.200,1.9),(.600,1.790,-2.2)):
        S('m',[(x,y),(x+.055*math.cos(a),y+.055*math.sin(a))],.009); L('m',x+.05*math.cos(a),y+.05*math.sin(a),.070,.022,a); [L('m',x+.02*math.cos(a),y+.02*math.sin(a),.055,.018,a+b) for b in(.9,-.9)]
    f=lambda m:cv2.resize(m,(W//2,H),interpolation=cv2.INTER_AREA).astype('f4')/255; both=lambda m:np.hstack([m,m[:,::-1]]); d_,m_=both(f(dk)),both(f(md)); pile=np.clip(d_+m_,0,1)
    # the cloth itself: satin ground with fine lengthwise lines, pile standing up from it and leaning a little this way and that
    rr=np.random.default_rng(4); X,Y=np.meshgrid(np.arange(W),np.arange(H)); wire=(.5+.5*np.sin(2*pi*Y*(H//4)/H))*.6+.4; ln=np.repeat(rr.normal(0,1,W//2)[None],2,1).reshape(1,-1) if 0 else np.interp(np.arange(W),np.arange(0,W+2,2),np.r_[(z:=rr.normal(0,1,W//2)),z[0]])[None]
    nap=fbm(H,W,7,5,4,41); nap2=fbm(H,W,40,30,3,42); gr=cv2.GaussianBlur(rr.normal(0,1,(H,W)).astype('f4'),(0,0),.75); gr/=gr.std(); st=cv2.GaussianBlur(rr.normal(0,1,(H,W)).astype('f4'),(0,0),sigmaX=.7,sigmaY=7); st/=st.std()
    GND,PIL,LOP=hx('#C2BEA0'),hx('#5A684E'),hx('#8B9478'); c=np.ones((H,W,3))*GND*(1+.045*st+.03*ln+.06*nap)[...,None]; pd=np.ones((H,W,3))*PIL*(1+.13*gr+.16*nap+.10*nap2)[...,None]; lo_=np.ones((H,W,3))*LOP*(.80+.30*wire+.06*gr+.08*nap)[...,None]
    e=np.clip(cv2.GaussianBlur(pile,(0,0),5.)-pile,0,1); c*=(1-.55*e)[...,None]; c=mixc(c,lo_,m_); c=mixc(c,pd,d_); rim=np.clip(d_-cv2.GaussianBlur(d_,(0,0),3.),0,1); c*=(1+.55*rim)[...,None]; save('tf_lovelv.jpg',c)
    ht=cv2.GaussianBlur(d_,(0,0),2.4)*7+cv2.GaussianBlur(m_,(0,0),1.8)*3.4+(gr*.28*d_+wire*.8*m_)+(st*.10)*(1-pile); nrm('tf_lovelv_n.png',ht.astype('f4'),1.); np.save('out/velv_mask.npy',np.stack([d_,m_])) if 0 else None
# ---------------- Axminster carpet. strips 27 inches wide run across the ship (u); the pattern repeats every 2.5 ft along the strip and drops by half from strip to strip. v runs to the bow
if do('carp'):
    # the pattern is the photograph's own: tex_fix_lounge_carpet.png is the mean of every repeat that can be seen on the floor of Robert Welch's 1911 picture (public domain), straightened and laid over one another
    CW,CH=2.5,4.445; W,H=1280,2276; q=(cv2.imread('tex_fix_lounge_carpet.png',0).astype('f4')-128)/36; m,mm=q.shape; P=np.pad(q,6,mode='wrap'); X,Y=np.meshgrid((np.arange(W)+.5)/W*CW,(1-(np.arange(H)+.5)/H)*CH); t=Y/(CH/2); u=(X-CW/2*t)/CW; o=cv2.remap(P,((u%1)*mm+6).astype('f4'),((t%1)*m+6).astype('f4'),cv2.INTER_CUBIC)
    o=blur(o,5); o=o+1.4*(o-blur(o,17))+.6*(o-blur(o,42)); o=blur(np.tanh(o/o.std()*.95)*1.35,3.)
    # leaves and stems are drawn again, crisp, along the pale scrolls and in the dark hollows which the average shows. everything is drawn twice, half a repeat apart, as in the weave
    G=128; h0,w0=int(CH*G),int(CW*G); lo_=cv2.resize(o,(w0,h0),interpolation=cv2.INTER_AREA); J=np.gradient(blur(lo_,3.)); jx,jy=J[1],J[0]; a_,b_,c_=(blur((u*v).astype('f4'),6.) for u,v in((jx,jx),(jx,jy),(jy,jy))); th=.5*np.arctan2(2*b_,a_-c_)+pi/2; coh=np.hypot(a_-c_,2*b_)/(a_+c_+1e-9)
    val=lambda A,x,y:A[int(y*G)%h0,int(x*G)%w0]; cov=np.zeros((h0,w0),'u1'); R=np.random.default_rng(8)
    def mark(x,y,r): [cv2.circle(cov,(int((x+a)*G)%w0+ox,int((y+b)*G)%h0+oy),int(r*G),1,-1) for a,b in((0,0),(1.25,2.2225)) for ox in(-w0,0,w0) for oy in(-h0,0,h0)]
    K=2; q=W*K/CW; m0=lambda:np.zeros((H*K,W*K),'u1'); stm,pl,lt,dk,dl=m0(),m0(),m0(),m0(),m0()
    def at(m,Q):   # Q in feet on the tile
        for a,b in((0,0),(1.25,2.2225)):
            P_=np.array([((x+a)*q,(y+b)*q) for x,y in Q]); c0=P_.mean(0); P_-=np.floor(c0/(W*K,H*K))*(W*K,H*K); lo,hi=P_.min(0),P_.max(0)
            for ox in(-W*K,0,W*K):
                for oy in(-H*K,0,H*K):
                    if hi[0]+ox>0 and lo[0]+ox<W*K and hi[1]+oy>0 and lo[1]+oy<H*K: fill(m,[tuple(z) for z in P_+(ox,oy)])
    def half(Q): n=len(Q)//2; return Q[:n]+[Q[n-1-k] and tuple((np.array(Q[n-1-k])+np.array(Q[n+k]))/2) for k in range(n)]
    def lf(x,y,l,w,a,b,pale=True): Q=leaf(x,y,l,w,a,b); at(pl if pale else dk,Q); at(lt if pale else dl,half(Q))
    def strip(P,a,b): P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[-T[:,1],T[:,0]]; w_=np.linspace(a,b,len(P))[:,None]/2; return [tuple(z) for z in np.r_[P+N*w_,(P-N*w_)[::-1]]]
    ros=[(1.10,(-.93)%CH,.165)]; mark(*ros[0][:2],.20); bl=blur(lo_,10)-blur(lo_,24); bl[coh>.55]-=.3      # the bright bloom, and four lesser ones where the average is round and pale
    for _ in range(4):
        z=np.where(cov[:h0//2]>0,-9,bl[:h0//2]); y,x=np.unravel_index(z.argmax(),z.shape); ros.append((x/G,y/G,.085)); mark(x/G,y/G,.17)
    for x,y,r in ros[1:]: mark(x,y,.01)
    stems=[]; z=lo_.copy(); fol=lambda x,y,d,sg:None
    for _ in range(400):
        zz=np.where(cov>0,-9,z)[:h0//2+2]; k=zz.argmax(); y0,x0=np.unravel_index(k,zz.shape)
        if zz[y0,x0]<.42: break
        line_=[]
        for sg in(1,-1):
            x,y=x0/G,y0/G; d=val(th,x,y)+(0 if sg>0 else pi); P_=[]
            for n in range(110):
                a=val(th,x,y); a=a if math.cos(a-d)>0 else a+pi; d=d+.55*math.atan2(math.sin(a-d),math.cos(a-d)); x+=.018*math.cos(d); y+=.018*math.sin(d); nx,ny=-math.sin(d),math.cos(d); v=[val(lo_,x+nx*e,y+ny*e) for e in(-.03,0,.03)]; sh_=(np.argmax(v)-1)*.006; x+=nx*sh_; y+=ny*sh_
                if val(lo_,x,y)<.18 or (val(cov,x,y) and n>2): break
                P_.append((x,y))
            line_=line_+P_ if sg>0 else P_[::-1]+[(x0/G,y0/G)]+line_
        [mark(x,y,.050) for x,y in line_[::2]]
        if len(line_)>9: stems.append(line_)
    for P_ in stems:
        P_=[tuple(v) for v in np.c_[[np.convolve(np.pad(np.array(P_)[:,k],3,mode='edge'),np.ones(7)/7,'valid') for k in(0,1)]].T]; L_=len(P_)*.018; at(stm,strip(P_,.034,.016)); s_=np.arange(.05,L_-.02,.078)
        for i_,t in enumerate(s_):
            k=min(int(t/.018),len(P_)-2); x,y=P_[k]; d=math.atan2(P_[k+1][1]-y,P_[k+1][0]-x); sg=1 if i_%2 else -1; e=1-.35*t/L_; lf(x,y,(.115+.045*R.random())*e+.02,.030*e+.006,d+sg*(.72+.25*R.random()),-sg*.45)
        x,y=P_[-1]; d=math.atan2(y-P_[-3][1],x-P_[-3][0]); [lf(x,y,.12,.030,d+b,.2*b) for b in(-.5,0,.5)]
    mark_=cov.copy()
    for _ in range(2600):   # dark foliage in the hollows
        x,y=R.random()*CW,R.random()*CH/2
        if val(lo_,x,y)>-.35 or val(cov,x,y): continue
        d=val(th,x,y)+(pi if R.random()<.5 else 0); mark(x,y,.105); [lf(x-.05*math.cos(d),y-.05*math.sin(d),l,.032,d+b,.25*b,False) for b,l in((-.85,.12),(-.42,.15),(0,.175),(.42,.15),(.85,.12))]
    for x,y,r in ros:   # blooms
        n=8 if r>.1 else 6; [lf(x+.25*r*math.cos(t),y+.25*r*math.sin(t),r*.92,r*.30,t,0) for t in np.arange(n)*2*pi/n+.2]; at(dk,[(x+r*.30*math.cos(t),y+r*.30*math.sin(t)) for t in np.linspace(0,2*pi,20)]); at(lt,[(x+r*.17*math.cos(t),y+r*.17*math.sin(t)) for t in np.linspace(0,2*pi,16)])
        if r>.1: [lf(x+1.0*r*math.cos(t),y+1.0*r*math.sin(t),.10,.030,t,0,False) for t in np.arange(8)*pi/4+.59]
    f=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; stm,pl,lt,dk,dl=map(f,(stm,pl,lt,dk,dl)); print('carpet: stems',len(stems)); wide=blur(o,14)
    g=one(H,W,'#84957A')*(1+.05*fbm(H,W,6,4,3,51)+.055*np.clip(wide,-1.5,1.5))[...,None]; tone=np.clip(.5+.5*fbm(H,W,9,6,3,52),0,1); sh=blur(np.clip(pl+stm,0,1),7.); g*=(1-.13*sh)[...,None]
    c=mixc(g,one(H,W,'#6F8064'),dk*.80); c=mixc(c,one(H,W,'#7A8C70'),dl*.65); c=mixc(c,one(H,W,'#9AA788'),blur(np.clip(stm+pl*.7,0,1),13.)*.70); c=mixc(c,one(H,W,'#9DAA8A'),pl*(.50+.20*tone)); c=mixc(c,one(H,W,'#AFB393'),lt*pl*(.42+.22*tone)); c=mixc(c,one(H,W,'#B4B796'),stm*.58); ry,rx=ros[0][1],ros[0][0]
    c,ht=tufts(c,210,31,.13); Y=(np.arange(H)+.5)/H*CH; y_=(-Y)%CH; sm=np.zeros(H)
    for k in(.90,3.1225): sm=np.maximum(sm,np.exp(-((y_-k)/.010)**2))
    c*=(1-.24*sm)[:,None,None]; ht=ht-(sm*.55)[:,None].astype('f4'); save('tf_locarp.jpg',c); nrm('tf_locarp_n.png',ht*2.5,1.)
# ---------------- silk of the loose cushions: ogee cells .48 ft wide and .56 ft high, a twisted ribbon, a sprig in each
if do('cush'):
    W,H=1024,1196; K=2; q=W*K/.96; rb=np.zeros((H*K,W*K),'u1'); rs_=rb.copy(); fl=rb.copy(); lf=rb.copy()
    edge=lambda y:.12*(1+math.cos(pi*y/.28))
    for ox in range(-1,4):
        for oy in range(-1,4):
            cx,cy=.24+ox*.48+(.24 if oy%2 else 0),.28*oy+.0
            for s in(1,-1):
                Y=np.linspace(-.28,.28,120); P=np.array([(cx+s*edge(y),cy+y) for y in Y]); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=round(l[-1]/.075)
                for g in(0,pi): line(rb,(P+N*(.0135*np.sin(l/l[-1]*n*pi*2*.5+g))[:,None])*q,.0088*q)
                [disc(rs_,*(p*q),.0050*q) for p in P[::int(120/(n*2))]]
            x,y=cx,cy; tw=lambda P,w:line(lf,np.array(P)*q,w*q); tw(crom2([(x-.012,y+.115),(x+.004,y+.060),(x-.004,y+.010)],6),.006); [fill(lf,np.array(leaf(x+a,y+b,l,.013,t,k))*q) for a,b,l,t,k in((.0,.085,.075,-.35,-.4),(-.004,.095,.075,-2.75,.4),(.002,.045,.055,-.55,-.4),(-.002,.050,.055,-2.55,.4))]
            for t in np.arange(5)*2*pi/5-pi/2: fill(fl,np.array(leaf(x-.004+.006*math.cos(t),y-.022+.006*math.sin(t),.048,.019,t))*q)
            [disc(fl,(x+a)*q,(y+b)*q,.011*q) for a,b in((.055,.018),(-.060,.022))]; disc(fl,(x-.004)*q,(y-.022)*q,.009*q,0)
    f=lambda m:cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; rb,rs_,fl,lf=map(f,(rb,rs_,fl,lf)); fg=np.clip(rb+rs_+fl+lf*.8,0,1); th,ov=threads(W,256,300,6,H,.45,'satin'); th2,_=threads(W,256,300,7,H,.45,'plain'); hh=cv2.GaussianBlur(np.where(fg>.5,th2*1.1+.2,th).astype('f4'),(0,0),.7)
    c=one(H,W,'#849079')*(1+.05*fbm(H,W,30,24,3,61))[...,None]; c=mixc(c,one(H,W,'#AFB498'),lf*.85); c=mixc(c,one(H,W,'#D6D5B2'),np.clip(rb+fl,0,1)*.93); c=mixc(c,one(H,W,'#A9A77A'),rs_*.9); c*=(.80+.32*hh)[...,None]; e=np.clip(cv2.GaussianBlur(fg,(0,0),3)-fg,0,1); c*=(1-.30*e)[...,None]; save('tf_locush.jpg',c); nrm('tf_locush_n.png',hh*1.5+cv2.GaussianBlur(fg,(0,0),1.5)*2.4,1.)
    W=128; X,Y=np.meshgrid((np.arange(W)+.5)/W,(np.arange(W)+.5)/W); p=(X*2+Y*2); s=.52+.50*np.sqrt(np.clip(1-(2*(p%1)-1)**2,0,1)); k=(np.floor(p)%2)[...,None]; save('tf_cord_l.jpg',(hx('#74826A')*k+hx('#D0CFA8')*(1-k))*s[...,None]); save('tf_cord_v.jpg',np.ones((W,W,3))*hx('#5E6B53')*s[...,None])
# ---------------- pale figured silk of the curtains: a small damask, one repeat 9 by 13.5 inches
if do('curt'):
    W,H=1024,1536; K=2; w,h=W*K,H*K; m=np.zeros((h,w),'u1')
    def fig(ox,oy):
        g=lambda x,y:(ox+(x+.5)*w/2,oy+(y+.5)*h/2); U=w/2
        for s in(1,-1):
            taper(m,[g(s*x,y) for x,y in crom2([(.03,.34),(.20,.27),(.30,.10),(.24,-.08),(.10,-.12),(.06,-.02),(.13,.03)],8)],.030*U,.052*U); taper(m,[g(s*x,y) for x,y in crom2([(.03,-.18),(.16,-.24),(.24,-.36),(.17,-.44),(.08,-.40)],8)],.020*U,.040*U)
            for x,y,l,a,b in((.27,.17,.20,-.5,.4),(.30,.05,.18,-1.0,.5),(.22,-.10,.18,-1.6,.5),(.16,.29,.18,.1,-.4),(.22,-.28,.16,-.3,.4),(.10,.42,.16,.5,.3)): fill(m,[(g(0,0)[0]+s*(p[0]*U),g(0,y)[1]+p[1]*U) for p in leaf(x,0,l,.040,a,b)])
        for a in np.linspace(-1.35,1.35,7): fill(m,[(g(0,0)[0]+p[0]*U,g(0,.02)[1]+p[1]*U) for p in leaf(0,0,.30-.05*abs(a),.042,-pi/2+a)])
        fill(m,[(g(0,0)[0]+p[0]*U,g(0,.30)[1]+p[1]*U) for p in leaf(0,0,.36,.055,-pi/2)])
    [fig(ox*w/2+(w/4 if oy%2 else 0),oy*h/2) for ox in range(-1,3) for oy in range(-1,3)]
    f=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; th,_=threads(W,200,300,8,H,.6,'satin'); t2,_=threads(W,200,300,9,H,.6,'weft'); hh=cv2.GaussianBlur((th*(1-f)+t2*f).astype('f4'),(0,0),.8); c=mixc(one(H,W,'#CFC79C'),one(H,W,'#DBD5B2'),f*.80)*(.84+.24*hh+.03*fbm(H,W,50,40,3,71))[...,None]; e=np.clip(cv2.GaussianBlur(f,(0,0),2.5)-f,0,1); c*=(1-.16*e)[...,None]; save('tf_locurt.jpg',c); nrm('tf_locurt_n.png',hh*1.3+cv2.GaussianBlur(f,(0,0),1.6)*.9,1.)
# ---------------- grey veined marble, 3 ft to the tile
if do('marb'):
    W=1024; n1=lambda q:(q-q.mean())/q.std(); fb=lambda *k:n1(fbm(*k)); a,b=fb(W,W,3,3,5,81),fb(W,W,3,3,5,82); X,Y=np.meshgrid(np.arange(W),np.arange(W)); warp=lambda im,k:cv2.remap(np.tile(im,(3,3)).astype('f4'),(X+W+a*k).astype('f4'),(Y+W+b*k).astype('f4'),cv2.INTER_LINEAR); v1=1-np.clip(np.abs(warp(fb(W,W,3,4,4,83),70))*5.5,0,1); v2=1-np.clip(np.abs(warp(fb(W,W,7,6,4,84),55))*4.5,0,1); cl=fb(W,W,4,4,5,85)
    c=one(W,W,'#A5A6A1')*(1+.055*cl+.04*fbm(W,W,40,40,3,86))[...,None]; c=mixc(c,one(W,W,'#6F706C'),np.clip(v1**2*.75,0,1)); c=mixc(c,one(W,W,'#85867F'),np.clip(v2**2*.45,0,1)); c=mixc(c,one(W,W,'#C9C9C3'),np.clip(1-np.abs(warp(fb(W,W,3,3,4,87),80))*8,0,1)**2*.6); save('tf_lomarb.jpg',c)
# ---------------- iron fireback with fleurs-de-lis, 2.7 by 2.6 ft
if do('iron'):
    W,H=1024,1024; m=np.zeros((H,W),'u1')
    def lis(x,y,k):
        fill(m,[(x+a*k,y+b*k) for a,b in crom2([(0,-1.),(.20,-.62),(.24,-.30),(.10,.10),(0,.16),(-.10,.10),(-.24,-.30),(-.20,-.62),(0,-1.)],6)]); fill(m,[(x+a*k,y+b*k) for a,b in((-.42,.10),(.42,.10),(.42,.24),(-.42,.24))])
        for s in(1,-1): taper(m,[(x+s*a*k,y+b*k) for a,b in crom2([(.10,.12),(.20,-.22),(.42,-.48),(.66,-.44),(.70,-.20),(.54,-.10)],8)],.10*k,.20*k); taper(m,[(x+s*a*k,y+b*k) for a,b in crom2([(.08,.24),(.18,.46),(.34,.60)],6)],.12*k,.05*k)
        fill(m,[(x+p[0],y+.24*k+p[1]) for p in leaf(0,0,.60*k,.13*k,pi/2)])
    [lis(W*(i+.5+(.5 if j%2 else 0))/5 if not(j%2 and i==4) else -999,H*(j+.62)/5.15,62) for j in range(5) for i in range(5)]; h=cv2.GaussianBlur(m.astype('f4')/255,(0,0),3.5)*20; b=np.minimum.reduce(np.meshgrid(np.minimum(np.arange(W),W-1-np.arange(W)),np.minimum(np.arange(H),H-1-np.arange(H)))); h=h+20*np.clip((44-b)/10,0,1)-8*np.clip((18-b)/8,0,1); g=fbm(H,W,60,60,3,91); nrm('tf_loiron_n.png',(h+g*1.1).astype('f4'),1.); h=h.astype('f4'); s=cv2.GaussianBlur(h,(0,0),7)-h; dy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8; save('tf_loiron.jpg',one(H,W,'#4B4B4C')*np.clip(1+.10*g-.030*s+.42*dy,.25,2.2)[...,None])
# ---------------- leaded glass of the lower lights: tall panes 3.5 inches wide (Welch photograph), 1.75 by 3.5 ft to the tile
def leads(D_,w0,W,H): return np.clip((w0-D_)/1.6,0,1)
if do('glass'):
    W,H=512,1024; nx,ny=6,3; X,Y=np.meshgrid((np.arange(W)+.5)/W*nx,(np.arange(H)+.5)/H*ny); R=np.random.default_rng(6); t=np.array([hx(c) for c in('#F6F5EA','#F1F3E8','#F6F1E2','#EDF2E8')])[R.integers(0,4,(ny,nx))]; c=t[Y.astype(int),X.astype(int)]*(1+.035*fbm(H,W,34,14,4,95)+.03*R.normal(0,1,(ny,nx))[Y.astype(int),X.astype(int)])[...,None]
    e=np.minimum(np.minimum(X%1,1-X%1)*W/nx,np.minimum(Y%1,1-Y%1)*H/ny); c*=(1-.16*np.clip((13-e)/9,0,1))[...,None]; c=mixc(c,one(H,W,'#55534C'),leads(e,5.,W,H)); c=mixc(c,one(H,W,'#8B897F'),leads(e,2.,W,H)*.8); save('tf_lolead.jpg',c)
# two painted ovals for the top lights, 2.7 by 1.5 ft each, one above the other: a half figure of a woman with a lute, one with a harp. our own drawing
if do('muse'):
    K=3; W,H=1024,576; out=[]
    for kind in(0,1):
        im=np.zeros((H*K,W*K,3),'u1'); U=H*K/2*.90; O=(W*K/2,H*K/2); c8=lambda h:tuple(int(h[i:i+2],16) for i in(1,3,5)); T=lambda P:[(O[0]+x*U,O[1]+y*U) for x,y in P]; F=lambda P,h:cv2.fillPoly(im,P8(T(P)),c8(h),AA,4); LN=lambda P,w,h='#5A4A38',cl=False:cv2.polylines(im,P8(T(P)),cl,c8(h),max(1,int(w*U)),AA,4); el=lambda x,y,a,b,t0=0,t1=2*pi,n=60,r=0.:[(x+a*math.cos(t)*math.cos(r)-b*math.sin(t)*math.sin(r),y+a*math.cos(t)*math.sin(r)+b*math.sin(t)*math.cos(r)) for t in np.linspace(t0,t1,n)]; cr=lambda P:crom2(P,8)
        F([(-3,-2),(3,-2),(3,2),(-3,2)],'#F4F1E2'); F(el(0,0,1.86,1.08),'#E7D3A0'); F(el(0,0,1.68,.93),'#EFF2EA')
        for s in(1,-1):   # leaf scrolls in pale green and gold on both sides
            q=lambda P:[(s*x,y) for x,y in P]; A=cr([(.72,.80),(1.05,.58),(1.36,.20),(1.30,-.20),(1.02,-.30),(.90,-.08),(1.05,.05)]); LN(q(A),.075,'#C9B06A'); LN(q(A),.020,'#8C7440')
            for x,y,l,a,b in((1.02,.60,.34,-.9,.4),(1.28,.34,.34,-.2,-.5),(1.34,0,.30,-1.2,.4),(1.22,-.26,.30,-2.2,.4),(1.18,.46,.30,.9,-.4),(.98,-.30,.26,-2.9,-.3)): P=leaf(x,y,l,.075,a,b); F(q(P),'#B4C49A'); LN(q(P),.012,'#6C7B56',True)
        dress,mant=('#C9A0A0','#D9C28C') if kind==0 else ('#9FB2C4','#D8BFA0'); skin='#F0DCC2'; hair='#8A5F3C'
        body=cr([(-.17,.03),(-.40,.12),(-.50,.36),(-.44,.70),(-.62,1.02),(.62,1.02),(.46,.70),(.50,.36),(.40,.12),(.17,.03),(0,.16),(-.17,.03)]); F(body,dress); LN(body,.022,'#4A4438',True); [LN(cr(P),.013,'#7A5F5C' if kind==0 else '#62717F') for P in([(-.30,.30),(-.26,.60),(-.36,.95)],[(.28,.32),(.24,.62),(.34,.95)],[(-.05,.45),(-.02,.70),(-.10,.98)],[(.10,.45),(.10,.72),(.16,.98)])]
        F([(-.075,-.24),(.085,-.24),(.13,.08),(0,.15),(-.13,.08)],skin); F(cr(el(.0,-.44,.225,.235,n=16)),hair); F(cr([(.14,-.60),(.27,-.55),(.31,-.42),(.24,-.32),(.14,-.33),(.14,-.60)]),hair); F(el(-.025,-.385,.142,.190),skin); F(cr([(-.19,-.42),(-.15,-.56),(0,-.62),(.13,-.54),(.15,-.38),(.09,-.48),(-.03,-.54),(-.13,-.49),(-.19,-.42)]),hair); LN(el(-.025,-.385,.142,.190,-.2,pi+.2),.012); LN(cr(el(.0,-.44,.225,.235,2.7,6.9,20)),.012)
        LN([(-.105,-.405),(-.070,-.392),(-.040,-.400)],.011); LN([(.022,-.400),(.055,-.392),(.090,-.405)],.011); LN([(-.112,-.440),(-.072,-.455),(-.036,-.444)],.009); LN([(.020,-.444),(.055,-.455),(.094,-.440)],.009); LN([(-.012,-.395),(-.026,-.325),(-.004,-.318)],.008); LN([(-.050,-.268),(-.012,-.262),(.026,-.268)],.013,'#A8584C'); LN(cr([(-.22,-.50),(-.02,-.655),(.20,-.52)]),.030,'#B9C98F')
        if kind==0:   # lute
            a=-.42; R=lambda P:[(-.10+x*math.cos(a)-y*math.sin(a),.50+x*math.sin(a)+y*math.cos(a)) for x,y in P]; F(R([(.28,-.040),(.92,-.026),(.92,.026),(.28,.040)]),'#7A5232'); LN(R([(.92,-.026),(1.02,.13)]),.05,'#7A5232'); B=cr([(.32,0),(.18,-.15),(-.08,-.22),(-.30,-.13),(-.37,0),(-.30,.13),(-.08,.22),(.18,.15),(.32,0)]); F(R(B),'#C08A4C'); LN(R(B),.020,'#5A3E26',True); F(R(el(.02,0,.065,.065)),'#5A3E26'); [LN(R([(-.24,y*1.2),(.92,y)]),.005,'#4A3A2A') for y in(-.018,-.006,.006,.018)]
            arms=([(-.42,.20),(-.60,.42),(-.52,.62),(-.24,.56)],[(.42,.20),(.62,.44),(.58,.40),(.42,.27)]); hands=((-.20,.55),(.42,.26))
        else:   # small harp
            H_=cr([(.30,.86),(.52,.40),(.56,-.10),(.44,-.42),(.30,-.36),(.14,-.18),(-.02,-.10)]); LN(H_,.070,'#C39A4A'); LN(H_,.018,'#7E5E28'); LN([(.30,.86),(-.02,-.08)],.075,'#B78A44'); LN([(.30,.86),(-.02,-.08)],.016,'#7E5E28'); [LN([(.30-.32*t,.86-.94*t),(np.interp(t,[0,.5,1],[.44,.56,.20]),np.interp(t,[0,.5,1],[.56,.02,-.26]))],.005,'#6A5A44') for t in np.linspace(.12,.90,11)]
            arms=([(-.42,.20),(-.60,.46),(-.36,.52),(.02,.36)],[(.42,.20),(.72,.42),(.66,.36),(.50,.28)]); hands=((.05,.34),(.48,.27))
        for P,hnd in zip(arms,hands): A=cr(P); LN(A,.150,'#4A4438'); LN(A,.120,dress); LN(A[len(A)//2:],.080,'#4A4438'); LN(A[len(A)//2:],.062,skin); F(el(*hnd,.060,.045),skin); LN(el(*hnd,.060,.045),.010,cl=True); [LN([(hnd[0]+.02*i,hnd[1]+.01),(hnd[0]+.05+.02*i,hnd[1]+.05)],.006) for i in(-1,0,1)]
        LD='#57544C'; LN(el(0,0,1.68,.93),.030,LD,True); LN(el(0,0,1.86,1.08),.040,LD,True); [LN([(x0,y0),(x1,y1)],.022,LD) for x0,y0,x1,y1 in((-.62,.92,-.62,1.2),(.62,.92,.62,1.2))]
        for t in np.linspace(0,2*pi,17)[:-1]: LN([(1.68*math.cos(t),.93*math.sin(t)),(1.86*math.cos(t),1.08*math.sin(t))],.020,LD)
        for P in(cr([(-.23,-.50),(-.60,-.62),(-1.02,-.72)]),cr([(.31,-.45),(.62,-.60),(1.02,-.72)]),cr([(-.52,.40),(-.80,.42),(-1.05,.05)]) ,cr([(.62,.44),(.82,.42),(1.05,.05)]),cr([(0,-.68),(0,-.93)])): LN(P,.020,LD)
        o=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; o=(o**2.2*.62+hx('#F6F2E4')*.38)*(1+.05*fbm(H,W,18,30,4,97+kind))[...,None]; out.append(o)
    save('tf_lomuse.jpg',np.vstack(out))
# ---------------- figured mahogany for the bookcase and the table tops: 1.5 ft across the grain, 3 ft along it
if do('mahog'):
    W=1024; n1=lambda q:(q-q.mean())/q.std(); a=n1(fbm(W,W,2,9,5,101)); b=n1(fbm(W,W,3,40,4,102)); cu=n1(fbm(W,W,26,3,4,103)); X=np.arange(W)/W*2*pi; g=np.sin(a*2.1+np.sin(X*3)[None]*1.2+b*.5); po=np.random.default_rng(3).random((W,W)).astype('f4'); po=cv2.GaussianBlur((po>.985).astype('f4'),(0,0),sigmaX=.6,sigmaY=7)*7
    c=one(W,W,'#64301D')*(1+.16*g+.10*b+.07*cu)[...,None]; c=mixc(c,one(W,W,'#35150C'),np.clip(po,0,1)*.55); c=mixc(c,one(W,W,'#8A4A2A'),np.clip(g*.5-.1,0,1)*.45); save('tf_lomahog.jpg',c)
# ---------------- frosted and cut glass of the main lamp: one panel from rib to rib, u across and v from the foot of the panel to its rim
if do('lamp'):
    W=512; X,Y=np.meshgrid((np.arange(W)+.5)/W*2-1,(np.arange(W)+.5)/W); c=np.ones((W,W,3))*np.array((1.,.80,.56)); r=np.hypot(X*1.0,(Y-1.25)*1.5); fan=np.abs(((np.arctan2(X,(1.25-Y)*1.5)/.16)%1)-.5)*2; cut=np.clip((fan-.80)/.15,0,1)*np.clip((Y-.18)/.1,0,1); sc=np.abs(((r*7.5)%1)-.5)*2; ring_=np.clip((sc-.86)/.12,0,1)*np.clip((.62-Y)/.1,0,1); c*=(.86+.20*np.exp(-(X/.6)**2-((Y-.55)/.45)**2))[...,None]; c*=(1-.26*cut-.20*ring_)[...,None]; c*=(1-.30*np.clip((np.abs(X)-.80)/.2,0,1))[...,None]; save('tf_loglass.jpg',c)
if do('mahog'): a=cv2.imread('tex/tf_lomahog.jpg').astype('f4')/255; cv2.imwrite('tex/tf_loband.jpg',(np.clip(a**2.2*np.array((1.9,2.0,1.9)),0,1)**(1/2.2)*255).astype('u1'),[1,93])   # lighter wood of the crossbanding
