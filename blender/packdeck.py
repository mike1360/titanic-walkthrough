"""raw deck section -> web files. packdeck.py <section>"""
import sys,cv2,numpy as np,json,os,shutil,subprocess,clean,trims,soften,buried,seal,lightpic,leaves,onwall,envpic,eyes
i=sys.argv[1]; WEB='../web_next'; PUB=os.environ.get('PUB','public'); R=f'raw/{i}/'; O=f'{WEB}/{PUB}/{i}/'; T=WEB+'/public/tex/'; os.makedirs(O,exist_ok=True); J=json.load(open(R+'room.json')); L=json.load(open(R+'patches.json')); a=np.load(R+'lm.npy').astype('f4'); N=a.shape[0]; c=np.nan_to_num(a[...,:3]); lit=(a[...,3]>.01); out=np.zeros_like(c); K=np.ones((3,3),'u1')
lightpic.names(R+'room.glb'); S=[]; under=lightpic.cover(R+'room.glb',N,inst=J['inst'])>0   # points that lie under mouldings, exactly, from the model
for x,y,w,h in L['patch']:   # patches are counted from the bottom, the picture from the top
    s=(slice(N-y-h,N-y),slice(x,x+w)); q=c[s]; m=lit[s]; l=q.mean(2); out[s]=q
    if m.sum()<4: continue
    # what lies behind something raised comes out black, and half black along its edge: it takes the light beside it
    near=cv2.dilate(cv2.erode(cv2.blur(l*m,(3,3))/np.maximum(cv2.blur(m.astype('f4'),(3,3)),1e-3),K,iterations=1),np.ones((9,9),'u1'),iterations=1); md=float(np.median(l[m])); black=(~m)|(l<.012*md); hid=black|((l<.30*near)&(cv2.dilate(black.astype('u1'),np.ones((11,11),'u1'))>0));   # half black only counts beside black: the edge of a true shadow stays
    rim=cv2.dilate(hid.astype('u1'),K)>0; hid|=under[s]; hid|=lightpic.lines(l,~hid)
    w1=(~hid).astype('f4'); w1[rim&~hid]=.12
    if w1.sum()<.5: w1=m.astype('f4')
    out[s]=clean.fill(q.astype('f4'),w1)
    S.append(s)
out=np.maximum(clean.clean(np.clip(out,0,60),S),0)
for s in S: out[s]=clean.spots(clean.spots(out[s]),170,6)
m=out.max(2)>0; k=float(np.percentile(out[m],99.8))*1.1; J['k']=round(k,4)
J['envs']=envpic.settle(R,O,J); J['lum']=[]   # how bright each family of rooms is, so that brass and nickel shine as much in a dim passage as in a bright cabin
for e in range(len(J['probes'])): h=cv2.imread(f'{R}env{e}.hdr',cv2.IMREAD_UNCHANGED).mean(2); w=np.repeat(np.cos((np.arange(h.shape[0])+.5)/h.shape[0]*np.pi-np.pi/2)[:,None],h.shape[1],1); h=np.minimum(h,4*np.median(h)+1e-4); J['lum'].append(round(float((h*w).sum()/w.sum()),4))
for s in J['mats'].values():
    for q in('tex','nrm'):
        f=s[q]
        if not f: continue
        if f.endswith('.png') and not s['alpha']:
            g=f.replace('.png','.jpg'); s[q]=g
            if not os.path.exists(T+g) or os.path.getmtime(T+g)<os.path.getmtime('tex/'+f): cv2.imwrite(T+g,cv2.imread('tex/'+f),[1,92])
        elif not os.path.exists(T+f) or os.path.getmtime(T+f)<os.path.getmtime('tex/'+f): shutil.copy('tex/'+f,T+f)
print('dark back sides lit',soften.twins(R+'room.glb',R+'room_s.glb'),'|',buried.buried(R+'room_s.glb',R+'room_s.glb'),'| grain taken out of',soften.soften(R+'room_s.glb',R+'room_s.glb')); print('raised work given the light of its wall: corners, of',trims.relight(R+'room_s.glb',R+'room_p.glb',out),'| lone dark corners lit',soften.lone(R+'room_p.glb',R+'room_p.glb'))
print(onwall.move(R+'room_p.glb',R+'room_p.glb',out,J['mats']))
J['sides']=leaves.sides(R+'room_p.glb',out,J); J['ls']=1; print('light picture:',lightpic.store(out,k,R+'room_p.glb',R+'room_p.glb',O+'lm.jpg'),'| doors lit on both sides',sum(map(len,J['sides'].values())))
J.update(eye=eyes.eyes(i)) if eyes.eyes(i) else 0; json.dump(J,open(O+'room.json','w'),separators=(',',':')); print(i,'k',J['k'],seal.seal(i,PUB)); print({f:round(os.path.getsize(O+f)/1e6,2) for f in sorted(os.listdir(O))})
