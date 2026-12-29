"""photofit.py: lays an old photograph on the model by itself. Started by web_next/tools/photofit.mjs, which draws the model from the camera found so far and asks where the points lie in the room.
Both pictures are turned into the direction of their edges (dark on light counts like light on dark), small patches round corners of the model are looked for in the photograph,
and from the pairs that agree with one another come place, direction and lens. What does not agree is moved furniture, or a fault of the room: see the arrows in <out>_fit.jpg."""
import sys,json,math,numpy as np,cv2
from scipy.optimize import least_squares
def field(g,s):
    g=cv2.GaussianBlur(g.astype(np.float32),(0,0),s); x=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3); y=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3); m=np.hypot(x,y); n=cv2.GaussianBlur(m,(0,0),22)+2.5; w=np.minimum(m/n,2.5)/(m+1e-3)/2.5; a=(x*x-y*y)/(m+1e-3); b=2*x*y/(m+1e-3); return np.dstack([a*w,b*w]).astype(np.float32),m
class Fit:
    def __init__(s,photo,W,H,k): s.an=[]; s.W,s.H=W,H; s.c00=np.array([W/2,H/2]); s.photo=cv2.resize(cv2.imread(photo),(W,H),interpolation=cv2.INTER_AREA); s.pg=cv2.cvtColor(s.photo,cv2.COLOR_BGR2GRAY); s.k=k
    def pick(s,model,R,half,sig):
        M=cv2.imread(model); M=cv2.resize(M,(s.W,s.H)) if M.shape[:2]!=(s.H,s.W) else M; g=cv2.cvtColor(M,cv2.COLOR_BGR2GRAY); fm,mm=field(g,sig); fp,mp=field(s.pg,sig); s.model=M
        q=cv2.createCLAHE(6.,(12,9)).apply(g); c=cv2.goodFeaturesToTrack(cv2.GaussianBlur(q,(0,0),sig),1500,.002,max(11,half//4),blockSize=11); out=[]
        for (x,y) in c[:,0]:
            x,y=int(x),int(y); x0,y0=x-half,y-half
            if x0<2 or y0<2 or x+half>s.W-2 or y+half>s.H-2: continue
            t=fm[y0:y+half,x0:x+half]; e=t.reshape(-1,2); n=np.linalg.norm(e,axis=1)
            if n.mean()<.10: continue
            a0,b0,a1,b1=max(0,x0-R),max(0,y0-R),min(s.W,x+half+R),min(s.H,y+half+R); q=cv2.matchTemplate(fp[b0:b1,a0:a1],t,cv2.TM_CCOEFF_NORMED); _,v,_,(i,j)=cv2.minMaxLoc(q); z=q.copy(); z[max(0,j-7):j+8,max(0,i-7):i+8]=-1; v2=z.max() if z.size else -1
            if v<.26 or v-v2<.025: continue
            di=dj=0.
            if 0<i<q.shape[1]-1 and 0<j<q.shape[0]-1:
                d=q[j,i-1]-2*q[j,i]+q[j,i+1]; di=.5*(q[j,i-1]-q[j,i+1])/d if abs(d)>1e-6 else 0; d=q[j-1,i]-2*q[j,i]+q[j+1,i]; dj=.5*(q[j-1,i]-q[j+1,i])/d if abs(d)>1e-6 else 0
            out.append((x,y,a0+i+di+half,b0+j+dj+half,float(v),float(v-v2)))
        out.sort(key=lambda r:-(r[4]+2*r[5])); n={}; s.m=[]   # the best of every part of the picture, so that one busy corner does not decide alone
        for r in out:
            k=(r[0]*9//s.W,r[1]*7//s.H); n[k]=n.get(k,0)+1
            if n[k]<=9: s.m.append(r)
        return [[r[0],r[1]] for r in s.m]
    def seed(s,cam,X,uv):   # a first camera from a few pairs given by eye
        import photocam; q=[[*b,*a] for a,b in zip(X,uv) if a is not None]; s.an=q; c,e,_,_=photocam.solve(dict(pts=q,pp='free' if len(q)>8 else [cam[1]*s.k,cam[2]*s.k]),(s.W,s.H)); return dict(cam=[*(v/s.k for v in c[:3]),*c[3:]],off=[round(float(v),1) for v in e])
    def pair(s,model,out):
        M=cv2.imread(model); M=cv2.resize(M,(s.W,s.H)); o=[]
        for I in(M,s.photo):
            I=I.copy()
            for x in range(100,s.W,100): cv2.line(I,(x,0),(x,s.H),(0,255,255) if x%500 else (0,120,255),1); cv2.putText(I,str(x),(x+2,12),0,.42,(0,0,255),1)
            for y in range(100,s.H,100): cv2.line(I,(0,y),(s.W,y),(0,255,255) if y%500 else (0,120,255),1); cv2.putText(I,str(y),(2,y-3),0,.42,(0,0,255),1)
            o.append(I)
        cv2.imwrite(out,np.hstack(o),[1,86])
    def solve(s,cam,X,thr,free=False,near=9e9):
        ok=[i for i,p in enumerate(X) if p is not None]; P=np.ascontiguousarray(np.array([X[i] for i in ok],float)); uv=np.ascontiguousarray(np.array([s.m[i][2:4] for i in ok],float)); wt=np.array([s.m[i][4] for i in ok]); k=s.k; f0=cam[0]*k; c0=np.array(cam[1:3])*k; best=(0,None)
        if len(ok)<12: return None
        for q in(.82,.88,.94,1.,1.06,1.13,1.21):
            K=np.array([[f0*q,0,c0[0]],[0,f0*q,c0[1]],[0,0,1]])
            for sd in range(2):
                cv2.setRNGSeed(sd+7); g,r,t,inl=cv2.solvePnPRansac(P,uv,K,None,iterationsCount=1500,reprojectionError=thr*1.6,confidence=.9999,flags=cv2.SOLVEPNP_EPNP)
                if not g or inl is None: continue
                Rm,_=cv2.Rodrigues(r)
                if len(inl)>best[0] and np.linalg.norm((-Rm.T@t).ravel()-np.array(cam[6:]))<near: best=(len(inl),(q*f0,r.ravel(),(-Rm.T@t).ravel()))
        if best[1] is None: best=(0,(f0,np.array(cam[3:6]),np.array(cam[6:])))
        def proj(p): Rm,_=cv2.Rodrigues(p[1:4]); q=(P-p[4:7])@Rm.T; z=np.where(np.abs(q[:,2])<1e-3,1e-3,q[:,2]); c=p[7:9] if free else c0; F=np.exp(p[0]); return np.c_[c[0]+F*q[:,0]/z,c[1]+F*q[:,1]/z],q[:,2]
        f,r,t=best[1]; p=np.r_[np.log(f),r,t]; p=np.r_[p,c0] if free else p
        for T in(thr*2,thr*1.4,thr,thr):
            u,z=proj(p); e=np.hypot(*(u-uv).T); I=(e<T)&(z>.3)
            if I.sum()<10: return None
            A=np.array(s.an,float); na=.5*math.sqrt(max(20,I.sum())/max(1,len(A)))   # the points read by eye keep a say: together about a quarter of that of the pairs found
            def res(q):
                u,z=proj(q); r=((u-uv)*wt[:,None])[I].ravel()
                if len(A): Rm,_=cv2.Rodrigues(q[1:4]); h=(A[:,2:5]-q[4:7])@Rm.T; c=q[7:9] if free else c0; F_=np.exp(q[0]); g=np.c_[c[0]+F_*h[:,0]/h[:,2],c[1]+F_*h[:,1]/h[:,2]]-A[:,:2]; g=g/np.maximum(1,np.hypot(*g.T)[:,None]/7); r=np.r_[r,g.ravel()*na*.35]
                return np.r_[r,(q[7:9]-s.c00)*.04] if free else r
            p=least_squares(res,p,loss='soft_l1',f_scale=thr*.4,max_nfev=200).x
        u,z=proj(p); e=np.hypot(*(u-uv).T); I=e<thr; s.last=(uv,u,e,I); c=p[7:9] if free else c0
        return dict(cam=[float(np.exp(p[0])/k),*[float(v/k) for v in c],*map(float,p[1:7])],n=int(I.sum()),of=len(ok),med=float(np.median(e[I])),spread=[float(v) for v in uv[I].max(0)-uv[I].min(0)])
    def draw(s,out):
        uv,u,e,I=s.last; o=s.photo.copy()
        for a,b,q,i in zip(uv,u,e,I):
            if i or q<60: cv2.arrowedLine(o,tuple(int(v) for v in b),tuple(int(v) for v in a),(0,220,0) if i else (0,0,255),2,tipLength=.3); cv2.circle(o,tuple(int(v) for v in b),2,(0,255,255),-1)
        h=cv2.addWeighted(s.photo,.5,s.model,.5,0); cv2.imwrite(out,np.hstack([o,h]),[1,86])
F=None
for l in sys.stdin:
    J=json.loads(l); c=J['do']
    try:
        if c=='open': F=Fit(J['photo'],J['W'],J['H'],J['k']); r=1
        elif c=='pick': r=F.pick(J['model'],J['R'],J['half'],J['sig'])
        elif c=='solve': r=F.solve(J['cam'],J['X'],J['thr'],J.get('free',False),J.get('near',9e9))
        elif c=='seed': r=F.seed(J['cam'],J['X'],J['uv'])
        elif c=='pair': F.pair(J['model'],J['out']); r=1
        elif c=='draw': F.draw(J['out']); r=1
        print(json.dumps(r),flush=True)
    except Exception as x: print(json.dumps({'err':repr(x)}),flush=True)
