"""What the two verandah cafés of A Deck have in common: walls with their trellised cove, arches, small door, way out, ceiling, cane, ivy, bracket lamps, palms. A correction here reaches both rooms.
Drawn on the lines of the port room (x negative). rooms/palmp.py and rooms/palm.py set what differs and run this file; palm.py turns its drawing over to starboard at the end (turn_over).
Set before: UY middles of the four looking glasses on the inner wall, DR small door (y from, y to, width of its comb border), YS lamp bracket between the last glass and the door, NOTCH corner of the cornice round the revolving door or None, HF and SX lamps under the forward cornice and how far all rows stand over, GAP opening in the backing, SEED, LR how much farther to starboard the lamps of the aftermost beam hang, LEAF and DN length of an ivy leaf and leaves to a square foot, PH height of the potted palms, XF x of the short wall in the forward corner, A1 its arch (middle, half width, depth), CWF middle of the forward slanting window from the corner, JX x of the ceiling's joints between its three panels, XK x of the plaits along the beams."""
from kit import *
exec(open('tex_fix_soft.py').read())
import json as _js
pi=math.pi; rs=np.random.default_rng(SEED); smo=lambda q:(lambda q:q*q*(3-2*q))(min(1.,max(0.,q)))
# ---------------- materials
EN=dict(k='enamel'); CB=(.55,.56,.40); MB=(.17,.042,.018); V_=lambda **k:dict(k='varnish',**k)
mat('floor',tex='tf_pfloor.jpg',nrm='tf_pfloor_n.png',rough=.32,ns=.35,lm=True,bakecol=(.26,.215,.17),web=dict(k='glaze')); mat('trel',tex='tf_ptrel.jpg',nrm='tf_ptrel_n.png',rough=.52,ns=.8,lm=True,bakecol=CB,web=dict(cut=1.6))
[mat(n,tex=f'pp_{n}.{t}',nrm=f'pp_{n}_n.png',rough=.50,ns=.8,alpha=t=='png',bakecol=CB,web=EN) for n,t in(('band','jpg'),('diag','jpg'),('jamb','jpg'),('fret','jpg'),('dado','jpg'),('wheel','png'))]
mat('lath',(.112,.209,.112),.50,web=EN); mat('sash',(.150,.262,.150),.42,web=EN); mat('ceil',(.62,.585,.49),.60,lm=True); mat('mould',(.79,.775,.71),.45); mat('white',(.60,.595,.565),.5); mat('dark',(.014,.012,.012),.7)
mat('bronze',(.79,.60,.33),.24,1.); mat('laurel',(.62,.44,.21),.32,1.,nrm='pp_laurel_n.png',ns=1.); mat('bronzd',(.215,.135,.058),.38,.35,web=EN); mat('copper',(.84,.47,.29),.20,1.); mat('brack',(.085,.160,.086),.40,web=EN); mat('brass',(.66,.46,.2),.28,1.); mat('nickel',(.60,.58,.54),.22,1.); mat('mirror',(.66,.67,.66),.02,1.)
mat('pane',(.30,.36,.36),.03,0,alpha=False,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('bulb',(1,.88,.70),.3,emit=2.2); mat('cut',(1.,1.,1.),tex='pp_cut.jpg',nrm='pp_cut_n.png',rough=.14,ns=.6,emit=1.9); mat('pleat',tex='pp_pleat.jpg',nrm='pp_pleat_n.png',rough=.7,bakecol=(.36,.38,.30))
mat('mahl',tex='sm_mahog.jpg',rough=.30,lm=True,bakecol=MB,web=V_()); mat('mahm',tex='sm_mahog.jpg',rough=.27,bakecol=MB,web=V_(cut=1.8)); mat('flame',tex='sm_flame.jpg',rough=.22,bakecol=MB,web=V_(cut=1.4))
CANE('canw',(.77,.755,.68),.50); mat('leather',tex='tf_pleath.jpg',nrm='tf_hide_n.png',rough=.46,ns=.8,bakecol=(.145,.043,.023),web=dict(k='glaze',cut=9.,sharp=62)); mat('hidep',(.105,.030,.016),.5,web=dict(k='glaze',cut=9.)); mat('ttop',tex='pp_top.jpg',nrm='tf_hide_n.png',rough=.30,ns=.35,bakecol=(.17,.105,.060),web=dict(k='glaze',cut=9.))
mat('ivy',tex='pp_leaf.png',nrm='pp_leaf_n.png',ns=.7,rough=.36,alpha=True,two=True,bakecol=(.075,.145,.055)); mat('trough',tex='pp_trough.png',nrm='pp_trough_n.png',rough=.42,alpha=True,two=True,bakecol=(.05,.03,.015)); mat('frond',(.062,.130,.036),.36,two=True); mat('stalk',(.10,.165,.050),.5); mat('vine',(.10,.095,.045),.8); mat('soil',(.03,.02,.014),.95)
mat('plank',tex='d_plank.jpg',nrm='d_plank_n.png',rough=.72,ns=.7,lm=True,bakecol=(.45,.36,.26)); mat('rail',tex='c_walnut.jpg',rough=.35,bakecol=(.13,.055,.026))
# ---------------- outline: inner faces of the walls, counterclockwise from the forward inboard corner
XI,YF,YA,XO,XB=-10.8,-327.95,-357.85,-30.95,-34.95; PG=[(XI,YF),(XF,YF),(XF,-332.15),(XB,-336.45),(XB,-347.37),(XO,-351.87),(XO,YA),(XI,YA)]; NP=len(PG)
def WL(p,q): L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); n=(-t[1],t[0]); return (lambda u,v,d:(p[0]+t[0]*u+n[0]*d,p[1]+t[1]*u+n[1]*d,v)),L
def off(i,d):   # corner i moved d into the room, mitred
    a,b,c=PG[i-1],PG[i%NP],PG[(i+1)%NP]; n=[]
    for p,q in((a,b),(b,c)): L=math.hypot(q[0]-p[0],q[1]-p[1]); n.append((-(q[1]-p[1])/L,(q[0]-p[0])/L))
    k=d/(1+n[0][0]*n[1][0]+n[0][1]*n[1][1]); return b[0]+(n[0][0]+n[1][0])*k,b[1]+(n[0][1]+n[1][1])*k
W_=[WL(PG[i],PG[(i+1)%NP]) for i in range(NP)]; dot=lambda a,p,F:sum((a[k]-p[k])*(F(1,0,0)[k]-F(0,0,0)[k]) for k in(0,1)); kS=[dot(off(i,1.),PG[i],W_[i][0]) for i in range(NP)]; kE=[dot(off(i+1,1.),PG[(i+1)%NP],W_[i][0]) for i in range(NP)]
S0=lambda i:(lambda d:kS[i]*d); S1=lambda i:(lambda d:W_[i][1]+kE[i]*d)   # where the cove of wall i begins and ends, d into the room
# ---------------- floor: rubber tiles 15 in square laid on the slant, joints where Rau's photograph has them
c45=math.sqrt(.5); FU=lambda x,y:((((x+27.89)+(y+353.22))*c45/1.25-.156)/2,((-(x+27.89)+(y+353.22))*c45/1.25-.404)/2)
for P in(PG,[(-25.6,YA),(-25.6,-358.25),(-17.,-358.25),(-17.,YA)]): add('floor',[(x,y,0.) for x,y in P],[tuple(range(len(P)))],[[FU(x,y) for x,y in P]])
# ---------------- the wall goes over into a trellised cove; the arches cut through it. s is the way up along the surface
CD,ZC,ZT=1.9,6.70,8.40; _a=np.linspace(0,pi/2,181); _d=CD*(1-np.cos(_a)); _z=ZC+(ZT-ZC)*np.sin(_a); _s=ZC+np.r_[0,np.cumsum(np.hypot(np.diff(_d),np.diff(_z)))]; SE=float(_s[-1])
sof=lambda z:z if z<=ZC else float(np.interp(z,_z,_s))
def cv(s):
    if s<=ZC: return 0.,s,1.,0.
    a=float(np.interp(s,_s,_a)); td,tz=CD*math.sin(a),(ZT-ZC)*math.cos(a); l=math.hypot(td,tz); return CD*(1-math.cos(a)),ZC+(ZT-ZC)*math.sin(a),tz/l,-td/l
CG=lambda F:(lambda u,s,e=0.:(lambda q:F(u,q[1]+q[3]*e,q[0]+q[2]*e))(cv(s)))
def sh(m,F,u0,u1,v0,v1,d=0.,uv=None,st=.9,nv=1):   # flat sheet with corners enough for the light
    n=max(1,round(abs(u1-u0)/st)); a,b,c,e=uv or (u0,u1,v0,v1); grid(m,[[F(u0+(u1-u0)*k/n,v0+(v1-v0)*j/nv,d) for j in range(nv+1)] for k in range(n+1)],[[(a+(b-a)*k/n,c+(e-c)*j/nv) for j in range(nv+1)] for k in range(n+1)])
def prun(m,F,u0,u1,prof,st=1.1):   # moulding along a wall. prof: (d, z)
    n=max(1,round(abs(u1-u0)/st)); s=np.r_[0,np.cumsum([math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(prof,prof[1:])])]; U=[u0+(u1-u0)*k/n for k in range(n+1)]; grid(m,[[F(u,z,d) for d,z in prof] for u in U],[[(u/4,x/2) for x in s] for u in U])
def strip(m,F,Q,hw,d,rep,u0=0.):   # flat band along a line, pattern by running length from its middle
    Q=np.array(Q,float); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; L=(L-L[-1]/2)/rep+u0; grid(m,[[F(*(q+n*k),d) for k in(-hw,hw)] for q,n in zip(Q,N)],[[(l,v) for v in(0,1)] for l in L])
def AR(c,w,z0,zs,n=14): return [(c-w,z0),(c+w,z0)]+[(c+w*math.cos(t),zs+w*math.sin(t)) for t in np.linspace(0,pi,n+1)]
def dens(P,st):
    o=[]
    for p,q in zip(P,P[1:]+P[:1]): n=max(1,round(math.hypot(q[0]-p[0],q[1]-p[1])/st)); o+=[(p[0]+(q[0]-p[0])*k/n,p[1]+(q[1]-p[1])*k/n) for k in range(n)]
    return o
