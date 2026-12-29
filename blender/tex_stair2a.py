"""Surfaces of the after second class staircase (stair2a) that the forward one does not have. Everything is drawn here; nothing is copied from a photograph.
  sa_tread.jpg   red linoleum of the steps, 2 x 2 ft. Red: an eyewitness of Olympic's staircase at Haltwhistle (Eric Sauder's auction gallery, 2004); the shade (about #7F2E25) is a guess
  sa_sign.jpg    small white plates with black letters (wording a guess)
  sa_books.jpg   folders in the rack beside the purser's door (drawn, a guess)
  sa_urn.png     height map: urn and leaves in the round top of that rack, after the photograph of Olympic's purser's office
  sa_white.jpg   white painted boarding of the stairs down to G Deck, 4 x 2 ft"""
import numpy as np, cv2, os, math, json
os.chdir(os.path.dirname(os.path.abspath(__file__))); T='tex/'; AV={}
hx=lambda s:np.array([int(s[i:i+2],16) for i in(1,3,5)],float)
def noise(h,w,sy,sx,seed):
    r=np.random.default_rng(seed); ny,nx=max(2,round(h/sy)),max(2,round(w/sx)); a=np.pad(r.standard_normal((ny,nx)).astype('f4'),((3,3),(3,3)),mode='wrap'); fy,fx=h/ny,w/nx
    b=cv2.resize(a,(round((nx+6)*fx),round((ny+6)*fy)),interpolation=cv2.INTER_CUBIC); y0,x0=round(3*fy),round(3*fx); b=b[y0:y0+h,x0:x0+w]; return (b-b.mean())/(b.std()+1e-6)
def save(n,a,q=93):
    a=np.clip(a,0,255); cv2.imwrite(T+n,a.astype('u1')[...,::-1],[1,q]); c=a.reshape(-1,3).mean(0)/255; AV[n]=[round(float(v),4) for v in np.where(c>.04045,((c+.055)/1.055)**2.4,c/12.92)]
def tread(N=768):
    a=noise(N,N,3,3,1)*.55+noise(N,N,10,12,2)*.45+noise(N,N,70,90,3)*.55; C=hx('#7f2e25')*(1+.050*a[...,None]); fl=noise(N,N,2.2,2.2,4); C=np.where((fl>2.2)[...,None],C*.72,C); C=np.where((fl<-2.35)[...,None],C*.6+hx('#b06a52')*.4,C); save('sa_tread.jpg',C)
def white(W=1024,H=512):
    Y,X=np.mgrid[0:H,0:W].astype('f4'); C=hx('#e9e5d8')*(1+.010*noise(H,W,3,120,11)+.008*noise(H,W,60,300,12))[...,None]; b=H/6.; q=np.abs((Y%b)-b/2)/(b/2); g=np.clip((q-.93)/.07,0,1)[...,None]; C=C*(1-.42*g**1.5); C=C*(1-.05*np.clip((np.abs((Y%b)-b*.08)<b*.03),0,1)[...,None]); save('sa_white.jpg',C)
