"""Second and third class: cabins, corridors, lavatories, the third class entrance; and the plain iron berths of the crew.
Sources and grades: research/rooms/furn_steer.md. Textures: tex_fs.py. Materials start fs_ (clear glass is the shared material 'pane').
Dimensions of the second class pieces were measured from Bedford Lemere's photographs of Olympic's E-89 and E-90, the third class ones from Byron's photograph.
Set FS_TEST=1 to get extra pieces for looking at: walls of many lengths, floors at true size, far versions."""
import os
from furn import *
import furn
REP=furn.__dict__.setdefault('REP',{})   # feet of floor covered by one picture; 4 when a name is not listed
T9=9*3*math.sqrt(2)/12; T6=6*4*math.sqrt(2)/12
sin,cos,pi=math.sin,math.cos,math.pi
# ================ materials
W_=(.70,.69,.66)
mat('fs_enamel',tex='c_white.jpg',nrm='c_enamel_n.png',rough=.34,ns=.10,lm=True,bakecol=W_,web=dict(k='enamel',tint=(1.05,1.03,.975)))   # second class: white enamel, semi-gloss
mat('fs_white',tex='c_white.jpg',nrm='c_enamel_n.png',rough=.44,ns=.17,lm=True,bakecol=(.69,.68,.64),web=dict(k='paint',tint=(1.0,.985,.945)))   # third class: painted boards and steel
mat('fs_trim',(.70,.69,.655),.36,web=dict(k='enamel',cut=3.45)); mat('fs_board',(.69,.68,.64),.42,web=dict(k='paint',cut=3.45)); mat('fs_rivet',(.68,.67,.63),.42,web=dict(k='paint',sharp=71)); mat('fs_pipe',(.67,.66,.62),.45,web=dict(k='paint',cut=4.2)); mat('fs_groove',(.30,.295,.27),.6,web=dict(k='paint',cut=3.2))
mat('fs_mahog',tex='fs_mahog.jpg',rough=.24,bakecol=(.075,.022,.011),web=dict(k='varnish',cut=1.7)); mat('fs_mahlm',tex='fs_mahog.jpg',rough=.24,bakecol=(.075,.022,.011),web=dict(k='varnish',cut=3.2))
mat('fs_dwood',tex='fs_mahog.jpg',rough=.34,bakecol=(.065,.026,.014),web=dict(k='varnish',cut=1.7,tint=(.86,.92,.95)))   # third class berths: dark polished wood
mat('fs_teak',tex='c_walnut.jpg',rough=.5,bakecol=(.24,.135,.065),web=dict(k='wood',cut=2.,tint=(1.9,1.75,1.5)))
mat('fs_ebony',(.012,.010,.009),.38,web=dict(k='varnish',cut=2.)); mat('fs_black',(.018,.017,.016),.45,web=dict(k='paint',cut=5.2)); mat('fs_shade',(.050,.047,.042),.8)
mat('fs_moq',tex='fs_moq.jpg',nrm='fs_moq_n.png',rough=.95,ns=.8,bakecol=(.21,.185,.175),web=dict(sharp=80,k='pile',cut=1.6))
mat('fs_curt',tex='fs_curt.jpg',rough=.92,two=True,bakecol=(.58,.53,.37),web=dict(sharp=80,k='cloth',cut=1.7))
mat('fs_quilt',tex='fs_quilt.jpg',nrm='fs_quilt_n.png',rough=.9,ns=.9,bakecol=(.82,.80,.73),web=dict(sharp=80,k='linen',cut=1.3)); mat('fs_linen',tex='c_linen.jpg',nrm='c_linen_n.png',rough=.9,ns=.7,bakecol=(.75,.74,.70),web=dict(sharp=80,k='linen',cut=1.2)); mat('fs_wool',(.80,.745,.60),.95,web=dict(k='cloth'))
mat('fs_cover',tex='fs_cover.jpg',nrm='c_linen_n.png',rough=.92,ns=.6,bakecol=(.57,.33,.28),web=dict(sharp=80,k='cloth',cut=1.3)); mat('fs_cover2',tex='fs_cover2.jpg',nrm='fs_cover2_n.png',rough=.92,ns=.6,bakecol=(.19,.085,.055),web=dict(sharp=80,k='cloth',cut=1.3))   # fs_cover2: the dark cover of Byron's photograph
mat('fs_check',tex='fs_small.jpg',rough=.92,bakecol=(.45,.47,.52),web=dict(sharp=80,k='linen',cut=1.2)); mat('fs_towel',tex='fs_small.jpg',rough=.95,two=True,bakecol=(.74,.70,.67),web=dict(sharp=80,k='cloth',cut=1.4)); mat('fs_blanket',tex='fs_small.jpg',rough=.97,bakecol=(.17,.165,.14),web=dict(sharp=80,k='pile',cut=1.4)); mat('fs_tick',tex='fs_small.jpg',rough=.95,bakecol=(.55,.52,.45),web=dict(k='linen',cut=2.))
mat('fs_china',(.86,.855,.83),.09,web=dict(k='glaze')); mat('fs_glass',(.42,.47,.45),.06,web=dict(k='glass')); mat('fs_slate',(.045,.055,.058),.45,web=dict(k='stone')); mat('fs_marble',(.72,.70,.66),.22,web=dict(k='stone'))
mat('fs_brass',(.62,.42,.17),.30,1.,web=dict(k='metal',cut=2.4)); mat('fs_nickel',(.56,.55,.52),.22,1.,web=dict(k='metal',cut=2.4)); mat('fs_iron',(.33,.345,.34),.48,.75,web=dict(k='metal',cut=2.4)); mat('fs_dark',(.028,.025,.022),.42,.5,web=dict(k='metal',cut=2.4))
mat('fs_mirror',(.62,.64,.64),.03,1.,web=dict(k='mirror')); mat('fs_bulb',(1,.84,.62),.4,emit=9.,two=True)
if 'pane' not in M: mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9))
# floors (lm). The number after each is the size of one picture in feet
def floor(n,tex,rep,nrm=None,rough=.36,ns=.5,k='stone',avg=(.3,.2,.15),**w): mat(n,tex=tex,nrm=nrm,ns=ns,rough=rough,lm=True,bakecol=avg,web=dict(k=k,**w)); REP[n]=rep
for c_,a_ in(('green',(.32,.333,.224)),('red',(.435,.297,.212)),('black',(.32,.307,.248))): floor('fs_tile_'+c_,f'fs_tile_{c_}.jpg',T9,'fs_tile_n.png',avg=a_); floor('fs_tile6_'+c_,f'fs_tile6_{c_}.jpg',T6,'fs_tile6_n.png',avg=a_)   # REP 3.182 (framed 9 in module) and 2.828 (6 in)
floor('fs_carpdia','fs_carpdia.jpg',1.75,'fs_carpdia_n.png',rough=.95,ns=.6,k='pile',avg=(.17,.056,.040)); floor('fs_lino','fs_lino.jpg',6.,avg=(.208,.048,.021)); floor('fs_linot','fs_lino.jpg',6.,avg=(.215,.068,.032),tint=(1.02,1.35,1.5)); floor('fs_lavtile','fs_lavtile.jpg',4.,rough=.24,k='glaze',avg=(.64,.617,.546))   # REP 6, 6, 4

# ================ helpers
def hand(F): o=np.array(F(0,0,0.),float); a,b,c=[np.array(F(*q),float)-o for q in((1,0,0),(0,1,0),(0,0,1))]; return 1 if np.dot(np.cross(a,b),c)>0 else -1
def pf(m,F,V,faces,uv=None):
    """faces drawn on a wall in its own (u,v,d) numbers, each listed anticlockwise as seen from its outside; turned right whichever way the wall runs. uv: function (u,v,d) or None for feet over 4 by 2"""
    s=hand(F); f_=(lambda u,v,d:(v/4+.31,(u+d)/2+.17)) if uv=='up' else uv or(lambda u,v,d:(u/4,(v+d)/2)); KEEP.add(CID[0]); add(m,[F(*p) for p in V],[f if s>0 else f[::-1] for f in faces],[[f_(*V[i]) for i in(f if s>0 else f[::-1])] for f in faces])
def surf(m,P,U,up):
    """a sheet whose front looks towards up"""
    P=np.asarray(P,float); n=np.cross(P[1:,:-1]-P[:-1,:-1],P[:-1,1:]-P[:-1,:-1]).reshape(-1,3).sum(0); KEEP.add(CID[0]); grid(m,P,U,flip=bool(np.dot(n,up)<0))
def even(m,L): return max(1,math.ceil(L/M[m]['web'].get('cut',1.3)-.02))   # pieces of a long run, so that the lighting step has nothing left to halve
def run(m,F,u0,u1,prof,caps='',uv=None):
    """a moulding along a wall: prof lists (v,d) from the bottom up. caps: 'l','r' close the ends"""
    n=len(prof); N=even(m,u1-u0); X=np.linspace(u0,u1,N+1); V=[(u,v,d) for u in X for v,d in prof]; s=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(prof,prof[1:])])]; o=(prof[0][0]*.37)%1
    k=hand(F); f=[]; U=[]
    for c in range(N):
        for i in range(n-1): q=(c*n+i,c*n+n+i,c*n+n+i+1,c*n+i+1); q=q if k>0 else q[::-1]; f.append(q); U.append([(X[j//n]/4,s[j%n]/2+o) for j in q])
    for c,b in(('l',0),('r',n*N)):
        if c in caps: q=tuple(range(b,b+n)); q=q[::-1] if c=='r' else q; q=q[::k]; f.append(q); U.append([(prof[j%n][0]/4,prof[j%n][1]/2) for j in q])
    KEEP.add(CID[0]); add(m,[F(*p) for p in V],f,U)
def sunk(m,F,a,b,c,e,w=.050,h=.028,stop=.15,bottom=True):
    """edge of a sunk panel: a narrow bevel falling inwards on each side, dying away before the corners (stopped chamfer). It lies on the flat wall, so the wall itself stays one big piece"""
    V=[];f=[]
    for (x0,y0),(x1,y1),(nx,ny) in(((a,c),(b,c),(0,1)),((b,c),(b,e),(-1,0)),((b,e),(a,e),(0,-1)),((a,e),(a,c),(1,0)))[0 if bottom else 1:]:
        L=math.hypot(x1-x0,y1-y0); t=min(stop,L*.3); ux,uy=(x1-x0)/L,(y1-y0)/L; P=lambda s,q,d:(x0+ux*s+nx*q,y0+uy*s+ny*q,d); i=len(V)
        V+=[P(t*.25,.0,.003),P(t,0,h),P(t,w,.003),P(L-t,0,h),P(L-t,w,.003),P(L-t*.25,0,.003)]; f+=[(i,i+1,i+2),(i+1,i+3,i+4,i+2),(i+3,i+5,i+4)]
    # every bevel is listed anticlockwise seen from the room
    g=[]
    for q in f: p=np.array([V[i] for i in q]); n=np.cross(p[1]-p[0],p[2]-p[0]); g.append(q if n[2]>0 else q[::-1])
    pf(m,F,V,g)
def roundtop(m,F,a,b,c,e,w=.050,h=.028,r=.13,n=2,bottom=True):
    """the same bevel in one unbroken line with rounded top corners (corridors, third class)"""
    P=[(a,c),(b,c)]+[(b-r+r*cos(t),e-r+r*sin(t)) for t in np.linspace(0,pi/2,n+1)]+[(a+r+r*cos(t),e-r+r*sin(t)) for t in np.linspace(pi/2,pi,n+1)]; P=np.array(P); k=len(P); d=np.roll(P,-1,0)-P; d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.c_[-d[:,1],d[:,0]]; q=N+np.roll(N,1,0); q/=np.linalg.norm(q,axis=1,keepdims=True); q/=np.clip((q*N).sum(1),.5,1)[:,None]; I=P+q*w
    pf(m,F,[(*p,h) for p in P]+[(*p,.003) for p in I],[(i,(i+1)%k,k+(i+1)%k,k+i) for i in range(0 if bottom else 1,k)])
def bead(m,F,u0,u1,v,w=.05,h=.02,d=0.): run(m,F,u0,u1,[(v-w/2,d),(v,d+h),(v+w/2,d)])
def cols(m,F,C,d0,d1,back=True,uvs=(4.,2.),ends=''):
    """a board with a shaped top edge: C lists (u,low,high) from left to right; faces at d1 (front), d0 (back) and along the top"""
    n=len(C); V=[(u,q,d) for d in(d1,d0) for u,l,h in C for q in(l,h)]; f=[]; I=lambda k,i,t:(k*n+i)*2+t
    for i in range(n-1):
        f.append((I(0,i,0),I(0,i+1,0),I(0,i+1,1),I(0,i,1))); f.append((I(0,i,1),I(0,i+1,1),I(1,i+1,1),I(1,i,1)))
        if back: f.append((I(1,i+1,0),I(1,i,0),I(1,i,1),I(1,i+1,1)))
    if 'l' in ends: f.append((I(1,0,0),I(0,0,0),I(0,0,1),I(1,0,1)))
    if 'r' in ends: f.append((I(0,n-1,0),I(1,n-1,0),I(1,n-1,1),I(0,n-1,1)))
    pf(m,F,V,f,lambda u,v,d:(u/uvs[0]+.13,(v+d)/uvs[1]+.2))
def prism(m,x,y,r,z0,z1,n=8,ch=None,top=True,bot=False):
    """upright post with n sides; square with its corners taken off when ch is given"""
    P=[(x+sx*a,y+sy*b) for sx,sy,sw in((1,1,0),(-1,1,1),(-1,-1,0),(1,-1,1)) for a,b in(((r,r-ch),(r-ch,r)) if not sw else ((r-ch,r),(r,r-ch)))] if ch is not None else [(x+r*cos(2*pi*(i+.5)/n),y+r*sin(2*pi*(i+.5)/n)) for i in range(n)]
    n=len(P); V=[(*p,z) for z in(z0,z1) for p in P]; s=np.r_[0,np.cumsum([math.dist(P[i],P[(i+1)%n]) for i in range(n)])]; f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]; U=[[(z0/4,s[i]/2),(z0/4,s[i+1]/2),(z1/4,s[i+1]/2),(z1/4,s[i]/2)] for i in range(n)]
    if top: f.append(tuple(range(n,2*n))); U.append([(p[0]/4,p[1]/2) for p in P])
    if bot: f.append(tuple(range(n))[::-1]); U.append([(p[0]/4,p[1]/2) for p in P[::-1]])
    KEEP.add(CID[0]); add(m,V,f,U)
def turn(m,prof,c,seg=8,ax='z',mod=None):
    """turned piece, prof (r,h) from one end to the other; ax: 'z' upright, 'y' out from the wall, 'x' along it"""
    pr=np.asarray(prof,float); t=np.linspace(0,2*pi,seg+1); G=np.array([[(cos(a)*r,sin(a)*r,h) for r,h in pr] for a in t]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pr,axis=0),axis=1))]
    if ax=='y': G=G[...,[1,2,0]]
    if ax=='x': G=G[...,[2,0,1]]
    U=[[(s[k]/4,a/(2*pi)*.6) for k in range(len(pr))] for a in t]; KEEP.add(CID[0]); grid(m,G+np.asarray(c,float),U,flip=bool(pr[-1][1]<pr[0][1]))