ell=lambda x,z,a,b,n=28:[(x+a*math.cos(t),z+b*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
ZD,ZSP,BW=1.42,6.36,.46; LV=[ZD,2.6,3.85,5.1,ZSP]; ND0=.30; NZ0=ZC+(ZT-ZC)*math.sin(math.acos(1-ND0/CD)); SV=[float(s) for s in np.linspace(ZSP,sof(NZ0-.003),5)]+[sof(z) for z in(NZ0+.003,7.66,7.72,7.80,7.90,8.02,8.16,8.30)]+[SE]; NS=len(SV); C_=lambda f:f if callable(f) else (lambda d:f)
NTP=8.60; nw=lambda d:0. if d<ND0 else .30+.54*(1-(max(0.,.80-d)/.50)**2.5)**.4; NL=lambda m:(lambda d:m-nw(d)); NR=lambda m:(lambda d:m+nw(d))   # hollow behind a bracket lamp, cut straight down into the cove .3 ft from the wall, 1.68 ft wide, its two back corners round: half its width where the cove stands d out. Solved from Rau's and the Library of Congress photograph
def plain(F,ua,ub,LS=None):
    ua,ub=C_(ua),C_(ub); G=CG(F); LS=LS or LV+SV[1:]; dm=[cv(s)[0] for s in LS]; n=max(1,round(max(ub(0.)-ua(0.),ub(dm[-1])-ua(dm[-1]))/1.1)); P=[[(ua(d)+(ub(d)-ua(d))*k/n,s) for s,d in zip(LS,dm)] for k in range(n+1)]; grid('trel',[[G(u,s) for u,s in r] for r in P],P)
def lbar(F,p,q,w,D,h=.06):   # bronze glazing bar with a laurel on its face
    p,q=np.array(p,float),np.array(q,float); L=float(np.linalg.norm(q-p)); t=(q-p)/L; n=np.array([t[1],-t[0]])*w/2; k=max(1,round(L/1.2)); R_=[p+(q-p)*i/k for i in range(k+1)]; grid('laurel',[[F(*(r-n),D+h),F(*(r+n),D+h)] for r in R_],[[(L*i/k/.5,0),(L*i/k/.5,1)] for i in range(k+1)]); [grid('bronze',[[F(*(r+n*s),D),F(*(r+n*s),D+h)] for r in R_],[[(0,0)]*2]*(k+1)) for s in(-1,1)]
def ros(F,x,z,D,up=False):   # square of bars where the thin bars of the margin meet
    frame('bronze',F,x-.115,x+.115,z-.115,z+.115,[(0,D),(0,D+.050),(.030,D+.050),(.030,D)]); slab('bronze',F,x-.048,x+.048,z-.048,z+.048,D,D+.062); [slab('bronze',F,*((x+q-.011,x+q+.011,z-.20,z+.20) if up else (x-.20,x+.20,z+q-.011,z+q+.011)),D,D+.036) for q in(-.075,.075)]
def glaze(F,c,R,D,win,oval):   # outer bead (its lower corners rounded), margin with a long narrow field between two thin bars, inner frame with laurel, bars, the oval and its two curves
    z0=1.475; PO=dens(AR(c,R,z0,ZSP),1.25); e=.06 if R>1.4 else 0.; q=.10; h0=D if win else 0.; cl=[(c-R+q-q*math.cos(t),z0+q-q*math.sin(t)) for t in np.linspace(0,pi/2,5)]; cr_=[(c+R-q+q*math.sin(t),z0+q-q*math.cos(t)) for t in np.linspace(0,pi/2,5)]; ring('bronze',F,PO if win else dens(cl+cr_+AR(c,R,z0,ZSP)[2:],1.25),[(0,h0),(0,h0+.030),(.014,h0+.046),(.034,h0+.042),(.050,h0+.020),(.055,D+.004)]); win or [poly('sash',F,P,.010) for P in([(c-R,z0)]+cl[::-1],[(c+R,z0)]+cr_[::-1])]; poly('pane' if win else 'mirror',F,AR(c,R-.004,z0+.004,ZSP,16),D+.004)
    [ring('bronze',F,PO,[(k,D+.004),(k,D+.030),(k+.022,D+.030),(k+.022,D+.004)]) for k in((.160,.405) if e else (.205,.262))]; ri=R-.44-e; PI=dens(AR(c,ri,z0+.44+e,ZSP),1.25); ring('bronze',F,PI,[(0,D+.004),(0,D+.050),(.008,D+.060)]); ring('bronze',F,PI,[(.112,D+.060),(.12,D+.050),(.12,D+.004)])
    rm=ri-.06; arc=[(c+rm*math.cos(t),ZSP+rm*math.sin(t)) for t in np.linspace(0,pi,17)]; strip('laurel',F,[(c+rm,z0+.448+e+(ZSP-z0-.448-e)*k/4) for k in range(4)]+arc+[(c-rm,z0+.448+e+(ZSP-z0-.448-e)*k/4) for k in(3,2,1,0)],.052,D+.060,.5); lbar(F,(c-rm+.05,z0+.50+e),(c+rm-.05,z0+.50+e),.104,D+.0,.060); re=ri-.12
    lbar(F,(c-re,4.11),(c+re,4.11),.075,D,.050); lbar(F,(c-re,ZSP+.01),(c+re,ZSP+.01),.105,D,.056); lbar(F,(c,z0+.555+e),(c,ZSP-.045 if oval else ZSP+re),.120,D,.066 if win else .110)
    if oval:
        k=re/1.41; a,b=.90*k,.655*k; zc=ZSP+.075+b+.02; ring('bronze',F,ell(c,zc,a,b),[(-.050,D+.004),(-.050,D+.045),(0,D+.066),(.050,D+.045),(.050,D+.004)]); [tube('bronze',[F(c+s*x,z,D+.028) for x,z in crom([(re*.99,ZSP+.10),(re*.90,ZSP+.13),(re*.78,ZSP+.27),(a*1.045,zc-.18*k),(a*1.02,zc+.06*k)],4)],.044,6) for s in(-1,1)]
    X=R-.245-e*.8; [ros(F,c+s*X,z,D+.004) for s in(-1,1) for z in(z0+.245+e*.8,4.11,ZSP+.01)]; ros(F,c,ZSP+X,D+.004,True)
    if win: P=dens(AR(c,R,z0,ZSP),1.6); P=P+P[:1]; grid('white',[[F(*p,D-.03),F(*p,-1.38)] for p in P],[[(0,0)]*2]*len(P))
def archseg(F,ua,ub,c,R,D,win=False,oval=True):   # one bay of wall round an arch: trellis, border of rings, reveal with its little vault, frame
    ua,ub=C_(ua),C_(ub); G=CG(F); a1,b1=ua(CD),ub(CD); tl,tr=pi-math.atan2(SE-ZSP,c-a1),math.atan2(SE-ZSP,b1-c); T=list(np.linspace(pi,tl,NS))+list(np.linspace(tl,tr,13))[1:]+list(np.linspace(tr,0,NS))[1:]; at=lambda t:np.array((c+R*math.cos(t),sof(ZSP+R*math.sin(t))))
    I=[at(t) for t in T]; N=[]
    for t in T: q=at(t-1e-3)-at(t+1e-3); q/=np.linalg.norm(q); N.append(np.array((-q[1],q[0])))
    H=[i+n*(BW if n[1]<1e-6 else min(BW,(SE-.015-i[1])/n[1])) for i,n in zip(I,N)]; O=[np.array((ua(cv(s)[0]),s)) for s in SV]+[np.array((a1+(b1-a1)*k/12,SE)) for k in range(1,13)]+[np.array((ub(cv(s)[0]),s)) for s in SV[-2::-1]]
    P=[[tuple(h+(o-h)*k/5) for k in range(6)] for h,o in zip(H,O)]; grid('trel',[[G(*p) for p in r] for r in P],P); [sh('trel',F,x0,x1,ZD,ZSP,nv=4) for x0,x1 in((ua(0.),c-R-BW),(c+R+BW,ub(0.))) if x1-x0>.03]
    L_=[np.array((c-R,z)) for z in LV[:-1]]; R_=[np.array((c+R,z)) for z in LV[-2::-1]]; e=np.array((BW,0.)); A=L_+I+R_; B=[p-e for p in L_]+H+[p+e for p in R_]; M_=np.array([(a+b)/2 for a,b in zip(A,B)]); l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(M_,axis=0),axis=1))]; l-=l[len(L_)+NS+5]; grid('band',[[G(*a),G(*b)] for a,b in zip(A,B)],[[(x/1.32,0.),(x/1.32,1.)] for x in l]); D>-.16 and grid('sash',[[G(*a,.012),G(*(a+(b-a)*(.05 if oval else .21)),.012)] for a,b in zip(A,B)],[[(0,0)]*2]*len(A))
    q=[cv(p[1])[:2] for p in A]; De=D if D<-.16 else 0.; wd=lambda d:d-De if d-De<.16 else .05; K=[j for j in range(len(A)) if wd(q[j][0])>.004]; grid('lath',[[F(A[j][0],q[j][1],q[j][0]),F(A[j][0],q[j][1],q[j][0]-wd(q[j][0]))] for j in K],[[(0,0)]*2]*len(K)); J=[j for j in range(len(L_),len(L_)+2*NS+11) if q[j][0]-De>=.16]; J and grid('diag',[[F(A[j][0],q[j][1],q[j][0]-.05-(q[j][0]-.05-De)*k/3) for k in range(4)] for j in J],[[(l[j]/1.273,(q[j][0]-.05-(q[j][0]-.05-De)*k/3)/1.273) for k in range(4)] for j in J])
    if D<-.16:
        for s in(-1,1): Js=lambda u,v,d,s=s:F(c+s*(R-d),v,-u); sh('jamb',Js,.05,-D,ZD+.05,ZSP-.10,uv=(0,-D/.70,(ZD+.05)/.667,(ZSP-.10)/.667),nv=4); slab('mould',Js,.0,-D-.10,ZSP-.10,ZSP+.10,.0,.035); [slab('lath',Js,.07+x,.10+x,ZSP-.065,ZSP+.065,.035,.041) for x in np.arange(0,-D-.24,.085)]
    prun('sash',F,c-R,c+R,[(.036,ZD-.002),(.036,ZD+.046),(.028,ZD+.054),(D,ZD+.056)]); glaze(F,c,R,D,win,oval)