def sign():
    from PIL import Image,ImageDraw,ImageFont
    L=['PURSER','DECK STORE','GENTLEMEN','LIBRARY','WAY TO UPPER DECKS','ENQUIRIES','DINING SALOON','CABINS F AND G']; W=H=1024; im=Image.new('RGB',(W,H),(238,234,221)); d=ImageDraw.Draw(im); F='/System/Library/Fonts/Supplemental/'; fn=next(f for f in(F+'Arial Narrow Bold.ttf',F+'Arial Bold.ttf') if os.path.exists(f))
    for i,t in enumerate(L):
        s=84; f=ImageFont.truetype(fn,s)
        while d.textlength(t,font=f)>455: s-=2; f=ImageFont.truetype(fn,s)
        x0,y0=(i%2)*512,(i//2)*128; b=f.getbbox(t); d.text((x0+256-d.textlength(t,font=f)/2,y0+64-(b[1]+b[3])/2),t,font=f,fill=(26,24,22))
    save('sa_sign.jpg',np.asarray(im).astype(float)); json.dump({t:[(i%2)/2,(i%2)/2+.5,1-(i//2+1)/8,1-(i//2)/8] for i,t in enumerate(L)},open(T+'sa_sign.json','w'))
def books():
    """twelve folders, 4 x 3: plain paper covers with a star, a ship's outline or lines of type"""
    W,H=1024,1024; C=np.zeros((H,W,3),'f4'); cw,ch=W//4,H//3; r=np.random.default_rng(5); pal=['#efe7d2','#e9dcc0','#d9c9a4','#7c2a26','#2d4457','#5e6b4a','#efe7d2','#c9b48a','#ece4d4','#e3d3ae','#44586a','#efe7d2']
    for i,p in enumerate(pal):
        x,y=(i%4)*cw,(i//4)*ch; c=hx(p); cell=np.ones((ch,cw,3),'f4')*c; ink=[float(v) for v in(hx('#2b2723') if c.mean()>140 else hx('#e8dcbc'))]; red=[float(v) for v in hx('#a3302a')]; cell=cv2.rectangle(cell.copy(),(10,10),(cw-11,ch-11),ink,2)
        if i%3==0: P=[(cw/2+(52 if j%2==0 else 21)*math.sin(j*math.pi/5),ch*.42-(52 if j%2==0 else 21)*math.cos(j*math.pi/5)) for j in range(10)]; cv2.fillPoly(cell,[np.int32(P)],red if c.mean()>140 else ink,cv2.LINE_AA)
        elif i%3==1:
            b=int(ch*.52); cv2.fillPoly(cell,[np.int32([(36,b-18),(cw-30,b-24),(cw-44,b+8),(48,b+8)])],ink,cv2.LINE_AA); [cv2.rectangle(cell,(q,b-70),(q+13,b-30),ink,-1) for q in(82,112,142,172)]; cv2.line(cell,(22,b+14),(cw-22,b+14),ink,2)
        else: [cv2.line(cell,(40,int(ch*.22)+k*17),(cw-40-int(r.integers(0,60)),int(ch*.22)+k*17),ink,2,cv2.LINE_AA) for k in range(9)]
        [cv2.line(cell,(int(cw*.5-w),int(ch*f)),(int(cw*.5+w),int(ch*f)),ink,k) for f,w,k in((.74,72,7),(.80,56,4),(.90,40,3))]; C[y:y+ch,x:x+cw]=cell*(1+.02*noise(ch,cw,30,30,40+i)[...,None])
    save('sa_books.jpg',C)
def urn(W=1100,H=300,S=3):
    """raised work, white is high. A low urn with flutes in the middle, a leaf rosette over it and long leaves running out to both sides"""
    w,h=W*S,H*S; M=np.zeros((h,w),'f4'); Y,X=np.mgrid[0:h,0:w].astype('f4'); u=(X/w-.5)*2.2; v=(1-Y/h)*.6
    def blob(cx,cy,a,b,ang,z,k=2.2): c,s=math.cos(ang),math.sin(ang); p=((u-cx)*c+(v-cy)*s)/a; q=(-(u-cx)*s+(v-cy)*c)/b; r=np.clip(1-(p*p+q*q),0,1)**(1/k)*z; np.maximum(M,r,out=M)
    for sx in(-1,1):
        for i,(cx,cy,l,b,a) in enumerate([(.24,.30,.17,.055,.5),(.34,.18,.17,.05,-.25),(.42,.31,.16,.045,.25),(.55,.20,.16,.045,-.30),(.63,.27,.14,.038,.10),(.76,.18,.14,.034,-.22),(.84,.21,.11,.026,.0),(.95,.13,.11,.022,-.25)]):
            blob(sx*cx,cy,l,b,sx*a,.80); blob(sx*(cx+.10*math.cos(a)),cy+.10*math.sin(a)-.01,l*.35,b*.55,sx*(a-.8),.95); blob(sx*(cx-.05*math.cos(a)),cy-.05*math.sin(a)+.035,l*.42,b*.5,sx*(a+.9),.85)
        for k in range(3): blob(sx*(.20+.15*k),.06+.012*k,.10,.018,0.,.6)
    body=np.clip(1-(u/.155)**2-((v-.24)/.13)**2,0,1)**.5; body*=1+.10*np.cos(np.arcsin(np.clip(u/.16,-1,1))*14)*(v<.30); np.maximum(M,body*1.05,out=M); blob(0,.38,.19,.022,0,1.05); blob(0,.095,.085,.022,0,.95); blob(0,.13,.035,.05,0,.9)
    for a in np.linspace(-1.1,1.1,7): blob(.10*math.sin(a),.43+.055*math.cos(a),.075,.024,math.pi/2-a,.9)
    M=cv2.GaussianBlur(cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA),(0,0),4.2); M*=np.clip((.5*np.sqrt(np.clip(1-((np.arange(W)/W-.5)*2/1.03)**2,0,1))[None]+.06-(1-np.arange(H)/H)[:,None]*.6)/.03,0,1); cv2.imwrite(T+'sa_urn.png',(np.clip(M/1.08,0,1)*255).astype('u1'))
tread(); white(); sign(); books(); urn(); json.dump(AV,open(T+'sa_avg.json','w')); print(AV)
