"""First class lounge, A Deck. Size from The Shipbuilder, 1911: 59 x 63 ft, 12 ft 3 in high. Walls, bays, pillars, doors and every chair are read off its Fig. 80; the look follows Robert Welch's photograph of Olympic's lounge, 1911.
X starboard from the centre line, Y forward from the after wall (0) to the forward wall (59), Z up from the floor."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('rooms/_louis.py').read()); exec(open('tex_fix_soft.py').read())
pi=math.pi; rs=np.random.default_rng(5); HC=12.25; D0=3.0; XX=lambda v:(v-415)/12.4; YY=lambda u:(u-240)/12.15; PT=lambda u,v:(XX(v),YY(u))
mat('oakp',tex='r_oak.jpg',nrm='r_oak_n.jpg' if 0 else 'r_oak_n.png',rough=.42,ns=.3,lm=True,bakecol=(.46,.30,.155),web=dict(cut=1.6)); mat('mould',(.435,.275,.140),.42,web=dict(k='varnish')); mat('carve',(.53,.345,.185),.45,web=dict(k='varnish')); mat('ceil',(.80,.78,.72),.6,lm=True); mat('cmould',(.78,.755,.69),.5); mat('orn',tex='r_orn.png',rough=.45,alpha=True,two=True,bakecol=(.40,.27,.12)); mat('gilt',(.72,.50,.22),.34,1.)
# cloths, carpet, marble and glass: tex_fix_lounge.py. Pattern and size are measured in Welch's photograph; the green of the velvet is documented for Titanic; exact shades are guesses
CU,CV=2.5,4.445; VT=2.60; tv=lambda vd:1-(vd+.10)/VT; VS=(2.056,VT)   # one repeat of the carpet and of the velvet in feet. tv: height on the velvet, .665 is the middle of its great flower
mat('carpet',tex='tf_locarp.jpg',nrm='tf_locarp_n.png',rough=.96,ns=.9,lm=True,bakecol=(.215,.232,.115),web=dict(k='pile')); mat('tap',tex='tf_lovelv.jpg',nrm='tf_lovelv_n.png',rough=.93,ns=.8,bakecol=(.334,.376,.216),web=dict(cut=2.)); mat('silk',tex='tf_locush.jpg',nrm='tf_locush_n.png',rough=.62,ns=.7,bakecol=(.289,.380,.218),web=dict(k='cloth',cut=9.)); mat('cordg',tex='tf_cord_v.jpg',nrm='tf_cord_n.png',rough=.8,ns=.7,bakecol=(.07,.13,.06),web=dict(k='cloth',cut=9.)); mat('cordp',tex='tf_cord_l.jpg',nrm='tf_cord_n.png',rough=.75,ns=.8,bakecol=(.30,.34,.20),web=dict(k='cloth',cut=9.))
mat('wal2',(.100,.029,.0125),.27,web=dict(k='varnish',cut=1.4)); mat('mahog',tex='tf_lomahog.jpg',rough=.30,bakecol=(.131,.027,.009),web=dict(k='varnish',cut=1.4)); mat('band',(.30,.115,.042),.20,web=dict(k='varnish')); mat('inlay',(.62,.46,.22),.25,web=dict(k='varnish'))
mat('marble',tex='tf_lomarb.jpg',rough=.16,bakecol=(.386,.392,.366)); mat('iron',tex='tf_loiron.jpg',nrm='tf_loiron_n.png',rough=.55,ns=1.,bakecol=(.05,.05,.05)); mat('mirror',(.66,.67,.66),.02,1.); mat('bulb',(1,.84,.62),.4,emit=6.); mat('shade',tex='tf_loglass.jpg',rough=.7,emit=1.55,two=True,bakecol=(1.,.76,.50),web=dict(glow=False)); mat('beads',(.86,.80,.66),.12,web=dict(k='glaze')); mat('lace',(.80,.77,.70),.9)
mat('winl',tex='tf_lolead.jpg',rough=.2,emit=1.25,web=dict(glow=False)); mat('muse',tex='tf_lomuse.jpg',rough=.2,emit=1.25,web=dict(glow=False)); mat('pane',(.9,.93,.92),.03,web=dict(clear=1)); mat('litc',tex='tf_locurt.jpg',rough=.7,emit=.62,web=dict(glow=False)); mat('giltc',(.56,.36,.115),.36,web=dict(k='enamel')); mat('curt',tex='tf_locurt.jpg',nrm='tf_locurt_n.png',rough=.72,ns=.5,two=True,bakecol=(.648,.599,.360),web=dict(k='cloth')); mat('heatg',tex='tf_grille.png',nrm='tf_grille_n.png',rough=.36,metal=.9,ns=.9,alpha=True,two=True,bakecol=(.48,.32,.10),web=dict(k='metal',cut=9.))
mat('books',tex='r_books.jpg',rough=.7,bakecol=(.12,.07,.04)); mat('dial',tex='r_clock.jpg',rough=.4,bakecol=(.75,.72,.64)); mat('dark',(.014,.012,.012),.7); mat('bronze',(.16,.095,.045),.36,.85); mat('coal',(.02,.018,.017),.8); mat('fire',(1,.30,.06),.9,emit=1.6,web=dict(fire=1)); mat('brass',(.66,.46,.2),.28,1.)
def WL(p,q):   # wall from p to q, room on the left of travel
    L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); return (lambda u,v,d:(p[0]+t[0]*u+n[0]*d,p[1]+t[1]*u+n[1]*d,v)),L
CZ0,CZ1=10.95,HC
def corn(F,a,b): [slab('mould',F,a,b,z0,z1,0,d) for z0,z1,d in((10.95,11.05,.08),(11.05,11.25,.14),(11.55,11.7,.18),(11.7,11.95,.34),(11.95,HC,.5))]
def dado(F,a,b,skip=()):
    slab('mould',F,a,b,0,.5,0,.12); slab('mould',F,a,b,D0-.14,D0,0,.14); slab('mould',F,a,b,D0-.26,D0-.14,0,.07); n=max(1,round((b-a)/2.6)); w=(b-a)/n
    if b-a>.8: [flat(F,a+i*w+.2,a+(i+1)*w-.2,.75,D0-.45) for i in range(n) if not any(p-.1<a+(i+.5)*w<q+.1 or p<a+i*w+.3<q or p<a+(i+1)*w-.3<q for p,q in skip)]
mat('carvr',tex='tf_locarv.png',nrm='tf_locarv_n.png',rough=.44,ns=.8,alpha=True,bakecol=(.40,.26,.135),web=dict(k='varnish',cut=9.))
import json as _js
_cj=_js.load(open('tex/tf_locarv.json')); _ch=np.load('tex/tf_locarv_h.npy').astype(float)/1000
def carved(name,box,mir=False,step=14):   # carved oak in real relief, built from the height map of tex_fix_lounge_carve.py; far away a flat picture of it. u runs from the middle, v up from the lower edge
    x,y,w,h=_cj['box'][box]; W,H=_cj['size']; q=_cj['px']; sg=-1 if mir else 1
    GRP[0]='i_'+name; nx,ny=round(w/step),round(h/step); X=np.linspace(0,w-1,nx+1); Y=np.linspace(0,h-1,ny+1); S_=lambda a,b:_ch[min(int((y+b)/2),_ch.shape[0]-1),min(int((x+a)/2),_ch.shape[1]-1)]
    V=[(sg*(a-w/2)/q,.012+.92*max(S_(a,b),S_(min(a+4,w-1),b),S_(max(a-4,0),b)),(h-b)/q) for b in Y for a in X]; U=[((x+a)/W,1-(y+b)/H) for b in Y for a in X]; Q=[]
    for j in range(ny):
        for i in range(nx):
            c=_ch[int((y+Y[j])/2):int((y+Y[j+1])/2)+1,int((x+X[i])/2):int((x+X[i+1])/2)+1]
            if c.size and c.max()>0: k=j*(nx+1)+i; f=(k,k+nx+1,k+nx+2,k+1); Q.append(f[::sg])
    us=sorted({k for f in Q for k in f}); ix={k:i for i,k in enumerate(us)}; KEEP.add(CID[0]); add('carvr',[V[k] for k in us],[tuple(ix[k] for k in f) for f in Q],[[U[k] for k in f] for f in Q])
    GRP[0]='i_'+name+'~'; f=[(-w/2/q,.045,0),(w/2/q,.045,0),(w/2/q,.045,h/q),(-w/2/q,.045,h/q)]; e=.004; uu=[(x/W+e,1-(y+h)/H+e),((x+w)/W-e,1-(y+h)/H+e),((x+w)/W-e,1-y/H-e),(x/W+e,1-y/H-e)]; uu=[uu[k] for k in(1,0,3,2)] if mir else uu; KEEP.add(CID[0]); quad('carvr',f[::-1],uu[::-1]); GRP[0]='main'
for n_,b_,m_ in(('rhead','head',0),('rheadm','head',1),('rfoot','foot',0),('rfootm','foot',1),('phead','phead',0),('pfoot','pfoot',0),('rcrest','crest',0),('rwfoot','wfoot',0),('rdoor','door',0)): carved(n_,b_,m_)
def hangup(name,F,u,v,d=0.): p,q=F(u,v,d),F(u+1.,v,d); INST.setdefault(name,[]).append((p[0],p[1],v,math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]))))   # put a shared piece on a wall
_alt=[0]
def rococo(F,a,b,z0=3.55,z1=10.5,k=1.):   # carved panel: narrow ones have a different scroll at head and foot, wide ones a shell and a rose in the middle (Welch photograph)
    w=b-a; c=(a+b)/2; S=lambda P,r,n=5:tube('mould',crom([F(u,v,.028) for u,v in P],n),r,6)
    if w<2.3:
        _alt[0]^=1; m=_alt[0]; g=-1 if m else 1; hangup('rheadm' if m else 'rhead',F,c+g*.06,z1-1.93); hangup('rfootm' if m else 'rfoot',F,c+g*.057,z0-.03)
        for s in(-1,1): tube('mould',[F(c+s*.79,z1-1.92,.028),F(c+s*.79,z0+1.74,.028)],.046,6); tube('mould',[F(c+s*.70,z1-2.05,.018),F(c+s*.70,z0+1.85,.018)],.020,5)
        return
    hangup('rcrest',F,c,z1-1.13); hangup('rwfoot',F,c,z0-.02)
    for s in(-1,1):
        e=lambda q:c+s*(w/2-q); x3=max(.95,w/2-.44); S([(c+s*.93,z1-.90),(c+s*x3,z1-.66),(e(.20),z1-.62),(e(.03),z1-.82),(e(0),z1-1.35)],.046); S([(e(0),z1-1.33),(e(0),z0+1.42)],.046,1); S([(e(0),z0+1.44),(e(.02),z0+.98),(e(.16),z0+.74),(c+s*x3,z0+.70),(c+s*.93,z0+.60)],.046)
        S([(c+s*max(.90,x3-.05),z1-.84),(e(.24),z1-.75),(e(.13),z1-.92),(e(.11),z1-1.40),(e(.11),z0+1.48),(e(.13),z0+1.04),(e(.26),z0+.87),(c+s*max(.90,x3-.05),z0+.82)],.019,4)
def pilr(F,c,w=.42):   # pilaster with carved cartouches and a bracket pair at the head
    slab('oakp',F,c-w,c+w,D0,10.95,0,.16); flat(F,c-w+.09,c+w-.09,D0+.35,10.4,.16); slab('oakp',F,c-w-.05,c+w+.05,0,D0,0,.2); flat(F,c-w+.07,c+w-.07,.7,D0-.4,.2)
    hangup('phead',F,c,8.42,.165); hangup('pfoot',F,c,3.42,.165)
    for s in(-1,1): P=crom([(.16,9.95),(.30,10.05),(.27,10.35),(.42,10.75),(.72,10.95)],4); grid('carve',[[F(c+s*w*.55+q,z,d) for d,z in P] for q in(-.12,0,.12)],[[(0,0)]*len(P)]*3,flip=True); [tube('carve',[F(c+s*w*.55+q,z,d) for d,z in P],.03,5) for q in(-.12,.12)]
def sconce(F,u,v,e=34):   # three gilt branches springing from one twisted stem, flame shaped lamps (Welch photograph)
    lamp(*F(u,v+.2,.9),e*2,(1,.76,.50),.2); hangup('sconce',F,u,v)
def sconce_():
    GRP[0]='i_sconce'; u=v=0.; F=lambda a,b,d:(a,d,b)
    k=lambda P,r0,r1,s=6:tube('gilt',crom([F(u+a,v+b,d) for a,b,d in P],5),np.linspace(r0,r1,(len(P)-1)*5+1),s); k([(.10,-1.38,.06),(.02,-1.10,.12),(.09,-.80,.16),(-.03,-.50,.20),(.06,-.22,.22)],.022,.050); k([(-.12,-1.20,.05),(-.02,-.95,.12),(-.09,-.70,.18),(.05,-.42,.20)],.016,.040)
    for a,z0 in((-1,-.10),(0,.20),(1,-.10)):
        k([(0,-.62,.18),(a*.20-.05*(a==0),-.66 if a else -.35,.30),(a*.42+.06*(a==0),-.55 if a else -.12,.40),(a*.47,z0-.02,.42)],.036,.024); q=F(u+a*.47,v+z0,.42); lathe('gilt',[(0,-.02),(.10,.0),(.125,.045),(.05,.05),(.045,.12),(.06,.17),(.05,.20),(0,.20)],q,10); ball('bulb',(q[0],q[1],q[2]+.36),(.062,.062,.15),n=6,m=10); lathe('bulb',[(.035,0),(.006,.13)],(q[0],q[1],q[2]+.48),8)
        [leaf_('gilt',F,u+a*.47,v+z0+.02,.15,r,.035,.44) for r in(-.5,pi+.5)]
    [leaf_('gilt',F,u+x,v+y,l,r,.06,.10) for x,y,l,r in((.02,-.62,.34,2.2),(0,-.62,.34,.9),(.03,-.75,.40,-1.2),(0,-.85,.38,-2.0),(.02,-.40,.30,1.5),(.04,-1.05,.30,-1.45))]; GRP[0]='main'
sconce_()
def cartouche(F,u,v,k=1.,clock=False):   # gilt cartel clock or barometer
    [leaf_('gilt',F,u,v,l*k,a,.10*k,.08) for l,a in((1.15,pi/2),(.85,pi/2+.5),(.85,pi/2-.5),(1.35,-pi/2),(.95,-pi/2+.4),(.95,-pi/2-.4))]; [scroll('gilt',F,u+s*.38*k,v+q*k,.24*k,r,s,1.2,.05*k,.10) for s in(-1,1) for q,r in((.45,pi/2),(-.45,-pi/2))]; n=24; add('dial',[F(u+.34*k*math.cos(t),v+.34*k*math.sin(t),.17) for t in np.linspace(0,2*pi,n+1)[:-1]],[tuple(range(n))],[[(.5+.49*math.cos(t),.5+.49*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]]); tube('gilt',[F(u+.36*k*math.cos(t),v+.36*k*math.sin(t),.17) for t in np.linspace(0,2*pi,n+1)],.05*k,6,cap=False)
WZ=(3.35,9.7)
def drape(F,a,b,zt,zb,s,d=-.10,over=.40,tie=5.05):   # one half of a pair of pale silk curtains: gathered at the transom, tied back low. s: the side it hangs on
    w=b-a; x=lambda q:(a+q) if s<0 else (b-q); N=24; G=[]; Z=np.r_[np.linspace(zt+.10,tie+.35,7),np.linspace(tie+.18,tie-.18,4),np.linspace(tie-.45,zb,5)]; V_=[]; sp=0.; pz=Z[0]
    for z in Z:
        t=(zt-z)/(zt-tie); wd=np.interp(z,[zb,tie-.45,tie,tie+.5,(zt+tie)/2,zt],[w*.21,w*.17,.20,w*.17,w*(over-.06),w*over]); dp=np.interp(z,[zb,tie-.3,tie,tie+.4,zt-.2,zt],[.055,.045,.022,.040,.050,.035]); lean=np.interp(z,[zb,tie,zt],[.0,.05,0.]); G.append([F(x(-.05+wd*q),z,d+lean+dp*math.sin(q*2*pi*5.5+.6*math.sin(q*9)*(1-abs(2*t-1)))) for q in np.linspace(0,1,N)]); V_.append((z-zt)/2.25)
    grid('curt',G,[[(q*2.6*over*w/1.5,v) for q in np.linspace(0,1,N)] for v in V_]); P=[F(x(-.04+.27*q),tie+.16*(1-q)**2-.02,d+.05+.085*math.sin(pi*q)**.5) for q in np.linspace(0,1,9)]; cord('cordp',P,.026,6,.10); lathe('brass',[(0,-.05),(.06,-.03),(.075,.02),(.03,.06),(0,.07)],F(x(-.10),tie+.17,d+.03),8); t0=P[4]; lathe('cordp',[(.02,0),(.042,-.04),(.03,-.09),(.045,-.12),(.05,-.40),(0,-.40)],(t0[0],t0[1],t0[2]-.01),8)
def wind(F,a,b,cur=True,sq=False):   # the bays look out through straight headed windows with an oval in the top light, the slanting sides through round headed ones (Welch photograph)
    c=(a+b)/2; w=(b-a)/2; zt=8.42; TOP=9.95
    if sq: P=[(a,WZ[0]),(b,WZ[0]),(b,TOP),(c,TOP),(a,TOP)]
    else: P=arch(c,WZ[0],w,WZ[1]-WZ[0]-w*.75,14); P=P[:2]+[(x,min(z,WZ[1]-w*.75+(z-(WZ[1]-w*.75))*.75)) for x,z in P[2:]]
    grid('mould',[[F(*p,d) for d in(0,-.55)] for p in P+[P[0]]],[[(0,0)]*2]*(len(P)+1)); ring('mould',F,P,[(-.16,0),(-.16,.08),(-.05,.13),(.04,.06),(.04,0)]); ring('mould',F,P,[(0,-.42),(.10,-.42),(.10,-.5)]); slab('mould',F,a,b,zt-.02,zt+.20,-.49,-.36); slab('mould',F,a,b,zt+.05,zt+.13,-.36,-.31)
    uvw=lambda x,z:((x-c)/1.75+.5,(z-WZ[0])/3.5)
    if sq:
        oz=(zt+.2+TOP)/2; rx,rz=.98,.66; el=[(c+rx*math.cos(t),oz+rz*math.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]]; k=int(abs(F(c,0,0)[1])*2)%2; poly('muse',F,el,-.485,uvf=lambda x,z:(.5+(x-c)/rx*.49,(.75 if k else .25)+(z-oz)/rz*.245)); poly('winl',F,[(a,zt+.2),(b,zt+.2),(b,TOP),(a,TOP)],-.50,uvf=uvw); tube('mould',[F(*p,-.45) for p in el+[el[0]]],.050,6,cap=False); tube('mould',[F(c+(p[0]-c)*1.07,oz+(p[1]-oz)*1.07,-.47) for p in el+[el[0]]],.022,5,cap=False); [slab('mould',F,c+s*(rx+.02)-.02,c+s*(rx+.02)+.02,zt+.2,oz-.18,-.49,-.44) for s in(-1,1)]; [slab('mould',F,c+s*(rx+.02)-.02,c+s*(rx+.02)+.02,oz+.18,TOP,-.49,-.44) for s in(-1,1)]
        A=[(a+.10,WZ[0]+.10),(b-.10,WZ[0]+.10)]+[(c+(w-.10)*math.cos(t),7.62+.62*math.sin(t)) for t in np.linspace(0,pi,19)]; around('mould',F,A,a,b,WZ[0],zt,-.46); poly('winl',F,A,-.50,uvf=uvw); tube('mould',[F(*p,-.45) for p in A+[A[0]]],.040,5,cap=False); slab('mould',F,c-.035,c+.035,WZ[0],8.20,-.49,-.42)
    else: poly('winl',F,P,-.5,uvf=uvw); slab('mould',F,c-.035,c+.035,WZ[0],zt,-.49,-.42); hangup('rcrest',F,c,9.63,.04)
    if cur: [drape(F,a,b,zt+.02,WZ[0]-.12,s) for s in(-1,1)]; tube('brass',[F(a-.10,zt+.07,-.12),F(b+.10,zt+.07,-.12)],.022,6)
    lamp(*F(c,6.6,.35),105,(.90,.95,1.),b-a-.2,'AREA',h=5.4,to=F(c,4.,12))
    return P
def heater(F,a,b):   # pierced brass cover of a heater, low in the wall. brass covers at floor level are in the sale list of 1935; where each one stood is a guess
    ring('brass',F,[(a,.62),(b,.62),(b,2.42),(a,2.42)],[(-.02,.02),(-.02,.075),(.05,.085),(.09,.05),(.09,.02)]); rect('dark',F,a,b,.62,2.42,.022); r=round((b-a)/1.5); n=max(1,r); w=(b-a-.10)/n; [(rect('heatg',F,a+.05+i*w,a+.05+(i+1)*w,.67,2.37,.06,uv=(.03,.97,.03,.97)),slab('brass',F,a+.05+i*w-.03,a+.05+i*w+.03,.62,2.42,.05,.08) if i else None) for i in range(n)]
def wallseg(p,q,els,cor=True,da=True):
    """els: (kind,a,b). kinds: win, pan, pil, mir, door"""
    F,L=WL(p,q); W=[(a,b) for k,a,b in els if k in('win','wis')]; Dr=[(a,b) for k,a,b in els if k=='door']; Ps=[]
    for k,a,b in els:
        if k in('win','wis'): Ps.append((a,b,wind(F,a,b,sq=k=='wis')))
        elif k=='hea': heater(F,a,b)
        elif k=='pan': rococo(F,a,b)
        elif k=='pil': pilr(F,(a+b)/2,(b-a)/2)
        elif k=='mir': c=(a+b)/2; Q=curve(a,b,3.5,10.35,.75); add('mirror',[F(*x,.03) for x in Q],[tuple(range(len(Q)))],[[(0,0)]*len(Q)]); tube('mould',[F(*x,.06) for x in Q+[Q[0]]],.12,8,cap=False); tube('gilt',[F(c+(x[0]-c)*.955,7+(x[1]-7)*.975,.06) for x in Q+[Q[0]]],.028,5,cap=False); hangup('rcrest',F,c,9.62,.05); hangup('rwfoot',F,c,3.12,.05)
        elif k=='sco': sconce(F,(a+b)/2,6.9)
    xs=[0]+[(b0+a1)/2 for (a0,b0),(a1,b1) in zip(W,W[1:])]+[L]
    if W: [around('oakp',F,Pq,xs[i],xs[i+1],D0,HC,0) for i,(a,b,Pq) in enumerate(Ps)]
    else: wallr('oakp',F,0,L,D0,HC,[(a,b,D0,8.35) for a,b in Dr])
    wallr('oakp',F,0,L,0,D0,[(a,b,-1,D0+1) for a,b in Dr])
    if cor: corn(F,0,L)
    e=[0]+[x for d in Dr for x in(d[0]-.32,d[1]+.32)]+[L]
    if da: [dado(F,a,b,[(p,q) for k,p,q in els if k=='hea']) for a,b in zip(e[::2],e[1::2]) if b-a>.15]
    return F,L
def both(p,q,els,**k):   # and the same mirrored to the other side of the ship
    wallseg(p,q,els,**k); L=math.hypot(q[0]-p[0],q[1]-p[1]); wallseg((-q[0],q[1]),(-p[0],p[1]),[(k_,L-b,L-a) for k_,a,b in els[::-1]],**k)
# ---------------- floor and outer walls. starboard side listed, port mirrored
BXa,BXb=28.2,31.4; YB=[0,9.05,29.2,49.6,59.0]
fl=[(-19.9,0),(-10,0)]; HUL=[(BXa,0),(BXa,10.7),(BXb,13.4),(BXb,25.3),(BXa,28.6),(BXa,30.2),(BXb,33.7),(BXb,45.7),(BXa,48.1),(BXa,59)]
for a,b in((0,14.75),(14.75,29.5),(29.5,44.25),(44.25,59)): rect('carpet',lambda u,v,d:(u,v,0.),-BXa,BXa,a,b,sc=(CU,CV))
for s in(1,-1):
    for y0,y1,ya,yb in((10.7,28.6,13.4,25.3),(30.2,48.1,33.7,45.7)): p=[(s*BXa,y0),(s*BXb,ya),(s*BXb,yb),(s*BXa,y1)]; [add(m,[(*q,z) for q in p],[(0,1,2,3)],[[(q[0]/CU,q[1]/CV) if m=='carpet' else (q[0]/4,q[1]/4) for q in p]]) for m,z in(('carpet',0),('ceil',HC))]
both((BXa,0),(BXa,9.05),[('win',2.4,5.9)]); both((BXa,9.05),(BXa,10.7),[]); both((BXa,10.7),(BXb,13.4),[('win',.75,3.45)]); both((BXb,13.4),(BXb,25.3),[('wis',.9,4.7),('sco',5.55,6.35),('wis',7.2,11.0),('hea',1.35,4.25),('hea',7.65,10.55)]); both((BXb,25.3),(BXa,28.6),[('win',1.05,3.55)]); both((BXa,28.6),(BXa,30.2),[])
both((BXa,30.2),(BXb,33.7),[('win',1.1,3.6)]); both((BXb,33.7),(BXb,45.7),[('wis',.9,4.7),('sco',5.6,6.4),('wis',7.3,11.1),('hea',1.35,4.25),('hea',7.75,10.65)]); both((BXb,45.7),(BXa,48.1),[('win',.65,3.35)]); both((BXa,48.1),(BXa,59),[('win',4.3,7.8)])
# partitions between the bays, both faces, with sofa mirrors
for y,x0,x1,mir in((9.05,18.7,BXa,0),(29.4,18.7,BXa,1),(49.6,18.7,BXa,1)):
    L=x1-x0; e=[('pil',.02,.86),('pan',1.15,2.75),('sco',1.75,2.15),('mir',3.1,7.3),('pan',7.6,9.2)] if mir or 1 else []
    for s in(1,-1):
        a,b=(s*x0,s*x1); 
        for yy,fl_ in((y+.22,1),(y-.22,-1)):
            p,q=((a,yy),(b,yy)); p,q=(p,q) if (b>a)==(fl_>0) else (q,p); rev=p[0]!=a; wallseg(p,q,[(k,L-d,L-c) for k,c,d in e[::-1]] if rev else e)
        F,l=WL((s*x0,y-.22*s),(s*x0,y+.22*s)); rect('oakp',F,0,.44,0,HC); slab('mould',F,-.1,.54,10.95,HC,0,.3)
# after wall: casing in the middle, doors either side; alcove stubs
wallseg((-BXa,0),(-18.6,0),[('mir',2.8,6.8)]); wallseg((18.6,0),(BXa,0),[('mir',2.8,6.8)])
def arched(F,a,b,z1=7.0,back=.62):   # casing of an arched oak door (Welch photograph). the leaves are repeated pieces that open by themselves
    c=(a+b)/2; w=(b-a)/2; P=arch(c,.0,w,z1-w,16); around('oakp',F,P,a-.42,b+.42,0,8.4,-.03); ring('mould',F,P,[(0,-.10),(0,.14),(-.14,.22),(-.32,.14),(-.32,0)]); grid('mould',[[F(*p,d) for d in(-.03,-back)] for p in P[1:]+[P[0]]],[[(0,0)]*2]*len(P)); hangup('rdoor',F,c,z1+.30,.03); quad('oakt',[F(a,.012,.03),F(b,.012,.03),F(b,.012,-back),F(a,.012,-back)],[(0,0),((b-a)/3,0),((b-a)/3,.2),(0,.2)])
def leafdoor(name,w,z1,pair=False):   # an oak leaf with small panes above and a carved panel below; hinge at x 0. pair: one half of a pair under a single arch
    GRP[0]='i_'+name; t=.075; r=w if pair else w/2; cx=w if pair else w/2; zs=z1-r; top=lambda x,k=0.:zs+math.sqrt(max(0.,(r-k)**2-min(r-k,abs(x-cx))**2)); si,me=.34,(.24 if pair else .34); zb=3.05
    X1=np.linspace(0,w,17); X2=np.linspace(si,w-me,17); O=[(0,.03),(w,.03)]+[(x,top(x)) for x in X1[::-1]]; I=[(si,zb),(w-me,zb)]+[(x,top(x,.32)) for x in X2[::-1]]; n=len(O)
    for s in(1,-1):
        F=lambda u,v,d,s=s:(u,s*(t+d),v); KEEP.add(CID[0]); add('oakt',[F(*p,0) for p in O]+[F(*p,0) for p in I],[(i,(i+1)%n,(i+1)%n+n,i+n)[::s] for i in range(n)],[[(p[0]/4,p[1]/4) for p in q][::s] for q in[(O[i],O[(i+1)%n],I[(i+1)%n],I[i]) for i in range(n)]])
        ring('mould',F,I,[(0,-t),(0,.03),(-.05,.045),(-.09,0)]); m=(si+w-me)/2; h=(w-me-si)/2; flat(F,si-.02,w-me+.02,.42,2.55,0.); drop('carve',F,m,2.42,min(1.,h*.9),.04); [leaf_('carve',F,m,2.70,h*.95,q,.08,.05) for q in(.12,pi-.12)]; ball('brass',F(w-.13 if pair or 1 else .13,3.25,.13),(.075,.075,.075)); tube('brass',[F(w-.13,3.25,0),F(w-.13,3.25,.012)],.10,12)
        nx=3 if pair else 4; [slab('mould',F,x-.016,x+.016,zb,top(x,.32),-.03,.02) for x in np.linspace(si,w-me,nx+1)[1:-1]]
        for z in np.arange(zb+.78,z1-.4,.78): x0=max(si,cx-math.sqrt(max(0,(r-.32)**2-max(0,z-zs)**2))) if z>zs else si; x1=min(w-me,cx+math.sqrt(max(0,(r-.32)**2-max(0,z-zs)**2))) if z>zs else w-me; slab('mould',F,x0,x1,z-.016,z+.016,-.03,.02)
    add('pane',[(p[0],0,p[1]) for p in I],[tuple(range(n))],[[(0,0)]*n]); grid('oakt',[[(p[0],-t,p[1]),(p[0],t,p[1])] for p in O+[O[0]]],[[(0,0),(.05,0)]]*(n+1)); GRP[0]='main'
mat('oakt',tex='r_oak.jpg',nrm='r_oak_n.png',rough=.40,ns=.3,bakecol=(.46,.30,.155),web=dict(k='varnish')); leafdoor('ldoors',2.96,7.0); leafdoor('ldoorp',2.12,7.3,True); leafdoor('ldoorq',2.12,7.3,True)
for s in(1,-1):
    p,q=((10.1,0),(18.6,0)) if s>0 else ((-18.6,0),(-10.1,0)); F,L=wallseg(p,q,[('door',2.4,5.4),('pan',6.15,8.2)] if s>0 else [('pan',.3,2.35),('door',3.1,6.1)]); u0,u1=(2.4,5.4) if s>0 else (3.1,6.1); arched(F,u0,u1)
    if s<0: AFT=F; swing('ldoors',*F(3.12,0,-.14)[:2],0.,0.,2.96,1)
    else: INST.setdefault('ldoors',[]).append((*F(2.42,0,-.14)[:2],0.,0.)); quad('litc',[F(2.4,0,-.6),F(5.4,0,-.6),F(5.4,7.,-.6),F(2.4,7.,-.6)],[(0,0),(2,0),(2,3.1),(0,3.1)])   # starboard door: what lies behind is not on the plan, it stays shut
    wallseg((s*10.1,0),(s*10.1,21.6),[('pil',.1,.9),('pan',1.4,5.0),('sco',5.3,5.9),('pan',6.2,9.8),('pil',10.2,11.0),('pan',11.4,15.0),('sco',15.3,15.9),('pan',16.2,19.8),('pil',20.7,21.5)] if s<0 else []) if s<0 else wallseg((10.1,21.6),(10.1,0),[('pil',.1,.9),('pan',1.8,5.4),('sco',5.7,6.3),('pan',6.6,10.2),('pil',10.6,11.4),('pan',11.8,15.4),('sco',15.7,16.3),('pan',16.6,20.2)])
    for y in(3.35,): pass
for s in(1,-1): [rect('oakp',f,-w_,w_,0,HC) for f,w_ in((lambda u,v,d,x=9.835*s:(x+u,21.35,v),.485),(lambda u,v,d,x=9.835*s:(x+.485,21.8+u,v),.45),(lambda u,v,d,x=9.835*s:(x-u,22.25,v),.485),(lambda u,v,d,x=9.835*s:(x-.485,21.8-u,v),.45))]; box('mould',*sorted((9.28*s,10.40*s)),21.28,22.32,10.95,HC); box('mould',*sorted((9.28*s,10.40*s)),21.28,22.32,0,.5)
# the curved wall with the bookcase
R_=11.93; cy=21.8+R_-5.27; th=math.asin(9.9/R_); A5=np.linspace(-th,th,6); arcp=lambda a,r=R_:(r*math.sin(a),cy-r*math.cos(a)); AF=[]
for i in range(5):
    p,q=arcp(A5[i]),arcp(A5[i+1]); els=[('pan',.7,3.6)] if i in(1,2,3) else [('pil',.02,.62) if i==0 else ('pil',3.65,4.25),('pan',1.0,3.9) if i==0 else ('pan',.35,3.3)]; F,L=wallseg(p,q,els,da=False); AF.append((F,L)); 
    if i in(0,4): cartouche(F,2.4 if i==0 else 1.85,7.2,.95)
fr=[arcp(a,R_-1.75) for a in np.linspace(-th*.985,th*.985,25)]; bk=[arcp(a,R_) for a in np.linspace(-th*.985,th*.985,25)]
grid('mahog',[[(*p,.2),(*p,2.75)] for p in fr],[[(i*.25,0),(i*.25,.9)] for i in range(25)],flip=True); grid('mahog',[[(*(np.array(p)*1.),2.95),(*q,2.95)] for p,q in zip(fr,bk)],[[(i*.25,0),(i*.25,.6)] for i in range(25)]); fo=[arcp(a,R_-1.86) for a in np.linspace(-th*.985,th*.985,25)]; sweep('wal2',[(*p,2.75) for p in fr],[(-.02,0),(.12,.02),(.14,.1),(.12,.2),(-.02,.2)],caps=False,flip=False); sweep('wal2',[(*p,0) for p in fr],[(-.02,0),(.08,0),(.08,.2),(-.02,.28)],caps=False)
for i in range(1,24,3):
    p,q=np.array(fr[i-1 if i>1 else 0]),np.array(fr[i+2 if i<22 else 24]); F,L=WL(tuple(p),tuple(q)); [flat(F,a,b,.55,2.45,.03,'wal2') for a,b in((.12,L/2-.06),(L/2+.06,L-.12))]; [lathe('gilt',[(0,.0),(.045,.02),(.05,.0)],F(L/2+s*.16,1.62,.05),8) for s in(-1,1)]; [leaf_('gilt',F,L/2+s*.16,1.62+q*.05,.13,q*pi/2,.035,.05) for s in(-1,1) for q in(-1,1)]; [leaf_('gilt',F,x+sx*.13,z+sz*.13,.30,r,.045,.06) for a,b in((.12,L/2-.06),(L/2+.06,L-.12)) for x,sx in((a,1),(b,-1)) for z,sz in((.55,1),(2.45,-1)) for r in((0 if sx>0 else pi),sz*pi/2)]
def bookcase():
    y0=cy-R_+.35; F=lambda u,v,d:(-u,y0+1.35+d,v); W=4.55
    box('dark',-W,W,y0,y0+.15,2.95,8.6); box('mahog',-W-.05,W+.05,y0-.2,y0+1.45,8.55,8.8); box('wal2',-W-.18,W+.18,y0-.2,y0+1.6,8.8,8.95); box('mahog',-W,W,y0,y0+1.4,2.95,3.12)
    X=[-4.5,-3.05,-1.02,1.02,3.05,4.5]; [box('mahog',x-.09,x+.09,y0,y0+1.35,3.1,8.6) for x in X]
    for a,b in zip(X,X[1:]):
        for k in range(5): z=3.12+k*1.08; box('mahog',a+.09,b-.09,y0+.15,y0+1.05,z-.05,z+.02); rect('books',F,-b+.12,-a-.12,z+.02,z+.98,-.55,uv=((a*.37)%1,(a*.37)%1+(b-a)/4,0,1))
        n=2 if b-a>1.6 else 1; w=(b-a)/n
        for j in range(n):
            l=-b+j*w; frame('wal2',F,l+.03,l+w-.03,3.15,8.5,[(0,-.05),(0,.05),(.09,.06),(.13,0),(.13,-.05)]); [slab('wal2',F,l+.12,l+w-.12,z-.018,z+.018,0,.03) for z in(4.2,5.25,6.3,7.35)]; slab('wal2',F,l+w/2-.015,l+w/2+.015,3.25,8.4,0,.03); [scroll('gilt',F,l+w/2+s*w*.22,8.1,.14,pi/2,s,1.,.025,.05) for s in(-1,1)]
    P=[(-2.2,8.95),(2.2,8.95)]+[tuple(p) for p in crom([(2.2,8.95),(2.0,9.35),(1.3,9.25),(.7,9.6),(.45,10.05),(0,10.2),(-.45,10.05),(-.7,9.6),(-1.3,9.25),(-2.0,9.35),(-2.2,8.95)],3)][1:-1]; extr('mahog',F,P,-.05,.12); tube('wal2',[F(*p,.12) for p in P[1:]],.06,6); crest('wal2',F,0,10.1,.8,.16); [(scroll('wal2',F,s*3.6,9.2,.32,0,s,1.2,.07,.10),leaf_('wal2',F,s*3.2,9.0,.8,(0 if s>0 else pi)+s*.35,.10,.10)) for s in(-1,1)]
bookcase(); lamp(0,24.5,10.6,46,(1,.84,.64),.8,'AREA',to=(0,17.6,5.4))   # some light on the backs of the books: in Welch's photograph they can be seen through the glass
# forward wall: fireplace breast amidships, door to the Grand Staircase passage on the starboard side
FY=59.; BY=56.7
F,L=wallseg((BXa,FY),(18.7,FY),[]) if 0 else wallseg((18.4,FY),(4.75,FY),[('pil',.02,.8),('door',2.8,7.1),('pan',8.4,10.4),('sco',10.65,11.15),('pan',11.4,13.3)]); 
wallseg((BXa,FY),(18.4,FY),[('mir',2.8,7.0)]); wallseg((-4.75,FY),(-BXa,FY),[('pan',.4,2.6),('sco',2.9,3.4),('pan',3.7,6.3),('pil',6.7,7.5),('pan',7.9,10.5),('pil',12.8,13.6),('mir',16.4,20.6)])
FWD=F; arched(F,2.8,7.1,7.3); swing('ldoorp',*F(7.08,0,-.14)[:2],0.,0.,2.12,-1); swing('ldoorq',*F(2.82,0,-.14)[:2],0.,180.,2.12,1)
wallseg((4.75,FY),(4.75,BY),[]); wallseg((-4.75,BY),(-4.75,FY),[]); FF,_=wallseg((4.75,BY),(-4.75,BY),[('pil',.05,.85),('pil',8.65,9.45),('mir',2.0,7.5)],da=False)
def hearth():
    F=FF; c=4.75
    for s in(-1,1): u=c+s*2.7; box('marble',*sorted((-(u-.45)+4.75,-(u+.45)+4.75)),BY-.75,BY,0,3.9); panel(lambda a,b,d:F(a,b,d+.75),u-.33,u+.33,.5,3.3,.2,.45,0,'marble',0); scroll('marble',F,u,3.45,.26,0,s,1.2,.06,.80)
    box('marble',-2.35,2.35,BY-.7,BY,3.15,3.9); F2=lambda u,v,d:F(u,v,d+.70); [leaf_('marble',F2,c,3.27,.44*(1-.10*abs(r)),pi/2+r,.075,.05) for r in(-1.15,-.77,-.38,0,.38,.77,1.15)]; [scroll('marble',F2,c+s*.42,3.36,.13,pi/2,s,1.3,.035,.06) for s in(-1,1)]; P=[(c-3.4,0),(c-3.4,.9),(c-3.1,1.05),(c,1.25),(c+3.1,1.05),(c+3.4,.9),(c+3.4,0)]; add('marble',[F(u,z,d) for z in(3.9,4.12) for u,d in P],[tuple(range(7))[::-1],tuple(range(7,14))]+[(i,i+1,i+8,i+7) for i in range(6)],[[(p[0]/3,p[1]/3) for p in P[::-1]],[(p[0]/3,p[1]/3) for p in P]]+[[(0,0),(1,0),(1,.1),(0,.1)]]*6)
    box('marble',-3.4,3.4,BY-2.3,BY,0,.10); box('dark',-2.25,2.25,BY-.02,BY,0.1,3.15); quad('iron',[(1.3,BY-.05,.12),(-1.3,BY-.05,.12),(-1.3,BY-.05,2.42),(1.3,BY-.05,2.42)],[(0,0),(1,0),(1,1),(0,1)]); [box('marble',a,b,BY-.4,BY,.1,3.15) for a,b in((-2.25,-1.35),(1.35,2.25))]; box('marble',-1.35,1.35,BY-.4,BY,2.45,3.15); G=[(u,z) for u in np.linspace(-1.1,1.1,9) for z in(0,)]; [bar_('gilt',(-1.15,BY-.62,z),(1.15,BY-.62,z),.04) for z in(.65,.95,1.25)]; [bar_('bronze',(x,BY-.62,.2),(x,BY-.62,1.6),.06) for x in(-1.15,1.15)]; [ball('gilt',(x,BY-.62,1.68),.10) for x in(-1.15,1.15)]
    q=np.random.default_rng(2); [ball('coal' if q.random()<.6 else 'fire',(q.uniform(-1.05,1.05),BY-q.uniform(.12,.5),.75+q.uniform(0,.45)),q.uniform(.10,.19),n=4,m=6) for _ in range(60)]; lamp(0,BY-1.1,1.2,22,(1,.42,.14),.4)
bar_=lambda m,p,q,r=.05,s=6:tube(m,[p,q],r,s)
hearth()
def diana(x,y,z,k):   # small bronze of Diana drawing an arrow, hand on the deer, after the Louvre marble
    p=lambda a,b,c:(x-a*k,y-b*k,z+c*k); T=lambda P,r,s=9:tube('bronze',crom([p(*q) for q in P],4),r if np.isscalar(r) else np.interp(np.linspace(0,1,(len(P)-1)*4+1),np.linspace(0,1,len(r)),r)*k,s)
    lathe('bronze',[(0,0),(.46*k,0),(.46*k,.05*k),(.40*k,.10*k),(0,.10*k)],p(0,0,0),20)
    T([(.05,.10,.10),(.06,.06,.45),(.03,.02,.82),(.02,0,1.05)],[.05,.075,.085,.10]); T([(-.12,-.22,.14),(-.10,-.12,.50),(-.05,.04,.82),(-.02,0,1.05)],[.045,.07,.085,.10]); T([(0,0,.98),(0,0,1.22),(.01,.01,1.42),(.01,0,1.56)],[.15,.125,.155,.07])
    n=22; grid('bronze',[[p(r*math.cos(a)*(1+.10*math.sin(a*7)*w),r*.85*math.sin(a)*(1+.10*math.sin(a*7)*w),c-.05*w*math.cos(a)) for r,c,w in((.13,1.26,0),(.17,1.12,.3),(.22,.95,.7),(.27,.76,1.))] for a in np.linspace(0,6.283,n)],[[(0,0)]*4]*n)
    ball('bronze',p(.02,.03,1.70),(.085*k,.095*k,.11*k),n=8,m=12); ball('bronze',p(.02,-.07,1.75),(.05*k,.05*k,.05*k)); T([(.14,0,1.48),(.32,-.04,1.52),(.28,-.10,1.72),(.14,-.13,1.62)],[.05,.045,.038,.035],7); T([(-.14,0,1.48),(-.27,.04,1.28),(-.34,.16,1.06)],[.05,.042,.035],7); T([(.10,-.16,1.35),(.18,-.18,1.72)],[.055,.06],8)
    T([(-.44,-.18,.62),(-.42,.04,.66),(-.42,.24,.62)],[.09,.12,.09]); T([(-.42,.24,.66),(-.40,.36,.86),(-.40,.42,.96)],[.07,.045,.04],7); ball('bronze',p(-.40,.48,.98),(.045*k,.085*k,.05*k)); [T([(-.40,.42,1.02),(-.40+s*.08,.40,1.14),(-.40+s*.07,.46,1.25)],[.014,.012,.008],5) for s in(-1,1)]; [T([(-.42+a,b,.58),(-.42+a,b+c,.30),(-.42+a,b+d,.10)],[.035,.022,.02],6) for a,b,c,d in((.05,.20,.04,.16),(-.05,.18,0,0),(.05,-.14,-.06,-.04),(-.05,-.16,-.10,-.14))]
diana(0,BY-.52,4.12,1.05); cartouche(FF,1.35,7.4,.6) if 0 else None
# ---------------- pillars and ceiling
for sx in(1,-1):
    for y in(30.2,50.3): 
        x=9.9*sx; [rect('oakp',f,-.42,.42,0,HC) for f in(lambda u,v,d,x=x,y=y:(x+u,y-.42,v),lambda u,v,d,x=x,y=y:(x+.42,y+u,v),lambda u,v,d,x=x,y=y:(x-u,y+.42,v),lambda u,v,d,x=x,y=y:(x-.42,y-u,v))]
        for n_ in((0,-1),(1,0),(0,1),(-1,0)): f=lambda u,v,d,x=x,y=y,n=n_:(x+n[0]*(.42+d)-n[1]*u,y+n[1]*(.42+d)+n[0]*u,v); pil_=[flat(f,-.33,.33,D0+.3,10.3),flat(f,-.33,.33,.7,D0-.4),slab('mould',f,-.52,.52,0,.45,0,.10),slab('mould',f,-.52,.52,D0-.14,D0,0,.10)]; hangup('phead',f,0,8.42,.01); P=crom([(.0,9.9),(.16,10.05),(.13,10.35),(.30,10.8),(.62,11.05)],4); [grid('carve',[[f(s*.22+q,z,d) for d,z in P] for q in(-.12,0,.12)],[[(0,0)]*len(P)]*3,flip=True) for s in(-1,1)]
def beam(p,q,w=.62,h=.95,orn=()):   # moulded oak beam
    a,b=np.array(p,float),np.array(q,float); L=np.linalg.norm(b-a); t=(b-a)/L; n=np.array([t[1],-t[0]]); pr=[(-w-.26,0),(-w-.24,-.12),(-w-.08,-.22),(-w-.04,-.34),(-w,-.40),(-w,-h+.10),(-w+.08,-h)]; pr=pr+[(-u,z) for u,z in pr[::-1]]; N=max(2,int(L/1.6)); grid('mould',[[(*(a+t*s+n*u),HC+z) for u,z in pr] for s in np.linspace(0,L,N+1)],[[(0,0)]*len(pr)]*(N+1))
    f=lambda u,v,d:(*(a+t*u+n*v),HC-h-d)
    for u in np.arange(L/(2*max(1,round(L/9.8))),L,L/max(1,round(L/9.8))): tube('carve',[f(u+.55*math.cos(k),.28*math.sin(k),.03) for k in np.linspace(0,2*pi,21)],.05,6,cap=False); [leaf_('carve',f,u+s*.5,0,.95,(0 if s>0 else pi)+r,.10,.05) for s in(-1,1) for r in(-.22,.22)]; [leaf_('carve',f,u,0,.38,r,.08,.05) for r in np.arange(6)*pi/3]
for s in(1,-1): beam((9.9*s,21.8),(9.9*s,59)); beam((18.9*s,0),(18.9*s,59),.42,.85); beam((10.1*s,9.05),(BXa*s,9.05),.42,.8); beam((9.9*s,29.4),(BXa*s,29.4),.5,.85); beam((9.9*s,49.6),(BXa*s,49.6),.5,.85)
beam((-9.9,50.3),(9.9,50.3),.5,.85) if 0 else None
def cpanel(x0,x1,y0,y1):   # white ceiling panel with a gilt border
    F=lambda u,v,d:(u,-v,HC-d); a,b,c,e=x0,x1,-y1,-y0; frame('cmould',F,a,b,c,e,[(0,0),(0,.16),(.08,.20),(.20,.16),(.24,.04),(.30,0)]); i=.62; frame('cmould',F,a+i,b-i,c+i,e-i,[(0,0),(0,.05),(.05,.07),(.10,.05),(.10,0)]); w=.30
    for (p,q) in (((a+i+.1,c+i+.1),(b-i-.1,c+i+.1)),((b-i-.1,c+i+.1),(b-i-.1,e-i-.1)),((b-i-.1,e-i-.1),(a+i+.1,e-i-.1)),((a+i+.1,e-i-.1),(a+i+.1,c+i+.1))):
        L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); r=round(L/1.2); quad('orn',[F(p[0]+n[0]*o+t[0]*k,p[1]+n[1]*o+t[1]*k,.03) for k,o in((0,0),(L,0),(L,w),(0,w))],[(0,0),(r,0),(r,1),(0,1)])
    for x,sx in((a+i,1),(b-i,-1)):
        for y,sy in((c+i,1),(e-i,-1)): INST.setdefault('gcorn',[]).append((*F(x,y,0)[:2],HC,{(1,1):-45.,(-1,1):-135.,(-1,-1):135.,(1,-1):45.}[(sx,sy)]))
def gcorn():   # gilded corner of a ceiling panel: a stem with leaves and small scrolls along both sides, after the corners in Welch's photograph. Gold leaf as paint, so that it stays gold against the white
    GRP[0]='i_gcorn'; F=lambda u,v,d:(u,v,-d); q_=math.sqrt(.5)
    for s in(-1,1):
        P=lambda t,h,s=s:(1.00+q_*(t+h),s*q_*(t-h)); a=s*pi/4; T=crom([(.02,.13),(.22,.20),(.48,.09),(.76,.17),(1.06,.07)],5); tube('giltc',[F(*P(t,h),.035) for t,h in T],list(np.linspace(.042,.016,len(T))),6)
        scroll('giltc',F,*P(.36,.20),.095,a,s,1.2,.026,.04); scroll('giltc',F,*P(.90,.17),.075,a,s,1.2,.022,.04)
        [leaf_('giltc',F,*P(t,h),l,a+b*s,.065,.035) for t,h,l,b in((.14,.16,.28,-.95),(.30,.14,.24,.55),(.52,.10,.27,-.75),(.66,.12,.20,.60),(.80,.15,.22,-.70),(1.02,.08,.26,-.12))]
    [leaf_('giltc',F,1.04,0,l,r,.085,.045) for r,l in((-.85,.30),(-.42,.38),(0,.46),(.42,.38),(.85,.30))]; ball('giltc',(1.08,0,-.05),(.065,.065,.05)); GRP[0]='main'
gcorn()
CE=[]
for s in(1,-1):
    for x0,x1,y0,y1 in((10.75,18.3,.7,8.5),(10.75,18.3,9.7,14.2),(10.75,18.3,14.6,19.1),(10.75,18.3,19.5,28.5),(10.9,18.3,30.4,39.2),(10.9,18.3,39.6,48.7),(10.9,18.3,50.6,58.4),(19.6,27.9,.7,8.4),(19.6,27.9,9.8,28.6),(19.6,27.9,30.2,48.8),(19.6,27.9,50.4,58.4)): cpanel(*sorted((x0*s,x1*s)),y0,y1)
    for x0,x1,y0,y1 in((9.9,BXa,0,29.5),(9.9,BXa,29.5,59)): rect('ceil',lambda u,v,d:(u,v,HC),*sorted((x0*s,x1*s)),y0,y1,sc=(6,6))
# the great oval over the middle of the room
ox,oy,oa,ob=0.,39.6,7.6,13.2; EL=lambda t,k=0.:(ox+(oa+k)*math.cos(t),oy+(ob+k)*math.sin(t)); rx0,rx1,ry0,ry1=-9.9,9.9,16.,59.
cor=[math.atan2((y-oy)/ob,(x-ox)/oa) for x in(rx0,rx1) for y in(ry0,ry1)]; TT=sorted(set(list(np.linspace(-pi,pi,73))+cor))
def edge(t): dx,dy=oa*math.cos(t),ob*math.sin(t); k=min(((rx1 if dx>0 else rx0)-ox)/dx if abs(dx)>1e-9 else 1e9,((ry1 if dy>0 else ry0)-oy)/dy if abs(dy)>1e-9 else 1e9); return ox+dx*k,oy+dy*k
for t,u in zip(TT,TT[1:]): quad('ceil',[(*EL(t),HC),(*EL(u),HC),(*edge(u),HC),(*edge(t),HC)],[(0,0),(1,0),(1,1),(0,1)])
tt=np.linspace(0,2*pi,97); band=lambda m,pr,uv=None:grid(m,[[(*EL(t,k),HC+z) for k,z in pr] for t in tt],[[((i/96*uv) if uv else 0,j/(len(pr)-1)) for j in range(len(pr))] for i in range(97)])
band('cmould',[(1.75,0),(1.72,-.10),(1.55,-.13),(1.45,-.05),(1.40,0)]); band('orn',[(1.32,-.03),(.92,-.03)],46); band('cmould',[(.86,0),(.82,-.16),(.55,-.26),(.25,-.22),(.10,-.10),(0,0),(-.04,.25)]); band('cmould',[(-.04,.25),(-.10,.3)]); band('orn',[(-.09,.32),(-.28,1.08)],46); band('cmould',[(-.04,.25),(-.30,1.12)]); band('cmould',[(-.30,1.12),(-.55,1.10),(-.72,1.18),(-.95,1.35),(-1.3,1.5)]); 
UPZ=HC+1.5; add('ceil',[(*EL(t,-1.3),UPZ) for t in tt[:-1]],[tuple(range(96))],[[(math.cos(t),math.sin(t)) for t in tt[:-1]]]); band('orn',[(-1.6,1.47),(-2.0,1.47)],38)
for t in(0,pi/2,pi,3*pi/2):   # four big carved cartouches on the rim
    c=np.array(EL(t,.5)); tn=np.array([-math.sin(t),math.cos(t)]); nn=np.array([math.cos(t),math.sin(t)]); f=lambda u,v,d,c=c,tn=tn,nn=nn:(*(c+tn*u+nn*v),HC-.2-d); tube('carve',[f(.75*math.cos(k),.42*math.sin(k),.10) for k in np.linspace(0,6.283,25)],.09,7,cap=False); [(scroll('carve',f,s*1.25,.05,.42,pi/2*q,s,1.3,.09,.16),leaf_('carve',f,s*.8,q*.1,1.7,(0 if s>0 else pi)+s*q*.28,.17,.14)) for s in(-1,1) for q in(1,-1)]; [leaf_('carve',f,0,0,.9,r,.13,.14) for r in(pi/2,pi/2+.5,pi/2-.5,-pi/2,-pi/2+.5,-pi/2-.5)]
def lustre(x,y,z,ax,ay):   # gilt electrolier: a glass bowl ringed with shell shades
    E=lambda t,k,h:(x+ax*k*math.cos(t),y+ay*k*math.sin(t),z+h); n=48; T=np.linspace(0,2*pi,n+1); G=lambda m,pr:grid(m,[[E(t,k,h) for k,h in pr] for t in T],[[(0,0)]*len(pr)]*(n+1)); n2=96; pr=[(.02,-1.55),(.35,-1.42),(.62,-1.12),(.80,-.72),(.86,-.45)]; grid('shade',[[E(t,k*(1+.045*abs(math.sin(t*8))*(k>.1)),h) for k,h in pr] for t in np.linspace(0,2*pi,n2+1)],[[(i*16/n2,v) for v in(.02,.28,.55,.80,.98)] for i in range(n2+1)]); G('gilt',[(.86,-.50),(.93,-.48),(.94,-.36),(.86,-.34)]); G('gilt',[(.42,.0),(.46,-.10),(.46,-.34),(.40,-.40)]); G('gilt',[(.02,-1.50),(.10,-1.58),(.08,-1.72),(.02,-1.82)])
    for i in range(16): t=i*2*pi/16; tube('gilt',[E(t,k,h) for k,h in((.86,-.45),(.80,-.74),(.62,-1.14),(.35,-1.44),(.05,-1.58))],.035,5); tube('gilt',crom([E(t,.44,-.1),E(t,.72,.10),E(t,1.02,.0),E(t,1.08,-.35)],3),.045,5); q=E(t,1.08,-.35); grid('shade',[[(q[0]+r*(1+.05*math.cos(5*a))*math.cos(a),q[1]+r*(1+.05*math.cos(5*a))*math.sin(a),q[2]+h) for r,h in((.05,0),(.18,-.08),(.27,-.28),(.31,-.48))] for a in np.linspace(0,2*pi,21)],[[(j/20*5,v) for v in(.05,.4,.75,.98)] for j in range(21)]); ball('bulb',(q[0],q[1],q[2]-.30),.10,n=4,m=8); ball('gilt',E(t,.98,.10),.08,n=4,m=6)
    [bar_('gilt',E(t,.42,-.05),E(t,.25,1.5),.04) for t in np.arange(8)*pi/4]; G('gilt',[(.40,1.50),(.42,1.38),(.22,1.30),(.02,1.30)])
lustre(ox,oy,HC-.15,2.1,3.0)
def beads(P,r=.035): tube('beads',P,[r*(1. if i%2 else .30) for i in range(len(P))],5,cap=False)   # strings of glass beads
for i in range(16):
    t0,t1=i*pi/8,(i+1)*pi/8; q=lambda t,k,h:(ox+2.1*k*math.cos(t),oy+3.0*k*math.sin(t),HC-.15+h); beads([q(t0+(t1-t0)*f,1.0,.06-.34*math.sin(pi*f)) for f in np.linspace(0,1,15)]); beads([q(t0+(t1-t0)*f,.45,1.30-.30*math.sin(pi*f)) for f in np.linspace(0,1,9)],.028) if i%2==0 else beads([q(t0+(t1-t0)*f,.45,1.30-.30*math.sin(pi*f)) for f in np.linspace(0,1,9)],.028)
[lamp(ox,oy+q,HC-1.6,620,(1,.80,.56),.9) for q in(-2.6,0,2.6)]; [lamp(ox+5.2*math.cos(t),oy+9*math.sin(t),HC+.75,60,(1,.82,.60),.3) for t in np.arange(8)*pi/4]
def bowl(x,y,e=230): z=HC; lathe('gilt',[(0,0),(.42,0),(.40,-.08),(.18,-.14),(.05,-.16),(.05,-.35),(0,-.35)],(x,y,z),16); grid('shade',[[(x+r*(1+.07*abs(math.sin(4*a)))*math.cos(a),y+r*(1+.07*abs(math.sin(4*a)))*math.sin(a),z+h) for r,h in((.62,-.42),(.65,-.55),(.53,-.82),(.28,-1.02),(.02,-1.08))] for a in np.linspace(0,2*pi,41)],[[(j/40*8,v) for v in(.98,.82,.5,.25,.02)] for j in range(41)]); [leaf_('gilt',lambda u,v,d,a=a:(x+(.60+d)*math.cos(a)-u*math.sin(a),y+(.60+d)*math.sin(a)+u*math.cos(a),z-.40+v),0,.02,.22,pi/2,.05,.06) for a in np.arange(8)*pi/4+pi/8]; lathe('gilt',[(.66,-.36),(.68,-.44),(.62,-.46)],(x,y,z),24); [tube('gilt',[(x+r*math.cos(t),y+r*math.sin(t),z+h) for r,h in((.06,-.3),(.65,-.38),(.66,-.55),(.53,-.84),(.28,-1.04),(.02,-1.12))],.022,4) for t in np.arange(8)*pi/4]; ball('gilt',(x,y,z-1.14),.06); lamp(x,y,z-1.35,e,(1,.80,.56),.4)
for s in(1,-1): [bowl(x*s,y) for x,y in((14.5,4.5),(14.5,24),(14.5,35),(14.5,44),(14.5,54.5),(23.8,4.5),(23.8,19.2),(23.8,39.6),(23.8,54.5))]
# ---------------- furniture. every piece stands where the plan of 1911 puts it. five kinds of seat, two sofas and seven tables after Welch's photograph, drawn once and repeated. u right, d the way the seat faces, v up
smo=lambda q:(lambda q:q*q*(3-2*q))(min(1.,max(0.,q)))
def loop(m,O,prof,su=1.5,flip=False):   # moulding that runs round an outline. prof: (how far out, height)
    P=np.array(O,float); n=len(P); N=np.roll(P,-1,0)-np.roll(P,1,0); N=np.c_[N[:,1],-N[:,0]]; N/=np.linalg.norm(N,axis=1)[:,None]+1e-9; N*=np.sign((N*(P-P.mean(0))).sum(1).mean()); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[P,P[:1]],axis=0),axis=1))]; grid(m,[[(*(P[i%n]+N[i%n]*a),z) for a,z in prof] for i in range(n+1)],[[(s[i]/su,j*.1) for j in range(len(prof))] for i in range(n+1)]); return P,N,s
def ringflat(m,P,N,s,a,b,z,su=1.5,sv=3.):   # flat band on a table top between two distances from the edge
    n=len(P); KEEP.add(CID[0]); add(m,[(*(P[i]+N[i]*k),z) for k in(a,b) for i in range(n)],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],[[(s[i]/su,0),(s[i+1]/su,0),(s[i+1]/su,(a-b)/sv),(s[i]/su,(a-b)/sv)] for i in range(n)])
def dome(m,F,P,puff,d0,sg,uv,ks=(1.,.86,.55,0.)):   # softly stuffed panel of any outline
    c=(np.max(P,0)+np.min(P,0))/2; n=len(P); q=[[c+(np.array(p)-c)*k for k in ks] for p in P+[P[0]]]; grid(m,[[F(*x,sg*(d0+puff*(1-k**2.4))) for x,k in zip(r,ks)] for r in q],[[uv(*x) for x in r] for r in q])
def cabk(u,d,z,du,dd,w=.10,lo=False,foot=.12):   # cabriole leg with a carved knee on a brass castor
    l=math.hypot(du,dd); o=np.array((du,dd,0.))/l; cab(o*.55,(u,d,z),(u,d,foot),w=w) if not lo else tube('wal2',[(u,d,z),(u+o[0]*.09,d+o[1]*.09,z*.68),(u-o[0]*.01,d-o[1]*.01,z*.3),(u+o[0]*.05,d+o[1]*.05,.03)],[w,w*1.05,w*.5,w*.6],5)
    if lo: return
    fk=lambda a,v,e:(u+o[0]*(.115+e)-o[1]*a,d+o[1]*(.115+e)+o[0]*a,v); [leaf_('wal2',fk,0,z-.06,l_,r,.055,.045) for l_,r in((.36,-pi/2),(.20,-pi/2+.7),(.20,-pi/2-.7))]; x,y=u+o[0]*.07,d+o[1]*.07; lathe('brass',[(0,.15),(.050,.15),(.056,.115),(.034,.09)],(x,y,0),10); tube('brass',[(x-o[1]*.022,y+o[0]*.022,.046),(x+o[1]*.022,y-o[0]*.022,.046)],.046,10)
def wrapback(T,base,H,zc,z0,zs,lo,th=.24,roll=.15,lean=lambda t:.06,uo=.5,vi=1.34,arms=.30):
    """stuffed back that runs round a seat: outside panel, rolled top, inside. base(t): line of the outside at the rail, from the left front round the back to the right front"""
    B=np.array([base(t) for t in T],float); D=np.gradient(B,axis=0); D/=np.linalg.norm(D,axis=1)[:,None]; N=np.c_[D[:,1],-D[:,0]]; L=spread(np.c_[B,B[:,0]*0]); L=L-np.interp((T[0]+T[-1])/2,T,L); A_,U_,I_,V_,E_=[],[],[],[],[]
    for i,t in enumerate(T):
        h=H(t); o=lean(t); r=roll*(1+arms*smo((abs(t)-T[-1]*.55)/(T[-1]*.45))); P=lambda a,z:(*(B[i]+N[i]*a),z); hu=h-r*1.62; A_.append([P(a,z) for a,z in((0,z0),(o*.35+.02,z0+.33*(hu-z0)),(o*.7+.025,z0+.68*(hu-z0)),(o,hu))][::3 if lo else 1]); U_.append([(uo+L[i]/VS[0],tv(.665+zc-p[2])) for p in A_[-1]])
        sec=[(-th*.92,zs-.05),(-th*1.02,zs+.30*(h-zs)),(o-th*1.0,zs+.64*(h-zs)),(o-r*1.75,h-r*1.25),(o-r*1.55,h-r*.50),(o-r*.85,h-r*.06),(o-r*.05,h-r*.02),(o+r*.42,h-r*.42),(o+r*.46,h-r*1.05),(o+.012,hu)]; sec=[sec[k] for k in(0,2,4,5,7,9)] if lo else sec; I_.append([P(a,z) for a,z in sec]); s=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(sec,sec[1:])])]; V_.append([(uo+L[i]*(1-th/2.2)/VS[0],tv(vi-q)) for q in s]); E_.append(A_[-1][:]+I_[-1][::-1]+[P(-th*.92,z0)])
    grid('tap',A_,U_); grid('tap',I_,V_)
    for e in(E_[0],E_[-1]): f0=np.array(e[0]); add('tap',e,[tuple(range(len(e)))],[[((np.hypot(p[0]-f0[0],p[1]-f0[1]))/VS[0]+.42,tv(1.2-(p[2]-z0))) for p in e]]); lo or cord('cordg',e[1:-1],.015,5)
    if not lo: cord('cordg',[x[-1] for x in I_],.016,5)
    return B,N
def seat(O,z0,z1,lo,crown=.13,vd=.665,uo=.5): c=np.array(O); cushion('tap',O,z0,z1,crown=crown,S=(VS[0],-VT),off=(uo,tv(vd)),pipe='cordg',pr=.015,lo=lo,soft=.09,pseg=5)
RAIL=[(-.07,.84),(.01,.85),(.045,.89),(.015,.93),(.05,.965),(.05,1.0),(-.01,1.04)]
def front(y,w,v=.93):   # carving on the front rail
    ff=lambda u,v,d:(u,y+d,v); [leaf_('wal2',ff,s*.04,v,w,(0 if s>0 else pi)-s*r,.055,.05) for s in(-1,1) for r in(.0,.45)]; leaf_('wal2',ff,0,v+.06,.17,-pi/2,.06,.06); ball('wal2',ff(0,v,.04),(.05,.03,.05),n=5,m=8)
def chairA(lo):   # tub chair, covered all over: the great flower sits in the middle of the back
    GRP[0]='i_chaira'+('~' if lo else ''); T0=2.42; T=np.linspace(-T0,T0,11 if lo else 33); sq=lambda c,e=.72:math.copysign(abs(c)**e,c); base=lambda t:(1.06*sq(math.sin(t)),-1.02*sq(math.cos(t))); H=lambda t:2.06+.72*smo((1.98-abs(t))/1.45)
    B,N=wrapback(T,base,H,1.90,1.02,1.40,lo,th=.25,roll=.14,lean=lambda t:.05+.12*max(0,math.cos(t))); inn=[tuple(b-n*.20) for b,n in zip(B,N)]; x0,y0=inn[-1]; O=inn+[tuple(p) for p in crom([(x0,y0),(.52,1.0),(0,1.08),(-.52,1.0),(-x0,y0)],2 if lo else 4)][1:-1]; seat(O,1.02,1.44,lo); R=[tuple(b) for b in B]+[tuple(p) for p in crom([tuple(B[-1]),(.56,1.04),(0,1.13),(-.56,1.04),tuple(B[0])],2 if lo else 4)][1:-1]; loop('wal2',R,RAIL if not lo else [(-.05,.84),(.045,.89),(.05,1.0),(-.01,1.04)])
    [cabk(s*.74,.80,.90,s*.7,.7,.105,lo) for s in(-1,1)]; [cabk(s*.66,-.72,.90,s*.6,-.8,.090,lo) for s in(-1,1)]; lo or front(1.16,.42); GRP[0]='main'
def chairB(lo):   # high winged chair with a shaped crest
    GRP[0]='i_chairb'+('~' if lo else ''); T0=2.36; T=np.array(sorted(set(np.r_[np.linspace(-T0,T0,11),(-1.7,1.7)]))) if lo else np.linspace(-T0,T0,41); sq=lambda c,e=.62:math.copysign(abs(c)**e,c); base=lambda t:(1.08*sq(math.sin(t)),-1.0*sq(math.cos(t))); H=lambda t:2.14+1.80*smo((1.74-abs(t))/.62)+.17*math.exp(-(t/.17)**2)-.05*math.exp(-((abs(t)-.45)/.15)**2)+.07*math.exp(-((abs(t)-.95)/.16)**2)
    B,N=wrapback(T,base,H,3.05,1.02,1.40,lo,th=.24,roll=.115,lean=lambda t:.05+.27*max(0,math.cos(t))**1.5+.05*(1.1<abs(t)<1.8),vi=2.30,arms=.45); inn=[tuple(b-n*.19) for b,n in zip(B,N)]; x0,y0=inn[-1]; O=inn+[tuple(p) for p in crom([(x0,y0),(.52,.98),(0,1.05),(-.52,.98),(-x0,y0)],2 if lo else 4)][1:-1]; seat(O,1.02,1.46,lo); R=[tuple(b) for b in B]+[tuple(p) for p in crom([tuple(B[-1]),(.56,1.02),(0,1.10),(-.56,1.02),tuple(B[0])],2 if lo else 4)][1:-1]; loop('wal2',R,RAIL if not lo else [(-.05,.84),(.045,.89),(.05,1.0),(-.01,1.04)])
    [cabk(s*.76,.78,.90,s*.7,.7,.105,lo) for s in(-1,1)]; [cabk(s*.70,-.70,.90,s*.6,-.8,.090,lo) for s in(-1,1)]; lo or front(1.13,.42); GRP[0]='main'
def chairC(lo):   # side chair: a covered panel in a waisted frame of dark wood
    GRP[0]='i_chairc'+('~' if lo else ''); O=rbox(-.72,.72,-.64,.76,.17,2 if lo else 4,.07,2); seat(O,1.13,1.46,lo,.12); loop('wal2',O,[(-.05,.92),(.03,.93),(.06,.98),(.03,1.03),(.06,1.09),(.0,1.14)] if not lo else [(-.05,.92),(.06,.98),(.06,1.09),(0,1.14)])
    f=lambda u,v,d:(u,-.66-.17*(v-1.45)+d,v); C_=[(-.48,2.17),(0,2.11),(.48,2.17),(.74,2.42),(.71,2.84),(.43,3.04),(0,3.11),(-.43,3.04),(-.71,2.84),(-.74,2.42)]; P=[tuple(p) for p in crom(C_,2 if lo else 4,closed=True)]; uv=lambda u,v:(.5+u/VS[0],tv(.665+(2.72-v))); [dome('tap',f,[(p[0]*.93,2.61+(p[1]-2.61)*.92) for p in P],.045,.012,s,uv,(1.,.7,0.) if lo else (1.,.86,.55,0.)) for s in(1,-1)]; tube('wal2',[f(*p,0) for p in P+[P[0]]],.068,5 if lo else 8,cap=False)
    for s in(-1,1): tube('wal2',[f(s*u,v,0) for u,v in crom([(.60,1.0),(.60,1.35),(.50,1.72),(.50,1.98),(.62,2.24)],2 if lo else 4)],.060,5 if lo else 8); tube('wal2',crom([(s*.62,-.60,1.0),(s*.64,-.66,.55),(s*.68,-.84,.04)],2 if lo else 4),[.075,.05] if 0 else .058,5 if lo else 7); cabk(s*.70,.70,.98,s*.7,.7,.095,lo)
    if not lo: [tube('wal2',[f(p[0]*.965,2.61+(p[1]-2.61)*.955,s*.055) for p in P+[P[0]]],.016,5,cap=False) for s in(1,-1)]; cord('cordg',[f(p[0]*.925,2.61+(p[1]-2.61)*.915,.02) for p in P+[P[0]]],.012,5); [leaf_('wal2',lambda u,v,d:f(u,v,d+.05),0,3.08,.26,r,.05,.04) for r in(.25,pi-.25,pi/2)]; front(.82,.36,1.02)
    GRP[0]='main'
def chairD(lo):   # low easy chair: the tall back rolls over at the top, square stuffed arms, covered almost to the floor
    GRP[0]='i_chaird'+('~' if lo else ''); k=2 if lo else 1; S=crom([(-.50,1.28),(-.60,1.75),(-.78,2.30),(-.90,2.62),(-.98,2.82),(-1.12,2.90),(-1.26,2.84),(-1.30,2.70),(-1.22,2.58),(-1.10,2.52)],2 if lo else 3); s=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(S,S[1:])])]; U=(-1.02,-.98,-.60,0,.60,.98,1.02); sw=lambda u,p:(p[0]-.05*(abs(u)>1.),p[1]-.05*(abs(u)>1.)); grid('tap',[[(u,*sw(u,p)) for p in S] for u in U],[[(.5+u/VS[0],tv(1.36-q)) for q in s] for u in U])
    Q=crom([(-1.10,2.52),(-1.00,2.10),(-.95,1.30),(-.94,.40)],2 if lo else 3); grid('tap',[[(u,*p) for p in Q] for u in U],[[(.5+u/VS[0],tv(.665+(1.75-p[1]))) for p in Q] for u in U]); E=[tuple(p) for p in S]+[tuple(p) for p in Q[1:]]+[(-.50,.40)]; [add('tap',[(s_*1.02,*p) for p in E],[tuple(range(len(E)))],[[(p[0]/VS[0],tv(1.9-p[1])) for p in E]]) for s_ in(1,-1)]
    for s_ in(1,-1):
        A=[(.80,1.20),(.79,1.72),(.83,1.90),(.93,2.00),(1.05,2.00),(1.15,1.92),(1.19,1.78),(1.17,1.60),(1.15,1.00),(1.15,.40)]; q=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(A,A[1:])])]; Y=(-.90,-.3,.35,.90); grid('tap',[[(s_*a[0],y+(.02 if y>.8 else 0),a[1]) for a in A] for y in Y],[[(.02+y/VS[0],tv(-.55+x)) for x in q] for y in Y]); add('tap',[(s_*a[0],.92,a[1]) for a in A]+[(s_*.80,.92,.40)],[tuple(range(11))],[[(.5+(a[0]-.98)/VS[0],tv(2.2-a[1])) for a in A]+[(.41,tv(1.8))]]); lo or cord('cordg',[(s_*a[0],.925,a[1]) for a in A],.015,5); lo or cord('cordg',[(s_*1.022,*p) for p in S],.015,5)
    seat(rbox(-.79,.79,-.55,.99,.10,2 if lo else 3,0,2),1.02,1.46,lo,.12); quad('tap',[(-.80,.93,.40),(.80,.93,.40),(.80,.93,1.03),(-.80,.93,1.03)],[(.5+x/VS[0],tv(1.85-z)) for x,z in((-.8,.4),(.8,.4),(.8,1.03),(-.8,1.03))]); loop('wal2',[(-1.15,-.94),(1.15,-.94),(1.15,.93),(-1.15,.93)],[(-.06,.30),(.02,.31),(.04,.36),(.0,.42)]); [lathe('wal2',[(.085,.32),(.095,.26),(.055,.17),(.06,.13)],(x,y,0),10 if not lo else 6) for x in(-1.,1.) for y in(-.80,.80)]; lo or [tube('brass',[(x-.02,y,.07),(x+.02,y,.07)],.068,10) for x in(-1.,1.) for y in(-.80,.80)]; GRP[0]='main'
def pillow(M,yaw,lean,spin,s=.86,lo=False):   # loose silk cushion with a twisted cord that makes a loop at every corner
    f_=np.array((-math.sin(yaw),math.cos(yaw),0.)); e1=np.array((math.cos(yaw),math.sin(yaw),0.)); up=np.array((0,0,1.)); e2=up*math.cos(lean)-f_*math.sin(lean); n_=f_*math.cos(lean)+up*math.sin(lean); c,si=math.cos(spin),math.sin(spin); M=np.array(M,float); X=lambda a,b,w:tuple(M+s*((a*c-b*si)*e1+(a*si+b*c)*e2)+w*n_); pi_=lambda a,b:(a*(1-.075*(1-b*b)),b*(1-.075*(1-a*a))); G=np.sin(np.linspace(-pi/2,pi/2,5 if lo else 11))
    for sg in(1,-1): grid('silk',[[X(*pi_(a,b),sg*.27*max(0,(1-a*a)*(1-b*b))**.46) for b in G] for a in G],[[(.5+a*s/.96,.5+b*s/1.12) for b in G] for a in G])
    if not lo:
        E=[(1,t) for t in np.linspace(-1,1,9)[:-1]]+[(-t,1) for t in np.linspace(-1,1,9)[:-1]]+[(-1,-t) for t in np.linspace(-1,1,9)[:-1]]+[(t,-1) for t in np.linspace(-1,1,9)]; cord('cordp',[X(*pi_(a,b),0) for a,b in E],.024,6,.09); [cord('cordp',[X(a+a*.09*(1-math.cos(t))+b*.05*math.sin(t),b+b*.09*(1-math.cos(t))-a*.05*math.sin(t),0) for t in np.linspace(0,2*pi,9)],.018,5,.09) for a in(-1,1) for b in(-1,1)]
def settleF(lo):   # sofa with a carved frame of dark wood and stuffed arms, as under the mirrors
    GRP[0]='i_settlef'+('~' if lo else ''); h=2.65; k=2 if lo else 4; y=lambda v:-.84-.17*(v-1.3); f=lambda u,v,d:(u,y(v)+d,v); top=crom([(h,2.35),(h-.03,2.78),(h-.38,3.06),(h-1.0,2.99),(h-1.7,3.12),(0,3.38),(-h+1.7,3.12),(-h+1.0,2.99),(-h+.38,3.06),(-h+.03,2.78),(-h,2.35)],k); P=[(-h,1.02),(h,1.02)]+[tuple(p) for p in top]; ins=[(u*.966,1.02+(v-1.02)*.962) for u,v in P]; uv=lambda u,v:(.5+u/VS[0],tv(.665+(2.30-v)))
    for sg,pf in((1,.10),(-1,.02)):
        vs=(0.,.5,1.) if lo else (0.,.10,.35,.65,.90,1.); us=np.linspace(-h*.966,h*.966,9 if lo else 27); tp=lambda u:np.interp(u,[p[0] for p in top[::-1]],[p[1] for p in top[::-1]])-.085; grid('tap',[[f(u,1.10+(tp(u)-1.10)*q,sg*(.03+pf*(max(0,1-abs(2*q-1)**6)*max(0,1-abs(u/h)**14))**.5)) for q in vs] for u in us],[[uv(u,1.10+(tp(u)-1.10)*q) for q in vs] for u in us])
    tube('wal2',[f(*p,0) for p in P[1:]+[P[0]]],.078,5 if lo else 8); 
    for s in(-1,1):
        x=s*(h-.05); arm=crom([(-1.02,2.22),(-.55,2.26),(.10,2.24),(.56,2.13),(.80,1.95),(.80,1.78),(.66,1.74),(.60,1.84)],2 if lo else 4); tube('wal2',[(x,d,v) for d,v in arm],[.066]*(len(arm)-4)+[.060,.052,.044,.036],5 if lo else 8); tube('wal2',[(x,d,v) for d,v in crom([(.34,2.16),(.58,1.86),(.52,1.52),(.70,1.22),(.86,1.02)],2 if lo else 4)],.062,5 if lo else 8); pd=[(-.86,2.31),(-.40,2.35),(.05,2.34),(.34,2.27)]; grid('tap',[[(x+.135*math.cos(a),d,v+(.10*math.sin(a) if math.sin(a)>0 else .03*math.sin(a))*(.6 if j in(0,3) else 1)) for a in np.linspace(0,2*pi,7 if lo else 13)] for j,(d,v) in enumerate(pd)],[[(d/VS[0],a*.05) for a in np.linspace(0,2*pi,7 if lo else 13)] for d,v in pd])
        Q=[(-.98,1.10),(.62,1.10),(.52,1.55),(.42,1.98),(.20,2.14),(-.50,2.18),(-1.02,2.16)]; [dome('tap',lambda d,v,e:(x+e,d,v),Q,.05,.02,sg,lambda d,v:(.02+d/VS[0],tv(.55+(1.70-v))),(1.,.7,0.) if lo else (1.,.86,.55,0.)) for sg in(1,-1)]; cabk(s*(h-.14),.84,.92,s*.7,.7,.110,lo); cabk(s*(h-.14),-.82,.92,s*.6,-.8,.095,lo); cabk(s*.92,.92,.92,s*.1,1.,.100,lo)
        pillow((s*(h-.86),-.30,2.36),-s*.35,.42,s*.62,.84,lo)
    O=[(-h+.10,-.80),(h-.10,-.80),(h-.10,.88)]+[tuple(p) for p in crom([(h-.10,.88),(h-.75,1.02),(1.0,.95),(0,1.06),(-1.0,.95),(-h+.75,1.02),(-h+.10,.88)],2 if lo else 4)][1:]; O=[p for i,p in enumerate(O) if i==0 or math.dist(p,O[i-1])>.01]; seat(O[::1],1.02,1.50,lo,.10); loop('wal2',O,RAIL if not lo else [(-.05,.84),(.045,.89),(.05,1.0),(-.01,1.04)])
    if not lo: fb=lambda u,v,d:f(u,v,d+.05); crest('wal2',fb,0,3.36,.62,.06); [leaf_('wal2',fb,s*(h-.42),3.03,.42,r,.07,.05) for s in(-1,1) for r in((pi if s>0 else 0),-pi/2+s*.6)]; [front(yy,.40) if x==0 else None for x,yy in((0,1.11),)]
    GRP[0]='main'
def settleE(lo):   # stuffed sofa with rolled arms: this is the one whose end shows the cloth best in the photograph
    GRP[0]='i_settlee'+('~' if lo else ''); h=2.72; n=3 if lo else 9; mid=np.linspace(-1,1,n); wrapback(np.linspace(-1,1,5 if lo else 21),lambda t:(t*(h-.22),-1.08),lambda t:2.70,1.95,1.00,1.40,lo,th=.40,roll=.24,lean=lambda t:.10,arms=0.); wrapback(mid,lambda t:(h,-.04+1.04*t),lambda t:2.20,1.185,1.00,1.40,lo,th=.42,roll=.30,lean=lambda t:.03,uo=.282,arms=0.); wrapback(mid,lambda t:(-h,-.04-1.04*t),lambda t:2.20,1.185,1.00,1.40,lo,th=.42,roll=.30,lean=lambda t:.03,uo=-.282,arms=0.)
    seat(rbox(-h+.40,h-.40,-.74,1.04,.10,2 if lo else 3,0,4),1.00,1.50,lo,.11); loop('wal2',[(-h,-1.10),(h,-1.10),(h,1.0),(1.4,1.04),(0,1.06),(-1.4,1.04),(-h,1.0)],[(-.08,.80),(.01,.81),(.04,.86),(.01,.90),(.04,.94),(-.01,1.02)] if not lo else [(-.05,.80),(.04,.86),(.04,.94),(-.01,1.02)])
    for s in(-1,1): cabk(s*(h-.10),.90,.88,s*.7,.7,.110,lo); cabk(s*(h-.10),-.98,.88,s*.6,-.8,.100,lo); pillow((s*(h-.92),-.34,2.30),-s*.45,.45,s*(.70 if s>0 else .35),.88,lo)
    lo or front(1.11,.40,.90); GRP[0]='main'
def inner(P,N,d):   # outline moved inwards by d. Where a round corner is smaller than d its points would fold over each other: there the two straight sides meet in a sharp corner instead
    P=np.array(P,float)[:,:2]; N=np.array(N,float)[:,:2]; Q=P-N*d; n=len(P); E=[(Q[i],Q[(i+1)%n]) for i in range(n)]; G=[i for i in range(n) if float(np.dot(P[(i+1)%n]-P[i],E[i][1]-E[i][0]))>1e-9]; R=[]
    for a,b in zip(G,G[1:]+G[:1]):
        if (a+1)%n==b: R.append(Q[b]); continue
        p,r=E[a][0],E[a][1]-E[a][0]; q,s=E[b][0],E[b][1]-E[b][0]; c=r[0]*s[1]-r[1]*s[0]; R.append(p+r*(((q-p)[0]*s[1]-(q-p)[1]*s[0])/c) if abs(c)>1e-6 else Q[b])
    return R
def tablek(name,w,l,oval,lo):   # polished mahogany top with a lighter band and a fine line, moulded rim, carved rail, cabriole legs
    GRP[0]='i_table'+name+('~' if lo else ''); z=2.42; n=(16 if lo else 48)
    if oval: O=[(w/2*math.cos(t),l/2*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
    else: O=[(x*(1+.02*math.cos(pi*y/l)*(abs(x)>w/2-.05)),y*(1+.02*math.cos(pi*x/w)*(abs(y)>l/2-.05))) for x,y in rbox(-w/2,w/2,-l/2,l/2,.24,2 if lo else 5,0,2 if lo else 4)]
    P,N,s=loop('wal2',O,[(-.10,z-.17),(.0,z-.16),(.030,z-.12),(.012,z-.07),(.040,z-.035),(.028,z-.004),(-.05,z)] if not lo else [(-.10,z-.17),(.030,z-.12),(.040,z-.03),(-.05,z)]); ringflat('bandm',P,N,s,-.05,-.25,z); ringflat('inlay',P,N,s,-.25,-.265,z); KEEP.add(CID[0]); Qi=inner(P,N,.265); add('mahog',[(float(p[0]),float(p[1]),z) for p in Qi],[tuple(range(len(Qi)))],[[(float(p[0])/1.5,float(p[1])/3) for p in Qi]]); KEEP.add(CID[0]); add('wal2',[(*(p-q*.10),z-.17) for p,q in zip(P,N)][::-1],[tuple(range(len(P)))],[[(0,0)]*len(P)]); th=np.arctan2(P[:,1]/l,P[:,0]/w); zl=z-.56-.09*np.cos(4*th); m=len(P); grid('mahog',[[(*(P[i%m]-N[i%m]*.17),v) for v in(zl[i%m],z-.16)] for i in range(m+1)],[[(s[i]/1.5,q) for q in(0,.15)] for i in range(m+1)])
    if not lo: tube('wal2',[(*(P[i%m]-N[i%m]*.155),zl[i%m]) for i in range(m+1)],.026,5,cap=False)
    a,b=(w*.345,l*.345) if oval else (w/2-.30,l/2-.30); [cabk(u*a,v*b,z-.32,u*.7,v*.7,.105,lo) for u in(-1,1) for v in(-1,1)]
    if lo: GRP[0]='main'; return
    for nx,ny,r in((1,0,w/2),(-1,0,w/2),(0,1,l/2),(0,-1,l/2)): ff=lambda u,v,d,nx=nx,ny=ny,r=r:(nx*(r-.17+d)-ny*u,ny*(r-.17+d)+nx*u,v); [leaf_('wal2',ff,q*.03,z-.40,.34,(0 if q>0 else pi)-q*k,.055,.05) for q in(-1,1) for k in(-.15,.35)]; [scroll('wal2',ff,q*.24,z-.33,.085,pi/2,q,1.1,.020,.045) for q in(-1,1)]; leaf_('wal2',ff,0,z-.36,.20,-pi/2,.06,.06); ball('wal2',ff(0,z-.37,.05),(.045,.045,.045),n=5,m=8)
    if oval and w*l>12:   # curved stretcher with a turned finial
        for u in(-1,1):
            for v in(-1,1): tube('wal2',crom([(u*a,v*b,.72),(u*a*.80,v*b*.70,.52),(u*a*.55,v*b*.30,.62),(u*a*.22,v*b*.16,.58),(0,0,.56)],5),.045,6)
        lathe('wal2',[(0,.46),(.09,.48),(.12,.55),(.07,.62),(.09,.70),(.04,.80),(.05,.86),(0,.92)],(0,0,0),12)
    GRP[0]='main'
mat('bandm',tex='tf_loband.jpg',rough=.20,bakecol=(.25,.055,.017),web=dict(k='varnish'))
TK=dict(s=(2.45,2.45,0),q=(2.8,2.8,0),m=(2.8,1.65,0),l=(1.8,4.2,0),oa=(5.5,4.2,1),ob=(4.3,3.2,1),oc=(2.9,4.6,1))
for lo in(False,True): chairA(lo); chairB(lo); chairC(lo); chairD(lo); settleE(lo); settleF(lo); [tablek(n_,*v,lo) for n_,v in TK.items()]
TB=[(560,297,45,'s'),(560,537,45,'s'),(725,295,0,'s'),(725,538,0,'s'),(903,128,45,'s'),(903,709,45,'s'),(568,412,0,'oa'),(723,412,0,'ob'),(467,182,0,'oc'),(473,661,0,'oc'),(463,60,0,'q'),(719,60,0,'q'),(467,776,0,'q'),(725,776,0,'q'),(404,130,0,'m'),(538,128,0,'m'),(652,128,0,'m'),(788,128,0,'m'),(541,703,0,'m'),(654,704,0,'m'),(791,703,0,'m'),(722,178,0,'l'),(725,658,0,'l'),(290,128,0,'m'),(293,703,0,'m'),(902,243,0,'m')]
CH=[(538,276),(583,278),(538,313),(578,314),(541,522),(581,522),(541,554),(580,554),(697,295),(753,295),(723,268),(723,322),(697,538),(753,538),(725,510),(725,567),(884,108),(929,108),(884,148),(929,148),(884,689),(925,689),(884,729),(925,729),(693,378),(751,378),(770,414),(749,452),(703,454),(433,203),(505,200),(469,218),(441,150),(492,150),(432,638),(507,637),(470,624),(451,694),(496,694),(430,58),(500,58),(395,76),(545,76),(686,60),(752,60),(651,75),(797,72),(432,777),(503,777),(391,762),(543,762),(692,777),(761,777),(649,762),(795,755),(695,150),(751,150),(669,196),(781,196),(703,690),(757,690),(665,632),(785,634),(318,104),(318,152),(317,674),(319,733),(872,243)]
NEAR=[(PT(*t[:2]),t[3]) for t in TB]; put=lambda n,x,y,a:INST.setdefault(n,[]).append((x,y,0.,a))
for u,v,a,n_ in TB: put('table'+n_,*PT(u,v),float(a))
for i,(u,v) in enumerate(CH):   # places from the plan. which of them was the winged chair or the side chair follows the photograph where it can be seen, the rest is a guess
    x,y=PT(u,v); (tx,ty),k_=min(NEAR,key=lambda q:math.hypot(q[0][0]-x,q[0][1]-y)); a=math.degrees(math.atan2(-(tx-x),ty-y)); put('chairb' if (u,v) in((395,76),(545,76),(651,75),(797,72),(391,762),(543,762),(649,762),(795,755)) else 'chairc' if k_=='ob' or i%5==0 else 'chaira',x,y,a)
for u,v in((820,320),(935,338),(818,507),(933,490)): x,y=PT(u,v); put('chaird',x,y,math.degrees(math.atan2(x,53-y)))
for u,v in((633,317),(633,510)): x,y=PT(u,v); put('chairb',x,y,math.degrees(math.atan2(x,36-y)))
for u,v,a in((371,128,0),(567,128,180),(620,128,0),(818,128,180),(375,705,0),(570,706,180),(624,706,0),(821,706,180),(259,128,0),(262,705,0),(935,240,180)): put('settlef',*PT(u,v),float(a))
for u,v,a in((724,208,90.),(725,625,-90.)): put('settlee',*PT(u,v),a)
for u,v in((873,343),(873,498)): x,y=PT(u,v); put('settlee',x,y,math.degrees(math.atan2(x,55.5-y)))
for n_ in INST:
    if n_[:5] in('chair','table','settl'): INST[n_].sort(key=lambda p:min(math.hypot(p[0]-s*12.6,p[1]-37.) for s in(1,-1)))   # all copies take the light of the first one: let it stand in the open
for n_,b in dict(chaira=[(-1.12,1.12,-1.1,1.1,0,1.5),(-1.2,1.2,-1.2,-.7,1.5,2.7)],chairb=[(-1.12,1.12,-1.1,1.1,0,1.5),(-1.2,1.2,-1.35,-.7,1.5,3.9)],chairc=[(-.78,.78,-.85,.82,0,1.5),(-.78,.78,-.98,-.7,1.5,3.)],chaird=[(-1.18,1.18,-1.3,.98,0,2.)],settlef=[(-2.75,2.75,-1.15,1.05,0,1.6),(-2.7,2.7,-1.25,-.8,1.6,3.2)],settlee=[(-3.,3.,-1.3,1.08,0,2.2)]).items(): solid(n_,b)
for n_,(w_,l_,o_) in TK.items(): solid('table'+n_,[(-w_/2,w_/2,-l_/2,l_/2,0,2.4)])
print('SEATS',{k:len(v) for k,v in INST.items()})
eyes=[(x*s,y,z) for s in(1,-1) for x in(2.2,6.4,12.4,16.4,22.,26.6,30.) for y in np.arange(1.4,58,3.4) for z in(3.1,5.2,7.6,10.6) if not(abs(x)<10.4 and y<23.5) and not(abs(x)>27.5 and not(13.5<y<25 or 34<y<45.5)) and not(abs(x)<5 and y>56)]+[(0,20.6,7.),(0,39,HC+.9),(0,33,HC+.9),(0,46,HC+.9),(3.,52,3.2),(-3,52,3.2)]
INST['gcorn'].sort(key=lambda p:math.hypot(p[0],p[1]-38.)); INST['rwfoot'].sort(key=lambda p:math.hypot(p[0]+9.75,p[1]-59.)+9*(p[2]<3.3))   # all copies take the light of the first, so it has to hang in the open: this one under the panel to port of the fireplace, not one behind the mantel shelf
VIEWS=dict(photo=((-18.06,54.23,4.97),(-7.87,26.02,4.88),69.5),sofa=((-20.5,45.2,5.2),(-15.6,40.6,1.7),62),bay=((22.,40,5.3),(31,38,5.2),78),welch=((-13.4,56.5,5.5),(-9.6,18,6.3),66),fire=((3,34,5.5),(0,59,5.2),74),book=((3.5,42,5.5),(0,17,6.2),72),bayp=((-11,20,5.5),(-30,20,5.2),84),dome=((0,27,5),(0,42,12),88),stb=((12.6,57,5.6),(15,20,5.2),76))
def doorways(id,L):   # after a bake: hand the page the doorways in the room's own frame. (kit.finish would also write them to plans/rooms, which is read in ship feet)
    import json; f=f'{HERE}/raw/{id}/room.json'
    if 'bake' in sys.argv and os.path.exists(f): J=json.load(open(f)); J['portals']=L; json.dump(J,open(f,'w')); print('DOORWAYS',len(L))
if __name__=='__main__': finish('lounge',eyes,VIEWS,[(0,37,5.5),(14.4,10,5.5),(-23,39.5,5.5)],lambda:walkgrid(-31,31,0,59,(13.2,55.5,0),N=2,rad=.6,step=.4,layers=1),sky=((.75,.86,1.),.1),res=4096,exposure=1.2)
if __name__=='__main__': doorways('lounge',[dict(c=[13.45,59.35,0.],u=[1,0],n=[0,-1],w=4.24,h=7.25,to='deckA',k='door'),dict(c=[-14.0,-.35,0.],u=[1,0],n=[0,1],w=2.96,h=6.95,to='deckA',k='door')])
