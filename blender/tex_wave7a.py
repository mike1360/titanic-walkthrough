"""Wave 7, 25 December 2026: cloths and carpets drawn again, because a check found that they did not match their period photographs (keep/facts/materials_found.md).
Run with the cv2 Python from anywhere: python tex_wave7a.py [name ...]     (no name: all; names are the functions below without their first letters w7_)
Each function writes tex/<picture>.jpg and, where the page has one, tex/<picture>_n.png. deliver() puts them on the page as well (web_next/public/tex, normal maps as .jpg at quality 92).
Shapes that say "traced" were read off flattened photographs (keep/making/cloth/trace/) and lie as grey pictures in tex/w7_src_*.png: levels of tone, no photograph."""
import cv2,math,sys,os
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from tex_period1 import *
from tex_period1 import T
from tex_ff import pn,warp,rgb,ramp,curl,leaf,acanth,bloom,lay,crom_
pi=math.pi; sin,cos=math.sin,math.cos
WEBT=os.path.abspath('../web_next/public/tex')+'/'; OLD=os.path.abspath('../keep/making/cloth/old')+'/'
def put(n,a,q=93):
    """write a picture of 0..1 values, all at once"""
    a=np.clip(np.asarray(a,np.float32)*255+.5,0,255).astype(np.uint8); a=a[...,::-1] if a.ndim==3 else a; e=os.path.splitext(n)[1]; ok,b=cv2.imencode(e,a,[cv2.IMWRITE_JPEG_QUALITY,q]) if e=='.jpg' else cv2.imencode(e,a); f=T+n+'.tmp'; open(f,'wb').write(b.tobytes()); os.replace(f,T+n)
    if a.ndim==3: m=((a[...,::-1].reshape(-1,3).mean(0))/255)**2.2; print(n,a.shape[:2],'linear mean',[round(float(x),3) for x in m],len(b)//1024,'KB',flush=True)
def putn(n,h,k=1.,tx=0.,ty=0.):
    """normal map from heights in pixels, wrapping round; tx, ty a lean added to it"""
    dx=(np.roll(h,-1,1)-np.roll(h,1,1))*.5*k; dy=(np.roll(h,-1,0)-np.roll(h,1,0))*.5*k; v=np.dstack([-dx+tx,dy+ty,np.ones_like(h)]).astype(np.float32); v/=np.linalg.norm(v,axis=2,keepdims=True); put(n,v*.5+.5)
def wblur(a,s,sy=None): sy=s if sy is None else sy; p=int(4*max(s,sy))+2; q=np.pad(a.astype(np.float32),((p,p),(p,p))+((0,0),)*(a.ndim-2),mode='wrap'); return cv2.GaussianBlur(q,(0,0),s,sigmaY=sy)[p:-p,p:-p]
def deliver(*names):
    """into the folder of the page, normal maps as jpg"""
    for n in names:
        b=open(T+n,'rb').read(); d=n
        if n.endswith('_n.png'): d=n[:-4]+'.jpg'; b=cv2.imencode('.jpg',cv2.imread(T+n),[cv2.IMWRITE_JPEG_QUALITY,92])[1].tobytes()
        open(WEBT+d+'.tmp','wb').write(b); os.replace(WEBT+d+'.tmp',WEBT+d); print('page',d,len(b)//1024,'KB')
class Fill:
    """leaves laid close to each other without touching: what is taken is kept in a small raster that wraps round"""
    def __init__(s,W,H,k=28): s.W,s.H,s.k,s.o=W,H,k,Pen(W,H,round(W*k),round(H*k),1)
    def free(s,P,gap):
        q=Pen(s.W,s.H,s.o.w,s.o.h,1); q.fill(P); q.line(P,2*gap,255,True); m=q.m>100; return float((s.o.m[m]>60).mean()) if m.any() else 1.
    def take(s,P): s.o.fill(P)

#MARK
def sm_(e0,e1,x): t=np.clip((x-e0)/(e1-e0),0,1); return t*t*(3-2*t)
def tuftmap(TX,TY,k,seed,jit=.22):
    """cut pile: which tuft every pixel belongs to, and how near its middle it lies. The ends stand a little out of line"""
    q=np.random.default_rng(seed); jx=q.uniform(-jit,jit,(TY,TX)); jy=q.uniform(-jit,jit,(TY,TX)); h,w=TY*k,TX*k; yy,xx=np.mgrid[0:h,0:w]; U=(xx+.5)/k; V=(yy+.5)/k; iu,iv=U.astype(int),V.astype(int); best=np.full((h,w),9.,np.float32); bi=np.zeros((h,w),int); bj=bi.copy()
    for dv in(-1,0,1):
        for du in(-1,0,1): a,b=(iu+du)%TX,(iv+dv)%TY; D=(U-(iu+du+.5+jx[b,a]))**2+(V-(iv+dv+.5+jy[b,a]))**2; u=D<best; best=np.where(u,D,best); bi=np.where(u,a,bi); bj=np.where(u,b,bj)
    return bi,bj,np.clip(1-best*1.9,0,1).astype(np.float32)
def carp():
    """restaurant: Axminster in Rose du Barri. Garlands of oak leaves and feathered leaves cross as a loose trellis, half drop, 31 by 27 in (laid as 2.73 by 2.25 ft). Traced: fifteen pieces of the floor in H1840, each cleaned of its grain, laid over each other (tex/w7_src_carp.png)"""
    TX,TY,k=256,192,4; q=np.random.default_rng(27); t=cv2.imread(T+'w7_src_carp.png',0).astype(np.float32)/255; h0,w0=t.shape; big=cv2.resize(np.tile(t,(3,3)),(TX*9,TY*9),interpolation=cv2.INTER_AREA)[TY*3:TY*6,TX*3:TX*6]; a=big.reshape(TY,3,TX,3).mean((1,3))
    leaf_=sm_(.50,.60,wblur(a,.35)); inn=a+1.5*(a-wblur(a,2.2))*leaf_+.9*(a-wblur(a,7.))*leaf_   # leaves parted from each other by the darker lines between them
    lv=np.where(leaf_>.5,3+np.digitize(inn,(.60,.72,.90)),np.digitize(a,(.20,.44))); lv=np.where((leaf_<=.5)&(a>.47),2,lv); col=np.stack([rgb(c)**2.2 for c in('#c57c8b','#cd8996','#d394a0','#d398a3','#deaab3','#e7bac1','#edc7ca')]); m=lv.astype(int); C0=col[m]*(1+q.normal(0,.035,(TY,TX,1)).astype(np.float32)); print('tones',[round(float((m==i).mean()),2) for i in range(7)])
    bi,bj,d=tuftmap(TX,TY,k,28); C=C0[bj,bi]*(.80+.29*d)[...,None]; e=np.minimum(np.arange(TY*k),TY*k-1-np.arange(TY*k))[:,None]; se=np.exp(-(e/2.2)**2); C=C*(1-.22*se)[...,None]   # the seam between two strips
    put('ra_carp.jpg',np.clip(C,0,1)**(1/2.2)); tz=q.normal(0,.16,(TY,TX)).astype(np.float32); H=(d*(1+tz[bj,bi])+.05*m[bj,bi])*(1-.8*se); putn('ra_carp_n.png',wblur(H,.7)*2.,.8); print('carpet mean',(C.mean((0,1))**(1/2.2)*255).round())
#MARK re_tap
class Half:
    """draws both halves of a design that is alike left and right: x from the axis, y down from a fixed point, inches"""
    def __init__(s,P,cx,oy): s.P,s.cx,s.oy=P,cx,oy
    def m(s,Q,sg): Q=np.array(Q,float)+[0,s.oy]; Q[:,0]=s.cx+sg*Q[:,0]; return Q if sg>0 else Q[::-1]
    def cut(s,Q,g,v=255): [s.P.cut(s.m(Q,k),g,v) for k in(1,-1)]
    def fill(s,Q,v=255): [s.P.fill(s.m(Q,k),v) for k in(1,-1)]
    def line(s,Q,w,v=0): [s.P.line(s.m(Q,k),w,v) for k in(1,-1)]
def ell(x,y,rx,ry,a=0.,n=56): t=np.linspace(0,2*pi,n+1)[:-1]; return rot(np.c_[rx*np.cos(t),ry*np.sin(t)],a,x,y)
def spl(P,k=7): return crom_(P,k)
def closed(P,k=6): P=np.asarray(P,float); n=len(P); Q=np.r_[P,P,P]; c=crom_(Q,k); return c[n*k:2*n*k]
def leafy(D,g,x0,y0,x1,y1,w,bend=0.,lobes=0,side=3,rib=.045):
    """a pile leaf from stalk to tip with a pale outline, a rib and side veins"""
    a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); D.cut(acanth(x0,y0,a,l,w,bend,lobes,.26) if lobes else leaf(x0,y0,a,l,w,bend),g); t=np.linspace(.08,.86,9); D.line(rot(np.c_[t*l,bend*l*t*t],a,x0,y0),rib)
    for q in np.linspace(.26,.68,side) if side else():
        for s_ in(1,-1): D.line(rot([[q*l,bend*l*q*q],[(q+.13)*l,bend*l*(q+.13)**2+s_*w*.30*math.sin(pi*q**.62)]],a,x0,y0),rib*.72)
class Snap:
    """draws both halves (x from the axis, y down, inches). line(): a pale line that is pulled onto the pale ridge nearest to it in the traced photograph"""
    def __init__(s,D,src,sup=None): s.D,s.sup=D,sup; q=cv2.imread(T+src,0).astype(np.float32); s.k=q.shape[1]/18.; s.q=cv2.GaussianBlur(np.tile(q,(3,1)),(0,0),1.6); s.H=q.shape[0]; s.w=q.shape[1]
    def at(s,P): x=(9+P[:,0])*s.k; y=P[:,1]*s.k+s.H; return cv2.remap(s.q,x[None].astype(np.float32),y[None].astype(np.float32),cv2.INTER_LINEAR,borderValue=128)[0]
    def pull(s,P,r=.13,pen=2.2):
        c=spl(P,9); L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=max(6,int(L[-1]/.05)); u=np.linspace(0,L[-1],n); c=np.c_[np.interp(u,L,c[:,0]),np.interp(u,L,c[:,1])]; d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; N=np.c_[-d[:,1],d[:,0]]; o=np.arange(-6,7)*r/6
        S=np.stack([s.at(c+N*e) for e in o],1)/60-pen*(o/r)**2*.25; B=np.zeros_like(S,int); A=S[0].copy(); J=np.abs(np.subtract.outer(np.arange(13),np.arange(13)))*.35
        for i in range(1,n): M=A[None]-J; B[i]=M.argmax(1); A=M.max(1)+S[i]
        k=int(A.argmax()); K=[k]
        for i in range(n-1,0,-1): k=B[i][k]; K.append(k)
        e=o[np.array(K[::-1])]; z=np.ones(7)/7; e=np.convolve(np.pad(e,3,mode='edge'),z,'valid'); return c+N*e[:,None]
    def line(s,P,w=.075,r=.13): c=s.pull(P,r) if r else spl(P,9); s.D.line(c,w); s.sup and s.sup.line(c,.20,255)
    def lines(s,w,*Q,r=.13): [s.line(q,w,r) for q in Q]
    def dark(s,Q,g=0.): (s.D.cut(closed(Q,5),g) if g else s.D.fill(closed(Q,5)))
    def pale(s,Q): s.D.fill(closed(Q,5),0)
def re_tap():
    """C-55: the velvet of the chairs, alike left and right, 18 by 22 in. Drawn by hand, line by line, over the photograph of Olympic's C-55 laid flat: the chair back behind the table (sharp, the upper half), the side of the bergere (peony and top of the basket), the winged chair (the whole height) and the chair at the left in front (the pale side strip); each line then settles on the pale line under it (tex/w7_src_re.png, keep/making/cloth/trace/). Ours: finest veins, the strip below 9 in, the lower part of the fans"""
    W,H,w,h=18.,22.,960,1173; P=Pen(W,H,w,h); P.m[:]=255; D=Half(P,9.,0.); U=Pen(W,H,w,h); S=Snap(D,'w7_src_re.png',Half(U,9.,0.)); L=S.lines; g=.075; N=Pen(W,H,w,h); G=Half(N,9.,0.)       # N: open ground with its net
    def patch(Q): q=closed(Q,5); D.fill(q,0); G.fill(q)
    def lf(x0,y0,x1,y1,wd,b=0.,n=3,lobes=0): leafy(D,g,x0,y0,x1,y1,wd,b,lobes,n,.05)
    def finger(b,tips,wd=.12):
        for x,y,c in tips: a=np.array(b,float); e=np.array((x,y),float); m=(a+e)/2+np.array([-(e-a)[1],(e-a)[0]])*c; q=spl([a,m,e],8); t=np.linspace(0,1,len(q)); D.fill(sw(q,wd*np.sin(pi*np.clip(t*.86+.10,0,1))**.7))
    # ---- open ground: first the side strip with its long dark leaves
    D.fill(closed([(5.55,2.0),(5.75,1.2),(6.6,.75),(7.2,.15),(7.0,-.6),(9.4,-.6),(9.4,22.6),(6.9,22.6),(5.6,22.5),(4.45,22.6),(4.40,21.2),(4.9,20.4),(5.9,19.8),(6.7,18.9),(7.3,18.0),(8.05,17.3),(8.15,16.8),(7.9,16.15),(8.3,15.4),(8.0,14.85),(8.35,14.2),(8.0,13.6),(8.35,12.9),(7.95,12.25),(8.3,11.5),(8.35,10.9),(8.05,10.2),(8.3,9.5),(7.95,8.9),(7.80,8.5),(7.3,8.1),(7.75,7.75),(7.45,7.2),(7.7,6.6),(7.35,5.9),(6.95,5.45),(7.3,5.0),(6.9,4.75),(6.3,4.5),(6.2,3.2)],4),0)
    G.fill([(7.78,4.95),(9.4,4.95),(9.4,22.7),(4.4,22.7),(4.4,20.3),(6.5,19.0),(7.9,17.3),(7.9,9.0),(7.5,8.0)])
    for q in((6.0,2.65,8.45,1.05,.62,-.16),(6.2,3.45,9.0,1.9,.60,-.14),(6.3,4.25,8.75,2.95,.56,-.12),(6.45,4.75,8.25,4.05,.46,-.10),(5.55,2.5,7.0,.75,.52,-.10),(5.05,2.2,5.95,.55,.50,.08)): lf(*q)
    lf(9.0,5.45,9.0,2.6,.78,0.,3); lf(9.0,5.3,8.25,4.35,.40,-.1,0); lf(9.0,1.75,9.0,-.1,.70,0.,3); lf(8.95,1.7,8.2,.45,.42,.1,0); lf(7.3,.55,7.9,-.55,.50,.08)
    for b in np.arange(6)*pi/3+pi/6: D.cut(petal(9+.14*cos(b),6.75+.14*sin(b),b,.62,.50,.62),.05); D.line(rot([(.26,0),(.52,0)],b,9,6.75),.045)
    D.fill(ell(9,6.75,.17,.17),0); D.fill(ell(9,6.75,.09,.09)); lf(8.95,8.35,7.95,7.5,.52,.1,0); lf(8.35,6.35,7.55,5.45,.46,.1,0); lf(8.45,7.35,7.75,6.85,.34,.1,0); lf(7.35,6.45,7.95,6.25,.34,.1,0); lf(7.25,8.55,8.35,8.65,.44,-.1,0)
    # ---- open ground round the figure
    patch([(1.42,2.30),(1.75,2.65),(2.35,2.80),(2.70,2.85),(3.02,3.45),(3.25,4.02),(2.55,4.12),(2.0,4.10),(1.75,3.9),(1.52,3.5),(1.44,2.9)]); lf(1.72,3.98,1.80,3.22,.36,.05,0)
    patch([(3.05,2.75),(3.3,2.35),(3.45,2.30),(3.75,3.1),(4.05,3.65),(4.55,3.92),(4.1,4.12),(3.72,4.02),(3.4,3.55)])
    patch([(2.82,4.45),(2.98,5.15),(3.30,5.72),(3.72,6.06),(4.12,6.12),(4.30,6.6),(4.48,7.15),(4.25,7.32),(3.72,7.12),(3.2,6.86),(2.86,6.84),(2.70,6.4),(2.86,5.9),(2.90,5.4),(2.76,4.9)]); S.dark([(3.02,6.12),(3.32,6.10),(3.50,6.42),(3.34,6.72),(3.08,6.68),(2.96,6.40)])
    patch([(4.78,6.75),(5.10,6.64),(5.50,6.68),(5.66,6.90),(5.40,7.10),(5.05,7.42),(4.86,7.35)])
    patch([(3.82,8.75),(4.02,9.05),(4.34,9.5),(4.62,9.98),(4.62,10.30),(4.26,10.42),(4.02,10.12),(3.86,9.7),(3.72,9.3)])
    patch([(4.50,10.85),(4.82,10.62),(4.98,11.2),(4.92,11.85),(4.66,12.22),(4.38,12.5),(4.22,12.9),(4.18,13.35),(3.98,13.9),(3.78,14.2),(3.55,13.85),(3.44,13.2),(3.50,12.6),(3.76,12.0),(4.12,11.45)])
    patch([(2.25,14.72),(2.62,14.42),(3.05,14.34),(3.55,14.12),(3.84,14.4),(4.02,14.76),(4.14,14.86),(3.95,15.22),(3.70,15.62),(3.42,15.96),(3.16,15.96),(2.94,15.6),(2.55,15.26),(2.2,14.98)])
    patch([(4.16,15.1),(4.30,15.5),(4.34,16.1),(4.10,16.52),(3.72,16.84),(3.50,16.9),(3.34,16.5),(3.60,16.2),(3.95,15.72)])
    patch([(3.32,18.7),(3.62,19.5),(4.02,19.95),(4.00,20.6),(3.84,21.2),(3.80,21.8),(3.98,22.4),(3.52,22.95),(2.95,22.75),(2.52,22.2),(2.86,21.4),(3.06,20.6),(3.14,19.6)])
    # ---- crown and the bells of the arch
    S.dark([(0,.72),(.20,1.35),(.52,2.0),(.98,2.45),(1.32,2.98),(1.42,3.65),(1.36,4.3),(0,4.4)]); L(.07,[(0,.62),(.20,1.35),(.52,2.0),(.98,2.45),(1.30,2.98),(1.42,3.6),(1.40,3.98)])
    S.pale([(0,1.95),(.09,2.22),(.20,2.40),(.48,2.34),(.86,2.44),(.52,2.52),(.26,2.66),(.12,2.92),(0,3.02)]); D.fill(ell(0,1.62,.06,.13),0); L(.055,[(.16,3.06),(.36,2.72),(.70,2.62),(1.02,2.86),(1.20,3.4)],r=.08)
    bell=lambda O,b,tips,halo,wd=.115:(S.dark(np.r_[np.array(O)] if 0 else O,.10),D.fill(closed(O,5),0),finger(b,tips,wd),S.line(halo,.06,.10))
    def bell(O,b,tips,halo,wd=.115): q=closed(O,5); D.cut(q,.0) if 0 else None; c=q.mean(0); D.fill(c+(q-c)*1.17); D.fill(q,0); finger(b,tips,wd); S.line(halo,.06,.10)
    bell([(0,3.30),(.14,3.08),(.30,3.30),(.44,3.10),(.58,3.42),(.76,3.30),(.96,3.56),(1.04,4.0),(.95,4.45),(.66,4.84),(.3,5.0),(0,5.03),(-.3,5.0),(-.66,4.84),(-.95,4.45),(-1.04,4.0),(-.96,3.56),(-.76,3.30),(-.58,3.42),(-.44,3.10),(-.30,3.30),(-.14,3.08)],(0,4.84),((0,3.52,0.),(.32,3.62,-.05),(.66,3.88,-.10),(.72,4.34,-.12)),[(1.30,4.05),(1.18,4.66),(.78,5.16),(.3,5.36),(0,5.40)])
    bell([(1.36,4.72),(1.55,4.62),(1.76,4.40),(1.94,4.74),(2.10,4.60),(2.20,4.95),(2.44,4.78),(2.46,5.2),(2.60,5.45),(2.44,5.62),(2.58,5.98),(2.42,6.12),(2.40,6.45),(2.24,6.66),(1.95,6.72),(1.58,6.58),(1.25,6.22),(1.08,5.7),(1.14,5.1)],(1.96,6.50),((1.24,5.42,.10),(1.42,5.02,.06),(1.74,4.92,.0),(2.06,5.02,-.04),(2.28,5.36,-.06),(1.42,6.02,.12)),[(.98,4.86),(.86,5.6),(.97,6.24),(1.32,6.74),(1.80,6.96),(2.22,6.95)])
    bell([(2.34,7.36),(2.74,7.16),(3.04,7.36),(3.10,7.66),(3.36,7.52),(3.42,7.86),(3.68,8.02),(3.48,8.24),(3.60,8.56),(3.32,8.62),(3.25,8.92),(2.95,9.06),(2.58,8.96),(2.24,8.6),(2.05,8.1),(2.10,7.66)],(3.26,8.18),((2.72,7.44,.10),(2.36,7.66,.08),(2.22,8.06,.02),(2.30,8.46,-.04),(2.58,8.78,-.08),(2.98,8.86,-.10)),[(1.98,7.24),(1.82,7.9),(1.90,8.5),(2.18,9.0),(2.58,9.30)])
    bell([(2.30,9.95),(2.60,9.68),(3.0,9.60),(3.20,9.84),(3.26,10.18),(3.48,10.44),(3.78,10.28),(3.90,10.6),(3.66,10.86),(3.80,11.14),(3.42,11.5),(2.95,11.72),(2.50,11.56),(2.15,11.15),(2.05,10.6),(2.10,10.2)],(3.42,10.86),((2.88,9.98,.08),(2.42,10.26,.08),(2.24,10.64,.03),(2.28,11.02,-.03),(2.56,11.34,-.06),(3.02,11.44,-.08)),[(1.98,9.62),(1.84,10.4),(1.95,11.1),(2.28,11.72),(2.80,11.98)])
    bell([(1.80,12.62),(1.98,12.36),(2.40,12.26),(2.80,12.42),(3.02,12.82),(2.96,13.4),(2.76,13.95),(2.36,14.18),(2.10,13.9),(2.16,13.4),(2.02,12.95)],(2.86,13.25),((2.30,12.52,.08),(2.18,12.84,.05),(2.30,13.30,-.02),(2.42,13.80,-.08)),[(3.12,12.35),(3.26,12.9),(3.20,13.6),(2.95,14.1)],.10)
    L(.055,[(1.04,4.0),(1.28,4.02),(1.48,4.28),(1.55,4.58)],[(1.02,4.34),(1.20,4.48),(1.28,4.72)],[(2.42,6.56),(2.70,6.78),(2.84,7.05),(2.90,7.2)],[(2.22,6.90),(2.44,7.05),(2.52,7.25)],[(3.04,9.05),(3.10,9.3),(3.12,9.6)],[(2.72,9.1),(2.80,9.35),(2.74,9.6)],[(3.10,11.75),(3.06,12.0),(2.92,12.4)],r=.07)
    # small leaves outside the bells
    L(.06,[(1.62,4.36),(1.95,4.22),(2.45,4.18),(2.86,4.42)],[(2.62,4.62),(2.80,5.2),(2.74,5.8),(2.64,6.3),(2.72,6.62)],[(2.95,6.98),(3.35,7.10),(3.66,7.45),(3.86,7.86)],[(3.56,7.36),(3.92,7.70),(4.10,7.98)],[(3.30,9.06),(3.62,9.2),(3.88,9.55),(4.05,9.95)],[(3.72,8.72),(3.95,8.3),(4.12,7.92)])
    # ---- the lily in the bell
    S.pale([(0,6.44),(.09,6.72),(.27,6.64),(.20,6.95),(.31,7.10),(.14,7.32),(0,7.44)]); S.pale([(.30,7.86),(.36,7.50),(.50,7.20),(.52,7.60),(.57,7.92),(.50,8.26),(.42,8.02)]); S.pale([(.55,8.42),(.60,7.95),(.71,7.70),(.84,7.76),(.98,7.50),(.96,7.85),(.80,8.12),(.72,8.36)]); S.pale([(1.22,9.52),(1.38,9.20),(1.55,9.26),(1.78,9.06),(1.66,9.32),(1.76,9.44),(1.50,9.46),(1.32,9.62)])
    L(.075,[(.05,7.36),(.28,7.78),(.47,8.25),(.52,8.70),(.43,9.2),(.33,9.55),(.24,9.92)],[(.60,8.44),(.95,8.28),(1.33,8.02),(1.42,8.60),(1.38,9.1),(1.18,9.5),(.90,9.86),(.68,10.16)],[(.56,8.5),(.54,9.0),(.46,9.5),(.40,9.96)],[(1.02,9.80),(1.35,9.58),(1.70,9.60),(2.02,9.80),(1.92,10.2),(1.72,10.66),(1.45,11.0),(1.05,11.14)])
    L(.045,[(1.08,8.55),(1.12,9.0),(.88,9.56)],[(0,7.95),(0,9.05)],[(1.55,9.95),(1.36,10.35),(.98,10.80)],r=.06)
    S.dark([(0,9.86),(.32,10.02),(.58,10.4),(.68,10.8),(.62,11.22),(.40,11.52),(0,11.66)],.075); [L(.05,[(0,y-.02),(.16,y+.03),(.16+r_*.5,y+.16),(r_,y+.40)],r=0) for y,r_ in((10.12,.36),(10.38,.46),(10.64,.52),(10.90,.52))]; [D.line([(x,10.05+x*.62),(x*.86,11.34-x*.1)],.036) for x in(.14,.32,.48)]
    S.pale([(0,9.18),(.06,9.58),(.17,9.70),(.27,9.86),(.14,10.0),(0,9.94)]); S.pale([(.98,11.12),(1.24,11.10),(1.42,11.0),(1.62,11.16),(1.40,11.24),(1.12,11.26)])
    L(.075,[(.66,10.96),(.70,11.3),(.62,11.62),(1.0,11.52),(1.42,11.45),(1.68,11.74),(1.76,12.1),(1.64,12.40)],[(0,12.02),(.34,11.94),(.62,11.62)])
    # ---- two petals over the peony, the peony and what hangs from it over the basket
    L(.09,[(.10,13.1),(.18,12.80),(.50,12.50),(1.0,12.32),(1.5,12.40),(1.86,12.66)],[(.58,13.5),(.80,13.12),(1.04,13.38),(1.40,13.76),(1.88,13.66)],r=.10); L(.065,[(.10,13.1),(.16,13.5),(.36,13.86),(.50,14.16)],[(1.40,13.76),(1.34,14.1),(1.06,14.40)],[(2.06,13.5),(2.18,13.95),(2.06,14.36),(1.60,14.60)],[(.98,12.62),(1.42,12.86),(1.70,13.26)],[(0,13.94),(.24,14.0),(.38,14.2)])
    for k,b in enumerate(np.arange(7)*2*pi/7-pi/2): q=petal(.10*cos(b),14.68+.10*sin(b),b,.46,.40,.62); P.cut(q+[9,0],.07); P.line(rot([(.24,0),(.40,0)],b,9,14.68),.04,0)
    P.fill(ell(9,14.68,.15,.15),0); P.fill(ell(9,14.68,.07,.07)); L(.075,[(0,15.33),(.22,15.16),(.48,15.10),(.60,14.88),(.54,14.64),(.58,14.42),(.42,14.20),(.2,14.16),(0,14.06)],r=.06)
    L(.085,[(.56,14.46),(.90,14.42),(1.22,14.62),(1.44,14.86),(1.66,15.18),(1.73,15.6),(1.68,16.05),(1.55,16.4),(1.40,16.57),(1.22,16.50),(1.10,16.34)],[(.36,15.52),(.60,15.86),(.86,16.15),(1.08,16.36),(1.02,16.72),(1.04,17.02)],[(1.86,16.52),(1.82,16.95),(1.90,17.30)],r=.10)
    L(.05,[(.56,15.14),(.80,15.24),(1.04,15.42)],[(0,15.30),(0,16.62)],[(0,15.70),(.12,15.98),(.20,16.32)],[(1.95,15.16),(2.16,15.9),(2.26,16.8)],[(2.45,15.3),(2.62,16.0),(2.62,16.7),(2.50,17.36)],[(2.66,15.4),(2.92,16.0),(3.0,16.8),(3.02,17.7)],[(3.08,16.0),(3.24,16.8),(3.36,17.7),(3.40,18.5)],[(1.36,14.98),(1.40,15.5),(1.24,16.1)]); D.fill(ell(.25,16.70,.075,.11),0); L(.06,[(.25,16.75),(.34,17.1),(.52,17.40)],r=.06)
    NET=closed([(0,19.12),(.14,18.72),(.28,18.36),(.36,18.10),(.52,17.92),(.64,17.66),(.76,17.34),(.96,17.24),(1.04,16.96),(1.14,17.30),(1.32,17.62),(1.50,17.86),(1.66,17.72),(1.80,17.42),(1.90,17.14),(2.02,17.58),(2.20,17.82),(2.44,17.44),(2.60,17.74),(2.90,18.02),(3.16,18.42),(3.02,18.72),(2.62,18.74),(2.38,18.98),(2.42,19.6),(2.34,20.2),(2.0,20.66),(2.10,21.15),(1.86,21.62),(1.42,22.0),(1.18,22.42),(.70,22.76),(.32,23.02),(0,23.10)],4)
    D.fill(NET,0); B=Pen(W,H,w,h); Half(B,9.,0.).fill(NET); [(D.line(spl(q,8),.10,255),Half(B,9.,0.).line(spl(q,8),.24,0)) for q in([(0,21.62),(.6,21.52),(1.2,21.2),(1.72,20.62),(1.98,19.9),(2.02,19.2)],[(0,22.28),(.5,22.2),(1.02,21.95),(1.55,21.45)])]
    D.cut(closed([(2.36,18.86),(2.60,18.56),(2.95,18.66),(3.06,19.02),(2.84,19.36),(2.58,19.24),(2.66,19.02)],4),.07)
    # ---- cones, twig, poppy, long leaf, tulip, rose
    def cone(x,y,rx,ry,a):
        q=ell(x,y,rx,ry,a); D.cut(q,.08); c=.27; I=[]
        for i in range(-4,5):
            for j in range(-5,6):
                u,v=(j+.5*(i%2))*c*1.12,i*c*.86
                if (u/(rx*.90))**2+(v/(ry*.90))**2<1: I.append((u,v))
        for u,v in I: t=np.linspace(.12*pi,.88*pi,7); D.line(rot(np.c_[u+.112*np.cos(t),v+.12*np.sin(t)],a,x,y),.045); D.fill(rot(ell(u,v-.02,.028,.028),a,x,y),0)
    cone(3.88,5.02,1.02,.84,.62); cone(2.45,1.98,.98,.72,.12); L(.065,[(2.70,2.82),(3.0,3.42),(3.30,4.02)],[(2.98,2.74),(3.28,3.40),(3.56,3.94)],r=.10)
    L(.075,[(4.18,2.70),(4.36,3.06),(4.92,2.90),(5.05,2.70)],[(4.62,2.42),(4.88,2.84),(5.12,3.34),(5.30,3.92)],[(4.02,4.0),(4.5,3.98),(4.86,4.02)],[(4.05,4.62),(4.50,4.72),(4.95,4.62),(5.48,4.22)],[(5.05,2.30),(5.35,2.84),(5.58,3.36),(5.60,3.90),(5.86,3.78),(6.02,4.05),(5.90,4.38),(5.62,4.30)])
    L(.07,[(5.72,2.42),(5.72,3.0),(5.62,3.6)],[(6.52,2.60),(6.36,3.02),(6.14,3.50),(6.06,4.0)],[(7.20,2.62),(6.86,3.10),(6.64,3.62),(6.50,4.18),(6.20,4.62)],[(7.36,3.98),(6.86,4.20),(6.40,4.60),(6.24,5.12),(6.22,5.6)])
    L(.075,[(5.02,5.55),(5.46,5.34),(5.86,5.34),(6.06,5.72),(6.06,6.2),(6.02,6.62)],[(4.72,6.44),(5.02,5.98),(5.42,5.70),(5.86,5.56)],[(5.62,5.22),(5.70,4.96),(5.88,5.10),(5.92,5.32)],[(6.02,4.66),(6.26,4.70),(6.24,5.02),(6.06,5.06)],r=.09); L(.055,[(4.98,6.52),(5.34,6.12),(5.80,5.94)],[(6.28,5.72),(6.70,6.0),(7.10,6.42),(7.32,6.9)],[(6.62,5.66),(7.08,5.66),(7.40,6.0),(7.56,6.5)])
    L(.10,[(5.76,6.40),(5.80,6.90),(5.82,7.42)],r=.08); L(.085,[(6.04,6.66),(6.34,6.92),(6.62,6.94),(6.98,7.22),(7.36,7.62),(7.72,7.80)],r=.10); L(.075,[(4.28,6.1),(4.46,6.62),(4.66,7.12),(4.80,7.56)],[(4.50,6.04),(4.68,6.55),(4.90,7.05)],r=.10)
    L(.07,[(5.02,8.30),(5.36,8.02),(5.92,7.86),(6.38,7.98),(6.42,8.06)]); L(.10,[(5.02,8.36),(5.52,8.36),(6.02,8.16),(6.40,8.04)],r=.09); L(.05,[(5.0,8.55),(5.56,8.62),(6.1,8.42),(6.46,8.12)],[(5.30,8.80),(5.80,8.80),(6.32,8.58)],[(5.06,7.64),(5.50,7.50),(6.0,7.46)],[(6.36,7.36),(6.72,7.64),(6.90,8.02)],[(6.60,8.46),(6.96,8.36),(7.20,8.10)],[(6.30,8.92),(6.76,8.84),(7.16,8.56)],r=.08)
    L(.08,[(5.92,8.86),(5.96,9.24),(6.12,9.52),(6.60,9.60),(7.10,9.42),(7.36,9.14),(7.30,8.72)],r=.11); L(.05,[(6.22,9.02),(6.42,9.26),(6.78,9.22)],r=.06)
    L(.085,[(4.22,7.98),(4.50,8.36),(4.94,8.68),(5.32,9.12),(5.60,9.52),(5.74,9.90)],[(4.16,8.20),(4.26,8.72),(4.46,9.22),(4.84,9.72),(5.20,10.2),(5.46,10.8)]); L(.05,[(4.42,8.62),(4.84,9.12),(5.24,9.66),(5.52,10.2)],[(4.62,8.60),(5.04,9.06),(5.44,9.62)],[(5.52,10.2),(5.72,10.8),(5.78,11.4)],[(4.98,10.3),(5.22,10.9),(5.26,11.6),(5.10,12.2)],[(5.34,11.0),(5.50,11.6),(5.44,12.2)])
    L(.07,[(5.96,10.42),(6.20,9.92),(6.62,9.76),(7.06,10.0),(7.36,10.5),(7.50,11.1)],[(6.02,10.5),(6.0,11.1),(6.14,11.7),(6.50,12.16),(6.90,12.16)],[(7.50,11.1),(7.50,11.6),(7.24,12.0),(6.90,12.16)],[(6.46,10.24),(6.28,10.8),(6.40,11.4),(6.72,11.84)],[(6.62,10.12),(6.94,10.4),(7.12,10.9),(7.08,11.5),(6.84,11.9)]); L(.045,[(6.66,10.5),(6.62,11.0),(6.74,11.5)],[(6.86,10.7),(6.88,11.2),(6.82,11.6)],r=0)
    for k,b in enumerate(np.arange(5)*2*pi/5-.5): D.cut(petal(4.78+.14*cos(b),13.62+.14*sin(b),b,.76,.66,.64),g); D.line(rot([(.34,0),(.62,0)],b,4.78,13.62),.045); D.line(rot([(.40,.10),(.60,.18)],b,4.78,13.62),.036); D.line(rot([(.40,-.10),(.60,-.18)],b,4.78,13.62),.036)
    S.pale([(4.78,13.38),(4.88,13.55),(5.05,13.55),(4.93,13.69),(4.99,13.86),(4.80,13.77),(4.62,13.88),(4.66,13.68),(4.52,13.57),(4.69,13.54)]); L(.065,[(4.16,14.80),(4.58,14.78),(5.0,14.66),(5.30,14.34),(5.62,14.2)],[(4.24,14.92),(4.16,15.3),(3.92,15.72),(3.60,16.08),(3.26,16.28)])
    for q in((7.2,10.0,8.55,8.95,.66,.12),(7.3,10.75,8.7,10.05,.60,-.10),(7.2,11.6,8.75,11.15,.62,.08),(7.0,12.6,8.45,12.0,.62,.10),(7.1,13.4,8.75,13.1,.60,-.08),(7.0,14.4,8.35,13.95,.56,.08),(6.9,15.2,8.65,14.75,.62,-.08),(6.9,16.1,8.55,15.75,.60,.08),(9.0,10.2,9.0,8.75,.60,0.),(9.0,12.45,9.0,10.55,.56,0.),(9.0,14.6,9.0,12.75,.62,0.),(9.0,17.3,9.0,14.85,.80,0.),(8.95,19.9,7.95,18.75,.50,.12),(9.0,20.2,9.0,17.55,.98,0.),(9.0,22.5,9.0,20.5,.76,0.),(8.9,22.2,7.95,20.75,.56,.12),(8.9,20.5,8.15,19.75,.36,.1),(7.2,22.9,7.7,21.0,.72,.08),(6.3,22.9,6.75,21.3,.58,.06),(5.3,22.8,5.65,21.5,.50,.06),(8.3,19.2,8.95,18.75,.4,.1),(7.9,21.0,8.6,19.9,.44,.08)): lf(*q)
    for q in((3.35,2.15,4.55,.85,.72,.10),(3.25,1.45,3.95,-.15,.66,.08),(4.55,1.95,4.95,.15,.62,-.06),(1.42,1.55,1.50,.10,.50,.06),(2.15,1.16,1.95,-.30,.56,-.05),(2.75,1.18,3.05,-.55,.58,.05),(4.0,.35,4.7,-.85,.60,.08),(5.2,.55,5.75,-.7,.56,.06),(6.2,.35,6.75,-.75,.50,.08)): lf(*q)
    for q in((5.55,13.9,6.5,12.65,.66,.08),(5.85,14.3,7.15,13.55,.62,-.08),(6.7,12.95,7.6,12.35,.44,.08)): lf(*q)
    # ---- the two fans
    for P_,wd in(([(3.9,17.0),(4.9,16.72),(5.42,15.9),(5.52,14.9)],.40),([(3.9,17.05),(5.3,16.9),(6.3,16.3),(6.75,15.4)],.46),([(3.9,17.1),(5.7,17.12),(6.9,16.78),(7.7,16.0)],.50),([(3.9,17.15),(5.9,17.5),(7.2,17.48),(8.3,17.0)],.52),([(3.9,17.2),(5.9,17.95),(7.3,18.4),(8.8,18.3)],.54),([(3.9,17.25),(5.6,18.35),(6.95,19.35),(8.2,19.8)],.56),([(3.85,17.3),(5.2,18.65),(6.35,20.05),(7.3,21.2)],.56),([(3.8,17.35),(4.85,18.8),(5.7,20.4),(6.3,22.1)],.55),([(3.75,17.4),(4.45,18.9),(4.95,20.6),(5.2,22.4)],.50),([(3.68,17.5),(4.02,18.8),(4.30,20.4),(4.32,22.1)],.42)):
        c=spl(P_,12); t=np.linspace(0,1,len(c)); D.cut(sw(c,wd*np.sin(pi*(t*.93+.02))**.62*(.35+.65*np.minimum(1,t*2.2))),.075); D.line(c[int(.10*len(c)):int(.86*len(c))],.045)
    # ---- where the photographs are sharp the pale lines are the photograph's own; the drawing there only says where to look for the faint ones
    res=lambda m:cv2.resize(m,(w*2,h*2),interpolation=cv2.INTER_AREA).astype(np.float32)/255; k=w*2/W; hand=res(P.m)>.5; sup=res(U.m)>.3; op=res(N.m)>.5; n=cv2.resize((cv2.imread(T+'w7_src_re.png',0).astype(np.float32)-128)/55,(w*2,h*2),interpolation=cv2.INTER_CUBIC); x=np.abs((np.arange(w*2)+.5)/k-9)[None]; y=((np.arange(h*2)+.5)/k)[:,None]
    wig=.10*np.sin(y*7.3)+.07*np.sin(y*13.1+1); clear=(y>1.55+x*.13+.55*(x<1.0))&(y>2.62-.25*(x>3.3))&(y>2.4+1.02*(x-5.25)+wig)&(x<7.62+wig)&(y<17.15+wig)&~((x>5.45+wig)&(y>11.55+wig))
    d=wblur(n,1.7)-wblur(n,9.); pile=~((d>.30)|((d>.08)&sup)|(wblur(n,2.2)>.62)|(op&(wblur(n,5.)>.05))); f=np.where(clear,drop_(pile,(.13*k)**2,(.10*k)**2),hand); f=np.where(np.arange(w*2)[None]<w,f[:,::-1],f); f=drop_(f,(.13*k)**2,(.10*k)**2); f=np.clip((wblur(f.astype(np.float32),.036*k)-.5)*5+.5,0,1)
    net=lambda c,r:(np.abs(((x+y)/c)%1-.5)<r)&(np.abs(((x-y)/c)%1-.5)<r); inn=lambda m,q:cv2.erode(m.astype(np.uint8),np.ones((q,q),np.uint8))>0; f=np.where((inn(res(B.m)>.5,9)&net(.40,.29))|(inn(op&(f<.1),7)&net(.165,.24)),1.,f)      # nets: large in the basket, fine on the open ground
    f=cv2.resize(f.astype(np.float32),(w,h),interpolation=cv2.INTER_AREA); yy,xx=np.mgrid[0:h,0:w].astype(np.float32); x_=np.abs((xx+.5)/w*W-9); y_=(yy+.5)/h*H; pale=np.zeros((h,w),np.float32)
    for x,y,rx,ry in((0,4.0,1.0,1.05),(1.8,5.65,.85,1.2),(2.8,8.1,.9,1.0),(2.98,10.65,1.0,1.1),(2.55,13.2,.65,1.0)): pale=np.maximum(pale,np.clip(1.6-1.25*np.hypot((x_-x)/rx,(y_-y)/ry),0,1))
    velv('p2_re_tap',f,'#c3a878','#4f1a1e',W,H,pale=pale[...,None]*.42,seed=701); print('pile',round(float(f.mean()),3))
def velv(n,f,ground,pile,W,H,pale=None,seed=61,ribs=26,emb=2.4,q=92):
    """cut velvet: pile stands where f is 1 and catches the light on its edges, a ribbed ground lies open elsewhere; pale lifts the ground"""
    h,w=f.shape; g=cv2.GaussianBlur(f,(0,0),.8); y=np.arange(h)[:,None]*np.ones((1,w)); x=np.arange(w)[None]*np.ones((h,1)); rib=np.sin(2*pi*y/h*round(ribs*H)); fl=np.sin(2*pi*x/w*round(34*W)); N_=nap(w,h,seed)
    near=wblur(f,5.)-.5; tuft=pn(round(W*30),round(H*30),seed+3,w,h); gr=np.ones((h,w,3),np.float32)*rgb(ground)*(1+.085*rib+.04*fl)[...,None]; gr=gr if pale is None else gr+(np.float32(rgb('#efe3c4'))*(1+.06*rib+.03*fl)[...,None]-gr)*pale
    sh=np.clip(1-.30*np.clip(wblur(np.roll(f,(2,1),(0,1)),1.6)-f,0,1),0,1)                  # the pile throws a little shade on the ground beside it
    pi_=np.ones((h,w,3),np.float32)*rgb(pile)*(1+.20*N_+.10*tuft-.42*np.clip(near,-.5,.5))[...,None]; c=gr*sh[...,None]*(1-g[...,None])+pi_*g[...,None]; put(n+'.jpg',np.clip(c*(1+.02*pn(90,60,seed+5,w,h))[...,None],0,1),q)
    putn(n+'_n.png',(wblur(f,2.0)*emb*2.2+.55*N_*g+.12*tuft*g+.22*rib*(1-g)).astype(np.float32),.8,-.05*(1-g)+0*g,.0*g); c=c**2.2; print(n,'linear mean',np.round(c.mean((0,1)),3).tolist())
#MARK qa
def hook(x,y,a,l,w,turn,lobes=0,cut=.30,tip=.62,n=40):
    """a leaf that curls over: outline and midrib"""
    t=np.linspace(0,1,n); g=a+turn*t**1.35; Q=np.c_[np.cumsum(np.cos(g)),np.cumsum(np.sin(g))]*l/n; Q+=np.array([x,y])-Q[0]; e=w*np.sin(pi*t**tip); e=e*(1-cut+cut*np.abs(np.sin(pi*lobes*t))**.6) if lobes else e; return sw(Q,e),Q
class Vel:
    """a velvet of separate leaves: each has its own tone and its ribs; both halves alike"""
    def __init__(s,W,H,w,h,cx,seed=1): s.W,s.H=W,H; s.a,s.t,s.r=[Pen(W,H,w,h) for _ in range(3)]; s.D=[Half(q,cx,0.) for q in(s.a,s.t,s.r)]; s.F=Fill(W,H,30); s.cx=cx; s.q=np.random.default_rng(seed); s.L=np.zeros((h*2,w*2),np.int32); s.T=[0.]
    def add(s,O,ribs=(),g=.10,rw=.035,tone=None):
        v=int(128+(s.q.uniform(-60,60) if tone is None else tone)); s.D[0].cut(O,g); s.D[1].fill(O,v)
        for k in(1,-1): s.r.fill(s.D[2].m(O,k),0); s.F.take(s.D[0].m(O,k)); s.lab(s.D[0].m(O,k),(v-128)/60.)
        for R in ribs: s.D[2].line(R,rw,255)
    def lab(s,O,tone=0.):
        s.T.append(tone); f=np.array([s.L.shape[1]/s.W,s.L.shape[0]/s.H])
        for a in(-1,0,1):
            for b in(-1,0,1):
                q=(np.asarray(O)+[a*s.W,b*s.H])*f
                if q[:,0].max()>0 and q[:,1].max()>0 and q[:,0].min()<s.L.shape[1] and q[:,1].min()<s.L.shape[0]: cv2.fillPoly(s.L,[np.round(q*16).astype(np.int32)],len(s.T)-1,cv2.LINE_8,4)
    def mosaic(s,grow,lane):
        """every leaf grows by at most grow inches until only a lane is left between it and its neighbours: mask, tone"""
        p=80; L=np.pad(s.L,p,mode='wrap'); d,n=cv2.distanceTransformWithLabels((L==0).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); z=np.zeros(n.max()+1,np.int32); z[n[L>0]]=L[L>0]; I=z[n]; e=np.zeros(I.shape,np.uint8)+1
        for ax in(0,1): c=I!=np.roll(I,1,ax); e[c]=0; e[np.roll(c,-1,ax)]=0
        b=cv2.distanceTransform(e,cv2.DIST_L2,5); k=s.L.shape[1]/s.W; m=np.minimum(np.clip(grow*k-d+.5,0,1),np.clip(b-lane*k/2+.5,0,1)).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2.2); m=np.clip((m-.5)*2.2+.5,0,1); T=np.float32(s.T)[I]; c=lambda a:cv2.resize(a[p:-p,p:-p],(s.L.shape[1]//2,s.L.shape[0]//2),interpolation=cv2.INTER_AREA); return c(m),c(T.astype(np.float32))
    def free(s,O,gap,side=True):
        x=O[:,0]; h=s.W/2
        if side and (x.min()<gap*.6 or x.max()>h-gap*.6): return False
        return s.F.free(s.D[0].m(O,1),gap)<.004
def veins(Q,w,n=3,rake=.55,k=.36,t0=.22,t1=.74,mid=True):
    """midrib and side veins for a leaf with midrib Q"""
    L=[Q[1:int(len(Q)*.88)]] if mid else []; T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.c_[-T[:,1],T[:,0]]; l=np.linalg.norm(np.diff(Q,axis=0),axis=1).sum()
    for t in np.linspace(t0,t1,n) if n else ():
        i=int(t*(len(Q)-1)); r=k*w*math.sin(pi*t**.62)
        for z in(1,-1): L.append(np.array([Q[i],Q[i]+N[i]*z*r*.6+T[i]*r*rake*.7,Q[i]+N[i]*z*r+T[i]*r*rake*1.7]))
    return L
def ribs_(Q,w,n=3,t0=.10,t1=.90,tip=.62):
    """ribs that run along a leaf from its stalk and draw together at the tip"""
    T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; N=np.c_[-T[:,1],T[:,0]]; t=np.linspace(0,1,len(Q)); e=w*np.sin(pi*t**tip)*.5; L=[]
    for i,u in enumerate(np.linspace(-1,1,n+2)[1:-1]): z=(t>t0+.05*(i%2))&(t<t1-.16*abs(u)-.05*(i%2)); L.append((Q+N*(e*u*.92)[:,None])[z])
    return L
def qa_velv():
    """Titanic's B-60, the sofa: velvet in one tone, small curling ribbed leaves that almost touch, dark lanes between them. Read off the front of the sofa in H1726, which stands square to the camera: open scrolls 2.9 in wide in facing pairs 6.1 in apart, a ribbed shell hanging below each, sprays of ribbed leaves from a point between two pairs, a repeat of 9.5 in up and down. Across, 16.6 in fits what is seen but only half of it shows, so that and the smallest leaves are filled in"""
    W,H,w,h=16.6,9.5,1200,688; V=Vel(W,H,w,h,W/2,5); y0=-4.0
    def lf(x0,y0_,x1,y1,w_,turn=0.,lobes=0,n=3,g=.10):
        a=math.atan2(y1-y0_,x1-x0); l=math.hypot(x1-x0,y1-y0_); O,Q=hook(x0,y0_+y0,a-turn*.42,l*(1+.06*turn*turn),w_,turn,lobes); V.add(O,ribs_(Q,w_,n+1),g)
    # the open scroll and what lies in it
    t=np.linspace(-.80*pi,.86*pi,60); R=np.c_[3.02+1.36*np.cos(t),6.35+y0+2.15*np.sin(t)]; O=sw(R,(.20,.34,.46,.50,.46,.36,.24)); V.add(O,[np.c_[3.02+1.30*np.cos(t[4:-4]),6.35+y0+2.08*np.sin(t[4:-4])]],.10,.05,20)
    for x,y,r in((2.32,5.02,.40),(2.35,7.75,.36)): V.add(ell(x,y+y0,r,r*.92),[curl(x,y+y0,r*.62,1.2,0.)],.07,.05)
    for q_ in((2.95,8.05,3.85,5.55,.62,-.35,4,3),(2.75,7.35,3.25,5.0,.58,-.3,4,3),(2.45,7.1,2.55,5.65,.50,.3,3,2),(1.75,7.0,1.95,5.6,.46,.4,0,2),(1.85,8.2,1.35,7.0,.40,-.5,0,1),(3.4,8.2,4.05,6.9,.36,.2,0,1)): lf(*q_[:6],q_[6],q_[7],.075)
    # the shell below
    for i,(a,l,w_) in enumerate(((0.,3.5,.66),(.30,3.1,.56),(-.30,3.1,.56),(.62,2.5,.52),(-.62,2.5,.52))): O=petal(3.05,9.05+y0,pi/2+a*.62,l,w_*1.25,.70); V.add(O,[rot([[.3,0],[l*.86,0]],pi/2+a*.62,3.05,9.05+y0)],.075,.045,[30,0,0,-30,-30][i])
    V.add(ell(3.05,8.95+y0,.42,.26),[],.07); [lf(3.05+s_*.2,8.95,3.05+s_*1.15,8.72,.34,s_*.5,0,1,.06) for s_ in(1,-1)]
    # sprays from the point between two pairs
    for q_ in((8.1,6.0,4.95,7.15,1.30,-.35,5,4),(8.0,5.75,5.75,4.55,.95,.35,5,3),(7.75,6.45,6.35,8.0,.52,.25,0,2),(5.75,8.35,3.75,9.55,.62,.25,4,3),(5.95,8.25,7.95,8.05,.46,-.25,0,2),(5.9,8.55,7.55,9.45,.72,.3,4,3),(5.55,8.6,4.85,10.6,.72,.45,4,3)): lf(*q_)
    for i in(0,1): O=petal(8.3,5.75+y0,-pi/2-.30*i-.0,2.0-.3*i,.44,.72); V.add(O,[rot([[.3,0],[1.5,0]],-pi/2-.30*i,8.3,5.75+y0)],.075,.04) if i else (V.a.cut(O+[V.cx,0],.075),V.t.fill(O+[V.cx,0],150),V.F.take(O+[V.cx,0]),V.lab(O+[V.cx,0],.3),V.r.fill(O+[V.cx,0],0),V.r.line(rot([[.3,0],[1.6,0]],-pi/2,8.3+V.cx,5.75+y0),.04,255))
    for q_ in((8.05,6.6,7.55,8.0,.55,-.35,0,2),(8.0,9.0,7.75,10.8,.66,.3,4,3),(7.0,11.4,8.0,12.8,.75,.5,4,3)): lf(*q_)
    # on the first axis: a stem of leaves
    for y,l in((4.2,1.7),(7.0,1.9),(10.1,1.8),(12.4,1.4)): O=petal(V.cx,y+y0+l/2,-pi/2,l,.62,.6); [V.a.cut(O,.09),V.t.fill(O,150),V.F.take(O),V.lab(O,.3),V.r.fill(O,0),V.r.line(rot([[.2,0],[l*.8,0]],-pi/2,V.cx,y+y0+l/2),.045,255)]
    # the rest: curling leaves, large ones first, each as near to its neighbours as it can lie
    q=np.random.default_rng(12); n=0
    for l0,l1,tries,gap in((1.5,2.0,1500,.03),(1.0,1.5,7000,.03),(.70,1.0,14000,.028),(.42,.70,16000,.026),(.22,.42,14000,.024)):
        for _ in range(tries):
            x,y=q.uniform(0,W/2),q.uniform(0,H); l=q.uniform(l0,l1); a=q.uniform(0,2*pi); tn=q.uniform(.9,2.5)*q.choice((-1,1)); w_=l*q.uniform(.30,.44); O,Q=hook(x,y,a,l,w_,tn,3 if l>1. and _%2 else 0,.22,q.uniform(.5,.85))
            if V.free(O,gap): V.add(O,ribs_(Q,w_,3 if l>1.1 else 2 if l>.75 else 1 if l>.4 else 0),.0,.032 if l>.6 else .028); n+=1
    f,tn=V.mosaic(.050,.040); rb=np.minimum(V.r.out(),f); print('leaves',n,'share of lanes',round(1-float(f.mean()),3))
    one_tone('p1_qa_velv',f,tn,rb,W,H,'#937944','#38280d','#bfa873',801)
def one_tone(n,f,tone,rib,W,H,pile,lane,ribc,seed):
    """velvet of one colour: leaves of pile that stand up, sunk lanes between them, ribs pressed into the leaves"""
    h,w=f.shape; g=cv2.GaussianBlur(f,(0,0),.7); N_=nap(w,h,seed); tuft=pn(round(W*32),round(H*32),seed+3,w,h); body=wblur(f,4.5); edge=np.clip((body-.5)*2,0,1); ht=wblur(f,2.4)*4.6+wblur(f,7.)*3.-wblur(rib,1.0)*1.5
    dx=(np.roll(ht,-1,1)-np.roll(ht,1,1))*.5; dy=(np.roll(ht,-1,0)-np.roll(ht,1,0))*.5; lit=np.clip(-(dy*.75+dx*.35),-.9,.9)      # pile leans, so one flank of a leaf is a little lighter
    rim=np.clip(f-cv2.GaussianBlur(cv2.erode(f,np.ones((5,5),np.uint8)),(0,0),.8),0,1)      # the cut edge of the pile catches the light
    c=np.ones((h,w,3),np.float32)*rgb(pile)*(1+.085*tone+.07*N_+.075*tuft+.26*lit+.30*rim-.06*(1-edge))[...,None]; c=lay(c,np.clip(rib*1.1,0,1)*.62,ribc); c=c*g[...,None]+(np.ones((h,w,3),np.float32)*rgb(lane)*(1+.06*tuft)[...,None])*(1-g[...,None]); put(n+'.jpg',np.clip(c,0,1)); putn(n+'_n.png',(ht+.45*N_*g+.16*tuft*g).astype(np.float32),.62); q=np.clip(c,0,1)**2.2; print(n,'linear mean',np.round(q.mean((0,1)),3).tolist())
def qa_seat():
    """Titanic's B-60, the seats of the chairs: another velvet than the sofa's. One seat in H1726 laid flat shows large round, lobed masses 3.5 to 5 in wide, darker and full of fine light flecks, that all but touch; the pale ground comes through between them as pointed, toothed shapes with long arms, about a quarter of the whole. The masses stand as they do on that seat; how they go on over a whole repeat (11 by 13 in) and the veins inside them are guesses"""
    W,H,w,h=11.,13.,832,984; q=np.random.default_rng(31); V=Vel(W,H,w,h,0.,3); R=Pen(W,H,w,h)
    M=[(8.75,2.95,1.95,1.60,-.15,8),(3.75,.95,2.05,1.45,-.10,8),(2.35,3.45,1.55,1.00,-.35,6),(2.15,6.45,1.75,1.65,.4,7),(6.75,6.55,2.25,1.95,-.35,9),(10.85,5.65,1.55,1.45,.2,7),(3.75,11.0,2.55,1.95,.15,9),(9.75,9.55,1.95,1.80,-.3,8),(7.55,12.95,1.55,1.40,.3,7),(.55,9.15,1.25,1.35,.5,6),(.65,12.45,1.45,1.35,.1,7),(.20,1.95,.95,1.35,.2,6),(5.55,9.05,1.05,.80,-.2,5),(7.35,10.75,.75,.70,.0,5),(5.55,3.95,.0,.0,0,5)][:-1]
    def edge(rx,ry,n,a,cx,cy,i,k=1.):
        th=np.linspace(0,2*pi,481)[:-1]; z=a*2; big=np.abs(np.sin(n*(th-z)/2)); ph=(n*4*(th-z)/(2*pi))%1; r_=(.66+.36*big**.55)*(1+.05*np.sin(3*th+i)+.075*(np.abs(2*ph-1)-.5)); return rot(np.c_[rx*k*r_*np.cos(th),ry*k*r_*np.sin(th)],a,cx,cy)
    for i,(cx,cy,rx,ry,a,n) in enumerate(M):
        O=edge(rx*1.08,ry*1.08,n,a,cx,cy,i); V.lab(O,q.uniform(-1,1)); V.F.take(O); z=a*2; at=lambda t,u:rot([[rx*u*cos(t),ry*u*sin(t)]],a,cx,cy)[0]; big=rx>1.5
        for k in range(n):
            t0=z+(2*k+1)*pi/n; rib=np.array([at(t0+.10*math.sin(3*u+k),u) for u in np.linspace(.24,.92,12)]); R.line(spl(rib,3),.050,255)
            for j,u in enumerate(np.linspace(.34,.84,6 if big else 4)):
                for s_ in(1,-1): d=.64*pi/n; R.line(spl([at(t0+s_*d*x_*(.55+.55*u),u+.17*x_-.05*x_*x_+.018*math.sin(9*x_+j)) for x_ in(.16,.45,.72,.96)],4),.036+.022*q.random(),255)
            v=z+2*k*pi/n; [R.line(spl([at(v+.05*math.sin(6*u_+k),u_) for u_ in np.linspace(a_,b_,5)],4),.032,255) for a_,b_ in((.20,.40),(.47,.66))]
        for g_ in range(8 if big else 5): t=g_*2*pi/(8 if big else 5)+i; R.line(np.array([at(t,.06),at(t+.35,.17)]),.055,255)
        for _ in range(int(30*rx*ry)): t,u=q.uniform(0,2*pi),math.sqrt(q.uniform(.03,.85)); b=at(t,u); d=a+t+q.uniform(-.6,.6); l=q.uniform(.07,.18); R.line(np.array([b,b+[l*cos(d),l*sin(d)]]),.034,255)
    # what stays open: the pale shapes seen on the seat
    for b_,w_ in(([(6.0,2.75),(6.8,2.05),(7.9,1.60),(8.9,1.15),(10.2,.75)],(.5,.36,.42,.60,.2)),([(6.1,4.05),(7.2,4.30),(8.3,4.45),(9.4,4.40),(10.6,3.55)],(.6,.36,.48,.36,.2)),([(4.9,4.45),(3.9,4.75),(2.9,4.65),(1.5,5.15)],(1.05,.85,.42,.1)),([(3.6,8.85),(4.9,8.72),(5.9,9.2),(6.7,9.65),(7.6,10.0),(8.1,10.8),(7.5,11.75),(6.3,12.5)],(.15,.55,.75,.65,1.15,1.2,.9,.4)),([(6.9,9.45),(7.6,8.75),(8.9,8.05),(10.2,7.65),(11.4,7.45),(12.4,7.9)],(.5,.55,.40,.55,.40,.1))): V.F.take(sw(crom_(b_,8),w_))
    V.F.take(closed([(4.2,2.55),(5.25,3.0),(6.1,2.55),(6.2,3.05),(6.3,3.6),(6.75,4.15),(6.1,4.45),(5.35,4.55),(5.25,5.0),(4.35,5.4),(3.75,4.95),(3.0,4.75),(3.35,4.4),(4.55,3.95),(4.85,3.3)],5)); m_=0
    for l0,l1,tries,gap in((1.4,2.1,3000,.05),(.9,1.4,7000,.045),(.55,.9,9000,.04)):         # dark leaves fill the rest
        for _ in range(tries):
            l=q.uniform(l0,l1); w_=l*q.uniform(.40,.55); O,Q=hook(*(q.uniform(0,1,2)*[W,H]),q.uniform(0,2*pi),l,w_,q.uniform(.3,1.3)*q.choice((-1,1)),5 if l>1.1 else 4,.34)
            if V.F.free(O,gap)<.004: V.lab(O,q.uniform(-1,1)); V.F.take(O); [R.line(x_,.036,255) for x_ in veins(Q,w_,4 if l>1.1 else 3)]; m_+=1
    f,tn=V.mosaic(.055,.135); print('leaves',m_); f=(wblur(f,1.1)-.5)*2.2+.5; f=np.clip(f,0,1).astype(np.float32); rb=np.minimum(R.out(),cv2.erode(f,np.ones((5,5),np.uint8))); print('pale ground',round(1-float(f.mean()),3),'flecks',round(float(rb.mean()),3))
    g=cv2.GaussianBlur(f,(0,0),.7); N_=nap(w,h,841); tuft=pn(round(W*32),round(H*32),843,w,h); y=np.arange(h)[:,None]*np.ones((1,w)); wv=np.sin(2*pi*y/h*round(26*H)); near=wblur(f,5.)-.5; sh=1-.26*np.clip(wblur(np.roll(f,(2,1),(0,1)),1.6)-f,0,1)
    c=np.ones((h,w,3),np.float32)*rgb('#6f592e')*(1+.10*tn+.10*N_+.08*tuft-.30*np.clip(near,-.5,.5))[...,None]; c=lay(c,cv2.GaussianBlur(rb,(0,0),.6)*.74,'#ab955f'); gr=np.ones((h,w,3),np.float32)*rgb('#d3c092')*((1+.05*wv)*sh)[...,None]; c=gr*(1-g[...,None])+c*g[...,None]
    put('p1_qa_seat.jpg',np.clip(c,0,1)); putn('p1_qa_seat_n.png',(wblur(f,2.2)*5.-wblur(rb,1.)*1.3+.5*N_*g+.14*tuft*g+.18*wv*(1-g)).astype(np.float32),.7); z=np.clip(c,0,1)**2.2; print('p1_qa_seat linear mean',np.round(z.mean((0,1)),3).tolist())
#MARK od
def od_tap():
    """Titanic's B-59, the tub chair: a net-like basket of flowers over two drooping leaves, a ring and an open bell, each in a frame of thin scrolls that ends in a pair of volutes; pale on dark, 11 by 13 in, half drop. Drawn after H1732, the outside of the arm laid flat (lines and places) and the inside of the back (how full the leaves and flowers are)"""
    W,H,w,h=11.,13.,1024,1210; P=Pen(W,H,w,h); sx,sy=5.5/6.25,6.5/7.7
    for cx,cy in((2.75,3.55),(8.25,10.05)):
        M=lambda Q,z:(lambda q:(q if z>0 else q[::-1]))(np.c_[cx+z*sx*np.asarray(Q,float)[:,0],cy+sy*np.asarray(Q,float)[:,1]])
        fil=lambda Q,v=255:[P.fill(M(Q,z),v) for z in(1,-1)]; lin=lambda Q,w_,v=255:[P.line(M(Q,z),w_,v) for z in(1,-1)]
        def lf(x0,y0,x1,y1,w_,bend=0.,lobes=5,cut=.34,rib=.055,n=4,out_=True):
            a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); O=acanth(x0,y0,a,l,w_,bend,lobes,cut); fil(O); t=np.linspace(.06,.84,10); lin(rot(np.c_[t*l,bend*l*t*t],a,x0,y0),rib,0)
            for q in np.linspace(.18,.70,n):
                for z in(1,-1): lin(rot([[q*l,bend*l*q*q],[(q+.13)*l,bend*l*(q+.13)**2+z*w_*.33*math.sin(pi*q**.72)]],a,x0,y0),rib*.85,0)
        def pink(x,y,a,r):                      # carnation seen from the side: toothed fan over a small calyx
            th=np.linspace(-1.25,1.25,46); q=r*(.80+.20*np.abs(np.sin(th*5.2))**.7); O=np.r_[[[-.12*r,0]],np.c_[q*np.cos(th),q*np.sin(th)]]; fil(rot(O,a,x,y)); [lin(rot([[.30*r*cos(b),.30*r*sin(b)],[.74*r*cos(b),.74*r*sin(b)]],a,x,y),.050,0) for b in(-.9,-.45,0,.45,.9)]; fil(rot(leaf(-.34*r,0,0,.62*r,.34*r),a,x,y)); lin(rot([[.02*r,-.36*r],[.16*r,-.12*r],[.18*r,.12*r],[.02*r,.36*r]],a,x,y),.045,0)
        # frame
        lw=.175
        lin(spl([(6.25+.02,.30),(6.12,.72),(5.75,1.25),(4.98,2.15),(4.58,3.0),(4.52,3.65),(4.70,4.25)]),lw); lin(spl([(4.70,4.25),(4.15,4.05),(3.60,4.55),(3.05,5.18),(2.35,5.22)]),lw); lin(spl([(2.35,5.22),(2.78,5.70),(2.86,6.35),(2.62,7.05),(1.85,7.72),(1.00,8.08),(.42,8.10)]),lw)
        lin(spl([(.72,7.98),(.80,7.62),(.55,7.38),(.24,7.55),(.12,8.0),(.02,8.45)]),lw); fil(ell(.70,7.93,.16,.16)); lin([(2.35,5.22),(2.18,4.95)],lw*.95); lin([(2.35,5.22),(2.10,5.38)],lw*.8); fil(ell(2.12,5.36,.11,.11)); lin([(4.70,4.25),(4.95,4.40)],lw*.9); q=closed([(4.28,2.95),(4.42,3.75),(3.90,3.85),(4.02,3.45)],5); lin(np.r_[q,q[:1]],.12)
        # basket of net with its fan
        th=np.linspace(-pi+.42,-.42,60); fan=np.c_[1.95*np.cos(th)*(.95+.05*np.abs(np.sin(th*9))),-.42+1.85*np.sin(th)*(.95+.05*np.abs(np.sin(th*9)))]; P.fill(M(np.r_[fan,[[0,-.30]]],1),0)
        for r_ in(1.,.68,.40): P.line(M(np.c_[1.95*r_*np.cos(th),-.42+1.85*r_*np.sin(th)],1),.10 if r_<1 else .13)
        [P.line(M([[.30*cos(b),-.42+.30*sin(b)],[1.92*cos(b),-.42+1.82*sin(b)]],1),.085) for b in np.linspace(-pi+.42,-.42,10)]; [P.fill(M(ell(2.05*cos(b),-.42+1.95*sin(b),.15,.15),1)) for b in np.linspace(-pi+.42+.13,-.42-.13,9)]
        net=closed([(0,-.75),(.75,-.62),(1.35,-.10),(1.42,.55),(1.02,1.35),(.45,1.98),(0,2.25),(-.45,1.98),(-1.02,1.35),(-1.42,.55),(-1.35,-.10),(-.75,-.62)],5); P.fill(M(net,1),0); q_=Pen(W,H,w,h); q_.fill(M(net,1)); g_=Pen(W,H,w,h)
        for c in np.arange(-4.2,4.3,.60): g_.line(M([(c-2.4,-1.4),(c+1.2,2.8)],1),.115); g_.line(M([(c+2.4,-1.4),(c-1.2,2.8)],1),.115)
        P.m=np.where((q_.m>127)&(g_.m>127),255,P.m).astype(np.uint8); P.line(M(np.r_[net,net[:1]],1),.135)
        # leaves and flowers at its sides
        lf(1.05,1.30,2.62,1.42,1.02,.10,4,.36); lf(1.25,.10,2.42,-.62,.86,-.10,4,.36); lf(1.60,-.92,2.52,-1.42,.62,-.05,4,.36,n=3)
        lin(spl([(1.45,.55),(2.05,.52),(2.62,.36)]),.12); [fil(leaf(x,y,a,.42,.20)) for x,y,a in((1.95,.50,-.75),(2.20,.48,.75),(2.40,.42,-.8))]; pink(2.85,.30,-.12,.74); lin(spl([(1.45,-1.55),(1.72,-1.80),(1.98,-2.05)]),.12); [fil(leaf(x,y,a,.32,.17)) for x,y,a in((1.70,-1.78,-1.5),(1.72,-1.80,.1))]; pink(2.08,-2.14,-.72,.66)
        lin([(.55,-2.25),(.66,-2.62)],.11); pink(.70,-2.72,-1.25,.58); P.line(M([(0,-2.25),(0,-2.85)],1),.11); P.fill(M(bloom(0,-3.05,.40,6,.3,.30),1)); P.fill(M(ell(0,-3.05,.12,.12),1),0)
        # the two drooping leaves, a smaller pair under them
        lf(.12,2.55,2.72,2.95,1.42,.10,7,.30,.065,6); lf(.25,3.30,1.75,3.78,.70,-.16,4,.34,.055,3); lf(.15,3.85,1.28,4.42,.44,-.10,3,.30,.05,2); P.fill(M(leaf(0,2.35,pi/2,1.9,.62),1)); P.line(M([(0,2.5),(0,3.9)],1),.06,0)
        # ring and open bell
        P.fill(M(ell(0,4.72,.60,.40),1)); P.fill(M(ell(0,4.72,.40,.21),1),0); P.line(M([(-.36,4.74),(.36,4.74)],1),.075); lin(spl([(.38,5.10),(.44,5.62),(.92,5.86),(1.36,5.66),(1.14,6.18),(.70,6.48),(.36,6.32),(.27,6.88),(0,7.22)],6),.165); lin([(0,5.18),(.38,5.10)],.14); lin(spl([(0,5.65),(.10,6.1),(0,6.55)]),.075)
    f=P.out(); print('figure',round(float(f.mean()),3)); g=cv2.GaussianBlur(f,(0,0),.75); N_=nap(w,h,861); tuft=pn(round(W*30),round(H*30),863,w,h); x=np.arange(w)[None]*np.ones((h,1)); y=np.arange(h)[:,None]*np.ones((1,w)); wv=np.sin(2*pi*y/h*round(24*H)); wf=np.sin(2*pi*x/w*round(30*W)); near=wblur(f,5.)-.5
    sh=1-.30*np.clip(wblur(np.roll(f,(2,1),(0,1)),1.6)-f,0,1); gr=np.ones((h,w,3),np.float32)*rgb('#473d22')*((1+.09*tuft+.05*wv+.10*N_)*sh)[...,None]; c=np.ones((h,w,3),np.float32)*rgb('#cdbb85')*(1+.045*wf+.04*wv+.05*tuft-.10*np.clip(near,-.5,.5))[...,None]; c=gr*(1-g[...,None])+c*g[...,None]
    put('p1_od_tap.jpg',np.clip(c,0,1)); putn('p1_od_tap_n.png',(wblur(f,2.)*5.+.30*wf*g+.30*wv*g+.35*tuft*(1-g)+.4*N_*(1-g)).astype(np.float32),.7); z=np.clip(c,0,1)**2.2; print('p1_od_tap linear mean',np.round(z.mean((0,1)),3).tolist())
#MARK tapestry
class Tap:
    """furniture tapestry, drawn in inches and then woven: every stitch has one flat colour, so outlines go in steps as in the real cloth"""
    def __init__(s,W,H,sx=30,sy=34,ss=4): s.W,s.H=W,H; s.nx,s.ny,s.ss=round(W*sx),round(H*sy),ss; s.k=np.array([s.nx*ss/W,s.ny*ss/H]); s.m=np.zeros((s.ny*ss,s.nx*ss,3),np.float32)
    def _at(s,P):
        P=np.asarray(P,float); o=[]
        for a in(-1,0,1):
            for b in(-1,0,1):
                q=(P+[a*s.W,b*s.H])*s.k
                if q[:,0].max()>-9 and q[:,1].max()>-9 and q[:,0].min()<s.m.shape[1]+9 and q[:,1].min()<s.m.shape[0]+9: o.append(np.round(q*16).astype(np.int32))
        return o
    def fill(s,P,c): c=tuple(float(v) for v in rgb(c)); [cv2.fillPoly(s.m,[q],c,cv2.LINE_8,4) for q in s._at(P)]
    def line(s,P,w,c,close=False): c=tuple(float(v) for v in rgb(c)); [cv2.polylines(s.m,[q],close,c,max(1,int(round(w*s.k.mean()))),cv2.LINE_8,4) for q in s._at(P)]
    def dot(s,x,y,r_,c): s.fill(ell(x,y,r_,r_,0,24),c)
    def leaf(s,x0,y0,x1,y1,w,c,bend=0.,lobes=5,cut=.30,o=.055,veins=4):
        """leaf in three greens: dark edge, one half in shade, light streaks between the veins"""
        dk,md,lt,hi=c; a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); n=84; t=np.linspace(0,1,n); q=np.abs(np.sin(pi*lobes*t))**.55 if lobes else np.ones(n); e=w*np.sin(pi*t**.72)*.5*(1-cut+cut*q); u=t*l+.16*w*q*np.sin(pi*t)*(lobes>0); mid=bend*l*t*t; R=lambda A:rot(A,a,x0,y0)
        s.fill(R(np.r_[np.c_[u,mid+e+o],np.c_[u,mid-e-o][::-1]]),dk); s.fill(R(np.r_[np.c_[u,mid+e],np.c_[u,mid-e][::-1]]),md); s.fill(R(np.r_[np.c_[u,mid-e*.94],np.c_[t*l,mid][::-1]]),lt)
        for v in np.linspace(.16,.74,veins):
            i=int(v*(n-1)); j=min(n-1,int((v+.16)*(n-1)))
            s.fill(R(np.array([[t[i]*l+.05*l,mid[i]-e[i]*.12],[t[i]*l+.12*l,mid[j]-e[j]*.72],[t[j]*l+.02*l,mid[j]-e[j]*.62],[t[i]*l+.12*l,mid[i]-e[i]*.10]])),hi); s.line(R(np.array([[t[i]*l,mid[i]],[t[j]*l,mid[j]+e[j]*.70]])),.035,dk); s.line(R(np.array([[t[i]*l,mid[i]],[t[j]*l,mid[j]-e[j]*.78]])),.035,md)
        s.line(R(np.c_[t*l,mid][2:-6]),.055,dk)
    def rose(s,x,y,r_,c,a0=0.,n=6,o=.05):
        """full rose seen from the front: broad overlapping petals with light rims, the heart in shade"""
        dk,md,lt,hi=c; q=np.random.default_rng(int(abs(x*97+y*31+r_*11)*10)+1)
        for ring,(k,m_,w_) in enumerate(((1.,n,1.18),(.74,n-1,1.06),(.50,4,.98))):
            for i in range(m_):
                b=a0+i*2*pi/m_+ring*.55+q.uniform(-.10,.10); R_=r_*k*q.uniform(.93,1.05); d=R_*.50; cx,cy=x+d*cos(b),y+d*sin(b)
                E=lambda f,sh=0.:(lambda th:np.c_[cx+cos(b)*R_*(.50*f*np.cos(th)-sh)-sin(b)*R_*w_*.52*f*np.sin(th),cy+sin(b)*R_*(.50*f*np.cos(th)-sh)+cos(b)*R_*w_*.52*f*np.sin(th)])(np.linspace(0,2*pi,41)[:-1])
                s.fill(E(1.+2*o/R_),dk); s.fill(E(1.),hi if ring<2 else lt); s.fill(E(.93,.07),lt if ring<2 else md); s.fill(E(.78,.15),md); s.fill(E(.52,.27),dk)
        s.dot(x,y,r_*.20,dk); s.line(curl(x,y,r_*.17,1.3,a0),.045,lt)
    def flower(s,x,y,r_,c,n=5,a0=0.,eye='#c9a64c',o=.045):
        dk,md,lt,hi=c
        for i in range(n): b=a0+i*2*pi/n; s.fill(petal(x,y,b,r_*1.06+o,r_*.98,.62),dk); s.fill(petal(x+.05*cos(b),y+.05*sin(b),b,r_*.96,r_*.82,.62),md); s.fill(petal(x+.30*r_*cos(b),y+.30*r_*sin(b),b,r_*.62,r_*.60,.6),lt); s.line(np.array([[x+.25*r_*cos(b),y+.25*r_*sin(b)],[x+.74*r_*cos(b),y+.74*r_*sin(b)]]),.035,dk)
        s.dot(x,y,r_*.25+o*.5,dk); s.dot(x,y,r_*.21,eye)
    def bud(s,x,y,a,l,c,g):
        dk,md,lt,hi=c; s.fill(petal(x,y,a,l+.05,l*.72,.55),dk); s.fill(petal(x,y,a,l*.94,l*.56,.55),md); s.fill(rot(np.array([(.35*l,-.03),(.88*l,-.10*l),(.80*l,.02)]),a,x,y),hi); [s.fill(leaf(x,y,a+d,l*.62,l*.26,.1*d),g[1]) for d in(.42,-.42)]; s.dot(x,y,l*.16,g[0])
    def stitches(s): return s.m[s.ss//2::s.ss,s.ss//2::s.ss].copy()
def weave_tap(n,A,W,H,w,h,seed,rib=.16,q=92,rel=1.,nrm=True,slub=.035,mot=.03):
    """stitches A (rows, columns) as a ribbed wool tapestry: the wefts beat down over upright ribs, each thread a little its own tone"""
    ny,nx=A.shape[:2]; rg=np.random.default_rng(seed); x=(np.arange(w)+.5)/w*nx; y=(np.arange(h)+.5)/h*ny; ix=np.floor(x).astype(int)%nx; odd=(ix%2)*.5; Y=(y[:,None]+odd[None]*1.); iy=np.floor(Y).astype(int)%ny; col=A[iy,np.broadcast_to(ix,(h,w))]                # every other rib half a stitch lower
    fy=Y%1; fx=x%1; ht=np.sqrt(np.clip(1-(2*fy-1)**2*.80,0,1))*.55+np.sqrt(np.clip(1-(2*fx[None]-1)**2*.75,0,1))*.45; tn=1+slub*.4*rg.normal(size=ny)[iy]+slub*.8*rg.normal(size=(ny,nx))[iy,np.broadcast_to(ix,(h,w))]+mot*pn(60,40,seed+2,w,h)
    c=col*(tn*(1-rib+rib*1.6*(ht-.35)))[...,None]; put(n+'.jpg',np.clip(c,0,1),q); nrm and putn(n+'_n.png',(ht*1.25*rel+.10*pn(1.5,1.5,seed+4,w,h)).astype(np.float32),1.); z=np.clip(c,0,1)**2.2; print(n,'linear mean',np.round(z.mean((0,1)),3).tolist())
GRN=('#2b3422','#4d5a35','#6f7a47','#98a066'); TEA=('#22332f','#3d574e','#5f7c6d','#8fa693'); OLV=('#3a3419','#61582c','#877a42','#b0a26a')
ROS=('#43151b','#702a2f','#9a4d4c','#c48878'); PLU=('#331a28','#573244','#7a5364','#a58390'); BLU=('#232f44','#3f5371','#647a96','#9fb0bf'); IVO=('#6b5336','#a98e62','#cdb78a','#eadfbf')
def ad_tap():
    """Titanic's B-51: the tapestry of the shield-back chairs and the settee, after the photograph of the room. Sprays of dark leaves and round dark flowers stand close together on a light ground, about 6 in from one to the next; the seat of the chair shows them side by side: leaves, a round flower over two scrolling leaves with thin branches above it, a rose under a pointed leaf. Colours are guesses, light and dark are not"""
    W,H=14.,16.; T_=Tap(W,H); T_.m[:]=rgb('#d3c398'); t=T_
    def stem(P,w=.10,c=GRN): t.line(spl(P),w+.05,c[0]); t.line(spl(P),w*.55,c[2])
    def spray(x,y,k=1.,c=GRN,c2=TEA,f=1):              # five leaves from one stalk
        X=lambda a,b:(x+f*k*a,y+k*b); stem([X(.2,3.0),X(.1,1.6),X(0,.4)],.12)
        for a0,b0,a1,b1,w_,b_,g in((.1,1.7,-2.35,2.35,1.05,.12,c2),(.1,1.8,2.2,2.6,1.0,-.12,c),(0,.7,-2.45,.05,1.25,-.12,c),(0,.7,2.35,-.2,1.2,.12,c2),(0,.45,-1.15,-1.95,1.15,.10,c2),(0,.45,1.30,-1.85,1.10,-.10,c),(0,.5,.05,-2.45,1.15,.0,c)): t.leaf(*X(a0,b0),*X(a1,b1),w_*k,g,b_*f)
        [t.dot(*X(a,b),.17*k,'#4e1b21') or t.dot(*X(a-.03,b-.03),.11*k,'#a75a57') for a,b in((-.35,-.1),(.30,-.25),(0,.25))]
    def posy(x,y,k=1.,c=ROS,f=1):                      # round flower over two scrolling leaves, branches above
        X=lambda a,b:(x+f*k*a,y+k*b)
        stem([X(-.1,-.7),X(-.9,-1.9),X(-2.2,-2.5)],.07); stem([X(.1,-.7),X(.55,-2.1),X(1.7,-3.0)],.07); stem([X(0,-.8),X(-.15,-2.0),X(.05,-3.2)],.07)
        for s_ in(1,-1): t.leaf(*X(s_*.25,.75),*X(s_*2.75,.55),1.15*k,GRN if s_*f>0 else TEA,-.18*s_*f,6,.34); t.leaf(*X(s_*.2,.95),*X(s_*1.7,2.0),.80*k,TEA if s_*f>0 else GRN,.10*s_*f,4); t.line(curl(*X(s_*2.65,.95),.36*k,1.0,-pi/2 if s_*f>0 else -pi/2,1 if s_*f<0 else -1),.12,GRN[0])
        for a0,b0,a1,b1,w_ in((-.9,-1.75,-2.0,-1.15,.62),(-1.4,-2.2,-1.7,-3.2,.60),(.6,-1.9,1.75,-1.55,.62),(1.1,-2.55,.75,-3.4,.55),(-.1,-1.7,-.8,-2.6,.55)): t.leaf(*X(a0,b0),*X(a1,b1),w_*k,OLV,.08,3,.25,.045,3)
        t.flower(*X(-2.35,-2.62),.55*k,BLU,5,.3); t.flower(*X(1.85,-3.12),.58*k,PLU,5,.1); t.bud(*X(.05,-3.1),-pi/2,.85*k,c,GRN); t.rose(*X(0,0),1.18*k,c,.4)
    def rosy(x,y,k=1.,c=ROS,f=1):                      # a rose under a pointed leaf
        X=lambda a,b:(x+f*k*a,y+k*b); t.leaf(*X(.1,-.6),*X(.55,-3.35),1.45*k,GRN,.10*f,6); t.leaf(*X(-.4,-.5),*X(-2.35,-1.75),1.10*k,TEA,-.12*f); t.leaf(*X(.6,-.3),*X(2.55,-1.25),1.05*k,OLV,.12*f); t.leaf(*X(-.5,.6),*X(-2.2,1.75),1.05*k,GRN,.12*f); t.leaf(*X(.5,.7),*X(2.15,1.95),1.05*k,TEA,-.12*f); t.leaf(*X(0,.9),*X(-.2,2.6),.95*k,GRN,.05)
        t.rose(*X(0,0),1.42*k,c,.1,7); t.bud(*X(-1.55,-.05),pi if f>0 else 0.,.80*k,c,GRN); t.flower(*X(1.75,.45),.52*k,IVO,5,.4,'#8a5a2c')
    stem([(3.6,5.9),(5.0,7.4),(6.6,8.3),(7.1,9.6)],.10); stem([(10.6,6.9),(11.6,8.4),(13.2,9.6),(14.1,11.2)],.10); stem([(7.2,14.4),(8.4,15.6),(10.0,16.9),(10.5,18.2)],.10); stem([(.2,14.4),(1.6,15.9),(3.2,17.6)],.10)
    posy(3.45,4.6,1.34); rosy(10.55,4.3,1.38,PLU); spray(7.0,11.9,1.34); rosy(.0,12.3,1.30,ROS,-1)
    for q_ in((7.0,7.9,7.1,5.8,1.0,OLV,.1),(7.0,.6,6.7,2.4,1.0,TEA,.1),(3.6,8.3,3.3,10.2,1.0,TEA,-.1),(4.9,8.2,4.2,9.9,.8,OLV,.1),(10.9,8.7,10.4,10.6,1.05,GRN,.1),(11.9,8.6,12.2,10.0,.8,OLV,-.1),(3.3,14.9,4.4,13.6,.85,OLV,.1),(10.6,14.7,9.9,13.3,.9,TEA,.1),(6.2,3.4,7.0,4.6,.8,GRN,.1),(13.7,1.4,13.2,.2,.8,GRN,.1),(.3,1.6,1.0,.4,.8,TEA,.1),(13.8,7.2,13.0,6.4,.75,TEA,.1),(.35,6.4,1.0,7.4,.75,OLV,.1)): t.leaf(*q_[:6],q_[6],4)
    for x,y,c in((7.05,8.35,ROS),(3.9,10.9,BLU),(10.7,11.3,ROS),(6.9,3.9,BLU),(13.95,6.0,ROS),(3.1,13.9,PLU),(10.9,15.2,BLU),(6.7,.2,PLU)): t.flower(x,y,.66,c,5,.2)
    A=t.stitches(); print('dark share',round(float((A.mean(2)<.55).mean()),3)); weave_tap('p2_ad_tap',A,W,H,980,1120,871,nrm=False)
#MARK trellis
def trellis(t,cols,kx=1.):
    """Olympic's C-76, the satinwood room: rosettes in a slanting trellis. Drawn after the chair back in H1587, laid flat and its eleven whole repeats averaged (keep/making/cloth/16_c76_compare.jpg): 5.5 by 6 in with a second rosette in the middle"""
    gr,dk,md,pale,band,line_,leaf_,dot_=cols; t.m[:]=rgb(gr); X=lambda P:np.asarray(P,float)*[kx,1.]
    W,H=5.5,6.
    def band_(cx,cy,sg,parts,a,b):                    # a slanting band from (cx,cy), sg 1 falls to the right
        d=np.array([W/2,sg*H/2]); n=np.array([-d[1],d[0]])/np.hypot(*d)
        for o,w_,c in parts: t.fill(X([d*a+n*(o-w_/2)+[cx,cy],d*b+n*(o-w_/2)+[cx,cy],d*b+n*(o+w_/2)+[cx,cy],d*a+n*(o+w_/2)+[cx,cy]]),c)
    C=((W/2,0.),(0.,H/2))                             # crossings; rosettes stand at (0,0) and (W/2,H/2)
    for cx,cy in C:                                    # under: broad soft band, falls to the right, stops short of the crossings
        band_(cx,cy,1,((0,.50,band),(-.17,.045,line_),(0,.045,line_),(.17,.045,line_),(-.27,.05,md),(.27,.05,md)),.13,.87)
    for cx,cy in C:                                    # over: rises to the right and runs through
        band_(cx,cy,-1,((0,.62,gr),(-.20,.15,dk),(.20,.15,dk),(-.075,.035,md),(.075,.035,md),(0,.075,pale)),-.02,1.02)
    for cx,cy in((0.,0.),(W/2,H/2)):
        R=lambda x,y:X([[cx+x,cy+y]])[0]; F=lambda P,c:t.fill(X(np.asarray(P,float)+[cx,cy]),c)
        for sy_ in(1,-1):
            for sx_ in(1,-1):                         # sprigs on both sides of the pale spot
                bx,by=sx_*.20,sy_*1.62
                for a,l,w_ in((.15,.50,.24),(-.55,.46,.22),(.85,.44,.22),(1.55,.36,.18)):
                    b=math.atan2(sy_*sin(a),sx_*cos(a)); F(leaf(bx,by,b,l,w_),leaf_ if a in(.15,.85) else dk)
                F(ell(sx_*1.09,sy_*.95,.150,.150,0,20),dk); F(ell(sx_*1.09,sy_*.95,.05,.05,0,12),md); F(ell(sx_*1.50,sy_*.36,.135,.115,0,20),dot_)
                F(leaf(sx_*1.42,sy_*.92,math.atan2(sy_*-.8,sx_*.6),.34,.15),leaf_); F(leaf(sx_*.86,sy_*1.22,math.atan2(sy_*.75,sx_*-.35),.36,.16),leaf_)
            F(ell(0,sy_*2.12,.235,.235,0,28),pale); F(ell(0,sy_*2.12,.08,.08,0,14),md)
        n=8; th=np.linspace(0,2*pi,241)[:-1]          # the wreath
        F(np.c_[np.cos(th),np.sin(th)]*(1.20+.05*np.cos(n*th))[:,None],pale); F(np.c_[np.cos(th),np.sin(th)*1.06]*(.93+.11*np.abs(np.cos(n*th/2))**.7)[:,None],dk)
        for i in range(n):
            b=i*2*pi/n
            for d in(.20,-.20): F(leaf(.60*cos(b+d*.4),.60*sin(b+d*.4),b+d*1.5,.36,.13),md)
            F(leaf(.56*cos(b+pi/n),.56*sin(b+pi/n),b+pi/n+.9,.30,.10),leaf_)
        F(np.c_[np.cos(th),np.sin(th)]*(.44+.075*np.cos(n*th))[:,None],pale); F(np.c_[np.cos(th),np.sin(th)]*(.25+.02*np.cos(n*th))[:,None],md); F(ell(0,0,.165,.165,0,24),dk)
    for cx,cy in C:                                    # the crossing: four dark petals round a pale eye
        F=lambda P,c:t.fill(X(np.asarray(P,float)+[cx,cy]),c); F(ell(0,0,.43,.43,0,32),gr); [F(ell(.21*cos(b),.21*sin(b),.175,.155,b,22),dk) for b in np.arange(4)*pi/2+pi/4]; F(ell(0,0,.125,.125,0,20),pale); F(ell(0,0,.05,.05,0,12),md)
def ir_tap():
    """B-53 (after Olympic's C-76): cream ground, red-brown figure; the colours are a guess, light and dark are not"""
    T_=Tap(5.5,6.,44,44,5); trellis(T_,('#d9c79a','#5a2419','#8a5038','#efe2bd','#a98a5e','#84653f','#6d5a34','#7a3524')); weave_tap('p2_ir_tap',T_.stitches(),5.5,6.,640,700,881,nrm=False)
def ff_ring():
    """the satinwood cabins: the same cloth, blue and cream; two by two repeats to the foot"""
    T_=Tap(6.,6.,42,42,5); trellis(T_,('#d3cbb0','#2b4157','#54708a','#ece4cb','#93a0a0','#6b7f8c','#6f8468','#b07a6c'),6/5.5); A=T_.stitches(); weave_tap('ff_ring',np.tile(A,(2,2,1)),12.,12.,1024,1024,883,nrm=False)
#MARK adam
def adam_():
    """Olympic's C-84 (Fig. 102): broad pale scrolls on a dark ground, each rolled round a dark round flower, the flowers about 10 in apart, full lobed leaves on the scrolls and only narrow dark lanes between them. Read off the back of the armchair, whose print is coarse: the scrolls, flowers and proportions are seen, the finer drawing is ours. 18 by 18 in, half drop"""
    W=H=18.; N=1024; P=Pen(W,H,N,N); R=Pen(W,H,N,N); F=Pen(W,H,N,N); L=Pen(W,H,N,N)          # figure, ribs in it, eyes, the drawing of the dark flowers
    for cx,cy in((9.,0.),(0.,9.)):
        M=lambda Q,z:(lambda q:q if z>0 else q[::-1])(np.c_[cx+z*np.asarray(Q,float)[:,0],cy+np.asarray(Q,float)[:,1]]); Z=(1,-1)
        cut=lambda Q,g=.13:[(P.cut(M(Q,z),g),R.fill(M(Q,z),0)) for z in Z]; ln=lambda Q,w_=.07:[R.line(M(Q,z),w_) for z in Z]
        def lf(x0,y0,x1,y1,w_,bend=0.,lobes=5,cu=.34,n=4,g=.13):
            a=math.atan2(y1-y0,x1-x0); l=math.hypot(x1-x0,y1-y0); cut(acanth(x0,y0,a,l,w_,bend,lobes,cu),g); t=np.linspace(.06,.84,10); ln(rot(np.c_[t*l,bend*l*t*t],a,x0,y0),.075)
            for q in np.linspace(.18,.68,n):
                for z in(1,-1): ln(rot([[q*l,bend*l*q*q],[(q+.15)*l,bend*l*(q+.15)**2+z*w_*.32*math.sin(pi*q**.72)]],a,x0,y0),.055)
        # palmette on the axis
        for a,l,w_ in((1.35,2.0,.95),(.95,2.45,1.0),(.52,2.8,1.02)): O=petal(.12*math.sin(a),5.0,-pi/2+a,l,w_,.70); cut(O,.10); ln(rot([[.6,0],[l*.80,0]],-pi/2+a,.12*math.sin(a),5.0))
        O=petal(cx,cy+5.0,-pi/2,3.1,1.05,.70); P.cut(O,.10); R.fill(O,0); R.line(rot([[.6,0],[2.5,0]],-pi/2,cx,cy+5.0),.07)
        lf(.25,5.35,2.0,6.35,1.0,-.12,4); O=ell(cx,cy+5.25,.52,.40); P.cut(O,.10); R.fill(O,0); F.fill(ell(cx,cy+5.25,.26,.20))
        # the scroll
        S=[(.10,12.3),(.75,11.1),(1.9,9.85),(3.5,8.95),(5.3,8.35),(6.85,7.15),(7.62,5.3),(7.25,3.3),(5.85,1.95),(4.0,1.80),(2.55,2.85),(2.15,4.50),(2.75,5.95),(4.05,6.62),(5.25,6.20)]; wd=(.45,1.05,1.35,1.50,1.60,1.62,1.55,1.42,1.30,1.18,1.06,.94,.80,.62,.10)
        lf(7.0,6.9,8.72,10.1,1.75,.10,5); lf(5.2,8.35,6.60,10.95,1.80,-.12,5); lf(2.6,9.65,4.55,12.35,1.75,-.10,5); lf(7.35,4.1,8.80,1.75,1.45,-.10,4); lf(5.9,2.0,7.55,-.55,1.55,.10,4); lf(3.1,2.3,2.15,-.45,1.45,-.10,4); lf(1.55,10.3,.62,7.55,1.25,.12,4); lf(5.0,8.4,2.55,7.70,1.10,.14,4); lf(6.35,7.7,4.2,7.45,.80,.10,3,.30,3)
        cut(sw(spl(S,9),wd),.15); ln(sw(spl(S[1:-1],9),(.02,.03))[:len(spl(S[1:-1],9))],.075)
        for i,(x0,y0,x1,y1,w_,b) in enumerate(((7.35,6.1,5.75,5.75,.95,.2),(7.0,3.5,6.15,4.55,.72,-.2),(5.9,2.4,5.2,3.05,.62,-.2),(3.2,2.3,3.75,3.05,.72,.2),(2.35,5.1,3.12,4.95,.70,-.2),(3.0,6.0,3.75,5.62,.55,-.2))): lf(x0,y0,x1,y1,w_,b,3,.30,2,.10)
        # the flower it rolls round: dark, close inside the pale ring, only its petals' edges and its eye pale
        c0=(4.72,4.28)
        for z in Z:
            for r0,l,w_,n_,a0 in((.95,.86,.80,9,.2),(.42,.74,.62,7,.5)):
                for b in np.arange(n_)*2*pi/n_+a0: O=M(petal(c0[0]+r0*cos(b),c0[1]+r0*sin(b),b,l,w_,.70),z); L.line(O,.20,0,True); L.fill(O,0); L.line(O,.075,255,True); L.line(M(rot([[.08,0],[l*.55,0]],b,c0[0]+r0*cos(b),c0[1]+r0*sin(b)),z),.05,170)
            L.cut(M(ell(*c0,.42,.42),z),.09); F.fill(M(ell(*c0,.16,.16),z))
        # leaves that fill the open ground: between the backs of the scrolls, under the flower, over the palmette
        for q_ in((8.72,3.2,8.35,6.4,1.0,.10,4,.30,3),(3.9,7.75,6.1,6.95,.95,-.12,4,.30,3),(1.0,7.6,2.35,8.8,.80,-.12,3,.30,2),(.75,1.55,1.75,.15,.80,.10,3,.30,2)): lf(*q_)
        # drop on the axis and dots
        O=petal(cx,cy+9.4,pi/2,1.7,.62,.6); P.cut(O,.12); [P.cut(ell(cx,cy+y,r_,r_),.08) for y,r_ in((7.15,.20),(7.75,.26),(8.5,.33))]
    f=P.out(); q=(np.tile(f,(3,3))>.5).astype('u1'); _,lb,st,_=cv2.connectedComponentsWithStats(q,connectivity=4); bad=(st[:,4]<.20*(N/W)**2)&(np.arange(len(st))>0); f=f*(1-cv2.dilate(bad[lb].astype('u1'),np.ones((5,5),'u1'))[N:2*N,N:2*N]); f=np.maximum(f,L.out())      # crumbs left where one leaf cuts another go
    rb=np.minimum(R.out(),f); fl=np.minimum(F.out(),f); print('pale share',round(float((f*(1-fl)).mean()),3)); return f,rb,fl
def silk_fig(n,D,W,ground,fig,mid,seed,hi=.06):
    """brocaded silk: satin ground with fine level ribs, the figure in a twill that takes the light the other way"""
    f,rb,fl=D; N=f.shape[0]; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); g=cv2.GaussianBlur(f*(1-fl),(0,0),.7); mr=cv2.GaussianBlur(np.maximum(rb*.75,0),(0,0),.6)*g; rep=np.sin(2*pi*yy/N*round(W*26)); tw=np.sin(2*pi*(xx*round(W*17)+yy*round(W*17))/N); wp=np.sin(2*pi*xx/N*round(W*30)); sl=pn(70,1.4,seed,N,N)
    sh=1-.24*np.clip(wblur(np.roll(f,(2,1),(0,1)),1.5)-f,0,1); a=np.ones((N,N,3),np.float32)*rgb(ground)*((1+.055*rep+.02*wp+.035*sl)*sh)[...,None]; b=np.ones((N,N,3),np.float32)*rgb(fig)*(1+hi*tw+.02*sl)[...,None]; c=a*(1-g[...,None])+b*g[...,None]; c=lay(c,mr,mid); c=lay(c,cv2.GaussianBlur(fl,(0,0),.6)*.34,mid); c=c*(1+.022*pn(120,90,seed+3,N,N))[...,None]; put(n+'.jpg',np.clip(c,0,1)); z=np.clip(c,0,1)**2.2; print(n,'linear mean',np.round(z.mean((0,1)),3).tolist())
    return wblur(f*(1-fl),1.4)*2.4+.32*tw*g+.30*rep*(1-g)-wblur(rb,.9)*.5
