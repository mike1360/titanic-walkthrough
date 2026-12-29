"""Beads, casings and skirtings that lie on a wall take the light of that wall, point by point. Their light was known only at their corners: a bead that runs from a bright wall down behind a berth stayed bright all the way and stood in the shadow like a bar.
move(src,dst,light,mats): the shapes in question become surfaces lit by the light picture, at the place of the wall behind them (that place is hidden and was filled with the light beside it). How much brighter or darker a bevel is than its wall, by the way it faces, is kept in TEXCOORD_3.y (half of it); lightpic.store() works it into the stretch."""
import json,numpy as np,lightpic
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
VEIL=[]   # (material, boards, square feet) left with their own light
def move(src,dst,light,mats,reach=.17):
    VEIL.clear()
    N=light.shape[0]; lum=light.mean(2); G,acc,b,base=lightpic.read(src); n,L,V,T=lightpic.label(G,acc,N); W={}
    for key,P,U,I in T:
        X=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]); a=np.linalg.norm(X,axis=1)
        for f in np.where(a>1e-6)[0]:
            l=V[key][I[f,0]]; m=X[f]/a[f]
            if abs(m[1])>.7: continue
            k=(l,*np.rint(m*50).astype(int),int(np.rint((P[I[f,0]]@m)*50))); w=W.setdefault(k,[m,P[I[f,0]]@m,[],[]]); w[2].append(P[I[f]]); w[3].append(U[I[f]]*N)
    src_=[]; thru=[]   # every triangle of fixed work lit at its corners. thru: the wall behind it was lit as if it were not there (VEN_, see deckfin.py), so its light is known
    for nd in G['nodes']:
        if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID','pane')): continue
        for j,p in enumerate(G['meshes'][nd['mesh']]['primitives']):
            nm=G['materials'][p['material']]['name']; q=mats.get(nm[2:],{})
            if not nm.startswith('t_') or 'COLOR_0' not in p['attributes'] or q.get('metal',0)>.5 or q.get('alpha') or q.get('emit'): continue
            src_.append((nd['mesh'],j,nm,acc(p['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048,acc(p['indices']).reshape(-1,3).astype(int))); thru.append(nd['name'].startswith('VEN_'))
    if not src_: open(dst,'wb').write(b); return 'no raised work'
    R=np.concatenate([P[I] for *_,P,I in src_]); own=np.concatenate([np.full(len(I),i) for i,(*_,I) in enumerate(src_)]); fi=np.concatenate([np.arange(len(I)) for *_,I in src_]); lo,hi=R.min(1),R.max(1); X=np.cross(R[:,1]-R[:,0],R[:,2]-R[:,0]); X/=np.maximum(np.linalg.norm(X,axis=1),1e-12)[:,None]
    best=np.full(len(R),-9.); wall=np.full(len(R),-1); uv=np.zeros((len(R),3,2)); M=[]
    for (l,*_),(m,d,Q,q) in W.items():
        Q=np.concatenate(Q); q=np.concatenate(q); S,*_=np.linalg.lstsq(np.c_[Q,np.ones(len(Q))],q,rcond=None); a,c=Q.min(0)-.02,Q.max(0)+.02; M.append((l,m))
        s=np.where(((lo>=a-reach)&(hi<=c+reach)).all(1))[0]
        if not len(s): continue
        e=R[s]@m-d; ok=(e>-.03).all(1)&(e<reach).all(1)&(X[s]@m>-.1); s,e=s[ok],e[ok]
        if not len(s): continue
        sc=X[s]@m-np.abs(e).mean(1)*2; g=sc>best[s]; s,e,sc=s[g],e[g],sc[g]; best[s]=sc; wall[s]=len(M)-1; r=R[s]-e[...,None]*m; u=np.einsum('ijk,kl->ijl',np.concatenate([r,np.ones((len(r),3,1))],2),S); uv[s]=np.clip(u,q.min(0)+.5,q.max(0)-.5)
    k=wall>=0
    if not k.any(): open(dst,'wb').write(b); return 'nothing lies on a wall'
    Mm=np.array([m for _,m in M]); Ml=np.array([l for l,_ in M]); med=np.zeros(n); vis=lum[L>0]; lv=L[L>0]; o=np.argsort(lv,kind='stable'); at=np.searchsorted(lv[o],np.arange(n+1)); sv=vis[o]
    for i in range(1,n): med[i]=np.median(sv[at[i]:at[i+1]]) if at[i+1]>at[i] else 0
    m=Mm[wall]; tu=np.stack([m[:,2],0*m[:,0],-m[:,0]],1); su=(X*tu).sum(1); up=X[:,1]-m[:,1]*(X*m).sum(1); cls=np.where(up>.25,3,np.where(up<-.25,4,np.where(su>.25,1,np.where(su<-.25,2,0))))
    B=bytearray(b[base:]); B+=b'\0'*((-len(B))%4)
    def put(a,target,typ):
        a=np.ascontiguousarray(a); ct={'f4':5126,'u4':5125}[a.dtype.str[1:]]; G['bufferViews'].append(dict(buffer=0,byteOffset=len(B),byteLength=a.nbytes,target=target)); B.extend(a.tobytes()); A=dict(bufferView=len(G['bufferViews'])-1,componentType=ct,count=len(a),type=typ)
        if typ!='SCALAR': A.update(min=[float(x) for x in a.min(0)],max=[float(x) for x in a.max(0)])
        G['accessors'].append(A); return len(G['accessors'])-1
    raw=[]; rat=[]; bycls={}
    for i,(me,j,nm,P,I) in enumerate(src_):   # how bright each corner is beside its wall
        s=np.where((own==i)&k)[0]; at_=G['meshes'][me]['primitives'][j]['attributes']; c=((acc(at_['COLOR_0'])[:,:3]/65535.)**2*6).mean(1); f=I[fi[s]]; px=np.clip(uv[s].astype(int),0,N-1); wl=lum[px[...,1],px[...,0]]; l=c[f]; good=(wl>.45*med[Ml[wall[s]]][:,None])&(l>.25*wl)&(wl>1e-5); r=np.clip(l/np.maximum(wl,1e-6),.4,1.8); raw.append((s,f,good,r))
        for z in range(5):
            q=good&(cls[s]==z)[:,None]
            if q.any(): bycls.setdefault(z,[]).append(r[q])
    std={z:float(np.median(np.concatenate(v))) for z,v in bycls.items()}; std={z:std.get(z,d) for z,d in enumerate((1,.95,.95,1.1,.85))}
    lmap=next(nd['mesh'] for nd in G['nodes'] if 'mesh' in nd and not nd['name'].startswith(('I_','SOLID')) and any(G['materials'][p['material']]['name'].startswith('m_') for p in G['meshes'][nd['mesh']]['primitives'])); moved=0; gone={}
    for i,(me,j,nm,P,I) in enumerate(src_):
        s,f,good,r=raw[i]
        if not len(s): continue
        q=f*5+cls[s][:,None]; uq,g=np.unique(q,return_inverse=True); g=g.reshape(-1,3); e=np.concatenate([g[:,[0,1]],g[:,[1,2]]]); nc,lab=connected_components(coo_matrix((np.ones(len(e),'u1'),(e[:,0],e[:,1])),(len(uq),)*2),directed=False); piece=lab[g[:,0]]; F=np.zeros(nc); cp=np.zeros(nc,int); cp[piece]=cls[s]
        o=np.argsort(piece,kind='stable'); cut=np.searchsorted(piece[o],np.arange(nc+1))
        for z in range(nc): t=o[cut[z]:cut[z+1]]; v=r[t][good[t]]; F[z]=np.median(v) if len(v)>1 else std[cp[z]]
        # a veneer that covers its wall hides it: the wall behind is black, and the picture knows nothing about the light there. Such boards keep the light measured on themselves
        wide=np.zeros(nc,bool); cor=((acc(G['meshes'][me]['primitives'][j]['attributes']['COLOR_0'])[:,:3]/65535.)**2*6).mean(1)[f]; low=lum[np.clip(uv[s][...,1].astype(int),0,N-1),np.clip(uv[s][...,0].astype(int),0,N-1)]
        for z in range(nc):
            t=o[cut[z]:cut[z+1]]
            if thru[i] or cp[z] or not len(t): continue
            q=R[s[t]].reshape(-1,3); h=q@tu[s[t[0]]]
            if min(np.ptp(h),np.ptp(q[:,1]))>=.45: wide[z]=np.percentile(low[t],20)<.5*np.percentile(cor[t],20) or (low[t]<.35*cor[t]).mean()>.06
        VEIL.append((nm[2:],int(wide.sum()),float((np.linalg.norm(np.cross(R[s,1]-R[s,0],R[s,2]-R[s,0]),axis=1)/2)[wide[piece]].sum())))
        if wide.any():
            w_=~wide[piece]; s,f,piece=s[w_],f[w_],piece[w_]
            if not len(s): continue
        F=np.clip(.65*F+.35*np.array([std[z] for z in cp]),.55,1.4); p=G['meshes'][me]['primitives'][j]; a=p['attributes']; idx=f.ravel(); D={'POSITION':acc(a['POSITION']).astype('<f4')[idx],'NORMAL':acc(a['NORMAL']).astype('<f4')[idx],'TEXCOORD_1':(uv[s].reshape(-1,2)/N).astype('<f4'),'TEXCOORD_3':np.c_[np.zeros(len(idx)),np.repeat(F[piece],3)/2].astype('<f4')}
        for t in('TEXCOORD_0','TEXCOORD_2'):
            if t in a: D[t]=acc(a[t]).astype('<f4')[idx]
        row=np.concatenate([np.round(D[t]*4096).astype('i8') if t!='TEXCOORD_1' else np.round(D[t]*65536*4).astype('i8') for t in D],1); _,first,inv=np.unique(row,axis=0,return_index=True,return_inverse=True); inv=inv.ravel().astype('<u4')
        mn='m_'+nm[2:]; mi=next((z for z,q_ in enumerate(G['materials']) if q_['name']==mn),None)
        if mi is None: G['materials'].append({**G['materials'][p['material']],'name':mn}); mi=len(G['materials'])-1
        G['meshes'][lmap]['primitives'].append(dict(attributes={t:put(D[t][first],34962,'VEC3' if D[t].shape[1]==3 else 'VEC2') for t in D},indices=put(inv.reshape(-1,1),34963,'SCALAR'),material=mi,mode=4)); moved+=len(s)
        keep=np.ones(len(I),bool); keep[fi[s]]=False
        if keep.any(): p['indices']=put(I[keep].ravel().astype('<u4').reshape(-1,1),34963,'SCALAR')
        else: gone.setdefault(me,set()).add(j)
    for me,js in gone.items(): G['meshes'][me]['primitives']=[p for j,p in enumerate(G['meshes'][me]['primitives']) if j not in js]
    dead={me for me in gone if not G['meshes'][me]['primitives']}
    if dead: drop={i for i,nd in enumerate(G['nodes']) if nd.get('mesh') in dead}; ren={o:i for i,o in enumerate([i for i in range(len(G['nodes'])) if i not in drop])}; G['nodes']=[nd for i,nd in enumerate(G['nodes']) if i not in drop]; [s_.update(nodes=[ren[x] for x in s_['nodes'] if x in ren]) for s_ in G['scenes']]; mm={o:i for i,o in enumerate([i for i in range(len(G['meshes'])) if i not in dead])}; G['meshes']=[m_ for i,m_ in enumerate(G['meshes']) if i not in dead]; [nd.update(mesh=mm[nd['mesh']]) for nd in G['nodes'] if 'mesh' in nd]
    G['buffers']=[dict(byteLength=len(B))]; js=json.dumps(G,separators=(',',':')).encode(); js+=b' '*((-len(js))%4); B+=b'\0'*((-len(B))%4)
    with open(dst,'wb') as h: h.write(b'glTF'+(2).to_bytes(4,'little')+(28+len(js)+len(B)).to_bytes(4,'little')+len(js).to_bytes(4,'little')+b'JSON'+js+len(B).to_bytes(4,'little')+b'BIN\0'+bytes(B))
    return f'{moved} of {len(R)} faces of raised work now lit by their wall; brightness beside it, flat {std[0]:.2f}, sides {std[1]:.2f} {std[2]:.2f}, top {std[3]:.2f}, underside {std[4]:.2f}; boards that keep their own light: '+', '.join(f'{n} {k} ({a:.0f} sq ft)' for n,k,a in VEIL if k)
