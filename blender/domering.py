"""The oak mouldings round the dome of the after staircase lie in a gap a few inches high under the ceiling and come out nearly black. Run after each new light of 'afterstair', then pack the room again: their corners get at least .13 (half the light of the wood around them). A choice of the eye.   $PY domering.py [least=.13]"""
import sys,struct,json,os,numpy as np
K=float(next((a[6:] for a in sys.argv if a.startswith('least=')),.13)); A0,B0,CY=9.93,9.25,-233.4-9.8; FT=.3048
P='raw/afterstair/room.glb'; B=bytearray(open(P,'rb').read()); L=struct.unpack('<I',B[12:16])[0]; J=json.loads(B[20:20+L]); off=28+L; T={5126:('<f4',4),5123:('<u2',2),5121:('u1',1)}; N={'VEC3':3,'VEC4':4,'VEC2':2}; ch=0
def acc(k):
    A=J['accessors'][k]; V=J['bufferViews'][A['bufferView']]; t,z=T[A['componentType']]; n=N[A['type']]; st=V.get('byteStride') or z*n; o=off+V.get('byteOffset',0)+A.get('byteOffset',0)
    return np.lib.stride_tricks.as_strided(np.frombuffer(B,'u1',st*(A['count']-1)+z*n,o),(A['count'],z*n),(st,1)).copy().view(t).reshape(-1,n),o,st,t,z
for nd in J['nodes']:
    if 'mesh' not in nd or nd.get('name','').startswith('I_'): continue
    for p in J['meshes'][nd['mesh']]['primitives']:
        a=p['attributes']; mt=J['materials'][p.get('material',0)]['name'].split('.')[0]
        if 'COLOR_0' not in a: continue
        q=acc(a['POSITION'])[0].astype(float); s=nd.get('scale',[1,1,1]); X,Y,Z=q[:,0]*s[0],-q[:,2]*s[2],q[:,1]*s[1]
        if abs(X).max()<14 and abs(Y).max()<90: X,Y,Z=X/FT,Y/FT,Z/FT
        r=np.hypot(X/A0,(Y-CY)/B0); on=(r>.985)&(r<1.045)&(Z>7.9)&(Z<8.5)
        if not on.any(): continue
        c,o,st,t,z=acc(a['COLOR_0']); top=65535. if z==2 else 255. if z==1 else 1.; l=(c[:,:3]/top)**2*6; g=l.mean(1); low=on&(g<K); print(mt,int(on.sum()),'corners in the ring, dark',int(low.sum()),'middle light %.3f'%np.median(g[on]))
        tint=np.array([1.12,1.,.80]); want=np.maximum(l,K*tint/tint.mean())
        if mt=='t_cwhite':   # the plaster's inner edge lies hidden behind the oak ring: it takes the light of the plaster further out, else the whole field shows a wedge of shade
            out=np.where((r>=1.045)&(np.abs(Z-8.30)<.05)&(g>.12))[0]; on=(r>.985)&(r<1.045)&(np.abs(Z-8.30)<.05); low=on
            for i in np.where(on)[0]: j=out[np.argsort((X[out]-X[i])**2+(Y[out]-Y[i])**2)[:3]]; want[i]=l[j].mean(0)*.9
        v=np.sqrt(want/6)*top; v=(v.round() if z<4 else v).astype(t); [B.__setitem__(slice(o+i*st,o+i*st+3*z),v[i].tobytes()) for i in np.where(low)[0]]; ch+=int(low.sum())
if ch: open(P+'.tmp','wb').write(B); os.replace(P+'.tmp',P)
print('lifted',ch)