def ff_adam(): silk_fig('ff_adam',adam_(),18.,'#6d2229','#d2b98a','#8f5a41',901)
def ad_dam(): h=silk_fig('p2_ad_dam',adam_(),18.,'#3f5759','#d2c69f','#7d8a72',905); putn('p2_ad_dam_n.png',h.astype(np.float32),.8)
#MARK l4
def frond(D,g,P,wd,n=6,dep=.34,side=1,rib=.075,mid=True,both=False,base=.05):
    """an acanthus scroll: path P in inches from the root to the tip, widths wd, n lobes on its outer side, a pale rib from every notch back to the middle"""
    c=spl(P,10); m=len(c); t=np.linspace(0,1,m); d=np.gradient(c,axis=0); d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9; nr=np.c_[-d[:,1],d[:,0]]*side; w=np.interp(t,np.linspace(0,1,len(wd)),wd)
    lob=lambda q:1-dep*(1-np.abs(np.sin(pi*((t*n+q)%1)))**.55); a=c+nr*(w*(.5 if both else .62)*lob(0))[:,None]; b=c-nr*(w*(.5*lob(.35) if both else .38))[:,None]; D.cut(np.r_[a,b[::-1]],g)
    if mid: D.line(c[int(base*m):int(.90*m)],rib)
    for z,o,q0 in((1,.5 if both else .62,0.),(-1,.5 if both else .38,.35 if both else 0.)):
        if z<0 and not both: continue
        for i in range(1,n+1):
            te=(i-q0)/n
            if te<.12 or te>.94: continue
            ks=np.linspace(max(0,te-.95/n),te,9); u=np.linspace(0,1,9); j=np.clip((ks*(m-1)).astype(int),0,m-1); D.line(c[j]+nr[j]*(z*w[j]*(.04+(o*(1-dep)*.96-.04)*u**1.5))[:,None],rib)
