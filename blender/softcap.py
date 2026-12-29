"""Pieces lit corner by corner can catch far too much light beside a window or a lamp: a handrail came out ten times brighter than the panelling it hangs on.
python softcap.py <room>[:material] ... [knee=1.2] [write]   lists each material whose corners pass the knee; with write, light above the knee is pressed together (one tenth of what is above it stays). Lamps, glass and white paint are left alone."""
import sys,struct,json,os,numpy as np
W='write' in sys.argv; K=float(next((a[5:] for a in sys.argv if a.startswith('knee=')),1.2)); SKIP=('lamp','glow','glass','pane','white','x_','sky','sea','bulb','sun')
def run(room,only=None):
    P=f'raw/{room}/room_p.glb'; B=bytearray(open(P,'rb').read()); L=struct.unpack('<I',B[12:16])[0]; J=json.loads(B[20:20+L]); off=28+L; T={5126:('<f4',4),5123:('<u2',2),5121:('u1',1)}; N={'VEC3':3,'VEC4':4,'VEC2':2}; ch=0
    def acc(k):
        A=J['accessors'][k]; V=J['bufferViews'][A['bufferView']]; t,z=T[A['componentType']]; n=N[A['type']]; st=V.get('byteStride') or z*n; o=off+V.get('byteOffset',0)+A.get('byteOffset',0)
        a=np.lib.stride_tricks.as_strided(np.frombuffer(B,'u1',st*(A['count']-1)+z*n,o),(A['count'],z*n),(st,1)).copy().view(t).reshape(-1,n); return a,o,st,t,z
    for m in J['meshes']:
        for p in m['primitives']:
            a=p['attributes']; mt=J['materials'][p.get('material',0)]['name'].split('.')[0]
            if 'COLOR_0' not in a or not mt.startswith('t_') or any(s in mt for s in SKIP) or (only and mt!=only): continue
            c,o,st,t,z=acc(a['COLOR_0']); top=65535. if z==2 else 255. if z==1 else 1.; l=(c[:,:3]/top)**2*6; g=l.mean(1); hot=g>K
            if not hot.any() or (not only and (g>2*K).sum()<30): continue
            print(f"{room} {mt}: {int(hot.sum())} of {len(g)} corners above {K}, most {g.max():.2f}, middle {np.median(g):.2f}")
            if W: f=(K+(g-K)*.1)/np.maximum(g,1e-6); v=np.clip(np.sqrt(l[hot]*f[hot,None]/6)*top,0,top); v=(v.round() if z<4 else v).astype(t); [B.__setitem__(slice(o+i*st,o+i*st+3*z),v[k].tobytes()) for k,i in enumerate(np.where(hot)[0])]; ch+=int(hot.sum())
    if W and ch: open(P+'.tmp','wb').write(B); os.replace(P+'.tmp',P); print(room,'written',ch)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a!='write' and not a.startswith('knee='): run(*a.split(':'))
