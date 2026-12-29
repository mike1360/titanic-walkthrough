"""Side of the inlaid Damascus tables in the cooling room, after the photograph of Titanic's own room (print of 3000 px, table left of the folding chair).
One face is .4745 ft wide and 1.80 ft high: dark corner strip with one wavy pale line, above a panel of fine mosaic, under it a pale frame with a knot of two straps over the pointed opening.
The straps, the wavy line and the widths can be read in the photograph; the stones of the fine mosaic are a guess (their size, .044 ft, can be read)."""
import cv2,numpy as np
W,H,K,S=.4745,1.80,1024,2; T=__file__.rsplit('/',1)[0]+'/tex/' if '/' in __file__ else 'tex/'
w,h=round(W*K*S),round(H*K*S); rng=np.random.default_rng(7)
def cr(P,n=24):
    P=np.array(P,float); Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); t=np.linspace(0,1,n,endpoint=False)[:,None]
    return np.vstack([.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(-a+3*b-3*c+d)*t**3) for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:])]+[P[-1:]])
px=lambda q:np.round(np.c_[np.asarray(q,float)[:,0],H-np.asarray(q,float)[:,1]]*K*S*16).astype('i4')
def fill(a,q,v): cv2.fillPoly(a,[px(q)],v,cv2.LINE_AA,4)
def line(a,q,t,v): cv2.polylines(a,[px(q)],False,v,max(1,round(t*K*S)),cv2.LINE_AA,4)
box=lambda x0,x1,z0,z1:[(x0,z0),(x1,z0),(x1,z1),(x0,z1)]
WOOD,MID,BONE,PEARL,GR=(58,33,20),(132,92,58),(205,190,152),(230,225,208),(166,136,96)
a=np.zeros((h,w,3),'u1'); a[:]=WOOD; L,R=.065,W-.065; M=W/2
line(a,[(.019+(.0055 if i%2 else -.0055),i*.0375) for i in range(50)],.0115,PEARL)                       # wavy line at one side only: one to each corner of the table
fill(a,box(L,R,1.462,1.795),BONE); fill(a,box(L+.016,R-.016,1.478,1.779),GR)                            # upper panel
p=.0215
for j in range(int(.301/p)+1):
    for i in range(int((R-L-.032)/p)+1):
        x,z=L+.016+(i+.5)*p,1.478+(j+.5)*p*1.0; k=(i+j)%2; c=PEARL if (i//2+j//2)%2==0 else BONE
        if x+p/2<R-.014 and z+p/2<1.782: fill(a,[(x-p/2,z),(x,z-p/2),(x+p/2,z),(x,z+p/2)] if k else [(x-p/2,z-p/2),(x+p/2,z-p/2),(x,z+p*.42)],c if k else (WOOD if (i+2*j)%6==0 else MID))
fill(a,box(L,R,0,1.448),BONE); fill(a,box(L+.030,R-.030,0,1.420),WOOD); fill(a,box(L+.037,R-.037,0,1.413),MID)   # frame down to the floor
st=[(-.107,1.262),(-.110,1.318),(-.104,1.375),(-.066,1.393),(0,1.332),(.060,1.288),(.096,1.238),(.066,1.196),(0,1.160),(-.056,1.128),(-.098,1.075),(-.106,1.0)]
A,B=[cr([(M+s*x,z) for x,z in st]) for s in(1,-1)]; n=len(A)
for q,r in((A,range(0,n)),(B,range(0,n))): line(a,q,.037,WOOD); line(a,q,.027,PEARL)
i0,i1=int(n*.31),int(n*.42); line(a,A[i0:i1],.037,WOOD); line(a,A[i0-6:i1+6],.027,PEARL)                      # over and under at the two crossings
[fill(a,[(M+s*.046+.012*np.cos(t),1.250+.016*np.sin(t)) for t in np.linspace(0,6.283,20)],WOOD) for s in(-1,1)]
g=cv2.GaussianBlur(rng.normal(0,1,(h//S,w//S)).astype('f4'),(0,0),sigmaX=1.4,sigmaY=22); g/=g.std(); f=cv2.GaussianBlur(rng.normal(0,1,(h//S,w//S)).astype('f4'),(0,0),9); f/=f.std()
b=cv2.resize(a,(w//S,h//S),interpolation=cv2.INTER_AREA).astype('f4'); b*=(1+.05*g+.03*f)[...,None]
cv2.imwrite(T+'tb_tside.jpg',cv2.cvtColor(np.clip(b,0,255).astype('u1'),cv2.COLOR_RGB2BGR),[1,93]); print('tb_tside',b.shape)
