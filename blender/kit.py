"""Shared room builder. A room file fills geometry with geo.py helpers, then calls finish(). Run: blender -b --factory-startup -P rooms/<id>.py -- <mode> <quality>
mode view: quick stills to out/<id>_*.jpg. mode bake: lights the room into one lightmap (big faces) plus vertex colours (everything else) and writes raw/<id>/"""
import sys,os,math,json,time,random
import numpy as np, bpy, bmesh
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from mathutils.geometry import tessellate_polygon
from geo import *
import geo,litout
HERE=os.path.dirname(os.path.abspath(__file__)); K_=6.
M={}; LIGHTS=[]; KEEP=set(); NOFLIP=set(); INST={}; SOLID=[]   # INST: name -> [(x,y,z,deg)], for shapes drawn with GRP[0]='i_<name>' round the origin; SOLID: plain boxes for walking into
def _get(cc,n): a=np.empty(n*4,'f4'); cc.data.foreach_get('color',a); return a
def _px(im,r): a=np.empty(r*r*4,'f4'); im.pixels.foreach_get(a); return np.nan_to_num(a,copy=False)
def _lit(do,read,tries=4):
    """with too little memory on the graphics chip a light picture comes back black and nothing complains: wait and do it again"""
    for n in range(tries):
        do(); a=read()
        if np.nanmax(a.reshape(-1,4)[:,:3],initial=0)>0: return a
        if n<tries-1: print('LIGHT came back black, once more',n+1,flush=True); time.sleep(25)
    return a
def mat(n,col=(.5,.5,.5),rough=.5,metal=0,tex=None,nrm=None,ns=1.,emit=0,lm=False,alpha=False,two=False,web=None,bakecol=None): M[n]=dict(col=col,rough=rough,metal=metal,tex=tex,nrm=nrm,ns=ns,emit=emit,lm=lm,alpha=alpha,two=two,web=web or {},bakecol=bakecol)
def lamp(x,y,z,e,col=(1,.76,.5),r=.2,kind='POINT',**k): LIGHTS.append((kind,x,y,z,e,col,r,k))
DOORS=[]
def swing(name,x,y,z,deg,w,turn=1):
    """a door that opens by itself: a leaf drawn as a repeated shape (GRP[0]='i_<name>') with its hinge on the z axis and running along +x when shut. deg turns it into place, turn 1 swings it anticlockwise seen from above, -1 clockwise"""
    INST.setdefault(name,[]).append((x,y,z,deg)); DOORS.append(dict(s=name,i=len(INST[name])-1,t=turn,w=w))
PORTALS=[]; CLAIM=[]
def portal(F,a,b,h,to,z=0.,kind='door'):
    """a doorway into another space: the opening runs from u=a to u=b on wall F (d must point INTO this room), floor at z, h high. to: 'boatdeck', 'stairs', a room id, or a deck ('deckA' to 'deckG', 'orlop', 'tank') when a passage or cabin of that deck is on the other side. kind 'open' if there is no door leaf"""
    p=np.array(F(a,z,0.),float); q=np.array(F(b,z,0.),float); n=np.array(F(a,z,1.),float)-p; w=float(np.linalg.norm(q-p)); u=(q-p)/w; PORTALS.append(dict(c=[round(float(v),3) for v in (p+q)/2],u=[round(float(v),4) for v in u[:2]],n=[round(float(v),4) for v in n[:2]],w=round(w,3),h=h,to=to,k=kind))
def claim(deck,*polys):
    """the floor this space takes up, as ship-foot outlines, so the deck builder leaves it out. deck: BOAT, A to G, O, T"""
    CLAIM.append(dict(deck=deck,p=[[[round(float(x),2),round(float(y),2)] for x,y in P] for P in polys]))
def WX(X,s=1): return lambda u,v,d:(X+s*d,u,v)      # wall at X, d grows towards +s
def WY(Y,s=1): return lambda u,v,d:(u,Y+s*d,v)
def rect(mat_,F,u0,u1,v0,v1,d=0.,uv=None,sc=(4.,2.),off=(0,0),turn=False):
    p=[F(*q,d) for q in R(u0,u1,v0,v1)]
    if uv is None: q=[(a/sc[0]+off[0],b/sc[1]+off[1]) for a,b in R(u0,u1,v0,v1)]; q=[(b/sc[0]+off[0],a/sc[1]+off[1]) for a,b in R(u0,u1,v0,v1)] if turn else q
    else: q=R(*uv)
    quad(mat_,p,q)
def wallr(mat_,F,u0,u1,v0,v1,holes=(),d=0.,**k):
    """wall with rectangular holes (a,b,c,e)"""
    us=sorted({u0,u1,*[min(max(x,u0),u1) for h in holes for x in h[:2]]}); vs=sorted({v0,v1,*[min(max(x,v0),v1) for h in holes for x in h[2:]]})
    for a,b in zip(us,us[1:]):
        L=[]
        for c,e in zip(vs,vs[1:]):
            if any(h[0]<(a+b)/2<h[1] and h[2]<(c+e)/2<h[3] for h in holes): continue
            if L and L[-1][1]==c and min(e-c,c-L[-1][0])<.45: L[-1][1]=e   # no thin strip between the tops of a door and a window: it would get no place in the light picture
            else: L.append([c,e])
        for c,e in L: rect(mat_,F,a,b,c,e,d,**k)
def slab(mat_,F,u0,u1,v0,v1,d0,d1,**k):
    """raised rectangular board on F between depths"""
    rect(mat_,F,u0,u1,v0,v1,d1,**k)
    for a,b in(((u0,v0),(u0,v1)),((u1,v1),(u1,v0)),((u1,v0),(u0,v0)),((u0,v1),(u1,v1))):
        l=math.hypot(b[0]-a[0],b[1]-a[1]); quad(mat_,[F(*a,d0),F(*b,d0),F(*b,d1),F(*a,d1)],[(0,0),(l/4,0),(l/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)])
