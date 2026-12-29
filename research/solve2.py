import numpy as np, json
from scipy.optimize import least_squares
from scipy.spatial.transform import Rotation as R
# feet, right-handed: X starboard, Y forward (0 = forward bulkhead, stair at negative Y), Z above A Deck floor. D sets the scale.
import sys
RF=float(sys.argv[1]) if len(sys.argv)>1 else .52
RW=float(sys.argv[2]) if len(sys.argv)>2 else 0.
D=9.5
names=['r','n1','n2','h','c','zc','za','nc','yb','xn','xs','xq','y1','xb']; x0=[.52,4.6,3.4,3.3,3.2,10.5,15,4.6,13.8,3.7,.5,1.2,17,7.6]
N=len(names)
def W(p):
    r,n1,n2,h,c,zc,za,nc,yb,xn,xs,xq,y1,xb=p
    w=dict(landL=(-xn+.3,-6,12*r),landC=(.35,-6,12*r),landR=(xn-.3,-6,12*r),nbL=(-xb,-yb,n1),nbR=(xb,-yb,n1),nlL=(-xn,-6,12*r+n2),nlR=(xn,-6,12*r+n2),
      colL=(-10,-5.9,D+h),colR=(10,-5.9,D+h),col2L=(-10,-yb,D+h),col2R=(10,-yb,D+h),acL=(-10,-yb,c),acR=(10,-yb,c),clk=(0,-.2,zc),arch=(0,-.2,za),cher=(0,-y1+.8,nc),q1=(xq,-y1,r),q0=(xq,-y1+.1,0))
    for k in range(4,13): w['t%d'%k]=(xs,-(6+(12-k)*(y1-6)/11),k*r)
    return w
A=dict(landR=(1452,878),nbL=(265,1030),nbR=(1832,1050),nlL=(890,645),nlR=(1490,590),colL=(603,497),colR=(1910,340),col2L=(232,350),acL=(187,1115),acR=(2020,1185),clk=(1282,505),arch=(1275,222),cher=(795,1135),q1=(900,1520),q0=(900,1581),
 t12=(1172,882),t11=(1145,918),t10=(1119,957),t9=(1092,1000),t8=(1062,1046),t7=(1030,1092),t6=(994,1142),t5=(955,1200),t4=(914,1265))
B=dict(landL=(535,522),landC=(716,522),nbL=(286,632),nbR=(1277,605),nlL=(513,350),nlR=(876,378),colL=(252,200),colR=(1043,283),col2R=(1296,172),acL=(160,737),acR=(1330,662),clk=(639,303),arch=(640,135),cher=(960,680))
def proj(c,P):
    M=R.from_rotvec(c[3:6]).as_matrix(); q=M@(np.asarray(P)-c[6:9]); return np.array([c[1]+c[0]*q[0]/q[2],c[2]+c[0]*q[1]/q[2]]),q[2]
def look(pos,tgt):
    z=np.array(tgt,float)-pos; z/=np.linalg.norm(z); x=np.cross(z,[0,0,1]); x/=np.linalg.norm(x); return R.from_matrix(np.array([x,np.cross(z,x),z])).as_rotvec()
def cam0(f,cx,cy,pos,t): return np.r_[f,cx,cy,look(np.array(pos,float),t),pos]
def res(v):
    w=W(v[:N]); o=[]
    for c,O,k in((v[N:N+9],A,1.),(v[N+9:],B,1.53)):
        C=np.array([w[n] for n in O]); U=np.array(list(O.values())); q=(C-c[6:9])@R.from_rotvec(c[3:6]).as_matrix().T
        z=np.maximum(q[:,2],.5); o.append(((c[1:3]+c[0]*q[:,:2]/z[:,None]-U)*k).ravel())
    pri=[(v[0]-RF)*RW,(v[8]-13.8)*20,(v[9]-3.7)*15,(v[12]-17)*20,(v[N+1]-1060)*.04,(v[N+2]-868)*.04,(v[N+10]-692)*.06,(v[N+11]-533)*.06]
    return np.r_[np.concatenate(o),pri]
if __name__=='__main__':
    best=None
    for xa in(-6,-3,0):
        for za in(4.5,6):
            v=np.r_[x0,cam0(1700,1060,868,(xa,-28,za),(1,0,7)),cam0(1000,692,533,(-xa,-27,za),(0,0,7))]
            s_=least_squares(res,v,loss='soft_l1',f_scale=10,max_nfev=300,x_scale='jac')
            if best is None or s_.cost<best.cost: best=s_
    v=best.x; w=W(v[:N]); print('cost',round(best.cost)); print({n:round(float(x),2) for n,x in zip(names,v)}); print('riser in',round(v[0]*12,2),'| landing ft',round(v[0]*12,2),'| upper rise in',round((D-12*v[0])*12,1))
    for t,c,O in(('A',v[N:N+9],A),('B',v[N+9:],B)):
        print(t,'f,cx,cy',c[:3].round(),'pos',c[6:9].round(2)); print({n:tuple((proj(c,w[n])[0]-uv).round().astype(int).tolist()) for n,uv in O.items()})
    json.dump(dict(params=dict(zip(names,v[:N].tolist())),A=v[N:N+9].tolist(),B=v[N+9:].tolist()),open('cams.json','w'))
