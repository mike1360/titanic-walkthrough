"""Furniture of the twelve staterooms fitted by H. P. Mutters and Zoon of The Hague: qa Queen Anne (B-60, C-65), em Empire (B-64, C-67), l6 Louis XVI (B-58, C-63), od Old Dutch (B-59, C-72), do and ds Modern Dutch in oak (B-57, C-70) and in sycamore (B-63, C-74).
Each set follows the photograph of its B Deck room (H1724 to H1732); what is seen, what the maker's own description adds and what is a guess: research/rooms/period1.md. Pictures: tex_period1.py. Materials start p1_.
The joiner's and upholsterer's functions come from furn_first.py. Cloth is laid on in feet and turned into pictures at the end by fit(), because the repeats are not square: REPS."""
from furn_first import *
from furn_first import _o
REPS=dict(p1_em_uph=(7.11/12,8.2/12),p1_em_silk=(5.0/12,5.1/12),p1_em_curt=(5.0/12,5.1/12),p1_em_cush=(6.4/12,6.4/12))   # feet across and up of one picture, as SIZE in tex_period1.py
DECK=next((a[4] for a in sys.argv if len(a)==6 and a[:4]=='deck' and a[4] in 'ABCDEFG' and a[5].isdigit()),'B')      # the section being built
def _rows(y,gap,L):
    r={}
    for n,h in L: p=round(h*1024/1.06); r[n]=(y,y+p); y+=p+gap
    return r
PASS=_rows(4,8,(('gimp',.050),('tie',.180),('tass',.115),('gall',.150),('inter',.290),('bull',.170))); PH=dict(gimp=.050,tie=.180,tass=.115,gall=.150,inter=.185,bull=.170); PASS['inter']=(514,693)   # rows of p1_pass.png, as there
def fit():
    for (g,m),a in ACC.items():
        if g==GRP[0] and m in REPS and not a.get('fit'): ru,rv=REPS[m]; a['uv']=[[(u/ru,v/rv) for u,v in f] for f in a['uv']]; a['fit']=1
def pc(name,w,d,h,body=None,light=(),src='',far_=None,**k):
    """register a piece whose cloth is measured in feet"""
    def deco(f):
        piece(name,w,d,h,body=body,light=light,src=src,**k)(lambda:(f(),fit()))
        if far_: far(name)(lambda:(far_(),fit()))
        return f
    return deco
# ================ materials
wood('p1_mahog','p1_mahog.jpg',.17,(.093,.016,.005)); metal('p1_line',(.66,.47,.19),.28); metal('p1_silver',(.80,.785,.74),.24); metal('p1_steel',(.62,.61,.58),.3)
def silk(n,tex,avg,rough=.37,k='linen',ns=1.,**a): w=a.pop('web',{}); mat(n,tex=tex+'.jpg',nrm=tex+'_n.png',ns=ns,rough=rough,bakecol=avg,web=dict(k=k,sharp=75,cut=1.5,**w),**a)
silk('p1_em_uph','p1_em_seat',(.273,.095,.074),.55); silk('p1_em_curt','p1_em_silk',(.265,.021,.034),two=True,web=dict(env=1.25)); silk('p1_em_cush','p1_em_cush',(.663,.516,.272),.36)
mat('p1_pass',tex='p1_pass.png',nrm='p1_pass_n.png',ns=1.,rough=.62,alpha=True,two=True,bakecol=(.45,.31,.11),web=dict(k='cloth',cut=1.5,sharp=80)); mat('p1_lace',tex='p1_lace.png',rough=.92,alpha=True,two=True,bakecol=(.74,.70,.61),web=dict(k='linen',cut=1.5,sharp=80)); mat('p1_em_pelm',tex='p1_em_pelm.png',nrm='p1_em_pelm_n.png',ns=1.,rough=.6,alpha=True,two=True,bakecol=(.215,.035,.035),web=dict(k='cloth',cut=1.5))
mat('p1_bulb_silk',(1,1,1),.8,emit=2.,tex='p1_pleat.jpg',two=True); mat('p1_bulb_red',(1,1,1),.8,emit=1.5,tex='p1_pleat_em.jpg',two=True); mat('p1_bulb_cut',(1,1,1),.3,emit=2.6,tex='p1_cut.jpg',two=True); mat('p1_bulb',(1,.86,.66),.4,emit=6.,two=True); mat('p1_candle',(.86,.83,.74),.35,web=dict(k='glaze',sharp=60)); mat('p1_cord',(.62,.56,.42),.8,web=dict(k='cloth',cut=3.)); mat('p1_em_mount',tex='p1_em_orn.png',nrm='p1_em_orn_n.png',ns=1.,rough=.33,metal=.9,alpha=True,two=True,bakecol=(.40,.20,.03),web=dict(k='metal',cut=2.))
if 'p1_dark' not in M: mat('p1_dark',(.030,.007,.009),.7,two=True,web=dict(k='cloth',cut=3.))
# ================ helpers
def tape(row,P,D,m='p1_pass',h=None,off=0.,sc=1.):
    """a braid or fringe from p1_pass.png along the points P, its lower side reaching out along the directions D"""
    P=np.asarray(P,float); D=np.broadcast_to(np.asarray(D,float),P.shape); D=D/(np.linalg.norm(D,axis=1,keepdims=True)+1e-9); s=cum(P)/(1.06*sc)+off; a,b=PASS[row]; h=(h or PH[row])*sc; grid(m,[[tuple(p),tuple(p+d*h)] for p,d in zip(P,D)],[[(t,1-a/1024),(t,1-b/1024)] for t in s])
def sheet(m,F,u0,u1,v0,v1,px,d=.012,N=1024,flipu=False):
    """a cut-out from an ornament sheet, laid on F. px: left, top, right, bottom in pixels"""
    a,b,c,e=px[0]/N,px[2]/N,1-px[3]/N,1-px[1]/N; a,b=(b,a) if flipu else (a,b); quad(m,[F(u0,v0,d),F(u1,v0,d),F(u1,v1,d),F(u0,v1,d)],[(a,c),(b,c),(b,e),(a,e)])
def inlay(m,F,P,d=.0015,w=.010): ring(m,F,P,[(0,d),(w,d)])      # thin line let into the wood round outline P
def rail3(m,P,w,h,up=(0,0,1),caps=True,rep=(4.,2.)):
    """flat bar bent through space: w across, h along up; w and h may change along the way"""
    P=np.asarray(P,float); n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; U=np.broadcast_to(np.asarray(up,float),P.shape); S_=np.cross(T,U); S_/=np.linalg.norm(S_,axis=1,keepdims=True)+1e-9; V=np.cross(S_,T); w=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w)); h=np.interp(np.linspace(0,1,n),np.linspace(0,1,len(np.atleast_1d(h))),np.atleast_1d(h)); L=cum(P); o=_o()
    c=[P+S_*(a*w/2)[:,None]+V*(b*h/2)[:,None] for a,b in((1,1),(-1,1),(-1,-1),(1,-1))]
    for i in range(4): a,b=c[i],c[(i+1)%4]; q=np.linalg.norm(a[0]-b[0]); grid(m,[[tuple(a[j]),tuple(b[j])] for j in range(n)],[[(L[j]/rep[0]+o[0],i*.23+o[1]),(L[j]/rep[0]+o[0],i*.23+o[1]+q/rep[1])] for j in range(n)],flip=True)
    if caps: [add(m,[tuple(c[i][k]) for i in range(4)],[(0,1,2,3) if k else (3,2,1,0)],[[(0,0),(.05,0),(.05,.05),(0,.05)]]) for k in(0,-1)]
    return c
def board(m,x,y0,y1,z0,z1,t,skip=''): box(m,x-t/2,x+t/2,y0,y1,z0,z1,skip=skip)
def drape(m,path,z1,z0,n=7,amp=.085,tie=None,C=None,full=1.9,bulge=.12,spread=.40,open_=.45,rows=None,seed=0,sub=6,k=2.5,trim=None):
    """a curtain hung along a path seen from above (outside to the right of travel). tie, C: height and place where a band gathers it; below the band it opens again. trim: a row of p1_pass.png down both edges"""
    P=np.asarray(path,float); s=cum(P); K=n*sub; S_=np.linspace(0,1,K+1); L=s[-1]; bx=[np.interp(S_*L,s,P[:,i]) for i in(0,1)]; N=offs(P); nx=[np.interp(S_*L,s,N[:,i]) for i in(0,1)]; q=np.hypot(*nx)+1e-9; nx=[a/q for a in nx]; ph=np.random.default_rng(seed).random(6)*6.28
    Z=rows or ([z1,z1-.25]+list(np.linspace(z1-.9,z0+.02,7)) if tie is None else [z1,z1-.25,*np.linspace(z1-.9,tie+1.25,4),tie+.80,tie+.42,tie+.16,tie,tie-.16,tie-.45,(tie+z0)/2-.05,z0+.35,z0]); e=np.array(P[-1])-P[0]; e=e/(np.linalg.norm(e)+1e-9); nn=np.array([e[1],-e[0]]); G=[];U=[]
    w=np.sin(2*pi*n*S_+.8*np.sin(S_*9+ph[0]))*(.80+.25*np.sin(S_*17+ph[1]))+.18*np.sin(2*pi*n*2*S_+ph[2])
    for i,z in enumerate(Z):
        if tie is None: g=0.; a=amp*(.62+.38*min(1.,(z1-z)/.8))
        else: t=(z1-z)/(z1-tie); g=min(1.,t)**k if z>=tie else 1-open_*((tie-z)/(tie-z0))**.75; a=amp*(.55+.45*min(1.,(z1-z)/.8))*(1-.30*g)
        b=bulge*(math.exp(-((z-(tie+.62))/.50)**2) if tie is not None and z>tie else 0.)*(1.); r=[];
        wob=.02*np.sin(S_*5+z*1.3+ph[3]); fz=w*np.cos(.18*np.sin(z*1.1+ph[4]))+.10*np.sin(S_*31+z*.9)
        for j,t_ in enumerate(S_):
            p=np.array([bx[0][j],bx[1][j]]); m_=np.array([nx[0][j],nx[1][j]])
            if tie is not None: c=np.array(C)+e*(t_-.5)*spread*(1. if z>=tie else 1.+1.1*((tie-z)/(tie-z0)))+nn*(.10*(1-(2*t_-1)**2)); p=p*(1-g)+c*g; m_=m_*(1-g)+nn*g; m_=m_/(np.linalg.norm(m_)+1e-9)
            p=p+m_*(a*fz[j]+b*(.35+.65*math.sin(pi*t_))+wob[j]*(1-g)); r.append((p[0],p[1],z+(.03*math.sin(t_*pi*2*n) if tie is not None and tie<z<tie+.5 else 0)))
        G.append(r); U.append([(t_*L*full,z) for t_ in S_])
    G=np.transpose(np.array(G),(1,0,2)); grid(m,G,np.transpose(np.array(U),(1,0,2)))
    if trim:
        for j,sg in((0,-1),(-1,1)): E=G[j]; o=np.array(G[j]-G[1 if j==0 else -2]); o[:,2]=0; o/=np.linalg.norm(o,axis=1,keepdims=True)+1e-9; tape(trim,E,o,h=.085)
    return G
def band(C,z,a,b,tilt=(0.,0.),row='tie',n=18,h=None):
    """tie-back: a loop of braid round a gathered curtain, tilted by so many feet along x and y"""
    T=np.linspace(0,2*pi,n+1); P=[(C[0]+a*cos(t),C[1]+b*sin(t),z+tilt[0]*cos(t)+tilt[1]*sin(t)) for t in T]; tape(row,P,[(.18*cos(t),.18*sin(t),-1.) for t in T],h=h)
def plump(m,trim,w,h,t,at,lean_=20.,yaw=0.,roll=0.,n=9,o=(0.,0.),hollow=.075,cord=.011,seed=1,fr=None):
    """a down cushion that leans: w by h feet, t thick, its lower edge at the point at. The sides are drawn in, the corners stand out in points; roll turns it in its own plane"""
    r=np.random.default_rng(seed); ph=r.random(5)*6.28; q=np.sin(np.linspace(-1,1,n+1)*pi/2)*.55+np.linspace(-1,1,n+1)*.45; G=[[],[]]; U=[[],[]]; R_=math.radians(roll); cr,sr=cos(R_),sin(R_)
    for s_ in(0,1):
        for u in q:
            g=[];uv=[]
            for v in q:
                x=u*(1-hollow*(1-v*v)); z=v*(1-hollow*(1-u*u)); k=max(0.,(1-abs(u)**2.6)*(1-abs(v)**2.6))**.62; y=t/2*k*(1+.07*sin(u*4+ph[0])*sin(v*3+ph[1])); c=max(0.,abs(u)+abs(v)-1.05); y+=.020*c*sin(12*math.atan2(abs(v)+.01,abs(u)+.01)+ph[2])*(k>0)*(1. if k>.05 else 0.); a_,b_=x*w/2,z*h/2; a_,b_=a_*cr-b_*sr,a_*sr+b_*cr; g.append((a_,(1 if s_==0 else -.85)*y,b_)); uv.append((x*w/2+o[0],z*h/2+o[1]))
            G[s_].append(g); U[s_].append(uv)
    lo=min(p[2] for g in G[0] for p in g); f=lambda V:spin(yaw)(lean(lean_)(np.asarray(V,float)-[0,0,lo]))+np.array(at,float)
    with moved(f): grid(m,G[0],U[0],flip=True); grid(m,G[1],U[1]); E=[G[0][i][0] for i in range(n)]+[G[0][n][j] for j in range(n)]+[G[0][i][n] for i in range(n,0,-1)]+[G[0][0][j] for j in range(n,-1,-1)]; tube(trim,E,cord,3,cap=False) if trim else None; fr and (lambda Q:tape(fr[0],Q,np.array(Q)-np.mean(Q,axis=0),h=fr[1]))(E+E[:1])
