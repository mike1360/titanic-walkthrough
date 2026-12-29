"""The covers of the couches and folding chairs in the cooling room, drawn again on 25 December from an enlargement of the photograph of Titanic's own room (Commons, SFA022806845).
tb_val.jpg   valance along the long side: almond eye, leafy rosette, rosette; one unit is 1.83 ft long and .36 ft high. tb_vale.jpg: the foot end, 1.68 ft: eye, rosette, rosette, eye
tb_crail.jpg rail under it: two rows of small pale lozenges in dark wood (.5 x .15 ft). tb_cleg.jpg: a leg, .22 x .92 ft: dark, with a saw-toothed pale line down both edges
tb_ctop.jpg  top of a couch, 1.93 x 7.7 ft from the foot to the back of the roll. tb_drape.jpg: curtains of the dressing rooms
tb_canvas.jpg canvas of the chairs, 1.58 x 4 ft: a double line with four pairs of tabs on the long sides and one on the short, knotted corners.
tb_dado.jpg  carved panel of the dado, .80 x 1.15 ft, as on the pier
What the photograph shows is the drawing and which parts are light and dark. The colours are not known: cream and red-brown are ours."""
import os,cv2,numpy as np
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tex/'); S=4; pi=np.pi; rng=np.random.default_rng(11)
CREAM,DARK,WOOD,PALE=[np.array(c,'f4') for c in((222,208,176),(84,34,28),(62,34,20),(226,216,188))]
class C:   # ink on a ground, feet, y up
    def __init__(s,w,h,k): s.w,s.h,s.k=w,h,k*S; s.a=np.zeros((int(round(h*s.k)),int(round(w*s.k))),'u1')
    def p(s,q): q=np.asarray(q,float); return np.c_[q[:,0]*s.k,(s.h-q[:,1])*s.k]
    def fill(s,q,v=255,wrap=True):
        for d in((-s.w,0,s.w) if wrap else (0,)): cv2.fillPoly(s.a,[np.int32(np.round((s.p(q)+[d*s.k,0])*16))],v,cv2.LINE_AA,4)
    def line(s,q,t,v=255,close=False,wrap=True):
        for d in((-s.w,0,s.w) if wrap else (0,)): cv2.polylines(s.a,[np.int32(np.round((s.p(q)+[d*s.k,0])*16))],close,v,max(1,int(t*s.k)),cv2.LINE_AA,4)
    def out(s): return cv2.resize(cv2.GaussianBlur(s.a,(0,0),1.8),(s.a.shape[1]//S,s.a.shape[0]//S),interpolation=cv2.INTER_AREA).astype('f4')/255
def ell(x,y,a,b,n=40,t0=0.,t1=2*pi): t=np.linspace(t0,t1,n); return np.c_[x+a*np.cos(t),y+b*np.sin(t)]
def almond(x,y,a,b,n=24): t=np.linspace(-1,1,n); u=b*(1-t*t)**.85; return np.r_[np.c_[x+a*t,y+u],np.c_[x+a*t[::-1],y-u[::-1]]]
def leaf(x,y,ang,l,w,n=14): t=np.linspace(0,1,n); u=w*np.sin(pi*t)**.8*(1-.25*t); q=np.r_[np.c_[t*l,u],np.c_[t[::-1]*l,-u[::-1]]]; c,s=np.cos(ang),np.sin(ang); return q@np.array([[c,s],[-s,c]])+[x,y]
def eye(c,x,y,a=.205,b=.135):
    c.fill(almond(x,y,a,b)); c.fill(ell(x,y,.075,.098),0); c.fill(ell(x,y,.022,.030))
def rosette(c,x,y,r=.072):
    c.line(ell(x,y,r,r*1.12),.028,close=True); [c.fill(leaf(x+np.cos(t)*r*.8,y+np.sin(t)*r*.9,t,.062,.030)) for t in(pi*.27,pi*.73,-pi*.27,-pi*.73)]; c.fill(ell(x,y,.018,.022))
    for s in(-1,1): X=x+s*.150; [c.fill(leaf(X-s*.012,y,t if s>0 else pi-t,.058,.024)) for t in(0,1.15,-1.15,pi-.55,pi+.55)]
def edges(c,xs):   # thin line under the binding at the top, small dashes between the figures
    c.fill([(-.1,.326),(c.w+.1,.326),(c.w+.1,.338),(-.1,.338)]); c.fill([(-.1,.014),(c.w+.1,.014),(c.w+.1,.022),(-.1,.022)]); [c.fill(ell(x+d,y,.022,.009)) for x in xs for d in(-.05,.05) for y in(.292,.055)]
def cloth(ink,g,k,seed,rib=5):
    h,w=ink.shape; r=np.random.default_rng(seed); n=cv2.GaussianBlur(r.normal(0,1,(h,w)).astype('f4'),(0,0),1.1); n/=n.std(); b=cv2.GaussianBlur(np.pad(r.normal(0,1,(h,w)).astype('f4'),90,mode='wrap'),(0,0),28)[90:-90,90:-90]; b/=b.std()+1e-6; yy,xx=np.mgrid[0:h,0:w]; wv=np.sin(xx*2*pi/rib)*np.sin(yy*2*pi/rib)
    a=g*(1-ink[...,None])+k*ink[...,None]; return np.clip(a*(1+.035*n+.03*wv+.022*b)[...,None],0,255)
def save(n,a): cv2.imwrite(T+n,cv2.cvtColor(a.astype('u1'),cv2.COLOR_RGB2BGR),[1,93])
c=C(1.83,.36,560); eye(c,.23,.18); rosette(c,.75,.18); rosette(c,1.50,.18); edges(c,(.50,1.125,1.745)); save('tb_val.jpg',cloth(c.out(),CREAM,DARK,3))
c=C(1.68,.36,560); eye(c,.225,.18,.18); rosette(c,.60,.18,.062); rosette(c,1.08,.18,.062); eye(c,1.455,.18,.18); edges(c,(.40,.84,1.28)); save('tb_vale.jpg',cloth(c.out(),CREAM,DARK,4))
c=C(.5,.15,1024); [c.fill([(x-.026,y),(x,y+.026),(x+.026,y),(x,y-.026)]) for j,y in enumerate((.052,.098)) for x in np.arange(8)*.0625+(.03125 if j else 0)]; [c.fill(ell(x,y,.008,.008),0) for j,y in enumerate((.052,.098)) for x in np.arange(8)*.0625+(.03125 if j else 0)]; [c.fill([(-.1,a),(.6,a),(.6,a+.006),(-.1,a+.006)]) for a in(.012,.132)]; k=c.out(); save('tb_crail.jpg',WOOD*(1-k[...,None])+PALE*k[...,None])
c=C(.22,.92,512); q=lambda s:[(.11+s*(.098-(.014 if i%2 else 0)),i*.0230) for i in range(41)]; [c.line(q(s),.011,wrap=False) for s in(-1,1)]; k=c.out(); g=np.ones(k.shape+(3,),'f4')*WOOD; n=cv2.GaussianBlur(rng.normal(0,1,k.shape).astype('f4'),(0,0),sigmaX=1.6,sigmaY=26); g*=(1+.10*n/n.std())[...,None]; save('tb_cleg.jpg',np.clip(g*(1-k[...,None])+PALE*k[...,None],0,255))
W,H=1.58,4.; c=C(W,H,256); e,g_=.125,.056
for a in(e,e+g_): c.line([(a,a),(W-a,a),(W-a,H-a),(a,H-a)],.025,close=True,wrap=False)
c.line([(.02,.0),(.02,H)],.014,wrap=False); c.line([(W-.02,.0),(W-.02,H)],.014,wrap=False); m=e+g_/2
def tab(x,y,vert,l=.25,b=.066):   # two halves, one each side of the double line, a little shifted against each other
    for s in(-1,1):
        t=np.linspace(0,pi,16); u,v=-np.cos(t)*l/2+s*.035,s*(g_/2+.006+np.sin(t)**.55*b); c.fill(np.c_[x+(v if vert else u),y+(u if vert else v)],wrap=False)
for x in(m,W-m): [tab(x,y,True) for y in(.78,1.60,2.40,3.22)]
for y in(m,H-m): tab(W/2,y,False)
for x,sx in((m,1),(W-m,-1)):
    for y,sy in((m,1),(H-m,-1)):
        for dx,dy in((0,0),(.066,.066),(.150,0),(0,.150),(-.055,-.055)): X,Y,r=x+sx*dx*1.12,y+sy*dy*1.12,.043; c.fill([(X-r,Y-r),(X+r,Y-r),(X+r,Y+r),(X-r,Y+r)],0,wrap=False); c.line([(X-r,Y-r),(X+r,Y-r),(X+r,Y+r),(X-r,Y+r)],.020,close=True,wrap=False)
save('tb_canvas.jpg',cloth(c.out(),np.array((214,203,172),'f4'),np.array((66,38,26),'f4'),6,4))
# ---- top of the couches, one drawing for the whole cloth: 1.93 ft across, 7.7 ft from the foot over the raised end to the back of the roll. Port couches leave out 1.01 ft of the plain part (rooms/baths.py)
# seen in the photograph: plain dark field; pale border as light as the valance, .15 ft broad on the seat with a hair line in it, set in from a pale edge cord by a dark line; one pair of tabs on each long side .9 ft from the foot, two pairs along the foot; knotted corners; on the raised end two thin lines with two pairs of tabs along the top. Ours: the red-brown and the cream, the exact knots
FIELD,CORD=np.array((131,74,55),'f4'),.022   # as dark against the pale border as in the photograph, seen as a plate of 1912 saw it (nearly blind to red); the hue is a guess

W,H=1.93,7.7; c=C(W,H,256); a,b,f0,f1,Y1,g2=.085,.232,.135,.30,5.35,.05
def lobe(c,x,y,vert,s,l=.26,d=.095):   # half round tab that grows from (x,y) to the side s
    t=np.linspace(0,pi,18); u,v=-np.cos(t)*l/2,s*(np.sin(t)**.55*d-.01); c.fill(np.c_[x+(v if vert else u),y+(u if vert else v)],wrap=False)
B4=lambda p,q,r,t,v=255:c.fill([(p,q),(r,q),(r,t),(p,t)],v,wrap=False)
for x0,x1 in((a,b),(W-b,W-a)): B4(x0,f0,x1,Y1)
B4(a,f0,W-a,f1)
for x in((a+b)/2,W-(a+b)/2): B4(x-.008,f1-.05,x+.008,Y1,0)   # hair line
B4((a+b)/2,(f0+f1)/2-.008,W-(a+b)/2,(f0+f1)/2+.008,0)
for x_,s in((a,1),(W-a,-1)): lobe(c,x_+s*(b-a),.90,True,s); lobe(c,x_,.86,True,-s,d=.078)
for t in(-.17,.17): lobe(c,W/2+t+.03,f1,False,1); lobe(c,W/2+t-.03,f0,False,-1,d=.10)
E_=.193; T_=6.70   # raised end
for q in(-g2/2-.047,g2/2): [B4(E_+q if s>0 else W-E_-q-.047,Y1-.02,E_+q+.047 if s>0 else W-E_-q,T_,255) for s in(1,-1)]; B4(E_,T_+q,W-E_,T_+q+.047)
for t in(-.20,.18): lobe(c,W/2+t-.06,T_+g2/2+.045,False,1,d=.066); lobe(c,W/2+t+.06,T_-g2/2-.045,False,-1,d=.075)
def knot(c,x,y,sx,sy,k,r,w):
    for dx,dy in((0,0),(.066,.066),(.150,0),(0,.150),(-.055,-.055)):
        X,Y=x+sx*dx*k,y+sy*dy*k; c.fill([(X-r,Y-r),(X+r,Y-r),(X+r,Y+r),(X-r,Y+r)],0,wrap=False); c.line([(X-r,Y-r),(X+r,Y-r),(X+r,Y+r),(X-r,Y+r)],w,close=True,wrap=False)
for x,sx in(((a+b)/2,1),(W-(a+b)/2,-1)): knot(c,x,(f0+f1)/2,sx,1,1.25,.054,.030)
for x,sx in((E_,1),(W-E_,-1)): knot(c,x,T_,sx,-1,1.15,.045,.024)
save('tb_ctop.jpg',cloth(c.out(),FIELD,CREAM,8,4))
# curtains of the dressing rooms, one unit 1 ft wide and .644 ft high: a pale cord on the upright edge, a half round tab beside it (photograph). Colour ours
c=C(1.,.644,512); [(B4(x0,-.1,x1,.8),lobe(c,x,.322,True,s,.21,.10)) for x0,x1,x,s in((-.1,.042,.040,1),(.958,1.1,.960,-1))]; save('tb_drape.jpg',cloth(c.out(),np.array((112,46,39),'f4'),CREAM,9,4))
# panel of the dado under the tiles of the pier, .80 x 1.15 ft, from the photograph after straightening it: raised pale fields between flat straps that cross above and below. The same above and below, left and right
F_=[[(.072,.268),(.072,-.268),(-.072,-.268),(-.072,.268)]]; L_=[[(.145,.312),(.145,-.312)],[(-.145,.312),(-.145,-.312)],[(-.145,.312),(.145,.312)],[(-.145,-.312),(.145,-.312)]]
for sx in(1,-1):
    F_+=[[(sx*x,y) for x,y in((.283,.222),(.345,.165),(.345,-.165),(.283,-.222),(.221,-.165),(.221,.165))]]
    for sy in(1,-1):
        m=lambda *q:[(sx*x,sy*y) for x,y in q]
        F_+=[m((.348,.535),(.195,.545),(.13,.487),(.28,.337),(.352,.408)),m((0,.425),(.045,.470),(0,.515)),m((.088,.427),(.157,.358),(.020,.358)),m((.186,.328),(.186,.208),(.246,.268)),m((.396,.322),(.396,.223),(.345,.2725))]
        L_+=[m((0,.565),(.42,.145)),m((.15,.13),(.42,.40)),m((0,.375),(.21,.585))]
def soft(q,r=2.5): a=C(.80,1.15,1000); [q(a,[(x+.40,y+.575) for x,y in p]) for p in(F_ if r else L_)]; return a.out()
fi=soft(lambda a,p:a.fill(p,wrap=False)); st=soft(lambda a,p:a.line(p,.050,wrap=False),0)
import tex_baths as B
dt=cv2.distanceTransform((fi>.5).astype('u1'),cv2.DIST_L2,5); bev=np.clip(dt/13,0,1); H_=np.maximum(.42*st*(1-fi),bev*(.45+.55*fi)); h_,w_=fi.shape
big,bf=B.grain(2048,2048,91,(172,116,68),(130,82,44)); lo,_=B.grain(w_,h_,92,(84,49,27),(58,33,17)); fi3,st3=fi[...,None],(st*(1-fi))[...,None]
def turned(a):   # grain along the piece: the wood runs at a degrees
    M=cv2.getRotationMatrix2D((1024,1024),a,1); return [cv2.warpAffine(x.astype('f4'),M,(2048,2048),borderMode=cv2.BORDER_REFLECT)[1024-h_//2:1024-h_//2+h_,1024-w_//2:1024-w_//2+w_] for x in(big,bf)]
g,f=turned(90); L_h=L_[2:4]
for a,t in((0,lambda p:p in L_h),(45,lambda p:p not in L_[:4] and (p[1][0]-p[0][0])*(p[1][1]-p[0][1])>0),(-45,lambda p:p not in L_[:4] and (p[1][0]-p[0][0])*(p[1][1]-p[0][1])<0)):
    c_=C(.80,1.15,1000); [c_.line([(x+.40,y+.575) for x,y in p],.050,wrap=False) for p in L_ if t(p)]; m_=(c_.out()*(1-fi)>.5); G_,F2=turned(a); g=np.where(m_[...,None],G_,g); f=np.where(m_,F2,f)
B.save('tb_dado.jpg',(lo*(1-st3)+g*.66*st3)*(1-fi3)+g*(.90+.16*bev[...,None])*fi3,91); B.nrm('tb_dado_n.png',H_*16+f*.4,.42)
print('drawn')
