"""Label files hold region numbers while I read them off; this pins each to a point on the plan, so re-tracing cannot shuffle them. lab.py <deck>"""
import json,re,sys,numpy as np,cv2
d=sys.argv[1]; R=json.load(open(f'{d}_rooms.json')); lab=np.load(f'{d}_lab.npy'); out=[]; used={}
def pin(i):
    x,y,w,h=R[i]['box']; m=np.pad((lab[y:y+h,x:x+w]==i).astype('u1'),1); t=cv2.distanceTransform(m,cv2.DIST_L2,3); b,a=np.unravel_index(t.argmax(),t.shape); return [int(x+a-1),int(y+b-1)]
for l in open(f'lab/{d}.txt'):
    l=l.split('#')[0].strip()
    if not l: continue
    l=re.sub(r'(r:[\d,]+) (gents|ladies|men|women) (\d+)',r'\1=\2\3',l); p=[q.strip() for q in l.split('|')]; k=p[0]
    for t in p[1].split():
        if t.startswith('r:'):
            v,_,m=t[2:].partition('='); note=m or (p[2] if len(p)>2 else '')
            if v.count(',')==3: out.append(dict(k=k,rect=[int(q) for q in v.split(',')],n=note))
        elif t[0].isdigit():
            ids=[int(q) for q in t.split('+')]; out.append(dict(k=k,pts=[pin(i) for i in ids],n=p[2] if len(p)>2 else '')); [used.setdefault(i,[]).append(k) for i in ids]
rc=[o['rect'] for o in out if 'rect' in o]; miss=[]
for r in R:
    a,b=pin(r['id'])
    if r['id'] not in used and not any(q[0]-6<=a<=q[2]+6 and q[1]-6<=b<=q[3]+6 for q in rc): miss.append((r['id'],a,b,r['a']))
json.dump(out,open(f'lab/{d}.json','w')); print(d,'named',len(out),'twice',{i:k for i,k in used.items() if len(k)>1},'\nunnamed',miss)
