"""Third class general room, C Deck aft under the poop, starboard side. Ship feet: x to starboard, y to the bow, z up from the deck.
Measured from the photograph of Olympic's room (Commons '3rd class lounge Olympic', negative 10) together with that of its twin, the smoke room (NMM G10783): both cameras solved from the floor tiles (9 in), 27 in frames and the pillars come out at true size. What each thing rests on: research/rooms/general3.md
The part between the twin marks also builds rooms/smoke3.py, mirrored and in oak."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *
KIND,SD='general',1; YA,YH,YF=-522.26,-494.31,-485.91
# --- twin ---
from mathutils.geometry import delaunay_2d_cdt
SRC=open('rooms/library2.py').read(); exec(SRC[SRC.index('# --- shared ---'):SRC.index('# --- end shared ---')]); S3=open('rooms/dining3.py').read()
exec(S3[S3.index('import geo as GEO,kit as KIT'):S3.index('poly=facing(poly)')]); poly=facing(poly); pi=math.pi; exec(S3[S3.index('def hand(F)'):S3.index('def plates(F')]); exec(S3[S3.index('RC_=lambda'):S3.index('def chair(q)')])
AT=json.load(open('tex/g3_atlas.json')); D3=json.load(open('tex/d3_atlas.json')); lin=lambda c:tuple((v/255)**2.2 for v in c); AV=AT['avg']; OAKR=KIND=='smoke'
EN=lambda **k:dict(k='enamel',**k); VA=lambda **k:dict(k='varnish',**k); WH=(.835,.805,.725); OK_,TK_=(.325,.167,.051),(.197,.078,.028)
mat('ceil',tex='d3_steel.jpg',nrm='d3_steel_n.png',rough=.42,ns=.4,lm=True,bakecol=lin(D3['avg']['steel']),web=EN()); mat('whit',WH,.36,web=EN(cut=1.6,spp=900)); mat('whf',WH,.36,web=EN(cut=9.,sharp=60))
if OAKR: mat('pan',tex='s2_oak.jpg',rough=.36,lm=True,bakecol=OK_,web=VA()); mat('frm',tex='s2_oak.jpg',rough=.32,bakecol=OK_,web=VA(cut=1.6,spp=900)); mat('frf',tex='s2_oak.jpg',rough=.32,bakecol=OK_,web=VA(cut=9.,sharp=60))
else: mat('pan',tex='d3_steel.jpg',nrm='g3_paint_n.png',rough=.34,ns=.6,lm=True,bakecol=lin(D3['avg']['steel']),web=EN()); mat('frm',WH,.34,web=EN(cut=1.6,spp=900)); mat('frf',WH,.34,web=EN(cut=9.,sharp=60))
TC='green' if OAKR else 'red'; mat('floor',tex=f'g3_tile_{TC}.jpg',nrm='g3_tile_n.png',rough=.40,ns=.45,lm=True,bakecol=lin(AV['tile_'+TC]),web=dict(k='paint'))
mat('teak',tex='tb_teak.jpg',nrm='tb_teak_n.png',rough=.33,ns=.35,bakecol=TK_,web=VA(cut=1.6,spp=900)); mat('tkf',tex='tb_teak.jpg',rough=.31,bakecol=TK_,web=VA(cut=9.,sharp=60)); mat('tkd',(.030,.014,.007),.5,web=VA(cut=9.)); mat('dkf',(.020,.013,.009),.28,web=VA(cut=9.)); mat('skt',(.012,.011,.010),.45,web=dict(k='paint',cut=3.))
mat('iron',(.020,.018,.016),.42,.45,web=dict(k='iron',cut=9.,sharp=50)); mat('brass',(.70,.50,.23),.27,1.,web=dict(k='metal',cut=9.,sharp=55)); mat('scr',(.36,.25,.12),.35,.8,web=dict(k='metal',cut=7.)); mat('bronze',(.14,.088,.045),.34,.85,web=dict(k='metal',cut=9.)); mat('obsc',tex='g3_obsc.jpg',nrm='g3_obsc_n.png',rough=.35,ns=.5,emit=1.5,bakecol=(.80,.84,.85)); mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9)); mat('bulb',(1,.86,.66),.25,tex='s_glass.jpg',emit=5.)
mat('prt',tex='g3_print.jpg',rough=.26,bakecol=(.32,.30,.24),web=dict(k='glaze',cut=9.)); mat('pap',tex='g3_print.jpg',rough=.8,two=True,bakecol=(.62,.57,.44),web=dict(k='paint',cut=9.)); mat('post',tex='d3_poster.jpg',rough=.28,bakecol=(.35,.33,.27),web=dict(k='glaze',cut=9.)); mat('ware',(.80,.79,.74),.13,web=dict(k='glaze',cut=9.,sharp=50)); mat('gls',(.27,.33,.32),.05,web=dict(k='glass'))
FL=lambda u,v,d:(u,v,d); onw=lambda n:math.degrees(math.atan2(-n[0],n[1])); X_=lambda u:SD*u; WV=lambda f=4.,g=2.,k=0.:(lambda a,b:(b/f+k,a/g+k*.37))   # grain upright
HC,BZ,GZ=8.40,7.72,7.40; U1,U2=(25.3,12.35) if SD>0 else (24.65,11.65); UI,UB,YB=4.60,6.75,YA+3.93; UH=15.0 if SD>0 else 16.05; DC,DW,DH=(11.96,2.62,6.90) if SD>0 else (13.25,2.40,6.90)   # under the deck above, under its beams, under the girders; the two girders; inner wall, side and front of the casing in the corner; side wall of the entrance; the door
W=lambda y:float(np.interp(y,[-523.5,-510,-500,-484],[34.85,36.85,38.1,39.5])); LEAN=.14; side=lambda y,z:W(y)+LEAN*z   # inside of the plating; it leans out as it rises: read off the edges of the windows in both photographs
RC0=[YA+1.95+4.5*k for k in range(8)]; HW=.95; OPEN=(2,5)   # window recesses, one to every second frame
# ---------------- floor and deck above
OK_,GR_,TK_=[lin(AV[k]) for k in('oak','gird','teak')]   # the woods as dark and glossy as they look in the photographs; by how much is a guess, a plate of 1911 sees yellow and brown darker than the eye does
if OAKR: mat('pan',tex='g3_oak.jpg',rough=.23,lm=True,bakecol=OK_,web=VA()); mat('frm',tex='g3_oak.jpg',rough=.20,bakecol=OK_,web=VA(cut=1.6,spp=900)); mat('frf',tex='g3_oak.jpg',rough=.20,bakecol=OK_,web=VA(cut=9.,sharp=60)); mat('grd',tex='g3_gird.jpg',rough=.14,bakecol=GR_,web=VA(cut=1.6,spp=900))
else: mat('grd',WH,.30,web=EN(cut=1.6,spp=900))
mat('teak',tex='g3_teak.jpg',nrm='tb_teak_n.png',rough=.13,ns=.18,bakecol=TK_,web=VA(cut=1.6,spp=900)); mat('tkf',tex='g3_teak.jpg',rough=.14,bakecol=TK_,web=VA(cut=9.,sharp=60))
TUV=lambda p:((p[0]+p[1]+(1.06066 if OAKR else 0.))/8.485281,(p[1]-p[0])/8.485281)   # tiles laid cornerwise. Which are light and which dark is read from the photograph of each room: in the smoke room they change places against the general room
O_=[UI,UH]; yy=np.linspace(YA,YF,13); fl=[(UI,YA)]+[(W(y)+.05,y) for y in yy]+[(UH,YF),(UH,YH),(UI,YH)]; ce=[(UI,YA)]+[(side(y,HC)+.02,y) for y in yy]+[(UH,YF),(UH,YH),(UI,YH)]
FR[0]=np.array((0,0,1.)); GEO.add('floor',[(X_(a),b,0.) for a,b in fl],[tuple(range(len(fl)))],[[TUV((X_(a),b)) for a,b in fl]]); FR[0]=np.array((0,0,-1.)); GEO.add('ceil',[(X_(a),b,HC) for a,b in ce],[tuple(range(len(ce)))],[[(X_(a)/4,b/4) for a,b in ce]]); FR[0]=None
# ---------------- walls: panels between narrow strips with a bead on each edge, a rail at 3.3 to 3.7 ft, a frieze under the beams
QB=[(0,-.026),(.030,-.026),(.044,0),(.030,.026),(0,.026)]
def strip(F,s,z0,z1,w=None):
    w=w or (.36 if OAKR else .46); o,U,V,N,h=hand(F); rect('frm',F,s-w/2+.03,s+w/2-.03,z0,z1,.026,turn=True); [FR.__setitem__(0,V*t) or quad('frm',[F(s-w/2,z,0),F(s+w/2,z,0),F(s+w/2,z,.03),F(s-w/2,z,.03)],[(0,0)]*4) for z,t in((z0,-1.),(z1,1.))]; FR[0]=None
    for e in((-w/2+.03,w/2-.03) if OAKR else (-w/2+.03,0.,w/2-.03)): bar('frf',F(s+e,z0,0),F(s+e,z1,0),N,QB)
def pan(F,a,b,st,holes=(),z1=HC,low=True,poly_=None):
    """st: middles of the strips. holes: (u0,u1,top)"""
    o,U,V,N,h=hand(F); E=[a]+sorted(st)+[b]
    for i,(p,q) in enumerate(zip(E,E[1:])):
        for c,d in free(p,q,[(max(p,g),min(q,e)) for g,e,t in holes if g<q and e>p]):
            k=(i*.37)%1; quad('pan',[F(c,0,0),F(d,0,0),F(d,z1,0),F(c,z1,0)],[(k,c/2),(k,d/2),(k+z1/4,d/2),(k+z1/4,c/2)])
        for g,e,t in holes:
            c,d=max(p,g),min(q,e)
            if d-c>.02: quad('pan',[F(c,t,0),F(d,t,0),F(d,z1,0),F(c,z1,0)],[(t/4,c/2),(t/4,d/2),(z1/4,d/2),(z1/4,c/2)])
    H=[(g-.30,e+.30) for g,e,t in holes]
    for s in st:
        if all(not g-.1<s<e+.1 for g,e in H): strip(F,s,3.70,7.25)
    for c,d in free(a,b,H):
        slab('frm',F,c,d,3.30,3.62,0,.050); run('frm',F,c,d,[(.050,3.60),(.075,3.62),(.090,3.655),(.075,3.69),(.030,3.70),(0,3.72)])
        if low: slab('skt',F,c,d,0,.42,0,.055)
    for c,d in free(a,b,[(g,e) for (g,e),(_,_,t) in zip(H,holes) if t>7.2]): slab('frm',F,c,d,7.25,BZ-.02,0,.050); run('frm',F,c,d,[(.05,BZ-.02),(.13,BZ-.03),(.15,BZ-.07),(.10,BZ-.13),(.065,BZ-.21),(.05,BZ-.23)]); run('frm',F,c,d,[(.05,7.29),(.075,7.275),(.06,7.25),(0,7.235)])
FA=(lambda u,v,d:(X_(u),YA+d,v)); FI=(lambda u,v,d:(X_(UI+d),u,v)); FBS=(lambda u,v,d:(X_(UB+d),u,v)); FBF=(lambda u,v,d:(X_(u),YB+d,v)); FHA=(lambda u,v,d:(X_(u),YH-d,v)); FHS=(lambda u,v,d:(X_(UH+d),u,v)); FFW=(lambda u,v,d:(X_(u),YF-d,v))
AS=[34.68,32.52,30.30,29.34,27.07,24.58,21.63,18.75,17.75,14.95,11.89,9.04] if OAKR else [33.57,32.3,30.2,28.9,26.74,25.66,23.99,21.5,20.2,17.94,16.7,14.3,12.9,11.5,8.12]; ADO=[] if OAKR else [(8.72,10.92,6.72)]
e=W(YA)-.02; pan(FA,UB,e,AS,holes=ADO); FR[0]=np.array((0,1.,0)); GEO.add('pan',[FA(e,0,0),FA(e+LEAN*HC,HC,0),FA(e,HC,0)],[(0,1,2)],[[(0,e/2),(HC/4,e/2+.6),(HC/4,e/2)]]); FR[0]=None
IS_=[5.14,7.04,8.0,9.92,11.8,13.62,14.6,16.5,18.4,20.3,21.3,23.2,25.1,26.9] if OAKR else [5.4,9.47,10.6,13.1,14.2,16.7,17.8,20.3,21.4,23.9,25.0,27.0]
pan(FI,YB,YH,[YA+v for v in IS_]); pan(FBS,YA,YB,[YA+v for v in(.31,1.1,2.7,3.68)]); pan(FBF,UI,UB,[4.86,6.52]); bar('frf',FBS(YB,0,0),FBS(YB,BZ,0),hand(FBS)[3],[(.03,-.05),(.05,0),(.03,.05),(-.05,.05),(-.05,-.05)])
R_=.55; pan(FHA,UI,UH-R_,[5.4,8.1,9.2,11.3 if OAKR else 13.9],holes=[(DC-DW/2,DC+DW/2,DH)]); pan(FHS,YH+R_,YF,[YH+1.5,YH+4.2,YH+5.3,YF-.4]); FW=[16.4,19.2,20.3,23.1,25.0,27.9,29.0,31.8,34.3,35.4]; ef=W(YF)-.02; pan(FFW,UH,ef,FW); FR[0]=np.array((0,-1.,0)); GEO.add('pan',[FFW(ef,0,0),FFW(ef+LEAN*HC,HC,0),FFW(ef,HC,0)],[(0,1,2)],[[(0,ef/2),(HC/4,ef/2+.6),(HC/4,ef/2)]]); FR[0]=None
def outward():   # the rounded corner is a single sheet: every face of it has to look into the room, or the page draws nothing there
    try:
        cx,cy,n,m=X_(UH-R_),YH+R_,0,0
        for k,a in ACC.items():
            if str(k[0]).startswith('i_') or not len(a['f']): continue
            V=a[next(q for q,v in a.items() if q not in('f','uv') and isinstance(v,(list,np.ndarray)) and len(v) and hasattr(v[0],'__len__') and len(v[0])==3)]
            for i,f in enumerate(a['f']):
                P=np.asarray([V[j] for j in f],float); d=P.mean(0)-(cx,cy,0); d[2]=0; q=math.hypot(d[0],d[1])
                if not(.40<q<.85 and d[0]*SD>-.03 and d[1]<.03): continue
                N=sum(np.cross(P[j]-P[0],P[j+1]-P[0]) for j in range(1,len(P)-1))
                m+=abs(N@d)>.5*np.linalg.norm(N)*q
                if N@d<-.5*np.linalg.norm(N)*q: a['f'][i]=tuple(f)[::-1]; a['uv'][i]=a['uv'][i][::-1]; n+=1
        print('TRIS rounded corner:',m,'faces,',n,'had to be turned')
    except Exception as e: print('OUTWARD failed',repr(e))
CN=[(UH-R_+R_*math.sin(t),YH+R_-R_*math.cos(t),math.sin(t),-math.cos(t)) for t in np.linspace(0,pi/2,7)]   # the rounded corner of the entrance: on the plan
for m,z0,z1,d in(('pan',0,HC,0.),('frm',3.30,3.70,.05),('frm',7.25,BZ-.02,.05),('skt',0,.42,.055)): KEEP.add(CID[0]); grid(m,[[(X_(a+c*d),b+e_*d,z) for z in(z0,z1)] for a,b,c,e_ in CN],[[(z/4,i*.07) for z in(z0,z1)] for i in range(7)],flip=SD<0)
# the doorway to the entrance
F=FHA; a,b=DC-DW/2,DC+DW/2; ring('frm',F,[(a,-.02),(b,-.02),(b,DH),(a,DH)],[(-.32,0),(-.32,.05),(-.29,.075),(-.05,.075),(0,.05),(0,-.04)]); jamb('frm',F,a,b,0,DH,-.04,-.40); FR[0]=np.array((0,0,1.)); sl=[F(a,0,0),F(b,0,0),F(b,0,-.40),F(a,0,-.40)]; quad('floor',sl,[TUV(p) for p in sl]); FR[0]=None; slab('brass',lambda u,v,d:(X_(u),YH+.40-v,.004+d),a+.02,b-.02,.30,.40,0,.012)
portal((lambda u,v,d:F(u if SD>0 else -u,v,d-.40)) if SD>0 else (lambda u,v,d:(u,YH-(d-.40),v)),*((a,b) if SD>0 else (-b,-a)),DH,'stair3')
if not OAKR:   # a door in the after wall, dark frame and white leaf: measured in the photograph, where it leads is not known
    a,b,t=ADO[0]; ring('dkf',FA,[(a,-.02),(b,-.02),(b,t),(a,t)],[(-.13,0),(-.13,.055),(-.10,.075),(.0,.075),(.05,.04),(.05,-.12)]); LF=lambda u,v,d:FA(u,v,d-.10); rect('frm',LF,a,b,0,t,0.,turn=True); [strip(LF,s,3.62,6.30,.34) for s in(a+.42,b-.42)]; [slab('frm',LF,a+.05,b-.05,p,q,0,.03) for p,q in((0,.75),(2.95,3.55),(6.35,t-.04))]; tube('brass',[LF(b-.24,3.2,x) for x in(.03,.06,.075,.10,.15,.185,.195)],[.035,.025,.045,.075,.08,.05,.0],12,cap=False)
else:   # upright slats at the foot of the casing, as in the photograph
    rect('tkd',FBS,YA+.35,YB-.25,2.35,3.24,.014); ring('frf',FBS,R(YA+.32,YB-.22,2.32,3.26),[(0,.0),(0,.06),(.05,.06),(.06,.03)]); [slab('frf',FBS,y-.045,y+.045,2.38,3.20,.016,.05) for y in np.arange(YA+.50,YB-.30,.262)]
# ---------------- the ship's side: every second pair of frames cased, a cove up to the beams, sidelights between them behind obscured glass
UX,ZQ=1.15,6.15
def prof(y): u0=side(y,ZQ)-.5; return [(side(y,z)-.5,z) for z in(0,1.6,3.3,4.8,ZQ)]+[(u0-UX+UX*math.cos(t),ZQ+(BZ-ZQ)*math.sin(t)) for t in np.linspace(0,pi/2,9)[1:]]
def casing(y0,y1,ends=(1,1)):
    P=[prof(y) for y in(y0,y1)]; L=np.r_[0,np.cumsum([math.dist(a,b) for a,b in zip(P[0],P[0][1:])])]; FR[0]=np.array((-SD,0,0.)); k=(y0*.31)%1; grid('pan',[[(X_(u),y,z) for u,z in p] for p,y in zip(P,(y0,y1))],[[(l/4+k,y/2) for l in L] for y in(y0,y1)]); FR[0]=None
    for p,y,s,on in zip(P,(y0,y1),(-1,1),ends):
        if not on: continue
        poly('pan',WY(y,s),[(X_(u),z) for u,z in p]+[(X_(side(y,BZ)),BZ),(X_(W(y)),0)],0.,uvf=WV()); loft('frf',[(X_(u),y,z) for u,z in p],(-SD,0,0),OV(.032,.045,6),caps=False)
    ins=.22
    if y1-y0>1.6:   # a sunk field with a bead on the face of the casing
        for y in(y0+ins,y1-ins): loft('frf',[(X_(u-.004),y,z) for u,z in prof(y)[3:]],(-SD,0,0),OV(.022,.03,5),caps=False)
def FS(yc,off=.10): return lambda u,v,d:(X_(side(u,v)-off-d),u,v)
def recess(k,yc):
    F=FS(yc); a,b=yc-HW,yc+HW; q=.12; FR[0]=np.array((-SD,0,0.)); quad('pan',[F(a,0,0),F(b,0,0),F(b,5.47,0),F(a,5.47,0)],[(0,a/2),(0,b/2),(5.47/4,b/2),(5.47/4,a/2)]); FR[0]=None; ring('frf',F,R(a+.10,b-.10,3.75,5.30),[(0,0),(.012,.035),(.045,.04),(.07,.008)])
    slab('frm',F,a,b,5.45,5.60,0,.16); run('frm',F,a,b,[(.16,5.44),(.20,5.47),(.215,5.52),(.20,5.57),(.16,5.60),(0,5.61)]); [slab('frm',F,*r,0,.055) for r in((a,a+q,5.60,BZ),(b-q,b,5.60,BZ),(a+q,b-q,5.60,5.60+q),(a+q,b-q,BZ-q,BZ))]
    if k in OPEN:   # this sash has been let down
        ub=side(yc,6.62)-.03; G=lambda u,v,d:(X_(ub-d),u,v); A=[a-.1,yc-.70,yc+.70,b+.1]; B=[5.45,ZP-.70,ZP+.70,BZ+.1]; FR[0]=np.array((-SD,0,0.)); [quad('whit',[G(A[i],B[j],0),G(A[i+1],B[j],0),G(A[i+1],B[j+1],0),G(A[i],B[j+1],0)],[(A[i]/4,B[j]/4),(A[i+1]/4,B[j]/4),(A[i+1]/4,B[j+1]/4),(A[i]/4,B[j+1]/4)]) for j in range(3) for i in range(3) if (i,j)!=(1,1)]; FR[0]=None; INST['port'].append((X_(ub),yc,0,90*SD)); [quad('whit',[(X_(side(y,z_)-.12),y,z_) if e_==0 else (X_(ub),y,z_) for e_,z_ in((0,5.6),(1,5.6),(1,BZ),(0,BZ))],[(0,0),(.1,0),(.1,.5),(0,.5)]) for y in(a+q,b-q)]
        lamp(X_(ub-.02),yc,ZP,300,(.93,.97,1.),.95,'AREA',h=.95,to=(X_(ub-9),yc,5.4))
    else:
        quad('obsc',[F(a+q,5.60+q,.015),F(b-q,5.60+q,.015),F(b-q,BZ-q,.015),F(a+q,BZ-q,.015)],[(0,0),(1,0),(1,1),(0,1)]); c=F(yc,6.66,.09); lamp(*c,330,(.95,.98,1.),1.5,'AREA',h=1.7,to=(X_(side(yc,6.)-9),yc,5.4))
    y0,y1=a,b; FR[0]=np.array((0,0,-1.)); quad('frm',[(X_(prof(y0)[-1][0]),y0,BZ-.004),(X_(prof(y1)[-1][0]),y1,BZ-.004),(X_(side(y1,BZ)),y1,BZ-.004),(X_(side(y0,BZ)),y0,BZ-.004)],[(0,0),(.5,0),(.5,.5),(0,.5)]); FR[0]=None
ZP=6.62; INST['port']=[]; exec(S3[S3.index('def port(q):'):S3.index('[port(q) for q in(1,0)]')].replace('F=GL','F=lambda u,v,d:(u,d,v)')); [port(q) for q in(1,0)]; GRP[0]='main'
E_=[YA]+[v for c in RC0 for v in(c-HW,c+HW)]+[YF]; [casing(a,b,(i>0,i<len(RC0))) for i,(a,b) in enumerate(zip(E_[::2],E_[1::2]))]; [recess(k,y) for k,y in enumerate(RC0)]
for a,b in zip(yy,yy[1:]):   # bead along the ceiling and the board that closes the ends of the bays
    ua,ub=prof(a)[-1][0],prof(b)[-1][0]; bar('frf',(X_(ua-.01),a,BZ-.02),(X_(ub-.01),b,BZ-.02),(0,0,1.),OV(.06,.07,8)); FR[0]=np.array((-SD,0,0.)); quad('whit',[(X_(ua),a,BZ-.01),(X_(ub),b,BZ-.01),(X_(ub),b,HC),(X_(ua),a,HC)],[(a/4,0),(b/4,0),(b/4,.2),(a/4,.2)]); FR[0]=None
# ---------------- overhead: a beam at every frame of 27 in, two girders, pillars of 3 in
BY=.80; YBM=[YA+BY+2.25*k for k in range(16) if YA+BY+2.25*k<YF-.3]; PL1=[YA+5.12+6.75*k for k in range(5)]; PL2=[YA+5.12+6.75*k for k in range(3)]
for y in YBM:
    if abs(y-YH)<.12: continue
    a,b=(UI if y<YH else UH),prof(y)[-1][0]+.02; L=[a]+[v for v in(9.,16.6,20.8,29.2) if a+1<v<b-1]+[b]
    for p,q in zip(L,L[1:]): bar('whit',(min(X_(p),X_(q)),y,0),(max(X_(p),X_(q)),y,0),(0,1.,0),[(0,HC+.02),(0,BZ),(.29,BZ),(.29,BZ+.035),(.05,BZ+.052),(.045,HC-.040),(.27,HC-.026),(.27,HC+.02)]); 
    riv(lambda u,v,d:(X_(u),v,HC-.028-d),[(u,y+.165) for u in np.arange(a+.3,b-.1,.40)],.056)   # the flange against the deck looks forward, as the lower one does: photographs
    riv(lambda u,v,d:(X_(u),v,BZ-d),[(g+e,y+.17) for g in(U1,U2) for e in(-.86,.86,1.12,-1.12) if a<g+e<b],.050)
GP=[(HC+.01,.43),(BZ-.03,.43),(BZ-.03,.60),(BZ-.07,.635),(BZ-.12,.625),(BZ-.155,.58),(BZ-.16,.52),(BZ-.24,.505),(GZ+.05,.50),(GZ+.03,.46),(GZ+.02,.40),(GZ,.38)]; GP=GP+[(a,-b) for a,b in GP[::-1]]
for u,y1 in((U1,YF),(U2,YH)):
    L=np.linspace(YA,y1,8 if u==U1 else 6); [(bar('grd',(X_(u),p,0),(X_(u),q,0),(0,0,1.),[(BZ-.03,.05)]+GP[2:-2]+[(BZ-.03,-.05)]),bar('whit',(X_(u),p,0),(X_(u),q,0),(0,0,1.),[(HC+.01,.43),(BZ-.031,.43),(BZ-.031,-.43),(HC+.01,-.43)])) for p,q in zip(L,L[1:])]
    C=[(0,GZ),(.50,GZ),(.46,GZ-.12),(.34,GZ-.22),(.26,GZ-.42),(.24,GZ-.66),(.15,GZ-.84),(0,GZ-.92)]; [slabp('frf',lambda p,q,e,u=u,Y=Y,s=s:(X_(u)+e,Y+s*p,q),C[::-1],-.17,.17,.03,k=2) for Y,s in((YA+.05,1),(y1-.05,-1))]   # carved brackets
    pm,px='dkf' if OAKR else 'whf',X_(u)+(.16 if u==U1 else 0.)   # the pipe for the lamp wires hangs a little below the girder on clips; white in the general room, not to be seen in the other
    for y in np.arange(YA+.8,y1-.3,2.25): tube(pm,[(px,y,GZ-.12),(px,min(y+2.25,y1-.2),GZ-.12)],.030,6,cap=False); box(pm,px-.018,px+.018,y+1.1,y+1.16,GZ-.12,GZ); box(pm,px-.05,px+.05,y+1.08,y+1.18,GZ-.158,GZ-.085)
    Yb=[v for v in YBM if v<y1-.4]   # a cornice along the top of the casing, from beam to beam
    for s in(1,-1):
        for p,q in zip([YA+.02]+[v+.055 for v in Yb],[v-.01 for v in Yb]+[y1-.02]): run('whit',lambda y_,v,d,u=u,s=s:(X_(u+s*(.43+d)),y_,v),p,q,[(.17,HC-.004),(.17,HC-.05),(.12,HC-.08),(.10,HC-.15),(.04,HC-.19),(.03,HC-.25),(0,HC-.26)])
for a,b in zip(YBM,YBM[1:]):   # the joints of the deck plates between the beams
    if b>YH-.2: continue
    for u in(29.5,8.6): box('whf',*sorted((X_(u-.035),X_(u+.035))),a+.28,b-.02,HC-.024,HC); riv(lambda p,q,d:(X_(p),q,HC-d),[(u+.13,a+.48+.42*i) for i in range(4)],.052)
k_,bx=(6,(26.0,28.95,7.93,8.17)) if SD>0 else (7,(26.04,28.54,7.76,7.98)); box('whf',*sorted((X_(bx[0]),X_(bx[1]))),YBM[k_]+.05,YBM[k_]+.19,*bx[2:])   # a long box on one of the beams, and a small dark fitting on another: in both photographs, use not known
box('dkf',*sorted((X_(34.42 if SD>0 else 33.46),X_(34.58 if SD>0 else 33.62))),YBM[8]+.05,YBM[8]+.16,HC-.24,HC-.03)
mat('pil',(.29,.235,.160) if OAKR else WH,.15 if OAKR else .30,0,web=EN(cut=3.))
def pillar(q): GRP[0]='i_pil'+('' if q else '~'); lathe('pil',[(.21,0),(.21,.03),(.19,.05),(.14,.07),(.126,.12),(.125,7.12),(.15,7.14),(.15,7.18),(.13,7.20),(.13,7.25),(.17,7.29),(.20,7.33),(.20,7.41)] if q else [(.2,0),(.125,.1),(.125,7.2),(.19,7.40)],(0,0,0),16 if q else 6)
[pillar(q) for q in(1,0)]; GRP[0]='main'
# the two settees: first end, bays, bay. Where a pillar comes down on a settee both photographs show it end on the flat top, with no collar; nothing white between the slats, and bare tiles under the seat where its foot would be
ST1=(-517.5,5,4.14) if SD>0 else (-518.55,5,4.28); ST2=(-517.5 if SD>0 else -517.95,3,4.7); ONS=lambda y,s:s[0]<y<s[0]+s[1]*s[2]
def pillars(q): GRP[0]='i_pis'+('' if q else '~'); lathe('pil',[(.142,3.298),(.142,3.314),(.127,3.33),(.125,7.12),(.15,7.14),(.15,7.18),(.13,7.20),(.13,7.25),(.17,7.29),(.20,7.33),(.20,7.41)] if q else [(.127,3.298),(.125,7.2),(.19,7.40)],(0,0,0),16 if q else 6)
[pillars(q) for q in(1,0)]; GRP[0]='main'; INST['pil']=[(X_(u),y,0,0) for u,L,s in((U1,PL1,ST1),(U2,PL2,ST2)) for y in L if not ONS(y,s)]; INST['pis']=[(X_(u),y,0,0) for u,L,s in((U1,PL1,ST1),(U2,PL2,ST2)) for y in L if ONS(y,s)]
def lampg(q):
    GRP[0]='i_lamp'+('' if q else '~'); n=18 if q else 6
    if q: box('whf',-.07,.07,-.02,.05,-.02,.10); tube('whf',[(0,-.02,.04),(0,-.09,.04),(0,-.12,.0),(0,-.12,-.03)],.020,6); lathe('brass',[(0,-.02),(.050,-.03),(.062,-.06),(.062,-.13),(.050,-.14)],(0,-.12,0),14)
    lathe('bulb',[(.045,-.13),(.060,-.17),(.095,-.24),(.105,-.30),(.090,-.355),(.055,-.39),(0,-.40)] if q else [(.05,-.13),(.105,-.29),(0,-.40)],(0,-.12,0),n)
def lampd(q):   # under the deck between two beams: a dark holder and a round bulb with its tip downwards, as in all three photographs. The shape above is still read by rooms/open3.py
    GRP[0]='i_lamp'+('' if q else '~'); n=18 if q else 6
    lathe('dkf',[(.0,0),(.10,0),(.10,-.035),(.066,-.05),(.060,-.15),(.074,-.165),(.074,-.215),(.050,-.235)] if q else [(.1,0),(.07,-.05),(.06,-.23)],(0,0,0),n)
    lathe('bulb',[(.050,-.225),(.066,-.255),(.110,-.32),(.131,-.40),(.122,-.475),(.080,-.545),(.028,-.578),(.012,-.60),(0,-.605)] if q else [(.05,-.225),(.131,-.40),(0,-.60)],(0,0,0),n)
# up to here for open3.py: [lampg(q) for q
[lampd(q) for q in(1,0)]; GRP[0]='main'; LM=[(34.6,8),(33.6,2),(34.1,5),(35.0,11),(35.4,14),(21.6,1),(21.6,5),(21.6,9),(21.6,13),(8.4,2),(8.4,6),(8.8,10)]; INST['lamp']=[(X_(u),YBM[i]+1.40,HC,0) for u,i in LM]; [lamp(X_(u),YBM[i]+1.40,HC-.80,320,(1,.86,.70),.12) for u,i in LM]   # (34.6,8) is in the photograph of the general room, (21.6,9) in that of the smoke room; the others are guesses
[tube('whf',[(X_(u),YBM[i]+1.40,HC-.03),(X_(g+(.45 if u>g else -.45)),YBM[i]+1.40,HC-.03)],.026,6,cap=False) for u,i in LM for g in[min((U1,U2),key=lambda g:abs(g-u))] if YBM[i]+1.4<YH-.2]
# ---------------- the door to the entrance: it opens outwards, its hinges on the outer jamb (photograph of the entrance)
def leaf(q):
    GRP[0]='i_dg'+('' if q else '~'); w,h,t=DW-.05,DH-.05,.07; m='frm'
    md=w/2; PL=[(.34,w-.34,.72,2.95),(.34,w-.34,3.55,h-.42)] if not OAKR else [(.34,md-.16,.72,h-.42),(md+.16,w-.34,.72,h-.42)]
    for r in((0,.34,0,h),(w-.34,w,0,h),(.34,w-.34,h-.42,h),((.34,w-.34,2.95,3.55) if not OAKR else (md-.16,md+.16,.72,h-.42)),(.34,w-.34,0,.72)): box(m,r[0],r[1],-t,t,r[2],r[3])
    for F in(WY(t,1),WY(-t,-1)):
        for a_,b_,z0,z1 in PL: ring('frf',F,R(a_,b_,z0,z1),[(0,0),(.02,.03),(.05,.034),(.085,-.03)]); rect(m,F,a_+.08,b_-.08,z0+.08,z1-.08,-.032,turn=True)
        s=1 if F(0,0,1)[1]>F(0,0,0)[1] else -1; c=F(w-.17,3.25,0); kn='ware' if OAKR else 'iron'; slab('iron',F,w-.33,w-.02,3.05,3.46,0,.05) if not OAKR else slab('brass',F,w-.25,w-.09,3.05,3.45,0,.02); tube(kn,[(c[0],c[1]+s*x,c[2]) for x in(.05,.08,.095,.12,.17,.205,.215)],[.035,.025,.045,.078,.085,.05,.0],12,cap=False)
[leaf(q) for q in(1,0)]; GRP[0]='main'; swing('dg',X_(DC+DW/2-.025),YH+.22,.02,180 if SD>0 else 0,DW-.05,-1 if SD>0 else 1); DOORS[-1]['stay']=1   # both stand open into the entrance in the photograph of it
# ---------------- slatted teak settees and benches. The curve of the back, the arms and the vase shaped supports are in both photographs
def BC():
    P=np.array(crom([(.19,3.17),(.27,2.76),(.43,2.27),(.62,1.80),(.82,1.545),(1.10,1.455),(1.45,1.46),(1.74,1.535)],6)); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=int(s[-1]/.137); o=[]
    for v in np.linspace(.085,s[-1]-.05,n): p=np.array([np.interp(v,s,P[:,i]) for i in(0,1)]); q=np.array([np.interp(v+.02,s,P[:,i])-np.interp(v-.02,s,P[:,i]) for i in(0,1)]); q/=np.linalg.norm(q); o.append((*p,q[1]*-1 if False else -q[1],q[0]))
    return P,o
BP,BS_=BC(); SLT=[(-.030,-.056),(.016,-.056),(.030,-.042),(.030,.042),(.016,.056),(-.030,.056)]; TA=BP[::3]
ARM=crom([(.30,2.74),(.42,2.47),(.68,2.27),(1.02,2.20),(1.36,2.215),(1.62,2.25),(1.78,2.225)],3)
# the settee drawn again on 25 December. Outline of its end and shape of the arm: traced on the photograph of the smoke room, laid flat on that end. Slats every .115 ft along the curve: counted in both photographs
EO=crom([(.05,3.26),(.13,3.17),(.19,3.05),(.25,2.9),(.31,2.72),(.355,2.55),(.385,2.38),(.41,2.22),(.435,2.08),(.465,1.93),(.505,1.80),(.57,1.68),(.66,1.585),(.78,1.525),(.92,1.497),(1.06,1.495),(1.22,1.52),(1.38,1.56),(1.52,1.605),(1.64,1.635),(1.74,1.63),(1.83,1.575),(1.875,1.50),(1.88,1.43),(1.84,1.365),(1.79,1.30),(1.765,1.22)],2)
def on_curve(off,V_):   # points off ft inside the outline, with the direction towards the sitter
    q=np.array(EO); t=np.gradient(q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; l=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; o=[]
    for v in(V_ if V_ is not None else l[1:]): p=[np.interp(v,l,q[:,i]) for i in(0,1)]; d=np.array([np.interp(v,l,t[:,i]) for i in(0,1)]); d/=np.linalg.norm(d); o.append((p[0]+d[1]*off,p[1]-d[0]*off,-d[1],d[0]))
    return o
BQ=[p for p in on_curve(.052,np.arange(.10,3.,.1153)) if p[0]<1.615 and p[1]>1.40]; SLQ=[(-.024,-.042),(.010,-.042),(.026,-.024),(.026,.024),(.010,.042),(-.024,.042)]
RQ=[(0,3.2),(0,1.25),(1.62,1.25),(1.64,1.44)]+[(d,z) for d,z,_,_ in on_curve(.080,None)[::-1] if .02<d<1.60 and 1.36<z<3.2][::2]+[(.02,3.2)]
EQ=[(0,3.285),(0,1.17),(.9,1.17),(1.3,1.20),(1.62,1.235)]+[tuple(p) for p in EO[::-1]]+[(.02,3.285)]
AQ=[tuple(p) for p in crom([(.27,2.74),(.40,2.61),(.50,2.475),(.65,2.37),(.80,2.325),(1.0,2.312),(1.2,2.325),(1.4,2.355),(1.55,2.375),(1.66,2.373),(1.77,2.34),(1.83,2.27),(1.80,2.20),(1.73,2.165),(1.65,2.17),(1.55,2.195),(1.45,2.205),(1.25,2.18),(1.05,2.165),(.85,2.17),(.65,2.19),(.50,2.24),(.42,2.30),(.33,2.38)],2)][::-1]
VASE=[(.100,1.56),(.100,1.60),(.072,1.62),(.088,1.65),(.086,1.675),(.060,1.695),(.078,1.72),(.0975,1.79),(.097,1.84),(.080,1.95),(.062,2.05),(.050,2.11),(.066,2.135),(.066,2.16),(.05,2.185)]; VASE=[(r*1.10,z) for r,z in VASE]
LEGP=[(.052,0),(.058,.03),(.050,.13),(.060,.22),(.088,.26),(.100,.30),(.085,.345),(.062,.38),(.090,.59),(.106,.72),(.104,.76),(.082,.785),(.100,.81),(.100,.85),(.066,.88),(.066,1.22)]; LEGP=[(r*1.17,z) for r,z in LEGP]
def seat(F,a,b,ribs,arms,cap=.24,endb=(1,1),dbl=False):
    """one side of a settee, or a bench on a wall: u along it, d out of its back"""
    o,U,V,N,h=hand(F); n=max(1,round((b-a)/6)); J=np.linspace(a,b,n+1)
    for i,(d,z,nd,nz) in enumerate(BQ):
        for p,q in zip(J,J[1:]): bar('teak',F(p,z,d),F(q,z,d),N*nd+V*nz,SLQ,rep=4.)
    bar('teak',F(a,1.49,1.758),F(b,1.49,1.758),N,OV(.118,.118,12),caps=True); rect('tkd',F,a,b,1.10,3.2,.012); FR[0]=V; quad('tkd',[F(a,1.34,.012),F(b,1.34,.012),F(b,1.34,1.72),F(a,1.34,1.72)],[(0,0)]*4); FR[0]=-V; quad('tkd',[F(a,1.32,.012),F(b,1.32,.012),F(b,1.32,1.72),F(a,1.32,1.72)],[(0,0)]*4); FR[0]=None; slab('teak',F,a,b,1.20,1.325,1.22,1.38)
    if not dbl: slab('teak',F,a,b,3.235,3.30,0,cap); run('teak',F,a,b,[(cap,3.235),(cap+.03,3.25),(cap+.035,3.27),(cap+.02,3.295),(cap,3.30)])
    for r in ribs:
        if a+.2<r<b-.2:
            for i,(d,z,nd,nz) in enumerate(BQ): KNOWN.add(CID[0]); raw('scr',[F(r+.018*math.cos(t),z+nz*.0285+math.sin(t)*.018*nd,d+nd*.0285-math.sin(t)*.018*nz) for t in np.arange(6)*pi/3],[(0,1,2,3,4,5) if h>0 else (5,4,3,2,1,0)],[[(0,0)]*6])
    G=lambda s:(lambda p,q,e:F(s+e,q,p))
    for r in ribs:
        if a+.3<r<b-.3: slabp('teak',G(r),RQ,-.045,.045,.01,k=1,uvf=WV())
    for r,on in((a+.06,endb[0]),(b-.06,endb[1])):
        if on: slabp('teak',G(r),EQ,-.06,.06,.018,k=1,uvf=WV())
    for r in arms: slabp('tkf',G(r),AQ,-.09,.09,.016,k=1,uvf=WV()); [ball('tkf',F(r+s*.076,2.262,1.735),(.032,.032,.032),n=4,m=8) for s in(-1,1)]; lathe('tkf',VASE,F(r,0,1.575),10)
    E2=[a+.40,b-.36]; [lathe('tkf',LEGP,F(r,0,1.32),10) for r in E2+[r-.40 for r in arms if all(abs(r-.40-q)>.6 for q in E2) and r-.40>a+.3]]   # the legs stand back from the edge, .4 ft further aft than the arms: both photographs
def settee(u,y0,n,p=4.4):   # the arms at the two ends stand on the solid end panels
    y1=y0+p*n; rb=[y0+p*i for i in range(n+1)]; mid=[y0+p/2+p*i for i in range(n)]
    for s in(1,-1): seat(lambda p,q,d,s=s:(X_(u)+s*d,p,q),y0,y1,rb+mid,[y0+.10]+rb[1:-1]+[y1-.10],dbl=True)
    box('teak',X_(u)-.20,X_(u)+.20,y0+.115,y1-.115,3.235,3.30); [bar('teak',(X_(u)+s*.20,y0+.115,3.2675),(X_(u)+s*.20,y1-.115,3.2675),(1.,0,0),OV(.032,.032,8)) for s in(-1,1)]
settee(U1,*ST1); settee(U2,*ST2)
def wb(F,a,b): n=max(1,round((b-a)/4.4)); r=[a+(b-a)*i/n for i in range(1,n)]; m=[a+(b-a)*(i+.5)/n for i in range(n)]; seat(F,a,b,r+m,r)
SB_=lambda u:side(u,3.0)-.52; YS=[YA+2.0,YA+11.1,YA+20.1,YA+29.1,YF-2.0]
if OAKR: wb(FA,UB+.05,SB_(YA)-1.95)
else: wb(FA,11.05,18.7); wb(FA,23.45,SB_(YA)-1.95)
for a,b in zip(YS,YS[1:]):   # along the side, in straight lengths
    ua,ub=SB_(a),SB_(b); t=np.array((ub-ua,b-a)); l=np.hypot(*t); t/=l; wb(lambda p,q,d,ua=ua,a=a,t=t:(X_(ua+t[0]*p-t[1]*d),a+t[1]*p+t[0]*d,q),.0,l)
wb(FI,YB+.05,YH-1.0); wb(FFW,UH+2.1,SB_(YF)-1.95)
# ---------------- tables and chairs
TH,TX,TY_=2.44,2.30,2.90
def table(q):
    GRP[0]='i_tab'+('' if q else '~'); a,b=TX/2,TY_/2; C=[(-a+.12,-b),(a-.12,-b),(a,-b+.12),(a,b-.12),(a-.12,b),(-a+.12,b),(-a,b-.12),(-a,-b+.12)]
    if q: slabp('teak',FL,C,TH-.11,TH-.02,.03,k=2,uvf=lambda u,v:(v/4,u/2)); ring('teak',FL,C,[(0,TH-.05),(0,TH+.018),(.02,TH+.03),(.055,TH+.03),(.075,TH+.005),(.08,TH-.021)])
    else: box('teak',-a,a,-b,b,TH-.11,TH+.01)
    for x0,x1,y0,y1 in((-a+.22,a-.22,-b+.22,-b+.30),(-a+.22,a-.22,b-.30,b-.22),(-a+.22,-a+.30,-b+.30,b-.30),(a-.30,a-.22,-b+.30,b-.30)): box('teak',x0,x1,y0,y1,TH-.42,TH-.10)
    lathe('tkf',[(.34,TH-.12),(.34,TH-.18),(.16,TH-.24),(.11,TH-.34),(.13,TH-.42),(.11,TH-.50),(.12,1.55),(.21,1.25),(.235,1.05),(.19,.88),(.13,.80),(.17,.74),(.17,.62),(.12,.55),(.10,.42),(0,.40)] if q else [(.3,TH-.12),(.12,1.7),(.23,1.05),(.14,.6),(0,.4)],(0,0,0),18 if q else 6)
    for i in range(4):
        t=i*pi/2+pi/4; c,s=math.cos(t),math.sin(t); P=[(.08,.66),(.24,.70),(.42,.58),(.58,.36),(.74,.20),(.92,.13),(1.02,.10)]; P=crom(P,3) if q else P[::2]; loft('tkf',[(c*r,s*r,z) for r,z in P],(-s*1.,c*1.,0),OV(.085,.07,8 if q else 4),tw=[1.15,1.05,.95,.85,.8,.95]); q and (ball('tkf',(c*1.03,s*1.03,.10),(.10,.10,.10),n=6,m=10),lathe('iron',[(.0,.052),(.045,.05),(.05,.02),(.06,0)],(c*1.03,s*1.03,0),8))
def chair(q):   # captain's chair, drawn again on 25 December over four chairs of the two photographs: round solid seat, two flat posts and six spindles behind, broad arms with knuckles on curved boards, a high top rail. The legs are a piece of their own: in the photographs some seats stand at another angle than their legs
    GRP[0]='i_chr'+('' if q else '~'); n=24 if q else 8; A=np.linspace(0,2*pi,n+1); up=np.array((0,0,1.)); zs=1.41; ex=lambda a:.75*(1+.015*math.cos(2*a))
    RR=[(0,zs-.06),(.35,zs-.065),(.62,zs-.035),(.90,zs+.012),(.98,zs+.022),(1.,zs),(1.0,zs-.10),(.95,zs-.125),(0,zs-.13)]
    if q: KEEP.add(CID[0]); KNOWN.add(CID[0]); grid('teak',[[(r*ex(a)*math.cos(a),.03+r*ex(a)*math.sin(a),z) for r,z in RR] for a in A],[[(r*math.cos(a)/4+.31,r*math.sin(a)/2+.4) if i<5 else (a*.19+.31,.4+.05*(i-5)) for i,(r,z) in enumerate(RR)] for a in A],flip=False)
    else: lathe('tkf',[(0,zs-.12),(.74,zs-.11),(.74,zs+.01),(0,zs+.01)],(0,.03,0),8)
    HB=[(-.835,.19,2.12),(-.835,.08,2.155),(-.82,-.12,2.165),(-.72,-.44,2.19),(-.45,-.70,2.22),(0,-.80,2.235)]; P=np.array(crom(HB+[(-x,y,z) for x,y,z in HB[-2::-1]],3 if q else 1)); t=np.gradient(P[:,:2],axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; loft('tkf',list(P),[np.array((v,-u,0.)) for u,v in t],OV(.10,.045,8) if q else RC_(.09,.04),rep=4.)   # one bow for back and arms
    C=[(-.045,-.02),(.020,-.02),(.040,.10),(.070,.20),(.105,.265),(.095,.30),(.045,.305),(.0,.265),(-.030,.12)] if q else [(-.04,0),(.02,0),(.10,.30),(.0,.30)]; W=lambda h:float(np.interp(h,[-.02,.10,.20,.31],[.60,.52,.475,.505])); KEEP.add(CID[0]); KNOWN.add(CID[0]); G=[[(u*W(h),-.80+.10*(u*W(h)/.45)**2-o_,2.275-.015*(u*W(h)/.45)**2+h) for o_,h in C+C[:1]] for u in np.linspace(-1,1,13 if q else 4)]; grid('tkf',G,[[(i*.08,j*.06) for j in range(len(C)+1)] for i in range(len(G))],flip=False)   # the top rail, hollow at both ends
    for e in(0,-1): raw('tkf',G[e][:-1],[tuple(range(len(C)))[::1 if e==0 else -1]],[[(0,0)]*len(C)])
    yb=lambda x:-.62+.10*(x/.42)**2; q and loft('tkf',[(x,yb(x),zs+.04) for x in np.linspace(-.42,.42,7)],(0,-1.,0),RC_(.022,.05),caps=False)
    for x in(np.linspace(-.31,.31,6) if q else(-.2,.2)): a=np.array((x,yb(x),zs+.02)); b=np.array((x*1.04,yb(x)-.155,2.20)); tube('tkf',[a+(b-a)*t for t in((0,.15,.5,.85,1.) if q else(0,1.))],[.024,.036,.042,.036,.026] if q else .038,6 if q else 3,cap=False)
    for s in(-1,1):
        bar('tkf',(s*.44,-.50,zs-.02),(s*.455,-.70,2.20),(1.,0,0),RC_(.072,.028)); P=[(s*.64,.12,zs-.01),(s*.68,.13,1.58),(s*.77,-.02,1.86),(s*.83,-.06,2.13)]; loft('tkf',crom(P,3) if q else P[::3],(0,1.,0),OV(.10,.038,6) if q else TR(.08),caps=False); q and ball('tkf',(s*.835,.185,2.098),(.097,.080,.072),n=6,m=12)
    GRP[0]='i_chl'+('' if q else '~'); PR=[(.60,1.285),(.60,1.145),(.685,1.13),(.705,1.15),(.705,1.285)]; grid('tkf',[[(r*math.cos(a),.02+r*math.sin(a),z) for r,z in PR] for a in A],[[(a*.18,.2+.06*i) for i in range(5)] for a in A],flip=False)
    for s in(-1,1):
        for P in([(.48,.48,1.28),(.495,.505,.85),(.52,.545,.42),(.56,.60,0)],[(.42,-.42,1.28),(.425,-.44,.85),(.45,-.50,.40),(.50,-.60,0)]): loft('tkf',[(s*x,y,z) for x,y,z in P],(1.,0,0),[(-.085,-.06),(-.06,-.085),(.06,-.085),(.085,-.06),(.085,.06),(.06,.085),(-.06,.085),(-.085,.06)] if q else RC_(.08,.08),caps=False,tw=[1.08,.95,.82,.70])
        if q: a=np.array((s*.535,.565,.29)); b=np.array((-s*.465,-.53,.29)); d=(b-a)/np.linalg.norm(b-a); bar('tkf',a,b,(-d[1],d[0],0),RC_(.042,.055))   # two boards on edge, crossed
    if q: lathe('tkf',[(0,.335),(.10,.335),(.105,.36),(.06,.39),(0,.39)],(0,0,0),12); ball('brass',(0,0,.42),(.042,.042,.042),n=4,m=9); lathe('iron',[(.022,.27),(.022,.03),(.05,.02),(.06,0)],(0,0,0),8)
[f(q) for f in(table,chair) for q in(1,0)]; GRP[0]='main'; uB=lambda y:side(y,3.)-.52-1.86-1.12
TB=[(28.4,-507.9),(32.6,-518.4),(33.65,-512.8),(35.0,-502.6),(35.1,-498.1),(20.5,-516.95),(20.5,-508.5),(20.5,-501.0),(15.5,-511.0),(8.42,-513.5),(8.42,-506.1)] if SD>0 else [(27.6,-508.85),(31.9,-518.9),(33.2,-513.6),(34.4,-503.0),(35.0,-497.6),(20.5,-517.5),(20.4,-509.2),(20.4,-501.1),(15.3,-510.8),(8.42,-513.9),(8.42,-506.5)]   # 0 to 3, 5, 6 and 8 stand in the photographs (7 only in that of the smoke room) and have their places from there, the far ones to about a foot; the others are guesses
TB=[(u,y-YA) for u,y in TB]; TT={3:90.} if SD>0 else {}; INST['tab']=[(X_(u),YA+y,0,TT.get(i,0)) for i,(u,y) in enumerate(TB)]   # the near one by the ship's side stands crosswise in the general room
CH=[(28.08,-505.85,178,175),(28.3,-510.7,2),(31.3,-512.5,-88),(32.47,-502.40,-73,-92),(34.2,-505.3,3),(30.5,-518.4,-90),(34.2,-510.65,178)] if SD>0 else [(27.6,-506.45,-184,-176),(28.0,-511.0,4),(32.0,-502.93,-76,-98),(31.0,-512.75,-90),(29.4,-518.4,-84),(33.3,-510.95,178),(33.0,-516.2,0),(34.0,-505.75,3)]   # these from the photographs: at which side of the table, and which way they face
CH=[(c[0],c[1]-YA,c[2],c[-1]) for c in CH+[(18.35,-508.9,-90),(20.4,-514.4,180),(18.3,-501.3,-86),(17.6,-511.2,90),(15.4,-508.6,180),(8.42,-510.9,180),(8.42,-508.7,0),(30.7,-494.66,150),(19.2,-491.66,200)]]
INST['chr']=[(X_(u),YA+y,0,SD*a) for u,y,a,_ in CH]; INST['chl']=[(X_(u),YA+y,0,SD*a) for u,y,_,a in CH]
# ---------------- pictures and notices in dark frames
def pic(A_,k,m,F,u,v,w,h,fr=.16):
    o,U,V,N,hd=hand(F); a,b,c,e=A_[k][:4]; ring('dkf',F,R(u-w/2,u+w/2,v-h/2,v+h/2),[(0,.0),(0,.125),(.02,.145),(fr*.65,.14),(fr*.9,.105),(fr,.088)]); rect(m,F,u-w/2+fr,u+w/2-fr,v-h/2+fr,v+h/2-fr,.088,uv=(a,b,c,e) if hd>0 else (b,a,c,e))
GA,PA=AT['uv'],D3['uv']; asp=lambda A_,k:A_[k][4]/A_[k][5]; wd=lambda A_,k,h,fr=.16:(h-2*fr)*asp(A_,k)+2*fr
def clock(F,u,v):
    o,U,V,N,hd=hand(F); a,b,c,e=GA['dial'][:4]; n=32; T=np.linspace(0,2*pi,n+1); FR[0]=N; grid('dkf',[[F(u+r*math.cos(t),v+r*math.sin(t),d) for r,d in((.39,0),(.39,.10),(.375,.14),(.34,.15),(.305,.13),(.295,.085))] for t in T],[[(0,0)]*6]*(n+1)); P=[(.30*math.cos(t),.30*math.sin(t)) for t in T[:-1]]; P=P if hd>0 else P[::-1]; GEO.add('prt',[F(u+x,v+y,.088) for x,y in P],[tuple(range(n))],[[((a+b)/2+hd*x/.60*(b-a)*.96,(c+e)/2+y/.60*(e-c)*.96) for x,y in P]]); FR[0]=None
    for an,l,w in((math.radians(107),.15,.017),(math.radians(210),.235,.011)): s_,c_=math.sin(an)*hd,math.cos(an); slabp('iron',F,[(u+s_*q+c_*p*hd,v+c_*q-s_*p*hd) for p,q in((-w,-.04),(w,-.04),(w*.4,l),(-w*.4,l))][::1 if True else -1],.093,.100,.002,k=1)
    ball('brass',F(u,v,.105),(.018,.018,.018),n=4,m=8)
def papers(q,k='paper',nm='pap1',w=.95):
    GRP[0]='i_'+nm+('' if q else '~'); a,b,c,e=GA[k][:4]; h=w/asp(GA,k); n=7 if q else 2; X=np.linspace(-w/2,w/2,2*n-1 if q else 3); z=lambda x:.012+.030*math.exp(-((abs(x)-.10)/.10)**2)+.012*abs(x); FR[0]=np.array((0,0,1.)); grid('pap',[[(x,y,z(x)*(1+.25*(y>0))) for y in(-h/2,0,h/2)] for x in X],[[(a+(b-a)*(x/w+.5),c+(e-c)*(y/h+.5)) for y in(-h/2,0,h/2)] for x in X]); FR[0]=None
def outer():   # walking, light and the sky, the same for both rooms
    solid('chr',[(-.86,.86,-.90,.72,0,2.6)]); solid('tab',[(-TX/2,TX/2,-TY_/2,TY_/2,0,TH)]); solid('pil',[(-.2,.2,-.2,.2,0,7.4)]); solid('pis',[(-.2,.2,-.2,.2,3.3,7.4)])
    q=.12; claim('C',[(X_(.25),YA-.15),(X_(W(YA)+.2),YA-.15)]+[(X_(W(y)+.2),y) for y in yy]+[(X_(W(YF)+.2),YF+.15),(X_(UH-.15),YF+.15),(X_(UH-.15),YH+.15+R_),(X_(UH-.15-R_),YH+.15),(X_(.25),YH+.15)])
def eyes(n=330):
    r=np.random.default_rng(4); E=[]; ob=[(u-TX/2-.25,u+TX/2+.25,YA+y-TY_/2-.25,YA+y+TY_/2+.25) for u,y in TB]+[(U1-2.2,U1+2.2,-519.4,-496.9),(U2-2.2,U2+2.2,-518.2,-503.6)]
    for _ in range(12000):
        u,y=r.uniform(UI+.5,39),r.uniform(YA+.5,YF-.5); z=(.9,2.9,5.3,6.9)[int(r.integers(4))]
        if y>YH-.4 and u<UH+.5 or u>side(y,z)-.9-(1.0 if z>6 else 0) or (z<3.4 and any(a<u<b and c<y<e for a,b,c,e in ob)) or (z<3.5 and (u<UI+2.2 or y<YA+2.2 or u>side(y,3)-2.7 or y>YF-2.2)) or (u<UB+.4 and y<YB+.4): continue
        if min((abs(u-a)+abs(y-b)+(0 if c==z else 6) for a,b,c in E),default=9)<3.0: continue
        E.append((u,y,z))
        if len(E)>=n: break
    print('EYES',len(E)); return [(X_(a),b,c) for a,b,c in E]
# --- end twin ---
pic(GA,'oly2','prt',FA,29.5,5.75,2.20,1.75); pic(GA,'med','prt',FA,17.2,5.72,2.0,1.74); clock(FA,20.69,6.56)   # places and sizes from the photograph
pic(GA,'note2','prt',FI,YA+6.85,5.96,1.68,1.27,.12); pic(GA,'note3','prt',FI,YA+6.88,4.73,1.55,.98,.12)
o_=FI; ring('dkf',o_,R(YA+10.17,YA+14.0,4.43,6.30),[(0,0),(0,.12),(.03,.14),(.16,.135),(.20,.09)]); rect('tkd',o_,YA+10.36,YA+13.81,4.62,6.11,.092); [pic(GA,k,'pap',lambda u,v,d:o_(u,v,d+.0166),YA+y,z,w,w/asp(GA,k),.012) for k,y,z,w in(('note',11.05,5.45,.95),('note3',12.35,5.62,.82),('note2',13.3,5.25,.72))]   # a dark board: taken for a notice board
pic(PA,'wsp','post',FHA,7.1,5.15,wd(PA,'wsp',2.6),2.6); pic(PA,'aus','post',FHS,YH+2.85,5.15,wd(PA,'aus',2.7),2.7); pic(PA,'dom','post',FFW,21.7,5.3,wd(PA,'dom',1.9),1.9); pic(PA,'red','post',FFW,30.4,5.2,wd(PA,'red',2.6),2.6)
# ---------------- the piano: upright, against the after wall (photograph); its maker is not known
mat('pno',(.030,.012,.007),.16,web=VA(cut=1.6)); mat('ivo',(.80,.76,.64),.25,web=dict(k='enamel',cut=9.)); mat('ebo',(.010,.010,.010),.25,web=VA(cut=9.)); mat('felt',(.20,.02,.02),.9,web=dict(k='cloth',cut=9.))
P0,P1=18.85,23.25; PM=(P0+P1)/2; F=FA; yb,yk,yf=.12,1.10,2.02   # from the wall: back, face of the upper case, front of the keys
def pbox(a,b,d0,d1,z0,z1,m='pno'): x0,x1=sorted((X_(a),X_(b))); box(m,x0,x1,YA+d0,YA+d1,z0,z1)
pbox(P0,P0+.14,yb,yk+.02,0,3.90); pbox(P1-.14,P1,yb,yk+.02,0,3.90); pbox(P0+.14,P1-.14,yb,yk-.06,.30,3.88); pbox(P0-.05,P1+.05,yb-.03,yk+.10,3.90,3.985); pbox(P0+.14,P1-.14,yk-.10,yk+.04,.0,.42); [pbox(a,b,yk,yf,2.02,2.62) for a,b in((P0,P0+.16),(P1-.16,P1))]; pbox(P0+.16,P1-.16,yk-.05,yf-.02,2.02,2.22); pbox(P0+.16,P1-.16,yf-.09,yf,2.20,2.32)
G=lambda u,v,d:F(u,v,yk-.06+d); [ring('pno',G,R(a,b,c,e),[(0,0),(.02,.03),(.05,.03),(.08,.006)]) for a,b,c,e in((P0+.26,P0+1.35,2.85,3.78),(P0+1.45,P1-1.45,2.85,3.78),(P1-1.35,P1-.26,2.85,3.78),(P0+.3,P1-.3,.55,1.92))]
kw=(P1-P0-.40)/50; [pbox(P0+.20+i*kw+.004,P0+.20+(i+1)*kw-.004,yf-.60,yf-.10,2.30,2.365,'ivo') for i in range(50)]; [pbox(P0+.20+i*kw-.022,P0+.20+i*kw+.022,yf-.60,yf-.29,2.36,2.40,'ebo') for i in range(1,50) if i%7 not in(2,6)]; pbox(P0+.18,P1-.18,yf-.66,yf-.60,2.28,2.44); slab('felt',lambda u,v,d:F(u,v,yf-.60+d),P0+.20,P1-.20,2.365,2.385,0,.012)
pbox(P0+.18,P1-.18,yk-.03,yf-.68,2.60,2.64); GL_=lambda u,v,d:F(u,2.60+v*.985,yk+.10-v*.17+d); slab('pno',GL_,PM-.85,PM+.85,0,.09,0,.12); slab('pno',GL_,PM-.80,PM+.80,.05,1.02,-.03,.0)
a,b,c,e=GA['music'][:4]; rect('pap',GL_,PM-.72,PM+.72,.10,1.04,.014,uv=(a,b,c,e))
for s in(-1,1):   # brass sconces for candles, legs, pedals
    u=PM+s*1.35; tube('brass',crom([F(u,3.30,yk-.04),F(u,3.26,yk+.10),F(u+s*.10,3.24,yk+.26),F(u+s*.12,3.34,yk+.34)],4),.016,6); c=F(u+s*.12,0,yk+.34); lathe('brass',[(0,3.33),(.085,3.34),(.095,3.36),(.04,3.355),(.035,3.44),(.045,3.45),(0,3.45)],c,12); lathe('ware',[(.030,3.45),(.030,3.72),(0,3.735)],c,8); c=F((P0+.10) if s<0 else (P1-.10),0,yf-.10); lathe('pno',[(.05,0),(.08,.05),(.06,.12),(.085,.5),(.10,1.0),(.07,1.5),(.11,1.62),(.11,1.75),(.08,1.80),(.12,1.92),(.12,2.03)],c,14); slab('brass',lambda p,q,d:F(PM+s*.22+p,.14+q+d*.0,yk+.02+d),-.05,.05,0,.05,0,.42)
def stool(q): GRP[0]='i_stl'+('' if q else '~'); n=22 if q else 7; lathe('felt',[(0,1.70),(.38,1.68),(.52,1.62),(.55,1.56)] if q else [(0,1.7),(.55,1.57)],(0,0,0),n); lathe('pno',[(.55,1.57),(.57,1.54),(.56,1.46),(.40,1.42),(.10,1.40),(.06,1.30),(.05,1.05),(.11,1.0),(.16,.80),(.12,.55),(.08,.48),(0,.46)] if q else [(.55,1.57),(.5,1.45),(.1,1.35),(.14,.8),(0,.46)],(0,0,0),n); [loft('pno',[(math.cos(t)*r,math.sin(t)*r,z) for r,z in((.05,.62),(.25,.60),(.40,.32),(.52,.08),(.58,.04))],(-math.sin(t),math.cos(t),0),OV(.05,.045,6 if q else 3)) for t in np.arange(3)*2*pi/3+.5]
[stool(q) for q in(1,0)]; GRP[0]='main'; INST['stl']=[(X_(PM+.1),YA+3.05,0,0)]; solid('stl',[(-.55,.55,-.55,.55,0,1.7)])
# ---------------- plants on saucers and open papers on the tables: photograph
mat('leaf',tex='g3_leaf2.jpg',rough=.36,two=True,bakecol=lin(AV['leaf2']),web=dict(k='enamel',cut=9.)); mat('pot',(.19,.078,.044),.60,web=dict(k='paint',cut=9.)); mat('soil',(.03,.02,.014),.95,web=dict(cut=9.)); mat('stem',(.075,.085,.036),.55,web=dict(k='enamel',cut=9.))
def plant(q,nm,seed,nl,zs,zt,l0):   # a thin bare stem, then broad pointed leaves one above the other, the top ones upright, the lower ones arching over: from the plants of the photograph
    GRP[0]='i_'+nm+('' if q else '~'); n=18 if q else 6; lathe('ware',[(0,.02),(.23,.02),(.30,.06),(.315,.055),(.24,.0),(0,0)] if q else [(0,.02),(.31,.055),(.22,0)],(0,0,0),n); lathe('pot',[(.155,.025),(.196,.33),(.214,.33),(.222,.395),(.200,.40),(.190,.34)] if q else [(.155,.02),(.222,.395),(.18,.34)],(0,0,0),n); lathe('soil',[(0,.35),(.19,.345)],(0,0,0),n); r=np.random.default_rng(seed); S_=lambda z:np.array((.05*(z-.35)**2,.03*(z-.35),z)); tube('stem',[S_(z) for z in np.linspace(.34,zt,6)],[.024,.022,.020,.018,.015,.010],5 if q else 3,cap=False)
    for i in range(nl if q else nl//2):
        f=i/((nl if q else nl//2)-1); a=i*2.39996+r.uniform(-.25,.25); L=l0*r.uniform(.84,1.06)*(1-.16*f); e0=math.radians(56+27*f*f+r.uniform(-7,5)); dr=(2.65-2.15*f**2.8)*r.uniform(.84,1.10); w=r.uniform(.054,.066); k=11 if q else 4; P=[]; p=S_(zs+(zt-zs)*f); h=np.array((math.cos(a),math.sin(a),0)); sd=np.array((-math.sin(a),math.cos(a),0)); el=e0
        for j in range(k+1): t=j/k; P.append((p.copy(),el,t)); p=p+(h*math.cos(el)+np.array((0,0,1.))*math.sin(el))*L/k; el-=dr/k*(.15+1.75*t)
        G=[];U=[]
        for p,el,t in P: ww=w*max(.0,math.sin(pi*(t**.8*.93+.07)))**.8+.006*(1-t); nn=np.cross(sd,h*math.cos(el)+np.array((0,0,1.))*math.sin(el)); G.append([p-sd*ww+nn*ww*.35,p,p+sd*ww+nn*ww*.35]); U.append([(0,t),(.5,t),(1,t)])
        grid('leaf',G,U)
[plant(q,*a) for a in(('pl1',3,14,.70,1.27,1.10),('pl2',8,13,.72,1.24,1.02)) for q in(1,0)]; [papers(q) for q in(1,0)]; GRP[0]='main'; g=np.random.default_rng(6)
INST['pl1']=[(X_(u-(.30 if i==3 else 0)),YA+y-(.46 if i==3 else 0),TH-.018,g.uniform(0,360)) for i,(u,y) in enumerate(TB) if i in(3,2,5,8)]; INST['pl2']=[(X_(u),YA+y,TH-.018,g.uniform(0,360)) for i,(u,y) in enumerate(TB) if i in(0,1,6,7,9)]; INST['pap1']=[(X_(TB[i][0]+a),YA+TB[i][1]+b,TH-.016,t) for i,a,b,t in((0,-.60,.25,80),(1,-.45,.45,100),(2,-.55,-.62,8),(3,-.80,.40,84),(4,.1,-.7,-8),(6,.15,-.90,12),(9,-.1,.85,186),(10,.1,-.80,-15))]; print('TABLES',len(TB),'CHAIRS',len(CH))
outer(); EY=eyes(); C0=(33.286,-493.721,4.956); yw=math.radians(155.955); VIEWS=dict(ph=(C0,(C0[0]-10*math.sin(yw),C0[1]+10*math.cos(yw),C0[2]-.48),71.7),fwd=((31.5,YA+8.5,5.4),(20,YF,4.2),74),pno=((22.6,YA+9.2,5.0),(20.9,YA,4.2),58),side=((26.5,YA+29.5,5.2),(37.5,YA+17,4.6),66),chr=((30.6,YA+19.,4.2),(27.6,YA+14.6,1.6),52),inn=((10.6,YH-1.6,5.2),(7.,YA+4,4.2),76),wall=((14.,YA+12,5.2),(6.2,YA+9.5,4.8),60),top=((29.4,YA+17,4.8),(25.2,YA+11.5,7.5),66),bench=((30.4,YA+22.4,4.6),(25.3,YA+15,1.9),58),floor=((29.6,YA+26.6,5.4),(28.4,YA+22.9,0),62))
VIEWS['pw']=(*VIEWS['ph'][:2],92)   # the photograph's place, wider: covers the whole plate
settle(EY); outward()
if os.environ.get('FAR'):
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('general3',EY,VIEWS,[(30.4,YA+17,5.2),(18.7,YA+13,5.2),(20.,YA+30.5,5.2)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=.84,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-32.5),fog=['#c3d3e0',.00052]))
