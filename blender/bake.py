"""Bakes Cycles light into lightmaps (big surfaces) and vertex colours (ornament), then exports web/public/ship. blender -b stair.blend -P bake.py -- quality"""
import bpy,sys,os,math,numpy as np,time,json
Q=float(sys.argv[-1]); HERE=os.path.dirname(os.path.abspath(__file__)); OUT=HERE+'/../web_next/public/ship'; os.makedirs(OUT,exist_ok=True); RAW=HERE+'/raw'; os.makedirs(RAW,exist_ok=True)
sc=bpy.context.scene; sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; sc.cycles.device='GPU'; sc.cycles.max_bounces=7; sc.cycles.diffuse_bounces=6; sc.cycles.sample_clamp_indirect=6
O=bpy.data.objects; sel=lambda *a:([o.select_set(False) for o in sc.objects],[o.select_set(True) for o in a],setattr(bpy.context.view_layer,'objects',type(bpy.context.view_layer.objects)) if 0 else setattr(bpy.context.view_layer.objects,'active',a[0]))
for o in sc.objects:
    if o.name.startswith('lamp_'): o.hide_render=True
for m in('oak','tread'): sel(O['main_'+m],O['lower_'+m]); bpy.ops.object.join()
b=sc.render.bake; b.use_pass_direct=b.use_pass_indirect=True; b.use_pass_color=False; b.margin=5; b.use_clear=True
def bsdf(o): return o.data.materials[0].node_tree.nodes['Principled BSDF']
# env probe first (needs untouched materials)
cd=bpy.data.cameras.new('pano'); cd.type='PANO'; cd.panorama_type='EQUIRECTANGULAR'; co=bpy.data.objects.new('pano',cd); sc.collection.objects.link(co); co.location=(3,-20.5,6.5); co.rotation_euler=(math.pi/2,0,-math.pi/2); sc.camera=co
[setattr(o,'hide_render',False) for o in sc.objects]; sc.render.resolution_x,sc.render.resolution_y=1024,512; sc.cycles.samples=int(160*Q)+8; sc.cycles.use_denoising=True; sc.render.image_settings.file_format='HDR'; sc.render.filepath=OUT+'/env.hdr'; bpy.ops.render.render(write_still=True)
for o in sc.objects:
    if o.name.startswith('lamp_'): o.hide_render=True
import bmesh
def split(name):   # big plain faces keep a lightmap; mouldings get light stored per corner
    o=O[name]; me=o.data; bm=bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); big=[]
    for f in bm.faces:
        el=[e.calc_length() for e in f.edges]; f.select=not(f.calc_area()>1.1 and min(el)>.45 and f.calc_area()/max(el)>.40) and not('white' in name and abs(f.normal.z)>.999 and max(el)>2 and min(el)>.02)
    t=bm.copy(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.select],context='FACES')
    if 'white' in name: bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0005); [setattr(e,'smooth',len(e.link_faces)==2 and e.calc_face_angle(9)<.3) for e in bm.edges]   # one ceiling, one patch of light
    bm.to_mesh(me); bm.free()
    bmesh.ops.delete(t,geom=[f for f in t.faces if not f.select],context='FACES')
    for _ in range(5):
        L=[e for e in t.edges if e.calc_length()>1.3]
        if not L: break
        bmesh.ops.subdivide_edges(t,edges=L,cuts=1,use_grid_fill=True)
    m2=bpy.data.meshes.new(name+'_trim'); t.to_mesh(m2); t.free(); m2.materials.append(me.materials[0].copy()); n=bpy.data.objects.new(name+'_trim',m2); sc.collection.objects.link(n); print('SPLIT',name,len(me.polygons),len(m2.polygons),flush=True); return n
