# review.py deck x0 x1 -> rv.jpg : crop with region numbers, the figure read in each, and a pixel ruler
import cv2,numpy as np,json,sys
d,x0,x1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); y0,y1=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,99999); F=json.load(open('figs.json')); R=json.load(open(f'{d}_rooms.json')); n=np.load(f'{d}_n.npy'); lab=np.load(f'{d}_lab.npy'); y1=min(y1,n.shape[0]); x1=min(x1,n.shape[1])
rng=np.random.default_rng(3); lut=np.full((len(R)+1,3),255,'f4'); lut[:-1]=rng.integers(175,250,(len(R),3)); v=(cv2.cvtColor(n[y0:y1,x0:x1],cv2.COLOR_GRAY2BGR).astype('f4')*lut[lab[y0:y1,x0:x1]]/255).astype('u1')
for r in R:
    x,y,w,h=r['box']
    if x+w<x0 or x>x1 or y+h<y0 or y>y1: continue
    f=F.get(f"{d}:{r['id']}"); t=str(r['id'])+(('='+f[0]) if f else ''); m=lab[y:y+h,x:x+w]==r['id']; ds=cv2.distanceTransform(m.astype('u1'),cv2.DIST_L2,3); py,px=np.unravel_index(ds.argmax(),ds.shape); X,Y=(x+w//2-len(t)*5,y+h-5) if w*h<30000 else (x+px-20,y+py+30); cv2.putText(v,t,(X-x0,Y-y0),0,.5,(170,0,170) if f else (0,0,210),2)
for g in range((x0//100+1)*100,x1,100): cv2.line(v,(g-x0,0),(g-x0,10),(0,120,0),2); cv2.putText(v,str(g),(g-x0-18,24),0,.45,(0,120,0),1)
for g in range((y0//100+1)*100,y1,100): cv2.line(v,(0,g-y0),(10,g-y0),(0,120,0),2); cv2.putText(v,str(g),(12,g-y0+5),0,.45,(0,120,0),1)
cv2.imwrite('rv.jpg' if len(sys.argv)<=6 else sys.argv[6],v,[1,90])
