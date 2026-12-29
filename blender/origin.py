"""stray corners at the ship's origin, per section and material: python origin.py [section ...]"""
import sys,json,struct,glob,numpy as np
def load(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[20+n+8:]
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]; t=np.dtype({5123:'<u2',5125:'<u4',5126:'<f4',5121:'u1'}[a['componentType']]); return np.frombuffer(B,t,count=a['count']*k,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,k)
    return J,acc
for s in sys.argv[1:] or sorted(x.split('/')[1] for x in glob.glob('raw/deck*/room.glb')):
    J,acc=load(f'raw/{s}/room.glb'); o=[]
    for nd in J['nodes']:
        if 'mesh' not in nd or nd['name'].startswith('I_'): continue
        for p in J['meshes'][nd['mesh']]['primitives']:
            P=acc(p['attributes']['POSITION']); Q=np.c_[P[:,0],-P[:,2],P[:,1]]; z=(np.abs(Q)<1e-4).all(1)
            if not z.any(): continue
            I=acc(p['indices']).reshape(-1,3); t=I[z[I].any(1)]; V=Q[t].reshape(-1,3); V=V[np.abs(V).max(1)>1e-3]; d=V/np.linalg.norm(V,axis=1)[:,None]; u=np.unique(d.round(1),axis=0) if len(d) else []; o.append((nd['name'],int(z.sum()),len(t),len(u)))
    print(s,o)
