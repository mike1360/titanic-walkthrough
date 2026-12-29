"""Shared by the D Deck reception room and dining saloon: Jacobean plaster, columns, lamps, chairs and laid tables.
Sizes read off three 1911 photographs after solving each camera, and off the plan in The Shipbuilder."""
pi=math.pi; HC=9.8; PW=(.835,.805,.725)
W_=dict(rough=.42,web=dict(k='paint'))
mat('wall',PW,lm=True,**W_); mat('ceil',PW,.5,lm=True); mat('mould',PW,**W_); mat('bead',tex='tf_bead.jpg',nrm='s_bead_n.png',rough=.45,ns=1.,bakecol=PW,web=dict(cut=2.4)); mat('band',tex='tf_band.jpg',nrm='s_band_n.png',rough=.42,ns=1.,bakecol=PW); mat('scale',tex='tf_scale.jpg',nrm='s_scale_n.png',rough=.42,ns=1.,bakecol=PW); mat('strap',tex='tf_strap.jpg',nrm='s_strap_n.png',rough=.42,ns=1.,bakecol=PW); mat('guil',tex='tf_guil.jpg',nrm='s_guil_n.png',rough=.42,ns=1.1,bakecol=PW); mat('shell',tex='tf_shell.jpg',nrm='s_shell_n.png',rough=.42,ns=1.2,bakecol=PW,web=dict(cut=.8,k='enamel')); mat('lampsq',tex='tf_lampsq.jpg',nrm='s_lampsq_n.png',rough=.45,ns=1.1,bakecol=PW,web=dict(cut=.7))
mat('lead1',(1,1,1),.2,tex='s_lead1.jpg',emit=.8,web=dict(glow=False)); mat('lead2',(1,1,1),.2,tex='s_lead2.jpg',emit=.8,web=dict(glow=False)); mat('bronze',(.10,.065,.035),.36,.8); mat('gilt',(.48,.29,.075),.30,1.); mat('brass',(.70,.50,.23),.28,1.); mat('brassp',(.70,.50,.23),.28,1.,two=True,web=dict(k='metal')); mat('bulb',(1,.84,.62),.4,tex='s_glass.jpg',emit=6.); mat('dark',(.014,.012,.012),.7); mat('skirt',(.035,.022,.018),.4)
mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); OW=(.212,.092,.033); mat('oak',tex='tf_oakw.jpg',nrm='r_oak_n.png',rough=.38,ns=.35,bakecol=OW,web=dict(k='varnish')); mat('oakc',(.200,.083,.029),.36,web=dict(k='varnish'))
mat('oakh',tex='tf_oak.jpg',nrm='tf_oak_n.png',rough=.34,ns=.45,bakecol=(.259,.092,.025),web=dict(k='varnish',cut=9.,sharp=52)); mat('oakf',tex='tf_oak.jpg',nrm='tf_oakf_n.png',rough=.34,ns=1.,bakecol=(.25,.09,.025),web=dict(k='varnish',cut=9.,sharp=52))
GR=(.090,.127,.086); LK=dict(k='glaze',cut=9.,sharp=62); mat('hide',tex='tf_hide.jpg',nrm='tf_hide_n.png',rough=.55,ns=.8,bakecol=GR,web=LK); mat('hidee',tex='tf_hidee.jpg',nrm='tf_hidee_n.png',rough=.55,ns=1.,bakecol=GR,web=LK); mat('hiden',tex='tf_hiden.jpg',nrm='tf_hidee_n.png',rough=.55,ns=.8,bakecol=GR,web=LK); mat('leather',tex='tf_hide.jpg',nrm='tf_hide_n.png',rough=.55,ns=.8,bakecol=GR,web=LK); mat('nail',(.60,.385,.135),.27,1.,web=dict(sharp=85))
LN=(.845,.82,.76); mat('cloth',tex='tf_dam.jpg',nrm='tf_dam_n.png',rough=.72,ns=.55,bakecol=LN,web=dict(cut=1.,k='linen')); mat('clothb',tex='tf_damb.jpg',nrm='tf_damb_n.png',rough=.72,ns=.55,bakecol=LN,web=dict(cut=1.,k='linen',sharp=60)); mat('napkin',tex='tf_dam.jpg',nrm='tf_dam_n.png',rough=.74,ns=.5,two=True,bakecol=LN,web=dict(k='linen',cut=9.)); mat('chinaw',(.86,.85,.815),.14,web=dict(k='glaze')); mat('chinap',tex='tf_plate.jpg',rough=.13,bakecol=(.80,.79,.75),web=dict(k='glaze',cut=9.,sharp=60)); mat('crust',(.42,.19,.055),.62,web=dict(k='stone')); mat('cut',tex='tf_cut.png',nrm='tf_cut_n.png',rough=.20,metal=1.,ns=1.,alpha=True,two=True,bakecol=(.80,.79,.76),web=dict(cut=9.)); mat('silver',(.80,.79,.76),.20,1.,web=dict(sharp=60)); mat('rose',(.42,.035,.05),.7); mat('leafg',(.06,.13,.035),.6); mat('shadeR',(.33,.03,.035),.7,tex='tf_shade.jpg',emit=.40,two=True,web=dict(glow=False,sharp=80)); [mat(n_,tex=f'tf_{n_}.jpg',nrm=f's_{n_[1:]}_n.png',rough=.38,ns=1.,bakecol=OW,web=dict(k='varnish')) for n_ in('ostrap','oguil','oband')]
def F_(p,q):   # upright wall from p to q; the room is on the left of travel
    L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); return (lambda u,v,d:(p[0]+t[0]*u+n[0]*d,p[1]+t[1]*u+n[1]*d,v)),L
def place(x,y,deg,z=0.): a=math.radians(deg); ca,sa=math.cos(a),math.sin(a); return lambda u,d,v:(x+u*ca-d*sa,y+u*sa+d*ca,z+v)
# ---------------- strapwork ceiling
def rib(P,zf=lambda x,y:HC,w=.115,h=.095,clip=None,L0=0.):
    P=[tuple(map(float,p)) for p in P]
    if clip:
        x0,x1,y0,y1=clip; S=[]; cur=[]
        for a,b in zip(P,P[1:]):
            t0,t1=0.,1.
            for k,(lo,hi) in enumerate(((x0,x1),(y0,y1))):
                d=b[k]-a[k]
                if abs(d)<1e-9:
                    if not lo-1e-6<=a[k]<=hi+1e-6: t0=2.
                    continue
                q=sorted(((lo-a[k])/d,(hi-a[k])/d)); t0=max(t0,q[0]); t1=min(t1,q[1])
            if t0>=t1-1e-6:
                if len(cur)>1: S.append(cur)
                cur=[]; continue
            f=lambda t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
            if not cur or t0>1e-6:
                if len(cur)>1: S.append(cur)
                cur=[f(t0)]
            cur.append(f(t1))
            if t1<1-1e-6: S.append(cur); cur=[]
        if len(cur)>1: S.append(cur)
        [rib(s,zf,w,h) for s in S]; return
    A=np.array(P); T=np.gradient(A,axis=0) if len(A)>2 else np.tile(A[1]-A[0],(2,1)); T/=np.linalg.norm(T,axis=1)[:,None]+1e-9; N=np.c_[T[:,1],-T[:,0]]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]
    pr=((-w,0,0.),(-w*.86,-h,.13),(w*.86,-h,.87),(w,0,1.)); KEEP.add(CID[0]); grid('bead',[[(p[0]+n[0]*d,p[1]+n[1]*d,zf(p[0]+n[0]*d,p[1]+n[1]*d)+v) for d,v,_ in pr] for p,n in zip(A,N)],[[(s/.56,q) for _,_,q in pr] for s in l],flip=False)
    for k_,o_ in((0,1),(-1,-1)): p,n=A[k_],N[k_]; KEEP.add(CID[0]); add('mould',[(p[0]+n[0]*d,p[1]+n[1]*d,zf(p[0]+n[0]*d,p[1]+n[1]*d)+v) for d,v,_ in pr],[(0,1,2,3)[::o_]],[[(0,0)]*4])
def boss(x,y,a,zf):   # leafy bud where a stalk ends: a middle leaf and two curling outward
    z=zf(x,y); ball('mould',(x,y,z-.05),(.12,.12,.09),n=4,m=8)
    for da,L,b in((0,.52,.13),(.95,.36,.10),(-.95,.36,.10)):
        c,s=math.cos(a+da),math.sin(a+da); p=[(x+c*l-s*w_,y+s*l+c*w_,z-h) for l,w_,h in((.04,0,.05),(L*.45,b,.02),(L,0,.02),(L*.45,-b,.02),(L*.42,0,.13))]; KEEP.add(CID[0]); add('mould',p,[(0,4,1),(1,4,2),(2,4,3),(3,4,0)],[[(0,0)]*3]*4)
def quatre(x,y,zf,clip,kx=1.,ky=1.):   # four scrolled lobes
    for q in range(4):
        a=q*pi/2; lx=q%2==0; R_=1.36; C=2.18 if lx else 1.80; K=kx if lx else ky; r2=lambda u,v:(x+(u*math.cos(a)-v*math.sin(a))*kx,y+(u*math.sin(a)+v*math.cos(a))*ky)
        P=[(C+R_*math.cos(t),R_*.93*math.sin(t)) for t in np.linspace(-2.45,2.35,19)]; e=P[-1]; P+=[tuple(p) for p in crom([e,(C-R_*1.28,.28),(C-R_*1.0,-.02),(C-.42,-.04),(C-.02,.05),(C+.10,.26),(C-.06,.36),(C-.17,.24)],3)[1:]]; rib([r2(*p) for p in P],zf,clip=clip); b=r2(C+.12,.02)
        if clip is None or clip[0]<b[0]<clip[1] and clip[2]<b[1]<clip[3]: boss(*b,a,zf)
