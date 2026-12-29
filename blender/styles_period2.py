"""Walls, floors and ceilings of the ten designs Harland and Wolff fitted themselves in the special staterooms of B and C Deck: styles p_ad, p_ir, p_l6s, p_l6o, p_ep, p_epm, p_ge, p_l4, p_l5, p_re. The forms follow the photograph of B-51 on Titanic, and for the other rooms Olympic's rooms in the
same styles (The Shipbuilder, 1911, Figs. 94 to 104; photographs of C-55 and C-76). What is seen and what is a guess: research/rooms/period1.md. Furniture, doors and lights: furn_period2.py; the frame that puts a room together: make() in styles_period1.py.
One wall is drawn by low2(): skirting, dado, panels, uprights, door cases and window cases, all taken from the table CF of the set; top2() draws frieze and cornice, over: the ceiling."""
from styles_period1 import *
from styles_period1 import *
from furn_period2 import *      # after the walls of the first six designs: arched() here is the one of furn_period2
from furn_period2 import _1
CF={}
for n_,f_,inch,avg in(('ad','p2_adb_carp' if DECK=='B' else 'p2_ad_carp',10 if DECK=='B' else 7,(.041,.062,.042) if DECK=='B' else (.061,.095,.050)),('ir','p2_ir_carp',9,(.052,.029,.018)),('l6s','p2_l6s_carp',11,(.042,.066,.052)),('ep','p2_ep_carp',8,(.036,.058,.038)),('epm','p2_epm_carp',9,(.040,.047,.063)),
    ('ge','p2_geb_carp' if DECK=='B' else 'p2_ge_carp',10,(.057,.063,.031) if DECK=='B' else (.088,.030,.021)),('l4','p2_l4_carp',10,(.069,.017,.012)),('l6o','p2_l6o_carp',12,(.069,.092,.111)),('re','p2_re_carp',18,(.401,.347,.220))): mat(f'p2_{n_}_fl',tex=f_+'.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=avg,web=dict(k='pile')); REP[f'p2_{n_}_fl']=inch/12
if DECK=='B': mat('p2_l5_fl',tex='p2_l5_carp.jpg',nrm='p1_carp_n.png',ns=.7,rough=.97,lm=True,bakecol=(.034,.056,.041),web=dict(k='pile')); REP['p2_l5_fl']=14/12
mat('p2_plug',(.42,.30,.12),.30,metal=.9,web=dict(k='metal'))
# ================ what the ten walls share
def upr(m,F,u,prof,z0,z1,caps=True): bend(m,F,[(u,z1),(u,z0)],prof,caps=caps)      # an upright moulding; prof as in bend(): (offset across, height over the wall)
def reed_(r,n=5,o=0.): return [(o+r*cos(t),r*sin(t)) for t in np.linspace(0,pi,n)]
def ent(X,F,u0,u1,z,h,d,row='dent',t=None,v=None):
    """small entablature with ends: ovolo, a row of ornament, a cap that stands out d"""
    w,v0,t0,o=WM[X]; t=t or t0; v=v or v0; A=[(0,z),(.03,z+.02),(.05,z+h*.28)]; B=[(.05,z+h*.28),(.05,z+h*.62)] if row=='dent' else [(.05,z+h*.28),(.05+d*.35,z+h*.62)]; C=[(B[-1][0],z+h*.62),(d*.86,z+h*.70),(d,z+h*.86),(d,z+h),(0,z+h+.002)]
    run(v,F,u0,u1,A,k0=1.,k1=1.); run(t,F,u0,u1,B,row,k0=1.,k1=1.); run(v,F,u0,u1,C,k0=1.,k1=1.); P=A+B[1:]+C[1:]
    for s,u in((-1,u0),(1,u1)):      # returns against the wall
        for (d0,z0),(d1,z1) in zip(P,P[1:]): add(v,[F(u+s*d0,z0,0),F(u+s*d0,z0,d0),F(u+s*d1,z1,d1),F(u+s*d1,z1,0)][::-s],[(0,1,2,3)],[[(0,0),(d0,0),(d1,.1),(0,.1)]])
def archi(X,F,h,segs,sill=False):
    """case round an opening. segs grow outwards from its edge: (distance0,d0,distance1,d1,row)"""
    w,v,t,o=WM[X]; mould(F,R(*h[:4])[::-1] if sill else [(h[0],0.),(h[0],h[3]),(h[1],h[3]),(h[1],0.)],segs,t,v,closed=sill)
def console(m,F,u,z1,h=.95,w=.20,d=.26,o=None):
    """carved bracket that carries a cornice: an S from the wall below to the full depth above"""
    P=[(.02,z1-h),(.05,z1-h+.03),(.085,z1-h*.80),(.075,z1-h*.62),(.085,z1-h*.45),(.15,z1-h*.26),(d*.88,z1-h*.13),(d,z1-.03),(d,z1)]; Q=[tuple(p) for p in crom(P,2)]; g=[[F(u+s*w/2,z,y) for s in(-1,1)] for y,z in Q]; s=cum(Q); grid(m,g,[[(q/4,0.),(q/4,w/2)] for q in s]) if 0 else None
    for (y0,z0),(y1,z1_) in zip(Q,Q[1:]): quad(m,[F(u-w/2,z0,y0),F(u+w/2,z0,y0),F(u+w/2,z1_,y1),F(u-w/2,z1_,y1)],[(z0/4,0),(z0/4,w/2),(z1_/4,w/2),(z1_/4,0)])
    for k in(-1,1):
        L=[(u+k*w/2,z,y) for y,z in Q]+[(u+k*w/2,z1,0.),(u+k*w/2,z1-h,0.)]; L=L[::-1] if k>0 else L; add(m,[F(*p) for p in L],[tuple(range(len(L)))],[[(p[1]/4,p[2]/2) for p in L]])
    o and orn_(o,lambda a,b,c:F(a,b,float(np.interp(b,[q[1] for q in Q],[q[0] for q in Q]))+.006+c),u,z1-h*.40,'hk',w*.72,h=h*.70,d=.0)
def lay2(F,a,b,p,q,dl,dr,wins,C):
    """panels of a stretch of wall; the mantelpiece keeps a broad one to itself, a window sits in the middle of its own"""
    n,g,w,mg=C['n'],C['g'],C['w'],C['mg']; fx=[(u0+u1)/2 for u0,u1,nm in fronted(F,b) if nm.startswith('fire')]; c=next((c for c in fx if p+3.4<c<q-3.4),None)
    if c is None: return even(p,q,dl,dr,n,g,w,mg),None
    h=C.get('fw',2.45); return even(p,c-h-g+mg,dl,False,n,g,w,mg)+[('f',c-h,c+h)]+even(c+h+g-mg,q,False,dr,n,g,w,mg),c
def low2(X):
    C=CF[X]
    def low(F,a,b,H,hs,sm):
        out=[]; bl=fronted(F,b); doors,full,wins,st=parts(F,a,b,H,hs); seen=[]
        for h in doors: C['case'](F,h,max(0.,h[0]-a),max(0.,b-h[1]),sm)
        for h in wins: C['win'](F,h,min(1.6,min([h[0]-a]+[h[0]-k[1] for k in wins if k[1]<h[0]])),min(1.6,min([b-h[1]]+[k[0]-h[1] for k in wins if k[0]>h[1]])))
        for p,q,dl,dr in st(C['cas']):
            C['line'](F,p,q); pan,fx=lay2(F,a,b,p,q,dl,dr,wins,C); m=C.get('wm',.34); pn=around_(pan,wins,m)
            for i,(k,u,v) in enumerate(pn): C['tall'](F,k,u,v,sm); C['dado'](F,k,u,v)
            U=[(x[2]+y[1])/2 for x,y in zip(pan,pan[1:])]; [C['up'](F,u) for u in U if not any(h[0]-m-.05<u<h[1]+m+.05 for h in wins)] if C.get('up') else 0
            for h in wins:
                if p<(h[0]+h[1])/2<q: C['dado'](F,'w',max(p+.1,h[0]-m+.16),min(q-.1,h[1]+m-.16))
            C.get('more') and C['more'](F,a,b,p,q,pn,fx,wins,out,sm,dl,dr); fx and not sm and beside(F,X,pn,fx,C.get('zw',5.55),out,seen); hung(F,b,[(('l' if k=='f' else k),u,v) for k,u,v in pn if k!='f'],bl,out,X,sm,dl,dr,seen,C.get('zw',5.55),C.get('zb',5.10),C.get('zk',5.3),C.get('hook','ff_brass'),C.get('mn',2.3))
        bedside(F,b,doors,sm,b-a>8,C.get('push','p2_plug')); return out
    return low
def beside(F,X,pn,fx,z,out,seen):
    """a wall light on each side of the mantelpiece, as in Fig. 95 and in the photograph of B-51"""
    for s in sorted([(u+v)/2 for k,u,v in pn if k!='f' and v-u>1.],key=lambda c:abs(c-fx))[:2]:
        if abs(s-fx)<4.9: out.append(lambda c=s:onwall('wl_'+X,F,c,.0,z)); 'w' in seen or seen.append('w')
def base2(X,z=.95): return lambda F,L,H,hs:wallr(WM[X][0],F,0,L,0,H-z,[h[:4] for h in hs])
def skirt(v,F,p,q,h=.62,d=.05): run(v,F,p,q,[(d,0),(d,h-.10),(d*.72,h-.05),(d*.72,h-.02),(0,h)])
def top2(rows,s=.34):
    """frieze and cornice from a list of (material, points, ornament row); depths shrink in the lobby"""
    def top(F,a,b,H,sm,k0,k1,hs):
        k=s if sm else 1.
        for m,P,row in rows(H): run(m,F,a,b,[(d*k if d>.06 else d,z) for d,z in P],row,k0,k1)
    return top
def frise(F,o,a,b,z,part,step,w=None,h=None,d=.012,skip=()):
    """ornaments of one kind in a row, evenly spaced. skip: stretches left free"""
    L=b-a-.24
    if L<step*.8: return
    n=max(1,round(L/step))
    for i in range(n):
        u=a+.12+L*(i+.5)/n
        if not any(p-.05<u<q+.05 for p,q in skip): orn_(o,F,u,z,part if isinstance(part,str) else part[i%len(part)],w,h,d)
def cof(x0,x1,y0,y1,H,D,s,wb,dp,segs,t,v,knot=None,kw=.3,o=None,m='p1_white',edge=None,off=(0,0)):
    """ceiling of square coffers: beams wb wide hang dp below the ceiling, the border along the cornice is a beam too. segs: section of a coffer from the beam's edge up, (inset0,depth0,inset1,depth1,row) with depths as parts of dp; knot: ornament where beams cross"""
    C=lambda u,v_,d:(v_,u,H-d); a,b,c,e=y0+D,y1-D,x0+D,x1-D; W,L=b-a,e-c
    if min(W,L)<1.3: return
    nu,nv=(max(1,round(W/s)),max(1,round(L/s))) if not isinstance(s,tuple) else (max(1,round(W/s[0])),max(1,round(L/s[1]))); eg=edge if edge is not None else wb*.5; A=[a+eg+(W-2*eg+wb)*i/nu for i in range(nu+1)]; B=[c+eg+(L-2*eg+wb)*i/nv for i in range(nv+1)]
    rect(m,C,a-.02,a+eg,c-.02,e+.02,dp); rect(m,C,b-eg,b+.02,c-.02,e+.02,dp); rect(m,C,a+eg,b-eg,c-.02,c+eg,dp); rect(m,C,a+eg,b-eg,e-eg,e+.02,dp)
    [rect(m,C,A[i]-wb,A[i],c+eg,e-eg,dp) for i in range(1,nu)]; [rect(m,C,A[i],A[i+1]-wb,B[j]-wb,B[j],dp) for i in range(nu) for j in range(1,nv)]
    for i in range(nu):
        for j in range(nv): mould(C,R(A[i],A[i+1]-wb,B[j],B[j+1]-wb),[(p,q*dp,r_,w_*dp,row) for p,q,r_,w_,row in segs],t,v)
    if knot: [orn_(o,lambda p,q,d:C(p,q,dp+d),A[i]-wb/2,B[j]-wb/2,knot,kw,d=.018) for i in range(1,nu) for j in range(1,nv)]
def field_(C,P,segs,t,v): mould(C,P,segs,t,v)
def ell(cu,cv,ru,rv,n=48): return [(cu+ru*cos(q),cv+rv*sin(q)) for q in np.linspace(0,2*pi,n+1)[:-1]]
LEAFB=[(0,0,.012,.030,None),(.012,.030,.040,.040,None),(.040,.040,.150,.026,'leaf'),(.150,.026,.175,.030,'bead'),(.175,.030,.190,0,None)]      # band of leaves on a ceiling
def simple_over(D=.30):      # ceiling of the small lobby: one thin frame
    def f(x0,x1,y0,y1,H,t,v):
        if min(x1-x0,y1-y0)>1.4: mould(lambda u,v_,d:(v_,u,H-d),R(y0+D+.10,y1-D-.10,x0+D+.10,x1-D-.10),[(0,0,.012,.018,None),(.012,.018,.040,.018,'bead'),(.040,.018,.050,0,None)],t,v)
    return f
LOB=simple_over()
WC=('p1_wtrim','p1_whitev')      # mouldings of the white ceilings: running ornament, plain
def coat2(C,F,u,z=5.3): coathook(F,u,z)
# ================ ad on B Deck: B-51 as photographed on Titanic. White walls, tall plain panels, pairs of reeds between them, flutes in the cornice
def adb():
    """sizes read off the photograph with its camera solved (research/making/suites.md): panels stand close together, each a double moulding; the window sits in an arched bay between pairs of reeds; dentils on the two walls across the ship only"""
    X='ad'; w,v,t,o=WM[X]; across=lambda F:abs(F(0,0,1)[1]-F(0,0,0)[1])>.5; REED=[(0,0,.010,.030,None),(.010,.030,.030,.040,None),(.030,.040,.050,.030,None),(.050,.030,.062,0,None)]
    def line(F,p,q): skirt(v,F,p,q,.64,.045); run(v,F,p,q,[(0,1.97),(.014,1.978),(.014,2.0),(0,2.01)]); run(v,F,p,q,[(0,2.10),(.022,2.12),(.026,2.19),(.044,2.215),(.044,2.24),(.066,2.30),(.074,2.335),(.074,2.375),(.030,2.40),(0,2.405)])
    def tall(F,k,u0,u1,sm): mould(F,R(u0,u1,2.56,7.22),REED,t,v); u1-u0>.8 and mould(F,R(u0+.185,u1-.185,2.745,7.035),[(0,0,.008,.022,None),(.008,.022,.026,.030,None),(.026,.030,.044,.022,None),(.044,.022,.052,0,None)],t,v)
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.030,None),(-.04,.030,.03,.045,None),(.03,.045,.060,.045,'bead'),(.060,.045,.18,.050,None),(.18,.050,.25,.072,'leaf'),(.25,.072,.28,.072,None),(.28,.072,.29,0,None)]); a_,b_=h[0]-min(.29,l),h[1]+min(.29,r); z=h[3]+.29
        rect(v,F,a_+.02,b_-.02,z,z+.34,.030); run(t,F,a_+.10,b_-.10,[(.034,z+.04),(.034,z+.29)],'flute'); orn_(o,F,(h[0]+h[1])/2,z+.165,'pat',.34,d=.045); ent(X,F,a_,b_,z+.34,.28,.22)
    def win(F,h,l,r):      # an arch springs from two pairs of reeds, an urn between scrolls stands under it; a thin panel with small corners below the sill
        c=(h[0]+h[1])/2; q=(h[1]-h[0])/2; sL,sR=[q+min(1.0,max(.22,e-.06)) for e in(l,r)]; z=6.80; s_=min(sL,sR)
        for k,S in((-1,sL),(1,sR)): [upr(v,F,c+k*(S-e),reed_(.030),2.40,z,False) for e in(.03,.15)]; box_=[c+k*(S+.03),c+k*(S-.21)]; slab(v,F,min(box_),max(box_),z,z+.075,0,.065)
        A=[(c+(sL if cos(e)<0 else sR)*cos(e)*.985,z+.075+.575*sin(e)) for e in np.linspace(0,pi,19)]; bend(v,F,A,[(.032,0),(.024,.030),(.006,.040),(-.018,.022),(-.024,0)],caps=False); sheet('p2_b51w',F,c-.46,c+.46,z+.055,z+.60,B5['urn'],.012)
        mould(F,R(*h[:4])[::-1],[(0,-.06,0,.006,None),(0,.006,.014,.006,None),(.014,.006,.018,0,None)],t,v); h[2]>3.1 and (ring(v,F,R(h[0]+.02,h[1]-.02,2.62,h[2]-.24),[(0,0),(.006,.010),(.018,.010),(.024,0)]),[orn_(o,F,x,y,'pat',.10,d=.006) for x in(h[0]+.10,h[1]-.10) for y in(2.70,h[2]-.32)])
    def more(F,a,b,p,q,pn,fx,wins,out,sm,dl,dr):
        if fx is None or sm: return
        side=[(u,v_) for k,u,v_ in pn if k!='f']; lt=sorted(side,key=lambda s:abs((s[0]+s[1])/2-fx))[:2]
        for s in(-1,1): u=fx+s*2.52; slab('p2_plug',F,u-.13,u+.13,2.42,2.56,0,.022); [lathe_('ff_dark',F,u+k*.06,2.49,[(.030,.0235),(0,.0235)],8) for k in(-1,1)]      # sockets beside the mantel
        w_=[(s[0]+s[1])/2 for s in side if (s[0]+s[1])/2>fx and s not in lt]      # the round plaque in the panel next to the window wall
        if w_:      # an oval in truth: it looks round because the photograph takes the wall aslant
            c=w_[0]; z=5.37; el=.80; disc('p2_white_v',F,c,z,[(.700,0),(.700,.050),(.680,.075),(.640,.070)],32,el); disc('p2_white_v',F,c,z,[(.655,.056),(.470,.040)],32,el); ring('p2_white_v',F,[(c+.462*cos(q),z+.462*.76*sin(q)) for q in np.arange(32)*2*pi/32],[(0,.036),(.012,.060),(.028,.044)]); A_,B_,C_,E_=B5['plaq']; poly('p2_b51w',F,[(c+.438*cos(q),z+.438*.76*sin(q)) for q in np.arange(32)*2*pi/32],.043,uvf=lambda x,y:((A_+((x-c)/.445*.5+.5)*(C_-A_))/1024,1-(E_-((y-z)/(.445*.76)*.5+.5)*(E_-B_))/1024))
    def rows(H,dn): z=lambda q:7.0+(q-7.)*(H-7.)/1.72; return [(v,[(0,z(7.50)),(.018,z(7.51)),(.018,z(7.535)),(0,z(7.545))],None),(v,[(0,z(7.66)),(.030,z(7.675)),(.050,z(7.73)),(.070,z(7.77)),(.10,z(7.78))],None),(t if dn else v,[(.10,z(7.78)),(.10,z(8.0))],'dent' if dn else None),(v,[(.10,z(8.0)),(.15,z(8.01)),(.165,z(8.06)),(.20,z(8.14)),(.27,z(8.22)),(.38,z(8.27)),(.40,z(8.27)),(.40,z(8.31)),(.52,z(8.31)),(.54,z(8.33)),(.54,H+.002)],None)]
    def top(F,a,b,H,sm,k0,k1,hs):
        k=.34 if sm else 1.
        for m,P,row in rows(H,across(F)): run(m,F,a,b,[(d*k if d>.06 else d,z) for d,z in P],row,k0,k1)
    def over(x0,x1,y0,y1,H,sm):      # one great field with dentils round it; between its beams and the walls fore and aft a narrow field, as far as the photograph shows
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        C=lambda u,v_,d:(v_,u,H-d); dp=.44; D=.53; t_,w_=WC; e,f=x0+D,x1-D; a,b=y0+D,y1-D; bw=.50; g=2.15; a2,b2=y0+g,y1-g; e2,f2=e+.30,f-.30; m='p1_white'
        rect(m,C,a2-bw,a2,e-.02,f+.02,dp); rect(m,C,b2,b2+bw,e-.02,f+.02,dp); rect(m,C,a2,b2,e-.02,e2,dp); rect(m,C,a2,b2,f2,f+.02,dp); [(rect(m,C,p,q,e-.02,e2,dp),rect(m,C,p,q,f2,f+.02,dp),rect(m,C,(p if p<a2 else q-.10),(p+.10 if p<a2 else q),e2,f2,dp)) for p,q in((a-.02,a2-bw),(b2+bw,b+.02))]
        mould(C,R(a2,b2,e2,f2),[(0,dp,0,.41,None),(0,.41,.05,.39,None),(.05,.39,.05,.19,'dent'),(.05,.19,.11,.17,None),(.11,.17,.14,.10,None),(.14,.10,.22,.055,None),(.22,.055,.24,0,None),(.52,0,.53,.026,None),(.53,.026,.57,.030,'bead'),(.57,.030,.58,0,None)],t_,w_)
        for p,q in((a+.08,a2-bw),(b2+bw,b-.08)): mould(C,R(p,q,e2,f2),[(0,dp,0,.36,None),(0,.36,.07,.26,None),(.07,.26,.12,.10,None),(.12,.10,.14,0,None),(.30,0,.31,.020,None),(.31,.020,.34,.020,None),(.34,.020,.35,0,None)],t_,w_)
        [orn_('p2_orn_w',C,p,q,'pat',.42,h=.42,d=.012) for p in(a2+.95,b2-.95) for q in(e2+.95,f2-.95)]
    CF[X]=dict(n=1.75,g=.22,w=2.45,mg=.09,cas=.31,line=line,tall=tall,dado=lambda *k:None,up=None,case=case,win=win,more=more,zw=5.72,fw=2.72,wm=1.04); DES[X]=dict(base=base2(X,1.0),low=low2(X),top=top,over=over,mat=v)