TR=[split('main_oak'),split('main_white'),O['main_carve']]; t0=time.time(); K=6.
def trimbake(o):
    me=o.data; nL=len(me.loops); co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); vi=np.empty(nL,'i4'); me.loops.foreach_get('vertex_index',vi)
    ls=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_start',ls); lt=np.empty(len(me.polygons),'i4'); me.polygons.foreach_get('loop_total',lt); fn=np.empty(len(me.polygons)*3,'f4'); me.polygons.foreach_get('normal',fn); fn=fn.reshape(-1,3); fi=np.repeat(np.arange(len(ls)),lt)
    P=co[vi]; ce=np.zeros((len(ls),3)); np.add.at(ce,fi,P); ce/=lt[:,None]; Q_=P+(ce[fi]-P)*.30+fn[fi]*.006     # sample inside each face, just above it
    m=bpy.data.meshes.new('tmp'); m.from_pydata(Q_.tolist(),[],[list(range(a,a+b)) for a,b in zip(ls,lt)]); mt=bpy.data.materials.new('tmp'); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.3,.18,.09,1) if 'white' not in o.name else (.8,.78,.73,1); m.materials.append(mt)
    q=bpy.data.objects.new('tmp',m); sc.collection.objects.link(q); c=m.color_attributes.new('L','FLOAT_COLOR','POINT'); m.color_attributes.active_color=c; sel(q); bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); a=np.empty(nL*4,'f4'); c.data.foreach_get('color',a); a=a.reshape(-1,4)[:,:3].astype('f8'); bpy.data.objects.remove(q)
    # soften: average corners that share a vertex and face nearly the same way
    kn=np.round(fn[fi]*2.2).astype(int); key=np.c_[vi,kn]; _,inv=np.unique(key,axis=0,return_inverse=True); inv=inv.ravel(); s_=np.zeros((inv.max()+1,3)); n_=np.zeros(inv.max()+1); np.add.at(s_,inv,a); np.add.at(n_,inv,1); a=(s_/n_[:,None])[inv]
    d=me.color_attributes.new('L','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=d; d.data.foreach_set('color',np.c_[np.sqrt(np.clip(a/K,0,1)),np.ones(nL)].astype('f4').ravel()); print('TRIM',o.name,nL,round(time.time()-t0),float(a.mean()),flush=True)
sc.cycles.samples=max(16,int(260*Q)); [trimbake(o) for o in TR]
LM=dict(main_oak=(3584,420),main_white=(2048,420),main_tread=(1024,220),main_floorA=(1664,420),main_floorB=(1280,420))
for n,(res,spp) in LM.items():
    o=O[n]; res=int(res*(1 if Q>=1 else .5)); sel(o); me=o.data; uv=me.uv_layers.new(name='LM'); me.uv_layers.active=uv
    if 'floor' in n:
        a=np.zeros(len(me.uv_layers[0].data)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',a)
        if n=='main_floorA':   # B Deck shares this mesh: and C Deck: a third each
            z=np.array([me.vertices[l.vertex_index].co.z for l in me.loops]); a=a.reshape(-1,2); a[:,1]=(np.where(z<-12,2,np.where(z<-1,1,0))+a[:,1]*.985)/3; a=a.ravel()
        uv.data.foreach_set('uv',a)
    else:
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=.0022,correct_aspect=False); bpy.ops.object.mode_set(mode='OBJECT')
    im=bpy.data.images.new('lm_'+n,res,res,float_buffer=True,alpha=True); nt=me.materials[0].node_tree; nd=nt.nodes.new('ShaderNodeTexImage'); nd.image=im; nt.nodes.active=nd
    uq=nt.nodes.new('ShaderNodeUVMap'); uq.uv_map='UVMap'
    for t in list(nt.nodes):
        if t.type=='TEX_IMAGE' and t!=nd: nt.links.new(uq.outputs[0],t.inputs[0])
        if t.type=='NORMAL_MAP': [nt.links.remove(l) for l in list(t.outputs[0].links)]
    sc.cycles.samples=max(8,int(spp*Q)); bpy.ops.object.bake(type='DIFFUSE',margin=5,target='IMAGE_TEXTURES')
    a=np.empty(res*res*4,'f4'); im.pixels.foreach_get(a); np.save(f'{RAW}/{n}.npy',a.reshape(res,res,4)[::-1].astype('f2')); print('BAKED',n,round(time.time()-t0),flush=True)
sc.cycles.samples=max(16,int(220*Q)); 
V=[o for o in sc.objects if o.type=='MESH' and o not in TR and not o.name.startswith('lamp_') and o.name not in LM and o.name not in('main_dome','main_daylight','main_lampglow')]
for o in V:
    sel(o); me=o.data; bs=bsdf(o); mt=bs.inputs['Metallic'].default_value; bs.inputs['Metallic'].default_value=0
    c=me.color_attributes.new('L','FLOAT_COLOR','POINT' if len(me.polygons)>500 else 'CORNER'); me.color_attributes.active_color=c; bpy.ops.object.bake(type='DIFFUSE',target='VERTEX_COLORS'); bs.inputs['Metallic'].default_value=mt
    a=np.empty(len(c.data)*4,'f4'); c.data.foreach_get('color',a); a=a.reshape(-1,4); a[:,:3]=np.sqrt(np.clip(a[:,:3]/K,0,1)); a[:,3]=1; c.data.foreach_set('color',a.ravel().astype('f4')); print('VERT',o.name,round(time.time()-t0),float(a[:,:3].mean()),flush=True)
# strip textures (the page loads them) and export
V=V+TR
for o in V+[O[n] for n in LM]+[O[n] for n in('main_dome','main_daylight','main_lampglow')]:
    m=bpy.data.materials.new('x_'+o.name); o.data.materials.clear(); o.data.materials.append(m)
lamps=[]
for o in list(sc.objects):
    if o.name.startswith('lamp_') and o.name.endswith('_0'): 
        o.location=(0,0,0); o.hide_render=False
        l=o.name.rsplit('_',1)[0]; o.name='LAMP_'+l.split('_')[1]; o.data=o.data.copy(); o.data.materials.clear(); o.data.materials.append(bpy.data.materials.new('x_'+l)); lamps.append(o)
json.dump([list(o.location) for o in sc.objects if o.name.startswith('pl')],open(RAW+'/lamps.json','w'))
EX=V+[O[n] for n in LM]+[O[n] for n in('main_dome','main_daylight','main_lampglow')]+lamps
for o in EX: o.scale=(.3048,)*3; o.location=o.location*.3048
sel(*EX); bpy.ops.export_scene.gltf(filepath=RAW+'/ship.glb',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_tangents=False,export_animations=False)
print('DONE',round(time.time()-t0))
