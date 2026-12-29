# cane seats for exec() in a room file, after tex_fix_soft.py and CANE(). SQ: cloth or leather of the loose squab, its cord, size of its pattern in feet. Every kind drawn once near and once plain (name~). u right, d the way the seat faces, v up
SQ=['leather','hidep',(.667,1.)]
smo=lambda q:(lambda q:q*q*(3-2*q))(min(1.,max(0.,q)))
def plan_(a,d0,d1,q,f,bow):   # U-shaped line of a chair, from the left front round the back to the right front, and how far each point belongs to the back
    L=[(-a,y,0.) for y in np.linspace(d1,d0+q,9)[:-1]]+[(-a+q-q*math.cos(t),d0+q-q*math.sin(t),t/(pi/2)) for t in np.linspace(0,pi/2,9)]; B=[(x,d0,1.) for x in np.linspace(-a+q,a-q,17)[1:-1]]; P=np.array(L+B+[(-x,y,k) for x,y,k in L[::-1]]); P[:,0]*=1+f*(P[:,1]-d0)/(d1-d0); P[:,1]-=bow*P[:,2]*np.clip(1-(P[:,0]/(a-q*.5))**2,0,1); return P[:,:2],P[:,2]
class Cane:   # one woven body: points by running length t, heights by functions
    def __init__(s,C,H): s.C=C; s.L=spread(np.c_[C,C[:,0]*0]); s.H=H; s.T=np.gradient(C,axis=0); s.T/=np.linalg.norm(s.T,axis=1)[:,None]; s.N=np.c_[s.T[:,1],-s.T[:,0]]; s.N*=np.sign((s.N*(C-C.mean(0))).sum(1).mean())
    def p(s,t,z,o=0.): f=lambda A:float(np.interp(t,s.L,A)); return (f(s.C[:,0])+o*f(s.N[:,0]),f(s.C[:,1])+o*f(s.N[:,1]),z(t) if callable(z) else z)
    def h(s,t): return float(np.interp(t,s.L,s.H))
    def ln(s,z,ts,o=0.): return [s.p(t,z,o) for t in ts]
    def pan(s,m,z1,z0,a,b,o=0.,n=None,k=2): ts=np.linspace(a,b,n or max(2,round((b-a)*5)+1)); cpanel(m,s.ln(z1,ts,o),s.ln(z0,ts,o),dict(cw=(.5,.5),cn=(.376,.376),cl=(.47,1.))[m],n=k,u0=a/dict(cw=.5,cn=.376,cl=.47)[m],fit=m=='cl')
def base(B,lo,xf,yf,posts):   # what all seats share below the cushion: open band, close weave, plaited rail, open skirt, wound legs with bent brackets
    E=B.L[-1]; k=6 if lo else None; seg=4 if lo else 8; B.pan('cn',1.74,1.48,0,E,n=k); B.pan('cw',1.48,.88,0,E,n=k); B.pan('cn',.88,.64,0,E,n=k); ts=np.linspace(0,E,7 if lo else 33); crail('cp',B.ln(1.03,ts,.012),.040,4 if lo else 7,.5); crail('cr',B.ln(.62,ts),.042,4 if lo else 6)
    fr=lambda v,o=0.:[(-xf,yf+o,v),(-xf*.4,yf+.035+o,v),(xf*.4,yf+.035+o,v),(xf,yf+o,v)]; cpanel('cw',fr(1.03),fr(.88)); cpanel('cn',fr(.88),fr(.64),(.376,.376)); crail('cp',fr(1.03,.012),.040,4 if lo else 7,.5); crail('cr',fr(.62),.042,4 if lo else 6)
    if not lo: [crail('cr',B.ln(z,ts,.008),.016,4) for z in(1.74,1.48,.88)]; crail('cr',fr(.88,.008),.016,4)
    for t in posts:
        x,y,_=B.p(t,0.,.012); x1,y1=x*1.035,y*1.045; crail('cr',[(x,y,.64),(x1,y1,.32),(x1,y1,.03)],[.052,.052,.040],seg)
        if lo: continue
        lathe('brass',[(.040,.05),(.046,.03),(.040,.0),(0,.0)],(x1,y1,0),8)
        for vx,vy in((-math.copysign(1,x),0),(0,-math.copysign(1,y))): crail('cr',crom([(x1,y1,.24),(x1+vx*.055,y1+vy*.055,.38),(x1+vx*.16,y1+vy*.16,.50),(x1+vx*.36,y1+vy*.36,.575)],3),.022,5)