def diamond(x,y,zf,clip,a=1.7,b=1.25): P=[(x+a,y),(x,y+b),(x-a,y),(x,y-b),(x+a,y)]; [rib([p,((p[0]+q[0])/2,(p[1]+q[1])/2),q],zf,clip=clip) for p,q in zip(P,P[1:])]
LP=[]
def lampsq(x,y,z=HC,s=1.68):
    KEEP.add(CID[0]); quad('lampsq',[(x-s,y+s,z-.03),(x+s,y+s,z-.03),(x+s,y-s,z-.03),(x-s,y-s,z-.03)],[(0,1),(1,1),(1,0),(0,0)]); P=[(x-s,y-s),(x+s,y-s),(x+s,y+s),(x-s,y+s)]
    for p,q in zip(P,P[1:]+P[:1]): e=((q[0]-p[0])/s/2,(q[1]-p[1])/s/2); rib([(p[0]-e[0]*.1,p[1]-e[1]*.1),((p[0]+q[0])/2,(p[1]+q[1])/2),(q[0]+e[0]*.1,q[1]+e[1]*.1)],lambda *_:z,w=.11,h=.10)
    LP.append((x,y,z,0.))
def lattice(clip,lx,ly,px,py,zf=lambda x,y:HC,skip=lambda x,y:False,flat=None):
    """lamps at lx x ly, lozenges between them, a quatrefoil in the middle of every four"""
    x0,x1,y0,y1=clip; X=sorted({round(l+k*px/2,3) for l in lx for k in(-2,-1,0,1,2)}); Y=sorted({round(l+k*py/2,3) for l in ly for k in(-2,-1,0,1,2)}); isl=lambda v,L,p:any(abs(((v-l)/p)%1) <.02 or abs(((v-l)/p)%1-1)<.02 for l in L); inn=lambda x,y:x0<x<x1 and y0<y<y1; fx=min(1.,px/9.6); fy=min(1.,py/9.4)
    for x in X:
        for y in Y:
            if skip(x,y): continue
            a,b=isl(x,lx,px),isl(y,ly,py)
            if a and b:
                if not(x0+1.4<x<x1-1.4 and y0+1.4<y<y1-1.4): continue
                lampsq(x,y)
                for sx,sy,L in((1,0,px/2-1.7),(-1,0,px/2-1.7),(0,1,py/2-1.25),(0,-1,py/2-1.25)): rib([(x+sx*1.68,y+sy*1.68),(x+sx*(1.68+L)/2,y+sy*(1.68+L)/2),(x+sx*L,y+sy*L)],zf,clip=clip)
            elif not a and not b: 
                if x0-2.6<x<x1+2.6 and y0-2.6<y<y1+2.6: quatre(x,y,zf,clip,fx,fy)
            elif x0-1.6<x<x1+1.6 and y0-1.2<y<y1+1.2: diamond(x,y,zf,clip)
def bowl(lo=False):   # eight sided cut-glass bowl in an ornamented gilt brass gallery
    GRP[0]='i_bowl~' if lo else 'i_bowl'; z=0; o=[(math.cos(pi/8+k*pi/4),math.sin(pi/8+k*pi/4)) for k in range(9)]
    f=lambda m,pr,u=.2:grid(m,[[(c*r,s*r,h) for r,h in pr] for c,s in o],[[(k*u,1-i/(len(pr)-1)) for i in range(len(pr))] for k in range(9)])
    f('gilt',[(.40,-.03),(.72,-.05),(.79,-.09),(.75,-.13),(.74,-.27),(.79,-.31),(.74,-.35),(.69,-.33)]); (f('bulb',[(.70,-.32),(.66,-.44),(.54,-.60),(.34,-.73),(.10,-.79)],.5) if lo else [grid('bulb',[[((c+(c1-c)*t)*r,(s+(s1-s)*t)*r,h) for r,h in((.70,-.32),(.66,-.44),(.54,-.60),(.34,-.73),(.10,-.79))] for t in np.linspace(0,1,5)],[[(k*.5+.5*t,1-i/4) for i in range(5)] for t in np.linspace(0,1,5)]) for k,((c,s),(c1,s1)) in enumerate(zip(o,o[1:]))]); f('gilt',[(.13,-.77),(.10,-.85),(.03,-.92),(0,-.97)])
    for (c,s),(c1,s1) in zip(o,o[1:]):
        for t in () if lo else (.0,.25,.5,.75): x,y=(c+(c1-c)*t)*.755,(s+(s1-s)*t)*.755; ball('gilt',(x,y,-.20),(.055,.055,.075) if t else (.05,.05,.12),n=3,m=6)
    GRP[0]='main'
def lamps(e=62,col=(1,.80,.56)):
    bowl(); bowl(True); INST['bowl']=LP[:]
    for x,y,z,_ in LP: lamp(x,y,z-1.05,e,col,.32)
# ---------------- walls
SK=['skirt']   # what the skirting is painted: dark in the saloon, white in the reception room
def dado(F,a,b,skirt=True,lo=True):
    slab(SK[0] if skirt else 'mould',F,a,b,0,.42,0,.07); slab('mould',F,a,b,.42,.54,0,.10); slab('mould',F,a,b,2.52,2.60,0,.08); slab('mould',F,a,b,2.60,2.76,0,.17)
    if lo:
        n=max(1,round((b-a)/2.6)); w=(b-a)/n; [(ring('mould',F,R(a+k*w+.2,a+(k+1)*w-.2,.78,2.32),[(0,0),(0,.05),(.05,.075),(.12,.03),(.17,.03),(.24,.055)]),rect('mould',F,a+k*w+.44,a+(k+1)*w-.44,1.02,2.08,.055)) for k in range(n) if w>.95]
def corn(F,a,b,z=HC,band=True):
    slab('mould',F,a,b,z-.78,z-.70,0,.10)
    if band: KEEP.add(CID[0]) if 0 else None; rect('band',F,a,b,z-.70,z-.16,.05,uv=(a/2.44,b/2.44,0,1))
    slab('mould',F,a,b,z-.16,z-.08,0,.14); slab('mould',F,a,b,z-.08,z,0,.24)
PN=[(0,0),(0,.05),(.05,.085),(.12,.06),(.16,.025),(.24,.02)]
def panel(F,a,b,z0=3.05,z1=HC-1.05): ring('mould',F,R(a,b,z0,z1),PN); (ring('mould',F,R(a+.34,b-.34,z0+.34,z1-.34),[(0,0),(0,.03),(.04,.04),(.08,0)]) if b-a>1.4 else None)
def shellu(F,c,w=1.6,z1=HC-.78,shelf=False,door=False):   # arched shell niche between ornament strips. 3.2 ft wide
    zs=6.72; k=w/1.6
    for s in(-1,1): a,b=sorted((c+s*w,c+s*(w-.52*k))); slab('mould',F,a,b,2.76,zs,0,.07); rect('guil',F,a+.05,b-.05,2.9,zs-.12,.075,uv=(0,1,0,(zs-3.02)/(1.12*k)))
    slab('mould',F,c-w-.1,c+w+.1,zs,zs+.10,0,.14); slab('mould',F,c-w-.06,c+w+.06,zs+.10,zs+.24,0,.10); rect('shell',F,c-w,c+w,zs+.24,z1,.02,uv=(0,1,0,1)); R0=1.24*k; h=z1-zs-.24; ky=h/(1.9*k)
    pr=((0,0),(.0,.11),(.05,.14),(.10,.10),(.14,.10),(.17,.02)); grid('mould',[[F(c+(R0+q)*math.cos(t),zs+.24+(R0+q)*ky*math.sin(t),d) for q,d in pr] for t in np.linspace(0,pi,21)],[[(0,0)]*6]*21)
    slab('mould',F,c-.13,c+.13,zs+.24+R0*ky-.12,z1+.02,.02,.24)
    if not door: ring('mould',F,R(c-.86*k,c+.86*k,3.05,zs-.22),[(0,0),(0,.05),(.05,.07),(.10,.05)]); n=int((zs-.22-3.05)/.17); Rr=[(c-.72*k,3.2),(c+.72*k,3.2),(c+.72*k,zs-.38),(c-.72*k,zs-.38)]; [tube('mould',[F(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,.05) for t in np.linspace(0,1,2)],.075,6) for p,q in zip(Rr,Rr[1:]+Rr[:1])]
    if shelf: P=[(c-w*.98,0),(c-w*.98,.62),(c-w*.80,.85),(c+w*.80,.85),(c+w*.98,.62),(c+w*.98,0)]; [add('mould',[F(u,z,d) for u,d in P],[tuple(range(6))[::o]],[[(0,0)]*6]) for z,o in((2.92,1),(2.76,-1))]; grid('mould',[[F(u,z,d) for z in(2.76,2.92)] for u,d in P],[[(0,0)]*2]*6); [slab('mould',F,c+s*1.1-.12,c+s*1.1+.12,1.9,2.76,0,.42) for s in(-1,1)]
def flute(F,c,w=.42,z1=HC-.78):   # fluted pilaster on a carved foot
    slab('mould',F,c-w,c+w,0,2.52,0,.20); slab('mould',F,c-w-.07,c+w+.07,2.52,2.78,0,.28); slab('mould',F,c-w+.04,c+w-.04,2.78,4.0,0,.17); rect('guil',F,c-w+.1,c+w-.1,2.9,3.9,.175,uv=(0,1,0,.95)); slab('mould',F,c-w,c+w,4.0,4.14,0,.22); U_=[(-(w-.04),0),(-(w-.04),.13)]
    for q in(-2,-1,0,1,2): m_=q*(w-.10)/2.5; U_+=[(m_-.035,.13),(m_-.035,.175),(m_+.035,.175),(m_+.035,.13)]
    U_+=[(w-.04,.13),(w-.04,0)]; [grid('mould',[[F(c+a[0],v,a[1]) for v in(4.14,z1-.45)],[F(c+b[0],v,b[1]) for v in(4.14,z1-.45)]],[[(a[0],0),(a[0],1)],[(b[0],0),(b[0],1)]]) for a,b in zip(U_,U_[1:])]; slab('mould',F,c-w,c+w,z1-.45,z1-.36,0,.18); slab('mould',F,c-w+.03,c+w-.03,z1-.36,z1-.12,0,.16); slab('mould',F,c-w-.08,c+w+.08,z1-.12,z1,0,.28)
