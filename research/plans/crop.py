# crop.py deck y0 y1 x0 x1 out [scale]: the plate itself round a piece of the ship, straightened, bow to the right, port at the top, with the traced rooms drawn over it if a 8th word is given
import cv2,numpy as np,json,sys
from feet import ft
d=sys.argv[1]; y0,y1,x0,x1=map(float,sys.argv[2:6]); o=sys.argv[6]; Z=float(sys.argv[7]) if len(sys.argv)>7 else 18.
n=np.load(f'{d}_n.npy',mmap_mode='r'); f=ft(d); W,H=int((y1-y0)*Z),int((x1-x0)*Z); yy,xx=np.meshgrid(y0+np.arange(W)/Z,x0+np.arange(H)/Z); mx,my=f.inv(xx.ravel(),yy.ravel()); a=int(max(0,mx.min()-4)); b=int(mx.max()+5); c=int(max(0,my.min()-4)); e=int(my.max()+5)
im=cv2.remap(np.asarray(n[c:e,a:b]),(mx-a).reshape(H,W).astype('f4'),(my-c).reshape(H,W).astype('f4'),cv2.INTER_CUBIC,borderValue=255); im=cv2.cvtColor(im,cv2.COLOR_GRAY2BGR)
if len(sys.argv)>8:
    T=lambda p:(int((p[1]-y0)*Z),int((p[0]-x0)*Z))
    for r in json.load(open(f'../../blender/plans/{d}.json'))['rooms']:
        ys=[p[1] for p in r['p']]; xs=[p[0] for p in r['p']]
        if max(ys)<y0 or min(ys)>y1 or max(xs)<x0 or min(xs)>x1: continue
        cv2.polylines(im,[np.array([T(p) for p in r['p']])],True,(40,40,230),1,cv2.LINE_AA); q=T(((min(xs)+max(xs))/2,(min(ys)+max(ys))/2)); cv2.putText(im,f"{r['id']} {r['k'][:9]}",(q[0]-24,q[1]),0,.4,(200,60,0),1,cv2.LINE_AA)
cv2.imwrite(o,im,[1,90]); print(o,im.shape)
