"""Port side verandah and palm court on A Deck. What its two photographs show and the starboard room's textures (tex_fix_palm.py) do not have: the rings in squares round every arch, the slanting lattice of the vaults, the short laths of the reveals,
the comb border of the small door, the low wall's panels with one round corner, the wheel, the pointed leaves, the laurel on the bronze bars, the cut glass, the table tops, the openwork of the ivy troughs.
Measured in William Rau's photograph (Olympic, June 1911) and the one the Library of Congress keeps under Titanic's name (ds.11022), both flattened to true scale. Green and cream are the starboard room's: the same paint. Our own drawing.
Run from this folder: tex_palmp.py [band] [diag] [jamb] [fret] [dado] [wheel] [leaf] [laurel] [cut] [pleat] [trough]"""
exec(open('tex_fix.py').read())
import json
only=sys.argv[1:]; do=lambda n:not only or n in only
CREAM,LATH=hx('#EAE3CF'),hx('#5E7E5E'); Z=lambda H,W:np.zeros((H,W),'u1')
def boards(W,H,layers,q,seed=1,wrap=True,sh=.40):   # painted wall with laths laid over it (after tex_fix_palm.py)
    p=int(.09*q) if wrap else 0; g=fbm(H,W,3,3,4,seed)-.5; g2=fbm(H,W,60,5,3,seed+1)-.5; c=CREAM*(1+.05*g+.035*g2)[...,None]; h=(.6*g2).astype('f4')
    for k,m in enumerate(layers):
        M=np.pad(m,p,mode='wrap') if wrap else m; d=cv2.distanceTransform((M>127).astype('u1'),cv2.DIST_L2,5); a=cv2.GaussianBlur((M/255.).astype('f4'),(0,0),.7); s=cv2.GaussianBlur(np.roll(np.roll(a,int(.022*q),0),int(.012*q),1),(0,0),.016*q); cut=(slice(p,p+H),slice(p,p+W)); d,a,s=d[cut],a[cut],s[cut]; r=.016*q; e=np.minimum(d/r,1); e=np.sqrt(np.clip(1-(1-e)**2,0,1))*r*.8
        w=fbm(H,W,4,70,3,seed+7+k)-.5 if k%2 else fbm(H,W,70,4,3,seed+7+k)-.5; col=LATH*(1+.10*w+.10*(np.clip(d/r,0,1)-1)*.8)[...,None]; c=c*(1-sh*s*(1-a))[...,None]; c=c*(1-a[...,None])+col*a[...,None]; h=h*(1-a)+(e+r*.9*(k+1)+.5*w)*a
    return c,h
