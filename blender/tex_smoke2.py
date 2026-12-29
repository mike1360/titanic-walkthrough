"""Surfaces of the second class smoking room (smoke2). Everything is drawn here; no photograph is copied. The pattern of the floor and the shapes of the carving were measured or redrawn from two photographs of Olympic's room (Bedford Lemere, National Maritime Museum G10778, and Robert Welch H1502, both public domain).
  sk_floor_green.jpg, sk_floor_red.jpg   linoleum tiles of about 4 inches with a tongue on each side, 4 x 4 repeats of 1.975 ft. Pattern: measured. Colours: a guess, no source names them. How far the two tones lie apart was taken from the plate
  sk_leather.jpg, _n.png   plain dark green morocco (The Shipbuilder, June 1911, p. 98); the shade is a guess
  sk_run.jpg, _n.png       four carved oak mouldings, 2 ft long: egg and leaf, bead, laurel, plain reeds
  sk_*.png                 height maps for the carved crests, the oval medallion, the husks and the corner leaves
  sk_cards.jpg, sk_label.jpg, sk_top.jpg   playing cards, bottle labels, dark table tops (guesses)
  sk_pleat.jpg, _n.png     cloth in fine pleats behind the lattice doors, 1.68 x 2.4 ft. About 38 pleats to the foot: counted in an enlargement of H1502. Silk and its green: a guess
  sk_hall_p.jpg, sk_hall_s.jpg   the finished staircase hall (stair2f) as its own windows show it, for what one sees through the glass"""
import numpy as np, cv2, os, math, json, sys
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; AV={}; pi=math.pi
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def noise(h,w,sy,sx,seed):
    r=np.random.default_rng(seed); ny,nx=max(2,round(h/sy)),max(2,round(w/sx)); a=np.pad(r.standard_normal((ny,nx)).astype('f4'),((3,3),(3,3)),mode='wrap'); fy,fx=h/ny,w/nx
    b=cv2.resize(a,(round((nx+6)*fx),round((ny+6)*fy)),interpolation=cv2.INTER_CUBIC); y0,x0=round(3*fy),round(3*fx); b=b[y0:y0+h,x0:x0+w]; return (b-b.mean())/(b.std()+1e-6)
def save(n,a,q=93):
    a=np.clip(a,0,255); cv2.imwrite(T+n,a.astype('u1')[...,::-1],[1,q]); c=a.reshape(-1,3).mean(0)/255; AV[n]=[round(float(v),4) for v in np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)]
def normal(n,h,k,wrap=(True,True)):   # h: height in pixels
    p=np.pad(h,2,mode='wrap'); gx=(p[2:-2,3:-1]-p[2:-2,1:-3])/2*k; gy=(p[3:-1,2:-2]-p[1:-3,2:-2])/2*k; N=np.dstack([-gx,gy,np.ones_like(gx)]); N/=np.linalg.norm(N,axis=2,keepdims=True); cv2.imwrite(T+n,((N*.5+.5)*255).round().astype('u1')[...,::-1])
