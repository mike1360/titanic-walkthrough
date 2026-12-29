# hand.py deck...: the rooms whose outline came from a box drawn by hand, on the plate, to check them. hand_<n>.jpg
import json,sys,cv2,numpy as np
from voids_crop import crop
cells=[]
for d in sys.argv[1:]:
    J=json.load(open(f'../../blender/plans/{d}.json')); L=json.load(open(f'lab/{d}.json'))+json.load(open('lab/more.json')).get(d,[]); n=sum('rect' in l for l in L); top=max(r['id'] for r in J['rooms']); R=[r for r in J['rooms'] if r['id']>top-n]; print(d,n,'boxed',len(R),'kept')
    for r in R:
        xs=[p[0] for p in r['p']]; ys=[p[1] for p in r['p']]; c=((min(xs)+max(xs))/2,(min(ys)+max(ys))/2); s=max(max(xs)-min(xs),max(ys)-min(ys))/2+6; Z=300/(2*s); im=crop(d,c[1]-s,c[1]+s,c[0]-s,c[0]+s,Z)[:300,:300]; im=cv2.copyMakeBorder(im,0,300-im.shape[0],0,300-im.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)); T=lambda p:(int((p[1]-c[1]+s)*Z),int((p[0]-c[0]+s)*Z))
        for q in J['rooms']:
            if q['id']!=r['id'] and any(abs(p[0]-c[0])<s and abs(p[1]-c[1])<s for p in q['p']): cv2.polylines(im,[np.array([T(p) for p in q['p']])],True,(230,150,60),1,cv2.LINE_AA)
        ov=im.copy(); cv2.fillPoly(ov,[np.array([T(p) for p in r['p']])],(120,210,255)); im=cv2.addWeighted(ov,.4,im,.6,0); cv2.polylines(im,[np.array([T(p) for p in r['p']])],True,(0,0,220),1)
        cv2.putText(im,f"{d}{r['id']} {r['k']}",(4,16),0,.5,(0,0,220),2); cv2.putText(im,f'y{c[1]-s:.0f}..{c[1]+s:.0f} x{c[0]-s:.0f}..{c[0]+s:.0f}',(4,294),0,.42,(0,110,0),1); cv2.rectangle(im,(0,0),(299,299),(0,0,0),1); cells.append(im)
for s in range(0,len(cells),30):
    c=cells[s:s+30]; c+=[np.full((300,300,3),255,'u1')]*(-len(c)%6); cv2.imwrite(f'hand_{s//30}.jpg',np.vstack([np.hstack(c[i:i+6]) for i in range(0,len(c),6)]))
print(len(cells))