def boxseat(name,lo,a=1.0,d0=-.92,d1=.84,c0=3.0,c1=2.78,arm=2.06,high=False,q=.30,cuts=(.44,.72),mid=False):   # shaped crest, a band of linked cane under it, flat hollow arms of close weave
    GRP[0]='i_'+name+('~' if lo else ''); C,K=plan_(a,d0,d1,q,.05,.05); ya=.02 if high else d0+q+.10; cr=lambda x:c1+(c0-c1)*smo(1-abs(x)/(a*.92))
    H=np.array([arm+(cr(x)*(1 if k>.5 else .955)-arm)*smo((ya-y)/.42) if high else arm+.05*smo((d1-y)/1.6)+(cr(x)-arm-.05)*smo((k-.10)/.55) for (x,y),k in zip(C,K)]); B=Cane(C,H); E=B.L[-1]; M=E/2; wb=M-B.L[int(np.argmax(K>=1))]; tc=wb+q*.80; ta=float(B.L[int(np.argmax(C[:,1]<=ya))]); W_=.27; nz=(lambda n:3 if lo else n)
    top=lambda t:B.h(t)-.02; z1=lambda t:B.h(t)-(.36 if not high else .42); z2=lambda t:z1(t)-.30
    base(B,lo,C[-1][0],C[-1][1],(.0,M-tc,M+tc,E))
    # back: close weave under the crest, the linked band, then a ribbed panel between two strips of open net
    B.pan('cw',top,z1,M-tc,M+tc,n=nz(17)); B.pan('cl',z1,z2,M-tc,M+tc,n=nz(17))
    if lo: B.pan('cw',z2,1.74,M-tc,M+tc,n=3)
    else:
        X=[-tc]+[-k*a for k in cuts[::-1]]+([-.09,.09] if mid else [])+[k*a for k in cuts]+[tc]; [B.pan('cn' if abs(abs(u+v)/2/a-sum(cuts)/2)<.02 else 'cw',z2,1.74,M+u,M+v) for u,v in zip(X,X[1:])]; [crail('cr',[B.p(M+u,z,.006) for z in np.linspace(1.74,z2(M+u),4)],.017,5) for u in X[1:-1]]; [crail('cr',B.ln(z,np.linspace(M-tc,M+tc,19),.006),.020,5) for z in(z1,z2)]
    # wings of the high chair and the sides up to the arms
    for s_ in(0,1):
        t0,t1=(0,M-tc) if s_==0 else (M+tc,E); B.pan('cw',top,1.74,t0,t1,n=nz(9)); side=list(np.linspace(0,ta,2 if lo else 6)); side=side if s_==0 else [E-t for t in side]; O=[B.p(t,B.h(t)) for t in side]; sg=1 if s_==0 else -1; I=[(p[0]+sg*W_,p[1],p[2]) for p in O]
        G=[[tuple(np.array(o)*(1-k)+np.array(i_)*k+np.array((0,0,.030*math.sin(pi*k)-.004))) for k in(0,.5,1)] for o,i_ in zip(O,I)]; grid('cw',G,[[(r[0][1]/.5,k*W_/.5) for k in(0,.5,1)] for r in G]); cpanel('cw',I,[(x,y,1.20) for x,y,_ in I]); x0,x1=sorted((O[0][0],I[0][0])); yy=O[0][1]; cpanel('cw',[(x0,yy,O[0][2]),(x1,yy,O[0][2])],[(x0,yy,1.03),(x1,yy,1.03)])
        crail('cr',[(I[0][0],yy+.004,z) for z in(1.05,O[0][2]-.03)],.026,4 if lo else 6); crail('cr',[(O[0][0],yy+.006,z) for z in(.64,O[0][2]-.03)],.046,4 if lo else 8)
    yf=C[0][1]; x=C[0][0]; e=.07; tb=np.linspace(.09,E-.09,17 if lo else 61); yb=B.p(ta+(.10 if high else 0.),0)[1]; R=[(x+W_,yb,B.h(ta*.8)),(x+W_,(yb+yf)/2,B.h(ta*.5)),(x+W_,yf-e,B.h(0)),(x+W_-e*.3,yf-e*.3,B.h(0)),(x+W_-e,yf,B.h(0)),(x+e,yf,B.h(0)),(x+e*.3,yf-e*.3,B.h(0))]; crail('cp',R+[B.p(t,B.h(t)) for t in tb]+[(-p[0],p[1],p[2]) for p in R[::-1]],.046,4 if lo else 8,.5,.85)
    if not lo: [crail('cr',[B.p(M+s_*tc,z,.004) for z in np.linspace(.64,B.h(M+tc)-.05,7)],.036,6) for s_ in(-1,1)]; mid and [crail('cr',[B.p(M+u,z,.010) for z in np.linspace(.64,B.h(M)-.05,7)],.030,6) for u in(-.09,.09)]
    cushion(SQ[0],rbox(-a+W_+.05,a-W_-.05,d0+.09,d1+.05,.10,2 if lo else 4,.02,2 if lo else 5),1.05,1.44,crown=.09,S=SQ[2],pipe=SQ[1],pr=.016,lo=lo,soft=.06); GRP[0]='main'
