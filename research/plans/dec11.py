"""Lines White Star's December 1911 Titanic plan up with the traced decks. dec11.py -> dec11.json {deck:[a,b,c,d,e,f]}: px=a*y+b*x+c, py=d*y+e*x+f (ship feet, x to starboard, y to the bow)"""
import cv2,json,numpy as np,sys
SRC=sys.argv[1]; v=cv2.imread(SRC,0)
bl=cv2.GaussianBlur(v,(0,0),14); dk=((bl.astype('i2')-v)>26).astype('u1')
G={'A':(3289,6.05,858),'C':(3289,6.05,2030),'D':(3289,6.05,2680),'E':(3289,6.05,3288)}; box={'A':(1150,4000,580,1150),'C':(1340,4130,1740,2350),'D':(2200,4140,2380,2990),'E':(1270,4140,3180,3630)}
KEEP={'A':(20,140),'C':(-225,130),'D':(20,130),'E':(-330,130)}; out={}
for d in G:
    x0,x1,y0,y1=box[d]; m=np.zeros_like(dk); m[y0:y1,x0:x1]=dk[y0:y1,x0:x1]; dt=np.minimum(cv2.distanceTransform(1-m,cv2.DIST_L2,5),14)
    R=json.load(open(f'../../blender/plans/{d}.json'))['rooms']; Pt=[]
    for r in R:
        if not(r['k'][:1]=='F' and r['k'][1:2].isdigit() or r['k'] in('BR','CASING','STEWARDESS')): continue
        P=np.array(r['p'])
        for a,b in zip(P,np.roll(P,-1,0)):
            n=int(np.hypot(*(b-a))/.5)+1; Pt+=[a+(b-a)*t for t in np.linspace(0,1,n)]
    Pt=np.array(Pt); lo,hi=KEEP[d]; Pt=Pt[(Pt[:,1]>lo)&(Pt[:,1]<hi)]; X,Y=Pt[:,0],Pt[:,1]
    c,s,f=G[d]; p=np.array([s,0,c,0,s,f],float)
    def cost(p): u=np.clip(p[0]*Y+p[1]*X+p[2],0,v.shape[1]-1).astype(int); w=np.clip(p[3]*Y+p[4]*X+p[5],0,v.shape[0]-1).astype(int); return dt[w,u].mean()
    best=min(((cost(np.array([s+ds,0,c+dc,0,s+ds,f+df])),ds,dc,df) for ds in np.arange(-.25,.26,.05) for dc in range(-42,43,3) for df in range(-24,25,3)))
    _,ds,dc,df=best; p=np.array([s+ds,0,c+dc,0,s+ds,f+df]); step=np.array([.02,.02,2,.01,.05,2]); b=cost(p)
    for it in range(400):
        ch=False
        for k in range(6):
            for g in(1,-1):
                q=p.copy(); q[k]+=g*step[k]; c2=cost(q)
                if c2<b-1e-6: p,b,ch=q,c2,True
        if not ch: step*=.5
        if step.max()<1e-4: break
    out[d]=[round(float(t),5) for t in p]; print(d,len(Pt),'cost px',round(float(b),2),out[d])
json.dump(out,open('dec11.json','w'))
im=cv2.imread(SRC)
for d in G:
    p=out[d]; R=json.load(open(f'../../blender/plans/{d}.json'))['rooms']
    for r in R:
        q=np.array([(p[0]*y+p[1]*x+p[2],p[3]*y+p[4]*x+p[5]) for x,y in r['p']]); cv2.polylines(im,[(q*4).astype(int)],True,(255,60,0) if r['k'][:1]=='F' else (0,150,0),1,cv2.LINE_AA,2)
o=[cv2.resize(im[1730:2350,1340:2760],None,fx=1.35,fy=1.35),cv2.resize(im[1730:2350,2710:4130],None,fx=1.35,fy=1.35)]; cv2.imwrite('v1.jpg',np.vstack(o))
