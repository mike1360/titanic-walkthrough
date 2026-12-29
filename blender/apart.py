"""Sets surfaces apart that lie in exactly the same plane, one over the other, facing the same way: a screen cannot tell which is in front, so they flicker in stripes.
Door linings had this: the wall's own lining and the linings of the frames on both sides lay in one plane. The one behind goes .012 ft (3.6 mm) into the wall, a third one .024.
apart(file): in place, on a packed room (after tjoin.py). Which one stays: the finer work (a frame before the bare lining), then the larger."""
import sys,json,numpy as np
from collections import defaultdict
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}; STEP=.012; BACK=('t_dk_steel','t_dk_white','m_dk_steel','m_dk_white')
def clip(A,B):   # area that two triangles share (plane coordinates)
    def ccw(T): return T if (T[1][0]-T[0][0])*(T[2][1]-T[0][1])-(T[1][1]-T[0][1])*(T[2][0]-T[0][0])>0 else T[::-1]
    P=[tuple(p) for p in ccw(A)]; B=ccw(B)
    for i in range(3):
        a,b=B[i],B[(i+1)%3]; Q=[]; d=[(b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0]) for p in P]
        for j in range(len(P)):
            k=(j+1)%len(P)
            if d[j]>=0: Q.append(P[j])
            if (d[j]>0)!=(d[k]>0) and d[j]!=d[k]: t=d[j]/(d[j]-d[k]); Q.append((P[j][0]+(P[k][0]-P[j][0])*t,P[j][1]+(P[k][1]-P[j][1])*t))
        P=Q
        if len(P)<3: return 0.
    return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2
