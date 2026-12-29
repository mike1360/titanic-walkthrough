"""Closes hairline gaps between surfaces. Where a long edge runs past the corner of a neighbour, the two are rounded a little differently
when the room is packed, and single bright or dark pixels of what lies behind show along the seam. Here every corner that lies on an open
edge is put into that edge, and all surfaces that belong together are laid on one common grid, so that their edges are exactly the same.
tjoin(src,dst): fixed work keeps full numbers on a grid of 1/1024 ft; each piece of furniture gets its own grid in 16 bits."""
import json,sys,numpy as np
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def read(p):
    b=open(p,'rb').read(); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n
    def acc(q):
        A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; t=np.dtype(CT[A['componentType']]); w=NC[A['type']]
        return np.array(np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or t.itemsize*w,t.itemsize)))
    return G,acc
def write(p,G,prims):   # prims: {(mesh,primitive): (attributes, indices)}; every number array is written afresh
    out=bytearray(); BV=[]; AC=[]
    def put(a,typ,comp,norm,target,mm=False):
        w=a.shape[1]; s=a.dtype.itemsize*w; pad=(-s)%4 if target==34962 else 0
        if pad: q=np.zeros((len(a),s+pad),'u1'); q[:,:s]=np.ascontiguousarray(a).view('u1').reshape(len(a),s); d=q.tobytes()
        else: d=np.ascontiguousarray(a).tobytes()
        out.extend(b'\0'*((-len(out))%4)); v=dict(buffer=0,byteOffset=len(out),byteLength=len(d),target=target)
        if pad: v['byteStride']=s+pad
        out.extend(d); BV.append(v); c=dict(bufferView=len(BV)-1,componentType=comp,count=len(a),type=typ)
        if norm: c['normalized']=True
        if mm: c['min']=[float(x) if comp==5126 else int(x) for x in a.min(0)]; c['max']=[float(x) if comp==5126 else int(x) for x in a.max(0)]
        AC.append(c); return len(AC)-1
    for (m,k),(at,I) in prims.items():
        q=G['meshes'][m]['primitives'][k]; q['attributes']={n:put(a,typ,comp,norm,34962,n=='POSITION') for n,(a,typ,comp,norm) in at.items()}
        nv=len(at['POSITION'][0]); q['indices']=put(I.astype('<u4' if nv>65535 else '<u2').reshape(-1,1),'SCALAR',5125 if nv>65535 else 5123,False,34963)
    G['bufferViews']=BV; G['accessors']=AC; out.extend(b'\0'*((-len(out))%4)); G['buffers']=[dict(byteLength=len(out))]
    j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*((-len(j))%4)
    with open(p,'wb') as f: f.write(b'glTF'+(2).to_bytes(4,'little')+(28+len(j)+len(out)).to_bytes(4,'little')+len(j).to_bytes(4,'little')+b'JSON'+j+len(out).to_bytes(4,'little')+b'BIN\0'+out)
