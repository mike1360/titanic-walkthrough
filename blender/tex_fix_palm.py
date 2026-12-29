"""Verandah and palm court on A Deck: green laths on a cream wall, the ring border of the arches, low wall panels, lamp panels, floor tiles, leather.
Shapes measured in two photographs of Olympic's verandah (William Rau, 1911, and a press photograph in the Dutch national archive). Colours after White Star's own colour picture: green laths on cream, dark red-brown cushions, charcoal and grey-buff tiles. The picture's green is light, the photographs show it darker; ours lies between the two and is a guess. Our own drawing.
Run from this folder: tex_fix_palm.py [floor] [trel] [chain] [ladder] [dado] [fan] [leather]"""
exec(open('tex_fix.py').read())
only=sys.argv[1:]; do=lambda n:not only or n in only
CREAM,LATH=hx('#EAE3CF'),hx('#5E7E5E')
def boards(W,H,layers,q,seed=1,wrap=True,sh=.40):   # painted wall with laths laid over it. layers: masks from the wall outwards. q: pixels to the foot. returns colour and height
    p=int(.09*q) if wrap else 0; g=fbm(H,W,3,3,4,seed)-.5; g2=fbm(H,W,60,5,3,seed+1)-.5; c=CREAM*(1+.05*g+.035*g2)[...,None]; h=(.6*g2).astype('f4')
    for k,m in enumerate(layers):
        M=np.pad(m,p,mode='wrap') if wrap else m; d=cv2.distanceTransform((M>127).astype('u1'),cv2.DIST_L2,5); a=cv2.GaussianBlur((M/255.).astype('f4'),(0,0),.7); s=cv2.GaussianBlur(np.roll(np.roll(a,int(.022*q),0),int(.012*q),1),(0,0),.016*q); cut=(slice(p,p+H),slice(p,p+W)); d,a,s=d[cut],a[cut],s[cut]; r=.016*q; e=np.minimum(d/r,1); e=np.sqrt(np.clip(1-(1-e)**2,0,1))*r*.8
        w=fbm(H,W,4,70,3,seed+7+k)-.5 if k%2 else fbm(H,W,70,4,3,seed+7+k)-.5; col=LATH*(1+.10*w+.10*(np.clip(d/r,0,1)-1)*.8)[...,None]; c=c*(1-sh*s*(1-a))[...,None]; c=c*(1-a[...,None])+col*a[...,None]; h=h*(1-a)+(e+r*.9*(k+1)+.5*w)*a
    return c,h
