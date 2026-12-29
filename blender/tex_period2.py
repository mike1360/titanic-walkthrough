"""Textures of the ten designs that Harland and Wolff fitted themselves in the special staterooms of B and C Deck (furn_period2.py, styles_period2.py): ad Adam, ir Italian Renaissance, l6s and l6o Louis XVI, ep and epm Empire, ge Georgian, l4 Louis XIV, l5 Louis XV, re Regency.
The cloths and carpets are drawn by eye after The Shipbuilder's figures of Olympic's rooms (1911, Figs. 94 to 104) and the photographs of B-51, Olympic C-55 and C-76, at the size measured there against chair, bed and door. Colours are guesses: the pictures are black and white.
Run with the cv2 Python: python tex_period2.py [name ...]     (no name: all). Writes tex/p2_*. Cloth is drawn at real size in inches; how large one picture is: REPS2 in furn_period2.py. What is known and what is a guess: research/rooms/period1.md"""
import cv2,math,sys,os
import numpy as np
from tex_period1 import *
from tex_period1 import T
from tex_ff import pn,warp,rgb,ramp,curl,leaf,acanth,bloom,lay,crom_
pi=math.pi; sin,cos=math.sin,math.cos
def out2(n,a,q=92): out('p2_'+n,np.clip(a,0,1).astype(np.float32),q)
def mirror(P,cx,s): P=np.array(P,float); P[:,0]=cx+s*P[:,0]; return P if s>0 else P[::-1]
def tapes(n,base,L,W,H,amt=.05,seed=5,rib=17,q=92):
    """woven wool tapestry: coloured masks over a ground, fine ribs across, every pick a little its own tone. L: [(mask, colour)]"""
    h,w=L[0][0].shape; up,lv=yarn(w,h,round(rib*W*.8),round(rib*H),seed); c=np.ones((h,w,3),np.float32)*rgb(base)
    for m,k in L: c=lay(c,cv2.GaussianBlur(m,(0,0),.6),k)
    out2(n+'.jpg',c*(1+amt*lv+amt*.55*up+.03*pn(40,1.4,seed+7,w,h)+.02*pn(80,60,seed+9,w,h))[...,None],q)
def silk2(n,f,ground,figure,W,H,**k):
    """damask of tex_period1 under a p2 name"""
    import tex_period1 as t; o=t.out; t.out=lambda a,b,q=93:o(a.replace('p1_','p2_'),b,q)
    try: damask(n,f,ground,figure,W,H,**k)
    finally: t.out=o
def velvet2(n,f,ground,pile,W,H,*a,**k):
    import tex_period1 as t; o=t.out; t.out=lambda x,b,q=93:o(x.replace('p1_','p2_'),b,q)
    try: velours(n,f,ground,pile,W,H,*a,**k)
    finally: t.out=o
def flower(P,x,y,r,g=.05,n=7,a=.2,v=255):
    """open flower with an outline of petals, a ring and a heart"""
    P.cut(bloom(x,y,r,n,a,.24),g,v); [P.line([(x+r*.30*cos(t),y+r*.30*sin(t)),(x+r*.78*cos(t),y+r*.78*sin(t))],r*.05,0) for t in a+(np.arange(n)+.5)*2*pi/n]; P.dot(x,y,r*.34,0); P.dot(x,y,r*.23,v)
def urnp(P,x,y,k,g):
    """bowl with gadroons on a foot, as in the damask of Olympic's B-59"""
    q=lambda L:np.array(L)*k+[x,y]; P.cut(q([(-2.35,-.95),(-2.2,.0),(-1.6,.85),(-.62,1.28),(.62,1.28),(1.6,.85),(2.2,.0),(2.35,-.95)]),g); [P.line(q([(-1.62+.65*i,-.8),(-1.35+.54*i,.2),(-.55+.22*i,1.12)]),.10*k,0) for i in range(6)]
    P.cut(q([(-2.62,-1.32),(2.62,-1.32),(2.70,-1.14),(2.55,-.98),(-2.55,-.98),(-2.70,-1.14)]),g); P.cut(q([(-.26,1.3),(.26,1.3),(.36,1.75),(1.0,2.12),(1.0,2.32),(-1.0,2.32),(-1.0,2.12),(-.36,1.75)]),g)
def ge_dam():
    """Georgian, B-69: the damask of the sofa and chairs in Olympic's B-59 (Fig. 98). A bowl of flowers with curling leaves, rows shifted half, dark on light. 19.6 by 17.5 in"""
    W,H=19.6,17.5; P=Pen(W,H,1024,914); g=.10
    for cx,cy in((0,0),(W/2,H/2)):
        for s in(1,-1):
            f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s)
            for (x,y),a,l,w,b in(((1.2,2.2),.10,3.6,1.7,-.16),((3.9,1.9),-.75,3.2,1.5,-.20),((5.2,-.2),-1.55,3.0,1.35,.10),((2.6,2.9),1.05,3.0,1.4,.22),((.5,2.6),1.25,3.4,1.3,.08),((3.0,-2.0),-.35,2.7,1.2,-.24),((2.2,-3.6),-1.0,3.0,1.3,.14),((.9,-4.4),-1.30,3.2,1.2,.10),((5.6,-3.1),-.9,2.2,1.1,.2),((6.2,2.7),.5,2.4,1.2,.2)): P.cut(f(acanth(x,y,a,l,w,b,4,.30)),g)
            P.cut(f(sw(crom_([(.9,2.2),(2.4,3.3),(4.2,3.1),(5.2,1.7),(4.6,.5),(3.5,.7),(3.6,1.6)],9),(.20,.40,.52,.50,.42,.34,.24))),g)
            flower(P,cx+s*2.25,cy-2.75,1.12,g,7,.3); flower(P,cx+s*4.75,cy-1.35,.86,g,6,.5); flower(P,cx+s*6.6,cy+.9,.95,g,7,.1); [P.cut(f(leaf(x,y,a,1.5,.55,.1)),g) for x,y,a in((3.3,-4.6,-1.2),(6.5,-.4,-.7),(7.2,2.1,.9),(1.5,5.4,1.2))]
        P.cut(acanth(cx,cy+2.4,pi/2,4.4,1.9,0.,5,.26),g); [P.cut(petal(cx,cy-1.4,-pi/2+q,3.0-.35*abs(q),.72,.62),g) for q in(-.62,.62,-.31,.31,0)]; flower(P,cx,cy-5.35,1.30,g,8,0.); P.cut(leaf(cx,cy-6.5,-pi/2,1.7,.8),g); urnp(P,cx,cy,.86,g)
    f=P.out(); print('figure',round(float(f.mean()),2)); silk2('ge_dam',f,'#d6c59b','#77342f',W,H,lean=(.07,-.10),amt=.05)
def ir_tap():
    """Italian Renaissance: tapestry of the chair back in the photograph of Olympic's C-76. Bands of fine lines cross slantwise, an eight-lobed rosette with a ring in every opening, small flowers at the crossings. 5.5 by 6 in"""
    W,H=5.5,6.; A=Pen(W,H,640,700); B=Pen(W,H,640,700); C=Pen(W,H,640,700); L=math.hypot(W,H)
    for s in(-1,1):
        t=np.array([s*W,H])/L; n=np.array([-t[1],t[0]])
        for x0 in(0,W/2):
            o=np.array([x0+(0 if s>0 else W/2),-0.]) if x0 else np.array([W/2,0.]) ; o=np.array([W/2,0.])
            for d,w in((-.36,.07),(-.20,.05),(-.09,.10),(.09,.10),(.20,.05),(.36,.07)): A.line([o-t*2+n*d,o+t*(L+2)+n*d],w)
    for x,y in((0,0),(W/2,H/2)):      # rosettes in the openings
        a=np.linspace(0,2*pi,97)[:-1]; k=.80*(1-.20+.20*np.abs(np.cos(4*a))**.6); R=np.c_[x+k*np.cos(a),y+k*np.sin(a)]; A.fill(np.c_[x+1.12*np.cos(a),y+1.12*np.sin(a)],0); B.fill(R); B.dot(x,y,.34,0); C.dot(x,y,.20); C.dot(x,y,.09,0); [B.dot(x+1.03*cos(q),y+1.03*sin(q),.075) for q in 2*pi*(np.arange(16)+.5)/16]
        for q in range(8): b=2*pi*q/8; B.line([(x+.40*cos(b),y+.40*sin(b)),(x+.62*cos(b),y+.62*sin(b))],.05,0)
    for x,y in((W/2,0),(0,H/2)):      # at the crossings
        A.dot(x,y,.44,0); [C.fill(petal(x+.05*cos(b),y+.05*sin(b),b,.36,.20)) for b in(0,pi/2,pi,3*pi/2)]; B.dot(x,y,.10); [B.dot(x+.36*cos(b),y+.36*sin(b),.07) for b in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
    a,b,c=A.out(),B.out(),C.out(); tapes('ir_tap','#d3c296',[(a,'#8d7040'),(b,'#6d3528'),(c,'#efe3c0')],W,H,.05,3,22)
def ad_dam():
    """Adam bedrooms: cloth of the chairs in Olympic's C-84 (Fig. 102). Pale scrolls that end in rosettes on a dark ground. 12 by 14 in"""
    W,H=12.,14.; P=Pen(W,H,900,1050); g=.06
    for cx,cy in((0,0),(W/2,H/2)):
        for s in(1,-1):
            f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s); P.cut(f(sw(crom_([(.12,4.4),(1.0,3.3),(3.2,2.9),(4.3,1.0),(3.3,-.9),(1.6,-.6),(1.3,.9),(2.2,1.5)],10),(.14,.34,.44,.46,.42,.36,.28,.14))),g); flower(P,cx+s*2.55,cy+.45,.95,g,8,.2)
            for x,y,a,l,w,b in((3.4,2.8,.9,1.9,.9,.2),(4.2,.9,-.3,1.8,.85,-.2),(3.2,-.9,-1.3,2.1,.95,.2),(1.2,3.3,-2.2,1.5,.7,-.2),(.4,-2.9,-.5,2.4,1.1,-.24),(.3,-1.6,-1.0,1.6,.7,.1)): P.cut(f(acanth(x,y,a,l,w,b,4,.32)),g)
        [P.cut(petal(cx,cy-3.1,-pi/2+q,2.4-.3*abs(q),.60),g) for q in(-1.1,1.1,-.72,.72,-.36,.36,0)]; P.cut(leaf(cx,cy+4.2,pi/2,1.9,.8),g); flower(P,cx,cy-2.7,.62,g,8); [P.dot(cx,cy+y,.16) for y in(-1.2,-.7,-.2,.3,.8)]
    f=P.out(); silk2('ad_dam',f,'#435b5d','#d6c9a3',W,H,lean=(.07,-.10),amt=.05)
def wreath(P,x,y,r,n,l,w,g=.03):
    for i in range(n):
        for s in(-1,1): a=-pi/2+s*(i+.4)/n*pi*.94; p=(x+r*cos(a+pi*0),y-r*sin(a)); q=math.atan2(-r*cos(a)*s,-r*sin(a)*s); [P.cut(leaf(*p,q+h,l,w),g) for h in(-.55,.55)]
def ep_dam():
    """Empire, B-54 and C-83: Fig. 97 shows only a dark figured settee; laurel wreaths and stars are a guess in the manner of the time. 7 by 7 in"""
    W=7.; P=Pen(W,W,768)
    for x,y in((0,0),(W/2,W/2)): wreath(P,x,y,1.45,9,.52,.22); [P.fill(petal(x,y,b,.70,.34)) for b in np.arange(6)*pi/3]; P.dot(x,y,.16,0)
    for x,y in((W/2,0),(0,W/2)): [P.fill(leaf(x,y,b,.60,.17)) for b in np.arange(8)*pi/4]; P.dot(x,y,.13)
    silk2('ep_dam',P.out(),'#2d4637','#a68d50',W,W,lean=(.07,-.10),amt=.05)
def epm_dam():
    """Empire with mahogany beds, C-57 and C-84: chair back in a photograph of Olympic (H1590). Large rings of dots with a rosette in a lattice of double lines, on a light ground. 6.6 by 7.6 in"""
    W,H=6.6,7.6; P=Pen(W,H,720,829); L=math.hypot(W,H)
    for s in(-1,1): t=np.array([s*W,H])/L; n=np.array([-t[1],t[0]]); o=np.array([W/2,0.]); [P.line([o-t*2+n*d,o+t*(L+2)+n*d],.055) for d in(-.13,.13)]
    for x,y in((0,0),(W/2,H/2)): P.dot(x,y,1.72,0); [P.dot(x+1.42*cos(b),y+1.42*sin(b),.135) for b in np.arange(20)*pi/10]; [P.fill(petal(x+.18*cos(b),y+.18*sin(b),b,.80,.40)) for b in np.arange(8)*pi/4]; P.dot(x,y,.16)
    for x,y in((W/2,0),(0,H/2)): P.dot(x,y,.34,0); [P.fill(leaf(x,y,b,.46,.18)) for b in(0,pi/2,pi,3*pi/2)]
    silk2('epm_dam',P.out(),'#d8c79c','#44567a',W,H,lean=(.06,-.09),amt=.045)
