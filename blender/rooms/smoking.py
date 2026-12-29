"""First class smoking room, A Deck: 65 x 63 ft, 12 ft 3 in high (The Shipbuilder, 1911, p. 77). Ship frame in feet: x to starboard, y to the bow, z up from A Deck.
Walls after Fig. 83 of The Shipbuilder; every table and chair after White Star's printed plan of Titanic of December 1911, which differs from it before the fire and along the casing;
heights and ornament measured in photographs of Olympic's room (William Rau 1911, Robert Welch H1548 and H1549 1911, later ones for measuring only). Sources and guesses: research/rooms/smoking.md. Textures: tex_smoking.py."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('tex_fix_soft.py').read())
import json as _js
pi=math.pi; rs=np.random.default_rng(14); HC=12.25; AT=_js.load(open('tex/sm_atlas.json')); smo=lambda q:(lambda q:q*q*(3-2*q))(min(1.,max(0.,q)))
# ---------------- materials
V_=lambda **k:dict(k='varnish',**k); MB=(.17,.042,.018); PB=(.33,.27,.23)
mat('mahl',tex='sm_mahog.jpg',rough=.30,lm=True,bakecol=MB,web=V_()); mat('mahm',tex='sm_mahog.jpg',rough=.27,bakecol=MB,web=V_(cut=1.8)); mat('flame',tex='sm_flame.jpg',rough=.22,bakecol=MB,web=V_(cut=1.4))
mat('mop',tex='sm_mop.jpg',rough=.20,bakecol=PB,web=V_(cut=1.6)); mat('carve',tex='sm_carve.jpg',nrm='sm_carve_n.png',rough=.34,bakecol=MB,web=V_(cut=1.6)); mat('carvec',tex='sm_carvec.png',nrm='sm_carvec_n.png',rough=.34,alpha=True,bakecol=MB,web=V_(cut=1.6)); mat('run',tex='sm_run.jpg',rough=.22,bakecol=PB,web=V_(cut=2.4))
mat('grille',tex='sm_run.jpg',rough=.36,metal=.5,bakecol=(.40,.34,.24),web=dict(k='metal',cut=2.4)); mat('nail',tex='sm_run.jpg',rough=.40,two=True,bakecol=(.17,.19,.12),web=dict(k='glaze',cut=9.))
mat('glassA',tex='sm_glassA.jpg',rough=.25,emit=1.12,web=dict(glow=False)); mat('glassB',tex='sm_glassB.jpg',rough=.25,emit=1.12,web=dict(glow=False)); mat('bay',tex='sm_bay.jpg',rough=.25,emit=1.2,web=dict(glow=False))
mat('floor',tex='sm_floor.jpg',rough=.33,lm=True,bakecol=(.165,.080,.085),web=dict(k='glaze')); mat('band',(.305,.046,.027),.33,lm=True,web=dict(k='glaze')); mat('bandb',(.024,.112,.150),.33,lm=True,web=dict(k='glaze'))
mat('ceil',(.75,.715,.610),.6,lm=True); mat('cmould',(.77,.735,.630),.5,web=dict(cut=2.2))
mat('leather',tex='sm_leather.jpg',nrm='sm_leather_n.png',rough=.30,ns=1.,bakecol=(.235,.325,.215),web=dict(k='glaze',cut=1.7,sharp=62,env=2.)); mat('hidep',(.125,.190,.120),.38,web=dict(k='glaze',cut=9.,env=1.6))
mat('marb',tex='sm_marble.jpg',rough=.16,bakecol=(.74,.72,.68),web=dict(k='stone')); mat('marc',(.77,.75,.71),.22,nrm='sm_carve_n.png',web=dict(k='stone')); mat('ply',tex='sm_ply.jpg',rough=.45,bakecol=(.42,.44,.40),web=dict(k='canvas')); mat('misc',tex='sm_misc.jpg',rough=.6)
mat('gilt',(.50,.33,.115),.30,1.,web=dict(k='metal')); mat('brass',(.66,.46,.2),.35,1.,web=dict(k='metal')); mat('bronze',(.16,.095,.045),.36,.85,web=dict(k='metal')); mat('iron',(.030,.028,.026),.5,.6,web=dict(k='iron'))
mat('steel',(.30,.30,.31),.34,1.,web=dict(k='iron')); mat('mirror',(.66,.67,.66),.02,1.); mat('globe',(1,.88,.68),.25,emit=1.9); mat('bulb',(1,.84,.60),.3,emit=4.); mat('dark',(.012,.010,.009),.8); mat('coal',(.02,.018,.017),.8); mat('fire',(1,.30,.06),.9,emit=1.6,web=dict(fire=1))
mat('brasst',(.86,.65,.31),.30,.72,two=True,web=dict(k='metal',env=1.9)); mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('ttop',(.47,.41,.275),.40,web=dict(k='glaze',cut=9.)); mat('dglass',(.44,.50,.46),.06,emit=.30,web=dict(glow=False)); mat('plate',(.64,.64,.62),.32,.55,web=dict(k='glaze',env=1.4)); mat('dram',(.27,.082,.010),.08,web=dict(k='glaze')); mat('shade',(.95,.62,.34),.7,emit=1.0,two=True); mat('fring',(.62,.40,.17),.8,two=True); mat('paper',(.80,.78,.70),.8,web=dict(k='linen')); mat('blot',(.10,.17,.12),.9,web=dict(k='linen'))
for n_ in M: M[n_]['web'].setdefault('spp',2400)   # light samples for each corner. With the usual 260 a few rays that find a wall lamp stain single corners of the leather and the mahogany, and the stain runs over the whole surface
import kit as _K; _m0=_K._material
def _calm(n,T,k=.55):   # light thrown back by red tiles and red wood keeps about half of its colour: the eye gets used to a red room, a picture does not, and green leather would turn yellow in it
    m=_m0(n,T)
    if n in('mahl','mahm','flame','carve','carvec','floor','band','bandb','leather','hidep','ttop'):
        nt=m.node_tree; i=nt.nodes['Principled BSDF'].inputs['Base Color']; L,g,x,f=(nt.nodes.new(q) for q in('ShaderNodeLightPath','ShaderNodeRGBToBW','ShaderNodeMix','ShaderNodeMath')); x.data_type='RGBA'; f.operation='MULTIPLY'; f.inputs[1].default_value=k; nt.links.new(L.outputs['Is Diffuse Ray'],f.inputs[0]); nt.links.new(f.outputs[0],x.inputs[0])
        if i.is_linked: s=i.links[0].from_socket; nt.links.new(s,g.inputs[0]); nt.links.new(s,x.inputs[6])
        else: c=tuple(i.default_value); g.inputs[0].default_value=c; x.inputs[6].default_value=c
        nt.links.new(g.outputs[0],x.inputs[7]); nt.links.new(x.outputs[2],i)
    if os.environ.get('BACK') and not M[n]['two'] and not M[n]['web'].get('clear'):   # test pictures: every face seen from behind glows magenta. The page does not draw those, so there would be a hole
        nt=m.node_tree; o=nt.nodes['Material Output'].inputs[0]; src=o.links[0].from_socket; G_,E_,X_=(nt.nodes.new(q) for q in('ShaderNodeNewGeometry','ShaderNodeEmission','ShaderNodeMixShader')); E_.inputs[0].default_value=(1,0,1,1); E_.inputs[1].default_value=3.; Q_,P_=nt.nodes.new('ShaderNodeLightPath'),nt.nodes.new('ShaderNodeMath'); P_.operation='MULTIPLY'; nt.links.new(G_.outputs['Backfacing'],P_.inputs[0]); nt.links.new(Q_.outputs['Is Camera Ray'],P_.inputs[1]); nt.links.new(P_.outputs[0],X_.inputs[0]); nt.links.new(src,X_.inputs[1]); nt.links.new(E_.outputs[0],X_.inputs[2]); nt.links.new(X_.outputs[0],o)
    return m
_K._material=_calm
_o0=_K.orient
def _faces(eyes,rays=2200):
    """the kit lets whole pieces vote with random rays, and small ones often get none. Here every single face is looked at from the places a visitor can reach from the entrance, and is turned to whoever sees it: the page does not draw backs, a face the wrong way round is a hole. Furniture is built with its faces outwards, so the kit's vote on it is left out"""
    import random,time; from mathutils.bvhtree import BVHTree; from mathutils import Vector; from mathutils.geometry import tessellate_polygon as tess
    t0=time.time(); kp=_K.orient_piece; _K.orient_piece=lambda g:None; _o0(eyes,rays); _K.orient_piece=kp; q=random.Random(5); C=_K.CLAIM[0]['p'][0]; ACC,M_,INST_=_K.ACC,_K.M,_K.INST; dn=Vector((0,0,-1)); room=[Vector((math.cos(t),math.sin(t),0)) for t in np.arange(8)*pi/4]
    inn=lambda x,y:sum(1 for (a,b),(c,d) in zip(C,C[1:]+C[:1]) if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a)%2; DO={}; [DO.setdefault(d['s'],{}).__setitem__(d['i'],d['t']) for d in _K.DOORS]
    TR={}
    def tri(k):   # the same triangles for the rays and for the points they aim at, or bent faces look as if they were seen from both sides
        a=ACC[k]; L=TR.setdefault(k,[])
        if len(L)<len(a['f']): vv=np.concatenate(a['v']); L+=[[(0,1,2)] if len(f)==3 else [(0,1,2),(0,2,3)] if len(f)==4 else [t for t in tess([[Vector(p) for p in vv[list(f)]]])] for f in a['f'][len(L):]]
        return L
    def world(far,wide):   # everything as it stands. Cut-out pictures and clear glass hide nothing
        V=[]; F=[]; W=[]; own=[]; nf=0; have={k[0][2:-1] for k in ACC if k[0].endswith('~')}
        for k,a in ACC.items():
            if M_[k[1]]['web'].get('clear'): continue
            i_=k[0].startswith('i_'); n=k[0][2:].rstrip('~'); lo=k[0].endswith('~')
            if i_ and (lo!=bool(far) if n in have else lo): continue
            vv=np.concatenate(a['v']).astype(float)
            for m,pl in enumerate(INST_[n] if i_ else [(0.,0.,0.,0.)]):
                t=math.radians(pl[3]+(92.*DO[n].get(m,0) if wide and i_ and n in DO else 0)); w=vv@np.array([[math.cos(t),math.sin(t),0],[-math.sin(t),math.cos(t),0],[0,0,1.]])+np.array(pl[:3]); f0=-10**9
                if not M_[k[1]]['alpha']:
                    f0=nf; n0=len(V); V+=w.tolist()
                    for j,(f,T) in enumerate(zip(a['f'],tri(k))): F+=[(f[x]+n0,f[y]+n0,f[z]+n0) for x,y,z in T]; own+=[f0+j]*len(T)
                    nf+=len(a['f'])
                W.append((k,i_,m,w,f0))
        return BVHTree.FromPolygons(V,F,all_triangles=True),W,own
    def places(bt):
        X_,Y_=np.arange(-30.4,30.5,2.),np.arange(-327.4,-262.5,2.); ok=set(); E=[]; st=[(24,19)]
        while st:
            c=st.pop()
            if c in ok or not(0<=c[0]<len(X_) and 0<=c[1]<len(Y_)): continue
            x,y=float(X_[c[0]]),float(Y_[c[1]]); e=Vector((x,y,5.4)); h=bt.ray_cast(e,dn)
            if not inn(x,y) or h[0] is None or any(bt.ray_cast(e,d,.45)[0] is not None for d in room): continue
            ok.add(c); E+=[(x,y,5.4),(x,y,4.2)] if h[0].z<.3 else []
            for a,b in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
                d=Vector((a*2.,b*2.,0)); L_=d.length
                if bt.ray_cast(e,d/L_,L_)[0] is None: st.append((c[0]+a,c[1]+b))
        return np.array(E)
    def spots(P,n,T):   # points spread over a face, also one with a hollow outline
        A=[float(np.linalg.norm(np.cross(P[b]-P[a],P[c]-P[a])))+1e-12 for a,b,c in T]; O=[]
        for a,b,c in q.choices(T,A,k=n):
            u,v=q.random(),q.random(); u,v=(1-u,1-v) if u+v>1 else (u,v); O.append(P[a]+(P[b]-P[a])*u+(P[c]-P[a])*v)
        return O
    def vote(bt,W,own,EY,far,wide,G):
        EV=[Vector(e) for e in EY]
        for k,i_,m,w,f0 in W:
            if M_[k[1]].get('two') or (far and not k[0].endswith('~')) or (wide and k[0][2:] not in DO) or (i_ and m not in _pick(len(INST_[k[0][2:].rstrip('~')]))): continue
            TT=tri(k)
            for j,f in enumerate(ACC[k]['f']):
                P=w[list(f)]; r=P-P[0]; nn=np.cross(r,np.roll(r,-1,0)).sum(0); s_=float(np.linalg.norm(nn))
                if s_<2e-5: continue
                D=EY-P.mean(0); l=np.sqrt((D*D).sum(1)); sd=(D@nn)/s_/l; I=[]; g=G.setdefault((k,j),[0,0])
                for side in(0,1):
                    o=np.where(sd>.05 if side==0 else sd<-.05)[0]; I.append((side,list(o[np.argsort(l[o])][:4]),list(o)))
                for rn in(0,1):
                    if rn and sum(g)>2: break
                    for c in spots(P,16 if rn else 4 if s_<1. else 8,TT[j]):
                        cp=Vector(c)
                        for side,near,al in I:
                            if not al: continue
                            for e in near+[q.choice(al) for _ in range(6)]:
                                d=cp-EV[e]; L_=d.length; h=bt.ray_cast(EV[e],d/L_,L_+.01)
                                if h[0] is None or own[h[2]]==f0+j or h[3]>L_-.0015: g[side]+=1
        return G
    rep_=[]; G={}; TW=set(); N0={k:len(a['f']) for k,a in ACC.items()}
    for far,wide,last in((0,1,0),(0,0,0),(0,0,1),(1,0,1)):   # wide: with all doors standing open, to see the leaves from their other side
        bt,W,own=world(far,wide); EY=places(bt) if not wide else places(world(0,0)[0]); vote(bt,W,own,EY,far,wide,G)
        if wide: continue
        fl=0; tw=[]
        for (k,j),(fr,bk) in G.items():
            if bk>1.5*fr and bk>0: a=ACC[k]; n_=len(a['f'][j]); a['f'][j]=a['f'][j][::-1]; a['uv'][j]=a['uv'][j][::-1]; TR[k][j]=[(n_-1-x,n_-1-y,n_-1-z) for x,y,z in TR[k][j]]; fl+=1; G[(k,j)]=[bk,fr]
            elif last and bk>0 and bk>.3*fr: tw.append((k,j))
        old=_K.GRP[0]; TW.update(tw)
        for k,j in tw:
            a=ACC[k]; vv=np.concatenate(a['v']); P=vv[list(a['f'][j])].astype(float); r=P-P[0]; nn=np.cross(r,np.roll(r,-1,0)).sum(0); nn/=np.linalg.norm(nn); _K.GRP[0]=k[0]; add(k[1],[tuple(v-nn*.006) for v in P[::-1]],[tuple(range(len(P)))],[list(a['uv'][j][::-1])])
        _K.GRP[0]=old; rep_.append((len(EY),fl,len(tw))); G={} if last else G
    print('FACES places, turned, second side (near shapes / far shapes)',rep_,round(time.time()-t0),'s')
    if os.environ.get('BACK'):   # what is still seen from behind
        bt,W,own=world(0,0); G=vote(bt,W,own,places(bt),0,0,{}); R={}; globals()['_dbg']=(bt,W,own)
        for (k,j),(fr,bk) in G.items():
            if bk>1.5*fr and (k,j) not in TW and j<N0[k]: vv=np.concatenate(ACC[k]['v']); P=vv[list(ACC[k]['f'][j])]; r=P-P[0]; R.setdefault(k,[]).append((round(float(np.linalg.norm(np.cross(r,np.roll(r,-1,0)).sum(0)))/2,4),bk,fr,tuple(np.round(P.mean(0),2).tolist())))
        for k,L in sorted(R.items(),key=lambda x:-sum(v[0] for v in x[1])):
            L=[v for v in L if v[1]>3]
            if L: print('STILL',k,len(L),'faces',round(sum(v[0] for v in L),3),'sq ft',sorted(L,reverse=True)[:3])