def join(P,T,g,eps):
    """P: [corner numbers on the grid (n,3) of each part], T: [triangles of each part] -> for each part {(a,b) of its corners: [(share along the edge, grid place)]}"""
    from scipy.spatial import cKDTree
    A=np.concatenate(P); U,inv=np.unique(A,axis=0,return_inverse=True); inv=inv.ravel(); off=np.cumsum([0]+[len(p) for p in P]); F=np.concatenate([t+o for t,o in zip(T,off)]); W=inv[F]
    ok=(W[:,0]!=W[:,1])&(W[:,1]!=W[:,2])&(W[:,2]!=W[:,0]); F=F[ok]; W=W[ok]
    E=np.concatenate([W[:,[0,1]],W[:,[1,2]],W[:,[2,0]]]); S=np.sort(E,1); key=S[:,0].astype('i8')*len(U)+S[:,1]; u,i,c=np.unique(key,return_index=True,return_counts=True)
    op=S[i[c==1]]   # edges with only one face: only there something can show through
    if not len(op): return [{} for _ in P],0
    X=U.astype('f8')*g; Q=np.unique(op); tr=cKDTree(X[Q]); a,b=X[op[:,0]],X[op[:,1]]; L=np.linalg.norm(b-a,axis=1); hit={}
    n=np.maximum(1,np.ceil(L/.5)).astype(int); e=np.repeat(np.arange(len(op)),n); k=np.concatenate([np.arange(x) for x in n]) if len(n)<4e5 else np.arange(n.sum())-np.repeat(np.cumsum(n)-n,n)
    h=L[e]/n[e]/2; s=a[e]+(b[e]-a[e])*(((k+.5)/n[e])[:,None])
    for lo in range(0,len(e),200000):
        sl=slice(lo,lo+200000); R=tr.query_ball_point(s[sl],np.hypot(h[sl],eps)+1e-6,workers=4); m=np.fromiter((len(r) for r in R),int,len(R)); 
        if not m.sum(): continue
        ee=np.repeat(e[sl],m); v=Q[np.concatenate([np.asarray(r,int) for r in R if len(r)])]; d=b[ee]-a[ee]; w=X[v]-a[ee]; t=(w*d).sum(1)/np.maximum(L[ee]**2,1e-12); far=np.linalg.norm(w-d*t[:,None],axis=1)
        y=(far<=eps)&(v!=op[ee,0])&(v!=op[ee,1])&(t*L[ee]>1.5*g)&((1-t)*L[ee]>1.5*g)
        for q,vv,tt in zip(ee[y].tolist(),v[y].tolist(),t[y].tolist()): hit.setdefault(q,{})[vv]=tt
    if not hit: return [{} for _ in P],0
    want={}   # (corner, corner) -> points, for the parts to look up by place
    for q,m in hit.items(): want[(int(op[q,0]),int(op[q,1]))]=sorted((t,v) for v,t in m.items())
    out=[]; tot=0
    for p,(t,o) in enumerate(zip(T,off)):
        w=inv[t+o]; S=np.sort(np.stack([w[:,[0,1]],w[:,[1,2]],w[:,[2,0]]],1),2); K=S[...,0].astype('i8')*len(U)+S[...,1]; ks=np.array([x*len(U)+y for x,y in want],'i8'); z=np.isin(K,ks); d={}
        for f,j in zip(*np.nonzero(z)):
            x,y=int(w[f,j]),int(w[f,(j+1)%3]); r=want[(min(x,y),max(x,y))]; d.setdefault(int(f),{})[int(j)]=[(tt if x<y else 1-tt,U[v]) for tt,v in (r if x<y else r[::-1])]; tot+=len(r)
        out.append(d)
    return out,tot
def cut(at,I,K,todo):
    """puts the points into the edges of the faces; what a corner carries is measured along the edge, so nothing looks different"""
    n=len(K); newK=[]; src=[]; seen={}; drop=np.zeros(len(I),bool); add=[]
    def pt(x,y,t,g):
        k=(x,y,tuple(g)) if x<y else (y,x,tuple(g)); r=seen.get(k)
        if r is None: r=seen[k]=n+len(newK); newK.append(g); src.append((x,y,t))
        return r
    for f,ed in todo.items():
        V=I[f].tolist(); R={j:[pt(V[j],V[(j+1)%3],t,g) for t,g in r] for j,r in ed.items()}; drop[f]=True
        j=max(R,key=lambda q:len(R[q])); A,B,C=V[j],V[(j+1)%3],V[(j+2)%3]; p=R[j]; q=R.get((j+1)%3,[]); r=R.get((j+2)%3,[]); c=[A]+p+[B]
        for a,b in zip(c[1:-2],c[2:-1]): add.append((a,b,C))
        x=[C]+r+[A]; [add.append((a,b,p[0])) for a,b in zip(x[:-1],x[1:])]      # the first piece, with the points of its other edge
        x=[B]+q+[C]; [add.append((a,b,p[-1])) for a,b in zip(x[:-1],x[1:])]     # the last piece
    if not add: return at,I,K
    s=np.array([(x,y) for x,y,_ in src]); t=np.array([q for *_,q in src])[:,None]; o={}
    for nm,(a,typ,comp,norm) in at.items():
        v=a[s[:,0]].astype('f8')*(1-t)+a[s[:,1]].astype('f8')*t
        if nm=='NORMAL': v/=np.maximum(np.linalg.norm(v,axis=1),1e-9)[:,None]
        o[nm]=(np.concatenate([a,(np.rint(v) if a.dtype.kind in 'iu' else v).astype(a.dtype)]),typ,comp,norm)
    return o,np.concatenate([I[~drop],np.array(add,I.dtype)]),np.concatenate([K,np.array(newK,K.dtype)])
