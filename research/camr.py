import cv2,numpy as np
from scipy.optimize import least_squares
W,H=1920,1403
def proj(v,P):
    x,y,z,yaw,pit,f=v[:6]; P=np.atleast_2d(P)-[x,y,z]; c,s=np.cos(yaw),np.sin(yaw)
    fw=np.array([c*np.cos(pit),s*np.cos(pit),np.sin(pit)]); rt=np.array([s,-c,0]); up=np.cross(rt,fw); d=P@fw; return np.c_[W/2+f*(P@rt)/d,H/2-f*(P@up)/d],d
def pts(v):
    Hc,Xa,Y1,Y2,X3,Y3,X4,Y4,S,T,h=v[6:17]
    return [((-10.2,-31,Hc-.75),(632,612)),((S,-31,5),(465,None)),((-S,-31,5),(602,None)),((T,-31,5),(499,None)),((-T,-31,5),(573,None)),((10,-13.77,0),(1178,940)),((10,-13.77,3.23),(1178,808)),((-10,-13.77,Hc-1),(1118,None)),((0,-16.1,4.1),(1050,770)),
      ((Xa,Y1,Hc-h),(393,232)),((Xa,Y2,Hc-h),(1527,216)),((X3,Y3,Hc-h),(781,535)),((X3,Y3,0),(777,885)),((X4,Y4,Hc-h),(877,606)),((X4,Y4,0),(874,863)),((10,-5.9,3.23),(1640,808))]
def res(v):
    r=[]
    for p,(a,b) in pts(v):
        q,d=proj(v,p); r.append(q[0,0]-a)
        if b is not None: r.append(q[0,1]-b)
    r.append((v[16]-.8)*20); return np.array(r)
if __name__=='__main__':
    best=None
    for x0 in(34,38,43):
        for f in(1000,1300):
            for y0 in(-24,-18):
                v=least_squares(res,[x0,y0,5,np.pi,0,f,9.7,24,-28,-16,8,-24,-8,-24,7,4,.8],x_scale=[1,1,1,.05,.05,100,1,1,1,1,1,1,1,1,1,1,.3],loss='soft_l1',f_scale=6)
                if best is None or v.cost<best.cost: best=v
    v=best.x; print('cost',best.cost); print('cam',v[:6].round(3)); print('Hc,Xa,Y1,Y2,X3,Y3,X4,Y4,S,T,h',v[6:].round(2)); print(res(v).round(0)); np.save('camrecep.npy',v); x,y,z,yaw,pit,f=v[:6]
    def back(a,b,Z):
        cs,s=np.cos(yaw),np.sin(yaw); fw=np.array([cs*np.cos(pit),s*np.cos(pit),np.sin(pit)]); rt=np.array([s,-cs,0]); up=np.cross(rt,fw); d=fw+rt*(a-W/2)/f+up*(H/2-b)/f; t=(Z-z)/d[2]; return [float(q) for q in (np.array([x,y,z])+d*t).round(1)[:2]]
    Hc=v[6]
    for n,a in dict(p1=[(640,92),(1090,85)],p2=[(778,310),(1070,310),(1055,377),(822,380)],p3=[(866,456),(1052,456),(1043,486),(880,488)],l=[(200,350),(1700,345),(955,470)],q=[(455,415),(850,415),(620,378),(690,450)],q2=[(1050,415),(1460,415)],floorcol=[]).items(): print(n,[back(*q,Hc) for q in a])
    print('base near cols',back(380,1200,0),back(1512,1240,0),'beam',back(900,150,Hc-.2))
