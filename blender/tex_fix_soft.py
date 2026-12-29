"""Stuffed seats, piped cushions and woven cane at true size, for the corrected first class rooms. A room file runs this after the kit: exec(open('tex_fix_soft.py').read())
Every cloth is laid by the foot, so that a pattern keeps its real size on every seat. S is the size of one tile of the cloth (across, along)."""
def CANE(p='cane',bake=(.60,.44,.24),rough=.46):   # p: 'cane' natural straw, 'canw' stained white. cw close weave, cn open net, cl linked band, cr wound rail, cp plaited rail
    w=dict(k='enamel',cut=9.); mat('cw',tex=f'tf_{p}_weave.jpg',nrm='tf_cane_weave_n.png',rough=rough,ns=.8,two=True,bakecol=bake,web=w); mat('cr',tex=f'tf_{p}_wrap.jpg',nrm='tf_cane_wrap_n.png',rough=rough,ns=.9,bakecol=bake,web=dict(w,sharp=70)); mat('cp',tex=f'tf_{p}_plait.jpg',nrm='tf_cane_plait_n.png',rough=rough,ns=.9,bakecol=bake,web=dict(w,sharp=70))
    [mat(n,tex=f'tf_{p}_{t}.png',nrm=f'tf_cane_{t}_n.png',rough=rough,ns=.8,alpha=True,two=True,bakecol=bake,web=w) for n,t in(('cn','net'),('cl','link'))]
def spread(P):   # running length along a line of points
    P=np.asarray(P,float); return np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
