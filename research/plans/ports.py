"""Windows and portholes along the ship's side, from the dark marks on White Star's December 1911 plan. ports.py <love_full.jpg> -> ../../blender/plans/ports.json {deck:{P:[[y,width],...],S:[...]}}"""
import cv2,json,numpy as np,sys
v=cv2.cvtColor(cv2.imread(sys.argv[1]),cv2.COLOR_BGR2GRAY).astype('f4'); T=json.load(open('dec11.json')); out={}; dbg=[]
RANGE={'C':{-1:(-331,132),1:(-331,132)},'D':{-1:(-60,133),1:(-60,133)},'E':{1:(-333,133)}}
for d,S in RANGE.items():
    p=T[d]; f=lambda x,y:(p[0]*y+p[1]*x+p[2],p[3]*y+p[4]*x+p[5]); R=json.load(open(f'../../blender/plans/{d}.json'))['rooms']; out[d]={}
    pts=np.array([q for r in R for q in r['p']])
    for s,(a,b) in S.items():
        Y=np.arange(a,b,.1); hull=np.array([np.max(np.r_[0,(pts[np.abs(pts[:,1]-y)<9,0]*s)]) for y in np.arange(a,b,4)]); hull=np.interp(Y,np.arange(a,b,4),cv2.GaussianBlur(hull.reshape(-1,1),(1,9),0).ravel() if 0 else hull)
        O=np.arange(-1.2,3.4,.2); G=np.array([cv2.remap(v,np.array([f(s*(h+o),y)[0] for h,y in zip(hull,Y)],'f4')[None],np.array([f(s*(h+o),y)[1] for h,y in zip(hull,Y)],'f4')[None],cv2.INTER_LINEAR)[0] for o in O]); m1=cv2.blur(G,(401,1)); sd=np.sqrt(np.maximum(cv2.blur(G*G,(401,1))-m1*m1,0)); sd=cv2.GaussianBlur(sd,(0,0),1.1,sigmaY=.8); pick=sd.argmax(0); pick=cv2.medianBlur(pick.astype('u1').reshape(1,-1),255 if len(Y)>600 else 101).ravel().astype(int); Q=[G[np.clip(pick+e,0,len(O)-1),np.arange(len(Y))] for e in(-1,0,1)]; o=float(np.median(O[pick])); k=float(sd[pick,np.arange(len(Y))].mean())
        q=np.mean(Q,0); q=cv2.GaussianBlur(q.reshape(1,-1),(0,0),2.5).ravel(); base=cv2.blur(q.reshape(1,-1),(301,1)).ravel(); lo=cv2.erode(q.reshape(1,-1),np.ones((1,301),'u1')).ravel(); hi=cv2.dilate(q.reshape(1,-1),np.ones((1,301),'u1')).ravel(); m=q<lo+.42*(hi-lo); L=[]; i=0
        while i<len(m):
            if m[i]:
                j=i
                while j+1<len(m) and m[j+1]: j+=1
                w=(j-i+1)*.1
                if .9<w<5: L.append([round(float(Y[(i+j)//2]),1),round(w,1)])
                i=j
            i+=1
        out[d]['P' if s<0 else 'S']=L; g=np.diff([y for y,_ in L]); print(d,'port' if s<0 else 'stb','offset',round(o,1),'contrast',round(float(k),1),len(L),'marks; gaps',np.round(np.percentile(g,[5,25,50,75,95]),1)); print(' '.join(f'{y:g}/{w:g}' for y,w in L))
json.dump(out,open('../../blender/plans/ports.json','w'),separators=(',',':'))