def pipe(m,pts,r,seg=5,cap=False): tube(m,pts,r,seg,cap=cap)
mir=lambda:GRP[0].rstrip('~').endswith('_m')   # drawing the other hand: lettering must be turned over first
W0=WY(0.)
def wav(x,y,s=0.): return .5*sin(x*2.1+y*1.3+s)+.3*sin(x*4.7-y*3.1+s*2)+.2*sin(x*8.3+y*6.1+s*3)
def spread(m,x0,x1,y0,y1,z,nx,ny,uv,sag=.03,wr=.018,drop=.42,seed=0.,foot=True,arch=.05):
    """bedding laid flat: soft creases, a little higher along the middle, tucked down inside the front board (drop) and at the foot"""
    P=[];U=[]; S=[*np.linspace(0,1,ny),1.]
    for i in range(nx+1):
        t=i/nx; x=x0+(x1-x0)*t; r=[];q=[]
        for j,s in enumerate(S):
            e=abs(2*s-1); last=j==ny; y=y0+(y1-y0)*(s*.988+(.012 if last else 0)); d=max(0,(e-.72)/.28)**2*.07+(drop if last else 0)+(max(0,(t-.93)/.07)**2*.10 if foot else 0); r.append((x,y,z+arch*(1-e*e)-d-sag*.3*(1+sin(x*.9+seed))*(1-e)+wr*wav(x,y,seed)*(1-.6*e))); q.append(uv(x,y+(drop if last else 0)))
        P.append(r);U.append(q)
    surf(m,P,U,(0,.2,1))
def pillow(m,cx,cy,z,lx,ly,h,uv,n=6,k=8,lean=0.,seed=0.,bottom=True,droop=.10):
    """lx along the berth, ly across it. lean: how far the head side is propped up; droop: how far the edges hang"""
    T=[];B=[];U=[]; A=lambda i,n:.55*(-cos(pi*i/n))+.45*(2*i/n-1)
    for i in range(n+1):
        r=[];b=[];q=[]
        for j in range(k+1):
            a,c=A(i,n),A(j,k); e=(max(0,1-abs(a)**5)*max(0,1-abs(c)**5))**.5; x=cx+a*(1-.10*c*c+.03*c**8)*lx/2; y=cy+c*(1-.07*a*a+.03*a**8)*ly/2; zz=z+h*.20+lean*(.5-a*.5)-droop*h*max(abs(a),abs(c))**4; w=.030*sin(a*3.1+c*4.3+seed)*(1-.5*e)-.10*h*math.exp(-((a+.15)**2*3+(c-.12*sin(seed))**2*4))
            r.append((x,y,zz+h*.80*e+w)); b.append((x,y,zz-h*.20*e**.7)); q.append(uv(i/n,j/k))
        T.append(r);B.append(b);U.append(q)
    surf(m,T,U,(0,0,1))
    if bottom: surf(m,np.array(B)[::2,::2],np.array(U)[::2,::2],(0,0,-1))
CK=lambda a,b:(.004+.492*b,.02+.70*a)   # check pillow cover on the sheet of small cloths
LN=lambda ox=0.,oy=0.:(lambda a,b:(ox+a*.45,oy+b*.6))
def wash(m,x0,x1,z0,z1,y,n,rows,folds,amp,uv,flare=1.,skew=0.,gather=0.,phase=0.,at=None,up=(0,1,0)):
    """hanging cloth between x0 and x1, from z1 down to z0, with folds running down it; flare widens it towards the foot"""
    P=[];U=[]
    for j in range(rows+1):
        t=j/rows; z=z1+(z0-z1)*t; w=(x1-x0)*(1+(flare-1)*t**1.3); c=(x0+x1)/2+skew*t*t; r=[];q=[]
        for i in range(n+1):
            s=i/n; ph=2*pi*folds*s+phase+.5*sin(3*t+s*5); a=amp*(.55+.45*t)*(1+.25*sin(s*9+phase)); r.append((c+(s-.5)*w+.25*a*sin(2*ph),y+a*cos(ph)+gather*sin(pi*t),z+(.02*sin(s*17) if j==rows else 0))); q.append(uv(s,t))
        P.append([at(*p) for p in r] if at else r);U.append(q)
    surf(m,P,U,up)
def ringrow(m,xs,y,z,r=.052,w=.016):
    for x in xs: turn(m,[(r-w,0),(r,-.014),(r,.014)],(x,y,z),6,'x')
def spindles(m,pts,z0,z1,r=.024):
    """little turned balusters, three-sided: read as turned from a foot away, cost 12 triangles"""
    for x,y in pts: h=z1-z0; turn(m,[(r*.55,z0),(r*1.15,z0+h*.42),(r*.55,z1)],(x,y,0),3)
def knob(m,c,r,ax='y',seg=6): turn(m,[(r*.5,0),(r*1.0,r*.9),(r*.72,r*1.6),(0.001,r*1.72)],c,seg,ax)
def bar(m,p,q,a,b,side=(1,0,0),caps=True):
    """square bar from p to q: a wide along side, b thick across it"""
    p,q=np.array(p,float),np.array(q,float); t=(q-p)/np.linalg.norm(q-p); s=np.array(side,float); s-=t*(s@t); s/=np.linalg.norm(s); n=np.cross(t,s); L=np.linalg.norm(q-p); C=[s*a/2+n*b/2,-s*a/2+n*b/2,-s*a/2-n*b/2,s*a/2-n*b/2]; V=[e+c for e in(p,q) for c in C]; o=p[0]*.3+p[1]*.2; w=(0,a/2,(a+b)/2,a+b/2,a+b)
    f=[(i,(i+1)%4,4+(i+1)%4,4+i) for i in range(4)]; U=[[(o,w[i]+o),(o,w[i+1]+o),(o+L/4,w[i+1]+o),(o+L/4,w[i]+o)] for i in range(4)]
    if caps: f+=[(3,2,1,0),(4,5,6,7)]; U+=[[(0,0),(a/4,0),(a/4,b/2),(0,b/2)]]*2
    KEEP.add(CID[0]); add(m,V,f,U)
def ringf(m,F,a,b,c,e,prof):
    """a picture-frame moulding round a rectangle, grain along each side; prof (inset,d) from the outside in"""
    n=len(prof); P=[(a,c),(b,c),(b,e),(a,e)]; S=[(1,1),(-1,1),(-1,-1),(1,-1)]; h=hand(F); V=[F(x+sx*i,y+sy*i,d) for i,d in prof for (x,y),(sx,sy) in zip(P,S)]; L=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(prof,prof[1:])])]; f=[];U=[]
    for k in range(n-1):
        for i in range(4):
            j=(i+1)%4; q=[(k,i),(k,j),(k+1,j),(k+1,i)]; q=q if h>0 else q[::-1]; f.append([r*4+t for r,t in q]); U.append([((P[t][i%2]+S[t][i%2]*prof[r][0])/4+.19*i,L[r]/2+.23*i) for r,t in q])
    KEEP.add(CID[0]); add(m,V,f,U)
def around3(m,x0,x1,y,prof,caps=False):
    """a moulding round the two sides and front of a piece that stands against the wall; prof (out,z) from the bottom up"""
    KEEP.add(CID[0]); sweep(m,[(x1,0,0),(x1,y,0),(x0,y,0),(x0,0,0)],prof,caps=caps)
def turnover():
    """swap left and right of everything drawn so far in this piece"""
    for (g,m),a in ACC.items():
        if g==GRP[0]: a['v']=[np.asarray(v,float)*[-1,1,1] for v in a['v']]; a['f']=[f[::-1] for f in a['f']]; a['uv']=[u[::-1] for u in a['uv']]
def bodyof(m,F,u0,u1,v0,v1,d0,d1,skip='',uv=None):
    """box on a wall, drawn by wall numbers: skip any of l r b t f"""
    V=[(u,v,d) for d in(d0,d1) for v in(v0,v1) for u in(u0,u1)]; pf(m,F,V,[f for k,f in dict(f=(4,5,7,6),l=(0,4,6,2),r=(5,1,3,7),b=(0,1,5,4),t=(6,7,3,2)).items() if k not in skip],uv)

# ================ second class
def post_s(x,y):     # turned after the photograph of Olympic's E-89 (Commons): flattened ball, long neck with a groove, bell and bead over a plain square block, a column that swells downwards
    for p in([(.075,0),(.110,.28),(.086,.58),(.123,.69),(.104,.91)],
             [(.121,2.16),(.122,2.21),(.108,2.25),(.120,2.29),(.111,2.39),(.101,2.50),(.124,2.545),(.115,2.57),(.124,2.595),(.117,2.73),(.106,3.05),(.095,3.42),(.091,3.63),(.100,3.665),(.095,3.69),(.121,3.75),(.122,3.79)],
             [(.121,5.02),(.123,5.055),(.099,5.125),(.104,5.142),(.098,5.16),(.082,5.28),(.070,5.42),(.074,5.432),(.069,5.445),(.066,5.60),(.105,5.618),(.124,5.675),(.118,5.735),(.086,5.778),(.001,5.795)]): turn('fs_mahog',p,(x,y,0),12)
    prism('fs_mahog',x,y,.125,.91,2.16,ch=.022,bot=True); prism('fs_mahog',x,y,.125,3.79,5.02,ch=.022,bot=True)
def endcols(w,z0,zs,zp):
    """berth end: sweep up from each side, a small step, a flat arch between"""
    A=[(0,zs),(.24,zs+.035),(.40,zs+.13),(.425,zs+.21)]; q=np.linspace(0,1,7)[1:-1]; m=[(.425+(w-.85)*t,zs+.21+(zp-zs-.21)*sin(pi*t)**.75) for t in q]; return [(u,z0,z) for u,z in A+m+[(w-u,z) for u,z in A[::-1]]]
def leecols(l,z0,zl,zh):
    """leeboard, high in the middle, with an ogee down to each end"""
    A=[(-l,zl),(-1.98,zl),(-1.83,zl+.035),(-1.72,zl+(zh-zl)*.40),(-1.66,zl+(zh-zl)*.60),(-1.50,zh-.03),(-1.30,zh)]; return [(u,z0,z) for u,z in A+[(-u,z) for u,z in A[::-1]]]
def bed(x0,x1,y0,y1,z,seed,top,fold='fs_linen',uvt=None,pil='fs_linen',nx=11,ny=6,two=True,turn_=.55,head=None):
    """mattress, sheet, cover and pillows with the head at x0"""
    s=-1 if mir() else 1; yc=(y0+y1)/2; xh=x0+1.72; uvt=uvt or(lambda x,y:(.5+s*(y-yc)/4.6,.985-(x-xh+.25)/6.9)); ul=lambda x,y:(x/3+seed,y/3)
    Y=[(y0,-.12),(y0+.14,-.04),(yc,-.02),(y1-.14,-.04),(y1-.03,-.10),(y1,-.45)]; surf('fs_linen',[[(x,y,z+d) for y,d in Y] for x in(x0,xh+.1)],[[ul(x,y+d) for y,d in Y] for x in(x0,xh+.1)],(0,.2,1))
    spread(top,xh,x1,y0,y1,z,nx,ny,uvt,seed=seed); spread(fold,xh-.10,xh+turn_,y0+.01,y1-.01,z+.030,2,ny,ul,seed=seed,foot=False)
    if two: pillow('fs_linen',x0+.72,yc,z-.02,1.38,(y1-y0)*.92,.42,LN(.1,.2),5,6,seed=seed)
    pillow(pil,x0+.64,yc+.03,z+(.30 if two else 0.),1.34,(y1-y0)*.90,.44,CK if pil=='fs_check' else LN(.3,.1),6,8,lean=.12,seed=seed+1.7,bottom=not two,droop=.42 if two else .10)
