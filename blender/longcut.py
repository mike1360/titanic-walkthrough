"""The open decks are built level, and the page lifts them into the real ship's long curve when they are seen from outside (web src/look.js, uSheer).
A plank or a rail that is one long face could not follow the curve: here every face longer than `least` feet along the ship is cut across at every `step` feet.
cut(src,dst): on raw/<id>/room_p.glb, before the seams are closed. What the corners carry (light, picture places) is measured along the edges, so nothing looks different."""
import numpy as np, tjoin
def faces(A,I,step,least):
    """A: {name: numbers of the corners}, I: faces. Cuts the long ones at the grid line nearest to their middle, again and again"""
    for _ in range(12):
        y=A['POSITION'][:,2][I]; lo,hi=y.min(1),y.max(1); c=np.rint((lo+hi)/2/step)*step; z=((hi-lo)>least)&(c>lo+.2)&(c<hi-.2)
        if not z.any(): break
        F=I[z]; c=c[z]; up=y[z]>c[:,None]; one=up.sum(1)==1; k=np.where(one,up.argmax(1),(~up).argmax(1)); r=np.arange(len(F)); L,M,N=F[r,k],F[r,(k+1)%3],F[r,(k+2)%3]
        e=np.concatenate([np.c_[L,M],np.c_[L,N]]); cc=np.r_[c,c]; s=np.sort(e,1); key=np.c_[s,np.rint(cc/step).astype('i8')]; u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True); inv=inv.ravel(); a,b,g=u[:,0],u[:,1],u[:,2]*step
        P=A['POSITION']; sw=P[a,2]>P[b,2]; a,b=np.where(sw,b,a),np.where(sw,a,b); t=((g-P[a,2])/(P[b,2]-P[a,2]))[:,None]; n0=len(P)   # always measured from the lower end, so that two faces that share an edge get the same place
        for m in A:
            v=A[m][a]+(A[m][b]-A[m][a])*t
            if m=='POSITION': v[:,2]=g
            if m=='NORMAL': v/=np.maximum(np.linalg.norm(v,axis=1),1e-9)[:,None]
            A[m]=np.concatenate([A[m],v])
        p,q=n0+inv[:len(F)],n0+inv[len(F):]; I=np.concatenate([I[~z],np.c_[L,p,q],np.c_[p,M,N],np.c_[p,N,q]])
    P=A['POSITION'][I]; ok=np.linalg.norm(np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]),axis=1)>1e-7; return A,I[ok]
def cut(src,dst,step=20.,least=22.):
    G,acc=tjoin.read(src); prims={}; n0=n1=0
    for nd in G['nodes']:
        if 'mesh' not in nd: continue
        for k,q in enumerate(G['meshes'][nd['mesh']]['primitives']):
            at={a:(acc(x),G['accessors'][x]['type'],G['accessors'][x]['componentType'],G['accessors'][x].get('normalized',False)) for a,x in q['attributes'].items()}; I=acc(q['indices']).reshape(-1,3).astype('i8'); n0+=len(I)
            if not nd['name'].startswith('I_') and nd['name']!='SOLID':
                A,I=faces({m:v[0].astype('f8') for m,v in at.items()},I,step,least); at={m:((np.rint(A[m]) if v[0].dtype.kind in 'iu' else A[m]).astype(v[0].dtype),*v[1:]) for m,v in at.items()}
            n1+=len(I); prims[(nd['mesh'],k)]=(at,I)
    tjoin.write(dst,G,prims); return f'long faces cut across, faces {n0} to {n1}'
if __name__=='__main__':
    import sys; print(cut(sys.argv[1],sys.argv[2]))
