"""Walls, floors and ceilings of the twelve staterooms fitted by H. P. Mutters and Zoon: styles p_em, p_qa, p_l6, p_od, p_do, p_ds. What is documented and what is a guess: research/rooms/period1.md. Pictures: tex_period1.py.
A style here has three parts: low() for the wall up to the frieze, top() for frieze and cornice, over() for the ceiling. make() puts them together: it finds the main room and the small lobby of the L-shaped rooms on B Deck, hangs a lintel between them, and moves the ceiling lamp to the middle of the room, where the photographs show it."""
from furn_period1 import *
from furn_period1 import _o
REP=furn.__dict__.setdefault('REP',{}) if 'furn' in globals() else __import__('furn').__dict__.setdefault('REP',{})
# ================ the trimmings sheet: rows of running ornament, top and bottom in pixels of 1024, one picture 1.06 ft along
ROW=dict(flute=(6,339),dent=(348,454),bead=(463,511),rope=(520,578),leaf=(587,655),egg=(664,761),guil=(770,886),laurel=(895,992)); REPS_=dict(flute=8,dent=12,bead=20,rope=10,leaf=16,egg=8,laurel=14,guil=4)
def norm(F,L,holes):
    """u to the right as seen from the room, whatever the caller did"""
    o,a,b,c=(np.array(F(*q),float) for q in((0,0,0),(1,0,0),(0,1,0),(0,0,1)))
    return (F,sorted(holes)) if np.dot(np.cross(a-o,b-o),c-o)>0 else ((lambda u,v,d:F(L-u,v,d)),sorted((L-h[1],L-h[0],*h[2:]) for h in holes))
ROW.update({k:(*v,420,1.) for k,v in L6B.items()}); REPS_.update(dash=8,rope=20,flut=20,arab=2); BAND=dict(dash='p1_l6_band',rope='p1_l6_band',flut='p1_l6_band',arab='p1_l6_band',line='p1_l6_line')      # rows with a sheet of their own: pixels, height of that sheet, feet along
def vrow(row,t): a,b=ROW[row][:2]; return 1-(b+(a-b)*t)/(ROW[row][2] if len(ROW[row])>2 else 1024)      # t 0 at the bottom of the row, 1 at its top
def run(m,F,u0,u1,P,row=None,k0=0.,k1=0.,rep=1.06,o=0.):
    """a straight moulding from u0 to u1 through the section P=[(d,z),...], from below upwards. row: running ornament over its whole height. k0,k1: how far the ends reach out with d, 1 at a corner that sticks out into the room"""
    s=cum(P); s=s/s[-1]; V=[];Fs=[];U=[]
    for (d0,z0),(d1,z1),t0,t1 in zip(P,P[1:],s,s[1:]):
        q=[(u0-k0*d0,z0,d0),(u1+k1*d0,z0,d0),(u1+k1*d1,z1,d1),(u0-k0*d1,z1,d1)]; i=len(V); V+=[F(*p) for p in q]; Fs.append((i,i+1,i+2,i+3)); U.append([(p[0]/rep+o,vrow(row,t)) if row in ROW else (p[0]/4,p[1]/2+p[2]/2) for p,t in zip(q,(t0,t0,t1,t1))])
    add(m,V,Fs,U)
def mould(F,P,segs,mt,mp,closed=True):
    """mitred frame round the outline P (counter-clockwise, or an open line with the frame on its left). segs: [(inset0,d0,inset1,d1,row)] from the outside in; whole ornaments fill every side"""
    P=[q for i,q in enumerate(P) if i==0 or math.dist(q,P[i-1])>1e-4]; P=P[:-1] if closed and math.dist(P[0],P[-1])<1e-4 else P; p=np.asarray(P,float); n=len(p); K=n if closed else n-1; D=np.array([p[(i+1)%n]-p[i] for i in range(K)]); l=np.linalg.norm(D,axis=1); D/=l[:,None]; N=np.c_[-D[:,1],D[:,0]]; ME=[]
    for i in range(n):
        a=N[(i-1)%K] if closed or i>0 else N[0]; b=N[i%K] if closed or i<n-1 else N[-1]; m=a+b; m/=np.linalg.norm(m)+1e-9; ME.append(m/max(.25,float(m@b)))
    for q0,d0,q1,d1,row in segs:
        V=[];Fs=[];U=[]
        for i in range(K):
            j=(i+1)%n; q=[p[i]+ME[i]*q0,p[j]+ME[j]*q0,p[j]+ME[j]*q1,p[i]+ME[i]*q1]; k=len(V); V+=[F(*x,d) for x,d in zip(q,(d0,d0,d1,d1))]; Fs.append((k,k+1,k+2,k+3))
            if row in ROW: e=REPS_[row]; sc=max(1,round(l[i]/(1.06 if len(ROW[row])<4 else ROW[row][3])*e))/e/l[i]; U.append([(float((x-p[i])@D[i])*sc,vrow(row,t)) for x,t in zip(q,(1,1,0,0))])
            else: U.append([(x[0]/4,x[1]/2) for x in q])
        add(BAND.get(row,mt) if row else mp,V,Fs,U)
def orn(m,F,u,v,px,w,d=.012,h=None,flipu=False): h=h or w*(px[3]-px[1])/(px[2]-px[0]); sheet(m,F,u-w/2,u+w/2,v-h/2,v+h/2,px,d,flipu=flipu)      # ornament with its middle at (u,v), w feet wide
def cloth_(m,F,a,b,c,e,rep,d=.006,mid=(.5,.5)):
    """wall silk in one panel, its pattern centred in the panel"""
    ru,rv=rep; u,v=(a+b)/2,(c+e)/2; rect(m,F,a,b,c,e,d,uv=((a-u)/ru+mid[0],(b-u)/ru+mid[0],(c-v)/rv+mid[1],(e-v)/rv+mid[1]))
# ================ the plan: which room is being drawn, what stands in front of a wall
_J={}
def plan():
    m=sys.modules.get('__main__'); J=getattr(m,'J',None); i=ROOM[0]
    if isinstance(J,dict) and isinstance(i,tuple) and isinstance(i[0],int) and 0<=i[0]<len(J.get('rooms',())): return J['rooms'][i[0]],J
    return None,None