CW2,CW4=CWF,3.24   # windows of the two slanting walls, 3.5 ft wide: the forward one of the port room lies 3.24 ft from the outer corner, both port photographs; the after one is its mirror image, and the starboard room is given the same two (guess)
F0,F1,F2,F3,F4,F5,F6,F7=[w[0] for w in W_]; L0,L1,L2,L3,L4,L5,L6,L7=[w[1] for w in W_]
archseg(F1,S0(1),S1(1),*A1); archseg(F2,S0(2),S1(2),CW2,1.75,-.55,True); archseg(F3,S0(3),NL(5.45),2.70,2.0,-.78,True); archseg(F3,NR(5.45),S1(3),8.20,2.0,-.78,True); archseg(F4,S0(4),S1(4),CW4,1.75,-.55,True); archseg(F5,S0(5),S1(5),3.2,1.3,-.45)
UI=[y-YA for y in UY]; UM=[(a+b)/2 for a,b in zip(UI,UI[1:])]; DU=YS-YA; E_=[S0(7)]+UM+[DU]; [archseg(F7,NR(E_[k]) if k else E_[0],NL(E_[k+1]),c,2.0,-.12) for k,c in enumerate(UI)]   # looking glasses, nearly flush with the wall: both Rau's photograph and the press photograph say so
# the small white door beside the forward corner
D0,D1,DH=DR[0]-YA,DR[1]-YA,6.20; f0,f1,fh=D0-DR[2],D1+DR[2],DH+max(.20,.7*DR[2]); plain(F7,NR(DU),f0); LT=[fh]+[s for s in SV if s>fh+.05]; plain(F7,f1,S1(7)); plain(F7,f0,f1,LT); [sh('fret',F7,a,b,0,DH,uv=(t,1-t,0,DH/.48),nv=5) for a,b,t in((f0,D0,0),(D1,f1,1))]; grid('fret',[[F7(f0+(f1-f0)*k/4,z,0) for z in(DH,fh)] for k in range(5)],[[(q,(f1-f0)*k/4/.48) for q in(1,0)] for k in range(5)])
for a,s in((D0,1),(D1,-1)): Js=lambda u,v,d,a=a,s=s:F7(a+s*d,v,-u); sh('jamb',Js,0,.50,0,DH,uv=(0,.8,0,DH/.667),nv=5,st=.3)
grid('mould',[[F7(D0+(D1-D0)*k/3,DH,-d) for d in(0,.5)] for k in range(4)],[[(0,0)]*2]*4); sh('mould',lambda u,v,d:F7(u,0.,-v),D0,D1,0,.50); FD=lambda u,v,d:F7(u,v,d-.50); LF=lambda a,b,z0,z1,m='mould',k=1.:frame(m,FD,a,b,z0,z1,[(0,0),(.012*k,.028),(.045*k,.034),(.075*k,.012),(.085*k,.0)])
sh('mould',FD,D0,D1,0.,DH,0,uv=(0,.5,0,1.5),nv=6,st=.5); LF(D0+.24,D1-.24,3.22,5.88); sh('pleat',FD,D0+.325,D1-.325,3.305,5.795,.006,uv=(0,1.72,0,2.76),nv=3,st=.5); um=(D0+D1)/2
for a,b in((D0+.24,um-.07),(um+.07,D1-.24)): LF(a,b,2.42,2.98,'lath',.6); LF(a+.17,b-.17,2.58,2.82,'lath',.35); LF(a,b,.36,2.26,'lath',.6)
ball('brass',FD(D1-.12,2.98,.085),.050,n=6,m=10); tube('brass',[FD(D1-.12,2.98,0),FD(D1-.12,2.98,.06)],.018,6); slab('brass',FD,D1-.155,D1-.085,2.80,3.14,.0,.010); [tube('brass',[FD(D0+.012,z-.12,.012),FD(D0+.012,z+.12,.012)],.016,6) for z in(.9,3.1,5.4)]
# the wide way out to the open deck: flat arch with a slanting lattice and a wheel in its vault, bronze frame, the leaves run back
OC,OH,OZ=-21.3-XO,4.3,7.30; zc_=lambda x:OZ+.02+.95*max(0.,1-min(1.,abs(x/OH))**2.5)**(1/2.5); tt=[OH*math.copysign(abs(math.cos(t))**.8,-math.cos(t)) for t in np.linspace(0,pi,31)]; I=[np.array((OC+x,sof(zc_(x)))) for x in tt]; T_=np.gradient(np.array(I),axis=0); T_[0]=T_[-1]=0; T_[0][1]=1; T_[-1][1]=-1; T_/=np.linalg.norm(T_,axis=1)[:,None]; N_=np.c_[-T_[:,1],T_[:,0]]; H=[i+n*(.27 if n[1]<1e-6 else min(.27,(SE-.015-i[1])/n[1])) for i,n in zip(I,N_)]; G6=CG(F6)
W0,W1=OC-OH-.55,OC+OH+.65; archseg(F6,S0(6),W0,2.05,1.5,-.42,True); archseg(F6,W1,S1(6),17.2,1.5,-.35); s0=sof(OZ+.02); LS=LV+[s for s in SV[1:] if abs(s-s0)>.06]+[s0]; LS.sort(); [plain(F6,a,b,LS) for a,b in((W0,OC-OH-.27),(OC+OH+.27,W1))]; fr=[(s-s0)/(SE-s0) for s in LS if s>=s0]; P=[[(h[0],h[1]+(SE-h[1])*k) for k in fr] for h in H]; grid('trel',[[G6(*p) for p in r] for r in P],P)
A=[np.array((OC-OH,z)) for z in LV]+I+[np.array((OC+OH,z)) for z in LV[::-1]]; B=[np.array((OC-OH-.27,z)) for z in LV]+H+[np.array((OC+OH+.27,z)) for z in LV[::-1]]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(A),axis=0),axis=1))]; l-=l[len(l)//2]; grid('jamb',[[G6(*a),G6(*b)] for a,b in zip(A,B)],[[(v,x/.667+.25) for v in(.1,.6)] for x in l])
q=[cv(p[1])[:2] for p in A]; grid('lath',[[F6(p[0],z,d+.0),F6(p[0],z,d-.06)] for p,(d,z) in zip(A,q)],[[(0,0)]*2]*len(A)); K=range(5,36); grid('diag',[[F6(A[j][0],q[j][1],q[j][0]-.06-(q[j][0]-.06+.42)*k/4) for k in range(5)] for j in K],[[(l[j]/1.273,(q[j][0]-.06-(q[j][0]-.06+.42)*k/4)/1.273) for k in range(5)] for j in K]); [quad('jamb',[F6(OC+s*OH,0,-.06),F6(OC+s*OH,OZ+.02,-.06),F6(OC+s*OH,OZ+.02,-.14),F6(OC+s*OH,0,-.14)],[(0,0),(0,10.9),(.12,10.9),(.12,0)]) for s in(-1,1)]
grid('wheel',[[F6(OC+x,zc_(x)-.014,d) for d in np.linspace(-.07,1.05,5)] for x in np.linspace(-.67,.67,7)],[[(.5+x/1.36,.5+(d-.49)/1.16) for d in np.linspace(-.07,1.05,5)] for x in np.linspace(-.67,.67,7)])
for s in(-1,1): Jo=lambda u,v,d,s=s:F6(OC+s*(OH-d),v,-u); slab('bronzd',Jo,.14,.42,0,OZ,-.02,.0); slab('bronzd',lambda u,v,d,s=s:F6(OC+s*u,v,-d),OH-.05,OH,.05,OZ,.22,.34); slab('bronzd',lambda u,v,d,s=s:F6(OC+s*u,v,d),OH-.05,OH,.05,OZ,-.34,-.22)
sh('bronzd',lambda u,v,d:F6(u,.012,-v),OC-OH,OC+OH,.10,.42); grid('white',[[F6(OC+x,zc_(x)-.01,-.33),F6(OC+x,8.34,-.33)] for x in tt[::-1]],[[(0,0)]*2]*len(tt)); OHD=8.30   # nothing in the head of the opening (Rau, Library of Congress); outside a white board closes the corners over the arch
# low wall under the arches
DD=_js.load(open('tex/pp_dado.json')); DWD=dict(L=3.0,S=1.62,P=.74); dp=lambda F,a,b,k:sh('dado',F,a,b,.27,1.31,0.,uv=(DD[k][0],DD[k][2],DD[k][1],DD[k][3]))
def dfill(F,a,b):
    w=b-a
    if w<.45: sh('mould',F,a,b,.27,1.31); w>.25 and slab('lath',F,a+.16,a+.21,.33,1.25,0,.012); return
    _,l,s,p=min((abs(math.log((3*l+1.62*s+.74*p)/w))+.02*(l+s+p),l,s,p) for l in range(5) for s in range(3) for p in range(4) if l+s+p); k=w/(3*l+1.62*s+.74*p); x=a
    for q in 'P'*(p-p//2)+'S'*(s-s//2)+'L'*l+'S'*(s//2)+'P'*(p//2): dp(F,x,x+DWD[q]*k,q); x+=DWD[q]*k
A_=1.98
def lowwall(F,sp,ar):
    for a,b in sp:
        x=a
        for c in[c for c in ar if a<c<b]: dfill(F,x,c-A_); dp(F,c-A_,c+A_,'A'); x=c+A_
        dfill(F,x,b); prun('lath',F,a,b,[(0,.27),(.036,.27),(.045,.255),(.045,.0)]); prun('sash',F,a,b,[(0,1.29),(.030,1.29),(.036,1.296),(.036,1.42),(0,1.42)])   # both photographs: a dark skirting, a flat band of the green along the top
for F,sp,ar in((F1,((0,L1),),()),(F2,((0,L2),),()),(F3,((0,L3),),()),(F4,((0,L4),),()),(F5,((0,L5),),()),(F6,((0,OC-OH),(OC+OH,L6)),()),(F7,((0,f0),(f1,L7)),UI)): lowwall(F,sp,ar)
# ---------------- cornice, ceiling with its narrow beams, reeded panels with plaited corners
off_=[off(i,CD) for i in range(NP)]; XS_,YS_=NOTCH or (0.,0.); CP=dens(([(off_[0][0],YS_),(XS_,YS_),(XS_,off_[0][1])] if NOTCH else off_[:1])+off_[1:],1.15); sweep('mould',[(x,y,0.) for x,y in CP],[(0,8.43),(0,8.345),(-.035,8.325),(-.085,8.345),(-.555,8.345),(-.595,8.320),(-.675,8.325),(-.725,8.37),(-.740,8.47),(-.785,8.52),(-.80,8.84)],closed=True); ZP=8.745
NOTCH and add('mould',[(x,y,8.346) for x,y in((off_[0][0]+.04,YF-1.86),(XS_-.03,YF-1.86),(XS_-.03,YS_-.03),(off_[0][0]+.04,YS_-.03))],[(0,1,2,3)],[[(0,0)]*4]); EO=lambda d:[off(i,CD+d) for i in range(1,7)]
def outx(y,d): Q=EO(d); return float(np.interp(-y,[-p[1] for p in Q],[p[0] for p in Q]))
def edge(yh,yl,d): return [(outx(yh,d),yh)]+[p for p in EO(d)[1:5] if yl<p[1]<yh]+[(outx(yl,d),yl)]
BY=[-336.72,-342.90,-349.50]; xin=lambda d:XI-CD-d; XSP=XS_-.80; YB=[off(1,CD+.78)[1]]+BY+[off(6,CD+.78)[1]]
GC=lambda u,v,d:(u,v,ZP-d)
PB,BW,BH=.130,.036,.046; LA=.78*PB; LC=1.80*PB   # square laths, four side by side: pitch, half width, depth, and the step of their plait, all off Rau's photograph
part=lambda P,st:[tuple(np.array(a)+(np.array(b)-np.array(a))*k/n) for a,b in zip(P,P[1:]) for n in[max(1,math.ceil(np.linalg.norm(np.array(b)-np.array(a))/st))] for k in range(n)]+[tuple(P[-1])]
def lath(P,d,end=0):   # one lath along an open line, mitred; d = how far it stands out at each point
    P=[np.array(p,float) for p in P]; N=[np.array((a[1]-b[1],b[0]-a[0]))/np.linalg.norm(b-a) for a,b in zip(P,P[1:])]; n=len(P); d=[d]*n if np.isscalar(d) else d; O=[]
    for i in range(n): a,b=N[max(i-1,0)],N[min(i,n-2)]; O.append((a+b)*BW/((a+b)@a))
    for i in range(n-1):
        l0,l1,r0,r1=P[i]+O[i],P[i+1]+O[i+1],P[i]-O[i],P[i+1]-O[i+1]; c0,c1=d[i],d[i+1]
        for q in([(l0,c0),(l1,c1),(r1,c1),(r0,c0)],[(l0,0),(l1,0),(l1,c1),(l0,c0)],[(r1,0),(r0,0),(r0,c0),(r1,c1)])+(([(l1,0),(r1,0),(r1,c1),(l1,c1)],) if end and i==n-2 else ()): add('mould',[GC(*p,c) for p,c in q],[(0,1,2,3)],[[(0,0)]*4])
UK=(1.4*PB,2*LA-PB,2*PB-LC,3*PB-LC-2*LA)   # where each of the four, from the inside out, runs into the corner plait
def corner(O,U,V):   # the four laths of one side cross those of the next: two run straight through, one turns back round the outside, the inner one leaves a loose end
    L=lambda *Q:[O+u*U+v*V for u,v in Q]; e=.008; w=.22*PB; c=LC/2; A=(-LA-c,-3*LA-c)
    lath(L((UK[0],0),(0,0),(0,UK[0])),BH); lath(L((0,0),(-3.25*PB,-3.25*PB)),BH-e,1)
    lath(L((UK[2],-2*PB),(-2*PB,UK[2])),BH); lath(L((UK[3],-3*PB),(-3*PB,UK[3])),BH)
    lath(L((UK[1],-PB),(A[0]+w,A[1]+w),(A[0]-w,A[1]+w),(A[1]+w,A[0]-w),(A[1]+w,A[0]+w),(-PB,UK[1])),[BH-e]*2+[BH]*2+[BH-e]*2)
SA=.75*PB; SG=2.5*SA+SA/6
def side(O,U,V):   # the plait along a side; O its middle on the inner lath, V outward
    L=lambda *Q:[O+(u-2.5*SA)*U+v*V for u,v in Q]; e=.008; g=SA/6; f=.33*PB; W=3*PB
    lath(L((-g,0),(.5*SA,0),(4.5*SA,W),(5*SA+g,W)),BH); lath(L((-g,W),(.5*SA,W),(4.5*SA,0),(5*SA+g,0)),[BH,BH-e,BH-e,BH])
    lath(L((-g,PB),(2.5*SA-f,W-f),(2.5*SA+f,W-f),(5*SA+g,PB)),[BH,BH,BH-e,BH-e]); lath(L((-g,2*PB),(2.5*SA-f,f),(2.5*SA+f,f),(5*SA+g,2*PB)),[BH-e,BH-e,BH,BH])
def laths(P):   # a panel's border: runs of four laths between plaits
    V=[np.array(p,float) for p in P]; m=len(V); T=[(V[(i+1)%m]-V[i])/np.linalg.norm(V[(i+1)%m]-V[i]) for i in range(m)]; N=[np.array((-t[1],t[0])) for t in T]; q0=3*PB+.05; K={}
    for i in range(m):
        if abs(T[i-1]@T[i])<.30: a=N[i-1]+N[i]; x=abs(T[i-1][0]*T[i][1]-T[i-1][1]*T[i][0]); K[i]=(V[i]+a*q0/(a@N[i]),T[i]/x,-T[i-1]/x); corner(*K[i])
    C=sorted(K)
    for c,e in zip(C,C[1:]+C[:1]):
        ids=[c]
        while ids[-1]!=e: ids.append((ids[-1]+1)%m)
        S=[]; o,U,_=K[c]; o2,_,V2=K[e]; b,d=V[c],V[e]; ln=np.linalg.norm(d-b)
        if len(ids)==2 and abs(T[c][1])<.01: S=sorted(q for q in((x-b[0])*T[c][0] for x in XK) if .95<q<ln-.95)
        for f in S: side(b+T[c]*f+N[c]*q0,T[c],-N[c])
        for k in range(4):
            h=q0-k*PB; st=o+UK[k]*U-k*PB*K[c][2]; en=o2+UK[k]*V2-k*PB*K[e][1]; mid=[V[i]+(N[i-1]+N[i])*h/((N[i-1]+N[i])@N[i]) for i in ids[1:-1]]; Q=[st]+mid+[en]
            cut=[st]+[b+T[c]*(f+s*SG)+N[c]*h for f in S for s in(-1,1)]+[en]
            for R in(zip(cut[::2],cut[1::2]) if S else [Q]): lath(part(list(R),1.2),BH)
for k,(yh,yl) in enumerate(zip(YB,YB[1:])):
    h=yh-(0 if k==0 else .28); e=yl+(0 if k==3 else .50); E=edge(h,e,.78); X=xin(.78); P=([(X,YS_-.78),(XSP,YS_-.78),(XSP,h)] if k==0 and NOTCH else [(X,h)])+E+[(X,e)]; add('ceil',[(x,y,ZP) for x,y in P],[tuple(range(len(P)))],[[(x/6,y/6) for x,y in P]])
    h-=.17 if k==0 else .03; e+=1.11 if k==3 else .89; nk=k==0 and NOTCH; hc=YS_-.95 if nk else h
    for P in([(JX[3],h)]+edge(h,e,.96)+[(JX[3],e)],[(-19.95 if nk else JX[1],h),(JX[2],h),(JX[2],e),(-19.95 if nk else JX[1],e)],[(xin(.96),hc),(JX[0],hc),(JX[0],e),(xin(.96),e)]):
        laths(P)
for y in BY: x0,x1=xin(.60),outx(y,.60); n=17; pr=[(-.30,ZP+.004),(-.30,8.655),(-.285,8.64),(-.285,8.565),(-.262,8.55),(-.255,8.485),(-.235,8.46),(.235,8.46),(.255,8.485),(.255,8.535),(.52,8.535),(.535,8.555),(.535,ZP+.004)]; grid('mould',[[(x0+(x1-x0)*k/n,y+u,z) for u,z in pr] for k in range(n+1)],[[(0,0)]*len(pr)]*(n+1))
GRP[0]='i_lampp'; LS_=.93; lathe('copper',[(r*LS_,v*LS_) for r,v in[(0,.02),(.135,.02),(.145,-.03),(.115,-.055),(.120,-.075),(.060,-.105),(.045,-.150),(.080,-.185),(.100,-.235),(.092,-.285),(.050,-.325),(.055,-.345),(.098,-.375),(.105,-.415),(.075,-.425)]],(0,0,0),14); [ball('copper',(.091*math.cos(t),.091*math.sin(t),-.219),(.020,.020,.042),n=4,m=6) for t in np.arange(6)*pi/3]; lathe('bulb',[(r*LS_,v*LS_) for r,v in[(0,-.688),(.010,-.683),(.014,-.664),(.045,-.650),(.085,-.624),(.112,-.582),(.122,-.535),(.114,-.485),(.090,-.445),(.060,-.415)]],(0,0,0),14); GRP[0]='main'
def hang(x,y,z,e=27): INST.setdefault('lampp',[]).append((x,y,z,0.)); lamp(x,y,z-.86,e,(1,.82,.60),.14)
for y in BY: [hang(x+SX+(LR if y<-349 else 0.),y+.385,8.525) for x in(-22.35,-19.17,-16.04,-25.6,-28.8)]; hang(-12.98+SX,y+.30,8.345)
hang(-32.05,BY[1]+.30,8.50); hang(-31.55,BY[0]+.30,8.40); [hang(x,-330.42,8.345) for x in HF]; [hang(*F(u,0,2.35)[:2],8.345) for F,u in((F3,2.70),(F3,8.20),(F2,CW2),(F4,CW4),(F6,2.05),(F6,17.2),(F7,UI[0]))]
# ---------------- cane furniture, stained white
def plan_(a,d0,d1,q,f,bow):   # U-shaped line of a chair, from the left front round the back to the right front, and how far each point belongs to the back
    L=[(-a,y,0.) for y in np.linspace(d1,d0+q,9)[:-1]]+[(-a+q-q*math.cos(t),d0+q-q*math.sin(t),t/(pi/2)) for t in np.linspace(0,pi/2,9)]; B=[(x,d0,1.) for x in np.linspace(-a+q,a-q,int(17+10*max(0,a-1.2)))[1:-1]]; P=np.array(L+B+[(-x,y,k) for x,y,k in L[::-1]]); P[:,0]*=1+f*(P[:,1]-d0)/(d1-d0); P[:,1]-=bow*P[:,2]*np.clip(1-(P[:,0]/(a-q*.5))**2,0,1); return P[:,:2],P[:,2]
class Cane:   # one woven body: points by running length t, heights by functions
    def __init__(s,C,H): s.C=C; s.L=spread(np.c_[C,C[:,0]*0]); s.H=H; s.T=np.gradient(C,axis=0); s.T/=np.linalg.norm(s.T,axis=1)[:,None]; s.N=np.c_[s.T[:,1],-s.T[:,0]]; s.N*=np.sign((s.N*(C-C.mean(0))).sum(1).mean())
    def p(s,t,z,o=0.): f=lambda A:float(np.interp(t,s.L,A)); return (f(s.C[:,0])+o*f(s.N[:,0]),f(s.C[:,1])+o*f(s.N[:,1]),z(t) if callable(z) else z)
    def h(s,t): return float(np.interp(t,s.L,s.H))
    def ln(s,z,ts,o=0.): return [s.p(t,z,o) for t in ts]
    def pan(s,m,z1,z0,a,b,o=0.,n=None,k=2): ts=np.linspace(a,b,n or max(2,round((b-a)*5)+1)); cpanel(m,s.ln(z1,ts,o),s.ln(z0,ts,o),dict(cw=(.5,.5),cn=(.376,.376),cl=(.47,1.))[m],n=k,u0=a/dict(cw=.5,cn=.376,cl=.47)[m],fit=m=='cl')
def base(B,lo,xf,yf,posts):   # what all seats share below the cushion: open band, close weave, plaited rail, open skirt, wound legs with bent brackets
    E=B.L[-1]; k=6 if lo else None; seg=4 if lo else 8; B.pan('cn',1.74,1.48,0,E,n=k); B.pan('cw',1.48,.88,0,E,n=k); B.pan('cn',.88,.64,0,E,n=k); ts=np.linspace(0,E,7 if lo else 33); crail('cp',B.ln(1.03,ts,.012),.040,4 if lo else 7,.5); crail('cr',B.ln(.62,ts),.042,4 if lo else 6)
    fr=lambda v,o=0.:[(-xf,yf+o,v),(-xf*.4,yf+.035+o,v),(xf*.4,yf+.035+o,v),(xf,yf+o,v)]; cpanel('cw',fr(1.03),fr(.88)); cpanel('cn',fr(.88),fr(.64),(.376,.376)); crail('cp',fr(1.03,.012),.040,4 if lo else 7,.5); crail('cr',fr(.62),.042,4 if lo else 6)
    if not lo: [crail('cr',B.ln(z,ts,.008),.016,4) for z in(1.74,1.48,.88)]; crail('cr',fr(.88,.008),.016,4)
    for t in posts:
        x,y,_=B.p(t,0.,.012); x1,y1=x*1.035,y*1.045; crail('cr',[(x,y,.64),(x1,y1,.32),(x1,y1,.03)],[.052,.052,.040],seg)
        if lo: continue
        lathe('brass',[(.040,.05),(.046,.03),(.040,.0),(0,.0)],(x1,y1,0),8)
        for vx,vy in((-math.copysign(1,x),0),(0,-math.copysign(1,y))): crail('cr',crom([(x1,y1,.24),(x1+vx*.055,y1+vy*.055,.38),(x1+vx*.16,y1+vy*.16,.50),(x1+vx*.36,y1+vy*.36,.575)],3),.022,5)
def boxseat(name,lo,a=1.0,d0=-.92,d1=.84,c0=3.0,c1=2.78,arm=2.06,high=False,q=.30,cuts=(.44,.72),mid=False,humps=0):   # shaped crest, a band of linked cane under it, flat hollow arms of close weave
    GRP[0]='i_'+name+('~' if lo else ''); C,K=plan_(a,d0,d1,q,.05,.05); ya=.02 if high else d0+q+.10; cr=lambda x:c1+(c0-c1)*smo(abs(math.cos(pi*x*humps/(2*a))) if humps else 1-abs(x)/(a*.92))
    H=np.array([arm+(cr(x)*(1 if k>.5 else .955)-arm)*smo((ya-y)/.42) if high else arm+.05*smo((d1-y)/1.6)+(cr(x)-arm-.05)*smo((k-.10)/.55) for (x,y),k in zip(C,K)]); B=Cane(C,H); E=B.L[-1]; M=E/2; wb=M-B.L[int(np.argmax(K>=1))]; tc=wb+q*.80; ta=float(B.L[int(np.argmax(C[:,1]<=ya))]); W_=.27; nz=(lambda n:3 if lo else n)
    top=lambda t:B.h(t)-.02; z1=lambda t:B.h(t)-(.36 if not high else .42); z2=lambda t:z1(t)-.30
    base(B,lo,C[-1][0],C[-1][1],(.0,M-tc,M+tc,E))
    # back: close weave under the crest, the linked band, then a ribbed panel between two strips of open net
    B.pan('cw',top,z1,M-tc,M+tc,n=nz(17)); B.pan('cl',z1,z2,M-tc,M+tc,n=nz(17))
    if lo: B.pan('cw',z2,1.74,M-tc,M+tc,n=3)
    else:
        X=[-tc]+[-k*a for k in cuts[::-1]]+([-.09,.09] if mid else [])+[k*a for k in cuts]+[tc]; [B.pan('cn' if abs(abs(u+v)/2/a-sum(cuts)/2)<.02 else 'cw',z2,1.74,M+u,M+v) for u,v in zip(X,X[1:])]; [crail('cr',[B.p(M+u,z,.006) for z in np.linspace(1.74,z2(M+u),4)],.017,5) for u in X[1:-1]]; [crail('cr',B.ln(z,np.linspace(M-tc,M+tc,19),.006),.020,5) for z in(z1,z2)]
    # wings of the high chair and the sides up to the arms
    for s_ in(0,1):
        t0,t1=(0,M-tc) if s_==0 else (M+tc,E); B.pan('cw',top,1.74,t0,t1,n=nz(9)); side=list(np.linspace(0,ta,2 if lo else 6)); side=side if s_==0 else [E-t for t in side]; O=[B.p(t,B.h(t)) for t in side]; sg=1 if s_==0 else -1; I=[(p[0]+sg*W_,p[1],p[2]) for p in O]
        G=[[tuple(np.array(o)*(1-k)+np.array(i_)*k+np.array((0,0,.030*math.sin(pi*k)-.004))) for k in(0,.5,1)] for o,i_ in zip(O,I)]; grid('cw',G,[[(r[0][1]/.5,k*W_/.5) for k in(0,.5,1)] for r in G]); cpanel('cw',I,[(x,y,1.20) for x,y,_ in I]); x0,x1=sorted((O[0][0],I[0][0])); yy=O[0][1]; cpanel('cw',[(x0,yy,O[0][2]),(x1,yy,O[0][2])],[(x0,yy,1.03),(x1,yy,1.03)])
        crail('cr',[(I[0][0],yy+.004,z) for z in(1.05,O[0][2]-.03)],.026,4 if lo else 6); crail('cr',[(O[0][0],yy+.006,z) for z in(.64,O[0][2]-.03)],.046,4 if lo else 8)
    yf=C[0][1]; x=C[0][0]; e=.07; tb=np.linspace(.09,E-.09,17 if lo else 61); yb=B.p(ta+(.10 if high else 0.),0)[1]; R=[(x+W_,yb,B.h(ta*.8)),(x+W_,(yb+yf)/2,B.h(ta*.5)),(x+W_,yf-e,B.h(0)),(x+W_-e*.3,yf-e*.3,B.h(0)),(x+W_-e,yf,B.h(0)),(x+e,yf,B.h(0)),(x+e*.3,yf-e*.3,B.h(0))]; crail('cp',R+[B.p(t,B.h(t)) for t in tb]+[(-p[0],p[1],p[2]) for p in R[::-1]],.046,4 if lo else 8,.5,.85)
    if not lo: [crail('cr',[B.p(M+s_*tc,z,.004) for z in np.linspace(.64,B.h(M+tc)-.05,7)],.036,6) for s_ in(-1,1)]; mid and [crail('cr',[B.p(M+u,z,.010) for z in np.linspace(.64,B.h(M)-.05,7)],.030,6) for u in(-.09,.09)]
    cushion('leather',rbox(-a+W_+.05,a-W_-.05,d0+.09,d1+.05,.10,2 if lo else 4,.02,2 if lo else 5),1.05,1.44,crown=.09,S=(.667,1.),pipe='hidep',pr=.016,lo=lo,soft=.06); GRP[0]='main'
def tub(name,lo,a=1.02):   # round tub: a broad collar of ribbed weave leans outwards, under it the linked band and strips of net
    GRP[0]='i_'+name+('~' if lo else ''); T=np.linspace(-2.28,2.28,45); sq=lambda c,e=.80:math.copysign(abs(c)**e,c); C=np.array([(a*sq(math.sin(t)),-.98*sq(math.cos(t))) for t in T]); H=np.array([2.36+.26*smo((1.9-abs(t))/1.2) for t in T]); B=Cane(C,H); E=B.L[-1]; M=E/2; co=lambda t:B.h(t)-.33; lb=lambda t:co(t)-.27; n=(lambda k:7 if lo else k); base(B,lo,C[-1][0],C[-1][1],(0.,M-1.02,M+1.02,E))
    ts=np.linspace(0,E,n(33)); cpanel('cw',[B.p(t,B.h(t),.13) for t in ts],B.ln(co,ts),n=2 if lo else 3); B.pan('cl',co,lb,0,E,n=n(29))
    if lo: B.pan('cw',lb,1.74,0,E,n=7)
    else:
        X=[0,.24,1.16,1.42,M-.62,M-.36,M+.36,M+.62,E-1.42,E-1.16,E-.24,E]; [B.pan('cn' if k%2==0 else 'cw',lb,1.74,u,v) for k,(u,v) in enumerate(zip(X,X[1:]))]; [crail('cr',[B.p(u,z,.006) for z in np.linspace(1.74,lb(u),4)],.017,5) for u in X[1:-1]]; [crail('cr',B.ln(z,ts,.006),.020,5) for z in(co,lb)]
    e=[B.p(0,B.h(0)-.32,.02),B.p(0,B.h(0)-.16,.07)]; f=[B.p(E,B.h(E)-.16,.07),B.p(E,B.h(E)-.32,.02)]; m=13 if lo else 49; crail('cp',e+[B.p(t,B.h(t),.13) for t in np.linspace(0,E,m)]+f,[.034,.046]+[.056]*m+[.046,.034],5 if lo else 9,.5,.85); [crail('cr',[B.p(t,z,.004) for z in(.64,1.4,co(t))],.044,4 if lo else 7) for t in(0,E)]
    if not lo: [crail('cr',[B.p(t,z,.004) for z in np.linspace(.64,co(t),5)],.034,6) for t in(M-1.02,M+1.02)]
    O=[tuple(q*.86 for q in B.p(t,0)[:2]) for t in np.linspace(.12,E-.12,9 if lo else 25)]; y_=C[-1][1]; x_=C[-1][0]*.84; O=O+[(x_*.93,y_+.03),(x_*.5,y_+.075),(-x_*.5,y_+.075),(-x_*.93,y_+.03)]; cushion('leather',O,1.05,1.44,crown=.10,S=(.667,1.),pipe='hidep',pr=.016,lo=lo,soft=.06); GRP[0]='main'
def ctable(name,w,l,rnd,lo):   # cane table: dark leather cloth let into the rim, close weave, open skirt, bent brackets
    GRP[0]='i_table'+name+('~' if lo else ''); z=2.40; O=[(w/2*math.cos(t),l/2*math.sin(t)) for t in np.linspace(0,2*pi,(16 if lo else 40)+1)[:-1]] if rnd else rbox(-w/2,w/2,-l/2,l/2,.09,2 if lo else 3,0,1 if lo else 5); n=len(O); k=lambda q:[(p[0]*(1-q/(w/2)),p[1]*(1-q/(l/2))) for p in O+[O[0]]]; X=lambda v,q=0.:[(*p,v) for p in k(q)]
    I=k(.045)[:-1]; KEEP.add(CID[0]); add('ttop',[(*p,z) for p in I],[tuple(range(n))],[[(p[0]/.667,p[1]) for p in I]]); crail('cp',X(z-.022,.005),.050,4 if lo else 8,.5,.8); cpanel('cw',X(z-.05,.02),X(z-.27,.03)); cpanel('cn',X(z-.27,.03),X(z-.60,.05),(.376,.376)); crail('cr',X(z-.61,.05),.036,4 if lo else 6); KEEP.add(CID[0]); add('cw',[(*p,z-.06) for p in I][::-1],[tuple(range(n))],[[(p[0]*2,p[1]*2) for p in I][::-1]])
    if not lo: crail('cr',X(z-.27,.022),.020,5)
    u,d=(w*.335,l*.335) if rnd else (w/2-.10,l/2-.10); C_=[(u*a,d*b) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]
    for i,(x,y) in enumerate(C_):
        crail('cr',[(x,y,z-.10),(x*1.02,y*1.02,1.2),(x*1.07,y*1.07,.03)],[.056,.050,.042],4 if lo else 8); e=C_[(i+1)%4]
        if not lo: lathe('brass',[(.042,.05),(.048,.03),(.042,0),(0,0)],(x*1.07,y*1.07,0),8); [crail('cr',crom([(p[0],p[1],1.10),(p[0]*.93+q[0]*.07,p[1]*.93+q[1]*.07,1.42),(p[0]*.80+q[0]*.20,p[1]*.80+q[1]*.20,1.66),(p[0]*.60+q[0]*.40,p[1]*.60+q[1]*.40,1.77)],3),.026,5) for p,q in(((x,y),e),(e,(x,y)))]
    GRP[0]='main'
def kentia(x,y,z,h,n,seed,lo=False,free=None,k=1.,fr=None):   # tall thin stalks that bend over at the top, long narrow leaflets hanging from them one by one, as in all three photographs. free: directions a frond may lean, in radians; fr: fronds given one by one (direction, reach, height, length of the leaflets)
    rp=np.random.default_rng(seed); dn_=np.array((0.,0.,-1.))
    if fr is None: fr=[((i*2.399+rp.uniform(-.2,.2)) if free is None else free[0]+(free[1]-free[0])*((i*.618)%1),k*(1.0+1.0*i/n)*rp.uniform(.88,1.12),h*rp.uniform(.92,1.02)*(1-.44*i/n),k*(.88-.20*i/n)) for i in range(n)]
    for a,out,top,L in fr:
        ca,sa=math.cos(a),math.sin(a); C=crom([(0,0),(.10*out,.34*top),(.24*out,.66*top),(.45*out,.90*top),(.70*out,top),(.97*out,.95*top),(1.18*out,.78*top)],2 if lo else 5); Q=np.array([(x+ca*r,y+sa*r,z+v) for r,v in C]); A=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; at=lambda s:np.array([np.interp(s,A,Q[:,j]) for j in range(3)]); S=np.array((-sa,ca,0.)); m=8 if lo else 17
        for j in range(m):
            q=j/(m-1); s=A[-1]*(.47+.525*q); p=at(s); T=at(min(A[-1],s+.03))-at(s-.03); T/=np.linalg.norm(T); N=np.cross(T,S); N*=1 if N[2]>0 else -1; b=1.15-.70*q; l=L*(.40+.62*math.sin(pi*(.12+.76*q)))*rp.uniform(.9,1.1)
            for sd in(-1,1):
                D=T*math.cos(b)+S*sd*math.sin(b)+N*.32; D/=np.linalg.norm(D); w=T-D*(T@D); w/=np.linalg.norm(w); p1=p+D*l*.42; p2=p1+(D*.88+dn_*rp.uniform(.22,.50))*l*.33; p3=p2+(D*.62+dn_*rp.uniform(.55,.95))*l*.30; w1,w2=(.030,.024) if lo else (.019,.015)
                add('frond',[tuple(v) for v in(p-w*.012,p+w*.012,p1+w*w1,p1-w*w1,p2+w*w2,p2-w*w2,p3)],[(0,1,2,3),(3,2,4,5),(5,4,6)],[[(0,0)]*4,[(0,0)]*4,[(0,0)]*3])
        tube('stalk',[tuple(v) for v in Q[::2 if lo else 3]]+[tuple(Q[-1])],np.linspace(.026,.006,len(Q[::2 if lo else 3])+1),3 if lo else 5)
def fluted(m,prof,o,n=18,dep=.035,lo=False):   # turned vessel with upright flutes. prof: (radius, height, 1 where it is fluted)
    k=8 if lo else n*4; grid(m,[[(o[0]+r*(1-(0 if lo else dep*fl*abs(math.sin(t*n/2))**.6))*math.cos(t),o[1]+r*(1-(0 if lo else dep*fl*abs(math.sin(t*n/2))**.6))*math.sin(t),o[2]+z) for r,z,fl in prof] for t in np.linspace(0,2*pi,k+1)],[[(0,0)]*len(prof)]*(k+1))
# ---------------- climbing plants: plain pointed leaves on stems that follow the laths, dark metal troughs with an openwork front
LU=[(0,.5),(.5,.5),(0,0),(.5,0)]
def leaf(G,u,s,L,an,e0,ti,fo):
    ox,oy=LU[rs.integers(0,4)]; c,sn=math.cos(an),math.sin(an); f=rs.random()<.5; grid('ivy',[[G(u+(a*.74*c+b*sn)*L,s+(-a*.74*sn+b*c)*L,max(.018,e0+ti*b*L-.20*L*b*b+fo*abs(a)*L)) for a in(-.5,0,.5)] for b in(0,.5,1.)],[[(ox+.005+.49*((-a if f else a)+.5),oy+.005+.49*b) for a in(-.5,0,.5)] for b in(0,.5,1.)])
LMP=[]
def shoots(F,c):   # beside a bracket lamp the shoots part and climb along the ring borders of the two arches, as in Rau's photograph
    G=CG(F)
    for sg in(-1,1):
        tube('vine',[G(c+sg*(.33+.16*q+.46*q**3),6.0+1.52*q,.045) for q in np.linspace(0,1,6)],.014,4)
        for i in range(int(24*DN/21)): q=(i+rs.random())/int(24*DN/21); leaf(G,c+sg*(.36+.16*q+.46*q**3)+rs.uniform(-1,1)*.17,6.0+1.55*q,rs.uniform(*LEAF),rs.choice((-1,1),p=((.62,.38) if sg<0 else (.38,.62)))*rs.uniform(.6,2.5),rs.uniform(.05,.16),rs.uniform(-.04,.28),rs.uniform(.04,.22))
def ivy(F,uc,hw,s0,s1,dn=None,down=0.):   # LEAF: length of a leaf, DN: leaves to a square foot, set by each room from its photograph. The leaves stand out sideways from their stems, left and right in turn, and none reaches past the panel
    G=CG(F); U=[k/3+1/6 for k in range(-3,100) if abs(k/3+1/6-uc)<=hw+.02] or [uc]; lim=hw+.26; dn=dn or DN; s1=min(s1,6.55) if any(f is F and abs(c-uc)<.9 for f,c in LMP) else s1
    for u0 in U:
        top=s1-rs.uniform(0,.6); z=np.arange(s0,top,.42); ph=rs.uniform(0,6); w=lambda v:u0+.035*math.sin(ph+v*2.1)+rs.normal(0,.004); tube('vine',[G(w(v),v,.040+.012*math.sin(v*5+ph)) for v in z],.014,4); m=int(dn*(2*hw+.30)*(top-s0)/len(U)); sd=1
        for i in range(m):
            v=s0-down*rs.random()+(top-s0+down)*(i+rs.random())/m; sd=-sd; L=rs.uniform(*LEAF); an=sd*rs.normal(1.50,.52) if rs.random()<.80 else sd*rs.uniform(2.0,3.4); b=w(max(v,s0))+rs.normal(0,.045); an=-an if abs(b+math.sin(an)*L-uc)>lim else an; leaf(G,b,v,L,an,rs.uniform(.04,.13),rs.uniform(-.04,.28),rs.uniform(.04,.22))
def garland(F,u0,u1,s0,s1,n):   # shoots trained level above the small door
    G=CG(F); [tube('vine',[G(u,s0+(s1-s0)*q+.10*math.sin(u*3+q*9),.05) for u in np.arange(u0,u1,.4)],.014,4) for q in(.25,.6,.9)]; [leaf(G,rs.uniform(u0,u1),s0+(s1-s0)*rs.beta(1.6,1.3),rs.uniform(*LEAF),rs.choice((-1,1))*rs.normal(1.75,.45),rs.uniform(.06,.22),rs.uniform(-.05,.35),rs.uniform(.05,.26)) for i in range(n)]
def trough(F,u,hw,z=2.14):
    slab('bronzd',F,u-hw+.03,u+hw-.03,z+.03,z+.33,0,.36); slab('soil',F,u-hw+.04,u+hw-.04,z+.33,z+.345,0,.35); sh('trough',F,u-hw,u+hw,z,z+.40,.400,uv=(0,hw/.65,0,1),st=.35); [sh('trough',lambda a,v,d,s=s:F(u+s*hw,v,a),0,.40,z,z+.40,0,uv=(0,.31,0,1)) for s in(-1,1)]; [tube('bronzd',[F(u-hw,y,.0),F(u-hw,y,.40),F(u,y,.415),F(u+hw,y,.40),F(u+hw,y,.0)],r,6) for y,r in((z+.40,.024),(z,.020))]; [tube('bronzd',[F(u+s*hw*.6,z-.02,.36),F(u+s*hw*.6,z-.12,.24),F(u+s*hw*.6,z-.30,.02)],.018,5) for s in(-1,1)]
IVY=[(F1,.42,.42,1.5,7.8,0),(F1,3.74,.44,1.5,7.8,0),(F2,(CW2-1.75)/2,(CW2-1.75)/2-.10,1.5,7.9,0),(F2,(CW2+2.0+L2)/2,(L2-CW2-2.0)/2-.05,1.5,7.8,0),(F3,.16,.14,1.5,7.4,0),(F3,5.45,.50,3.2,7.5,0),(F3,10.76,.14,1.5,7.4,0),(F4,.62,.56,1.5,7.8,0),(F4,5.70,.30,1.5,7.8,0),(F5,.75,.55,1.5,7.7,0),(F5,5.42,.42,1.5,7.6,0),(F6,4.62,.36,1.5,7.6,0),(F6,14.75,.36,1.5,7.6,0),(F6,19.62,.36,1.5,7.7,0),(F7,.42,.40,1.5,7.7,0),(F7,UM[0],.52,2.55,7.5,.62),(F7,UM[1],.52,2.55,7.5,.62),(F7,UM[2],.52,2.55,7.5,.62)]
def plants(Q):   # after sconces(), which tells where the lamps are
    for F,u,hw,a,b,t,*z in Q: ivy(F,u,hw,a,b); t and trough(F,u,t,*z)
    [shoots(F,u) for F,u in LMP]
# ---------------- bracket lamps: fluted white console, three bronze arms, cut glass; behind each a round-headed field of slanting laths on the cove
def turned(m,prof,c,seg,ru,rv):
    s=np.r_[0,np.cumsum([math.hypot(q[0]-p[0],q[1]-p[1]) for p,q in zip(prof,prof[1:])])]; grid(m,[[(c[0]+r*math.cos(t),c[1]+r*math.sin(t),c[2]+z) for r,z in prof] for t in np.linspace(0,2*pi,seg+1)],[[(ru*k/seg,rv*x/s[-1]) for x in s] for k in range(seg+1)])
GRP[0]='i_sconce'; PR=[(.09,6.30),(.15,6.34),(.165,6.44),(.165,6.90),(.165,7.26),(.185,7.34),(.25,7.43),(.36,7.52),(.49,7.59),(.60,7.65),(.62,7.69),(.60,7.725),(.50,7.74)]; wk=lambda z:.168+.100*smo((z-7.26)/.42); X=[(i+q)/5*2-1 for i in range(5) for q in(0,.14,.5,.86)]+[1.]   # flutes, a band at 7.2 ft and the fan above it, as in Rau's photograph
def nr(k): a,b=PR[max(0,k-1)],PR[min(len(PR)-1,k+1)]; l=math.hypot(b[0]-a[0],b[1]-a[1]); return (b[1]-a[1])/l,-(b[0]-a[0])/l
G_=[[(x*wk(z),d-nr(k)[0]*f,z-nr(k)[1]*f) for k,(d,z) in enumerate(PR)] for x,f in((x,.024 if j%4==2 else .0) for j,x in enumerate(X))]; grid('mould',G_,[[(0,0)]*len(PR)]*len(X)); [grid('mould',[[(s*wk(z),0.,z),(s*wk(z),d,z)] for d,z in PR],[[(0,0)]*2]*len(PR)) for s in(-1,1)]; quad('mould',[(-.268,.02,7.74),(.268,.02,7.74),(.268,.50,7.74),(-.268,.50,7.74)],[(0,0)]*4)
box('mould',-.195,.195,0.,.200,7.17,7.265); [ball('mould',(x,.205,7.218),(.017,.012,.024),n=4,m=6) for x in np.linspace(-.17,.17,8)]
lathe('bronze',[(.11,7.735),(.11,7.765),(.085,7.80),(.080,7.90),(.100,7.98),(.150,8.03),(.195,8.07),(.210,8.10),(.200,8.125),(.155,8.16),(.110,8.20),(.075,8.25),(.050,8.31),(.035,8.36),(.046,8.385),(.044,8.41),(.022,8.43),(.012,8.47),(0,8.52)],(0,.32,0),16); [ball('bronze',(.213*math.cos(t),.32+.213*math.sin(t),8.10),(.019,.019,.019),n=3,m=6) for t in np.arange(-1,10)*pi/8]   # beaded bell with its spire, half of it in the wall
def shade(q,n=8):   # cut glass, ribbed, narrow at the neck, widest in the upper half and rounded in again to a scalloped rim
    pr=[(.050,.0,.2),(.064,.05,.5),(.093,.12,1),(.125,.20,1),(.146,.275,1),(.150,.325,1),(.137,.375,1),(.108,.412,1),(.086,.428,1)]; s=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pr,pr[1:])])]/.52; k=n*4; T=np.arange(k+1)*2*pi/k; grid('cut',[[(q[0]+r*(1+.045*f*math.cos(n*t))*math.cos(t),q[1]+r*(1+.045*f*math.cos(n*t))*math.sin(t),q[2]+v+(.014*math.cos(n*t) if i==len(pr)-1 else 0)) for i,(r,v,f) in enumerate(pr)] for t in T],[[(j/4,min(1.,x)) for x in s] for j in range(k+1)])