def curtsheet(x0,x1,z0,z1,y,n,rows,folds,amp,wide,**k): o=x0*.31+z0*.13; wash('fs_curt',x0,x1,z0,z1,y,n,rows,folds,amp,lambda s,t:(o+s*wide/2,(z1+(z0-z1)*t)/2),**k)
# the curtain rods hang from the deck above, so the berth and the sofa come in four heights: plain name for E Deck (8.72 ft), and _77 G Deck, _82 F Deck, _102 D Deck
DECKH=(('',8.72,7.5),('_77',7.72,6.66),('_82',8.22,7.12),('_102',10.22,7.6))
def rod(x0,x1,y,z,top,near):
    """dark curtain rod with a brass end and a brass stay up to the deck above"""
    pipe('fs_ebony',[(x0,y,z),(x1,y,z)],.046,6); turn('fs_brass',[(.05,0),(.058,.03),(.058,.10),(.001,.13)] if near>0 else [(.001,-.13),(.058,-.10),(.058,-.03),(.05,0)],(x1 if near>0 else x0,y,z),7,'x'); x=x1-.33 if near>0 else x0+.33; pipe('fs_brass',[(x,y,z+.04),(x,y,top-.02)],.022,4); turn('fs_brass',[(.024,top-.09),(.07,top-.03),(.07,top-.005)],(x,y,0),6)
def berth_s(top,rz):
    X=2.99; Y=2.28; w=Y-.13
    for s in(-1,1):
        post_s(s*X,Y); G=WX(s*X,s)
        for z0,zs,zp in((.93,2.14,2.58),(3.81,4.97,5.42)): cols('fs_mahog',G,endcols(w,z0,zs,zp),-.045,.045); bead('fs_mahog',G,0,w,zs-.19,.05,.022,.045); bead('fs_mahog',G,0,w,z0+.35,.05,.022,.045)
    G=WY(Y,1)
    for z0,zl,zh in((.95,1.72,2.13),(3.83,4.59,5.0)): cols('fs_mahog',G,leecols(X-.13,z0,zl,zh),-.045,.045); bead('fs_mahog',G,-X+.13,X-.13,z0+.13,.05,.022,.045); bead('fs_mahog',G,-X+.13,X-.13,z0+.62,.045,.018,.045); quad('fs_mahog',[(-X,Y,z0+.02),(-X,0,z0+.02),(X,0,z0+.02),(X,Y,z0+.02)][::-1],[(0,0),(0,1),(1.5,1),(1.5,0)][::-1])
    for z,sd in((2.02,.4),(4.74,2.1)): bed(-X+.06,X-.06,.03,Y-.05,z,sd,'fs_quilt')
    y=2.49; rod(-3.14,2.95,y,rz,top,1); ringrow('fs_ebony',(-2.98,-2.82,-2.64),y,rz-.01,.07,.02); curtsheet(-3.05,-2.52,3.62,rz-.05,y,18,6,5,.085,2.3,flare=2.0,skew=.22); pipe('fs_ebony',[(-2.9,y,3.74),(-1.7,y,3.74)],.03,4); curtsheet(-2.88,-2.42,1.05,3.70,y,14,4,4,.07,1.9,flare=1.75,skew=.16,phase=1.)
def berth_far(top,rz):
    X=2.99; Y=2.28; ul=lambda x,y:(.5+y/4.6-.26,.6-x/6.9)
    for s in(-1,1):
        prism('fs_mahog',s*X,Y,.15,0,5.7,4)
        for z0,z1 in((.93,2.42),(3.81,5.28)): bodyof('fs_mahog',WX(s*X,s),0,Y,z0,z1,-.04,.04,'lrb')
    for z0,z1,z in((.95,1.98,2.02),(3.83,4.86,4.74)): bodyof('fs_mahog',WY(Y,1),-X,X,z0,z1,-.04,.04,'lrt'); surf('fs_quilt',[[(x,y,z) for y in(0,Y)] for x in(-1.4,X)],[[ul(x,y) for y in(0,Y)] for x in(-1.4,X)],(0,0,1)); box('fs_linen',-X+.1,-1.4,.15,Y-.2,z,z+.42,skip='-x,-y,-z')
    y=2.49; pipe('fs_ebony',[(-3.14,y,rz),(2.95,y,rz)],.046,3); curtsheet(-3.05,-2.30,3.62,rz-.05,y,4,1,1.4,.10,2.3,flare=1.8,skew=.2); curtsheet(-2.88,-2.30,1.05,3.70,y,4,1,1.4,.08,1.9,flare=1.6)
def heights(name,w,d,h,near,distant,body,src,only=DECKH):
    for t,top,rz in only: piece(name+t,w,d,h,body=body,src=src)(lambda top=top,rz=rz:near(top,rz)); far(name+t)(lambda top=top,rz=rz:distant(top,rz))
heights('bunk_s',6.3,2.46,5.80,berth_s,berth_far,[(-3.14,3.14,0,2.43,0,5.6)],'E-89, E-90 (Greenwich G10779, G10780); mahogany, Shipbuilder p. 100')

def bolster(m,x0,x1,path,nx,back,rep=1.75,off=0.,puff=.035):
    """upholstery run along the wall: path (y,z) over its front, ends rounded and closed"""
    p=np.array(path,float); c=np.array([p[:,0].min(),p[:,1].mean()]); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]+off; xs=[x0,x0+.05]+list(np.linspace(x0,x1,nx+1)[1:-1])+[x1-.05,x1]; P=[];U=[]
    for i,x in enumerate(xs): e=.93 if i in(0,len(xs)-1) else 1.; q=c+(p-c)*e; b=puff*sin(pi*((x-x0)/(x1-x0)*nx%1)) if 1<i<len(xs)-2 else 0; P.append([(x,a+b*.3,z) for a,z in q]); U.append([(x/rep,v/rep) for v in s])
    surf(m,P,U,(0,1,.4))
    for i,x,sg in((0,x0,-1),(-1,x1,1)):
        q=[(x,a,z) for _,a,z in P[i]]+[(x,back,P[i][-1][2]),(x,back,P[i][0][2])]; n=len(q); area=sum(q[k][1]*q[(k+1)%n][2]-q[(k+1)%n][1]*q[k][2] for k in range(n)); idx=tuple(range(n)); idx=idx if (area>0)==(sg>0) else idx[::-1]; KEEP.add(CID[0]); add(m,q,[idx],[[(q[k][1]/rep+.3,q[k][2]/rep) for k in idx]])
mat('fs_cord',(.040,.040,.060),.9,web=dict(k='cloth',cut=2.2))
def settee_s(top,rz):
    X=2.78; F=WY(1.98,1); bodyof('fs_mahog',W0,-X,X,.09,1.0,0,1.98,'bt'); bodyof('fs_black',W0,-X+.03,X-.03,0,.10,0,1.90,'bt'); run('fs_mahog',F,-X,X,[(.90,0),(.93,.05),(1.0,.06),(1.03,0)],'lr')
    for i in range(3): a=-X+.10+i*1.83; sunk('fs_mahog',F,a,a+1.72,.20,.82,.06,.022,.10); knob('fs_brass',(a+.86,1.98,.52),.035,seg=5)
    S=[(2.06,1.0),(2.135,1.07),(2.145,1.30),(2.07,1.47),(1.87,1.545),(1.25,1.58),(.50,1.52)]; B=[(.48,1.50),(.68,1.60),(.76,1.95),(.70,2.65),(.56,3.10),(.36,3.24)]; R_=[(.34,3.22),(.55,3.27),(.66,3.52),(.60,3.82),(.36,3.99)]
    bolster('fs_moq',-X,X,S,6,.02); bolster('fs_moq',-X,X,B,6,.02,off=2.0); bolster('fs_moq',-X,X,R_,6,.02,off=4.1,puff=.02)
    for y,z in((2.125,1.40),(.60,3.12)): pipe('fs_cord',[(-X,y,z),(0,y,z),(X,y,z)],.017,3)
    run('fs_mahog',W0,-X-.02,X+.02,[(3.97,.30),(3.99,.62),(4.05,.68),(4.10,.64),(4.13,.60),(4.135,0)],'lr')
    # a loose squab leaning in the corner
    P=[];U=[]
    for i in range(7):
        r=[];q=[]
        for j in range(7): a,b=(i/3-1),(j/3-1); e=(max(0,1-a**4)*max(0,1-b**4))**.5; r.append((-1.80+a*.86*(1-.05*b*b),1.02-.30*(b+1)*.92+.26*e,1.60+(b+1)*.72*(1-.04*a*a)+.09*e)); q.append((a*.86/1.75+.5,b*.75/1.75+.62))
        P.append(r);U.append(q)
    surf('fs_moq',P,U,(0,1,.4)); E=[P[i][0] for i in range(7)]+[P[6][j] for j in range(1,7)]+[P[i][6] for i in range(5,-1,-1)]+[P[0][j] for j in range(5,-1,-1)]; pipe('fs_cord',E[::2],.020,3)
    y=2.20; rod(-2.72,2.78,y,rz,top,-1); ringrow('fs_ebony',(1.96,2.14,2.34,2.56),y,rz-.01,.07,.02); curtsheet(1.86,2.62,.16,rz-.05,y,20,6,5,.09,2.7,flare=1.22,skew=-.10,phase=.6)
def settee_far(top,rz):
    X=2.78; bodyof('fs_mahog',W0,-X,X,0,1.0,0,1.98,'bt'); m='fs_moq'
    for p,o in(([(2.13,1.0),(2.13,1.5),(.7,1.55)],0),([(.72,1.55),(.55,3.2)],2.),([(.64,3.25),(.45,3.98)],4.)): surf(m,[[(x,*q) for q in p] for x in(-X,X)],[[(x/1.75,(o+i*1.4)/1.75) for i,q in enumerate(p)] for x in(-X,X)],(0,1,.4))
    for x in(-X,X): surf(m,[[(x,0,1.0),(x,2.1,1.0)],[(x,0,1.5),(x,2.1,1.5)]],[[(0,0),(1,0)],[(0,.3),(1,.3)]],(x,0,0)); surf(m,[[(x,0,1.5),(x,.7,1.5)],[(x,0,4.),(x,.5,4.)]],[[(0,0),(.4,0)],[(0,1),(.4,1)]],(x,0,0))
    bodyof('fs_mahog',W0,-X,X,3.98,4.13,0,.62,''); pipe('fs_ebony',[(-2.72,2.2,rz),(2.78,2.2,rz)],.046,3); curtsheet(1.86,2.62,.16,rz-.05,2.20,5,1,1.6,.10,2.7,flare=1.22)
heights('sofa_s',5.6,2.2,4.13,settee_s,settee_far,[(-2.8,2.8,0,2.12,0,1.55),(-2.8,2.8,0,.75,1.5,4.1)],'E-89 (Greenwich G10779); moquette, Shipbuilder p. 100; colours from the company plate')

