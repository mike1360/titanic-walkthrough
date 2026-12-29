"""Anything on the plan that has no name yet, or where two named rooms claim the same floor."""
import json,sys,numpy as np,cv2
for d in sys.argv[1:]:
    L=json.load(open(f'lab/{d}.json')); lab=np.load(f'{d}_lab.npy'); R=json.load(open(f'{d}_rooms.json')); H,W=lab.shape; used=set(); rc=[]
    for l in L:
        if 'rect' in l: rc.append((l['rect'],l['k'],l.get('n','')))
        else:
            for p in l['pts']: used.add(int(lab[p[1],p[0]]))
    miss=[]
    for r in R:
        if r['id'] in used or r['a']<2600: continue
        x,y,w,h=r['box']; m=(lab[y:y+h,x:x+w]==r['id']); ins=0
        for q,_,_ in rc: 
            a,b,c,e=max(q[0],x),max(q[1],y),min(q[2],x+w),min(q[3],y+h)
            if c>a and e>b: ins+=m[b-y:e-y,a-x:c-x].sum()
        if ins<.5*r['a']: miss.append((r['id'],x,y,w,h,r['a']))
    clash=[]
    for q,k,n in rc:
        u,c=np.unique(lab[q[1]:q[3],q[0]:q[2]],return_counts=True)
        for i,a in zip(u,c):
            if i in used and a>500: clash.append((k,n,q,int(i),int(a),[l['k'] for l in L if 'pts' in l and any(lab[p[1],p[0]]==i for p in l['pts'])][0]))
    print('==',d,'unnamed',len(miss),miss,'\n  rects',len(rc),'clashes',len(clash)); [print('   ',c) for c in clash]