for a,q in((-1,(-.55,1.12,7.835)),(1,(.55,1.12,7.835)),(0,(0,1.49,7.48))):   # places of the three glasses from the lines of sight of Rau's and the Library of Congress photograph, which meet within .02 ft
    p=crom([(a*.07,.42,7.95),(a*.17,.55,8.00),(a*.27,.70,7.94),(a*.31,.80,7.78),(a*.38,.91,7.655),(a*.47,1.02,7.625),(a*.54,1.11,7.65),(a*.55,1.12,7.70)],4) if a else crom([(0,.42,7.93),(0,.60,8.00),(0,.82,7.90),(0,.98,7.60),(0,1.14,7.37),(0,1.33,7.28),(0,1.47,7.31),(0,1.49,7.36)],4); tube('bronze',p,.021,6); lathe('bronze',[(.016,-.20),(.036,-.155),(.056,-.085),(.066,-.045),(.044,-.030),(.112,-.013),(.118,.004),(.098,.014),(.056,.018)],q,12); shade(q)
lathe('bronze',[(0,-.29),(.012,-.275),(.026,-.245),(.014,-.215),(.030,-.185),(.022,-.15)],(0,1.49,7.48),8)
GRP[0]='main'; ANG=lambda F,u:(lambda p,q:math.degrees(math.atan2(-(q[0]-p[0]),q[1]-p[1])))(F(u,0,0),F(u,0,1.))
SCO=[(F3,5.45,.46)]+[(F7,u,.68) for u in UM[::-1]]
def sconces(SC):
    for F,u,hw in SC:
        p=F(u,0,0); INST.setdefault('sconce',[]).append((p[0],p[1],0.,ANG(F,u))); LMP.append((F,u)); lamp(*F(u,7.72,1.75),32,(1,.80,.56),.2); niche(F,u)
