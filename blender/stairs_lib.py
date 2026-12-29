"""Small stairs and ladders of the ship, and the rails round their openings. The deck builder calls
    flight(kind,W,L,R)   one flight in its own frame: foot at y 0, head at y L, climbing along +y, middle at x 0, W wide, L long on plan, R high, standing on z 0
    guard(kind,w)        the rail round the opening on the floor above: w long, middle at x 0, 3.3 ft high, its outer face (towards the opening) at y 0 and its thickness towards +y
    body(kind,W,L,R)     boxes (x0,x1,y0,y1,z0,z1) for the rail in the middle of a double flight, which the two side boxes leave out
Steps are counted as in deckkit.py (count), so feet stay on the treads. Spiral and ladder follow the line the visitor climbs there.
What is known of each kind. P plan or text of the time, O photograph, S later writer, G guess. The list with links is in research/FURNITURE.md.
  first   the squash stair and the two stairs beside the lounge. Place and size P. No photograph found, so the form is G: white closed strings and plain square balusters
          like the white first class passages (P), mahogany rail (G), pale linoleum treads with metal nosing as on the main staircase (P, S).
  second  the way out from F to D Deck beside the second class saloon. Oak P (Shipbuilder p. 98); moulded strings, turned balusters, rail and square newel O (Shipbuilder Fig. 112);
          tread covering with a dark edge O, its material G; soffit G.
  third   'double ladders, 4 ft each side' P (British report). Dark wood rail on white ball stanchions with two rods, swan-necked at the head O (Greenwich G10784, Olympic);
          steel strings and closed white risers G; teak treads with two brass plates each S (paint reference of the Titanic Research and Modeling Association, there for the open decks).
  crew    pipe rail that starts from the second ball of the stanchion at the head O (Welch H1528, Olympic 1911); steel strings, open chequered treads G.
  ladder  wide ones on the open decks: teak strings with round heads, flat teak treads with bright edges, pipe rails hooked back at the foot O (Barker, Titanic 1912; Rau, Olympic 1911);
          two brass plates to a tread and the woven grip on the rails S (as above). Narrow ones under 2 ft are the iron escapes: 'iron ladder' P (Barrett, British inquiry), form G.
  spiral  two iron spirals for the firemen P (British report; Hendrickson, British inquiry 4867), one from the galley P (Shipbuilder p. 104). Pole, plates and rails G."""
from furn import *
from geo import tube as _tube
def _hx(s): return tuple(round(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92,4) for c in(int(s[i:i+2],16)/255 for i in(1,3,5)))
def _m(n,c,r=.4,m=0.,k='paint',cut=2.6,sharp=None,tint=None,**a):
    c=_hx(c) if isinstance(c,str) else c; w=dict(k=k,cut=cut)
    if sharp: w['sharp']=sharp
    if tint: w['tint']=_hx(tint) if isinstance(tint,str) else tint
    mat('st_'+n,c,r,m,web=w,**(dict(a,bakecol=c) if 'tex' in a else a))
_m('white',(.79,.76,.69),.36); _m('join','#ECE8DD',.28,k='enamel'); _m('teak','#8E6A43',.58,k='wood',tex='oak.jpg',nrm='oak_n.png',ns=.5); _m('teakr','#4F3223',.30,k='varnish'); _m('mah','#5F2A1C',.26,k='varnish')
_m('oak','#9C7448',.36,k='varnish',tex='of_oak.jpg'); _m('oakr','#7D5836',.28,k='varnish'); _m('lino','#CFC6B2',.42,k='stone'); _m('brown','#6B5A45',.48,k='stone')
_m('brass',(.62,.42,.17),.28,1.,'metal'); _m('tract',(.60,.41,.17),.34,1.,'metal',nrm='fc_rib_n.png',ns=.8); _m('rod','#8E8D88',.30,.9,'metal'); _m('galv','#A9ABA6',.40,.6,'metal'); _m('iron','#4B4A47',.48,.35,'iron')
_m('chq','#5A5B59',.44,.45,'iron',nrm='k_plate_n.png',ns=1.); _m('grip','#B4A98F',.92,k='canvas'); _m('step','#6F706D',.40,.5,'iron')
NZ=.09   # how far a tread stands out over the riser below it
def count(W,L,R):
    """number of rises, going, rise and the y of the first riser, by the rule of deckkit.py"""
    N=round(R/.62) if L/max(1,round(R/.62)-1)>.6 else round(R/.8); g=min(.9,L/(N-1)); return N,g,R/N,L-(N-1)*g
# ================= shapes. All faces look outwards by construction
def prism(m,P,x0,x1,ax=(1.,0.),ends=True,sides=True,skip=(),across=True):
    """a side view P [(y,z)], anticlockwise with y to the right, carried from x0 to x1. ax: direction of the grain on the end faces; across: grain of the edges along x"""
    n=len(P); o=(P[0][0]*.31+x0*.17)%1
    if sides:
        for i in range(n):
            p,q=P[i],P[(i+1)%n]; l=math.dist(p,q)
            if i in skip or l<1e-4: continue
            quad(m,[(x0,*p),(x0,*q),(x1,*q),(x1,*p)],[(x0/4,o),(x0/4,o+l/2),(x1/4,o+l/2),(x1/4,o)] if across else [(o,x0/2),(o+l/4,x0/2),(o+l/4,x1/2),(o,x1/2)])
    if ends:
        f=lambda p:((p[0]*ax[0]+p[1]*ax[1])/4,(p[1]*ax[0]-p[0]*ax[1])/2); u=[f(p) for p in P]; add(m,[(x1,*p) for p in P],[tuple(range(n))],[u]); add(m,[(x0,*p) for p in P],[tuple(range(n))[::-1]],[u[::-1]])