def l5_dam():
    """Louis XV: damask of the sofa in Olympic's B-64 (Fig. 104). Waving ribbons that close and open, a thick bouquet in every opening, dark on light. 16.8 by 17.8 in"""
    W,H=16.8,17.8; P=Pen(W,H,1024,1085); g=.08; Y=np.linspace(-.1,H+.1,80)
    for s in(-1,1):
        for x0 in(0,W/2): X=x0+W/4+s*0+(1 if x0 else -1)*0+s*(W/4-1.35)*np.cos(2*pi*Y/H+(0 if x0 else 0))*.0
    def rib(ph,s): return np.c_[s*(W/4)+s*(W/4-1.6)*np.cos(2*pi*Y/H+ph),Y]      # one side of an ogee whose axis is x=0
    for cx,ph in((0,0.),(W/2,pi)):
        for s in(1,-1):
            Q=rib(ph,s)+[cx,0]; P.cut(sw(Q,(.62,)),.10); P.line(Q,.16,0); m=26
            for i in range(0,80,5): p=Q[i]; q=Q[min(i+1,79)]; a=math.atan2(*(q-p)[::-1]); [P.cut(leaf(p[0],p[1],a+h*.9,.95,.36,.12*h),.04) for h in(-1,1)]
    for cx,cy in((0,0),(W/2,H/2)):
        for i in range(11): a=-pi/2+(i-5)*.40; P.cut(acanth(cx+.7*cos(a),cy+.4+.7*sin(a),a,4.0-.18*abs(i-5),1.25,.08*np.sign(i-5),4,.32),g)
        for s in(-1,1): [flower(P,cx+s*x,cy+y,r,g,7,x) for x,y,r in((1.55,-.55,1.0),(1.1,-2.35,.88),(2.75,-1.8,.72),(2.5,.75,.74))]; P.cut(mirror(np.array(sw(crom_([(.2,2.6),(1.4,2.9),(2.7,2.3),(3.4,2.9),(2.9,3.6),(2.2,3.3)],8),(.2,.34,.40,.34,.26,.16)))+[0,cy],cx,s),g); [P.cut(mirror(np.array(leaf(x,y,a,1.7,.62,.1))+[0,cy],cx,s),g) for x,y,a in((.4,3.0,1.2),(1.6,2.9,.7),(3.2,-3.2,-.9))]
        flower(P,cx,cy-1.1,1.28,g,8); flower(P,cx,cy-3.6,.92,g,7); P.cut(acanth(cx,cy+2.0,pi/2,3.0,1.3,0,4,.3),g)
    silk2('l5_dam',P.out(),'#cfcdb3','#53705f',W,H,lean=(.07,-.10),amt=.05)
def l4_velv():
    """Louis XIV: cut velvet of the tall chairs in Olympic's C-56 (Fig. 96, H1605). One great symmetrical design to a chair back: scrolling acanthus rises round a flower head, a basket of flowers above it; dark pile, the pale ground shows only as an outline. 21 by 27 in"""
    W,H=21.,27.; P=Pen(W,H,1024,1316,ss=2); g=.105; P.m[:]=255
    for s_ in(1,-1): P.fill(mirror(sw(crom_([(.3,10.4),(3.0,10.4),(4.6,8.6),(5.2,5.6),(4.0,1.6),(3.6,-2.4),(4.2,-5.0),(2.2,-6.4),(.3,-6.2)],9),(.2,.7,1.1,1.2,1.5,1.5,1.0,.7,.2))+[0,H/2],W/2,s_),0)      # open ground round the flower head
    for cx,cy in((W/2,H/2),):
        for s in(1,-1):
            f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s); c=lambda x,y,a,l,w,b=.0,n=4:(P.cut(f(acanth(x,y,a,l*1.12,w*1.18,b,n,.30)),g),[P.line(f(rot([(l*.12,0),(l*.5,b*l*.25+h*w*.10),(l*.92,b*l*.82+h*w*.05)],a,x,y)),.055,0) for h in(-1,0,1)])
            for q in((9.6,-11.5,2.2,4.5,2.4,.2),(9.8,-7.0,2.6,4.4,2.2,-.2),(10.2,-1.8,2.3,5.0,2.4,.2),(10.4,3.6,2.5,4.6,2.3,-.2),(9.9,8.6,2.8,4.6,2.4,.2),(8.4,12.6,-2.2,4.4,2.2,.2),(5.6,-12.9,.6,4.6,2.2,.2),(7.4,-10.6,-.4,3.8,2.0,-.2),(7.6,1.6,-1.2,4.8,2.2,.16),(8.2,7.2,-.8,4.2,2.1,.2)): c(*q)      # what fills the edges
            for x,y,r in((8.6,-4.6,1.55),(8.7,10.6,1.4),(6.0,-9.8,1.25)): flower(P,cx+s*x,cy+y,r,g,8,.2)
            P.cut(f(sw(crom_([(1.0,11.6),(3.4,11.9),(6.2,10.2),(7.0,6.6),(5.9,2.8),(5.1,-1.2),(5.9,-5.0),(4.6,-8.2),(2.4,-7.6),(2.6,-5.6),(4.0,-5.4)],12),(.5,1.1,1.5,1.6,1.5,1.5,1.4,1.2,1.0,.8,.4))),g)      # the great S
            for q in((6.6,8.6,-.6,3.4,1.7,-.2),(6.8,5.4,-.9,3.6,1.7,-.2),(5.6,1.6,-1.0,3.6,1.7,-.2),(5.3,-2.4,-.9,3.5,1.6,-.2),(5.4,-6.4,-.5,3.2,1.6,-.24),(6.1,7.4,2.6,3.2,1.6,-.2),(5.2,4.0,2.7,3.2,1.5,-.2),(4.7,.2,2.9,3.0,1.4,-.2),(4.6,-3.4,2.8,2.6,1.3,-.2)): c(*q)
            P.cut(f(sw(crom_([(.6,7.2),(2.4,8.6),(4.4,7.8),(4.5,5.8),(3.0,5.2),(2.4,6.3),(3.1,6.9)],9),(.5,.9,1.05,1.0,.85,.65,.4))),g); [c(*q) for q in((4.3,7.8,.4,2.4,1.2,.2),(1.8,8.4,1.2,3.4,1.5,.16),(3.9,5.3,-1.0,2.6,1.2,.2))]
            for q in((.5,2.6,-.35,4.4,1.9,-.2),(.5,1.6,-.85,4.2,1.7,-.14),(.4,.8,-1.2,4.0,1.5,-.06),(.7,3.8,.35,3.4,1.6,.24),(1.0,-8.8,-.5,3.4,1.6,-.2),(.8,-9.6,-1.0,3.0,1.4,-.1)): c(*q)
            [flower(P,cx+s*x,cy+y,r,g,6,x) for x,y,r in((1.75,-9.4,.98),(3.1,-10.7,.85))]
        P.cut(acanth(cx,cy+8.8,pi/2,4.6,2.2,0,5,.28),g); P.cut(acanth(cx,cy+.6,-pi/2,4.8,1.8,0,5,.28),g); flower(P,cx,cy+3.4,1.75,g,9); flower(P,cx,cy-11.2,1.35,g,8); flower(P,cx,cy+7.2,.95,g,7); urnp(P,cx,cy-6.9,.80,g)
    f=P.out(); print('pile',round(float(f.mean()),2)); velvet2('l4_velv',f,'#c0a469','#541d21',W,H,16,2.4,71)
def sprig():
    """lustrous silk of the valances of the Italian and the Louis XV beds (Figs. 99, 101): leaf sprays on satin. 9 by 11 in"""
    W,H=9.,11.; P=Pen(W,H,768,939); g=.05
    for cx,cy,s in((W*.25,H*.25,1),(W*.75,H*.75,-1)):
        f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s); P.line(f(crom_([(-1.6,2.6),(-.4,1.0),(.2,-.6),(1.4,-2.4)],8)),.09); [P.cut(f(leaf(x,y,a,l,w,b)),g) for x,y,a,l,w,b in((-1.2,2.0,2.7,1.5,.55,.1),(-1.0,1.7,-.2,1.6,.6,-.1),(-.4,.9,2.9,1.6,.6,.1),(-.2,.5,-.3,1.7,.6,-.1),(.1,-.4,-2.6,1.5,.55,-.1),(.4,-.8,.1,1.6,.6,-.1),(.9,-1.6,-2.4,1.3,.5,-.1),(1.0,-1.8,-.2,1.3,.5,.1),(1.4,-2.4,-1.1,1.4,.5,0))]; flower(P,cx+s*1.5,cy-2.7,.62,g,6)
    f=P.out(); silk2('ir_val',f,'#b9964f','#dfc68c',W,H); c=cv2.GaussianBlur(f,(0,0),.7); up,lv=yarn(768,939,333,320); out2('l5_val.jpg',lay(np.ones((939,768,3),np.float32)*rgb('#8a9b86'),c,'#c4ccb2')*(1+.05*(up*(1-c)+lv*c))[...,None])
def l6o_velv():
    """Louis XVI in oak: no picture of the room is known; the trellis of B-58 in blue, a guess"""
    a=cv2.imread(T+'p1_l6_velv.jpg').astype(np.float32)[...,::-1]/255; l=cv2.GaussianBlur(a.mean(2),(0,0),.5); q=np.clip((l-np.percentile(l,4))/(np.percentile(l,96)-np.percentile(l,4)),0,1)[...,None]; d=(a.mean(2)/(cv2.GaussianBlur(a.mean(2),(0,0),2.)+1e-6))[...,None]; out2('l6o_velv.jpg',(rgb('#4e6377')*(1-q)+rgb('#cdc6ad')*q)*(.6+.4*d))
# ================ carpets: cut pile, one colour to a tuft
def net(n,cols,W=10.,cells=88,seed=21,px=1024):
    """Figs. 98, 102, 103: pointed lozenges of light double lines that interlace, in each a small dark lozenge with light spots. 5 by 5 in to a lozenge pair, two across"""
    A=Pen(W,W,px,ss=1); B=Pen(W,W,px,ss=1); w,h=W/4,W/4
    for i in range(4):
        for j in range(4):
            if (i+j)%2: continue
            x,y=i*w+w/2,j*h+h/2
            for s in(-1,1): A.line([(x-w*1.02,y+s*.10),(x-w*.40,y+s*h*.36),(x,y+s*h*.92)],.30); A.line([(x+w*1.02,y-s*.10),(x+w*.40,y+s*h*.36),(x,y+s*h*.92)],.30)
            B.fill([(x-.42,y),(x,y-.62),(x+.42,y),(x,y+.62)]); [B.line([(x+s*.75,y-.30),(x+s*1.10,y),(x+s*.75,y+.30)],.20) for s in(-1,1)]
    tufts([A.out(),B.out()],cells,cols,f'p2_{n}.jpg',seed)
