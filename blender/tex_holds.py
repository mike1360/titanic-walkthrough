"""Hold textures, drawn from scratch: hatch boards, ceiling planks, pine, painted tongue and groove boards. Run in blender/."""
src=open('tex_deck.py').read(); exec(src[:src.index('# planking')]); import math
hx=lambda h:np.array([(int(h[i:i+2],16)/255)**2.2 for i in(1,3,5)])
def grain(h,w,seed,A,B): a=fbm(h,w,2,48,5,seed); b=fbm(h,w,1,7,3,seed+1); c=fbm(h,w,6,90,3,seed+2); t=np.clip(.6*a+.4*b+.3*c-.15,0,1)[...,None]; return hx(A)*(1-t)+hx(B)*t
def wrap(c):
    H,W=c.shape[:2]; r=np.roll(c,(H//2,W//2),(0,1)); e=lambda n:np.clip(np.minimum(np.arange(n),n-1-np.arange(n))/(n*.22),0,1); w=np.minimum(e(H)[:,None],e(W)[None,:])[...,None]; w=w*w*(3-2*w); return c*w+r*(1-w)
# two hatch boards, 3 ft across and one board long, a recess for the ring at each end
N=768; c=np.concatenate([grain(N,N//2,11,'#6f5a41','#b3966c'),grain(N,N//2,21,'#665239','#a98c62')],1); d=fbm(N,N,4,4,5,31); c*=(.72+.5*d)[...,None]; X=np.arange(N)/N; e=np.minimum(X%.5,.5-X%.5)*3; f=np.minimum(X,1-X)*3.8; k=np.clip((e-.012)/.03,0,1)[None,:]*np.clip((f-.015)/.03,0,1)[:,None]; c=c*(.12+.88*k[...,None])
save('ho_hund.jpg',c); Y=np.arange(N)/N
for u in(.25,.75):
    for v in(.12,.88): r=np.hypot((X[None,:]-u)*3/.17,(Y[:,None]-v)*3.8/.13); m=np.clip((1-r)/.25,0,1)[...,None]; c=c*(1-m)+hx('#3b3127')*m
save('ho_hatch.jpg',c)
# ceiling: planks 8 in wide laid fore and aft, 4 by 8 ft
H,Wd=1024,768; P=[]; rs=np.random.default_rng(5)
for i in range(6):
    w=Wd//6; g=grain(H,w,41+3*i,'#6a563e','#ad9069')*(.8+.35*rs.random()); j=int(rs.random()*H); y=np.abs((np.arange(H)-j+H//2)%H-H//2)/H*8; g=g*np.clip((y-.008)/.02,.12,1)[:,None,None]; x=np.minimum(np.arange(w),w-1-np.arange(w))/w*.667; P.append(g*np.clip((x-.004)/.014,.1,1)[None,:,None])
c=np.concatenate(P,1)*(.7+.5*fbm(H,Wd,5,4,5,71))[...,None]; save('ho_ceil.jpg',c)
save('ho_pine.jpg',wrap(grain(768,256,91,'#94774d','#cbad7d')*(.88+.24*fbm(768,256,3,3,4,95))[...,None])); save('ho_pine2.jpg',wrap(grain(768,256,191,'#7f6744','#b2956a')*(.86+.26*fbm(768,256,3,3,4,195))[...,None]))
x=(np.arange(512)/512*12)%1; g=np.minimum(x,1-x); h=np.clip(g/.05,0,1)[None,:]*np.ones((512,1)); c=hx('#d9d4c4')*(.86+.16*fbm(512,512,3,9,4,101))[...,None]*(.45+.55*h[...,None]); save('ho_tg.jpg',c); nrm('ho_tg_n.png',h,3.); print('hold textures done')