def _pick(n): return set(range(n)) if n<6 else {0,n//5,2*n//5,3*n//5,4*n//5,n-1}
_K.orient=_faces
# ---------------- small tools
def hand(F): o=np.array(F(0,0,0),float); return float(np.linalg.det(np.array([np.subtract(F(*e),o) for e in((1,0,0),(0,1,0),(0,0,1))])))
def uvr(n,F=None,flip=False,cut=(0,0,1,1)):   # a piece of a sheet; turned over where the wall runs the other way, so that no picture is mirrored
    s,a,b,c,e=AT[n]; a,b,c,e=a+(b-a)*cut[0],a+(b-a)*cut[2],c+(e-c)*cut[1],c+(e-c)*cut[3]; return s,((b,a,c,e) if (F is not None and hand(F)<0)^flip else (a,b,c,e))
def art(F,n,u0,u1,v0,v1,d=.012,flip=False,cut=(0,0,1,1),m=None): s,q=uvr(n,F,flip,cut); rect(m or s,F,u0,u1,v0,v1,d,uv=q)
def artv(F,n,u0,u1,v0,v1,d=.012,m=None): s,(a,b,c,e)=uvr(n); quad(m or s,[F(u0,v0,d),F(u1,v0,d),F(u1,v1,d),F(u0,v1,d)],[(b,c),(b,e),(a,e),(a,c)])   # drawn lying, hung upright
def glz(F,n,P,d,box): s,(a,b,c,e)=uvr(n,F); poly(s,F,P,d,uvf=lambda u,v:(a+(u-box[0])/(box[1]-box[0])*(b-a),c+(v-box[2])/(box[3]-box[2])*(e-c)))
RL=dict(r_skirt=5.,r_blocks=2.04,r_rope=2.08,r_nail=3.2)
def runuv(r): _,_,_,c,e=AT[r]; return (lambda l:l/RL[r]),(lambda t:c+(e-c)*t)
def mo(P,prof,m='mahm',closed=False,row=None,z=0.): sweep(m,[(x,y,z) for x,y in P],prof,closed=closed,uvs=runuv(row) if row else None)   # a moulding along the walls, the room to the right of the way
def lvl(m,F,u0,u1,prof,row=None):   # level moulding on one wall. prof (height, depth)
    s=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(prof,prof[1:])])]; f=runuv(row) if row else None; grid(m,[[F(u,v,d) for v,d in prof] for u in(u0,u1)],[[(f[0](u),f[1](k/s[-1])) if f else (u/4,k/2+prof[0][0]*.3) for k in s] for u in(u0,u1)])
def track(m,F,P,prof,closed=False,row=None):   # a moulding that follows a line on the wall. prof (to the right of the way, depth)
    P=np.asarray(P,float); N=offs(np.c_[P,P[:,0]*0],closed)
    if closed: P=np.r_[P,P[:1]]; N=np.r_[N,N[:1]]
    L=spread(P); s=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(prof,prof[1:])])]; f=runuv(row) if row else None
    grid(m,[[F(p[0]+n[0]*o,p[1]+n[1]*o,d) for o,d in prof] for p,n in zip(P,N)],[[(f[0](l),f[1](k/s[-1])) if f else (l/4,k/2) for k in s] for l in L])
def panl(F,a,b,c,e,m='flame',k=1.,dd=-.05):   # sunk panel of figured veneer in an ovolo frame
    frame('mahm',F,a,b,c,e,[(-.09*k,0),(-.09*k,.06*k),(-.03*k,.10*k),(.03*k,.085*k),(.08*k,.03*k),(.11*k,.02*k),(.11*k,dd)]); q=.11*k; rect(m,F,a+q,b-q,c+q,e-q,dd,sc=(2.,2.),off=(.5-(a+b)/4,.5-(c+e)/4))
def wall(F,a,b,pan=(),doors=(),gaps=(),z1=HC,dw=2.3,holes=()):   # one wall: rows of small panels in the dado, large ones above
    x=a; iv=[]
    for p,q in sorted([(q[0]-.3,q[1]+.3) for q in doors]+list(gaps)): iv.append((x,p)); x=q
    D=[]
    for p,q in iv+[(x,b)]:
        if q-p>.75: n=max(1,round((q-p)/dw)); w=(q-p)/n; D+=[(p+i*w+.2,p+(i+1)*w-.2,1.02,2.92) for i in range(n)]
    wallr('mahl',F,a,b,0,z1,D+list(pan)+list(doors)+list(holes),turn=True); [panl(F,*h,k=.7) for h in D]; [panl(F,*h) for h in pan]
def cons(F,c,w,z0,z1,d0,d1,m=None):   # carved bracket
    s,(a,b,g,h)=uvr('console'); t=np.linspace(0,1,7); D=[d0+(d1-d0)*q**1.6+.10*(d1-d0)*math.sin(q*2*pi) for q in t]; Z=[z0+(z1-z0)*q for q in t]
    grid(m or s,[[F(c+x*w/2,z,d) for z,d in zip(Z,D)] for x in(-1,1)],[[(u,g+(h-g)*q) for q in t] for u in(a,b)]); n='mahm' if m is None else m
    [grid(n,[[F(c+x*w/2,z,k*d) for z,d in zip(Z,D)] for k in(0,1)],[[(z/4,k*d/2) for z,d in zip(Z,D)] for k in(0,1)]) for x in(-1,1)]; quad(n,[F(c+x*w/2,z1,d) for x,d in((-1,0),(1,0),(1,D[-1]),(-1,D[-1]))],[(0,0),(.1,0),(.1,.1),(0,.1)])
def flutes(F,u0,u1,v0,v1,n,d,dep=.05,k=4,m='mahm'):
    w=(u1-u0)/n; X=[u0]; D=[d]
    for i in range(n):
        for j in range(k+1): X.append(u0+i*w+w*.10+w*.80*(1-math.cos(pi*j/k))/2); D.append(d-dep*math.sin(pi*j/k))
    X.append(u1); D.append(d); grid(m,[[F(x,v,q) for v in(v0,v1)] for x,q in zip(X,D)],[[(v/4,x/2) for v in(v0,v1)] for x in X])
def pilas(F,c,w,z0,z1,d,n=5):   # fluted pilaster on a panelled pedestal
    h=w/2; slab('mahm',F,c-h-.10,c+h+.10,0,3.42,0,d+.13); panl(lambda u,v,q:F(u,v,q+d+.135),c-h+.06,c+h-.06,.95,2.95,k=.5,dd=.0); slab('mahm',F,c-h-.17,c+h+.17,0,.62,0,d+.20); slab('mahm',F,c-h-.17,c+h+.17,3.24,3.42,0,d+.21)
    slab('mahm',F,c-h-.07,c+h+.07,3.42,3.60,0,d+.09); slab('mahm',F,c-h-.03,c+h+.03,3.60,3.72,0,d+.05); flutes(F,c-h,c+h,3.72,z1-.86,n,d,.035); [rect('mahm',F,*q,.0,turn=True) for q in()]; [quad('mahm',[F(c+s*h,z0_,0),F(c+s*h,z0_,d),F(c+s*h,z1_,d),F(c+s*h,z1_,0)],[(z0_/4,0),(z0_/4,.1),(z1_/4,.1),(z1_/4,0)]) for s in(-1,1) for z0_,z1_ in((3.72,z1-.10),)]
    slab('mahm',F,c-h-.03,c+h+.03,z1-.88,z1-.82,0,d+.04); s,(a,b,g,e)=uvr('cap',None,False,(.30,0,.66,1)); grid(s,[[F(c+x*(h+f),z1-.82+.72*q,d+f*1.2) for q,f in((0,.0),(.45,.03),(.8,.09),(1,.15))] for x in(-1,1)],[[(u,g+(e-g)*q) for q in(0,.45,.8,1)] for u in(a,b)]); slab('mahm',F,c-h-.17,c+h+.17,z1-.10,z1,0,d+.21)
def frz(F,a,b,z0=10.34,z1=11.14):   # running scrolls of mother-of-pearl, the two halves facing each other
    n=max(2,2*round((b-a)/1.9)); w=(b-a)/n; [art(F,'pfrieze',a+i*w,a+(i+1)*w,z0,z1,flip=i>=n/2) for i in range(n)]; [lvl('mahm',F,a-.05,b+.05,[(z,0),(z+.02,.035),(z+.06,.035),(z+.08,0)]) for z in(z0-.09,z1+.01)]
def strip3(F,c,z0=3.94,w=.57):   # upright strip of inlay in three parts, the upper one the lower one turned round (Rau's plate)
    z=z0; k=w/.69
    for n,h,t in(('strip_lo',2.42,0),('strip_mid',1.66,0),('strip_lo',2.42,1)): art(F,n,c-w/2,c+w/2,z,z+h*k,cut=(0,1,1,0) if t else (0,0,1,1)); z+=h*k+.11
    frame('mahm',F,c-w/2-.03,c+w/2+.03,z0-.04,z-.07,[(-.04,0),(-.04,.04),(0,.05),(.03,.02),(.03,0)])
def tuckpos(F,u,v,d): p=F(u,v,d); q=np.subtract(F(u,v,d+1.),p); return p,math.degrees(math.atan2(-q[0],q[1]))
put=lambda n,x,y,a=0.,z=0.: INST.setdefault(n,[]).append((x,y,z,a))
def face(n,x,y,tx,ty): put(n,x,y,math.degrees(math.atan2(-(tx-x),ty-y)))
def hang(n,F,u,v,d=0.): p,a=tuckpos(F,u,v,d); put(n,p[0],p[1],a,p[2])
def sconce(F,u,v,e=42): hang('sconce',F,u,v); lamp(*F(u,v+.25,1.0),e*1.3,(1,.87,.68),.2)
L0=lambda u,v,d:(u,d,v)
def piece(n):   # a repeated shape, drawn near and once more plain for the distance. front +y
    def w(f):
        for lo in(False,True): GRP[0]='i_'+n+('~' if lo else ''); f(lo); GRP[0]='main'
    return w
# ---------------- plan
XC,YC,YF,YA,XS,XB=10.45,-292.4,-262.7,-327.6,27.6,31.45; XD={1:13.5,-1:13.1}; RX,RY,RP=-16.6,-328.1,1.9   # casing, forward and after wall, sides, bays; doors to the stairs; revolving door: middle, axis, how far its case stands out
BA=[(XS,-300.83),(XB,-305.17),(XB,-317.43),(XS,-321.76)]; BF=[(XS,-267.43),(XB,-271.77),(XB,-284.13),(XS,-288.58)]; mir=lambda P,s:P if s>0 else [(-x,y) for x,y in P[::-1]]; ST=[(XS,-294.6),(20.,-294.6),(20.,-295.7),(XS,-295.7)]; BR=[(XC,-323.),(5.,-323.),(5.,-321.4)]
CASP=[(-XC,-270.1),(-XC,YC),(XC,YC),(XC,-270.1)]
def low(s): return [mir(p,s) for p in [[(XC,-267.1),(XC,YF),(XD[s]-1.6,YF)],[(XD[s]+1.6,YF),(XS,YF),*BF,*ST,*BA,(XS,YA)]+([(XC,YA),(XC,-326.95)] if s>0 else [(20.4,YA)]),([(XC,-324.05)] if s>0 else [(12.8,YA),(XC,YA)])+BR+[(4.05,-321.4)]]]
def top(s): return [mir(p,s) for p in [[(XC,-267.1),(XC,YF),(XS,YF),(XS,-267.43)],[(XS,-288.58),*ST,(XS,-300.83)]]+([[(XS,-321.76),(XS,YA),(XC,YA),*BR,(0,-321.4)]] if s>0 else [[(XS,-321.76),(XS,YA),(20.4,YA)],[(12.8,YA),(XC,YA),*BR,(0,-321.4)]])]
HALF=[(0,YC),(XC,YC),(XC,YF),(XS,YF),*ST,(XS,YA),(XC,YA),*BR]; CASE=[(12.8,YA),(12.8,YA+RP),(20.4,YA+RP),(20.4,YA)]
LOOP=HALF+[(-x,y) for x,y in BR[::-1]+[(XC,YA)]+CASE+[(XS,YA)]+ST[::-1]+[(XS,YF),(XC,YF),(XC,YC)]]
LOOPB=[(0,YC),(XC,YC),(XC,YF),(XS,YF),*BF,*ST,*BA,(XS,YA),(XC,YA),*BR]; LOOPB=LOOPB+[(-x,y) for x,y in LOOPB[:0:-1]]
claim('A',[(-28.2,-262.35),(-10.1,-262.35),(-10.1,-292.05),(10.1,-292.05),(10.1,-262.35),(28.2,-262.35),(28.2,-267.6),(31.8,-271.65),(31.8,-284.25),(28.2,-288.4),(28.2,-301.),(31.8,-305.05),(31.8,-317.55),(28.2,-321.65),(28.2,-328.),(10.1,-328.),(10.1,-323.4),(-10.1,-323.4),(-10.1,-328.),(-28.2,-328.),(-28.2,-321.65),(-31.8,-317.55),(-31.8,-305.05),(-28.2,-301.),(-28.2,-288.4),(-31.8,-284.25),(-31.8,-271.65),(-28.2,-267.6)])
# ---------------- floor: linoleum tiles 16 in square, set cornerwise, a plain border along the walls
FL=lambda u,v,d:(u,v,d); T_=(1.886,1.886); HO=[(-XC,XC,YC,YF+1),(-XC,XC,YA-1,-323.)]; wallr('floor',FL,-XS,XS,YA,YF,HO,sc=T_); [poly('floor',FL,mir(B,s),0.,sc=T_) for B in(BA,BF) for s in(1,-1)]
mo(LOOPB,[(0,.008),(.80,.008)],'band',True); mo(LOOPB,[(.80,.009),(.95,.009)],'bandb',True); mo(LOOPB,[(.95,.008),(1.06,.008)],'band',True)
# ---------------- mouldings round the room
GR=[(.11,.05),(.11,.50)]; B0=[(0,0),(.14,0),(.14,.05),(0,.05)]; B1=[(0,.50),(.13,.50),(.18,.54),(.18,.62),(.10,.68),(0,.70)]; DC=[(0,3.14),(.05,3.14),(.09,3.20),(.17,3.26),(.17,3.35),(.11,3.42),(0,3.42)]
AR=[(0,9.78),(.05,9.78),(.08,9.88),(.15,9.94),(.15,10.02),(0,10.05)]; CO=[(0,11.45),(.06,11.45),(.09,11.52),(.17,11.55),(.17,11.62),(.32,11.72),(.44,11.76),(.47,11.84),(.47,11.97),(.56,12.02),(.62,12.10),(.62,12.18),(.66,12.25)]
for P in[CASP]+low(1)+low(-1): mo(P,GR,'grille',row='r_skirt'); mo(P,B0); mo(P,B1); mo(P,DC)
for P in top(1)+top(-1): mo(P,AR)
mo(LOOP,CO,closed=True)
# ---------------- ceiling: three sections between two mahogany beams, plaster ribs in circles with square corners round an eight-pointed star
FC=lambda u,v,d:(u,v,HC-d); wallr('ceil',FC,-XS,XS,YA,YF,HO,sc=(6.,6.)); RB=[(-.28,0),(-.275,-.085),(-.19,-.135),(-.128,-.085),(-.078,-.19),(0,-.23),(.078,-.19),(.128,-.085),(.19,-.135),(.275,-.085),(.28,0)]
rib=lambda P,c=False:sweep('cmould',[(x,y,HC) for x,y in P],RB,closed=c); R1,E1,R2,E2=7.7,6.2,8.8,7.3; YA_,YB_,YC_=-312.4,-295.15,-277.9; XE=19.75; pol=lambda c,r,t:(c[0]+r*math.cos(t),c[1]+r*math.sin(t))
def ears(c,r=R1,e=E1,t0=None,t1=None,n=11):   # the circle, a square corner at every diagonal; from t0 to t1 anticlockwise if it is not closed
    a=math.acos(e/r); P=[]
    for k in range(-1,6): P+=[(k*pi/2+t,pol(c,r,k*pi/2+t)) for t in np.linspace(-a,a,n)]+[(k*pi/2+pi/4,(c[0]+e*(1 if math.cos(k*pi/2+pi/4)>0 else -1),c[1]+e*(1 if math.sin(k*pi/2+pi/4)>0 else -1)))]
    return [p for t,p in P if -a-1e-6<=t<2*pi-a-1e-6] if t0 is None else [pol(c,r,t0)]+[p for t,p in P if t0+.02<t<t1-.02]+[pol(c,r,t1)]
def star(c,n8=True): rib([pol(c,4.1 if k%2==0 else 3.14,k*pi/8) for k in range(16)],True); [rib([pol(c,4.25,k*pi/2),pol(c,R1-.12,k*pi/2)]) for k in range(4)]
def edge(c,up,lim,x0=None):   # outer rib of a circle, from the middle (or x0) out to the border line, seen towards +y (up=1) or -y
    P=[(x,y-c[1]) for x,y in ears((0,c[1]),R2,E2,math.acos(lim/R2),pi/2-(math.asin(x0/R2) if x0 else 0.),15)][::-1]; return [(x,up*y) for x,y in P]
def pocket(cx,ya,yb,lim,x0):   # closed panel between two circles, on both sides
    for s in(1,-1): lo=[(cx+s*x,ya+y) for x,y in edge((0,0),1,lim,x0)]; hi=[(cx+s*x,yb+y) for x,y in edge((0,0),-1,lim,x0)]; rib(lo+hi[::-1],True)
def endpan(cx,yc,yw,up,lim,case=False): E=edge((0,0),up,lim); rib(([(cx-lim,yw),(-21.2,yw),(-21.2,YA+3.25),(cx+lim,YA+3.25)] if case else [(cx-lim,yw),(cx+lim,yw)])+[(cx+x,yc+y) for x,y in E[::-1]]+[(cx-x,yc+y) for x,y in E[1:]],True)
for s in(1,-1):
    x=s*XE; LM=7.72; [(rib(ears((x,y)),True),star((x,y))) for y in(YA_,YC_)]; pocket(x,YA_,YB_,LM,2.7); pocket(x,YB_,YC_,LM,2.7); endpan(x,YA_,YA+1.02,-1,LM,s<0); endpan(x,YC_,YF-1.02,1,LM)
    w=math.asin(2.45/R1); rib(ears((x,YB_),t0=w,t1=2*pi-w) if s>0 else [(-a,b) for a,b in ears((XE,YB_),t0=w,t1=2*pi-w)[::-1]]); rib([(s*(XS-.3),YB_+2.45),(s*19.15,YB_+2.45),(s*19.15,YB_-2.45),(s*(XS-.3),YB_-2.45)]); rib([(s*19.0,YB_),(s*12.2,YB_)])
