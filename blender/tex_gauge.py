"""The depth scale on the end wall of the swimming bath (tex/b_gauge2.jpg), after the photograph of the empty bath, Commons SFA022806878: figures 1 to 6 standing on their lines, a small FT after the 6. 128 x 1792 points, 256 to the foot, measured from the floor of the tank."""
import os,cv2,numpy as np
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex/')
H,W=1792,128; K=256.; i=np.full((H,W,3),(222,230,232),np.uint8); rng=np.random.default_rng(4); n=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype('f4'),(0,0),6); i=np.clip(i+(n/n.std()*1.6)[...,None],0,255).astype(np.uint8); ink=(38,36,34); D=cv2.FONT_HERSHEY_DUPLEX
y=lambda f:int(H-f*K)
for f in range(1,7):
    cv2.line(i,(0,y(f)),(72,y(f)),ink,5,cv2.LINE_AA); t=str(f); fs=3.05; (w,h),_=cv2.getTextSize(t,D,fs,8); s=94/h; cv2.putText(i,t,(int(38-w*s/2),y(f)-22),D,fs*s,ink,9,cv2.LINE_AA)
(w,h),_=cv2.getTextSize('FT',D,1.,3); s=46/h; cv2.putText(i,'F',(74,y(6)-22),D,s*1.0,ink,5,cv2.LINE_AA); cv2.putText(i,'T',(101,y(6)-22),D,s*1.0,ink,5,cv2.LINE_AA)
cv2.rectangle(i,(0,0),(3,H),(176,184,186),-1); cv2.rectangle(i,(W-4,0),(W,H),(176,184,186),-1); cv2.imwrite(T+'b_gauge2.jpg',i,[1,94])
