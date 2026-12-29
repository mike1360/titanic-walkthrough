"""blender -b stair.blend -P sview.py -- name x y z tx ty tz fov [...]"""
import bpy,sys,math; from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; sc.cycles.device='GPU'; sc.cycles.samples=40; sc.cycles.use_denoising=True; sc.view_settings.view_transform='AgX'; sc.render.resolution_x,sc.render.resolution_y=960,600; sc.render.image_settings.file_format='JPEG'
while a:
    n=a[0]; v=[float(q) for q in a[1:8]]; a=a[8:]; d=bpy.data.cameras.new(n); d.angle=math.radians(v[6]); d.clip_start=.05; o=bpy.data.objects.new(n,d); o.location=v[:3]; o.rotation_euler=(Vector(v[3:6])-Vector(v[:3])).to_track_quat('-Z','Y').to_euler(); sc.collection.objects.link(o); sc.camera=o; sc.render.filepath=f'{bpy.path.abspath("//")}out/st_{n}.jpg'; bpy.ops.render.render(write_still=True)