def leadq(m,F,a,b,z0,z1,d=-.10): rect(m,F,a,b,z0,z1,d,uv=(0,1,0,1))
FR=[(-.20,0),(-.20,.07),(-.12,.13),(-.05,.10),(0,.02),(0,-.10)]
def win(F,a,b,z0=3.05,z1=8.55): leadq('lead2' if b-a>2.1 else 'lead1',F,a,b,z0,z1); ring('mould',F,R(a,b,z0,z1),FR)
def awin(F,c,w,z0=3.0,z1=8.45):   # arched leaded window
    P=arch(c,z0,w,z1-z0-w,16); poly('lead1',F,P,-.10,uvf=lambda u,v:((u-c+w)/(2*w),(v-z0)/(z1-z0))); ring('mould',F,P,FR); slab('mould',F,c-.12,c+.12,z1-.02,z1+.42,0,.20); return P
def garch(F,c,w,z0=2.76,z1=8.45,bars=True):   # clear glazed arch
    P=arch(c,z0,w,z1-z0-w,16); poly('pane',F,P,-.10); [ring('mould',lambda u,v,d,s=s:F(u,v,-.10+s*(d+.10)),P,FR) for s in((1,) if not bars else(1,))]; slab('mould',F,c-.12,c+.12,z1-.02,z1+.42,0,.20); return P
def cased(F,a,b,h=7.3,d0=-.6):   # moulded door frame
    ring('mould',F,[(a,0),(b,0),(b,h),(a,h)],[(-.42,0),(-.42,.12),(-.30,.18),(-.12,.14),(0,.05),(0,d0)]); slab('mould',F,a-.55,b+.55,h+.42,h+.62,0,.30)
def ddoor(F,a,b,h=7.3,d=-.35):   # closed pair of panelled doors
    m=(a+b)/2; slab('mould',F,a,b,0,h,d-.1,d)
    for u0,u1 in((a,m-.02),(m+.02,b)): G=lambda u,v,q:F(u,v,d+q); ring('mould',G,R(u0+.18,u1-.18,.4,2.5),PN); ring('mould',G,R(u0+.18,u1-.18,2.9,h-.3),PN)
    ball('brass',F(m-.16,3.2,d+.10),.07); ball('brass',F(m+.16,3.2,d+.10),.07)
# ---------------- the end walls towards the reception room, alike on both sides. layout from three photographs of Olympic's rooms (Underwood and Bain 1911, Harland & Wolff 1913):
# next to the casing a pair of doors in a broad white casing (5.4 ft over all, 3.7 ft clear), then four glazed arches, a blind one near the ship's side
FA=[19.2,23.8,28.8,33.8]; AW=1.30; NI=40.8; DW,DH=3.7,7.5; XD={-1:13.45,1:13.3}   # XD: middle of the doorway on the port and the starboard side, from the plans
mat('mahogd',tex='p1_mahog.jpg',rough=.24,bakecol=(.094,.016,.0055),web=dict(k='varnish',cut=1.2)); mat('grille',tex='tf_grille.png',nrm='tf_grille_n.png',rough=.40,metal=.9,ns=.9,alpha=True,two=True,bakecol=(.15,.085,.035),web=dict(k='metal',cut=9.))
def casedw(F,a,b,h,d0=-.12):   # broad stepped casing
    ring('mould',F,[(a,0),(b,0),(b,h),(a,h)],[(-.85,0),(-.85,.17),(-.76,.24),(-.68,.16),(-.48,.16),(-.43,.25),(-.34,.25),(-.29,.13),(-.10,.13),(-.04,.09),(0,.04),(0,d0)]); slab('mould',F,a-.95,b+.95,h+.85,h+.97,0,.32)
def barch(F,c,w,z0=2.76,z1=8.35):   # the same arch without glass
    P=arch(c,z0,w,z1-z0-w,16); poly('mould',F,P,-.10); ring('mould',F,P,FR); ring('mould',lambda u,v,d:F(u,v,d-.10),R(c-w+.24,c+w-.24,z0+.28,z1-w-.12),PN); slab('mould',F,c-.12,c+.12,z1-.02,z1+.42,0,.20)
def doorleaf(name,w,h,white=False):   # one leaf of a pair, its hinge on the z axis, made to be seen from both sides
    GRP[0]='i_'+name; t=.075; st=(w-1.16)/2; z0,z1=2.2,2.2+h-2.55; W='mould' if white else 'mahogd'; up=dict(sc=(3.,1.5),turn=True); fl=dict(sc=(3.,1.5))
    for s in(1,-1):
        F=(lambda u,v,d:(u,t+d,v)) if s>0 else (lambda u,v,d:(w-u,-t-d,v)); [rect(W,F,a,b,.02,h,**up) for a,b in((0,st),(w-st,w))]; [rect(W,F,st,w-st,a,b,**fl) for a,b in((.02,.32),(1.9,z0),(z1,h))]
        ring(W,F,R(st,w-st,.32,1.9),[(0,0),(0,-.02),(.05,-.035),(.09,-.03),(.20,0.),(.22,.005)]); rect(W,F,st+.22,w-st-.22,.54,1.68,.005,**up)
        if white: ring(W,F,R(st,w-st,z0,z1),[(0,0),(0,-.02),(.05,-.035),(.09,-.03),(.20,0.),(.22,.005)]); rect(W,F,st+.22,w-st-.22,z0+.22,z1-.22,.005,**up)
        else: ring(W,F,R(st,w-st,z0,z1),[(-.035,0),(-.035,.03),(-.005,.035),(.02,.015),(.02,-.05)]); rect('grille',F,st,w-st,z0,z1,-.052,uv=(0,1,0,1))
        for u0 in((w-st/2,) if s>0 else (st/2,)):   # brass push plate and pull on the meeting stile
            slab('brassp',F,u0-.10,u0+.10,3.05,4.15,0,.012); tube('brass',crom([F(u0,3.28,.0),F(u0,3.30,.11),F(u0,3.60,.14),F(u0,3.90,.11),F(u0,3.92,.0)],4),.022,7); [lathe_(F,u0,v) for v in(3.28,3.92)]
    if not white: quad('pane',[(st,0,z0),(w-st,0,z0),(w-st,0,z1),(st,0,z1)],[(0,0)]*4)
    [quad(W,[(x,-t,.02),(x,t,.02),(x,t,h),(x,-t,h)],[(0,0),(0,.05),(2,.05),(2,0)]) for x in(0,w)]; [quad(W,[(0,-t,z),(w,-t,z),(w,t,z),(0,t,z)],[(0,0),(.6,0),(.6,.05),(0,.05)]) for z in(.02,h)]; GRP[0]='main'
def lathe_(F,u,v): tube('brass',[F(u,v,.0),F(u,v,.03)],.045,8)
def endwall(F,s,y,x1,glass=True,h=DH,leaf='swr',flu=(17.25,21.5,26.3,31.3,36.15,38.3,43.2)):
    """F: wall of one side, u counted out from the middle of the ship; y: where the leaves hang; x1: how far out the wall goes"""
    a,b=XD[s]-DW/2,XD[s]+DW/2; A=[(c,AW,2.76,8.35) for c in FA]; wall(F,CB,x1,[(a,b,-1,h)],A); dado(F,b+.86,x1); corn(F,CB,x1); casedw(F,a,b,h); [(garch if glass else barch)(F,c,w,z1=8.35) for c,w,_,_ in A]; shellu(F,NI,1.4); [flute(F,c,.33) for c in flu]
    p,q=sorted((s*a,s*b)); w=DW/2-.03; swing(leaf,p+.02,y,0.,0.,w,-1); swing(leaf,q-.02,y,0.,180.,w,1)   # both leaves open aft, as the plan of 1911 draws them
# ---------------- columns and beams
def sqr(m,x,y,h0,h1,z0,z1): KEEP.add(CID[0]); grid(m,[[(x+a*h,y+b*h,z) for h,z in((h0,z0),(h1,z1))] for a,b in((-1,-1),(1,-1),(1,1),(-1,1),(-1,-1))],[[(k,0),(k,1)] for k in range(5)],flip=False)
def cap4(m,x,y,h,z,up=True): KEEP.add(CID[0]); p=[(x-h,y-h,z),(x+h,y-h,z),(x+h,y+h,z),(x-h,y+h,z)]; quad(m,p if up else p[::-1],[(0,0)]*4)
mat('rscale',tex='tf_rscale.jpg',nrm='tf_rscale_n.png',rough=.42,ns=1.,bakecol=PW); mat('rstrap',tex='tf_rstrap.jpg',nrm='tf_rstrap_n.png',rough=.42,ns=1.,bakecol=PW); mat('regg',tex='tf_regg.jpg',nrm='tf_regg_n.png',rough=.42,ns=1.,bakecol=PW)
def col4(x,y,z1=9.1):   # square white column of the reception room: every height and width measured on the near column in Rau's photograph, 1911 (good to about .03 ft)
    st=[(.52,0,.60),(.46,.65,.70),(.455,2.72,2.76),(.49,2.775,2.885),(.525,2.90,2.955),(.408,2.955,3.13),(.40,3.145,3.20),(.345,3.235,3.275),(.365,3.295,3.355),(.347,4.90,4.965),(.325,8.675,8.72),(.29,8.735,8.885)]
    for h,a,b in st: sqr('mould',x,y,h,h,a,b)
    for (h,a,b),(h2,a2,b2) in zip(st,st[1:]):
        if a2-b<.5: sqr('mould',x,y,h,h2,b,a2+1e-4)
    for i in range(4):
        F=lambda u,v,d,i=i:[(x+u,y-d,v),(x+d,y+u,v),(x-u,y+d,v),(x-d,y-u,v)][i]
        ring('mould',F,R(-.42,.42,.70,2.72),[(0,.42),(.075,.42),(.095,.40)]); rect('rstrap',F,-.325,.325,.795,2.625,.40,uv=(0,1,0,1))
        ring('mould',F,R(-.327,.327,3.355,4.90),[(0,.327),(.066,.327),(.076,.314)]); rect('rscale',F,-.251,.251,3.431,4.824,.314,uv=(0,1,0,1))
        ring('mould',F,R(-.30,.30,4.965,8.675),[(0,.30),(.066,.30),(.080,.283),(.112,.276),(.140,.255)]); rect('mould',F,-.16,.16,5.105,8.535,.255)
        quad('regg',[F(-.300,8.885,.300),F(.300,8.885,.300),F(.365,8.965,.365),F(-.365,8.965,.365)],[(-1.61,0),(1.61,0),(1.61,1),(-1.61,1)])
    for h,h2,a,b in((.375,.375,8.965,8.99),(.375,.395,8.99,9.035),(.395,.432,9.035,9.07),(.432,.432,9.07,z1)): sqr('mould',x,y,h,h2,a,b)