def plank(m,p,q,x0,x1,th,show='udlrse'):
    """a slanting board from p to q, (y,z) of its upper face, between x0 and x1, th thick. Faces: u upper, d lower, l at x0, r at x1, s foot end, e head end"""
    (a,b),(c,e)=p,q; l=math.hypot(c-a,e-b); ny,nz=-(e-b)/l*th,(c-a)/l*th; A,B,a_,b_=(a,b),(c,e),(a-ny,b-nz),(c-ny,e-nz); o=(a*.13+x0*.21)%1; t=l/4
    F=dict(u=([(x0,*A),(x1,*A),(x1,*B),(x0,*B)],[(o,x0/2),(o,x1/2),(o+t,x1/2),(o+t,x0/2)]),d=([(x0,*a_),(x0,*b_),(x1,*b_),(x1,*a_)],[(o,x0/2),(o+t,x0/2),(o+t,x1/2),(o,x1/2)]),r=([(x1,*a_),(x1,*b_),(x1,*B),(x1,*A)],[(o,0),(o+t,0),(o+t,th/2),(o,th/2)]),l=([(x0,*A),(x0,*B),(x0,*b_),(x0,*a_)],[(o,th/2),(o+t,th/2),(o+t,0),(o,0)]),
        s=([(x0,*a_),(x1,*a_),(x1,*A),(x0,*A)],[(0,0),(0,.1),(.02,.1),(.02,0)]),e=([(x0,*B),(x1,*B),(x1,*b_),(x0,*b_)],[(0,0),(0,.1),(.02,.1),(.02,0)]))
    for k in show: quad(m,*F[k])
def rail(m,x,pts,prof,ends=(1,1)):
    """a closed section [(across,up)], anticlockwise seen from the foot, carried along pts [(y,z)] at x. ends: 1 rounded, 0 cut flat, None left open"""
    Q=np.array(pts,float); d=np.diff(Q,axis=0); l=np.linalg.norm(d,axis=1); T=d/l[:,None]; N=np.c_[-T[:,1],T[:,0]]; n=len(Q); C=np.array(prof,float); c=C.mean(0); S=np.r_[0,np.cumsum(l)].tolist(); rows=[]
    for i in range(n): v=N[max(i-1,0)]+N[min(i,n-2)]; v=v/np.linalg.norm(v); rows.append((Q[i],v/max(.4,float(v@N[min(i,n-2)])),C))
    if ends[0]: rows=[(Q[0]-T[0]*e,N[0],c+(C-c)*f) for e,f in((.085,.45),(.06,.80))]+rows; S=[-.085,-.06]+S
    if ends[1]: rows+=[(Q[-1]+T[-1]*e,N[-1],c+(C-c)*f) for e,f in((.06,.80),(.085,.45))]; S+=[S[-1]+.06,S[-1]+.085]
    k=len(prof); P=[[(x+a,q[0]+v[0]*b,q[1]+v[1]*b) for a,b in [*K,K[0]]] for q,v,K in rows]; w=np.r_[0,np.cumsum([math.dist(prof[i],prof[(i+1)%k]) for i in range(k)])]; grid(m,P,[[(t/4+x*.3,u/2) for u in w] for t in S])
    if ends[0] is not None: add(m,P[0][:-1],[tuple(range(k))],[[(0,0)]*k])
    if ends[1] is not None: add(m,P[-1][:-1],[tuple(range(k))[::-1]],[[(0,0)]*k])
def pipe(m,pts,r,seg=7): _tube(m,pts,r,seg,cap=False)
def turn(pts,k=4):
    """a bent bar: straight lengths with the corners rounded off. pts (x,y,z), corner radius as fourth number"""
    P=[np.array(p[:3],float) for p in pts]; o=[P[0]]
    for i in range(1,len(P)-1):
        u,v=P[i-1]-P[i],P[i+1]-P[i]; lu,lv=np.linalg.norm(u),np.linalg.norm(v); r=min(pts[i][3] if len(pts[i])>3 else .2,lu*.49,lv*.49); a,b=P[i]+u/lu*r,P[i]+v/lv*r; o+=[a*(1-t)**2+P[i]*2*t*(1-t)+b*t*t for t in np.linspace(0,1,k)]
    return np.array(o+[P[-1]])
def stanchion(x,y,z0,z1,balls=(),r=.042,b=.076,m='st_white',foot=True,seg=7):
    """white iron rail post with a ball at every rail"""
    P=[(.105,0),(.105,.028),(r*1.2,.055)] if foot else [(r,0)]
    for z in balls: P+=[(r,z-z0-.072),(b,z-z0-.028),(b,z-z0+.028),(r,z-z0+.072)]
    if not balls or z1-balls[-1]>.09: P+=[(r,z1-z0)]
    else: P=P[:-1]+[(b*.62,balls[-1]-z0+.062),(0,balls[-1]-z0+.074)]
    lathe(m,P,(x,y,z0),seg)