wrapblur=lambda a,s:cv2.GaussianBlur(np.pad(a,((40,40),(40,40)) if a.ndim==2 else ((40,40),(40,40),(0,0)),mode='wrap'),(0,0),s)[40:-40,40:-40]
# ---- the floor
def floor():
    s=84; n=24*s; K=6*s; t=s/8.; h=s*.22; Y,X=np.mgrid[0:K,0:K]+.5; a=np.zeros((K,K),'f4'); idx=np.zeros((K,K),int)
    for i in range(-1,8):
        for j in range(-1,8):
            if (i+j)%2: continue
            dx,dy=abs(X-i*s),abs(Y-j*s); m=((dx<s/2)&(dy<s/2))|((dx<s/2+t)&(dy<h))|((dy<s/2+t)&(dx<h)); a[m]=1; idx[m]=1+(i%6)*6+(j%6)
    q=np.maximum(abs(X-K/2),abs(Y-K/2)); a[(q>s)&(q<2*s)]=0; idx[(a==0)]=0
    dark=(np.floor(X/s+.5).astype(int)%6)*6+np.floor(Y/s+.5).astype(int)%6; A=np.tile(a,(4,4)); I=np.tile(idx,(4,4)); D=np.tile(dark,(4,4)); C4=np.kron(np.arange(16).reshape(4,4),np.ones((K,K),int)); r=np.random.default_rng(4); tone=r.normal(size=(16,80)); Tn=np.where(A>0,tone[C4,I],tone[C4,37+D])
    e=cv2.morphologyEx(A,cv2.MORPH_GRADIENT,np.ones((3,3),'u1')); g=np.zeros_like(A); yy,xx=np.mgrid[0:n,0:n]; ring=(np.minimum((xx+s/2)%s,(-xx-s/2)%s)<1.1)|(np.minimum((yy+s/2)%s,(-yy-s/2)%s)<1.1); g[ring&(A==0)]=1   # joints between the dark tiles
    A=cv2.GaussianBlur(A,(0,0),.7)[...,None]; mot=(.55*noise(n,n,5,5,1)+.55*noise(n,n,17,17,2)+.4*noise(n,n,150,150,3))[...,None]; fl=noise(n,n,2.4,2.4,6)[...,None]
    for name,dk,lt in(('green','#3c5442','#a69c7b'),('red','#6c302a','#b3a481')):
        C=hx(dk)*(1+.045*mot+.045*Tn[...,None])*(1-A)+hx(lt)*(1+.030*mot+.035*Tn[...,None])*A; C=np.where(fl>2.35,C*.86,C); C=C*(1-.30*cv2.GaussianBlur(e,(0,0),.8)[...,None])*(1-.13*cv2.GaussianBlur(g,(0,0),.8)[...,None]); save(f'sk_floor_{name}.jpg',cv2.resize(C.astype('f4'),(2048,2048),interpolation=cv2.INTER_AREA),92)
# ---- morocco: goatskin with its fine, irregular pebbles
def leather(N=1024):
    r=np.random.default_rng(11); ng=104; P=(np.stack(np.meshgrid(np.arange(ng),np.arange(ng)),-1).reshape(-1,2)+.5+r.uniform(-.44,.44,(ng*ng,2)))*N/ng
    from scipy.spatial import cKDTree
    Q=np.concatenate([P+[a*N,b*N] for a in(-1,0,1) for b in(-1,0,1)]); Y,X=np.mgrid[0:N,0:N]+.5; w=6.; X2=X+w*noise(N,N,46,46,12)*.5; Y2=Y+w*noise(N,N,46,46,13)*.5; d,_=cKDTree(Q).query(np.c_[X2.ravel(),Y2.ravel()],k=2); d=d.reshape(N,N,2); b=(d[...,1]-d[...,0])/(N/ng); hgt=np.clip(b/.55,0,1)**.55; hgt=wrapblur(hgt.astype('f4'),1.1); fold=noise(N,N,170,330,14)
    normal('sk_leather_n.png',hgt*1.9,.60); C=hx('#344736')*(1+.014*noise(N,N,90,90,15)+.016*fold)[...,None]; C=C*(.92+.10*hgt[...,None]); save('sk_leather.jpg',C)
# ---- carving
def grid(w,h,px):   # u from -w/2 to w/2, v from 0 at the foot to h
    W,H=round(w*px),round(h*px); Y,X=np.mgrid[0:H,0:W]+.5; return (X/px-w/2).astype('f4'),(h-Y/px).astype('f4'),np.zeros((H,W),'f4')
