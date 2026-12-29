"""The barber's shops, second class on E Deck and first class on C Deck. Drawn after one photograph: Greenwich G10781, Olympic, second class barber's shop (public domain, Wikimedia Commons 2nd_Class_Barber_Shop.png):
marble counter with set-in basins, mahogany cupboards, mirrors; white enamelled chairs in dark leather; buttoned bench over drawers; pipe and wallet cases; pennants, toys and small lifebelts; white cone shades; cross tile laid diagonally.
Titanic's pennants are inferred from Olympic's. Colours of floor: pieces from Olympic. Colours of cloths and toys: best guess."""
from furn_service import *
from furn_service import _m
from furn_steer import floor,wall_s,BM
floor('fb_cross','fb_cross.jpg',4.2426,avg=(.33,.33,.29))
_m('b_x',.5)
def _b(n,c,r=.6,m=0,k='cloth',**a): _m('b'+n,c,r,m,k,**a)
_b('goods',(.34,.27,.18),.55,tex='fb_goods.jpg',bakecol=(.34,.27,.18)); _b('show',(.34,.27,.18),.06,0,'glaze',tex='fb_goods.jpg',bakecol=(.34,.27,.18)); _b('flag',(.10,.08,.09),.9,tex='fb_goods.jpg',bakecol=(.10,.08,.09)); _b('plush','#5B2226',.92); _b('bear','#7A5230',.95); _b('cream','#D8CDB2',.9); _b('red','#7E2420',.9); _b('blue','#2C3F62',.9); _b('skin','#D9AE8A',.7)
fr=lambda y,z=0.:(lambda u,v,d:(u,y+d,z+v))
def bx(m,x0,x1,y0,y1,z0,z1,skip='',**k): box(m,x0,x1,y0,y1,z0,z1,skip=skip,**k)
def doorp(x0,x1,z0,z1,y):
    """a cupboard door: upright grain, a raised moulding round the panel"""
    bx('fc_mah',x0,x1,y,y+.045,z0,z1,skip='-y,+y'); k=(x0*3.1+z0)%1; quad('fc_mah',[(x1,y+.045,z0),(x0,y+.045,z0),(x0,y+.045,z1),(x1,y+.045,z1)],[(z0/4+k,x0/2),(z0/4+k,x1/2),(z1/4+k,x1/2),(z1/4+k,x0/2)])
    ring('fc_mah',fr(y+.045),[(x0+.13,z0+.13),(x1-.13,z0+.13),(x1-.13,z1-.13),(x0+.13,z1-.13)],[(0,0),(.012,.030),(.040,.034),(.070,.004)])
def pull(x,z,y): tube('fc_nick',[(x-.13,y,z),(x-.10,y+.07,z-.03),(x+.10,y+.07,z-.03),(x+.13,y,z)],.022,5)
def tap(x,y,z):
    for s in(-1,1): lathe('fc_nick',[(.055,0),(.04,.12),(.07,.15),(.07,.19),(0,.20)],(x+s*.30,y,z),8)
    tube('fc_nick',[(x,y,z),(x,y,z+.30),(x,y+.10,z+.42),(x,y+.26,z+.42),(x,y+.32,z+.32)],.035,7)