def out(name,c,h,k=.55): save(name+'.jpg',c); nrm(name+'_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.9),k)
if do('band'):   # four cells of .285 ft, .46 ft wide: lath, ring in a square, lath, a line of wall
    q=900; W,H=1024,414; a,b=Z(H,W),Z(H,W); n=W/4
    for i in range(4):
        x=(i+.5)*n; disc(a,x,.205*q,.112*q); disc(a,x,.205*q,.062*q,0); fill(a,[(i*n-.016*q,0),(i*n+.016*q,0),(i*n+.016*q,H*.86),(i*n-.016*q,H*.86)])
    fill(a,[(W-.016*q,0),(W+9,0),(W+9,H*.86),(W-.016*q,H*.86)]); [fill(b,[(-9,y0*q),(W+9,y0*q),(W+9,y1*q),(-9,y1*q)]) for y0,y1 in((0,.050),(.360,.410))]; c,h=boards(W,H,[a,b],q,5); out('pp_band',c,h)
if do('diag'):   # slanting lattice, .30 ft from lath to lath, three periods each way
    W=1020; q=W/1.273; a,b=Z(W,W),Z(W,W)
    for k in range(-7,8): x=k*W/3; line(a,[(x-60,-60),(x+W+60,W+60)],.062*q); line(b,[(x+60+W,-60),(x-60,W+60)],.062*q)
    c,h=boards(W,W,[a,b],q,3); out('pp_diag',c,h)
if do('jamb'):   # reveal of an arch: short level laths, .345 ft apart
    W,H=512,707; q=H/.69; a=Z(H,W); [fill(a,[(-9,y-.036*q),(W+9,y-.036*q),(W+9,y+.036*q),(-9,y+.036*q)]) for y in(H*.25,H*.75)]; c,h=boards(W,H,[a],q,6); out('pp_jamb',c,h)
if do('fret'):   # comb border beside the small door: .20 by .48 ft
    q=1200; W,H=240,576; a,b=Z(H,W),Z(H,W); [fill(a,[(.04*q,y-.022*q),(.155*q,y-.022*q),(.155*q,y+.022*q),(.04*q,y+.022*q)]) for y in[(i+.5)*H/4 for i in range(4)]]; [fill(b,[(x0*q,-9),(x1*q,-9),(x1*q,H+9),(x0*q,H+9)]) for x0,x1 in((0,.040),(.165,.20))]; c,h=boards(W,H,[a,b],q,7); out('pp_fret',c,h)
if do('dado'):   # low wall under the arches, 1.06 ft high: panels with one round corner beside each console, small squares between the arches, long grids in the bay; and the casing of the revolving door with its wheel
    q=430; W,H=2048,1536; a,b=Z(H,W),Z(H,W); BX=dict(A=(4,4,4.40,1.06),L=(4,480,3.0,1.06),P=(1310,480,.74,1.06),S=(4,956,1.62,1.06),D=(716,956,3.0,1.30)); LL=lambda m,o,P,w,cl_=False: line(m,[(o[0]+x*q,o[1]+y*q) for x,y in P],w*q,255,cl_)
    def grid_(o,x0,x1,n,y0=.10,y1=.93): LL(b,o,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],.074,True); [LL(a,o,[(x,y0),(x,y1)],.060) for x in np.linspace(x0,x1,n+1)[1:-1]]; LL(a,o,[(x0,(y0+y1)/2),(x1,(y0+y1)/2)],.060)
    o=BX['A']
    for s in(0,1):
        X=(lambda x:4.4-x) if s else (lambda x:x); arc=[(X(1.32+.56*math.sin(t)),.93-.83*math.cos(t)) for t in np.linspace(0,pi/2,24)]; LL(b,o,[(X(.16),.93),(X(.16),.10)]+arc+[(X(.16),.93)],.074,True); [LL(a,o,[(X(x),.10),(X(x),.93)],.060) for x in(.55,.935,1.32)]; LL(a,o,[(X(.16),.515),(X(1.80),.515)],.060)
    grid_(BX['L'],.12,2.88,8); grid_(BX['P'],.07,.67,2); grid_(BX['S'],.10,1.52,4)
    o=BX['D']; cx,cy=1.5,.64; el=lambda rx,ry:[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(0,2*pi,73)[:-1]]
    LL(b,o,el(.56,.46),.078,True); LL(b,o,el(.13,.11),.05,True); [LL(a,o,[(cx+.13*math.cos(t),cy+.11*math.sin(t)),(cx+.55*math.cos(t),cy+.45*math.sin(t))],.056) for t in np.arange(8)*pi/4+pi/8]
    for s in(-1,1): LL(b,o,[(cx+s*x,y) for x,y in((.74,.16),(1.34,.16),(1.34,1.12),(.74,1.12))]+[(cx+s*(.74+.17*math.sin(t)),1.12-.96*t/pi) for t in np.linspace(0,pi,14)[1:-1]],.074,True); LL(a,o,[(cx+s*1.06,.16),(cx+s*1.06,1.12)],.056); LL(a,o,[(cx+s*.90,.64),(cx+s*1.34,.64)],.056)
    c,h=boards(W,H,[a,b],q,8,wrap=False); out('pp_dado',c,h); json.dump({k:(x/W,1-(y+hh*q)/H,(x+w*q)/W,1-y/H) for k,(x,y,w,hh) in BX.items()},open('tex/pp_dado.json','w'))
if do('wheel'):   # oval wheel of laths in the vault over the way out, 1.36 by 1.16 ft
    q=520; W,H=708,604; a,b=Z(H,W),Z(H,W); el=lambda rx,ry:[(W/2+rx*q*math.cos(t),H/2+ry*q*math.sin(t)) for t in np.linspace(0,2*pi,97)[:-1]]
    [line(b,el(rx,ry),.056*q,255,True) for rx,ry in((.63,.53),(.49,.40))]; line(b,el(.10,.085),.045*q,255,True); [line(a,[(W/2+.10*q*math.cos(t),H/2+.085*q*math.sin(t)),(W/2+.49*q*math.cos(t),H/2+.40*q*math.sin(t))],.050*q) for t in np.arange(8)*pi/4]; [line(a,[(W/2+.49*q*math.cos(t),H/2+.40*q*math.sin(t)),(W/2+.63*q*math.cos(t),H/2+.53*q*math.sin(t))],.044*q) for t in np.arange(8)*pi/4+pi/8]
    c,h=boards(W,H,[a,b],q,9,wrap=False); m=Z(H,W); fill(m,el(.655,.555)); al=cv2.GaussianBlur(m,(0,0),1.); e=cv2.erode(m,np.ones((5,5)))[...,None]>0; c=np.where(e,c,LATH*.9); cv2.imwrite('tex/pp_wheel.png',(np.dstack([np.clip(c,0,1)[:,:,::-1]**(1/2.2),al/255.])*255+.5).astype('u1')); nrm('pp_wheel_n.png',cv2.GaussianBlur(h.astype('f4'),(0,0),.9),.55)
