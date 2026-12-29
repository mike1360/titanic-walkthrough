"""reads the berth count written in each cabin. figs.py -> <deck>_figs.json and a sheet of everything it was unsure about"""
import cv2,numpy as np,json
ALL=[]
for d in 'A BOAT B C D E F G'.split():
    R=json.load(open(f'{d}_rooms.json')); n=np.load(f'{d}_n.npy'); lab=np.load(f'{d}_lab.npy')
    for r in R:
        x,y,w,h=r['box']
        if r['a']>26000 or r['a']<2200: continue
        m=np.zeros((h+8,w+8),'u1'); cv2.fillPoly(m,[np.array(r['poly'])-[x-4,y-4]],1); m=cv2.erode(m,np.ones((13,13),'u1')); I=(n[y-4:y+h+4,x-4:x+w+4]<150).astype('u1')*m[:min(m.shape[0],n.shape[0]-y+4)]
        k=cv2.morphologyEx(I,cv2.MORPH_CLOSE,np.ones((3,3),'u1')); nc,lb,st,_=cv2.connectedComponentsWithStats(k,connectivity=8); C=[i for i in range(1,nc) if st[i,3]>=24 and st[i,4]>70 and st[i,3]<=54 and st[i,2]<=44]
        small=[i for i in range(1,nc) if st[i,4]>60 and i not in C]
        if len(C) not in(1,2) or len(small)>1: continue
        g=[]
        for i in C: a,b,c,e,_=st[i]; g.append((a,cv2.resize((lb[b:b+e,a:a+c]==i).astype('f4'),(16,24),interpolation=cv2.INTER_AREA),c/e))
        g.sort(key=lambda q:q[0]); ALL.append((d,r['id'],[(q[1],q[2]) for q in g]))
T=[]; seed={('D',253):'3',('D',267):'3',('D',297):'3',('D',318):'3',('D',341):'2',('D',342):'2',('D',343):'2',('D',344):'2',('D',284):'1',('D',290):'1',('D',295):'1',('D',282):'1',('E',245):'4',('E',246):'4',('E',215):'4',('E',238):'4',('E',194):'4'}
L={}
V={}
for d,i,g in ALL:
    if (d,i) in seed and len(g)==1: T.append((g[0][0],g[0][1],seed[(d,i)]))
def dist(a,b): return float(np.abs(cv2.GaussianBlur(a[0],(3,3),0)-cv2.GaussianBlur(b[0],(3,3),0)).mean()+.35*abs(a[1]-b[1]))
import sys,os
if os.path.exists('figseed.json'):
    for q in json.load(open('figseed.json')):
        for d,i,g in ALL:
            if d==q[0] and i==q[1]: [T.append((a[0],a[1],c)) for a,c in zip(g,q[2])] if len(g)==len(q[2]) else None
out={}; sheet=[]
for rnd in range(3):
    new=[]
    for d,i,g in ALL:
        s='';w=0
        for a in g: q=sorted((dist(a,t),t[2]) for t in T); s+=q[0][1]; w=max(w,q[0][0])
        out[(d,i)]=(s,round(w,3))
        if w<.075: new+=[(a[0],a[1],min((dist(a,t),t[2]) for t in T)[1]) for a in g]
    T=(T if rnd else T)+new[:500]
bad=[(k,v) for k,v in out.items() if v[1]>.14]; print(len(ALL),'read',len(out),'unsure',len(bad))
from collections import Counter; print({d:Counter(v[0] for k,v in out.items() if k[0]==d) for d in 'A BOAT B C D E F G'.split()})
json.dump({f'{k[0]}:{k[1]}':v for k,v in out.items()},open('figs.json','w'))
cells=[]
for (d,i),(s,w) in sorted(bad,key=lambda q:-q[1][1])[:140]:
    r=json.load(open(f'{d}_rooms.json'))[i] if (d not in V) else V[d][i]; V.setdefault(d,json.load(open(f'{d}_rooms.json'))); n=np.load(f'{d}_n.npy',mmap_mode='r'); x,y,w_,h=r['box']; c=np.array(n[y:y+h,x:x+w_]); f=70/max(c.shape); c=cv2.resize(c,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); q=np.full((98,92,3),255,'u1'); q[2:2+c.shape[0],2:2+c.shape[1]]=c[:,:,None]; cv2.putText(q,f'{d}{i}:{s}',(1,92),0,.42,(0,0,200),1); cells.append(q)
while len(cells)%20: cells.append(np.full((98,92,3),255,'u1'))
cv2.imwrite('unsure.png',np.vstack([np.hstack(cells[a:a+20]) for a in range(0,len(cells),20)]))
