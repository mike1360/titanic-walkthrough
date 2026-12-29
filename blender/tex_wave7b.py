"""Cloths, floors and tiles drawn again on 25 December 2026 (wave 7, helper B). One function per picture: tex_wave7b.py <name> [<name> ...]
Every new picture goes into tex/ and, as the page reads it, into web_next/public/tex/ (normal maps as .jpg); the old one is kept in keep/making/cloth/old/ first."""
import json,os,sys,cv2,shutil,numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); T=HERE+'/tex/'; W_=HERE+'/../web_next/public/tex/'; OLD=HERE+'/../keep/making/cloth/old/'; pi=np.pi; AA=cv2.LINE_AA
RGB=lambda h:np.array([int(h.lstrip('#')[i:i+2],16) for i in(0,2,4)],'f4')
# ---------------------------------------------------------------- writing
def _w(p,a,arg): t=p[:-4]+'.tmp'+p[-4:]; cv2.imwrite(t,a,arg); os.replace(t,p)
def put(n,a,q=92):
    """a: RGB 0..255 or grey; n: file name in tex/"""
    os.makedirs(OLD,exist_ok=True); g=n.replace('_n.png','_n.jpg')
    for d,f in((T,n),(W_,g)):
        if os.path.exists(d+f) and not os.path.exists(OLD+f): shutil.copy2(d+f,OLD+f)
    a=np.clip(a,0,255).round().astype('u1'); a=a if a.ndim==2 else a[...,::-1]; _w(T+n,a,[1,q] if n.endswith('.jpg') else [16,9]); _w(W_+g,a,[1,q]) if g.endswith('.jpg') else shutil.copy2(T+n,W_+n)
    print(n,a.shape[1::-1],os.path.getsize(W_+g)//1024,'KB')
def nmap(h,k):
    """normal map of a height field that repeats; k: how steep"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k/2; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k/2; l=np.sqrt(dx*dx+dy*dy+1); return np.dstack([(-dx/l*.5+.5)*255,(dy/l*.5+.5)*255,(1/l*.5+.5)*255])
def blur(a,s): p=int(4*s)+2; b=cv2.copyMakeBorder(a,p,p,p,p,cv2.BORDER_WRAP); return cv2.GaussianBlur(b,(0,0),s)[p:-p,p:-p]
def cloud(h,w,s,seed): r=np.random.default_rng(seed); a=blur(r.standard_normal((h,w)).astype('f4'),s); return a/a.std()
def mix(a,b,m): return a+(np.asarray(b,'f4')-a)*m[...,None]
# ---------------------------------------------------------------- drawing: feet, x to the right, y down, everything repeats
def crom(p,k=10,closed=False):
    p=np.asarray(p,float); q=np.r_[[p[-1]],p,p[:2]] if closed else np.r_[[2*p[0]-p[1]],p,[2*p[-1]-p[-2]]]; o=[]
    for a,b,c,d in zip(q,q[1:],q[2:],q[3:]):
        for t in np.linspace(0,1,k,endpoint=False): o.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.array(o if closed else o+[p[-1]])
def stroke(p,w):
    """outline of a line whose width runs through the values w"""
    p=np.asarray(p,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; w=np.interp(s/s[-1],np.linspace(0,1,len(w)),w)/2; d=np.gradient(p,axis=0); n=np.c_[-d[:,1],d[:,0]]/np.maximum(np.linalg.norm(d,axis=1),1e-9)[:,None]; return np.r_[p+n*w[:,None],(p-n*w[:,None])[::-1]]
def ell(x,y,a,b=None,ang=0.,n=40): t=np.linspace(0,2*pi,n,endpoint=False); q=np.c_[a*np.cos(t),(b or a)*np.sin(t)]; c,s=np.cos(ang),np.sin(ang); return q@np.array([[c,s],[-s,c]])+[x,y]
def leafp(x,y,x1,y1,w,bend=0.,p=.8,mid=.45,n=22):
    """a leaf from its foot to its tip; w: width, bend: how far its middle lies to the side"""
    a=np.array([x,y],float); b=np.array([x1,y1],float); d=b-a; m=np.array([-d[1],d[0]]); t=np.linspace(0,1,n)[:,None]; c=a+d*t+m*bend*4*t*(1-t); u=np.linspace(0,1,n); g=np.log(.5)/np.log(mid); return stroke(c,w*np.sin(pi*u**g)**p)
class Ink:
    """a picture of w by h feet with k points to the foot, drawn S times finer"""
    def __init__(s,w,h,k,S=4): s.w,s.h,s.k,s.S=w,h,k,S; s.a=np.zeros((int(round(h*k*S)),int(round(w*k*S))),'u1')
    def fill(s,q,v=255):
        q=np.asarray(q,float); x0,y0=q.min(0); x1,y1=q.max(0); f=s.k*s.S
        for i in range(int(np.floor(x0/s.w)),int(np.floor(x1/s.w))+1):
            for j in range(int(np.floor(y0/s.h)),int(np.floor(y1/s.h))+1): cv2.fillPoly(s.a,[np.int32(np.round((q-[i*s.w,j*s.h])*f*16-8))],v,cv2.LINE_8,4)
        return s
    def line(s,p,w,v=255): return s.fill(stroke(p,w if hasattr(w,'__len__') else [w,w]),v)
    def out(s,W=None,H=None): return cv2.resize(s.a,(W or s.a.shape[1]//s.S,H or s.a.shape[0]//s.S),interpolation=cv2.INTER_AREA).astype('f4')/255
# ================================================================ 7: the dark cover of third class
def cover2_ink():
    """the drawing: one repeat, 1.15 ft across the berth by 1.725 ft along it, head at the top. Read from Byron's photograph of Olympic's third class cabin with the two near corners of the covers laid flat:
    the frame of broad band with its notch and its step, the two thin stems and the cup of leaves beside it, the scroll, the lily over the frame, the sprays with their hanging leaves and the four lobed flower. What fills the part nobody sees (y .85 to 1.05, and the lower half of the frame) is ours."""
    a=Ink(1.15,1.725,890,2); c=.575
    # the frame, the same on both sides
    for s in(1,-1):
        X=lambda q:[(c+s*(x-c),y) for x,y in q]
        a.line(X([(.603,.200),(.690,.232),(.800,.274),(.880,.310)]),[.050,.050,.048,.048]); a.line(X([(.878,.292),(.880,.40),(.879,.50),(.868,.565),(.846,.590)]),[.052,.052,.054,.056,.030]); a.line(X([(.880,.545),(.820,.548),(.800,.525)]),[.045,.05,.036]); a.line(X([(.806,.520),(.801,.60),(.789,.680),(.752,.745)]),[.048,.052,.050,.042])
        a.line(X([(.612,.196),(.615,.250),(.600,.302),(.575,.316)]),[.05,.05,.046,.040]); a.line(X([(.768,.722),(.700,.752),(.625,.768),(.575,.790)]),[.046,.046,.040,.034])
    # what fills it: a flower with rows of small dots round it
    for k in range(8): t=k*pi/4; a.fill(leafp(c+.030*np.cos(t),.520+.030*np.sin(t),c+.100*np.cos(t),.520+.100*np.sin(t),.042,p=.7,mid=.62))
    a.fill(ell(c,.520,.018))
    for r,n,z in((.145,14,.0125),(.186,18,.0115)):
        for k in range(n):
            t=2*pi*(k+.5*(r>.15))/n; x,y=c+r*1.10*np.cos(t),.520+r*.98*np.sin(t)
            if y>.385 or abs(x-c)>.075: a.fill(ell(x,y,z))
    for s in(1,-1):
        for x,y in((.215,.10),(.236,-.06),(.170,-.140),(.10,-.150)): a.fill(ell(c+s*x,.505+y,.011))
        a.fill(leafp(c+s*.05,.690,c+s*.150,.655,.036,s*.15)); a.fill(leafp(c+s*.04,.715,c+s*.110,.722,.026,s*.1))
    # right of the frame: two stems that end in a cup of leaves
    a.line(crom([(.952,.290),(.950,.42),(.946,.54),(.930,.640),(.905,.695)]),[.012,.017,.017,.015,.012]); a.line(crom([(.994,.330),(.990,.43),(1.000,.52),(.990,.600),(.972,.655)]),[.011,.015,.016,.020,.015])
    a.line(crom([(.866,.625),(.862,.680),(.880,.728),(.915,.752),(.958,.735),(.985,.690),(.988,.650)]),[.016,.022,.040,.056,.052,.036,.010]); a.fill(leafp(.880,.850,1.006,.705,.060,-.12,mid=.5)); a.fill(leafp(.800,.735,.905,.835,.050,.14))
    a.fill(leafp(.958,.285,.948,.195,.018,.06)); a.fill(leafp(1.022,.268,.998,.170,.022,-.06))
    # left of the frame: one thin line, a bud, tendrils
    a.line(crom([(.188,.285),(.186,.40),(.190,.52),(.205,.625),(.240,.700)]),[.011,.015,.015,.013,.010]); a.fill(leafp(.140,.300,.152,.205,.020,.05)); a.fill(ell(.302,.105,.021,.032,.25)); a.line(crom([(.292,.132),(.268,.170),(.232,.205)]),[.012,.010,.008]); a.fill(leafp(.262,.180,.225,.120,.020,-.1))
    a.line(crom([(.240,.700),(.268,.760),(.270,.850),(.235,.935),(.180,.985)]),[.012,.014,.016,.016,.012]); a.fill(leafp(.262,.775,.150,.735,.050,.14)); a.fill(leafp(.272,.830,.372,.800,.046,-.12)); a.fill(leafp(.262,.885,.125,.870,.054,.10)); a.fill(leafp(.255,.900,.345,.955,.044,.12))
    # the scroll over its right shoulder
    a.line(crom([(.655,.025),(.688,.090),(.735,.145),(.795,.190),(.850,.208),(.892,.196),(.897,.155),(.878,.128)]),[.010,.020,.026,.028,.026,.024,.020,.010]); a.fill(ell(.838,.140,.020,.028,.3)); a.fill(leafp(.742,.150,.700,.200,.022,.1))
    # the lily over the frame
    for x,y,x1,y1,w,b in((.600,-.020,.650,.182,.082,-.05),(.585,-.020,.500,.150,.072,.06),(.575,-.050,.425,.030,.064,.10),(.615,-.050,.735,-.010,.066,-.10),(.600,-.080,.700,-.175,.070,.10),(.575,-.080,.505,-.160,.050,-.06)): a.fill(leafp(x,y,x1,y1,w,b,p=.62,mid=.55))
    a.fill(ell(.594,-.050,.033),0); a.fill(ell(.594,-.050,.021))
    # the spray: a stem goes up from the lily, with hanging leaves on its left and the lobed flower on its right
    a.line(crom([(.560,1.570),(.528,1.470),(.492,1.372),(.520,1.270),(.560,1.190),(.590,1.105)]),[.018,.018,.016,.016,.016,.012])
    a.fill(leafp(.496,1.385,.352,1.672,.072,.07,p=.75,mid=.55)); a.line(crom([(.492,1.380),(.470,1.50),(.455,1.60),(.450,1.688)]),[.010,.013,.013,.008]); a.fill(leafp(.512,1.430,.560,1.540,.026,-.06)); a.fill(leafp(.548,1.200,.440,1.372,.044,.05)); a.fill(leafp(.556,1.255,.532,1.372,.028,-.05))
    a.line(crom([(.545,1.400),(.610,1.340),(.660,1.290)]),[.012,.012,.012])
    for k in range(4): t=pi/4+k*pi/2+.12; a.fill(ell(.678+.046*np.cos(t),1.240+.046*np.sin(t),.042,.040))
    a.fill(ell(.678,1.240,.020),0); a.fill(ell(.678,1.240,.010))
    a.line(crom([(.575,1.560),(.640,1.545),(.700,1.500),(.780,1.40),(.850,1.27),(.900,1.13)]),[.014,.014,.014,.014,.013,.010])
    a.fill(leafp(.868,1.095,.640,1.420,.058,.05,p=.6,mid=.5)); a.fill(leafp(.900,1.110,.632,1.522,.078,-.05,p=.6,mid=.42)); a.line(crom([(.798,1.275),(.806,1.37),(.794,1.470)]),[.010,.015,.010]); a.line(crom([(.862,1.340),(.868,1.43),(.846,1.520)]),[.012,.018,.012])
    # a second flower at the side, its petals hanging
    for x1,y1,w in((.935,1.245,.044),(1.000,1.290,.042),(1.075,1.270,.044),(1.130,1.185,.040),(1.150,1.090,.036)): a.fill(leafp(1.045,1.075,x1,y1,w,.04,p=.62,mid=.6))
    a.fill(ell(1.045,1.068,.034,.026)); a.line(crom([(1.040,1.050),(1.010,.985),(.985,.915),(.960,.850)]),[.014,.014,.013,.012]); a.fill(leafp(1.010,.985,1.110,.930,.040,-.12)); a.fill(leafp(.992,.930,.905,.950,.036,.14))
    # stems and leaves that tie the rows together
    a.line(crom([(1.075,1.270),(1.090,1.38),(1.060,1.50),(1.075,1.62),(1.110,1.725),(1.100,1.830)]),[.010,.015,.016,.015,.014,.010]); a.fill(leafp(1.085,1.360,1.190,1.420,.050,.12)); a.fill(leafp(1.066,1.470,.955,1.500,.050,-.12)); a.fill(leafp(1.064,1.560,1.180,1.590,.048,.12)); a.fill(leafp(1.082,1.640,.960,1.650,.046,-.12)); a.fill(leafp(1.104,1.700,1.205,1.665,.040,-.10)); a.line(crom([(1.062,1.500),(.985,1.560),(.925,1.560),(.900,1.600),(.925,1.632),(.950,1.612)]),[.008,.014,.018,.020,.018,.010])
    a.line(crom([(.180,.985),(.215,1.065),(.290,1.110),(.360,1.090),(.375,1.035),(.335,1.010),(.310,1.040)]),[.012,.020,.026,.028,.026,.020,.010]); a.fill(ell(.322,1.055,.012)); a.fill(leafp(.215,1.060,.150,1.140,.044,-.10)); a.line(crom([(.290,1.108),(.330,1.190),(.310,1.290),(.250,1.370),(.220,1.460),(.250,1.560)]),[.010,.015,.016,.016,.015,.010]); a.fill(leafp(.328,1.180,.420,1.150,.044,-.10)); a.fill(leafp(.318,1.260,.205,1.235,.048,.12)); a.fill(leafp(.280,1.330,.385,1.330,.046,.10)); a.fill(leafp(.235,1.400,.135,1.350,.046,.10)); a.fill(leafp(.222,1.480,.320,1.500,.044,.10)); a.fill(leafp(.232,1.530,.140,1.560,.042,-.10))
    a.fill(leafp(.575,.880,.640,1.000,.050,-.10)); a.fill(leafp(.575,.880,.510,1.000,.050,.10)); a.fill(leafp(.575,.850,.575,1.010,.046)); a.line(crom([(.575,.795),(.575,.850),(.575,.900)]),[.016,.018,.012]); a.fill(leafp(.575,.860,.690,.900,.044,-.12)); a.fill(leafp(.575,.860,.460,.900,.044,.12)); a.line(crom([(.690,.900),(.760,.930),(.830,.925),(.850,.985),(.810,1.030),(.770,1.005)]),[.010,.016,.020,.022,.020,.010]); a.fill(ell(.795,.985,.012)); a.line(crom([(.460,.900),(.420,.935),(.400,.985)]),[.012,.012,.008])
    return a
def cover2():
    a=cover2_ink(); W,H=1024,1536; cx,cy=4,3; m=a.out(W//cx,H//cy); m=(m>.5).astype('f4')   # one thread of the figure is 4 points wide and 3 high: about 18 and 25 to the inch
    r=np.random.default_rng(71); F=np.kron(m,np.ones((cy,cx),'f4')); y,x=np.mgrid[0:H,0:W].astype('f4')
    row=(y//cy).astype(int); col=(x//cx).astype(int); fx=(x%cx+.5)/cx; fy=(y%cy+.5)/cy
    weft=np.cos((fy-.5)*pi)**.7*(.80+.20*np.cos((fx-.5+((row%2)*.5))*2*pi))                                    # figure: soft thick weft lying in rows
    warp=np.cos((fx-.5)*pi)**.7*(.72+.28*np.cos((fy-.5+((col%2)*.5))*2*pi)); h=np.where(F>.5,.34+.66*weft,.62*warp)   # ground: the dark warp over it, a little deeper
    thr=1+.055*r.standard_normal((H//cy,1)).astype('f4')[row[:,0]]*F+.05*r.standard_normal((1,W//cx)).astype('f4')[:,col[0]]*(1-F)+.05*np.kron(r.standard_normal((H//cy,W//cx)).astype('f4'),np.ones((cy,cx),'f4'))
    g=RGB('#742a2c'); f=RGB('#c3a97c'); peep=np.where(F>.5,(1-weft)*.42,0); c=mix(np.ones((H,W,3),'f4')*f,g*.80,peep); c=c*F[...,None]+(g*(.74+.36*warp)[...,None])*(1-F[...,None]); c*=(thr*(1+.018*cloud(H,W,60,72)))[...,None]
    e=np.clip(blur(F,2.2)-F,0,1); c*=(1-.20*e)[...,None]; put('fs_cover2.jpg',c); put('fs_cover2_n.png',nmap(blur(h+.55*blur(F,1.6),.7),1.5))
# ================================================================ 2: floor of the cooling room
def lobetile(N,S=4,w=2.126):
    """nine inch tiles set cornerwise, two cells of 1.063 ft to the picture. Each tile: four round lobes towards its corners, in the middle a four pointed star with a dot; light on dark and dark on light by turns.
    Sizes and place are measured in the photograph of Titanic's own room (Commons SFA022806845, camera COOL in research/photoset.py): the floor laid flat, all visible tiles taken together, the brightness fitted from the image itself.
    Lobes .39 off the middle and .42 in radius, star .65 long, dot .10, in half sides of a tile. The figure agrees with the photograph by .50; the framed cross of the second class halls by .33, the old drawing (lobes to the sides) by .14. White Star's colour picture of Olympic's room has the same figure."""
    M=N*S; ax=np.float32(w)*(np.arange(M,dtype='f4')+.5)/M; X,Y=np.meshgrid(ax,ax[::-1]); d=w/2; p=(X+Y)/d+.4612; q=(Y-X)/d-.7144; i,j=np.floor(p),np.floor(q); a,b=2*(p-i)-1,2*(q-j)-1; odd=((i+j)%2).astype(int); A,B=abs(a),abs(b); m,r=np.minimum(A,B),np.maximum(A,B)
    four=(np.hypot(A-.39,B-.39)<.42)|((A<.39)&(B<.39)); u,v=(A+B)/2**.5,abs(A-B)/2**.5; star=(v<.34*np.clip(1-u/.65,0,1)**1.6)|(np.hypot(a,b)<.20); dot=np.hypot(a,b)<.10
    fig=(four&~star)|dot; light=fig^(odd==0); edge=(1-r)*w/2/2**.5/2*12   # inches to the joint
    return light,edge.astype('f4'),((i%2)*2+(j%2)).astype(int)*2+fig,(i,j)
def cool():
    N=1024; S=4; light,edge,piece,(i,j)=lobetile(N,S); D=lambda x:cv2.resize(np.asarray(x,'f4'),(N,N),interpolation=cv2.INTER_AREA); L=D(light); r=np.random.default_rng(23)
    tone=r.normal(0,.022,16)[(((i%2)*2+(j%2)).astype(int)*2+light)]; pa,da=RGB('#76899f'),RGB('#243a62')
    c=mix(np.ones((N,N,3),'f4')*da,pa,L); c*=(1+D(tone)+.012*cloud(N,N,3,24)+.016*cloud(N,N,26,25)+.012*cloud(N,N,.7,26))[...,None]
    g=np.exp(-(edge/.030)**2); G=D(g); c=mix(c,RGB('#3a4350'),G*.62); e=np.clip(1-abs(L*2-1),0,1); c*=(1-.10*e)[...,None]; put('tb_floor.jpg',c,93)
    tx=r.normal(0,.55,8)[((i%4)*2+(j%2)).astype(int)%8]; ty=r.normal(0,.55,8)[((i%2)+(j%4)*2).astype(int)%8]; h=-3.2*G+1.1*D(1-np.exp(-(edge/.10)**2))+.10*cloud(N,N,20,27)*3+.05*cloud(N,N,2.2,28)
    n=nmap(h,.42)
    for q,t in((0,tx),(1,ty)): n[...,q]+=D(t)*2.2*(1-G)
    put('tb_floor_n.png',n)
# ================================================================ 6: flowered cotton of the first class cabins
class Paint:
    """colours laid one over the other, feet, y down, repeats at the edges"""
    def __init__(s,w,h,k,S,ground): s.w,s.h,s.f=w,h,k*S; s.S=S; s.a=np.empty((int(round(h*s.f)),int(round(w*s.f)),3),'u1'); s.a[:]=RGB(ground)
    def fill(s,q,c):
        q=np.asarray(q,float); x0,y0=q.min(0); x1,y1=q.max(0); c=tuple(int(v) for v in(RGB(c) if isinstance(c,str) else c))
        for i in range(int(np.floor(x0/s.w)),int(np.floor(x1/s.w))+1):
            for j in range(int(np.floor(y0/s.h)),int(np.floor(y1/s.h))+1): cv2.fillPoly(s.a,[np.int32(np.round((q-[i*s.w,j*s.h])*s.f*16-8))],c,cv2.LINE_8,4)
    def line(s,p,w,c): s.fill(stroke(p,w if hasattr(w,'__len__') else [w,w]),c)
    def out(s): return cv2.resize(s.a,(s.a.shape[1]//s.S,s.a.shape[0]//s.S),interpolation=cv2.INTER_AREA).astype('f4')
def grow(q,d):   # the outline pushed out by d
    q=np.asarray(q,float); t=np.roll(q,-1,0)-np.roll(q,1,0); n=np.c_[t[:,1],-t[:,0]]/np.maximum(np.linalg.norm(t,axis=1),1e-9)[:,None]; A=np.sum(q[:,0]*np.roll(q[:,1],-1)-np.roll(q[:,0],-1)*q[:,1]); return q+n*d*(1 if A>0 else -1)
class Turned:
    """a flower seen a little from the side: pressed flat along one direction, its heart moved towards the far edge"""
    def __init__(s,P,x,y,r,a,sq,off): s.P=P; s.c=np.array([x,y]); s.r=r; s.R=np.array([[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]); s.sq=sq; s.off=off
    def m(s,q): d=(np.asarray(q,float)-s.c)@s.R.T; e=np.linalg.norm(d,axis=1)/s.r; d[:,1]=d[:,1]*s.sq-s.off*s.r*np.clip(1-e,0,1); return d@s.R+s.c
    def fill(s,q,c): s.P.fill(s.m(q),c)
    def line(s,p,w,c): s.fill(stroke(p,w if hasattr(w,'__len__') else [w,w]),c)
class Garden:
    def __init__(s,P,seed): s.P=P; s.r=np.random.default_rng(seed)
    def leaf(s,x,y,a,l,w,tone,bend=0.,rim=None,teeth=7):
        """a rose leaf: one half lighter, midrib and side veins left pale"""
        d=np.array([np.cos(a),np.sin(a)]); m=np.array([-d[1],d[0]]); t=np.linspace(0,1,64); c=np.array([x,y])+np.outer(t*l,d)+np.outer(4*bend*l*t*(1-t),m); u=np.gradient(c,axis=0); n=np.c_[-u[:,1],u[:,0]]/np.linalg.norm(u,axis=1)[:,None]; h=w/2*np.sin(pi*t**.80)**.78*(1+.085*(1-2*((t*teeth)%1))*(t<.93)); A,B=c+n*h[:,None],c-n*h[:,None]; q=np.r_[A,B[::-1]]; dk,lt,vn=tone
        if rim: s.P.fill(grow(q,.0035),rim)
        s.P.fill(q,dk); s.P.fill(np.r_[A*.97+c*.03,c[::-1]],lt); s.P.line(c[:58],[.0042,.0012],vn)
        for k in range(1,5):
            i=int(64*(.12+.165*k)); [s.P.line([c[i],c[min(i+6,63)]*.35+(c+g*n*h[:,None])[min(i+9,63)]*.65],[.0021,.0009],vn) for g in(1,-1)]
    def spray(s,x,y,a,l,n,tone,bend=0.,w=.30,size=1.):
        """a twig with pairs of narrow pointed leaves and one at its tip: the dark feathery marks of the journal's Fig. 110"""
        t=np.linspace(0,1,24); g=a+bend*(t-.0); c=np.array([x,y])+np.c_[np.r_[0,np.cumsum(np.cos(g[1:]))],np.r_[0,np.cumsum(np.sin(g[1:]))]]*l/23; s.P.line(c,[.0075,.0035],tone[0]); L=l*.46*size; o=[]
        for k in range(n):
            i=int(23*(.20+.66*k/max(1,n-1))); q=L*(1-.10*abs(2*k/max(1,n-1)-.9))
            for h in(1,-1): z=g[i]+h*(1.02-.34*k/max(1,n-1)); o.append((c[i],z,q,.12*h))
        o.append((c[-1],g[-1],L*1.05,0.))
        for p,z,q,b in o:
            d=np.array([np.cos(z),np.sin(z)]); e=p+d*q; s.P.fill(leafp(*p,*e,q*w,b,p=.92,mid=.44),tone[0]); s.P.fill(leafp(*(p+d*q*.10),*(p+d*q*.94),q*w*.42,b+.11,p=.95,mid=.44),tone[1]); s.P.line([p+d*q*.06,p+d*q*.45+np.array([-d[1],d[0]])*b*q*.98,p+d*q*.86+np.array([-d[1],d[0]])*b*q*.48],[.0022,.0018,.0008],tone[2])
    def gap(s,ground,lum=165,k=8):
        """the middle of the largest hole between leaves and flowers, and how far it is from the next of them"""
        q=s.P.a[k//2::k*2,k//2::k*2].astype('i4').mean(2); m=np.tile((q>=lum).astype('u1'),(3,3)); d=cv2.distanceTransform(m,cv2.DIST_L2,5); h,w=q.shape; d=d[h:2*h,w:2*w]; i=np.unravel_index(d.argmax(),d.shape); u=2*k/s.P.f; return (i[1]+.5)*u,(i[0]+.5)*u,d.max()*u
    def petal(s,x,y,a,r0,l,w,cols,seed,line,notch=.10,hatch=5):
        """a petal from r0 to r0+l off the middle: light at the edge, darker to its foot, fine lines as an engraver puts them"""
        r=np.random.default_rng(seed); t=np.linspace(-1,1,34); edge=(1-abs(t)**3.0)**.5*(1-notch*np.exp(-(t/.22)**2))*(1+.035*np.sin(t*7+r.random()*6)); d=np.array([np.cos(a),np.sin(a)]); m=np.array([-d[1],d[0]]); o=np.array([x,y])+d*r0
        Q=lambda k,wd:np.array([o+d*l*e*k+m*tt*w/2*wd*(.42+.58*min(1.,e*k*1.25)) for tt,e in zip(t,edge)]); base=[o-m*w*.17,o+m*w*.17]
        q=np.r_[Q(1,1),base[::-1]]; s.P.fill(grow(q,.0026),line); s.P.fill(q,cols[0]); s.P.fill(np.r_[Q(.78,.90),base[::-1]],cols[1]); s.P.fill(np.r_[Q(.50,.74),base[::-1]],cols[2])
        for k in range(hatch): u=(k+.5)/hatch*2-1; e=.60+.22*r.random(); s.P.line([o+d*l*.40+m*u*w*.22,o+d*l*e*(1-.25*u*u)+m*u*w*.36],[.0030,.0009],cols[2 if k%2 else 3])
    def rose(s,x,y,r,a,cols,rim):
        L,M_,D,X=cols[1:5]; k=int(1e4*(x+y))
        t=np.linspace(0,2*pi,90,endpoint=False); s.P.fill(np.c_[x+r*.99*np.cos(t)*(1+.05*np.cos(7*(t-a))),y+r*.99*np.sin(t)*(1+.05*np.cos(7*(t-a)))],rim)
        for n,r0,l,w,c,off in((7,.34,.70,.86,(cols[0],L,M_,D),0.),(6,.20,.58,.72,(L,M_,D,X),.5),(5,.07,.44,.52,(L,M_,D,X),.2)):
            for i in range(n): s.petal(x,y,a+(i+off)*2*pi/n+.10*np.sin(3*i+k),r0*r,l*r,w*r,c,k+i*7+n,D if n>5 else X)
        s.P.fill(ell(x,y,.22*r),X)
        for i in range(4): g=a+i*1.75; z=np.linspace(g,g+1.9,14); q=.17*r-.032*r*i; s.P.line(np.c_[x+q*np.cos(z),y+q*np.sin(z)],[.004*r/.15,.030*r,.004*r/.15],(L if i%2 else M_))
    def open(s,x,y,r,a,cols,rim,heart=('#8a6a2c','#d9b765')):
        L,M_,D,X=cols[1:5]; k=int(1e4*(x-y+3)); t=np.linspace(0,2*pi,90,endpoint=False); s.P.fill(np.c_[x+r*.98*np.cos(t)*(1+.06*np.cos(6*(t-a)+pi)),y+r*.98*np.sin(t)*(1+.06*np.cos(6*(t-a)+pi))],rim)
        for n,r0,l,w,c,off in((6,.16,.87,1.02,(cols[0],L,M_,D),.5),(5,.08,.70,.86,(L,M_,D,X),0.)):
            for i in range(n): s.petal(x,y,a+(i+off)*2*pi/n+.08*np.sin(4*i+k),r0*r,l*r,w*r,c,k+i*5+n,D,notch=.16,hatch=7)
        s.P.fill(ell(x,y,.19*r),X); s.P.fill(ell(x,y,.13*r),heart[0])
        for i in range(16): g=i*2.4; q=(.05+.022*(i%8))*r*1.05; s.P.fill(ell(x+q*np.cos(g),y+q*np.sin(g),.017*r+.0012),heart[1])
    def bud(s,x,y,a,l,cols,green):
        d=np.array([np.cos(a),np.sin(a)]); m=np.array([-d[1],d[0]]); o=np.array([x,y]); s.P.fill(leafp(*o,*(o+d*l),l*.62,p=.62,mid=.42),cols[2]); s.P.fill(leafp(*(o+m*l*.05),*(o+d*l*.96+m*l*.05),l*.34,.10,p=.7,mid=.45),cols[1]); s.P.fill(leafp(*(o-m*l*.10),*(o+d*l*.86-m*l*.12),l*.14,-.14),cols[3])
        for g in(-.62,0.,.62): e=o+l*.62*np.array([np.cos(a+g),np.sin(a+g)]); s.P.fill(leafp(*(o-d*l*.10),*e,l*.17,.2*np.sign(g)),green[0])
def cret():
    """printed cotton, 1.5 ft to a repeat. What the pictures give: Father Browne's A-37 on Titanic a dense cloth, rather dark, pale flowers of three to four inches close together among dark leaves; The Shipbuilder, Fig. 110 (C 117) full flowers of three and a half inches, fans of dark pointed leaves an inch and a half to two inches long, hardly any ground left. The kinds of flower and all colours are ours."""
    P=Paint(1.5,1.5,1024/1.5,4,'#cfc09a'); g=Garden(P,31); r=g.r
    DK=('#2c3a27','#435433','#8c9770'); MD=('#4f5f39','#6d7b4c','#a9ad80'); PL=('#96956f','#a7a47e','#beb58f'); SH=('#7f8460','#8f9169','#aba680'); ROSE=('#e6cbb4','#d3a08f','#b96d6a','#93434c','#64242f'); PINK=('#ebd9bf','#dcb9a1','#c79080','#a86260','#7a3a45'); DEEP=('#dba99a','#bf7672','#9d4c53','#752f3b','#4f1c27')
    B=[('rose',.35,.33,.172,.3,ROSE,.86,.16),('open',1.10,1.08,.172,.9,PINK,.88,.12),('rose',1.02,.345,.142,1.2,PINK,.84,.18),('open',.27,1.075,.140,.2,DEEP,.86,.14),('rose',.69,.725,.126,2.1,ROSE,.84,.16),('open',1.395,.70,.116,.5,ROSE,.82,.14),('rose',.675,1.375,.112,.7,PINK,.84,.18),('open',.700,.090,.092,1.4,ROSE,.80,.14),('rose',1.385,1.425,.108,2.6,DEEP,.84,.16),('open',.985,.690,.080,.2,PINK,.80,.14),('rose',.045,.715,.092,1.0,DEEP,.82,.16),('open',1.415,.205,.086,.8,PINK,.82,.14)]
    for i in range(210): g.leaf(*(r.random(2)*1.5),r.random()*2*pi,.12+.08*r.random(),.050+.022*r.random(),PL if r.random()<.55 else SH,.14*(r.random()-.5))
    # stems that carry the flowers from one to the next
    for p in(((.35,.33),(.20,.55),(.27,.80),(.27,1.07),(.18,1.32),(.30,1.55),(.35,1.83)),((1.10,1.08),(1.26,1.26),(1.18,1.50),(1.02,1.70),(1.02,1.845)),((1.02,.345),(1.14,.55),(1.05,.80),(1.10,1.08)),((.69,.725),(.60,.98),(.72,1.18),(.675,1.375),(.70,1.59)),((.70,.09),(.80,.30),(.66,.50),(.69,.725)),((1.395,.70),(1.50,.92),(1.40,1.20),(1.385,1.425),(1.46,1.60),(1.415,1.705)),((1.415,.205),(1.33,.45),(1.395,.70))): P.line(crom(p,16),[.013,.011,.010,.011],'#4d3d2a')
    # twigs that spread from under every flower, then more wherever the ground still lies open
    T3=lambda:(DK,DK,MD,DK,MD)[int(r.random()*5)]
    for kind,x,y,q,a,c,sq,of in B:
        n=int(5+q*22); st=r.random()*6
        for i in range(n): t=st+i*2*pi/n+.16*r.standard_normal(); g.spray(x+q*.50*np.cos(t),y+q*.50*np.sin(t),t+.20*r.standard_normal(),q*.50+.125+.05*r.random(),4,T3(),.9*(r.random()-.5))
    for i in range(140):
        x,y,d=g.gap('#cfc09a')
        if d<.036: break
        t=r.random()*2*pi; l=min(.20,max(.085,2.5*d)); g.spray(x-l*.55*np.cos(t),y-l*.55*np.sin(t),t,l,4 if l>.14 else 3,T3() if i%4 else PL,.9*(r.random()-.5),size=1.05)
    # small white sprays and buds
    for x,y,a in((.17,.60,-1.9),(.86,.55,1.2),(1.23,.62,-.3),(.47,.80,-2.4),(.92,.98,1.9),(.09,.90,.9),(.47,1.28,.2),(.88,1.18,-1.2),(1.22,.27,1.0),(.56,.21,-.6),(1.29,1.10,-.2),(.06,1.44,-1.4),(.56,.58,2.6),(1.18,1.47,1.1),(.82,.79,.4),(1.46,.47,-1.7)):
        for k in range(5):
            t=a+(k-2)*.42; l=.055+.030*((k*7)%3)/2; e=(x+l*np.cos(t),y+l*np.sin(t)); P.line([(x-.03*np.cos(a),y-.03*np.sin(a)),e],[.0050,.0030],'#4d3d2a')
            for j in range(5): z=t+j*2*pi/5; P.fill(ell(e[0]+.0118*np.cos(z),e[1]+.0118*np.sin(z),.0098),'#efe3c6')
            P.fill(ell(*e,.0062),'#b8893c')
    for x,y,a in((.53,.32,-.7),(.15,.22,3.7),(.90,.20,-2.3),(1.19,.41,.4),(.43,1.02,-.4),(.11,1.18,2.6),(1.30,.96,-1.0),(.92,1.22,2.6),(.58,.84,2.2),(.83,.66,-.5),(.80,1.32,-.9),(.55,1.36,3.3),(1.27,.72,3.1),(1.27,1.50,-2.6),(1.50,1.33,-1.2),(.79,.02,-.3)): g.bud(x,y,a,.075,ROSE if int(x*100)%2 else PINK,DK)
    for kind,x,y,q,a,c,sq,of in B:
        v=r.random()*2*pi; g.P=Turned(P,x,y,q,v,sq,of); getattr(g,kind)(x,y,q,a,c,'#2c3a27'); g.P=P
    c=P.out(); N=1024
    # cotton: threads run thick and thin, the print sits on them
    r=np.random.default_rng(5); y,x=np.mgrid[0:N,0:N]; th=np.sin(2*pi*x*341/N)*.5+.5; tv=np.sin(2*pi*y*293/N)*.5+.5; ck=np.where((x*341//N+y*293//N)%2>0,th,tv); sl=blur(r.standard_normal((N,N)).astype('f4'),.6)
    v=blur(np.repeat(r.standard_normal((N,1)).astype('f4'),N,1),.8)*.5+blur(np.repeat(r.standard_normal((1,N)).astype('f4'),N,0),.8)*.5; c=c*(1+.045*(ck-.5)+.030*v+.012*sl/sl.std())[...,None]; put('ff_cret.jpg',c,93)
# ================================================================ 9: lavatories of first class; 10: passages of first class
def flecks(N,seed,s,share):   # scattered grains about s points wide that cover this share of the ground
    a=cloud(N,N,s,seed); t=np.quantile(a,1-share); return np.clip((a-t)*2.2,0,1)
def oct_():
    """public lavatories: plain buff octagons of six inches and solid blue three inch squares, Villeroy & Boch, after the tiles that survive from Olympic's ladies' lavatory. 4 x 4 ft, 8 tiles each way"""
    N=1024; S=4; T=8; M=N*S; x=(np.arange(M,dtype='f4')+.5)/M*T; fx=x%1-.5; i=x.astype(int); A,B=abs(fx)[None],abs(fx)[:,None]; inch=6.; c=2.06/inch   # c: how much of each corner the square takes, along the side
    d8=np.minimum(.5-np.maximum(A,B),(1-c-(A+B))/2**.5)*inch; ds=((A+B)-(1-c))/2**.5*inch; sq=ds>0; e=np.where(sq,ds,d8)-.022; k=(i[:,None]*8+i[None])%64; g=np.floor(x+.5).astype(int)%T; ks=(g[:,None]*8+g[None])%64; r=np.random.default_rng(77); D=lambda q:cv2.resize(np.asarray(q,'f4'),(N,N),interpolation=cv2.INTER_AREA)
    tone=np.where(sq,r.normal(0,.030,64)[ks],r.normal(0,.020,64)[k]); warm=np.where(sq,0,r.normal(0,1,64)[k]); q=D(sq); buff,blue=RGB('#cebfab'),RGB('#64849f'); c_=mix(np.ones((N,N,3),'f4')*buff,blue,q); c_*=(1+D(tone)+.012*cloud(N,N,2.4,78)+.014*cloud(N,N,30,79))[...,None]; c_+=(D(warm)*1.6)[...,None]*np.array([1,.1,-1.2],'f4')
    pin=flecks(N,80,.75,.05); c_=mix(c_,RGB('#a4937c'),pin*(1-q)*.42); c_=mix(c_,RGB('#48667f'),pin*q*.40); j=D(np.clip(1-e/.030,0,1)); rim=D(np.exp(-np.clip(e,0,9)**2/.09**2)); c_*=(1-.085*rim)[...,None]; c_=mix(c_,RGB('#8f8678'),np.clip(j,0,1)*.86); put('sf_oct.jpg',c_,93)
def lino():
    """passages of first class: tiles of rubber and cork a foot wide with small darker squares at the corners, as in the gymnasium (one specialist's word). The shades are those the notes propose. 4 x 4 ft"""
    N=1024; S=4; M=N*S; x=(np.arange(M,dtype='f4')+.5)/M*4; fx=x-np.round(x); i=x.astype(int)%4; g=np.floor(x+.5).astype(int)%4; A,B=abs(fx)[None],abs(fx)[:,None]; h=.150; ds=(h-(A+B))/2**.5*12; sq=ds>0; r=np.random.default_rng(91); D=lambda q:cv2.resize(np.asarray(q,'f4'),(N,N),interpolation=cv2.INTER_AREA)
    e=np.where(sq,ds,np.minimum(np.minimum(A,B)*12,-ds)); tone=np.where(sq,r.normal(0,.030,16)[(g[:,None]*4+g[None])],r.normal(0,.016,16)[(i[:,None]*4+i[None])]); q=D(sq); c=mix(np.ones((N,N,3),'f4')*RGB('#d5cfbf'),RGB('#6a5c4f'),q); c*=(1+D(tone)+.010*cloud(N,N,40,92)+.013*cloud(N,N,6,93))[...,None]
    for sd,w,sh,col,cd,al in((94,.62,.120,'#bfae90','#84715e',.50),(95,.50,.060,'#a08a6b','#4f4338',.50),(96,.70,.080,'#e4decf','#7b6b5b',.50)): f=flecks(N,sd,w,sh); c=mix(c,RGB(col),f*(1-q)*al); c=mix(c,RGB(cd),f*q*al)   # grains of cork in the rubber
    j=D(np.clip(1-e/.026,0,1)); c=mix(c,RGB('#7d7365'),j*(.62-.25*q)); put('sf_lino.jpg',c,93)
def clino():
    """plain red-brown linoleum of the crew's offices and messes; the notes sampled #813F25 from the third class cabin floor in the company's picture; the picture is a little calmer, #703F2D, because the lamps of the rooms make it redder"""
    N=1024; a=cloud(N,N,90,31); b=cloud(N,N,22,32); r=np.random.default_rng(33); g=blur(r.standard_normal((N,N)).astype('f4'),.8); g/=g.std(); L=(RGB('#703f2d')/255.)**2.2; c=L*np.clip(1+.055*a+.045*b+.030*g,.5,1.6)[...,None]; c*=L.mean()/c.mean(); put('c_lino.jpg',np.clip(c,0,1)**(1/2.2)*255,90)
# ================================================================ 13: floor of the first class saloon
def turned(P,R):   # a polygon whose corner number i is rounded off by R[i]
    P=[np.array(p,float) for p in P]; o=[]
    for i,p in enumerate(P):
        r=R.get(i,0) if isinstance(R,dict) else R; a,b=P[i-1],P[(i+1)%len(P)]
        if not r: o.append(p); continue
        A=p+(a-p)*min(.5,r/np.linalg.norm(a-p)); B=p+(b-p)*min(.5,r/np.linalg.norm(b-p)); o+=[(1-t)**2*A+2*t*(1-t)*p+t*t*B for t in np.linspace(0,1,9)]
    return np.array(o)
def saloon():
    """linoleum of the first class saloon, 1.82 ft to a repeat, drawn from the middle of a panel (0,0) to the middle of a star (.5,.5) and mirrored. Read from the photograph of Olympic's saloon laid flat, all visible repeats averaged: the panels hold only a small diamond; the star with its four tulip shaped points sits in the eight pointed frame between them and has a small diamond in its heart. Colours after the pieces of Titanic's own floor on the sea bed"""
    W=1024; N=W*4; OUT=[(0,.410),(.036,.4375),(.186,.4375),(.200,.425),(.262,.362),(.262,.236),(.405,.236),(.4385,.205),(.4385,.078),(.383,.022),(.383,-.01)]
    IN=[(.336,-.01),(.336,.016),(.318,.022),(.285,.055),(.285,.112),(.312,.140),(.342,.140),(.342,.103),(.333,.094),(.333,.073),(.347,.064),(.358,.066),(.387,.097),(.387,.187),(.158,.187),(.122,.222),(.122,.283),(.155,.313),(.180,.310),(.180,.277),(.170,.255),(.177,.238),(.205,.236),(.212,.245),(.212,.345),(.162,.387),(.056,.387),(.026,.360),(.022,.348),(.052,.341),(.059,.328),(.049,.307),(.031,.308),(.020,.300),(.024,.281),(0,.262)]
    RI={2:.012,3:.034,4:.032,5:.012,8:.009,9:.012,10:.010,11:.010,15:.032,16:.034,17:.010,19:.012,20:.016,21:.010,22:.004,28:.006,29:.010,30:.012,31:.009,32:.007,33:.008,34:.008}; k=len(OUT)
    LN=[turned(OUT+IN,{i+k:r for i,r in RI.items()}),[(0,-.001),(.0300,-.001),(0,.0300)],turned([(.425,-.01),(.425,0),(.447,.022),(.480,.031),(.480,.118),(.500,.139),(.51,.139),(.51,-.01)],{2:.016}),[(-.01,.465),(0,.465),(.014,.478),(.100,.478),(.118,.496),(.118,.51),(-.01,.51)]]
    ST=[(.51,.245),(.5,.245),(.440,.298),(.325,.298),(.325,.402),(.232,.495),(.232,.51),(.51,.51)]
    up=np.r_[crom([(0,.2050),(-.0170,.1830),(-.0400,.1630),(-.0870,.1560)],10),crom([(-.0870,.1560),(-.0835,.1330),(-.0670,.1080),(-.0430,.0900),(-.0215,.0830)],10),[(-.0205,.0560)]]; side=np.r_[crom([(.2205,0),(.1960,.0225),(.1700,.0420),(.1480,.0530),(.1420,.0840)],10),crom([(.1420,.0840),(.1220,.0720),(.1050,.0480),(.0930,.0230)],10),[(.0830,.0190),(.0530,.0190)]]
    e=np.r_[up,[(-.0300,.0545),(-.0400,.0530),(-.0530,.0440),(-.0540,.0300)],[(-x,y) for x,y in side[::-1]]]; PT=np.r_[.5+e*[1,-1],[(.2795,.51),(.51,.51),(.51,.295)]]; HE=[(.51,.4665),(.5,.4665),(.4665,.5),(.4665,.51),(.51,.51)]
    def quarter(polys):
        m=np.zeros((N//2+8,N//2+8),'u1'); [cv2.fillPoly(m,[np.int32(np.round(np.asarray(p,float)*N*16))],255,cv2.LINE_8,4) for p in polys]; m=m[:N//2,:N//2]; t=np.block([[m[::-1,::-1],m[::-1]],[m[:,::-1],m]]); return cv2.resize(t,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255
    st=quarter([ST]); pt=np.clip(quarter([PT])-quarter([HE]),0,1)*st; red=np.maximum(quarter(LN),st-pt); ins=quarter([[(-.01,-.01),(.36,-.01),(.36,.04),(.41,.09),(.41,.21),(.24,.21),(.24,.355),(.19,.41),(-.01,.41)]])
    L=lambda h:(RGB(h)/255.)**2.2; cl=cloud(W,W,60,42); g=cloud(W,W,5.5,41); r=np.random.default_rng(3); f=blur(r.standard_normal((W,W)).astype('f4'),.8); f/=f.std()
    c=np.ones((W,W,3))*L('#34567C'); c=mix(c,np.ones((W,W,3))*L('#2C4A6E')*(1+.085*cl)[...,None],ins); c=mix(c,L('#8E3B2E'),red); c=mix(c,L('#C79A45'),pt); c*=(1+.045*f+.030*g)[...,None]; e=np.maximum(red,pt); e=blur(e.astype('f4'),1.); e=np.clip(4*e*(1-e),0,1)**3; c*=(1-.12*e)[...,None]; put('tf_lino.jpg',np.clip(c,0,1)**(1/2.2)*255,93)
# ================================================================ 19: tooled leather of the first class smoking room
def crisp(img,sig,ss,it,bl=.5):
    """sharpen a soft picture along its own lines: across a line, points on the bright side take their brightest neighbour and points on the dark side the darkest, until the edge stands"""
    H,W=img.shape; k=np.ones((3,3),'u1')
    for i in range(it): e=cv2.cornerEigenValsAndVecs(img,ss,3).reshape(H,W,3,2); x,y=e[:,:,1,0],e[:,:,1,1]; g=lambda a,b:cv2.Sobel(img,cv2.CV_32F,a,b,ksize=sig); v=x*x*g(2,0)+2*x*y*g(1,1)+y*y*g(0,2); img=img*(1-bl)+np.where(v<0,cv2.dilate(img,k),cv2.erode(img,k))*bl
    return img
def leaves():
    """the leaves and stems that stand out in the trace, as clean shapes: what they cover, and how light they are. Points of 1024 to a repeat"""
    N=1024; C,V=Ink(N,N,1,4),Ink(N,N,1,4)
    def leaf(P,w,dark=True,p=.75,mid=.5,rim=5.5):
        c=crom(P,14); d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; t=d/d[-1]; u=np.gradient(c,axis=0); m=np.c_[-u[:,1],u[:,0]]/np.linalg.norm(u,axis=1)[:,None]; h=w/2*np.sin(np.pi*np.clip(t**(np.log(.5)/np.log(mid)),0,1))**p; k=len(c)
        def out(g): h_=h+g; e=c[-1]-c[-2]; e/=np.linalg.norm(e); b=c[0]-c[1]; b/=np.linalg.norm(b); return np.r_[c+m*h_[:,None],[c[-1]+e*g],(c-m*h_[:,None])[::-1],[c[0]+b*g]]
        C.fill(out(rim),255); V.fill(out(rim),255*(.90 if dark else .10)); V.fill(out(0),255*(.06 if dark else .76)); V.line(c[int(k*.16):int(k*.80)],[4.,2.],255*(.26 if dark else .55))
    def stem(P,w): C.line(crom(P,14),[w*.5+3,w+6,w+6,w*.5+3],255); V.line(crom(P,14),[w*.5+3,w+6,w+6,w*.5+3],255*.10); V.line(crom(P,14),[w*.45,w,w,w*.45],255)
    leaf([(905,262),(935,312),(975,352),(1022,388)],58,p=.8); stem([(806,258),(850,298),(893,357),(945,398),(1010,414),(1052,408)],15); leaf([(350,432),(372,388),(430,350),(480,326),(510,282)],33); leaf([(792,878),(850,834),(908,793),(992,776)],26); leaf([(374,660),(404,608),(424,560),(474,506)],27)
    leaf([(556,130),(604,166),(660,204),(702,250)],26,False); leaf([(80,410),(126,446),(172,482),(218,528)],44,False,p=.7); leaf([(258,806),(296,832),(330,838),(362,850)],22,False); leaf([(5,-8),(35,22),(70,50),(98,84)],22,False); stem([(676,82),(730,52),(786,52),(830,78),(872,124)],14); stem([(204,302),(250,328),(300,352),(350,366),(392,346)],11); leaf([(816,404),(870,402),(906,432),(964,474)],22,False)
    leaf([(544,612),(560,640),(578,664),(598,688)],36,p=.62); leaf([(626,606),(660,632),(690,656),(722,690)],52,p=.6); leaf([(296,152),(322,168),(346,184),(368,212)],50,p=.6)
    return blur(C.out(N,N),1.3),blur(V.out(N,N),1.1)
def leather():
    """the figure is the trace of Rau's plate that tex_smoking.py laid flat and averaged over every repeat it could find (sm_leather_h.png, 128 = middle, light = caught by the lamps). Here its edges are drawn tight, the dark leaves and the ground go darker, the raised lines paler, as the plate shows them on the end of the settee, and the ground is stippled as if with a punch. Mean colour as before, a delicate green"""
    n=1024; K=3; h=cv2.imread('tex/sm_leather_h.png',0).astype('f4'); P=40; g=np.tile(h,(3,3))[n-P:2*n+P,n-P:2*n+P]; g=cv2.resize(g,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); q=crisp(g,13,15,14)[P*K:-P*K,P*K:-P*K]; q=cv2.resize(blur(q,1.1*K),(n,n),interpolation=cv2.INTER_AREA)
    t=(q-128)/48; t=t-.5*blur(t,26); t=t+.8*(t-blur(t,3.2)); o=(h-128)/48; rib=blur(o,.7)-blur(o,3.); rib/=rib.std(); k,v=leaves(); r_=np.argsort(np.argsort(t.ravel())).reshape(t.shape)/t.size     # every point's place in the order from dark to light
    a=r_*(1-.55*k)+v*.55*k; a=np.clip(a,0,1); r=np.random.default_rng(19); gr=cloud(n,n,1.3,20); wr=cloud(n,n,110,12)
    # the shares of dark and light as on the end of the settee in the plate: more than half of it dark, thin light lines
    y=np.interp(a,[0,.02,.10,.30,.50,.65,.80,.92,.98,1.],[.32,.36,.49,.74,1.,1.21,1.46,1.78,2.15,2.3])*(1+.035*rib)*(1+.03*wr+.02*gr); L=lambda q:(RGB(q)/255.)**2.2; w=np.clip((y-.3)/2.,0,1)[...,None]; c=(L('#7f957b')*(1-w)+L('#a3ae99')*w); c=c/c.mean(2,keepdims=True)*y[...,None]; want=((cv2.imread(OLD+'sm_leather.jpg')[...,::-1]/255.)**2.2).reshape(-1,3).mean(0); c*=want/c.reshape(-1,3).mean(0)
    H=blur(((a**1.15)+.030*rib+.012*gr).astype('f4'),.8); put('sm_leather.jpg',np.clip(c,0,1)**(1/2.2)*255,94); put('sm_leather_n.png',nmap(H,3.6)); y=c.mean(2); print('90:10',round(float(np.percentile(y,90)/np.percentile(y,10)),2))
# ================================================================ section 4 of the findings: the same drawings in another shade
def shades():
    """composition floor of the open space: so that it shows the red-brown #8A4630 of the notes under the lamps of the room (the picture itself is #784232). Pillows of the lounge: a clearer green, its lightness against the ribbon (2.2 to 1) lies within what Welch's plate shows, 1.8 to 2.9. Trellis of the palm court, tiles of the second class saloon and oak of the lounge stay: see the notes"""
    L=lambda h:(RGB(h)/255.)**2.2
    def to(n,pairs,calm=0):   # old shade -> new shade; a point between two old shades moves by a share of both. calm: how much of the large clouds is taken out
        f=(cv2.imread(OLD+n)[...,::-1]/255.)**2.2; h,w_=f.shape[:2]; g=cv2.GaussianBlur(np.tile(f.mean(2),(3,3)).astype('f4'),(0,0),30)[h:2*h,w_:2*w_]; f=f*((g.mean()/g)**calm)[...,None]; P=np.array([f.reshape(-1,3).mean(0) if x is None else L(x) for x,_ in pairs]); R=np.array([L(y) for _,y in pairs])/P; b=cv2.GaussianBlur(f.astype('f4'),(0,0),1.); d=((np.sqrt(b)[...,None,:]-np.sqrt(P))**2).sum(-1); w=1/(d+3e-4)**2; w/=w.sum(-1,keepdims=True); c=np.clip(f*(w@R),0,1)**(1/2.2)*255; put(n,c,92); return c
    c=to('g3_comp.jpg',[(None,'#784232')],.62); p='tex/g3_atlas.json'; D=json.load(open(p)); D['avg']['comp']=c.mean((0,1)).tolist(); json.dump(D,open(p+'.tmp','w')); os.replace(p+'.tmp',p)
    to('tf_locush.jpg',[('#86927b','#7a9a72'),('#afb496','#a9bd90'),('#d1d2af','#d1d2af')]); to('tf_cord_l.jpg',[('#74826a','#678a5e'),('#d0cfa8','#d0cfa8')])
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
