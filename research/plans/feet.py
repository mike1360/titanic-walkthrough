"""Plan pixels -> ship feet. x to starboard, y towards the bow from the bulkhead behind the Grand Staircase. Lift shafts fix A to E; watertight bulkheads carry the scale down to the tank top.
from feet import ft; ft('C')(px,py) -> (x,y)"""
import numpy as np,json,os
H=os.path.dirname(os.path.abspath(__file__)); S=11.53   # px per foot: saloon 114 ft on D Deck, 884 ft over all on C Deck
LIFT=dict(BOAT=4501.5,A=5127.5,B=5147.5,C=6835.,D=6723.5,E=6477.5); LY=(6723.5-(5976+57.5*S))/S
EB=[1194,1833,2573,3243,4040,8268,8339,8846]; FB=[1164,1801,2539,3213,4007,8276,8347,8859]
OF=([1138,1762,3180,3983,4386,5091,5743,6405,7069,7705,8310],[1164,1801,3213,4007,4424,5121,5754,6475,7106,7756,8347]); TF=([3141,3930,4331,5023,5682,6355,7016,7650,8231],[3213,4007,4424,5121,5754,6475,7106,7756,8347]); GF=([1168,1808,3224,4428,5124,6450,7105,7752,8348,8858],[1164,1801,3213,4424,5121,6475,7106,7756,8347,8859])
def _y():
    f={d:(1/S,LY-c/S) for d,c in LIFT.items()}; e=f['E']; a,b=np.polyfit(FB,EB,1); f['F']=(a*e[0],b*e[0]+e[1])
    for d,(p,q) in dict(G=GF,O=OF,T=TF).items(): a,b=np.polyfit(p,q,1); f[d]=(a*f['F'][0],b*f['F'][0]+f['F'][1])
    return f
Y=_y()
def _mid(d):
    lab=np.load(f'{H}/{d}_lab.npy',mmap_mode='r'); hh,W=lab.shape; X=np.arange(0,W,20); s=np.asarray(lab[:,::20])>=0; t=s.argmax(0); b=hh-1-s[::-1].argmax(0); w=b-t; ok=w>.90*np.percentile(w[w<hh-2],97); m=(t+b)/2; k=np.polyfit(X[ok],m[ok],1)
    for _ in range(4): r=np.abs(np.polyval(k,X)-m); o2=ok&(r<np.median(r[ok])*2.5+1); k=np.polyfit(X[o2],m[o2],1)
    return k,int(np.median(w[ok]))
def ft(d,C={}):
    if d not in C:
        k,w=_mid(d); s,o=Y[d]; C[d]=(k,s,o,w)
    k,s,o,_=C[d]; r=k[0]
    def f(px,py): c=np.polyval(k,px); v=py-c; return (v*s, (px+v*r)*s+o)   # the drawing sits very slightly turned
    f.inv=lambda x,y:((y-o)/s-(x/s)*r, np.polyval(k,(y-o)/s)+x/s); return f
if __name__=='__main__':
    for d in 'ABCDEFGOT':
        f=ft(d); k,s,o,w=f.__closure__ and ft.__defaults__[0][d]; print(d,'px/ft',round(1/s,3),'tilt',round(k[0]*1000,2),'breadth ft',round(w*s,1),'y at left/right',[round(float(f(p,600)[1]),1) for p in(0,np.load(d+'_lab.npy',mmap_mode='r').shape[1])])
    print('bulkheads (y, ft):'); 
    for d,b in dict(E=[1194,1833,2573,3243,4040,8339,8846],F=[1164,1801,2539,3213,4007,4424,5121,5754,6475,7106,7756,8347,8859],G=GF[0],O=OF[0],T=TF[0]).items(): print(d,[round(float(ft(d)(p,600)[1]),1) for p in b])