# ================ ad on C Deck: the bedroom of Fig. 102. White, small leaf mouldings, pilasters with drops, a broad frieze of honeysuckle under dentils
def adc():
    X='ad'; w,v,t,o=WM[X]; seg=[(0,0,.012,.026,None),(.012,.026,.030,.030,None),(.030,.030,.075,.020,'leaf'),(.075,.020,.085,.010,None),(.085,.010,.092,0,None)]
    def line(F,p,q): skirt(v,F,p,q,.60); run(v,F,p,q,[(0,2.18),(.026,2.20),(.030,2.23)]); run(t,F,p,q,[(.030,2.23),(.050,2.29)],'leaf'); run(v,F,p,q,[(.050,2.29),(.060,2.31),(.060,2.335),(0,2.35)]); run(v,F,p,q,[(0,6.62),(.022,6.63),(.030,6.655)]); run(t,F,p,q,[(.030,6.655),(.030,6.695)],'bead'); run(v,F,p,q,[(.030,6.695),(0,6.71)])
    def tall(F,k,u0,u1,sm): mould(F,R(u0,u1,2.52,6.50),seg,t,v); u1-u0>1.1 and mould(F,R(u0+.20,u1-.20,2.72,6.30),[(0,0,.005,.010,None),(.005,.010,.016,.010,None),(.016,.010,.021,0,None)],t,v)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.78,2.04),[(0,0,.010,.020,None),(.010,.020,.034,.020,'bead'),(.034,.020,.046,0,None)],t,v)
    def up(F,u): mould(F,R(u-.20,u+.20,2.40,6.60),[(0,0,.008,.030,None),(.008,.030,.036,.034,None),(.036,.034,.050,.016,None)],t,v); rect(v,F,u-.152,u+.152,2.448,6.552,.016); orn_(o,F,u,5.55,'hk',h=1.55,d=.022); orn_(o,F,u,6.40,'pat',.25,d=.026)
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.030,None),(-.04,.030,.03,.042,None),(.03,.042,.060,.042,'bead'),(.060,.042,.17,.048,None),(.17,.048,.25,.072,'leaf'),(.25,.072,.28,.072,None),(.28,.072,.29,0,None)]); c=(h[0]+h[1])/2; w_=min(l,r,.28); rect(v,F,h[0]-w_,h[1]+w_,h[3]+.28,7.02,.020); orn_(o,F,c,(h[3]+.28+7.02)/2+.0,'swag',min(1.05,1.2),h=.34,d=.030); [orn_(o,F,c+s*.86,(h[3]+7.30)/2,'pat',.22,d=.028) for s in(-1,1)]
    def win(F,h,l,r): u=(h[0]+h[1])/2; archi(X,F,h,[(0,-.05,0,.030,None),(0,.030,.04,.034,None),(.04,.034,.10,.026,'leaf'),(.10,.026,.12,0,None)],True); h[2]>3.2 and mould(F,R(h[0]-.10,h[1]+.10,2.52,h[2]-.22),[(0,0,.008,.016,None),(.008,.016,.024,.016,None),(.024,.016,.032,0,None)],t,v)
    def rows(H): z=lambda q:7.0+(q-7.)*(H-7.)/1.72; return [(v,[(0,7.03),(.020,7.035),(.030,7.06)],None),(t,[(.030,7.06),(.030,7.10)],'bead'),(v,[(.030,7.10),(0,7.115)],None),(v,[(0,z(7.72)),(.030,z(7.73)),(.050,z(7.76)),(.085,z(7.77))],None),(t,[(.085,z(7.77)),(.085,z(7.90))],'dent'),(v,[(.085,z(7.90)),(.14,z(7.92)),(.18,z(7.98))],None),(t,[(.18,z(7.98)),(.26,z(8.10))],'leaf'),(v,[(.26,z(8.10)),(.29,z(8.12)),(.29,z(8.18)),(.36,z(8.30)),(.50,z(8.40)),(.56,z(8.42)),(.56,H+.002)],None)]
    tp=top2(rows)
    def top(F,a,b,H,sm,k0,k1,hs):
        tp(F,a,b,H,sm,k0,k1,hs); z=lambda q:7.0+(q-7.)*(H-7.)/1.72; frise(F,o,a,b,z(7.42),('tip','anth'),.46,h=.44,d=.014)
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.54,(4.6,4.2),.62,.34,[(0,1.,0,.72,None),(0,.72,.03,.68,'bead'),(.03,.68,.14,.68,None),(.14,.68,.14,.36,None),(.14,.36,.17,.32,'bead'),(.17,.32,.28,.32,None),(.28,.32,.28,0,None),(.28,0,.36,.04,'leaf'),(.36,.04,.37,0,None)],*WC,edge=.40)
    CF[X]=dict(n=1.55,g=.62,w=3.1,mg=.14,cas=.32,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.45,fw=2.45,wm=.32); DES[X]=dict(base=base2(X,1.0),low=low2(X),top=top,over=over,mat=v)
