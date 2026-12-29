"""White plaster and carved ornament of the reception room columns, and the fronds of the kentia palms. Traced by eye and rule from William Rau's photograph of Olympic's reception room, 1911 (near column on the left).
Run from this folder: tex_fix_relief.py [scale] [strap] [egg] [palm]"""
import sys
exec(open('tex_fix.py').read())
only=sys.argv[1:]; do=lambda n:not only or n in only
WHITE=np.array((.835,.805,.725))
def plaster(name,h,k,ao=1.,s=7.,scale=1.):   # white paint over a relief: height in pixels. a soft shade gathers in the hollows, nothing darker: she was new
    occ=np.clip((cv2.GaussianBlur(h,(0,0),s)-h)/(s*.9),0,1); occ2=np.clip((cv2.GaussianBlur(h,(0,0),s*3)-h)/(s*2.6),0,1); save(name+'.jpg',WHITE*(1-ao*(.34*occ+.20*occ2))[...,None]); nrm(name+'_n.png',cv2.GaussianBlur(h,(0,0),1.1)*scale,k)
dist=lambda m:cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5)
def dome(m,r): d=np.minimum(dist(m)/r,1); return np.sqrt(np.clip(1-(1-d)**2,0,1))*r   # rounded over at the edge, r pixels wide
if do('scale'):   # five by five upright scales with pointed arches, each row half a step on. .50 by 1.41 ft
    W,H=512,1444; h=np.zeros((H,W),'f4'); n,m=5,5; cw=W/n; ch=H/m
    for j in range(m):
        layer=np.zeros((H,W),'f4'); y0=j*ch+ch*.05
        for i in range(-1,n+1):
            cx=(i+.5+(.5 if j%2 else 0))*cw; w=cw*.485; Y=np.linspace(0,1,24); top=[(cx+s*w*math.sin(min(1,q)*pi/2)**.80,y0+ch*.34*(q**1.35)) for s in(-1,1) for q in(Y if s>0 else Y[::-1])]
            p=[(cx-w,H+4)]+top+[(cx+w,H+4)]; k=np.zeros((H,W),'u1'); fill(k,p); d=dist(k); layer=np.maximum(layer,(np.minimum(d,9)/9)**.6*7*(k>127)+np.clip(3-np.abs(d-16)/2,0,3)*(k>127)*.5)
            c_=np.zeros((H,W),'u1'); line(c_,[(cx,y0+ch*.36),(cx,y0+ch*1.10)],3); layer-=(c_/255.)*1.6*(k>127)
        yy=np.arange(H)[:,None]; tilt=np.clip((yy-y0)/ch,0,1.4)*7; cov=layer>0; h=np.where(cov,layer+9-tilt*.9,h)
    plaster('tf_rscale',h,.42,s=6)
if do('strap'):   # panel of a column pedestal: bar with bevelled ends, round studs, curling straps. .65 by 1.83 ft, 500 pixels to the foot
    W,H=512,1441; q=512/.65; h=np.zeros((H,W),'f4'); cx=W/2; M=np.zeros((H,W),'u1'); S_=lambda P,a,b:taper(M,[(cx+x*q,y*q) for x,y in crom2(P,10)],a*q,b*q)
    for fy in(False,True):
        Z=(lambda y:H/q-y) if fy else (lambda y:y)
        S_([(-.125,Z(.135)),(-.07,Z(.075)),(0,Z(.055)),(.07,Z(.075)),(.125,Z(.135))],.016,.016); S_([(-.10,Z(.125)),(0,Z(.085)),(.10,Z(.125))],.030,.030)
        for s in(-1,1):
            S_([(s*.285,Z(.135)),(s*.292,Z(.21)),(s*.255,Z(.285)),(s*.185,Z(.295))],.012,.040); S_([(s*.185,Z(.295)),(s*.165,Z(.36)),(s*.175,Z(.44)),(s*.235,Z(.475))],.030,.020); S_([(s*.235,Z(.475)),(s*.30,Z(.52)),(s*.30,Z(.60)),(s*.25,Z(.645)),(s*.205,Z(.66))],.046,.018); S_([(s*.205,Z(.66)),(s*.19,Z(.73)),(s*.205,Z(.80)),(s*.25,Z(.835))],.026,.020)
            S_([(s*.25,Z(.835)),(s*.298,Z(.885)),(s*.300,H/q/2)],.030,.046)
    h=np.maximum(h,dome(M,.016*q)*.9)
    for y in(.175,H/q-.175): d=np.zeros((H,W),'u1'); disc(d,cx,y*q,.030*q); h=np.maximum(h,dome(d,.030*q)*.62)
    for y in(.565,H/q/2,H/q-.565):
        for s in(-1,1): d=np.zeros((H,W),'u1'); disc(d,cx+s*.205*q,y*q,.030*q); h=np.maximum(h,dome(d,.030*q)*.62)
    b=np.zeros((H,W),'u1'); fill(b,[(cx-.105*q,.262*q),(cx+.105*q,.262*q),(cx+.105*q,H-.262*q),(cx-.105*q,H-.262*q)]); h=np.maximum(h,np.minimum(dist(b),.105*q)*.20+np.clip(dist(b),0,4)*1.2)
    plaster('tf_rstrap',h,.40,s=8)
