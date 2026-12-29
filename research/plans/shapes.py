"""regions -> outlines, doors (the little swing marks are notches in the outline) and the one-figure berth counts"""
import cv2,numpy as np,json,sys
d=sys.argv[1]; R=json.load(open(f'{d}_rooms.json')); lb=np.load(f'{d}_lb.npy'); n=np.load(f'{d}_n.npy'); H,W=lb.shape; ink=(n<150).astype('u1')
def el(a): return cv2.getStructuringElement(cv2.MORPH_RECT,(a,a))
out=[]
for r in R:
    x,y,w,h=r['box']; P=30; X0,Y0,X1,Y1=max(0,x-P),max(0,y-P),min(W,x+w+P),min(H,y+h+P); m=(lb[Y0:Y1,X0:X1]==r['i']).astype('u1')
    cn,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros_like(m); cv2.drawContours(f,cn,-1,1,-1)   # lettering filled in
    pad=cv2.copyMakeBorder(f,40,40,40,40,cv2.BORDER_CONSTANT); s=27 if min(w,h)>60 else 15; cl=cv2.morphologyEx(pad,cv2.MORPH_CLOSE,el(s))[40:-40,40:-40]
    # closing also bridges narrow inlets of a corridor: only take small notches that hold ink
    nt=cl&(1-f); nc,l2,st,ce=cv2.connectedComponentsWithStats(nt,connectivity=8); D=[]; body=f.copy()
    for i in range(1,nc):
        a=st[i,4]; bw,bh=st[i,2],st[i,3]
        if a<45 or a>900 or max(bw,bh)>44 or min(bw,bh)<7:
            if a<45: body[l2==i]=1
            continue
        k=(l2==i); q=ink[Y0:Y1,X0:X1][k].mean()
        body[k]=1
        if q>.12: D.append([float(ce[i][0]+X0),float(ce[i][1]+Y0),int(a),int(bw),int(bh)])
    cn,_=cv2.findContours(body,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cn,key=cv2.contourArea); ap=cv2.approxPolyDP(c,4.,True)[:,0,:]+[X0,Y0]
    # one big figure in the middle?
    hole=f&(1-m); nc,l3,st,_=cv2.connectedComponentsWithStats(hole,connectivity=8); G=[st[i] for i in range(1,nc) if st[i,4]>60]
    out.append(dict(id=r['id'],box=r['box'],a=r['a'],c=r['c'],poly=ap.tolist(),ticks=D,glyph=[[int(g[0]+X0),int(g[1]+Y0),int(g[2]),int(g[3]),int(g[4])] for g in G]))
json.dump(out,open(f'{d}_shapes.json','w')); print(d,len(out),'ticks',sum(len(o['ticks']) for o in out),'single figure',sum(len(o['glyph'])==1 for o in out))
v=cv2.cvtColor(n,cv2.COLOR_GRAY2BGR); v=cv2.addWeighted(v,.55,np.full_like(v,255),.45,0)
for o in out:
    cv2.polylines(v,[np.array(o['poly'])],True,(200,90,0),2)
    for t in o['ticks']: cv2.circle(v,(int(t[0]),int(t[1])),9,(0,0,230),2)
cv2.imwrite(f'{d}_shape.jpg',v,[1,88])