(adb if DECK=='B' else adc)()
# ================ ir: Italian Renaissance (Fig. 101, photograph of C-76). Figured satinwood, flutes and dentils round every panel, white coffers
def ir():
    X='ir'; w,v,t,o=WM[X]; seg=[(0,0,.014,.034,None),(.014,.034,.034,.034,None),(.034,.034,.034,.028,None),(.034,.028,.150,.028,'flute'),(.150,.028,.150,.036,None),(.150,.036,.180,.036,'bead'),(.180,.036,.200,.010,None),(.200,.010,.250,.010,'dent'),(.250,.010,.258,.003,None)]
    def line(F,p,q): skirt(v,F,p,q,.56,.055); run(v,F,p,q,[(0,1.94),(.030,1.96),(.030,1.99)]); run(t,F,p,q,[(.030,1.99),(.030,2.08)],'dent'); run(v,F,p,q,[(.030,2.08),(.050,2.10),(.070,2.15),(.070,2.19),(0,2.21)]); run(v,F,p,q,[(0,6.86),(.024,6.87),(.034,6.90)]); run(t,F,p,q,[(.034,6.90),(.034,6.95)],'bead'); run(v,F,p,q,[(.034,6.95),(0,6.97)])
    def tall(F,k,u0,u1,sm): mould(F,R(u0,u1,2.36,6.74),seg,t,v); u1-u0>.7 and field(X,F,R(u0+.258,u1-.258,2.618,6.482),.003,o=(u0*.37,.1))
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.70,1.84),[(0,0,.012,.022,None),(.012,.022,.040,.022,None),(.040,.022,.066,.012,'bead'),(.066,.012,.078,.003,None)],t,v); u1-u0>.4 and field(X,F,R(u0+.078,u1-.078,.778,1.762),.003,o=(u0*.21,.4))
    def up(F,u): run_=[(.10,0),(.10,.030),(.075,.030),(.060,.014),(-.060,.014),(-.075,.030),(-.10,.030),(-.10,0)]; upr(v,F,u,run_,2.24,6.84); orn_(o,F,u,6.05,'hk',h=1.30,d=.018)
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.03,.046,None),(.03,.046,.15,.046,'flute'),(.15,.046,.18,.056,'bead'),(.18,.056,.27,.074,None),(.27,.074,.30,.074,None),(.30,.074,.31,0,None)]); c=(h[0]+h[1])/2; w_=min(l,r,.30); rect(v,F,h[0]-w_,h[1]+w_,h[3]+.30,7.02,.030); orn_(o,F,c,(h[3]+.30+7.02)/2,'lfr',1.9,h=.30,d=.034)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.034,None),(0,.034,.03,.038,None),(.03,.038,.06,.038,'bead'),(.06,.038,.15,.046,None),(.15,.046,.17,0,None)],True)
    def rows(H): z=lambda q:7.0+(q-7.)*(H-7.)/1.72; return [(v,[(0,7.03),(.03,7.04),(.03,7.08),(.012,7.10)],None),(v,[(.012,z(7.56)),(.04,z(7.58)),(.06,z(7.62)),(.09,z(7.63))],None),(t,[(.09,z(7.63)),(.09,z(7.76))],'dent'),(v,[(.09,z(7.76)),(.15,z(7.78)),(.19,z(7.84))],None),(t,[(.19,z(7.84)),(.26,z(7.96))],'egg'),(v,[(.26,z(7.96)),(.30,z(7.98)),(.33,z(8.06)),(.42,z(8.16)),(.50,z(8.19)),(.50,z(8.24))],None),('p1_whitev',[(.50,z(8.24)),(.52,z(8.25)),(.52,H+.002)],None)]
    tp=top2(rows)
    def top(F,a,b,H,sm,k0,k1,hs):
        tp(F,a,b,H,sm,k0,k1,hs); z=lambda q:7.0+(q-7.)*(H-7.)/1.72; L=b-a; n=max(1,round(L/2.3))
        for i in range(n):      # carved strips between small blocks
            u0,u1=a+L*i/n,a+L*(i+1)/n; c=(u0+u1)/2; w_=min(1.42,u1-u0-.55); w_>.5 and orn_(o,F,c,z(7.33),'band' if i%2 else 'strip',w_,h=.26,d=.020)
            if i: q=[(.15,.012),(.13,.060),(-.13,.060),(-.15,.012)]; upr(v,F,u0,q,7.10,z(7.56),False); orn_(o,F,u0,z(7.33),'pat',.22,h=.30,d=.066)
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.48,2.5,.34,.36,[(0,1.,0,.80,None),(0,.80,.03,.74,None),(.03,.74,.05,.70,None),(.05,.70,.05,.30,None),(.05,.30,.10,.16,None),(.10,.16,.12,0,None)],*WC,edge=.30)
    CF[X]=dict(n=1.6,g=.42,w=3.0,mg=.14,cas=.34,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.45,wm=.34); DES[X]=dict(base=base2(X,1.0),low=low2(X),top=top,over=over,mat=v)