class Rel:
    def __init__(s,w,h,px=300): s.w,s.h,s.px=w,h,px; s.u,s.v,s.M=grid(w,h,px)
    def add(s,z): np.maximum(s.M,z,out=s.M); return s
    def blob(s,cx,cy,a,b,ang=0.,z=1.,k=2.): c,q=math.cos(ang),math.sin(ang); p=((s.u-cx)*c+(s.v-cy)*q)/a; t=(-(s.u-cx)*q+(s.v-cy)*c)/b; return s.add(np.clip(1-(p*p+t*t),0,1)**(1/k)*z)
    def leaf(s,cx,cy,l,b,ang,z=.8,veins=5):   # long leaf from its root, ribbed, with a scalloped edge
        c,q=math.cos(ang),math.sin(ang); p=((s.u-cx)*c+(s.v-cy)*q)/l; t=(-(s.u-cx)*q+(s.v-cy)*c); w=b*np.clip(np.sin(np.clip(p,0,1)**.75*pi),0,1)**.7*(1+.16*np.cos(p*2*pi*veins)); r=np.where((p>0)&(p<1),np.clip(1-(np.abs(t)/np.maximum(w,1e-4))**2,0,1),0)**.5; return s.add(z*r*(.82+.18*np.cos(np.clip(np.abs(t)/np.maximum(w,1e-4),0,1)*pi*2.2)*(.6+.4*np.cos(p*2*pi*veins))))
    def volute(s,cx,cy,R,d=1,z=1.,turns=2.4,a0=0.):   # disc with a groove that winds inwards
        x,y=(s.u-cx)*d,s.v-cy; r=np.hypot(x,y); th=(np.arctan2(y,x)-a0)%(2*pi); f=r/R*turns-th/(2*pi)*1.; g=.5+.5*np.cos(2*pi*f); edge=np.clip((R-r)/(.10*R),0,1)**.5; eye=np.clip(1-(r/(.20*R))**2,0,1)**.5; return s.add(z*np.maximum(edge*(.50+.40*g**.8)*(r<R),eye*1.0))
    def line(s,P,w,z=.7,row=None):   # rounded band along a line
        P=np.asarray(P,float); best=np.full(s.M.shape,9.,'f4'); wd=np.interp(np.linspace(0,1,len(P)),np.linspace(0,1,len(np.atleast_1d(w))),np.atleast_1d(w))
        for (a,b),(c,e),w0,w1 in zip(P,P[1:],wd,wd[1:]): L=max(1e-9,(c-a)**2+(e-b)**2); t=np.clip(((s.u-a)*(c-a)+(s.v-b)*(e-b))/L,0,1); best=np.minimum(best,np.hypot(s.u-a-t*(c-a),s.v-b-t*(e-b))/(w0+(w1-w0)*t))
        return s.add(np.clip(1-best**2,0,1)**.5*z)
    def shell(s,cx,cy,R,a0,a1,n,z=.9,d=1):   # scallop: ribs spread from a point
        x,y=s.u-cx,(s.v-cy)*d; r=np.hypot(x,y); a=np.arctan2(x,y); k=(a-a0)/(a1-a0)*n; sc=R*(1-.07*np.abs(np.sin(k*pi))**.5*0-.07*(1-np.abs(np.sin(k*pi)))); m=(a>a0)&(a<a1)&(r<sc); e=np.clip((sc-r)/(.16*R),0,1)**.5; return s.add(np.where(m,z*e*(.42+.24*np.clip(r/R,0,1)+.34*np.abs(np.sin(k*pi))**.7),0))
    def save(s,n,blur=1.6,out=640):
        M=cv2.GaussianBlur(s.M,(0,0),blur); M=np.clip(M/max(1e-6,M.max()),0,1); k=out/max(M.shape); M=cv2.resize(M,(round(M.shape[1]*k),round(M.shape[0]*k)),interpolation=cv2.INTER_AREA); M[0]=M[-1]=0; M[:,0]=M[:,-1]=0; cv2.imwrite(T+n,(M*255).astype('u1')); return M
