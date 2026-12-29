"""Lays the grain of wood along the piece. A stile, a rail, a moulding, a post or a table leg is cut along the grain; some rooms had the picture lying across it.
grain(file, textures of the materials): in place, on a packed room. Every patch of surface with one continuous picture is measured along and across; when it is long and narrow (or tall, like a post, a door or its panels; low wide panels stay as their maker laid them) and the grain runs the short way, the picture is turned by a quarter and keeps its scale.
python3 grain.py dry <room> ... reports only"""
import sys,os,re,json,numpy as np
from collections import defaultdict
H=os.path.dirname(os.path.abspath(__file__))
ALONGU='pm_teakw pm_teak ra_wal rr_wood fc_deal oak fs_mahog sm_mahog rr_dark ds_mahog of_mahog rd_mahog ff_walnut lb_mahog p1_ashp ff_satin ds_oak p1_rosr p1_rosp tf_oak p1_oakd p1_oak ff_mahog s2_oak p1_oakb p2_oakl s2_rail p1_satm of_oak p1_mahog pm_beech p2_dark p2_flame p1_syc p1_sycb'.split()   # pictures with the grain from left to right
ALONGV='tf_goak cp_oak c_walnut r_oakd tf_lomahog tf_oakw r_oak'.split()   # from top to bottom. Pictures of boards with joints are in neither list: their direction was chosen for the floor or wall they lie on
PAGE=('dk_sill','fs_teak')   # the page itself turns these when it loads them
CT={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}; NC={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}; MAXN={'u1':255.,'<u2':65535.,'i1':127.,'<i2':32767.}
def axis(tex):
    t=os.path.basename(tex or '').rsplit('.',1)[0]; return 0 if t in ALONGU else 1 if t in ALONGV else None
