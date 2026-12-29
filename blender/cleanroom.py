"""The light picture of a great room, cleaned piece by piece as packdeck.py does it for the deck sections. A room is unwrapped by
Blender into pieces of any shape, so the pieces are read back from the model.  cleanroom(raw folder, light picture) -> clean picture"""
import json,numpy as np,cv2,clean,lightpic
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def islands(glb,H,W):
    b=open(glb,'rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; T=[]
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for m in G['meshes']:
        for q in m['primitives']:
            a=q['attributes']
            if not G['materials'][q['material']]['name'].startswith('m_') or 'TEXCOORD_1' not in a: continue
            u=np.array(acc(a['TEXCOORD_1'],'<f4',2)); I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().astype('i8').reshape(-1,3); T.append(u[I])
    T=np.concatenate(T); _,g=np.unique(np.round(T.reshape(-1,2)*65536).astype('i8'),axis=0,return_inverse=True); g=g.ravel().reshape(-1,3); k=g.max()+1
    e=np.concatenate([g[:,[0,1]],g[:,[1,2]]]); _,lab=connected_components(coo_matrix((np.ones(len(e),'u1'),(e[:,0],e[:,1])),(k,k)),directed=False); L=lab[g[:,0]]; o=np.argsort(L,kind='stable'); at=np.r_[0,np.flatnonzero(np.diff(L[o]))+1,len(o)]; return T*np.array([W,H]),[o[a:z] for a,z in zip(at[:-1],at[1:])]
def cleanroom(glb,a,inst=None):
    H,W=a.shape[:2]; under=lightpic.cover(glb,W,inst=inst)>0 if H==W else np.zeros((H,W),bool); c=np.nan_to_num(a[...,:3]); T,S=islands(glb,H,W); K=np.ones((3,3),'u1'); D=[]
    for s in S:
        t=T[s]; x0,y0=np.floor(t.min((0,1))).astype(int)-2; x1,y1=np.ceil(t.max((0,1))).astype(int)+2; x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,W),min(y1,H)
        if x1-x0<1 or y1-y0<1: continue
        m=np.zeros((y1-y0,x1-x0),'u1'); p=np.round((t-np.array([x0,y0])-.5)*16).astype('i4')
        for f in p: cv2.fillConvexPoly(m,f,1,cv2.LINE_8,4)
        q=c[y0:y1,x0:x1].astype('f4'); l=q.mean(2); inn=m>0
        if inn.sum()<1: continue
        core=cv2.erode(m,K)>0; core=core if core.sum()>8 else inn; v=l[core]; v=v[v>.04*np.percentile(v,97)]; md=float(np.median(v)) if len(v) else 0.; big=inn.sum()>40000; low=(.012 if inst else .03 if big else .10)*md
        near=cv2.dilate(cv2.erode(cv2.blur(l*core,(3,3))/np.maximum(cv2.blur(core.astype('f4'),(3,3)),1e-3),K),np.ones((9,9),'u1')); black=(~core)|(l<low); hid=black|((l<.30*near)&(cv2.dilate(((l<low)&core).astype('u1'),np.ones((9,9),'u1'))>0)); hid0=hid; hid=hid|under[y0:y1,x0:x1]; hid|=lightpic.lines(l,~hid); w=(~hid).astype('f4'); rim=cv2.dilate(hid0.astype('u1'),K)>0; w[rim&~hid]=.12
        if w.sum()<.5: w=inn.astype('f4')
        n_,lab,st,_=cv2.connectedComponentsWithStats((hid0&core).astype('u1'),connectivity=8); big_=st[:,4]>=7; big_[0]=False; ao=1-.40*np.minimum(cv2.GaussianBlur(big_[lab].astype('f4'),(0,0),1.7)*1.3,1)   # raised work keeps a soft shadow on the wall around it
        D.append([(slice(y0,y1),slice(x0,x1)),inn,clean.fill(q,w),ao])
    # all pieces side by side with a mirrored margin, so the filter never looks across to a neighbour
    pad=12; o=sorted(range(len(D)),key=lambda i:-D[i][2].shape[0]); x=y=hh=0; P={}; BW=4096
    for i in o:
        h,w=D[i][2].shape[0]+2*pad,D[i][2].shape[1]+2*pad
        if x+w>BW and x: x=0; y+=hh; hh=0
        P[i]=(x,y); x+=w; hh=max(hh,h)
    A=np.zeros((y+hh,BW,3),'f4')
    for i,(x,y) in P.items(): b=np.pad(D[i][2],((pad,pad),(pad,pad),(0,0)),'symmetric'); A[y:y+b.shape[0],x:x+b.shape[1]]=b[:,:BW-x]
    A=clean.tint(clean.even(clean.denoise(np.clip(A,0,60)))); out=np.zeros((H,W,3),'f4');
    for i,(x,y) in P.items():
        h,w=D[i][2].shape[:2]; r=A[y+pad:y+pad+h,x+pad:x+pad+w]; sp=r if min(h,w)<9 or D[i][1].sum()>40000 else clean.spots(r); f=np.clip(r.mean(2)/np.maximum(sp.mean(2),1e-6),0,1); D[i][2]=sp*np.maximum(1-.65*(1-f),.5)[...,None]*D[i][3][...,None]   # small dark spots stay at two thirds of their strength
    for grow in(9,5,3,0):   # the margin first, then the pieces themselves on top
        for s,inn,r,_ in D:
            m=cv2.dilate(inn.astype('u1'),np.ones((grow,grow),'u1'))>0 if grow else inn; out[s][m]=r[m]
    m=out.max(2)>0; inv=(~m).astype('u1'); _,lb=cv2.distanceTransformWithLabels(inv,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); lut=np.zeros((lb.max()+1,3),'f4'); lut[lb[m]]=out[m]; print(len(D),'pieces of light cleaned'); return np.maximum(lut[lb],0),m
