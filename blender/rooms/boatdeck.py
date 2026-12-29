"""The Boat Deck, whole length, with the bridge and a simpler bow and stern to look out on. X starboard, Y forward from the staircase's forward bulkhead, Z above the Boat Deck.
Layout measured from The Shipbuilder 1911, Plate III (.4637 ft per plan pixel); fittings from period photographs."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
rs=np.random.default_rng(4)
FAR=dict(cut=30.); 
mat('plank',tex='d_plank.jpg',nrm='d_plank_n.png',rough=.72,ns=.7,lm=True,bakecol=(.45,.36,.26)); mat('fardeck',tex='d_plank.jpg',nrm='d_plank_n.png',ns=.7,rough=.75,web=dict(cut=5.),bakecol=(.45,.36,.26))
mat('white',tex='d_steel.jpg',nrm='d_steel_n.png',rough=.42,ns=.5,lm=True,bakecol=(.8,.79,.75)); mat('paint',(.80,.79,.75),.40); mat('roof',(.44,.42,.37),.8,lm=True); mat('farwhite',(.78,.77,.73),.5,web=dict(cut=7.)); mat('hull',(.018,.018,.020),.42,web=FAR); mat('gold',(.62,.42,.12),.4,.3,web=FAR)
mat('buff',tex='d_funnel.jpg',nrm='d_funnel_n.png',rough=.5,ns=.7,web=dict(cut=6.),bakecol=(.6,.34,.13)); mat('fblack',(.022,.021,.020),.6,web=dict(cut=6.)); mat('mast',(.55,.33,.14),.55,web=FAR)
mat('boat',(.80,.79,.75),.45,web=dict(cut=2.6,sharp=30)); mat('name',tex='d_name.jpg',rough=.45,bakecol=(.75,.7,.68)); mat('sign',tex='d_sign.jpg',rough=.4,bakecol=(.75,.74,.7)); mat('canvas',(.66,.63,.55),.9,web=dict(cut=2.6,sharp=60))
mat('rope',(.30,.235,.15),.95,web=dict(cut=6.)); mat('wire',(.10,.10,.10),.5,.5,web=dict(cut=14.,spp=60)); mat('teak',(.20,.10,.045),.5); mat('teakw',(.24,.13,.06),.55); mat('iron',(.03,.03,.03),.5,.4); mat('steelg',(.22,.22,.22),.4,.7); mat('brass',(.72,.53,.27),.28,1.)
mat('glass',(.035,.05,.06),.06,0,two=True,bakecol=(.05,.05,.05)); mat('lampg',(.75,.76,.72),.25); mat('grate',(.10,.09,.08),.7); mat('red',(.55,.03,.02),.3); mat('green',(.02,.30,.10),.3); mat('sea',(.03,.075,.10),.25,web=dict(noexport=1)); mat('dial',tex='d_dial.jpg',rough=.35,bakecol=(.7,.68,.6))
FL=lambda z:(lambda u,v,d:(u,v,z+d))
RAILSKIP=[]
def wire(p,q,r=.045,n=1,sag=0.,m='wire',seg=4):
    p,q=np.array(p,float),np.array(q,float); t=np.linspace(0,1,n+1)[:,None]; P=p+(q-p)*t; P[:,2]-=sag*4*(t*(1-t))[:,0]; tube(m,P,r,seg,cap=False)
def rail(pts,z=0.,h=3.5,bars=(1.25,2.4),m='paint',gap=5.,top=.075,cap=None):
    """stanchions with three bars along a polyline"""
    P=[np.array(p,float) for p in pts]
    for a,b in zip(P,P[1:]):
        l=np.linalg.norm(b-a); n=max(1,round(l/gap)); ts=np.linspace(0,1,n+1)
        for t in ts: q=a+(b-a)*t; tube(m,[(*q,z),(*q,z+h)],.055,6,cap=False); ball(m,(*q,z+h),.10,n=4,m=6)
        for k,b_ in enumerate((*bars,h)): 
            c=cap if (cap and k==len(bars)) else m; tube(c,[(*a,z+b_),(*b,z+b_)],(.13 if c!=m else top) if k==len(bars) else .04,6,cap=False)
def rrect(x0,x1,y0,y1,r=1.,n=5,corners=(1,1,1,1)):
    P=[]
    for (cx,cy,a0),on in zip(((x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180),(x1-r,y0+r,270)),corners):
        if on: P+=[(cx+r*math.cos(math.radians(a0+90*k/n)),cy+r*math.sin(math.radians(a0+90*k/n))) for k in range(n+1)]
        else: P.append({0:(x1,y1),90:(x0,y1),180:(x0,y0),270:(x1,y0)}[a0])
    return P
def cornice(P,z,m='paint'): sweep(m,[(*p,z) for p in P[::-1]],[(0,-.55),(-.12,-.50),(-.35,-.28),(-.52,-.22),(-.52,.10),(-.42,.18),(0,.18)],closed=True)
def house(x0,x1,y0,y1,z,h,win=(),roofrail=True,skirt=True,plinth=1.6):
    """deckhouse: walls, roof, cornice. win: list of (side, centre, kind)"""
    t=z+h; W=dict(s=WX(x1,1),p=WX(x0,-1),f=WY(y1,1),a=WY(y0,-1))
    for k,(a,b) in dict(s=(y0,y1),p=(y0,y1),f=(x0,x1),a=(x0,x1)).items():
        n=max(1,round((b-a)/24)); e=np.linspace(a,b,n+1); [rect('white',W[k],e[i],e[i+1],z,t,0,sc=(8,10)) for i in range(n)]
        if skirt: slab('paint',W[k],a-.04,b+.04,z,z+plinth,0,.05)
    n=max(1,round((y1-y0)/24)); e=np.linspace(y0,y1,n+1); [rect('roof',FL(t),x0,x1,e[i],e[i+1],.1) for i in range(n)]; cornice([(x1,y1),(x0,y1),(x0,y0),(x1,y0)],t)
    if roofrail: rail([(x1-.3,y1-.3),(x0+.3,y1-.3),(x0+.3,y0+.3),(x1-.3,y0+.3),(x1-.3,y1-.3)],t+.1,3.2,(1.6,),gap=6.)
    for s,c,k in win: KIND[k](W[s],c,z)
def archwin(F,c,z,w=1.25,v0=2.3,h=5.2):
    P=arch(c,z+v0,w,h,10); poly('glass',F,P,.03); ring('iron',F,P,[(-.22,0),(-.22,.10),(-.05,.13),(.10,.10),(.10,.03)])
    for u in(-.42,.42): slab('iron',F,c+u-.05,c+u+.05,z+v0,z+v0+h+w*.55,.03,.08)
    for k in range(4): slab('iron',F,c-w,c+w,z+v0+h*(k+1)/4-.05,z+v0+h*(k+1)/4+.05,.03,.08)
    for a in(60,120): u,v=c+w*math.cos(math.radians(a)),z+v0+h+w*math.sin(math.radians(a)); tube('iron',[F(c+.42*(1 if a<90 else -1),z+v0+h+.35,.06),F(u,v,.06)],.045,4,cap=False)
def sashwin(F,c,z,w=.85,v0=3.3,h=3.9):
    slab('iron',F,c-w-.14,c+w+.14,z+v0-.12,z+v0+h+.12,0,.12); rect('glass',F,c-w,c+w,z+v0,z+v0+h*.64,.15); rect('glass',F,c-w,c+w,z+v0+h*.70,z+v0+h,.15); [slab('iron',F,c+q-.07,c+q+.07,z+v0-.12,z+v0+h+.12,.12,.19) for q in(-w-.07,w+.07)]; [slab('iron',F,c-w-.14,c+w+.14,z+v0+q-.07,z+v0+q+.07,.12,.19) for q in(-.05,h*.67,h+.05)]
def door(F,c,z,w=1.35,h=6.7,m='teak'):
    slab(m,F,c-w,c+w,z+.35,z+h,0,.10); frame('paint',F,c-w,c+w,z+.35,z+h,[(-.22,0),(-.22,.16),(0,.18),(0,.1)]); slab('steelg',F,c-w-.2,c+w+.2,z+.12,z+.35,0,.35)
    for a,b in((1.0,2.9),(3.3,5.9)): frame(m,F,c-w+.3,c+w-.3,z+a,z+b,[(0,.10),(.05,.17),(.14,.17),(.2,.10)])
    ball('brass',F(c+w-.22,z+3.2,.2),.09)
def lampb(F,c,z,v=7.3):
    p=[F(c+q*math.cos(a),z+v+q*math.sin(a),d) for a in np.linspace(0,2*np.pi,15) for q,d in((.46,0),(.46,.32),(.36,.40),(.30,.52),(0.02,.60))]; p=np.array(p).reshape(15,5,3); grid('paint',p[:,:3],[[(0,0)]*3]*15); grid('lampg',p[:,2:],[[(0,0)]*3]*15)
def port(F,c,z,v=5.4,r=.5):
    C=[(c+r*math.cos(a),z+v+r*math.sin(a)) for a in np.linspace(0,2*np.pi,19)]; poly('glass',F,C[:-1],.03); tube('brass',[F(*q,.05) for q in C],.075,6,cap=False)
def louvre(F,c,z,v=2.,w=1.6,h=3.):
    slab('grate',F,c-w,c+w,z+v,z+v+h,0,.03); frame('paint',F,c-w,c+w,z+v,z+v+h,[(-.12,0),(-.12,.12),(0,.12),(0,.03)]); [slab('paint',F,c-w,c+w,z+v+q,z+v+q+.12,.03,.12) for q in np.arange(.15,h-.1,.33)]
KIND=dict(arch=archwin,sash=sashwin,door=door,lamp=lampb,port=port,louvre=louvre)
# ---------------- plan
OX=22.9; HO=9.4
SK=[(-OX,OX,0,85.6),(-28,28,-33,0),(-10.4,27.8,-79.8,-33),(-10.4,10.4,-194.7,-149.8),(-22,-10.4,-178,-165),(10.4,22,-184,-171),(-23,23,-230,-207),(-10.4,10.4,-256,-230),(-10,10,-361,-334)]
RD=[(-29,29,-164.6,-63.5),(-28,28,-330,-264)]; RH=3.1
BX=46.3; nose=lambda x:111+9.9*(lambda t:t*t*(3-2*t))(min(1,max(0,(46.3-abs(x))/30)))
cutd=lambda x0,x1,y0,y1,z,holes:[wallr('plank',FL(z),x0,x1,a,min(a+24,y1),[h for h in holes if h[2]<min(a+24,y1) and h[3]>a],sc=(8,24)) for a in np.arange(y0,y1-.01,24)]
cutd(-BX,BX,-360,108,0,SK+RD); cutd(-32,32,-375.6,-360,0,SK)
xs=np.linspace(-BX,BX,25)
for a,b in zip(xs,xs[1:]): quad('plank',[(a,108,0),(b,108,0),(b,nose(b),0),(a,nose(a),0)],[(a/8,4.5),(b/8,4.5),(b/8,nose(b)/24),(a/8,nose(a)/24)])
# raised roofs over the lounge and the smoking room
for x0,x1,y0,y1 in RD:
    P=rrect(x0,x1,y0,y1,3.); cutd(x0+3,x1-3,y0,y1,RH,SK); [cutd(a,b,y0+3,y1-3,RH,SK) for a,b in((x0,x0+3),(x1-3,x1))]
    for cx,cy,a0 in((x1-3,y1-3,0),(x0+3,y1-3,90),(x0+3,y0+3,180),(x1-3,y0+3,270)): Q=[(cx,cy)]+[(cx+3*math.cos(math.radians(a0+q)),cy+3*math.sin(math.radians(a0+q))) for q in range(0,91,15)]; poly('plank',FL(RH),Q,0,(8,24))
    path=P+[P[0]]
    for a,b in zip(path,path[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,round(L/22)); 
        for k in range(n): p=[a[j]+(b[j]-a[j])*k/n for j in(0,1)]; q=[a[j]+(b[j]-a[j])*(k+1)/n for j in(0,1)]; quad('white',[(*p,0),(*q,0),(*q,RH),(*p,RH)],[(k*L/n/8,0),((k+1)*L/n/8,0),((k+1)*L/n/8,.31),(k*L/n/8,.31)])
    sweep('paint',[(*p,RH) for p in P[::-1]],[(0,-.45),(-.10,-.42),(-.22,-.20),(-.30,-.15),(-.30,.06),(-.2,.12),(.25,.12),(.25,0)],closed=True)
def steps(x,y,dx,dy,w=2.6,n=4,H=RH,z0=0.,g=.62):
    """steep steel steps up to a raised deck; (dx,dy) points up the stair, (x,y) is the head, H the climb from z0, g the going"""
    s=(-dy,dx); T=max(.42,g*.68)
    for i in range(n): 
        z=z0+H*(i+1)/(n+1); c=(x-dx*(n-i)*g,y-dy*(n-i)*g); a=[(c[0]+s[0]*q*w/2+dx*e,c[1]+s[1]*q*w/2+dy*e) for q,e in((-1,-T),(1,-T),(1,T),(-1,T))]; X=[p[0] for p in a]; Y=[p[1] for p in a]; box('teakw',min(X),max(X),min(Y),max(Y),z-.12,z)
    for q in(-1,1):
        o=(s[0]*q*w/2,s[1]*q*w/2); lo=(x-dx*(n+.55)*g+o[0],y-dy*(n+.55)*g+o[1]); hi=(x+o[0],y+o[1]); 
        V=[(*lo,z0),(lo[0]+dx*.62,lo[1]+dy*.62,z0),(*hi,z0+H-.5),(*hi,z0+H)]; [add('paint',[(v[0]+s[0]*e,v[1]+s[1]*e,v[2]) for v in V],[(0,1,2,3)],[[(0,0)]*4]) for e in(-.05,.05)]
        tube('paint',[(*lo,z0),(*lo,z0+3.0),(hi[0],hi[1],z0+H+3.3)]+([] if n<5 else [(hi[0]+dx*.3,hi[1]+dy*.3,z0+H+3.3),(hi[0]+dx*.3,hi[1]+dy*.3,z0+H)]),.07,6)
def rungs(x,y,z0,z1,nx,ny,w=.72,top=3.2):
    """vertical iron ladder; (nx,ny) points from the ladder to the climber"""
    s=(-ny,nx)
    for q in(-w,w):
        a=(x+s[0]*q,y+s[1]*q); tube('paint',[(*a,z0),(*a,z1),(*a,z1+top*.8),(a[0]-nx*.35,a[1]-ny*.35,z1+top),(a[0]-nx*1.2,a[1]-ny*1.2,z1+top),(a[0]-nx*1.5,a[1]-ny*1.5,z1+top*.8),(a[0]-nx*1.5,a[1]-ny*1.5,z1)] if top else [(*a,z0),(*a,z1)],.075,6)
        for z in np.arange(z0+2.,z1,6.): tube('paint',[(*a,z),(a[0]-nx*.45,a[1]-ny*.45,z)],.05,5,cap=False)
    n=int(round((z1-z0)/1.)); [tube('iron',[(x-s[0]*w,y-s[1]*w,z0+(z1-z0)*k/n),(x+s[0]*w,y+s[1]*w,z0+(z1-z0)*k/n)],.055,6,cap=False) for k in range(1,n+1)]
# railings of the raised roofs, with gaps for the steps
A=RD[0]; e=.45
STEP=[]
def railgap(P,z,gaps,**k):
    for a,b in zip(P,P[1:]):
        a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); u=(b-a)/L; cuts=[0.]
        for g in gaps:
            t=(np.array(g[:2])-a)@u; off=np.linalg.norm(a+u*t-np.array(g[:2]))
            if off<1.2 and 0<t<L: cuts+=[t-1.45,t+1.45]
        cuts.append(L)
        for i in range(0,len(cuts),2):
            if cuts[i+1]-cuts[i]>.5: rail([a+u*cuts[i],a+u*cuts[i+1]],z,**k)
G1=[(29,-90,-1,0),(29,-140,-1,0),(-29,-90,1,0),(-29,-140,1,0),(18,-164.6,0,1),(-18,-164.6,0,1),(-18,-63.5,0,-1)]; G2=[(17,-330,0,1),(-17,-330,0,1),(17,-264,0,-1),(-17,-264,0,-1)]
for (x0,x1,y0,y1),G in((RD[0],G1),(RD[1],G2)): railgap([(x1-e,y1-e),(x0+e,y1-e),(x0+e,y0+e),(x1-e,y0+e),(x1-e,y1-e)] if x1<29 else [(27.8,-79.8),(x1-e,-79.8),(x1-e,y0+e),(x0+e,y0+e),(x0+e,y1-e),(-10.4,y1-e)],RH+.1,G,h=3.3,bars=(1.7,)); [steps(*g) for g in G]
# ---------------- deckhouses
so=[('s',c,'sash') for c in np.arange(6,82,7.6)]+[('p',c,'sash') for c in np.arange(6,82,7.6)]+[(k,c,'lamp') for k in'sp' for c in(17.4,40.2,63.)]
so=[w for w in so if not(w[0]=='s' and abs(w[1]-28.8)<2)]+[('s',28.8,'door'),('p',70.6,'door')]; so=[w for w in so if not(w[0]=='p' and w[2]=='sash' and abs(w[1]-70.6)<4)]
house(-OX,OX,0,85.6,0,HO,so,roofrail=False); railgap([(OX-.3,85.3),(-OX+.3,85.3),(-OX+.3,.3),(OX-.3,.3),(OX-.3,85.3)],HO+.1,[(OX,47.8),(-OX,47.8)],h=3.2,bars=(1.6,),gap=6.); [rungs(s_*(OX+.45),47.8,0,HO+.1,s_,0) for s_ in(1,-1)]
b7=33/7; sw=[-(i+.5)*b7 for i in range(7)]
house(-28,28,-33,0,0,10,[('s',sw[i],'arch') for i in(1,2,3,4)]+[('p',sw[i],'arch') for i in(1,2,3,4)]+[('s',sw[6],'door'),('p',sw[6],'door'),('s',sw[3]+b7/2,'lamp'),('p',sw[3]+b7/2,'lamp'),('a',-19,'arch'),('a',-14,'arch')])
gy=[-38.2-5.35*i for i in range(8)]; house(-10.4,27.8,-79.8,-33,0,10,[('s',y,'arch') for y in gy]+[('s',-34.95,'door')]+[('s',gy[3]-2.7,'lamp')]+[('a',x,'arch') for x in(14,24)]+[('p',y,'louvre') for y in(-40,-52,-64)]+[('p',-46,'door')])
house(-10.4,10.4,-194.7,-149.8,0,10.5,[(k,y,'louvre') for k in'sp' for y in(-157,-188)]+[('f',0,'door')] if 0 else [('p',-157,'louvre'),('s',-157,'louvre'),('s',-190,'door'),('p',-190,'door')]); house(-22,-10.4,-178,-165,0,9,[('p',-171.5,'louvre'),('a',-16,'door')]); house(10.4,22,-184,-171,0,9,[('s',-177.5,'louvre'),('f',16,'door')])
house(-23,23,-230,-207,0,10,[(k,y,'arch') for k in'sp' for y in(-211,-216)]+[(k,-224,'door') for k in'sp']+[(k,-220,'lamp') for k in'sp']+[('f',x,'arch') for x in(-18,-12,-6,6,12,18)])
house(-10.4,10.4,-256,-230,0,9,[(k,y,'port') for k in'sp' for y in(-236,-243,-250)]); house(-10.4,10.4,-309,-265,RH,9.,[(k,y,'louvre') for k in'sp' for y in(-272,-300)]+[(k,-286,'port') for k in'sp']+[('a',4,'door'),('a',-5,'port')])
house(-10,10,-361,-334,0,10,[(k,y,'arch') for k in'sp' for y in(-346,-352,-358)]+[(k,-339,'door') for k in'sp']+[(k,-349,'lamp') for k in'sp']+[('a',0,'arch')])
def porch(X,s,y0,y1,yw,z=8.6,d=4.6,sign=0):
    """entrance porch: rounded canopy on a windbreak wall at yw"""
    P=[(X,y0)]+[(X+s*(d-1.8+1.8*math.sin(a)),y0+1.8-1.8*math.cos(a)) for a in np.linspace(0,np.pi/2,6)]+[(X+s*d,yw),(X,yw)]; add('roof',[(*p,z+.62) for p in P],[tuple(range(len(P)))],[[(p[0]/4,p[1]/4) for p in P]]); add('paint',[(*p,z) for p in P],[tuple(range(len(P)))],[[(0,0)]*len(P)]); path=[(*p,z) for p in P[:-1]]; path=path if s<0 else path[::-1]; sweep('paint',path,[(0,0),(-.12,0),(-.22,.12),(-.22,.46),(-.1,.62),(0,.62)] if 1 else [])
    box('paint',X,X+s*d,yw-.12,yw+.12,.25,z,skip=''); tube('paint',[(X+s*(d-.02),yw,0),(X+s*(d-.02),yw,z)],.16,8); lampb(WY(yw-.12,-1),X+s*2.3,0,7.6)
    F=WY(yw+.13,1) if yw>y0 else WY(yw-.13,-1)
    x0,x1=sorted((X+s*(d+.05),X+s*(d+3.2))); 
    for Y,k in((yw+.06,1),(yw-.06,-1)): a,b=(x1,x0) if k>0 else (x0,x1); quad('sign',[(a,Y,z-.55),(b,Y,z-.55),(b,Y,z+.15),(a,Y,z+.15)],[(0,.5+sign*-.5),(1,.5+sign*-.5),(1,1-sign*.5),(0,1-sign*.5)])
    box('iron',x0,x1,yw-.055,yw+.055,z-.60,z+.20)
for s in(1,-1): porch(28*s,s,-34.2,-27.4,-27.4); porch(23*s,s,-227.6,-220.6,-220.6); porch(10*s,s,-342.6,-335.4,-335.4,sign=1)
def courtdoor(c,z=-9.5,w=4.3,h=7.4):   # after ends of the two palm courts: glazed doors, drawn at the end of the deckhouse
    F=WY(-375.6,-1); g=lambda a,b,c_,e,d=.16:slab('teak',F,c+a,c+b,z+c_,z+e,0,d); rect('glass',F,c-w,c+w,z+.1,z+h,.03); [g(q*w/2-.12,q*w/2+.12,0,h) for q in(-2,-1,0,1,2)]; g(-w-.12,w+.12,h-.12,h+.2,.24); g(-w,w,0,.7); [g(-w,w,k-.05,k+.05,.12) for k in(2.7,5.5)]
# glass dome housings over the two first class staircases
def dome(y,rx,ry,z):
    E=lambda k,h,n=36:[(k*rx*math.cos(a),y+k*ry*math.sin(a),h) for a in np.linspace(0,2*np.pi,n+1)]; pr=[(1.06,z),(1.06,z+1.6),(1.12,z+1.75),(1.12,z+1.95),(1.0,z+2.)]; G=np.array([E(*p) for p in pr]).transpose(1,0,2); grid('paint',G,[[(0,0)]*5]*37); G=np.array([E(math.cos(t),z+2+3.4*math.sin(t)) for t in np.linspace(0,1.45,7)]).transpose(1,0,2); grid('lampg',G,[[(0,0)]*7]*37)
    for i in range(0,36,2): tube('paint',G[i]+np.array((0,0,.03)),.07,4,cap=False)
    for j in(2,4): tube('paint',G[:,j]+np.array((0,0,.03)),.06,4,cap=False)
dome(-16.5,13.,9.5,10.1); dome(-218,9.,7.,10.1)
# ---------------- funnels: ellipse 24.5 x 19 ft, raked aft
RK=.158
def funnel(y,z0,real=True):
    T=72.; ey,ex=12.25,9.5; c=lambda z:y-RK*(z-5); per=68.; n=36
    E=lambda z,k=0.:[(((ex+k)*math.cos(a)),c(z)+(ey+k)*math.sin(a),z) for a in np.linspace(0,2*np.pi,n+1)]
    zs=[z0,z0+12,z0+24,z0+36,T-16]; grid('buff',np.array([E(z) for z in zs]).transpose(1,0,2),[[(j/n*6,z/16) for z in zs] for j in range(n+1)]); zs=[T-16,T-8,T]; grid('fblack',np.array([E(z,.02) for z in zs]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); grid('fblack',np.array([E(T),E(T,-.8),E(T-9,-.8)]).transpose(1,0,2),[[(0,0)]*3]*(n+1)); G=E(T-9,-.8)[:-1]; add('fblack',G,[tuple(range(n))],[[(0,0)]*n])
    for z,k in((z0+.3,.35),(T-16.2,.14),(T-.2,.16),(z0+30,.10)): tube('buff' if z<T-17 else 'fblack',E(z,k*.5),k,6,cap=False)
    for s in(-1,1):   # steam and drain pipes up the plating
        for a,h,r in((62,T-14,.36),(84,T-20,.22),(-70,T-26,.22)):
            q=math.radians(a); f=lambda z,k:(s*(ex+k)*math.cos(q),c(z)+(ey+k)*math.sin(q),z); tube('buff',[f(z,r+.18) for z in np.linspace(z0,h,5)],r,8); [box('buff',f(z,0)[0]-.3,f(z,0)[0]+.3,f(z,0)[1]-.3,f(z,0)[1]+.3,z-.08,z+.08) for z in np.arange(z0+6,h,9)]
        for a in(28,46):  # hairpin loops seen low on the plating
            q=math.radians(a); f=lambda z,k,o:(s*(ex+k)*math.cos(q+o),c(z)+(ey+k)*math.sin(q+o),z); tube('buff',[f(z0,.25,-.03)]+[f(z0+14,.25,-.03),f(z0+14.8,.25,0),f(z0+14,.25,.03)]+[f(z0,.25,.03)],.12,6)
        # guys to the deck edge
        for k,(dy,h) in enumerate(((46,T-17.5),(31,T-17.5),(15,T-17.5),(-14,T-17.5),(-30,T-17.5),(-44,T-17.5))):
            Y=y+dy
            if Y>84: continue
            a=math.atan2(dy*.5,30.); p=np.array((s*(ex+.1)*math.cos(a),c(h)+(ey+.1)*math.sin(a),h)); q=np.array((s*35.6,Y,.35)); wire(p,q,.055,3,.5,seg=5); d=(p-q)/np.linalg.norm(p-q); tube('iron',[q,q+d*2.6],.11,6); tube('iron',[q+d*.8,q+d*1.9],.16,6); box('iron',q[0]-.2,q[0]+.2,Y-.25,Y+.25,0,.4)
    if real:  # whistle on a platform forward
        F=c(48)+ey; box('buff',-2.2,2.2,F-.2,F+1.8,47.8,48); [lathe('brass',[(0,0),(.36,0),(.36,.5),(.3,.6),(.42,.8),(.42,2.4),(.2,2.8),(0,2.85)],(x,F+1.,49),10) for x in(-1.2,0,1.2)]; tube('brass',[(-1.2,F+1,49.05),(1.2,F+1,49.05)],.16,6); wire((0,F+1,49),(0,F+1.4,z0+2),.10,1,m='buff')
for y,z0 in((66,9.4),(-54,10.),(-172,10.5),(-288,12.)): funnel(y,z0,y>-200)
box('paint',-10.4,10.4,46,82,HO,HO+3.4); 
# ---------------- lifeboats
def lifeboat(X,Y,L=30.,B=9.1,H=4.0,zk=1.25,cover=True,N=30,K=10):
    h2=L/2; S=np.sin(np.linspace(-1,1,N+1)*np.pi/2); wid=lambda s:max(0,1-abs(s)**2.7)**.86
    def P(s,k,o=0.):   # s along (-1..1), k keel->gunwale
        p=.40+.62*abs(s)**2.2; x=B/2*wid(s)*k**p; z=zk+.55*abs(s)**7+(H+1.15*abs(s)**2.4-.55*abs(s)**7)*k; return x+o,s*h2*(.925+.075*k),z
    ks=(np.arange(K+1)/K)**1.05
    for sd in(1,-1):
        rows=[]
        for i in range(K): rows+=[[P(s,ks[i],.055 if i else .03) for s in S],[P(s,ks[i+1],.0) for s in S]]
        G=np.array(rows).transpose(1,0,2); G[:,:,0]=X+sd*G[:,:,0]; G[:,:,1]+=Y; grid('boat',G,[[(0,0)]*G.shape[1]]*len(S))
        gw=np.array([P(s,1.,.06) for s in S]); gw[:,0]=X+sd*gw[:,0]; gw[:,1]+=Y; tube('teakw',gw+np.array((0,0,-.10)),.13,6,cap=False)
        # grab line in loops
        U=np.linspace(-.86,.86,15); pts=[]
        for a,b in zip(U,U[1:]):
            for t in np.arange(10)/10: s=a+(b-a)*t; q=P(s,.90-.20*4*t*(1-t),.12); pts.append((X+sd*q[0],Y+q[1],q[2]))
        tube('rope',pts,.045,4,cap=False)
        # name on the bow
        s0,s1=.70,.93; g=[]
        for i in range(5):
            s=s0+(s1-s0)*i/4; g.append([(X+sd*(P(s,k,.10)[0]),Y+P(s,k)[1],P(s,k)[2]) for k in(.60,.78,.95)])
        u0,u1=(0,.5) if sd>0 else (.5,1.); f=lambda i:(u0+(u1-u0)*(i/4 if sd<0 else i/4)); f=(lambda i:u1-(u1-u0)*i/4) if sd<0 else (lambda i:u0+(u1-u0)*i/4); grid('name',g,[[(f(i),v) for v in(0,.5,1.)] for i in range(5)])
    keel=[(X,Y+h2*q,zk+z) for q,z in((-1.,H+1.35),(-.985,H*.6),(-.945,.62),(-.86,.12),(-.6,-.08),(0,-.1),(.6,-.08),(.86,.12),(.945,.62),(.985,H*.6),(1.,H+1.35))]; tube('boat',keel,.17,6)
    if cover:
        rows=[]
        for s in S*.985: b,_,z=P(s,1.,.10); r=.95*(1-abs(s)**3)+.12; rows.append([(X+b*t,Y+s*h2,z-.18*(abs(t)>.99)+.05+r*(1-abs(t)**1.6)) for t in(-1.,-.99,-.66,-.33,0,.33,.66,.99,1.)])
        grid('canvas',rows,[[(0,0)]*9]*len(rows))
    return P
def chocks(X,Y):
    for y in(-7.5,7.5):
        for s in(-1,1): P=[(X+s*q,z) for q,z in((.3,0),(3.6,0),(3.9,.4),(3.2,2.25),(2.2,1.6),(.9,1.22),(.3,1.12))]; [add('paint',[(p[0],Y+y+e,p[1]) for p in P],[tuple(range(len(P)))],[[(0,0)]*len(P)]) for e in(-.18,.18)]; sweep_=[quad('paint',[(P[i][0],Y+y-.18,P[i][1]),(P[(i+1)%7][0],Y+y-.18,P[(i+1)%7][1]),(P[(i+1)%7][0],Y+y+.18,P[(i+1)%7][1]),(P[i][0],Y+y+.18,P[i][1])],[(0,0)]*4) for i in range(7)]
def davit(s,X0,Y,yb,bx,bz,out=0.):
    """Welin quadrant davit. X0 inboard foot, s side, yb: boat end it serves, bx,bz boat ring, out: how far it is cranked outboard"""
    f=lambda a,z,y=0.:(X0+s*a,Y+y,z); W=.30
    for y in(-.62,.62):
        box('paint',*sorted((X0,X0+s*8.2)),Y+y-.12,Y+y+.12,.0,.38); 
        for a in(.25,7.7): box('paint',*sorted((X0+s*(a-.16),X0+s*(a+.16))),Y+y-.10,Y+y+.10,.38,3.5)
        box('paint',*sorted((X0,X0+s*8.)),Y+y-.13,Y+y+.13,3.3,3.62)
    tube('steelg',[f(.3,2.75),f(7.7,2.75)],.17,8); tube('brass',[f(2.2+out*.5,2.75),f(3.3+out*.5,2.75)],.33,8)
    c=np.array((2.75+out*.55,3.3)); th=-out*.105; rot=lambda p:(c[0]+(p[0]*math.cos(th)-p[1]*math.sin(th)),c[1]+(p[0]*math.sin(th)+p[1]*math.cos(th)))
    def plate(L,R_,m='paint',w=W):
        L=[rot(p) for p in L]; R_=[rot(p) for p in R_]; rows=[[f(*l,-w/2),f(*r,-w/2),f(*r,w/2),f(*l,w/2),f(*l,-w/2)] for l,r in zip(L,R_)]; grid(m,rows,[[(0,0)]*5]*len(rows)); [add(m,rows[k][:4],[(0,1,2,3)],[[(0,0)]*4]) for k in(0,-1)]
    mid=crom([(0,0),(.12,3.4),(.62,7.2),(1.45,9.4),(2.35,10.15)],5); T=np.gradient(mid,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.c_[-T[:,1],T[:,0]]; w=np.linspace(.62,.30,len(mid))[:,None]; plate(mid+N*w,mid-N*w); 
    for sg in(1,-1): plate(mid+N*(w*sg+.05),mid+N*(w*sg-.05),w=.52)
    A=np.radians(np.linspace(198,300,10)); plate(np.c_[np.cos(A),np.sin(A)]*3.0,np.c_[np.cos(A),np.sin(A)]*2.55); plate(np.c_[np.cos(A),np.sin(A)]*3.04,np.c_[np.cos(A),np.sin(A)]*2.94,w=.6)
    for a in(198,249,300): d=np.array((math.cos(math.radians(a)),math.sin(math.radians(a)))); n=np.array((-d[1],d[0]))*.22; plate([d*.1+n,d*2.7+n],[d*.1-n,d*2.7-n])
    # falls: blocks and rope
    hd=np.array(f(*rot((2.45,10.0)))); ring_=np.array((bx,yb,bz)); hd2=hd+np.array((0,0,-.35)); d=ring_-hd2; d/=np.linalg.norm(d); b1=hd2+d*.75; b2=ring_-d*.7
    for b in(b1,b2): box('teakw',b[0]-.17,b[0]+.17,b[1]-.27,b[1]+.27,b[2]-.42,b[2]+.42)
    for k in range(4): o=np.array(((-.1,-.18),(.1,-.06),(-.1,.06),(.1,.18))[k]); wire(b1+np.array((*o,-.3)),b2+np.array((*o,.3)),.05,1,m='rope')
    wire(hd2,b1,.06,1,m='iron'); wire(b2,ring_,.06,1,m='iron'); lathe('steelg',[(0,0),(.55,0),(.62,.12),(.5,.2),(.5,.42),(.62,.5),(.55,.62),(0,.62)],f(-.55,3.15,-.5),14); bol=np.array(f(-.7,1.0,.4)); wire(b1,np.array(f(.1,8.2,.5)),.05,1,m='rope'); wire(np.array(f(.1,8.2,.5)),np.array(f(-.4,3.6,-.2)),.05,2,.15,m='rope')
    box('iron',bol[0]-.12,bol[0]+.12,bol[1]-.12,bol[1]+.12,0,1.5); tube('iron',[bol+np.array((0,-.42,0)),bol+np.array((0,.42,0))],.10,6)
    for r in(.36,.26): tube('rope',[(X0-s*1.2+r*math.cos(a),Y-.9+r*math.sin(a),.10+(.36-r)*.8) for a in np.linspace(0,6.283,13)],.07,5,cap=False)
    return hd
BC=41.2; FY=[39.9,-.5,-32.5]; AY=[-233.7,-267.5,-303.,-341.]
for s in(1,-1):
    for Y in FY+AY:
        P=lifeboat(BC*s,Y); chocks(BC*s,Y); H=[davit(s,36.6*s,Y+q*13.7,Y+q*12.9,BC*s,1.25+4+1.0) for q in(1,-1)]; wire(H[0],H[1],.045,8,1.2); [wire(H[0]+(H[1]-H[0])*t+np.array((0,0,-1.2*4*t*(1-t))),H[0]+(H[1]-H[0])*t+np.array((0,0,-6.2)),.04,1,m='rope') for t in(.3,.7)]
    Y=75.; lifeboat(50.9*s,Y,25.2,7.2,3.2,zk=2.0,cover=False); H=[davit(s,40.6*s,Y+q*11.6,Y+q*10.8,50.9*s,2.0+3.2+.9,out=4.2) for q in(1,-1)]; wire(H[0],H[1],.045,8,1.)
    for i in range(4): box('teakw',50.9*s-2.9*(1-(i-1.5)**2*.09),50.9*s+2.9*(1-(i-1.5)**2*.09),Y-7+i*4.6,Y-6.1+i*4.6,4.55,4.7)
def collapsible(X,Y,z=0.):   # Engelhardt: shallow decked raft with folded canvas sides
    n=22; S=np.sin(np.linspace(-1,1,n+1)*np.pi/2); b=lambda s:4.*max(0,1-abs(s)**3.4)**.8; rows=[]
    for s in S: w=b(s)+.02; y=Y+s*13.7; rows.append([(X-w*.55,y,z+.35),(X-w,y,z+1.1),(X-w,y,z+1.9),(X-w*.94,y,z+2.2),(X-w*.8,y,z+2.25),(X-w*.78,y,z+1.95),(X+w*.78,y,z+1.95),(X+w*.8,y,z+2.25),(X+w*.94,y,z+2.2),(X+w,y,z+1.9),(X+w,y,z+1.1),(X+w*.55,y,z+.35)])
    grid('boat',rows,[[(0,0)]*12]*len(rows)); [tube('teakw',[(r[k][0],r[k][1],r[k][2]) for r in rows],.10,5,cap=False) for k in(2,9)]; [box('teakw',X-3.2,X+3.2,Y+q-.35,Y+q+.35,z,z+.5) for q in(-7,7)]; [box('teakw',X-2.9,X+2.9,Y+q-.4,Y+q+.4,z+2.2,z+2.32) for q in(-8,-3,3,8)]
for s in(1,-1): collapsible(36.2*s,73.); collapsible(17.*s,62.,HO+.1)
# ---------------- deck edge
for s in(1,-1):
    X=46.1*s; spans=[(-359.6,-357.5),(-216.5,-48.5),(16,24),(56.5,60),(90,108)]; [rail([(X,a),(X,b)],0,3.6,(1.0,1.85,2.7),cap='teak') for a,b in spans]; allb=[(y-15.6,y+15.6) for y in FY+AY]
    for a,b in[(-357.5,-216.5),(-48.5,16),(24,56.5),(60,90)]: rail([(X,a),(X,b)],0,1.6,(.8,),gap=8)
    box('paint',X-.18,X+.18,-360,111,0,.22); 
    rail([(32*s,-360),(46.1*s,-360)],0,3.6,(1.0,1.85,2.7),cap='teak'); rail([(31.8*s,-375.4),(31.8*s,-360)],0,3.6,(1.0,1.85,2.7),cap='teak')
    # barriers between the promenades, with an opening
    for y,xi in((-12.5,28.1),(-198.5,10.6),(-229.5,23.1)): rail([(xi*s,y),(30.*s if xi<29 else xi*s,y)],0,3.5,(1.2,2.3)) if xi<28 else None; rail([(34.2*s,y),(36.2*s,y)],0,3.5,(1.2,2.3),gap=2)
railgap([(-31.8,-375.4),(31.8,-375.4)],0,[(-24,-375.4),(24,-375.4)],h=3.6,bars=(1.0,1.85,2.7),cap='teak'); [steps(x,-375.6,0,1,n=13,H=9.5,z0=-9.5) for x in(-24,24)]
# ---------------- bridge
def curve(x0,x1,n,f): return [(x,f(x)) for x in np.linspace(x0,x1,n)]
NF=[(x,nose(x)) for x in np.linspace(-46.1,46.1,41)]
def screen(P,z0,z1,m='paint',th=.12): sweep(m,[(*p,0) for p in P],[(-th,z0),(th,z0),(th,z1),(-th,z1),(-th,z0)])
screen(NF,0,4.3); tube('teak',[(*p,4.38) for p in NF],.2,8)
for s in(1,-1):   # wing cabs and their screens
    x0,x1=sorted((41.2*s,46.1*s)); y0,y1=104.7,nose(46); screen([(46.1*s,y0),(46.1*s,y1)],0,4.3); screen([(22.4*s,y0),(41.*s,y0)],0,7.6); screen([(22.4*s,92.),(22.4*s,y0)],0,7.6)
    box('paint',x0-.5,x1+.5,y0-.5,y1+1.4,8.4,8.8); [box('teak',x-.16,x+.16,y-.16,y+.16,(4.3 if y>y0+1 or abs(x)>45 else 0),8.4) for x in(x0+.1,x1-.1) for y in(y0,y1)]; screen([(x0,y0),(x1,y0)],0,4.3)
    box('green' if s>0 else 'red',46.2*s,47.1*s,107.4,108.6,5.2,6.6); box('paint',46.2*s,47.6*s,105.2,109.6,4.7,5.0); box('paint',46.2*s,47.6*s,105.2,105.4,5.0,7.0)
exec(open('rooms/_bridge.py').read())
# ---------------- deck furniture
def bench(x,y,deg,L=7.5,z=0.):
    a=math.radians(deg); F=lambda u,d,v:(x+u*math.cos(a)-d*math.sin(a),y+u*math.sin(a)+d*math.cos(a),z+v)   # u along, d to the front
    prof=[(-.10,1.42),(.18,1.36),(.46,1.36),(.74,1.38),(1.02,1.42),(1.3,1.42)]; back=[(-.24,1.75),(-.32,2.05),(-.42,2.35),(-.54,2.65),(-.66,2.95)]
    def slat(d,v,wd,th): 
        c=[F(u,d+p,v+q) for u in(-L/2,L/2) for p,q in((-wd,-th),(wd,-th),(wd,th),(-wd,th))]; add('teakw',c,[(0,1,2,3)[::-1],(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[[(0,0)]*4]*6)
    [slat(d,v,.12,.04) for d,v in prof]; [slat(d,v,.04,.12) for d,v in back]
    for u in(-L/2+.3,0,L/2-.3): tube('iron',[F(u,d,v) for d,v in crom([(-.85,0),(-.55,.35),(-.25,.9),(-.18,1.35),(-.42,2.2),(-.78,3.1)],3)],.06,5); tube('iron',[F(u,d,v) for d,v in crom([(1.45,0),(1.2,.3),(1.35,.8),(1.2,1.3),(.5,1.28),(-.15,1.3)],3)],.06,5); tube('iron',[F(u,d,v) for d,v in crom([(-.2,.7),(.3,.45),(.8,.6),(1.2,.35)],3)],.045,5)
    for u in(-L/2+.3,L/2-.3): tube('iron',[F(u,d,v) for d,v in crom([(-.45,2.25),(.2,2.4),(1.,2.3),(1.35,2.05),(1.2,1.8),(1.0,1.95)],4)],.06,5); tube('iron',[F(u,.45+.28*math.cos(t),1.85+.28*math.sin(t)) for t in np.linspace(0,6.283,13)],.045,5,cap=False)
for s in(1,-1):
    for y in(-104,-118,-152): bench(29.6*s,y,-90*s)
    for y in(-51,-68): bench((28.4 if s>0 else 11.)*s,y,-90*s)
    for y in(8.5,): pass
    bench(10.8*s,-352.5,-90*s) if 0 else None; bench(20*s,-331.,180,7.5); bench(28.6*s,-290,-90*s); bench(23.6*s,-216.4,-90*s,6.); bench(20*s,-263.2,0,7.5) if 0 else None
    bench(11.*s,-285,-90*s,7.,RH); bench(11.*s,-162+20,-90*s,7.,RH) if 0 else None
def chair(x,y,deg,z=0.,folded=False):
    a=math.radians(deg); F=lambda u,d,v:(x+u*math.cos(a)-d*math.sin(a),y+u*math.sin(a)+d*math.cos(a),z+v); L=crom([(-1.9,2.95),(-1.0,1.55),(-.2,1.12),(.9,1.3),(2.0,1.0),(3.2,.82)],4)
    for u in(-.85,.85): tube('teakw',[F(u,d,v-.06) for d,v in L],.07,5); [tube('teakw',[F(u,p,0),F(u*1.02,q,r)],.07,5) for p,q,r in((1.4,-.8,2.15),(-1.1,.7,1.2),(2.7,2.7,.85))]; tube('teakw',[F(u*1.12,-.95,2.1),F(u*1.12,1.0,2.0)],.09,5); 
    for i in range(1,len(L)-1): d,v=L[i]; t=np.array(L[i+1])-L[i-1]; t/=np.linalg.norm(t); add('teakw',[F(u,d+t[0]*q-t[1]*w,v+t[1]*q+t[0]*w) for u in(-.85,.85) for q,w in((-.095,0),(.095,0),(.095,.06),(-.095,.06))],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],[[(0,0)]*4]*6)
for s in(1,-1):
    for y0,n in((-74,3),(-126,4),(-176,5)):
        for k in range(n): chair((31.6 if y0>-170 else 24.6)*s,y0-3.*k,-90*s+rs.normal(0,3))
def fan(x,y,s,z=0.):   # Sirocco fan with its motor (Shipbuilder Fig. 120)
    F=lambda u,v,d:(x+s*d,y+u,z+2.6+v); C=[(1.9*math.cos(a),1.9*math.sin(a)) for a in np.linspace(0,2*np.pi,25)]; C=[(p*(1+.16*max(0,math.sin(a/2))),q*(1+.16*max(0,math.sin(a/2)))) for (p,q),a in zip(C,np.linspace(0,2*np.pi,25))]; [poly('paint',F,C[:-1],d) for d in(0,1.7)]; grid('paint',[[F(*p,d) for d in(0,1.7)] for p in C],[[(0,0)]*2]*25); tube('paint',[F(p*.55,q*.55,1.75) for p,q in C],.12,6,cap=False); poly('grate',F,[(p*.52,q*.52) for p,q in C[:-1]],1.73); box('paint',x-.0,x+s*1.7,y-2.2,y+2.2,z,z+.8)
    lathe('steelg',[(0,0),(.95,0),(1.05,.2),(1.05,1.6),(.95,1.8),(0,1.8)],(x+s*3.2,y,z+.9),16); box('paint',*sorted((x+s*2.,x+s*4.4)),y-1.3,y+1.3,z,z+.9)
for x,y,s,z in((10.5,-92,1,RH),(-10.5,-88,-1,0+RH),(10.5,-163,1,0+0),(-10.5,-206,-1,0) if 0 else (-10.5,-160,-1,0),(10.5,-277,1,RH),(-10.5,-296,-1,RH),(-10.6,-60,-1,0),(-10.6,-242,-1,0),(10.6,-248,1,0)): fan(x,y,s,z)
def cowl(x,y,z,h=6.,r=.8,deg=0.):
    a=math.radians(deg); c=[(0,0),(0,h*.55),(0,h*.85),(.25*r,h*1.02),(.9*r,h*1.12),(1.7*r,h*1.13)]; rr=[r*.62,r*.62,r*.66,r*.85,r*1.08,r*1.3]; tube('paint',[(x+d*math.cos(a),y+d*math.sin(a),z+v) for d,v in c],rr,14,cap=False); e=(x+1.68*r*math.cos(a),y+1.68*r*math.sin(a),z+h*1.13); F=lambda u,v,d:(e[0]-math.sin(a)*u,e[1]+math.cos(a)*u,e[2]+v); poly('grate',F,[(1.27*r*math.cos(t),1.22*r*math.sin(t)) for t in np.linspace(0,6.283,15)[:-1]],0)
for x,y,z,d in((14,-70,10.1,90),(24,-70,10.1,90),(-8,-191,10.6,90),(8,-191,10.6,90),(-15,30,HO+.1,90),(15,30,HO+.1,90)): cowl(x,y,z,5.5,.85,d)
# lounge skylight-tank and the raised compass platform between the second and third funnels
box('paint',-6,6,-142,-121,RH,RH+7.5); cornice([(6,-121),(-6,-121),(-6,-142),(6,-142)],RH+7.5); box('teakw',-5,5,-118.6,-108.6,RH+10.6,RH+10.9); [tube('paint',[(x*1.05,-113.6+y,RH),(x*.95,-113.6+y,RH+10.7)],.16,8) for x in(-4.6,4.6) for y in(-4.6,4.6)]; [wire((x*1.05,-113.6-4.6,RH+.3),(x*.95,-113.6+4.6,RH+10.4),.06) for x in(-4.6,4.6)]; railgap([(-4.8,-118.4),(4.8,-118.4),(4.8,-108.8),(-4.8,-108.8),(-4.8,-118.4)],RH+10.9,[(4.8,-113.6)],h=3.4,bars=(1.1,2.2),m='brass'); lathe('teak',[(0,0),(.9,0),(.9,.2),(.55,.5),(.5,3.1),(.75,3.3),(0,3.4)],(0,-113.6,RH+10.9),12); ball('brass',(0,-113.6,RH+14.3),(.7,.7,.65)); [ball('red' if s<0 else 'green',(s*1.15,-113.6,RH+13.6),.32) for s in(-1,1)]
for q in(-.7,.7): tube('paint',[(6.2,-113.6+q,RH),(5.1,-113.6+q,RH+10.9)],.07,6)
for i in range(9): t=(i+1)/10; wire((6.2-1.1*t,-114.3,RH+10.9*t),(6.2-1.1*t,-112.9,RH+10.9*t),.05,1,m='paint')
# engine room skylight aft of the third funnel
for s in(1,-1): quad('glass',[(0,-204,5.6),(0,-196.5,5.6),(s*7,-196.5,3.2),(s*7,-204,3.2)],[(0,0)]*4); [tube('paint',[(0,y,5.7),(s*7,y,3.3)],.09,5) for y in np.linspace(-204,-196.5,7)]
box('paint',-7,7,-204,-196.5,0,3.2); [add('paint',[(-7,y,3.2),(7,y,3.2),(0,y,5.6)],[(0,1,2)],[[(0,0)]*3]) for y in(-204,-196.5)]
# ---------------- hull, bow and stern seen from the deck
def hw(y):
    if y>110: return 46.3*max(0,1-((y-110)/203.)**2.5)
    if y<-330: return 46.3*max(0,1-((-330-y)/240.)**3.)**.8
    return 46.3
def side(y0,y1,zt,n=14):
    ys=np.linspace(y0,y1,n+1)
    for s in(1,-1): grid('farwhite',[[(s*hw(y),y,z) for z in(zt,-27.9)] for y in ys],[[(0,0)]*2]*(n+1)) if zt>-27.8 else None; grid('gold',[[(s*(hw(y)+.03),y,z) for z in(-27.9,-28.5)] for y in ys],[[(0,0)]*2]*(n+1)); grid('hull',[[(s*hw(y)*k,y,z) for z,k in((-28.5,1),(-60,.985),(-66,.98))] for y in ys],[[(0,0)]*3]*(n+1))
side(-360,110.9,0,20); side(110.9,127.5,-9.5,3); side(127.5,185,-23.6,8); side(185,312.9,-15.4,24); side(-430,-360,-9.5,8); side(-461,-430,-23.6,4); side(-569.9,-461,-15.4,24)
for s in(1,-1):   # windows and portholes in the ship's side
    for y in np.arange(-356,106,5.2):
        for z0,z1,w in((-7.6,-3.4,1.7),(-16.6,-13.0,1.0)): X=s*(hw(y)+.06); P=[(X,y-w,z0),(X,y+w,z0),(X,y+w,z1),(X,y-w,z1)]; add('glass',P if s>0 else P[::-1],[(0,1,2,3)],[[(0,0)]*4])
    for z in(-22.5,-32.5,-41.):
        for y in np.arange(-440,290,6.4 if z>-30 else 9.): X=s*(hw(y)*(1 if z>-28 else .995)+.08); P=[(s*(hw(y+.5*math.cos(t))*(1 if z>-28 else .995)+.10),y+.5*math.cos(t),z+.5*math.sin(t)) for t in np.linspace(0,6.283,9)[:-1]]; add('glass',P if s>0 else P[::-1],[tuple(range(8))],[[(0,0)]*8])
def fdeck(y0,y1,z,n,m='fardeck'):
    ys=np.linspace(y0,y1,n+1); [quad(m,[(-hw(a)+.1,a,z),(hw(a)-.1,a,z),(hw(b)-.1,b,z),(-hw(b)+.1,b,z)],[(-hw(a)/8,a/24),(hw(a)/8,a/24),(hw(b)/8,b/24),(-hw(b)/8,b/24)]) for a,b in zip(ys,ys[1:])]
fdeck(185,312.5,-18.5,22); fdeck(120,185,-27.5,6); fdeck(-461,-429,-27.5,3); fdeck(-569.5,-461,-18.5,20); fdeck(-429,-372,-9.5,4)
for y,z0,z1,s in((127.5,-27.5,-9.5,1),(185,-27.5,-18.5,-1),(-429,-27.5,-9.5,-1),(-461,-27.5,-18.5,1)): F=WY(y,s); rect('farwhite',F,-hw(y),hw(y),z0,z1); [port(F,x,z0,4.8,.45) for x in np.arange(-34,35,8.5)]
rect('farwhite',WY(110.8,1),-46,46,-9.5,0); fdeck(108,127.5,-9.5,2); rect('farwhite',WY(-375.6,-1),-32,32,-9.5,0); [courtdoor(c) for c in(14.9,-14.9)]; rect('farwhite',WY(-360,-1),-46.3,46.3,-9.5,0)
for y0,y1,z in((-429,-376,-9.5),):
    for s in(1,-1): rail([(s*(hw(y)-.4),y) for y in np.linspace(y0,y1,4)],z,3.6,(1.8,),gap=9)
    railgap([(-hw(y0)+.5,y0+.3),(hw(y0)-.5,y0+.3)],z,[(-34,y0+.3),(34,y0+.3)],h=3.6,bars=(1.8,),gap=9)
# well decks and forecastle fittings
for x,y,z,w,l,h in((0,150,-27.5,17,18,3.),(0,196,-18.5,15,13,2.2),(0,-445,-27.5,16,14,3.),(0,-486,-18.5,14,14,2.4)): box('farwhite',x-w/2,x+w/2,y-l/2,y+l/2,z,z+h); box('canvas',x-w/2-.2,x+w/2+.2,y-l/2-.2,y+l/2+.2,z+h,z+h+.25)
def crane(x,y,z,az,lf=26.):
    lathe('farwhite',[(1.6,0),(1.6,3.),(1.1,3.6),(1.1,10.)],(x,y,z),12); a=math.radians(az); d=np.array((math.cos(a),math.sin(a))); q=np.array((x,y)); hd=(*(q+d*lf),z+20.); [tube('farwhite',[(*(q+d*1.+np.array((-d[1],d[0]))*o),z+8.),hd],.35,6) for o in(-.9,.9)]; wire((x,y,z+13.),hd,.08); tube('farwhite',[(x,y,z+9),(x,y,z+13)],.5,8); wire(hd,(hd[0],hd[1],hd[2]-6),.06)
for x,y,z,a in((-22,166,-27.5,75),(22,166,-27.5,105),(-26,-447,-27.5,-85),(26,-447,-27.5,-95),(-20,-478,-18.5,-90),(20,-478,-18.5,-90)): crane(x,y,z,a)
crane(0,296,-18.5,-90,22.)
for s in(1,-1):   # breakwater, anchor chains, windlass, bollards
    sweep('farwhite',[(0,242,-18.5),(s*24,226,-18.5)],[(0,0),(.1,3.4),(-.1,3.4)]); tube('hull',[(s*3.6,y,-18.2) for y in(246,262,284)],.42,6); lathe('steelg',[(0,0),(2.,0),(2.,.6),(1.2,1.),(1.2,2.6),(1.9,3.),(1.9,3.5),(0,3.5)],(s*6.5,258,-18.5),14)
    for y in(206,222,250,272,-490,-520,-545): x=s*(hw(y)-3.2); [lathe('hull',[(0,0),(.75,0),(.62,.3),(.62,2.),(.85,2.3),(.85,2.6),(0,2.7)],(x,y+q,-18.5),10) for q in(-1.5,1.5)]
    rail([(s*(hw(y)-.3),y) for y in np.linspace(186,311,16)],-18.5,3.6,(1.8,),gap=8); rail([(s*(hw(y)-.3),y) for y in np.linspace(-568,-462,14)],-18.5,3.6,(1.8,),gap=8)
    for y in(214,236): cowl(s*9,y,-18.5,7,1.3,90)
box('farwhite',-8,8,-530,-518,-18.5,-10); box('teakw',-24,24,-524,-516,-8.8,-8.4); [tube('farwhite',[(x,-520,-18.5),(x,-520,-8.8)],.3,8) for x in(-22,-14,14,22)]; railgap([(-24,-524),(24,-524),(24,-516),(-24,-516),(-24,-524)],-8.4,[(-22,-516)],h=3.4,bars=(1.7,),gap=8); tube('farwhite',[(0,-566,-18.5),(0,-582,8)],.28,8)
# ways between the open decks at each end. Two stairs up to the forecastle and two crew ladders to A Deck are recorded; the rest are placed by eye
for q in(-1,1):
    rungs(q*30,-429.45,-27.5,-9.5,0,-1); steps(q*15,-461,0,-1,n=12,H=9.,z0=-27.5); steps(q*14,185,0,1,n=12,H=9.,z0=-27.5)
    rungs(q*36,127.95,-27.5,-9.5,0,1); rungs(q*38,nose(38)+.42,-9.5,4.4,0,1,top=0)
rungs(-22,-515.55,-18.5,-8.4,0,1)
railgap([(-44,127.2),(44,127.2)],-9.5,[(-36,127.2),(36,127.2)],h=3.6,bars=(1.8,),gap=8); [rail([(q*(hw(y)-.4),y) for y in(112,120,127.2)],-9.5,3.6,(1.8,),gap=8) for q in(-1,1)]
railgap([(-hw(186)+.4,185.5),(hw(186)-.4,185.5)],-18.5,[(-14,185.5),(14,185.5)],h=3.6,bars=(1.8,),gap=8); railgap([(-hw(-462)+.4,-461.6),(hw(-462)-.4,-461.6)],-18.5,[(-15,-461.6),(15,-461.6)],h=3.6,bars=(1.8,),gap=8)
# masts, crow's nest, wireless aerial, stays
def mast(y,yt,z0,zt): tube('mast',[(0,y+(yt-y)*t,z0+(zt-z0)*t) for t in np.linspace(0,1,9)],np.linspace(1.5,.45,9),14); return lambda z:(0,y+(yt-y)*(z-z0)/(zt-z0),z)
m1=mast(181,168.,-27.5,144.); m2=mast(-422.,-430.,-27.5,146.); q=m1(22.); G=[[(q[0]+(r_)*math.cos(a),q[1]+1.2+(r_)*math.sin(a),q[2]+z) for r_,z in((1.2,-1.6),(2.6,0),(2.7,3.8))] for a in np.linspace(0,2*np.pi,19)]; grid('mast',G,[[(0,0)]*3]*19); grid('mast',[[ (a*.985,b*.985,c) if 0 else (q[0]+(a-q[0])*.95,q[1]+1.2+(b-q[1]-1.2)*.95,c) for a,b,c in r_] for r_ in G],[[(0,0)]*3]*19); ball('brass',(0,q[1]+1.6,q[2]+6.6),.55)
poly('teakw',FL(q[2]-.1),[(q[0]+2.5*math.cos(a),q[1]+1.2+2.5*math.sin(a)) for a in np.linspace(0,2*np.pi,25)[:-1]],0)
for z in np.arange(-26.5,q[2]-1.5,1.05): c=m1(z); r_=1.5-1.05*(z+27.5)/171.5; tube('iron',[(-.62,c[1]+r_*.7,z),(-.62,c[1]+r_+.42,z),(.62,c[1]+r_+.42,z),(.62,c[1]+r_*.7,z)],.06,6)
print('NEST',q)
for m,ys in((m1,(150,158,166,174)),(m2,(-450,-442,-434,-426))):
    for s in(1,-1):
        for k,y in enumerate(ys): wire(m(92.-k*4),(s*(hw(y)-.5),y,-24.),.07,1)
wire(m1(140.),(0,310,-14.),.07,3,1.); wire(m1(96.),(0,300,-14.),.07,3,1.); wire(m2(140.),(0,-560,-14),.07,3,1.); wire(m1(120.),(0,68,60),.06,4,2.)
A,B_=np.array(m1(140.)),np.array(m2(140.))
for x in(-10,-3.4,3.4,10): wire(A+np.array((x,-14,-1.)),B_+np.array((x,14,-1.)),.035,14,9.)
for p,o in((A,-14),(B_,14)): c=p+np.array((0,o,-1.)); tube('teakw',[c+np.array((-11,0,0)),c+np.array((11,0,0))],.16,6); [wire(p,c+np.array((x,0,0)),.04) for x in(-10,10)]
for x in(-3.4,3.4): wire((x,28,136.+2.-9.*.78),(x*.3,28,HO+1.),.035,3,0.)   # down to the Marconi room
quad('sea',[(-2500,-2500,-60),(2500,-2500,-60),(2500,2500,-60),(-2500,2500,-60)],[(0,0)]*4)
s_=np.array((-.62,.35,.70)); lamp(*(s_*200),3.6,(1.,.93,.82),.012,'SUN',to=(0,0,0))
eyes=[(s*x,y,z) for s in(1,-1) for x in(33,) for y in range(-355,104,17) for z in(5.4,1.)]+[(s*x,y,8.) for s in(1,-1) for x in(20,14) for y in(-90,-105,-130,-150,-275,-300,-320)]+[(x,y,z) for x in(-60,60) for y in range(-520,300,45) for z in(-20,4)]+[(x,y,40) for x in(-32,0,32) for y in range(-540,300,30)]+[(x,y,5.4) for x in(-40,-30,-18,-8,0,8,18,30,40) for y in(104,107)]+[(x,y,-12.) for x in(-10,12) for y in(140,205,235,265,-445,-500,-540)]+[(x,-368,5) for x in(-25,0,25)]+[(s*14,y,14.) for s in(1,-1) for y in(10,30,-15,-60,-170,-215,-240,-345)]+[(0,y,85.) for y in(66,-54,-172,-288)]+[(s*38.5,98,5) for s in(1,-1)]
eyes+=[(x,y,5.4) for x in(-9,0,9) for y in(N0-6,N0-14,WF-3,WF-11)]+[(x,WF+3,3) for x in(-6,6)]+[(s*12.7,(RY0+RY1)/2,5) for s in(1,-1)]
VIEWS=dict(gymdoor=((36,-42,5.4),(28,-35,4.5),70),court=((8,-396,-4.2),(14,-376,-5),80),br1=((0,N0-14.5,5.6),(0,N0,4.6),84),br2=((9,WF+2,5.6),(-12,N0-2,3.6),80),wh1=((0,WA+4.6,5.6),(0,WF,4.8),86),wh2=((10,WF-3,5.8),(-6,WA,4.8),88),wh3=((-10,WF-3,5.8),(6,WA,4.8),88),brf=((30,N0+22,2),(0,N0-6,5),62),fwd=((-20,150,-22),(18,186,-18),74),wing=((44,124,-4.2),(34,112,-4),80),aft=((10,-440,-22),(26,-428,-14),84),poop=((6,-448,-22),(-16,-464,-20),80),nest=((0,179.6,27.2),(0,300,-10),80),nest2=((16,205,-2),(0,178,6),70),roof=((34,60,9),(20,50,8),80),stern=((-34,-500,-13),(-20,-518,-12),74),aft2=((14,-398,-4),(24,-376,-3),74),prom=((32,-96,5.4),(35,-20,7.5),72),rau=((25,-372,5.6),(18,-260,14),68),boats=((31.5,-52,5.4),(43,-10,5.),70),port=((-32,-20,5.4),(-37,60,6),70),bridge=((8,103,5.4),(-14,113,5.),78),bow=((26,109.5,5.6),(0,260,-14),66),funnel=((-31,-150,5.4),(-4,-60,40),76),over=((150,150,70),(0,-60,0),60),high=((-160,-420,110),(0,-60,0),62),davit=((32.,-16.5,5.),(41,-17,6),62))
def nav(): return None
def nav_old():
    nb=[]
    return walkgrid(-46,46,-376,122,(33,-60,0),N=2,rad=.75,skip=('wire','rope','sea'),step=.85,layers=1,block=lambda x,y,z:(abs(x)>45.1 or z<-.5 or (z>4 and True) or (abs(x)>40.4 and 60<y<90)))
if __name__=='__main__': finish('boatdeck',eyes,VIEWS,[(33,-60,6.),(-33,-60,6.),(0,N0-10,5.6),(0,WF-8,5.6)],nav,sky=((1,1,1),1.,'d_sky.hdr'),res=4096,exposure=.62,extra=dict(move=MOVE,eye=[[-13.6,13.6,WF+.3,N0-.4,0,8.6,1.75],[-14,14,WA,WF-.3,0,8.8,3.1]],sun=dict(d=[-.62,.35,.70],c=[3.6,3.35,2.95]),far=1500,sky=dict(f='tex/d_sky.jpg',k=2.),sea=dict(z=-60),fog=['#c3d3e0',.00052]))