ir()
# ================ l6s: Louis XVI sitting room (Fig. 95). White and gilt, panels with stepped corners, slim reeded columns wound with ribbon, a wave in the frieze, coffers with two rows of leaves
def colon(F,u,z0,z1,v,g,r=.062):
    """slim half column of reeds wound with a ribbon, a leaf capital under the cornice"""
    n=7; T=np.linspace(0,pi,2*n+1); f=lambda q,i:r*(1.12 if i%2 else .84); grid(v,[[F(u-f(q,i)*cos(q),z,.004+f(q,i)*sin(q)) for z in(z0+.16,z1-.26)] for i,q in enumerate(T)],[[(i*.02,z/2) for z in(z0+.16,z1-.26)] for i in range(len(T))]); slab(v,F,u-.10,u+.10,z0,z0+.09,0,.11); [disc_(v,F,u,z,q) for z,q in((z0+.09,.092),(z1-.27,.086))]
    k=max(1,round((z1-z0-.6)/1.05)); R_=r*1.15; w_=.0115   # thin ribbons that cross far apart, as on the bundles of reeds of the time
    for i in range(k):
        for s in(-1,1):
            zc=z0+.34+(z1-z0-.70)*(i+.5)/k; P=[(q,zc+s*(-.46+.92*q/pi)*(z1-z0-.70)/k/1.05) for q in np.linspace(.10,pi-.10,6)]
            for (a_,z_),(b_,y_) in zip(P,P[1:]): quad(g,[F(u-R_*cos(a_),z_-w_,.004+R_*sin(a_)),F(u-R_*cos(b_),y_-w_,.004+R_*sin(b_)),F(u-R_*cos(b_),y_+w_,.004+R_*sin(b_)),F(u-R_*cos(a_),z_+w_,.004+R_*sin(a_))],[(0,0),(.1,0),(.1,.03),(0,.03)])
    Q=[(.066,z1-.26),(.080,z1-.16),(.125,z1-.05),(.150,z1-.03),(.150,z1)]; grid(v,[[F(u-a*cos(q),z,.004+a*sin(q)*.9) for a,z in Q] for q in np.linspace(0,pi,9)],[[(i*.02,z/2) for a,z in Q] for i in range(9)]); orn_('p2_orn_g',F,u,z1-.13,'tip',.24,h=.26,d=.135)
def disc_(m,F,u,z,r,h=.05): grid(m,[[F(u-a*cos(q),z+b,.004+a*sin(q)) for a,b in((r*.8,0),(r,.012),(r,h-.012),(r*.8,h))] for q in np.linspace(0,pi,8)],[[(0,0),(0,.02),(0,.04),(0,.05)]]*8)
def step_(X,F,u0,u1,z0,z1,row='bead',s=.27,inn=.0,ros=.19):
    """panel with stepped corners and a rosette in each of them"""
    w,v,t,o=WM[X]; k=min(s,(u1-u0)*.22); mould(F,stepped(u0,u1,z0,z1,s),[(0,0,.010,.022,None),(.010,.022,.030,.026,None),(.030,.026,.060,.026,row),(.060,.026,.074,.010,None),(.074,.010,.082,.0,None)],t,v); [orn_(o,F,x,z,'boss',min(ros,k*.80),d=.012) for x in(u0+k*.42,u1-k*.42) for z in(z0+k*.42,z1-k*.42)]; [mould(F,R(x-k*.5,x+k*.5,z-k*.5,z+k*.5),[(0,0,.004,.012,None),(.004,.012,.012,.012,None),(.012,.012,.016,0,None)],t,v) for x in(u0+k*.42,u1-k*.42) for z in(z0+k*.42,z1-k*.42)] if u1-u0>1.3 else 0
def l6s():
    X='l6s'; w,v,t,o=WM[X]
    def line(F,p,q): skirt(v,F,p,q,.60); run(v,F,p,q,[(0,2.34),(.030,2.36),(.034,2.39)]); run(t,F,p,q,[(.034,2.39),(.034,2.43)],'bead'); run(v,F,p,q,[(.034,2.43),(.052,2.46),(.066,2.49),(.066,2.525),(0,2.54)])
    def tall(F,k,u0,u1,sm): step_(X,F,u0,u1,2.70,6.92) if u1-u0>1. else mould(F,R(u0,u1,2.70,6.92),SG(X,'bead'),t,v)
    def dado(F,k,u0,u1): mould(F,R(u0-.08,u1+.08,.76,2.18),[(0,0,.010,.022,None),(.010,.022,.028,.024,None),(.028,.024,.040,.010,None),(.040,.010,.044,0,None),(.10,0,.105,.010,None),(.105,.010,.120,.010,None),(.120,.010,.125,0,None)],t,v)
    def up(F,u): colon(F,u,2.54,7.12,v,'p2_gilt')
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.03,.044,None),(.03,.044,.060,.044,'bead'),(.060,.044,.14,.050,None),(.14,.050,.23,.074,'leaf'),(.23,.074,.27,.074,None),(.27,.074,.28,0,None)]); c=(h[0]+h[1])/2; w_=min(l,r,.26); z0=h[3]+.34; mould(F,R(h[0]-w_+.06,h[1]+w_-.06,z0,7.08),[(0,0,.008,.018,None),(.008,.018,.034,.018,'bead'),(.034,.018,.044,0,None)],t,v); orn_(o,F,c,(z0+7.08)/2,'ribb',1.25,h=.27,d=.014)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.034,None),(0,.034,.04,.040,None),(.04,.040,.070,.040,'bead'),(.070,.040,.16,.048,None),(.16,.048,.18,0,None)],True)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.12),(.026,7.13),(.034,7.155)],None),(t,[(.034,7.155),(.034,7.195)],'bead'),(v,[(.034,7.195),(.012,7.21)],None),(WC[0],[(.012,z(7.30)),(.026,z(7.60))],'guil'),(v,[(.026,z(7.60)),(.05,z(7.61)),(.06,z(7.66)),(.10,z(7.70))],None),(t,[(.10,z(7.70)),(.10,z(7.745))],'bead'),(v,[(.10,z(7.745)),(.14,z(7.79)),(.16,z(7.85))],None),(WC[0],[(.16,z(7.85)),(.25,z(7.98))],'leaf'),(v,[(.25,z(7.98)),(.28,z(8.0)),(.28,z(8.07)),(.33,z(8.18)),(.43,z(8.28)),(.52,z(8.30)),(.52,H+.002)],None)]
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.50,2.55,.40,.38,[(0,1.,0,.86,None),(0,.86,.015,.82,None),(.015,.82,.115,.56,'leaf'),(.115,.56,.135,.52,None),(.135,.52,.20,.46,None),(.20,.46,.31,.20,'leaf'),(.31,.20,.33,.14,None),(.33,.14,.34,0,None)],*WC,knot='pat',kw=.30,o='p2_orn_w',edge=.30)
    CF[X]=dict(n=1.6,g=.46,w=3.6,mg=.16,cas=.30,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.55,wm=.36,fw=2.45); DES[X]=dict(base=base2(X,.85),low=low2(X),top=top2(rows),over=over,mat=v)
