"""blender -b stair.blend -P render.py -- cam out.png width samples"""
import bpy,sys; a=sys.argv[sys.argv.index('--')+1:]; sc=bpy.context.scene; c=bpy.data.objects[a[0]]; sc.camera=c; w=int(a[2]); sc.render.resolution_x=w; sc.render.resolution_y=int(w*c.get('H',1080)/c.get('W',1920)); sc.render.resolution_percentage=100
sc.render.engine='CYCLES'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices(); [setattr(d,'use',d.type=='METAL') for d in p.devices]; sc.cycles.device='GPU'; sc.cycles.samples=int(a[3]); sc.cycles.use_denoising=True; sc.cycles.max_bounces=6
sc.view_settings.view_transform='AgX'; sc.view_settings.exposure=float(a[4]) if len(a)>4 else 0; sc.render.filepath=a[1]; bpy.ops.render.render(write_still=True)