def carps2():
    """the carpets. Drawing after the figures, colours guesses"""
    net('adb_carp',['#36474a','#7f8d84','#a3ab98'],seed=21); net('ge_carp',['#4a2a25','#93725a','#b79a78'],seed=23); net('geb_carp',['#3a3c2a','#80805c','#a5a37a'],seed=25); net('ad_carp',['#3a4a36','#52634a','#66765a'],7.,64,27)
    W=9.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1)      # ir: a fret of slanting steps, faint
    for i in range(3):
        for j in range(3):
            for ox,oy in((0,0),(1.5,1.5)): x,y=i*3+ox,j*3+oy; [A.line([(x-1.1,y+s*.12),(x-.55,y+s*.12),(x-.55,y+s*.62),(x,y+s*.62),(x,y+s*1.15)],.17) for s in(-1,1)]; [A.line([(x+1.1,y+s*.12),(x+.55,y+s*.12),(x+.55,y+s*.62),(x,y+s*.62)],.17) for s in(-1,1)]; B.fill([(x-.22,y),(x,y-.22),(x+.22,y),(x,y+.22)])
    tufts([A.out(),B.out()],81,['#3b2c25','#66513d','#8a6f50'],'p2_ir_carp.jpg',31)
    W=11.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1); L=W*2**.5      # l6s: lattice of light lines, each a row of dashes
    for s in(-1,1):
        t=np.array([s,1.])/2**.5
        for k in range(-2,4):
            o=np.array([k*W/2.,0.]); [A.line([o+t*(q*L/16+.10),o+t*(q*L/16+.62)],.26) for q in range(-1,17)]
    for x,y in((W/4,0),(3*W/4,0),(0,W/4),(0,3*W/4),(W/2,W/4),(W/2,3*W/4),(W/4,W/2),(3*W/4,W/2)): [B.fill(petal(x,y,b,.62,.30)) for b in(pi/4,3*pi/4,5*pi/4,7*pi/4)]
    tufts([A.out(),B.out()],96,['#3b4a43','#98a08a','#6d7b6a'],'p2_l6s_carp.jpg',33)
    W=8.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1)      # ep: columns of light lozenges made of two chevrons, small dark crosses between
    for i in range(4):
        for j in range(4):
            x,y=i*2+1.,j*2+(i%2)*1.; [A.line([(x-.86,y+s*.10),(x,y+s*.94),(x+.86,y+s*.10)],.17) for s in(-1,1)]; [A.line([(x-.50,y+s*.06),(x,y+s*.55),(x+.50,y+s*.06)],.15) for s in(-1,1)]; B.fill([(x-.16,y),(x,y-.16),(x+.16,y),(x,y+.16)])
    tufts([A.out(),B.out()],72,['#2c3b32','#7d8a6d','#b2a878'],'p2_ep_carp.jpg',35)
    W=10.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1); q=W/2      # l4: slanting lattice, every other lozenge in a second tone
    for x,y in((0,0),(q,q)): B.fill([(x-q/2,y),(x,y-q/2),(x+q/2,y),(x,y+q/2)])
    for x,y in((q,0),(0,q)): B.fill([(x-q/2,y),(x,y-q/2),(x+q/2,y),(x,y+q/2)]) if 0 else None
    for s in(-1,1):
        for k in range(-3,5): o=np.array([k*q-q/2.,0.]); t=np.array([s,1.]); A.line([o-t,o+t*(W+1)],.30)
    tufts([B.out(),A.out()],90,['#47211e','#5f332b','#ab8d62'],'p2_l4_carp.jpg',37)
    W=14.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1)      # l5: rows of small star flowers, larger ringed ones between them
    for i in range(4):
        for j in range(4):
            x,y=i*3.5+(j%2)*1.75,j*3.5
            if (i+j//2)%2: [A.fill(petal(x,y,b,.95,.42)) for b in np.arange(6)*pi/3]; A.dot(x,y,.26,0); B.dot(x,y,.20); [A.dot(x+1.18*cos(b),y+1.18*sin(b),.13) for b in np.arange(12)*pi/6]
            else: [A.fill(leaf(x,y,b,.72,.26)) for b in np.arange(8)*pi/4]; B.dot(x,y,.17)
    tufts([A.out(),B.out()],120,['#33433b','#a7a98b','#c9b67f'],'p2_l5_carp.jpg',39)
    W=18.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1)      # re: pale, a leaf scroll two tones darker
    for cx,cy in((0,0),(W/2,W/2)):
        for s in(1,-1):
            for u in(1,-1): f=lambda Q:np.array([(cx+s*x,cy+u*y) for x,y in Q]); A.fill(f(sw(crom_([(.4,.4),(2.6,1.0),(3.8,2.8),(3.0,4.2),(1.8,3.6),(2.2,2.7)],8),(.3,.6,.7,.6,.45,.25)))); [A.fill(f(acanth(x,y,a,l,w,b,4,.3))) for x,y,a,l,w,b in((3.7,2.7,.4,2.4,1.1,.2),(3.0,4.2,1.4,2.2,1.0,.1),(.6,4.6,1.3,2.6,1.1,.1),(4.6,.4,.1,2.6,1.1,0.))]
        [B.fill(petal(cx,cy,b,1.5,.8)) for b in np.arange(8)*pi/4]; A.dot(cx,cy,.4)
    tufts([A.out(),B.out()],150,['#bab093','#a0946f','#a98a6c'],'p2_re_carp.jpg',41)
def as2(f,*a,**k):
    import tex_period1 as t; o=t.out; t.out=lambda x,b,q=93:o(x.replace('p1_','p2_'),b,q)
    try: f(*a,**k)
    finally: t.out=o
def woods2():
    """satinwood with a strong figure (Italian room; Olympic's C-82 as sold); light carved oak (Louis XIV); dark veneer of the Georgian rooms"""
    as2(grain,'flame',[(0,'#93642e'),(.28,'#ad7d42'),(.5,'#bd8f50'),(.72,'#c79b5c'),(1,'#d3ad70')],211,1.5,.14,0.,.09); as2(oak_,'oakl',[(0,'#87643e'),(.3,'#997147'),(.52,'#a67d50'),(.76,'#ae8659'),(1,'#b99265')],221); as2(grain,'dark',[(0,'#23120b'),(.3,'#3a2014'),(.52,'#4d2c1c'),(.76,'#613a26'),(1,'#784b33')],231,1.8,.2,0.,.08)
