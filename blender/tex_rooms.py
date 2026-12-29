"""Textures for the gymnasium, the lounge and the palm court, all drawn from scratch. r_* names."""
import math; src=open('tex_deck.py').read(); exec(src[:src.index('# planking')])
W=1024; yy,xx=np.mgrid[:W,:W].astype('f4'); fine=np.random.default_rng(3).random((W,W)).astype('f4'); weave=.5+.25*np.sin(xx*math.pi/2)+.25*np.sin(yy*math.pi/2); rg_=np.random.default_rng(8)
def mix(c,m,k): return c*(1-m[...,None])+np.array(k)*m[...,None]
def oak(n,lo,hi,seed):   # quarter-sawn: fine straight grain with pale rays. drawn along u, saved turned so the grain runs up v
    a=fbm(W,W,46,2,5,seed); b=fbm(W,W,9,1.5,4,seed+1); ray=np.clip(cv2.GaussianBlur((np.random.default_rng(seed).random((W,W))>.9985).astype('f4'),(41,3),0)*34,0,1)*np.clip(fbm(W,W,4,5,3,seed+2)*1.8-.7,0,1); t=np.clip(.55*a+.45*b,0,1); por=(cv2.GaussianBlur((np.random.default_rng(seed+3).random((W,W))>.992).astype('f4'),(25,1),0)*6).clip(0,1); c=np.array(lo)*(1-t)[...,None]+np.array(hi)*t[...,None]; c=mix(c,ray*.35,np.array(hi)*1.25); c*=(1-.28*por)[...,None]; save(n+'.jpg',c.transpose(1,0,2)); return (t-.4*por).T
h=oak('r_oak',(.36,.215,.105),(.56,.375,.205),21); nrm('r_oak_n.png',h*1.6,1.); oak('r_oakd',(.145,.066,.026),(.27,.135,.058),31)
# --- drawing helpers for repeating patterns
def canvas(): return np.zeros((W,W),'u1')
def tiled(fn,*a):   # draw at every wrap position
    for ox in(-W,0,W):
        for oy in(-W,0,W): fn(ox,oy,*a)
def leafp(cx,cy,l,w,an,n=14): c,s=math.cos(an),math.sin(an); t=np.linspace(0,1,n); P=[(q*l,w*math.sin(math.pi*q**.8)) for q in t]+[(q*l,-w*math.sin(math.pi*q**.8)) for q in t[::-1]]; return np.int32([[(cx+a*c-b*s)*8,(cy+a*s+b*c)*8] for a,b in P])
def spiralp(cx,cy,r,t,s,turn=1.4): k=np.linspace(0,1,40); return np.int32([[(cx+s*r*(1-.85*q)*math.cos(t+turn*6.283*q))*8,(cy+r*(1-.85*q)*math.sin(t+turn*6.283*q))*8] for q in k])
# --- lounge carpet: soft scrolling leaves, close in tone (Welch photograph). 4 ft tile
A=canvas(); B=canvas()
for i in range(26):
    cx,cy=rg_.uniform(0,W,2); r=rg_.uniform(55,120); t=rg_.uniform(0,6.28); s=rg_.choice([-1,1])
    tiled(lambda ox,oy:(cv2.polylines(A,[spiralp(cx+ox,cy+oy,r,t,s)],False,255,13,cv2.LINE_AA,3),[cv2.fillPoly(B,[leafp(cx+ox+s*r*.9*math.cos(t+q),cy+oy+r*.9*math.sin(t+q),r*.8,r*.17,t+q+s*1.2)],255,cv2.LINE_AA,3) for q in(0,1.1,2.2,3.3)]))
