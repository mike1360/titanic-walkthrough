"""The working side of the ship: crew rooms, the working passage, lavatories, stores, cold rooms, pantries, offices, hospital. Finishes c_*, pieces, and helpers the deck builder may call.
Sources and guesses: research/rooms/furn_service.md. Textures: tex_fc.py. All names of materials start fc_."""
from furn import *
from geo import tube as geo_tube
# ================= materials
def hx(s): return tuple(round(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92,4) for c in(int(s[i:i+2],16)/255 for i in(1,3,5)))
def _m(n,c=(.5,.5,.5),r=.5,m=0,k='paint',cut=None,sharp=None,**a):
    w=dict(k=k)
    if cut: w['cut']=cut
    if sharp: w['sharp']=sharp
    mat('fc_'+n,hx(c) if isinstance(c,str) else c,r,m,web=w,**a)
STEEL=(.79,.76,.69)
_m('steel',STEEL,.36,tex='fc_steel.jpg',nrm='fc_steel_n.png',ns=.9,lm=True,bakecol=STEEL); _m('plate',STEEL,.36,tex='fc_steel.jpg',nrm='fc_steel_n.png',ns=.9,bakecol=STEEL); _m('white',STEEL,.36); _m('join',hx('#ECE8DD'),.34)
_m('wall',(.74,.72,.66),.34,tex='c_white.jpg',nrm='c_enamel_n.png',ns=.2,lm=True,bakecol=(.71,.70,.67)); _m('deckh',STEEL,.42,tex='fc_steel.jpg',nrm='fc_steel_n.png',ns=.9,lm=True,bakecol=STEEL)
_m('comp',(.215,.064,.041),.42,tex='fc_comp.jpg',lm=True,k='stone',bakecol=(.215,.064,.041)); _m('cove',(.19,.058,.037),.42,k='stone')
_m('pine',(.55,.36,.18),.24,tex='fc_pine.jpg',nrm='fc_pine_n.png',ns=.8,lm=True,k='varnish',bakecol=(.55,.36,.18)); _m('pinep',(.55,.36,.18),.24,tex='fc_pine.jpg',nrm='fc_pine_n.png',ns=.8,k='varnish',bakecol=(.55,.36,.18)); _m('pinet',(.53,.345,.17),.26,k='varnish')
_m('boards',(.53,.345,.17),.5,tex='fc_pine.jpg',nrm='fc_pine_n.png',ns=.6,lm=True,k='wood',bakecol=(.53,.345,.17)); _m('deal',(.62,.47,.27),.62,tex='fc_deal.jpg',k='wood',bakecol=(.62,.47,.27)); _m('mah',(.135,.028,.011),.24,tex=next((f for f in('rd_mahog.jpg','of_mahog.jpg','sm_mahog.jpg') if os.path.exists(os.path.join(HERE,'tex',f))),None),k='varnish',bakecol=(.135,.028,.011))
_m('wpine',(.70,.585,.415),.55,tex='fc_wpine.jpg',nrm='fc_pine_n.png',ns=.7,lm=True,k='wood',bakecol=(.70,.585,.415)); _m('wpinep',(.70,.585,.415),.55,tex='fc_wpine.jpg',nrm='fc_pine_n.png',ns=.7,k='wood',bakecol=(.70,.585,.415)); _m('wboards',(.62,.51,.36),.62,tex='fc_wpine.jpg',nrm='fc_pine_n.png',ns=.7,lm=True,k='wood',bakecol=(.62,.51,.36))   # The Shipbuilder 1911, p. 156: cold rooms lined with white pine boards
_m('tile',(.80,.78,.72),.12,tex='fc_tile.jpg',nrm='b_brick_n.png',ns=.45,lm=True,k='glaze',bakecol=(.80,.78,.72)); _m('rib',(.17,.066,.043),.5,tex='fc_rib.jpg',nrm='fc_rib_n.png',ns=.7,lm=True,k='stone',bakecol=(.17,.066,.043)); _m('oct',(.58,.53,.43),.30,tex='fc_oct.jpg',lm=True,k='stone',bakecol=(.58,.53,.43)); _m('lino',(.224,.046,.014),.36,tex='c_lino.jpg',lm=True,k='stone',bakecol=(.163,.046,.022))
_m('galv','#AEB1AF',.40,.7,'metal'); _m('nick','#C2C0B8',.16,1.,'metal'); _m('brass',(.62,.42,.17),.26,1.,'metal'); _m('iron','#2B2723',.55,.3,'iron'); _m('black','#242424',.42,.2,'iron'); _m('bright','#A8A9A6',.26,.95,'metal'); _m('copper','#A8633C',.24,1.,'metal'); _m('silver','#C7C6C0',.18,1.,'metal'); _m('zinc','#A9ABA8',.34,.7,'metal'); _m('wt','#4B4D4C',.42,.15,'paint'); _m('grey','#8E918B',.38,0,'paint'); _m('green','#26382F',.34,0,'enamel')
_m('china','#F2F0EA',.09,0,'glaze'); _m('enam','#F1EEE6',.13,0,'enamel'); _m('marb',(.70,.665,.625),.16,tex='c_marble.jpg',k='stone',bakecol=(.70,.665,.625)); _m('slate','#3C4144',.30,0,'stone'); _m('dark',(.013,.011,.010),.7); _m('rub',(.022,.021,.020),.5,0,'cloth'); _m('porc','#E4DFD0',.2,0,'glaze')
_m('linen',(.74,.72,.67),.9,tex='c_linen.jpg',nrm='c_linen_n.png',ns=.6,k='linen',bakecol=(.75,.74,.70)); _m('blank','#7C7A74',.95,0,'cloth'); _m('lea',(.028,.022,.019),.40,0,'cloth',nrm='s_leather_n.png',ns=.35); _m('canv',(.52,.47,.36),.9,0,'canvas'); _m('rope',(.40,.29,.16),.95,0,'canvas'); _m('sack',(.40,.28,.15),.95,0,'canvas'); _m('oil',(.022,.024,.028),.35,0,'cloth'); _m('serge',(.018,.022,.036),.95,0,'cloth')
_m('glass',(.55,.62,.58),.06,0,'glass'); _m('bott',(.010,.026,.014),.07,0,'glass'); _m('amber',(.13,.045,.010),.07,0,'glass'); _m('mirr',(.62,.64,.64),.03,1.,'mirror'); _m('paper',(.80,.77,.68),.85,0,'linen'); _m('red',(.33,.028,.018),.34); _m('coal',(.018,.018,.019),.6,0,'iron'); _m('meat',(.155,.030,.022),.46,0,'stone'); _m('straw',(.52,.40,.17),.9,0,'canvas'); _m('gold',(.66,.46,.16),.35,1.,'metal'); _m('frost',(.66,.70,.70),.30,0,'glass')
_m('signs',(.57,.53,.48),.32,tex='fc_signs.jpg',k='enamel',bakecol=(.70,.68,.62)); _m('goods',(.46,.32,.18),.6,tex='fc_goods.jpg',k='wood',bakecol=(.46,.32,.18)); _m('folds',(.5,.49,.45),.9,tex='fc_folds.jpg',k='linen',bakecol=(.60,.58,.53)); _m('mesh',(.6,.59,.55),.45,tex='fc_mesh.png',alpha=True,two=True)
mat('fc_bulbw',(1.,.82,.58),.3,emit=4.5); mat('fc_bulbc',(1.,.78,.48),.3,emit=9.)
REP={}   # every floor and ceiling texture here covers 4 ft by 4 ft, the usual size
WARM=(1.,.79,.56)
def slab(m,F,u0,u1,v0,v1,d0,d1,**k):
    """raised board, as in kit.py, with its edges facing outwards by construction"""
    rect(m,F,u0,u1,v0,v1,d1,**k)
    for a,b in(((u0,v1),(u0,v0)),((u1,v0),(u1,v1)),((u0,v0),(u1,v0)),((u1,v1),(u0,v1))): l=math.hypot(b[0]-a[0],b[1]-a[1]); quad(m,[F(*a,d0),F(*b,d0),F(*b,d1),F(*a,d1)],[(0,0),(l/4,0),(l/4,abs(d1-d0)/2),(0,abs(d1-d0)/2)])
def tube(m,pts,r,seg=6,cap=True):
    """as in geo.py, with end caps that face outwards by construction"""
    P=np.asarray(pts,float); geo_tube(m,P,r,seg,cap=False)
    if cap:
        a=ACC[(GRP[0],m)]; G=a['v'][-1].reshape(len(P),seg+1,3)
        for k,q in((0,-1),(-1,1)): add(m,G[k][:seg],[tuple(range(seg))[::q]],[[(0,0)]*seg])
def finish_(name,fn,**k):
    """register a wall finish whose faces are all drawn the right way round, so the ray voting leaves them alone"""
    def w(F,L,H,holes): c=CID[0]; fn(F,L,H,holes); KEEP.update(range(c,CID[0]))
    o=k.get('ceiling')
    def ce(*a): c=CID[0]; o(*a); KEEP.update(range(c,CID[0]))
    k['ceiling']=ce if o else None; style(name,w,**k)
# ================= small helpers. F(u,v,d): along, up, out of the wall
def hand(F):
    """1 if u grows to the right of someone facing F, -1 if to the left"""
    a=np.array(F(0,0,0),float); e=[np.array(F(*q),float)-a for q in((1,0,0),(0,1,0),(0,0,1))]; return 1 if np.dot(np.cross(e[0],e[1]),e[2])>0 else -1
def pic(m,F,u0,u1,v0,v1,d,px,S=1024.,turn=0):
    """part of an atlas (x0,y0,x1,y1 in pixels from the top left), the right way round for whoever faces F"""
    a,b,c,e=px[0]/S,px[2]/S,1-px[3]/S,1-px[1]/S; a,b=(a,b) if hand(F)>0 else (b,a); q=[(a,c),(b,c),(b,e),(a,e)]; quad(m,[F(*p,d) for p in R(u0,u1,v0,v1)],q[turn:]+q[:turn])
def rr(a,b,c,e,r,n=2):
    """rectangle with rounded corners, counter-clockwise from the bottom left"""
    P=[]
    for cx,cy,t in((a+r,c+r,180),(b-r,c+r,270),(b-r,e-r,0),(a+r,e-r,90)): P+=[(cx+r*math.cos(math.radians(t+90*k/n)),cy+r*math.sin(math.radians(t+90*k/n))) for k in range(n+1)]
    return P
def oval(cx,cy,a,b,n=16,p=2.): return [(cx+a*abs(math.cos(t))**(2/p)*np.sign(math.cos(t)),cy+b*abs(math.sin(t))**(2/p)*np.sign(math.sin(t))) for t in np.linspace(0,2*np.pi,n+1)[:-1]]
def bead(m,F,P,w=.05,h=.03): ring(m,F,P,[(0,0),(w*.5,h),(w,0)])
def plate(m,F,P,d0,d1,sc=(4,2)):
    """a flat shape with thickness"""
    poly(m,F,P,d1,sc); Q=P+P[:1]; l=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(Q,Q[1:])])]; grid(m,[[F(*p,d) for d in(d0,d1)] for p in Q],[[(t/sc[0],0),(t/sc[0],abs(d1-d0)/sc[1])] for t in l])
def sunk(m,F,a,b,c,e,r=.09,dep=.04,w=.035,n=2,mp=None,sc=(4,2)):
    """fills a rectangular opening in framing with a sunk panel that has rounded corners"""
    P=rr(a,b,c,e,r,n); f=lambda q:(q[0]/sc[0],q[1]/sc[1])
    for k,(cx,cy) in enumerate(((a,c),(b,c),(b,e),(a,e))): Q=[(cx,cy)]+P[k*(n+1):(k+1)*(n+1)]; add(m,[F(*q,0) for q in Q],[(0,i+2,i+1) for i in range(n)],[[f(Q[0]),f(Q[i+2]),f(Q[i+1])] for i in range(n)])
    ring(m,F,P,[(0,0),(w,-dep)]); poly(mp or m,F,rr(a+w,b-w,c+w,e-w,max(r-w,.02),n),-dep,sc)
def strips(m,F,u0,u1,v0,v1,holes,d=0.,sc=(4,2)):
    """framing left round openings: like wallr with the fewest pieces when the openings stand one above the other"""
    x=v0
    for a,b,c,e in sorted(holes,key=lambda h:h[2]):
        if c-x>1e-4: rect(m,F,u0,u1,x,c,d,sc=sc)
        rect(m,F,u0,a,c,e,d,sc=sc); rect(m,F,b,u1,c,e,d,sc=sc); x=e
    if v1-x>1e-4: rect(m,F,u0,u1,x,v1,d,sc=sc)
def mould(m,F,runs_,prof,sc=(4,2),caps=False):
    """a moulding along u: prof (d,v)"""
    if prof[-1][1]<prof[0][1]: prof=prof[::-1]
    s=np.r_[0,np.cumsum([math.dist(p,q) for p,q in zip(prof,prof[1:])])]
    for a,b in runs_:
        if b-a<.02: continue
        grid(m,[[F(u,v,d) for d,v in prof] for u in(a,b)],[[(u/sc[0],t/sc[1]) for t in s] for u in(a,b)])
        if caps:
            for u,q in((a,1),(b,-1)): p=prof[::q]; add(m,[F(u,v,d) for d,v in p],[tuple(range(len(p)))],[[(d/2,v/2) for d,v in p]])
def runs(L,holes,v0,v1,pad=0.,lo=.05):
    """stretches of wall 0..L where no opening comes between heights v0 and v1"""
    o=[]; x=0.
    for a,b in sorted((h[0]-pad,h[1]+pad) for h in holes if h[2]<v1 and h[3]>v0):
        if a-x>lo: o.append((x,a))
        x=max(x,b)
    if L-x>lo: o.append((x,L))
    return o
def flange(F,u0,u1,v0,v1,d=.035,m='fc_plate',d0=0.,edges=True):
    """flat bar 3 in wide with a row of rivets along its middle"""
    w,h=u1-u0,v1-v0; o=round(u0*.7+v0*.3,2)%1; q=[(0,o),(.0625,o),(.0625,o+h/4),(0,o+h/4)] if h>=w else [(0,o),(0,o+w/4),(.0625,o+w/4),(.0625,o)]; quad(m,[F(*p,d) for p in R(u0,u1,v0,v1)],q)
    if edges:
        for a,b in((((u0,v1),(u0,v0)),((u1,v0),(u1,v1))) if h>=w else (((u0,v0),(u1,v0)),((u1,v1),(u0,v1)))): quad('fc_white',[F(*a,d0),F(*b,d0),F(*b,d),F(*a,d)],[(0,0)]*4)
def caps(m,F,pts,r=.055,h=.035,d=0.,n=6):
    """bolt or rivet heads: six sides and a small flat top"""
    for u,v in pts:
        P=[(math.cos(a),math.sin(a)) for a in np.linspace(0,2*np.pi,n+1)[:-1]]; V=[F(u+x*r,v+y*r,d) for x,y in P]+[F(u+x*r*.55,v+y*r*.55,d+h) for x,y in P]; q=hand(F); KEEP.add(CID[0]); f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[tuple(range(n,2*n))]; add(m,V,f if q>0 else [x[::-1] for x in f],[[(0,0)]*len(x) for x in f])