def rects(r):
    """the largest rectangle of floor in a room, and what is left beside it as further rectangles: (x0,x1,y0,y1)"""
    if 'p1_rects' in r: return r['p1_rects']
    E=r['e']; X=sorted({round(v,2) for e in E for v in(e[0],e[2])}); Y=sorted({round(v,2) for e in E for v in(e[1],e[3])}); ins=lambda x,y:sum((a[1]>y)!=(a[3]>y) and x<(a[2]-a[0])*(y-a[1])/(a[3]-a[1])+a[0] for a in E)%2==1
    C={(i,j) for i in range(len(X)-1) for j in range(len(Y)-1) if ins((X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2)}; o=[]
    while C and len(o)<4:
        b=None
        for i,j in C:
            for k in range(i,len(X)-1):
                for l in range(j,len(Y)-1):
                    q={(a,c) for a in range(i,k+1) for c in range(j,l+1)}
                    if q<=C: s=(X[k+1]-X[i])*(Y[l+1]-Y[j]); b=max(b or (0,),(s,i,j,k,l))
        s,i,j,k,l=b; C-={(a,c) for a in range(i,k+1) for c in range(j,l+1)}
        if s>1.5: o.append((X[i],X[k+1],Y[j],Y[l+1]))
    r['p1_rects']=o; return o
def split(F,L):
    """parts of a wall: (u0,u1,in the lobby?,k0,k1); k 1 where the end is a corner that sticks out"""
    r,_=plan()
    if not r: return [(0.,L,False,0.,0.)]
    R_=rects(r); p=lambda u:np.array(F(u,0.,.12)[:2],float); ins=lambda q,b:b[0]-.02<q[0]<b[1]+.02 and b[2]-.02<q[1]<b[3]+.02; N=max(8,int(L*8)); w=[]
    for i in range(N):
        q=p(L*(i+.5)/N); k=next((k for k,b in enumerate(R_) if ins(q,b)),0); w.append(k)
    o=[]; s=0
    for i in range(1,N+1):
        if i==N or w[i]!=w[s]:
            snap=lambda t:min([0.,L]+[float(np.dot(np.subtract((x,y),F(0,0,0)[:2]),np.subtract(F(1,0,0)[:2],F(0,0,0)[:2]))) for b in R_ for x in b[:2] for y in b[2:]],key=lambda c:abs(c-t)); o.append([snap(L*s/N),snap(L*i/N),w[s]>0]); s=i
    inside=lambda u,d:any(ins(np.array(F(u,0.,d)[:2],float),(b[0]+.03,b[1]-.03,b[2]+.03,b[3]-.03)) for b in R_)
    ex=lambda u:abs(float(np.dot(np.subtract(F(u,0,1),F(u,0,0)),np.subtract(F(L/2+.5,0,0),F(L/2,0,0)))))>.05      # the deck builder already mitres this corner
    return [(a,b,sm,1. if a==0. and not ex(0.) and inside(-.2,-.2) else 0.,1. if b==L and not ex(L) and inside(L+.2,-.2) else 0.) for a,b,sm in o]
def axes(F,L):      # foot of the wall at u=0, unit steps along the wall and into the room, measured in its middle: near an outside corner the builder shears the wall
    q=lambda *k:np.array(F(*k)[:2],float); m=L/2; return q(0,0,0),q(m+.5,0,0)-q(m-.5,0,0),q(m,0,1)-q(m,0,0)
def fronted(F,L,zmin=4.,dmax=.8):
    """stretches of the wall hidden by furniture taller than zmin: [(u0,u1,name)]"""
    r,_=plan(); o=[]
    if not r: return o
    p0,eu,en=axes(F,L)
    for nm,x,y,z,a,mi in r['put']:
        q=LIB.get(nm); 
        if not q or q['h']<zmin: continue
        t=math.radians(a); ax,ay=np.array((cos(t),sin(t))),np.array((-sin(t),cos(t))); P=[np.array((x,y))+ax*i+ay*j-p0 for i in(-q['w']/2,q['w']/2) for j in(0,q['d'])]; u=[float(p@eu) for p in P]; d=[float(p@en) for p in P]
        if min(d)<dmax and max(d)>-.1: o.append((min(u),max(u),nm))
    return o
def free(a,b,bl): return not any(min(b,q[1])-max(a,q[0])>.1 for q in bl)
def bedwall(F,L):
    """u of the big bed's middle when it lies along this wall, and which way its head is"""
    r,_=plan()
    if not r: return None
    p0,eu,en=axes(F,L)
    for nm,x,y,z,a,mi in r['put']:
        if nm.startswith('bed4_'):
            q=np.array((x,y))-p0; t=math.radians(a); h=np.array((-cos(t),-sin(t)))*(-1 if mi else 1)
            if abs(float(q@en))<.3 and abs(float(h@eu))>.9: return float(q@eu),1 if float(h@eu)>0 else -1
# ================ putting a style together
DES={}
def make(X,**k):
    d=DES[X]
    def wall(F,L,H,holes):
        F,hs=norm(F,L,holes); c0=CID[0]; later=[]; full=[h for h in hs if h[3]>H-.3]; d['base'](F,L,H,hs)
        for a,b,sm,k0,k1 in split(F,L):
            q=[h for h in hs if h[0]<b-.05 and h[1]>a+.05]
            if b-a>.05: later+=d['low'](F,a,b,H,q,sm) or []
            for p,s in gaps_(a,b,[h for h in full if h[0]<b and h[1]>a]): d['top'](F,p,s,H,sm,k0 if p==a else 0.,k1 if s==b else 0.,q)
        KEEP.update(range(c0,CID[0]))
        for f in later: f()
        r,J=plan()
        if r and not r.get('p1_done'):
            r['p1_done']=1; old=ROOM[0]; ROOM[0]=(old[0],'x'); c0=CID[0]; R_=rects(r)
            try: odd(d,r,R_,H,k)
            finally: KEEP.update(range(c0,CID[0])); ROOM[0]=old
    def ceil(x0,x1,y0,y1,H): c0=CID[0]; d['over'](x0,x1,y0,y1,H,False); KEEP.update(range(c0,CID[0]))
    style('p_'+X,wall,ceiling=ceil,lamp='lamp_'+X,door='door_'+X,set=X,**k)
def gaps_(a,b,holes):
    o=[]; x=a
    for h in sorted(holes):
        if h[0]-x>.02: o.append((x,h[0]))
        x=max(x,h[1])
    return o+[(x,b)] if b-x>.02 else o
PLACED={('B','59'):{'tabside_od':[('tabside_od',37.23,-98.95,0.,True)],'chair_od@38.6,-96.2':[('chairarm_od',34.57,-99.03,-51.5,False)]}}      # B Deck rooms with a photograph: a piece of the plan, and what stands there instead
PLACED[('B','57')]={'taboval_do':[('taboval_do',37.6,-84.91,0.,True)],'chair_do@38.3,-84':[('chairarm_do',34.36,-85.42,-84.,False)]}
PLACED[('B','63')]={'taboval_ds':[('taboval_ds',36.75,-109.77,0.,False)],'chair_ds@38.7,-108.4':[('chairarm_ds',33.75,-109.77,-67.,False)],'chair_ds@45.82,-105.9':[('chair_ds',38.1,-111.2,40.,False)]}
def placed(r):
    """table and armchair stand where the photograph of the room shows them; in the other rooms the chair next to the table becomes the armchair the makers list for every room"""
    T=PLACED.get((DECK,str(r.get('n')))); P=r['put']; X=r.get('per')
    if T:
        o=[]
        for q in P: a=T.get(q[0]) or T.get('%s@%g,%g'%(q[0],q[1],q[2])); o+=[[n,x,y,q[3],t,m] for n,x,y,t,m in a] if a and all(b[0] in LIB for b in a) else [q]
        r['put']=o; return
    tb=[q for q in P if q[0].startswith('tab')]; ch=[q for q in P if q[0]=='chair_'+str(X)]
    if tb and ch and 'chairarm_'+str(X) in LIB:
        c=lambda q,k:np.array((q[1]-sin(math.radians(q[4]))*k,q[2]+cos(math.radians(q[4]))*k)); t=c(tb[0],.8); b=min(ch,key=lambda q:np.linalg.norm(c(q,.8)-t)); a=math.radians(b[4]); i=P.index(b); P[i]=['chairarm_'+X,b[1]+sin(a)*.38,b[2]-cos(a)*.38,*b[3:]]
def odd(d,r,R_,H,k):
    """once for each room: the lamp to the middle of the ceiling; in an L-shaped room also the ceilings, and the lintel where the lobby opens into the room"""
    placed(r)
    if not R_: return
    x0,x1,y0,y1=R_[0]; nm=(r['lamps'] or [['lamp_f',0,0,0.]])[0]; r['lamps']=[[nm[0],d['lampx'](x0,x1,r) if d.get('lampx') else (x0+x1)/2,(y0+y1)/2,0.]]+[[nm[0],(b[0]+b[1])/2,(b[2]+b[3])/2,0.] for b in R_[1:] if (b[1]-b[0])*(b[3]-b[2])>12]
    if abs(sum(abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2 for f in r['fl'] for a,b,c in f['t'])-(x1-x0)*(y1-y0))<.5: return      # a plain rectangle: the deck builder calls ceiling() itself
    for i,b in enumerate(R_): d['over'](*b,H,i>0)
    for b in R_[1:]:      # the lintel, between main room and lobby
        for x,s in((x0,-1),(x1,1)):
            if abs((b[1] if s<0 else b[0])-x)<.05:
                a,c=max(y0,b[2]),min(y1,b[3])
                if c-a>1: lintel(d,x,s,a,c,H)
def lintel(d,x,s,a,c,H,t=.42,z0=7.0):
    """a beam that closes the ceiling of the main room towards the lobby. s: the lobby lies on the side of larger (1) or smaller x"""
    A=(lambda u,v,e:(x-e,a+u,v)) if s>0 else (lambda u,v,e:(x+e,c-u,v)); B=(lambda u,v,e:(x+t+e,c-u,v)) if s>0 else (lambda u,v,e:(x-t-e,a+u,v)); L=c-a
    for F,sm in((A,False),(B,True)): F,_=norm(F,L,[]); wallr(d['mat'],F,0,L,z0,H,()); d['top'](F,0,L,H,sm,0.,0.,[])
    U=norm(lambda u,v,e:(x+s*v,a+u,z0-e),L,[])[0]; rect(d['mat'],U,0,L,0,t); d.get('soffit') and d['soffit'](U,0,L,0,t); d.get('brack') and d['brack'](norm(A,L,[])[0],L,z0,t)
def bays(a,b,door=(False,False),nw=1.28,mg=.13,pl=.46,big=5.1,md=3.27,gp=.20):
    """panels between a and b, in the widths measured in B-64: narrow (1.28) beside a door or in a corner, middling (3.27), large (5.1); a pilaster stands beside the large ones. Returns [('n'|'l',u0,u1)] and pilasters [u]"""
    x0,x1=a+mg,b-mg; w=x1-x0; o=[]; p=[]
    if w<.72: return o,p
    if w<3.9: return [('l' if w>1.7 else 'n',x0,x1)],p
    if w<5.2: o=[('n',x0,x0+nw),('l',x0+nw+gp,x1)]
    elif w<nw+pl+big+.6: p=[x0+nw+pl/2]; o=[('n',x0,x0+nw),('l',x0+nw+pl,x1)]
    elif w<9.5: o=[('n',x0,x0+nw),('l',x0+nw+gp,x0+nw+gp+md),('l',x0+nw+2*gp+md,x1)]
    else:
        o=[('n',x0,x0+nw)]; x=x0+nw
        while x1-x>big+pl+1.5: p.append(x+pl/2); o.append(('l',x+pl,x+pl+big)); x+=pl+big
        r=x1-x
        if r>5.6: p.append(x+pl/2); o.append(('l',x+pl,x+pl+r-2*pl-nw)); p.append(x1-nw-pl/2); o.append(('n',x1-nw,x1))
        else: p.append(x+pl/2); o.append(('l' if r-pl>1.7 else 'n',x+pl,x1))
    if door[1] and not door[0]: o=[(k,a+b-v,a+b-u) for k,u,v in o[::-1]]; p=[a+b-v for v in p]
    return o,p
# ================ em: Empire. Grey lacquer, laurel lattice silk (B-64, H1729)
GREY=(.624,.617,.571); IV=(.72,.71,.665)
mat('p1_em_lac',GREY,.34,lm=True,web=dict(k='enamel')); mat('p1_em_lacv',GREY,.34,web=dict(k='enamel',cut=3.3)); mat('p1_em_trim',tex='p1_em_trim.jpg',nrm='p1_trim_n.png',ns=1.,rough=.36,bakecol=GREY,web=dict(k='enamel',cut=3.3)); mat('p1_em_orn',tex='p1_em_orn.png',nrm='p1_em_orn_n.png',ns=1.,rough=.40,alpha=True,two=True,bakecol=(.77,.755,.70),web=dict(k='enamel',cut=3.))
mat('p1_em_wall',tex='p1_em_silk.jpg',nrm='p1_em_silk_n.png',ns=1.,rough=.37,lm=True,bakecol=(.265,.021,.034),web=dict(k='linen',env=1.25)); mat('p1_white',IV,.55,lm=True,web=dict(k='paint')); mat('p1_whitev',IV,.5,web=dict(k='paint',cut=3.3)); mat('p1_em_carp',tex='p1_em_carp.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=(.416,.358,.288),web=dict(k='pile')); REP['p1_em_carp']=1.4
T_='p1_em_trim'; L_='p1_em_lacv'
SILKF=[(0,0,.010,.026,None),(.010,.026,.050,.026,'bead'),(.050,.026,.056,.012,None),(.056,.012,.094,.012,None),(.094,.012,.098,.026,None),(.098,.026,.112,.026,None),(.112,.026,.117,.004,None)]
DADOF=[(0,0,.012,.018,None),(.012,.018,.030,.018,None),(.030,.018,.040,.0,None)]
def em_base(F,L,H,hs): wallr('p1_em_lac',F,0,L,0,H-.95,[h[:4] for h in hs])
def em_strip(F,u,w,z0,z1,orn_,m='p1_em_mount'):
    """pilaster strip: a shallow sunk field in a raised edge, with a drop of bell flowers at the top"""
    mould(F,R(u-w/2,u+w/2,z0,z1),[(0,0,.006,.016,None),(.006,.016,.024,.016,None),(.024,.016,.030,.002,None)],T_,L_); orn_ and orn(m,F,u,z1-.66,(756,4,844,564) if m=='p1_em_mount' else (868,4,956,564),.176,.012)
def em_low(F,a,b,H,hs,sm):
    out=[]; bl=fronted(F,b); cas=.36; doors=[h for h in hs if h[2]<.3 and h[3]<H-.3]; full=[h for h in hs if h[3]>H-.3]; wins=[h for h in hs if h[2]>=.3 and h[3]<H-.3]
    for h in doors:      # strips with drops, palmettes on top, griffins with a garland over the door
        l=min(cas,max(0.,h[0]-a)); r=min(cas,max(0.,b-h[1]))
        for u0,u1,s in((h[0]-l,h[0],-1),(h[1],h[1]+r,1)):
            if u1-u0<.30: continue
            u=(h[0]-.055-.125) if s<0 else (h[1]+.055+.125); em_strip(F,u,.25,.42,6.60,True); orn('p1_em_mount',F,u,7.015,(570,8,712,186),.27,.014)
        mould(F,[(h[1],.0),(h[1],h[3]),(h[0],h[3]),(h[0],.0)],[(-.0,.0,-.0,.03,None),(-.0,.03,-.03,.03,None),(-.03,.03,-.04,.0,None)],T_,L_,False); run(T_,F,h[0]-.02,h[1]+.02,[(.012,6.60),(.022,6.655)],'bead'); run(L_,F,h[0]-.02,h[1]+.02,[(0,6.585),(.012,6.60)]); run(L_,F,h[0]-.02,h[1]+.02,[(.022,6.655),(0,6.67)])
        c=(h[0]+h[1])/2; w=min(1.067,(h[1]-h[0])/2-.06); hh=.375; [sheet('p1_em_mount',F,min(c,c+s*w),max(c,c+s*w),6.83+hh*5/188,6.83+hh,(1,1,511,184),.014,flipu=s>0) for s in(-1,1)]; orn('p1_em_mount',F,c,7.10,(645,485,735,575),.17,.016)
    for h in wins: mould(F,R(*h[:4]),[(-.0,-.04,-.0,.03,None)],T_,L_); mould(F,[(h[0],h[2]),(h[0],h[3]),(h[1],h[3]),(h[1],h[2])],[(0,.03,.05,.03,'bead'),(.05,.03,.10,.022,None),(.10,.022,.11,0,None)],T_,L_,False); run(L_,F,h[0]-.12,h[1]+.12,[(0,h[2]-.12),(.05,h[2]-.10),(.09,h[2]-.03),(.09,h[2]),(0,h[2]+.001)])
    low=[(max(a,h[0]-(cas if h in doors else 0)),min(b,h[1]+(cas if h in doors else 0)),h) for h in sorted(doors+full)]; x=a; st=[]
    for p,q,h in low+[(b,b,None)]:
        if p-x>.04: st.append((x,p,x>a+.01,h is not None))
        x=max(x,q)
    hk=0; lit=[]
    for p,q,dl,dr in st:
        run(L_,F,p,q,[(.05,0),(.05,.30),(.035,.33),(.045,.36),(.02,.40),(0,.41)]); run(L_,F,p,q,[(0,1.99),(.028,2.02),(.028,2.045)]); run(T_,F,p,q,[(.030,2.045),(.055,2.115),(.030,2.185)],'bead'); run(L_,F,p,q,[(.028,2.185),(.028,2.21),(0,2.24)]); run(L_,F,p,q,[(0,6.77),(.018,6.775)]); run(T_,F,p,q,[(.018,6.775),(.018,6.825)],'bead'); run(L_,F,p,q,[(.018,6.825),(0,6.83)])
        W=[h for h in wins if h[0]<q and h[1]>p]; e=p
        for h in W+[None]:
            f=(h[0]-.13) if h else q; pan,pil_=bays(e,f,(dl if e==p else False,dr if f==q else False))
            for k,u,v in pan:
                mould(F,R(u,v,2.37,6.57),SILKF,T_,L_); cloth_('p1_em_wall',F,u+.112,v-.112,2.482,6.458,(5.0/12,5.1/12)); mould(F,R(u,v,.52,1.93),DADOF,T_,L_)
            for u in pil_: em_strip(F,u,.27,2.37,6.57,True,'p1_em_orn'); mould(F,R(u-.12,u+.12,.52,1.93),DADOF,T_,L_)
            if h: 
                mould(F,R(h[0]-.10,h[1]+.10,.52,1.93),DADOF,T_,L_); mould(F,R(h[0]-.10,h[1]+.10,2.37,h[2]-.16),DADOF,T_,L_); e=h[1]+.13
            # what hangs on the wall: one light and one coat hook at most
            for k,u,v in pan:
                c=(u+v)/2
                if k=='l' and v-u>3. and not sm and not W and not lit and free(c-.7,c+.7,[t for t in bl if not t[2].startswith(('bed','sofa'))]) and not any(t[2].startswith('bed4') and t[0]<c<t[1] for t in bl) and maylight(fronted(F,b,2.)): (out.append(lambda c=c:onwall('wl_em',F,c,.0,5.88)),lit.append(1))
                if k=='n' and (dl or dr) and not sm and free(u,v,bl) and not hk: coathook(F,c,5.72); hk=1
    bw=bedwall(F,b)
    if bw and not sm: basket(F,bw[0]+bw[1]*.7,3.32)
    if doors and not sm and b-a>8:
        h=doors[0]; r_=fronted(F,b,3.); s=-1 if any(t[2].startswith('bed') and abs(t[1]-h[0])<2.5 for t in r_) else 1; u=(h[0]-.19) if s<0 else (h[1]+.19); bellpush(F,u,4.72)
    return out
def coathook(F,u,v,m='ff_nick'): lathe_(m,F,u,v,[(.055,0),(.045,.016),(.02,.022)],8,1.6); tube(m,[F(u+a,v+c,d) for a,c,d in crom([(0,.10,.02),(.0,.16,.10),(.0,.27,.16)],3)],.013,5); [tube(m,[F(u+s*a,v+c,d) for a,c,d in crom([(0,-.02,.02),(.05,-.10,.07),(.09,-.08,.13),(.105,-.0,.15)],3)],.012,5) for s in(-1,1)]
def lathe_(m,F,u,v,prof,n=10,el=1.): grid(m,[[F(u+cos(a)*r,v+sin(a)*r*el,d) for r,d in prof] for a in np.linspace(0,2*pi,n+1)],[[(0,0)]*len(prof)]*(n+1))
def bellpush(F,u,v,m='p1_silver'):   # plate with four small buttons and shaped ends, beside the door by the bed
    P=[(u-.085,v-.34),(u-.05,v-.40),(u,v-.46),(u+.05,v-.40),(u+.085,v-.34),(u+.085,v+.34),(u+.05,v+.40),(u,v+.46),(u-.05,v+.40),(u-.085,v+.34)]; ring(m,F,P,[(0,.0),(.0,.022),(.012,.030)]); poly(m,F,P,.030) if 0 else brd(m,F,[tuple(np.add((u,v),np.subtract(p,(u,v))*(.88,.97))) for p in P],.0,.030,back=False,edge=False); [lathe_('p1_candle',F,u,v+k,[(.042,.030),(.040,.040),(.022,.048),(0,.050)],8) for k in(-.24,-.08,.08,.24)]
def em_top(F,a,b,H,sm,k0,k1,hs):
    """fluted frieze with a round boss over every upright, dentils, cove, leaf and bead rows, a sloping band with arabesques"""
    k=(H-7.39)/1.33; s=.32 if sm else 1.; P=lambda *q:[(d*s if d>.05 else d,7.39+(z-7.39)*k if z>7.39 else z) for d,z in q]; g=dict(k0=k0,k1=k1); doors=[h for h in hs if h[2]<.3 and h[3]<H-.3 and h[0]<b and h[1]>a]; r=[]
    ed=[]; x=a
    for h in sorted(doors)+[None]:
        f=max(a,h[0]-.36) if h else b
        if f-x>.05: r.append((x,f))
        x=min(b,h[1]+.36) if h else b
    pan=[]
    for p,q in r:
        W=[h for h in hs if h[2]>=.3 and h[0]<q and h[1]>p]; e=p
        for h in W+[None]:
            f=(h[0]-.13) if h else q
            for _,u,v in bays(e,f,(e>a+.3 and e==p,f<b-.3 and f==q))[0]: pan+=[u+.10,v-.10] if v-u>.8 else [(u+v)/2]
            e=h[1]+.13 if h else q
        B=[u for u in pan if p+.18<u<q-.18]; e=p
        for u in B+[None]:
            f=(u-.215) if u else q
            if f-e>.07: run(T_,F,e,f,[(.012,6.865),(.012,7.20)],'flute',rep=.77,o=-e/.77)
            if u: rect(L_,F,max(e,u-.215),min(q,u+.215),6.865,7.20,.012); orn('p1_em_orn',F,u,7.032,(452,292,608,448),.33,.026); e=u+.215
    run(L_,F,a,b,P((0,7.215),(.020,7.225),(.020,7.255),(.045,7.26)),**g); run(T_,F,a,b,P((.045,7.26),(.045,7.385)),'dent',**g); run(L_,F,a,b,P((.045,7.385),(.09,7.41),(.10,7.45)),**g); run(T_,F,a,b,P((.10,7.45),(.13,7.48)),'bead',**g)
    run(L_,F,a,b,P((.13,7.48),(.16,7.50),(.165,7.585),(.195,7.595),*TORUS,(.255,7.805)),**g); run(T_,F,a,b,P((.255,7.805),(.285,7.84)),'bead',**g); run(L_,F,a,b,P((.285,7.84),(.300,7.95),(.35,8.07),(.44,8.155),(.56,8.20)),**g); run(T_,F,a,b,P((.56,8.20),(.665,8.315)),'leaf',**g); run(T_,F,a,b,P((.665,8.315),(.695,8.35)),'bead',**g)
    run(L_,F,a,b,P((.695,8.35),(.705,8.355),(.905,8.585),(.915,8.59)),**g); run(T_,F,a,b,P((.915,8.59),(.95,8.63)),'bead',**g); run(L_,F,a,b,P((.95,8.63),(.99,8.645),(.99,8.73)),**g)
    if not sm and b-a>6:      # in the middle of the wall: the arabesque on the sloping band, and below it two ribbons wound slantwise round the moulding
        Z=lambda z:7.39+(z-7.39)*k; z0,z1=Z(8.375),Z(8.565); G=lambda u,v,d:F(u,z0+(z1-z0)*v,.722+(.888-.722)*v+d); c=(a+b)/2; [ribbon(F,c+q,[(d,Z(z)) for d,z in TORUS]) for q in(-.41,.41)]; orn('p1_em_orn',G,c,.5,(628,340,752,464),.24,.006,h=1.); [sheet('p1_em_orn',G,min(c+s*.16,c+s*.96),max(c+s*.16,c+s*.96),.02,.98,(440,725,872,875),.006,flipu=s<0) for s in(-1,1)]
TORUS=[(.200,7.60),(.232,7.622),(.252,7.66),(.258,7.70),(.252,7.74),(.232,7.778),(.205,7.80)]
def ribbon(F,u,P,sl=.13):
    """a flat ribbon and two cords wound slantwise round a half-round moulding"""
    s=cum(P); s=s/s[-1]
    for o,w,h in((-.105,.022,.008),(0,.085,.014),(.085,.018,.008),(.135,.018,.008)):
        f=lambda e,t,p,h_:F(u+o+e+sl*(t-.5),p[1],p[0]+h_)
        for (p,t),(q,r) in zip(zip(P,s),list(zip(P,s))[1:]):
            q4=lambda a_,ha,b_,hb:quad(L_,[f(a_,t,p,ha),f(b_,t,p,hb),f(b_,r,q,hb),f(a_,r,q,ha)],[(0,0),(.02,0),(.02,.02),(0,.02)]); q4(-w/2,h,w/2,h)
            if w>.05: q4(w/2,h,w/2,0); q4(-w/2,0,-w/2,h)
def em_over(x0,x1,y0,y1,H,sm):
    """white ceiling: ribs with a row of leaves make one great lozenge whose points touch the middle of each side; a plaster wreath round the lamp"""
    C=lambda u,v,d:(v,u,H-d); D=.32 if sm else .99
    if sm: mould(C,R(y0+D+.12,y1-D-.12,x0+D+.12,x1-D-.12),[(0,0,.015,.02,None),(.015,.02,.05,.02,'bead'),(.05,.02,.06,0,None)],T_,'p1_whitev') if min(x1-x0,y1-y0)>1.4 else None; return
    a,b,c,e=y0+D,y1-D,x0+D,x1-D; cu,cv=(a+b)/2,(c+e)/2; mould(C,[(a,cv),(cu,c),(b,cv),(cu,e)],[(0,0,.0,.05,None),(.0,.05,.025,.055,None),(.025,.055,.035,.04,None),(.035,.04,.13,.045,None),(.13,.045,.215,.015,'leaf'),(.215,.015,.222,0,None)],T_,'p1_whitev')
    for su,sv in((1,1),(1,-1),(-1,-1),(-1,1)):      # wreath in four quarters; corner fields with a thin beaded frame and a spray
        r=1.13; P=[C(cu,cv,.010),C(cu+su*r,cv,.010),C(cu+su*r,cv+sv*r,.010),C(cu,cv+sv*r,.010)]; U=[(6/1024,1-1018/1024),(300/1024,1-1018/1024),(300/1024,1-724/1024),(6/1024,1-724/1024)]; P,U=(P,U) if su*sv>0 else (P[::-1],U[::-1]); quad('p1_em_orn',P,U)
        ku,kv=(b-cu),(e-cv); T=[(cu+su*ku,cv+sv*kv),(cu+su*ku*.0,cv+sv*kv),(cu+su*ku,cv)]; T=T if np.cross(np.subtract(T[1],T[0]),np.subtract(T[2],T[0]))>0 else T[::-1]; mould(C,T,[(.16,0,.17,.018,None),(.17,.018,.205,.018,'bead'),(.205,.018,.215,0,None)],T_,'p1_whitev')
        o=np.array((cu+su*(ku-1.02),cv+sv*(kv-.86))); ax=np.array((-su*kv,sv*ku),float); ax/=np.linalg.norm(ax); ay=np.array((su,sv),float)/2**.5; ay=ay-ax*(ay@ax); ay/=np.linalg.norm(ay); w,h=.62,.36; P=[C(*(o+ax*i*w+ay*j*h),.010) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))]; U=[(425/1024,1-1022/1024),(695/1024,1-1022/1024),(695/1024,1-868/1024),(425/1024,1-868/1024)]; P,U=(P,U) if ax[0]*ay[1]-ax[1]*ay[0]>0 else (P[::-1],U[::-1]); quad('p1_em_orn',P,U)
