"""Light on its way into the file.
heal: now and then the renderer gives a corner a light that is 'not a number'. Averaging spread it over the whole shape, and the shape stood black on the page. Such a corner takes the light of the nearest sound one.
export: writes the file, reads it back and looks for shapes that lost their light all the same."""
import bpy,numpy as np,blackcheck
from mathutils.kdtree import KDTree
KEEP={}
def heal(P,a):
    bad=~np.isfinite(a).all(1)
    if bad.any():
        print('HEALED',int(bad.sum()),'corners of',len(a),flush=True); g=np.where(~bad)[0]
        if not len(g): a[:]=0; return a
        t=KDTree(len(g)); [t.insert(P[i],int(i)) for i in g]; t.balance()
        for i in np.where(bad)[0]: a[i]=a[t.find(P[i])[1]]
    return a
def put(me,layer,w):
    if not np.isfinite(w).all(): print('Error: light of',me.name,'is not a number',flush=True); w=np.nan_to_num(w)
    layer.data.foreach_set('color',w); KEEP[me.name]=w
def export(sel,EX,path):
    for k in range(3):
        sel(*EX); bpy.ops.export_scene.gltf(filepath=path,use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_tangents=False,export_animations=False)
        B=[n for n in blackcheck.meshes(path) if n in KEEP and KEEP[n].reshape(-1,4)[:,:3].max()>.004]
        if not B: return print('FILE',k+1,'all',len(KEEP),'lit shapes have their light',flush=True)
        print('FILE',k+1,'without light:',len(B),' '.join(B[:8]),flush=True)
        for n in B:
            me=bpy.data.meshes[n]; L=me.color_attributes.get('L')
            if L: me.color_attributes.remove(L)
            L=me.color_attributes.new('L','FLOAT_COLOR','CORNER'); me.color_attributes.active_color=L; L.data.foreach_set('color',KEEP[n]); me.update()
        bpy.context.view_layer.update()
    print('Error: shapes without light in the file:',' '.join(B),flush=True)
