"""The carved cartouche over the middle lift: tex/gs_cart.jpg, gs_cart_n.png, gs_cart.npy (its height, row 0 = top).
Form after The Shipbuilder 1911, Fig. 74 (Olympic, D Deck): a knot of scrolls round a small shield, 1.7 ft wide and 1.2 ft high, that laps over the round pediment. The picture is a drawing: which scroll runs where is ours."""
import ast,math,sys,os,numpy as np,cv2
T=open('tex_smoking.py').read(); N={}; exec('import numpy as np,cv2,json,os,sys,math',N)
for n in ast.parse(T).body:   # the carving tool of the smoking room
    if isinstance(n,(ast.FunctionDef,ast.ClassDef)) or isinstance(n,ast.Assign) and isinstance(n.value,ast.Lambda): exec(ast.get_source_segment(T,n),N)
C=N['Carve'](416,300); X,Y=208,150
g=lambda sx,sy,P:[(X+sx*a,Y+sy*b) for a,b in P]
C.ball(X,Y,112,84,.34); C.ball(X,Y-62,60,58,.32); C.ball(X,Y+58,48,56,.32)
for sx in(1,-1):
    C.ball(X+sx*104,Y+2,62,46,.32)
    C.st(g(sx,-1,[(6,58),(40,98),(86,106),(118,78),(108,44),(78,44),(74,66),(92,72)]),(13,25,13),.95)      # the upper scrolls
    C.st(g(sx,1,[(4,64),(36,98),(78,104),(108,80),(102,50),(76,48),(70,68),(86,76)]),(13,24,13),.92)       # the lower ones
    C.st(g(sx,1,[(52,-34),(98,-44),(150,-34),(184,-2),(172,30),(144,32),(134,10),(150,2)]),(14,25,13),1.)     # long arms to the sides, curled under
    C.st(g(sx,1,[(54,36),(96,40),(126,56),(150,74),(172,62),(166,44)]),(11,19,11),.86)
    C.st(g(sx,1,[(56,-50),(92,-30),(112,0),(92,30),(56,48)]),(11,19,11),.98)                               # a strap that ties them
    C.leaf(g(sx,-1,[(100,52),(136,72),(166,70)]),26,.8,4); C.leaf(g(sx,1,[(22,96),(34,122),(58,136)]),24,.8,4); C.leaf(g(sx,-1,[(20,98),(34,126),(62,138)]),26,.85,4)
for sx in(1,-1):   # leaves that fill the openings between the scrolls
    for P,w in(([(58,-6),(86,-4),(108,2)],24),([(60,14),(84,20),(104,16)],20),([(140,-8),(156,2),(160,16)],16),([(66,-62),(84,-70),(98,-62)],18),([(60,70),(78,76),(90,68)],16)): C.leaf(g(sx,1,P),w,.8,3)
for i in range(7): t=(i-3)*.36; C.leaf([(X+6*math.sin(t),Y-74),(X+34*math.sin(t),Y-74-30*math.cos(t)),(X+66*math.sin(t),Y-74-64*math.cos(t))],22,1.,2,.3)      # a shell above
for i in range(3): t=(i-1)*.5; C.leaf([(X+4*math.sin(t),Y+78),(X+24*math.sin(t),Y+78+28*math.cos(t)),(X+40*math.sin(t),Y+78+62*math.cos(t))],24,.95,3)
C.ball(X,Y,40,52,1.12); C.st([(X+53*math.cos(t),Y+66*math.sin(t)) for t in np.linspace(0,2*np.pi,25)[:-1]],11,1.05,closed=True)
H=cv2.GaussianBlur(C.H,(0,0),1.1); H=H/H.max(); np.save('tex/gs_cart.npy',H.astype('f4'))
h,w=H.shape; N['nrm']('gs_cart_n.png',H,10.,False)
o=cv2.imread('tex/oak.jpg').astype('f4')/255; o=o**2.2; k=max(w/o.shape[1],h/o.shape[0],1e-9); o=cv2.resize(o,None,fx=max(k,.5),fy=max(k,.5))[:h,:w]
hi=H-cv2.GaussianBlur(H,(0,0),7); s=np.clip(.62+.46*H+1.0*np.clip(hi,-.4,.4),.16,1.32)*(H>.004)+.35*(H<=.004)
cv2.imwrite('tex/gs_cart.jpg',(np.clip(o*s[...,None],0,1)**(1/2.2)*255+.5).astype('u1'),[1,93]); print(H.shape,o.shape)
ny,nx=np.gradient(cv2.GaussianBlur(H,(0,0),1.)*26); L=np.clip((nx*.45+ny*.6+.75)/np.sqrt(nx*nx+ny*ny+1),0,1.2)
v=np.clip(o*s[...,None]*L[...,None]*2.2*(H>.02)[...,None]+.05*(H<=.02)[...,None],0,1)**(1/2.2); cv2.imwrite(sys.argv[1],(v*255).astype('u1')) if len(sys.argv)>1 else None