l6s()
# ================ ep: Empire (Fig. 97). White; tall panels of thin gilt double lines; a dentil cornice on two consoles over the door; coffers with dentils
def ep():
    X='ep'; w,v,t,o=WM[X]; g='p2_gilt'
    def dash(F,P,gap=.16):      # thin gilt line, broken at the middle of each long side by a small flower, as drawn in the figure
        ring(g,F,P,[(0,.002),(.004,.010),(.020,.010),(.024,.002)])
    def line(F,p,q): skirt(v,F,p,q,.60); run(v,F,p,q,[(0,2.10),(.022,2.12),(.028,2.15)]); run(WC[0],F,p,q,[(.028,2.15),(.050,2.23)],'leaf'); run(v,F,p,q,[(.050,2.23),(.062,2.25),(.062,2.285),(0,2.30)])
    def tall(F,k,u0,u1,sm):
        mould(F,R(u0,u1,2.46,6.92),[(0,0,.008,.022,None),(.008,.022,.040,.022,None),(.040,.022,.048,0,None)],t,v); dash(F,R(u0+.075,u1-.075,2.535,6.845))
        if u1-u0>1.: dash(F,R(u0+.22,u1-.22,2.68,6.70)); [orn_(o,F,x,4.69,'boss',.10,d=.016) for x in(u0+.232,u1-.232)]; orn_(o,F,(u0+u1)/2,6.69,'pat',.15,h=.15,d=.016); orn_(o,F,(u0+u1)/2,2.69,'pat',.15,h=.15,d=.016)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.76,1.98),[(0,0,.008,.018,None),(.008,.018,.032,.018,None),(.032,.018,.040,0,None)],t,v); u1-u0>.7 and ring(g,F,R(u0+.10,u1-.10,.86,1.88),[(0,.002),(.004,.008),(.014,.008),(.018,.002)])
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.02,.044,None),(.02,.044,.050,.044,'bead'),(.050,.044,.16,.044,None),(.16,.044,.19,.044,'bead'),(.19,.044,.22,0,None)]); c=(h[0]+h[1])/2; w_=min(l,r,.44); z=7.02; a_,b_=h[0]-w_,h[1]+w_; ent(X,F,a_,b_,z,.27,.32,t=WC[0]); [console(v,F,u,z,.98,.19,.25,o) for u in(a_+.12,b_-.12)]; orn_(o,F,c,(h[3]+.22+z)/2,'band',1.72,h=.24,d=.016)
    def win(F,h,l,r):
        archi(X,F,h,[(0,-.05,0,.030,None),(0,.030,.03,.036,None),(.03,.036,.055,.036,'bead'),(.055,.036,.14,.040,None),(.14,.040,.16,0,None)],True)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.06),(.020,7.07),(.026,7.10)],None),(t,[(.026,7.10),(.026,7.135)],'bead'),(v,[(.026,7.135),(0,7.15)],None),(v,[(0,z(7.62)),(.028,z(7.64)),(.032,z(7.67))],None),(WC[0],[(.032,z(7.67)),(.090,z(7.77))],'leaf'),(v,[(.090,z(7.77)),(.11,z(7.79)),(.11,z(7.86)),(.18,z(7.98)),(.30,z(8.08)),(.38,z(8.10)),(.38,z(8.16)),(.44,z(8.16)),(.44,H+.002)],None)]
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.42,2.4,.42,.46,[(0,1.,0,.66,None),(0,.66,.035,.60,None),(.035,.60,.035,.34,'dent'),(.035,.34,.075,.30,None),(.075,.30,.26,.30,None),(.26,.30,.28,.20,None),(.28,.20,.28,.10,None),(.28,.10,.44,.10,None),(.44,.10,.46,0,None)],*WC,edge=.30)
    CF[X]=dict(n=1.55,g=.34,w=2.35,mg=.16,cas=.46,line=line,tall=tall,dado=dado,up=None,case=case,win=win,zw=5.35,zb=5.0,wm=.34,mn=2.0); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top2(rows),over=over,mat=v)
ep()
# ================ epm: Empire with mahogany beds (Belfast H1590, H1592). White; broad panels with a small carved gable, narrow ones beside them
def epm():
    X='epm'; w,v,t,o=WM[X]; W_='p2_orn_g'; gt='p2_gilt_t'; seg=[(0,0,.010,.024,None),(.010,.024,.032,.026,None),(.032,.026,.058,.026,'bead'),(.058,.026,.070,.008,None),(.070,.008,.078,0,None)]
    def line(F,p,q): skirt(v,F,p,q,.60); run(v,F,p,q,[(0,2.08),(.024,2.10),(.034,2.13)]); run(gt,F,p,q,[(.034,2.13),(.034,2.17)],'bead'); run(v,F,p,q,[(.034,2.17),(.056,2.20),(.056,2.235),(0,2.25)]); run(v,F,p,q,[(0,6.94),(.022,6.95),(.022,6.985),(0,6.995)])
    def tall(F,k,u0,u1,sm):
        L=u1-u0>1.9; mould(F,R(u0,u1,2.42,6.36 if L else 6.80),seg,gt,v)
        if L: c=(u0+u1)/2; orn_(W_,F,c,6.595,'ped',1.55,h=.46,d=.016); mould(F,[(c-(u1-u0)/2-.03,6.385),(c+(u1-u0)/2+.03,6.385)],[(0,0,.004,.030,None),(.004,.030,.030,.036,None),(.030,.036,.040,0,None)],gt,'p2_gilt',closed=False); [orn_(W_,F,c+s*(u1-u0)/2-s*.12,6.475,'tip',.20,h=.24,d=.016) for s in(-1,1)]
        u1-u0>1. and mould(F,R(u0+.17,u1-.17,2.59,(6.36 if L else 6.80)-.17),[(0,0,.005,.010,None),(.005,.010,.016,.010,None),(.016,.010,.021,0,None)],t,v)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.76,1.96),[(0,0,.008,.018,None),(.008,.018,.034,.020,None),(.034,.020,.046,0,None)],t,v)
    def up(F,u): pass
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.03,.044,None),(.03,.044,.060,.044,'bead'),(.060,.044,.15,.050,None),(.15,.050,.22,.070,None),(.22,.070,.25,.070,None),(.25,.070,.26,0,None)]); c=(h[0]+h[1])/2; z=(h[3]+.26+7.0)/2+.03; ring('p2_gilt',F,[(c+.135*cos(q),z+.135*sin(q)) for q in np.arange(20)*pi/10],[(0,.004),(.010,.022),(.030,.022),(.040,.004)]); [orn_(o,(lambda u,v_,d,s=s:F(c+s*(.16+.42-v_),z+s*u,d)),0,0,'hk',.20,h=.84,d=.014) for s in(-1,1)]
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.030,None),(0,.030,.04,.036,None),(.04,.036,.070,.036,'bead'),(.070,.036,.12,.030,None),(.12,.030,.14,0,None)],True); h[2]>3.2 and mould(F,R(h[0]-.10,h[1]+.10,2.42,h[2]-.22),[(0,0,.008,.016,None),(.008,.016,.024,.016,None),(.024,.016,.032,0,None)],t,v)
    def rows(H): z=lambda q:7.0+(q-7.)*(H-7.)/1.72; return [(v,[(0,z(7.52)),(.028,z(7.53)),(.045,z(7.57)),(.075,z(7.58))],None),('p2_gilt_t',[(.075,z(7.58)),(.075,z(7.62))],'bead'),(v,[(.075,z(7.62)),(.10,z(7.65)),(.11,z(7.70))],None),(t,[(.11,z(7.70)),(.11,z(7.82))],'dent'),(v,[(.11,z(7.82)),(.18,z(7.84)),(.22,z(7.92)),(.22,z(7.98)),(.30,z(8.10)),(.42,z(8.18)),(.46,z(8.18)),(.46,H+.002)],None)]
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.44,1.95,.30,.24,[(0,1.,0,.60,None),(0,.60,.03,.50,None),(.03,.50,.05,.20,None),(.05,.20,.09,.14,None),(.09,.14,.10,0,None)],*WC,edge=.26)
    CF[X]=dict(n=1.45,g=.30,w=3.3,mg=.16,cas=.30,line=line,tall=tall,dado=dado,up=None,case=case,win=win,zw=5.35,zb=5.0,wm=.32); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top2(rows),over=over,mat=v)
epm()
# ================ ge: Georgian. On B Deck white with carved egg mouldings (Fig. 98), on C Deck dark veneer in quarters under carved consoles (Fig. 103); both ceilings with a great oval
def ge_over(x0,x1,y0,y1,H,sm):
    C=lambda u,v,d:(v,u,H-d)
    if sm: return LOB(x0,x1,y0,y1,H,*WC)
    D=.62; a,b,c,e=y0+D,y1-D,x0+D,x1-D; cu,cv=(a+b)/2,(c+e)/2; W,L=(b-a)/2,(e-c)/2; mould(C,R(a+.16,b-.16,c+.16,e-.16),LEAFB,*WC); ru,rv=W-.62,L-.62; r=min(1.02,.34*min(W,L)+.12)
    if L>W: rv=min(rv,W*1.28); ru=ru-.10
    else: ru=min(ru,L*1.28); rv=rv-.10
    mould(C,ell(cu,cv,ru,rv,52),LEAFB,*WC); mould(C,ell(cu,cv,ru-.36,rv-.36,48),[(0,0,.006,.014,None),(.006,.014,.030,.014,'bead'),(.030,.014,.036,0,None)],*WC); K=(W-.36-r,L-.36-r)
    for su in(-1,1):
        for sv in(-1,1):
            pu,pv=cu+su*K[0],cv+sv*K[1]
            if math.hypot((pu-cu)/(ru+r+.10),(pv-cv)/(rv+r+.10))<1.: q=1.; pu=cu+su*(W-.36-r*.62); pv=cv+sv*(L-.36-r*.62); rr=r*.62
            else: rr=r
            mould(C,ell(pu,pv,rr,rr,28),[(0,0,.010,.022,None),(.010,.022,.028,.030,None),(.028,.030,.110,.020,'leaf'),(.110,.020,.122,0,None)],*WC); orn_('p2_orn_w',C,pu,pv,'pat',rr*.95,h=rr*.95,d=.016)
    for s in(-1,1):      # sprays in the free fields at the long ends
        if L-rv>1.0: orn_('p2_orn_w',C,cu,cv+s*(rv+(L-rv)/2-.05),'spray',1.35,d=.012,flipu=s<0)
        if W-ru>1.0: G=lambda u,v,d,s=s:C(cu+s*(ru+(W-ru)/2-.05)+v,cv-u,d); orn_('p2_orn_w',G,0,0,'spray',1.35,d=.012,flipu=s<0)
