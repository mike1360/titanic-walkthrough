import numpy as np, math
from mathutils import Matrix, Vector
def cam_from(bpy,sc,name,c,W,H):
    f,cx,cy=c[:3]; v=Vector(c[3:6]); R=np.array(Matrix.Rotation(v.length,3,v.normalized())); Rb=np.diag([1,-1,-1])@R
    d=bpy.data.cameras.new(name); d.sensor_fit='HORIZONTAL'; d.sensor_width=36; d.lens=f/W*36; d.shift_x=-(cx-W/2)/W; d.shift_y=(cy-H/2)/W; d.clip_start=.1; d.clip_end=300
    o=bpy.data.objects.new(name,d); m=np.eye(4); m[:3,:3]=Rb.T; m[:3,3]=c[6:9]; o.matrix_world=Matrix(m.tolist()); o['W']=W;o['H']=H; sc.collection.objects.link(o); return o
