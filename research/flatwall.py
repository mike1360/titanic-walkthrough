"""flatwall.py : flattens a wall out of an old photograph with the camera of photoset.py, so that its parts can be measured in feet like a drawing.
wall(scan, web picture, camera, point(u,v)->xyz, (u0,u1,v0,v1), pixels a foot) -> picture; u to the right as given"""
import cv2,numpy as np
def fit(scan,web):   # where the web picture (cut from the scan) lies in the scan: 2x3 matrix, web pixels -> scan pixels
    a=cv2.cvtColor(web,6); s=a.shape[1]/scan.shape[1]; b=cv2.resize(cv2.cvtColor(scan,6),None,fx=s,fy=s,interpolation=cv2.INTER_AREA); o=cv2.SIFT_create(6000); ka,da=o.detectAndCompute(a,None); kb,db=o.detectAndCompute(b,None); m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.7*q.distance]
    M,ok=cv2.estimateAffinePartial2D(np.float32([ka[p.queryIdx].pt for p in m]),np.float32([kb[p.trainIdx].pt for p in m]),ransacReprojThreshold=1.); return M/s,int(ok.sum())
def wall(I,M,cam,P,box,s):
    f,cx,cy,*r=cam[:6]; R,_=cv2.Rodrigues(np.array(r)); C=np.array(cam[6:]); u0,u1,v0,v1=box; w,h=int(abs(u1-u0)*s),int((v1-v0)*s); u,v=np.meshgrid(u0+(u1-u0)*(np.arange(w)+.5)/w,v1-(np.arange(h)+.5)/s); q=(np.stack(np.broadcast_arrays(*P(u,v)),-1)-C)@R.T; x,y=cx+f*q[...,0]/q[...,2],cy+f*q[...,1]/q[...,2]
    return cv2.remap(I,(M[0,0]*x+M[0,1]*y+M[0,2]).astype('f4'),(M[1,0]*x+M[1,1]*y+M[1,2]).astype('f4'),cv2.INTER_AREA)