if do('leaf'):   # plain pointed leaves with a short stalk: four of them, tip up. In both photographs the leaves have no lobes
    n=512; I=np.zeros((2*n,2*n,3),'f4'); A=np.zeros((2*n,2*n),'f4'); HH=np.zeros((2*n,2*n),'f4'); rl=np.random.default_rng(4); yy,xx=np.mgrid[0:n,0:n]/n
    for k in range(4):
        w=(.27,.25,.29,.26)[k]; bend=(.03,-.035,.0,.045)[k]; y0,y1=.03,.86; t=np.clip((yy-y0)/(y1-y0),0,1); cx=.5+bend*np.sin(t*pi); hw=w*(np.sin(pi*np.clip(t,0,1)**1.35))**.82*(1+.03*np.sin(t*21+k)); s=(xx-cx)/np.maximum(hw,1e-4); inside=(np.abs(s)<1)&(yy>y0)&(yy<y1); m=inside.astype('f4'); st=(np.abs(xx-(.5+.02*np.sin(yy*9)))<.011)&(yy>=y1-.03)&(yy<.985); m[st]=1
        ve=np.zeros((n,n),'f4'); f=(t*7.5-np.abs(s)*1.15*np.maximum(hw,.02)/w); v=np.abs((f%1)-.5); ve=np.clip((v-.445)/.055,0,1)*np.clip(1.1-np.abs(s),0,1); mid=np.clip(1-np.abs(xx-cx)/.010,0,1); g=fbm(n,n,7,7,4,30+k)-.5; base=hx(('#3B6238','#476F3D','#355A34','#527A45')[k]); c=base*(1+.24*g+.12*(1-np.abs(s))-.10*(np.abs(s)>.93))[...,None]; c=c*(1-.38*ve[...,None])+hx('#7C9366')*(.38*ve)[...,None]; c=c*(1-mid[...,None]*.7)+hx('#93A678')*(mid*.7)[...,None]; c[st]=hx('#6A5B3A'); hgt=6*(1-np.minimum(np.abs(s),1)**2)-3.2*mid-1.6*ve
        j,i=divmod(k,2); sl=(slice(j*n,j*n+n),slice(i*n,i*n+n)); I[sl]=np.where(m[...,None]>0,c,base); A[sl]=cv2.GaussianBlur(m,(0,0),.8); HH[sl]=hgt*inside
    cv2.imwrite('tex/pp_leaf.png',(np.dstack([np.clip(I,0,1)[:,:,::-1]**(1/2.2),A])*255+.5).astype('u1')); nrm('pp_leaf_n.png',cv2.GaussianBlur(HH,(0,0),1.6),.9)
if do('laurel'):   # bar of overlapping laurel leaves between two fillets: .50 by .125 ft, relief only
    W,H=1024,256; h=np.zeros((H,W),'f4'); yy,xx=np.mgrid[0:H,0:W].astype('f4')
    for i in range(-1,9):
        for s in(-1,1):
            cx,cy=(i+.5+(.25 if s>0 else 0))*W/8,H/2+s*34; an=s*.42; u=((xx-cx)*math.cos(an)+(yy-cy)*math.sin(an))/92; v=(-(xx-cx)*math.sin(an)+(yy-cy)*math.cos(an))/30; w=np.sqrt(np.clip(1-np.abs(u),0,1))*np.clip(1.15-.35*u,0,2); e=np.clip(1-(v/np.maximum(w,1e-3))**2,0,1)*(np.abs(u)<1); h=np.maximum(h,np.sqrt(e)*22*(.75+.25*u)-7*np.exp(-(v/.10)**2)*(e>0))
    ed=np.clip(1-np.abs(np.abs(yy-H/2)-108)/11,0,1); h=np.maximum(h,np.sqrt(ed)*17); nrm('pp_laurel_n.png',cv2.GaussianBlur(h,(0,0),1.3),1.0)