def jamb(mat_,F,a,b,c,e,d0,d1,sill=False):
    """lining of an opening"""
    for p,q in(((a,c),(a,e)),((b,e),(b,c)),((a,e),(b,e)))+((((b,c),(a,c)),) if sill else ()):
        l=math.hypot(p[0]-q[0],p[1]-q[1]); quad(mat_,[F(*p,d0),F(*q,d0),F(*q,d1),F(*p,d1)],[(0,0),(l/4,0),(l/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)])
def frame(mat_,F,a,b,c,e,prof): ring(mat_,F,R(a,b,c,e),prof)
def rod(mat_,p,q,r,seg=8): tube(mat_,[p,q],r,seg)
def cyl(mat_,c,r,h,seg=20): lathe(mat_,[(0,0),(r,0),(r,h),(0,h)],c,seg)
def arch(u,z,w,h,n=12,pointed=0.): # polygon of an arched opening, spring at z+h
    P=[(u-w,z),(u+w,z)]
    for t in np.linspace(0,np.pi,n+1): P.append((u+w*math.cos(t),z+h+w*math.sin(t)*(1+pointed*math.sin(t)**6)))
    return P
def poly(mat_,F,P,d,sc=(4.,2.),uvf=None): add(mat_,[F(*p,d) for p in P],[tuple(range(len(P)))],[[(uvf(*p) if uvf else (p[0]/sc[0],p[1]/sc[1])) for p in P]])
def around(mat_,F,P,u0,u1,v0,v1,d,sc=(4.,2.)):
    """rectangle minus an arched polygon P (starts bottom left, bottom right, then over the top): fan between outline and rectangle"""
    top=P[2:]; n=len(top); f=lambda q:(q[0]/sc[0],q[1]/sc[1]); q4=lambda a,b,c,e:quad(mat_,[F(*x,d) for x in(a,b,c,e)],[f(x) for x in(a,b,c,e)])
    for i in range(n-1): q4(top[i],(top[i][0],v1),(top[i+1][0],v1),top[i+1])
    q4((P[1][0],v0),(u1,v0),(u1,v1),(P[1][0],v1)) if u1-P[1][0]>1e-4 else 0; q4((u0,v0),(P[0][0],v0),(P[0][0],v1),(u0,v1)) if P[0][0]-u0>1e-4 else 0
    if P[0][1]-v0>1e-4: q4((P[0][0],v0),(P[1][0],v0),P[1],P[0])
def rivets(mat_,F,pts,r=.045,d=0.):
    for u,v in pts:
        P=[[F(u+math.cos(a)*r*q,v+math.sin(a)*r*q,d+h) for q,h in((1,0),(.75,r*.45),(.02,r*.62))] for a in np.linspace(0,2*np.pi,7)]; Q=np.asarray(P,float); up=np.asarray(F(u,v,d+1),float)-np.asarray(F(u,v,d),float); KEEP.add(CID[0]); grid(mat_,P,[[(0,0)]*3]*7,flip=bool(np.dot(np.cross(Q[1][1]-Q[0][1],Q[0][2]-Q[0][1]),up)<0))   # faces out from its own wall, no voting
# ---------------- Blender side
def _material(n,T):
    s=M[n]; m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF'];
    if s['web'].get('clear'): t=nt.nodes.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(.93,.95,.94,1); nt.links.new(t.outputs[0],nt.nodes['Material Output'].inputs[0]); return m   # window glass lets daylight through
    b.inputs['Base Color'].default_value=(*s['col'],1); b.inputs['Roughness'].default_value=s['rough']; b.inputs['Metallic'].default_value=s['metal']
    def im(f,nc=False): q=nt.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(T+f,check_existing=True); q.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return q
    if s['tex']:
        q=im(s['tex']); nt.links.new(q.outputs[0],b.inputs['Base Color'])
        if s['alpha']: nt.links.new(q.outputs[1],b.inputs['Alpha'])
        if s['emit']: nt.links.new(q.outputs[0],b.inputs['Emission Color'])
    if s['emit']: b.inputs['Emission Strength'].default_value=s['emit']; b.inputs['Emission Color'].default_value=(*s['col'],1)
    if s['nrm']: q=nt.nodes.new('ShaderNodeNormalMap'); q.inputs[0].default_value=s['ns']; nt.links.new(im(s['nrm'],1).outputs[0],q.inputs[1]); nt.links.new(q.outputs[0],b.inputs['Normal'])
    if s['emit'] and not s['alpha']:   # a lit globe never shades the lamp inside it
        t,l,x=(nt.nodes.new(k) for k in('ShaderNodeBsdfTransparent','ShaderNodeLightPath','ShaderNodeMixShader')); nt.links.new(l.outputs['Is Shadow Ray'],x.inputs[0]); nt.links.new(b.outputs[0],x.inputs[1]); nt.links.new(t.outputs[0],x.inputs[2]); nt.links.new(x.outputs[0],nt.nodes['Material Output'].inputs[0])
    return m
def _bvh(skip=(),grp=None):
    bv=[];bf=[];own=[]
    for k,a in ACC.items():
        if k[1] in skip or (k[0].startswith('i_') if grp is None else k[0]!=grp): continue
        n0=len(bv); bv+=np.concatenate(a['v']).tolist(); bf+=[[i+n0 for i in f] for f in a['f']]; own+=a['c']
    return BVHTree.FromPolygons(bv,bf),own
def orient(eyes,rays=2200):
    """every surface must face the viewer: pieces vote with rays from standing positions"""
    n=_orient(eyes,rays)
    for g in sorted({k[0] for k in ACC if k[0].startswith('i_')}): orient_piece(g)
    outward(eyes)
