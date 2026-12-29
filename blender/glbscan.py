"""long thin triangles in a raw deck section: python glbscan.py raw/deckD2/room.glb"""
import sys,json,struct,numpy as np,collections
b=open(sys.argv[1],'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[20+n+8:]
T={5120:'i1',5121:'u1',5122:'i2',5123:'u2',5125:'u4',5126:'f4'}; K={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}
def acc(i):
    a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); k=K[a['type']]; t=np.dtype('<'+T[a['componentType']]); st=v.get('byteStride') or t.itemsize*k
    return np.lib.stride_tricks.as_strided(np.frombuffer(B,t,offset=o,count=(st//t.itemsize)*(a['count']-1)+k),(a['count'],k),(st,t.itemsize)).copy()
R=[]
for nd in J['nodes']:
    if 'mesh' not in nd: continue
    for p in J['meshes'][nd['mesh']]['primitives']:
        P=acc(p['attributes']['POSITION'])*3.28084; I=acc(p['indices']).reshape(-1,3); E=np.stack([np.linalg.norm(P[I[:,k]]-P[I[:,(k+1)%3]],axis=1) for k in range(3)],1); m=J['materials'][p['material']]['name'] if 'material' in p else ''; long_=E.max(1); q=int((long_>1.9).sum())
        if q and (nd['name'].startswith('i_') or 'i_' in nd['name']): k=int(long_.argmax()); R.append((round(float(long_.max()),2),q,len(I),nd['name'],m,P[I[k]].round(2).tolist()))
R.sort(reverse=True); print(len(R),'meshes with long edges'); [print(*r) for r in R[:12]]
