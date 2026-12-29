"""ov.py <love_full.jpg> <deck> y0 y1 x0 x1 out scale : December 1911 plan with the traced rooms and their ids on top"""
import json,cv2,numpy as np,sys
v=cv2.imread(sys.argv[1]); d=sys.argv[2]; y0,y1,x0,x1=map(float,sys.argv[3:7]); o=sys.argv[7]; z=float(sys.argv[8]); p=json.load(open('dec11.json'))[d]
f=lambda x,y:(p[0]*y+p[1]*x+p[2],p[3]*y+p[4]*x+p[5]); C=np.array([f(x,y) for x in(x0,x1) for y in(y0,y1)]); a,b=C.min(0).astype(int),C.max(0).astype(int); im=v[a[1]:b[1],a[0]:b[0]]; im=cv2.resize(im,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); im=cv2.addWeighted(im,1.7,cv2.GaussianBlur(im,(0,0),3),-.7,0)
C=json.load(open('../../blender/plans/cabins.json')).get(d,{})
for r in json.load(open(f'../../blender/plans/{d}.json'))['rooms']:
    q=(np.array([f(x,y) for x,y in r['p']])-a)*z
    if q[:,0].max()<0 or q[:,0].min()>im.shape[1] or q[:,1].max()<0 or q[:,1].min()>im.shape[0]: continue
    cv2.polylines(im,[(q*4).astype(int)],True,(255,60,0),1,cv2.LINE_AA,2); c=q.mean(0); t=C.get(str(r['id'])); cv2.putText(im,(t['n'] if t else ''),(int(c[0])-16,int(c[1])+14),0,.75,(200,0,0),2,cv2.LINE_AA)
cv2.imwrite(o,im,[1,90]); print(im.shape)
