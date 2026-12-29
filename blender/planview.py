"""planview.py <deck> x0 x1 y0 y1 [out.jpg]: the traced plan round a room, in ship feet. Prints outlines and doors, draws a picture (bow to the right, port at the top)."""
import sys,json,cv2,numpy as np
d=sys.argv[1]; x0,x1,y0,y1=map(float,sys.argv[2:6]); o=sys.argv[6] if len(sys.argv)>6 else f'out/plan_{d}.jpg'; J=json.load(open(f'plans/{d}.json')); Z=min(16,1900/(y1-y0)); T=lambda p:(int((p[1]-y0)*Z),int((p[0]-x0)*Z)); im=np.full((int((x1-x0)*Z)+1,int((y1-y0)*Z)+1,3),255,'u1'); K={}
for r in J['rooms']:
    P=np.array(r['p']); a,b=P.min(0),P.max(0)
    if b[0]<x0 or a[0]>x1 or b[1]<y0 or a[1]>y1: continue
    K[r['id']]=r; c=int(hash(r['k'])%70); cv2.fillPoly(im,[np.array([T(p) for p in P])],(200+c%55,235-c,205+(c*7)%50)); cv2.polylines(im,[np.array([T(p) for p in P])],True,(40,40,40),1,cv2.LINE_AA)
    if len(P)<40: print(r['id'],r['k'],r.get('n') or '',' '.join(f'{x:g},{y:g}' for x,y in r['p']))
for r in K.values(): c=T(np.mean(r['p'],0)); cv2.putText(im,f"{r['k'][:12]} {r['id']}",(c[0]-30,c[1]),0,.4,(120,0,60),1,cv2.LINE_AA)
for q in J['doors']:
    if q['a'] in K or q['b'] in K: u=q['u']; w=q['w']/2; cv2.line(im,T((q['x']-u[0]*w,q['y']-u[1]*w)),T((q['x']+u[0]*w,q['y']+u[1]*w)),(0,0,230) if q['src']=='plan' else (230,120,0),4); print('door',q['a'],q['b'],q['x'],q['y'],'w',q['w'],q['src'])
for v in range(int(y0)//10*10+10,int(y1)+1,10): cv2.putText(im,str(v),(T((x0,v))[0]-10,12),0,.4,(0,120,0),1); cv2.line(im,T((x0,v)),(T((x0,v))[0],6),(0,120,0),1)
for u in range(int(x0)//10*10+10,int(x1)+1,10): cv2.putText(im,str(u),(2,T((u,y0))[1]+4),0,.4,(0,120,0),1)
cv2.imwrite(o,im,[1,92]); print(o,im.shape)