def shade(x,y,z,r0,r1,h,n=20,tex=2.,m='p1_bulb_silk',rim='p1_cord'):
    """pleated silk shade, r0 at the top, r1 at the bottom, which is at z"""
    grid(m,[[(x+cos(a)*r1,y+sin(a)*r1,z),(x+cos(a)*(r0*.45+r1*.55),y+sin(a)*(r0*.45+r1*.55),z+h*.46),(x+cos(a)*r0,y+sin(a)*r0,z+h)] for a in np.linspace(0,2*pi,n+1)],[[(i/n*tex,v) for v in(0,.46,1)] for i in range(n+1)])
    if rim: [tube(rim,[(x+cos(a)*r,y+sin(a)*r,q) for a in np.linspace(0,2*pi,n//2+1)],.010,3,cap=False) for r,q in((r1,z),(r0,z+h))]
def lyre(x,y,z,m='p1_silver'):
    """table lamp of the Dutch rooms: square foot, baluster, two arms bent like a lyre, pleated shade (B-64, B-60, B-58)"""
    for a,b,c in((.19,0,.035),(.165,.035,.06)): box(m,x-a,x+a,y-a,y+a,z+b,z+c,skip='-z')
    grid(m,[[(x+sx*a,y+sy*a,z+h) for a,h in((.150,.06),(.105,.10),(.060,.155),(.040,.20))] for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1),(1,1))],[[(0,0)]*4]*5); lathe(m,[(.036,.19),(.052,.225),(.028,.26),(.040,.33),(.050,.38),(.030,.46),(.044,.49),(.030,.52)],(x,y,z),8)
    for s in(-1,1): tube(m,crom([(x+s*.02,y,z+.51),(x+s*.13,y,z+.55),(x+s*.165,y,z+.68),(x+s*.13,y,z+.80),(x+s*.135,y,z+.88)],2),.016,5)
    lathe(m,[(.012,.52),(.045,.62),(.055,.70),(.048,.76),(.0,.77)],(x,y,z),7); shade(x,y,z+.88,.215,.36,.44,18); lathe('p1_bulb',[(0,.80),(.05,.86),(.06,.94),(0,1.02)],(x,y,z),6)
    tube('p1_cord',crom([(x+.02,y-.03,z+.60),(x+.05,y-.10,z+.42),(x+.03,y-.13,z+.20),(x+.08,y-.24,z+.015),(x+.20,y-.42,z+.012)],3),.009,3)
LYRE=lambda x,y,z:(x,y,z+1.05,42.,(1,.80,.56),.12)
def basket(F,u,v,w=.44,h=.16,d=.20):   # nickel wire basket by the bed, for watch and handkerchief (B-64)
    P=lambda k,z:[F(u+q*w*k,v+z,.02+e*d*k) for q,e in((-1,0),(-1,.75),(-.8,1),(.8,1),(1,.75),(1,0))]; [tube('ff_nick',P(k,z),r,4) for k,z,r in((1.,0,.012),(.90,-h*.5,.007),(.80,-h,.010))]; tube('ff_nick',[F(u-w,v,.02),F(u+w,v,.02)],.011,4); [tube('ff_nick',[F(u+q*w,v,.02+e*d),F(u+q*w*.8,v-h,.02+e*d*.8)],.006,3,cap=False) for q,e in[(k/6.,1. if abs(k)<5 else .8) for k in range(-6,7,2)]+[(-1,.4),(1,.4)]]; tube('ff_nick',crom([F(u-w,v,.02),F(u-w*.7,v+.09,.02),F(u,v+.05,.02),F(u+w*.7,v+.09,.02),F(u+w,v,.02)],3),.008,3)
# ================ em: Empire. B-64 and C-67, after H1729. Dark mahogany with thin brass lines
X_ST['em']={}
S['em']=dict(w='p1_mahog',line='p1_line',met='ff_brass',han='ring',leg='sq',cloth='p1_em_uph',rep=1.,pipe='ff_gimp_gold',marb='ff_marb',gimp='ff_gimp_gold')
EM_=([(0,0),(.012,.012),(.030,.012),(.042,.002)])      # small raised moulding round the panels
def panels_em(F,a,b,z0,z1,n=2,gap=.15,d=0.,m='p1_mahog'):
    """flat panels as on the bed ends: a small moulding, and a bright brass line well inside it"""
    w=(b-a-gap*(n-1))/n
    for i in range(n): p=a+i*(w+gap); ring(m,F,R(p,p+w,z0,z1),[(k,d+h) for k,h in EM_]); k=min(.135,w*.16); inlay('p1_line',F,R(p+k,p+w-k,z0+k,z1-k),d+.0015,.011)
def end_em(x,s,A,B,zt,n=2,fin=False):
    """head or foot end of the Empire bed, its show side towards s: broad top rail with a long inlaid field, two panels below, square corner posts"""
    m='p1_mahog'; zr=zt-.40
    board(m,x,A,B,.34,zr,.075); sweep(m,[(x,A,0),(x,B,0)],[(-.052,zr),(.052,zr),(.052,zt-.05),(.066,zt-.04),(.066,zt-.015),(.045,zt),(-.045,zt),(-.066,zt-.015),(-.066,zt-.04),(-.052,zt-.05),(-.052,zr)],caps=False)
    for q in(1,-1):
        F=SX(x+q*.052,q); inlay('p1_line',F,R(A+.13,B-.13,zt-.29,zt-.16),.0015,.011); G=SX(x+q*.0375,q); sweep(m,[(x+q*.0375,A,zr),(x+q*.0375,B,zr)][::q],[(0,-.035),(.012,-.030),(.014,0)],caps=False); panels_em(G,A+.12,B-.12,.44,zr-.26,n)
    for y in(A,B):
        loft(m,[(x,y,zt+(.03 if fin else -.0),.085,.085),(x,y,.10,.085,.085)]); loft('ff_brass',[(x,y,.10,.088,.088),(x,y,.0,.070,.070)])
        inlay('p1_line',SX(x+s*.085,s),R(y-.045,y+.045,.40,zt-.10),.0015,.008)
        if fin: lathe(m,[(.10,zt+.03),(.10,zt+.055),(.045,zt+.075),(.050,zt+.10),(.088,zt+.155),(.092,zt+.20),(.070,zt+.255),(0,zt+.285)],(x,y,0),10); lathe('ff_brass',[(.050,zt+.075),(.060,zt+.088),(.050,zt+.10)],(x,y,0),8)
        else: rect(m,TP(zt),x-.085,x+.085,y-.085,y+.085)
def bed_em(W=3.1,L=6.6,canopy=False,free=False):
    m='p1_mahog'; x0,x1=-L/2+.10,L/2-.10; A,B=.10,W-.10; end_em(x0,-1,A,B,3.96,2,True); end_em(x1,1,A,B,2.87,2)
    for y,q in((B,1),(A,-1)): box(m,x0,x1,y-.035,y+.035,1.05,1.52); inlay('p1_line',(FR if q>0 else BK)(y+q*.035),R(x0+.3,x1-.3,1.16,1.41))
    zt=2.16; cover('ff_linen',x0+.06,x1-.07,.14,W-.14,zt,1.5,1.5,1.5,seed=5); lx=1.46
    for k,(px,tl) in enumerate(((x0+.80,7),(x0+.72,17))): pil('ff_linen',px,W/2,zt+.20+k*.34,lx,W-.42,.54,tl,2*(-1)**k,(9,9),o=(0,.3*k))
    quilt('ff_down_wine',x0+1.62,x1-.09,.17,W-.09,zt+.03,.10,nx=18,ny=12,puff=.20)
    gath('ff_satn_wine',[(x1-.10,B+.045),(x0+.10,B+.045)],1.56,.07,1.,.46,.115,rows=3,full=1.6,sam=5,hem='ff_satn_wine'); gath('ff_satn_wine',[(x0+.10,A-.005),(x1-.10,A-.005)],1.10,.07,1.,.62,.06,rows=1,sam=3)
    if canopy: canopy_em(W,L)
def canopy_em(W,L):
    """the open frame over the big bed: a mahogany cornice on the foot and the long side only, held at the outer corner by a rod from the ceiling; stiff pelmet in scallops; two curtains of the wall silk"""
    m='p1_mahog'; X,Y=L/2-.02,W-.02; Z=7.42; P=[(X,0.),(X,Y),(-L/2,Y)]; sweep(m,[(x,y,Z) for x,y in P],[(-.10,-.30),(.0,-.30),(.0,-.215),(.024,-.205),(.024,-.185),(.010,-.175),(.012,-.125),(.050,-.075),(.075,-.066),(.075,-.045),(.098,-.036),(.098,0),(-.10,0),(-.10,-.30)],caps=True)
    n0,n1=max(1,round(W/1.40)),max(1,round(L/1.40)); z1=Z-.115; h=.78; q=.012
    quad('p1_em_pelm',[(X+q,Y+q,z1-h),(X+q,0.,z1-h),(X+q,0.,z1),(X+q,Y+q,z1)],[(0,0),(n0,0),(n0,1),(0,1)]); quad('p1_em_pelm',[(X+q,Y+q,z1-h),(-L/2,Y+q,z1-h),(-L/2,Y+q,z1),(X+q,Y+q,z1)],[(0,0),(n1,0),(n1,1),(0,1)])
    for p,d in(((X+q+.006,Y-.07),(0,1,0)),((X-.07,Y+q+.006),(1,0,0))): tape('gimp',[(*p,z1-.06),(*p,z1-.60)],d,h=.045); [quad('p1_dark',[(a,b,z1-.65),(a+d[0]*.075,b+d[1]*.075,z1-.65),(a+d[0]*.075,b+d[1]*.075,z1-.0),(a,b,z1-.0)],[(0,0)]*4) for a,b in((p[0]-.003+d[0]*.045*(d[0]>0),p[1]-.003+d[1]*.045*(d[1]>0)),)]
    tube('ff_brass',[(X-.05,Y-.05,Z),(X-.05,Y-.05,8.71)],.022,6); lathe('ff_brass',[(.06,0),(.06,.02),(.028,.05),(.0,.05)],(X-.05,Y-.05,Z),8)
    c='p1_em_curt'; a=X-.03; b=Y-.02   # curtain round the outer corner of the foot, and one at the head
    drape(c,crom([(a,b-1.46),(a,b-.62),(a-.01,b-.14),(a-.12,b-.01),(a-.55,b),(a-1.25,b)],4),6.72,.05,7,.125,1.74,(a+.01,b+.05),1.9,.26,.36,.50,seed=3,trim='tass',sub=7,k=3.7)
    band((a-.02,b+.03),1.80,.255,.215,(-.02,-.16)); [tube('p1_cord',crom([(a-.10,b-.20,1.98),(a-.13,b-.30,2.18),(a-.10,b-.22,2.36)],3),.012,4)]
    drape(c,[(-L/2+.98,b),(-L/2+.04,b)],6.72,.05,4,.100,2.36,(-L/2+.20,b+.03),1.9,.12,.26,.42,seed=8,trim='tass'); band((-L/2+.20,b+.05),2.42,.185,.165,(-.05,-.10))
BODY4=[(-3.3,3.3,0,4.05,0,3.9)]
for n_,w_,c_ in(('bed_em',3.1,False),('bed4_em',4.1,True)): pc(n_,6.6,w_,7.45 if c_ else 4.25,body=[(-3.3,3.3,0,w_-.05,0,3.2)],src='Titanic B-64, H1729',zc=3.4 if c_ else 1.9,far_=(lambda w_=w_,c_=c_:(far_bed('em',w_,6.6,4.0,2.87,val='ff_satn_wine',sp='ff_linen',quil='ff_down_wine',zt=2.2)(),fbox(('p1_mahog',3.2,3.38,0,4.12,7.1,7.42),('p1_mahog',-3.3,3.38,4.0,4.16,7.1,7.42),('ff_satn_wine',3.24,3.33,0,4.06,6.6,7.1),('ff_satn_wine',-3.3,3.3,4.03,4.09,6.6,7.1),('ff_satn_wine',2.5,3.34,2.9,4.12,.1,6.7),('ff_satn_wine',-3.3,-2.5,3.9,4.1,.1,6.7)) if c_ else None)))(lambda w_=w_,c_=c_:bed_em(w_,canopy=c_))
def loft_end(c,sec,y0,y1,rep=1.): ext(c,sec,y0,y1,4,rep,'y',(0.,0.),up=True)
def sofa_em():
    """day bed of B-64: the left end open, a low back that begins a third of the way along, the right end raised and rolled over, with a white crochet cover"""
    m='p1_mahog'; c='p1_em_uph'; a,b=-2.97,2.97; D=2.24; zb=.62; zs=1.52
    P=[(b,.04),(b,D-.03),(a+.06,D-.03)]; sweep(m,[(x,y,0) for x,y in P],[(-.05,zb-.19),(.0,zb-.18),(.0,zb-.035),(.014,zb-.02),(.0,zb)],caps=False); inlay('p1_line',FR(D-.03),R(a+.25,b-.15,zb-.145,zb-.06)); [loft(m,[(x,y,zb-.17,.075,.075),(x,y,.05,.050,.050)]) for x in(a+.17,-.05,b-.12) for y in((D-.13,.13) if x!=-.05 else(D-.13,))]; [loft('ff_brass',[(x,D-.13,.05,.053,.053),(x,D-.13,0,.045,.045)]) for x in(a+.17,-.05,b-.12)]
    cap(c,FR(D-.04),R(a+.30,b-.01,zb,zs+.04),.0,1.); cap(c,SX(b-.01,1),R(.06,D-.04,zb,zs+.04),0.,1.); tape('gimp',[(b-.01,D-.032,zb+.048),(a+.10,D-.032,zb+.048)],(0,0,-1)); tape('gimp',[(b-.004,.06,zb+.048),(b-.004,D-.04,zb+.048)],(0,0,-1))
    cush(c,a+.62,b-.0,.10,D-.02,zs,1.60,.07,10,5,1.,(0,0),'ff_gimp_gold',.014,.04,'fl',bul=.025)
    x1=1.02; zt=2.40; bk=[(.34,1.56),(.33,1.80),(.29,2.05),(.21,2.24),(.15,zt-.05)]; ext(c,bk,a+.55,x1-.05,7,1.,up=True); box(m,a+.3,x1+.02,0,.13,zt-.075,zt,skip='-y'); sweep(m,[(x1+.02,.13,zt),(a+.3,.13,zt)],[(0,-.075),(.022,-.06),(.030,-.035),(.018,-.005),(0,0)],caps=False); box(m,x1-.06,x1+.05,0,.36,zs+.0,zt+.03); sweep(m,[(x1-.06,.345,1.96),(a+.55,.345,1.96)],[(0,-.06),(.020,-.05),(.026,0),(.020,.05),(0,.06)],caps=False); top(m,three(x1-.08,x1+.07,.38),zt+.055,SQ); rect(m,BK(0.),a+.3,x1,zb,zt)
    sec=[(-2.33,1.55),(-2.34,1.86),(-2.38,2.14),(-2.45,2.36),(-2.53,2.52),(-2.64,2.61),(-2.77,2.61),(-2.88,2.53),(-2.93,2.41),(-2.90,2.28),(-2.86,2.10),(-2.86,1.4),(-2.90,.64)]; ext(c,sec,.06,D-.05,5,1.,'y',(0,0),up=True); E=[tuple(p) for p in crom(sec,2)]+[(-2.33,.64)]; cap(c,FR(D-.05),E[::-1],.0,1.); tape('gimp',[(x,D-.045,z) for x,z in E[:-1]],[(0,-0.,-1.) if i>len(E)*.55 else (((-2.70-x),0,(2.38-z)) if z>2.2 else (-1,0,0)) for i,(x,z) in enumerate(E[:-1])],h=.042); knob('ff_brass',FR(D-.05),-2.73,2.40,.0,.055,8)
    rect(m,BK(.0),a+.05,a+.65,zb,2.2); ext(c,[(-2.30+.20*cos(t),1.80+.20*sin(t)) for t in np.linspace(-.5*pi,1.5*pi,13)],.10,D-.10,2,1.,'y'); [cap(c,FR(D-.10),[(-2.30+.20*cos(t),1.80+.20*sin(t)) for t in np.linspace(0,2*pi,14)[:-1]],.0,1.),knob('ff_gimp_gold',FR(D-.10),-2.30,1.80,.0,.035,6)]
    s0=[(x+.004,z) for x,z in sec[1:11]]; q=crom(s0,2); N=np.gradient(q,axis=0); N/=np.linalg.norm(N,axis=1,keepdims=True); q=q+np.c_[N[:,1],-N[:,0]]*.016; l=cum(q); k=min(l[-1],2.12); y0,y1=.07,2.19; r=l<=k+.05; grid('p1_lace',[[(x,y0+(y1-y0)*t,z+.004*math.sin(t*23+i)) for t in np.linspace(0,1,5)] for i,(x,z) in enumerate(q[r])],[[(t,.02+w/2.2) for t in np.linspace(0,1,5)] for w in l[r]])
    plump('p1_em_cush','ff_gimp_gold',1.62,1.52,.62,(2.12,.46,1.62),17,-7,3,seed=4); plump('ff_satn_wine','ff_gimp_wine',1.45,1.40,.60,(-1.62,1.12,1.60),40,-62,-9,seed=9)
pc('sofa_em',6.,2.3,2.75,src='Titanic B-64, H1729',zc=1.4,far_=lambda:(fbox(('p1_em_uph',-2.4,2.96,.3,2.2,.62,1.62),('p1_em_uph',-2.5,1.,.05,.34,1.5,2.35),('p1_mahog',-2.7,1.05,0,.14,2.32,2.42),('p1_em_uph',-2.93,-2.36,.06,2.2,.62,2.35),('p1_lace',-2.95,-2.40,.07,2.21,2.1,2.63),('p1_mahog',-2.95,2.95,.05,2.2,.42,.62,'-z,+z'),('p1_em_cush',1.6,3.0,.25,.7,1.62,2.9)),[box('p1_mahog',x-.06,x+.06,2.05,2.17,0,.45,skip='-z,+z') for x in(-2.8,2.85)]))(sofa_em)
def frontleg_em(x,y,z1=1.10):   # round, tapering, three rings under the block at the corner of the seat
    m='p1_mahog'; turned(m,x,y,[(0,0),(.036,0),(.040,.05),(.064,.80),(.066,.86)],10); turned(m,x,y,[(.066,.86),(.080,.872),(.080,.890),(.066,.900),(.066,.915),(.080,.925),(.080,.943),(.066,.953),(.066,.968),(.082,.980),(.082,1.00),(.068,1.012),(.074,z1)],10); box(m,x-.076,x+.076,y-.076,y+.076,z1,1.395,skip='-z')
def seat_em(E,cy,zr=1.36,dome=.20,fr=1.14):
    """bowed seat rail of plain mahogany, a domed seat whose cloth is nailed down through a gimp"""
    m='p1_mahog'; c='p1_em_uph'; top(m,E,zr,[(-.03,fr-zr),(0,fr-zr),(0,0)],face=True); R_=[(1.,0),(1.014,.06),(.965,.60*dome),(.74,.87*dome),(.40,.98*dome),(0,dome)]; n=len(E); C=(0,cy); E2=[(x*.965,cy+(y-cy)*.965) for x,y in E]; Q=E2+E2[:1]
    grid(c,[[(x*k,cy+(y-cy)*k,zr+z) for k,z in R_] for x,y in Q],[[(x*k,-(cy+(y-cy)*k)) if z>.03 else (x,-y-.06) for k,z in R_] for x,y in Q]); tape('gimp',[(x*1.010,cy+(y-cy)*1.010,zr+.050) for x,y in E2],[(x*.12,(y-cy)*.12,-1) for x,y in E2],h=.046)
def dseat(h,D,y0=.22,n=9,k=.62,hb=None): hb=hb or h; return [(hb,y0),(h,D*.62)]+[(h*cos(t)**k if cos(t)>0 else -h*(-cos(t))**k,D*.62+(D-.05-D*.62)*sin(t)**.80) for t in np.linspace(.30,pi-.30,n)]+[(-h,D*.62),(-hb,y0)]
def chair_em():
    """side chair: a flat outer frame, in it a narrower frame with two bars that cross in a small block"""
    m='p1_mahog'; W,D,H=1.5,1.52,2.95; h=.66; E=dseat(h,D,.14,hb=.60); seat_em(E,.80,dome=.17); w=.066
    for s in(-1,1): loft(m,[(s*.60,-.0+.075,0,.050,.052),(s*.60,.165,.62,.056,.060),(s*.60,.215,1.18,w,.062),(s*.605,.205,1.50,w,.055),(s*.62,.150,2.15,w,.040),(s*.635,.055,H,w,.034)]); frontleg_em(s*(h-.085),D-.20)
    bk=lambda v:float(np.interp(v,[1.50,2.15,H],[.205,.150,.055])); F=lambda u,v,d:(u,bk(v)+d,v); k=.33; za,zb=1.74,H-.135; zc=(za+zb)/2+.02
    brd(m,F,R(-.70,.70,H-.135,H+.004),-.036,.040); brd(m,F,R(-.555,.555,za-.12,za),-.028,.030)
    for s in(-1,1): brd(m,F,R(s*k-.038,s*k+.038,za,zb),-.022,.026,turn=True); bend(m,F,[(-s*(k-.03),za),(s*(k-.03),zb)],bar(.033,-.016,.021),caps=False)
    bend(m,F,[(-k,zc),(k,zc)],bar(.026,-.014,.018),caps=False); brd(m,F,oct_(-.095,.095,zc-.095,zc+.095,.036),-.020,.028)
pc('chair_em',1.5,1.56,3.0,src='Titanic B-64, H1729',zc=1.6,far_=far_chair('em',1.5,1.52,2.95))(chair_em)
def chairarm_em():
    """armchair: one broad rail that is the crest at the back, sinks and narrows into the arms and ends in square blocks; open between rail and seat"""
    m='p1_mahog'; W,D=1.94,1.78; h=W/2-.08; za,zb=2.14,2.60; q=crom([(h,1.14,za),(h+.012,.82,za+.045),(h-.02,.48,za+.16),(h-.20,.21,zb-.10),(h-.50,.085,zb-.015),(0,.045,zb),(-h+.50,.085,zb-.015),(-h+.20,.21,zb-.10),(-h+.02,.48,za+.16),(-h-.012,.82,za+.045),(-h,1.14,za)],3)
    n=len(q); t=np.linspace(-1,1,n); k=np.clip(1-(np.abs(t)/.62)**3,0,1); C=np.array([0,.95,0]); O=q-C; O[:,2]=0; O/=np.linalg.norm(O,axis=1,keepdims=True); rail3(m,q,np.r_[.115,.105,.080,.075,.080,.105,.115],np.r_[.105,.125,.27,.345,.27,.125,.105],up=np.array([0,0,1.])+O*(.38*k)[:,None])
    E=dseat(h-.015,D,.24,hb=h-.12); seat_em(E,.98)
    for s in(-1,1):
        box(m,s*h-.064,s*h+.064,1.05,1.19,2.075,2.215); rail3(m,crom([(s*h,1.12,2.11),(s*(h+.004),1.125,1.98),(s*(h-.004),1.19,1.76),(s*(h-.045),1.34,1.55),(s*(h-.09),1.53,1.36)],3),(.075,.075,.085,.095),(.125,.105,.115,.16),up=(0,1,.35)); frontleg_em(s*(h-.10),1.55)
        loft(m,[(s*(h-.08),.02,0,.048,.052),(s*(h-.10),.135,.55,.055,.060),(s*(h-.10),.26,1.16,.060,.066),(s*(h-.10),.275,1.42,.055,.055),(s*(h-.12),.225,2.0,.048,.040),(s*(h-.17),.165,2.40,.045,.030)])
pc('chairarm_em',2.,1.8,2.78,src='Titanic B-64, H1729',zc=1.5,far_=far_chair('em',1.94,1.78,2.75,True))(chairarm_em)
def tab_em(P,z,cx,cy,legs,shelf=.64,sz=.80,frieze=.30,rim=True):
    """two-tier table: brass band with studs round the edge, double line in the top, brass bead under the frieze, square legs in brass shoes, a lower shelf with a raised brass rim"""
    m='p1_mahog'; K=lambda k:[(cx+(x-cx)*k,cy+(y-cy)*k) for x,y in P]; r=max(abs(p[0]-cx) for p in P); off=lambda i:K(1-i/r); add(m,[(x,y,z) for x,y in off(.02)],[tuple(range(len(P)))],[[(x/4+.1,y/2+.2) for x,y in off(.02)]])
    for i in(.15,.185): Q=off(i); G=off(i+.010); grid('p1_line',[[(*a,z+.0015),(*b,z+.0015)] for a,b in zip(Q+Q[:1],G+G[:1])],[[(0,0),(0,.01)]]*(len(Q)+1))
    sweep('ff_brass',[(x,y,z) for x,y in off(.02)],[(-.004,.0),(-.004,.012),(.008,.016),(.014,.006),(.014,-.095),(.004,-.10),(-.02,-.10)],True); Q=off(0.); s=cum(Q+Q[:1]); T=(np.arange(14)+.5)/14*s[-1]; X=[np.interp(T,s,[p[i] for p in Q+Q[:1]]) for i in(0,1)]
    for x,y in zip(*X): d=np.array([(x-cx)/max(p[0]-cx for p in P)**2,(y-cy)/max(p[1]-cy for p in P)**2]); d/=np.linalg.norm(d); lt=np.array([-d[1],d[0]]); grid('ff_brass',[[(x+lt[0]*.014*cos(a)*q-d[0]*(.008-h),y+lt[1]*.014*cos(a)*q-d[1]*(.008-h),z-.045+.014*sin(a)*q) for q,h in((1,0),(.6,.010),(0,.013))] for a in np.linspace(0,2*pi,6)],[[(0,0)]*3]*6)
    Q=off(.045); sweep(m,[(x,y,0) for x,y in Q],[(0,z-.10-frieze),(0,z-.095)],True,caps=False); sweep('ff_brass',[(x,y,z-.10-frieze) for x,y in Q],[(-.02,-.004),(.012,-.012),(.020,.004),(.012,.020),(0,.022)],True)
    for x,y in legs: loft(m,[(x,y,z-.10,.062,.062),(x,y,.10,.040,.040)]); loft('ff_brass',[(x,y,.14,.044,.044),(x,y,.03,.040,.040),(x,y,.0,.050,.050)])
    if shelf: Q=K(shelf); add(m,[(x,y,sz) for x,y in Q],[tuple(range(len(Q)))],[[(x/4+.4,y/2+.1) for x,y in Q]]); sweep('ff_brass',[(x,y,sz) for x,y in Q],[(-.006,.0),(-.006,.045),(.010,.045),(.010,-.035),(-.006,-.04)],True); add(m,[(x,y,sz-.035) for x,y in Q[::-1]],[tuple(range(len(Q)))],[[(x/4,y/2) for x,y in Q[::-1]]])
def taboval_em(): tab_em(oval(1.2,.80,28,0,.80),2.42,0,.80,[(sx*.80,.80+sy*.44) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],.72,.80); lyre(-.10,.78,2.42)
pc('taboval_em',2.4,1.6,2.42,light=[LYRE(-.10,.78,2.42)],src='Titanic B-64, H1729',zc=1.7,far_=far_tab('em',oval(1.2,.80,24,0,.80),2.42,.40,[(sx*.80,.80+sy*.44) for sx in(-1,1) for sy in(-1,1)]))(taboval_em)
pc('tabround_em',3.,3.,2.42,src='as taboval_em, made round',zc=1.3,far_=far_tab('em',oval(1.5,1.5,24,0,1.5),2.42,.4,[(sx*.92,1.5+sy*.92) for sx in(-1,1) for sy in(-1,1)]))(lambda:tab_em(oval(1.5,1.5,30,0,1.5),2.42,0,1.5,[(sx*.90,1.5+sy*.90) for sx in(-1,1) for sy in(-1,1)],.72,.80))
pc('tabside_em',1.3,1.3,2.3,src='as taboval_em, made small',zc=1.2,far_=far_tab('em',oct_(-.65,.65,0,1.3,.18),2.3,.3,[(sx*.45,.65+sy*.45) for sx in(-1,1) for sy in(-1,1)]))(lambda:tab_em(oct_(-.65,.65,0,1.3,.18),2.3,0,.65,[(sx*.44,.65+sy*.44) for sx in(-1,1) for sy in(-1,1)],.78,.75,.24))

# ---------------- case furniture, in the manner of each set. No photograph shows it: the woods and inlays are the maker's, the forms are guesses
def legx(X,x,y,z1,sx=1,sy=1):
    f=X_ST[X].get('leg'); f(X,x,y,z1,sx,sy) if f else leg(X,x,y,z1,sx,sy)
def side_(X,q,a,b,cs): joined(S[X]['w'],q,a,b,cs,.14,.0,line=S[X].get('line'),edge=False,prof=X_ST[X].get('prof',EM_),ln=.05)
def wash(X,W=2.44,D=1.68,Z=2.62,n=1,zt=6.24):
    """washstand: marble top with one basin or two, cupboard under it, marble back, looking-glass of the set above"""
    s=S[X]; m=s['w']; mb=s['marb']; h=W/2-.07; d=D-.10; f=FR(d); P=X_ST[X]; f2=FR(d-.03); zf=Z-.50; ln=s.get('line'); bd=s.get('band')
    if n==1: slabhole(mb,-W/2,W/2,0.,D-.05,Z,0,.98,min(.66,W*.27),.44,lambda x:.05*cos(x/(W/2)*pi*.5)**2)
    else: [slabhole(mb,*sorted((0,k*W/2)),0.,D-.05,Z,k*W/4,.98,min(.60,W*.15),.42,None,16,edge=False) for k in(-1,1)]; sweep(mb,[(x,y,Z) for x,y in three(-W/2,W/2,D-.05)],OG,uvs=(lambda L:L/2.4,lambda v:v*.07))
    rect(m,f,-h,h,zf,Z-.12); [rect(m,SX(k*h,k),0,d,zf,Z-.12) for k in(-1,1)]; sweep(m,[(x,y,zf) for x,y in three(-h,h,d)],[(0,-.05),(.02,-.03),(.030,0),(0,.02)],caps=False)
    for q,a,b in((f,-h,h),(SX(h,1),0,d),(SX(-h,-1),0,d)):
        if bd: ring(bd,q,R(a+.05,b-.05,zf+.06,Z-.17),[(0,.002),(.045,.002)])
        elif ln: ring(ln,q,R(a+.09,b-.09,zf+.08,Z-.20),[(0,.002),(.009,.002)])
    rect(m,f2,-h,h,.30,zf); e=np.linspace(-h+.05,h-.05,2*n+1); o=P['cup'] if 'cup' in P else None
    for i,(a,b) in enumerate(zip(e,e[1:])): joined(m,f2,a+.006,b-.006,[(.36,.48),(zf-.16,zf-.05)],.12,.03,line=ln,prof=P.get('prof',EM_),ln=.045); knob(s['met'],f2,b-.06 if i%2==0 else a+.06,1.35,.03,.028); [box(s['met'],w-.010,w+.010,d-.01,d+.016,z,z+.18) for z in(.58,zf-.40) for w in((a+.004) if i%2==0 else (b-.004),)]
    for k in(-1,1): side_(X,SX(k*h,k),0,d-.03,[(.30,.44),(zf-.16,zf)]); [legx(X,k*(h-.09),y,.34,k,j) if P.get('leg') and not P.get('feet') else P['feet'](X,k*(h-.09),y) if P.get('feet') else loft(m,[(k*(h-.09),y,.32,.07,.07),(k*(h-.09),y,0,.05,.05)]) for y,j in((d-.12,1),(.10,-1))]
    B=FR(0.); splash(mb,B,-W/2+.06,W/2-.06,Z,.80,.42)
    if n==1: [tap('ff_nick',x,.30,Z) for x in(-.30,.30)]; lathe('ff_nick',[(.03,0),(.03,.05),(.016,.07),(0,.075)],(0,.28,Z),6); [ringholder(B,x,Z+.52,.07) for x in(-.50,.50)]; soapdish(W/2-.36,.50,Z+.002)
    else: fittings2(X,Z,W/4,B)
    P['glass'](X,.02,W/2-.14,Z+.86,zt); box(m,-W/2+.16,W/2-.16,.02,.40,Z+.80,Z+.85); tube('ff_nick',[(W/2-.18,.06,Z+.93),(W/2-.18,.38,Z+.93),(-W/2+.18,.38,Z+.93),(-W/2+.18,.06,Z+.93)],.009,4,cap=False); [tube('ff_nick',[(x,.38,Z+.85),(x,.38,Z+.93)],.007,4,cap=False) for x in np.linspace(-W/2+.18,W/2-.18,4)]; [tumbler(x,.22,Z+.852) for x in(-W/2+.34,W/2-.34)]; towelrail(h,1,.35,1.35,Z-.62)
def far_wash(X,W,D,Z,n,zt): return far_ws(X,W,D,Z,zt,W/2-.14,(0,) if n==1 else (-W/4,W/4))
def dress(X,W=3.3,D=1.58,Z=2.50,zt=5.95,hw=.92):
    """dressing table: three drawers in the frieze, four legs of the set, a tall glass between two small chests"""
    s=S[X]; m=s['w']; P=X_ST[X]; h=W/2-.07; f=D-.09; F=FR(f); zf=Z-.56; top(P.get('ctop') or m,three(-W/2,W/2,D),Z,P.get('edge',SQ)); [rect(m,q,a,b,zf,Z-.06) for q,a,b in((F,-h,h),(SX(h,1),0,f),(SX(-h,-1),0,f))]; rect(m,TP(zf),-h,h,0,f); sweep(m,[(x,y,zf) for x,y in three(-h,h,f)],[(0,-.02),(.014,-.01),(.014,.02),(0,.03)],caps=False)
    e=(-h+.12,-.52,.52,h-.12)
    for a,b in zip(e,e[1:]): drawer(X,F,a+.02,b-.02,zf+.07,Z-.11,0.,k=False)
    [ring(s['line'],q,R(.12,f-.12,zf+.10,Z-.14),[(0,.002),(.009,.002)]) for q in(SX(h,1),SX(-h,-1))] if s.get('line') else 0; [legx(X,k*(h-.08),y,zf+.01,k,j) for k in(-1,1) for y,j in((f-.08,1),(.09,-1))]
    P['glass'](X,.05,hw,Z+.02,zt)
    for k in(-1,1):   # little chests of two drawers beside the glass
        a,b=sorted((k*(hw+.05),k*(W/2-.05))); 
        if b-a<.42: continue
        box(m,a,b,.05,.80,Z,Z+.62,skip='-z,-y,+y'); rect(m,FR(.80),a,b,Z,Z+.62); top(m,three(a-.02,b+.02,.83),Z+.655,SQ); [(drawer(X,FR(.80),a+.03,b-.03,Z+c,Z+c+.265,0.,k=False,h=False),knob(s['met'],FR(.80),(a+b)/2,Z+c+.13,.03,.024)) for c in(.035,.325)]
    rect('ff_open',TP(Z+.004),-.95,.95,.82,D-.16,uv=(.02,.98,.02,.48)) if 0 else None; brushes(0.,1.16,Z)
def brushes(x,y,z):   # silver-backed brushes, a comb and a tray, as on the dressing tables of the first class
    box('p1_silver',x-.42,x+.42,y-.17,y+.17,z,z+.012,skip='-z')
    for a,b,r in((-.24,.0,.075),(.0,.02,.062)): grid('p1_silver',[[(x+a+cos(t)*r*q,y+b+sin(t)*r*1.35*q,z+h) for q,h in((1.,.045),(.9,.062),(0,.068))] for t in np.linspace(0,2*pi,9)],[[(0,0)]*3]*9); box('ff_dark',x+a-r*.7,x+a+r*.7,y+b-r,y+b+r,z+.012,z+.045,skip='-z,+z'); tube('p1_silver',[(x+a,y+b-r*1.3,z+.052),(x+a,y+b-r*1.3-.14,z+.045)],[.020,.026],5)
    lathe('pane',[(.05,.012),(.055,.10),(.030,.16),(.018,.17),(.018,.20)],(x+.28,y+.02,z),8); lathe('p1_silver',[(.024,.19),(.028,.215),(0,.24)],(x+.28,y+.02,z),7)
def far_dress(X,W=3.3,D=1.58,Z=2.5,zt=5.95,hw=.92): return far_dt(X,W,D,Z,hw,Z+.05,zt)
def write_(X,W=3.18,D=1.78,Z=2.50):
    """writing table: leather top, drawers in the frieze, a low back with pigeon holes"""
    s=S[X]; m=s['w']; P=X_ST[X]; h=W/2-.07; f=D-.09; F=FR(f); zf=Z-.52; top(m,three(-W/2,W/2,D),Z,P.get('edge',SQ)); [rect(m,q,a,b,zf,Z-.06) for q,a,b in((F,-h,h),(SX(h,1),0,f),(SX(-h,-1),0,f))]; rect(m,TP(zf),-h,h,0,f); sweep(m,[(x,y,zf) for x,y in three(-h,h,f)],[(0,-.02),(.014,-.01),(.014,.02),(0,.03)],caps=False)
    e=(-h+.12,-.50,.50,h-.12); [drawer(X,F,a+.02,b-.02,zf+.07,Z-.11,0.,k=False) for a,b in zip(e,e[1:])]; [legx(X,k*(h-.08),y,zf+.01,k,j) for k in(-1,1) for y,j in((f-.08,1),(.09,-1))]
    rect(P.get('desk','ff_leath'),TP(Z),-W/2+.17,W/2-.17,.66,D-.14,.002); ring(s.get('line') or s['met'],TP(Z),R(-W/2+.16,W/2-.16,.65,D-.13),[(0,.0025),(.010,.0025)]); desk_back(X,W-.16,Z); blotter(0,1.14,Z+.003); inkstand(.0,.72,Z+.003); paperrack(m,.98,.70,Z+.003,.70)
def far_write(X,W=3.18,D=1.78,Z=2.5): return far_wt(X,W,D,Z,Z+.62)
# ---------------- em
def leg_em(X,x,y,z1,sx,sy): loft('p1_mahog',[(x,y,z1,.066,.066),(x,y,.10,.041,.041)]); loft('ff_brass',[(x,y,.15,.045,.045),(x,y,.03,.041,.041),(x,y,0,.050,.050)])
def feet_em(X,x,y): loft('p1_mahog',[(x,y,.32,.075,.075),(x,y,.08,.050,.050)]); loft('ff_brass',[(x,y,.10,.053,.053),(x,y,0,.046,.046)])
def glass_em(X,y0,hw,z0,z1):
    """looking-glass: flat mahogany frame, frieze with a gilt mount, small cornice"""
    m='p1_mahog'; F=FR(y0); w=.16; t=.06; zc=z1-.10; zf=zc-.30; [slab(m,F,k*(hw-w/2)-w/2,k*(hw-w/2)+w/2,z0,zf,0,t,sc=(4,2),turn=True) for k in(-1,1)]; slab(m,F,-hw+w,hw-w,z0,z0+w,0,t); slab(m,F,-hw-.02,hw+.02,zf,zc,0,t+.03); cornice(m,-hw-.02,hw+.02,y0+t+.03,zc,.10,.07)
    glassy(m,F,R(-hw+w,hw-w,z0+w,zf),t-.01,((0,0),(.010,.016),(.026,.016),(.040,-.012)),.05); inlay('p1_line',F,R(-hw+.055,hw-.055,z0+.055,zf-.05),t+.0015); inlay('p1_line',F,R(-hw+.07,hw-.07,zf+.06,zc-.06),t+.0315); sheet('p1_em_mount',F,-.30,.30,zf+.075,zc-.065,(380,205,770,275),t+.036); [sheet('p1_em_mount',F,k*(hw-.20)-.055,k*(hw-.20)+.055,(zf+zc)/2-.055,(zf+zc)/2+.055,(645,485,735,575),t+.036) for k in(-1,1)]
def wdoor_em(X,f,a,b,c,e,hand):   # two flat panels in a thin moulding, a bright brass line inside each
    m='p1_mahog'; joined(m,f,a,b,[(c,c+.18),(c+1.72,c+1.88),(e-.18,e)],.16,.05,line=None,prof=EM_)
    for p,q in((c+.18,c+1.72),(c+1.88,e-.18)): inlay('p1_line',f,R(a+.16+.12,b-.16-.12,p+.12,q-.12),.0535,.011)
    u=b-.08 if hand>0 else a+.08; knob('ff_brass',f,u,c+1.95,.05,.036); key('ff_brass',f,u,c+2.13,.05); [box('ff_brass',w-.011,w+.011,f(0,0,.03)[1],f(0,0,.068)[1],z,z+.22) for z in(c+.35,e-.6) for w in((a-.005) if hand>0 else (b+.005),)]
def chest_em(X,x0,x1,d): m='p1_mahog'; [feet_em(X,x,y) for x in(x0+.08,x1-.08) for y in(.10,d-.09)]; sweep(m,[(x,y,.32) for x,y in three(x0,x1,d)],[(0,-.03),(.02,-.02),(.02,.03),(0,.045)],caps=False); return .32
chest_em.han='ring'
X_ST['em'].update(leg=leg_em,feet=feet_em,glass=glass_em,door=wdoor_em,chest=chest_em,ctop='ff_marb',cedge=SQ,prof=EM_,edge=[(-.02,-.06),(0,-.05),(0,-.012),(-.010,0)],frieze=lambda X,f,x0,x1,z0,z1:(inlay('p1_line',f,R(x0+.05,x1-.05,z0+.05,z1-.05),.002,.010),sheet('p1_em_mount',f,(x0+x1)/2-.28,(x0+x1)/2+.28,z0+.07,z1-.07,(380,205,770,275),.006)))
MAN='in the manner of the photographed pieces of B-64; the form is a guess'
pc('ws1_em',2.6,1.7,6.3,src=MAN,zc=2.9,far_=far_wash('em',2.44,1.68,2.62,1,6.24))(lambda:wash('em')); pc('ws2_em',4.1,1.75,6.3,src=MAN,zc=2.9,far_=far_wash('em',4.,1.72,2.62,2,6.24))(lambda:wash('em',4.,1.72,n=2))
pc('dt_em',3.4,1.6,6.05,src=MAN,zc=3.,far_=far_dress('em'))(lambda:dress('em')); pc('wt_em',3.2,1.8,3.25,src=MAN,zc=1.7,far_=far_write('em'))(lambda:write_('em'))
pc('ward_em',2.2,1.75,6.6,src=MAN,zc=3.2,far_=far_ward('em',2.2,1.75,6.6))(lambda:ward('em')); pc('ward2_em',3.6,1.75,6.7,src=MAN,zc=3.2,far_=far_ward('em',3.6,1.75,6.7))(lambda:ward('em',3.6,1.75,6.7,True)); pc('drawers_em',3.,1.6,3.2,src=MAN,zc=1.6,far_=far_chest('em',3.,1.6,3.2))(lambda:chest('em'))
# ---------------- lamps of the Empire rooms
def bowl(rm='ff_gilt',cone='ff_gilt',r=.55,dp=.42):
    """ceiling light: a bowl of cut glass in a gilt rim, close under the ceiling, with a pine cone below (B-64)"""
    lathe(rm,[(0,-.055),(.16,-.055),(.20,-.03),(.20,0)],(0,0,0),18); lathe(rm,[(r-.05,-.035),(r-.01,-.03),(r+.03,-.055),(r+.035,-.10),(r+.0,-.135),(r-.03,-.14),(r-.05,-.12),(r-.05,-.035)],(0,0,0),28)
    [tube(rm,[(cos(a)*.17,sin(a)*.17,-.04),(cos(a)*(r-.03),sin(a)*(r-.03),-.075)],.012,4) for a in np.arange(3)*2.094]
    pr=[(r-.03,-.125),(r-.035,-.20),(r*.83,-.125-dp*.45),(r*.60,-.125-dp*.72),(r*.33,-.125-dp*.92),(.05,-.125-dp)]; s=cum(pr); G=[[(cos(a)*q,sin(a)*q,z) for q,z in pr] for a in np.linspace(0,2*pi,29)]; grid('p1_bulb_cut',G,[[(i/28,1-k/s[-1]) for k in s] for i in range(29)]); z=-.125-dp
    lathe(cone,[(0,z+.02),(.075,z+.012),(.085,z-.010),(.045,z-.030),(.060,z-.050),(.088,z-.085),(.092,z-.125),(.070,z-.175),(.035,z-.215),(0,z-.235)],(0,0,0),10,mod=lambda a,k:1+.10*sin(a*5+k*pi)*(k>3))
pc('lamp_em',1.2,1.2,0,body=(),light=[(0,0,-.34,380,(1,.82,.60),.30)],src='Titanic B-64, H1729: cut-glass bowl with a pine cone',ceiling=True,far_=lambda:lathe('p1_bulb',[(.54,-.10),(.40,-.42),(0,-.55)],(0,0,0),8))(lambda:bowl())
def candle(x,y,z,m,sh='p1_bulb_red',r0=.085,r1=.175,h=.21,ht=.28,n=16):   # drip pan, white tube, small pleated shade
    lathe(m,[(.012,-.05),(.030,-.035),(.052,-.004),(.056,.012),(.028,.016)],(x,y,z),9); lathe('p1_candle',[(.024,.012),(.024,ht)],(x,y,z),7); shade(x,y,z+ht-.05,r0,r1,h,n,1.,sh,None); lathe('p1_bulb',[(0,ht-.01),(.026,ht+.035),(.030,ht+.075),(0,ht+.12)],(x,y,z),6)
def wl_em():
    """wall light: an oval cartouche with a palmette on top, two arms in S-curves, candles with dark pleated shades"""
    m='p1_silver'; F=FR(0.); sheet('p1_em_silv',F,-.185,.185,-.50,.52,(878,676,1002,1020),.03); poly(m,F,oval(.105,.20,14,0,-.10),.016)
    for s in(-1,1): tube(m,crom([(s*.02,.04,-.10),(s*.07,.10,-.01),(s*.135,.155,.025),(s*.185,.19,-.04),(s*.225,.21,-.16),(s*.295,.235,-.215),(s*.36,.25,-.17),(s*.375,.255,-.06)],3),[.020]*8+[.016]*8+[.018]*6,6); tube(m,crom([(s*.135,.155,.025),(s*.10,.14,.06),(s*.065,.12,.03)],3),.011,4); candle(s*.375,.255,.0,m,r0=.145,r1=.24,h=.27,ht=.33,n=20)
    lathe(m,[(0,-.055),(.05,-.04),(.06,0),(.04,.03),(0,.035)],(0,.05,-.10),8)
mat('p1_em_silv',tex='p1_em_orn.png',nrm='p1_em_orn_n.png',ns=1.,rough=.30,metal=.9,alpha=True,two=True,bakecol=(.60,.57,.50),web=dict(k='metal',cut=2.))
pc('wl_em',.95,.5,.9,body=(),light=[(s*.375,.255,.38,30,(1,.60,.40),.06) for s in(-1,1)],src='Titanic B-64, H1729',zc=.1)(wl_em)
# ================ windows and doors
def wcurt(cl,wd,head,trim='tass',tb='tie',tz=3.72,amp=.050,seed=11,nf=4,cn=None):
    """what hangs at a window of B Deck (1.75 by 2.92 ft, sill at 3.8) or an oblong sidelight of C Deck (1.42 by 1.83 ft, sill at 4.585): a small cornice, a pelmet drawn by head(hw,Y,z1), two curtains held back by a braid. The place in the plan is the middle of the sill. No photograph shows a window of these rooms: a guess after the bed hangings"""
    hw,zs=(1.12,3.8) if DECK!='C' else (.95,4.585); z1=7.10; z0=2.10; Y=.30
    with moved(shift(0,0,-zs)):
        P=[(hw+.05,0.),(hw+.05,Y),(-hw-.05,Y),(-hw-.05,0.)]; sweep(wd,[(x,y,z1) for x,y in P],cn or [(-.05,-.02),(0,-.02),(.0,.02),(.028,.05),(.045,.055),(.045,.085),(-.05,.085),(-.05,-.02)]); head(hw,Y,z1)
        for s in(-1,1): Q=[(s*(hw-.02),.15),(s*(hw-.02-.27*hw*2),.17)]; Q=Q if s>0 else Q[::-1]; drape(cl,Q,z1-.05,z0,nf,amp,tz,(s*(hw-.10),.16),1.9,.05,.20,.34,seed=seed+s,sub=5,trim=trim); band((s*(hw-.10),.165),tz+.04,.125,.105,(s*.03,-.03),n=12,h=.13,row=tb)
def curt_(X,f): pc('curt_'+X,2.35,.36,3.4,body=(),src='after the bed hangings of the same room; a guess',zc=1.)(f)
def head_em(hw,Y,z1):
    h=.70; quad('p1_em_pelm',[(hw+.055,Y+.01,z1-h),(-hw-.055,Y+.01,z1-h),(-hw-.055,Y+.01,z1),(hw+.055,Y+.01,z1)],[(.22,0),(1.78,0),(1.78,1),(.22,1)]); [quad('p1_em_pelm',[(s*(hw+.055),0,z1-h),(s*(hw+.055),Y+.01,z1-h),(s*(hw+.055),Y+.01,z1),(s*(hw+.055),0,z1)],[(.22-Y/1.44,0),(.22,0),(.22,1),(.22-Y/1.44,1)]) for s in(-1,1)]
curt_('em',lambda:wcurt('p1_em_curt','p1_mahog',head_em))
WHT='sf_wh' if 'sf_wh' in M else 'p1_door_w'
if WHT not in M: mat(WHT,(.80,.765,.685),.36,web=dict(k='enamel',cut=3.3))
def white_side(sg):
    """the side of a door that looks into the passage: the white door of the first class, two panels (styles_first draws it)"""
    try:
        from styles_first import face_,knob_; F=face_('sf_wh','sf_wh',sg,[(.62,2.62),(3.42,5.98)],'s '); knob_(F,.19 if sg>0 else 2.21,3.05,'sf_nick'); return
    except Exception: pass
    F=(lambda u,v,d:(2.4-u,.065+d,v)) if sg>0 else (lambda u,v,d:(u,-.065-d,v)); rect(WHT,F,0,2.4,.05,6.5); [ring(WHT,F,R(.36,2.04,a,b),[(0,0),(.012,.02),(.05,.004)]) for a,b in((.62,2.62),(3.42,5.98))]; knob('ff_nick',F,.19 if sg>0 else 2.21,3.05,0,.045,8)
FACE={'f':white_side}
def leafpiece(a,b):
    """door leaf with the face of set a towards +y and that of set b towards -y, edges in the paint of a"""
    e=EDGE.get(a,WHT) if a!='f' else EDGE.get(b,WHT); k0=CID[0]; FACE[a](1); FACE[b](-1); [quad(e,[(x,-k*.065,.05),(x,k*.065,.05),(x,k*.065,6.5),(x,-k*.065,6.5)],[(0,0),(.05,0),(.05,1),(0,1)]) for x,k in((0.,-1),(2.4,1))]; quad(e,[(0,-.065,6.5),(2.4,-.065,6.5),(2.4,.065,6.5),(0,.065,6.5)],[(0,0),(.6,0),(.6,.06),(0,.06)]); KEEP.update(range(k0,CID[0]))
EDGE={}
def faceF(sg): return (lambda u,v,d:(2.4-u,.065+d,v)) if sg>0 else (lambda u,v,d:(u,-.065-d,v))      # u from the hinge's far side: 0 at the lock on +y, at the hinge on -y
def lockx(sg,x): return x if sg>0 else 2.4-x
def far_leaf(a,b):
    e=EDGE.get(a,WHT); f=EDGE.get(b,WHT); [(rect(m,faceF(s),0,2.4,.05,6.5),[ring(m,faceF(s),R(.34,2.06,p,q),[(0,0),(.03,.025),(.07,.002)]) for p,q in((.62,2.70),(3.3,6.1))]) for m,s in((e,1),(f,-1))]; [quad(e,[(x,-k*.065,.05),(x,k*.065,.05),(x,k*.065,6.5),(x,-k*.065,6.5)],[(0,0),(.05,0),(.05,1),(0,1)]) for x,k in((0.,-1),(2.4,1))]
def slats(F,m,a,b,z0,z1,n,w,d0,d1,blade=False):
    """upright slats in the lower panel of an entrance door, through which air comes in from the passage. blade: broad slats set aslant, one overlapping the next"""
    rect('ff_dark',F,a,b,z0,z1,d0); p=(b-a)/n
    for i in range(n):
        c=a+p*(i+.5); L=[(c-p/2,d0+.002),(c+p/2-.012,d1),(c+p/2-.012,d0)] if blade else [(c-w/2,d0),(c-w/2+.006,d1),(c+w/2-.006,d1),(c+w/2,d0)]; q=.03+.21*i
        for (u,d),(v,e) in zip(L,L[1:]): quad(m,[F(u,z0,d),F(v,z0,e),F(v,z1,e),F(u,z1,d)],[(q+u-c,0),(q+v-c,0),(q+v-c,(z1-z0)/2),(q+u-c,(z1-z0)/2)])
def entrance(X,face):
    """door_X_e: the door from the passage, slatted below (B-57, B-58, B-59 in H1724, H1728, H1725); door_X_e_b the other way round. The passage side is a guess: white, with the same slats"""
    def white(sg): white_side(sg); slats(faceF(sg),WHT,.52,1.88,.80,2.44,11,.055,.014,.034)
    for n,t in((f'door_{X}_e',1),(f'door_{X}_e_b',-1)):
        def leaf_(t=t):
            e=EDGE[X]; k0=CID[0]; face(t); white(-t); [quad(e,[(x,-k*.065,.05),(x,k*.065,.05),(x,k*.065,6.5),(x,-k*.065,6.5)],[(0,0),(.05,0),(.05,1),(0,1)]) for x,k in((0.,-1),(2.4,1))]; quad(e,[(0,-.065,6.5),(2.4,-.065,6.5),(2.4,.065,6.5),(0,.065,6.5)],[(0,0),(.6,0),(.6,.06),(0,.06)]); KEEP.update(range(k0,CID[0]))
        piece(n,2.4,.2,6.5,body=(),src='Titanic, the photographs of March 1912')(leaf_); far(n)(lambda t=t:far_leaf(*((X,'f') if t>0 else ('f',X))))
def doors_for(X):
    """leaves for a room of set X: door_X has the room's face towards +y and white towards the passage, door_X_b the other way round; door_X_Y stands between two decorated rooms, X towards +y"""
    for o in list(FACE):
        for n,a,b in(((f'door_{X}',X,'f'),(f'door_{X}_b','f',X)) if o=='f' else ((f'door_{X}_{o}',X,o),) if o==X else ((f'door_{X}_{o}',X,o),(f'door_{o}_{X}',o,X))): piece(n,2.4,.2,6.5,body=(),src='Titanic, the photographs of March 1912')(lambda a=a,b=b:leafpiece(a,b)); far(n)(lambda a=a,b=b:far_leaf(a,b))
def tplate(F,u,v,s,m='p1_silver'):   # lock with a plate shaped like a T lying down, oval turn, and the keyhole plate on the edge
    brd(m,F,[(u-.085,v-.23),(u+.085,v-.23),(u+.085,v+.23),(u-.085,v+.23)],0,.022,back=False); w=sorted((u-s*.08,u-s*.34)); brd(m,F,R(w[0],w[1],v-.12,v+.10),0,.050,back=False); knob(m,F,u-s*.22,v-.01,.050,.045,8); key(m,F,u,v+.10,.022)
def face_em(sg):
    F=faceF(sg); m='p1_em_lacv'; t='p1_em_trim'; a,b=.33,2.07; import styles_period1 as Y; rect(m,F,0,2.4,.05,6.5,uv=(0,.6,0,3.2)); B=[(0,0,.012,.022,None),(.012,.022,.056,.022,'bead'),(.056,.022,.064,.006,None),(.064,.006,.118,.004,None),(.118,.004,.124,.014,None),(.124,.014,.140,.014,None),(.140,.014,.148,.002,None)]
    [Y.mould(F,R(a,b,p,q),B,t,m) for p,q in((.66,2.75),(3.31,6.16))]; x=sorted((lockx(sg,.42),lockx(sg,2.07))); Y.mould(F,R(x[0],x[1],2.87,3.19),[(0,0,.010,.016,None),(.010,.016,.026,.016,None),(.026,.016,.034,.002,None)],t,m); Y.orn('p1_em_orn',F,(x[0]+x[1])/2,3.03,(380,205,770,275),1.0,.008); k=1.26/424; top=5.18+257*k; [sheet('p1_em_orn',F,.57,.57+(q[2]-q[0])*k,top-(q[3]-186)*k,top-(q[1]-186)*k,q,.008) for q in((0,186,380,275),(0,275,424,700))]
    s=1 if sg<0 else -1; tplate(F,lockx(sg,.14),3.03,s); knob('p1_silver',F,lockx(sg,.15),1.68,0.,.050,10); knob('p1_silver',F,lockx(sg,.20),4.62,0.,.026,6)
FACE['em']=face_em; EDGE['em']='p1_em_lacv'; doors_for('em')

# ================ what the five other designs share
def cl_(n,tex,avg,nrm=None,rough=.45,k='linen',ns=1.,**a): w=a.pop('web',{}); mat(n,tex=tex,nrm=nrm or tex[:-4]+'_n.png',ns=ns,rough=rough,bakecol=avg,web=dict(k=k,sharp=75,cut=1.5,**w),**a)
def satin(n,c):
    """satin of a valance (p1_satn_n) and the same quilted (p1_down_n)"""
    mat('p1_satn_'+n,c,.46,two=True,web=dict(k='cloth',sharp=60,cut=1.7)); mat('p1_down_'+n,c,.50,nrm='ff_bed_n.png',ns=.8,web=dict(k='cloth',sharp=80,cut=1.7))
mat('p1_bulb_shade',(1,1,1),.8,emit=1.9,tex='p1_shade.jpg',two=True); mat('p1_bulb_opal',(1,.90,.74),.35,emit=2.6,two=True); mat('p1_cordd',(.10,.075,.05),.8,web=dict(k='cloth',cut=3.)); mat('p1_orn2',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.24,alpha=True,two=True,bakecol=(.10,.025,.013),web=dict(k='varnish',cut=2.)); mat('p1_silv2',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.30,metal=.9,alpha=True,two=True,bakecol=(.60,.57,.50),web=dict(k='metal',cut=2.))
O2=dict(qa_span=(8,8,188,168),qa_cons=(200,8,310,268),qa_oval=(8,180,188,300),cart=(320,8,490,240))      # parts of p1_orn2.png, as there
def half(A,B,z0,Q,k=2):
    """symmetrical outline between y=A and y=B: up the side from z0, then through Q=[(inset from the side, z),...] to the middle"""
    c=(A+B)/2; r=[(B-e,z) for e,z in Q[:-1]]+[(c,Q[-1][1])]+[(A+e,z) for e,z in Q[:-1][::-1]]; return [(A,z0),(B,z0)]+[tuple(p) for p in crom(r,k)]
def bedclothes(x0,x1,W,sat,down,two=False,zt=2.16,vz=1.56,A=.10,B=None,seed=5,fold=.46,amp=.115,back=True,val=None,yf=None,vb=.07,fr=None):
    """mattress in its white cover, pillows (side by side in the wide beds), eiderdown over the foot, gathered valance"""
    B=B or W-.10; o=(yf-W+.14) if yf else 0.; cover('ff_linen',x0+.06,x1-.07,.14,W-.14+o,zt,1.5,1.5,1.5,seed=seed); W+=o; w=(W-.34)/2
    for k,(px,tl) in enumerate(((x0+.80,7),(x0+.72,17))):
        if two: [pil('ff_linen',px,W/2+s*(w/2+.005),zt+.20+k*.34,1.42,w+.05,.54,tl,2*(-1)**k*s,(8,8),o=(s*.2,.3*k)) for s in(-1,1)]
        else: pil('ff_linen',px,W/2,zt+.20+k*.34,1.46,W-.42,.54,tl,2*(-1)**k,(9,9),o=(0,.3*k))
    quilt(down,x0+1.62,x1-(.01 if yf else .09),.17,W-.09,zt+.03,.10 if not yf else .0,nx=18,ny=12,puff=.20); a,b,q=x0+1.62,x1-(.01 if yf else .09),W-.09; fr and (frill(fr,[(b,q+(.01 if not yf else -.05),zt-(.115 if not yf else .025)),(a,q+(.01 if not yf else -.05),zt-(.115 if not yf else .025))],(0,.55 if not yf else 1.,-1.)),frill(fr,[(a+.01,q-.05,zt+.02),(a+.01,.17,zt+.035)],(-1.,0,-.10),seed=5))
    val((x1-.10,B+.05),(x0+.10,B+.05),vz) if val else gath(sat,[(x1-.10,B+.075),(x0+.10,B+.075)],vz,vb,1.,fold,amp,rows=3,full=1.6,sam=5,hem=sat); back and (val((x0+.10,A-.005),(x1-.10,A-.005),1.10) if val else gath(sat,[(x0+.10,A-.005),(x1-.10,A-.005)],1.10,.07,1.,.62,.06,rows=1,sam=3))
def pad(c,E,C,z,dome=.10,k0=.93):
    """loose seat let into the frame: domed cloth inside the outline E"""
    Q=list(E)+[E[0]]; R_=[(k0,0),(k0+.010,.018),(k0-.035,.55*dome),(.74*k0,.85*dome),(.40*k0,.97*dome),(0,dome)]; f=lambda x,y,k:(C[0]+(x-C[0])*k,C[1]+(y-C[1])*k); rho=lambda x,y:max(1e-6,math.hypot(x-C[0],y-C[1])); dev=lambda x,y:cum([(k*rho(x,y),h) for k,h in R_[::-1]])[::-1]/rho(x,y); grid(c,[[(*f(x,y,k),z+h) for k,h in R_] for x,y in Q],[[(f(x,y,q)[0],-f(x,y,q)[1]) for q in dev(x,y)] for x,y in Q])
def shade6(x,y,z,r0,r1,h,n=6,m='p1_bulb_shade',rim='p1_cordd',bell=1.7,a0=0.,k=4,cord=.009):
    """silk shade of n flat panels that curve outwards to the lower edge, a cord over every seam (B-60)"""
    T_=np.linspace(0,1,k+1); r=lambda t:r0+(r1-r0)*(1-t)**bell; A=[a0+2*pi*i/n for i in range(n+1)]; pt=lambda a,t:(x+cos(a)*r(t),y+sin(a)*r(t),z+h*t)
    for a,b in zip(A,A[1:]): grid(m,[[pt(a,t) for t in T_],[pt(b,t) for t in T_]],[[(0,t) for t in T_],[(1,t) for t in T_]]); rim and tube(rim,[pt(a,t) for t in T_],cord,3,cap=False)
    if rim: [tube(rim,[pt(a,t) for a in A],cord,3,cap=False) for t in(0.,1.)]
def daybed(c,pipe,cA,tA,cB,tB,foot='p1_mahog',row='gimp',zb=.60,lace='p1_lace',yaw=17,skirt=None,lift=0.,front=None,low=None,A=(2.06,.46,1.62,1.52,-7),fA=None,B=(-1.62,1.12,1.45,1.40)):
    """day bed of the Dutch rooms, covered all over: open at the left, a low back that begins a third of the way along, the right end raised and rolled over (B-60, B-64)"""
    a,b=-2.97,2.97; D=2.24; zs=1.52; foot(a,b,D,zb) if callable(foot) else [lathe(foot,[(0,0),(.052,0),(.060,.05),(.044,.10),(.070,.34),(.088,.44),(.070,.50),(.075,zb+.02)],(x,y,0),8) for x in(a+.22,-.05,b-.14) for y in(D-.17,.15)]; [box('p1_dark',a+.10,b-.04,.08,D-.08,zb-.02,zb+.02,skip='+z')]
    cap(front or c,FR(D-.04),R(a+.30,b-.01,zb,zs+.04),.0,1.); cap(front or c,SX(b-.01,1),R(.06,D-.04,zb,zs+.04),0.,1.); rect(c,BK(.0),a+.05,b-.02,zb,1.6,uv=(0,6,0,1))
    for P in([(b-.01,D-.032,zb+.044),(a+.10,D-.032,zb+.044)],[(b-.004,.06,zb+.044),(b-.004,D-.04,zb+.044)]): tape(row,P,(0,0,-1))
    if skirt: skirt(a+.08,b-.01,D,zb)
    cush(c,a+.62,b-.0,.10,D-.02,zs,1.60,.07,10,5,1.,(0,0),pipe,.014,.04,'fl',bul=.025)
    if low: low(c,pipe,a)
    else: x1=1.02; bk=[(.34,1.56),(.345,1.84),(.33,2.06),(.27,2.20),(.17,2.255),(.07,2.24),(.01,2.16),(.0,1.5)]; ext(c,bk,a+.55,x1,8,1.,up=True); cap(c,SX(x1,1),bk[::-1],0.,1.,pipe=pipe,pr=.013)
    sec=[(-2.33,1.55),(-2.34,1.86),(-2.38,2.14),(-2.45,2.36),(-2.53,2.52),(-2.64,2.61),(-2.77,2.61),(-2.88,2.53),(-2.93,2.41),(-2.90,2.28),(-2.86,2.10),(-2.86,1.4),(-2.90,zb)]; ext(c,sec,.06,D-.05,5,1.,'y',(0,0),up=True); E=[tuple(p) for p in crom(sec,2)]+[(-2.33,zb)]; cap(c,FR(D-.05),E[::-1],.0,1.); tube(pipe,[(x,D-.045,z) for x,z in E[:-1]],.014,4,cap=False)
    ext(c,[(-2.30+.20*cos(t),1.80+.20*sin(t)) for t in np.linspace(-.5*pi,1.5*pi,13)],.10,D-.10,2,1.,'y'); cap(c,FR(D-.10),[(-2.30+.20*cos(t),1.80+.20*sin(t)) for t in np.linspace(0,2*pi,14)[:-1]],.0,1.,pipe=pipe,pr=.012)
    if lace: s0=[(x+.004,z) for x,z in sec[1:11]]; q=crom(s0,2); N=np.gradient(q,axis=0); N/=np.linalg.norm(N,axis=1,keepdims=True); q=q+np.c_[N[:,1],-N[:,0]]*.016; l=cum(q); k=min(l[-1],2.12); y0,y1=.07,2.19; r=l<=k+.05; grid(lace,[[(x,y0+(y1-y0)*t,z+.004*math.sin(t*23+i)) for t in np.linspace(0,1,5)] for i,(x,z) in enumerate(q[r])],[[(t,.02+w/2.2) for t in np.linspace(0,1,5)] for w in l[r]])
    plump(cA,tA,A[2],A[3],.62*A[2]/1.62,(A[0],A[1],1.62),yaw,A[4],3,seed=4,fr=fA); plump(cB,tB,B[2],B[3],.60*B[2]/1.45,(B[0],B[1],1.60),40,-62,-9,seed=9)
def far_day(c,cA,cB): return lambda:fbox((c,-2.9,2.96,.06,2.2,.42,1.62),(c,-2.4,1.02,0,.34,1.5,2.25),(c,-2.93,-2.36,.06,2.2,.42,2.35),('p1_lace',-2.95,-2.40,.07,2.21,2.1,2.63),(cA,1.4,2.8,.25,.7,1.62,2.9),(cB,-2.1,-1.5,.5,1.7,1.6,2.4))
def headcloth(cl,row='gall',dip=.12,h=.60):
    """flat pelmet of the wall cloth, its lower edge drawn down in the middle and at the ends, with a braid"""
    def f(hw,Y,z1):
        w=hw+.055; b=[tuple(p) for p in crom([(-w,z1-h-dip),(-w*.80,z1-h-dip),(-w*.62,z1-h+.02),(-w*.34,z1-h),(-w*.17,z1-h-dip*.5),(0,z1-h-dip),(w*.17,z1-h-dip*.5),(w*.34,z1-h),(w*.62,z1-h+.02),(w*.80,z1-h-dip),(w,z1-h-dip)],3)]; cap(cl,FR(Y+.012),b+[(w,z1),(-w,z1)],0.,1.); tape(row,[(x,Y+.018,z+.01) for x,z in b[::-1]],(0,0,-1))
        for s in(-1,1): cap(cl,SX(s*w,s),[(0,z1-h-dip),(Y+.012,z1-h-dip),(Y+.012,z1),(0,z1)],0.,1.); tape(row,[(s*(w+.005),0,z1-h-dip+.01),(s*(w+.005),Y+.015,z1-h-dip+.01)][::s],(0,0,-1))
    return f
# ================ qa: Queen Anne. B-60 and C-65, after H1726. Dark polished mahogany; damask gold in B-60, purple in C-65 (the maker made it in purple, green and golden yellow)
REPS.update(p1_qa_curt=(2.,2.24),p1_qa_uph=(16.6/12,9.5/12),p1_qa_seat=(11/12,13/12),p1_qa_cush=(1.,1.12)); QA2=DECK=='C'
cl_('p1_qa_curt','p1_qa_silk2.jpg' if QA2 else 'p1_qa_silk.jpg',(.180,.086,.178) if QA2 else (.593,.409,.141),'p1_qa_silk_n.png',.37,two=True,web=dict(env=1.2)); cl_('p1_qa_uph','p1_qa_velv.jpg',(.274,.180,.053),rough=.62,k='pile'); cl_('p1_qa_seat','p1_qa_seat.jpg',(.279,.207,.091),rough=.62,k='pile'); cl_('p1_qa_cush','p1_qa_cush.jpg',(.72,.62,.42),rough=.37); mat('p1_rosew',(.040,.012,.010),.18,web=dict(k='varnish',cut=2.6))
satin('qa',(.085,.038,.080) if QA2 else (.095,.115,.055))
S['qa']=dict(w='p1_mahog',line='p1_rosew',met='p1_silver',han='bail',leg='cab',cloth='p1_qa_uph',rep=1.,pipe='ff_gimp_gold',marb='ff_marb',gimp='ff_gimp_gold'); X_ST['qa']={}
REED=[(0,-.05),(0,.010),(.012,.024),(.030,.026),(.044,.013),(.056,.026),(.076,.026),(.090,.012),(.097,.0)]
def end_qa(x,s,P,full):
    """head or foot board: one flush sheet of veneer in a reeded edge that follows its outline; inside it a band of rosewood and a bead"""
    m='p1_mahog'
    for q in(1,-1):
        F=SX(x+q*.045,q); O=P if q>0 else [(a,b) for a,b in P[::-1]]; brd(m,F,O,-.045,0.,back=False,edge=False)
        if q==s: ring(m,F,O,REED); ring('p1_rosew',F,O,[(.100,.0015),(.196,.0015)]); full and ring(m,F,O,[(.200,.0),(.207,.017),(.224,.017),(.232,.0)])
        else: ring(m,F,O,[(0,-.05),(0,.018),(.075,.020),(.095,0)])
def bed_qa(W=3.1,L=6.6):
    m='p1_mahog'; x0,x1=-L/2+.10,L/2-.10; A,B=.05,W-.05; zt=3.86
    end_qa(x0,1,half(A,B,.26,[(0,zt-.68),(.012,zt-.44),(.085,zt-.25),(.24,zt-.135),(.52,zt-.075),(0,zt)]),False); end_qa(x1,1,half(A,B,.26,[(0,2.28),(.012,2.37),(.062,2.44),(.084,2.55),(.092,2.72),(.150,2.87),(.29,2.945),(.55,2.965),(0,3.0)]),True)
    [loft(m,[(x,y,.30,.060,.060),(x,y,.0,.045,.045)]) for x in(x0,x1) for y in(A+.06,B-.06)]
    F=SX(x0+.045,1); c=(A+B)/2; poly('p1_candle',F,oval(.085,.042,14,c,zt-.21),.016); knob('p1_dark',F,c,zt-.21,.016,.014,6); ring('p1_candle',F,oval(.085,.042,14,c,zt-.21),[(0,0),(0,.016)])
    box(m,x0,x1,A,A+.07,1.05,2.20); sweep(m,[(x1,A+.07,2.20),(x0,A+.07,2.20)],[(0,-.09),(.016,-.08),(.022,-.04),(.012,0),(0,0)],caps=False); box(m,x0,x1,B-.09,B-.03,1.05,1.50)      # board along the wall, rail in front
    brd(m,FR(B-.03),[(x0,1.50),(x0+1.95,1.50),(x0+1.93,1.80),(x0+1.80,1.93),(x0+1.35,2.02),(x0+.85,2.14),(x0+.42,2.34),(x0+.15,2.58),(x0,2.72)],-.032,.032); tube(m,crom([(x0+1.93,B-.03,1.80),(x0+1.80,B-.03,1.93),(x0+1.35,B-.03,2.02),(x0+.85,B-.03,2.14),(x0+.42,B-.03,2.34),(x0+.15,B-.03,2.58),(x0+.02,B-.03,2.72)],2),.042,5)
    bedclothes(x0,x1,W,'p1_satn_qa','p1_down_qa',W>3.6,A=.12,B=W-.10,back=W<3.6)
for n_,w_ in(('bed_qa',3.1),('bed4_qa',4.1)): pc(n_,6.6,w_,3.9,body=[(-3.3,3.3,0,w_-.05,0,3.1)],src='Titanic B-60, H1726',zc=1.9,far_=far_bed('qa',w_,6.6,3.86,3.0,val='p1_satn_qa',sp='ff_linen',quil='p1_down_qa',zt=2.2))(lambda w_=w_:bed_qa(w_))
pc('sofa_qa',6.,2.3,2.75,src='Titanic B-60, H1726',zc=1.4,far_=far_day('p1_qa_uph','p1_qa_cush','p1_satn_qa'))(lambda:daybed('p1_qa_uph','ff_gimp_gold','p1_qa_cush','ff_gimp_cream','p1_satn_qa','p1_cordd'))
VASE=[(0,.95),(.05,.78),(.16,.60),(.34,.68),(.54,.95),(.68,1.02),(.76,.80),(.79,.46),(.835,.46),(.87,.80),(.93,1.06),(1.,1.06)]      # height and half width of the splats, foot to top
def vase(m,F,u,z0,z1,w,d0=-.018,d1=.020): lath(m,F,[(u,z0+(z1-z0)*t,w*q) for t,q in VASE],d0,d1)
QAF=[(-.060,-.030),(.060,-.030),(.060,.020),(.046,.032),(.030,.020),(-.030,.020),(-.046,.032),(-.060,.020),(-.060,-.030)]
def chair_qa():
    """side chair: frame bent in one line round the back, a vase-shaped splat down to a cross rail, loose seat, cabriole legs in front"""
    m='p1_mahog'; W,D=1.5,1.54; F=BP(.205,1.46,.155); q=[(-.56,1.40),(-.575,1.95),(-.605,2.50),(-.595,2.80),(-.52,2.945),(-.32,3.01),(0,3.045)]; bend(m,F,crom(q+[(-u,v) for u,v in q[:-1][::-1]],2)[::-1],QAF,caps=False)
    vase(m,F,0,1.90,2.99,.185); brd(m,F,R(-.56,.56,1.80,1.905),-.020,.024); E=[(.555,.17),(.655,D-.30),(.690,D-.13),(.655,D-.045),(.36,D-.012),(0,D),(-.36,D-.012),(-.655,D-.045),(-.690,D-.13),(-.655,D-.30),(-.555,.17)]; top(m,E,1.46,[(-.04,-.30),(0,-.29),(0,-.03),(-.014,0)]); rect(m,BK(.17),-.555,.555,1.17,1.46); pad('p1_qa_seat',E,(0,.84),1.455,.115)
    for s in(-1,1): cabr(m,s*.60,D-.135,1.22,s*.8,1,.105,1.1); box(m,s*.60-.075,s*.60+.075,D-.21,D-.05,1.13,1.22); loft(m,[(s*.585,.0+.055,0,.046,.050),(s*.565,.150,.62,.052,.058),(s*.560,.205,1.18,.055,.062),(s*.560,.205,1.48,.052,.05)])
def chairarm_qa():
    """round-backed armchair: a flat rail runs from arm to arm, over the back a raised crest with rolled ends; four uprights, a vase splat on either side"""
    m='p1_mahog'; D=1.80; zr=2.27; h_=[(.835,1.50,zr-.05),(.865,1.12,zr-.03),(.850,.72,zr-.01),(.735,.38,zr),(.45,.155,zr+.01),(0,.075,zr+.015)]; q=crom(h_+[(-x,y,z) for x,y,z in h_[:-1][::-1]],3); rail3(m,q,(.13,.115,.10,.10,.10,.115,.13),.085)
    n=np.linspace(-1,1,17); hh=np.interp(np.abs(n),[0,.62,.78,.90,1.],[.33,.325,.27,.16,.05]); P=[(.60*t,.082+.17*abs(t)**2.1*.62,zr+.05+k/2) for t,k in zip(n,hh)]; rail3(m,P[::-1],.078,hh[::-1],up=(0,-.12,1)); [lathe(m,[(0,-.045),(.052,-.04),(.058,0),(.052,.04),(0,.045)],(0,0,0),8) if 0 else ball(m,(s*.545,.150,zr+.135),.062) for s in(-1,1)]
    E=[(.0,.17),(.40,.205),(.66,.40),(.775,.74),(.80,1.15),(.80,1.52),(.76,1.60),(0,1.63),(-.76,1.60),(-.80,1.52),(-.80,1.15),(-.775,.74),(-.66,.40),(-.40,.205)]; top(m,E,1.46,[(-.04,-.27),(0,-.26),(.006,-.13),(0,-.03),(-.014,0)],True); pad('p1_qa_seat',E,(0,.92),1.455,.12,.90)
    for s in(-1,1):
        loft(m,[(s*.765,1.505,1.20,.066,.066),(s*.770,1.505,1.50,.060,.060),(s*.815,1.495,1.75,.050,.050),(s*.835,1.490,zr-.08,.052,.052)]); cabr(m,s*.735,1.475,1.21,s*.7,1,.11,1.1); loft(m,[(s*.60,-.0+.05,0,.045,.050),(s*.535,.165,.60,.052,.058),(s*.485,.255,1.20,.056,.062),(s*.480,.245,1.48,.052,.050),(s*.500,.165,zr-.03,.046,.040)])
        vase(m,(lambda s:lambda u,v,d:(s*(.785+.075*(v-1.46)/.75)+s*d,u,v))(s),.83,1.45,zr-.035,.165)
pc('chair_qa',1.5,1.56,3.05,src='Titanic B-60, H1726',zc=1.6,far_=far_chair('qa',1.5,1.52,3.05))(chair_qa); pc('chairarm_qa',2.,1.82,2.7,src='Titanic B-60, H1726',zc=1.5,far_=far_chair('qa',1.86,1.78,2.6,True))(chairarm_qa)
def tab_qa(w,d,z,cut=.20,fr=.40,lamp_=True):
    """square table with the corners cut, a glass-smooth top held by small studs, frieze with a wavy lower edge, cabriole legs under square blocks"""
    m='p1_mahog'; P=oct_(-w/2,w/2,0,d,cut); top(m,P,z,[(-.06,-.115),(-.020,-.105),(0,-.080),(0,-.050),(-.012,-.040),(-.012,0)],True); k=.10; a,b=-w/2+k,w/2-k; za=z-.10
    for F,l in((FR(d-k),(a,b)),(BK(k),(a,b)),(SX(b,1),(k,d-k)),(SX(a,-1),(k,d-k))):
        u0,u1=l; L=u1-u0; e=[(0,-1.),(.21,-1.),(.255,-.95),(.285,-.80),(.32,-.72),(.50,-.70),(.68,-.72),(.715,-.80),(.745,-.95),(.79,-1.),(1,-1.)]; Q=[(u0+L*t,z-.10+(fr-.10)*h) for t,h in e]; brd(m,F,Q+[(u1,za),(u0,za)],-.03,0.,back=False); tube(m,[F(u,v,.002) for u,v in Q],.012,4,cap=False)
        [knob('ff_brass',(lambda F:lambda u,v,d_:F(u,v,d_+k-.004))(F),u0+L*t,z-.065,0.,.013,4) for t in(.14,.5,.86)]
    for sx in(-1,1):
        for y,sy in((d-k-.06,1),(k+.06,-1)): x=sx*(b-.06); box(m,x-.085,x+.085,y-.085,y+.085,z-fr-.06,za,skip='+z'); sweep(m,[(x+i*.085,y+j*.085,z-fr-.06) for i,j in((1,-1),(1,1),(-1,1),(-1,-1))],[(-.02,-.05),(.0,-.045),(.020,-.02),(.012,.0),(0,.01)],True); cabr(m,x,y,z-fr-.09,sx,sy,.10,1.15,7)
mat('p1_bulb_gl',(1,.93,.82),.3,emit=2.2,two=True)
def lyre_qa(x,y,z,m='p1_silver'):
    """silvered table lamp of B-60: round foot, two arms like a lyre with rolled ends, bell shade of six panels"""
    lathe(m,[(0,0),(.205,0),(.212,.022),(.195,.050),(.130,.075),(.060,.100),(.034,.140),(.028,.205),(.050,.225),(.030,.245),(.055,.285),(.078,.335),(.055,.385),(.026,.415),(.040,.450),(.030,.560),(.046,.590),(.030,.620),(.030,.74)],(x,y,z),12)
    for s in(-1,1): tube(m,crom([(x+s*.02,y,z+.215),(x+s*.10,y,z+.235),(x+s*.185,y,z+.33),(x+s*.180,y,z+.45),(x+s*.115,y,z+.56),(x+s*.095,y,z+.67),(x+s*.125,y,z+.745),(x+s*.170,y,z+.735),(x+s*.165,y,z+.690)],2),[.013,.015,.018,.020,.022,.022,.021,.020,.019,.019,.019,.019,.018,.017,.016,.015,.014],6)
    shade6(x,y,z+.80,.175,.375,.47,6,a0=.3,bell=2.2,k=5); lathe('p1_bulb',[(0,.76),(.05,.82),(.06,.90),(0,.98)],(x,y,z),6); tube('p1_cord',crom([(x+.02,y-.03,z+.60),(x+.05,y-.10,z+.42),(x+.03,y-.13,z+.20),(x+.08,y-.26,z+.015),(x+.20,y-.42,z+.012)],3),.009,3)
LYQ=lambda x,y,z:(x,y,z+1.0,42.,(1,.80,.56),.12)
SQL=lambda w,d:[(sx*(w/2-.16),y) for sx in(-1,1) for y in(.16,d-.16)]
pc('tabside_qa',1.6,1.6,2.42,body=[(-.65,.65,0,1.3,0,2.42)],light=[LYQ(0,.68,2.42)],src='Titanic B-60, H1726; the table in the photograph is about 2.2 ft square',zc=1.7,far_=far_tab('qa',oct_(-.68,.68,0,1.36,.14),2.42,.36,SQL(1.36,1.36)))(lambda:(tab_qa(1.36,1.36,2.42,.13,.36),lyre_qa(0,.68,2.42)))
pc('taboval_qa',2.4,1.6,2.42,light=[LYQ(.05,.80,2.42)],src='Titanic B-60, H1726',zc=1.7,far_=far_tab('qa',oct_(-1.15,1.15,0,1.6,.2),2.42,.4,SQL(2.3,1.6)))(lambda:(tab_qa(2.3,1.6,2.42),lyre_qa(.05,.80,2.42)))
pc('tabround_qa',2.6,2.6,2.42,light=[LYQ(.1,1.2,2.42)],src='Titanic B-60, H1726',zc=1.5,far_=far_tab('qa',oct_(-1.2,1.2,0,2.4,.22),2.42,.4,SQL(2.4,2.4)))(lambda:(tab_qa(2.4,2.4,2.42,.22),lyre_qa(.1,1.2,2.42)))
def candle6(x,y,z,m,ht=.40,r0=.080,r1=.185,h=.24,sm='p1_bulb_shade',rim='p1_cordd'):   # drip pan, white tube, bell shade of six panels with dark seams (B-60)
    lathe(m,[(.012,-.06),(.030,-.04),(.060,-.006),(.064,.012),(.028,.018)],(x,y,z),9); lathe('p1_candle',[(.028,.012),(.028,ht)],(x,y,z),7); shade6(x,y,z+ht-.04,r0,r1,h,6,sm,rim,a0=.52,bell=2.1,cord=.007); lathe('p1_bulb',[(0,ht),(.026,ht+.04),(.030,ht+.08),(0,ht+.12)],(x,y,z),6)
def cartp(F,u,v,w,d=.02,flipu=False,m='p1_silv2'): a,b,c,e=O2['cart']; h=w*(e-b)/(c-a); sheet(m,F,u-w/2,u+w/2,v-h/2,v+h/2,O2['cart'],d,flipu=flipu)
def wl_qa():
    """wall light of B-60: rococo plate, two arms that roll under and up, candles with bell shades"""
    m='p1_silver'; F=FR(0.); cartp(F,0,.03,.50,.035); poly(m,F,oval(.15,.21,14,0,.05),.012)
    for s in(-1,1): tube(m,crom([(s*.05,.05,-.12),(s*.12,.11,-.19),(s*.22,.17,-.15),(s*.30,.21,-.20),(s*.41,.235,-.17),(s*.455,.24,-.07),(s*.455,.24,-.01)],3),[.020]*6+[.017]*7+[.019]*6,6); tube(m,crom([(s*.22,.17,-.15),(s*.20,.17,-.08),(s*.145,.15,-.07)],3),.012,4); candle6(s*.455,.24,.05,m)
pc('wl_qa',1.15,.5,.9,body=(),light=[(s*.455,.24,.48,30,(1,.80,.56),.06) for s in(-1,1)],src='Titanic B-60, H1726',zc=.2)(wl_qa)
def bellglass(x,y,z,m='p1_silver',r1=.215,h=.36,n=8,gl='p1_bulb_opal'):   # a glass bell that hangs from z, ribbed
    lathe(m,[(.0,.05),(.045,.04),(.062,.0),(.066,-.05),(.055,-.06)],(x,y,z),9); shade6(x,y,z-.04-h,.060,r1,h,n,m=gl,rim=m,bell=2.3,cord=.006,k=5); lathe('p1_bulb',[(0,-h*.95),(.045,-h*.8),(.052,-h*.6),(.03,-h*.35)],(x,y,z),6)
def bl_qa():
    """light over the bed: the same plate, two arms from which ribbed glass bells hang"""
    m='p1_silver'; F=FR(0.); cartp(F,0,.05,.44,.035); poly(m,F,oval(.13,.19,14,0,.05),.012)
    for s in(-1,1): tube(m,crom([(s*.04,.05,.02),(s*.10,.13,.10),(s*.19,.20,.06),(s*.27,.25,-.05),(s*.34,.27,-.06),(s*.40,.275,-.14),(s*.40,.275,-.21)],3),[.020]*7+[.017]*6+[.019]*6,6); tube(m,crom([(s*.19,.20,.06),(s*.23,.22,.12),(s*.20,.20,.17),(s*.15,.18,.14)],3),.011,4); bellglass(s*.40,.275,-.24)
pc('bl_qa',1.25,.52,.9,body=(),light=[(s*.40,.275,-.62,32,(1,.86,.64),.08) for s in(-1,1)],src='Titanic B-60, H1726',zc=-.1)(bl_qa)
pc('lamp_qa',1.2,1.2,0,body=(),light=[(0,0,-.34,380,(1,.84,.64),.30)],src='Titanic B-60, H1726, where only the lower edge of the bowl is seen; form after B-64',ceiling=True,far_=lambda:lathe('p1_bulb',[(.54,-.10),(.40,-.42),(0,-.55)],(0,0,0),8))(lambda:bowl('p1_silver','p1_silver'))
# case furniture of qa
def glass_qa(X,y0,hw,z0,z1):
    """looking glass with a low arched head, the reeded edge and the band of rosewood of the bed"""
    m='p1_mahog'; F=FR(y0); P=half(-hw,hw,z0,[(0,z1-.62),(.015,z1-.38),(.10,z1-.18),(.27,z1-.08),(.55,z1-.02),(0,z1)]); glassy(m,F,P,.0,((0,0),(0,.045),(.014,.062),(.036,.062),(.050,.050),(.130,.050),(.142,.064),(.160,.062),(.175,.012)),.05); ring('p1_rosew',F,P,[(.060,.0515),(.115,.0515)])
def wdoor_qa(X,f,a,b,c,e,hand):
    m='p1_mahog'; joined(m,f,a,b,[(c,c+.18),(c+1.72,c+1.88),(e-.18,e)],.16,.05,line=None,prof=EM_); [ring('p1_rosew',f,R(a+.16+.10,b-.16-.10,p+.10,q-.10),[(0,.0535),(.045,.0535)]) for p,q in((c+.18,c+1.72),(c+1.88,e-.18))]
    u=b-.08 if hand>0 else a+.08; key('p1_silver',f,u,c+2.13,.05); bail('p1_silver',f,u,c+1.95,.05,.09); [box('p1_silver',w-.011,w+.011,f(0,0,.03)[1],f(0,0,.068)[1],z,z+.22) for z in(c+.35,e-.6) for w in((a-.005) if hand>0 else (b+.005),)]
def feet_qa(X,x,y): cabr('p1_mahog',x,y,.36,1 if x>0 else -1,1 if y>.6 else -1,.085,1.2)
def chest_qa(X,x0,x1,d): m='p1_mahog'; [feet_qa(X,x,y) for x in(x0+.10,x1-.10) for y in(.12,d-.10)]; sweep(m,[(x,y,.32) for x,y in three(x0,x1,d)],[(0,-.03),(.02,-.02),(.02,.03),(0,.045)],caps=False); return .32
chest_qa.han='bail'
X_ST['qa'].update(leg=lambda X,x,y,z1,sx,sy:cabr('p1_mahog',x,y,z1,sx,sy,.10,1.15,7),feet=feet_qa,glass=glass_qa,door=wdoor_qa,chest=chest_qa,cedge=OG,prof=EM_,edge=[(-.03,-.10),(-.012,-.09),(0,-.06),(0,-.025),(-.012,0)],frieze=lambda X,f,x0,x1,z0,z1:ring('p1_rosew',f,R(x0+.05,x1-.05,z0+.05,z1-.05),[(0,.002),(.04,.002)]))
def case_set(X,man):
    """washstands, dressing table, writing table, wardrobes and chest of a set, in the manner of its photographed pieces"""
    pc('ws1_'+X,2.6,1.7,6.3,src=man,zc=2.9,far_=far_wash(X,2.44,1.68,2.62,1,6.24))(lambda:wash(X)); pc('ws2_'+X,4.1,1.75,6.3,src=man,zc=2.9,far_=far_wash(X,4.,1.72,2.62,2,6.24))(lambda:wash(X,4.,1.72,n=2)); pc('dt_'+X,3.4,1.6,6.05,src=man,zc=3.,far_=far_dress(X))(lambda:dress(X)); pc('wt_'+X,3.2,1.8,3.25,src=man,zc=1.7,far_=far_write(X))(lambda:write_(X))
    pc('ward_'+X,2.2,1.75,6.6,src=man,zc=3.2,far_=far_ward(X,2.2,1.75,6.6))(lambda:ward(X)); pc('ward2_'+X,3.6,1.75,6.7,src=man,zc=3.2,far_=far_ward(X,3.6,1.75,6.7))(lambda:ward(X,3.6,1.75,6.7,True)); pc('drawers_'+X,3.,1.6,3.2,src=man,zc=1.6,far_=far_chest(X,3.,1.6,3.2))(lambda:chest(X)); pc('drawers22_'+X,2.2,1.6,3.2,src=man,zc=1.6,far_=far_chest(X,2.2,1.6,3.2))(lambda:chest(X,2.2))
case_set('qa','in the manner of the photographed pieces of B-60; the form is a guess')
# doors and windows of qa
def notch(a,b,c,e,r=.26,s=.05,bot=False,n=5):
    """outline with the upper corners cut: a small step in, then a quarter round (the panels of B-60)"""
    f=lambda cx,cz,q0,q1:[(cx+r*cos(t),cz+r*sin(t)) for t in np.linspace(q0,q1,n)]; R_=f(b-s-r,e-r-.0,0,pi/2); L_=f(a+s+r,e-r-.0,pi/2,pi); return [(a,c),(b,c),(b,e-r)]+R_+L_+[(a,e-r)]
def face_qa(sg):
    """seen through the open door in the photograph of B-58: a tall upper panel with a round-arched head and carved corners, a low flat panel at the height of the lock, a lower panel with cut corners"""
    F=faceF(sg); m='p1_mahog'; rect(m,F,0,2.4,.05,6.5,turn=True); a,b=.33,2.07; W=b-a; T_=lambda P:[(P[0],0.)]; BD=[(0,0),(.0,.020),(.012,.030),(.036,.030),(.052,.014),(.066,.014),(.076,.0)]
    z0,z1=3.24,6.20; ring(m,F,R(a,b,z0,z1),BD); r=(W-.10)/2; c=(a+b)/2; zc=z1-.06-r; t=np.linspace(0,pi,15); A=[(c-r,z0+.05),(c+r,z0+.05)]+[(c+r*cos(x),zc+r*sin(x)) for x in t]; ring(m,F,A,[(.0,.006),(.010,.022),(.034,.022),(.048,.004)]); poly(m,F,[(c+(u-c)*.945,z0+.10 if v<z0+.2 else zc+(v-zc)*.945) for u,v in A],.004,uvf=lambda u,v:(v/4+.3,u/2+.1))
    [sheet('p1_orn2',F,min(x,x+q*.34),max(x,x+q*.34),z1-.40,z1-.06,O2['qa_span'],.010,flipu=q<0) for x,q in((a+.05,1),(b-.05,-1))]
    ring(m,F,R(a,b,2.78,3.14),BD); poly(m,F,R(a+.075,b-.075,2.855,3.065),.004,uvf=lambda u,v:(u/4+.1,v/2)); P=notch(a,b,.50,2.66,.20,.05); ring(m,F,P,BD); poly(m,F,notch(a+.075,b-.075,.575,2.585,.17,.04),.004,uvf=lambda u,v:(v/4+.6,u/2+.4))
    s=1 if sg<0 else -1; brd('p1_silver',F,R(lockx(sg,.14)-.045,lockx(sg,.14)+.045,2.74,3.36),0,.020,back=False); [knob('p1_silver',F,lockx(sg,.14),z,.02,.050,9) for z in(3.16,)]; key('p1_silver',F,lockx(sg,.14),2.88,.021)
FACE['qa']=face_qa; EDGE['qa']='p1_mahog'; doors_for('qa'); curt_('qa',lambda:wcurt('p1_qa_curt','p1_mahog',headcloth('p1_qa_curt','gall',.12,.58),trim='tass'))

# ================ l6: Louis XVI. B-58 and C-63, after H1728. Cream lacquer; furniture in satin mahogany with inlaid lines (the maker). The bedsteads read as white as the linen on the plate, their urns and small mounts dark: white enamel with brass
REPS.update(p1_l6_curt=(.5,16/12),p1_l6_uph=(3.4/12,4.6/12),p1_l6_bord=(3.4/12,4.6/12),p1_l6_cush=(5.2/12,5.2/12)); CRM=(.80,.735,.575)
wood('p1_satm','p1_satm.jpg',.19,(.190,.053,.014)); mat('p1_enam',(.80,.765,.67),.28,web=dict(k='enamel',cut=2.6,sharp=55)); metal('p1_brassd',(.50,.33,.115),.25); mat('p1_l6_val',(.45,.35,.19),.82,two=True,web=dict(k='cloth',cut=1.7,sharp=35))
cl_('p1_l6_curt','p1_l6_silk.jpg',(.640,.495,.222),rough=.37,two=True,web=dict(env=1.2)); cl_('p1_l6_uph','p1_l6_velv.jpg',(.556,.466,.267),rough=.62,k='pile'); cl_('p1_l6_bord','p1_l6_bord.jpg',(.357,.286,.132),'p1_l6_velv_n.png',.62,k='pile'); mat('p1_l6_cush',tex='p1_l6_cush.jpg',rough=.55,bakecol=(.777,.706,.552),web=dict(k='linen',sharp=75,cut=1.5)); satin('l6',(.215,.132,.044))
mat('p1_l6_lacv',CRM,.34,web=dict(k='enamel',cut=3.3)); mat('p1_l6_trim',tex='p1_l6_trim.jpg',nrm='p1_trim_n.png',ns=1.,rough=.36,bakecol=CRM,web=dict(k='enamel',cut=3.)); mat('p1_l6_band',tex='p1_l6_band.jpg',nrm='p1_l6_band_n.png',ns=1.,rough=.36,bakecol=(.59,.50,.34),web=dict(k='enamel',cut=3.)); mat('p1_l6_line',(.150,.088,.020),.40,web=dict(k='enamel',cut=3.3)); mat('p1_l6_orn',tex='p1_l6_orn.png',nrm='p1_l6_orn_n.png',ns=1.,rough=.38,alpha=True,two=True,bakecol=(.20,.12,.03),web=dict(k='enamel',cut=3.))
mat('p1_l6_mount',tex='p1_l6_orn.png',nrm='p1_l6_orn_n.png',ns=1.,rough=.30,metal=.85,alpha=True,two=True,bakecol=(.30,.19,.06),web=dict(k='metal',cut=2.)); mat('p1_bulb_white',(1,1,1),.8,emit=2.1,tex='p1_shadew.jpg',two=True); mat('p1_bulb_pleatw',(1,1,1),.8,emit=2.1,tex='p1_pleatw.jpg',two=True); mat('p1_cordw',(.74,.68,.54),.8,web=dict(k='cloth',cut=3.))
L6O=dict(over=(8,8,944,228),crown=(8,240,632,460),drop=(644,240,769,912),cons=(780,240,943,586),cryst=(950,240,1012,696),span=(8,470,228,690),ros=(240,470,284,514),oval=(296,470,612,642),swag=(8,700,392,812),reed=(400,700,554,806),sprig=(560,700,640,796),arab=(8,820,464,888),brass=(480,820,640,980))      # parts of p1_l6_orn.png, as in tex_period1.py
L6B=dict(dash=(4,41),rope=(50,137),flut=(146,264),arab=(273,413))
S['l6']=dict(w='p1_satm',line='ff_line',met='ff_brass',han='ring',leg='sq',cloth='p1_l6_uph',rep=1.,pipe='ff_gimp_cream',marb='ff_marb',gimp='ff_gimp_cream'); X_ST['l6']={}
def pleats(m,P0,P1,z1,z0,w=.235,seed=3,d=.070):
    """valance in flat pleats, each laid over the next; the folds hang a little unevenly. Outside to the right of travel"""
    P0,P1=np.array(P0,float),np.array(P1,float); L=float(np.linalg.norm(P1-P0)); e=(P1-P0)/L; n=np.array([e[1],-e[0]]); k=max(2,round(L/w)); r=np.random.default_rng(seed); c=np.linspace(0,L,k+1); c[1:-1]+=r.normal(size=k-1)*.022; Z=[z1,z1-.5*(z1-z0),z0]; G=[]; U=[]; sd=0.
    for a,b in zip(c,c[1:]):
        s1,s2,f1,f2=r.normal(size=4)*[.012,.022,.007,.013]; hem=.012*r.normal()
        for q,h in((0.,.003),(.50,.62),(.93,1.),(1.,.86),(.955,.10)):
            g=[]
            for j,z in enumerate(Z): t=(0,.5,1)[j]; sw_=(s1 if j==1 else s2 if j==2 else 0.)*(.2+.8*q); p=P0+e*(a+(b-a)*q+sw_)+n*(d*h*(1.+.45*t)+(f1 if j==1 else f2 if j==2 else 0.)*q+.010*t); g.append((float(p[0]),float(p[1]),z+(hem if j==2 else 0.)))
            sd+=0. if not G else math.dist(g[0][:2],G[-1][0][:2]); G.append(g); U.append([(sd,z) for z in Z])
    grid(m,G,U)
def urn(m,x,y,z,k=1.,n=9): lathe(m,[(.060*k,0),(.060*k,.016*k),(.022*k,.036*k),(.024*k,.062*k),(.062*k,.092*k),(.088*k,.140*k),(.093*k,.180*k),(.082*k,.196*k),(.055*k,.230*k),(0,.240*k)],(x,y,z),n)
def post6(m,x,y,z1,w=.076,b=.118): loft(m,[(x,y,0,b,b),(x,y,.035,b,b)]); rect(m,TP(.035),x-b,x+b,y-b,y+b); loft(m,[(x,y,.035,b*.86,b*.86),(x,y,.16,w,w),(x,y,z1-.05,w,w)]); loft(m,[(x,y,z1-.05,w+.014,w+.014),(x,y,z1,w+.014,w+.014)]); rect(m,TP(z1),x-w-.014,x+w+.014,y-w-.014,y+w+.014)
RAIL6=[(-.040,-.045),(.040,-.045),(.040,-.022),(.028,-.012),(.028,.012),(.040,.022),(.040,.045),(-.040,.045),(-.040,.022),(-.028,.012),(-.028,-.012),(-.040,-.022),(-.040,-.045)]
def rail6(m,x,a,b,z,k=1.): sweep(m,[(x,a,z),(x,b,z)],[(d*k,h*k) for d,h in RAIL6],caps=False)
def bal6(m,x,y,z0,z1,r=.027): h=z1-z0; lathe(m,[(r*.9,0),(r*.40,h*.20),(r,h*.50),(r*.40,h*.80),(r*.9,h)],(x,y,z0),6)
def dot6(m,F,u,v,r=.028): grid(m,[[F(u+cos(a)*r*q,v+sin(a)*r*q,h*r) for q,h in((1.,0),(.80,.75),(0,1.05))] for a in np.linspace(0,2*pi,7)],[[(0,0)]*3]*7)
def end_l6(x,A,B,z1,foot):
    """end of the enamelled bedstead: square posts with brass urns, moulded rails, flat bars; small turned brass balusters in the upper register and a pierced plate in the middle"""
    m='p1_enam'; g='p1_brassd'; [(post6(m,x,y,z1),urn(g,x,y,z1)) for y in(A,B)]; a,b=A+.07,B-.07; W=b-a; zt=z1-.15; zr=zt-.36; rail6(m,x,a,b,zt); rail6(m,x,a,b,.98,.85); rail6(m,x,a,b,.70,.85); F=SX(x,1 if foot else 1); bars=(.14,.385,.615,.86)
    for t in bars: y=a+W*t; box(m,x-.022,x+.022,y-.034,y+.034,.70,zt-.03,skip='-z,+z'); [dot6(g,SX(x+q*.022,q),y,z) for q in((-1,1) if foot else (1,)) for z in(zr,.98)[:2 if q>0 and foot else 1]]
    for i,(p,q) in enumerate(zip((0,)+bars,bars+(1,))):
        y0,y1=a+W*p+(.034 if i else 0),a+W*q-(.034 if i<4 else 0); w=y1-y0; c=(y0+y1)/2; mid=i==2
        if mid: zl=zr-.10; box(m,x-.018,x+.018,y0,y1,zt-.155,zt-.125,skip='-x*,-y,+y'); box(m,x-.020,x+.020,y0,y1,zr-.022,zr+.018,skip='-y,+y'); box(m,x-.020,x+.020,y0,y1,zl-.105,zl-.065,skip='-y,+y'); k=max(1,round(w/.27)); h=(zt-.155)-(zr+.018); [sheet('p1_l6_mount',F,y0+w*j/k,y0+w*(j+1)/k,zr+.018,zt-.155,L6O['brass'],0.) for j in range(k)]; sheet('p1_l6_mount',F,y0+.02,y1-.02,zt-.128,zt-.048,L6O['arab'],0.); sheet('p1_l6_mount',F,y0+.02,y1-.02,zl-.062,zr-.024,L6O['arab'],0.); zl-=.09
        else: zl=zr; box(m,x-.020,x+.020,y0,y1,zr-.030,zr+.022,skip='-y,+y'); n=4 if w>.6 else 2; [bal6(g,x,y0+w*(j+.5)/n,zr+.022,zt-.036) for j in range(n)]
        n=5 if w>.6 else 3 if w>.36 else 1; f=[y0+w*(j+.5)/n for j in range(n)]
        for j,y in enumerate(f): box(m,x-.014,x+.014,y-.024,y+.024,1.01,zl-.02,skip='-z,+z')
        if foot: y=f[n//2]; [sheet('p1_l6_mount',SX(x+q*.0155,q),y-.030,y+.030,zl-1.02,zl-.07,(684,400,728,880),0.) for q in(-1,1)]
def bed_l6(W=3.1,L=6.6):
    m='p1_satm'; x0,x1=-L/2+.125,L/2-.125; A,B=.125,W-.125; end_l6(x0,A,B,3.17,False); end_l6(x1,A,B,3.03,True)
    box(m,x0+.03,x1-.03,A-.045,A+.03,1.05,2.18); inlay('ff_line',FR(A+.03),R(x0+.14,x1-.12,1.75,2.10),.0015,.010); box(m,x1-.095,x1-.045,A+.03,B-.05,.62,1.62); box(m,x0+.03,x1-.03,B-.14,B-.09,1.10,1.50)      # board along the wall, end board behind the bars, rail in front
    G=FR(B-.0); O=[(x0+.05,1.50),(x0+1.98,1.50),(x0+1.98,1.70)]+[tuple(q) for q in crom([(x0+1.98,1.72),(x0+1.82,1.80),(x0+1.68,1.98),(x0+1.55,2.17),(x0+1.36,2.27),(x0+1.05,2.31),(x0+.5,2.36),(x0+.05,2.44)],2)]; brd(m,G,O,-.035,.030); inlay('ff_line',G,[(c0+(-.10 if c0>x0+1.6 else (.08 if c0<x0+.2 else 0)),c1+(.09 if c1<1.6 else -.075)) for c0,c1 in O],.0315,.010)
    bedclothes(x0+.03,x1-.06,W,'p1_l6_val','p1_down_l6',W>3.6,zt=2.16,vz=1.545,A=.17,B=B-.045,back=W<3.6,val=lambda p,q,z:pleats('p1_l6_val',p,q,z,.10))
for n_,w_ in(('bed_l6',3.1),('bed4_l6',4.1)): pc(n_,6.6,w_,3.45,body=[(-3.3,3.3,0,w_-.05,0,3.0)],src='Titanic B-58, H1728',zc=1.8,far_=(lambda w_:lambda:(far_bed('l6',w_,6.6,2.9,2.8,w='p1_enam',val='p1_l6_val',sp='ff_linen',quil='p1_down_l6',zt=2.2)(),0))(w_))(lambda w_=w_:bed_l6(w_))
def seat_l6(E,cy,zr=1.17,h=.175,dome=.12,c='p1_l6_uph',cb='p1_l6_bord',gimp='ff_gimp_cream',fr=.17,wd='p1_satm',cx=0.):
    """seat stuffed over the rails: straight sides of the bordered cloth, a domed top, pale braid along the rail"""
    top(wd,E,zr,[(-.03,-fr),(0,-fr),(0,0)],True,face=True); Q=list(E)+[E[0]]; C=np.array((cx,cy)); f=lambda p,k:tuple(C+(np.array(p)-C)*k); s=cum(Q); z=zr+h
    grid(cb,[[(*f(p,k),q) for k,q in((1.004,zr),(1.016,zr+h*.45),(1.006,z))] for p in Q],[[(l,q) for q in(zr,zr+h*.45,z)] for l in s]); grid(c,[[(*f(p,k),z+q) for k,q in((1.006,0),(.962,.38*dome),(.80,.76*dome),(.45,.96*dome),(0,dome))] for p in Q],[[(f(p,k)[0],-f(p,k)[1]) for k in(1.006,.962,.80,.45,0)] for p in Q]); tape('gimp',[(*f(p,1.012),zr+.046) for p in Q],[(*(np.array(p)-C)*.10,-1) for p in Q],h=.046)
def back_l6(F,h,z0,z1,m='p1_satm',top_=True,med=True):
    """back of the chairs of B-58: a square frame, the top rail with a raised tablet, five reeds that draw together downwards and a round medallion across them"""
    [brd(m,F,R(s*h-.056,s*h+.056,z0-.45,z1-.17),-.045,.030,turn=True,back=True) for s in(-1,1)]; t=.40*h; brd(m,F,[(-h-.060,z1-.19),(h+.060,z1-.19),(h+.060,z1-.05),(t+.02,z1-.05),(t-.01,z1),(-t+.01,z1),(-t-.02,z1-.05),(-h-.060,z1-.05)],-.050,.040); inlay('ff_line',F,R(-h+.02,h-.02,z1-.165,z1-.075),.0415,.009); brd(m,F,R(-h+.05,h-.05,z0,z0+.10),-.030,.030); brd(m,F,R(-.17,.17,z0-.015,z0+.125),-.034,.038)
    for j in range(5): u=(j-2)*.078; bend(m,F,[(u*.80,z0+.11),(u,z1-.17)],[(-.028,-.016),(.028,-.016),(.028,.010),(.012,.024),(-.012,.024),(-.028,.010),(-.028,-.016)],caps=False)
    zm=(z0+z1)/2-.01; med and (grid('p1_rosew',[[F(.112*q*cos(a),zm+.135*q*sin(a),d) for q,d in((1.,-.02),(1.,.040),(.86,.050),(.72,.042),(0,.046))] for a in np.linspace(0,2*pi,17)],[[(.1*q,.2*a/6) for q in(1.,1.,.86,.72,0)] for a in np.linspace(0,2*pi,17)]),poly(m,F,oval(.112,.135,14,0,zm)[::-1],-.02))
def leg6(m,x,y,z1,a=.062,b=.040,ln=True):   # square, tapering, a pale line along the edges
    loft(m,[(x,y,z1,a,a),(x,y,.0,b,b)])
    if ln: [quad(ln if isinstance(ln,str) else 'ff_line',[(x+sx*(a+(b-a)*t+.0012)*1.+tx*u*(a+(b-a)*t),y+sy*(a+(b-a)*t+.0012)+ty*u*(a+(b-a)*t),z1*(1-t)) for u,t in((u0,.03),(u0,.97),(u1,.97),(u1,.03))][::-1],[(0,0)]*4) for sx,sy,tx,ty in((0,1,-1,0),(1,0,0,1),(-1,0,0,-1)) for u0,u1 in((-.80,-.62),(.62,.80))]
def chair_l6():
    m='p1_satm'; W,D=1.45,1.50; E=[(.56,.12),(.66,D-.14),(.63,D-.04),(.32,D-.012),(0,D),(-.32,D-.012),(-.63,D-.04),(-.66,D-.14),(-.56,.12)]; seat_l6(E,.80); F=BP(.150,1.30,.085); back_l6(F,.545,1.86,2.86)
    for s in(-1,1): leg6(m,s*.585,D-.115,1.0); loft(m,[(s*.555,.045,0,.045,.048),(s*.550,.125,.60,.052,.056),(s*.545,.155,1.0,.056,.058),(s*.545,.150,1.45,.056,.045)])
def chairarm_l6():
    """armchair: the arms leave the back in a hollow curve, run level and end in a small block with a boss over a straight support; a second rail low at the sides"""
    m='p1_satm'; D=1.74; h=.80; E=[(.68,.14),(.80,D-.22),(.77,D-.06),(.40,D-.015),(0,D),(-.40,D-.015),(-.77,D-.06),(-.80,D-.22),(-.68,.14)]; seat_l6(E,.92); F=BP(.170,1.30,.085); back_l6(F,.665,1.90,2.90)
    for s in(-1,1):
        leg6(m,s*.735,D-.155,1.0); loft(m,[(s*.675,.045,0,.047,.050),(s*.668,.140,.60,.054,.058),(s*.665,.175,1.0,.058,.060),(s*.665,.165,1.45,.056,.045)])
        rail3(m,crom([(s*.665,.095,2.50),(s*.690,.170,2.33),(s*.745,.330,2.19),(s*.800,.62,2.12),(s*.815,1.0,2.10),(s*.815,1.36,2.10)],3),(.085,.10,.115,.115),(.10,.075,.070,.070)); box(m,s*.815-.066,s*.815+.066,1.36,1.50,2.045,2.150); lathe(m,[(0,.0),(.040,.0),(.040,.012),(.020,.022),(0,.024)],(s*.815,1.43,2.150),8); knob(m,FR(1.50),s*.815,2.098,0.,.032,8)
        loft(m,[(s*.765,1.555,1.10,.056,.056),(s*.785,1.500,1.42,.046,.046),(s*.808,1.440,1.80,.042,.042),(s*.815,1.430,2.05,.050,.050)]); rail3(m,[(s*.690,.17,1.60),(s*.752,.80,1.575),(s*.795,1.47,1.555)],.050,.075)
pc('chair_l6',1.5,1.52,2.87,src='Titanic B-58, H1728',zc=1.55,far_=far_chair('l6',1.45,1.5,2.86))(chair_l6); pc('chairarm_l6',1.9,1.78,2.92,src='Titanic B-58, H1728',zc=1.5,far_=far_chair('l6',1.76,1.74,2.9,True))(chairarm_l6)
def tab_l6(rx,ry,cy,z,sz=1.30,k=.80):
    """small oval or round table: glass-smooth top with two pale lines let in near the edge, a low frieze with a pale line, four thin square legs lined at the edges, a shelf with hollow sides between them"""
    m='p1_satm'; P=oval(rx,ry,36,0,cy); C=lambda q:oval(rx-q,ry-q,36,0,cy); top(m,P,z,[(-.05,-.070),(-.012,-.062),(0,-.050),(0,-.012),(-.010,0)],True); 
    for a,b in((.085,.095),(.105,.110)): A_,B_=C(a),C(b); grid('ff_line',[[(*p,z+.0015),(*q,z+.0015)] for p,q in zip(A_+A_[:1],B_+B_[:1])],[[(0,0),(0,.01)]]*37)
    sweep('ff_line',[(x,y,z) for x,y in C(-.0012)],[(0,-.036),(0,-.026)],True,caps=False); zf=z-.235; Q=C(.055); sweep(m,[(x,y,0) for x,y in Q],[(-.03,zf),(0,zf),(0,z-.06)],True,caps=False); sweep('ff_line',[(x,y,0) for x,y in C(.0538)],[(0,zf+.022),(0,zf+.034)],True,caps=False); L_=[(sx*(rx-.055)*.7071*1.01,cy+sy*(ry-.055)*.7071*1.01) for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1))]
    for x,y in L_: loft(m,[(x,y,z-.06,.056,.056),(x,y,zf,.056,.056)]); leg6(m,x,y,zf,.054,.034)
    if sz:
        O=[]
        for (x0,y0),(x1,y1) in zip(L_,L_[1:]+L_[:1]): c=np.array(((x0+x1)/2,(y0+y1)/2)); c=c+(np.array((0,cy))-c)*.42; O+=[tuple(p) for p in crom([(x0*.97,cy+(y0-cy)*.97),(c[0]*.5+x0*.5*.86,c[1]*.5+(cy+(y0-cy)*.86)*.5),tuple(c),(c[0]*.5+x1*.5*.86,c[1]*.5+(cy+(y1-cy)*.86)*.5),(x1*.97,cy+(y1-cy)*.97)],2)[:-1]]
        top(m,O,sz,[(-.01,-.045),(0,-.040),(0,-.008),(-.008,0)],True); add(m,[(x,y,sz-.045) for x,y in O[::-1]],[tuple(range(len(O)))],[[(x/4,y/2) for x,y in O[::-1]]])
def lyre_l6(x,y,z,m='p1_silver'):
    """table lamp of B-58: a round foot on small balls, a fluted cone, a vase between two arms bent like a lyre, a white pleated shade"""
    lathe(m,[(0,.028),(.140,.028),(.152,.044),(.152,.074),(.140,.086),(.143,.098),(.118,.112),(.078,.150),(.050,.205),(.032,.262),(.023,.290),(.040,.306),(.024,.322),(.034,.350),(.064,.425),(.058,.505),(.031,.555),(.043,.572),(.027,.605),(.018,.72)],(x,y,z),14); [ball(m,(x+.120*cos(a),y+.120*sin(a),z+.022),.022) for a in np.arange(4)*pi/2+.4]
    for s in(-1,1): tube(m,crom([(x+s*.018,y,z+.312),(x+s*.082,y,z+.335),(x+s*.130,y,z+.420),(x+s*.120,y,z+.530),(x+s*.082,y,z+.615),(x+s*.088,y,z+.685)],3),[.013]*3+[.021]*9+[.016]*4,6)
    shade(x,y,z+.665,.200,.272,.385,26,1.4,'p1_bulb_pleatw','p1_cordw'); lathe('p1_bulb',[(0,.70),(.045,.76),(.055,.85),(0,.94)],(x,y,z),6); tube('p1_cordw',crom([(x+.01,y-.03,z+.42),(x+.05,y-.12,z+.20),(x+.09,y-.22,z+.020),(x+.24,y-.40,z+.012)],3),.009,3)
LYL=lambda x,y,z:(x,y,z+.86,40.,(1,.84,.64),.11)
pc('taboval_l6',1.56,1.56,2.36,body=[(-.7,.7,.1,1.5,0,2.36)],light=[LYL(-.12,.82,2.36)],src='Titanic B-58, H1728: round, about a foot and a half across',zc=1.7,far_=far_tab('l6',oval(.77,.77,24,0,.78),2.36,.16,[(sx*.5,.78+sy*.5) for sx in(-1,1) for sy in(-1,1)]))(lambda:(tab_l6(.77,.77,.78,2.36),lyre_l6(-.12,.82,2.36)))
pc('tabside_l6',1.3,1.3,2.36,light=[LYL(0,.68,2.36)],src='Titanic B-58, H1728',zc=1.7,far_=far_tab('l6',oval(.65,.65,24,0,.65),2.36,.16,[(sx*.42,.65+sy*.42) for sx in(-1,1) for sy in(-1,1)]))(lambda:(tab_l6(.65,.65,.65,2.36),lyre_l6(0,.68,2.36)))
pc('tabround_l6',2.5,2.5,2.42,light=[LYL(.1,1.2,2.42)],src='the small table of B-58, H1728, made larger; a guess',zc=1.5,far_=far_tab('l6',oval(1.22,1.22,24,0,1.25),2.42,.16,[(sx*.82,1.25+sy*.82) for sx in(-1,1) for sy in(-1,1)]))(lambda:(tab_l6(1.22,1.22,1.25,2.42,1.0),lyre_l6(.1,1.2,2.42)))
def foot_l6(a,b,D,zb):
    """the wooden frame of the day bed: a stout square post at the front corners, a rail under the cloth"""
    m='p1_satm'; [box(m,x-.10,x+.10,y-.10,y+.10,.0,h,skip='-z') for x,y,h in((a+.22,D-.13,zb+.02),(b-.08,D-.13,zb+.02),(a+.22,.12,zb),(b-.08,.12,zb),(-.02,D-.13,zb))]; sweep(m,[(b+.005,.02,zb),(b+.005,D+.0,zb),(a+.12,D+.0,zb)],[(-.05,-.20),(.0,-.19),(.0,-.02),(-.02,.004),(-.06,.004)]); inlay('ff_line',FR(D+.0),R(a+.35,b-.14,zb-.155,zb-.055),.0015,.009)
pc('sofa_l6',6.,2.3,2.75,src='Titanic B-58, H1728; the raised end is hidden there and drawn after B-60',zc=1.4,far_=far_day('p1_l6_uph','p1_l6_cush','p1_l6_uph'))(lambda:daybed('p1_l6_uph','ff_gimp_cream','p1_l6_cush','ff_gimp_cream','p1_l6_uph','ff_gimp_cream',foot=foot_l6,zb=.80,front='p1_l6_bord'))
def cone6(x,y,z,r0,r1,h,m='p1_bulb_white',rim='p1_cordw',n=6): shade6(x,y,z,r0,r1,h,n,m,rim,bell=1.12,k=2,cord=.006); lathe('p1_bulb',[(0,h*.15),(.040,h*.30),(.045,h*.55),(0,h*.80)],(x,y,z),6)
def bl_l6():
    """light over the bed of B-58: a tall stem like a torch with leaf cups and a ring at either end, before it a bow from which two small white shades hang"""
    m='ff_ormolu'; y=.10; lathe(m,[(0,-.62),(.022,-.61),(.036,-.57),(.026,-.53),(.045,-.49),(.060,-.43),(.040,-.38),(.050,-.355),(.030,-.34),(.030,.28),(.046,.30),(.034,.33),(.078,.375),(.088,.415),(.060,.45),(.034,.475),(.052,.53),(.046,.60),(.022,.645),(0,.66)],(0,y,0),10); [tube(m,[(.034*cos(a),y,z+.034*sin(a)) for a in np.linspace(0,2*pi,9)],.009,4,cap=False) for z in(-.655,.695)]; box(m,-.05,.05,0,y,-.10,.10,skip='-y')
    P=[(-.40,.385,.0),(-.40,.385,.10),(-.355,.385,.225),(-.20,.385,.305),(0,.385,.325),(.20,.385,.305),(.355,.385,.225),(.40,.385,.10),(.40,.385,.0)]; tube(m,crom(P,2),.022,7); tube(m,crom([(0,y,.40),(0,.24,.37),(0,.385,.325)],2),.019,6); lathe(m,[(.0,-.034),(.034,-.030),(.040,0),(.034,.030),(0,.034)],(0,.385,.325),8)
    for s in(-1,1): lathe(m,[(0,.03),(.045,.02),(.062,-.02),(.095,-.05),(.090,-.062)],(s*.40,.385,0.),9); cone6(s*.40,.385,-.44,.092,.235,.385)
pc('bl_l6',1.3,.64,1.5,body=(),light=[(s*.40,.385,-.30,30,(1,.86,.66),.07) for s in(-1,1)],src='Titanic B-58, H1728',zc=0.)(bl_l6); pc('wl_l6',1.3,.64,1.5,body=(),light=[(s*.40,.385,-.30,30,(1,.86,.66),.07) for s in(-1,1)],src='as the light over the bed of B-58; no other wall light is seen: a guess',zc=0.)(bl_l6)
pc('lamp_l6',1.25,1.25,0,body=(),light=[(0,0,-.36,390,(1,.85,.66),.30)],src='Titanic B-58, H1728: bowl of cut glass in a rim with two rows of ornament, a pine cone below',ceiling=True,far_=lambda:lathe('p1_bulb',[(.54,-.10),(.40,-.42),(0,-.55)],(0,0,0),8))(lambda:(bowl('ff_ormolu','ff_ormolu',.57,.46),[lathe('ff_ormolu',[(.0,-.012),(.017,-.006),(.017,.006),(0,.012)],(.612*cos(a),.612*sin(a),-.075),5) for a in np.arange(28)*2*pi/28]))
# case furniture of l6
def glass_l6(X,y0,hw,z0,z1):
    m='p1_satm'; F=FR(y0); z2=z1-.22; P=half(-hw,hw,z0,[(0,z2-.35),(.03,z2-.20),(.16,z2-.06),(.42,z2-.012),(0,z2)]); glassy(m,F,P,.0,((0,0),(0,.045),(.012,.058),(.040,.058),(.052,.046),(.120,.046),(.132,.058),(.150,.056),(.165,.012)),.05); ring('ff_line',F,P,[(.074,.0475),(.084,.0475)]); sheet('p1_l6_mount',F,-.46,.46,z2-.215,z2+.110,L6O['crown'],.066)
def wdoor_l6(X,f,a,b,c,e,hand):
    m='p1_satm'; joined(m,f,a,b,[(c,c+.18),(c+1.72,c+1.88),(e-.18,e)],.16,.05,line=None,prof=EM_)
    for p,q in((c+.18,c+1.72),(c+1.88,e-.18)): inlay('ff_line',f,R(a+.16+.11,b-.16-.11,p+.11,q-.11),.0535,.011); [sheet('p1_l6_mount',f,u-.045,u+.045,v-.045,v+.045,L6O['ros'],.0545) for u in(a+.16+.155,b-.16-.155) for v in(p+.155,q-.155)]
    u=b-.08 if hand>0 else a+.08; knob('ff_brass',f,u,c+1.95,.05,.036); key('ff_brass',f,u,c+2.13,.05); [box('ff_brass',w-.011,w+.011,f(0,0,.03)[1],f(0,0,.068)[1],z,z+.22) for z in(c+.35,e-.6) for w in((a-.005) if hand>0 else (b+.005),)]
def feet_l6(X,x,y): loft('p1_satm',[(x,y,.32,.072,.072),(x,y,.05,.046,.046),(x,y,.0,.050,.050)])
def chest_l6(X,x0,x1,d): m='p1_satm'; [feet_l6(X,x,y) for x in(x0+.08,x1-.08) for y in(.10,d-.09)]; sweep(m,[(x,y,.32) for x,y in three(x0,x1,d)],[(0,-.03),(.02,-.02),(.02,.03),(0,.045)],caps=False); return .32
chest_l6.han='ring'
X_ST['l6'].update(leg=lambda X,x,y,z1,sx,sy:leg6('p1_satm',x,y,z1,.064,.038),feet=feet_l6,glass=glass_l6,door=wdoor_l6,chest=chest_l6,ctop='ff_marb',cedge=SQ,prof=EM_,edge=[(-.02,-.06),(0,-.05),(0,-.012),(-.010,0)],frieze=lambda X,f,x0,x1,z0,z1:(inlay('ff_line',f,R(x0+.05,x1-.05,z0+.05,z1-.05),.002,.010),sheet('p1_l6_mount',f,(x0+x1)/2-.42,(x0+x1)/2+.42,z0+.06,z1-.05,L6O['swag'],.006)))
case_set('l6','in the manner of the photographed pieces of B-58; the form is a guess')
def face_l6(sg):
    """cream lacquer: thin dark lines, a line of pearls and an inner line with a square rosette in each corner, a painted scroll at the height of the lock (B-58)"""
    import styles_period1 as Y; F=faceF(sg); m='p1_l6_lacv'; rect(m,F,0,2.4,.05,6.5,uv=(0,.6,0,3.2)); a,b=.32,2.08
    for p,q in((.55,2.62),(3.30,6.18)): Y.mould(F,R(a,b,p,q),Y.DOOR6,'p1_l6_trim',m); Y.corners6(F,R(a+.155,b-.155,p+.155,q-.155),.0052)
    x=sorted((lockx(sg,.46),lockx(sg,2.08))); Y.mould(F,R(x[0],x[1],2.80,3.12),[(0,0,.0,.010,None),(0,.010,.012,.010,'line'),(.012,.010,.030,.010,None),(.030,.010,.036,.002,None)],'p1_l6_trim',m); Y.run('p1_l6_band',F,x[0]+.05,x[1]-.05,[(.004,2.86),(.004,3.06)],'arab',rep=1.)
    g='p1_brassd'; u=lockx(sg,.15); brd(g,F,[(u-.035,2.74),(u+.035,2.74),(u+.050,2.80),(u+.050,3.14),(u+.035,3.20),(u+.018,3.26),(u-.018,3.26),(u-.035,3.20),(u-.050,3.14),(u-.050,2.80)],0,.022,back=False); knob(g,F,u,3.05,.022,.052,10); key(g,F,u,2.86,.023)
FACE['l6']=face_l6; EDGE['l6']='p1_l6_lacv'; doors_for('l6'); entrance('l6',lambda sg:(face_l6(sg),slats(faceF(sg),'p1_l6_lacv',.32+.13,2.08-.13,.55+.13,2.62-.13,8,0.,.004,.026,True))); curt_('l6',lambda:wcurt('p1_l6_curt','p1_l6_lacv',headcloth('p1_l6_curt','gall',.10,.58),trim='tass'))

# ================ od: Old Dutch. B-59 and C-72, after H1732. Dark fumed oak (the maker); patterned Utrecht velvet over a high wainscot; the great bed a four-poster with plush curtains, an arcade at its foot
O2.update(od_lion=(8,310,178,490),od_strap=(186,310,322,470),od_pend=(330,310,382,550),od_flut=(390,310,520,470),od_scr=(528,310,748,440),od_lock=(756,310,1016,440),od_cap=(528,450,748,510),od_band=(8,500,322,556))
REPS.update(p1_od_uph=(11/12,13/12),p1_od_cush=(10/12,10/12),p1_od_cush2=(7/12,7/12)); wood('p1_oakd','p1_oakd.jpg',.40,(.069,.031,.014),k='wood'); mat('p1_od_orn',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.42,alpha=True,two=True,bakecol=(.069,.031,.014),web=dict(k='wood',cut=2.)); mat('p1_ebon',(.018,.010,.006),.38,web=dict(k='wood',cut=2.6))
cl_('p1_od_uph','p1_od_tap.jpg',(.209,.166,.072),rough=.62,k='pile'); cl_('p1_od_cush','p1_od_cush.jpg',(.811,.738,.584),rough=.55); cl_('p1_od_cush2','p1_od_cush2.jpg',(.100,.080,.033),'p1_nap_n.png',.70,k='pile'); mat('p1_lace_od',tex='p1_lace_od.png',rough=.9,alpha=True,two=True,bakecol=(.766,.721,.623),web=dict(k='linen',cut=1.6)); mat('p1_od_pl',(.060,.047,.017),.78,nrm='p1_nap_n.png',ns=1.,two=True,web=dict(k='pile',sharp=70,cut=1.6)); satin('od',(.135,.100,.036)); mat('p1_od_lock',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.30,metal=.9,alpha=True,two=True,bakecol=(.60,.57,.50),web=dict(k='metal',cut=2.))
S['od']=dict(w='p1_oakd',line='p1_ebon',met='p1_brassd',han='ring',leg='turned',cloth='p1_od_uph',rep=1.,pipe='ff_gimp_gold',marb='ff_marb',gimp='ff_gimp_gold'); X_ST['od']={}
def carve(F,u,v,n,w,d=.02,h=None,flipu=False,m='p1_od_orn'): a,b,c,e=O2[n]; h=h or w*(e-b)/(c-a); sheet(m,F,u-w/2,u+w/2,v-h/2,v+h/2,O2[n],d,flipu=flipu)      # a part of the ornament sheet with its middle at (u,v)
def flutes(F,a,b,z0,z1,d=.02,m='p1_od_orn'):
    """flutes with round ends between z0 and z1: the ends keep their shape, the middle is stretched"""
    x0,y0,x1,y1=O2['od_flut']; e=min(.10,(z1-z0)*.3); k=34; Z=[(z0,z0+e,y1-k,y1),(z0+e,z1-e,y0+k,y1-k),(z1-e,z1,y0,y0+k)]; [sheet(m,F,a,b,p,q,(x0,s,x1,t),d) for p,q,s,t in Z]
def curls(F,u,v,s,r=.045,m='p1_oakd',d=.0,t=.05): bend(m,F,[(u-s*r*1.2,v+r*1.0),(u,v+r)]+volute(u,v,r,r*.25,s,1.9,8)[1:],bar(r*.30,d,d+t))      # small carved scroll
def post_od(x,y,full=True,z1=6.47,zb=3.58,k=.135):
    """bed post: a square foot with a sunk field, a plain turned shaft, then flutes, under a capital with small scrolls"""
    m='p1_oakd'; n=12 if full else 8; loft(m,[(x,y,0,k+.03,k+.03),(x,y,.16,k+.03,k+.03),(x,y,.21,k,k),(x,y,zb-.09,k,k),(x,y,zb-.06,k+.022,k+.022),(x,y,zb-.015,k+.022,k+.022),(x,y,zb,k,k)]); rect(m,TP(zb),x-k,x+k,y-k,y+k)
    if full: [ring(m,F,R(-k+.03,k-.03,.40,zb-.20),[(0,0),(.010,.012),(.022,.012),(.034,.001)]) for F in(lambda u,v,d:(x-u,y+k+d,v),lambda u,v,d:(x+k+d,y+u,v))]
    lathe(m,[(.118,zb),(.126,zb+.03),(.112,zb+.075),(.094,zb+.095),(.100,zb+.13),(.092,zb+.17),(.098,zb+.50),(.090,zb+.90),(.106,zb+.94),(.106,zb+.98),(.088,zb+1.02)] if full else [(.118,zb),(.094,zb+.1),(.096,zb+.5),(.088,zb+1.02)],(x,y,0),n); r=lambda a,i:.86 if i in(1,2) and int(round(a/(2*pi)*2*n))%2 else 1.
    lathe(m,[(.088,zb+1.02),(.088,zb+1.05),(.080,z1-.30),(.080,z1-.26)],(x,y,0),2*n if full else 8,mod=r if full else None); lathe(m,[(.080,z1-.26),(.098,z1-.24),(.080,z1-.215),(.088,z1-.13),(.112,z1-.07)] if full else [(.080,z1-.26),(.112,z1-.07)],(x,y,0),n); box(m,x-k,x+k,y-k,y+k,z1-.07,z1)
    if full: [dot6(m,F,s*(k-.030),z1-.112,.050) for F in(lambda u,v,d:(x-u,y+k-.02+d,v),lambda u,v,d:(x+k-.02+d,y+u,v)) for s in(-1,1)]
def arcade(x,a,b,n,z0=2.42,zs=3.03,zt=3.42):
    """open arcade of the foot board between y=a and b: n round arches on small turned columns, a keystone in each, a broad moulded rail above"""
    m='p1_oakd'; w=(b-a)/n; r=w/2-.050; T=np.linspace(0,pi,9); F=SX(x,1)
    for i in range(n):
        p,q=a+w*i,a+w*(i+1); c=(p+q)/2; A=[(c-r*cos(t),zs+r*sin(t)) for t in T]; brd(m,F,[(p,zt),(p,zs)]+A+[(q,zs),(q,zt)],-.035,.035); bend(m,SX(x+.035,1),A,[(0,0),(0,.018),(.036,.018),(.043,0)],caps=False); box(m,x-.055,x+.060,c-.030,c+.030,zs+r-.035,zs+r+.075)
        if i: box(m,x-.062,x+.062,p-.062,p+.062,zs-.035,zs); lathe(m,[(.056,z0),(.054,z0+.03),(.040,z0+.055),(.056,z0+.20),(.041,zs-.12),(.053,zs-.085),(.044,zs-.060),(.056,zs-.035)],(x,p,0),8); box(m,x-.062,x+.062,p-.062,p+.062,z0-.22,z0)
    sweep(m,[(x,a-.02,zt),(x,b+.02,zt)],[(-.075,0),(.075,0),(.105,.035),(.110,.085),(.090,.115),(.075,.125),(.070,.175),(-.070,.175),(-.075,.125),(-.090,.115),(-.110,.085),(-.105,.035),(-.075,0)],caps=False)
def bed_od(W=3.1,L=6.6,tall=False):
    m='p1_oakd'; k=.135; x0,x1=-L/2+.16,L/2-.16; A,B=.16,W-.24 if tall else W-.18; n=5 if tall else 4; a,b=A+k,B-k
    if tall: post_od(x1,B); post_od(x0,B); post_od(x1,A,False); post_od(x0,A,False)
    else:
        for x,z in((x1,3.60),(x0,4.05)):
            for y in(A,B): loft(m,[(x,y,0,k+.02,k+.02),(x,y,.16,k+.02,k+.02),(x,y,.20,k-.01,k-.01),(x,y,z-.08,k-.01,k-.01),(x,y,z-.05,k+.015,k+.015),(x,y,z,k+.015,k+.015)]); rect(m,TP(z),x-k-.015,x+k+.015,y-k-.015,y+k+.015); lathe(m,[(.085,z),(.075,z+.03),(.045,z+.055),(.060,z+.085),(.100,z+.16),(.106,z+.215),(.085,z+.28),(.035,z+.325),(.040,z+.35),(0,z+.385)],(x,y,0),10)
        arcade(x0,a,b,n,3.0,3.42,3.80); box(m,x0-.045,x0+.045,a,b,1.05,2.78)
    arcade(x1,a,b,n); f=lambda s:SX(x1+s*.045,s)      # the foot: solid board with a moulded lower edge under the arcade, pierced brackets below
    box(m,x1-.045,x1+.045,a,b,1.60,2.20,skip='+z'); rect(m,TP(2.20),x1-.045,x1+.045,a,b); [sweep(m,[(x1+s*.045,a,0),(x1+s*.045,b,0)][::s],[(0,1.60),(.030,1.61),(.040,1.65),(.030,1.70),(.012,1.72),(0,1.74)],caps=False) for s in(-1,1)]; [sweep(m,[(x1+s*.045,a,0),(x1+s*.045,b,0)][::s],[(0,2.12),(.020,2.14),(.024,2.18),(.010,2.205),(-.045,2.205)],caps=False) for s in(-1,1)]; mid=[ring(m,f(1),R(a+.10,b-.10,1.82,2.05),[(0,0),(.010,.012),(.024,.012),(.034,0)])]
    [carve(f(1),y+q*.20,1.485,'od_scr',.40,-.03,flipu=q<0) for y,q in((a,1),(b,-1))]
    G=FR(B+.03); box(m,x0+k,x1-k,B-.05,B+.03,1.48,2.12); [sweep(m,[(x1-k,B+.03,0),(x0+k,B+.03,0)],P,caps=False) for P in([(0,1.48),(.022,1.49),(.028,1.525),(.014,1.55),(0,1.555)],[(0,2.05),(.016,2.06),(.022,2.095),(.010,2.12),(0,2.12)])]; O=[(x0+k,2.12),(x0+2.55,2.12)]+[(x0+2.25+.30*cos(t),2.16+.32*sin(t)) for t in np.linspace(0,pi/2,6)]+[(x0+k,2.48)]; brd(m,FR(B),O,-.030,.022); tube(m,[(u,B-.004,v) for u,v in O[1:]],.030,5)
    box(m,x0+k,x1-k,A-.05,A+.02,1.05,2.16)
    bedclothes(x0+.03,x1-.06,W,'p1_satn_od','p1_down_od',W>3.6,zt=2.17,vz=1.50,A=A-.05,B=B-.045,back=W<3.6,yf=B-.055,fold=.74,amp=.125,vb=.24)
    [carve(FR(B-.01),u+q*.20,1.345,'od_scr',.40,0.,flipu=q>0) for u,q in((x0+k,1),(x1-k,-1))]; knob('p1_silver',G,x0+1.62,1.80,0.,.050,10)
    if tall: tester_od(x0,x1,A,B,k)
def tester_od(x0,x1,A,B,k,z1=6.47):
    """the top of the four-poster: blocks over the capitals, a deep cornice with a row of beads under it, below that a stepped pelmet of plush edged with braid and bullion; the curtains are drawn to the posts and gathered at the mattress"""
    m='p1_oakd'; c='p1_od_pl'; zt=7.40; X,Y=x1+.10,B+.10; P=[(X,A-.12),(X,Y),(x0-.14,Y)]
    sweep(m,[(x,y,0) for x,y in P],[(-.20,6.90),(0,6.90),(0,6.96),(.018,6.965),(.018,6.995),(.0,7.0),(.0,7.03),(.030,7.045),(.035,7.09),(.080,7.13),(.125,7.17),(.130,7.21),(.155,7.225),(.185,7.28),(.190,7.35),(.165,zt),(-.20,zt),(-.20,6.90)],caps=True)
    for F,l in((lambda u,v,d:(X+d,A-.12+u,v),Y-A+.12),(lambda u,v,d:(X-u,Y+d,v),X-x0+.14)): add('p1_od_run',[F(0,6.905,.010),F(l,6.905,.010),F(l,6.955,.010),F(0,6.955,.010)],[(0,1,2,3)],[[(0,1-511/1024),(l/1.06,1-511/1024),(l/1.06,1-463/1024),(0,1-463/1024)]])
    for x,y in((x1,B),(x0,B),(x1,A)):
        box(m,x-k,x+k,y-k,y+k,z1,6.93,skip='+z')
        for q in(-.05,.05): box(m,x+q-.020,x+q+.020,y+k,y+k+.013,z1+.06,6.84,skip='-y'); box(m,x+k,x+k+.013,y+q-.020,y+q+.020,z1+.06,6.84,skip='-x')
    def side(F,p,q):      # between two posts: the stepped pelmet, a carved bracket in either corner with a small turned drop
        h=.78; L_=[(p,6.42),(p+h,6.42),(p+h,6.54),(q-h,6.54),(q-h,6.42),(q,6.42)]; Q=L_+[(q,6.92),(p,6.92)]; [poly(c,F,O,d,uvf=lambda a,b:(a,b)) for O,d in((Q,-.075),(Q[::-1],-.080))]
        for (u,z),(v,_) in zip(L_[::2],L_[1::2]): [tape(n,[F(u,z+e,d),F(v,z+e,d)],(0,0,-1),h=t,off=.3*u) for n,e,d,t in(('bull',.045,-.070,.150),('gimp',.100,-.069,None),('gimp',.215,-.069,None))]
        for e,s in((p,1),(q,-1)):
            T=[(e+s*.62*(1-cos(t)),6.66+.25*sin(t)) for t in np.linspace(0,pi/2,8)]; brd(m,F,([(e,6.92)]+T)[::s],-.055,-.008,back=False,edge=False); tube(m,[F(u,v,-.008) for u,v in T],.017,3,cap=False); ball(m,F(e+s*.655,6.875,-.010),.030,n=3,m=5)
    side(lambda u,v,d:(-u,Y+d,v),k-x1,-x0-k); side(lambda u,v,d:(X+d,u,v),A+k,B-k)
    y=B-.06; x=x1-.05; g=dict(amp=.055,spread=.17,open_=.34,bulge=.05,k=2.2,trim='tie',full=1.8); z0=2.42; zc=3.02; g['rows']=[6.50,6.2,5.2,4.4,3.8,3.35,3.10,2.98,2.84,2.62,2.42]
    hem=lambda *k,**q:(lambda G:tape('bull',[tuple(p) for p in G[:,-1]],(0,0,-1),h=.11))(drape(*k,**q))
    hem(c,[(x1-.15,y),(x1-1.0,y)],6.50,z0,4,tie=zc,C=(x1-.24,y+.0),seed=3,sub=5,**g); hem(c,[(x0+.98,y),(x0+.15,y)],6.50,z0,4,tie=zc,C=(x0+.22,y+.02),seed=8,sub=4,**g); hem(c,[(x,A+.15),(x,A+.95)],6.50,z0,4,tie=zc,C=(x-.03,A+.25),seed=5,sub=4,**g); hem(c,[(x,B-1.0),(x,B-.15)],6.50,z0,4,tie=zc,C=(x-.04,B-.25),seed=9,sub=5,**g)
    [band((p,q),zz,.15,.11,(0,0),'tie',12,.10) for p,q,zz in((x1-.24,y,zc+.03),(x0+.22,y+.02,zc+.03))]; [band((p,q),zc+.03,.11,.15,(0,0),'tie',12,.10) for p,q in((x-.03,A+.25),(x-.04,B-.25))]
mat('p1_od_run',(.069,.031,.014),.42,nrm='p1_trim_n.png',ns=1.,web=dict(k='wood',cut=2.6))
for n_,w_,t_ in(('bed_od',3.1,False),('bed4_od',4.1,True)): pc(n_,6.6,w_,7.42 if t_ else 4.45,body=[(-3.3,3.3,0,w_-.08,0,3.6)],src='Titanic B-59, H1732' if t_ else 'the great bed of B-59, H1732, without its canopy: a guess',zc=3.4 if t_ else 2.,far_=(lambda w_=w_,t_=t_:(far_bed('od',w_,6.6,2.6 if t_ else 3.95,3.55,val='p1_satn_od',sp='ff_linen',quil='p1_down_od',zt=2.2)(),fbox(('p1_oakd',-3.3,3.3,0,w_-.06,6.9,7.4),('p1_oakd',3.0,3.28,w_-.38,w_-.10,3.4,6.9),('p1_oakd',-3.28,-3.0,w_-.38,w_-.10,3.4,6.9),('p1_oakd',3.0,3.28,.02,.30,3.4,6.9),('p1_od_pl',2.3,3.0,w_-.33,w_-.25,3.0,6.9),('p1_od_pl',-3.0,-2.3,w_-.33,w_-.25,3.0,6.9)) if t_ else None)))(lambda w_=w_,t_=t_:bed_od(w_,tall=t_))
def foot_od(a,b,D,zb):      # oak frame of the day bed: a rail with a double moulding on low turned feet
    m='p1_oakd'; sweep(m,[(b+.005,.02,0),(b+.005,D,0),(a+.12,D,0)],[(-.05,.44),(0,.445),(.014,.47),(.004,.50),(.0,.60),(.012,.63),(.026,.66),(.016,.70),(-.01,zb+.004),(-.06,zb+.004)]); [lathe(m,[(0,0),(.075,0),(.095,.05),(.100,.12),(.085,.20),(.050,.24),(.062,.28),(.062,.45)],(x,y,0),8) for x in(a+.24,-.02,b-.12) for y in((D-.13,.14) if x!=-.02 else(D-.13,))]
def low_od(c,pipe,a):      # the back of the day bed of B-59 is low and ends in a carved scroll
    x1=1.16; bk=[(.33,1.56),(.335,1.68),(.31,1.80),(.23,1.875),(.12,1.88),(.04,1.83),(.0,1.72),(.0,1.5)]; ext(c,bk,a+.55,x1,8,1.,up=True); m='p1_oakd'; box(m,x1,x1+.05,.02,.33,1.52,1.88); bend(m,FR(.02),[(x1+.05,1.845),(x1+.14,1.850)]+volute(x1+.21,1.73,.125,.035,1,2.0,12)[1:],bar(.030,0.,.30)); box(m,x1+.05,x1+.12,.04,.31,1.52,1.62,skip='-z'); tape('gimp',[(x1-.01,y,z+.002) for y,z in bk[:5]],(-1,0,0))
pc('sofa_od',6.,2.3,2.75,src='Titanic B-59, H1732',zc=1.4,far_=far_day('p1_od_uph','p1_od_cush','p1_od_cush2'))(lambda:daybed('p1_od_uph','ff_gimp_gold','p1_od_cush',None,'p1_od_cush2','ff_gimp_gold',foot=foot_od,zb=.72,low=low_od,yaw=5,lace='p1_lace_od',A=(2.32,.42,1.28,1.30,-4),fA=('tass',.060)))
# the tub-shaped armchair of B-59
def chairarm_od():
    """round-backed armchair: broad crest rail that steps down in a scroll to the arms, a row of little spindles under each arm, tapestry inside and out between narrow braids; turned legs in front, curved ones behind"""
    m='p1_oakd'; c='p1_od_uph'; H=[(.80,1.62),(.875,1.25),(.875,.88),(.775,.50),(.52,.215),(.22,.105),(0,.085)]; q=[tuple(p) for p in crom([(x,y) for x,y in H]+[(-x,y) for x,y in H[:-1][::-1]],3)]; n=len(q); N=offs([(x,y,0) for x,y in q]); s=cum(q); out=lambda i,z,d:(q[i][0]+N[i][0]*d,q[i][1]+N[i][1]*d,z); i0,i1=5,n-6      # travel from the right front round the back; outside is on the right
    if np.dot(N[n//2],(0,-1))<0: N=-N
    zr=1.14
    top(m,[(.80,1.60),(.70,1.72),(.36,1.80),(0,1.83),(-.36,1.80),(-.70,1.72),(-.80,1.60)]+[(q[i][0],q[i][1]) for i in range(n-1,-1,-2)],zr,[(-.05,-.13),(.0,-.125),(.012,-.10),(.0,-.075),(.0,-.02),(-.012,0)],True)
    E=[(.735,1.58),(.66,1.68),(.34,1.755),(0,1.785),(-.34,1.755),(-.66,1.68),(-.735,1.58)]+[(q[i][0]*.90,q[i][1]*.92+.09) for i in range(n-1,-1,-2)]; pad(c,E,(0,.92),zr,.32,.995); tape('gimp',[(x,y,zr+.052) for x,y in E+E[:1]],(0,0,-1))
    def cloth_(a,b,z0,z1): 
        for d,f in((.022,False),(-.030,True)): z=(z0 if d>0 else 1.30); K=range(a,b+1); grid(c,[[out(i,z,d),out(i,(z+z1)/2,d+(.018 if d>0 else -.03)),out(i,z1,d)] for i in K],[[(s[i],v) for v in(z,(z+z1)/2,z1)] for i in K],flip=f); [tape('gimp',[out(i,v,d+(.004 if d>0 else -.004)) for i in K],(0,0,-1)) for v in((z0+.075,z1-.012) if d>0 else(z1-.012,))]
    za=2.17; zg=1.80; zb=2.33; cloth_(0,i0,zr-.02,zg-.02); cloth_(i1,n-1,zr-.02,zg-.02); cloth_(i0,i1,zr-.02,zb)
    for K in(range(0,i0+1),range(i1,n)):
        rail3(m,[out(i,zg,0.) for i in K],.075,.055); rail3(m,[out(i,za,0.) for i in K],.115,.070); l=[s[K[0]]+(s[K[-1]]-s[K[0]])*t for t in(np.arange(6)+.8)/6.9]
        for u in l: i=int(np.searchsorted(s,u))-1; i=min(max(i,0),n-2); t=(u-s[i])/(s[i+1]-s[i]); x,y=q[i][0]*(1-t)+q[i+1][0]*t,q[i][1]*(1-t)+q[i+1][1]*t; loft(m,[(x,y,zg+.02,.017,.017),(x,y,(zg+za)/2,.012,.012),(x,y,za-.03,.017,.017)])
    K=range(i0-2,i1+3); w=lambda i:(lambda t:t*t*(3-2*t))(min(1.,min(i-i0+2,i1+2-i)/3.4)); rail3(m,[out(i,zb+.105-.215*(1-w(i)),.004) for i in K],[.085]*len(K),[.075+.195*w(i) for i in K])
    for i in(i0,i1): rail3(m,[out(i,z,.0) for z in(zr,1.6,2.0,2.33)],.09,.060,up=(N[i][0],N[i][1],0.))
    for k in(-1,1):
        x,y=k*.80,1.625; loft(m,[(x,y,zr-.13,.058,.058),(x,y,1.62,.052,.058),(x,y,1.86,.046,.052),(x,y,za+.035,.056,.075)]); rect(m,TP(za+.035),x-.056,x+.056,y-.075,y+.075); lathe(m,[(.0,0),(.034,0),(.040,.03),(.030,.07),(.046,.20),(.058,.74),(.044,.77),(.060,.80),(.046,.835),(.060,.865),(.044,.90),(.062,1.02)],(x,y-.01,0),8)
        loft(m,[(k*.66,.0+.03,0,.042,.045),(k*.60,.13,.42,.048,.052),(k*.575,.225,.80,.054,.058),(k*.57,.245,1.10,.058,.058)])
pc('chairarm_od',1.95,1.88,2.62,src='Titanic B-59, H1732',zc=1.4,far_=far_chair('od',1.8,1.76,2.55,True))(chairarm_od)
def chair_od():      # no small chair is seen in B-59: the armchair's parts on a straight frame
    m='p1_oakd'; c='p1_od_uph'; W,D=1.44,1.48; E=[(.60,.12),(.67,D-.10),(.60,D-.02),(.30,D+.02),(0,D+.03),(-.30,D+.02),(-.60,D-.02),(-.67,D-.10),(-.60,.12)]; top(m,E,1.24,[(-.05,-.14),(0,-.135),(.012,-.11),(.0,-.085),(0,-.02),(-.012,0)],True); pad(c,E,(0,.80),1.235,.24,.93); tape('gimp',[(x*.93,.80+(y-.80)*.93,1.292) for x,y in E+E[:1]],(0,0,-1)); F=BP(.150,1.24,.11)
    for k in(-1,1):
        brd(m,F,R(k*.56-.050,k*.56+.050,1.05,2.72),-.045,.035,turn=True); lathe(m,[(0,0),(.034,0),(.040,.03),(.030,.07),(.046,.20),(.058,.82),(.044,.85),(.060,.88),(.046,.915),(.060,.945),(.044,.98),(.062,1.11)],(k*.585,D-.09,0),8); loft(m,[(k*.565,.02,0,.042,.045),(k*.56,.10,.50,.048,.052),(k*.56,.150,1.12,.052,.050)])
    padded(c,F,R(-.505,.505,1.62,2.22),1.,(0,0),.012,.030); cap(c,F,R(-.505,.505,1.62,2.22)[::-1],-.020,1.); [brd(m,F,R(-.51,.51,z,z+h),-.035,.030) for z,h in((1.54,.085),(2.215,.060))]; [loft(m,[(*F(u,2.27,0.)[:2],2.27,.017,.017),(*F(u,2.40,0.)[:2],2.40,.012,.012),(*F(u,2.53,0.)[:2],2.53,.017,.017)]) for u in np.linspace(-.42,.42,7)]
    P=[(-.66,2.50),(.66,2.50),(.67,2.60),(.63,2.70),(.56,2.72),(.50,2.76),(.25,2.79),(0,2.80),(-.25,2.79),(-.50,2.76),(-.56,2.72),(-.63,2.70),(-.67,2.60)]; brd(m,F,P,-.050,.042); inlay('p1_ebon',F,R(-.46,.46,2.575,2.68),.0435,.010); tape('gimp',[F(u,1.665,.018) for u in(-.505,.505)],(0,0,-1)); tape('gimp',[F(u,2.225,.018) for u in(-.505,.505)],(0,0,-1))
pc('chair_od',1.5,1.55,2.86,src='in the manner of the armchair of B-59, H1732: a guess',zc=1.55,far_=far_chair('od',1.45,1.5,2.8))(chair_od)
def tab_od(w,d,z,L=None):
    """oak table of B-59: plain top with an inlaid line, a drawer in the frieze between fluted blocks, pierced scroll brackets, turned legs with a ball at either end, rails all round near the floor"""
    m='p1_oakd'; k=.155; top(m,[(-w/2,0),(w/2,0),(w/2,d),(-w/2,d)],z,[(-.09,-.105),(-.03,-.095),(-.006,-.070),(0,-.045),(-.010,-.035),(-.010,-.012),(-.022,0)],True); [ring('p1_ebon',TP(z),R(-w/2+q,w/2-q,q,d-q),[(0,.0015),(e,.0015)]) for q,e in((.130,.016),(.165,.006))]; zb=z-.105; zf=z-.36; zs=.40
    X=(-w/2+k+.02,w/2-k-.02); Y=(k+.02,d-k-.02); h=.085
    for x in X:
        for y in Y:
            box(m,x-h,x+h,y-h,y+h,zf-.10,zb,skip='+z'); lathe(m,[(.052,zf-.10),(.076,zf-.125),(.050,zf-.155),(.068,zf-.185),(.052,zf-.215),(.070,zf-.36),(.056,(zf+zs)/2),(.046,zs+.36),(.062,zs+.335),(.046,zs+.305),(.078,zs+.225),(.048,zs+.15),(.060,zs+.12)],(x,y,0),9); box(m,x-.072,x+.072,y-.072,y+.072,zs-.055,zs+.12); lathe(m,[(0,0),(.055,0),(.084,.07),(.088,.15),(.070,.23),(.044,.28),(.056,zs-.055)],(x,y,0),9)
            [flutes(F,a,b,zf-.07,zb-.02,h+.003) for F,a,b in((lambda u,v,e,x=x,y=y,q=(1 if y>d/2 else -1):(x-q*u,y+q*e,v),-.066,.066),(lambda u,v,e,x=x,y=y,q=(1 if x>0 else -1):(x+q*e,y+q*u,v),-.066,.066))]
    for F,a,b in((FR(Y[1]+h-.03),X[0]+h,X[1]-h),(BK(Y[0]-h+.03),X[0]+h,X[1]-h),(SX(X[1]+h-.03,1),Y[0]+h,Y[1]-h),(SX(X[0]-h+.03,-1),Y[0]+h,Y[1]-h)):
        slab(m,F,a,b,zf,zb,-.04,0.,sc=(4,2)); c=(a+b)/2; e=(b-a)*.20; ring(m,F,R(c-e,c+e,zf+.05,zb-.04),[(0,0),(.008,.014),(.020,.014),(.028,0)]); [vine(F,(a+c-e)/2 if j<0 else (b+c+e)/2,(zf+zb)/2,min(.40,(b-a)*.24)) for j in(-1,1)]; q=min(.30,(b-a)*.32); [carve(F,x+j*q/2,zf-q*.295,'od_scr',q,-.015,flipu=j<0) for x,j in((a,1),(b,-1))]
    for p,q in(((X[0],Y[0]),(X[1],Y[0])),((X[0],Y[1]),(X[1],Y[1])),((X[0],Y[0]),(X[0],Y[1])),((X[1],Y[0]),(X[1],Y[1]))): sweep(m,[(*p,0),(*q,0)],[(-.060,zs-.045),(.060,zs-.045),(.060,zs+.055),(.045,zs+.070),(.045,zs+.095),(-.045,zs+.095),(-.045,zs+.070),(-.060,zs+.055),(-.060,zs-.045)],caps=False)
def vine(F,u,v,w,m='p1_ebon',t=.008,d=.002):
    """small inlay of two scrolls back to back, w wide"""
    k=w/2; A=[(0,-.055),(.10,-.050),(.45,-.035),(.80,.000),(.90,.030),(.80,.050),(.66,.040),(.66,.018),(.74,.012)]
    for s in(-1,1): Q=np.array(crom([(s*x*k,z*w/.40) for x,z in A],2)); N=np.gradient(Q,axis=0); N/=np.linalg.norm(N,axis=1,keepdims=True); N=np.c_[-N[:,1],N[:,0]]; f=t*np.interp(np.linspace(0,1,len(Q)),[0,.4,1],[.5,1,.6]); G=[[F(u+p[0]+n[0]*q*e/2,v+p[1]+n[1]*q*e/2,d) for q in(-1,1)] for p,n,e in zip(Q,N,f)]; grid(m,G,[[(0,0)]*2]*len(G),flip=s<0)
def lyre_od(x,y,z,m='p1_silver'):
    """table lamp of B-59: a round foot, a ball between two arms that rise like a lyre and curl over at the top, a shade of six pleated panels"""
    lathe(m,[(0,0),(.185,0),(.195,.018),(.180,.045),(.120,.062),(.060,.085),(.032,.120),(.028,.165),(.050,.180),(.030,.200),(.058,.235),(.084,.285),(.080,.335),(.052,.385),(.032,.420),(.052,.445),(.030,.470),(.040,.530),(.024,.585),(.040,.625),(.026,.650),(.020,.80)],(x,y,z),14)
    for s in(-1,1): tube(m,crom([(x+s*.022,y,z+.185),(x+s*.100,y,z+.185),(x+s*.170,y,z+.265),(x+s*.165,y,z+.375),(x+s*.105,y,z+.470),(x+s*.092,y,z+.565),(x+s*.130,y,z+.655),(x+s*.180,y,z+.670),(x+s*.195,y,z+.620),(x+s*.160,y,z+.595)],2),[.013]*3+[.018]*11+[.015]*5,6)
    shade6(x,y,z+.72,.135,.315,.44,6,'p1_bulb_white','p1_cordw',a0=.35,bell=1.25,k=4,cord=.006); lathe('p1_bulb',[(0,.76),(.045,.82),(.055,.90),(0,.98)],(x,y,z),6)
LYO=lambda x,y,z:(x,y,z+.92,40.,(1,.82,.58),.11)
def tabset_od(w,d,z,lx,ly): tab_od(w,d,z); lyre_od(lx,ly,z); plump('ff_linen',None,.68,.42,.24,(lx-.60,ly+.32,z+.075),84,-16,0,n=6,seed=6,fr=('tass',.035))      # with the little white pin cushion of the photograph
pc('tabside_od',2.0,1.75,2.26,light=[LYO(.32,.98,2.26)],src='Titanic B-59, H1732',zc=1.6,far_=far_tab('od',R(-1.,1.,0,1.75),2.26,.24,[(sx*.82,y) for sx in(-1,1) for y in(.18,1.57)]))(lambda:tabset_od(2.0,1.75,2.26,.32,.98))
pc('tabround_od',2.5,2.2,2.36,light=[LYO(.3,1.0,2.36)],src='the table of B-59, H1732, made larger: a guess',zc=1.5,far_=far_tab('od',R(-1.2,1.2,0,2.1),2.36,.24,[(sx*1.0,y) for sx in(-1,1) for y in(.2,1.9)]))(lambda:tabset_od(2.4,2.1,2.36,.3,1.))
pc('taboval_od',2.4,1.6,2.36,light=[LYO(.3,.75,2.36)],src='the table of B-59, H1732, made larger: a guess',zc=1.5,far_=far_tab('od',R(-1.15,1.15,0,1.6),2.36,.24,[(sx*.97,y) for sx in(-1,1) for y in(.18,1.42)]))(lambda:tabset_od(2.3,1.6,2.36,.3,.75))
def wl_od():
    """wall light of B-59: a brass ball with a drop, two arms in S-curves, white candles with small shades of six panels"""
    m='ff_brass'; y=.14; lathe(m,[(0,.0),(.10,.0),(.105,.02),(.05,.035),(.035,.10)],(0,0,0),10) if 0 else grid(m,[[(cos(a)*r,d,-.02+sin(a)*r) for r,d in((.115,0),(.110,.022),(.045,.040),(.036,.11))] for a in np.linspace(0,2*pi,13)],[[(0,0)]*4]*13)
    lathe(m,[(0,-.29),(.016,-.275),(.026,-.245),(.014,-.215),(.034,-.195),(.020,-.170),(.062,-.140),(.104,-.075),(.108,-.02),(.086,.045),(.045,.085),(.030,.11),(.044,.135),(.028,.16),(.034,.30),(.024,.42),(.040,.45),(.020,.48),(0,.52)],(0,y+.02,0),12)
    for s in(-1,1): tube(m,crom([(s*.02,y+.02,.10),(s*.075,y+.07,.20),(s*.15,y+.17,.19),(s*.195,y+.23,.06),(s*.26,y+.30,-.01),(s*.345,y+.35,.04),(s*.40,y+.38,.17),(s*.41,y+.385,.30)],3),.0165,6); tube(m,crom([(s*.075,y+.07,.20),(s*.055,y+.10,.27),(s*.10,y+.13,.30),(s*.125,y+.145,.25)],3),.011,4); candle6(s*.41,y+.385,.34,m,ht=.46,r0=.105,r1=.215,h=.36,sm='p1_bulb_white',rim='p1_cordw')
pc('wl_od',1.2,.75,1.5,body=(),light=[(s*.41,.525,.92,30,(1,.78,.52),.07) for s in(-1,1)],src='Titanic B-59, H1732',zc=.3)(wl_od); pc('bl_od',1.2,.75,1.5,body=(),light=[(s*.41,.525,.92,26,(1,.78,.52),.07) for s in(-1,1)],src='Titanic B-59, H1725: one white shade is seen at the head of the great bed',zc=.3)(wl_od)
def lamp_od():
    """bowl of white glass in an oak and brass rim, close under the main beam of the ceiling (B-59). The beam hangs .74 ft below the deck above"""
    b=-.74; lathe('p1_oakd',[(0,b),(.62,b),(.655,b-.02),(.655,b-.060),(.62,b-.085),(.585,b-.10)],(0,0,0),28); lathe('ff_brass',[(.585,b-.085),(.595,b-.115),(.570,b-.135),(.535,b-.125)],(0,0,0),28); lathe('p1_bulb_opal',[(.555,b-.115),(.560,b-.20),(.530,b-.32),(.455,b-.43),(.33,b-.515),(.17,b-.562),(0,b-.575)],(0,0,0),24)
pc('lamp_od',1.32,1.32,0,body=(),light=[(0,0,-1.02,390,(1,.86,.68),.30)],src='Titanic B-59, H1732',ceiling=True,far_=lambda:lathe('p1_bulb_opal',[(.62,-.76),(.55,-1.0),(.33,-1.25),(0,-1.31)],(0,0,0),8))(lamp_od)
# case furniture of od
def mitred(m,F,a,b,c,e,d=.0,k=.10,ln=True):
    """the mitred field of the panelling of B-59: a small moulding, a flat band that slopes inwards, a second moulding round the raised middle"""
    ring(m,F,R(a,b,c,e),[(0,d),(.010,d+.020),(.024,d+.020),(.034,d+.004),(.034+k,d-.004+.022),(.040+k,d+.040),(.058+k,d+.040),(.066+k,d+.022)]); rect(m,F,a+.066+k,b-.066-k,c+.066+k,e-.066-k,d+.022,turn=e-c>b-a,off=_o())
def glass_od(X,y0,hw,z0,z1):      # stands a little off the wall, clear of the cap of the wainscot
    m='p1_oakd'; o=.105; F=FR(y0+o); zc=z1-.14; zf=zc-.30; [slab(m,F,q*(hw-.10)-.10,q*(hw-.10)+.10,z0,zf,-o,.07,sc=(4,2),turn=True) for q in(-1,1)]; slab(m,F,-hw+.20,hw-.20,z0,z0+.18,-o,.07); slab(m,F,-hw,hw,zf,zc,-o,.09); cornice(m,-hw,hw,y0+o+.09,zc,.14,.11); [(flutes(F,q*(hw-.10)-.075,q*(hw-.10)+.075,z0+.10,zf-.30,.073),carve(F,q*(hw-.10),zf-.15,'od_strap',.17,.075),carve(F,q*(hw-.12),(zf+zc)/2,'od_lion',.27,.095)) for q in(-1,1)]; carve(F,0,(zf+zc)/2,'od_band',min(1.,2*hw-.7),.093)
    glassy(m,F,R(-hw+.20,hw-.20,z0+.18,zf),.055,((0,0),(.010,.030),(.030,.030),(.045,-.012)),.05)
def wdoor_od(X,f,a,b,c,e,hand):
    m='p1_oakd'; joined(m,f,a,b,[(c,c+.18),(c+1.72,c+1.88),(e-.18,e)],.16,.05,line=None,prof=[(0,0)],edge=True); [mitred(m,f,a+.16,b-.16,p,q,.03,min(.10,(b-a)*.09)) for p,q in((c+.18,c+1.72),(c+1.88,e-.18))]
    u=b-.08 if hand>0 else a+.08; knob('p1_brassd',f,u,c+1.95,.05,.040); key('p1_brassd',f,u,c+2.13,.05); [box('p1_brassd',w-.011,w+.011,f(0,0,.03)[1],f(0,0,.068)[1],z,z+.30) for z in(c+.35,e-.68) for w in((a-.005) if hand>0 else (b+.005),)]
def feet_od(X,x,y): lathe('p1_oakd',[(0,0),(.075,0),(.100,.05),(.104,.12),(.085,.20),(.050,.25),(.070,.29),(.070,.33)],(x,y,0),8)
def chest_od(X,x0,x1,d): m='p1_oakd'; [feet_od(X,x,y) for x in(x0+.12,x1-.12) for y in(.13,d-.11)]; sweep(m,[(x,y,.32) for x,y in three(x0,x1,d)],[(0,-.03),(.03,-.02),(.035,.03),(0,.055)],caps=False); return .32
chest_od.han='ring'
X_ST['od'].update(leg=lambda X,x,y,z1,sx,sy:(box('p1_oakd',x-.07,x+.07,y-.07,y+.07,z1-.10,z1,skip='+z'),lathe('p1_oakd',[(0,0),(.060,0),(.084,.06),(.086,.13),(.050,.23),(.060,.27),(.046,.31),(.070,.42),(.050,.56),(.064,z1*.62),(.050,z1-.30),(.066,z1-.26),(.048,z1-.225),(.078,z1-.165),(.056,z1-.10)],(x,y,0),8)),feet=feet_od,glass=glass_od,door=wdoor_od,chest=chest_od,cedge=OG,prof=EM_,edge=[(-.05,-.105),(-.015,-.095),(0,-.060),(0,-.035),(-.010,-.025),(-.010,-.008),(-.018,0)],frieze=lambda X,f,x0,x1,z0,z1:([carve(f,u,(z0+z1)/2,'od_lion',.20,.012) for u in(x0+.09,x1-.09)],carve(f,(x0+x1)/2,(z0+z1)/2,'od_band',min(1.2,(x1-x0)*.6),.006)))
case_set('od','in the manner of the photographed pieces of B-59; the form is a guess')
# doors and windows of od
def face_od(sg,grille=False):
    """door of B-59: in the tall upper panel seven small fields fitted round an upright one, a plain sunk field at the lock, a mitred panel below; an engraved lock plate"""
    F=faceF(sg); m='p1_oakd'; rect(m,F,0,2.4,.05,6.5,turn=True); a,b=.30,2.10; [rect(m,F,a,b,p,q,.0015,off=_o()) for p,q in((.05,.58),(2.62,2.76),(3.24,3.40),(6.18,6.5))]; B0=[(0,0),(.010,.020),(.028,.020),(.040,.004)]; c=(a+b)/2
    for z0,z1 in((3.40,6.18),(.58,2.62)): ring(m,F,R(a,b,z0,z1),B0+[(.150,.016),(.158,.034),(.176,.034),(.186,.012)])
    rect(m,F,a+.186,b-.186,3.586,5.994,.012,turn=True); p0,p1,q0,q1=a+.186,b-.186,3.586,5.994; h=.20; C0,C1=4.02,5.56; t=.040
    ring(m,F,R(c-h-.075,c+h+.075,C0-.075,C1+.075),[(0,.010),(.010,.040),(.026,.040),(.034,.022),(.066,.026),(.075,.036)]); poly(m,F,R(c-h,c+h,C0,C1),.034,uvf=lambda u,v:(v/4+.2,u/2+.6)); ring(m,F,R(c-h,c+h,C0,C1),[(0,.036),(.012,.050),(.026,.050),(.036,.034)])
    bars=[(c-t,c+t,C1+.075,q1),(c-t,c+t,q0,C0-.075)]+[(u0,u1,z-t,z+t) for u0,u1 in((p0,c-h-.075),(c+h+.075,p1)) for z in(4.52,5.06)]
    for u0,u1,z0,z1 in bars: ring(m,F,R(u0-.012,u1+.012,z0-.012,z1+.012),[(0,.010),(.012,.030),(.024,.036)]); poly(m,F,R(u0+.012,u1-.012,z0+.012,z1-.012),.036)
    ring(m,F,R(a,b,2.76,3.24),[(0,0),(.012,.012),(.030,.012),(.040,-.0+.002)]); slats(F,m,a+.186,b-.186,.766,2.434,11,.050,.012,.040) if grille else mitred(m,F,a+.24,b-.24,.82,2.38,.010,.055)
    s=1 if sg<0 else -1; u=lockx(sg,.27); carve(F,u,3.03,'od_lock',.52,.016,flipu=sg<0,m='p1_od_lock'); knob('p1_silver',F,u+.02*s,3.03,.016,.052,10); knob('p1_silver',F,lockx(sg,.13),1.95,0.,.040,8); knob('p1_silver',F,lockx(sg,.14),4.62,0.,.026,6)
FACE['od']=face_od; EDGE['od']='p1_oakd'; doors_for('od'); entrance('od',lambda sg:face_od(sg,True))
def head_od(hw,Y,z1):
    """stepped pelmet of plush with braid and bullion, as round the top of the great bed"""
    c='p1_od_pl'; w=hw+.05; h=.42; L_=[(-w,z1-.62),(-w+h,z1-.62),(-w+h,z1-.50),(w-h,z1-.50),(w-h,z1-.62),(w,z1-.62)]; F=FR(Y+.012); cap(c,F,L_+[(w,z1),(-w,z1)],0.,1.)
    for (u,z),(v,_) in zip(L_[::2],L_[1::2]): [tape(n,[F(v,z+e,d),F(u,z+e,d)],(0,0,-1),h=t) for n,e,d,t in(('bull',.045,.006,.150),('gimp',.10,.007,None),('gimp',.21,.007,None))]
    for s in(-1,1): cap(c,SX(s*w,s),[(0,z1-.62),(Y+.012,z1-.62),(Y+.012,z1),(0,z1)],0.,1.); tape('bull',[(s*(w+.005),0,z1-.575),(s*(w+.005),Y+.015,z1-.575)][::s],(0,0,-1),h=.15)
curt_('od',lambda:wcurt('p1_od_pl','p1_oakd',head_od,trim='tie'))

# ================ do and ds: Modern Dutch. do: B-57 and C-70, light oak inlaid with green ash, after H1724; ds: B-63 and C-74, grey sycamore inlaid with rosewood and satinwood, after the photograph of B-63 (the woods are named by the maker)
O2.update(md_round=(760,452,862,554),md_fan=(870,452,972,554),do_chain=(8,770,383,850),ds_chain=(8,858,383,938),md_ring=(8,946,383,1006),md_ros=(392,770,552,930),md_inl=(392,936,476,1020),ds_fan=(480,940,552,1012))
REPS.update(p1_do_uph=(1.697/12,1.96/12),p1_do_cush=(2.9/12,2.6/12),p1_ds_uph=(1.5/12,1.7/12),p1_ds_cush=(.1,.1),p1_do_pl=(1.5,1.5),p1_ds_pl=(1.5,1.5),p1_ashb=(.25,1.),p1_rosbb=(.25,1.))
wood('p1_oak','p1_oak.jpg',.25,(.520,.308,.116),k='wood'); wood('p1_syc','p1_syc.jpg',.22,(.463,.430,.358),k='wood'); wood('p1_oakb','p1_oakb.jpg',.27,(.31,.186,.073),k='wood'); wood('p1_sycb','p1_sycb.jpg',.24,(.275,.250,.196),k='wood'); wood('p1_rosr','p1_rosr.jpg',.22,(.092,.024,.013),k='wood'); wood('p1_ashp','p1_ashp.jpg',.25,(.157,.169,.072),k='wood'); wood('p1_rosp','p1_rosp.jpg',.22,(.060,.015,.009),k='wood'); wood('p1_ash','p1_ash.jpg',.25,(.084,.099,.035),k='wood'); wood('p1_rosb','p1_rosb.jpg',.22,(.049,.014,.007),k='wood'); wood('p1_ashb','p1_ashb.jpg',.25,(.081,.101,.034),k='wood'); wood('p1_rosbb','p1_rosbb.jpg',.22,(.050,.013,.007),k='wood')
cl_('p1_do_uph','p1_do_seat.jpg',(.050,.050,.021),rough=.62,k='pile'); cl_('p1_do_cush','p1_do_cush.jpg',(.787,.729,.581),rough=.42); cl_('p1_ds_uph','p1_ds_seat.jpg',(.658,.626,.530),rough=.66); cl_('p1_ds_cush','p1_ds_cush.jpg',(.473,.460,.395),rough=.52); cl_('p1_do_pl','p1_do_velv.jpg',(.040,.058,.030),'p1_nap_n.png',.80,k='pile',two=True); cl_('p1_ds_pl','p1_ds_velv.jpg',(.061,.087,.098),'p1_nap_n.png',.80,k='pile',two=True)
satin('do',(.205,.225,.115)); satin('do2',(.024,.034,.018)); satin('ds',(.175,.215,.225)); satin('ds2',(.300,.350,.355))
mat('p1_bulb_do',(1,1,1),.8,emit=1.7,tex='p1_do_shade.jpg',two=True); mat('p1_bulb_ds',(1,1,1),.8,emit=1.7,tex='p1_ds_shade.jpg',two=True); mat('p1_md_inl',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.24,alpha=True,two=True,bakecol=(.70,.55,.30),web=dict(k='wood',cut=2.)); mat('p1_md_orn',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.32,alpha=True,two=True,bakecol=(.50,.36,.20),web=dict(k='wood',cut=2.))
S['do']=dict(w='p1_oak',line='p1_ebon',band='p1_ashb',met='p1_silver',han='ring',leg='flute',cloth='p1_do_uph',rep=1.,pipe='ff_gimp_green',marb='ff_marb',gimp='ff_gimp_green'); X_ST['do']={}
S['ds']=dict(w='p1_syc',line='ff_line',band='p1_rosbb',met='p1_silver',han='ring',leg='sq',cloth='p1_ds_uph',rep=1.,pipe='ff_gimp_cream',marb='ff_marb',gimp='ff_gimp_cream'); X_ST['ds']={}
MD=dict(do=dict(xb='p1_ash',dk='p1_ashp',ln='p1_ebon',cu='p1_do_cush',chain='do_chain',sh='p1_bulb_do',tr='p1_cord',gl=(1,.84,.58)),ds=dict(xb='p1_rosb',dk='p1_rosp',ln='p1_ebon',cu='p1_ds_cush',chain='ds_chain',sh='p1_bulb_ds',tr='p1_cordw',gl=(1,.84,.68)))
def xb(m,F,P,w=.05,d=.002,i0=0.,rep=1.,v=(0.,1.)):
    """cross banding let in along the inside of outline P, i0 from its edge and w wide, with a black string on either side. rep, v: feet along for one picture, and the part of its height that is used"""
    p=np.asarray(P,float); n=len(p); e=np.roll(p,-1,0)-p; e/=np.linalg.norm(e,axis=1,keepdims=True); N=np.c_[-e[:,1],e[:,0]]; A=np.roll(N,1,0); K=A+N; K/=np.linalg.norm(K,axis=1,keepdims=True); K/=np.clip((K*N).sum(1),.3,1)[:,None]
    for i in range(n): j=(i+1)%n; q=[p[i]+K[i]*i0,p[j]+K[j]*i0,p[j]+K[j]*(i0+w),p[i]+K[i]*(i0+w)]; quad(m,[F(float(x[0]),float(x[1]),d) for x in q],[(float((x-p[i])@e[i])/rep+i*.37,v[t]) for x,t in zip(q,(0,0,1,1))])
HB=dict(p1_oak='p1_oakb',p1_syc='p1_sycb')
def fac(m,F,P,up,o=None): o=o or _o(); add(m,[F(*p) for p in P],[tuple(range(len(P)))],[[((v if up else u)/4+o[0],(u if up else v)/2+o[1]) for u,v,_ in P]])      # one piece of veneer, its grain upright or level
def hip(m,F,a,b,c,e,d=0.,h=.020,s=0.):
    """field laid with four pieces of veneer that meet in a ridge, a little raised in the middle, the grain of each along its own edge. s: half the width of a narrow upright piece in the middle of a tall field"""
    u,v=(a+b)/2,(c+e)/2; k=min(b-a,e-c)/2; z=d+h; A,B,C_,D=(a,c,d),(b,c,d),(b,e,d),(a,e,d); w=HB.get(m,m)      # w: the same wood, its grain across the light
    if b-a>=e-c: L,R_=(a+k,v,z),(b-k,v,z); fac(w,F,[A,B,R_,L],0); fac(w,F,[C_,D,L,R_],0); fac(m,F,[B,C_,R_],1); fac(m,F,[D,A,L],1)
    else: q=[(u-s,c+k-s,z),(u+s,c+k-s,z),(u+s,e-k+s,z),(u-s,e-k+s,z)]; fac(w,F,[A,B]+([q[1],q[0]] if s else [q[0]]),0); fac(w,F,[C_,D]+([q[3],q[2]] if s else [q[2]]),0); fac(m,F,[B,C_,q[2],q[1]],1); fac(m,F,[D,A,q[0],q[3]],1); s and fac(w,F,q,0)
def matched(m,F,a,b,c,e,d,t=.0):
    """two leaves of veneer laid like an open book on either side of the middle; t: slope of the grain, for a chevron"""
    u=(a+b)/2; o=_o(); q=1/math.hypot(1,t)
    for s,P in((-1,R(a,u,c,e)),(1,R(u,b,c,e))): poly(m,F,P,d,uvf=lambda x,y,s=s:(((y+abs(x-u)*t)*q)/4+o[0],((abs(x-u)-y*t)*q)/2+o[1]))
# ---------------- chairs
def back_md(X,F,h,z0,z1):
    """back of the chairs of B-57: two stiles, a crest rail with a hollow top board shaped like a boat in light veneer, in its middle a dark square block with a round inlay, six thin slats down to a cross rail"""
    m=S[X]['w']; k=MD[X]; [brd(m,F,R(s*h-.050,s*h+.050,z0-.45,z1),-.045,.030,turn=True) for s in(-1,1)]; t=np.linspace(-1,1,11); w=h-.045; low=[(q*w,z1-.17-.19*(1-abs(q)**2.4)) for q in t]; brd(m,F,low+[(w,z1-.004),(0,z1+.010),(-w,z1-.004)],-.036,.026)
    bt=lambda s:[(s*.215,z1-.055),(s*.215,z1-.300)]+[(s*(.215+(w-.275)*q),z1-.300+.185*q**2.2) for q in(.35,.65,.85)]+[(s*(w-.055),z1-.075),(s*(w-.085),z1-.055)]
    for s in(-1,1): Q=bt(s) if s<0 else bt(s)[::-1]; Q=Q if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(Q,Q[1:]+Q[:1]))>0 else Q[::-1]; poly(m,F,Q,.0275,uvf=lambda u,v:(v/4+.3,u/2+.4)); ring(k['ln'],F,Q,[(0,.0282),(.006,.0282)])
    brd(k['dk'] if X=='do' else m,F,R(-.205,.205,z1-.400,z1-.030),-.040,.030,turn=True); X=='do' and sheet('p1_md_inl',F,-.105,.105,z1-.320,z1-.110,O2['md_round'],.0315); X=='ds' and [ring(k['ln'],F,R(-.205,.205,z1-.400,z1-.030),[(q,.0312),(q+.006,.0312)]) for q in(.030,.046)]      # the block of B-63 is as pale as the rest of the chair
    for j in range(6): u=(j-2.5)*.0735; brd(m,F,R(u-.0185,u+.0185,z0+.06,z1-.395),-.016,.014,back=True,turn=True)
    brd(m,F,R(-h+.045,h-.045,z0-.03,z0+.075),-.028,.024)
def seat_md(X,E,cy,zr=1.205): seat_l6(E,cy,zr,.165,.150,S[X]['cloth'],S[X]['cloth'],None,.120,S[X]['w'])
def leg_md(X,x,y,zr=1.205,k=.120): m=S[X]['w']; leg6(m,x,y,zr-k,.055,.036,MD[X]['ln']); box(m,x-.067,x+.067,y-.067,y+.067,zr-k-.03,zr-.004)
def chair_md(X):
    m=S[X]['w']; D=1.48; E=[(.545,.13),(.655,D-.12),(.640,D-.035),(.32,D-.010),(0,D),(-.32,D-.010),(-.640,D-.035),(-.655,D-.12),(-.545,.13)]; seat_md(X,E,.80); back_md(X,BP(.150,1.30,.085),.530,1.80,2.88)
    for s in(-1,1): leg_md(X,s*.592,D-.100); loft(m,[(s*.545,.045,0,.040,.042),(s*.538,.125,.60,.046,.052),(s*.532,.155,1.0,.052,.056),(s*.530,.150,1.40,.050,.044)])
def chairarm_md(X):
    """armchair of B-57: as the chairs and wider; the arms sweep forward and down to a rounded end over a post in an S-curve, a few thin slats under them"""
    m=S[X]['w']; D=1.72; E=[(.665,.14),(.790,D-.20),(.765,D-.05),(.40,D-.012),(0,D),(-.40,D-.012),(-.765,D-.05),(-.790,D-.20),(-.665,.14)]; seat_md(X,E,.92); back_md(X,BP(.170,1.30,.085),.645,1.82,2.92)
    for s in(-1,1):
        leg_md(X,s*.715,D-.125); loft(m,[(s*.660,.045,0,.043,.045),(s*.652,.140,.60,.050,.054),(s*.647,.175,1.0,.054,.058),(s*.645,.165,1.40,.052,.045)])
        A=crom([(s*.655,.085,2.44),(s*.672,.150,2.375),(s*.720,.340,2.215),(s*.775,.640,2.080),(s*.800,.980,2.010),(s*.805,1.300,1.975)],3); rail3(m,A,(.080,.095,.115,.125),(.090,.072,.066,.064)); tube(m,[(s*.805-.0625,1.318,1.968),(s*.805+.0625,1.318,1.968)],.040,8)
        loft(m,[(s*.720,1.600,1.16,.052,.050),(s*.742,1.590,1.40,.044,.046),(s*.775,1.500,1.62,.038,.044),(s*.797,1.375,1.82,.040,.050),(s*.805,1.300,1.95,.050,.058)])
        for y in(.62,.84,1.06): i=int(np.argmin(np.abs(np.array(A)[:,1]-y))); x,_,z=A[i]; loft(m,[(s*(.690+.085*(y-.14)/1.4),y,1.16,.012,.017),(float(x),y,float(z)-.02,.012,.017)])
        rail3(m,[(s*.675,.16,1.145),(s*.785,1.53,1.145)],.050,.105)
for X_,T_ in(('do','Titanic B-57, H1724'),('ds','Titanic B-63')):
    pc('chair_'+X_,1.5,1.52,2.90,src=T_,zc=1.55,far_=far_chair(X_,1.42,1.48,2.88))(lambda X=X_:chair_md(X)); pc('chairarm_'+X_,1.95,1.78,2.94,src=T_,zc=1.5,far_=far_chair(X_,1.72,1.72,2.9,True))(lambda X=X_:chairarm_md(X))
# ---------------- tables and their lamp
def lyre_md(X,x,y,z):
    """table lamp of B-57 and B-63: a wide round foot on three balls, a collar set with pearls, an open ring of the room's wood, in it a drop of bright metal; a silk shade with a plain domed top, a pleated band and a gathered frill, braid between them"""
    m='p1_silver'; k=MD[X]; c=(x,y,z); lathe(m,[(0,.022),(.168,.022),(.186,.034),(.186,.052),(.168,.062),(.150,.060),(.110,.078),(.078,.092),(.094,.108),(.094,.128),(.070,.150),(.052,.176),(.040,.196),(0,.200)],c,18); [ball(m,(x+.140*cos(a),y+.140*sin(a),z+.014),.019) for a in np.arange(3)*2.094+.5]; [ball(m,(x+.095*cos(a),y+.095*sin(a),z+.118),.012,n=3,m=5) for a in np.arange(12)*pi/6]
    for s in(-1,1): P=crom([(x+s*.012,y,z+.200),(x+s*.082,y,z+.232),(x+s*.138,y,z+.315),(x+s*.146,y,z+.415),(x+s*.118,y,z+.530),(x+s*.086,y,z+.625),(x+s*.092,y,z+.665)],3); rail3(S[X]['w'],P,(.026,.034,.034,.026),(.058,.052,.046,.040),up=(0,1,0)); knob(m,lambda u,v,d,s=s:(x+u,y-.022-d,z+v),s*.092,.668,0.,.020,7)
    lathe(m,[(.026,.700),(.026,.630),(.034,.625),(.034,.606),(.024,.600),(.020,.545),(.026,.505),(.046,.455),(.053,.415),(.045,.370),(.027,.345),(.030,.325),(.012,.310),(0,.306)],c,10); [ball(m,(x+.062*cos(a),y+.062*sin(a),z+q),.0085,n=3,m=4) for i,(a,q) in enumerate([(t*2.4,.38+.012*t) for t in range(10)])]
    PR=[(.052,1.052),(.120,1.030),(.180,.985),(.214,.918),(.214,.905),(.300,.792),(.300,.778),(.352,.700),(.398,.620)] if X=='do' else [(.052,1.062),(.115,1.046),(.170,.992),(.212,.930),(.200,.924),(.296,.806),(.284,.800),(.345,.705),(.402,.612)]; V_=[1.,.90,.77,.645,.60,.365,.32,.16,.0]; n=36; G=[]; U=[]; fl=(.030,.055) if X=='do' else (.010,.026)      # B-63: three smooth skirts one over the other
    for i in range(n+1): a=2*pi*i/n; G.append([(x+cos(a)*r*(1+(.0 if j<7 else fl[j-7])*sin(a*9+j)),y+sin(a)*r*(1+(.0 if j<7 else fl[j-7])*sin(a*9+j)),z+q+(.016*sin(a*9+1.1) if j==8 else 0.)) for j,(r,q) in enumerate(PR)]); U.append([(i/n*3,v) for v in V_])
    grid(k['sh'],G,U); [tube(k['tr'],[(x+cos(a)*r,y+sin(a)*r,z+q) for a in np.linspace(0,2*pi,25)],.009,3,cap=False) for r,q in(((.217,.911),(.303,.785)) if X=='do' else ((.213,.930),(.297,.806),(.403,.612)))]; lathe(m,[(.058,1.048),(.040,1.066),(.014,1.074),(.022,1.096),(.014,1.116),(0,1.122)],c,8); lathe('p1_bulb',[(0,.70),(.045,.75),(.055,.83),(0,.92)],c,6)
    tube('p1_cordw',crom([(x-.02,y-.02,z+.36),(x-.08,y-.10,z+.24),(x-.12,y-.20,z+.024),(x-.30,y-.42,z+.012)],3),.009,3)
LYM=lambda X,x,y,z:(x,y,z+.80,42.,MD[X]['gl'],.12)
def tab_do(X,w,d,z):
    """table of B-57: thin top with a band of green ash set in from the edge, a frieze between corner blocks, stout round fluted legs with a ringed neck, at either end three upright slats down to a low rail"""
    m=S[X]['w']; k=MD[X]; top(m,R(-w/2,w/2,0,d),z,[(-.055,-.084),(-.014,-.078),(0,-.064),(0,-.014),(-.012,0)],True); xb(k['xb'],TP(z),R(-w/2,w/2,0,d),.055,.0012,.135); zb=z-.084; zf=zb-.235; lx=w/2-.155; Y=(.155,d-.155); h=.088; zn=zf-.045
    for x in(-lx,lx):
        for y in Y: box(m,x-h,x+h,y-h,y+h,zn,zb,skip='+z'); lathe(m,[(.055,zn),(.080,zn-.022),(.080,zn-.040),(.062,zn-.052),(.080,zn-.066),(.080,zn-.084),(.062,zn-.096),(.076,zn-.112),(.072,zn-.135)],(x,y,0),12); lathe(m,[(.072,zn-.135),(.052,.115)],(x,y,0),20,mod=reeds(10,.86)); lathe(m,[(0,0),(.040,0),(.056,.030),(.058,.075),(.050,.115)],(x,y,0),10)
        s=1 if x>0 else -1; box(m,x-.034,x+.034,Y[0]+.05,Y[1]-.05,.46,.56); [box(m,x-.018,x+.018,y-.036,y+.036,.56,zf,skip='-z,+z') for y in d/2+np.arange(-1,2)*min(.145,(d-.55)/4)]
    for F,a,b in((FR(Y[1]+h-.022),-lx+h,lx-h),(BK(Y[0]-h+.022),-lx+h,lx-h),(SX(lx+h-.022,1),Y[0]+h,Y[1]-h),(SX(-lx-h+.022,-1),Y[0]+h,Y[1]-h)): rect(m,F,a,b,zf,zb); ring(m,F,R(a,b,zf+.055,zb-.012),[(0,0),(.008,.010),(.020,.010),(.028,.0)]); quad(m,[F(a,zf,.0),F(b,zf,.0),F(b,zf,-.06),F(a,zf,-.06)][::-1],[(0,0),(1,0),(1,.05),(0,.05)]); slab(m,F,a,b,zf-.004,zf+.040,-.02,.014)
def tab_ds(X,w,d,z,cut=.46):
    """table of B-63: eight-sided dark-edged top, a frieze that follows it with small shaped brackets, square legs under the cut corners, a shelf low between them"""
    m=S[X]['w']; k=MD[X]; O=lambda q:oct_(-w/2+q,w/2-q,q,d-q,cut-.414*q); top(m,O(0.),z,[(-.055,-.080),(-.014,-.074),(0,-.060),(0,-.014),(-.012,0)],True); q8=O(.036); c8=(0.,d/2); ring(k['ln'],TP(z),q8,[(-.006,.0010),(.002,.0010)])
    for i in range(8): a,b=q8[i],q8[(i+1)%8]; g=math.atan2(b[1]-a[1],b[0]-a[0]); poly('p1_rosp' if i%2 else 'p1_rosr',TP(z),[a,b,c8],.0012,uvf=lambda u,v,g=g,i=i:((u*cos(g)+v*sin(g))/2+.13*i,(v*cos(g)-u*sin(g))/2+.31*i))      # dark veneer in eight pieces round the middle, a pale edge
    zb=z-.080; zf=zb-.225; P=O(.085); sweep(m,[(x,y,0) for x,y in P],[(-.04,zf),(0,zf),(0,zb)],True,caps=False); sweep(k['dk'],[(x,y,0) for x,y in P],[(0,zf+.014),(.0015,zf+.014),(.0015,zf+.034),(0,zf+.034)],True,caps=False)
    L_=[]
    for sx,cy_ in((1,d),(1,0),(-1,0),(-1,d)):
        s=1 if cy_>0 else -1; x,y=sx*(w/2-.085-(cut-.035)/2-.05),(cy_-s*(.085+(cut-.035)/2+.05)); L_.append((x,y)); n=np.array((sx,s))/2**.5; t=np.array((-n[1],n[0])); G=lambda a,b,q,x=x,y=y,n=n,t=t:(x+t[0]*a+n[0]*b,y+t[1]*a+n[1]*b,q)
        for a,b in((1,0),(0,1),(-1,0),(0,-1)): e=(-b,a); grid(m,[[G(q*(a+j*e[0]),q*(b+j*e[1]),zz) for j in(-1,1)] for zz,q in((zb,.062),(0,.046))],[[(zz/4,.3*a+.06*j) for j in(-1,1)] for zz in(zb,0)],flip=True)
        F=lambda u,v,e,G=G:G(-u,.040+e,v)
        for q in(-1,1): Q=[(q*.055,zf),(q*.055,zf-.16),(q*.085,zf-.10),(q*.115,zf-.085),(q*.135,zf-.040),(q*.180,zf-.030),(q*.185,zf)]; Q=Q if q<0 else Q[::-1]; brd(m,F,Q[::-1] if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(Q,Q[1:]+Q[:1]))<0 else Q,-.014,.014)
    e=.045; S_=[(a-.0,b) for a,b in oct_(-w/2+.27,w/2-.27,.27,d-.27,cut*.78)]; top(m,S_,.62,[(-.01,-.050),(0,-.044),(0,-.008),(-.008,0)],True); add(m,[(x,y,.57) for x,y in S_[::-1]],[tuple(range(len(S_)))],[[(x/4,y/2) for x,y in S_[::-1]]])
MDT=dict(do=tab_do,ds=tab_ds)
for X_,n_,w_,d_,z_,lx,ly,s_ in(('do','taboval',1.75,1.42,2.45,.42,.72,'Titanic B-57, H1724'),('do','tabside',1.28,1.25,2.40,.05,.62,'the table of B-57, H1724, made smaller: a guess'),('do','tabround',2.4,2.1,2.45,.30,1.0,'the table of B-57, H1724, made larger: a guess'),('ds','taboval',1.66,1.54,2.36,.05,.80,'Titanic B-63'),('ds','tabside',1.28,1.25,2.36,.0,.62,'the table of B-63 made smaller: a guess'),('ds','tabround',2.35,2.2,2.36,.25,1.05,'Titanic B-63')):
    pc(n_+'_'+X_,w_+.02,d_+.02,z_,light=[LYM(X_,lx,ly,z_)],src=s_,zc=1.6,far_=far_tab(X_,R(-w_/2,w_/2,0,d_) if X_=='do' else oct_(-w_/2,w_/2,0,d_,.40),z_,.2,[(a*(w_/2-.2),y) for a in(-1,1) for y in(.2,d_-.2)]))(lambda X=X_,w=w_,d=d_,z=z_,a=lx,b=ly,n=n_:(MDT[X](X,w,d,z,**({} if X=='do' else dict(cut=.34 if n=='tabside' else .44 if n=='taboval' else .60))),lyre_md(X,a,b,z)))
# ---------------- beds
def urn2(m,x,y,z,k=1.,n=10): lathe(m,[(.060*k,0),(.060*k,.014*k),(.024*k,.032*k),(.020*k,.058*k),(.048*k,.080*k),(.076*k,.122*k),(.084*k,.172*k),(.094*k,.178*k),(.094*k,.196*k),(.070*k,.206*k),(.046*k,.224*k),(.016*k,.234*k),(.024*k,.250*k),(0,.268*k)],(x,y,z),n)
def frill(m,P,D,h=.12,fold=.21,amp=.026,seed=3):
    """gathered edge of an eiderdown: along the points P, reaching out along D"""
    P=np.asarray(P,float); s=cum(P); L=s[-1]; n=max(4,round(L/fold)*3); t=np.linspace(0,L,n+1); D=np.broadcast_to(np.asarray(D,float),P.shape); D=D/np.linalg.norm(D,axis=1,keepdims=True); q=lambda A:np.stack([np.interp(t,s,A[:,i]) for i in range(3)],1); p,d=q(P),q(D); T=np.gradient(p,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); N=np.cross(T,d); w=np.sin(2*pi*t/fold+.9*np.sin(t*2.3+seed)); r=np.random.default_rng(seed).normal(size=n+1)*.008
    grid(m,[[tuple(a+b*.0),tuple(a+b*(h*.55+e)+c*(f*amp*.8+.010)),tuple(a+b*(h+e)+c*f*amp)] for a,b,c,f,e in zip(p,d,N,w,r)],[[(u,v) for v in(0,.05,.1)] for u in t])
def bar_do(m,x,y,z0,z1):      # slender turned bar with knops near its ends and in the middle
    h=z1-z0; lathe(m,[(.016,0),(.016,.03),(.029,.055),(.016,.080),(.013,.11),(.013,h*.52),(.027,h*.52+.03),(.020,h*.52+.055),(.030,h*.52+.09),(.013,h*.52+.12),(.013,h-.10),(.028,h-.065),(.016,h-.035),(.016,h)],(x,y,z0),6)
def end_do(x,A,B,z1,foot):
    """end of the white bedstead of B-57: square posts with dark plates and urns. The foot: a moulded rail, a band of two long panels with a dark boss between them, a row of small openings, three groups of slender turned bars with flat ones between, two rails below"""
    m='p1_enam'; g='p1_brassd'
    for y in(A,B): post6(m,x,y,z1,.060,.105); box(g,x-.086,x+.086,y-.086,y+.086,z1,z1+.018,skip='-z'); urn2(g,x,y,z1+.016,1.02)
    a,b=A+.07,B-.07; W=b-a; zt=z1-.13; rail6(m,x,a,b,zt); rail6(m,x,a,b,.92,.80); rail6(m,x,a,b,.58,.80); u0,u1=a+.075,b-.075; [box(m,x-.020,x+.020,y-.020,y+.020,.58,zt-.03,skip='-z,+z') for y in(u0,u1)]; [dot6(g,SX(x+q*.020,q),y,z,.017) for q in(-1,1)[0 if foot else 1:] for y in(u0,u1) for z in((zt-.36 if foot else 2.0),.92)]
    if foot:
        c=(u0+u1)/2; zc=zt-.135; z2=zc-.090; z3=z2-.110; [box(m,x-.017,x+.017,u0,u1,z-.017,z+.017,skip='-y,+y') for z in(z2,z3)]; [box(m,x-.017,x+.017,y-.024,y+.024,z3,z2,skip='-z,+z') for y in np.linspace(u0,u1,7)[1:-1]]
        for p,q in((u0+.035,c-.085),(c+.085,u1-.035)): box(m,x-.011,x+.011,p,q,zc-.050,zc+.050); [ring(g,SX(x+s*.011,s),R(p,q,zc-.050,zc+.050),[(0,.0),(0,.006),(.013,.006),(.016,.0)]) for s in(-1,1)]
        [knob(g,SX(x+s*.004,s),c,zc,0.,.040,10) for s in(-1,1)]; t=np.linspace(u0,u1,4)
        for i,(p,q) in enumerate(zip(t,t[1:])):
            k=(q-p)/2; mid=(p+q)/2; [bar_do(m,x,mid+j*.072,.945,z3-.015) for j in(-1,0,1)]; [box(m,x-.010,x+.010,y-.020,y+.020,.94,z3-.015,skip='-z,+z') for y in((mid-k*.72,)*(i>0)+(mid+k*.72,)*(i<2))]; [box(m,x-.010,x+.010,y-.020,y+.020,.60,.90,skip='-z,+z') for y in(mid-k*.4,mid+k*.4)]
    else:
        z2=2.72; z3=2.30; [box(m,x-.016,x+.016,u0,u1,z-.018,z+.018,skip='-y,+y') for z in(z2,z3)]; n=round((u1-u0)/.135); [box(m,x-.010,x+.010,y-.014,y+.014,z3,z2,skip='-z,+z') if j%4==0 else lathe(m,[(.012,0),(.024,.04),(.012,.08),(.014,.21),(.024,.34),(.012,.42)],(x,y,z3),6) for j,y in enumerate(np.linspace(u0,u1,n+1)[1:-1])]; [box(m,x-.010,x+.010,y-.020,y+.020,.94,z3-.015,skip='-z,+z') for y in np.linspace(u0,u1,7)[1:-1]]
def side_md(X,x0,zl,B,k=1.98):
    """board on the open side of the bed, from the head over a third of its length, its end cut off in a curve; a pale line let in"""
    m=S[X]['w']; G=FR(B); O=[(x0+.05,1.50),(x0+k,1.50),(x0+k,1.66)]+[tuple(q) for q in crom([(x0+k,1.68),(x0+k-.08,1.86),(x0+k-.26,2.06),(x0+k-.52,2.21),(x0+k-.85,2.30),(x0+.60,2.36),(x0+.05,zl)],2)]; brd(m,G,O,-.035,.030); q=[(x0+.13,1.58),(x0+k-.09,1.58),(x0+k-.09,1.68),(x0+k-.17,1.85),(x0+k-.34,2.00),(x0+k-.56,2.125),(x0+k-.86,2.215),(x0+.60,2.275),(x0+.13,2.32)]; ring('ff_line',G,q,[(0,.0312),(.012,.0312)]); ring(MD[X]['ln'],G,q,[(.016,.0312),(.021,.0312)])
def bed_do(W=3.1,L=6.6):
    m='p1_oak'; x0,x1=-L/2+.13,L/2-.13; A,B=.125,W-.125; end_do(x0,A,B,3.16,False); end_do(x1,A,B,3.00,True); box(m,x0+.03,x1-.03,A-.045,A+.03,1.05,2.18); inlay('ff_line',FR(A+.03),R(x0+.14,x1-.12,1.75,2.10),.0015,.010); box('p1_enam',x0+.03,x1-.03,B-.13,B-.08,1.12,1.50); side_md('do',x0,2.44,B)
    bedclothes(x0+.03,x1-.06,W,'p1_satn_do','p1_down_do2',False,zt=2.16,vz=1.545,A=.17,B=B-.045,back=W<3.6,val=lambda p,q,z:pleats('p1_satn_do',p,q,z,.17,.25,5,.105),fr='p1_down_do2')
def end_ds(x,A,B,z1,foot):
    """end of the sycamore bed of B-63: square posts, a broad flat top rail, three panels between thin uprights, a deep rail below, all with fine dark lines"""
    m='p1_syc'; k=.075; [(loft(m,[(x,y,0,k-.012,k-.012),(x,y,.10,k,k),(x,y,z1-.02,k,k),(x,y,z1,k-.010,k-.010)]),rect(m,TP(z1),x-k+.01,x+k-.01,y-k+.01,y+k-.01)) for y in(A,B)]; a,b=A+k,B-k; zt=z1-.10; z2=zt-.30; z3=1.02; z4=.74
    for q in(-1,1):
        F=SX(x+q*.028,q); f=lambda P,F=F:P
        rect(m,F,a,b,z2,zt); rect(m,F,a,b,z4,z3); [ring('p1_ebon',F,R(a+.03,b-.03,*z),[(0,.0012),(.008,.0012)]) for z in((z2+.045,zt-.045),(z4+.045,z3-.045))]; t=np.linspace(a,b,4); [rect(m,F,y-.024,y+.024,z3,z2,turn=True) for y in t[1:-1]]
        for i,(p,r) in enumerate(zip(t,t[1:])): p,r=p+(.024 if i else 0),r-(.024 if i<2 else 0); ring(m,F,R(p,r,z3,z2),[(0,0),(.010,.008),(.020,.006),(.026,-.014)]); rect('p1_sycb',F,p+.026,r-.026,z3+.026,z2-.026,-.014,turn=True,off=_o()); ring('p1_ebon',F,R(p,r,z3,z2),[(.040,-.0128),(.048,-.0128)])
    rect(m,TP(zt),x-.034,x+.034,a,b); [sweep(m,[(x+q*.028,(a,b)[q<0],0),(x+q*.028,(b,a)[q<0],0)],[(0,zt-.030),(.010,zt-.022),(.010,zt),(-.028,zt)],caps=False) for q in(-1,1)]; rect(m,lambda u,v,d:(u,v,z4-d),x-.028,x+.028,a,b)
def bed_ds(W=3.1,L=6.6):
    m='p1_syc'; x0,x1=-L/2+.10,L/2-.10; A,B=.09,W-.09; end_ds(x0,A,B,3.12,False); end_ds(x1,A,B,2.70,True); F=FR(B+.035); a,b=x0+.075,x1-.075
    box(m,a,b,A-.05,A+.03,1.05,2.20); box(m,a,b,B-.045,B+.035,1.14,1.56); [sweep(m,[(b,B+.035,0),(a,B+.035,0)],P,caps=False) for P in([(0,1.14),(.018,1.145),(.024,1.175),(.012,1.20),(0,1.205)],[(0,1.49),(.012,1.50),(.018,1.535),(.010,1.56),(0,1.56)])]; [rect('p1_ebon',F,a,b,z,z+.009,.0012) for z in(1.262,1.292,1.442)]
    for x,s in((a,1),(b,-1)):      # the big curved brackets under the rail, a small step in each
        Q=[(x,1.14),(x,.36),(x+s*.035,.36)]+[(x+s*(.035+.93*(1-cos(t))),.42+.60*sin(t)) for t in np.linspace(.10,pi/2-.06,9)]+[(x+s*.985,1.06),(x+s*1.05,1.06),(x+s*1.05,1.14)]; brd(m,FR(B),Q if s>0 else Q[::-1],-.030,.030)
    side_md('ds',x0,2.46,B+.005); knob('p1_silver',F,x0+1.55,1.37,0.,.045,10)
    bedclothes(x0+.03,x1-.06,W,'p1_satn_ds','p1_down_ds2',False,zt=2.17,vz=1.20,A=A-.03,B=B-.160,back=W<3.6,yf=B-.035,fold=.80,amp=.165,vb=.11,fr='p1_down_ds2')
for X_,f_,h_,t_ in(('do',bed_do,3.5,'Titanic B-57, H1724'),('ds',bed_ds,3.2,'Titanic B-63')):
    for n_,w_ in(('bed_',3.1),('bed4_',4.1)): pc(n_+X_,6.6,w_,h_,body=[(-3.3,3.3,0,w_-.05,0,3.0)],src=t_,zc=1.8,far_=(lambda w_,X:lambda:(far_bed(X,w_,6.6,3.0,2.8 if X=='do' else 2.6,w='p1_enam' if X=='do' else 'p1_syc',val='p1_satn_'+X,sp='ff_linen',quil='p1_down_'+X+'2',zt=2.2)(),0))(w_,X_))(lambda w_=w_,f=f_:f(w_))
# ---------------- day beds. Of the one in B-57 only the cushion is seen, of the one in B-63 the seat with its rounded end
def foot_md(X):
    def f(a,b,D,zb):
        m=S[X]['w']; [(box(m,x-.075,x+.075,y-.075,y+.075,.50,zb+.02,skip='-z'),leg6(m,x,y,.50,.062,.042,MD[X]['ln'])) for x in(a+.20,-.02,b-.11) for y in((D-.10,.12) if x!=-.02 else(D-.10,))]; sweep(m,[(b+.005,.02,zb),(b+.005,D,zb),(a+.12,D,zb)],[(-.05,-.155),(.0,-.150),(.0,-.015),(-.018,.004),(-.06,.004)]); [ring(MD[X]['ln'],F,P,[(0,.0012),(.008,.0012)]) for F,P in((FR(D),R(a+.32,b-.16,zb-.125,zb-.035)),(SX(b+.005,1),R(.22,D-.22,zb-.125,zb-.035)))]
    return f
def chaise_md(X,pipe):
    """couch of the Modern Dutch room on Olympic, fitted by the same firm (H1586): across one end a high back, rolled over at the top, from it an arm along either side that ends in a small carved scroll, a deep seat that runs on to the open end; covered all over"""
    c=f'p1_{X}_uph'; w=S[X]['w']; a,b=-2.97,2.97; D=2.24; zs=1.42; zb=.66; foot_md(X)(a,b,D,zb); box('p1_dark',a+.10,b-.04,.08,D-.08,zb-.02,zb+.02,skip='+z')
    cap(c,FR(D-.03),R(a+.10,b-.01,zb,zs+.04),0.,1.); cap(c,SX(b-.01,1),R(.05,D-.03,zb,zs+.04),0.,1.); rect(c,BK(.0),a+.05,b-.02,zb,1.6,uv=(0,6,0,1))
    for P in([(b-.01,D-.022,zb+.044),(a+.10,D-.022,zb+.044)],[(b-.004,.06,zb+.044),(b-.004,D-.03,zb+.044)]): tape('gimp',P,(0,0,-1))
    cush(c,a+.62,b,.05,D-.01,zs,1.53,.075,10,5,1.,(0,0),pipe,.013,.05,'fl',bul=.03)
    sec=[(-2.20,1.44),(-2.235,1.80),(-2.30,2.16),(-2.38,2.48),(-2.46,2.72),(-2.55,2.87),(-2.67,2.945),(-2.80,2.925),(-2.90,2.83),(-2.935,2.70),(-2.90,2.56),(-2.86,2.40),(-2.86,1.4),(-2.90,zb)]; ext(c,sec,.0,D,6,1.,'y',(0,0),up=True); E=[tuple(p) for p in crom(sec,2)]+[(-2.20,zb)]; cap(c,FR(D),E[::-1],0.,1.); cap(c,BK(0.),E,0.,1.); tube(pipe,[(x,D+.004,z) for x,z in E[:-1]],.013,4,cap=False)
    x1=.10; bk=[(.33,1.46),(.335,1.70),(.325,1.88),(.285,2.01),(.205,2.075),(.115,2.07),(.045,2.0),(.02,1.90),(.03,1.80),(.045,1.70),(.045,1.40)]; cy,cz=.172,1.925
    for q in(0,1):      # the arm along the wall, the arm along the room
        Q=[(D-y,z) for y,z in bk[::-1]] if q else bk; ext(c,Q if not q else Q[:0]+Q,-2.30,x1,5,1.,k=lambda t:(1.,.05*(1-t)**2),up=True); E=[(y,z) for y,z in Q]+([(D-.33,1.40)] if q else [(.045,1.40)][:0]); cap(c,SX(x1,1),E[::-1],0.,1.,pipe=pipe,pr=.012)
        y=D-cy if q else cy; F=SX(x1,1); O=oval(.112,.112,14,y,cz); poly(w,F,O,.018); ring(w,F,O,[(0,-.01),(0,.026),(.012,.034),(.026,.026),(.034,.012)]); ring(w,F,oval(.058,.058,10,y,cz),[(0,.014),(.010,.026),(.022,.026),(.032,.014)]); knob(w,F,y,cz,.016,.018,7)
    plump(f'p1_{X}_cush',None,1.50,1.48,.93,(1.55,.52,1.62),13,-5,3,seed=4,fr=('gimp',.045))
def far_chaise(c,cu): return lambda:fbox((c,-2.9,2.96,.03,2.22,.45,1.56),(c,-2.93,-2.28,0,2.24,.45,2.93),(c,-2.3,.10,.02,.33,1.5,2.06),(c,-2.3,.10,1.91,2.23,1.5,2.06),(cu,.85,2.25,.12,.6,1.6,2.95))
for X_,q_ in(('do','ff_gimp_green'),('ds','ff_gimp_cream')): pc('sofa_'+X_,6.,2.3,2.95,src=("Olympic's Modern Dutch room by the same firm, H1586; cushion after Titanic B-57, H1724" if X_=='do' else "Olympic's Modern Dutch room by the same firm, H1586; seat cloth and cushion after Titanic B-63"),zc=1.4,far_=far_chaise(f'p1_{X_}_uph',f'p1_{X_}_cush'))(lambda X=X_,q=q_:chaise_md(X,q))
# ---------------- lights on wall and ceiling
def lathx(m,x,y,z,prof,n=10): grid(m,[[(x+q,y+cos(a)*r,z+sin(a)*r) for r,q in prof] for a in np.linspace(0,2*pi,n+1)],[[(0,0)]*len(prof)]*(n+1),flip=True)      # turned about a level line along x
def wl_md(X):
    """light over the bed and on the wall in B-57 and B-63 (H1724), seen closer in Olympic's room by the same firm (H1586): a round plate with four small horns, two flat arms set with little flowers that spread like a V, at their ends a beaded stem; the shade hangs in hoops with ball ends and is of silk like that of the table lamp: a plain cap, a pleated band, a gathered frill"""
    m='p1_silver'; k=MD[X]; F=FR(0.); zc=.17
    grid(m,[[F(cos(a)*r,zc+sin(a)*r,d) for r,d in((.200,0),(.200,.022),(.186,.036),(.168,.036),(.160,.026),(.0,.026))] for a in np.linspace(0,2*pi,21)],[[(0,0)]*6]*21); [patera(m,F,cos(a)*.082,zc+sin(a)*.082,.042,.026,h=.014) for a in np.arange(4)*pi/2]
    for q in(-1,1):
        tube(m,[(q*.16,.018,zc+.12),(q*.205,.022,zc+.175),(q*.215,.024,zc+.225),(q*.255,.026,zc+.245)],[.020,.018,.015,.010],5); tube(m,[(q*.15,.018,zc-.13),(q*.21,.022,zc-.165),(q*.27,.024,zc-.13),(q*.335,.026,zc-.115)],[.022,.020,.016,.008],5)
        p0,p1=np.array((q*.10,.02)),np.array((q*.54,.43)); L=float(np.hypot(*(p1-p0))); t=(p1-p0)/L; n=np.array((t[1],-t[0]))*q; at=lambda a,b,z:(p0[0]+t[0]*a+n[0]*b,p0[1]+t[1]*a+n[1]*b,z); U=np.linspace(0,L-.03,7); top_=[zc+.066+.060*(1-u/L)**3 for u in U]; h=.013
        for b,fl in((h,q<0),(-h,q>0)): grid(m,[[at(u,b,zc-.066),at(u,b,z)] for u,z in zip(U,top_)],[[(0,0),(0,0)]]*7,flip=fl)
        grid(m,[[at(u,-h,z),at(u,h,z)] for u,z in zip(U,top_)],[[(0,0),(0,0)]]*7,flip=q>0); grid(m,[[at(u,-h,zc-.066),at(u,h,zc-.066)] for u in(0,L-.03)],[[(0,0),(0,0)]]*2,flip=q<0); G_=lambda u,v,d,at=at,L=L,q=q:at(L-u if q>0 else u,-(h+d),v); [patera(m,G_,(L-a if q>0 else a),zc,.030,.0,h=.010) for a in(.24,.36,.48)]
        x,y=q*.54,.43; c=(x,y,0.); lathe(m,[(.0,.548),(.012,.540),(.020,.520),(.010,.500),(.022,.486),(.044,.476),(.047,.45),(.047,.10),(.054,.085),(.054,.055),(.040,.035)],c,10); [ball(m,(x,y+.046,z),.012,n=3,m=5) for z in(.15,.22,.29,.36,.43)]
        for g in(-1,1): tube(m,[(x+g*.045,y,.36),(x+g*.075,y,.39),(x+g*.090,y,.44),(x+g*.070,y,.465)],[.016,.016,.014,.010],4)
        for a in np.arange(4)*pi/2+pi/4: tube(m,[(x+cos(a)*r,y+sin(a)*r,z) for r,z in((.045,.075),(.110,.060),(.155,.005),(.172,-.065),(.170,-.120))],.0105,4); ball(m,(x+cos(a)*.170,y+sin(a)*.170,-.124),.019,n=3,m=5)
        PR=[(.030,.030),(.090,.014),(.134,-.034),(.150,-.108),(.153,-.118),(.246,-.226),(.248,-.236),(.302,-.322),(.352,-.415)]; V_=[1.,.90,.77,.645,.60,.365,.32,.16,.0]; N=30; fl=(.030,.060)
        G=[[(x+cos(a)*r*(1+(.0 if j<7 else fl[j-7])*sin(a*8+j)),y+sin(a)*r*(1+(.0 if j<7 else fl[j-7])*sin(a*8+j)),z+(.018*sin(a*8+1.1) if j==8 else 0.)) for j,(r,z) in enumerate(PR)] for a in np.linspace(0,2*pi,N+1)]; grid(k['sh'],G,[[(i/N*2,v) for v in V_] for i in range(N+1)]); [tube(k['tr'],[(x+cos(a)*r,y+sin(a)*r,z) for a in np.linspace(0,2*pi,19)],.007,3,cap=False) for r,z in((.155,-.112),(.249,-.231))]; lathe('p1_bulb',[(0,-.05),(.045,-.12),(.052,-.20),(0,-.27)],c,6)
for X_ in('do','ds'):
    for n_ in('wl_','bl_'): pc(n_+X_,1.80,.80,.98,body=(),light=[(q*.54,.43,-.20,30,(1,.86,.66),.07) for q in(-1,1)],src="Titanic B-57, H1724, and B-63; details after Olympic's room by the same firm, H1586",zc=0.)(lambda X=X_:wl_md(X))
def lamp_md():
    """bowl of white glass in a gilt rim: a row of leaves, a hollow, beads; a small knob below. It hangs from the raised field of the ceiling, .42 ft under the deck above"""
    b=-.42; m='ff_ormolu'; lathe(m,[(0,b),(.560,b),(.610,b-.012),(.635,b-.040),(.628,b-.062),(.600,b-.074),(.590,b-.100),(.548,b-.135),(.520,b-.150),(.520,b-.172),(.492,b-.182),(.470,b-.165)],(0,0,0),32); [grid(m,[[(cos(a+q)*r,sin(a+q)*r,b+h) for q,r,h in((-.055,.612,-.018),(0,.668,-.040),(.055,.612,-.018))],[(cos(a+q)*r,sin(a+q)*r,b+h) for q,r,h in((-.055,.600,-.072),(0,.628,-.084),(.055,.600,-.072))]],[[(0,0)]*3]*2) for a in np.arange(36)*pi/18]; [ball(m,(cos(a)*.516,sin(a)*.516,b-.163),.016,n=3,m=5) for a in np.arange(40)*pi/20]
    PR=[(.470,b-.160),(.478,b-.280),(.462,b-.430),(.415,b-.580),(.335,b-.700),(.215,b-.785),(.060,b-.822),(0,b-.824)]; lathe('p1_bulb_opal',PR,(0,0,0),28); lathe(m,[(0,b-.815),(.058,b-.822),(.050,b-.842),(.022,b-.850),(.036,b-.878),(.024,b-.905),(0,b-.915)],(0,0,0),9)
for X_ in('do','ds'): pc('lamp_'+X_,1.36,1.36,0,body=(),light=[(0,0,-.98,390,(1,.87,.70),.30)],src='Titanic B-57, H1724, and B-63',ceiling=True,far_=lambda:lathe('p1_bulb_opal',[(.62,-.44),(.47,-.62),(.40,-1.0),(0,-1.24)],(0,0,0),8))(lamp_md)
# ---------------- case furniture. Only the marble top of the washstand of B-57 is seen, at the edge of the plate
def glass_md(X,y0,hw,z0,z1):
    """looking-glass in a flat frame with a cross band, a top board shaped like the crest of the chairs; it stands a little off the wall, clear of the cap of the wainscot"""
    m=S[X]['w']; k=MD[X]; o=.105; F=FR(y0+o); zf=z1-.36; w=.19; [slab(m,F,q*(hw-w/2)-w/2,q*(hw-w/2)+w/2,z0,z1-.06,-o,.05,sc=(4,2),turn=True) for q in(-1,1)]; slab(m,F,-hw+w,hw-w,z0,z0+.16,-o,.05); P=[(-hw+w,zf),(hw-w,zf),(hw-w,z1-.02),(0,z1+.02),(-hw+w,z1-.02)]; brd(m,F,P,-o,.055); box(m,-hw-.03,hw+.03,y0,y0+o+.085,z1-.045,z1,skip='-y') if 0 else [box(m,q*(hw-w/2)-w/2-.02,q*(hw-w/2)+w/2+.02,y0,y0+o+.075,z1-.06,z1-.02) for q in(-1,1)]
    glassy(m,F,R(-hw+w,hw-w,z0+.16,zf),.035,((0,0),(.010,.026),(.026,.026),(.040,-.010)),.05); [xb(k['xb'],F,R(q*(hw-w/2)-.055,q*(hw-w/2)+.055,z0+.06,zf+.16),.030,.0512) for q in(-1,1)]; brd(k['dk'],F,R(-.16,.16,zf+.015,z1+.012),0,.062,turn=True,back=False); sheet('p1_md_inl',F,-.10,.10,(zf+z1)/2-.09,(zf+z1)/2+.11,O2['md_round'],.0635); hw>.6 and [sheet('p1_md_inl',F,*sorted((q*.22,q*(hw-w-.05))),(zf+z1)/2-.045,(zf+z1)/2+.055,O2['md_ring'],.0565) for q in(-1,1)]
def wdoor_md(X,f,a,b,c,e,hand):
    m=S[X]['w']; k=MD[X]; pr=[(0,0),(.010,.014),(.024,.014),(.034,.0)]; joined(m,f,a,b,[(c,c+.18),(c+1.72,c+1.88),(e-.18,e)],.16,.05,line=None,prof=pr)
    for i,(p,q) in enumerate(((c+.18,c+1.72),(c+1.88,e-.18))): P=(a+.194,b-.194,p+.034,q-.034); xb(k['xb'],f,R(*P),.050,.0505); hip(m,f,P[0]+.05,P[1]-.05,P[2]+.05,P[3]-.05,.0505,.016,.035 if q-p>1.4 and b-a>.6 else 0.)
    u=b-.08 if hand>0 else a+.08; brd('p1_silver',f,R(u-.035,u+.035,c+1.86,c+2.22),.05,.058,back=False); knob('p1_silver',f,u,c+1.96,.058,.034,8); key('p1_silver',f,u,c+2.14,.0585); [box('p1_silver',w-.011,w+.011,f(0,0,.03)[1],f(0,0,.068)[1],z,z+.22) for z in(c+.35,e-.6) for w in((a-.005) if hand>0 else (b+.005),)]
def feet_md(X,x,y): m=S[X]['w']; loft(m,[(x,y,.32,.075,.075),(x,y,.05,.055,.055),(x,y,0,.060,.060)])
def chest_md(X,x0,x1,d): m=S[X]['w']; [feet_md(X,x,y) for x in(x0+.08,x1-.08) for y in(.10,d-.09)]; sweep(m,[(x,y,.32) for x,y in three(x0,x1,d)],[(0,-.03),(.02,-.02),(.02,.03),(0,.045)],caps=False); return .32
chest_md.han='ring'
def frieze_md(X,f,x0,x1,z0,z1): c=(x0+x1)/2; w=min(.62,(x1-x0)*.36); h=w*60/375; sheet('p1_md_inl',f,c-w/2,c+w/2,(z0+z1)/2-h/2,(z0+z1)/2+h/2,O2['md_ring'],.003); xb(MD[X]['xb'],f,R(x0+.03,x1-.03,z0+.03,z1-.03),.034,.0015)
def leg_case(X,x,y,z1,sx,sy):
    m=S[X]['w']
    if X=='do': box(m,x-.080,x+.080,y-.080,y+.080,z1-.10,z1,skip='+z'); lathe(m,[(.055,z1-.10),(.076,z1-.122),(.076,z1-.140),(.058,z1-.152),(.074,z1-.166),(.074,z1-.184),(.066,z1-.205)],(x,y,0),12); lathe(m,[(.066,z1-.205),(.046,.115)],(x,y,0),20,mod=reeds(10,.86)); lathe(m,[(0,0),(.036,0),(.052,.030),(.053,.075),(.045,.115)],(x,y,0),10)
    else: leg6(m,x,y,z1,.064,.040,'p1_ebon')
def face_md(X):
    """door of B-57 and B-63: a matched panel with a row of linked rounds above, a tall one, a low one, each in a dark cross band and a moulding; at the lock a small block steps into the tall panel. In B-57 the tall panel is laid in chevrons with two square flowers let in, in B-63 in four pieces that meet in a ridge"""
    def f(sg):
        F=faceF(sg); m=S[X]['w']; k=MD[X]; a,b=.33,2.07; rect(m,F,0,2.4,.05,6.5,turn=True); [rect(m,F,a,b,p,q,.0012,off=_o()) for p,q in((.05,.66),(1.54,1.84),(5.13,5.39),(6.18,6.5))]; pr=[(0,0),(.010,.018),(.028,.018),(.040,.003)]
        for i,(p,q) in enumerate(((.66,1.54),(1.84,5.13),(5.39,6.18))):
            ring(m,F,R(a,b,p,q),pr); P=(a+.040,b-.040,p+.040,q-.040); xb(k['xb'],F,R(*P),.078,.0032); Q=(P[0]+.078,P[1]-.078,P[2]+.078,P[3]-.078)
            if X=='ds': hip(m,F,*Q,.0032,.016,.07 if i==1 else 0.)
            else: matched(m,F,*Q,.0034,(0.,.85,0.)[i]); i==1 and [sheet('p1_md_inl',F,(a+b)/2-.14,(a+b)/2+.14,z-.14,z+.14,O2['md_inl'],.0048) for z in(2.52,4.45)]
            if i==2: sheet('p1_md_inl',F,(a+b)/2-.52,(a+b)/2+.52,(p+q)/2-.083,(p+q)/2+.083,O2['md_ring'],.0205 if X=='ds' else .0048)
        s=1 if sg<0 else -1; u=lockx(sg,.33); w=sorted((u-s*.02,u-s*.20)); u=lockx(sg,.53); w=sorted((lockx(sg,.30),u)); rect(m,F,*w,2.89,3.31,.0190,turn=True); P=[(lockx(sg,.33),2.89),(u,2.89),(u,3.31),(lockx(sg,.33),3.31)]; bend(m,F,P if sg<0 else P[::-1],[(-.012,0),(-.012,.022),(.012,.022),(.022,.0)][::1 if sg<0 else 1],caps=False)
        c=(w[0]+w[1])/2-s*.0; carve(F,lockx(sg,.37),3.10,'od_lock',.38,.0215,flipu=sg<0,m='p1_od_lock'); knob('p1_silver',F,lockx(sg,.38),3.10,.0215,.045,10); knob('p1_silver',F,lockx(sg,.17),1.70,0.,.036,8); knob('p1_silver',F,lockx(sg,.17),4.62,0.,.024,6)
    return f
mat('p1_bulb_lead',(1,1,1),.8,emit=.35,tex='p1_lead.png',alpha=True,two=True,web=dict(sharp=60))
def lead_md():
    """leaded light before the ship's own window, in the oak frame that the wall brings (H1586)"""
    zs=3.8 if DECK!='C' else 4.585; z0,z1=3.66-zs,6.73-zs; y=.055; quad('p1_bulb_lead',[(.875,y,z0),(-.875,y,z0),(-.875,y,z1),(.875,y,z1)],[(0,0),(1,0),(1,1),(0,1)]); [knob('p1_silver',FR(y+.045),s*.945,6.02-zs,0.,.030,8) for s in(-1,1)]
def head_md(X):
    """straight pelmet of the wall's velvet edged with the interlaced braid of the walls"""
    def f(hw,Y,z1):
        c=f'p1_{X}_pl'; w=hw+.05; h=.62; F=FR(Y+.012); cap(c,F,R(-w,w,z1-h,z1),0.,1.); tape('inter',[F(-w,z1-h+.215,.006),F(w,z1-h+.215,.006)][::-1],(0,0,-1)); tape('gall',[F(-w,z1-h+.030,.004),F(w,z1-h+.030,.004)][::-1],(0,0,-1),h=.10)
        for s in(-1,1): cap(c,SX(s*w,s),R(0,Y+.012,z1-h,z1),0.,1.); P=[(s*(w+.006),0,z1-h+.215),(s*(w+.006),Y+.018,z1-h+.215)][::s]; tape('inter',P,(0,0,-1)); tape('gall',[(x,y,z-.185) for x,y,z in P],(0,0,-1),h=.10)
    return f
for X_,m_ in(('do','B-57'),('ds','B-63')):
    X_ST[X_].update(leg=leg_case,feet=feet_md,glass=glass_md,door=wdoor_md,chest=chest_md,cedge=SQ,prof=EM_,edge=[(-.055,-.084),(-.014,-.078),(0,-.064),(0,-.014),(-.012,0)],frieze=frieze_md); case_set(X_,f'in the manner of the photographed pieces of {m_}; the form is a guess'); FACE[X_]=face_md(X_); EDGE[X_]=S[X_]['w']; doors_for(X_); X_=='do' and entrance('do',lambda sg:(FACE['do'](sg),slats(faceF(sg),S['do']['w'],.33+.10,2.07-.10,.66+.10,1.54-.10,11,.052,.006,.030))); pc('curt_'+X_,1.80,.12,3.1,body=(),src="leaded light of Olympic's Modern Dutch room by the same firm, H1586; colours of the glass a guess",zc=1.)(lead_md)