def niche(F,u):   # the hollow behind a lamp, lined with slanting laths, its edge bound with a lath
    G=CG(F); cz=lambda d:ZC+(ZT-ZC)*math.sin(math.acos(max(-1.,1-d/CD))); f=np.linspace(0,pi/2,9); H=[(.84,CD),(.84,1.35)]+[(.30+.54*math.cos(t)**.8,.80-.50*math.sin(t)**.8) for t in np.linspace(0,pi/2-1e-9,10)]; H=[(-a,b) for a,b in H]+[(a,b) for a,b in H[::-1]]; l=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(H,H[1:])])]; l-=l[len(l)//2]
    grid('diag',[[F(u+a,cz(b)+(NTP-cz(b))*k/3,b) for k in range(4)] for a,b in H],[[(x/1.273,(cz(b)+(NTP-cz(b))*k/3)/1.273) for k in range(4)] for x,(a,b) in zip(l,H)]); add('mould',[F(u+a,NTP,b) for a,b in H],[tuple(range(len(H)))],[[(0,0)]*len(H)])
    E=[(a,sof(cz(b))) for a,b in H]; strip('lath',G,[(u+a,s) for a,s in E],.036,.020,1.); Q=np.array([(u+a,s) for a,s in E]); T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]*.036; [grid('lath',[[G(*(q+k*m),0.),G(*(q+k*m),.020)] for q,m in zip(Q,N)],[[(0,0)]*2]*len(Q)) for k in(-1,1)]
