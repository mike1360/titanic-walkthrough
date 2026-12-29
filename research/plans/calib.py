"""Walls that cross nearly the full breadth of the hull, per deck: the watertight bulkheads. Also the hull's top and bottom edge along the length."""
import cv2,numpy as np,json,sys
out={}
for d in 'A B C D E F G O T'.split():
    w=np.load(d+'_wall.npy'); H,W=w.shape
    lab=np.load(d+'_lab.npy'); R=json.load(open(d+'_rooms.json'))
    ins=lab>=0; top=np.where(ins.any(0),ins.argmax(0),-1); bot=np.where(ins.any(0),H-1-ins[::-1].argmax(0),-1)
    best=[]
    fat=cv2.dilate(w,np.ones((1,7),'u1'))
    for sl in(-.012,-.006,0,.006,.012):
        M=np.float32([[1,sl,-sl*H/2],[0,1,0]]); q=cv2.warpAffine(fat,M,(W,H),flags=cv2.INTER_NEAREST); s=q.sum(0).astype(float); b=(bot-top).astype(float); f=np.where(b>250,s/np.maximum(b,1),0); best.append(f)
    f=np.max(best,0); X=[]; 
    while f.max()>.72: x=int(f.argmax()); X.append((x,round(float(f[x]),2))); f[max(0,x-25):x+25]=0
    X.sort(); mid=[(x,int(top[x]),int(bot[x])) for x in range(1500,W-400,1500)]
    print(d,'bulkheads',X,'\n   hull',mid); out[d]=X
json.dump(out,open('bulk.json','w'))
