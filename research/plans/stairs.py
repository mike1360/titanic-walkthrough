"""Flights of steps on the plates: rows of thin white slots between the treads. Prints each one in ship feet."""
import cv2,json,numpy as np,sys
from feet import ft
out={}
for d in 'BOAT A B C D E F G O LO POOP FC T'.split():
    n=np.load(d+'_n.npy'); H,W=n.shape; free=(n>150).astype('u1'); nc,lb,st,ce=cv2.connectedComponentsWithStats(free,connectivity=4); S=[]
    for i in range(1,nc):
        x,y,w,h,a=st[i]
        if 60<a<1400 and min(w,h)<=15 and min(w,h)>=3 and 15<=max(w,h)<=110 and a>.55*w*h: S.append((x,y,w,h,'v' if h>w else 'h'))
    used=set(); G=[]
    for i,s in enumerate(S):
        if i in used: continue
        g=[i]; st_=[i]; used.add(i)
        while st_:
            a=S[st_.pop()]
            for j,b in enumerate(S):
                if j in used or b[4]!=a[4]: continue
                if a[4]=='v': gap=max(b[0]-(a[0]+a[2]),a[0]-(b[0]+b[2])); ov=min(a[1]+a[3],b[1]+b[3])-max(a[1],b[1]); L=max(a[3],b[3])
                else: gap=max(b[1]-(a[1]+a[3]),a[1]-(b[1]+b[3])); ov=min(a[0]+a[2],b[0]+b[2])-max(a[0],b[0]); L=max(a[2],b[2])
                if 0<=gap<=9 and ov>.6*L: used.add(j); g.append(j); st_.append(j)
        if len(g)>=4:
            q=[S[k] for k in g]; G.append((min(a[0] for a in q),min(a[1] for a in q),max(a[0]+a[2] for a in q),max(a[1]+a[3] for a in q),q[0][4],len(g)))
    G.sort(); f=None
    try: f=ft(d)
    except KeyError: pass
    out[d]=[]
    for g in G:
        e=dict(px=[int(v) for v in g[:4]],dir='fore-aft' if g[4]=='v' else 'athwart',steps=g[5]+1)
        if f: a=f(g[0],g[1]); b=f(g[2],g[3]); e['ft']=[round(min(a[0],b[0]),1),round(max(a[0],b[0]),1),round(min(a[1],b[1]),1),round(max(a[1],b[1]),1)]
        out[d].append(e)
    print(d,len(G)); [print('   ',e['steps'],e['dir'],e.get('ft') or e['px']) for e in out[d]]
json.dump(out,open('stairs.json','w'))
