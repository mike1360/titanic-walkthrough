"""Finds wall pieces lit far brighter (or darker) than the pieces beside them: python brightcheck.py <room> ...   Reads the packed light picture as the page shows it, prints the place of each odd piece."""
import json,sys,os,numpy as np,cv2
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
PUB=os.environ.get('PUBDIR','../web_next/public')
def load(i):
    b=open(f'raw/{i}/room.glb','rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.array(np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s)))
    P,U,M=[],[],[]
    for nd in G['nodes']:
        if 'mesh' not in nd or nd.get('name','').startswith('I_') or nd.get('name')=='SOLID': continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']; m=G['materials'][q['material']]['name']
            if not m.startswith('m_') or 'TEXCOORD_1' not in a: continue
            I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().astype('i8').reshape(-1,3); p=acc(a['POSITION'],'<f4',3)+np.array(nd.get('translation',(0,0,0))); P.append(np.c_[p[:,0],-p[:,2],p[:,1]][I]); U.append(acc(a['TEXCOORD_1'],'<f4',2)[I]); M+= [m]*len(I)
    return np.concatenate(P),np.concatenate(U),np.array(M)
for i in sys.argv[1:]:
    P,U,M=load(i); L=cv2.imread(f'{PUB}/{i}/lm.jpg',cv2.IMREAD_UNCHANGED).astype('f4'); L=(L[...,:3].mean(2)/255)**2; H,W=L.shape; N=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]); A=np.linalg.norm(N,axis=1)/2; N=N/np.maximum(2*A[:,None],1e-9); T=U*np.array([W,H]); B=np.zeros(len(P),'f4')
    for k in range(len(P)):
        t=T[k]; w=np.array([[.34,.33,.33],[.6,.2,.2],[.2,.6,.2],[.2,.2,.6]])@t; x=np.clip(w[:,0].astype(int),0,W-1); y=np.clip(w[:,1].astype(int),0,H-1); B[k]=np.median(L[y,x])
    c=P.mean(1); out=[]
    for ax in np.unique(np.round(N*2).astype(int),axis=0):
        s=np.flatnonzero((np.round(N*2).astype(int)==ax).all(1)&(A>.004))
        if len(s)<8: continue
        kd=cKDTree(c[s]); d,j=kd.query(c[s],k=min(24,len(s)),distance_upper_bound=3.5); ok=np.isfinite(d); 
        for a in range(len(s)):
            q=s[j[a][ok[a]]]; q=q[M[q]==M[s[a]]]; 
            if len(q)<5: continue
            w=np.sort(B[q]); med=np.median(w); r=B[s[a]]/max(med,1e-4)
            if (r>1.9 and B[s[a]]>.10) or (r<.35 and med>.05): out.append((r,s[a],med))
    # group what lies close together
    if not out: print(i,'nothing odd'); continue
    q=np.array([o[1] for o in out]); kd=cKDTree(c[q]); pr=kd.query_pairs(.9,output_type='ndarray'); g=connected_components(coo_matrix((np.ones(len(pr)),(pr[:,0],pr[:,1])),(len(q),len(q))),directed=False)[1] if len(pr) else np.arange(len(q)); R=[]
    for k in range(g.max()+1): s=q[g==k]; R.append((A[s].sum(),np.average(c[s],axis=0,weights=A[s]),float(np.mean([o[0] for o,z in zip(out,g) if z==k])),M[s[0]],len(s),N[s[0]]))
    R.sort(key=lambda r:-r[0]); print(f'{i}: {len(R)} odd places, {sum(r[0] for r in R):.1f} sq ft'); [print(f'   {a:6.2f} sq ft  x {p[0]:7.2f} y {p[1]:8.2f} z {p[2]:5.2f}  x{r:4.1f}  {m}  facing {np.round(n,1).tolist()}') for a,p,r,m,k,n in R[:int(os.environ.get("MANY","9"))]]
