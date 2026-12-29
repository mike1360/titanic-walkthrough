"""Textures of the covered promenades, all drawn here (nothing pasted from a photograph). Run: python tex_prom.py
pm_head    white deckhead plating seen from below: 6.055 x 6.055 ft, two beam spaces of 3.03 ft, rivets beside every beam, one fore-and-aft lap
pm_teak    planed and oiled teak, 4 ft along the grain by 2 ft; pm_teakw the same, scrubbed and weathered (margin planks, gratings)
pm_beech   stained beech of the steamer chairs, 4 ft along the grain by 2 ft
pm_rug     face of the steamer rug, pm_rugb its back, 5 x 5 ft each: the White Star rug sold by Henry Aldridge & Son (colours read off the sale photograph); pm_rug_n the twill
pm_cane    six-way chair caning, .25 ft square, see-through
pm_lead    painted and leaded light of the smoking room windows as it looks from the deck (The Shipbuilder, June 1911, Fig. 84), redrawn
pm_sign    small lettered boards"""
import cv2,numpy as np,os
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; rs=np.random.default_rng(1912)
hx=lambda s:np.array([int(s[i:i+2],16) for i in(5,3,1)],float)   # BGR
def noise(h,w,cells,oct=4,seed=0):
    r=np.random.default_rng(seed); o=np.zeros((h,w)); a=1.
    for k in range(oct):
        cy,cx=max(1,int(cells[0]*2**k)),max(1,int(cells[1]*2**k)); g=r.random((cy,cx)); g=np.pad(g,2,mode='wrap'); G=cv2.resize(g,None,fx=w/cx,fy=h/cy,interpolation=cv2.INTER_CUBIC); y0,x0=round(2*h/cy),round(2*w/cx); o+=a*(G[y0:y0+h,x0:x0+w]-.5); a*=.5
    return o