rib(ears((0,YA_)),True); star((0,YA_)); LC=8.55; YN=-292.7; t=.10; rib([(x,2*YN-y) for x,y in ears((0,YN),t0=t,t1=pi-t)])
E_1=edge((0,0),1,LC); E_2=edge((0,0),-1,LC); lo=[(x,YA_+y) for x,y in E_1]; hi=[(x,YN+y) for x,y in E_2]; rib(lo+hi[::-1]+[(-x,y) for x,y in hi[1:]]+[(-x,y) for x,y in lo[::-1][:-1]],True)
for s in(1,-1): Q=[(5.45,-322.05),(LC,-322.05)]+[(x,YA_-y) for x,y in edge((0,0),1,LC)[::-1] if x>5.45]; rib([(s*x,y) for x,y in Q],True)
BM=[(-.92,HC),(-.92,12.05),(-.80,11.95),(-.74,11.62),(-.60,11.52),(-.55,11.30),(-.34,11.30),(-.30,11.36),(.30,11.36),(.34,11.30),(.55,11.30),(.60,11.52),(.74,11.62),(.80,11.95),(.92,12.05),(.92,HC)]; l_=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(BM,BM[1:])])]
for s in(1,-1): grid('mahm',[[(s*10.4+a,y,z) for a,z in BM] for y in(YC-.1,-302.,-314.,-322.9)],[[(y/4,k/2) for k in l_] for y in(YC-.1,-302.,-314.,-322.9)]); add('mahm',[(s*10.4+a,YC-.1,z) for a,z in BM],[tuple(range(len(BM)))],[[(a/4,z/2) for a,z in BM]])   # the end at the corner of the casing
# ---------------- painted windows on the casing of the funnel hatch, lit from behind
SH_=[(3.15,9.78),(2.72,9.80),(2.42,9.95),(2.0,10.35),(1.5,10.72),(.93,10.95),(.4,11.05)]; shp=lambda c:[(c-3.15,4.87),(c+3.15,4.87)]+[(c+x,z) for x,z in SH_]+[(c,11.07)]+[(c-x,z) for x,z in SH_[::-1]]
WM=[(-.30,0),(-.30,.10),(-.25,.13),(-.07,.13),(-.03,.10),(0,.05),(0,-.26)]; circ=lambda c,z,r,n=40:[(c+r*math.cos(t),z+r*math.sin(t)) for t in np.arange(n)*2*pi/n]
def winframe(F,P): ring('mahm',F,P,WM); track('run',F,P[2:],[(.075,.134),(.245,.134)],row='r_blocks')
def shipwin(F,c,med): P=shp(c); glz(F,'ship',P,-.26,(c-3.2,c+3.2,4.80,11.10)); glz(F,med,circ(c,7.95,2.02),-.235,(c-2.1,c+2.1,5.85,10.05)); ring('dark',F,circ(c,7.95,2.08),[(-.05,-.25),(-.05,-.205),(.07,-.205),(.07,-.25)]); winframe(F,P); cons(F,c,.52,10.88,11.60,.14,.34); return P
def figwin(F,c,hw,name): k=hw/1.45; P=arch(c,4.87,hw,11.1-hw-4.87,16); glz(F,'figsur',P,-.26,(c-hw,c+hw,4.80,11.10)); art(F,name,c-1.03*k,c+1.03*k,5.33,9.38,-.24); frame('dark',F,c-1.03*k,c+1.03*k,5.33,9.38,[(-.05,-.255),(-.05,-.215),(.03,-.215),(.03,-.24)]); winframe(F,P); cons(F,c,.40,10.90,11.60,.14,.32); return P
def casing(F,a,b,wins,cols,sco,doors=(),pan=(),strips=(),zs=(),frs=()):
    """wins: (kind, middle, half width, picture); cols: columns; sco: panels with the arabesque and a bracket lamp; zs, frs: where slanted blocks and scrolls run between the arches"""
    gaps=[(q[0]-.3,q[1]+.3) for q in doors]; x=a; D=[]
    for p,q in gaps+[(b,b)]:
        if p-x>.8: n=max(1,round((p-x)/2.9)); w=(p-x)/n; D+=[(x+i*w+.2,x+(i+1)*w-.2,1.02,2.92) for i in range(n)]
        x=q
    wallr('mahl',F,a,b,0,4.87,D+list(doors)+[(q[0],q[1],3.9,5.) for q in pan],turn=True); [panl(F,*h,k=.7) for h in D]; [panl(F,*h) for h in pan]
    cells=sorted((c-h-.2,c+h+.2,k,c,h,n) for k,c,h,n in wins); x=a
    for p,q,k,c,h,n in cells+[(b,b,0,0,0,0)]:
        if p-x>.01: wallr('mahl',F,x,p,4.87,HC,[(d[0],d[1],0,d[3]) for d in doors]+list(pan),turn=True)
        if k: around('mahl',F,shipwin(F,c,n) if k=='ship' else figwin(F,c,h,n),p,q,4.87,HC,0.,sc=(4.,2.)); x=q
    for k,c,h,n in wins: w=h-.32 if k=='ship' else h-.10; art(F,'band_s' if k=='ship' else 'band_f',c-w,c+w,3.66,4.20,.02); frame('mahm',F,c-w,c+w,3.66,4.20,[(-.07,0),(-.07,.05),(-.02,.06),(.0,.02)])
    for c in cols: hang('cascol',F,c,0.)
    for c in sco: art(F,'arab',c-.725,c+.725,4.90,10.02); art(F,'band_p',c-.62,c+.62,3.66,4.20,.02); sconce(F,c,6.98)
    for c in strips: [art(F,'firestrip',c-.18,c+.18,4.9+i*1.68,4.9+(i+1)*1.68-.06) for i in range(3)]
    for p,q in zs: lvl('mahm',F,p,q,[(10.05,0),(10.05,.10),(10.11,.12),(10.13,.055),(10.41,.055),(10.43,.12),(10.49,.12),(10.52,.05),(10.52,0)]); lvl('run',F,p,q,[(10.14,.062),(10.40,.062)],'r_blocks'); lvl('run',F,p,q,[(10.57,.014),(10.70,.014)],'r_rope')
    for p,q in frs: n=max(1,round((q-p)/.86)); w=(q-p)/n; [art(F,'pfrieze',p+i*w,p+(i+1)*w,10.76,11.42,flip=i>=n/2) for i in range(n)]
Fa=lambda u,v,d:(u,YC-d,v); LV=(22.55,25.05,-1,6.62)   # door to the lavatories, measured along the casing from its after corner
casing(Fa,-XC,XC,[('ship',0.,3.15,'med_aft'),('fig',-7.72,1.40,'f_dance'),('fig',7.72,1.40,'f_music')],[s*c for s in(-1,1) for c in(3.6,5.85,9.58)],(-4.725,4.725),strips=(-10.2,10.2),zs=((-10.35,-9.42),(-6.02,-2.72),(2.72,6.02),(9.42,10.35)),frs=((-10.35,-9.10),(-6.34,-1.95),(1.95,6.34),(9.10,10.35)))
for s in(1,-1):
    F=lambda u,v,d,s=s:(s*(XC+d),YC+u,v); n1,n2,md=('f_sculpt','f_lyre','med_port') if s<0 else ('f_arch','f_paint','med_stb')
    casing(F,0.,YF-YC,[('fig',2.83,1.40,n1),('ship',11.47,3.15,md),('fig',19.85,1.24,n2)],(.75,4.9,7.4,15.54,18.04,21.65),(6.15,16.79),doors=(LV,),pan=((25.95,29.15,3.92,9.4),),zs=((.05,1.12),(4.54,8.75),(14.19,18.27),(21.43,29.65)),frs=((.05,1.45),(4.22,9.52),(13.42,18.55),(21.12,29.65)))
mo(CASP,[(0,4.35),(.10,4.35),(.16,4.45),(.30,4.55),(.34,4.62),(.34,4.74),(.26,4.82),(.22,4.87),(0,4.875)])
def hl(m,prof,c,seg=12,reg=None,fl=0.,a0=-.35,a1=pi+.35,cut=(0,0,1,1)):   # front half of a turned thing that stands against a wall
    t=np.linspace(a0,a1,seg+1); pr=np.asarray(prof,float); l=np.r_[0,np.cumsum(np.hypot(*np.diff(pr,axis=0).T))]; q=uvr(reg,None,False,cut)[1] if reg else None
    grid(m,[[(c[0]+math.cos(a)*r*(1-fl*(i%2)),c[1]+math.sin(a)*r*(1-fl*(i%2)),c[2]+z) for r,z in pr] for i,a in enumerate(t)],[[(q[0]+(q[1]-q[0])*i/seg,q[2]+(q[3]-q[2])*k/l[-1]) if q else ((z+c[2])/4,a*.3) for (r,z),k in zip(pr,l)] for i,a in enumerate(t)])
@piece('cascol')
def _(lo):   # round column on a carved bracket: plain foot, carved band, fluted shaft, composite head
    g=6 if lo else 14; c=(0,.36,0); cons(L0,0,.56,3.45,4.35,.14,.62); box('mahm',-.42,.42,0,.76,4.35,4.87,skip='-y'); hl('mahm',[(.38,4.87),(.38,4.95),(.40,5.0),(.36,5.06),(.32,5.10),(.345,5.15),(.31,5.22),(.305,6.20),(.33,6.22)] if not lo else [(.38,4.87),(.33,5.1),(.305,6.2)],c,g); hl('carve',[(.315,6.22),(.315,6.62)],c,g,'collar',cut=(0,0,.6,1))
    hl('mahm',[(.33,6.62),(.33,6.68),(.30,6.70)],c,g); hl('mahm',[(.30,6.70),(.295,7.9),(.275,9.18)],c,6 if lo else 26,fl=0. if lo else .085); lo or hl('mahm',[(.28,9.16),(.315,9.19),(.315,9.23),(.27,9.26)],c,g); hl('carve',[(.275,9.25),(.285,9.52),(.34,9.76),(.42,9.93)] if not lo else [(.275,9.2),(.42,9.93)],c,g,'cap',cut=(0,0,.62,1)); box('mahm',-.43,.43,0,.80,9.93,10.05,skip='-y')
    if not lo:
        for s in(-1,1): tube('mahm',[(s*.30+s*.085*math.cos(t)*(1-t/9),.36+.30+.085*math.cos(t)*(1-t/9)*.7,9.82+.085*math.sin(t)*(1-t/9)) for t in np.linspace(0,7,12)],.030,5)
# ---------------- plain walls
def door_(F,a,b,h,to,leaf,turn=None,hinge='a'):
    jamb('mahm',F,a,b,0,h,0,-.42); track('mahm',F,[(b,0),(b,h),(a,h),(a,0)],[(0,-.02),(0,.09),(.07,.13),(.18,.09),(.24,.12),(.29,.12),(.29,0)]); slab('brass',F,a,b,-.02,.025,-.42,.02); lvl('mahm',F,a-.40,b+.40,[(h+.62,0),(h+.62,.12),(h+.70,.16),(h+.76,.28),(h+.84,.28),(h+.86,0)]); art(F,'nfrieze',a,b,h+.31,h+.31+(b-a)/9.3,.02); lvl('mahm',F,a-.29,b+.29,[(h+.29,.0),(h+.29,.10),(h+.31,.10),(h+.31,0)])
    portal(F,a,b,h,to); u=a if hinge=='a' else b; p=np.array(F(u,0,-.20)); t=np.array(F(b if u==a else a,0,-.20))-p; w=float(np.linalg.norm(t)); t/=w; n=np.subtract(F(0,0,1),F(0,0,0)); swing(leaf,float(p[0]),float(p[1]),0.,math.degrees(math.atan2(t[1],t[0])),w,1 if t[0]*n[1]-t[1]*n[0]>0 else -1)
def window(F,c,k):   # double casement of leaded glass with small lights over it. k: which pictures
    a,b=c-2.02,c+2.02; frame('mahm',F,a,b,3.62,8.62,[(-.13,0),(-.13,.08),(-.06,.12),(.02,.07),(.06,.05),(.06,-.12)]); rect('mahm',F,a+.05,b-.05,3.67,8.57,-.145)
    for s,(x0,x1) in zip((0,1),((c-1.90,c-.12),(c+.12,c+1.90))):
        for z0,z1,n in((3.78,7.28,'case%d'),(7.50,8.52,'top%d')): art(F,n%((k+s)%6),x0,x1,z0,z1,-.125); frame('mahm',F,x0,x1,z0,z1,[(-.07,-.14),(-.07,-.08),(-.02,-.07),(.015,-.12)])
    slab('mahm',F,c-.05,c+.05,3.7,8.55,-.145,-.05); slab('mahm',F,a+.02,b-.02,7.33,7.45,-.145,-.045); slab('mahm',F,a-.18,b+.18,3.42,3.52,0,.24)
WH=lambda c:(c-2.02,c+2.02,3.62,8.62)
def aedicule(F,c,z0,small=False):   # little shrine that frames a picture or a notice, as beside the revolving door on Olympic
    w,h=.75,2.25; slab('mahm',F,c-w-.42,c+w+.42,z0-.22,z0,0,.36); [cons(F,c+s*.72,.26,z0-.62,z0-.22,.08,.30) for s in(-1,1)]; art(F,'apron',c-.55,c+.55,z0-.62,z0-.24,.03)
    [(hl_(F,c+s*(w+.20),z0,z0+h+.05)) for s in(-1,1)]; slab('mahm',F,c-w-.40,c+w+.40,z0+h+.05,z0+h+.30,0,.26); frame('paper',F,c-w,c+w,z0+.05,z0+h,[(0,.0),(0,.10),(.10,.10),(.12,.04)]); art(F,'notice',c-w+.12,c+w-.12,z0+.17,z0+h-.12,.04)
    z=z0+h+.30
    for s in(-1,1): tube('mahm',[F(c+s*q,v,.14) for q,v in crom([(w+.36,z),(w+.30,z+.10),(.62,z+.18),(.34,z+.40),(.20,z+.62),(.10,z+.60),(.14,z+.48)],3)],.055,6)
    art(F,'c_shell',c-.26,c+.26,z+.02,z+.54,.10); poly('mahm',F,[(c-w-.3,z),(c+w+.3,z),(c+.62,z+.17),(c+.3,z+.42),(c,z+.5),(c-.3,z+.42),(c-.62,z+.17)],.06)
def hl_(F,c,z0,z1,r=.085): p,a=F(c,0,.18),None; tube('mahm',[F(c,z,.18) for z in(z0,z0+.06)],r*1.5,8); tube('mahm',[F(c,z0+.06,.18),F(c,z1-.22,.18)],[r,r*.86],8); tube('mahm',[F(c,z1-.22,.18),F(c,z1-.08,.18),F(c,z1,.18)],[r*.9,r*1.7,r*1.8],8)
for s in(1,-1):
    # forward wall with the door to the after stairs
    F=lambda q,v,d,s=s:(s*(XC+q),YF-d,v); q=XD[s]-XC; dr=(q-1.3,q+1.3,-1,6.9); wall(F,0,XS-XC,pan=((5.98,10.2,3.92,9.4),(11.55,15.8,3.92,9.4)),doors=(dr,)); door_(F,q-1.3,q+1.3,6.9,'afterstair','doorplate',hinge='b'); strip3(F,5.40); strip3(F,10.875); strip3(F,16.4); frz(F,6.1,10.1); frz(F,11.7,15.7); frz(F,q-1.2,q+1.2)
    sconce(F,8.09,6.6); aedicule(F,13.7,5.2) if s<0 else sconce(F,13.7,6.6); art(F,'c_cart',q-1.0,q+1.0,8.15,9.1,.03)
    # short lengths beside the bays
    for y0,y1,pn in((-267.43,YF,(.75,3.95)),(-294.6,-288.58,(.95,5.05)),(-300.83,-295.7,(.95,4.2)),(YA,-321.76,(.85,4.95))): F=lambda q,v,d,s=s,y0=y0:(s*(XS-d),y0+q,v); wall(F,0,y1-y0,pan=((*pn,3.92,9.4),)); sconce(F,sum(pn)/2,6.6); frz(F,pn[0]+.1,pn[1]-.1)
    # after wall
    F=lambda q,v,d,s=s:(s*(XC+q),YA+d,v)
    if s>0:   # window into the starboard verandah, in a frame of pilasters
        c=9.05; wall(F,0,XS-XC,pan=((1.08,4.15,3.92,9.4),(13.92,16.05,3.92,9.4)),holes=(WH(c),)); window(F,c,2); [strip3(F,u) for u in(.52,4.72,13.38,16.6)]; sconce(F,2.6,6.6); sconce(F,14.98,6.6); frz(F,1.2,4.0); frz(F,6.9,11.2); frz(F,14.0,16.0)
        for u in(c-2.58,c+2.58): slab('mahm',F,u-.29,u+.29,3.42,3.72,0,.20); flutes(F,u-.24,u+.24,3.72,8.75,4,.14,.03); [quad('mahm',[F(u+t*.24,a,0),F(u+t*.24,a,.14),F(u+t*.24,b,.14),F(u+t*.24,b,0)],[(0,0),(0,.1),(1,.1),(1,0)]) for t in(-1,1) for a,b in((3.72,8.75),)]; slab('mahm',F,u-.32,u+.32,8.75,8.95,0,.24)
        lvl('mahm',F,c-2.95,c+2.95,[(8.95,0),(8.95,.22),(9.08,.26),(9.14,.36),(9.22,.36),(9.24,0)]); A=[(c+2.85*math.cos(t),9.22+.50*math.sin(t)) for t in np.linspace(0,pi,17)]; poly('mahm',F,A,.10); track('mahm',F,A,[(-.05,.10),(-.05,.26),(.05,.32),(.10,.32),(.10,0)]); art(F,'c_shell',c-.24,c+.24,9.24,9.70,.12); art(F,'c_vase',c-1.7,c-.3,9.24,9.52,.115); art(F,'c_vase',c+.3,c+1.7,9.24,9.52,.115)
    else: wall(F,0,XS-XC,pan=((.45,1.95,3.92,9.4),(11.25,15.95,3.92,9.4)),gaps=((2.35,9.95),),holes=((2.4,9.9,-1,HC+1),)); strip3(F,10.6); strip3(F,16.6); aedicule(F,13.6,5.2); frz(F,11.4,15.8); frz(F,.3,2.1)
    # the block behind the fireplace: bar door to starboard, a panel to port
    F=lambda q,v,d,s=s:(s*(XC+d),YA+q,v); dr=((1.0,3.2,-1,6.62),) if s>0 else (); wall(F,0,4.6,doors=dr,pan=((.75,3.95,3.92,9.4),) if s<0 else ((1.25,2.95,7.85,9.4),)); frz(F,.9,3.7)
    if s>0: door_(F,1.0,3.2,6.62,'deckA','doorbar',hinge='b')
    F=lambda u,v,d,s=s:(s*(XC+d),YC+u,v); door_(F,LV[0],LV[1],6.62,'deckA','doorpan',hinge='b')
