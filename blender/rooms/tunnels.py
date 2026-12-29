"""Shaft tunnels aft (tank top, bulkheads N to P) and the firemen's passage with its two spiral stairs forward (bulkheads D to B).
X starboard, Y towards the bow, Z above the model's tank top (-79), in ship feet. After the plates of the tank top and orlop deck and the profile, The Shipbuilder (June 1911) and the British report. Aft the floor is at ZF like the electric engine room next door (see dynamo.py); forward the passage lies on the tank top itself, 2.2 ft lower than on the profile, because the model's orlop deck is 2 ft too low there."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from _boilers import *
engine_mats(); K.update(drop=[],climbs=[],e=200)
mat('cast',(.305,.319,.291),.56,web=dict(k='paint',cut=2.6,env=.55)); mat('cover',(.340,.352,.322),.52,web=dict(k='paint',cut=3.,env=.6)); mat('ash',(.42,.28,.13),.4,web=dict(k='varnish',cut=4.)); mat('leaf',(.305,.319,.291),.4,web=dict(k='paint',cut=2.4)); mat('iron',(.10,.098,.092),.55,.3,web=dict(k='iron',cut=2.6))
ZF=-4.45; ZM=.10; ZU=7.9; ZT_=23.4; ZSC,ZSW=2.6,.10; WPZ=-1.89; ZW=ZSC-.89; YN,YO1,YO2,YP=-396.07,-450.45,-450.75,-508.95; FL=lambda u,v,d:(u,v,d); SW_=(4.,4.); AX_=(0,1.,0)
HEADS={'tun': [-7.35, -449.05], 'tua': [-0.2, -507.75]}   # where one steps off the escape ladders on F Deck (plans/flights.json)
# half widths of the ship's body, measured on the tank top and orlop plates: HB edge of the inner bottom, SH shell at the height of the wing shafts, OR under the orlop deck, HF at the floor plates
HB=lambda y:max(.4,2.1+.1046*(y+488.8)); SH=lambda y:float(np.interp(y,[-512,-508,-483,-466,-450.6,-443,-431,-419,-405,-395],[3.6,4.35,9.7,13.,15.8,18.7,22.3,24.5,26.,27.])); OR=lambda y:float(np.interp(y,[-512,-493,-488,-478,-466,-450.6,-443,-420,-395],[6.2,11.3,12.8,15.8,18.7,22.,23.5,27.,30.])); HF=lambda y:HB(y)+.326*(SH(y)-HB(y))
wx_=lambda y,z:HF(y)+(SH(y)-HF(y))*(z-ZF)/(ZM-ZF) if z<ZM else SH(y)+(OR(y)-SH(y))*(z-ZM)/(ZU-ZM)
def stiff(F,a,b,z0,z1,skip=(),p=2.5):
    for x in np.arange(math.ceil(a/p)*p,b,p):
        if any(q0<x<q1 and w0<z1 and w1>z0 for q0,q1,w0,w1 in skip): continue
        ext('frame',[(-.03,0),(.03,0),(.03,.42),(-.17,.42),(-.17,.36),(-.03,.36)],lambda u,d,v,x=x:F(x+u,v,d),z0,z1,(0,1),nx=max(2,int((z1-z0)/1.2)))
def shell(y0,y1):
    for s in(1,-1):
        for z0,z1 in((ZF,ZM),(ZM,ZU)):
            q=[(s*wx_(y0,z0),y0,z0),(s*wx_(y1,z0),y1,z0),(s*wx_(y1,z1),y1,z1),(s*wx_(y0,z1),y0,z1)]; v=math.dist(q[0],q[3])/4; t=[(y0/4,0),(y1/4,0),(y1/4,v),(y0/4,v)]; quad('side',q if s<0 else q[::-1],t if s<0 else t[::-1])
        ym=(y0+y1)/2; a,b=sorted((s*(HF(y0)-.05),s*31.)); SOLID.append((a,b,y0,y1,ZF,-1.,(0,0,0,0))); a,b=sorted((s*(wx_(y0,1.7)-.55),s*31.)); SOLID.append((a,b,y0,y1,-1.,ZU,(0,0,0,0)))
def rib(y):
    zs=list(np.linspace(ZF,ZM,6))+list(np.linspace(ZM,ZU,7))[1:]; a1,a2=(SH(y)-HF(y))/(ZM-ZF),(OR(y)-SH(y))/(ZU-ZM); xi=lambda z:min(SH(y)+a1*(z-ZM)-.5*math.hypot(1,a1),SH(y)+a2*(z-ZM)-.5*math.hypot(1,a2)); U=[[(0,0)]*len(zs)]*2
    for s in(1,-1):
        for q in(1,-1): gridto('frame',[[(s*wx_(y,z),y+q*.03,z) for z in zs],[(s*xi(z),y+q*.03,z) for z in zs]],U,(0,q,0))
        gridto('frame',[[(s*xi(z),y-.10,z) for z in zs],[(s*xi(z),y+.10,z) for z in zs]],U,(-s,0,0))
def beams(a,b,y): n=max(1,int((b-a)/3)); [bx('frame',p,q,y-.03,y+.03,ZU-.30,ZU) for p,q in zip(np.linspace(a,b,n+1),np.linspace(a,b,n+1)[1:])]
def trunk(X0,X1,Y0,Y1,z0,D=None):
    """escape trunk: plates inside up to F Deck, with a rung ladder on the after side"""
    for F,a,b,h in((WY(Y1,-1),X0,X1,[D] if D else []),(WY(Y0,1),X0,X1,[]),(WX(X0,1),Y0,Y1,[]),(WX(X1,-1),Y0,Y1,[])): W('side',F,a,b,z0,ZT_,h,sc=SW_,mx=9.)
    vlad(((X0+X1)/2,Y0+.42),z0 if D else 4.2,ZT_,(0,1),1.4); lamp((X0+X1)/2,Y1-.5,ZU-.6 if D else ZU+1.,70,(1,.86,.67),.2); lamp((X0+X1)/2,Y1-.5,16.,70,(1,.86,.67),.2)
# ---------------- the two tunnel compartments aft
B1=[YN,*np.arange(-402.,-445.,-6.),YO1]; B2=[YO2,*np.arange(-456.,-505.,-6.),YP]
for BB in(B1,B2):
    for y1,y0 in zip(BB,BB[1:]): shell(y0,y1); w=HF(y1)+.1; chequer(-w,w,y0,y1,ZF)
for y in np.arange(-507.,-397.,3.):
    if abs(y-(YO1+YO2)/2)>.5: rib(y); beams(-OR(y),OR(y),y) if y!=-507. else [beams(a,b,y) for a,b in((-7.2,-1.1),(1.,7.2))]
EX0,EX1,EY0,EY1=-8.3,-6.4,-450.1,-448.; UX0,UX1,UY0,UY1=-1.,.9,-508.8,-506.7
for a,b,c,d in((-30.,30.,-408.,YN),(-28.8,28.8,-420.,-408.),(-27.2,27.2,-432.,-420.),(-25.4,25.4,-444.,-432.),(-23.5,23.5,EY1+.06,-444.),(-22.8,EX0-.06,YO1,EY1+.06),(EX1+.06,22.8,YO1,EY1+.06),(-22.2,22.2,-462.,YO2),(-19.8,19.8,-474.,-462.),(-16.8,16.8,-486.,-474.),(-13.4,13.4,-498.,-486.),(-10.2,10.2,UY1,-498.),(-8.2,UX0,YP,UY1),(UX1,8.2,YP,UY1)): W('ceil',CEI(ZU),a,b,c,d,sc=SW_,mx=31.)
BN,BO1,BO2,BP=WY(YN,-1),WY(YO1,1),WY(YO2,-1),WY(YP,1); DN=(4.6-1.395,4.6+1.395,ZF+.27,ZF+5.73); DO=(4.42-1.365,4.42+1.365,ZF+.3,ZF+5.7)
W('wall',BN,-30.1,30.1,ZF,ZU,[DN],sc=SW_,mx=16.); lining('cast',BN,*DN,-.29,0,'lrtb'); W('wall',BO1,-22.1,22.1,ZF,ZU,[DO],sc=SW_,mx=16.); lining('cast',BO1,*DO,-.30,0,'lrtb'); W('wall',BO2,-22.1,22.1,ZF,ZU,[DO],sc=SW_,mx=16.); W('wall',BP,-7.,7.,ZF,ZU,sc=SW_)
stiff(BN,-29.,29.,ZF,ZU,[(-1.7,1.7,0,9),(DN[0]-.3,DN[1]+.3,-9,9),(-19.,-15.,-2,3),(15.,19.,-2,3)]); stiff(BO1,-21.,21.,ZF,ZU,[(-1.7,1.7,0,9),(DO[0]-1.2,DO[1]+2.6,-9,9),(-9.,-5.8,-9,9)]); stiff(BO2,-21.,21.,ZF,ZU,[(-1.7,1.7,0,9),(DO[0]-.3,DO[1]+.3,-9,9)]); stiff(BP,-6.,6.,ZF,ZU,[(-1.7,1.7,-9,9)])
portal(WY(-395.75,-1),4.6-1.365,4.6+1.365,5.4,'dynamo',ZF+.3,'open'); dropdoor(BO1,4.42,ZF+.3,90.,1,2.73,5.4,up=True)
# shafts, bearings, glands
def plumb(r,h,oil=False):
    """plummer block, 4.2 ft long, for a shaft of radius r at height h over its seat"""
    A=[(-1.88,0),(1.88,0),(1.88,.22),(r+.36,.34),(r+.36,h-.05),(r+.5,h-.05),(r+.5,h+.1),(r+.30,h+.1)]; B=[((r+.30)*math.cos(t),h+(r+.30)*math.sin(t)) for t in np.linspace(.12,PI-.12,13)]; ext('cast',A+B+[(-(r+.30),h+.1),(-(r+.5),h+.1),(-(r+.5),h-.05),(-(r+.36),h-.05),(-(r+.36),.34),(-1.88,.22)],lambda x,z,d:(x,d,z),-1.75,1.75,nx=2); [turn('cast',[(r+.02,0),(r+.42,0),(r+.42,.12),(r+.3,.2),(r+.02,.2)],(0,q*1.75,h),(0,q,0),26) for q in(1,-1)]
    for y in(-.62,.62): pad('brass',rr(-.34,.34,y-.36,y+.36,.05),lambda u,v,d:(u,v,h+r+.28+d),0,.08,.02); pipe('brass',[(-.12,y,h+r+.36),(-.12,y,h+r+.46),(.12,y,h+r+.46),(.12,y,h+r+.36)],.018,5)
    [nut('nut',(s*(r+.42),y,h+.1),UPZ,.09,.10,False) for s in(1,-1) for y in(-1.4,-.5,.5,1.4)]; [nut('nut',(s*1.68,y,.22),UPZ,.09,.09,False) for s in(1,-1) for y in(-1.4,0,1.4)]
    if oil: pipe('copper',[(-2.02,1.15,.16),(-1.5,1.15,.9),(-(r+.34),1.15,h+.62),(-.42,1.15,h+r+.40),(-.16,.95,h+r+.33)],.035,6,bend=.12,nb=3); pipe('copper',[(-2.24,-1.15,.0),(-1.6,-1.15,.62),(-(r+.36),-1.15,h*.55)],.045,6,bend=.12,nb=3); turn('brass',[(0,-.09),(.06,-.07),(.06,.07),(0,.09)],(-1.56,1.15,.82),(0,0,1),8)
def stool():
    h=ZSC-1.6-ZF; [ext('pflange',[(-3.15,0),(3.15,0),(3.15,.12),(2.12,h),(-2.12,h),(-3.15,.12)],lambda x,z,d:(x,d,z),y-.04,y+.04) for y in(-1.7,0,1.7)]; [ext('pflange',R(s*1.92-.04,s*1.92+.04,0,h-.1),lambda x,z,d:(x,d,z),-1.75,1.75) for s in(1,-1)]; pad('pflange',R(-2.15,2.15,-1.9,1.9),FL,h-.1,h,.02)
    for y,q in((-1.7,-1),(1.7,1)):
        for z in(1.35,3.75): F=lambda u,v,d,y=y,q=q:(u,y+q*(.041+d),v); E_=[(.40*math.cos(2*PI*k/20),z+.72*math.sin(2*PI*k/20)) for k in range(20)]; pad('dark',E_,F,0,.004,0.); pipe('pflange',[F(u,v,.01) for u,v in E_+E_[:1]],.04,5,cap=False)
def wseat():
    [ext('pflange',R(-2.,2.,-2.56,-.1),lambda x,z,d:(x,d,z),y-.04,y+.04) for y in(-1.7,0,1.7)]; [ext('pflange',R(s*1.96-.04,s*1.96+.04,-2.56,-.1),lambda x,z,d:(x,d,z),-1.75,1.75) for s in(1,-1)]; pad('pflange',R(-2.05,2.05,-1.9,1.9),FL,-.1,0.,.02)
YB=(-399.2,-414.8,-432.,-447.6,-464.8,-480.4,-497.6); YW=(-400.4,-415.8,-431.2)
rep('pblc',lambda:plumb(.854,1.6,True),[(0,y,ZSC-1.6,0.) for y in YB],False); rep('stool',stool,[(0,y,ZF,0.) for y in YB],False,[(-2.2,2.2,-1.8,1.8,0,5.4),(-1.4,1.4,-1.8,1.8,5.4,7.9)]); rep('pblw',lambda:plumb(1.125,ZSW-WPZ),[(s*16.9,y,WPZ,0.) for s in(1,-1) for y in YW],False); rep('wseat',wseat,[(s*16.9,y,WPZ,0.) for s in(1,-1) for y in YW],False)
def bgland(x,y,z,r,q): turn('cast',[(r+.75,0),(r+.75,.12),(r+.36,.16),(r+.36,.5),(r+.5,.52),(r+.5,.66),(r+.03,.68)],(x,y,z),(0,q,0),28); ringof('nut',(x,y+q*.12,z),(0,q,0),r+.58,10,.08,.08,stud=False); ringof('nut',(x,y+q*.66,z),(0,q,0),r+.36,6,.07,.12,stud=False)
def sgland(x,y,z,r):
    """forward end of a stern tube with its stuffing box"""
    turn('cast',[(r+1.05,0),(r+1.05,.16),(r+.62,.2),(r+.62,.75),(r+.78,.78),(r+.78,.92),(r+.40,.94),(r+.40,1.25),(r+.6,1.28),(r+.6,1.42),(r+.03,1.44)],(x,y,z),AX_,30); ringof('nut',(x,y+.16,z),AX_,r+.86,14,.09,.09,stud=False); ringof('nut',(x,y+1.42,z),AX_,r+.44,8,.08,.16,stud=False); [pipe('steel',[(x+(r+.44)*math.cos(t),y+.9,z+(r+.44)*math.sin(t)),(x+(r+.44)*math.cos(t),y+1.7,z+(r+.44)*math.sin(t))],.035,6) for t in np.arange(8)*PI/4]
pipe('steel',[(0,y,ZSC) for y in np.linspace(-502.4,-396.,44)],.854,24,cap=False); [flange('steel',(0,y,ZSC),AX_,.854,1.5,.24,10,.12,28) for y in(-421.9,-454.7,-487.5)]; bgland(0,YN,ZSC,.854,-1); bgland(0,YO1,ZSC,.854,1); bgland(0,YO2,ZSC,.854,-1); pipe('cast',[(0,y,ZSC) for y in np.linspace(YP,-503.3,4)],1.42,26); sgland(0,-503.5,ZSC,.854); fence((0,-503.),(0,YN),ZSC-.9,ZSC+.9); SOLID.append((-1.5,1.5,YP,-502.,ZF,4.1,(0,0,0,0)))
YG=-441.6
for s in(1,-1):
    x=s*16.9; pipe('steel',[(x,y,ZSW) for y in np.linspace(YG+.8,-396.,28)],1.125,24,cap=False); flange('steel',(x,-422.9,ZSW),AX_,1.125,1.8,.24,10,.12,28); bgland(x,YN,ZSW,1.125,-1); sgland(x,YG,ZSW,1.125); pipe('cast',[(x,y,ZSW) for y in np.linspace(YO1,YG-.1,5)],1.75,26,cap=False)
    a,b=sorted((s*13.9,s*24.)); W('side',WY(YG,1),a,b,ZF,ZU,sc=SW_); W('side',WY(YG-.12,-1),a,b,ZF,ZU,sc=SW_); [bx('frame',min(s*13.8,s*13.9),max(s*13.8,s*13.9),YG-.35,YG+.23,p,q) for p,q in zip(np.linspace(ZF,ZU,11),np.linspace(ZF,ZU,11)[1:])]; SOLID.append((a,b,YG-.12,YG,ZF,ZU,(0,0,0,0))); a,b=sorted((s*15.1,s*19.)); SOLID.append((a,b,YG,YN,ZF,1.35,(0,0,0,0)))
# oil and cooling water for the bearings, bilge suctions with their strum boxes
pipe('copper',[(-2.02,y,ZSC-1.44) for y in np.linspace(-497.,-396.2,36)],.06,8); pipe('galv',[(-2.24,y,ZSC-1.60) for y in np.linspace(-497.,-396.2,36)],.085,8); [bx('gfrm',-2.36,-1.9,y-.05,y+.05,ZSC-1.75,ZSC-1.68) for y in np.arange(-492.,-397.,6.) if min(abs(y-q) for q in YB)>2.]
def strum():
    bx('galv',-.45,.45,-.3,.3,0,.55); [flange('cast',(0,0,.55),UPZ,.15,.3,.06,6,.045,14)]
    if not LO[0]: [disc('dark',(-.36+.18*i,q*.3,.12+.12*j),(0,q,0),.035,.004,8,0.) for i in range(5) for j in range(4) for q in(1,-1)]
STR=[]
for s in(1,-1):
    for ya,yb in((-446.,-396.2),(-490.,YO2-.05)): f=lambda y:HF(y)-1.0; pipe('galv',[(s*f(ya),ya,ZF+.55)]+[(s*f(ya),ya,ZF+1.05)]+[(s*f(y),y,ZF+1.05) for y in np.linspace(ya+.4,yb,max(4,int((yb-ya)/5)))],.146,10,bend=.2,nb=3); STR.append((s*f(ya),ya,ZF,0.)); [flange('cast',(s*f(y),y,ZF+1.05),AX_,.146,.32,.05,6,.05,14) for y in np.arange(ya+9.,yb-2,14.)]
# walk beside the shaft in the after tunnel, ladder up to it, platform over the stern tube
grating(1.72,3.55,-505.5,-460.4,ZW,'y'); grating(1.72,5.6,-460.4,-458.4,ZW,'x'); ladder((4.6,-454.2),(0,-1),4.2,ZF,ZW,1.9); guard([(5.55,-458.45),(5.55,-460.35),(3.5,-460.35),(3.5,-505.4)],ZW); guard([(1.75,-458.45),(3.6,-458.45)],ZW); [bx('gfrm',1.0,3.55,y-.06,y+.06,ZW-.5,ZW-.27) for y in np.arange(-504.,-460.,5.2)]; [pipe('gfrm',[(3.4,y,ZW-.3),(3.4,y,ZF)],.06,8,cap=False) for y in np.arange(-504.,-460.,5.2) if HF(y)>3.6 and min(abs(y-q) for q in YB)>2.4]
ladder((2.62,-505.4),(0,-1),1.7,ZW,4.2,1.8); grating(-1.7,3.55,YP+.02,-507.1,4.2,'x'); grating(-1.7,1.7,-507.1,-506.6,4.2,'x'); pipe('rail',[(3.5,-505.4,ZW+3.),(3.5,-507.1,7.1),(3.5,-508.8,7.1)],.05,6)
trunk(EX0,EX1,EY0,EY1,ZF,(-8.1,-6.6,ZF,ZF+6.)); trunk(UX0,UX1,UY0,UY1,ZU); D_=(-8.1,-6.6,ZF,ZF+6.); W('side',WY(EY1+.06,1),EX0-.06,EX1+.06,ZF,ZU,[D_],sc=SW_); W('side',WX(EX0-.06,-1),YO1,EY1+.06,ZF,ZU,sc=SW_); W('side',WX(EX1+.06,1),YO1,EY1+.06,ZF,ZU,sc=SW_); lining('cast',WY(EY1+.06,1),D_[0],D_[1],ZF,D_[3],-.06,0,'lrt'); [SOLID.append((*q,ZF,ZU,(0,0,0,0))) for q in((EX0-.06,D_[0],EY1,EY1+.06),(D_[1],EX1+.06,EY1,EY1+.06),(EX0-.1,EX0,YO1,EY1),(EX1,EX1+.1,YO1,EY1))]
[bx('frame',*q,ZU-.22,ZU+.02) for q in((UX0-.06,UX0,UY0,UY1),(UX1,UX1+.06,UY0,UY1),(UX0-.06,UX1+.06,UY1,UY1+.06))]
well('fl_tun_fg',(-7.35,-449.05),[0.,-1.],1.9,2.1,[(-7.35,-446.8,ZF),(-7.35,-449.1,ZF+.2),(-7.35,-449.1,23.2),(*HEADS['tun'],23.5)]); well('fl_tua_fg',(-.05,-507.75),[0.,-1.],1.9,2.1,[(1.0,-507.7,4.2),(-.05,-507.8,4.4),(-.05,-507.8,23.2),(*HEADS['tua'],23.5)])
# ---------------- firemen's passage and pipe tunnel
PX=4.2; YD,YL,YB_=118.,215.4,220.7; LX=8.7; YS=[YD,129.,141.,153.,165.,177.,189.,201.,YL]
for a,b in zip(YS,YS[1:]): chequer(-PX,PX,a,b,0.); W('ceil',CEI(ZU),-PX,PX,a,b,sc=SW_,mx=31.); [W('side',WX(s*PX,-s),a,b,0,ZU,sc=SW_,mx=31.) for s in(1,-1)]
[stiff(WX(s*PX,-s),YD+.6,YL-.3,0,ZU,p=3.) for s in(1,-1)]; [beams(-PX,PX,y) for y in np.arange(120.,215.,3.)]
BD=WY(YD,1); W('wall',BD,-PX,PX,0,ZU,[(-.695,2.095,2.17,ZU)],sc=SW_); lining('cast',BD,-.695,2.095,2.17,ZU,-.30,0,'lrb'); bx('cast',-.70,2.10,117.68,117.98,ZU-.02,8.36); portal(WY(117.65,1),-.665,2.065,6.1,'boiler6',2.2,'open')
grating(-1.3,2.7,YD+.02,119.6,2.2,'x'); ladder((.7,121.9),(0,-1),2.3,0.,2.2,2.3); guard([(-1.25,YD+.1),(-1.25,119.55),(-.5,119.55)],2.2); guard([(1.9,119.55),(2.65,119.55),(2.65,YD+.1)],2.2); [pipe('gfrm',[(x,119.5,1.95),(x,119.5,0)],.07,8,cap=False) for x in(-1.2,2.6)]
def run_(m,x,z,r,y0,y1,fl=16.): pipe(m,[(x,y,z) for y in np.linspace(y0,y1,24)],r,14,cap=False); [flange('cast',(x,y,z),AX_,r,r+.2,.06,8,.055,18) for y in np.arange(y0+7.,y1-2.,fl)]
run_('canv',-3.42,6.85,.25,YD+.05,206.); pipe('canv',[(-3.42,205.95,6.85),(-3.42,206.9,6.85),(-2.55,209.2,7.24),(-2.55,210.2,7.24)],.25,14,bend=.5,nb=4,cap=False); run_('canv',-2.55,7.24,.25,210.15,YB_,40.); run_('canv',-3.38,5.95,.37,YD+.05,209.6); pipe('canv',[(-3.38,209.55,5.95),(-3.38,210.6,5.95),(-3.36,213.0,7.12),(-3.36,214.2,7.12)],.37,14,bend=.6,nb=4,cap=False); run_('canv',-3.36,7.12,.37,214.15,YB_,40.); run_('galv',-3.5,5.05,.10,YD+.05,208.,20.); pipe('galv',[(-3.5,207.95,5.05),(-3.5,208.7,5.05),(-PX,208.7,5.05)],.10,10,bend=.2,nb=3)
for z,r in((.72,.21),(1.30,.19),(1.86,.17),(2.38,.146)): run_('galv',3.44,z,r,YD+.05,YL-1.2,18.); turn('cast',[(r+.17,-.02),(r+.17,.07),(0,.07)],(3.44,YL-1.2,z),AX_,18)
[bx('gfrm',*sorted((s*3.05,s*3.78)),y-.05,y+.05,z-.06,z) for y in np.arange(126.,214.,9.) for s,z in((-1,6.56),(-1,5.54),(-1,4.93),(1,.48),(1,1.08),(1,1.66),(1,2.2))]; [bx('gfrm',min(s*3.72,s*3.80),max(s*3.72,s*3.80),y-.08,y+.08,a,b) for y in np.arange(126.,214.,9.) for s,a,b in((-1,4.6,7.3),(1,.1,2.8))]
def chest(n=5):
    """screw-down valves side by side on one cast chest"""
    L=.66*n; pad('cast',rr(-L/2,L/2,-.34,.34,.06),FL,0,.66,.03); pad('cast',rr(-L/2-.06,L/2+.06,-.40,.40,.06),FL,.60,.72,.02)
    for k in range(n): x=-L/2+.33+.66*k; turn('cast',[(.25,0),(.25,.07),(.17,.11),(.13,.32),(.15,.34),(.15,.42),(.04,.45)],(x,0,.72),UPZ,14); pipe('brass',[(x,0,1.15),(x,0,1.78)],.032,6); handwheel('iron',(x,0,1.74),UPZ,.25,5); [nut('nut',(x+.2*a,.2*b,.79),UPZ,.04,.05,False) for a in(1,-1) for b in(1,-1)]; pipe('galv',[(x,.02,.02),(x,.02,-.9)],.13,10,cap=False)
rep('chest',chest,[(3.35,207.6,3.0,90.),(3.35,133.,3.0,90.)],False,[(-1.7,1.7,-.45,.5,-3.,2.)]); [bx('gfrm',3.0,3.8,y+q,y+q+.08,2.62,3.0) for y in(207.6,133.) for q in(-1.5,1.42)]
STR+=[(-3.35,126.2,0.,90.),(-3.35,211.2,0.,90.),(-3.35,213.4,0.,90.)]
for y in(126.2,211.2): pipe('galv',[(-3.35,y,.5),(-3.35,y,4.2),(-3.42,y,4.2),(-3.42,y-3.,4.2) if y>200 else (-3.42,y+3.,4.2)],.125,10,bend=.2,nb=3)
pipe('galv',[(-3.35,213.4,.5),(-3.35,213.4,2.3)],.146,10); pad('cast',rr(-3.62,-3.08,213.1,213.7,.1),FL,2.2,2.75,.04); turn('cast',[(.22,0),(.22,.06),(.12,.1),(.10,.4),(.04,.44)],(-3.35,213.4,2.75),UPZ,14); pipe('steel',[(-3.0,213.4,z) for z in np.linspace(3.3,ZU,5)],.045,8,cap=False); pipe('steel',[(-3.35,213.4,3.1),(-3.35,213.4,3.4)],.04,6); pad('cast',rr(-3.5,-2.85,213.25,213.55,.05),FL,3.36,3.6,.03); turn('cast',[(.14,0),(.14,.05),(.06,.08),(.06,.3)],(-3.0,213.4,ZU),(0,0,-1),12)
rep('strum',strum,STR,False); [SOLID.append((*sorted((s*3.05,s*PX)),YD,YL,0,ZU,(0,0,0,0))) for s in(1,-1)]
# lobby at bulkhead B with both spiral stairs
chequer(-LX,LX,YL,YB_,0.); [W('side',WY(YL,1),a,b,0,ZU,sc=SW_) for a,b in((-LX,-PX),(PX,LX))]; [W('side',WX(s*LX,-s),YL,YB_,0,ZU,sc=SW_) for s in(1,-1)]; W('wall',WY(YB_,-1),-LX,LX,0,ZU,sc=SW_,mx=31.); stiff(WY(YB_,-1),-3.6,3.6,0,ZU)
for a,b,c,d in((-LX,LX,YL,215.6),(-LX,LX,220.4,YB_),(-LX,-8.6,215.6,220.4),(-3.8,3.8,215.6,220.4),(8.6,LX,215.6,220.4)): W('ceil',CEI(ZU),a,b,c,d,sc=SW_)
[beams(-3.75,3.75,y) for y in(216.,219.)]; 
def spiral_(s,a0,tot,n=13):
    cx,cy,h,dl=s*6.2,218.,8./n,tot/(n-1); c_=lambda r,t:(cx+r*math.cos(t),cy+r*math.sin(t)); pipe('iron',[(cx,cy,z) for z in np.linspace(0,8.,9)],.17,14,cap=False); turn('iron',[(.42,0),(.42,.07),(.26,.12),(.2,.3)],(cx,cy,0),UPZ,18)
    for k in range(1,n): t0,t1,z=a0+(k-1)*dl-.06,a0+k*dl+.02,k*h; ext('tread',[c_(.16,t1),c_(.16,t0)]+[c_(2.28,t) for t in np.linspace(t0,t1,5)],lambda x,y,d,z=z:(x,y,z+d),-.05,0.); [pipe('iron',[(*c_(.16,t),z-.09),(*c_(2.26,t),z-.09)],.035,5,cap=False) for t in(t0+.03,t1-.03)]; t=(t0+t1)/2; turn('iron',[(.24,-.12),(.24,.0),(.17,.02)],(cx,cy,z-.0),UPZ,14); z1=min(z+2.95,ZU-.02); z1>z+.3 and pipe('rail',[(*c_(2.2,t),z),(*c_(2.2,t),z1)],.032,6,cap=False)
    H=[(*c_(2.2,t),(t-a0)/tot*8.+h/2+2.95) for t in np.linspace(a0+dl/2,a0+tot-dl/2,40)]; pipe('rail',[p for p in H if p[2]<ZU-.02],.055,8); [bx('frame',*q,ZU-.25,8.0) for q in((cx-2.46,cx-2.4,215.54,220.46),(cx+2.4,cx+2.46,215.54,220.46),(cx-2.4,cx+2.4,215.54,215.6),(cx-2.4,cx+2.4,220.4,220.46))]
    id_='fl_spi_ot_'+('p' if s<0 else 's'); PORTALS.append(dict(c=[cx,218.,8.],u=[0.,-1.],n=[0,0,-1],w=4.8,h=4.8,to='orlop',k='well',id=id_)); K['climbs'].append(dict(id=id_,kind='spiral',to='orlop',p=[[s*2.7,218.,0]]+[[round(cx+1.34*math.cos(t),2),round(cy+1.34*math.sin(t),2),round((t-a0)/tot*8.,2)] for t in np.linspace(a0,a0+tot,20)]+[[cx,214.3,8.]])); SOLID.append((cx-.25,cx+.25,cy-.25,cy+.25,0,8.,(0,0,0,0)))
spiral_(-1,0.,1.5*PI); spiral_(1,PI,2.5*PI)
# ---------------- lamps
for y in(125.,139.,153.,167.,181.,195.,209.): hang(0.,y,ZU,165)
hang(-1.8,218.6,ZU,120); hang(1.8,217.4,ZU,120); [hang(s*8.1,216.0,ZU,60) for s in(1,-1)]
for x,y in((5.4,-401.),(-5.4,-407.),(5.4,-417.),(-5.4,-424.),(5.4,-435.),(-5.4,-441.),(5.6,-446.),(13.2,-411.),(-13.2,-411.),(12.6,-431.),(-12.6,-431.)): hang(x,y,ZU,230)
for x,y in((4.6,-453.2),(-3.6,-463.),(4.4,-472.),(-3.4,-481.),(4.2,-490.),(-2.6,-499.5),(4.0,-503.4)): hang(x,y,ZU,190)
nuts(); rep('stan',stanchion,STAN); rep('lampd',pendant,INST['lampd']); rep('wtleaf',p_leaf,INST['wtleaf']); GRP[0]='main'
claim('T',[(-30.2,YN),(30.2,YN),(23.6,-443.),(22.2,YO1),(8.3,YP),(-8.3,YP),(-22.2,YO1),(-23.6,-443.)],[(-PX-.1,117.7),(PX+.1,117.7),(PX+.1,YL-.1),(LX+.1,YL-.1),(LX+.1,YB_+.1),(-LX-.1,YB_+.1),(-LX-.1,YL-.1),(-PX-.1,YL-.1)])
E_=[(x,y,ZF+5.3) for x in(-10.,-4.5,4.5,10.) for y in(-399.,-409.,-423.,-438.)]+[(4.5,-447.,ZF+5.3),(-7.3,-445.,ZF+5.3),(4.6,-453.,ZF+5.3),(-4.6,-458.,ZF+5.3)]+[(2.6,y,ZW+5.) for y in(-462.,-475.,-488.,-503.)]+[(-7.35,-448.6,3.),(0,-507.4,7.)]+[(x,y,5.3) for x in(-2.,2.) for y in(123.,140.,160.,180.,200.,213.)]+[(0,218.,5.3),(-2.6,218.,5.),(2.6,218.,5.)]
VIEWS=dict(pas=((.9,126.,5.4),(-.3,205.,3.6),75),val=((-.6,203.4,5.4),(3.6,208.4,3.),75),spi=((1.4,211.6,5.4),(-5.6,218.4,3.4),80),sta=((-.6,216.4,5.2),(6.6,218.4,3.2),85),bdo=((-1.2,128.4,5.3),(.9,118.,3.4),75),c1=((6.8,-398.6,ZF+5.4),(-.6,-436.,-1.6),82),wing=((12.2,-404.,ZF+5.4),(17.2,-441.,-1.),80),odo=((7.2,-441.,ZF+5.4),(2.2,-451.,-1.6),80),c2=((4.6,-451.9,ZF+5.4),(.6,-480.,.2),85),wlk=((2.65,-466.,ZW+5.2),(.8,-507.,2.2),80),end=((2.65,-499.6,ZW+5.2),(-.6,-508.,4.0),85))
if __name__=='__main__': finish('tunnels',E_,VIEWS,[(0,165,4.5),(0,217.5,4.),(6,-420,0.),(4,-470,2.)],None,sky=((0,0,0),0.),exposure=1.6,extra=dict(far=140,bg='#0b0a09',climbs=K['climbs'],drops=K['drop']))
