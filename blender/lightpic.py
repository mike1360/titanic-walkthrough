"""The light picture of a room, kept clean and exact (24 December 2026, after grey streaks and stains on white panelling).
cover(glb,N): which points of the picture lie under raised work (beads, casings, skirtings, rails that touch the wall). They are never seen, and the half lit ones along the edges showed as grey or dashed lines.
store(light,k,glb,jpg): every wall, floor and ceiling uses the whole range of the picture. In a dim room a wall had only some thirty steps from black to white, and each colour was rounded on its own: green and purple clouds. How far each surface was stretched goes into the model (TEXCOORD_3.x), and the page multiplies it back.
Python with numpy and OpenCV."""
import json,os,cv2,numpy as np
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def read(p):
    b=open(p,'rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n
    def acc(q):
        A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; t=np.dtype(CT[A['componentType']]); w=NC[A['type']]
        return np.array(np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or t.itemsize*w,t.itemsize)))
    return G,acc,b,base
def painted(G,acc):
    """the surfaces lit by the picture: (mesh, primitive), places, texture places in 0..1 from the top, triangles"""
    for nd in G['nodes']:
        if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID')): continue
        for k,p in enumerate(G['meshes'][nd['mesh']]['primitives']):
            if G['materials'][p['material']]['name'].startswith('m_') and 'TEXCOORD_1' in p['attributes']: yield (nd['mesh'],k),acc(p['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048,acc(p['attributes']['TEXCOORD_1']).astype('f8'),acc(p['indices']).reshape(-1,3).astype(int)
def label(G,acc,N):
    """surfaces that touch each other in the picture form one patch. Returns a number for every point of the picture (0: none) and for every corner"""
    M=np.zeros((N,N),'u1'); T=list(painted(G,acc))
    for _,P,U,I in T:
        q=np.rint((U*N-.5)*16).astype('i4')
        for t in q[I]: cv2.fillConvexPoly(M,t,1,cv2.LINE_8,4)
    n,L=cv2.connectedComponents(M,connectivity=8,ltype=cv2.CV_32S); V={}
    for key,P,U,I in T:
        c=np.clip((U[I].mean(1)*N).astype(int),0,N-1); f=L[c[:,1],c[:,0]]; v=np.zeros(len(P),int)
        for j in range(3): v[I[:,j]]=np.maximum(v[I[:,j]],f)
        a=np.clip((U*N).astype(int),0,N-1); z=v==0; v[z]=L[a[z,1],a[z,0]]; V[key]=v
    return n,L,V,T
def pieces(G,acc,inst):
    """furniture and fittings: for each placing the box it fills, and its shape in its own frame"""
    S={}
    for nd in G['nodes']:
        n=nd['name']
        if 'mesh' not in nd or not n.startswith('I_') or '~' in n or n.endswith(('__pane','__bulb')): continue
        k=n[2:].split('__')[0]
        if k not in inst: continue
        for p in G['meshes'][nd['mesh']]['primitives']: P=acc(p['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048+np.array(nd.get('translation',[0,0,0]))/.3048; S.setdefault(k,[]).append(P[acc(p['indices']).reshape(-1,3).astype(int)])
    out=[]
    for k,t in S.items():
        t=np.concatenate(t); lo,hi=t.min((0,1)),t.max((0,1)); c=np.array([[x,y,z] for x in(lo[0],hi[0]) for y in(lo[1],hi[1]) for z in(lo[2],hi[2])])
        for q in inst[k]: a=np.radians(q[3]); R=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]]); o=np.array([q[0],q[2],-q[1]]); w=c@R.T+o; out.append((w.min(0),w.max(0),t,R,o))
    return out
def cover(glb,N,reach=.17,grow=1,inst=None):
    """a mask of the points that lie under raised work, and, with the placings (inst of room.json), of those behind furniture that touches the wall"""
    G,acc,_,_=read(glb); n,L,V,T=label(G,acc,N); R=[]
    for nd in G['nodes']:
        if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID','pane','VEN_')): continue
        for p in G['meshes'][nd['mesh']]['primitives']:
            if G['materials'][p['material']]['name'].startswith('m_'): continue
            P=acc(p['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048; I=acc(p['indices']).reshape(-1,3).astype(int); R.append(P[I])
    M=np.zeros((N,N),'u1')
    B=pieces(G,acc,inst) if inst else []; blo,bhi=(np.array([b[0] for b in B]),np.array([b[1] for b in B])) if B else (np.zeros((0,3)),)*2
    if not R and not B: return M
    R=np.concatenate(R) if R else np.zeros((0,3,3)); lo,hi=R.min(1),R.max(1); W={}
    for key,P,U,I in T:
        X=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); a=np.linalg.norm(X,axis=1); ok=a>1e-6
        for f in np.where(ok)[0]:
            l=V[key][I[f,0]]; m=X[f]/a[f]; k=(l,*np.rint(m*50).astype(int),int(np.rint((P[I[f,0]]@m)*50))); W.setdefault(k,[m,P[I[f,0]]@m,[],[]]); W[k][2].append(P[I[f]]); W[k][3].append(U[I[f]]*N)
    for (l,*_),(m,d,Q,q) in W.items():
        if abs(m[1])>.7: continue   # floors and ceilings keep theirs
        Q=np.concatenate(Q); q=np.concatenate(q); A=np.c_[Q,np.ones(len(Q))]; S,*_=np.linalg.lstsq(A,q,rcond=None); a,b=Q.min(0)-.05,Q.max(0)+.05
        s=((hi>=a-reach)&(lo<=b+reach)).all(1); r=R[s]
        if len(B):
            c,h=(blo+bhi)/2,(bhi-blo)/2; f=((bhi>=a-reach)&(blo<=b+reach)).all(1)&(c@m-d-h@np.abs(m)<reach)&(c@m-d+h@np.abs(m)>0); X=[r]
            for i in np.where(f)[0]: _,_,t,Q_,o=B[i]; ml=Q_.T@m; e=t@ml-(d-o@m); g=(e>-.03).all(1)&(e<reach).all(1); X.append(t[g]@Q_.T+o)
            r=np.concatenate(X)
        if not len(r): continue
        e=r@m-d; near=(e>-.03).all(1)&(e<reach).all(1); x=np.cross(r[:,1]-r[:,0],r[:,2]-r[:,0]); web=(np.abs(e).min(1)<.03)&(e.max(1)<.8)&(e.min(1)>-.03)&(np.abs(x@m)<.2*np.linalg.norm(x,axis=1)); near|=web   # web: a plate that stands on its edge
        r=r[near]-e[near][...,None]*m   # laid flat on the wall
        if not len(r): continue
        x0,y0=np.floor(q.min(0)).astype(int)-1; x1,y1=np.ceil(q.max(0)).astype(int)+2; x0,y0=max(x0,0),max(y0,0); w=np.zeros((min(y1,N)-y0,min(x1,N)-x0),'u1'); z=np.rint((np.c_[r.reshape(-1,3),np.ones(len(r)*3)]@S-.5-[x0,y0])*16).astype('i4').reshape(-1,3,2)
        for t in z: cv2.fillConvexPoly(w,t,1,cv2.LINE_8,4)
        M[y0:y0+w.shape[0],x0:x0+w.shape[1]]|=w
    return cv2.dilate(M,np.ones((2*grow+1,)*2,'u1')) if grow else M
def store(light,k,src,dst,jpg):
    """light: the finished picture; k: the brightness that stands for white. Writes the picture and the model with the stretch of each patch"""
    N=light.shape[0]; G,acc,b,base=read(src); n,L,V,T=label(G,acc,N); l=np.clip(light/k,0,1); m=l.max(2); s=np.ones(n)
    o=np.argsort(L,axis=None,kind='stable'); f=L.ravel()[o]; at=np.searchsorted(f,np.arange(n+1)); v=m.ravel()[o]
    for i in range(1,n):
        q=v[at[i]:at[i+1]]
        if len(q): s[i]=np.clip(np.percentile(q,99.95)*1.04,.004,1)
    _,near=cv2.distanceTransformWithLabels((L==0).astype('u1'),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); own=np.zeros(near.max()+1,int); y,x=np.nonzero(L); own[near[y,x]]=L[y,x]; g=s[own[near]].astype('f4')
    e=np.clip(l/g[...,None],0,1)**(1/2.2)*255+np.random.default_rng(1).random((N,N,1),'f4'); cv2.imwrite(jpg,e.clip(0,255).astype('u1')[:,:,::-1],[cv2.IMWRITE_JPEG_LUMA_QUALITY,90,cv2.IMWRITE_JPEG_CHROMA_QUALITY,96,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_420])
    B=bytearray(b[base:]); B+=b'\0'*((-len(B))%4)
    for (me,p),w in V.items():
        a=np.zeros((len(w),2),'<f4'); t=G['meshes'][me]['primitives'][p]['attributes']; had=acc(t['TEXCOORD_3'])[:,1] if 'TEXCOORD_3' in t else np.zeros(len(w)); a[:,0]=np.minimum(s[w]*np.where(had>0,had*2,1),1); a[:,1]=had;   # a bevel is a little brighter or darker than its wall (onwall.py)
        G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes,target=34962)); B+=a.tobytes(); G['accessors'].append(dict(bufferView=len(G['bufferViews'])-1,componentType=5126,count=len(a),type='VEC2',min=[float(x) for x in a.min(0)],max=[float(x) for x in a.max(0)]))
        t=G['meshes'][me]['primitives'][p]['attributes']; t['TEXCOORD_3']=len(G['accessors'])-1
    G['buffers']=[dict(byteLength=len(B))]; j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*((-len(j))%4)
    with open(dst,'wb') as h: h.write(b'glTF'+(2).to_bytes(4,'little')+(28+len(j)+len(B)).to_bytes(4,'little')+len(j).to_bytes(4,'little')+b'JSON'+j+len(B).to_bytes(4,'little')+b'BIN\0'+B)
    q=s[1:]; return f'{n-1} patches, stretched {1/np.median(q):.1f} times in the middle, {1/q.min():.0f} at most'
