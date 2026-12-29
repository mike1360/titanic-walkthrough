"""Textures for the two machinery rooms on C Deck (furn_aft.py): teak sheathing of the forecastle, and the lay of a wire rope. All drawn here, no photograph is used.
Run from blender/ with the venv's python: $PY tex_aft.py"""
FC=open('tex_fc.py').read(); exec(FC[:FC.index('# ---- painted steel')]); exec(FC[FC.index('# ---- wood helpers'):FC.index('# ---- polished pine')])   # its helpers: noise, colours, save, normal map, wood
# ---- teak deck, 4 x 4 ft (256 pixels to the foot): eight planks 6 in wide running fore and aft, black caulking in the seams, worn and a little oily under the forecastle
R2=np.random.default_rng(77); n=8; bw=W/n; c=np.zeros((W,W,3),'f4'); h=np.zeros((W,W),'f4')
for i in range(n):
    x0,x1=round(i*bw),round((i+1)*bw); q=wood((lin('#A98660')*(1+R2.normal(0,.07)),lin('#7B5B3C')*(1+R2.normal(0,.07))),900+i*11,rings=float(R2.choice([4.,5.5,7.])),pore=.12,wob=1.1,w=W+128,h=x1-x0,long=1.6); k=np.linspace(0,1,128)[None,:,None]; q[:,:128]=q[:,:128]*k+q[:,W:W+128]*(1-k); q=q[:,:W]
    c[:,x0:x1]=np.transpose(q,(1,0,2)); u=xx[0,x0:x1]-x0+.5; e=np.minimum(u,(x1-x0)-u); s=np.clip((e-3.2)/1.6,0,1); h[:,x0:x1]=(np.clip((e-3.)/5.,0,1)*6)[None]; c[:,x0:x1]=c[:,x0:x1]*s[None,:,None]+lin('#17140F')*(1-s)[None,:,None]
a=fbm(W,W,3,3,4,61); b=fbm(W,W,11,5,4,62); c*=(.80+.24*a+.10*b)[...,None]; g=np.clip((fbm(W,W,4,4,4,63)-.62)*3.2,0,1); c*=(1-.30*g)[...,None]
save('aft_teak.jpg',c); nrm('aft_teak_n.png',cv2.GaussianBlur(h,(3,3),0),.45)
# ---- six strands of a wire rope: one lay long (across), once round the rope (up)
S=256; y,x=np.mgrid[:S,:S].astype('f4')/S; t=(y*6-x*6)%1; hh=np.sqrt(np.clip(1-(2*t-1)**2,0,1))*9; f=(y*6*7+x*6*5)%1; hh+=np.sqrt(np.clip(1-(2*f-1)**2,0,1))*1.3
gx=(np.roll(hh,-1,1)-np.roll(hh,1,1))/2; gy=(np.roll(hh,-1,0)-np.roll(hh,1,0))/2; N=np.dstack([-gx*.55,gy*.55,np.ones_like(hh)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite('tex/aft_wire_n.png',((N[...,::-1]*.5+.5)*255).round().astype('u1'))
