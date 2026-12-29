"""tex_fix_stair.py : the flight of the forward Grand Staircase between D Deck and C Deck, for rooms/recep.py and for whoever draws the lift lobby beside it.
Load with exec(open('tex_fix_stair.py').read()) after the kit. Everything here is in the staircase's own frame: the wall with the clock is y 0, z 0 is D Deck. SY moves it to ship feet.
Numbers: research/rooms/dlobby.md, "recep staircase, final". Sweep of the strings, rails and posts: fitted to William Rau's photograph of Olympic's reception room, 1911 (posts of the well 9.9 ft apart), and it agrees with White Star's plan of Titanic, December 1911, within about .3 ft.
The helpers for balustrade, posts and columns are copied from rooms/stairs2.py (24 December), so the two halves of the staircase match."""
SY=3.4
BN={}; src=open('build.py').read()
for a,b in(("n=28 if lod>=1 else 16","n=28 if lod>=1 else 20 if lod>.6 else 16"),("(14,20) if lod>=1 else (8,10)","(14,20) if lod>=1 else (10,14) if lod>.6 else (8,10)"),("21 if lod>=1 else 9","21 if lod>=1 else 13 if lod>.6 else 9"),("range(4 if lod>=1 else 1)","range(4 if lod>=1 else 3 if lod>.6 else 1)"),("[4*sc,7.5*sc*th,6*sc*th,1.2*sc],5)","[4*sc,7.5*sc*th,6*sc*th,1.2*sc],4,cap=False)")): assert a in src,a; src=src.replace(a,b)
exec(src[:src.index("exec(open('room.py')")].replace('os.path.abspath(__file__)',"os.path.abspath('build.py')"),BN); rm=open('room.py').read(); cut_=lambda a,b:rm[rm.index(a):rm.index(b)]
exec(cut_('def wall2','AC=8.95'),BN); exec(cut_('PF=[(','painting(-DB'),BN); exec(cut_('def run(','lowerwell(0,8.38)'),BN); CORN,BASE,DADO,r=BN['CORN'],BN['BASE'],BN['DADO'],BN['r']
NM=dict(oakw='oakw',oak='soak',oak_d='soak_d',brass='sbrass',gilt='gilt',giltmed='giltmed',carve='carve',iron='iron',tread='tread',paint='paint1',white='wmould',clock='clock',dial='dial',dome='dome')
def rename(g,to=None,shift=0.,**over):
    for k in[k for k in ACC if k[0]==g]:
        a=ACC.pop(k); a['v']=[np.asarray(v,float)+(0,shift,0) for v in a['v']]; m=over.get(k[1]) or NM.get(k[1],k[1]); t=ACC[(to or g,m)]
        if t['n']: a['f']=[tuple(i+t['n'] for i in f) for f in a['f']]
        t['v']+=a['v']; t['f']+=a['f']; t['uv']+=a['uv']; t['c']+=a['c']; t['n']+=a['n']
# every length of balustrade, newel, finial and column is a piece of its own, with a plain version for the distance. Straight lengths are laid along x from their lower end, so one drawing serves both sides
_PC={}
def repeat(key,name,draw,plain,at):
    if key not in _PC:
        n=f'{name}{len(_PC)}'; _PC[key]=n; INST[n]=[]; g=GRP[0]
        for q,fn in(('i_'+n,draw),(f'i_{n}~',plain)): GRP[0]=q; fn(); GRP[0]=g; rename(q)
    INST[_PC[key]].append(at); return _PC[key]