def carafe(x,y,z): turn('pane',[(.150,.0),(.165,.16),(.125,.33),(.052,.45),(.044,.60),(.070,.66)],(x,y,z),7); turn('fs_glass',[(.070,.650),(.071,.668)],(x,y,z),7)
def tumbler(x,y,z,h=.27): turn('pane',[(.076,.01),(.098,h)],(x,y,z),7); turn('fs_glass',[(.099,h-.008),(.099,h+.005)],(x,y,z),7)
def stand_s(two):
    """two: flap on the left and basin on the right, as photographed; else the basin alone, with everything about it narrower"""
    m='fs_mahog'; G=W0; X=1.5 if two else 1.03; D=1.28 if two else 1.20; F=WY(D,1); t0,t1=(.045,1.44) if two else(-.72,.72); bx=(t0+t1)/2; mx=.735 if two else .60; mz=5.74 if two else 5.50
    # below: two doors over drawers
    bodyof('fs_black',G,-X+.06,X-.06,0,.13,0,D-.08,'bt'); bodyof(m,G,-X,X,.12,2.28,0,D,'b','up')
    run(m,F,-X,X,[(.82,0),(.86,.10),(.95,.145),(1.05,.12),(1.10,.0)],'lr'); run(m,F,-X,X,[(.12,0),(.13,.05),(.19,.05),(.23,0)],'lr')
    for a,b in((-X+.12,-.10),(.10,X-.12)): ringf(m,F,a,b,1.18,2.06,[(0,0),(0,.022),(.03,.026),(.055,0)]); ringf(m,F,a,b,.29,.76,[(0,0),(.012,.03),(.05,.0)]); knob('fs_nickel',((a+b)/2,D,.56),.042,seg=6)
    # upper part: sides, top, middle; the left flap and the right tray are let down
    for a,b in((-X,-X+.07),(X-.07,X),*(((-.035,.035),) if two else ((-X+.07,t0),(t1,X-.07)))): bodyof(m,G,a,b,2.28,3.27,0,D-.01,'bt','up')
    bodyof(m,G,-X-.02,X+.02,3.24,3.31,0,D+.02,'')
    if two:
        pf(m,G,[(-1.43,2.29,.10),(-.035,2.29,.10),(-.035,3.24,.10),(-1.43,3.24,.10)],[(0,1,2,3)]); bodyof(m,G,-1.42,-.045,2.255,2.32,1.27,2.12,''); [bodyof('fs_nickel',G,a,a+.16,2.32,2.325,1.30,1.38,'blr') for a in(-1.27,-.35)]; [pipe('fs_nickel',[(a,1.20,3.05),(a,2.02,2.34)],.010,3) for a in(-1.405,-.06)]; knob(m,(-.73,2.12,2.285),.05,seg=5)
        turn('fs_china',[(.08,2.325),(.19,2.38),(.05,2.35)],(-.80,1.72,0),8); turn('fs_china',[(.075,2.35),(.118,2.55),(.106,2.55),(.06,2.41)],(-.80,1.72,0),8); pipe('fs_china',[(-.69,1.72,2.51),(-.62,1.72,2.50),(-.625,1.72,2.43),(-.70,1.72,2.41)],.012,3)
    pf('fs_trim',G,[(t0,2.26,.10),(t1,2.26,.10),(t1,3.24,.10),(t0,3.24,.10)],[(0,1,2,3)]); e=D-.01
    for q in((t0,t1,2.10,2.42,e+.93,e+1.0),(t0,t0+.06,2.10,2.42,e-.07,e+.93),(t1-.06,t1,2.10,2.42,e-.07,e+.93)): bodyof(m,G,*q,'')
    pf('fs_trim',G,[(t0+.06,2.20,e+.93),(t1-.06,2.20,e+.93),(t1-.06,2.20,.10),(t0+.06,2.20,.10)],[(0,1,2,3)]); pf(m,G,[(t0,2.105,e),(t1,2.105,e),(t1,2.105,e+.99),(t0,2.105,e+.99)],[(0,1,2,3)])
    # tip-up basin with its raised back
    t=np.linspace(0,2*pi,17); pr=[(.18,2.21),(.38,2.28),(.55,2.46),(.622,2.715),(.60,2.735),(.575,2.71),(.47,2.47),(.0,2.31)]; bk=lambda a,z:.13*max(0,-sin(a))**3*max(0,(z-2.5)/.22); g=lambda a,r,z:(bx+cos(a)*r,e+.47+sin(a)*r*.80,z+bk(a,z))
    surf('fs_china',[[g(a,r,z) for r,z in pr] for a in t],[[(0,0)]*len(pr)]*17,(0,0,1)); surf('fs_ebony',[[g(a,r,z) for r,z in((.592,2.738),(.578,2.731))] for a in t],[[(0,0)]*2]*17,(0,0,1))
    turn('fs_nickel',[(.055,0),(.055,.05),(.028,.07),(.028,.20)],(bx,.10,2.86),6,'y'); pipe('fs_nickel',[(bx,.28,2.88),(bx,.40,2.86),(bx,.46,2.76)],.026,5); bar('fs_nickel',(bx-.082,.24,2.96),(bx+.082,.24,2.96),.03,.03,(0,1,0))
    for a in(bx-.362,bx+.118): surf('fs_china',[[(a+.24*u,.11+.17*sin(pi*(.12+.76*u))*v,2.78+.15*w) for u in np.linspace(0,1,5)] for v,w in((.55,0),(1.,1.),(.86,1.),(.5,.25))],[[(0,0)]*5]*4,(0,1,.3)); pf('fs_china',G,[(a,2.78,.105),(a+.24,2.78,.105),(a+.24,2.98,.105),(a+.12,3.01,.105),(a,2.98,.105)],[(0,1,2,3,4)])
    # gallery, little drawers, the open shelves with their rails
    bodyof(m,G,-X+.04,X-.04,3.31,3.71,0,.44,'bt'); bodyof(m,G,-X+.02,X-.02,3.455,3.495,.60,.66,''); spindles(m,[(a,.63) for a in np.linspace(-X+.08,X-.08,11 if two else 8)],3.31,3.455,.026)
    for a in((-1.46,-.03,1.40) if two else (-X+.04,X-.10)): pf(m,G,[(a+q,v,d) for q in(0,.06) for v,d in((3.71,.44),(3.50,.44),(3.50,.60),(3.60,.62),(3.71,.50))],[(0,1,2,3,4),(9,8,7,6,5),(1,6,7,2)[::-1],(2,7,8,3)[::-1],(3,8,9,4)[::-1]])
    for s in(-1,1):
        a,b=sorted((s*(mx+.04),s*(X-.02))); bodyof(m,G,a,b,3.71,4.07,0,.58,'b'); ringf(m,WY(.58,1),a+.05,b-.05,3.77,4.01,[(0,0),(.01,.022),(.04,.0)]); knob(m,((a+b)/2,.58,3.89),.045,seg=6)
        o=s*(X-.05); bodyof(m,G,a,b,4.195,4.235,.52,.57,''); bodyof(m,G,*sorted((o-.025*s,o+.025*s)),4.195,4.235,0,.52,''); spindles(m,[(s*q,.545) for q in((.86,1.10,1.43) if two else (.68,.96))]+[(o,.28)],4.07,4.195)
        a,b=sorted((s*(mx+.04),s*(X-(.14 if two else .02)))); o=s*(X-(.17 if two else .05)); bodyof(m,G,a,b,4.555,4.60,0,.47,''); bodyof(m,G,a,b,4.735,4.775,.42,.465,''); bodyof(m,G,*sorted((o-.025*s,o+.025*s)),4.735,4.775,0,.42,''); spindles(m,[(s*q,.443) for q in((.84,1.06,1.31) if two else (.68,.96))]+[(o,.22)],4.60,4.735)
        cols(m,G,sorted([(s*u,4.07,z) for u,z in(((.74,5.44),(.86,5.47),(.94,5.40),(.96,5.20),(1.02,5.0),(1.16,4.88),(1.32,4.84),(1.40,4.60),(1.44,4.40)) if two else ((.61,5.20),(.70,5.24),(.77,5.14),(.80,4.98),(.90,4.88),(.97,4.80),(1.0,4.45)))]),.0,.05,back=False)
        if two: carafe(s*1.06,.24,4.60); tumbler(s*.95,.27,4.07); tumbler(s*1.24,.25,4.07)
        elif s<0: carafe(-.82,.23,4.60)
        else: tumbler(.80,.27,4.07); tumbler(.82,.22,4.60)
        knob(m,(s*(mx-.035),.20,4.72),.03,seg=5)
    # looking glass on its pivots
    ringf(m,G,-mx,mx,3.73,mz,[(0,.05),(0,.16),(.045,.185),(.07,.155),(.105,.165),(.15,.115)]); q=mx-.135; pf('fs_mirror',G,[(-q,3.86,.12),(q,3.86,.12),(q,mz-.13,.12),(-q,mz-.13,.12)],[(0,1,2,3)])
    # brass bracket with its cup, empty in both photographs; towel on the side rail
    a=mx+.065; pipe('fs_brass',[(a,.05,5.12),(a,.20,5.10),(a+.06,.24,5.16),(a+.13,.24,5.24)],.028,5); turn('fs_brass',[(.03,5.24),(.14,5.41),(.155,5.50),(.05,5.36)],(a+.13,.24,0),7); turn('fs_brass',[(.07,.02),(0,.04)],(a,.03,5.12),6,'y')
    pipe('fs_nickel',[(X,.28,2.88),(X+.12,.28,2.88),(X+.12,1.0,2.88),(X,1.0,2.88)],.016,3); wash('fs_towel',.36,.92,1.62,2.90,0,8,4,2.,.018,lambda s,t:(.505+.24*s,.98-.96*t),flare=.92,at=lambda x,y,z:(X+.135+y,x,z),up=(1,0,0)); turnover()   # flap on the left, basin on the right as you face it
def stand_far(two):
    m='fs_mahog'; G=W0; X=1.5 if two else 1.03; D=1.28 if two else 1.20; t0,t1=(.045,1.44) if two else(-.72,.72); mx=.735 if two else .60; mz=5.74 if two else 5.50
    bodyof(m,G,-X,X,0,3.3,0,D,'b'); two and bodyof(m,G,-1.42,-.045,2.26,2.33,D,2.12,'lr'); bodyof(m,G,t0,t1,2.10,2.42,D,D+.99,'b'); bodyof('fs_trim',G,t0+.02,t1-.02,2.45,3.22,D-.01,D+.01,'lrbt'); bodyof(m,G,-X+.04,X-.04,3.3,4.07,0,.5,'b'); bodyof(m,G,-mx,mx,4.07,mz,.05,.16,'b'); q=mx-.135; pf('fs_mirror',G,[(-q,3.86,.52),(q,3.86,.52),(q,4.08,.52),(-q,4.08,.52)],[(0,1,2,3)]); pf('fs_mirror',G,[(-q,4.07,.17),(q,4.07,.17),(q,mz-.13,.17),(-q,mz-.13,.17)],[(0,1,2,3)])
    turn('fs_china',[(.40,2.3),(.62,2.72),(.30,2.6)],((t0+t1)/2,D+.46,0),6); [bodyof(m,G,*sorted((s*(mx+.02),s*(X-.10))),4.07,4.78,0,.42,'bl') for s in(-1,1)]; turnover()
B_=lambda X,D:[(-X,X,0,D,0,3.4),(-X,X,0,D+.95,2.0,2.8)]
piece('ws2_s',3.2,1.42,5.75,body=B_(1.5,1.28),src='E-89, E-90; mahogany, Shipbuilder p. 100; nickel taps, TTSM ch. 26')(lambda:stand_s(True)); far('ws2_s')(lambda:stand_far(True))
piece('ws_s',2.25,1.34,5.5,body=B_(1.03,1.2),src='narrower stand for small cabins, a guess in the joinery of E-90',zc=3.)(lambda:stand_s(False)); far('ws_s')(lambda:stand_far(False))

@piece('mirror_s',1.35,.14,5.95,body=(),src='after the washstand glass of E-90',zc=4.9)
def _(): ringf('fs_mahog',W0,-.66,.66,4.0,5.9,[(0,0),(0,.10),(.04,.13),(.065,.10),(.10,.11),(.14,.05)]); pf('fs_mirror',W0,[(-.55,4.11,.055),(.55,4.11,.055),(.55,5.79,.055),(-.55,5.79,.055)],[(0,1,2,3)])
@far('mirror_s')
def _(): bodyof('fs_mahog',W0,-.66,.66,4.0,5.9,0,.10,'b'); pf('fs_mirror',W0,[(-.55,4.11,.105),(.55,4.11,.105),(.55,5.79,.105),(-.55,5.79,.105)],[(0,1,2,3)])

@piece('ward_s',2.0,1.64,6.4,src='form is a guess after the washstand joinery; mahogany, Shipbuilder p. 100')
def _():
    m='fs_mahog'; F=WY(1.50,1); bodyof('fs_black',W0,-.86,.86,0,.14,0,1.42,'bt'); bodyof(m,W0,-0.90,0.90,.12,6.1,0,1.50,'bt','up')
    around3(m,-0.90,0.90,1.5,[(0,6.0),(.035,6.05),(.05,6.14),(.10,6.24),(.13,6.26),(.13,6.32),(.10,6.34),(-.5,6.35)]); around3(m,-0.90,0.90,1.5,[(0,.12),(.05,.125),(.05,.22),(0,.27)])
    for c,e in((1.22,3.55),(3.72,5.86)): ringf(m,F,-.62,.62,c,e,[(0,0),(.0,.03),(.035,.035),(.06,.008),(.11,.006)])
    ringf(m,F,-.79,.79,.36,.92,[(0,0),(.012,.03),(.05,.0)]); bead(m,F,-0.90,0.90,1.05,.06,.03); [knob('fs_nickel',(a,1.50,.64),.045,seg=6) for a in(-.5,.5)]; turn('fs_nickel',[(.026,0),(.026,.06),(.055,.10),(.045,.15),(0,.16)],(-.755,1.5,3.42),6,'y'); bodyof('fs_nickel',F,-.785,-.725,3.15,3.32,0,.012,'b')
@far('ward_s')
def _(): bodyof('fs_mahog',W0,-0.90,0.90,0,6.1,0,1.50,'bt','up'); bodyof('fs_mahog',W0,-1.0,1.0,6.1,6.34,0,1.61,''); ringf('fs_mahog',WY(1.5,1),-.62,.62,1.22,5.86,[(0,0),(.05,.03),(.11,.006)])

@piece('ladder_s',1.3,1.05,4.9,src='form is a guess; berth steps in dark wood',zc=2.4)
def _():
    m='fs_mahog'; P=lambda t:(.98*(1-t)+.07*t,4.72*t)
    for s in(-1,1): y0,z0=P(0); y1,z1=P(1); bar(m,(s*.56,y0,z0),(s*.56,y1,z1),.075,.20); pipe('fs_brass',[(s*.56,y1,z1-.10),(s*.56,y1+.02,z1+.13),(s*.56,y1-.10,z1+.17),(s*.56,y1-.16,z1+.05)],.022,4)
    for k in range(4): y,z=P(.17+.215*k); bodyof(m,W0,-.525,.525,z-.035,z+.035,y-.17,y+.17,'lr'); bodyof('fs_lino_' if 0 else 'fs_cord',W0,-.42,.42,z+.035,z+.045,y-.14,y+.15,'blr')

def hook2(m,x,z,k=1.):
    """double hook: a long prong above, a short one below"""
    turn(m,[(.056*k,.004),(.026*k,.034)],(x,0,z),7,'y'); pipe(m,[(x,.02,z+.02),(x,.10*k,z+.0),(x,.20*k,z+.09*k),(x,.17*k,z+.20*k)],.014*k,4); pipe(m,[(x,.02,z-.03),(x,.10*k,z-.08*k),(x,.16*k,z-.03*k)],.013*k,4)