# ---------------- palms: fluted copper urns on green ribbed consoles before the forward mirrors
PO=[(0.,0,0),(.20,0,0),(.225,.04,0),(.17,.10,0),(.09,.16,0),(.085,.22,0),(.14,.27,0),(.27,.36,1),(.315,.55,1),(.325,.95,1),(.335,1.0,0),(.39,1.04,0),(.40,1.10,0),(.355,1.11,0),(.32,1.02,0)]
# half of an eight-sided bracket, dark green, its foot set back to the wall, and on it the urn: slotted all round in two rows, beads under the rim (Rau and the press photograph)
def octa(m,prof,n=8,fl=0.): k=1 if not fl else 6; grid(m,[[(r*(1-(fl*math.sin(pi*j/k)**.7 if f else 0))/math.cos(pi/n)*math.cos(t),(.47 if z>1.18 else .47-.24*(1-max(0.,z-.31)/.88)**1.3)+r*(1-(fl*math.sin(pi*j/k)**.7 if f else 0))/math.cos(pi/n)*math.sin(t),z) for r,z,f in prof] for i in range(n) for j in range(k) for t in[(i+.5+j/k)*2*pi/n]]+[[(r/math.cos(pi/n)*math.cos(pi/n),(.47 if z>1.18 else .47-.24*(1-max(0.,z-.31)/.88)**1.3)+r/math.cos(pi/n)*math.sin(pi/n),z) for r,z,f in prof]],[[(0,0)]*len(prof)]*(n*k+1))
def potted(name,fr,sd):
    GRP[0]='i_'+name
    octa('brack',[(.135,.31,0),(.140,.40,1),(.155,.58,1),(.205,.80,1),(.300,1.00,1),(.430,1.19,1)],fl=.17); octa('brack',[(0,1.185,0),(.445,1.19,0),(.465,1.215,0),(.465,1.345,0),(.445,1.375,0),(0,1.376,0)]); octa('white',[(.165,0,0),(.165,.26,0),(.150,.30,0),(0,.31,0)])
    UR=[(0,0),(.205,0),(.205,.045),(.150,.115),(.085,.165),(.075,.245),(.125,.30),(.30,.355),(.385,.415),(.402,.455),(.385,.49),(.386,.77),(.404,.785),(.404,.82),(.390,.835),(.398,1.10),(.420,1.125),(.420,1.20),(.468,1.245),(.495,1.27),(.495,1.31),(.445,1.32),(.415,1.25)]; lathe('copper',UR,(0,.47,1.376),32); N_u=26
    for z0_,z1_,r in((.515,.745,.3885),(.86,1.075,.3955)): [quad('dark',[(r*math.cos(t+q),.47+r*math.sin(t+q),1.376+z) for q,z in((-.055,z0_),(.055,z0_),(.055,z1_),(-.055,z1_))],[(0,0)]*4) for t in np.arange(N_u)*2*pi/N_u]
    [ball('copper',(.428*math.cos(t),.47+.428*math.sin(t),1.376+1.163),(.020,.020,.024),n=4,m=6) for t in np.arange(N_u)*2*pi/N_u]; lathe('soil',[(.43,2.62),(0,2.65)],(0,.47,0),14); kentia(0,.47,2.62,0,0,sd,fr=[(a,r,t*PH,l) for a,r,t,l in fr]); GRP[0]='main'
