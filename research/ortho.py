import cv2,json,numpy as np
from scipy.spatial.transform import Rotation as R
c=json.load(open('cams.json')); A=np.array(c['A']);B=np.array(c['B'])
ia=cv2.imread('refs/rau_adeck.jpg'); ib=cv2.imread('refs/pre1914.jpg'); sa=ia.shape[1]/2121
def proj(c,P):
    q=(P-c[6:9])@R.from_rotvec(c[3:6]).as_matrix().T
    return c[1]+c[0]*q[...,0]/q[...,2],c[2]+c[0]*q[...,1]/q[...,2],q[...,2]
def ortho(name,f,u,v,ppf,im,cam,s,lab):
    U,V=np.meshgrid(np.arange(u[0],u[1],1/ppf),np.arange(v[1],v[0],-1/ppf)); P=f(U,V)
    x,y,z=proj(cam,P); o=cv2.remap(im,(x*s).astype('f4'),(y*s).astype('f4'),cv2.INTER_CUBIC,borderValue=(0,0,60)); o[z<.5]=(0,0,60)
    if lab:
        cv2.imwrite('refs/%s_clean.png'%name,o); o=o.copy()
        for g in range(int(np.ceil(u[0])),int(u[1])+1):
            X=int((g-u[0])*ppf); cv2.line(o,(X,0),(X,o.shape[0]),(0,255,255),1); cv2.putText(o,str(g),(X+2,12),0,.45,(0,255,0),1)
        for g in range(int(np.ceil(v[0])),int(v[1])+1):
            Y=int((v[1]-g)*ppf); cv2.line(o,(0,Y),(o.shape[1],Y),(0,255,255),1); cv2.putText(o,str(g),(2,Y-2),0,.45,(0,255,0),1)
    cv2.imwrite('refs/%s.jpg'%name,o)
st=lambda a,b,c:np.stack(np.broadcast_arrays(a,b,c),-1)
ortho('o_wallA',lambda u,v:st(u,0.,v),(-10,10),(5,20),80,ia,A,sa,1)
ortho('o_wallB',lambda u,v:st(u,0.,v),(-10,10),(5,20),80,ib,B,1,1)
ortho('o_sideA',lambda u,v:st(-10.,u,v),(-20,0),(0,20),70,ia,A,sa,1)
ortho('o_floorA',lambda u,v:st(u,v,0.),(-12,10),(-29,-13),70,ia,A,sa,1)
ortho('o_ceilA',lambda u,v:st(u,v,18.9),(-14,14),(-26,2),50,ia,A,sa,1)
ortho('o_ceilB',lambda u,v:st(u,v,18.9),(-14,14),(-26,2),50,ib,B,1,1)
a=[cv2.imread('refs/o_%s.jpg'%n) for n in('ceilA','ceilB')]; cv2.imwrite('refs/o_ceil.jpg',np.hstack(a))