if do('cut'):   # shade of clear glass cut in palm leaves, one leaf to a rib, the lamp shining through it. One rib across, the whole height upward (Library of Congress and press photograph)
    n=512; yy,xx=np.mgrid[0:n,0:n]/n; v=1-yy; a=np.abs(xx-.5)*2; f=(v*10-a*1.5)%1; ve=np.clip(1-np.abs(f-.5)/.16,0,1)*np.clip((.86-a)/.12,0,1)*np.clip((v-.10)/.08,0,1)*np.clip((.93-v)/.05,0,1); mid=np.clip(1-a/.05,0,1)*(v>.08)*(v<.95); gr=np.clip((a-.88)/.10,0,1); lampe=np.exp(-((v-.50)/.27)**2)*np.exp(-(a/.95)**2)
    c=hx('#FFE6BE')*(.60+.46*lampe-.20*gr-.13*(1-ve)*(a<.86))[...,None]+hx('#FFF6E2')*(.22*ve*lampe+.12*mid+.20*np.clip((v-.95)/.03,0,1)*(1-gr))[...,None]; save('pp_cut.jpg',np.clip(c,0,1).astype('f4')); nrm('pp_cut_n.png',(20*(1-a**2)+13*ve+6*mid).astype('f4'),1.)
if do('top'):   # leather cloth of the table tops, a middling brown: fine grain, no seams
    n=1024; g=fbm(n,n,6,6,5,71)-.5; h=fbm(n,n,180,180,2,72)-.5; c=hx('#695139')*(1+.13*g+.16*h)[...,None]; save('pp_top.jpg',np.clip(c,0,1).astype('f4'))
if do('pleat'):   # grey-green stuff in close pleats behind the upper panel of the small door: .9 by .9 ft
    n=512; x=np.arange(n)/n; f=np.abs(np.sin(pi*14*x+.35*np.sin(2*pi*3*x))); wv=fbm(n,n,60,4,3,51)-.5; c=hx('#A9AC98')*((.60+.46*f)[None,:]*(1+.06*wv))[...,None]; save('pp_pleat.jpg',c); nrm('pp_pleat_n.png',np.repeat((f*20)[None,:],n,0).astype('f4'),1.)
if do('trough'):   # openwork front of an ivy trough: 1.30 by .40 ft
    q=780; W,H=1014,312; m=Z(H,W); [fill(m,[(0,y0*q),(W,y0*q),(W,y1*q),(0,y1*q)]) for y0,y1 in((0,.055),(.345,.40))]; n=9
    for i in range(n):
        cx=(i+.5)*W/n; line(m,[(cx+.058*q*math.cos(t),.20*q+.132*q*math.sin(t)) for t in np.linspace(0,2*pi,41)[:-1]],.022*q,255,True); disc(m,cx,.20*q,.026*q); [line(m,[(i*W/n+(0 if s>0 else W/n),.055*q),(cx,.20*q),(i*W/n+(0 if s>0 else W/n),.345*q)],.014*q) for s in(-1,1)]; line(m,[(i*W/n,.05*q),(i*W/n,.35*q)],.020*q)
    m[:,-8:]=255; g=fbm(H,W,30,30,4,61)-.5; d=cv2.distanceTransform((m>127).astype('u1'),cv2.DIST_L2,5); c=hx('#3A2B1C')*(1+.5*g+.35*np.clip(d/7,0,1))[...,None]; cv2.imwrite('tex/pp_trough.png',(np.dstack([np.clip(c,0,1)[:,:,::-1]**(1/2.2),cv2.GaussianBlur(m,(0,0),.8)/255.])*255+.5).astype('u1')); nrm('pp_trough_n.png',np.minimum(d,9).astype('f4')*1.6,.8)
if __name__=='__main__': sheet(['pp_band.jpg','pp_diag.jpg','pp_jamb.jpg','pp_fret.jpg','pp_dado.jpg','pp_wheel.png','pp_leaf.png','pp_laurel_n.png','pp_cut.jpg','pp_pleat.jpg','pp_trough.png','pp_dado_n.png'],os.environ.get('SHEET','out/palmp_sheet.jpg'),4,440)
