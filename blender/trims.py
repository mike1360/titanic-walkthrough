"""Light of raised work on walls (beads, casings, skirtings, rails). It is measured at its corners, and a corner that lies behind a mirror or a wardrobe is black, so the whole length up to it went black.
Each corner is compared with the wall it stands on, whose own light is known point by point (out, the finished light picture), and is not allowed to fall far below it."""
import json,struct,numpy as np
from scipy.spatial import cKDTree
def relight(src,dst,out,limit=.62):   # limit: how far below its due a corner must fall before it is lifted
    b=bytearray(open(src,'rb').read()); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(bytes(b[20:20+n])); at0=20+n+8; H=out.shape[0]; FT=1.
    def acc(i,view=False):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; t=np.dtype({5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[a['componentType']]); return np.frombuffer(b,t,count=a['count']*k,offset=at0+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    M=[(nd['name'],J['meshes'][nd['mesh']]['primitives']) for nd in J['nodes'] if 'mesh' in nd and not nd['name'].startswith(('I_','SOLID'))]; S=[]; SN=[]; SL=[]; rng=np.random.default_rng(3)
    for name,ps in M:
        for p in ps:
            if not J['materials'][p['material']]['name'].startswith('m_'): continue   # m_: lit by the picture, t_: lit at its corners
            P=acc(p['attributes']['POSITION']).astype('f8'); U=acc(p['attributes']['TEXCOORD_1']); I=acc(p['indices']).reshape(-1,3).astype(int); A,B,C=P[I[:,0]],P[I[:,1]],P[I[:,2]]; X=np.cross(B-A,C-A); ar=np.linalg.norm(X,axis=1)/2; ok=ar>1e-5; I,A,B,C,X,ar=I[ok],A[ok],B[ok],C[ok],X[ok],ar[ok]
            if not len(I): continue
            m=np.maximum(2,np.ceil(ar*5)).astype(int); T=np.repeat(np.arange(len(I)),m); r=rng.random((len(T),2)); f=r.sum(1)>1; r[f]=1-r[f]; w=np.c_[1-r.sum(1),r]
            S.append(A[T]*w[:,:1]+B[T]*w[:,1:2]+C[T]*w[:,2:]); SN.append((X/(2*ar[:,None]))[T]); uv=U[I[T,0]]*w[:,:1]+U[I[T,1]]*w[:,1:2]+U[I[T,2]]*w[:,2:]; SL.append(out[np.clip((uv[:,1]*H).astype(int),0,H-1),np.clip((uv[:,0]*H).astype(int),0,H-1)])
    if not S: open(dst,'wb').write(b); return 0
    S,SN,SL=map(np.concatenate,(S,SN,SL)); tree=cKDTree(S); raised=0; total=0
    for name,ps in M:
        for p in ps:
            if 'COLOR_0' not in p['attributes'] or J['materials'][p['material']]['name'].startswith('m_'): continue
            c=acc(p['attributes']['COLOR_0']); P=acc(p['attributes']['POSITION']).astype('f8'); N=acc(p['attributes']['NORMAL']); d,ix=tree.query(P,k=10,distance_upper_bound=.75,workers=2); far=~np.isfinite(d); ix=np.where(far,0,ix); D=((P[:,None]-S[ix])*SN[ix]).sum(2); good=(~far)&(D>-.03)&(D<.42)&(np.abs(SN[ix][...,1])<.5); g=good.any(1)
            if g.sum()<8: continue
            w=good/(d+.05); w=np.where(good,w,0); w/=np.maximum(w.sum(1,keepdims=True),1e-9); W=(SL[ix]*w[...,None]).sum(1); face=((SN[ix]*w[...,None]).sum(1)*N).sum(1)
            lin=(c[:,:3]/65535.)**2; l=lin.mean(1); wl=W.mean(1); q=g&(wl>np.percentile(wl[g],20))&(face>.6)&(l>1e-4)
            if q.sum()<8: q=g&(l>1e-4)
            if q.sum()<4: continue
            r0=float(np.median(l[q]/np.maximum(wl[q],1e-6))); least=np.where(N[:,1]<-.5,.34,np.where(face>.6,.80,.58)); up=g&(l<limit*least*r0*wl); total+=len(P); raised+=int(up.sum()); lin[up]=W[up]*(r0*least[up])[:,None]; c[up,:3]=np.clip(np.sqrt(np.clip(lin[up],0,1))*65535,0,65535).astype('u2')
    open(dst,'wb').write(b); return raised,total
