"""Squash racquet court textures, drawn from scratch: Litosilo floor, grey wall paint, ash wood. Run in blender/."""
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
N=1024; q=np.random.default_rng(71); hx=lambda h:np.array([(int(h[i:i+2],16)/255)**2.2 for i in(1,3,5)])
def wblur(a,kx,ky,s=0.): p=max(kx,ky)*2; b=np.pad(a,p,mode='wrap'); return cv2.GaussianBlur(b.astype('f4'),(kx|1,ky|1),s)[p:-p,p:-p]
def rot(a,deg):   # turned, still without a seam: a shear by whole tiles
    k=deg; yy,xx=np.mgrid[:N,:N]; return a[(yy+k*xx)%N,(xx-k*yy)%N]
# Litosilo: magnesite cement with sawdust, trowelled on in one skin. One repeat = 8 ft
a=fbm(N,N,3,3,6,61); b=fbm(N,N,44,44,4,62); s=q.random((N,N)).astype('f4'); t1=wblur(s,121,3); t2=rot(wblur(s[::-1],91,3),1); t1=(t1-t1.mean())/t1.std(); t2=(t2-t2.mean())/t2.std(); w=np.clip(fbm(N,N,5,5,3,63)*2-.5,0,1); tr=t1*w+t2*(1-w)
f=np.zeros((3*N,3*N),'f4')   # flecks of sawdust
for i in range(15000):
    x,y=q.random(2)*N+N; g=q.random()*np.pi; l=q.uniform(1.2,4.2); v=q.choice((-1.,1.),p=(.42,.58))*q.uniform(.3,1.); cv2.line(f,(int((x-l*np.cos(g))*8),int((y-l*np.sin(g))*8)),(int((x+l*np.cos(g))*8),int((y+l*np.sin(g))*8)),v,1,cv2.LINE_AA,3)
f=sum(f[i*N:(i+1)*N,j*N:(j+1)*N] for i in range(3) for j in range(3)); m=np.clip(.50+.62*(a-.5)+.34*(b-.5)+.045*tr,0,1)[...,None]; c=hx('#653a2b')*(1-m)+hx('#875440')*m; c=c*(1+.30*f)[...,None]
save('sq_lito.jpg',c); nrm('sq_lito_n.png',wblur(f*.8+b*1.1+tr*.10,3,3,.8),1.1); print('lito',c.reshape(-1,3).mean(0).round(3))
# grey paint on the walls, laid off with the brush upright. One repeat = 8 ft
a=fbm(N,N,2,2,4,64); st=wblur(q.random((N,N)).astype('f4'),3,161); st=(st-st.mean())/st.std(); o=fbm(N,N,150,150,2,65)
c=hx('#cfcfc9')*(1+.030*(a-.5)+.007*st)[...,None]; save('sq_wall.jpg',c); nrm('sq_wall_n.png',wblur(o*.5+st*.10,3,3,.7),.8); print('wall',c.reshape(-1,3).mean(0).round(3))
# ash, bent and varnished: grain runs along v, one repeat = 1 ft
M_=512; x=np.arange(M_)/M_; k=fbm(M_,M_,1,26,4,66); h=fbm(M_,M_,3,120,2,67); g=np.clip(.55*k+.45*h,0,1)[...,None]; save('sq_ash.jpg',hx('#d8b988')*(1-g)+hx('#a87a45')*g)