def post(m,x,y,prof,z0=0.):
    """a square post from (half width, height) pairs"""
    for (a,z),(b,w) in zip(prof,prof[1:]):
        c=lambda h,v:[(x-h,y-h,z0+v),(x+h,y-h,z0+v),(x+h,y+h,z0+v),(x-h,y+h,z0+v)]; A,B=c(a,z),c(b,w)
        for i in range(4): j=(i+1)%4; quad(m,[A[i],A[j],B[j],B[i]],[(z/4,i*.3),(z/4,i*.3+a),(w/4,i*.3+b),(w/4,i*.3)])
def tread(m,yf,yr,z,x0,x1,th=.12): prism(m,[(yf+.022,z-th),(yr,z-th),(yr,z),(yf+.03,z),(yf,z-.034),(yf,z-th+.026)],x0,x1,ends=False,skip=(1,))
def strip(m,yf,z,x0,x1,dep,n=1,gap=0.,lip=.085):
    """metal plates on a tread, bent down over its edge"""
    w=(x1-x0-gap*(n+1))/n; P=[(yf+dep,z+.007),(yf+.027,z+.007),(yf-.007,z-.034),(yf-.007,z-lip)]; s=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(P,P[1:])])]; s=s/s[-1]
    for i in range(n):
        a=x0+gap+i*(w+gap); b=a+w
        for (p,q),(t,u) in zip(zip(P,P[1:]),zip(s,s[1:])): e=lambda v:.0156+.0938*v; quad(m,[(a,*p),(a,*q),(b,*q),(b,*p)],[(.135,1-e(t)),(.135,1-e(u)),(.240,1-e(u)),(.240,1-e(t))])
def chequer(m,x0,x1,y0,y1,z,o=0.):
    """level chequered plate; the pattern repeats every 2 ft and never crosses the joint in the picture"""
    n=max(1,math.ceil((x1-x0)/1.95)); w=(x1-x0)/n; v=.012+(o*.37)%max(.01,.97-(y1-y0)/2)
    for i in range(n): a=x0+i*w; quad(m,[(a,y0,z),(a+w,y0,z),(a+w,y1,z),(a,y1,z)],[(.012,v),(.012+w/2,v),(.012+w/2,v+(y1-y0)/2),(.012,v+(y1-y0)/2)])
def outline(ya,y0,L,R,h,s,e,d):
    """side view of a string: its upper edge runs e above the line of the nosings, d deep (both upright), cut plumb at the foot and level with the floor above. The last two points are the ends of the upper edge"""
    top=lambda y:h+(y-y0+NZ)*s+e; b=top(ya)-d; P=[(ya,0.),(ya-b/s,0.)] if b<0 else [(ya,0.),(ya+.01,max(0.,b))]
    P+=[(L,top(L)-d)]; P+=[(L,R),(L-(top(L)-R)/s,R)] if top(L)>R else [(L,top(L))]; return P+[(ya,top(ya))]
HR=[(-.075,-.10),(.075,-.10),(.10,-.055),(.142,-.04),(.150,.02),(.115,.078),(.05,.10),(-.05,.10),(-.115,.078),(-.150,.02),(-.142,-.04),(-.10,-.055)]   # the broad dark rail of G10784
HS=[(-.055,-.095),(.055,-.095),(.062,-.045),(.098,-.03),(.106,.03),(.075,.075),(.03,.09),(-.03,.09),(-.075,.075),(-.106,.03),(-.098,-.03),(-.062,-.045)]   # a lighter one for joinery
def _string(P,q,W,m='st_white',a=.17,b=.14,c=.03):
    """steel side string: a plate with flanges turned outwards along its edges. q: side"""
    s=lambda u,v:tuple(sorted((q*(W/2-u),q*(W/2-v)))); prism(m,P,*s(a,b),sides=False); X=s(a,c); o='ud'+('r' if q>0 else 'l'); (y,z),(w,v)=P[1],P[2]; l=math.hypot(w-y,v-z); n=(-(v-z)/l*.032,(w-y)/l*.032)
    plank(m,P[-1],P[-2],*X,.032,o); plank(m,P[0],P[-1],*X,.032,o); plank(m,(y+n[0],z+n[1]),(w+n[0],v+n[1]),*X,.032,o)
def _bracket(x,q,y,z,m='st_brass'):
    """arm that holds a hand rail off a wall"""
    pipe(m,[(x+q*.24,y,z-.30),(x+q*.10,y,z-.29),(x,y,z-.20),(x,y,z-.08)],.02,5); lathe(m,[(0,-.03),(.045,-.03),(.045,.03),(0,.03)],(x+q*.22,y,z-.30),7)
# ================= the kinds
def lanes(W):
    """places of the rails that divide a broad third class flight: 'two ladders 4 ft wide' in each ladderway, British report"""
    n=1 if W<=5.6 else max(2,round(W/4.2)); return [-W/2+W*k/n for k in range(1,n)]