DES['em']=dict(base=em_base,low=em_low,top=em_top,over=em_over,mat='p1_em_lacv')
make('em',floor='p1_em_carp',ceil='p1_white',jamb='p1_em_lacv')

# ================ what the five other designs share
def parts(F,a,b,H,hs):
    """openings of a stretch of wall: doors, windows, and the stretches of wall between the doors [(u0,u1,a door on the left?,on the right?)]; cas: width of the door case is taken off"""
    doors=sorted(h for h in hs if h[2]<.3 and h[3]<H-.3); full=[h for h in hs if h[3]>H-.3]; wins=[h for h in hs if h[2]>=.3 and h[3]<H-.3]
    def st(cas):
        x=a; o=[]
        for p,q in sorted([(max(a,h[0]-(cas if h in doors else 0)),min(b,h[1]+(cas if h in doors else 0))) for h in doors+full])+[(b,b)]:
            if p-x>.04: o.append((x,p,x>a+.01,p<b-.01))
            x=max(x,q)
        return o
    return doors,full,wins,st
def even(a,b,dl,dr,n=1.73,p=.47,w=3.9,mg=.12):
    """panels of a stretch of wall: a narrow one (n) beside a door, the rest in equal large ones about w wide, uprights p between them"""
    x0,x1=a+mg,b-mg; W=x1-x0
    if W<.55: return []
    if W<n+p+1.6 or not(dl or dr): k=max(1,round((W+p)/(w+p))); q=(W-p*(k-1))/k; return [('l' if q>2.2 else 'n',x0+i*(q+p),x0+i*(q+p)+q) for i in range(k)]
    r=W-n-p; k=max(1,round((r+p)/(w+p))); q=(r-p*(k-1))/k; o=[('n',x0,x0+n)]+[('l' if q>2.2 else 'n',x0+n+p+i*(q+p),x0+n+p+i*(q+p)+q) for i in range(k)]
    return o if dl else [(t,a+b-v,a+b-u) for t,u,v in o[::-1]]
def around_(pan,wins,m=.16):
    """panels cut where a window stands: [(kind,u0,u1)] left and right of it"""
    o=[]
    for t,u,v in pan:
        c=[(u,v)]
        for h in wins: c=[q for x,y in c for q in(((x,min(y,h[0]-m)),(max(x,h[1]+m),y)) if h[0]-m<y and h[1]+m>x else ((x,y),)) if q[1]-q[0]>.45]
        o+=[(t if y-x>2.2 or c==[(u,v)] else 'n',x,y) for x,y in c]
    return o
def heads(F,L):
    """where the head of a bed stands against this wall: [(u,name)]"""
    r,_=plan(); o=[]
    if not r: return o
    p0,eu,en=axes(F,L)
    for nm,x,y,z,a,mi in r['put']:
        if nm.startswith('bed'):
            t=math.radians(a); W=LIB[nm]['d'] if nm in LIB else 4.; ax=np.array((cos(t),sin(t)))*(-1 if mi else 1); ay=np.array((-sin(t),cos(t))); q=np.array((x,y))-ax*3.2+ay*W/2-p0
            if abs(float(q@en))<.6 and float(ax@en)>.9: o.append((float(q@eu),nm))
    return o
def maylight(bl):
    """one light on the wall behind the day bed, as photographed, and one more in the room"""
    r,_=plan()
    if not r or any(t[2].startswith('sofa') for t in bl): return True
    r['p1_wl']=r.get('p1_wl',0)+1; return r['p1_wl']<2
def hung(F,b,pan,bl,out,X,sm,dl,dr,st,zw,zb,zk,hook='ff_nick',mn=2.6):
    """what hangs on the wall: one light and one coat hook to a wall, a light over the head of each bed"""
    hd=heads(F,b); bd=[t for t in fronted(F,b,2.) if t[2].startswith('bed4')]
    for u,nm in hd:
        if 'bl_'+X in LIB and not sm and any(p<u<q for _,p,q in pan) and ('b',round(u)) not in st: st.append(('b',round(u))); out.append(lambda u=u:onwall('bl_'+X,F,u,.0,zb))
    for k,u,v in pan:
        c=(u+v)/2; ok=free(c-.7,c+.7,[t for t in bl if not t[2].startswith(('bed','sofa'))])
        if k=='l' and v-u>mn and not sm and 'w' not in st and ok and not any(abs(h-c)<2.6 for h,_ in hd) and not any(t[0]<c<t[1] for t in bd) and maylight(fronted(F,b,2.)): st.append('w'); out.append(lambda c=c:onwall('wl_'+X,F,c,.0,zw))
        if k=='n' and (dl or dr) and not sm and free(u,v,bl) and 'k' not in st and 1.<v-u<2.2: coathook(F,c,zk,hook); st.append('k')
def bedside(F,b,doors,sm,wide,m='p1_silver'):
    bw=bedwall(F,b)
    if bw and not sm: basket(F,bw[0]+bw[1]*.7,3.32)
    if doors and not sm and wide:
        h=doors[0]; r_=fronted(F,b,3.); s=-1 if any(t[2].startswith('bed') and abs(t[1]-h[0])<2.5 for t in r_) else 1; bellpush(F,(h[0]-.19) if s<0 else (h[1]+.19),4.72,m)
def ends(m,F,u,P,s):
    """end of a moulding that stops: section P closed towards the wall. s=-1: the left end"""
    Q=[(d,z) for d,z in P]; Q=Q+[(0,Q[-1][1]),(0,Q[0][1])]; add(m,[F(u,z,d) for d,z in Q],[tuple(range(len(Q)))],[[(d/4,z/2) for d,z in Q]])