O3=dict(anth=(6,6,110,146),pat=(118,6,218,136),boss=(226,6,306,86),tip=(314,6,374,92),shell=(382,6,542,156),mask=(550,6,720,176),cart=(728,6,888,196),med=(896,6,1010,206),scr=(6,196,286,326),crest=(294,196,594,316),flow=(6,336,446,476),roc=(454,336,734,486),ped=(6,486,386,596),laur=(394,496,634,606),strip=(6,606,406,676),band=(414,616,834,696),swag=(6,686,246,776),lfr=(6,786,518,876),hk=(742,220,812,640),pend=(820,220,940,640),wr=(530,716,640,866),ribb=(650,706,1010,816),rail=(6,886,518,966),leafc=(530,876,680,1016),spray=(690,826,1010,1016))      # parts of p2_orn_*.png: left, top, right, bottom
def orn3():
    """carved and cast ornament of the ten rooms on one sheet of 1024 px, in four finishes: w white paint, g gilt, o light oak, y grey"""
    N=1024; R0=Rel(N,N); W0=W1=0
    def part(n,draw): a,b,c,d=O3[n]; R=Rel(c-a,d-b); draw(R,c-a,d-b); R0.paste(R,a,b)
    st=lambda R,P,w,z=6.,b=0.,**k:R.stroke(crom_(P,8),np.array(w,float),z,b,**k)
    def two(w,f):
        for s in(1,-1): f(lambda P:np.c_[w/2+s*(np.asarray(P,float)[:,0]),np.asarray(P,float)[:,1]][::s],s)
    part('anth',lambda R,w,h:anthemion(R,w/2,h-8,w-6,h-16,1.2,9))
    def pat(R,w,h): R.ringr(w/2,h/2,1,1,0); [R.add(rot(petal(0,0,0,h*.44 if i%2==0 else h*.40,13,.6),0,0,0)@np.array([[cos(a),sin(a)*1.0],[-sin(a),cos(a)]])*[w/h*1.02,1.]+[w/2,h/2],4,5.,cutin=.4) for i,a in enumerate(np.arange(16)*pi/8)]; t=np.linspace(0,2*pi,60); R.stroke(np.c_[w/2+(w/2-6)*np.cos(t),h/2+(h/2-6)*np.sin(t)],np.array([6.]),6.); R.ball(w/2,h/2,11,1.2,4.)
    part('pat',pat); part('boss',lambda R,w,h:(R.add([(3,3),(w-3,3),(w-3,h-3),(3,h-3)],4,4.),R.h.__imul__(1.),rosette(R,w/2,h/2,33,8,1.4)))
    part('tip',lambda R,w,h:anthemion(R,w/2,h-5,w-4,h-10,1.1,7))
    def shell(R,w,h):
        for i in sorted(range(9),key=lambda i:-abs(i-4)): a=-pi/2+(i-4)*.33; P=petal(w/2+8*cos(a),h-34+8*sin(a),a,104-4*abs(i-4),27,.68); R.add(P,9,8.,cutin=.5); R.vein([(w/2+30*cos(a),h-34+30*sin(a)),(w/2+92*cos(a),h-34+92*sin(a))],2.2,2.4)
        two(w,lambda f,s:st(R,f([(6,h-22),(34,h-10),(62,h-24),(58,h-48),(40,h-46),(42,h-32)]),(8,12,12,10,8,6),7.,2.,cutin=.4)); R.ball(w/2,h-26,14,1.2,5.)
    part('shell',shell)
    def mask(R,w,h):      # face in a halo of rays: Louis XIV as the sun
        c=(w/2,h/2)
        for i in range(24): a=2*pi*i/24; R.add(leaf(c[0]+34*cos(a),c[1]+36*sin(a),a,(50 if i%2 else 40),13),4,4.)
        t=np.linspace(0,2*pi,50); R.add(np.c_[c[0]+31*np.cos(t),c[1]+2+39*np.sin(t)],24,15.,1.,cutin=.6)
        for s in(-1,1): [st(R,[(c[0]+s*4,c[1]-36+j*2),(c[0]+s*(22+j*3),c[1]-28+j*8),(c[0]+s*(33+j*2),c[1]-6+j*10)],(9,11,6),6.,5.,cutin=.4) for j in range(3)]; R.add(np.c_[c[0]+s*12+7*np.cos(t),c[1]-4+3.4*np.sin(t)],3,2.4,13.); R.vein([(c[0]+s*5,c[1]-11),(c[0]+s*13,c[1]-13),(c[0]+s*20,c[1]-9)],1.4,4.); R.vein([(c[0]+s*6,c[1]-3),(c[0]+s*18,c[1]-3)],1.,2.6)
        R.stroke([(c[0],c[1]-9),(c[0],c[1]+10)],np.array([5.,8.]),5.,12.); R.vein([(c[0]-10,c[1]+20),(c[0],c[1]+18),(c[0]+10,c[1]+20)],1.4,4.4); R.ball(c[0],c[1]+26,5,1.,12.)
    part('mask',mask)
    def cart(R,w,h):
        t=np.linspace(0,2*pi,60); R.add(np.c_[w/2+44*np.cos(t),h/2+4+56*np.sin(t)],30,12.,2.); R.stroke(np.c_[w/2+50*np.cos(t),h/2+4+63*np.sin(t)],np.array([9.]),7.,cutin=.4)
        two(w,lambda f,s:(st(R,f([(4,22),(30,16),(58,30),(62,56),(46,58),(48,44)]),(9,13,13,11,8,6),8.,3.,cutin=.4),st(R,f([(50,64),(70,84),(68,120),(50,140),(38,128)]),(8,12,12,10,7),7.,2.,cutin=.4),st(R,f([(6,h-14),(30,h-20),(52,h-40),(40,h-52)]),(10,12,10,7),7.,3.,cutin=.4)))
        for i in range(7): a=-pi/2+(i-3)*.36; R.add(petal(w/2+4*cos(a),36+4*sin(a),a,33,11,.62),4,6.,3.,cutin=.4)
        R.add(acanth(w/2,h-30,pi/2,28,26,0,3,.3),7,8.,2.,cutin=.4)
    part('cart',cart)
    def med(R,w,h):
        t=np.linspace(0,2*pi,60); c=(w/2,h*.62); R.add(np.c_[c[0]+36*np.cos(t),c[1]+48*np.sin(t)],5,3.); R.stroke(np.c_[c[0]+42*np.cos(t),c[1]+55*np.sin(t)],np.array([8.]),7.,cutin=.3); [R.add(petal(c[0],c[1],a,24,11,.6),4,4.,2.,cutin=.3) for a in np.arange(8)*pi/4]
        two(w,lambda f,s:(st(R,f([(2,40),(20,20),(38,22),(30,38),(4,44)]),(5,10,12,10,5),6.,1.,cutin=.4),st(R,f([(4,46),(18,58),(26,78)]),(6,8,5),5.,0.,cutin=.3))); R.ball(w/2,42,8,1.2,5.)
    part('med',med)
    def spir(R,f,k=1.,x=0.,y=0.): st(R,f(np.array([(0,0),(28,-26),(66,-30),(92,-4),(80,28),(48,30),(40,6),(58,-4)])*k+[x,y]),np.array((5,9,11,11,10,8,6,5))*k,6.,2.,cutin=.4)
    def scr(R,w,h):      # scroll of acanthus, grows to the right
        f=lambda P:np.asarray(P,float); st(R,[(4,h-16),(50,h-34),(110,h-26),(160,h-60),(150,h-100),(110,h-104),(96,h-76),(120,h-62)],(7,11,12,12,11,9,7,5),7.,2.,cutin=.4); rosette(R,122,h-78,18,7,1.2); st(R,[(150,h-50),(190,h-26),(236,h-40),(246,h-74),(220,h-88),(206,h-66)],(7,10,10,9,7,5),6.,2.,cutin=.4)
        [R.add(acanth(x,y,a,l,wd,b,4,.3),7,7.,1.,cutin=.4) for x,y,a,l,wd,b in((40,h-30,-1.0,58,28,.2),(84,h-28,.35,44,22,.2),(152,h-92,-1.0,40,22,.2),(190,h-28,.5,36,20,.1),(238,h-44,-.2,38,20,-.2),(222,h-88,-1.9,32,18,.2),(4,h-14,-1.3,60,24,-.2))]
    part('scr',scr)
    def crest(R,w,h):      # ribbon bow and flowers over a pelmet
        two(w,lambda f,s:(st(R,f([(4,46),(26,18),(58,20),(52,46),(8,54)]),(6,14,17,14,6),7.,2.,cutin=.4),st(R,f([(8,58),(48,66),(88,52),(126,66),(146,60)]),(7,12,12,10,5),6.,0.,cutin=.3),[rosette(R,w/2+s*x,y,r,6,1.1) for x,y,r in((26,76,17),(58,86,15),(92,82,13),(120,88,10))],[R.add(f(leaf(x,y,a,30,12)),4,5.,cutin=.3) for x,y,a in((40,92,.9),(74,98,.4),(104,94,.1),(132,84,.1))])); rosette(R,w/2,66,22,8,1.3)
    part('crest',crest)
    def flow(R,w,h):      # carved group over a panel: bowl of flowers between scrolls
        two(w,lambda f,s:(st(R,f([(30,118),(76,128),(122,108),(120,76),(92,72),(90,94)]),(8,13,14,12,9,6),8.,2.,cutin=.4),st(R,f([(118,104),(160,120),(196,104),(196,82),(178,80)]),(7,11,11,8,6),7.,1.,cutin=.4),[rosette(R,w/2+s*x,y,r,7,1.3) for x,y,r in((30,50,24),(70,52,20),(104,54,15),(150,86,15))],[R.add(f(acanth(x,y,a,l,wd,b,4,.3)),7,7.,cutin=.4) for x,y,a,l,wd,b in((52,34,-.9,44,22,.2),(88,40,-.4,40,20,.2),(122,64,-.3,46,22,.2),(162,100,-.7,44,20,.2),(196,96,.1,24,14,0.))])); rosette(R,w/2,36,28,9,1.5)
        R.add([(w/2-46,72),(w/2+46,72),(w/2+38,96),(w/2+16,116),(w/2-16,116),(w/2-38,96)],14,12.,2.,cutin=.4); [R.vein([(w/2+x,76),(w/2+x*.4,114)],1.6,4.) for x in(-32,-19,-6,6,19,32)]; R.stroke([(w/2-50,71),(w/2+50,71)],np.array([8.]),9.,6.); R.add([(w/2-9,114),(w/2+9,114),(w/2+20,134),(w/2-20,134)],5,7.,cutin=.3)
    part('flow',flow)
    def roc(R,w,h):      # rococo head of a panel: shell between long sprays
        for i in sorted(range(7),key=lambda i:-abs(i-3)): a=-pi/2+(i-3)*.40; R.add(petal(w/2+5*cos(a),74+5*sin(a),a,58-3*abs(i-3),19,.66),7,7.,cutin=.5)
        two(w,lambda f,s:(st(R,f([(4,84),(34,96),(62,78),(58,54),(40,58)]),(8,13,13,10,6),8.,2.,cutin=.4),st(R,f([(48,92),(84,112),(118,96),(130,64)]),(7,10,9,4),6.,cutin=.3),[R.add(f(acanth(x,y,a,l,wd,b,4,.3)),6,6.,cutin=.4) for x,y,a,l,wd,b in((72,106,.7,44,20,-.2),(96,108,-.1,36,18,.2),(118,94,-.6,36,18,.2),(30,98,1.2,46,20,-.1))])); R.add(acanth(w/2,86,pi/2,56,30,0,5,.3),8,8.,2.,cutin=.4)
    part('roc',roc)
    def ped(R,w,h):      # palmette between scrolls, on top of a panel (Empire)
        two(w,lambda f,s:(st(R,f([(8,h-12),(52,h-18),(94,h-44),(134,h-40),(140,h-16),(118,h-14),(116,h-30)]),(9,12,12,11,9,7,5),7.,cutin=.3),st(R,f([(120,h-12),(152,h-10),(182,h-10)]),(6,6,3),5.),[R.add(f(leaf(x,y,a,l,13,b)),4,5.,cutin=.3) for x,y,a,l,b in((60,h-24,-.9,40,.2),(88,h-38,-1.1,34,.2),(136,h-40,-.8,34,.2),(150,h-12,-.5,28,.1))],rosette(R,w/2+s*127,h-28,12,6,1.))); anthemion(R,w/2,h-10,96,h-18,1.2,9)
    part('ped',ped)
    def laur(R,w,h):      # two sprays of laurel crossed through a ring
        two(w,lambda f,s:[R.add(f(rot(leaf(0,0,0,30-.9*i,11),-.10-.075*i+q,-8+13*i,h-24-3.2*i-.32*i*i)),3.4,4.6,cutin=.3) for i in range(8) for q in(-.55,.55)]); two(w,lambda f,s:st(R,f([(-24,h-10),(20,h-28),(70,h-46),(106,h-78)]),(4,4,3.4,2),4.)); R.ringr(w/2,h-32,21,8,7.,2.)
    part('laur',laur)
    def strip(R,w,h):      # low band of the Adam walls
        two(w,lambda f,s:[(st(R,f(np.array([(0,0),(18,-17),(40,-14),(46,6),(30,14),(24,0)])*[1,(-1)**i]+[34+i*54,h/2]),(4,6,7,6,5,3),4.,cutin=.3),R.add(f(leaf(80+i*54,h/2+(-1)**i*6,(-1)**i*.6,20,8)),3,3.6)) for i in range(3)]); rosette(R,w/2,h/2,25,8,1.2)
    part('strip',strip)
    def band(R,w,h):      # gilt scroll band over the windows and the door of the Empire room
        two(w,lambda f,s:[(st(R,f(np.array([(0,2),(22,-22),(48,-18),(54,6),(38,16),(30,2),(40,-3)])*[1,(-1)**i]+[34+i*56,h/2]),(4,6.5,7.5,7,6,4.6,3),5.,cutin=.3),[R.add(f(leaf(x+34+i*56,h/2+(-1)**i*y,(-1)**i*a,l,9)),3,4.) for x,y,a,l in((20,-20,-1.1,16),(54,2,.4,22),(8,8,1.2,18))]) for i in range(3)]); R.ringr(w/2,h/2,31,6,6.); rosette(R,w/2,h/2,27,9,1.3)
    part('band',band)
    def swag(R,w,h):      # garland of bell flowers between two rosettes
        t=np.linspace(0,pi,21); X=w/2-94*np.cos(t); Y=18+54*np.sin(t)**.9
        for i in range(20): a=math.atan2(Y[i+1]-Y[i],X[i+1]-X[i]); k=.65+.45*sin(pi*(i+.5)/20); [R.add(petal(X[i],Y[i],a+q*.6,19*k,9*k,.5),3,4.4,cutin=.35) for q in(-1,1)]
        [rosette(R,w/2+s*100,17,15,7,1.2) for s in(-1,1)]; [husks(R,w/2+s*100,34,86,4,15) for s in(-1,1)]
    part('swag',swag)
    def lfr(R,w,h):      # running leaf frieze, joins at both ends
        for i in range(-1,5): x=i*128.; s=(-1)**i; [st(R,np.array([(q,h/2+s*y) for q,y in P])+[x,0],wd,6.,1.,cutin=.4) for P,wd in(([(0,18),(40,30),(88,22),(104,-8),(80,-26),(58,-12),(72,2)],(6,11,12,11,9,7,5)),)]; [R.add(acanth(x+a,h/2+s*b,s*c,l,wd,.2*s,4,.3),6,6.,cutin=.4) for a,b,c,l,wd in((36,26,-1.2,44,22),(92,16,.3,42,20),(100,-14,-.9,30,16),(20,20,.7,26,14))]
    part('lfr',lfr)
    def rail(R,w,h):      # low relief for coves and ribs: a wave of small flowers, joins at both ends
        t=np.linspace(-64,w+64,120); Y=h/2+20*np.sin(2*pi*t/128.); R.stroke(np.c_[t,Y],np.array([5.]),4.); [rosette(R,32+64*i,h/2-(-1)**i*8,15,6,1.1) for i in range(-1,9)]; [R.add(leaf(64*i+q,h/2+(-1)**i*r,a*(-1)**i,30,12,.1),4,4.4,cutin=.3) for i in range(-1,9) for q,r,a in((6,6,.8),(20,24,.1),(50,10,-.9))]
    part('rail',rail); part('hk',lambda R,w,h:(rosette(R,w/2,32,29,8,1.3),husks(R,w/2,66,h-6,11,46,1.2)))
    def pend(R,w,h):      # gilt pendant of the Regency panels
        two(w,lambda f,s:(st(R,f([(2,26),(26,12),(50,28),(42,52),(24,44)]),(7,11,11,9,6),7.,2.,cutin=.4),st(R,f([(6,150),(30,132),(48,152),(36,176),(20,166)]),(6,9,9,8,5),6.,1.,cutin=.4),[R.add(f(acanth(x,y,a,l,wd,b,4,.3)),6,6.5,cutin=.4) for x,y,a,l,wd,b in((8,62,.9,56,26,-.1),(8,96,1.0,50,24,-.1),(6,196,.9,50,24,-.1),(6,232,1.0,44,22,-.1),(4,276,1.0,40,18,-.1))])); shell_=[R.add(petal(w/2+4*cos(a),42+4*sin(a),a,36,13,.64),5,6.,3.,cutin=.4) for a in(-pi/2+np.arange(-3,4)*.42)]; rosette(R,w/2,118,20,8,1.4); husks(R,w/2,300,h-6,5,38,1.3); R.add(acanth(w/2,184,pi/2,92,34,0,5,.3),8,8.,2.,cutin=.4)
    part('pend',pend)
    def wr(R,w,h):      # oval wreath
        for s in(-1,1):
            for i in range(13): a=pi/2-s*(i+.4)/13*pi*.95; x,y=w/2+38*cos(a),h/2+56*sin(a); q=math.atan2(-56*cos(a)*s,38*sin(a)*s); [R.add(leaf(x,y,q+k,22,9),3,4.2,cutin=.3) for k in(-.5,.5)]
        R.ball(w/2,h/2,17,.9,1.,ry=26)
    part('wr',wr)
    def ribb(R,w,h):      # long garland tied in the middle, for door heads
        two(w,lambda f,s:[(rosette(R,w/2+s*(30+26*i),h/2+10+14*sin(i*.55)-i*2.2,15-1.3*i,6,1.2),R.add(f(leaf(44+26*i,h/2+20+12*sin(i*.55)-i*2,.5-.1*i,26,11)),4,4.6,cutin=.3),R.add(f(leaf(38+26*i,h/2-2+12*sin(i*.55)-i*2,-.6,24,10)),4,4.6,cutin=.3)) for i in range(6)]); two(w,lambda f,s:st(R,f([(2,h/2-6),(16,h/2-34),(40,h/2-32),(34,h/2-12),(4,h/2-2)]),(5,11,13,10,5),7.,2.,cutin=.4)); R.ball(w/2,h/2-2,9,1.2,5.)
    part('ribb',ribb); part('leafc',lambda R,w,h:([R.add(acanth(8,h-8,-pi/4+q,l,wd,.0,5,.3),9,8.,cutin=.4) for q,l,wd in((.52,130,40),(-.52,130,40),(0,176,58))]))
    def spray(R,w,h):      # loose branch of flowers, for the fields of ceilings and rococo panels
        st(R,[(10,h-16),(80,h-60),(170,h-70),(250,h-120),(306,h-170)],(6,6,5,4,2),4.); [R.add(leaf(x,y,a,l,16,.1),5,5.,cutin=.3) for x,y,a,l in((40,h-40,-1.5,46),(66,h-54,.5,44),(104,h-66,-1.2,48),(136,h-68,.6,44),(178,h-72,-1.4,46),(208,h-92,.3,44),(244,h-116,-1.5,40),(266,h-134,.1,38))]; [rosette(R,x,y,r,7,1.2) for x,y,r in((92,h-92,20),(170,h-108,24),(228,h-78,18),(286,h-158,16))]
    part('spray',spray)
    nm('p2_orn_n.png',cv2.GaussianBlur(R0.h,(0,0),.8),.60)
    for k,col,cav in(('w','#ece8dc',.05),('g','#c79c4c',.055),('o','#a67c4d',.055),('y','#cfcdc4',.05),('d','#5d3420',.055)): out(f'p2_orn_{k}.png',np.dstack([R0.shade(col,cav,2.8,.02),R0.a]))
def pleats2():
    """pleated silk of the lamp shades with the light behind it, in green, blue and dull rose"""
    a=cv2.imread(T+'p1_pleat.jpg').astype(np.float32)[...,::-1]/255; l=a.mean(2,keepdims=True); l=l/l.max()
    for k,c in(('g',(.30,.52,.26)),('b',(.26,.36,.62)),('r',(.86,.42,.30))): out2(f'pleat_{k}.jpg',l**1.15*np.array(c,np.float32)*1.15+l**5*np.array((.35,.26,.14),np.float32))