# ---------------- mirror dividers between the bays, a writing table on either side. Drawn from Rau's plate: strips in three parts, shaped frame with ears, flower drops and a garland over the mirror, lamp on the end
for s in(1,-1):
    for sg,y in((1,-294.6),(-1,-295.7)):
        F=lambda q,v,d,s=s,sg=sg,y=y:(s*(20+q),y+sg*d,v); c=3.8; P=[(c-1.30,4.05),(c+1.30,4.05)]+[(c+1.30*math.cos(t),8.10+1.05*math.sin(t)) for t in np.linspace(0,pi,19)]; D=[(.25+i*2.4,2.3+i*2.4,1.02,2.92) for i in range(3)]
        wallr('mahl',F,0,7.6,0,3.7,D,turn=True); [panl(F,*h,k=.7) for h in D]; around('mahl',F,P,c-1.6,c+1.6,3.7,9.4,0); wallr('mahl',F,0,7.6,3.7,HC,[(c-1.6,c+1.6,3.6,9.4)],turn=True); poly('mirror',F,P,-.10); ring('mahm',F,P,[(-.21,0),(-.21,.10),(-.14,.16),(-.05,.10),(0,.07),(.045,.03),(.045,-.10)])
        E=[(1.76,3.50),(1.76,8.18),(1.98,8.18),(1.98,8.74)]+[tuple(q) for q in crom([(1.70,8.84),(1.46,9.04),(1.27,9.34),(1.02,9.56),(.5,9.64),(0,9.66)],3)]; track('mahm',F,[(c+a,b) for a,b in E]+[(c-a,b) for a,b in E[-2::-1]],[(-.13,0),(-.13,.06),(-.05,.12),(.04,.08),(.08,0)])
        strip3(F,.50); strip3(F,7.10); [artv(F,'c_drop',u-.30,u+.30,5.30,9.62,.02) for u in(c-2.30,c+2.30)]; art(F,'c_swag',c-1.12,c+1.12,9.16,9.70,.15); art(F,'stubfr',c-2.42,c+2.42,10.32,11.12); [art(F,'anthem',u-.31,u+.31,10.35,11.09) for u in(.50,7.10)]; [lvl('mahm',F,0,7.6,[(z,0),(z+.02,.04),(z+.07,.04),(z+.09,0)]) for z in(10.14,11.17)]
    F=lambda u,v,d,s=s:(s*(20-d),-295.7+u,v); wallr('mahl',F,0,1.1,0,HC,[(.18,.92,1.02,2.92)],turn=True); panl(F,.18,.92,1.02,2.92,k=.6); strip3(F,.55); art(F,'anthem',.24,.86,10.35,11.09); sconce(F,.55,6.95,30)
# ---------------- bays: four double casements, a straight head with four lunettes across each opening
for s in(1,-1):
    for ib,B in enumerate((BA,BF)):
        for i in range(3):
            p,q=B[i],B[i+1]; L=math.hypot(q[0]-p[0],q[1]-p[1]); t=((q[0]-p[0])/L,(q[1]-p[1])/L); F=lambda u,v,d,p=p,t=t,s=s:(s*(p[0]+t[0]*u+t[1]*d),p[1]+t[1]*u-t[0]*d,v); C=[L/2-2.97,L/2+2.97] if i==1 else [L/2]
            wall(F,0,L,holes=[WH(c) for c in C],z1=8.95,dw=2.6); [window(F,c,(i*2+j+3*ib+(s<0))%6) for j,c in enumerate(C)]
            for u in((L/2,) if i==1 else ()): [art(F,'baystrip',u-.24,u+.24,z,z+1.72,.014) for z in(3.72,6.86)]; sconce(F,u,6.15,30)
            for u in((.52,L-.52) if i==1 else ()): [art(F,'baystrip',u-.22,u+.22,z,z+1.6,.014) for z in(3.72,5.36,7.0)]
        P=mir(B,s); mo(P,[(0,8.66),(.06,8.66),(.10,8.74),(.20,8.80),(.23,8.95)]); poly('ceil',lambda u,v,d:(u,v,8.95-d),P,0.,sc=(6.,6.))
        y0,y1=B[0][1],B[3][1]; L=y0-y1; F=lambda u,v,d,s=s,y1=y1:(s*(XS-d),y1+u,v); w=1.76; sp=4.86; R_=(w*w+1.05**2)/(2*1.05); a_=math.asin(w/R_); H=[]
        for j in range(4):
            c=L/2+(j-1.5)*sp; e0,e1=(0 if j==0 else c-sp/2),(L if j==3 else c+sp/2); G=[(c-w,9.55),(c+w,9.55)]+[(c+R_*math.sin(t),9.57+1.05-R_+R_*math.cos(t)) for t in np.linspace(a_,-a_,15)]; around('mahl',F,G,e0,e1,8.95,HC,0); glz(F,'lunette',G,-.14,(c-w,c+w,9.55,10.62)); ring('mahm',F,G,[(-.20,0),(-.20,.07),(-.13,.12),(-.05,.08),(0,.04),(0,-.14)])
            for k in(-1,1): art(F,'spandrel',*sorted((c+k*(sp/2-.12),c+k*(sp/2-.98))),9.95,10.78,.012,flip=k>0)
        lvl('mahm',F,0,L,[(8.95,0),(8.95,.10),(9.05,.14),(9.12,.24),(9.22,.24),(9.34,.12),(9.38,0)]); [lvl('mahm',F,0,L,[(z,0),(z+.02,.05),(z+.08,.05),(z+.1,0)]) for z in(11.10,)]
        r=.85; track('mahm',F,[(L,0),(L,8.95-r)]+[(L-r+r*math.cos(t),8.95-r+r*math.sin(t)) for t in np.linspace(.2,pi/2,7)]+[(r-r*math.sin(t),8.95-r+r*math.cos(t)) for t in np.linspace(0,pi/2-.2,7)]+[(0,8.95-r),(0,0)],[(-.24,.0),(-.24,.09),(-.16,.15),(-.06,.10),(.02,.14),(.09,.10),(.09,0)])
        for a in(0,1): X=lambda u:u if a==0 else L-u; poly('mahl',F,[(X(0),8.95),(X(0),8.95-r)]+[(X(r-r*math.cos(t)),8.95-r+r*math.sin(t)) for t in np.linspace(.12,pi/2,8)],0.)
        lamp(s*(XB-.15),(y0+y1)/2,6.4,150,(1.,.97,.90),9.,'AREA',h=3.6,to=(s*8,(y0+y1)/2,3.4))   # daylight through the leaded windows
# ---------------- pillars under the beams
def sq4(h): return [(lambda u,v,d,c=round(math.cos(k*pi/2)),n=round(math.sin(k*pi/2)):(c*u-n*(h+d),n*u+c*(h+d),v)) for k in range(4)]
sqp=lambda h:[(h,-h),(h,h),(-h,h),(-h,-h)]
@piece('standpillar')
def _(lo):
    for F in sq4(.66): wallr('mahm',F,-.66,.66,.3,3.1,[(-.42,.42,.72,2.78)],turn=True); panl(F,-.42,.42,.72,2.78,k=.7)
    M_=lambda pr:mo(sqp(.0001),pr,closed=True); M_([(.80,0),(.80,.30),(.74,.36),(.66,.42)]); M_([(.66,2.95),(.70,2.98),(.80,3.06),(.80,3.16),(.68,3.22),(.60,3.24),(.62,3.32),(.56,3.38),(.52,3.42),(.50,3.44)])
    for F in sq4(.50):
        rect('mahm',F,-.5,.5,3.44,9.2,0.,turn=True) if lo else flutes(F,-.5,.5,3.44,9.2,7,0.,.045,4)
        s,(a,b,g,e)=uvr('cap',None,False,(.28,0,.72,1)); grid(s,[[F(x*(.5+f),9.26+.86*q,f) for q,f in((0,.0),(.45,.05),(.8,.13),(1,.22))] for x in(-1,1)],[[(u,g+(e-g)*q) for q in(0,.45,.8,1)] for u in(a,b)])
    M_([(.40,9.2),(.55,9.2),(.55,9.27),(.50,9.29)]); M_([(.70,10.12),(.78,10.12),(.80,10.18),(.80,10.26),(.62,10.28)])
    for F in sq4(.62): rect('mahm',F,-.62,.62,10.28,11.1,0.,turn=True); art(F,'c_swag',-.58,.58,10.45,10.95,.012)
    M_([(.62,11.0),(.66,11.04),(.72,11.16),(.80,11.22),(.80,11.36)])
[put('standpillar',s*10.4,-308.) for s in(1,-1)]
# ---------------- fireplace wall
F0=lambda u,v,d:(u,-323.+d,v); F1=lambda u,v,d:(u,-321.4+d,v)
for s in(1,-1):
    F=lambda u,v,d,s=s:(s*u,-323.+d,v); c=7.40; P=arch(c,4.45,.81,2.34,14); D=[(5.35,7.25,1.02,2.92),(7.55,9.4,1.02,2.92)]; wallr('mahl',F,5.,XC,0,4.0,D,turn=True); [panl(F,*h,k=.7) for h in D]; around('mahl',F,P,6.0,8.8,4.0,9.4,0); wallr('mahl',F,5.,XC,4.0,HC,[(6.0,8.8,3.9,9.4)],turn=True)
    glz(F,'niche0' if s<0 else 'niche1',P,-.20,(c-.83,c+.83,3.96,7.62)); ring('mahm',F,P,[(-.18,0),(-.18,.07),(-.10,.12),(-.03,.07),(0,.03),(0,-.20)])
    [hl_(F,c+t*1.12,4.42,8.02,.11) for t in(-1,1)]; slab('mahm',F,c-1.42,c+1.42,4.18,4.42,0,.50); slab('mahm',F,c-1.32,c+1.32,4.08,4.18,0,.40); [cons(F,c+t*1.08,.30,3.50,4.08,.08,.38) for t in(-1,1)]; art(F,'apron',c-.85,c+.85,3.50,4.06,.03); slab('mahm',F,c-1.36,c+1.36,8.02,8.32,0,.30); slab('mahm',F,c-1.46,c+1.46,8.32,8.44,0,.40)
    for t in(-1,1): tube('mahm',[F(c+t*q,v,.18) for q,v in crom([(1.40,8.46),(1.30,8.58),(.95,8.68),(.58,8.96),(.36,9.24),(.18,9.26),(.14,9.12),(.26,9.06)],3)],.075,6)
    poly('mahm',F,[(c-1.3,8.44),(c+1.3,8.44),(c+.95,8.64),(c+.5,8.98),(c,9.05),(c-.5,8.98),(c-.95,8.64)],.10); art(F,'c_shell',c-.36,c+.36,8.46,9.18,.16)
    for u in(5.34,9.42): [art(F,'firestrip',u-.18,u+.18,3.66+i*1.84,3.66+(i+1)*1.84-.05) for i in range(3)]
    pilas(F,10.02,.72,0,10.05,.24); frz(F,5.45,9.55); G=lambda u,v,d,s=s:(s*(5.+d),-323.+u,v); wallr('mahl',G,0,1.6,0,HC,[(.3,1.3,1.02,2.92)],turn=True); panl(G,.3,1.3,1.02,2.92,k=.7)
    pilas(lambda u,v,d,s=s:(s*u,-321.4+d,v),4.62,.62,0,10.05,.20,4)
    art(F1,'frieze',*sorted((0,s*4.95)),10.33,10.99,.014,flip=s<0); artv(lambda u,v,d,s=s:(s*u,-321.4+d,v),'c_drop',3.63,4.15,5.05,8.95,.02); art(F1,'c_swag',*sorted((s*.05,s*3.4)),8.98,9.62,.03,flip=s<0)
wallr('mahl',F1,-5.,5.,0,HC,[(-2.85,2.85,-1,3.36)],turn=True); [lvl('mahm',F1,-4.95,4.95,[(z,0),(z+.02,.04),(z+.07,.04),(z+.09,0)]) for z in(10.22,11.02)]
PX,PZ=2.833,(5.62,8.20); rect('ply',F1,-PX,PX,*PZ,.12,uv=(1,0,0,1) if hand(F1)<0 else (0,1,0,1)); frame('gilt',F1,-PX,PX,*PZ,[(-.50,0),(-.50,.20),(-.42,.27),(-.34,.24),(-.24,.16),(-.12,.14),(-.08,.18),(-.03,.17),(0,.12)])
rect('marb',F1,-4.0,-2.85,0,3.75,.50,sc=(3.,3.)); rect('marb',F1,2.85,4.0,0,3.75,.50,sc=(3.,3.)); slab('marb',F1,-4.05,4.05,3.36,4.52,0,.56,sc=(3.,3.)); slab('marb',F1,-4.18,4.18,4.52,4.62,0,.72,sc=(3.,3.)); slab('marb',F1,-4.40,4.40,4.62,4.74,0,.98,sc=(3.,3.)); slab('marb',F1,-4.34,4.34,4.74,4.86,0,.92,sc=(3.,3.))
for s in(1,-1):
    F=lambda u,v,d,s=s:(s*u,-321.4+d,v); quad('marb',[F(4.0,0,0),F(4.0,0,.5),F(4.0,3.75,.5),F(4.0,3.75,0)],[(0,0),(.17,0),(.17,1.25),(0,1.25)]); quad('marb',[F(2.85,0,.5),F(2.85,0,-.2),F(2.85,3.36,-.2),F(2.85,3.36,.5)],[(0,0),(.23,0),(.23,1.1),(0,1.1)])
    cons(F,3.44,.62,1.9,3.36,.54,.80,m='marc'); slab('marb',F,2.98,3.90,.0,.42,.5,.66,sc=(3.,3.)); frame('marb',F,3.02,3.86,.55,1.80,[(0,.50),(0,.56),(.08,.56),(.10,.51)]); art(F,'swag',1.05,2.85,3.74,4.20,.565,m='marc')
art(F1,'cart',-.95,.95,3.50,4.42,.57,m='marc'); frame('marb',F1,-2.85,2.85,-.6,3.36,[(-.16,.50),(-.16,.58),(-.06,.60),(0,.54),(0,.44)])
# the grate: basket of bars, steel hood, lattice cheeks, two dogs; a coal fire
FB=lambda u,v,d:(u,-321.4+d,v); quad('iron',[FB(-1.7,0,-1.25),FB(1.7,0,-1.25),FB(1.7,3.4,-1.25),FB(-1.7,3.4,-1.25)],[(0,0)]*4); quad('dark',[FB(-2.85,3.36,.0),FB(2.85,3.36,.0),FB(1.7,3.36,-1.25),FB(-1.7,3.36,-1.25)],[(0,0)]*4); quad('iron',[FB(-2.85,.02,0),FB(2.85,.02,0),FB(1.7,.02,-1.25),FB(-1.7,.02,-1.25)],[(0,0)]*4)
for s in(1,-1):
    K=lambda a,z,d=0.,s=s:(s*(2.85-1.15*a)-s*d*.7,-321.4-1.25*a+d*.7,z); quad('iron',[K(0,0),K(1,0),K(1,3.36),K(0,3.36)],[(0,0)]*4)
    for i in range(-4,9): 
        for g in(1,-1):
            z0=i*.42; q=[(a,(z0+a*2.1) if g>0 else (3.36-z0-a*2.1)) for a in np.linspace(0,1,9)]; q=[p for p in q if 0<=p[1]<=3.36]; len(q)>1 and tube('brass',[K(q[0][0],q[0][1],.03),K(q[-1][0],q[-1][1],.03)],.016,4,cap=False)
    lathe('brass',[(.0,2.30),(.045,2.29),(.075,2.22),(.045,2.13),(.03,2.08),(.07,2.02),(.10,1.90),(.06,1.78),(.035,1.70),(.035,1.30),(.07,1.24),(.09,1.12),(.05,1.0),(.035,.92),(.04,.55),(.09,.48),(.10,.36),(.05,.28),(.14,.12),(.16,.03)],(s*1.72,-320.95,0),14); box('iron',s*1.72-.05,s*1.72+.05,-322.3,-320.95,.42,.52)