if do('egg'):   # egg and dart, one of each to the tile. .186 by .075 ft
    W,H=372,150; h=np.zeros((H,W),'f4')
    for ox in(-W,0,W):
        e=np.zeros((H,W),'u1'); cv2.ellipse(e,(int((W/2+ox)*16),int(H*.30*16)),(int(W*.36*16),int(H*.66*16)),0,0,360,255,-1,AA,4); i=np.zeros((H,W),'u1'); cv2.ellipse(i,(int((W/2+ox)*16),int(H*.26*16)),(int(W*.245*16),int(H*.56*16)),0,0,360,255,-1,AA,4); h=np.maximum(h,np.where(i>127,dome(i,46)*.62,np.where(e>127,np.clip(dist(e),0,8)*2.2,0)))
        t=np.zeros((H,W),'u1'); fill(t,[(ox-13,6),(ox+13,6),(ox+5,H*.80),(ox,H*.96),(ox-5,H*.80)]); h=np.maximum(h,dome(t,12))
    plaster('tf_regg',h,.35,s=6)
if do('palm'):   # half a frond of a kentia palm: long narrow leaflets that leave the midrib at a slant. u runs from the stalk to the tip, v from the midrib outwards
    W,H=1024,640; r_=np.random.default_rng(4); a=np.zeros((H,W),'u1'); c=np.zeros((H,W,3),'f4')+hx('#465F33'); n=21
    for i in range(n):
        t=(i+.35)/n; u0=t*.90*W; env=(.62+.38*min(1,t/.30))*(1-.62*max(0,(t-.45)/.55)**1.5); L=H*.985*env*r_.uniform(.94,1.); sl=.17*W*(1-.35*t)*r_.uniform(.92,1.08); w=H*.0290*(1-.25*t); q=np.linspace(0,1,26); C=np.c_[u0+sl*q**.82,L*q]; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[-T[:,1],T[:,0]]; wd=(w*np.clip(np.minimum(.45+q*5,1)*(1-q**3.2),.03,1))[:,None]
        p=[tuple(z) for z in np.r_[C+N*wd,(C-N*wd)[::-1]]]; m=np.zeros((H,W),'u1'); fill(m,p); a=np.maximum(a,m); tone=hx(('#465F33','#3C5530','#52693A','#415B35')[i%4])*r_.uniform(.88,1.12); half=np.zeros((H,W),'u1'); fill(half,[tuple(z) for z in np.r_[C+N*wd,C[::-1]]]); c=np.where((m>90)[...,None],tone,c); c=np.where((half>90)[...,None],tone*1.16,c); k=np.zeros((H,W),'u1'); line(k,[tuple(z) for z in C[:-4]],2); c=c*(1-(k/255.*.5)[...,None])+hx('#8A9A5C')*(k/255.*.5)[...,None]
    a[:7]=np.maximum(a[:7],np.where(np.arange(W)<W*.93,255,0).astype('u1')); im=(np.clip(c,0,1)**(1/2.2)*255+.5).astype('u1')[:,:,::-1]; cv2.imwrite('tex/tf_kentia.png',np.dstack([im,a]))