# ================ tapestries in full colour: every leaf and petal in three tones, as the weaver lays them side by side
class Tap:
    """colour picture in inches on a repeat of W by H, shape over shape"""
    def __init__(s,W,H,w,h,base,wrap=True): s.W,s.H=W,H; s.p=Pen(W,H,w,h,ss=2,wrap=wrap); s.c=np.zeros((h*2,w*2,3),np.uint8); s.c[:]=s.k(base)
    def k(s,c): return tuple(int(c[i:i+2],16) for i in(1,3,5))
    def fill(s,P,c): [cv2.fillPoly(s.c,[q],s.k(c),cv2.LINE_AA,4) for q in s.p._at(P)]
    def line(s,P,w,c,closed=False): [cv2.polylines(s.c,[q],closed,s.k(c),max(1,int(round(w*s.p.k.mean()))),cv2.LINE_AA,4) for q in s.p._at(P)]
    def dot(s,x,y,r,c,e=1.): a=np.linspace(0,2*pi,24)[:-1]; s.fill(np.c_[x+r*np.cos(a),y+r*e*np.sin(a)],c)
    def leaf(s,x,y,a,l,w,b,C,f=None,n=4,o=.10):
        """broad jagged leaf. C: outline, shadow, middle, light"""
        f=f or(lambda P:P); O=f(acanth(x,y,a,l,w,b,n,.30)); s.line(O,o,C[0],True); s.fill(O,C[1])
        for (k,wk,q),c in zip(((.90,.66,.10),(.74,.34,.16)),C[2:4]): s.fill(f(acanth(x+.05*l*cos(a)-q*w*sin(a),y+.05*l*sin(a)+q*w*cos(a),a,l*k,w*wk,b,n,.32)),c)
        s.line(f(rot([(.06*l,0),(l*.45,b*l*.24),(l*.86,b*l*.72)],a,x,y)),o*.55,C[0])
    def small(s,x,y,a,l,w,b,C,f=None,o=.08): f=f or(lambda P:P); O=f(leaf(x,y,a,l,w,b)); s.line(O,o,C[0],True); s.fill(O,C[1]); s.fill(f(leaf(x-.12*w*sin(a),y+.12*w*cos(a),a,l*.86,w*.46,b)),C[2])
    def flower(s,x,y,r,C,n=8,a=.2,rows=2,o=.09):
        """open flower. C: outline, shadow, middle, light, heart"""
        for j in range(rows):
            q=r*(1-.36*j)
            for i in range(n): t=a+2*pi*(i+.5*j)/n; w=q*2*pi/n; P=petal(x,y,t,q,w*1.02,.62); s.line(P,o,C[0],True); s.fill(P,C[1]); s.fill(petal(x+.18*q*cos(t)-.10*w*sin(t),y+.18*q*sin(t)+.10*w*cos(t),t,q*.78,w*.66,.66),C[2]); s.fill(petal(x+.48*q*cos(t)-.12*w*sin(t),y+.48*q*sin(t)+.12*w*cos(t),t,q*.46,w*.40,.68),C[3])
        s.dot(x,y,r*.25,C[0]); s.dot(x,y,r*.20,C[4]); [s.dot(x+r*.12*cos(t),y+r*.12*sin(t),r*.045,C[0]) for t in np.arange(5)*2*pi/5]
    def rose(s,x,y,r,C,a=0.):
        """full rose seen from the front: shells of round petals one inside the other, each dark at its foot and light at the rim"""
        for q,n,h in((1.,6,0),(.76,5,.5),(.54,4,1.1),(.34,3,.3)):
            for i in range(n):
                t=a+2*pi*i/n+h; w=q*r*2*pi/n; P=petal(x+.06*r*cos(t),y+.06*r*sin(t),t,q*r,w*1.16,.76); s.line(P,.085,C[0],True); s.fill(P,C[2] if q>.5 else C[1]); s.fill(petal(x+.45*q*r*cos(t),y+.45*q*r*sin(t),t,q*r*.52,w*.94,.66),C[3] if q>.6 else C[2]); s.fill(petal(x+.05*r*cos(t),y+.05*r*sin(t),t,q*r*.72,w*.62,.80),C[1] if q>.5 else C[0])
        s.dot(x,y,r*.15,C[1]); s.dot(x-.03*r,y-.03*r,r*.08,C[4])
    def stem(s,P,w,c0,c1): P=crom_(P,9); s.line(P,w*1.7,c0); s.line(P,w*.9,c1)
    def out(s,n,seed=5,rib=16,amt=.05,fade=.10,q=92):
        h,w=s.p.h,s.p.w; c=cv2.resize(s.c,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255; r=np.random.default_rng(seed); ppi=w/s.W; pick=np.arange(h)//max(1,int(ppi/34)); c=warp(c,(r.normal(size=pick.max()+1)*.9)[pick][:,None]*np.ones((1,w),np.float32)*np.float32(1.),pn(2.,2.,seed+3,w,h)*.5)
        g=c.mean(2,keepdims=True); c=c*(1-fade)+fade*(g*.7+.3*np.array(s.k('#b9a67c'),np.float32)/255); up,lv=yarn(w,h,round(rib*s.W*.8),round(rib*s.H),seed); out2(n+'.jpg',np.clip(c,0,1)**1.02*(1+amt*lv+amt*.55*up+.035*pn(30,1.3,seed+7,w,h)+.025*pn(80,60,seed+9,w,h))[...,None],q)
LG=('#2c3527','#455539','#69794f','#98a377'); LO=('#3a321f','#5f5531','#8b7c4c','#c0ad75'); LB=('#28372f','#3d5650','#5f7d70','#94a892')      # leaves: green, olive, blue green
FC=('#70503f','#c39a80','#e6d3b2','#f6ecd6','#c69a45'); FR_=('#5a2b2a','#93494a','#c07f74','#e6b9a3','#e2c778'); FB=('#33424c','#5a7080','#8ca0a4','#c3ccc2','#d8c07c'); FG=('#5c4522','#a37c37','#cdab5f','#ead696','#7c4632')      # flowers: cream, rose, blue, yellow
def ad_tap():
    """Adam, B-51 on Titanic: the bold tapestry of the sofa and chairs: big pale flower heads between broad dark leaves on a middle ground, so far as the photograph lets one see. 14 by 16 in"""
    W,H=14.,16.; T_=Tap(W,H,980,1120,'#aa9b74'); r=np.random.default_rng(3)
    for _ in range(420): x,y=r.random()*W,r.random()*H; T_.dot(x,y,.05+.05*r.random(),'#b7a981' if r.random()<.6 else '#9c8d68')
    for cx,cy,s in((0,0,1),(W/2,H/2,-1)):
        f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s); T_.p.wrap=True
        q=f([(-3.4,7.2),(-2.6,4.2),(.4,2.4),(1.6,-.4),(-.2,-3.0),(-3.2,-4.6),(-3.4,-8.8)]); T_.stem(q,.22,LG[0],LG[1])
        for x,y,a,l,w,b in((-3.2,-6.4,.2,3.0,1.5,.2),(-3.3,-7.3,-2.7,2.8,1.4,-.2),(-2.9,6.0,-.3,3.0,1.5,.2),(-3.1,6.6,2.6,2.6,1.3,.2),(.5,2.3,.35,4.0,2.1,.22),(-2.5,4.2,2.7,3.6,1.8,-.2),(1.5,-.3,-.35,4.0,2.0,-.22),(-.3,-3.0,-1.9,3.6,1.8,.2),(-3.1,-4.6,2.6,3.6,1.8,.2),(1.2,.9,1.5,3.2,1.6,.2),(-1.5,3.3,-2.4,3.2,1.6,-.2),(-1.8,-3.9,.4,3.4,1.6,.24),(.9,-2.0,-.9,3.0,1.5,-.2)): T_.leaf(x,y,a,l,w,b,LG if (x*7)%2<1.2 else LB,f)
        P=lambda x,y:(cx+s*x,cy+y)
        for x,y,c in((4.9,1.2,FB),(-5.5,-1.6,FB),(1.9,5.6,FB),(-.9,-6.2,FR_),(5.6,-1.5,FG),(-5.6,3.3,FG)): T_.small(*P(x,y),.8*x,1.5,.6,.1,LG); T_.small(*P(x,y),.8*x+2.4,1.4,.6,-.1,LG); T_.flower(*P(x,y),.62,c,6,x,1)
        T_.flower(*P(-1.4,-.5),2.05,FC,9,.2,3); T_.flower(*P(3.0,-4.0),1.62,FC,8,.5,2); T_.rose(*P(-4.1,1.3),1.35,FR_,.4); T_.flower(*P(3.9,3.8),1.35,FC,7,.1,2); T_.rose(*P(.7,4.7),.95,FR_,1.)
    T_.out('ad_tap',8,15,.05)
def l6s_tap():
    """Louis XVI, B-52: tapestry of the chairs in Olympic's B-38 (Fig. 95). Oval medallions with a bunch of flowers in a pale wreath, rows shifted half, small sprays all over between them. 9.7 by 14.9 in"""
    W,H=9.7,14.9; T_=Tap(W,H,832,1278,'#d3c39c'); r=np.random.default_rng(12); ov=lambda x,y,a,b,n=60:np.c_[x+a*np.cos(np.linspace(0,2*pi,n+1)[:-1]),y+b*np.sin(np.linspace(0,2*pi,n+1)[:-1])]; L1=('#5d6547','#7d8761','#a2a97f','#c4c6a0'); R1=('#8a4c46','#b97a6e','#d6a491','#ecd0b8','#dcbf7c'); B1=('#56687a','#8496a3','#aebabc','#d5d8cb','#dcbf7c')
    for _ in range(170):
        x,y=r.random()*W,r.random()*H; a=r.random()*2*pi
        if min(math.hypot(((x-cx+W/2)%W-W/2)/2.95,((y-cy+H/2)%H-H/2)/4.15) for cx,cy in((0,0),(W/2,H/2)))<1.0: continue
        [T_.small(x+q*cos(a),y+q*sin(a),a+s*.8,.55,.22,.1*s,L1,o=.03) for q in(-.3,.05,.35) for s in(-1,1)]; T_.flower(x,y,.27+.12*r.random(),R1 if r.random()<.55 else B1,5,a,1,.03)
    for cx,cy in((0,0),(W/2,H/2)):
        T_.fill(ov(cx,cy,2.72,3.92),'#c4b185'); T_.fill(ov(cx,cy,2.60,3.80),'#efe6cd'); T_.line(ov(cx,cy,2.12,3.26),.05,'#b59d6a',True); T_.fill(ov(cx,cy,2.08,3.22),'#e6d8b6')
        for i in range(34): a=2*pi*i/34; x,y=cx+2.36*cos(a),cy+3.52*sin(a); b=math.atan2(3.52*cos(a),-2.36*sin(a)); [T_.small(x,y,b+s*.55,.44,.17,0.,L1,o=.03) for s in(-1,1)]; i%4==0 and T_.flower(x,y,.17,R1,5,a,1,.025)
        for x,y,a in((-1.1,-1.7,-2.2),(1.1,-1.65,-1.0),(-1.35,-.1,3.0),(1.35,0,.1),(-1.0,1.4,2.3),(1.0,1.5,.8),(0,-2.25,-pi/2),(0,2.0,pi/2),(-.5,-2.1,-2.0),(.5,-2.05,-1.15),(-.7,.1,2.6),(.7,.2,.5)): T_.leaf(cx+x,cy+y,a,.90,.42,.1,L1,o=.035,n=3)
        for x,y,q,c in((0,1.35,.36,B1),(-.82,-1.05,.50,B1),(.84,-.95,.50,R1),(-.76,.70,.46,R1),(.70,.78,.46,B1),(.05,-1.75,.42,R1),(0,-.25,.80,R1)): (T_.rose if q>.45 and c is R1 else T_.flower)(cx+x,cy+y,q,c)
    T_.out('l6s_tap',6,18,.045,.12)
def re_tap():
    """Regency, C-55: the cloth of the great sofa and armchairs on Olympic (photograph and H1591). Pointed bouquets of pale outlined flowers between large leaves on a dark ground. 18 by 22 in"""
    W,H=18.,22.; T_=Tap(W,H,960,1173,'#4e2126'); r=np.random.default_rng(4)
    for _ in range(500): x,y=r.random()*W,r.random()*H; T_.dot(x,y,.06+.06*r.random(),'#582a2d' if r.random()<.5 else '#451b20')
    for cx,cy in((0,0),(W/2,H/2)):
        for s in(1,-1):
            f=lambda Q:mirror(np.array(Q)+[0,cy],cx,s); P=lambda x,y:(cx+s*x,cy+y)
            T_.stem(f([(.2,7.4),(3.2,7.9),(6.2,6.2),(6.6,3.2)]),.16,LO[0],LO[1]); T_.stem(f([(.6,-7.2),(3.0,-6.2),(4.6,-4.2),(6.6,-3.6)]),.16,LO[0],LO[1])
            for x,y,a,l,w,b,c in((6.4,5.2,.6,2.6,1.3,.2,LO),(5.0,7.2,1.6,2.4,1.2,.2,LG),(6.4,-3.6,-.2,2.4,1.2,.2,LG),(4.2,-4.8,-1.3,2.6,1.3,.1,LO),(.6,4.6,.35,5.2,2.5,-.2,LO),(1.2,2.6,.05,5.6,2.5,-.2,LG),(1.6,.4,-.35,5.2,2.4,-.16,LO),(1.4,-2.4,-.8,4.8,2.2,-.1,LG),(.8,-5.0,-1.1,4.4,2.0,-.06,LO),(.5,6.4,.9,4.0,1.9,.2,LG),(6.6,3.4,.9,3.0,1.5,.2,LO)): T_.leaf(x,y,a,l,w,b,c,f,o=.12)
            for x,y,a in((3.4,-3.8,-.9),(5.8,1.2,.1),(2.2,-6.8,-1.0),(5.4,5.8,.7),(7.4,-2.4,-1.4),(7.6,.8,.9)): T_.small(*P(x,y),a if s>0 else pi-a,1.9,.8,.1*s,LG)
            for x,y,q,c,n in((7.7,-.3,.62,FB,6),(4.9,-5.9,.60,FB,6),(6.9,7.6,.62,FG,6),(4.7,-.4,1.15,FR_,0),(3.5,4.7,1.10,FC,7),(1.2,-5.0,1.05,FR_,0),(2.4,2.0,1.60,FC,8),(1.75,-1.7,1.42,FC,8)): (T_.flower(*P(x,y),q,c,n,.2*x*s,2) if n else T_.rose(*P(x,y),q,c,x))
        T_.leaf(cx,cy-7.6,-pi/2,3.0,1.4,0,LO,o=.12); T_.leaf(cx,cy+3.4,pi/2,5.0,2.2,0,LO,o=.12,n=5); T_.flower(cx,cy-6.9,.95,FG,7,0,2); T_.flower(cx,cy-3.3,1.32,FC,8,.1,2); T_.rose(cx,cy+.2,2.0,FR_,.3)
    T_.out('re_tap',10,16,.05)