def beam(p,q,w=.62,z0=9.1,z1=HC):   # white beam, roses and scrolls on both sides
    L=math.hypot(q[0]-p[0],q[1]-p[1]); F0,_=F_(p,q); sweep('mould',[(*p,0),(*q,0)],[(-w+.06,z0),(w-.06,z0),(w-.02,z0+.03),(w,z0+.08),(w-.06,z0+.11),(w-.06,z1-.14),(w,z1-.11),(w+.06,z1-.04),(w+.08,z1),(-w-.08,z1),(-w-.06,z1-.04),(-w,z1-.11),(-w+.06,z1-.14),(-w+.06,z0+.11),(-w,z0+.08),(-w+.02,z0+.03),(-w+.06,z0)],caps=False)
    n=max(1,round(L/2.44))
    for s in(-1,1): F=lambda u,v,d,s=s:F0(u,v,s*(w-.045+d)); [rect('band',F,L*k/n,L*(k+1)/n,z0+.11,z1-.14,0,uv=(0,1,0,1)) for k in range(n)]
# ---------------- the saloon chair: turned red-brown oak, boxed green leather, a close row of brass nails (1911 photograph of Olympic and a surviving chair; leather colour from White Star's own picture)
def nails(P,N,r=.0275,h=.018,m=8):   # domed nail heads at points P, facing N
    V=[]; Q=[]
    for p,n in zip(P,N):
        p=np.array(p,float); n=np.array(n,float); n/=np.linalg.norm(n); u=np.cross(n,(0,0,1.) if abs(n[2])<.9 else (1.,0,0)); u/=np.linalg.norm(u); w=np.cross(n,u); o=len(V); c=[(math.cos(t),math.sin(t)) for t in np.arange(m)*2*pi/m]; V+=[p+r*(a*u+b*w)-n*.003 for a,b in c]+[p+r*.66*(a*u+b*w)+n*h*.74 for a,b in c]+[p+n*h]
        Q+=[(o+i,o+(i+1)%m,o+m+(i+1)%m,o+m+i) for i in range(m)]+[(o+m+i,o+m+(i+1)%m,o+2*m) for i in range(m)]
    KEEP.add(CID[0]); add('nail',V,Q,[[(0,0)]*len(f) for f in Q])
def along(P,step,ends=0.,by=3):   # evenly spaced points on a line of points
    P=np.array(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[:,:by],axis=0),axis=1))]; n=max(1,round((s[-1]-2*ends)/step)); return np.array([[np.interp(q,s,P[:,k]) for k in range(P.shape[1])] for q in np.linspace(ends,s[-1]-ends,n+1)])
def turned(m,a,b,pr,seg=8):   # turned post between two points; pr: (t, radius)
    a,b=np.array(a),np.array(b); tube(m,[a+(b-a)*t for t,_ in pr],[r for _,r in pr],seg)
LEG=((0,.055),(.03,.055),(.06,.085),(.10,.055),(.13,.075),(.30,.095),(.62,.055),(.66,.08),(.70,.05),(.74,.075),(1.,.075))
def post(m,a,b,pr,seg=10,o=0.):   # turned post with the grain running along it; pr: (distance from a, radius)
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); d=(b-a)/L; u=np.cross(d,(0,1.,0)) if abs(d[1])<.9 else np.cross(d,(1.,0,0)); u/=np.linalg.norm(u); w=np.cross(d,u); T=np.linspace(0,2*pi,seg+1); KEEP.add(CID[0])
    grid(m,[[a+d*z+r*(math.cos(t)*u+math.sin(t)*w) for z,r in pr] for t in T],[[(z/2+o,t/(2*pi)/3+round(o*30)/30) for z,r in pr] for t in T])
def wbox(m,x0,x1,y0,y1,z0,z1,g='z',skip='',o=0.):   # oak block with the grain along g, drawn at true size
    k0=len(ACC[(GRP[0],m)]['uv']); box(m,x0,x1,y0,y1,z0,z1,skip=skip,grain=g); U=ACC[(GRP[0],m)]['uv']; [U.__setitem__(i,[(a*2+o,b*2+o*.6) for a,b in U[i]]) for i in range(k0,len(U))]