def bottle(m,x,y,z,h,r): lathe(m,[(r,0),(r,h*.62),(r*.42,h*.76),(r*.42,h*.95),(r*.55,h),(0,h)],(x,y,z),9)
@piece('basinbar',4.2,1.9,7.1,src='Greenwich G10781')
def _():
    bx('fc_dark',-2.1,2.1,.05,1.45,0,.28,skip='-y,-z,+z'); bx('fc_mah',-2.1,2.1,0,1.55,.28,2.5,skip='-y,+z,-z'); [doorp(-2.02+k*1.02,-1.06+k*1.02,.42,2.36,1.55) for k in range(4)]; [lathe('fc_nick',[(.035,0),(.045,.05),(0,.07)],(x,1.64,1.45),6) for x in(-1.16,-.92,.88,1.12)]
    a,b,cy,n=.62,.46,.98,28; T=sorted([2*math.pi*k/n for k in range(n)]+[math.atan2(v,u)%(2*math.pi) for u in(-2.1,2.1) for v in(.87,-.98)]); T.append(2*math.pi); n=len(T)-1; O=[]
    for t in T:
        c,s=math.cos(t),math.sin(t); k=min(2.1/max(1e-6,abs(c)),(.87 if s>0 else .98)/max(1e-6,abs(s))); O.append((c*k,cy+s*k,2.72))
    grid('fc_marb',[O,[(a*math.cos(t),cy+b*math.sin(t),2.72) for t in T]],[[(p[0]/4,p[1]/4) for p in O],[(a*math.cos(t)/4,(cy+b*math.sin(t))/4) for t in T]])
    grid('fc_china',[[(a*q*math.cos(t),cy+b*q*math.sin(t),2.72-z) for t in T] for q,z in((1.,0.),(.97,.10),(.86,.30),(.60,.44),(.22,.50),(.05,.50))],[[(0,0)]*(n+1)]*6)
    bx('fc_marb',-2.1,2.1,0,1.85,2.5,2.72,skip='-y,+z'); bx('fc_marb',-2.1,2.1,0,.07,2.72,3.5,skip='-y,-z'); bx('fc_marb',-2.1,2.1,0,.72,3.5,3.58,skip='-y'); [bx('fc_marb',x-.05,x+.05,.07,.55,3.2,3.5,skip='-y,+z') for x in(-1.9,1.9)]; tap(0,.42,2.72)
    F=fr(0,0); quad('fc_mirr',[(-1.35,.10,3.72),(1.05,.10,3.72),(1.05,.10,6.72),(-1.35,.10,6.72)],[(0,0)]*4); [slab('fc_mah',F,*q,0,.17) for q in((-1.52,-1.33,3.62,6.92),(1.03,1.22,3.62,6.92),(-1.33,1.03,6.70,6.92),(-1.33,1.03,3.62,3.76))]; slab('fc_mah',F,-1.62,1.32,6.92,7.06,0,.26)
    bx('fc_mah',1.28,1.34,0,.55,3.62,6.8,skip='-y'); bx('fc_mah',2.04,2.1,0,.55,3.62,6.8,skip='-y'); bx('fc_mah',1.28,2.1,0,.60,6.8,6.9,skip='-y')
    for z,q in((3.62,0),(4.68,1),(5.74,0)): bx('fc_mah',1.34,2.04,0,.5,z,z+.05,skip='-y,-x,+x'); pic('fc_bgoods',fr(.12),1.34,2.04,z+.05,z+1.0,0.,(20+q*170,452+q*106,190+q*170,536+q*106)); [bottle(('fc_amber','fc_bott','fc_china')[(i+q)%3],1.46+i*.23,.34,z+.05,.52+.12*((i*7+q)%3),.075) for i in range(3)]
    for i,(x,m,h) in enumerate(((-1.95,'fc_amber',.62),(-1.72,'fc_bott',.55),(-1.5,'fc_china',.42),(.75,'fc_bott',.48),(.95,'fc_amber',.58))): bottle(m,x,.40,3.58,h,.085)
    lathe('fc_nick',[(.20,0),(.22,.05),(.21,.62),(.15,.72),(.07,.78),(.05,.86),(0,.88)],(-1.62,.75,2.72),12); [bx('fc_linen',1.15,1.95,.45,1.15,2.72+k*.09,2.80+k*.09,skip='-z') for k in range(4)]