def tjoin(src,dst,eps=.0035,say=None):
    G,acc=read(src); prims={}; grp={}
    for nd in G['nodes']:
        if 'mesh' not in nd: continue
        nm=nd['name']; s=nm.split('__')[0] if nm.startswith('I_') else 'SOLID' if nm=='SOLID' else 'fixed'
        for k,q in enumerate(G['meshes'][nd['mesh']]['primitives']):
            at={a:(acc(x),G['accessors'][x]['type'],G['accessors'][x]['componentType'],G['accessors'][x].get('normalized',False)) for a,x in q['attributes'].items()}
            prims[(nd['mesh'],k)]=[at,acc(q['indices']).reshape(-1,3).astype('i8')]; grp.setdefault(s,[]).append((nd,(nd['mesh'],k)))
    put=t0=t1=0; used=set()
    for s,L in grp.items():
        P=[prims[k][0]['POSITION'][0].astype('f8') for _,k in L]; lo=np.min([p.min(0) for p in P],0); hi=np.max([p.max(0) for p in P],0); mid=(lo+hi)/2; half=float((hi-lo).max()/2) or 1.
        if s in('fixed','SOLID'): g=1/1024; mid=np.zeros(3)
        else: g=half/32700
        K=[np.rint((p-mid)/g).astype('i8') for p in P]; T=[prims[k][1] for _,k in L]; t0+=sum(map(len,T))
        todo,n=([{} for _ in L],0) if s=='SOLID' else join(K,T,g,eps if s=='fixed' else min(eps,half*.002)); put+=n
        for (nd,k),kk,d in zip(L,K,todo):
            at,I=prims[k]; at,I,kk=cut(at,I,kk,d)
            w=kk[I]; keep=~((w[:,0]==w[:,1]).all(1)|(w[:,1]==w[:,2]).all(1)|(w[:,2]==w[:,0]).all(1)); I=I[keep]; t1+=len(I)
            if s in('fixed','SOLID'): at['POSITION']=((kk*g).astype('<f4'),'VEC3',5126,False)
            else:
                at['POSITION']=(np.clip(kk,-32767,32767).astype('<i2'),'VEC3',5122,True); f=g*32767
                if nd['mesh'] not in used: used.add(nd['mesh']); r=nd.get('scale',[1,1,1]); tr=nd.get('translation',[0,0,0]); assert 'rotation' not in nd and 'matrix' not in nd,nd['name']; nd['translation']=[float(tr[c]+r[c]*mid[c]) for c in range(3)]; nd['scale']=[float(r[c]*f) for c in range(3)]
            prims[k]=[at,I]
    G['extensionsUsed']=sorted(set(G.get('extensionsUsed',[]))|{'KHR_mesh_quantization'}); G['extensionsRequired']=sorted(set(G.get('extensionsRequired',[]))|{'KHR_mesh_quantization'})
    write(dst,G,prims); return f'{put} corners set into the edges beside them, faces {t0} to {t1}'
if __name__=='__main__':
    import time; t=time.time(); print(tjoin(sys.argv[1],sys.argv[2]),f'{time.time()-t:.1f} s')