@piece('hooks_s',2.0,.22,5.6,body=(),src='E-90, seen in the mirror',zc=5.35)
def _(): [hook2('fs_nickel',x,5.35) for x in(-.82,0,.82)]
@far('hooks_s')
def _(): [bodyof('fs_nickel',W0,x-.03,x+.03,5.28,5.52,0,.12,'b') for x in(-.82,0,.82)]

@piece('curt_s',2.5,.34,2.45,body=(),src='cloth of the berth curtains (E-90, company plate); how it hung is a guess',zc=1.1)
def _():
    pipe('fs_ebony',[(-1.22,.20,2.22),(1.22,.20,2.22)],.030,5); [turn('fs_brass',[(.036,0),(.044,.03),(0,.09)] if s>0 else [(.0,-.09),(.044,-.03),(.036,0)],(s*1.22,.20,2.22),6,'x') for s in(-1,1)]; [bar('fs_brass',(s*1.05,0,2.22),(s*1.05,.20,2.22),.03,.05) for s in(-1,1)]
    for s in(-1,1): ringrow('fs_ebony',[s*q for q in(1.14,.92,.70)],.20,2.20,.050,.014); curtsheet(*sorted((s*1.18,s*.66)),-.42,2.17,.20,12,4,3,.055,1.5,flare=1.12,phase=s)
@far('curt_s')
def _(): pipe('fs_ebony',[(-1.22,.20,2.22),(1.22,.20,2.22)],.030,3); [curtsheet(*sorted((s*1.18,s*.62)),-.42,2.17,.20,4,1,1.2,.07,1.5) for s in(-1,1)]

LS=(1,.80,.55); LT=(1,.76,.48)
@piece('lamp_s',.7,.7,0,body=(),light=[(0,0,-.95,340,LS,.16)],src='Greenwich G10776, G10778; white ceramic, Shipbuilder pp. 111-112',ceiling=True)
def _(): turn('fs_china',[(.31,0),(.315,-.035),(.275,-.075),(.20,-.10),(.205,-.135),(.235,-.165),(.19,-.215),(.125,-.24),(.115,-.29)],(0,0,0),14); ball('fs_bulb',(0,0,-.40),(.135,.135,.15),n=5,m=9)
@far('lamp_s')
def _(): turn('fs_china',[(.31,0),(.30,-.06),(.21,-.13),(.12,-.27)],(0,0,0),6); ball('fs_bulb',(0,0,-.40),(.135,.135,.15),n=3,m=5)
@piece('lamp_scab',.5,.5,0,body=(),light=[(0,0,-.95,300,LS,.14)],src='E-90: bare frosted globe on a small holder between the beams',ceiling=True)
def _(): turn('fs_china',[(.19,0),(.19,-.03),(.13,-.06),(.095,-.10),(.10,-.15)],(0,0,0),9); turn('fs_brass',[(.103,-.15),(.108,-.17),(.095,-.185)],(0,0,0),9); ball('fs_bulb',(0,0,-.29),(.125,.125,.135),n=5,m=8)
@far('lamp_scab')
def _(): turn('fs_china',[(.19,0),(.10,-.15)],(0,0,0),5); ball('fs_bulb',(0,0,-.29),(.125,.125,.135),n=3,m=5)

# ================ doors: 2.4 by 6.45 ft, hinge at x=0, running to x=2.4
def leafbase(m='fs_board',t=.13):
    for x,sg in((0.,-1),(2.4,1)): pf(m,WX(x,sg),[(-t/2,.05,0),(t/2,.05,0),(t/2,6.45,0),(-t/2,6.45,0)],[(0,1,2,3)])
    pf(m,lambda u,v,d:(u,v,6.45+d),[(0,-t/2,0),(2.4,-t/2,0),(2.4,t/2,0),(0,t/2,0)],[(0,1,2,3)]); out=[]
    for s in(1,-1): F=(lambda s:lambda u,v,d:(u,s*(t/2+d),v))(s); rect(m,F,0,2.4,.05,6.45,0,sc=(4,4)); out.append(F)
    return out
def fret(F,a,b,c,e,n,m='fs_board'):
    """pierced metal plate: upright slots between narrow bars, in a raised rim"""
    pf('fs_shade',F,[(a,c,.003),(b,c,.003),(b,e,.003),(a,e,.003)],[(0,1,2,3)]); w=(b-a)/n; V=[];f=[]
    for i in range(n+1): u=a+w*i; k=len(V); q=w*.35; V+=[(u-q,c,.012),(u+q,c,.012),(u+q,e,.012),(u-q,e,.012)]; f.append((k,k+1,k+2,k+3))
    pf(m,F,V,f); ringf(m,F,a-.075,b+.075,c-.075,e+.075,[(0,0),(.012,.022),(.063,.022),(.075,.005)])
def louvre(F,a,b,c,e,n,m='fs_board'):
    pf('fs_shade',F,[(a,c,.003),(b,c,.003),(b,e,.003),(a,e,.003)],[(0,1,2,3)]); h=(e-c)/n; V=[];f=[]
    for i in range(n): v=c+h*i; k=len(V); V+=[(a,v+.004,.042),(b,v+.004,.042),(b,v+h*.86,.006),(a,v+h*.86,.006)]; f.append((k,k+1,k+2,k+3))
    pf(m,F,V,f); ringf(m,F,a-.07,b+.07,c-.07,e+.07,[(0,0),(.012,.045),(.058,.045),(.07,.012)])
def handle(F,x,z,m,k=1.):
    """lever knob on a long plate with its keyhole"""
    pf(m,F,[(x+q*.052,z+v,.012) for q,v in((-1,-.26),(1,-.26),(1,.20),(0,.25),(-1,.20))],[(0,1,2,3,4)]); P=lambda r,h:[(x+r*1.25*cos(a),z+r*.85*sin(a),h) for a in np.linspace(0,2*pi,8)[:-1]]; V=P(.022,.012)+P(.022,.10)+P(.066*k,.135)+P(.058*k,.185)+[(x,z,.20)]; pf(m,F,V,[(r*7+i,r*7+(i+1)%7,r*7+7+(i+1)%7,r*7+7+i) for r in range(3) for i in range(7)]+[(21+i,21+(i+1)%7,28) for i in range(7)]); pf('fs_shade',F,[(x-.012,z-.19,.015),(x+.012,z-.19,.015),(x+.007,z-.13,.015),(x-.007,z-.13,.015)],[(0,1,2,3)])
@piece('door_s',2.4,.4,6.45,body=(),src='white enamel after the panelling of E-89; louvre below and pierced plate above, TTSM ch. 25; the arrangement is a guess')
def _():
    for F in leafbase():
        for a,b in((.30,1.13),(1.27,2.10)): sunk('fs_trim',F,a,b,3.45,5.45,.045,.022); sunk('fs_trim',F,a,b,1.45,2.95,.045,.022)
        fret(F,.42,1.98,5.72,6.14,9,'fs_trim'); louvre(F,.42,1.98,.46,1.14,6,'fs_trim'); handle(F,2.24,3.18,'fs_nickel')
@far('door_s')
def _():
    for F in leafbase(): [pf('fs_groove',F,[(a,c,.006),(b,c,.006),(b,e,.006),(a,e,.006)],[(0,1,2,3)]) for a,b,c,e in((.42,1.98,5.72,6.14),(.42,1.98,.46,1.14))]; bodyof('fs_nickel',F,2.19,2.29,3.1,3.25,0,.16,'b')
@piece('door_t',2.4,.4,6.45,body=(),src='E Deck corridor photograph (upright slots above, plain panel, small louvre below); TTSM ch. 25')
def _():
    for F in leafbase():
        roundtop('fs_board',F,.32,2.08,3.22,6.16,.05,.024,.12); fret(F,.48,1.92,3.38,5.98,9); roundtop('fs_board',F,.32,2.08,1.24,2.86,.05,.024,.14); louvre(F,.48,1.92,.40,.92,5); handle(F,2.24,3.05,'fs_brass',.9)
@far('door_t')
def _():
    for F in leafbase(): [pf('fs_groove',F,[(a,c,.006),(b,c,.006),(b,e,.006),(a,e,.006)],[(0,1,2,3)]) for a,b,c,e in((.48,1.92,3.38,5.98),(.48,1.92,.40,.92))]; bodyof('fs_brass',F,2.19,2.29,2.95,3.12,0,.16,'b')

# ================ third class
def bunk_near(cov):
    X=3.05; Y=2.2; m='fs_dwood'; F=WY(Y,1)
    for z0,z1,z in((.60,1.80,1.70),(3.98,4.96,4.86)):
        bodyof(m,WY(Y-.09,1),-X+.05,X-.05,z0,z1,0,.09,'lr'); run(m,F,-X+.05,X-.05,[(z1-.07,0),(z1-.045,.035),(z1+.0,.04),(z1+.02,.0),(z1+.02,-.09)]); bead(m,F,-X+.05,X-.05,z0+.07,.07,.025)
        for s in(-1,1): bodyof('fs_board',W0,*sorted((s*(X-.07),s*X)),z0-.02,z1+(.30 if s<0 else .06),0,Y-.03,'')
        for s in(-1,1): x=s*(X-.72); pipe('fs_nickel',[(x+q,Y+.035,(z0+z1)/2+.02) for q in(-.21,-.17,-.06,.06,.17,.21)],np.array([.02,.075,.032,.032,.075,.02]),6)
        pf('fs_board',W0,[(-X,z0+.03,0),(X,z0+.03,0),(X,z0+.03,Y-.05),(-X,z0+.03,Y-.05)],[(0,1,2,3)])
        bed(-X+.09,X-.09,.03,Y-.10,z,z0*1.3,cov,uvt=(lambda x,y:((-1 if mir() else 1)*(y-(Y-.07)/2)/1.15,1-(x+.29)/1.725)) if cov=='fs_cover2' else None,pil='fs_check',two=False,turn_=.95,nx=11,ny=6)
    for s in(-1,1): bodyof('fs_board',W0,*sorted((s*(X+.0),s*(X+.045))),0,4.98,Y-.13,Y+.05,'b','up')
def bunk_far(cov):
    X=3.05; Y=2.2; s=-1 if mir() else 1
    for z0,z1,z in((.60,1.80,1.72),(3.98,4.96,4.88)):
        bodyof('fs_dwood',WY(Y-.09,1),-X,X,z0,z1,0,.09,'lr'); [bodyof('fs_board',W0,*sorted((q*(X-.06),q*X)),z0,z1+.15,0,Y-.03,'b') for q in(-1,1)]; f=(lambda x,y:(s*(y-(Y-.07)/2)/1.15,1-(x+.29)/1.725)) if cov=='fs_cover2' else (lambda x,y:(.5+s*(y-Y/2)/4.6,.985-(x+1.63)/6.9)); surf(cov,[[(x,y,z) for y in(0,Y-.09)] for x in(-.5,X-.06)],[[f(x,y) for y in(0,Y-.09)] for x in(-.5,X-.06)],(0,0,1)); box('fs_linen',-X+.06,-.5,.02,Y-.10,z-.1,z+.03,skip='-x,-y,-z,+y'); box('fs_check',-X+.1,-1.75,.15,Y-.2,z,z+.32,skip='-x,-y,-z')
    [bodyof('fs_board',W0,*sorted((q*X,q*(X+.045))),0,4.98,Y-.13,Y+.05,'bt') for q in(-1,1)]
for n_,c_,s_ in(('bunk_t','fs_cover','coverlet after the 1911 company type'),('bunk_tb','fs_cover2','dark cover after the same photograph')):   # deckkit.py says which rooms wear which
    piece(n_,6.2,2.3,5.3,body=[(-3.1,3.1,0,2.25,0,5.1)],src="Byron's photograph of Olympic's third class cabin; company plate; "+s_)(lambda c_=c_:bunk_near(c_)); far(n_)(lambda c_=c_:bunk_far(c_))