HL=1.056; NP=.088   # one tile of leather; nail to nail
LEGZ=((0,.040),(.02,.058),(.055,.062),(.085,.045),(.11,.045)); LEGU=((.355,.050),(.385,.078),(.42,.052),(.45,.070),(.485,.050),(.52,.046),(.62,.062),(.76,.080),(.92,.092),(.96,.082),(.98,.092),(1.015,.092),(1.04,.070),(1.075,.070))
def chair(lo=False):
    GRP[0]='i_chair~' if lo else 'i_chair'; w=.86; f_=.82; b_=-.80; S=9; Z0,Z1=1.36,1.60; sb=wbox
    top=lambda a:3.07+.115*math.exp(-(a/.40)**2)+.085*max(0,(abs(a)-.66)/.34)**1.25-.03; bz=1.93; th=.145; lean=lambda v:b_+.03-.19*(v-1.4)/1.8
    for s in(-1,1):
        for y in(f_,b_):
            if lo: tube('oakh',[(s*w,y,0),(s*w,y,.45),(s*w,y,1.1)],[.06,.052,.088],4,cap=False)
            else: post('oakh',(s*w,y,0),(s*w,y,1.),LEGZ,S,.1); post('oakh',(s*w,y,0),(s*w,y,1.),LEGU[:5]+LEGU[8:],S,.3); post('oakf',(s*w,y,0),(s*w,y,1.),LEGU[5:9],S,.3); sb('oakh',s*w-.068,s*w+.068,y-.068,y+.068,.11,.355,o=.2*s)
        sb('oakh',s*w-.036,s*w+.036,b_,f_,.17,.29,'y',skip='-y,+y,-z' if lo else '',o=.15*s)                                        # side stretcher
        if not lo: sb('oakh',s*w-.082,s*w+.082,f_-.082,f_+.082,1.075,1.37,o=.3); sb('oakh',s*w-.082,s*w+.082,b_-.082,b_+.082,1.075,1.50,o=.5)   # blocks at the seat rail
        for z0,z1,d in () if lo else ((1.10,1.20,.050),(1.20,1.235,.066),(1.235,1.33,.050),(1.33,1.362,.064)): sb('oakh',s*w-d,s*w+d,b_,f_,z0,z1,'y',skip='-y,+y',o=.4+z0)
        # upright between seat and back, and the arm on its turned support
        u0=(s*(w-.02),b_,1.50); u1=(s*(w-.02),lean(bz+.03),bz+.03)
        if lo: tube('oakh',[u0,u1],.06,4,cap=False)
        else: post('oakh',u0,u1,((0,.072),(.02,.072),(.05,.045),(.09,.062),(.17,.084),(.27,.060),(.33,.048),(.36,.072),(.40,.072),(.46,.072)),S,.6)
        y_=.40; sb('oakh',s*(w+.075)-.070,s*(w+.075)+.070,y_-.085,y_+.085,1.02,1.70,skip='-z' if lo else '',o=.7)
        if lo: tube('oakh',[(s*(w+.075),y_,1.7),(s*(w+.07),y_,2.10)],[.07,.05],4,cap=False)
        else: post('oakh',(s*(w+.075),y_,1.70),(s*(w+.070),y_,2.12),((0,.060),(.02,.066),(.05,.048),(.10,.066),(.17,.074),(.27,.050),(.31,.044),(.33,.064),(.37,.064),(.42,.058)),S,.8)
        # the square of the post beside the foot of the leather, and the arm springing from it in a carved scroll
        x0,x1=sorted((s*.725,s*.893)); K0=len(ACC[(GRP[0],'oakh')]['v']); sb('oakh',x0,x1,-th+.012,th+.024,bz-.17,2.43,skip='-y,-z,+z' if lo else '',o=.35*s); q_=ACC[(GRP[0],'oakh')]['v']; [q_.__setitem__(i,q_[i]+np.c_[np.zeros(len(q_[i])),lean(q_[i][:,2]),np.zeros(len(q_[i]))]) for i in range(K0,len(q_))]
        A=[(s*.815,lean(2.28)+th-.03,2.275),(s*.825,lean(2.28)+th+.10,2.265),(s*.865,-.40,2.165),(s*(w+.055),-.08,2.100),(s*(w+.075),.24,2.130),(s*(w+.075),.52,2.195)]; A=np.array(A) if lo else crom(A,5); n=len(A); al=np.linspace(0,1,n); hw=np.interp(al,[0,.2,.34,.6,1],[.078,.082,.066,.068,.098]); ht=np.interp(al,[0,.12,.2,.34,.6,1],[.135,.140,.105,.058,.050,.062]); T_=np.gradient(A,axis=0); T_/=np.linalg.norm(T_,axis=1)[:,None]; side=np.array((1.,0,0)); up=np.cross(T_,side); up*=np.sign(up[:,2])[:,None]
        pr=((-1,-.9),(-.72,-1.),(.72,-1.),(1,-.9),(1,.35),(.78,.80),(.45,.74),(.18,1.),(-.18,1.),(-.45,.74),(-.78,.80),(-1,.35)) if not lo else ((-1,-1),(1,-1),(1,1),(-1,1)); m_=len(pr); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A,axis=0),axis=1))]
        grid('oakh',[[A[i]+side*hw[i]*pr[k%m_][0]+up[i]*ht[i]*pr[k%m_][1] for i in range(n)] for k in range(m_+1)],[[(L[i]/2+.3*s,k*.045) for i in range(n)] for k in range(m_+1)],flip=True)
        if not lo:   # the little volute where the arm leaves the post
            for e in(-1,1): c_=np.array((s*.82+e*.083,lean(2.28)+th+.075,2.335)); P=[[c_+np.array((e*x,r*math.cos(t),r*math.sin(t))) for r,x in((.080,-.03),(.080,.012),(.052,.018),(.045,.006),(.022,.006),(.012,.020),(0,.022))] for t in np.linspace(0,2*pi,13)]; grid('oakh',P,[[(t*.04,r) for r in(0,.03,.05,.06,.08,.09,.1)] for t in np.linspace(0,2*pi,13)])
        c=(s*(w+.075),.535,2.150)   # the scroll at the end of the arm, reeded round its edge
        if lo: tube('oakh',[(c[0]-.10,c[1],c[2]),(c[0]+.10,c[1],c[2])],.10,6)
        else:
            Rr=[(-.105,.0),(-.105,.030),(-.092,.040),(-.092,.078),(-.085,.098),(-.062,.108),(-.044,.099),(-.022,.111),(0,.101),(.022,.111),(.044,.099),(.062,.108),(.085,.098),(.092,.078),(.092,.040),(.105,.030),(.105,.0)]; T=np.linspace(0,2*pi,17); grid('oakh',[[(c[0]+x,c[1]+r*math.cos(t),c[2]+r*math.sin(t)) for x,r in Rr] for t in T],[[(t*.05,x) for x,r in Rr] for t in T],flip=True)
    if lo: sb('oakh',-w-.06,w+.06,b_-.06,f_+.06,1.10,1.362,'x',skip='-z,+z',o=.2)
    for y in(f_,b_):   # rails under the seat, moulded
        for z0,z1,d in () if lo else ((1.10,1.20,.050),(1.20,1.235,.066),(1.235,1.33,.050),(1.33,1.362,.064)): sb('oakh',-w,w,y-d,y+d,z0,z1,'x',skip='-x,+x',o=z0)
    for d in(-.155,.155): sb('oakh',-w,w,d-.052,d+.052,.185,.265,'x',skip='-x,+x,-z' if lo else '-x,+x',o=.3+d)     # the double cross stretcher, with a turned boss between
    if not lo: lathe('oakh',[(0,.175),(.10,.175),(.105,.265),(.10,.285),(.085,.29),(.075,.275),(.06,.275),(.05,.30),(0,.31)],(0,0,0),12); sb('oakh',-.045,.045,-.155,.155,.195,.255,'y',o=.1)
    # seat: a leather box, a little wider in front
    n=1 if lo else 6; hx_=lambda y:.905+.035*(y+.86)/1.76; q=.10; C=[(hx_(.90)-q,.90-q,0),(-hx_(.90)+q,.90-q,pi/2),(-hx_(-.86)+q,-.86+q,pi),(hx_(-.86)-q,-.86+q,1.5*pi)]; E=[]
    for (cx,cy,a0),(cx2,cy2,_) in zip(C,C[1:]+C[:1]): E+=[(cx,cy,a0+t) for t in np.linspace(0,pi/2,2 if lo else 5)]; E+=[(cx+(cx2-cx)*t,cy+(cy2-cy)*t,a0+pi/2) for t in np.arange(1,n)/n]
    E.append(E[0]); P0=np.array([(cx+q*math.cos(a),cy+q*math.sin(a)) for cx,cy,a in E]); NN=np.array([(math.cos(a),math.sin(a)) for _,_,a in E]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P0,axis=0),axis=1))]; s_*=round(s_[-1]/NP)*NP/s_[-1]
    prof=((0,Z0,0),(.012,Z0+.08,.08),(.012,Z0+.17,.16),(-.004,Z1-.015,.205),(-.045,Z1+.022,.235),(-.11,Z1+.046,.262)) if not lo else ((0,Z0,0),(.01,Z1-.02,.20),(-.10,Z1+.046,.262)); grid('hidee' if not lo else 'hiden',[[(*(P0[i]+NN[i]*o),z) for o,z,_ in prof] for i in range(len(P0))],[[(s_[i]/HL,v/.27) for _,_,v in prof] for i in range(len(P0))],flip=False)
    P1=P0+NN*prof[-1][0]; ks=(1.,.93,.82,.66,.46,.24) if not lo else (1.,.55); c0=np.array((0,.02)); m_=len(P1)-1; zc=lambda q:Z1+.046+.088*max(0,(1-(abs(q[0])/.80)**3)*(1-(abs(q[1]-.02)/.80)**3))**.8; V=[(*(c0+(P1[i]-c0)*k),Z1+.046 if j==0 else zc(c0+(P1[i]-c0)*k)) for j,k in enumerate(ks) for i in range(m_)]+[(*c0,zc(c0))]; Q=[(j*m_+i,j*m_+(i+1)%m_,(j+1)*m_+(i+1)%m_,(j+1)*m_+i) for j in range(len(ks)-1) for i in range(m_)]+[((len(ks)-1)*m_+i,(len(ks)-1)*m_+(i+1)%m_,len(ks)*m_) for i in range(m_)]; add('hide',V,Q,[[(V[k][0]/HL,V[k][1]/HL) for k in f] for f in Q])
    if not lo:
        A=along(np.c_[P0,NN],NP,0.,2)[:-1]; A=[a for a in A if not(abs(a[0])>.8 and abs(a[1]-.40)<.11) and not(abs(a[0])>.74 and a[1]<-.74)]; nails([(a[0]+a[2]*.008,a[1]+a[3]*.008,Z0+.043) for a in A],[(a[2],a[3],0) for a in A])
    # back: a leather box with a camel top, leaning a little; nailed all round behind and along the foot in front
    m=6 if lo else 22; k=1 if lo else 8; W2=.875; ua=np.linspace(-1,1,m+1); vb=np.linspace(0,1,k+1); pt=lambda a,b,i,d:((lambda x,v:(x,lean(v)+d,v))(a*(W2-i),(bz+i)+(top(a)-bz-2*i)*b))
    lp=[(a,0.) for a in ua[:-1]]+[(1.,b) for b in vb[:-1]]+[(a,1.) for a in ua[::-1][:-1]]+[(-1.,b) for b in vb[::-1]]; q0=np.array([pt(a,b,0,0)for a,b in lp]); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q0,axis=0),axis=1))]
    prof=((.0,-th,0),(-.008,-th+.03,.03),(-.012,.0,.145),(-.006,th-.05,.24),(.018,th-.012,.29),(.06,th+.006,.335)) if not lo else ((.0,-th,0),(-.01,.0,.145),(.05,th,.32)); grid('hide',[[pt(a,b,i,d) for i,d,_ in prof] for a,b in lp],[[(s_[j]/HL,v/HL+.3) for _,_,v in prof] for j in range(len(lp))],flip=False)
    crn=lambda a,b:.055*(max(0,1-a**4)*max(0,1-(2*b-1)**4))**.55; i,d,_=prof[-1]; grid('hide',[[pt(a,b,i,d+crn(a,b)) for b in vb] for a in ua],[[(a*W2/HL+.4,b*1.15/HL+.1) for b in vb] for a in ua],flip=True)
    grid('hide',[[pt(a,b,0,-th-.35*crn(a,b)) for b in vb] for a in ua],[[(a*W2/HL+.13,b*1.15/HL+.55) for b in vb] for a in ua],flip=False)
    if lo:   # nails painted on a strip, for chairs across the room
        grid('hiden',[[pt(a,b,i,-th-.012) for i in(.0,.12)] for a,b in lp],[[(s_[j]/HL,v) for v in(-.02,.42)] for j in range(len(lp))],flip=True)
        grid('hiden',[[pt(a,0,i,th+.02) for i in(.0,.12)] for a in ua],[[(a*W2/HL,v) for v in(-.02,.42)] for a in ua],flip=True)
    else:
        q1=np.array([pt(a,b,.052,-th-.006) for a,b in lp]); A=along(q1,.105)[:-1]; nr=np.array((0,-1.,-.10)); nails(A,[nr]*len(A)); A=along([pt(a,0,.050,th+.010) for a in ua if abs(a)<.86],NP,.02); nails(A,[-nr]*len(A))
    for z0,z1,d in((bz-.155,bz-.005,.06),) if lo else ((bz-.155,bz-.125,.075),(bz-.125,bz-.045,.055),(bz-.045,bz-.005,.082)): v=(z0+z1)/2; sb('oakh',-w+.05,w-.05,lean(v)-d,lean(v)+d,z0,z1,'x',skip='-x,+x',o=v)
    GRP[0]='main'