def fil(pts,R_=.3,k=3):
    """round off the corners of a line of points"""
    P=[np.array(p,float) for p in pts]; o=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        u,v=a-b,c-b; lu,lv=np.linalg.norm(u),np.linalg.norm(v); r=min(R_,lu*.48,lv*.48); p,q=b+u/lu*r,b+v/lv*r
        for t in np.linspace(0,1,k+1): o.append(p*(1-t)**2+b*2*t*(1-t)+q*t*t)
    return np.array(o+[P[-1]])
def loft(m,rows,flip=False,uv=None): grid(m,rows,uv or [[(i*.05,j*.05) for j in range(len(rows[0]))] for i in range(len(rows))],flip=flip)
def shell(m,secs,n=24,uv=None):
    """a hollow or solid form from oval sections (cx,cy,z,a,b,p)"""
    loft(m,[[(x,y,z) for x,y in (lambda q:q+q[:1])(oval(cx,cy,a,b,n,p))] for cx,cy,z,a,b,p in secs],uv=uv)
def fpipe(m,F,pts,r,seg=8,R_=.3,k=3): tube(m,[F(*p) for p in(fil(pts,R_,k) if len(pts)>2 else pts)],r,seg,cap=False)
def out(F): a=np.array(F(0,0,0),float); return np.array(F(0,0,1),float)-a
# ================= openings
def stad(u,v,a,b,n=24):
    """outline of a sidelight as deckkit.py cuts it: round, or oblong with round ends"""
    k=max(0.,b-a); return [(u+a*math.cos(q),v+a*math.sin(q)+(k if q<=math.pi+1e-6 else -k)) for q in np.linspace(0,2*np.pi,n+1)[:-1]]
def port(F,h,m='fc_white',rim='fc_galv',n=24):
    """sidelight: the plate cut to its outline, the frame, the hinged ring with its lug and two dogs. The tunnel and the glass are the deck builder's"""
    a,b,c,e=h[:4]; u,v=(a+b)/2,(c+e)/2; ra,rb=(b-a)/2,(e-c)/2; P=stad(u,v,ra,rb,n); k=n//4; f=lambda q:(q[0]/4,q[1]/2)
    for i,(x,y) in enumerate(((b,e),(a,e),(a,c),(b,c))): Q=[(x,y)]+[P[(i*k+j)%n] for j in range(k+1)]; add(m,[F(*q,0) for q in Q],[(0,j+2,j+1) for j in range(k)],[[f(Q[0]),f(Q[j+2]),f(Q[j+1])] for j in range(k)])
    ring(m,F,stad(u,v,ra+.15,rb+.15,n),[(0,0),(.02,.045),(.12,.045)]); ring(rim,F,stad(u,v,ra+.035,rb+.035,n),[(0,.045),(.02,.10),(.11,.10),(.15,.0),(.15,-.10)])
    for t in(200,-20): t=math.radians(t); x,y=u+math.cos(t)*(ra+.07),v+math.sin(t)*(rb+.07); tube(rim,[F(x,y,.04),F(x,y,.19)],.022,5); tube(rim,[F(x-.075,y+.02,.165),F(x+.075,y-.02,.165)],.018,4)
    slab(rim,F,u-.10,u+.10,v+rb+.02,v+rb+.12,0,.12)
def framed(F,h,m='fc_white',w=.24,d=.075,sill=True):
    """plain square surround of a door or window with its lining"""
    a,b,c,e=h[:4]; lo=0. if c<.3 else c-w
    for x0,x1 in((a-w,a),(b,b+w)): slab(m,F,x0,x1,lo,e+w,0,d)
    slab(m,F,a,b,e,e+w,0,d); jamb(m,F,a,b,c,e,-.18,d)
    if c>.3: slab(m,F,a,b,c-w,c,0,d); slab(m,F,a-w-.05,b+w+.05,c-.06,c+.02,0,.2) if sill else 0; jamb(m,F,a,b,c,e,-.4,0,True)
def coaming(F,h,bolts=False):
    """steel frame of an opening: a flat bar with rivets, or for the way through a bulkhead a plate with bolts every 8 in as on Olympic's E Deck"""
    a,b,c,e=h[:4]; w=.36 if bolts else .25; q=.05 if bolts else .035; J='fc_white'
    if bolts:
        for x0,x1,v0,v1 in((a-w,a,0,e+w),(b,b+w,0,e+w),(a,b,e,e+w)): slab(J,F,x0,x1,v0,v1,0,q)
        caps('fc_white',F,[(x,v) for x in(a-w*.55,b+w*.55) for v in np.arange(.45,e+.05,.67)]+[(x,e+w*.5) for x in np.linspace(a-w*.55,b+w*.55,max(4,int((b-a+w)/.55)+1))],.052,.040,q)
    else: flange(F,a-w,a,0,e+w,q); flange(F,b,b+w,0,e+w,q); flange(F,a,b,e,e+w,q)
    jamb(J,F,a,b,c,e,-.18,q+.02)
    for x0,x1 in((a-.045,a),(b,b+.045)): slab(J,F,x0,x1,0,e+.045,q,q+.07)
    slab(J,F,a,b,e,e+.045,q,q+.07)
def openings(F,holes,steel=True):
    for h in holes:
        k=h[4] if len(h)>4 else 'door'
        if k=='port': port(F,h)
        elif k=='grille': framed(F,h,w=.12,d=.05,sill=False); [quad('fc_white',[F(h[0],v,-.10),F(h[1],v,-.10),F(h[1],v+.10,.0),F(h[0],v+.10,.0)],[(0,0)]*4) for v in np.arange(h[2]+.03,h[3]-.08,.13)]
        elif k=='window' or not steel: framed(F,h)
        else: coaming(F,h,k=='arch')
# ================= steel walls
def lines(L,holes,pitch,edge=.30):
    """where the stiffeners go: either side of every light, never behind a door frame, equal bays between"""
    S=[]; x=0.; B=sorted((h[0]-edge-(.06 if h[2]>.3 else 0),h[1]+edge+(.06 if h[2]>.3 else 0),h[2]>.3) for h in holes)
    for a,b,q in B+[(L,L,False)]:
        w=a-x
        if w>1.: n=max(1,round(w/pitch)); S+=[x+w*k/n for k in range(1,n)]
        if q: S+=[a,b]
        x=max(x,b)
    o=[]
    for s in sorted(S):
        if .35<s<L-.35 and (not o or s-o[-1]>.7) and not any(h[0]-.2<s<h[1]+.2 for h in holes): o.append(s)
    return o
def bays(m,F,L,H,holes,S):
    """the plating: one flat piece for each bay, rivets at its left edge"""
    X=sorted({0.,L,*S,*[h[1] for h in holes if h[2]<=.3 and h[1]<L-.05]})
    for a,b in zip(X,X[1:]):
        us=sorted({a,b,*[min(max(x,a),b) for h in holes for x in h[:2]]}); vs=sorted({0.,H,*[min(max(x,0),H) for h in holes if h[0]<b and h[1]>a for x in h[2:4]]})
        for p,q in zip(us,us[1:]):
            for c,e in zip(vs,vs[1:]):
                if not any(h[0]<(p+q)/2<h[1] and h[2]<(c+e)/2<h[3] for h in holes): rect(m,F,p,q,c,e,0,uv=((p-a)/4,(q-a)/4,c/4,e/4))
def stiff(F,u,v0,v1,w=.27,lip=.12,knee=.55):
    """a stiffening bar standing out from the plate, with a knee under the deck"""
    t=.018; J='fc_white'; Z=[(0,0)]*4; quad(J,[F(u-t,v1,0),F(u-t,v0,0),F(u-t,v0,w),F(u-t,v1,w)],Z); quad(J,[F(u+t,v0,0),F(u+t,v1,0),F(u+t,v1,w),F(u+t,v0,w)],Z); quad(J,[F(u-t,v0,w),F(u+lip,v0,w),F(u+lip,v1,w),F(u-t,v1,w)],Z); quad(J,[F(u+t,v0,w-.03),F(u+t,v1,w-.03),F(u+lip,v1,w-.03),F(u+lip,v0,w-.03)],Z)
    if knee:
        k=knee; A=[(v1,w),(v1-k*1.25,w),(v1,w+k)]; add(J,[F(u-t,*p) for p in A],[(0,1,2)],[Z[:3]]); add(J,[F(u+t,*p) for p in A],[(2,1,0)],[Z[:3]]); quad(J,[F(u-t,v1-k*1.25,w),F(u+t,v1-k*1.25,w),F(u+t,v1,w+k),F(u-t,v1,w+k)],Z)
def cove(F,L,holes,m='fc_cove',h=.34,d=.13): mould(m,F,runs(L,holes,0,.3,.25),[(.012,h),(.03,.10),(d,0.)])
def clip(m,F,u,v,r,d,w=.07):
    """saddle over a pipe that runs along u"""
    grid(m,[[F(u+s,v+y,z) for y,z in((-r*2.1,.0),(-r*1.15,.012),(-r*.8,d+r*.85),(r*.8,d+r*.85),(r*1.15,.012),(r*2.1,.0))] for s in(-w/2,w/2)],[[(0,0)]*6]*2)
def head(holes,least=6.3): return max([h[3] for h in holes if h[2]<.3]+[least])
def switch(F,u,v,top,m='fc_white'):
    """brass-covered switch on a block, its tube coming down from above"""
    slab('fc_mah',F,u-.14,u+.14,v-.17,v+.17,0,.05); lathe_on('fc_brass',F,u,v,.05,[(.105,0),(.10,.03),(.05,.055),(.0,.06)],10); tube('fc_brass',[F(u,v,.10),F(u,v+.035,.165)],.016,5); tube(m,[F(u,v+.17,.035),F(u,top,.035)],.026,5,cap=False)
def lathe_on(m,F,u,v,d,prof,seg=10):
    """turned shape standing out from a wall: prof (radius, height off the wall)"""
    grid(m,[[F(u+r*math.cos(a),v+r*math.sin(a),d+z) for r,z in prof] for a in np.linspace(0,2*np.pi,seg+1)],[[(0,0)]*len(prof)]*(seg+1))
def w_steel(F,L,H,holes,pitch=2.75,pipes=True,base='fc_steel',skirt=True,web=.27,knee=.55,ex=True):
    """white painted steel plating with stiffeners, rivets, a tube for the wires and two pipes"""
    if L<1.: wallr(base,F,0,L,0,H,[h[:4] for h in holes],0,uv=None,sc=(4,4),off=(.3,0)); skirt and cove(F,L,holes); openings(F,holes); return
    S=lines(L,holes,pitch); bays(base,F,L,H,holes,S); [stiff(F,s,0.,H,web,knee=knee) for s in S]; flange(F,0,L,H-.25,H,.03,edges=False); quad('fc_white',[F(0,H-.25,0),F(L,H-.25,0),F(L,H-.25,.03),F(0,H-.25,.03)],[(0,0)]*4); skirt and cove(F,L,holes); openings(F,holes)
    v=max(H-1.12,head(holes)+.52)
    if pipes and L>2.2 and v<H-.38:
        d=web+.13 if S else .16; fpipe('fc_white',F,[(0,v,d),(L,v,d)],.095); fpipe('fc_white',F,[(0,v+.23,d-.03),(L,v+.23,d-.03)],.05,6)
        for s in S[::2] or [L/2]: slab('fc_white',F,s-.03,s+.03,v-.13,v+.33,d-.01,d+.105)
    vt=min(v+.42,H-.30); fpipe('fc_white',F,[(0,vt,.035),(L,vt,.035)],.028,5); [clip('fc_white',F,u,vt,.028,.035) for u in np.arange(1.1,L-.3,3.)]
    if ex:
        for h in holes:
            if len(h)>4 and h[4]=='door':
                u=h[0]-.62 if h[0]>1.1 else h[1]+.62
                if .3<u<L-.3 and not any(q[0]-.2<u<q[1]+.2 for q in holes) and not any(abs(s-u)<.22 for s in S): switch(F,u,4.55,vt)
finish_('c_steel',w_steel,floor='fc_comp',ceil='fc_deckh',ceiling=None,beams=dict(depth=.75,mat='fc_white'),lamp='lamp_c',bracket=None,door='door_c',set='mah')
# ================= lamps and doors
@piece('lamp_c',.42,.42,0,(),[(0,0,-.50,330,WARM,.12)],'Welch H1528, Olympic 1911: a cylindrical well glass in a wire guard under the deck',ceiling=True)
def _():
    lathe('fc_white',[(.0,0),(.19,0),(.19,-.05),(.135,-.09),(.125,-.21),(.0,-.21)],(0,0,0),10); lathe('fc_bulbw',[(.098,-.20),(.104,-.44),(.098,-.60),(.058,-.705),(0,-.73)],(0,0,0),10)
    for k in range(5): a=k*2*np.pi/5; tube('fc_galv',[(r*math.cos(a),r*math.sin(a),z) for r,z in((.13,-.17),(.158,-.24),(.156,-.62),(.10,-.79),(0,-.835))],.0105,3,cap=False)
    for z in(-.24,-.44,-.62): lathe('fc_galv',[(.150,z-.012),(.170,z),(.150,z+.012)],(0,0,0),10)
@far('lamp_c')
def _(): lathe('fc_white',[(.19,0),(.15,-.08),(.12,-.21)],(0,0,0),6); lathe('fc_bulbw',[(.125,-.2),(.12,-.62),(0,-.76)],(0,0,0),6)
@piece('lamp_wg',.45,.7,0,body=(),zc=5.6,light=[(0,.40,5.92,240,WARM,.12)],src='the well glass of lamp_c (Welch H1528) on a bracket; that enclosed stairs had one on the wall is a guess')
def _():
    F=lambda u,v,d:(-u,d,v); y=.40
    lathe_on('fc_white',F,0,6.36,0,[(.165,0),(.16,.035),(.07,.06),(0,.06)],12); tube('fc_white',[(0,.04,6.36),(0,.20,6.40),(0,.33,6.40),(0,y,6.36),(0,y,6.28)],.032,6,cap=False)
    lathe('fc_white',[(.0,6.32),(.10,6.315),(.135,6.27),(.125,6.18),(.0,6.18)],(0,y,0),10); lathe('fc_bulbw',[(.092,6.19),(.098,5.97),(.092,5.83),(.054,5.735),(0,5.71)],(0,y,0),10)
    for k in range(5): a=k*2*np.pi/5; tube('fc_galv',[(r*math.cos(a),y+r*math.sin(a),z) for r,z in((.125,6.22),(.150,6.15),(.148,5.80),(.095,5.65),(0,5.61))],.0100,3,cap=False)
    for z in(6.15,5.97,5.80): lathe('fc_galv',[(.142,z-.011),(.161,z),(.142,z+.011)],(0,y,0),10)