def lip(m,rows,up): surf(m,rows,[[(0,0)]*len(rows[0])]*len(rows),up)
@piece('ws_t',1.95,1.42,5.95,body=[(-.75,.75,0,1.42,0,4.6)],src="Byron's photograph; mahogany board, white ware and brass tap, company plate",zc=3.1)
def _():
    F=W0; BP=[(-.66,1.95),(.66,1.95)]+[(u,v) for u,v in crom([(.70,2.9),(.72,4.0),(.60,4.40),(.33,4.52),(0,4.53),(-.33,4.52),(-.60,4.40),(-.72,4.0),(-.70,2.9)],2)]; n=len(BP); m='fs_mahog'
    pf(m,F,[(*p,.10) for p in BP]+[(*p,0) for p in BP],[tuple(range(n))],'up'); pf(m,F,[(*p,.10) for p in BP]+[(*p,0) for p in BP],[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)])
    # the tank: bow-fronted, moulded lip, three rings for glasses
    q=np.linspace(-pi/2,pi/2,10); bow=lambda z,w,d,b=.10:[(w*sin(t),b+d*max(0,cos(t))**.42,z) for t in q]
    lip('fs_china',[bow(z,w,d) for z,w,d in((3.42,.34,.0),(3.42,.42,.28),(3.50,.51,.40),(3.66,.55,.45),(3.95,.60,.52),(4.04,.60,.52),(4.06,.66,.58),(4.17,.66,.58),(4.19,.62,.54),(4.19,.05,.0))],(0,1,.2))
    for u in(-.38,0,.38): turn('fs_china',[(.125,4.19),(.13,4.30),(.10,4.30)],(u,.42,0),8); tumbler(u,.42,4.20,.30)
    for u,g in((-.38,-1),(.38,1)):   # towel folded to a fan
        P=[]
        for k in range(13): a=math.radians(-76+152*k/12); w=.055*(-1)**k; P.append([(u+r*sin(a)*1.05+g*.02,.42+w*(r*2.2+.15)+r*.10,4.46+r*cos(a)-(.10*r if abs(a)>1.1 else 0)) for r in(.04,.28,.56+.03*sin(k*1.7))])
        surf('fs_towel',P,[[(.52+.018*k,.98-.3*j) for j in range(3)] for k in range(13)],(0,1,.2))
    pipe('fs_brass',[(0,.36,3.42),(0,.36,3.02),(-.02,.42,2.86)],.026,5); pipe('fs_brass',[(-.10,.42,3.14),(.10,.42,3.14)],.018,4); pipe('fs_brass',[(0,.42,3.04),(0,.42,3.24)],.018,4); turn('fs_brass',[(.045,0),(.045,.09),(0,.10)],(0,.33,3.14),6,'y')
    # the basin: a D on plan, apron and outlet
    t=np.linspace(-pi,pi,17); y0=.12
    def ell(z,w,d):
        yc=max(.72,d-w*1.02); yc=min(yc,(y0+d)/2+.1); o=[]
        for a in t: c,q=cos(a),sin(a); o.append((w*q,yc+(d-yc)*c,z) if c>=0 else (w*math.copysign(abs(q)**.55,q),yc-(yc-y0)*abs(c)**.55,z))
        return o
    lip('fs_china',[ell(z,w,d) for z,w,d in((1.40,.20,.84),(1.66,.34,.98),(1.98,.55,1.18),(2.12,.62,1.28),(2.17,.72,1.40),(2.36,.73,1.42),(2.41,.68,1.36))]+[[(w*sin(a),.80+(d-.80)*cos(a)*(1 if cos(a)>0 else .86),z) for a in t] for z,w,d in((2.37,.60,1.27),(2.12,.46,1.12),(1.97,.20,.94),(1.96,.03,.82))],(0,0,1))
    bodyof('fs_china',F,-.66,.66,2.16,2.60,0,.17,'b'); turn('fs_brass',[(.06,1.972),(0,1.985)],(0,.80,0),6); pipe('fs_brass',[(.42,.17,2.50),(.36,.44,2.40),(.24,.60,2.12)],.010,3); ball('fs_ebony',(.235,.61,2.10),.042,n=3,m=5)
    turn('fs_china',[(0,1.18),(.05,1.20),(.035,1.27),(.07,1.31),(.20,1.41)],(0,.48,0),7); bodyof('fs_board',F,-.60,.60,0,.52,0,.34,'b'); louvre(WY(.34,1),-.44,.44,.13,.38,3)
    for s in(-1,1):   # towels, one each side
        turn('fs_brass',[(.03,0),(.03,.10),(.05,.12),(0,.14)],(s*.80,.0,3.30),5,'y'); wash('fs_towel',s*.80-.07,s*.80+.07,1.34,3.34,.14,8,5,1.6,.040,lambda a,b:(.505+.24*a,.98-.96*b),flare=2.6,skew=s*.0,phase=s*.8)
    ringf(m,F,-.32,.32,4.78,5.88,[(0,0),(0,.07),(.025,.085),(.065,.055)]); pf('fs_mirror',F,[(-.26,4.84,.05),(.26,4.84,.05),(.26,5.82,.05),(-.26,5.82,.05)],[(0,1,2,3)])
@far('ws_t')
def _():
    F=W0; BP=[(-.68,1.95),(.68,1.95),(.72,4.0),(.45,4.5),(-.45,4.5),(-.72,4.0)]; pf('fs_mahog',F,[(*p,.10) for p in BP],[tuple(range(6))],'up')
    lip('fs_china',[[(x*w,.1+d*(1 if abs(x)<.9 else 0),z) for x in(-1,-.6,.6,1)] for z,w,d in((3.42,.45,.3),(4.05,.62,.5),(4.19,.64,.55))],(0,1,0)); lip('fs_china',[[(x*w,.13+d*(1 if abs(x)<.9 else .4),z) for x in(-1,-.55,.55,1)] for z,w,d in((1.35,.2,.8),(2.12,.62,1.25),(2.40,.73,1.4),(2.1,.4,1.))],(0,1,.4))
    [box('fs_towel',s*.80-.13,s*.80+.13,.08,.18,1.35,3.3,skip='-y,-z,+z,-x,+x') for s in(-1,1)]; bodyof('fs_mahog',F,-.32,.32,4.78,5.88,0,.07,'lrb'); pf('fs_mirror',F,[(-.26,4.84,.075),(.26,4.84,.075),(.26,5.82,.075),(-.26,5.82,.075)],[(0,1,2,3)]); [box('fs_towel',s*.38-.3,s*.38+.3,.3,.5,4.48,4.95,skip='-y,-z') for s in(-1,1)]

@piece('seat_t',2.0,1.25,2.95,src='folding seat in the company picture of a third class cabin (reproduced at Philippe Delaunoy\'s collection page)')
def _():
    m='fs_mahog'; r=.10; P=lambda x0,x1,z0,z1:[(x0,z0),(x1,z0)]+[(x1-r+r*cos(a),z1-r+r*sin(a)) for a in np.linspace(0,pi/2,4)]+[(x0+r+r*cos(a),z1-r+r*sin(a)) for a in np.linspace(pi/2,pi,4)]; B=P(-.95,.95,1.42,2.92); n=len(B)
    pf(m,W0,[(*p,.09) for p in B]+[(*p,0) for p in B],[tuple(range(n))]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(1,n)]); G=lambda u,v,d:(u,v,1.40+d); S=P(-.88,.88,.06,1.18); pf(m,G,[(*p,.09) for p in S]+[(*p,.0) for p in S],[tuple(range(n)),tuple(range(n,2*n))[::-1]]+[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)])
    for s in(-1,1): bodyof('fs_dark',W0,s*.74-.05,s*.74+.05,2.45,2.72,.09,.12,'b'); pipe('fs_dark',[(s*.74,.13,2.58),(s*.80,1.06,1.50)],.016,4); bodyof('fs_dark',W0,s*.70-.10,s*.70+.10,1.49,1.50,.09,.24,'lrb')
@far('seat_t')
def _(): bodyof('fs_mahog',W0,-.95,.95,1.42,2.92,0,.09,'b'); bodyof('fs_mahog',W0,-.88,.88,1.40,1.49,.06,1.18,'')

@piece('hooks_t',1.6,.24,5.6,body=(),src='dark double hooks: Byron\'s photograph and the company picture',zc=5.35)
def _(): [hook2('fs_dark',x,5.35,1.05) for x in(-.6,0,.6)]
@far('hooks_t')
def _(): [bodyof('fs_dark',W0,x-.03,x+.03,5.28,5.52,0,.12,'b') for x in(-.6,0,.6)]

@piece('lamp_t',.5,.5,0,body=(),light=[(0,0,-.95,300,LT,.14)],src='bare lamps in the third class entrance (Greenwich G10784)',ceiling=True)
def _(): turn('fs_china',[(.20,0),(.20,-.04),(.10,-.075),(.075,-.13)],(0,0,0),9); turn('fs_brass',[(.072,-.13),(.072,-.20),(.045,-.215)],(0,0,0),8); turn('fs_bulb',[(.045,-.215),(.075,-.29),(.105,-.36),(.10,-.42),(.06,-.47),(0,-.485)],(0,0,0),8)
@far('lamp_t')
def _(): turn('fs_china',[(.20,0),(.08,-.13)],(0,0,0),5); turn('fs_bulb',[(.05,-.2),(.105,-.37),(0,-.485)],(0,0,0),5)

@piece('bench_t',5.,1.85,2.9,body=[(-2.5,2.5,.1,1.8,0,1.55),(-2.5,2.5,0,.5,1.5,2.9)],src='slatted seats, Shipbuilder p. 102; form after the teak settees of the third class smoking room (Greenwich G10782)')
def _():
    m='fs_teak'
    for i in range(5): y=.42+i*.285; z=1.46+.05*abs(i-1.6)-(.02 if i==4 else 0); bodyof(m,W0,-2.48,2.48,z,z+.07,y,y+.235,'b')
    for i in range(4): z=1.72+i*.28; y=.30-.075*i; bodyof(m,W0,-2.48,2.48,z,z+.225,y,y+.065,'')
    for x in(-2.1,0,2.1):
        for p,q in(((x,.12,0),(x,.34,1.46)),((x,1.78,0),(x,1.50,1.44)),((x,.34,1.46),(x,.02,2.86)),((x,.30,1.43),(x,1.66,1.43))): bar('fs_dark',p,q,.10,.075)
        bar('fs_dark',(x,.24,.62),(x,1.64,.62),.07,.05)
@far('bench_t')
def _(): bodyof('fs_teak',W0,-2.48,2.48,1.45,1.54,.4,1.8,''); bodyof('fs_teak',W0,-2.48,2.48,1.72,2.80,.10,.30,'b'); [bodyof('fs_dark',W0,x-.05,x+.05,0,1.45,.2,1.7,'bt') for x in(-2.1,2.1)]

@piece('table_t',5.,2.2,2.5,src='third class tables, Shipbuilder p. 102; form is a guess')
def _():
    m='fs_teak'; bodyof(m,W0,-2.5,2.5,2.36,2.46,0,2.2,''); bodyof(m,W0,-2.25,2.25,2.10,2.36,.25,1.95,'bt'); [bodyof(m,W0,-2.5,2.5,2.46,2.50,a,a+.05,'b') for a in(.0,2.15)]
    for x in(-1.65,1.65): turn('fs_dark',[(.17,.16),(.10,.30),(.085,1.2),(.12,1.4),(.085,1.55),(.15,2.10)],(x,1.1,0),7); [bar('fs_dark',(x,1.1,.20),(x,1.1+s*.85,.05),.12,.10) for s in(-1,1)]; [bar('fs_dark',(x,1.1,1.95),(x,1.1+s*.80,2.12),.10,.08) for s in(-1,1)]
@far('table_t')
def _(): bodyof('fs_teak',W0,-2.5,2.5,2.1,2.50,0,2.2,'b'); [bodyof('fs_dark',W0,x-.09,x+.09,0,2.1,.95,1.25,'bt') for x in(-1.65,1.65)]

TK=lambda x,y:(.752+.245*((y*.45)%1),.51+.48*((x*.16)%1))
def ironbed(X,Y,z,seed,made=True):
    """straps, straw mattress in ticking, company blanket"""
    for y in(.02,Y-.02): bodyof('fs_iron',W0,-X,X,z-.30,z-.16,y-.02,y+.02,'b')
    for x in(-X,X): bodyof('fs_iron',W0,x-.02,x+.02,z-.30,z-.16,0,Y,'b')
    for k in range(6): x=-X+.55+k*(2*X-1.1)/5; pf('fs_iron',W0,[(x-.05,z-.17,.02),(x+.05,z-.17,.02),(x+.05,z-.17,Y-.02),(x-.05,z-.17,Y-.02)],[(0,1,2,3)])
    pf('fs_tick',W0,[(-X+.05,z-.165,.05),(X-.05,z-.165,.05),(X-.05,z-.165,Y-.05),(-X+.05,z-.165,Y-.05)],[(0,1,2,3)],lambda u,v,d:TK(u,d))
    spread('fs_tick',-X+.06,-.9,.06,Y-.06,z+.13,2,4,lambda x,y:TK(x,y),drop=.24,seed=seed,foot=False); spread('fs_blanket',-1.0,X-.05,.05,Y-.03,z+.17,8,5,lambda x,y:(.753+.244*max(0,min(1,y/(Y+.3))),.485-.475*(x+1.)/(X+.95)),drop=.36,seed=seed,wr=.028); pillow('fs_tick',-X+.62,Y/2,z+.15,1.05,Y*.82,.30,lambda a,b:(.752+.245*b,.51+.24*a),5,6,seed=seed)
@piece('bunk_iron',6.2,2.3,5.6,body=[(-3.1,3.1,0,2.25,0,5.5)],src='galvanised iron berths by Hoskins & Sewell, Shipbuilder pp. 100-102; straw mattress and blanket, TTSM ch. 34; frame form is a guess')
def _():
    X=3.04; Y=2.2; m='fs_iron'
    for x in(-X,X):
        for y in(.05,Y): pipe(m,[(x,y,0),(x,y,5.5)],.050,6); turn(m,[(.052,5.5),(.072,5.54),(.06,5.62),(0,5.65)],(x,y,0),6); turn(m,[(.09,0),(.052,.07)],(x,y,0),6)
        for z in(2.05,5.05): pipe(m,[(x,.05,z),(x,Y,z)],.034,5)
    for z,s in((1.45,.3),(4.45,2.)): ironbed(X,Y,z,s)
    pipe(m,[(-X,Y,5.12),(-.9,Y,5.12),(-.72,Y,5.02),(-.70,Y,4.30)],.030,5)
