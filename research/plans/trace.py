"""Traces a deck from a 1911 plate. Long strokes are walls, short loose ones are lettering, small marks standing on a wall are door swings. trace.py <deck>"""
import cv2,numpy as np,json,sys
DECKS=json.load(open('decks.json')); d=sys.argv[1]; C=DECKS[d]; FIX=json.load(open('fix.json')).get(d,{}) 
img=cv2.imread(f"p{C['plate']}.jpg",0); y0,y1=C['y']; x0,x1=C['x']; I=img[y0:y1,x0:x1]; H,W=I.shape
bg=cv2.medianBlur(cv2.resize(I,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),31); bg=cv2.resize(bg,(W,H)); n=np.clip(I.astype('f4')/np.maximum(bg,1)*255,0,255).astype('u1')
ink=(n<C.get('th',165)).astype('u1'); k=lambda a,b:np.ones((b,a),'u1')
for a in FIX.get('erase',[]): ink[a[1]:a[3],a[0]:a[2]]=0
def line(L,deg):
    r=L//2; K=np.zeros((2*r+1,2*r+1),'u1'); a=np.radians(deg); dx,dy=np.cos(a)*r,-np.sin(a)*r; cv2.line(K,(int(round(r-dx)),int(round(r-dy))),(int(round(r+dx)),int(round(r+dy))),1,1); return K
fat=cv2.dilate(ink,k(3,3)); axis=np.zeros_like(ink); slant=np.zeros_like(ink)
def runs(L,h): a=cv2.dilate(ink,k(1,3) if h else k(3,1)); a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,k(5,1) if h else k(1,5)); return cv2.morphologyEx(a,cv2.MORPH_OPEN,k(L,1) if h else k(1,L))&fat
axis=runs(44,1)|runs(44,0)
for g in[a for a in range(0,180,4) if min(a%90,90-a%90)>1]: slant|=cv2.morphologyEx(ink,cv2.MORPH_OPEN,line(57 if min(g%90,90-g%90)<25 else 85,g))
wall=((axis|cv2.dilate(slant,k(3,3)))&fat).astype('u1')
# short bits that join two walls are walls too
rest=(ink&(1-cv2.dilate(wall,k(3,3)))).astype('u1'); nc,lb,st,ce=cv2.connectedComponentsWithStats(rest,connectivity=8); near=cv2.dilate(wall,k(9,9)); ticks=[]; add=np.zeros_like(ink)
for i in range(1,nc):
    x,y,w,h,a=st[i]
    if a<6: continue
    m=lb[y:y+h,x:x+w]==i; t=near[y:y+h,x:x+w]&m; q,_=cv2.connectedComponents(t.astype('u1')); q-=1
    if min(w,h)<=9 and q>=2: add[y:y+h,x:x+w]|=m; continue
    if q>=1 and 9<=max(w,h)<=46 and min(w,h)>=6 and 35<a<520: ticks.append([float(ce[i][0]),float(ce[i][1]),int(x),int(y),int(w),int(h),int(a),int(q)])
wall|=cv2.dilate(add,k(5,5))&fat
for a in FIX.get('lines',[]): cv2.line(wall,(a[0],a[1]),(a[2],a[3]),1,5)
wall=cv2.morphologyEx(wall,cv2.MORPH_CLOSE,k(7,7)); cv2.imwrite(f'{d}_wall.png',255-255*wall); np.save(f'{d}_n.npy',n)
free=(cv2.dilate(wall,k(3,3))==0).astype('u1'); nc,lb,st,ce=cv2.connectedComponentsWithStats(free,connectivity=4); R=[]
for i in range(1,nc):
    x,y,w,h,a=st[i]
    if a<420 or min(w,h)<15 or x<=1 or y<=1 or x+w>=W-1 or y+h>=H-1: continue
    x_,y_=max(0,x-6),max(0,y-6); m=(lb[y_:y+h+6,x_:x+w+6]==i).astype('u1'); cn,hi=cv2.findContours(m,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE); o=[c for c,q in zip(cn,hi[0]) if q[3]<0]; c=max(o,key=cv2.contourArea); holes=[c2 for c2,q in zip(cn,hi[0]) if q[3]>=0 and cv2.contourArea(c2)>900]
    f=lambda c:(cv2.approxPolyDP(c,3.2,True)[:,0,:]+[x_,y_]).tolist(); R.append(dict(id=0,i=i,box=[int(v) for v in(x,y,w,h)],a=int(a),poly=f(c),holes=[f(q) for q in holes],ticks=[]))
R.sort(key=lambda r:(r['box'][0]//60,r['box'][1])); own=np.full(nc,-1,'i4')
for j,r in enumerate(R): r['id']=j; own[r.pop('i')]=j
lab=own[lb]; np.save(f'{d}_lab.npy',lab.astype('i4'))
for t in ticks:
    q=lab[t[3]:t[3]+t[5],t[2]:t[2]+t[4]]; q=q[q>=0]
    if len(q): R[int(np.bincount(q).argmax())]['ticks'].append(t)
# lettering inside each region: count of loose pieces, and the picture of a single figure
let=(ink&(1-cv2.dilate(wall,k(5,5)))).astype('u1'); nc,lb2,st,ce=cv2.connectedComponentsWithStats(let,connectivity=8)
G=[[] for _ in R]
for i in range(1,nc):
    x,y,w,h,a=st[i]
    if a>=70 and h>=17:
        j=lab[y:y+h,x:x+w]; j=j[j>=0]
        if len(j): G[int(np.bincount(j).argmax())].append([int(v) for v in(x,y,w,h,a)])
for r,g in zip(R,G): r['g']=g
json.dump(R,open(f'{d}_rooms.json','w')); print(d,'regions',len(R),'ticks',sum(len(r['ticks']) for r in R),'one figure',sum(len(r['g'])==1 for r in R))
v=cv2.cvtColor(n,cv2.COLOR_GRAY2BGR); rng=np.random.default_rng(3); lut=np.full((len(R)+1,3),255,'f4'); lut[:-1]=rng.integers(150,250,(len(R),3)); v=(v.astype('f4')*lut[lab]/255).astype('u1')
for r in R:
    cv2.polylines(v,[np.array(r['poly'])],True,(200,90,0),1); [cv2.circle(v,(int(t[0]),int(t[1])),8,(0,0,230),2) for t in r['ticks']]
    x,y,w,h=r['box']; m=lab[y:y+h,x:x+w]==r['id']; ds=cv2.distanceTransform(m.astype('u1'),cv2.DIST_L2,3); py,px=np.unravel_index(ds.argmax(),ds.shape); cv2.putText(v,str(r['id']),(x+w//2-14 if w*h<30000 else x+px-14,y+h-6 if w*h<30000 else y+py+34),0,.55,(150,0,150),2)
cv2.imwrite(f'{d}_view.jpg',v,[1,90])