def ge_tap():
    """Georgian, C Deck: tapestry of the sofa in Olympic's C-80 (Fig. 103). Great dark bouquets, a circle of flower heads round each, on a middle ground. 17 by 19 in"""
    W,H=17.,19.; T_=Tap(W,H,900,1006,'#8a7d55'); r=np.random.default_rng(6); D=('#26281a','#3c4029','#5a5e3d','#83835a'); C=('#6a532f','#b0935c','#d4bd88','#ecddb4','#8d4a38'); R1=('#421c1b','#6d302d','#9a564a','#c48c74','#d8b86c')
    for _ in range(420): x,y=r.random()*W,r.random()*H; T_.dot(x,y,.06+.06*r.random(),'#93865d' if r.random()<.6 else '#7f734d')
    for cx,cy in((0,0),(W/2,H/2)):
        for i in range(12): a=2*pi*i/12+.26; x,y=cx+4.95*cos(a),cy+5.75*sin(a); [T_.leaf(x,y,a+h,2.1,.95,.12*h,D,n=3) for h in(-1.15,0,1.15)]; T_.flower(x,y,1.02,C,7,a,2)
        for i in range(12): a=2*pi*i/12; T_.small(cx+6.6*cos(a),cy+7.6*sin(a),a+2.2,1.1,.45,.1,D); T_.small(cx+6.6*cos(a),cy+7.6*sin(a),a-1.2,1.1,.45,.1,D); T_.dot(cx+6.6*cos(a),cy+7.6*sin(a),.26,C[0]); T_.dot(cx+6.6*cos(a),cy+7.6*sin(a),.19,R1[3])
        for i in range(10): a=2*pi*i/10; T_.leaf(cx+1.0*cos(a),cy+1.2*sin(a),a,3.5,1.7,.10,D)
        for i in range(6): a=2*pi*i/6+.5; T_.rose(cx+1.95*cos(a),cy+2.25*sin(a),1.02,R1,a)
        T_.flower(cx,cy,1.42,C,8,0,3); [T_.dot(cx+3.35*cos(a),cy+3.90*sin(a),.17,C[2]) for a in np.linspace(0,2*pi,21)[:-1]]
    T_.out('ge_tap',12,15,.05)
def cush2():
    """B-51: the silk cushion that leans in the corner of the sofa. Groups of narrow light stripes on a middle ground, with a silk cord. 8 by 8 in"""
    N=512; W=8.; x=np.arange(N)/N*W; c=np.ones((N,N,3),np.float32)*rgb('#8d7d52'); up,lv=yarn(N,N,300,260,4)
    for a,b,k in((.0,.10,'#5f2f2a'),(.55,.85,'#e2d5ad'),(.95,1.03,'#5f2f2a'),(1.13,1.43,'#e2d5ad'),(2.9,3.0,'#b9a672'),(3.3,3.4,'#b9a672'),(4.0,4.10,'#5f2f2a'),(4.55,4.85,'#e2d5ad'),(4.95,5.03,'#5f2f2a'),(5.13,5.43,'#e2d5ad'),(6.9,7.0,'#b9a672'),(7.3,7.4,'#b9a672')): m=np.clip(np.minimum(x-a,b-x)*N/W+.5,0,1).astype(np.float32); c=lay(c,np.repeat(m[None],N,0),k)
    out2('ad_cush.jpg',c*(1+.05*up+.03*lv+.03*pn(60,2.,8,N,N))[...,None])
def tabl():
    """B-51: a quarter of the white damask cloth on the round table. Middle of the cloth at the lower left. The creases of the iron show in the photograph; the pattern is made up (a border of leaves, a wreath in the middle). 26 in"""
    W=26.2; N=1024; P=Pen(W,W,N,ss=2,wrap=False); y=lambda P_:np.c_[np.asarray(P_,float)[:,0],W-np.asarray(P_,float)[:,1]]; g=.08
    for d,w in((.55,.16),(1.05,.10),(7.6,.30),(8.15,.10)): e=W-d; P.line(y([(-1,e),(e,e),(e,-1)]),w)
    for s in(0,1):      # border: a wave of stem with leaves and flowers, the same along both sides
        f=(lambda Q:y(Q)) if s==0 else (lambda Q:y(np.asarray(Q,float)[:,::-1])); c=W-4.4; t=np.linspace(-1,W-5.2,120); P.line(f(np.c_[t,c+1.15*np.sin(2*pi*t/7.)]),.16)
        for i in range(-1,7):
            x=1.75+3.5*i; q=1 if i%2==0 else -1
            if x>W-7.2: continue
            f2=lambda L:f(np.asarray(L,float)); P.cut(f2(bloom(x,c-q*.55,.95,7,.2*i,.24)),g); P.dot(*f2([(x,c-q*.55)])[0],.26,0); [P.cut(f2(acanth(x+a,c+q*b,q*h,l,w_,.2*q,4,.30)),g) for a,b,h,l,w_ in((-.9,.9,2.3,1.9,.8),(.3,1.1,.8,2.1,.9),(1.2,.7,.1,1.8,.8),(-1.6,.2,-2.4,1.7,.8))]
    a_=pi/4; k=W-4.6; [P.cut(y(acanth(k+.7*cos(b),k+.7*sin(b),b,3.0,1.35,0,4,.30)),g) for b in(a_,a_+1.1,a_-1.1,a_+2.2,a_-2.2)]; P.cut(y(bloom(k,k,1.5,9,.3,.24)),g); P.dot(k,W-k,.42,0); P.dot(k,W-k,.26)
    for i in range(6):      # sprigs over the field
        for j in range(6):
            u,v=2.2*i*1.55+(j%2)*1.7,2.2*j*1.35
            if u<W-9.2 and v<W-9.2 and math.hypot(u,v)>9.: [P.fill(y(petal(u,v,b,.62,.34))) for b in np.arange(5)*2*pi/5+.3]; P.fill(y(leaf(u,v-.3,-pi/2-.5,.9,.3))); P.fill(y(leaf(u,v-.3,-pi/2+.5,.9,.3)))
    R=6.6; [P.cut(y(leaf(R*cos(t),R*sin(t),t+pi/2+q,1.5,.62,.1)),g) for t in np.linspace(-.05,pi/2+.05,17) for q in(-.55,.55)]; [P.cut(y(bloom(R*cos(t),R*sin(t),.80,7,t,.24)),g) for t in(0,pi/4,pi/2)]
    [P.cut(y(petal(0,0,b,3.6,1.5,.62)),.12) for b in np.linspace(0,pi/2,5)]; P.dot(0,W,.95,0); P.dot(0,W,.7)
    F=cv2.GaussianBlur(P.out(),(0,0),.7); up,lv=yarn(N,N,520,520,7); Y,X=np.mgrid[0:N,0:N].astype(np.float32)/N*W; Y=W-Y; cr=np.zeros((N,N),np.float32)
    for q in(X,Y,X-W/2,Y-W/2): cr+=np.exp(-(q/.10)**2)-.6*np.exp(-((np.abs(q)-.26)/.14)**2)
    out2('tabl.jpg',lay(np.ones((N,N,3),np.float32)*rgb('#e3ded1'),F*.72,'#f1ece0')*(1+.035*(up*(1-F)+lv*F)+.022*cr+.02*pn(90,90,3,N,N))[...,None]); nm('p2_tabl_n.png',(cv2.GaussianBlur(F,(0,0),1.4)*.55+.10*up*(1-F)+.10*lv*F+cv2.GaussianBlur(cr,(0,0),1.2)*1.5+6.*cv2.GaussianBlur(pn(150,150,9,N,N),(0,0),3)).astype(np.float32),.8,.05*F-.03,-.05*F+.03)
def bow2(P,x,y,k,g=.07,v=255):
    """ribbon bow with two loops and two ends"""
    for s in(-1,1):
        f=lambda L:np.array([(x+s*k*a,y+k*b) for a,b in L]); P.cut(f(sw(crom_([(.10,0),(.55,-.62),(1.25,-.80),(1.55,-.35),(1.15,.05),(.55,.10),(.12,.05)],8),(.16,.36,.52,.50,.40,.28,.18))),g,v); P.cut(f(sw(crom_([(.08,.08),(.45,.55),(.50,1.05),(.95,1.45),(1.05,2.05)],8),(.16,.30,.34,.38,.46))),g,v); P.line(f(crom_([(.30,-.30),(.85,-.62),(1.28,-.45)],6)),.05*k,0); P.line(f(crom_([(.28,.32),(.48,.85),(.92,1.35),(1.0,1.9)],6)),.04*k,0)
    P.cut(np.array([(x-.20*k,y-.20*k),(x+.20*k,y-.20*k),(x+.17*k,y+.22*k),(x-.17*k,y+.22*k)]),g,v)
def ge_cover():
    """Georgian, B-69: the bed cover of Olympic's B-59 (Fig. 98): net with small dots over silk; along the edge a row of ovals and small bows, on the fall large bows with sprays of roses, white embroidery. p2_ge_net: 1 ft square; p2_ge_cov: 28.8 by 20.4 in, from the edge of the bed to the hem"""
    def finish(n,F,W,H,soft=1.):      # F: embroidery. The net: a fine square mesh of white thread on gold-coloured silk
        h,w=F.shape; Y,X=np.mgrid[0:h,0:w].astype(np.float32); m=w/W/7.; m=w/round(w/m); m2=h/round(h/(w/W/7.)); gx=np.abs((X/m)%1-.5)*m; gy=np.abs((Y/m2)%1-.5)*m2; nt=np.maximum(np.clip(gx-(m/2-1.15),0,1),np.clip(gy-(m2/2-1.15),0,1)); up,lv=yarn(w,h,round(60*W/2),round(60*H/2),6); st=.5+.5*np.sin((X+Y*.6)*2*pi/4.6); f=cv2.GaussianBlur(F,(0,0),.7)
        c=np.ones((h,w,3),np.float32)*rgb('#dccdab')*(1+.03*up)[...,None]; c=lay(c,nt*.42*(1-f),'#f1e8d2'); sh=np.clip(cv2.GaussianBlur(F,(0,0),3.)-F,0,1); c=c*(1-.24*sh)[...,None]; c=lay(c,f,'#f6efdf')*(1-.07*st*f)[...,None]; out2(n+'.jpg',c*(1+.02*pn(60,60,3,w,h))[...,None]); nm(f'p2_{n}_n.png',(cv2.GaussianBlur(F,(0,0),1.5)*2.2+.5*nt*(1-f)+.18*st*f).astype(np.float32),.8)
    P=Pen(12.,12.,1024,ss=2); [P.dot(x+(j%2)*.75,j*.75,.105) for j in range(16) for x in np.arange(8)*1.5]; finish('ge_net',P.out(),12.,12.)
    W,H=28.8,20.4; P=Pen(W,H,1152,816,ss=2); g=.07
    for j in range(28):
        for i in range(20):
            if 3.9<j*.75<18.: P.dot(i*1.5+(j%2)*.75,j*.75,.105)
    ln=lambda y,w:P.line([(-1,y),(W+1,y)],w); ln(.85,.12); ln(3.55,.12); ln(1.0,.05)
    for i in range(12):      # border under the edge
        x=(i+.5)*2.4; t=np.linspace(0,2*pi,40)
        if i%2: P.line(np.c_[x+.88*np.cos(t),2.2+.66*np.sin(t)],.17); [P.fill(petal(x,2.2,a,.44,.24)) for a in np.arange(6)*pi/3]; P.dot(x,2.2,.09,0)
        else: bow2(P,x,1.95,.62,.05)
    for cx in(W/4,3*W/4):      # large bow with two sprays that hang down
        P.fill(np.array([(cx-4.4,5.2),(cx+4.4,5.2),(cx+5.8,9.),(cx+3.2,15.6),(cx-3.2,15.6),(cx-5.8,9.)]),0) if 0 else None
        for s in(-1,1):
            f=lambda L:np.array([(cx+s*a,b) for a,b in L]); P.line(f(crom_([(.3,7.4),(2.0,9.2),(3.0,11.8),(2.4,14.8)],8)),.13); P.line(f(crom_([(.6,7.0),(3.2,7.6),(5.2,9.4),(6.2,12.2)],8)),.13)
            for x,y,a,l,w,b in((1.6,8.6,.1,1.7,.7,.1),(2.6,10.4,.3,1.7,.7,.1),(3.0,12.4,2.5,1.6,.65,.1),(2.8,13.4,.6,1.5,.6,.1),(1.9,9.4,2.4,1.5,.6,.1),(4.0,8.2,-.7,1.6,.65,.1),(5.0,9.4,.0,1.6,.65,.1),(5.8,11.0,2.6,1.5,.6,.1),(6.1,11.8,.8,1.5,.6,.1),(4.3,8.6,1.6,1.4,.6,.1)): P.cut(f(leaf(x,y,a,l,w,b)),g); P.line(f(rot([(.15*l,0),(.85*l,.04*l)],a,x,y)),.05,0)
            for x,y,q in((2.45,11.4,1.02),(5.7,10.3,.92),(2.45,15.0,.80),(6.2,12.9,.70),(3.4,7.7,.66)): X=cx+s*x; P.cut(bloom(X,y,q,7,.3*x,.24),g); [P.line(np.c_[X+q*k*np.cos(t0+np.linspace(0,1.7,8)),y+q*k*np.sin(t0+np.linspace(0,1.7,8))],.06,0) for k,t0 in((.72,0.),(.72,2.1),(.72,4.2),(.46,1.),(.46,3.1),(.46,5.2))]; P.dot(X,y,q*.17,0)
        bow2(P,cx,6.4,1.62,.09)
        for x,y in((cx,17.0),(cx-7.2,16.2),(cx-7.2,7.4)): [P.cut(petal(x,y,a,.80,.42),.04) for a in np.arange(5)*2*pi/5-.3]; P.dot(x,y,.16,0); [P.cut(leaf(x+s*.5,y+.5,.6 if s>0 else pi-.6,1.1,.4),.04) for s in(-1,1)]
    ln(18.3,.10); n=12      # lace along the hem
    for i in range(n):
        x=(i+.5)*W/n; t=np.linspace(0,pi,24); P.line(np.c_[x+1.12*np.cos(t),18.55+1.45*np.sin(t)],.20); P.line(np.c_[x+.70*np.cos(t),18.5+.95*np.sin(t)],.10); [P.fill(petal(x,18.55,a,.62,.26)) for a in(.5,1.1,pi/2,2.05,2.65)]
    finish('ge_cov',P.out(),W,H)
