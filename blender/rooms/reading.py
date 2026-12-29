"""First class reading and writing room, A Deck. Ship frame (x to starboard, y to the bow, feet), z = 0 at A Deck.
Size and furniture: The Shipbuilder, June 1911, printed p. 77, Fig. 80 (plan) and Fig. 81 (drawing). Walls, ornament and furniture measured
from William H. Rau's photograph of Olympic's room, 1911 (Library of Congress), and a second 1911 photograph. Sources and grades: research/rooms/reading.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
pi=math.pi; rs=np.random.default_rng(11); HC=12.25
XP,XS,YA,YC,YF,XR=-28.,10.3,-102.5,-75.7,-61.9,-10.3      # port wall, starboard wall, after wall, wall along the boiler casing, forward wall of the recess, starboard side of the recess
YS0,YW0,YW1,YS1=-74.60,-74.35,-73.20,-72.95; AC,C0,C1=-19.15,-24.77,-13.53      # recess screen: after faces of the side bays and of the arch, forward faces; middle of the arch, inner edges of the side bays
CX,BW,BY=-9.96,5.74,-101.56                               # chimney breast: centre, half width, face
BC,BR=(-15.03,-89.35),16.47; B0,B1=-99.5,-79.2            # bow: centre and radius of the curve, where it springs from the port wall
DR=(-84.55,-81.4,7.65)                                    # door in the starboard wall
bx_=lambda y,d=0.:BC[0]-(BR-d)*math.cos(math.asin((y-BC[1])/BR)); by_=lambda y,d=0.:BC[1]+(BR-d)/BR*(y-BC[1])
BOW=[(bx_(y),y) for y in np.linspace(B0,B1,13)]
claim('A',[(XP,YA),(XS,YA),(XS,YC),(XR,YC),(XR,YF),(XP,YF)]+[(round(x,2),round(y,2)) for x,y in BOW[::-2]])
portal(WX(XS,-1),DR[0],DR[1],DR[2],'deckA')
# ------------------------------------------------ materials
P_=lambda k,**q:dict(k=k,**q)
mat('white',(.80,.79,.755),.75,lm=True,web=P_('paint')); mat('wm',(.80,.79,.755),.62,web=P_('paint',cut=1.6)); mat('orn',tex='rd_orn.jpg',nrm='rd_orn_n.png',rough=.62,ns=1.,bakecol=(.74,.73,.695),web=P_('paint',cut=1.6)); mat('ceil',(.80,.79,.765),.7,lm=True,web=P_('paint'))
mat('rose',tex='rd_rose.png',nrm='rd_rose_n.png',rough=.6,ns=1.,alpha=True,two=True,bakecol=(.75,.74,.71),web=P_('paint')); mat('carpet',tex='rd_carpet.jpg',rough=.95,lm=True,bakecol=(.31,.175,.175),web=P_('pile')); mat('stair',tex='rd_carpet.jpg',rough=.95,bakecol=(.32,.105,.11),web=P_('pile',cut=.9))
mat('mahog',tex='rd_mahog.jpg',rough=.17,bakecol=(.10,.036,.018),web=P_('varnish',cut=1.2)); mat('mah',(.105,.036,.017),.16,web=P_('varnish',cut=1.6)); mat('mahd',(.050,.018,.010),.2,web=P_('varnish'))
mat('floral',tex='rd_floral.jpg',rough=.62,bakecol=(.55,.49,.33),web=P_('cloth',cut=.7)); mat('laurel',tex='rd_laurel.jpg',rough=.42,bakecol=(.60,.56,.41),web=P_('cloth',cut=.7)); mat('velvet',tex='rd_velvet.jpg',nrm='rd_velvet_n.png',rough=.8,ns=.6,bakecol=(.112,.216,.191),web=P_('cloth',cut=.7)); mat('cord',tex='rd_cord.jpg',rough=.7,bakecol=(.50,.43,.25),web=P_('cloth',cut=3)); mat('trim',tex='rd_trim.png',rough=.8,alpha=True,two=True,bakecol=(.22,.29,.24),web=P_('cloth'))
mat('tcloth',tex='rd_cloth.jpg',rough=.8,two=True,bakecol=(.66,.59,.47),web=P_('linen',cut=.8)); mat('tlace',tex='rd_lace.png',rough=.8,alpha=True,two=True,bakecol=(.60,.50,.42),web=P_('linen')); mat('rug',tex='rd_rug.jpg',nrm='rd_velvet_n.png',ns=.3,rough=.95,bakecol=(.12,.07,.06),web=P_('pile',cut=1.))
mat('curt',tex='rd_curt.jpg',rough=.55,two=True,bakecol=(.54,.20,.22),web=P_('cloth',cut=.9)); mat('grille',tex='rd_grille.jpg',rough=.42,bakecol=(.045,.030,.017),web=P_('iron',cut=2.4)); mat('bronze',(.15,.095,.048),.38,.8,web=P_('metal')); mat('seam',(.10,.030,.032),.95,web=P_('pile')); mat('ruche',(.11,.016,.016),.8,web=P_('cloth')); mat('glassy',(.55,.60,.58),.05,web=P_('glass')); mat('teak',(.30,.17,.08),.35,web=P_('varnish')); mat('wside',(.80,.80,.78),.5,web=P_('paint',cut=4.)); mat('wglass',(.05,.06,.065),.06,web=P_('glass')); mat('blind',(.62,.60,.52),.8); mat('plank',tex='d_plank.jpg',nrm='d_plank_n.png',rough=.72,ns=.7,bakecol=(.45,.36,.26),web=dict(cut=4.)); mat('inlay',tex='rd_inlay.jpg',rough=.2,bakecol=(.17,.07,.035),web=P_('varnish')); mat('gilt',(.60,.40,.17),.30,1.,web=P_('metal')); mat('brass',(.70,.50,.22),.22,1.,web=P_('metal')); mat('copper',(.62,.285,.145),.27,1.,web=P_('metal')); mat('iron',(.022,.021,.021),.55,web=P_('iron'))
mat('marble',tex='rd_marble.jpg',rough=.12,bakecol=(.12,.05,.04),web=P_('stone')); mat('brick',tex='rd_brick.jpg',nrm='rd_brick_n.png',rough=.18,ns=.8,bakecol=(.24,.085,.05),web=P_('glaze')); mat('coal',(.030,.012,.008),.12,web=P_('glass')); mat('fire',(1,.30,.06),.9,emit=1.6,web=dict(fire=1))
mat('ogilt',(.52,.345,.135),.36,1.,web=P_('metal')); mat('dialp',tex='rd_dial.png',rough=.30,web=P_('varnish')); mat('ember',(.90,.105,.018),.34,emit=1.15,web=dict(fire=1)); mat('mirror',(.66,.67,.66),.02,1.,web=P_('mirror')); mat('bowl',tex='rd_bowl.jpg',rough=.3,emit=1.35,two=True,web=dict(glow=False)); mat('bulb',(1,.84,.62),.4,emit=6.); mat('shade',(.39,.056,.043),.7,emit=1.25,two=True,web=dict(glow=False)); mat('ivory',(.72,.68,.56),.4,web=P_('stone')); mat('small',tex='rd_small.jpg',rough=.7,two=True,bakecol=(.70,.66,.56),web=P_('linen')); mat('dial',tex='rd_small.jpg',rough=.35,bakecol=(.70,.66,.56),web=P_('glass'))
mat('pane',(.8,.8,.8),.02,web=dict(clear=1)); mat('soil',(.03,.02,.014),.95); mat('urn',(.040,.026,.018),.3,web=P_('stone')); mat('frond',tex='rd_frond.png',rough=.5,alpha=True,two=True,bakecol=(.10,.18,.07)); mat('stem',(.07,.13,.03),.6); mat('dark',(.012,.011,.011),.8)
for k_ in('mah','mahog','mahd','floral','laurel','velvet','cord','gilt','brass','stem','urn','ivory','glassy','ruche','inlay','ogilt'): M[k_]['two']=True
# ------------------------------------------------ helpers
LOW=[False]; tube_,lathe_,ball_,grid_=tube,lathe,ball,grid     # while LOW is set the same furniture is drawn plainer, for the distance
def thin(n): return list(range(n)) if n<=5 else sorted({*range(0,n,2),n-1})
def grid(m,P,UV,g=None,flip=False):
    if LOW[0]: i,j=thin(len(P)),thin(len(P[0])); P=[[P[a][b] for b in j] for a in i]; UV=[[UV[a][b] for b in j] for a in i]
    grid_(m,P,UV,g,flip)
def tube(m,pts,r,seg=6,g=None,flat=None,cap=True):
    if LOW[0]: k=thin(len(pts)); r=np.broadcast_to(r,(len(pts),))[k]; pts=[pts[i] for i in k]; seg=max(3,seg//2)
    tube_(m,pts,r,seg,g,flat,cap)
def lathe(m,prof,c,seg=24,g=None,mod=None,uv=None): lathe_(m,[prof[i] for i in thin(len(prof))] if LOW[0] else prof,c,max(6,seg//3) if LOW[0] else seg,g,None if LOW[0] else mod,uv)
def ball(M_,c,r,g=None,n=6,m=8,rot=None): ball_(M_,c,r,g,3 if LOW[0] else n,5 if LOW[0] else m,rot)
def both(f,n,*a,**k): f(n,*a,**k); LOW[0]=True; f(n+'~',*a,**k); LOW[0]=False
J=json.load(open('tex/rd_orn.json')); HN=np.clip(np.load('tex/rd_orn_h.npy').astype('f4'),0,1.2)
def bx(n): x,y,w,h=J[n]; return x/2048,(x+w)/2048,1-(y+h-.5)/2048,1-(y+.5)/2048     # left, right, bottom, top in the sheet
def cum(P): return np.r_[0,np.cumsum([math.dist(P[i],P[i+1]) for i in range(len(P)-1)])]
def strip(n,F,a,b,prof,mid=None,ph=0.,m='orn',cuts=(),per=6.):
    """carved band along a wall. prof: (v,d) from the lower edge up. mid: the pattern is mirrored there"""
    l,r,bo,to=bx(n); s=cum(prof); s=s/s[-1]; us=sorted({a,b,*[c for c in cuts if a<c<b],*([mid] if mid is not None and a<mid<b else [])}); U=lambda u:(abs(u-mid) if mid is not None else u-a)/per+ph
    grid(m,[[F(u,v,d) for v,d in prof] for u in us],[[(U(u),bo+(to-bo)*t) for t in s] for u in us])
def mitre(P,closed):   # inward (left of travel) offset vectors along a path on the floor
    return -offs([(*p,0) for p in P],closed)
# which way mouldings look: known when they are drawn, so it is not left to the vote (a narrow edge in a corner is hardly ever hit by a ray)
TURN=[]; _ring,_slab=ring,slab
def ring(m,F,P,prof,*a,**k): c0=CID[0]; _ring(m,F,P,prof,*a,**k); D=np.subtract(F(*P[0],1.),F(*P[0],0.)); TURN.extend((c,D) for c in range(c0,CID[0]))
def slab(m,F,u0,u1,v0,v1,d0,d1,**k): c0=CID[0]; _slab(m,F,u0,u1,v0,v1,d0,d1,**k); C=F((u0+u1)/2,(v0+v1)/2,(d0+d1)/2); TURN.extend((c,('from',C)) for c in range(c0,CID[0]))
def fr(m,F,u0,u1,v0,v1,d=0.): c0=CID[0]; rect(m,F,u0,u1,v0,v1,d); TURN.append((c0,np.subtract(F(u0,v0,1.),F(u0,v0,0.))))
def turn_all():
    W=dict(TURN); S={}
    for k,a in ACC.items():
        if not a['f']: continue
        V=np.concatenate(a['v'])
        for f,c in zip(a['f'],a['c']):
            if c in W: q=V[list(f)]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); w=W[c]; S[c]=S.get(c,0.)+float(n@(q.mean(0)-np.asarray(w[1],float) if isinstance(w[0],str) else np.asarray(w,float)))
    for a in ACC.values():
        for i,c in enumerate(a['c']):
            if S.get(c,0.)<-1e-7: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
    KEEP.update(c for c,v in S.items() if abs(v)>1e-7)
def run(P,prof,n=None,m='wm',closed=False,z=0.,skip=(),mirror=False,ph=0.,per=6.,vr=None):
    """moulding round the room: P is the wall line with the room on its left, prof (v,d) from the bottom up. n: carved strip from the sheet"""
    N=mitre(P,closed); k=len(P); s=cum(prof); bo,to=vr or ((0,s[-1]/2) if n is None else bx(n)[2:]); L=0
    for i in range(k if closed else k-1):
        j=(i+1)%k; p,q=np.array(P[i]),np.array(P[j]); l=float(np.linalg.norm(q-p)); t=(q-p)/l
        if i not in skip:
            G=[];U=[]
            for w in((0,.5,1) if mirror else (0,1)):
                b=p+(q-p)*w; nn=N[i] if w==0 else N[j] if w==1 else np.array([-t[1],t[0]]); G.append([(*(b+nn*d),v+z) for v,d in prof]); U.append([((abs(w-.5)*l if mirror else L+w*l)/per+ph,bo+(to-bo)*x/s[-1]) for x in s])
            TURN.append((CID[0],np.array([-t[1],t[0],0.]))); grid(m if n is None else 'orn',G,U)
        L+=l
def ringt(n,F,P,prof,m='orn',per=6.): c0=CID[0]; ringt_(n,F,P,prof,m,per); D=np.subtract(F(*P[0],1.),F(*P[0],0.)); TURN.extend((c,D) for c in range(c0,CID[0]))
def ringt_(n,F,P,prof,m='orn',per=6.):
    """carved moulding round an outline (counter-clockwise), prof (inset,d) from the outer edge in"""
    p=np.asarray(P,float); d=np.roll(p,-1,0)-p; d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.c_[-d[:,1],d[:,0]]; a=np.roll(N,1,0); mm=a+N; mm/=np.linalg.norm(mm,axis=1,keepdims=True); mm/=np.clip((mm*N).sum(1),.3,1)[:,None]; bo,to=bx(n)[2:]; s=cum(prof); s=s/s[-1]; L=0
    for i in range(len(p)):
        j=(i+1)%len(p); l=float(np.linalg.norm(p[j]-p[i])); grid(m,[[F(*(p[k]+mm[k]*q),h) for q,h in prof] for k in(i,j)],[[((L+w)/per,to+(bo-to)*x) for x in s] for w in(0,l)]); L+=l
def carve(n,F,rect_,depth,st=10,flipu=False,base=.004,m='orn',lift=None):
    """modelled ornament from the sheet: a net pushed out by its height, flat parts left away"""
    x,y,w,h=J[n]; u0,u1,v0,v1=rect_; H=cv(HN[y:y+h,x:x+w],st); a,b=H.shape; X=np.linspace(0,1,b); Y=np.linspace(1,0,a); V=[];U=[]; l,r,bo,to=bx(n)
    for j in range(a):
        for i in range(b): s=1-X[i] if flipu else X[i]; u,v=u0+(u1-u0)*s,v0+(v1-v0)*Y[j]; V.append(F(u,v,base+depth*H[j,i]+(lift(u,v) if lift else 0))); U.append((l+(r-l)*X[i],bo+(to-bo)*Y[j]))
    Fc=[(j*b+i,j*b+i+1,(j+1)*b+i+1,(j+1)*b+i) for j in range(a-1) for i in range(b-1) if H[j:j+2,i:i+2].max()>.05]
    if Fc: add(m,V,Fc,[[U[k] for k in f] for f in Fc])
def cv(H,st):   # block maximum mixed with the mean, so thin stems survive
    h,w=H.shape; a,b=max(3,round(h/st)),max(3,round(w/st)); o=np.zeros((a,b),'f4')
    for j in range(a):
        for i in range(b): y=int(j*(h-1)/(a-1)); x=int(i*(w-1)/(b-1)); q=H[max(0,y-st//2):y+st//2+1,max(0,x-st//2):x+st//2+1]; o[j,i]=.5*q.max()+.5*q.mean()
    return o
def leaf_(m,F,u,v,l,an,w=.08,d=.05,n=5):
    c,s=math.cos(an),math.sin(an); grid(m,[[F(u+(q*l)*c-p*w*math.sin(pi*min(1,q*.92+.08))*s,v+(q*l)*s+p*w*math.sin(pi*min(1,q*.92+.08))*c,d*(1-p*p)*(1.2-q*.7)+.012) for p in(-1,-.4,0,.4,1)] for q in np.linspace(0,1,n+1)],[[(0,0)]*5]*(n+1))
def scroll(m,F,u,v,r,t0,s=1,turn=1.35,w=.05,d=.05,n=14,seg=6): T=np.linspace(0,1,n+1); tube(m,[F(u+s*r*(1-.82*t)*math.cos(t0+turn*2*pi*t),v+r*(1-.82*t)*math.sin(t0+turn*2*pi*t),d) for t in T],[w*(1.15-.5*t) for t in T],seg)
def fab(m,G,sc=(1.8,1.5),off=(0.,0.),cu=False,swap=False):
    """cloth laid on a net of points: the pattern keeps its real size, U along the first index, V along the second. cu: centre the pattern on the middle row"""
    G=np.asarray(G,float); a=np.linalg.norm(np.diff(G,axis=0),axis=2).mean(1); b=np.linalg.norm(np.diff(G,axis=1),axis=2).mean(0); A=np.r_[0,np.cumsum(a)]; B=np.r_[0,np.cumsum(b)]
    if cu: A=A-A[-1]/2
    U=[[(y/sc[0]+off[0],x/sc[1]+off[1]) if swap else (x/sc[0]+off[0],y/sc[1]+off[1]) for y in B] for x in A]; grid(m,G,U)
def cordt(P,r=.017,seg=5,closed=False):   # twisted cord
    P=np.asarray(P,float); 
    if closed: P=np.r_[P,P[:1]]
    L=cum(P); n=len(P); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; u=np.cross(T[0],(.31,.17,.93)); u/=np.linalg.norm(u); G=[]
    for i in range(n): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-9; w=np.cross(T[i],u); G.append([P[i]+r*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,seg+1)])
    grid('cord',G,[[(l/.075,j/seg*2) for j in range(seg+1)] for l in L],flip=True)
def pbox(m,x0,x1,y0,y1,z0,z1,**k): box(m,x0,x1,y0,y1,z0,z1,**k)
def eared(a,b,c,e,ear=.16,eh=1.25,bw=1.1,bh=.17,tw=0,th=0):
    """outline of a frame with ears: a..b is the width at the ears, below them it steps in by `ear`; the middle of the foot is raised by bh; the middle of the head lowered by th"""
    return [(a+ear,c),(a+ear+bw,c),(a+ear+bw,c+bh),(b-ear-bw,c+bh),(b-ear-bw,c),(b-ear,c),(b-ear,e-eh),(b,e-eh),(b,e)]+([(b-tw,e),(b-tw,e-th),(a+tw,e-th),(a+tw,e)] if th else [])+[(a,e),(a,e-eh),(a+ear,e-eh)]
def carved(F,P):   # the leaf-carved frame moulding
    ring('wm',F,P,[(0,0),(0,.05),(.03,.062),(.045,.045)]); ringt('frame',F,P,[(.045,.045),(.095,.09),(.15,.08),(.19,.035)]); ring('wm',F,P,[(.19,.035),(.205,.04),(.225,.0)])
def bead(F,P,w=.07,d=.045): ring('wm',F,P,[(0,0),(.012,d*.8),(w*.5,d),(w*.8,d*.55),(w,0)])
def rosette(F,u,v,s=.23): slab('wm',F,u-s,u+s,v-s,v+s,0,.03); l,r,bo,to=bx('rosette'); quad('orn',[F(*q,.034) for q in R(u-s+.02,u+s-.02,v-s+.02,v+s-.02)],R(l,r,bo,to))
def pan(F,a,b,z0=3.28,z1=10.2):   # full wall panel with ears and corner rosettes, as on every wall (Rau)
    carved(F,eared(a,b,z0,z1)); i,j=a+.60,b-.60; Q=[(i,z0+.55),(j,z0+.55),(j,z1-1.04),(j-.46,z1-1.04),(j-.46,z1-.46),(i+.46,z1-.46),(i+.46,z1-1.04),(i,z1-1.04)]; bead(F,Q); [rosette(F,u,z1-.66,.21) for u in(i+.13,j-.13)]
def narrow(F,c,w=.52,z0=3.28,z1=10.15): bead(F,R(c-w,c+w,z0,z1),.09,.055); bead(F,R(c-w+.11,c+w-.11,z0+.11,z1-.11),.04,.025)
def splain(F,a,b,z0,z1): carved(F,R(a,b,z0,z1))
# ------------------------------------------------ walls
FA,FS,FC,FP=WY(YA,1),WX(XS,-1),WY(YC,-1),WX(XP,1); FB=WY(BY,1); RF,RS_,RP=WY(YF,-1),WX(XR,-1),WX(XP,1); SA,SF,AA,AF=WY(YS0,-1),WY(YS1,1),WY(YW0,-1),WY(YW1,1)
PX=XP+.36; FQ=WX(PX,1); PE=(WY(B0,1),WY(B1,-1))     # the wall beside the bow and the two narrow piers that end it
FO=lambda y,v,d:(bx_(y,d),by_(y,d),v)     # the bow: u is y on the wall line, d towards the room
def cw(m,y0,y1,z0,z1,d=0.,sc=(4.,2.)): n=max(1,round(abs(y1-y0)/.9)); Y=np.linspace(y0,y1,n+1); grid(m,[[FO(y,z,d) for z in(z0,z1)] for y in Y],[[(y/sc[0],z/sc[1]) for z in(z0,z1)] for y in Y])
WF=(-22.95,-14.95); ZW0,ZW1=3.42,11.25; ROWS=(5.05,6.68,8.31,9.94,10.28)   # forward window of the recess; sill and head of every window; glazing bars and transom
rect('white',FA,XP,CX-BW,0,HC); rect('white',FA,CX+BW,XS,0,HC); wallr('white',FB,CX-BW,CX+BW,0,HC,[(CX-2.47,CX+2.47,0,3.70)]); [rect('white',WX(CX+s*BW,s),YA,BY,0,HC) for s in(-1,1)]
wallr('white',FS,YA,YC,0,HC,[(DR[0],DR[1],0,DR[2])]); rect('white',FC,XR,XS,0,HC); rect('white',WX(XR,-1),YC,YS0,0,HC); rect('white',FQ,YA,B0,0,HC); rect('white',FQ,B1,YS0,0,HC); [fr('wm',G_,XP,PX,*q) for G_ in PE for q in((0,2.93),(2.93,3.02),(10.38,10.67),(11.56,HC))]
rect('white',RP,YS1,YF,0,HC); wallr('white',RF,XP,XR,0,HC,[(*WF,ZW0,ZW1)]); rect('white',RS_,YS1,YF,0,HC)
LI=[(-98.2,-94.15,4,(2,)),(-93.46,-85.84,6,(2,4)),(-85.16,-81.0,4,(2,))]   # lights of the bow: from, to, panes across, thicker bars
cw('white',B0,B1,0,ZW0); cw('wm',B0,B1,ZW1,11.44); cw('white',B0,B1,11.44,HC); [cw('white',a,b,ZW0,ZW1) for a,b in((B0,LI[0][0]),(LI[0][1],LI[1][0]),(LI[1][1],LI[2][0]),(LI[2][1],B1))]
# ------------------------------------------------ the screen between room and recess, after Robert Welch's photograph: side bays standing a little forward, a column on a dado-high wall each side, a wide flattened arch
AW,SPR,RIS=4.66,9.72,1.43; E0,E1=AC-4.25,AC+4.25; SB=[(XP+C0)/2,(C1+XR)/2]; HO,ZO0,ZO1,ZO2=.78,3.17,6.89,7.03; RZ,RR=8.42,.73
def lining(m,F,P,d0,d1): Q=list(P)+[P[0]]; L=cum(Q); grid(m,[[F(*p,d0),F(*p,d1)] for p in Q],[[(l/4,0),(l/4,.3)] for l in L])
circ=lambda c,r,n=28:[(c+r*math.cos(t),RZ+r*math.sin(t)) for t in np.linspace(0,2*pi,n+1)][:-1]
for F,st in((SA,13),(SF,22)):
    for (a,b),c in zip(((XP,C0),(C1,XR)),SB):
        z0,z1=7.3,9.6; wallr('white',F,a,b,0,z0,[(c-HO,c+HO,ZO0,ZO1),(c-.42,c+.42,ZO1-.01,ZO2)]); rect('white',F,a,b,z1,HC); ci=circ(c,RR)
        for i in range(len(ci)):   # wall round the circle
            def out(p): dx,dz=p[0]-c,p[1]-RZ; k=min([(b-c)/dx if dx>1e-6 else (a-c)/dx if dx<-1e-6 else 9e9,(z1-RZ)/dz if dz>1e-6 else (z0-RZ)/dz if dz<-1e-6 else 9e9]); return (c+dx*k,RZ+dz*k)
            p,q=ci[i],ci[(i+1)%len(ci)]; P_o,Q_o=out(p),out(q); E=[p,P_o]
            if abs(P_o[0]-Q_o[0])>1e-6 and abs(P_o[1]-Q_o[1])>1e-6: E.append((b if p[0]+q[0]>2*c else a,z1 if p[1]+q[1]>2*RZ else z0))
            E+=[Q_o,q]; add('white',[F(*e,0) for e in E],[tuple(range(len(E)))],[[(e[0]/4,e[1]/2) for e in E]])
        carved(F,[(c-1.005,2.95),(c+1.005,2.95),(c+1.005,6.2),(c+1.125,6.2),(c+1.125,7.12),(c+.55,7.12),(c+.55,7.26),(c-.55,7.26),(c-.55,7.12),(c-1.125,7.12),(c-1.125,6.2),(c-1.005,6.2)])
        ring('wm',F,ci,[(-.30,0),(-.30,.05),(-.27,.08),(-.24,.06)]); ringt('frame',F,ci,[(-.24,.06),(-.18,.11),(-.11,.10),(-.06,.05)]); ring('wm',F,ci,[(-.06,.05),(-.03,.06),(0,.03),(0,-.05)])
        [carve('drop',F,(c+s*1.30-.25,c+s*1.30+.25,8.02,10.42),.17,st,flipu=s>0) for s in(-1,1)]; carve('swag',F,(c-1.15,c+1.15,9.50,10.36),.14,st)
for c in SB:
    lining('wm',SA,[(c-HO,ZO0),(c+HO,ZO0),(c+HO,ZO1),(c+.42,ZO1),(c+.42,ZO2),(c-.42,ZO2),(c-.42,ZO1),(c-HO,ZO1)],0,YS0-YS1); lining('wm',SA,circ(c,RR),0,YS0-YS1); m_=-.82; rect('pane',SA,c-HO,c+HO,ZO0,ZO1,m_); rect('pane',SA,c-.42,c+.42,ZO1,ZO2,m_); poly('pane',SA,circ(c,RR),m_)
    [ring('wm',lambda u,v,d,s=s:SA(u,v,m_+s*d),R(c-HO,c+HO,ZO0,ZO1),[(0,0),(0,.05),(.05,.04),(.05,0)]) for s in(-1,1)]
    for k in(-2,-1,0,1):   # square leading in the round light: four thin bars each way and a ring, as in Welch's photograph
        o=(k+.5)*.285; h=math.sqrt(RR**2-o*o); [slab('iron',SA,*q,m_-.022,m_+.022) for q in((c+o-.017,c+o+.017,RZ-h,RZ+h),(c-h,c+h,RZ+o-.017,RZ+o+.017))]
    [ring('iron',lambda u,v,d,s=s:SA(u,v,m_+s*d),circ(c,RR),[(0,0),(0,.03),(.024,.026),(.026,0)]) for s in(-1,1)]
def arc_(n=32): T=np.linspace(pi,0,n+1); return np.array([(AC+AW*math.cos(t),SPR+RIS*max(0.,1-abs(math.cos(t))**2.3)**.476) for t in T])
A=arc_(); An=np.gradient(A,axis=0); An=np.c_[-An[:,1],An[:,0]]; An/=np.linalg.norm(An,axis=1,keepdims=True); An[0]=(-1,0); An[-1]=(1,0); La=cum(A); bo_,to_=bx('frame')[2:]
grid('wm',[[(x,YW0,z),(x,YW1,z)] for x,z in A],[[(l/4,0),(l/4,.5)] for l in La])
for F in(AA,AF):
    Q_=[tuple(p+n*.40) for p,n in zip(A,An)]; T_=[(C0,9.2),(Q_[0][0]-.001,9.2)]+Q_+[(Q_[-1][0]+.001,9.2),(C1,9.2)]; grid('white',[[F(x,z,0),F(x,11.66,0)] for x,z in T_],[[(x/4,z/2),(x/4,11.66/2)] for x,z in T_])     # only what one sees: from the outer edge of the arch moulding to the cornice. What lies behind them is dark and would show as a stain
    for m,pr in(('wm',[(0,0),(0,.05),(.11,.05),(.12,.075),(.14,.08)]),('orn',[(.14,.08),(.22,.13),(.31,.125),(.37,.06)]),('wm',[(.37,.06),(.39,.08),(.42,.07),(.42,0)])):
        grid(m,[[F(*(p+n*k),d) for k,d in pr] for p,n in zip(A,An)],[[(abs(l-La[-1]/2)/6,bo_+(to_-bo_)*j/(len(pr)-1)) for j in range(len(pr))] for l in La])
def prism(m,P,z0,z1,caps=(1,1),sc=2.): n=len(P); add(m,[(*p,z) for z in(z0,z1) for p in P],[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+([tuple(range(n,2*n))] if caps[1] else [])+([tuple(range(n))[::-1]] if caps[0] else []),[[(0,z0/sc),(.1,z0/sc),(.1,z1/sc),(0,z1/sc)]]*n+[[(p[0]/sc,p[1]/sc) for p in P]]*sum(map(bool,caps)))
def capital(x,y,z,rn,h,ab,m='wm',seg=24):
    """angular Ionic capital: four corner scrolls, eggs between them, a flower on each face and a string of husks"""
    lathe(m,[(rn,-.06),(rn+.028,-.045),(rn+.028,-.015),(rn,0),(rn*1.01,h*.22),(rn*1.16,h*.42),(rn*1.30,h*.56),(rn*1.26,h*.66)],(x,y,z),seg*2,mod=lambda a,k:1+(.05*max(0,math.cos(a*12)) if k in(5,6) else 0))
    for i in range(4):
        t=pi/4+i*pi/2; c,s=math.cos(t),math.sin(t); rv=h*.21; R0=ab*1.17; zv=h*.52
        for e in(-1,1): tube(m,[(x+c*(R0+rv*k*math.cos(q))-s*e*.055,y+s*(R0+rv*k*math.cos(q))+c*e*.055,z+zv+rv*k*math.sin(q)) for q,k in [(pi*.75-j*pi/5,1-.082*j) for j in range(11)]],[.034*(1.05-.055*j) for j in range(11)],5)
        grid(m,[[(x+c*(R0+rv*.96*math.cos(q))-s*w,y+s*(R0+rv*.96*math.cos(q))+c*w,z+zv+rv*.96*math.sin(q)) for w in(-.075,0,.075)] for q in np.linspace(0,2*pi,13)],[[(0,0)]*3]*13); [ball(m,(x+c*R0-s*e*.07,y+s*R0+c*e*.07,z+zv),(.035,.035,.035),n=4,m=6) for e in(-1,1)]
        grid(m,[[(x+c*q-s*w,y+s*q+c*w,z+v) for w in(-.075,.075)] for q,v in((rn*1.05,h*.60),(ab*.9,h*.80),(R0-rv*.55,h*.76))],[[(0,0)]*2]*3)
        t=i*pi/2; c,s=math.cos(t),math.sin(t); f=lambda u,v,d:(x+c*d-s*u,y+s*d+c*u,z+v); k=ab*.86; ball(m,f(0,h*.82,k),(.05,.05,.05),n=4,m=6); [ball(m,f(.055*math.cos(a),h*.82+.055*math.sin(a),k-.01),(.034,.034,.034),n=3,m=5) for a in np.linspace(0,2*pi,6)[:-1]]
        G=[f(u,h*(.40-.30*(1-(u/(ab*.62))**2)),rn*1.24+.02+.10*(abs(u)/ab)) for u in np.linspace(-ab*.62,ab*.62,11)]; tube(m,G,[.012+.026*math.sin(pi*(j%2)/1.) if 0 else (.034 if j%2 else .016) for j in range(11)],5)
    P=[]
    for i in range(4):
        t=i*pi/2; c,s=math.cos(t),math.sin(t); [P.append((x+c*(ab*(.86+.14*q*q))-s*ab*q*.90,y+s*(ab*(.86+.14*q*q))+c*ab*q*.90)) for q in(-1,-.55,0,.55,1)]
    prism(m,P,z+h*.88,z+h,(0,1)); I_=[(x+(a-x)*.95,y+(b-y)*.95) for a,b in P]; KEEP.add(CID[0]); add(m,[(*q,z+h*.88) for q in P+I_],[(i,i+len(P),(i+1)%len(P)+len(P),(i+1)%len(P)) for i in range(len(P))],[[(0,0)]*4]*len(P))     # the thin edge under the abacus has its own faces, or it takes the dark of the bell
    prism(m,[(x+(a-x)*.95,y+(b-y)*.95) for a,b in P],z+h*.82,z+h*.88,(1,0))
YM=(YW0+YW1)/2
for s,C_,E_ in((-1,C0,E0),(1,C1,E1)):
    [rect('white',F,*sorted((C_,E_)),0,2.9) for F in(AA,AF)]; rect('white',WX(E_,-s),YW0,YW1,0,2.9); rect('wm',lambda u,v,d:(u,v,2.899),*sorted((C_,E_)),YW0,YW1); F=WX(C_,-s); rect('white',F,YS0,YS1,0,HC)
    slab('wm',F,-74.28,-73.27,2.9,9.2,0,.07); ring('wm',F,R(-74.15,-73.40,3.45,8.75),[(0,.07),(.03,.10),(.06,.075),(.085,.035)]); rect('wm',F,-74.10,-73.45,3.50,8.70,.036)
    for z0,z1,g in((2.9,3.02,.07),(3.02,3.10,.05),(3.10,3.16,.025),(8.93,8.99,.025),(8.99,9.07,.05),(9.07,9.2,.075)): slab('wm',F,-74.28-g,-73.27+g,z0,z1,0,.07+g)
    x=AC+s*4.90; box('wm',x-.40,x+.40,YM-.40,YM+.40,2.9,2.99); lathe('wm',[(.385,2.99),(.40,3.03),(.385,3.075),(.352,3.09),(.345,3.13),(.37,3.155),(.375,3.185),(.35,3.215),(.335,3.23),(.33,3.30),(.332,5.0),(.32,6.8),(.295,8.60)],(x,YM,0),28); capital(x,YM,8.62,.29,.58,.43)
    xi=AC+s*4.58; P=[(C_,YW1),(xi,YW1),(xi,YW0),(C_,YW0)] if s<0 else [(C_,YW0),(xi,YW0),(xi,YW1),(C_,YW1)]; rect('wm',lambda u,v,d:(u,v,9.201),*sorted((C_,xi)),YW0,YW1); [rect('wm',q,*sorted((C_,xi)),9.2,9.42) for q in(AA,AF)]; rect('wm',WX(xi,-s),YW0,YW1,9.2,9.42)
    run(P,[(9.40,.0),(9.405,.03),(9.43,.035)]); run(P,[(9.43,.035),(9.50,.075),(9.58,.115)],'leaf'); run(P,[(9.58,.115),(9.59,.145),(9.66,.15),(9.72,.17),(9.722,0)])
# ------------------------------------------------ mouldings round the room
SK=[(0,.10),(.53,.10),(.56,.085),(.64,.075),(.70,.035),(.77,.02),(.77,0)]; RL=[(2.70,.10),(2.73,.135),(2.80,.165),(2.86,.165),(2.90,.14),(2.90,0)]; RLF=[(2.55,.015),(2.62,.045),(2.70,.10)]
GRa=[(0,.13),(.60,.13)]; GRb=[(.60,.13),(.60,.09)]; GRc=[(.60,.09),(.64,.085),(.70,.045),(.77,.02),(.77,0)]      # dark pierced heating grille with a white moulding over it
arcP=[(bx_(y),y) for y in np.linspace(B1,B0,13)]
W1=[(XS,-80.8),(XS,YC),(XR,YC),(XR,YS0),(C1,YS0),(C1,YW0),(E1,YW0),(E1,YW1),(C1,YW1),(C1,YS1),(XR,YS1),(XR,YF),(XP,YF),(XP,YS1),(C0,YS1),(C0,YW1),(E0,YW1),(E0,YW0),(C0,YW0),(C0,YS0),(PX,YS0),(PX,B1)]+arcP+[(PX,B0),(PX,YA),(CX-BW,YA),(CX-BW,BY),(CX-3.30,BY)]
W3=[(CX+3.30,BY),(CX+BW,BY),(CX+BW,YA),(XS,YA),(XS,-85.1)]; G1={1,11,*range(22,34)}; G3={2}
for P,gs in((W1,G1),(W3,G3)):
    al=set(range(len(P)-1)); run(P,SK,skip=gs); run(P,RL); run(P,RLF,'leaf'); run(P,GRa,m='grille',skip=al-gs,per=3.6,vr=(0,1)); run(P,GRb,m='bronze',skip=al-gs); run(P,GRc,skip=al-gs)
RING=[(XS,YA),(XS,YC),(XR,YC),(XR,YS0),(C1,YS0),(C1,YW0),(C0,YW0),(C0,YS0),(PX,YS0),(PX,B1)]+arcP+[(PX,B0),(PX,YA),(CX-BW,YA),(CX-BW,BY),(CX+BW,BY),(CX+BW,YA)]; bow=tuple(range(10,22))
AST=[(10.49,0),(10.50,.05),(10.55,.075),(10.60,.06),(10.64,.05),(10.66,.03)]; FRZ=[(10.66,.03),(10.74,.115),(10.90,.175),(11.10,.20),(11.32,.18),(11.48,.12),(11.58,.05)]; FIL=[(11.58,.05),(11.60,.10),(11.66,.12),(11.71,.14)]; LEAF=[(11.71,.14),(11.80,.18),(11.93,.27),(12.01,.35)]; TOP=[(12.01,.35),(12.02,.40),(12.08,.41),(12.13,.46),(12.19,.52),(12.25,.545)]
R2=[(XR,YS1),(XR,YF),(WF[1]+.44,YF),(WF[0]-.44,YF),(XP,YF),(XP,YS1),(C0,YS1),(C0,YW1),(C1,YW1),(C1,YS1)]      # inside the recess
for P,sk in((RING,(5,)+bow),(R2,(2,7))): run(P,FIL,closed=True); run(P,TOP,closed=True); run(P,LEAF,'corn',closed=True,mirror=True); run(P,AST,closed=True,skip=sk); run(P,FRZ,'frieze',closed=True,skip=sk+((9,22) if P is RING else ()),mirror=True)
for P,i in((RING,5),(R2,7)): p,q=P[i],P[i+1]; run([p,q],[(11.555,0),(11.56,.045),(11.58,.05)])
run(arcP,[(11.40,0),(11.42,.05),(11.50,.05),(11.58,.05)])
for F in PE:   # the piers: the cushion frieze is cut square and shows its carved end over a small cap
    E=[(XP,10.66),(PX+.03,10.66),(PX+.115,10.74),(PX+.175,10.90),(PX+.20,11.10),(PX+.18,11.32),(PX+.12,11.48),(PX+.05,11.58),(XP,11.58)]; add('wm',[F(x,z,.004) for x,z in E],[tuple(range(len(E)))],[[(0,0)]*len(E)]); c=(XP+.255,11.12); q=np.linspace(0,2*pi,25)
    tube('wm',[F(c[0]+.225*math.cos(t),c[1]+.375*math.sin(t),.012) for t in q],.016,5,cap=False); f=lambda u,v,d:F(c[0]+u,c[1]+v,.008+d); [scroll('wm',f,k*.04,k*.15,.11,k*pi/2,1,1.35,.020,.014,12,5) for k in(-1,1)]; [leaf_('wm',f,.0,k*.02,.20,k*pi/2+t,.045,.02) for k in(-1,1) for t in(-.6,.5)]
    slab('wm',F,XP,PX,3.0,10.40,0,.045)
# ------------------------------------------------ wall panels (Rau and Welch)
[pan(FS,a,b) for a,b in((-80.42,-76.24),(-89.86,-85.40),(-95.85,-91.45),(-102.3,-97.58))]; [narrow(FS,c,.50) for c in(-90.65,-96.70)]
[pan(FA,a,b) for a,b in((3.92,8.88),(-2.53,2.36))]; [narrow(FA,c) for c in(9.62,3.10,-3.28,-16.35,-22.45)]; [pan(FA,a,b) for a,b in((-21.80,-17.05),(-27.75,-23.18))]
[pan(FC,a,b) for a,b in((-8.42,-4.08),(-2.53,2.36),(3.92,8.88))]; [narrow(FC,c,w) for c,w in((-9.22,.48),(-3.28,.5),(3.10,.5),(9.62,.5))]
pan(RF,-27.70,-23.62); pan(RF,-14.30,-10.55); [(pan(F,-72.62,-68.32),narrow(F,-67.42,.5),pan(F,-66.52,-62.22)) for F in(RS_,RP)]; narrow(FQ,-76.90,.62); narrow(FQ,-101.0,.62)
[splain(FB,CX+s*4.49-.89,CX+s*4.49+.89,3.24,10.19) for s in(-1,1)]   # RAU, flattened with research/flatwall.py
# ------------------------------------------------ chimney breast: overmantel, mirror, clock
P=eared(CX-3.32,CX+3.32,5.43,10.10,.18,1.22,1.05,.15,1.02,.15); carved(FB,P); i,j=CX-2.80,CX+2.80; bead(FB,[(i,5.97),(j,5.97),(j,9.08),(j-.50,9.08),(j-.50,9.55),(i+.50,9.55),(i+.50,9.08),(i,9.08)]); [rosette(FB,CX+s*2.73,9.52,.235) for s in(-1,1)]
carve('crest',FB,(CX-1.89,CX+1.89,9.93,10.31),.13,9); [carve('drop',FB,(CX+s*2.40-.37,CX+s*2.40+.37,7.02,9.07),.20,11,flipu=s>0) for s in(-1,1)]; carve('swag',FB,(CX-2.18,CX+2.18,8.23,9.20),.17,11)
MZ=7.69
def oval(a,b,n=48,k=0.): return [(CX+(a+k)*math.cos(t),MZ+(b+k)*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
def oring(m,a,b,prof,n=48): grid(m,[[FB(CX+(a+r)*math.cos(t),MZ+(b+r)*math.sin(t),d) for r,d in prof] for t in np.linspace(0,2*pi,n+1)],[[(t*a/2.4,r) for r,d in prof] for t in np.linspace(0,2*pi,n+1)])
poly('mirror',FB,oval(1.20,.85),.10); grid('mirror',[[FB(CX+a*math.cos(t),MZ+b*math.sin(t),d) for a,b,d in((1.24,.89,.13),(1.52,1.13,.09))] for t in np.linspace(0,2*pi,49)],[[(0,0)]*2]*49)
oring('ogilt',1.19,.84,[(-.03,.10),(0,.16),(.05,.185),(.09,.16),(.10,.12)]); oring('ogilt',1.47,1.07,[(0,.09),(.02,.17),(.08,.21),(.12,.18)]); oring('ogilt',1.47,1.07,[(.22,.17),(.235,.10),(.235,0)])
n=420; grid('ogilt',[[FB(CX+(1.60+rr*math.cos(p))*math.cos(t),MZ+(1.255+rr*math.cos(p))*math.sin(t),.115+rr*math.sin(p)) for p in np.linspace(pi,-.25,8) for rr in(.052*(1+.17*math.sin(70*t+p*2.2)),)] for t in np.linspace(0,2*pi,n+1)],[[(0,0)]*8]*(n+1))   # rope edge
for i in range(8): t=i*pi/4; F=lambda u,v,d,t=t:FB(CX+1.36*math.cos(t)+u,MZ+.99*math.sin(t)+v,d); grid('ogilt',[[F(r*.11*math.cos(a),r*.145*math.sin(a),h+.012*math.cos(a*8)*(r>.4)) for r,h in((1,.09),(.9,.17),(.55,.19),(.4,.215),(0,.23))] for a in np.linspace(0,2*pi,17)],[[(0,0)]*5]*17)
def rl(m,c,Z):   # square stack that changes size with height: Z=(z, half width, half depth)
    x,y,z=c; K=((-1,-1),(1,-1),(1,1),(-1,1))
    for k in range(4): (a,b),(e,f)=K[k],K[(k+1)%4]; grid(m,[[(x+a*w,y+b*d,z+h) for h,w,d in Z],[(x+e*w,y+f*d,z+h) for h,w,d in Z]],[[(0,0)]*len(Z)]*2)
    add(m,[(x+a*Z[-1][1],y+b*Z[-1][2],z+Z[-1][0]) for a,b in K],[(0,1,2,3)],[[(0,0)]*4])
def pine(c,h,r):   # pineapple finial
    lathe('brass',[(0,0),(r*.75,0),(r*.80,h*.07),(r*.42,h*.16),(r*.36,h*.24),(r*.75,h*.33),(r*1.02,h*.48),(r*.98,h*.62),(r*.74,h*.80),(r*.36,h*.94),(0,h)],c,16,mod=lambda a,k:1+(.09*math.cos(8*a+(pi if k%2 else 0)) if 4<k<10 else 0))
def clock(x,y,z):
    """bracket clock (RAU, flattened): 1.28 ft wide over the feet, .56 deep, 1.62 high. Brass columns at the front corners, three pineapples, bell top, silvered hour ring on a brass plate, brass-framed panels in the sides"""
    W,D=.44,.185; c=(x,y,z); F=lambda u,v,e:(x+u,y+D+e,z+v)
    for sx in(-1,1):
        for sy in(-1,1): rl('mah',(x+sx*.49,y+sy*(D+.0),z),[(0,.15,.105),(.13,.15,.105),(.13,.135,.09),(.16,.135,.09),(.21,.105,.07),(.285,.095,.06)])
    rl('mah',c,[(.05,.40,.20),(.13,.40,.20),(.16,.47,.215),(.20,.46,.205),(.24,.45,.195),(.29,.45,.195)]); Z_=[(-.36,.14),(-.36,0),(-.30,0),(-.27,.035),(-.20,.045),(-.17,.018),(-.13,.05),(0,.062),(.13,.05),(.17,.018),(.20,.045),(.27,.035),(.30,0),(.36,0),(.36,.14)]; [add('mah',[F(*p,e) for p in Z_],[tuple(range(len(Z_)))],[[(0,0)]*len(Z_)]) for e in(.030,)]
    rl('mah',c,[(.28,W,D),(1.06,W,D)]); rl('mah',c,[(1.05,W,D),(1.07,.465,.195),(1.10,.49,.205),(1.13,.49,.205),(1.13,.46,.20),(1.16,.43,.195),(1.19,.36,.165),(1.22,.31,.145),(1.26,.275,.13),(1.31,.25,.12)])
    rl('mah',c,[(1.305,.255,.125),(1.325,.285,.145),(1.365,.285,.145),(1.385,.265,.13),(1.42,.235,.11),(1.45,.18,.085),(1.465,.09,.045)]); rl('brass',c,[(1.335,.289,.149),(1.352,.289,.149)]); pine((x,y,z+1.46),.165,.046)
    for sx in(-1,1):
        q=(x+sx*.49,y+D,z); lathe('brass',[(.066,.285),(.066,.30),(.052,.315),(.047,.335),(.050,.55),(.044,.855),(.058,.865),(.062,.885),(.050,.90),(.066,.91)],q,18,mod=lambda a,k:1+(.10*math.cos(14*a) if k==7 else 0))
        rl('mah',q,[(.905,.068,.052),(.93,.078,.060),(1.0,.078,.060),(1.005,.092,.072),(1.03,.092,.072),(1.035,.084,.066),(1.06,.084,.066),(1.085,.12,.092),(1.13,.12,.092)]); pine((q[0],q[1],z+1.13),.17,.048)   # none on the back corners (RAU)
        f=lambda u,v,e,sx=sx:(x+sx*(W+e),y+u,z+v); A2=arch(0,.335,.125,.50,10); poly('mahd',f,A2,.004); ring('brass',f,A2,[(-.028,.0),(-.022,.020),(-.008,.024),(0,.016),(.004,.004)]); [leaf_('gilt',f,t*.03,.86,.075,pi/2+t*1.75,.022,.012) for t in(-1,1)]; [ball('gilt',f(0,.80-.04*k,.008),.010,n=3,m=5) for k in range(5)]; leaf_('gilt',f,0,.62,.06,-pi/2,.02,.012)
    A=arch(0,.29,.385,.575,18); poly('mah',F,A,.030); [quad('mah',[F(*p,-.34),F(*q_,-.34),F(*q_,.030),F(*p,.030)],[(0,0)]*4) for p,q_ in zip(A,A[1:]+A[:1])]; A3=arch(0,.30,.30,.51,18)
    add('dialp',[F(*p,.033) for p in A3],[tuple(range(len(A3)))],[[((.30-p[0])/.60,(p[1]-.30)/.81) for p in A3]]); ring('mah',F,A3,[(-.045,.030),(-.038,.052),(-.014,.052),(-.010,.044)]); ring('brass',F,A3,[(-.012,.040),(-.008,.050),(.004,.048),(.010,.033)])
    for a,l,w in((math.radians(2.),.150,.016),(math.radians(24.),.235,.011)):   # hands: a few minutes past twelve, as in the photograph
        g=lambda t,p,e:F(-t*math.sin(a)+p*math.cos(a),.786+t*math.cos(a)+p*math.sin(a),e); add('dark',[g(*q_) for q_ in((-.045,-w*.5,.040),(l*.55,-w*.55,.040),(l*.72,-w*1.5,.040),(l,0,.040),(l*.72,w*1.5,.040),(l*.55,w*.55,.040),(-.045,w*.5,.040))],[tuple(range(7))],[[(0,0)]*7])
    ball('brass',F(0,.786,.043),.014,n=4,m=8)
clock(CX,BY+.44,4.945)
# ------------------------------------------------ chimneypiece
def lft(m,G): grid(m,G,[[(0,0)]*len(G[0])]*len(G))
def shelf(prof,h0,m='wm',n=None,per=6.,ret=0.):   # moulding of the shelf with its returns: prof (v,d), h0 half width at d=0
    P=[(CX+h0,BY),(CX+h0,BY+.001),(CX-h0,BY+.001),(CX-h0,BY)][::-1]
    bo,to=(0,1) if n is None else bx(n)[2:]; s=cum(prof); s=s/s[-1]
    for i,(p,q,nn) in enumerate((((CX-h0,0),(CX+h0,0),(0,1)),((CX+h0,0),(CX+h0,-1),(1,0)),((CX-h0,-1),(CX-h0,0),(-1,0)))):
        if i==0: G=[[(p[0]-d,BY+d+ret,v) for v,d in prof],[(CX,BY+d+ret,v) for v,d in prof],[(q[0]+d,BY+d+ret,v) for v,d in prof]]; U=[[(x/per,bo+(to-bo)*w) for w in s] for x in(h0,0,h0)]
        else: sx=1 if i==1 else -1; G=[[(CX+sx*(h0+d),BY+d+ret,v) for v,d in prof],[(CX+sx*(h0+d),BY,v) for v,d in prof]]; U=[[(x/per,bo+(to-bo)*w) for w in s] for x in(h0,h0+.6)]
        grid(m if n is None else 'orn',G,U)
# measured in RAU, flattened to the wall (research/flatwall.py): the shelf is 7.15 ft wide and .95 deep, the brackets .37 wide, the marble has ears
H0=2.62; shelf([(4.945,0),(4.945,.956),(4.905,.956)],H0); shelf([(4.905,.956),(4.885,.93),(4.795,.835)],H0,n='leaf'); shelf([(4.795,.835),(4.785,.81),(4.675,.81),(4.668,.72)],H0); shelf([(4.668,.72),(4.65,.70),(4.565,.60)],H0,n='leaf'); shelf([(4.565,.60),(4.555,.575),(4.53,.52),(4.53,.30)],H0)
rect('wm',lambda u,v,d:(u,BY+v,4.946),CX-3.57,CX+3.57,0,.95)
FM=lambda u,v,d:(CX+u,BY+d,v)      # chimneypiece frame: u from the middle
for s in(-1,1):   # pilaster strips under the consoles, with a sunk panel
    a,b=sorted((s*2.78,s*3.15)); m_=(a+b)/2; e0,e1=sorted((s*2.60,s*3.22)); slab('wm',FM,e0,e1,0,4.55,0,.36); slab('wm',FM,a,b,0,2.80,.36,.40); slab('wm',FM,min(e0,a)-.03,max(e1,b)+.03,0,.50,0,.44); slab('wm',FM,min(e0,a)-.015,max(e1,b)+.015,.50,.56,0,.42)
    frame('wm',FM,a+.055,b-.055,.72,2.62,[(0,.40),(0,.415),(.018,.415),(.030,.375),(.036,.375)]); rect('wm',FM,a+.091,b-.091,.756,2.584,.376)
    # console: a double scroll with a fluted front and a string of beads, a roll and an acanthus leaf under it
    C_=crom([(.60,4.55),(.675,4.47),(.715,4.38),(.73,4.25),(.72,4.10),(.68,3.98),(.63,3.87),(.58,3.75),(.51,3.60),(.465,3.45),(.45,3.38)],3); us=[a,a+.03,a+.07,a+.112,a+.15,m_,b-.15,b-.112,b-.07,b-.03,b]; dp=[0,.016,.016,-.018,.010,.004,.010,-.018,.016,.016,0]; lft('wm',[[FM(u,z,d+e) for d,z in C_] for u,e in zip(us,dp)])
    for u in(a,b):
        add('wm',[FM(u,z,d) for d,z in C_]+[FM(u,3.38,.34),FM(u,4.55,.34)],[tuple(range(len(C_)+2))],[[(0,0)]*(len(C_)+2)]); f=lambda p,q,d,u=u:(CX+u+(1 if u==max(a,b) else -1)*d,BY+p,q); scroll('wm',f,.545,4.31,.165,0,-1,1.6,.022,.0,18,5); scroll('wm',f,.425,3.50,.055,pi,1,1.2,.014,.0,12,4)
    for j in range(17): t=j/16; ball('wm',FM(m_,*(lambda d,z:(z,d+.010))(*C_[int(2+t*(len(C_)-6))])),.017,n=4,m=6)
    X_=np.linspace(a-.035,b+.035,13); tube('wm',[FM(u,3.31,.475) for u in X_],[.055,.080,.086,.080,.066,.080,.088,.080,.066,.080,.086,.080,.055],10)
    F=lambda u,v,d,c=m_:FM(c+u,v,.40+d); lft('wm',[[F(p*w*.9,z,e*(1-.45*p*p)+.01) for p in(-1,-.6,-.2,.2,.6,1)] for z,w,e in((3.25,.16,.10),(3.14,.175,.13),(3.03,.165,.125),(2.93,.13,.095),(2.85,.085,.065),(2.79,.025,.03))]); [leaf_('wm',F,p*.085,3.20,.36,-pi/2+p*.22,.05,.13) for p in(-1,0,1)]
slab('wm',FM,-2.62,2.62,3.92,4.55,0,.30); slab('wm',FM,-.76,.76,3.95,4.53,.30,.38); carve('tablet',FM,(-.71,.71,4.0,4.48),.12,9,base=.384)
# leaf moulding round the marble, with ears at the head, and a rope inside it
OP=[(-2.62,-.3),(2.62,-.3),(2.62,3.08),(2.75,3.08),(2.75,3.93),(-2.75,3.93),(-2.75,3.08),(-2.62,3.08)]
ring('wm',FM,OP,[(0,.28),(0,.375),(.022,.385),(.034,.365)]); ringt('shell',FM,OP,[(.034,.365),(.07,.395),(.13,.375),(.165,.335)]); ring('wm',FM,OP,[(.165,.335),(.175,.33),(.21,.33),(.21,.17)])
def rope(m,p,q,r=.022,tw=11.,n=None,seg=6):
    p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); t=(q-p)/L; u=np.cross(t,(.3,.2,.9)); u/=np.linalg.norm(u); w=np.cross(t,u); n=n or max(2,int(L*26)); G=[[p+(q-p)*i/n+r*(1+.22*math.cos(2*(a-L*tw*i/n)))*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,seg+1)] for i in range(n+1)]; lft(m,G)
RP_=[(2.43,0),(2.43,3.27),(2.56,3.27),(2.56,3.74),(-2.56,3.74),(-2.56,3.27),(-2.43,3.27),(-2.43,0)]; [rope('wm',FM(*p,.335),FM(*q_,.335)) for p,q_ in zip(RP_,RP_[1:])]
# marble slips, brick cheeks and back, fire
rm=lambda u0,u1,v0,v1,d,**k:rect('marble',FM,u0,u1,v0,v1,d,sc=(1.7,1.7),**k)
rm(-2.56,2.56,3.28,3.74,.18); [rm(*sorted((s*2.07,s*2.45)),0,3.28,.18) for s in(-1,1)]; jamb('marble',FM,-2.07,2.07,0,3.28,.18,.02)
def brk(p,q,z0,z1): L=math.dist(p,q); quad('brick',[(CX+p[0],BY+p[1],z0),(CX+q[0],BY+q[1],z0),(CX+q[0],BY+q[1],z1),(CX+p[0],BY+p[1],z1)],[(p[0]/1.5+p[1]/1.5,z0/1.5),(p[0]/1.5+p[1]/1.5+L/1.5,z0/1.5),(p[0]/1.5+p[1]/1.5+L/1.5,z1/1.5),(p[0]/1.5+p[1]/1.5,z1/1.5)])
for s in(-1,1): brk((s*2.07,.02),(s*1.55,-.62),0,3.32); brk((s*1.55,-.62),(s*.98,-.62),0,3.32)
brk((-1.0,-.62),(1.0,-.62),2.35,3.32); rect('marble',lambda u,v,d:(CX+u,BY+v,3.31),-2.1,2.1,-.7,.05,sc=(1.7,1.7)); rect('dark',FM,-.98,.98,0,2.4,-1.25); [rect('iron',WX(CX+s*.98,-s),BY-1.25,BY-.62,0,2.4) for s in(-1,1)]; rect('iron',lambda u,v,d:(CX+u,BY+v,2.38),-1.,1.,-1.3,-.6)
# copper hood with its beaten cartouche
def hoodp(u,t): w=1.15+.10*t; dd=.30+.24*t+.10*math.sin(t*pi)*0; e=max(0,1-abs(u)**3.2)**.5; z=3.26-.96*t-(.045*math.cos(u*w*2*pi/.34) if t>.99 else 0); return FM(u*w,z,-.55+dd*(.30+.70*e)*1.55)
lft('copper',[[hoodp(u,t) for t in(0,.15,.35,.6,.8,.93,1.)] for u in np.linspace(-1,1,33)]); tube('copper',[hoodp(u,1.) for u in np.linspace(-1,1,33)],.022,5)
HF=lambda u,v,d:(lambda p:(p[0],p[1]+d,p[2]))(hoodp(u/1.2,(3.26-v)/.96)); x,y,w,h=J['hood']; carve('hood',HF,(-.62,.62,2.42,3.14),.042,8,m='copper',base=.006)
# register grate, coals, firedogs
box('iron',CX-.98,CX-.82,BY-.72,BY-.50,0,2.35); box('iron',CX+.82,CX+.98,BY-.72,BY-.50,0,2.35); box('iron',CX-.98,CX+.98,BY-.72,BY-.50,2.2,2.36); box('iron',CX-.9,CX+.9,BY-1.2,BY-.35,.48,.54); [rod('iron',(CX-.92,BY-.36,z),(CX+.92,BY-.36,z),.026,6) for z in(.60,.80,1.0,1.2)]; [rod('iron',(CX+x,BY-.36,.1),(CX+x,BY-.36,1.28),.04,6) for x in(-.92,.92)]; [ball('brass',(CX+x,BY-.36,1.33),.055) for x in(-.92,.92)]
q=np.random.default_rng(3)
for i in range(74): c=(CX+q.uniform(-.8,.8),BY-q.uniform(.45,1.1),.62+q.uniform(0,.62)*.7); ball('ember' if q.random()<.5 else 'coal',c,(q.uniform(.07,.14),q.uniform(.07,.12),q.uniform(.06,.11)),n=3,m=5)
for s in(-1,1):
    x,y=CX+s*1.42,BY+.02; lathe('brass',[(.0,0),(.17,0),(.17,.05),(.11,.08),(.075,.12),(.075,.66),(.11,.70),(.12,.76),(.07,.80),(.03,.86),(0,.86)],(x,y,0),14,mod=lambda a,k:1+(.10*math.cos(10*a) if k in(4,5) else 0)); f=lambda u,v,d:(x+u,y+d,1.20+v)
    grid('brass',[[f(r*math.cos(a),r*math.sin(a),d) for r,d in((.335,-.02),(.35,.0),(.335,.02),(.31,.0))] for a in np.linspace(0,2*pi,25)],[[(0,0)]*4]*25); ball('brass',(x,y,1.20),(.07,.05,.07),n=5,m=8)
    for k in range(12): a=k*pi/6; [tube('brass',[f(r*math.cos(a+w*b),r*math.sin(a+w*b),.004) for r,b in((.05,0),(.14,.35),(.23,.42),(.32,.10))],.013,4,cap=False) for w in(-1,1)]
# hearth and pierced fender with its brass gallery
rect('marble',lambda u,v,d:(CX+u,BY+v,.03),-3.3,3.3,-.0,1.62,sc=(1.7,1.7)); rect('brick',lambda u,v,d:(CX+u,BY+v,.035),-2.07,2.07,-.72,.05,sc=(1.5,1.5))
FE=[(-3.05,.42),(-3.05,1.36),(-2.90,1.62),(2.90,1.62),(3.05,1.36),(3.05,.42)]; fp=[(CX+u,BY+d,0) for u,d in FE][::-1]
sweep('mahd',fp,[(0,.0),(.10,.0),(.10,.07),(.05,.10),(.04,.13),(-.02,.13)][::1],caps=True); sweep('mahd',fp,[(.02,.13),(.03,.13),(.03,.40),(.02,.40)],caps=False); sweep('brass',fp,[(-.02,.40),(.045,.40),(.055,.425),(.045,.45),(-.02,.45)]); sweep('brass',fp,[(.03,.15),(.045,.155),(.045,.165),(.03,.17)],caps=False)
Lf=cum([p[:2] for p in fp]); 
def onf(s,e=0.): i=min(len(fp)-2,int(np.searchsorted(Lf,s,'right')-1)); t=(s-Lf[i])/(Lf[i+1]-Lf[i]); a,b=np.array(fp[i][:2]),np.array(fp[i+1][:2]); d=(b-a)/np.linalg.norm(b-a); return a+(b-a)*t+np.array([d[1],-d[0]])*e
for s in np.arange(.12,Lf[-1],.20): p=onf(s,.034); tube('brass',[(*onf(s-.075,.034),.27),(*p,.34),(*onf(s+.075,.034),.27),(*p,.20),(*onf(s-.075,.034),.27)],.010,4,cap=False)
for s in np.r_[.06,np.linspace(.9,Lf[-1]-.9,7),Lf[-1]-.06]: p=onf(s); lathe('brass',[(.035,.45),(.022,.48),(.016,.52),(.03,.58),(.034,.63),(.016,.70),(.022,.74)],(*p,0),8)
tube('brass',[(*p[:2],.755) for p in fp],.022,6)
# ------------------------------------------------ floor and ceiling
FL=lambda u,v,d:(u,v,d); CE=lambda u,v,d:(u,v,HC-d)
for m,G,sc in(('carpet',FL,(9.,9.)),('ceil',CE,(4.,2.))):
    rect(m,G,XP,XS,YA,YC,0,sc=sc); rect(m,G,XP,XR,YC,YF,0,sc=sc); Y=np.linspace(B0,B1,13)
    P_=[(bx_(a),a) for a in Y[::-1]]; add(m,[G(*q,0) for q in P_],[tuple(range(len(P_)))],[[(q[0]/sc[0],q[1]/sc[1]) for q in P_]])     # one piece, so that its narrow ends share the light picture
[rect('seam',FL,x-.012,x+.012,YA+.1,-89.55,.012) for x in(-10.05,-9.85)]; [rect('seam',FL,x-.012,x+.012,-88.25,YC-.1,.012) for x in(-10.05,-9.85)]
def rugf(cx,cy,w,h,nx=8,ny=6):   # rug lying on the carpet, knotted cotton ends at both short sides
    X=np.linspace(-w/2,w/2,nx+1); Y=np.linspace(-h/2,h/2,ny+1); grid('rug',[[(cx+x,cy+y,.032) for y in Y] for x in X],[[(x/w+.5,y/h+.5) for y in Y] for x in X])
    for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): quad('rug',[(cx+a[0]*w/2,cy+a[1]*h/2,0),(cx+b[0]*w/2,cy+b[1]*h/2,0),(cx+b[0]*w/2,cy+b[1]*h/2,.032),(cx+a[0]*w/2,cy+a[1]*h/2,.032)],[(.01,.01),(.4,.01),(.4,.02),(.01,.02)])
    for s in(-1,1): x=cx+s*w/2; quad('trim',[(x,cy-h/2,.030),(x,cy+h/2,.030),(x+s*.27,cy+h/2,.014),(x+s*.27,cy-h/2,.014)],[(0,.494),(h/1.2,.494),(h/1.2,.03),(0,.03)])
rugf(-10.4,-97.35,7.2,5.0); rugf(-19.15,-73.2,8.0,5.55)
# reeded lines bound with ribbon, scroll sprays and the ornament round each lamp (Rau)
def reed(P):
    P=np.asarray(P,float); N=offs([(*p,0) for p in P],False); L=cum(P); grid('wm',[[(p[0]+n[0]*u,p[1]+n[1]*u,HC-d) for u,d in((-.10,0),(-.085,.04),(-.05,.022),(-.035,.05),(0,.03),(.035,.05),(.05,.022),(.085,.04),(.10,0))] for p,n in zip(P,N)],[[(0,0)]*9]*len(P))
    for l in np.arange(.45,L[-1],.9):
        i=min(len(P)-2,int(np.searchsorted(L,l,'right')-1)); t=(P[i+1]-P[i])/(L[i+1]-L[i]); c=P[i]+t*(l-L[i]); n=np.array([t[1],-t[0]])
        for s in(-1,1): grid('wm',[[(*(c+n*u*.115+t*(s*u*.09+w)),HC-.062+.05*abs(u)**4) for w in(-.03,.03)] for u in(-1,-.6,0,.6,1)],[[(0,0)]*2]*5)
def rosq(cx,cy,h): quad('rose',[(cx-h,cy-h,HC-.018),(cx+h,cy-h,HC-.018),(cx+h,cy+h,HC-.018),(cx-h,cy+h,HC-.018)],R(0,.5,0,1))
def spray(x,y,dx): w=1.625; quad('rose',[(x,y-w*dx,HC-.02),(x,y+w*dx,HC-.02),(x+dx*3.15,y+w*dx,HC-.02),(x+dx*3.15,y-w*dx,HC-.02)],R(.5,1,0,1))
LS=[(-5.5,-98.3),(5.9,-98.2),(6.0,-79.9),(-5.5,-80.0),(-14.6,-98.4),(-23.9,-98.3),(-14.6,-79.9),(-23.9,-79.9),(-27.4,-89.0),(-23.6,-67.3),(-14.7,-67.3)]; LB=[(.2,-89.1),(-20.1,-89.1)]
[rosq(x,y,2.8) for x,y in LS]; [rosq(x,y,3.8) for x,y in LB]; ya,yb,xe=-95.7,-82.55,2.62
[reed([(x,ya),(x,yb)]) for x in(-7.1,7.6,-12.95)]; [reed([(a,y),(b,y)]) for y in(-100.,-78.3) for a,b in((-5.5+xe,5.9-xe),(-23.9+xe,-14.6-xe))]
bl=lambda y:-15.03-math.sqrt(12.9**2-(y+89.35)**2); [reed([(bl(y),y) for y in np.linspace(a,b,5)]) for a,b in((ya,-91.7),(-86.4,yb))]; spray(-7.1,-89.1,1); spray(7.6,-89.1,-1); spray(-12.95,-89.1,-1)
# ------------------------------------------------ beam and column
SO=lambda u,v,d:(CX+v,u,11.27-d); BM=[(BY,-88.9,-95.2),(-88.9,YC,-82.3)]
for s in(-1,1):
    F=WX(CX+s*.52,s)
    for a,b,mid in BM:
        grid('wm',[[F(u,v,d) for v,d in((11.27,0),(11.275,.03),(11.30,.035),(11.33,.015))] for u in(a,b)],[[(0,0)]*4]*2); strip('fascia',F,a,b,[(11.33,.015),(11.68,.015)],mid=mid,ph=166/2048); grid('wm',[[F(u,v,d) for v,d in((11.68,.015),(11.69,.05),(11.74,.06))] for u in(a,b)],[[(0,0)]*3]*2)
        strip('corn',F,a,b,[(11.74,.06),(11.83,.10),(11.94,.18),(12.04,.28)],mid=mid); grid('wm',[[F(u,v,d) for v,d in((12.04,.28),(12.05,.36),(12.10,.37),(12.16,.45),(12.21,.53),(12.25,.56))] for u in(a,b)],[[(0,0)]*6]*2)
l,r,bo,to=bx('lattice')
for a,b,mid in BM:
    a0,b0=(a+1.0,b-.85) if a==BY else (a+.85,b-1.0); [rect('wm',SO,*q) for q in((a,b,-.52,-.40),(a,b,.40,.52),(a,a0,-.40,.40),(b0,b,-.40,.40),(a0,b0,-.40,-.26),(a0,b0,.26,.40),(a0,a0+.14,-.26,.26),(b0-.14,b0,-.26,.26),(a0+.14,mid-3.55,-.26,.26),(mid-.55,mid+.55,-.26,.26),(mid+3.55,b0-.14,-.26,.26))]
    ring('wm',SO,R(a0,b0,-.40,.40),[(0,0),(.015,.035),(.045,.04),(.07,.0)]); ring('wm',SO,R(a0+.13,b0-.13,-.27,.27),[(0,0),(.015,.02),(.035,.0)]); rosette(SO,mid,0,.27)
    for s in(-1,1): x0,x1=sorted((mid+s*.55,mid+s*3.55)); rect('orn',SO,x0,x1,-.26,.26,.006,uv=(l,l+(r-l)*.5,bo,to)); x0,x1=sorted((mid+s*3.7,mid+s*(3.7+1.45))); [leaf_('wm',SO,mid+s*3.75,0,k,(0 if s>0 else pi)+t,.09,.05) for k,t in((1.3,0),(.7,.28),(.7,-.28),(.45,.6),(.45,-.6))]
def brack(y,s):   # pair of leaf scrolls under each end of the beam; s: which way they stand out
    for c in(CX-.26,CX+.26):
        P=crom([(.86,11.24),(.90,11.10),(.84,10.97),(.70,10.92),(.52,10.86),(.38,10.72),(.31,10.52),(.24,10.34),(.12,10.20),(.02,10.12)],3); W=[(-.215,0),(-.20,.02),(-.11,.0),(-.04,.035),(.04,.035),(.11,0),(.20,.02),(.215,0)]
        grid('wm',[[(c+w,y+s*(d+e),z-e*.4) for d,z in P] for w,e in W],[[(0,0)]*len(P)]*len(W))
        for w in(-.215,.215): add('wm',[(c+w,y+s*d,z) for d,z in P]+[(c+w,y,10.12),(c+w,y,11.24)],[tuple(range(len(P)+2))],[[(0,0)]*(len(P)+2)]); f=lambda u,v,d,w=w:(c+w+(.012 if w>0 else -.012),y+s*u,v); scroll('wm',f,.74,11.09,.13,-.3,1,1.4,.02,0,14,4)
        F=lambda u,v,d:(c+u,y+s*d,v); lft('wm',[[F(p*w,z,e-.05*p*p) for p in(-1,-.5,0,.5,1)] for z,w,e in((10.93,.17,.76),(10.78,.21,.57),(10.60,.20,.47),(10.40,.17,.42),(10.22,.12,.40),(10.10,.03,.44))]); [leaf_('wm',lambda u,v,d:F(u,v,.34+d+(v-10.3)*.35),k*.10,10.86,.40,-pi/2+k*.35,.06,.10) for k in(-1,1)]
brack(BY,1); brack(YC,-1)
CY=-88.9; oc=[(CX+.693*math.cos(pi/8+i*pi/4),CY+.693*math.sin(pi/8+i*pi/4)) for i in range(8)]; prism('wm',oc,0,.42,(1,0)); prism('wm',[(CX+(x-CX)*.95,CY+(y-CY)*.95) for x,y in oc],.42,.46,(1,0))
lathe('wm',[(.60,.46),(.635,.49),(.64,.55),(.60,.60),(.555,.62),(.54,.68),(.565,.73),(.585,.76),(.585,.80),(.56,.835),(.525,.85),(.515,.90),(.50,.98)],(CX,CY,0),36); lathe('wm',[(.50,.98),(.50,1.04),(.50,1.05),(.498,3.4),(.488,6.6),(.455,10.22),(.455,10.24),(.455,10.34)],(CX,CY,0),80,mod=lambda a,k:1-(.055*max(0,math.cos(20*a)) if 2<=k<=5 else 0))
capital(CX,CY,10.40,.44,.87,.68)
def husks(z0,z1,n,r,da=0.):   # drops of husks on the shaft
    for i in range(4):
        t=da+i*pi/2; F=lambda u,v,d,t=t:(CX+(r+d)*math.cos(t)-u*math.sin(t),CY+(r+d)*math.sin(t)+u*math.cos(t),v); H=np.linspace(z0,z1,n+1)
        for j in range(n): w=.075*(1-.55*j/n); h=(H[j+1]-H[j])*1.25; [grid('wm',[[F(q+p*w*k,H[j]+h*e,.02+.03*(1-p*p)*(1-e*.5)) for p in(-1,0,1)] for e,k in((0,.25),(.35,1),(.7,.8),(1,.05))],[[(0,0)]*3]*4) for q in(-w*.8,w*.8,0)]
        ball('wm',F(0,z0+.02 if z1<z0 else z0-.02,.03),.05,n=4,m=6)
husks(10.22,8.75,9,.45,pi/4); husks(3.55,2.2,8,.49,pi/4)
def bell(F,u,v): lathe('brass',[(0,0)],(0,0,0),3) if 0 else None; n=16; T=np.linspace(0,2*pi,n+1)[:-1]; x,y=321.5/1024,1-565.5/1024; add('dial',[F(u+.105*math.cos(t),v+.105*math.sin(t),.022) for t in T],[tuple(range(n))],[[(x+57/1024*math.cos(t),y+57/1024*math.sin(t)) for t in T]]); grid('brass',[[F(u+r*math.cos(t),v+r*math.sin(t),d) for r,d in((.105,.022),(.118,.018),(.122,0))] for t in np.linspace(0,2*pi,n+1)],[[(0,0)]*3]*(n+1))
bell(lambda u,v,d:(CX+u,CY+.49+d,v),0,3.0); bell(FS,-80.0,2.45)
# ------------------------------------------------ windows: white sashes, thick mullions, transom with one clear light above; silk curtains inside the reveal (Welch)
def fq(m,P,U,to):   # a face that looks towards `to`: turned here, not by the vote (thin soffits are hardly ever hit by a ray)
    n=np.cross(np.subtract(P[1],P[0]),np.subtract(P[2],P[0])); KEEP.add(CID[0]); quad(m,P if n@np.asarray(to,float)>0 else P[::-1],U if n@np.asarray(to,float)>0 else U[::-1])
def window(F,a,b,n,thick,wide=True):
    U=np.linspace(a+.05,b-.05,n+1); g=-.36
    for i,(p,q) in enumerate(zip(U,U[1:])):
        quad('pane',[F(p,ZW0,g),F(q,ZW0,g),F(q,ZW1,g),F(p,ZW1,g)],[(0,0)]*4)
        for z,h,d0,d1 in((ROWS[0],.028,-.40,-.32),(ROWS[1],.028,-.40,-.32),(ROWS[2],.028,-.40,-.32),((ROWS[3]+ROWS[4])/2,.17,-.44,-.25),(ROWS[4]+.02,.03,-.42,-.21),(ZW0+.05,.05,-.42,-.28),(ZW1-.04,.04,-.42,-.28)): slab('wm',F,p,q,z-h,z+h,d0,d1)
        for z,k in((ZW0,1),(ZW1,-1)): fq('wm',[F(p if i else a,z,0),F(q if i<n-1 else b,z,0),F(q if i<n-1 else b,z,-.46),F(p if i else a,z,-.46)],[(0,0),(.2,0),(.2,.2),(0,.2)],(0,0,k))
    for i,u in enumerate(U):
        if i in(0,n): slab('wm',F,u-.06,u+.06,ZW0,ZW1,-.44,-.27)
        elif i in thick: slab('wm',F,u-.10,u+.10,ZW0,ZW1,-.45,-.24); [tube('bronze',[F(u-.13*s,z,-.225),F(u+.02*s,z+.03,-.20),F(u+.16*s,z+.10,-.215)],[.016,.014,.02],5) for s,z in((1,9.35),(-1,5.95))]
        else: slab('wm',F,u-.028,u+.028,ZW0,ROWS[3],-.40,-.32)
    for u,k in((a,1),(b,-1)): fq('wm',[F(u,ZW0,0),F(u,ZW0,-.46),F(u,ZW1,-.46),F(u,ZW1,0)],[(0,0),(.1,0),(.1,2),(0,2)],np.subtract(F(u+k*.1,5.,-.2),F(u,5.,-.2)))
for a,b,n,t in LI: window(FO,a,b,n,t)
window(RF,WF[0],WF[1],8,(2,5) if 0 else (3,5)) if 0 else None
def window3(F,a,b):   # the recess window: two panes, three, two
    m=(2.42,5.58); window(F,a,a+m[0],2,()); window(F,a+m[0],a+m[1],3,()); window(F,a+m[1],b,2,())
window3(RF,*WF); ring('wm',RF,R(WF[0]-.42,WF[1]+.42,2.92,ZW1+.31),[(0,0),(0,.07),(.05,.10),(.10,.075),(.13,.05),(.30,.05),(.33,.08),(.38,.085),(.42,.055),(.42,-.02)])
SILL=[(2.90,.0),(2.90,.03),(3.18,.03),(3.22,.05),(3.27,.09),(3.33,.14),(3.38,.18),(3.43,.18),(3.445,.16),(3.445,0)]; run([(bx_(y),y) for y in np.linspace(LI[2][1]+.35,LI[0][0]-.35,11)],SILL)
for c in((LI[0][1]+LI[1][0])/2,(LI[1][1]+LI[2][0])/2):   # piers of the bow: pilaster with a sunk panel, block with a carved scroll
    w=abs(LI[0][1]-LI[1][0])/2; slab('wm',FO,c-w,c+w,3.44,11.40,0,.09); ring('wm',FO,R(c-w+.09,c+w-.09,3.75,10.25),[(0,.09),(.025,.115),(.05,.09),(.07,.055)]); rect('wm',FO,c-w+.15,c+w-.15,3.81,10.19,.057); slab('wm',FO,c-w-.04,c+w+.04,3.44,3.60,0,.13); slab('wm',FO,c-w-.03,c+w+.03,10.55,11.40,.0,.24)
    f=lambda u,v,d:FO(c+u,10.98+v,.24+d); [scroll('wm',f,s*.13,.12,.13,pi if s<0 else 0,-s if 0 else s,1.3,.022,.012,14,5) for s in(-1,1)]; [leaf_('wm',f,0,-.30,.42,pi/2+t,.05,.04) for t in(-.35,0,.35)]
[(slab('wm',FO,*sorted((y,y+k*.42)),3.44,11.40,0,.10),slab('wm',FO,*sorted((y+k*.42,y+k*.62)),3.44,11.40,0,.05),slab('wm',FO,*sorted((y,y+k*.05)),3.44,11.40,.10,.125),slab('wm',FO,*sorted((y+k*.37,y+k*.42)),3.44,11.40,.10,.13)) for y,k in((LI[0][0],-1),(LI[2][1],1))]     # broad architraves at both ends of the bow
def curtain(n,s,w0=1.85):
    """one silk curtain, hung from the head of the window at u=0 (the jamb) and drawn back low with a cord; s: +1 it hangs from the jamb towards +u"""
    GRP[0]=n; zt=5.32; np_=9; nx=82; q=np.random.default_rng(5); ph=q.uniform(-.5,.5,np_+2); am=q.uniform(.8,1.15,np_+2); H=ZW1-.02-zt; D=zt-ZW0-.03
    sm=lambda x,X,Y:float(np.interp(x,*fine(X,Y)))
    WA=((0,.16,.36,.7,1.2,2.2,4.,6.2),(.40,.50,.67,.90,1.14,1.41,1.68,w0)); WB=((0,.2,.5,1.,1.6,2.2),(.40,.45,.55,.69,.82,.92)); OA=((0,.25,.7,1.5,3.,6.2),(.26,.225,.145,.06,.01,0)); OB=((0,.3,.8,1.5,2.2),(.26,.225,.16,.09,.05))
    Z=np.r_[zt+np.array([H,5.,4.1,3.3,2.6,2.05,1.6,1.25,.98,.76,.58,.43,.30,.19,.10,.03]),zt-np.array([.04,.11,.20,.32,.48,.70,1.,1.4,D])]; G=[];U=[]
    for x in np.linspace(0,1,nx):
        row=[]
        for z in Z:
            up=z>=zt; h=abs(z-zt); w=sm(h,*(WA if up else WB)); o=sm(h,*(OA if up else OB)); g=max(0,1-(w-.40)/.75); k=min(np_,int(x*np_)); A_=min(.095,.43*w/np_)*am[k]; c=x*np_*2*pi+ph[k]*.4*math.sin(pi*(x*np_-k)); xx=x+.026*math.sin(2*c)/np_*2*(1-g)
            row.append((s*(.03+o+w*xx),A_*(math.sin(c) if math.sin(c)>0 else .72*math.sin(c))+.15*g*math.sqrt(max(0,1-(2*x-1)**2)),z-(.05*(1-x) if z<ZW0+.1 else 0)))
        G.append(row); U.append([(x*w0*2.1/1.6,(z-ZW0)/(ZW1-ZW0)) for z in Z])
    grid('curt',G,U); c=[(s*(.03+.26+.20+.235*math.cos(t)),.055+.125*math.sin(t),zt+.03*math.cos(t)) for t in np.linspace(0,2*pi,17)]
    if LOW[0]: tube('cord',c,.026,6,cap=False); return
    cordt(c[:-1],.024,6,True); cordt([(s*.30,.0,zt+.03),(s*.18,.02,zt+.20),(s*.04,.03,zt+.44)],.02,6); ball('brass',(s*.03,.03,zt+.46),.035,n=4,m=6)
    tube('cord',[(s*.05,.12,ZW1-.1),(s*.05,.12,4.62)],.007,4,cap=False); lathe('mahd',[(0,0),(.022,.02),(.034,.07),(.030,.12),(.034,.13),(.026,.17),(.006,.19),(0,.19)],(s*.05,.12,4.44),8)
def fine(X,Y,k=24):     # a smooth line through a few values, without overshoot
    X,Y=np.asarray(X,float),np.asarray(Y,float); h=np.diff(X); d=np.diff(Y)/h; m=np.r_[d[0],[0 if a*b<=0 else 2*a*b/(a+b) for a,b in zip(d,d[1:])],d[-1]]; x=np.linspace(X[0],X[-1],k*len(X)); i=np.clip(np.searchsorted(X,x,'right')-1,0,len(h)-1); t=(x-X[i])/h[i]
    return x,Y[i]*(1+2*t)*(1-t)**2+m[i]*h[i]*t*(1-t)**2+Y[i+1]*t*t*(3-2*t)+m[i+1]*h[i]*t*t*(t-1)
for n,s in(('rdca',1),('rdcb',-1)): both(curtain,'i_'+n,s)
GRP[0]='main'; CU={'rdca':[],'rdcb':[]}
def hang(F,a,b):
    for u,n in((a,None),(b,None)):
        p=np.array(F(u,0,-.105)); q=np.array(F(u+(1.9 if u==a else -1.9),0,-.105)); e=np.array(F(u,0,1.))-np.array(F(u,0,0.)); v=(q-p)/np.linalg.norm(q-p)   # local +y must be the inward normal
        m=np.array([-v[1],v[0]]); m=m if m@e[:2]>0 else -m; ang=math.atan2(m[1],m[0])-pi/2;   # along the chord of the bow, not its tangent
        ex=np.array([math.cos(ang),math.sin(ang)]); s=1 if ex@v[:2]>0 else -1; CU['rdca' if s>0 else 'rdcb'].append((float(p[0]),float(p[1]),0.,math.degrees(ang)))
[hang(FO,a+.02,b-.02) for a,b,_,_ in LI]; hang(RF,WF[0]+.02,WF[1]-.02); INST.update(CU)
# ------------------------------------------------ outside: open promenade with its rail, Boat Deck overhead, white after end of the entrance house with its arched windows
XO=-46.3; rect('plank',FL,XO,-28.,-140,-61.,-.02,sc=(8,24)); rect('plank',FL,XO,-9.95,-61.,-29.5,-.02,sc=(8,24)); box('wside',XO,-31.6,-140,-29.5,8.9,9.6); [box('wside',XO,-31.6,y-.1,y+.1,8.35,8.9) for y in np.arange(-138,-30,6.)]
box('teak',XO-.22,XO+.22,-140,-61.4,3.42,3.58); [box('wside',XO-.09,XO+.09,y-.09,y+.09,0,8.9) for y in np.arange(-137,-62,9.4)]; [rod('wside',(XO,-140,z),(XO,-61.4,z),.035,5) for z in(.55,1.15,1.75,2.35,2.95)]; [rod('wside',(XO,y,0),(XO,y,3.4),.035,5) for y in np.arange(-139,-62,4.7)]
FW=WX(XO,1); wallr('wside',FW,-61.4,-29.5,0,8.9,[(y,y+2.6,3.4,7.2) for y in np.arange(-60.4,-31,3.4)]); FH=WY(-29.5,-1); AWN=[-15.0,-20.8,-26.6]
rect('wside',WX(-9.95,-1),YF,-29.5,0,12.5); rect('wside',WX(-31.75,-1),-140,YA-.36,0,12.5); rect('wside',WY(YA-.36,1),-31.75,XP,0,12.5); wallr('wside',FH,XO,-9.95,0,12.5,[(c-1.25,c+1.25,3.4,8.8) for c in AWN])
for c in AWN: P=arch(c,3.4,1.25,4.15,12); around('wside',FH,P,c-1.25,c+1.25,3.4,8.8,0.); ring('wside',FH,P,[(-.14,0),(-.14,.07),(0,.07),(0,-.2)]); poly('wglass',FH,P,-.16); [slab('wside',FH,c-1.25,c+1.25,z-.04,z+.04,-.16,-.10) for z in(5.2,7.5)]; slab('wside',FH,c-.04,c+.04,3.4,7.5,-.16,-.10); rect('blind',FH,c-1.2,c+1.2,6.2,7.5,-.155)
# ------------------------------------------------ door, its case and pediment (Rau)
a,b,h=DR; jamb('mahog',FS,a,b,0,h,0,-.42); rect('mahog',lambda u,v,d:(XS+v,u,d),a,b,0,.42,.006,sc=(2.4,1.2)); slab('brass',lambda u,v,d:(XS+v,u,d),a,b,.02,.07,0,.018)
CP=[(0,-.03),(0,.055),(.02,.08),(.06,.09),(.09,.07),(.10,.05),(.125,.05),(.13,.06),(.33,.06),(.34,.085),(.42,.085),(.43,.12),(.46,.14),(.52,.13),(.55,.10),(.55,-.02)]; Lc=np.r_[0,h,h+(b-a),2*h+(b-a)]; sc_=cum(CP)     # profile outwards from the opening
grid('mahog',[[FS(u+su*q,v+sv*q,d) for q,d in CP] for u,v,su,sv in((a,.72,-1,0),(a,h,-1,1),(b,h,1,1),(b,.72,1,0))],[[(l/2.4,x/1.2) for x in sc_] for l in Lc])
for s_,e in((-1,a),(1,b)): q0,q1=sorted((e-s_*.012,e+s_*.575)); slab('mahog',FS,q0,q1,0,.70,-.02,.135,sc=(2.4,1.2),turn=True) if 0 else [rect('mahog',FS,q0,q1,0,.70,.135,sc=(2.4,1.2),turn=True),quad('mahog',[FS(q0,0,-.02),FS(q0,.70,-.02),FS(q0,.70,.135),FS(q0,0,.135)],[(0,0),(.3,0),(.3,.1),(0,.1)]),quad('mahog',[FS(q1,0,-.02),FS(q1,.70,-.02),FS(q1,.70,.135),FS(q1,0,.135)],[(0,0),(.3,0),(.3,.1),(0,.1)]),grid('mahog',[[FS(q,.70+w,d) for w,d in((0,.135),(.03,.125),(.05,.09),(.05,-.02))] for q in(q0,q1)],[[(0,k*.05) for k in range(4)],[(.2,k*.05) for k in range(4)]])]
def beads(P0,P1,q):     # carved beading on the case
    n=int(math.dist(P0,P1)/.085); [ball('mah',FS(P0[0]+(P1[0]-P0[0])*(k+.5)/n,P0[1]+(P1[1]-P0[1])*(k+.5)/n,.085),(.024,.034,.034),n=2,m=5) for k in range(n)]
beads((a-.38,.76),(a-.38,h+.38),0); beads((b+.38,.76),(b+.38,h+.38),0); beads((a-.34,h+.38),(b+.34,h+.38),0)
tube('brass',[FS(a-.23,3.35,.07),FS(a-.23,3.33,.12),FS(a-.235,3.05,.115),FS(a-.25,2.86,.10)],[.018,.016,.014,.014],6); ball('brass',FS(a-.25,2.83,.10),(.035,.032,.035),n=4,m=8); add('ivory',[FS(a-.23+.055*math.cos(t),3.35+.075*math.sin(t),.066) for t in np.linspace(0,2*pi,15)[:-1]],[tuple(range(14))],[[(0,0)]*14])
[slab('wm',FS,*q,0,.06) for q in((a-.45,b+.45,8.80,8.91),(a-.45,b+.45,8.15,8.20),(a-.45,a-.40,8.20,8.80),(b+.40,b+.45,8.20,8.80))]; carve('head',FS,(a-.40,b+.40,8.20,8.80),.10,13,base=.06); F=lambda u,v,d:FS(u,v,d); m_=(a+b)/2; PW=2.42
def cap3(P,prof,m='wm'): grid(m,[[FS(p[0]+n[0]*v,p[1]+n[1]*v,d) for v,d in prof] for p,n in P],[[(0,0)]*len(prof)]*len(P))
KP=[(0,0),(0,.06),(.03,.16),(.06,.19),(.10,.27),(.13,.30),(.17,.30),(.17,0)]; cap3([((m_-PW,8.90),(0,1)),((m_+PW,8.90),(0,1))],KP); sl=math.atan2(10.24-.17-9.07,PW); n_=(-math.sin(sl),math.cos(sl))
for s in(-1,1): cap3([((m_+s*PW,9.07),(0,1/math.cos(sl))),((m_,9.07+PW*math.tan(sl)),(0,1/math.cos(sl)))],KP); add('wm',[FS(m_+s*PW,8.9,0),FS(m_+s*PW,8.9,.30),FS(m_+s*PW,9.26,.30),FS(m_+s*PW,9.26,0)],[(0,1,2,3)],[[(0,0)]*4])
add('wm',[FS(m_-PW,9.07,.055),FS(m_+PW,9.07,.055),FS(m_,9.07+PW*math.tan(sl),.055)],[(0,1,2)],[[(0,0)]*3]); f=lambda u,v,d:FS(m_+u,9.40+v,.06+d); [scroll('wm',f,s*.42,.02,.17,pi/2,s,1.3,.03,.02) for s in(-1,1)]; [leaf_('wm',f,s*.10,.0,.75,(0 if s>0 else pi)+s*.12,.07,.05) for s in(-1,1)]; ball('wm',f(0,.08,.03),(.05,.13,.13),n=5,m=8)
GRP[0]='i_rddoor'; W=b-a-.02     # leaf along +x, hinge at 0; +y is the room side when the leaf is turned by 90 degrees
box('mahog',0,W,-.09,.09,.02,h-.02,skip='-y,+y'); PN=[(.42,W-.42,3.70,5.78),(.42,W-.42,.80,3.02),(.42,W/2-.13,6.20,7.20),(W/2+.13,W-.42,6.20,7.20)]
for s in(-1,1):
    G=lambda u,v,d,s=s:(u,s*(.09+d),v); wd=dict(sc=(2.4,1.2))
    for k,(u0,u1) in enumerate(((0,.42),(W-.42,W))): rect('mahog',G,u0,u1,.02,h-.02,off=(.13*k+.21*(s>0),.37*k),turn=True,**wd)     # stiles, rails and the short upright
    for k,(v0,v1) in enumerate(((.02,.80),(3.02,3.70),(5.78,6.20),(7.20,h-.02))): rect('mahog',G,.42,W-.42,v0,v1,off=(.31*k,.23*k+.1*(s>0)),**wd)
    rect('mahog',G,W/2-.13,W/2+.13,6.20,7.20,off=(.4,.6),turn=True,**wd)
    for k,(u0,u1,v0,v1) in enumerate(PN):
        ring('mah',G,R(u0,u1,v0,v1),[(-.045,0),(-.04,.022),(-.02,.036),(.005,.030),(.02,.006),(.035,.0),(.05,.004),(.06,-.012),(.075,-.045),(.085,-.045)]); ring('mahog',G,R(u0+.085,u1-.085,v0+.085,v1-.085),[(0,-.045),(.015,-.045),(.10,-.012),(.105,.0),(.125,.0)]); rect('mahog',G,u0+.21,u1-.21,v0+.21,v1-.21,0,off=(.17*k,.29*k),turn=True,**wd)
    z=3.33; q=[(0,-.47),(.055,-.46),(.075,-.43),(.115,-.40),(.115,.40),(.075,.43),(.055,.46),(0,.47),(-.055,.46),(-.075,.43),(-.115,.40),(-.115,-.40),(-.075,-.43),(-.055,-.46)]; pc=(W-.17,4.02)
    add('ivory',[G(pc[0]+x,pc[1]+y,.014) for x,y in q],[tuple(range(14))],[[(0,0)]*14]); [quad('ivory',[G(pc[0]+q[i][0],pc[1]+q[i][1],0),G(pc[0]+q[(i+1)%14][0],pc[1]+q[(i+1)%14][1],0),G(pc[0]+q[(i+1)%14][0],pc[1]+q[(i+1)%14][1],.014),G(pc[0]+q[i][0],pc[1]+q[i][1],.014)],[(0,0)]*4) for i in range(14)]; [ball('brass',G(pc[0],pc[1]+dz,.016),.012,n=3,m=6) for dz in(-.41,.41)]
    def disc(u,ru,rv,d,m): add(m,[G(u+ru*math.cos(t),z+rv*math.sin(t),d) for t in np.linspace(0,2*pi,17)[:-1]],[tuple(range(16))],[[(0,0)]*16])
    disc(W-.17,.055,.08,.012,'brass'); disc(W-.17,.012,.035,.014,'dark'); disc(W-.43,.075,.085,.012,'brass'); tube('brass',[G(W-.43,z,0),G(W-.43,z,.12)],[.026,.022],8); ball('brass',G(W-.43,z,.16),(.082,.05,.082),n=6,m=12); disc(.62,.06,.075,.012,'ivory')
GRP[0]='main'; swing('rddoor',XS+.17,a+.01,0,90,W,1)
# ------------------------------------------------ lamps: cut glass bowls in gilt frames against the ceiling, brackets with silk shades, writing lamps
def bowlamp(n,r,zf,rr,arms,big):
    GRP[0]='i_'+n; lathe('gilt',[(rr+.05,0),(rr+.07,-.03),(rr+.02,-.06),(rr-.02,-.09),(rr-.09,-.07),(rr-.10,0)],(0,0,0),28); lathe('gilt',[(r-.04,-.31),(r+.03,-.29),(r+.055,-.33),(r+.03,-.38),(r-.03,-.39)],(0,0,0),28)
    P=[(r-.02,-.36),(r*.985,-.47),(r*.92,-.36+(zf+.36)*.42),(r*.78,-.36+(zf+.36)*.66),(r*.55,-.36+(zf+.36)*.86),(r*.28,-.36+(zf+.36)*.97),(.07,zf)]; s=cum(P); s/=s[-1]; T=np.linspace(0,2*pi,33); grid('bowl',[[(q*math.cos(t),q*math.sin(t),z) for q,z in P] for t in T],[[(t*4/pi,1-.98*x) for x in s] for t in T]); lathe('gilt',[(0,zf-.10),(.03,zf-.09),(.05,zf-.05),(.035,zf-.03),(.09,zf-.005),(.10,zf+.02),(.0,zf+.03)],(0,0,0),12)
    for i in range(arms):
        t=i*2*pi/arms; c,s_=math.cos(t),math.sin(t); f=lambda q,z:(q*c,q*s_,z); tube('gilt',[f(q,z) for q,z in crom([(rr-.02,-.04),(rr+.10,-.07),(rr+.16,-.15),(rr+.05,-.20),(rr+.02,-.13)],3)],.022,5); tube('gilt',[f(q,z) for q,z in crom([(rr+.05,-.05),(r-.10,-.14),(r+.06,-.20),(r+.05,-.31)],3)],[.03,.032,.034,.036,.036,.034,.032,.03,.028,.026],5); lft('gilt',[[(q*c-w*s_*k,q*s_+w*c*k,z) for w in(-.075,0,.075)] for q,z,k in((r+.03,-.13,.3),(r+.075,-.20,1),(r+.075,-.30,.9),(r+.04,-.40,.25))])
        u=t+pi/arms; tube('gilt',[((r+.045)*math.cos(t+k*2*pi/arms),(r+.045)*math.sin(t+k*2*pi/arms),-.34-(.10 if big else .05)*math.sin(pi*k)) for k in np.linspace(0,1,7)],.014,4,cap=False)
        if big: [tube('gilt',[((r-.02)*math.cos(q),(r-.02)*math.sin(q),z) for q,z in((u+w,-.29),(u+w*.5,-.17),(u,-.12))],.014,4,cap=False) for w in(-.12,.12)]; lathe('gilt',[(rr+.10,-.06),(r-.02,-.13),(r-.01,-.15)],(0,0,0),1) if 0 else None
    GRP[0]='main'
both(bowlamp,'rdla',.80,-1.13,.60,6,False); bowlamp('rdlb',1.20,-1.52,.82,8,True); INST['rdla']=[(x,y,HC,i*17.) for i,(x,y) in enumerate(LS)]; INST['rdlb']=[(x,y,HC,0) for x,y in LB]
def shade_(c,r0,r1,h,seg=28,lo=False):   # gathered silk with a ruched edge top and bottom
    n=seg if not lo else 10; lathe('shade',[(r0,0),(r0*.93+r1*.07,h*.15),((r0+r1)/2*.98,h*.55),(r1,h)],c,n,mod=(None if lo else lambda a,k:1+.035*math.cos(a*n/2)))
    if not lo: [tube('ruche',[(c[0]+(r+.006*math.cos(j*pi))*math.cos(j*2*pi/n),c[1]+(r+.006*math.cos(j*pi))*math.sin(j*2*pi/n),c[2]+z+.008*math.cos(j*pi)) for j in range(n+1)],.017,4,cap=False) for r,z in((r0,.0),(r1,h))]
    else: lathe('ruche',[(r0+.012,.02),(r0+.012,-.02)],c,n); lathe('ruche',[(r1+.012,h+.02),(r1+.012,h-.02)],c,n)
def sconce(n,lo=False):
    GRP[0]=n; f=lambda x,y,z:(x,y,z)
    if not lo:
        lft('gilt',[[(p*w,.012+e*(1-p*p),z) for p in(-1,-.5,0,.5,1)] for z,w,e in((7.33,.03,.02),(7.22,.075,.05),(7.05,.06,.06),(6.92,.10,.07),(6.72,.155,.10),(6.52,.13,.11),(6.36,.07,.07),(6.30,.05,.05))]); [scroll('gilt',lambda u,v,d:(u,.03+d,v),s*.085,6.98,.07,-pi/2,s,1.2,.018,.02,10,4) for s in(-1,1)]
        for s in(-1,1): tube('gilt',[(0,.04,7.36),(s*.09,.05,7.47),(s*.17,.05,7.43),(s*.12,.05,7.35),(0,.05,7.35)],[.012,.024,.026,.022,.012],4,cap=False); tube('gilt',[(0,.04,7.34),(s*.07,.05,7.24),(s*.13,.05,7.13)],[.014,.024,.012],4)
        for i in range(6): z=6.27-i*.072; w=.052*(1-.10*i); lft('gilt',[[(p*q,.02+.04*(1-p*p)*(1 if q>.02 else .4),v) for p in(-1,0,1)] for v,q in((z,.012),(z-.03,w),(z-.085,.010))]); 
        ball('gilt',(0,.03,5.86),.022,n=3,m=6)
    for s in(-1,1):
        A_=crom([(s*.04,.06,6.62),(s*.10,.17,6.47),(s*.25,.27,6.40),(s*.40,.31,6.50),(s*.47,.32,6.72)],1 if lo else 3); tube('gilt',A_,np.interp(np.linspace(0,1,len(A_)),[0,.5,1],[.036,.030,.024]),4 if lo else 6)
        if not lo: tube('gilt',[(s*.10,.17,6.47),(s*.17,.20,6.57),(s*.24,.24,6.58),(s*.23,.25,6.51)],[.02,.022,.018,.012],4); leaf_('gilt',lambda u,v,d:(s*u,.27+d,v),.30,6.40,.13,-.9,.035,.02)
    B_=crom([(0,.08,6.50),(0,.22,6.24),(0,.42,6.20),(0,.55,6.42)],1 if lo else 3); tube('gilt',B_,.028,4 if lo else 6)
    for (x,y,z) in((-.48,.32,6.72),(.48,.32,6.72),(0,.55,6.40)):
        k=8 if lo else 14; lathe('gilt',[(0,-.05),(.03,-.04),(.05,0),(.125,.02),(.135,.045),(.05,.05),(.045,.12),(.06,.15),(.0,.15)] if not lo else [(.03,-.04),(.13,.03),(.05,.12)],(x,y,z),k); lathe('ivory',[(.043,.15),(.043,.66),(0,.66)],(x,y,z),8); shade_((x,y,z+.78),.205,.118,.39,28,lo)
        if not lo: ball('bulb',(x,y,z+.80),(.05,.05,.075),n=5,m=8)
    GRP[0]='main'
sconce('i_rdsc'); sconce('i_rdsc~',True)
SC=[(XS,-90.65,90),(XS,-96.70,90),(3.10,YA,0),(-3.28,YA,0),(-16.35,YA,0),(-22.45,YA,0),(-9.22,YC,180),(-3.28,YC,180),(3.10,YC,180),(PX,-101.0,-90),(PX,-76.90,-90),(XR,-67.42,90),(XP,-67.42,-90)]; INST['rdsc']=[(x,y,0,d) for x,y,d in SC]
def dlamp(x,y,z):   # writing lamp: slender white stem on a chased foot, silk shade with a gathered frill
    lathe('gilt',[(0,0),(.22,0),(.23,.03),(.19,.05),(.10,.08),(.06,.14),(.045,.16)],(x,y,z),14); lathe('ivory',[(.045,.16),(.06,.20),(.036,.25),(.034,.55),(.044,.80),(.055,.84),(.03,.88)],(x,y,z),12); lathe('gilt',[(.05,.87),(.05,.93),(.02,.96),(.02,1.72)],(x,y,z),8)
    n=36; lathe('shade',[(.665,1.17),(.50,1.30),(.33,1.42),(.18,1.53),(.10,1.62),(.075,1.70)],(x,y,z),n,mod=lambda a,k:1+(.018*math.cos(18*a) if k<5 else 0)); lathe('shade',[(.665,1.18),(.70,1.10),(.695,1.01)],(x,y,z),n*2,mod=lambda a,k:1+(0,.03,.055)[k]*math.cos(18*a)); [tube('ruche',[(x+r*math.cos(t),y+r*math.sin(t),z+h) for t in np.linspace(0,2*pi,25)],.016,4,cap=False) for r,h in((.672,1.18),(.078,1.70))]; ball('bulb',(x,y,z+1.22),(.07,.07,.10),n=5,m=8)
# ------------------------------------------------ furniture. Every piece faces +y round the origin
def tl(m,x,y,z0,z1,w0,w1,dx=0,dy=0,sc=(1.2,.6)):   # square tapered leg
    a=[(x+dx+sx*w0/2,y+dy+sy*w0/2,z0) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; b=[(x+sx*w1/2,y+sy*w1/2,z1) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))]; h=z1-z0
    for i in range(4): j=(i+1)%4; quad(m,[a[i],a[j],b[j],b[i]],[(0,i*.3),(0,i*.3+w0/sc[1]),(h/sc[0],i*.3+w1/sc[1]),(h/sc[0],i*.3)])
    quad(m,a[::-1],[(0,0),(.1,0),(.1,.1),(0,.1)])
def band(m,P,prof,sc,closed=True):   # upholstered or wooden band round a plan outline (counter-clockwise)
    P=np.asarray(P,float); N=offs([(*p,0) for p in P],closed); Q=np.r_[P,P[:1]] if closed else P; N=np.r_[N,N[:1]] if closed else N; fab(m,[[(p[0]+n[0]*d,p[1]+n[1]*d,z) for z,d in prof] for p,n in zip(Q,N)],sc)
def ringp(P,z,d=0.): P=np.asarray(P,float); N=offs([(*p,0) for p in P],True); return [(p[0]+n[0]*d,p[1]+n[1]*d,z) for p,n in zip(P,N)]
def cushion(m,P,prof,uvf,c=(0,0)):   # crowned seat: rings of the outline drawn in towards c
    Q=list(P)+[P[0]]; G=[[(c[0]+(p[0]-c[0])*s,c[1]+(p[1]-c[1])*s,z) for s,z in prof] for p in Q]; grid(m,G,[[uvf(q) for q in r] for r in G])
def velvroll(y,z,r,h,seg=14,cap=True):   # velvet roll along the top of a back
    X=np.linspace(-h,h,9); T=np.linspace(0,2*pi,seg+1); fab('velvet',[[(x,y+r*(1+.03*math.sin(x*9))*math.cos(t),z+r*(1+.03*math.sin(x*9))*math.sin(t)) for t in T] for x in X],(1,1))
    for s in(-1,1):
        grid('velvet',[[(s*(h+e),y+r*k*math.cos(t),z+r*k*math.sin(t)) for k,e in((1,0),(.7,.03),(.25,.035),(0,.02))] for t in T],[[(k*math.cos(t)*r,k*math.sin(t)*r) for k in(1,.7,.25,0)] for t in T]); cordt([(s*h,y+(r+.008)*math.cos(t),z+(r+.008)*math.sin(t)) for t in T[:-1]],.018,5,True); ball('cord',(s*(h+.03),y,z),(.02,.035,.035),n=3,m=8)
ARM=[(.90,1.10),(.885,1.35),(.885,1.62),(.925,1.80),(1.00,1.94),(1.13,2.03),(1.27,2.01),(1.36,1.90),(1.35,1.78),(1.26,1.695),(1.15,1.67),(1.095,1.58),(1.065,1.40),(1.055,1.13),(1.05,.90),(1.045,.725)]
def easy(n,op=False):
    """easy chair of the room: flowered cloth all over, also behind; velvet for the roll, the sides of the back, the fronts of the arms and the band under the seat; pale twisted cord on every seam (Rau, Welch, White Star's colour print)"""
    GRP[0]=n; YF,YR=.95,-.78; sh=lambda y:.27*(y-YF)/(YF-YR); w_=lambda z:max(0,(z-.72)/1.94); wo=lambda z:.785+.30*w_(z)**1.3; yo=lambda z:YR-.72*w_(z); wv=lambda v:.66+.36*max(0,v)**1.15; yb=lambda v:-.42-.75*v; zb=lambda v:1.15+1.50*v
    Rm=[(-.785,YR),(.785,YR),(1.05,YF),(-1.05,YF)]; Fr=[(1.05+sh(.80),.80),(1.05,YF),(-1.05,YF),(-1.05-sh(.80),.80)]; band('velvet',Fr,[(.71,-.01),(.74,.03),(.90,.045),(1.08,.035),(1.13,0)],(1,1),closed=False); cordt(ringp(Rm,.725,.018),.018,5,True); quad('dark',[(x,y,.72) for x,y in Rm[::-1]],[(0,0)]*4)
    N=offs([(*q,0) for q in Fr],False); cordt([(q[0]+m[0]*.022,q[1]+m[1]*.022,1.125) for q,m in zip(Fr,N)],.018,5); [cordt([(s*(1.05+sh(.80)+.006),.80,z) for z in(.73,1.13)],.014,5) for s in(-1,1)]
    for s in(-1,1):
        if op: L=crom([(s*.95,.86,.76),(s*1.02,.93,.56),(s*.97,.89,.28),(s*.95,.90,.12),(s*.99,.97,.03)],3); tube('mah',L,np.interp(np.linspace(0,1,len(L)),[0,.2,.55,.85,1],[.10,.092,.055,.042,.06]),8)
        else: tl('mahog',s*.95,.83,0,.72,.105,.155)
        tl('mahog',s*.69,-.66,0,.73,.10,.15,dx=s*.03,dy=-.36)
    [quad('velvet',[(s*.86,.84,1.128),(s*1.052,.84,1.128),(s*1.052,.952,1.128),(s*.86,.952,1.128)],[(0,0),(.2,0),(.2,.1),(0,.1)]) for s in(-1,1)]
    X=np.linspace(-1,1,11); Y=np.r_[np.linspace(-.66,.80,7),.92,.975,.985]; hs=lambda y:.905+sh(y)*(y<.8 or 1); Zs=lambda x,y:1.16+.17*(1-abs(x)**3.2)*(1-abs(min(1,max(-1,(y-.12)/.90)))**3.4) if y<.95 else (1.155 if y<.98 else 1.12); fab('floral',[[(x*hs(y),y,Zs(x,y)) for y in Y] for x in X],(1.8,1.5),(0,.1),cu=True)
    V=np.linspace(0,1,9); bu=lambda x,v:.10*(1-abs(x)**2.4)*math.sin(pi*min(1,v*.86+.10))
    fab('floral',[[(x*wv(v),yb(v)+bu(x,v),zb(v)) for v in V] for x in np.linspace(-1,1,11)],(1.8,1.5),(.0,.32),cu=True)
    fab('floral',[[(x*wo(z),yo(z)-.05*(1-x*x)*math.sin(pi*min(1,w_(z)+.12)),z) for z in(.725,1.05,1.40,1.80,2.25,2.62)] for x in np.linspace(-1,1,9)],(1.8,1.5),(0,.05),cu=True)
    grid('dark',[[(x*wo(z)*.985,yo(z)+.03-.05*(1-x*x)*math.sin(pi*min(1,w_(z)+.12)),z) for z in(.735,1.05,1.40,1.80,2.25,2.60)] for x in(-1,0,1)],[[(0,0)]*6]*3)   # a lining inside the back: without it the kit takes the cloth behind for a sheet that is seen from in front, and turns it inwards
    for s in(-1,1): fab('velvet',[[(s*(wv(v)+(wo(zb(v))-wv(v))*e+.02*math.sin(pi*e)),yb(v)+(yo(zb(v))-yb(v))*e,zb(v)) for e in(0,.3,.7,1)] for v in V],(1,1)); cordt([(s*(wv(v)+.006),yb(v)+.012,zb(v)) for v in V],.016,5); cordt([(s*(wo(z)+.005),yo(z)-.010,z) for z in(.73,1.05,1.40,1.80,2.25,2.62)],.016,5)
    velvroll(-1.33,2.725,.172,1.10); grid('trim',[[(x*wv(v),yb(v)+bu(x,v)+.022,zb(v)) for v in(.985,.92,.862)] for x in np.linspace(-1,1,7)],[[(x*wv(.95)/1.2+.5,w) for w in(1,.836,.672)] for x in np.linspace(-1,1,7)])
    if op:
        for s in(-1,1):
            fab('floral',[[(s*(1.05+sh(y)),y,z) for z in(.725,.93,1.13)] for y in(.80,.2,-.4,-.78)],(1.8,1.5),(.1,.05)); cordt([(s*(1.05+sh(y)+.004),y,1.125) for y in(.80,-.70)],.016,5); fab('floral',[[(s*q,y,z) for q,z in((hs(y)-.03,1.15),(.98+sh(y),1.145),(1.05+sh(y),1.125))] for y in(.80,.3,-.2,-.70)],(1.8,1.5),(.1,.05))
            p=np.array([(s*.85,-.80,1.93),(s*.97,-.34,1.95),(s*1.06,.08,1.93),(s*1.10,.42,1.87)]); C=crom(p,3); n_=len(C); tube('mah',C-np.array([0,0,.06]),.045,6); T=np.linspace(0,2*pi,11)
            fab('floral',[[(c[0]+.125*k*math.cos(t),c[1],c[2]+.03+.095*k*math.sin(t)) for t in T] for c,k in zip(C,[.35,.85]+[1]*(n_-4)+[.9,.4])],(1.8,1.5)); S_=crom([(s*1.10,.46,1.84),(s*1.13,.56,1.73),(s*1.09,.52,1.50),(s*1.02,.55,1.28),(s*1.00,.60,1.10)],3); tube('mah',S_,np.interp(np.linspace(0,1,len(S_)),[0,.15,.6,1],[.055,.05,.04,.06]),7); ball('mah',(s*1.10,.47,1.86),(.06,.075,.06),n=5,m=8)
    else:
        for s in(-1,1):
            C=crom([(x,z) for x,z in ARM],2); lo=[i for i,(x,z) in enumerate(C) if i>16 and z<1.62]; r=lambda y,z:.10*(.88-y)/1.7*max(0,z-1.2)/.85; row=lambda y:[(s*(x+sh(y)),y,z+r(y,z)) for x,z in C]; last=[(s*(wo(z)+.003),yo(z),z) if i in lo else (s*(x+sh(-.80)),-.80,z+r(-.80,z)) for i,(x,z) in enumerate(C)]
            fab('floral',[row(y) for y in(.885,.60,.25,-.15,-.50)]+[last],(1.8,1.5),(.1,.05)); i0=[i for i,(x,z) in enumerate(C) if i not in lo and z>1.55]; add('floral',[last[i] for i in i0],[tuple(range(len(i0)))],[[(last[i][0]/1.8,last[i][2]/1.5) for i in i0]])
            add('velvet',[(s*x,.888,z) for x,z in C],[tuple(range(len(C)))],[[(x,z) for x,z in C]]); cordt([(s*(x),.892,z) for x,z in C],.018,5); cordt([(s*(1.125+.085*math.cos(t)),.90,1.845+.085*math.sin(t)) for t in np.linspace(0,2*pi,13)[:-1]],.012,4,True); ball('cord',(s*1.125,.90,1.845),(.035,.015,.035),n=3,m=8)
    GRP[0]='main'
SEATO=crom([(0,.90),(-.48,.87),(-.83,.76),(-.94,.55),(-.92,.15),(-.84,-.35),(-.74,-.72),(-.45,-.79),(0,-.80),(.45,-.79),(.74,-.72),(.84,-.35),(.92,.15),(.94,.55),(.83,.76),(.48,.87)],1,True)
def flute(Q,z0,z1): P=np.r_[Q,Q[:1]]; L=cum(P); grid('inlay',[[(*q,z) for z in(z0,z1)] for q in P],[[(l/2,v) for v in(5/512,40/512)] for l in L])   # carved flutes of the seat rail
def tleg(x,y,h=.99,lo=False):   # turned and fluted leg with collars
    if lo: lathe('mah',[(.045,0),(.05,.5),(.08,.80),(.085,h)],(x,y,0),6); return
    lathe('mah',[(0,0),(.038,.0),(.052,.035),(.050,.07),(.036,.10),(.040,.13),(.058,.62),(.066,.66),(.050,.68),(.070,.71),(.086,.745),(.070,.78),(.052,.80),(.054,.83),(.088,.86),(.088,h)],(x,y,0),10,mod=lambda a,k:1-(.13*(k in(5,6))*(math.cos(5*a)<0)))
def oval(n,lo=False):
    """oval-backed chair: polished mahogany frame, silk with laurel sprays tied in bows (Rau, Welch)"""
    GRP[0]=n; Q=SEATO if not lo else SEATO[::2]; [tleg(*p,lo=lo) for p in((-.80,.66),(.80,.66),(-.64,-.68),(.64,-.68))]; (band('mah',Q,[(.985,-.03),(.99,.0),(1.02,.018),(1.045,.0)],(1.2,.6)),flute(Q,1.045,1.165),band('mah',Q,[(1.165,.0),(1.185,.02),(1.205,.02),(1.215,-.05)],(1.2,.6))) if not lo else band('mah',Q,[(.985,0),(1.215,0)],(1.2,.6)); quad('dark',[(-.9,-.75,1.0),(-.9,.8,1.0),(.9,.8,1.0),(.9,-.75,1.0)],[(0,0)]*4) if not lo else None
    cushion('laurel',Q,[(.975,1.20),(.975,1.27),(.93,1.36),(.78,1.44),(.5,1.485),(.22,1.50),(0,1.50)] if not lo else [(.97,1.2),(.93,1.36),(.5,1.48),(0,1.5)],lambda q:(q[0]/1.36,(q[1]-.25)/1.07),(0,.05))
    if not lo: cordt([(x*.985,.05+(y-.05)*.985,1.222) for x,y in Q],.013,4,True)
    L=math.radians(13); A_,B_=.80,.83; C_=np.array([0,-.93,2.30]); ez=np.array([0,-math.sin(L),math.cos(L)]); en=np.array([0,math.cos(L),math.sin(L)]); at=lambda u,v,d:tuple(C_+np.array([u,0,0])+ez*v+en*(d+.15*(u/A_)**2)); T=np.linspace(0,2*pi,41 if not lo else 17); o=lambda t,k:((A_+k)*math.cos(t),(B_+k)*math.sin(t))
    pf=[(-.135,-.03),(-.13,.045),(-.105,.065),(-.075,.05),(-.045,.075),(-.015,.06),(0,.015),(0,-.03),(-.03,-.065),(-.10,-.065),(-.135,-.03)] if not lo else [(-.13,.05),(0,.03),(0,-.06),(-.13,-.05),(-.13,.05)]
    grid('mah',[[at(*o(t,k),d) for k,d in pf] for t in T],[[(0,0)]*len(pf)]*len(T)); uvb=lambda u,v:(u/1.36,(v-.42)/1.07); K=[(1,.0),(.90,.05),(.70,.085),(.38,.10),(0,.105)] if not lo else [(1,.02),(.6,.09),(0,.1)]
    for s in(1,-1): grid('laurel',[[at((A_-.125)*k*math.cos(t),(B_-.125)*k*math.sin(t),s*(d+.02) if s>0 else -(d*.45+.03)) for k,d in K] for t in T],[[uvb((A_-.125)*k*math.cos(t)*s,(B_-.125)*k*math.sin(t)) for k,d in K] for t in T])
    if not lo: [cordt([at((A_-.145)*math.cos(t),(B_-.145)*math.sin(t),s*.045) for t in T[:-1]],.012,4,True) for s in(1,-1)]
    for s in(-1,1):
        tube('mah',[(s*.40,-.74,1.16),(s*.42,-.80,1.34),at(s*.44,-.66,-.0)],.055,6 if not lo else 4); W=crom([at(s*.775,-.10,.02),(s*.95,-.52,2.13),(s*.99,-.10,2.08),(s*.98,.17,2.01),(s*.965,.30,1.93)],3 if not lo else 1); tube('mah',W,np.interp(np.linspace(0,1,len(W)),[0,.3,.8,1],[.05,.045,.045,.062]),6 if not lo else 4)
        S_=crom([(s*.965,.27,1.97),(s*.95,.36,1.86),(s*.90,.33,1.62),(s*.885,.36,1.40),(s*.90,.46,1.20)],3 if not lo else 1); tube('mah',S_,np.interp(np.linspace(0,1,len(S_)),[0,.2,.6,1],[.06,.052,.040,.062]),6 if not lo else 4)
        if not lo: scroll('mah',lambda u,v,d,s=s:(s*(.965+d),.255+u,1.935+v),0,0,.075,pi/2,1,1.1,.022,.045,10,4); scroll('mah',lambda u,v,d,s=s:(s*(.965-d),.255+u,1.935+v),0,0,.075,pi/2,1,1.1,.022,.045,10,4)
        n1,n2=(9,11) if not lo else (4,7); G=[[(s*(.975+.012*0)+.125*math.sin(a)*math.cos(b),-.20-.47*math.cos(a),2.125+.09*math.sin(a)*math.sin(b)) for b in np.linspace(0,2*pi,n2)] for a in np.linspace(0,pi,n1)]; grid('laurel',G,[[((q[0]-s*.975)/1.36+.1,q[1]/1.07+.1) for q in r] for r in G]); 
        if not lo: cordt([(s*.975+.128*math.cos(t),-.20+.475*math.sin(t),2.10) for t in np.linspace(0,2*pi,19)[:-1]],.012,4,True)
    GRP[0]='main'
def tub(n):
    """tub chair with a polished frame, silk inside and out (Welch, beside the bow table)"""
    GRP[0]=n; C=crom([(.93,.70),(.99,.25),(.93,-.25),(.70,-.68),(.34,-.90),(0,-.96),(-.34,-.90),(-.70,-.68),(-.93,-.25),(-.99,.25),(-.93,.70)],3); m=len(C); u=np.linspace(-1,1,m); N=offs([(*p,0) for p in C],False)*-1; N=N if N[m//2][1]<0 else -N; h=lambda t:2.30+.52*(1-abs(t))**1.0*(1.25-.25*(1-abs(t))); fl=lambda t:.10*(1-abs(t))
    P=lambda i,z,k:(C[i][0]+N[i][0]*(k+fl(u[i])*max(0,(z-1.4)/1.4)),C[i][1]+N[i][1]*(k+fl(u[i])*max(0,(z-1.4)/1.4)),z)
    fab('laurel',[[P(i,1.62+(h(u[i])-.13-1.62)*v,.03) for v in np.linspace(0,1,6)] for i in range(m)],(1.36,1.07),(0,.1),cu=True); fab('laurel',[[P(i,1.62+(h(u[i])-.10-1.62)*v,-.05-.07*math.sin(pi*v)) for v in np.linspace(0,1,7)] for i in range(m)],(1.36,1.07),(0,.1),cu=True)
    cr=[P(i,h(u[i]),.0) for i in range(m)]; rr=np.interp(np.abs(u),[0,.75,1],[.085,.070,.062]); tube('mah',cr,rr,8); tube('mah',[P(i,1.60,.0) for i in range(m)],.042,6)
    for i in(0,int(m*.29),m-1-int(m*.29),m-1): tube('mah',[P(i,1.18,.0),P(i,1.7,.01),P(i,h(u[i])-.02,.01)],[.062,.050,.055],6)
    O=[tuple(c) for c in C]+[(-.60,.88),(0,.95),(.60,.88)]; O=O if sum(O[i][0]*O[(i+1)%len(O)][1]-O[(i+1)%len(O)][0]*O[i][1] for i in range(len(O)))>0 else O[::-1]; band('mah',O,[(1.02,-.02),(1.03,.02),(1.08,.035),(1.24,.035),(1.27,.015),(1.27,-.06)],(1.2,.6)); cushion('laurel',O,[(.95,1.26),(.968,1.30),(.95,1.36),(.82,1.43),(.5,1.47),(0,1.48)],lambda q:(q[0]/1.36,(q[1]-.2)/1.07),(0,0)); cordt([(x*.975,y*.975,1.305) for x,y in O],.014,4,True)
    for s in(-1,1): L_=crom([(s*.80,.70,1.05),(s*.855,.79,.82),(s*.815,.75,.45),(s*.785,.72,.16),(s*.81,.79,.03)],3); tube('mah',L_,np.interp(np.linspace(0,1,len(L_)),[0,.25,.7,.9,1],[.085,.080,.046,.038,.055]),8); tl('mahog',s*.60,-.72,0,1.04,.09,.14,dx=s*.06,dy=-.26)
    GRP[0]='main'
def sofa(n,L):
    """settee: flowered cloth, velvet band, scrolled arms as high as the back, inlaid rail (Welch)"""
    GRP[0]=n; h=L/2; ry=[-.90,.95]; iv=(1-97/512,1.); 
    for a,b in(((-h,.95),(h,.95)),((h,.95),(h,-.90)),((-h,-.90),(-h,.95)),((h,-.90),(-h,-.90))): l=math.dist(a,b); quad('inlay',[(*a,.97),(*b,.97),(*b,1.17),(*a,1.17)],[(-l/4+.0625*0,iv[0]),(l/4,iv[0]),(l/4,iv[1]),(-l/4,iv[1])])
    quad('mahd',[(-h,-.90,.97),(-h,.95,.97),(h,.95,.97),(h,-.90,.97)],[(0,0)]*4); [(tl('mahog',s*(h-.10),y,0,.98,.10,.17,dy=(-.05 if y<0 else 0)),[quad('inlay',[(s*(h-.10)-.03,y+.0505,.06),(s*(h-.10)+.03,y+.0505,.06),(s*(h-.10)+.045,y+.087,.95),(s*(h-.10)-.045,y+.087,.95)],[(.05,1-150/512),(.05,1-165/512),(.5,1-165/512),(.5,1-140/512)]) for _ in(0,) if y>0]) for s in(-1,1) for y in(-.80,.85)]
    w=h-.42; X=np.linspace(-w,w,17); fab('velvet',[[(x,.955+d,z) for z,d in((1.17,.0),(1.20,.03),(1.36,.045),(1.50,.03),(1.545,0))] for x in X],(1,1)); [cordt([(x,.985,z) for x in(-w,0,w)],.018,5) for z in(1.185,1.545)]
    Y=[-.52,-.30,0,.35,.68,.88,.965,.975]; fab('floral',[[(x,y,1.57+.16*(1-abs(x/w)**5)*(1-abs(min(1,(y-.2)/.80 if y>.2 else 0))**3) if y<.96 else (1.565 if y<.97 else 1.54)) for y in Y] for x in X],(1.8,1.5),cu=True)
    S=[(0,1.50),(-.015,1.80),(-.01,2.15),(.03,2.42),(.10,2.62),(.21,2.74),(.35,2.76),(.46,2.68),(.50,2.55),(.45,2.44),(.37,2.40),(.315,2.33),(.30,2.05),(.315,1.6),(.32,1.17)]; C=crom(S,2)
    for s in(-1,1):
        q=h-.42; fab('floral',[[(s*(q+x+(.09 if x>.33 and 0 else 0)),y,z) for x,z in C] for y in(.90,.55,.15,-.30,-.70,-.92)],(1.8,1.5),(.2,.05)); Cf=[*map(tuple,C),(0.,1.17)]; add('velvet',[(s*(q+x),.903,z) for x,z in Cf],[tuple(range(len(Cf)))],[[(x,z) for x,z in Cf]]); cordt([(s*(q+x),.908,z) for x,z in C],.018,5)
        e_=[(.955+d,z) for z,d in((1.17,.0),(1.20,.03),(1.36,.045),(1.50,.03),(1.545,0))]+[(.90,1.545),(.90,1.17)]; add('velvet',[(s*w,y,z) for y,z in e_],[tuple(range(7))],[[(y,z) for y,z in e_]]); cordt([(s*(q+.32+.09*math.cos(t)*(1-.0*t)),.912,2.575+.09*math.sin(t)) for t in np.linspace(0,2*pi,13)[:-1]],.013,4,True)
        quad('inlay',[(s*(q+.225),.914,1.19),(s*(q+.30),.914,1.19),(s*(q+.285),.914,2.28),(s*(q+.21),.914,2.28)],[(.08,1-10/512),(.08,1-88/512),(.62,1-88/512),(.62,1-10/512)])
    B_=crom([(-.44,1.55),(-.47,1.85),(-.53,2.20),(-.60,2.50),(-.66,2.72),(-.74,2.87),(-.86,2.93),(-.97,2.87),(-1.0,2.75),(-.95,2.66)],2); Xb=np.linspace(-w-.02,w+.02,15); fab('floral',[[(x,y+.03*math.cos(x*2.4)*0+.05*(1-abs(x/w)**4)*math.sin(pi*min(1,max(0,(z-1.5)/1.35))),z) for y,z in B_] for x in Xb],(1.8,1.5),(0,.3),cu=True); fab('floral',[[(x,-.93,z) for z in(1.17,1.9,2.68)] for x in(-h+.1,0,h-.1)],(1.8,1.5),cu=True)
    [cordt([(s*w*1.0,y+.012,z) for y,z in B_],.014,4) for s in(-1,1)]
    def pillow(cx,cy,cz,lean,yaw,a=.56):   # square velvet cushion standing on one corner
        T=np.linspace(-1,1,9); cl,sl_,cq,sq=math.cos(lean),math.sin(lean),math.cos(yaw),math.sin(yaw)
        def p(u,v,s): t=s*.20*(max(0,1-abs(u)**2.6)*max(0,1-abs(v)**2.6))**.55; k=1-.07*(abs(u*v)); x,z=a*k*(u-v)/math.sqrt(2),a*k*(u+v)/math.sqrt(2); y=t; y,z=y*cl-z*sl_,y*sl_+z*cl; return (cx+x*cq-y*sq,cy+x*sq+y*cq,cz+z)
        [fab('velvet',[[p(u,v,s) for v in T] for u in T],(1,1)) for s in(-1,1)]; E_=[(u,-1) for u in T[:-1]]+[(1,v) for v in T[:-1]]+[(-u,1) for u in T[:-1]]+[(-1,-v) for v in T[:-1]]; cordt([p(u,v,0) for u,v in E_],.02,5,True); [tube('cord',[p(u,v,0),p(u*1.05,v*.97,0),p(u*1.10,v*1.10,0),p(u*.97,v*1.05,0),p(u,v,0)],.014,4,cap=False) for u,v in((1,1),(1,-1),(-1,1),(-1,-1))]
    pillow(-w+.40,-.10,2.24,.46,-.50); pillow(w-.42,-.13,2.22,.48,.42); GRP[0]='main'
def slotrack():
    P=[(-.50,2.45),(.50,2.45),(.49,2.51),(.38,2.56),(.31,2.68),(.30,2.86),(.315,3.05),(.30,3.22),(.22,3.32),(.13,3.36),(.10,3.46),(0,3.50),(-.10,3.46),(-.13,3.36),(-.22,3.32),(-.30,3.22),(-.315,3.05),(-.30,2.86),(-.31,2.68),(-.38,2.56),(-.49,2.51)]
    for s in(-1,1): Fp=lambda u,v,d,s=s:(u,s*(.84+d),v); add('mahog',[Fp(*p,d) for d in(-.05,0) for p in P],[tuple(range(21)),tuple(range(21,42))[::-1]]+[((i+1)%21,i,i+21,(i+1)%21+21) for i in range(21)],[[(p[1]/2.4,p[0]/1.2) for p in P],[(p[1]/2.4,p[0]/1.2) for p in P][::-1]]+[[(0,0),(.05,0),(.05,.05),(0,.05)]]*21)
    box('mahog',-.02,.02,-.80,.80,2.45,3.30); box('mahog',-.17,.17,-.80,.80,3.28,3.33); [box('mahog',*sorted((0,s*.30)),-.80,.80,z,z+.025) for s in(-1,1) for z in(2.47,2.90)]; [box('mahog',*sorted((0,s*.29)),y-.012,y+.012,2.49,2.90) for s in(-1,1) for y in(-.42,0,.42)]; [box('mahog',*sorted((0,s*.16)),y-.012,y+.012,2.92,3.28) for s in(-1,1) for y in(-.27,.27)]; box('mahog',-.15,.15,-.17,.17,3.33,3.44)
    r=np.random.default_rng(8)
    for s in(-1,1):
        for y0 in(-.62,-.21,.21,.62):   # paper and envelopes standing in the slots
            for k in range(3): x=s*(.06+.06*k); w=r.uniform(.15,.175); hh=r.uniform(.26,.36); y=y0+r.uniform(-.02,.02); quad('small',[(x,y-w,2.50),(x,y+w,2.50),(x+s*.03,y+w,2.50+hh),(x+s*.03,y-w,2.50+hh)],[(.02,.55),(.34,.55),(.34,.70),(.02,.70)] if k%2 else [(.76,.83),(.99,.83),(.99,.99),(.76,.99)])
def wtab(n):
    """double writing table: a place at each end, letter rack and lamp between them (Welch)"""
    GRP[0]=n; box('mahog',-1.83,1.83,-.95,.95,2.37,2.45,grain='x') if 0 else box('mahog',-1.83,1.83,-.95,.95,2.37,2.45); box('mahog',-1.78,1.78,-.90,.90,2.33,2.37); box('mahog',-1.64,1.64,-.78,.78,1.98,2.33)
    for s in(-1,1): Fe=WX(s*1.64,s); ring('mahog',Fe,R(-.60,.60,2.03,2.29),[(0,0),(0,.02),(.03,.02),(.04,.005)]); [(lathe('brass',[(0,0)],(0,0,0),3) if 0 else None,tube('brass',[Fe(y-.10,2.18,.01),Fe(y-.09,2.13,.045),Fe(y,2.11,.055),Fe(y+.09,2.13,.045),Fe(y+.10,2.18,.01)],.012,5)) for y in(-.0,)]; [(tl('mahog',s*1.56,t*.70,0,1.99,.095,.16),box('mahog',s*1.56-.075,s*1.56+.075,t*.70-.075,t*.70+.075,0,.18)) for t in(-1,1)]
    slotrack(); dlamp(0,0,3.44)
    for s in(-1,1):   # blotter, paper, pen and ink on each side
        X=lambda a,b,s=s:(s*(1.05+b),s*a if s>0 else -a*-1*-1); f=lambda a,b,z,s=s:(s*(1.10+b),s*a,z); quad('mahd',[f(-.55,-.42,2.456),f(.55,-.42,2.456),f(.55,.42,2.456),f(-.55,.42,2.456)],[(0,0)]*4); quad('small',[f(-.50,-.38,2.462),f(.50,-.38,2.462),f(.50,.38,2.462),f(-.50,.38,2.462)],[(.752,.515),(.995,.515),(.995,.635),(.752,.635)])
        c,q=math.cos(.12),math.sin(.12); P=lambda a,b,z:f(.06+a*c-b*q,.02+a*q+b*c,z); quad('small',[P(-.215,.30,2.468),P(.215,.30,2.468),P(.215,-.29,2.468),P(-.215,-.29,2.468)],[(0,.513),(.37,.513),(.37,1),(0,1)] if s<0 else [(.375,.513),(.745,.513),(.745,1),(.375,1)]); tube('mahd',[f(.34,.20,2.472),f(.38,-.18,2.475)],[.010,.016],5); lathe('glassy',[(0,0),(.075,0),(.075,.085),(.05,.10),(0,.10)],f(.56,-.52,2.45),8); lathe('brass',[(.045,.10),(.05,.12),(.02,.15),(0,.155)],f(.56,-.52,2.45),8)
    GRP[0]='main'
CC,OV,ZT=2.13,.74,2.45     # half the cloth, its woven border, height of the tables (Welch)
def ctable(n,sq):
    """small table under a square patterned cloth: dark ribbon with a looped edge on both sides, lace foot (Rau, Welch). On the square table the corners fall as flaps, on the round one in folds"""
    GRP[0]=n; a=CC-OV; vt=OV/.84; uv=lambda x,y:(x/1.704+.5,y/1.704+.5)
    if sq:
        X=np.r_[-1,-.97,np.linspace(-.7,.7,5),.97,1]*a; grid('tcloth',[[(x,y,ZT+.014-.010*(max(abs(x),abs(y))>a*.98)) for y in X] for x in X],[[uv(x,y) for y in X] for x in X]); T=[.0,.03,.08,.25,.45,.65,.85,1.]; o=lambda r,w:.024*min(1,r/.05)+.045*r+w*r/OV
        for k in range(4):
            c,s_=math.cos(k*pi/2),math.sin(k*pi/2); W=lambda x,y,z:(x*c-y*s_,x*s_+y*c,z); w=lambda y,k=k:(.055*math.sin(y*4.6+.6+k*1.7)+.028*math.sin(y*8.7+1+k*2.3))*(1-(abs(y)/a)**4); Y=np.linspace(-a,a,25)
            grid('tlace',[[W(a+o(t*OV,w(y)),y,ZT+.004-max(0,t*OV-.012)*.985) for t in T] for y in Y],[[((CC-abs(y))/1.42,vt*(1-t)) for t in T] for y in Y])
            Ph=np.linspace(0,pi/2,17); G=[];U=[]
            for ph in Ph:
                r1=OV/max(math.cos(ph),math.sin(ph)); b=math.sin(2*ph)**.8*.34; g=[];u=[]
                for t in T: r=t*r1; h=o(r,0)*(1-b)+r*b*(1+.16*math.sin(6*ph+.5)*math.sin(2*ph)); g.append(W(a+h*math.cos(ph)*1.,a+h*math.sin(ph),ZT+.004-max(0,math.sqrt(max(0,r*r-(r*b)**2))-.012)*.985)); u.append(((OV-r*min(math.sin(ph),math.cos(ph)))/1.42,vt*(1-t)))
                G.append(g); U.append(u)
            grid('tlace',G,U)
        q=a-.17
    else:
        m=80; T=np.linspace(0,2*pi,m+1); G=[];U=[];Gb=[];Ub=[]; phs=lambda t:12*(t-pi/4)+.55*math.sin(4*(t-pi/4))
        for t in T:
            c,s_=math.cos(t),math.sin(t); k=max(abs(c),abs(s_)); r0,r1=(CC-OV)/k,CC/k
            def pt(r):
                h=max(0,r-a); am=(.045+.105*min(1,h/.9))*min(1,h/.35); f=math.cos(phs(t)); rr=a+.028*min(1,h/.05)+.07*h+am*(f+.22*math.cos(2*phs(t))) if h>0 else r; return (rr*c,rr*s_,ZT+.014-.97*h if h>.02 else ZT+.014-h*.5)
            R1=[.0,.5*a,.93*a,a]+[a+(r0-a)*q_ for q_ in(.35,.7,1)]; R2=[r0+(r1-r0)*q_ for q_ in(0,.2,.4,.6,.8,1)]; G.append([pt(r) for r in R1]); U.append([uv(r*c,r*s_) for r in R1]); Gb.append([pt(r) for r in R2]); Ub.append([((CC-r*min(abs(c),abs(s_)))/1.42,(CC-r*k)/.84) for r in R2])
        grid('tcloth',G,U); grid('tlace',Gb,Ub); q=.80
    box('mahd',-q,q,-q,q,2.10,2.44); [lathe('mah',[(0,0),(.052,0),(.05,.04),(.040,.10),(.058,.19),(.066,.22),(.046,.26),(.050,.33),(.074,2.12)],(x*q,y*q,0),9) for x in(-1,1) for y in(-1,1)]; GRP[0]='main'
def stool(n):
    GRP[0]=n; O=[(.62*np.sign(math.cos(t))*abs(math.cos(t))**.32,.48*np.sign(math.sin(t))*abs(math.sin(t))**.32) for t in np.linspace(0,2*pi,33)[:-1]]; band('velvet',O,[(.13,-.02),(.16,.015),(.32,.03),(.47,.015),(.50,-.01)],(1,1)); cushion('velvet',O,[(.99,.50),(.96,.545),(.8,.60),(.45,.635),(0,.645)],lambda q:(q[0],q[1])); [cordt(ringp(O,z,.012),.016,5,True) for z in(.15,.495)]; [ball('mahd',(x*.45,y*.32,.075),(.075,.075,.075),n=4,m=8) for x in(-1,1) for y in(-1,1)]; quad('dark',[(-.5,-.4,.14),(-.5,.4,.14),(.5,.4,.14),(.5,-.4,.14)],[(0,0)]*4); GRP[0]='main'
def stand(n,urn=True):
    """tall inlaid stand with a fluted urn and a kentia palm (Welch)"""
    GRP[0]=n; w=.52; il,ip,ig=(0,.25,1-464/512,1-208/512),(272/1024,528/1024,1-464/512,1-208/512),(.6,.9,.1,.3)
    for i in range(4):
        t=i*pi/2; F=lambda u,v,d,t=t:((w+d)*math.sin(t)+u*math.cos(t),-(w+d)*math.cos(t)+u*math.sin(t),v)
        quad('inlay',[F(-.24,3.62,0),F(.24,3.62,0),F(.24,4.08,0),F(-.24,4.08,0)],R(*ip)); [quad('inlay',[F(x0,3.62,0),F(x1,3.62,0),F(x1,4.08,0),F(x0,4.08,0)],R(u0,u1,il[2],il[3])) for x0,x1,u0,u1 in((-w,-.24,0,.146),(.24,w,.104,.25))]
        c=[(math.cos(pi/4+t)*k*math.sqrt(2),math.sin(pi/4+t)*k*math.sqrt(2)) for k in(.44,.40)]; tl('mahog',c[0][0],c[0][1],1.10,3.60,.125,.175,dx=c[1][0]-c[0][0],dy=c[1][1]-c[0][1]); D=np.array(c[1])/np.linalg.norm(c[1]); Q=crom([(.565,1.03),(.52,.80),(.56,.50),(.70,.20),(.80,.10)],3); tube('mahog',[(D[0]*q,D[1]*q,z) for q,z in Q],np.interp(np.linspace(0,1,len(Q)),[0,.6,1],[.085,.06,.075]),6); ball('mahog',(D[0]*.80,D[1]*.80,.075),(.09,.09,.075),n=5,m=8)
        tube('mahog',[F(u,.70+.30*(1-(u/.36)**2)**.5 if abs(u)<.36 else .70,-.13) for u in np.linspace(-.36,.36,9)],.03,5)
    prism('mahog',[(-.60,-.60),(.60,-.60),(.60,.60),(-.60,.60)],4.08,4.13); prism('mahog',[(-.56,-.56),(.56,-.56),(.56,.56),(-.56,.56)],4.13,4.17); prism('mahog',[(-.55,-.55),(.55,-.55),(.55,.55),(-.55,.55)],3.57,3.62); prism('mahog',[(-.50,-.50),(.50,-.50),(.50,.50),(-.50,.50)],1.02,1.11)
    if urn: prism('urn',[(-.37,-.37),(.37,-.37),(.37,.37),(-.37,.37)],4.17,4.27,(0,1)); lathe('urn',[(.36,4.27),(.30,4.31),(.24,4.34),(.24,4.44),(.17,4.50),(.125,4.60),(.15,4.66),(.19,4.68),(.17,4.71),(.30,4.76),(.47,4.86),(.55,4.98),(.55,5.04),(.49,5.10),(.47,5.16),(.52,5.23),(.63,5.28),(.645,5.30),(.63,5.315),(.52,5.30),(.46,5.22)],(0,0,0),40,mod=lambda a,k:1+(.030*math.cos(20*a) if 9<=k<=12 else 0)); z0=5.2; rt=.47
    else: lathe('urn',[(.40,4.17),(.45,4.22),(.42,4.27),(.56,4.36),(.66,4.50),(.66,4.62),(.58,4.74),(.56,4.80),(.64,4.86),(.67,4.88),(.65,4.90),(.55,4.89),(.50,4.82)],(0,0,0),32); [(ball('urn',(.66*math.cos(t),.66*math.sin(t),4.56),(.09,.09,.13),n=5,m=8),tube('urn',[(.70*math.cos(t+u*.16),.70*math.sin(t+u*.16),4.50-.09*math.cos(u*1.4)) for u in np.linspace(-1,1,7)],.016,4,cap=False)) for t in np.arange(4)*pi/2+pi/4]; z0=4.8; rt=.5
    lathe('soil',[(rt,0),(0,.05)],(0,0,z0),14); rp=np.random.default_rng(23 if urn else 31); nf=9; H=3.0 if urn else 2.7
    for i in range(nf):
        a_=i*2.399+rp.uniform(-.25,.25); f=i/nf; top=H*(1-.55*f)*rp.uniform(.92,1.06); out=(.50+.75*f)*rp.uniform(.9,1.1); ca,sa=math.cos(a_),math.sin(a_); C=crom([(.03,0),(.08*out,top*.42),(.26*out,top*.74),(.60*out,top*.95),(1.02*out,top*.96),(1.42*out,top*.76)],4); m=len(C); k0=int(m*.46); P=C[k0:]; q_=len(P); wd=lambda j:.52*math.sin(pi*min(1,(j+.6)/(q_-.2))**.7)**.6*(1-.25*f) if j<q_-1 else .04
        KEEP.add(CID[0]); grid('frond',[[(ca*(q[0]+.03)-sa*w_,sa*(q[0]+.03)+ca*w_,z0+q[1]-abs(w_)*.55) for w_ in(-wd(j),0,wd(j))] for j,q in enumerate(P)],[[(j/(q_-1),v) for v in(0.,.5,1.)] for j in range(q_)]); tube('stem',[(ca*(q[0]+.03),sa*(q[0]+.03),z0+q[1]-.012) for q in C[:m-3]],np.linspace(.028,.011,m-3),4)
    GRP[0]='main'
both(easy,'i_rdea'); both(easy,'i_rdeb',True); oval('i_rdov'); oval('i_rdov~',True); both(tub,'i_rdtu'); both(sofa,'i_rdso',5.5); both(wtab,'i_rdwt'); both(ctable,'i_rdsq',True); both(ctable,'i_rdot',False); both(stool,'i_rdst'); both(stand,'i_rdpa'); both(stand,'i_rdpb',False)
def fc(x,y,tx,ty,j=0.): return (x,y,0.,math.degrees(math.atan2(-(tx-x),ty-y))+j)     # stands at x,y and faces tx,ty
TB=dict(bow=(-28.75,-90.1),aft=(-24.8,-96.4),fwd=(-24.5,-81.9),sq=(-18.6,-89.9),stb=(3.2,-89.1),cor=(5.7,-97.0),rec=(-18.6,-69.4),rp=(-26.55,-68.6),rw=(-19.0,-63.75),rs=(-11.5,-68.6))
INST['rdwt']=[(*TB['bow'],0,90.),(*TB['rp'],0,90.),(*TB['rw'],0,0.),(*TB['rs'],0,90.)]
INST['rdsq']=[(*TB['sq'],0,2.),(*TB['stb'],0,-3.),(*TB['rec'],0,45.)]; INST['rdot']=[(*TB['aft'],0,25.),(*TB['fwd'],0,43.),(*TB['cor'],0,20.)]
t=TB; INST['rdov']=[fc(-28.75,-93.3,*t['bow']),fc(-28.75,-86.95,*t['bow']),fc(-27.4,-96.2,*t['aft'],4),fc(-22.2,-95.2,*t['aft'],-5),fc(-22.5,-79.5,*t['fwd'],8),
    fc(-20.9,-90.1,*t['sq'],6),fc(-18.4,-92.6,*t['sq'],8),fc(-19.1,-87.0,*t['sq'],-6),fc(-15.95,-89.4,*t['sq'],6),fc(.75,-89.5,*t['stb'],4),fc(5.75,-88.8,*t['stb'],-4),fc(3.0,-91.7,*t['stb'],-4),fc(3.5,-86.5,*t['stb'],5),
    fc(3.2,-98.0,*t['cor']),fc(6.3,-94.4,*t['cor']),fc(-2.8,-100.3,-4,-90),fc(-1.8,-79.3,-1,-88),
    fc(-26.55,-71.8,*t['rp']),fc(-26.55,-65.4,*t['rp']),fc(-22.2,-63.75,*t['rw']),fc(-15.8,-63.75,*t['rw']),fc(-11.5,-71.8,*t['rs']),fc(-11.5,-65.4,*t['rs']),fc(-18.3,-72.1,*t['rec'],3),fc(-15.8,-69.7,*t['rec'],-4),fc(-18.8,-66.7,*t['rec']),fc(-21.4,-69.1,*t['rec'],4)]
INST['rdea']=[fc(-6.4,-86.2,-3,-80),fc(-26.5,-98.6,*t['aft']),fc(-26.35,-84.0,*t['fwd'],-8),fc(-26.35,-79.0,*t['fwd'],-6),fc(-12.9,-86.6,-19,-83),fc(-12.6,-94.4,-15,-91),fc(-15.9,-98.6,-11.5,-97.2),fc(-5.4,-97.2,-9.5,-97.0)]
INST['rdeb']=[fc(-9.6,-85.6,-9.9,-80),fc(-7.0,-93.4,-3,-91),fc(-9.6,-92.9,-9.9,-97)]; INST['rdtu']=[fc(-22.4,-83.6,*t['fwd'],-4),fc(1.2,-79.2,2.6,-86)]
INST['rdso']=[(-19.05,-101.45,0,0.),(-6.8,-76.75,0,180.),(2.95,-76.75,0,180.),(9.20,-88.75,0,90.),(7.35,-99.75,0,45.)]
INST['rdst']=[(-24.25,-84.15,0,-12.),(-24.3,-82.0,0,8.),(-18.7,-91.1,0,-4.),(-18.0,-90.0,0,10.),(-19.6,-70.9,0,30.),(-17.6,-70.7,0,-38.),(-14.3,-88.2,0,60.),(4.9,-99.0,0,50.)]
INST['rdpa']=[(9.15,-78.1,0,0),(9.2,-101.5,0,45),(-26.9,-101.4,0,120),(-26.6,-75.45,0,200),(-11.6,-75.45,0,300)]; INST['rdpb']=[(-27.0,-62.85,0,20),(-11.3,-62.85,0,150)]
for n,B in(('rdea',[(-1.3,1.3,-1.05,1.0,0,2.9)]),('rdeb',[(-1.15,1.15,-1.05,1.0,0,2.9)]),('rdtu',[(-1,1,-1,.95,0,2.7)]),('rdov',[(-1,1,-1.1,.9,0,3.0)]),('rdso',[(-2.8,2.8,-1.,1.,0,2.9)]),('rdwt',[(-1.8,1.8,-.95,.95,0,2.5)]),('rdsq',[(-1.4,1.4,-1.4,1.4,0,2.5)]),('rdot',[(-1.2,1.2,-1.2,1.2,0,2.5)]),('rdst',[(-.6,.6,-.45,.45,0,.6)]),('rdpa',[(-.6,.6,-.6,.6,0,5.)]),('rdpb',[(-.6,.6,-.6,.6,0,4.8)])): solid(n,B)
# ------------------------------------------------ light
[lamp(x,y,HC-1.75,265,(1,.91,.78),.45) for x,y in LS]; [lamp(x,y,HC-2.15,570,(1,.91,.78),.6) for x,y in LB]
for x,y,d in SC: t=math.radians(d); n=(-math.sin(t),math.cos(t)); lamp(x+n[0]*.75,y+n[1]*.75,7.75,22,(1,.74,.54),.25)
[lamp(x,y,2.45+1.98,7,(1,.70,.50),.12) for x,y in(TB[k] for k in('bow','rp','rw','rs'))]; lamp(CX,BY+.15,1.0,16,(1,.42,.14),.3)
for a,b,_,_ in LI: c=(a+b)/2; lamp(*FO(c,7.2,.35),105*(b-a),(.90,.95,1.),b-a-.4,'AREA',h=7.,to=FO(c,4.6,12))
for a,b,_,_ in LI: c=(a+b)/2; lamp(*FO(c,3.9,-1.3),42*(b-a),(.88,.95,1.),b-a-.4,'AREA',h=1.2,to=FO(c,11.6,.3))
lamp(*RF((WF[0]+WF[1])/2,7.2,.35),580,(.90,.95,1.),7.4,'AREA',h=7.,to=RF((WF[0]+WF[1])/2,4.6,12)); lamp(0,0,50,3.2,(1,.90,.76),.01,'SUN',to=(.62*50,.7*50,50-.42*50))
eyes=[(x,y,z) for x in(-26.5,-22.5,-16.,-8.,-1.,6.8) for y in(-100.6,-93.,-85.,-78.3) for z in(1.6,5.4,9.)]+[(x,y,z) for x in(-24.5,-19,-13.5) for y in(-71.9,-66.3) for z in(1.6,5.4,9.)]+[(-29.6,y,5.) for y in(-93,-85)]+[(CX,BY+2.6,z) for z in(1.2,4.2,7.5)]+[(-19.15,-73.8,z) for z in(4.,8.)]+[(CX+s*2.5,-89,10.2) for s in(-1,1)]
def look(p,d,fov): return (p,(p[0]+d[0]*10,p[1]+d[1]*10,p[2]+d[2]*10),fov)
_y,_p=math.radians(-145.12),math.radians(-4.87)
_at=lambda p,q:tuple((np.subtract(q,p)/np.linalg.norm(np.subtract(q,p))).tolist())
VIEWS=dict(chim=look((-15.5,-91.2,5.3),_at((-15.5,-91.2,5.3),(-9.6,-101.4,5.0)),58),clk=look((-12.2,-98.2,6.0),_at((-12.2,-98.2,6.0),(-9.96,-101.1,5.72)),38),rau=look((-28.85,-83.43,5.36),(.930,-.367,.013),86),oly=look((1.69,-82.57,5.05),(math.cos(_y)*math.cos(_p),math.sin(_y)*math.cos(_p),math.sin(_p)),64),welch=look((-24.06,-101.3,4.78),(.157,.987,-.033),63),
    curt=((-25.4,-90.6,5.0),(-31.5,-88.6,6.4),62),curt2=((-28.6,-87.6,4.9),(-31.1,-85.6,4.9),50),chair=((-21.6,-95.6,4.3),(-18.9,-89.4,2.2),46),easy=((-9.8,-81.2,4.4),(-13.2,-87.2,1.9),44),sofa=((-6.2,-82.6,4.4),(-6.9,-77,2.),52),fire=((-9.96,-91.4,5.0),(-9.96,-101.6,5.0),76),
    ceil=((-3.5,-86.,4.6),(-12.5,-93.5,11.6),80),door=((1.5,-85.8,5.2),(10.3,-82.4,5.2),66),recess=((-19.15,-78.6,5.3),(-19.15,-62,4.9),78),table=((-21.8,-66.0,4.6),(-19.0,-63.8,2.9),58),stand=((-22.4,-79.4,5.2),(-27.4,-75.6,4.7),58),wide=((7.6,-80.6,5.4),(-14,-93,4.6),84),bow=((-17.5,-83.8,5.4),(-30,-90.5,4.8),80),rug=((-10.,-93.5,5.4),(-10.4,-98.6,0.),60),cloth=((-16.2,-86.4,4.2),(-19.2,-89.4,2.1),46),pier=((-24.6,-88.5,5.6),(-27.7,-78.8,9.6),52),lampc=((-4.5,-86.5,6.5),(-2.4,-89.6,11.2),44))
if __name__=='__main__': turn_all(); finish('reading',eyes,VIEWS,[(-19.,-85.,5.4),(-2.5,-90.5,5.4),(-19.2,-69.,5.4)],None,sky=((.75,.86,1.),1.1),res=4096,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-50.5),fog=['#c3d3e0',.00052]))
