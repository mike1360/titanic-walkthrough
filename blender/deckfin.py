"""Second half of deckkit.py: turns what was drawn into meshes, lays out one lightmap for the whole section, lights everything and writes raw/<section>/.
Every wall and every piece of floor or ceiling is one patch in the lightmap, so there are no seams between boards of the same wall."""
import os,json,math,time,random
import numpy as np, bpy, bmesh
import litout
from mathutils import Vector,Matrix
import geo,kit
from geo import *
from kit import M,INST,LIGHTS,SOLID,KEEP,DOORS,PORTALS,HERE,K_,_material,orient
PADPX=2; CELL=8.; SPOTS=5   # SPOTS: in how many places each repeated piece is measured
def cards(sc,sel,c,Q):
    """light over and round every placing of every piece: three little cards on top, four at the sides"""
    V=[];F=[];own=[]
    for n,PL in INST.items():
        P=np.concatenate([np.concatenate(a['v']) for k,a in ACC.items() if k[0]=='i_'+n]); lo,hi=P.min(0),P.max(0); m=(lo+hi)/2; up=hi[2]+PL[0][2]<7.6; s=min(.12,(hi[0]-lo[0])*.3+.01)
        for i,p in enumerate(PL):
            a=math.radians(p[3]); ca,sa=math.cos(a),math.sin(a); at=lambda x,y,z:(p[0]+x*ca-y*sa,p[1]+x*sa+y*ca,p[2]+z); zt=hi[2]+.06 if up else lo[2]-.06
            for x,y in((m[0],m[1]),(m[0]*.4+lo[0]*.6,m[1]),(m[0]*.4+hi[0]*.6,m[1])): b=len(V); q=[(x-s,y-s),(x+s,y-s),(x+s,y+s),(x-s,y+s)]; V+=[at(*r,zt) for r in(q if up else q[::-1])]; F.append((b,b+1,b+2,b+3)); own.append((n,i))
            zz=lo[2]+(hi[2]-lo[2])*.72
            for d in range(4):
                t=d*math.pi/2; e=(hi[0]-m[0]+.05 if d%2==0 else hi[1]-m[1]+.05); X,Y=m[0]+math.cos(t)*e,m[1]+math.sin(t)*e; tx,ty=-math.sin(t)*s,math.cos(t)*s; b=len(V); V+=[at(X-tx,Y-ty,zz-s),at(X+tx,Y+ty,zz-s),at(X+tx,Y+ty,zz+s),at(X-tx,Y-ty,zz+s)]; F.append((b,b+1,b+2,b+3)); own.append((n,i))
    m=bpy.data.meshes.new('pl'); m.from_pydata(V,[],F); mt=bpy.data.materials.new('pl'); mt.use_nodes=True; m.materials.append(mt); q=bpy.data.objects.new('pl',m); sc.collection.objects.link(q); cc=m.color_attributes.new('L','FLOAT_COLOR','POINT'); m.color_attributes.active_color=cc; sel(q); c.samples=max(64,int(400*Q)); bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); a=np.empty(len(V)*4,'f4'); cc.data.foreach_get('color',a); a=a.reshape(-1,4)[:,:3].reshape(-1,4,3).mean(1).astype('f8'); bpy.data.objects.remove(q); O={}; k=0
    for n,PL in INST.items(): O[n]=a[k:k+7*len(PL)].reshape(len(PL),7,3); k+=7*len(PL)
    return O
def spots(C):
    """C: cards of one piece. How bright each placing is where it can be seen, and the few placings that between them show every side in the open"""
    l=C.mean(2); o=np.argsort(-l,1); B=np.array([C[i][o[i][:5]].mean(0) for i in range(len(C))]); b=B.mean(1)+1e-6; op=l>.4*b[:,None]; op[b<.25*np.median(b)]=False; seen=np.zeros(7); pick=[]
    for _ in range(min(SPOTS,len(C))): sc=[-1 if i in pick else float((op[i]/(1+seen)).sum())+.2*min(1.,b[i]/np.median(b)) for i in range(len(C))]; i=int(np.argmax(sc)); pick.append(i); seen+=op[i]
    return B,pick