def normal(H,k):
    gx=(np.roll(H,-1,1)-np.roll(H,1,1))*.5*k; gy=(np.roll(H,-1,0)-np.roll(H,1,0))*.5*k; n=np.dstack([-gx,gy,np.ones_like(H)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return ((n[...,::-1]*.5+.5)*255).round().astype('u1')
save=lambda n,a,q=92:cv2.imwrite(T+n,np.clip(a,0,255).astype('u1'),[cv2.IMWRITE_JPEG_QUALITY,q] if n.endswith('.jpg') else [])
# ---------------- deckhead
def head():
    n=1024; F=n/6.055; H=np.zeros((n,n)); V=np.zeros((n,n)); A=np.ones((n,n))
    Y,X=np.mgrid[0:n,0:n]
    def riv(x,y,r=.058):
        x%=6.055; y%=6.055
        for ox in(-6.055,0,6.055):
            for oy in(-6.055,0,6.055):
                cx,cy=(x+ox)*F,(y+oy)*F; R=r*F
                if cx<-R*2 or cx>n+R*2 or cy<-R*2 or cy>n+R*2: continue
                x0,x1,y0,y1=[int(np.clip(v,0,n)) for v in(cx-R*2,cx+R*2+1,cy-R*2,cy+R*2+1)]; d=np.hypot(X[y0:y1,x0:x1]-cx,Y[y0:y1,x0:x1]-cy)/R
                V[y0:y1,x0:x1]=np.maximum(V[y0:y1,x0:x1],np.clip(1-d**2,0,1)*2.3); A[y0:y1,x0:x1]*=1-.085*np.exp(-((d-1.05)/.30)**2)
    lap=1.9   # fore-and-aft lap of two plates: a step, its shadow line and two rows of rivets
    sg=lambda t:1/(1+np.exp(-np.clip(t,-40,40))); s=sg((X-lap*F)/1.2)-sg((X-(lap+3.6)*F)/1.2); H+=s*2.4; A*=1-.26*np.exp(-((X-lap*F+2.5)/2.2)**2)-.20*np.exp(-((X-(lap+3.6)*F-2.5)/2.2)**2)
    for b in(0,3.0275):   # beam lines run across (constant y); the flange lies on the after side
        for k in range(14): riv(k*6.055/14+.1,b+.21)
        for k in range(14): riv(k*6.055/14+.1,b-.13)
    for e in(lap+.12,lap+.33,lap+3.6-.12,lap+3.6-.33):
        for k in range(20): riv(e,k*6.055/20+.07)
    m=noise(n,n,(3,3),5,3); H+=m*.9+V; c=hx('#E7E4DA')[None,None]*(A*(1+m*.030))[...,None]
    save('pm_head.jpg',c); save('pm_head_n.png',normal(H,.55))
# ---------------- teak
def teak():
    h,w=512,1024; a=noise(h,w,(26,1.6),4,5); b=noise(h,w,(120,3),2,6); c=noise(h,w,(3,1),3,7); u=np.arange(h)[:,None]/h
    ring=np.sin(2*np.pi*(u*11+a*1.6+c*1.2)); fine=np.sin(2*np.pi*(u*64+a*4)); v=.52*ring+.18*fine+b*1.7+c*1.5; v=(v-v.min())/(v.max()-v.min())
    lo,hi=hx('#7A5230'),hx('#A9794C'); im=lo+(hi-lo)*v[...,None]; p=noise(h,w,(200,18),1,8); im*=1-.30*np.clip(p-.30,0,1)[...,None]*4*.5
    save('pm_teak.jpg',im); g=im.mean(-1,keepdims=True); save('pm_teakw.jpg',np.clip((im*.55+g*.45)*np.array(hx('#9C8263'),float)/((im*.55+g*.45).mean((0,1))),0,255)); H=v*1.0-np.clip(p-.30,0,1)*4; save('pm_teak_n.png',normal(H,.8))
# ---------------- beech, stained and varnished: straight, close grain with short dark flecks
def beech():
    h,w=512,1024; a=noise(h,w,(30,1.4),4,15); b=noise(h,w,(150,5),2,16); c=noise(h,w,(4,1),3,17); v=.55*a+.35*b+.9*c; v=(v-v.min())/(v.max()-v.min()); lo,hi=hx('#7C5331'),hx('#A87A4C'); im=lo+(hi-lo)*v[...,None]
    r=np.random.default_rng(4); f=np.zeros((h,w),'f4')
    for _ in range(5200): x,y=int(r.integers(0,w)),int(r.integers(0,h)); l=int(r.integers(5,17)); f[y,[(x+k)%w for k in range(l)]]=r.uniform(.35,1.)
    f=cv2.GaussianBlur(f,(3,3),.7); im*=1-.42*f[...,None]; save('pm_beech.jpg',im); save('pm_beech_n.png',normal(v*.5-f*.6,.7))
# ---------------- the rug: threads of about 1/14 inch, woven as a 2 and 2 twill
def rug():
    n=1024; F=n/5.; Y,X=np.mgrid[0:n,0:n]; gr,bk,sa,ta=hx('#2F4A3C'),hx('#1D2420'),hx('#C59581'),hx('#9D6C58'); nv,ru,cr=hx('#23263A'),hx('#8E4A3C'),hx('#CFC7B8')
    tw=(((X//2)+(Y//2))%4<2)   # which system of threads lies on top
    def cloth(warp,weft):   # one colour for every thread each way
        a=warp[None,:,:].repeat(n,0); b=weft[:,None,:].repeat(n,1); return np.where(tw[...,None],a,b)
    def line(base,bands):   # bands: (centre ft, width ft, colour)
        L=base.copy(); x=np.arange(n)/F
        for c,w,q in bands: L[np.abs(x-c)<w/2]=q
        return L
    chk=np.where(((np.arange(n)/F*12/.62).astype(int)%2==0)[:,None],gr,bk)   # small check, a little over half an inch
    B=[(.62,.30,sa),(.62,.10,ta),(1.86,.30,sa),(1.86,.10,ta),(3.14,.30,sa),(3.14,.10,ta),(4.38,.30,sa),(4.38,.10,ta)]
    face=cloth(line(chk,B),line(chk,B)); bb=[(.95,.55,ru),(.95,.16,cr),(2.5,.55,ru),(2.5,.16,cr),(4.05,.55,ru),(4.05,.16,cr)]; nb=np.tile(nv,(n,1)); back=cloth(line(nb,bb),line(nb,bb))
    fuzz=noise(n,n,(150,150),2,11); f2=noise(n,n,(5,5),3,12); sh=(1+fuzz*.55+f2*.12)[...,None]*np.where(tw,1.0,.90)[...,None]
    # round woven mark in one corner square of the face: WHITE STAR LINE round a five-pointed star
    m=np.zeros((n,n),'u1'); cx,cy=int(1.24*F),int(1.24*F); R=int(.43*F); S=cv2.LINE_AA; cv2.circle(m,(cx,cy),R,255,4,S); cv2.circle(m,(cx,cy),int(R*.60),255,3,S)
    P=[(cx+R*.50*(1 if k%2==0 else .42)*np.sin(k*np.pi/5),cy-R*.50*(1 if k%2==0 else .42)*np.cos(k*np.pi/5)) for k in range(10)]; cv2.fillPoly(m,[np.array(P,'i4')],255,S)
    for i,ch in enumerate('WHITE STAR LINE '):
        t=np.zeros((60,60),'u1'); (w,h),_=cv2.getTextSize(ch,cv2.FONT_HERSHEY_DUPLEX,.62,2); cv2.putText(t,ch,(30-w//2,30+h//2),cv2.FONT_HERSHEY_DUPLEX,.62,255,2,S); an=i/16*360-168; M=cv2.getRotationMatrix2D((30,30),-an,1); q=np.radians(an); M[:,2]+=[cx+R*.80*np.sin(q)-30,cy-R*.80*np.cos(q)-30]; m=np.maximum(m,cv2.warpAffine(t,M,(n,n)))
    face=face+(cr-face)*(m/255.*.92)[...,None]
    save('pm_rug.jpg',cv2.GaussianBlur(face*sh,(0,0),.7)); save('pm_rugb.jpg',cv2.GaussianBlur(back*sh,(0,0),.7))
    k=256; Y,X=np.mgrid[0:k,0:k]; a=(X+Y)*2*np.pi/32; H=np.sin(a)*1.3+np.sin((X-Y)*2*np.pi/16)*.55+noise(k,k,(40,40),2,13)*3; save('pm_rug_n.png',normal(H,.55))
# ---------------- caning
def cane():   # six holes to 3 inches; pairs both ways and two diagonals leave eight-sided eyes
    n=512; N=n*4; im=np.zeros((N,N),'u1'); hi=np.zeros((N,N),'u1'); c=N/6
    def ln(p,q,w,v):
        for ox in(-N,0,N):
            for oy in(-N,0,N): a=(int(p[0]+ox),int(p[1]+oy)); b=(int(q[0]+ox),int(q[1]+oy)); cv2.line(im,a,b,255,w,cv2.LINE_AA); cv2.line(hi,a,b,60,w,cv2.LINE_AA); cv2.line(hi,a,b,v,max(1,int(w*.62)),cv2.LINE_AA)
    for i in range(6):
        for d in(-.235,.235): ln(((i+.5+d)*c,0),((i+.5+d)*c,N),50,150); ln((0,(i+.5+d)*c),(N,(i+.5+d)*c),50,185)
    for i in range(-6,7): ln((i*c,0),(i*c+N,N),62,215); ln((i*c+N,0),(i*c,N),62,245)
    A=cv2.resize(im,(n,n),interpolation=cv2.INTER_AREA); V=cv2.resize(hi,(n,n),interpolation=cv2.INTER_AREA)/255.; col=hx('#C9A873')[None,None]*(.45+.62*V)[...,None]; cv2.imwrite(T+'pm_cane.png',np.dstack([np.clip(col,0,255),A]).astype('u1'))
# ---------------- leaded light: border of oblong quarries, honeycomb, cartouche; the small upper light has a long octagon
def lead():
    W,H=512,1536; im=np.zeros((H,W,3)); base=hx('#6B6A4C'); q=noise(H,W,(18,6),3,21); im[:]=base; im*=(1+q*.5)[...,None]; L=np.zeros((H,W),'u1'); S=cv2.LINE_AA; y1=int(H*.26)
    def fill(P,c,s): m=np.zeros((H,W),'u1'); cv2.fillPoly(m,[np.array(P,'i4')],255,S); k=(m/255.)[...,None]; t=hx(c)*(1+noise(H,W,(30,10),3,s)*.6)[...,None]; im[:]=im*(1-k)+t*k
    def box(x0,x1,y0,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
    def border(x0,x1,y0,y1,b,n,m):   # oblong quarries of amber and pale green
        fill(box(x0,x1,y0,y1),'#8C7A45',31); fill(box(x0+b,x1-b,y0+b,y1-b),'#7E8468',32)
        for i in range(n+1): x=int(x0+(x1-x0)*i/n); [cv2.line(L,(x,a),(x,c),255,3,S) for a,c in((y0,y0+b),(y1-b,y1))]
        for i in range(m+1): y=int(y0+(y1-y0)*i/m); [cv2.line(L,(a,y),(c,y),255,3,S) for a,c in((x0,x0+b),(x1-b,x1))]
        cv2.rectangle(L,(x0+b,y0+b),(x1-b,y1-b),255,5,S); cv2.rectangle(L,(x0,y0),(x1,y1),255,6,S)
    border(10,W-10,10,y1-14,44,5,4); cx=W//2; a,b=150,96; cy=(10+y1-14)//2; O=[(cx-a,cy-b//2),(cx-a+46,cy-b),(cx+a-46,cy-b),(cx+a,cy-b//2),(cx+a,cy+b//2),(cx+a-46,cy+b),(cx-a+46,cy+b),(cx-a,cy+b//2)]; fill(O,'#A98B54',33); cv2.polylines(L,[np.array(O,'i4')],True,255,5,S); [cv2.line(L,(cx+s*a,cy),(cx+s*(W//2-54),cy),255,4,S) for s in(-1,1)]; [cv2.line(L,(cx,cy+s*b),(cx,cy+s*(cy-54)),255,4,S) for s in(-1,1)]
    y0=y1+14; border(10,W-10,y0,H-10,44,5,14); r=30.
    I=np.zeros((H,W),'u1')
    for j in range(-1,60):
        for i in range(-1,14):
            x=54+i*r*1.732+(j%2)*r*.866; y=y0+44+j*r*1.5; P=np.array([(x+r*np.sin(t),y+r*np.cos(t)) for t in np.arange(6)*np.pi/3],'i4'); cv2.polylines(I,[P],True,255,3,S)
    I[:y0+44]=0; I[H-54:]=0; I[:,:54]=0; I[:,W-54:]=0; cy=(y0+H)//2; C=[]
    for t in np.linspace(0,2*np.pi,120,endpoint=False): k=1+.10*np.cos(4*t)-.05*np.cos(8*t); C.append((cx+150*k*np.cos(t),cy+215*k*np.sin(t)))
    m=np.zeros((H,W),'u1'); cv2.fillPoly(m,[np.array(C,'i4')],255); I[m>0]=0; L=np.maximum(L,I); fill(C,'#B79A62',34); cv2.polylines(L,[np.array(C,'i4')],True,255,6,S); C2=[(cx+(x-cx)*.72,cy+(y-cy)*.72) for x,y in C]; fill(C2,'#6F5A3C',35); cv2.polylines(L,[np.array(C2,'i4')],True,255,4,S)
    im[y1-14:y0]=hx('#2A1C12'); k=(L/255.)[...,None]; im=im*(1-k)+hx('#26241F')*k; save('pm_lead.jpg',im*.80)
def sign():
    W,H=1024,512; im=np.zeros((H,W,3),'u1'); D=cv2.FONT_HERSHEY_COMPLEX; S=cv2.LINE_AA
    def board(y0,y1,txt,bg,fg,sc,th):
        im[y0:y1]=hx(bg); (w,h),_=cv2.getTextSize(txt,D,sc,th); cv2.putText(im,txt,(W//2-w//2,(y0+y1)//2+h//2),D,sc,tuple(hx(fg)),th,S); cv2.rectangle(im,(14,y0+14),(W-14,y1-14),tuple(hx(fg)),4,S)
    board(0,170,'1ST CLASS ENTRANCE','#3A2416','#E9DFC4',2.2,6); board(170,340,'SMOKING ROOM','#3A2416','#E9DFC4',2.4,6); board(340,512,'CLOAK ROOM','#3A2416','#E9DFC4',2.4,6); save('pm_sign.jpg',im)
if __name__=='__main__':
    for f in(head,teak,beech,rug,cane,lead,sign): f(); print(f.__name__)
# ---------------- pitch pine of the forecastle, the well decks and the poop: the planks of the Boat Deck (yellow pine), browner and with the stronger grain of the resinous wood
def pitch():
    a=cv2.imread(T+'d_plank.jpg').astype(float); g=a.mean(2,keepdims=True); m=cv2.GaussianBlur(np.pad(g[...,0],24,mode='wrap'),(0,0),9)[24:-24,24:-24,None]; k=np.clip((g-60)/60,0,1)   # k: wood, not seam
    b=a*(1-k)+(a+(g-m)*.55)*k; b*=np.array([.70,.825,.915]); save('pm_pitch.jpg',b,90)
if __name__=='__main__': pitch()
# ---------------- white plate over the doors of the second class entrances: the plate is on Barker's photograph, its words are our reading of a blurred line
def sign2():
    from PIL import Image,ImageDraw,ImageFont
    W,H=1536,256; q=2; I=Image.new('RGB',(W*q,H*q),'#EFEBDF'); d=ImageDraw.Draw(I); f=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial Bold.ttf',118*q); t='2ND CLASS ENTRANCE'; g=9*q; w=sum(d.textlength(c,font=f)+g for c in t)-g; x=(W*q-w)/2; b=d.textbbox((0,0),'E',font=f); y=(H*q-(b[3]-b[1]))/2-b[1]
    for c in t: d.text((x,y),c,font=f,fill='#1D1A17'); x+=d.textlength(c,font=f)+g
    for u,v in((60,128),(W-60,128)): d.ellipse([(u-13)*q,(v-13)*q,(u+13)*q,(v+13)*q],fill='#8A7440'); d.line([(u-9)*q,(v-5)*q,(u+9)*q,(v+5)*q],fill='#3A2E14',width=4*q)
    im=np.array(I.resize((W,H),Image.LANCZOS)).astype('f4'); n=noise(H,W,(3,16)); im=im*(1+.05*(n-n.mean()))[...,None]; save('pm_sign2.jpg',np.clip(im,0,255).astype('u1'))
if __name__=='__main__': sign2()
# ---------------- ribbed glass of the high lights in the after wall of A Deck: dark, with upright ribs that waver a little (Browne)
def rib():
    H,W=512,384; y,x=np.mgrid[0:H,0:W].astype('f4'); w=noise(H,W,(5,9),3,7); p=x/W*22+.9*(w-w.mean()); r=.5+.5*np.sin(2*np.pi*p); im=np.array([34,31,27],'f4')+(r**5)[...,None]*np.array([78,76,70],'f4')*(.55+.75*noise(H,W,(9,5),3,3))[...,None]; save('pm_rib.jpg',np.clip(im,0,255).astype('u1'),90)
if __name__=='__main__': rib()