def _third(W,L,R,walls=''):
    N,g,h,y0=count(W,L,R); s=h/g; nos=lambda y:h+(y-y0+NZ)*s; ya=y0-.15; P=outline(ya,y0,L,R,h,s,.17,.17+h+NZ*s+.17); xi=W/2-.17; mid=lanes(W); e=[-xi,*[v for m in mid for v in(m-.06,m+.06)],xi]; LN=list(zip(e[::2],e[1::2]))
    for q in(-1,1): _string(P,q,W)
    for m in mid: prism('st_white',P,m-.06,m+.06)
    for k in range(N):
        y=y0+k*g; z=(k+1)*h
        for a,b in LN:
            quad('st_white',[(a,y,k*h),(b,y,k*h),(b,y,z-.11),(a,y,z-.11)],[(0,0)]*4); quad('st_white',[(b,y+.022,k*h),(a,y+.022,k*h),(a,y+.022,z-.11),(b,y+.022,z-.11)],[(0,0)]*4)
            if k<N-1: tread('st_teak',y-NZ,y+g+.022,z,a,b); strip('st_tract',y-NZ,z,a,b,.40,2,.10)
            else: tread('st_teak',L-NZ,L+.14,R+.006,a,b); strip('st_tract',L-NZ,R+.006,a,b,.20,2,.10)
    rz=lambda y:nos(y)+2.84; t=L-.03; X=[(-W/2+.09,'-' in walls,-1),(W/2-.09,'+' in walls,1)]+[(m,False,0) for m in mid]
    for x,w,q in X:
        b=ya+.10; Y=np.linspace(b,t,max(2,round((t-b)/3.7)+1))
        if w: rail('st_teakr',x-q*.12,[(b-.2,rz(b-.2)),(t+.2,rz(t+.2))],HR); [_bracket(x-q*.12,q,y,rz(y)) for y in Y]; continue
        rail('st_teakr',x,[(b-.18,rz(b-.18)),(t+.15,rz(t+.15))],HR); [pipe('st_rod',[(x,b,nos(b)+v),(x,t,nos(t)+v)],.020,5) for v in(1.02,1.93)]
        for y in Y[:-1]: stanchion(x,y,min(R,nos(y)+.17),rz(y)-.09,[nos(y)+1.02,nos(y)+1.93])
        z=nos(t); stanchion(x,t,R+.70,rz(t)-.09,[z+1.02,z+1.93],foot=False); pipe('st_white',turn([(x,t,R+.71),(x,t,R+.50,.12),(x,t+.24,R+.16,.10),(x,t+.27,R)],3)[::-1],.042); lathe('st_white',[(.10,0),(.10,.025),(.05,.05)],(x,t+.27,R+.006),7)
def _crew(W,L,R,walls=''):
    N,g,h,y0=count(W,L,R); s=h/g; nos=lambda y:h+(y-y0+NZ)*s; ya=y0-.13; dep=min(max(g*.98,.56),g+.16) if g<.6 else g*.98; P=outline(ya,y0,L,R,h,s,.10,.10+dep*s+.14); xi=W/2-.17; c=.034
    for q in(-1,1): _string(P,q,W)
    for k in range(N-1):
        y=y0+k*g-NZ; z=(k+1)*h; b=min(y+dep+.03,L); chequer('st_chq',-xi,xi,y+.02,b,z,k)
        for p,q in(((y+.02,z),(y,z-.018)),((y,z-.018),(y,z-.125)),((y,z-.125),(y+c,z-.125)),((y+c,z-.125),(y+c,z-c)),((y+c,z-c),(b,z-c)),((b,z-c),(b,z))): quad('st_step',[(-xi,*p),(-xi,*q),(xi,*q),(xi,*p)],[(0,0)]*4)
        for q in(-1,1): x=sorted((q*xi,q*(xi-.022))); box('st_white',*x,y+.10,b-.06,z-.16,z-c,skip='+z')   # angle bar under the tread
    y=L-NZ; quad('st_step',[(-xi,y,R-.11),(xi,y,R-.11),(xi,y,R+.004),(-xi,y,R+.004)],[(0,0)]*4); chequer('st_chq',-xi,xi,y,L+.16,R+.006,3); quad('st_white',[(-xi,L-.02,R-.62),(xi,L-.02,R-.62),(xi,L-.02,R),(-xi,L-.02,R)],[(0,0)]*4); quad('st_white',[(xi,L,R-.62),(-xi,L,R-.62),(-xi,L,R),(xi,L,R)],[(0,0)]*4); quad('st_white',[(-xi,L-.02,R-.62),(-xi,L,R-.62),(xi,L,R-.62),(xi,L-.02,R-.62)],[(0,0)]*4)
    rz=lambda y:nos(y)+2.82
    for q in(-1,1):
        x=q*(W/2-.09); b=ya+.09; e=L-.42
        if ('+' if q>0 else '-') in walls: x-=q*.12; pipe('st_galv',turn([(x+q*.22,b,rz(b)-.02),(x,b,rz(b)-.02,.10),(x,L+.1,rz(L+.1),.10),(x+q*.22,L+.1,rz(L+.1))]),.052,8); [_bracket(x,q,y,rz(y),'st_white') for y in np.linspace(b+.6,L-.4,max(2,round(L/3.5)))]; continue
        pipe('st_galv',turn([(x,b,min(R,nos(b)+.10)),(x,b,rz(b)-.10,.30),(x,e,rz(e),.34),(x,L+.08,R+3.02)],5),.052,8)   # rises out of the string at the foot, and runs into the lower ball at the head
        stanchion(x,L+.10,R+.006,R+3.36,[R+1.72,R+3.02,R+3.27],b=.082); Y=np.linspace(b,L,max(2,round((L-b)/3.4)+1))[1:-1]; [stanchion(x,y,min(R,nos(y)+.10),rz(y)+.05,[rz(y)],foot=False,b=.082) for y in Y]
