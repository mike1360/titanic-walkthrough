"""The forward second class staircase with its lift and entrance halls, Boat Deck down to F Deck. Ship frame in feet: x to starboard, y to the bow, z = 0 at the Boat Deck.
Measured in Bedford Lemere's photograph of Olympic's B Deck hall (Greenwich G10776) and in the Byron Company's of the lift on C Deck, both through cameras fitted to the floor tiles and the plan; outlines and doorways after The Shipbuilder's plates.
What is known and what is guessed: research/rooms/stair2f.md. The library (rooms/library2.py) lends its moulding and joinery helpers, tex_fix_soft.py the cane and cushions."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from collections import defaultdict
pi=math.pi; t_=open('rooms/library2.py').read(); exec(t_[t_.index('# --- shared ---'):t_.index('# --- end shared ---')]); exec(open('tex_fix_soft.py').read())
XC,YC,G,Y0=9.5,-349.7,.84,-349.6; N8=8*G; YL=Y0+N8; XL=3.2; YF=-350.05; XS=8.95; XW=9.08; YT=-334.2; GS,GX=7.49,11.68   # column, tread, first riser, landing edge, lift trunk, its front, string, lane wall, forward wall; girder underside and outer face
Z=dict(O=0.,A=-9.5,B=-18.5,C=-27.5,D=-38.,E=-47.,F=-55.5); TOP=dict(O=8.7,A=8.9,B=8.4,C=8.4,D=9.9,E=8.4,F=7.9)
HL=dict(O=(-356.,-9.6,9.6),A=(-355.,-9.6,9.6),D=(-357.,-9.95,10.4),E=(-355.9,-10.,10.1),F=(-355.5,-11.,9.75)); BG=dict(B=(-358.35,-27.2,27.4,-340.75),C=(-357.7,-29.8,29.8,-340.25))   # after wall, port and starboard wall, forward wall of the side halls
ST=[(a,b,Z[a],Z[b],(Z[a]+Z[b])/2,(Z[b]-Z[a])/18) for a,b in('FE','ED','DC','CB','BA','AO')]   # storeys from below: lower and upper deck, half landing, height of a step
# ---------------- floor taken up
claim('BOAT',[(-9.6,-356),(9.6,-356),(9.6,-333.1),(-9.6,-333.1)]); claim('A',[(-9.9,-355),(10.1,-355),(10.1,-333),(7,-331),(-7,-331),(-9.9,-333)])
claim('B',[(-27.2,-358.45),(27.4,-358.3),(27.4,-340.75),(10.3,-340.75),(10.3,-334),(-10.3,-334),(-10.3,-340.9),(-27.2,-340.9)]); claim('C',[(-29.8,-357.7),(29.8,-357.7),(29.8,-340.25),(10.4,-340.25),(10.4,-333.2),(-10.4,-333.2),(-10.4,-340.25),(-29.8,-340.25)])
claim('D',R(-9.95,10.4,-357,-332.7)); claim('E',R(-10,10.1,-355.9,-331.7)); claim('F',R(-11,9.75,-355.5,-332.1))
# ---------------- materials
AV=json.load(open('tex/s2_avg.json')); av=lambda n:tuple(AV[n]); FS=json.load(open('tex/fs_avg.json')); SG=json.load(open('tex/s2_sign.json')); V_=lambda **k:dict(k='varnish',**k)
OAK=dict(tex='s2_oak.jpg',nrm='oak_n.png',rough=.42,ns=.42,bakecol=av('s2_oak.jpg'))
mat('s2wall',**OAK,lm=True,web=V_(cut=2.2)); mat('s2base',**OAK,web=V_(cut=9.)); mat('s2oak',**OAK,web=V_(cut=3.)); mat('s2pan',**OAK,web=V_(cut=9.)); mat('s2turn',**OAK,web=V_(cut=3.,sharp=62)); mat('s2lf',**OAK,web=V_(cut=2.6)); mat('s2rail',tex='s2_rail.jpg',rough=.30,bakecol=av('s2_rail.jpg'),web=V_(cut=2.,sharp=50))
mat('s2ceil',(.80,.785,.735),.6,lm=True,web=dict(k='paint',cut=3.)); mat('s2wm',(.80,.785,.735),.5,web=dict(k='paint',cut=2.6)); mat('majol',(.83,.82,.76),.12,web=dict(k='enamel',cut=9.,sharp=60)); mat('bulb',(1.,.86,.66),.3,emit=3.0)
mat('floor2',tex='fs_tile_green.jpg',nrm='fs_tile_n.png',rough=.30,ns=.35,lm=True,bakecol=tuple(FS['fs_tile_green.jpg']),web=dict(k='stone',cut=2.5)); mat('s2tread',tex='sa_tread.jpg',rough=.42,lm=True,bakecol=tuple(json.load(open('tex/sa_avg.json'))['sa_tread.jpg']),web=dict(k='stone',cut=1.6)); mat('s2sill',(.50,.45,.36),.45,web=dict(k='stone',cut=3.))
mat('brass',(.72,.53,.27),.28,1.,web=dict(k='metal',cut=3.)); mat('s2nose',(.74,.56,.30),.36,.45,web=dict(k='metal',cut=2.)); mat('bronze',(.13,.080,.042),.36,.85,web=dict(k='metal',cut=3.)); mat('dark',(.012,.011,.010),.8)
mat('s2dg',tex='s2_door.jpg',rough=.22,emit=.26,two=True,bakecol=av('s2_door.jpg'),web=dict(k='glaze',cut=9.,glow=False)); mat('s2grl',tex='s2_grl.png',nrm='s2_grl_n.png',rough=.30,metal=.9,ns=1.,alpha=True,two=True,bakecol=(.42,.28,.11),web=dict(k='metal',cut=3.)); mat('obs',tex='s2_obs.jpg',rough=.22,emit=.46,two=True,bakecol=av('s2_obs.jpg'),web=dict(k='glaze',cut=9.,glow=False)); mat('dayg',(.86,.93,1.),.4,emit=1.7,two=True,web=dict(glow=False,cut=9.)); mat('pane',(.9,.95,.95),.03,web=dict(clear=1))
mat('s2sgn',tex='s2_sign.jpg',rough=.3,emit=.95,web=dict(glow=False,cut=9.)); mat('s2pic',tex='s2_pic.jpg',rough=.3,emit=1.0,web=dict(glow=False,cut=9.)); mat('s2dial',tex='r_clock.jpg',rough=.3,bakecol=(.82,.79,.70),web=dict(k='enamel'))
mat('cret',tex='s2_cret.jpg',nrm='gs_cloth_n.png',rough=.9,ns=.55,two=True,bakecol=av('s2_cret.jpg'),web=dict(k='linen',cut=1.6,sharp=60)); mat('cretc',(.165,.185,.105),.85,web=dict(k='linen',cut=9.,sharp=80)); CANE('cane')
mat('mahog',tex='of_mahog.jpg',rough=.30,bakecol=(.105,.032,.014),web=V_(cut=3.)); mat('moq',tex='of_moq.jpg',nrm='of_moq_n.png',rough=.9,ns=.6,bakecol=(.040,.050,.085),web=dict(k='pile',cut=2.)); mat('silk',tex='lb_silk.jpg',rough=.6,two=True,bakecol=(.62,.50,.30),web=dict(k='linen',cut=3.))
for q_ in 'ps': mat('x_room'+q_,tex=f's2_room_{q_}.jpg',rough=.4,emit=.92,bakecol=av(f's2_room_{q_}.jpg'),web={'glow':False,'cut':9.,'pass':1})
mat('x_deck',(.50,.36,.22),.7,web={'k':'wood','cut':9.,'pass':1}); mat('x_white',(.80,.80,.77),.5,web={'k':'paint','cut':9.,'pass':1})
# ---------------- which way a face looks is known when it is drawn, so nothing is left to the vote of the rays
WAY={}; nf=lambda F:np.subtract(F(0.,0.,1.),F(0.,0.,0.)).astype(float); FL=lambda z:(lambda u,v,d:(u,v,z+d)); CE=lambda z:(lambda u,v,d:(u,v,z-d)); lev=lambda F,z:(lambda u,v,d:F(u,v+z,d))
def way(c0,D): [WAY.setdefault(c,D) for c in range(c0,CID[0])]
def into(fn):
    def g(m,F,*a,**k): c0=CID[0]; fn(m,F,*a,**k); way(c0,nf(F))
    return g
_slab,_jamb,_run=slab,jamb,run; rect,wallr,ring,poly,around=[into(f) for f in(rect,wallr,ring,poly,around)]
def ended(fn):   # what is carried along a path: its two ends look along the path
    def g(m,path,*a,**k):
        c0=CID[0]; fn(m,path,*a,**k); p=np.asarray(path,float)
        if CID[0]-c0==3: WAY[c0+1]=p[0]-p[1]; WAY[c0+2]=p[-1]-p[-2]
    return g
loft,sweep,tube=[ended(f) for f in(loft,sweep,tube)]
def slab(m,F,u0,u1,v0,v1,d0,d1,**k): c0=CID[0]; _slab(m,F,u0,u1,v0,v1,d0,d1,**k); way(c0,('from',F((u0+u1)/2,(v0+v1)/2,(d0+d1)/2)))
def jamb(m,F,a,b,c,e,d0,d1,sill=False): c0=CID[0]; _jamb(m,F,a,b,c,e,d0,d1,sill); way(c0,('to',F((a+b)/2,(c+e)/2,(d0+d1)/2)))
_box=box
def box(*a,**k): c0=CID[0]; _box(*a,**k); way(c0,'asis')
def run(m,F,a,b,prof,ea=0,eb=0,D=None,**k):
    c0=CID[0]; _run(m,F,a,b,prof,ea,eb,**k); WAY[c0]=nf(F) if D is None else D; t=np.subtract(F(b,0.,0.),F(a,0.,0.)); c=c0+1
    for e,q in((ea,-t),(eb,t)):
        if e==0: WAY[c]=q; c+=1
def Q(m,P,D,uv=None,sc=(4.,2.),turn=False):
    P=np.asarray(P,float); a,b=np.linalg.norm(P[1]-P[0]),np.linalg.norm(P[3]-P[0]); o=float(P[0].sum()*.137%1); q=[(o,o),(o+a/sc[0],o),(o+a/sc[0],o+b/sc[1]),(o,o+b/sc[1])] if not turn else [(o,o),(o,o+a/sc[1]),(o+b/sc[0],o+a/sc[1]),(o+b/sc[0],o)]; c0=CID[0]; quad(m,P,uv or q); way(c0,D)
def turn_all(again=False):   # again: after the kit has let rays vote once more on the repeated shapes. A leaf whose front is covered by mouldings lost that vote and stood open to the sea
    n_=0
    for k,a in ACC.items():
        if not a['f'] or again and not k[0].startswith('i_'): continue
        V=np.concatenate(a['v']); by=defaultdict(list); [by[c].append(i) for i,c in enumerate(a['c'])]
        for c,I in by.items():
            w=WAY.get(c)
            if again and (w is None or isinstance(w,str) or c in kit.TWIN): continue
            if isinstance(w,str): k[0].startswith('i_') or KEEP.add(c); continue
            q=[V[list(a['f'][i])] for i in I]; n=[np.cross(x-x[0],np.roll(x,-1,0)-x[0]).sum(0) for x in q]; m=[x.mean(0) for x in q]
            if w is None or isinstance(w[0],str): o=np.mean(m,0) if w is None else np.asarray(w[1],float); s=sum(float(b@(e-o)) for b,e in zip(n,m))*(-1 if w is not None and w[0]=='to' else 1)
            else: s=float(np.sum(n,0)@np.asarray(w,float))
            if abs(s)>1e-7 and not k[0].startswith('i_'): KEEP.add(c)
            if s<0:
                for i in I: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]; n_+=1
    print('FLIPPED  again' if again else 'TURNED',n_,'faces')
import kit; vote_=kit.orient
def orient_(*a,**k): r=vote_(*a,**k); turn_all(True); return r
kit.orient=orient_
# ---------------- oak panelling after the photograph: skirting, two rows of panels, dado rail, a tall and a small panel, cornice
rn=np.random.default_rng(7); rr=lambda:(float(rn.random()),float(rn.random()))
BO=[(0,0),(.012,.045),(.045,.062),(.085,.038),(.105,.010)]; SK=[(0,0),(.10,0),(.10,.31),(.07,.36),(.035,.41),(0,.41)]; DR=[(0,2.90),(.03,2.91),(.055,2.95),(.10,2.98),(.115,3.02),(.10,3.06),(.05,3.08),(0,3.08)]; CO=[(0,0),(.04,.02),(.05,.08),(.11,.14),(.13,.20),(.20,.26),(.26,.34),(.30,.36),(.30,.41),(0,.43)]; ARC=[(0,-.03),(0,.05),(.03,.075),(.08,.06),(.15,.085),(.19,.085),(.22,.05),(.22,0)]
def pan(F,u0,u1,v0,v1,d=0.,m='s2pan',field=.12,rise=.022,turn=True):
    if u1-u0<.24 or v1-v0<.24: return
    ring(m,F,R(u0,u1,v0,v1),[(q,d+h) for q,h in BO]); i,h=BO[-1]; h+=d; a,b,c,e=u0+i,u1-i,v0+i,v1-i; g=min(field,(b-a)/3.2,(e-c)/3.2); ring(m,F,R(a,b,c,e),[(0,h),(g,h+rise)]); rect(m,F,a+g,b-g,c+g,e-g,h+rise,turn=turn,off=rr())
def ppan(F,P,d=0.,m='s2pan',field=.12,rise=.022):   # the same for a panel with sloping edges
    ring(m,F,P,[(q,d+h) for q,h in BO]); i,h=BO[-1]; h+=d; I=inset(P,i); ring(m,F,[tuple(p) for p in I],[(0,h),(field,h+rise)]); o=rr(); poly(m,F,[tuple(p) for p in inset(I,field)],h+rise,uvf=lambda u,v:(v/4+o[0],u/2+o[1]))
def rails(F,a,b,P,lo,hi,ok=None):
    if b-a<.24: return
    v=lo
    for p,q in list(P)+[(hi,hi)]:
        if p-v>.05 and (ok is None or ok(a,b,p)): rect('s2oak',F,a,b,v,p,.006,off=rr())
        v=q
def stiles(F,p,q,C,S):   # the uprights between the columns C of panels, in lengths S, each with its own light
    x=[p]+[v for c in C for v in c]+[q]
    for a,b in zip(x[::2],x[1::2]):
        o=rr(); b-a>.02 and [rect('s2oak',F,a,b,lo,hi,.006,turn=True,off=o) for lo,hi in S if hi-lo>.02]
def rim(F,a,b,c,e,H=None):   # the framing round one panel or opening H, or a plain board
    for x,y,v,w,t in(((a,H[0],c,e,True),(H[1],b,c,e,True),(H[0],H[1],c,H[2],False),(H[0],H[1],H[3],e,False)) if H else ((a,b,c,e,False),)):
        if y-x>.02 and w-v>.02: rect('s2oak',F,x,y,v,w,.006,turn=t,off=rr())
def cut(a,b,C):   # what is left of a..b without the pieces C
    out=[(a,b)]
    for p,q in C:
        o=[]
        for x,y in out:
            if q<=x or p>=y: o.append((x,y)); continue
            if p-x>.02: o.append((x,p))
            if y-q>.02: o.append((q,y))
        out=o
    return out
def parts(a,b,gap=.17,w=(1.0,1.67)):   # narrow, wide, narrow, as in the photograph, fitted to the length
    best=None
    for n in[1,2]+list(range(3,61,2)):
        ws=[1.3]*n if n<3 else [w[i%2] for i in range(n)]; k=(b-a-(n+1)*gap)/sum(ws)
        if k<=.15: break
        if best is None or abs(math.log(k))<best[0]-1e-9: best=(abs(math.log(k)),ws,k)
    out=[]; x=a+gap
    for q in(best[1] if best else []): out.append((x,x+q*best[2])); x+=q*best[2]+gap
    return out
def surround(m,F,a,b,h,pr=ARC,v0=0.,tr=(1.,1.)):   # architrave up one side, across and down the other
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(np.asarray(pr,float),axis=0).T))]; P=lambda q:[(a-q*tr[0],v0),(a-q*tr[0],h+q),(b+q*tr[1],h+q),(b+q*tr[1],v0)]; c0=CID[0]
    for i in range(3): L=(h,b-a,h)[i]; grid(m,[[F(*P(q)[k],d) for q,d in pr] for k in(i,i+1)],[[(l/4+.31*i,x/2+.17*i) for x in s] for l in(0,L)])
    way(c0,nf(F))
def oakwall(F,u0,u1,z,H,doors=(),wins=(),ea=1,eb=1,zc=None,rows=((3.39,6.0),(6.25,6.99)),skip=(),dado=True,low=True,pw=(1.0,1.67)):
    f=lev(F,z); zc=zc if zc is not None else (7.57 if H>=8.15 else H-.45); top=min(zc+.43,H); hs=[(a,b,0.,h) for a,b,h in doors]+[tuple(w) for w in wins]
    wallr('s2base',f,u0,u1,0.,top,hs,0.,turn=True)
    if H-top>.03: wallr('s2ceil',f,u0,u1,top,H,[h for h in hs if h[3]>top],0.)
    D=[(a-.22,b+.22) for a,b,h in doors]; en=lambda p,q:(ea if p<=u0+1e-6 else 0,eb if q>=u1-1e-6 else 0)
    if low:
        for p,q in cut(u0,u1,D):
            if q-p<.06: continue
            run('s2oak',f,p,q,SK,*en(p,q)); run('s2oak',f,p,q,DR,*en(p,q))
            stiles(f,p,q,parts(p,q,w=pw) if dado else [],[(.41,2.91)])
            for a,b in(parts(p,q,w=pw) if dado else []): pan(f,a,b,.70,1.92); pan(f,a,b,2.15,2.70,field=.07); rails(f,a,b,[(.70,1.92),(2.15,2.70)],.41,2.91)
    for p,q in cut(u0,u1,D+[(a-.2,b+.2) for a,b,c,e in wins]+list(skip)):
        stiles(f,p,q,parts(p,q,w=pw),[(3.08,(3.08+zc)/2),((3.08+zc)/2,zc+.02)])
        for a,b in parts(p,q,w=pw): [pan(f,a,b,c,e,field=.12 if e-c>1.3 else .07) for c,e in rows]; rails(f,a,b,rows,3.08,zc+.02)
    for a,b,h in doors: pan(f,a+.05,b-.05,h+.33,zc-.14,field=.07) if zc-h>.85 else None; h<zc and rim(f,a-.23,b+.23,h+.2,zc+.02,(a+.05,b-.05,h+.33,zc-.14) if zc-h>.85 else None)
    for a,b,c,e in wins: pan(f,a+.05,b-.05,e+.32,zc-.14,field=.07) if zc-e>.85 else None; rim(f,a-.21,b+.21,e+.15,zc+.02,(a+.05,b-.05,e+.32,zc-.14) if zc-e>.85 else None); rim(f,a-.21,b+.21,3.08,c-.15)
    for p,q in cut(u0,u1,[(a,b) for a,b,h in doors if h>zc]): run('s2oak',f,p,q,[(d,v+zc) for d,v in CO],*en(p,q))
def hang(name,F,a,b,z,d=-.16,inward=True):   # a leaf hung at u=a, shut against u=b
    P,Q_=np.array(F(a,z,d),float),np.array(F(b,z,d),float); n_=np.array(F(a,z,d+1.),float)-P; t=Q_-P; w_=float(np.linalg.norm(t)); s=1 if t[0]*n_[1]-t[1]*n_[0]>0 else -1; swing(name,P[0],P[1],P[2],math.degrees(math.atan2(t[1],t[0])),w_,s if inward else -s)
def door(F,z,a,b,h,to=None,kind='door',lf=None,hinge=0,d=-.18,inward=True,deep=.40,tr=(1.,1.),sill='s2sill'):
    f=lev(F,z); surround('s2oak',f,a,b,h,tr=tr); jamb('s2wall',f,a,b,0,h,-deep,0.); Q(sill,[F(a,z+.012,-deep),F(b,z+.012,-deep),F(b,z+.012,.02),F(a,z+.012,.02)],(0,0,1.),sc=(3.182,3.182))
    if to: portal(F,a,b,h,to,z=z,kind=kind)
    if lf: g=d-.075 if inward else d+.075; g0,g1=(g-.09,g) if inward or 1 else (g,g+.09); [slab('s2oak',f,p,q,u,v,g0,g1,turn=v-u>1) for p,q,u,v in((a,a+.10,0,h),(b-.10,b,0,h),(a,b,h-.16,h))]; fb=lambda u,v,d:f(u,v,g0-d); [rect('s2oak',fb,p,q,u,v,0.,turn=v-u>1) for p,q,u,v in((a,a+.10,0,h),(b-.10,b,0,h),(a,b,h-.16,h)) if to in('promb','promc','boatdeck')]   # their backs are seen from outside
    if lf=='pair': c=(a+b)/2; hang('s2dgl',F,a,c,z+.03,d,inward); hang('s2dgl',F,b,c,z+.03,d,inward)
    elif lf: hang(lf,F,*((b,a) if hinge else (a,b)),z+.03,d,inward)
def sash(f,a,b,c,e,nx,nz,glass,d=-.17,w=.02):   # a glazed window in the oak: frame, bars and lights
    ring('s2oak',f,R(a,b,c,e),[(-.20,0),(-.20,.05),(-.12,.075),(-.03,.055),(.0,.03),(.03,-.02),(.05,d)]); rect(glass,f,a,b,c,e,d,sc=(1.,1.))
    for i in range(1,nx): u=a+(b-a)*i/nx; slab('s2oak',f,u-w,u+w,c+.04,e-.04,d,d+.09)
    for i in range(1,nz): v=c+(e-c)*i/nz; slab('s2oak',f,a+.04,b-.04,v-w,v+w,d,d+.085)
def great(f,a,b,c,e,r=.62,nx=8,d=-.17,w=.02):   # window to the smoking room: round upper corners, clear glass, eight by four panes (Welch's photograph from the other side)
    P=[(a,c),(b,c)]+[(b-r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(0,pi/2,7)]+[(a+r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(pi/2,pi,7)]; around('s2oak',f,P,a-.02,b+.02,c-.02,e+.02,-.004); ring('s2oak',f,P,[(-.20,0),(-.20,.05),(-.12,.075),(-.03,.055),(.0,.03),(.03,-.02),(.05,d)]); poly('pane',f,P,d)
    top=lambda u:e if a+r<=u<=b-r else e-r+math.sqrt(max(0,r*r-(a+r-u if u<a+r else u-b+r)**2)); lim=lambda v:0 if v<=e-r else r-math.sqrt(max(0,r*r-(v-e+r)**2))
    for i in range(1,nx): u=a+(b-a)*i/nx; slab('s2oak',f,u-w,u+w,c+.04,top(u)-.03,d,d+.09)
    for q in(.20,.50,.815): v=c+(e-c)*q; slab('s2oak',f,a+lim(v)+.04,b-lim(v)-.04,v-w,v+w,d,d+.085)
# ---------------- stairs. t: feet along the flight from its foot; starboard flights climb forward to the half landing, port ones from there aft to the next deck
_rect0,_Q0=rect,Q   # the tiles: which are light and which dark is read from the photographs of B and C Deck
def rect(m,*a,**k): return _rect0(m,*a,**(dict(k,off=(1/6,1/6)) if m=='floor2' else k))
def Q(m,P,D,uv=None,**k): return _Q0(m,P,D,uv=[(p[0]/3.182+1/6,p[1]/3.182+1/6) for p in P] if m=='floor2' and uv is None else uv,**k)
CANE('canw',bake=(.80,.76,.66)); mat('cret',tex='s2_cret2.jpg',nrm='gs_cloth_n.png',rough=.9,ns=.55,two=True,bakecol=(.055,.066,.031),web=dict(k='linen',cut=1.6,sharp=60)); mat('cretc',(.090,.115,.065),.85,web=dict(k='linen',cut=9.,sharp=80))   # pale wicker with a dark cover: photograph; the colours are guesses
nose=lambda k,s:(lambda t,z0=(ST[k][2] if s>0 else ST[k][4])+ST[k][5],q=ST[k][5]/G:z0+t*q); yy=lambda s,t:Y0+t if s>0 else YL-t
RAIL=[(-.24,-.085),(-.24,.085),(-.17,.095),(-.13,.15),(-.05,.16),(-.01,.115),(0,.05),(0,-.05),(-.01,-.115),(-.05,-.16),(-.13,-.15),(-.17,-.095)]; WRAIL=[(-.17,-.05),(-.17,.05),(-.10,.09),(-.03,.08),(0,.035),(0,-.035),(-.03,-.08),(-.10,-.09)]; UP=(0,0,1.)
def ground(s,X,nx,P,m='s2wall'): c0=CID[0]; add(m,[(s*X,yy(s,t),z) for t,z in P],[tuple(range(len(P)))],[[(z/4,yy(s,t)/2) for t,z in P]]); way(c0,(s*nx,0,0))
WR=[(0,2.40),(.06,2.41),(.10,2.46),(.17,2.49),(.25,2.54),(.30,2.61),(.315,2.69),(.28,2.77),(.20,2.815),(.10,2.83),(0,2.83)]
def scroll(F,t0,m='s2rail',R0=.255,w=.325):   # the handrail curls under at its foot
    n=26; A=np.linspace(pi/2,pi/2+3.3*pi,n); r=np.linspace(R0,.045,n); c=(t0,2.83-R0); P=[(c[0]+q*math.cos(a),c[1]+q*math.sin(a)) for a,q in zip(np.linspace(pi/2,pi/2+2*pi,25)[:-1],[R0-.045*math.sin(pi*i/24)**2 for i in range(24)])]
    c0=CID[0]; grid(m,[[F(*p,d) for d in(0,w-.03,w)] for p in P+P[:1]],[[(i*.03,d/2) for d in(0,w-.03,w)] for i in range(25)]); way(c0,('from',F(c[0],c[1],w/2))); poly(m,F,P,w); tube(m,[F(c[0]+(q-.02)*math.cos(a),c[1]+(q-.02)*math.sin(a),w) for a,q in zip(A,r)],[.030-.012*i/n for i in range(n)],5,cap=False)
def rake(F,N,top=9e9,rail=True,tall=True,crown=True,first=0):   # one side of a flight: skirting, dado, handrail and tall panels, all on the slope
    rect('s2oak',F,0,N8,-.72,.36,.055); run('s2oak',F,0,N8,[(0,.34),(.055,.34),(.07,.38),(.05,.43),(0,.44)]); lim=lambda t,v:min(v,top-.22-N(t)); flip=lambda C:[(N8-b,N8-a) for a,b in C[::-1]] if first else C
    def col(t0,t1,v0,v1,field=.12):
        if lim(t1,v1)-v0<.34 and lim(t0,v1)-v0>.6: t1=max([t for t in np.linspace(t0,t1,25) if lim(t,v1)-v0>=.34])
        p,q=lim(t0,v1),lim(t1,v1)
        if min(p,q)-v0>.33 and t1-t0>.45: ppan(F,[(t0,v0),(t1,v0),(t1,q),(t0,p)],field=min(field,(t1-t0)/5))
    def sti(C,lo,hi):
        x=[0.]+[v for c in C for v in c]+[N8]
        for p,q in zip(x[::2],x[1::2]):
            a,b=lim(p,hi),lim(q,hi); o=rr()
            if q-p>.02 and min(a,b)-lo>.05: poly('s2oak',F,[(p,lo),(q,lo),(q,b),(p,a)],.006,uvf=lambda u,v:(v/4+o[0],u/2+o[1]))
    fits=lambda a,b,v:max(lim(a,v),lim(b,v))>=v-1e-6 and min(lim(a,v),lim(b,v))>=v-1e-6
    for a,b in flip([(.15,1.15),(1.35,2.6),(2.8,5.8),(5.98,6.60)]): col(a,b,.62,1.74); col(a,b,1.90,2.27,.06); rails(F,a,b,[(.62,1.74),(1.90,2.27)],.44,2.42 if rail else 2.6,fits)
    sti(flip([(.15,1.15),(1.35,2.6),(2.8,5.8),(5.98,6.60)]),.44,2.42 if rail else 2.6)
    if tall:
        sti(flip([(.22,2.6),(2.8,5.8),(5.98,6.60)]),2.84,6.92)
        for a,b in flip([(.22,2.6),(2.8,5.8),(5.98,6.60)]):
            col(a,b,3.10,6.72); rails(F,a,b,[(3.10,6.72)],2.84,6.92,fits)
            if top<9e8 and crown and top-N(b)>8.1: ppan(F,[(a,7.42),(b,7.42),(b,top-.35-N(b)),(a,top-.35-N(a))])
        if crown: run('s2oak',F,0,N8,[(0,6.92),(.05,6.94),(.07,7.0),(.13,7.06),(.15,7.14),(0,7.18)])
    if rail: run('s2rail',F,.30,N8,WR); scroll(F,.30)
def steps(k,s,xo):
    L,U,a,b,m,r=ST[k]; z0=a if s>0 else m; e=1. if s>0 else -1.; T=lambda t,x,z:(s*x,yy(s,t),z); D=(0,-e,0)
    for i in range(9):
        t,z=i*G,z0+(i+1)*r; Q('s2wall',[T(t,XL,z-r),T(t,xo,z-r),T(t,xo,z-.05),T(t,XL,z-.05)],D)
        c0=CID[0]; pr=[(0,-.10),(-.04,-.10),(-.07,-.075),(-.075,-.035),(-.055,-.004),(-.03,0),(.06,0)]; grid('s2oak',[[T(t+q,x,z+h) for q,h in pr] for x in np.linspace(XL,xo,4)],[[(x/4,j*.02+i*.13) for j in range(len(pr))] for x in np.linspace(XL,xo,4)]); way(c0,(0,-e*.6,1.)); x0,x1=XL+.30,xo-.30
        c0=CID[0]; grid('s2nose',[[T(t+q,x,z+h) for q,h in((-.077,-.045),(-.066,-.002),(-.03,.012),(.05,.012),(.055,.0))] for x in(x0,x1)],[[(0,0)]*5]*2); way(c0,(0,-e*.4,1.))
        if i<8: [Q('s2oak',[T(t+.06,p,z),T(t+.06,q,z),T(t+G,q,z),T(t+G,p,z)],UP) for p,q in((XL,x0),(x1,xo))]; Q('s2tread',[T(t+.05,x0,z+.008),T(t+.05,x1,z+.008),T(t+G,x1,z+.008),T(t+G,x0,z+.008)],UP,sc=(2.,2.))
    N=nose(k,s); xs=XW if xo>8.9 else 9.03; Q('s2ceil',[T(0,XL,N(0)-1.09),T(0,xs,N(0)-1.09),T(N8,xs,N(N8)-1.09),T(N8,XL,N(N8)-1.09)],(0,0,-1.))
    FU=lambda u,v,d:(s*(XL+u),yy(s,v),N(v)-1.09-d); w=xs-XL; [ring('s2wm',FU,R(.35,w-.35,p,q),[(0,0),(.02,.045),(.07,.055),(.11,.02),(.12,0)]) for p,q in((.35,N8/2-.12),(N8/2+.12,N8-.35))]
BALT=[.47+.605*i for i in range(11)]; INST['standbal']=[]; INST['standbals']=[]; INST['standbalo']=[]   # level, on a slope beside a wall, on a slope open to the hall: each takes its light from one of its own kind
def balustrade(k,s,wall):   # the sloping balustrade on its string. wall: the string lies against a wall
    L,U,a,b,m,r=ST[k]; N=nose(k,s); xo=9.03 if not wall else XW; F=lambda u,v,d:(s*(8.87-d),yy(s,u),N(u)+v); rect('s2oak',F,0,N8,-.72,.38,0.)
    for t,q in((0,-s),(N8,s)): y,v=yy(s,t),N(t); Q('s2oak',[(s*8.87,y,v-.72),(s*xo,y,v-.72),(s*xo,y,v+.38),(s*8.87,y,v+.38)],(0,q,0),turn=True)   # the ends of the string
    if not wall:
        FO=lambda u,v,d:(s*(9.03+d),yy(s,u),N(u)+v); rect('s2oak',FO,0,N8,-1.09,.38,0.); pan(FO,.5,N8-.3,-.80,.12,turn=False); run('s2oak',FO,0,N8,[(0,-1.09),(.045,-1.08),(.045,-1.0),(.02,-.95),(0,-.95)])
    run('s2oak',lambda u,v,d:(s*(8.95+d),yy(s,u),N(u)+v),0,N8,[(-.08,.36),(-.115,.375),(-.125,.42),(-.10,.455),(.10 if not wall else .13,.455)]+([(.125,.42),(.115,.375),(.08,.36)] if not wall else []),D=UP)
    INST['standbals' if wall else 'standbalo']+=[(s*XS,yy(s,t if s>0 else N8-t),N(t if s>0 else N8-t),90.*s) for t in BALT]; f=1. if s>0 else -1.
    Pt=[(t,3.02) for t in np.linspace(.42,N8,8)] if s>0 else [(t,3.02) for t in np.linspace(0,N8-.42,8)]; P=[(s*XS,yy(s,t),N(t)+v) for t,v in Pt]; z1=(a if s>0 else b)+3.60; zc=N(.1)+3.05 if s>0 else N(N8-.1)+3.05
    foot=[(s*8.955,Y0+.22,zc+.03),(s*9.0,Y0+.06,(zc+z1)/2),(s*9.12,YC+.02,z1),(s*9.32,YC,z1+.03)]; P=foot[::-1]+P if s>0 else P+foot; loft('s2rail',[tuple(p) for p in(crom(P,2))],UP,RAIL)
def lane(k,s):
    L,U,a,b,m,r=ST[k]; N=nose(k,s); S1=(lambda t:nose(k+1,s)(t)-1.09) if k<5 else (lambda t:2.9); oL,oU=L in 'BC',U in 'BC'; low=lambda t:N(t)-1.09; opn=s>0 and oL
    steps(k,s,8.88 if opn else XW); FI=lambda u,v,d:(s*(XL+d),yy(s,u),N(u)+v); FO=lambda u,v,d:(s*(XW-d),yy(s,u),N(u)+v); ground(s,XL,1,[(0,low(0)),(N8,low(N8)),(N8,S1(N8)),(0,S1(0))]); rake(FI,N,top=2.9 if k==5 else 9e9,crown=k<5 or s>0,first=s<0)
    if opn:   # open side: the lane wall begins above the girder
        zg=a+GS; tp=b if oU else 9e9; P=[(0,zg),(N8,zg)]; f=lambda t:min(S1(t),tp); tx=(b-S1(0))/(S1(N8)-S1(0))*N8 if oU else None; P+=[(N8,f(N8))]+([(tx,b)] if oU else [])+[(0,f(0))]; ground(s,XW,-1,P); balustrade(k,s,False); return
    if s<0 and oU: ground(s,XW,-1,[(0,low(0)),(N8,low(N8)),(N8,b),(0,b)]); rake(FO,N,top=b,rail=False,tall=False); balustrade(k,s,True)
    elif k==5:
        q=(.2,N8) if s>0 else (0,N8-.2); ground(s,XW,-1,[(q[0],low(q[0])),(q[1],low(q[1])),(q[1],2.9),(q[0],2.9)]); p=(0,.2) if s>0 else (N8-.2,N8); ground(s,XW,-1,[(p[0],low(p[0])),(p[1],low(p[1])),(p[1],0),(p[0],0)]); rake(FO,N,top=2.9,crown=s>0,first=s<0)
    else:
        f=lambda t:min(S1(t),b if oU else 9e9); P=[(0,low(0)),(N8,low(N8)),(N8,f(N8))]
        if oU: P.append(((b-S1(0))/(S1(N8)-S1(0))*N8,b))
        ground(s,XW,-1,P+[(0,f(0))]); rake(FO,N,top=b if oU else 9e9,first=s<0)
    if s<0 and oL:   # what the hall below sees of this flight: string, and the corner over it filled in under the girder
        zg=a+GS; X=9.2; Fo=lambda u,v,d:(s*(X+d),yy(s,u),N(u)+v); tq=lambda v:(zg-N(0)-v)/(r/G); t1=min(tq(-1.09),N8); t2=tq(.40); ground(s,X,1,[(0,low(0)),(t1,low(t1)),(0,zg)],'s2wall')
        ppan(Fo,[(.3,-.80),(tq(-.80)-.55,-.80),(tq(.1)-.35,.10),(.3,.10)],field=.1); ppan(Fo,[(.3,.72),(tq(.72)-.45,.72),(.3,zg-.25-N(.3))],field=.1)
        ground(s,XW,-1,[(t1,zg),(N8,zg),(N8,low(N8))]); run('s2oak',Fo,0,t2,[(0,.34),(.045,.355),(.055,.40),(.02,.45),(0,.45)]); run('s2oak',Fo,0,t1-.1,[(0,-1.09),(.045,-1.08),(.045,-1.0),(.02,-.95),(0,-.95)]); Q('s2oak',[(s*XW,yy(s,0),low(0)),(s*X,yy(s,0),low(0)),(s*X,yy(s,t1),low(t1)),(s*XW,yy(s,t1),low(t1))],(0,0,-1.))
for k in range(6):
    for s in(1,-1): lane(k,s)
    if k<5:
        U,b=ST[k][1],ST[k][3]
        for s in(1,-1):
            zz=(nose(k+1,1)(0) if s>0 else nose(k,-1)(N8))-1.09; zs_=Z[ST[k][0]]+TOP[ST[k][0]]
            for D in((0,1.,0),(0,-1.,0)): Q('s2wm',[(s*XL,Y0+.002*D[1],min(zz,zs_)-.02),(s*XW,Y0+.002*D[1],min(zz,zs_)-.02),(s*XW,Y0+.002*D[1],max(zz,zs_)+.02),(s*XL,Y0+.002*D[1],max(zz,zs_)+.02)],D)
def newel(x,y,z,w=.20,h=3.12):   # square post with a cap, into which a handrail dies
    box('s2oak',x-w,x+w,y-w,y+w,z-.6,z+h,grain='z',skip='-z'); S=[(x+a*w,y+b*w,z) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; sweep('s2oak',S,[(0,0),(.045,0),(.045,.30),(.02,.38),(0,.40)],closed=True); sweep('s2oak',S,[(0,h-.16),(.02,h-.14),(.05,h-.07),(.055,h),(.03,h+.05),(-w,h+.09)],closed=True)
for k,(L,U,a,b,m,r) in enumerate(ST):
    oL,oU=L in 'BC',U in 'BC'; newel(XL+.20,YL-.10,m); newel(-XL-.20,Y0-.12,b)
    if not oL: newel(XW-.20,YL-.10,m)
    if not oU: newel(-XW+.20,Y0-.12 if U!='O' else -349.62,b)
# ---------------- the half landings
def post(x0,x1,y0,y1,z0,z1,cap=False): box('s2oak',x0,x1,y0,y1,z0,z1,grain='z'); sweep('s2oak',[(x,y,z0) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],[(0,0),(.05,0),(.05,.33),(.025,.41),(0,.43)],closed=True)
BE=[(-.30,1.),(-.30,.87),(-.25,.80),(-.25,.17),(-.20,.11),(-.20,0),(.20,0),(.20,.11),(.25,.17),(.25,.80),(.30,.87),(.30,1.)]
def beam(p,a,b,z0,h=.54,ax='x',m='s2wm',ends=False):
    if ends:
        for u,q_ in((a,-1),(b,1)): c0=CID[0]; add(m,[((u,p+q) if ax=='x' else (p+q,u))+(z0+v*h,) for q,v in BE],[tuple(range(len(BE)))],[[(q,v) for q,v in BE]]); way(c0,(q_,0,0) if ax=='x' else (0,q_,0))
    n=max(1,round(abs(b-a)/5)); c0=CID[0]; grid(m,[[((u,p+q) if ax=='x' else (p+q,u))+(z0+v*h,) for q,v in BE] for u in np.linspace(a,b,n+1)],[[(u/4,j*.05) for j in range(12)] for u in np.linspace(a,b,n+1)]); way(c0,(0,0,-1.))
OC=8.25; OR=((3.39,7.0),(7.25,7.95))
def upper(F,u0,u1,wins=(),ea=1,eb=1):   # the wall round the well from the dado rail of the Boat Deck up to its ceiling, with the round-headed windows
    H_=[(u-1.5,u+1.5,3.1,8.22) for u in wins]; wallr('s2base',F,u0,u1,2.9,8.7,H_,0.,turn=True); run('s2oak',F,u0,u1,DR,ea,eb); run('s2oak',F,u0,u1,[(d,v+OC) for d,v in CO],ea,eb)
    for p,q in cut(u0,u1,[(u-1.5,u+1.5) for u in wins]):
        stiles(F,p,q,parts(p,q),[(3.08,5.6),(5.6,OC+.02)])
        for a,b in parts(p,q): [pan(F,a,b,c,e,field=.12 if e-c>1.3 else .07) for c,e in OR]; rails(F,a,b,OR,3.08,OC+.02)
    for u in wins:
        P=arch(u,3.3,1.225,3.6,12); around('s2wall',F,P,u-1.5,u+1.5,3.1,8.22,0.); ring('s2oak',F,P,[(-.20,0),(-.20,.05),(-.12,.085),(-.03,.06),(0,.02),(0,-.03)]); c0=CID[0]; L=np.r_[0,np.cumsum([math.dist(P[i],P[(i+1)%len(P)]) for i in range(len(P))])]; grid('s2oak',[[F(*P[i%len(P)],d) for d in(-.03,-.45,-.82)] for i in range(len(P)+1)],[[(L[i]/4,-d/2) for d in(-.03,-.45,-.82)] for i in range(len(P)+1)]); way(c0,('to',F(u,5.6,-.4)))
        poly('pane',F,P,-.80); [slab('bronze',F,u+q-.04,u+q+.04,3.3,7.0,-.80,-.72) for q in(-.42,.42)]; [slab('bronze',F,u-1.225,u+1.225,3.3+3.6*(j+1)/4-.04,3.3+3.6*(j+1)/4+.04,-.80,-.73) for j in range(4)]; tube('bronze',[F(u+.42*math.cos(q),6.9+.42*math.sin(q),-.76) for q in np.linspace(0,pi,9)],.045,4,cap=False)
        lamp(*F(u,5.4,-.55),620,(.88,.94,1.),2.2,'AREA',h=4.2,to=F(u,4.6,6.))
for k,(L,U,a,b,m,r) in enumerate(ST):
    H=ST[k+1][4]+ST[k+1][5]-1.09-m if k<5 else 7.65; rect('floor2',FL(m),-XW,XW,YL,YT,sc=(3.182,3.182)); e=k==5; kw=dict(rows=((3.39,6.9),)) if e else {}; W=[(WY(YT,-1),-XW,XW,1,1),(WX(XW,-1),YL+.18,YT,0,1),(WX(-XW,1),YL+.18,YT,0,1),(WY(YL,1),-2.95,2.95,0,0)]
    for F,p,q,ea,eb in W:
        if e: f=lev(F,m); wallr('s2base',f,p,q,0,7.65,(),0.,turn=True); stiles(f,p,q,parts(p,q,w=(1.25,2.35)),[(.41,2.91),(3.08,5.4),(5.4,7.67)]); run('s2oak',f,p,q,SK,ea,eb); run('s2oak',f,p,q,DR,ea,eb); [(pan(f,x,y,.70,1.92),pan(f,x,y,2.15,2.70,field=.07),pan(f,x,y,3.39,7.2),rails(f,x,y,[(.70,1.92),(2.15,2.70)],.41,2.91),rails(f,x,y,[(3.39,7.2)],3.08,7.65)) for x,y in parts(p,q,w=(1.25,2.35))]; upper(F,p,q,[-338.6] if abs(F(0,0,0)[0])>9 else [],ea,eb)
        else: oakwall(F,p,q,m,H,ea=ea,eb=eb,rows=((3.39,7.0),),pw=(1.25,2.35))
    if not e: rect('s2ceil',CE(m+H),-XW,XW,YL,YT); m1,r1=ST[k+1][4],ST[k+1][5]; [beam(YL+.24,*sorted((s*XL,s*XW)),m1-1.12,r1+.03,ends=True) for s in(1,-1)]; beam(-338.4,-XW,XW,m+H-.32,.32)
    for s in(1,-1):   # square posts where flight and landing meet
        x=sorted((s*(XL-.24),s*(XL+.07))); post(*x,YL-.26,YL+.06,m,m+H if not e else 8.7); o=(L in 'BC' and s>0) or (U in 'BC' and s<0); x=sorted((s*(8.70 if o else XW-.07),s*(XW+.02))); post(*x,YL-.02,YL+.32 if o else YL+.22,m,m+H if not e else 2.9); o and box('s2oak',*sorted((s*8.86,s*9.10)),YL-.02,YL+.30,m-1.12,m+.01,grain='z')
for s in(1,-1):   # what the windows look out on until the real Boat Deck is there: planking and the rail at the ship's side, a little inside the true ones
    Q('x_deck',[(s*10.4,-384,-.08),(s*45.6,-384,-.08),(s*45.6,-306,-.08),(s*10.4,-306,-.08)],UP); [tube('x_white',[(s*45.,-384,h),(s*45.,-306,h)],.035,4) for h in(1.0,2.0,3.0)]; box('x_deck',*sorted((s*44.85,s*45.15)),-384,-306,3.42,3.52); [tube('x_white',[(s*45.,y,-.05),(s*45.,y,3.45)],.035,4) for y in range(-384,-304,6)]
[upper(WX(s*XL,s),Y0,YL-.26,(),0,0) for s in(1,-1)]; [upper(WX(s*XW,-s),-349.4,YL+.18,[-346.],0,0) for s in(1,-1)]
# ---------------- small halls: Boat, A, D, E and F Deck
LAMPS=[]; lam=lambda x,y,z,e=78:(LAMPS.append((x,y,z,0.)),lamp(x,y,z-.66,e,(1,.87,.72),.14))
fill=lambda x0,x1,y0,y1,z,e:lamp((x0+x1)/2,(y0+y1)/2,z,e,(1,.92,.82),abs(x1-x0),'AREA',h=abs(y1-y0),to=((x0+x1)/2,(y0+y1)/2,z-4.))   # what many walls throw back and a quick light run loses: soft, from under the beams, downwards only
def liftfront(L):   # oak casing with the pair of doors, after the C Deck photograph
    z=Z[L]; H=TOP[L]; F=WY(YF,-1); f=lev(F,z); o=L!='A'; zc=min(7.57,H-.45) if H<9.3 else 8.6; top=zc+.43; wallr('s2base',f,-2.9,2.9,0,top,[(-1.35,1.35,0,6.8)] if o else [],0.,turn=True); o and rim(f,-1.61,1.61,7.0,zc+.02); H-top>.03 and rect('s2ceil',f,-2.9,2.9,top,H); X=XL+.07; CL=[(0,-.10),(.03,-.09),(.05,-.02),(.08,.0),(.10,.09),(.19,.14),(.21,.20),(.32,.26),(.36,.31),(.50,.325),(.52,.42),(0,.45)]; run('s2oak',lev(WY(YF-.07,-1),z),-X,X,[(d,v+zc) for d,v in CL],-1,-1); [run('s2oak',lev(WX(s*X,s),z),YF-.07,Y0+.62,[(d,v+zc) for d,v in CL],-1,0) for s in(1,-1)]; [Q('s2oak',[lev(WX(s*X,s),z)(Y0+.62,v+zc,d) for d,v in CL],(0,1.,0)) for s in(1,-1)]; [box('s2wm',*sorted((s*2.86,s*(X-.02))),YF-.03,Y0+.1,z+zc+.42,z+H) for s in(1,-1) if H>zc+.45]
    for p,q in(((-2.9,-1.6),(1.6,2.9)) if o else ((-2.9,2.9),)): stiles(f,p,q,parts(p,q),[(.41,2.91),(3.08,5.4),(5.4,zc+.02)]); run('s2oak',f,p,q,SK,0,0); run('s2oak',f,p,q,DR,0,0); [(pan(f,a,b,.70,1.92),pan(f,a,b,2.15,2.70,field=.07),pan(f,a,b,3.39,6.0),pan(f,a,b,6.25,min(6.99,zc-.12),field=.07),rails(f,a,b,[(.70,1.92),(2.15,2.70)],.41,2.91),rails(f,a,b,[(3.39,6.0),(6.25,min(6.99,zc-.12))],3.08,zc+.02)) for a,b in parts(p,q)]
    for s in(1,-1): post(*sorted((s*2.88,s*(XL+.07))),YF-.07,Y0+.1,z,z+min(zc+.3,H))
    if not o: return
    surround('s2oak',f,-1.35,1.35,6.8); jamb('s2wall',f,-1.35,1.35,0,6.8,-.42,0.); box('s2sill',-1.5,1.5,YF-.42,YF+.42,z,z+.035)
    opn=L=='C'; opn or rect('s2base',lev(WY(YF+.16,-1),z),-1.42,1.42,0,6.82); [INST.setdefault(n,[]).append((x,YF-e,z+.05,d)) for n,x,d,e in((('s2lifto',-1.34,-96.,.02),('s2liftp',1.42,358.,.23)) if opn else (('s2lift',-1.34,0.,.02),('s2liftr',1.34,180.,.02)))]   # C Deck photograph: one leaf square to the front, the other folded right back against it
def edge(L,s,x1,y=Y0): oakwall(WY(y,-1),*sorted((s*XW,s*x1)),Z[L],TOP[L],ea=0 if s>0 else 1,eb=1 if s>0 else 0,**ROW.get(L,{})); post(*sorted((s*(XW-.07),s*(XW+.22))),y-.07,y+.25,Z[L],Z[L]+TOP[L])
ROW=dict(O=dict(zc=OC,rows=OR),D=dict(zc=8.6,rows=((3.39,7.0),(7.25,8.1))),E=dict(zc=7.9))
SIDE=dict(O=([(-352.2,-349.7,6.3)],[(-352.0,-349.5,6.3)]),A=([],[]),D=([(-354.8,-352.2,6.6)],[(-354.6,-352.0,6.6)]),E=([(-354.1,-349.8,6.6)],[(-355.9,-350.0,7.6)]),F=([(-355.5,-350.0,7.2)],[(-355.5,-350.0,7.2)]))
for L,(ya,xl,xr) in HL.items():
    z,H=Z[L],TOP[L]; yr=-349.4 if L=='O' else Y0; k=ROW.get(L,{}); oakwall(WY(ya,1),xl,xr,z,H,**k,skip=[(-1.9,1.9)] if L=='E' else ()); [oakwall(F,ya,yr,z,H,doors=d,**k) for F,d in zip((WX(xl,1),WX(xr,-1)),SIDE[L])]; edge(L,-1,-xl,yr); edge(L,1,xr,yr)
    if L=='O': rect('floor2',FL(0),xl,xr,ya,Y0,sc=(3.182,3.182)); rect('floor2',FL(0),XL,XW,Y0,-349.35,sc=(3.182,3.182)); Q('s2oak',[(XL,-349.35,-.6),(XW,-349.35,-.6),(XW,-349.35,.02),(XL,-349.35,.02)],(0,1.,0)); rect('s2ceil',CE(H),xl,xr,ya,-333.1); [beam(y,xl,xr,H-.42,.42) for y in np.arange(-354.6,-334.5,3.1)]
    else: rect('floor2',FL(z),xl,xr,ya,Y0 if L!='F' else -349.2,sc=(3.182,3.182)); rect('s2ceil',CE(z+H),xl,xr,ya,Y0+(.25 if L=='A' else 0.)); [beam(y,xl,xr,z+H-.42,.42) for y in(ya+1.7,ya+4.4)]
    if L!='O': [beam(Y0-.2,*sorted((s*XL,s*XW)),z+H-.53,.53,ends=True) for s in(1,-1)]
    liftfront(L); [lam(x,y,z+H) for x in(-6.2,6.2) for y in((ya+ya+4.4+1.7)/2,)]; [lam(x,ya+.95,z+H,40) for x in(-2.2,2.2)]; L!='O' and [fill(a,b,ya+.4,Y0-.4,z+H-.62,e) for a,b,e in((3.6,9.2,84),(-9.2,-3.6,84))]+[fill(-3.,3.,ya+.4,YF-.4,z+H-.62,56)]
[lam(s*6.2,y,8.7,84) for s in(1,-1) for y in(-347.,-341.0,-337.0)]; lam(0,-338.6,8.7,80)
for k in range(5): h=ST[k+1][4]+ST[k+1][5]-1.09; [lam(s*5.6,-340.3,h,84) for s in(1,-1)]; lam(0,-336.4,h,70); fill(-8.4,8.4,-340.6,-334.8,h-.5,180); [fill(s*3.7,s*8.6,Y0+.6,YL-.6,(nose(k+1,s)(0)+nose(k+1,s)(N8))/2-1.09-1.9,56) for s in(1,-1)]
door(WX(-9.6,1),0.,-352.2,-349.7,6.3,'boatdeck',lf='s2do'); door(WX(9.6,-1),0.,-352.0,-349.5,6.3,'boatdeck',lf='s2do',tr=(1.,.4)); door(WX(-9.95,1),Z['D'],-354.8,-352.2,6.6,'dining2',lf='s2da'); door(WX(10.4,-1),Z['D'],-354.6,-352.0,6.6,'dining2',lf='s2da')
door(WX(-10.,1),Z['E'],-354.1,-349.8,6.6,'deckE',lf='pair',tr=(1.,.85))
for F,X,a,b,h,L,nx,xo,y1 in((WX(10.1,-1),10.1,-355.9,-350.0,7.6,'E',1,10.36,-347.35),(WX(9.75,-1),9.75,-355.5,-350.0,7.2,'F',1,10.05,-347.35),(WX(-11.,1),-11.,-355.5,-350.0,7.2,'F',-1,-11.08,-347.35)):   # wide openings: the passage's own opening is longer, so the outer side of my wall is finished too
    z=Z[L]; door(F,z,a,b,h,'deck'+L,kind='open',tr=(.02,1.),sill='floor2'); oakwall(WX(xo,nx),b,y1,z,TOP[L],ea=0,eb=0,**ROW.get(L,{})); Q('s2wall',[(X,b,z),(xo,b,z),(xo,b,z+TOP[L]),(X,b,z+TOP[L])],(0,-1.,0),turn=True); Q('floor2',[(X,b,z),(X+nx*.5,b,z),(X+nx*.5,y1,z),(X,y1,z)],UP,sc=(3.182,3.182))
# F Deck, port: the stair ends here, a cupboard stands under the flight
zf=Z['F']; oakwall(WY(-349.4,-1),-XW,-XL,zf,7.4,skip=[(-7.6,-4.7)],ea=0,eb=0); f=lev(WY(-349.4,-1),zf)
def cup(f,a,b,c=3.39,e=6.0,two=False,m=.0):   # cupboard door in the panelling, with its keyhole
    ring('s2oak',f,R(a,b,c,e),[(0,0),(.0,.03),(.05,.045),(.11,.03),(.13,0)]); W=[(a+.17,(a+b)/2-.03),((a+b)/2+.03,b-.17)] if two else [(a+.17,b-.17)]
    for p,q in W: pan(f,p,q,c+.19,e-.2)
    rim(f,a+.12,b-.12,c+.12,e-.12,(a+.17,b-.17,c+.19,e-.2)); two and rect('s2oak',f,W[0][1],W[1][0],c+.19,e-.2,.006,turn=True,off=rr())
    c0=CID[0]; u=(W[0][1]+.055 if two else b-.10); [poly('brass',f,[(u+.032*math.cos(t),(c+e)/2-.1+.05*math.sin(t)) for t in np.linspace(0,2*pi,9)[:-1]],.04)]; slab('dark',f,u-.006,u+.006,(c+e)/2-.135,(c+e)/2-.085,.04,.042)
cup(f,-7.5,-4.8,3.39,6.0); rim(f,-7.61,-4.69,3.08,6.97,(-7.5,-4.8,3.39,6.0))
# ---------------- the great halls of B and C Deck
def small(f,a,b,c,e): pan(f,a,b,c,e,field=.07); rails(f,a,b,[(c,e)],6.0,7.59); rect('s2oak',f,a,b,3.08,3.39,.006,off=rr())
def girder(L,s):
    ya,_,_,yf=BG[L]; z=Z[L]; U=lambda u,v,d:(s*u,v,z+GS-d); Y=[ya,-352.9,YC,-346.4,yf]; [rect('s2base',U,XW,GX,a,b,0.) for a,b in zip(Y,Y[1:])]; [rect('s2oak',U,p,q,a,b,.006,turn=True,off=rr()) for a,b in zip(Y,Y[1:]) for p,q in((XW,XW+.3),(GX-.3,GX))]; [rect('s2oak',U,XW+.3,GX-.3,a,b,.006,off=rr()) for a,b in((ya,ya+.4),(-353.35,-351.25),(-347.4,-345.4),(yf-.4,yf))]; [pan(U,XW+.3,GX-.3,a,b,turn=True) for a,b in((ya+.4,-353.35),(-351.25,-347.4),(-345.4,yf-.4))]
    Fo=lambda u,v,d:(s*(GX+d),u,z+v); Fi=lambda u,v,d:(s*(XW-d),u,z+v); LIP=[(0,GS),(.05,GS+.01),(.065,GS+.06),(.04,GS+.11),(.02,GS+.14),(.02,7.76),(.05,7.80),(.07,7.86),(0,7.88)]
    run('s2oak',Fo,ya,yf,LIP); rect('s2ceil',Fo,ya,yf,7.86,8.4,0.); run('s2oak',Fi,ya,Y0,LIP); rect('s2ceil',Fi,ya,Y0,7.86,8.4,0.); [run('s2wm',*q,[(0,8.285),(.03,8.295),(.035,8.33),(.055,8.345),(.06,8.40)]) for q in((Fo,ya,yf),(Fi,ya,Y0))]
    for y in(-352.28,-346.44): c0=CID[0]; lathe('s2oak',[(.0,.0),(.29,.0),(.30,-.03),(.36,-.05),(.42,-.03),(.43,-.004),(.56,-.004),(.58,-.04),(.63,-.055),(.68,-.035),(.69,0)],(s*(XW+GX)/2,y,z+GS-.010),24); way(c0,(0,0,-1.)); c0=CID[0]; lathe('dark',[(0,-.006),(.28,-.006)],(s*(XW+GX)/2,y,z+GS-.010),16); way(c0,(0,0,-1.))
def console(L,s):   # pilaster with the carved bracket that carries the girder at the after wall
    ya=BG[L][0]; z=Z[L]; f=lev(WY(ya,1),z); a,b=sorted((s*9.28,s*9.76)); slab('s2oak',f,a,b,0,7.45,0,.10,turn=True); pan(f,a+.05,b-.05,.7,2.7,.10,field=.05); pan(f,a+.05,b-.05,3.39,5.85,.10,field=.05); slab('s2oak',f,a-.05,b+.05,0,.40,.09,.16); slab('s2oak',f,a-.04,b+.04,2.90,3.08,.09,.19); x=s*9.52
    for v0,v1,w,d in((6.02,6.10,.60,.20),(6.10,6.40,.50,.17),(6.40,6.48,.62,.24)): slab('s2oak',f,x-w/2,x+w/2,v0,v1,.08,d)
    P=[(0,6.46),(.22,6.47),(.55,6.62),(.95,6.90),(1.35,7.05),(1.75,7.08),(1.98,6.98),(2.14,6.95),(2.28,7.03),(2.33,7.18),(2.30,7.36),(2.30,7.49),(0,7.49)]; c0=CID[0]; slabp('s2oak',lambda u,v,d:(x+d,ya+u,z+v),P,-.19,.19,.03,k=1); way(c0,('from',(x,ya+1.,z+7.1)))
    for q in(-1,1): tube('s2oak',[(x+q*.20,ya+2.12+w*math.cos(t),z+7.16+w*math.sin(t)) for t,w in zip(np.linspace(0,4.2*pi,20),np.linspace(.15,.02,20))],.022,4,cap=False)
BP=[(-.30,.54),(-.30,.505),(-.275,.49),(-.265,.445),(-.235,.435),(-.23,.14),(-.25,.13),(-.25,.09),(-.225,.08),(-.225,.05),(-.195,.035),(-.185,.01),(-.168,.01),(-.168,0)]; BP+=[(-q,v) for q,v in BP[::-1]]   # the casings of the beams of B Deck, Olympic: a flat face .34 ft wide between small steps, a moulding under the ceiling
def beam(p,a,b,z0,h=.54,ax='x',m='s2wm',ends=False):
    T=lambda u,q,v:((u,p+q) if ax=='x' else (p+q,u))+(z0+v*h/.54,)
    if ends:
        for u,q_ in((a,-1),(b,1)): c0=CID[0]; add(m,[T(u,q,v) for q,v in BP],[tuple(range(len(BP)))],[[(q,v) for q,v in BP]]); way(c0,(q_,0,0) if ax=='x' else (0,q_,0))
    U_=np.linspace(a,b,max(1,round(abs(b-a)/5))+1); c0=CID[0]; grid(m,[[T(u,q,v) for q,v in BP] for u in U_],[[(u/4,j*.05) for j in range(len(BP))] for u in U_]); way(c0,(0,0,-1.))
SPAN=lambda xl,xr:((xl,-GX),(-XW,XW),(GX,xr))
for L,(ya,xl,xr,yf) in BG.items():
    z,H=Z[L],8.4; F=FL(z); [rect('floor2',F,a,b,ya,Y0,sc=(3.182,3.182)) for a,b in((xl,-XW),(-XW,XW),(XW,xr))]; [rect('floor2',F,a,b,Y0,yf,sc=(3.182,3.182)) for a,b in((xl,-XW),(XW,xr))]
    C=CE(z+H); [rect('s2ceil',C,a,b,ya,Y0) for a,b in SPAN(xl,xr)]; [rect('s2ceil',C,a,b,Y0,yf) for a,b in((xl,-GX),(GX,xr))]
    for y in(-357.5,-355.1,-352.25): [beam(y,a,b,z+7.86) for a,b in SPAN(xl,xr)] if y-.3>ya else [beam(ya+.32,a,b,z+7.86) for a,b in SPAN(xl,xr)]
    for y in(-349.295,-346.35,-343.37): [beam(y,a,b,z+7.86) for a,b in((xl,-GX),(GX,xr))]
    [beam(x_,a_,b_,z+8.34,.06,ax='y') for x_,a_,b_ in((0.,-355.1,YF),(-3.,ya,-355.1))]; [beam(Y0-.2,*sorted((s*XL,s*XW)),z+7.86,.54,ends=True) for s in(1,-1)]
    for s in(1,-1):
        girder(L,s); console(L,s); x1=xr if s>0 else -xl; F=lambda u,v,d,s=s:(s*u,yf-d,v); oakwall(F,9.78,x1,z,H,ea=1,eb=1); f=lev(F,z)
        P0=lambda u,v,d,s=s:(s*u,-342.85-d,z+v); rect('s2base',P0,XW,9.78,0,H,0.,turn=True); stiles(P0,XW,9.78,[(XW+.1,9.68)],[(.41,3.),(3.,5.6),(5.6,H)]); rails(P0,XW+.1,9.68,[(.70,2.70),(3.39,6.99)],.41,H); [pan(P0,XW+.1,9.68,a,b,field=.06) for a,b in((.70,2.70),(3.39,6.99))]; run('s2oak',P0,XW,9.78,SK,0,0); FX=lambda u,v,d,s=s:(s*(9.78+d),u,v); oakwall(FX,-342.85,yf,z,H,ea=0,eb=1)
        # level balustrade between column and pier
        run('s2oak',lambda u,v,d,s=s:(s*(9.5+d),u,z+v),YC+.2,-342.85,[(-.20,0),(-.20,.12),(-.16,.175),(-.12,.19),(.12,.19),(.16,.175),(.20,.12),(.20,0)],D=UP); INST['standbal']+=[(s*9.5,YC+.60+.6633*i,z,90.*s) for i in range(10)]
        loft('s2rail',[tuple(p) for p in crom([(s*9.5,YC+.17,z+3.55),(s*9.5,YC+.27,z+3.47),(s*9.5,YC+.42,z+3.27),(s*9.5,YC+.62,z+3.195),(s*9.5,YC+1.2,z+3.19),(s*9.5,YC+4.,z+3.19),(s*9.5,-342.85,z+3.19)],3)],UP,RAIL)
        for x in(15.4,21.5): [lam(s*x,y,z+H,76) for y in(-356.4,-353.6,-350.8,-347.95,-345.0)]
    [lam(x,y,z+H,70) for x in(-4.7,4.7) for y in((-356.4,-353.6,-350.8) if L=='B' else (-356.4,-353.6))]; liftfront(L); fill(-8.4,8.4,ya+.5,YF-.5,z+GS-.12,150 if L=='B' else 230); fill(GX+.5,xr-1.,ya+.8,yf-.8,z+7.75,430); fill(xl+1.,-GX-.5,ya+.8,yf-.8,z+7.75,430)
INST['standcol']=[(s*9.5,YC,Z[L],0. if s>0 else 180.) for L in 'BC' for s in(1,-1)]
# ---- B Deck: after wall with its cupboards and clock, smoking room doors, small-paned windows, vestibules
zb=Z['B']; W=WY(-358.35,1); f=lev(W,zb); Bd=[(12.1,14.75,6.6),(-14.55,-11.9,6.6)]; Bw=[(16.1,20.7,3.45,6.40),(-20.5,-15.9,3.45,6.40)]; oakwall(W,-22.07,22.35,zb,8.4,doors=Bd,wins=Bw,skip=[(-9.8,9.8)])
cup(f,-1.57,1.57,two=True); [small(f,*sorted((s*a,s*b)),6.25,6.99) for s in(1,-1) for a,b in((1.70,2.72),(2.94,4.87),(4.96,6.97),(7.28,9.0))]; [pan(f,*sorted((s*1.70,s*2.72)),3.39,6.0) for s in(1,-1)]; stiles(f,-9.8,9.8,[(-9.,-7.28),(-6.97,-4.96),(-4.87,-2.94),(-2.72,-1.70),(-1.57,1.57),(1.70,2.72),(2.94,4.87),(4.96,6.97),(7.28,9.)],[(3.08,5.3),(5.3,7.59)]); rim(f,-1.57,1.57,3.08,3.39); rim(f,-1.57,1.57,6.0,7.59); [cup(f,*sorted((s*a,s*b))) for s in(1,-1) for a,b in((2.94,4.87),(4.96,6.97),(7.28,9.0))]
[great(f,*b_) for b_ in Bw]; [door(W,zb,a,b,h,'smoke2',lf='s2da',d=-.24,inward=False,hinge=int(a<0)) for a,b,h in Bd]
def beyond(q,cx,xe):   # the smoking room as its own window shows it, thrown on to a plain box behind the glass: floor, ceiling, side and the two after walls (pictures from rooms/smoke2.py, views wp and ws)
    C=np.array((cx,-359.15,zb+4.85)); p=math.atan2(-.30,17.95); f_=np.array((0,-math.cos(p),math.sin(p))); u_=np.array((0,math.sin(p),math.cos(p))); k=1/math.tan(math.radians(59)); s=1. if xe>0 else -1.; y0,y1,y2,z0,z1,xm=-358.62,-388.2,-394.9,zb-.05,zb+8.7,14.3*s
    def uv(P): d=np.array(P)-C; z=max(float(d@f_),.25); return (min(max(.5-.5*d[0]/z*k,.003),.997),min(max(.5+.5*float(d@u_)/z*k*1.6,.003),.997))
    def fc(a,b,c,D,n=12,m=12,e=1.): a,b,c=(np.array(v,float) for v in(a,b,c)); c0=CID[0]; G_=[[tuple(a+(b-a)*i/n+(c-a)*(j/m)**e) for j in range(m+1)] for i in range(n+1)]; grid('x_room'+q,G_,[[uv(P) for P in r] for r in G_]); way(c0,D)
    for z,D in((z0,1.),(z1,-1.)): fc((0,y0,z),(xe,y0,z),(0,y1,z),(0,0,D),16,14,1.6); fc((0,y1,z),(xm,y1,z),(0,y2,z),(0,0,D),8,4)
    fc((xm,y1,z0),(xe,y1,z0),(xm,y1,z1),(0,1.,0)); fc((0,y2,z0),(xm,y2,z0),(0,y2,z1),(0,1.,0)); fc((xm,y1,z0),(xm,y2,z0),(xm,y1,z1),(-s,0,0),4,8); fc((xe,y0,z0),(xe,y1,z0),(xe,y0,z1),(-s,0,0),16,8,1.)
beyond('p',-18.2,-31.); beyond('s',18.4,31.2)
c0=CID[0]; P=[(.425*math.cos(t),6.87+.425*math.sin(t)) for t in np.linspace(0,2*pi,33)[:-1]]; poly('s2dial',f,P,.10,uvf=lambda u,v:(.5+u/.9,.5+(v-6.87)/.9)); ring('s2oak',f,P,[(-.10,0),(-.10,.12),(-.06,.17),(-.01,.17),(.02,.12),(.02,.10)]); ring('brass',f,P,[(-.005,.17),(.012,.185),(.03,.13),(.03,.10)])
[lam(s*24.8,-355.2,zb+TOP['B'],50) for s in(1,-1)]
VX=dict(p=(-22.07,-27.2,-1),s=(22.35,27.4,1))
for q,(xi,xo,s) in VX.items():   # a draught lobby inside each after door
    xj=xi+s*.25; yv=-352.05; Fi=lambda u,v,d:(xi-s*d,u,v); Fj=lambda u,v,d:(xj+s*d,u,v); dr,wn=(((-357.35,-355.10),(-354.60,-352.50)) if s<0 else ((-356.1,-353.85),(-357.95,-356.5))); wn=(*wn,3.18,6.8)
    for F,ea,eb in((Fi,1,-1),(Fj,1,1)): oakwall(F,-358.35,yv if F is Fi else yv-.25,zb,8.4,doors=[(*dr,6.15)],wins=[wn],ea=ea,eb=eb,zc=7.57); surround('s2oak',lev(F,zb),*dr,6.15); ring('s2oak',lev(F,zb),R(*wn),[(-.21,0),(-.21,.05),(-.08,.07),(0,.03),(0,-.125)])
    jamb('s2wall',lev(Fi,zb),*dr,0,6.15,-.25,0.); rect('pane',lev(Fi,zb),*wn,-.125); slab('s2oak',lev(Fi,zb),wn[0],wn[1],4.40,4.50,-.175,-.075); slab('s2oak',lev(Fi,zb),(wn[0]+wn[1])/2-.04,(wn[0]+wn[1])/2+.04,wn[2],4.42,-.170,-.080); hang('s2dv',Fi,*(dr[::-1] if s<0 else dr),zb+.03,-.125,True)   # the port one has its handle at the after side
    Fw=lambda u,v,d:(s*u,yv+d,v); Fv=lambda u,v,d:(s*u,yv-.25-d,v); oakwall(Fw,abs(xi),abs(xo),zb,8.4,ea=-1,eb=1); oakwall(Fv,abs(xj),abs(xo),zb,8.4,ea=1,eb=1); oakwall(W,*sorted((xj,xo)),zb,8.4)
Bo=dict(p=(WX(-27.2,1),[(-349.5,-346.9,6.4)],(-357.0,-354.4,6.4)),s=(WX(27.4,-1),[(-348.8,-346.2,6.4)],(-356.9,-354.3,6.4)))
for q,(F,d1,d2) in Bo.items():
    oakwall(F,-352.05,-340.75,zb,8.4,doors=d1,wins=[(-344.5,-342.5,3.2,6.3)]); oakwall(F,-358.35,-352.30,zb,8.4,doors=[d2]); [door(F,zb,a,b,h,'promb',lf='s2dw',hinge=int(q=='s'),deep=.50 if q=='s' else .70) for a,b,h in(d1[0],d2)]; f=lev(F,zb)
    ring('s2oak',f,R(-344.5,-342.5,3.2,6.3),[(-.21,0),(-.21,.05),(-.10,.075),(-.02,.05),(0,.0)]); jamb('s2oak',f,-344.5,-342.5,3.2,6.3,-.85,0.,True); rect('pane',f,-344.5,-342.5,3.2,6.3,-.74); slab('s2oak',f,-343.53,-343.47,3.2,6.3,-.78,-.69); [slab('s2oak',f,-344.5,-342.5,v-.03,v+.03,-.78,-.69) for v in(4.23,5.27)]; ring('s2oak',f,R(-344.5,-342.5,3.2,6.3),[(0,-.68),(.07,-.68),(.07,-.80)])
    s=1 if q=='s' else -1; x=s*28.4; Q('x_deck',[(x,-352,zb),(s*45,-352,zb),(s*45,-335,zb),(x,-335,zb)],UP); Q('x_white',[(x,-352,zb+8.7),(s*47,-352,zb+8.7),(s*47,-335,zb+8.7),(x,-335,zb+8.7)],(0,0,-1.)); [tube('x_white',[(s*44.6,-352,zb+h),(s*44.6,-335,zb+h)],.05,5) for h in(1.0,1.9,2.8)]; box('x_deck',*sorted((s*44.4,s*44.8)),-352,-335,zb+3.55,zb+3.7); [box('x_white',*sorted((s*44.5,s*44.7)),y-.1,y+.1,zb,zb+8.7) for y in(-349.5,-340.5)]; lamp(s*36,-343.5,zb+6.5,700,(.90,.95,1.),6,'AREA',h=4.,to=(s*20,-343.5,zb+2.5))
# ---- C Deck: the library's doors and windows in the after wall, four doors to the enclosed promenade
zc_=Z['C']; W=WY(-357.7,1); f=lev(W,zc_); Cd=[(11.35,14.0,6.62),(-14.0,-11.35,6.62)]; Cw=[(19.15,23.45,3.36,6.40),(-23.45,-19.15,3.36,6.40)]; oakwall(W,-29.8,29.8,zc_,8.4,doors=Cd,wins=Cw,skip=[(-9.8,-9.24),(9.24,9.8)]); [stiles(f,*sorted((s*9.2,s*9.82)),[tuple(sorted((s*9.28,s*9.76)))],[(3.08,5.3),(5.3,7.59)]) for s in(1,-1)]; [door(W,zc_,a,b,h,'library2') for a,b,h in Cd]
for a,b,c,e in Cw:   # the library's silk seen through its glass
    sash(f,a,b,c,e,2,1,'pane',w=.05); x=np.linspace(a-.1,b+.1,61); g=lambda u:-.33+.05*math.sin(u*14.+1.3*math.sin(u*3.1)); c0=CID[0]; grid('silk',[[f(u,v,g(u)) for v in(c-.1,(c+e)/2,e+.1)] for u in x],[[(u*1.35/2,v/2) for v in(c,(c+e)/2,e)] for u in x]); way(c0,nf(W)); lamp((a+b)/2,-358.9,zc_+4.9,60,(1,.86,.66),2.,'AREA',h=2.6,to=((a+b)/2,-357.,zc_+4.9))
Co=dict(p=(WX(-29.8,1),[(-356.6,-354.0,6.4),(-349.45,-346.85,6.4)]),s=(WX(29.8,-1),[(-356.55,-353.95,6.4),(-348.5,-345.9,6.4)]))
for q,(F,ds) in Co.items(): oakwall(F,-357.7,-340.25,zc_,8.4,doors=ds); [door(F,zc_,a,b,h,'promc',lf='s2dw',hinge=int(q=='s'),deep=.30) for a,b,h in ds]
# the letter box beside the library door (Beesley)
x=15.55; slab('s2oak',f,x-.52,x+.52,3.22,4.95,0,.36,turn=True); run('s2oak',f,x-.52,x+.52,[(.0,4.93),(.40,4.94),(.44,5.0),(.40,5.06),(.0,5.08)]); pan(f,x-.42,x+.42,3.32,4.28,.36,field=.07); slab('brass',f,x-.34,x+.34,4.40,4.62,.35,.385); slab('dark',f,x-.27,x+.27,4.475,4.545,.384,.388)
def words(m,F,t,a,b,c,e,d,k=.022): u=SG[t]; w=u[1]-u[0]; q=[(u[0]+w*k,u[2]),(u[1]-w*k,u[2]),(u[1]-w*k,u[3]),(u[0]+w*k,u[3])]; g=F(a,c,d),F(b,c,d),F(b,e,d),F(a,e,d); Q(m,g,nf(F),uv=q)
mir=lambda f:(lambda u,v,d:f(-u,v,d)); words('s2sgn',mir(f),'LETTERS',-x-.36,-x+.36,4.68,4.88,.363)
# ---------------- box signs: black letters on white, lit from within
def sign(t,x,y,z,w,h,ax,dp=.30,both=True):   # hung from z downwards; ax 'x': letters face to starboard and port, 'y': forward and aft
    if ax=='x': box('s2wm',x-dp/2,x+dp/2,y-w/2,y+w/2,z-h,z); fs=[(lambda u,v,d:(x+dp/2+d,y+u,z-h+v)),(lambda u,v,d:(x-dp/2-d,y-u,z-h+v))]
    else: box('s2wm',x-w/2,x+w/2,y-dp/2,y+dp/2,z-h,z); fs=[(lambda u,v,d:(x-u,y+dp/2+d,z-h+v)),(lambda u,v,d:(x+u,y-dp/2-d,z-h+v))]
    for F in fs: words('s2sgn',F,t,-w/2+.03,w/2-.03,.03,h-.03,.006); ring('s2oak',F,R(-w/2,w/2,0,h),[(0,0),(0,.02),(.03,.02),(.035,.004)])
[sign('SMOKING ROOM',s*12.73,-355.0,zb+7.74,1.20,.37,'y') for s in(1,-1)]; [lathe('dark',[(.022,zb+7.74),(.022,zb+7.825),(.062,zb+7.83),(.062,zb+7.862)],(s*12.73+q,-355.0,0),10) for s in(1,-1) for q in(-.35,.35)]; [box('s2oak',*sorted((s*12.73+q*.602,s*12.73+q*.616)),-355.152,-354.848,zb+7.365,zb+7.745) for s in(1,-1) for q in(1,-1)]; [box('s2oak',s*12.73-.616,s*12.73+.616,-355.152,-354.848,zb+a,zb+a+.013) for s in(1,-1) for a in(7.355,7.741)]   # close under the beam, on two short studs; the sides of the box are wood
for L,t in zip('BCDEF',('B DECK ELEVATOR','C DECK ELEVATOR','D DECK ELEVATOR','E DECK ELEVATOR','F DECK ELEVATOR')): z=Z[L]+TOP[L]; y_,d_,w_,h_=(-351.2,.20,1.24,.39) if L in 'BC' else (HL[L][0]+3.05,.62,1.35,.40); sign(t,0.,y_,z-d_,w_,h_,'x'); [tube('dark',[(0.,y_+q,z-d_),(0.,y_+q,z-(.05 if L in 'BC' else 0.))],.022,6) for q in(-.36,.36)]   # before the middle of the lift: both photographs, B and C Decks
sign('C. DECK.',0.,-353.92,Z['C']+8.21,1.70,.59,'x'); [tube('dark',[(0.,-353.92+q,Z['C']+8.21),(0.,-353.92+q,Z['C']+8.35)],.022,6) for q in(-.6,.6)]   # in line with the lift's sign, C Deck photograph
for L,t in(('D','D. DECK.'),('E','E. DECK.'),('F','F. DECK.')): sign(t,-4.6,HL[L][0]+3.05,Z[L]+TOP[L]-.42,1.4,.42,'x')
[words('s2sgn',lambda u,v,d,s=s,X=X:(X-s*d,(-353.5 if s<0 else -353.3)-s*u*(-1),Z['D']+v) if 0 else ((X-s*d,(-353.5 if s<0 else -353.3)+(-u if s>0 else u)*(1),Z['D']+v)),'DINING SALOON',-.8,.8,7.35,7.75,.09) for s,X in((-1,-9.95),(1,10.4))]
sign('BOAT DECK',-4.6,-352.9,8.28,1.4,.40,'x')
# E Deck: the lighted picture in an oak case on the after wall
f=lev(WY(-355.9,1),Z['E']); rim(f,-1.91,1.91,3.08,7.92,(-1.75,1.75,3.75,6.25)); slab('s2oak',f,-1.75,1.75,3.75,6.25,0,.24); rect('s2pic',f,-1.45,1.45,4.05,5.95,.245,uv=(1,0,0,1)); ring('s2oak',f,R(-1.45,1.45,4.05,5.95),[(-.30,.24),(-.27,.30),(-.18,.33),(-.05,.30),(0,.27),(0,.245)])
# ---------------- the guard rail at the head of the open well on the Boat Deck
run('s2oak',lambda u,v,d:(u,-349.5+d,v),XL+.07,XW-.07,[(-.20,0),(-.20,.12),(-.16,.175),(-.12,.19),(.12,.19),(.16,.175),(.20,.12),(.20,0)],D=UP); loft('s2rail',[(x,-349.5,3.19) for x in np.linspace(XL+.05,XW-.05,5)],UP,RAIL); INST['standbal']+=[(3.62+.6175*i,-349.5,0.,0.) for i in range(9)]
# ---------------- column, balusters, doors: drawn once
def SHOW(n,lo=0): GRP[0]=f'i_{n}'+('~' if lo else '')
def MAIN(): GRP[0]='main'
def column(lo):
    SHOW('standcol',lo); w=.245; box('s2turn',-w,w,-w,w,.281,.919,grain='z',skip='-z,+z'); S=lambda p:[(x,y,0) for x,y in((-p,-p),(p,-p),(p,p),(-p,p))]; sweep('s2turn',S(w),[(0,0),(.05,0),(.05,.20),(.02,.26),(0,.28),(-.02,.30)],closed=True); sweep('s2turn',S(w),[(-.02,.90),(0,.92),(.02,.94),(.045,1.0),(.045,1.07),(-w,1.07)],closed=True); sg=12 if lo else 24
    lathe('s2turn',[(.20,1.07),(.245,1.10),(.262,1.17),(.245,1.24),(.20,1.27),(.193,1.35),(.22,1.38),(.228,1.43),(.212,1.47),(.20,1.50),(.233,1.52),(.233,1.82),(.20,1.85),(.168,1.90),(.175,1.94)],(0,0,0),sg)
    z=np.linspace(1.94,2.51,9 if not lo else 3); lathe('s2turn',[(.176+.045*math.sin(pi*min(1,(v-1.94)/.36)*.5)*(1-.42*max(0,(v-2.2)/.31)),v) for v in z],(0,0,0),40 if not lo else 12,mod=(lambda a,k:1+.055*math.cos(9*a-k*.62)) if not lo else None)
    lathe('s2turn',[(.165,2.51),(.20,2.54),(.205,2.58),(.19,2.62),(.15,2.66),(.14,2.72),(.15,2.80)],(0,0,0),sg); lathe('s2turn',[(.15,2.80),(.165,2.88),(.195,2.98),(.215,3.05),(.19,3.07),(.17,3.10),(.18,3.16)],(0,0,0),32 if not lo else 12,mod=(lambda a,k:1+(.07 if 0<k<5 else 0)*math.cos(8*a)) if not lo else None)
    w=.196; box('s2turn',-w,w,-w,w,3.16,3.585,grain='x')
    if not lo:
        for F in(WX(w,1),WX(-w,-1),WY(w,1),WY(-w,-1)): ring('s2turn',F,arch(0,3.22,.115,.17,6),[(0,0),(.006,.02),(.022,.022),(.034,.004)])
    lathe('s2turn',[(.17,3.585),(.19,3.62),(.196,3.67),(.18,3.70),(.186,3.74),(.17,3.79)],(0,0,0),sg); lathe('s2turn',[(.17,3.79),(.205,3.82),(.212,3.86),(.20,3.90),(.17,3.93)],(0,0,0),40 if not lo else 12,mod=(lambda a,k:1+(.05 if 0<k<4 else 0)*math.cos(12*a)) if not lo else None); lathe('s2turn',[(.17,3.93),(.185,3.97),(.19,4.01),(.175,4.05),(.171,4.08)],(0,0,0),sg)
    if lo: lathe('s2turn',[(.171,4.08),(.142,6.89)],(0,0,0),12)
    else: lathe('s2turn',[(.171,4.08),(.170,4.20),(.170,4.22),(.158,5.6),(.145,6.72),(.146,6.75),(.142,6.89)],(0,0,0),64,mod=lambda a,k:1-(.085*max(0,math.cos(16*a))**.6 if 1<k<5 else 0))
    lathe('s2turn',[(.142,6.89),(.165,6.91),(.17,6.95),(.15,6.99),(.145,7.05),(.19,7.10),(.215,7.16),(.20,7.22)],(0,0,0),sg); box('s2turn',-.32,.32,-.32,.32,7.37,7.42,grain='x'); box('s2turn',-.345,.345,-.345,.345,7.42,7.49,grain='x'); box('s2turn',-.20,.20,-.20,.20,7.18,7.38,grain='x')
    for i in range(4):   # corner volutes
        a=pi/4+i*pi/2; c,s_=math.cos(a),math.sin(a)
        for q in(-1,1): P=[(r_:=.105-.088*t,2.2*2*pi*t) for t in np.linspace(0,1,7 if lo else 20)]; tube('s2turn',[((.335-0*r_)*c+r_*math.cos(b)*c-q*.05*s_,(.335)*s_+r_*math.cos(b)*s_+q*.05*c,7.245+r_*math.sin(b)) for r_,b in P],.022,3 if lo else 5,cap=False)
        ball('s2turn',(.335*c,.335*s_,7.245),(.055,.055,.055),n=4,m=6) if not lo else 0
        tube('s2turn',[(.2*math.cos(a+q*pi/4*(1))*1.0,.2*math.sin(a+q*pi/4),7.33) if 0 else (.26*math.cos(a+w_),.26*math.sin(a+w_),7.335-.03*math.cos(w_*4)) for q in(1,) for w_ in np.linspace(-pi/4,pi/4,5)],.03,4,cap=False)
    MAIN()
column(0); column(1); solid('standcol',[(-.27,.27,-.27,.27,0,7.4)])
def baluster(n,z0,z1,lo,H=0.):   # square foot and top, a ball, a long vase between: from the photograph. z0..z1 the turned part, as .70 to 2.51 on the level
    SHOW(n,lo); k=(z1-z0)/1.81; q=lambda v:z0+(v-.70)*k; pr=[(.10,.70),(.0735,.76),(.0735,1.05),(.098,1.08),(.098,1.125),(.066,1.17),(.066,1.24),(.095,1.29),(.11,1.365),(.095,1.44),(.06,1.50),(.075,1.55),(.105,1.66),(.099,1.80),(.076,2.05),(.058,2.28),(.0535,2.36),(.086,2.395),(.086,2.43),(.058,2.47),(.058,2.51)]
    pr=[(.09,.70),(.07,1.05),(.105,1.36),(.065,1.5),(.105,1.68),(.055,2.36),(.055,2.51)] if lo else pr; lathe('s2turn',[(r,q(v)) for r,v in pr],(0,0,0),5 if lo else 10); a,b=(.19,2.97) if not H else (.36,2.66); w=.135; t=.045
    if lo: box('s2turn',-.12,.12,-.12,.12,a,z0,skip='-z',grain='z'); box('s2turn',-.09,.09,-.09,.09,z1,b,skip='+z',grain='z')
    else: box('s2turn',-w,w,-w,w,a,z0-t,skip='-z,+z',grain='z'); sweep('s2turn',[(x,y,0) for x,y in((-w,-w),(w,-w),(w,w),(-w,w))],[(0,z0-t),(-.012,z0-t*.35),(-.045,z0),(-.12,z0+.004)],closed=True); box('s2turn',-.09,.09,-.09,.09,z1,b,skip='+z',grain='z')
    MAIN()
for lo in(0,1): baluster('standbal',.70,2.51,lo); [baluster(n,.86,2.24,lo,1.) for n in('standbals','standbalo')]
solid('standbal',[(-.33,.33,-.12,.12,0,3.1)]); [solid(n,[(-.31,.31,-.1,.1,-.2,2.75)]) for n in('standbals','standbalo')]
def field(F,c,r,k,H):   # the flat field between a light with round ends (radius r, their middles k above and below c) and its panel frame H
    X,U,D=(H[1]-H[0])/2-.04,H[3]-.04-c[1],c[1]-.04-H[2]; o=rr(); A=sorted({round(math.atan2((k if q else -k)+r*math.sin(t+(0 if q else pi)),r*math.cos(t+(0 if q else pi)))%(2*pi),5) for q in(0,1) for t in np.linspace(0,pi,13)}|{round(math.atan2(y,x)%(2*pi),5) for x in(X,-X) for y in(U,-D)})
    def I(a): u,v=abs(math.cos(a)),abs(math.sin(a)); t=r/max(u,1e-9); t=t if t*v<=k else k*v+math.sqrt(max(r*r-(k*u)**2,0.)); return c[0]+t*math.cos(a),c[1]+t*math.sin(a)
    def O(a): u,v=math.cos(a),math.sin(a); t=min(X/max(abs(u),1e-6),(U if v>0 else D)/max(abs(v),1e-6)); return c[0]+t*u,c[1]+t*v
    for a,b in zip(A,A[1:]+[A[0]+2*pi]):
        if b-a>1e-4: P=[I(a),O(a),O(b),I(b)]; Q('s2pan',[F(*p,.006) for p in P],nf(F),uv=[(v/4+o[0],u/2+o[1]) for u,v in P])
def leaf(n,w,h,kind):
    SHOW(n); T=.07; fs=[(lambda u,v,d:(u,T+d,v)),(lambda u,v,d:(u,-T-d,v))]; g=dict(a=(.37,w-.37,3.42,6.25),v=(.33,w-.33,3.2,5.85),g=(.30,w-.27,3.30,6.15),l=(.30,w-.30,4.43,6.05)).get(kind)
    [quad('s2lf',p,[(0,0),(.1,0),(.1,1),(0,1)]) for p in([(0,-T,0),(0,T,0),(0,T,h),(0,-T,h)],[(w,-T,0),(w,T,0),(w,T,h),(w,-T,h)],[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)])]
    if g: quad(dict(v='obs',l='pane').get(kind,'s2dg'),[(g[0],0,g[2]),(g[1],0,g[2]),(g[1],0,g[3]),(g[0],0,g[3])],[(0,0),(1,0),(1,1),(0,1)] if kind!='v' else [(0,0),(g[1]-g[0],0),(g[1]-g[0],g[3]-g[2]),(0,g[3]-g[2])])
    if kind=='g': [slab('s2oak',F,w-.10,w+.055,.03,h-.02,0,.045,turn=True) for F in fs[:1]]
    for F in fs:
        wallr('s2lf',F,0,w,0,h,[g] if g else [],0.,turn=True); X_=dict(a=(.30,[(.92,2.57),(3.33,6.34)]),v=(.26,[(.73,2.57),(3.11,5.94)]),p=(.30,[(.70,2.30),(2.95,h-.32)]),g=(.23,[(.73,2.57),(3.21,6.24)]),o=(.30,[(.75,2.75),(3.55,h-.32)]),l=(.22,[(.27,1.66),(1.75,2.47),(3.45,6.43)]))[kind]; rails(F,X_[0],w-X_[0],X_[1],0.,h)
        if g and kind!='l': ring('s2oak',F,R(*g),[(-.09,0),(-.085,.03),(-.03,.035),(0,.01),(.02,-T)]); pan(F,g[0]-.05,g[1]+.05,.94 if kind=='a' else .75,2.55); 
        elif kind=='p': [pan(F,.30,w-.30,a,b) for a,b in((.70,2.30),(2.95,h-.32))]   # no glass: one tall panel, a lock rail, a lower panel (photograph)
        elif kind=='o':
            c=(w/2,4.95); C_=[(c[0]+.42*math.cos(t),c[1]+.42*math.sin(t)) for t in np.linspace(0,2*pi,25)[:-1]]; poly('dayg',F,C_,.012); ring('brass',F,C_,[(-.13,0),(-.13,.05),(-.09,.07),(-.02,.07),(.03,.012)]); [pan(F,a,b,.75,2.75) for a,b in((.30,w/2-.10),(w/2+.10,w-.30))]; ring('s2oak',F,R(.30,w-.30,3.55,h-.32),[(0,0),(.012,.04),(.05,.055),(.09,.03),(.11,0)])
        else:
# the lift, measured in the C Deck photograph: a clear light with round ends in one tall panel, a deep lock rail, a small and a tall panel below
            c=(w/2,5.24); C_=[(c[0]+.33*math.cos(t),c[1]+e*.435+.33*math.sin(t)) for e,T_ in((1,np.linspace(0,pi,13)),(-1,np.linspace(pi,2*pi,13))) for t in T_]; ring('s2oak',F,C_,[(-.045,0),(-.04,.02),(-.014,.024),(0,.008),(0,-T)]); field(F,c,.36,.435,(.22,w-.22,3.45,6.43)); ring('s2oak',F,R(.22,w-.22,3.45,6.43),[(0,0),(.012,.04),(.04,.05),(.075,.025),(.09,0)]); pan(F,.22,w-.22,1.75,2.47,field=.07); pan(F,.22,w-.22,.27,1.66); stiles(F,0,w,[(.22,w-.22)],[(0,2.2),(2.2,4.4),(4.4,h)])
        if kind=='a':   # Welch's photograph of the smoking room: bright grille, a tall finger plate with round ends, a round knob under it
            quad('s2grl',[F(a_,b_,.038-T) for a_,b_ in((g[0],g[2]),(g[1],g[2]),(g[1],g[3]),(g[0],g[3]))],[(0,0),(1,0),(1,1),(0,1)]); x=w-.185; E=[(x+.115*math.cos(t),q_+.115*math.sin(t)) for q_,t0 in((4.24,0),(3.42,pi)) for t in np.linspace(t0,t0+pi,9)]; poly('brass',F,E,.010); ring('brass',F,E,[(-.024,.010),(-.018,.026),(-.004,.026),(0,.0)][::-1]); c0=CID[0]; P_=[(.085,.0),(.085,.012),(.034,.03),(.030,.085),(.062,.105),(.078,.140),(.066,.175),(.035,.192),(0,.196)]; grid('brass',[[F(x+q*math.cos(t),3.05+q*math.sin(t),d) for q,d in P_] for t in np.linspace(0,2*pi,17)],[[(0,0)]*len(P_)]*17); way(c0,('from',F(x,3.05,.06)))
        else: x=w-.17; slab('brass',F,x-.07,x+.07,2.75,3.45,0,.012); tube('brass',[F(x,3.12,.01),F(x,3.12,.13),F(x-.05,3.125,.16),F(x-.36,3.125,.16)],.026,6)
        if kind!='l': slab('brass',F,.10,w-.10,.08,.52,0,.010)
    MAIN()
leaf('s2da',2.60,6.55,'a'); leaf('s2dv',2.24,6.10,'p'); leaf('s2dgl',2.14,6.55,'g'); leaf('s2do',2.58,6.28,'o'); leaf('s2dw',2.58,6.37,'o'); [(leaf(n,1.335,6.70,'l'),solid(n,[(0,1.33,-.09,.09,0,6.7)])) for n in('s2lift','s2liftr','s2lifto','s2liftp')]
# ---------------- the lamp: white majolica holder with a bare frosted globe
for lo in(0,1):
    SHOW('lampm',lo); lathe('majol',[(.17,0),(.178,-.03),(.155,-.055),(.163,-.10),(.135,-.17),(.10,-.23),(.088,-.27),(.06,-.275)] if not lo else [(.17,0),(.16,-.10),(.09,-.27)],(0,0,0),16 if not lo else 6,mod=(lambda a,k:1+(.055 if 2<k<6 else 0)*math.cos(8*a)) if not lo else None); ball('bulb',(0,0,-.365),.105,n=6 if not lo else 3,m=10 if not lo else 6); MAIN()
INST['lampm']=LAMPS
def column2(lo):   # the column of B Deck drawn again from the photograph of Olympic: plain square foot, two rounds, a drum cut with four spiral grooves, a carved ring below and above the square block that takes the rails, a fluted shaft. The older shape above is still read by stair2a.py
    m='s2turn'; SHOW('standcol',lo); w=.24; sg=12 if lo else 28; S=lambda p:[(x,y,0) for x,y in((-p,-p),(p,-p),(p,p),(-p,p))]; box(m,-w,w,-w,w,0,1.10,grain='z',skip='-z,+z'); sweep(m,S(w),[(0,1.10),(-.012,1.135),(-.05,1.155),(-w,1.162)],closed=True)
    lathe(m,[(.20,1.155),(.222,1.175),(.232,1.24),(.222,1.305),(.195,1.325),(.180,1.345),(.195,1.365),(.213,1.39),(.2145,1.44),(.205,1.50),(.18,1.53),(.172,1.56),(.178,1.60),(.214,1.615),(.220,1.70),(.229,1.80),(.229,1.87),(.21,1.885),(.20,1.90),(.212,1.92),(.2145,1.955),(.205,1.985),(.186,2.0),(.186,2.01)],(0,0,0),sg)
    z=np.linspace(2.01,2.59,4 if lo else 14); lathe(m,[(.187-.005*(v-2.01)/.58,v) for v in z],(0,0,0),12 if lo else 56,mod=None if lo else (lambda a,k:1-(.075*max(0,math.cos(4*a-34.9*z[k]))**5 if 0<k<13 else 0)))
    lathe(m,[(.180,2.59),(.193,2.61),(.196,2.66),(.193,2.71),(.178,2.725),(.178,2.74),(.186,2.77),(.187,2.86),(.180,2.90),(.165,2.915)],(0,0,0),sg)
    for P in([(.165,2.915),(.205,2.945),(.2195,3.0),(.212,3.05),(.18,3.09),(.155,3.11)],[(.17,3.77),(.212,3.80),(.224,3.87),(.215,3.93),(.185,3.975),(.172,3.99)]): lathe(m,P,(0,0,0),12 if lo else 72,mod=None if lo else (lambda a,k:1+(.065*math.cos(18*a) if 0<k<5 else 0)))
    lathe(m,[(.155,3.11),(.15,3.16),(.165,3.20),(.17,3.225)],(0,0,0),sg); w=.20; box(m,-w,w,-w,w,3.22,3.713,grain='x'); lathe(m,[(.17,3.713),(.175,3.73),(.165,3.75),(.17,3.77)],(0,0,0),sg)
    if not lo:
        for F in(WX(w,1),WX(-w,-1),WY(w,1),WY(-w,-1)): ring(m,F,arch(0,3.285,.125,.23,6),[(0,0),(.006,.016),(.022,.018),(.034,.004)])
        for x,y in((.15,w),(-.15,w),(.15,-w),(-.15,-w),(w,.15),(w,-.15),(-w,.15),(-w,-.15)): ball(m,(x*(1.2 if abs(x)==w else 1.),y*(1.2 if abs(y)==w else 1.),1.04),(.03,.03,.03),n=4,m=6)
    lathe(m,[(.172,3.99),(.19,4.005),(.196,4.05),(.19,4.09),(.176,4.107),(.1745,4.127)],(0,0,0),sg)
    if lo: lathe(m,[(.174,4.127),(.1545,6.905)],(0,0,0),12)
    else: lathe(m,[(.1745,4.127),(.174,4.16),(.174,4.19),(.166,5.5),(.1545,6.78),(.1545,6.81),(.1545,6.905)],(0,0,0),96,mod=lambda a,k:1-(.12*max(0,math.cos(16*a))**.6 if 1<k<5 else 0))
    lathe(m,[(.1545,6.905),(.172,6.92),(.182,6.95),(.172,6.985),(.165,7.0),(.165,7.12),(.19,7.16),(.205,7.22)],(0,0,0),sg); box(m,-.32,.32,-.32,.32,7.37,7.42,grain='x'); box(m,-.345,.345,-.345,.345,7.42,7.49,grain='x'); box(m,-.20,.20,-.20,.20,7.18,7.38,grain='x')
    for i in range(4):
        a=pi/4+i*pi/2; c,s_=math.cos(a),math.sin(a); lo or ball(m,(.215*math.cos(a+pi/4),.215*math.sin(a+pi/4),7.33),(.05,.05,.05),n=5,m=8)
        for q in(-1,1): P=[(r_:=.105-.088*t,2.2*2*pi*t) for t in np.linspace(0,1,7 if lo else 20)]; tube(m,[(.335*c+r_*math.cos(b)*c-q*.05*s_,.335*s_+r_*math.cos(b)*s_+q*.05*c,7.245+r_*math.sin(b)) for r_,b in P],.022,3 if lo else 5,cap=False)
        lo or ball(m,(.335*c,.335*s_,7.245),(.055,.055,.055),n=4,m=6); tube(m,[(.26*math.cos(a+w_),.26*math.sin(a+w_),7.335-.03*math.cos(w_*4)) for w_ in np.linspace(-pi/4,pi/4,5)],.03,4,cap=False)
    MAIN()
[ACC.pop(k_) for k_ in list(ACC) if k_[0].strip('~')=='i_standcol']; [column2(q) for q in(0,1)]
def baluster2(n,z0,z1,lo,a,b):   # the balusters of B Deck measured again: slimmer square ends, a ring, a drum, a ball between two rings, a long vase. z0..z1 the turned part, .845 to 2.605 on the level; the older shape above is still read by stair2a.py
    SHOW(n,lo); q=lambda v:z0+(v-.845)*(z1-z0)/1.76; m='s2turn'; w=.101
    P=[(.09,.845),(.07,1.16),(.09,1.21),(.05,1.33),(.095,1.476),(.055,1.6),(.095,1.80),(.052,2.45),(.055,2.605)] if lo else [(.094,.845),(.094,.875),(.077,.89),(.062,1.16),(.087,1.18),(.087,1.24),(.046,1.26),(.046,1.29),(.074,1.31),(.074,1.35),(.048,1.375),(.082,1.42),(.094,1.476),(.082,1.53),(.05,1.565),(.067,1.58),(.067,1.615),(.058,1.635),(.090,1.73),(.095,1.80),(.085,1.99),(.067,2.19),(.051,2.45),(.07,2.475),(.07,2.515),(.045,2.535),(.062,2.605)]
    lathe(m,[(r,q(v)) for r,v in P],(0,0,0),5 if lo else 10); box(m,-.081,.081,-.081,.081,z1,b,skip='+z',grain='z')
    if lo: box(m,-.095,.095,-.095,.095,a,z0,skip='-z',grain='z')
    else: box(m,-w,w,-w,w,a,z0-.08,skip='-z,+z',grain='z'); sweep(m,[(x,y,0) for x,y in((-w,-w),(w,-w),(w,w),(-w,w))],[(0,z0-.08),(-.008,z0-.045),(-.03,z0-.010),(-.09,z0+.004)],closed=True)
    MAIN()
[ACC.pop(k_) for k_ in list(ACC) if k_[0].strip('~') in('i_standbal','i_standbals','i_standbalo')]
for lo in(0,1): baluster2('standbal',.845,2.605,lo,.19,2.99); [baluster2(n,.92,2.44,lo,.36,2.92) for n in('standbals','standbalo')]
[ACC.pop(k_) for k_ in list(ACC) if k_[0].strip('~')=='i_lampm']   # measured again in the photograph of B Deck: a flat scalloped rose, a ribbed bowl, a globe with its tip downwards. The shape above is still read by stair2a.py and smoke2.py
for lo in(0,1):
    SHOW('lampm',lo); lathe('majol',[(.200,0),(.212,-.014),(.200,-.036),(.146,-.046),(.156,-.085),(.150,-.135),(.118,-.180),(.075,-.198),(.070,-.225),(0,-.228)] if not lo else [(.21,0),(.15,-.05),(.15,-.13),(.07,-.22)],(0,0,0),48 if not lo else 7,mod=(lambda a,k:1+(.035*math.cos(16*a) if k<3 else .030*math.cos(12*a) if 3<k<7 else 0)) if not lo else None); ball('bulb',(0,0,-.335),.116,n=7 if not lo else 3,m=12 if not lo else 6); lo or lathe('bulb',[(.016,-.447),(.010,-.466),(0,-.472)],(0,0,0),6); MAIN()
# ---------------- the cage, waiting at C Deck: dark mahogany, plainly fitted
z=Z['C']; X,ya,yb,h=2.62,YF+.45,YL-.35,7.0; rect('floor2',FL(z+.03),-X,X,YF+.40,yb,sc=(3.182,3.182))
for F,u0,u1 in((WX(X,-1),ya,yb),(WX(-X,1),ya,yb),(WY(yb,-1),-X,X)):
    f=lev(F,z); rect('mahog',f,u0,u1,0,h,0.,turn=True); run('mahog',f,u0,u1,SK,1,1); run('mahog',f,u0,u1,DR,1,1); run('mahog',f,u0,u1,[(d*.6,v*.6+h-.30) for d,v in CO],1,1); [(pan(f,a,b,.6,2.7,m='mahog'),pan(f,a,b,3.35,6.45,m='mahog')) for a,b in parts(u0,u1)]
f=lev(WY(ya,1),z); wallr('mahog',f,-X,X,0,h,[(-1.4,1.4,0,6.75)],0.,turn=True); box('mahog',-1.4,1.4,ya-.12,ya,z+6.75,z+7.0); [box('mahog',*sorted((s*1.4,s*1.52)),ya-.12,ya+.05,z,z+6.75) for s in(1,-1)]
c0=CID[0]; rect('obs',CE(z+h),-X,X,ya,yb,sc=(1.,1.)); [box('mahog',x-.05,x+.05,ya,yb,z+h-.10,z+h,skip='+z') for x in(-X+.05,-.9,.9,X-.05)]; [box('mahog',-X,X,y-.05,y+.05,z+h-.10,z+h,skip='+z') for y in(ya+.05,(ya+yb)/2,yb-.05)]; LAMPS.append((0,(ya+yb)/2+.9,z+h-.02,0.)); lamp(0,(ya+yb)/2+.5,z+6.2,80,(1,.90,.78),.14)
O=rbox(-2.1,2.1,yb-1.35,yb-.12,.10); cushion('moq',O,z+1.28,z+1.55,crown=.05,S=(2.,2.),pipe='cretc',pr=.014); box('mahog',-2.15,2.15,yb-1.38,yb-.05,z+1.10,z+1.28); [box('mahog',x-.05,x+.05,y-.05,y+.05,z,z+1.1) for x in(-2.,0,2.) for y in(yb-1.28,yb-.2)]
box('brass',X-.35,X-.02,ya+.9,ya+1.35,z+3.3,z+3.9); tube('brass',[(X-.30,ya+1.12,z+3.9),(X-.34,ya+1.12,z+4.05),(X-.55,ya+1.12,z+4.15)],.03,6)
for i in range(6):   # the lattice gate, folded back to port
    x=-1.36+.10*i; box('bronze',x-.016,x+.016,YF+.27,YF+.30,z+.06,z+6.7)
    if i<5: [tube('bronze',[(x,YF+.255+.03*q,z+v),(x+.10,YF+.255+.03*q,z+v+(.5 if q else -.5))],.012,4,cap=False) for q in(0,1) for v in(1.,2.2,3.4,4.6,5.8)]
# ---------------- cane furniture after the photograph: wing chairs, a settee, a low chair, with loose cushions in a printed cotton
WG=([0,.08,.25,1.0,1.29,1.305,1.32,1.335,1.42,1.75],[1.90,2.07,2.15,2.17,2.23,2.50,2.95,3.29,3.43,3.47]); TB_=([0,.08,.25,1.3,1.65],[2.10,2.30,2.39,2.41,2.46]); ARC=[0,.04,.08,.13,.2,.5,.8,.87,.92,.96,1.]; AZ=lambda t:.42-.25*max(0.,1-min(t,1-t)/.2)**2;  LO=([0,.08,.25,1.2,1.5,1.83],[1.86,2.02,2.12,2.14,2.26,2.38]); SE=([0,.08,.25,1.2,1.5,1.83],[1.9,2.08,2.18,2.2,2.4,2.62])
def wicker(n,a,OL,back,lo,seats=1,dp=1.83,q=.16,ln=(1.0,.095,0.)):   # ln: from which height the back leans, how much, and how far the hind legs run out below. Sizes of the wing chair and the settee: solved from the photograph on 25 December
    SHOW(n,lo); h2=dp/2; nb=5 if lo else max(9,int(a*9)); arc=np.linspace(0,pi/2,3 if lo else 6); ys=np.linspace(0,dp-q,5 if lo else 13)[:-1] if not lo else [0,.25,1.0,1.4]
    ys=sorted(set([*ys,*([1.29,1.305,1.32,1.335,1.42] if OL is WG else [])])); S=[(-a,y,y/dp) for y in ys if y<dp-q-.01]+[(-a+q-q*math.cos(t),dp-q+q*math.sin(t),1.) for t in arc]; B=[(x,dp,1.) for x in np.linspace(-a+q,a-q,nb)[1:-1]]; C=S+B+[(-x,y,k) for x,y,k in S[::-1]]; nS=len(S)
    hh=[float(np.interp(y,*OL)) if i<nS or i>=len(C)-nS else back for i,(x,y,k) in enumerate(C)]; hh=[max(v,0) if not(y>dp-q-.001) else (v+(back-v)*1.) for v,(x,y,k) in zip(hh,C)]; crest=lambda x:.05*math.cos(min(1,abs(x)/a)*pi/2) if a<2 else .0
    def p(i,z,o=0.): x,y,k=C[i]; X=x*(1-o/a); Y=y-o*(1 if y>dp-q else 0); return (X,h2-Y-(k**3 if ln[2] else k)*(ln[1]*max(0.,z-ln[0])+ln[2]*max(0.,1.3-z)),z)
    I=range(len(C)); L=lambda z,o=0.:[p(i,z if not callable(z) else z(i),o) for i in I]; H=lambda i:hh[i]+(crest(C[i][0]) if C[i][1]>=dp-.001 else 0.); sg=4 if lo else 7; fr=lambda z,o=0.:[(x,h2+o,z) for x in np.linspace(-a,a,3 if lo else max(4,int(a*4)))]
    if lo: cpanel('cw',L(H),L(.42),n=2); cpanel('cw',fr(1.0),fr(.42)); crail('cp',L(H),.045,4,.5)
    else:
        for z0,z1,m in((.42,.48,'cw'),(.48,.71,'cn'),(.71,1.32,'cw'),(1.32,1.55,'cn')): cpanel(m,L(z1),L(z0),(.5,.5) if m=='cw' else (.376,.376)); z1<1.4 and cpanel(m,fr(min(z1,1.0)),fr(z0),(.5,.5) if m=='cw' else (.376,.376))
        tb=OL is TB_; cpanel('cw',L(lambda i:H(i)-.27) if tb else L(H),L(1.55),n=3); tb and (cpanel('cn',L(lambda i:H(i)-.06),L(lambda i:H(i)-.27),(.376,.376)),cpanel('cw',L(H),L(lambda i:H(i)-.06))); crail('cp',L(1.0,-.015),.032,6,.5); crail('cp',fr(1.0,.015),.032,6,.5); crail('cr',L(.42),.028,5); crail('cr',fr(.42),.028,5); crail('cp',[(-a,h2+.01,1.5)]+[(-a,h2+.01,1.75)]+L(lambda i:H(i)+.01)+[(a,h2+.01,1.75),(a,h2+.01,1.5)],.047,sg,.5,.9)
    for s in(1,-1):
        crail('cr',[(s*a,h2,.09),(s*a,h2,.42),(s*a,h2,1.0),(s*a,h2,1.8)],.036,4 if lo else 6); crail('cr',[(s*(a-.05),-h2+.04-ln[2]*(1.3-z),z) for z in(.09,.44)],.036,4 if lo else 6)
        if not lo: [ball('cr',(s*x,y,.05),(.052,.052,.05),n=4,m=7) for x,y in((a,h2),(a-.05,-h2+.04-ln[2]*1.25))]; crail('cr',[(s*a,h2-.03-(dp-.07+ln[2]*(1.3-AZ(t)))*t,AZ(t)) for t in ARC],.016,4)
    if not lo: crail('cr',[(-a+2*a*t,h2,.42-.25*max(0.,1-min(t,1-t)*2*a/.36)**2) for t in sorted({0.,1.,.5,*[e/2/a for e in(.07,.15,.24,.36)],*[1-e/2/a for e in(.07,.15,.24,.36)]})],.016,4)   # a bent brace at each leg, no legs between: photograph
    if not lo:
        E=[i for i in I if C[i][1]>.06]; cpanel('cret',[p(i,H(i)-.05,.055) for i in E],[p(i,1.45,.055) for i in E],(1.,1.),n=3)
    w=(2*a-.16)/seats
    for j in range(seats):
        x0=-a+.08+w*j+.015; x1=x0+w-.03; cushion('cret',rbox(x0,x1,-h2+.10,h2-.02,.10,3 if lo else 4),1.02,1.52,crown=.07,S=(1.,1.),pipe='cretc',pr=.015,lo=bool(lo),pseg=5)
        ht=back-1.62-(.22 if a<2 else .06); cushion('cret',rbox(x0+.05,x1-.05,1.60,1.60+ht,.13,3 if lo else 4),0.,.24,F=lambda x,y,z:(x,-h2+.10+z-ln[1]*max(0.,y-ln[0]),y),crown=.07,S=(1.,1.),pipe='cretc',pr=.014,lo=bool(lo),pseg=5)
    MAIN()
for lo in(0,1): wicker('s2chair',1.0,WG,3.47,lo,dp=1.75,ln=(1.4,.24,.15)); wicker('s2settle',3.13,TB_,2.48,lo,seats=3,dp=1.65,ln=(1.4,.22,.10)); wicker('s2chairb',.80,SE,2.62,lo)
def oakchair(lo):   # square oak elbow chair with a covered seat and back, by the port lobby
    SHOW('s2chairl',lo); a,h2=1.06,.92; m='s2lf'
    for s in(1,-1):
        box(m,s*a-.085,s*a+.085,h2-.17,h2,0,2.40,grain='z'); box(m,s*a-.085,s*a+.085,-h2,-h2+.17,0,2.46,grain='z'); slabp(m,lambda u,v,d,s=s:(s*a+u,v,2.40+d),[(-.15,-h2-.02),(.15,-h2-.02),(.17,h2-.1),(.10,h2+.09),(-.10,h2+.09),(-.17,h2-.1)],0,.085,.02,k=1); box(m,s*a-.04,s*a+.04,-h2+.17,h2-.17,.95,1.18); box(m,s*a-.035,s*a+.035,-h2+.17,h2-.17,.32,.42)
        if not lo: [box(m,s*a-.03,s*a+.03,y-.07,y+.07,1.18,2.40,grain='z') for y in(-.35,0.,.35)]; [box(m,s*x-.075,s*x+.075,-h2+.05,-h2+.11,1.15,2.32,grain='z') for x in(.72,.90)]
    box(m,-a+.085,a-.085,h2-.13,h2-.04,.92,1.18); box(m,-a+.085,a-.085,-h2+.04,-h2+.13,.95,1.18); top=lambda x:2.46+.30*math.cos(x/a*pi/2)**1.3 if abs(x)<a else 2.46; X=np.linspace(-a-.10,a+.10,5 if lo else 15); slabp(m,lambda u,v,d:(u,-h2+.03+d,v),[(-a-.10,2.24),(a+.10,2.24)]+[(x,top(x)) for x in X[::-1]],0,.13,.025,k=1)
    F=lambda u,v,d:(u,-h2+.11+d,v); ring(m,F,R(-.58,.58,1.42,2.24),[(0,-.05),(0,.03),(.06,.03),(.07,.0)]); rect('cret',F,-.52,.52,1.48,2.18,.012,sc=(1.,1.)); rect('cret',lambda u,v,d:(u,-h2+.05-d,v),-.58,.58,1.42,2.24,0.,sc=(1.,1.)); cushion('cret',rbox(-a+.10,a-.10,-h2+.14,h2-.03,.05,3),1.14,1.36,crown=.08,S=(1.,1.),pipe='cretc',pr=.013,lo=bool(lo),pseg=5); MAIN()
oakchair(0); oakchair(1)
yq=-358.35+2.3-.92; INST['s2chair']=[(4.67,-356.0,zb,0.),(-7.4,-356.16,zb,0.),(12.3,-341.85,zc_,180.),(17.0,-341.85,zc_,180.)]; INST['s2chairb']=[(10.85,-341.95,zb,-90.)]; INST['s2settle']=[(-1.42,-356.375,zb,0.),(-14.6,-341.6,zc_,180.)]; INST['s2chairl']=[(-21.05,-353.45,zb,-90.)]
solid('s2chair',[(-1.05,1.05,-1.35,.92,0,3.5)]); solid('s2chairb',[(-.85,.85,-1.05,.95,0,2.6)]); solid('s2settle',[(-3.2,3.2,-1.1,.87,0,2.5)]); solid('s2chairl',[(-1.2,1.2,-.95,1.0,0,2.6)])
for lo in(0,1): SHOW('s2table',lo); sg=24 if not lo else 10; lathe('s2turn',[(0,2.36),(.92,2.36),(.95,2.33),(.95,2.28),(.90,2.25),(.10,2.24)],(0,0,0),sg); lathe('s2turn',[(.13,2.25),(.12,2.1),(.075,1.95),(.07,1.75),(.12,1.45),(.13,1.2),(.075,.95),(.10,.9),(.10,.75),(.07,.6)],(0,0,0),12 if not lo else 6); [tube('s2turn',[(.05*math.cos(a),.05*math.sin(a),.78),(.35*math.cos(a),.35*math.sin(a),.62),(.62*math.cos(a),.62*math.sin(a),.25),(.80*math.cos(a),.80*math.sin(a),.05)],[.05,.045,.04,.045],6 if not lo else 4) for a in(.5,.5+2*pi/3,.5+4*pi/3)]; MAIN()
INST['s2table']=[(14.65,-341.6,zc_,0.)]; solid('s2table',[(-.8,.8,-.8,.8,0,2.35)])
# ---------------- eyes, cameras, finish
turn_all(); [INST[n].insert(0,INST[n].pop(5)) for n in('standbal','standbals','standbalo')]
EY=[(x,y,Z[L]+5.3) for L in 'OADEF' for x in(-6,6,0) for y in(-352.5,)]+[(x,y,Z[L]+5.3) for L in 'BC' for x in(-19,-13,0,13,19) for y in(-354,)]+[(x,-346,Z[L]+5.3) for L in 'BC' for x in(-19,-13,13,19)]+[(s*x,-338,S[4]+5.3) for S in ST for s in(1,-1) for x in(2,6)]
g_=(22.854,-349.179,-13.666); l_=(12.6,-357.2,-22.8); VIEWS=dict(wp=((-18.2,-357.95,-13.65),(-18.2,-340.,-13.95),118),ws=((18.4,-357.95,-13.65),(18.4,-340.,-13.95),118),win=((17.4,-350.6,-13.4),(18.2,-358.35,-13.8),72),dr=((13.6,-352.6,-13.4),(13.5,-358.35,-13.9),62),dr2=((-13.2,-354.6,-13.2),(-13.2,-358.35,-13.7),50),g=(g_,(g_[0]-.9917,g_[1]-.1284,g_[2]+.1129),69.1),lift=(l_,(l_[0]-.76,l_[1]+.65,l_[2]-.05),69),lw=((12.367,-356.651,-22.858),(5.197,-349.801,-21.558),96),bfwd=((14.,-355.5,-13.3),(2.5,-344.,-14.6),72),bport=((-19.,-344.5,-13.2),(-8.,-353.,-14.6),76),bland=((5.5,-336.,-8.8),(-5.,-346.,-10.4),78),cage=((.9,-355.6,-22.4),(-.2,-347.,-23.8),62),
 chairs=((9.2,-352.6,-14.4),(-1.5,-358.,-16.7),52),wing=((6.6,-353.9,-15.6),(4.4,-357.3,-16.9),44),bal=((14.,-347.2,-14.6),(9.2,-346.4,-15.9),66),col=((12.6,-353.2,-13.6),(9.5,-349.7,-13.9),58),oh=((-7.6,-354.8,5.4),(6.5,-345.,3.),82),well=((6.2,-351.2,5.6),(5.,-338.,-3.),80),oland=((-6.5,-335.6,.6),(5.,-346.,2.4),84),ah=((-7.,-353.8,-4.2),(6.,-349.,-4.8),82),dh=((8.6,-355.8,-32.8),(-6.,-350.,-33.6),82),eh=((8.4,-351.4,-41.7),(-6.,-353.9,-42.4),80),fh=((8.,-354.4,-50.3),(-6.,-349.,-51.2),82),
 cst=((26.5,-343.,-22.3),(13.,-357.,-23.4),74),cpt=((-14.,-344.6,-22.3),(-23.,-357.,-23.),76),lett=((17.6,-354.2,-22.6),(14.6,-357.8,-23.2),56),vest=((-14.5,-352.6,-13.4),(-22.,-355.2,-14.4),62),swl=((-15.,-343.2,-14.2),(-9.2,-346.6,-13.2),70),foot=((4.6,-352.4,-23.),(3.6,-346.6,-24.6),66),down=((-6.,-351.9,-13.2),(-6.,-341.,-20.),72),dland=((6.,-336.,-27.5),(-5.,-345.,-29.),80),floor=((15.,-347.,-13.6),(17.,-351.5,-18.5),60),smk=((13.4,-352.6,-13.2),(13.4,-358.4,-14.4),62),beams=((16.,-343.,-14.6),(12.,-355.,-10.2),80))
VIEWS['pw']=(*VIEWS['g'][:2],92)   # the photograph's place, wider: covers the whole plate
if __name__=='__main__': finish('stair2f',EY,VIEWS,[(16.,-353.,-13.6),(-16.,-353.,-22.4),(0.,-338.,-.4),(0.,-352.8,-41.8)],None,sky=((.62,.74,.86),.5),res=4096,exposure=1.0,sharp=36,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-60.),fog=['#c3d3e0',.00052]))
