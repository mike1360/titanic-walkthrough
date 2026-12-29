"""Dial, floors, dome glass, fabric. Run after textures.py."""
import cv2,numpy as np,math
T='tex/'; rng=np.random.default_rng(3)
def noise(w,h,s): a=cv2.GaussianBlur(rng.normal(size=(h,w)).astype('f4'),(0,0),s); return a/a.std()
# dial: Roman numerals, drawn from the photo's layout
S=1024; d=np.full((S,S,3),(205,226,236),'u1'); c=S//2
for r,w in((490,8),(400,4),(300,4)): cv2.circle(d,(c,c),r,(30,34,40),w,cv2.LINE_AA)
for i in range(60):
    a=i*math.pi/30; r1=470 if i%5 else 445; cv2.line(d,(int(c+488*math.sin(a)),int(c-488*math.cos(a))),(int(c+r1*math.sin(a)),int(c-r1*math.cos(a))),(30,34,40),3 if i%5 else 8,cv2.LINE_AA)
def numeral(s):
    W=dict(I=26,V=62,X=62); g=6; w=sum(W[k]+g for k in s)-g; im=np.zeros((120,w+8),'u1'); x=4
    for k in s:
        L=lambda p,q,t:cv2.line(im,(int(x+p[0]),int(p[1])),(int(x+q[0]),int(q[1])),255,t,cv2.LINE_AA); e=W[k]
        if k=='I': L((13,8),(13,112),11); L((3,8),(23,8),4); L((3,112),(23,112),4)
        if k=='V': L((10,8),(31,112),12); L((52,8),(31,112),4); L((0,8),(20,8),4); L((42,8),(62,8),4)
        if k=='X': L((10,8),(52,112),12); L((52,8),(10,112),4); L((0,8),(20,8),4); L((42,8),(62,8),4); L((0,112),(20,112),4); L((42,112),(62,112),4)
        x+=e+g
    return im
for i,s in enumerate(['XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI']):
    m=numeral(s); a=i*30; R=cv2.getRotationMatrix2D((m.shape[1]/2,60),-a,.78); R[:,2]+=[c+350*math.sin(math.radians(a))-m.shape[1]/2,c-350*math.cos(math.radians(a))-60]
    k=cv2.warpAffine(m,R,(S,S))[...,None]/255.; d=(d*(1-k)+np.array([24,26,30])*k).astype('u1')
cv2.imwrite(T+'dial.jpg',d,[1,93])
# floors: 56x33 ft, 64 px/ft
P=64; W,H=56*P,33*P; X=lambda x:int((x+28)*P); Y=lambda y:int(-y*P)
def star(im,x,y,s=1.15):
    dk=(92,104,112); q=s/2; T_=lambda p:cv2.fillPoly(im,[np.array([[int((x+a+28)*P*8),int((-y+b)*P*8)] for a,b in p],'i4')],dk,cv2.LINE_AA,3)
    for k in range(4):   # four pairs of split squares round a centre diamond, as in the 1911 photos
        ca,sa=[(1,0),(0,1),(-1,0),(0,-1)][k]; r=lambda p:[(a*ca-b*sa,a*sa+b*ca) for a,b in p]
        T_(r([(q,0),(2*q,-q),(2*q,0)])); T_(r([(q,0),(2*q,q),(q,q)])); T_(r([(0,-q*.95),(q*.95,0),(q*.3,-q*.3)]))
def floor(name,border,stars,keep):
    im=np.zeros((H,W,3),'f4'); im[:]=(150,171,184); im*= (1+.018*noise(W,H,40)+.012*noise(W,H,3))[...,None]; im=im.clip(0,255).astype('u1')
    g=P*2
    for x in range(0,W,g): cv2.line(im,(x,0),(x,H),(160,180,191),1)
    for y in range(0,H,g): cv2.line(im,(0,y),(W,y),(160,180,191),1)
    for b in border: cv2.polylines(im,[np.array([[X(x),Y(y)] for x,y in b],'i4')],False,(86,97,104),13,cv2.LINE_AA)
    for x,y in stars:
        if keep(x,y): star(im,x,y)
    cv2.imwrite(T+name,im,[1,92])