def newell(P): Q=np.roll(P,-1,0); return np.array([((P[:,1]-Q[:,1])*(P[:,2]+Q[:,2])).sum(),((P[:,2]-Q[:,2])*(P[:,0]+Q[:,0])).sum(),((P[:,0]-Q[:,0])*(P[:,1]+Q[:,1])).sum()])/2
def raster(p,W,H):
    """cells whose middle lies in polygon p (feet) on a W by H feet patch"""
    x0,y0=np.maximum(np.floor(p.min(0)*CELL).astype(int),0); x1=min(int(math.ceil(p[:,0].max()*CELL)),int(W*CELL)+2); y1=min(int(math.ceil(p[:,1].max()*CELL)),int(H*CELL)+2)
    if x1<=x0 or y1<=y0: return None
    X,Y=np.meshgrid((np.arange(x0,x1)+.5)/CELL,(np.arange(y0,y1)+.5)/CELL); I=np.zeros(X.shape,bool); q=np.roll(p,-1,0)
    for (a,b),(c,d) in zip(p,q):
        if abs(b-d)<1e-9: continue
        I^=((b>Y)!=(d>Y))&(X<(c-a)*(Y-b)/(d-b)+a)
    return (slice(y0,y1),slice(x0,x1)),I
def layout(R,parts,FR):
    """parts: list of (key, mat, piece index, points nx3). Returns uv in 0..1 for each, and the patches in pixels"""
    by={}; CH=[]   # patch: [w,h,[(part number, 2d points)]]
    for n,(key,m,P) in enumerate(parts): by.setdefault(key if key in FR else ('one',n),[]).append(n)
    def own(n,uv): uv=uv-uv.min(0); CH.append([*uv.max(0),[(n,uv)]])
    for key,L in by.items():
        f=FR.get(key)
        if f is None:
            for n in L:
                P=parts[n][2]; e=P[np.argmax(np.linalg.norm(np.roll(P,-1,0)-P,axis=1))]; N=newell(P); N/=np.linalg.norm(N)+1e-9; d=np.roll(P,-1,0)-P; a=d[np.argmax(np.linalg.norm(d,axis=1))]; a=a/np.linalg.norm(a); own(n,np.c_[(P-e)@a,(P-e)@np.cross(N,a)])
        elif f[0]=='flat': x0,y0,x1,y1=f[1]; CH.append([x1-x0,y1-y0,[(n,parts[n][2][:,:2]-(x0,y0)) for n in L]])
        else:
            _,o,t,nn,l,h=f; G=np.zeros((int(h*CELL)+3,int(l*CELL)+3),bool); C=[l,h,[]]; A=sorted(((float(np.linalg.norm(newell(parts[n][2]))),n) for n in L),reverse=True)
            for ar,n in A:
                P=parts[n][2]; N=newell(P); N/=np.linalg.norm(N)+1e-9; u=np.c_[(P[:,0]-o[0])*t[0]+(P[:,1]-o[1])*t[1],P[:,2]]
                if N[0]*nn[0]+N[1]*nn[1]<.9 or u.min()<-.02 or u[:,0].max()>l+.02 or u[:,1].max()>h+.02: d=np.roll(P,-1,0)-P; a=d[np.argmax(np.linalg.norm(d,axis=1))]; a=a/np.linalg.norm(a); own(n,np.c_[(P-P[0])@a,(P-P[0])@np.cross(N,a)]); continue
                q=raster(u,l,h)
                if q is None: own(n,u); continue
                s,I=q; I=I[:G[s].shape[0],:G[s].shape[1]]; k=(G[s]&I).sum()
                if k>.08*max(I.sum(),1): own(n,u); continue
                G[s]|=I; C[2].append((n,np.clip(u,0,(l,h))))
            if C[2]: CH.append(C)
    for c in CH:   # lie long patches down
        if c[1]>c[0]: c[2]=[(n,np.c_[uv[:,1],c[0]-uv[:,0]]) for n,uv in c[2]]; c[0],c[1]=c[1],c[0]
    W=np.array([c[0] for c in CH]); H=np.array([c[1] for c in CH]); o=np.lexsort((-W,-H))
    def fit(s,put=None):
        w=np.ceil(W*s).astype(int)+2*PADPX+1; h=np.ceil(H*s).astype(int)+2*PADPX+1
        if w.max()>R: return False
        sh=[]; y=0   # shelves: [y,height,next x]
        for i in o:
            for z in sh:
                if z[1]>=h[i] and z[2]+w[i]<=R and (h[i]>.5*z[1] or z[1]<14): break
            else:
                if y+h[i]>R: return False
                z=[y,h[i],0]; sh.append(z); y+=h[i]
            if put is not None: put[i]=(z[2],z[0],w[i],h[i])
            z[2]+=w[i]
        return True
    lo,hi=1.,16.
    if fit(hi): lo=hi
    else:
        for _ in range(16): m=(lo+hi)/2; lo,hi=(m,hi) if fit(m) else (lo,m)
    put={}; assert fit(lo,put); UV={}
    for i,c in enumerate(CH):
        x,y,_,_=put[i]
        for n,uv in c[2]: UV[n]=(uv*lo+(x+PADPX+.5,y+PADPX+.5))/R
    a=sum(c[0]*c[1] for c in CH); print('LAYOUT',len(parts),'faces in',len(CH),'patches',round(lo,2),'points per foot',round(a),'sq ft, filled',round(a*lo*lo/R/R,2)); return UV,[[int(v) for v in put[i]] for i in range(len(CH))],lo
