"""tex_fix_door.py : the bronze grille in the mahogany doors between reception room and saloon (also vestibules). Run from blender/.
Mahogany with bronze grilles: Titanic's own doors, seen on the wreck. That the grille fills most of the leaf, with an oval in it: a photograph of Olympic's saloon, Bain Collection, 1911. The scrolls themselves are our drawing."""
exec(open('tex_fix.py').read())
PF=440; W0,H0=1.16,4.90; W,H=int(W0*PF),int(H0*PF); S=3; m=np.zeros((H*S,W*S),'u1'); hgt=np.zeros((H*S,W*S),'f4'); K=PF*S
def st(P,w,h=1.,closed=False):   # a bar of width w ft along P (ft, y up)
    q=np.zeros_like(m); line(q,[(x*K,(H0-y)*K) for x,y in P],w*K,255,closed); d=cv2.distanceTransform(q,cv2.DIST_L2,3)/(w*K/2); np.maximum(hgt,np.sqrt(np.clip(1-(1-np.clip(d,0,1))**2,0,1))*h*(q>0),out=hgt); np.maximum(m,q,out=m)
def fl(P,h=.8):
    q=np.zeros_like(m); fill(q,[(x*K,(H0-y)*K) for x,y in P]); d=cv2.distanceTransform(q,cv2.DIST_L2,5)/(.035*K); np.maximum(hgt,np.sqrt(np.clip(1-(1-np.clip(d,0,1))**2,0,1))*h*(q>0),out=hgt); np.maximum(m,q,out=m)
ell=lambda cx,cy,a,b,n=72,t0=0.,t1=2*pi:[(cx+a*math.cos(t),cy+b*math.sin(t)) for t in np.linspace(t0,t1,n)]
mx=lambda P:[(W0-x,y) for x,y in P]; both_=lambda f,P,*a,**k:(f(P,*a,**k),f(mx(P),*a,**k)); cx=W0/2
fr=lambda e,w:st([(e,e),(W0-e,e),(W0-e,H0-e),(e,H0-e)],w,1.,True)
fr(.018,.036); fr(.085,.018)
# the oval with a rose, in the upper half
oy=3.35; st(ell(cx,oy,.335,.50),.034,1.,True); st(ell(cx,oy,.275,.43),.014,.9,True)
for k in range(8): a=k*pi/4; fl(leaf(cx+.035*math.cos(a),oy+.035*math.sin(a),.150,.070,a)); st([(cx+.19*math.cos(a+pi/8),oy+.19*math.sin(a+pi/8)*1.35),(cx+.272*math.cos(a+pi/8),oy+.427*math.sin(a+pi/8))],.014)
fl(ell(cx,oy,.05,.05,24),1.)
# scrolls that fill the corners round the oval
for sg,y0 in((1,oy+.50),(-1,oy-.50)):
    P=crom2([(cx-.02,y0+sg*.04),(cx-.16,y0+sg*.20),(cx-.36,y0+sg*.20),(.12,y0+sg*.02),(.14,y0-sg*.14),(.235,y0-sg*.13),(.225,y0-sg*.05)],10); both_(st,P,.020); both_(fl,leaf(cx-.17,y0+sg*.20,.15,.065,(2.55 if sg>0 else -2.55),.15)); both_(fl,leaf(.145,y0-sg*.05,.12,.05,(-1.1 if sg>0 else 1.1),.1))
    fl(leaf(cx,y0+sg*.05,.24,.10,sg*pi/2)); both_(st,spiral(.215,y0+sg*.30,.085,0,sg,1.3),.016)
st([(.09,oy+.90),(W0-.09,oy+.90)],.018); st([(.09,oy-.90),(W0-.09,oy-.90)],.018)
# above and below, a diaper of interlaced rings with a small rose in each
def rings(y0,y1):
    n=3; d=(W0-.18)/n; r=d*.60; ny=max(1,round((y1-y0)/d)); dy=(y1-y0)/ny; q0=m.copy(); keep=(q0.copy(),hgt.copy())
    for i in range(n+1):
        for j in range(ny+1): st(ell(.09+i*d,y0+j*dy,r,r*dy/d,40),.013,.8,True)
    for i in range(n):
        for j in range(ny): x,y=.09+(i+.5)*d,y0+(j+.5)*dy; [fl(leaf(x,y,.075,.040,a_*pi/2+pi/4),.7) for a_ in range(4)]; fl(ell(x,y,.022,.022,14),1.)
    a,b,c,e=[int(v*K) for v in(.085,W0-.085,H0-y1,H0-y0)]; M=np.zeros_like(m); M[c:e,a:b]=1; m[:]=np.where(M>0,m,keep[0]); hgt[:]=np.where(M>0,hgt,keep[1])
rings(.09,oy-.90); rings(oy+.90,H0-.09)
al=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; hh=cv2.resize(hgt,(W,H),interpolation=cv2.INTER_AREA); g=fbm(H,W,60,16,3,5)
c=hx('#6B5233')*(.62+.62*hh+.22*(g-.5))[...,None]; c=np.clip(c,0,1)**(1/2.2)*255; o=np.dstack([c[:,:,::-1],np.clip(al*1.25,0,1)*255]).astype('u1'); cv2.imwrite('tex/tf_grille.png',o); nrm('tf_grille_n.png',cv2.GaussianBlur(hh,(0,0),.8)*7.,1.); print(W,H,'covers',round(float((al>.45).mean()),2))
bg=np.full((H,W,3),(46,40,34),'f4'); a=np.clip(al*1.25,0,1)[...,None]; cv2.imwrite('out/tf_door.jpg',cv2.resize((o[:,:,:3]*a+bg*(1-a)).astype('u1'),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA).transpose(1,0,2)[::-1],[1,90])