def tub(name,lo,a=1.02):   # round tub: a broad collar of ribbed weave leans outwards, under it the linked band and strips of net
    GRP[0]='i_'+name+('~' if lo else ''); T=np.linspace(-2.28,2.28,45); sq=lambda c,e=.80:math.copysign(abs(c)**e,c); C=np.array([(a*sq(math.sin(t)),-.98*sq(math.cos(t))) for t in T]); H=np.array([2.36+.26*smo((1.9-abs(t))/1.2) for t in T]); B=Cane(C,H); E=B.L[-1]; M=E/2; co=lambda t:B.h(t)-.33; lb=lambda t:co(t)-.27; n=(lambda k:7 if lo else k); base(B,lo,C[-1][0],C[-1][1],(0.,M-1.02,M+1.02,E))
    ts=np.linspace(0,E,n(33)); cpanel('cw',[B.p(t,B.h(t),.13) for t in ts],B.ln(co,ts),n=2 if lo else 3); B.pan('cl',co,lb,0,E,n=n(29))
    if lo: B.pan('cw',lb,1.74,0,E,n=7)
    else:
        X=[0,.24,1.16,1.42,M-.62,M-.36,M+.36,M+.62,E-1.42,E-1.16,E-.24,E]; [B.pan('cn' if k%2==0 else 'cw',lb,1.74,u,v) for k,(u,v) in enumerate(zip(X,X[1:]))]; [crail('cr',[B.p(u,z,.006) for z in np.linspace(1.74,lb(u),4)],.017,5) for u in X[1:-1]]; [crail('cr',B.ln(z,ts,.006),.020,5) for z in(co,lb)]
    e=[B.p(0,B.h(0)-.32,.02),B.p(0,B.h(0)-.16,.07)]; f=[B.p(E,B.h(E)-.16,.07),B.p(E,B.h(E)-.32,.02)]; m=13 if lo else 49; crail('cp',e+[B.p(t,B.h(t),.13) for t in np.linspace(0,E,m)]+f,[.034,.046]+[.056]*m+[.046,.034],5 if lo else 9,.5,.85); [crail('cr',[B.p(t,z,.004) for z in(.64,1.4,co(t))],.044,4 if lo else 7) for t in(0,E)]
    if not lo: [crail('cr',[B.p(t,z,.004) for z in np.linspace(.64,co(t),5)],.034,6) for t in(M-1.02,M+1.02)]
    O=[tuple(q*.86 for q in B.p(t,0)[:2]) for t in np.linspace(.12,E-.12,9 if lo else 25)]; y_=C[-1][1]; x_=C[-1][0]*.84; O=O+[(x_*.93,y_+.03),(x_*.5,y_+.075),(-x_*.5,y_+.075),(-x_*.93,y_+.03)]; cushion(SQ[0],O,1.05,1.44,crown=.10,S=SQ[2],pipe=SQ[1],pr=.016,lo=lo,soft=.06); GRP[0]='main'