def run(C):
    SEC,MODE,Q,ONLY,J,FR,EYES,NR,T0=(C[k] for k in 'SEC MODE Q ONLY J FR EYES NR T0'.split()); say=lambda *a:print(*a,round(time.time()-T0),flush=True); RID=geo.RID; rm=lambda c:RID[c][0] if isinstance(RID[c],tuple) else RID[c]
    orient(EYES,700); say('ORIENTED')
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; T=HERE+'/tex/'; sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; c=sc.cycles; c.device='GPU'; c.max_bounces=7; c.diffuse_bounces=5; c.transparent_max_bounces=12; c.sample_clamp_indirect=5; c.use_denoising=True
    mats={}; IMG={}
    def matof(n):
        if n not in mats: mats[n]=_material(n,T)
        return mats[n]
    def mesh(n,V,F,UV,G=None,LM=None):
        me=bpy.data.meshes.new(n); me.from_pydata(np.asarray(V).tolist(),[],F); q=me.uv_layers.new(name='UVMap'); q.data.foreach_set('uv',np.array([x for f in UV for x in f],'f4').ravel())
        if G is not None:
            q=me.uv_layers.new(name='LM');
            if LM is not None: q.data.foreach_set('uv',np.asarray(LM,'f4').ravel())
            q=me.uv_layers.new(name='GRP'); L=np.array([len(f) for f in F]); g=np.repeat((np.asarray(G)+.5)/2048,L); q.data.foreach_set('uv',np.c_[g,np.full(len(g),.5)].astype('f4').ravel())
        return me
    parts=[]; back=[]; TR=[]; EM=[]; PR=[]; tot=0; used=set()
    for (g,mn),A in list(ACC.items()):
        V=np.concatenate(A['v'])
        if g.startswith('i_'):
            me=mesh(mn,V,A['f'],A['uv']); me.materials.append(matof(mn)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(M[mn]['web'].get('sharp',38))); me.validate(); PL=INST[g[2:].rstrip('~')]
            if PL: PR.append((g[2:],mn,me)); used.add(mn)
            continue
        R_=[rm(k) for k in A['c']]; keep=[]
        if M[mn]['lm'] and not M[mn]['emit']:
            for i,f in enumerate(A['f']):
                P=V[list(f)]; key=RID[A['c'][i]]; key=key if isinstance(key,tuple) else (key,); ar=float(np.linalg.norm(newell(P))); el=np.linalg.norm(np.roll(P,-1,0)-P,axis=1); ff=len(key)==3
                if ff or (ar>.9 and el.min()>.3 and ar/el.max()>.28): parts.append((key,mn,P)); back.append((A['uv'][i],R_[i]))
                else: keep.append(i)
        else: keep=list(range(len(A['f'])))
        if keep:
            me=mesh(mn,V,[A['f'][i] for i in keep],[A['uv'][i] for i in keep],[R_[i] for i in keep]); me.materials.append(matof(mn)); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(M[mn]['web'].get('sharp',38))); me.validate(); o=bpy.data.objects.new(mn,me); sc.collection.objects.link(o); used.add(mn)
            (EM if M[mn]['emit'] and not M[mn]['web'].get('lit') else TR).append((mn,o)); tot+=sum(len(A['f'][i])-2 for i in keep)
    RES=int((C.get('RES') or 4096)*(1 if Q>=.25 else .5)); UV,PATCH,DENS=layout(RES,parts,FR)
    ml=sorted({p[1] for p in parts}); used|=set(ml); V=np.concatenate([p[2] for p in parts]); F=[]; k=0
    for p in parts: F.append(tuple(range(k,k+len(p[2])))); k+=len(p[2])
    me=mesh('LMAP',V,F,[b[0] for b in back],[b[1] for b in back],np.concatenate([UV[i] for i in range(len(parts))])); [me.materials.append(matof(m)) for m in ml]; me.polygons.foreach_set('material_index',[ml.index(p[1]) for p in parts]); big=bpy.data.objects.new('LMAP',me); sc.collection.objects.link(big); tot+=sum(len(f)-2 for f in F)
    NEAR,DIST=_dups(PR,sc)   # every placing stands in the scene; the simplified shapes stay hidden until their own light is measured
    say('MESHES',tot,'triangles in the walls',sum(sum(len(f.vertices)-2 for f in m.polygons)*len(INST[n]) for n,_,m in PR if not n.endswith('~')),'in placed pieces')
    for i,(kd,x,y,z,e,col,r,kw) in enumerate(LIGHTS):
        l=bpy.data.lights.new(f'l{i}',kd); l.energy=e; l.color=col
        if kd=='AREA': l.shape='RECTANGLE'; l.size=r; l.size_y=kw.get('h',r)
        else: l.shadow_soft_size=r
        q=bpy.data.objects.new(f'l{i}',l); q.location=(x,y,z); sc.collection.objects.link(q)
        if 'to' in kw: q.rotation_euler=(Vector(kw['to'])-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler()
    w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.62,.72,.82,1); bg.inputs[1].default_value=.25
    if MODE=='view':
        c.samples=int(40+140*Q); sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=math.log2(1/.76)-.1; sc.render.image_settings.file_format='JPEG'
        for n in ONLY or [r['n'] for r in J['rooms'] if r['n']][:3]:
            n,_,to=n.partition('>'); ri=next((i for i,r in enumerate(J['rooms']) if r['n']==n),None); ri=int(n[1:]) if ri is None and n[0]=='#' else ri
            if ri is None: print('no room',n); continue
            r=J['rooms'][ri]; P=[q for q in r['p']]; cx,cy=sum(q[0] for q in P)/len(P),sum(q[1] for q in P)/len(P)
            if to: tx,ty,fx,fy=map(float,to.split('/')); f=(fx,fy,5.3); a=(tx,ty,3.6)
            else:
                best=max(((x,y) for x,y in P),key=lambda q:math.hypot(q[0]-cx,q[1]-cy)+random.random()*.01); dg=bpy.context.evaluated_depsgraph_get()
                def clear(q):   # not inside a bed or a cupboard
                    for k in range(12):
                        v=Vector((math.cos(k*.5236),math.sin(k*.5236),-.15 if k%2 else .05)).normalized(); hit,loc,no,*_=sc.ray_cast(dg,Vector(q),v)
                        if hit and (no.dot(v)>0 or (loc-Vector(q)).length<.45): return False
                    return True
                f=next((q for b in sorted(P,key=lambda q:-math.hypot(q[0]-cx,q[1]-cy)) for s_ in(1.5,2.4,3.4) for q in[(b[0]+(cx-b[0])*min(.9,s_/max(.1,math.hypot(b[0]-cx,b[1]-cy))),b[1]+(cy-b[1])*min(.9,s_/max(.1,math.hypot(b[0]-cx,b[1]-cy))),5.6)] if clear(q)),(cx,cy,5.6)); best=min(P,key=lambda q:math.hypot(q[0]-f[0],q[1]-f[1])); a=(cx+(cx-best[0])*.5,cy+(cy-best[1])*.5,3.)
            cd=bpy.data.cameras.new(n); cd.angle=math.radians(78); cd.clip_start=.1; cd.clip_end=3000; q=bpy.data.objects.new(n,cd); q.location=f; q.rotation_euler=(Vector(a)-Vector(f)).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(q); sc.camera=q; sc.render.resolution_x,sc.render.resolution_y=(1200,800); sc.render.filepath=f'{HERE}/out/{SEC}_{n.replace("#","r")}.jpg'; bpy.ops.render.render(write_still=True); say('VIEW',n,r['k'])
        return
    RAW=f'{HERE}/raw/{SEC}'; os.makedirs(RAW,exist_ok=True); OUT=f"{HERE}/../web_next/{os.environ.get('PUB','public')}/{SEC}"; os.makedirs(OUT,exist_ok=True)
    # reflections: one picture for each family of rooms, taken in a good example of it
    cd=bpy.data.cameras.new('pano'); cd.type='PANO'; cd.panorama_type='EQUIRECTANGULAR'; cd.clip_end=3000; co=bpy.data.objects.new('pano',cd); sc.collection.objects.link(co); co.rotation_euler=(math.pi/2,0,-math.pi/2); sc.camera=co; c.samples=int(160*Q)+12; sc.render.image_settings.file_format='HDR'; ev={}; PROBE=[]
    ar=lambda r:sum(abs((b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0]))/2 for f in r['fl'] for a,b,d in f['t'])
    for e in sorted({r['env'] for r in J['rooms']}):
        L=sorted((r for r in J['rooms'] if r['env']==e),key=ar); r=L[int(len(L)*.6)]; ev[e]=len(PROBE); PROBE.append([*r['eye'],4.9]); sc.render.resolution_x,sc.render.resolution_y=(1024,512) if e==0 else (512,256); co.location=PROBE[-1]; sc.render.filepath=f'{OUT}/env{ev[e]}.hdr'; bpy.ops.render.render(write_still=True)
    say('REFLECTIONS',len(PROBE))
    b=sc.render.bake; b.use_pass_direct=b.use_pass_indirect=True; b.use_pass_color=False; b.margin=PADPX+1; b.use_clear=True; sel=lambda *a:([o.select_set(False) for o in sc.objects],[o.select_set(True) for o in a],setattr(bpy.context.view_layer.objects,'active',a[0]))
    # small things: light at every corner
    def fine(me,cut,n=5):
        bm=bmesh.new(); bm.from_mesh(me)
        for _ in range(n):
            L=[e for e in bm.edges if e.calc_length()>cut]
            if not L: break
            bmesh.ops.subdivide_edges(bm,edges=L,cuts=1,use_grid_fill=True)
        bm.to_mesh(me); bm.free()
    lit=[(n,o) for n,o in TR if not M[n]['web'].get('noexport') and not M[n]['web'].get('clear')]; glass=[(n,o) for n,o in TR if M[n]['web'].get('clear')]
    for n,o in lit: fine(o.data,M[n]['web'].get('cut',1.3))
    for nm,n,me in PR:
        if not M[n]['emit']: fine(me,M[n]['web'].get('cut',1.3),4)
    from mathutils.kdtree import KDTree
    def calm(P,N,a,R=1.05,most=26):
        """takes the grain out of light measured at corners: each corner is averaged with others near it that face the same way, less so where the light really changes"""
        key=np.c_[np.round(P*50),np.round(N*8)].astype(int); _,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); m=len(ix)
        if m<4 or m>400000: return a
        cnt=np.bincount(inv).astype(float); A=np.stack([np.bincount(inv,a[:,j]) for j in range(3)],1)/cnt[:,None]; Q_=P[ix]; W=N[ix]; T=KDTree(m); [T.insert((q[0]+w[0]*6,q[1]+w[1]*6,q[2]+w[2]*6),i) for i,(q,w) in enumerate(zip(Q_.tolist(),W.tolist()))]; T.balance(); O=A.copy(); l=A.mean(1)+1e-5; S_=(Q_+W*6).tolist()   # faces that look another way are six feet off in this space
        for i in range(m):
            z=T.find_n(S_[i],most); jj=[]; ww=[]
            for _,j,r_ in z:
                if r_<R: jj.append(j); ww.append(math.exp(-(r_/(R*.55))**2-(math.log(l[j]/l[i])/.38)**2)*cnt[j])
            ww=np.array(ww); O[i]=(A[jj]*ww[:,None]).sum(0)/ww.sum()
        return O[inv]
    def light(L,spp):
        """light at the corners of many meshes in one go. L: (material, mesh, where it stands or None)"""
        if not L: return []
        D=[]; MT={}; Qs=[]; Fs=[]; mi=[]; k=0
        for n,me,X in L:
            nL=len(me.loops); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(nL,'i4'); me.loops.foreach_get('vertex_index',vi); ls=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_start',ls); lt=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_total',lt); fn=np.empty(len(me.polygons)*3,'f4'); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); fi=np.repeat(np.arange(len(ls)),lt); ars=np.empty(len(ls),'f4'); me.polygons.foreach_get('area',ars)
            if X is not None: ca,sa=math.cos(X[3]),math.sin(X[3]); RT=np.array(((ca,sa,0),(-sa,ca,0),(0,0,1)),'f4'); co=co@RT+np.array(X[:3],'f4'); fn=fn@RT
            P=co[vi]; ce=np.zeros((len(ls),3)); np.add.at(ce,fi,P); ce/=lt[:,None]; D.append(dict(n=n,me=me,P=P,ce=ce,fn=fn,fi=fi,ls=ls,lt=lt,nL=nL,k=k,ar=ars)); Qs.append(P+(ce[fi]-P)*.30+fn[fi]*.006); Fs+=[tuple(range(k+x,k+x+y)) for x,y in zip(ls,lt)]; bc=M[n]['bakecol'] or M[n]['col']; mi+=[MT.setdefault(tuple(bc),len(MT))]*len(ls); k+=nL
        TM=[]
        for bc in MT: mt=bpy.data.materials.new('tmp'); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(*bc,1); TM.append(mt)
        def bake(V,F,mi,spp):
            m=bpy.data.meshes.new('tmp'); m.from_pydata(V.tolist(),[],F); [m.materials.append(t) for t in TM]; m.polygons.foreach_set('material_index',mi); q=bpy.data.objects.new('tmp',m); sc.collection.objects.link(q); cc=m.color_attributes.new('L','FLOAT_COLOR','POINT'); m.color_attributes.active_color=cc; sel(q); c.samples=spp; bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); a=np.empty(len(V)*4,'f4'); cc.data.foreach_get('color',a); bpy.data.objects.remove(q); bpy.data.meshes.remove(m); return litout.heal(V,a.reshape(-1,4)[:,:3].astype('f8'))
        a_=bake(np.concatenate(Qs),Fs,mi,spp); QQ=[]; FF=[]; m2=[]; dk_=[]; kk=0; pos=0
        for d in D:   # corners tucked under something raised: measure those faces again nearer the middle
            a=a_[d['k']:d['k']+d['nL']]; d['a']=a; ls,lt,fi=d['ls'],d['lt'],d['fi']; fm=np.zeros(len(ls)); np.maximum.at(fm,fi,a.max(1)); lo=np.full(len(ls),9.); np.minimum.at(lo,fi,a.max(1)); dk=np.where(((lo<.4*fm)|(fm<.35*float(np.median(fm))))&(d['ar']>.02))[0]; dk_.append(dk)
            for s in(.62,.93):
                for x in dk: r=slice(ls[x],ls[x]+lt[x]); QQ.append(d['P'][r]+(d['ce'][x]-d['P'][r])*s+d['fn'][x]*.006); FF.append(tuple(range(kk,kk+lt[x]))); kk+=lt[x]; m2.append(mi[pos+x])
            pos+=len(ls)
        if QQ: g_=bake(np.concatenate(QQ),FF,m2,spp)
        kk=0
        for d,dk in zip(D,dk_):
            a,ls,lt=d['a'],d['ls'],d['lt']
            if len(dk): n_=int(lt[dk].sum()); g=g_[kk:kk+2*n_].reshape(2,-1,3); kk+=2*n_; at=np.concatenate([np.arange(ls[x],ls[x]+lt[x]) for x in dk]); best=np.maximum(g[0],g[1]*.9); a[at]=np.where(a[at].max(1,keepdims=True)<.55*best.max(1,keepdims=True),best*.92,a[at])
        for d in D: d['a']=calm(d['P'],d['fn'][d['fi']],d['a'])
        say('LIGHT ON',len(L),'meshes',k,'corners, measured again',kk); return D
    def keep_(d,a,flat=False):
        """even out the corners that meet at one point, and write the light into the mesh"""
        me,ls,fi,nL=d['me'],d['ls'],d['fi'],d['nL']; co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); vi=np.empty(nL,'i4'); me.loops.foreach_get('vertex_index',vi); P=co.reshape(-1,3)[vi]; cn=np.empty(nL*3,'f4'); me.corner_normals.foreach_get('vector',cn); kn=np.round(cn.reshape(-1,3)*30).astype(int); key=np.c_[np.round(P*200).astype(int),kn]; _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); s_=np.zeros((inv.max()+1,3)); n_=np.zeros(inv.max()+1); np.add.at(s_,inv,a); np.add.at(n_,inv,1); a=(s_/n_[:,None])[inv]; fm=np.zeros((len(ls),3)); np.maximum.at(fm,fi,a); a=np.maximum(a,np.minimum(.42*fm[fi],.9*np.median(fm)+.02))
        if flat:   # on one flat board nothing gets darker than half its well lit part, so a pillow or a post in the way leaves a shadow and no black stripe
            _,pl=np.unique(np.c_[np.round(d['fn']*16),np.round((d['fn']*d['ce']).sum(1)*12)].astype(int),axis=0,return_inverse=True); pl=pl.ravel(); ar=np.bincount(pl,d['ar']); nf=np.bincount(pl); o=np.argsort(pl[fi],kind='stable'); st=np.r_[0,np.cumsum(np.bincount(pl[fi]))]
            for p in np.where((ar>.12)&(nf>2))[0]: q=o[st[p]:st[p+1]]; a[q]=np.maximum(a[q],.5*np.percentile(a[q],65,axis=0))
        z=me.color_attributes.new('L','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=z; litout.put(me,z,np.c_[np.sqrt(np.clip(a/K_,0,1)),np.ones(nL)].astype('f4').ravel())
    spp=max(24,int(260*Q)); [keep_(d,d['a']) for d in light([(n,o.data,None) for n,o in lit],spp)]
    CD=cards(sc,sel,c,Q) if INST else {}; SPT={n:spots(a) for n,a in CD.items()}; REF={n:np.maximum(np.median(B,0),1e-3) for n,(B,_) in SPT.items()}; IJ={n:[[*(round(float(v),3) for v in p[:3]),round(float(p[3]),1),*(round(float(v),3) for v in np.sqrt(np.clip(b/REF[n],.05,6.)))] for p,b in zip(INST[n],SPT[n][0])] for n in INST}; say('PLACINGS',sum(len(v) for v in IJ.values()))
    def pieces(L):
        """a repeated piece is measured in several of its places; every corner keeps the brighter half, so a side that is hidden in one place is not black in the others"""
        G={}
        for k in range(SPOTS):
            T_=[(nm,n,me,SPT[nm.rstrip('~')][1][k]) for nm,n,me in L if k<len(SPT[nm.rstrip('~')][1])]
            for (nm,n,me,i),d in zip(T_,light([(n,me,(*INST[nm.rstrip('~')][i][:3],math.radians(INST[nm.rstrip('~')][i][3]))) for nm,n,me,i in T_],spp)): b=nm.rstrip('~'); G.setdefault((nm,n),[d,[]])[1].append(d['a']*(REF[b].mean()/max(SPT[b][0][i].mean(),1e-4)))
        for (nm,n),(d,A) in G.items(): A=np.array(A); o=np.argsort(-A.mean(2),0)[:(len(A)+1)//2]; keep_(d,np.take_along_axis(A,o[:,:,None],0).mean(0),True)
    pieces([p for p in PR if not p[0].endswith('~') and not M[p[1]]['emit']])
    if DIST:
        for nm,L in NEAR.items(): [setattr(q,'hide_render',nm in DIST) for q in L]
        for L in DIST.values(): [setattr(q,'hide_render',False) for q in L]
        pieces([p for p in PR if p[0].endswith('~') and not M[p[1]]['emit']])
        for L in NEAR.values(): [setattr(q,'hide_render',False) for q in L]
        for L in DIST.values(): [setattr(q,'hide_render',True) for q in L]
    say('PLACINGS LIT')
    # raised work on walls (boards, stiles, beads, casings, up to .17 ft proud) would hide the wall, and the wall's picture would be black under it. Light passes through it while the picture is made: so the picture shows the light that falls on the board, and packing (onwall.py) gives it to the board
    from mathutils.bvhtree import BVHTree
    PB=big.data.polygons; bt=BVHTree.FromPolygons([v.co[:] for v in big.data.vertices],[tuple(f.vertices) for f in PB]); VEN=[]
    for n,o in lit:
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); take=[]
        for f in bm.faces:
            q=f.calc_center_median()
            for loc,no,k,_ in bt.find_nearest_range(q,.24):
                w=PB[k].normal
                if abs(w.z)<.7 and f.normal.dot(w)>-.1 and all(-.03<(v.co-loc).dot(w)<.17 for v in f.verts): take.append(f.index); break
        if take:
            t_=set(take); m2=me.copy(); b2=bmesh.new(); b2.from_mesh(m2); b2.faces.ensure_lookup_table(); bmesh.ops.delete(b2,geom=[f for f in b2.faces if f.index not in t_],context='FACES'); b2.to_mesh(m2); b2.free(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.index in t_],context='FACES'); bm.to_mesh(me); q=bpy.data.objects.new('VEN_'+n,m2); sc.collection.objects.link(q); q.hide_render=True; VEN.append((n,q,len(take)))
            for z_ in(me,m2):
                if len(z_.loops): L_=np.empty(len(z_.loops)*4,'f4'); z_.color_attributes['L'].data.foreach_get('color',L_); litout.KEEP[z_.name]=L_
                else: litout.KEEP.pop(z_.name,None)
        bm.free()
    old=np.empty(len(big.data.polygons),'i4'); big.data.polygons.foreach_get('material_index',old)
    if VEN:   # while the light is made, the wall under a veneer has the veneer's colour, so the room is not too bright or too pale
        vv=[]; vf=[]; vo=[]
        for i,(n,q,_) in enumerate(VEN): k=len(vv); vv+=[v.co[:] for v in q.data.vertices]; vf+=[tuple(k+j for j in f.vertices) for f in q.data.polygons]; vo+=[i]*len(q.data.polygons)
        vt=BVHTree.FromPolygons(vv,vf); new=old.copy(); base=len(big.data.materials); [big.data.materials.append(matof(n)) for n,*_ in VEN]
        for f in big.data.polygons:
            c_=f.center; P_=[c_]+[c_+(big.data.vertices[j].co-c_)*r for j in f.vertices for r in(.45,.85)]; H_=[vt.ray_cast(x-f.normal*.002,f.normal,.17) for x in P_]; H_=[vo[h[2]] for h in H_ if h[0] is not None]
            if len(H_)*2>=len(P_): new[f.index]=base+max(set(H_),key=H_.count)
        big.data.polygons.foreach_set('material_index',new); big.data.update()
    lit=[(n,o) for n,o in lit if len(o.data.polygons)]; say('VENEERS',sum(k for *_,k in VEN),'faces of',[n for n,*_ in VEN][:12])
    # large surfaces
    sel(big); me=big.data; me.uv_layers.active=me.uv_layers['LM']; im=bpy.data.images.new('lm',RES,RES,float_buffer=True,alpha=True)
    for m in me.materials:
        nt=m.node_tree; nd=nt.nodes.new('ShaderNodeTexImage'); nd.image=im; nt.nodes.active=nd; uq=nt.nodes.new('ShaderNodeUVMap'); uq.uv_map='UVMap'
        for t in list(nt.nodes):
            if t.type=='TEX_IMAGE' and t!=nd: nt.links.new(uq.outputs[0],t.inputs[0])
            if t.type=='NORMAL_MAP': [nt.links.remove(l) for l in list(t.outputs[0].links)]
    c.samples=max(16,int(320*Q)); bpy.ops.object.bake(type='DIFFUSE',margin=PADPX+1,target='IMAGE_TEXTURES'); a=np.empty(RES*RES*4,'f4'); im.pixels.foreach_get(a); np.save(RAW+'/lm.npy',a.reshape(RES,RES,4)[::-1].astype('f2')); json.dump(dict(res=RES,dens=DENS,pad=PADPX,patch=PATCH),open(RAW+'/patches.json','w')); say('LIGHTMAP',RES)
    if VEN: big.data.polygons.foreach_set('material_index',old); [big.data.materials.pop() for _ in VEN]; big.data.update()
    EX=[]
    def rename(o,pre,n): o.data.materials.clear(); o.data.materials.append(bpy.data.materials.get(pre+n) or bpy.data.materials.new(pre+n)); EX.append(o)
    for n,o in lit: rename(o,'t_',n)
    for n,o,_ in VEN: o.hide_render=False; rename(o,'t_',n)
    for n,o in glass: rename(o,'t_',n)
    for n,o in EM: rename(o,'e_',n)
    for i,m in enumerate(list(me.materials)): me.materials[i]=bpy.data.materials.new('m_'+ml[i])
    EX.append(big)
    for L in(*NEAR.values(),*DIST.values()): [bpy.data.objects.remove(q) for q in L]
    for nm,n,me in PR: o=bpy.data.objects.new('I_'+nm+'__'+n,me); sc.collection.objects.link(o); rename(o,'e_' if M[n]['emit'] else 't_',n)
    if SOLID:
        V=[];Fc=[]
        for x0,x1,y0,y1,z0,z1,(px,py,pz,dg) in SOLID: a=math.radians(dg); b0=len(V); V+=[(px+x*math.cos(a)-y*math.sin(a),py+x*math.sin(a)+y*math.cos(a),pz+z) for z in(z0,z1) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]; Fc+=[tuple(b0+i for i in f) for f in((0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))]
        m=bpy.data.meshes.new('solid'); m.from_pydata(V,[],Fc); m.materials.append(bpy.data.materials.new('c_solid')); o=bpy.data.objects.new('SOLID',m); sc.collection.objects.link(o); EX.append(o)
    for o in EX: o.scale=(.3048,)*3
    litout.export(sel,EX,RAW+'/room.glb')
    IG={n:[(v[0] if isinstance(v,tuple) else v) for v in g] for n,g in __import__('furn').IGRP.items()}
    for n,L in IJ.items(): [q.append(g) for q,g in zip(L,IG.get(n,[-1]*len(L)))]
    ROOMS=[dict(r=i,k=r['k'],n=r['n'],name=r['name'],p=r['p'],holes=r['holes'],env=ev[r['env']],z=0,h=r['H']) for i,r in enumerate(J['rooms'])]
    ex=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-(60+J['z'])),fog=['#c3d3e0',.00052]) if any(r['ports'] for r in J['rooms']) else {}
    json.dump(dict(mats={n:dict(col=s['col'],rough=s['rough'],metal=s['metal'],tex=s['tex'],nrm=s['nrm'],ns=s['ns'],emit=s['emit'],alpha=s['alpha'],two=s['two'],**s['web']) for n,s in M.items() if n in used and not s['web'].get('noexport')},inst=IJ,swing=DOORS,portals=PORTALS,nav=None,probes=PROBE,exposure=1.,rooms=ROOMS,doors=C['DR'],standins=C['STAND'],climbs=C.get('CLIMBS',[]),deck=J['deck'],**ex),open(RAW+'/room.json','w')); say('DONE')
def _dups(PR,sc):
    """all the placings, for light to meet: the full shapes, and the simplified ones, hidden"""
    N={}; D={}
    for nm,n,me in PR:
        far=nm.endswith('~'); b=nm.rstrip('~')
        for p in INST[b]: q=bpy.data.objects.new('dup',me); q.location=p[:3]; q.rotation_euler=(0,0,math.radians(p[3])); q.hide_render=far; sc.collection.objects.link(q); (D if far else N).setdefault(b,[]).append(q)
    return N,D