def bloom_(D,g,x,y,r_,n=8,a0=0.,rib=.065,eye=True):
    """an open flower: two rings of petals, each with a gap round it"""
    for rr,l,w_,k,o in((.40,.66,1.9,n,0.),(.10,.62,1.7,max(5,n-2),.35)):
        for b in np.arange(k)*2*pi/k+a0+o: D.cut(petal(x+rr*r_*cos(b),y+rr*r_*sin(b),b,l*r_,w_*pi*(rr+l*.6)*r_/k,.66),g); D.line(rot([(l*r_*.30,0),(l*r_*.80,0)],b,x+rr*r_*cos(b),y+rr*r_*sin(b)),rib)
    if eye: D.cut(ell(x,y,.20*r_,.20*r_),g); D.fill(ell(x,y,.09*r_,.09*r_),0)
def drop_(f,a,b):
    """islands of f smaller than a and holes smaller than b (square pixels) go; over the wrap"""
    h,w=f.shape; q=np.tile(f.astype(np.uint8),(3,3))
    for k,(m,con) in enumerate(((a,4),(b,8))):
        q=q if k==0 else 1-q; n,l,st,_=cv2.connectedComponentsWithStats(q,connectivity=con); ok=st[:,4]>=m; ok[0]=False; q=ok[l].astype(np.uint8); q=q if k==0 else 1-q
    return q[h:2*h,w:2*w]>0