@far('lamp_wg')
def _(): lathe('fc_white',[(.0,6.33),(.13,6.27),(.12,6.18)],(0,.40,0),6); lathe('fc_bulbw',[(.115,6.19),(.11,5.80),(0,5.66)],(0,.40,0),6)
@piece('lamp_g',.4,.4,0,(),[(0,0,-1.50,380,WARM,.12)],'Olympic\'s pantry, 1920: a white tube from the deck, a china holder, a bare globe',ceiling=True)
def _(): lathe('fc_white',[(0,0),(.17,0),(.16,-.03),(.03,-.07)],(0,0,0),10); tube('fc_white',[(0,0,-.03),(0,0,-1.12)],.032,7,cap=False); lathe('fc_porc',[(.032,-1.06),(.10,-1.08),(.115,-1.16),(.105,-1.22),(.062,-1.25),(.066,-1.34),(.05,-1.345)],(0,0,0),12); lathe('fc_bulbc',[(.046,-1.33),(.056,-1.38),(.095,-1.47),(.10,-1.54),(.078,-1.61),(.03,-1.65),(0,-1.655)],(0,0,0),12)
@far('lamp_g')
def _(): tube('fc_white',[(0,0,0),(0,0,-1.1)],.036,4,cap=False); lathe('fc_porc',[(.03,-1.06),(.11,-1.12),(.06,-1.34)],(0,0,0),6); lathe('fc_bulbc',[(.05,-1.32),(.10,-1.5),(0,-1.65)],(0,0,0),6)
DW,DT,Z0,Z1=2.4,.125,.05,6.50
def faces(t=DT):
    """both faces of a door leaf: the wall function, and where its lock edge lies"""
    return ((lambda u,v,d:(u,t/2+d,v),DW),(lambda u,v,d:(u,-t/2-d,v),DW))
def edges(m,t=DT,w=DW,z0=Z0,z1=Z1): box(m,0,w,-t/2,t/2,z0,z1,skip='-y,+y')
def knob(F,u,v,m='fc_brass',r=.072): lathe_on(m,F,u,v,0,[(.030,.0),(.026,.11),(r,.14),(r*.8,.19),(0,.205)],6)
def key(F,u,v): quad('fc_dark',[F(u-.014,v-.05,.016),F(u+.014,v-.05,.016),F(u+.014,v+.05,.016),F(u-.014,v+.05,.016)],[(0,0)]*4)
def lips(m,F,u0,u1,v0,v1,d0,d1):
    """a slat: its face and the two long edges"""
    quad(m,[F(u0,v0,d1),F(u1,v0,d1),F(u1,v1,d1),F(u0,v1,d1)],[(0,0)]*4)
    if v1-v0>=u1-u0: [quad(m,[F(u,a,d0),F(u,b,d0),F(u,b,d1),F(u,a,d1)],[(0,0)]*4) for u,a,b in((u0,v1,v0),(u1,v0,v1))]
    else: [quad(m,[F(a,v,d0),F(b,v,d0),F(b,v,d1),F(a,v,d1)],[(0,0)]*4) for v,a,b in((v0,u0,u1),(v1,u1,u0))]
@piece('door_c',2.4,.2,6.45,(),src='The crew-side door in the photograph of Olympic\'s E Deck: tall panel of upright slats, plain panel, small louvre at the foot')
def _():
    m='fc_join'; edges(m)
    for F,_l in faces():
        strips(m,F,0,DW,Z0,Z1,[(.42,1.98,3.42,6.05),(.42,1.98,1.12,2.72),(.62,1.78,.32,.84)]); sunk(m,F,.42,1.98,3.42,6.05,.13,.045,.03,mp='fc_slit'); sunk(m,F,.42,1.98,1.12,2.72,.13,.045,.05)
        for k in range(7): x=.478+k*.2075; rect(m,F,x,x+.170,3.475,5.995,-.018)
        rect('fc_slit',F,.62,1.78,.32,.84,-.055)
        for k in range(5): v=.335+k*.1; quad(m,[F(.62,v,-.004),F(1.78,v,-.004),F(1.78,v+.115,-.05),F(.62,v+.115,-.05)],[(0,0)]*4)
        slab('fc_brass',F,2.13,2.29,2.92,3.56,0,.014); knob(F,2.21,3.36); key(F,2.21,3.07)
@far('door_c')
def _():
    edges('fc_join')
    for F,_l in faces():
        rect('fc_join',F,0,DW,Z0,Z1,0); slab('fc_brass',F,2.13,2.29,2.92,3.56,0,.02)
        for h in((.42,1.98,3.42,6.05),(.42,1.98,1.12,2.72)): frame('fc_white',F,*h,[(0,.0),(.05,.012)])
        rect('fc_iron',F,.66,1.74,.36,.80,.004)
@piece('door_steel',2.4,.3,6.45,(),src='Plate door with riveted edge bars, strap hinges and a lever handle; general practice, guessed for the ship')
def _():
    J='fc_white'; t=.05; edges(J,t); F,G_=[q[0] for q in faces(t)]
    for A,front in((F,1),(G_,0)):
        rect(J,A,0,DW,Z0,Z1,0)
        for x0,x1 in((0,.25),(DW-.25,DW)): flange(A,x0,x1,Z0,Z1,.035)
        for v0,v1 in((Z0,.30),(3.10,3.35),(Z1-.25,Z1)): flange(A,.25,DW-.25,v0,v1,.035)
        if front: [flange(A,.14,1.7,v,v+.22,.075,d0=.035) for v in(.62,5.35)]; [tube(J,[A(.0,v-.03,.03),A(.0,v+.25,.03)],.045,6) for v in(.62,5.35)]
        slab(J,A,1.76,2.10,3.60,4.04,0,.05); lathe_on('fc_brass',A,1.93,3.82,.05,[(.07,0),(.055,.04),(.028,.05),(.028,.12)],6); tube('fc_brass',[A(1.95,3.82,.16),A(1.70,3.80,.175),A(1.44,3.77,.165)],[.03,.027,.022],5)
        for k in range(6): v=1.30+k*.15; slab(J,A,.62,1.78,v,v+.05,0,.05)
        [quad('fc_dark',[A(.64,v,.004),A(1.76,v,.004),A(1.76,v+.075,.004),A(.64,v+.075,.004)],[(0,0)]*4) for v in np.arange(1.362,2.1,.15)]
@far('door_steel')
def _():
    edges('fc_white',.09)
    for F,_l in faces(.09): rect('fc_plate',F,0,DW,Z0,Z1,0,uv=(0,.6,0,1.6)); rect('fc_iron',F,.64,1.76,1.36,2.16,.004); slab('fc_brass',F,1.44,1.98,3.77,3.85,0,.13)
# ================= Scotland Road and the other working passages
def panels(F,L,holes,v0,v1,w=1.25,gap=.17,r=.11,m='fc_join',pad=.30,bw=.05,bh=.030,n=2):
    """upright panels with rounded corners marked by a raised bead, equal between openings"""
    for a,b in runs(L,holes,v0,v1,pad):
        q=b-a
        if q<.75: continue
        k=max(1,round(q/w)); p=q/k
        for i in range(k): bead(m,F,rr(a+p*i+gap/2,a+p*(i+1)-gap/2,v0,v1,min(r,(p-gap)*.3),n),bw,bh)
def rail(F,a,b,v=3.05,d=.24,m='fc_mah',br='fc_white',r=.062):
    """a round hand rail on brackets"""
    if b-a<1.2: return
    tube(m,[F(a+.12,v,d),F(b-.12,v,d)],r,7,cap=True); k=max(2,int((b-a)/4.2)+1)
    for u in np.linspace(a+.35,b-.35,k): slab(br,F,u-.05,u+.05,v-.16,v+.06,0,.03); tube(br,[F(u,v-.08,.02),F(u,v-.09,d-.02),F(u,v-.03,d)],.022,4,cap=False)
def wires(F,a,b,v,n=5,d=.03,p=.085,m='fc_white'):
    """braided cables clipped side by side on a wooden batten"""
    lips('fc_white',F,a,b,v-p*.5,v+p*(n-.5),0,d); [tube(m,[F(a,v+p*k,d+.03),F(b,v+p*k,d+.03)],.032,5,cap=False) for k in range(n)]; [lips('fc_galv',F,u-.03,u+.03,v-p*.5,v+p*(n-.5),d,d+.066) for u in np.arange(a+.6,b-.2,2.6)]
def fusebox(F,u,v,w=.95,h=1.15,d=.30,top=None):
    """cast distribution box with a ribbed lid"""
    slab('fc_white',F,u-w/2,u+w/2,v,v+h,0,d); slab('fc_white',F,u-w/2+.06,u+w/2-.06,v+.06,v+h-.06,d,d+.035); [lips('fc_white',F,u-w/2+.12,u+w/2-.12,v+h*t-.02,v+h*t+.02,d+.035,d+.055) for t in(.25,.5,.75)]; caps('fc_brass',F,[(u+w*s*.44,v+h*t) for s in(-1,1) for t in(.05,.95)],.03,.03,d+.02,5)
    if top: [tube('fc_white',[F(u+x,v+h,d*.5),F(u+x,top,d*.5)],.035,5,cap=False) for x in(-w*.25,0,w*.25)]
def w_corr(F,L,H,holes,side=None):
    """the working passage. Ship's side and cabins: white framing in tall narrow panels, as photographed on Olympic's E Deck. Casing side and bulkheads: riveted steel"""
    n=out(F); x=F(0,0,0)[0]; side=side or ('steel' if abs(n[0])<.7 or n[0]*x>0 else 'panel'); vt=max(head(holes)+.60,min(H-1.18,7.02))
    if side=='steel':
        w_steel(F,L,H,holes,pitch=2.9,pipes=False,web=.19,knee=.38,ex=False)
        if L>3:
            for a,b in runs(L,holes,2.5,3.6,.45): rail(F,a,b,3.05,.36)
            for a,b in runs(L,holes,4,5.6,1.): 
                if b-a>12: fusebox(F,(a+b)/2+.6,4.35,top=min(vt+.42,H-.30))
        return
    wallr('fc_wall',F,0,L,0,H,[h[:4] for h in holes],0,sc=(4,4)); mould('fc_join',F,runs(L,holes,0,.4,.24),[(.05,0),(.05,.44),(.03,.48),(0,.48)]); mould('fc_cove',F,runs(L,holes,0,.4,.24),[(.055,.13),(.085,.10),(.16,0)])
    mould('fc_join',F,[(0,L)],[(0,vt-.24),(.045,vt-.22),(.045,vt-.06),(.085,vt-.03),(.12,vt+.03),(.12,vt+.08),(0,vt+.08)]); [framed(F,h,'fc_join') if h[4]!='port' else port(F,h) for h in holes]
    if L<1.: return
    panels(F,L,holes,.64,vt-.36)
    for a,b in runs(L,holes,2.5,3.6,.34): rail(F,a,b)
    if L>2: wires(F,0,L,min(vt+.24,H-.55),5)
def over_corr(x0,x1,y0,y1,H):
    """what hangs under the beams of the passage: lagged steam pipes and water pipes on the casing side, an air trunk and a tray of cables towards the ship's side. The middle is left clear for the lamps"""
    w,l=x1-x0,y1-y0; al=l>=w; W_,L_=(w,l) if al else (l,w)
    if W_<3.4 or L_<6 or H<7.1: return
    P=(lambda o,s,z:((x1-o if x0+x1<0 else x0+o),y0+s,z)) if al else (lambda o,s,z:(x0+s,y0+o,z)); t=H-.79; J='fc_white'; low=H<7.9; A=lambda o,z,r,seg,m=J:tube(m,[P(o,0,z),P(o,L_,z)],r,seg,cap=False); mir=not al or x0+x1<0; G=lambda rows:grid(J,rows,[[(0,0)]*len(rows[0])]*len(rows),flip=mir)
    if not low:
        A(.66,t-.25,.23,10); [tube(J,[P(.66,s,t-.25),P(.66,s+.09,t-.25)],.243,10) for s in np.arange(1.,L_-.3,3.)]
    q=.18 if low else 0; A(1.13-q*2,t-.14,.125,8); A(1.42-q*2,t-.09,.07,6); A(1.60-q*2,t-.07,.045,5)
    for s in np.arange(4.5,L_-1,9.): tube(J,[P(1.13-q*2,s,t-.14),P(1.13-q*2,s+.13,t-.14)],.20,8)
    for s in np.arange(3.,L_-.4,6.):
        z=t-(.52 if not low else .30); a,b=.34,1.78-q*2; a_,b_=P(a,s,0),P(b,s+.10,0); box(J,a_[0],b_[0],a_[1],b_[1],z,z+.045); [tube(J,[P(o,s+.05,z),P(o,s+.05,H)],.022,4,cap=False) for o in(a+.03,b-.03)]
    if W_>6.4 and not low:   # air trunk with rounded lower corners
        a,b,h=W_-2.35,W_-1.05,.52; pr=[(a,t),(a,t-h+.09),(a+.03,t-h+.025),(a+.09,t-h),(b-.09,t-h),(b-.03,t-h+.025),(b,t-h+.09),(b,t)]; G([[P(o,s,z) for o,z in pr] for s in(0,L_)])
        for s in np.arange(6.,L_-1,8.): pq=[(o+(.03 if o>(a+b)/2 else -.03),z-(.03 if z<t-h*.6 else 0)) for o,z in pr]; G([[P(o,s_,z) for o,z in pp] for s_,pp in((s,pr),(s,pq),(s+.13,pq),(s+.13,pr))])
        for s in np.arange(9.,L_-3,16.):   # louvred outlet on the side towards the passage
            S_=lambda u,v,d,s=s:P(a-d,s+(1.35-u if not mir else u),v); slab(J,S_,0,1.35,t-h+.07,t-.06,0,.05); [rect('fc_dark',S_,.08,1.27,v,v+.045,.053) for v in np.arange(t-h+.12,t-.12,.085)]
    a,b=W_-.72,W_-.20; z=t-.10; a_,b_=P(a,0,0),P(b,L_,0); box(J,a_[0],b_[0],a_[1],b_[1],z-.03,z); [A(o,z+.035,.034,4,'fc_white' if k%3 else 'fc_canv') for k,o in enumerate(np.linspace(a+.06,b-.06,6))]
    for s in np.arange(3.,L_-.4,6.): [tube(J,[P(o,s,z-.02),P(o,s,H)],.018,4,cap=False) for o in(a+.02,b-.02)]
