"""liftbox.py <raw room> x0,x1,y0,y1,z0,z1 factor [soft=ft] : a deep porch or passage whose light came out too low gets more of it, evenly, fading in over `soft` feet from the faces of the box. Works on raw/<room>/lm.npy; pack the room again afterwards."""
import sys,os,numpy as np,lightpic
r=sys.argv[1]; x0,x1,y0,y1,z0,z1=map(float,sys.argv[2].split(',')); K=float(sys.argv[3]); S=float(next((a[5:] for a in sys.argv if a.startswith('soft=')),2.5)); R=f'raw/{r}/'; a=np.load(R+'lm.npy'); G,acc,_,_=lightpic.read(R+'room.glb'); N=a.shape[0]; done=np.zeros((N,N),bool); c=0
lo,hi=np.array([x0,y0,z0]),np.array([x1,y1,z1])
for key,P,U,I in lightpic.painted(G,acc):
    Q=np.c_[P[:,0],-P[:,2],P[:,1]]; T=Q[I]; near=np.where(((T.max(1)>lo)&(T.min(1)<hi)).all(1))[0]
    for t in near:
        u=U[I[t]]*N; q=Q[I[t]]; i0,j0=np.floor(u.min(0)-1.5).astype(int).clip(0,N-1); i1,j1=np.ceil(u.max(0)+1.5).astype(int).clip(0,N-1); X,Y=np.meshgrid(np.arange(i0,i1+1)+.5,np.arange(j0,j1+1)+.5); d=(u[1,0]-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(u[1,1]-u[0,1])
        if abs(d)<1e-9: continue
        w1=((X-u[0,0])*(u[2,1]-u[0,1])-(u[2,0]-u[0,0])*(Y-u[0,1]))/d; w2=((u[1,0]-u[0,0])*(Y-u[0,1])-(X-u[0,0])*(u[1,1]-u[0,1]))/d; w0=1-w1-w2; e=1.6/max(np.sqrt(abs(d)),1.); ok=(w0>-e)&(w1>-e)&(w2>-e)&~done[j0:j1+1,i0:i1+1]
        p=w0[...,None]*q[0]+w1[...,None]*q[1]+w2[...,None]*q[2]; m=np.minimum(p-lo,hi-p).min(-1); f=1+(K-1)*np.clip(m/S+(1 if S==0 else 0),0,1)**1.; f[m<-.1]=1; f=np.where(ok,f,1.); a[j0:j1+1,i0:i1+1,:3]=(a[j0:j1+1,i0:i1+1,:3]*f[...,None]).astype(a.dtype); done[j0:j1+1,i0:i1+1]|=ok; c+=int((f>1.01).sum())
np.save(R+'lm_.npy',a); os.replace(R+'lm_.npy',R+'lm.npy'); print(r,'texels lifted',c)