def geb():
    X='ge'; w,v,t,o=WM[X]; seg=[(0,0,.014,.034,None),(.014,.034,.034,.040,None),(.034,.040,.130,.026,'egg'),(.130,.026,.146,.030,None),(.146,.030,.158,.004,None)]
    def line(F,p,q): skirt(v,F,p,q,.62,.055); run(v,F,p,q,[(0,2.16),(.030,2.18),(.034,2.21)]); run(t,F,p,q,[(.034,2.21),(.060,2.30)],'leaf'); run(v,F,p,q,[(.060,2.30),(.074,2.32),(.074,2.36),(0,2.375)])
    def tall(F,k,u0,u1,sm):
        c=(u0+u1)/2
        if u1-u0>1.9: mould(F,R(u0,u1,2.54,6.62),seg,t,v); mould(F,R(u0+.26,u1-.26,2.80,6.36),[(0,0,.006,.012,None),(.006,.012,.020,.012,None),(.020,.012,.026,0,None)],t,v); orn_(o,F,c,6.86,'flow',1.55,h=.50,d=.034)
        else: P=curved(u0,u1,2.54,6.72,.40) if u1-u0>.8 else R(u0,u1,2.54,6.62); mould(F,P,[(0,0,.012,.026,None),(.012,.026,.040,.030,None),(.040,.030,.072,.014,'bead'),(.072,.014,.082,0,None)],t,v); u1-u0>.8 and (orn_(o,F,c,6.56,'shell',.40,d=.030),orn_(o,F,c,5.55,'hk',h=1.15,d=.012))
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.78,2.02),[(0,0,.010,.024,None),(.010,.024,.032,.028,None),(.032,.028,.080,.014,'egg'),(.080,.014,.090,0,None)],t,v)
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.036,None),(-.04,.036,.03,.048,None),(.03,.048,.13,.060,'egg'),(.13,.060,.24,.060,None),(.24,.060,.28,.076,None),(.28,.076,.30,.076,None),(.30,.076,.31,0,None)]); c=(h[0]+h[1])/2; orn_(o,F,c,(h[3]+.30+7.10)/2,'flow',1.30,h=.40,d=.030)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.034,None),(0,.034,.03,.040,None),(.03,.040,.11,.046,'egg'),(.11,.046,.16,.046,None),(.16,.046,.18,0,None)],True); h[2]>3.2 and mould(F,R(h[0]-.12,h[1]+.12,2.54,h[2]-.24),[(0,0,.010,.022,None),(.010,.022,.034,.024,None),(.034,.024,.046,0,None)],t,v)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.12),(.024,7.13),(.030,7.16)],None),(t,[(.030,7.16),(.030,7.20)],'bead'),(v,[(.030,7.20),(0,7.22)],None),(v,[(0,z(7.48)),(.03,z(7.50)),(.05,z(7.54))],None),(t,[(.05,z(7.54)),(.12,z(7.66))],'egg'),(v,[(.12,z(7.66)),(.15,z(7.68)),(.15,z(7.72))],None),(t,[(.15,z(7.72)),(.15,z(7.85))],'dent'),(v,[(.15,z(7.85)),(.22,z(7.87)),(.24,z(7.92)),(.24,z(8.0)),(.30,z(8.12)),(.42,z(8.22)),(.52,z(8.25))],None),(t,[(.52,z(8.25)),(.60,z(8.36))],'leaf'),(v,[(.60,z(8.36)),(.62,z(8.38)),(.62,H+.002)],None)]
    CF[X]=dict(n=1.45,g=.34,w=3.7,mg=.16,cas=.34,line=line,tall=tall,dado=dado,up=None,case=case,win=win,zw=5.35,zb=5.0,wm=.36); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top2(rows),over=ge_over,mat=v)
def gec():
    X='ge'; w,v,t,o=WM[X]; seg=[(0,0,.014,.032,None),(.014,.032,.036,.036,None),(.036,.036,.066,.036,'bead'),(.066,.036,.090,.012,None),(.090,.012,.100,.004,None)]
    def line(F,p,q): skirt(v,F,p,q,.60,.055); run(v,F,p,q,[(0,2.14),(.030,2.16),(.034,2.19)]); run(t,F,p,q,[(.034,2.19),(.056,2.27)],'leaf'); run(v,F,p,q,[(.056,2.27),(.074,2.29),(.074,2.33),(0,2.35)]); run(v,F,p,q,[(0,6.92),(.026,6.93),(.030,6.96)]); run(t,F,p,q,[(.030,6.96),(.030,7.0)],'bead'); run(v,F,p,q,[(.030,7.0),(0,7.02)])
    def tall(F,k,u0,u1,sm): mould(F,R(u0,u1,2.50,6.78),seg,t,v); u1-u0>.5 and quarter(v,F,R(u0+.10,u1-.10,2.60,6.68),.004)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.76,2.0),seg,t,v); u1-u0>.5 and quarter(v,F,R(u0+.10,u1-.10,.86,1.90),.004)
    def case(F,h,l,r,sm):
        archi(X,F,h,[(-.04,0,-.04,.036,None),(-.04,.036,.03,.048,None),(.03,.048,.065,.048,'bead'),(.065,.048,.17,.052,None),(.17,.052,.25,.078,'leaf'),(.25,.078,.29,.078,None),(.29,.078,.30,0,None)]); c=(h[0]+h[1])/2; w_=min(l,r,.28); rect(v,F,h[0]-w_,h[1]+w_,h[3]+.29,7.04,.022); orn_(o,F,c,(h[3]+.29+7.04)/2,'swag',1.2,h=.34,d=.030)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.032,None),(0,.032,.04,.038,None),(.04,.038,.070,.038,'bead'),(.070,.038,.15,.046,None),(.15,.046,.17,0,None)],True); h[2]>3.2 and (mould(F,R(h[0]-.12,h[1]+.12,2.50,h[2]-.24),seg,t,v),quarter(v,F,R(h[0]-.02,h[1]+.02,2.60,h[2]-.34),.004))
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.12),(.024,7.13),(.030,7.16)],None),(t,[(.030,7.16),(.030,7.20)],'bead'),(v,[(.030,7.20),(0,7.22)],None),(v,[(0,z(7.66)),(.04,z(7.68)),(.05,z(7.72)),(.10,z(7.74))],None),(t,[(.10,z(7.74)),(.10,z(7.86))],'dent'),(v,[(.10,z(7.86)),(.18,z(7.88)),(.22,z(7.94)),(.30,z(7.95)),(.30,z(8.04)),(.36,z(8.14)),(.46,z(8.20)),(.50,z(8.20)),(.50,z(8.26))],None),('p1_whitev',[(.50,z(8.26)),(.54,z(8.27)),(.60,z(8.36)),(.62,z(8.38)),(.62,H+.002)],None)]
    tp=top2(rows)
    def top(F,a,b,H,sm,k0,k1,hs):
        tp(F,a,b,H,sm,k0,k1,hs); z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; L=b-a; n=max(1,round(L/1.75))
        if sm: return
        for i in range(n):      # consoles in the frieze, between them carved scrolls
            u=a+L*(i+.5)/n; console(v,F,u,z(7.94),.62,.17,.30,o); i<n-1 and orn_(o,F,u+L/n/2,z(7.44),'strip',1.15,h=.26,d=.012)
    CF[X]=dict(n=1.45,g=.32,w=2.9,mg=.16,cas=.34,line=line,tall=tall,dado=dado,up=None,case=case,win=win,zw=5.35,zb=5.0,wm=.36); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top,over=ge_over,mat=v)
(geb if GEB else gec)()
# ================ l4: Louis XIV (Fig. 96, Belfast H1605 and H1606). Light carved oak: arched panels with a sun mask, narrow ones with an oval, pilasters with drops that end in consoles, a bold cornice of leaves
def l4():
    X='l4'; w,v,t,o=WM[X]; seg=[(0,0,.014,.034,None),(.014,.034,.034,.038,None),(.034,.038,.100,.024,'leaf'),(.100,.024,.114,.028,None),(.114,.028,.126,.004,None)]
    def line(F,p,q): skirt(v,F,p,q,.62,.055); run(v,F,p,q,[(0,2.16),(.032,2.18),(.036,2.21)]); run(t,F,p,q,[(.036,2.21),(.066,2.31)],'egg'); run(v,F,p,q,[(.066,2.31),(.080,2.33),(.080,2.375),(0,2.39)])
    def tall(F,k,u0,u1,sm):
        c=(u0+u1)/2
        if u1-u0>1.7: P=arched(u0,u1,2.56,6.86,.50,13); mould(F,P,seg,t,v); k!='f' and orn_(o,F,c,6.62,'mask',.50,d=.046); [orn_(o,F,c+s*.62,6.52,'scr',.62,d=.024,flipu=s<0) for s in(-1,1)] if u1-u0>2.4 and k!='f' else 0; [orn_(o,F,x,6.45,'shell',.24,d=.030) for x in(u0+.16,u1-.16)]; field(X,F,R(u0+.13,u1-.13,2.70,6.18),.003); [orn_(o,F,x,2.80,'leafc',.34,d=.012,flipu=x>c) for x in(u0+.34,u1-.34)]
        else: mould(F,R(u0,u1,2.56,6.80),[(0,0,.012,.028,None),(.012,.028,.030,.032,None),(.030,.032,.066,.016,'bead'),(.066,.016,.076,.004,None)],t,v); u1-u0>.7 and (orn_(o,F,c,5.75,'med',.46,d=.018),orn_(o,F,c,4.75,'hk',h=.95,d=.012),orn_(o,F,c,6.48,'pat',.26,d=.012),orn_(o,F,c,2.95,'anth',.36,d=.012))
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.80,2.02),[(0,0,.012,.028,None),(.012,.028,.034,.030,None),(.034,.030,.064,.014,'bead'),(.064,.014,.076,.004,None)],t,v); u1-u0>1.8 and orn_(o,F,(u0+u1)/2,1.41,'cart',.52,d=.014)
    def up(F,u): mould(F,R(u-.24,u+.24,2.42,7.04),[(0,0,.008,.046,None),(.008,.046,.048,.050,None),(.048,.050,.062,.026,None)],t,v); rect(v,F,u-.18,u+.18,2.48,6.98,.026,turn=True); orn_(o,F,u,5.90,'pend',.30,h=1.30,d=.032); orn_(o,F,u,3.10,'anth',.30,d=.032); slab(v,F,u-.27,u+.27,2.42,2.56,0,.070)
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.036,None),(-.04,.036,.03,.050,None),(.03,.050,.13,.064,'leaf'),(.13,.064,.22,.064,None),(.22,.064,.27,.082,None),(.27,.082,.31,.082,None),(.31,.082,.32,0,None)]); c=(h[0]+h[1])/2; orn_(o,F,c,(h[3]+.32+7.12)/2+.02,'mask',.36,d=.050); [orn_(o,F,c+s*.72,(h[3]+.32+7.12)/2,'lfr',1.05,h=.30,d=.026,flipu=s<0) for s in(-1,1)]
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.036,None),(0,.036,.03,.042,None),(.03,.042,.10,.050,'leaf'),(.10,.050,.17,.050,None),(.17,.050,.19,0,None)],True); h[2]>3.2 and (mould(F,R(h[0]-.12,h[1]+.12,2.56,h[2]-.26),SG(X,'bead'),t,v),orn_(o,F,(h[0]+h[1])/2,(2.56+h[2]-.26)/2,'cart',.70,d=.014))
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.10),(.030,7.11),(.036,7.15)],None),(t,[(.036,7.15),(.036,7.19)],'bead'),(v,[(.036,7.19),(.012,7.21)],None),(v,[(.012,z(7.62)),(.05,z(7.64)),(.07,z(7.70))],None),(t,[(.07,z(7.70)),(.13,z(7.80))],'egg'),(v,[(.13,z(7.80)),(.16,z(7.82)),(.16,z(7.86))],None),(t,[(.16,z(7.86)),(.42,z(8.14))],'leaf'),(v,[(.42,z(8.14)),(.46,z(8.16)),(.46,z(8.22)),(.54,z(8.30))],None),('p1_whitev',[(.54,z(8.30)),(.60,z(8.31)),(.60,H+.002)],None)]
    tp=top2(rows)
    def top(F,a,b,H,sm,k0,k1,hs):
        tp(F,a,b,H,sm,k0,k1,hs); z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; L=b-a; n=max(1,round(L/2.1))
        if sm: return
        for i in range(n): u=a+L*(i+.5)/n; console(v,F,u,z(7.82),.50,.24,.17,o); i<n-1 and orn_(o,F,u+L/n/2,z(7.42),'lfr',1.42,h=.30,d=.022,flipu=i%2>0)
    def over(x0,x1,y0,y1,H,sm):      # white, a broad moulded border with ovals, a raised field with a rose in the middle
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        C=lambda u,v_,d:(v_,u,H-d); D=.60; a,b,c,e=y0+D,y1-D,x0+D,x1-D
        mould(C,R(a+.10,b-.10,c+.10,e-.10),[(0,0,.02,.05,None),(.02,.05,.07,.06,None),(.07,.06,.19,.04,'leaf'),(.19,.04,.21,0,None)],*WC); mould(C,R(a+1.12,b-1.12,c+1.12,e-1.12),[(0,0,.02,.06,None),(.02,.06,.08,.07,None),(.08,.07,.20,.05,'egg'),(.20,.05,.24,.05,'bead'),(.24,.05,.26,0,None)],*WC)
        for L,G in along(C,a+.70,b-.70,c+.70,e-.70):      # ovals in the border
            n=max(1,round(L/2.3))
            for i in range(n+1):
                if i==n: continue
                u=L*(i+.5)/n; mould(lambda p,q,d,G=G:G(p,q,d),ell(u,.0,.62,.235,22),[(0,0,.008,.020,None),(.008,.020,.030,.022,None),(.030,.022,.055,.010,'bead'),(.055,.010,.062,0,None)],*WC); orn_('p2_orn_w',norm(lambda p,q,d,G=G:G(p,q,d),L,[])[0],u,0,'strip',.86,h=.20,d=.010)
        cu,cv=(a+b)/2,(c+e)/2; mould(C,ell(cu,cv,1.02,1.02,32),LEAFB,*WC); [orn_('p2_orn_w',C,cu+su*((b-a)/2-1.95),cv+sv*((e-c)/2-1.95),'leafc',.62,d=.012,flipu=su<0) for su in(-1,1) for sv in(-1,)]
    CF[X]=dict(n=1.45,g=.74,w=3.1,mg=.16,cas=.36,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.35,zb=5.0,wm=.36,fw=2.45); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top,over=over,mat=v)
