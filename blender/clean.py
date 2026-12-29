"""Takes the grain out of baked light with Open Image Denoise, the library inside Blender. clean(c, patches) works on a whole light picture made of separate patches; every patch gets a mirrored margin, so light does not leak from one wall to the next.
Python with OpenCV and numpy; BLENDER_LIB can name another folder with the library."""
import ctypes as C,numpy as np,cv2,os
LIB=os.environ.get('BLENDER_LIB','/Applications/Blender.app/Contents/Resources/lib')+'/libOpenImageDenoise.dylib'; _d=None
CPU=False
def _dev():
    global _d,L
    if _d: return _d
    L=C.CDLL(LIB); V=C.c_void_p; S=C.c_size_t
    for n,r,a in(('oidnNewDevice',V,[C.c_int]),('oidnCommitDevice',None,[V]),('oidnGetDeviceError',C.c_int,[V,C.POINTER(C.c_char_p)]),('oidnNewFilter',V,[V,C.c_char_p]),('oidnNewBuffer',V,[V,S]),('oidnReleaseBuffer',None,[V]),('oidnWriteBuffer',None,[V,S,S,V]),('oidnReadBuffer',None,[V,S,S,V]),('oidnSetFilterImage',None,[V,C.c_char_p,V,C.c_int,S,S,S,S,S]),('oidnSetFilterBool',None,[V,C.c_char_p,C.c_bool]),('oidnSetFilterInt',None,[V,C.c_char_p,C.c_int]),('oidnSetFilterFloat',None,[V,C.c_char_p,C.c_float]),('oidnCommitFilter',None,[V]),('oidnExecuteFilter',None,[V]),('oidnReleaseFilter',None,[V])): f=getattr(L,n); f.restype=r; f.argtypes=a
    for kind in((1,) if CPU else (5,1)):   # the graphics chip (a few seconds), else the processor (about a minute)
        _d=L.oidnNewDevice(kind)
        if _d: L.oidnCommitDevice(_d)
        if _d and not _err(): break
    return _d
def _err():
    m=C.c_char_p(); e=L.oidnGetDeviceError(_d,C.byref(m)); return e and (m.value or b'').decode()
def denoise_once(im,flat=True):
    """im: height x width x 3, linear light. flat: tell the filter that the surface itself is one plain colour and level, so every speck is grain and only shadows stay"""
    d=_dev(); a=np.ascontiguousarray(im,'f4'); o=np.empty_like(a); h,w=a.shape[:2]; A,O=L.oidnNewBuffer(d,a.nbytes),L.oidnNewBuffer(d,a.nbytes); L.oidnWriteBuffer(A,0,a.nbytes,a.ctypes.data_as(C.c_void_p)); e=None; X=[]
    for kind in(b'RTLightmap',b'RT'):
        f=L.oidnNewFilter(d,kind)
        if not f: _err(); continue
        for n,q in((b'color',A),(b'output',O)): L.oidnSetFilterImage(f,n,q,3,w,h,0,0,0)
        if kind==b'RT':
            L.oidnSetFilterBool(f,b'hdr',True)
            if flat:
                for n,v in((b'albedo',(.8,.8,.8)),(b'normal',(0,0,1.))): q=np.empty_like(a); q[:]=v; Q=L.oidnNewBuffer(d,a.nbytes); L.oidnWriteBuffer(Q,0,a.nbytes,q.ctypes.data_as(C.c_void_p)); L.oidnSetFilterImage(f,n,Q,3,w,h,0,0,0); X.append(Q)
                L.oidnSetFilterBool(f,b'cleanAux',True)
        L.oidnCommitFilter(f); L.oidnExecuteFilter(f); e=_err(); L.oidnReleaseFilter(f)
        if not e: L.oidnReadBuffer(O,0,a.nbytes,o.ctypes.data_as(C.c_void_p)); [L.oidnReleaseBuffer(q) for q in(A,O,*X)]; denoise.kind=kind.decode(); return o
    [L.oidnReleaseBuffer(q) for q in(A,O,*X)]; raise RuntimeError(e or 'no filter')
def denoise(im,step=1024,edge=80,**k):
    """in bands, so it needs little memory at a time; when two sections are being lit there may be none for a moment: wait for it"""
    import time
    def one(q):
        global CPU,_d
        for n in range(30):
            try: return denoise_once(q,**k)
            except RuntimeError as e:
                if n==29: raise
                if n==2: CPU=True; _d=None; print('the graphics chip has no room, the processor does it',flush=True)
                else: print('denoiser waits for memory:',e,flush=True); time.sleep(8)
    h=im.shape[0]
    if h<=step+2*edge: return one(im)
    o=np.empty_like(im)
    for y in range(0,h,step): a,b,e=max(0,y-edge),min(h,y+step+edge),min(h,y+step); o[y:e]=one(im[a:b])[y-a:e-a]
    return o

