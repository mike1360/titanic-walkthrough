"""Textures for the corrected first class reception room, D Deck. tf_r* names.
Carpet and cushion pattern: traced from Rau's 1911 photograph of Olympic's room (the carpet by averaging 14 repeats after straightening the floor). Colours: White Star's own colour picture of about 1911."""
exec(open('tex_fix.py').read())
only=sys.argv[1:]; do=lambda n:not only or n in only; r_=np.random.default_rng(12)
# ---------------- heavy Axminster. one repeat is 1.022 ft (u, across the ship) by .899 ft (v, along it); the tile holds two by two
if do('carp'):
    # drawn from two photographs of Olympic's room: Harland & Wolff, 1913 (round cells in a dark net, a pale four-pointed star between every four, a wreath of small blossoms round a rosette)
    # and Rau, 1911 (the same wreath averaged over 14 repeats: a pair of blossoms on each side of one diagonal, small leaves on the other)
    CW,CH=2.044,1.798; W=1024; H=round(W*CH/CW/2)*2; K=4; w,h=W*K//2,H*K//2; m0=lambda:np.zeros((h,w),'u1'); gold,lite,dim,eye,sg_=m0(),m0(),m0(),m0(),m0(); u_=w/1.022   # u_: pixels to a foot
    X,Y=np.meshgrid((np.arange(w)+.5)/w-.5,(np.arange(h)+.5)/h-.5); d=((np.abs(X)/.5)**2.15+(np.abs(Y)/.5)**2.15)**(1/2.15)   # 1 where the round cells touch
    cell=np.clip((.900-d)*w*.25,0,1); star=np.clip((d-1.050)*w*.25,0,1)
    def both(f):   # the pattern looks the same when turned half round
        for sg in(0,1): wrapd(lambda ox,oy:f(lambda x,y:((1-x if sg else x)*w+ox,(1-y if sg else y)*h+oy),pi if sg else 0),w,h)
    def bloom(g,t,x,y,r,n,a,col=gold):   # a small round blossom of separate petals
        cx,cy=g(x,y); r*=u_; [fill(col,leaf(cx+.22*r*math.cos(q),cy+.22*r*math.sin(q),.86*r,.27*r,q)) for q in np.arange(n)*2*pi/n+a+t]; disc(eye,cx,cy,.30*r); disc(lite,cx,cy,.15*r)
    def spray(g,t,x,y,l,b,a,bend=.2,col=gold): cx,cy=g(x,y); fill(col,leaf(cx,cy,l*u_,b*u_,a+t,bend))
    def draw(g,t):
        bloom(g,t,.385,.245,.088,7,.2); bloom(g,t,.215,.375,.082,7,.6)                                     # the pair of blossoms
        bloom(g,t,.262,.225,.046,5,.1,dim)                                                                    # a bud between them
        for x,y,l,b,a,k in((.455,.330,.085,.018,-.65,.3),(.300,.330,.075,.017,2.6,-.3),(.300,.452,.090,.018,2.95,.3),(.480,.215,.105,.020,-.15,.35),(.495,.255,.080,.016,.35,-.3),(.135,.445,.085,.018,1.75,-.35),(.165,.480,.070,.015,1.15,.3)): spray(g,t,x,y,l,b,a,k)
        for x,y,l,b,a,k in((.610,.300,.085,.018,.10,.35),(.640,.345,.080,.017,.70,-.3),(.700,.270,.075,.016,.45,.3),(.735,.365,.085,.018,1.05,-.25),(.790,.330,.070,.015,.70,.3),(.815,.440,.075,.016,1.45,-.3),(.575,.345,.060,.014,-.9,.2),(.590,.225,.070,.016,.05,.3),(.680,.215,.070,.016,.55,-.3),(.770,.270,.070,.016,.95,.3),(.845,.355,.070,.016,1.35,-.3),(.340,.165,.060,.014,-2.2,.3),(.105,.330,.060,.014,-2.0,-.3)): spray(g,t,x,y,l,b,a,k,dim)
        for x,y in((.560,.205),(.690,.215),(.800,.255),(.875,.375),(.100,.250),(.250,.130),(.150,.565),(.225,.660)): disc(eye,*g(x,y),.014*u_)          # the small dark flecks of White Star's picture
        for x,y,r in((.655,.300,.040),(.775,.395,.042),(.560,.265,.034)): bloom(g,t,x,y,r,5,x*9)          # small blossoms carry the wreath round
    both(draw); c0=(.5*w,.5*h); R=.105*u_
    [fill(gold,leaf(c0[0]+.42*R*math.cos(q),c0[1]+.42*R*math.sin(q),.66*R,.24*R,q)) for q in np.arange(8)*pi/4+.39]; [fill(dim,leaf(c0[0]+.80*R*math.cos(q),c0[1]+.80*R*math.sin(q),.62*R,.17*R,q)) for q in np.arange(8)*pi/4+.78]; disc(eye,*c0,.40*R); disc(gold,*c0,.24*R); disc(eye,*c0,.10*R)
    def starfig(ox,oy):   # the star is plain, with a small dark cross and a bud in each arm
        for q,l in((0,.150),(pi,.150),(pi/2,.130),(-pi/2,.130)): fill(sg_,leaf(ox+.030*u_*math.cos(q),oy+.030*u_*math.sin(q),l*u_,.017*u_,q))
        disc(sg_,ox,oy,.022*u_)
    wrapd(starfig,w,h)
    bz=lambda m:np.tile(cv2.resize(np.asarray(m,'f4'),(W//2,H//2),interpolation=cv2.INTER_AREA),(2,2)); f=lambda m:bz(m)/255; cell,star=bz(cell),bz(star); gold,lite,dim,eye,sg_=map(f,(gold,lite,dim,eye,sg_))
    GR,DK,GD=hx('#6E2430'),hx('#3E121B'),hx('#9A7A45'); one=np.ones((H,W,3)); c=mixc(one*DK,one*GR,cell); ST=hx('#80463D'); c=mixc(c,one*ST,star)
    sh=cv2.GaussianBlur(np.maximum(gold,dim*.7)*cell,(0,0),4.); c=mixc(c,one*DK*1.25,np.clip(sh*1.5,0,1)*.46*cell); c=mixc(c,one*(GD*.45+GR*.55),np.clip(dim*1.05,0,1)*.85); c=mixc(c,one*GD*.92,np.clip(gold*1.1,0,1)*.94); c=mixc(c,one*DK*1.2,np.clip(eye*1.1,0,1)*.80); c=mixc(c,one*GD*1.1,lite*.9); c=mixc(c,one*(GR*.8+ST*.2),sg_*.75)
    c,ht=tufts(c,172,31,.15); c*=(.95+.10*fbm(H,W,5,6,3,32))[...,None]; save('tf_rcarp.jpg',c); nrm('tf_rcarp_n.png',ht*2.6,1.)
# ---------------- figured wool of the chair cushions: a repeat of 8 by 12 inches. traced from the back of the nearest chair
def strokes(W,H,K,draw):   # draw(m,g): right half, mirrored left and right and then up and down
    m=np.zeros((H*K,W*K),'u1')
    for sx in(1,-1):
        for sy in(1,-1):
            for ox in(0,1):
                for oy in(0,1): draw(m,lambda P,sx=sx,sy=sy,ox=ox,oy=oy:[((ox+sx*x/75.5)*W*K,(oy+sy*(y-1164.5)/113.)*H*K) for x,y in P])
    return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
if do('cush'):
    W,H,K=1024,1536,2; sk=lambda a:lambda P:[(x-955.0,y-.05*(x-955.)) for x,y in P]; U=W*K/75.5; q=sk(0)
    def fig(m,g):
        S=lambda P,a,b:taper(m,g(q(crom2(P,8))),a*U,b*U)
        S([(955.3,1126),(957.6,1133),(960.2,1139),(963.0,1144.5),(965.2,1150),(966.8,1155.5),(965.6,1160),(962.4,1162),(960.2,1160.4),(960.2,1157.6)],1.5,1.8); S([(966.4,1155.2),(963.4,1152.6),(960.0,1151.3),(957.8,1152.6)],1.5,1.0)     # the tall pointed arch and its hook
        fill(m,g(q(leaf(955.0,1154.5,11,1.15,-pi/2)))); S([(955.4,1113),(956.6,1116.5),(958.8,1122.8)],1.3,1.9)                                                                                                              # stem inside, bud over the point
        P=[(955+2.3*math.cos(t),1164.5+2.3*math.sin(t)) for t in np.linspace(-pi/2,pi/2,14)]; taper(m,g(q(P)),1.25*U,1.25*U)
        S([(970.2,1123.8),(971.8,1127.6),(972.8,1131.2),(970.4,1134.2),(966.6,1135.4),(964.6,1138.0),(964.2,1141.5)],1.6,.6); S([(964.6,1137.6),(962.2,1133.6),(961.4,1129.4),(963.0,1126.2),(965.8,1126.4),(966.2,1129.0),(964.6,1130.4)],1.9,1.3)   # left cup scroll
        S([(982.2,1124.0),(979.6,1126.8),(978.2,1130.4),(979.4,1133.8),(982.4,1135.6),(984.6,1138.4),(986.6,1142.0)],1.6,1.9); S([(984.4,1138.2),(988.4,1136.4),(989.8,1132.8),(988.4,1128.4),(985.4,1126.6),(983.9,1129.0),(985.4,1131.2)],1.7,1.2)   # right cup scroll
        S([(969.4,1123.4),(973.0,1122.8),(976.2,1122.8),(979.4,1122.9),(983.2,1123.6)],1.7,1.7); [fill(m,g(q(leaf(976.2+a*1.0,1123.0,l,.62,pi/2-a*.17)))) for a,l in((-3,4.0),(-1.5,4.8),(0,5.4),(1.5,4.8),(3,4.0))]; fill(m,g(q(leaf(975.4,1138.2,4.6,1.0,-pi/2))))
        S([(972.6,1142.0),(971.8,1139.6),(969.6,1138.8),(968.4,1141.4),(969.4,1146.0),(971.4,1150.4),(974.6,1154.4)],1.3,1.7); S([(977.0,1141.8),(978.0,1139.6),(980.2,1138.8),(981.4,1141.4),(980.2,1146.0),(977.8,1150.2),(974.6,1154.4)],1.3,1.7)      # heart
        S([(986.6,1141.0),(989.0,1145.0),(989.6,1150.0),(988.4,1155.6),(985.4,1160.4),(982.0,1162.4),(979.8,1160.8),(980.0,1157.4)],2.3,1.5); [fill(m,g(q(leaf(x,y,3.4,.75,a)))) for x,y,a in((988.6,1144.0,2.5),(989.4,1147.6,2.6),(989.4,1151.4,2.7),(984.0,1149.0,2.5))]                                 # long leaf
        S([(992.6,1117.4),(993.4,1115.0),(991.8,1113.4),(990.0,1115.2),(989.6,1119.0),(991.2,1124.0),(992.8,1129.0),(993.4,1135.0)],1.4,1.6); S([(993.0,1152.6),(992.0,1156.4),(990.4,1161.8)],1.2,2.0); fill(m,g(q(leaf(993.0,1162.0,7.5,.8,-pi/2))))        # finial between the arches
        [disc(m,*g(q([(x,1166.2)]))[0],a*U) for x,a in((993.,1.3),(988.4,.85),(984.8,.6))]; [fill(m,g(q(leaf(974.8,1165.5,4.6,1.05,a)))) for a in(-2.35,-.8)]
        S([(961.0,1112.2),(963.4,1115.8),(968.0,1117.6),(974.0,1118.0),(980.0,1117.2),(985.2,1115.4)],1.3,2.2); fill(m,g(q([(983.6,1115.8),(987.4,1112.0),(986.2,1115.6),(987.8,1119.4)])))
    f=strokes(W,H,K,fig); f=np.clip(f*1.15,0,1); th,over=threads(W,176,264,5,H,.5,'weft'); th2,ov2=threads(W,176,264,6,H,.5,'plain'); hh=np.where(f>.5,th2*1.15+.25,th); hh=cv2.GaussianBlur(hh.astype('f4'),(0,0),.8)
    G,F=hx('#5F7D5C'),hx('#8E9A74'); wx=r_.normal(0,.05,264)[(np.arange(H)/H*264).astype(int)][:,None]+r_.normal(0,.04,176)[(np.arange(W)/W*176).astype(int)][None]; c=mixc(np.ones((H,W,3))*G*.96,np.ones((H,W,3))*F,f*(.80+.20*th2)); c*=((.62+.42*hh/hh.max()*1.25)*(1+wx)*(.95+.10*fbm(H,W,60,40,3,33)))[...,None]; e=np.clip(cv2.GaussianBlur(f,(0,0),3)-f,0,1); c*=(1-.28*e)[...,None]; save('tf_rcush.jpg',c); nrm('tf_rcush_n.png',hh*2.6+cv2.GaussianBlur(f,(0,0),1.6)*2.2,1.)
    # plain cord in the ground colour
    W=128; X,Y=np.meshgrid((np.arange(W)+.5)/W,(np.arange(W)+.5)/W); p=(X*2+Y*2)%1; s=.55+.5*np.sqrt(np.clip(1-(2*p-1)**2,0,1)); [save(n,np.ones((W,W,3))*hx(h_)*s[...,None]) for n,h_ in(('tf_cord_g.jpg','#6C8562'),('tf_cord_t.jpg','#C08A6A'),('tf_cord_b.jpg','#8FA2B0'),('tf_cord_r.jpg','#7A4232'))]; nrm('tf_cord_n.png',s*9,1.)
# ---------------- floral wool damask of the sofas and grandfather chairs: big leaves and blossoms, 21 inches across, a half drop
if do('sofa'):
    W=1024; K=2; N=W*K; f=np.zeros((N,N),'u1'); g_=np.zeros((N,N),'u1'); v_=np.zeros((N,N),'u1'); rs=np.random.default_rng(21); jobs=[]
    def petal(cx,cy,r,a,w,no=.16): t=np.linspace(-1,1,15); q=r*(1-no*np.exp(-(t/.22)**2))*(1-abs(t)**3.2*.55); P=[(cx+R_*math.cos(a+w*u),cy+R_*math.sin(a+w*u)) for u,R_ in zip(t,q)]; return [(cx+.10*r*math.cos(a),cy+.10*r*math.sin(a))]+P
    def flower(cx,cy,r,a):   # a full-blown peony: rings of notched petals, each edged with the ground
        for q,n,wd in((1.,9,.46),(.78,8,.50),(.55,7,.54),(.34,5,.70)):
            for t in np.arange(n)*2*pi/n+q*4+a: P=petal(cx,cy,r*q,t,wd); fill(g_,P,255); fill(v_,P,0); line(v_,P,N*.0036,255,True); [line(v_,[(cx+r*q*k*math.cos(t+e),cy+r*q*k*math.sin(t+e)) for k in(.55,.80)],N*.0020) for e in(-.17,0,.17)]
        disc(v_,cx,cy,r*.10)
    def lf(x,y,l,w,a,b):   # a leaf with a toothed edge and a clear midrib
        t=np.linspace(0,1,40); C=np.c_[t*l,b*l*t*t]; T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; M=np.c_[-T[:,1],T[:,0]]; th_=1-.16*((t*7)%1); e=(w*np.sin(pi*t**.72)*th_)[:,None]; c_,s_=math.cos(a),math.sin(a); X_=lambda Q:[(x+p*c_-q*s_,y+p*s_+q*c_) for p,q in Q]; P=X_(np.r_[C+M*e,(C-M*e)[::-1]]); fill(f,P); fill(v_,P,0); line(v_,P,N*.0022,150,True); taper(v_,X_(C[2:37]),N*.0050,N*.0018)
        for i in(8,14,20,26,31): w_=float(e[i,0])*.74; [line(v_,X_([C[i],C[i]+T[i]*w_*.75+M[i]*sg*w_]),N*.0019) for sg in(-1,1)]
    def branch(ox,oy,mi):
        S=lambda t:np.array((ox+mi*(.135*math.sin(2*pi*t)+.03*math.sin(4*pi*t+.6))*N,oy+t*N)); st=[S(t) for t in np.linspace(-.02,1.02,90)]; taper(f,st,N*.0085,N*.0085)
        for t,l,w,a,b in((.03,.150,.040,.35,.35),(.07,.135,.036,2.75,-.35),(.13,.165,.043,-.35,-.35),(.36,.150,.040,2.5,.4),(.41,.165,.043,.55,-.4),(.47,.140,.036,3.4,.35),(.54,.160,.042,.15,.4),(.60,.150,.040,2.6,-.4),(.66,.150,.040,3.6,.4),(.86,.155,.040,.75,.4),(.91,.140,.036,2.3,-.35),(.96,.150,.040,-.25,.35)): x,y=S(t); lf(x,y,l*N,w*N,a if mi>0 else pi-a,b*mi)
        for t,l,a in((.18,.17,2.9),(.70,.17,.2),(.48,.14,-.6)):   # side twigs with buds
            x,y=S(t); a=a if mi>0 else pi-a; P=crom2([(x,y),(x+l*.45*N*math.cos(a-.35*mi),y+l*.45*N*math.sin(a-.35*mi)),(x+l*N*math.cos(a+.15*mi),y+l*N*math.sin(a+.15*mi))],8); taper(f,P,N*.006,N*.004); q=P[-1]; lf(P[7][0],P[7][1],.075*N,.021*N,a+.9*mi,.3); lf(P[10][0],P[10][1],.070*N,.020*N,a-.9*mi,-.3); flower(*q,.043*N,a)
        for t,r,a in((.25,.098,.2),(.77,.108,1.3)): x,y=S(t); flower(x,y,r*N,a)
        flower(*(S(.02)+(mi*.0,0)),.060*N,.6)
    def all_(ox,oy): branch(ox+.25*N,oy,1); branch(ox+.75*N,oy+.5*N,-1); branch(ox+.75*N,oy-.5*N,-1)
    wrapd(all_,N); z=lambda m:cv2.resize(m,(W,W),interpolation=cv2.INTER_AREA).astype('f4')/255; f,g_,v_=z(f),z(g_),z(v_); fig=np.clip(np.maximum(f*.86,g_)*(1-.75*v_),0,1); th,_=threads(W,256,256,7,W,.4,'satin'); th2,_=threads(W,256,256,8,W,.4,'weft'); hh=np.where(fig>.5,th2,th); G,F=hx('#54704E'),hx('#879870')
    c=mixc(np.ones((W,W,3))*G,np.ones((W,W,3))*F,fig*(.82+.18*th2)); c=mixc(c,np.ones((W,W,3))*hx('#A5AC8A'),g_*(1-v_)*.45); c*=((.72+.34*hh)*(.95+.10*fbm(W,W,40,40,3,34))*(1-.25*np.clip(cv2.GaussianBlur(fig,(0,0),4)-fig,0,1)))[...,None]; save('tf_rsofa.jpg',c); nrm('tf_rsofa_n.png',cv2.GaussianBlur(hh,(0,0),.7)*1.6+cv2.GaussianBlur(fig,(0,0),1.8)*2.6,1.)
# ---------------- plain silk velvet for the loose cushions, light with the lie of the pile
if do('velv'):
    W=512; fi=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(W,W)).astype('f4'),(0,0),1.,borderType=cv2.BORDER_REFLECT); fi/=fi.std(); cl=fbm(W,W,4,4,4,35); [save(n,np.ones((W,W,3))*hx(h_)*((.93+.14*cl)*(1+.045*fi))[...,None]) for n,h_ in(('tf_velv_t.jpg','#B0876C'),('tf_velv_b.jpg','#74898A'))]; nrm('tf_velv_n.png',fi*.9+cl*6,1.)
# ---------------- the Oriental rug at the foot of the stairs, 6.2 by 9.2 ft: dark field, paler border (White Star's own picture). the drawing of the figures is ours
if do('rug'):
    W,H=1366,2028; K=2; ft=W/6.2; C=lambda h:hx(h); c=np.ones((H*K,W*K,3),'f4'); f_=ft*K; NV,TN,BR,RS,BL,CR=[C(h) for h in('#2E2A3C','#B59A84','#5C2C2E','#8A4A42','#4C5870','#CDBB9E')]
    def band(d0,d1,col): cv2.rectangle(c,(int(d0*f_),int(d0*f_)),(int(W*K-d0*f_),int(H*K-d0*f_)),[float(v) for v in col],-1)
    P_=lambda p,col:cv2.fillPoly(c,P8(p),[float(v) for v in col],AA,4); D_=lambda x,y,r,col:cv2.circle(c,(int(x*16),int(y*16)),int(r*16),[float(v) for v in col],-1,AA,4)
    for d,col in((0,NV),(.13,TN),(.29,BR*.8),(.33,BR),(.95,NV),(1.0,TN),(1.14,NV),(1.20,NV)): band(d,0,col)
    def ros(x,y,r,a=0,cols=(CR,NV,RS)):   # small knotted rosette with eight square petals
        [P_([(x+r*q*math.cos(a+t+e),y+r*q*math.sin(a+t+e)) for q,e in((.25,0),(.80,-.30),(1.,0),(.80,.30))],cols[0]) for t in np.arange(8)*pi/4]; D_(x,y,r*.42,cols[1]); D_(x,y,r*.22,cols[2])
    def walk(d,step,fn):   # evenly round a border whose middle lies d from the edge
        X0,Y0,X1,Y1=d*f_,d*f_,W*K-d*f_,H*K-d*f_; nx=round((X1-X0)/f_/step/2)*2; ny=round((Y1-Y0)/f_/step/2)*2; k=0
        for (xa,ya),(xb,yb),n,a in(((X0,Y0),(X1,Y0),nx,0),((X1,Y0),(X1,Y1),ny,pi/2),((X1,Y1),(X0,Y1),nx,pi),((X0,Y1),(X0,Y0),ny,1.5*pi)):
            for i in range(n): fn(xa+(xb-xa)*i/n,ya+(yb-ya)*i/n,a,i); k+=1
    dia=lambda x,y,r,col,s=1.:P_([(x+r,y),(x,y+r*s),(x-r,y),(x,y-r*s)],col)
    walk(.21,.145,lambda x,y,a,i:dia(x,y,.050*f_,RS if i%2 else NV)); walk(1.07,.125,lambda x,y,a,i:dia(x,y,.044*f_,NV if i%2 else RS))
    def main_(x,y,a,i):
        ca,sa=math.cos(a),math.sin(a); G_=lambda u,v:(x+(u*ca-v*sa)*f_,y+(u*sa+v*ca)*f_)
        if i%2==0: ros(x,y,.185*f_,a,(TN,NV,CR)); [ros(*G_(u,v),.055*f_,a,(BL,CR,RS)) for u,v in((.24,.19),(-.24,.19),(.24,-.19),(-.24,-.19))]
        else:
            [P_([G_(sg*p,q*k+.0) for p,q in((.02,0),(.09,.10),(.20,.16),(.30,.10),(.24,.02),(.12,.03))],col) for sg in(-1,1) for k,col in((1,BL),(-1,RS))]; dia(x,y,.075*f_,CR); dia(x,y,.040*f_,NV)
    walk(.64,.40,main_)
    x0,y0,x1,y1=1.28*f_,1.28*f_,W*K-1.28*f_,H*K-1.28*f_; cx,cy=W*K/2,H*K/2; fld=np.zeros((H*K,W*K),'u1')
    nx,ny=9,15   # field: a small all-over figure, only a little lighter than the ground
    for j in range(ny+1):
        for i in range(nx+1):
            x,y=x0+(x1-x0)*i/nx,y0+(y1-y0)*j/ny
            if (i+j)%2==0: ros(x,y,.095*f_,0,(NV*.35+RS*.65,NV,NV*.3+TN*.7))
            else: [P_([(x+sx*p*f_,y+sy*q*f_) for p,q in((.01,.02),(.10,.045),(.14,.11),(.05,.09))],NV*.55+(BL if sx*sy>0 else TN*.55)*.45) for sx in(-1,1) for sy in(-1,1)]
    med=lambda k,col:P_([(cx+k*p*f_*sx,cy+k*q*f_*sy) for sx,sy,pts in((1,1,((1.02,0),(.86,.30),(.62,.46),(.52,.86),(.24,1.14),(0,1.62))),(-1,1,((0,1.62),(.24,1.14),(.52,.86),(.62,.46),(.86,.30),(1.02,0))),(-1,-1,((1.02,0),(.86,.30),(.62,.46),(.52,.86),(.24,1.14),(0,1.62))),(1,-1,((0,1.62),(.24,1.14),(.52,.86),(.62,.46),(.86,.30),(1.02,0)))) for p,q in pts],col)
    med(1.06,TN); med(1.0,BR*.85); med(.74,TN*.8); med(.70,NV*1.1); med(.36,RS); ros(cx,cy,.26*f_,0,(CR,NV,TN)); [ros(cx+u*f_,cy+v*f_,.10*f_,0,(TN,NV,RS)) for u,v in((.42,0),(-.42,0),(0,.62),(0,-.62),(.30,.42),(-.30,.42),(.30,-.42),(-.30,-.42),(0,1.28),(0,-1.28),(.82,0),(-.82,0))]
    c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA); ab=np.interp(np.arange(H),np.linspace(0,H,18),r_.normal(1,.045,18)).astype('f4'); c=c*ab[:,None,None]; c,ht=tufts(c,W//3,41,.10,H//3); save('tf_rrug.jpg',c*(.93+.14*fbm(H,W,9,7,3,42))[...,None]); nrm('tf_rrug_n.png',ht*.9,1.)
# ---------------- the tapestry: the hunting scene as the 1911 photograph shows it, its border now red and gold as White Star's picture has it, drawn up in separate wools
if 'tap' in only:   # no longer used: tex_tapestry.py draws the piece now
    o=cv2.imread('tex/s_tap.jpg').astype('f4')/255; h0,w0=o.shape[:2]; W,H=1536,1194; X,Y=np.meshgrid((np.arange(W)+.5)/W,(np.arange(H)+.5)/H); bx,by=.0815,.105; L=(o[...,::-1]**2.2).astype('f4'); ins=L[int(.092*h0):int(.908*h0),int(.071*w0):int(.929*w0)]; ins=cv2.GaussianBlur(ins,(0,0),1.6); pic=cv2.resize(ins,(W,H),interpolation=cv2.INTER_CUBIC)
    # the photograph only gives broad tones of the picture. they are filled here the way a verdure tapestry is worked: thousands of small two-toned leaves and upright hatchings, each in the colour found at its place. no figure is added
    n=np.random.default_rng(8).normal(0,1,(H,W)).astype('f4'); hat=cv2.GaussianBlur(n,(0,0),sigmaX=1.0,sigmaY=9); hat/=hat.std(); lf_=fbm(H,W,26,34,3,43)-.5; pic=np.clip(pic*1.12+(pic-cv2.GaussianBlur(pic,(0,0),26))*.60,.011,1); r_=np.random.default_rng(11); K=2; big=cv2.resize(pic**(1/2.2),(W*K,H*K),interpolation=cv2.INTER_LINEAR); big=np.clip(big,0,1)
    lum=pic.mean(2); green=np.clip((pic[...,1]*1.02-pic[...,0])/(lum+.01)*6+.55,0,1); dark=np.clip(1.25-lum*4.2,0,1); foli=cv2.GaussianBlur(np.maximum(green*.75,dark),(0,0),9)
    def pick(x,y,q): xx=int(np.clip(x+r_.normal(0,q),0,W-1)); yy=int(np.clip(y+r_.normal(0,q),0,H-1)); return pic[yy,xx]
    def put(P,c): cv2.fillPoly(big,P8([(a*K,b*K) for a,b in P]),tuple(float(v) for v in np.clip(c,0,1)**(1/2.2)),AA,4)
    for cnt,l0,l1,w_,sp in((2600,30,44,.17,7),(9000,18,28,.19,5),(15000,10,17,.21,4)):
        for x,y in zip(r_.uniform(0,W,cnt),r_.uniform(0,H,cnt)):
            f_=foli[int(y),int(x)]
            if r_.random()>f_*1.1+.10: continue
            c=pick(x,y,sp)*r_.choice((.62,.84,1.05,1.36),p=(.24,.30,.28,.18)); a=r_.normal(-pi/2,.95); l=r_.uniform(l0,l1); bd=r_.uniform(-.30,.30); L_=leaf(x,y,l,w_*l,a,bd); k=len(L_)//2; put(L_,c*.86); put(L_[:k]+[L_[k],L_[0]],c*1.16)
    for x,y in zip(r_.uniform(0,W,30000),r_.uniform(0,H,30000)):   # hatchings, longer and quieter in the light parts
        if r_.random()<foli[int(y),int(x)]*.85: continue
        l=r_.uniform(9,30); w=r_.uniform(1.1,2.3); c=pick(x,y,3.5)*r_.choice((.80,.92,1.08,1.20)); put([(x-w,y-l/2),(x+w*.2,y-l/2-3),(x+w,y+l/2),(x-w*.2,y+l/2+3)],c)
    pic=cv2.resize(big,(W,H),interpolation=cv2.INTER_AREA)
    q=pic.reshape(-1,3).astype('f4'); cv2.setRNGSeed(3); _,lb,cen=cv2.kmeans(q[::17],30,None,(3,24,.001),2,cv2.KMEANS_PP_CENTERS); d=((q[:,None]-cen[None])**2).sum(-1).argmin(1); lab=d.reshape(H,W).astype('u1'); c=(cen[lab]**2.2).astype('f4')
    RD,GD=hx('#8A3A32'),hx('#B8924E'); K=2; m=np.zeros((H*K,W*K),'u1'); m2=m.copy(); b_=by*H*K/2
    def orn(x,y,a,sg):   # a running leaf scroll
        r=b_*.50; T=lambda P:[(x+p*math.cos(a)-q*sg*math.sin(a),y+p*math.sin(a)+q*sg*math.cos(a)) for p,q in P]; taper(m,T(crom2([(-1.55*r,.75*r),(-.9*r,.2*r),(-.2*r,-.62*r),(.55*r,-.45*r),(.62*r,.25*r),(.05*r,.42*r),(-.18*r,.02*r)],8)),b_*.09,b_*.15); disc(m,*T([(-.02*r,.10*r)])[0],b_*.13); [fill(m,T(leaf(px*r,py*r,l*r,w*r,t,.35))) for px,py,l,w,t in((-.8,.10,.75,.17,-1.9),(-.45,-.30,.70,.16,.95),(.52,-.42,.85,.19,-.55),(.62,.10,.70,.16,.6),(-1.2,.45,.55,.13,.9))]; fill(m2,T(leaf(1.15*r,.10*r,.60*r,.17*r,.2,-.3)))
    nx,ny=16,12; [orn((i+.5)*W*K/nx,y,0 if i%2 else 0,1 if i%2 else -1) for i in range(nx) for y in(b_,H*K-b_)]; [orn(x,(j+.5)*H*K/ny,pi/2,1 if j%2 else -1) for j in range(1,ny-1) for x in(bx*W*K/2,W*K-bx*W*K/2)]
    z=lambda a:cv2.resize(a,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255; m,m2=z(m),z(m2); e=np.minimum(np.minimum(X,1-X)/bx,np.minimum(Y,1-Y)/by); shd=(1+.10*hat+.25*lf_)[...,None]; bd=mixc(np.ones((H,W,3))*RD,np.ones((H,W,3))*GD,np.clip(m*1.1,0,1)); bd=mixc(bd,np.ones((H,W,3))*hx('#C8AE78'),m2)*shd; bd=np.where(((e>.84)|(e<.13))[...,None],np.ones((H,W,3))*GD*shd*.92,bd); bd=np.where((((e>.80)&(e<.85))|((e>.12)&(e<.165))|(e>.965)|(e<.035))[...,None],np.ones((H,W,3))*hx('#3A2420'),bd); c=np.where((e<1)[...,None],bd,c)
    rib=np.abs(np.sin(pi*(Y*H)/4))**.8; tk=.5+.5*np.sin(pi*(X*W)/2.5+pi*np.floor(Y*H/4)); c=c*((.74+.30*rib)*(.95+.07*tk)*(1+.05*n))[...,None]; save('tf_rtap.jpg',c); nrm('tf_rtap_n.png',rib*2.2+tk*.5,1.)
sheet([n for n in('tf_rcarp.jpg','tf_rcush.jpg','tf_rsofa.jpg','tf_velv_t.jpg','tf_rrug.jpg','tf_rtap.jpg') if os.path.exists('tex/'+n)],'out/tf_recep.jpg',3,640)
