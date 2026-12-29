"""Corners of furniture that lie inside another part (under a rail, behind a post, in the wall) get no light at all when the light is
measured there, and the black runs from them over the open part of the face. A corner with next to no light, on a flat face whose other
corners are lit, takes the light of its lit neighbours.  buried(src,dst) -> what changed"""
import json,numpy as np,sys
def buried(src,dst,low=.05,edge=.3,near=.6,say=None):
    b=bytearray(open(src,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; tot=fix=0; L=[]
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for nd in G['nodes']:
        if 'mesh' not in nd or not nd['name'].startswith('I_'): continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']
            if 'COLOR_0' not in a or not G['materials'][q['material']]['name'].startswith('t_') or 'indices' not in q or G['accessors'][a['COLOR_0']]['componentType']!=5123: continue
            P=acc(a['POSITION'],'<f4',3).astype('f8'); C=acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]); I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().reshape(-1,3).astype('i8')
            fn=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); ar=np.linalg.norm(fn,axis=1); ok=ar>1e-9; I=I[ok]; fn=fn[ok]/ar[ok][:,None]
            if len(I)<2: continue
            # flat patches: faces that share a corner position and lie in one plane
            pk=np.unique(np.round(P*4000).astype('i8'),axis=0,return_inverse=True)[1].ravel(); key=np.c_[np.round(fn*20),np.round((fn*P[I[:,0]]).sum(1)*400)].astype('i8'); pl=np.unique(key,axis=0,return_inverse=True)[1].ravel()
            node={}; par=[]
            def find(x):
                while par[x]!=x: par[x]=par[par[x]]; x=par[x]
                return x
            fnode=np.empty((len(I),3),'i8')
            for f in range(len(I)):
                for k in range(3):
                    t=(pl[f],pk[I[f,k]]); m=node.get(t)
                    if m is None: m=node[t]=len(par); par.append(m)
                    fnode[f,k]=m
                r=find(fnode[f,0]); par[find(fnode[f,1])]=r; par[find(fnode[f,2])]=r
            root=np.array([find(x) for x in range(len(par))]); lin=(C[:,:3].astype('f8')/65535)**2; N=len(par); v=np.zeros((N,3)); c=np.zeros(N); pos=np.zeros((N,3))
            for k in range(3): np.add.at(v,fnode[:,k],lin[I[:,k]]); np.add.at(c,fnode[:,k],1); pos[fnode[:,k]]=P[I[:,k]]
            v/=c[:,None]; l=v.mean(1); tot+=N; bad=np.zeros(N,bool); peak=np.zeros(N); order=np.argsort(root,kind='stable'); cut=np.flatnonzero(np.diff(root[order]))+1
            for g in np.split(order,cut):
                if len(g)<4: continue
                s=np.sort(l[g]); top=s[int(len(g)*.8)]   # the light on the open part
                if top>2e-4: bad[g]=l[g]<low*top; peak[g]=top
            E=np.unique(np.sort(np.concatenate([fnode[:,[0,1]],fnode[:,[1,2]],fnode[:,[2,0]]]),1),axis=0); i,j=E.T; D=np.linalg.norm(pos[i]-pos[j],axis=1); w=1/(D+.02)
            far=0. if 'shelf' in nd['name'] else 1.2
            for a_,b_ in((i,j),(j,i)): m=(l[a_]<edge*peak[a_])&((D<near)&(l[b_]>.6*peak[b_])|(D<far)&(l[b_]>.9*peak[b_])); bad[a_[m]]=True   # or the light breaks off within a hand's breadth of a lit corner of the same face
            if not bad.any(): continue
            known=~bad; w0=v.copy()
            for _ in range(40):
                if known.all(): break
                s=np.zeros(N); t=np.zeros((N,3)); m=known[j]; np.add.at(s,i[m],w[m]); np.add.at(t,i[m],w[m][:,None]*v[j[m]]); m=known[i]; np.add.at(s,j[m],w[m]); np.add.at(t,j[m],w[m][:,None]*v[i[m]]); new=~known&(s>0)
                if not new.any(): break
                v[new]=t[new]/s[new][:,None]; known|=new
            hit=bad&known; fix+=hit.sum(); L.append((int(hit.sum()),N,nd['name']))
            for k in range(3): m=hit[fnode[:,k]]; C[I[m,k],:3]=np.clip(np.sqrt(v[fnode[m,k]])*65535,0,65535).astype('u2')
    if dst: open(dst,'wb').write(b)
    if say: [say(f'{h:5d} of {N:6d} {nm}') for h,N,nm in sorted(L,reverse=True)[:14]]
    return f'{fix} of {tot} corners of furniture lay hidden in another part'
if __name__=='__main__':
    for s in sys.argv[1:]: print(s,buried(f'raw/{s}/room_raw.glb',None,say=print))