f=lambda m:m.astype('f4')/255
c=np.ones((W,W,3),'f4')*np.array((.060,.092,.048)); c=mix(c,f(B)*.8,(.135,.155,.070)); c=mix(c,f(A)*.75,(.255,.205,.095)); c*=(.72+.3*weave+.2*fine)[...,None]; save('r_rug.jpg',c); nrm('r_rug_n.png',cv2.GaussianBlur(fine,(0,0),1.1)*2.2+weave*.35,1.)
# --- lounge upholstery: big dark flowers on a pale ground. 1.7 ft tile, mirrored left to right
A=canvas(); B=canvas(); G=canvas()
def flower(im,cx,cy,r,n=6):
    for k in range(n): a=k*6.283/n-1.57; cv2.ellipse(im,(int((cx+r*.62*math.cos(a))*8),int((cy+r*.62*math.sin(a))*8)),(int(r*.48*8),int(r*.31*8)),math.degrees(a),0,360,255,-1,cv2.LINE_AA,3)
for bx,by in((0,0),(W//2,W//2)):
    for ox in(-W,0,W):
        for oy in(-W,0,W):
            X,Y=bx+ox,by+oy; flower(A,X,Y,112); cv2.circle(G,(X,Y),30,255,-1,cv2.LINE_AA); flower(A,X,Y-262,58,5); cv2.circle(G,(X,Y-262),15,255,-1,cv2.LINE_AA); cv2.line(B,(X,Y+100),(X,Y+400),255,9,cv2.LINE_AA)
            for s in(-1,1):
                cv2.polylines(B,[spiralp(X+s*158,Y+150,92,1.6,s,1.1)],False,255,15,cv2.LINE_AA,3); flower(A,X+s*158,Y+160,46,5); cv2.circle(G,(X+s*158,Y+160),12,255,-1,cv2.LINE_AA)
                for q,l,w,an in((40,120,30,.7),(90,110,26,-.4),(190,100,24,.5),(-120,120,28,-.5),(-200,86,20,-.9)): cv2.fillPoly(A,[leafp(X+s*34,Y+q,l,w,an if s>0 else math.pi-an)],255,cv2.LINE_AA,3)
c=np.ones((W,W,3),'f4')*np.array((.60,.545,.40)); c=mix(c,f(B)*.95,(.17,.20,.10)); c=mix(c,f(A)*.95,(.052,.092,.050)); c=mix(c,f(G),(.36,.13,.085)); c*=(.74+.32*weave+.12*fine)[...,None]; save('r_moq.jpg',c); nrm('r_moq_n.png',weave*.8+f(A)*1.6,1.)
# --- silk cushion: pale sprigs in a net of ribbon
A=canvas(); G=canvas()
for i in range(-1,5):
    for j in range(-1,9):
        X=i*256+(j%2)*128; Y=j*128; [cv2.fillPoly(A,[leafp(X,Y,40,12,k*1.257)],255,cv2.LINE_AA,3) for k in range(5)]; [cv2.line(G,(X-128,Y),(X,Y+s*128),255,9,cv2.LINE_AA) for s in(1,-1)]; [cv2.line(G,(X+128,Y),(X,Y+s*128),255,9,cv2.LINE_AA) for s in(1,-1)]
c=np.ones((W,W,3),'f4')*np.array((.33,.33,.19)); c=mix(c,f(G)*.8,(.62,.56,.40)); c=mix(c,f(A),(.70,.66,.52)); save('r_silk.jpg',c*(.85+.2*weave)[...,None])
# --- gilt ornament strip for ceiling borders: alpha, 1 ft tile along u
im=np.zeros((256,1024),'u1')
for i in range(-1,9):
    X=i*128; s=1 if i%2 else -1; P=spiralp(X+64,128,58,0 if s>0 else 3.14,s,1.2); P[:,1]=(P[:,1]-128*8)*1.5+128*8; cv2.polylines(im,[P],False,255,13,cv2.LINE_AA,3); [cv2.fillPoly(im,[leafp(X+q,128+s*w,62,15,an)],255,cv2.LINE_AA,3) for q,w,an in((0,60,-s*.9),(40,-70,s*.6),(90,50,-s*.2))]; cv2.circle(im,(X,128),17,255,-1,cv2.LINE_AA)
h=cv2.GaussianBlur(f(im),(0,0),5); sh=np.clip(.62+(np.roll(h,4,0)-np.roll(h,-4,0))*1.1,.2,1.2); rgb=np.array((.62,.43,.19))*sh[...,None]; cv2.imwrite('tex/r_orn.png',np.dstack([(np.clip(rgb,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],np.where(im>110,255,0).astype('u1')]))
# --- book spines: 4 ft x 1 shelf
im=Image.new('RGB',(1024,256),(12,8,6)); d=ImageDraw.Draw(im); x=0
while x<1024:
    w=int(rg_.integers(15,34)); hh=int(rg_.integers(18,58)); k=[(92,34,24),(46,58,36),(118,78,44),(34,38,62),(138,104,66),(70,28,30)][rg_.integers(0,6)]
    n=1 if rg_.random()<.4 else int(rg_.integers(3,8))
    for j in range(n):
        if x>1024: break
        d.rectangle((x,hh,x+w-2,256),fill=k); [d.line((x+2,q,x+w-4,q),fill=(196,158,84),width=2) for q in(hh+14,hh+22,hh+86,232)]; d.rectangle((x+3,hh+34,x+w-5,hh+62),fill=tuple(v//2 for v in k)); x+=w
im.save('tex/r_books.jpg',quality=92)
# --- gymnasium floor: pale sheet with small dark diamonds, 2.6 ft tile with 2 x 2
c=np.array((.60,.545,.43))*(.93+.09*fbm(W,W,5,5,5,60)+.03*fine)[...,None]
for i in range(3):
    for j in range(3):
        d_=np.abs(xx-i*512)+np.abs(yy-j*512); c=mix(c,np.clip((66-d_)/3,0,1)*.95,(.10,.055,.040))
save('r_gymf.jpg',c)
# --- palm court floor: big squares, 3.4 ft tile
q=((xx//512+yy//512)%2); a=fbm(W,W,6,6,6,61); v=np.exp(-np.abs(a-.5)*30); c=np.where(q[...,None]>0,np.array((.46,.40,.295))*(.92+.12*a)[...,None],np.array((.115,.055,.036))*(.75+.4*a)[...,None]+.02*v[...,None]); ed=np.minimum(np.minimum(xx%512,511-xx%512),np.minimum(yy%512,511-yy%512)); c*=(.55+.45*np.clip(ed/3,0,1))[...,None]; save('r_chk.jpg',c)
# --- wicker: close weave, and an open lattice with holes. 1 ft tile
s=32; a=(xx%s)/s-.5; b=(yy%s)/s-.5; o=((xx//s+yy//s)%2); ov=np.where(o>0,np.sqrt(np.clip(1-(b*2)**2,0,1))*(.75+.25*np.cos(a*3.1)),np.sqrt(np.clip(1-(a*2)**2,0,1))*(.75+.25*np.cos(b*3.1)))
save('r_wick.jpg',np.array((.74,.725,.66))*(.30+.72*ov+.04*fine)[...,None]); nrm('r_wick_n.png',ov*3.4,1.)
A=np.zeros((512,512),'u1')
for k in range(-8,17): [cv2.line(A,(k*64,0),(k*64+s_*512,512),255,17,cv2.LINE_AA) for s_ in(1,-1)]
[cv2.line(A,(0,q_),(512,q_),255,17,cv2.LINE_AA) for q_ in(0,128,256,384,512)]
hh=cv2.GaussianBlur(f(A),(0,0),4); r3=np.array((.74,.725,.66))*(.45+.6*hh)[...,None]; cv2.imwrite('tex/r_open.png',np.dstack([(np.clip(r3,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],np.where(A>110,255,0).astype('u1')]))
# --- ivy: four leaves on a sheet
S=512; T=np.zeros((S,S,3),'f4'); AL=np.zeros((S,S),'u1')
for i,(k,rib) in enumerate((((.045,.105,.030),(.20,.27,.13)),((.075,.150,.040),(.24,.32,.15)),((.035,.080,.028),(.16,.22,.11)),((.115,.175,.055),(.30,.36,.18)))):
    ox,oy=(i%2)*256+128,(i//2)*256+240; m=np.zeros((S,S),'u1'); P=[]
    for t in np.linspace(0,1,81): an=-math.pi/2+(t-.5)*4.6; l=abs(math.cos((t-.5)*4.6*1.30))**.75; r=(62+58*l)*(1-.22*abs(t-.5)*2); P.append((ox+r*math.cos(an)*.98,oy-104+r*math.sin(an)*.95))
    P.append((ox,oy-70)); cv2.fillPoly(m,[np.int32(np.array(P)*8)],255,cv2.LINE_AA,3); v=np.zeros((S,S),'u1'); [cv2.line(v,(ox,oy-74),(int(ox+96*math.cos(-math.pi/2+a)),int(oy-104+96*math.sin(-math.pi/2+a))),255,3,cv2.LINE_AA) for a in(0,1.18,-1.18,2.1,-2.1)]; cv2.line(m,(ox,oy-80),(ox,oy+8),255,6)
    cc=np.ones((S,S,3),'f4')*np.array(k)*(.75+.5*fbm(S,S,8,8,4,70+i))[...,None]; cc=mix(cc,f(v)*.6,rib); T=np.where(m[...,None]>0,cc,T); AL=np.maximum(AL,m)
bl=cv2.dilate(T.astype('f4'),np.ones((9,9))); T=np.where(AL[...,None]>0,T,bl); cv2.imwrite('tex/r_ivy.png',np.dstack([(np.clip(T,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],np.where(AL>120,255,0).astype('u1')]))
# --- palm frond: alpha, stem along u
A=np.zeros((256,1024),'u1'); cv2.line(A,(0,128),(1010,128),255,7,cv2.LINE_AA)
for q in np.linspace(120,985,34):
    for s_ in(1,-1): cv2.fillPoly(A,[leafp(q,128,170*(1-.45*abs(q/1000-.45)),9,s_*(.86-.25*q/1000))],255,cv2.LINE_AA,3)
kk=np.array((.075,.145,.045))*(.7+.6*cv2.resize(fbm(W,W,3,20,4,80),(1024,256)))[...,None]; cv2.imwrite('tex/r_frond.png',np.dstack([(np.clip(kk,0,1)**(1/2.2)*255).astype('u1')[:,:,::-1],np.where(A>110,255,0).astype('u1')]))
# --- window lights: leaded obscured glass, lit from behind
a=fbm(W,W,10,10,5,90); c=np.array((.80,.86,.80))*(.80+.22*a)[...,None]; ld=((xx%128)<5)|((yy%170)<5); c[ld]*=.16; save('r_lead.jpg',c)
B1='/System/Library/Fonts/Supplemental/'; F=lambda n,s_:ImageFont.truetype(B1+n,s_)
# --- cycle dial
i=Image.new('RGB',(1024,1024),(226,220,202)); d=ImageDraw.Draw(i); d.ellipse((14,14,1010,1010),fill=(236,232,216),outline=(24,20,16),width=12); 
for k in range(100): a=k/100*6.283-1.571; r0=440 if k%5 else 408; d.line([(512+r0*math.cos(a),512+r0*math.sin(a)),(512+470*math.cos(a),512+470*math.sin(a))],fill=(20,18,16),width=4 if k%5 else 8)
for k in range(0,440,40): a=k/440*6.283-1.571; d.text((512+350*math.cos(a),512+350*math.sin(a)),str(k or 440),font=F('Georgia Bold.ttf',50),fill=(20,18,16),anchor='mm')
d.text((512,700),'YARDS',font=F('Georgia Bold.ttf',56),fill=(20,18,16),anchor='mm'); i.save('tex/r_dial.jpg',quality=92)
import glob; T=[cv2.resize(cv2.imread(f_)[:,:,:3] if cv2.imread(f_).ndim==3 else cv2.imread(f_),(420,420)) for f_ in('tex/r_oak.jpg','tex/r_oakd.jpg','tex/r_rug.jpg','tex/r_moq.jpg','tex/r_silk.jpg','tex/r_books.jpg','tex/r_gymf.jpg','tex/r_chk.jpg','tex/r_wick.jpg','tex/r_open.png','tex/r_ivy.png','tex/r_orn.png')]; cv2.imwrite('out/tx.jpg',np.vstack([np.hstack(T[k:k+6]) for k in(0,6)]))