def par(x0,y0,x1,y1,sag,n=15): t=np.linspace(0,1,n); return np.c_[x0+(x1-x0)*t,y0+(y1-y0)*t-sag*4*t*(1-t)]
def carving():
    H={}
    # crest over the great windows: two scrolls, a shell between them, a garland with tassels (Welch H1502)
    R=Rel(2.0,.86)
    for d in(1,-1): R.line([(d*x,y) for x,y in((.42,.71),(.58,.665),(.72,.56),(.84,.485),(.97,.455))],(.075,.06,.045),.55); R.line([(d*x,y) for x,y in((.50,.545),(.62,.50),(.74,.42),(.86,.375),(.97,.36))],(.03,.03,.022),.45)
    R.shell(0,.50,.33,-1.15,1.15,9,.95); R.shell(0,.50,.155,-1.1,1.1,7,.75,-1); [R.blob(.27*math.sin(a),.50+.29*math.cos(a),.05,.034,pi/2-a,.92) for a in np.linspace(-1.0,1.0,8)]
    [R.volute(d*.375,.56,.165,d,1.0,2.5,.4) for d in(1,-1)]; G=par(-.40,.385,.40,.385,.13,19); [R.blob(x,y,.042,.034,.9*(-1)**i,.70+.12*(i%2)) for i,(x,y) in enumerate(G)]; [R.blob(x,y+.028*(-1)**i,.026,.022,0,.6) for i,(x,y) in enumerate(G)]
    for d in(1,-1): R.blob(d*.43,.40,.030,.045,0,.8); [R.blob(d*.43,.335-.055*i,.030-.004*i,.034,0,.72) for i in range(4)]
    H['crest']=R.save('sk_crest.png',2.4,900)
    # crest inside the panels of the alcoves: two flat scrolls under a drooping leaf
    R=Rel(1.36,.48)
    for d in(1,-1): R.volute(d*.27,.22,.115,-d,.95,2.2,2.6); R.line([(d*x,y) for x,y in((.10,.40),(.20,.375),(.33,.335),(.43,.26),(.52,.165),(.60,.115))],(.055,.05,.04,.03,.022),.62); R.leaf(d*.36,.26,.27,.052,-.62 if d>0 else pi+.62,.75,4); R.volute(d*.615,.105,.055,d,.75,1.7,.5); R.leaf(d*.12,.13,.14,.03,-.2 if d>0 else pi+.2,.55,3)
    R.shell(0,.10,.32,-.62,.62,7,1.0); [R.blob(x,.10+.02*(i%2),.045,.030,0,.8) for i,x in enumerate(np.linspace(-.14,.14,5))]; H['pcrest']=R.save('sk_pcrest.png',2.2,680)
    # hanging medallion: bow, oval with a boss, husks
    R=Rel(.62,1.62)
    for d in(1,-1): R.line([(0,1.47),(d*.09,1.545),(d*.19,1.53),(d*.215,1.46),(d*.13,1.425),(0,1.45)],.024,.62); R.line([(0,1.45),(d*.07,1.36),(d*.05,1.27),(d*.15,1.21)],(.022,.02,.014),.55); R.line([(d*.03,.55),(d*.10,.47),(d*.07,.39),(d*.13,.33)],(.018,.012),.45)
    R.blob(0,1.45,.036,.05,0,.85); R.line([(0,1.42),(0,1.16)],.013,.5); [R.blob(0,1.36-.075*i,.034,.044,0,.62) for i in range(3)]
    e=np.hypot(R.u/.205,(R.v-.86)/.29); R.add(np.where(e<1,np.clip((1-e)/.10,0,1)**.5*.62,0)); R.add(np.where((e>.80)&(e<1.02),np.clip(1-((e-.91)/.11)**2,0,1)**.5*.90,0)); [R.blob(.152*math.sin(a),.86+.215*math.cos(a),.016,.016,0,.86) for a in np.linspace(0,2*pi,27)[:-1]]; R.blob(0,.86,.085,.125,0,.96); R.blob(0,.86,.045,.075,0,1.0)
    for i,(y,b) in enumerate(((.50,.060),(.41,.052),(.325,.044),(.25,.036),(.185,.028),(.13,.021))): [R.leaf(0,y+.045,.105-.010*i,b*.5,-pi/2+q*.42,.72,2) for q in(-1,0,1)]
    H['medal']=R.save('sk_medal.png',1.7,760)
    # over the door: the same crest once more, small
    R=Rel(.96,.44); R.shell(0,.17,.22,-1.0,1.0,7,.95); [R.volute(d*.20,.22,.105,d,1.,2.2,.4) for d in(1,-1)]; [R.leaf(d*.27,.22,.18,.05,-.45 if d>0 else pi+.45,.72,3) for d in(1,-1)]; G=par(-.20,.11,.20,.11,.05,11); [R.blob(x,y,.026,.022,.8*(-1)**i,.65) for i,(x,y) in enumerate(G)]; H['dcrest']=R.save('sk_dcrest.png',1.8,480)
    # husks on the posts between the windows, and in the corners of the round-shouldered windows a leaf
    R=Rel(.34,1.30); R.blob(0,1.22,.07,.05,0,.8); [([R.leaf(0,1.20-.155*i,.20-.014*i,.034-.0028*i,-pi/2+q*.46,.80,2) for q in(-1,0,1)],R.blob(0,1.19-.155*i,.030-.002*i,.028,0,.95)) for i in range(7)]; H['husk']=R.save('sk_husk.png',1.8,620)
    R=Rel(.56,.56); [R.leaf(.25,.53,l,b,pi*1.25+a,.85,4) for a,l,b in((0,.33,.075),(.62,.40,.05),(-.62,.40,.05),(.95,.30,.028),(-.95,.30,.028))]; R.blob(.21,.49,.045,.045,0,1.); H['corner']=R.save('sk_corner.png',1.8,360)
    # leaf on the consoles beside the side windows
    R=Rel(.44,.92); [R.leaf(d*.0,.90,l,b,-pi/2+d*a,.80,5) for a,l,b in((0,.86,.085),(.30,.72,.06),(.56,.52,.045)) for d in((1,-1) if a else (1,))]; R.line([(0,.88),(0,.08)],(.016,.010),1.); H['acan']=R.save('sk_acan.png',1.8,420)
    return H
