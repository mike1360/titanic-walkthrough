"""First class finishes for the ordinary staterooms, passages, bathrooms and lavatories: walls, floors, ceilings, doors, lamps.
Textures are made by tex_sf.py; sources and grades of every part are in research/rooms/styles_first.md.
Every wall is laid out by rule: Lay() finds the free stretches between corners, doors, sidelights and windows, and each stretch takes a whole number of equal bays."""
from furn import *
import furn,kit,re
REP=furn.__dict__.setdefault('REP',{})
ATL=json.load(open(HERE+'/tex/sf_atlas.json')); BA,OA=ATL['band'],ATL['orn']
if not getattr(kit,'_sf_tint',0):   # the page multiplies a texture by web['tint']; do the same in the stills, for sf_ materials only
    kit._sf_tint=kit._material
    def _material(n,T):
        m=kit._sf_tint(n,T); t=M[n]['web'].get('tint')
        if t and n.startswith('sf_') and M[n]['tex']:
            nt=m.node_tree; b=nt.nodes['Principled BSDF']; l=b.inputs['Base Color'].links
            if l: q=nt.nodes.new('ShaderNodeVectorMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=t; nt.links.new(l[0].from_socket,q.inputs[0]); nt.links.new(q.outputs[0],b.inputs['Base Color'])
        return m
    kit._material=_material
# ================ materials
W=(.80,.765,.685)   # white enamel, a little warm
mat('sf_white',W,.36,lm=True,web=dict(k='enamel')); mat('sf_wh',W,.36,web=dict(k='enamel',cut=3.3)); mat('sf_wb',tex='sf_band.jpg',nrm='sf_band_n.png',ns=.9,rough=.36,bakecol=W,web=dict(k='enamel',cut=3.3)); mat('sf_wo',tex='sf_orn.png',nrm='sf_orn_n.png',ns=.9,rough=.36,alpha=True,bakecol=W,web=dict(k='enamel',cut=3.3))
mat('sf_brass',(.62,.42,.17),.28,1.,web=dict(k='metal',cut=2.4)); mat('sf_orm',(.66,.45,.19),.36,1.,web=dict(k='metal',cut=2.4)); mat('sf_nick',(.62,.61,.58),.24,1.,web=dict(k='metal',cut=2.4)); mat('sf_porc',(.80,.78,.72),.12,web=dict(k='glaze',cut=2.4)); mat('sf_dark',(.03,.028,.026),.4,web=dict(k='paint'))
mat('sf_bulb',(1.,.85,.63),.4,emit=6.,two=True); mat('sf_bulbg',(1.,.84,.60),.4,emit=5.,two=True)
mat('sf_bulbc',(1.,.86,.66),.4,tex='sf_glass.jpg',emit=6.4,two=True); mat('sf_slot',(.05,.045,.04),.8,web=dict(k='paint',cut=3.3))
GUP={'r_oak.jpg','r_oakd.jpg'}   # pictures of wood whose grain runs up the page; in the others it lies along it
def timber(n,tex,col,mean,rough=.3,k='varnish'):
    """one kind of wood in four materials: sf_<n>l big flat pieces, sf_<n>t the same picture for linings and doors, sf_<n>b mouldings, sf_<n>o carved ornament"""
    t=lambda m:tuple(round(a/b,3) for a,b in zip(col,m)); mat(f'sf_{n}l',tex=tex,rough=rough,lm=True,bakecol=col,web=dict(k=k,tint=t(mean))); mat(f'sf_{n}t',tex=tex,rough=rough,bakecol=col,web=dict(k=k,cut=3.3,tint=t(mean)))
    mat(f'sf_{n}b',tex='sf_bandw.jpg',nrm='sf_band_n.png',ns=.9,rough=rough,bakecol=col,web=dict(k=k,cut=3.3,tint=t((.364,.217,.113)))); mat(f'sf_{n}o',tex='sf_orn.png',nrm='sf_orn_n.png',ns=.9,rough=rough+.06,alpha=True,bakecol=col,web=dict(k=k,cut=3.3,tint=tuple(round(a/b*.86,3) for a,b in zip(col,W))))
timber('oa','r_oak.jpg',(.300,.172,.076),(.456,.289,.151)); timber('od','r_oakd.jpg',(.165,.082,.035),(.202,.098,.041)); timber('ma','ff_mahog.jpg',(.095,.023,.011),(.159,.033,.010),.24); timber('ti','r_oakd.jpg',(.070,.037,.019),(.202,.098,.041),.6,'wood')
def floor(n,tex,avg,rough=.95,k='pile',rep=4.,tint=None,nrm=None,ns=.6):
    if tint: avg=tuple(a*t for a,t in zip(avg,tint))
    mat(n,tex=tex,nrm=nrm,ns=ns,rough=rough,lm=True,bakecol=avg,web=dict(k=k,**({'tint':tuple(tint)} if tint else {}))); REP[n]=rep
hx=lambda h:tuple((int(h[i:i+2],16)/255)**2.2 for i in(1,3,5))
def dyed(n,tex,ground,g0,avg): t=tuple(round(a/g0,4) for a in hx(ground)); floor(n,tex,(avg,)*3,tint=t)     # a carpet drawn in greys, dyed: ground is the colour of its darker tone
floor('sf_lino','sf_lino.jpg',(.651,.606,.500),rough=.34,k='stone'); floor('sf_oct','sf_oct.jpg',(.497,.449,.390),rough=.3,k='glaze'); floor('sf_harl','sf_harl.jpg',(.503,.345,.274),rough=.34,k='stone')
floor('sf_fleur','fs_tile6_green.jpg' if os.path.exists(HERE+'/tex/fs_tile6_green.jpg') else 'sf_lino.jpg',(.317,.332,.223),rough=.34,k='stone',rep=2.8284); floor('sf_deck','d_plank.jpg',(.484,.393,.277),rough=.75,k='wood',rep=8.33)
floor('sf_c_trel','sf_trel.jpg',(.081,.152,.033))     # the green trellis of the surviving Titanic carpet
for n_,c_ in(('blue','#4C5A68'),('rose','#7C4E4A'),('sage','#58644E')): dyed('sf_c_t'+n_,'sf_treln.jpg',c_,.36,.45); dyed('sf_c_s'+n_,'sf_scroll.jpg',c_,.36,.404)     # the same trellis, and the small leaf scroll, in other colours: guesses
for n_,c_ in(('blue','#354356'),('green','#3A4B36'),('red','#64302F')): dyed('sf_c_p'+n_,'sf_pile.jpg',c_,.503,.503)     # plain pile
# ================ geometry
def norm(F,L,holes):
    """u to the right as seen from the room, whatever the caller did"""
    o,a,b,c=(np.array(F(*q),float) for q in((0,0,0),(1,0,0),(0,1,0),(0,0,1)))
    return (F,holes) if np.dot(np.cross(a-o,b-o),c-o)>0 else ((lambda u,v,d:F(L-u,v,d)),[(L-h[1],L-h[0],*h[2:]) for h in holes])
def edge(m,F,P,prof,row=None,closed=False,f=None,fit=None,flip=False,lap=(0,1)):
    """a moulding along the line P=[(u,v),...], mitred at the corners. prof: (distance to the left of travel, height off the wall) from the outer side in. row: the moulding of the atlas laid across it, its top on the outer side (flip: on the inner). f: width of each length as a share of prof. fit: length of one ornament, so that whole ones fill every side"""
    p=np.asarray(P,float); go=np.linalg.norm(p-np.roll(p,1,0),axis=1)>1e-6; go[0]|=not closed; p=p[go]; n=len(p); k=n if closed else n-1; D=np.array([p[(i+1)%n]-p[i] for i in range(k)]); l=np.linalg.norm(D,axis=1); D=D/l[:,None]; N=np.c_[-D[:,1],D[:,0]]; f=np.ones(k) if f is None else np.asarray(f,float); q=np.asarray(prof,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; s=s/s[-1]; s=lap[0]+(lap[1]-lap[0])*s
    r=BA[row] if row else BA['flat'] if (M[m]['tex'] or '').startswith('sf_band') else (0.,.1); vs=r[0]+(r[1]-r[0])*(s if flip else 1-s); J=len(q); V=[]; pt=[]
    for i in range(n):
        A=(i-1)%k if closed or i>0 else None; B=i%k if closed or i<n-1 else None
        if A is None: X=np.outer(q[:,0]*f[B],N[B])
        elif B is None: X=np.outer(q[:,0]*f[A],N[A])
        else:
            de=N[A][0]*N[B][1]-N[A][1]*N[B][0]
            if abs(de)<.05: X=np.outer(q[:,0]*(f[A]+f[B])/2,(N[A]+N[B])/2)
            else: a,b=q[:,0]*f[A],q[:,0]*f[B]; X=np.c_[(a*N[B][1]-b*N[A][1])/de,(b*N[A][0]-a*N[B][0])/de]
        pt.append(p[i]+X); V+=[F(*x,d) for x,d in zip(pt[-1],q[:,1])]
    Fs=[]; U=[]; at=0.
    for i in range(k):
        j=(i+1)%n; sc=1. if not fit else max(1,round(l[i]/fit))*fit/l[i]; ua=((pt[i]-p[i])@D[i])*sc; ub=((pt[j]-p[i])@D[i])*sc; o=at%1 if not fit else 0.
        for h in range(J-1):
            if np.hypot(*(q[h+1]-q[h]))<1e-6: continue
            Fs.append((i*J+h,j*J+h,j*J+h+1,i*J+h+1)); U.append([(o+ua[h],vs[h]),(o+ub[h],vs[h]),(o+ub[h+1],vs[h+1]),(o+ua[h+1],vs[h+1])])
        at+=l[i]
    add(m,V,Fs,U)
def rr(a,b,c,e,r=0.,k=2,rb=0.,hollow=False):
    """outline of a panel, counter-clockwise from the lower left; r, rb: radius of the upper and lower corners, hollow: rounded inwards"""
    r=min(r,(b-a)*.45,(e-c)*.45); o=[]
    for (x,y),q,t,z in(((a,c),rb,180,90),((b,c),rb,270,180),((b,e),r,0,270),((a,e),r,90,360)):
        if q<=0: o.append((x,y)); continue
        cx,cy=(x,y) if hollow else (x+(q if x==a else -q),y+(q if y==c else -q))
        for i in range(k+1): w=math.radians(z-90*i/k if hollow else t+90*i/k); o.append((cx+q*math.cos(w),cy+q*math.sin(w)))
    return o
def bar(m,F,a,b,c,e,d,d0=0.,sides='lrtb',row=None,up=False,uv=None):
    """a raised strip or board. row: moulding across its width; up: the moulding runs upwards"""
    row=row or ('flat' if (M[m]['tex'] or '').startswith('sf_band') else None); r=BA[row] if row else None; u=[(a,c),(b,c),(b,e),(a,e)]; w=(b-a) if up else (e-c)
    if uv is None: uv=[((y if up else x)%64,r[0]+(r[1]-r[0])*(((x-a) if up else (y-c))/w)) for x,y in u] if r else [(x/4,y/2) for x,y in u]
    V=[F(*q,d) for q in u]+[F(*q,d0) for q in u]; Fs=[(0,1,2,3)]; U=[list(uv)]
    for k,i,j in(('b',0,1),('r',1,2),('t',2,3),('l',3,0)):
        if k in sides: Fs.append((4+i,4+j,j,i)); t=r[0]+.02*(r[1]-r[0]) if r else 0.; U.append([(0,t),(.2,t),(.2,t),(0,t)] if r else [uv[i],uv[j],uv[j],uv[i]])
    add(m,V,Fs,U)
def disc(m,F,u,v,prof,seg=12,el=1.):
    """turned work standing on the wall: prof (radius, height) from the rim to the middle; el: stretched upwards"""
    P=[[F(u+math.cos(a)*r,v+math.sin(a)*r*el,d) for r,d in prof] for a in np.linspace(0,2*np.pi,seg+1)]; grid(m,P,[[(i/seg,j*.1) for j in range(len(prof))] for i in range(seg+1)])
def flat(m,F,P,d,uvf=None): add(m,[F(*p,d) for p in P],[tuple(range(len(P)))],[[(uvf(*p) if uvf else (p[0]/4,p[1]/2)) for p in P]])
def board(m,F,a,b,c,e,d=0.,up=True,s=None):
    """a flat piece of wood with the grain upright (up) or level, each cut from another part of the tree"""
    s=(a*.371+c*.713+(b-a)*.19)%1 if s is None else s; q=[(a,c),(b,c),(b,e),(a,e)]; al=[(y if up else x,(x-a) if up else (y-c)) for x,y in q]   # along and across the grain
    quad(m,[F(*x,d) for x in q],[((w/3.+s,l/6.+s*.7) if M[m]['tex'] in GUP else (l/4.+s,w/2.+s*.7)) for l,w in al])
def orn(m,F,name,u,v,d=.012,w=None,h=None,mir=False,down=False,turn=False):
    """an ornament of the atlas with its middle at u,v"""
    x0,x1,y0,y1,w0,h0,t=OA[name]; k=(w/w0 if w else h/h0 if h else 1.); w=w or w0*k; h=h or h0*k; a,b,c,e=u-w/2,u+w/2,v-h/2,v+h/2
    U=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)] if not t else [(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
    if mir: U=[U[1],U[0],U[3],U[2]]
    if down: U=[U[3],U[2],U[1],U[0]]
    if turn: a,b,c,e=u-h/2,u+h/2,v-w/2,v+w/2; U=U[1:]+U[:1]     # a quarter turn
    quad(m,[F(a,c,d),F(b,c,d),F(b,e,d),F(a,e,d)],U)
def solid(ivs,L):
    """what is left of 0..L when the intervals are taken away"""
    x=0.; o=[]
    for a,b in sorted(ivs):
        if a-x>.02: o.append((x,a))
        x=max(x,b)
    return o+([(x,L)] if L-x>.02 else [])
class Lay:
    """the wall measured out: casings of the openings, free stretches, what is left above and below"""
    def __init__(s,F,L,H,holes,aw=.3,ww=.25,ch=.38):
        s.F,hs=norm(F,L,holes); s.L,s.H=L,H; hs=sorted((max(a,0.),min(b,L),max(c,0.),min(e,H),k) for a,b,c,e,k in hs if min(b,L)-max(a,0.)>.03); s.holes=hs; s.h=[]
        for i,(a,b,c,e,k) in enumerate(hs):
            full=e>=H-.05; w=0. if full else (aw if c<.3 else ww); same=lambda q:q[2]<e and q[3]>c
            l=min([w,a]+[(a-q[1])/2 for q in hs[:i] if same(q)]); r=min([w,L-b]+[(q[0]-b)/2 for q in hs[i+1:] if same(q)]); s.h.append(dict(a=a,b=b,c=c,e=e,k=k,l=max(l,0.),r=max(r,0.),t=max(0.,min(w,H-ch-e)),w=w,low=c<.3,full=full))
        s.low=solid([(h['a']-h['l'],h['b']+h['r']) for h in s.h if h['low']],L); s.high=solid([(h['a'],h['b']) for h in s.h if h['full']],L); s.cols=solid([(h['a']-h['l'],h['b']+h['r']) for h in s.h],L)
        s.groups=[]   # sidelights or windows that hang together
        for h in s.h:
            if h['low']: continue
            g=s.groups[-1] if s.groups else None
            if g and h['a']-h['l']-g['x1']<.9 and not any(q['low'] and g['x1']-.01<=q['a']<h['a'] for q in s.h): g['x1']=h['b']+h['r']; g['c']=min(g['c'],h['c']-h['w']); g['e']=max(g['e'],h['e']+h['t']); g['n']+=1
            else: s.groups.append(dict(x0=h['a']-h['l'],x1=h['b']+h['r'],c=h['c']-h['w'],e=h['e']+h['t'],n=1))
        s.doors=[h for h in s.h if h['low'] and not h['full']]
    def cut(s): return [h[:4] for h in s.holes]
    def runs(s,v):
        """the lengths of wall left free at the height v"""
        return solid([(h['a']-h['l'],h['b']+h['r']) for h in s.h if (0. if h['low'] else h['c']-h['w'])<v<h['e']+h['t']],s.L)
    def level(s,m,runs,v,prof,row=None,down=True,**k):
        """a moulding that runs along the wall: down: hung from the height v, else standing on it"""
        for a,b in runs: edge(m,s.F,[(b,v),(a,v)] if down else [(a,v),(b,v)],prof,row,**k)
def bays(x0,x1,pitch,st=.3,end=.2):
    """equal panels: [(u0,u1)], none if there is no room for a proper one"""
    w=x1-x0
    if w<1.: return []
    n=max(1,round((w-2*end+st)/pitch)); p=(w-2*end-(n-1)*st)/n; return [(x0+end+i*(p+st),x0+end+i*(p+st)+p) for i in range(n)] if p>.4 else []
def casing(L_,h,m,mb,row='bead2',d=.05,g=0.,bw=.0833):
    """flat casing round a door, window or sidelight with a fine moulding along its outer edge; each side as wide as there is room for. g: how far it stands back from the opening"""
    w=h['w']-g
    if h['full'] or w<.02: return
    a,b,c,e=h['a']-min(g,h['l']),h['b']+min(g,h['r']),h['c']-g,h['e']+min(g,h['t']); F=L_.F; f=[max(h[q]-g,1e-3)/w for q in 'ltr']; P=[(a,0. if h['low'] else c),(a,e),(b,e),(b,0. if h['low'] else c)]; cl=not h['low']; f=f+[1.]*cl; bw=min(bw,w*.6)
    edge(m,F,P,[(0,0),(0,d),(w-bw,d)],None,cl,f); edge(mb,F,P,[(w-bw,d),(w-.004,d*.7),(w,0)],row,cl,f)
def port_(L_,h,m,rim,frame=True):
    """a sidelight: the board that closes the corners round the opening, and the metal rim. C Deck: oblong with round ends; elsewhere round"""
    F=L_.F; a,b,c,e=h['a'],h['b'],h['c'],h['e']; x,y=(a+b)/2,(c+e)/2; r=(b-a)/2; k=(e-c)/2-r; k=k if k>.004 else 0.; A=[(x+r*math.cos(t),y+r*math.sin(t)+(k if t<=math.pi+1e-6 else -k)) for t in np.linspace(0,2*np.pi,25)[:-1]]
    for q,i0 in(((b,e),0),((a,e),6),((a,c),12),((b,c),18)):
        I=[A[(i0+j)%24] if not(j==6 and i0==6) else A[12] for j in range(7)]
        if k>0 and i0==6: I[-1]=(a,y+k)
        if k>0 and i0==12: I=[(a,y-k)]+I[1:]
        if k>0 and i0==18: I[-1]=(b,y-k)
        V=[F(*q,0.)]+[F(*z,0.) for z in I]; T=[(0,j+2,j+1) for j in range(6)]; add(m,V,T,[[(0,0)]*3]*6)
    O=[A[i] for i in range(24)]
    if k>0: O=A[:13]+[(a,y-k)]+A[13:]+[(b,y-k)]
    edge(rim,F,O,[(-.075,0),(-.05,.034),(0,.03),(.012,0)],None,True)
def window_(L_,h,m,sash='sf_mab',lining=True):
    """a sash inside the opening, and a sill"""
    F=L_.F; a,b,c,e=h['a'],h['b'],h['c'],h['e']; G=lambda u,v,d:F(u,v,d-.42)
    edge(sash,G,[(a,c),(b,c),(b,e),(a,e)],[(0,.10),(.13,.10),(.17,.05),(.17,-.08)],None,True); bar(m,F,a-.12,b+.12,c-.1,c+.004,.13,-.1)

# ================ walls: ordinary staterooms, white
def ring_(L_,m,row,P,w=.0833,d=.012): edge(m,L_.F,P,[(0,d),(w,d)],row,True)
def reeded(S,H,m='sf_wb',p='sf_wh',h=.36,d0=.03,d1=.17,row='reed'): S.level(m,S.high,H,[(0,d1),(h,d0)],row); S.level(p,S.high,H,[(h,d0),(h,0)])
def skirt(S,m,h=.15,d=.045,row=None): S.level(m,S.low,0.,[(0,d),(h*.8,d),(h,0)],row,down=False)
def openings(S,m='sf_wh',mb='sf_wb',row='bead2',rim='sf_nick',sash='sf_mab',only='',fill=None):
    """casings, port rims and sashes. only='high': leave the doors out, 'inner': no casings at all"""
    for h in S.h:
        if h['full'] or only=='high' and h['low']: continue
        if only!='inner': casing(S,h,m,mb,row,.05,.1 if h['k']=='port' else 0.)
        if h['k']=='port': port_(S,h,fill or m,rim)
        if h['k']=='window': window_(S,h,m,sash)
def bowed(a,b,c,e,q=.05,k=4):
    """the oblong over the doors of the plain cabins: its ends swell outwards"""
    y,r=(c+e)/2,(e-c)/2; return [(a,c)]+[(b+q*math.sin(math.pi*i/k),c+(e-c)*i/k) for i in range(k+1)]+[(a-q*math.sin(math.pi*i/k),e-(e-c)*i/k) for i in range(k)]
def w_plain(F,L,H,holes,PITCH=1.36,ST=.29,CH=.36):
    """white boards with long upright panels marked by a thin double bead, their upper corners rounded; a cover strip after every fifth. After Shipbuilder Figs. 107 to 111"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.3,ww=.3,ch=CH); F=S.F; wallr('sf_white',F,0,L,0,H,S.cut()); top=H-CH-.36; bot=.6
    skirt(S,'sf_wh'); reeded(S,H,h=CH); openings(S)
    def tall(x0,x1,v0,v1):
        B=bays(x0,x1,PITCH,ST,.2) if v1-v0>.5 else []
        for i,(a,b) in enumerate(B):
            ring_(S,'sf_wb','bead2',rr(a,b,v0,v1,.1))
            if v0==bot and v1==top and i%5==4 and i+1<len(B) and len(B)>6: x=(b+B[i+1][0])/2; bar('sf_wh',F,x-.08,x+.08,.12,H-CH+.02,.022,sides='lr')
    for x0,x1 in S.cols: tall(x0,x1,bot,top)
    for g in S.groups: tall(g['x0'],g['x1'],bot,g['c']-.22); tall(g['x0'],g['x1'],g['e']+.22,top)
    for h in S.doors:
        v0,v1=h['e']+h['t']+.16,H-CH-.16; a,b=h['a']+.02,h['b']-.02
        if v1-v0>1.35: ring_(S,'sf_wb','bead2',rr(a,b,v0+.1,top,.1))
        elif v1-v0>.34: ring_(S,'sf_wb','bead2',bowed(a+.1,b-.1,v0+.06,v1-.06))
    KEEP.update(range(k0,CID[0]))

# ================ walls: joiner's framing, stiles and rails with sunk panels
def pl(m,F,a,b,c,e,d=0.,up=True,wood=False):
    """one big flat piece"""
    if b-a<.004 or e-c<.004: return
    if wood: board(m,F,a,b,c,e,d,up)
    else: quad(m,[F(*q,d) for q in R(a,b,c,e)],[(q[0]/4,q[1]/2) for q in R(a,b,c,e)])
def framed(F,x0,x1,v0,v1,B,rows,pm,fm,mm,row=None,dp=-.035,mw=.045,field=None,wood=False,mm2=None):
    """stiles and rails in the plane of the wall, panels sunk behind it by dp. B: bays [(u0,u1)], rows: [(c,e)] from the floor up. pm, fm: panel and frame (big flat pieces), mm: moulding round every panel. field=(margin,height): the middle of the panel raised again"""
    lv=[v0]+[y for r in rows for y in r]+[v1]
    if not B: pl(fm,F,x0,x1,v0,v1,0.,x1-x0<v1-v0,wood); return
    for c,e in zip(lv[::2],lv[1::2]): pl(fm,F,x0,x1,c,e,0.,False,wood)
    us=[x0]+[y for b in B for y in b]+[x1]
    for c,e in rows:
        for a,b in zip(us[::2],us[1::2]): pl(fm,F,a,b,c-.012,e+.012,-.0015,True,wood)
        for a,b in B:
            edge(mm,F,R(a,b,c,e),[(0,0.),(mw,dp)],row,True); g=mw; d=dp
            if field and min(b-a,e-c)>2*(mw+field[0])+.25: edge(mm2 or mm,F,R(a+mw,b-mw,c+mw,e-mw),[(0,dp),(field[0],field[1])],None,True); g+=field[0]; d=field[1]
            pl(pm,F,a+g,b-g,c+g,e-g,d,True,wood)
def beside(S,m,v=0.,H=None,wood=False):
    """the plain board behind the casings, left and right of every opening"""
    for h in S.h:
        if h['full']: continue
        lo=v if h['low'] else max(v,h['c'])
        for a,b in((h['a']-h['l'],h['a']),(h['b'],h['b']+h['r'])): pl(m,S.F,a,b,lo,min(H or 99.,h['e']),0.,True,wood)
def w_corr(F,L,H,holes,PITCH=1.72,ST=.34,CH=.3):
    """the plainer passages: machined stiles and long plain panels, all white (Cunard's report on Olympic, August 1911)"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.28,ww=.3,ch=CH); F=S.F; v0,v1=.78,H-CH-.3; w='sf_white'; beside(S,w)
    for x0,x1 in S.cols: framed(F,x0,x1,0.,H,bays(x0,x1,PITCH,ST,.31),[(v0,v1)],w,w,'sf_wh')
    for h in S.h:
        if h['full']: continue
        a,b,c,e=h['a'],h['b'],h['c'],h['e']; x0,x1=a-h['l'],b+h['r']
        for y0,y1,r0,r1 in((e,H,e+h['t']+.2,v1),(0.,c,v0,c-h['w']-.2)):
            if y1-y0>.004: framed(F,x0,x1,y0,y1,[(a+.05,b-.05)] if b-a>.7 and r1-r0>.45 else [],[(r0,r1)],w,w,'sf_wh')
    skirt(S,'sf_wh',.42,.04); reeded(S,H,h=CH,d0=.02,d1=.13); openings(S); KEEP.update(range(k0,CID[0]))
# ================ walls: white over a wooden dado, and all of oak
def dado(S,w,D=3.,rows=((.60,2.52),),pitch=1.9,row='ogee',cap='leaf',st=.33):
    """a framed dado in the wood w up to the height D, with its rail and skirting; it stops at every casing"""
    F=S.F; l,b='sf_'+w+'l','sf_'+w+'b'; rs=S.runs(.05); low=[h for h in S.h if not h['low'] and h['c']-h['w']<D+.1]
    for x0,x1 in solid([(h['a']-h['l'],h['b']+h['r']) for h in S.h if h['low']]+[(h['a']-h['l'],h['b']+h['r']) for h in low],S.L): framed(F,x0,x1,0.,D,bays(x0,x1,pitch,st,.32),rows,l,l,b,row,dp=-.03,mw=.075,wood=True)
    for h in low: x0,x1=h['a']-h['l'],h['b']+h['r']; v1=min(D,h['c']); framed(F,x0,x1,0.,v1,bays(x0,x1,pitch,st,.32) if h['c']-h['w']-.25-rows[0][0]>.5 else [],[(rows[0][0],h['c']-h['w']-.25)],l,l,b,row,dp=-.03,mw=.075,wood=True); [pl(l,F,p,q,h['c'],D,0.,True,True) for p,q in((x0,h['a']),(h['b'],x1))]
    skirt(S,b,.36,.045); c=S.runs(D)
    S.level(b,c,D+.05,[(0,0),(0,.085),(.045,.10)]); S.level(b,c,D+.005,[(0,.10),(.09,.035)],cap,fit=.1 if cap=='leaf' else None); S.level(b,c,D-.085,[(0,.035),(.05,.03),(.06,0)])
def upper(S,D,top,ring,pitch,st,end=.2,under=.22):
    """panels over a dado, between the openings, and above and below windows and sidelights"""
    for x0,x1 in S.cols: [ring(a,b,D,top) for a,b in bays(x0,x1,pitch,st,end)]
    for g in S.groups:
        for v0,v1 in((D,g['c']-under),(g['e']+under,top)): [ring(a,b,v0,v1) for a,b in (bays(g['x0'],g['x1'],pitch,st,end) if v1-v0>.5 else [])]
def overdoor(S,H,CH,ring,pad=.0):
    for h in S.doors:
        v0,v1=h['e']+h['t']+.15,H-CH-.15
        if v1-v0>.34: ring(h['a']+pad,h['b']-pad,v0,v1)
def w_dado(F,L,H,holes,D=3.,CH=.36):
    """white panels with several fine lines over a dado of dark mahogany: Father Browne's photograph of Titanic's A 37, 11 April 1912"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.3,ww=.3,ch=CH); F=S.F; wallr('sf_white',F,0,L,D,H,S.cut()); beside(S,'sf_white',0.,D); dado(S,'ma',D); reeded(S,H,h=CH); openings(S)
    def ring(a,b,c,e): ring_(S,'sf_wb','step',R(a,b,c,e),.15,.014) if min(b-a,e-c)>.75 else ring_(S,'sf_wb','bead2',R(a,b,c,e))
    upper(S,D+.38,H-CH-.3,ring,2.05,.27); overdoor(S,H,CH,lambda a,b,c,e:ring_(S,'sf_wb','bead2',R(a,b,c,e))); KEEP.update(range(k0,CID[0]))
def w_oakb(F,L,H,holes,D=3.,CH=.44):
    """"Bedroom B": white panels in broad stepped mouldings over a dark oak dado, oak door casings: Shipbuilder Fig. 100 (B 63 of Olympic)"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.33,ww=.3,ch=CH); F=S.F; wallr('sf_white',F,0,L,D,H,S.cut()); beside(S,'sf_white',0.,D); dado(S,'od',D)
    S.level('sf_wb',S.high,H,[(0,.30),(.14,.20),(.367,.05)],'reed'); S.level('sf_wh',S.high,H-.367,[(0,.05),(.07,.035),(.075,0)])
    for h in S.h:
        if h['low']: casing(S,h,'sf_odb','sf_odb','ogee',.06,bw=.1)
    openings(S,only='high')
    def ring(a,b,c,e):
        if min(b-a,e-c)<.95: ring_(S,'sf_wb','bead2',R(a,b,c,e)); return
        edge('sf_wb',F,R(a,b,c,e),[(0,0),(.03,.032),(.1833,.012)],'step',True)
    upper(S,D+.30,H-CH-.2,ring,2.35,.2,.16); overdoor(S,H,CH,lambda a,b,c,e:ring_(S,'sf_wb','bead2',R(a,b,c,e))); KEEP.update(range(k0,CID[0]))
def w_oaka(F,L,H,holes,CH=.62):
    """"Bedroom A": varnished oak from floor to cornice, wide panels with hollowed corners and carved sprigs between narrow ones with a carved spray, a plain dado below, white cove above: Shipbuilder Fig. 99 (C 63 of Olympic)"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.3,ww=.28,ch=CH); F=S.F; l,b,o='sf_oal','sf_oab','sf_oao'; T=H-CH; top=T-.2; D=2.72; v0,v1=.55,2.32; u0=3.
    def stretch(x0,x1,lo,hi,dad=True):
        W_=x1-x0; en,st,nw=.17,.24,.8
        if W_<1. or hi-lo<.45: B=[]
        elif W_<1.95: B=[(x0+en,x1-en,W_>1.55)]
        else:
            n=max(1,round((W_-2*en+nw+2*st)/(2.1+nw+2*st))); ww=(W_-2*en-(n-1)*(nw+2*st))/n; B=[]; x=x0+en
            if n==1 and ww>2.75: ww=W_-2*en-nw-st; B=[(x,x+ww,True),(x+ww+st,x+ww+st+nw,False)]
            else:
                for i in range(n):
                    B.append((x,x+ww,True)); x+=ww+st
                    if i<n-1: B.append((x,x+nw,False)); x+=nw+st
        return B
    def field_(x0,x1,z0,z1,lo,hi,B):   # panels flush with their frame, the moulding laid over the joint
        framed(F,x0,x1,z0,z1,[(p,q) for p,q,_ in B],[(lo,hi)],l,l,b,dp=0.,mw=0.,wood=True) if B else pl(l,F,x0,x1,z0,z1,0.,x1-x0<z1-z0,True)
        for p,q,wide in B:
            if wide and hi-lo>1.4:
                edge(b,F,rr(p-.03,q+.03,lo-.03,hi+.03,.2,2,.2,True),[(0,0),(.045,.05),(.12,0)],'ogee',True)
                for x,m in((p+.2+.03,False),(q-.2-.03,True)): orn(o,F,'sprig',x,hi-.2-.03,.056,w=.583,mir=m); orn(o,F,'sprig',x,lo+.2+.03,.056,w=.583,mir=m,down=True)
            else:
                edge(b,F,R(p,q,lo,hi),[(0,0),(.03,.03),(.07,0)],'bead2',True)
                if hi-lo>2. and q-p<1.7: orn(o,F,'chute',(p+q)/2,hi-.50,.03,w=min(.74,q-p-.10))
    for x0,x1 in S.cols:
        B=stretch(x0,x1,u0,top); C=bays(x0,x1,2.05,.3,.17); framed(F,x0,x1,0.,D,C,[(v0,v1)],l,l,b,'ogee',dp=-.028,mw=.07,wood=True); field_(x0,x1,D,T,u0,top,B)
    beside(S,l,0.,None,True)
    for h in S.h:
        if h['full']: continue
        x0,x1=h['a']-h['l'],h['b']+h['r']; z=h['e']+h['t']+.12; e=min(h['e'],T); P=[(h['a']+.02,h['b']-.02,False)] if T-.12-z>.3 else []
        framed(F,x0,x1,e,T,[(p,q) for p,q,_ in P],[(z,T-.12)],l,l,b,dp=0.,mw=0.,wood=True)
        for p,q,_ in P: edge(b,F,R(p,q,z,T-.12),[(0,0),(.02,.02),(.05,0)],'bead2',True); [orn(o,F,'mid',(p+q)/2,y,.026,w=.40) for y in(z,T-.12)]; [orn(o,F,'mid',x,(z+T-.12)/2,.026,w=.30,turn=True) for x in(p,q)]
        if not h['low']:
            zz=h['c']-h['w']-.14; p,q=h['a']-.02,h['b']+.02; low=zz<D+.2; framed(F,x0,x1,0.,h['c'] if low else D,[(p,q)] if min(zz,v1)-v0>.5 else [],[(v0,min(zz,v1))],l,l,b,'ogee',dp=-.028,mw=.07,wood=True)
            if not low: ok=zz-u0>.4; framed(F,x0,x1,D,h['c'],[(p,q)] if ok else [],[(u0,zz)],l,l,b,dp=0.,mw=0.,wood=True); edge(b,F,R(p,q,u0,zz),[(0,0),(.03,.03),(.07,0)],'bead2',True) if ok else 0
    wallr('sf_white',F,0,L,T,H,S.cut()); skirt(S,b,.34,.045); c=S.runs(D)
    S.level(b,c,D+.04,[(0,0),(0,.06),(.05,.075),(.09,.03),(.12,.02),(.12,0)]); S.level(b,S.high,T+.10,[(0,0),(0,.10),(.06,.09)]); S.level(b,S.high,T+.04,[(0,.09),(.12,.0)],'ogee')
    S.level('sf_wb',S.high,H,[(0,.34),(.2,.17),(CH-.10,.05)],'reed')
    for h in S.h: casing(S,h,b,b,'ogee',.055,.1 if h['k']=='port' else 0.,.1)
    openings(S,b,b,sash=b,only='inner',fill='sf_oat'); KEEP.update(range(k0,CID[0]))
# ================ walls: the best passages, lobbies, bathrooms, offices, private promenades
def w_best(F,L,H,holes,PW=.46):
    """passages and lobbies among the best rooms of B and C Decks: pilasters and fielded panels (Cunard's report on Olympic, August 1911); boards below the ceiling that hide pipes and cables, held by gilt straps (surviving straps; Beveridge)"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.28,ww=.28,ch=1.18); F=S.F; T=H-1.18; w='sf_white'; rows=[(.68,2.52),(2.98,T-.24)]; ps=[]
    for h in S.h:   # beside the casings, and the plain board over and under each opening
        if h['full']: continue
        x0,x1=h['a']-h['l'],h['b']+h['r']; pl(w,F,x0,h['a'],0. if h['low'] else h['c'],min(h['e'],T)); pl(w,F,h['b'],x1,0. if h['low'] else h['c'],min(h['e'],T)); pl(w,F,x0,x1,min(h['e'],T),T)
        if not h['low']: zz=h['c']-h['w']-.18; framed(F,x0,x1,0.,h['c'],[(h['a'],h['b'])] if zz-.68>.45 else [],[(.68,min(zz,2.52))],w,w,'sf_wh',field=(.1,-.005))
    def pil(x): ps.append(x); bar('sf_wh',F,x-PW/2,x+PW/2,.62,T-.2,.05,sides='lr'); p,q=max(x-PW/2-.03,0.),min(x+PW/2+.03,L); bar('sf_wh',F,p,q,0.,.62,.085,sides='lrt'); bar('sf_wh',F,p,q,T-.2,T,.09,sides='lrb'); edge('sf_wb',F,R(x-PW/2+.09,x+PW/2-.09,.8,T-.36),[(0,.053),(.045,.053)],'bead2',True)
    for x0,x1 in S.cols:
        W_=x1-x0; n=0 if W_<2.5 else max(1,math.ceil((W_-PW)/6.6-.15)); g=(W_-PW)/n if n else 0; P=[x0+PW/2+i*g for i in range(n+1)] if n else []
        if n and g-PW<1.: P=[]
        us=[x0]+[y for p in P for y in(p-PW/2,p+PW/2)]+[x1]
        for i,(a,b) in enumerate(zip(us,us[1:])):
            if b-a<.01: continue
            if i%2 and P: pl(w,F,a,b,0.,T)
            else: framed(F,a,b,0.,T,bays(a,b,1.8,.32,.2 if P else .22),rows,w,w,'sf_wh',field=(.1,-.004))
        for p in P: pil(p)
    fr=solid([(h['a'],h['b']) for h in S.h if h['full']],L); d=.075
    for a,b in fr: pl(w,F,a,b,T,H,d)
    S.level('sf_wh',fr,T+.09,[(0,d),(.03,d+.045),(.075,d+.03)]); S.level('sf_wb',fr,T+.015,[(0,d+.03),(.075,.0)],'ogee'); S.level('sf_wb',fr,H,[(0,.21),(.16,d)],'ogee')
    skirt(S,'sf_wh',.44,.05)
    for x in(ps or [(a+b)/2 for a,b in S.cols if b-a>=1.6]):
        if .5<x<L-.5: strap(F,x,T,H,d)
    openings(S); KEEP.update(range(k0,CID[0]))
def strap(F,x,T,H,d):
    """gilt strap on the boards: a band of bell flowers and rings, a square carved block at the edge, an acanthus foot below. Drawn from a piece that survives from Olympic; its size is a guess from the photograph"""
    z=T+.10; t=H-.165; bar('sf_orm',F,x-.071,x+.071,z+.09,t,d+.02,sides='lr'); orn('sf_go',F,'strap',x,(z+.09+t)/2,d+.024,w=.142,h=t-z-.09)
    bar('sf_orm',F,x-.158,x+.158,z-.085,z+.09,d+.075); orn('sf_go',F,'block',x,z+.002,d+.08,w=.316); a,b,c,e=OA['foot'][:4]; y0,y1=T-.60,z-.075
    grid('sf_go',[[F(x+s*.15,y0+(y1-y0)*q,h) for s in(-1,0,1)] for q,h in((0,.075),(.5,.088),(1,d+.055))],[[(a+(b-a)*i/2,c+(e-c)*q) for i in range(3)] for q in(0,.5,1)],flip=True)
mat('sf_go',tex='sf_orn.png',nrm='sf_orn_n.png',ns=1.,rough=.36,metal=1.,alpha=True,two=True,bakecol=(.60,.42,.18),web=dict(k='metal',cut=3.3,tint=(.86,.62,.29)))
mat('sf_skirt',(.022,.022,.021),.3,web=dict(k='enamel',cut=3.3))
def w_bath(F,L,H,holes,strip=2.1):
    """bathrooms and lavatories: smooth white enamel with flat upright strips over the joints, a low dark skirting, no dado: photographs of Olympic's bathrooms"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.26,ww=.26,ch=.16); F=S.F; wallr('sf_white',F,0,L,0,H,S.cut()); skirt(S,'sf_skirt',.25,.035); openings(S)
    S.level('sf_wh',S.high,H,[(0,.09),(.05,.075),(.12,.02),(.15,0)])
    def st(x,a,b): bar('sf_wh',F,x-.085,x+.085,a,b,.022,sides='lr')
    for x0,x1 in S.cols: n=max(1,round((x1-x0)/strip)); [st(x0+(x1-x0)*i/n,.25,H-.13) for i in range(1,n)]
    for h in S.doors: st((h['a']+h['b'])/2,h['e']+h['t'],H-.13) if h['b']-h['a']>3.5 else 0
    KEEP.update(range(k0,CID[0]))
def w_office(F,L,H,holes,D=3.6,CH=.36):
    """offices beside the C Deck entrance and the barber's shop: oak dado and casings, white above. The purser's office had an oak surround (wreck); the inside is a guess"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.3,ww=.3,ch=CH); F=S.F; wallr('sf_white',F,0,L,D,H,S.cut()); beside(S,'sf_white',0.,D); dado(S,'oa',D,((.60,D-.42),),1.7,cap='ogee'); reeded(S,H,h=CH)
    for h in S.h: casing(S,h,'sf_oab','sf_oab','ogee',.055,.1 if h['k']=='port' else 0.,.09)
    openings(S,'sf_oab','sf_oab',sash='sf_oab',only='inner',fill='sf_oat'); upper(S,D+.3,H-CH-.3,lambda a,b,c,e:ring_(S,'sf_wb','bead2',R(a,b,c,e)),1.9,.3); KEEP.update(range(k0,CID[0]))
def w_prom(F,L,H,holes):
    """the private promenades of the B Deck suites: dark half timbering with pebble-dashed panels (Thomas Andrews's note on board; the wreck; Shipbuilder p. 90)"""
    k0=CID[0]; S=Lay(F,L,H,holes,aw=.36,ww=.32,ch=.4); F=S.F; b='sf_tib'; wallr('sf_pebble',F,0,L,0,H,S.cut(),sc=(2.,2.)); bd=lambda a,c,x,y,sides='lrtb',up=False:bar(b,F,a,c,x,y,.055,sides=sides,up=up) if c-a>.03 and y-x>.03 else 0
    for x0,x1 in S.runs(.05): bd(x0,x1,0.,.62,'t')
    for x0,x1 in S.high: bd(x0,x1,H-.42,H,'b')
    for v in(3.0,): [bd(x0,x1,v,v+.3,'tb') for x0,x1 in S.runs(v+.15)]
    for x0,x1 in S.cols:
        W_=x1-x0
        if W_<1.: continue
        n=max(1,round(W_/2.6)); g=W_/n
        for i in range(n+1):
            x=min(max(x0+i*g,x0+.16),x1-.16); bd(x-.16,x+.16,.62,3.0,'lr',True); bd(x-.16,x+.16,3.3,H-.42,'lr',True)
    for h in S.h:
        if h['full']: continue
        casing(S,h,b,b,'flat',.075,.1 if h['k']=='port' else 0.,.06)
    openings(S,b,b,sash=b,only='inner',fill='sf_tit'); KEEP.update(range(k0,CID[0]))
mat('sf_pebble',tex='sf_pebble.jpg',rough=.95,lm=True,bakecol=(.405,.346,.253),web=dict(k='stone'))
# ================ ceilings
def beams_(x0,x1,y0,y1,H,w,d,bead=True,panel=None,m='sf_wh'):
    """cased deck beams across the ship, three feet apart, set out from the middle of the room so that the lamp hangs between two of them. panel: a ring of moulding on every bay"""
    k0=CID[0]; c=(y0+y1)/2; W_=y1-y0; n=int((W_/2-.35)/3.-.5+1) if W_>4.2 else 0; ys=sorted([c+s*(1.5+3.*i) for i in range(n) for s in(-1,1)]); C=lambda u,v,e:(u,v,H-e)   # looking up: x to the right, y up the page, so the frame is left-handed
    G=lambda u,v,e:(x0+x1-u,v,H-e)
    for y in ys: bar(m,G,x0,x1,y-w/2,y+w/2,d,sides='tb'); [bar(m,lambda u,v,e,y=y,s=s:(x0+x1-u if s>0 else u,y+s*(w/2+e),H-v),x0,x1,.0,.10,.06,sides='t') for s in(1,-1)] if bead else 0
    if panel:
        e=[y0-w/2]+ys+[y1+w/2]
        for a,b in zip(e,e[1:]):
            if b-a-w>1.: edge('sf_wb',G,R(x0+panel,x1-panel,a+w/2+panel*.75,b-w/2-panel*.75),[(0,.012),(.0833,.012)],'bead2',True)
    KEEP.update(range(k0,CID[0]))
c_plain=lambda x0,x1,y0,y1,H:beams_(x0,x1,y0,y1,H,.34,.26,True,.42)
c_oak=lambda x0,x1,y0,y1,H:beams_(x0,x1,y0,y1,H,.46,.42,True,.45)
def c_bath(x0,x1,y0,y1,H):
    """bare steel beams and two pipes, all painted white"""
    k0=CID[0]; c=(y0+y1)/2; n=int(((y1-y0)/2-.2)/3.-.5+1) if y1-y0>3.6 else 0
    for y in sorted(c+s*(1.5+3.*i) for i in range(n) for s in(-1,1)): bar('sf_wh',lambda u,v,e,y=y:(u,y-.02-e,H-.5+v) ,x0,x1,0.,.5,.0,sides=''); bar('sf_wh',lambda u,v,e,y=y:(x0+x1-u,y+.02+e,H-.5+v),x0,x1,0.,.5,.0,sides=''); bar('sf_wh',lambda u,v,e,y=y:(x0+x1-u,y-.02+v,H-.46-e),x0,x1,0.,.24,.04)
    KEEP.update(range(k0,CID[0]))
    if x1-x0>3 and y1-y0>3: [tube('sf_wh',[(x,y0,H-.62),(x,y1,H-.62)],.055,6,cap=False) for x in(x0+.16,x0+.34)]
# ================ doors
D_W,D_H,D_T=2.4,6.45,.065
def face_(m,mb,side,rows,kind,st=.36,dp=-.035,mw=.05,row='flat'):
    """one side of a door leaf: stiles, rails and sunk panels. rows: [(c,e)] from below; kind: for every panel ' ' plain, 's' top drawn down at the ends, 'h' hollowed corners, 'r' upright reeds, 'v' upright slats with air between them, 'l' level louvres"""
    F=(lambda u,v,d:(D_W-u,D_T+d,v)) if side>0 else (lambda u,v,d:(u,-D_T-d,v)); a,b=st,D_W-st; lv=[.05]+[y for r in rows for y in r]+[.05+D_H]; uv=lambda x,y:(x/3.+.3,y/6.); wd=(M[m]['tex'] or '')!=''
    Q=lambda x0,x1,y0,y1,d,up: board(m,F,x0,x1,y0,y1,d,up)
    for c,e in zip(lv[::2],lv[1::2]): Q(a,b,c,e,0.,False)
    for x0,x1 in((0.,a),(b,D_W)): Q(x0,x1,.05,.05+D_H,0.,True)
    for (c,e),k in zip(rows,kind):
        if k in 'rvl':
            edge(mb,F,R(a,b,c,e),[(0,0.),(.03,.012),(mw,dp)],row if wd else None,True); g=a+mw; W_=b-a-2*mw; z0,z1=c+mw,e-mw
            if k=='r':
                n=7; x=[g+W_*i/n for i in range(n+1)]; V=[]; Fs=[]; U=[]
                for i in range(n):   # each reed: a flat between two hollows
                    q=W_/n; p=[(x[i],dp),(x[i]+q*.22,dp+.03),(x[i]+q*.78,dp+.03),(x[i+1],dp)]
                    for (x0,d0),(x1,d1) in zip(p,p[1:]): o=len(V); V+=[F(x0,z0,d0),F(x1,z0,d1),F(x1,z1,d1),F(x0,z1,d0)]; Fs.append((o,o+1,o+2,o+3)); U.append([uv(x0,z0),uv(x1,z0),uv(x1,z1),uv(x0,z1)])
                add(m,V,Fs,U)
            else:
                flat('sf_slot',F,R(g,g+W_,z0,z1),dp-.012); n=max(3,round((W_ if k=='v' else z1-z0)/(.18 if k=='v' else .12)))
                for i in range(n):
                    if k=='v': q=W_/n; x0=g+q*i; P=[(x0,z0,dp-.01),(x0+q*.78,z0,dp+.028),(x0+q*.78,z1,dp+.028),(x0,z1,dp-.01)]
                    else: q=(z1-z0)/n; y0=z0+q*i; P=[(g,y0,dp+.028),(g+W_,y0,dp+.028),(g+W_,y0+q*.8,dp-.01),(g,y0+q*.8,dp-.01)]
                    quad(m,[F(*p) for p in P],[uv(*p[:2]) for p in P])
            continue
        P=R(a,b,c,e); g=mw
        if k=='s':   # the top edge runs level and is drawn down in a hollow at each end
            C=[(a,e-.10),(a+.07,e-.092),(a+.14,e-.035),(a+.2,e)]; T=C+[(a+b-x,y) for x,y in C[::-1]]; P=[(a,c),(b,c)]+T[::-1]; flat(m,F,[(a,e)]+C,0.,uv); flat(m,F,[(b,e)]+[(a+b-x,y) for x,y in C[::-1]],0.,uv)
        if k=='h':
            q=.17; P=rr(a,b,c,e,q,2,q,True)
            for (x,y),i in(((a,c),0),((b,c),3),((b,e),6),((a,e),9)): flat(m,F,[(x,y)]+P[i:i+3][::-1],0.,uv)
        if k=='h': edge(mb,F,P,[(-.03,0),(.01,.034),(mw,dp)],row if wd else None,True)
        else: edge(mb,F,P,[(0,0.),(mw,dp)],row if wd else None,True)
        Q(a+(mw if k!='h' else .02),b-(mw if k!='h' else .02),c+(mw if k!='h' else .02),e-(mw if k!='h' else .02),dp if k!='h' else dp-.0,True) if k!='s' else flat(m,F,[(min(max(x,a+mw),b-mw),max(y+(mw if y<c+.01 else -mw),c+mw)) for x,y in P],dp,uv)
    return F
def knob_(F,u,v,m,k='sf_nick',seg=8):
    """turned knob on a round rose with a small key plate below: m the knob, k the plate"""
    disc(k,F,u,v,[(.09,0),(.075,.018),(.028,.03)],seg); disc(m,F,u,v,[(.028,.03),(.03,.10),(.082,.145),(.074,.20),(0,.228)],seg)
    bar(k,F,u-.032,u+.032,v-.33,v-.17,.01); bar('sf_dark',F,u-.007,u+.007,v-.275,v-.225,.0125,sides='')
    bar(k,F,u-.045,u+.045,.33,.42,.012,sides=''); bar(k,F,u-.016,u+.016,.359,.391,.075)     # the stud that the catch on the wall takes hold of when the door stands open
def leaf_(m,mb,rows,kind,knob,row,metal):
    for s in(1,-1): F=face_(m,mb,s,rows,kind,row=row); knob_(F,.19 if s>0 else D_W-.19,3.05,knob,metal,8 if row=='flat' and len(rows)<3 else 7)
    for x,k in((0.,-1),(D_W,1)): quad(m,[(x,-k*D_T,.05),(x,k*D_T,.05),(x,k*D_T,.05+D_H),(x,-k*D_T,.05+D_H)],[(0,0),(.05,0),(.05,1),(0,1)])
    quad(m,[(0,-D_T,.05+D_H),(D_W,-D_T,.05+D_H),(D_W,D_T,.05+D_H),(0,D_T,.05+D_H)],[(0,0),(.6,0),(.6,.06),(0,.06)]); bar(metal,lambda u,v,d:(D_W+d,-.035+u,v),0,.07,2.85,3.25,.003)
def leaf_far(m,mb,rows,kind,knob):
    up,lo=(lambda u,v,d:(D_W-u,D_T+d,v)),(lambda u,v,d:(u,-D_T-d,v))
    for F in(up,lo):
        board(m,F,0,D_W,.05,.05+D_H)
        for c,e in rows: edge(mb,F,R(.36,D_W-.36,c,e),[(0,.035),(.05,.002)],None,True)
    for x,k in((0.,-1),(D_W,1)): quad(m,[(x,-k*D_T,.05),(x,k*D_T,.05),(x,k*D_T,.05+D_H),(x,-k*D_T,.05+D_H)],[(0,0),(.05,0),(.05,1),(0,1)])
    for F,x in((up,.19),(lo,D_W-.19)): bar(knob,F,x-.07,x+.07,2.98,3.12,.17,sides='')
def door_(name,m,mb,rows,kind,knob='sf_nick',row='flat',src='',metal='sf_nick'):
    @piece(name,2.4,.2,6.5,body=(),src=src)
    def _(): k0=CID[0]; leaf_(m,mb,rows,kind,knob,row,metal); KEEP.update(range(k0,CID[0]))
    @far(name)
    def _(): k0=CID[0]; leaf_far(m,mb,rows,kind,knob); KEEP.update(range(k0,CID[0]))
CAT='; white enamel with plated furniture: Olympic, 1935 sale catalogue, seen in extract'
door_('door_f','sf_wh','sf_wh',[(.62,2.62),(3.42,5.98)],'s ',src='Shipbuilder 1911 Fig. 111, stateroom C 15 of Olympic'+CAT)
door_('door_fv','sf_wh','sf_wh',[(.62,2.62),(3.42,5.98)],'v ',src='upright slats in the lower panel: entrance doors of B 57, B 58, B 59 of Titanic, photographed by Welch in March 1912'+CAT)
door_('door_fb','sf_wh','sf_wh',[(.42,.95),(1.5,2.62),(3.42,5.98)],'l v',src='slatted upper panel, louvre at the foot: white door in the E Deck passage of Olympic; that it is the pattern of the bathroom doors is a guess'+CAT)
door_('door_oak','sf_oat','sf_oab',[(.55,2.35),(3.05,6.02)],' h','sf_nick','bead2',src='Shipbuilder 1911 Fig. 99, stateroom C 63 of Olympic')
door_('door_oakd','sf_odt','sf_odb',[(.62,2.62),(3.42,5.98)],' r','sf_porc','bead2',src='Shipbuilder 1911 Fig. 100, stateroom B 63 of Olympic',metal='sf_porc')
# ================ lamps
GL=(1.,.84,.62)
@piece('lamp_f',.7,.7,0,body=(),light=[(0,0,-.62,330.,GL,.2)],src='bare round globes: Shipbuilder 1911 Fig. 99; frosted glass on plain porcelain sockets: J. Piek on Olympic, 1911')
def _():
    lathe('sf_nick',[(.09,-.075),(.13,-.05),(.21,-.045),(.225,-.02),(.225,0)],(0,0,0),14); lathe('sf_porc',[(.0,-.15),(.095,-.15),(.105,-.12),(.09,-.075)],(0,0,0),12); ball('sf_bulb',(0,0,-.37),.235,n=8,m=14)
@far('lamp_f')
def _(): lathe('sf_nick',[(.1,-.15),(.225,0)],(0,0,0),6); ball('sf_bulb',(0,0,-.37),.235,n=4,m=6)
def turned(m,prof,c,seg,rep=1.,v=None):
    """a turned body, prof (radius, height) from the bottom up, with the picture wrapped round it rep times; v: the height of every ring in the picture"""
    n=len(prof); v=v or [i/(n-1) for i in range(n)]; grid(m,[[(c[0]+math.cos(a)*r,c[1]+math.sin(a)*r,c[2]+z) for r,z in prof] for a in np.linspace(0,2*np.pi,seg+1)],[[(i/seg*rep,t) for t in v] for i in range(seg+1)])
@piece('lamp_fcorr',.8,.8,0,body=(),light=[(0,0,-1.42,300.,GL,.2)],src='cut glass bowl in a gilt ribbon ring on three scrolled arms, 14 1/2 by 9 in: a fitting that survives from Olympic; cut glass bowls in gilt rims were also seen on the wreck. That this one hung in the passages is a guess')
def _():
    lathe('sf_orm',[(.028,-.15),(.05,-.105),(.115,-.06),(.162,-.025),(.162,0)],(0,0,0),9); lathe('sf_orm',[(0,-.36),(.045,-.325),(.027,-.285),(.066,-.235),(.028,-.185),(.028,-.15)],(0,0,0),6)
    for i in range(3):
        a=i*2*math.pi/3+.5; c,z=math.cos(a),math.sin(a); tube('sf_orm',[(c*r,z*r,h) for r,h in((.05,-.25),(.105,-.175),(.152,-.205),(.150,-.30),(.215,-.385),(.345,-.435))],(.018,.026,.028,.024,.020,.016),4,cap=False)
        a+=math.pi/3; c,z=math.cos(a),math.sin(a); bar('sf_orm',lambda u,v,d,c=c,z=z:(c*(.368+d)-z*u,z*(.368+d)+c*u,v),-.034,.034,-.535,-.405,.036)
    turned('sf_orm',[(.33,-.522),(.375,-.50),(.386,-.465),(.372,-.43),(.33,-.418)],(0,0,0),14)
    turned('sf_bulbc',[(0,-1.208),(.075,-1.165),(.185,-1.065),(.275,-.93),(.325,-.77),(.338,-.62),(.33,-.51)],(0,0,0),14,4.,[0.,.09,.22,.42,.64,.85,1.])
@far('lamp_fcorr')
def _(): lathe('sf_orm',[(.05,-.12),(.16,0)],(0,0,0),5); lathe('sf_orm',[(.34,-.52),(.38,-.46),(.20,-.38),(.03,-.20)],(0,0,0),6); lathe('sf_bulbg',[(0,-1.2),(.26,-.95),(.335,-.51)],(0,0,0),6)
@piece('lamp_fwall',.5,.7,0,body=(),zc=5.6,light=[(0,.42,6.02,75.,GL,.1)],src='gilt bracket with a cut glass shade; that the brackets were gilt is written, their form is a guess')
def _():
    F=lambda u,v,d:(-u,d,v); disc('sf_orm',F,0,5.35,[(.13,0),(.12,.025),(.05,.05),(0,.06)],12,1.3); tube('sf_orm',crom([(0,.04,5.35),(0,.17,5.27),(0,.33,5.29),(0,.41,5.40),(0,.42,5.50)],3),.021,5,cap=False); lathe('sf_orm',[(0,5.47),(.05,5.475),(.078,5.51),(.045,5.56),(0,5.56)],(0,.42,0),9)
    turned('sf_bulbc',[(.048,5.55),(.098,5.60),(.126,5.70),(.122,5.80),(.158,5.90)],(0,.42,0),12,2.,[.1,.3,.55,.8,1.])
@far('lamp_fwall')
def _(): F=lambda u,v,d:(-u,d,v); bar('sf_orm',F,-.1,.1,5.2,5.5,.04); bar('sf_orm',lambda u,v,d:(-u,.04+v,5.3+d),-.02,.02,0,.4,.04); lathe('sf_bulbg',[(.05,5.5),(.14,5.9)],(0,.42,0),6)
@piece('rail_f',6.,.3,3.3,body=(),src='handrail on brackets, first class E Deck passage of Olympic; mahogany and plated metal are a guess')
def _():
    tube('sf_mat',[(-3,.2,3.05),(3,.2,3.05)],.075,8); F=lambda u,v,d:(-u,d,v)
    for x in(-2.5,0,2.5): disc('sf_nick',F,x,2.9,[(.09,0),(.085,.02),(.04,.035),(0,.04)],10); tube('sf_nick',[(-x,.03,2.9),(-x,.15,2.89),(-x,.2,2.94),(-x,.2,2.99)],.022,6)
@far('rail_f')
def _(): box('sf_mat',-3,3,.13,.27,2.98,3.12); [box('sf_nick',x-.03,x+.03,0,.2,2.86,2.98) for x in(-2.5,0,2.5)]
# ================ the finishes
def deck_(d=''):
    """the deck that is being built: the letter in the section name (deckC3), if there is one"""
    for a in sys.argv:
        if re.fullmatch(r'deck[A-G]\d?',a): d=a[4]
    return d
DECK=deck_()
# carpets a cabin may have, by deck; the first is the usual one. A: plain pile (Fig. 107, an A Deck room of Olympic). B: small leaf scroll (Fig. 108, a B Deck room of Olympic). C: the green trellis that survives from a C Deck room of Titanic. D, E and all colours but that green: guesses
CARPETS=dict(A=['sf_c_pgreen','sf_c_pblue','sf_c_pred'],B=['sf_c_sblue','sf_c_srose','sf_c_ssage'],C=['sf_c_trel','sf_c_tblue','sf_c_trose'],D=['sf_c_tblue','sf_c_tsage','sf_c_trose'],E=['sf_c_tsage','sf_c_tblue','sf_c_trose'])
FLOORS=CARPETS.get(DECK,['sf_c_trel','sf_c_tblue','sf_c_trose','sf_c_tsage','sf_c_sblue','sf_c_srose','sf_c_ssage','sf_c_pgreen','sf_c_pblue','sf_c_pred'])
cab=dict(floor=FLOORS[0],floors=FLOORS,ceil='sf_white',lamp='lamp_f',bracket='lamp_fwall')
style('f_plain',w_plain,ceiling=c_plain,door='door_f',jamb='sf_wh',set='mah',**cab)
style('f_dado',w_dado,ceiling=c_plain,door='door_f',jamb='sf_wh',set='mah',**cab)
style('f_oakb',w_oakb,ceiling=c_oak,door='door_oakd',jamb='sf_odt',set='oak',**cab)
style('f_oaka',w_oaka,ceiling=c_oak,door='door_oak',jamb='sf_oat',set='oak',**{**cab,'floor':'sf_c_trel','floors':['sf_c_trel']})     # the surviving carpet was matched to the photograph of such a room
style('f_corr',w_corr,floor='sf_lino',ceil='sf_white',lamp='lamp_fcorr',bracket='lamp_fwall',door='door_f',jamb='sf_wh',set='mah')
style('f_corrbc',w_best,floor='sf_lino',ceil='sf_white',lamp='lamp_fcorr',bracket='lamp_fwall',door='door_f',jamb='sf_wh',set='mah')
style('f_lobby',w_best,floor='sf_lino',ceil='sf_white',lamp='lamp_f',bracket='lamp_fwall',door='door_f',jamb='sf_wh',set='mah')
style('f_bath',w_bath,floor='sf_harl',floors=['sf_harl','sf_oct'],ceil='sf_white',ceiling=c_bath,lamp='lamp_f',bracket=None,door='door_fb',jamb='sf_wh',set='wht')
for n_ in('f_lav','f_bathpub'): style(n_,w_bath,floor='sf_oct',floors=['sf_oct','sf_harl'],ceil='sf_white',ceiling=c_bath,lamp='lamp_f',bracket=None,door='door_fb',jamb='sf_wh',set='wht')
style('f_office',w_office,floor='sf_lino',floors=['sf_lino','sf_fleur'],ceil='sf_white',ceiling=c_plain,lamp='lamp_f',bracket='lamp_fwall',door='door_f',jamb='sf_oat',set='oak')     # sf_fleur: the barber's shop
style('f_prom',w_prom,floor='sf_deck',ceil='sf_white',lamp='lamp_f',bracket='lamp_fwall',door='door_f',jamb='sf_tit',set='mah')
# ================ which cabin has which finish. The thirty-three decorated staterooms are in styles_period*.py; every cabin that is not named here has f_plain
S_A='B55 B56 C59 C61 C66 C68 C85 C89 C92 B87 B88'; G_A='B75 B76'     # "Bedroom A": lists by specialists on a forum (B87 and B88 are given twice, as A and as B); then two guesses
S_B='B65 B66 B71 B72 B77 B78 B83 B84 B89 B90 C73 C76 C78 C80 C87'; G_B='C69 C71 C91 C93 C94 C96 C98 C100 C102'     # "Bedroom B": the same; then guesses, the outer rooms of C Deck that nobody names
O_D='A37'; G_D='A36 B93 B94 B95 B96 B97 B98 B99 B100 B101 B102'     # the mahogany dado: Father Browne's photograph of Titanic's A 37; then guesses, the other rooms that Titanic had and Olympic had not
STYLE_OF={c:f for t,f in((S_A+' '+G_A,'f_oaka'),(S_B+' '+G_B,'f_oakb'),(O_D+' '+G_D,'f_dado')) for c in t.split()}
STYLE_GRADE={c:g for t,g in((O_D,'O'),(S_A+' '+S_B,'S'),(' '.join((G_A,G_B,G_D)),'G')) for c in t.split()}; STYLE_POOL=['f_plain']
def floor_of(cabin):
    """the carpet for a cabin written A20 or C-78: green trellis for every second room of C Deck, the other colours in turn"""
    d,n=cabin[0],int(re.sub(r'\D','',cabin) or 0)
    if STYLE_OF.get(d+str(n))=='f_oaka': return 'sf_c_trel'
    q=CARPETS.get(d,['sf_c_trel']); i=(n+1)//2     # neighbours on one side of the ship differ by two
    return q[0] if d=='C' and i%2 else q[1+i//2%2] if d=='C' else q[i%len(q)]
