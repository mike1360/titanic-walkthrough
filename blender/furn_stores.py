"""Plain working furniture: stores, pantries, mess rooms, offices, hospital, mail and baggage. Materials and atlases come from furn_service.py.
Sources and grades: research/rooms/stores.md. A name ending _b or _c is another version of the same piece; the deck builder mixes them."""
from furn_service import *
from furn_service import _m
import random
_m('fat','#D9C9A8',.42,0,'stone')
_m('canvn',(.52,.47,.36),.9,0,'canvas',two=True)
G='fc_goods'; D='fc_folds'
def fr(y,z=0.): return lambda u,v,d:(u,y+d,z+v)      # a front facing the room
def sd(x,s): return lambda u,v,d:(x+s*d,u,v)          # a side
def bx(m,x0,x1,y0,y1,z0,z1,skip='',**k): box(m,x0,x1,y0,y1,z0,z1,skip=skip,**k)
CR=[(256*i,192*j,256*i+256,192*j+192) for j in range(3) for i in range(4)]
def boards(F,u0,u1,v0,v1,n,s,m='fc_deal'):
    """n boards side by side with a dark joint between them, each cut from another part of the plank"""
    for i in range(n):
        a=v0+(v1-v0)*i/n+(.011 if i else 0); b=v0+(v1-v0)*(i+1)/n-(.011 if i<n-1 else 0); o=(i*.37+s)%1; p=(i*.61+s*1.7)%1; quad(m,[F(u0,a,0),F(u1,a,0),F(u1,b,0),F(u0,b,0)],[(u0/4+o,a/2+p),(u1/4+o,a/2+p),(u1/4+o,b/2+p),(u0/4+o,b/2+p)])
def crate(x,y,z,w,d,h,k,turn=False):
    """a deal case with its stencilled end towards the room"""
    bx('fc_slit',x-w/2+.018,x+w/2-.018,y+.018,y+d-.018,z,z+h-.018,skip='-z'); q=x*1.31+y*.77+z*2.13; n=max(2,round(h/.52)); L=max(2,round(d/.58))
    boards(lambda u,v,e:(u,y+d+e,v),x-w/2,x+w/2,z,z+h,n,q); boards(lambda u,v,e:(u,y-e,v),x-w/2,x+w/2,z,z+h,n,q+.3); [boards(lambda u,v,e,s=s:(x+s*(w/2+e),u,v),y,y+d,z,z+h,n,q+.5+s*.1) for s in(-1,1)]; boards(lambda u,v,e:(u,v,z+h+e),x-w/2,x+w/2,y,y+d,L,q+.8); k>=0 and pic(G,fr(y+d+.004),x-w/2+.15,x+w/2-.15,z+.02,z+h-.02,0.,CR[k%12])
    for s in(-1,1): bx('fc_deal',x+s*(w/2-.07)-.07,x+s*(w/2-.07)+.07,y+d,y+d+.045,z,z+h,skip='-y,-z')