l4()
# ================ l5: Louis XV (Figs. 99 and 104). Grey paint, panels with curved heads and feet, sprays of shell work, narrow strips with drops, long beams
def l5():
    X='l5'; w,v,t,o=WM[X]; seg=[(0,0,.012,.026,None),(.012,.026,.034,.032,None),(.034,.032,.052,.024,None),(.052,.024,.070,.006,None),(.070,.006,.078,0,None)]
    def line(F,p,q): skirt(v,F,p,q,.58); run(v,F,p,q,[(0,1.98),(.024,2.0),(.040,2.05),(.058,2.08),(.058,2.12),(0,2.135)])
    def tall(F,k,u0,u1,sm):
        c=(u0+u1)/2; L=u1-u0
        if L>1.7: mould(F,curved(u0,u1,2.30,6.86,.52,True),seg,t,v); orn_(o,F,c,6.70,'roc',min(1.45,L*.52),d=.036); orn_(o,F,c,2.36,'shell',.34,d=.026); [orn_(o,F,x,6.05,'spray',.62,d=.010,flipu=x>c) for x in(u0+.46,u1-.46)] if L>2.6 else 0
        else: mould(F,curved(u0,u1,2.30,6.80,.30,True) if L>.8 else R(u0,u1,2.30,6.70),seg,t,v); L>.7 and (orn_(o,F,c,6.42,'shell',.28,d=.030),orn_(o,F,c,5.25,'pend',.30,h=1.75,d=.012))
    def dado(F,k,u0,u1): L=u1-u0; mould(F,curved(u0,u1,.72,1.86,.20,True) if L>1.2 else R(u0,u1,.72,1.86),[(0,0,.010,.020,None),(.010,.020,.030,.024,None),(.030,.024,.044,0,None)],t,v)
    def up(F,u): mould(F,R(u-.13,u+.13,2.30,6.86),[(0,0,.006,.014,None),(.006,.014,.020,.014,None),(.020,.014,.026,0,None)],t,v); orn_(o,F,u,5.60,'hk',.19,h=1.65,d=.010); orn_(o,F,u,2.75,'tip',.18,d=.010)
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.03,.050,None),(.03,.050,.10,.036,None),(.10,.036,.18,.044,None),(.18,.044,.24,.070,None),(.24,.070,.27,.070,None),(.27,.070,.28,0,None)]); c=(h[0]+h[1])/2; z=(h[3]+.28+7.10)/2; orn_(o,F,c,z+.03,'cart',.40,h=.46,d=.050); [orn_(o,F,c+s*.66,z,'scr',.86,h=.34,d=.024,flipu=s<0) for s in(-1,1)]
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.030,None),(0,.030,.04,.044,None),(.04,.044,.09,.032,None),(.09,.032,.15,.040,None),(.15,.040,.17,0,None)],True); h[2]>3.2 and mould(F,curved(h[0]-.14,h[1]+.14,2.30,h[2]-.24,.24,True),seg,t,v)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.04),(.022,7.05),(.034,7.09),(.022,7.12),(0,7.13)],None),(v,[(0,z(7.36)),(.026,z(7.37)),(.034,z(7.42)),(.05,z(7.43)),(.06,z(7.62)),(.12,z(7.84)),(.24,z(8.04)),(.42,z(8.17)),(.46,z(8.18)),(.46,z(8.22)),(.50,z(8.25)),(.54,z(8.32)),(.54,z(8.36)),(.56,z(8.36)),(.56,H+.002)],None)]
    tp=top2(rows)
    def top(F,a,b,H,sm,k0,k1,hs):      # sprays in the cove
        tp(F,a,b,H,sm,k0,k1,hs); z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60
        if sm: return
        L=b-a; n=max(1,round(L/2.6)); G=lambda u,q,d:F(u,z(7.62)+(z(8.04)-z(7.62))*q,.066+.19*q**1.5+d+.012); [orn_(o,G,a+L*(i+.5)/n,.52,'roc',1.05,h=.96,d=.010) for i in range(n)]
    def over(x0,x1,y0,y1,H,sm):      # three long beams, thin mouldings with shell work in the corners between them
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        C=lambda u,v_,d:(v_,u,H-d); D=.54; a,b,c,e=y0+D,y1-D,x0+D,x1-D; L=e-c>b-a; n=3 if min(b-a,e-c)>7.6 else 2; wb=.46; dp=.26; A,B=((a,b),(c,e)) if L else ((c,e),(a,b)); G=C if L else (lambda u,v_,d:C(v_,u,d)); st=(A[1]-A[0]+wb)/n
        for i in range(n):
            u0=A[0]+st*i; u1=u0+st-wb; Q=curved(u0+.16,u1-.16,B[0]+.20,B[1]-.20,.55,True); Q=Q if L else Q[::-1]; Q=[(p if L else (p[1],p[0])) for p in Q]; mould(C,Q,[(0,0,.010,.020,None),(.010,.020,.034,.024,None),(.034,.024,.050,.008,None),(.050,.008,.056,0,None)],*WC); f=lambda x,y,s:orn_('p2_orn_w',norm(lambda p,q,d:(C((u0+u1)/2+p,y+s*q,d) if L else C(y+s*q,(u0+u1)/2+p,d)),0.,[])[0],0,0,'roc',1.15,d=.022); f(0,B[0]+.42,-1); f(0,B[1]-.42,1)
            if i: x0_=u0-wb; q=[(x0_,B[0]),(u0,B[0]),(u0,B[1]),(x0_,B[1])]; q=q if L else [(p[1],p[0]) for p in q][::-1]; mould(C,q,[(-.0,0,.0,dp*.8,None),(.0,dp*.8,.04,dp,None)],*WC); q2=[(x0_+.04,B[0]+.0,),(u0-.04,B[0]),(u0-.04,B[1]),(x0_+.04,B[1])]; rect('p1_white',C,*((x0_+.04,u0-.04,B[0]-.05,B[1]+.05) if L else (B[0]-.05,B[1]+.05,x0_+.04,u0-.04)),dp)
    CF[X]=dict(n=1.40,g=.54,w=3.1,mg=.16,cas=.32,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.35,zb=5.0,wm=.36); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top,over=over,mat=v)