def crail(m,pts,r,seg=8,rep=.25,flat=1.,o=0.,ends=False):   # wound or plaited rail. the seam of the pattern runs along the top; flat<1 presses it down
    P=np.asarray(pts,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; up=np.zeros_like(P); u=np.array((0,0,1.)) if abs(T[0][2])<.85 else np.array((0,1.,0))
    for i in range(len(P)): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-12; w_=np.array((0,0,1.))-T[i]*T[i][2]; l=np.linalg.norm(w_); u=u if l<.45 else (u*.35+w_/l*.65)/np.linalg.norm(u*.35+w_/l*.65); up[i]=u
    S_=np.cross(T,up); r=np.broadcast_to(r,(len(P),)); L=spread(P)/rep+o; A=-pi/2-np.linspace(0,2*pi,seg+1)
    grid(m,[[P[i]+r[i]*(math.cos(a)*S_[i]+flat*math.sin(a)*up[i]) for a in A] for i in range(len(P))],[[(L[i],k/seg) for k in range(seg+1)] for i in range(len(P))])
    if ends: [add(m,[P[k]+r[k]*(math.cos(a)*S_[k]+flat*math.sin(a)*up[k]) for a in A[:-1]],[tuple(range(seg))],[[(0,0)]*seg]) for k in(0,-1)]
def cpanel(m,top,bot,rep=(.5,.5),n=2,u0=0.,fit=False):   # flat or curved piece of weave between two lines of points, at true size. fit: one pattern from bottom to top (the linked band)
    A,B=np.asarray(bot,float),np.asarray(top,float); s=spread((A+B)/2)/rep[0]+u0; h=np.linalg.norm(B-A,axis=1); grid(m,[[A[i]+(B[i]-A[i])*q for q in np.linspace(0,1,n)] for i in range(len(A))],[[(s[i],q if fit else (A[i][2]+h[i]*q)/rep[1]) for q in np.linspace(0,1,n)] for i in range(len(A))])
def rbox(x0,x1,y0,y1,q=.12,n=4,f=0.,sides=3):   # outline of a cushion, anticlockwise from the right front. y1 is the front, f widens the front by so much each side
    X=lambda x,y:x+(1 if x>(x0+x1)/2 else -1)*f*(y-y0)/(y1-y0); C=[(x1-q,y1-q,0),(x0+q,y1-q,pi/2),(x0+q,y0+q,pi),(x1-q,y0+q,1.5*pi)]; O=[]
    for (a,b,t0),(c,d,_) in zip(C,C[1:]+C[:1]): O+=[(a+q*math.cos(t0+t),b+q*math.sin(t0+t)) for t in np.linspace(0,pi/2,n)]; e0=np.array(O[-1]); e1=np.array((c+q*math.cos(t0+pi/2),d+q*math.sin(t0+pi/2))); O+=[tuple(e0+(e1-e0)*t) for t in np.linspace(0,1,sides+1)[1:-1]]
    return [(X(x,y),y) for x,y in O]
def cushion(m,O,z0,z1,F=None,crown=.07,S=(1.,1.),off=(0.,0.),pipe='',pr=.016,lo=False,turn=False,under=False,soft=.05,pseg=6):
    """a stuffed squab. O outline seen from above, F puts (x,y,z) into the room, pipe: cloth of the cord round both edges"""
    F=F or (lambda x,y,z:(x,y,z)); O=[tuple(p) for p in O]; n=len(O); P=np.array(O); c=(P.max(0)+P.min(0))/2; h=(P.max(0)-P.min(0))/2; d=P-c; N=np.roll(P,-1,0)-np.roll(P,1,0); N=np.c_[N[:,1],-N[:,0]]; N/=np.linalg.norm(N,axis=1)[:,None]; N*=np.sign((N*d).sum(1).mean()); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.r_[P,P[:1]],axis=0),axis=1))]; H=z1-z0
    U=(lambda x,y:((y-c[1])/S[0]+off[0],-(x-c[0])/S[1]+off[1])) if turn else (lambda x,y:((x-c[0])/S[0]+off[0],(y-c[1])/S[1]+off[1])); z_=lambda p,k:z1-soft*.15+crown*(max(0,1-abs((p[0]-c[0])/h[0])**2.6)*max(0,1-abs((p[1]-c[1])/h[1])**2.6))**.62*min(1,(1-k)*7)+soft*.15*min(1,(1-k)*7)
    pf=[(-soft*.55,0),(0,.16),(soft*.32,.5),(0,.84),(-soft*.55,1.)] if not lo else [(-soft*.4,0),(0,.5),(-soft*.4,1.)]
    grid(m,[[F(*(P[i%n]+N[i%n]*a),z0+H*b) for a,b in pf] for i in range(n+1)],[[(s[i]/S[0]+off[0],(b*H)/abs(S[1])+off[1]+.37) for a,b in pf] for i in range(n+1)])
    E=P-N*soft*.55; ks=(1.,.95,.86,.70,.48,.25) if not lo else (1.,.6); V=[(*(c+(E[i]-c)*k),0) for k in ks for i in range(n)]+[(*c,0)]; V=[(x,y,z_((x,y),ks[min(j//n,len(ks)-1)] if j<n*len(ks) else 0.)) for j,(x,y,_) in enumerate(V)]; m_=len(ks); Q=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(m_-1) for i in range(n)]+[((m_-1)*n+i,(m_-1)*n+(i+1)%n,m_*n) for i in range(n)]
    add(m,[F(*v) for v in V],Q,[[U(*V[k][:2]) for k in f] for f in Q])
    if under: add(m,[F(*E[i],z0) for i in range(n)],[tuple(range(n))[::-1]],[[U(*E[i]) for i in range(n)][::-1]])
    if pipe and not lo:
        for z in((z1,z0) if H>.15 else (z1,)): cord(pipe,[F(*(E[i%n]+N[i%n]*pr*.6),z) for i in range(n+1)],pr,pseg)
def cord(m,pts,r,seg=6,rep=.06):   # covered cord or gimp
    P=np.asarray(pts,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]+1e-12; u=np.cross(T[0],(0,0,1.) if abs(T[0][2])<.9 else (1.,0,0)); G=[]; L=spread(P)/rep
    for i in range(len(P)): u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u)+1e-12; w=np.cross(T[i],u); G.append([P[i]+r*(math.cos(a)*u+math.sin(a)*w) for a in np.linspace(0,2*pi,seg+1)])
    grid(m,G,[[(L[i],k/seg) for k in range(seg+1)] for i in range(len(P))],flip=True)
def pad(m,F,us,v0,v1,S=(1.,1.),puff=.05,nv=5,off=(0.,0.),pipe='',pr=.014,lo=False,lens=None):
    """a padded panel fixed to the back or arm of a seat. F(u,v,d): u along, v up, d out of the pad; us: the values of u; v0,v1: numbers or functions of u; lens: true length at each u"""
    f0=v0 if callable(v0) else (lambda u:v0); f1=v1 if callable(v1) else (lambda u:v1); vs=np.linspace(0,1,2 if lo else nv); A=np.array([F(u,(f0(u)+f1(u))/2,0.) for u in us],float); L=spread(A) if lens is None else np.asarray(lens); a0=(us[0]+us[-1])/2; hu=(us[-1]-us[0])/2; mid=np.interp(a0,us,L); q=lambda u,t:puff*(max(0,1-abs((u-a0)/hu)**5)*max(0,1-abs(2*t-1)**(3 if not lo else 9)))**.5
    grid(m,[[F(u,f0(u)+(f1(u)-f0(u))*t,q(u,t)) for t in vs] for u in us],[[((L[i]-mid)/S[0]+off[0],(f0(u)+(f1(u)-f0(u))*t)/S[1]+off[1]) for t in vs] for i,u in enumerate(us)])
    if pipe and not lo: cord(pipe,[F(u,f1(u),.004) for u in us],pr); cord(pipe,[F(u,f0(u),.004) for u in us],pr)