class Grown:
    """drawn like Half, but every shape is a leaf of a Vel, which grows into the ground until a narrow lane is left; keep() marks ground that has to stay open"""
    def __init__(s,V): s.V=V
    def cut(s,Q,g): s.V.add(np.asarray(Q,float),(),g,tone=0.)
    def fill(s,Q,v=255): s.V.D[2].fill(Q,255 if v==0 else 0)
    def line(s,Q,w,v=0): s.V.D[2].line(Q,w,255)
    def out(s,grow,lane,src,cut_=0.,lo=92,hi=150):
        """the drawn shapes, and between them what is dark in the traced photograph src as well; a lane between neighbours and the drawn ribs stay pale"""
        V=s.V; h,w=V.a.h,V.a.w; m,_=V.mosaic(grow,lane); d,_=V.mosaic(.04,lane); big=cv2.resize(np.pad(src,20,mode='wrap'),None,fx=w*2/src.shape[1],fy=h*2/src.shape[0],interpolation=cv2.INTER_CUBIC); a,b=(big.shape[0]-h*2)//2,(big.shape[1]-w*2)//2; big=big[a:a+h*2,b:b+w*2]; k=w*2/V.W
        dark=wblur(big,.045*k)<np.clip(wblur(big,.8*k)+cut_,lo,hi); dark=drop_(dark,(.22*k)**2,(.18*k)**2); dark=np.clip((wblur(dark.astype(np.float32),.05*k)-.5)*5+.5,0,1); dark=cv2.resize(dark,(w,h),interpolation=cv2.INTER_AREA)
        f=np.maximum(d,m*dark); f=drop_(f>.5,(.16*k/2)**2,(.10*k/2)**2)*np.clip((wblur(f,1.2)-.5)*2.4+.5,0,1); return (f*(1-V.r.out())).astype(np.float32)
