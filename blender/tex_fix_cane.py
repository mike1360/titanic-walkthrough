"""Woven cane for the first class chairs and tables: close weave, open net, linked band, wrapped rails and the plaited top rail. tf_cane_* natural straw, tf_canw_* stained white.
Weave and bands drawn after the chairs in Rau's 1911 photograph of Olympic's reception room; the net and links are cut out of the picture (alpha)."""
exec(open('tex_fix.py').read())
STRAW=hx('#D2B68C'); WHITE=hx('#E9E6DB'); BAND=hx('#C9C3B2')
r_=np.random.default_rng(4)
def out(n,shade,h,k,alpha=None,tone=None):   # both colours of one weave
    nrm(f'tf_cane_{n}_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.7),k)
    for p,c in(('cane',STRAW),('canw',WHITE if n!='link' and n!='net' else (WHITE+BAND)/2)):
        t=shade if tone is None else shade*(1+(tone-1)*(1. if p=='cane' else .35)); I=np.clip(c*t[...,None]*(np.array((1.,1.,1.)) if p=='canw' else (1+(np.array((.03,0,-.10)))*(1-np.clip(t,0,1))[...,None]*2.2)),0,1)**(1/2.2)
        if alpha is None: cv2.imwrite(f'tex/tf_{p}_{n}.jpg',np.uint8(I[...,::-1]*255),[1,92])
        else: cv2.imwrite(f'tex/tf_{p}_{n}.png',np.dstack([np.uint8(I[...,::-1]*255),np.uint8(np.clip(alpha,0,1)*255)]))
# close weave, half a foot square: 12 round upright stakes that stand out as ribs, 38 strands woven in front of one and behind the next (measured on the chair backs in Rau's photograph: ribs half an inch apart)
W=1024; NS,NR=12,38; X=(np.arange(W)+.5)/W*NS; Y0=(np.arange(W)+.5)/W*NR; X,Y=np.meshgrid(X,Y0); Y=Y+.10*np.sin(2*pi*X/NS*3+1)+.07*np.sin(2*pi*X/NS*5+np.sin(2*pi*Y/NR*2)*2)
r=np.floor(Y); v=(Y-r-.5)*2; ri=(r%NR).astype(int); over=np.cos(pi*(X-.5+r)); st=X-np.floor(X)-.5+.03*np.sin(2*pi*Y/NR*3+np.floor(X)*2.1)
rib=.5+.5*np.cos(2*pi*(X-.5)); hw=np.sqrt(np.clip(1-(v/.97)**2,0,1))*10+20*over; hs=np.where(abs(st)<.20,np.sqrt(np.clip(1-(st/.20)**2,0,1))*15,-30); top=hw>=hs; h=np.maximum(hw,hs)+26*rib
tw=r_.normal(0,.045,NR)[ri]+.10*(fbm(W,W,NR,3,2,61)-.5); ts=r_.normal(0,.05,NS)[np.floor(X).astype(int)%NS]; fw=fbm(W,W,300,8,2,62)-.5; fs=fbm(W,W,8,300,2,63)-.5
ao=np.clip((h-26*rib+22)/48,0,1)**.75; sh=np.where(top,(1+tw+.16*fw),(.94+ts+.14*fs))*(.46+.60*ao)*(.66+.44*rib)*np.where(top,.80+.24*np.sqrt(np.clip(1-v*v,0,1)),1.); out('weave',sh,h,.55,tone=np.where(top,1+tw*.8,1.))
# open net, .376 ft square: eight diamonds, strands of 3 mm crossing one over, one under
W=512; q=np.arange(W)+.5; X,Y=np.meshgrid(q,q); s=W/8; Xw=X+1.6*np.sin(2*pi*Y/W*2); a=(Xw+Y)/s; b=(Xw-Y)/s; da=(a-np.floor(a)-.5)*s/math.sqrt(2); db=(b-np.floor(b)-.5)*s/math.sqrt(2); ia,ib=np.floor(a).astype(int),np.floor(b).astype(int); w=.31*s/math.sqrt(2)/2*1.02
za=np.cos(pi*(b+ia)); zb=np.cos(pi*(a+ib)+pi); ha=np.where(abs(da)<w,np.sqrt(np.clip(1-(da/w)**2,0,1))*7+4.5*za,-99); hb=np.where(abs(db)<w,np.sqrt(np.clip(1-(db/w)**2,0,1))*7+4.5*zb,-99); h=np.maximum(ha,hb); d=np.minimum(abs(da),abs(db)); al=np.clip((w-d)/1.1+.5,0,1); n1=fbm(W,W,60,60,2,64)-.5; round_=np.where(ha>hb,1-(da/w)**2,1-(db/w)**2); tn=np.where(ha>hb,r_.normal(0,.05,8)[ia%8],r_.normal(0,.05,8)[ib%8])
sh=(1+tn+.12*n1)*(.52+.48*np.sqrt(np.clip(round_,0,1)))*(1-.28*np.clip((-np.where(ha>hb,za,zb))*.5,0,1)); out('net',sh,np.where(h<-50,-6,h),.8,al)
# linked band, .30 ft high and .47 ft long: strands cross above and below and pair off into upright links between
W,H=1024,654; s=W/10; X,Y=np.meshgrid(np.arange(W)+.5,(np.arange(H)+.5)/H); t=abs(Y-.5)*2; f=np.where(t<.30,-.21*np.cos(pi*t/.30/2),(t-.30)/.70*1.55)*s; df=np.gradient(f,axis=0); cs=1/np.sqrt(1+df**2); w=.135*s; H_=[]; D_=[]; T_=[]
for sg in(1,-1):
    p=(X-sg*f)/s; i=np.floor(p); d=(p-i-.5)*s*cs; H_.append(np.where(abs(d)<w,np.sqrt(np.clip(1-(d/w)**2,0,1))*9+sg*4*np.sin(pi*(Y*7)),-99)); D_.append(abs(d)); T_.append((1-(d/w)**2,r_.normal(0,.05,10)[i.astype(int)%10]))
A=H_[0]>H_[1]; h=np.maximum(*H_); al=np.clip((w-np.minimum(*D_))/1.2+.5,0,1); rr=np.where(A,T_[0][0],T_[1][0]); tn=np.where(A,T_[0][1],T_[1][1]); n1=fbm(H,W,40,60,2,65)-.5; e=np.minimum(Y,1-Y)*H; al=np.maximum(al,(e<9)); h=np.where(e<9,6,h)
sh=np.where(e<9,.9,(1+tn+.12*n1)*(.52+.48*np.sqrt(np.clip(rr,0,1)))); out('link',sh,np.where(h<-50,-6,h),.8,al)
# rails wound with split cane: u along the rail, a quarter of a foot, 20 turns; v once round
W,H=512,256; X,Y=np.meshgrid((np.arange(W)+.5)/W*20,(np.arange(H)+.5)/H); p=X+Y+.06*np.sin(2*pi*Y*2+X*2*pi/20*3); i=np.floor(p).astype(int); v=(p-i-.5)*2; h=np.clip(1-abs(v)**3.2,0,1)**.5*6; tn=r_.normal(0,.075,20)[i%20]; n1=fbm(H,W,40,40,2,66)-.5; n2=fbm(H,W,8,200,2,67)-.5
sh=(1+tn+.10*n1+.10*n2)*(.42+.60*np.clip(1-abs(v)**4,0,1)**.6); out('wrap',sh,h,.8,tone=1+tn)
# the plaited top rail: u along the rail, half a foot; v once round. two rows of slanting strands, four canes to a strand, meeting along the crown
W,H=1024,512; X,Y=np.meshgrid((np.arange(W)+.5)/W,(np.arange(H)+.5)/H); y=(Y*2)%1; side=np.floor(Y*2); sl=np.where(side==0,1,-1)*(y-.5)*.92; p=X*11+sl+np.where(side==0,0,.5); i=np.floor(p); q=p-i; c4=q*4; j=np.floor(c4); v=(c4-j-.5)*2; bun=np.clip(1-abs(q*2-1)**3,0,1)**.5; edge=np.clip(1-abs(y*2-1)**5,0,1)**.5
h=(bun*16+np.sqrt(np.clip(1-v*v,0,1))*4.5)*edge; tn=r_.normal(0,.055,(2,44))[side.astype(int),((i*4+j)%44).astype(int)]; n1=fbm(H,W,30,60,2,68)-.5; sh=(1+tn+.12*n1)*(.34+.44*bun*edge+.26*np.sqrt(np.clip(1-v*v,0,1))); out('plait',sh,h,.55,tone=1+tn)
if __name__=='__main__' and 'show' in sys.argv:
    T=[]
    for p in('cane','canw'):
        for n in('weave.jpg','net.png','link.png','wrap.jpg','plait.jpg'):
            a=cv2.imread(f'tex/tf_{p}_{n}',-1); a=(a[...,:3]*(m:=a[...,3:]/255.)+45*(1-m)).astype('u1') if a.shape[2]==4 else a; k=380/a.shape[1]; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); T.append(cv2.copyMakeBorder(a,0,386-a.shape[0],0,6,cv2.BORDER_CONSTANT,value=(60,60,60)))
    cv2.imwrite('out/tf_cane.jpg',np.vstack([np.hstack(T[:5]),np.hstack(T[5:])]))