def out(name,c,h,k=.55): save(name+'.jpg',c); nrm(name+'_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.9),k)
if do('floor'):   # two tiles by two, 15 in each. soft marbled streaks, turned from tile to tile as the photograph shows them
    S=1024; A,B=hx('#61554F'),hx('#AEA598'); c=np.zeros((S,S,3),'f4'); h=np.zeros((S,S),'f4'); n=S//2
    for j in(0,1):
        for i in(0,1):
            T=(lambda a:a.T) if (i+2*j)%3 else (lambda a:a); f=T(fbm(n,n,3,13,5,20+i+2*j,.62)); v=T(fbm(n,n,5,26,4,30+i+2*j,.6)); cl=fbm(n,n,2,2,3,40+i+2*j)-.5; dk=(i+j)%2==0; ve=np.clip((v-.60)/.16,0,1); s=(A if dk else B)*(1+(.17 if dk else .10)*(f-.5)+.10*cl)[...,None]; s=s*(1-ve[...,None]*(.09 if dk else .05))+(hx('#8A7B71') if dk else hx('#9C907F'))*ve[...,None]*(.09 if dk else .05); c[j*n:j*n+n,i*n:i*n+n]=s
    X=np.abs((np.arange(S)+n/2)%n-n/2); J=np.minimum.outer(X,X); e=np.clip(1-J/1.6,0,1); c*=(1-.42*e)[...,None]; h=-1.5*np.clip(1-J/2.6,0,1); save('tf_pfloor.jpg',c); nrm('tf_pfloor_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.8),.5)
if do('trel'):   # wall of square lattice, 5.6 in from lath to lath
    n=384; W=3*n; q=W/1.4; a,b=[np.zeros((W,W),'u1') for _ in(0,1)]; w=.108*q/2
    for i in range(3): x=(i+.5)*n; fill(a,[(-9,x-w),(W+9,x-w),(W+9,x+w),(-9,x+w)]); fill(b,[(x-w,-9),(x+w,-9),(x+w,W+9),(x-w,W+9)])
    c,h=boards(W,W,[a,b],q,3)
    for i in range(3):
        for j in range(3): m=np.zeros((W,W),'u1'); disc(m,(i+.5)*n,(j+.5)*n,.0075*q); m=cv2.GaussianBlur(m.astype('f4')/255,(0,0),1.2); h+=m*2.2; c*=(1-.10*m)[...,None]
    out('tf_ptrel',c,h)
if do('chain'):   # rings with a dot in the middle between two laths: the border round every arch. two rings, .94 by .50 ft
    q=1200; W,H=1128,600; a,b=[np.zeros((H,W),'u1') for _ in(0,1)]
    for i in(0,1): x=(i+.5)*W/2; disc(a,x,H/2,.168*q); disc(a,x,H/2,.120*q,0); disc(a,x,H/2,.052*q)
    for y0,y1 in((-9,.044*q),(H-.044*q,H+9)): fill(b,[(-9,y0),(W+9,y0),(W+9,y1),(-9,y1)])
    c,h=boards(W,H,[a,b],q,5); out('tf_pchain',c,h)
if do('ladder'):   # upright strip beside a door: short laths between two long ones. .40 by .94 ft
    q=900; W,H=360,846; a,b=[np.zeros((H,W),'u1') for _ in(0,1)]
    for i in(0,1): y=(i+.5)*H/2; fill(a,[(-9,y-.036*q),(W+9,y-.036*q),(W+9,y+.036*q),(-9,y+.036*q)])
    for x0,x1 in((-9,.046*q),(W-.046*q,W+9)): fill(b,[(x0,-9),(x1,-9),(x1,H+9),(x0,H+9)])
    c,h=boards(W,H,[a,b],q,6); out('tf_pladder',c,h)
if do('dado'):   # panels of the low wall under the arches
    q=430; W,H=2048,960; a,b=[np.zeros((H,W),'u1') for _ in(0,1)]; BX=dict(arch=(4,4,4.6,1.05),strip=(4,484,1.7,1.05),long=(760,484,2.96,1.05)); R_=lambda m,o,x0,y0,x1,y1,w: line(m,[(o[0]+x*q,o[1]+y*q) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],w*q,255,True); L_=lambda m,o,P,w: line(m,[(o[0]+x*q,o[1]+y*q) for x,y in P],w*q)
    o=BX['arch']; R_(b,o,.06,.09,4.54,.96,.052)
    for s in(0,1):
        X=(lambda x:4.6-x) if s else (lambda x:x); x0,x1=.17,1.08
        for k in range(4): x=x0+(x1-x0)*k/3; L_(b if k in(0,3) else a,o,[(X(x),.20),(X(x),.85)],.044)
        for y in(.20,.525,.85): L_(b if y!=.525 else a,o,[(X(x0),y),(X(x1),y)],.044)
        E=[(X(1.66+.47*math.cos(t)),.86-.68*math.sin(t)) for t in np.linspace(0,pi,40)]; L_(b,o,E+[E[0]],.050)
        for u in(-.24,0,.24): L_(a,o,[(X(1.66+u),.86),(X(1.66+u),.86-.68*math.sqrt(1-(u/.47)**2))],.040)
        L_(a,o,[(X(1.66-.47*math.sqrt(1-(.30/.68)**2)),.56),(X(1.66+.47*math.sqrt(1-(.30/.68)**2)),.56)],.040)
    o=BX['strip']; R_(b,o,.06,.09,1.64,.96,.052)
    for x in(.17,.90): R_(b,o,x,.22,x+.63,.83,.046); R_(b,o,x+.17,.39,x+.46,.66,.040); [L_(a,o,P,.036) for P in([(x+.315,.22),(x+.315,.39)],[(x+.315,.66),(x+.315,.83)],[(x,.525),(x+.17,.525)],[(x+.46,.525),(x+.63,.525)])]
    o=BX['long']; R_(b,o,.06,.09,2.90,.96,.052); R_(b,o,.17,.20,2.79,.85,.044); [L_(a,o,[(x,.20),(x,.85)],.040) for x in np.linspace(.17,2.79,9)[1:-1]]; L_(a,o,[(.17,.525),(2.79,.525)],.040)
    c,h=boards(W,H,[a,b],q,8,wrap=False); out('tf_pdado',c,h); import json; json.dump({k:(x/W,1-(y+hh*q)/H,(x+w*q)/W,1-y/H) for k,(x,y,w,hh) in BX.items()},open('tex/tf_pdado.json','w'))
if do('fan'):   # shield of slanting laths behind the lamps, 2.5 by 1.5 ft
    q=400; W,H=1000,600; R=[(2.45,.05),(2.46,.30),(2.36,.66),(2.10,.98),(1.78,1.22),(1.50,1.38),(1.25,1.45)]; P=[(x*q,y*q) for x,y in crom2(R,8)]; P=P+[(W-x,y) for x,y in P[::-1]]; sh_=np.zeros((H,W),'u1'); fill(sh_,P); a,b,e=[np.zeros((H,W),'u1') for _ in range(3)]
    for k in range(-8,16): x=k*.30*q+.05*q; line(a,[(x,0),(x+H,H)],.042*q); line(b,[(x,0),(x-H,H)],.042*q)
    a=cv2.bitwise_and(a,sh_); b=cv2.bitwise_and(b,sh_); line(e,P,.085*q,255,True); e=cv2.bitwise_and(e,sh_); c,h=boards(W,H,[a,b,e],q,9,wrap=False); al=cv2.GaussianBlur(sh_,(0,0),1.); c=np.where(cv2.erode(sh_,np.ones((5,5)))[...,None]>0,c,LATH*.8); cv2.imwrite('tex/tf_pfan.png',(np.dstack([np.clip(c,0,1)[:,:,::-1]**(1/2.2),al/255.])*255+.5).astype('u1')); nrm('tf_pfan_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.9),.5)
if do('leather'):   # the grain of the saloon's hides in two other colours: cushions, and the dark cloth of the table tops
    a=(cv2.imread('tex/tf_hide.jpg').astype('f4')/255)**2.2; g=a.mean(2); g/=g.mean(); save('tf_pleath.jpg',hx('#6A4736')*(g**.85)[...,None]); save('tf_ptop.jpg',hx('#3A2C24')*(g**.45)[...,None])
if __name__=='__main__': sheet(['tf_pfloor.jpg','tf_ptrel.jpg','tf_pchain.jpg','tf_pladder.jpg','tf_pdado.jpg','tf_pfan.png','tf_pleath.jpg','tf_ptop.jpg'],os.environ.get('SHEET','out/palm_sheet.jpg'),4,440)