def ironfar(F,L,H,wide=True):   # the scrollwork seen from across the hall
    W=1212.; k=L/(W if wide else 230.); S=lambda x,y:(L/2+(x-(632 if wide else 147))*k,(455-y)/305*H); sc=H/305; SP=BN['SP']; mm=(0,1) if wide else (0,)
    def T(P,w=5.2,m='iron',seg=3): [tube(m,[F(*S(1264-x if q else x,y),0) for x,y in P],w*sc,seg,cap=False) for q in mm]
    ov=lambda cx,cy,rx,ry,n=10:tube('iron',[F(*S(cx+rx*math.cos(a),cy+ry*math.sin(a)),0) for a in np.linspace(0,2*pi,n+1)],5*sc,3,cap=False); kx=k/sc if wide else 1.
    def med(cx,cy,rx,ry): [add('giltmed',[F(*S(cx+q*rx/kx*math.cos(a),cy+q*ry*math.sin(a)),sd*sc*h) for q,h in((1,1.),(.6,13.)) for a in np.linspace(0,2*pi,9)[:-1]]+[F(*S(cx,cy),sd*sc*17)],[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[(8+i,8+(i+1)%8,16) for i in range(8)],[[(.3,.75)]*4]*8+[[(.3,.75)]*3]*8) for sd in(1,-1)]
    def bud(x,y,q): [ball('gilt',F(*S(1264-x if m else x,y),0),q*sc,n=2,m=4) for m in mm]
    if wide:
        for y in(190,424): tube('iron',[F(*S(x,y),0) for x in(38,1226)],4*sc,3,cap=False)
        [T([(x,150),(x,455)],4) for x in(57,225,295)]
        T(SP(345,252,5,38,-262,112,7)+[(357,197),(405,213),(437,262),(436,322),(405,368),(362,384),(330,366),(312,330)]); T(SP(364,332,6,35,630,254,7)+[(316,322),(309,358),(330,396),(376,412),(434,402),(484,355),(516,285),(546,220),(582,190)]); T(SP(494,233,4,28,560,256,6)+[(455,216),(441,245),(440,275)],4); T([(512,440),(512,398),(577,398),(577,428)],4)
        ov(632,303,75/kx,103); ov(147,305,70/kx,97); ov(1117,305,70/kx,97); [med(x,302,44,68) for x in(632,147,1117)]; [bud(x,y,17) for x in(57,220,287) for y in(195,421)]
        T([(596,190),(566,208),(541,252),(524,300),(503,352),(480,392),(444,418)],13,'gilt',4); T([(632,196),(600,177),(552,186)],12,'gilt',4); bud(612,432,17)
    else: [tube('iron',[F(*S(x,y),0) for x in(35,259)],4*sc,3,cap=False) for y in(190,424)]; ov(147,305,70,97); med(147,305,42,66); [bud(x,y,17) for x in(57,237) for y in(195,421)]
_iron=BN['iron']; BN['iron']=lambda F,L,H,wide=True,lod=1.:_iron(F,L,H,wide,lod) if lod>=.3 else ironfar(F,L,H,wide)
_bal,_ped,_fin,_col=(BN[n] for n in('balus','pedestal','finial','column')); LOD=[None]
def balus(P,rail,iz0,iz1,bot,strips=(),ends=(0,0),lod=1.,panels=None):
    P=np.asarray(P,float); lod=LOD[0] or lod; d=np.diff(P[:,:2],axis=0); a=np.unwrap(np.arctan2(d[:,1],d[:,0])); line=np.ptp(a)<1e-3; L=float(np.hypot(*d.T).sum())
    if line and P[-1][2]<P[0][2]-1e-6: P=P[::-1]; ends=ends[::-1]; strips=[L-s for s in strips][::-1]; d=np.diff(P[:,:2],axis=0)
    if line and abs(P[-1][2]-P[0][2])<1e-6 and abs(ends[0]-ends[1])<1e-6 and np.allclose(sorted(strips),sorted(L-np.array(strips,float))):
        m_=(P[0]+P[-1])/2
        if -d[0][1]*(0-m_[0])+d[0][0]*(-9.5-m_[1])<0: P=P[::-1]; d=np.diff(P[:,:2],axis=0)
    t=math.atan2(d[0][1],d[0][0]) if line else 0.; o=P[0].copy(); c,s=math.cos(-t),math.sin(-t); Q=P-o; Q=np.c_[Q[:,0]*c-Q[:,1]*s,Q[:,0]*s+Q[:,1]*c,Q[:,2]]; k=max(1,round((len(Q)-1)/10)); I=sorted({*range(0,len(Q),k),len(Q)-1}) if not line else [0,len(Q)-1]
    key=('b',tuple(np.round(Q[I],2).ravel()),rail,iz0,iz1,bot,tuple(np.round(strips,2)),ends,lod); at=(o[0],o[1]+SY,o[2],math.degrees(t))
    repeat(key,'balrow',lambda:_bal(Q,rail,iz0,iz1,bot,strips,ends,lod),lambda:_bal(Q[I],rail,iz0,iz1,bot,strips,ends,.1),at)
    J=np.linspace(0,len(P)-1,max(2,min(len(P),int(L/1.2)+1))).round().astype(int)   # what stops a visitor: short boxes that climb with the rail
    J=J if len(P)>3 else [0,len(P)-1]; R_=P if len(P)>3 else np.array([P[0],P[-1]])
    for i,j in zip(J,J[1:]): e=P[j]-P[i]; l=math.hypot(e[0],e[1]); z0=min(P[i][2],P[j][2]); SOLID.append((0,l,-.22,.22,-.4,rail+abs(e[2]),(P[i][0],P[i][1]+SY,z0,math.degrees(math.atan2(e[1],e[0])))))
def sqsweep(m,w,pr,sc=2.):   # a moulding taken round a square post: (outset, height) from below upwards; no face that something else would hide
    for i in range(4):
        F=[lambda u,o,v:(u,-w-o,v),lambda u,o,v:(w+o,u,v),lambda u,o,v:(-u,w+o,v),lambda u,o,v:(-w-o,-u,v)][i]
        for (a,za),(b,zb) in zip(pr,pr[1:]): quad(m,[F(-w-a,a,za),F(w+a,a,za),F(w+b,b,zb),F(-w-b,b,zb)],[((-w-a)/4,za/sc+a/sc),((w+a)/4,za/sc+a/sc),((w+b)/4,zb/sc+b/sc),((-w-b)/4,zb/sc+b/sc)])
def newel(h,w,carve,cap):   # the carved post of the old staircase, drawn anew from its visible faces only
    sqsweep('oak',w,[(.09,0),(.09,.42),(.05,.42),(.05,.50),(0,.50)]); t=h-.40 if cap else h
    if cap: sqsweep('oak',w,[(0,h-.40),(.03,h-.40),(.03,h-.34),(0,h-.34)]); sqsweep('oak',w,[(0,h-.16),(.06,h-.16),(.06,h-.08),(.11,h-.08),(.11,h)])
    e=-.11 if cap else 0.; quad('oak',[(-w+e,-w+e,h),(w-e,-w+e,h),(w-e,w-e,h),(-w+e,w-e,h)],[(0,0),(w/2,0),(w/2,w),(0,w)])
    b=w+.09; quad('oak',[(-b,-b,0),(-b,b,0),(b,b,0),(b,-b,0)],[(0,0),(0,b),(b/2,b),(b/2,0)])   # the posts of the landings hang free below
    for i in range(4):
        F=[lambda u,v,d:(u,-w-d,v),lambda u,v,d:(-u,w+d,v),lambda u,v,d:(w+d,u,v),lambda u,v,d:(-w-d,-u,v)][i]
        if cap: rect('oak',F,-w,w,h-.34,h-.16,turn=True)
        if not carve: rect('oak',F,-w,w,.50,t,turn=True); continue
        q=w-.09; a,b=.68,h-.55; wallr('oak',F,-w,w,.50,t,((-q,q,a-.08,b+.08),),turn=True); ring('oak',F,R(-q,q,a-.08,b+.08),[(0,0),(0,.03),(.04,.04),(.07,.0)]); wallr('oak',F,-q+.07,q-.07,a-.01,b+.01,((-q*.62,q*.62,a+.03,b-.03),),turn=True)
        H=BN['ornH'][0:1024,0:190] if i%2 else BN['ornH'][0:1024,200:440]; u=(0,190/2048,0,1) if i%2 else (200/2048,440/2048,0,1); relief('carve',F,(-q*.62,q*.62,a+.03,b-.03),H,.11,u,22)
def pedestal(x,y,z0,z1,w=.36,carve=True,cap=True,pl=.0):
    h=round(z1-z0,3)
    def plain():
        sqsweep('oak',w,[(.08,0),(.08,.46),(0,.46)]); sqsweep('oak',w,[(0,.46),(0,h-.16)] if not cap else [(0,.46),(0,h-.16),(.10,h-.16),(.10,h)]); e=.10 if cap else 0.; quad('oak',[(-w-e,-w-e,h),(w+e,-w-e,h),(w+e,w+e,h),(-w-e,w+e,h)],[(0,0),(w/2,0),(w/2,w),(0,w)])
        b=w+.08; quad('oak',[(-b,-b,0),(-b,b,0),(b,b,0),(b,-b,0)],[(0,0),(0,b),(b/2,b),(b/2,0)])
        if carve: q=(w-.09)*.62; [add('carve',[(a*(w+.03) if c else u*a,(u*a if c else -a*(w+.03)),v) for u,v in((-q,.71),(q,.71),(q,h-.58),(-q,h-.58))],[(0,1,2,3)],[[(0,0),(190/2048,0),(190/2048,1),(0,1)]]) for a in(1,-1) for c in(0,1)]
    repeat(('p',h,w,carve,cap),'pedstand',lambda:newel(h,w,carve,cap),plain,(x,y+SY,z0,0.)); SOLID.append((-w-.08,w+.08,-w-.08,w+.08,0,h,(x,y+SY,z0,0.)))
def urnfar(s):   # the urn across the hall: the same outline, handles and pineapple with fewer faces
    pr=[(.31,0),(.33,.05),(.29,.10),(.11,.21),(.12,.31),(.23,.43),(.255,.52),(.23,.68),(.31,.78),(.30,.81),(.18,.82)]; lathe('oak_d',[(a*s,b*s) for a,b in pr],(0,0,0),16,mod=lambda a,k:1+(.10*math.cos(8*a) if 4<=k<=7 else 0)); c=lambda a,q,h:(math.cos(a)*q*s,math.sin(a)*q*s,h*s)
    for i in range(4):
        a=i*pi/2+pi/4; tube('oak_d',[c(a,*q) for q in((.20,.40),(.40,.50),(.43,.62),(.36,.75),(.29,.68))],np.array([.04,.055,.055,.045,.025])*s,5); a+=pi/4; tube('oak_d',[c(a,*q) for q in((.10,.12),(.30,.14),(.40,.06))],np.array([.05,.055,.03])*s,4)
    P=[(.20,.80),(.265,.86),(.27,.93),(.25,1.0),(.21,1.07),(.15,1.14),(.07,1.20),(0,1.23)]; lathe('oak_d',[(a*s,b*s) for a,b in P],(0,0,0),18,mod=lambda a,k:1+.10*math.cos(9*a+pi*(k%2)))
def finial(x,y,z,s=1.12): repeat(('f',s),'finstand',lambda:_fin(0,0,0,s),lambda:urnfar(s),(x,y+SY,z,0.))
def column(x,y,z0,z1,rad=.27):
    h=round(z1-z0,3); repeat(('c',h,rad),'colround_stand',lambda:_col(0,0,0,h,rad),lambda:(lathe('oak',[(rad*1.5,0),(rad*1.5,.2),(rad*1.2,.3),(rad,.42),(rad*.84,h-.80),(rad*.9,h-.5),(rad*1.35,h-.22)],(0,0,0),10),box('oak',-rad*1.6,rad*1.6,-rad*1.6,rad*1.6,h-.14,h,grain='x')),(x,y+SY,z0,0.)); SOLID.append((-rad,rad,-rad,rad,0,h,(x,y+SY,z0,0.)))
BN.update(balus=balus,pedestal=pedestal,finial=finial,column=column)
# ---------------- the main flight: 14 risers of .5 ft to the half landing, 13 goings of 1 ft; then 7 risers of .5 ft on each side up to C Deck
ZL,RD=7.0,.5
CD=(lambda p,t:((1-t)**3)[:,None]*p[0]+(3*(1-t)**2*t)[:,None]*p[1]+(3*(1-t)*t*t)[:,None]*p[2]+(t**3)[:,None]*p[3])(np.array([[4.15,-6.],[4.18,-12.03],[4.34,-11.71],[9.68,-15.09]]),np.linspace(0,1,81))   # line of the side strings in plan
sagD=lambda t:1.87*(max(t,0)/13)**1.3; widD=lambda t:max(4.15,min(9.4,4.15+4.6*(max(t,0)/13)**2.2)); noseD=lambda t,x:-(6+t)+sagD(t)*(x/widD(t))**2   # y of nosing number t (0 at the landing, 13 at the foot) at x
def indexD(x,y):
    lo,hi=0.,13.6
    for _ in range(30):
        m=(lo+hi)/2
        if noseD(m,x)>y: lo=m
        else: hi=m
    return (lo+hi)/2
TD=np.array([indexD(x,y) for x,y in CD]); halfD=lambda t:float(np.interp(t,TD,CD[:,0])) if t<=11.4 else 9.44 if t<12.5 else 9.70
sideY=lambda x:float(np.interp(abs(x),CD[:,0],CD[:,1])) if abs(x)>4.151 else -6.
def frontD(t,n=29):
    w=halfD(t); xs=np.linspace(-w,w,n); return np.array([(x,noseD(t,x)) for x in xs])
def railD(m,P,prof,uv=.05):   # a moulding carried along a line in space and kept square to it
    P=np.asarray(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0],0*T[:,0]]; N/=np.maximum(np.linalg.norm(N,axis=1),1e-6)[:,None]; B=np.cross(T,N); B*=np.where(B[:,2]<0,-1,1)[:,None]
    pr=np.array(prof+[prof[0]],float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; grid(m,[[tuple(P[i]+N[i]*d+B[i]*v) for d,v in pr] for i in range(len(P))],[[(L[i]/4,s[j]/2) for j in range(len(pr))] for i in range(len(P))])
BANDD=[(.17,-.13),(.17,-.40),(.10,-.47),(-.10,-.47),(-.17,-.40),(-.17,-.13)]
def footD(sd,lo=False):   # where the outer handrail dips like a swan's neck, levels off and runs into the square column; the string, ironwork and moulded band below it
    I=[i for i in range(len(CD)) if CD[i,1]<=-13.55]; Q=[(sd*CD[i,0],CD[i,1],ZL-RD*TD[i]) for i in I]+[(sd*9.86,-15.36,ZL-RD*11.75)]; Q=Q[::3 if lo else 1]+([Q[-1]] if lo else [])
    K=crom([(7.36,-13.50,5.72),(7.72,-13.76,5.46),(8.10,-13.98,5.02),(8.42,-14.16,4.68),(8.80,-14.38,4.55),(9.30,-14.74,4.52),(9.74,-15.16,4.52)],1 if lo else 5); K=[(sd*a,b,c) for a,b,c in K]; r_=BN['RAIL']; railD('oak',K,[(d*1.0,v-.02) for d,v in r_]); railD('oak',K,BANDD)
    sw=BN['sweep'] if 'sweep' in BN else sweep; sw('oak',Q,[(.17,.32),(.17,-.62),(-.17,-.62),(-.17,.32),(-.10,.42),(.10,.42)]); L=np.r_[0,np.cumsum([math.dist(a[:2],b[:2]) for a,b in zip(Q,Q[1:])])]; KA=np.array(K); lk=np.r_[0,np.cumsum(np.hypot(*np.diff(KA[:,:2],axis=0).T))]
    F_=lambda u0,l,H:(lambda u,v,d:(lambda q,t:(q[0]+d*0,q[1],q[2]+.42+v/H*(max(.3,t-.40-q[2]-.42))))([float(np.interp(u0+u,L,[p[i] for p in Q])) for i in range(3)],float(np.interp((u0+u)/L[-1]*lk[-1],lk,KA[:,2]))))
    a=L[-1]*.46; BN['iron'](F_(.05,a,1.6),a,1.6,wide=False,lod=.1 if lo else .7); [box('oak',*sorted((sd*(q-.16),sd*(q+.16))),y-.16,y+.16,z,t,grain='z') for q,y,z,t in((8.93,-14.46,1.4,4.2),)]
    b=L[-1]-a-.40; BN['iron'](F_(a+.34,b,1.6),b,1.6,wide=False,lod=.1 if lo else .7)
def footC(lo=False):   # the middle handrail falls to the top of the post with the candelabrum
    K=crom([(0,-16.50,4.88),(0,-16.72,4.72),(0,-16.90,4.44),(0,-17.02,4.08),(0,-17.16,3.86),(0,-17.36,3.76),(0,-17.56,3.74)],1 if lo else 5); railD('oak',K,[(d,v-.23) for d,v in BN['RAIL']]); railD('oak',[(a,b,c-.21) for a,b,c in K],BANDD)
    Q=[(0,-16.45,ZL-RD*10.45),(0,-17.02,ZL-RD*11.02),(0,-17.60,ZL-RD*11.60)]; sweep('oak',Q,[(.17,.68),(.17,-.1),(-.17,-.1),(-.17,.68),(-.10,.78),(.10,.78)]); BN['iron'](lambda u,v,d:(d,-16.52-u,ZL-RD*(10.52+u)+.78+v),1.0,1.45,wide=False,lod=.1 if lo else .7)
def flightD(lod=.6):
    fr={t:frontD(t) for t in range(1,14)}; e=fr[13]; tip=[(9.70+.36*math.sin(q),e[-1][1]+.40*(1-math.cos(q))) for q in np.linspace(.3,2.5,7)]; fr[13]=np.array([(-x,y) for x,y in tip[::-1]]+e.tolist()+tip); fr[0]=np.array([(x,-6.) for x in np.linspace(-4.5,4.5,5)])
    for t in range(0,14):
        f=fr[t]; z=ZL-RD*t; k=13-t
        for q0,q1,d0,d1 in((-RD,-.09,.09,.09),(-.09,-.075,.09,.0)): grid('oak',[[(x,y+d0,z+q0),(x,y+d1,z+q1)] for x,y in f],[[(x/4+k*.21,(q0+k)/2),(x/4+k*.21,(q1+k)/2+.02)] for x,y in f])
        grid('nosing',[[(x,y,z-.075),(x,y,z),(x,y+.10,z+.004)] for x,y in f],[[(x,0),(x,.05),(x,.1)] for x,y in f])
        if t: w=halfD(t-1) if t>1 else 4.15; back=lambda x:(noseD(t-1,x)+.12 if t>1 else -5.88) if abs(x)<=w else max(sideY(x),-15.2) if t<13 else -16.2; grid('tread',[[(x,y+.10,z),(x,max(back(x),y+.10),z)] for x,y in f],[[(x/4,y/4),(x/4,back(x)/4)] for x,y in f])
    quad('tread',[(-4.5,-5.9,ZL),(4.5,-5.9,ZL),(4.5,0,ZL),(-4.5,0,ZL)],[(-1,-1.5),(1,-1.5),(1,0),(-1,0)]); [ring('white',lambda u,v,d:(u,v,ZL-.75-d),R(-4.1,4.1,-5.5,-.4),[(0,0),(0,.07),(.05,.10),(.13,.05),(.19,0)])]; quad('white',[(4.5,-5.9,ZL-.75),(-4.5,-5.9,ZL-.75),(-4.5,0,ZL-.75),(4.5,0,ZL-.75)],[(1,0),(-1,0),(-1,3),(1,3)])
    # the underside: one passes below it on the way down to E Deck. pale plaster in moulded frames, as Rau's photograph of A Deck shows it under the flights there; for this flight it is a guess
    under=lambda s,t,d=0.:(s*halfD(min(t,11.4)),noseD(t,0.)+sagD(t)*s*s,ZL-RD*(t+1)-.42-d); T_=np.linspace(0,9.8,17); grid('white',[[under(s,t) for s in np.linspace(1,-1,13)] for t in T_],[[(t/4,s/2) for s in np.linspace(-4,4,13)] for t in T_])
    e=[under(s,9.8) for s in np.linspace(-1,1,13)]; grid('oak',[[(x,y,-.02),(x,y,z)] for x,y,z in e],[[(x/4,0),(x/4,.4)] for x,y,z in e])
    for t0,t1 in((.4,3.1),(3.5,6.2),(6.6,9.3)):
        P=[(q,t0) for q in np.linspace(-.90,.90,11)]+[(.90,t) for t in np.linspace(t0,t1,7)[1:]]+[(q,t1) for q in np.linspace(.90,-.90,11)[1:]]+[(-.90,t) for t in np.linspace(t1,t0,7)[1:-1]]; tm=(t0+t1)/2; n=len(P); R_=lambda k,h:[under(q*(1-k/4.4),tm+(t-tm)*(1-k/1.45),h) for q,t in P]
        for (k0,h0),(k1,h1) in zip([(0,0),(0,.07),(.05,.10),(.13,.05)],[(0,.07),(.05,.10),(.13,.05),(.19,.0)]): A_,B_=R_(k0,h0),R_(k1,h1); [quad('white',[A_[i],A_[(i+1)%n],B_[(i+1)%n],B_[i]],[(0,0),(.2,0),(.2,.05),(0,.05)]) for i in range(n)]
    for sd in(-1,1):
        I=[i for i in range(len(CD)) if CD[i,1]>=-13.60][::2]; P=[(sd*CD[i,0],CD[i,1],ZL-RD*TD[i]) for i in I]; P=P if sd<0 else P[::-1]; L=BN['pathF'](P)[1]; balus(P,3.2,.42,2.44,-.62,strips=[L*.42] if sd<0 else [L*.58],ends=(.0,.0),lod=lod)
        repeat(('foot',sd),'balrow',lambda:footD(sd),lambda:footD(sd,True),(0,SY,0,0.))
        for i in range(7):   # up to C Deck
            x=4.5+5.5/6*i; z=ZL+(i+1)*RD; x1=x+1.03 if i<6 else 10.6; q=lambda X,Y,Z:(sd*X,Y,Z); fl=(lambda p:p if sd<0 else p[::-1])
            quad('oak',fl([q(x+.09,-5.85,z-RD),q(x+.09,-.0,z-RD),q(x+.09,-.0,z-.08),q(x+.09,-5.85,z-.08)][::-1]),[(0,0),(1.5,0),(1.5,.25),(0,.25)]); quad('nosing',fl([q(x,-5.85,z-.075),q(x,0,z-.075),q(x,0,z),q(x,-5.85,z)][::-1]),[(0,0),(1,0),(1,.1),(0,.1)]); quad('nosing',fl([q(x,-5.85,z+.003),q(x+.1,-5.85,z+.003),q(x+.1,0,z+.003),q(x,0,z+.003)][::-1]),[(0,0),(1,0),(1,.1),(0,.1)])
            quad('tread',fl([q(x+.1,-5.85,z),q(x1,-5.85,z),q(x1,0,z),q(x+.1,0,z)][::-1]),[(x/4,-1.5),(x1/4,-1.5),(x1/4,0),(x/4,0)])
        g=RD/(5.5/6); P=[(sd*x,-5.9,ZL+RD+(x-4.5)*g) for x in np.linspace(4.85,9.75,12)]; balus(P if sd>0 else P[::-1],3.0,.80,2.35,-.75,ends=(.05,.05),lod=lod*.8); pedestal(sd*4.5,-5.9,ZL-.75,ZL+3.83,.34); finial(sd*4.5,-5.9,ZL+3.83)
        U=lambda u,v,d:(sd*u,-5.85+v,ZL+RD+(u-4.5)*g-.75-d); rect('white',U,4.5,10.2,0,5.85,sc=(4.,2.)); [ring('white',U,R(a,b,.45,5.4),[(0,0),(0,.05),(.05,.08),(.13,.03),(.18,0)]) for a,b in((4.95,7.15),(7.55,9.75))]
    P=[(0,-(6+t),ZL-RD*t) for t in np.linspace(.15,10.5,12)]; L=BN['pathF'](P)[1]; balus(P,3.1,.78,2.32,-.1,strips=[L*.5],ends=(.05,.0),lod=lod); repeat(('footc',),'balrow',lambda:footC(),lambda:footC(True),(0,SY,0,0.))
    pedestal(0,-6.05,ZL,ZL+3.35,.24,carve=False); pedestal(0,-18.0,RD,RD+3.21,.50)
def sqcol(x,y,z0,z1,h=.37):   # square oak column on its post, five flutes hollowed into every side
    H=z1-z0; a,b=.50,H-1.1; p=2*(h-.05)/5; Q=[(.12,0),(.27,.026),(.5,.036),(.73,.026),(.88,0)]; U=[(-h,h),(-h+.05,h)]+[(-h+.05+(i+t)*p,h-d) for i in range(5) for t,d in Q+[(1.,0)]]+[(h,h)]
    def draw(lo=False):
        box('oak',-h-.16,h+.16,-h-.16,h+.16,0,.22,grain='z'); [box('oak',-h-q,h+q,-h-q,h+q,H-e,H-f,grain='x') for q,e,f in((.06,.86,.76),(.08,.52,.40),(.16,.40,.22),(.24,.22,0))]
        if lo: box('oak',-h,h,-h,h,.2,H-.5,grain='z'); return
        for k in range(4):
            F=lambda u,v,d,k=k:[(u,-d,v),(d,u,v),(-u,d,v),(-d,-u,v)][k]; Z=np.linspace(a,b,7); grid('sflute',[[F(u,v,d) for v in Z] for u,d in U],[[(v/4,u/2+k*.2) for v in Z] for u,d in U])
            for v0,v1 in((.2,a),(b,H-.5)): quad('oak',[F(-h,v0,h),F(h,v0,h),F(h,v1,h),F(-h,v1,h)],[(v0/4,0),(v0/4,h),(v1/4,h),(v1/4,0)])
            for i_ in range(5): e=[(-h+.05+(i_+t)*p,h-d) for t,d in Q]; [add('oak',[F(u,v,d) for u,d in e],[tuple(range(5))],[[(0,0)]*5]) for v in(a,b)]
    repeat(('sq',round(H,2),h),'colstand',draw,lambda:draw(True),(x,y+SY,z0,0.)); SOLID.append((-h,h,-h,h,0,H,(x,y+SY,z0,0.)))
def wellrail(lod=.6):   # the balustrades along the open wells on D Deck, their posts and columns
    for s in(-1,1):
        balus(BN['run']((s*10,-5.9,0),(s*10,-15.8,0)),3.2,.80,2.52,-.75,ends=(.36,.42),strips=[4.95],lod=lod); pedestal(s*10,-5.9,-.75,3.23,.36); pedestal(s*10,-15.8,0,3.23,.42); sqcol(s*10,-5.9,3.23,9.25); sqcol(s*10,-15.8,3.23,9.25)
# the edge of the well in the ceiling: from column to column it swells out over the foot of the flight, as in the photograph
edgeD=lambda x:-15.8-1.8*(1-(x/10)**2)