for z in np.linspace(.62,1.42,6): tube('iron',[FB(u,z,d) for u,d in((-1.28,-1.1),(-1.28,-.22),(-1.12,-.10),(1.12,-.10),(1.28,-.22),(1.28,-1.1))],.028,5)
for u in np.linspace(-1.2,1.2,9): tube('iron',[FB(u,.55,-.10),FB(u,1.55 if abs(u)<1.1 else 1.8,-.10)],.022,5)
[ball('brass',FB(u,1.86,-.12),.07) for u in(-1.2,1.2)]; box('iron',-1.28,1.28,-322.55,-321.5,.52,.58); HD=[(-1.5,3.36),(-1.5,2.2)]+[(1.5*math.cos(t),2.2+.62*math.sin(t)) for t in np.linspace(pi,0,13)][1:-1]+[(1.5,2.2),(1.5,3.36)]; add('steel',[FB(u,v,-.16) for u,v in HD],[tuple(range(len(HD)))],[[(0,0)]*len(HD)]); track('brass',FB,HD[1:-1],[(-.02,-.16),(-.02,-.11),(.05,-.11),(.05,-.16)]); track('brass',FB,[(-2.85,.02),(2.85,.02)],[(0,-.02),(0,.03),(.10,.03),(.10,-.02)])
qg=np.random.default_rng(3); rot3=lambda a,b:np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])@np.array([[1,0,0],[0,math.cos(b),-math.sin(b)],[0,math.sin(b),math.cos(b)]])
GR_=(1+5**.5)/2; IV=np.array([(-1,GR_,0),(1,GR_,0),(-1,-GR_,0),(1,-GR_,0),(0,-1,GR_),(0,1,GR_),(0,-1,-GR_),(0,1,-GR_),(GR_,0,-1),(GR_,0,1),(-GR_,0,-1),(-GR_,0,1)])/1.9; IF=[(0,11,5),(0,5,1),(0,1,7),(0,7,10),(0,10,11),(1,5,9),(5,11,4),(11,10,2),(10,7,6),(7,1,8),(3,9,4),(3,4,2),(3,2,6),(3,6,8),(3,8,9),(4,9,5),(2,4,11),(6,2,10),(8,6,7),(9,8,1)]
def lump(c,q,heat):   # one piece of coal: its picture is taken from the cool or the hot side of the ember sheet
    V=IV*qg.uniform(.70,1.2,(12,1)); V=V@rot3(qg.uniform(0,6),qg.uniform(0,3)).T; m,(a,b,g,e)=uvr('ember'); u0,v0=.13+.74*min(1,max(0,heat)),qg.uniform(.13,.87); U=[(a+(b-a)*(u0+.12*x),g+(e-g)*(v0+.12*(z+.4*y))) for x,y,z in V]; add(m,V*np.array((1.15,.9,.85))*q+np.array(c),IF,[[U[k] for k in f] for f in IF])
for i in range(130):
    x=qg.uniform(-1.13,1.13); d=qg.uniform(.20,1.0); h=(.72-.30*(abs(x)/1.13)**2)*qg.random()**.8; lump(FB(x,.63+h,-d),qg.uniform(.065,.125),1.05-1.15*h-.30*abs(x)+qg.uniform(-.22,.22))
for i in range(34): ball('fire',FB(qg.uniform(-1.0,1.0),.62+.34*qg.random(),-qg.uniform(.45,.95)),(.10,.09,.08),n=3,m=5)
rect('coal',lambda u,v,d:FB(u,.60,-v),-1.2,1.2,.15,1.1); lamp(0,-320.4,1.3,34,(1,.42,.14),.4)
KB=[(-4.05,-320.9),(-4.05,-320.0),(-3.85,-319.75),(3.85,-319.75),(4.05,-320.0),(4.05,-320.9)]; sweep('marb',[(x,y,0) for x,y in KB],[(.15,0),(.15,.16),(.10,.20),(-.10,.20),(-.15,.16),(-.15,0)]); rect('marb',FL,-4.0,4.0,-321.42,-319.8,.03,sc=(3.,3.))
# clock on the mantelpiece (one stands there in several views of Olympic)
FK=lambda u,v,d:(u,-320.95+d,v); slab('iron',FK,-.34,.34,4.86,4.96,-.16,.18); slab('iron',FK,-.28,.28,4.96,5.42,-.12,.13); A=arch(0,5.42,.28,.0,12)[2:]; poly('iron',FK,A,.13); grid('iron',[[FK(*p,d) for d in(.13,-.12)] for p in A],[[(0,0)]*2]*len(A)); glz(FK,'dial',circ(0,5.36,.19,20),.135,(-.19,.19,5.17,5.55)); ring('gilt',FK,circ(0,5.36,.205,20),[(-.01,.12),(-.01,.16),(.02,.16),(.02,.13)])
# ---------------- case of the revolving door to the port verandah, and its forward half
FD=lambda u,v,d:(RX+u,YA+d,v); D_=RP; ow,oh=2.6,8.05
for s in(1,-1):
    F=lambda u,v,d,s=s:(RX+s*u,YA+d,v); quad('mahl',[F(3.8,0,0),F(3.8,0,D_),F(3.8,HC,D_),F(3.8,HC,0)],[(0,0),(0,.95),(3.06,.95),(3.06,0)]); wallr('mahl',F,ow,3.8,0,oh,[(ow+.24,3.56,1.25,6.55)],d=D_,turn=True); G=lambda u,v,d,F=F:F(u,v,D_+d); panl(G,ow+.24,3.56,1.25,6.55,k=.7); artv(G,'vstrip',ow+.42,3.38,1.55,6.25,-.035); slab('mahm',G,ow-.02,3.95,0,.92,0,.16); slab('mahm',G,ow-.02,3.90,.92,1.02,0,.10); cons(G,3.20,.62,6.85,8.05,.10,.42); slab('mahm',G,ow+.10,3.72,8.05,8.22,0,.36)
    rect('mahl',G,0,3.8,oh,HC,0.,turn=False); art(G,'c_swag',.06,2.5,8.92,9.62,.02); quad('mahm',[F(ow,0,D_),F(ow,0,1.42),F(ow,oh,1.42),F(ow,oh,D_)],[(0,0),(0,.24),(2,.24),(2,0)]);
    t=np.linspace(.1476,.704,8); cy=lambda a,z,r=3.40,s=s:(RX+s*r*math.cos(a),RY+r*math.sin(a),z); uv_=lambda Z:[[(z/4,a*1.7) for z in Z] for a in t]; grid('mahm',[[cy(a,z) for z in(0,1.6,3.2)] for a in t],uv_((0,1.6,3.2))); grid('mahl',[[cy(a,z) for z in(3.2,5.2,7.32)] for a in t],uv_((3.2,5.2,7.32))); [tube('mahm',[cy(a,z,3.415) for a in t],r,6) for z,r in((.13,.085),(1.86,.050),(3.2,.060),(5.2,.040),(7.25,.070))]; [tube('mahm',[cy(a,z,3.41) for z in(0,3.6,7.3)],r,6,cap=False) for a,r in((.17,.050),(.43,.045),(.697,.075))]   # a quarter of the drum either side: radius 3.4 ft inside, after Rau's and the Library of Congress photograph of the café side
slab('mahm',lambda u,v,d:FD(u,v,1.42+d),-ow,ow,7.32,oh,-.06,0.); art(lambda u,v,d:FD(u,v,1.42+d),'nfrieze',-2.3,2.3,7.44,7.92,.02); A=[(3.46*math.cos(a),3.46*math.sin(a)) for a in np.linspace(math.asin(.5/3.46),math.asin(2.2/3.46),7)]+[(2.6,2.2),(2.6,1.92)]; A=A+[(-x,y) for x,y in A[::-1]]; add('mahm',[(RX+x,RY+y,7.32) for x,y in A],[tuple(range(18))],[[(y/3,x/3) for x,y in A]]); rect('mahm',FL,-ow+RX,ow+RX,YA+1.4,YA+D_,oh); rect('floor',FL,RX-3.8,RX+3.8,-327.85,YA+.02,.0,sc=T_)
G=lambda u,v,d:FD(u,v,D_+d); track('mahm',G,[(ow,0),(ow,oh),(-ow,oh),(-ow,0)],[(0,0),(0,.07),(.05,.10),(.12,.06),(.16,0)]); lvl('mahm',G,-3.8,3.8,[(8.42,0),(8.42,.06),(8.50,.10),(8.58,.10),(8.60,0)]); CP=[(RX+4.0,YA+1.0),(RX+3.8,YA+1.0),(RX+3.8,YA+D_),(RX-3.8,YA+D_),(RX-3.8,YA+1.0)]
mo([(RX+3.8,YA),(RX+3.8,YA+D_),(RX-3.8,YA+D_),(RX-3.8,YA)],[(0,9.78),(.07,9.80),(.10,9.92),(.24,10.02),(.36,10.10),(.36,10.24),(.30,10.32),(0,10.34)]); A=[(4.0*math.cos(t),10.34+1.06*math.sin(t)) for t in np.linspace(0,pi,25)]; poly('mahm',G,A,.05); track('mahm',G,A,[(-.24,.05),(-.24,.16),(-.12,.30),(.0,.36),(.07,.36),(.07,0)])
art(G,'c_cart',-1.25,1.25,10.38,11.20,.075); [art(G,'c_vase',*sorted((s*1.2,s*3.0)),10.36,10.92,.075,flip=s<0) for s in(1,-1)]; art(G,'c_shell',-.36,.36,10.62,11.34,.12)
def folded(ya,yb,post):   # the three wings of the revolving door, shut like a book and put away against the port side of the drum: neither photograph of the cafe shows a wing in the opening, and that side is the one neither camera sees (guess). ya to yb: the part that this room draws, the other room draws the rest
    W,Y1=3.20,-326.50
    for i,X in enumerate((RX-2.90,RX-2.72,RX-2.54)):
        def b(m,u0,u1,z0,z1,t,o=0.):
            a_,b_=max(ya,Y1-u1),min(yb,Y1-u0)
            if b_-a_>.004: box(m,X+o-t,X+o+t,a_,b_,z0,z1,grain='z' if z1-z0>u1-u0 else 'y')
        b('mahm',.04,.34,.06,7.24,.055); b('mahm',W-.30,W,.06,7.24,.055); [b('mahm',.34,W-.30,z0,z1,.055) for z0,z1 in((.06,.75),(2.75,3.12),(6.92,7.24))]; b('flame',.34,W-.30,.75,2.75,.025); [b('mahm',.34+(W-.64)*k/3-.022,.34+(W-.64)*k/3+.022,3.12,6.92,.030) for k in(1,2)]; [b('mahm',.34,W-.30,3.12+3.8*k/5-.022,3.12+3.8*k/5+.022,.030) for k in(1,2,3,4)]
        p,q=max(ya,Y1-W+.30),min(yb,Y1-.34); q>p and quad('pane',[(X,p,3.12),(X,q,3.12),(X,q,6.92),(X,p,6.92)],[(0,0)]*4)
        if i==2: b('brass',.10,W-.06,.14,.66,.004,.058); b('brass',.40,W-.36,3.53,3.58,.016,.115); [b('brass',u-.02,u+.02,3.52,3.59,.045,.07) for u in(.46,W-.42)]
    if post: tube('brass',[(RX-2.72,Y1+.06,.0),(RX-2.72,Y1+.06,7.30)],.060,10)
folded(-327.6,-326.3,True)   # Olympic's list of 1935 calls it a folding revolving door
portal(FD,-3.40,0.,7.30,'palmp',kind='open'); portal(FD,0.,3.40,7.30,'palmp',kind='open')
# ---------------- door leaves
def leaf(lo,w,h,glass):
    b=lambda m,x0,x1,z0,z1,t:box(m,x0,x1,-t,t,z0,z1,grain='z' if z1-z0>x1-x0 else 'x'); z=[(.03,.80),(2.55,2.95),(h-.45,h-.03)] if glass else [(.03,.70),(2.35,2.72),(4.6,4.85),(h-.42,h-.03)]; b('mahm',.02,.40,.03,h-.03,.065); b('mahm',w-.40,w-.02,.03,h-.03,.065); [b('mahm',.40,w-.40,*q,.065) for q in z]
    for i,(p,q) in enumerate(zip(z,z[1:])): g=glass and i==1; (quad('pane',[(.40,0,p[1]),(w-.40,0,p[1]),(w-.40,0,q[0]),(.40,0,q[0])],[(0,0)]*4) if g else b('flame',.40,w-.40,p[1],q[0],.03)); lo or [frame('mahm' if not g else 'brass',G_,.40,w-.40,p[1],q[0],[(0,.03),(0,.085),(.05,.09),(.10,.035)]) for G_ in(L0,lambda u,v,d:(u,-d,v))]
    for s in(-1,1): b('brass',w-.29,w-.13,2.95,3.75,.072) if s>0 else None; lo or (tube('brass',[(w-.21,s*.06,3.28),(w-.21,s*.17,3.28)],.022,6),ball('brass',(w-.21,s*.22,3.28),.075,n=5,m=8)); 
    lo or [lathe('brass',[(.03,-.14),(.03,.14)],(.02,0,z),6) for z in(.9,3.6,h-.9)]
piece('doorplate')(lambda lo:leaf(lo,2.6,6.9,True)); piece('doorpan')(lambda lo:leaf(lo,2.5,6.62,False)); piece('doorbar')(lambda lo:leaf(lo,2.2,6.62,False))
# ---------------- lamps
@piece('sconce')
def _(lo):   # three gilt candle branches on an oval board
    O=[(.27*math.cos(t),.55*math.sin(t)) for t in np.arange(8 if lo else 16)*2*pi/(8 if lo else 16)]; ring('mahm',L0,O,[(-.05,0),(-.05,.05),(0,.08),(.03,.06)] if not lo else [(-.05,0),(-.03,.07),(.03,.06)]); poly('flame',L0,O,.06,sc=(2.,2.)); g=3 if lo else 5
    tube('gilt',crom([(0,.10,-.50),(.03,.17,-.30),(-.03,.22,-.05),(.02,.22,.18),(0,.16,.40)],1 if lo else 4),.030,g); lathe('gilt',[(.0,.52),(.05,.46),(.03,.38)],(0,.16,0),g)
    for a in(-1,0,1):
        P=[(0,.20,-.22),(a*.20,.36,-.40),(a*.40,.44,-.26),(a*.45,.46,.0)] if a else [(0,.22,.0),(0,.42,-.16),(0,.60,-.04),(0,.62,.14)]; tube('gilt',crom(P,1 if lo else 3),.022,3 if lo else 4); x,y,z=P[-1]; lathe('gilt',[(0,z-.02),(.09,z+.01),(.10,z+.04),(.04,z+.05)],(x,y,0),5 if lo else 8); lathe('paper',[(.034,z+.05),(.034,z+.26),(0,z+.26)],(x,y,0),4 if lo else 6); ball('bulb',(x,y,z+.38),(.050,.050,.115),n=3 if lo else 5,m=4 if lo else 6)
    lo or [ball('gilt',c,r,n=4,m=6) for c,r in(((0,.20,-.30),(.09,.05,.12)),((.10,.22,-.14),(.10,.03,.04)),((-.10,.22,-.14),(.10,.03,.04)),((0,.14,.30),(.07,.04,.13)),((0,.12,-.52),(.05,.04,.09)))]