def lines(l,ok,n=13,drop=.88):
    """dark hairlines one to three points wide with light on both sides: an inch-wide shadow does not exist under these lamps, they come from the calculation along an edge. l: brightness, ok: points that count. Averaged along the line first, and only a run of a foot or more counts, so grain in a dim corner is not mistaken for one"""
    w=ok.astype('f4'); M=np.zeros(l.shape,bool)
    if min(l.shape)<8: return M
    for ax,k in((0,(n,1)),(1,(1,n))):
        W=cv2.blur(w,k); A=cv2.blur(l*w,k)/np.maximum(W,1e-4); g=W>.5; m0=np.zeros(l.shape,bool)
        for d in(2,3):
            u,v=np.roll(A,d,ax),np.roll(A,-d,ax); q=np.roll(g,d,ax)&np.roll(g,-d,ax)&g; e=[slice(None)]*2; e[ax]=slice(0,d); q[tuple(e)]=False; e[ax]=slice(-d,None); q[tuple(e)]=False; m0|=q&(A<drop*np.minimum(u,v))
        M|=cv2.morphologyEx(m0.astype('u1'),cv2.MORPH_OPEN,np.ones(k[::-1],'u1'),borderType=cv2.BORDER_REPLICATE)>0
    return M&ok

def names(path):
    """Blender calls a second material of the same name x.001: takes such endings off, so that every step finds the material's description"""
    import re
    b=open(path,'rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); k=0
    for m in G['materials']:
        q=re.sub(r'\.\d{3}$','',m['name']); k+=q!=m['name']; m['name']=q
    if k: js=json.dumps(G,separators=(',',':')).encode(); js+=b' '*((-len(js))%4); r=b[20+n:]; open(path+'.tmp','wb').write(b'glTF'+(2).to_bytes(4,'little')+(20+len(js)+len(r)).to_bytes(4,'little')+len(js).to_bytes(4,'little')+b'JSON'+js+r); os.replace(path+'.tmp',path)
    return k
