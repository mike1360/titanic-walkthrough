"""Second class smoking room on B Deck, y -358.7 to -394.7, with its bar and lavatory abaft it. z = 0 is B Deck.
No photograph of Titanic's own room is known. Shapes and places were measured in two photographs of Olympic's: Bedford Lemere, National Maritime Museum G10778 (looking to port) and Robert Welch H1502 (looking forward and to starboard).
Woods, leather and floor: The Shipbuilder, June 1911, p. 98: Louis Seize, panelling and dado of oak relieved with carving, furniture of oak in plain dark green morocco, linoleum tiles of special design. Joinery shared with the forward staircase (stair2f.py). Notes: research/rooms/smoke2.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
from collections import defaultdict
from types import SimpleNamespace as NS
pi=math.pi; t_=open('rooms/library2.py').read(); exec(t_[t_.index('# --- shared ---'):t_.index('# --- end shared ---')]); exec(open('tex_fix_soft.py').read())
T2=open('rooms/stair2f.py').read(); part=lambda a,b:T2[T2.index(a):T2.index(b)]
for q_ in(('# ---------------- materials','# ---------------- stairs. t: feet along'),('RAIL=[(','def ground('),('WR=[(0,2.40)','def rake('),('def post(','for k,(L,U,a,b,m,r) in enumerate(ST):\n    H='),('def words(','mir=lambda')): exec(part(*q_))
FLOOR='green'   # the tiles' colours are not on record. 'red' gives the other guess, nothing else changes
SA=json.load(open('tex/sk_avg.json')); LS=.6
mat('smfloor',tex=f'sk_floor_{FLOOR}.jpg',rough=.34,lm=True,bakecol=tuple(SA[f'sk_floor_{FLOOR}.jpg']),web=dict(k='stone',cut=2.5)); mat('morocco',tex='sk_leather.jpg',nrm='sk_leather_n.png',rough=.29,ns=.7,bakecol=tuple(SA['sk_leather.jpg']),web=dict(k='glaze',cut=1.7,sharp=62,env=2.1)); mat('smpipe',(.016,.029,.018),.4,web=dict(k='glaze',cut=9.)); mat('smnail',(.66,.47,.22),.28,1.,web=dict(k='metal',cut=9.))
mat('skrun',tex='sk_run.jpg',nrm='sk_run_n.png',rough=.44,ns=1.,bakecol=tuple(SA['sk_run.jpg']),web=V_(cut=3.)); mat('smpleat',tex='sk_pleat.jpg',nrm='sk_pleat_n.png',rough=.52,ns=.7,bakecol=tuple(SA['sk_pleat.jpg']),web=dict(k='linen',cut=.45,spp=700)); mat('smiron',(.035,.027,.020),.40,.55,web=dict(k='metal',cut=9.)); mat('smgril',(.27,.18,.095),.36,.85,web=dict(k='metal',cut=9.)); mat('smtop',tex='sk_top.jpg',rough=.33,bakecol=tuple(SA['sk_top.jpg']),web=V_(cut=9.)); mat('smcard',tex='sk_cards.jpg',rough=.5,two=True,bakecol=(.6,.55,.45),web=dict(k='linen',cut=9.)); mat('smlab',tex='sk_label.jpg',rough=.6,bakecol=tuple(SA['sk_label.jpg']),web=dict(k='linen',cut=9.))
mat('smgls',(.62,.70,.70),.05,web=dict(k='glass')); mat('smwat',(.50,.58,.57),.04,web=dict(k='glass')); mat('smwhi',(.34,.13,.022),.05,web=dict(k='glass')); mat('smchi',(.80,.78,.71),.12,web=dict(k='enamel',cut=9.,sharp=60)); mat('smpap',(.78,.74,.63),.85,web=dict(k='linen')); mat('smink',(.05,.06,.08),.1,web=dict(k='glass')); mat('smshg',(.020,.050,.030),.26,web=dict(k='enamel')); mat('smshw',(.80,.77,.68),.4,two=True,emit=.35,web=dict(k='enamel',glow=False))
mat('smb1',(.012,.030,.016),.07,web=dict(k='glass')); mat('smb2',(.10,.034,.008),.07,web=dict(k='glass')); mat('smb3',(.40,.46,.42),.06,web=dict(k='glass')); mat('smw',(.76,.74,.68),.42,lm=True,web=dict(k='paint',cut=3.)); mat('smlav',tex='fs_lavtile.jpg',rough=.24,lm=True,bakecol=(.62,.60,.55),web=dict(k='stone',cut=2.5)); mat('smjamb',(.36,.36,.345),.5,web=dict(k='paint',cut=5.)); mat('smcask',tex='s2_oak.jpg',rough=.5,bakecol=av('s2_oak.jpg'),web=V_(cut=9.))
for q_ in 'ps': mat('x_hall'+q_,tex=f'sk_hall_{q_}.jpg',rough=.4,emit=.92,bakecol=tuple(SA[f'sk_hall_{q_}.jpg']),web={'glow':False,'cut':9.,'pass':1})
smo=lambda t:(lambda q:q*q*(3-2*q))(min(max(float(t),0.),1.))
def SHOW(n,lo=0): GRP[0]=f'i_{n}'+('~' if lo else '')
def MAIN(): GRP[0]='main'
def hm(n): im=bpy.data.images.load(os.path.abspath(f'tex/sk_{n}.png')); a=np.empty(im.size[0]*im.size[1]*4,'f4'); im.pixels.foreach_get(a); a=a.reshape(im.size[1],im.size[0],4)[::-1,:,0]; bpy.data.images.remove(im); return np.asarray(a,float)
def carve(m,F,rect_,H,depth,step,base=-.008,thr=.05,uv=(4.,2.)):   # carving from a height map. Its foot lies a hair below the wood it stands on, so that the outline is where the two surfaces cut and not a flight of steps
    u0,u1,v0,v1=rect_; h,w=H.shape; ni=max(2,int(w/step)); nj=max(2,int(h/step)); X=np.linspace(0,w-1,ni+1); Y=np.linspace(h-1,0,nj+1); k=max(1,int(step/2)); B=np.pad(H,((k,k),(k,k)),'edge'); c=np.pad(np.cumsum(np.cumsum(B,0),1),((1,0),(1,0))); b=2*k+1; S_=(c[b:,b:]-c[:-b,b:]-c[b:,:-b]+c[:-b,:-b])/b/b; G=S_[Y.astype(int)][:,X.astype(int)]; idx={}; V=[];Fc=[];U=[];UVs=[]
    def pt(j,i):
        if (j,i) not in idx: u=u0+(u1-u0)*i/ni; v=v0+(v1-v0)*j/nj; idx[(j,i)]=len(V); V.append(F(u,v,base+depth*float(G[j,i]) if base<0 else max(base+depth*float(G[j,i]),base+.017))); UVs.append((u/uv[0],v/uv[1]))
        return idx[(j,i)]
    for j in range(nj):
        for i in range(ni):
            if G[j:j+2,i:i+2].max()<max(thr,-base/depth): continue
            q=(pt(j,i),pt(j,i+1),pt(j+1,i+1),pt(j+1,i)); q=q if u1>u0 else q[::-1]
            for f in((q[0],q[1],q[2]),(q[0],q[2],q[3])) if abs(G[j,i]-G[j+1,i+1])<=abs(G[j,i+1]-G[j+1,i]) else ((q[0],q[1],q[3]),(q[1],q[2],q[3])): Fc.append(f); U.append([UVs[k] for k in f])
    if Fc: add(m,V,Fc,U)
carve,band=into(carve),into(band)
# The boards between the panels are set last, when it is known where the pilasters stand. A board that runs on behind a pilaster is cut there: with its corners in the dark, the open strip beside the pilaster would turn black too
BRD=[]
def board(F,a,b,v,w,turn,off):
    if b-a>.02 and w-v>.02: BRD.append((F,a,b,v,w,turn,off)) if GRP[0]=='main' else rect('s2oak',F,a,b,v,w,.006,turn=turn,off=off)
def stiles(F,p,q,C,S):
    x=[p]+[v for c in C for v in c]+[q]
    for a,b in zip(x[::2],x[1::2]): o=rr(); [board(F,a,b,lo,hi,True,o) for lo,hi in S]
def rim(F,a,b,c,e,H=None):
    for x,y,v,w,t in(((a,H[0],c,e,True),(H[1],b,c,e,True),(H[0],H[1],c,H[2],False),(H[0],H[1],H[3],e,False)) if H else ((a,b,c,e,False),)): board(F,x,y,v,w,t,rr())
def boards():
    HW=dict(smpil=(.275,.245),smpiln=(.235,.205),smpils=(0.,.175)); n_=0   # half widths of pedestal and shaft
    for F,a,b,v,w,t,o in BRD:
        p0=np.array(F(0.,0.,0.)); ax=int(abs(F(1.,0.,0.)[1]-p0[1])>.5); N=nf(F); C=[(p[ax],HW[k]) for k in HW for p in PIL[k] if abs(p[1-ax]-p0[1-ax])<.12 and -math.sin(math.radians(p[3]))*N[0]+math.cos(math.radians(p[3]))*N[1]>.5 and a<p[ax]+.3 and b>p[ax]-.3]
        for v0,v1,i in(((v,min(w,3.02),0),(max(v,3.02),w,1)) if C else ((v,w,0),)):
            if v1-v0<.02: continue
            L=[(a,b)]
            for c,h in C: L=[s for p,q in L for s in(((p,min(q,c-h[i])),(max(p,c+h[i]),q)) if h[i] and p<c+h[i] and q>c-h[i] else ((p,q),)) if s[1]-s[0]>.015]
            for p,q in L: rect('s2oak',F,p,q,v0,v1,.006,turn=t,off=o); n_+=1
    print('BOARDS',len(BRD),'set as',n_)
LAMPS=[]; lam=lambda x,y,z,e=78:(LAMPS.append((x,y,z,0.)),lamp(x,y,z-.66,e,(1,.87,.72),.14))
# ---------------- measures (feet)
HC=8.6; XP,XS=-30.95,31.1; YF,YG=-358.75,-359.6; B0,B1,YB=-10.85,11.05,-364.1; BC=.1; YA1,YA=-388.05,-394.7; R0,R1=-14.45,14.15; ST_=27.5; HD=6.6
SK2=[(0,0),(.11,0),(.11,.55),(.08,.61),(.04,.66),(0,.69)]; DR2=[(0,2.93),(.03,2.94),(.05,2.98),(.09,3.0),(.115,3.03),(.10,3.07),(.05,3.10),(0,3.11)]; ZL,ZU=(1.0,2.74),(3.36,7.22)
CN=[(0,7.42),(.03,7.42),(.045,7.47),(.10,7.52),(.11,7.58),(.20,7.64),(.235,7.72),(.30,7.76),(.30,7.87),(.345,7.92),(.36,8.0),(.30,8.02),(.30,8.35),(.24,8.42),(.24,8.6)]   # half a beam runs round the walls
BH=[(.47,8.6),(.46,8.56),(.40,8.46),(.365,8.42),(.365,8.16),(.30,8.12),(.30,8.08),(.27,8.02),(.24,8.0)]; GH=[(.47,8.6),(.45,8.52),(.40,8.45),(.40,8.0),(.43,8.0),(.50,7.97),(.50,7.92),(.47,7.84),(.43,7.80),(.43,7.63),(.36,7.58),(.36,7.52),(.33,7.46),(.30,7.43)]; XH=[(.38,8.6),(.36,8.54),(.30,8.46),(.30,8.22),(.25,8.17),(.22,8.08),(.18,8.06)]
def base(F,a,b,holes=(),top=HC,m='s2base'): wallr(m,F,a,b,0.,top,holes,0.,turn=True)
def trim(F,a,b,ea=1,eb=1,doors=(),cor=True):
    en=lambda p,q:(ea if p<=a+1e-6 else 0,eb if q>=b-1e-6 else 0)
    for p,q in cut(a,b,doors): run('s2oak',F,p,q,SK2,*en(p,q)); run('s2oak',F,p,q,DR2,*en(p,q))
    cor and run('s2oak',F,a,b,CN,ea,eb)
def low(F,a,b,C):
    stiles(F,a,b,C,[(.66,2.95)])
    for p,q in C: pan(F,p,q,*ZL,field=.10); rails(F,p,q,[ZL],.66,2.95)
def upp(F,a,b,C,dbl=(),lo=3.09,hi=7.45,Z=ZU):
    stiles(F,a,b,C,[(lo,(lo+hi)/2),((lo+hi)/2,hi)])
    for p,q in C:
        pan(F,p,q,*Z,field=.15); rails(F,p,q,[Z],lo,hi)
        if (p,q) in dbl: ring('s2oak',F,R(p+.42,q-.42,Z[0]+.42,Z[1]-.42),[(0,.030),(.012,.055),(.04,.062),(.07,.045),(.085,.030)])
def heat(F,a,b):   # heater behind a pierced skirting
    rect('dark',F,a,b,.09,.52,.113); ring('s2oak',F,R(a-.04,b+.04,.05,.56),[(0,.10),(0,.135),(.04,.138),(.05,.113)]); n=int((b-a)/.10)
    for i in range(1,n): u=a+(b-a)*i/n; glz(F,(u,.09),(u,.52),.114,.130,.024,.012)
    glz(F,(a,.31),(b,.31),.114,.132,.024,.012)
def glz(F,p,q,d0,d1,w=.045,t=.016,m='s2oak'):   # glazing bar, bevelled
    p,q=np.array(p,float),np.array(q,float); L=np.linalg.norm(q-p); k=(q-p)/L; n=np.array((-k[1],k[0])); c0=CID[0]; o=rr()[0]; grid(m,[[F(*(x+n*h),d) for h,d in((-w,d0),(-t,d1),(t,d1),(w,d0))] for x in(p,q)],[[(l/4+o,j*.03+o) for j in range(4)] for l in(0,L)]); way(c0,nf(F))
def reveal(m,F,P,d0,d1,close=True):
    Q_=[tuple(p) for p in P]+([tuple(P[0])] if close else []); l=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(Q_,Q_[1:])])]; c=np.mean(np.array(P),0); c0=CID[0]; grid(m,[[F(*p,d) for d in(d0,d1)] for p in Q_],[[(q/4,0),(q/4,abs(d1-d0)/2)] for q in l]); way(c0,('to',F(c[0],c[1],(d0+d1)/2)))
def rnd(a,b,c,e,r,n=5): return [(a,c),(b,c)]+[(b-r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(0,pi/2,n+1)]+[(a+r+r*math.cos(t),e-r+r*math.sin(t)) for t in np.linspace(pi/2,pi,n+1)]
def rband(F,P,prof,row,skip=(),rep=2.):   # carved moulding round an opening, true to scale, the same to the left and right of each middle
    p=np.asarray(P,float); n=len(p); s=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(prof,prof[1:])])]; s/=s[-1]; Q_=[inset(p,q) if q else p for q,h in prof]
    for i in range(n):
        if i in skip: continue
        j=(i+1)%n; L=np.linalg.norm(p[j]-p[i]); d=(p[j]-p[i])/L; c0=CID[0]; T=np.linspace(0,1,max(1,int(L/2.5))+1); X=[[Q_[a][i]*(1-t)+Q_[a][j]*t for a in range(len(prof))] for t in T]
        grid('skrun',[[F(*x,prof[a][1]) for a,x in enumerate(r)] for r in X],[[((float((x-p[i])@d)-L/2)/rep,1-(row+.03+.94*s[a])/4) for a,x in enumerate(r)] for r in X]); way(c0,nf(F))
def strip(F,a,b,p,q,row,rep=2.):   # the same along a straight line, from (d,v) p at its foot to q at its top
    c0=CID[0]; n=max(1,int(abs(b-a)/2.5)); U=np.linspace(a,b,n+1); grid('skrun',[[F(u,v,d) for d,v in(p,q)] for u in U],[[((u-(a+b)/2)/rep,1-(row+k)/4) for k in(.97,.03)] for u in U]); way(c0,nf(F))
def nails(P,N,gap=.088,r=.022,m='smnail'):   # brass nails, each a low dome
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(1,int(s[-1]/gap)); t=(np.arange(n)+.5)*s[-1]/n; N=np.broadcast_to(np.asarray(N,float),(len(P),3)); X=np.stack([np.interp(t,s,P[:,k]) for k in range(3)],1); M_=np.stack([np.interp(t,s,N[:,k]) for k in range(3)],1); M_/=np.linalg.norm(M_,axis=1,keepdims=True); V=[];Fc=[]
    for x,q in zip(X,M_):
        a=np.cross(q,(0,0,1.)); a=a/np.linalg.norm(a) if np.linalg.norm(a)>.1 else np.array((1.,0,0)); b=np.cross(q,a); k=len(V); V+=[tuple(x+r*(a*math.cos(w)+b*math.sin(w))) for w in(0.,1.2566,2.5133,3.7699,5.0265)]+[tuple(x+q*r*.5)]; Fc+=[(k+i,k+(i+1)%5,k+5) for i in range(5)]
    c0=CID[0]; add(m,V,Fc,[[(0,0)]*3]*len(Fc)); way(c0,'asis')
def wrapm(m,h,D,prof): c0=CID[0]; sweep(m,[(h,0,0),(h,D,0),(-h,D,0),(-h,0,0)],prof); way(c0,(0,1.,0))   # moulding that runs round the front and sides of a pilaster
def fl(F,u0,u1,v0,v1,n,d,dep=.028,k=4,m='s2oak',e0=.10,e1=.10,mar=.05,rev=False):   # flutes with square ends
    rect(m,F,u0,u1,v0,v0+e0,d); rect(m,F,u0,u1,v1-e1,v1,d); w=(u1-u0-2*mar)/n; X=[(u0,d)]; E=[]
    for i in range(n): f=[(u0+mar+i*w+w*.12+w*.76*(1-math.cos(pi*j/k))/2,d-dep*math.sin(pi*j/k)) for j in range(k+1)]; E.append(f); X+=f
    X.append((u1,d)); c0=CID[0]; grid(m,[[F(x,v,q) for v in(v0+e0,v1-e1)] for x,q in X],[[(v/4,x/2) for v in(v0,v1)] for x,q in X]); way(c0,nf(F)); up=np.subtract(F(0,1.,0),F(0,0,0))
    for f in E:
        for v,s in((v0+e0,1),(v1-e1,-1)): c0=CID[0]; add(m,[F(x,v,q) for x,q in f],[tuple(range(k+1))],[[(x/4,q/2) for x,q in f]]); way(c0,tuple(up*s))
def volu(F,cu,cv,r,d,s,lo=False,t=.05,m='s2turn'):   # scroll of a capital: the band comes over the top and winds inwards
    O=[(cu+r*math.cos(a),cv+r*math.sin(a)) for a in np.linspace(0,2*pi,(7 if lo else 13))[:-1]]; poly(m,F,O,d); c0=CID[0]; grid(m,[[F(*p,q) for q in(d-t,d)] for p in O+O[:1]],[[(i*.05,q/2) for q in(d-t,d)] for i in range(len(O)+1)]); way(c0,('from',F(cu,cv,d-t/2)))
    if not lo: a=np.linspace(0,2*pi*2.15,21); q=r*(.90-.78*a/a[-1]); tube(m,[F(cu+s*w*math.sin(b),cv+w*math.cos(b),d) for b,w in zip(a,q)],[.17*r-.075*r*b/a[-1] for b in a],4,cap=False)
def capital(F,h,D,z0,z1,R_,lo,eggs=3):   # Ionic, flat against a wall. z0..z1, volutes of radius R_
    c=z0+R_+.05; [volu(F,s*(h-.02),c,R_,D+.075,s,lo) for s in(-1,1)]; wrapm('s2oak',h,D,[(0,z0-.06),(.028,z0-.045),(.028,z0-.01),(0,z0+.005)]); wrapm('s2oak',h+.02,D+.03,[(.0,z1-.13),(.035,z1-.10),(.05,z1-.05),(.045,z1),(-.05,z1)])
    if not lo: [ball('s2turn',F(x,z1-.19,D+.035),(.036,.040,.060) if abs(np.subtract(F(1,0,0),F(0,0,0))[0])>.5 else (.040,.036,.060),n=4,m=6) for x in np.linspace(-1,1,eggs)*(h-.02-R_-.03)]; ball('s2turn',F(0,z1-.09,D+.085),(.05,.04,.06),n=4,m=6)
def pilas(n,w,lo,top=6.62,nf_=5,ped=True,cz=(6.87,7.31),R_=.112,z0=3.10):   # fluted pilaster on a panelled pedestal
    SHOW(n,lo); F=WY(0,1); h=w/2; D=.10
    if ped: slab('s2oak',F,-h-.03,h+.03,0,2.95,0,D+.02,turn=True); lo or pan(F,-h+.045,h-.045,1.0,2.72,D+.02,field=.04,rise=.010); wrapm('s2oak',h+.03,D+.02,SK2); wrapm('s2oak',h+.03,D+.02,DR2)
    wrapm('s2oak',h,D,[(.07,z0),(.07,z0+.14),(.05,z0+.16),(.062,z0+.20),(.062,z0+.25),(.035,z0+.29),(.03,z0+.33),(.04,z0+.37),(.01,z0+.40),(0,z0+.43)]); fl(F,-h,h,z0+.36,top,nf_,D,k=2 if lo else 4); slab('s2oak',F,-h,h,top,7.46,0,D,turn=True); [Q('s2oak',[(s*h,0,z0),(s*h,D,z0),(s*h,D,top),(s*h,0,top)],(s,0,0)) for s in(-1,1)]; capital(F,h,D,*cz,R_,lo); MAIN()
for lo in(0,1): pilas('smpil',.50,lo); pilas('smpiln',.42,lo,nf_=4); pilas('smpils',.36,lo,nf_=4,ped=False,top=5.80,cz=(6.0,6.36),R_=.085,z0=3.105)
PIL=defaultdict(list); face_=dict(f=180.,a=0.,p=-90.,s=90.)   # which wall it stands on: forward, after, port, starboard
def put(n,x,y,w,z=0.): PIL[n].append((x,y,z,face_[w]))
# ---------------- windows
ACA=hm('acan'); HU=hm('husk'); CB=5.90
for lo in(0,1):
    SHOW('smcon',lo); F=WY(0,1); h=.17; D=.09; wrapm('s2oak',h,D,[(.05,3.10),(.05,3.22),(.03,3.24),(.045,3.29),(.02,3.33),(0,3.37)]); fl(F,-h,h,3.34,CB,3,D,k=2 if lo else 4); [Q('s2oak',[(s*h,0,3.1),(s*h,D,3.1),(s*h,D,CB),(s*h,0,CB)],(s,0,0)) for s in(-1,1)]; Dv=lambda v:.09+.20*smo((v-CB)/.90)+.035*math.sin((v-CB)/.90*2*pi); T=np.linspace(CB,6.80,3 if lo else 9); c0=CID[0]; grid('s2oak',[[F(x,v,Dv(v)) for v in T] for x in(-h-.02,h+.02)],[[(v/4,x/2) for v in T] for x in(-h,h)]); way(c0,(0,1.,0))
    for s in(-1,1): c0=CID[0]; grid('s2oak',[[F(s*(h+.02),v,k*Dv(v)) for v in T] for k in(0,1)],[[(v/4,k*.1) for v in T] for k in(0,1)]); way(c0,(s,0,0))
    c0=CID[0]; add('s2oak',[F(-h-.02,CB,0),F(h+.02,CB,0),F(h+.02,CB,D),F(-h-.02,CB,D)],[(0,1,2,3)],[[(0,0),(.1,0),(.1,.1),(0,.1)]]); way(c0,(0,0,-1.)); carve('s2turn',lambda u,v,d:F(u,v,Dv(v)+d),(-h+.0,h-.0,CB+.01,6.79),ACA,.085,24 if lo else 12,thr=.03); MAIN()
    SHOW('smhusk',lo); carve('s2turn',WY(0,1),(-.165,.165,0,1.12),HU,.080,30 if lo else 12,thr=.03); MAIN()
def sidewin(X,s,c):   # a pair of windows to the promenade. s: +1 port wall, -1 starboard wall. The middle panes are nearly twice as high as the others
    F=WX(X,s); z0,z1=WZ
    for a,b in((c-2.30,c-.46),(c+.46,c+2.30)):
        ring('s2oak',F,R(a,b,z0,z1),[(-.11,0),(-.11,.045),(-.08,.062),(-.03,.045),(0,.03),(.02,-.02),(.03,-.24)]); jamb('smjamb',F,a,b,z0,z1,-1.45,-.26,sill=True); rect('pane',F,a,b,z0,z1,-.25); glz(F,((a+b)/2,z0+.02),((a+b)/2,z1-.02),-.24,-.17,.034); [glz(F,(a+.02,v),(b-.02,v),-.24,-.175,.034) for v in(z0+.27*(z1-z0),z0+.74*(z1-z0))]
    rband(F,R(c-2.58,c+2.58,3.12,6.79),[(0,.006),(.012,.045),(.078,.045),(.09,.006)],1,skip=(0,)); rim(F,c-2.58,c+2.58,3.09,6.80,(c-2.41,c+2.41,z0-.11,z1+.11)); rect('s2oak',F,c-.35,c+.35,z0-.11,z1+.11,.006,turn=True,off=rr())
    run('s2oak',F,c-2.46,c+2.46,[(0,3.10),(.10,3.10),(.125,3.14),(.125,3.19),(.09,3.23),(0,3.24)]); run('s2oak',F,c-3.10,c+3.10,[(0,6.78),(.29,6.78),(.30,6.82),(.36,7.10),(.40,7.12),(.41,7.20),(.33,7.24),(.30,7.30),(0,7.32)]); strip(F,c-3.09,c+3.09,(.309,6.825),(.366,7.095),2); rim(F,c-3.10,c+3.10,7.30,7.45); [rim(F,c+p,c+q,3.09,6.80) for p,q in((-3.10,-2.58),(2.58,3.10))]
    w='p' if s>0 else 's'; [put('smcon',X,c+q,w) for q in(-2.84,2.84)]; put('smhusk',X+s*.008,c,w,5.60)
WZ=(3.40,6.52)
def roundwin(F,c,z0,z1,hw,r,nx,nz,deep,glass,crest=True,border=0,cor=True):   # the great windows with round upper corners
    a,b=c-hw,c+hw; P=rnd(a,b,z0,z1,r); f0=z1+.14; around('s2oak',F,P,a-.21,b+.21,z0-.12,f0,.012); ring('s2oak',F,P,[(-.05,.012),(-.045,.03),(-.015,.035),(0,.012)]); reveal('s2oak',F,P,-deep,.012); poly(glass,F,P,-deep+.02) if glass else None
    top=lambda u:z1 if a+r<=u<=b-r else z1-r+math.sqrt(max(0,r*r-(a+r-u if u<a+r else u-b+r)**2)); lim=lambda v:0 if v<=z1-r else r-math.sqrt(max(0,r*r-(v-z1+r)**2)); g0,g1=-deep+.03,-deep+.13
    for i in range(1,nx): u=a+(b-a)*i/nx; glz(F,(u,z0),(u,top(u)),g0,g1,.046,.018)
    for v in(z0+(z1-z0)*q for q in((.20,.50,.815) if nz==4 else [j/nz for j in range(1,nz)])): glz(F,(a+lim(v),v),(b-lim(v),v),g0,g1-.01,.046,.018)
    w0=.24 if border==0 else .13; rband(F,R(a-.21-w0,b+.21+w0,z0-.12-w0,f0+w0),[(0,.006),(.02,.055),(w0*.9,.075 if border==0 else .05),(w0,.012)],border,skip=(0,)); A,B_,E_=a-.21-w0,b+.21+w0,f0+w0
    run('s2oak',F,A-.05,B_+.05,[(0,z0-.36),(.17,z0-.34),(.21,z0-.30),(.21,z0-.20),(.17,z0-.14),(.02,z0-.10),(0,z0-.10)]); c0=CID[0]; rect('s2oak',lambda u,v,d:F(u,z0+.004-d,v),a,b,-deep,.02,0.); WAY[c0]=np.subtract(F(0,1.,0),F(0,0,0))
    run('s2oak',F,A-.06,c-.86 if crest else B_+.06,HM(E_)); crest and run('s2oak',F,c+.86,B_+.06,HM(E_)); return A,B_,E_
HM=lambda z:[(0,z-.01),(.05,z),(.065,z+.05),(.12,z+.09),(.15,z+.15),(.16,z+.21),(.05,z+.24),(0,z+.24)]
CR,CO_=hm('crest'),hm('corner')
for lo in(0,1):
    SHOW('smcrest',lo); F=WY(0,1); carve('s2turn',F,(-.98,.98,.0,.845),CR,.15,30 if lo else 11,base=.02,thr=.03); W_=[(-.90,0),(.90,0),(.90,.30),(.62,.44),(.35,.60),(-.35,.60),(-.62,.44),(-.90,.30)]; slabp('s2oak',F,W_,0,.055,.02,k=1); lo or ring('s2oak',F,[(-.80,.055),(.80,.055),(.80,.14),(.45,.14),(.45,.10),(-.45,.10),(-.45,.14),(-.80,.14)],[(0,.05),(.008,.068),(.025,.05)]); MAIN()
    for n,k in(('smcorl',1),('smcorr',-1)): SHOW(n,lo); carve('s2turn',WY(0,1),(-.20,.20,-.20,.20),CO_[:,::-1] if k>0 else CO_,.045,24 if lo else 12,thr=.04); MAIN()
def onwin(F,wall,c,hw,z1,E_,r,crest=True):   # carving that sits on such a window
    x,y,_=F(c,0,0); q=1 if wall in 'a' else -1; crest and put('smcrest',x,F(c,0,.03)[1],wall,E_-.20)
    for s in(-1,1): put('smcorl' if (s<0)==(q>0) else 'smcorr',c+s*(hw+.0),F(c,0,.014)[1],wall,z1-.06)
# ---------------- walls of the room
def fwd(F,x0,x1,dr,wc,pi_,P,nar):   # forward wall, one side: door to the staircase, great window, panels
    a,b=dr; W=(wc-2.30,wc+2.30,3.45,6.40); base(F,x0,x1,[(a,b,0,HD),(W[0]-.1,W[1]+.1,3.3,6.5)]); A,B_,E_=roundwin(F,wc,3.45,6.40,2.30,.62,8,4,.33,'pane'); onwin(F,'f',wc,2.30,6.40,E_,.62)
    rim(F,A-.06,B_+.06,E_+.0,7.45); low(F,A-.06,B_+.06,[(wc-2.6,wc-1.0),(wc-.80,wc+.80),(wc+1.0,wc+2.6)]); heat(F,wc-2.4,wc+2.4)
    for p,q in cut(x0,x1,[(A-.06,B_+.06),(a-.22,b+.22)]): C=[c for c in P+nar if p<c[0]<q]; low(F,p,q,C); upp(F,p,q,C)
    for v in pi_: put('smpil' if abs(v)>20 else 'smpiln',v,F(0,0,0)[1],'f')
    surround('s2oak',F,a,b,HD); rim(F,a-.22,b+.22,HD+.2,7.45); jamb('s2wall',F,a,b,0,HD,-.40,0.); Q('smfloor',[F(a,.012,-.40),F(b,.012,-.40),F(b,.012,.02),F(a,.012,.02)],UP,uv=[((x-20.68)/7.9+.125,(y+368.33)/7.9+.125) for x,y in((a,F(0,0,-.4)[1]),(b,F(0,0,-.4)[1]),(b,F(0,0,0)[1]),(a,F(0,0,0)[1]))]); portal(F,a,b,HD,'stair2f'); put('smdcr',(a+b)/2,F(0,0,.05)[1],'f',HD+.27)
DC=hm('dcrest')
for lo in(0,1): SHOW('smdcr',lo); F=WY(0,1); carve('s2turn',F,(-.48,.48,.0,.44),DC,.085,26 if lo else 12,thr=.03); slab('s2oak',F,-.50,.50,-.12,.10,-.05,.012); MAIN()
FP,FS_=WY(YF,-1),WY(YF,-1); fwd(FP,-ST_,B0,(-14.55,-11.9),-18.2,(-21.45,-15.12),[(-27.30,-26.25),(-25.95,-23.3),(-23.0,-21.97)],[(-11.54,-11.0)]); fwd(FS_,B1,ST_,(12.1,14.75),18.4,(21.65,15.32),[(22.17,23.2),(23.5,26.15),(26.45,27.32)],[(11.2,11.74)])
trim(FP,-ST_,B0,1,1,[(-14.77,-11.68)]); trim(FS_,B1,ST_,1,1,[(11.88,14.97)])
for s,X in((-1,XP),(1,XS)):   # the outer ends stand a little further aft, where the house side is rounded off outside
    a,b=sorted((X,s*ST_)); F=WY(YG,-1); base(F,a,b); C=[(a+.33,b-.33)]; low(F,a,b,C); upp(F,a,b,C); trim(F,a,b,*((1,-1) if s<0 else (-1,1))); F=WX(s*ST_,-s); base(F,YG,YF); low(F,YG,YF,[]); upp(F,YG,YF,[]); trim(F,YG,YF,-1,1)
WINY=(-364.35,-373.35,-382.35); PSD=[(-387.72,-385.75),(-379.09,-376.61),(-370.09,-367.61),(-361.0,-359.86)]
for X,s in((XP,1),(XS,-1)):
    F=WX(X,s); base(F,YA1,YG,[(c+p,c+q,*WZ) for c in WINY for p,q in((-2.30,-.46),(.46,2.30))]); trim(F,YA1,YG); [sidewin(X,s,c) for c in WINY]; C=sorted(PSD+[(c+p,c+q) for c in WINY for p,q in((-2.55,-1.05),(-.85,.85),(1.05,2.55))]); low(F,YA1,YG,C); [heat(F,a+.1,b-.1) for a,b in PSD[1:3]]
    for p,q in cut(YA1,YG,[(c-3.10,c+3.10) for c in WINY]): upp(F,p,q,[c for c in PSD if p<c[0]<q],dbl=PSD[1:3])
# the after wall, inside the recess between bar and lavatory
F=WY(YA,1); DA=(-1.70,.95,6.5); AW=((-8.15,-4.03),(7.40,3.28)); base(F,R0,R1,[(DA[0],DA[1],0,DA[2])]+[(c-3.1,c+3.1,3.2,6.6) for c,_ in AW]); trim(F,R0,R1,1,1,[(DA[0]-.22,DA[1]+.22)]); EDG=[]
for c,p in AW:
    A,B_,E_=roundwin(F,c,3.30,6.50,3.0,.80,8,4,.62,'pane',border=1); onwin(F,'a',c,3.0,6.50,E_,.80); EDG.append((A-.06,B_+.06)); rim(F,A-.06,B_+.06,E_,7.45); low(F,A-.06,B_+.06,[(c-3.20,c-1.2),(c-1.0,c+1.0),(c+1.2,c+3.20)]); heat(F,c-2.6,c+2.6)
for p,q in cut(R0,R1,EDG+[(DA[0]-.22,DA[1]+.22)]): C=[c for c in((-3.62,-2.2),(1.45,2.86),(-14.14,-13.0),(12.24,13.84)) if p<c[0]<q]; low(F,p,q,C); upp(F,p,q,C)
[put('smpiln',x,YA,'a') for x in(-4.03,3.28)]; [put('smpil',x,YA,'a') for x in(-12.32,11.56)]
rim(F,DA[0]-.22,DA[1]+.22,DA[2]+.18,7.45,(DA[0]+.05,DA[1]-.05,DA[2]+.35,7.25)); pan(F,DA[0]+.05,DA[1]-.05,DA[2]+.35,7.25,field=.06); door(F,0.,*DA,'boatdeck',lf='smleafa',hinge=1,inward=False)
# its two sides: doors to the bar and to the lavatory
for X,s,(a,b),C,w in((R0,1,(-393.45,-391.0),(-390.55,-388.45),'p'),(R1,-1,(-393.625,-391.175),(-390.72,-388.45),'s')):
    F=WX(X,s); base(F,YA,YA1,[(a,b,0,6.5)]); trim(F,YA,YA1,1,-1,[(a-.22,b+.22)]); low(F,YA,a-.22,[(YA+.30,a-.42)]); low(F,b+.22,YA1,[C]); upp(F,b+.22,YA1,[C]); rim(F,a-.22,b+.22,6.68,7.45,(a+.05,b-.05,6.85,7.25)); pan(F,a+.05,b-.05,6.85,7.25,field=.06)
    upp(F,YA,a-.22,[(YA+.30,a-.42)]) if s<0 else (rim(F,YA,a-.22,3.09,7.45,(YA+.22,a-.36,4.39,6.36)),rect('dark',F,YA+.22,a-.36,4.39,6.36,-.03),ring('s2oak',F,R(YA+.22,a-.36,4.39,6.36),[(-.05,.006),(-.04,.04),(-.01,.03),(.01,-.03)]),[glz(F,(YA+.24,v),(a-.38,v),-.025,.0,.05,.02) for v in np.linspace(4.5,6.25,17)])
    door(F,0.,a,b,6.5,None,lf='smleafb',hinge=1,deep=1.05 if s>0 else 1.15,sill='s2sill')
for a,b,c,e in((-15.6,-14.2,-393.5,-390.9),(13.9,15.5,-393.7,-391.1)): rect('dark',FL(-.012),a,b,c,e,0.)
F=WX(R0,1); slab('s2wm',F,-389.75,-389.25,6.42,6.78,.05,.075); [slab('smnail',F,-389.68+.13*i,-389.60+.13*i,6.18,6.30,.05,.07) for i in range(3)]   # a small plate and bell pushes
# ---------------- the casing in the middle: doors with lattice glazing, a recess with fixed seats behind three arches
for X,s in((B0,-1),(B1,1)): F=WX(X,s); base(F,YB,YF); trim(F,YB,YF,-1,1); C=[(-363.20,-362.32),(-362.05,-360.12),(-359.86,-359.0)]; low(F,YB,YF,C); upp(F,YB,YF,C); put('smpil',X,-363.78,'p' if s>0 else 's')
F=WY(YB,-1); RE=6.95; YR=-361.65; LD=[(BC-10.25,BC-8.15),(BC+8.15,BC+10.25)]; base(F,B0,B1,[(BC-RE,BC+RE,0,7.46)]); [run('s2oak',F,*sorted((x,BC+s*RE)),SK2,*((-1,0) if s<0 else (0,-1))) for s,x in((-1,B0),(1,B1))]; [run('s2oak',F,p,q,DR2,-1 if p==B0 else 0,-1 if q==B1 else 0) for p,q in((B0,BC-10.87),(BC-8.07,BC-7.74),(BC-7.20,BC-RE),(BC+RE,BC+7.20),(BC+7.74,BC+8.07),(BC+10.87,B1))]; [box('s2oak',x-.012,x+.012,YB-.012,YB+.012,.66,7.45,grain='z') for x in(B0,B1)]; run('s2oak',F,B0,B1,CN,-1,-1)
[put('smpil',BC+s*q,YB,'f') for s in(-1,1) for q in(10.60,7.47)]
def lattice(lo):   # leaf 2.10 wide: glass behind oak bars, a panel below, a wrought grille above
    SHOW('smlat',lo); F=WY(0,1); w=2.10; a,b,c,e=.21,1.89,3.42,5.82; [rect('s2oak',F,*q,.0,turn=q[3]-q[2]>1) for q in((0,.17,.69,2.95),(w-.17,w,.69,2.95),(.17,w-.17,.69,ZL[0]),(.17,w-.17,ZL[1],2.95))]; pan(F,.17,w-.17,*ZL,field=.12); run('s2oak',WY(-.05,1),-.08,w+.08,DR2); ring('s2oak',F,R(0,w,.69,7.2),[(0,-.06),(0,0.)]); [slab('s2oak',F,*q,0,.035,turn=q[3]-q[2]>1) for q in((0,a,3.09,6.24),(b,w,3.09,6.24),(a,b,3.09,c),(a,b,e,6.24))]; ring('s2oak',F,R(a,b,c,e),[(-.04,.035),(-.03,.055),(-.01,.05),(.012,.02)]); rect('smpleat',F,a,b,c,e,.004,sc=(1.68,2.4)); lo or rect('pane',F,a,b,c,e,.018)
    S=lambda p,q,t=.022:glz(F,(a+(b-a)*p[0],c+(e-c)*p[1]),(a+(b-a)*q[0],c+(e-c)*q[1]),.02,.05,t*1.5,t*.6)
    if not lo:
        for m_ in(0,1):
            for n_ in(0,1):
                T=lambda u,v:(1-u if m_ else u,1-v if n_ else v); [S(T(*p),T(*q)) for p,q in(((0,.869),(.17,.869)),((.17,.869),(.295,.777)),((.295,.777),(.43,.869)),((.17,1),(.17,.869)),((.43,1),(.43,.869)),((0,.716),(.107,.631)),((.107,.631),(.295,.631)))]
            T=lambda u,v:(1-u if m_ else u,v); S(T(.295,.223),T(.295,.777)); S(T(.107,.372),T(.107,.631)); S((.43,.131+.738*m_),(.57,.131+.738*m_))
    else: [S(p,q) for p,q in(((.295,.0),(.295,1)),((.705,0),(.705,1)),((0,.63),(1,.63)),((0,.37),(1,.37)))]
    lathe_(F,'brass',w/2,3.255,.035,[(.05,0),(.05,.012),(.02,.02),(.02,.07),(.045,.09),(.05,.12),(.03,.15),(0,.155)],6 if lo else 10); [lo or slab('brass',F,-.03,.05,v,v+.20,0,.03) for v in(1.86,4.60)]
    # grille of wrought iron with brass knobs
    g0,g1,h0,h1=.12,w-.12,6.36,7.10; rect('dark',F,g0-.03,g1+.03,h0-.03,h1+.03,-.04); wallr('s2oak',F,0,w,6.24,7.20,[(g0-.03,g1+.03,h0-.03,h1+.03)],0.); ring('s2oak',F,R(g0-.03,g1+.03,h0-.03,h1+.03),[(-.05,0),(-.05,.03),(-.02,.04),(0,.0),(.0,-.04)]); W_,H_=g1-g0,h1-h0; I=lambda P,r=.016:tube('smgril',[F(g0+W_*u,h0+H_*v,-.012) for u,v in P],r,3 if lo else 4,cap=False)
    sp=lambda cx,cy,rx,ry,s,t0,n=2.1,k=16:[(cx+s*rx*q*math.cos(t),cy+ry*q*math.sin(t)) for t,q in zip(np.linspace(t0,t0+n*2*pi,k),np.linspace(1.,.16,k))]
    for y0,y1 in((.03,.03),(.97,.97)): d=.06 if y0<.5 else -.06; I([(.0,y0),(.17,y0),(.20,y0+d),(.36,y0+d),(.40,y0),(.60,y0),(.64,y0+d),(.80,y0+d),(.83,y0),(1.,y0)])
    [I([(u,.03),(u,.97)]) for u in(0.,1.)]; I([(.5+.105*math.cos(t),.5+.41*math.sin(t)) for t in np.linspace(0,2*pi,9 if lo else 17)],.017)
    if not lo:
        [I([(.5-.08*k,.24),(.5+.08*k,.76)],.010) for k in(-1,1)]; ball('brass',F(g0+W_*.5,h0+H_*.5,.005),(.045,.02,.045),n=4,m=6); [ball('smgril',F(g0+W_*(.5+.045*p),h0+H_*(.5+.13*q),.0),(.03,.012,.03),n=3,m=5) for p in(-1,1) for q in(-1,1)]
        for s in(-1,1):
            X=lambda u:.5+s*(.5-u); [I([(X(u),v) for u,v in P]) for P in([(0,.40),(.10,.40),(.10,.16),(.165,.16),(.165,.60),(.04,.60),(.04,.03)],[(0,.60),(.10,.60),(.10,.84),(.165,.84),(.165,.40),(.04,.40),(.04,.97)])]; [I(sp(X(.275),v,.085,.20,-s,pi/2 if v>.5 else -pi/2) if (v>.5) else [(p,1-q) for p,q in sp(X(.275),.73,.085,.20,-s,pi/2)],.013) for v in(.27,.73)]
            lathe('brass',[(.0,h0+.03),(.012,h0+.10),(.030,h0+.17),(.010,h0+.25),(.018,h0+.33),(.018,h0+.41),(.010,h0+.49),(.030,h0+.57),(.012,h0+.64),(0,h0+.71)],(g0+W_*X(.375),F(0,0,-.0)[1],0),6); [ball('brass',F(g0+W_*X(u),h0+H_*v,-.005),.020,n=3,m=5) for u,v in((.0,.40),(.0,.60),(.0,.03),(.0,.97),(.165,.5))]
        [ball('brass',F(g0+W_*.5,h0+H_*v,-.005),.022,n=3,m=5) for v in(.03,.97)]
    MAIN()
def lathe_(F,m,u,v,d,prof,seg=8):   # a turned knob standing out from a wall
    c0=CID[0]; T=np.linspace(0,2*pi,seg+1); grid(m,[[F(u+r*math.cos(a),v+r*math.sin(a),d+h) for r,h in prof] for a in T],[[(0,0)]*len(prof)]*(seg+1)); way(c0,nf(F))
[lathe_(WY(-369.6-.225,-1),'brass',s*11.,3.05,0.,[(.06,0),(.06,.018),(.03,.028),(.03,.045),(.065,.06),(.095,.095),(.105,.135),(.095,.175),(.06,.205),(0,.215)],12) for s in(-1,1)]   # a polished ball on the after side of the two forward columns, seen in both photographs; its use is not known
[lattice(lo) for lo in(0,1)]; INST['smlat']=[(q,YB-.06,0,180.) for p,q in LD]
for p,q in LD: rim(F,p-.10,q+.10,.66,7.45,(p,q,.68,7.20)); 
rim(F,B0,LD[0][0]-.10,.66,7.45); rim(F,LD[0][1]+.10,BC-RE,.66,7.45); rim(F,BC+RE,LD[1][0]-.10,.66,7.45); rim(F,LD[1][1]+.10,B1,.66,7.45)
# the recess
G=WY(YR,-1); base(G,BC-RE,BC+RE,(),7.47); rect('s2wm',CE(7.47),BC-RE,BC+RE,YB,YR,0.); rect('smfloor',FL(0),BC-RE,BC+RE,YB,YR,0.,uv=((BC-RE-20.68)/7.9+.125,(BC+RE-20.68)/7.9+.125,(YB+368.33)/7.9+.125,(YR+368.33)/7.9+.125)); run('s2oak',G,BC-RE,BC+RE,DR2,1,1); run('s2oak',G,BC-RE,BC+RE,[(0,7.22),(.05,7.24),(.07,7.32),(.13,7.38),(.14,7.47),(0,7.47)],1,1)
for s in(-1,1):
    J=WX(BC+s*RE,-s); base(J,YB,YR,(),7.47); run('s2oak',J,YB,YR,DR2,0,1); run('s2oak',J,YB,YR,[(0,7.22),(.05,7.24),(.07,7.32),(.13,7.38),(.14,7.47),(0,7.47)],0,1); a,b=YB+.80,YR-.22; rband(J,R(a,b,3.48,7.12),[(0,.006),(.02,.05),(.15,.055),(.17,.012)],1); stiles(J,a+.17,b-.17,[(a+.28,b-.28)],[(3.65,6.95)]); pan(J,a+.28,b-.28,3.86,6.76,field=.08); rails(J,a+.28,b-.28,[(3.86,6.76)],3.65,6.95); stiles(J,YB,YR,[(a,b)],[(3.09,7.24)]); rails(J,a,b,[(3.48,7.12)],3.09,7.24); put('smpils',BC+s*RE,YB+.34,'p' if s<0 else 's'); put('smpils',BC+s*6.74,YR,'f')
    put('smpils',BC+s*3.35,YR,'f')
Mm=[(BC-2.42,BC-1.62),(BC-1.34,BC+1.34),(BC+1.62,BC+2.42)]; ZR=(3.86,6.76)
for a,b,C in((BC-2.80,BC+2.80,Mm),(BC-6.55,BC-3.78,[(BC-6.18,BC-4.15)]),(BC+3.78,BC+6.55,[(BC+4.15,BC+6.18)])):
    rband(G,R(a,b,3.48,7.12),[(0,.006),(.02,.05),(.15,.055),(.17,.012)],1); stiles(G,a+.17,b-.17,C,[(3.65,6.95)]); [(pan(G,p,q,*ZR,field=.10),rails(G,p,q,[ZR],3.65,6.95)) for p,q in C]; m_=C[len(C)//2]; x=(m_[0]+m_[1])/2; put('smpcr',x,YR-.045,'f',6.10); put('smmed',x,YR-.035,'f',4.36)
stiles(G,BC-RE,BC+RE,[(BC-6.55,BC-3.78),(BC-2.80,BC+2.80),(BC+3.78,BC+6.55)],[(3.09,7.24)]); [rails(G,a,b,[(3.48,7.12)],3.09,7.24) for a,b in((BC-6.55,BC-3.78),(BC-2.80,BC+2.80),(BC+3.78,BC+6.55))]
PC,ME=hm('pcrest'),hm('medal'); [carve('s2turn',WX(BC+s*(RE-.045),-s),((YB+YR)/2+.29-.36,(YB+YR)/2+.29+.36,6.24,6.50),PC,.07,15,thr=.03) for s in(-1,1)]
for lo in(0,1): SHOW('smpcr',lo); carve('s2turn',WY(0,1),(-.68,.68,0,.48),PC,.10,15 if not lo else 34,thr=.03); MAIN(); SHOW('smmed',lo); carve('s2turn',WY(0,1),(-.31,.31,0,1.62),ME,.085,13 if not lo else 34,thr=.03); MAIN()
BAY=[(BC-RE,BC-3.35-.16),(BC-3.35+.16,BC+3.35-.16),(BC+3.35+.16,BC+RE)]; BE_=[(BC-RE,BC-3.35),(BC-3.35,BC+3.35),(BC+3.35,BC+RE)]; YT_=.56
for (a,b),(u0,u1) in zip(BAY,BE_):
    P=rnd(a,b,6.36,7.24,.88,7); around('s2oak',F,P,u0,u1,6.36,7.46,0.); FB=WY(YB+YT_,1); around('s2oak',FB,P,u0,u1,6.36,7.46,0.); reveal('s2oak',F,P[2:],-YT_,0.,close=False); P=P[:2]+P[3:-1]
    X=[]; pr=[(-.17,0),(-.165,.035),(-.12,.055),(-.06,.040),(-.035,.05),(-.0,.03),(0,0)]
    for q,h in pr: x=inset(P,q) if q else np.array(P,float); x[0][1]=x[1][1]=6.36; X.append(x)
    I_=[1]+list(range(2,len(P)))+[0]; l=np.r_[0,np.cumsum([math.dist(P[i],P[j]) for i,j in zip(I_,I_[1:])])]; c0=CID[0]; grid('s2oak',[[F(*X[k][i],pr[k][1]) for k in range(len(pr))] for i in I_],[[(q/4,k*.035) for k in range(len(pr))] for q in l]); way(c0,nf(F)); x=(a+b)/2; slab('s2oak',F,x-.085,x+.085,7.16,7.44,0,.10); slab('s2oak',F,x-.11,x+.11,7.38,7.46,0,.14); volu(F,x,7.21,.06,.13,1,t=.05)
for s in(-1,1):   # the two piers with their small round columns. Heights and widths from Welch's picture
    x=BC+s*3.35; y0,y1,yc,h=YB+.05,YB+.51,YB+.28,.29; box('s2oak',x-h,x+h,y0,y1,0,2.95,grain='z'); box('s2oak',x-h,x+h,y0,y1,3.112,3.28); [sweep('s2oak',[(x-h,y0,0),(x+h,y0,0),(x+h,y1,0),(x-h,y1,0)],pr,closed=True) for pr in(SK2,DR2,[(0,2.69),(.022,2.70),(.032,2.725),(.022,2.75),(0,2.76)])]
    for f,p,q in((WY(y0,-1),x-h,x+h),(WX(x-h,-1),y0,y1),(WX(x+h,1),y0,y1)): rim(f,p,q,.66,2.95,(p+.09,q-.09,.90,2.60)); pan(f,p+.09,q-.09,.90,2.60,field=.05,rise=.012)
    lathe('s2turn',[(.25,3.28),(.25,3.33),(.225,3.35),(.24,3.39),(.225,3.43),(.19,3.46),(.185,3.50),(.18,3.9),(.176,4.7),(.166,5.86),(.166,5.90),(.19,5.93),(.19,5.96),(.165,5.98),(.165,6.06),(.20,6.10),(.23,6.18),(.20,6.22)],(x,yc,0),20)
    for k in range(4): Fv=(lambda k:lambda u,v,d:(x+(u*math.cos(k*pi/2)+(d+.17)*math.sin(k*pi/2)),yc+(u*math.sin(k*pi/2)-(d+.17)*math.cos(k*pi/2)),v))(k); [volu(Fv,q*.175,6.15,.075,.06,q,t=.10) for q in(-1,1)]
    box('s2oak',x-.27,x+.27,yc-.27,yc+.27,6.23,6.36)
def cord(F,u,P,q=.001,r=.009):   # seam in the leather. It follows every point of the seat's own line (out, up), so it never dips into it
    P=np.asarray(P,float); s=np.diff(P,axis=0); s/=np.linalg.norm(s,axis=1,keepdims=True); n=np.c_[s[:,1],-s[:,0]]; m=np.r_[n[:1],n[:-1]+n[1:],n[-1:]]; m/=(m*np.r_[n[:1],n[1:],n[-1:]]).sum(1,keepdims=True) if len(n)>1 else 1.; tube('smpipe',[F(u,v+q*b,d+q*a) for (d,v),(a,b) in zip(P,m)],r,4,cap=False)
def seat(F,a,b,dep,ea=0,eb=0,cuts=(),back=True,plinth=True):   # fixed seat in morocco along a wall
    k=dict(rep=LS,vs=LS); S1=[(dep-.01,.80),(dep+.015,.95),(dep+.02,1.25),(dep-.0,1.42),(dep-.08,1.52),(dep-.35,1.58),(dep*.6,1.60),(.42,1.55),(.30,1.45)]; S2_=[(.42,1.45),(.44,1.62),(.41,2.05),(.35,2.55),(.28,2.82),(.18,2.93),(.06,2.95),(0,2.93)]; run('morocco',F,a,b,S1,ea,eb,**k)
    if back: run('morocco',F,a,b,S2_,ea,eb,**k)
    plinth and run('dark',F,a,b,[(dep-.20,0),(dep-.20,.80),(dep,.80)],ea,eb); nails([F(u,.86,dep+.012) for u in(a+ea*dep,b-eb*dep)],nf(F),gap=.085)
    for u in cuts: cord(F,u,S1[:8]); cord(F,u,S2_[1:7])
# three booths: from each pier an upholstered partition with an oak cap runs back to the wall. The seats stand open below, on a rail with one row of nails
PAD=lambda t:[(.06,.90),(.095,1.0),(.11,1.5),(.115,2.05),(.11,t-.42),(.085,t-.11),(.04,t-.012),(0,t)]; dp=YR-YB-.53; kk=dict(rep=LS,vs=LS)
for a,b in((BC-RE+.10,BC-3.35-.27),(BC-3.35+.27,BC+3.35-.27),(BC+3.35+.27,BC+RE-.10)):   # no seam shows in the photograph
    run('morocco',G,a-.03,b+.03,[(dp-.03,.90),(dp+.005,1.0),(dp+.01,1.25),(dp-.01,1.40),(dp-.08,1.49),(dp-.35,1.55),(dp*.6,1.57),(.40,1.53),(.28,1.42)],0,0,**kk); run('morocco',G,a-.03,b+.03,[(.36,1.42),(.365,1.58),(.32,2.05),(.23,2.55),(.13,2.84),(.05,2.925),(0,2.935)],0,0,**kk)
    run('s2oak',G,a-.03,b+.03,[(dp-.15,.75),(dp-.005,.75),(dp+.008,.77),(dp+.008,.905),(dp-.03,.915)],0,0); nails([G(u,.845,dp+.012) for u in(a+.05,b-.05)],nf(G),gap=.075,r=.021); rect('dark',G,a-.03,b+.03,0,.92,dp-.80)
for s in(-1,1):
    x=BC+s*3.35; rect('s2oak',FL(3.112),x-.2,x+.2,YB+.50,YR,0.,turn=True)
    for t in(-1,1): P=WX(x+t*.17,t); run('morocco',P,YB+.50,YR-.02,PAD(2.935),0,0,**kk); rect('dark',P,YB+.50,YR,0,.92,.0); slab('s2oak',P,YB+.50,YB+1.36,.25,.92,0,.05); run('s2oak',WX(x+t*.20,t),YB+.50,YR,DR2,0,0)
    J=WX(BC+s*RE,-s); run('morocco',J,YB+.64,YR-.02,PAD(2.795),0,0,**kk); rect('s2oak',J,YB+.64,YR,2.78,2.94,.006); rect('dark',J,YB+.60,YR,0,.92,.004); slab('s2oak',J,YB+.60,YB+1.36,.25,.92,0,.05)
    slab('s2oak',J,YB+.06,YB+.62,0,2.95,0,.04,turn=True); J=WX(BC+s*(RE-.04),-s); [run('s2oak',J,YB+.06,YB+.62,pr,0,0) for pr in(SK2,DR2)]; rim(J,YB+.06,YB+.62,.66,2.95,(YB+.16,YB+.52,.95,2.66)); pan(J,YB+.16,YB+.52,.95,2.66,field=.05,rise=.012)
def wing(F,u,dep):   # stuffed end of a fixed seat: from the top of the back it sweeps down to the front edge in a long S
    k=crom([(dep+.05,1.36),(dep+.0,1.64),(dep-.20,1.83),(dep-.52,1.95),(dep-.83,2.15),(dep-1.06,2.47),(dep-1.23,2.78),(dep-1.40,2.94),(.14,2.99)],2); slabp('morocco',lambda p,q,r:F(u+r,q,p),[(0,.05),(dep+.03,.05)]+[tuple(x) for x in k]+[(0,2.99)],-.13,.13,.055,sc=(LS,LS),k=2)
# corner seats: abaft the last windows, and beside the forward windows, where the house side steps back
for s,X in((-1,XP),(1,XS)): seat(WX(X,-s),YA1,-385.25,1.72,1,0); wing(WX(X,-s),-385.25,1.72); a,b=sorted((X,s*26.15)); seat(WY(YA1,1),a,b,1.72,*((1,0) if s<0 else (0,1)),cuts=(s*28.5,)); wing(WY(YA1,1),s*(26.15 if s>0 else 25.42),1.72)
for s,X,e in((-1,XP,-23.25),(1,XS,22.2)):
    seat(WX(X,-s),-363.9,YG,1.72,0,1); wing(WX(X,-s),-363.9,1.72); a,b=sorted((X,s*ST_)); seat(WY(YG,-1),a,b,1.72,*((1,0) if s<0 else (0,1))); a,b=sorted((s*ST_,e)); seat(WY(YF,-1),a,b,1.72,cuts=((a+b)/2,)); wing(WY(YF,-1),e,1.72)
    poly('morocco',WX(s*ST_,-s),[(YG,.80),(YG-1.72,.80),(YG-1.74,1.25),(YG-1.72,1.42),(YG-1.64,1.52),(YG-1.37,1.58),(YG-1.03,1.60),(YG-.44,1.62),(YG-.41,2.05),(YG-.35,2.55),(YG-.28,2.82),(YG-.18,2.93),(YG,2.95)],.004,sc=(LS,LS)); rect('dark',WX(s*ST_,-s),YG-1.52,YG,0,.80,.004)
# ---------------- bar wall and lavatory wall
FB_=WY(YA1,1); HA=[(-25.0,-21.0,False),(-19.9,-15.9,True)]; OP=[]
def lights(a,b): x,y=a+.22,b-.22; m1,m2=x+.86,y-.86; return [(x+.02,m1-.07),(m1+.07,m2-.07),(m2+.07,y-.02)]
base(FB_,XP,R0,[(p-.03,q+.03,3.28,6.95) for a,b,o in HA for p,q in lights(a,b)]); trim(FB_,XP,R0,1,-1)
for a,b,o in HA:   # each hatch: three glasses in an egg-and-leaf frame, the middle one with a round head and a crest
    rband(FB_,R(a,b,3.02,7.14),[(0,.006),(.02,.055),(.20,.075),(.22,.012)],0,skip=(0,)); L_=lights(a,b)
    for i,(p,q) in enumerate(L_):
        P=rnd(p,q,3.34,6.80 if i==1 else 6.62,.44 if i==1 else .30); go=o and i==1; around('s2oak',FB_,P,a+.20 if i==0 else p-.07,b-.20 if i==2 else q+.07,3.10,6.94,.004); ring('s2oak',FB_,P,[(-.05,.004),(-.045,.03),(-.015,.035),(0,.004)]); reveal('s2oak',FB_,P,-1.2 if go else -.20,.004); go or poly('obs',FB_,P,-.17,uvf=lambda u,v:(u*.5,v*.5)); go and OP.append((p,q))
    for u in((L_[0][1]+L_[1][0])/2,(L_[1][1]+L_[2][0])/2): fl(FB_,u-.062,u+.062,3.12,6.60,1,.035,.02,3,mar=.02); volu(FB_,u,6.68,.07,.07,1,t=.06)
    put('smpcr',(a+b)/2,YA1+.05,'a',6.72)
[put('smpil',x,YA1,'a') for x in(-25.62,-20.45,-14.83)]; CP=[(-30.62,-29.35),(-29.10,-27.48),(-27.23,-26.10)]; upp(FB_,XP,-25.0,CP); low(FB_,XP,-25.3,CP); [rim(FB_,p,q,3.09,7.45) for p,q in((-21.0,-19.9),(-15.9,R0))]; [rim(FB_,a,b,7.12,7.45) for a,b,o in HA]
# the counter
CX0,CX1,CY=-25.3,-15.2,-386.05
for F,a,b in((WY(CY,1),CX0,CX1),(WX(CX1,1),YA1,CY),(WX(CX0,-1),YA1,CY)):
    n=max(1,round((b-a)/1.7)); w=(b-a)/n; C=[(a+i*w+.13,a+(i+1)*w-.13) for i in range(n)]; base(F,a,b,(),3.0); low(F,a,b,[]) if 0 else stiles(F,a,b,C,[(.66,2.66)]); [(pan(F,p,q,.95,2.45,field=.10),rails(F,p,q,[(.95,2.45)],.66,2.66)) for p,q in C]; rim(F,a,b,2.66,2.95)
    for i in range(n+1): u=min(max(a+i*w,a+.10),b-.10); slab('s2oak',F,u-.055,u+.055,2.50,2.92,0,.075); volu(F,u,2.80,.055,.11,1,t=.10); volu(F,u,2.55,.038,.085,-1,t=.08)
PTH=[(CX1,YA1,0),(CX1,CY,0),(CX0,CY,0),(CX0,YA1,0)]; sweep('s2oak',PTH,SK2); sweep('s2oak',PTH,[(0,2.90),(.07,2.92),(.10,2.97),(.17,3.01),(.19,3.06),(.19,3.11),(.16,3.15),(-.12,3.16)]); rect('s2oak',FL(3.158),CX0+.1,CX1-.1,YA1,CY-.1,0.,sc=(4.,2.))
FS_L=WY(YA1,1); base(FS_L,R1,XS); trim(FS_L,R1,XS,-1,1); CL=[(15.03,16.35),(16.60,18.55),(18.80,20.03),(20.87,22.1),(22.35,24.35),(24.60,25.55),(26.40,27.62),(27.87,29.42),(29.67,30.78)]; low(FS_L,R1,XS,CL); upp(FS_L,R1,XS,CL); [put('smpil',x,YA1,'a') for x in(14.55,20.45,25.97)]
# ---------------- ceiling: girders and beams cased in oak, white fields between them
fuv=lambda x0,x1,y0,y1:((x0-20.68)/7.9+.125,(x1-20.68)/7.9+.125,(y0+368.33)/7.9+.125,(y1+368.33)/7.9+.125)
for x0,x1,y0,y1 in((XP,XS,YA1,YB),(XP,B0,YB,YF),(B1,XS,YB,YF),(R0,R1,YA,YA1)): rect('smfloor',FL(0),x0,x1,y0,y1,0.,uv=fuv(x0,x1,y0,y1)); rect('s2ceil',CE(HC),x0,x1,y0,y1,0.)
def bm(p,a,b,S_,ax='x'):
    X=[(-q,z) for q,z in S_]+[(q,z) for q,z in S_[::-1]]; n=max(1,round(abs(b-a)/5)); s=np.r_[0,np.cumsum([math.dist(X[i],X[i+1]) for i in range(len(X)-1)])]; c0=CID[0]; grid('s2oak',[[((u,p+q) if ax=='x' else (p+q,u))+(z,) for q,z in X] for u in np.linspace(a,b,n+1)],[[(u/4+p*.13,k/2+p*.07) for k in s] for u in np.linspace(a,b,n+1)]); way(c0,(0,0,-1.))
BMS=[-360.6-3*k for k in range(10)]+[-390.6,-393.6]; BMS=sorted(set(BMS),reverse=True)
for y in BMS: [bm(y,a,b,BH) for a,b in(((XP,B0),(B1,XS)) if y>YB else ((XP,XS),) if y>YA1 else ((R0,R1),))]
[bm(s*11.,YA,YB,GH,'y') for s in(-1,1)]; [bm(s*21.3,YA1,YF,XH,'y') for s in(-1,1)]; bm(0.,YA,YB,XH,'y')
FP_=[(0,0),(.012,.04),(.05,.055),(.09,.035),(.11,0)]
for y0,y1 in zip(BMS[1:]+[None],BMS):
    if y0 is None: break
    a,b=y0+.64,y1-.64; main_=y1>YA1+.1 and y0>YA1; side=[(XP+.45,-21.3-.58),(-21.3+.58,-11.67),(11.67,21.3-.58),(21.3+.58,XS-.45)]; mid=[(-11+.67,-.58),(.58,11-.67)]
    if y1>YB: b2=b; [ring('s2wm',CE(HC),R(p,q,a,b),FP_) for p,q in side]; y0<YB and [ring('s2wm',CE(HC),R(p,q,a,YB-.44),FP_) for p,q in mid]
    else: [ring('s2wm',CE(HC),R(p,q,a,b),FP_) for p,q in(side+mid if y0>YA1 else [(R0+.44,-11.67),*mid,(11.67,R1-.44)])]
[ring('s2wm',CE(HC),R(p,q,-359.96,YF-.44),FP_) for p,q in((-21.3+.58,B0-.45),(B1+.45,21.3-.58))]
for k in range(9): [lam(x,-362.1-3*k,HC) for x in(-26.,-15.5,15.5,26.)]
for k in range(10): [lam(x,-365.1-3*k,HC) for x in(-5.5,5.5)]
exec(part('# ---------------- the lamp',"INST['lampm']=LAMPS"))
# the four columns: reeded to the dado, fluted above, strings of husks under the scrolls. The capital is low, .37 ft from the ring to the girder
def column(lo):
    SHOW('smcol',lo); n=24; K=4; a=np.linspace(0,2*pi,n*K+1); f=[math.sin(pi*(i%K)/K) for i in range(n*K+1)]; lathe('s2turn',[(.36,0),(.36,.10),(.345,.12),(.31,.13),(.335,.17),(.335,.23),(.30,.27),(.285,.31),(.30,.34),(.30,.39),(.27,.42),(.255,.46)],(0,0,0),12 if lo else 30)
    if lo: lathe('s2turn',[(.247,.44),(.247,2.5),(.232,2.52),(.212,7.12)],(0,0,0),12)
    else:
        for rows,g in(([(.455,.250),(1.5,.250),(2.50,.247)],lambda q:.93+.07*q**.7),([(2.50,.247),(2.53,.238),(4.6,.231),(6.97,.211)],lambda q:1-.085*q**.8)): grid('s2turn',[[(r*g(q)*math.cos(t),r*g(q)*math.sin(t),z) for z,r in rows] for t,q in zip(a,f)],[[(z/4,t*.12) for z,r in rows] for t in a])
        lathe('s2turn',[(.200,6.95),(.2135,6.965),(.2135,7.03),(.230,7.04),(.234,7.06),(.230,7.08),(.2115,7.09),(.2115,7.18)],(0,0,0),24)
        for k in range(4):
            t=pi/4+k*pi/2; [ball('s2turn',((.226-.0006*i)*math.cos(t),(.226-.0006*i)*math.sin(t),7.03-.088*i),(.040-.0018*i,.040-.0018*i,.054-.0012*i),n=4,m=5) for i in range(9)]
    lathe('s2turn',[(.2115,7.16),(.250,7.19),(.278,7.235),(.27,7.29),(.24,7.31)],(0,0,0),12 if lo else 40,mod=None if lo else (lambda a,k:1+.045*math.cos(10*a)*(0<k<4)))
    for k in range(4):
        th=k*pi/2; n_=np.array((math.cos(th),math.sin(th))); t_v=np.array((-math.sin(th),math.cos(th)))
        for q in(-1,1): al=th+q*.42; c=n_*.262+t_v*q*.232; ta=(-math.sin(al),math.cos(al)); na=(math.cos(al),math.sin(al)); volu(lambda u,v,d:(c[0]+ta[0]*u+na[0]*d,c[1]+ta[1]*u+na[1]*d,v),0.,7.20,.118,.03,q,lo,t=.12)
        lo or carve('s2turn',lambda u,v,d:(*(n_*(.268+d)+t_v*u),v),(-.10,.10,7.19,7.425),ACA,.075,13,thr=.03)
    O=[]
    for k in range(4):
        th=k*pi/2
        for w in((-.335,-.20,0,.20,.335) if not lo else (-.335,.335)): r=.335-.055*(1-(w/.335)**2); O.append((r*math.cos(th)-w*math.sin(th),r*math.sin(th)+w*math.cos(th)))
    O=np.array(O); O_=np.r_[O,O[:1]]; pr=[(.50,7.285),(.96,7.29),(1.02,7.31),(1.02,7.345),(.95,7.36),(.97,7.39),(1.03,7.42),(1.04,7.44)]; grid('s2oak',[[(p[0]*k,p[1]*k,z) for k,z in pr] for p in O_],[[(i*.09,z) for k,z in pr] for i in range(len(O_))]); MAIN()
[column(lo) for lo in(0,1)]; INST['smcol']=[(x,y,0,0) for y in(-381.6,-369.6) for x in(-11.,11.)]; solid('smcol',[(-.36,.36,-.36,.36,0,7.4)])
# ---------------- bar and lavatory. Nothing is known of either but their places on the plans: all of it guessed
BR=(-25.2,-15.5,-401.9,-389.25); LV=(15.3,25.15,-401.6,-389.2)
def plain(F,a,b,holes=(),dado=None): wallr('smw',F,a,b,0,8.3,holes,0.); [run('s2oak' if dado is None else 's2wm',F,p,q,[(0,0),(.05,0),(.05,.42),(.02,.47),(0,.47)],1 if p==a else 0,1 if q==b else 0) for p,q in cut(a,b,[(h[0]-.15,h[1]+.15) for h in holes if h[2]<.1])]
def hublot(F,u,v,r=.5):   # round light to the open deck
    c0=CID[0]; T=np.linspace(0,2*pi,17); grid('brass',[[F(u+q*math.cos(t),v+q*math.sin(t),d) for q,d in((r+.17,0),(r+.17,.05),(r+.10,.09),(r+.02,.07),(r,.0),(r,-.28))] for t in T],[[(0,0)]*6]*17); way(c0,nf(F)); poly('pane',F,[(u+r*math.cos(t),v+r*math.sin(t)) for t in T[:-1]],-.12); lamp(*F(u,v,-.35),90,(.90,.95,1.),.9,'AREA',h=.9,to=F(u,v-.5,4.))
ho=lambda u,r=.5:[(u-r,u+r,5.4-r,5.4+r)]
def holed(F,us,m='smw',r=.5):   # corners of the square hole round a round light
    for u in us: around(m,F,[(u-r,5.4),(u+r,5.4)]+[(u+r*math.cos(t),5.4+r*math.sin(t)) for t in np.linspace(0,pi,9)],u-r,u+r,5.4,5.4+r,0.); around(m,lambda a,b,d:F(a,10.8-b,d),[(u-r,5.4),(u+r,5.4)]+[(u+r*math.cos(t),5.4+r*math.sin(t)) for t in np.linspace(0,pi,9)],u-r,u+r,5.4,5.4+r,0.); hublot(F,u,5.4)
x0,x1,y0,y1=BR; f1=WX(x0,1); f2=WX(x1,-1); f3=WY(y0,1); f4=WY(y1,-1)
plain(f1,y0,y1,ho(-393.2)+ho(-398.2)); holed(f1,(-393.2,-398.2)); plain(f2,y0,y1,[(-393.45,-391.0,0,6.5)]); plain(f3,x0,x1,ho(-17.3)); holed(f3,(-17.3,)); plain(f4,x0,x1,[(p,q,3.34,6.80) for p,q in OP]); rect('smfloor',FL(0),x0,x1,y0,y1,0.,uv=fuv(x0,x1,y0,y1)); rect('s2ceil',CE(8.3),x0,x1,y0,y1,0.); surround('s2oak',f2,-393.45,-391.0,6.5)
[lam(x,y,8.3,70) for x,y in((-20.35,-392.6),(-20.35,-398.2))]
def bottles(F,a,b,z,seed,h=.92,d=.17):   # a row of bottles on a shelf
    r_=np.random.default_rng(seed); u=a+.14
    while u<b-.10:
        k=int(r_.integers(0,8)); m='smb'+str((2,2,3,1,3,2,1,3)[k]); hh=h*(1,.98,1.,.96,.98,.86,.84,.78)[k]; r=.125; n_=int(r_.integers(1,3))
        for _ in range(n_):
            if u>b-.10: break
            x,y,_z=F(u,0,d); GRP[0]='main'; BT[(m,k)].append((x,y,z,math.degrees(math.atan2(*(-np.subtract(F(0,0,1),F(0,0,0))[:2]))) if 0 else BTA[id(F)])); u+=.285
BT=defaultdict(list); BTA={}
def shelves(F,a,b,Z_,d,deg,seed):
    BTA[id(F)]=deg; box_=lambda p,q,v,w,e,f:slab('s2oak',F,p,q,v,w,e,f); [box_(p,p+.07,.0,Z_[-1]+1.25,0,d) for p in(a,b-.07)]; [slab('s2oak',F,a+.07,b-.07,v-.07,v,0,d-.02) for v in Z_]; slab('s2oak',F,a-.06,b+.06,Z_[-1]+1.25,Z_[-1]+1.36,0,d+.08); rect('s2oak',F,a+.07,b-.07,0,Z_[-1]+1.25,.012)
    for i,v in enumerate(Z_): v>1 and bottles(F,a+.10,b-.10,v,seed+i)
shelves(f3,-20.35,-18.05,(.10,1.25,2.45,3.65,4.85,6.0),.62,0.,3); shelves(f3,-22.75,-20.45,(.10,1.25,2.45,3.65,4.85,6.0),.62,0.,41); shelves(f2,-401.3,-394.3,(.10,1.25,2.45,3.65,4.85,6.0),.62,90.,20)
for m_,k in sorted(BT):
    n='smbot%d'%k
    for lo in(0,1): SHOW(n,lo); h=.92*(1,.98,1.,.96,.98,.86,.84,.78)[k]; r=.115; lathe(m_,[(r,0),(r,h*.60),(r*.80,h*.68),(r*.36,h*.78),(r*.34,h*.94),(r*.46,h*.95),(r*.46,h),(0,h)] if not lo else [(r,0),(r,h*.64),(r*.36,h*.78),(r*.36,h),(0,h)],(0,0,0),5 if lo else 11); c0=CID[0]; T=np.linspace(-.95,.95,2 if lo else 6); u0,v0=(k%4)/4,.5 if k<4 else 0.; grid('smlab',[[((r+.004)*math.sin(t),(r+.004)*(1. if lo else math.cos(t)),z) for z in(h*.14,h*.50)] for t in T[::-1]],[[(u0+.25*i/(len(T)-1),v0+.5*j) for j in(0,1)] for i in range(len(T))]); way(c0,(0,1.,0)); lo or lathe('smlab' if 0 else 'smpap',[(r*.40,h*.90),(r*.40,h*.985),(0,h*.99)],(0,0,0),7); MAIN()
    INST[n]=BT[(m_,k)]
# worktop and sink under the hatches, two casks on a stillage
slab('s2oak',f4,x0+.02,x1-3.1,3.0,3.14,0,1.75); wallr('s2wm',lambda u,v,d:f4(u,v,1.6+d),x0+.02,x1-3.1,0,3.0,(),0.); box('s2wm',x1-3.14,x1-3.1,y1-1.62,y1,0,3.0); ring('smgls',lambda u,v,d:(u,v,3.14+d),R(-23.9,-22.3,y1-1.45,y1-.35),[(0,.0),(0,.03),(.05,.03),(.06,-.45)]); rect('smgls',lambda u,v,d:(u,v,2.72+d),-23.85,-22.35,y1-1.4,y1-.4,0.); tube('brass',[(-23.1,y1-.18,3.14),(-23.1,y1-.18,3.85),(-23.1,y1-.35,3.97),(-23.1,y1-.62,3.90)],.03,6)
[box('s2oak',x0+.1,x0+1.9,y_,y_+.18,0,1.35) for y_ in(-399.9,-398.4,-396.9,-395.4)]
for yc in(-399.05,-396.05):
    lathe_(lambda u,v,d:(u,yc-1.05+d,v),'smcask',x0+1.02,2.05,0,[(.0,.10),(.66,.10),(.70,.0),(.78,.35),(.84,1.05),(.78,1.75),(.70,2.10),(.66,2.0),(0,2.0)],20); c0=CID[0]
    for q in(.18,.62,1.48,1.92): r=.735+.105*math.sin(pi*q/2.1); T=np.linspace(0,2*pi,21); c0=CID[0]; grid('smiron',[[(x0+1.02+(r+.012)*math.cos(t),yc-1.05+q+e,2.05+(r+.012)*math.sin(t)) for e in(-.06,.06)] for t in T],[[(0,0)]*2]*21); way(c0,('from',(x0+1.02,yc-1.05+q,2.05)))
    tube('brass',[(x0+1.02,yc-.96,1.55),(x0+1.02,yc-1.30,1.55),(x0+1.02,yc-1.36,1.42)],.035,6); tube('brass',[(x0+.90,yc-1.18,1.68),(x0+1.14,yc-1.18,1.68)],.022,5)
x0,x1,y0,y1=LV; f1=WX(x0,1); f2=WX(x1,-1); f3=WY(y0,1); f4=WY(y1,-1); plain(f1,y0,y1,[(-393.625,-391.175,0,6.5)],1); plain(f2,y0,y1,ho(-392.9)+ho(-397.9),1); holed(f2,(-392.9,-397.9)); plain(f3,x0,x1,ho(17.4),1); holed(f3,(17.4,)); plain(f4,x0,x1,(),1); rect('smlav',FL(0),x0,x1,y0,y1,0.,sc=(4.,4.)); rect('s2ceil',CE(8.3),x0,x1,y0,y1,0.); surround('s2wm',f1,-393.625,-391.175,6.5); [lam(x,y,8.3,70) for x,y in((18.2,-395.),(21.6,-398.6))]
import furn_service as FSV
def fit(n,rows):
    for lo in(0,1): SHOW('sv_'+n,lo); FSV.LIB[n]['far' if lo and FSV.LIB[n].get('far') else 'fn'](); MAIN()
    INST['sv_'+n]=rows
fit('stall_f_shut',[(20.75,y1,0,180.),(23.62,y1,0,180.)]); solid('sv_stall_f_shut',[(-1.4,1.4,0,4.6,0,6.6)]); fit('urinal_f',[(16.45,y0,0,0.),(18.45,y0,0,0.)]); solid('sv_urinal_f',[(-1.,1.,0,1.2,0,4.)]); fit('basin_f',[(x0,-396.2,0,-90.),(x0,-398.3,0,-90.)]); solid('sv_basin_f',[(-1.,1.,0,1.6,0,2.75)]); fit('mirror_bar',[(x0,-396.2,0,-90.),(x0,-398.3,0,-90.)]); fit('towel_c',[(x1,-395.6,0,90.)])
# ---------------- door leaves: hinge on the z axis, running along +x
def leafx(n,w,h,P,G_=()):
    for lo in(0,1):
        SHOW(n,lo); T=.07; [quad('s2lf',p,[(0,0),(.1,0),(.1,1),(0,1)]) for p in([(0,-T,0),(0,T,0),(0,T,h),(0,-T,h)],[(w,-T,0),(w,T,0),(w,T,h),(w,-T,h)],[(0,-T,h),(w,-T,h),(w,T,h),(0,T,h)])]
        for s,F in((1,lambda u,v,d:(u,T+d,v)),(-1,lambda u,v,d:(u,-T-d,v))):
            wallr('s2lf',F,0,w,0,h,[tuple(g) for g in G_],0.,turn=True); [pan(F,*p,field=.09) for p in P]
            for a,b,c,e in G_: ring('s2oak',F,R(a,b,c,e),[(-.05,0),(-.05,.02),(-.02,.03),(.015,.0),(.02,-.05)]); rect('obs',F,a,b,c,e,-.045,sc=(2.,2.))
            x=w-.16; lathe_(F,'brass',x,2.96,0.,[(.07,0),(.07,.012),(.025,.02),(.022,.08),(.05,.10),(.068,.13),(.055,.165),(0,.18)],6 if lo else 12); lo or (lathe_(F,'brass',x,2.62,0.,[(.035,0),(.035,.010),(0,.012)],8),slab('dark',F,x-.007,x+.007,2.59,2.635,.0,.014))
        MAIN()
leafx('smleafa',2.59,6.44,[(.22,1.21,.72,2.55),(1.38,2.37,.72,2.55)],[(.22,1.21,3.36,5.52),(1.38,2.37,3.36,5.52),(.22,1.21,5.76,6.20),(1.38,2.37,5.76,6.20)])
leafx('smleafb',2.39,6.44,[(.24,2.15,.72,2.62),(.24,2.15,3.32,6.18)])
for n,rows in PIL.items(): INST[n]=rows
# ---------------- seats and tables, after the two photographs
arcs=lambda P:np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.asarray(P,float),axis=0),axis=1))]
def outn(L): T=np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.c_[T[:,1],-T[:,0]]; return N*np.sign((N*L).sum(1).mean())
def hide(G_,D=None,l=None,m='morocco'):   # leather over a grid of points, at true scale
    c0=CID[0]; G_=[[tuple(p) for p in g] for g in G_]; l=arcs([g[len(g)//2] for g in G_]) if l is None else l; grid(m,G_,[[(q/LS,k/LS) for k in arcs(g)] for g,q in zip(G_,l)]); D is not None and way(c0,D)
def capm(g,out,lo):   # stuffed end of an arm
    g=np.asarray(g,float); c=g.mean(0); K=[(1.,0.),(.90,.75),(.62,1.),(0.,1.05)] if not lo else [(1.,0.),(0.,.8)]; Q_=np.r_[g,g[:1]]; c0=CID[0]; grid('morocco',[[tuple(c+(p-c)*k+np.array((0,out*h,0))) for k,h in K] for p in Q_],[[((c[0]+(p[0]-c[0])*k)/LS,(c[2]+(p[2]-c[2])*k)/LS) for k,h in K] for p in Q_]); way(c0,(0,1.,0))
def leg4(C,W,m='s2oak'): K=[(-1,-1),(1,-1),(1,1),(-1,1),(-1,-1)]; L=arcs(C); grid(m,[[(c[0]+w*a,c[1]+w*b,c[2]) for a,b in K] for c,w in zip(C,W)],[[(q/4,j*.06+c[0]*.1) for j in range(5)] for q,c in zip(L,C)])
def hold(x,y): lathe('brass',[(.062,0),(.05,.022),(.018,.03),(.018,.075),(.036,.10),(0,.135)],(x,y,0),6)   # brass fitting that held it to the deck in a seaway
def tub(lo):   # tub chair: rolled back falling in one line to the arms, bowed seat, square legs in front, sabre legs behind
    SHOW('smtubchair',lo); a=1.02; n1,n2=(1,5) if lo else (4,14); L=[(-a,y) for y in np.linspace(.66,-.10,n1+1)[:-1]]+[(-a*math.cos(t),-.10-.98*math.sin(t)) for t in np.linspace(0,pi,n2+1)]+[(a,y) for y in np.linspace(-.10,.66,n1+1)[1:]]; L=np.array(L); N=outn(L); l=arcs(L); H=[2.0+.60*smo((.52-y)/1.46) for x,y in L]
    pr=lambda h:[(-.13,1.02),(-.10,1.40),(-.035,h-.32),(.0,h-.20),(.075,h-.155),(.105,h-.06),(.07,h+.02),(-.01,h+.045),(-.095,h+.0),(-.135,h-.10),(-.155,h-.28),(-.21,min(1.82,h-.42)),(-.27,1.42)] if not lo else [(-.13,1.02),(.0,h-.20),(.10,h-.06),(-.01,h+.04),(-.135,h-.10),(-.27,1.42)]
    G_=[[(p[0]+n[0]*o,p[1]+n[1]*o,z) for o,z in pr(h)] for p,n,h in zip(L,N,H)]; hide(G_,None,l); [capm(g,.05,lo) for g in(G_[0],G_[-1])]
    fr=np.array([(x,.74+.30*math.cos(x/.90*pi/2)) for x in np.linspace(.90,-.90,4 if lo else 11)]); fr=np.r_[[(a-.115,.60)],fr,[(-a+.115,.60)]]; Nf=outn(fr); hide([[(p[0]+n[0]*o,p[1]+n[1]*o,z) for o,z in(((0,1.02),(.03,1.20),(.025,1.36),(-.02,1.46)) if not lo else ((0,1.02),(0,1.46)))] for p,n in zip(fr,Nf)],(0,1.,0))
    O=[tuple(p) for p in L-N*.235 if p[1]<.55]; O=O[::2] if not lo else O; cushion('morocco',O+[tuple(p) for p in fr[1:-1]],1.36,1.55,crown=.10,S=(LS,LS),lo=lo,soft=.06)
    for s in(-1,1): leg4([(s*.80,.72,1.03),(s*.80,.725,.62),(s*.80,.735,.245),(s*.80,.735,.24),(s*.80,.735,.20),(s*.80,.74,0)] if not lo else [(s*.80,.72,1.03),(s*.80,.74,0)],[.085,.064,.046,.060,.058,.042] if not lo else [.08,.045]); leg4([(s*.56,-.70,1.05),(s*.575,-.78,.72),(s*.60,-.84,.40),(s*.66,-.99,0)] if not lo else [(s*.56,-.70,1.05),(s*.66,-.99,0)],[.078,.070,.060,.050] if not lo else [.075,.05])
    if lo: return MAIN()
    z=lambda P,q:np.c_[P,np.full(len(P),q)]; z0=lambda n:np.c_[n,np.zeros(len(n))]; nails(z(L-N*.121,1.055),z0(N)); nails(z(fr+Nf*.006,1.055),z0(Nf)); nails(np.c_[L+N*.003,np.array(H)-.215],z0(N),gap=.075,r=.013); [nails([(s*(a-.118),.668,1.08),(s*(a-.085),.668,1.45),(s*(a-.02),.668,1.80)],(0,1.,0),r=.018) for s in(-1,1)]
    for i in(n1+3,len(L)-n1-4): tube('smpipe',[tuple(np.array(p)+np.array((*N[i],0))*.002) for p in G_[i][:9]],.008,3,cap=False)
    hold(.72,.86); hold(-.60,-1.10); MAIN()
def oakch(lo):   # open chair of oak: moulded drum, yoke rail with scrolled ends, wavy splats, cabriole legs
    SHOW('smoakchair',lo); m='s2turn'; lathe(m,[(.70,1.36),(.83,1.35),(.85,1.38),(.835,1.42),(.865,1.45),(.875,1.49),(.865,1.53),(.84,1.55),(.855,1.58),(.845,1.61),(.79,1.63)] if not lo else [(.70,1.36),(.86,1.36),(.86,1.60),(.79,1.63)],(0,0,0),10 if lo else 22); cushion('morocco',[(.795*math.cos(t),.795*math.sin(t)) for t in np.linspace(0,2*pi,(9 if lo else 19))[:-1]],1.60,1.71,crown=.08,S=(LS,LS),lo=lo,soft=.05)
    U=[(-.87,y) for y in((.46,.2) if lo else (.46,.30,.12))]+[(-.87*math.cos(t),-.02-.86*math.sin(t)) for t in np.linspace(0,pi,6 if lo else 17)]+[(.87,y) for y in((.2,.46) if lo else (.12,.30,.46))]; U=np.array(U); N=outn(U); Zr=[2.44+.07*smo((.4-y)/1.2) for x,y in U]; loft(m,np.c_[U,Zr],np.c_[N,np.zeros(len(U))],[(-.12,-.03),(-.10,-.045),(.09,-.045),(.11,-.005),(.10,.035),(-.10,.04)] if not lo else [(-.11,-.04),(.10,-.04),(.10,.04),(-.11,.04)])
    T=np.linspace(pi*.20,pi*.80,5 if lo else 13); loft(m,[(-.89*math.cos(t),-.02-.88*math.sin(t),2.50) for t in T],[(-math.cos(t),-math.sin(t),0) for t in T],[(-.05,.02),(.07,.02),(.115,-.18),(.09,-.235),(.03,-.235),(-.01,-.10)],tw=(.30,.85,1.,1.,1.,.85,.30))
    for s in(-1,1):
        x=s*.87; tube(m,[(x-.11,.50,2.375),(x+.11,.50,2.375)],.092,6 if lo else 11); leg=[(s*.60,.52,1.37),(s*.685,.605,1.14),(s*.665,.585,.75),(s*.615,.53,.36),(s*.63,.55,.14),(s*.70,.63,.055)]; tube(m,leg if not lo else [leg[0],leg[1],leg[3],leg[5]],[.085,.10,.066,.048,.050,.062] if not lo else [.08,.09,.05,.05],7 if not lo else 4); tube(m,[(s*.52,-.54,1.37),(s*.56,-.64,.70),(s*.645,-.81,0)],[.072,.062,.050],7 if not lo else 4)
        S_=[(x,.42,2.33),(x,.47,2.20),(x,.385,2.05),(x,.275,1.95),(x,.245,1.84),(x,.32,1.74),(x,.40,1.63)]; loft(m,crom(S_,2) if not lo else S_[::3],(1,0,0),[(-.055,-.04),(.055,-.04),(.055,.04),(-.055,.04)])
        if not lo:
            for o in(-1,1): Fv=(lambda x,o,q,y,z:lambda u,v,d:(x+o*(q+d),y+u,z+v)); volu(Fv(x,o,.11,.50,2.375),0,0,.088,.002,1,t=.01); volu(Fv(x,o,.055,.335,1.715),0,0,.062,.004,-1,True,t=.05)
            box(m,x-.075 if s<0 else x-.045,x+.045 if s<0 else x+.075,.27,.41,1.335,1.63); ball(m,(s*.735,.66,1.20),(.05,.05,.075),n=4,m=6); ball(m,(s*.745,.68,.05),(.045,.05,.048),n=4,m=6); hold(s*.60,-.95) if s>0 else hold(-.80,.55)
    for g in((-80,-52,-24,24,52,80) if not lo else (-66,-24,24,66)):
        t=math.radians(g); n_=np.array((math.sin(t),-math.cos(t))); tg=(math.cos(t),math.sin(t),0); k=8 if not lo else 2; P=[(*(n_*(.80+.075*q)+np.array((0,-.02*q))),1.60+.86*q) for q in np.linspace(0,1,k)]; loft(m,P,tg,[(-.066,-.02),(.066,-.02),(.066,.02),(-.066,.02)],tw=(1.1,.62,.70,1.25,1.15,.60,.70,1.15) if not lo else None,caps=False)
    if not lo: [loft(m,[(s*w,-.80-.095*q,1.60+.86*q) for w,q in((.045,0),(.11,.18),(.15,.36),(.085,.55),(.05,.70),(.10,.86),(.13,1.))],(1.,0,0),[(-.022,-.02),(.022,-.02),(.022,.02),(-.022,.02)],caps=False) for s in(-1,1)]
    MAIN()
def foot(lo):
    lathe('smiron',[(.13,2.30),(.13,2.27),(.085,2.23),(.083,2.06),(.118,2.04),(.122,2.0),(.10,1.97),(.084,1.95),(.084,1.66),(.12,1.64),(.126,1.60),(.10,1.56),(.088,1.54),(.088,1.22),(.13,1.20),(.14,1.15),(.11,1.10),(.10,1.05),(.105,.85),(.15,.72),(.15,.56),(.10,.44),(.06,.36),(0,.34)] if not lo else [(.13,2.30),(.085,2.2),(.085,1.2),(.13,1.12),(.10,1.0),(.14,.6),(0,.34)],(0,0,0),5 if lo else 12)
    for k in range(4):
        a=k*pi/2+pi/4; c,s=math.cos(a),math.sin(a); C=[(.10,.80),(.20,.92),(.28,.80),(.30,.55),(.40,.30),(.55,.15),(.70,.125),(.78,.19),(.74,.27),(.67,.24)]; r=[.035,.05,.056,.055,.052,.052,.048,.040,.030,.020]
        if lo: C=C[1::3]; r=r[1::3]
        tube('smiron',[(c*q,s*q,z) for q,z in C],r,4 if lo else 5); lo or (tube('smiron',[(c*q,s*q,z) for q,z in((.31,.54),(.215,.38),(.27,.25),(.345,.31),(.30,.36))],[.034,.034,.030,.024,.014],4),ball('smiron',(c*.56,s*.56,.075),(.07,.07,.07),n=3,m=6))
def table(n,O,lo):   # moulded oak rim round a darker field, on an iron foot
    SHOW(n,lo); P=[(x,y,0) for x,y in O]; sweep('s2oak',P,[(-.10,2.29),(0,2.29),(.022,2.315),(.004,2.345),(.026,2.375),(.006,2.405),(-.006,2.44),(-.075,2.446),(-.085,2.440)] if not lo else [(-.10,2.29),(.02,2.30),(0,2.44),(-.085,2.440)],closed=True); I=[tuple(p) for p in inset(O,.084)]; poly('smtop',FL(2.440),I,0.,sc=(1.6,1.6)); c0=CID[0]; poly('s2base',CE(2.295),[tuple(p) for p in inset(O,.09)],0.); foot(lo); MAIN()
SQT=lambda h=1.15,c=.16:[(-h+c,-h),(h-c,-h),(h,-h+c),(h,h-c),(h-c,h),(-h+c,h),(-h,h-c),(-h,-h+c)]; LGT=[(-1.34,-1.15),(1.34,-1.15),(1.5,-.99),(1.5,.99),(1.34,1.15),(-1.34,1.15),(-1.5,.99),(-1.5,-.99)]; RNT=lambda n,r=1.1:[(r*math.cos(t),r*math.sin(t)) for t in np.linspace(0,2*pi,n+1)[:-1]]
def armch(lo):   # high armchair: one bent oak frame, nailed leather on both faces of the back, low padded arms on turned supports
    SHOW('smarmchair',lo); k=1 if lo else 3; yb=lambda z:-.82-.15*max(0,1-z)**2-.20*max(0,(z-1)/1.9)**1.2; P=[(-.80,0.),(-.805,.55),(-.81,1.1),(-.815,1.7),(-.83,2.40),(-.812,2.65),(-.70,2.795),(-.40,2.862),(0,2.88)]; P=P+[(-x,z) for x,z in P[-2::-1]]; P=P if not lo else [P[i] for i in(0,3,5,6,8,10,11,13,16)]; loft('s2oak',crom([(x,yb(z),z) for x,z in P],k) if not lo else [(x,yb(z),z) for x,z in P],(0,1.,0),[(-.055,-.06),(.05,-.06),(.062,0),(.05,.06),(-.055,.06)] if not lo else [(-.055,-.06),(.055,-.06),(.055,.06),(-.055,.06)])
    F=lambda u,v,d:(u,yb(v)+d,v); C2=[(x,z) for x,_,z in crom([(x,0.,z) for x,z in P],k)] if not lo else P; P2=[tuple(p) for p in inset([(-.813,1.498),(.813,1.498)]+[(float(x),float(z)) for x,z in C2 if z>1.60][::-1],.042)]; slabp('morocco',F,P2,-.035,.085,.035,sc=(LS,LS),k=1); loft('s2oak',[(-.79,yb(1.5),1.50),(.79,yb(1.5),1.50)],(0,1.,0),[(-.05,-.06),(.05,-.06),(.05,.06),(-.05,.06)],caps=False)
    cushion('morocco',rbox(-.80,.80,-.74,.98,.10,2 if lo else 3),.90,1.27,crown=.11,S=(LS,LS),lo=lo,soft=.07); sweep('s2oak',[(-.81,-.76,0),(.81,-.76,0),(.81,.96,0),(-.81,.96,0)],[(-.10,.79),(0,.79),(.02,.81),(.02,.87),(-.01,.90),(-.10,.90)],closed=True)
    for s in(-1,1):
        C=[(s*.83,yb(1.95)+.04,1.98),(s*.89,-.58,1.75),(s*.925,-.15,1.62),(s*.925,.30,1.62),(s*.915,.60,1.70),(s*.905,.72,1.64)]; loft('s2oak',crom(C,k) if not lo else C[::2]+[C[-1]],(1,0,0),[(-.075,-.04),(.075,-.04),(.088,0),(.075,.04),(-.075,.04),(-.088,0)] if not lo else [(-.08,-.04),(.08,-.04),(.08,.04),(-.08,.04)]); lathe('s2turn',[(.055,1.24),(.06,1.27),(.036,1.295),(.066,1.36),(.076,1.415),(.040,1.49),(.056,1.52),(.038,1.555),(.044,1.63)] if not lo else [(.05,1.24),(.07,1.42),(.04,1.63)],(s*.87,.55,0),9 if not lo else 4); lathe('s2turn',[(.09,.80),(.058,.75),(.082,.70),(.075,.54),(.046,.24),(.064,.19),(.05,.10),(.056,0)] if not lo else [(.08,.80),(.05,0)],(s*.72,.86,0),9 if not lo else 4); box('s2oak',s*.87-.06,s*.87+.06,.49,.61,.80,1.25)
        if not lo: w=np.sin(np.linspace(-1,1,7)*pi/2); c=(s*.925,.08,1.645); grid('morocco',[[(c[0]+.082*u,c[1]+.40*v,c[2]+.09*max(0,1-u*u)**.5*max(0,1-v**4)**.5) for v in np.linspace(-1,1,9)] for u in w],[[((c[0]+.1*u)/LS,(c[1]+.4*v)/LS) for v in np.linspace(-1,1,9)] for u in w]); nails([(c[0]+.088*math.cos(t),c[1]+.41*math.sin(t),c[2]+.012) for t in np.linspace(0,2*pi,17)],[(math.cos(t),math.sin(t),.3) for t in np.linspace(0,2*pi,17)],gap=.10,r=.018)
    if not lo:
        Q_=[tuple(p) for p in inset(P2,.060)]; Q_+=Q_[:1]; nails([F(*p,.084) for p in Q_],(0,1.,0),gap=.092,r=.019); nails([F(*p,-.034) for p in Q_],(0,-1.,0),gap=.092,r=.019); nails([(-.804,-.70,.945),(-.804,.44,.945)],(-1.,0,0),gap=.105); nails([(.804,-.70,.945),(.804,.44,.945)],(1.,0,0),gap=.105); nails([(-.72,.984,.945),(.72,.984,.945)],(0,1.,0),gap=.105); nails([(-.72,-.744,.945),(.72,-.744,.945)],(0,-1.,0),gap=.105); hold(.72,1.0); hold(-.80,-1.1)
    MAIN()
def sofa(lo):   # sofa under the great windows: shaped oak frame, back in three widths of leather, close nails
    SHOW('smsettee',lo); h=[(-2.93,.10,1.00),(-2.93,.06,1.55),(-2.93,-.12,2.05),(-2.90,-.42,2.50),(-2.80,-.66,2.74),(-2.60,-.80,2.80),(-2.25,-.86,2.80),(-1.98,-.87,2.82),(-1.84,-.87,2.93),(-1.66,-.88,2.965),(-.90,-.88,2.99)]; h=h if not lo else [h[i] for i in(0,2,4,6,9)]; C=np.array(h+[(0,-.88,3.0)]+[(-x,y,z) for x,y,z in h[::-1]]); C[:,2]+=.10*np.clip((C[:,2]-1.3)/1.2,0,1); N=outn(C[:,:2]); N[0]=(-1,0); N[-1]=(1,0); N3=np.c_[N,np.zeros(len(N))]; loft('s2oak',C,N3,[(-.055,-.065),(.045,-.065),(.065,0),(.045,.065),(-.055,.065)] if not lo else [(-.055,-.06),(.055,-.06),(.055,.06),(-.055,.06)])
    c1=C[1:-1]; n_=N3[1:-1]; K=np.linspace(0,1,2 if lo else 6); c0=CID[0]; hide([[tuple(np.array((p[0],p[1],0))-n*(.03+.13*math.sin(pi*min(1,.12+.88*(1-t)))**.7)+np.array((0,0,1.30+(p[2]-.05-1.30)*t))) for t in K] for p,n in zip(c1,n_)],(0,1.,0)); hide([[(p[0]+n[0]*.02,p[1]+n[1]*.02,z) for z in(.98,p[2]-.03)] for p,n in zip(c1,n_)],(0,-1.,0))
    cushion('morocco',rbox(-2.84,2.84,-.74,.98,.14,2 if lo else 3,0.,1 if lo else 5),1.02,1.46,crown=.10,S=(LS,LS),lo=lo,soft=.07); sweep('s2oak',[(-2.85,-.80,0),(2.85,-.80,0),(2.85,.95,0),(-2.85,.95,0)],[(-.10,.92),(0,.92),(.02,.945),(.02,1.0),(-.01,1.02),(-.10,1.02)],closed=True)
    for x in(-2.70,-.92,.92,2.70): s=1 if x>0 else -1; tube('s2turn',[(x,.78,.95),(x+s*.03,.90,.78),(x+s*.02,.86,.45),(x,.82,.16),(x+s*.02,.92,.05)] if not lo else [(x,.80,.95),(x,.86,.05)],[.085,.10,.060,.046,.058] if not lo else .06,7 if not lo else 4); leg4([(x,-.72,.95),(x,-.80,.4),(x,-.92,0)] if not lo else [(x,-.72,.95),(x,-.92,0)],[.07,.055,.045] if not lo else [.065,.045])
    if not lo:
        I=[i for i in range(1,len(C)-1)]; nails([C[i]-N3[i]*.075-np.array((0,0,.095)) for i in I],[-N3[i]+np.array((0,0,.0)) for i in I],gap=.105,r=.021); nails([(-2.76,.984,1.065),(2.76,.984,1.065)],(0,1.,0),gap=.095); [nails([(s*2.844,.9,1.065),(s*2.844,-.1,1.065)],(s,0,0),gap=.095) for s in(-1,1)]
        for s in(-1,1): tube('smpipe',[(s*.95,.995,1.05),(s*.95,1.0,1.35),(s*.95,.90,1.52),(s*.95,.5,1.555),(s*.95,-.2,1.555),(s*.95,-.62,1.51),(s*.95,-.70,1.75),(s*.95,-.70,2.2),(s*.95,-.75,2.6),(s*.95,-.83,2.92)],.010,3,cap=False)
        [hold(x,1.05) for x in(-2.2,2.2)]
    MAIN()
def write(lo):   # writing table against the wall (y=0): rack for paper, brass lamp with a flared shade
    SHOW('smwriting',lo); w,d=1.68,1.55; sweep('s2oak',[(-w,.05,0),(w,.05,0),(w,d,0),(-w,d,0)],[(-.2,2.36),(0,2.36),(.03,2.38),(.035,2.42),(.015,2.455),(-.10,2.46)],closed=True); rect('smtop',FL(2.458),-w+.09,w-.09,.14,d-.09,0.,sc=(1.6,1.6)); box('s2oak',-w+.12,w-.12,.14,d-.14,2.02,2.36); [slab('s2oak',WY(d-.12,1),*q,-.02,0.) for q in((-w+.12,-1.45,2.02,2.36),(-.1,.1,2.02,2.36),(1.45,w-.12,2.02,2.36),(-1.45,-.1,2.02,2.06),(-1.45,-.1,2.33,2.36),(.1,1.45,2.02,2.06),(.1,1.45,2.33,2.36))]; [pan(WY(d-.12,1),a,b,2.06,2.33,field=.03,rise=.006) for a,b in((-1.45,-.1),(.1,1.45))]; [lathe_(WY(d-.12,1),'brass',x,2.195,.03,[(.02,0),(.018,.03),(.036,.05),(.03,.08),(0,.09)],7) for x in(-.78,.78)]
    for x in(-w+.22,w-.22):
        for y in(.26,d-.24): lathe('s2turn',[(.10,2.36),(.10,2.0),(.06,1.97),(.09,1.93),(.06,1.88),(.085,1.62),(.05,.44),(.072,.40),(.048,.34),(.055,.10),(.04,0)] if not lo else [(.09,2.2),(.05,0)],(x,y,0),9 if not lo else 4)
    AR=[(-.52,0),(.52,0),(.50,.08),(.42,.16),(.40,.52),(.33,.64),(.18,.70),(0,.74),(-.18,.70),(-.33,.64),(-.40,.52),(-.42,.16),(-.50,.08)]
    for y0 in(.30,.62): slabp('s2oak',lambda u,v,q:(u,y0+q,2.46+v),AR,-.022,.022,.008,k=1); lo or ring('s2oak',lambda u,v,q:(u,y0+.022+q,2.46+v),[(x*.70,.10+z*.72) for x,z in AR[2:-1]],[(0,0),(.01,.012),(.035,.0)])
    [box('smpap',-.36,.36,.36+k*.055,.37+k*.055,2.47,2.90+.05*k) for k in range(4)]; slab('smtop',FL(2.462),-.62,.62,.80,1.36,0,.012); rect('smpap',FL(2.476),-.54,.54,.84,1.32,0.); [(lathe('smink',[(.075,2.462),(.08,2.48),(.07,2.55),(.035,2.57),(0,2.572)],(x,.80,0),6 if lo else 10),lo or lathe('brass',[(.036,2.57),(.042,2.585),(.036,2.61),(.012,2.625),(0,2.64)],(x,.80,0),8)) for x in(-.95,.95)]; lo or tube('smink',[(.75,1.25,2.475),(1.02,.98,2.475)],.012,4)
    lathe('brass',[(0,2.46),(.17,2.46),(.17,2.49),(.12,2.52),(.06,2.56),(.035,2.64),(.05,2.74),(.075,2.86),(.05,3.0),(.026,3.10),(.036,3.20),(.022,3.28),(.020,4.08),(.0,4.10)] if not lo else [(.17,2.46),(.05,2.6),(.02,4.06)],(0,.46,0),12 if not lo else 5); t=np.linspace(0,2*pi,9 if lo else 29); r_=lambda a:.475+.02*math.cos(7*a)
    for m,o in(('smshg',.006),('smshw',-.006)): c0=CID[0]; grid(m,[[(q*math.cos(a),.46+q*math.sin(a),z+o) for q,z in((r_(a),4.00),(r_(a)-.02,4.04),(.30,4.17),(.14,4.32),(.055,4.40))] for a in t],[[(0,0)]*5]*len(t)); way(c0,(0,0,1.) if o>0 else (0,0,-1.))
    lathe('brass',[(.055,4.40),(.06,4.42),(.03,4.44),(.02,4.48),(0,4.49)],(0,.46,0),8); ball('bulb',(0,.46,4.13),(.07,.07,.09),n=4,m=8); MAIN()
for lo in(0,1): tub(lo); oakch(lo); table('smtable',SQT(),lo); table('smtablelong',LGT,lo); table('smroundtable',RNT(12 if lo else 32),lo); armch(lo); sofa(lo); write(lo)
face=lambda p,t:math.degrees(math.atan2(-(t[0]-p[0]),t[1]-p[1])); rj=np.random.default_rng(12); T4=[(-7.4,-376.7),(7.4,-376.7),(18.15,-370.75),(-18.55,-371.0),(-18.7,-379.3),(18.3,-379.6),(.6,-372.1),(.6,-381.2)]; TB,OK_,TA=[],[],[]
for t in T4:
    for a in(45,135,225,315): q=math.radians(a+rj.uniform(-3,3)); r=2.22+rj.uniform(-.04,.10); p=(t[0]+r*math.cos(q),t[1]+r*math.sin(q)); TB.append((*p,0,face(p,t)+float(rj.uniform(-5,5))))
SQ0=[(-.1,-365.5),(-28.25,-385.35),(28.4,-385.35),(-27.75,-362.85),(27.85,-362.85)]; LG0=[(-18.9,-363.35),(19.1,-362.25),(-6.8,-390.2),(6.1,-390.2),(20.45,-384.75)]; DY=-373.35
for p,q in(((-21.35,-363.9),(-19,-363.4)),((-19.2,-365.75),(-19.0,-363)),((-16.15,-363.15),(-19,-363.4)),((16.35,-362.2),(19,-362.3)),((18.65,-364.55),(18.65,-362)),((21.95,-362.4),(19,-362.3)),((-2.25,-365.5),(0,-365.5)),((2.05,-365.45),(0,-365.5)),((-7.9,-388.0),(-7.9,-390)),((-5.75,-388.0),(-5.75,-390)),((-4.3,-390.2),(-6,-390.2)),((5.05,-388.0),(5.05,-390)),((7.2,-388.0),(7.2,-390)),((3.6,-390.2),(5,-390.2)),
 ((-29.0,DY-2.75),(-29.4,DY)),((-29.0,DY+2.75),(-29.4,DY)),((29.2,DY-2.75),(29.6,DY)),((29.2,DY+2.75),(29.6,DY)),((-26.0,-384.7),(-28,-385.1)),((28.35,-383.1),(28.35,-385)),((26.15,-385.0),(28,-385.2)),((-25.5,-363.25),(-27.7,-362.9)),((-27.35,-365.1),(-27.7,-362.9)),((25.6,-363.25),(27.8,-362.9)),((27.55,-365.1),(27.8,-362.9)),((17.95,-384.75),(20,-384.75)),((22.95,-384.75),(20,-384.75))): OK_.append((*p,0,face(p,q)+float(rj.uniform(-6,6))))
for p,q in(((-28.7,-379.3),(-20,-379.3)),((-25.1,-375.15),(-25.1,-372)),((-24.9,-370.1),(-24.9,-374)),((-28.7,-367.6),(-20,-367.4)),((28.9,-379.3),(20,-379.3)),((24.9,-375.05),(24.9,-372))): TA.append((*p,0,face(p,q)))
INST['smtubchair']=TB; INST['smoakchair']=OK_; INST['smarmchair']=TA; INST['smtable']=[(*t,0,45.) for t in T4]+[(*t,0,0.) for t in SQ0]; INST['smtablelong']=[(*t,0,0.) for t in LG0]; INST['smroundtable']=[(-25.0,-372.2,0,0.),(25.0,-372.2,0,0.)]; INST['smsettee']=[(-19.7,YF-1.07,0,180.),(-8.15,YA+1.07,0,0.),(7.4,YA+1.07,0,0.),(20.45,YA1+1.07,0,0.)]; INST['smwriting']=[(XP+.12,DY,0,-90.),(XS-.12,DY,0,90.)]; [lamp(s*30.37+(.1 if s>0 else 0),DY,4.13,38,(1,.84,.64),.09) for s in(-1,1)]
solid('smtubchair',[(-1.05,1.05,-1.1,.95,0,2.6)]); solid('smoakchair',[(-.95,.95,-.95,.70,0,2.6)]); solid('smarmchair',[(-.95,.95,-1.05,.95,0,2.9)]); solid('smtable',[(-1.1,1.1,-1.1,1.1,0,2.45)]); solid('smtablelong',[(-1.45,1.45,-1.1,1.1,0,2.45)]); solid('smroundtable',[(-.95,.95,-.95,.95,0,2.45)]); solid('smsettee',[(-2.95,2.95,-1.0,1.0,0,2.9)]); solid('smwriting',[(-1.7,1.7,0,1.6,0,3.2)])
# ---------------- what stands on the tables: carafes, glasses, cups and match stands as in both photographs, cards for the game that Beesley saw
def small_(lo):
    n=6 if lo else 12; SHOW('smtum',lo); lathe('pane',[(.098,.02),(.116,.32),(.106,.32),(.090,.04)],(0,0,0),n); lathe('smgls',[(.098,0),(.099,.03),(0,.034)],(0,0,0),n); lo or tube('smgls',[(.111*math.cos(t),.111*math.sin(t),.32) for t in np.linspace(0,2*pi,15)],.006,3,cap=False); MAIN()
    SHOW('smwhisky',lo); lathe('pane',[(.098,.02),(.116,.32),(.106,.32),(.090,.04)],(0,0,0),n); lathe('smwhi',[(.092,.03),(.098,.13),(0,.131)],(0,0,0),n); lathe('smgls',[(.098,0),(.099,.028),(0,.03)],(0,0,0),n); lo or tube('smgls',[(.111*math.cos(t),.111*math.sin(t),.32) for t in np.linspace(0,2*pi,15)],.006,3,cap=False); MAIN()
    SHOW('smcarafe',lo); lathe('pane',[(.10,.012),(.165,.02),(.200,.07),(.212,.14),(.195,.215),(.145,.295),(.088,.36),(.064,.42),(.059,.50),(.064,.555),(.088,.61),(.104,.635)] if not lo else [(.18,.01),(.21,.13),(.06,.45),(.10,.635)],(0,0,0),30 if not lo else 8,mod=None if lo else (lambda a,k:1+.040*math.cos(15*a)*(1<k<6))); lathe('smgls',[(.10,0),(.165,.006),(.15,.022),(0,.026)],(0,0,0),n); lo or [tube('smgls',[(q*math.cos(a),q*math.sin(a),z) for a in np.linspace(0,2*pi,19)],w,3,cap=False) for q,z,w in((.103,.635,.008),(.168,.255,.0035),(.062,.44,.005))]; MAIN()   # cut glass, as in Bedford Lemere's picture
    SHOW('smcup',lo); lathe('smchi',[(.075,0),(.085,.012),(.15,.024),(.215,.052),(.220,.060),(.205,.056),(.10,.024),(0,.022)] if not lo else [(.075,0),(.215,.055),(0,.022)],(0,0,0),n+4 if not lo else 7); lathe('smchi',[(.062,.024),(.066,.045),(.10,.065),(.128,.115),(.138,.175),(.145,.215),(.138,.215),(.122,.12),(.09,.075),(0,.066)] if not lo else [(.06,.022),(.12,.09),(.145,.215),(0,.08)],(0,0,0),n+2 if not lo else 6); lo or tube('smchi',[(.13,0,.17),(.19,0,.17),(.20,0,.12),(.16,0,.08),(.11,0,.08)],.012,4,cap=False); MAIN()
    SHOW('smmatch',lo); lathe('smchi',[(0,0),(.20,0),(.225,.03),(.215,.04),(.19,.018),(0,.016)] if not lo else [(.21,0),(.22,.04),(0,.02)],(0,0,0),n); lathe('smchi',[(.075,.016),(.085,.05),(.068,.09),(.066,.20),(.080,.22),(.055,.22),(.050,.12),(0,.12)] if not lo else [(.08,.016),(.075,.22),(0,.2)],(0,0,0),n-2); MAIN()
for lo in(0,1): small_(lo)
TT=2.447; IT=defaultdict(list); at=lambda n,t,dx,dy,a=0.:IT[n].append((t[0]+dx,t[1]+dy,TT,a))
for i,t in enumerate(T4+SQ0+LG0): at('smmatch',t,.0 if i%3 else .30,-.22 if i%2 else .25); i%2==0 and at('smcarafe',t,-.30,.34); [at('smtum',t,*q) for q in(((.42,.30),(.55,-.35)) if i%3 else ((-.50,-.38),))]; i%4==1 and at('smcup',t,-.42,-.30,50.*i)
[at('smtum',(x,-386.42),0,0) or IT['smtum'].append((*IT['smtum'].pop()[:2],3.165,0.)) for x in np.r_[np.arange(-24.7,-21.2,.36),np.arange(-19.6,-16.0,.36)]]; IT['smcarafe']+=[(-20.6,-386.6,3.165,0.),(-20.15,-386.85,3.165,0.)]; IT['smwhisky']+=[(T4[3][0]+a,T4[3][1]+b,TT,0.) for a,b in((.86,-.28),(-.34,.84))]
for n in list(IT): IT[n]=[p for p in IT[n] if not (n!='smwhisky' and abs(p[0]-T4[3][0])<.8 and abs(p[1]-T4[3][1])<.8 and n!='smmatch')]; INST[n]=IT[n]
INST['smmatch']=[p for p in INST['smmatch'] if math.dist(p[:2],T4[3])>.9]+[(T4[3][0]-.80,T4[3][1]-.18,TT,0.)]
def card(x,y,a,i,z): w,h=.105,.145; c,s=math.cos(a),math.sin(a); u0=(i%4)/4+38/1024; v1=1-(i//4)/2-4/512; Q('smcard',[(x+c*p-s*q,y+s*p+c*q,z) for p,q in((-w,-h),(w,-h),(w,h),(-w,h))],UP,uv=[(u0,v1-247/512),(u0+180/1024,v1-247/512),(u0+180/1024,v1),(u0,v1)])
t=T4[3]; [card(t[0]+.13*math.cos(a)+dx,t[1]+.13*math.sin(a)+dy,a+.3,i,TT+.003+.003*k) for k,(a,i,dx,dy) in enumerate(((.2,0,.0,.0),(1.7,1,.02,.03),(3.3,3,-.02,.02),(4.8,2,.03,-.03)))]
for a in(45,135,225,315): q=math.radians(a); [card(t[0]+.80*math.cos(q)-math.sin(q)*.09*k,t[1]+.80*math.sin(q)+math.cos(q)*.09*k,q-pi/2+.10*k,6 if a in(45,225) else 6,TT+.003+.002*(k+1)) for k in(-1,0,1)]
[card(t[0]+.36,t[1]-.05,.5,7,TT+.004+.003*k) for k in range(8)]
# ---------------- what is seen through the glass: the staircase hall as it stands next door, the promenades and the deck abaft, plain
def hall(q,cx,xe):   # a picture of the hall, taken from this window, thrown on to floor, ceiling and walls of a plain box. It is a little larger than the hall itself, so that the true one hides it wherever a door stands open. Over and under the stairs the box is as deep as the well (measured with rays through both doors)
    C=np.array((cx,-357.95,4.85)); p=math.atan2(-.30,17.95); f=np.array((0,math.cos(p),math.sin(p))); u=np.array((0,-math.sin(p),math.cos(p))); k=1/math.tan(math.radians(59)); y0,yw,y1,yf,zp,z0,z1,zu=-358.32,-350.2,-340.55,-334.0,-4.75,-.10,8.75,12.6; xc=9.8 if xe>0 else -9.8; s=1. if xe>0 else -1.
    def uv(P): d=np.array(P)-C; z=max(float(d@f),.25); return (min(max(.5+.5*d[0]/z*k,.003),.997),min(max(.5+.5*float(d@u)/z*k*1.6,.003),.997))
    def fc(a,b,c,D,n=12,m=12,e=1.6): a,b,c=(np.array(v,float) for v in(a,b,c)); c0=CID[0]; G_=[[tuple(a+(b-a)*i/n+(c-a)*(j/m)**e) for j in range(m+1)] for i in range(n+1)]; grid('x_hall'+q,G_,[[uv(P) for P in r] for r in G_]); way(c0,D)
    for z,D in((z0,1.),(z1,-1.)): fc((xc,y0,z),(xe,y0,z),(xc,y1,z),(0,0,D)); fc((0,y0,z),(xc,y0,z),(0,yw,z),(0,0,D),8,8)
    for z,D in((zp,1.),(zu,-1.)): fc((0,yw,z),(xc,yw,z),(0,yf,z),(0,0,D),6,10,1.); fc((0,yw,z0 if D>0 else z1),(xc,yw,z0 if D>0 else z1),(0,yw,z),(0,1.,0),6,3,1.); fc((xc,yw,z0 if D>0 else z1),(xc,yf,z0 if D>0 else z1),(xc,yw,z),(-s,0,0),8,3,1.)
    fc((xc,y1,z0),(xc,y1,z1),(xe,y1,z0),(0,-1.,0),e=1.); fc((0,yf,zp),(0,yf,zu),(xc,yf,zp),(0,-1.,0),e=1.); fc((xc,y1,z0),(xc,yf,z0),(xc,y1,z1),(-s,0,0),5,8,1.); fc((xe,y0,z0),(xe,y0,z1),(xe,y1,z0),(-s,0,0))
hall('p',-18.2,-27.5); hall('s',18.4,27.7)
for s in(-1,1):
    X=lambda a,b:sorted((s*a,s*b)); Q('x_deck',[(s*32.35,-395.2,-.08),(s*45.1,-395.2,-.08),(s*45.1,-350,-.08),(s*32.35,-350,-.08)],UP); Q('x_white',[(s*32.3,-404,8.7),(s*45.1,-404,8.7),(s*45.1,-350,8.7),(s*32.3,-350,8.7)],(0,0,-1.)); Q('x_white',[(s*44.8,-380.2,-.1),(s*44.8,-350,-.1),(s*44.8,-350,3.6),(s*44.8,-380.2,3.6)],(-s,0,0)); box('x_deck',*X(44.65,45.05),-404,-350,3.58,3.72)
    [tube('x_white',[(s*44.85,-404,h),(s*44.85,-380.2,h)],.04,4) for h in(1.,1.9,2.8)]; [box('x_white',*X(44.7,45.0),y-.14,y+.14,-.1,8.7) for y in np.arange(-403,-350,9.)]; [tube('x_white',[(s*44.85,y,-.05),(s*44.85,y,3.6)],.04,4) for y in np.arange(-400,-381,3.)]
    for c in WINY: lamp(s*32.42,c,4.9,520,(.88,.94,1.),4.2,'AREA',h=2.9,to=(s*20.,c,3.2))
    lamp(s*44.5,-376.,7.6,1500,(.90,.95,1.),44.,'AREA',h=3.,to=(s*34.,-376.,1.))
Q('x_deck',[(-46,-440,-.08),(46,-440,-.08),(46,-395.2,-.08),(-46,-395.2,-.08)],UP); Q('x_white',[(-26,-402.8,9.),(26,-402.8,9.),(26,-395.1,9.),(-26,-395.1,9.)],(0,0,-1.)); Q('x_white',[(-9.05,-402.8,-.1),(9.45,-402.8,-.1),(9.45,-402.8,9.),(-9.05,-402.8,9.)],(0,1.,0)); Q('x_white',[(-15.2,-401.95,-.1),(-15.2,-395.1,-.1),(-15.2,-395.1,9.),(-15.2,-401.95,9.)],(1.,0,0)); Q('x_white',[(15.0,-401.95,-.1),(15.0,-395.1,-.1),(15.0,-395.1,9.),(15.0,-401.95,9.)],(-1.,0,0))
for x,s in((-9.05,-1.),(9.45,1.)): Q('x_white',[(x,-420,-.1),(x,-402.8,-.1),(x,-402.8,9.),(x,-420,9.)],(s,0,0))
for c,_ in AW: lamp(c,-395.45,4.95,380,(.90,.95,1.),5.8,'AREA',h=3.0,to=(c,-385.,3.2))
lamp(0.,-399.,8.5,900,(.90,.95,1.),20.,'AREA',h=5.,to=(0.,-398.,0.))
boards()
# ---------------- eyes, cameras, finish
INST['lampm']=LAMPS[len(LAMPS)//2:]+LAMPS[:len(LAMPS)//2]; turn_all()
for n in('smtubchair','smoakchair','smcarafe','smtum'): INST[n]=INST[n][len(INST[n])//2:]+INST[n][:len(INST[n])//2]
for n,p in(('smpil',(14.55,YA1)),('smpils',(BC-3.35,YR))): INST[n]=sorted(INST[n],key=lambda q:math.dist(q[:2],p))   # the first of its kind is the one that is lit: take one that stands free on both sides
claim('B',[(-30.95,-359.6),(-30.95,-388.1),(-14.45,-388.1),(-14.45,-394.7),(14.15,-394.7),(14.15,-388.0),(31.1,-388.0),(31.1,-359.5),(28.0,-359.5),(27.4,-358.7),(11.05,-358.7),(11.05,-364.1),(-10.85,-364.1),(-10.85,-358.8),(-27.0,-358.8),(-28.0,-359.6)],[(15.3,-401.6),(25.15,-401.6),(25.15,-389.2),(15.3,-389.2)],[(-25.2,-401.9),(-15.5,-401.9),(-15.5,-389.25),(-25.2,-389.25)])
EY=[(x,y,5.3) for x,y in((0.,-368.6),(0.,-386.),(-13.,-374.5),(13.,-374.5),(-23.,-366.5),(23.2,-366.5),(-23.3,-382.5),(23.3,-382.5),(-13.2,-361.),(13.4,-361.),(0.,-392.),(-12.6,-391.),(12.4,-391.),(-20.5,-396.),(20.,-396.8),(-29.4,-379.),(29.5,-379.),(-9.,-386.8),(4.9,-363.4),(-5.,-363.4))]
dg=lambda p,yaw,k=10.:(p[0]-math.sin(yaw)*k,p[1]+math.cos(yaw)*k,p[2]); Gc,Wc=(29.79,-367.33,4.88),(-29.04,-383.41,4.83); VIEWS=dict(ac=((-25.7, -380.3, 4.3),(-29.3, -379.3, 2.1),44),ab=((-26.5,-378.2,4.7),(-25.1,-375.9,2.0),44),cnr=((-13.1,-366.9,5.4),(-10.85,-364.1,3.3),44),cnb=((-12.4,-385.3,5.4),(-14.45,-388.05,3.3),44),g=(Gc,dg(Gc,1.712),68.9),gz=(Gc,(lambda v:(v[0],v[1],v[2]+.476))(dg(Gc,1.689)),24.3),wz=(Wc,(lambda v:(v[0],v[1],v[2]-.02))(dg(Wc,-1.281)),25.),w=(Wc,dg(Wc,-.869),69.4),wa=(Wc,(lambda v:(v[0],v[1],v[2]-.49))(dg(Wc,-.927)),19.6),wtb=((-25.4,-374.4,4.3),(-29.6,-377.6,2.3),44),knb=((-13.6,-374.2,5.2),(-11.,-369.8,4.7),62),fw=((-16.6,-368.2,5.2),(-18.6,-358.8,4.7),66),al=((4.8,-371.6,5.2),(-.6,-362.4,4.4),74),lat=((-8.6,-369.6,5.1),(-9.2,-364.1,4.6),46),bar=((-14.2,-381.4,5.3),(-20.8,-388.,4.4),74),bari=((-16.4,-390.6,5.3),(-22.5,-401.9,3.9),84),lav=((16.3,-391.2,5.3),(22.5,-401.4,3.2),88),aft=((3.4,-383.2,5.3),(-3.4,-394.7,4.5),76),side=((-21.8,-378.6,5.2),(-31.,-373.4,4.4),70),hat=((-18.,-385.3,5.4),(-17.9,-389.,5.),66),
 wp=((-18.2,-359.15,4.85),(-18.2,-377.1,4.55),118),ws=((18.4,-359.15,4.85),(18.4,-377.1,4.55),118),fc=((21.6,-366.6,5.2),(28.6,-360.4,2.2),72),fp=((-22.4,-366.8,5.2),(-28.6,-360.6,2.2),76),ch=((-15.2,-374.8,4.4),(-18.2,-371.2,2.1),62),cor=((-23.6,-381.8,5.2),(-29.6,-387.3,2.6),72),cap=((-8.6,-379.6,6.2),(-11.,-381.6,7.1),46),flo=((9.6,-385.6,5.3),(12.,-378.,.0),70),sb=((13.6,-383.6,5.3),(26.,-388.,4.),76),cei=((13.,-376.,4.6),(-6.,-366.,8.6),84),op=((-20.7,-367.6,4.6),(-17.8,-364.,1.7),58),wt=((-26.2,-378.4,5.2),(-29.9,-374.2,3.1),56),out=((8.2,-390.,5.3),(6.8,-398.,4.6),76))
S2A=open('rooms/stair2a.py').read(); exec(S2A[S2A.index('def leaks():'):S2A.index("if os.environ.get('LEAK')")])
if os.environ.get('LEAK'): leaks()
if __name__=='__main__': finish('smoke2',EY,VIEWS,[(0.,-369.,4.),(-22.8,-383.,4.),(22.8,-383.,4.),(-13.,-362.,4.),(0.,-391.,4.),(-19.6,-394.6,4.6),(20.4,-396.2,4.6)],None,sky=((.62,.74,.86),.5),res=4096,exposure=1.0,sharp=36,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-42.),fog=['#c3d3e0',.00052]))
