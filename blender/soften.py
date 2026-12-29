"""Takes the grain out of the light on furniture. Light there is measured at the corners of the faces, and a corner that caught
few rays shows as a blotch over all the faces around it. Neighbouring corners on the same smooth surface share their light, near
ones more than far ones; real shadows (a big step in light) and edges (the faces turn) stay.  soften(src,dst) -> what changed"""
import time,shutil,json,numpy as np,os
def soften(src,dst,rounds=4,k=1.5,sig=.13,tau=.45):   # furniture gets all of it, fixed work (carving, mouldings) only a little: there the small shadows make the relief
    b=bytearray(open(src,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; S=[]
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for nd in G['nodes']:
        if 'mesh' not in nd: continue
        loose=nd['name'].startswith('I_')
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']
            if 'COLOR_0' not in a or not G['materials'][q['material']]['name'].startswith('t_') or 'indices' not in q or G['accessors'][a['COLOR_0']]['componentType']!=5123: continue
            P=acc(a['POSITION'],'<f4',3).astype('f8'); N=acc(a['NORMAL'],'<f4',3).astype('f8'); C=acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]); I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).ravel().astype('i8').reshape(-1,3)
            if len(P)<9: continue
            _,g=np.unique(np.c_[np.round(P*2000),np.round(N*6)].astype('i8'),axis=0,return_inverse=True); g=g.ravel(); K=g.max()+1; c=np.bincount(g,minlength=K).astype('f8'); av=lambda v:np.stack([np.bincount(g,v[:,j],K)/c for j in range(v.shape[1])],1)
            p,nn,v=av(P),av(N),av(C[:,:3].astype('f8')); v0=v.copy(); E=np.sort(np.concatenate([g[I[:,[0,1]]],g[I[:,[1,2]]],g[I[:,[2,0]]]]),1); E=np.unique(E[E[:,0]!=E[:,1]],axis=0)
            if not len(E): continue
            i,j=E.T; w=np.exp(-(np.linalg.norm(p[i]-p[j],axis=1)/sig)**2)*np.clip((nn[i]*nn[j]).sum(1),0,1)**4
            for _ in range(rounds if loose else 2):
                l=v.mean(1); r=w*np.exp(-((l[i]-l[j])/(tau*(l[i]+l[j])/2+1))**2); s=np.bincount(i,r,K)+np.bincount(j,r,K); t=np.stack([np.bincount(i,r*v[j,x],K)+np.bincount(j,r*v[i,x],K) for x in range(3)],1); kk=k if loose else .4; v=(v+kk*t)/(1+kk*s)[:,None]
            C[:,:3]=np.clip(np.round(v[g]),0,65535).astype('u2'); S.append((len(P),np.abs(v-v0).mean()/(v0.mean()+1)))
    open(dst,'wb').write(b); return f'{len(S)} shapes, {sum(s[0] for s in S)} corners, light moved by {100*np.average([s[1] for s in S],weights=[s[0] for s in S]) if S else 0:.1f}% on average'
def lone(src,dst,far=.9,dark=.25,least=.5):
    """A small face that is far darker than all the fixed work around it (the end of a moulding that touches the next one) takes half the light of its surroundings. In a true shadow the surroundings are dark as well, so it stays."""
    from scipy.spatial import cKDTree
    b=bytearray(open(src,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; hit=0
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for nd in G['nodes']:
        if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID')): continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            a=q['attributes']
            if 'COLOR_0' not in a or not G['materials'][q['material']]['name'].startswith('t_') or G['accessors'][a['COLOR_0']]['componentType']!=5123: continue
            P=acc(a['POSITION'],'<f4',3).astype('f8'); C=acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]); L=(C[:,:3].astype('f8')/65535)**2; l=L.mean(1)
            if len(P)<40: continue
            c=np.flatnonzero(l<.5*np.median(l))
            if not len(c): continue
            d,ix=cKDTree(P).query(P[c],k=min(96,len(P)),distance_upper_bound=far,workers=2); no=~np.isfinite(d); v=np.where(no,np.nan,l[np.where(no,0,ix)]); ok=(~no).sum(1)>=16; c,ix,v=c[ok],ix[ok],v[ok]
            if not len(c): continue
            md=np.nanmedian(v,1); up=l[c]<dark*md
            if not up.any(): continue
            c,ix,v,md=c[up],ix[up],v[up],md[up]; j=np.nanargmin(np.abs(v-md[:,None]),1); C[c,:3]=np.clip(np.sqrt(least*L[ix[np.arange(len(c)),j]])*65535,0,65535).astype('u2'); hit+=len(c)
    open(dst,'wb').write(b); return hit
TWO_SIDED=time.mktime((2026,12,24,12,33,0,0,0,-1))   # from here on kit.py keeps the two sides of a board apart
def twins(src,dst):
    """Thin boards have a second side in the same place, and until 24 December (12:30) the first side could take all its light in the bake. A side that is far darker than its twin takes most of the twin's light, an underside a fifth of it."""
    if os.path.getmtime(src)>TWO_SIDED: shutil.copyfile(src,dst); return 0,0   # lit since then: both sides have their own light, and the far side of a wall may stand in full daylight
    b=bytearray(open(src,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; hit=0; tot=0
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; s=np.dtype(t).itemsize; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or s*w,s))
    for m in G['meshes']:
        for q in m['primitives']:
            a=q['attributes']
            if 'COLOR_0' not in a or 'NORMAL' not in a or not G['materials'][q['material']]['name'].startswith('t_') or G['accessors'][a['COLOR_0']]['componentType']!=5123: continue
            P=np.round(acc(a['POSITION'],'<f4',3).astype('f8')*2048).astype('i8'); N=acc(a['NORMAL'],'<f4',3).astype('f4'); C=acc(a['COLOR_0'],'<u2',{'VEC4':4,'VEC3':3}[G['accessors'][a['COLOR_0']]['type']]); K=(C[:,:3].astype('f8')/65535)**2; l=K.mean(1)
            _,g=np.unique(P,axis=0,return_inverse=True); g=g.ravel(); o=np.argsort(g,kind='stable'); best=np.zeros(len(P)); who=np.zeros(len(P),'i8')
            for s in range(1,min(24,len(o))):
                i,j=o[:-s],o[s:]; y=g[i]==g[j]
                if not y.any(): break
                i,j=i[y],j[y]; y=(N[i]*N[j]).sum(1)<-.95; i,j=i[y],j[y]
                for u,v in((i,j),(j,i)): z=l[v]>best[u]; best[u[z]]=l[v[z]]; who[u[z]]=v[z]
            t=best>0; tot+=int(t.sum()); down=N[:,1]<-.5; thr=np.where(down,.05,.3); give=np.where(down,.22,.85); up=t&(l<thr*best)
            if up.any(): C[up,:3]=np.clip(np.sqrt(K[who[up]]*give[up,None])*65535,0,65535).astype('u2'); hit+=int(up.sum())
    open(dst,'wb').write(b); return hit,tot
if __name__=='__main__':
    import sys; print(soften(sys.argv[1],sys.argv[2]))