BEAM=dict(depth=.75,mat='fc_white')
finish_('c_corr',w_corr,floor='fc_comp',ceil='fc_deckh',ceiling=over_corr,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
# ================= the other finishes
def w_store(F,L,H,holes):
    """store rooms: steel with upright deal sparring to keep the goods off the ship's side"""
    w_steel(F,L,H,holes,pipes=False,web=.20,knee=.35,ex=L>4)
    if L<1.4: return
    bl=[(h[0]-.3,h[1]+.3) for h in holes]; ok=lambda u:not any(a-.42<u<b for a,b in bl); t=min(H-1.35,6.55)
    for a,b in runs(L,holes,.1,t,.32): [lips('fc_deal',F,a+.03,b-.03,v,v+.22,.20,.265) for v in(.62,t-.42)] if b-a>.6 else 0
    k=max(1,round((L-.5)/.86)); p=(L-.42-.1)/k
    for i in range(k+1):
        u=.05+p*i
        if ok(u): rect('fc_deal',F,u,u+.42,.42,t,.33,turn=True); [quad('fc_deal',[F(x,.42,.265),F(x,t,.265),F(x,t,.33),F(x,.42,.33)],[(0,0),(1.5,0),(1.5,.03),(0,.03)]) for x in(u,u+.42)]
finish_('c_store',w_store,floor='fc_comp',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
def w_cold(F,L,H,holes):
    """cold rooms: pine boards (reported by a modern history; the white pine of The Shipbuilder p. 156 is Mauretania's), galvanised brine pipes behind upright slats"""
    wallr('fc_wpine',F,0,L,0,H,[h[:4] for h in holes],0,sc=(4,4)); S='fc_wpinep'; mould(S,F,runs(L,holes,0,.4,.36),[(.07,0),(.07,.46),(.04,.52),(0,.52)]); mould(S,F,[(0,L)],[(0,H-.26),(.05,H-.24),(.05,H-.10),(.11,H-.02),(.11,H)])
    for h in holes: framed(F,h,S,w=.34,d=.11)
    if L<2.4: return
    v0,v1=3.55,min(6.55,H-.75)
    for a,b in runs(L,holes,v0-.3,v1+.2,.42):
        if b-a<1.9: continue
        a+=.14; b-=.14; n=6; V=np.linspace(v0+.22,v1-.22,n); [mould(S,F,[(a,b)],[(0,v-.07),(.36,v-.07),(.36,v+.07),(0,v+.07)],caps=True) for v in(v0-.02,v1+.02)]
        pts=[]
        for k,v in enumerate(V): x=(a+.26,b-.26); x=x if k%2==0 else x[::-1]; pts+=[(x[0],v,.17),(x[1],v,.17)]
        tube('fc_galv',[F(*p) for p in fil(pts,(V[1]-V[0])*.48,3)],.058,6,cap=False); m=max(2,round((b-a)/.62)); [lips(S,F,u,u+.17,v0,v1,.27,.335) for u in np.linspace(a+.02,b-.19,m+1)]
finish_('c_cold',w_cold,floor='fc_wboards',ceil='fc_wpine',ceiling=None,beams=None,lamp='lamp_c',bracket=None,door='door_cold',set='mah')
def tiled(F,L,H,holes,top=4.95,cap='fc_green',foot='fc_cove'):
    """white glazed brick tiles to shoulder height, painted steel above, water pipes under the beams"""
    q=[h[:4] for h in holes]; f=lambda a,b:[(h[0],h[1],max(h[2],a),min(h[3],b)) for h in q if h[2]<b and h[3]>a]
    wallr('fc_tile',F,0,L,0,top,f(0,top),0,sc=(2,2)); wallr('fc_wall',F,0,L,top,H,f(top,H),0,sc=(4,4)); mould(foot,F,runs(L,holes,0,.3,.25),[(.02,.36),(.05,.14),(.15,0)]); mould(cap,F,runs(L,holes,top-.1,top+.1,.25),[(0,top-.08),(.035,top-.06),(.055,top+.02),(.03,top+.07),(0,top+.08)]); openings(F,holes); flange(F,0,L,H-.25,H,.03,edges=False)
    if L<2.2: return
    v=max(H-1.12,head(holes)+.52)
    if v<H-.4: fpipe('fc_white',F,[(0,v,.20),(L,v,.20)],.095); fpipe('fc_white',F,[(0,v+.25,.15),(L,v+.25,.15)],.055,6); [slab('fc_white',F,s-.03,s+.03,v-.13,v+.34,0,.30) for s in np.arange(1.5,L-.5,5.)]
def w_galley(F,L,H,holes): tiled(F,L,H,holes,4.95,'fc_cove'); [switch(F,h[0]-.6,5.35,H-.3) for h in holes[:1] if L>4 and h[4]=='door' and h[0]>1.1]
finish_('c_galley',w_galley,floor='fc_rib',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_g',bracket=None,door='door_c',set='mah')
def w_lav(F,L,H,holes): tiled(F,L,H,holes,4.95,'fc_green','fc_tilec')
_m('slit',(.085,.080,.070),.7); _m('tilec','#C9C8BD',.16,0,'glaze')
finish_('c_lav',w_lav,floor='fc_oct',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
def framing(F,L,H,holes,dado=3.05,cap='fc_join',w=2.1,top=None,base='fc_wall',m='fc_join',skirt=.55,low=True):
    """white framing in two heights of flush panels with a rail between"""
    t=top or min(H-.95,7.0); wallr(base,F,0,L,0,H,[h[:4] for h in holes],0,sc=(4,4)); mould(m,F,runs(L,holes,0,.4,.24),[(.055,0),(.055,skirt-.08),(.03,skirt),(0,skirt)]); mould(m,F,[(0,L)],[(0,t),(.04,t+.03),(.04,t+.14),(.10,t+.22),(.10,t+.28),(0,t+.28)]); [framed(F,h,m) if h[4]!='port' else port(F,h,rim='fc_brass') for h in holes]; mould(cap,F,runs(L,holes,dado-.1,dado+.1,.24),[(0,dado-.10),(.05,dado-.08),(.05,dado-.02),(.085,dado+.01),(.085,dado+.06),(0,dado+.07)])
    if L<1.: return
    panels(F,L,holes,dado+.22,t-.16,w,.24,.05,m,.40,.06,.028,1); low and panels(F,L,holes,skirt+.14,dado-.24,w,.24,.05,m,.40,.06,.028,1)
def w_hosp(F,L,H,holes): framing(F,L,H,holes,3.35,w=2.6)
finish_('c_hosp',w_hosp,floor='fc_oct',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
def w_office(F,L,H,holes): framing(F,L,H,holes,3.05,'fc_mah',w=2.1)
finish_('c_office',w_office,floor='fc_lino',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
_m('oakw',(.30,.17,.075),.34,tex='r_oakd.jpg',lm=True,k='varnish',bakecol=(.28,.15,.065)); _m('oak',(.17,.083,.036),.32,k='varnish')
def w_engmess(F,L,H,holes):
    """the engineers' and officers' messes: oak to shoulder height, white above"""
    t=4.35; q=[h[:4] for h in holes]; f=lambda a,b:[(h[0],h[1],max(h[2],a),min(h[3],b)) for h in q if h[2]<b and h[3]>a]; O='fc_oak'
    wallr('fc_oakw',F,0,L,0,t,f(0,t),0,sc=(4,4)); wallr('fc_wall',F,0,L,t,H,f(t,H),0,sc=(4,4)); mould(O,F,runs(L,holes,0,.4,.24),[(.07,0),(.07,.5),(.03,.6),(0,.6)]); mould(O,F,runs(L,holes,t-.1,t+.1,.24),[(0,t-.16),(.05,t-.14),(.07,t-.02),(.15,t),(.15,t+.06),(0,t+.06)]); mould('fc_join',F,[(0,L)],[(0,H-1.18),(.05,H-1.15),(.05,H-1.0),(.12,H-.9),(.12,H-.84),(0,H-.84)]); [framed(F,h,O) if h[4]!='port' else port(F,h,rim='fc_brass') for h in holes]
    if L>=1.: panels(F,L,holes,.78,t-.34,1.9,.26,.03,O,.42,.07,-.0 or .03,1)
finish_('c_engmess',w_engmess,floor='fc_lino',ceil='fc_deckh',ceiling=None,beams=BEAM,lamp='lamp_c',bracket=None,door='door_c',set='mah')
# ================= faces of a piece, all with u running to the right of whoever looks at them
FY=lambda Y=0.:lambda u,v,d:(-u,Y+d,v)       # looks towards +y (the front); u is minus x
BY=lambda Y=0.:lambda u,v,d:(u,Y-d,v)        # looks towards the wall
PX=lambda X=0.:lambda u,v,d:(X+d,u,v)        # looks towards +x; u is y
NX=lambda X=0.:lambda u,v,d:(X-d,-u,v)       # looks towards -x; u is minus y
UP=lambda Z=0.:lambda u,v,d:(u,v,Z+d)
DN=lambda Z=0.:lambda u,v,d:(u,-v,Z-d)
def gear(m,F,u,v,d0,d1,r,n=14,h=.045,web=None):
    """toothed wheel lying against F"""
    P=[]
    for k in range(n):
        for q,s in((-.30,r-h),(-.17,r),(.17,r),(.30,r-h)): a=2*np.pi*(k+q)/n; P.append((u+s*math.cos(a),v+s*math.sin(a)))
    N=len(P); add(m,[F(u,v,d1)]+[F(*p,d1) for p in P],[(0,i+1,(i+1)%N+1) for i in range(N)],[[(0,0)]*3]*N); grid(m,[[F(*p,d) for d in(d0,d1)] for p in P+P[:1]],[[(0,0)]*2]*(N+1))
def wheel(m,F,u,v,d,r,t=.018,seg=10):
    """hand wheel standing off F at depth d"""
    tube(m,[F(u+r*math.cos(a),v+r*math.sin(a),d) for a in np.linspace(0,2*np.pi,seg+1)],t,4,cap=False); [tube(m,[F(u+r*math.cos(a),v+r*math.sin(a),d),F(u-r*math.cos(a),v-r*math.sin(a),d)],t*.8,4,cap=False) for a in(0,np.pi/3,2*np.pi/3)]; tube(m,[F(u,v,0),F(u,v,d+.03)],t*1.6,6)
def rack(m,F,u,v0,v1,w,d0,d1,p=.13):
    """toothed bar running up a face"""
    n=max(2,int((v1-v0)/p)); q=(v1-v0)/n; pr=[]
    for k in range(n): a=v0+q*k; pr+=[(d0+(d1-d0)*.45,a),(d1,a+q*.28),(d1,a+q*.62),(d0+(d1-d0)*.45,a+q*.90)]
    pr.append((d0+(d1-d0)*.45,v1)); grid(m,[[F(x,v,d) for d,v in pr] for x in(u-w/2,u+w/2)],[[(0,0)]*len(pr)]*2); [quad(m,[F(x,a,d0),F(x,b,d0),F(x,b,d0+(d1-d0)*.7),F(x,a,d0+(d1-d0)*.7)],[(0,0)]*4) for x,a,b in((u-w/2,v1,v0),(u+w/2,v0,v1))]
_m('frame','#8E918B',.40,.1); _m('tread','#55585A',.55,.3,'iron'); _m('hoser',(.42,.37,.27),.85,0,'canvas')
# ================= watertight doors
@piece('wtd',3.9,.62,8.,[(-1.95,-1.36,0,.5,0,8.),(1.36,1.95,0,.5,0,8.),(-1.95,1.95,0,.5,5.7,8.)],src='The Shipbuilder, June 1911, p. 25, Fig. 21 (drop watertight door in the works). The guides run on to 11.9 ft',zc=2.6)
def _():
    F=FY(); W2,OW,OH=1.95,1.36,5.62; J='fc_frame'; L='fc_wt'
    for s in(-1,1):   # cast guides: flange with bolts against the bulkhead, channel standing out
        a,b=sorted((s*OW,s*W2)); slab(J,F,a,b,0,11.8,0,.07); a,b=sorted((s*(OW-.02),s*(OW+.30))); slab(J,F,a,b,0,11.8,.07,.34); caps(J,F,[(s*(W2-.12),z) for z in np.arange(.30,11.6,.84)],.062,.05,.07); [slab(J,F,*sorted((s*(OW+.28),s*(W2-.02))),z,z+.05,.07,.22) for z in np.arange(1.98,11,2.9)]
    slab(J,F,-OW,OW,0,.10,0,.34); caps(J,F,[(u,.05) for u in np.linspace(-1.2,1.2,6)],.035,.025,.34,5)
    slab(J,F,-OW,OW,OH,OH+.16,0,.06); slab(J,F,-W2,W2,11.55,11.8,.07,.36)
    z0,z1=OH+.10,11.42; slab(L,F,-OW-.04,OW+.04,z0,z1,.10,.17)   # the leaf, raised: two panels wide, six high
    for z in np.linspace(z0,z1-.12,7): slab(L,F,-OW-.02,OW+.02,z,z+.12,.17,.285)
    for u in(-OW+.02,-.24,.16,OW-.10): slab(L,F,u,u+.08,z0,z1,.17,.285)
    rack('fc_bright',F,0,z0+.02,z1-.02,.24,.17,.30)
    zs=6.55; tube('fc_bright',[F(-W2-.05,zs,.47),F(W2+.02,zs,.47)],.055,8)   # shaft across the head, its bearings, the pinion on the rack
    for u in(-W2+.12,-.42,.42,W2-.12): slab(J,F,u-.09,u+.09,zs-.17,zs+.17,.34 if abs(u)>1 else .285,.56)
    G=PX(.12); gear('fc_bright',PX(-.11),.47,zs,0,.22,.205,10,.05); gear('fc_bright',NX(-.11),-.47,zs,0,.0,.205,10,.05)
    gear('fc_wt',NX(W2+.0),-.47,zs,-.02,.10,.34,18,.035); tube('fc_wt',[(W2-.02,.47,zs),(W2+.16,.47,zs)],.10,8)   # toothed clutch at the end of the shaft
    slab(J,F,-W2+.02,-W2+.62,7.35,8.1,.07,.62); slab('fc_brass',F,-W2+.12,-W2+.52,7.56,7.88,.62,.635); tube('fc_bright',[F(-W2+.32,7.35,.50),F(-W2+.32,6.75,.50)],.03,6)   # magnet box that lets the clutch go
    tube('fc_bright',[F(-W2+.22,6.4,.46),F(-W2+.22,3.75,.46)],.032,6,cap=False); slab(J,F,-W2+.08,-W2+.36,3.45,3.8,.07,.52); tube('fc_bright',[F(-W2+.22,3.62,.5),F(-W2+.22,3.66,.60),F(-W2-.02,4.35,.62)],[.035,.035,.028],6); ball('fc_red',F(-W2-.04,4.42,.62),.065,n=4,m=7)   # hand lever
    for u in(-.78,.78): tube(J,[F(u,z1-.1,.30),F(u,11.9,.30)],.10,8,cap=False); slab(J,F,u-.16,u+.16,z1-.24,z1-.08,.17,.42)   # cylinders that ease the fall
    pic('fc_signs',F,-1.0,1.0,5.84,6.23,.345,(640,532,1023,607)); slab('fc_wt',F,-1.03,1.03,5.81,6.26,.285,.342)
@far('wtd')
def _():
    F=FY(); [slab('fc_frame',F,*sorted((s*1.36,s*1.95)),0,11.8,0,.3) for s in(-1,1)]; slab('fc_wt',F,-1.4,1.4,5.7,11.4,.1,.26); slab('fc_bright',F,-.12,.12,5.7,11.4,.26,.30); slab('fc_bright',F,-1.95,1.95,6.5,6.6,.4,.5)
@piece('wtd_h',5.,.5,7.1,[(-2.5,2.5,0,.45,0,7.1)],src='Horizontal watertight door of the upper decks, plated and worked by hand. Shape is a guess from the account in titanicology.com (S)',zc=3.6)
def _():
    F=FY(); J='fc_frame'; L='fc_white'; a,b,z0,z1=-2.4,2.4,.22,6.62
    slab(L,F,a,b,z0,z1,.12,.16); [flange(F,a+.0,a+.25,z0,z1,.19,d0=.16),flange(F,b-.25,b,z0,z1,.19,d0=.16)]; [flange(F,a+.25,b-.25,z,z+.25,.19,d0=.16) for z in(z0,z1-.25)]
    for z in(1.75,3.3,4.85): slab(L,F,a+.25,b-.25,z,z+.05,.16,.40); slab(L,F,a+.25,b-.25,z-.12,z,.36,.40)
    slab(J,F,-2.5,2.5,.0,.20,.02,.30); slab(J,F,-2.5,2.5,6.64,6.72,.02,.34); slab(J,F,-2.5,2.5,6.96,7.06,.02,.34)   # guides
    n=26; pr=[]
    for k in range(n): u=-2.45+4.9*k/n; pr+=[(u,6.72),(u+.045,6.81),(u+.115,6.81),(u+.16,6.72)]
    grid('fc_bright',[[F(u,v,d) for u,v in pr] for d in(.30,.12)],[[(0,0)]*len(pr)]*2); grid('fc_bright',[[F(u,v,.30) for u,v in pr],[F(u,6.68,.30) for u,v in pr]],[[(0,0)]*len(pr)]*2,flip=True)
    gear('fc_bright',F,2.05,6.92,.12,.30,.155,10,.04); tube('fc_bright',[F(2.05,6.92,.2),F(2.05,6.92,.52)],.035,6); tube(J,[F(2.05,6.92,.42),F(2.05,8.0,.42)],.035,6,cap=False); slab(J,F,1.88,2.22,6.76,7.08,.36,.50)   # pinion, and the rod up to the deck above
    pic('fc_signs',F,-.9,.9,5.35,5.70,.215,(640,532,1023,607)); slab('fc_wt',F,-.93,.93,5.32,5.73,.16,.212)
@far('wtd_h')
def _(): F=FY(); rect('fc_plate',F,-2.4,2.4,.2,6.7,.17,uv=(0,1.2,0,1.6)); [slab('fc_white',F,-2.2,2.2,z,z+.05,.17,.4) for z in(1.75,3.3,4.85)]; [slab('fc_frame',F,-2.5,2.5,a,b,.02,.32) for a,b in((0,.2),(6.68,7.06))]
@piece('wtd_key',.9,.5,4.3,(),src='titanicology.com (S): deck plates beside the passage over the doors below, with a box spanner in clips on the wall. Shapes guessed',zc=2.2)
def _():
    F=FY(); slab('fc_brass',UP(),-.32,.32,.28,.50,0,.022); pic('fc_signs',F,-.28,.28,3.98,4.17,.036,(704,736,896,800)); slab('fc_wt',F,-.30,.30,3.96,4.19,0,.03)
    tube('fc_bright',[F(0,.30,.10),F(0,3.62,.10)],.035,7); tube('fc_bright',[F(-.34,3.62,.10),F(.34,3.62,.10)],.032,6); lathe('fc_bright',[(.0,0),(.065,0),(.065,.26),(.035,.32)],F(0,.10,.10),7); [slab('fc_brass',F,-.09,.09,z,z+.09,0,.16) for z in(1.1,2.9)]
# ================= stairs, ladders and runs of pipe that the deck builder places by numbers
_D=dict(f=(0,1),a=(0,-1),s=(1,0),p=(-1,0))
def steps(x0,x1,y0,y1,z0,z1,dir='f',rail_=True,mat='fc_white',pitch=.76):
    """steep steel crew stair over the rectangle x0..x1, y0..y1, from height z0 up to z1. dir: which way it climbs, 'f' forward (+y), 'a' aft (-y), 's' starboard (+x), 'p' port (-x), or a direction such as (0,1). Drawn straight into the room"""
    dx,dy=_D[dir] if isinstance(dir,str) else dir; x0,x1=sorted((x0,x1)); y0,y1=sorted((y0,y1)); run,w=(y1-y0,x1-x0) if abs(dy)>.5 else (x1-x0,y1-y0); cx,cy=(x0+x1)/2,(y0+y1)/2; H=z1-z0
    P=lambda s,t,z:(cx+dx*(s-run/2)-dy*t,cy+dy*(s-run/2)+dx*t,z0+z)   # s along the climb, t to the left of it
    n=max(2,round(H/pitch)); r=H/n; go=run/n; td=min(max(go*1.18,.55),.86); h=w/2; k=H/run
    for q in(-1,1):   # side strings: a flat bar on edge with a small flange
        t0,t1=q*h,q*(h-.045); S=[(0,0),(0,.30),(run,H+.0),(run,H-.75),(.62/k if k>.1 else .6,0)]
        for t,fl in((t0,q>0),(t1,q<0)): V=[P(s,t,z) for s,z in S]; KEEP.add(CID[0]); o=list(range(5)); add(mat,V,[tuple(o if fl else o[::-1])],[[(0,0)]*5])
        KEEP.add(CID[0]); quad(mat,[P(0,t0,.30),P(run,t0,H),P(run,t1-q*.07,H),P(0,t1-q*.07,.30)][::q],[(0,0)]*4); KEEP.add(CID[0]); quad(mat,[P(run,t0,H-.75),P(.62/k,t0,0),P(.62/k,t1,0),P(run,t1,H-.75)][::q],[(0,0)]*4)
    for i in range(1,n):
        z=r*i; s=go*(i-.12); a,b=P(s-.02,h-.05,0),P(s+td,-h+.05,0); box('fc_tread',*sorted((a[0],b[0])),*sorted((a[1],b[1])),z0+z-.05,z0+z); a,b=P(s-.045,h-.05,0),P(s+.035,-h+.05,0); box('fc_brass',*sorted((a[0],b[0])),*sorted((a[1],b[1])),z0+z-.075,z0+z+.012)
        for u in(.20,.36,.52): a,b=P(s+u*td/.8,h-.09,0),P(s+u*td/.8+.03,-h+.09,0); box('fc_bright',*sorted((a[0],b[0])),*sorted((a[1],b[1])),z0+z,z0+z+.010,skip='-z')
    if not rail_: return
    for q in(-1,1):
        t=q*(h-.02); g=2.85; A=[(-.42,1.5),(-.36,2.35),(.12,g+.12*k+.15),(run,g+H),(run+.0,g+H)][:4]; geo_tube('fc_galv',[P(s,t,z) for s,z in fil([(a,0,b) for a,b in A],.5,4)[:,[0,2]]],.052,8)
        for s in np.linspace(.18,run-.06,max(2,int(run/2.6)+2)): z=s*k; geo_tube('fc_galv',[P(s,t,z+.05),P(s,t,z+g+.10)],.034,6,cap=False); ball('fc_galv',P(s,t,z+g+.12),.075,n=4,m=7); ball('fc_galv',P(s,t,z+g*.5),.055,n=3,m=6)
        geo_tube('fc_galv',[P(.18,t,.18*k+g*.5),P(run-.06,t,(run-.06)*k+g*.5)],.030,6,cap=False)
def ladder_iron(h,mat='fc_white'):
    """vertical iron ladder h feet high. Makes the piece if it is new and returns its name for put() or onwall(): back on the wall, middle at x=0"""
    n=f'ladder_iron_{int(round(h*10))}'
    if n in LIB: return n
    def d():
        F=FY()
        for s in(-1,1):
            slab(mat,F,s*.62-.02,s*.62+.02,.0,h,.50,.66)
            for z in np.linspace(.5,h-.45,max(2,int(h/5)+1)): slab(mat,F,s*.62-.02,s*.62+.02,z,z+.20,0,.50); slab(mat,F,s*.62-.11,s*.62+.11,z-.10,z+.30,0,.03)
        for z in np.arange(1.,h-.15,1.): tube('fc_galv',[F(-.62,z,.58),F(.62,z,.58)],.036,6,cap=False)
    def f(): F=FY(); [slab(mat,F,s*.62-.03,s*.62+.03,0,h,.5,.66) for s in(-1,1)]; [slab('fc_galv',F,-.6,.6,z-.03,z+.03,.55,.61) for z in np.arange(1.,h-.15,1.)][:0]
    piece(n,1.5,.7,h,[(-.75,.75,0,.7,0,h)],src='Ordinary iron ladder')(d); far(n)(f); return n
def beam_run(x0,x1,y0,y1,H,pitch=3.,depth=.75,mat='fc_white',knees=True):
    """deck beams across the ship under a deck at height H, one every pitch feet of y, with a riveted flange and a knee at each end"""
    for y in np.arange(math.ceil((y0+.1)/pitch)*pitch,y1-.1,pitch):
        F=lambda u,v,d,y=y:(u,y-d,v); c=CID[0]; quad(mat,[(x1,y,H-depth),(x0,y,H-depth),(x0,y,H),(x1,y,H)],[(0,0)]*4); rect(mat,F,x0,x1,H-depth,H,.05); quad(mat,[(x0,y,H-depth),(x1,y,H-depth),(x1,y-.30,H-depth),(x0,y-.30,H-depth)][::-1],[(0,0)]*4); quad(mat,[(x0,y-.05,H-depth+.05),(x1,y-.05,H-depth+.05),(x1,y-.30,H-depth+.05),(x0,y-.30,H-depth+.05)][::-1],[(0,0)]*4); quad(mat,[(x0,y-.30,H-depth),(x1,y-.30,H-depth),(x1,y-.30,H-depth+.05),(x0,y-.30,H-depth+.05)],[(0,0)]*4)
        if knees:
            for x,s in((x0,1),(x1,-1)): T=[(x,H-depth-1.15),(x+s*1.15,H-depth),(x,H-depth)]; [add(mat,[(a,q,b) for a,b in T],[(0,1,2) if (s>0)==(o<0) else (2,1,0)],[[(0,0)]*3]) for q,o in((y-.05,-1),(y,1))]; quad(mat,[(x,y-.17,H-depth-1.15),(x+s*1.15,y-.17,H-depth),(x+s*1.15,y+.12,H-depth),(x,y+.12,H-depth-1.15)][::s],[(0,0)]*4)
        KEEP.update(range(c,CID[0]))
def pipe_run(points,r,mat='fc_white',lag=False,hang=None,every=6.,seg=None):
    """a pipe through a list of points with rounded bends; flanges about every 9 ft; lag=True adds the bands of a lagged steam pipe; hang: height of the deck, for hangers"""
    seg=seg or (10 if r>.15 else 8 if r>.08 else 6); P=fil(points,max(.22,r*2.6),4) if len(points)>2 else np.array(points,float); c=CID[0]; tube(mat,P,r,seg); Q=[np.array(p,float) for p in points]
    for a,b in zip(Q,Q[1:]):
        l=np.linalg.norm(b-a); d=(b-a)/max(l,1e-6)
        if l<1.6: continue
        for s in np.arange(min(1.,l/2),l-.5,9. if not lag else 3.): tube(mat,[a+d*s,a+d*(s+(.13 if not lag else .09))],r*(1.55 if not lag else 1.05),seg)
        if hang and abs(d[2])<.2:
            for s in np.arange(min(2.,l/2),l-.3,every): p=a+d*s; e=np.array((-d[1],d[0],0.))*(r+.02); tube(mat,[p-e+(0,0,hang-p[2]),p-e-(0,0,r+.02),p+e-(0,0,r+.02),p+e+(0,0,hang-p[2])],.018,4,cap=False)
    KEEP.update(range(c,CID[0]))
def cable_tray(points,w=.52,n=6,mat='fc_white',hang=None):
    """a shallow tray of braided cables through a list of level points; hang: height of the deck, for hangers"""
    c=CID[0]; P=[np.array(p,float) for p in points]; sweep(mat,P,[(-w/2,0),(w/2,0),(w/2,.06),(w/2-.02,.06),(w/2-.02,.02),(-w/2+.02,.02),(-w/2+.02,.06),(-w/2,.06)],closed=False)
    from geo import offs
    N=offs(np.array(P)); [tube(mat if k%3 else 'fc_canv',[p+np.array((q[0]*o,q[1]*o,.055)) for p,q in zip(P,N)],.034,4,cap=False) for k,o in enumerate(np.linspace(-w/2+.07,w/2-.07,n))]
    if hang:
        for a,b in zip(P,P[1:]):
            l=np.linalg.norm(b-a); d=(b-a)/max(l,1e-6)
            for s in np.arange(min(1.5,l/2),l-.2,6.): [tube(mat,[a+d*s+np.array((-d[1],d[0],0.))*o,a+d*s+np.array((-d[1],d[0],0.))*o+(0,0,hang-a[2])],.018,4,cap=False) for o in(-w/2,w/2)]
    KEEP.update(range(c,CID[0]))
# ================= signs
SIGNS='FIREMEN,TRIMMERS,SEAMEN,GREASERS,STEWARDS,WAITERS,COOKS,BAKERS,BUTCHERS,PLATE WASHERS,ENGINEERS,ENGINEERS MESS,CREW MESS,LAVATORY,CREW WC,BATHS,LINEN,STORES,POST OFFICE,HOSPITAL,SURGERY,LAMP ROOM,FIRE HOSE,EMERGENCY DOOR,THIRD CLASS,CREW ONLY,PURSERS OFFICE,BAGGAGE,GALLEY,PANTRY,BAKERY,BARBER,MASTER AT ARMS,CARPENTER,QUARTERMASTERS,CHIEF STEWARD,NO ADMITTANCE,WT DOOR,COLD STORES,WAY OUT'.split(',')
def _sign(i,z=6.36,w=1.28):
    F=FY(); h=w*46/252.; slab('fc_iron',F,-w/2-.012,w/2+.012,z-.012,z+h+.012,.0,.086); x,y=(i%4)*256,(i//4)*48; pic('fc_signs',F,-w/2,w/2,z,z+h,.090,(x+2,y+1,x+254,y+47))
for _i,_n in enumerate(SIGNS): piece('sign_'+_n.lower().replace(' ','_'),1.31,.1,6.62,(),src='Enamelled name plate over a door. Wording from the names on the deck plans; the plates themselves are a guess',ceiling=False,zc=6.4)(lambda i=_i:_sign(i))
def _cert(n,z=6.68,w=1.55):
    F=FY(); slab('fc_iron',F,-w/2-.012,w/2+.012,z-.012,z+.372,0,.036); rect('fc_signs',F,-w/2,w/2,z,z+.36,.038,uv=(.0195,.0196,.4805,.4806)); pic('fc_signs',F,-w/2+.04,w/2-.04,z+.19,z+.345,.040,(56,482,584,527)); s=str(n); k=len(s); a=-.40-.10*(k-1)
    for j,c in enumerate(s): pic('fc_signs',F,a+j*.125,a+j*.125+.125,z+.02,z+.18,.040,(int(c)*64+4,538,int(c)*64+60,604))
    pic('fc_signs',F,-.08,.62,z+.025,z+.175,.040,(766,482,914,527))
for _n in(54,53,44,42,38,34,30,28,24,20,16,15,12,8,6,4): piece(f'cert_{_n}',1.6,.05,7.06,(),src='Merchant Shipping Act 1894, Sixth Schedule (4): the number of men each crew space may hold, painted over its doorway',zc=6.8)(lambda n=_n:_cert(n))
SIGN_OF=dict(FIREMESS='sign_crew_mess',SEAMESS='sign_crew_mess',GREASERMESS='sign_crew_mess',ENGMESS='sign_engineers_mess',FIREMENWC='sign_crew_wc',SEAMENWC='sign_crew_wc',STEWLAV='sign_lavatory',WAITLAV='sign_lavatory',**{'E-LAV':'sign_lavatory','T-LAV':'sign_lavatory','S-LAV':'sign_lavatory','F-BAGGAGE':'sign_baggage','T-PANTRY':'sign_pantry'},LINEN='sign_linen',LINENDRY='sign_linen',STORE='sign_stores',GROCERY='sign_stores',FLOUR='sign_stores',POSTOFFICE='sign_post_office',HOSPITAL='sign_hospital',HOSPITALINF='sign_hospital',SURGERY='sign_surgery',SURGERYCREW='sign_surgery',LAMPROOM='sign_lamp_room',LAMPTRIM='sign_lamp_room',BAGGAGE='sign_baggage',BAKER='sign_bakery',BAKERY='sign_bakery',BAKEHOUSE='sign_bakery',BUTCHER='sign_butchers',CREWGALLEY='sign_galley',MASTERATARMS='sign_master_at_arms',CARPENTER='sign_carpenter',CARPJOINER='sign_carpenter',COLDPASS='sign_cold_stores',STEWOFFICE='sign_chief_steward',ENGOFFICE='sign_engineers',SWITCHBOARD='sign_no_admittance',PLATEWASHERS20='sign_plate_washers')
def sign_for(kind):
    """names of the plates to hang over the outside of a door that leads to a room of this kind: a name plate and, for crew spaces, the statutory number"""
    import re; o=[]; k=re.match(r'([A-Z]+?)(\d+)$',kind); w={'FIREMEN':'firemen','TRIMMERS':'trimmers','SEAMEN':'seamen','STEWARDS':'stewards','WAITERS':'waiters','PLATEWASHERS':'plate_washers','COOKS':'cooks','BAKERS':'bakers','BUTCHERS':'butchers','GREASERS':'greasers','QUARTERMASTERS':'quartermasters'}
    if kind in SIGN_OF: o.append(SIGN_OF[kind])
    elif k and k[1] in w: o.append('sign_'+w[k[1]])
    if k and k[1] in w and f'cert_{k[2]}' in LIB: o.append(f'cert_{k[2]}')
    return o
@piece('stair_steel',2.5,5.4,8.5,[(-1.25,1.25,0,5.4,0,8.5)],src='Steep crew stair 8 ft 6 in high as a sample; use steps() for any other',zc=4.)
def _(): steps(-1.25,1.25,0,5.4,0,8.5,'f')
ladder_iron(8.)
@piece('valves_c',2.6,.8,7.4,(),src='Fire and wash-deck main with its valves against a wall; a guess made of ordinary fittings',zc=3.8)
def _():
    pipe_run([(-1.3,.42,6.9),(1.3,.42,6.9)],.13); pipe_run([(-1.3,.36,6.5),(1.3,.36,6.5)],.07); pipe_run([(-.55,.42,6.9),(-.55,.42,2.9),(-.55,.80,2.75)],.09); pipe_run([(.35,.36,6.5),(.35,.36,.0)],.07); pipe_run([(.75,.36,6.5),(.75,.36,4.),(1.3,.36,4.)],.05)
    for x,z,r in((-.55,3.6,.21),(.35,4.6,.16)): F=lambda u,v,d,x=x,z=z:(x-u,.42+d,z+v); wheel('fc_red' if x<0 else 'fc_iron',F,0,0,.30,r); lathe('fc_brass',[(.0,-.17),(.12,-.17),(.14,-.10),(.12,.12),(.0,.16)],(x,.42,z),8)
    lathe('fc_brass',[(.13,-.05),(.15,0),(.13,.05)],(-.55,.80,2.75),8); [slab('fc_white',FY(),-x-.05,-x+.05,z,z+.08,0,.4) for x,z in((-.55,5.3),(.35,5.6),(.35,1.5))]
# ================= baths, closets, basins
_m('bathout','#B9B4A4',.24,0,'enamel'); _m('water',(.30,.36,.36),.03,0,'glass'); _m('towel',(.70,.68,.62),.95,0,'linen')
def tubline(x0,x1,b,n=30,p0=5.,p1=2.25):
    """outline of a bath seen from above: nearly square with rounded corners at the taps (x0), round at the head (x1)"""
    c=(x0+x1)/2; a=(x1-x0)/2; o=[]
    for t in np.linspace(0,2*np.pi,n+1)[:-1]: k,s=math.cos(t),math.sin(t); p=p1 if k>=0 else p0; o.append((c+a*abs(k)**(2/p)*np.sign(k),b*abs(s)**(2/p)*np.sign(s)))
    return o
def tub(x0,x1,y,b,zt=1.98,zb=.44,out_='fc_bathout',feet='fc_bathout',n=36):
    """free-standing enamelled iron bath with a rolled rim, middle line at y"""
    L=lambda z,q=0.:(lambda u:(x0+.10+.20*(1-u)**2.2+q,x1-.12-.66*(1-u)**1.7-q,b-.09-.36*(1-u)**2.6-q))((z-zb)/(zt-zb)); rows=[]
    ZO=(zb,zb+.10,zb+.34,zb+.75,zb+1.18,zt); g=lambda z,q=0.,z2=None:[(X,y+Y,z if z2 is None else z2) for X,Y in (lambda o:o+o[:1])(tubline(*L(z,q),n))]
    loft(out_,[g(z) for z in ZO]); add(out_,g(zb)[:-1],[tuple(range(n))],[[(0,0)]*n]); loft('fc_enam',[g(z,.045,max(z,zb+.06)) for z in (zb+.06,zb+.12,zb+.34,zb+.75,zb+1.18,zt)]); add('fc_enam',g(zb+.06,.045)[:-1],[tuple(range(n))],[[(0,0)]*n])
    R_=.082; loft('fc_enam',[[(X,y+Y,zt+.0+R_*math.sin(a)) for X,Y in (lambda o:o+o[:1])(tubline(x0+.10-.035-R_*math.cos(a),x1-.12+.035+R_*math.cos(a),b-.09+.035+R_*math.cos(a),n))] for a in np.linspace(-2.5,np.pi,8)])
    for sx,x in((-1,x0+.72),(1,x1-1.32)):
        for sy in(-1,1): F=lambda u,v,d,sy=sy,x=x:(x+u,y+sy*(b-.52+d),v); plate(feet,F,[(-.10,0),(.12,0),(.13,.07),(.07,.16),(.10,.50),(-.08,.50),(-.05,.16),(-.11,.07)],0,.20)
    return L
def cross(m,F,u,v,d,r=.105,t=.018):
    """four-armed tap handle with a white china button"""
    for a in(np.pi/4,3*np.pi/4): tube(m,[F(u+r*math.cos(a),v+r*math.sin(a),d),F(u-r*math.cos(a),v-r*math.sin(a),d)],t,5)
    lathe_on('fc_china',F,u,v,d+.012,[(.032,0),(.026,.014),(0,.018)],6)
def bath_taps(x,yb,zv=2.72,top=7.15,m='fc_nick',pipe='fc_white',spread=.36,reach=.44):
    """two pipes down the wall into valves joined by a breech with a down-curved spout, as in Olympic's bathroom"""
    for s in(-1,1):
        X=x+s*spread; tube(pipe,fil([(X,yb,top),(X,yb,zv),(X,yb+reach-.10,zv)],.22,4),.055,7,cap=False); [slab(pipe,FY(),-X-.10,-X+.10,z,z+.07,0,.17) for z in(3.6,5.3)]
        lathe(m,[(.0,-.13),(.075,-.13),(.09,-.09),(.09,.06),(.055,.10),(.04,.22),(.0,.22)],(X,yb+reach,zv),8); lathe_on(m,FY(yb+reach-.14),-X,zv,0,[(.105,0),(.105,.035),(.07,.04)],8); cross(m,UP(zv+.24),X,yb+reach,0)
    tube(m,[(x-spread,yb+reach,zv),(x+spread,yb+reach,zv)],.045,7,cap=False); tube(m,fil([(x,yb+reach,zv),(x,yb+reach+.34,zv+.02),(x,yb+reach+.38,zv-.30)],.16,4),.05,7); tube('fc_rub',[(x,yb+reach+.378,zv-.26),(x,yb+reach+.385,zv-.40)],.066,7)
def waste(x,y,z=2.25,m='fc_nick'):
    """standing waste: a tall cylinder with a lifting knob, flanged to the floor"""
    lathe(m,[(.0,0),(.17,0),(.17,.03),(.105,.05),(.10,.10),(.10,z-.16),(.125,z-.13),(.125,z-.04),(.05,z),(.025,z+.02),(.025,z+.10),(.06,z+.13),(.06,z+.17),(0,z+.19)],(x,y,0),10)
def shelf_w(x0,x1,z,d=.46,m='fc_mah'):
    """wall shelf with shaped ends"""
    box(m,x0,x1,0,d,z,z+.055); box(m,x0+.06,x1-.06,0,.045,z-.30,z,skip='+z')
    for x in(x0+.05,x1-.10): plate(m,PX(x),[(0,-.36+z),(.10,-.34+z),(.14,-.22+z),(.30,-.12+z),(.40,z),(0,z)],0,.05)
def towel(x,y,z,w=.9,d=.62,h=.20,band=(256,384)):
    """a folded pile, its front from the atlas of folded things"""
    k=w/1.05; a=.125*0; F=FY(y+d); rect('fc_folds',F,-x-w/2,-x+w/2,z,z+h,0,uv=(a+.004,a+.121,1-band[1]/1024+.004,1-(band[1]-128*min(1,h/1.0)*1.)/1024)); box('fc_towel' if band[0]==256 else 'fc_linen' if band[0]==0 else 'fc_blank',x-w/2,x+w/2,y,y+d,z,z+h,skip='+y,-z')
@piece('bath_f',5.8,2.5,2.1,[(-2.9,2.9,0,2.5,0,2.1)],src='Modern Sanitation, Dec 1911 (Shanks): bathroom of Olympic. White rolled rim, plain feet, valves and spout from pipes under the deck, standing waste. Outside colour guessed',zc=2.4)
def _():
    tub(-2.62,2.9,1.36,1.14); bath_taps(-1.95,.10); waste(-2.76,1.36); tube('fc_nick',[(-2.70,1.36,.28),(-2.05,1.36,.30)],.055,7,cap=False); lathe_on('fc_nick',PX(-2.50),1.36,.29,0,[(.09,0),(.09,.07)],6)
    shelf_w(.55,2.15,4.05); towel(1.5,.03,4.105,.8,.38,.26); lathe('fc_china',[(.0,0),(.11,0),(.155,.055),(.145,.06),(.09,.02),(0,.02)],(.85,.24,4.105),9); shell('fc_soap',[(.85,.24,4.13,.01,.01,2.),(.85,.24,4.13,.085,.055,2.6),(.85,.24,4.175,.085,.055,2.6),(.85,.24,4.19,.01,.01,2.)],10)
    tube('fc_nick',fil([(2.45,0,3.0),(2.45,.28,3.0),(.75,.28,3.0),(.75,0,3.0)],.12,3),.035,6,cap=False); [lathe_on('fc_nick',FY(),-x,3.0,0,[(.085,0),(.075,.03),(.03,.04)],8) for x in(.75,2.45)]   # towel rail with round ends
_m('soap',(.62,.52,.33),.45,0,'cloth')
@far('bath_f')
def _(): y=1.36; loft('fc_bathout',[[(X,y+Y,z) for X,Y in (lambda o:o+o[:1])(tubline(a,b,c,10))] for a,b,c,z in((-2.3,2.0,.75,.40),(-2.5,2.7,1.03,1.95))]); loft('fc_enam',[[(X,y+Y,z) for X,Y in (lambda o:o+o[:1])(tubline(a,b,c,10))] for a,b,c,z in((-2.6,2.86,1.12,1.95),(-2.6,2.86,1.12,2.06),(-2.45,2.65,.98,2.04),(-2.2,2.0,.75,.6))]); box('fc_white',-2.35,-2.25,.05,.15,2.7,7.1); box('fc_white',-1.65,-1.55,.05,.15,2.7,7.1); lathe('fc_nick',[(.1,0),(.1,2.3),(0,2.4)],(-2.76,1.36,0),4)
def hood(x0,xe,y,b,z0,z1,n=14):
    """upright half-round enclosure at the tap end of a shower bath"""
    def arc(q): o=[]; c=xe; a=xe-x0-q; B=b-q; return [(c-a*abs(math.cos(t))**(2/3.2),y+B*abs(math.sin(t))**(2/3.2)*np.sign(math.sin(t))) for t in np.linspace(-np.pi/2,np.pi/2,n+1)]
    O,I=arc(0),arc(.07); loft('fc_bathout',[[(*p,z) for p in O] for z in(z0,z1)]); loft('fc_enam',[[(*p,z) for p in I] for z in(z0,z1)])
    for z,h,o in((z0-.02,.14,.045),(z1-.12,.20,.07)): P=[(p[0]-o*(1 if 0<i<n else 0),p[1]+(o if p[1]>y else -o)) for i,p in enumerate(O)]; loft('fc_mah',[[(*q,zz) for q in PP] for PP,zz in((O,z),(P,z+.03),(P,z+h-.03),(I,z+h))])
    for i in(0,n): (a,b_),(c,d)=O[i],I[i]; tube('fc_nick',[(xe+.01,(b_+d)/2,z0),(xe+.01,(b_+d)/2,z1)],.055,8,cap=False)
    return I
@piece('bath_shower',6.,2.6,7.4,[(-3.,3.,0,2.6,0,2.1),(-3.,-1.2,0,2.6,2.1,7.4)],src='Hooded spray bath of the kind Shanks and Doulton sold about 1910. That Titanic had this pattern is a guess',zc=3.2)
def _():
    tub(-2.86,3.0,1.36,1.18); y,b=1.36,1.14; x0,xe=-2.84,-1.18; I=hood(x0,xe,y,b,2.06,7.36)
    for z in(2.95,3.75,4.55,5.35): tube('fc_nick',[(p[0]+(.10 if 0<i<14 else 0),y+(p[1]-y)*.93,z) for i,p in enumerate(I)][1:-1],.036,6)   # needle spray rings
    for q in(3,11): tube('fc_nick',[(I[q][0]+.09,y+(I[q][1]-y)*.90,z) for z in(2.1,6.55)],.05,6,cap=False)
    a,c=[(I[q][0]+.09,y+(I[q][1]-y)*.90,6.55) for q in(3,11)]; tube('fc_nick',[a,(xe-.72,y,6.80),c],.045,6); lathe('fc_nick',[(.0,.16),(.06,.14),(.08,.08),(.36,.0),(.36,-.035),(0,-.045)],(xe-.72,y,6.62),14)
    box('fc_mah',-1.15,1.05,y+b-.24,y+b+.0,2.05,2.13); 
    for k,x in enumerate(np.linspace(-.92,.82,5)): lathe('fc_nick',[(.085,0),(.075,.03),(.035,.05),(.03,.17),(0,.18)],(x,y+b-.12,2.13),8); cross('fc_nick',UP(2.32),x,y+b-.12,0,.10); quad('fc_china',[(x-.10,y+b+.004,2.06),(x+.10,y+b+.004,2.06),(x+.10,y+b+.004,2.12),(x-.10,y+b+.004,2.12)],[(0,0)]*4)   # valves for hot, cold, shower, spray and waste
    waste(-2.92,2.42,1.9); [tube('fc_white',fil([(x,.10,7.15),(x,.10,2.5),(x,.30,2.3)],.2,3),.055,7,cap=False) for x in(-.75,-.40)]; shelf_w(.9,2.3,4.05); towel(1.7,.03,4.105,.8,.38,.26)
@far('bath_shower')
def _():
    LIB['bath_f']['far'](); y,b=1.36,1.14; P=[(-1.18-1.66*math.cos(t),y+b*math.sin(t)) for t in np.linspace(-np.pi/2,np.pi/2,6)]; loft('fc_bathout',[[(*p,z) for p in P] for z in(2.06,7.36)]); loft('fc_enam',[[(p[0]+.07,y+(p[1]-y)*.94,z) for p in P] for z in(2.06,7.36)])
@piece('bath_plain',5.6,2.4,2.,[(-2.8,2.8,0,2.4,0,2.)],src='Plainer bath for second and third class and crew. Deduced from Olympic\'s first class bath; not documented',zc=2.2)
def _():
    tub(-2.55,2.8,1.32,1.06,1.90,.42,'fc_enam','fc_iron',26); bath_taps(-1.9,.10,2.6,7.15,'fc_brass',spread=.30); waste(-2.66,1.32,2.05,'fc_brass'); tube('fc_brass',[(-2.6,1.32,.28),(-2.0,1.32,.30)],.05,6,cap=False)
    for k in range(4): box('fc_deal',.55+k*.27,.55+k*.27+.22,.30,2.34,1.985,2.035)   # slatted seat across the bath
    for y in(.36,2.20): box('fc_deal',.52,1.62,y,y+.09,1.93,1.985)
    towel(1.05,1.0,2.035,.8,.62,.22)
@far('bath_plain')
def _(): LIB['bath_f']['far']()
def seat(y0,z,up=True,a=.66,b=.80,m='fc_mah',n=24,yc=1.12):
    """wooden closet seat, egg-shaped hole, ogee back edge; hinged at y0"""
    O=[]; I=[]
    for t in np.linspace(0,2*np.pi,n+1): c,s=math.cos(t),math.sin(t); O.append((a*abs(c)**.85*np.sign(c),yc+b*(abs(s)**.92 if s>0 else -.92*abs(s)**.52))); I.append((a*.52*c,yc+.06+b*(.55 if s>0 else .47)*s))
    T=(lambda x,y,h:(x,y0+.03+h,z+(y-y0))) if up else (lambda x,y,h:(x,y,z+h)); h=.075
    for P0,P1,h0,h1 in((O,I,h,h),(I,O,0,0),(O,O,0,h),(I,I,h,0)): grid(m,[[T(*p,h0),T(*q,h1)] for p,q in zip(P0,P1)],[[(p[0]/2,p[1]/2),(q[0]/2,q[1]/2)] for p,q in zip(P0,P1)])
def pan(m='fc_china',n=18,plate_=True):
    """wash-down pedestal closet: tall round pan, waisted, moulded base"""
    if plate_: box('fc_slate',-.60,.60,.42,1.62,0,.045,skip='-z'); caps('fc_nick',UP(.09),[(x,y) for x in(-.40,.40) for y in(.62,1.40)],.045,.05,0,5)
    shell(m,[(0,1.02,.045,.50,.54,2.6),(0,1.02,.12,.50,.54,2.6),(0,1.01,.17,.40,.44,2.3),(0,1.00,.45,.31,.37,2.),(0,1.02,.80,.41,.52,2.),(0,1.06,1.10,.56,.74,2.1),(0,1.07,1.24,.60,.78,2.15),(0,1.07,1.30,.60,.78,2.15),(0,1.07,1.315,.55,.73,2.15)],n); shell(m,[(0,1.07,1.315,.55,.73,2.15),(0,1.07,1.30,.47,.64,2.1),(0,1.06,1.05,.42,.56,2.),(0,1.02,.80,.24,.30,2.)],n); add('fc_water',[(.25*math.cos(t),1.02+.31*math.sin(t),.83) for t in np.linspace(0,2*np.pi,11)[:-1]],[tuple(range(10))],[[(0,0)]*10])
    tube(m,[(0,.46,1.10),(0,.30,1.13)],.13,8,cap=False); tube(m,fil([(0,.70,.42),(0,.36,.55),(0,.30,.10)],.2,3),.17,8,cap=False)
def flush(x=.42,m='fc_nick',lever=True,top=7.15,z=3.05):
    """flush valve with its lever, and the pipes from above and to the pan"""
    tube('fc_white',[(x,.17,top),(x,.17,z+.7)],.055,7,cap=False); lathe('fc_white',[(.0,0),(.10,0),(.155,.05),(.155,.60),(.10,.68),(.06,.72),(0,.72)],(x,.19,z),10); [slab('fc_white',FY(),-x-.13,-x+.13,q,q+.07,0,.19) for q in(z+.86,5.6)]; tube('fc_white',fil([(x,.19,z),(x,.19,1.95),(0,.20,1.80),(0,.26,1.13)],.22,4),.05,7,cap=False)
    if lever: lathe_on(m,FY(.33),-x,z+.36,0,[(.06,0),(.05,.05),(.0,.06)],7); tube(m,[(x,.36,z+.36),(x-.04,.42,z+.36),(x-.42,.44,z+.30)],[.02,.022,.016],6); ball(m,(x-.44,.44,z+.295),.035,n=4,m=6)
def paper(x,z=2.45,m='fc_nick'):
    slab(m,FY(),-x-.22,-x+.22,z+.10,z+.20,0,.03); [tube(m,[(x+s*.20,.02,z+.15),(x+s*.20,.20,z)],.016,5) for s in(-1,1)]; tube('fc_paper',[(x-.17,.20,z),(x+.17,.20,z)],.115,10); box('fc_paper',x-.165,x+.165,.30,.312,z-.30,z,skip='+z')
@piece('wc_f',1.6,2.3,2.8,[(-.7,.7,0,1.9,0,2.6)],src='Modern Sanitation, Dec 1911 (Shanks): first class closet of Olympic, seat raised',zc=2.2)
def _(): pan(); seat(.36,1.36,True); [box('fc_brass',x-.05,x+.05,.30,.44,1.30,1.40) for x in(-.26,.26)]; flush(); paper(-.58); [tube('fc_nick',[(q,.0,5.35),(q,.13,5.33),(q,.17,5.45)],.02,5) for q in(-.62,-.48)]; slab('fc_nick',FY(),.44,.66,5.25,5.45,0,.025)
@piece('wc_s',1.6,2.3,2.8,[(-.7,.7,0,1.9,0,2.6)],src='The same pedestal closet with its seat down; second class use guessed',zc=2.2)
def _(): pan(); seat(.36,1.33,False); [box('fc_brass',x-.05,x+.05,.30,.42,1.30,1.40) for x in(-.26,.26)]; flush(m='fc_brass'); paper(-.58,m='fc_brass')
@piece('wc_t',1.6,2.3,2.8,[(-.7,.7,0,1.9,0,2.6)],src='Plain closet with fixed pine seat pads and no lever: third class closets flushed by themselves (S). Shape guessed',zc=2.2)
def _():
    pan('fc_china',16,False)
    for s in(-1,1): P=[(s*.30,.62),(s*.58,.70),(s*.62,1.10),(s*.54,1.52),(s*.26,1.62),(s*.36,1.12)]; plate('fc_pinet',UP(0),P if s>0 else P[::-1],1.32,1.40)
    flush(lever=False); slab('fc_deal',FY(),.40,.76,2.45,2.95,0,.10); slab('fc_paper',FY(),.43,.73,2.48,2.85,.10,.13)
@far('wc_f')
def _(): shell('fc_china',[(0,1.02,0,.46,.5,2.),(0,1.0,.45,.32,.38,2.),(0,1.07,1.3,.6,.78,2.)],7); poly('fc_mah',UP(1.33),oval(0,1.08,.62,.78,7),.0); box('fc_white',.37,.47,.12,.22,1.9,7.1); lathe('fc_white',[(.15,0),(.15,.66)],(.42,.19,3.05),5)
LIB['wc_s']['far']=LIB['wc_t']['far']=LIB['wc_f']['far']
def hole(m,F,a,b,c,e,P,d=0.,sc=(4,2)):
    """flat top a..b by c..e with an opening whose outline P runs anticlockwise from the +u side (its length divisible by 4)"""
    n=len(P); k=n//4; f=lambda q:(q[0]/sc[0],q[1]/sc[1]); K=[(b,e),(a,e),(a,c),(b,c)]; V=K+list(P); T=[]
    for i in range(4): T+=[(i,4+(i*k+j+1)%n,4+(i*k+j)%n) for j in range(k)]+[(i,(i+1)%4,4+((i+1)*k)%n)]
    add(m,[F(*q,d) for q in V],T,[[f(V[i]) for i in t] for t in T])
def basin(m,x,y,z,a,b,dep=.42,n=16):
    """oval bowl let into a top"""
    shell(m,[(x,y,z,a,b,2.2),(x,y,z-.04,a*.94,b*.94,2.2),(x,y,z-dep*.6,a*.74,b*.74,2.),(x,y,z-dep,a*.30,b*.30,2.)],n); add(m,[(x+a*.30*math.cos(t),y+b*.30*math.sin(t),z-dep) for t in np.linspace(0,2*np.pi,9)[:-1]],[tuple(range(8))],[[(0,0)]*8]); lathe('fc_nick',[(.055,0),(.05,.012),(0,.008)],(x,y,z-dep+.002),7)
def tap(m,x,y,z,s=1,h=.30):
    """pillar tap with a cross handle and a short nose"""
    lathe(m,[(.075,0),(.07,.03),(.042,.05),(.042,h-.08),(.055,h-.06),(.02,h),(.018,h+.05)],(x,y,z),7); tube(m,[(x,y,z+h*.55),(x,y+.18,z+h*.62),(x,y+.25,z+h*.42)],[.036,.030,.026],6); cross(m,UP(z+h+.055),x,y,0,.085,.016)
def trap(m,x,y,z,yw=.05):
    """nickel trap and waste under a basin"""
    tube(m,fil([(x,y,z),(x,y,z-.42),(x,y-.26,z-.46),(x,y-.26,z-.18),(x,yw,z-.18)],.13,4),.052,7,cap=False); lathe(m,[(.075,0),(.075,.06)],(x,y,z-.30),7); lathe_on(m,FY(0),-x,z-.18,0,[(.11,0),(.10,.03),(.05,.04)],8)
@piece('basin_f',2.,1.6,3.6,[(-1.,1.,0,1.6,0,2.75)],src='Modern Sanitation 1911 and The Ship Magnificent (S): marble top and back, deep basins, open nickel plumbing, iron brackets',zc=2.5)
def _():
    M_='fc_marb'; z=2.70; P=oval(0,.92,.70,.50,16); hole(M_,UP(z),-1.,1.,.0,1.56,P); mould(M_,FY(1.56),[(-1.,1.)],[(-.02,z-.13),(.015,z-.11),(.02,z-.05),(.0,z-.01),(-.01,z)]); rect(M_,DN(z-.13),-1.,1.,-1.54,0)
    for F,s in((PX(1.),1),(NX(-1.),-1)): rect(M_,F,*sorted((0*s,1.56*s)),z-.13,z); rect(M_,F,*sorted((0,.09*s)),z,z+.86)
    rect(M_,FY(.09),-1.,1.,z,z+.78,0); mould(M_,FY(.09),[(-1.,1.)],[(0,z+.78),(-.02,z+.84),(-.09,z+.86)]); basin('fc_china',0,.92,z,.70,.50); [tap('fc_nick',x,.28,z) for x in(-.42,.42)]; lathe('fc_nick',[(.05,0),(.045,.05),(0,.06)],(0,.27,z),7); tube('fc_nick',[(0,.27,z+.05),(.06,.42,z+.02),(.05,.55,z-.02),(.0,.80,z-.30)],.010,4,cap=False)
    trap('fc_nick',0,.92,z-.45); [tube('fc_nick',fil([(x,.28,z-.13),(x,.28,1.75),(x,.0,1.75)],.12,3),.036,6,cap=False) for x in(-.42,.42)]; [cross('fc_nick',FY(.30),-x,1.78,0,.07,.014) for x in(-.42,.42)]
    for x in(-.92,.92): plate('fc_white',PX(x-.03),[(.0,1.55),(.10,1.55),(.16,1.95),(.55,2.35),(1.25,2.46),(1.25,2.57),(0,2.57)],0,.06)
    shell('fc_soap',[(.76,.55,z,.01,.01,2.),(.76,.55,z+.01,.10,.07,2.6),(.76,.55,z+.06,.10,.07,2.6),(.76,.55,z+.075,.01,.01,2.)],8)
@far('basin_f')
def _(): box('fc_marb',-1,1,0,1.56,2.57,2.7); box('fc_marb',-1,1,0,.09,2.7,3.56,skip='-z'); poly('fc_china',UP(2.705),oval(0,.92,.68,.48,8),0); [box('fc_nick',x-.05,x+.05,.23,.45,2.7,3.05,skip='-z') for x in(-.42,.42)]; box('fc_white',-.95,-.89,0,1.2,1.9,2.57)
@piece('basin_t',2.,1.7,4.4,[(-1.,1.,0,1.6,0,2.7)],src='White basins in a row on iron brackets, as in the crew and third class wash places of liners of the time (S). Shape guessed',zc=2.5)
def _():
    J='fc_enam'; z=2.62; P=oval(0,.86,.72,.50,16,2.6); hole(J,UP(z),-.96,.96,.05,1.50,P); O=[(-.96,.05),(.96,.05),(.96,1.36),(.82,1.50),(-.82,1.50),(-.96,1.36)]; mould(J,FY(1.50),[(-.96,.96)],[(-.05,z-.24),(.03,z-.18),(.04,z-.05),(.0,z)]); [rect(J,F,*sorted((.05*s,1.50*s)),z-.24,z) for F,s in((PX(.96),1),(NX(-.96),-1))]; slab(J,FY(),-.96,.96,z,z+.52,0,.06); basin(J,0,.86,z,.72,.50,.40)
    for x in(-.40,.40):   # bib taps on the pipe behind
        lathe('fc_brass',[(.0,-.05),(.05,-.05),(.05,.10),(.02,.16)],(x,.32,3.42),7); tube('fc_brass',[(x,.12,3.42),(x,.50,3.42),(x,.54,3.24)],.036,6); cross('fc_brass',UP(3.59),x,.32,0,.085,.016)
    [tube('fc_white',[(-1.,.12,q),(1.,.12,q)],.05,6,cap=False) for q in(3.42,3.62)]; [slab('fc_white',FY(),u-.05,u+.05,3.33,3.72,0,.185) for u in(-.85,.85)]
    trap('fc_iron',0,.86,z-.42); tube('fc_iron',[(-1.,.16,1.45),(1.,.16,1.45)],.085,8,cap=False)
    for x in(-.86,.86): plate('fc_iron',PX(x-.025),[(.0,1.60),(.08,1.60),(.14,2.0),(.50,2.28),(1.30,2.34),(1.30,2.40),(0,2.40)],0,.05)
    box('fc_soap',.62,.86,.10,.24,z+.0,z+.075)
@far('basin_t')
def _(): box('fc_enam',-.96,.96,.05,1.5,2.4,2.62); poly('fc_slit',UP(2.625),oval(0,.86,.60,.40,8),0); box('fc_enam',-.96,.96,0,.06,2.62,3.14); box('fc_white',-1,1,.07,.17,3.37,3.47,skip='-x,+x'); box('fc_iron',-1,1,.08,.24,1.37,1.53,skip='-x,+x'); [box('fc_brass',x-.04,x+.04,.1,.5,3.38,3.5) for x in(-.4,.4)]
@piece('mirror_bar',2.,.5,5.8,(),src='Bevelled glass in a mahogany frame over a glass shelf; guess',zc=4.5)
def _():
    F=FY(); a,b,c,e=-.84,.84,4.05,5.72; frame('fc_mah',F,a,b,c,e,[(0,0),(.0,.055),(.04,.075),(.10,.055),(.13,.035)]); frame('fc_mirr',F,a+.13,b-.13,c+.13,e-.13,[(0,.035),(.055,.048)]); rect('fc_mirr',F,a+.185,b-.185,c+.185,e-.185,.048)
    slab('fc_glass',UP(3.80),-.80,.80,.03,.42,0,.03); [tube('fc_nick',[(x,0,3.72),(x,.36,3.79)],.022,5) for x in(-.6,.6)]; tube('fc_nick',[(-.8,.43,3.89),(.8,.43,3.89)],.014,4)
    for x in(-.35,.10): lathe('fc_glass',[(.085,0),(.10,.30),(.09,.30),(.078,.03),(0,.03)],(x,.22,3.83),9)
    box('fc_mah',.36,.60,.12,.26,3.83,3.88); box('fc_canv',.37,.59,.13,.25,3.88,3.94,skip='-z')
@far('mirror_bar')
def _(): F=FY(); slab('fc_mah',F,-.84,.84,4.05,5.72,0,.05); rect('fc_mirr',F,-.71,.71,4.18,5.59,.052); slab('fc_glass',F,-.8,.8,3.8,3.83,0,.4)
@piece('towel_c',1.7,.4,5.1,(),src='Roller towel; ordinary fitting, guess',zc=4.)
def _():
    F=FY(); slab('fc_mah',F,-.80,.80,4.62,4.86,0,.06); [slab('fc_mah',F,s*.72-.04,s*.72+.04,4.42,4.86,.06,.34) for s in(-1,1)]; tube('fc_deal',[F(-.70,4.58,.22),F(.70,4.58,.22)],.075,8,cap=False)
    pr=[(.31,4.55),(.29,4.64),(.22,4.67),(.15,4.64),(.13,4.55),(.11,3.4),(.12,2.62),(.17,2.55),(.24,2.55),(.29,2.62),(.32,3.4),(.31,4.55)]; grid('fc_towel',[[F(u,v+.0,d+.012*math.sin(u*9+v*1.3)*(v<4.3)) for d,v in pr] for u in np.linspace(-.56,.56,5)],[[(0,0)]*len(pr)]*5)
    for u in(-.46,.40): quad('fc_red',[F(u,2.70,.325),F(u+.06,2.70,.325),F(u+.06,4.5,.335),F(u,4.5,.335)],[(0,0)]*4)
# ---- housemaid's things
_m('brist',(.15,.10,.055),.95); _m('zinc',(.47,.48,.49),.5); _m('yarn',(.60,.57,.50),.95)
@piece('cleaners',1.9,1.15,5.1,[],src='Broom, scrubber, mop and two pails under a rail of pegs; ordinary cleaning gear, guess',zc=2.4)
def _():
    F=FY(); slab('fc_deal',F,-.90,.90,4.62,4.84,0,.07); [tube('fc_deal',[F(u,4.73,.06),F(u,4.80,.30)],.032,6) for u in(.70,.28,-.12,-.54)]
    tube('fc_deal',[(-.70,.24,.62),(-.72,.13,4.95)],.045,7); box('fc_deal',-1.0+.05,-.42,.14,.36,.46,.62); box('fc_brist',-.93,-.44,.12,.38,.02,.46)   # broom
    tube('fc_deal',[(-.27,.22,.42),(-.30,.13,4.90)],.042,7); box('fc_deal',-.47,-.07,.13,.33,.26,.42); box('fc_brist',-.46,-.08,.12,.34,.02,.26)          # deck scrubber
    tube('fc_deal',[(.10,.26,.62),(.12,.13,4.90)],.042,7); lathe('fc_yarn',[(0,.90),(.07,.86),(.12,.62),(.25,.12),(.23,.03),(0,.03)],(.10,.27,0),11)       # mop
    for x,y in((.58,.36),(.30,.80)):
        lathe('fc_zinc',[(.27,.02),(.36,.72),(.385,.74),(.385,.77),(.35,.77),(.262,.06),(0,.06)],(x,y,0),14); tube('fc_iron',[(x+.37*math.cos(a),y+.05*math.sin(a),.70-.34*math.sin(a)*0+.02+.30*abs(math.sin(a))) for a in np.linspace(0,math.pi,8)],.014,4)
    grid('fc_linen',[[F(-.54+u,4.72-v,.30+.02*math.sin(u*30)+.05*v) for v in(0,.5,1.1)] for u in(-.20,-.10,0,.10,.20)],[[(0,0)]*3]*5)                  # cloth on the last peg
@far('cleaners')
def _(): F=FY(); slab('fc_deal',F,-.90,.90,4.62,4.84,0,.07); [tube('fc_deal',[(x,.24,.1),(x,.13,4.9)],.05,4) for x in(-.7,-.28,.1)]; [box('fc_zinc',x-.3,x+.3,y-.3,y+.3,0,.74) for x,y in((.58,.36),(.30,.80))]
# ---- divisions
_m('obs',(.74,.77,.74),.36,0,'glaze'); _m('gspray','#C9C8BD',.16,0,'glaze')
def swingleaf(draw,x,y,deg,flip=1):
    """draw a leaf made round the z axis, then hang it at (x,y) turned by deg"""
    b={q:len(a['v']) for q,a in ACC.items()}; draw(); a=math.radians(deg); c,s=math.cos(a),math.sin(a)
    for q,A_ in ACC.items():
        if q[0]==GRP[0]: A_['v'][b.get(q,0):]=[np.c_[x+v[:,0]*c-v[:,1]*s,y+v[:,0]*s+v[:,1]*c,v[:,2]] for v in A_['v'][b.get(q,0):]]
def leaf_f():
    m='fc_mah'; edges(m,.10,1.92,.42,6.32)
    for F,_l in faces(.10):
        strips(m,F,0,1.92,.42,6.32,[(.34,1.58,2.95,5.95),(.34,1.58,.80,2.45)]); sunk(m,F,.34,1.58,2.95,5.95,.05,.04,.04,1); sunk(m,F,.34,1.58,.80,2.45,.05,.04,.04,1); slab('fc_nick',F,1.66,1.83,2.55,3.45,0,.014); knob(F,1.745,3.18,'fc_nick',.066); slab('fc_nick',F,1.58,1.80,3.72,3.90,0,.05)
def stall(ang,fclass=True):
    y1=4.5; h=6.62
    if fclass:   # mahogany framing with obscured glass under a flat arch and a strip of wire mesh above
        m='fc_mah'; T=.10; y2=y1-.14
        for x in(-1.40,1.40):   # each side wall is .10 thick and finished alike inside the closet and outside it
            for F,t in(((PX if x<0 else NX)(x),T),((NX if x<0 else PX)(x),0.)):
                S=1 if F(1,0,0)[1]>0 else -1; w=lambda a,b:tuple(sorted((a*S,b*S))); f=lambda u,v,d,F=F,t=t:F(u,v,d+t)
                strips(m,f,*w(0,y2),.30,h-.62,[(*w(.34,y1-.42),.72,2.75)]); sunk(m,f,*w(.34,y1-.42),.72,2.75,.05,.03,.035,1)
                p,q=w(.34,y1-.42); A_=[(p,3.05),(q,3.05)]+[((p+q)/2+(q-p)/2*math.cos(a),5.35+.42*math.sin(a)) for a in np.linspace(0,np.pi,11)]
                ring(m,f,A_,[(0,.0),(.02,.03),(.06,.03),(.08,-.02)]); poly('fc_obs',f,[(a-n[0]*.072,b-n[1]*.072) for (a,b),n in zip(A_,offs(A_,True))],.012)   # the glass ends where the bead covers it, so that its corners see the light
            F=(PX if x<0 else NX)(x); w=lambda a,b:tuple(sorted((a,b))) if x<0 else tuple(sorted((-a,-b)))
            slab(m,F,*w(0,y2),h-.62,h-.54,-.03,T+.03); rect('fc_mesh',F,*w(0,y2),h-.54,h-.10,T*.5,sc=(1,1)); slab(m,F,*w(0,y2),h-.10,h,-.03,T+.03)
        for x in(-1.40,1.10): box(m,x,x+.30,y1-.14,y1,.0,h)
        box(m,-1.10,1.10,y1-.14,y1,6.36,h); box(m,-1.40,1.40,y1-.18,y1+.05,h,h+.10); swingleaf(leaf_f,-.96 if 0 else .96,y1-.07,180-ang if 0 else 180+ang); 
        slab('fc_nick',FY(y1),-1.32,-1.18,3.55,3.75,0,.05)
    else:   # white steel plates between posts, clear of the floor
        m='fc_white'
        for x,F in((-1.40,PX(-1.40)),(1.40,NX(1.40))):
            s=1 if x<0 else -1; w=lambda a,b:tuple(sorted((a*s,b*s))); rect(m,F,*w(0,y1-.1),.55,6.3,.03); quad(m,[F(w(0,y1-.1)[0],.55,0),F(w(0,y1-.1)[1],.55,0),F(w(0,y1-.1)[1],.55,.03),F(w(0,y1-.1)[0],.55,.03)],[(0,0)]*4); [flange(F,*w(*q),.55,6.3,.05,d0=.03) for q in((.0,.25),(2.1,2.35))]; tube('fc_white',[F(w(0,y1)[0],6.32,.0),F(w(0,y1)[1],6.32,.0)],.06,7,cap=False)
        for x in(-1.40,1.16): box(m,x,x+.24,y1-.10,y1,.0,6.42)
        box(m,-1.16,1.16,y1-.10,y1,6.22,6.42)
        def lf():
            edges(m,.07,1.96,.62,6.05)
            for F,_l in faces(.07):
                rect(m,F,0,1.96,.62,6.05,0); [flange(F,a,b,.62,6.05,.03) for a,b in((0,.22),(1.74,1.96))]; [flange(F,.22,1.74,a,b,.03) for a,b in((.62,.84),(5.83,6.05))]; knob(F,1.72,3.2,'fc_brass',.06); slab('fc_brass',F,1.52,1.80,3.62,3.78,.03,.07)
                for k in range(5): quad('fc_slit',[F(.55,1.35+k*.14,.004),F(1.41,1.35+k*.14,.004),F(1.41,1.41+k*.14,.004),F(.55,1.41+k*.14,.004)],[(0,0)]*4)
        swingleaf(lf,.98,y1-.05,180+ang)
_SB=[(-1.4,-1.3,0,4.6,0,6.6),(1.3,1.4,0,4.6,0,6.6),(-1.4,1.4,0,2.0,0,2.8)]
@piece('stall_f',2.8,4.6,6.75,[*_SB,(-1.4,-.96,4.4,4.6,0,6.6),(.9,1.4,3.0,4.6,0,6.6)],src='Modern Sanitation, Dec 1911: closet division of Olympic, dark framing, obscured glass with a flat arch, wire mesh above, two-panel door with a long nickel plate. Door drawn ajar',zc=3.3)
def _(): pan(); seat(.36,1.33,False); [box('fc_brass',x-.05,x+.05,.30,.42,1.30,1.40) for x in(-.26,.26)]; flush(top=6.9); paper(-.80); stall(62)
@piece('stall_t',2.8,4.6,6.45,[*_SB,(-1.4,-.98,4.4,4.6,0,6.4),(.9,1.4,3.0,4.6,0,6.4)],src='Closet division in white steel, clear of the floor; guess for third class and crew',zc=3.2)
def _(): LIB['wc_t']['fn'](); stall(62,False)
for _n,_f,_c in(('stall_f_shut','stall_f',True),('stall_t_shut','stall_t',False)): piece(_n,2.8,4.6,6.7,[(-1.4,1.4,0,4.6,0,6.6)],src='The same with its door shut, nothing drawn inside',zc=3.2)(lambda c=_c:stall(0,c))
def _stfar(m,m2): F=FY(4.5); [box(m,x,x+.05,0,4.5,.3,6.5) for x in(-1.4,1.35)]; slab(m,F,-1.4,1.4,6.25,6.5,-.1,0); [slab(m,F,a,b,0,6.25,-.1,0) for a,b in((-1.4,-1.),(1.,1.4))]; rect(m2,F,-1.,1.,.45,6.25,-.06); rect(m2,BY(4.44),-1.,1.,.45,6.25,0)
for _n in('stall_f','stall_f_shut'): far(_n)(lambda:_stfar('fc_mah','fc_mah'))
for _n in('stall_t','stall_t_shut'): far(_n)(lambda:_stfar('fc_white','fc_join'))
def urinal(div,back,metal,top,cx=.80):
    """glazed stall with a hollow back, a rounded head, a channel in the floor and divisions at each side (half of each belongs to this unit)"""
    J='fc_china'; n=12; S=[(-cx*math.cos(t),.72-.60*math.sin(t)) for t in np.linspace(0,np.pi,n+1)]; loft(J,[[(x,y,z) for x,y in S] for z in(.16,3.30)]); rows=[[(x,.72-(.72-y)*math.cos(q),3.30+.52*math.sin(q)) for x,y in S] for q in np.linspace(0,np.pi/2*.92,4)]; loft(J,rows)
    F=FY(.72); [rect(J,F,a,b,.0,top,0) for a,b in((-.955,-cx),(cx,.955))]; P=[(x,3.30+.52*math.sin(math.acos(max(-1,min(1,x/cx))))*1.0) for x in np.linspace(cx,-cx,9)]; add(J,[F(*p,0) for p in[(-.955,top),(-.955,3.3),(.955,3.3),(.955,top)]]+[F(*p,0) for p in P],[(3,0,4+4)]+[(3,4+i+1,4+i) for i in range(4)]+[(0,4+i+1,4+i) for i in range(4,8)]+[(3,4,2),(0,1,4+8)],[[(0,0)]*3]*11)
    slab(J,FY(),-.955,.955,top,top+.10,0,.80); box(J,-.955,.955,.10,1.18,0,.16,skip='-z'); [box(metal,-.80,.80,.55+k*.10,.60+k*.10,.16,.185,skip='-z') for k in range(5)]; box('fc_slit',-.82,.82,.52,1.04,.155,.165,skip='-z')
    for x,Fx in((-1.,PX(-1.)),(1.,NX(1.))): s=1 if x<0 else -1; O=[(0,0),(1.16,0),(1.16,3.55),(1.08,3.92),(.86,4.14),(.55,4.22),(0,4.22)]; O=[(a*s,b) for a,b in O]; plate(div,Fx,O if s>0 else O[::-1],0,.045,sc=(2,2))
    tube(metal,[(-1.,.30,4.42),(1.,.30,4.42)],.042,7,cap=False); tube(metal,fil([(0,.30,4.42),(0,.62,4.40),(0,.62,3.72)],.16,3),.036,6,cap=False); lathe(metal,[(.0,.05),(.05,.04),(.17,.0),(.16,-.03),(0,-.03)],(0,.50,3.66),9)
@piece('urinal_f',2.,1.2,4.5,src='White glazed fireclay stalls with marble divisions in first and second class (The Ship Magnificent, S; Doulton). Form after the hollow-backed stalls of 1907 to 1912',zc=2.3)
def _(): urinal('fc_marb','fc_china','fc_nick',4.0)
@piece('urinal_t',2.,1.2,4.5,src='As the first class stall, with oiled slate divisions (S)',zc=2.3)
def _(): urinal('fc_slate','fc_china','fc_brass',4.0)
def _urfar(m): slab('fc_china',FY(),-.955,.955,0,4.1,.6,.72); rect('fc_porc',FY(),-.8,.8,.2,3.8,.73); [box(m,a,a+.05,0,1.16,0,4.2) for a in(-1.,.95)]; box('fc_china',-.95,.95,.7,1.18,0,.16)
far('urinal_f')(lambda:_urfar('fc_marb')); far('urinal_t')(lambda:_urfar('fc_slate'))