def _wide(W,L,R):
    """open-deck ladder in teak"""
    y1=max(0.,L-R/3); a,b=np.array((y1,0.)),np.array((L-.32,R)); T=(b-a)/np.linalg.norm(b-a); n=np.array((-T[1],T[0])); at=lambda z:y1+(L-.32-y1)*z/R; N=round(R/.75); h=R/N; d=.30; xo=W/2-.10; xi=xo-.15; H=b+T*.12; sh=d/T[1]
    P=[(y1-sh,0.),(y1+sh,0.),*[tuple(H+n*(-d*math.cos(f))+T*(d*.72*math.sin(f))) for f in np.linspace(0,np.pi,7)]]
    for q in(-1,1):
        x=tuple(sorted((q*xi,q*xo))); prism('st_teak',P,*x,ax=tuple(T),across=False); [box('st_iron',x[0]-.012,x[1]+.012,u,v,0,w,skip='-z') for u,v,w in((y1-sh-.05,y1+sh+.05,.045),(y1-sh-.015,y1-sh+.05,.20),(y1+sh-.03,y1+sh+.05,.16))]
    for i in range(1,N): z=i*h; y=at(z); tread('st_teak',y-.31,y+.29,z,-xi,xi,.115); quad('st_teak',[(xi,y+.29,z-.115),(-xi,y+.29,z-.115),(-xi,y+.29,z),(xi,y+.29,z)],[(xi/4,0),(-xi/4,0),(-xi/4,.05),(xi/4,.05)]); strip('st_tract',y-.31,z,-xi,xi,.42,2,.08)
    for q in(-1,1):
        x=q*(xo+.075); top=R+3.06; i=np.array((x,at(2.1)-.98,2.1)); j=np.array((x,L-.12,top-.12)); e=(j-i)/np.linalg.norm(j-i)
        pipe('st_white',turn([(q*(xo-.01),at(1.05),1.05),(x,at(.92)-.20,.92,.12),(x,at(1.02)-.80,1.02,.30),(*i,.5),(*j,.16),(x,L+.10,top)],4),.050,8); pipe('st_grip',[i+e*.55,i+e*.60,j-e*.34,j-e*.29],[.050,.066,.066,.050],8)
        for z in np.arange(3.1,R-1.,2.9): c=i+(j-i)*((z+.45-2.1)/(top-.12-2.1)); pipe('st_white',[(q*(xo-.01),at(z)-.05,z),(x,at(z)-.12,z+.03),tuple(c)],.026,5)
        stanchion(x,L+.10,R+.004,top+.05,[R+1.02,R+2.04,top],b=.078)
def _escape(W,L,R):
    """narrow iron escape ladder"""
    y1=max(0.,L-R/3); a=np.array((y1+.22,0.)); b=np.array((L-.20,R)); T=(b-a)/np.linalg.norm(b-a); at=lambda z:a[0]+(b[0]-a[0])*z/R; N=round(R/.75); h=R/N; sh=.17/T[1]; xo=W/2-.05; xi=xo-.035; g=.42 if L<2.6 else .62
    for q in(-1,1): prism('st_iron',[(at(0)-sh,0.),(at(0)+sh,0.),(at(R)+sh,R),(at(R)-sh,R)],*sorted((q*xi,q*xo)),across=False)
    for i in range(1,N): z=i*h; y=at(z); box('st_step',-xi,xi,y-.17,y+.17,z-.035,z,skip='-x,+x,+z'); chequer('st_chq',-xi,xi,y-.17,y+.17,z,i)
    for q in(-1,1):
        x=q*xi; pipe('st_iron',turn([(x,at(1.1)-.02,1.1),(x,at(1.1)-g,1.1,.16),(x,at(R)-g,R,.4),(x,at(R)-.05,R+1.2,.3),(x,at(R)-.05,R+3.0,.16),(x,L+.14,R+3.0,.12),(x,L+.14,R)],3),.036,6); [pipe('st_iron',[(x,at(z),z),(x,at(z)-g,z)],.022,5) for z in np.arange(3.6,R-.6,2.6)]
