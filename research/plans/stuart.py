"""Where F. G. O. Stuart stood when he photographed Titanic leaving Southampton on 10 April 1912, and what his picture tells about her side, masts and funnels.
Known places: 21 lights of C Deck amidships (White Star's plan of December 1911), the stem, the height of the A Deck rail and windows, and the height of the funnel tops over the Boat Deck amidships (69.94 ft, solved from Thomas Barker's two pictures taken on board, research/rooms/boatdeck2.md). Free: the camera and the heights of both masts. The tops of the funnels turn out level, while the decks rise towards the bow by the long curve (sheer) read from the builders' side view (siderows.py) times 1.137.
The picture: Wikimedia Commons, "RMS Titanic 3.jpg", 3840 by 2824, kept as keep/making/boatdeck/20_source_stuart_10_april_1912.jpg (not in the repository). Run it from this folder; it prints the camera for photoset.py and the places read off the picture."""
import json,os,numpy as np,cv2
from scipy.optimize import least_squares
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
I=cv2.imread('keep/making/boatdeck/20_source_stuart_10_april_1912.jpg',0).astype(np.float32); PS=[0.38949364,1.02984453,0.51049642,2.28865246,3.50006987,1.0204881]; s=lambda y:np.polyval(PS,np.asarray(y)/300.)   # the curve over C Deck, in feet; y in feet from the bulkhead behind the Grand Staircase
HF=np.array([(133.2,45.8),(160,43.6),(186,40.5),(198,39.3),(213,37.3),(226,35.2),(238,32.7),(244,31.5),(254,28.5),(272,22.4),(292,12.7),(299.5,8.5),(309,2.6),(312.6,0.)]); HC_=np.array([(100,46.3),(133,43.2),(140,42.9),(160,41.),(186,38.9),(210,36.5),(230,33.7),(250,30.1),(270,23.3),(290,13.4),(300,7.2),(309,1.6),(312.6,0.)])
def hw(y,z):
    up=46.25 if y<124 else float(np.interp(y,HF[:,0],HF[:,1])); c=float(np.interp(y,HC_[:,0],HC_[:,1])); return up if z>=-18.5 else c+(up-c)*(z+27.5)/9.
def dot(u,v,r):   # centre of the dark spot near (u, v)
    for _ in range(4):
        a,b=int(round(u-r)),int(round(v-r)); w=I[b:b+2*r+1,a:a+2*r+1]; m=np.clip(np.percentile(w,75)-25-w,0,None); Y,X=np.mgrid[b:b+2*r+1,a:a+2*r+1]
        if m.sum()<1: return u,v
        u,v=(X*m).sum()/m.sum(),(Y*m).sum()/m.sum()
    return u,v
pt=[]; add=lambda n,X,uv,w=1.:pt.append((n,X,uv,w))
fx=[(2365,1613),(2424,1608),(2483,1604),(2524,1601),(2582,1596),(2646,1590),(2708,1586),(2750,1583),(2813,1577),(2877,1573),(2945,1568),(3036,1562),(3120,1557),(3188,1552),(3279,1548)]
FX=[dot(u,v,9) for u,v in fx]
cx=[1068,1034,1002,971,941,911,879,851,824,795,767,739,712,687,661,635,608,583,560,536,511]; cy=[126.3,120.2,114.3,108.4,100.8,95.7,89.1,83.7,77.4,71.1,65.1,59.1,52.9,46.9,40.6,34.9,28.9,22.4,17.,10.5,4.5]
for k,(x,y) in enumerate(zip(cx,cy)):
    v=1430+549-330+(1068-x)*.071; add(f'c{y:.0f}',(hw(y,-21.5),y,-21.5),dot(900+x,v,10))
C=list(pt); CX=np.array([p[1] for p in C],float); CU=np.array([p[2] for p in C],float); STEM=((0,312.6,-18.5),(3584,1500))
B=cv2.GaussianBlur(I,(3,3),0); rail=[]
for u in(980,953,925,898,870,843,816,790,765,680,656,632,608,585,561):   # foot of the open bays of A Deck, between the pillars
    vm=int(np.interp(u,(560,1015),(1605,1558.5))); c=B[vm-34:vm+40,u-2:u+3].mean(1); d=np.convolve(c,[1,1,1,0,-1,-1,-1],'same')/3; rail.append((u,vm-34+int(np.argmax(d[4:-4]))+4))
