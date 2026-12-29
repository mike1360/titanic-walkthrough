"""photocam.py job.json [more.json] : finds where an old photograph was taken, from points that are known both in the picture and in the room.
job: {"space":"recep","file":"refs3/x.jpg","pp":"centre" or "free" or [cx,cy],"pts":[[u,v, x,y,z,"what it is"],...]}   u,v in pixels of the file; x,y,z in feet in the frame of the space
At least 6 points, better 10 to 14, spread over the picture and in depth. "pp":"free" only with 9 or more, when the picture was cropped.
Prints the camera as the page wants it (web_next/src/photos.js, field cam) and how far each point is off. A point more than 1 % of the width off is wrong or the room is: look before leaving it out."""
import json,sys,numpy as np,cv2
from scipy.optimize import least_squares
def solve(J,size):
    W,H=size; P=np.array([q[:5] for q in J['pts']],float); uv,X=np.ascontiguousarray(P[:,:2]),np.ascontiguousarray(P[:,2:5]); pp=J.get('pp','centre'); c0=np.array([W/2,H/2] if isinstance(pp,str) else pp,float); free=pp=='free'
    def proj(p):
        f=np.exp(p[0]); c=p[7:9] if free else c0; R,_=cv2.Rodrigues(p[1:4]); q=(X-p[4:7])@R.T; z=np.where(np.abs(q[:,2])<1e-3,1e-3,q[:,2]); return np.c_[c[0]+f*q[:,0]/z,c[1]+f*q[:,1]/z],q[:,2]
    def res(p):
        a,z=proj(p); r=((a-uv)/W*1000).ravel(); r=np.r_[r,np.where(z<.3,(.3-z)*400,0)]
        return np.r_[r,(p[7:9]-c0)/W*60] if free else r
    best=None
    for k in(.55,.7,.85,1.,1.2,1.5,2.,2.8):
        K=np.array([[k*W,0,c0[0]],[0,k*W,c0[1]],[0,0,1]])
        for flag in(cv2.SOLVEPNP_SQPNP,cv2.SOLVEPNP_EPNP):
            try: ok,r,t=cv2.solvePnP(X,uv,K,None,flags=flag)
            except cv2.error: continue
            if not ok: continue
            R,_=cv2.Rodrigues(r); p0=np.r_[np.log(k*W),r.ravel(),(-R.T@t).ravel()]; p0=np.r_[p0,c0] if free else p0
            try: s=least_squares(res,p0,loss='soft_l1',f_scale=4.,max_nfev=400)
            except ValueError: continue
            if best is None or s.cost<best.cost: best=s
    p=best.x; a,z=proj(p); e=np.hypot(*(a-uv).T); c=p[7:9] if free else c0
    return [float(np.exp(p[0])),float(c[0]),float(c[1]),*map(float,p[1:4]),*map(float,p[4:7])],e,a,z
if __name__=='__main__':
    for f in sys.argv[1:]:
        J=json.load(open(f)); I=cv2.imread(J['file']); H,W=I.shape[:2]; cam,e,a,z=solve(J,(W,H)); R,_=cv2.Rodrigues(np.array(cam[3:6])); d=R[2]
        print(f"{J['file']} {W}x{H}: camera at {np.round(cam[6:],2)} looking {np.round(d,2)}, tilt {np.degrees(np.arcsin(R[0][2])):.1f} deg, picture {np.degrees(2*np.arctan(W/2/cam[0])):.0f} deg wide; error mean {e.mean():.1f} px ({e.mean()/W*100:.2f} %), worst {e.max():.1f}")
        for q,x in zip(J['pts'],e): print(f"   {x:6.1f} px  {'<-- ' if x>W*.01 else ''}{q[5] if len(q)>5 else ''} {q[:5]}")
        print('cam:',json.dumps([round(v,5) for v in cam]))
        for (u,v),(u2,v2) in zip([q[:2] for q in J['pts']],a): cv2.circle(I,(int(u),int(v)),max(3,W//250),(0,220,0),-1); cv2.line(I,(int(u),int(v)),(int(u2),int(v2)),(0,0,255),max(2,W//600))
        k=min(1,1600/W); cv2.imwrite(f.rsplit('.',1)[0]+'_check.jpg',cv2.resize(I,None,fx=k,fy=k,interpolation=cv2.INTER_AREA))