def runs(W=2048,h=256):
    """four rows, 2 ft long and .25 ft high, that repeat along their length"""
    px=1024; X=(np.arange(W)+.5)/px; Y=1-(np.arange(h)+.5)/h; x,y=np.meshgrid(X,Y); H=np.zeros((4*h,W),'f4')
    def cell(p,o=0.): return (x-o+p/2)%p-p/2
    a=cell(.25); e=np.clip(1-(a/.062)**2-((y-.46)/.40)**2,0,1)**.5; rimv=np.hypot(a/.088,(y-.50)/.52); rm=np.clip(1-((rimv-1)/.13)**2,0,1)**.5*.62*(y<.93); b=cell(.25,.125); lf=np.clip(1-(np.abs(b)/(.030*(1+.35*np.cos(y*2*pi*3.4))*np.clip(1.25*np.sin(np.clip(y+.03,0,1)*pi)**.5,.05,2)))**2,0,1)**.5*.72; g=np.maximum.reduce([e,rm,lf]); g=np.maximum(g,.50*(y>.955)); H[0:h]=g
    a=cell(1/12); b=cell(1/12,1/24); g=np.clip(1-(a/.030)**2-((y-.55)/.24)**2,0,1)**.5*.95; g=np.maximum(g,np.clip(1-(b/.010)**2-((y-.55)/.15)**2,0,1)**.5*.6); g=np.maximum(g,.42*np.clip(1-((y-.12)/.07)**2,0,1)**.5); g=np.maximum(g,.42*np.clip(1-((y-.95)/.06)**2,0,1)**.5); H[h:2*h]=g
    g=np.zeros_like(x)
    for k,(s,o) in enumerate(((1,0.),(-1,1/16))):   # laurel: overlapping leaves on both sides of a stem, berries between
        a=cell(1/8,o); p=(a*1.0+.045)/.115; t=(y-.5)*s-.04-.30*np.clip(p,0,1); w=.17*np.clip(np.sin(np.clip(p,0,1)*pi),0,1)**.8; g=np.maximum(g,np.where((p>0)&(p<1),np.clip(1-(t/np.maximum(w,1e-3))**2,0,1),0)**.5*(.86-.12*(np.abs(t)<.012))); c=cell(1/8,o+.055); g=np.maximum(g,np.clip(1-(c/.013)**2-(((y-.5)*s-.36)/.075)**2,0,1)**.5*.75)
    g=np.maximum(g,np.clip(1-((y-.5)/.035)**2,0,1)**.5*.8); H[2*h:3*h]=g; H[3*h:]=.5
    H=np.pad(H,((0,0),(20,20)),mode='wrap'); H=cv2.GaussianBlur(H,(0,0),1.8)[:,20:-20]; ao=np.clip(1+(H-cv2.GaussianBlur(np.pad(H,((0,0),(60,60)),mode='wrap'),(0,0),11)[:,60:-60])*1.5-.42*(1-H),.30,1.12); ao[3*h:]=1
    o=cv2.imread(T+'s2_oak.jpg')[...,::-1].astype('f4'); o=cv2.resize(o,(W,round(o.shape[0]*W/o.shape[1])),interpolation=cv2.INTER_CUBIC); o=np.concatenate([o]*(1+4*h//o.shape[0]))[:4*h]; m=o.mean((0,1)); o=m+(o-m)*.75; save('sk_run.jpg',o*ao[...,None],92); normal('sk_run_n.png',H*17.,1.)
def cards():
    from PIL import Image,ImageDraw,ImageFont
    W,Hh=1024,512; im=Image.new('RGB',(W,Hh),(120,40,40)); d=ImageDraw.Draw(im); F='/System/Library/Fonts/Supplemental/'; f1=ImageFont.truetype(F+'Times New Roman Bold.ttf',46); fs=next(ImageFont.truetype(p,s) for p,s in((F+'Arial Unicode.ttf',110),('/System/Library/Fonts/Apple Symbols.ttf',120)) if os.path.exists(p)); f2=fs.font_variant(size=44); red,blk=(160,28,26),(24,22,22)
    for i,(r,s,c) in sorted(enumerate((('A','♠',blk),('K','♥',red),('Q','♦',red),('10','♣',blk),('9','♠',blk),('7','♥',red),(None,)*3,(None,)*3)),key=lambda q:q[1][0] is not None):   # the backs first: their hatching runs over the edge
        x,y=(i%4)*256,(i//4)*256; x0,x1=x+38,x+218; d.rounded_rectangle((x0,y+4,x1,y+251),14,fill=(236,231,214),outline=(150,142,122))
        if r: d.text((x0+10,y+8),r,font=f1,fill=c); d.text((x0+10,y+48),s,font=f2,fill=c); d.text((x0+90,y+128),s,font=fs,fill=c,anchor='mm'); d.text((x1-12,y+206),r,font=f1,fill=c,anchor='rs' if 0 else 'ra')
        else:
            p=(42,66,96) if i==6 else (122,44,38); d.rounded_rectangle((x0+10,y+14,x1-10,y+241),8,fill=p)
            for a in range(-240,240,16): d.line([(x0+90+a,y+14),(x0+90+a+227,y+241)],fill=tuple(int(v*1.5) for v in p),width=2); d.line([(x0+90+a,y+241),(x0+90+a+227,y+14)],fill=tuple(int(v*1.5) for v in p),width=2)
            d.rectangle((x0-1,y+4,x0+9,y+251),fill=(236,231,214)); d.rectangle((x1-9,y+4,x1,y+251),fill=(236,231,214)); d.rectangle((x+0,y,x0-1,y+255),fill=(120,40,40)); d.rectangle((x1+1,y,x+255,y+255),fill=(120,40,40))
    save('sk_cards.jpg',np.asarray(im).astype(float))
def label():
    from PIL import Image,ImageDraw,ImageFont
    im=Image.new('RGB',(1024,512),(230,221,196)); d=ImageDraw.Draw(im); F='/System/Library/Fonts/Supplemental/'
    for i,(t,s,b,c) in enumerate((('WHISKY','Scotch',(231,222,196),(40,34,28)),('BRANDY','Old Cognac',(222,205,166),(110,30,24)),('SHERRY','Pale',(233,226,206),(44,62,44)),('PORT','Old Tawny',(236,228,208),(96,26,30)),('GIN','London Dry',(226,228,220),(34,48,74)),('PALE ALE','',(214,196,150),(150,40,30)),('LAGER','',(232,224,200),(40,70,52)),('SODA','',(224,226,222),(40,56,86)))):
        x,y=(i%4)*256,(i//4)*256; d.rectangle((x,y,x+255,y+255),fill=b); d.rectangle((x+12,y+12,x+243,y+243),outline=c,width=5); d.rectangle((x+22,y+22,x+233,y+233),outline=c,width=2); z=62
        f=ImageFont.truetype(F+'Times New Roman Bold.ttf',z)
        while d.textlength(t,font=f)>200: z-=2; f=ImageFont.truetype(F+'Times New Roman Bold.ttf',z)
        d.text((x+128,y+118),t,font=f,fill=c,anchor='mm'); s and d.text((x+128,y+174),s,font=ImageFont.truetype(F+'Times New Roman Italic.ttf',34),fill=c,anchor='mm'); d.ellipse((x+110,y+44,x+146,y+80),outline=c,width=4)
    save('sk_label.jpg',np.asarray(im).astype(float))
def top(N=512): C=hx('#4a3423')*(1+.05*noise(N,N,4,4,31)+.05*noise(N,N,30,30,32)+.03*noise(N,N,170,170,33))[...,None]; save('sk_top.jpg',C)
def pleats(W=1024,h=1024):   # 64 pleats across, none quite like the next; they lean a little on their way down
    r=np.random.default_rng(71); n=64; c=np.cumsum(r.uniform(.72,1.28,n)); c=c/c[-1]*W; e=np.r_[0,c]; a=r.uniform(.45,1.,n); d=np.zeros((h,W),'f4'); Y,X=np.mgrid[0:h,0:W].astype('f4'); sh=(2.2*noise(h,W,420,260,72)+.7*noise(h,W,110,120,73)).astype('f4'); x=(X+sh)%W; k=np.clip(np.searchsorted(e,x,side='right')-1,0,n-1); u=(x-e[k])/(e[k+1]-e[k]); s=.5+.36*r.uniform(-1,1,n)[k]; f=np.where(u<s,u/s,(1-u)/(1-s)); d=(np.sin(np.clip(f,0,1)*pi/2)**.8*a[k]).astype('f4'); d=cv2.GaussianBlur(np.pad(d,((8,8),(8,8)),mode='wrap'),(0,0),1.1)[8:-8,8:-8]
    C=hx('#5a6650')*(.52+.52*d)[...,None]*(1+.035*noise(h,W,150,40,74)+.02*noise(h,W,2.2,14,75))[...,None]*(1+.05*r.normal(size=n)[k])[...,None]; save('sk_pleat.jpg',C); normal('sk_pleat_n.png',d*6.5,.55)
def hall(src):
    for q in 'ps':
        a=cv2.imread(f'{src}/s2win_{q}.jpg').astype('f4'); a=cv2.resize(a,(1024,640),interpolation=cv2.INTER_AREA); m=a.mean(); a=m+(a-m)*1.10; save(f'sk_hall_{q}.jpg',np.clip(a*.96,0,255)[...,::-1],90)
if __name__=='__main__':
    floor(); leather(); H=carving(); runs(); cards(); label(); top(); pleats()
    if len(sys.argv)>1: hall(sys.argv[1])
    elif os.path.exists(T+'sk_avg.json'): AV.update({k:v for k,v in json.load(open(T+'sk_avg.json')).items() if 'hall' in k})
    json.dump(AV,open(T+'sk_avg.json','w')); print(AV); print({k:v.shape for k,v in H.items()})