def _spiral(W,L,R):
    D=max(W,L) if min(W,L)<3. else min(W,L); cy=D/2; ro=D/2-.13; rp=.155; N=round(R/.667); h=R/N; da=2*np.pi/N; A0=np.pi/2; at=lambda r,a,z:(r*math.cos(a),cy+r*math.sin(a),z); path=lambda a:R*(a-A0)/(2*np.pi)
    lathe('st_iron',[(.36,0),(.36,.05),(rp,.08),(rp,R),(rp-.012,R+.01),(rp-.012,R+3.1),(.19,R+3.13),(.19,R+3.19),(.09,R+3.24),(.13,R+3.32),(.10,R+3.42),(0,R+3.46)],(0,cy,0),10)
    def plate_(a0,a1,z,r1,n,lip,rim=False):
        A=np.linspace(a0,a1,n+1); P=[at(rp-.02,a0,z)]+[at(r1,a,z) for a in A]+[at(rp-.02,a1,z)]; m=(a0+a1)/2; c,s=math.cos(m),math.sin(m); uv=[(.5+((x*c+(y-cy)*s)-r1*.52)*.42,.5+(-x*s+(y-cy)*c)*.42) for x,y,_ in P]; w=z-.034; Z=[(0,0)]*4; t=(math.sin(a0)*.03,-math.cos(a0)*.03)
        add('st_chq',P,[tuple(range(len(P)))],[uv]); add('st_step',[(x,y,w) for x,y,_ in P],[tuple(range(len(P)))[::-1]],[uv[::-1]]); p,q=P[0],P[1]
        quad('st_step',[(p[0],p[1],z-lip),(q[0],q[1],z-lip),(q[0],q[1],z),(p[0],p[1],z)],Z); quad('st_step',[(q[0]-t[0],q[1]-t[1],z-lip),(p[0]-t[0],p[1]-t[1],z-lip),(p[0]-t[0],p[1]-t[1],w),(q[0]-t[0],q[1]-t[1],w)],Z); quad('st_step',[(q[0],q[1],z-lip),(p[0],p[1],z-lip),(p[0]-t[0],p[1]-t[1],z-lip),(q[0]-t[0],q[1]-t[1],z-lip)],Z)
        p,q=P[-1],P[-2]; quad('st_step',[(q[0],q[1],w),(p[0],p[1],w),(p[0],p[1],z),(q[0],q[1],z)],Z)
        if rim: B=[at(r1,a,z) for a in A]; [quad('st_step',[(*u[:2],w),(*v[:2],w),v,u],Z) for u,v in zip(B,B[1:])]
    for k in range(1,N): a=A0+da*k; z=k*h; plate_(a-da/2-.05,a+da/2+.01,z,ro+.01,2,.115); lathe('st_iron',[(.215,z-.36),(.215,z-.034)],(0,cy,0),8)
    plate_(A0+2*np.pi-da/2-.05,A0+2*np.pi+np.pi/4,R+.004,D/2+.05,3,.115,True); lathe('st_iron',[(.215,R-.36),(.215,R-.03)],(0,cy,0),8)   # landing: from the last tread to the edge of the opening
    B=np.linspace(A0+da/2-.05,A0+2*np.pi-da/2+.02,2*N-1); lo=[max(0.,path(a)-.44) for a in B]; hi=[min(path(a)+.42,R+.10) for a in B]; r2=ro+.034; U=[[(b/8,0),(b/8,.2)] for b in B]
    grid('st_iron',[[at(r2,a,u),at(r2,a,v)] for a,u,v in zip(B,lo,hi)],U); grid('st_iron',[[at(ro,a,u),at(ro,a,v)] for a,u,v in zip(B,lo,hi)],U,flip=True); grid('st_iron',[[at(ro,a,v),at(r2,a,v)] for a,v in zip(B,hi)],U,flip=True); grid('st_iron',[[at(ro,a,v),at(r2,a,v)] for a,v in zip(B,lo)],U)
    for i,q in((0,1),(-1,-1)): e=[at(ro,B[i],lo[i]),at(r2,B[i],lo[i]),at(r2,B[i],hi[i]),at(ro,B[i],hi[i])]; quad('st_iron',e[::q],[(0,0)]*4)
    a0,a1=np.radians(120.),np.radians(420.); rz=lambda a:path(a)+2.92; r=ro+.016; C=np.linspace(a0,a1,round(N*1.9)); pipe('st_galv',[at(r,a,rz(a)) for a in C],.050,7)
    for a in(a0,a1): z=max(0.,path(a)+.30); stanchion(*at(r,a,0)[:2],z,rz(a)+.05,[rz(a)],m='st_iron',foot=False,b=.082)
    for a in np.linspace(a0,a1,round(N*1.5))[1:-1]: pipe('st_iron',[at(r,a,path(a)+.38),at(r,a,rz(a))],.021,4)
# ---- joiner's stairs
def _bal1(x,y,z0,z1,m='st_join',a=.050): post(m,x,y,[(a,0),(a,z1-z0)],z0)
def _bal2(x,y,z0,z1,m='st_oak'):
    """turned baluster after Fig. 112: square ends, a long vase with a ring under it, a short one below"""
    H=z1-z0; b=.17*H if H>1.6 else .15*H; a=.092; post(m,x,y,[(a,0),(a,b),(.055,b+.03)],z0); post(m,x,y,[(.055,H-b-.03),(a,H-b),(a,H)],z0); h=H-2*b
    lathe(m,[(r,b+t*h) for r,t in((.050,.0),(.060,.07),(.082,.17),(.045,.27),(.070,.315),(.045,.36),(.088,.50),(.062,.68),(.046,.86),(.068,.90),(.050,.945),(.055,1.))],(x,y,z0),6)