l5()
# ================ l6o: Louis XVI in oak. No picture of such a room is known; the forms of Fig. 95 in oak, without gilding: a guess
def l6o():
    X='l6o'; w,v,t,o=WM[X]
    def line(F,p,q): skirt(v,F,p,q,.60,.055); run(v,F,p,q,[(0,2.18),(.030,2.20),(.034,2.23)]); run(t,F,p,q,[(.034,2.23),(.034,2.27)],'bead'); run(v,F,p,q,[(.034,2.27),(.052,2.30),(.066,2.33),(.066,2.37),(0,2.385)])
    def tall(F,k,u0,u1,sm): (step_(X,F,u0,u1,2.54,6.86,'bead'),field(X,F,R(u0+.30,u1-.30,2.84,6.56),.003)) if u1-u0>1. else mould(F,R(u0,u1,2.54,6.86),SG(X,'bead'),t,v); u1-u0>2. and orn_(o,F,(u0+u1)/2,6.50,'swag',1.05,d=.010)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.76,2.04),SG(X,'bead'),t,v); u1-u0>.5 and field(X,F,R(u0+.13,u1-.13,.89,1.91),.004)
    def up(F,u): mould(F,R(u-.17,u+.17,2.42,7.02),[(0,0,.008,.030,None),(.008,.030,.034,.034,None),(.034,.034,.034,.018,None)],t,v); [upr(v,F,u+s*.075,reed_(.032,5),2.60,6.55) for s in(-1,0,1)]; orn_(o,F,u,6.76,'pat',.24,d=.036)
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.034,None),(-.04,.034,.03,.046,None),(.03,.046,.065,.046,'bead'),(.065,.046,.16,.050,None),(.16,.050,.24,.076,'leaf'),(.24,.076,.28,.076,None),(.28,.076,.29,0,None)]); c=(h[0]+h[1])/2; orn_(o,F,c,(h[3]+.29+7.08)/2,'swag',1.25,h=.40,d=.014)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.034,None),(0,.034,.04,.040,None),(.04,.040,.070,.040,'bead'),(.070,.040,.16,.048,None),(.16,.048,.18,0,None)],True); h[2]>3.2 and mould(F,R(h[0]-.12,h[1]+.12,2.54,h[2]-.24),SG(X,'bead'),t,v)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.08),(.026,7.09),(.034,7.12)],None),(t,[(.034,7.12),(.034,7.16)],'bead'),(v,[(.034,7.16),(.012,7.18)],None),(t,[(.012,z(7.24)),(.022,z(7.54))],'flute'),(v,[(.022,z(7.54)),(.05,z(7.56)),(.07,z(7.62)),(.10,z(7.63))],None),(t,[(.10,z(7.63)),(.10,z(7.75))],'dent'),(v,[(.10,z(7.75)),(.16,z(7.77)),(.18,z(7.82))],None),(t,[(.18,z(7.82)),(.25,z(7.92))],'leaf'),(v,[(.25,z(7.92)),(.28,z(7.94)),(.28,z(8.02)),(.34,z(8.12)),(.44,z(8.18)),(.48,z(8.18)),(.48,z(8.24))],None),('p1_whitev',[(.48,z(8.24)),(.52,z(8.25)),(.52,H+.002)],None)]
    def over(x0,x1,y0,y1,H,sm):
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        cof(x0,x1,y0,y1,H,.50,3.1,.38,.26,[(0,1.,0,.70,None),(0,.70,.03,.62,None),(.03,.62,.06,.58,'bead'),(.06,.58,.10,.30,None),(.10,.30,.18,.12,'leaf'),(.18,.12,.20,0,None)],*WC,edge=.30)
    CF[X]=dict(n=1.45,g=.54,w=3.1,mg=.16,cas=.32,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.35,zb=5.0,wm=.36); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top2(rows),over=over,mat=v)
l6o()
# ================ re: Regency (Olympic C-55). Polished mahogany, gilt drops at the heads of the panels, gilt edges, a white ceiling in long moulded panels
def re_():
    X='re'; w,v,t,o=WM[X]; seg=[(0,0,.014,.032,None),(.014,.032,.034,.036,None),(.034,.036,.078,.026,'leaf'),(.078,.026,.094,.030,None),(.094,.030,.108,.004,None)]
    def line(F,p,q): skirt(v,F,p,q,.60,.055); run(v,F,p,q,[(0,2.10),(.030,2.12),(.034,2.15)]); run(t,F,p,q,[(.034,2.15),(.034,2.19)],'bead'); run(v,F,p,q,[(.034,2.19),(.056,2.22),(.074,2.25),(.074,2.295),(0,2.31)])
    def tall(F,k,u0,u1,sm):
        c=(u0+u1)/2; L=u1-u0; mould(F,R(u0,u1,2.46,6.88),seg,t,v); L>.5 and field(X,F,R(u0+.108,u1-.108,2.568,6.772),.004,o=(u0*.31,.2))
        if k=='f': return      # the tapestry hangs here
        if L>1.5: orn_(o,F,c,6.02,'pend',.62,h=1.66,d=.030); orn_(o,F,c,6.58,'cart',.36,h=.42,d=.052); [orn_(o,F,c+s*min(.56,L*.24),6.58,'scr',min(.84,L*.36),h=.38,d=.022,flipu=s<0) for s in(-1,1)]; [orn_(o,F,x,2.68,'leafc',.30,d=.014,flipu=x>c) for x in(u0+.27,u1-.27)]
        elif L>.6: orn_(o,F,c,5.70,'pend',.36,h=1.90,d=.016); orn_(o,F,c,2.86,'tip',.22,d=.014)
    def dado(F,k,u0,u1): mould(F,R(u0,u1,.76,1.96),[(0,0,.012,.026,None),(.012,.026,.032,.028,None),(.032,.028,.056,.016,'bead'),(.056,.016,.068,.004,None)],t,v); u1-u0>.4 and field(X,F,R(u0+.068,u1-.068,.828,1.892),.004,o=(u0*.17,.6))
    def up(F,u): mould(F,R(u-.17,u+.17,2.36,6.98),[(0,0,.008,.026,None),(.008,.026,.026,.030,None),(.026,.030,.036,.012,None)],t,v); rect(v,F,u-.134,u+.134,2.396,6.944,.012,turn=True); orn_(o,F,u,6.00,'pend',.25,h=1.60,d=.018); orn_(o,F,u,3.25,'hk',.18,h=1.3,d=.018)
    def case(F,h,l,r,sm): archi(X,F,h,[(-.04,0,-.04,.036,None),(-.04,.036,.03,.050,None),(.03,.050,.075,.050,'leaf'),(.075,.050,.18,.054,None),(.18,.054,.24,.078,None),(.24,.078,.28,.078,None),(.28,.078,.29,0,None)]); c=(h[0]+h[1])/2; orn_(o,F,c,(h[3]+.29+7.08)/2+.01,'roc',1.15,h=.44,d=.030)
    def win(F,h,l,r): archi(X,F,h,[(0,-.05,0,.036,None),(0,.036,.04,.044,None),(.04,.044,.085,.038,'leaf'),(.085,.038,.16,.048,None),(.16,.048,.18,0,None)],True); h[2]>3.2 and mould(F,curved(h[0]-.12,h[1]+.12,2.46,h[2]-.24,.20),SG(X,'bead'),t,v)
    def rows(H): z=lambda q:7.12+(q-7.12)*(H-7.12)/1.60; return [(v,[(0,7.06),(.028,7.07),(.034,7.10)],None),(t,[(.034,7.10),(.034,7.14)],'bead'),(v,[(.034,7.14),(.012,7.16)],None),(v,[(.012,z(7.44)),(.05,z(7.46)),(.07,z(7.50)),(.07,z(7.54))],None),('p2_mh_t',[(.07,z(7.54)),(.24,z(7.80))],'egg'),(v,[(.24,z(7.80)),(.28,z(7.82)),(.28,z(7.86))],None),('p2_mh_t',[(.28,z(7.86)),(.46,z(8.06))],'leaf'),(v,[(.46,z(8.06)),(.50,z(8.08)),(.50,z(8.13))],None),(t,[(.50,z(8.13)),(.53,z(8.18))],'bead'),(v,[(.53,z(8.18)),(.56,z(8.20)),(.56,z(8.24))],None),('p1_whitev',[(.56,z(8.24)),(.60,z(8.25)),(.60,H+.002)],None)]
    def over(x0,x1,y0,y1,H,sm):      # long panels side by side, a ribbon moulding round the middle ones
        if sm: return LOB(x0,x1,y0,y1,H,*WC)
        C=lambda u,v_,d:(v_,u,H-d); D=.60; a,b,c,e=y0+D+.10,y1-D-.10,x0+D+.10,x1-D-.10; L=e-c>b-a; A,B=((a,b),(c,e)) if L else ((c,e),(a,b)); W=A[1]-A[0]; k=[0,.24*W,.76*W,W]; M_=[(0,0,.012,.030,None),(.012,.030,.034,.036,None),(.034,.036,.090,.026,'leaf'),(.090,.026,.104,.030,None),(.104,.030,.116,0,None)]; S_=[(0,0,.010,.020,None),(.010,.020,.030,.022,None),(.030,.022,.040,0,None)]
        for i in range(3):
            u0,u1=A[0]+k[i]+(.10 if i else 0),A[0]+k[i+1]-(.10 if i<2 else 0); q=(u1-u0)*.9
            for v0,v1 in(((B[0],B[1]),) if i==1 else ((B[0],B[0]+1.5),(B[0]+1.72,B[1]-1.72),(B[1]-1.5,B[1]))): f=lambda p,s:R(p[0]+s,p[1]-s,p[2]+s,p[3]-s); P=(u0,u1,v0,v1) if L else (v0,v1,u0,u1); mould(C,f(P,0),M_ if i==1 else S_,*WC); mould(C,f(P,.24 if i==1 else .13),S_,*WC)
    CF[X]=dict(n=1.45,g=.52,w=2.7,mg=.16,cas=.32,line=line,tall=tall,dado=dado,up=up,case=case,win=win,zw=5.35,zb=5.0,wm=.36,fw=2.45); DES[X]=dict(base=base2(X,.95),low=low2(X),top=top2(rows),over=over,mat=v)
re_()
for X_ in('ad','ir','l6s','ep','epm','ge','l4','l5','l6o','re'): make(X_,floor='sf_c_trel' if X_=='l5' and DECK!='B' else f'p2_{X_}_fl',ceil='p1_white',jamb='p2_white_v' if X_=='ad' else WM[X_][1])
# B-51: table, settee and four of the chairs stand where the photograph shows them; the other five chairs stay where the plan has them
if DECK=='B': PLACED[('B','51')]={'tabround_ad':[('tabround_ad',18.75,-37.0,0.,False)],'settee_f':[('settee_ad',31.13,-32.02,90.,True)],'chair_ad@26.15,-29.03':[('chairarm_ad',26.95,-30.35,122.,False)],'chair_ad@19.25,-29.03':[('chairarm_ad',18.95,-30.25,192.,False)],'chair_ad@19.6,-36.75':[('chair_ad',17.75,-39.45,-27.,False)],'chair_ad@23.25,-33.3':[('chair_ad',15.16,-37.8,-90.,False)]}