def grain(path,mats,dry=False,show=None):
    b=bytearray(open(path,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; bin_=b[base:]; extra=bytearray(); A=G['accessors']; done={}; stat=defaultdict(lambda:[0.,0.,0])
    def acc(q):
        a=A[q]; V=G['bufferViews'][a['bufferView']]; t=np.dtype(CT[a['componentType']]); w=NC[a['type']]; X=np.array(np.ndarray((a['count'],w),t,b,base+V.get('byteOffset',0)+a.get('byteOffset',0),(V.get('byteStride') or t.itemsize*w,t.itemsize)))
        return X/MAXN[CT[a['componentType']]] if a.get('normalized') else X
    for nd in G['nodes']:
        nm=nd.get('name','')
        if 'mesh' not in nd or nm.startswith(('SOLID','VEN_')): continue
        for q in G['meshes'][nd['mesh']]['primitives']:
            mn=re.sub(r'^[tm]_|\.\d+$','',G['materials'][q['material']]['name']); ax=axis((mats.get(mn) or {}).get('tex')); at=q['attributes']
            if ax is None or mn in PAGE or 'TEXCOORD_0' not in at or (at['TEXCOORD_0'],at['POSITION'],q['indices']) in done: continue
            done[at['TEXCOORD_0'],at['POSITION'],q['indices']]=1; sc=nd.get('scale',[1,1,1])[0]/.3048; P=acc(at['POSITION']).astype('f8')*sc; U=acc(at['TEXCOORD_0']).astype('f8'); I=acc(q['indices']).reshape(-1,3).astype(int)
            k=np.concatenate([np.rint(P/.002),np.rint(U/.0008)],1).astype('i8'); _,w=np.unique(k,axis=0,return_inverse=True); w=w.ravel(); J=w[I]; r=np.arange(w.max()+1)   # corners with the same place and the same spot of the picture hang together
            while True:
                m=r[J].min(1); s=r.copy(); np.minimum.at(s,J.ravel(),np.repeat(m,3)); s=s[s]
                if (s==r).all(): break
                r=s
            u,r=np.unique(r,return_inverse=True); c=r[J[:,0]]; N=len(u); X=P[I]; T=U[I]; e1,e2=X[:,1]-X[:,0],X[:,2]-X[:,0]; d1,d2=T[:,1]-T[:,0],T[:,2]-T[:,0]; det=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1]; a=np.linalg.norm(np.cross(e1,e2),axis=1)/2; ok=(np.abs(det)>1e-9)&(a>1e-7); D=np.where(ok,det,1.)[:,None]
            Pu=(e1*d2[:,1:2]-e2*d1[:,1:2])/D; Pv=(e2*d1[:,0:1]-e1*d2[:,0:1])/D; W=np.zeros(N); np.add.at(W,c[ok],a[ok]); W=np.maximum(W,1e-9)
            S=np.zeros((N,2)); np.add.at(S[:,0],c[ok],(np.linalg.norm(Pu,axis=1)*a)[ok]); np.add.at(S[:,1],c[ok],(np.linalg.norm(Pv,axis=1)*a)[ok]); S/=W[:,None]
            up=np.zeros((N,2)); np.add.at(up[:,0],c[ok],(np.abs(Pu[:,1])*a)[ok]); np.add.at(up[:,1],c[ok],(np.abs(Pv[:,1])*a)[ok]); up/=W[:,None]*np.maximum(S,1e-9)   # how upright each direction of the picture is
            vc=r[w]; lo=np.full((N,2),1e9); hi=np.full((N,2),-1e9); np.minimum.at(lo,vc,U); np.maximum.at(hi,vc,U); L=(hi-lo)*S; long_=L.argmax(1); i=np.arange(N); l,s=L[i,long_],np.maximum(L[i,1-long_],1e-6); tall=up[i,long_]>.8
            narrow=((s<=.62)&(l>=3.*s)|tall&(s<=3.2)&(l>=1.5*s))&(l>.12); bad=narrow&(long_!=ax)&(S.min(1)>1e-3); stat[mn][0]+=W[narrow&~bad].sum(); stat[mn][1]+=W[bad].sum(); stat[mn][2]+=int(bad.sum())
            if show is not None:
                M=np.zeros((N,3)); np.add.at(M,c,X.mean(1)*np.maximum(a,1e-9)[:,None]); M/=np.maximum(np.bincount(c,np.maximum(a,1e-9),N),1e-9)[:,None]; show+=[(mn,nm,round(float(W[j]),1),round(float(l[j]),2),round(float(s[j]),2),'tall' if tall[j] else 'wide',(round(float(M[j,0]),1),round(float(-M[j,2]),1),round(float(M[j,1]),1))) for j in np.flatnonzero(bad)]
            if dry or not bad.any(): continue
            f=np.clip(S[:,1]/np.maximum(S[:,0],1e-9),.25,4.); t=bad[vc]; Q=U.copy(); Q[t,0]=U[t,1]*f[vc[t]]; Q[t,1]=U[t,0]/f[vc[t]]
            while (len(bin_)+len(extra))%4: extra.append(0)
            G['bufferViews'].append(dict(buffer=0,byteOffset=len(bin_)+len(extra),byteLength=len(Q)*8,target=34962)); extra+=Q.astype('<f4').tobytes(); A.append(dict(bufferView=len(G['bufferViews'])-1,componentType=5126,count=len(Q),type='VEC2')); at['TEXCOORD_0']=len(A)-1
    if extra:
        while (len(bin_)+len(extra))%4: extra.append(0)
        body=bytes(bin_[:G['buffers'][0]['byteLength']])+b'\0'*0; pad=bytes(bin_); G['buffers'][0]['byteLength']=len(bin_)+len(extra); j=json.dumps(G,separators=(',',':')).encode(); j+=b' '*((-len(j))%4); r=pad+bytes(extra)
        open(path,'wb').write(b'glTF'+(2).to_bytes(4,'little')+(28+len(j)+len(r)).to_bytes(4,'little')+len(j).to_bytes(4,'little')+b'JSON'+j+len(r).to_bytes(4,'little')+b'BIN\0'+r)
    B=sorted(((m,*v) for m,v in stat.items() if v[1]>.05),key=lambda q:-q[2]); return f"{sum(v[2] for v in stat.values())} pieces of wood turned, {sum(v[1] for v in stat.values()):.0f} sq ft (already right {sum(v[0] for v in stat.values()):.0f})",B
if __name__=='__main__':
    for i in sys.argv[2:]:
        W=f'{H}/../web_next/public/{i}/room.json'; s,B=grain(f'{H}/raw/{i}/room_p.glb',json.load(open(W))['mats'],True); print(i,s,' '.join(f'{m} {bad:.0f}/{ok+bad:.0f}' for m,ok,bad,_ in B[:9]),flush=True)
