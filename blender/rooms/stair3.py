"""The third class stairs. After: the entrance hall on C Deck under the poop, the sixteen foot flight down to D Deck and the hall there; forward: the two landings on C Deck under the forecastle; and the small lobby on F Deck between the port ladders.
Ship feet: x to starboard, y to the bow, z = 0 at the Boat Deck. The hall on C Deck is measured from NMM G10784 (Olympic, 1911): camera solved from the floor tiles. The flights further down belong to the deck sections. What each thing rests on: research/rooms/stair3.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0]); from kit import *; import stairs_lib as SL
KIND,SD='general',1; YA,YH,YF=-522.26,-494.31,-485.91; HC,BZ,GZ=8.50,7.72,7.40; TW=open('rooms/general3.py').read(); part=lambda a,b:TW[TW.index(a):TW.index(b)]
exec(part('# --- twin ---','HC,BZ,GZ='))
for q_ in(('def lampg(q):','[lampg(q) for q'),('def BC():','def settee('),('def wb(F','SB_=lambda'),('def pic(','def clock('),('GP=[(HC+.01','for u,y1 in((U1,YF)'),('def pillar(q)','[pillar(q) for q')): exec(part(*q_))
mat('floor',tex='g3_tile_black.jpg',nrm='g3_tile_n.png',rough=.40,ns=.45,lm=True,bakecol=lin(AV['tile_black']),web=dict(k='paint')); mat('pil',WH,.34,web=EN(cut=3.)); mat('mir',(.88,.90,.90),.02,1.,web=dict(k='metal',cut=1.6,sharp=95)); mat('stl',tex='d3_steel.jpg',nrm='d3_steel_n.png',rough=.40,ns=.5,lm=True,bakecol=lin(D3['avg']['steel']),web=EN())
Z=dict(C=-27.5,D=-38.,F=-55.5); TS_=[0.]; Fy=lambda y,s,z:(lambda u,v,d:(u,y+s*d,z+v)); Fx=lambda x,s,z:(lambda u,v,d:(x+s*d,u,z+v)); up_=np.array((0,0,1.))
def flat(m,x0,x1,y0,y1,z,up=True): FR[0]=up_ if up else -up_; quad(m,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],[(((x+y+TS_[0])/8.485281,(y-x)/8.485281) if m=='floor' else (x/4,y/4)) for x,y in((x0,y0),(x1,y0),(x1,y1),(x0,y1))]); FR[0]=None
def plate(F,a,b,H,holes=(),seams=(),sk=True,low=0.):   # painted plating with riveted straps over its seams and a black skirting
    wallr('stl',F,a,b,low,H,holes=[(p,q,0.,t) for p,q,t in holes])
    for s in seams:
        if all(not p-.4<s<q+.4 for p,q,t in holes): slab('whf',F,s-.14,s+.14,max(low,.42),H,0,.030); riv(lambda u,v,d:F(u,v,d+.030),[(s+e,v) for e in(-.075,.075) for v in np.arange(max(low,.42)+.25,H-.15,.42)],.024)
    if sk: [slab('skt',F,c,d,0,.42,0,.055) for c,d in free(a,b,[(p-.22,q+.22) for p,q,t in holes])]
def way(F,a,b,h,to,lin_=.40,kind='door'):
    ring('whf',F,[(a,-.02),(b,-.02),(b,h),(a,h)],[(-.20,0),(-.20,.05),(-.16,.075),(-.04,.075),(0,.05),(0,-.04)]); jamb('whit',F,a,b,0,h,-.04,-lin_); FR[0]=up_; P=[F(a,0,0),F(b,0,0),F(b,0,-lin_),F(a,0,-lin_)]; quad('floor',P,[((p[0]+p[1]+TS_[0])/8.485281,(p[1]-p[0])/8.485281) for p in P]); FR[0]=None; portal(lambda u,v,d:F(u,v,d-lin_),a,b,h,to,kind=kind)
def leafm(nm,w,h,m,mf):
    for q in(1,0):
        GRP[0]='i_'+nm+('' if q else '~'); t=.065
        if not q: box(m,0,w,-t,t,0,h); continue
        for r in((0,.32,0,h),(w-.32,w,0,h),(.32,w-.32,h-.36,h),(.32,w-.32,2.75,3.25),(.32,w-.32,0,.62)): box(m,r[0],r[1],-t,t,r[2],r[3])
        for F in(WY(t,1),WY(-t,-1)):
            for z0,z1 in((.62,2.75),(3.25,h-.36)): ring(mf,F,R(.32,w-.32,z0,z1),[(0,0),(.02,.025),(.05,.028),(.08,-.03)]); rect(m,F,.39,w-.39,z0+.07,z1-.07,-.03,turn=True)
            s=1 if F(0,0,1)[1]>F(0,0,0)[1] else -1; c=F(w-.16,3.02,0); slab('brass',F,w-.24,w-.08,2.82,3.22,0,.018); tube('brass',[(c[0],c[1]+s*x,c[2]) for x in(.02,.06,.08,.11,.155,.185,.195)],[.032,.022,.042,.072,.078,.048,.0],12,cap=False)
    GRP[0]='main'
leafm('dw',2.35,6.38,'teak','tkf'); leafm('dv',2.17,6.38,'teak','tkf'); leafm('dd',2.35,6.28,'whit','whf')
def hang(nm,F,a,b,w,inward,at_='a'):   # a leaf in the doorway a to b; inward: it opens into this room
    for e in at_:
        p,q=(a,b) if e=='a' else (b,a); P=np.array(F(p,.02,-.16)); U=np.array(F(q,.02,-.16))-P; U/=np.linalg.norm(U); N=(np.array(F(p,0,1.))-np.array(F(p,0,0.)))*(1 if inward else -1); P=P+U*.03; swing(nm,*P,math.degrees(math.atan2(U[1],U[0])),w,1 if U[0]*N[1]-U[1]*N[0]>0 else -1)
def put(fn,M):   # draws a piece of the shared stair library in its own frame and sets it down in the ship
    GRP[0]='tmp_'; fn(); GRP[0]='main'
    for k in [k for k in ACC if k[0]=='tmp_']:
        a=ACC.pop(k); b=ACC[('main',k[1])]; o=b['n']; b['v']+=[M(np.asarray(v,float)) for v in a['v']]; b['f']+=[tuple(i+o for i in f) for f in a['f']]; b['uv']+=a['uv']; b['c']+=a['c']; b['n']+=a['n']
def beams(ys,x0,x1,z,bz,hc,gap=None,ph=False):   # ph: as in the photograph, both flanges looking forward, with the rivets of the upper one in sight
    for y in ys:
        for a,b in ([(x0,x1)] if not gap or not gap[2]<y<gap[3] else [(x0,gap[0]),(gap[1],x1)]):
            L=np.linspace(a,b,max(2,round((b-a)/4.7)+1)); [bar('whit',(p,y,z),(q,y,z),(0,1.,0),[(0,hc+.02),(0,bz),(.29,bz),(.29,bz+.035),(.05,bz+.052)]+([(.045,hc-.040),(.27,hc-.026),(.27,hc+.02)] if ph else [(.045,hc+.02)])) for p,q in zip(L,L[1:])]; riv(lambda u,v,d:(u,v,z+hc-(.028 if ph else 0)-d),[(u,y+(.165 if ph else -.13)) for u in np.arange(a+.3,b-.1,.40 if ph else .62)],.056 if ph else .036)
def label(k,F,u,v,w,h=None): a,b,c,e=GA[k][:4]; h=h or w/asp(GA,k); o,U,V,N,hd=hand(F); slab('dkf',F,u-w/2-.02,u+w/2+.02,v-h/2-.02,v+h/2+.02,0,.022); rect('prt',F,u-w/2,u+w/2,v-h/2,v+h/2,.036,uv=(a,b,c,e) if hd>0 else (b,a,c,e))
[lampg(q) for q in(1,0)]; [pillar(q) for q in(1,0)]; GRP[0]='main'; INST['lamp']=[]; INST['pil']=[]
def bulb(x,y,z,bz,p=430): INST['lamp'].append((x,y,z+bz+.12,0)); lamp(x,y-.12,z+bz-.30,p,(1,.86,.70),.12)
# ---------------- C Deck: the entrance hall. After wall, well and pillars as in the photograph; outline and doors from the plan
TS_[0]=1.06066   # light and dark tiles stand as in the photograph
[ACC.pop(k) for k in list(ACC) if k[0].strip('~') in('i_pil','i_lamp')]; [lampd(q) for q in(1,0)]; GRP[0]='main'; mat('jnt',(.42,.40,.355),.5,web=dict(k='paint',cut=3.)); mat('stk',(.20,.19,.17),.45,web=dict(k='paint',cut=3.))
def bulb(x,y,z,hc,p=430): INST['lamp'].append((x,y,z+hc,0)); lamp(x,y,z+hc-.80,p,(1,.86,.70),.12)   # from here on they hang under the deck between two beams
_st,_pi=SL.stanchion,SL.pipe; WE=[0]; SL.stanchion=lambda *a,**k:None if a[0]*WE[0]>1 else _st(*a,**{**k,'r':.062,'b':.102}); SL.pipe=lambda m,P,r,*a,**k:_pi(m,P,{.042:.060,.020:.032}.get(r,r),*a,**k)   # posts and rods as stout as in the photograph: 1 1/2 and 3/4 in
zc=Z['C']; X0,X1,Y0,Y1=-13.79,14.36,-493.91,-470.47; WH_,YS=9.45,-485.50; WP_,WS_,WF,XF=-9.71,9.11,18.1,-.24; XR,YR=-15.70,-490.0   # half width of the stair well, its forward edge; the two sides of the opening, width and middle of the flight: from the feet of the rail posts in the photograph; the recess with the door of the smoke room
HL,BL=8.86,8.18   # under the deck, under its beams: higher than in the two rooms. Read off the rivets on the after wall, whose place is known, and the girder on its pillars
YC=[-490.04,-487.54,-485.13,-482.60,-480.01,-477.42,-474.90,-472.40]   # the beams: six in the photograph, the last two carry on their distance
flat('floor',X0,X1,YS,Y1,zc); flat('floor',X0,WP_,Y0,YS,zc); flat('floor',WS_,X1,Y0,YS,zc); flat('stl',X0,X1,Y0,Y1,zc+HL,False); flat('floor',XR,X0,Y0,YR,zc); flat('stl',XR,X0,Y0,YR,zc+HL,False)
A=Fy(Y0,1,zc); DG,DS=(10.65,13.27,6.90),(-14.45,-12.05,6.90); plate(A,XR,X1,HL,[DS,DG],sk=False); way(A,*DG,'general3',.0001); way(A,*DS,'smoke3',.23); label('lgen',A,11.55,7.27,1.0); label('lsmo',A,-13.34,7.20,1.0)
[slab('jnt',A,s-.012,s+.012,0 if s>WS_ or s<WP_ else 1.2,8.30,0,.004) for s in(10.50,9.0,5.6,2.4,-.7,-3.7,-6.9,-10.3)]; slab('whf',A,XR,X1,8.30,HL,0,.035); riv(lambda u,v,d:A(u,v,d+.035),[(u,8.49) for u in np.arange(XR+.25,X1-.1,.45)],.052)   # flush plates with fine joints, and a riveted bar along the top
P_=Fx(X0,1,zc); D1_=(-480.25,-475.75,6.5); plate(P_,YR,Y1,HL,[D1_],[-473.2]); plate(Fx(XR,1,zc),Y0,YR,HL,sk=False); plate(Fy(YR,-1,zc),XR,X0,HL,sk=False); S_=Fx(X1,-1,zc); D2_=(-479.75,-475.25,6.5); plate(S_,Y0,Y1,HL,[D2_],[-489.6,-484.9,-473.2],sk=False); FW_=Fy(Y1,-1,zc); D3_=[(-13.22,-10.78,6.5),(10.78,13.22,6.5)]; plate(FW_,X0,X1,HL,D3_,[-8.6,-3.2,2.4,8.0])
[slab('whf',P_,y,y+.075,0,HL,0,.24) for y in(YR,-487.74,-482.72)]; slab('whf',P_,-484.98,-482.72,.0,HL,0,.060); PR=lambda u,v,d:P_(u,v,d+.060); riv(PR,[(y,z) for y in(-484.86,-483.29,-483.06) for z in np.arange(.65,8.2,.30)],.052); riv(P_,[(y,7.88) for y in np.arange(-487.45,-485.0,.30)],.052)   # the riveted plating of the port side: a narrow angle bar at each end of the mirror, a lap with one row and a strap with two
[way(F,*d,'boatdeck') for F,d in((P_,D1_),(S_,D2_),(FW_,D3_[0]),(FW_,D3_[1]))]; hang('dv',P_,*D1_[:2],2.17,True,'ab'); hang('dv',S_,*D2_[:2],2.17,True,'ab'); hang('dw',FW_,*D3_[0][:2],2.35,True,'a'); hang('dw',FW_,*D3_[1][:2],2.35,True,'b')
beams(YC,X0,X1,zc,BL,HL,ph=True); [riv(Fy(y+.05,1,zc),[(x+e,8.37) for x in(9.2,-9.0) for e in(-.26,0,.26)],.052) for y in YC]
L=np.linspace(Y0,Y1,6); [bar('whit',(0,p,zc),(0,q,zc),(0,0,1.),[(BL,.55),(BL,-.07),(7.80,-.07),(7.80,0),(BL-.06,0),(BL-.06,.55)]) for p,q in zip(L,L[1:])]; C_=[(0,7.80),(1.0,7.80),(.80,7.68),(.55,7.46),(.33,7.26),(.24,7.12),(0,7.10)]; [slabp('whf',lambda p,q,e,Y=Y,s=s:(e,Y+s*p,zc+q),C_[::-1],-.12,.05,.02,k=1) for Y,s in((Y0+.01,1),(Y1-.01,-1))]   # the girder: a plain bar with a flange to starboard, under the beams, on a bracket at each wall
for a,b in zip([Y0-.05]+YC,YC+[Y1]):   # above it, between the beams, a plate with two round holes: dark in the photograph, white next to the after beam
    if b-a<1.6: continue
    slab('whf',Fx(-.05,1,zc),a+.05,a+.60,BL,HL,0,.03); slab('stk',Fx(-.05,1,zc),a+.60,b,BL+.12,HL,0,.03); slab('whf',Fx(-.05,1,zc),a+.60,b,BL,BL+.12,0,.03)
    for y in(a+.94,a+1.60):
        if y<b-.12: [poly('whf',Fx(-.05+(.03 if s>0 else 0),s,zc),[(y+.085*math.cos(t),8.55+.085*math.sin(t)) for t in np.linspace(0,2*pi,15)[:-1]],.004) for s in(1,-1)]
    if a>Y0+1 and a!=-477.42: box('whit',1.05,1.70,a+.05,b,zc+8.62,zc+8.80)
box('whit',7.10,7.37,-477.36,-474.96,zc+8.62,zc+8.80)   # a short fore and aft bar between two beams, as in the photograph
for x,a,b in((7.60,-477.42,-474.90),(2.79,-477.42,-474.90),(2.9,-480.01,-477.42),(-5.2,-482.60,-480.01),(4.6,-487.54,-485.13)): box('whf',x-.035,x+.035,a+.28,b-.02,zc+HL-.024,zc+HL); riv(lambda p,q,d:(p,q,zc+HL-d),[(x+.13,a+.48+.42*i) for i in range(5)],.052)   # joints of the deck plates: the first two in the photograph
riv(lambda p,q,d:(p,q,zc+HL-d),[(x,y+.86) for i,y in enumerate(YC[:-1]) for x in np.arange(X0+.55,X1-.4,1.66 if i==5 else .83) if abs(x)>.35],.045)   # a row of single rivets in every bay, as in the photograph
box('whf',.75,1.95,-476.75,-476.2,zc+8.28,zc+8.36); tube('whf',[(1.45,-476.60,zc+8.46),(1.95,-476.60,zc+8.46),(2.20,-476.55,zc+8.50),(2.26,-476.35,zc+8.62),(2.26,-476.30,zc+8.86)],.048,8); lathe('whf',[(.17,0),(.17,.03),(.10,.05),(.055,.07)],(2.05,-476.60,zc+8.40),12)   # a flat box with a short bent pipe by the girder: its use is not known
def pilh(q):   # round pillar, held to the side of the girder by a palm with two bolts
    GRP[0]='i_pil'+('' if q else '~'); lathe('pil',[(.168,0),(.168,.03),(.138,.045),(.118,.06),(.115,7.74),(.110,7.86),(.08,7.95),(0,7.97)] if q else [(.16,0),(.115,.06),(.115,7.9),(0,7.95)],(0,0,0),18 if q else 6)
    if q: slabp('pil',lambda a,b,e:(.03+e,a,b),[(-.225,7.80),(-.14,7.68),(.14,7.68),(.225,7.80),(.225,7.92),(.17,8.0),(-.17,8.0),(-.225,7.92)],0,.07,.015,k=1); riv(lambda u,v,d:(.10+d,u,v),[(-.115,7.87),(.115,7.87)],.056,'pil')
[pilh(q) for q in(1,0)]; GRP[0]='main'; INST['pil']=[(-.02,-485.15,zc,0),(-.02,-477.2,zc,0)]
run('stl',A,WP_,WS_,[(.0,-.52),(.78,-.52),(.80,-.48),(.80,.20),(.76,.27),(.04,1.17),(0,1.20)]); [bar('whf',A(x,-.5,.80),A(x,.2,.80),(0,1.,0),[(-.06,-.02),(0,-.02),(0,.025),(-.06,.025)]) for x in(-6.3,-3.1,.1,3.2,6.4)]   # the sloping casing at the foot of the wall
def mirror(F,u,z=4.40,w=1.92,h=2.86):   # dark frame with round corners
    r=.22; P=[(u+sx*(w/2-r)+r*math.cos(t),z+h/2+sy*(h/2-r)+r*math.sin(t)) for sx,sy,t0 in((1,-1,-pi/2),(1,1,0),(-1,1,pi/2),(-1,-1,pi)) for t in np.linspace(t0,t0+pi/2,7)]; ring('dkf',F,P,[(0,0),(0,.07),(.03,.095),(.11,.085),(.15,.05),(.16,.036)]); o,U,V,N,hd=hand(F); I=[(u+(p-u)*(1-.30/w),z+h/2+(q-z-h/2)*(1-.30/h)) for p,q in P]; FR[0]=N; GEO.add('mir',[F(p,q,.038) for p,q in I],[tuple(range(len(I)))],[[(0,0)]*len(I)]); FR[0]=None
mirror(A,4.25); mirror(A,-5.68); mirror(P_,-488.73,4.42,1.66,2.71)
pic(PA,'wsl','post',FW_,-5.9,5.05,wd(PA,'wsl',2.6),2.6); pic(PA,'wsp','post',FW_,-.4,5.05,wd(PA,'wsp',2.6),2.6); pic(PA,'red','post',FW_,5.2,5.05,wd(PA,'red',2.6),2.6); pic(GA,'note2','prt',S_,-482.3,5.2,1.7,1.3,.11)
for s in(-1,1): WE[0]=s; put(lambda:SL.guard('third',Y0*-1+YS-.02),(lambda p:np.c_[WP_-p[:,1],(Y0+YS)/2+p[:,0],zc+p[:,2]]) if s<0 else (lambda p:np.c_[WS_+p[:,1],(Y0+YS)/2-p[:,0],zc+p[:,2]]))
WE[0]=0; riv(A,[(x,z) for x in(WS_+.152,WP_-.152) for z in(.42,.98,1.54,2.10,2.66)],.075); slab('whf',S_,-491.36,-491.29,0,HL,0,.50); tube('whf',[(13.72,-491.60,zc),(13.72,-491.60,zc+HL)],.045,8)   # the rods of the two side rails end in the wall; a deep angle bar and a pipe on the starboard side, at the left edge of the photograph
for x,s in((WP_,1),(WS_,-1)): slab('stl',Fx(x,s,zc),Y0,YS,-.62,.0,-.02,.0) if False else quad('stl',[(x,Y0,zc-.62),(x,YS,zc-.62),(x,YS,zc),(x,Y0,zc)][::s],[(0,0),(2,0),(2,.15),(0,.15)])
[bulb(x,y,zc,HL,540) for x,y in((7.07,-478.4),(7.07,-483.75),(-6.6,-483.75),(-6.6,-478.4),(7.07,-488.8),(-6.6,-488.8),(7.07,-473.3),(-6.6,-473.3))]   # the first three are in the photograph, the others carry on their rows
# ---------------- the flight from C to D Deck: four lanes with a rail between each, 'about six abreast' (Hart)
YT=-496.15; put(lambda:SL.flight('third',WF,YS-YT,10.5),lambda p:p+np.array((XF,YT,Z['D'])))
# ---------------- D Deck: the hall around the stairs
zd=Z['D']; H=10.0; BD=9.32; x0,x1,y0,y1=-16.72,16.60,-505.43,-477.19; O0,O1,OY0,OY1=-7.66,8.40,-496.15,-485.60; CX=9.30; YE=-485.30
flat('floor',x0,x1,y0,YT,zd); flat('floor',x0,x1,OY1,y1,zd); flat('floor',x0,-CX,YT,OY1,zd); flat('floor',CX,x1,YT,OY1,zd)
flat('stl',x0,x1,y0,Y0,zd+H,False); flat('stl',x0,x1,YS,y1,zd+H,False); flat('stl',x0,WP_,Y0,YS,zd+H,False); flat('stl',WS_,x1,Y0,YS,zd+H,False)
_,g_,h_,_=SL.count(WF,YS-YT,10.5); s_=h_/g_; ny=lambda y:min(9.9,h_+(y-YT+.09)*s_-.35); T_=[(YT+.06,0.),(YE,0.),(YE,ny(YE)),(YT+.06,ny(YT+.06))]
T2=[(YT+.02,-.5),(YE,-.5),(YE,ny(YE)-.47),(YT+.16,0.)]   # the inner pair stays under the treads
def tri(x,n,P): FR[0]=np.array((n,0,0.)); GEO.add('stl',[(x,y,zd+z) for y,z in P],[(0,1,2,3)],[[(y/4,z/2) for y,z in P]]); FR[0]=None
tri(-CX,-1,T_); tri(CX,1,T_); tri(O0,1,T2); tri(O1,-1,T2)
G_=Fy(YE,1,zd); [(quad('stl',[G_(a,0,0),G_(b,0,0),G_(b,9.74,0),G_(a,9.74,0)][::-1],[(0,0),(b-a,0),(b-a,4),(0,4)]),slab('skt',G_,a,b,0,.42,0,.05)) for a,b in((-CX,O0),(O1,CX))]; [slab('skt',Fx(x,s,zd),YT+.4,YE,0,.42,0,.05) for x,s in((-CX,-1),(CX,1))]
FR[0]=np.array((0,-1.,0)); quad('stl',[(O0,OY1,zd-.5),(O1,OY1,zd-.5),(O1,OY1,zd),(O0,OY1,zd)],[(0,0),(4,0),(4,.2),(0,.2)]); FR[0]=np.array((0,1.,0)); quad('stl',[(O0,OY0,zd-.5),(O1,OY0,zd-.5),(O1,OY0,zd),(O0,OY0,zd)],[(0,0),(4,0),(4,.2),(0,.2)]); FR[0]=None; slab('brass',lambda u,v,d:(u,OY1+v,zd+d),O0+.05,O1-.05,.02,.26,0,.012)
W1=Fx(x0,1,zd); W2=Fx(x1,-1,zd); W3=Fy(y0,1,zd); W4=Fy(y1,-1,zd); dd=lambda c,h=6.35:(c-1.21,c+1.21,h); E1,E2,E3,E4=dd(-502.74),dd(-503.44),dd(-.5),[dd(-12.6),dd(-5.52),dd(5.38)]
plate(W1,y0,y1,H,[E1],[-499.4,-487.6,-481.2]); plate(W2,y0,y1,H,[E2],[-499.4,-487.6,-481.2]); plate(W3,x0,x1,H,[E3],[-11.2,-5.6,5.6,11.2]); plate(W4,x0,x1,H,E4,[-9.1,0.,9.4,13.6])
for F,d,e in((W1,E1,'b'),(W2,E2,'a'),(W3,E3,'a'),(W4,E4[0],'a'),(W4,E4[1],'b'),(W4,E4[2],'a')): way(F,*d,'deckD'); hang('dd',F,*d[:2],2.35,False,e); F is W3 and DOORS[-1].update(stay=1)   # through the well the photograph shows this doorway dark: taken as open
label('lmen',W1,-502.74,6.83,1.25); label('lwom',W2,-503.44,6.83,1.25); label('lwai',W4,-5.52,6.83,1.35); label('lsur',W4,5.38,6.83,1.25)
YD=[-505.43+.55+2.25*k for k in range(13) if -505.43+.55+2.25*k<y1-.35]; beams(YD,x0,x1,zd,BD,H,(WP_-.02,WS_+.02,Y0-.3,YS+.02),ph=True); GD=[(a+BD-BZ if a<HC else H+.01,b) for a,b in GP]; [bar('whit',(0,p,zd),(0,q,zd),(0,0,1.),GD) for a,b in((y0,Y0-.35),(YS+.02,y1)) for L in(np.linspace(a,b,4),) for p,q in zip(L,L[1:])]
for q in(1,0): GRP[0]='i_pild'+('' if q else '~'); lathe('pil',[(.21,0),(.21,.03),(.19,.05),(.14,.07),(.126,.12),(.125,8.55),(.15,8.57),(.15,8.61),(.13,8.63),(.13,8.68),(.17,8.72),(.20,8.76),(.20,8.84)] if q else [(.2,0),(.125,.1),(.125,8.6),(.19,8.84)],(0,0,0),16 if q else 6)
GRP[0]='main'; INST['pild']=[(0,-501.0,zd,0),(0,-481.4,zd,0)]; solid('pil',[(-.2,.2,-.2,.2,0,7.4)]); solid('pild',[(-.2,.2,-.2,.2,0,8.8)])
wb(W1,-497.6,-488.8); wb(W2,-497.6,-488.8); pic(PA,'aus','post',W1,-493.2,5.55,wd(PA,'aus',2.5),2.5); pic(PA,'dom','post',W2,-493.2,5.55,wd(PA,'dom',1.9),1.9); pic(GA,'note','prt',W4,-.1+1.6,5.2,1.5,.85,.10)
[bulb(x,YD[i]+1.2,zd,H,560) for x,i in((-8.3,2),(8.3,2),(-13.2,5),(13.2,5),(-13.2,8),(13.2,8),(-8.3,10),(8.3,10),(-2.6,11),(3.2,1))]
PORTALS.append(dict(c=[(O0+O1)/2,(OY0+OY1)/2,zd],u=[0.,1.],n=[0,0,1],w=round(O1-O0,3),h=round(OY1-OY0,3),to='deckE',k='well'))
# ---------------- the two landings on C Deck under the forecastle, and the lobby on F Deck: outlines and doors from the plan, everything else a guess
def cell(x0,x1,y0,y1,z,H,bz,doors,yb,lamps):   # doors: wall w e s n, from, to, height, where, kind, leaf
    K=dict(w=Fx(x0,1,z),e=Fx(x1,-1,z),s=Fy(y0,1,z),n=Fy(y1,-1,z)); flat('floor',x0,x1,y0,y1,z); flat('stl',x0,x1,y0,y1,z+H,False)
    for k,(a,b) in dict(w=(y0,y1),e=(y0,y1),s=(x0,x1),n=(x0,x1)).items():
        D=[d for d in doors if d[0]==k]; plate(K[k],a,b,H,[d[1:4] for d in D],[a+(b-a)*f for f in((.33,.67) if b-a>6 else (.5,))]); [(way(K[k],*d[1:4],d[4],.40 if d[5]=='door' else .12,d[5]),d[6] and hang(d[6][0],K[k],d[1],d[2],d[6][1],d[6][2],d[6][3])) for d in D]
    beams(yb,x0,x1,z,bz,H,ph=True); [bulb(x,y+.9,z,H,420) for x,y in lamps]
cell(-23.6,-15.1,187.0,192.02,zc,HC,BZ,[('e',188.27,190.72,6.5,'boatdeck','door',('dw',2.35,True,'a')),('n',-22.55,-15.45,7.3,'deckC','open',None)],[188.2,190.45],[(-20.6,190.45)])
cell(15.5,23.85,186.9,190.58,zc,HC,BZ,[('w',187.32,189.77,6.5,'boatdeck','door',('dw',2.35,True,'a')),('n',17.05,23.6,7.3,'deckC','open',None)],[188.0,189.9],[(20.6,188.0)])
zf=Z['F']; cell(-31.6,-18.95,-423.6,-419.78,zf,8.0,7.25,[('s',-30.22,-27.78,6.4,'deckF','door',('dd',2.35,False,'a')),('n',-30.3,-27.1,6.62,'deckF','open',None),('e',-423.2,-420.2,6.9,'deckF','open',None)],[-422.7,-420.9],[(-22.9,-422.7),(-28.4,-422.7)])
claim('C',[(XR-.2,Y0-.15),(X1+.2,Y0-.15),(X1+.2,Y1+.2),(X0-.2,Y1+.2),(X0-.2,-486.66),(XR-.2,-486.66)],[(-23.8,186.8),(-14.9,186.8),(-14.9,192.05),(-23.8,192.05)],[(15.3,186.7),(24.05,186.7),(24.05,190.61),(15.3,190.61)]); claim('D',[(x0-.18,y0-.18),(x1+.18,y0-.18),(x1+.18,y1+.18),(x0-.18,y1+.18)]); claim('F',[(-31.75,-423.8),(-18.8,-423.8),(-18.8,-419.66),(-31.75,-419.66)])
# ---------------- where light is gathered, and views
r=np.random.default_rng(4); EY=[]
def eyes(n,x0,x1,y0,y1,z,H,no=()):
    k=0
    for _ in range(6000):
        p=(r.uniform(x0+.6,x1-.6),r.uniform(y0+.6,y1-.6),z+(.9,2.9,5.3,H-1.6)[int(r.integers(4))])
        if any(a<p[0]<b and c<p[1]<d and p[2]<e for a,b,c,d,e in no) or min((math.dist(p,q) for q in EY),default=9)<2.1: continue
        EY.append(p); k+=1
        if k>=n: break
eyes(110,X0,X1,Y0,Y1,zc,HL,[(-10.2,10.2,-495,-484.9,zc+4)]); eyes(4,XR,X0,Y0,YR,zc,HL); eyes(120,x0,x1,y0,y1,zd,H,[(-10.2,10.2,-497,-484.8,zd+99),(-16.8,-14.4,-498,-488,zd+4),(14.3,16.7,-498,-488,zd+4)]); eyes(8,-23.6,-15.1,187,192,zc,HC); eyes(8,15.5,23.9,186.9,190.6,zc,HC); eyes(10,-31.6,-18.9,-423.6,-419.8,zf,8.0); EY+=[(x,y,Z['D']+1.4+(y-YT)*s_+4.2) for x in(-7,-2.4,2.4,7) for y in(-494.6,-491.2,-488.)]; print('EYES',len(EY))
C0=(11.713,-471.252,zc+5.095); yw=math.radians(150.967); VIEWS=dict(rec=((-9.7,-486.4,zc+5.3),(-15.3,-492.9,zc+4.5),84),ph=(C0,(C0[0]-10*math.sin(yw),C0[1]+10*math.cos(yw),C0[2]-.22),74.0),dfoot=((-12.6,-503.4,zd+5.4),(3.,-490.,zd+4.6),80),dside=((12.9,-502.4,zd+5.4),(12.3,-484,zd+3.6),74),dfwd=((-14.6,-479.4,zd+5.4),(3.,-487.5,zd+3.2),82),cfwd=((8.6,-482.6,zc+5.4),(-4,-471,zc+4.3),82),head=((2.4,-481.6,zc+5.5),(1.2,-493,zc-1.6),76),vest=((-16.2,187.7,zc+5.3),(-20.6,192.2,zc+3.6),86),step=((-5.6,-498.6,zd+4.6),(-5.2,-494.6,zd+1.6),50),lob=((-19.8,-422.9,zf+5.3),(-29.6,-420.4,zf+3.9),82))
VIEWS['pw']=(*VIEWS['ph'][:2],92)   # the photograph's place, wider: covers the whole plate
settle(EY)
if os.environ.get('FAR'):
    for k in [k for k in ACC if k[0].endswith('~')]: ACC[(k[0][:-1],k[1])]=ACC[k]
finish('stair3',EY,VIEWS,[(3.,-477.,zc+5.2),(12.6,-491.,zd+5.2),(-3.,-501.,zd+5.2),(-20.,189.5,zc+5.),(20.,188.7,zc+5.),(-25.,-421.7,zf+4.8)],None,sky=((.62,.74,.86),1.0),res=3072,exposure=1.0,sharp=34,extra=dict(far=1500,sky=dict(f='tex/d_sky.jpg',k=2.2),sea=dict(z=-60.),fog=['#c3d3e0',.00052]))
