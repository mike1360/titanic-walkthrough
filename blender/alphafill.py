"""alphafill.py [write]: pictures with holes (cane, net, lace, carving) carry the colour of the nearest solid part on into the holes. Seen from afar the page mixes both sides of an edge, and a dark ground behind the holes drew a dark line round every hole."""
import cv2,glob,json,os,sys,numpy as np
D=os.path.dirname(os.path.abspath(__file__)); W=D+'/../web_next/public'
use=set()
for f in glob.glob(W+'/*/room.json'):
    for m in json.load(open(f))['mats'].values():
        if m.get('alpha') and m.get('tex'): use.add(m['tex'])
def fill(a):
    al=a[...,3]; M=(al>150).astype('f4'); rgb=a[...,:3].astype('f4'); out=rgb.copy(); left=M<.5
    for s in(1.2,2.5,5,10,20,40,80,160):
        w=cv2.GaussianBlur(M,(0,0),s); c=cv2.GaussianBlur(rgb*M[...,None],(0,0),s); k=left&(w>.02); out[k]=c[k]/w[k][:,None]; left&=~k
    if left.any(): out[left]=rgb[M>0].mean(0)
    # half see-through edge pixels go over gently
    b=np.clip((al.astype('f4')-150)/60,0,1)[...,None]; out=out*(1-b)+rgb*b; r=a.copy(); r[...,:3]=np.clip(out,0,255).astype('u1'); return r
for t in sorted(use):
    p=f'{W}/tex/{t}'
    if not os.path.exists(p): continue
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED)
    if a.ndim<3 or a.shape[2]<4: continue
    al=a[...,3]; near=lambda m:cv2.dilate(m.astype('u1'),np.ones((9,9),'u1'))>0; e1=(al>150)&near(al<=150); e0=(al<100)&near(al>150)
    if not e1.any() or not e0.any(): continue
    q=a[...,:3][e0].mean()/max(1,a[...,:3][e1].mean())
    if q>.93: continue
    b=fill(a); print(f'{t:20} outside/inside {q:.2f} -> {b[...,:3][e0].mean()/b[...,:3][e1].mean():.2f}')
    if 'write' in sys.argv:
        for d in(D+'/tex',W+'/tex'):
            if os.path.exists(f'{d}/{t}'): cv2.imwrite(f'{d}/{t}.tmp.png',b); os.replace(f'{d}/{t}.tmp.png',f'{d}/{t}')