FLAT_=set()   # shapes of KEEP that may look into something close by
def outward(eyes=()):
    """what no vote can settle. A closed shape faces outwards, however little of it is seen (its volume says which way that is). A cut-out ornament, drawn from both sides, looks away from the ground it lies on: its light is measured on its front, and a front turned to the wall is black"""
    skip=TWIN|NOFLIP; nv=ns=0; nr=defaultdict(int); bt=own=None
    for k,a in ACC.items():
        if not a['f']: continue
        V=np.concatenate(a['v']).astype(float); W=np.unique(np.round(V/2e-4).astype(np.int64),axis=0,return_inverse=True)[1].ravel().tolist(); by=defaultdict(list); piece=k[0].startswith('i_'); sheet=not piece and (M[k[1]].get('two') or M[k[1]].get('alpha'))
        for i,c in enumerate(a['c']): by[c].append(i)
        for c,F in by.items():
            if c in skip: continue
            turn=False; E=set(); shut=len(F)>3
            if shut:
                for i in F:
                    f=[W[j] for j in a['f'][i]]
                    for p,q in zip(f,f[1:]+f[:1]):
                        if p==q: continue
                        if (p,q) in E: shut=False; break
                        E.add((p,q))
                    if not shut: break
                shut=shut and all((q,p) in E for p,q in E)
            if shut:
                P=V[[j for i in F for j in a['f'][i]]]; lo,hi=P.min(0),P.max(0)
                if not piece and ((hi-lo).max()>12 or any((np.asarray(e)>lo).all() and (np.asarray(e)<hi).all() for e in eyes)): continue
                o=(lo+hi)/2; v=0.
                for i in F: q=V[list(a['f'][i])]-o; v+=float(np.einsum('ij,ij->',np.cross(np.broadcast_to(q[0],q[1:-1].shape),q[1:-1]),q[2:]))
                turn=v<-1e-7; nv+=turn
            elif sheet:
                if bt is None: bt,own=_bvh()
                f=b=0
                for i in F[::max(1,len(F)//12)]:
                    q=V[list(a['f'][i])]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); l=np.linalg.norm(n)
                    if l<1e-9: continue
                    n=Vector(n/l); p=Vector(q.mean(0)); near=lambda d:any(h[0] is not None and own[h[2]]!=c for h in[bt.ray_cast(p+d*.0015,d,.06)]); x,y=near(n),near(-n); f+=x and not y; b+=y and not x
                turn=f>2*b; ns+=turn
            elif not piece and c in KEEP and c not in FLAT_:   # small raised work whose winding was given by hand: it is the wrong way round if it looks at the front of a wall close by while its back stands in the open room
                if bt is None: bt,own=_bvh()
                T=[]
                for i in F: q=V[list(a['f'][i])]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); l=float(np.linalg.norm(n)); T.append((l/2,n/max(l,1e-9),q.mean(0)))
                if not 1e-4<sum(t[0] for t in T)<8: continue
                T.sort(key=lambda t:-t[0]); T=T[:12]; w=0.
                for l,n,p in T: n=Vector(n); p=Vector(p); h=bt.ray_cast(p+n*.002,n,.35); k_=bt.ray_cast(p-n*.002,-n,60.); w+=l*(h[0] is not None and h[1].dot(n)<0 and k_[0] is not None and k_[3]>1. and k_[1].dot(n)>0)
                turn=w>.7*sum(t[0] for t in T); nr[k[1]]+=turn
                if turn and os.environ.get('OUTDBG') and nr[k[1]]<=4: P=V[[j for i in F for j in a['f'][i]]]; print('TURN',k[1],len(F),'faces',[round(float(x),2) for x in P.min(0)],[round(float(x),2) for x in P.max(0)],'normal',[round(float(x),2) for x in T[0][1]],'ahead',next((round(h[3],3) for h in[bt.ray_cast(Vector(T[0][2])+Vector(T[0][1])*.002,Vector(T[0][1]),.35)] if h[0]),None),'own' if own[bt.ray_cast(Vector(T[0][2])+Vector(T[0][1])*.002,Vector(T[0][1]),.35)[2] or 0]==c else 'other')
            if turn:
                for i in F: a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]
    print('OUTWARD turned:',nv,'closed shapes,',ns,'ornaments, raised work',{m:n for m,n in nr.items() if n})
