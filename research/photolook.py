"""photolook.py x,y,z yaw_deg_from_x pitch_deg fov_deg W H [roll] : a camera set by eye, in the form the page wants (field cam in web_next/src/photos.js). fov is the width of the picture."""
import sys,math,json,numpy as np,cv2
def cam(p,d,fov,W,H,roll=0.,cx=None,cy=None):
    d=np.array(d,float); d/=np.linalg.norm(d); r=np.cross(d,(0,0,1.)); r/=np.linalg.norm(r); n=np.cross(d,r); a=math.radians(roll); r,n=r*math.cos(a)+n*math.sin(a),n*math.cos(a)-r*math.sin(a)
    v,_=cv2.Rodrigues(np.array([r,n,d])); return [round(float(q),5) for q in(W/2/math.tan(math.radians(fov)/2),W/2 if cx is None else cx,H/2 if cy is None else cy,*v.ravel(),*p)]
if __name__=='__main__':
    p=[float(v) for v in sys.argv[1].split(',')]; y,q,f,W,H=[float(v) for v in sys.argv[2:7]]; y,q=math.radians(y),math.radians(q); print(json.dumps(cam(p,(math.cos(y)*math.cos(q),math.sin(y)*math.cos(q),math.sin(q)),f,W,H,*[float(v) for v in sys.argv[7:8]])))