def _newel1(x,y,H,z0=0.):
    post('st_join',x,y,[(.205,0),(.205,.46),(.17,.50),(.17,H-.30),(.20,H-.27),(.20,H-.20),(.17,H-.17),(.17,H)],z0); post('st_mah',x,y,[(.17,H),(.245,H),(.245,H+.055),(.21,H+.09),(0,H+.17)],z0)
def _newel2(x,y,H,z0=0.):
    t=H-.92; post('st_oak',x,y,[(.205,0),(.205,.80),(.18,.82),(.235,.86),(.235,.92),(.205,.94),(.215,1.02),(.17,1.06),(.17,t-.24),(.205,t-.20),(.19,t-.14),(.235,t-.09),(.235,t-.03),(.205,t),(.205,H)],z0)
    post('st_oakr',x,y,[(.205,H),(.255,H+.02),(.255,H+.08),(.15,H+.12)],z0); lathe('st_oakr',[(.14,H+.12),(.085,H+.16),(.10,H+.20),(.165,H+.29),(.175,H+.37),(.13,H+.46),(.05,H+.51),(0,H+.52)],(x,y,z0),10)
def _joiner(W,L,R,two,walls=''):
    N,g,h,y0=count(W,L,R); s=h/g; nos=lambda y:h+(y-y0+NZ)*s; ya=y0+.02; e=.24; d=e+h+NZ*s+.24; xi=W/2-.14; xo=W/2-.02; c=(xi+xo)/2; t=(1/math.hypot(1,s),s/math.hypot(1,s)); up=lambda y,v:(y,nos(y)+v); b=nos(ya)+e-d
    P=([(ya,0.),(ya-b/s,0.)] if b<0 else [(ya,b)])+[up(L,e-d),up(L,e),up(ya,e)]; body_,rail_,cover=('st_oak','st_oakr','st_brown') if two else ('st_join','st_mah','st_lino')
    for q in(-1,1):
        X=sorted((q*xi,q*xo)); prism(body_,P,*X,ax=t,across=False,skip=(len(P)-2,))
        rail(body_,q*c,[up(ya,e+.005),up(L,e+.005)],[(-.105,-.05),(.105,-.05),(.105,.02),(.075,.055),(-.075,.055),(-.105,.02)],(None,None))   # capping
        for v,w in(((-.20,.05),(-.42,.035),(-.62,.035)) if two else ((-.16,.035),(-.66,.035))):   # mouldings worked on the face of the string
            v+=e; y=max(ya,ya-(nos(ya)+v-.05)/s); pr=[(0,-w),(.03*q,-w*.4),(.03*q,w*.4),(0,w)]; rail(body_,q*xo,[up(y,v),up(L,v)],pr if q>0 else pr[::-1],(None,None))
    for k in range(N):
        y=y0+k*g; z=(k+1)*h; quad(body_,[(-xi,y,k*h),(xi,y,k*h),(xi,y,z-.10),(-xi,y,z-.10)],[(-xi/4,k*.21),(xi/4,k*.21),(xi/4,k*.21+h/2),(-xi/4,k*.21+h/2)]); u,v=(y-NZ,y+g) if k<N-1 else (L-NZ,L+.16); z=z if k<N-1 else R+.006
        tread('st_oak',u,v,z,-xi,xi,.11); quad(cover,[(-xi,u+.13,z+.004),(xi,u+.13,z+.004),(xi,v,z+.004),(-xi,v,z+.004)],[(0,0)]*4); strip('st_brass',u,z,-xi,xi,.14,lip=.075)
    a=ya-(b+.05)/s if b+.05<0 else ya; S0,S1=np.array(up(a,e-d+.05)),np.array(up(L,e-d+.05)); l=np.linalg.norm(S1-S0); T=(S1-S0)/l; nn=np.array((T[1],-T[0])); F=lambda u,v,k:(u,*(S0+T*v+nn*k))   # soffit, facing down
    quad(body_,[F(-xi,0,0),F(-xi,l,0),F(xi,l,0),F(xi,0,0)],[(0,-xi/2),(l/4,-xi/2),(l/4,xi/2),(0,xi/2)]); n=max(1,round(l/3.6))
    for i in range(n): u0,u1,v0,v1=-xi+.16,xi-.16,l*i/n+.14,l*(i+1)/n-.14; ring(body_,F,[(u0,v0),(u0,v1),(u1,v1),(u1,v0)],[(0,0),(-.03,.035),(-.08,.035),(-.10,0)]) if v1-v0>.4 else None
    z=float(S1[1]); quad(body_,[(xi,L,z),(-xi,L,z),(-xi,L,R),(xi,L,R)],[(0,z/2),(xi/2,z/2),(xi/2,R/2),(0,R/2)])   # the end under the landing
    rz=lambda y:nos(y)+2.80; NW=_newel2 if two else _newel1; f0,f1=ya-.19,L+.20
    for q in(-1,1):
        x=q*c
        if ('+' if q>0 else '-') in walls: x=q*(xi-.10); rail(rail_,x,[up(ya-.25,2.80),up(L+.15,2.80)],HS); [_bracket(x,q,y,rz(y)) for y in np.linspace(ya+.2,L-.3,max(2,round(L/3.2)))]; continue
        rail(rail_,x,[up(f0+.16,2.80),up(f1-.16,2.80)],HS,(None,None)); NW(x,f0,rz(ya)+.30); NW(x,f1,rz(L)-R+.62,R)
        n=max(2,round((L-ya)/(.60 if two else .40))); [(_bal2 if two else _bal1)(x,y,nos(y)+e+.03,rz(y)-.07) for y in np.linspace(ya,L,2*n+1)[1::2]]