FA=[(2.75,.80,3.15,.80),(.22,1.70,3.05,.92),(1.5,.95,3.72,.86),(2.35,1.05,2.45,.70),(.9,1.30,2.65,.76),(2.0,.70,3.45,.78)]; FB=[(2.85,1.45,3.65,.88),(.30,1.10,3.05,.80),(1.6,1.05,3.35,.84),(2.4,1.30,2.55,.72),(.75,1.05,2.35,.66),(3.05,1.00,2.85,.72)]; potted('palmc',FA,5); potted('palmd',FB,6)   # fronds after the two palms in Rau's photograph; PH: the starboard ones are lower
def palms(F,U,k0=0):   # the two palms by turns, k0 = which first
    for k,u in enumerate(U,k0): p=F(u,0,0); INST.setdefault(('palmc','palmd')[k%2],[]).append((p[0],p[1],0.,ANG(F,u)))
# ---------------- furniture: which chair had which shape follows the photographs only roughly
def put(n,x,y,dx,dy,tw=0.): INST.setdefault(n,[]).append((x,y,0.,math.degrees(math.atan2(-dx,dy))+tw))
for lo in(False,True):
    boxseat('chairq',lo); boxseat('chairv',lo,mid=True,c0=2.92,c1=2.80,cuts=(.14,.40)); boxseat('chairw',lo,a=1.08,c0=4.0,c1=3.86,arm=2.16,high=True); tub('chairu',lo); boxseat('settleb',lo,a=2.8,c0=3.10,c1=2.90,arm=2.06,cuts=(.295,.372),humps=3); boxseat('settlef',lo,a=2.62,c0=2.74,c1=2.70,arm=2.0,cuts=(.36,.44),mid=True); ctable('q',2.8,2.8,True,lo); ctable('sq',2.0,2.0,False,lo); ctable('b',2.0,3.1,False,lo); ctable('f',2.4,1.5,False,lo); GRP[0]='i_tableq'+('~' if lo else ''); lathe('nickel',[(1.385,2.365),(1.425,2.365),(1.432,2.39),(1.425,2.418),(1.37,2.418)],(0,0,0),16 if lo else 44); GRP[0]='main'
