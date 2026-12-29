"""Third class cabin with four berths, after Byron's photograph of Olympic's, 1911. The passage outside is a best guess.
X across the cabin, Y from the door (0) to the far wall, Z up from the floor."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
rs=np.random.default_rng(3); X1=3.75; Y1=7.5; HC=8.1
mat('white',tex='c_white.jpg',nrm='c_enamel_n.png',rough=.38,ns=.25,lm=True,bakecol=(.70,.69,.66)); mat('trim',(.70,.69,.655),.38); mat('bolt',(.68,.67,.64),.4); mat('floor',tex='c_lino.jpg',rough=.42,lm=True,bakecol=(.10,.036,.025)); mat('board',tex='c_walnut.jpg',rough=.4,bakecol=(.05,.024,.013),web=dict(cut=.8,tint=(.42,.38,.36))); mat('check',tex='c_check.jpg',nrm='c_linen_n.png',rough=.9,ns=.6,bakecol=(.42,.42,.44),web=dict(cut=.5)); mat('linen',tex='c_linen.jpg',nrm='c_linen_n.png',rough=.9,ns=.7,bakecol=(.75,.74,.70),web=dict(cut=.5)); mat('towel',(.80,.79,.75),.95,two=True); mat('cover',tex='c_cover.jpg',rough=.95,bakecol=(.05,.05,.055),web=dict(cut=.6)); mat('china',(.86,.86,.84),.10); mat('slate',(.035,.030,.028),.45); mat('steel',(.55,.54,.52),.28,.9); mat('brass',(.66,.46,.2),.3,1.); mat('mirror',(.62,.64,.64),.03,1.); mat('dark',(.014,.012,.012),.7); mat('glass',(.70,.76,.75),.05); mat('bulb',(1,.84,.62),.4,emit=9.,two=True); mat('hook',(.03,.028,.026),.4,.6); mat('rug',(.10,.03,.03),.9)
D=(-1.2,1.2,.04,6.5)
# floors, ceilings, walls
rect('floor',lambda u,v,d:(u,v,0.),-X1,X1,0,Y1,sc=(4,4)); rect('floor',lambda u,v,d:(u,v,0.),-16,16,-5.2,0,sc=(4,4))
rect('white',lambda u,v,d:(u,v,HC),-X1,X1,0,Y1,sc=(4,4)); rect('white',lambda u,v,d:(u,v,HC),-16,16,-5.2,0,sc=(4,4))
def panels(F,u0,u1,n,v0=.5,v1=6.7,top=None,d=0.):
    w=(u1-u0)/n
    for i in range(n): a,b=u0+w*i+.13,u0+w*(i+1)-.13; frame('trim',F,a,b,v0,v1,[(0,d),(.0,d+.05),(.05,d+.05),(.09,d+.0)])
for s in(-1,1):
    F=WX(s*X1,-s); rect('white',F,0,Y1,0,HC,sc=(4,4)); panels(F,.1,Y1-.1,8,.4,3.9); panels(F,.1,Y1-.1,8,4.4,6.9); slab('trim',F,0,Y1,7.1,7.35,0,.09)
F=WY(Y1,-1); rect('white',F,-X1,X1,0,HC,sc=(4,4))
# far wall: panelling to the left, a riveted steel casing leaning across the right
for a,b in((-3.55,-2.95),(-2.72,-1.72),(-1.44,-.42)): 
    frame('trim',F,a,b,.4,6.55,[(0,0),(0,.05),(.05,.05),(.09,0)])
P=[(-.12,.4),(.42,.4),(.42,3.9),(.86,6.45),(-.12,6.45)]; ring('trim',F,P,[(0,0),(0,.05),(.05,.05),(.09,0)]); slab('trim',F,-X1,1.05,6.78,7.02,0,.14); slab('trim',F,-X1,1.05,7.05,7.12,0,.05)
CS=[(.62,0),(X1,0),(X1,7.05),(1.15,7.05),(.62,4.2)]; poly('white',F,CS,.16,(4,4)); add('trim',[F(*p,q) for p in((.62,0),(.62,4.2),(1.15,7.05)) for q in(0,.16)],[(0,1,3,2),(2,3,5,4)],[[(0,0)]*4]*2)
rivets('bolt',F,[(.80,z) for z in np.arange(.5,4.3,.52)]+[(.80+.186*(z-4.2),z) for z in np.arange(4.6,7.,.45)]+[(1.75,z) for z in np.arange(.6,7,.40)]+[(3.2,z) for z in np.arange(.6,7,.40)],.055,.16)
# riveted deck beam above, louvred trunk to the left
box('white',-X1,X1,Y1-1.35,Y1,7.12,7.2,skip='-x,+x'); box('white',-X1,X1,Y1-1.45,Y1-1.33,6.98,HC,skip='-x,+x'); box('trim',-X1,X1,Y1-1.9,Y1-1.0,6.92,7.0,skip='-x,+x'); G=WY(Y1-1.45,-1); rivets('bolt',G,[(x,7.18) for x in np.arange(-3.6,3.7,.34)],.055); B_=lambda u,v,d:(u,v,6.92-d); rivets('bolt',B_,[(x,y) for x in np.arange(-3.6,3.7,.34) for y in(Y1-1.78,Y1-1.14)],.055)
for y in np.arange(.5,5.6,.62): add('trim',[(x,y+dy,z) for x in(-X1,-1.5) for dy,z in((0,7.55),(.42,7.3),(.45,7.36),(.03,7.62))],[(0,1,2,3)[::-1],(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[[(0,0)]*4]*6)
for x in(-1.5,-X1+.05): box('trim',x-.06,x+.06,.2,Y1-1.45,7.2,7.75)
tube('trim',[(1.9,0,7.75),(1.9,Y1-1.45,7.75)],.16,10); tube('trim',[(2.4,0,7.85),(2.4,Y1-1.45,7.85)],.09,8)
# ---------------- berths
def mattress(m,x0,x1,y0,y1,z0,z1,lump=.05,skirt=0.):
    U=np.linspace(0,1,13); V=np.linspace(0,1,23); P=[]; R=rs.random((13,23))
    for i,u in enumerate(U):
        r=[]
        for j,v in enumerate(V): e=min(1,6*min(u,1-u))**.5*min(1,14*min(v,1-v))**.5; r.append((x0+(x1-x0)*u,y0+(y1-y0)*v,z0+(z1-z0)*e+lump*(R[i,j]-.5)*e+.02*math.sin(v*17+u*5)*e))
        P.append(r)
    grid(m,P,[[(p[0]/2,p[1]/2) for p in r] for r in P])
def pillow(m,cx,cy,z,w,l,h,sc=1.,tilt=.25):
    n=17; g=lambda a:np.sign(a)*(1-(1-abs(a))**1.0); P=[];Q=[]
    for i in range(n):
        r=[];q=[]
        for j in range(n):
            a,b=i/8-1,j/8-1; e=max(0,(1-a**4))**.55*max(0,(1-b**4))**.55; k=1+.07*(abs(a*b)**3); wr=.035*math.sin(a*9+b*4)*(1-e)+.02*math.sin(b*13-a*3); x,y=cx+a*w/2*k,cy+b*l/2*k; z_=z+tilt*(b+1)*l*.25; r.append((x,y,z_+h*.62*e+wr)); q.append((x,y,z_-h*.38*e))
        P.append(r);Q.append(q)
    U=[[(i/(n-1)*w/sc,j/(n-1)*l/sc) for j in range(n)] for i in range(n)]; grid(m,P,U); grid(m,Q,U,flip=True)
def berth(s,z,up):
    xi,xo=s*1.48,s*(X1-.04); a,b=sorted((xi,xo)); y0,y1=1.05,Y1-(.0 if s<0 else .17)
    z1=z+.95 if up else z+1.15; H=WX(xi,-s); 
    slab('board',H,y0,y1-.02,z,z1,-.09,0.,sc=(1.5,3),turn=True) if 0 else slab('board',H,y0,y1-.02,z,z1,-.09,0.); tube('board',[(xi-s*.0+s*.045,y0,z1),(xi+s*.045,y1-.02,z1)],.055,8)
    box('board',a,b,y0,y0+.09,z,z1+.25); box('trim',a,b,y0,y1,z,z+.10); 
    if up: [box('trim',*sorted((xi-s*.05,xi+s*.14)),y-.10,y+.10,z-.22,z1-.0) for y in(y1-.14,y0+.12)]; [tube('steel',[(xi+s*.05,y,z1),(xo,y+(.0),HC-.6)],.035,6) for y in(y0+.25,)]
    else: box('dark',a+.08,b-.08,y0+.1,y1,0,z); [box('board',*sorted((xi,xi+s*.16)),y-.08,y+.08,0,z) for y in(y0+.08,y1-.12)]
    zt=z1-.12; mattress('linen',a+.10,b-.03,y0+.1,y1-.03,zt-.35,zt+.10); mattress('cover',a+.08,b-.02,y0+.1,y1-2.25,zt-.30,zt+.20,.03); mattress('linen',a+.075,b-.015,y1-2.95,y1-1.75,zt-.30,zt+.26,.025); pillow('check',(a+b)/2,y1-.78,zt+.22,1.98,1.35,.50)
for s in(-1,1): berth(s,.62,False); berth(s,4.0,True)
# steps up to the top berth
for s in(1,): 
    x=s*1.40; [tube('steel',[(x,y,0.0),(x,y,4.95)],.045,8) for y in(1.35,2.25)]; [tube('steel',[(x,1.35,z),(x,2.25,z)],.045,8) for z in(1.0,1.95,2.9,3.85)]
# ---------------- folding washstand with its water tank
cx=-.10; BP=[(cx+u,v) for u,v in crom([(-.68,1.95),(-.70,3.),(-.72,4.05),(-.60,4.42),(-.35,4.52),(0,4.52),(.35,4.52),(.60,4.42),(.72,4.05),(.70,3.),(.68,1.95)],3)]; poly('slate',F,BP,.17); ring('slate',F,BP,[(0,0.),(0,.17)]) if 0 else grid('slate',[[F(*p,d) for d in(0,.17)] for p in BP],[[(0,0)]*2]*len(BP))
def loft(m,rows,flip=False): grid(m,rows,[[(0,0)]*len(rows[0])]*len(rows),flip=flip)
def bowsec(z,w,dp,n=17,b=.17): return [F(cx+w*math.sin(t)*(1. if abs(math.sin(t))<.999 else 1),z,b+dp*max(0,math.cos(t))**.38) for t in np.linspace(-math.pi/2,math.pi/2,n)]
loft('china',[bowsec(z,w,d) for z,w,d in((3.42,.40,.0),(3.42,.44,.30),(3.48,.50,.36),(3.62,.55,.42),(3.95,.60,.50),(4.05,.61,.50),(4.07,.66,.56),(4.17,.66,.56),(4.19,.62,.52),(4.19,.3,.2),(4.19,.05,.0))])
for u in(-.38,0,.38): lathe('china',[(0,0),(.12,0),(.13,.03),(.11,.14),(0,.14)],F(cx+u,4.19,.40),12)
for u,h in((-.38,.38),(.38,.38),(0,.36)): lathe('glass',[(0,.10),(.085,.10),(.105,h),(.095,h),(.078,.14),(0,.14)],F(cx+u,4.2,.40),14)
def fan_(u,sg):   # towel folded to a fan in the glass
    P=[]
    for k in range(19): a=math.radians(-78+156*k/18); w=.05*(-1)**k; P.append([F(cx+u+r*math.sin(a)*1.05+sg*.02,4.50+r*math.cos(a)*(1.0)+(-.10*(abs(a)>1.1)*r),.40+w*(r*2.2+.15)+r*.10) for r in(.03,.18,.34,.50,.58+.03*math.sin(k*1.7))])
    grid('towel',P,[[(0,0)]*5]*19)
fan_(-.38,-1); fan_(.38,1)
tube('steel',[F(cx,3.42,.38),F(cx,3.05,.38),F(cx-.02,2.88,.42)],.028,6); tube('steel',[F(cx-.09,3.14,.44),F(cx+.09,3.14,.44)],.022,6); ball('steel',F(cx,3.14,.40),.05)
# basin
def ell(z,w,d,n=29,b=.17): return [F(cx+w*math.sin(t),z,b+.03+(d+(n0:=max(0.,1.28-d)))/2+(d-n0)/2*math.cos(t)) for t in np.linspace(-math.pi,math.pi,n)]
loft('china',[ell(z,w,d) for z,w,d in((1.35,.10,.72),(1.40,.24,.86),(1.62,.34,.98),(1.86,.50,1.12),(2.10,.62,1.28),(2.16,.72,1.40),(2.34,.73,1.42),(2.40,.70,1.38),(2.41,.64,1.28),(2.33,.58,1.16),(2.12,.46,1.06),(1.98,.28,.90),(1.95,.03,.67))]); slab('china',F,cx-.66,cx+.66,2.16,2.62,.17,.30); ball('steel',F(cx,1.965,.67),(.05,.05,.02)); tube('steel',[F(cx+.42,2.50,.32),F(cx+.36,2.36,.52),F(cx+.24,2.10,.62)],.012,4); ball('dark',F(cx+.23,2.09,.62),.045)
loft('trim',[ell(z,w,d) for z,w,d in((.90,.06,.70),(1.0,.18,.80),(1.36,.22,.86))]); tube('steel',[F(cx,.95,.67),F(cx,.02,.67)],.05,8)
# towels at each side
for s in(-1,1):
    P=[]
    for k in range(9):
        t=k/8; P.append([F(cx+s*(.72+q*(.10+.42*t)),3.55-2.05*t*(1-.10*q)-.10*math.sin(q*3)*t,.20+.05*math.sin(q*14+s)*(.3+t)+.05) for q in np.linspace(0,1,13)])
    grid('towel',P,[[(0,0)]*13]*9)
# mirror
slab('dark',F,cx-.30,cx+.32,4.78,5.86,.05,.12); rect('mirror',F,cx-.23,cx+.25,4.85,5.79,.125); tube('hook',[F(cx,5.86,.08),F(cx,5.95,.05)],.02,5)
for u,z in((-1.05,5.42),): slab('hook',F,u-.05,u+.05,z-.10,z+.10,0,.04); [tube('hook',[F(u,z+a,.03),F(u+b*.5,z+a-.05,.16),F(u+b,z+a+.03,.18)],.022,5) for a,b in((.05,-.07),(.05,.07),(-.05,0))]
for x,y in((-3.3,1.6),(3.3,1.6)): 
    H=WX(math.copysign(X1,x),-math.copysign(1,x))
    for q in(.35,.75): slab('hook',H,q-.05,q+.05,5.5,5.7,0,.04); tube('hook',[H(q,5.6,.03),H(q,5.5,.2),H(q,5.6,.24)],.025,5)
# lamp
lathe('trim',[(0,0),(.36,0),(.36,-.07),(.22,-.12)],(0,3.1,HC),18); lathe('brass',[(.24,-.05),(.27,-.12),(.24,-.16)],(0,3.1,HC),18); ball('bulb',(0,3.1,HC-.24),(.17,.17,.19),n=8,m=12); lamp(0,3.1,HC-.75,360,(1,.86,.66),.16)
# ---------------- door wall, both sides, and the passage
for Y,s,x0,x1 in((0,1,-X1,X1),(-.12,-1,-16,16)):
    G=WY(Y,s); hs=[D] ; wallr('white',G,x0,x1,0,HC,hs,sc=(4,4)); frame('trim',G,D[0]-.2,D[1]+.2,D[2]-.04,D[3]+.2,[(0,0),(0,.09),(.2,.07),(.2,0)])
jamb('trim',WY(0,1),*D,0,-.12)
G=WY(-.12,-1)
def leaf(G,u0,u1,d=0.): slab('white',G,u0,u1,.06,6.45,d,d+.10); [frame('trim',G,a,b,c,e,[(0,d+.10),(0,d+.13),(.05,d+.13),(.08,d+.10)]) for a,b in((u0+.25,(u0+u1)/2-.1),((u0+u1)/2+.1,u1-.25)) for c,e in((.5,2.9),(3.4,6.1))]; ball('brass',G(u0+.14,3.15,d+.2),.09); slab('brass',G,u0+.07,u0+.21,2.95,3.4,d+.1,d+.115)
leaf(G,D[0]-2.55,D[0]-.12,.10)       # our door, folded back against the wall
pass
for x in(-11.5,8.,13.): leaf(G,x-1.2,x+1.2,-.03); frame('trim',G,x-1.4,x+1.4,0,6.7,[(0,0),(0,.10),(.18,.08),(.18,0)])
H=WY(-5.2,1); rect('white',H,-16,16,0,HC,sc=(4,4))
for x in(-12,-5.4,5.4,12): leaf(H,x-1.2,x+1.2,-.03); frame('trim',H,x-1.4,x+1.4,0,6.7,[(0,0),(0,.10),(.18,.08),(.18,0)])
for W_ in(G,H): slab('board',W_,-16 if W_ is H else 2.6,16,3.2,3.42,.02,.13) if 0 else None
for x in(-16,16): rect('white',WX(x,-1 if x>0 else 1),-5.2,-.12,0,HC,sc=(4,4))
for x in(-15.8,15.8): leaf(WX(x,-1 if x>0 else 1),-3.9,-1.4,-.2)
for a,b in((-16,-13),(-10,-7),(-4,4),(7,10.5),(13.6,16)): 
    tube('board',[H(a+.1,3.3,.26),H(b-.1,3.3,.26)],.07,8); [tube('brass',[H(x,3.3,.26),H(x,3.3,0)],.035,6) for x in(a+.4,b-.4)]
for y in(-1.0,-1.5,-4.4): tube('trim',[(x,y,HC-.45) for x in(-16,0,16)],.13 if y>-4 else .2,10)
for x in np.arange(-14,15,4.): box('trim',x-.05,x+.05,-5.2,-.12,HC-.32,HC); box('trim',x-.25,x+.25,-5.2,-.12,HC-.36,HC-.30); 
for x in(-10,0,10): lathe('trim',[(0,0),(.36,0),(.36,-.07),(.22,-.12)],(x,-2.9,HC-.3),18); ball('bulb',(x,-2.9,HC-.52),(.17,.17,.19),n=8,m=12); lamp(x,-2.9,HC-1.05,260,(1,.86,.66),.16)
eyes=[(x,y,z) for x in(-.8,0,.8) for y in(.6,2,4,5.8) for z in(1.6,3.2,5.4,6.6)]+[(s*2.6,y,z) for s in(-1,1) for y in(1.6,3.5,5.5) for z in(3.2,6.2)]+[(x,y,z) for x in(-14,-10,-6,-2,2,6,10,14) for y in(-1.6,-3.9) for z in(1.5,4,6.4)]+[(0,-.06,4),(0,y,7.4) if (y:=4.) else 0]
VIEWS=dict(byron=((.05,1.2,4.75),(-.02,7.5,3.55),78),back=((.2,6.2,5.3),(-.3,0,4.2),80),wash=((.1,4.4,5.),(-.1,7.5,3.4),62),pass_=((-9,-2.7,5.3),(6,-2.2,4.4),70),bunk=((-.4,2.2,5.2),(3.2,6.6,3.),74),door=((.6,-4.4,5.3),(-.2,3,4.),70))
if __name__=='__main__': finish('third',eyes,VIEWS,[(0,3.4,4.6),(0,-2.7,4.6)],lambda:walkgrid(-15.5,15.5,-5,7.4,(0,-2.6,0),N=4,rad=.62,skip=('towel',),step=.4,layers=1),sky=((0,0,0),0.),res=2048,exposure=.8)