def apart(path,dry=False):
    b=bytearray(open(path,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n
    def acc(q,write=None):
        A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; t=np.dtype(CT[A['componentType']]); w=NC[A['type']]
        N=np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or t.itemsize*w,t.itemsize))
        if write is None: return np.array(N)
        N[...]=write.astype(t); A['min']=[float(x) if t.kind=='f' else int(x) for x in N.min(0)]; A['max']=[float(x) if t.kind=='f' else int(x) for x in N.max(0)]
    T=[]; ax=[]; sg=[]; at=[]; comp=[]; info=[]; prim=[]; nc=0
    for nd in G['nodes']:
        if 'mesh' not in nd or nd.get('name','').startswith(('I_','SOLID','VEN_')): continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            sc=nd.get('scale',[1,1,1])[0]/.3048; of=np.array(nd.get('translation',[0,0,0]))/.3048; P=acc(q['attributes']['POSITION']).astype('f8')*sc+of; I=acc(q['indices']).reshape(-1,3).astype(int)
            r=np.arange(len(P))   # pieces that hang together by their corners
            while True:
                m=r[I].min(1); s=r.copy(); np.minimum.at(s,I.ravel(),np.repeat(m,3)); s=s[s]
                if (s==r).all(): break
                r=s
            u,r=np.unique(r,return_inverse=True); X=P[I]; k=np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]); a=np.linalg.norm(k,axis=1); g=a>1e-4; k=k/np.maximum(a,1e-12)[:,None]; x=np.abs(k).argmax(1); f=g&(np.abs(k[np.arange(len(k)),x])>.99995); c=r[I[:,0]]
            flat=np.ones(len(u),bool); lo=np.full((len(u),3),9.); hi=np.full((len(u),3),-9.); np.minimum.at(lo,c[g],k[g]); np.maximum.at(hi,c[g],k[g]); flat=((hi-lo)<.02).all(1)   # one plane only: it can be moved by itself
            w=np.zeros(len(u)); np.add.at(w,c,a/2); mn=G['materials'][q['material']]['name']; info+=[(mn,bool(flat[i]),float(w[i]),len(prim),i) for i in range(len(u))]
            prim.append((q,sc,r)); T.append(X[f]); ax.append(x[f]); sg.append(np.sign(k[np.arange(len(k)),x])[f]); at.append(X[f][np.arange(f.sum()),0,x[f]]); comp.append(c[f]+nc); nc+=len(u)
    T,ax,sg,at,comp=map(np.concatenate,(T,ax,sg,at,comp)); H=defaultdict(list); lo=np.floor(T.min(1)/.8).astype(int); hi=np.floor(T.max(1)/.8).astype(int)
    for i in range(len(T)):
        o=[j for j in(0,1,2) if j!=ax[i]]; key=(ax[i],sg[i],round(at[i]/.004)); U=range(lo[i,o[0]],min(hi[i,o[0]],lo[i,o[0]]+80)+1); W=range(lo[i,o[1]],min(hi[i,o[1]],lo[i,o[1]]+80)+1)
        for u in U:
            for v in W: H[(*key,u,v)].append(i)
    pair=defaultdict(float); seen=set()
    for key,L in H.items():
        M=L+H.get((key[0],key[1],key[2]+1,key[3],key[4]),[])
        if len(M)<2: continue
        for ii,i in enumerate(L):
            for j in M[ii+1:]:
                a,c=comp[i],comp[j]
                if a==c or abs(at[i]-at[j])>.0012: continue   # lines drawn .003 ft before a board are meant to be there
                if not(info[a][1] or info[c][1]): continue
                t=(i,j) if i<j else (j,i)
                if t in seen: continue
                seen.add(t); o=[q for q in(0,1,2) if q!=ax[i]]; A,B=T[i][:,o],T[j][:,o]
                if (A.max(0)<=B.min(0)+.002).any() or (B.max(0)<=A.min(0)+.002).any(): continue
                s=clip(A.tolist(),B.tolist())
                if s>.0015: pair[(a,c) if a<c else (c,a)]+=s
    over=defaultdict(float)
    for (x,c),v in pair.items(): over[x]+=v; over[c]+=v
    for c in over:   # whole walls, floors and ceilings stay where they are: a slit would open along their edges
        mn,f,w,pi,ci=info[c]
        if f and w>2.6 and over[c]<.6*w: info[c]=(mn,False,w,pi,ci)
    order=lambda c:(not info[c][1],info[c][0] not in BACK,round(info[c][2],2),-c)   # the higher one stays in front: what cannot be moved, then frames before bare linings, then the larger
    lv=defaultdict(int); N=defaultdict(set)
    for a,c in pair: N[a].add(c); N[c].add(a)
    for c in sorted(N,key=order,reverse=True): lv[c]=0 if not info[c][1] else max([lv[o]+1 for o in N[c] if order(o)>order(c)],default=0)
    mv={c:min(l,4) for c,l in lv.items() if l}
    if not dry and mv:
        by=defaultdict(list)
        for c in mv: by[info[c][3]].append(c)
        sgn={}; 
        for i in range(len(T)): sgn.setdefault(comp[i],(ax[i],sg[i]))
        for p,L in by.items():
            q,sc,r=prim[p]; P=acc(q['attributes']['POSITION']).astype('f8')
            for c in L: x,s=sgn[c]; P[r==info[c][4],x]-=s*STEP*mv[c]/sc
            t=CT[G['accessors'][q['attributes']['POSITION']]['componentType']]; acc(q['attributes']['POSITION'],np.rint(P) if t!='<f4' else P)
        j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); r=bytes(b[20+n:]); open(path,'wb').write(b'glTF'+(2).to_bytes(4,'little')+(20+len(j)+len(r)).to_bytes(4,'little')+len(j).to_bytes(4,'little')+b'JSON'+j+r)
    left=sum(s for (a,c),s in pair.items() if lv[a]==lv[c]); M=defaultdict(float)
    for (a,c),s in pair.items(): M[tuple(sorted((info[a][0],info[c][0])))]+=s
    return f'{len(mv)} surfaces set apart, {sum(pair.values()):.0f} sq ft that flickered'+(f' ({left:.1f} left)' if left>.1 else ''),sorted(M.items(),key=lambda q:-q[1])[:8]
if __name__=='__main__':
    dry='dry' in sys.argv
    for p in [a for a in sys.argv[1:] if a!='dry']: print(p.split('/')[-2],*apart(p,dry))
