"""The colour of every kind of door leaf, seen from afar: python leafcol.py -> web_next/leafcol.json {room: {piece: [r,g,b]}} (linear). tools/portals.mjs hands it on with the doorways, so that a door whose room has not loaded yet already has its own colour."""
import json,struct,os,glob,numpy as np,cv2
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W='../web_next'; TX={}
def tex(n):
    if n not in TX:
        i=None
        for f in(f'{W}/public/tex/{n}',f'tex/{n}'):
            for e in('','.jpg','.png'):
                if i is None and os.path.isfile(f+e): i=cv2.imread(f+e)
        TX[n]=None if i is None else ((i[...,::-1]/255.)**2.2).reshape(-1,3).mean(0)
    return TX[n]
out={}
for f in sorted(glob.glob(W+'/public/*/room.json')):
    id=f.split('/')[-2]; R=json.load(open(f)); S={q['s'] for q in R.get('swing') or []}; g=next((p for p in(f'raw/{id}/room_p.glb',f'raw/{"boatdeck2" if id=="boatdeck" else id}/room_p.glb') if os.path.isfile(p)),None)
    if not S or not g: continue
    b=open(g,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; J=json.loads(b[20:20+n]); B=b[28+n:]; T={5126:'<f4',5123:'<u2',5125:'<u4',5121:'u1'}; N={'SCALAR':1,'VEC3':3}
    def acc(i):
        a=J['accessors'][i]; v=J['bufferViews'][a['bufferView']]; o=v.get('byteOffset',0)+a.get('byteOffset',0); return np.frombuffer(B,T[a['componentType']],N[a['type']]*a['count'],o).reshape(-1,N[a['type']])
    for s in S:
        tot=np.zeros(3); ar=0.
        for q in J['nodes']:
            if 'mesh' not in q or not q['name'].startswith('I_'+s+'__'): continue
            mt=q['name'].split('__')[1].split('.')[0]; m=R['mats'].get(mt)
            if not m or m.get('alpha',1)not in(1,None) and not m.get('tex') or 'glass' in mt or 'pane' in mt: continue
            for p in J['meshes'][q['mesh']]['primitives']:
                P=acc(p['attributes']['POSITION']); I=acc(p['indices']).ravel().reshape(-1,3); a=np.linalg.norm(np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]),axis=1).sum(); c=np.array((m['col'] or [1,1,1])[:3],float); t=tex(m['tex']) if m.get('tex') else None; tot+=a*(t if t is not None else c); ar+=a
        if ar: out.setdefault(id,{})[s]=[round(float(x),3) for x in tot/ar]
json.dump(out,open(W+'/leafcol.json','w')); print(len(out),{k:out[k] for k in('stair2f','stairs2','afterstair','gym') if k in out})