def b51():
    """small things of B-51, after the photograph: the winged griffin beside the looking glass (gilt), the ornament in the arched panel over the window and the round plaque with a figure (white). Heights in p2_b51_n.png"""
    N=1024; R0=Rel(N,N); col=np.ones((N,N,3),np.float32)*rgb('#c79c4c'); st=lambda R,P,w,z=8.,b=0.,**k:R.stroke(crom_(P,9),np.array(w,float),z,b,**k)
    R=Rel(500,580)      # griffin as in the photograph: standing on one foreleg, the other raised, the wing upright, its body running out into the frame of the glass
    st(R,[(500,566),(462,548),(430,520),(420,486),(440,462),(466,468),(468,492)],(26,24,20,16,13,10,8),9.); R.add([(300,566),(306,552),(352,550),(360,566)],8,9.)
    for i in range(9):      # wing
        tx,ty=[(262,14),(292,44),(318,82),(338,122),(352,162),(362,204),(368,246),(370,286),(366,322)][i]; bx,by=236+i*13,352+i*9; Q=crom_([(bx,by),((bx+tx)/2-22+i*7,(by+ty)/2+6),(tx,ty)],10); R.stroke(Q,np.array((16,26,28,24,11.)),10.-.5*i,17.-1.7*i,cutin=.5); R.vein(Q[4:],1.8,2.8)
    R.add(crom_([(196,300),(176,346),(168,396),(192,430),(250,452),(330,478),(410,512),(470,556),(500,540),(470,486),(400,434),(330,398),(280,372),(250,332),(232,286)],7),40,24.); st(R,[(330,420),(372,470),(346,520),(330,552)],(66,48,26,20),13.,6.,cutin=.35)
    for r_,m in enumerate((5,4)): [R.add(petal(292-r_*16+i*4,372-r_*14+i*13,-1.1-.12*i,48,22),6,6.,20.-2*r_,cutin=.45) for i in range(m)]
    st(R,[(204,388),(186,440),(168,500),(160,548)],(44,30,19,17),13.,8.,cutin=.4); st(R,[(140,556),(162,552),(186,560)],(16,20,14),8.,8.); st(R,[(186,384),(132,352),(84,314),(50,328),(26,372),(14,402)],(40,30,21,17,15,17),13.,10.,cutin=.4)      # legs in front
    for i in range(5): [R.add(petal(206+j*15-i*7,286+i*22+j*5,pi/2+.25-.3*j,28,15),5,4.5,20.+(j==1),cutin=.4) for j in range(4)]
    R.add(crom_([(236,292),(246,240),(232,196),(200,172),(160,178),(130,200),(96,216),(56,236),(62,256),(100,254),(132,256),(158,268),(178,300)],7),26,22.,6.,cutin=.3); R.add(leaf(196,180,-1.25,58,22),7,9.,14.); R.add(leaf(214,184,-.95,52,20),6,8.,14.); R.vein(crom_([(60,246),(96,238),(126,240)],6),2.,5.); R.ball(158,212,7.5,1.4,24.); R0.paste(R,6,6)
    R=Rel(500,360)      # urn between two scrolls
    for s in(-1,1):
        f=lambda P:np.c_[250+s*np.asarray(P,float)[:,0],np.asarray(P,float)[:,1]]; st(R,f([(8,322),(70,336),(140,312),(176,252),(150,206),(108,214),(104,252),(132,262)]),(9,14,15,14,12,10,8,6),8.,2.,cutin=.4); st(R,f([(150,300),(196,316),(232,290),(228,256),(204,252)]),(8,12,11,8,6),7.,1.,cutin=.4); [R.add(f(acanth(x,y,a,l,w,b,4,.3)),8,8.,2.,cutin=.4) for x,y,a,l,w,b in((60,330,-.9,62,30,.2),(112,322,-.4,56,26,.2),(168,268,-.6,58,26,.2),(150,206,-1.4,54,26,.2),(214,304,-.1,34,18,0))]; rosette(R,250+s*122,236,20,7,1.3); st(R,f([(36,120),(74,118),(80,160),(48,186)]),(7,9,9,7),7.,2.,cutin=.4)
    anthemion(R,250,112,96,104,1.3,9); R.add([(192,112),(308,112),(300,134),(200,134)],7,10.,4.); R.add(crom_([(206,136),(210,180),(230,218),(270,218),(290,180),(294,136)],7),26,18.,2.,cutin=.4); [R.vein([(250+x,150),(250+x*.5,212)],2.,5.) for x in(-32,-16,0,16,32)]; R.add([(238,218),(262,218),(268,246),(296,262),(296,276),(204,276),(204,262),(232,246)],8,10.,2.,cutin=.3); R0.paste(R,518,6); col[6:366,518:1018]=rgb('#ece8dc')
    W_,H_=500,376; Y,X=np.mgrid[0:H_,0:W_].astype(np.float32); G=Rel(W_,H_); f=lambda P,x=0,y=0,k=1.,q=1:[(x+q*k*a,y+k*b) for a,b in P]      # picture of the plaque: an offering in low relief, white on grey blue: a sitting woman, a child with a wreath, a standing girl at a small altar. The photograph only shows a group of figures
    G.add([(40,330),(460,330),(440,346),(60,346)],5,7.)
    G.add(crom_([(236,322),(226,270),(244,232),(236,186),(252,162),(282,158),(300,178),(302,214),(334,238),(364,272),(372,322),(352,336),(248,336)],7),18,13.); G.ball(268,136,18,1.2,4.); G.add(crom_([(254,130),(258,110),(278,106),(292,120),(288,142)],6),8,8.,6.); st(G,[(296,184),(320,206),(346,196)],(16,13,9),9.,6.,cutin=.4); st(G,[(254,188),(240,222),(214,232)],(14,12,9),8.,6.,cutin=.4); [G.vein(crom_([(258+i*16,210+i*8),(252+i*21,268+i*4),(250+i*24,328)],6),2.4,6.) for i in range(5)]
    G.ball(196,214,13,1.2,3.); st(G,[(196,230),(192,266),(196,300),(188,330)],(27,29,21,13),10.,2.); st(G,[(200,242),(220,236),(232,226)],(9,8,6),7.,5.); st(G,[(204,296),(212,316),(210,332)],(14,11,8),8.); [G.ball(226+9*cos(q),214+9*sin(q),4.2,1.,3.) for q in np.arange(8)*pi/4]
    G.ball(112,128,16,1.2,3.); G.add(crom_([(98,152),(92,190),(84,250),(72,330),(148,332),(142,260),(134,196),(130,152),(114,146)],7),15,11.,2.); [G.vein(crom_([(104+i*10,190),(96+i*13,260),(88+i*17,328)],6),2.2,5.) for i in range(4)]; st(G,[(128,164),(152,186),(174,176)],(12,10,7),8.,5.,cutin=.4); G.add(crom_([(100,122),(104,104),(122,102),(130,116)],6),6,7.,5.)
    G.add([(406,330),(412,262),(400,250),(444,250),(432,262),(438,330)],6,9.); G.add(crom_([(410,248),(406,226),(420,200),(434,224),(434,248)],6),8,7.,2.); [G.add(leaf(422+18*(i%2*2-1),282+i*9,(-.6 if i%2 else pi+.6),17,9),4,5.,8.) for i in range(4)]
    k=lay(np.ones((H_,W_,3),np.float32)*rgb('#76858f'),np.clip(cv2.GaussianBlur(G.a,(0,0),.8),0,1),'#ece6d8'); G.a[:]=1.; R0.paste(G,518,376); col[376:376+H_,518:1018]=k
    a=R0.shade('#ffffff',.045,3.2,.014)*col; out('p2_b51.png',np.dstack([a,R0.a])); nm('p2_b51_n.png',cv2.GaussianBlur(R0.h,(0,0),.9),.55)
def brec():
    """slips beside the grate of B-51: a breccia, light pebbles of many sizes in a net of dark veins, as the photograph shows. Colours are a guess: ivory and flesh tones in a violet brown ground, the kind sold as breche violette. 1.2 by 2.4 ft"""
    r=np.random.default_rng(12); H,W=1024,512; P=[]      # points of the pebbles, thinned so that large and small ones mix
    for d,n in((120,26),(74,60),(44,150),(26,300)):
        for _ in range(n*14):
            x,y=r.random()*W,r.random()*H
            if all(min(abs(x-a),W-abs(x-a))**2+(min(abs(y-b),H-abs(y-b))*.72)**2>((d+e)*.5)**2 for a,b,e in P): P.append((x,y,d))
            if len([1 for p in P if p[2]==d])>=n: break
    wx,wy=[11*pn(46,46,k,W,H)+6*pn(18,18,k+7,W,H)+2.2*pn(7,7,k+9,W,H) for k in(1,2)]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); X=(X+wx)%W; Y=(Y+wy)%H; b1=np.full((H,W),1e9,np.float32); b2=b1.copy(); id_=np.zeros((H,W),np.int32)
    for i,(x,y,e) in enumerate(P):
        dx=np.abs(X-x); dx=np.minimum(dx,W-dx); dy=np.abs(Y-y); dy=np.minimum(dy,H-dy)*.72; q=np.sqrt(dx*dx+dy*dy)-e*.42; m=q<b1; b2=np.where(m,b1,np.minimum(b2,q)); id_=np.where(m,i,id_); b1=np.where(m,q,b1)
    edge=b2-b1; pal=[rgb(c) for c in('#efe6d4','#e9dcc6','#e6d2bc','#dfc4ae','#f3eee2','#d9b9a6','#e4d8c8','#cdb7a4')]; c=np.array([pal[r.integers(len(pal))]*(.95+.08*r.random()) for _ in P])[id_]
    c=c*(1+.05*pn(26,30,21,W,H)+.03*pn(4,4,22,W,H))[...,None]; c=lay(c,np.clip(pn(22,26,31,W,H)*1.4-.35,0,.5),'#c79f8c'); w=5.+4.*np.clip(pn(40,40,41,W,H),0,1); c=lay(c,np.clip(1.15-edge/w,0,1)**1.2*.92,'#5f4448'); c=lay(c,np.clip(.9-edge/(w*3.),0,.55),'#9a7b72'); v=np.abs(pn(60,60,51,W,H)); c=lay(c,np.clip(1-v/.018,0,1)*.65,'#6a4a4c'); v=np.abs(pn(44,44,52,W,H)); c=lay(c,np.clip(1-v/.012,0,1)*.5,'#f4eee2'); out2('brec.jpg',np.clip(c,0,1))