mat('p1_wtrim',IV,.5,nrm='p1_trim_n.png',ns=1.,web=dict(k='paint',cut=3.)); mat('p1_mahw',tex='p1_mahog.jpg',rough=.19,lm=True,bakecol=(.093,.016,.005),web=dict(k='varnish'))
WT,WP='p1_wtrim','p1_whitev'
# ================ qa: Queen Anne. Polished mahogany, damask panels with cut corners (B-60, H1726)
mat('p1_qa_wall',tex='p1_qa_silk2.jpg' if QA2 else 'p1_qa_silk.jpg',nrm='p1_qa_silk_n.png',ns=1.,rough=.37,lm=True,bakecol=(.180,.086,.178) if QA2 else (.593,.409,.141),web=dict(k='linen',env=1.2)); mat('p1_qa_carp',tex='p1_qa_carp.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=(.387,.311,.186),web=dict(k='pile')); REP['p1_qa_carp']=16/12
MQ='p1_mahog'; QF=[(0,.0),(.0,.020),(.016,.036),(.042,.040),(.058,.030),(.070,.040),(.096,.034),(.112,.012)]
def qa_base(F,L,H,hs): wallr('p1_mahw',F,0,L,0,7.5,[h[:4] for h in hs])
def qa_cloth(F,u0,u1,z0,z1,mid):
    """damask in one panel; seen from the photograph the pattern stands at the same height in all of them, its axis in the middle of the panel (mid .5: palmettes, 0: the space between)"""
    P=notch(u0,u1,z0,z1,.30,.06); c=(u0+u1)/2; Q=notch(u0+.10,u1-.10,z0+.10,z1-.10,.23,.045); poly('p1_qa_wall',F,Q,.008,uvf=lambda u,v:((u-c)/2.+mid,1-(6.69-v)/2.24)); ring(MQ,F,P,QF); [sheet('p1_orn2',F,min(x,x+s*.30),max(x,x+s*.30),z1-.29,z1-.005,O2['qa_span'],.008,flipu=s<0) for x,s in((u0+.005,1),(u1-.005,-1))]
def qa_low(F,a,b,H,hs,sm):
    out=[]; bl=fronted(F,b); doors,full,wins,st=parts(F,a,b,H,hs); cas=.33; seen=[]
    for h in doors:      # case, consoles, over-door with the oval rosette, a cornice of its own that breaks forward
        l=min(cas,max(0.,h[0]-a)); r=min(cas,max(0.,b-h[1])); x0,x1=h[0]-l,h[1]+r; A=[(0,0),(0,.045),(.020,.058),(.060,.058),(.072,.040),(.150,.040),(.165,.056),(.190,.056),(.205,.0)]
        mould(F,[(h[1],0.),(h[1],h[3]),(h[0],h[3]),(h[0],0.)],[(-p,q,-p2,q2,None) for (p,q),(p2,q2) in zip(A,A[1:])],MQ,MQ,False); slab(MQ,F,x0,x1,h[3]+.17,7.30,0,.050)
        ring(MQ,F,R(h[0]+.10,h[1]-.10,h[3]+.24,7.20),[(0,.05),(.012,.072),(.030,.072),(.044,.052),(.060,.052)]); orn('p1_orn2',F,(h[0]+h[1])/2,6.97,O2['qa_oval'],.36,.056)
        for u in(x0+.14,x1-.14): slab(MQ,F,u-.12,u+.12,6.62,7.27,.05,.085); orn('p1_orn2',F,u,6.945,O2['qa_cons'],.25,.088,h=.60,flipu=u<h[0])
        C=[(.05,7.27),(.115,7.285),(.130,7.33),(.24,7.38),(.35,7.43),(.40,7.445),(.40,7.505),(.0,7.52)]; run(MQ,F,x0,x1,C); ends(MQ,F,x0,C,-1); ends(MQ,F,x1,C[::-1],1)
    for h in wins: mould(F,R(*h[:4]),[(-.0,-.04,-.0,.03,None),(0,.03,-.10,.03,None),(-.10,.03,-.12,.0,None)],MQ,MQ); run(MQ,F,h[0]-.14,h[1]+.14,[(0,h[2]-.13),(.05,h[2]-.11),(.09,h[2]-.03),(.09,h[2]),(0,h[2]+.001)])
    for p,q,dl,dr in st(cas):
        run(MQ,F,p,q,[(.045,0),(.045,.30),(.030,.33),(.040,.36),(.018,.40),(0,.41)]); run(MQ,F,p,q,[(0,2.09),(.022,2.10),(.030,2.13),(.018,2.15),(.018,2.24),(.045,2.27),(.062,2.31),(.062,2.345),(.035,2.36),(.030,2.385),(0,2.40)]); run(MQ,F,p,q,[(0,6.83),(.030,6.845),(.040,6.875),(.030,6.905),(.018,6.92)])
        all_=even(p,q,dl,dr); pan=around_(all_,wins)
        for k,u,v in pan: v-u>.95 and qa_cloth(F,u,v,2.42,6.80,.5 if v-u<2.6 else 0.); v-u>.5 and mould(F,R(u,v,.52,1.98),[(0,0,.0,.022,None),(0,.022,.014,.032,None),(.014,.032,.040,.030,None),(.040,.030,.058,.010,None),(.058,.010,.066,.0,None)],MQ,MQ)
        hung(F,b,pan,bl,out,'qa',sm,dl,dr,seen,5.62,5.45,5.55,'ff_nick')
    bedside(F,b,doors,sm,b-a>8); return out
QC=[(.018,6.92),(.018,7.08),(.050,7.10),(.060,7.135),(.095,7.16),(.185,7.225),(.265,7.31),(.275,7.355),(.325,7.375),(.340,7.41),(.340,7.45),(.02,7.46)]
def qa_top(F,a,b,H,sm,k0,k1,hs):
    """mahogany entablature, then a plain white cove; the real ceiling was lower, so the cove is drawn higher here"""
    s=.38 if sm else 1.; g=dict(k0=k0,k1=k1); doors=sorted(h for h in hs if h[2]<.3 and h[3]<H-.3 and h[0]<b and h[1]>a); x=a
    for h in doors+[None]:
        f=max(a,h[0]-.33) if h else b
        if f-x>.05: run(MQ,F,x,f,QC,None,k0 if x==a else 0.,k1 if f==b else 0.); [ends(MQ,F,e,QC if d<0 else QC[::-1],d) for e,d in((x,-1),(f,1)) if a+.01<e<b-.01]
        x=min(b,h[1]+.33) if h else b
    t=H-7.45; P=[(.01,7.45),(.02,7.45+.22*t),(.07*s+.01,7.45+.44*t),(.19*s,7.45+.64*t),(.38*s,7.45+.80*t),(.64*s,7.45+.905*t),(.94*s,7.45+.955*t),(1.16*s,7.45+.965*t)]; run(WP,F,a,b,P,**g); z=P[-1][1]; d=P[-1][0]
    run(WT,F,a,b,[(d,z),(d+.012,z-.012),(d+.10,z-.004),(d+.13,z+.018)],'leaf',**g); run(WT,F,a,b,[(d+.145,z+.014),(d+.175,z+.018)],'bead',**g); run(WP,F,a,b,[(d+.13,z+.018),(d+.145,z+.014)],**g); run(WP,F,a,b,[(d+.175,z+.018),(d+.20,H+.001)],**g)
def shaped(ha,hb,p,q,s,n=5):
    """outline of the great ceiling figure round (0,0): four long arcs, bulging towards the walls, that meet at the corners in small square steps"""
    Y=hb-q-s; X=ha-p-2*s; Q=[(ha-p*(y/Y)**2,y) for y in np.linspace(0,Y,n+1)]+[(ha-p-s,Y),(ha-p-s,Y+s)]+[(x,hb-q*(x/X)**2) for x in np.linspace(X,0,n+1)]
    return Q[:-1]+[(-x,y) for x,y in Q[::-1]][:-1]+[(-x,-y) for x,y in Q][:-1]+[(x,-y) for x,y in Q[::-1]][:-1],Q
def qa_over(x0,x1,y0,y1,H,sm):
    """white plaster: a border of leaves and beads, corner fields with a thin beaded line, and one great shaped figure of leaf ovolo, bead and egg"""
    C=lambda u,v,d:(v,u,H-d); D=.44+.20 if sm else 1.16+.20; a,b,c,e=y0+D,y1-D,x0+D,x1-D
    if min(b-a,e-c)<1.5: return
    mould(C,R(a+.10,b-.10,c+.10,e-.10),[(0,0,.008,.016,None),(.008,.016,.040,.016,'bead'),(.040,.016,.048,0,None)],WT,WP)
    if sm: return
    cu,cv=(a+b)/2,(c+e)/2; ha,hb=(b-a)/2-.30,(e-c)/2-.30; O,Q=shaped(ha,hb,min(1.35,ha*.30),min(1.35,hb*.30),.17)
    mould(C,[(cu+x,cv+y) for x,y in O],[(0,0,.0,.030,None),(0,.030,.012,.042,None),(.012,.042,.17,.075,'leaf'),(.17,.075,.182,.050,None),(.182,.050,.222,.050,'bead'),(.222,.050,.236,.030,None),(.236,.030,.34,.030,None),(.34,.030,.375,.022,'rope'),(.375,.022,.384,0,None)],WT,WP)
    m0,m1=(b-a)/2-.38,(e-c)/2-.38; K=[(x+.28,y+.28) for x,y in Q]; K=[z for z in K if z[0]<m0-.03 and z[1]<m1-.03]
    if len(K)>2:      # corner fields
        for sx,sy in((1,1),(-1,1),(-1,-1),(1,-1)): G=[(cu+sx*x,cv+sy*y) for x,y in [(m0,K[0][1]),*K,(K[-1][0],m1),(m0,m1)]]; mould(C,G if sx*sy>0 else G[::-1],[(0,0,.006,.012,None),(.006,.012,.030,.012,'bead'),(.030,.012,.036,0,None)],WT,WP)
DES['qa']=dict(base=qa_base,low=qa_low,top=qa_top,over=qa_over,mat=MQ)
make('qa',floor='p1_qa_carp',ceil='p1_white',jamb=MQ)

# ================ l6: Louis XVI. Cream lacquer with dark painted lines, garlands and pearls; silk with medallions (B-58, H1728)
mat('p1_l6_lac',CRM,.34,lm=True,web=dict(k='enamel')); mat('p1_l6_wall',tex='p1_l6_silk.jpg',nrm='p1_l6_silk_n.png',ns=1.,rough=.37,lm=True,bakecol=(.640,.495,.222),web=dict(k='linen',env=1.2)); mat('p1_l6_carp',tex='p1_l6_carp.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=(.362,.300,.180),web=dict(k='pile')); REP['p1_l6_carp']=16/12; mat('p1_l6_ceil',(.80,.76,.655),.55,lm=True,web=dict(k='paint'))
C6='p1_l6_lacv'; T6='p1_l6_trim'; B6='p1_l6_band'; N6='p1_l6_line'; O6='p1_l6_orn'
SILK6=[(0,0,.0,.014,None),(0,.014,.013,.014,'line'),(.013,.014,.046,.014,None),(.046,.014,.056,.032,None),(.056,.032,.078,.032,None),(.078,.032,.086,.012,None),(.086,.012,.122,.012,'dash'),(.122,.012,.130,.002,None)]      # round the silk: dark line, moulding, pearls
DADO6=[(0,0,.0,.012,None),(0,.012,.013,.012,'line'),(.013,.012,.036,.022,None),(.036,.022,.044,.004,None),(.080,.003,.112,.003,'dash')]
DOOR6=[(0,0,.0,.012,None),(0,.012,.013,.012,'line'),(.013,.012,.040,.024,None),(.040,.024,.048,.004,None),(.082,.004,.113,.004,'dash')]
def corners6(F,P,d=.004,s=.092):
    """thin painted line round the outline P with a small square rosette in each corner"""
    ring(N6,F,P,[(0,d),(.012,d)]); (a,c),(b,e)=P[0],P[2]; [orn(O6,F,u,v,L6O['ros'],s,d+.002) for u in(a+.010,b-.010) for v in(c+.010,e-.010)]
def l6_base(F,L,H,hs): wallr('p1_l6_lac',F,0,L,0,H-1.3,[h[:4] for h in hs])
def pan6(p,q,dl,dr,A=1.42,S_=.27,g=.15,mg=.11):
    """panels of a stretch of wall as in B-58: arched ones (a) beside a door and in the corners, square ones (l, n) between them, and on long walls narrow strips with a drop of leaves (s)"""
    x0,x1=p+mg,q-mg; W=x1-x0
    if W<.50: return []
    if W<1.12: return [('n',x0,x1)]
    if W<1.75: return [('a',x0,x1)]
    if W<4.4: return [('l' if W>2.2 else 'n',x0,x1)]
    if W<5.6: return [('l',x0,x1-A-g),('a',x1-A,x1)] if dr and not dl else [('a',x0,x0+A),('l',x0+A+g,x1)]
    if W<8.6: return [('a',x0,x0+A),('l',x0+A+g,x1-A-g),('a',x1-A,x1)]
    n=max(1,round((W-A)/(A+3.3+2*(S_+2*g)))); w=(W-A*(n+1)-2*n*(S_+2*g))/n; o=[('a',x0,x0+A)]; x=x0+A
    for i in range(n): o+=[('s',x+g,x+g+S_),('l',x+2*g+S_,x+2*g+S_+w),('s',x+3*g+S_+w,x+3*g+2*S_+w),('a',x+4*g+2*S_+w,x+4*g+2*S_+w+A)]; x+=4*g+2*S_+w+A
    return o
def silk6(F,P,u,z1,m='p1_l6_wall'):      # the axis of medallions in the middle of the panel, one of them just below its top, as photographed
    poly(m,F,P,.004,uvf=lambda x,y:((x-u)/.5+.5,1-(z1-.02-y)/(16/12)+.02))
def drop6(F,u,z1,l=1.10,w=.27,z0=None):      # narrow strip with a ribbon wreath and a drop of leaves
    z0=1.68 if z0 is None else z0; mould(F,R(u-w/2,u+w/2,z0,z1),[(0,0,.0,.012,None),(0,.012,.012,.012,'line'),(.012,.012,.026,.012,None),(.026,.012,.032,.002,None)],T6,C6); k=min(l,z1-z0-.1); orn(O6,F,u,z1-.05-k/2,L6O['drop'],k*125/672,.010)
def l6_low(F,a,b,H,hs,sm):
    out=[]; bl=fronted(F,b); doors,full,wins,st=parts(F,a,b,H,hs); cas=.36; seen=[]; z0,z1=1.68,6.76
    for h in doors:      # strips with a chain of drops, a bracket on each, over the door a garland and a row of short flutes
        l=min(cas,max(0.,h[0]-a)); r=min(cas,max(0.,b-h[1])); c=(h[0]+h[1])/2; w=h[1]-h[0]
        mould(F,[(h[1],.0),(h[1],h[3]),(h[0],h[3]),(h[0],.0)],[(-.0,.0,-.0,.024,None),(-.0,.024,-.030,.024,None),(-.030,.024,-.040,.0,None)],T6,C6,False); run(B6,F,h[0]-.0,h[1]+.0,[(.040,6.530),(.040,6.645)],'flut',rep=1.); [run(C6,F,h[0],h[1],q) for q in([(0,6.505),(.040,6.515),(.040,6.530)],[(.040,6.645),(.055,6.655),(.055,6.675),(0,6.69)])]
        mould(F,R(h[0]+.09,h[1]-.09,6.72,7.17),[(0,0,.0,.012,None),(0,.012,.012,.012,'line'),(.012,.012,.030,.012,None),(.030,.012,.036,.003,None)],T6,C6); k=min(w-.36,1.86); orn(O6,F,c,6.945,L6O['over'],k,.010,h=min(.40,k*220/936*.95))
        for u,e in((h[0]-.045-.135,l),(h[1]+.045+.135,r)):
            if e<.30: continue
            mould(F,R(u-.13,u+.13,.42,6.36),[(0,0,.0,.012,None),(0,.012,.012,.012,'line'),(.012,.012,.040,.012,None),(.040,.012,.046,.003,None),(.046,.003,.055,.003,'line')],T6,C6); orn(O6,F,u,5.78,L6O['cryst'],.135,.014,h=1.06)
            P=[(.02,6.40),(.055,6.41),(.070,6.50),(.082,6.62),(.105,6.78),(.150,6.93),(.195,7.06),(.215,7.17),(.210,7.27),(.170,7.335),(.10,7.35),(.0,7.35)]; W=[.092,.094,.092,.090,.098,.110,.120,.122,.122,.122,.120,.120]; [grid(C6,[[F(u+s*k_,z,d) for (d,z),k_ in zip(P,W)],[F(u+s*k_,z,.0) for (d,z),k_ in zip(P,W)]],[[(d/4,z/2) for d,z in P],[(0,z/2) for d,z in P]],flip=s>0) for s in(-1,1)]; t=cum(P[:10]); t/=t[-1]; X=L6O['cons']; grid(C6,[[F(u-k_,z,d) for (d,z),k_ in zip(P,W)],[F(u+k_,z,d) for (d,z),k_ in zip(P,W)]],[[(0,z/2) for d,z in P],[(.05,z/2) for d,z in P]],flip=True); grid(O6,[[F(u-k_*1.02,z,d+.006) for (d,z),k_ in zip(P[:10],W)],[F(u+k_*1.02,z,d+.006) for (d,z),k_ in zip(P[:10],W)]],[[(X[0]/1024,1-(X[3]+(X[1]-X[3])*q)/1024) for q in t],[(X[2]/1024,1-(X[3]+(X[1]-X[3])*q)/1024) for q in t]],flip=True)
    for h in wins: mould(F,R(*h[:4]),[(-.0,-.04,-.0,.03,None),(0,.03,-.07,.026,None),(-.07,.026,-.082,.026,'line'),(-.082,.026,-.10,.0,None)],T6,C6); run(C6,F,h[0]-.12,h[1]+.12,[(0,h[2]-.12),(.05,h[2]-.10),(.09,h[2]-.03),(.09,h[2]),(0,h[2]+.001)])
    for p,q,dl,dr in st(cas):
        run(C6,F,p,q,[(.045,0),(.045,.26),(.030,.29),(.018,.33),(0,.34)]); run(C6,F,p,q,[(0,1.24),(.016,1.25),(.016,1.262)]); run(N6,F,p,q,[(.016,1.262),(.016,1.276)]); run(C6,F,p,q,[(.016,1.276),(.022,1.31),(.050,1.35),(.050,1.385),(.030,1.41),(.020,1.47),(.040,1.515),(.040,1.545)]); run(N6,F,p,q,[(.040,1.545),(.036,1.560)]); run(C6,F,p,q,[(.036,1.560),(0,1.575)])
        pan=around_([t for t in pan6(p,q,dl,dr)],wins,.13)
        for k,u,v in pan:
            c=(u+v)/2; w=v-u
            if w>.44: mould(F,R(u,v,.42,1.14),DADO6 if w>.62 else DADO6[:4],T6,C6); w>.95 and corners6(F,R(u+.20,v-.20,.62,.94),.0035,.080)
            if k=='s': drop6(F,c,z1); continue
            if k=='a' and w>1.05:
                r=w/2; zc=z1-.045-r; t=np.linspace(0,pi,15); A=lambda e:[(c-r+e,z0+e),(c+r-e,z0+e)]+[(c+(r-e)*cos(x),zc+(r-e)*sin(x)) for x in t]; mould(F,A(0.),SILK6,T6,C6); silk6(F,A(.128),c,z1-.17); f=(r+.012)/312; top=zc+408*f; sheet(O6,F,c-312*f,c+312*f,top-220*f,top,L6O['crown'],.036)
                for s in(-1,1): e=r*.62; sheet(O6,F,min(c+s*r,c+s*(r-e)),max(c+s*r,c+s*(r-e)),z1-.02-e,z1-.02,L6O['span'],.006,flipu=s>0)
            elif w>.42: mould(F,R(u,v,z0,z1),SILK6,T6,C6); silk6(F,R(u+.128,v-.128,z0+.128,z1-.128),c,z1-.128)
        P2=[('n' if k=='a' else k,u,v) for k,u,v in pan if k!='s']; hung(F,b,P2,bl,out,'l6',sm,dl,dr,seen,5.95,5.55,5.30,'p1_brassd')
        for u,nm in heads(F,b): (not sm and p<u<q and ('o',round(u)) not in seen) and (seen.append(('o',round(u))),lathe_('p1_candle',F,u-.0,3.62,[(.055,.004),(.052,.018),(.030,.026),(0,.028)],12,1.35),lathe_('p1_dark',F,u,3.62,[(.014,.026),(.012,.036),(0,.038)],6))
    bedside(F,b,doors,sm,b-a>8,'p1_brassd'); return out
Q6=[(.0,6.80),(.020,6.81),(.020,6.905)]
def l6_top(F,a,b,H,sm,k0,k1,hs):
    """plain frieze between a line of pearls and a dark moulding, a cove, the flat soffit with its first gilt rope"""
    s=.40 if sm else 1.; g=dict(k0=k0,k1=k1); q=lambda *P:[(d*(s if d>.09 else 1),z) for d,z in P]; doors=sorted(h for h in hs if h[2]<.3 and h[3]<H-.3 and h[0]<b and h[1]>a); x=a
    for h in doors+[None]:      # the low lines stop at the brackets beside a door
        f=max(a,h[0]-.36) if h else b
        if f-x>.05: e=dict(k0=k0 if x==a else 0.,k1=k1 if f==b else 0.); run(C6,F,x,f,Q6,**e); run(B6,F,x,f,[(.022,6.905),(.022,6.942)],'dash',rep=1.,**e); run(C6,F,x,f,[(.020,6.942),(.0,6.955)],**e)
        x=min(b,h[1]+.36) if h else b
    run(C6,F,a,b,q((0,7.352),(.026,7.36),(.026,7.372)),**g); run(N6,F,a,b,q((.026,7.372),(.050,7.385),(.050,7.402)),**g); run(C6,F,a,b,q((.050,7.402),(.066,7.43),(.066,7.45),(.052,7.468)),**g); run(B6,F,a,b,q((.052,7.468),(.052,7.504)),'dash',rep=1.,**g); run(C6,F,a,b,q((.052,7.504),(.074,7.52),(.074,7.55),(.055,7.565)),**g)
    run(C6,F,a,b,q((.055,7.565),(.066,7.70),(.115,7.85),(.215,7.955),(.36,7.995),(.38,7.985),(.40,7.985),(.41,7.995),(.44,7.995),(.45,7.985),(.47,7.985),(.48,7.998),(1.02,7.998)),**g)
    if sm: run(C6,F,a,b,[(1.02*s,7.998),(1.02*s,H+.001)],**g); return
    L=b-a; n=max(1,round((L-2.2)/2.7)); T=lambda u,v,d:F(u,7.996-d,v)      # dark pierced ovals in the soffit, one in each corner
    for u in([a+.75] if L>3 else [])+[a+.75+(L-1.5)*i/n for i in range(1,n)]: G=norm(lambda x,y,d,u=u:T(u+x,.75+y,d),1.,[])[0]; quad(O6,[G(-.24,-.125,.004),G(.24,-.125,.004),G(.24,.125,.004),G(-.24,.125,.004)],[(L6O['oval'][0]/1024,1-L6O['oval'][3]/1024),(L6O['oval'][2]/1024,1-L6O['oval'][3]/1024),(L6O['oval'][2]/1024,1-L6O['oval'][1]/1024),(L6O['oval'][0]/1024,1-L6O['oval'][1]/1024)])
def along(C,a,b,c,e):
    """the four sides of a rectangle on C: (length, face with s along the side and w towards the middle)"""
    return [(b-a,lambda s,w,d:C(a+s,c+w,d)),(e-c,lambda s,w,d:C(b-w,c+s,d)),(b-a,lambda s,w,d:C(b-s,e-w,d)),(e-c,lambda s,w,d:C(a+w,e-s,d))]
def patch(m,F,s0,s1,w0,w1,px,d,N=1024): quad(m,[F(s0,w0,d),F(s1,w0,d),F(s1,w1,d),F(s0,w1,d)],[(px[0]/N,1-px[3]/N),(px[2]/N,1-px[3]/N),(px[2]/N,1-px[1]/N),(px[0]/N,1-px[1]/N)])
def l6_over(x0,x1,y0,y1,H,sm):
    """framed ceiling: gilt rope, a band of small arabesques between double lines, a bundle of reeds tied with dark leaves, pearls; in the middle a rose, round it twelve swags of roses"""
    C=lambda u,v,d:(v,u,H-d); D=.41 if sm else 1.02; a,b,c,e=y0+D,y1-D,x0+D,x1-D; h=H-7.998
    if min(b-a,e-c)<1.2: return
    if sm: mould(C,R(a+.12,b-.12,c+.12,e-.12),[(0,0,.0,.02,None),(0,.02,.03,.02,None),(.03,.02,.04,.0,None),(.09,.003,.10,.003,'line')],T6,'p1_whitev'); return
    k=lambda z:h*z; W_='p1_l6_lacv'
    mould(C,R(a,b,c,e),[(0,h,.030,h+.026,'rope'),(.030,h+.026,.085,h+.018,'rope'),(.085,h+.018,.100,h-.010,None),(.100,h-.010,.125,h-.020,None),(.125,h-.020,.135,k(.74),None),(.135,k(.74),.185,k(.72),None),(.185,k(.72),.215,k(.62),None),(.215,k(.62),.225,k(.56),None),(.225,k(.56),.40,k(.56),None),
        (.40,k(.56),.412,k(.56)-.012,'line'),(.412,k(.56)-.012,.455,k(.56)-.012,None),(.455,k(.56)-.012,.462,k(.56)-.026,None),(.462,k(.56)-.026,.80,k(.56)-.026,None),(.80,k(.56)-.026,.807,k(.56)-.012,None),(.807,k(.56)-.012,.845,k(.56)-.012,None),(.845,k(.56)-.012,.860,k(.56)-.012,'line'),(.860,k(.56)-.012,.905,k(.56)-.012,None),
        (.905,k(.56)-.012,.915,k(.56)+.012,None),*[q for i in range(4) for q in((.915+i*.052,k(.56)+.004,.932+i*.052,k(.56)+.022,None),(.932+i*.052,k(.56)+.022,.950+i*.052,k(.56)+.022,None),(.950+i*.052,k(.56)+.022,.967+i*.052,k(.56)+.004,None))],(1.123,k(.56)+.004,1.133,k(.56)-.012,None),(1.133,k(.56)-.012,1.160,k(.52),None),
        (1.160,k(.52),1.196,k(.50),'dash'),(1.196,k(.50),1.225,k(.47),None),(1.225,k(.47),1.25,k(.40),None),(1.25,k(.40),1.33,k(.24),None),(1.33,k(.24),1.38,k(.10),None),(1.38,k(.10),1.395,k(.10),'line'),(1.395,k(.10),1.42,k(.06),None),(1.42,k(.06),1.44,0,None)],T6,W_)
    d1=k(.56)-.026+.002
    for L,G in along(C,a,b,c,e):
        n=max(1,round((L-1.0)/1.02)); g=lambda s,w,d:G(s,w,d); w0,w1=.475,.787
        for q in(.030,.052): [rect(N6,norm(lambda u,v,d,q_=q_:g(u,v,d),L,[])[0] if 0 else G,w0+.0,L-w0,x-.004,x+.004,d1) for q_ in(0,) for x in(w0+q,w1-q)]
        for i in range(n+1):
            s=.63+(L-1.26)*i/n
            patch(O6,G,s-.155,s+.155,w0+.004,w1-.004,L6O['reed'],d1+.004)
            t=s+(L-1.26)/n/2
            if i<n: patch(O6,G,t-.075,t+.075,.925,1.115,L6O['sprig'],k(.56)+.026)
    cu,cv=(a+b)/2,(c+e)/2; f=min(1.,(min(b-a,e-c)/2-1.44-.12)/2.58); K=lambda r,n=48:[(cu+r*f*cos(t),cv+r*f*sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
    mould(C,K(1.96),[(0,.0,.012,.012,None),(.012,.012,.030,.012,'line'),(.030,.012,.050,.030,None),(.050,.030,.115,.060,'leaf'),(.115,.060,.135,.060,None),(.135,.060,.150,.040,None),(.150,.040,.186,.040,'dash'),(.186,.040,.205,.050,None),(.205,.050,.225,.034,None),(.225,.034,.238,.034,'line'),(.238,.034,.30,.014,None),(.30,.014,.31,0,None)],T6,'p1_whitev'); mould(C,K(.90,36),[(0,0,.010,.022,None),(.010,.022,.05,.030,None),(.05,.030,.075,.018,None),(.075,.018,.088,.018,'line'),(.088,.018,.12,0,None)],T6,'p1_whitev')
    X=L6O['swag']; r0,r1=2.105*f,2.475*f      # twelve swags, bent to the circle: side by side, none over the next
    for i in range(12): T_=np.linspace(2*pi*i/12,2*pi*(i+1)/12,8); grid(O6,[[C(cu+r*cos(t),cv+r*sin(t),.006) for t in T_] for r in(r0,(r0+r1)/2,r1)],[[((X[2]+(X[0]-X[2])*q/7)/1024,1-(X[1]+(X[3]-X[1])*w)/1024) for q in range(8)] for w in(0,.5,1)])
    [mould(C,R(cu+sx*((b-a)/2-1.52)-.06,cu+sx*((b-a)/2-1.52)+.06,cv+sy*((e-c)/2-1.52)-.06,cv+sy*((e-c)/2-1.52)+.06),[(0,0,.0,.016,None),(0,.016,.012,.016,'line'),(.012,.016,.018,.006,None)],T6,'p1_whitev') for sx in(-1,1) for sy in(-1,1)]
DES['l6']=dict(base=l6_base,low=l6_low,top=l6_top,over=l6_over,mat='p1_l6_lacv')
make('l6',floor='p1_l6_carp',ceil='p1_l6_ceil',jamb='p1_l6_lacv')
# ================ od: Old Dutch. Dark fumed oak: a wainscot to a man's shoulder with lion masks, patterned Utrecht velvet above it, a ceiling of beams (B-59, H1732)
mat('p1_od_oakw',tex='p1_oakd.jpg',rough=.40,lm=True,bakecol=(.069,.031,.014),web=dict(k='wood')); mat('p1_od_wall',tex='p1_od_velv.jpg',nrm='p1_od_velv_n.png',ns=1.,rough=.60,lm=True,bakecol=(.129,.105,.034),web=dict(k='pile')); mat('p1_od_carp',tex='p1_od_carp.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=(.110,.083,.033),web=dict(k='pile')); REP['p1_od_carp']=1.54
mat('p1_od_strip',(.026,.012,.006),.36,web=dict(k='wood',cut=2.6)); OK_,OW='p1_oakd','p1_od_oakw'; ODP=[(0,0),(.010,.022),(.028,.022),(.036,.004),(.145,.022),(.150,.042),(.175,.030)]
def od_pan(F,a,b,c,e):      # mitred panel: a groove, a band that rises inwards, a small raised frame, the field
    k=min(1.,(min(b-a,e-c)-.06)/.41); ring(OK_,F,R(a,b,c,e),[(q*k,d) for q,d in ODP]); q=.175*k; rect(OK_,F,a+q,b-q,c+q,e-q,.030,turn=e-c>b-a,off=_o())
def pocket_od(F,u,v,a=.40,b=.235,m='p1_lace'):
    """oval pocket of open work with a scalloped edge on the wall over the great bed, for a watch: seen in B-57 and B-59, about .82 by .50 ft"""
    n=22; k=lambda t:1+.045*abs(cos(t*7)); P=[(0,.085),(.45,.080),(.80,.045),(.90,.018),(1.,.020)]; grid(m,[[F(u+cos(t)*a*q*(k(t) if q>.95 else 1),v+sin(t)*b*q*(k(t) if q>.95 else 1),d) for q,d in P] for t in np.linspace(0,2*pi,n+1)],[[(.5+cos(t)*a*q/1.1,.5+sin(t)*b*q/1.1) for q,d in P] for t in np.linspace(0,2*pi,n+1)],flip=True)
    tube('ff_gimp_cream',[F(u+cos(t)*a*.90,v+sin(t)*b*.90,.024) for t in np.linspace(0,2*pi,19)],.010,3,cap=False); tube('ff_gimp_cream',[F(u+x,v+b*.95+y,.03) for x,y in((-.03,-.01),(-.025,.05),(0,.075),(.025,.05),(.03,-.01))],.005,3,cap=False); [lathe_('ff_linen',F,u+s*.07,v-b-.025,[(.022,.012),(.020,.034),(0,.042)],6) for s in(-1,1)]
def candle_(F,u,v,m='p1_candle'):
    """white and as slim as a candle, half a foot high, on a small foot with two horns, over the great beds of B-57 and B-59. What it was for is not known"""
    d=.055; lathe('p1_candle',[(.030,0),(.026,.03),(.021,.05),(.020,.44),(.016,.455),(0,.46)],(0,0,0),7) if 0 else grid(m,[[F(u+cos(t)*r,v+z,d-sin(t)*r) for r,z in((.030,0),(.022,.045),(.020,.44),(.012,.458),(0,.46))] for t in np.linspace(0,2*pi,8)],[[(0,0)]*5]*8)
    tube(m,crom([F(u-.105,v+.045,d),F(u-.085,v+.0,d),F(u,v-.012,d),F(u+.085,v+.0,d),F(u+.105,v+.045,d)],2),.013,5); tube(m,[F(u,v-.01,0.),F(u,v-.01,d)],.016,5,cap=False)
def grille_(F,u,v,w=1.38,h=.41,m='p1_whitev'):
    """white ventilator with upright slats over the entrance door, as in B-57 and B-59"""
    ring(m,F,R(u-w/2,u+w/2,v-h/2,v+h/2),[(0,0),(0,.030),(.012,.036),(.045,.036),(.050,.012)]); rect('p1_dark',F,u-w/2+.045,u+w/2-.045,v-h/2+.045,v+h/2-.045,.004); n=13
    for i in range(n): x=u-w/2+.05+(w-.10)*(i+.5)/n; quad(m,[F(x-.026,v-h/2+.05,.026),F(x+.022,v-h/2+.05,.010),F(x+.022,v+h/2-.05,.010),F(x-.026,v+h/2-.05,.026)],[(0,0),(.02,0),(.02,.2),(0,.2)])
def entrance(F,hs,sm,z=7.31):      # in the lobby, over the door that leads to the passage
    r,J=plan()
    if not(r and sm): return
    for h in hs:
        if h[2]<.3 and h[3]<7.:
            p=np.array(F((h[0]+h[1])/2,0.,0.)[:2],float); q=min(J.get('doors',()),key=lambda q:np.linalg.norm((np.array(q['pa'],float)+np.array(q['pb'],float))/2-p),default=None)
            if q is None or np.linalg.norm((np.array(q['pa'],float)+np.array(q['pb'],float))/2-p)>1.5: continue
            if any(q[k]<0 or str(J['rooms'][q[k]].get('st','')).startswith(('f_corr','s_','c_corr')) for k in('a','b')): grille_(F,(h[0]+h[1])/2,z)
def od_up(F,u,k,case=False):
    """carved upright: lion mask, three pegs, a scrap of strapwork with a drop hanging into the flutes; k half its width"""
    d=.070 if case else .050; z1=7.14 if case else 4.54; slab(OK_,F,u-k,u+k,.0,z1,0,d,turn=True); slab(OK_,F,u-k-.012,u+k+.012,0,.36,0,d+.018); a,b=u-k+.03,u+k-.03; e=d+.004; m=4.45
    if case: [flutes(F,a,b,p,q,e) for p,q in((.42,2.34),(2.40,4.05),(4.86,5.60),(5.66,6.20))]; slab(OK_,F,u-k-.004,u+k+.004,4.10,4.80,0,d+.022,turn=True); carve(F,u,5.86,'od_pend',.105,e+.012,h=.52); carve(F,u,6.355,'od_strap',2*k-.03,e+.004); carve(F,u,6.93,'od_lion',.345,d+.028)
    else: [flutes(F,a,b,p,q,e) for p,q in((.42,2.52),(2.58,3.12),(3.27,3.94))]; rect('p1_od_strip',F,u-k,u+k,3.15,3.24,d+.002); carve(F,u,3.70,'od_pend',.095,e+.012,h=.47); carve(F,u,4.055,'od_strap',2*k-.03,e+.004); carve(F,u,4.42,'od_lion',.345,d+.028)
def od_base(F,L,H,hs): q=[h[:4] for h in hs]; wallr(OW,F,0,L,0,4.66,q); wallr(OW,F,0,L,7.30,H,q)
CAP=[(0,4.525),(.026,4.535),(.036,4.560),(.026,4.580),(.055,4.600),(.105,4.635),(.105,4.690),(0,4.705)]
def od_low(F,a,b,H,hs,sm):
    out=[]; bl=fronted(F,b); hid=fronted(F,b,6.); doors,full,wins,st=parts(F,a,b,H,hs); cas=.335; seen=[]; bw=bedwall(F,b); hid=[t for t in hid if not t[2].startswith('bed')]
    for h in doors:      # case: two uprights, a plain frieze with a flat panel, dentils and a small cornice over the whole
        l=min(cas,max(0.,h[0]-a)); r=min(cas,max(0.,b-h[1])); x0,x1=h[0]-l,h[1]+r; slab(OK_,F,x0,x1,h[3],7.34,0,.030)
        O=[(h[1],0.),(h[1],h[3]),(h[0],h[3]),(h[0],0.)]; mould(F,O,[(0,0,0,.045,None),(0,.045,-.022,.060,None),(-.022,.060,-.045,.030,None)],OK_,OK_,False)
        for u,w in((h[0]-.045-(l-.045)/2,(l-.045)/2),(h[1]+.045+(r-.045)/2,(r-.045)/2)): w>.05 and od_up(F,u,w,True)
        p,q=h[0]-.04,h[1]+.04; run(OK_,F,p,q,[(.030,h[3]+.045),(.055,h[3]+.06),(.075,h[3]+.10),(.060,h[3]+.15),(.030,h[3]+.17)]); ring(OK_,F,R(p+.10,q-.10,6.74,6.97),[(0,.030),(.010,.046),(.026,.046),(.036,.032)]); run('p1_od_run',F,p,q,[(.055,7.03),(.055,7.115)],'dent')
        C=[(.030,7.12),(.095,7.135),(.115,7.18),(.20,7.235),(.250,7.275),(.250,7.335),(0,7.35)]; run(OK_,F,x0,x1,C); ends(OK_,F,x0,C,-1); ends(OK_,F,x1,C[::-1],1)
    for h in wins: mould(F,R(*h[:4]),[(0,-.04,0,.050,None),(0,.050,-.012,.062,None),(-.012,.062,-.12,.050,None),(-.12,.050,-.14,.0,None)],OK_,OK_); run(OK_,F,h[0]-.15,h[1]+.15,[(0,h[2]-.15),(.055,h[2]-.13),(.095,h[2]-.03),(.095,h[2]),(0,h[2]+.001)])
    for p,q,dl,dr in st(cas):
        cu=(p+q)/2; X=sorted({p,q,*[min(max(x,p),q) for h in wins for x in h[:2]]})      # velvet, without a joint from corner to door
        for x,y in zip(X,X[1:]):
            h=next((h for h in wins if h[0]<(x+y)/2<h[1]),None); [rect('p1_od_wall',F,x,y,z0,z1,.004,uv=((x-cu)/2.25+.5,(y-cu)/2.25+.5,1-(7.31-z0)/1.692,1-(7.31-z1)/1.692)) for z0,z1 in(((4.66,h[2]),(h[3],7.33)) if h else ((4.66,7.33),)) if z1-z0>.02]
        run(OK_,F,p,q,[(.040,0),(.040,.29),(.026,.33),(0,.35)]); 
        low=[h for h in wins if h[2]-.15<4.70]; X=[p]+[v for h in low for v in(h[0]-.14,h[1]+.14)]+[q]; [run(OK_,F,x,y,CAP) for x,y in zip(X[::2],X[1::2]) if y-x>.05]; X=[p]+[v for h in low if h[2]-.15<4.22 for v in(h[0]-.14,h[1]+.14)]+[q]; [run(OK_,F,x,y,[(0,4.150),(.016,4.165),(.016,4.198),(0,4.212)]) for x,y in zip(X[::2],X[1::2]) if y-x>.05]
        w=q-p; onbed=bw and p<bw[0]<q; n=max(1,round(w/2.43)); B=[p+w*i/n for i in range(n+1)]
        if onbed: k=max(1,round(w/1.13)); g=.20; pw=(w-g*(k+1))/k; cells=[(p+g+i*(pw+g),p+g+i*(pw+g)+pw) for i in range(k)]
        else:
            cells=[]
            for i in range(n):
                x,y=B[i]+(.14 if i else 0.),B[i+1]-(.14 if i<n-1 else 0.); k=max(1,round((y-x-.2)/.95)); g=.20; pw=(y-x-g*(k+1))/k; cells+=[(x+g+j*(pw+g),x+g+j*(pw+g)+pw) for j in range(k)]
            [od_up(F,u,.14) for u in B[1:-1] if not any(h[0]-.3<u<h[1]+.3 for h in wins) and not any(t[0]<u-.2 and u+.2<t[1] for t in hid)]
        G_=[p]+[v for c in cells for v in c]+[q]; [rect(OK_,F,x,y,.35,4.15,.0025,turn=True,off=_o()) for x,y in zip(G_[::2],G_[1::2]) if y-x>.03 and not any(h[0]-.14<y and x<h[1]+.14 and h[2]<4.2 for h in wins)]
        for x,y in cells:
            if y-x<.34 or any(t[0]<x and y<t[1] for t in hid): continue
            od_pan(F,x,y,.50,3.10); rect('p1_od_strip',F,x-.03,y+.03,3.15,3.24,.002)
            if not any(h[0]-.15<y and x<h[1]+.15 and h[2]<4.2 for h in wins): od_pan(F,x,y,3.29,4.02)
        c=p+(5.05-cas) if dl and w>7 else q-(5.05-cas) if dr and w>7 else cu
        if wins: c=max(zip([p]+[h[1] for h in wins],[h[0] for h in wins]+[q]),key=lambda t:t[1]-t[0]); c=(c[0]+c[1])/2
        pan=[('l',c-2,c+2),('z',p,q)]; k0=len(out); hung(F,b,pan,bl,out,'od',sm,dl,dr,seen,5.42,5.02,5.5)
        if len(out)>k0 and w>7 and not wins:      # beside the light a brass socket on the rail, its flex running down behind the day bed
            u=c+(.92 if dl else -.92); [lathe_('ff_brass',F,u+k,4.375,[(.050,.012),(.047,.030),(.030,.040),(0,.044)],10) for k in(-.13,.13)]; slab('ff_brass',F,u-.13,u+.13,4.345,4.405,.010,.026); lathe_('p1_candle',F,u,4.375,[(.040,.026),(.038,.075),(.020,.085),(0,.085)],8); tube('p1_flex',[F(u+x,z,d) for x,z,d in crom([(0,4.375,.09),(.02,4.33,.14),(.06,4.10,.11),(.10,3.3,.06),(.07,2.4,.07),(.10,1.5,.05)],3)],.011,3,cap=False)
    if bw and not sm: pocket_od(F,bw[0]-bw[1]*.25,3.55); candle_(F,bw[0]+bw[1]*1.4,4.90)
    entrance(F,hs,sm,7.62)
    if doors and not sm and b-a>8:
        h=doors[0]; r_=fronted(F,b,3.); s=-1 if any(t[2].startswith('bed') and abs(t[1]-h[0])<2.5 for t in r_) else 1; u0=(h[0]-.19) if s<0 else (h[1]+.19); bellpush(lambda u,v,d:F(u0+(u-u0)*.80,4.45+(v-4.45)*.72,d*.8+.093),u0,4.45,'ff_brass')
    return out
mat('p1_flex',(.30,.20,.08),.8,web=dict(k='cloth',cut=1.6))
ODC=[(0,7.44),(.135,7.45),(.135,7.50),(.165,7.52),(.175,7.56),(.235,7.61),(.30,7.67),(.335,7.72),(.335,7.76),(.375,7.785),(.375,7.835),(.280,7.845),(.265,7.88),(.265,7.90),(.250,7.915),(.250,8.305)]
def od_top(F,a,b,H,sm,k0,k1,hs):
    """wedge-shaped brackets on the velvet, the cornice, and the outermost beam of the ceiling with its pegs"""
    run(OK_,F,a,b,ODC,None,k0,k1); w=b-a; n=max(1,round(w/.42)); V=[];Fs=[];U=[]
    for i in range(n):
        u=a+w*(i+.5)/n; j=len(V); V+=[F(u+x,z,d) for x in(-.10,.10) for z,d in((7.31,.004),(7.31,.024),(7.45,.120),(7.45,.004))]; Fs+=[(j,j+4,j+5,j+1),(j+1,j+5,j+6,j+2),(j,j+1,j+2,j+3),(j+4,j+7,j+6,j+5)]; U+=[[(u/4,.1),(u/4+.05,.1),(u/4+.05,.12),(u/4,.12)],[(u/4,.12),(u/4+.05,.12),(u/4+.05,.20),(u/4,.20)]]+[[(u/4,.1),(u/4+.01,.1),(u/4+.03,.17),(u/4,.17)]]*2
    add(OK_,V,Fs,U); n=max(1,round(w/1.65)); [dot6(OK_,F,a+w*(i+.5)/n,8.08,.017) if 0 else lathe_(OK_,F,a+w*(i+.5)/n,8.08,[(.017,.250),(.013,.262),(0,.266)],6) for i in range(n)]
mat('p1_od_ceil',IV,.55,lm=True,web=dict(k='paint'))
def od_over(x0,x1,y0,y1,H,sm):
    """white plaster between small joists that run across the room, and stout beams along it with an inlaid line that ends in two linked diamonds"""
    e=.245; C=lambda u,v,d:(v,u,H-d); rect('p1_od_ceil',C,y0+e,y1-e,x0+e,x1-e,H-8.30); zp,zj,zb=8.305,8.12,7.98; cx=(x0+x1)/2; W=x1-x0
    n=max(1,round((y1-y0-2*e)/1.65)); Y=[y0+e+(y1-y0-2*e)*i/n for i in range(1,n)]; X=[cx]+([cx+s*4.6 for s in(-1,1)] if W/2-4.6>.9 else [cx+s*(W/2+0.) for s in()]); X=sorted(X); P=[(-.105,zp),(-.105,zj+.045),(-.085,zj+.035),(-.080,zj),(.080,zj),(.085,zj+.035),(.105,zj+.045),(.105,zp)]; B=[(-.18,zp),(-.18,zb+.075),(-.150,zb+.060),(-.140,zb),(.140,zb),(.150,zb+.060),(.18,zb+.075),(.18,zp)]
    E=[x0+e]+[v for x in X for v in(x-.16,x+.16)]+[x1-e]
    for y in Y: [sweep(OK_,[(p,y,0),(q,y,0)],P,caps=False) for p,q in zip(E[::2],E[1::2])]
    for x in X:
        sweep(OK_,[(x,y0+e,0),(x,y1-e,0)],B,caps=False); G=lambda u,v,d,x=x:(x+v,u,zb-d); a,b=y0+e+.62,y1-e-.62; [rect('p1_ebon',G,a-.62+.08,b+.62-.08,s*.085-.004,s*.085+.004,.0015) for s in(-1,1)]
        for u in(a,b): [ring('p1_ebon',G,[(u+k-.115,0),(u+k,-.062),(u+k+.115,0),(u+k,.062)],[(0,.002),(.007,.002)]) for k in(-.055,.055)]
DES['od']=dict(base=od_base,low=od_low,top=od_top,over=od_over,mat=OK_,brack=lambda F,L,z,t:[carve(F,u+q*.30,z-.178,'od_scr',.60,-t/2,flipu=q>0) for u,q in((0,1),(L,-1))])
make('od',floor='p1_od_carp',ceil='p1_white',jamb=OK_)
# ================ do and ds: Modern Dutch. A wainscot of small and tall panels, each laid with four pieces of veneer in a dark cross band; above it plain velvet framed in interlaced braid with square knots where the bands meet; a panelled ceiling (B-57, H1724; B-63)
for X_,w_,c_,v_,vc_,k_,kc_ in(('do','p1_oak.jpg',(.520,.308,.116),'p1_do_velv.jpg',(.040,.058,.030),'p1_do_carp.jpg',(.074,.072,.034)),('ds','p1_syc.jpg',(.463,.430,.358),'p1_ds_velv.jpg',(.058,.085,.096),'p1_ds_carp.jpg',(.305,.304,.253))):
    mat(f'p1_{X_}_oakw',tex=w_,rough=.26,lm=True,bakecol=c_,web=dict(k='wood')); mat(f'p1_{X_}_wall',tex=v_,nrm='p1_nap_n.png',ns=1.,rough=.80,lm=True,bakecol=vc_,web=dict(k='pile')); mat(f'p1_{X_}_carp',tex=k_,nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=kc_,web=dict(k='pile')); REP[f'p1_{X_}_carp']=1.
mat('p1_md_knot',tex='p1_orn2.png',nrm='p1_orn2_n.png',ns=1.,rough=.62,alpha=True,two=True,bakecol=(.60,.46,.24),web=dict(k='cloth',cut=1.5,sharp=80)); mat('p1_md_sten',tex='p1_orn2.png',rough=.8,alpha=True,two=True,bakecol=(.30,.23,.075),web=dict(k='paint',cut=2.)); mat('p1_md_tint',(.47,.43,.295),.6,lm=True,web=dict(k='paint')); mat('p1_ds_tint',(.47,.46,.405),.6,lm=True,web=dict(k='paint')); mat('p1_md_line',(.115,.095,.045),.7,web=dict(k='paint',cut=2.6)); mat('p1_ds_line',(.075,.060,.040),.7,web=dict(k='paint',cut=2.6))
O2.update(md_scroll=(0,566,1024,622),md_lun=(0,628,1024,718),md_edge=(0,724,1024,760),md_plaq=(560,770,845,896),md_strap=(560,904,860,1020),md_med=(870,770,1016,916),ds_sq=(870,924,950,1004))
def braid_(F,u0,v0,u1,v1,d=.013,w=None,o=0.):
    """interlaced braid of B-57 and B-63 on the wall, along the line from (u0,v0) to (u1,v1), which runs down its middle"""
    a,b=PASS['inter']; w=(w or PH['inter'])/2; L=math.hypot(u1-u0,v1-v0); t=np.array((u1-u0,v1-v0))/L; n=np.array((-t[1],t[0]))*w; p,q=np.array((u0,v0)),np.array((u1,v1)); quad('p1_pass',[F(*(p-n),d),F(*(q-n),d),F(*(q+n),d),F(*(p+n),d)],[(o,1-b/1024),(o+L/1.06,1-b/1024),(o+L/1.06,1-a/1024),(o,1-a/1024)])
def knot_(F,u,v,w=.225): sheet('p1_md_knot',F,u-w/2,u+w/2,v-w/2,v+w/2,O2['md_ros'],.018)
def vsheet(m,F,u0,u1,v0,v1,px,d,N=1024): a,b,c,e=px[0]/N,px[2]/N,1-px[3]/N,1-px[1]/N; quad(m,[F(u0,v0,d),F(u1,v0,d),F(u1,v1,d),F(u0,v1,d)],[(b,c),(b,e),(a,e),(a,c)])      # a part of the sheet turned upright, its left end at the top
CASM=[(0,0),(0,.044),(.022,.050),(.034,.062),(.056,.062),(.064,.046),(.094,.046),(.106,.026),(.132,.026),(.144,.046),(.166,.046),(.178,.026),(.204,.026),(.216,.046),(.238,.046),(.250,.026),(.276,.026),(.288,.046),(.318,.046),(.326,.060),(.350,.060),(.350,-.03)]      # door case, from its outer edge to the opening
CAPM=[(0,4.185),(.020,4.190),(.020,4.400),(.044,4.415),(.044,4.462),(.074,4.488),(.074,4.532),(.108,4.562),(.108,4.625),(0,4.640)]; Z_=dict(b0=4.715,b1=7.285,u0=3.30,u1=3.915,l0=.50,l1=3.00)
def upright_(m,F,u0,side,P,z0,z1):      # section P upright on the wall from z0 to z1; side 1: P runs towards larger u from u0
    grid(m,[[F(u0+side*a,z,d) for z in(z0,z1)] for a,d in P],[[(z/4+.3,c/2+.2) for z in(z0,z1)] for c in cum(P)],flip=side<0)
def field_md(X,F,x,y,c,e,strip=0.):
    m=S[X]['w']; ring(m,F,R(x,y,c,e),[(0,.0025),(.010,.020),(.026,.020),(.037,.003)]); q=.037; xb(MD[X]['xb'],F,R(x+q,y-q,c+q,e-q),.058,.0032); q+=.058; hip(m,F,x+q,y-q,c+q,e-q,.0032,.036,strip)
PILM=[(0,-.02),(0,.054),(.012,.066),(.046,.066),(.056,.046),(.086,.046),(.096,.066),(.130,.066),(.140,.046),(.166,.046),(.176,.066),(.210,.066),(.220,.046),(.250,.046),(.260,.066),(.290,.066),(.302,.054),(.302,-.02)]      # fluted pilaster beside a window
def window_md(X,F,a,b,h):
    """window of the Modern Dutch room on Olympic, fitted by the same firm (H1586): an oak frame for the leaded light, on either side a fluted pilaster with a bracket under the cornice, a sill on two small consoles, a banded panel below. Behind the leaded light the wood has an arched opening"""
    m=S[X]['w']; c=(h[0]+h[1])/2; e=1.345; rect(m,F,max(a,c-e),min(b,c+e),.36,3.62,.003,turn=True); rect(m,F,max(a,c-e),min(b,c+e),6.76,7.38,.004)
    for z0,z1,u0,u1 in((3.60,h[2],c-1.045,c+1.045),(h[3],6.80,c-1.045,c+1.045),(h[2],h[3],c-1.045,h[0]),(h[2],h[3],h[1],c+1.045)):
        if z1-z0>.012 and u1-u0>.012: rect(m,F,u0,u1,z0,z1,.006,turn=u1-u0<.6,off=_o())
    if h[3]>6.5:
        for q in(-1,1): A_=[(c+q*.885*cos(t),6.17+.54*sin(t)) for t in np.linspace(0,pi/2,8)]; P=A_+[(c,6.77),(c+q*.90,6.77),(c+q*.90,6.17)]; P=P if q>0 else P[::-1]; poly(m,F,P[::-1] if sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(P,P[1:]+P[:1]))<0 else P,.010)
    mould(F,R(c-.885,c+.885,3.65,6.74),[(0,.004,0,.074,None),(0,.074,-.014,.088,None),(-.014,.088,-.100,.088,None),(-.100,.088,-.114,.068,None),(-.114,.068,-.150,.068,None),(-.150,.068,-.162,.03,None)],m,m)
    slab(m,F,c-1.10,c+1.10,3.425,3.485,0,.165); slab(m,F,c-1.085,c+1.085,3.365,3.425,0,.115); [slab(m,F,c+q*.945-.045,c+q*.945+.045,3.20,3.365,0,.090) for q in(-1,1)]; field_md(X,F,c-.82,c+.82,.60,3.02,.04)
    for q in(-1,1):
        k=min(1.,max(0.,(b-c if q>0 else c-a)-1.045)/.302)
        if k<.3: continue
        u0=c+q*1.045; upright_(m,F,u0,q,[(x*k,d) for x,d in PILM],.80,6.66); lo,hi=sorted((u0,u0+q*.302*k)); slab(m,F,lo,hi,0,.80,-.02,.080,turn=True); slab(m,F,lo-.012,hi+.012,6.60,6.66,0,.084)
        B_=[(-.02,6.66),(.075,6.66),(.082,6.74),(.100,6.86),(.140,7.00),(.205,7.12),(.262,7.20),(.270,7.28),(.270,7.375),(-.02,7.375)]; g=.045*k      # bracket: a hollow front with two grooves
        for u,t in((lo+.01,-1),(hi-.01,1)): poly(m,lambda y,z,d,u=u,t=t:F(u+t*d,z,y),B_ if t<0 else B_[::-1],0.) if 0 else grid(m,[[F(u,z,-.02),F(u,z,y)] for y,z in B_[1:-1]],[[(z/4,0),(z/4,y/2)] for y,z in B_[1:-1]],flip=t>0)
        for u,v in((lo+.01,lo+.01+g*1.6),(lo+.01+g*2.4,hi-.01-g*2.4),(hi-.01-g*1.6,hi-.01)): grid(m,[[F(u,z,y),F(v,z,y)] for y,z in B_[1:-1]],[[(z/4,u/2),(z/4,v/2)] for y,z in B_[1:-1]],flip=True)
        for u,v in((lo+.01+g*1.6,lo+.01+g*2.4),(hi-.01-g*2.4,hi-.01-g*1.6)): grid(m,[[F(u,z,y-.022),F(v,z,y-.022)] for y,z in B_[1:-1]],[[(z/4,u/2),(z/4,v/2)] for y,z in B_[1:-1]],flip=True)
def md_low(X):
    m=S[X]['w']; mw=f'p1_{X}_oakw'; vel=f'p1_{X}_wall'; chain=MD[X]['chain']
    def low(F,a,b,H,hs,sm):
        out=[]; bl=fronted(F,b); hid=[t for t in fronted(F,b,6.) if not t[2].startswith('bed')]; doors,full,wins,st=parts(F,a,b,H,hs); cas=.35; seen=[]; bw=bedwall(F,b); zb,zt=Z_['b0'],(6.69 if wins else Z_['b1']); U=[(max(a,(h[0]+h[1])/2-1.345),min(b,(h[0]+h[1])/2+1.345)) for h in sorted(wins)]
        for h in doors:      # case: a plinth, three flutes, a chain of carved discs, a corner block with a round boss, a level head between
            for s,u0,room in((1,h[0]-cas,h[0]-a),(-1,h[1]+cas,b-h[1])):
                k=min(1.,max(0.,room)/cas)
                if k<.25: continue
                u0=h[0]-cas*k if s>0 else h[1]+cas*k; P=[(q*k,d) for q,d in CASM]; upright_(m,F,u0,s,P,.80,h[3]); lo,hi=sorted((u0,u0+s*cas*k)); slab(m,F,lo,hi,0,.80,-.03,.066,turn=True); c=(lo+hi)/2; w=.255*k
                slab(m,F,lo+.035*k,hi-.030*k,5.17,h[3]-.02,.040,.049,turn=True); vsheet('p1_md_orn',F,c-w/2,c+w/2,5.20,5.20+w*375/80,O2[chain],.060); slab(m,F,lo,hi,h[3],h[3]+.41,-.03,.066,turn=True); inlay(m,F,R(lo+.03*k,hi-.03*k,h[3]+.05,h[3]+.36),.066,.016) if 0 else ring(m,F,R(lo+.035*k,hi-.035*k,h[3]+.065,h[3]+.345),[(0,.066),(.008,.078),(.020,.078),(.028,.068)]); sheet('p1_md_orn',F,c-.095*k,c+.095*k,h[3]+.205-.095,h[3]+.205+.095,tuple(p+q for p,q in zip(O2[chain][:2]*2,(1,8,72,73))),.074)
            run(m,F,h[0],h[1],[(-.03,h[3]),(.060,h[3]),(.060,h[3]+.024),(.046,h[3]+.032),(.046,h[3]+.090),(.028,h[3]+.100),(.028,h[3]+.140),(.046,h[3]+.150),(.046,h[3]+.200),(.028,h[3]+.210),(.028,h[3]+.250),(.046,h[3]+.260),(.046,h[3]+.330),(.062,h[3]+.345),(.062,h[3]+.395),(.044,h[3]+.410),(0,h[3]+.41)])
            p,q=max(a,h[0]-cas),min(b,h[1]+cas); rect(vel,F,p,q,h[3]+.41,7.40,.004,uv=(p/1.5,q/1.5,(h[3]+.41)/1.5,7.40/1.5)); braid_(F,p,zt,q,zt,o=p/1.06)
        for h in wins: window_md(X,F,a,b,h)
        L_=[]
        for p,q,dl,dr in st(cas):
            x=p
            for u,v in U:
                if u<q and v>p: L_.append((x,min(u,q),dl and x==p,False)); x=max(x,v)
            L_.append((x,q,dl and x==p,dr))
        for u,v in U: run(m,F,u,v,[(.040,0),(.040,.27),(.026,.32),(.020,.36),(0,.38)])
        for p,q,dl,dr in L_:
            w=q-p; cu=(p+q)/2
            if w<.03: continue
            if w<.26: rect(m,F,p,q,.30,7.38,.004,turn=True); run(m,F,p,q,[(.040,0),(.040,.27),(.026,.32),(.020,.36),(0,.38)]); continue
            rect(vel,F,p,q,4.62,7.40,.004,uv=(p/1.5,q/1.5,4.62/1.5,7.40/1.5)); braid_(F,p,zb,q,zb,o=p/1.06); braid_(F,p,zt,q,zt,o=p/1.06)
            if wins: rect(m,F,p,q,6.83,7.38,.010); run(m,F,p,q,[(.010,6.775),(.034,6.785),(.046,6.81),(.046,6.84),(.022,6.875),(.010,6.88)])      # plain frieze above the velvet on the window side
            if w>.62:      # the braid also runs up beside every door and in every corner, a square knot where two bands meet
                for u in(p+.105,q-.105): braid_(F,u,zb,u,zt,o=.3); [knot_(F,u,v) for v in(zb,zt)]
            run(m,F,p,q,[(.040,0),(.040,.27),(.026,.32),(.020,.36),(0,.38)]); run(m,F,p,q,CAPM)
            k=max(1,round((w-.20)/(1.04 if bw and p<bw[0]<q else 1.13))); g=.235 if k>1 else .16; pw=(w-g*(k+1))/k; cells=[(p+g+i*(pw+g),p+g+i*(pw+g)+pw) for i in range(k)]; G_=[p]+[v for c in cells for v in c]+[q]; lowin=lambda x,y,z:False
            [rect(m,F,x,y,.36,3.98,.0025,turn=True,off=_o()) for x,y in zip(G_[::2],G_[1::2]) if y-x>.03 and not lowin(x,y,3.98)]
            for x,y in cells:
                if y-x<.24 or any(t[0]<x and y<t[1] for t in hid): continue
                field_md(X,F,x,y,Z_['l0'],Z_['l1'],.040 if y-x>.5 else 0.)
                if not lowin(x,y,Z_['u1']): field_md(X,F,x,y,Z_['u0'],Z_['u1'])
            pan=[('l',cu-2,cu+2),('z',p,q)]
            hung(F,b,pan if not wins or 2.6<w else [('z',p,q)],bl,out,X,sm,dl,dr,seen,6.28 if not wins else 5.78,6.28 if not wins else 5.78,5.60)
            if (dl or dr) and not sm and w>2.6 and 'k' not in seen and free(p,q,[t for t in bl if t[2].startswith('ward')]) and not bw: coathook(F,(p+1.35) if dl else (q-1.35),5.62,'p1_silver'); seen.append('k')
            for u,nm in heads(F,b):
                if p<u<q and nm.startswith('bed4') and not sm: lathe_('p1_candle',F,u+.35,3.62,[(.060,0),(.060,.018),(.040,.030),(0,.033)],12)      # round switch at the head of the great bed
        if bw and not sm: pocket_od(F,bw[0]-bw[1]*.25,3.69); candle_(F,bw[0]+bw[1]*1.4,4.94)
        entrance(F,hs,sm,7.125)
        if doors and not sm and b-a>8:
            h=doors[0]; r_=fronted(F,b,3.); s=-1 if any(t[2].startswith('bed') and abs(t[1]-h[0])<2.5 for t in r_) else 1; u0=(h[0]-.175) if s<0 else (h[1]+.175); slab(m,F,u0-.10,u0+.10,4.55,5.03,.040,.052,turn=True); bellpush(lambda u,v,d:F(u0+(u-u0)*.80,4.79+(v-4.79)*.60,d*.8+.050),u0,4.79,'p1_silver')
        return out
    return low
MCO=[(0,7.375),(.030,7.380),(.030,7.425),(.058,7.445),(.058,7.490),(.100,7.530),(.100,7.585),(.150,7.640),(.150,7.700),(.135,7.715)]; MCW=[(.135,7.715),(.165,7.735),(.165,7.795),(.215,7.850),(.265,7.930),(.265,7.985),(.290,8.000),(.290,8.110),(.335,8.130),(.335,8.310)]
def md_top(X): return lambda F,a,b,H,sm,k0,k1,hs:(run(S[X]['w'],F,a,b,MCO,None,k0,k1),run('p1_whitev',F,a,b,MCW,None,k0,k1))
def md_base(X): return lambda F,L,H,hs:(lambda q:(wallr(f'p1_{X}_oakw',F,0,L,0,4.64,q),wallr('p1_od_ceil',F,0,L,7.40,H,q)))([h[:4] for h in hs])
def middle(x0,x1,r=None):
    """the ceiling of B-57 is symmetrical about a lamp 6.7 ft from the wall behind the great bed; the last four feet, towards the windows, are not on the plate. Returns the place of the lamp and the end of the part that is drawn alike on both sides"""
    r=r or plan()[0]; W=x1-x0
    if W<15.5: return (x0+x1)/2,None
    b=next((q for q in (r or {}).get('put',()) if q[0].startswith('bed4')),None); s=1 if b is None or abs(b[1]-x0)<abs(b[1]-x1) else -1; return (x0+6.74 if s>0 else x1-6.74),(x0+13.5 if s>0 else x1-13.5)
def md_over(X):
    """white ribs with mouldings on a painted ground. do: a long eight-sided frame round the lamp, inside it two stencilled bands of scrolls joined by square flowers, beside it fields with strapwork, borders and dark tablets (as in H1724; the colours are a guess). ds: a rectangular frame, fields with fine lines and small dark squares in pairs"""
    tint=ground='p1_md_tint' if X=='do' else 'p1_ds_tint'; ln='p1_md_line' if X=='do' else 'p1_ds_line'; Wt='p1_whitev'; oct8=X=='do'
    def over(x0,x1,y0,y1,H,sm):
        e=.325; d0=H-8.305; d1=d0+.18; C=lambda u,v,d:(v,u,H-d); rect(ground,C,y0+e,y1-e,x0+e,x1-e,d0); st=lambda P,i,w,n,rep:xb('p1_md_sten',C,P,w,d0+.0035,i,rep,(1-O2[n][3]/1024,1-O2[n][1]/1024)); line=lambda P,i,w=.014:ring(ln,C,P,[(i,d0+.003),(i+w,d0+.003)])
        def at(n,u,v,w,turn=False,dd=.004): a,b,c,g=O2[n]; h=w*(g-b)/(c-a); (vsheet if turn else sheet)('p1_md_sten',C,u-(h if turn else w)/2,u+(h if turn else w)/2,v-(w if turn else h)/2,v+(w if turn else h)/2,O2[n],d0+dd)
        def rib(p,q,w=.085): L=math.dist(p,q); t=((q[0]-p[0])/L,(q[1]-p[1])/L); F=lambda s,k,d:C(p[0]+t[0]*s-t[1]*k,p[1]+t[1]*s+t[0]*k,d); S_=[0,min(.12,L/4)]+[L*i/max(2,round(L/.6)) for i in range(1,max(2,round(L/.6)))]+[L-min(.12,L/4),L]; grid(Wt,[[F(s,k,d) for s in S_] for k,d in((-w-.03,d0),(-w-.03,d0+.04),(-w,d0+.06),(-w,d1-.035),(-w+.03,d1),(w-.03,d1),(w,d1-.035),(w,d0+.06),(w+.03,d0+.04),(w+.03,d0))],[[(s/4,k*.1) for s in S_] for k in range(10)],flip=True)
        ya,yb,xa,xb_=y0+e,y1-e,x0+e,x1-e; yc=(y0+y1)/2
        if sm or min(x1-x0,y1-y0)<6:      # lobby: one field with a double line
            P=R(ya,yb,xa,xb_); mould(C,P,[(0,d0,0,d0+.10,None),(0,d0+.10,.05,d0+.12,None),(.05,d0+.12,.12,d0+.05,None),(.12,d0+.05,.14,d0,None)],Wt,Wt); line(P,.28,.022); line(P,.33,.012); return
        xc,xe=middle(x0,x1); hx,hy=4.8,min(2.8,(y1-y0)/2-2.45); cx,cy=1.2,min(1.36,hy*.49)
        O=lambda q:[(yc-hy+cy-.41*q,xc-hx-q),(yc+hy-cy+.41*q,xc-hx-q),(yc+hy+q,xc-hx+cx-.41*q),(yc+hy+q,xc+hx-cx+.41*q),(yc+hy-cy+.41*q,xc+hx+q),(yc-hy+cy-.41*q,xc+hx+q),(yc-hy-q,xc+hx-cx+.41*q),(yc-hy-q,xc-hx+cx-.41*q)] if oct8 else R(yc-hy-q,yc+hy+q,xc-hx-q,xc+hx+q)
        mould(C,O(.25),[(0,d0,0,d0+.09,None),(0,d0+.09,.035,d0+.125,None),(.035,d0+.125,.095,d0+.125,None),(.095,d0+.125,.125,d1,None),(.125,d1,.375,d1,None),(.375,d1,.405,d0+.125,None),(.405,d0+.125,.465,d0+.125,None),(.465,d0+.125,.50,d0+.09,None),(.50,d0+.09,.50,d0,None)],Wt,Wt); I=O(-.25); poly(tint,C,I,d0+.0015)
        if oct8:
            line(I,.10,.016); st(I,.185,.175,'md_scroll',3.2); st(I,.535,.175,'md_scroll',3.2)
            for u,v in [(yc+s*(hy-.25-.4475),xc+k) for s in(-1,1) for k in(-2.3,0,2.3)]+[(yc,xc+s*(hx-.25-.4475)) for s in(-1,1)]: rect(tint,C,u-.285,u+.285,v-.285,v+.285,d0+.0042); at('md_med',u,v,.56,dd=.0056)
        else:
            line(I,.20,.018); line(I,.46,.012); P=[(yc+a*(hy-.25-.335),xc+b) for a in(-1,1) for b in(-hx+.9,-hx+1.35,-.225,.225,hx-1.35,hx-.9)]+[(yc+b,xc+a*(hx-.25-.335)) for a in(-1,1) for b in(-.225,.225)]; [at('ds_sq',u,v,.21) for u,v in P]
        R3=[-3.27,-1.79,1.79,3.27]; far_=[v for v in(xa,xb_) if xe is None or abs(v-xc)<abs(xe-xc)+.1]+([xe] if xe else []); lo,hi=min(far_),max(far_)
        for s,y in((-1,ya),(1,yb)):
            yo=yc+s*(hy+.25); [rib((yo,xc+q),(y,xc+q)) for q in R3]; a,b=sorted((yo,y)); f=lambda p,q:R(a+.10,b-.10,p,q)
            for p,q in((-3.27,-1.79),(1.79,3.27)):      # narrow fields: strapwork
                P=f(xc+p+.13,xc+q-.13); line(P,.07); (at('md_strap',(a+b)/2,xc+(p+q)/2,min(1.15,b-a-.5)) if oct8 else (line(P,.16,.010),[at('ds_sq',(a+b)/2+k*(b-a)*.27,xc+(p+q)/2,.20) for k in(-1,1)]))
            P=f(xc-1.79+.13,xc+1.79-.13)      # the wide field beside the lamp: a border, half rounds at its ends, a dark tablet
            if oct8: line(P,.05); st(P,.10,.115,'md_edge',3.2); [xb('p1_md_sten',C,Q,.27,d0+.0036,0.,3.,(1-O2['md_lun'][3]/1024,1-O2['md_lun'][1]/1024)) if 0 else quad('p1_md_sten',[C(a+.34,v,d0+.0036),C(b-.34,v,d0+.0036),C(b-.34,v+k*.27,d0+.0036),C(a+.34,v+k*.27,d0+.0036)][::k],[(0,1-O2['md_lun'][3]/1024),((b-a-.68)/3.,1-O2['md_lun'][3]/1024),((b-a-.68)/3.,1-O2['md_lun'][1]/1024),(0,1-O2['md_lun'][1]/1024)][::k]) for v,k,Q in((xc-1.79+.38,1,0),(xc+1.79-.38,-1,0))]; at('md_plaq',(a+b)/2,xc,min(1.15,b-a-.9),True)
            else: line(P,.09,.018); line(P,.19,.010); [at('ds_sq',(a+b)/2+k*(b-a)*.27,xc+j,.21) for k in(-1,1) for j in(-1.05,1.05)]
            for t,v in((-1,lo),(1,hi)):      # corner fields, five-sided beside the eight-sided frame
                w0=xc+t*(3.27+.13); w1=v-t*.10; yi=yc+s*.88; yo2=yc+s*(hy+.33); xo=xc+t*(hx-cx+.10) if oct8 else xc+t*(hx+.33)
                P=[(y-s*.10,w0),(yo2,w0),(yo2,xo),(yc+s*max(.92,hy-cy+.10),xc+t*(hx+.33)),(yc+s*max(.92,hy-cy+.10),w1),(y-s*.10,w1)] if oct8 else [(y-s*.10,w0),(yo2,w0),(yo2,xo),(yi,xo),(yi,w1),(y-s*.10,w1)]
                A_=sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(P,P[1:]+P[:1])); P=P if A_>0 else P[::-1]; line(P,.07); 
                if oct8: st(P,.13,.105,'md_edge',3.2); at('md_plaq',(yc+s*hy+y)/2+s*.10,(xc+t*hx+v)/2+t*.10,min(.95,abs(v-xc)-hx+.75))
                else: line(P,.16,.010); at('ds_sq',y-s*.62,v-t*.62,.21); at('ds_sq',y-s*.62,v-t*1.10,.21)
        for t,v in((-1,lo),(1,hi)):      # the ribs that run on lengthways from the ends of the frame
            [rib((yc+k*.75,xc+t*(hx+.25)),(yc+k*.75,v)) for k in(-1,1)]; p,q=sorted((xc+t*(hx+.35),v-t*.08)); P=R(yc-.62,yc+.62,p,q); line(P,.07) if q-p>.4 else 0; q-p>.9 and (at('md_strap',yc,(p+q)/2,1.0) if oct8 else [at('ds_sq',yc+k*.26,(p+q)/2,.21) for k in(-1,1)])
        if xe:      # towards the windows: three more fields in the same manner, a guess
            t=1 if xe>xc else -1; v=xb_ if t>0 else xa; rib((ya,xe),(yb,xe),.12); [rib((yc+k*(hy+.25),xe),(yc+k*(hy+.25),v)) for k in(-1,1)]; p,q=sorted((xe+t*.17,v-t*.08))
            for a,b in((ya+.10,yc-hy-.37),(yc-hy-.13,yc+hy+.13),(yc+hy+.37,yb-.10)):
                P=R(a,b,p,q); line(P,.07)
                if oct8: st(P,.13,.115,'md_edge',3.2); at('md_plaq',(a+b)/2,(p+q)/2,min(1.35,b-a-.9) if b-a<3 else 1.9)
                else: line(P,.16,.010); [at('ds_sq',(a+b)/2+k*((b-a)/2-.50),(p+q)/2+j,.21) for k in(-1,1) for j in(-.24,.24)]
    return over
def fans_(X): return lambda F,L,z,t:fan_(X,F,L,z,t)
def fan_(X,F,L,z,t):      # shell-shaped brackets where the lobby opens into the room (B-57)
    x0,y0,x1,y1=O2['md_fan' if X=='do' else 'ds_fan']; w=.46
    for u,q in((0.,1),(L,-1)): V=[F(u,z-w,-t/2),F(u+q*w,z-w,-t/2),F(u+q*w,z,-t/2),F(u,z,-t/2)]; quad('p1_md_orn',V if q>0 else V[::-1],[(x0/1024,1-y0/1024),(x1/1024,1-y0/1024),(x1/1024,1-y1/1024),(x0/1024,1-y1/1024)][::q])
for X_ in('do','ds'): DES[X_]=dict(base=md_base(X_),low=md_low(X_),top=md_top(X_),over=md_over(X_),mat=S[X_]['w'],brack=fans_(X_),lampx=lambda x0,x1,r:middle(x0,x1,r)[0]); make(X_,floor=f'p1_{X_}_carp',ceil='p1_white',jamb=S[X_]['w'])
