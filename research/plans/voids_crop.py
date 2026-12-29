import cv2,numpy as np
from feet import ft
def crop(d,y0,y1,x0,x1,Z):
    n=np.load(f'{d}_n.npy',mmap_mode='r'); f=ft(d); W,H=int((y1-y0)*Z),int((x1-x0)*Z); yy,xx=np.meshgrid(y0+np.arange(W)/Z,x0+np.arange(H)/Z); mx,my=f.inv(xx.ravel(),yy.ravel()); a=int(max(0,mx.min()-4)); b=int(mx.max()+5); c=int(max(0,my.min()-4)); e=int(my.max()+5)
    return cv2.cvtColor(cv2.remap(np.asarray(n[c:e,a:b]),(mx-a).reshape(H,W).astype('f4'),(my-c).reshape(H,W).astype('f4'),cv2.INTER_CUBIC,borderValue=255),cv2.COLOR_GRAY2BGR)