def tins(x0,x1,y,z,h,row,k,d=.42):
    n=max(1,round((x1-x0)/.42)); w=(x1-x0)/n
    for i in range(n): c=128*((i//3+k)%8); pic(G,fr(y+d),x0+i*w+.012,x0+(i+1)*w-.012,z,z+h,0.,(c+2,(586,684)[row],c+126,(662,760)[row]))
    bx('fc_zinc',x0+.012,x1-.012,y,y+d-.004,z,z+h,skip='-z,-y')
def sack(x,y,z,w,h,b,k,tilt=.12):
    """a full sack leaning back, its neck gathered and tied"""
    m='fc_canv' if k<0 else G; px={0:(6,774,250,1018),1:(262,774,506,1018),2:(518,774,762,1018)}[k%3]; a,c,e,f=px[0]/1024,px[2]/1024,1-px[3]/1024,1-px[1]/1024; ph=(x*7.3+y*3.1)%6.28
    V=[0,.05,.16,.34,.54,.72,.85,.93,.97,1.02,1.07]; Q=[.80,.93,1.,1.02,1.,.97,.88,.62,.30,.24,.40]; A=np.linspace(0,2*np.pi,17); P=[]; T=[]
    for v,q in zip(V,Q):
        row=[]; uv=[]
        for t in A:
            co,si=math.cos(t),math.sin(t); sq=(abs(co)**3.4+abs(si)**3.4)**(-1/3.4); wob=1+.022*math.sin(3*t+ph+v*5)*(1-v)+(.10*math.sin(8*t)*max(0.,(v-.80)/.27)); fl=max(0.,(v-.72)/.35)
            rx,ry=w/2*q*sq*wob,(b/2*q*sq*wob)*(1-fl)+(w/2*q*.55)*fl; row.append((x+rx*co,y+b/2+tilt*h*(.35-v)*.6+ry*si,z+h*v*.94)); g=min(1.,max(0.,(co*sq*.98)*.62+.5)); uv.append((c-(c-a)*g if si>=-.02 else a+.006+.004*co,e+(f-e)*min(.985,v*.95) if si>=-.02 else e+.02+.01*v))
        P.append(row); T.append(uv)
    if k<0: T=[[(t*w*.55,h*v*.5) for t in A] for v in V]   # plain canvas, no lettering
    grid(m,P[:9],T[:9]); grid('fc_canvn',P[8:],[[(t*w*.55,h*v*.5) for t in A] for v in V[8:]]); tube('fc_rope',[P[8][i] for i in range(0,17,2)],.022,5,cap=False)
def frame(w,d,h,zs,m='fc_deal',t=.07,back=False,slat=False):
    """uprights and shelves"""
    for s in(-1,1):
        for y0 in(0.,d-.14): bx(m,s*(w/2-.05)-.05,s*(w/2-.05)+.05,y0,y0+.14,0,h)
    for z in zs:
        if slat: [bx(m,-w/2+.02,w/2-.02,y,y+.17,z-t,z,skip='-x,+x') for y in np.arange(.02,d-.12,.245)]
        else: bx(m,-w/2+.02,w/2-.02,.01,d,z-t,z,skip='-x,+x,-y')
    if back: bx(m,-w/2,w/2,0,.03,0,h,skip='-y')
def stock(seed,far=False):
    R_=random.Random(seed); zs=(.35,1.75,3.0,4.2,5.35); frame(4.,1.5,6.55,zs+(6.45,))
    for i,z in enumerate(zs):
        x=-1.86; top=(1.3,1.15,1.1,1.05,1.)[i]
        while x<1.55:
            k=R_.random(); room=1.86-x
            if k<.40 or i>2: n=min(room,R_.choice((.84,1.26,1.68))); h=min(.52,top/2); ro,q=R_.randrange(2),R_.randrange(8); [tins(x,x+n,.62-.0*r,z+r*h,h-.01,ro,q) for r in range(2 if top>1.02 else 1)]; x+=n+.05
            elif k<.80 and room>1.2: w=min(room,R_.uniform(1.2,1.6)); crate(x+w/2,.18,z,w-.05,1.16,min(top-.08,R_.uniform(.8,1.05)),R_.randrange(12)); x+=w
            elif room>.9: [lathe('fc_porc' if R_.random()<.6 else 'fc_amber',[(.16,0),(.19,.10),(.19,.55),(.12,.66),(.12,.78),(.0,.79)],(x+.24+.44*j,.8,z),8) for j in range(2)]; x+=.95
            else: x+=.3
def stockfar(seed):
    R_=random.Random(seed); [bx('fc_deal',s*1.95-.05,s*1.95+.05,0,1.5,0,6.55,skip='-y,-z') for s in(-1,1)]
    for z in(.35,1.75,3.,4.2,5.35): bx('fc_deal',-1.95,1.95,0,1.5,z-.07,z,skip='-x,+x,-y'); c=CR[R_.randrange(12)]; pic(G,fr(1.3),-1.85,0.,z,z+.95,0.,c); pic(G,fr(1.1),.05,1.85,z,z+.9,0.,(0,586,1020,760))
for v,sd_ in(('',3),('_b',8),('_c',21)):
    piece('shelf_store'+v,4.,1.5,6.6,src='guess: deal shelves; tins, cases and jars after the 1912 stores lists')(lambda q=sd_:stock(q)); far('shelf_store'+v)(lambda q=sd_:stockfar(q))
def linen(rows,seed):
    R_=random.Random(seed); zs=(.4,1.65,2.9,4.15,5.4); frame(4.,1.5,6.55,zs+(6.5,),'fc_pinet',slat=True)
    for z,r in zip(zs,rows):
        x=-1.86; y0,y1={'s':(4,124),'b':(132,252),'t':(260,380),'c':(516,636)}[r]
        while x<1.4: n=R_.choice((1,1,2)); w=min(.92*n,1.86-x); h=R_.uniform(.72,1.0); a=128*R_.randrange(9-n-0 if n<2 else 7)%896; pic(D,fr(1.32),x,x+w-.04,z,z+h,0.,(a,y0,a+128*n,y1)); bx('fc_blank' if r=='b' else 'fc_linen',x,x+w-.04,.12,1.316,z,z+h,skip='-z,-y'); x+=w+.02
for v,q in(('','sstbs'),('_b','tsbsc')):
    piece('shelf_linen'+v,4.,1.5,6.6,src='guess: slatted shelves; linen quantities 1912')(lambda q=q:linen(q,len(q)+ord(q[0])))
    far('shelf_linen'+v)(lambda q=q:([bx('fc_pinet',s*1.95-.05,s*1.95+.05,0,1.5,0,6.55,skip='-y,-z') for s in(-1,1)],[(bx('fc_pinet',-1.95,1.95,0,1.5,z-.07,z,skip='-x,+x,-y'),pic(D,fr(1.32),-1.85,1.85,z,z+.9,0.,(0,4,512,124) if r!='b' else (0,132,512,252)),quad('fc_linen',[(-1.85,0,z+.9),(1.85,0,z+.9),(1.85,1.32,z+.9),(-1.85,1.32,z+.9)],[(0,0),(1,0),(1,.4),(0,.4)])) for z,r in zip((.4,1.65,2.9,4.15,5.4),q)]))
def plates(x0,x1,y,z,h=.62): pic(D,fr(y+.5),x0,x1,z,z+h,0.,(0,772,int(min(1020,(x1-x0)*260)),892)); bx('fc_china',x0,x1,y,y+.496,z,z+h,skip='-z,-y')
def cups(x0,x1,y,z,m='fc_china'): [lathe(m,[(.055,-.30),(.12,-.24),(.145,-.06),(.150,0.),(.125,-.03)],(x,y,z),8) for x in np.arange(x0+.2,x1-.1,.36)]
@piece('shelf_china',4.,1.5,6.6,src='guess: plates on edge in racks, cups on hooks, so that nothing slides')
def _():
    zs=(.4,1.5,2.6,3.9,5.1); frame(4.,1.5,6.55,zs+(6.45,),'fc_join')
    for i,z in enumerate(zs): bx('fc_join',-1.9,1.9,1.40,1.47,z,z+.16,skip='-z'); (plates(-1.8,-.1,.5,z),plates(.05,1.8,.5,z)) if i in(0,1,3) else (cups(-1.8,1.8,.95,z+1.12),plates(-1.8,.9,.3,z,.5)); 
@far('shelf_china')
def _(): [bx('fc_join',s*1.95-.05,s*1.95+.05,0,1.5,0,6.55,skip='-y,-z') for s in(-1,1)]; [(bx('fc_join',-1.95,1.95,0,1.5,z-.07,z,skip='-x,+x,-y'),plates(-1.8,1.8,.5,z)) for z in(.4,1.5,2.6,3.9,5.1)]
def door_(x0,x1,z0,z1,y,m='fc_join',k=1):
    F=fr(y); slab(m,F,x0,x1,z0,z1,0.,.05); ring(m,F,rr(x0+.17,x1-.17,z0+.17,z1-.17,.02,1),[(0,.05),(.03,.075),(.07,.055)]) if x1-x0>.6 else None; lathe_on('fc_brass',F,x1-.10 if k>0 else x0+.10,(z0+z1)/2+.2,.05,[(.02,0),(.045,.05),(.03,.09),(0,.095)],6)
def cup(w,d,h,m,top,doors=2,over=.07):
    bx(m,-w/2,w/2,0,d,.28,h-.12,skip='-y,+z'); bx('fc_black',-w/2+.05,w/2-.05,0,d-.2,0,.28,skip='-y,+z,-z'); bx(top,-w/2-.0,w/2+.0,0,d+over,h-.12,h,skip='-y'); q=(w-.12)/doors; [door_(-w/2+.06+i*q+.02,-w/2+.06+(i+1)*q-.02,.36,h-.22,d,m,1 if i%2==0 else -1) for i in range(doors)]
@piece('counter_p',4.,2.,3.1,src='guess: painted pantry cupboards with a hardwood top')
def _(): cup(4.,1.9,3.05,'fc_join','fc_pinet',3); [bx('fc_nick',x-.45,x+.45,.5,1.3,3.05,3.075,skip='-z') for x in(-1.1,)]; lathe('fc_silver',[(.26,0),(.30,.18),(.24,.42),(.16,.50),(.05,.54),(.05,.60),(0,.62)],(.9,.9,3.05),12); tube('fc_silver',[(1.12,.9,3.25),(1.32,.9,3.38),(1.42,.9,3.55)],.035,5)
@far('counter_p')
def _(): bx('fc_join',-2,2,0,1.9,.1,2.93,skip='-y,-z,+z'); bx('fc_pinet',-2,2,0,1.97,2.93,3.05,skip='-y,-z')
@piece('dresser_p',4.,1.6,6.8,src='guess: a ship pantry dresser: cupboards, plate racks with a bar across, cups on hooks')
def _():
    cup(4.,1.55,3.,'fc_join','fc_pinet',3); [bx('fc_join',s*1.95-.05,s*1.95+.05,0,.95,3.,6.7,skip='-z,-y') for s in(-1,1)]; bx('fc_join',-2.04,2.04,0,1.05,6.7,6.8,skip='-y')
    for i,z in enumerate((3.95,4.95,5.85)): bx('fc_join',-1.9,1.9,0,.9,z-.06,z,skip='-x,+x,-y'); bx('fc_brass',-1.9,1.9,.84,.88,z+.20,z+.24,skip='-x,+x'); plates(-1.82,1.82,.2,z,.6)
    cups(-1.85,1.85,.62,3.88); bx('fc_join',-1.9,1.9,0,.03,3.,6.7,skip='-y')
@far('dresser_p')
def _(): bx('fc_join',-2,2,0,1.55,.1,2.9,skip='-y,-z'); bx('fc_pinet',-2,2,0,1.6,2.9,3.,skip='-y,-z'); [bx('fc_join',s*1.95-.05,s*1.95+.05,0,.95,3.,6.8,skip='-z,-y') for s in(-1,1)]; [(bx('fc_join',-1.9,1.9,0,.9,z-.06,z,skip='-x,+x,-y'),plates(-1.82,1.82,.2,z,.6)) for z in(3.95,4.95,5.85)]; bx('fc_join',-2,2,0,1.,6.72,6.8,skip='-y')
def taps(x,y,z,m='fc_brass'): [(lathe(m,[(.05,0),(.04,.30),(.055,.34),(0,.38)],(x+s*.32,y,z),7),tube(m,[(x+s*.32,y,z+.24),(x+s*.32,y+.30,z+.26),(x+s*.32,y+.36,z+.14)],.035,6),bx(m,x+s*.32-.12,x+s*.32+.12,y-.015,y+.015,z+.38,z+.41)) for s in(-1,1)]
@piece('sink_p',4.,2.,3.6,src='guess: a teak sink lined with metal, hot and cold taps, a grooved draining board')
def _():
    t='fc_pinet'; [bx(t,s*1.86-.09,s*1.86+.09,y,y+.18,0,2.9) for s in(-1,1) for y in(.03,1.72)]; bx(t,-2,2,0,.10,2.2,3.35,skip='-y'); bx(t,-2,2,1.85,2.,2.15,3.); bx(t,-2,-1.88,.1,1.85,2.15,3.); bx(t,.55,.67,.1,1.85,2.15,3.); bx('fc_zinc',-1.88,.55,.1,1.85,2.12,2.2,skip='-z')
    quad('fc_zinc',[(-1.88,.1,2.2),(.55,.1,2.2),(.55,.1,2.98),(-1.88,.1,2.98)][::-1],[(0,0)]*4); quad('fc_zinc',[(-1.88,1.85,2.2),(.55,1.85,2.2),(.55,1.85,2.98),(-1.88,1.85,2.98)],[(0,0)]*4); bx(t,.67,2.,.1,1.85,2.86,2.94); [bx('fc_deal',x-.03,x+.03,.12,1.8,2.94,2.965,skip='-z') for x in np.arange(.8,1.95,.17)]; taps(-.65,.16,3.16); plates(.95,1.75,.35,2.97,.55)
@far('sink_p')
def _(): bx('fc_pinet',-2,2,0,2,2.15,3.,skip='-y'); quad('fc_zinc',[(-1.85,.12,3.005),(.5,.12,3.005),(.5,1.85,3.005),(-1.85,1.85,3.005)],[(0,0)]*4); [bx('fc_pinet',s*1.86-.09,s*1.86+.09,1.7,1.9,0,2.2,skip='-z,+z') for s in(-1,1)]
@piece('hotpress',4.,2.2,3.2,src='steam hot presses are listed in the pantries (Shipbuilder 1911); the form is a guess')
def _():
    bx('fc_plate',-2,2,0,2.1,.3,3.05,skip='-y'); bx('fc_black',-1.9,1.9,.1,1.95,0,.3,skip='-z,+z,-y'); bx('fc_bright',-2.04,2.04,0,2.2,3.05,3.17,skip='-y'); F=fr(2.1)
    for a,b,d in((-1.92,.02,.03),(-.02,1.92,.07)): slab('fc_bright',F,a,b,.45,2.85,0.,d); ring('fc_nick',F,rr(a+.12,b-.12,.57,2.73,.05),[(0,d),(.02,d+.02),(.05,d)])
    [tube('fc_brass',[(x,2.17,1.45),(x,2.27,1.45),(x,2.27,1.95),(x,2.17,1.95)],.022,5) for x in(-1.6,1.6)]; [tube('fc_nick',[(-1.95,y,3.17),(-1.95,y,3.42),(1.95,y,3.42),(1.95,y,3.17)],.025,5) for y in(.12,)]; tube('fc_copper',[(1.8,.12,3.17),(1.8,.12,6.)],.045,6)
@far('hotpress')
def _(): bx('fc_bright',-2,2,0,2.12,.1,3.17,skip='-y,-z')
@piece('range_s',5.,3.2,3.4,src='a small coal range after the ship\'s galley pictures; details are a guess')
def _():
    bx('fc_black',-2.5,2.5,.1,2.9,.25,2.75,skip='-y'); bx('fc_iron',-2.42,2.42,.1,2.75,0,.25,skip='-z,+z,-y'); bx('fc_iron',-2.56,2.56,.05,3.02,2.75,2.90,skip='-y'); F=fr(2.9)
    for a,b in((-2.35,-.55),(.55,2.35)): slab('fc_iron',F,a,b,.55,2.2,0.,.09); [bx('fc_bright',a-.0,a+.42,2.99,3.03,z,z+.07) for z in(.8,1.85)]; lathe_on('fc_bright',F,b-.16,1.4,.09,[(.05,0),(.03,.08),(.07,.13),(0,.16)],7)
    slab('fc_iron',F,-.45,.45,1.45,2.35,0.,.10); [slab('fc_bright',F,-.36,.36,z,z+.05,.10,.12) for z in(1.6,1.75,1.9)]; slab('fc_iron',F,-.45,.45,.45,1.25,0.,.07)
    [lathe('fc_iron',[(.52,.0),(.50,.02),(.30,.02),(.29,.0),(.27,.02),(0,.02)],(x,y,2.90),14) for x in(-1.6,0,1.6) for y in(.9,2.05)]; tube('fc_bright',[(-2.45,3.05,2.55),(-2.45,3.26,2.55),(2.45,3.26,2.55),(2.45,3.05,2.55)],.035,6); tube('fc_bright',[(-2.4,.2,2.9),(-2.4,.2,3.3),(2.4,.2,3.3),(2.4,.2,2.9)],.03,5)
    lathe('fc_copper',[(.42,0),(.45,.05),(.45,.62),(.47,.64)],(1.6,.9,2.92),14); lathe('fc_copper',[(.47,.0),(.30,.10),(.05,.13),(.05,.2),(0,.22)],(1.6,.9,3.56),14); tube('fc_iron',[(-1.9,.25,2.9),(-1.9,.25,7.)],.26,10,cap=False)
@far('range_s')
def _(): bx('fc_black',-2.5,2.5,.1,2.95,0,2.9,skip='-y,-z'); [slab('fc_iron',fr(2.95),a,a+1.8,.55,2.2,0.,.08) for a in(-2.35,.55)]; tube('fc_iron',[(-1.9,.25,2.9),(-1.9,.25,7.)],.26,6,cap=False)
@piece('table_work',6.,2.8,3.,src='guess: a scrubbed deal table on turned legs')
def _(): bx('fc_deal',-3,3,0,2.8,2.86,3.); [bx('fc_deal',s*2.75-.13,s*2.75+.13,y,y+.26,0,2.86,skip='+z,-z') for s in(-1,1) for y in(.12,2.42)]; [bx('fc_deal',-2.65,2.65,y,y+.08,2.5,2.86,skip='-x,+x,+z') for y in(.2,2.52)]; bx('fc_deal',-2.7,2.7,.2,2.6,.55,.63); crate(-1.7,.6,.63,1.4,1.3,.9,5); lathe('fc_zinc',[(.55,0),(.75,.45),(.78,.46)],(1.2,1.4,.63),12); lathe('fc_china',[(.25,0),(.5,.35),(.53,.36),(.47,.33),(.2,.03),(0,.03)],(-1.6,1.4,3.),14)
@piece('table_mess',6.,2.2,2.5,src='guess: plain crew mess table with raised edges')
def _(): bx('fc_deal',-3,3,0,2.2,2.38,2.48); [bx('fc_deal',-3,3,y,y+.05,2.48,2.56,skip='-z') for y in(0.,2.15)]; [(bx('fc_iron',s*2.4-.05,s*2.4+.05,.95,1.25,0,2.38,skip='+z'),bx('fc_iron',s*2.4-.06,s*2.4+.06,.3,1.9,0,.07)) for s in(-1,1)]; [lathe('fc_enam',[(.12,0),(.15,.28),(.155,.29),(.13,.27),(.11,.03),(0,.03)],(x,y,2.48),8) for x,y in((-1.9,.5),(-.4,1.7),(1.1,.55),(2.2,1.6))]; [lathe('fc_enam',[(.2,0),(.36,.05),(.37,.06),(.2,.02),(0,.02)],(x,y,2.48),12) for x,y in((-1.2,.55),(.4,1.6),(1.8,.6))]
@piece('bench_mess',6.,1.,1.5,src='guess: plain bench')
def _(): bx('fc_deal',-3,3,0,.95,1.40,1.5); [bx('fc_deal',s*2.5-.06,s*2.5+.06,.1,.85,0,1.40,skip='+z') for s in(-1,1)]; bx('fc_deal',-2.44,2.44,.44,.52,.5,.72,skip='-x,+x')
@piece('locker',1.,1.5,6.2,src='guess: painted wooden crew locker')
def _():
    bx('fc_join',-.49,.49,0,1.44,.1,6.15,skip='-y'); bx('fc_black',-.45,.45,.05,1.38,0,.1,skip='-z,+z,-y'); F=fr(1.44); slab('fc_join',F,-.43,.43,.2,6.05,0.,.045); [slab('fc_dark',F,-.24,.24,z,z+.035,.045,.047) for z in(5.3,5.42,5.54,.62,.74,.86)]; lathe_on('fc_brass',F,-.33,3.35,.045,[(.028,0),(.02,.05),(.048,.09),(0,.12)],6); key(fr(1.486),-.33,3.1)
@far('locker')
def _(): bx('fc_join',-.485,.485,0,1.46,0,6.15,skip='-y,-z')
@piece('hookrail_c',4.,.3,5.8,src='guess')
def _(): bx('fc_join',-2,2,0,.06,5.35,5.7,skip='-y'); [tube('fc_brass',[(x,.06,5.6),(x,.16,5.62),(x,.24,5.72)],.02,5) or tube('fc_brass',[(x,.06,5.48),(x,.15,5.40),(x,.22,5.46)],.018,5) for x in np.arange(-1.75,1.8,.58)]
@piece('bins',4.,2.,3.2,src='guess: flour and meal bins with sloping lids')
def _():
    for s in(-1,1): x=s; bx('fc_deal',x-.96,x+.96,0,1.95,.1,2.2,skip='-y,+z'); quad('fc_deal',[(x-.96,0,2.2),(x-.96,1.95,2.2),(x-.96,0,3.1)],[(0,0),(.5,0),(0,.25)]) if False else None; plate('fc_deal',sd(x+.96,1),[(0,2.2),(1.95,2.2),(0,3.1)],-.02,0.); plate('fc_deal',sd(x-.96,-1),[(0,2.2),(1.95,2.2),(0,3.1)],-.02,0.); n=(.42,.906); grid('fc_deal',[[(x+u,2.03,2.17),(x+u,0,3.12)] for u in(-1.,1.)],[[(0,0),(.55,0)],[(0,.5),(.55,.5)]]); bx('fc_deal',x-1.,x+1.,1.97,2.03,2.05,2.2); tube('fc_iron',[(x-.2,2.03,2.1),(x-.2,2.13,2.1),(x+.2,2.13,2.1),(x+.2,2.03,2.1)],.022,5)
def pile(L):
    for q in L: crate(*q)
piece('crates',3.4,2.4,4.,src='cases stencilled with firms that supplied the ship: C. G. Hibbert, Oakley & Watling')(lambda:pile([(-.8,.2,0,1.7,1.9,1.5,0),(.95,.15,0,1.5,2.,1.25,1),(-.85,.3,1.5,1.55,1.7,1.2,3),(.9,.3,1.25,1.4,1.6,1.3,2),(.0,.4,2.7,1.5,1.4,1.1,7)]))
piece('crates_plain',3.4,2.4,4.,src='cargo in cases: what stood on them is not known, so nothing does')(lambda:pile([(-.8,.2,0,1.7,1.9,1.5,-1),(.95,.15,0,1.5,2.,1.25,-1),(-.85,.3,1.5,1.55,1.7,1.2,-1),(.9,.3,1.25,1.4,1.6,1.3,-1),(.0,.4,2.7,1.5,1.4,1.1,-1)]))
piece('crates_plain_b',3.4,2.4,4.,src='as crates_plain')(lambda:pile([(-.55,.1,0,2.1,2.1,1.2,-1),(1.1,.2,0,1.15,1.9,1.2,-1),(-.8,.2,1.2,1.6,1.9,1.35,-1),(.75,.25,1.2,1.4,1.8,1.1,-1)]))
piece('crates_b',3.4,2.4,4.,src='as crates')(lambda:pile([(-.55,.1,0,2.1,2.1,1.2,6),(1.1,.2,0,1.15,1.9,1.2,4),(-.8,.2,1.2,1.6,1.9,1.35,9),(.75,.25,1.2,1.4,1.8,1.1,10)]))
piece('crates_c',3.4,2.4,4.,src='as crates')(lambda:pile([(-.85,.15,0,1.6,2.,1.8,8),(.8,.1,0,1.6,2.1,1.6,5),(.75,.2,1.6,1.45,1.8,1.4,11),(-.8,.25,1.8,1.4,1.7,1.0,4)]))
def rad(r,t): return r*(.80+.20*math.sin(math.pi*min(1.,max(0.,t))))
def cask(x,y,z,r,h,seg=16,px=True):
    e=.8*r; lathe('fc_pinet',[(rad(r,t),h*t) for t in np.linspace(0,1,9)]+[(e-.07,h),(e-.07,h-.10)],(x,y,z),seg)
    for t in(.07,.27,.73,.93): lathe('fc_iron',[(rad(r,t-.055/h)+.004,h*t-.055),(rad(r,t-.055/h)+.02,h*t-.055),(rad(r,t)+.022,h*t),(rad(r,t+.055/h)+.02,h*t+.055),(rad(r,t+.055/h)+.004,h*t+.055)],(x,y,z),seg)
    A=[2*np.pi*i/seg for i in range(seg)]; add('fc_deal',[(x+(e-.07)*math.cos(a),y+(e-.07)*math.sin(a),z+h-.10) for a in A],[tuple(range(seg))],[[(.2*math.cos(a),.4*math.sin(a)) for a in A]])
@piece('barrels',4.4,2.2,3.,src='guess')
def _(): cask(-1.2,1.05,0,.98,2.75); cask(1.05,1.0,0,.95,2.6)
@piece('casks',4.8,2.4,4.6,src='850 gallons of draught beer are listed for the bars; the casks are a guess')
def _():
    [bx('fc_deal',-2.35,2.35,y,y+.25,.3,.62) for y in(.45,1.7)]; [bx('fc_deal',s*2.1-.13,s*2.1+.13,.3,2.1,0,.3) for s in(-1,1)]
    for x,z,r in((-1.2,1.55,.98),(1.0,1.55,.98),(-.1,3.35,.95)):
        S=16; A=np.linspace(0,2*np.pi,S+1); e=.8*r; P=[(rad(r,t),.12+2.2*t) for t in np.linspace(0,1,9)]+[(e-.07,2.32),(e-.07,2.24)]
        grid('fc_pinet',[[(x+q*math.cos(a),y,z+q*math.sin(a)) for a in A] for q,y in P],[[(j*.15,i*.09) for i in range(S+1)] for j in range(len(P))],flip=True)
        for t in(.08,.28,.72,.92): grid('fc_iron',[[(x+q*math.cos(a),.12+2.2*t+k,z+q*math.sin(a)) for a in A] for q,k in((rad(r,t-.027)+.004,-.06),(rad(r,t-.027)+.02,-.06),(rad(r,t)+.022,0.),(rad(r,t+.027)+.02,.06),(rad(r,t+.027)+.004,.06))],[[(0,0)]*(S+1)]*5,flip=True)
        A=A[:-1]; add('fc_deal',[(x+(e-.04)*math.cos(a),.20,z+(e-.04)*math.sin(a)) for a in A],[tuple(range(S))],[[(.2*math.cos(a),.4*math.sin(a)) for a in A]]); add(G,[(x+(e-.07)*math.cos(a),2.24,z+(e-.07)*math.sin(a)) for a in A],[tuple(range(S))[::-1]],[[(.875-.115*math.cos(a),.125+.115*math.sin(a)) for a in A][::-1]]); lathe_on('fc_brass',fr(2.24),x,z-r*.55,0.,[(.045,0),(.045,.22),(.07,.24),(0,.3)],7) if z<3 else None
def heap(L,k): [sack(*q,k if k<9 else i) for i,q in enumerate(L)]
piece('sacks',4.2,2.6,3.2,src='flour and potatoes are in the 1912 stores list; the sacks are a guess')(lambda:heap([(-1.35,.25,0,1.35,2.6,.85),(0.05,.2,0,1.3,2.7,.9),(1.4,.3,0,1.3,2.5,.85),(-.7,1.3,0,1.35,2.45,.85),(.8,1.35,0,1.3,2.35,.85)],0))
piece('sacks_b',4.2,2.6,3.2,src='as sacks')(lambda:heap([(-1.3,.25,0,1.35,2.4,.9),(0.1,.2,0,1.3,2.5,.9),(1.4,.3,0,1.25,2.4,.85),(.1,1.35,0,1.35,2.2,.9)],1))
piece('sacks_mail',4.2,2.6,3.2,src='3,364 bags of mail were carried (British inquiry)')(lambda:heap([(-1.4,.25,0,1.3,2.9,.85),(-.05,.2,0,1.25,3.0,.9),(1.3,.3,0,1.3,2.8,.85),(-.75,1.25,0,1.3,2.7,.85),(.75,1.3,0,1.3,2.75,.85)],2))
piece('sacks_plain',4.2,2.6,3.2,src='as sacks: unmarked canvas for linen, waste and ash')(lambda:heap([(-1.35,.25,0,1.35,2.3,.9),(0.05,.2,0,1.3,2.55,.95),(1.4,.3,0,1.25,2.2,.9),(-.6,1.3,0,1.35,2.35,.9)],-1))
def trunk_(m,sl,w,d,h,x=0.,y=0.,z=0.,dome=False):
    bx(m,x-w/2,x+w/2,y,y+d,z,z+h,skip='-z'); [bx(sl,x-w/2-.01,x+w/2+.01,y+d,y+d+.04,z+v,z+v+.13) for v in(h*.14,h*.52,h*.86)]; [bx(sl,x-w/2,x+w/2,y+d*v-.07,y+d*v+.07,z+h,z+h+.04,skip='-z') for v in(.2,.5,.8)]; [bx('fc_brass',x+s*(w/2-.09)-.10,x+s*(w/2-.09)+.10,y+d-.12,y+d+.05,z+v,z+v+.18) for s in(-1,1) for v in(0.,h-.16)]
    bx('fc_brass',x-.12,x+.12,y+d+.04,y+d+.07,z+h*.62,z+h*.88); [bx('fc_brass',x+s*w*.30-.05,x+s*w*.30+.05,y+d+.03,y+d+.065,z+h*.62,z+h*.86) for s in(-1,1)]; [tube('fc_lea',[(x+s*(w/2),y+d*.35,z+h*.6),(x+s*(w/2+.09),y+d*.42,z+h*.56),(x+s*(w/2+.09),y+d*.58,z+h*.56),(x+s*(w/2),y+d*.65,z+h*.6)],.035,5) for s in(-1,1)]; bx('fc_paper',x-w*.40,x-w*.40+.42,y+d+.0,y+d+.006,z+h*.30,z+h*.48,skip='-y')
piece('trunk',3.2,1.7,1.9,src='guess: cabin trunks of the time')(lambda:trunk_('fc_lea','fc_pinet',3.1,1.65,1.8))
piece('trunk_b',3.2,1.7,1.9,src='guess')(lambda:(trunk_('fc_canv','fc_mah2' if 'fc_mah2' in M else 'fc_pinet',2.7,1.6,1.35),trunk_('fc_lea','fc_iron',2.0,1.2,.75,-.2,.2,1.39)))
piece('trunk_c',3.2,1.7,1.9,src='guess')(lambda:trunk_('fc_red' if False else 'fc_slate','fc_deal',3.0,1.6,1.7))
@piece('meatrail',4.,1.6,7.,body=[(-1.9,1.9,.2,1.4,1.6,6.6)],src='75,000 lb of fresh meat are in the 1912 stores list; the rail, hooks and muslin wrapping are a guess')
def _():
    bx('fc_galv',-2,2,.75,.83,6.72,6.95); [tube('fc_galv',[(s*1.7,.79,6.95),(s*1.7,.79,7.6)],.035,5,cap=False) for s in(-1,1)]
    QUARTER=[(0,.075),(.05,.095),(.11,.125),(.18,.20),(.26,.31),(.36,.41),(.46,.445),(.57,.41),(.68,.37),(.80,.355),(.90,.35),(.97,.335),(1.,.30)]; SHEEP=[(0,.10),(.05,.15),(.12,.215),(.22,.265),(.34,.255),(.48,.22),(.62,.235),(.75,.255),(.86,.225),(.94,.14),(1.,.05)]
    for i,(x,h) in enumerate(((-1.42,4.35),(-.50,3.35),(.42,4.2),(1.38,3.45))):
        beef=i%2==0; pr=QUARTER if beef else SHEEP; z1=6.42 if beef else 5.85; sd_=1 if i<2 else -1; N=20; A=np.linspace(0,2*np.pi,N+1); wr=np.random.default_rng(7+i); ph=wr.uniform(0,6.28,3); P=[]
        if beef: tube('fc_bright',[(x,.79,6.98),(x+.08,.79,6.95),(x+.10,.79,6.82),(x+.02,.79,6.62),(x,.79,6.36)],.024,5)
        else:   # the hind legs spread on a wooden gambrel
            tube('fc_deal',[(x-.27,.79,6.34),(x,.79,6.40),(x+.27,.79,6.34)],.035,6); tube('fc_bright',[(x,.79,6.98),(x+.07,.79,6.93),(x+.06,.79,6.6),(x,.79,6.38)],.022,5)
            for s in(-1,1): grid('fc_linen',[[(x+s*(.24-.13*t**1.4)+q*math.cos(a),.79+q*math.sin(a),6.36-.80*t) for a in np.linspace(0,2*np.pi,11)] for t,q in((0,.045),(.2,.055),(.45,.085),(.7,.12),(1.,.13))],[[(k*.05,j*.12) for k in range(11)] for j in range(5)])
        for t,q in pr:   # flatter on the cut side, a slow bend, and the cloth drawn into upright folds
            row=[]
            for a in A:
                c_,s_=math.cos(a),math.sin(a); f=1+.030*math.sin(7*a+ph[0]+2.2*t)+.018*math.sin(12*a+ph[1]-3*t); d=(.60 if s_>0 else .82) if beef else .84; bend=sd_*.10*math.sin(2.6*t+.4) if beef else .02*math.sin(5*t+ph[2])
                row.append((x+bend+q*f*c_,.79+q*f*s_*d,z1-h*t+.03*math.sin(3*a+ph[2])*(t>.9)))
            P.append(row)
        U=[[(k*.10,j*.16) for k in range(N+1)] for j in range(len(P))]; grid('fc_linen',P,U)
        tube('fc_rope',[(px,py,pz) for px,py,pz in [P[1][k] for k in range(0,N+1,2)]],.018,4)
        if beef:   # the cut end shows below the cloth: dark lean inside a rim of fat
            e=np.array(P[-1][:-1]); m=e.mean(0); F1=m+(e-m)*.985+[0,0,-.05]; F2=m+(e-m)*.84+[0,0,-.07]; grid('fc_fat',[list(map(tuple,np.r_[r,r[:1]])) for r in(e,F1,F2)],[[(k*.1,j*.1) for k in range(N+1)] for j in range(3)]); add('fc_meat',F2,[tuple(range(N))[::-1]],[[(0,0)]*N])
        else: add('fc_linen',P[-1][:-1],[tuple(range(N))[::-1]],[[(0,0)]*N])
@piece('desk_c',4.,2.,3.2,src='guess: plain office desk')
def _():
    t='fc_mah'; bx(t,-2,2,0,2.,2.42,2.54); bx('fc_lea',-1.7,1.7,.45,1.8,2.54,2.548,skip='-z')
    for s in(-1,1): x=s*1.4; bx(t,x-.55,x+.55,.05,1.85,.12,2.42,skip='-y,+z'); [(slab(t,fr(1.85),x-.48,x+.48,z,z+.62,0.,.04),lathe_on('fc_brass',fr(1.89),x,z+.32,0.,[(.02,0),(.02,.05),(.05,.08),(0,.11)],6)) for z in(.25,.95,1.65)]
    bx(t,-2,2,0,.28,2.54,3.15,skip='-y'); pic(D,fr(.28),-1.9,1.9,2.62,3.08,.002,(0,904,1020,1020)); bx('fc_paper',-.45,.45,.75,1.4,2.55,2.556,skip='-z'); lathe('fc_glass',[(.10,0),(.10,.10),(.05,.13),(.05,.17),(0,.17)],(.8,.62,2.55),8); tube('fc_dark',[(.5,.75,2.57),(1.0,.95,2.58)],.012,4)
@piece('chair_c',1.5,1.6,2.9,src='guess: a plain wooden chair')
def _(): t='fc_mah'; plate(t,lambda u,v,d:(u,v,1.42+d),rr(-.68,.68,.12,1.5,.18),0.,.09); [tube(t,[(s*.56,1.38,1.42),(s*.63,1.46,0)],.05,6) for s in(-1,1)]; [tube(t,[(s*.60,-.0,0),(s*.54,.16,1.42),(s*.56,.08,2.85)],.05,6) for s in(-1,1)]; bx(t,-.62,.62,.05,.13,2.55,2.88); bx(t,-.56,.56,.09,.14,2.0,2.14); [tube(t,[(x,.13,1.5),(x,.10,2.56)],.022,5) for x in(-.3,-.1,.1,.3)]; [tube(t,[(s*.59,.1,.6),(s*.60,1.42,.6)],.028,5) for s in(-1,1)]
@piece('cabinet_med',2.6,1.2,6.,src='guess: white dispensary cabinet with glazed doors')
def _():
    cup(2.6,1.12,2.6,'fc_join','fc_marb',2); [bx('fc_join',s*1.24-.06,s*1.24+.06,0,.9,2.6,5.95,skip='-z,-y') for s in(-1,1)]; bx('fc_join',-1.34,1.34,0,.96,5.85,6.,skip='-y'); bx('fc_join',-1.2,1.2,0,.03,2.6,5.9,skip='-y'); R_=random.Random(5)
    for z in(2.62,3.45,4.25,5.05):
        z>2.7 and bx('fc_join',-1.18,1.18,.02,.8,z-.04,z,skip='-x,+x,-y')
        for x in np.arange(-1.0,1.05,.29): r=R_.uniform(.075,.11); h=R_.uniform(.34,.56); lathe(R_.choice(('fc_amber','fc_bott','fc_china','fc_glass')),[(r,0),(r,h*.62),(r*.4,h*.76),(r*.4,h*.92),(r*.55,h*.93),(r*.5,h),(0,h)],(x,.42,z),7)
    [(bx('fc_join',a,b,.88,.93,2.62,5.85) if b-a<.12 else None) for a,b in((-1.19,-1.10),(-.045,.045),(1.10,1.19))]; [bx('fc_join',-1.2,1.2,.88,.93,z,z+.09,skip='-x,+x') for z in(2.62,5.76)]; lathe_on('fc_brass',fr(.93),.12,4.1,0.,[(.02,0),(.045,.05),(0,.09)],6)
@piece('cot_h',6.4,2.6,3.2,src='guess: white iron hospital cot, swinging cots are not shown on the plan')
def _():
    for s in(-1,1): h=3.1 if s<0 else 2.5; tube('fc_enam',[(s*3.12,.12,0),(s*3.12,.12,h-.25),(s*3.12,.35,h),(s*3.12,2.2,h),(s*3.12,2.43,h-.25),(s*3.12,2.43,0)],.055,7); [tube('fc_enam',[(s*3.12,y,1.2),(s*3.12,y,h)],.028,5) for y in(.6,.95,1.3,1.65,2.0)]; tube('fc_enam',[(s*3.12,.12,1.2),(s*3.12,2.43,1.2)],.04,6)
    [tube('fc_enam',[(-3.12,y,1.2),(3.12,y,1.2)],.045,6) for y in(.12,2.43)]; bx('fc_tick' if 'fc_tick' in M else 'fc_linen',-3.02,3.02,.18,2.37,1.24,1.66); bx('fc_linen',-2.0,3.04,.14,2.41,1.6,1.74); bx('fc_blank',-1.6,3.05,.12,2.43,1.62,1.76); bx('fc_linen',-1.95,-1.55,.12,2.43,1.66,1.785)
    P=[[(-2.45+.52*u*(1-.10*abs(v)**3),1.27+.92*v*(1-.10*abs(u)**3),1.70+.34*max(0.,(1-u**4)*(1-v**4))**.5) for v in np.linspace(-1,1,9)] for u in np.linspace(-1,1,7)]; grid('fc_linen',P,[[(i*.05,j*.05) for i in range(9)] for j in range(7)],flip=True)
@piece('pigeon',4.,1.3,6.4,src='sorting racks of the sea post office; Titanic\'s own were found empty of pictures, so the form is a guess')
def _():
    t='fc_pinet'; [bx(t,s*1.96-.04,s*1.96+.04,0,1.25,0,6.35,skip='-y') for s in(-1,1)]; bx(t,-2,2,0,1.3,2.55,2.67,skip='-y'); bx(t,-2,2,0,1.25,6.3,6.4,skip='-y'); bx('fc_dark',-1.92,1.92,0,.05,2.67,6.3,skip='-y')
    Z=np.linspace(2.72,6.3,7); X=np.linspace(-1.92,1.92,9); [bx(t,-1.92,1.92,.05,1.1,z-.02,z+.02,skip='-x,+x,-y') for z in Z[1:-1]]; [bx(t,x-.018,x+.018,.05,1.1,2.67,6.3,skip='-z,+z,-y') for x in X[1:-1]]; [pic(D,fr(.75),X[i]+.03,X[i+1]-.03,Z[j]+.02,Z[j]+.40,0.,(128*((i*3+j)%8)+4,904,128*((i*3+j)%8)+124,1020)) for i in range(8) for j in range(6) if (i*5+j*3)%7]
    cup(3.84,1.2,2.55,t,t,3,.0)
@far('pigeon')
def _(): t='fc_pinet'; bx(t,-2,2,0,1.25,0,2.67,skip='-y,-z'); [bx(t,s*1.96-.04,s*1.96+.04,0,1.2,2.67,6.4,skip='-y,-z') for s in(-1,1)]; [pic(D,fr(.8),-1.92,1.92,z,z+.55,0.,(0,904,1020,1020)) for z in np.linspace(2.72,6.3,7)[:-1]]; bx(t,-2,2,0,1.2,6.3,6.4,skip='-y')
@piece('sirocco',4.2,4.,5.,src='Davidson\'s "Sirocco" fans ventilated the ship (Shipbuilder 1911); the casing is drawn from catalogues of the time from memory: a guess')
def _():
    N=22; c=(-.45,2.5); r=lambda a:1.55+.45*(a/(2*np.pi)); A=np.linspace(0,2*np.pi,N+1); m='fc_plate'
    for y,s in((.9,-1),(2.6,1)): add(m,[(c[0]+r(a)*math.cos(a),y,c[1]+r(a)*math.sin(a)) for a in A[:-1]],[tuple(range(N))[::(1 if s<0 else -1)]],[[(math.cos(a),math.sin(a)) for a in A[:-1]][::(1 if s<0 else -1)]])
    grid(m,[[(c[0]+r(a)*math.cos(a),y,c[1]+r(a)*math.sin(a)) for y in(.9,2.6)] for a in A],[[(a,0),(a,.6)] for a in A],flip=True); bx(m,1.05,2.05,.9,2.6,2.3,4.9); bx('fc_iron',1.0,2.1,.85,2.65,4.85,4.95); lathe_on('fc_iron',fr(2.6),c[0],c[1],0.,[(.95,0),(.95,.12),(.78,.16),(.70,.02)],20); add('fc_dark',[(c[0]+.75*math.cos(a),2.68,c[1]+.75*math.sin(a)) for a in A[:-1]],[tuple(range(N))[::-1]],[[(0,0)]*N]); [bx('fc_black',x,x+.3,.8,3.6,0,.95) for x in(-1.6,.5)]
    lathe_on('fc_green' if 'fc_green' in M else 'fc_iron',fr(2.62),c[0],c[1],.35,[(.28,0),(.62,.05),(.66,.15),(.66,.75),(.55,.95),(.2,1.0),(0,1.0)],16); bx('fc_iron',-1.05,.15,2.95,3.6,1.55,1.95); bx('fc_brass',-.65,-.25,3.55,3.62,2.45,2.65)
@piece('phone',.8,.5,5.4,src='Alfred Graham\'s telephones were fitted (Shipbuilder 1911); this wall set is a guess')
def _(): F=fr(0.); slab('fc_mah',F,-.32,.32,4.3,5.3,0.,.06); bx('fc_mah',-.27,.27,.06,.32,4.45,5.1,skip='-y'); [lathe_on('fc_nick',F,s*.13,5.2,.06,[(.03,0),(.03,.06),(.11,.08),(.09,.13),(0,.16)],10) for s in(-1,1)]; lathe_on('fc_black',F,0,4.8,.32,[(.04,0),(.04,.10),(.12,.20),(.13,.21),(.05,.13),(0,.13)],10); tube('fc_nick',[(-.27,.18,4.95),(-.36,.18,4.97),(-.38,.18,5.05)],.018,5); lathe('fc_black',[(.05,-.42),(.085,-.40),(.045,-.30),(.04,-.05),(.055,0),(0,.01)],(-.38,.18,5.03),8)
@piece('ptube',2.2,1.5,8.2,src='two polished brass message tubes with trumpet mouths, after Father Browne\'s photograph of the other end in the Marconi room; that this end looked the same is a guess')
def _():
    F=fr(0.); [tube('fc_brass',[(x,.20,8.3),(x,.20,4.9),(x,.26,4.45),(x,.44,4.14),(x,.62,4.02)],.105,12,cap=False) for x in(-.42,.10)]; [box('fc_mah',x-.16,x+.16,0,.12,z,z+.10) for x in(-.42,.10) for z in(5.3,7.2)]
    for x in(-.42,.10):
        A=np.linspace(0,2*np.pi,15); R=[(.105,0.),(.115,.10),(.15,.20),(.20,.26),(.21,.27)]; d=(0,.82,-.57); e=(0,.57,.82); grid('fc_brass',[[(x+r*math.cos(a),.60+d[1]*q+e[1]*r*math.sin(a),4.03+d[2]*q+e[2]*r*math.sin(a)) for r,q in R] for a in A],[[(0,0)]*5]*15); grid('fc_dark',[[(x+r*math.cos(a),.60+d[1]*q+e[1]*r*math.sin(a),4.03+d[2]*q+e[2]*r*math.sin(a)) for r,q in((.20,.265),(.10,.06))] for a in A],[[(0,0)]*2]*15,flip=True)
    bx('fc_mah',-1.05,1.05,0,1.42,2.82,2.90); [taper('fc_mah',s*.85,.12,2.0,.05,2.82,.11) for s in(-1,1)]; [tube('fc_mah',[(s*.85,.14,2.05),(s*.85,1.2,2.80)],.05,5) for s in(-1,1)]   # a bracket shelf with a wire tray for the message tubes to drop into
    for z in(2.93,3.12,3.30): tube('fc_iron',[(-.78,.30,z),(.46,.30,z),(.46,1.34,z),(-.78,1.34,z),(-.78,.30,z)],.013,4,cap=False)
    for x in np.linspace(-.78,.46,11): [tube('fc_iron',[(x,y,2.90),(x,y,3.30)],.009,3,cap=False) for y in(.30,1.34)]
    for y in np.linspace(.30,1.34,9): [tube('fc_iron',[(x,y,2.90),(x,y,3.30)],.009,3,cap=False) for x in(-.78,.46)]
    for x,y,a in((-.40,.72,.3),(.05,.95,-.5)): c,s=math.cos(a),math.sin(a); tube('fc_brass',[(x-.22*c,y-.22*s,2.99),(x+.22*c,y+.22*s,2.99)],.062,9)   # two carriers
    bx('fc_linen',.58,.98,.55,1.12,2.90,2.98)   # a pad of forms
@far('ptube')
def _(): [tube('fc_brass',[(x,.20,8.3),(x,.20,4.7),(x,.75,3.95)],.12,5) for x in(-.42,.10)]; bx('fc_mah',-1.05,1.05,0,1.42,2.8,2.9); bx('fc_iron',-.78,.46,.30,1.34,2.9,3.2)
@piece('hooks_f',2.,.3,5.8,src='guess: plated coat hooks on a white moulded board')
def _():
    F=fr(0.); slab('fc_join',F,-.98,.98,5.38,5.72,0.,.05); ring('fc_join',F,rr(-.93,.93,5.42,5.68,.03,1),[(0,.05),(.02,.066),(.045,.05)])
    for x in(-.66,0,.66): lathe_on('fc_silver',F,x,5.55,.05,[(.055,0),(.050,.02),(.03,.03),(0,.032)],9); tube('fc_silver',[(x,.07,5.57),(x,.17,5.60),(x,.24,5.69)],.017,5); tube('fc_silver',[(x,.07,5.53),(x,.14,5.45),(x,.20,5.49)],.015,5); lathe('fc_silver',[(0,0),(.028,.012),(.026,.034),(0,.045)],(x,.245,5.675),7)
# ---- lamp room and carpenter's shop, C Deck forward (named on the 1911 plan). Boat lamps after TTSM ch. 23: oil, about 10 in high and 6 in square. How the rooms were fitted is not known
def taper(m,x,y,z0,a,z1,b):
    q=[(-1,-1),(1,-1),(1,1),(-1,1)]
    for i in range(4): (c,d),(e,f)=q[i],q[(i+1)%4]; quad(m,[(x+c*a,y+d*a,z0),(x+e*a,y+f*a,z0),(x+e*b,y+f*b,z1),(x+c*b,y+d*b,z1)],[(0,0),(.1,0),(.1,.1),(0,.1)])
def boatlamp(x,y,z):
    bx('fc_zinc',x-.25,x+.25,y-.25,y+.25,z,z+.13,skip='-z'); [bx('fc_zinc',x+a*.225-.022,x+a*.225+.022,y+b*.225-.022,y+b*.225+.022,z+.13,z+.52,skip='-z,+z') for a in(-1,1) for b in(-1,1)]; bx('fc_frost',x-.205,x+.205,y-.205,y+.205,z+.13,z+.52,skip='-z,+z')
    taper('fc_zinc',x,y,z+.52,.265,z+.66,.10); bx('fc_zinc',x-.085,x+.085,y-.085,y+.085,z+.66,z+.75,skip='-z'); taper('fc_zinc',x,y,z+.75,.13,z+.80,.02); tube('fc_iron',[(x-.22,y,z+.60),(x-.20,y,z+.93),(x+.20,y,z+.93),(x+.22,y,z+.60)],.011,4,cap=False)
def globelamp(x,y,z,m='fc_zinc'):
    lathe(m,[(.30,0),(.30,.05),(.27,.07),(.27,.24),(.17,.30)],(x,y,z),12); lathe('fc_frost',[(.15,.30),(.225,.44),(.225,.58),(.13,.74)],(x,y,z),12); lathe(m,[(.15,.74),(.19,.80),(.15,.90),(.08,.92),(.08,1.0),(.12,1.02),(0,1.07)],(x,y,z),12)
    [tube('fc_iron',[(x+.25*math.cos(a),y+.25*math.sin(a),z+.24),(x+.27*math.cos(a),y+.27*math.sin(a),z+.52),(x+.18*math.cos(a),y+.18*math.sin(a),z+.80)],.010,4,cap=False) for a in(.8,2.37,3.94,5.5)]; tube('fc_iron',[(x-.2,y,z+.82),(x-.24,y,z+1.12),(x,y,z+1.24),(x+.24,y,z+1.12),(x+.2,y,z+.82)],.010,4,cap=False)
def shiplamp(x,y,z,lens):   # spare oil lamps for the masthead and the sides
    lathe('fc_copper',[(.44,0),(.46,.03),(.46,.10),(.42,.12),(.42,.30)],(x,y,z),16); lathe(lens,[(.39,.30),(.43,.42),(.43,.62),(.39,.74)],(x,y,z),16); lathe('fc_copper',[(.42,.74),(.46,.77),(.42,.82),(.22,.98),(.20,1.10),(.26,1.12),(.24,1.17),(0,1.22)],(x,y,z),16); tube('fc_brass',[(x-.42,y,z+.78),(x-.40,y,z+1.22),(x,y,z+1.36),(x+.40,y,z+1.22),(x+.42,y,z+.78)],.018,5,cap=False)
def oilcan(x,y,z,k=1.,m='fc_zinc'):
    lathe(m,[(.30*k,0),(.31*k,.02*k),(.30*k,.62*k),(.12*k,.84*k),(.10*k,.96*k),(.13*k,.98*k),(0,1.0*k)],(x,y,z),12); tube(m,[(x+.28*k,y,z+.12*k),(x+.46*k,y,z+.55*k),(x+.62*k,y,z+1.02*k)],[.05*k,.035*k,.02*k],6); tube(m,[(x-.11*k,y,z+.90*k),(x-.42*k,y,z+.82*k),(x-.42*k,y,z+.40*k),(x-.29*k,y,z+.30*k)],.02*k,5,cap=False)
def lampshelf(far=False):
    zs=(.35,1.75,3.05,4.25,5.4); [bx('fc_deal',s*1.95-.05,s*1.95+.05,y0,y0+.14,0,6.55) for s in(-1,1) for y0 in((0.,) if far else (0.,1.36))]
    for i,z in enumerate(zs+(6.5,)): bx('fc_zinc',-1.98,1.98,.01,1.5,z-.06,z,skip='-y')
    if far: [bx('fc_zinc',-1.8+.6*i,-1.8+.6*i+.44,.5,1.1,z,z+.75,skip='-y,-z') for z in zs[1:] for i in range(6)]; return
    [oilcan(-1.45+.95*i,.75,zs[0],1.) for i in range(4)]; [globelamp(-1.55+.62*i,.72,zs[1]) for i in range(6)]
    for q in zs[2:4]: [boatlamp(-1.62+.54*i,y,q) for i in range(7) for y in(.42,1.06)]
    [shiplamp(-1.35+1.08*i,.75,zs[4]-.32 if False else zs[4],l) for i,l in enumerate(('fc_frost','fc_red','fc_green'))]
piece('shelf_lamps',4.,1.5,6.8,src='boat lamps after TTSM ch. 23 (oil, 10 in high, 6 in square); the other lamps and the shelves are a guess')(lampshelf); far('shelf_lamps')(lambda:lampshelf(True))
@piece('bench_lamp',5.,2.2,4.1,src='guess: zinc-covered bench where lamps were cleaned, filled and trimmed')
def _():
    bx('fc_zinc',-2.5,2.5,0,2.2,2.86,2.92); bx('fc_deal',-2.5,2.5,.02,2.18,2.70,2.86,skip='+z'); [bx('fc_deal',s*2.3-.13,s*2.3+.13,y,y+.26,0,2.70,skip='+z,-z') for s in(-1,1) for y in(.06,1.86)]; bx('fc_deal',-2.4,2.4,.1,2.1,.62,.70)
    boatlamp(-1.75,.8,2.92); boatlamp(-1.1,.65,2.92); globelamp(-.35,.8,2.92); shiplamp(1.65,.72,2.92,'fc_frost'); oilcan(.55,.75,2.92,.8,'fc_copper'); bx('fc_deal',.1,.9,1.35,1.85,2.92,3.12,skip='-z,+z'); bx('fc_canv',.14,.86,1.39,1.81,2.95,3.06,skip='-z'); bx('fc_canv',-1.5,-.8,1.4,1.9,2.92,2.98,skip='-z'); lathe('fc_zinc',[(.05,0),(.05,.22),(.24,.46),(.25,.47)],(-.35,1.55,2.92),12); [oilcan(x,1.1,.70,1.25) for x in(-1.5,-.3,.9)]
@piece('oiltank',2.4,2.,4.6,src='guess: a galvanised tank for the colza and paraffin oil')
def _():
    [bx('fc_iron',s*1.05-.06,s*1.05+.06,y,y+.12,0,1.55) for s in(-1,1) for y in(.1,1.7)]; bx('fc_iron',-1.15,1.15,.06,1.86,1.46,1.55); bx('fc_galv',-1.1,1.1,.1,1.82,1.55,4.3,skip='-z'); bx('fc_galv',-1.16,1.16,.04,1.88,4.3,4.38); [bx('fc_galv',-1.115,1.115,.085,1.835,z,z+.07,skip='-z') for z in(1.62,2.9,4.16)]
    lathe('fc_galv',[(.34,0),(.36,.03),(.36,.12),(0,.16)],(0,.95,4.38),14); lathe_on('fc_brass',fr(1.82),0,1.85,0.,[(.10,0),(.10,.04),(.05,.06),(.05,.34),(.0,.36)],8); tube('fc_brass',[(0,2.10,1.88),(0,2.13,1.68)],.04,6); tube('fc_brass',[(-.12,2.06,2.0),(.12,2.06,2.0)],.018,5); bx('fc_zinc',-.6,.6,1.2,1.96,0.,.05); [bx('fc_zinc',a,b,c,d,.05,.18) for a,b,c,d in((-.6,-.57,1.2,1.96),(.57,.6,1.2,1.96),(-.6,.6,1.93,1.96),(-.6,.6,1.2,1.23))]; oilcan(-.1,1.55,.05,.9)
@piece('bench_joiner',7.,2.5,6.3,src='guess: a joiner\'s bench with his tools on the wall behind it')
def _():
    boards(lambda u,v,e:(u,v,2.8+e),-3.5,3.5,.02,2.4,4,.2); bx('fc_deal',-3.5,3.5,.02,2.4,2.52,2.798,skip='+z'); [bx('fc_deal',s*3.05-.17,s*3.05+.17,y,y+.34,0,2.52,skip='+z,-z') for s in(-1,1) for y in(.12,1.95)]; [bx('fc_deal',-2.9,2.9,y,y+.14,.55,.95) for y in(.2,2.08)]; [bx('fc_deal',-2.7+.1*i,2.6-.25*i,.36+.42*i,.36+.42*i+.36,.95,1.03+.05*(i%2)) for i in range(4)]
    bx('fc_iron',-2.6,-1.75,2.4,2.52,2.05,2.78); bx('fc_iron',-2.6,-1.75,2.78,2.92,2.05,2.78); tube('fc_bright',[(-2.17,2.50,2.35),(-2.17,3.05,2.35)],.055,8); tube('fc_bright',[(-2.55,3.02,2.28),(-1.8,3.02,2.43)],.026,6)   # the vice
    def plane(x,y,l,a):
        c,s_=math.cos(a),math.sin(a); W=lambda u,v:(x+u*c-v*s_,y+u*s_+v*c); K=[W(-l/2,-.12),W(l/2,-.12),W(l/2,.12),W(-l/2,.12)]; [quad('fc_oak',[(*K[i],2.81),(*K[(i+1)%4],2.81),(*K[(i+1)%4],3.05),(*K[i],3.05)],[(0,0),(l/4,0),(l/4,.12),(0,.12)]) for i in range(4)]; quad('fc_oak',[(*q,3.05) for q in K],[(0,0),(l/4,0),(l/4,.12),(0,.12)]); p=W(l*.12,0); q=W(l*.02,0); tube('fc_bright',[(*p,3.0),(*q,3.34)],.05,5); p=W(-l*.3,0); tube('fc_oak',[(*p,3.04),(p[0]-.05*c,p[1]-.05*s_,3.3)],.05,6)
    plane(-.6,1.3,1.35,.25); plane(1.0,.9,.75,-.4); tube('fc_oak',[(2.0,1.0,2.87),(2.95,1.5,2.87)],.042,7); bx('fc_oak',2.85,3.12,1.28,1.82,2.81,3.09); bx('fc_deal',-.2,1.9,1.75,1.93,2.81,2.95)
    boards(lambda u,v,e:(u,.07+e,v),-3.2,3.2,3.55,6.2,5,.6); bx('fc_deal',-3.2,3.2,0,.068,3.55,6.2,skip='-y,+y')
    F=fr(.075)
    for x,z,l in((-2.85,5.55,2.2),(-2.8,4.75,1.9)): quad('fc_bright',[F(x+.42,z+.34,.02),F(x+.42,z-.12,.02),F(x+l,z+.16,.02),F(x+l,z+.34,.02)],[(0,0),(0,.1),(.5,.1),(.5,0)]); slab('fc_mah',F,x,x+.46,z-.14,z+.36,0.,.06)
    for i in range(7): x=-.35+.27*i; tube('fc_oak',[(x,.16,5.45),(x,.16,5.02)],.042,7); tube('fc_bright',[(x,.16,5.02),(x,.16,4.55)],[.03,.022],4)
    slab('fc_deal',F,-.55,1.5,4.98,5.06,0.,.16)
    for i in range(3): x=1.95+.42*i; tube('fc_oak',[(x,.16,4.2),(x,.16,5.35)],.036,6); bx('fc_iron',x-.22,x+.18,.09,.23,5.30,5.47)
    tube('fc_bright',[(-1.9,.18,4.35),(-1.5,.18,4.35),(-1.5,.18,4.05),(-1.1,.18,4.05),(-1.1,.18,4.35),(-.6,.18,4.35)],.026,6)
@piece('rack_timber',8.,1.5,5.4,src='guess: planks, scantlings and spare battens on iron brackets')
def _():
    R_=random.Random(4)
    for x in(-3.2,0.,3.2): bx('fc_iron',x-.06,x+.06,0,.1,0,5.3); [bx('fc_iron',x-.05,x+.05,.1,1.4,z-.09,z) for z in(.6,2.3,4.)]
    for z in(.6,2.3,4.):
        for j in range(3):
            y=.14
            while y<1.2: w=R_.choice((.24,.36,.5)); h=R_.choice((.1,.14,.2)); w=min(w,1.36-y); a=R_.uniform(-3.95,-3.3); b=R_.uniform(3.2,3.95); bx(R_.choice(('fc_deal','fc_deal','fc_pinet','fc_oak')),a,b,y,y+w-.03,z+j*.21,z+j*.21+h); y+=w
