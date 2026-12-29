import cv2,numpy as np
from scipy.optimize import least_squares
a=cv2.imread('refs2/d_dining.jpg')
# corner order: 0 far-left,1 far-right,2 near-right,3 near-left in the ceiling plane (X right, Y away)
C={0:(-.5,.5),1:(.5,.5),2:(.5,-.5),3:(-.5,-.5)}
# edges: direction away from camera runs down-right in the picture for the left row
obs=[('L',0,{'TL':(784,38),'R':(1233,125),'B':(1035,272),'L':(693,225)}),('L',1,{'TL':(600,391),'R':(859,415),'B':(788,464),'L':(578,447)}),('L',2,{'R':(714,522),'B':(679,546)}),('R',0,{'L':(1580,346),'TL':(1868,240)}),('R',1,{'TL':(1368,451),'R':(1452,472),'L':(1161,492)})]
best=None
for nm,mp in(('a',dict(TL=3,R=2,B=1,L=0)),):
    def un(v): H=np.append(v[:8],1).reshape(3,3); return H,v[8],v[9],v[10],v[11]
    def res(v):
        H,p,q,s,_=un(v); r=[]
        for row,k,cs in obs:
            for n,(x,y) in cs.items():
                X,Y=C[mp[n]]; X+=q*(row=='R'); Y+=k*p+s*(row=='R'); w=H@[X,Y,1]; r+= [w[0]/w[2]-x,w[1]/w[2]-y]
        return r
    H0,_=cv2.findHomography(np.float32([C[mp[n]] for n in obs[0][2]]),np.float32(list(obs[0][2].values())))
    for p0 in(3,3.5,4):
        for q0 in(3,4,5):
            for s0 in(-2,0,2,4):
                v=least_squares(res,np.r_[(H0/H0[2,2]).ravel()[:8],p0,q0,s0,0],x_scale='jac',max_nfev=300)
                if best is None or v.cost<best[0]: best=(v.cost,v.x,nm)
H,p,q,s,_=un(best[1]); print('cost',best[0],best[2],'period',p,'row gap',q,'shift',s); print(np.round(res(best[1]),1))
np.save('Hceil.npy',H)
k=70; W,Hh=int(9.5*k),int(13*k); M=np.array([[1/k,0,-3.2],[0,-1/k,11.5],[0,0,1]]); out=cv2.warpPerspective(a,H@M,(W,Hh),flags=cv2.WARP_INVERSE_MAP|cv2.INTER_CUBIC)
out=cv2.createCLAHE(4,(8,8)).apply(cv2.cvtColor(out,cv2.COLOR_BGR2GRAY)); cv2.imwrite('refs2/_ceilflat.jpg',cv2.resize(out,None,fx=1.5,fy=1.5))
