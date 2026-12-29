"""lights_raw.json -> each light's deck, the sheer that fits them all -> side_lights.json, sheer.json"""
import json,numpy as np
L=json.load(open('lights_raw.json')); LV=dict(B=41.5,C=32.5,D=22.,E=13.,F=4.5,G=-3.5)   # deck levels above the sea, ours (sea 60 ft below the Boat Deck)
X=np.array([[q[0],q[1]] for q in L]); s0=lambda y:np.interp(y,[-578,-400,-250,-150,0,60,110,170,210,250,312],[2.7,.6,-.6,-1.2,-.4,.6,1.6,3.4,5.0,6.8,9.0])
def deck(y,h,s):
    c=[(abs(h-LV[k]-5.5-s),k) for k in LV]; return min(c)
co=None
for it in range(6):
    S=s0 if co is None else (lambda y:np.polyval(co,y/300.))
    A=[(q,)+deck(q[0],q[1],float(S(q[0]))) for q in L if q[4]!='port']; G=[(q,e,k) for q,e,k in A if e<1.6-.12*it and k in 'CDEF' and not(k=='D' and -180<q[0]<-60)]
    y=np.array([q[0] for q,_,_ in G]); s=np.array([q[1]-LV[k]-5.5 for q,_,k in G]); co=np.polyfit(y/300.,s,4)
r=s-np.polyval(co,y/300.); print('fit',len(G),'rms ft',round(float(np.sqrt((r**2).mean())),3),{k:round(float(np.mean([a for a,(q,_,kk) in zip(r,G) if kk==k])),2) for k in 'CDEF'})
print('sheer',{int(v):round(float(np.polyval(co,v/300.)),1) for v in(-578,-500,-400,-300,-200,-150,-100,0,100,150,200,250,300,312)})
R={k:[] for k in LV}; bad=[]
for q in L:
    s=float(np.polyval(co,q[0]/300.)); e,k=deck(q[0],q[1],s)
    dz=q[1]-LV[k]-s
    if q[4]=='port': R.setdefault('port',[]).append((q[0],k,round(dz,1),round(q[2]/3.928,1),round(q[3]/3.928,1))); continue
    if e>1.9: bad.append((q[0],q[1],k,round(e,1))); continue
    R[k].append((q[0],round(dz,2),q[4]))
for k in R: R[k].sort()
json.dump(R,open('side_lights.json','w')); json.dump([float(c) for c in co],open('sheer.json','w'))
print({k:len(v) for k,v in R.items()},'left over',len(bad));