def l4_velv():
    """C-56 (Fig. 96): the cut velvet of the tall chairs, 21 by 27 in, one great design to a chair back, alike left and right. Every shape is drawn by hand over the chair back in the foreground of Fig. 96, laid flat and averaged with its mirror image (keep/making/cloth/17_c56_compare.jpg): palmette, two pairs of acanthus scrolls, roses at the sides, in the middle a bouquet on open pale ground. Between the drawn shapes the print decides what is pile and what is open ground (tex/w7_src_l4.png, keep/making/cloth/trace/). Not seen in the print: the finest ribs, and the strip at the edges that the frame hides"""
    W,H,w,h=21.,27.,1024,1316; D=Grown(Vel(W,H,w,h,10.5)); g=.095; lf=lambda x0,y0,x1,y1,w_,b=0.,lb=5,si=3:leafy(D,g,x0,y0,x1,y1,w_,b,lb,si,.07); fr=lambda P_,wd,*a,**k:frond(D,g,P_,tuple(1.22*q for q in wd),*a,**k)
    # what fills the sides, from the back to the front
    for q in((10.4,11.9,9.0,10.2,1.35,.1),(10.5,13.6,9.0,12.2,1.3,-.1),(9.0,13.9,8.2,11.2,1.05,.1),(8.0,13.9,7.2,12.4,.9,.1),(10.5,15.6,9.6,13.9,.95,.08),(9.4,15.9,9.0,14.0,.7,0.),(8.6,11.0,7.2,10.3,.8,-.1),(10.5,10.6,9.2,9.9,.8,.1)): lf(*q)
    for q in((9.9,24.1,9.95,21.9,1.5,.02),(8.9,24.0,7.3,23.4,1.15,.1),(7.6,24.7,6.2,25.0,.85,-.1),(6.9,23.3,4.9,23.8,.8,.12),(9.2,25.0,10.5,26.4,1.2,.1),(8.4,25.3,9.4,27.2,1.3,-.1),(7.6,25.5,7.3,27.6,1.25,.1),(10.5,24.6,9.0,24.9,.8,.05),(6.6,26.0,5.9,27.3,.95,.1),(10.4,.2,9.7,1.9,.8,.1),(10.4,2.3,9.9,3.4,.8,-.1),(6.9,-.5,5.9,.7,.9,.1),(8.3,-.1,7.0,-.3,.8,.1)): lf(*q)
    # the long leaves of the frame, rising from below
    fr([(7.0,22.9),(8.6,21.9),(9.8,20.3),(10.5,18.6)],(.5,.9,1.0,.7,.1),5,side=-1); fr([(6.8,23.0),(8.6,22.8),(9.9,21.6),(10.6,20.4)],(.4,.8,.9,.6,.1),4,side=1)
    fr([(7.6,22.3),(8.9,20.4),(9.4,18.3),(10.0,16.3)],(.6,1.2,1.5,1.3,.1),5,side=-1)
    fr([(5.2,22.6),(7.0,21.9),(7.9,20.0),(8.1,17.6),(7.9,15.4),(8.4,13.6)],(.3,1.1,1.5,1.5,1.2,.9,.1),8,side=1); fr([(5.0,22.4),(6.3,21.2),(6.8,19.2),(7.0,17.2),(6.7,15.4),(6.1,13.6)],(.2,.8,1.05,1.05,.95,.75,.1),7,side=-1)
    # straps that hang from the small volute
    fr([(4.7,9.7),(5.4,10.6),(5.4,12.2),(5.2,13.8)],(.7,.95,.9,.7,.1),3,.18,1); fr([(5.6,9.6),(6.4,10.9),(6.6,12.6),(6.5,14.3)],(.7,1.05,1.05,.8,.1),3,.18,-1)
    fr([(10.5,9.35),(8.7,9.75),(6.9,9.55),(5.4,9.35),(4.1,9.45),(3.4,9.9)],(.75,.8,.75,.7,.55,.2),6,.25,1); D.cut(ell(4.25,10.65,.60,.62),g); D.line(spl([(4.55,10.25),(4.1,10.3),(3.95,10.7),(4.25,10.95),(4.45,10.7)],6),.08)
    # rose and leaf at the side
    fr([(10.6,6.1),(9.6,5.2),(8.4,4.3),(7.7,5.4)],(1.0,1.6,1.3,.8,.1),5,side=-1,both=True); fr([(10.6,4.6),(9.7,3.7),(8.7,3.4)],(.6,1.0,.8,.1),4,side=-1); lf(7.4,8.3,6.0,7.7,.95,-.1); lf(6.6,8.9,5.0,8.5,.8,.1); bloom_(D,g,8.80,7.75,1.80,8,.2)
    # upper corner: the volute, its stem comes up from the spiral
    fr([(6.6,3.9),(6.3,2.4),(6.9,1.1),(8.2,.55),(9.3,1.1),(9.55,2.2),(8.9,2.95),(8.35,2.5)],(.9,1.1,1.25,1.4,1.4,1.2,.85,.3),8,side=1)
    # spiral and stem
    fr([(6.9,1.9),(5.9,3.0),(6.4,4.4),(6.6,5.6),(6.0,6.8),(4.9,7.05),(4.15,6.3),(4.5,5.6),(5.2,5.8),(5.1,6.35)],(.5,1.0,1.1,1.05,1.0,.90,.75,.55,.40,.18),9,.26,1)
    fr([(5.7,3.7),(5.0,2.6),(5.1,1.3),(5.9,.5)],(.6,1.0,.95,.6,.1),4,side=-1)
    # the great acanthus scroll
    fr([(3.9,10.9),(2.9,9.9),(2.05,8.3),(1.95,6.6),(2.7,5.3),(4.0,4.8),(4.9,5.2)],(.4,1.2,1.55,1.6,1.45,1.0,.15),9,side=-1); fr([(4.3,9.0),(3.5,8.0),(3.1,6.9),(3.7,6.0)],(.4,.9,.85,.5,.1),4,side=1)
    # palmette and what it stands on
    for a,l,w_ in((1.42,3.7,1.5),(1.06,4.0,1.55),(.70,4.3,1.5),(.35,4.6,1.45)):
        O=petal(.25*math.sin(a),4.35-.25*math.cos(a),-pi/2+a,l,w_,.72); D.cut(O,g); [D.line(rot(np.c_[np.linspace(.9,l*(.86 if o_==0 else .72),12),o_*w_*np.sin(np.linspace(.5,2.6,12))],-pi/2+a,.25*math.sin(a),4.35-.25*math.cos(a)),.065) for o_ in(-.24,0,.24)]
    D.cut(petal(0,4.35,-pi/2,4.75,1.45,.72),g); D.line([(0,3.4),(0,.2)],.08); D.line([(.24,3.2),(.33,1.6),(.2,.7)],.065); D.cut(petal(0,4.75,-pi/2,1.45,1.6,.62),g); [D.line(rot([(.35,0),(1.05,0)],-pi/2+a,0,4.75),.065) for a in(0,.32,.66)]
    D.cut([(-.98,4.85),(.98,4.85),(1.05,5.3),(.86,6.05),(-.86,6.05),(-1.05,5.3)],g); D.line([(0,4.9),(0,6.0)],.08); D.line([(.45,4.95),(.42,5.95)],.065); D.cut(closed([(0,6.25),(.62,6.3),(.55,6.9),(.72,7.6),(.6,8.15),(0,8.25),(-.6,8.15),(-.72,7.6),(-.55,6.9),(-.62,6.3)],4),g); D.line(closed([(0,6.6),(.26,6.95),(0,7.3),(-.26,6.95)],4),.075); D.line([(0,7.45),(0,8.1)],.075); D.line([(.3,7.45),(.36,8.0)],.065)
    # the bouquet: crown
    for q in((.2,13.3,4.75,13.75,1.35,-.36),(.2,13.0,4.2,12.35,1.45,-.24),(.3,13.75,3.5,14.35,1.0,-.16),(.2,12.6,3.0,11.15,1.35,-.16)): lf(*q)
    fr([(.25,12.7),(.55,11.6),(1.25,11.1),(1.75,10.4),(1.35,9.85),(.85,10.2),(1.05,10.6)],(.5,.7,.85,.8,.65,.45,.15),5,.28,-1); lf(1.55,9.9,2.25,9.6,.55); D.cut(closed([(0,8.95),(.55,9.0),(1.0,9.45),(.72,9.95),(.35,10.15),(0,10.2),(-.35,10.15),(-.72,9.95),(-1.0,9.45),(-.55,9.0)],4),g); D.line(closed([(0,9.45),(.42,9.55),(0,9.75),(-.42,9.55)],4),.075); D.cut(petal(0,13.4,-pi/2,3.1,.72,.75),g); D.line([(0,13.0),(0,10.8)],.08)
    [D.cut(ell(x,14.28,.20,.17),.06) for x in(0,.44,.88,1.32)]; D.cut(closed([(0,14.75),(1.15,14.7),(.92,15.5),(.62,16.2),(0,16.3),(-.62,16.2),(-.92,15.5),(-1.15,14.7)],4),g); [D.line(np.array([(x,14.95),(x*.62,16.05)]),.065) for x in(0,.42,.84)]
    # its lower half: leaves, two broad side flowers, the pomegranate
    for q in((1.30,16.1,3.95,15.15,1.40,.12),(1.5,16.8,4.6,16.35,1.35,-.10),(1.6,17.4,4.6,17.75,1.45,-.12),(1.9,18.2,3.6,18.55,.85,.1),(3.75,15.0,4.75,15.75,.75,.1)): lf(*q)
    bloom_(D,g,5.32,17.12,1.18,7,.35)
    D.cut(closed([(0,18.05),(1.2,17.85),(1.95,18.2),(1.75,18.85),(.9,19.1),(0,19.12),(-.9,19.1),(-1.75,18.85),(-1.95,18.2),(-1.2,17.85)],5),g); D.line(spl([(.0,18.72),(.8,18.68),(1.5,18.45)],6),.08); D.cut(closed([(0,16.55),(.85,16.6),(1.42,17.05),(1.35,17.65),(.8,18.1),(0,18.25),(-.8,18.1),(-1.35,17.65),(-1.42,17.05),(-.85,16.6)],5),g); [D.line(spl(q,6),.075) for q in([(.18,17.95),(.34,17.4),(.2,16.85)],[(.55,17.85),(.86,17.4),(.72,16.95)])]; D.cut(petal(0,18.1,-pi/2,1.25,.42,.7),.06)
    # lower scrolls
    fr([(2.0,19.3),(3.2,18.85),(4.4,18.55),(5.3,19.1),(5.35,19.95),(4.7,20.35),(4.35,19.85)],(.4,1.0,1.15,1.1,.9,.65,.2),6,side=1); fr([(5.9,20.7),(5.1,21.3),(4.3,20.9),(3.8,20.0)],(.1,.7,.95,.8,.3),4,side=1)
    fr([(2.3,19.4),(3.1,20.6),(3.2,22.2),(3.3,23.8),(4.1,25.3),(5.3,26.4),(6.25,25.8),(5.95,24.85),(5.1,24.95),(5.2,25.6)],(.6,1.5,1.75,1.75,1.6,1.35,1.05,.8,.55,.2),11,.28,-1)
    fr([(1.75,20.0),(2.05,21.4),(1.95,22.9),(2.3,24.4)],(.5,.95,.95,.75,.1),4,side=1)
    # shield in the middle, small leaves, the spray that hangs down to the next palmette
    D.cut(closed([(0,19.5),(.95,19.6),(1.35,20.05),(1.2,20.9),(.75,21.5),(0,22.05),(-.75,21.5),(-1.2,20.9),(-1.35,20.05),(-.95,19.6)],5),g); D.line(closed([(0,20.0),(.45,20.25),(.38,20.85),(0,21.25),(-.38,20.85),(-.45,20.25)],5),.08); D.line(spl([(.85,20.05),(.8,20.7),(.45,21.35)],6),.075); D.cut(ell(0,20.6,.13,.17),.05)
    fr([(.12,22.4),(.75,22.5),(1.35,23.1),(1.15,23.75),(.7,23.6)],(.4,.75,.75,.55,.15),3,side=-1); fr([(.3,24.2),(1.0,24.5),(1.5,24.1),(1.2,23.75)],(.3,.55,.5,.1),3,side=1)
    for q in((.25,24.7,3.2,26.7,1.25,-.10),(.2,24.8,1.75,27.1,1.1,-.06),(.1,24.7,.62,27.0,.8,0.)): lf(*q)
    f=D.out(1.1,.125,cv2.imread(T+'w7_src_l4.png',0).astype(np.float32)); f=np.where(np.arange(w)[None]<w//2,f,f[:,::-1]); f=np.roll(f,829,0)      # so that the palmette stands at the top of our chairs, as in the photograph
    velv('p2_l4_velv',f,'#c0a469','#541d21',W,H,seed=71,ribs=18); print('pile',round(float(f.mean()),3))
#MARK ge
def ge_tap():
    """C-80 (Fig. 103), the sofa: one great dark bouquet to a repeat, in a small dark pot, a ring of single dark flowers round it, pale leaves outside the ring, all on a middle ground. The bouquets stand side by side 17 in apart; 19 in from one row to the next is what the height of the back allows. Seen: pot, core, ring of flowers, pale leaves. Kinds of flowers and all colours are guesses"""
    W,H=17.,19.; t=Tap(W,H,26,30,5); G='#8b7f57'; t.m[:]=rgb(G); q=np.random.default_rng(6); cx,cy=8.5,7.6; X=lambda a,b:(cx+a,cy+b)
    DG=('#1b2118','#2c3726','#46543a','#6b7852'); DT=('#18211f','#283a35','#3f574e','#67806f'); PA=('#75694a','#b3a67a','#c9bd93','#ddd3ad'); FA=('#7d724e','#978b63','#a0946b','#a99d74'); RD=('#220b0e','#47181b','#682b2b','#8a4b44'); PL=('#1c1019','#382131','#533749','#725465'); BR=('#2c190c','#553319','#76502c','#957347'); BL=('#141b28','#273547','#3d5063','#5f7283')
    # figure in the ground, tone on tone, in the spaces between the bouquets
    for x,y in((0,cy+.2),(0,H-1.9),(cx,H-1.1)):
        for a in np.arange(8)*pi/4+pi/8: t.leaf(x+.35*cos(a),y+.35*sin(a),x+2.0*cos(a),y+2.2*sin(a),.85,FA,.1,3,.3,.03,3)
        t.flower(x,y,.72,FA,6,.2,'#b3a67a',.03)
    for s_ in(1,-1):
        for P in([X(s_*2.6,8.9),X(s_*4.6,8.2),X(s_*6.6,8.7),X(s_*7.6,10.2)],[X(s_*2.4,-6.2),X(s_*4.6,-5.6),X(s_*6.4,-6.6)]): t.line(spl(P),.13,FA[1]); [t.leaf(*spl(P)[i],*(spl(P)[i]+np.array([s_*.7,z*1.05])),.6,FA,.1,3,.3,.03,2) for i in(3,8,13) for z in(1,-1) if i<len(spl(P))]
    # pale leaves that frame it
    for s_ in(1,-1):
        c=[X(s_*1.0,-6.6),X(s_*3.4,-5.4),X(s_*5.3,-3.2),X(s_*6.0,-.4),X(s_*5.8,2.3),X(s_*4.3,4.2),X(s_*3.2,6.0),X(s_*1.5,8.4)]; k=spl(c,8); t.line(k,.20,PA[0]); t.line(k,.10,PA[2]); n=len(k); d=np.gradient(k,axis=0)
        for j,i in enumerate(range(3,n-3,4)):
            a=math.atan2(d[i,1],d[i,0])
            for z in(1,-1): b=a+z*(.72+.08*math.sin(j*2.1)); l=1.62 if z*s_<0 else 1.28; t.leaf(*k[i],k[i,0]+l*cos(b),k[i,1]+l*sin(b),.92,PA,.10*z,4,.28,.045,3)
    # the single flowers of the ring on thin stalks, each with two leaves
    ring=[(4.75,1.9,BR),(4.75,-.45,RD),(3.75,-2.75,PL),(1.95,-4.45,RD),(0,-5.0,BL)]
    for x,y,c in ring:
        for s_ in((1,-1) if x else(1,)):
            a=math.atan2(y,s_*x); t.line(spl([X(s_*x*.45,y*.45),X(s_*x*.75,y*.72+.12),X(s_*x,y)],8),.13,DG[1]); m=X(s_*x*.72,y*.70)
            for z in(1,-1): t.leaf(*m,m[0]+1.35*cos(a+z*1.05),m[1]+1.35*sin(a+z*1.05),.66,DG if z>0 else DT,.1*z,4,.28,.045,3)
    for x,y,c in ring:
        for s_ in((1,-1) if x else(1,)): t.flower(*X(s_*x,y),.86,c,7,.2*s_,'#8f7436',.06)
    # dark leaves of the core, then its flowers
    for i,a in enumerate(np.linspace(0,2*pi,19)[:-1]): l=3.75+.35*math.cos(3*a); t.leaf(*X(.9*cos(a),-.3+1.0*sin(a)),*X(l*cos(a),-.3+l*1.02*sin(a)),1.5,DG if i%2 else DT,.10*(1 if i%2 else -1),5)
    # pot
    pot=[X(*u) for u in((-1.05,2.95),(1.05,2.95),(1.35,3.25),(1.95,4.1),(2.0,5.1),(1.5,6.1),(.7,6.75),(.45,7.05),(.85,7.45),(1.0,7.75),(-1.0,7.75),(-.85,7.45),(-.45,7.05),(-.7,6.75),(-1.5,6.1),(-2.0,5.1),(-1.95,4.1),(-1.35,3.25))]; P=closed(pot,4); o=np.asarray(P)-[cx,cy+5.3]; t.fill(np.asarray(P)+o*.045,'#b3a67a'); t.fill(P,'#241a14'); t.fill(np.asarray(P)-o*.10,'#3d2c20')
    for x in(-1.2,-.6,0,.6,1.2): t.line(spl([X(x*.80,3.7),X(x*1.12,4.9),X(x*.75,6.2)],8),.07,'#6d5338')
    t.line([X(-1.75,3.75),X(1.75,3.75)],.12,'#8f7436'); t.line([X(-1.5,6.0),X(1.5,6.0)],.10,'#8f7436')
    for s_ in(1,-1): t.line(spl([X(s_*1.8,3.9),X(s_*2.75,3.9),X(s_*2.8,4.9),X(s_*1.95,5.3)],8),.16,'#241a14')
    for x,y,k,c in((-2.05,-1.9,1.02,PL),(2.05,-1.9,1.02,BL),(0,-2.95,1.08,RD),(-2.55,.35,1.0,RD),(2.55,.35,1.0,RD),(-1.85,2.15,1.05,BL),(1.85,2.15,1.05,PL),(0,2.35,1.12,BR),(0,-.35,1.50,RD)): t.rose(*X(x,y),k,c,.3*x+y)
    for x,y,c in((-1.1,.95,BR),(1.1,.95,BR),(-1.05,-1.35,BL),(1.05,-1.35,PL)): t.flower(*X(x,y),.56,c,5,.3,'#8f7436')
    A=t.stitches(); L=A.mean(2); print('dark',round(float((L<.33).mean()),3),'pale',round(float((L>.58).mean()),3)); weave_tap('p2_ge_tap',A,W,H,900,1006,891,nrm=False)
#MARK ra_tap
def ra_tap():
    """the chairs of the restaurant: small sprays on a light ground, half drop, 6.8 by 7.2 in. Drawn over the mean of the eight sprays on the chair back in the foreground of H1840 (keep/making/cloth/18_restaurant_chair_compare.jpg): a pale rose with a dark heart, two dark leaves at its shoulder, a twig with small flowers to the left, a second rose under it, a fan of narrow leaves to the right, one petal fallen below and one above. The colours are guesses, light and dark are not"""
    W,H=.564*12,.597*12; t=Tap(W,H,32,34,6); t.m[:]=rgb('#d9cfab')
    G1=('#4b5a3d','#67794f','#7f9063','#9aa878'); G2=('#6d7c57','#8a986b','#a0ab7f','#b2ba92'); G3=('#98a07b','#aab18a','#b8bd98','#c4c7a6'); PK=('#8c5254','#b27274','#c89290','#dab2aa'); DR='#6e2f35'; OUT='#c39a8b'
    def rose(x,y,r_,a0,n,heart):
        q=np.random.default_rng(int(r_*97)); 
        for k,m_,cf,ce in((1.,n,'#ead4c2','#c9a090'),(.76,n-1,'#e6c8b6','#bd8b80'),(.52,4,'#dcb0a2','#a9706b')):
            for i in range(m_):
                b=a0+i*2*pi/m_+k*3.; d=r_*k*.50; cx,cy=x+d*cos(b),y+d*sin(b); th=np.linspace(0,2*pi,33)[:-1]; E=lambda f,sh=0.:np.c_[cx+cos(b)*r_*k*(.52*f*np.cos(th)-sh)-sin(b)*r_*k*.60*f*np.sin(th),cy+sin(b)*r_*k*(.52*f*np.cos(th)-sh)+cos(b)*r_*k*.60*f*np.sin(th)]
                t.fill(E(1.+.050/(r_*k)),ce); t.fill(E(1.),cf); t.fill(E(.72,.16),'#e0bfae' if k>.6 else '#cf9a90')
        if heart: t.fill(closed([(x-.27,y+.02),(x-.12,y-.22),(x+.10,y-.25),(x+.27,y-.05),(x+.20,y+.16),(x-.02,y+.24),(x-.20,y+.18)],4),DR); t.line(curl(x+.01,y,.15,1.2,.4),.035,'#a5605f')
    def spray(cx,cy):
        X=lambda a,b:(cx+a,cy+b); lf=lambda a,b,c,d,w,col,be=0.,lb=3:t.leaf(*X(a,b),*X(c,d),w,col,be,lb,.30,.03,3 if w>.3 else 0); st=lambda P,w=.05,c='#6f8152':t.line(spl([X(*p_) for p_ in P],6),w,c)
        # stalks
        st([(-.6,.75),(-1.3,.72),(-1.9,.86),(-2.45,1.0),(-2.95,.82)]); st([(-1.25,.72),(-1.55,.45),(-1.62,.12)],.045); st([(-1.75,.80),(-2.2,.55),(-2.42,.28)],.045); st([(-2.3,.96),(-2.55,1.2),(-2.72,1.42)],.045); st([(-1.95,.88),(-2.05,1.15)],.045); st([(.35,.75),(.95,.92),(1.5,.95),(2.2,.88)]); st([(1.0,.92),(1.45,.72),(2.15,.52)],.04); st([(1.3,.98),(1.75,1.16),(2.2,1.15)],.04); st([(1.2,1.0),(1.55,1.35),(1.85,1.72)],.04); st([(.05,1.35),(.45,1.55),(.95,1.72)],.045)
        # narrow leaves: a fan at the left shoulder, a tuft to the right, a fan below
        for q in((-.92,.24,-1.48,-.12,.17,G1,.10),(-.90,.20,-1.34,-.40,.15,G2,.08),(-.86,.16,-1.08,-.48,.15,G2,-.06),(-.95,.28,-1.55,.12,.14,G2,.10)): lf(*q,0)
        for q in((1.42,.74,2.24,.46,.15,G2,-.06),(1.50,.98,2.46,.86,.15,G2,.05),(1.62,1.12,2.28,1.16,.13,G2,.05),(1.48,1.28,1.92,1.74,.15,G2,-.08),(1.25,.88,1.62,.36,.14,G3,.08),(1.75,.82,2.05,.22,.12,G3,-.1),(1.60,1.35,2.10,1.52,.12,G3,.05)): lf(*q,0)
        for q in((.55,.62,.98,.52,.20,G2,.1),(1.05,.82,1.36,1.28,.26,G2,-.12)): lf(*q)
        for q in((.22,1.45,.46,1.92,.24,G1,.08),(.35,1.50,.80,2.12,.19,G2,-.08),(.50,1.50,1.18,1.86,.34,G1,.10),(.62,1.46,1.44,1.70,.22,G2,-.08),(.10,1.60,.10,2.10,.16,G3,.05)): lf(*q)
        # leaves and small flowers of the twig
        for q in((-1.60,.55,-1.66,-.02,.30,G2,.1),(-1.40,.58,-1.22,.10,.24,G1,-.1),(-1.30,.74,-1.72,.98,.24,G2,.1),(-2.05,1.0,-2.02,1.42,.24,G1,.1),(-2.2,.62,-2.05,.22,.20,G2,.1),(-2.65,.98,-3.08,.60,.17,G2,-.1),(-2.38,1.02,-2.40,1.40,.16,G3,.1),(-.62,-.45,-.52,-.98,.30,G2,.1),(-.70,-.50,-.95,-.95,.22,G3,-.1)): lf(*q)
        for a,b,r_ in((-2.42,.48,.25),(-1.52,.42,.20),(-2.20,.90,.17),(-2.74,1.42,.14)): t.flower(*X(a,b),r_,PK,5,a*3,'#e6d3a8',.02)
        # lower rose, its leaves
        lf(-.42,1.72,-.36,2.05,.24,G1,.1); lf(-.95,2.0,-1.45,2.12,.18,G3,.1); rose(*X(-.80,1.42),.66,.5,6,False)
        for P in([(-1.16,1.16),(-.86,1.22),(-.70,1.50),(-.62,1.74)],[(-1.05,1.40),(-.92,1.52),(-.90,1.80)],[(-.72,1.05),(-.52,1.22),(-.42,1.50)]): st(P,.055,'#a8686a')
        t.fill(ell(*X(-.97,1.62),.13,.17,.4),DR)
        # great rose, dark leaves at its shoulder and under it
        rose(*X(-.12,.10),.92,.25,7,False)
        for P in([(-.78,.42),(-.52,.56),(-.36,.60)],[(.02,.86),(.38,.66),(.52,.42)],[(-.50,-.30),(-.36,-.42),(-.18,-.44)]): st(P,.05,'#b37a72')
        lf(.12,-.10,.42,-.92,.44,G1,.12,4); lf(.10,-.38,-.10,-.74,.24,G2,.1); lf(.50,.44,.90,-.62,.62,G1,-.16,5); lf(.62,.36,1.04,-.02,.28,G1,.1); t.fill(closed([X(-.27,.02),X(-.14,-.21),X(.08,-.27),X(.29,-.08),X(.24,.15),X(.0,.25),X(-.20,.18)],4),DR); t.line(curl(*X(.01,0),.15,1.2,.4),.04,'#a5605f')
        lf(-.46,1.60,.28,1.28,.50,G1,.10,4); lf(-.10,1.20,.02,1.02,.18,G2)
        # one fallen petal above, one below
        t.fill(petal(*X(-1.66,-1.08),-.16,.86,.26,.5),PK[2]); t.fill(petal(*X(-1.55,-1.09),-.16,.62,.13,.5),PK[3]); t.fill(petal(*X(-1.24,2.16),.72,.86,.27,.4),PK[0]); t.fill(petal(*X(-1.14,2.24),.72,.60,.14,.4),PK[1]); lf(-1.45,3.02,-1.02,3.12,.15,G3); lf(-.62,2.80,-.36,2.98,.12,G3)
    spray(W*.5,H*.5); spray(0.,0.)      # half drop
    A=t.stitches(); print('figure',round(float((np.abs(A-rgb('#d9cfab')).max(2)>.05).mean()),3)); weave_tap('ra_tap',A,W,H,640,680,911,rib=.12,rel=.8,slub=.03,mot=.010)
#MARK rrug
def rrug():
    """the rug by the stairs of the reception room, 6.2 by 9.2 ft, knotted. Bands and tones after White Star's colour picture of the room, laid flat (keep/making/cloth/11_reception_rug_compare.jpg): from the edge inwards a narrow guard with pale flowers on blue black, a broad maroon band, a double rose line, a plum band with small dots, a paler band of long dark lozenges between cream lines, a blue black frame, and a rosy brown middle with dark figures all over. What the figures are cannot be read; ours are the leaves and rosettes of a Herati rug"""
    F=12.; TX,TY,k=455,676,3; W,H=6.2*F,9.2*F; t=Tap(W,H,TX/W,TY/H,6); t.m[:]=rgb('#784a40'); q=np.random.default_rng(5)
    MA,PL,RO,CR,BB,DM='#4a1f20','#402a35','#b98579','#d2bba4','#262834','#33161a'; PB,DR,FB='#aab6b3','#5a2526','#2b2732'
    # the middle
    ox,oy=W/2,H/2; a_,b_=.62*F,.80*F
    for j in range(-9,10):
        for i in range(-7,8):
            for h_ in(0,.5):
                x,y=ox+(i+h_)*a_,oy+(j+h_)*b_
                if not(1.4*F<x<W-1.4*F and 1.3*F<y<H-1.3*F): continue
                if h_==0:
                    for sx_ in(1,-1):
                        for sy_ in(1,-1):
                            P=spl([(x+sx_*.045*F,y+sy_*.335*F),(x+sx_*.175*F,y+sy_*.255*F),(x+sx_*.235*F,y+sy_*.10*F)],7); t.fill(sw(P,(.10*F,.155*F,.14*F,.03*F)),FB); t.line(P[3:-3],.030*F,'#8d6a63')                      # the curved leaves
                            t.line(np.array([(x+sx_*.17*F,y),(x,y+sy_*.22*F)]),.022*F,MA)
                    for n_,(u,v) in enumerate(((0,.235),(0,-.235),(.20,0),(-.20,0))): t.flower(x+u*F,y+v*F,.062*F,(FB,DR,RO,CR),5,n_,CR,.02)
                    t.flower(x,y,.105*F,(FB,'#9c5f56',RO,CR),8,.2,BB,.03)
                else:
                    t.flower(x,y,.135*F,(BB,FB,'#6d3a3a',RO),8,.2,RO,.03)
                    for b in np.arange(4)*pi/2+pi/4: t.leaf(x+.13*F*cos(b),y+.13*F*sin(b),x+.27*F*cos(b),y+.27*F*sin(b),.09*F,(FB,'#3b3440','#54404a','#8d6a63'),0,0,.3,.012*F,0)
    # bands: four pieces each, mitred at the corners
    def band(d0,d1,c):
        a,b=d0*F,d1*F; O=[(a,a),(W-a,a),(W-a,H-a),(a,H-a)]; I=[(b,b),(W-b,b),(W-b,H-b),(b,H-b)]; [t.fill([O[i],O[(i+1)%4],I[(i+1)%4],I[i]],c) for i in range(4)]; t.line(np.array(O),.03,c,True)
    for d0,d1,c in((0,.032,CR),(.032,.235,BB),(.235,.262,CR),(.262,.640,MA),(.640,.800,RO),(.703,.737,DR),(.800,.980,PL),(.980,1.008,CR),(1.008,1.342,'#a87468'),(1.342,1.370,CR),(1.370,1.440,DM),(1.440,1.690,'#30303b'),(1.690,1.712,'#9a6a5e')): band(d0,d1,c)
    def walk(v,step,fn):
        a=v*F; C=[(a,a),(W-a,a),(W-a,H-a),(a,H-a)]
        for s_ in range(4):
            (x0,y0),(x1,y1)=C[s_],C[(s_+1)%4]; L=math.hypot(x1-x0,y1-y0); n=2*int(round(L/(step*F)/2)); an=math.atan2(y1-y0,x1-x0)
            for i in range(n): fn(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n,an,i)
    loc=lambda x,y,a:(lambda P:rot(np.asarray(P,float)*F,a,x,y))
    walk(.134,.155,lambda x,y,a,i:[t.fill(petal(x,y,a+b,.072*F,.062*F,.6),PB if i%2==0 else '#c3a99b') for b in np.arange(4)*pi/2+pi/4] and t.dot(x,y,.018*F,DR))
    def vine(x,y,a,i):
        L=loc(x,y,a); z=1 if i%2 else -1; t.line(spl(L([(0,z*.055),(.08,z*.03),(.17,-z*.035),(.255,-z*.055)]),6),.022*F,'#7a4840'); t.flower(*L([(0,z*.055)])[0],.092*F,(DM,'#7a3f3a','#94605a',RO) if i%4<2 else (DM,'#503c49','#745d69',RO),6,a,RO if i%4<2 else DR,.02)
        for u,v,b in((.085,.10,.7),(.13,-.10,-.7),(.18,.075,.4)): X=L([(u,z*v)])[0]; t.leaf(X[0],X[1],X[0]+.12*F*cos(a+z*b),X[1]+.12*F*sin(a+z*b),.055*F,(DM,'#623431','#75463f','#8a5d52'),0,0,.3,.01*F,0)
    walk(.451,.255,vine); walk(.890,.105,lambda x,y,a,i:t.fill(loc(x,y,a)([(.026,0),(0,.026),(-.026,0),(0,-.026)]),'#a58c93' if i%2 else '#7f6670'))
    def loz(x,y,a,i):
        L=loc(x,y,a)
        if i%2:
            t.fill(L([(-.235,0),(-.165,.115),(.165,.115),(.235,0),(.165,-.115),(-.165,-.115)]),CR); t.fill(L([(-.205,0),(-.152,.094),(.152,.094),(.205,0),(.152,-.094),(-.152,-.094)]),DR if i%4==1 else BB); t.flower(x,y,.070*F,(DM,'#a8665c',RO,CR),6,a,CR,.015)
            for z in(1,-1): t.fill(L([(z*.165,0),(z*.115,.040),(z*.082,0),(z*.115,-.040)]),RO)
        else:
            t.fill(L([(.078,0),(0,.135),(-.078,0),(0,-.135)]),CR); t.fill(L([(.052,0),(0,.095),(-.052,0),(0,-.095)]),BB if i%4 else DR); t.fill(L([(.020,0),(0,.034),(-.020,0),(0,-.034)]),CR)
        for z in(1,-1): t.fill(L([(.262,z*.160),(.318,z*.160),(.290,z*.095)]),CR)
    walk(1.175,.300,loz)
    walk(1.565,.125,lambda x,y,a,i:[t.fill(loc(x,y,a)([(u-.020,z*.055+.0),(u,z*.055+.022),(u+.020,z*.055),(u,z*.055-.022)]),c) for u,z,c in((0,1 if i%2 else -1,'#8e9aa0'),(.0,-1 if i%2 else 1,'#6b4744'))])
    # knots: one colour each, wool dyed in small lots, so the tone wanders from row to row
    A=t.stitches()[:TY,:TX]**2.2; ab=np.interp(np.arange(TY),np.linspace(0,TY,22),q.normal(1,.05,22))[:,None]*(1+q.normal(0,.022,(TY,1))); A=A*(ab*(1+q.normal(0,.045,(TY,TX))))[...,None]
    bi,bj,d=tuftmap(TX,TY,k,43,.18); C=A[bj,bi]*(.80+.29*d)[...,None]; tz=q.normal(0,.16,(TY,TX)).astype(np.float32); Hh=d*(1+tz[bj,bi]); C=np.pad(C,((0,0),(0,1),(0,0)),mode='edge'); Hh=np.pad(Hh,((0,0),(0,1)),mode='edge'); C=np.clip(C*.86,0,1); put('tf_rrug.jpg',C**(1/2.2)); putn('tf_rrug_n.png',wblur(Hh,.7)*1.8,.8); print('rrug linear mean',np.round(C.mean((0,1)),3).tolist())
#MARK locarp
def locarp():
    """lounge: a close carpet of curling scrolls, green upon green. 2.5 ft along the strip by two strips of 27 in, half drop. Traced: 23 copies of the repeat on the floor of H1546 (Olympic's lounge, Robert Welch), laid flat, cleaned and laid over one another, each bent a little until it agreed with the rest (tex/w7_src_locarp.png); the copy half a repeat further on agrees .91. Drawing, repeat and seams are the photograph's; the greens are ours, by the journal's words"""
    TX,TY,k=320,569,4; q=np.random.default_rng(31); t=cv2.imread(T+'w7_src_locarp.png',0).astype(np.float32)/255; h0,w0=t.shape; P=12; a=cv2.resize(np.pad(t,((P*h0//TY+1,)*2,(P*w0//TX+1,)*2),mode='wrap'),None,fx=TX*4/w0,fy=TY*4/h0,interpolation=cv2.INTER_CUBIC); y0,x0=(a.shape[0]-TY*4)//2,(a.shape[1]-TX*4)//2; a=a[y0:y0+TY*4,x0:x0+TX*4].reshape(TY,4,TX,4).mean((1,3))
    stem=sm_(.50,.62,a); rim=np.clip(wblur(stem,1.6)-stem,0,1)      # the ground is darkest beside a stem
    lv=np.digitize(a,(.19,.44,.60,.76,.90)); col=np.stack([rgb(c)**2.2 for c in('#74876a','#7d9072','#889a7a','#97a684','#a5b08c','#afb693')]); C0=col[lv]*(1-.16*rim*(lv<2))[...,None]*(1+q.normal(0,.045,(TY,TX,1)).astype(np.float32)); print('tones',[round(float((lv==i).mean()),2) for i in range(6)])
    y=(np.arange(TY*k)+.5)/(TY*k); d_=np.minimum.reduce([np.abs((y-s+.5)%1-.5) for s in(.3096,.8096)])*4.445*12; se=np.exp(-(d_/.16)**2)[:,None]                # inches from the seams between the strips
    bi,bj,d=tuftmap(TX,TY,k,32); C=C0[bj,bi]*(.80+.29*d)[...,None]*(1-.15*se)[...,None]; C*=(np.float32((.259,.316,.200))/C.mean((0,1))); put('tf_locarp.jpg',np.clip(C,0,1)**(1/2.2)); tz=q.normal(0,.16,(TY,TX)).astype(np.float32); H=(d*(1+tz[bj,bi])+.06*lv[bj,bi])*(1-.7*se); putn('tf_locarp_n.png',wblur(H,.7)*2.,.8)
    b=wblur(cv2.cvtColor(np.clip(C,0,1).astype(np.float32),cv2.COLOR_RGB2GRAY)**(1/2.2),TX*k/30/8); print('contrast',round(float(b.std()/b.mean()),3))
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n]()