TWIN=set()   # faces that have another side in the same place
FREE_=('chair','stool','table','swivel','settle','tub','palm','jard','stand','desk','crate','cask','sack','barrel','trunk','cot','cart','trolley','island','counter','easel','horse','camel','cycle','row')   # pieces one can walk round
def looks(g,lo,hi):
    """where people look at a piece from. first: standing in front of it and at its sides (all round when it stands free, from below when it hangs from a ceiling). second: every other side, asked only about faces that nobody in the first list sees"""
    c=(lo+hi)/2; w,d=(hi[0]-lo[0])/2,(hi[1]-lo[1])/2; n=g[2:].rstrip('~'); at=sorted(p[2] for p in INST.get(n,())) or [0.]; zp=at[len(at)//2]   # how high it is hung in the ship
    hang=lo[2]+zp>6. and hi[2]<=.4 or zp<.1 and hi[2]<=.4 and lo[2]<-.12; free=hang or any(k in n for k in FREE_); e1,e2=5.35-zp%9.5,4.3-zp%9.5
    if hang: A=[(c[0]+r*math.cos(t),c[1]+r*math.sin(t),z) for z in(min(-2.6,e1),min(lo[2]-1.2,e2)) for r in(2.+w,6.+w) for t in np.arange(8)*math.pi/4+.2]+[(c[0]+.2,c[1]+.1,lo[2]-1.)]
    else:
        A=[(x,hi[1]+r,z) for z in(e1,e2) for x,r in((c[0]-w-1.6,2.2),(c[0]+.15,2.4),(c[0]+w+1.6,2.2),(c[0]-w-2.5,6.),(c[0]+.1,7.),(c[0]+w+2.5,6.))]+[(x,y,z) for z in(e1,e2) for x in(lo[0]-2.,hi[0]+2.) for y in(c[1]+.1,hi[1])]
        if free: A+=[(x,lo[1]-2.2,z) for z in(e1,e2) for x in(c[0]-w-1.6,c[0]+.15,c[0]+w+1.6)]
    h=(hi-lo)/2+.9; B=[tuple(c+h*np.array(q)) for q in[(x,y,z) for x in(-1,0,1) for y in(-1,0,1) for z in(-1,-.3,.3,1) if abs(x)+abs(y)+(abs(z)==1)]]
    return A,[q for q in B if q[2]+zp>.4 or hang],B
def orient_piece(g):
    """a shared piece: every face is turned to those who can look at it; a thin board that is seen from both sides gets both"""
    bt,own=_bvh(grp=g); L=[(k,i) for k,a in ACC.items() if k[0]==g for i in range(len(a['f']))]; VV={k:np.concatenate(a['v']) for k,a in ACC.items() if k[0]==g}; P=np.concatenate(list(VV.values())); A,B,C_=looks(g,P.min(0),P.max(0)); by=defaultdict(list)
    def geom(k,i): q=VV[k][list(ACC[k]['f'][i])]; n=np.cross(q-q[0],np.roll(q,-1,0)-q[0]).sum(0); s=float(np.linalg.norm(n)); return q,(n/s if s>1e-12 else n),s/2
    G=[geom(*l) for l in L]
    for j,c in enumerate(own): by[c].append(j)
    def see(j,eyes,p):   # what the eyes see of face j at p: (front, back)
        f=b=0.; n=G[j][1]
        for e in eyes:
            d=Vector(p)-Vector(e); l=d.length
            if l<1e-4: continue
            d/=l; k=float(n[0]*d.x+n[1]*d.y+n[2]*d.z)
            if abs(k)<.03: continue
            h=bt.ray_cast(Vector(e),d,l+.01)
            if h[0] is None or h[3]<l-.012: continue
            if k<0: f-=k
            else: b+=k
        return f,b
    def spots(F,n):   # points spread over faces, more on the larger ones: the middle of a board is often covered by what stands on it
        T=[]
        for j in F:
            q=[Vector(v) for v in G[j][0]]
            for t in([(0,1,2)] if len(q)==3 else tessellate_polygon([q])): x,y,z=(q[i] for i in t); T.append((j,x,y,z,(y-x).cross(z-x).length+1e-9))
        for j,x,y,z,_ in random.choices(T,[t[4] for t in T],k=n):
            r,u=random.random()**.5,random.random(); yield j,tuple(x*(1-r)+y*(r*(1-u))+z*(r*u))
    random.seed(1); turn=set(); full=set(); nf=0
    for c,F in by.items():
        S=list(spots(F,14 if sum(G[j][2] for j in F)>.08 else 6))
        for eyes in(A,B,C_):
            f=b=0.
            for j,p in S: x=see(j,eyes,p); f+=x[0]; b+=x[1]
            if f+b>.25: break
        if b>f*1.02: turn.add(c); f,b=b,f
        if b>.24*f and eyes is A and len(F)<=70 and not any(M[L[j][0][1]].get('two') for j in F): full.update(F)   # a small shape that shows its inside: both sides of all of it
    for j,(k,i) in enumerate(L):
        if own[j] in turn: a=ACC[k]; a['f'][i]=a['f'][i][::-1]; a['uv'][i]=a['uv'][i][::-1]; G[j]=(G[j][0][::-1],-G[j][1],G[j][2]); nf+=1
    new=[]
    for j,(k,i) in enumerate(L):   # the other side of thin boards
        if j in full and G[j][2]>.0004: new.append((k,i)); TWIN.update((own[j],CID[0]+len(new)-1)); continue
        if G[j][2]<.012 or M[k[1]].get('two'): continue
        S=[see(j,A,p) for _,p in spots([j],6 if G[j][2]>.1 else 2)]; f,b=(sum(x[q] for x in S)*(1 if len(S)>2 else 3) for q in(0,1))
        if b>.9 and b>.10*f: new.append((k,i)); TWIN.update((own[j],CID[0]+len(new)-1))
    old=GRP[0]; GRP[0]=g; at_={l:j for j,l in enumerate(L)}   # the other side stands 2 mm behind the first: in the very same place the first one would take all its light
    for k,i in new: a=ACC[k]; KEEP.add(CID[0]); add(k[1],[tuple(v-G[at_[(k,i)]][1]*.006) for v in VV[k][list(a['f'][i])][::-1]],[tuple(range(len(a['f'][i])))],[list(a['uv'][i][::-1])])
    GRP[0]=old; print('FLIPPED',g,len(turn),'pieces',nf,'faces; both sides of',len(new))
def _orient(eyes,rays,grp=None):
    bt,own=_bvh(grp=grp); vote=defaultdict(int); random.seed(1)
    for e in eyes:
        e=Vector(e)
        for _ in range(rays):
            d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized(); h=bt.ray_cast(e,d)
            if h[0] is not None: vote[own[h[2]]]+=1 if h[1].dot(d)<0 else -1
    flip={c for c,v in vote.items() if v<0 and c not in KEEP}; n=0
    for k,a in ACC.items():
        if (k[0].startswith('i_') if grp is None else k[0]!=grp): continue
        for i,f in enumerate(a['f']):
            if a['c'][i] in flip: a['f'][i]=f[::-1]; a['uv'][i]=a['uv'][i][::-1]; n+=1
    print('FLIPPED',grp or '',len(flip),'pieces',n,'faces')
def walkgrid(x0,x1,y0,y1,spawn,N=4,rad=.72,skip=(),step=.9,zmax=4.2,layers=2,block=None,ramp=0):
    """height grids by ray casting: floor under every cell, with room to stand, reachable from spawn"""
    bt,_=_bvh(skip); W=int((x1-x0)*N)+1; H=int((y1-y0)*N)+1; dirs=[Vector((math.cos(a),math.sin(a),0)) for a in np.linspace(0,2*np.pi,13)[:-1]]; dn=Vector((0,0,-1)); up=Vector((0,0,1)); ok={}
    def stand(x,y,z):   # floor near height z
        h=bt.ray_cast(Vector((x,y,z+1.6)),dn,4.)
        if h[0] is None: return None
        f=h[0].z
        if f>z+step or f<z-step: return None
        c=bt.ray_cast(Vector((x,y,f+.15)),up,5.6)
        if c[0] is not None: return None
        for t in(1.15,3.,4.9):
            for d in dirs:
                if bt.ray_cast(Vector((x,y,f+t)),d,rad)[0] is not None: return None
        if block and block(x,y,f): return None
        return f
    q=[(round((spawn[0]-x0)*N),round((spawn[1]-y0)*N),spawn[2])]; seen={}; G=[np.full((H,W),np.nan) for _ in range(layers)]; i=0
    while i<len(q):
        a,b,z=q[i]; i+=1
        if not(0<=a<W and 0<=b<H): continue
        if any(abs(G[l][b,a]-z)<step*.7 for l in range(layers) if not np.isnan(G[l][b,a])): continue
        kk=(a,b,round(z,1))
        if kk in seen: continue
        seen[kk]=1; f=stand(x0+a/N,y0+b/N,z)
        if f is None: continue
        for l in range(layers):
            if np.isnan(G[l][b,a]): G[l][b,a]=f; break
            if abs(G[l][b,a]-f)<step*.7: break
        for s,t in((1,0),(-1,0),(0,1),(0,-1)): q.append((a+s,b+t,f))
    if ramp:   # soften treads into a slope
        for l in range(layers):
            g=G[l]; 
            for _ in range(ramp): p=np.pad(g,1,constant_values=np.nan); g=np.where(np.isnan(g),np.nan,np.nanmean(np.stack([p[1:-1,1:-1],p[:-2,1:-1],p[2:,1:-1],p[1:-1,:-2],p[1:-1,2:]]),0))
            G[l]=g
    print('WALK',[int(np.isfinite(g).sum()) for g in G]); return dict(x0=x0,y0=y0,N=N,W=W,H=H,layers=[[None if np.isnan(v) else round(float(v),2) for v in g.ravel()] for g in G if np.isfinite(g).any()])
def finish(id,eyes,views,probe,nav,sky=((.6,.7,.8),.15),res=3072,exposure=.76,extra=None,wetz=None,sharp=38,adapt=None):
    a=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['view','.3']; mode=a[0]; Q=float(a[1]) if len(a)>1 else .3; only=a[2].split(',') if len(a)>2 else None; t0=time.time()
    if CLAIM or PORTALS: os.makedirs(HERE+'/plans/rooms',exist_ok=True); P_={'boatdeck2':'boatdeck'}.get(id,id); json.dump(dict(id=P_,claim=CLAIM,portals=PORTALS),open(f'{HERE}/plans/rooms/{P_}.json','w'),separators=(',',':'))
    orient(eyes); NAV=nav() if mode!='view' and nav else None
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; T=HERE+'/tex/'; sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; c=sc.cycles; c.device='GPU'; c.max_bounces=8; c.diffuse_bounces=6; c.transparent_max_bounces=12; c.sample_clamp_indirect=5; c.use_denoising=True
    tot=0; OB={}; mats={}; PR=[]
    for (g,mn),A in ACC.items():
        V=np.concatenate(A['v']); me=bpy.data.meshes.new(mn); me.from_pydata(V.tolist(),[],A['f']); uv=me.uv_layers.new(name='UVMap'); uv.data.foreach_set('uv',np.array([q for f in A['uv'] for q in f],'f4').ravel()); mats.setdefault(mn,_material(mn,T)); me.materials.append(mats[mn]); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(M[mn]['web'].get('sharp',sharp))); me.validate()
        if g.startswith('i_'):
            PL=INST[g[2:].rstrip('~')]; n=sum(len(f)-2 for f in A['f']); print('  ',g,mn,n,'x',len(PL)); PR.append((g[2:],mn,me))
            if not g.endswith('~'):
                for i,p in enumerate(PL):
                    if i==0 and mode!='view': continue   # the first one is lit in place, below
                    q=bpy.data.objects.new('dup',me); q.location=p[:3]; q.rotation_euler=(0,0,math.radians(p[3])); sc.collection.objects.link(q)
            continue
        o=bpy.data.objects.new(mn,me); sc.collection.objects.link(o); OB[mn]=o; n=sum(len(f)-2 for f in A['f']); tot+=n; print('  ',mn,n)
    print('TRIS',tot)
    for i,(k,x,y,z,e,col,r,kw) in enumerate(LIGHTS):
        l=bpy.data.lights.new(f'l{i}',k); l.energy=e; l.color=col
        if k=='AREA': l.shape='RECTANGLE'; l.size=r; l.size_y=kw.get('h',r)
        elif k=='SUN': l.angle=r
        else: l.shadow_soft_size=r
        q=bpy.data.objects.new(f'l{i}',l); q.location=(x,y,z); sc.collection.objects.link(q)
        if 'to' in kw: q.rotation_euler=(Vector(kw['to'])-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(*sky[0],1); bg.inputs[1].default_value=sky[1]
    if len(sky)>2: e=w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(T+sky[2]); w.node_tree.links.new(e.outputs[0],bg.inputs[0])
    if mode=='view':
        c.samples=int(40+100*Q); sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=math.log2(exposure/.76)-.1; sc.render.image_settings.file_format='JPEG'
        for n,(f,to,fov) in views.items():
            if only and n not in only: continue
            cd=bpy.data.cameras.new(n); cd.angle=math.radians(fov); cd.clip_start=float(os.environ.get('CLIP',.1)); cd.clip_end=3000; q=bpy.data.objects.new(n,cd); q.location=f; q.rotation_euler=(Vector(to)-Vector(f)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); sc.camera=q; sc.render.resolution_x,sc.render.resolution_y=(1200,750) if Q>=.3 else (800,500); sc.render.filepath=f'{HERE}/out/{id}_{n}.jpg'; bpy.ops.render.render(write_still=True); print('VIEW',n,round(time.time()-t0),flush=True)
        return
    RAW=f'{HERE}/raw/{id}'; os.makedirs(RAW,exist_ok=True); OUT=f"{HERE}/../{'web_next' if os.path.isdir(HERE+'/../web_next') else 'web'}/{os.environ.get('PUB','public')}/{id}"; os.makedirs(OUT,exist_ok=True); O=bpy.data.objects
    cd=bpy.data.cameras.new('pano'); cd.type='PANO'; cd.panorama_type='EQUIRECTANGULAR'; cd.clip_end=3000; co=bpy.data.objects.new('pano',cd); sc.collection.objects.link(co); co.rotation_euler=(math.pi/2,0,-math.pi/2); sc.camera=co; sc.render.resolution_x,sc.render.resolution_y=2048,1024; c.samples=int(160*Q)+8; sc.render.image_settings.file_format='HDR'
    for i,pp in enumerate(probe): co.location=pp; sc.render.filepath=f'{OUT}/env{i}.hdr'; bpy.ops.render.render(write_still=True)
    b=sc.render.bake; b.use_pass_direct=b.use_pass_indirect=True; b.use_pass_color=False; b.margin=5; b.use_clear=True; sel=lambda *a:([o.select_set(False) for o in sc.objects],[o.select_set(True) for o in a],setattr(bpy.context.view_layer.objects,'active',a[0]))
    BIG=[];TR=[];EM=[]
    SPLIT=bool((extra or {}).get('sun'))   # sunlight is added live in the browser: take the direct sun back out, keep its bounce
    def sunonly(on): bg.inputs[1].default_value=0. if on else sky[1]; b.use_pass_indirect=not on
    def panes(b_): F_=[f for f in b_.faces if len(f.verts)>4 and f.calc_area()>.4]; F_ and bmesh.ops.triangulate(b_,faces=F_)   # a round top or an arched pane has corners only at its rim: cut into triangles, the splitting below gives it some in the middle
    for n,o in list(OB.items()):
        if M[n]['web'].get('noexport'): continue
        if M[n]['emit'] and not M[n]['web'].get('lit'): EM.append(o); continue
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table()
        if M[n]['lm']:
            for f in bm.faces: el=[e.calc_length() for e in f.edges]; f.select=not(f.calc_area()>1.1 and min(el)>.45 and f.calc_area()/max(el)>.40)
        else:
            for f in bm.faces: f.select=True
        t=bm.copy(); big=[f for f in bm.faces if not f.select]
        if big: bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.select],context='FACES'); m2=bpy.data.meshes.new(n+'_m'); bm.to_mesh(m2); m2.materials.append(mats[n]); q=bpy.data.objects.new(n+'_m',m2); sc.collection.objects.link(q); BIG.append(q)
        bm.free(); bmesh.ops.delete(t,geom=[f for f in t.faces if not f.select],context='FACES')
        if len(t.faces):
            panes(t)
            for _ in range(5):
                L=[e for e in t.edges if e.calc_length()>M[n]['web'].get('cut',1.3)]
                if not L: break
                bmesh.ops.subdivide_edges(t,edges=L,cuts=1,use_grid_fill=True)
            m2=bpy.data.meshes.new(n+'_t'); t.to_mesh(m2); m2.materials.append(mats[n]); q=bpy.data.objects.new(n+'_t',m2); sc.collection.objects.link(q); TR.append((n,q))
        t.free(); bpy.data.objects.remove(o)
    from mathutils import Matrix; IM={}
    for nm,n,me in PR:   # one of each repeated shape, standing at its first place. A copy: the others hang on the same mesh and must stay where they are
        p=INST[nm.rstrip('~')][0]; X=Matrix.Translation(p[:3])@Matrix.Rotation(math.radians(p[3]),4,'Z'); me=me.copy(); me.transform(X); bm=bmesh.new(); bm.from_mesh(me)
        if not M[n]['emit']:
            panes(bm)
            for _ in range(4):
                L=[e for e in bm.edges if e.calc_length()>M[n]['web'].get('cut',1.3)]
                if not L: break
                bmesh.ops.subdivide_edges(bm,edges=L,cuts=1,use_grid_fill=True)
        bm.to_mesh(me); bm.free(); q=bpy.data.objects.new('I_'+nm+'__'+n,me); sc.collection.objects.link(q); IM[q.name]=(X,n,q)
    tmpm={}
    def shell(Q_,lt,mi,names):   # one mesh with every corner a little inside its face and above it. Nothing else in the room sees it: only lit, never in the way
        m=bpy.data.meshes.new('tmp'); at=np.r_[0,np.cumsum(lt)].tolist(); m.from_pydata(Q_.tolist(),[],[range(a,b) for a,b in zip(at[:-1],at[1:])])
        for n in names:
            if n not in tmpm: s=M[n]; bc=s['bakecol'] or s['col']; mt=bpy.data.materials.new('tmp'); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*bc,1); tmpm[n]=mt
            m.materials.append(tmpm[n])
        m.polygons.foreach_set('material_index',np.asarray(mi,'i4')); q=bpy.data.objects.new('tmp',m); sc.collection.objects.link(q); q.visible_diffuse=q.visible_glossy=q.visible_transmission=q.visible_shadow=q.visible_volume_scatter=False; return q,m
    def bakeshell(Q_,lt,mi,names,spp):
        q,m=shell(Q_,lt,mi,names); nL=len(Q_); cc=m.color_attributes.new('L','FLOAT_COLOR','POINT'); m.color_attributes.active_color=cc; sel(q); c.samples=spp; a=_lit(lambda:bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'),lambda:_get(cc,nL)).reshape(-1,4)[:,:3].astype('f8')
        if SPLIT: sunonly(1); c.samples=max(16,spp//3); bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); sunonly(0); a=np.maximum(a-_get(cc,nL).reshape(-1,4)[:,:3],0)
        bpy.data.objects.remove(q); bpy.data.meshes.remove(m); return litout.heal(Q_,a)
    def trims(LT):   # corner light for many shapes in one go: starting the renderer costs more than the light itself
        by=defaultdict(list); [by[spp].append((n,o)) for n,o,spp in LT]
        for spp,G in by.items():
            D=[]; names=sorted({n for n,_ in G})
            for n,o in G:
                me=o.data; nL=len(me.loops); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(nL,'i4'); me.loops.foreach_get('vertex_index',vi); ls=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_start',ls); lt=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_total',lt); fn=np.empty(len(me.polygons)*3,'f4'); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); fi=np.repeat(np.arange(len(ls)),lt)
                if not nL: continue
                P=co[vi]; ce=np.zeros((len(ls),3)); np.add.at(ce,fi,P); ce/=lt[:,None]; ar=np.empty(len(ls),'f4'); me.polygons.foreach_get('area',ar); D.append(dict(n=n,me=me,nL=nL,ls=ls,lt=lt,fn=fn,fi=fi,P=P,ce=ce,ar=ar))
            if not D: continue
            A_=bakeshell(np.concatenate([d['P']+(d['ce'][d['fi']]-d['P'])*.30+d['fn'][d['fi']]*.006 for d in D]),np.concatenate([d['lt'] for d in D]),np.concatenate([np.full(len(d['lt']),names.index(d['n'])) for d in D]),names,spp); at=0
            # corners can sit underneath raised trim: measure dark faces again nearer the middle, clear of it
            QQ=[]; LL=[]; MI=[]
            for d in D:
                a=d['a']=A_[at:at+d['nL']]; at+=d['nL']; k=len(d['ls']); fm=np.zeros(k); np.maximum.at(fm,d['fi'],a.max(1)); lo=np.full(k,9.); np.minimum.at(lo,d['fi'],a.max(1)); med=float(np.median(fm)); dk=np.where(((lo<.4*fm)|(fm<.35*med))&(d['ar']>.02))[0]
                d['m']=np.isin(d['fi'],dk); f=d['fi'][d['m']]; p=d['P'][d['m']]
                for w_ in(.62,.93):
                    if len(dk): QQ.append(p+(d['ce'][f]-p)*w_+d['fn'][f]*.006); LL.append(d['lt'][dk]); MI.append(np.full(len(dk),names.index(d['n'])))
            if QQ:
                g=bakeshell(np.concatenate(QQ),np.concatenate(LL),np.concatenate(MI),names,spp); at=0
                for d in D:
                    k=int(d['m'].sum())
                    if not k: continue
                    g0,g1=g[at:at+k],g[at+k:at+2*k]; at+=2*k; best=np.maximum(g0,g1*.9); a=d['a']; w=a[d['m']]; a[d['m']]=np.where(w.max(1,keepdims=True)<.55*best.max(1,keepdims=True),best*.92,w)
            for d in D:
                me,nL,P,fi,a=d['me'],d['nL'],d['P'],d['fi'],d['a']; cn=np.empty(nL*3,'f4'); me.corner_normals.foreach_get('vector',cn); kn=np.round(cn.reshape(-1,3)*30).astype(int); key=np.c_[np.round(P*200).astype(int),kn]; _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); s_=np.zeros((inv.max()+1,3)); n_=np.zeros(inv.max()+1); np.add.at(s_,inv,a); np.add.at(n_,inv,1); a=(s_/n_[:,None])[inv]; fm=np.zeros((len(d['ls']),3)); np.maximum.at(fm,fi,a); a=np.maximum(a,np.minimum(.42*fm[fi],.9*np.median(fm)+.02))
                L_=me.color_attributes.new('L','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=L_; litout.put(me,L_,np.c_[np.sqrt(np.clip(a/K_,0,1)),np.ones(nL)].astype('f4').ravel())
            print('TRIM',len(D),'shapes',sum(d['nL'] for d in D),'corners',spp,'samples',round(time.time()-t0),'s, mean',round(float(np.mean([d['a'].mean() for d in D])),3),flush=True)
    SPP=lambda n:max(24,int(M[n]['web'].get('spp',260)*Q))
    def show(far):
        for nm,(X,n,o) in IM.items(): o.hide_render=('~' in nm)!=far and (not far or nm.replace('~','').split('__')[0] in {k.split('~')[0] for k in IM if '~' in k})
    show(False); trims([(n,o,SPP(n)) for n,o in TR]+[(n,o,SPP(n)) for nm,(X,n,o) in IM.items() if '~' not in nm and not M[n]['emit']])
    if any('~' in nm for nm in IM): show(True); trims([(n,o,SPP(n)) for nm,(X,n,o) in IM.items() if '~' in nm and not M[n]['emit']])   # light the plain distant shapes with the detailed ones taken away, or they sit in the dark inside them
    for nm,(X,n,o) in IM.items(): o.hide_render='~' in nm
    IJ=probe_light(sc,sel,c,Q,K_) if INST else {}
    k=1.
    if BIG:
        nm=[o.name[:-2] for o in BIG]; 
        if len(BIG)>1: sel(*BIG); bpy.ops.object.join()
        o=bpy.context.view_layer.objects.active if len(BIG)>1 else BIG[0]; o.name='LMAP'; sel(o); me=o.data; uv=me.uv_layers.new(name='LM'); me.uv_layers.active=uv; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0016,correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT'); r=int(res*(1 if Q>=.5 else .5)); im=bpy.data.images.new('lm',r,r,float_buffer=True,alpha=True)
        for m in me.materials:
            nt=m.node_tree; nd=nt.nodes.new('ShaderNodeTexImage'); nd.image=im; nt.nodes.active=nd; uq=nt.nodes.new('ShaderNodeUVMap'); uq.uv_map='UVMap'
            for t in list(nt.nodes):
                if t.type=='TEX_IMAGE' and t!=nd: nt.links.new(uq.outputs[0],t.inputs[0])
                if t.type=='NORMAL_MAP': [nt.links.remove(l) for l in list(t.outputs[0].links)]
        c.samples=max(16,int(320*Q)); a=_lit(lambda:bpy.ops.object.bake(type='DIFFUSE',margin=5,target='IMAGE_TEXTURES'),lambda:_px(im,r),9)
        if SPLIT: sunonly(1); c.samples=max(16,int(120*Q)); bpy.ops.object.bake(type='DIFFUSE',margin=5,target='IMAGE_TEXTURES'); sunonly(0); a2=np.empty(r*r*4,'f4'); im.pixels.foreach_get(a2); a.reshape(-1,4)[:,:3]=np.maximum(a.reshape(-1,4)[:,:3]-a2.reshape(-1,4)[:,:3],0)
        np.save(RAW+'/lm.npy',a.reshape(r,r,4)[::-1].astype('f2')); print('LIGHTMAP',r,len(me.polygons),round(time.time()-t0),flush=True)
    EX=[]
    for n,o in TR: o.data.materials.clear(); o.data.materials.append(bpy.data.materials.new('t_'+n)); EX.append(o)
    for o in EM: n=o.name; o.data.materials.clear(); o.data.materials.append(bpy.data.materials.new('e_'+n)); EX.append(o)
    if BIG:
        o=O['LMAP']; 
        for i,m in enumerate(list(o.data.materials)): o.data.materials[i]=bpy.data.materials.new('m_'+m.name)
        EX.append(o)
    for nm,(X,n,o) in IM.items(): o.data.transform(X.inverted()); o.hide_render=False; o.data.materials.clear(); o.data.materials.append(bpy.data.materials.new(('e_' if M[n]['emit'] else 't_')+n)); EX.append(o)
    if SOLID:
        V=[];Fc=[]
        for x0,x1,y0,y1,z0,z1,(px,py,pz,dg) in SOLID:
            a=math.radians(dg); b0=len(V); V+=[(px+x*math.cos(a)-y*math.sin(a),py+x*math.sin(a)+y*math.cos(a),pz+z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; Fc+=[tuple(b0+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
        me=bpy.data.meshes.new('solid'); me.from_pydata(V,[],Fc); me.materials.append(bpy.data.materials.new('c_solid')); o=bpy.data.objects.new('SOLID',me); sc.collection.objects.link(o); EX.append(o)
    for o in EX: o.scale=(.3048,)*3
    litout.export(sel,EX,RAW+'/room.glb')
    json.dump(dict(mats={n:dict(col=s['col'],rough=s['rough'],metal=s['metal'],tex=s['tex'],nrm=s['nrm'],ns=s['ns'],emit=s['emit'],alpha=s['alpha'],two=s['two'],**s['web']) for n,s in M.items() if n in OB or any(q[1]==n for q in PR)},inst=IJ,swing=DOORS,portals=PORTALS,nav=NAV,probes=[list(p) for p in probe],exposure=exposure,**(extra or {})),open(RAW+'/room.json','w')); print('DONE',round(time.time()-t0),flush=True)

def solid(name,boxes):
    """boxes round a repeated shape, for walking and clicking: every placement gets them"""
    for p in INST[name]: SOLID.extend([(*b,p) for b in boxes])
def probe_light(sc,sel,c,Q,K):
    """how bright each repeated piece stands compared with the first: little cards over and round it"""
    V=[];F=[];own=[]; J={n:[] for n in INST}
    for n,PL in INST.items():
        P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]=='i_'+n]); lo,hi=P.min(0),P.max(0); up=hi[2]+PL[0][2]<9; s=.12
        for i,p in enumerate(PL):
            a=math.radians(p[3]); at=lambda x,y,z:(p[0]+x*math.cos(a)-y*math.sin(a),p[1]+x*math.sin(a)+y*math.cos(a),p[2]+z); m=(lo+hi)/2; zt=hi[2]+.06 if up else lo[2]-.06
            for x,y in((m[0],m[1]),(m[0]*.4+lo[0]*.6,m[1]),(m[0]*.4+hi[0]*.6,m[1])): b=len(V); q=[(x-s,y-s),(x+s,y-s),(x+s,y+s),(x-s,y+s)]; V+=[at(*r,zt) for r in(q if up else q[::-1])]; F.append((b,b+1,b+2,b+3)); own.append((n,i))
            zz=lo[2]+(hi[2]-lo[2])*.72
            for d in range(4):
                t=d*math.pi/2; e=(hi[0]-m[0]+.05 if d%2==0 else hi[1]-m[1]+.05); X,Y=m[0]+math.cos(t)*e,m[1]+math.sin(t)*e; tx,ty=-math.sin(t)*s,math.cos(t)*s; b=len(V); V+=[at(X-tx,Y-ty,zz-s),at(X+tx,Y+ty,zz-s),at(X+tx,Y+ty,zz+s),at(X-tx,Y-ty,zz+s)]; F.append((b,b+1,b+2,b+3)); own.append((n,i))
    m=bpy.data.meshes.new('pl'); m.from_pydata(V,[],F); mt=bpy.data.materials.new('pl'); mt.use_nodes=True; m.materials.append(mt); q=bpy.data.objects.new('pl',m); sc.collection.objects.link(q); cc=m.color_attributes.new('L','FLOAT_COLOR','POINT'); m.color_attributes.active_color=cc; sel(q); c.samples=max(64,int(400*Q)); bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); a=np.empty(len(V)*4,'f4'); cc.data.foreach_get('color',a); a=a.reshape(-1,4)[:,:3].reshape(-1,4,3).mean(1); bpy.data.objects.remove(q); S=defaultdict(list)
    for o,v in zip(own,a): S[o].append(v)
    for n,PL in INST.items():
        L=np.array([np.mean(S[(n,i)],0) for i in range(len(PL))]); r=np.sqrt(np.clip(L/np.maximum(L[0],1e-4),.05,6.)); print('PROBE',n,len(PL),r.mean(1).min().round(2),r.mean(1).max().round(2),flush=True); J[n]=[[*(round(float(v),3) for v in p[:3]),round(float(p[3]),1),*(round(float(v),3) for v in x)] for p,x in zip(PL,r)]
    return J