def elec(n,ringsl):   # ormolu electrolier, cut-glass globes like acorns hanging from its arms (Rau 1911; list of 1935)
    @piece(n)
    def _(lo):
        g=6 if lo else 12; k=1. if len(ringsl)>1 else .8 if ringsl[0][1]==5 else .62; lathe('gilt',[(.0,0),(.40*k,0),(.42*k,-.05),(.34*k,-.10),(.20*k,-.13),(.09,-.22),(.08,-.34),(.17*k,-.42),(.20*k,-.52),(.13*k,-.68),(.04,-.78),(.07,-.84),(0,-.90)] if not lo else [(.42*k,0),(.3*k,-.12),(.08,-.25),(.19*k,-.5),(0,-.88)],(0,0,0),g)
        for r,c,dz,ph in ringsl:
            for i in range(c):
                a=ph+2*pi*i/c; X=lambda q,z,o=0.,a=a:(math.cos(a)*q-math.sin(a)*o,math.sin(a)*q+math.cos(a)*o,z); tube('gilt',crom([X(.10,-.46),X(r*.42,-.34+dz*.3),X(r*.80,-.12+dz*.6),X(r*1.02,-.24+dz),X(r,-.40+dz)],1 if lo else 2),np.interp(np.linspace(0,1,5 if lo else 9),[0,.5,1],[.045,.030,.026]),3 if lo else 4); z=-.40+dz; q=X(r,0)
                lathe('gilt',[(.02,z+.03),(.09,z),(.135,z-.06),(.145,z-.12),(.125,z-.14)] if not lo else [(.03,z),(.14,z-.12)],q,4 if lo else 8); lathe('globe',[(.125,z-.13),(.165,z-.22),(.170,z-.32),(.140,z-.45),(.075,z-.55),(0,z-.60)] if not lo else [(.13,z-.13),(.17,z-.3),(0,z-.60)],q,4 if lo else 8)
                if not lo: ball('gilt',X(r*.62,-.16+dz*.45),(.10,.05,.035),n=3,m=6,rot=[[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); tube('gilt',[X(r*.70,-.16+dz*.5),X(r*.62,-.02+dz*.5,.05),X(r*.50,-.08+dz*.4,.08),X(r*.52,-.17+dz*.4,.05)],[.026,.024,.016,.006],4)
elec('lamp9',[(1.12,6,.0,.26),(.44,3,-.34,.6)]); elec('lamp5',[(.82,5,-.02,.3)]); elec('lamp3',[(.52,3,-.02,.5)]); LG=(1,.88,.70)
def light(n,x,y,a=0.): put(n,x,y,a,HC-.02); lamp(x,y,HC-1.75,dict(lamp9=520,lamp5=300,lamp3=175)[n],LG,.45 if n=='lamp9' else .3)
light('lamp9',0,YA_); light('lamp5',0,-296.6); [light('lamp3',*p) for p in((6.1,-302.6,20),(-6.3,-301.9,70),(6.9,-319.6,40),(-6.9,-319.6,10))]
for s in(1,-1):
    [light('lamp9',s*XE,y,s*8) for y in(YA_,YC_)]; [light('lamp5',s*x,y,12*s) for x,y in((15.6,YB_),(24.8,-324.),(24.8,-266.2))]; [light('lamp3',s*x,y,30*i) for i,(x,y) in enumerate(((14.35,-303.7),(25.15,-303.7),(14.35,-286.5),(25.15,-286.5),(14.0,-323.9 if s>0 else -322.7),(14.3,-266.2)))]
# ---------------- seats: embossed leather, brass nails along the lower edge
LS=1.0
def nails(P,z=0.): P=np.asarray([(p[0],p[1],p[2] if len(p)>2 else z) for p in P],float); l=spread(P); f=runuv('r_nail'); grid('nail',[[(x,y,q),(x,y,q+.085)] for x,y,q in P],[[(f[0](q),f[1](k)) for k in(0,1)] for q in l])
def leg(x,y,z,dx=0.,dy=0.,r=(.075,.045),shoe=True): tube('mahm',[(x,y,z),(x+dx,y+dy,.0)],r,4); shoe and tube('brass',[(x+dx*.86,y+dy*.86,.14),(x+dx*1.01,y+dy*1.01,0.)],[r[1]*1.22,r[1]*1.12],4)
def cap(g,out,lo):   # stuffed end of an arm: the outline drawn together in two steps, the middle standing out by so much
    g=np.asarray(g,float); c=g.mean(0); e=np.array((0,1.,0)); R=[(1.,0.),(.90,.75),(.62,1.),(0.,1.05)] if not lo else [(1.,0.),(0.,.8)]; Q=np.r_[g,g[:1]]; l=spread(Q); grid('leather',[[tuple(c+(p-c)*k+e*out*h) for k,h in R] for p in Q],[[((c[0]+(p[0]-c[0])*k)/LS,(c[2]+(p[2]-c[2])*k)/LS) for k,h in R] for p in Q])
def sqleg(x,y,z,dx=0.,dy=0.,r=(.098,.060),shoe=False): tube('mahm',[(x,y,z),(x+dx*.35,y+dy*.3,z*.45),(x+dx,y+dy,.0)],(r[0],(r[0]+r[1])/2,r[1]),4); shoe and tube('brass',[(x+dx*.9,y+dy*.9,.15),(x+dx,y+dy,0.)],[r[1]*1.25,r[1]*1.15],4)
def inset(P,q):   # the outline drawn in by q, corners mitred as ring() does it
    p=np.asarray(P,float); d=np.roll(p,-1,0)-p; d/=np.linalg.norm(d,axis=1,keepdims=True); N=np.c_[-d[:,1],d[:,0]]; m=np.roll(N,1,0)+N; m/=np.linalg.norm(m,axis=1,keepdims=True); m/=np.clip((m*N).sum(1),.3,1)[:,None]; return [tuple(x) for x in p+m*q]
def outn(L): T=np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; return N*np.sign((N*L).sum(1).mean())
def plate(m,P,x0,x1): n=len(P); [add(m,[(x,y,z) for y,z in P],[tuple(range(n))],[[(y/LS,z/LS) for y,z in P]]) for x in(x0,x1)]; Q=P+P[:1]; l=spread(Q); grid(m,[[(x,y,z) for x in(x0,x1)] for y,z in Q],[[(q/LS,x/LS) for x in(x0,x1)] for q in l])
@piece('chairtub')
def _(lo):   # the tub chair of the card tables: sloping back, four splayed legs
    a=1.10; n1,n2=(1,6) if lo else (3,16); L=[(-a,y) for y in np.linspace(.82,-.12,n1+1)[:-1]]+[(-a*math.cos(t),-.12-.92*math.sin(t)) for t in np.linspace(0,pi,n2+1)]+[(a,y) for y in np.linspace(-.12,.82,n1+1)[1:]]; L=np.array(L); N=outn(L); l=spread(L); H=[2.16+.76*smo((-y+.62)/1.45) for x,y in L]
    pr=lambda h:[(-.16,.92),(-.12,1.35),(-.02,h-.28),(.05,h-.11),(.05,h-.02),(-.01,h+.035),(-.09,h+.01),(-.13,h-.09),(-.14,h-.26),(-.21,1.78),(-.27,1.36)] if not lo else [(-.16,.92),(.04,h-.12),(-.02,h+.03),(-.12,h-.09),(-.27,1.36)]
    G=[[(p[0]+n[0]*o,p[1]+n[1]*o,z) for o,z in pr(h)] for p,n,h in zip(L,N,H)]; grid('leather',G,[[(q/LS,k/LS) for k in np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.array(g),axis=0),axis=1))]] for g,q in zip(G,l)]); [cap(g,.05,lo) for g in(G[0],G[-1])]
    nails(L-N*.152,.90); x=a-.17; rect('leather',L0,-x,x,.92,1.38,.80,sc=(LS,LS)); nails([(-x,.806),(x,.806)],.90); O=L-N*.24; O=[tuple(p) for p in O if p[1]<.70]; O=O[::2 if not lo else 1]; cushion('leather',O+[(O[-1][0],.70),(O[-1][0]-.12,.84),(-O[-1][0]+.12,.84),(-O[-1][0],.70)],1.10,1.47,crown=.10,S=(LS,LS),lo=lo,soft=.06)
    [sqleg(s*.84,.64,.95,s*.03,.05) for s in(-1,1)]; [sqleg(s*.60,-.74,.95,s*.15,-.22) for s in(-1,1)]
def soft_(m,P,x0,x1,r=.06,lo=False):   # upholstered panel standing in the y-z plane, its edge rounded over. P anticlockwise with y to the right
    P=[tuple(p) for p in P]; g=1 if x1>x0 else -1; W=abs(x1-x0); pr=[(r,0.),(r*.3,r*.3),(0.,r),(0.,W-r),(r*.3,W-r*.3),(r,W)] if not lo else [(r*.6,0.),(0.,W/2),(r*.6,W)]; Rg=[inset(P,q) for q,_ in pr]; l=spread(P+P[:1]); w=np.r_[0,np.cumsum([math.hypot(b[0]-a[0],b[1]-a[1]) for a,b in zip(pr,pr[1:])])]
    grid(m,[[(x0+g*t,y,z) for y,z in R_+R_[:1]] for R_,(q,t) in zip(Rg,pr)],[[(q/LS,k/LS) for q in l] for k in w]); [add(m,[(x,y,z) for y,z in R_],[tuple(range(len(P)))],[[(y/LS,z/LS) for y,z in R_]]) for x,R_ in((x0,Rg[0]),(x1,Rg[-1]))]
def shell(B,X,dn=lambda x,z:z):   # back of a seat: one section carried across, closed at both sides
    l=spread(B); G=[[(x,y,dn(x,z)) for y,z in B] for x in X]; grid('leather',G,[[(x/LS,q/LS) for q in l] for x in X]); [add('leather',g,[tuple(range(len(g)))],[[(p[1]/LS,p[2]/LS) for p in g]]) for g in(G[0],G[-1])]
def roll(xc,y0,y1,z0,z1,r,lo,out=.04):   # round top of an arm, from the back to the front, with a stuffed end
    t=np.linspace(-.9,pi+.9,5 if lo else 10); l=t*r; Y=[y0,y1] if lo else [y0,(y0+y1)/2,y1]; f=lambda y:z0+(z1-z0)*(y-y0)/(y1-y0); G=[[(xc+r*math.cos(a),y,f(y)+r*math.sin(a)) for a in t] for y in Y]; grid('leather',G,[[(y/LS,q/LS) for q in l] for y in Y]); cap(G[-1],out,lo)
def seat_(lo,x,y0,y1,z0,z1,crown=.11): cushion('leather',rbox(-x,x,y0,y1,.10,2 if lo else 3,0.,1 if lo else 3),z0,z1,crown=crown,S=(LS,LS),lo=lo,soft=.07,pipe='hidep',pr=.014,pseg=3)
def shellr(B,a,n,r=.05):   # the same with both ends rounded over
    R=[(-a,r),(-a+.3*r,.3*r),(-a+r,0.)]+[(x,0.) for x in np.linspace(-a+r,a-r,n)[1:-1]]+[(a-r,0.),(a-.3*r,.3*r),(a,r)]; l=spread(B); G=[[(x,y,z) for y,z in(inset(B,q) if q else B)] for x,q in R]; grid('leather',G,[[(x/LS,q/LS) for q in l] for x,_ in R]); [add('leather',g,[tuple(range(len(g)))],[[(p[1]/LS,p[2]/LS) for p in g]]) for g in(G[0],G[-1])]
@piece('settle')
def _(lo):   # winged settee, 6 ft: measured in Rau's plate (wings 1 3/4 ft deep, back 3.8 ft high)
    a,y0,y1,zs=2.95,-1.35,1.35,.45; k=1 if lo else 3; C=crom([(1.30,1.95),(1.36,2.2),(1.50,2.45),(1.68,2.74),(1.74,3.06),(1.62,3.42),(1.30,3.70),(.90,3.79),(.45,3.765),(-.012,3.812)],k); W=[(.105,zs),(1.30,zs)]+[tuple(p) for p in C]
    B_=[(y0+.80,1.25),(y0+.60,2.2),(y0+.44,3.56),(y0+.38,3.72),(y0+.26,3.80),(y0+.06,3.80),(y0,3.74),(y0+.12,zs)]; shellr(B_,a-.012,5,.07) if not lo else shell([(y0+.80,1.25),(y0+.42,3.68),(y0+.02,3.80),(y0+.12,zs)],np.linspace(-a+.06,a-.06,2))
    for s in(-1,1): soft_('leather',[(y0+y,z) for y,z in W],s*(a-.24),s*a,.08,lo); x=s*(a-.19); roll(x,y0+1.2,y1-.05,1.83,1.80,.17,lo); [grid('leather',[[(x+s*o,y,z) for z in(zs,1.74)] for y in(y0+1.2,y1-.06)],[[(y/LS,z/LS) for z in(zs,1.74)] for y in(y0+1.2,y1-.06)]) for o in(-.13,.13)]; quad('leather',[(x-.13,y1-.06,zs),(x+.13,y1-.06,zs),(x+.13,y1-.06,1.74),(x-.13,y1-.06,1.74)],[(0,zs/LS),(.27,zs/LS),(.27,1.74/LS),(0,1.74/LS)]); nails([(s*(a+.004),y0+.16),(s*(a+.004),y0+1.28)],zs+.01); nails([(x+s*.134,y0+1.3),(x+s*.134,y1-.055),(x-s*.13,y1-.055)],zs+.01)
    x=a-.32; rect('leather',L0,-x,x,zs,1.12,y1-.14,sc=(LS,LS)); nails([(-x,y1-.134),(x,y1-.134)],zs+.01); nails([(-a+.06,y0+.112),(a-.06,y0+.112)],zs+.01); seat_(lo,a-.33,y0+.64,y1-.02,1.04,1.46,.10)
    [(sqleg(x_,y1-.22,zs+.03,0,.02,shoe=True),sqleg(x_,y0+.30,zs+.03,0,-.10)) for x_ in(-a+.20,0.,a-.20)]
@piece('chairscroll')
def _(lo):   # library chair, its back rolled over: measured in Rau's plate (2.2 ft wide, back 3 ft, arms 1.9 ft)
    a,y0,y1=1.20,-1.10,1.28; k=1 if lo else 3; B=[(y0+.78,1.2),(y0+.58,1.9),(y0+.38,2.5),(y0+.28,2.78),(y0+.18,2.94),(y0+.02,3.02),(y0-.14,2.99),(y0-.24,2.87),(y0-.22,2.72),(y0-.10,2.62),(y0+.03,2.50),(y0+.13,1.9),(y0+.12,.36)] if not lo else [(y0+.78,1.2),(y0+.28,2.78),(y0,3.02),(y0-.23,2.80),(y0+.03,2.50),(y0+.12,.36)]; shell(B,np.linspace(-a+.02,a-.02,2 if lo else 3))
    S=[(y0+.16,.36),(y1-.52,.42),(y1-.02,.54),(y1,.84)]+[tuple(p) for p in crom([(y1-.02,1.0),(y1-.13,1.20),(y1-.29,1.42),(y1-.34,1.62),(y1-.34,1.76)],k)]+[(y0+.42,1.86)]
    for s in(-1,1): soft_('leather',S,s*(a-.20),s*(a-.03),.05,lo); roll(s*(a-.12),y0+.40,y1-.27,1.84,1.75,.155,lo); nails([(s*(a-.024),y0+.18,.37),(s*(a-.024),y1-.52,.43),(s*(a-.024),y1-.04,.55)]); sqleg(s*(a-.16),y1-.16,.58,s*.02,.03,shoe=True); sqleg(s*(a-.16),y0+.28,.42,s*.03,-.12)
    x=a-.19; grid('leather',[[(q,y1-.03+.08*math.cos(q/x*pi/2)*(z<1),z) for z in(.54,1.16)] for q in np.linspace(-x,x,3 if lo else 7)],[[(q/LS,z/LS) for z in(.54,1.16)] for q in np.linspace(-x,x,3 if lo else 7)]); nails([(q,y1-.024+.08*math.cos(q/x*pi/2)) for q in np.linspace(-x,x,3 if lo else 7)],.55); nails([(-a+.05,y0+.112),(a-.05,y0+.112)],.37); seat_(lo,a-.23,y0+.62,y1+.02,1.06,1.48,.13)
@piece('chairhigh')
def _(lo):   # high square back, low padded arms, carved legs in front, a row of nails over the mahogany rail
    a,y0,y1=1.04,-1.0,.98; dn=lambda x,z:z-(.14*smo((abs(x)-.60)/.40)-.03)*(z>2.9); shell([(y0+.60,1.25),(y0+.40,2.1),(y0+.20,3.06),(y0+.14,3.22),(y0+.02,3.28),(y0-.10,3.22),(y0-.12,3.04),(y0+.04,2.0),(y0+.10,.95)] if not lo else [(y0+.60,1.25),(y0+.18,3.10),(y0+.02,3.28),(y0-.12,3.06),(y0+.10,.95)],np.linspace(-a+.06,a-.06,3 if lo else 9),dn)
    A=[(y0+.12,.95),(y1-.03,.95),(y1-.03,1.7)]+[tuple(p) for p in crom([(y1-.02,2.08),(y1-.05,2.27),(y1-.22,2.36),(y1-.7,2.31),(y0+.75,2.34),(y0+.26,2.50)],1 if lo else 3)]
    for s in(-1,1):
        soft_('leather',A,s*(a-.21),s*(a-.01),.07,lo); nails([(s*(a-.004),y0+.14),(s*(a-.004),y1-.05)],.96); q=np.interp(np.linspace(0,1,4 if lo else 10),[0,.22,.72,.9,1],[.115,.125,.052,.062,.085]); tube('mahm',crom([(s*(a-.13),y1-.13,.90),(s*(a-.09),y1-.03,.68),(s*(a-.13),y1-.10,.32),(s*(a-.08),y1+.0,.05)],1 if lo else 3),q,4 if lo else 7); lo or ball('carve',(s*(a-.10),y1-.015,.70),(.105,.075,.13),n=5,m=7); sqleg(s*(a-.15),y0+.24,.86,s*.03,-.16)
    box('mahm',-a+.02,a-.02,y0+.14,y1-.03,.83,.965); x=a-.21; rect('leather',L0,-x,x,.96,1.24,y1-.05,sc=(LS,LS)); nails([(-a+.04,y1-.022),(a-.04,y1-.022)],.965); nails([(-a+.08,y0+.09),(a-.08,y0+.09)],.96); seat_(lo,a-.22,y0+.46,y1-.0,1.16,1.50,.12)