@far('bunk_iron')
def _():
    X=3.04; Y=2.2
    for x in(-X,X): [prism('fs_iron',x,y,.055,0,5.6,3,top=False) for y in(.05,Y)]
    for z in(1.45,4.45): bodyof('fs_iron',WY(Y-.03,1),-X,X,z-.30,z-.12,0,.05,'lrt'); box('fs_tick',-X,-1.,0,Y,z-.1,z+.18,skip='-y,-z'); K=lambda x,y:(.76+.1*y,.48-.115*(x+1)); surf('fs_blanket',[[(x,0,z+.20),(x,Y,z+.20),(x,Y+.01,z-.12)] for x in(-1.,X)],[[K(x,0),K(x,2.),K(x,2.3)] for x in(-1.,X)],(0,.2,1)); box('fs_tick',-X+.1,-X+1.1,.2,Y-.2,z+.16,z+.38,skip='-x,-y,-z')

@piece('partition_t',6.,.18,6.5,src='portable third class cabins, G Deck, TTSM ch. 36; the boarding is a guess',zc=3.6)
def _():
    m='fs_board'
    for x in(-2.94,2.94): bodyof(m,W0,x-.06,x+.06,0,6.5,0,.18,'b','up')
    for z0,z1 in((0,.36),(6.2,6.5)): bodyof(m,W0,-2.88,2.88,z0,z1,.015,.165,'lr')
    for s in(1,-1):
        F=WY(.09,s); pf(m,F,[(-2.88,.36,.045),(2.88,.36,.045),(2.88,6.2,.045),(-2.88,6.2,.045)],[(0,1,2,3)],'up'); V=[];f=[]
        for i in range(13): u=-2.88+5.76*(i+1)/14; k=len(V); V+=[(u-.010,.36,.048),(u+.010,.36,.048),(u+.010,6.2,.048),(u-.010,6.2,.048)]; f.append((k,k+1,k+2,k+3))
        pf('fs_groove',F,V,f)
@far('partition_t')
def _(): bodyof('fs_board',W0,-3,3,0,6.5,.03,.15,'b')

# ================ extras
@piece('mirror_t',1.4,.12,6.2,body=(),src='round-cornered glasses of the third class entrance (Greenwich G10784)',zc=5.)
def _(): glass_t(W0,0.)
@far('mirror_t')
def _(): bodyof('fs_dwood',W0,-.70,.70,3.92,6.2,0,.055,''); pf('fs_mirror',W0,[(-.61,4.01,.06),(.61,4.01,.06),(.61,6.11,.06),(-.61,6.11,.06)],[(0,1,2,3)])
@piece('can_s',.9,.5,4.95,body=(),src='nickel hot-water can on its hook, E-90',zc=4.4)
def _():
    hook2('fs_nickel',0,4.75); a=math.radians(24); c,s=cos(a),sin(a); T=lambda x,z:(x*c+z*s+.10,.17,4.62+(-x*s+z*c)); t=np.linspace(0,2*pi,9); pr=((-.80,.205),(-.72,.215),(-.68,.185),(-.22,.150),(-.18,.165),(-.12,.165),(-.10,.140),(-.05,.05))
    P=[]
    for z,r in pr: P.append([(T(r*cos(q),z)[0],.17+r*sin(q)*.95,T(r*cos(q),z)[2]) for q in t])
    lip('fs_nickel',P,(0,1,0)); KEEP.discard(CID[0]-1); pipe('fs_nickel',[T(.13,-.15),T(.24,-.05),T(.10,.10),T(-.05,.02),T(-.12,-.12)],.014,4); pipe('fs_nickel',[T(-.14,-.30),T(-.24,-.17),T(-.33,-.13)],np.array([.06,.045,.03]),5)

# ================ wall finishes
BD=.75   # depth of the bare deck beams, drawn by the deck builder every 3 ft; mouldings stop under them
def clear(L,holes,pad=0.):
    """stretches of wall at floor level between the doors and archways"""
    x=0.;o=[]
    for a,b,c,e,k in sorted(holes):
        if c>.2: continue
        if a-pad-x>.05: o.append((x,a-pad))
        x=max(x,b+pad)
    return o+[(x,L)] if L-x>.05 else o
def panels(L,H,holes,draw,rows,w0,st,pad=.46,corner=.24,minh=1.05):
    """Lays tall panels by rule: the wall is cut at each opening, every stretch gets equal bays near w0 wide with st of framing between; short panels go below and above a light; nothing where there is no room for one.
    rows: (z0,z1) from the bottom up. draw(a,b,z0,z1)"""
    def lay(a,b,z0,z1):
        w=b-a
        if w<.44 or z1-z0<minh: return
        n=max(1,round((w+st)/w0)); q=(w+st)/n
        for i in range(n): draw(a+i*q,a+i*q+q-st,z0,z1)
    x=0.; C=[]; O=[]
    for a,b,c,e,k in sorted(holes):
        p=max(0,a-pad)
        if p-x>.05: C.append((x+(corner if x<=0 else 0),p))
        x=max(x,min(L,b+pad)); O.append((max(corner,a-pad+st),min(L-corner,b+pad-st),c,e,k))
    if L-x>.05: C.append((x+(corner if x<=0 else 0),L-corner))
    for z0,z1 in rows:
        for a,b in C: lay(a,b,z0,z1)
        for a,b,c,e,k in O:
            if e+.2<=z0 or c>=z1: lay(a,b,z0,z1); continue
            if c>.2: lay(a,b,z0,min(z1,c-pad+.06))
            lay(a,b,max(z0,e+pad-.06),z1)
def casing(m,F,L,a,b,e,prof,c=0.):
    """architrave round a door or archway, or with c>0 round all four sides of a window. prof: (outwards,d) starting at the opening; squeezed where a corner is close"""
    W=prof[-1][0]; ka=min(1,a/W); kb=min(1,(L-b)/W); n=len(prof); four=c>.2; V=[]
    for i,d in prof: V+=[(a-i*ka,c-i if four else 0,d),(a-i*ka,e+i,d),(b+i*kb,e+i,d),(b+i*kb,c-i if four else 0,d)]
    f=[]
    for r in range(n-1):
        for j in range(4 if four else 3):
            if (j==0 and ka<.12) or (j==2 and kb<.12): continue
            q=(r*4+j,r*4+(j+1)%4,r*4+4+(j+1)%4,r*4+4+j); f.append(q)
    pf(m,F,V,f)
def light_(F,a,b,c,e,m='fs_trim',rim='fs_brass',n=16):
    """wooden ring and metal rim round a sidelight; the square hole in the wall is filled up to the ring"""
    w,h=(b-a)/2,(e-c)/2; x,y=(a+b)/2,(c+e)/2; r=min(w,h); T=[2*pi*(i+.5)/n for i in range(n)]; sg=lambda q:math.copysign(1,q)
    at=lambda q,sq=False:[(x+sg(cos(t))*(w-r)+(r+q)*cos(t)/(max(abs(cos(t)),abs(sin(t))) if sq else 1),y+sg(sin(t))*(h-r)+(r+q)*sin(t)/(max(abs(cos(t)),abs(sin(t))) if sq else 1)) for t in T]
    V=[(*p,0) for p in at(0)+at(0,True)]+[(x+i*w,y+j*h,0) for i,j in((1,1),(-1,1),(-1,-1),(1,-1))]; k=n//8; f=[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)]+[(n+(2*j+1)*k-1,2*n+j,n+((2*j+1)*k)%n) for j in range(4)]; pf('fs_board' if m=='fs_board' else 'fs_trim',F,V,f)
    for mm,R in((m,[(0,0),(0,.05),(.14,.055),(.18,0)]),(rim,[(-.07,-.05),(-.05,-.005),(.0,-.02)])): pf(mm,F,[(*p,d) for q,d in R for p in at(q)],[(j*n+i,j*n+n+i,j*n+n+(i+1)%n,j*n+(i+1)%n) for j in range(len(R)-1) for i in range(n)])
def grille_(F,a,b,c,e,m): pf('fs_shade',F,[(a,c,-.02),(b,c,-.02),(b,e,-.02),(a,e,-.02)],[(0,1,2,3)]); louvre(F,a,b,c,e,max(3,round((e-c)/.12)),m)
DOORC=[(0,0),(0,.05),(.17,.06),(.205,.042),(.26,0)]; DOORT=[(0,0),(0,.045),(.02,.055),(.20,.055),(.22,0)]
def openings(F,L,H,holes,prof,m,rim='fs_brass'):
    for a,b,c,e,k in holes:
        if k in('door','arch'): casing(m,F,L,a,b,min(e,H-.3),prof)
        elif k=='port': light_(F,a,b,c,e,m,rim)
        elif k=='window': casing(m,F,L,a,b,e,prof,c); bodyof(m,F,max(0,a-.30),min(L,b+.30),c-.06,c,0,.16,'')
        else: grille_(F,a,b,c,e,m)
def skirt(F,L,holes,h,pad,m='fs_black',d=.045): [run(m,F,a,b,[(0,d),(h-.02,d),(h,d-.02),(h+.012,0)]) for a,b in clear(L,holes,pad)]
def reeds(m,F,L,z,n=4,w=.080,d=.050):
    """cornice of E-89 and E-90: fine reeds under a small crown"""
    P=[(z-n*w-.10,0)]
    for i in range(n): v=z-n*w-.10+i*w; k=.02+.012*i; P+=[(v+w*.55,k+d*.7),(v+w,k+.012)]
    run(m,F,0,L,P+[(z-.09,.10),(z-.03,.15),(z,.15),(z,0)])
def bolts(m,F,P,r=.060,h=.056,n=5):
    """pan-headed rivets: short tapered studs with a flat top, as the photographs of E-89 and E-90 show them (13 triangles). n=0: plain points of 4 triangles for very large rooms"""
    if not len(P): return
    V=[];f=[]; k=n or 4; T=[(cos(t),sin(t)) for t in np.arange(k)*2*pi/k+.3]
    for u,v in P:
        i=len(V); V+=[(u+r*a,v+r*b,.001) for a,b in T]
        if n: V+=[(u+r*.70*a,v+r*.70*b,h) for a,b in T]; f+=[(i+j,i+(j+1)%k,i+k+(j+1)%k,i+k+j) for j in range(k)]+[tuple(range(i+k,i+2*k))]
        else: V+=[(u,v,h)]; f+=[(i+j,i+(j+1)%k,i+k) for j in range(k)]
    pf(m,F,V,f,lambda u,v,d:(0,0))
def switches(F,L,holes):
    """white china switch and bell push beside a cabin door (E-89 shows such rounds near the washstand)"""
    for a,b,c,e,k in holes:
        if k!='door': continue
        for u in(b+.62,a-.62):
            if .3<u<L-.3 and not any(p-.2<u<q+.2 for p,q,*_ in holes):
                for v,r in((4.35,.10),(3.98,.075)): V=[(u+r*cos(t)*q,v+r*sin(t)*q,d) for q,d in((1,0),(.86,.055)) for t in np.arange(8)*pi/4]; pf('fs_china',F,V,[(i,(i+1)%8,8+(i+1)%8,8+i) for i in range(8)]+[tuple(range(8,16))]); pf('fs_brass',F,[(u-.014,v-.03,.075),(u+.014,v-.03,.075),(u+.014,v+.03,.095),(u-.014,v+.03,.095)],[(0,1,2,3)])
                break
def rows_(H,low,top,frieze):
    """one row of panels, and a second above it on the high decks"""
    e=H-BD-frieze; return [(low,e)] if e<top+1.35 else [(low,top),(top+.32,e)]
def wall_s(F,L,H,holes):
    wallr('fs_enamel',F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); reeds('fs_trim',F,L,H-BD,4 if H>8 else 2); skirt(F,L,holes,.30,.26); openings(F,L,H,holes,DOORC,'fs_trim')
    if L>.95: panels(L,H,holes,lambda a,b,c,e:sunk('fs_trim',F,a,b,c,e),rows_(H,.62,7.35,.66),1.05,.32); switches(F,L,holes)
def fore(F): n=np.array(F(0,0,1.),float)-np.array(F(0,0,0.),float); return n[0] if abs(n[0])>.6 else 0.   # which way a fore-and-aft wall looks: +1 starboard, -1 port, 0 for a wall that runs across
def overhead(F,L,H,holes):
    """air trunk along one side of a passage, two pipes along the other, under the beams (E Deck corridor photograph)"""
    s=fore(F); z=H-BD-.04
    if s>0 and L>1.: 
        run('fs_pipe',F,.02,L-.02,[(z-.50,0),(z-.50,.52),(z-.44,.58),(z-.06,.58),(z,.52),(z,0)],'lr')
        for u in np.arange(4.,L-1,8.): run('fs_pipe',F,u-.05,u+.05,[(z-.53,0),(z-.53,.53),(z-.45,.61),(z-.05,.61),(z,.55)],'lr')
    elif s<0 and L>1.:
        for v,d,r in((z-.16,.20,.115),(z-.44,.15,.065)): pipe('fs_pipe',[F(q,v,d) for q in np.linspace(0,L,even('fs_pipe',L)+1)],r,7 if r>.1 else 5)
        for u in np.arange(3.,L-.5,6.): bodyof('fs_pipe',F,u-.04,u+.04,z-.53,z+.0,0,.045,'b'); [run('fs_pipe',F,u-.045,u+.045,[(v-r-.02,.0),(v-r-.02,d+r*.6),(v-r*.5,d+r+.02),(v+r*.5,d+r+.02),(v+r+.02,d+r*.6)]) for v,d,r in((z-.16,.20,.115),(z-.44,.15,.065))]
