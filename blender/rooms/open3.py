"""Third class open space, D Deck forward, under the forward well deck. Ship feet: x to starboard, y to the bow, z up from the deck.
Outline, hatches, ladderways, web plates and the two circles from the builders' plan of D Deck; benches after NMM G10785 (Olympic's third class promenade, 1911). Tables, pillars, sidelights, bar and floor are guesses or later reports: research/rooms/open3.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *; import stairs_lib as SL
KIND,SD='general',1; YA,YH,YF=-522.26,-494.31,-485.91; HC,BZ,GZ=8.50,7.72,7.40; TW=open('rooms/general3.py').read(); part=lambda a,b:TW[TW.index(a):TW.index(b)]
exec(part('# --- twin ---','HC,BZ,GZ='))
for q_ in(('def lampg(q):','[lampg(q) for q'),('SLT=[','TA=BP'),('def pic(','def clock('),('GP=[(HC+.01','for u,y1 in((U1,YF)'),('def pillar(q)','[pillar(q) for q')): exec(part(*q_))
mat('floor',tex='g3_comp.jpg',nrm='g3_comp_n.png',rough=.52,ns=.5,lm=True,bakecol=lin(AV['comp']),web=dict(k='paint')); mat('stl',tex='d3_steel.jpg',nrm='d3_steel_n.png',rough=.40,ns=.5,lm=True,bakecol=lin(D3['avg']['steel']),web=EN()); mat('hb',tex='o3_pine.jpg',rough=.66,bakecol=(.36,.27,.17),web=dict(k='wood',cut=3.)); mat('coam',(.090,.060,.045),.5,web=dict(k='paint',cut=3.))
s3=open('rooms/stair3.py').read(); exec(s3[s3.index('Z=dict(C='):s3.index('# ---------------- C Deck: the entrance hall')]); [ACC.pop(k) for k in list(ACC) if k[0].strip('~') in('i_dw','i_dv','i_pil')]; INST.pop('pil')
H,BD,LN=10.0,9.25,.06; W=lambda y:float(np.interp(y,[133.,148.,168.7,188.,200.,207.4],[40.6,40.5,38.3,35.8,33.6,32.35])); YA0,YF0=133.30,207.10
BOX=[(-22.92,-14.78,191.91,201.99),(16.81,24.04,190.46,202.40),(-23.50,-16.18,142.0,151.09),(17.03,25.87,140.76,150.24)]   # the four ladderways; their insides belong to the deck sections
HT=[(-10.2,10.1,148.2,159.9),(-10.0,10.6,168.6,185.8)]   # bunker hatch, No. 2 hatch
def rnd(x0,x1,y0,y1,r=1.5,n=6): return [(x+r*math.cos(t),y+r*math.sin(t)) for x,y,t0 in((x1-r,y0+r,-pi/2),(x1-r,y1-r,0),(x0+r,y1-r,pi/2),(x0+r,y0+r,pi)) for t in np.linspace(t0,t0+pi/2,n)]
yv=[YA0,140.,148.,158.,168.7,178.,188.,194.,200.,YF0]; top=lambda e:[(W(y)+e,y) for y in yv]; OUT=lambda e:[(-x,y) for x,y in top(e)][::-1]+[(-2.9,YA0),(-2.9,135.5),(2.8,135.5),(2.8,YA0)]+top(e)+[(9.75,YF0),(9.75,204.6),(-4.95,204.6),(-4.95,212.4),(-9.9,212.4),(-9.9,YF0)]
def sheet(m,P,holes,z,up):
    V=[q for p in [P]+holes for q in p]; Fc=[]; o=0
    for p in [P]+holes: Fc.append(list(range(o,o+len(p)))); o+=len(p)
    v,_,f,_,_,g=delaunay_2d_cdt([Vector(q) for q in V],[],Fc,1,1e-5); keep=[tuple(t) for t,s in zip(f,g) if s==[0]]; v=[(q.x,q.y,z) for q in v]; FR[0]=up_ if up else -up_; KNOWN.add(CID[0]); keep=[t if up else t[::-1] for t in keep]; GEO.add(m,v,keep,[[(v[i][0]/8,v[i][1]/8) for i in t] for t in keep]); FR[0]=None
from mathutils import Vector
sq=lambda b:[(b[0],b[2]),(b[1],b[2]),(b[1],b[3]),(b[0],b[3])]; sheet('floor',OUT(.05),[sq(b) for b in BOX]+[rnd(*h) for h in HT],0.,True); sheet('stl',OUT(LN*H+.02),[sq(b) for b in BOX]+[sq(h) for h in HT],H,False)
# ---------------- bulkheads: riveted plating with upright stiffeners
def stiff(F,ps,h=H): [bar('whit',F(p,.02,0),F(p,h-.01,0),hand(F)[3],[(0,-.025),(.42,-.025),(.42,.17),(.375,.17),(.375,.025),(0,.025)]) for p in ps]
A1=Fy(YA0,1,0.); [plate(A1,a,b,H,[],[a+(b-a)*.5]) for a,b in((-W(YA0),-2.9),(2.8,W(YA0)))]; stiff(A1,[v for v in np.arange(-38.9,39.5,3.05) if abs(v)>3.4]); [plate(F,a,b,H) for F,a,b in((Fx(-2.9,-1,0.),YA0,135.5),(Fx(2.8,1,0.),YA0,135.5),(Fy(135.5,1,0.),-2.9,2.8))]
B1=Fy(YF0,-1,0.); C1=Fy(204.6,-1,0.); DT=(5.3,7.5,6.62); plate(B1,-W(YF0),-9.9,H,[],[-24.,-17.]); plate(B1,9.75,W(YF0),H,[],[17.,24.]); stiff(B1,[-30.6,-27.4,-20.6,-13.4,13.4,20.6,27.4,30.6]); plate(C1,-4.95,9.75,H,[DT],[1.0]); [plate(F,a,b,H) for F,a,b in((Fx(-9.9,1,0.),YF0,212.4),(Fx(-4.95,-1,0.),204.6,212.4),(Fy(212.4,-1,0.),-9.9,-4.95),(Fx(9.75,1,0.),204.6,YF0))]
way(C1,*DT,'deckD'); leafm('dt',2.13,6.55,'whit','whf'); [ACC.pop(k) for k in list(ACC) if k[0].strip('~')=='i_dd']; hang('dt',C1,*DT[:2],2.13,False,'b')
for i,(x0,x1,y0,y1) in enumerate(BOX):   # steel casings around the ladderways; the plan only draws rails
    f=[Fx(x0,-1,0.),Fx(x1,1,0.),Fy(y0,-1,0.),Fy(y1,1,0.)]; ow=(3,2,3,3)[i]; c,w=((-18.85,7.36),(20.45,6.61),(-19.84,6.54),(21.45,8.06))[i]
    for k,(F,a,b) in enumerate(zip(f,(y0,y0,x0,x0),(y1,y1,x1,x1))):
        if k==ow: d=(c-w/2,c+w/2,6.9); plate(F,a,b,H,[d]); way(F,*d,'deckD',.12,'open')
        else: plate(F,a,b,H,[],[a+(b-a)*g for g in((.33,.67) if b-a>8 else (.5,))])
    for x in(x0,x1):
        for y in(y0,y1): bar('whf',(x,y,.02),(x,y,H-.01),(1.,0,0),OV(.075,.075,8))
# ---------------- the ship's side: frames every three feet, plating, sidelights in every second bay, the deep web plates of the plan
ZP=5.9; exec(S3[S3.index('def port(q):'):S3.index('[port(q) for q in(1,0)]')].replace('F=GL','F=lambda u,v,d:(u,d,v)')); [port(q) for q in(1,0)]; GRP[0]='main'; INST['port']=[]; YFR=[YA0+1.45+3*k for k in range(25) if YA0+1.45+3*k<YF0-.2]; WEB=(147.7,168.6,200.); E_=[YA0]+YFR+[YF0]; PY=[]
for s in(-1,1):
    G=lambda y,z,d:(s*(W(y)+LN*z-d),y,z)
    for k,(a,b) in enumerate(zip(E_,E_[1:])):
        c=(a+b)/2; pt=k%2==1 and 2.5<b-a<3.5 and all(abs(c-w)>1.3 for w in WEB) and c<YF0-3; ys=[a,c-.70,c+.70,b] if pt else [a,b]; zs=[0,3.4,ZP-.70,ZP+.70,H] if pt else [0,H/2,H]; FR[0]=np.array((-s,0,0.))
        for i in range(len(ys)-1):
            for j in range(len(zs)-1):
                if pt and i==1 and j==2: continue
                P=[(ys[i],zs[j]),(ys[i+1],zs[j]),(ys[i+1],zs[j+1]),(ys[i],zs[j+1])]; quad('stl',[G(*p,0) for p in P],[(p[0]/4,p[1]/4) for p in P])
        FR[0]=None
        if pt: x=G(c,ZP,.015)[0]; INST['port'].append((x,c,0,90*s)); PY.append((s,round(c,1))); lamp(x-s*.03,c,ZP,520,(.93,.97,1.),.95,'AREA',h=.95,to=(x-s*9,c,4.6))
    for y in YFR: bar('whit',G(y,.02,0),G(y,H-.01,0),(-s*1.,0,0),[(0,-.03),(.56,-.03),(.56,.22),(.51,.22),(.51,.03),(0,.03)]); riv(lambda u,v,d:G(y+u,v,d),[(-.10,z) for z in np.arange(.5,H,.55)],.024)
    for y in WEB:   # web plate, six feet deep, with a flange on its edge
        w=W(y); e=w-6.2
        for d,n in((-.03,-1.),(.03,1.)): FR[0]=np.array((0,n,0.)); quad('stl',[(s*e,y+d,0),(s*(w+.02),y+d,0),(s*(w+LN*H),y+d,H),(s*e,y+d,H)],[(0,0),(1.55,0),(1.7,2.5),(0,2.5)]); FR[0]=None
        box('whit',*sorted((s*e,s*(e+.05))),y-.24,y+.24,0,H); riv(lambda u,v,d:(s*(e-d),y+u,v),[(q,z) for q in(-.15,.15) for z in np.arange(.5,H,.6)],.026)
    run('skt',lambda u,v,d:G(u,v,d),YA0+.02,YF0-.02,[(0,.42),(.05,.41),(.05,0)])
print('SIDELIGHTS',sorted(PY))
# ---------------- overhead
YB_=[y+.12 for y in YFR]; inb=lambda x,y,g=.0:any(a-g<x<b+g and c-g<y<d+g for a,b,c,d in BOX)
for y in YB_:
    e=W(y)+LN*BD-.02; cut=[(-e,-e)]+sorted([(a-.01,b+.01) for a,b,c,d in BOX+HT if c-.32<y<d+.02])+[(e,e)]
    for (p,q),(p2,q2) in zip(cut,cut[1:]):
        a,b=q,p2
        if b-a>.3: L=np.linspace(a,b,max(2,round((b-a)/5)+1)); [bar('whit',(u,y,0),(v,y,0),(0,1.,0),[(0,H+.02),(0,BD),(.29,BD),(.29,BD+.035),(.05,BD+.052),(.045,H+.02)]) for u,v in zip(L,L[1:])]
GO=[(a+BD-BZ if a<HC else H+.01,b) for a,b in GP]; GX=[(x,YA0 if abs(x)<20 else 151.3) for x in(-25.2,-11.6,11.6,25.2)]
for x,ya in GX: L=np.linspace(ya,YF0,9); [bar('whit',(x,p,0),(x,q,0),(0,0,1.),GO) for p,q in zip(L,L[1:])]
for q in(1,0): GRP[0]='i_pilo'+('' if q else '~'); lathe('whf',[(.24,0),(.24,.03),(.22,.05),(.16,.07),(.146,.12),(.145,8.62),(.17,8.64),(.17,8.68),(.15,8.70),(.15,8.76),(.19,8.80),(.22,8.84),(.22,8.94)] if q else [(.22,0),(.145,.1),(.145,8.7),(.2,8.94)],(0,0,0),16 if q else 6)
GRP[0]='main'; INST['pilo']=[(x,y,0,0) for x,ya in GX for y in(138.2,147.2,156.2,165.2,174.2,183.2,192.2,201.2) if y>ya+2 and not inb(x,y,.4)]; solid('pilo',[(-.2,.2,-.2,.2,0,8.9)])
for x0,x1,y0,y1 in HT:   # hatchways: low coaming and boards here, the coaming of the well deck and its boards above
    P=rnd(x0,x1,y0,y1); slabp('coam',FL,P,-.09,.80,.03,k=2); k0=(x0+x1)/2; n=round((y1-y0-1.)/1.95); st=(y1-y0-1.)/n; [box('hb',a+.012,b-.012,y0+.5+i*st+.012,y0+.5+(i+1)*st-.012,.78,.90) for i in range(n) for a,b in((x0+.5,k0),(k0,x1-.5))]; [box('iron',x0+.18,x1-.18,y-.11,y+.11,.90,.925) for y in(y0+(y1-y0)*.2,(y0+y1)/2,y0+(y1-y0)*.8)]
    [quad('whit',q,[(0,0),(4,0),(4,.4),(0,.4)]) for q in([(x0,y0,H),(x1,y0,H),(x1,y0,H+.7),(x0,y0,H+.7)],[(x1,y1,H),(x0,y1,H),(x0,y1,H+.7),(x1,y1,H+.7)],[(x0,y1,H),(x0,y0,H),(x0,y0,H+.7),(x0,y1,H+.7)],[(x1,y0,H),(x1,y1,H),(x1,y1,H+.7),(x1,y0,H+.7)])]; FR[0]=-up_; quad('hb',[(x0,y0,H+.7),(x1,y0,H+.7),(x1,y1,H+.7),(x0,y1,H+.7)],[(0,0),((x1-x0)/4,0),((x1-x0)/4,(y1-y0)/2),(0,(y1-y0)/2)]); FR[0]=None; [box('whit',x0,x1,y-.12,y+.12,H+.02,H+.68) for y in np.linspace(y0,y1,5)[1:-1]]
# ---------------- slatted benches with scrolled iron ends, single and back to back: photograph of Olympic's third class promenade
IRB=dict(main=[(.02,2.94),(.09,2.35),(.22,1.72),(.42,1.39),(.95,1.35),(1.52,1.38),(1.80,1.30),(1.90,1.10),(1.76,.97),(1.63,1.09)],fl=[(1.58,1.35),(1.30,1.02),(1.35,.62),(1.70,.36),(1.86,.13),(1.72,.03)],bl=[(.44,1.37),(.64,1.02),(.50,.60),(.10,.34),(-.10,.13),(.04,.03)],arm=[(.10,2.24),(.48,2.37),(1.02,2.25),(1.48,2.14),(1.74,1.99),(1.72,1.77),(1.53,1.75),(1.51,1.91)],sup=[(1.66,1.80),(1.44,1.62),(1.58,1.40)],low=[(-.10,.035),(1.88,.035)])
def bench(q):
    GRP[0]='i_bn'+('' if q else '~'); L=3.05; sl=[(.075,2.86,8),(.105,2.62,8),(.145,2.38,9),(.195,2.14,12),(.255,1.91,16),(.335,1.69,24),(.50,1.475,75),(.73,1.415,87),(.97,1.405,90),(1.21,1.41,91),(1.45,1.43,92),(1.69,1.40,112)]
    for i,(d,z,t) in enumerate(sl):
        t=math.radians(t); N=(0,math.cos(t),math.sin(t)); q and bar('teak',(-L,d,z),(L,d,z),N,[(-.03,-.085),(.018,-.085),(.032,-.068),(.032,.068),(.018,.085),(-.03,.085)],rep=4.)
    if not q: quad('teak',[(-L,.05,2.94),(L,.05,2.94),(L,.38,1.55),(-L,.38,1.55)],[(0,0),(1.5,0),(1.5,.7),(0,.7)]); quad('teak',[(-L,.40,1.44),(L,.40,1.44),(L,1.78,1.44),(-L,1.78,1.44)],[(0,0),(1.5,0),(1.5,.7),(0,.7)])
    for x in((-L+.10,0.,L-.10) if q else (-L+.1,L-.1)):
        for k,P in IRB.items():
            if x==0. and k in('arm','sup'): continue
            if not q and k in('sup','low'): continue
            P=[(x,d,z) for d,z in P]; tube('iron',(crom(P,4) if q else P[::3]+P[-1:]) if len(P)>2 else P,.042 if k!='arm' else .050,6 if q else 3)
        if q: tube('iron',[(x,1.0+.23*math.cos(t),.84+.23*math.sin(t)) for t in np.linspace(0,2*pi,15)],.032,5,cap=False); tube('iron',[(x,1.0+.10*math.cos(t),.84+.10*math.sin(t)) for t in np.linspace(0,2*pi,11)],.026,5,cap=False)
    q and tube('iron',[(-L+.1,.30,.72),(L-.1,.30,.72)],.022,5)
def table(q):   # plain table: a boarded top with a low edge on two iron stands
    GRP[0]='i_tbo'+('' if q else '~'); a,b=3.45,1.18
    if not q: box('teak',-a,a,-b,b,2.34,2.48); [tube('iron',[(x,s*.17,2.34),(x,s*.17,1.0),(x,s*.95,.06)],.05,3) for x in(-2.5,2.5) for s in(-1,1)]; return
    n=6; [box('teak',-a+.08,a-.08,-b+.06+(2*b-.12)*i/n+.004,-b+.06+(2*b-.12)*(i+1)/n-.004,2.35,2.44) for i in range(n)]; [box('teak',*r,2.30,2.485) for r in((-a,a,-b,-b+.07),(-a,a,b-.07,b),(-a,-a+.08,-b+.07,b-.07),(a-.08,a,-b+.07,b-.07))]
    for x in(-2.5,2.5):
        box('teak',x-.13,x+.13,-b+.12,b-.12,2.22,2.35); [tube('iron',crom([(x,s*.16,2.22),(x,s*.20,1.6),(x,s*.14,1.1),(x,s*.34,.55),(x,s*.80,.16),(x,s*.98,.05)],4),.048,6) for s in(-1,1)]; [tube('iron',crom([(x,s*.18,1.75),(x,s*.52,1.95),(x,s*.82,2.20)],4),.036,6) for s in(-1,1)]; tube('iron',[(x,.17*math.cos(t),1.34+.17*math.sin(t)) for t in np.linspace(0,2*pi,12)],.030,5,cap=False); [lathe('iron',[(.0,.055),(.09,.05),(.10,0)],(x,s*.97,0),8) for s in(-1,1)]
    tube('iron',[(-2.5,0,1.34),(2.5,0,1.34)],.030,6)
[f(q) for f in(bench,table) for q in(1,0)]; GRP[0]='main'; INST['bn'],INST['tbo']=[],[]
for s in(-1,1):   # mess tables across, a bench on either side
    for y in(154.6,161.9,175.4,182.7): u=W(y)-.95-3.45; INST['tbo'].append((s*u,y,0,0)); INST['bn']+=[(s*u,y-3.0,0,0),(s*u,y+3.0,0,180)]
INST['bn']+=[(x,YA0+.62,0,0) for x in(-33.,-12.5,12.5,33.)]+[(x,YF0-.62,0,180) for x in(-26.,-16.,14.4,24.)]+[(x,y+s*.03,0,0 if s>0 else 180) for x,y in((-17.6,164.),(17.6,164.)) for s in(-1,1)]
solid('bn',[(-3.1,3.1,-.1,1.9,0,1.5),(-3.1,3.1,-.02,.40,1.5,2.95)]); solid('tbo',[(-3.45,3.45,-1.18,1.18,0,2.5)])
# ---------------- a bar in the recess beside the firemen's stairs, and the two circles of the plan as drinking fountains
KA=Fy(207.75,-1,0.); box('teak',-9.86,-4.99,207.75,209.3,3.36,3.50); box('tkd',-9.86,-4.99,207.95,209.2,0,3.36); [ring('teak',Fy(207.95,-1,0.),R(a,a+1.5,.45,3.1),[(0,0),(0,.05),(.12,.05),(.15,.02),(.22,.015)]) for a in(-9.75,-8.2,-6.6)]; slab('teak',Fy(207.95,-1,0.),-9.86,-4.99,.02,.42,0,.06); tube('brass',[(-9.8,207.45,.62),(-5.05,207.45,.62)],.045,8)
[box('teak',-9.86,-4.99,211.55,212.37,z,z+.08) for z in(3.0,4.2,5.4,6.6)]; mat('b1',(.012,.030,.016),.07,web=dict(k='glass')); mat('b2',(.10,.034,.008),.07,web=dict(k='glass')); mat('cork',(.42,.27,.14),.8,web=dict(cut=9.)); g=np.random.default_rng(5)
for q in(1,0):
    for nm,m in(('bt1','b1'),('bt2','b2')): GRP[0]=f'i_{nm}'+('' if q else '~'); lathe(m,[(0,.02),(.115,.0),(.125,.03),(.125,.52),(.10,.62),(.045,.74),(.040,.90),(.055,.905),(.055,.94),(.040,.945)] if q else [(.125,.0),(.125,.55),(.045,.74),(.045,.94)],(0,0,0),14 if q else 6); lathe('cork',[(.036,.94),(.036,.98),(0,.985)],(0,0,0),6)
    GRP[0]='i_tuo'+('' if q else '~'); lathe('gls',[(0,.03),(.075,.03),(.085,0),(.092,.01),(.112,.33),(.104,.33),(.085,.05)] if q else [(0,.02),(.09,.01),(.11,.33)],(0,0,0),12 if q else 6)
    GRP[0]='i_ftn'+('' if q else '~'); n=26 if q else 8; lathe('whf',[(.62,0),(.62,.10),(.50,.16),(.34,.24),(.26,.45),(.24,1.6),(.30,1.85),(.62,2.10),(.98,2.30),(1.04,2.42),(1.02,2.50),(.95,2.50),(.80,2.34),(.40,2.26),(.16,2.27),(.15,3.10),(.20,3.14),(.20,3.30),(.12,3.42),(0,3.46)] if q else [(.6,0),(.25,.3),(.25,1.7),(1.03,2.4),(.4,2.26),(.16,2.3),(.16,3.3),(0,3.45)],(0,0,0),n)
    for t in((0,pi/2,pi,3*pi/2) if q else ()): c_,s_=math.cos(t),math.sin(t); tube('brass',[(c_*r,s_*r,z) for r,z in((.12,2.98),(.36,2.98),(.42,2.94),(.42,2.82))],.035,8); tube('brass',[(c_*.30-s_*.10,s_*.30+c_*.10,3.10),(c_*.30+s_*.10,s_*.30-c_*.10,3.10)],.022,6); tube('brass',[(c_*.30,s_*.30,2.98),(c_*.30,s_*.30,3.10)],.022,6)
GRP[0]='main'; INST['bt1']=[(x,211.95,z+.08,0) for z in(3.0,4.2,5.4) for x in np.arange(-9.6,-5.2,.42) if g.random()<.5]; INST['bt2']=[(x,211.95,z+.08,0) for z in(3.0,4.2,5.4) for x in np.arange(-9.42,-5.2,.42) if g.random()<.5]; INST['tuo']=[(x,212.0,6.68,0) for x in np.arange(-9.5,-5.2,.34)]+[(-6.1,208.4,3.5,0),(-6.45,208.55,3.5,0),(-8.6,208.3,3.5,0)]; INST['ftn']=[(-22.75,140.0-.06,0,20),(23.55,139.55,0,65)]; solid('ftn',[(-.85,.85,-.85,.85,0,3.4)])
pic(PA,'wsl','post',B1,-21.,5.3,wd(PA,'wsl',2.6),2.6); pic(PA,'red','post',B1,19.2,5.3,wd(PA,'red',2.6),2.6); pic(PA,'ame','post',A1,-22.,5.3,wd(PA,'ame',2.4),2.4); pic(GA,'note2','prt',C1,-1.6,5.3,1.7,1.3,.11); pic(GA,'note','prt',Fy(151.09,1,0.),-17.0+.05,8.2,1.0,.62,.08) if False else None
[bulb(x,YB_[i],0.,BD,640) for i in(2,6,10,14,18,22) for x in(-31.,-18.2,-5.8,5.8,18.2,31.) if i<len(YB_) and not inb(x,YB_[i],.8) and not any(a-1<x<b+1 and c<YB_[i]<d for a,b,c,d in HT) and abs(x)<W(YB_[i])-1]
claim('D',[(x+(.15 if x>0 else -.15),y+(.12 if y>190 else -.12)) for x,y in OUT(.1)])
r=np.random.default_rng(4); EY=[]
for _ in range(20000):
    y=r.uniform(YA0+.9,YF0-.9); x=r.uniform(-1,1)*(W(y)-1.4); z=(.9,2.9,5.3,8.2)[int(r.integers(4))]
    if inb(x,y,.6) or (z<1.6 and any(a-.6<x<b+.6 and c-.6<y<d+.6 for a,b,c,d in HT)) or (-9.9<x<9.8 and y>204) or (abs(x)<3.6 and y<136) or (z<3.4 and any(abs(x-t[0])<4.2 and abs(y-t[1])<5.2 for t in INST['tbo'])) or min((abs(x-a)+abs(y-b)+(0 if c==z else 6) for a,b,c in EY),default=9)<4.0: continue
    EY.append((x,y,z))
    if len(EY)>=360: break
EY+=[(-7.4,206.6,5.),(-7.4,210.4,5.3)]; print('EYES',len(EY),'BENCHES',len(INST['bn']),'LAMPS',len(INST['lamp']))
VIEWS=dict(aft=((3.,196.,5.4),(-2.,155,4.0),84),fwd=((-6.,136.5,5.4),(6.,170,3.8),84),side=((27.4,164.2,5.3),(36.,176,3.2),76),bar=((-6.,198.8,5.3),(-7.6,209,4.1),62),ftn=((27.6,135.6,5.0),(22.9,140.4,2.3),62),hat=((-14.4,166.2,5.4),(0.,177,1.2),74),ben=((21.6,167.2,4.6),(17.2,163.6,1.7),58),port_=((-29.,187.6,5.4),(-37.,176.,4.4),70))
settle(EY)
if os.environ.get('FAR'):
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('open3',EY,VIEWS,[(0.,196.,5.2),(29.,164.,5.2),(-29.,164.,5.2),(0.,142.,5.2)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-22.),fog=['#c3d3e0',.00052]))