CHB=[(-.92,.92,-.92,.92,0,1.60),(-.92,.92,-1.12,-.78,1.5,3.2)]
# ---------------- laid tables
def outline(w,l,kind,n=48):
    if kind=='rect':
        r=.22; P=[]; 
        for cx,cy,a0 in((w/2-r,l/2-r,0),(-w/2+r,l/2-r,pi/2),(-w/2+r,-l/2+r,pi),(w/2-r,-l/2+r,1.5*pi)): P+=[(cx+r*math.cos(a0+t),cy+r*math.sin(a0+t)) for t in np.linspace(0,pi/2,5)]
        Q=[]; 
        for p,q in zip(P,P[1:]+P[:1]): L=math.hypot(q[0]-p[0],q[1]-p[1]); m=max(1,int(L/.38)); Q+=[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t) for t in np.arange(m)/m]
        return Q
    return [(w/2*math.cos(t),l/2*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
DM=22/12   # one tile of the damask, 22 inches
def plate(F,r,n):   # scalloped plate in the Crown pattern, the flag away from the guest
    T=np.linspace(0,2*pi,n+1); sc=lambda t:1-.022*abs(math.cos(6*t))**6; pr=((0,.016,0),(.62,.016,0),(.70,.030,.3),(.99,.062,1.),(1.,.052,1.)) if n>20 else ((0,.02,0),(1.,.055,1.)); KEEP.add(CID[0]); P=[[(q*r*(1+(sc(t)-1)*k)*math.cos(t),q*r*(1+(sc(t)-1)*k)*math.sin(t),z*(r/.41)**.5) for q,z,k in pr] for t in T]; grid('chinap',[[F(*p) for p in row] for row in P],[[(.5+x/r*.4885,.5+y/r*.4885) for x,y,_ in row] for row in P])
def mitre(F,lo):   # napkin folded as a bishop's mitre, a roll tucked in the top
    m=8 if lo else 24; T=np.linspace(0,2*pi,m+1); x=lambda t,k:.185*k*math.cos(t); y=lambda t,k:.118*k*math.sin(t)*(abs(math.sin(t))**.25); top=lambda t:.255+.265*abs(math.sin(t))**1.35; Z=(0,.33,.67,1.); KEEP.add(CID[0]); grid('napkin',[[F(x(t,1-.10*z**2),y(t,1+.10*z-.34*z*z),.05+z*top(t)) for z in Z] for t in T],[[(t*.155/DM,z*top(t)/DM) for z in Z] for t in T])
    if not lo:   # the turned-down band of the fold
        [grid('napkin',[[F(x(t,1.02),y(t,1.02)*1.02,.05+h0),F(x(t,1.0),y(t,1.045),.05+h0+(.15 if s>0 else .11)+.05*abs(math.sin(t))**2)] for t in np.linspace(q,q+pi,11)],[[(t*.155/DM+.4,v) for v in(.08,.18)] for t in np.linspace(q,q+pi,11)]) for q,h0,s in((0,.0,1),(pi,.0,-1))]
        ball('crust',F(0,0,.345),(.105,.075,.062),n=6,m=10)
def setting(x,y,a,lo):   # one cover, seen from the guest's side: Crown pattern plate, damask napkin, silver and glasses
    F=lambda u,d,v:(x+u*math.cos(a)-d*math.sin(a),y+u*math.sin(a)+d*math.cos(a),2.46+v); plate(F,.41,48 if not lo else 12); mitre(F,lo)
    if lo: return
    for j,(u,k,L) in enumerate(((-.50,0,.64),(-.61,0,.58),(.50,1,.70),(.61,1,.64),(.725,2,.60))): KEEP.add(CID[0]); h=.008+.002*j; quad('cut',[F(u-.125,-.36,h),F(u+.125,-.36,h),F(u+.125,-.36+L,h+.006),F(u-.125,-.36+L,h+.006)],[(k/4,0),((k+1)/4,0),((k+1)/4,1),(k/4,1)])
    for u,d,k in((.40,.46,1.),(.58,.38,.82)): lathe('pane',[(.075*k,.012),(.015*k,.03),(.014*k,.20*k),(.07*k,.26*k),(.088*k,.34*k),(.078*k,.46*k)],F(u,d,0),12)
    lathe('pane',[(0,.012),(.085,.012),(.095,.30),(.088,.30),(.080,.03)],F(.27,.60,0),12); plate(lambda u,d,v:F(u-.52,d+.46,v),.25,24)
def lampt(x,y,lo,z=2.46):   # little table lamp: silver stick, gathered crimson silk shade with a fringe (White Star's own picture)
    lathe('silver',[(.27,0),(.265,.022),(.20,.05),(.10,.075),(.055,.10),(.045,.14),(.075,.17),(.045,.20),(.034,.30),(.040,.44),(.062,.50),(.040,.53),(.075,.56),(.05,.60),(.022,.63),(.022,1.0)] if not lo else [(.26,0),(.06,.08),(.04,.60),(.02,.95)],(x,y,z),16 if not lo else 6); m=48 if not lo else 12; pr=[(.500,.60),(.488,.665),(.455,.76),(.412,.87),(.366,.98),(.335,1.05),(.345,1.115)] if not lo else [(.50,.60),(.41,.87),(.335,1.09)]
    P=[[(x+a*math.cos(t),y+a*math.sin(t),z+b) for a,b in pr] for t in np.linspace(0,2*pi,m+1)]; KEEP.add(CID[0]); grid('shadeR',P,[[(k/m,(b-.60)/.515) for a,b in pr] for k in range(m+1)]); KEEP.add(CID[0]); grid('shadeR',[[(x+a*math.cos(t),y+a*math.sin(t),z+b) for a,b in((.332,1.055),(.03,1.035))] for t in np.linspace(0,2*pi,m+1)],[[(k/m*.8,v) for v in(.86,.62)] for k in range(m+1)])
def flowers(x,y,lo,k=1.,z=2.46):
    lathe('silver',[(.13*k,0),(.05*k,.03),(.05*k,.10),(.16*k,.20),(.20*k,.28)],(x,y,z),12 if not lo else 6); r=np.random.default_rng(3)
    for i in range(5 if lo else 16): a=i*2.4; q=.20*k*((i+.5)/16)**.5*(1 if not lo else 1.6); ball('rose' if i%3 else 'napkin',(x+q*math.cos(a),y+q*math.sin(a),z+.36+.10*(1-q/.2/k)+r.uniform(-.03,.03)),.065*k*(1.5 if lo else 1),n=3 if lo else 4,m=5 if lo else 7)
    if not lo: [ball('leafg',(x+.2*k*math.cos(a),y+.2*k*math.sin(a),z+.28),(.09,.09,.03),n=3,m=6) for a in np.linspace(0,2*pi,8)[:-1]]
TYPES={}
def table(name,w,l,kind,seats,deco=1):
    """seats: (x,y,facing) of chairs round the table; w along x, l along y"""
    TYPES[name]=(w,l,seats)
    for lo in(False,True):
        GRP[0]='i_'+name+('~' if lo else ''); P=outline(w+.06,l+.06,kind,48 if not lo else 20); P=P[::2] if lo and kind=='rect' else P; n=len(P); z=2.45; KEEP.add(CID[0]); add('cloth',[(p[0],p[1],z) for p in P]+[(0,0,z)],(f_:=[(i,(i+1)%n,n) for i in range(n)]),[[((P[k][0]/DM+.1,P[k][1]/DM) if k<n else (.1,0.)) for k in q] for q in f_])
        s=np.r_[0,np.cumsum([math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(P,P[1:]+P[:1])])]; per=s[-1]; lev=((0.,0.,2.45),(.05,0.,2.40),(.07,.35,1.95),(.10,.8,1.45),(.13,1.,1.02)) if not lo else((0.,0.,2.45),(.05,0,2.38),(.12,.6,1.02)); G=[]
        for i in range(n+1):
            p=P[i%n]; q=math.hypot(*p)+1e-9; cr=0.
            if kind=='rect': cx,cy=w/2-abs(p[0]),l/2-abs(p[1]); cr=math.exp(-((max(cx,cy))/.42)**2)
            rp=.5+.5*math.sin(2*pi*round(per/(.9 if kind!='rect' else 1.5))*s[i]/per+1.3*math.sin(2*pi*round(5*per/2/pi)*s[i]/per)); ox,oy=(p[0]/q,p[1]/q); G.append([(p[0]+ox*(o+k*(.10*rp+.20*cr)),p[1]+oy*(o+k*(.10*rp+.20*cr)),h-(.16*cr if h<1.2 else 0)) for o,k,h in lev])
        al=np.r_[0,np.cumsum([math.hypot(b[0]+.5*b[1]*.1-a[0]-.5*a[1]*.1,b[2]-a[2]) for a,b in zip(lev,lev[1:])])]; kp=round(per/DM)*DM/per; grid('clothb',G,[[(si*kp/DM,.004+(al[-1]-q)/DM) for q in al] for si in s])
        if not lo: 
            for yy_ in((-l*.28,l*.28) if l>w else(0,)): box('oakc',-w*.22,w*.22,yy_-.11,yy_+.11,.12,2.2); box('oakc',-w*.36,w*.36,yy_-.14,yy_+.14,0,.14)
        for x,y,a in seats:   # settings just inside the edge, before each chair
            c,s_=-math.sin(a),math.cos(a); t=.62; hx,hy=w/2,l/2
            if kind=='rect': ex=(hx if abs(c)>.5 else 1e9); ey=(hy if abs(s_)>.5 else 1e9); px=x if abs(c)<.5 else -c/abs(c)*(hx-t+.05); py=y if abs(s_)<.5 else -s_/abs(s_)*(hy-t+.05)
            else: q=1/math.hypot(x/hx,y/hy); px,py=x*q-(-c)*0,y*q; px+=c*t; py+=s_*t
            setting(px,py,a,lo)
        if deco==1: lampt(0,.0,lo); (flowers(0,l*.17,lo,.8) if l>3.8 else None)
        if deco==2: [lampt(0,s*l*.27,lo) for s in(-1,1)]; flowers(0,0,lo,1.4)
        if deco==0: flowers(0,0,lo,.6)
        GRP[0]='main'
def sides(w,l,ew=0,ens=0,off=.92):   # chairs: ew on each x side, ens on each y side
    S=[]
    for s in(1,-1): S+=[(s*(w/2+off),q,s*pi/2) for q in((0,) if ew==1 else (-max(.99,l*.25),max(.99,l*.25)) if ew==2 else())]; S+=[(q,s*(l/2+off),0 if s<0 else pi) for q in((0,) if ens==1 else(-max(.99,w*.25),max(.99,w*.25)) if ens==2 else())]
    return S
def roundseats(w,l,n,off=.92,ph=0.): 
    T=np.linspace(0,2*pi,400); X=np.c_[w/2*np.cos(T),l/2*np.sin(T)]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; o=[]
    for i in range(n): t=np.interp((i+ph)/n*s[-1],s,T); nx,ny=math.cos(t)/(w/2),math.sin(t)/(l/2); q=math.hypot(nx,ny); nx/=q; ny/=q; o.append((w/2*math.cos(t)+nx*off,l/2*math.sin(t)+ny*off,math.atan2(nx,-ny)))
    return o
def furnish(items,jig=5.,seed=4):
    """items: (type,x,y,deg). places each table and draws its chairs up to it"""
    rs=np.random.default_rng(seed); CH=INST.setdefault('chair',[])
    for t,x,y,dg in items:
        INST.setdefault(t,[]).append((x,y,0.,dg)); F=place(x,y,dg); w,l,S=TYPES[t]
        for sx,sy,a in S: k=rs.uniform(-.03,.10); X=F(sx+math.sin(a)*k,sy-math.cos(a)*k,0); CH.append((X[0],X[1],0.,dg+math.degrees(a)+rs.uniform(-jig,jig)))
def finish_furniture():
    solid('chair',CHB)
    for t,(w,l,S) in TYPES.items():
        if t in INST: solid(t,[(-w/2,w/2,-l/2,l/2,0,2.5)])
        else: [ACC.pop(k) for k in list(ACC) if k[0] in('i_'+t,'i_'+t+'~')]

mir=lambda F:(lambda u,v,d:(-F(u,v,d)[0],*F(u,v,d)[1:]))   # the same wall on the other side of the ship
OCT=lambda h,c=.27:[(h-c*h,-h),(h,-h+c*h),(h,h-c*h),(h-c*h,h),(-h+c*h,h),(-h,h-c*h),(-h,-h+c*h),(-h+c*h,-h)]
def col8(x,y,z1=7.95):   # slim chamfered saloon column, panelled shaft, moulded cap
    pr=[(.43,0),(.43,.50),(.39,.58),(.36,.66),(.325,.74),(.325,z1-.62),(.36,z1-.60),(.36,z1-.52),(.325,z1-.50),(.325,z1-.36),(.37,z1-.33),(.43,z1-.22),(.48,z1-.16),(.48,z1-.03),(.45,z1),(.40,z1)]; KEEP.add(CID[0])
    O=[OCT(h) for h,_ in pr]; grid('mould',[[(x+O[k][i%8][0],y+O[k][i%8][1],z) for k,(h,z) in enumerate(pr)] for i in range(9)],[[(i*.12,z/4) for h,z in pr] for i in range(9)],flip=False)
    for i in range(4): F=lambda u,v,d,i=i:[(x+u,y-d,v),(x+d,y+u,v),(x-u,y+d,v),(x-d,y-u,v)][i]; ring('mould',F,R(-.20,.20,.95,z1-.80),[(0,.315),(0,.348),(.03,.356),(.06,.325)])
def abeam(x,y0,y1,z1=HC,zs=7.95,zf=8.62,hw=.30,r=1.25,ends=(1,1)):   # beam with rounded shoulders on scroll brackets, running fore and aft
    Y=[(y0,zs if ends[0] else zf)]+([(y0+.50+r*(1-math.cos(t)),zs+(zf-zs)*math.sin(t)) for t in np.linspace(0,pi/2,9)] if ends[0] else [])+[(y0+(y1-y0)*k/8,zf) for k in range(3,6)]+([(y1-.50-r*(1-math.cos(t)),zs+(zf-zs)*math.sin(t)) for t in np.linspace(pi/2,0,9)] if ends[1] else [])+[(y1,zs if ends[1] else zf)]
    grid('mould',[[(x-hw,y,z1),(x-hw,y,z+.10),(x-hw+.05,y,z+.05),(x-hw+.10,y,z),(x+hw-.10,y,z),(x+hw-.05,y,z+.05),(x+hw,y,z+.10),(x+hw,y,z1)] for y,z in Y],[[(y/4,k*.1) for k in range(8)] for y,z in Y])
    for s in(-1,1): F=lambda u,v,d,s=s:(x+s*(hw+d),y0+u,v); slab('mould',F,0,y1-y0,8.74,8.82,0,.07); slab('mould',F,0,y1-y0,8.82,8.92,0,.13)
    for (y,z),e_ in((Y[0],ends[0]),(Y[-1],ends[1])): quad('mould',[(x-hw,y,z),(x+hw,y,z),(x+hw,y,z1),(x-hw,y,z1)],[(0,0)]*4)
def bracket(x,y):   # carved S-shaped bracket over the cap, across the ship, with a scroll at each end
    for s in(-1,1):
        P=crom([(.44,7.97),(.55,8.04),(.55,8.18),(.44,8.32),(.46,8.46),(.62,8.58),(.80,8.66),(.80,8.80),(.66,8.86)],4).tolist(); w=.20
        grid('mould',[[(x+s*p[0],y+q,p[1]) for q in(-w,-w+.04,w-.04,w)] for p in P],[[(i*.1,j*.1) for j in range(4)] for i in range(len(P))]); C=[(.28,8.86),(.28,7.97)]+P
        for q in(-w,w):
            add('mould',[(x+s*.40,y+q,8.45)]+[(x+s*p[0],y+q,p[1]) for p in C],[(0,i,i+1) for i in range(1,len(C))]+[(0,len(C),1)],[[(0,0)]*3]*len(C)); e=q*1.06
            for cx_,cz_,R_,o in((.47,8.10,.085,1),(.70,8.74,.085,-1)): T=np.linspace(0,1,15); tube('mould',[(x+s*(cx_+R_*(1-.8*t)*math.cos(o*9*t)),y+e,cz_+R_*(1-.8*t)*math.sin(o*9*t)) for t in T],np.linspace(.026,.014,15),5)
def sideb(F,c,w=2.0,h=3.0,dp=1.5):   # oak sideboard against a wall
    slab('oak',F,c-w,c+w,.3,h-.12,0,dp); slab('oakc',F,c-w-.1,c+w+.1,h-.12,h,0,dp+.1); slab('oakc',F,c-w+.05,c+w-.05,0,.3,0,dp-.12); n=max(2,round(w)); q=2*w/n
    for k in range(n): a=c-w+k*q; ring('oakc',lambda u,v,d:F(u,v,dp+d),R(a+.12,a+q-.12,.45,h-.95),PN); ring('oakc',lambda u,v,d:F(u,v,dp+d),R(a+.12,a+q-.12,h-.82,h-.22),PN[:4]); ball('brass',F(a+q/2,h-.52,dp+.06),.05,n=4,m=6)
def oakface(F,L,piano=True):
    """carved oak front of a casing: arched bays with lion panels, a wide flat arch in the middle standing forward (1911 photograph)"""
    H=np.load('tex/s_lion_h.npy'); c=L/2; Z=8.95; e=1.75; b=c-4.0; fw=.32; Fm=lambda u,v,d,F=F:F(u,v,d+fw); SG=((0,e,F),(e,L-e,Fm),(L-e,L,F)); sl=lambda m,z0,z1,d:[slab(m,G,a,q,z0,z1,-.02,d) for a,q,G in SG]
    for a,q,G in SG: rect('oak',G,a,q,0,Z,0,sc=(3.,3.))
    [quad('oak',[F(u,0,0),F(u,0,fw),F(u,Z,fw),F(u,Z,0)],[(0,0),(0,.1),(3,.1),(3,0)]) for u in(e,L-e)]; sl('oakc',0,.35,.22); sl('oakc',Z-1.05,Z-.95,.42); sl('oakc',Z-.12,Z,.60); sl('oakc',Z-.26,Z-.12,.48)
    n=7; [relief('lion',Fm,(e+(L-2*e)*k/n+.12,e+(L-2*e)*(k+1)/n-.12,Z-.88,Z-.34),np.tile(H[60:360,:],(1,2)),.12,(0,1,.68,.94),46,base=.10) for k in range(n)]; [rect('oband',G,a+.1,a+e-.1,Z-.90,Z-.32,.06,uv=(0,.8,0,1)) for a,G in((0,F),(L-e,F))]
    def pil(G,u,w=.27): slab('oakc',G,u-w,u+w,.35,Z-1.05,0,.34); rect('ostrap',G,u-w+.05,u+w-.05,3.3,5.05,.345,uv=(0,1,0,1)); rect('oguil',G,u-w+.05,u+w-.05,5.35,Z-1.45,.345,uv=(0,1,0,1.95)); [slab('oakc',G,u-w-.03,u+w+.03,z0,z0+.12,0,.40) for z0 in(3.18,5.14)]; slab('oakc',G,u-w-.07,u+w+.07,Z-1.35,Z-1.05,0,.44); slab('oakc',G,u-w-.05,u+w+.05,2.95,3.2,0,.42); [tube('oakc',[G(u+q*(w+.02)+.10*(1-.75*t)*math.cos(q*9*t),Z-1.42+.10*(1-.75*t)*math.sin(9*t),.40) for t in np.linspace(0,1,13)],.028,5) for q in(-1,1)]
    [pil(G,u) for G,u in((F,.30),(Fm,e+.30),(Fm,b),(Fm,L-b),(Fm,L-e-.30),(F,L-.30))]
    for s in(0,1):
        M0=(lambda u,v,d:F(L-u,v,d)) if s else F; M=lambda u,v,d:M0(u,v,d+fw); relief('lion',M0,(.68,e-.10,3.6,6.6),H[:,250:630],.14,(.28,.72,0,1),26,base=.04); rect('oguil',M0,.72,e-.12,6.8,Z-1.2,.05,uv=(0,1,0,.7)); a0,a1=e+.62,b-.30; m,w=(a0+a1)/2,(a1-a0)/2; h_=Z-1.2-3.25-w; P=arch(m,3.25,w-.06,h_,14); ring('oakc',M,P,[(-.14,0),(-.14,.22),(-.05,.28),(0,.20),(0,.02)]); relief('lion',M,(m-w*.74,m+w*.74,3.55,6.45),H,.20,(0,1,0,1),15,base=.04); ring('oakc',M,R(m-w*.80,m+w*.80,3.48,6.52),PN)
        for q in(-1,1): x0,x1=sorted((m+q*w*.52,m+q*(w+.02))); relief('lion',M,(x0,x1,Z-1.98,Z-1.12),H[60:360,:480] if q<0 else H[60:360,480:],.10,(0,.5,.68,.94) if q<0 else (.5,1,.68,.94),30,base=.02)
        cup=lambda u0,u1:(slab('oak',M0,u0,u1,.35,2.85,0,1.45),slab('oakc',M0,u0-.06,u1+.06,2.85,3.0,0,1.56),[(ring('oakc',lambda u,v,d:M0(u,v,1.45+d),R(u0+(u1-u0)*k/2+.1,u0+(u1-u0)*(k+1)/2-.1,z0,z1),PN)) for k in(0,1) for z0,z1 in((.5,1.95),(2.08,2.72))],[relief('lion',M0,(u0+(u1-u0)*(k+.5)/2-.55,u0+(u1-u0)*(k+.5)/2+.55,.72,1.74),H,.09,(0,1,0,1),44,base=1.46) for k in(0,1)],[ball('brass',M0(u0+(u1-u0)*(k+.5)/2,2.40,1.53),.055,n=4,m=6) for k in(0,1)]); cup(.1,b-.32)
    F=Fm; P=[(c-3.68,3.25),(c+3.68,3.25)]+[(c+3.68*math.cos(t),5.9+1.75*math.sin(t)**.8) for t in np.linspace(0,pi,25)]; ring('oakc',F,P,[(-.16,0),(-.16,.26),(-.06,.32),(0,.22),(0,.02)]); [relief('lion',F,(*sorted((c+s*.5,c+s*3.2)),5.0,6.7),H[60:900,:],.16,(0,1,.15,.95),20,base=.03) for s in(-1,1)]; slab('oakc',F,c-.30,c+.30,4.4,7.9,0,.30); rect('ostrap',F,c-.26,c+.26,5.6,7.5,.305,uv=(0,1,0,1)); [relief('lion',F,(*sorted((c+s*2.5,c+s*3.7)),7.0,7.8),H[60:360,:480] if s<0 else H[60:360,480:],.10,(0,.5,.68,.94) if s<0 else (.5,1,.68,.94),30,base=.02) for s in(-1,1)]
    if piano:
        slab('oak',F,c-2.7,c+2.7,.25,4.35,0,1.45); slab('oakc',F,c-2.85,c+2.85,4.35,4.50,0,1.62); slab('oakc',F,c-2.7,c+2.7,2.02,2.26,1.4,2.45); slab('oakc',F,c-2.7,c+2.7,2.26,2.86,1.45,1.62); slab('oakc',F,c-2.62,c+2.62,2.26,2.34,1.6,2.42)
        [turned('oakc',F(c+s*2.45,0.,2.25),F(c+s*2.45,2.02,2.25),LEG) for s in(-1,1)]; T=np.linspace(0,2*pi,29)[:-1]; ring('oakc',lambda u,v,d:F(u,v,1.45+d),[(c+1.05*math.cos(t),3.6+.46*math.sin(t)) for t in T],[(-.10,0),(-.10,.05),(0,.08),(.08,.02)]); relief('lion',F,(c-.62,c+.62,3.22,3.98),H[180:780,:],.10,(0,1,.2,.8),40,base=1.47); [relief('lion',F,(*sorted((c+s*1.3,c+s*2.55)),3.05,4.2),H[:,:],.10,(0,1,0,1),40,base=1.47) for s in(-1,1)]; [ring('oakc',lambda u,v,d:F(u,v,1.45+d),R(c+a,c+a+1.6,.5,1.85),PN) for a in(-2.55,-.8,.95)]
        slab('oakc',F,c-.52,c+.52,4.5,4.62,.45,1.15); slab('oak',F,c-.42,c+.42,4.62,5.25,.52,1.08); P=[(c-.42,5.25)]+[(c+.42*math.cos(t),5.25+.36*math.sin(t)) for t in np.linspace(pi,0,13)]; ring('oakc',lambda u,v,d:F(u,v,1.08+d),[(c+.26*math.cos(t),5.12+.26*math.sin(t)) for t in T],[(-.05,0),(-.05,.05),(0,.03)]); poly('napkin',F,[(c+.26*math.cos(t),5.12+.26*math.sin(t)) for t in T],1.09); grid('oakc',[[F(u,v,.52),F(u,v,1.08)] for u,v in P],[[(0,0),(0,.1)]]*len(P)); [poly('oakc',F,P[::q],d_) for q,d_ in((1,1.075),)]; [quad('dark',[F(c+a_*.0-.012*k_,5.12,1.10),F(c+.012*k_,5.12,1.10),F(c+x_+.008,5.12+y_,1.10),F(c+x_-.008,5.12+y_,1.10)],[(0,0)]*4) for a_,k_,x_,y_ in((0,1,-.03,.20),(0,1,-.09,.10))]
        [lampt(*F(c+s*1.9,0,.9)[:2],True,4.5) for s in(-1,1)]
        x,y,_=F(c,0,3.4); lathe('oakc',[(0,1.5),(.62,1.5),(.62,1.62),(0,1.62)],(x,y,0),18); lathe('leather',[(.60,1.62),(.52,1.74),(0,1.78)],(x,y,0),18); lathe('oakc',[(.5,0),(.12,.2),(.10,1.5)],(x,y,0),10)
AVOID=[lambda x,y:False]
def palm(x,y,h=6.2,z=0,seed=0):   # tall, airy kentia palm, the kind in the photographs of Olympic, in a china pot on a turned stand
    rp=np.random.default_rng(int(abs(x)*37+abs(y)*11)+seed); lathe('oakc',[(.62,0),(.60,.10),(.20,.22),(.13,.45),(.20,.70),(.12,.95),(.46,1.18),(.50,1.28),(0,1.29)],(x,y,z),14); lathe('chinaw',[(0,1.29),(.40,1.29),(.56,1.75),(.64,2.25),(.70,2.34),(.58,2.34)],(x,y,z),18); lathe('soil',[(.60,2.24),(0,2.28)],(x,y,z),12)
    n=9
    for i in range(n):
        a=i*2.399+rp.uniform(-.2,.2); f=i/n; top=h/6.4*rp.uniform(4.3,4.9)*(1-.36*f); out=(1.25+1.25*f)*rp.uniform(.88,1.1); ca,sa=math.cos(a),math.sin(a)
        for _ in range(5):
            if not any(AVOID[0](x+ca*out*q,y+sa*out*q) for q in(.5,.8,1.05)): break
            a+=.9; ca,sa=math.cos(a),math.sin(a); out*=.86
        else: continue
        C=crom([(0,2.25),(.07*out,2.25+top*.36),(.22*out,2.25+top*.70),(.55*out,2.25+top*.96),(.93*out,2.25+top*.93),(1.20*out,2.25+top*.66)],4); m=len(C); k0=int(m*.42); P=[C[k] for k in sorted({*range(k0,m,2),m-1})]; q_=len(P); L=(.74+.16*f)*min(1.,out/1.1)*rp.uniform(.92,1.08); roll=rp.uniform(-.16,.16)
        for s_ in(-1,1): KEEP.add(CID[0]); grid('frond',[[(x+ca*q[0]-sa*s_*w*L,y+sa*q[0]+ca*s_*w*L,z+q[1]-dz*L+s_*w*L*roll) for w,dz in((0,0),(.54,.06+.12*j/(q_-1)),(.90,.40+.20*j/(q_-1)))] for j,q in enumerate(P)],[[(.015+.965*j/(q_-1),v) for v in(.985,.42,.035)] for j in range(q_)])   # a little inside the edge of the picture, so that the stalk on one side does not show as a line on the other
        tube('oakg',[(x+ca*q[0],y+sa*q[0],z+q[1]-.010) for q in C[:m-2:2]],np.linspace(.030,.010,len(C[:m-2:2])),4)
mat('frond',tex='tf_kentia.png',rough=.45,alpha=True,two=True,bakecol=(.065,.115,.036)); mat('soil',(.03,.02,.014),.95); mat('oakg',(.09,.15,.045),.6)
# White Star's own printed plan of Titanic, December 1911: 115 tables and 554 chairs. It differs from the plate of Olympic in The Shipbuilder (532): tables for four against the after wall, a third chair at the tables beside the screens, a few others.
# places in pixels of the plate, half of the room: d3 has its third chair towards the middle, r5 one end chair towards the ship's side, p5 one at an end
HALF=[(t,c,435 if t!='p4' else 445) for t,c in(('sq8',119),('p4',273),('p4',364),('sq8',494),('r6',654),('sq8',809),('p4',940),('sq8',1069),('r6',1227),('sq8',1383),('p4',1515),('p4',1605),('sq8',1757))]+[('o8',243,283),('o8',420,285),('o8',1458,293),('o8',1632,293),('ov10',943,287),('p4',90,143),('p4',89,273),('r5',202,133),('r6',350,133),('r6',503,133),('p4',618,167),('p4',709,167),('p5',781,167),('r6',935,115),('p5-',1097,170),('p4',1182,170),('p4',1262,170),('r6',1370,140),('r6',1522,140),('r5',1673,140),('p4',1790,160),('p4',1786,285)]+[('d2',c,r) for c,r in((105,72),(605,75),(767,67),(1110,69),(1278,71),(1780,72),(585,264),(735,264),(1160,266),(1300,266))]+[('d3',c,303) for c in(585,735,1160,1290)]+[(t,c,612) for t,c in(('c4',652),('c5',797),('d2',940),('c5',1078),('c5',1226),('c4',1360))]
MIDDLE=[('p4',34.2),('q6',43.9),('ov12',57.4),('s4',70.8),('q6',81.4)]   # down the middle, feet from the after wall
def seatplan():   # every table of the saloon: (type, x, y, degrees), y from the after wall
    o=[]
    for t,c,r in HALF:
        for s in(-1,1): o.append((t.rstrip('-'),s*Xp(r),Yp(c),180 if t=='p5-' or t=='c5' and s>0 or t in('d3','r5') and s<0 else 0))
    return o+[(t,0.,y,0) for t,y in MIDDLE]
def tables():
    table('sq8',4.3,4.1,'rect',sides(4.3,4.1,2,2)); table('p4',2.8,3.6,'rect',sides(2.8,3.6,2,0)); table('p5',2.8,3.6,'rect',sides(2.8,3.6,2,0)+[(0,2.72,pi)]); table('r6',4.1,2.8,'rect',sides(4.1,2.8,1,2)); table('r5',4.1,2.8,'rect',sides(4.1,2.8,0,2)+[(2.97,0,pi/2)]); table('d2',1.5,2.6,'rect',sides(1.5,2.6,0,1)); table('d3',1.5,2.6,'rect',sides(1.5,2.6,0,1)+[(-1.67,0,-pi/2)]); table('o8',4.8,4.8,'round',roundseats(4.8,4.8,8)); table('ov10',3.3,7.,'oval',roundseats(3.3,7.,10,ph=.5),2); table('ov12',5.5,10.6,'oval',roundseats(5.5,10.6,12),2); table('c4',3.9,2.9,'rect',sides(3.9,2.9,0,2)); table('c5',3.9,2.9,'rect',sides(3.9,2.9,0,2)+[(2.87,0,pi/2)]); table('s4',3.7,2.9,'rect',sides(3.7,2.9,1,1)); table('q6',3.9,3.9,'rect',sides(3.9,3.9,2,1)); chair(); chair(True)
Yp=lambda c:(c/2.8+20-35)/5.59; Xp=lambda c:-(c/2.8+20-286.5)/5.58   # plan pixels to feet

def doorways(id,L):   # after a bake: hand the page the doorways in the room's own frame. (kit.finish would also write them to plans/rooms, which is read in ship feet)
    import json; f=f'{HERE}/raw/{id}/room.json'
    if 'bake' in sys.argv and os.path.exists(f): J=json.load(open(f)); J['portals']=L; json.dump(J,open(f,'w')); print('DOORWAYS',len(L))