@piece('chairlow')
def _(lo):   # low chair with round arms, at the right edge of Rau's plate
    a,y0,y1,zs=1.25,-1.15,1.2,.42; shell([(y0+.72,1.2),(y0+.50,2.0),(y0+.40,2.38),(y0+.26,2.52),(y0+.08,2.52),(y0-.06,2.40),(y0-.05,2.2),(y0+.12,zs)] if not lo else [(y0+.72,1.2),(y0+.40,2.40),(y0,2.52),(y0+.12,zs)],np.linspace(-a+.10,a-.10,2 if lo else 5),lambda x,z:z-.16*smo((abs(x)-.7)/.45)*(z>1.9))
    for s in(-1,1): x=s*(a-.19); soft_('leather',[(y0+.14,zs),(y1-.05,zs),(y1-.05,1.66),(y0+.20,1.66)],s*(a-.31),s*(a-.07),.05,lo); roll(x,y0+.10,y1-.02,1.72,1.70,.19,lo,.05); nails([(s*(a-.064),y0+.16),(s*(a-.064),y1-.07)],zs+.01); sqleg(s*(a-.22),y1-.20,zs+.03,0,.02,shoe=True); sqleg(s*(a-.22),y0+.30,zs+.03,0,-.08)
    x=a-.31; rect('leather',L0,-x,x,zs,1.12,y1-.12,sc=(LS,LS)); nails([(-a+.1,y1-.044),(-x,y1-.044)],zs+.01); nails([(x,y1-.044),(a-.1,y1-.044)],zs+.01); nails([(-x,y1-.114),(x,y1-.114)],zs+.01); nails([(-a+.1,y0+.112),(a-.1,y0+.112)],zs+.01); seat_(lo,a-.36,y0+.58,y1-.0,1.04,1.46,.12)
@piece('swivel')
def _(lo):   # desk chair that turns, leather seat, bowed back of turned spindles (Rau 1911)
    g=5 if lo else 10; cushion('leather',[(.82*math.cos(t),.80*math.sin(t)) for t in np.arange(8 if lo else 18)*2*pi/(8 if lo else 18)],1.36,1.62,crown=.07,S=(LS,LS),lo=lo,soft=.05); lathe('mahm',[(.0,1.26),(.84,1.28),(.86,1.36),(.80,1.38)],(0,0,0),8 if lo else 14); T=np.linspace(pi*.98,2*pi+.06,6 if lo else 12); R_=[(.92*math.cos(t),.88*math.sin(t)+.02,2.42+.28*smo((-math.sin(t)-.35)/.5)) for t in T]; tube('mahm',R_,.060,4 if lo else 6); lathe('brass',[(.055,.52),(.055,1.27)],(0,0,0),6); lathe('mahm',[(0,.66),(.13,.62),(.16,.46),(.10,.34),(0,.34)],(0,0,0),g)
    for x,y,z in R_[::1 if lo else 1]: tube('mahm',[(x*.86,y*.86,1.36),(x*.95,y*.95,1.9),(x,y,z)] if not lo else [(x*.86,y*.86,1.36),(x,y,z)],[.024,.036,.022] if not lo else .024,3 if lo else 4,cap=False)
    for t in np.arange(4)*pi/2+pi/4: tube('mahm',crom([(math.cos(t)*q,math.sin(t)*q,z) for q,z in((.08,.52),(.40,.44),(.68,.20),(.86,.07))],1 if lo else 3),np.interp(np.linspace(0,1,4 if lo else 10),[0,1],[.085,.05]),4 if lo else 6); lo or ball('mahm',(math.cos(t)*.88,math.sin(t)*.88,.075),.075,n=4,m=6)
# ---------------- tables: raised moulded rims, so that nothing slides off in a seaway
def foot(lo,rad=.95,h=2.05,c=(0,0),four=4,ph=pi/4):   # reeded pillar on four carved claw legs
    g=6 if lo else 10; lathe('mahm',[(.30,h),(.20,h-.06),(.13,h-.16),(.16,h-.24),(.115,h-.34),(.105,1.22),(.17,1.14),(.20,1.0),(.12,.88),(.19,.80),(.21,.62),(.12,.50),(0,.46)] if not lo else [(.30,h),(.12,h-.3),(.11,1.2),(.2,.95),(.2,.6),(0,.46)],(*c,0),g)
    for t in np.arange(four)*2*pi/four+ph:
        P=crom([(c[0]+math.cos(t)*q*rad,c[1]+math.sin(t)*q*rad,z) for q,z in((.12,.74),(.42,.78),(.70,.52),(.82,.20),(.98,.08))],1 if lo else 3); tube('mahm',P,np.interp(np.linspace(0,1,len(P)),[0,.3,.8,1],[.095,.125,.070,.075]),4 if lo else 7); lo or ball('mahm',(c[0]+math.cos(t)*rad,c[1]+math.sin(t)*rad,.075),(.115,.115,.080),n=4,m=7)
def tabtop(lo,O,z=2.42,inlay=True):   # O: outline, anticlockwise
    O=[tuple(p) for p in O]; f=lambda u,v,d:(u,v,z+d); n=len(O); prof=[(.42,-.17),(.08,-.12),(.0,-.10),(-.02,-.05),(0,0),(.04,.035),(.09,.03),(.125,-.03)] if not lo else [(.4,-.15),(0,-.10),(0,0),(.05,.035),(.125,-.03)]; c=np.mean(O,axis=0); ring('mahm',f,O,prof); w=.30 if inlay else .125
    J=inset(O,w)
    if n==8:   # canted corners outside, square corners inside
        X=max(p[0] for p in O)-w; Y=max(p[1] for p in O)-w; J=[(X if p[0]-c[0]>0 else 2*c[0]-X,Y if p[1]-c[1]>0 else 2*c[1]-Y) for p in O]; K_=inset(O,.125)
        for i in range(8 if inlay else 0): q=[K_[i],K_[(i+1)%8],J[(i+1)%8],J[i]]; q=q[:3] if J[i]==J[(i+1)%8] else q; add('flame',[(*p,z-.03) for p in q],[tuple(range(len(q)))],[[(p[0]/2,p[1]/2) for p in q]])
        J=J[::2] if inlay else inset(O,w)
        if not lo and inlay:
            s,(a,b,g,e)=uvr('egg')
            for i in range(0,8,2): p,q=O[(i+1)%8],O[(i+2)%8]; L=math.hypot(q[0]-p[0],q[1]-p[1]); d=((q[0]-p[0])/L,(q[1]-p[1])/L); m_=(d[1]*.012,-d[0]*.012); quad('carve',[(p[0]+m_[0],p[1]+m_[1],z-.095),(q[0]+m_[0],q[1]+m_[1],z-.095),(q[0]+m_[0],q[1]+m_[1],z-.012),(p[0]+m_[0],p[1]+m_[1],z-.012)],[(a,g),(a+(b-a)*min(1,L/1.99),g),(a+(b-a)*min(1,L/1.99),e),(a,e)])
    elif inlay: ring('flame',f,O,[(.125,-.03),(w,-.03)])
    add('ttop',[(*p,z-.03) for p in J],[tuple(range(len(J)))],[[(p[0]/3,p[1]/3) for p in J]])
oct_=lambda x,y,q=.13:[(x-q,-y),(x,-y+q),(x,y-q),(x-q,y),(-x+q,y),(-x,y-q),(-x,-y+q),(-x+q,-y)]
def tray(x,y,a,z=2.08):   # clover-shaped tray for three glasses, turning out from under a corner (Rau's plate)
    O=[]; [O.extend([(x+math.cos(a+k*2*pi/3)*.135+.125*math.cos(a+k*2*pi/3+t),y+math.sin(a+k*2*pi/3)*.135+.125*math.sin(a+k*2*pi/3+t)) for t in np.linspace(-1.75,1.75,6)]) for k in range(3)]; n=len(O); [add('mahm',[(*p,q) for p in O],[tuple(range(n))],[[(p[0]/3,p[1]/3) for p in O]]) for q in(z,z-.05)]; grid('mahm',[[(*p,q) for q in(z-.05,z)] for p in O+O[:1]],[[(i/20,0),(i/20,.05)] for i in range(n+1)])
@piece('tablecard')
def _(lo):   # card table: swing-out rings for the glasses under the corners
    tabtop(lo,oct_(1.27,1.27)); [quad('mahm',[(a*.98,b*.98,2.26),(c*.98,d*.98,2.26),(c*.96,d*.96,2.06),(a*.96,b*.96,2.06)],[(0,0),(.5,0),(.5,.1),(0,.1)]) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]; foot(lo,.95)
    lo or [tray(s*1.02,q*1.02,math.atan2(q,s)) for s in(-1,1) for q in(-1,1)]
@piece('tableround')
def _(lo): n=12 if lo else 32; tabtop(lo,[(1.35*math.cos(t),1.35*math.sin(t)) for t in np.arange(n)*2*pi/n]); foot(lo,1.02)
@piece('tablelong')
def _(lo): tabtop(lo,oct_(2.05,.85)); [foot(lo,.72,c=(s*1.15,0)) for s in(-1,1)]; lo or tube('mahm',[(-1.0,0,.72),(1.0,0,.72)],.05,6)
@piece('tableside')
def _(lo): tabtop(lo,oct_(1.18,.78)); foot(lo,.80)
@piece('tableob')
def _(lo):   # oblong table before a settee (Rau's plate: about 1.8 x 3.3 ft)
    tabtop(lo,oct_(1.65,.92)); [quad('mahm',[(a*1.36,b*.63,2.26),(c*1.36,d*.63,2.26),(c*1.34,d*.61,2.06),(a*1.34,b*.61,2.06)],[(0,0),(.6,0),(.6,.1),(0,.1)]) for a,b,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]; foot(lo,.92); lo or [tray(s*1.40,q*.67,math.atan2(q,s)) for s in(-1,1) for q in(-1,1)]
@piece('tablewrite')
def _(lo):   # two square writing tables side by side at a mirror; box for paper and envelopes, lamp with a fringed shade
    for s in(-1,1):
        f=[(p[0]+s*.80,p[1]) for p in oct_(.78,.88,.08)]; tabtop(lo,f,2.46); [box('mahm',*sorted((s*.80+a*.70,s*.80+a*.64)),-.78,.78,2.05,2.33) for a in(-1,1)]; box('mahm',s*.80-.70,s*.80+.70,.74,.80,2.05,2.33); box('mahm',s*.80-.70,s*.80+.70,-.80,-.74,2.05,2.33); lo or [ball('brass',(s*.80+a*.3,.83,2.19),.035,n=3,m=6) for a in(-1,1)]
        for a in(-1,1):
            for b in(-1,1): tube('mahm',crom([(s*.80+a*.64,b*.72,2.10),(s*.80+a*.70,b*.78,1.7),(s*.80+a*.60,b*.68,.8),(s*.80+a*.70,b*.80,.03)],1 if lo else 3),np.interp(np.linspace(0,1,4 if lo else 10),[0,.3,.8,1],[.10,.095,.045,.065]),4 if lo else 6)
        box('blot',s*.80-.56,s*.80+.56,-.02,.72,2.435,2.452); box('paper',s*.80-.44,s*.80+.36,.06,.62,2.452,2.458)
    box('mahm',-.40,.40,-.80,-.40,2.43,3.22); add('mahm',[(x,y,z) for y in(-.80,-.40) for x,z in((-.40,3.22),(.40,3.22),(.0,3.42))],[(0,1,2),(3,4,5),(0,1,4,3),(1,2,5,4),(2,0,3,5)],[[(0,0),(.2,0),(.1,.1)]]*2+[[(0,0),(.2,0),(.2,.1),(0,.1)]]*3); lo or (frame('flame',lambda u,v,d:(u,-.40+d,v),-.30,.30,2.55,3.14,[(0,0),(0,.012),(.03,.012),(.03,0)]),[box('paper',-.33,.33,-.34-.05*i,-.33-.05*i,2.46,2.86) for i in range(0)])
    lathe('brass',[(.0,3.40),(.13,3.41),(.10,3.47),(.045,3.52),(.035,3.75),(.06,3.82),(.03,3.90),(.03,4.36),(.05,4.40),(.02,4.50)] if not lo else [(.12,3.41),(.03,3.6),(.03,4.5)],(0,-.60,0),5 if lo else 10); lo or [tube('brass',crom([(s*.02,-.60,3.80),(s*.20,-.60,3.74),(s*.33,-.60,3.92),(s*.30,-.60,4.18),(s*.12,-.60,4.36)],3),.018,4) for s in(-1,1)]; lathe('shade',[(.25,4.97),(.53,4.57)],(0,-.60,0),8 if lo else 18); n=10 if lo else 80; t=np.arange(n+1)*2*pi/n; w=lambda i:0. if lo else (.007 if i%2 else -.007)
    for nm,pr in(('shade',[(.27,4.99),(.55,4.56)]),('fringe',[(.553,4.575),(.553,4.39)])): m,(a,b,g,e)=uvr(nm); grid(m,[[((q+w(i))*math.cos(x),-.60+(q+w(i))*math.sin(x),z) for q,z in pr] for i,x in enumerate(t)],[[(a+(b-a)*i/n,y) for y in(e,g)] for i in range(n+1)])
@piece('desk')
def _(lo):   # the long desk in the after port corner: White Star's plan shows its outline only
    tabtop(lo,oct_(1.90,1.12,.10),2.48); box('mahm',-1.78,1.78,-1.0,1.0,1.98,2.34,skip='+z'); [box('mahm',*sorted((s*1.78,s*.95)),-1.0,1.0,.30,1.98,skip='+z') for s in(-1,1)]
    for s in(-1,1): [frame('mahm',lambda u,v,d:(u,1.0+d,v),*sorted((s*1.70,s*1.02)),z,z+.46,[(0,0),(0,.03),(.05,.035),(.07,.0)]) for z in((.42,.94,1.46) if not lo else (.42,))]; lo or [ball('brass',(s*1.36,1.05,z+.23),.035,n=3,m=6) for z in(.42,.94,1.46)]
    box('mahm',-1.2,1.2,-1.0,-.62,2.45,3.15); lo or [art(lambda u,v,d:(u,-.62+d,v),'labels',-1.1+i*.75,-.45+i*.75,2.55,3.02,.01,cut=(i/3,0,(i+1)/3,1)) for i in range(3)]; box('blot',-.7,.7,-.35,.85,2.455,2.47); box('paper',-.5,.35,-.1,.7,2.47,2.476)
@piece('trolley')
def _(lo):   # stand of three shelves with square fluted posts and pierced brass rails, beside the casing in both plates
    def rail(p,q,L,z):   # pierced brass rail: ovals side by side between two thin bars
        d=((q[0]-p[0])/L,(q[1]-p[1])/L); X=lambda u,v:(p[0]+d[0]*u,p[1]+d[1]*u,z+v); [tube('brass',[X(0,v),X(L,v)],.010,3,cap=False) for v in(.012,.128)]; n=max(1,round(L/.15)); w=L/n
        for i in range(0 if lo else n): t=[k*pi/4 for k in range(8)]; add('brasst',[X((i+.5)*w+a*w*.5*math.cos(k),.07+b*.058*math.sin(k)) for a,b in((1,1),(.70,.62)) for k in t],[(k,(k+1)%8,8+(k+1)%8,8+k) for k in range(8)],[[(0,0)]*4]*8)
    def shelf(x,y,z0,z1,q=.12):
        O=oct_(x,y,q); [add('mahm',[(*p,z) for p in O],[tuple(range(8))],[[(p[0]/4,p[1]/2) for p in O]]) for z in(z0,z1)]; grid('mahm',[[(*p,z) for z in(z0,z1)] for p in O+O[:1]],[[(l/4,0),(l/4,.05)] for l in spread(O+O[:1])]); I=inset(O,.05)
        for i in range(8):
            p,r_=I[i],I[(i+1)%8]; L=math.hypot(r_[0]-p[0],r_[1]-p[1]); L<.3 or rail(p,r_,L,z1)
    shelf(1.25,.68,2.78,2.87); box('mahm',-1.12,1.12,-.55,.55,2.60,2.78,skip='+z-z'); shelf(1.10,.56,1.40,1.48,.05); shelf(1.10,.56,.42,.50,.05); s_,(u0,u1,v0,v1)=uvr('cap',None,False,(.3,0,.45,1))
    for a in(-1,1):
        for b in(-1,1):
            c=(a*1.05,b*.50)
            for k in range(4):
                n,m_=round(math.cos(k*pi/2)),round(math.sin(k*pi/2)); F=lambda u,v,d,n=n,m_=m_,c=c:(c[0]+n*u-m_*(.115+d),c[1]+m_*u+n*(.115+d),v)
                for z0,z1 in((.58,1.36),(1.52,2.28)): rect('mahm',F,-.115,.115,z0,z1,0.,turn=True) if lo else flutes(F,-.115,.115,z0,z1,3,0.,.018,2)
                quad(s_,[F(-.115,2.30,0),F(.115,2.30,0),F(.17,2.60,.055),F(-.17,2.60,.055)],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)]); [rect('mahm',F,-.135,.135,z0,z1,.02,turn=True) for z0,z1 in((.28,.58),(1.36,1.52))]; lo or quad('mahm',[F(-.13,2.28,.015),F(.13,2.28,.015),F(.13,2.31,.015),F(-.13,2.31,.015)],[(0,0),(.1,0),(.1,.02),(0,.02)])
            box('mahm',c[0]-.185,c[0]+.185,c[1]-.185,c[1]+.185,2.60,2.65); lathe('mahm',[(.10,.30),(.095,.24),(.06,.20),(.085,.16),(.045,.0)] if not lo else [(.10,.30),(.045,0)],(*c,0),4 if lo else 8)
