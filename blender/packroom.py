"""raw room bake -> web files. packroom.py <id>"""
import sys,cv2,numpy as np,json,os,shutil,subprocess,cleanroom,soften,trims,buried,seal,lightpic,leaves,envpic
i=sys.argv[1]; WEB='../web_next' if os.path.isdir('../web_next') else '../web'; PUB=os.environ.get('PUB','public')   # a working copy, if there is one
R=f'raw/{i}/'; O=f'{WEB}/{PUB}/{i}/'; T=WEB+'/public/tex/'; J=json.load(open(R+'room.json'))
if os.path.exists(R+'lm.npy'):
    a=np.load(R+'lm.npy').astype('f4'); c,m=cleanroom.cleanroom(R+'room.glb',a,J.get('inst'))
    k=float(np.percentile(c[m],99.8))*1.1; J['k']=round(k,4)
for s in J['mats'].values():
    for q in('tex','nrm'):
        f=s[q]
        if not f: continue
        if f.endswith('.png') and not s['alpha']: g=f.replace('.png','.jpg'); cv2.imwrite(T+g,cv2.imread('tex/'+f),[1,92]); s[q]=g
        elif f.endswith('_n.png'): g=f.replace('.png','.jpg'); cv2.imwrite(T+g,cv2.imread('tex/'+f),[1,92]); s[q]=g
        else: shutil.copy('tex/'+f,T+f)
def heal(p):   # a stair tread whose light came out far darker than the treads beside it takes theirs
    b=bytearray(open(p,'rb').read()); n=int.from_bytes(b[12:16],'little'); G=json.loads(b[20:20+n]); base=28+n; H=0
    def acc(q,t,w): A=G['accessors'][q]; V=G['bufferViews'][A['bufferView']]; return np.ndarray((A['count'],w),t,b,base+V.get('byteOffset',0)+A.get('byteOffset',0),(V.get('byteStride') or np.dtype(t).itemsize*w,np.dtype(t).itemsize))
    for m in G['meshes']:
        for q in m['primitives']:
            if 't_tread' not in G['materials'][q['material']]['name'] or 'COLOR_0' not in q['attributes']: continue
            P=acc(q['attributes']['POSITION'],'<f4',3); N=acc(q['attributes']['NORMAL'],'<f4',3); C=acc(q['attributes']['COLOR_0'],'<u2',4); I=acc(q['indices'],{5125:'<u4',5123:'<u2'}[G['accessors'][q['indices']]['componentType']],1).reshape(-1,3)
            c=P[I].mean(1); L=C[I][:,:,:3].mean((1,2)); up=N[I][:,:,1].mean(1)>.9; new={}
            for f in np.where(up)[0]:
                k=up&(np.abs(c[:,1]-c[f,1])<.03)&(np.hypot(c[:,0]-c[f,0],c[:,2]-c[f,2])<2.5)   ; md=np.median(L[k])
                if k.sum()>5 and L[f]<.35*md: g=np.where(k&(L>.6*md))[0]; g=g[np.argsort(np.hypot(c[g,0]-c[f,0],c[g,2]-c[f,2]))[:4]]; new[f]=C[I[g]].reshape(-1,4).mean(0)
            for f,v in new.items(): C[I[f]]=v.astype('u2')
            H+=len(new)
    if H: open(p,'wb').write(b)
    return H
print('treads healed',heal(R+'room.glb'),'| dark back sides lit',soften.twins(R+'room.glb',R+'room_s.glb'),'|',buried.buried(R+'room_s.glb',R+'room_s.glb'),'| grain taken out of',soften.soften(R+'room_s.glb',R+'room_s.glb'))
if os.path.exists(R+'lm.npy'): print('raised work given the light of its wall: corners, of',trims.relight(R+'room_s.glb',R+'room_p.glb',c,.26))
else: shutil.copy(R+'room_s.glb',R+'room_p.glb')
print('lone dark corners lit',soften.lone(R+'room_p.glb',R+'room_p.glb',dark=.12,least=.4))
HAS=os.path.exists(R+'lm.npy')
if HAS: J['ls']=1; print('light picture:',lightpic.store(c,k,R+'room_p.glb',R+'room_p.glb',O+'lm.jpg'))   # each surface gets the whole range of the picture
J['sides']=leaves.sides(R+'room_p.glb',c if HAS else None,J); print('doors lit on both sides',sum(map(len,J['sides'].values())))
J['envs']=envpic.settle(R,O,J); json.dump(J,open(O+'room.json','w'),separators=(',',':')); print(i,'k',J.get('k'),seal.seal(i,PUB))
print(sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6,'MB')
