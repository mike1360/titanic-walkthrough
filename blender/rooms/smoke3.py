"""Third class smoke room, C Deck aft under the poop, port side: the general room's twin, mirrored, in oak. Ship feet: x to starboard, y to the bow, z up from the deck.
Measured from NMM G10783 (Olympic, 1911; camera solved from the floor tiles). The walls, benches, tables and chairs come from the part between the twin marks of rooms/general3.py. What each thing rests on: research/rooms/smoke3.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *
KIND,SD='smoke',-1; YA,YH,YF=-522.71,-494.54,-486.81; TW=open('rooms/general3.py').read(); exec(TW[TW.index('# --- twin ---'):TW.index('# --- end twin ---')])
# ---------------- pictures: places and sizes from the photograph; what is in the big frame cannot be seen for the light on its glass
mat('map',tex='r_map.jpg',rough=.24,bakecol=(.42,.32,.20),web=dict(k='glaze',cut=9.)); PW={**GA}
pic(GA,'oly','prt',FA,15.05,5.91,2.09,1.73); clock(FA,20.16,6.88); mat('prtd',tex='g3_print.jpg',rough=.12,bakecol=(.04,.035,.028),web=dict(k='glaze',cut=9.,tint=(.085,.070,.050))); pic(GA,'note','prtd',FA,20.17,5.85,1.51,.97,.09); ring('buf',FA,R(20.17-.755+.088,20.17+.755-.088,5.85-.485+.088,5.85+.485-.088),[(0,.089),(.028,.0895)])   # dark behind its glass in the photograph, with a light inner edge
def chart(F,u,v,w,h,fr=.17): ring('dkf',F,R(u-w/2,u+w/2,v-h/2,v+h/2),[(0,.0),(0,.125),(.02,.145),(fr*.65,.14),(fr*.9,.105),(fr,.088)]); o,U,V,N,hd=hand(F); rect('map',F,u-w/2+fr,u+w/2-fr,v-h/2+fr,v+h/2-fr,.088,uv=(0,1,0,1) if hd>0 else (1,0,0,1))
chart(FA,28.22,5.83,2.07,1.74); pic(GA,'oly2','prt',FI,YA+14.2,5.72,2.05,1.69); pic(PA,'ley','post',FHA,7.1,5.2,wd(PA,'ley',2.5),2.5); pic(PA,'wsl','post',FFW,30.4,5.2,wd(PA,'wsl',2.6),2.6); pic(PA,'ame','post',FFW,21.7,5.2,wd(PA,'ame',2.4),2.4)
# ---------------- on the tables: carafes, tumblers and match stands (photograph); draughts, cards, dominoes and spittoons (guesses)
mat('card',tex='sk_cards.jpg',rough=.5,two=True,bakecol=(.55,.45,.38),web=dict(k='paint',cut=9.)); mat('blk',(.018,.015,.013),.35,web=VA(cut=9.)); mat('buf',(.62,.47,.26),.4,web=VA(cut=9.)); mat('wat',(.33,.40,.40),.04,web=dict(k='glass')); mat('glint',(.70,.74,.74),.2,web=dict(k='glass',cut=9.)); mat('msilver',(.50,.49,.46),.30,1.,web=dict(k='metal',cut=9.))
def item(nm,q): GRP[0]='i_'+nm+('' if q else '~')
for q in(1,0):
    # water bottle, tumbler and match stand drawn over three bottles, a tumbler and two stands of the photograph: the bottle a bell .52 ft wide and .78 high, the tumbler .31 and .35, the stand a dark dish with an upright box in a metal frame
    n=22 if q else 7; item('car',q); PC=[(0,.012),(.20,.012),(.222,.0),(.250,.025),(.256,.06),(.249,.137),(.236,.267),(.214,.396),(.180,.477),(.137,.54),(.091,.59),(.071,.654),(.092,.735),(.140,.776),(.131,.783),(.084,.735),(.063,.654),(.083,.59)]; lathe('pane',PC if q else [(0,.01),(.25,.04),(.236,.27),(.14,.54),(.071,.65),(.14,.78)],(0,0,0),n); lathe('gls',[(.206,.004),(.224,.0),(.251,.024),(.254,.046),(.243,.052)] if q else [(.2,.0),(.25,.03),(.23,.05)],(0,0,0),n); lathe('pane',[(.226,.300),(0,.302)],(0,0,0),n)   # thick foot; the water only by its surface
    if q:
        [tube('gls',[(r*math.cos(t),r*math.sin(t),z) for t in np.linspace(0,2*pi,23)],w,3,cap=False) for r,z,w in((.138,.779,.009),(.228,.301,.004),(.224,.004,.005))]; hp=lambda z:float(np.interp(z,[p[1] for p in PC[3:14]],[p[0] for p in PC[3:14]]))+.002
        for t0,w,z0,z1 in((.35,.010,.07,.41),(.52,.004,.06,.55),(1.35,.004,.06,.50),(2.45,.009,.07,.42),(2.62,.004,.30,.60),(3.6,.005,.06,.55),(4.3,.004,.06,.47),(5.05,.010,.08,.39),(5.24,.004,.06,.54),(5.6,.006,.50,.75),(2.0,.006,.52,.75)): grid('glint',[[(hp(z)*math.cos(t0+k*w/hp(z)),hp(z)*math.sin(t0+k*w/hp(z)),z) for z in np.linspace(z0,z1,7)] for k in(-1,1)],[[(0,0)]*7]*2)   # light of the windows on the glass, as bright strips
    item('tum',q); lathe('pane',[(0,.035),(.112,.035),(.122,0),(.130,.012),(.158,.35),(.148,.35),(.122,.05)] if q else [(0,.02),(.13,.01),(.156,.35)],(0,0,0),14 if q else 6); lathe('gls',[(.100,.002),(.118,0),(.128,.022),(.126,.040),(.114,.044)] if q else [(.1,0),(.128,.02),(.11,.04)],(0,0,0),14 if q else 6); q and tube('gls',[(.153*math.cos(t),.153*math.sin(t),.35) for t in np.linspace(0,2*pi,17)],.006,3,cap=False)
    if q: [grid('glint',[[((.131+.027*z/.35)*math.cos(t0+k*w),(.131+.027*z/.35)*math.sin(t0+k*w),z) for z in(.05,.18,.32)] for k in(-1,1)],[[(0,0)]*3]*2) for t0,w in((.5,.05),(1.2,.02),(2.3,.04),(3.3,.02),(4.1,.05),(5.2,.03))]
    item('mat',q); lathe('iron',[(0,0),(.20,0),(.245,.026),(.258,.030),(.246,.018),(.19,.012),(0,.012)] if q else [(.2,0),(.258,.03),(0,.012)],(0,0,0),18 if q else 7); box('msilver',-.108,.108,-.062,.062,.012,.300)
    if q:
        box('buf',-.088,.088,-.044,.044,.296,.322)
        for s in(-1,1): FR[0]=np.array((0,s*1.,0)); quad('blk',[(-.062,s*.0635,.045),(.062,s*.0635,.045),(.062,s*.0635,.262),(-.062,s*.0635,.262)],[(0,0)]*4); FR[0]=None
    item('ash',q); lathe('ware',[(0,.03),(.14,.03),(.17,.07),(.19,.07),(.19,.055),(.15,0),(0,0)] if q else [(0,.03),(.19,.07),(.15,0)],(0,0,0),14 if q else 6)
    item('spt',q); lathe('ware',[(0,.02),(.26,.02),(.31,.06),(.36,.20),(.34,.33),(.24,.42),(.21,.46),(.25,.52),(.40,.60),(.41,.615),(.38,.61),(.22,.53),(.17,.46),(.15,.40)] if q else [(.28,.02),(.36,.2),(.22,.45),(.41,.61),(.17,.45)],(0,0,0),26 if q else 8)
    item('drb',q); a,b,c,e=GA['draughts'][:4]; box('blk',-.62,.62,-.62,.62,0,.045); FR[0]=np.array((0,0,1.)); quad('prt',[(-.60,-.60,.058),(.60,-.60,.058),(.60,.60,.058),(-.60,.60,.058)],[(a,c),(b,c),(b,e),(a,e)]); FR[0]=None
    if q:
        sq=1.20*64/560; o0=-.60+1.20*24/560+sq/2; W0=[(1,0),(3,0),(5,0),(7,0),(0,1),(2,1),(6,1),(1,2),(3,2),(4,3),(7,2)]; B0=[(0,7),(2,7),(4,7),(6,7),(1,6),(3,6),(7,6),(0,5),(4,5),(5,4),(2,3)]
        for L_,m in((W0,'buf'),(B0,'blk')): [lathe(m,[(0,.034),(.036,.034),(.042,.030),(.050,.036),(.054,.028),(.054,0)],(o0+i*sq,o0+j*sq,.0585),9) for i,j in L_ if (i+j)%2==1]
    item('crd',q); CD=[(i%4/4+.008,i%4/4+.206) for i in range(8)]
    def crd(x,y,z,t,k,s=.115):
        u0=k%4/4+.037; u1=u0+.1755; v0=(.51 if k<4 else .01); v1=v0+.48; c_,s_=math.cos(t),math.sin(t); FR[0]=np.array((0,0,1.)); quad('card',[(x+c_*p-s_*r,y+s_*p+c_*r,z) for p,r in((-s,-s*1.38),(s,-s*1.38),(s,s*1.38),(-s,s*1.38))],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]); FR[0]=None
    if q: [crd(-.42+.07*i,-.62+.012*i,.016+.0025*i,math.radians(28-9*i),6) for i in range(5)]; [crd(x,y,.014+.004*i,t,k) for i,(x,y,t,k) in enumerate(((-.05,.02,.3,0),(.10,.10,-.5,1),(.02,-.10,1.4,4),(.16,-.02,2.2,5)))]; box('card',.38,.61,.30,.62,.012,.07); crd(.495,.46,.0835,0,7); [crd(.30+.07*i,.98-.01*i,.016+.0025*i,math.radians(200-9*i),6) for i in range(4)]
    else: crd(0,0,.02,.3,0); crd(.49,.46,.05,0,7)
    item('dom',q)
    if q:
        for i,(x,y,t) in enumerate(((-.5,0,0),(-.19,0,0),(.12,0,0),(.35,.05,90),(.35,.36,90),(.16,.58,0))): c_,s_=math.cos(math.radians(t)),math.sin(math.radians(t)); slabp('blk',lambda a,b,e,x=x,y=y,c_=c_,s_=s_:(x+c_*a-s_*b,y+s_*a+c_*b,.012+e),[(-.145,-.072),(.145,-.072),(.145,.072),(-.145,.072)],0,.035,.006,k=1); [lathe('buf',[(0,.050),(.012,.050),(.012,.046)],(x+c_*(p+a)-s_*b,y+s_*(p+a)+c_*b,0),5) for p,L_ in((-.072,(((0,0),),((-.03,-.03),(.03,.03)),((-.03,-.03),(0,0),(.03,.03)))[i%3]),(.072,(((-.03,-.03),(.03,.03)),((-.03,-.03),(-.03,.03),(.03,-.03),(.03,.03)))[i%2])) for a,b in L_]
    else: box('blk',-.6,.4,-.07,.07,.012,.045)
[papers(q) for q in(1,0)]; GRP[0]='main'; g=np.random.default_rng(11); T0=TH-.018; at=lambda i,x,y,a=0.:(X_(TB[i][0])+x,YA+TB[i][1]+y,T0,a)
# tables 0, 1, 2, 5, 6, 7 and 8 carry a water bottle in the photograph, the near one by the ship's side only a tumbler; tables 4, 9 and 10 stand outside it
INST['car']=[at(*q) for q in((0,.14,-.63),(1,0,.3),(2,-.13,.83),(5,.45,-.4),(6,.2,0),(7,.18,.17),(8,.3,-.3),(4,.8,.5),(9,.3,1.05),(10,-.7,.6))]; INST['tum']=[at(*q) for q in((0,.69,.48),(2,.6,-1.05),(3,.76,-.83),(5,.3,-1.05),(6,.23,-1.0),(6,.58,-.78),(8,.1,-1.0),(1,.5,-.4),(4,-.75,-1.1),(9,.75,-1.0),(10,.85,.2))]; INST['mat']=[at(*q) for q in((0,-.42,.29),(2,-.16,.45),(1,-.4,0),(3,.05,-1.05),(5,-.3,-.2),(6,-.35,.3),(8,-.35,.1),(9,-.85,.95),(10,-.85,-.9))]; INST['ash']=[at(*q) for q in((4,.75,-.95),(9,-.8,-1.0),(10,.8,-.85),(1,.55,.9))]
INST['drb']=[at(9,-.05,-.1,0)]; INST['crd']=[at(10,0,-.1,-12)]; INST['dom']=[at(4,-.05,-.62,20)]; INST['pap1']=[at(4,-.42,.72,-172)]
SPT=[(U1+2.35,YA+27.9),(U2,-502.95),(UI+2.4,YA+12.4),(18.4,YF-2.6)]; INST['spt']=[(X_(u),y,0,0) for u,y in SPT]; solid('spt',[(-.38,.38,-.38,.38,0,.6)])
outer(); EY=eyes(); C0=(-31.205,-492.798,4.845); yw=3.5498; VIEWS=dict(ph=(C0,(C0[0]-10*math.sin(yw),C0[1]+10*math.cos(yw),C0[2]-.53),74.4),fwd=((-31.5,YA+8.5,5.4),(-20,YF,4.2),74),side=((-26.5,YA+29.5,5.2),(-37.5,YA+17,4.6),66),tab=((-30.0,-507.4,4.5),(-27.5,-509.2,2.75),46),chr=((-30.6,YA+19.,4.2),(-27.6,YA+14.6,1.6),52),inn=((-10.6,YH-1.6,5.2),(-7.,YA+4,4.2),76),wall=((-14.,YA+12,5.2),(-6.2,YA+11.5,4.8),62),box_=((-12.5,YA+6.5,4.6),(-6.7,YA+1.6,3.6),58),after=((-22.4,YA+9.5,5.),(-20.,YA,4.9),62))
VIEWS['pw']=(*VIEWS['ph'][:2],92)   # the photograph's place, wider: covers the whole plate
settle(EY); outward()
if os.environ.get('FAR'):
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('smoke3',EY,VIEWS,[(-30.4,YA+17,5.2),(-18.7,YA+13,5.2),(-20.,YA+30.5,5.2)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-32.5),fog=['#c3d3e0',.00052]))