def flight(kind,W,L,R,up=None,walls=''):
    """one flight, see the top of the file. walls: '-' and/or '+' for a side that stands against a wall (x<0, x>0): a hand rail on brackets there in place of posts. up is not needed: the way off a spiral is always +y"""
    c=CID[0]
    if kind=='spiral': _spiral(W,L,R)
    elif kind=='ladder': (_escape if W<2. else _wide)(W,L,R)
    elif kind in('first','second'): _joiner(W,L,R,kind=='second',walls)
    elif kind=='third': _third(W,L,R,walls)
    else: _crew(W,L,R,walls)
    KEEP.update(range(c,CID[0]))
def body(kind,W,L,R):
    if kind!='third': return []
    N,g,h,y0=count(W,L,R); return [(m-.07,m+.07,y0+k*(L-y0)/6,y0+(k+1)*(L-y0)/6,k*R/6,k*R/6+3.4) for m in lanes(W) for k in range(6)]
def guard(kind,w):
    """rail round the opening above a flight"""
    c=CID[0]
    def hand(m,pr,y,z,k): G=[[(x,y-p,z+v) for p,v in [*pr,pr[0]]] for x in(-w/2-k,w/2+k)]; grid(m,G,[[(x/4,i*.03) for i in range(len(pr)+1)] for x in(-w/2,w/2)],flip=True); [add(m,g[:-1],[tuple(range(len(pr)))[::o]],[[(0,0)]*len(pr)]) for g,o in((G[0],-1),(G[1],1))]
    if kind in('first','second'):
        two=kind=='second'; m,y=('st_oak' if two else 'st_join'),.112; box(m,-w/2,w/2,y-.095,y+.095,0,.13,skip='-z'); hand('st_oakr' if two else 'st_mah',HS,y,3.21,.03); box(m,-w/2,w/2,y-.055,y+.055,3.01,3.12,skip='+z')
        for q in(-1,1): post(m,q*(w/2-.09),y,[(.088,.13),(.088,3.01)])
        n=max(1,round((w-.36)/(.60 if two else .40))) if w>.7 else 0; [(_bal2 if two else _bal1)(x,y,.13,3.01) for x in (np.linspace(-w/2+.18,w/2-.18,2*n+1)[1::2] if n else [])]
    else:
        n=max(1,math.ceil((w-.3)/4.3)); a=w/2-.08; X=np.linspace(-a,a,n+1) if w>.5 else [0.]; m='st_white'
        if kind=='third': y=.152; Z=[.42,.98,1.54,2.10,2.66]; [stanchion(x,y,0,3.12,Z,b=.074) for x in X]; [pipe('st_rod',[(-w/2,y,z),(w/2,y,z)],.020,5) for z in Z]; hand('st_teakr',HR,y,3.20,.04)
        else: y=.082; Z=[1.10,2.18,3.24] if kind=='ladder' else [1.68,3.24]; [stanchion(x,y,0,3.29,Z,b=.080) for x in X]; [pipe('st_white' if kind=='ladder' else 'st_galv',[(-w/2,y,z),(w/2,y,z)],.046 if z>3 else .032,7 if z>3 else 6) for z in Z]
    KEEP.update(range(c,CID[0]))
# ================= samples for the viewer: STAIRS_SHOW=1 ./furn.sh piece stairs_lib 'show_*' .15 draws them at about half size, foot towards the camera, or head towards it for the names that end in _up
if os.environ.get('STAIRS_SHOW'):
    def _show(n,fn,k=.55,L=0.,deg=180,d=5.,h=5.):
        def f():
            fn(); g=GRP[0]; c,s=math.cos(math.radians(deg)),math.sin(math.radians(deg))
            for (gg,m),a in ACC.items():
                if gg==g: a['v']=[np.c_[(v[:,0]*c-(v[:,1]-L/2)*s)*k,(v[:,0]*s+(v[:,1]-L/2)*c)*k+d*.62,v[:,2]*k] for v in (np.asarray(u,float) for u in a['v'])]
        piece('show_'+n,5.,d,h,zc=3.)(f)
    for n,q in dict(first=('first',3.2,8.4,9.),second=('second',2.75,8.55,9.),third=('third',7.95,9.05,9.),third1=('third',3.2,7.75,8.),crew=('crew',3.05,8.95,9.),ash=('crew',2.2,4.8,8.5),ladder=('ladder',2.8,6.5,9.),escape=('ladder',1.25,2.,9.),spiral=('spiral',4.8,4.8,9.)).items():
        _show(n,lambda q=q:flight(*q),L=q[2]); _show(n+'_up',lambda q=q:flight(*q),L=q[2],deg=0)
    for n in('first','second','third','crew','ladder'): _show('guard_'+n,lambda n=n:guard(n,6.),k=.9,deg=0,d=1.,h=3.2)
