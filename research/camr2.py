import numpy as np
from scipy.optimize import least_squares
from camr import proj,W,H
# v: cam6, Hc, Xa, Ya(aft row), Yb(fwd row), beam depth h, S, T, Yp
def pts(v):
    Hc,Xa,Ya,Yb,h,S,T,Yp=v[6:14]; X=10
    return [((-10.2,-31,Hc-h),(632,612)),((S,-31,5),(465,None)),((-S,-31,5),(602,None)),((T,-31,5),(499,None)),((-T,-31,5),(573,None)),((X,-13.77,0),(1178,940)),((X,-13.77,3.23),(1178,808)),((-X,-13.77,Hc-h),(1118,590)),((0,-16.1,4.1),(1050,770)),((X,-13.77,Hc-h),(1178,535)),
      ((Xa,Ya,Hc-h),(393,232)),((Xa,Yb,Hc-h),(1527,216)),((X,Ya,Hc-h),(781,535)),((X,Ya,0),(777,885)),((-X,Ya,Hc-h),(877,606)),((-X,Ya,0),(874,863)),((X,Yp,3.23),(1640,808))]
def res(v):
    r=[]
    for p,(a,b) in pts(v):
        q,d=proj(v,p); r.append(q[0,0]-a)
        if b is not None: r.append(q[0,1]-b)
    r.append((v[10]-.7)*20); return np.array(r)
v=min((least_squares(res,[x0,-19,5,np.pi,0,f,9.7,28,-22.5,-14,.7,7,4,-4],x_scale=[1,1,1,.05,.05,100,1,1,1,1,.3,1,1,1],loss='soft_l1',f_scale=6) for x0 in(34,39,43) for f in(1100,1400,1700)),key=lambda q:q.cost)
print('cost',v.cost); v=v.x; print('cam',v[:6].round(3)); print('Hc,Xa,Ya,Yb,h,S,T,Yp',v[6:].round(2)); print(res(v).round(0)); x,y,z,yaw,pit,f=v[:6]; np.save('camrecep.npy',v)
def back(a,b,Z=None,X=None):
    cs,s=np.cos(yaw),np.sin(yaw); fw=np.array([cs*np.cos(pit),s*np.cos(pit),np.sin(pit)]); rt=np.array([s,-cs,0]); up=np.cross(rt,fw); d=fw+rt*(a-W/2)/f+up*(H/2-b)/f; t=(Z-z)/d[2] if X is None else (X-x)/d[0]; return [float(q) for q in (np.array([x,y,z])+d*t).round(1)]
Hc=v[6]
for n,a in dict(p1=[(640,92),(1090,85)],p2=[(778,310),(1070,310),(1055,377),(822,380)],p3=[(866,456),(1052,456),(1043,486),(880,488)],l=[(200,350),(1700,345),(955,470)],q=[(455,415),(850,415),(620,378),(690,450)],q2=[(1050,415),(1460,415)]).items(): print(n,[back(*q,Hc)[:2] for q in a])
Xa=v[7]; print('col base/steps at Xa',[back(390,b,X=Xa)[2] for b in(228,245,290,755,775,960,1000,1030,1200)],'width',back(335,500,X=Xa)[1],back(448,500,X=Xa)[1],'beam',[back(900,b,X=Xa)[2] for b in(128,212)],'rosettes y',[back(a,185,X=Xa)[1] for a in(180,317,455,600,737,885,1027,1175,1322,1470,1618,1765)])
print('left wall x?',[back(a,600,X=10.2) for a in(90,130,215,270)],'tap z',[back(500,b,X=2)[2] for b in(590,782)],'dado',back(200,825,X=10.2),'shell',[back(190,b,X=10.2)[2] for b in(535,555,615,640,800)])