def rail(F,L,holes,z=3.0):
    """hand rail on brackets between the doors, turned in to the wall at its ends"""
    for a,b in clear(L,[h for h in holes if h[2]<z+.4 and h[3]>z-.4 or h[2]<.2],.40):
        a+=.2*(a<=0); b-=.2*(b>=L)
        if b-a<1.9: continue
        pipe('fs_mahlm',[F(a,z,.0),F(a+.03,z,.16)]+[F(q,z,.21) for q in np.linspace(a+.14,b-.14,even('fs_mahlm',b-a)+1)]+[F(b-.03,z,.16),F(b,z,.0)],.058,6); n=max(1,round((b-a)/4.2))
        for i in range(n): u=a+(b-a)*(i+.5)/n; pf('fs_brass',F,[(u-.05,z-.24,.012),(u+.05,z-.24,.012),(u+.05,z-.02,.012),(u-.05,z-.02,.012),(u-.02,z-.17,.012),(u+.02,z-.17,.012),(u+.02,z-.05,.21),(u-.02,z-.05,.21)],[(0,1,2,3),(4,5,6,7),(5,2,6),(3,4,7)])
def corridor(base,trim,cas,low,skirt_h):
    def wall(F,L,H,holes):
        wallr(base,F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); skirt(F,L,holes,skirt_h,.26 if cas is DOORC else .22); openings(F,L,H,holes,cas,trim); top=H-BD-.52 if H>9.2 else min(6.72,H-1.1); run(trim,F,0,L,[(top+.30,0),(top+.31,.035),(top+.40,.045),(top+.44,.0)])
        if L>.95: panels(L,H,holes,lambda a,b,c,e:roundtop(trim,F,a,b,c,e),[(low,top)] if H<=9.2 else [(low,7.0),(7.34,top)],1.25,.36,pad=.44,corner=.22)
        overhead(F,L,H,holes); rail(F,L,holes)
    return wall
def wall_wet(dado):
    """lavatories and bathrooms: white enamel, a flush dado under a capping, joints about every 3 ft (a guess: no picture)"""
    def wall(F,L,H,holes):
        wallr('fs_enamel',F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); skirt(F,L,holes,.42,.26); openings(F,L,H,holes,DOORC,'fs_trim'); run('fs_trim',F,0,L,[(H-BD-.16,0),(H-BD-.15,.03),(H-BD-.05,.07),(H-BD,.07),(H-BD,0)])
        for a,b in clear(L,[h if h[2]<.2 else (h[0],h[1],0,h[3],h[4]) for h in holes if h[2]<dado+.3],.27): run('fs_trim',F,a,b,[(dado-.10,0),(dado-.09,.025),(dado-.02,.03),(dado,.07),(dado+.04,.07),(dado+.06,.0)])
        for a,b in clear(L,holes,.26):
            n=round((b-a)/3.)
            if n>1: pf('fs_groove',F,[(u+q,v,.004) for u in np.linspace(a,b,n+1)[1:-1] for q,v in((-.008,.44),(.008,.44),(.008,dado-.10),(-.008,dado-.10))],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(n-1)])
    return wall
def plating(F,L,H,holes,step,z0,z1,strap=.24,pitch=.62,off=None):
    """lapped plates of a steel bulkhead or the ship's side: a strap every few feet with rivets down it"""
    n=max(1,round(L/step)); us=[L*(i+.5)/n for i in range(n)] if off is None else off; P=[]
    for u in us:
        cut=sorted([(c-.25,e+.25) for a,b,c,e,k in holes if a-.32<u<b+.32]); v=z0; segs=[]
        for c,e in cut:
            if c-v>.4: segs.append((v,c))
            v=max(v,e)
        if z1-v>.4: segs.append((v,z1))
        for c,e in segs: run('fs_board',lambda q,v,d,u=u:F(u-strap/2+v,q,d),c,e,[(0,0),(.0,.02),(strap,.02),(strap,0)]) if 0 else pf('fs_board',F,[(u-strap/2,c,0),(u-strap/2,c,.022),(u+strap/2,c,.022),(u+strap/2,c,0),(u-strap/2,e,0),(u-strap/2,e,.022),(u+strap/2,e,.022),(u+strap/2,e,0)],[(0,1,5,4),(1,2,6,5),(2,3,7,6)]); k=max(1,round((e-c)/pitch)); P+=[(u,c+(e-c)*(i+.5)/k) for i in range(k)]
    bolts('fs_rivet',lambda u,v,d:F(u,v,d+.021),P)
def wall_t(F,L,H,holes):
    """third class cabin after Byron: white boarding in tall round-topped panels; where there is a sidelight the wall is the bare riveted side of the ship"""
    wallr('fs_white',F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); skirt(F,L,holes,.26,.22,'fs_black',.035); openings(F,L,H,holes,DOORT,'fs_board','fs_iron'); z=H-BD
    if any(h[4]=='port' for h in holes): plating(F,L,H,holes,3.,.28,H-.05); return
    run('fs_board',F,0,L,[(z-.20,0),(z-.19,.035),(z-.08,.045),(z-.05,.09),(z,.09),(z,0)])
    if L>.95: panels(L,H,holes,lambda a,b,c,e:roundtop('fs_board',F,a,b,c,e,.045,.026,.10),rows_(H,.42,7.0,.46),1.02,.30,pad=.40,corner=.20)
def wall_tw(F,L,H,holes):
    """third class lavatories: painted steel, black skirting (a guess: no picture)"""
    wallr('fs_white',F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); skirt(F,L,holes,.50,.22); openings(F,L,H,holes,DOORT,'fs_board','fs_iron'); L>2 and plating(F,L,H,holes,6.,.52,H-.05)
def glass_t(F,u,z0=3.92,z1=6.2,w=.70):
    def rr(q,r=.17,n=3): return [(x+max(.02,r-q)*cos(t),y+max(.02,r-q)*sin(t)) for x,y,t0 in((u+w-r,z0+r,-pi/2),(u+w-r,z1-r,0),(u-w+r,z1-r,pi/2),(u-w+r,z0+r,pi)) for t in np.linspace(t0,t0+pi/2,n)]
    P=[rr(q) for q in(0,0,.04,.085,.095)]; D=(0,.055,.07,.055,.03); n=len(P[0]); pf('fs_dwood',F,[(*p,d) for R_,d in zip(P,D) for p in R_],[(k*n+i,k*n+(i+1)%n,k*n+n+(i+1)%n,k*n+n+i) for k in range(4) for i in range(n)]); pf('fs_mirror',F,[(*p,.032) for p in P[-1]],[tuple(range(n))])
def wall_te(F,L,H,holes):
    """third class entrance (Greenwich G10784): smooth white plating with upright joints, round-cornered looking glasses in dark frames on the long walls"""
    wallr('fs_white',F,0,L,0,H,[h[:4] for h in holes],sc=(4,4)); skirt(F,L,holes,.38,.22); openings(F,L,H,holes,DOORT,'fs_board','fs_iron'); J_=[]; G_=[]
    for a,b in clear(L,holes,.24):
        n=round((b-a)/5.5); us=np.linspace(a,b,n+1) if n else []; J_+=[u for u in us if .3<u<L-.3]
        if b-a>9: G_+=[(p+q)/2 for i,(p,q) in enumerate(zip(us,us[1:])) if i%2==(0 if n%2 else 1) and not any(h[0]-.9<(p+q)/2<h[1]+.9 for h in holes)]
    if J_: pf('fs_groove',F,[(u+q,v,.004) for u in J_ for q,v in((-.009,.4),(.009,.4),(.009,H),(-.009,H))],[(i*4,i*4+1,i*4+2,i*4+3) for i in range(len(J_))])
    [glass_t(F,u) for u in G_]
def headrivets(pitch,seam=5.6):
    """overhead: the top flange of each bare beam with its row of rivets, the wire casing along the web, and riveted straps on the deck plating between the beams"""
    def ceiling(x0,x1,y0,y1,H):
        G=lambda u,v,d:(u,-v,H-d); Y=[n*3. for n in range(math.ceil((y0+.1)/3),math.floor((y1-.1)/3)+1)]; big=(x1-x0)*(y1-y0)>450; k=max(1,round((x1-x0)/(pitch*(1.3 if big else 1)))); n5=0 if big else 5
        for y in Y:
            if y-.24>y0: pf('fs_trim',G,[(x0,-y,.03),(x1,-y,.03),(x1,-(y-.24),.03),(x0,-(y-.24),.03),(x1,-(y-.24),0),(x0,-(y-.24),0)],[(0,1,2,3),(3,2,4,5)]); bolts('fs_rivet',lambda u,v,d:G(u,v,d+.029),[(x0+(x1-x0)*(i+.5)/k,-(y-.125)) for i in range(k)],n=n5)
            run('fs_trim',lambda u,v,d,y=y:(u,y-d,v),x0,x1,[(H-.52,0),(H-.52,.045),(H-.40,.045),(H-.40,0)])
        E=[y0]+[q for y in Y for q in(y-.24,y+.05)]+[y1]
        for n in range(math.ceil((x0+.6)/seam),math.floor((x1-.6)/seam)+1):
            x=n*seam
            for a,b in zip(E[::2],E[1::2]):
                if b-a<.5: continue
                pf('fs_trim',G,[(x-.17,-b,0),(x-.17,-b,.025),(x+.17,-b,.025),(x+.17,-b,0),(x-.17,-a,0),(x-.17,-a,.025),(x+.17,-a,.025),(x+.17,-a,0)],[(0,1,5,4),(1,2,6,5),(2,3,7,6)]); j=max(1,round((b-a)/.5)); bolts('fs_rivet',lambda u,v,d:G(u,v,d+.024),[(x+q,-(a+(b-a)*(i+.5)/j)) for i in range(j) for q in((-.095,.095) if not big else (0,))],n=n5)
    return ceiling
BM=dict(depth=BD,mat='fs_trim'); BT=dict(depth=BD,mat='fs_board')
style('s_cabin',wall_s,'fs_tile6_red','fs_enamel',ceiling=headrivets(.55),beams=BM,lamp='lamp_scab',door='door_s',jamb='fs_trim')
style('s_cabcar',wall_s,'fs_carpdia','fs_enamel',ceiling=headrivets(.55),beams=BM,lamp='lamp_scab',door='door_s',jamb='fs_trim')     # E-43 to E-88, sold as either class: carpet instead of linoleum
style('s_corr',corridor('fs_enamel','fs_trim',DOORC,.50,.34),'fs_lino','fs_enamel',beams=BM,lamp='lamp_s',door='door_s',jamb='fs_trim')
style('s_lav',wall_wet(4.5),'fs_lavtile','fs_enamel',beams=BM,lamp='lamp_s',door='door_s',jamb='fs_trim'); style('s_bath',wall_wet(4.5),'fs_lavtile','fs_enamel',beams=BM,lamp='lamp_scab',door='door_s',jamb='fs_trim')
style('t_cabin',wall_t,'fs_linot','fs_white',ceiling=headrivets(.55),beams=BT,lamp='lamp_t',door='door_t',jamb='fs_board')
style('t_corr',corridor('fs_white','fs_board',DOORT,.46,.30),'fs_linot','fs_white',beams=BT,lamp='lamp_t',door='door_t',jamb='fs_board')
style('t_lav',wall_tw,'fs_linot','fs_white',beams=BT,lamp='lamp_t',door='door_t',jamb='fs_board')
style('t_entr',wall_te,'fs_tile_black','fs_white',ceiling=headrivets(.60),beams=BT,lamp='lamp_t',door='door_t',jamb='fs_board')
if os.environ.get('FS_TEST'):   # for my own looking only: floors at their true size, the deck beams (which the deck builder draws), and rooms with their furniture in
    SET=dict(s_cabin=[('bunk_s_82',13.,13.8,0,90,True),('ws2_s',6.4,17.,0,180,False),('sofa_s_82',0.,14.1,0,-90,False),('ward_s',13.,9.2,0,90,False),('lamp_scab',6.5,10.6,8.2,0,False),('hooks_s',9.6,17.,0,180,False),('door_s',11.02,.05,0,180,False)],
        t_cabin=[('bunk_t',13.,13.8,0,90,True),('bunk_t',0.,13.8,0,-90,False),('ws_t',6.4,17.,0,180,False),('seat_t',13.,9.,0,90,False),('lamp_t',6.5,10.6,8.2,0,False),('hooks_t',4.2,17.,0,180,False),('door_t',11.02,.05,0,180,False)],
        t_entr=[('bench_t',3.,17.,0,180,False),('table_t',7.,10.,0,0,False),('lamp_t',6.5,7.5,8.2,0,False)],c_iron=[])
    def test_(n):
        S=STYLE[n]; old=S.get('ceiling')
        def ceiling(x0,x1,y0,y1,H):
            r=REP[S['floor']]; ROOM[0]=(n,); rect(S['floor'],lambda u,v,d:(u,v,.004),x0,x1,y0,y1,sc=(r,r)); m=S['beams']['mat']
            for k in range(math.ceil((y0+.1)/3),math.floor((y1-.1)/3)+1): y=k*3.; box(m,x0,x1,y,y+.05,H-BD,H,skip='+z'); box(m,x0,x1,y-.24,y+.05,H-BD,H-BD+.05)
            if old: old(x0,x1,y0,y1,H)
            if os.environ['FS_TEST']=='2': [put(a,x0+x,y,z,t,q) for a,x,y,z,t,q in SET.get(n,[])]
        S['ceiling']=ceiling
    [test_(n) for n in('s_cabin','s_corr','s_lav','s_bath','t_cabin','t_corr','t_lav','t_entr')]
