import json,sys,numpy as np,cv2
P=json.load(open(sys.argv[1])); out=sys.argv[2]; X0,X1,Y0,Y1=[float(v) for v in sys.argv[3].split(',')]; bands=[tuple(float(w) for w in b.split(':')) for b in sys.argv[4].split(',')]; K=float(sys.argv[5]) if len(sys.argv)>5 else 10; spawn=[float(v) for v in sys.argv[6].split(',')] if len(sys.argv)>6 else None
from collections import Counter
cnt=Counter(p[3] for p in P); rng=np.random.RandomState(4); main=None
if spawn: main=min(P,key=lambda p:(p[0]-spawn[0])**2+(p[1]-spawn[1])**2+10*(p[2]-spawn[2])**2)[3]
col={c:tuple(int(v) for v in rng.randint(60,235,3)) for c in cnt}; ims=[]
solid=json.load(open(sys.argv[7])) if len(sys.argv)>7 else []
for lo,hi in bands:
    W,H=int((X1-X0)*K),int((Y1-Y0)*K); im=np.full((H,W,3),250,np.uint8); px=lambda x,y:(int((x-X0)*K),int((Y1-y)*K))
    for q in solid:
        if q['z0']<hi+4 and q['z1']>lo+1.2 and q['z1']-q['z0']>.3: cv2.polylines(im,[np.array([px(*p) for p in q['p']],np.int32)],True,(170,170,170),1)
    for x,y,z,c in P:
        if lo<=z<hi and cnt[c]>8:
            a=px(x-.22,y+.22); b=px(x+.22,y-.22); cv2.rectangle(im,a,b,(60,170,60) if c==main else col[c],-1)
    for x in range(int(X0)//5*5,int(X1)+1,5): cv2.line(im,px(x,Y0),px(x,Y1),(205,205,225),1); cv2.putText(im,str(x),(px(x,Y1)[0]+2,10),0,.36,(0,0,200),1)
    for y in range(int(Y0)//5*5,int(Y1)+1,5): cv2.line(im,px(X0,y),px(X1,y),(205,205,225),1); cv2.putText(im,str(y),(2,px(X0,y)[1]-2),0,.36,(0,0,200),1)
    cv2.putText(im,'z %g to %g'%(lo,hi),(W//2-60,H-8),0,.6,(0,0,0),2); ims.append(im)
n=2 if len(ims)>1 else 1
while len(ims)%n: ims.append(np.full_like(ims[0],255))
cv2.imwrite(out,np.vstack([np.hstack(ims[i:i+n]) for i in range(0,len(ims),n)])); print(cv2.imread(out).shape,main and cnt[main],cnt.most_common(12))