st=[(x*3.1,-17.35-2.35*j) for j in range(-6,7) for x in range(-8,9) if (x+j)%2==0]
fr=[(x,-17.6+1.75*(x/8.75)**2) for x in np.linspace(-9,9,31)]
outer=[(-27.2,-.8),(-27.2,-32.2),(27.2,-32.2),(27.2,-.8)]
floor('floorA.jpg',[[(-11.4,-.8),(-11.4,-14.6),(-10.4,-15.0)]+fr+[(10.4,-15.0),(11.4,-14.6),(11.4,-.8)],outer],st,lambda x,y:abs(x)<26 and -31<y<-1.8 and (abs(x)>13 or y<-18.6+1.0*(abs(x)/6.2)**2))
ed=[(-11.2,-.8),(-11.2,-21.9)]+[(x,-21.9-4.9*math.sqrt(max(0,1-(x/9.3)**2))) for x in np.linspace(-9.3,9.3,41)]+[(11.2,-21.9),(11.2,-.8)]
floor('floorB.jpg',[ed,outer],st,lambda x,y:abs(x)<26 and -31<y<-1.8 and (abs(x)>12.8 or y<-28))
# dome glass: ellipse filling the square; ribs, ovals, notched panels, drops (Rau, Boat Deck view)
S=2048; im=np.full((S,S,3),(236,246,250),'f4'); im*=(1+.012*noise(S,S,30))[...,None]; im=im.clip(0,255).astype('u1'); c=S/2; ink=(52,58,62)
pt=lambda r,a:(int((c+r*c*math.cos(a))*8),int((c+r*c*math.sin(a))*8))
def pl(q,t=6): cv2.polylines(im,[np.array(q,'i4')],False,ink,t,cv2.LINE_AA,3)
N=16; h=math.pi/N
for i in range(N):
    a=i*2*h; pl([pt(r,a) for r in(.16,1)],9)
    m=a+h; loc=lambda u,v:pt(v,m+u*h)     # u -1..1 across the bay, v radius
    if i%2==0:
        pl([loc(.52*math.cos(t),.60+.13*math.sin(t)) for t in np.linspace(0,2*np.pi,40)]); pl([loc(0,.73),loc(0,.84)]); pl([loc(0,.47),loc(0,.16)],5)
    else:
        pl([loc(u,v) for u,v in((-.3,.74),(.3,.74),(.3,.70),(.55,.70),(.55,.50),(.3,.50),(.3,.46),(-.3,.46),(-.3,.50),(-.55,.50),(-.55,.70),(-.3,.70),(-.3,.74))]); pl([loc(0,.74),loc(0,.84)]); pl([loc(0,.46),loc(0,.16)],5)
    pl([loc(u,v) for u,v in((-1,.93),(-.6,.93),(-.6,.88),(-.35,.88),(-.35,.84),(.35,.84),(.35,.88),(.6,.88),(.6,.93),(1,.93))])
    pl([(lambda p:(p[0],p[1]))(pt(.93+.035*math.sin(t),a+.035*math.cos(t))) for t in np.linspace(0,2*np.pi,24)])
    for k in range(4):
        for s in(-1,1): pl([loc(-1+0*s,.80-.035*k),loc(-1+s*.10,.83-.035*k)],5)
for r in(.16,.30,.985): pl([pt(r,t) for t in np.linspace(0,2*np.pi,160)],8)
cv2.imwrite(T+'dome.jpg',im,[1,93])
w=np.full((256,256,3),(98,158,205),'f4'); yy,xx=np.mgrid[:256,:256]; k=((xx//16+yy//16)%2); v=.62+.38*np.where(k,np.abs(np.sin(xx*np.pi/16)),np.abs(np.sin(yy*np.pi/16))); cv2.imwrite(T+'wicker.jpg',(w*v[...,None]).clip(0,255).astype('u1'))
cv2.imwrite(T+'_prev2.jpg',np.hstack([cv2.resize(cv2.imread(T+f),(int(700*r),700),interpolation=cv2.INTER_AREA) for f,r in(('dial.jpg',1),('dome.jpg',1),('floorA.jpg',56/33))]))
