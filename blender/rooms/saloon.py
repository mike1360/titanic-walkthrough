"""First-class dining saloon, D Deck. 92 x 114 ft from The Shipbuilder, 1911; walls and screens read off its plan; tables and chairs after White Star's own plan of Titanic, December 1911 (115 tables, 554 chairs); ceiling, columns, chairs, floor, end walls and oak front from photographs of Olympic's.
X athwart (starboard +), Y forward from the after wall (0) to 114, Z up from the floor. Feet."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('rooms/_dining.py').read())
mat('lino',tex='tf_lino.jpg',rough=.30,lm=True,bakecol=(.115,.085,.115),web=dict(k='glaze')); mat('lion',tex='tf_lion.jpg',nrm='s_lion_n.png',rough=.38,ns=.7,bakecol=OW,web=dict(cut=.8,k='varnish'))
XH=44.7; YF=114.; CB=10.2; YA=29.4; YB=90.6; XN,XM=10.9,29.5
rect('lino',lambda u,v,d:(u,v,0.),-XH-1.4,XH+1.4,0,YF,sc=(1.82,1.82))
for s in(-1,1): rect('ceil',lambda u,v,d:(s*u,v,HC),XN-.4,XH+1.4,0,YF); [rect('ceil',lambda u,v,d:(s*u,v,HC),CB-.05,XN-.4,a,b) for a,b in((0,YA+.1),(YB-.1,YF))]
rect('ceil',lambda u,v,d:(u,v,HC),-8.05,8.05,YA-.1,YB+.1)
# ---------------- nave cove
CA,CZ=8.05,8.92; CX=XN-.40
def cz(x,y=0): t=min(1,max(0,(abs(x)-CA)/(CX-CA))); return HC-(HC-CZ)*(1-math.sqrt(max(0,1-t*t)))
for s in(-1,1):
    n=28; T=np.linspace(0,pi/2,9); G=[[(s*(CA+(CX-CA)*math.sin(t)),YA+(YB-YA)*i/n,cz(CA+(CX-CA)*math.sin(t))) for t in T] for i in range(n+1)]; grid('mould',G,[[(i*.5,k*.1) for k in range(9)] for i in range(n+1)])
LY=[39.5+9.1*k for k in range(-4,9)]; lyn=[y for y in LY if YA+1.5<y<YB-1.5]
lattice((-CX,CX,YA,YB),[-5.4,5.4],lyn,10.8,9.1,cz)
for s in(-1,1): lattice(tuple(sorted((s*(XN+.45),s*(XM-.42))))+(0,YF),[s*15.6,s*24.9],LY,9.3,9.1); lattice(tuple(sorted((s*(XM+.42),s*XH)))+(0,YF),[s*37.1],LY,9.3,9.1)
# ---------------- columns and shouldered beams
YN=[34.95+9.1*k for k in range(7)]; YM=[6.5,18.4,30.4,48.6,66.,84.,96.,107.6]
for s in(-1,1):
    for y in YN: col8(s*XN,y) if YA+.7<y<YB-.7 else None; (bracket(s*XN,y) if YA+.7<y<YB-.7 else None)
    [abeam(s*XN,a,b,ends=(1,int(b<89))) for a,b in zip(YN,YN[1:])]; abeam(s*XN,YA-.1,YN[0],ends=(0,1)); abeam(s*XN,YN[-1],YB+.1,ends=(0,0))
    [(col8(s*XM,y),bracket(s*XM,y)) for y in YM]; [abeam(s*XM,a,b) for a,b in zip(YM,YM[1:])]; abeam(s*XM,0,YM[0],ends=(0,1)); abeam(s*XM,YM[-1],YF,ends=(1,0))
# ---------------- walls. each is built to starboard and mirrored
def both(F,f): f(F); f(mir(F))
def wall(F,a,b,holes=(),arches=()):
    """plaster from a to b; holes are square, arches a list of (centre, half width, foot, head)"""
    e=sorted([(c-w-.35,c+w+.35,(c,w,z0,z1)) for c,w,z0,z1 in arches]); u=a
    for p,q,A in e: P=arch(A[0],A[2],A[1],A[3]-A[2]-A[1],16); wallr('wall',F,u,p,0,HC,holes) if p>u+.01 else None; around('wall',F,P,p,q,0,HC,0); u=q
    wallr('wall',F,u,b,0,HC,holes)
def hull(F):   # u runs aft to forward along the side: leaded lights, shell niches, fluted pilasters (1911 colour plate)
    pass
def windows(F,cs,w=.86): return [(c-w,c+w,3.05,8.55) for c in cs]
def side(F):
    # the straight lengths
    W1=[3.6,5.7]; W2=[33.6,35.7]; 
    for a,b,ws,nn,fl in((0,8.5,W1,[],[.6,7.9]),(30.5,39.3,W2,[],[31.2,38.4]),(39.7,75.3,[46.4,48.5,56.5,58.6,66.4,68.5],[52.5,62.5],[44.2,50.1,54.9,60.2,64.8,70.8]),(75.7,87.5,[81.2,83.3],[],[76.6,86.6]),(108.5,YF,[110.4,112.4],[],[109.0])):
        H=windows(F,ws); wallr('wall',F,a,b,0,HC,H); dado(F,a,b); corn(F,a,b); [win(F,h[0],h[1]) for h in H]; [shellu(F,c,1.45,shelf=True) for c in nn]; [flute(F,c,.36) for c in fl]
    for y0,y1 in((8.5,30.5),(87.5,108.5)):   # shallow bow windows
        DP=1.4; T=[(XH,y0),(XH,y0+4.9),(XH+DP,y0+8.2),(XH+DP,y1-8.2),(XH,y1-4.9),(XH,y1)]   # shell niche, canted light, broad middle light, canted light, niche
        for k in range(5):
            G,L=F_(T[k],T[k+1]); G=(mir(G) if F(0,0,0)[0]<0 else G); gl=k in(1,2,3); H=[(.50,L-.50,3.05,8.55)] if gl else []
            if k==2: H=[(.50,L/2-.12,3.05,8.55),(L/2+.12,L-.50,3.05,8.55)] if L>6 else H
            wallr('wall',G,0,L,0,HC,H); dado(G,0,L); corn(G,0,L); [win(G,h[0],h[1]) for h in H]; (shellu(G,L/2,1.5,shelf=True) if not gl else None); (flute(G,L if k==0 else 0,.27) if k in(0,4) else None); (flute(G,0,.27),flute(G,L,.27)) if k==2 else None
F,_=F_((XH,0),(XH,YF)); both(F,side)
def lit(F,a,b,z=5.8,e=11):   # soft light behind the leaded glass, as fitted between the double sidelights
    c=(a+b)/2; lamp(*F(c,z,-.02+.35),e*(b-a)/1.7,(.95,.97,.86),1.5,'AREA',h=4.8,to=F(c,z-1.2,9))
for s in(-1,1):
    for y in(4.6,34.6,47.4,57.5,67.4,82.2,111.4): lamp(s*(XH-.4),y,5.8,30,(.95,.97,.86),3.4,'AREA',h=4.8,to=(s*(XH-9),y,4.4))
    for m in(19.5,98.): lamp(s*(XH+.3),m,5.8,95,(.95,.97,.86),13,'AREA',h=4.8,to=(s*(XH-9),m,4.4))
def screen(p,q,ars,fl,sh=()):   # partition with arched leaded lights, both faces
    def f(F0):
        L=math.hypot(q[0]-p[0],q[1]-p[1])
        for sd in(1,-1):
            F=lambda u,v,d,sd=sd:F0(u,v,sd*(.22+d)); A=[(c,1.05,3.0,8.3) for c in ars]; wall(F,0,L,arches=A); dado(F,0,L); corn(F,0,L); [ring('mould',F,arch(c,z0,w,z1-z0-w,16),FR) for c,w,z0,z1 in A]; [slab('mould',F,c-.12,c+.12,z1-.02,z1+.4,0,.2) for c,w,z0,z1 in A]; [flute(F,c,.30) for c in fl]; [shellu(F,c,1.4) for c in sh]
            [poly('lead1',F,arch(c,z0,w,z1-z0-w,16),-.12,uvf=lambda u,v:((u-c+w)/(2*w),(v-z0)/(z1-z0))) for c,w,z0,z1 in A]
    both(F_(p,q)[0],f)
for y0,y1,yc in((30.9,48.1,39.5),(66.5,83.5,75.5)): screen((XM,y0),(XM,y1),[2.2,5.2,11.9,14.9] if y0<50 else [2.2,5.2,11.9,14.9],[.4,3.7,6.9,10.2,13.4,16.7]); screen((XM+.3,yc),(XH,yc),[2.4,5.4,11.9],[.7,3.9,6.9,10.3,13.5],[8.6])
# after wall: on each side one pair of swing doors to the serving passage, next to the casing. Olympic had a second pair further out; Titanic's plan has tables there instead
for s in(-1,1):
    endwall(lambda u,v,d,s=s:(s*u,d,v),s,0.,XH+1.4,False,6.62,'swp'); B_=lambda u,v,d,s=s:(s*u,-.06-d,v)   # and the back of the wall beside the doors, for those who come from the passage
    [rect('mould',B_,p,q,0,7.4) for p,q in((XD[s]-DW/2-1.0,XD[s]-DW/2),(XD[s]+DW/2,XD[s]+DW/2+1.0))]; rect('mould',B_,XD[s]-DW/2-1.0,XD[s]+DW/2+1.0,6.62,7.4)
# forward wall: glazed arches and grilled doors onto the reception room
for s in(-1,1): endwall(lambda u,v,d,s=s:(s*u,YF-d,v),s,YF,XH+1.4)
doorleaf('swr',DW/2-.03,DH-.03); doorleaf('swp',DW/2-.03,6.59,True)
# ---------------- the casings
def flank(F,L):
    rect('wall',F,0,L,0,HC); dado(F,0,L); corn(F,0,L); n=round(L/5.8); w=L/n
    for k in range(n): c=(k+.5)*w; shellu(F,c,1.5) if k%2==0 else panel(F,c-w/2+.6,c+w/2-.6); (flute(F,k*w,.33) if k else None)
both(lambda u,v,d:(CB+d,u,v),lambda F:flank(F,YA)); both(lambda u,v,d:(CB+d,YF-u,v),lambda F:flank(F,YF-YB))
for F in(lambda u,v,d:(CB-u,YA+d,v),lambda u,v,d:(-CB+u,YB-d,v)): rect('oak',F,-XN+CB-.1,CB+XN+.1,8.85,HC,-.02,sc=(3.,3.)); oakface(F,2*CB,piano=F(0,0,0)[1]>50)
F=lambda u,v,d:(CB-u,YA+d,v); c=CB; slab('oak',F,c-3.4,c+3.4,.3,2.95,0,1.7); slab('oakc',F,c-3.5,c+3.5,2.95,3.1,0,1.85); [ring('oakc',lambda u,v,d:F(u,v,1.7+d),R(c-3.4+k*1.36+.1,c-3.4+(k+1)*1.36-.1,.5,2.75),PN) for k in range(5)]
for u,k in((-2.6,1.),(-1.5,.8),(1.5,.8),(2.6,1.)): lathe('silver',[(0,0),(.26*k,.0),(.10*k,.08),(.08*k,.4),(.34*k,.62),(.40*k,.9*k),(.30*k,1.05*k),(0,1.1*k)],F(c+u,3.1,.9),16)
flowers(*F(c,0,.9)[:2],False,2.0,3.1)
# the reception room itself is seen through the glass. here only its lamplight, for the test of light in this room
[lamp(s*x,YF+.5,5.7,e,(1,.86,.68),w,'AREA',h=5.2,to=(s*x,YF-9,3.6)) for s in(-1,1) for x,w,e in((21.5,7.2,26),(31.3,7.6,26))]
AVOID[0]=lambda x,y:abs(x)>XH-.2 or YF-.3<y<YF+.3 or any(math.hypot(abs(x)-XM,y-b)<.7 for b in YM) or abs(x)>XM and(abs(y-39.5)<.4 or abs(y-75.5)<.4)
[palm(s*x,y,6.6) for s in(-1,1) for x,y in((42.9,41.4),(42.9,73.6))]
for s in(-1,1):
    G=lambda u,v,d,s=s:(s*(XH-d),u,v)
    for y in(11.2,27.7,90.,105.8): sideb(lambda u,v,d,s=s:(s*(XH-.05-d),u,v),y,1.7,2.9,1.0)
    for y in(39.5,75.2): sideb(lambda u,v,d,s=s:(s*(XM-.28-d),u,v),y,1.2,2.9,1.1)
lamps(56)
# ---------------- tables, by the plan
tables(); items=seatplan()
furnish(items,3.); finish_furniture(); print('SEATS',len(INST['chair']),'TABLES',len(items))
# backing so nothing leaks in
[box('dark',s*(XH+2.2),s*(XH+2.6),0,YF,-.5,HC+1) for s in(-1,1)]; add('dark',[(-XH-2.4,0,HC+.4),(XH+2.4,0,HC+.4),(XH+2.4,YF,HC+.4),(-XH-2.4,YF,HC+.4)],[(0,1,2,3),(3,2,1,0)],[[(0,0)]*4]*2)
eyes=[(s*x,y,z) for s in(-1,1) for x in(13.6,26.6,33.6,41.) for y in(3.,16.,28.,37.,44.,52.5,62.,71.,79.,88.,100.,111.) for z in(3.7,7.)]+[(x,y,z) for x in(-5.5,0,5.5) for y in(33.5,43.,52.,63.,74.,86.5) for z in(3.8,7.)]
VIEWS=dict(photo=((-9.5,30.6,5.3),(10.1,76.6,4.9),74),nave=((0,31.5,5.4),(0,70,4.6),84),aisle=((14.,4,5.4),(24,60,4.6),82),bay=((33.6,31,5.4),(44,14,4.9),84),oak=((3.,79.,5.4),(-1.,91,5.),78),chairs=((5.6,55.5,4.4),(1.,60.4,2.4),62),fwd=((22,97,5.4),(27,114,4.8),84),aft=((-3,46,5.4),(1,29,4.6),80))
DOORWAYS=[dict(c=[s*XD[s],0,0],u=[1,0],n=[0,1],w=5.4 if s<0 else 5.,h=6.62,to='deckD',k='door') for s in(-1,1)]+[dict(c=[s*XD[s],YF,0],u=[1,0],n=[0,-1],w=DW,h=DH,to='recep',k='door') for s in(-1,1)]+[dict(c=[s*x,YF,2.76],u=[1,0],n=[0,-1],w=2*AW+.3,h=5.6,to='recep',k='open') for s in(-1,1) for x in FA]   # this room's own frame. the deck builder has the same in ship feet in plans/old_rooms.json
if __name__=='__main__': finish('saloon',eyes,VIEWS,[(5.6,48,5.),(-13.6,70,5.),(13.6,100,5.)],lambda:None,sky=((.02,.02,.02),.0),res=3072,exposure=2.1,sharp=30)

doorways('saloon',DOORWAYS)
