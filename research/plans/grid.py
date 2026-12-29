# grid.py out.jpg deck,y0,y1,x0,x1 ...: pieces of the plate with a ruler in ship feet (thin lines every foot, numbered every 5) and the traced rooms, tiled
import json,sys,cv2,numpy as np
from voids_crop import crop
cells=[]
for a in sys.argv[2:]:
    d,y0,y1,x0,x1=a.split(','); y0,y1,x0,x1=map(float,(y0,y1,x0,x1)); Z=min(620/(y1-y0),620/(x1-x0)); im=crop(d,y0,y1,x0,x1,Z); J=json.load(open(f'../../blender/plans/{d}.json')); T=lambda p:(int((p[1]-y0)*Z),int((p[0]-x0)*Z)); h,w=im.shape[:2]; ov=im.copy()
    for v in range(int(np.ceil(y0)),int(y1)+1): cv2.line(ov,(int((v-y0)*Z),0),(int((v-y0)*Z),h),(255,120,0) if v%5==0 else (255,215,170),1)
    for v in range(int(np.ceil(x0)),int(x1)+1): cv2.line(ov,(0,int((v-x0)*Z)),(w,int((v-x0)*Z)),(255,120,0) if v%5==0 else (255,215,170),1)
    im=cv2.addWeighted(ov,.55,im,.45,0)
    for r in J['rooms']:
        if any(y0-5<p[1]<y1+5 and x0-5<p[0]<x1+5 for p in r['p']): cv2.polylines(im,[np.array([T(p) for p in r['p']])],True,(0,0,230),1); cx=np.mean([p[0] for p in r['p']]); cy=np.mean([p[1] for p in r['p']]); q=T((cx,cy)); cv2.putText(im,f"{r['id']}{r['k'][:7]}",(q[0]-24,q[1]),0,.38,(0,0,200),1,cv2.LINE_AA)
    for v in range(int(np.ceil(y0)),int(y1)+1):
        if v%5==0: cv2.putText(im,str(v),(int((v-y0)*Z)+2,h-4),0,.42,(200,60,0),1,cv2.LINE_AA)
    for v in range(int(np.ceil(x0)),int(x1)+1):
        if v%5==0: cv2.putText(im,str(v),(2,int((v-x0)*Z)-2),0,.42,(200,60,0),1,cv2.LINE_AA)
    cv2.putText(im,d,(w-20,18),0,.6,(0,140,0),2); im=cv2.copyMakeBorder(im,0,628-h,0,628-w,cv2.BORDER_CONSTANT,value=(60,60,60)); cells.append(im)
n=3 if len(cells)>2 else len(cells); cells+=[np.full((628,628,3),60,'u1')]*(-len(cells)%n); cv2.imwrite(sys.argv[1],np.vstack([np.hstack(cells[i:i+n]) for i in range(0,len(cells),n)]))