def aub():
    """Regency, C-55: the framed tapestry over the mantel. In the photograph: a couple under trees in a shaped field, round it a light ground with garlands and scrolls in the corners. The scene here is our own drawing in that spirit. 27.8 by 31.4 in"""
    W,H=27.8,31.4; T_=Tap(W,H,904,1021,'#d2c39a',False); r=np.random.default_rng(9); cx,cy=W/2,H/2+.2
    fld=lambda k:[(cx+k*x,cy+k*y) for x,y in crom_([(-8.6,-7.2),(-7.2,-9.6),(-3.6,-9.4),(0,-11.0),(3.6,-9.4),(7.2,-9.6),(8.6,-7.2),(8.0,-2.6),(8.8,2.6),(8.2,8.0),(6.2,9.8),(2.8,9.4),(0,10.8),(-2.8,9.4),(-6.2,9.8),(-8.2,8.0),(-8.8,2.6),(-8.0,-2.6),(-8.6,-7.2)],7)]
    S=Tap(W,H,904,1021,'#c9cbb0',False)      # the scene, cut to the field afterwards
    for i in range(60): y=cy-11+i*.24; S.line([(0,y),(W,y+.3*sin(i))],.34,['#b7c3b8','#c0c8b6','#ccceb4','#d8d2b0','#dfd4ac'][min(4,i//11)])
    S.fill(crom_([(0,cy+2.0),(6,cy-.4),(10,cy+.8),(15,cy-1.0),(20,cy+.6),(W,cy-.8),(W,H),(0,H)],6),'#8fa198'); S.fill(crom_([(0,cy+3.2),(5,cy+1.6),(12,cy+2.4),(18,cy+1.4),(W,cy+2.2),(W,H),(0,H)],6),'#7f9078'); S.fill([(cx+2.6,cy+2.0),(cx+2.6,cy-.2),(cx+3.5,cy-1.0),(cx+4.4,cy-.2),(cx+4.4,cy+2.0)],'#b7a588'); S.fill(crom_([(0,cy+5.0),(7,cy+3.6),(14,cy+4.2),(21,cy+3.4),(W,cy+4.4),(W,H),(0,H)],6),'#6f7c4e'); S.fill(crom_([(cx-2.4,cy+4.0),(cx-.6,cy+6.4),(cx-3.4,cy+10.8),(cx+3.6,cy+10.8),(cx+1.8,cy+6.2),(cx-1.2,cy+4.0)],7),'#b6a676')
    def tree(x0,s):
        S.fill(sw(crom_([(x0,cy+7.4),(x0+s*.5,cy+2.6),(x0+s*.2,cy-2.4),(x0+s*1.8,cy-6.4)],8),(1.5,1.1,.9,.5)),'#5b4a30'); S.line(crom_([(x0+s*.3,cy-1.0),(x0+s*2.0,cy-3.2),(x0+s*3.8,cy-4.0)],7),.38,'#5b4a30'); S.line(crom_([(x0-.2,cy+7.0),(x0+s*.3,cy+2.4),(x0,cy-2.2)],7),.22,'#8a7450')
        for (u,v,q) in((0,-7,3.4),(2.6,-6.6,2.8),(4.6,-6.0,2.2),(-1.8,-4.8,2.6),(2.4,-4.0,1.9),(4.4,-3.6,1.5),(-1.2,-2.0,1.8),(6.2,-7.6,1.8)):
            for _ in range(int(60*q)): a=r.random()*2*pi; d=q*r.random()**.5; x,y=x0+s*u+d*cos(a),cy+v+d*.8*sin(a); l=(.5-(d*sin(a))/q*.4-.25*cos(a)*s+.35*r.random()); S.fill(leaf(x,y,r.random()*6.3,.75,.42),['#3f4b33','#54623f','#6f7b4c','#8f955e','#b0ad74'][int(np.clip(l*5,0,4))])
    tree(cx-6.6,1); tree(cx+7.0,-1)
    for _ in range(420): x,y=r.random()*W,cy+4.6+6*r.random(); S.fill(leaf(x,y,-pi/2+r.normal()*.5,.6,.16),['#59683f','#7d8a55','#98995f'][r.integers(3)])
    def lady(x,y,s=1):      # wide skirt, tight bodice, straw hat
        f=lambda P:[(x+s*a,y+b) for a,b in P]; S.fill(f(crom_([(-.5,-3.2),(-1.3,-1.8),(-2.5,.6),(-2.7,2.0),(0,2.5),(2.4,2.0),(2.0,.4),(1.0,-1.8),(.5,-3.2)],6)),'#c58677'); [S.line(f(crom_([(-.3+.18*i,-2.9),(-.9+.5*i,-.6),(-1.9+1.*i,2.1)],6)),.13,'#a2625a' if i%2 else '#e4b7a0') for i in range(5)]; S.fill(f([(-.55,-3.1),(.55,-3.1),(.62,-4.5),(-.62,-4.5)]),'#ddc9a0'); S.fill(f(sw(crom_([(-.55,-4.3),(-1.2,-3.6),(-.6,-3.0)],6),(.42,.36,.28))),'#ddc9a0'); S.fill(f(sw(crom_([(.55,-4.3),(1.3,-3.8),(2.0,-4.2)],6),(.42,.34,.26))),'#e8cdb0'); S.dot(x,y-5.15,.52,'#e8cdb0',1.15); S.fill(f(crom_([(-.6,-5.3),(-.5,-5.9),(.4,-5.95),(.6,-5.4),(.2,-5.6)],5)),'#6e4e30'); S.fill(f(crom_([(-1.0,-5.6),(0,-6.1),(1.0,-5.7),(0,-5.5)],5)),'#d9bd78')
    def gent(x,y,s=1): f=lambda P:[(x+s*a,y+b) for a,b in P]; [S.fill(f(sw(P,w)),c) for P,w,c in(([(-.3,-.6),(-.45,1.0),(-.4,2.3)],(.62,.50,.36),'#e4d8b8'),([(.35,-.6),(.7,.9),(.9,2.3)],(.62,.50,.36),'#e4d8b8'))]; S.fill(f(crom_([(-.75,-3.2),(-1.05,-1.2),(-1.25,.5),(.0,.1),(1.15,.5),(.95,-1.2),(.75,-3.2),(0,-3.4)],6)),'#5d7486'); S.line(f([(0,-3.2),(.05,.1)]),.20,'#c9b27a'); S.fill(f(sw(crom_([(.7,-3.0),(1.5,-2.2),(2.3,-2.7)],6),(.46,.40,.28))),'#6f8798'); S.fill(f(sw(crom_([(-.7,-3.0),(-1.2,-1.9),(-.8,-1.1)],6),(.44,.38,.28))),'#4c6070'); S.dot(x,y-3.95,.50,'#e6c9aa',1.12); S.fill(f(crom_([(-.6,-3.8),(-.55,-4.6),(.45,-4.65),(.55,-4.1),(0,-4.35)],5)),'#cfc6ae'); [S.dot(x+s*a,y+2.4,.26,'#4a3a2a',.6) for a in(-.25,1.05)]
    lady(cx+1.0,cy+5.6); gent(cx-2.4,cy+5.6); [S.flower(cx+x,cy+y,.36,(FR_ if i%2 else FC),5,i,1) for i,(x,y) in enumerate(((-6.4,8.2),(-5.4,8.8),(-4.2,8.6),(5.4,8.4),(6.4,7.9),(4.4,9.0)))]
    m=Pen(W,H,904,1021,ss=2,wrap=False).fill(fld(1.)).m[...,None]/255.; T_.c=(T_.c*(1-m)+S.c*m).astype(np.uint8); T_.line(fld(1.),.62,'#6a4a2c',True); T_.line(fld(1.),.36,'#c9a55c',True); T_.line(fld(1.045),.12,'#8f5b48',True)
    for s in(-1,1):
        for u in(-1,1):
            f=lambda P:np.array([(W/2+s*a,H/2+u*b) for a,b in P]); X0,Y0=W/2-1.6,H/2-1.6
            for Q,w in(([(X0-6.0,Y0-.6),(X0-3.0,Y0-.2),(X0-.6,Y0-1.4),(X0-.6,Y0-3.6),(X0-2.4,Y0-4.0),(X0-2.7,Y0-2.7)],(.3,.8,1.1,1.0,.7,.4)),([(X0-.6,Y0-6.8),(X0-.3,Y0-4.6),(X0-1.2,Y0-2.4)],(.3,.8,.6))): P=f(sw(crom_(Q,8),w)); T_.line(P,.22,'#6b4527',True); T_.fill(P,'#b98f4e'); T_.line(f(crom_(Q,8)),.20,'#e0c589')
            [T_.leaf(*f([(x,y)])[0],math.atan2(u*sin(a),s*cos(a)),l,w,.1*s*u,('#5e3f26','#8f5e3a','#bb8a52','#e0c084')) for x,y,a,l,w in((X0-3.4,Y0-.5,-2.2,2.4,1.1),(X0-.8,Y0-4.2,-1.2,2.2,1.0),(X0-1.0,Y0-1.2,.8,1.8,.9))]; T_.rose(*f([(X0-2.2,Y0-2.3)])[0],.95,FR_)
        for i in range(9): y=H/2-6.4+1.6*i; x=W/2+s*(11.2+.35*sin(i*1.4)); [T_.small(x,y,-pi/2+q+.4*sin(i),1.3,.5,.1,LG) for q in(-.8,.8,2.6)]; (T_.rose if i%3==0 else T_.flower)(x,y,.62 if i%3==0 else .44,[FR_,FC,FB][i%3])
    for u in(-1,1): [((T_.rose if i==0 else T_.flower)(W/2+1.3*i,H/2+u*(13.0-.22*abs(i)),.80 if i==0 else .50,[FR_,FC,FB][abs(i)%3]),T_.small(W/2+1.3*i+.5,H/2+u*13.1,u*(.9 if i%2 else 2.2),1.2,.5,.1,LG)) for i in(-3,3,-2,2,-1,1,0)]
    T_.line([(.45,.45),(W-.45,.45),(W-.45,H-.45),(.45,H-.45)],.9,'#7b4436',True); T_.line([(1.05,1.05),(W-1.05,1.05),(W-1.05,H-1.05),(1.05,H-1.05)],.18,'#c9a55c',True); T_.out('aub',14,15,.05,.14,93)
def carps3():
    """carpets in quieter tones: the pattern only two or three shades off its ground, as in the photographs. New: small leaves for B-51, a guess for the Empire rooms with mahogany beds and for the Louis XVI rooms in oak"""
    net('ge_carp',['#4b2b26','#694338','#83604b'],seed=23); net('geb_carp',['#3d402e','#565a41','#737456'],seed=25)
    def leafy(n,W,cells,cols,seed,k,cen):      # lozenges of small paired leaves, a flower in each
        A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1); q=W/k
        for i in range(k):
            for j in range(k):
                x,y=i*q,j*q
                for s in(-1,1):
                    for t in(.14,.38,.62,.86): u,v=x+s*t*q/2,y+t*q/2; b=math.atan2(1,s); [A.fill(leaf(u,v,b+h*.62,q*.17,q*.075)) for h in(-1,1)]; u,v=x+s*q/2-s*t*q/2,y+q/2+t*q/2; b=math.atan2(1,-s); [A.fill(leaf(u,v,b+h*.62,q*.17,q*.075)) for h in(-1,1)]
                for u,v in((x+q/2,y),(x,y+q/2)): cen(B,u,v,q)
        tufts([A.out(),B.out()],cells,cols,f'p2_{n}.jpg',seed)
    leafy('adb_carp',10.,120,['#333f37','#4b5a49','#66715a'],21,4,lambda B,x,y,q:([B.fill(petal(x,y,a,q*.15,q*.09)) for a in np.arange(6)*pi/3]))
    leafy('l6o_carp',12.,132,['#46525c','#5d6870','#7b8179'],43,3,lambda B,x,y,q:([B.fill(petal(x,y,a,q*.13,q*.08)) for a in np.arange(5)*2*pi/5+.3],B.dot(x,y,q*.02,0)))
    W=9.; A=Pen(W,W,1024,ss=1); B=Pen(W,W,1024,ss=1)      # epm: small laurel rings and stars in turn
    for i in range(3):
        for j in range(3):
            x,y=i*3.+.75,j*3.+.75; [A.fill(leaf(x+.82*cos(a),y+.82*sin(a),a+pi/2+h*.5,.46,.20)) for a in np.arange(10)*pi/5 for h in(-1,1)]; B.dot(x,y,.17); u,v=x+1.5,y+1.5; [B.fill(leaf(u,v,a,.56,.22)) for a in np.arange(6)*pi/3]; [A.line([(u+c*.95,v),(u+c*.42,v)],.12) for c in(-1,1)] if 0 else None; [A.dot(x+a,y+b,.13) for a,b in((1.5,0),(0,1.5))]
    tufts([A.out(),B.out()],100,['#373c47','#525761','#737469'],'p2_epm_carp.jpg',45)
    for n,a,b in(('l6s_carp',.52,None),('ep_carp',.50,None),('l4_carp',.44,None),('l5_carp',.50,None),('ir_carp',.72,None)):      # the lines of the first drawing brought nearer to the ground
        I=cv2.imread(T+f'p2_{n}.jpg').astype(np.float32)[...,::-1]/255; lo=cv2.GaussianBlur(I,(0,0),2.2); d=I/(lo+1e-4); g=np.percentile(lo.reshape(-1,3),30,axis=0); out2(f'{n}.jpg',(g+(lo-g)*a)*d,91)
CL=dict(woods2=woods2,pleats2=pleats2,orn3=orn3,b51=b51,brec=brec,aub=aub,cush2=cush2,tabl=tabl,ge_cover=ge_cover,ge_dam=ge_dam,ge_tap=ge_tap,ir_tap=ir_tap,l6s_tap=l6s_tap,ad_tap=ad_tap,ad_dam=ad_dam,ep_dam=ep_dam,epm_dam=epm_dam,l5_dam=l5_dam,l4_velv=l4_velv,re_tap=re_tap,sprig=sprig,l6o_velv=l6o_velv,carps=lambda:(carps2(),carps3()))
if __name__=='__main__':
    for k in(sys.argv[1:] or CL): CL[k]()