def seated():   # when every piece has its place
    for n_,b in dict(chairq=[(-1.08,1.08,-1.0,.92,0,1.5),(-1.08,1.08,-1.05,-.7,1.5,2.9)],chairv=[(-1.08,1.08,-1.0,.92,0,1.5),(-1.08,1.08,-1.05,-.7,1.5,2.9)],chairu=[(-1.1,1.1,-1.05,.8,0,1.5),(-1.1,1.1,-1.1,-.7,1.5,2.6)],chairw=[(-1.12,1.12,-1.0,.92,0,1.5),(-1.12,1.12,-1.05,-.6,1.5,3.9)],settleb=[(-2.9,2.9,-1.0,.92,0,1.5),(-2.9,2.9,-1.05,-.7,1.5,3.)],settlef=[(-2.72,2.72,-1.0,.92,0,1.5),(-2.72,2.72,-1.05,-.7,1.5,2.7)],tableq=[(-1.4,1.4,-1.4,1.4,0,2.4)],tablesq=[(-1.,1.,-1.,1.,0,2.4)],tableb=[(-1.,1.,-1.55,1.55,0,2.4)],tablef=[(-1.2,1.2,-.75,.75,0,2.4)],palmc=[(-.42,.42,0,.9,0,2.5)],palmd=[(-.42,.42,0,.9,0,2.5)],palme=[(-.42,.42,0,.9,0,2.5)]).items():
        if n_ in INST: solid(n_,b)
    for n_ in('chairq','chairv','chairu'): INST[n_].sort(key=lambda p:math.hypot(p[0]+22.,p[1]+345.))   # all copies take the light of the first one: let it stand in the open
    for k in[k for k in ACC if k[0][:2]=='i_' and k[0][2:].rstrip('~') not in INST]: del ACC[k]
    print('SEATS',{k:len(v) for k,v in INST.items()})
# ---------------- backing behind the walls and over the ceiling, so no daylight creeps in at the joints
[quad('dark',[(*p,-.2),(*q,-.2),(*q,9.4),(*p,9.4)],[(0,0)]*4) for p,q in(((XI+.62,YA-.35),(XI+.62,YF+.34)),*((((XI+.62,YF+.32),(GAP[1],YF+.32)),((GAP[0],YF+.32),(XO-1.3,YF+.32))) if GAP else (((XI+.62,YF+.32),(XO-1.3,YF+.32)),)))]; P=[(XI+.62,YF+.26),(XO-1.3,YF+.26),(XO-1.3,-331.6),(XB-1.3,-335.9),(XB-1.3,-347.9),(XO-1.3,-352.4),(XO-1.3,-358.2),(XI+.62,-358.2)]; [add('dark',[(x,y,z) for x,y in P],[tuple(range(8))],[[(0,0)]*8]) for z in(-.12,9.0)]
# ---------------- outside: the covered promenade and the open deck abaft, rail, sea
sh('plank',lambda u,v,d:(u,v,-.02),-46.3,-36.42,-372.,-312.,uv=(0,1.24,0,2.5),st=5,nv=5); sh('plank',lambda u,v,d:(u,v,-.02),-36.42,-14.,-372.,-358.27,uv=(0,2.8,0,.57),st=6,nv=2); sh('white',lambda u,v,d:(u,v,8.95),-46.3,-36.42,-359.,-312.,st=5,nv=5); [box('white',-46.3,-36.4,y-.12,y+.12,8.55,8.95) for y in np.arange(-357,-312,4.6)]; box('white',-46.35,-45.95,-359,-312,8.35,8.95)
for z in(.55,1.25,1.95,2.65): tube('white',[(-46.1,y,z) for y in np.arange(-372,-311.9,6.)],.045,6)
box('rail',-46.32,-45.88,-372,-312,3.36,3.50); [tube('white',[(-46.1,y,0),(-46.1,y,3.4)],.06,6) for y in np.arange(-371.6,-312,4.6)]; [tube('white',[(-46.1,y,3.4),(-46.1,y,8.6)],.10,8) for y in np.arange(-357.8,-312,9.2)]; [tube('white',[(x,-371.9,z) for x in np.arange(-46.1,-14,6.)],.045,6) for z in(.55,1.25,1.95,2.65)]; box('rail',-46.3,-14,-372.1,-371.7,3.36,3.50); [tube('white',[(x,-371.9,0),(x,-371.9,3.4)],.06,6) for x in np.arange(-46.1,-14,4.6)]
sh('white',lambda u,v,d:(-32.36,u,v),-331.,-312.,0,8.95,st=5,nv=2)
# ---------------- light: day through the bay and the way out, low sun from the port quarter, every lamp lit
lamp(-21.3,-358.75,4.2,250,(.86,.93,1.),8.2,'AREA',h=6.8,to=(-21.3,-344.,2.6)); [lamp(*F(c,4.7,-1.30),e,(.86,.93,1.),w,'AREA',h=5.6,to=F(c,3.4,9)) for F,c,e,w in((F3,2.70,115,3.4),(F3,8.20,115,3.4),(F2,CW2,85,2.8),(F4,CW4,85,2.8),(F6,2.05,64,2.5))]; lamp(0,0,50,3.2,(1,.90,.76),.01,'SUN',to=(.62*50,.7*50,50-.42*50))
CLP=[(-10.45,-328.0),(-32.0,-328.0),(-32.0,-331.75),(-36.0,-336.05),(-36.0,-347.75),(-32.0,-352.25),(-32.0,-358.1),(-10.45,-358.1)]
def inr(x,y,m): return x<XI-m and x>(XF+m if y>PG[2][1] else XO+m if y<-351.87 else XB+m if -347.37<y<-336.45 else (XF+(XB-XF)*(-332.15-y)/4.3 if y>-336.45 else XB+(XO-XB)*(-347.37-y)/4.5)+m*1.36) and YA+m<y<YF-m
EYES=[(x,y,z) for x in(-33.2,-29.4,-25.2,-20.8,-18.4,-15.2,-12.5) for y in np.arange(-356.4,-328.6,3.) for z in(1.15,3.2,5.4,7.3) if inr(x,y,1.2)]+[(-41,y,z) for y in(-368,-350,-335,-318) for z in(1.6,5.)]+[(x,-365,4.) for x in(-38,-28,-20)]
cam=lambda x,y,z,yaw,pitch,fov:((x,y,z),(x-10*math.sin(yaw)*math.cos(pitch),y+10*math.cos(yaw)*math.cos(pitch),z+10*math.sin(pitch)),fov)
def lobby(F,a,b,h,D,col,k):   # bake only: a lit box behind a doorway in place of the space beyond, F(u,v,d) with d away from this room (after rooms/officers.py)
    global _m3
    def build():
        import bpy
        V=[F(u,v,d) for d in(.02,D) for u,v in((a,-.05),(b,-.05),(b,h),(a,h))]; m=bpy.data.meshes.new('lobby'); m.from_pydata(V,[],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); t=bpy.data.materials.new('lobby'); t.use_nodes=True; n=t.node_tree; e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(*col,1.); e.inputs[1].default_value=k; n.links.new(e.outputs[0],next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]); m.materials.append(t); bpy.context.scene.collection.objects.link(bpy.data.objects.new('lobby',m))
    import kit; old=kit._material; once=[]
    def _m3(mn,T):
        if not once: once.append(1); build()
        return old(mn,T)
    kit._material=_m3
def turn_over():   # port side drawing to starboard: x changes its sign, the faces their direction. The sun stays where it is
    for (g,m),a in ACC.items():
        if g=='main': a['v']=[v*np.array((-1.,1.,1.)) for v in a['v']]; a['f']=[f[::-1] for f in a['f']]; a['uv']=[list(u)[::-1] for u in a['uv']]
    for k in INST: INST[k]=[(-p[0],p[1],p[2],-p[3]) for p in INST[k]]
    for i,(kd,x,y,z,e,c,r,k) in enumerate(LIGHTS):
        if kd!='SUN': LIGHTS[i]=(kd,-x,y,z,e,c,r,{**k,'to':(-k['to'][0],*k['to'][1:])} if 'to' in k else k)
def plain_uv():
    for (g,m),a in ACC.items():
        if not M[m]['tex'] and not M[m]['nrm']: a['uv']=[[(0.,0.)]*len(f) for f in a['f']]
EX=dict(sky=((.75,.86,1.),.9),res=3072,exposure=1.0,sharp=30,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-50.5),fog=['#c3d3e0',.00052]))