@far('basinbar')
def _(): bx('fc_mah',-2.1,2.1,0,1.55,0,2.5,skip='-y,-z'); bx('fc_marb',-2.1,2.1,0,1.85,2.5,2.72,skip='-y'); quad('fc_mirr',[(-1.35,.10,3.72),(1.05,.10,3.72),(1.05,.10,6.72),(-1.35,.10,6.72)],[(0,0)]*4); bx('fc_mah',1.28,2.1,0,.5,3.62,6.9,skip='-y')
def pad(m,x0,x1,P,th,crown=.05,n=6):
    """a cushion along the line P (y,z), x0 to x1 wide, rounded over"""
    P=np.array(P,float); d=np.gradient(P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; N=np.c_[-d[:,1],d[:,0]]; R_=[]; k=len(P)
    for i in range(k):
        e=min(1.,math.sin(math.pi*(i+.35)/(k-.3))**.5); row=[]
        for j in range(n+1): s=-1+2*j/n; q=(1-abs(s)**5)*e; x=(x0+x1)/2+s*(x1-x0)/2; row.append((x,P[i,0]+N[i,0]*(th*(.35+.65*q)+crown*q),P[i,1]+N[i,1]*(th*(.35+.65*q)+crown*q)))
        R_.append(row)
    grid(m,R_,[[(j/n,i/k) for j in range(n+1)] for i in range(k)])
    for a,b in((0,0),(n,1)): grid(m,[[R_[i][a] for i in range(k)],[(R_[i][a][0],P[i,0],P[i,1]) for i in range(k)]],[[(0,0)]*k]*2)
    for i in(0,k-1): grid(m,[R_[i],[(p[0],P[i,0],P[i,1]) for p in R_[i]]],[[(0,0)]*(n+1)]*2)
@piece('barberchair',2.3,4.2,4.7,body=[(-1.05,1.05,.9,3.0,0,2.7),(-.7,.7,.2,1.1,1.9,4.6)],src='Greenwich G10781: white enamelled iron, nickel, dark leather')
def _():
    c=(0,1.95,0); lathe('fc_enam',[(.95,0),(.95,.05),(.86,.13),(.50,.17)],c,28); lathe('fc_nick',[(.52,.16),(.50,.26),(.34,.33),(.32,.36)],c,24); lathe('fc_enam',[(.32,.34),(.30,.42),(.30,1.02),(.36,1.12)],c,24)
    P=rr(-.98,.98,.98,2.92,.34,4); grid('fc_enam',[[(x,y,z) for x,y in P+P[:1]] for z in(1.10,1.16,1.50,1.54)],[[(0,0)]*(len(P)+1)]*4); poly('fc_enam',lambda u,v,d:(u,v,d),P,1.54); poly('fc_enam',lambda u,v,d:(u,v,d),P[::-1],1.10)
    pad('fc_lea',-.80,.80,[(1.12,1.54),(1.5,1.52),(2.0,1.52),(2.5,1.54),(2.86,1.56)],.26,.08)
    B0,B1=np.array((1.12,1.72)),np.array((.36,3.92)); L=lambda t:tuple(B0+(B1-B0)*t); pad('fc_lea',-.72,.72,[L(t)[::1] for t in np.linspace(1,0,7)],.16,.06); pad('fc_mah',-.78,.78,[L(t) for t in np.linspace(0,1,5)],.05,0.)
    for s in(-1,1):
        tube('fc_nick',[(s*.80,*L(-.02)),(s*.82,*L(.5)),(s*.76,*L(1.02))],.05,7); A=rr(.95,2.85,-.10,.10,.09,3); Q=[(s*.98+v*1.25,u) for u,v in A][::s]; grid('fc_enam',[[(x,y,z) for x,y in Q+Q[:1]] for z in(2.52,2.55,2.63,2.66)],[[(0,0)]*(len(Q)+1)]*4); poly('fc_enam',lambda u,v,d:(u,v,d),Q if s>0 else Q,2.66)
        tube('fc_nick',[(s*.93,2.66,1.52),(s*1.02,2.80,1.75),(s*.99,2.62,2.05),(s*1.03,2.74,2.30),(s*.98,2.62,2.52)],.055,7); tube('fc_nick',[(s*.93,1.18,1.52),(s*.95,1.10,1.95),(s*.98,1.12,2.52)],.06,7); tube('fc_nick',[(s*.55,2.9,1.2),(s*.55,3.35,1.05),(s*.52,3.86,.52),(s*.50,3.98,.42)],.045,7); tube('fc_nick',[(s*.20,*L(1.0)),(s*.20,*L(1.16))],.03,6)
    slab('fc_iron',lambda u,v,d:(u,3.50+v*.52-d*.8,1.0-v*.62-d*.0+d*.6),-.55,.55,0,.8,0,.04); tube('fc_nick',[(-.56,3.98,.42),(.56,3.98,.42)],.04,7); a,b=L(1.20); pad('fc_lea',-.32,.32,[(a-.04,b+.22),(a+.0,b+.11),(a+.04,b)],.13,.04,5); tube('fc_nick',[(1.0,1.9,1.3),(1.25,1.8,1.35),(1.32,1.7,1.72)],.03,6)
@far('barberchair')
def _(): lathe('fc_enam',[(.95,0),(.86,.13),(.32,.3),(.30,1.1)],(0,1.95,0),10); bx('fc_enam',-.98,.98,.98,2.92,1.1,1.54); bx('fc_lea',-.8,.8,1.1,2.86,1.54,1.82,skip='-z'); quad('fc_lea',[(-.75,1.25,1.7),(.75,1.25,1.7),(.75,.5,3.95),(-.75,.5,3.95)],[(0,0)]*4); quad('fc_mah',[(.75,1.12,1.7),(-.75,1.12,1.7),(-.75,.36,3.95),(.75,.36,3.95)],[(0,0)]*4); [bx('fc_enam',s*.98-.12,s*.98+.12,.95,2.85,2.52,2.66) for s in(-1,1)]
def buttoned(m,x0,x1,y0,y1,z,h,step=.42):
    """deep-buttoned plush: tufts between buttons set in diagonal rows"""
    nx,ny=max(8,round((x1-x0)/.07)),max(6,round((y1-y0)/.07)); P=[]
    for j in range(ny+1):
        row=[]
        for i in range(nx+1):
            x,y=x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny; a,b=(x-x0)/step+(y-y0)/step,(x-x0)/step-(y-y0)/step; c=math.sin(math.pi*(a%1))*math.sin(math.pi*(b%1)); e=min(1.,min(x-x0,x1-x,y-y0,y1-y)/.16); row.append((x,y,z+h*(e**.5 if e>0 else 0)*(.50+.50*c**.38)))
        P.append(row)
    grid(m,P,[[(i/nx,j/ny) for i in range(nx+1)] for j in range(ny+1)])
def case(x0,x1,z0,z1,px):     # the goods carry the shine of the pane in front of them
    pic('fc_bshow',fr(.10),x0+.1,x1-.1,z0+.1,z1-.1,0.,px); [slab('fc_mah',fr(0),*q,0,.24) for q in((x0,x0+.12,z0,z1),(x1-.12,x1,z0,z1),(x0+.12,x1-.12,z1-.12,z1),(x0+.12,x1-.12,z0,z0+.12))]
def belt(x,z,r,y=.05): c=622; pic('fc_bgoods',fr(y),x-r,x+r,z-r,z+r,0.,(c-104,446,c+104,654)) if 0 else poly('fc_bgoods',fr(y),[(x+r*math.cos(t),z+r*math.sin(t)) for t in np.linspace(0,2*math.pi,21)[:-1]],0.,uvf=lambda u,v:((c+(u-x)/r*103)/1024,1-(550-(v-z)/r*103)/1024))
@piece('barberbench',5.,2.05,6.9,body=[(-2.5,2.5,0,2.05,0,1.8),(-2.5,2.5,0,.3,1.8,6.9)],src='Greenwich G10781: buttoned bench over drawers, glazed cases with pipes and curios, cards of goods')
def _():
    bx('fc_dark',-2.5,2.5,.05,1.8,0,.2,skip='-y,-z,+z'); bx('fc_mah',-2.5,2.5,0,1.92,.2,1.36,skip='-y,-z')
    for k in range(3):
        for z0,z1 in((.26,.78),(.82,1.32)): x=-2.44+k*1.64; slab('fc_mah',fr(1.92),x,x+1.58,z0,z1,0,.045); pull(x+.79,(z0+z1)/2+.04,1.965)
    buttoned('fc_bplush',-2.5,2.5,.12,2.05,1.36,.36); bx('fc_bplush',-2.5,2.5,.12,2.02,1.30,1.50,skip='-z,+z'); bx('fc_mah',-2.5,2.5,0,.12,1.36,2.75,skip='-y'); bx('fc_mah',-2.5,2.5,0,.20,2.75,2.83,skip='-y')
    pic('fc_bgoods',fr(.05),-2.4,.05,2.9,4.28,0.,(4,664,508,1020)); pic('fc_bgoods',fr(.05),.15,1.25,2.9,4.28,0.,(724,4,1020,436)); pic('fc_bgoods',fr(.05),1.36,2.42,3.42,4.28,0.,(736,444,1020,656)); [belt(1.62+k*.56,3.14,.24) for k in range(2)]
    case(-2.42,-.86,4.42,6.72,(404,4,716,436)); case(-.72,2.42,4.42,6.72,(516,664,1020,1020)); bx('fc_mah',-2.5,2.5,0,.34,6.74,6.86,skip='-y'); [bx('fc_bcream',x,x+w,.02,.30,6.86,6.86+h,skip='-z,-y') for x,w,h in((-2.2,.9,.28),(-1.2,.7,.4),(.4,1.1,.3),(1.6,.6,.42))]
@far('barberbench')
def _(): bx('fc_mah',-2.5,2.5,0,1.92,0,1.36,skip='-y,-z'); bx('fc_bplush',-2.5,2.5,.12,2.02,1.36,1.62,skip='-z'); bx('fc_mah',-2.5,2.5,0,.12,1.36,2.8,skip='-y'); pic('fc_bgoods',fr(.05),-2.4,.05,2.9,4.28,0.,(4,664,508,1020)); pic('fc_bgoods',fr(.2),-2.42,-.86,4.42,6.72,0.,(404,4,716,436)); pic('fc_bgoods',fr(.2),-.72,2.42,4.42,6.72,0.,(516,664,1020,1020))
def flag(x,y,z,u):
    """a pennant that reads the right way round from both sides"""
    a,b,c=(u+4)/1024,(u+100)/1024,(u+196)/1024
    for s in(1,-1): k=.004*s; add('fc_bflag',[(x-s*.41,y+k,z),(x+s*.41,y+k,z),(x+s*.02,y+.05+k,z-1.72)],[(0,1,2)],[[(c,1.),(a,1.),(b,1-440/1024)]])
def ball(m,x,y,z,r,seg=12): n=max(4,seg//2); lathe(m,[(r*math.sin(math.pi*k/n),-r*math.cos(math.pi*k/n)) for k in range(n+1)],(x,y,z),seg)
def bear(x,y,z,s,m='fc_bbear'): ball(m,x,y,z,.19*s); ball(m,x,y,z+.27*s,.135*s); [ball(m,x+k*.10*s,y,z+.39*s,.05*s,8) for k in(-1,1)]; ball('fc_bcream',x,y+.11*s,z+.24*s,.055*s,8); [(tube(m,[(x+k*.13*s,y,z+.10*s),(x+k*.26*s,y+.05*s,z+.02*s)],.05*s,8),ball(m,x+k*.26*s,y+.05*s,z+.02*s,.055*s,8)) for k in(-1,1)]; [(tube(m,[(x+k*.09*s,y,z-.13*s),(x+k*.13*s,y+.10*s,z-.30*s)],.06*s,8),ball(m,x+k*.13*s,y+.10*s,z-.30*s,.065*s,8)) for k in(-1,1)]; tube('fc_dark',[(x,y,z+.40*s),(x,y,-1.3)],.006,4)
def doll(x,y,z,s,a,b): lathe(a,[(0,0),(.24*s,.01),(.21*s,.16*s),(.08*s,.42*s)],(x,y,z-.3*s),10); lathe(b,[(.08*s,0),(.12*s,.10*s),(.10*s,.24*s),(.04*s,.28*s)],(x,y,z+.1*s),9); ball('fc_bskin',x,y,z+.47*s,.10*s); lathe(b,[(.115*s,0),(.11*s,.05*s),(.05*s,.12*s),(0,.13*s)],(x,y,z+.50*s),9); [tube('fc_bskin',[(x+k*.10*s,y,z+.30*s),(x+k*.24*s,y+.04*s,z+.14*s)],.03*s,5) for k in(-1,1)]; tube('fc_dark',[(x,y,z+.6*s),(x,y,-1.3)],.006,4)
@piece('barberline',8.6,.9,0,body=(),src='Greenwich G10781: pennants on a string and toys on a rail; Titanic pennants inferred from Olympic ones',ceiling=True)
def _():
    tube('fc_dark',[(x,.08,-.48-.10*(1-(x/4.3)**2)) for x in np.linspace(-4.3,4.3,9)],.012,4)
    for k in range(8):
        x=-3.78+k*1.08; z=-.50-.10*(1-(x/4.3)**2); u=200*(k%2); y=.10+.03*(k%3); flag(x,y,z,u); [tube('fc_dark',[(x+s*.41,y,z),(x+s*.43,y,z-.16)],.012,4) for s in(-1,1)]
    tube('fc_brass',[(-4.2,.72,-1.3),(4.2,.72,-1.3)],.028,6); [tube('fc_brass',[(x,.72,-1.3),(x,.72,0)],.02,5) for x in(-4.1,0,4.1)]
    bear(-3.7,.72,-1.95,1.05); doll(-2.9,.72,-2.05,1.,'fc_bcream','fc_bblue'); bear(-2.15,.72,-1.9,.8,'fc_bcream'); doll(-1.4,.72,-2.05,1.05,'fc_bred','fc_bcream'); [ball('fc_bcream',-.55+dx,.72+dy,-2.0+dz,.15,9) for dx,dy,dz in((-.12,0,0),(.13,.04,.02),(0,-.03,.24))]; [tube('fc_dark',[(-.55+.30*math.cos(t),.72+.30*math.sin(t),-1.95),(-.55+.18*math.cos(t),.72+.18*math.sin(t),-1.6),(-.55,.72,-1.32)],.006,3) for t in np.linspace(0,2*math.pi,9)[:-1]]
    bear(.45,.72,-1.95,1.1); doll(1.25,.72,-2.05,1.,'fc_bblue','fc_bred'); bear(2.0,.72,-1.9,.75); doll(2.8,.72,-2.05,1.1,'fc_bcream','fc_bred'); bear(3.65,.72,-1.95,1.,'fc_bcream')
@far('barberline')
def _():
    for k in range(8): x=-3.78+k*1.08; u=200*(k%2); flag(x,.1,-.55,u)
    [ball(('fc_bbear','fc_bcream','fc_bred')[k%3],-3.7+k*.82,.72,-1.9,.2,5) for k in range(10)]
@piece('lamp_b',.9,.9,0,body=(),light=[(0,0,-2.02,360,WARM,.10)],src='Greenwich G10781: white opal cone on a flex',ceiling=True)
def _(): lathe('fc_mah',[(0,0),(.16,0),(.15,-.06),(0,-.07)],(0,0,0),10); tube('fc_dark',[(0,0,-.06),(0,0,-1.35)],.014,5); lathe('fc_brass',[(.05,-1.34),(.06,-1.40),(.05,-1.62),(.07,-1.66)],(0,0,0),9); lathe('fc_enam',[(.07,-1.62),(.12,-1.66),(.44,-1.88),(.45,-1.90),(.43,-1.89),(.10,-1.68)],(0,0,0),24); ball('fc_bulbw',0,0,-1.90,.10,10)
@far('lamp_b')
def _(): lathe('fc_enam',[(.07,-1.62),(.44,-1.88),(.10,-1.70)],(0,0,0),8); ball('fc_bulbw',0,0,-1.9,.1,5)
for n_,d_ in(('s_barber','door_s'),('f_barber','door_fb')): style(n_,wall_s,'fb_cross','fs_enamel',beams=BM,lamp='lamp_b',door=d_,jamb='fs_trim')