# ---------------- bay ceilings: moulded panels (Olympic's list of 1935: "moulded and painted panelled ceilings to bays"). Their pattern is a guess
RS=[(p*.62,q*.62) for p,q in RB]
for s in(1,-1):
    for B in(BA,BF):
        (_,b0),(_,b1),(_,b2),(_,b3)=B
        for Q in([(XS+.05,b1-.12),(XB,b1-.12),(XB,b2+.12),(XS+.05,b2+.12)],[(XS+.05,b0),(XB,b1+.12),(XS+.05,b1+.12)],[(XS+.05,b2-.12),(XB,b2-.12),(XS+.05,b3)]): Q=inset(Q[::-1],.40); sweep('cmould',[(s*x,y,8.95) for x,y in Q],RS,closed=True)
# ---------------- setting out. White Star's plan of December 1911
def cards(x,y,diamond):
    q=45. if diamond else 0.; put('tablecard',x,y,q); r=1.52 if diamond else 2.45
    for a,b in((1,1),(1,-1),(-1,1),(-1,-1)) if diamond else((1,0),(-1,0),(0,1),(0,-1)): k=2.42/math.hypot(a,b) if diamond else 2.42; face('chairtub',x+a*k,y+b*k,x,y)
for x,y,d in((-21.4,-312.,1),(-21.4,-303.4,1),(21.3,-312.6,1),(21.2,-303.7,1),(-13.6,-315.2,0),(-13.4,-300.9,0),(13.9,-315.0,0),(13.6,-301.2,0)): cards(x,y,not d)
put('tablelong',0,-310.2); [face('chairtub',x,y,x,-310.2) for x in(-1.15,1.15) for y in(-312.5,-307.9)]; put('tablelong',.2,-302.9)
for x,w in((-6.6,0),(.1,0),(6.9,0)): put('settle',x,-294.15,180.)
[put('tableside',x,-296.4) for x in(-6.6,6.9)]
for s in(1,-1):
    for yb,yn,yt in((-311.2,-315.6,-306.6),(-278.1,-282.7,-273.4)): put('settle',s*29.55,yb,s*90.); (s<0 and yb>-290) or face('chairhigh',s*30.0,yn+.0,s*26.6,yb); face('chairhigh',s*30.0,yt,s*26.6,yb); (s<0 and yb>-290) or put('tableob',s*26.95,yb,90.)
    face('chairlow',*((28.4,-286.3,25,-283.6) if s>0 else (-28.75,-285.1,-27.6,-283.4))); s>0 and (face('chairlow',28.2,-270.2,25,-273),put('tableround',21.9,-283.4),face('chairhigh',19.4,-285.0,21.9,-283.4),face('chairscroll',23.9,-285.6,21.9,-283.4),face('settle',18.6,-273.8,20.7,-275.9),put('tableob',20.75,-275.95,-135.),face('chairscroll',22.3,-277.6,20.6,-275.8)); put('settle',s*21.3,-264.35,180.); put('tableob',s*21.3,-267.0); s>0 and (face('chairlow',26.1,-267.2,22,-268.4),face('chairtub',25.9,-264.3,21.8,-265.6))
    for sg,y in((1,-294.6),(-1,-295.7)): put('tablewrite',s*23.8,y+sg*1.02,0. if sg>0 else 180.); [face('swivel',s*23.8+t*2.5,y+sg*1.35,s*23.8+t*.8,y+sg*1.15) for t in(1,-1)]
    put('trolley',s*11.6,-288.9,-90.*s); face('chairlow',s*28.3,-303.1,s*25,-305.5)
face('settle',-19.75,-272.58,-19.75-.735,-272.58-.678); put('tableob',-22.55,-274.45,135.); face('chairscroll',-24.95,-276.15,-24.34,-275.35); put('tableround',-24.0,-281.3); face('chairhigh',-21.5,-283.9,-22.19,-283.18); face('chairscroll',-26.0,-283.95,-25.31,-283.22)   # Rau's camera stood in this corner, by the forward wall
face('chairlow',28.2,-319.9,25,-317.4); put('settle',19.5,-326.2,0.); put('tableob',19.5,-323.6); [face('chairtub',x,y,19.5,-323.7) for x,y in((16.4,-322.0),(19.7,-321.1),(23.2,-321.7))]; face('chairlow',25.9,-325.9,22,-323.5); put('desk',-25.9,-324.8,-90.); face('swivel',-23.4,-324.8,-26,-324.8); put('tableside',13.4,-326.6)
# curved settees on both sides of the fire
def fireside(s):
    OU=crom([(9.55,-322.55),(9.45,-320.2),(8.5,-317.6),(6.4,-315.35)],4); IN=crom([(7.0,-322.55),(6.95,-320.7),(6.2,-318.9),(4.55,-317.15)],4); pr=[(-.02,.42),(.0,2.2),(-.06,2.95),(-.02,3.12),(.05,3.2),(.13,3.16),(.17,3.02),(.18,2.8),(.27,1.9),(.33,1.42)]; X=lambda i,q,z:(s*(OU[i][0]+(IN[i][0]-OU[i][0])*q),OU[i][1]+(IN[i][1]-OU[i][1])*q,z); n=len(OU); lO=spread(OU); lI=spread(IN); A=1
    lp=spread(pr); G=[[X(i,q*.9,z) for q,z in pr] for i in range(n)]; grid('leather',G,[[(lO[i]/LS,k/LS) for k in lp] for i in range(n)])
    se=[(.30,1.42),(.42,1.52),(.65,1.57),(.88,1.54),(.98,1.44),(1.,1.28),(.98,1.08),(.955,1.06),(.955,.46)]; ls=spread([(q*2.5,z) for q,z in se]); G=[[X(i,q,z) for q,z in se] for i in range(n)]; grid('leather',G,[[((lO[i]+lI[i])/2/LS,k/LS) for k in ls] for i in range(n)]); nails([X(i,.962,0)[:2] for i in range(n)],.45); nails([X(i,-.03,0)[:2] for i in range(n)],.42)
    for i in(0,n-1): g=[X(i,q*.9,z) for q,z in pr[:-1]]+[X(i,q,z) for q,z in se]; add('leather',g,[tuple(range(len(g)))],[[(k/LS*.3,p[2]/LS) for k,p in enumerate(g)]])
    # rolled arm at the free end
    i=n-1; t=np.subtract(X(i,0,0),X(i-1,0,0)); t/=np.linalg.norm(t); c=[np.add(X(i,q,0),t*.16) for q in(.04,.35,.7,1.02)]; a_=np.linspace(-.8,pi+.8,9); pf=[(.12,.42),(.12,1.72)]+[(.18*math.cos(q),1.92+.18*math.sin(q)) for q in a_]+[(-.12,1.72),(-.12,.42)]; lq=spread(pf); G=[[(p[0]+t[0]*o,p[1]+t[1]*o,z) for o,z in pf] for p in c]; lc=spread(c); grid('leather',G,[[(lc[j]/LS,k/LS) for k in lq] for j in range(4)]); [add('leather',g,[tuple(range(len(g)))],[[(o/LS,z/LS) for o,z in pf]]) for g in(G[0],G[-1])]
    [leg(*X(j,q,0)[:2],.46) for j in(1,n//2,n-1) for q in(.10,.90)]; [SOLID.append((x-.9,x+.9,y-.9,y+.9,0,3.,(0,0,0,0))) for x,y in(X(j,.5,0)[:2] for j in(1,n//3,2*n//3,n-1))]
fireside(1); fireside(-1)
# things on the tables
@piece('glasses')
def _(lo): g=6 if lo else 12; lathe('pane',[(0,.0),(.17,.0),(.19,.08),(.17,.24),(.06,.36),(.05,.50),(.085,.56)],(0,0,0),g); [(lathe('pane',[(.0,.01),(.085,.0),(.10,.30),(.09,.30),(.075,.03)],(x,y,0),g),lathe('dram',[(.0,.022),(.073,.022),(.079,.095),(.0,.095)],(x,y,0),g)) for x,y in((.42,.10),(-.30,.34))]; lathe('plate',[(0,.012),(.58,.0),(.62,.03),(.58,.035)],(.02,.08,-.012),8 if lo else 20)
@piece('cardhand')
def _(lo):
    q=np.random.default_rng(5)
    for i in range(6 if lo else 14): x,y,a=q.uniform(-.62,.62),q.uniform(-.62,.62),q.uniform(0,6.3); c,n=math.cos(a),math.sin(a); s,(u0,u1,v0,v1)=uvr('cards',None,False,((i%4)/4,0,(i%4+1)/4,1)); quad('misc',[(x+c*p-n*r,y+n*p+c*r,.004+i*.002) for p,r in((-.10,-.145),(.10,-.145),(.10,.145),(-.10,.145))],[(u0,v0),(u1,v0),(u1,v1),(u0,v1)])
for x,y in((-21.4,-303.4),(21.3,-312.6),(-13.6,-315.2)): put('cardhand',x,y,20.,2.392)
for x,y in((13.6,-301.2),(-21.4,-312.),(26.95,-311.2),(-26.95,-311.2),(0.6,-310.2),(19.5,-323.7),(21.9,-283.4),(6.9,-296.4)): put('glasses',x,y,30.,2.405)
for n,x,y in(('settle',-19.75,-272.58),('chairhigh',-21.5,-283.9),('chairlow',28.3,-303.1),('chairscroll',-24.95,-276.15),('tableob',20.75,-275.95)): INST[n].sort(key=lambda q,x=x,y=y:math.hypot(q[0]-x,q[1]-y))   # the light of the first copy serves all the others: take one that stands free, not one with its back to a wall
# ---------------- walking into things
BX=lambda w,d,h:[(-w,w,-d,d,0.,h)]
for n,b in(('chairtub',BX(1.05,.95,2.6)),('chairlow',BX(1.2,1.15,2.5)),('chairhigh',BX(1.0,1.0,3.1)),('chairscroll',BX(1.08,1.2,2.9)),('settle',BX(2.9,1.28,3.7)),('swivel',BX(.85,.85,2.6)),('tablecard',BX(1.2,1.2,2.4)),('tableob',BX(1.55,.85,2.4)),('tableround',BX(1.2,1.2,2.4)),('tablelong',BX(2.0,.8,2.4)),('tableside',BX(1.1,.72,2.4)),('tablewrite',BX(1.58,.86,3.)),('desk',BX(1.9,1.1,3.)),('trolley',BX(1.22,.66,2.9)),('standpillar',BX(.78,.78,11.))): solid(n,b)
# ---------------- standing places, views
E_=[(s*x,y,5.3) for s in(1,-1) for x,y in((3,-298.6),(9,-298.6),(5,-305.5),(1,-314.8),(3,-318),(11.6,-306),(17.4,-307.5),(17.4,-317.5),(25,-307.8),(25,-317),(24.6,-299.6),(17,-298.2),(12.6,-320),(12.2,-324),(14.5,-319.5),(16.6,-293),(12.8,-285),(12.8,-279),(12.8,-271),(12.4,-265.5),(16.4,-267.5),(16.5,-281),(25,-275.8),(25.4,-281),(23.4,-291.2),(18.4,-290),(29.2,-303.8),(29.2,-318.8),(29.4,-285),(29.4,-271),(24,-269.8),(26.6,-291.4),(26.4,-299.2))]+[(-17.6,-326.3,5.3),(-15.6,-326.3,5.3),(-16.6,-324.6,5.3),(-20.8,-322,5.3),(-22,-326.2,5.3),(0,-316.5,2.),(4.4,-319.5,3.5),(-4.4,-319.5,3.5),(14,-326,5.3),(23.6,-324.4,5.3)]+[(s*x,y,z) for s in(1,-1) for x,y,z in((12,-308,1.6),(12,-298,9.),(6,-316,9.),(20,-306,9.5),(20,-284,9.5),(14,-275,9.),(24,-318,9.),(24,-266,9.),(16,-288,1.5))]
YW=lambda y,p=0.:(-math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),math.sin(p)); cam=lambda x,y,z,yw,p,f:((x,y,z),tuple(np.add((x,y,z),np.array(YW(yw,p))*10)),f)
VIEWS=dict(corner=((-19.1,-268.0,5.5),(-20.7,-269.6,3.7),40),paint=((0,-312.2,5.5),(0,-321.4,6.6),70),setback=((-15.6,-270.4,5.5),(-19.6,-272.5,3.2),64),setstb=((23.0,-268.2,5.6),(21.2,-265.4,2.6),64),chb=((-12.6,-296.6,5.6),(-20.5,-302.5,1.6),62),niche=((6.6,-316.4,5.6),(6.6,-321.4,7.1),46),march=((20.856,-279.087,5.5),(23.9,-294.6,8.9),16),capi=((14.2,-283.6,3.9),(11.5,-289.0,2.6),24),arm=((-25.4,-265.0,4.7),(-21.0,-271.4,1.5),50),rail=((13.6,-280.6,4.6),(10.9,-285.6,2.3),44),rau=cam(-26.647,-264.47,5.815,-2.582,.004,60.2),welch=cam(20.856,-279.087,5.528,2.660,.013,66.7),h49=cam(24.9,-323.6,5.3,.45,.03,65),fire=((0,-302.5,5.3),(0,-323,5.7),56),aft=((-1.5,-309.5,5.3),(0,-292.4,6.9),66),port=((-24,-291.6,5.3),(-10.45,-281.5,6.8),76),rev=((-18.6,-309.8,5.3),(-16.4,-327,5.7),58),bay=((15.8,-310.6,5.3),(31.4,-311.3,5.6),78),stub=((23,-306.6,5.3),(23.8,-295.7,5.5),58),fwd=((22.5,-290.5,5.3),(12,-262.7,5.2),70),ceil=((9,-299,4.6),(20,-313,11.6),88),grate=((1.6,-313.6,4.6),(0,-321.4,3.0),52),tub=((-17.4,-307.2,4.9),(-21.4,-303.4,1.5),50),glass=((-16.4,-289.6,5.5),(-10.45,-289.6,7.2),62),low=((-16,-320,5.3),(3,-300,2.4),74),stbaft=((17.5,-309.4,5.3),(19.4,-327.6,5.3),62),top=((0,-306,11.),(-14,-312,0.),96),coal=((.5,-317.4,3.6),(0,-321.6,1.3),46),seat=((-27.2,-306.2,4.7),(-29.2,-311.0,1.7),62),setb=((-25.4,-269.4,5.0),(-20.4,-273.6,1.9),50),stand=((17.2,-286.4,4.7),(11.3,-289.6,1.6),40),chairs=((-23.4,-271.4,4.9),(-24.4,-278.4,1.6),66))
for (g,m),a in ACC.items():
    if not M[m]['tex'] and not M[m]['nrm']: a['uv']=[[(0.,0.)]*len(f) for f in a['f']]
    if m=='leather': a['uv']=[[(p[0],p[1]*.88) for p in f] for f in a['uv']]   # the repeat is 13 in high and 11 1/2 in wide
# bake only: the light of the port verandah falls on the wings and the lining of the revolving door from behind (as in rooms/officers.py)
import kit; _mk=kit._material; _lob=[]
def _lobby():
    import bpy
    V=[(x,y,z) for y in(-327.62,-331.6) for x,z in((RX+3.5,-.05),(RX-3.5,-.05),(RX-3.5,7.36),(RX+3.5,7.36))]; m=bpy.data.meshes.new('lobby'); m.from_pydata(V,[],[(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]); t=bpy.data.materials.new('lobby'); t.use_nodes=True; n=t.node_tree; e=n.nodes.new('ShaderNodeEmission'); e.inputs[0].default_value=(1.,.93,.82,1.); e.inputs[1].default_value=.42; n.links.new(e.outputs[0],next(x for x in n.nodes if x.type=='OUTPUT_MATERIAL').inputs[0]); m.materials.append(t); bpy.context.scene.collection.objects.link(bpy.data.objects.new('lobby',m))
def _mat3(mn,T):
    if not _lob: _lob.append(1); _lobby()
    return _mk(mn,T)
kit._material=_mat3
VIEWS['drum']=((-15.2,-318.2,5.4),(-17.0,-328.,4.6),64)
if __name__=='__main__': finish('smoking',E_,VIEWS,[(0.,-303.,6.),(20.,-307.6,6.),(-20.,-307.6,6.),(20.,-280.,6.),(-20.,-280.,6.)],None,sky=((.6,.7,.8),.03),res=4096,exposure=1.0)
