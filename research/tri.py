import cv2,numpy as np,json
J=json.load(open('cams.json')); k0=1.0055
P={'base':((593,1440),(645,1420)),'head':((528,665),(636,660)),'hairtop':((520,590),(633,572)),'face':((497,745),(606,690)),'neck':((575,775),(650,752)),'Lsh':((662,740),(716,700)),'Lel':((708,645),(762,632)),'Lha':((622,528),(776,505)),
'Rsh':((545,800),(598,795)),'Rel':((490,835),(633,872)),'Rha':((492,872),(795,843)),'t0':((460,885),(815,835)),'t1':((620,745),(805,722)),'t2':((607,600),(803,590)),'cup':((603,465),(780,440)),'tip':((598,225),(780,208)),
'chest':((600,850),(668,865)),'belly':((590,955),(713,955)),'hip':((602,1060),(693,1060)),'Lkn':((640,1190),(735,1165)),'Lan':((614,1320),(712,1308)),'Lto':((575,1385),(760,1352)),'Rkn':((550,1190),(648,1185)),'Ran':((640,1300),(558,1285)),'Rto':((640,1345),(530,1335)),'wroot':((690,760),(563,780)),'wtip':((785,705),(413,800))}
def crop(nm,shape,W):
    c=J[nm]; f,cx,cy,ax,ay,az,px,py,pz=c; R,_=cv2.Rodrigues(np.array([ax,ay,az])); C=np.array([px,py,pz]); k=shape[1]/W
    pr=lambda p:(lambda q:(cx+f*q[0]/q[2],cy+f*q[1]/q[2]))(R@(np.array(p,float)-C)); z0=.528+3.54; lo=pr((0,-16.1,z0)); hi=pr((0,-16.1,z0+4.6))
    x=int((lo[0]+hi[0])/2*k); y0=int(min(lo[1],hi[1])*k); y1=int(max(lo[1],hi[1])*k); h=y1-y0; ox=max(0,x-int(h*.55)); oy=max(0,y0-h//6); H=min(shape[0],y1+h//6)-oy
    return R,C,f,cx,cy,k,ox,oy,1500/H
cams=[crop('A',(3183,3888),2121),crop('B',(1067,1385),1385)]; out={}
for n,ab in P.items():
    L=[]
    for (u,v),(R,C,f,cx,cy,k,ox,oy,s) in zip(ab,cams):
        x=(u*k0/s+ox)/k; y=(v*k0/s+oy)/k; d=R.T@np.array([(x-cx)/f,(y-cy)/f,1.]); L.append((C,d/np.linalg.norm(d)))
    A=sum(np.eye(3)-np.outer(d,d) for _,d in L); b=sum((np.eye(3)-np.outer(d,d))@C for C,d in L); p=np.linalg.solve(A,b); g=np.linalg.norm(np.cross(p-L[0][0],L[0][1]))*2; q=p-np.array([0,-16.1,.528+3.54]); out[n]=[round(float(t),3) for t in q]; print(f'{n:8}',np.round(q,2),'gap %.2f'%g)
json.dump(out,open('cherub_pts.json','w'))
