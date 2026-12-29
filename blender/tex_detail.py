"""Fine surface detail, tileable, generated: red/green = slope, blue = height (drives sheen and tone). 1024 px each."""
import numpy as np,cv2
rng=np.random.default_rng(31); N=1024; O='../web/public/tex/'
def tn(sx,sy):
    f=np.fft.rfft2(rng.normal(size=(N,N))); fy=np.fft.fftfreq(N)[:,None]; fx=np.fft.rfftfreq(N)[None]; f*=np.exp(-2*np.pi**2*((fx*sx)**2+(fy*sy)**2)); a=np.fft.irfft2(f,(N,N)); return a/a.std()
def lines(n,l0,l1,ang,w=1,amp=1.):   # wrapped scratches
    a=np.zeros((N*3,N*3),'f4')
    for _ in range(n):
        x,y=rng.uniform(0,N,2); t=np.radians(rng.normal(*ang)); l=rng.uniform(l0,l1); v=float(rng.uniform(.2,1)*amp); dx,dy=np.cos(t)*l,np.sin(t)*l
        for i in(0,1,2):
            for j in(0,1,2): cv2.line(a,(int((x+i*N)*8),int((y+j*N)*8)),(int((x+dx+i*N)*8),int((y+dy+j*N)*8)),v,w,cv2.LINE_AA,3)
    return a[N:2*N,N:2*N]
def save(n,h,k,tone=None):
    h=h.astype('f4'); p=np.pad(h,2,mode='wrap'); gx=(cv2.Sobel(p,cv2.CV_32F,1,0,ksize=3)/8)[2:-2,2:-2]*k; gy=(cv2.Sobel(p,cv2.CV_32F,0,1,ksize=3)/8)[2:-2,2:-2]*k
    q=.16*k/.5/max(gx.std(),gy.std()); gx*=q; gy*=q
    t=h if tone is None else tone; t=(t-t.mean())/(t.std()*5)+.5
    im=np.dstack([np.clip(t,0,1),np.clip(gy*.5+.5,0,1),np.clip(gx*.5+.5,0,1)]); cv2.imwrite(O+f'x_{n}.jpg',(im*255+.5).astype('u1'),[1,93]); print(n,'slope',round(float(np.abs(gx).mean()),3))
# brushed enamel: bristle streaks, sags, orange peel, a few nibs of dust
nib=(tn(1.6,1.6)>4.0).astype('f4'); nib=cv2.GaussianBlur(nib,(0,0),1.6)*3
save('paint',.55*tn(1.1,60)+.35*tn(2.2,120)+.45*tn(5,7)+.8*tn(26,34)+nib,.5,tn(3,90)*.5+tn(40,60)+tn(9,12)*.4)
# worn metal: hairline scratches, fingerprints and cloudy polish
s=lines(1500,40,420,(8,25),1,.7)+lines(260,60,300,(80,60),1,1.); save('metal',-s*1.4+.35*tn(.8,14)+.3*tn(12,12),.55,tn(30,24)+.5*tn(8,8)+s*1.2)
# timber: open pores along the grain, raised figure
p=np.clip(tn(26,.8)-1.0,0,3); save('wood',-p*1.3+.5*tn(120,1.6)+.5*tn(160,6)+.4*tn(60,26),.5,tn(150,3)*.7+tn(200,22)-p*.8)
# woven cloth, 64 threads across, uneven
y,x=np.mgrid[:N,:N]; T=16; u=x+1.2*tn(30,8); v=y+1.2*tn(8,30); a=np.sin(np.pi*u/T)**2; b=np.sin(np.pi*v/T)**2; ov=((x//T+y//T)%2)>0; w=np.where(ov,a*(.55+.45*b),b*(.55+.45*a)); save('cloth',w*3.2+.35*tn(1,1)+.5*tn(20,20),.7,w*1.2+tn(40,40)*.7+tn(3,3)*.3)
# glaze, stone and cast iron
save('stone',.5*tn(7,7)+.9*tn(34,34)-np.clip(tn(1.3,1.3)-2.6,0,2)*2.2,.42,tn(24,24)+tn(70,60)*.8+tn(4,4)*.25)
save('iron',.8*tn(1.6,1.6)+.9*tn(4,4)+1.*tn(14,14)-np.clip(tn(5,5)-1.8,0,2)*1.6,.7,tn(10,10)+tn(40,30)+tn(2,2)*.4)