Aw=[(u,dot(u,np.interp(u,(1036,1771),(1566,1491)),12)) for u in(1061,1121,1185,1248,1317,1386,1460,1548,1610,1670,1730)]
FY=(66.43,-50.65,-170.31,-288.12); TOP=[[(2008,861),(2023,859),(2038,858)],[(1524,948),(1539,946),(1554,945)],[(1121,1028),(1136,1026),(1151,1025)],[(791,1102),(806,1100),(821,1099)]]; MID=(2024.5,1541.,1142.,814.)
MAST=((199.,-18.5,(2647,36)),(-402.7,-9.5,(530,730)))   # foot of the mast, its head in the picture; rake .185
def proj(q,X):
    f,cx,cy=q[0]*1000,q[7]*1000,q[8]*1000; R=cv2.Rodrigues(np.array(q[1:4]))[0]; Y=np.array(X,float).copy(); Y[:,2]+=q[9]*s(Y[:,1]); c=(Y-np.array(q[4:7])*100)@R.T; return np.c_[f*c[:,0]/c[:,2]+cx,f*c[:,1]/c[:,2]+cy]
def row(q,u,z):
    y=np.linspace(-300,100,161); p=proj(q,np.c_[np.full(161,46.45),y,np.full(161,z)]); o=np.argsort(p[:,0]); return np.interp(u,p[o,0],p[o,1])
def rim(y,T): return [(9.49*np.sin(t),y-.2017*(T-5)+12.26*np.cos(t),T+.1514*12.26*np.cos(t)) for t in np.linspace(0,2*np.pi,73)]
def funnel(q,k):
    T=69.94-q[9]*float(s(FY[k])); p=proj(q,rim(FY[k],T)); o=[]
    for u,v in TOP[k]:
        c=[p[i,1]+(p[i+1,1]-p[i,1])*(u-p[i,0])/(p[i+1,0]-p[i,0]) for i in range(72) if (p[i,0]-u)*(p[i+1,0]-u)<=0 and p[i,0]!=p[i+1,0]]; o.append((min(c) if c else p[:,1].min()+20)-v)
    p=proj(q,rim(FY[k],T-6.)); return T,o,(p[:,0].min()+p[:,0].max())/2-MID[k]
head_=lambda y,zb,h:(0,y-.185*(h-zb),h)
def res(w):
    q=w[:10]; r=[(proj(q,CX)-CU).ravel(),proj(q,[STEM[0]])[0]-STEM[1],[row(q,u,-5.9)-v for u,v in rail],[row(q,p[0],-4.16)-p[1] for _,p in Aw]]
    for k in range(4): T,o,m=funnel(q,k); r+=[np.array(o)*.6,[m*.5]]
    for (y,zb,uv),h in zip(MAST,w[10:12]*100): r.append((proj(q,[head_(y,zb,h)])[0]-uv)*.5)
    r.append([(q[7]-1.92)*6,(q[9]-1.137)*400,(q[8]-1.2)*2]); return np.concatenate([np.ravel(x) for x in r])
w0=np.r_[7.743,.477,1.746,-1.981,4.416,7.958,-.546,2.29,.958,1.137,1.42,1.44]; b=least_squares(res,w0,x_scale=np.maximum(np.abs(w0),.1),loss='soft_l1',f_scale=2.,max_nfev=600); q=b.x[:10]; e=np.hypot(*(proj(q,CX)-CU).T)
if __name__=='__main__':
    print('C Deck lights: median %.2f px, largest %.1f'%(np.median(e),e.max())); print('camera for photoset.py:',[round(float(v),5) for v in(q[0]*1000,q[7]*1000,q[8]*1000,*q[1:4],*(q[4:7]*100))],'curve x %.3f'%q[9])
    for k in range(4): T,o,m=funnel(q,k); print('funnel',k+1,'top %.1f ft over its deck, off by'%T,np.round(o,1).tolist(),'px')
    print('mast heads over the Boat Deck',np.round(b.x[10:12]*100,1).tolist())
    R=cv2.Rodrigues(np.array(q[1:4]))[0]
    def at(u,v,x):
        d=R.T@np.array([(u-q[7]*1000)/(q[0]*1000),(v-q[8]*1000)/(q[0]*1000),1.]); c=q[4:7]*100; p=c+(x-c[0])/d[0]*d; return round(float(p[1]),1),round(float(p[2]-q[9]*float(s(p[1]))),1)
    for n,u,v in(('A Deck, forward: windows from',1771,1491),('to',1548,1518),('windows from',1494,1524),('to',1032,1566),('pillars',1829.6,1475),('and',1873.5,1470),('foot of the after sweep',995,1582),('B Deck pillars',1886,1565),('and',1916,1560)): print(n,at(u,v,46.3),end='; ')
    print()