def even(T,amount=.11,s=4.,n=2):
    """soft mottling a few per cent strong is grain that was left over; shadows are stronger than that and keep their edges"""
    l=np.log(np.maximum(T.mean(2),1e-4)); m=l
    for _ in range(n): m=cv2.bilateralFilter(m,0,amount,s)
    return T*np.exp(m-l)[...,None]
def tint(T,s=8.):
    """the colour of light changes slowly along a wall: it is taken from a wide neighbourhood, so no patch looks stained; brightness and shadows stay as they are"""
    B=cv2.GaussianBlur(T,(0,0),s); return np.maximum(T,0).mean(2,keepdims=True)*B/np.maximum(B.mean(2,keepdims=True),1e-5)
def fill(q,w):
    """q: a patch of light, w: how far each point can be trusted, 0 to 1. A point hidden behind something raised takes the light of the nearest place that can be seen, so a shadow under a berth stays a shadow and no brightness from beyond a cornice comes in"""
    if w.min()>=1: return q
    ok=(w>.5).astype('u1'); n,lab,st,_=cv2.connectedComponentsWithStats(ok,connectivity=8); big=st[:,4]>=10; big[0]=False
    if big.any() and not big[1:].all(): ok=big[lab].astype('u1'); w=np.where((w>.5)&(ok==0),0,w).astype('f4')   # lone specks in the dark behind a mattress are not a wall one can see
    if not ok.any(): ok=(w>0).astype('u1')
    if not ok.any(): return q
    v=ok*np.maximum(w,1e-3); B=np.zeros_like(q); done=np.zeros(q.shape[:2],bool); Q=q*v[...,None]
    for s,t in((1.6,.3),(3.5,.12),(9.,0.)):
        k=min(2*int(3*s)+1,2*max(q.shape[:2])-1)|1; W_=cv2.GaussianBlur(v,(k,k),s,borderType=cv2.BORDER_REFLECT); V=cv2.GaussianBlur(Q,(k,k),s,borderType=cv2.BORDER_REFLECT).reshape(q.shape); m=~done&(W_>t); B[m]=V[m]/np.maximum(W_[m],1e-7)[:,None]; done|=m
        if done[ok>0].all(): break
    _,L_=cv2.distanceTransformWithLabels(1-ok,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); y,x=np.nonzero(ok); at=np.zeros(L_.max()+1,np.int64); at[L_[y,x]]=y*q.shape[1]+x; f=B.reshape(-1,3)[at[L_]]; f=cv2.GaussianBlur(f,(0,0),1.5,borderType=cv2.BORDER_REFLECT).reshape(q.shape)
    return (q*w[...,None]+f*(1-w[...,None])).astype('f4')
def spots(q,area=170,narrow=4):
    """small dark specks on a wall are the feet of rails, mirror ears and mouldings that touch it, not shadows: they take the light around them. Long soft shadows, under a bed rail or behind a wardrobe, stay"""
    if min(q.shape[:2])<9: return q
    l=q.mean(2); k=np.ones((9,9),'u1'); b=cv2.copyMakeBorder(l,9,9,9,9,cv2.BORDER_REFLECT_101 if min(l.shape)>9 else cv2.BORDER_REFLECT); c=cv2.morphologyEx(b,cv2.MORPH_CLOSE,k)[9:-9,9:-9]; d=((l<.86*c)&(c>1e-4)).astype('u1')
    if not d.any(): return q
    n,lab,st,_=cv2.connectedComponentsWithStats(d,connectivity=8); small=(st[:,4]<=area)|(np.minimum(st[:,2],st[:,3])<=narrow); small[0]=False; w=1-cv2.dilate(small[lab].astype('u1'),np.ones((3,3),'u1')).astype('f4')
    if w.min()==1 or w.sum()<=4: return q
    f=fill(q.astype('f4'),w); return np.where((f.mean(2)>l)[...,None],f,q)   # taking a speck away can only make a place brighter: dimness from beyond a cornice must not come in
def clean(c,patches,pad=16,W=4096):
    """patches: slices (rows, columns) of c, already filled where nothing was lit"""
    B=[c[s] for s in patches]; o=sorted(range(len(B)),key=lambda i:-B[i].shape[0]); x=y=hh=0; P={}
    for i in o:
        h,w=B[i].shape[0]+2*pad,B[i].shape[1]+2*pad
        if x+w>W and x: x=0; y+=hh; hh=0
        P[i]=(x,y); x+=w; hh=max(hh,h); W=max(W,w)
    T=np.zeros((y+hh,W,3),'f4')
    for i,(x,y) in P.items(): b=B[i]; m=cv2.copyMakeBorder(b,pad,pad,pad,pad,cv2.BORDER_REFLECT if min(b.shape[:2])<=pad else cv2.BORDER_REFLECT_101) if min(b.shape[:2])>pad else np.pad(b,((pad,pad),(pad,pad),(0,0)),'symmetric'); T[y:y+m.shape[0],x:x+m.shape[1]]=m
    T=tint(even(denoise(T))); r=c.copy()
    for i,(x,y) in P.items(): h,w=B[i].shape[:2]; r[patches[i]]=T[y+pad:y+pad+h,x+pad:x+pad+w]
    return r
