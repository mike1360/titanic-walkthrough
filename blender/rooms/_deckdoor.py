"""The outer doors of the officers' house, one to starboard and one to port. Everything here is measured in the photograph of Captain Smith and Purser McElroy, 11 April 1912
(camera solved from the windows, research/rooms/officers.md): the starboard door stood open, folded forward to 168 degrees. Leaf 2.2 x 6.65 ft over a sill of about half a foot;
round light 1.2 ft over its dark rim, its middle 5.5 ft over the foot; two sunk panels with cut corners; knob 2.65 ft over the foot with a keyhole plate beside it."""
import math,numpy as np
from geo import *
import geo
pi=math.pi
SILL,HEAD,W,H=.56,7.24,2.20,6.65; T=.147   # doorway from sill to head; leaf width, height, thickness
OPEN={-1:(46.51,48.69),1:(49.42,51.60)}    # along the house, to port and starboard
ANGLE=168.4
def leaf(kit,F,m):
    """F(u,v,d): u from the hinge, v from the foot, d from the middle of the leaf; m: names of the materials paint, rim, brass, glass"""
    quad,grid,ring,poly,slab,box=(getattr(kit,n) for n in('quad','grid','ring','poly','slab','box')); p,rim,br,gl=m; cx,cz,r=W/2,5.48,.515; n=32; t=T/2
    B=(cx-.80,cx+.80,cz-.80,cz+.80)   # square round the light; the rest of the leaf is laid out in small fields, or the light at its corners would draw wedges over it
    def edge(a):
        c,s=math.cos(a),math.sin(a); q=min((B[1]-cx if c>0 else B[0]-cx)/c if abs(c)>1e-6 else 99,(B[3]-cz if s>0 else B[2]-cz)/s if abs(s)>1e-6 else 99); return cx+q*c,cz+q*s
    near=lambda a,f:tuple((1-f)*i+f*j for i,j in zip((cx+r*math.cos(a),cz+r*math.sin(a)),edge(a))); cuts=lambda V:[a+(b-a)*k/max(1,round((b-a)/.3)) for a,b in zip(V,V[1:]) for k in range(max(1,round((b-a)/.3)))]+[V[-1]]; US,VS=cuts([0,B[0],B[1],W]),cuts([0,B[2],B[3],H])
    A=sorted([2*pi*k/n for k in range(n)]+[math.atan2(z-cz,x-cx)%(2*pi) for x in B[:2] for z in B[2:]]); A.append(A[0]+2*pi); K=[(cx+r*math.cos(a),cz+r*math.sin(a)) for a in np.linspace(0,2*pi,n+1)]
    turn=lambda mt,G,u,v,prof,seg=16:grid(mt,[[G(u+q*math.cos(a),v+q*math.sin(a),d) for q,d in prof] for a in np.linspace(0,2*pi,seg+1)],[[(k*.05,a/6.3) for k in range(len(prof))] for a in np.linspace(0,2*pi,seg+1)])
    for s in(1,-1):
        G=lambda u,v,d,s=s:F(u,v,s*(t+d))
        for a,b in zip(A,A[1:]):
            if b-a>1e-6: [quad(p,[G(*near(a,f),0),G(*near(a,g),0),G(*near(b,g),0),G(*near(b,f),0)],[(0,0)]*4) for f,g in((0,.4),(.4,1))]
        [quad(p,[G(u0,v0,0),G(u1,v0,0),G(u1,v1,0),G(u0,v1,0)],[(0,0)]*4) for u0,u1 in zip(US,US[1:]) for v0,v1 in zip(VS,VS[1:]) if not(B[0]-.01<u0 and u1<B[1]+.01 and B[2]-.01<v0 and v1<B[3]+.01)]
        def cut(a,b,c,e,k=.10): return [(a,c),(b,c),(b,e-k*.55),(b-k*.45,e-k*.1),(b-k*1.5,e),(a+k*1.5,e),(a+k*.45,e-k*.1),(a,e-k*.55)]   # upper corners cut, lower ones square
        for c,e in((.50,2.24),(3.08,6.27)): ring(p,G,cut(.40,W-.40,c,e),[(0,0),(.012,.017),(.036,.017),(.052,-.004)])
        turn(rim,G,cx,cz,[(r+.085,0),(r+.085,.028),(r+.065,.048),(r+.012,.048),(r-.018,.018),(r-.018,-t)],n); poly(gl,G,[(cx+(r-.012)*math.cos(a),cz+(r-.012)*math.sin(a)) for a in np.linspace(0,2*pi,n+1)[:-1]],-t+.012)
        k=W-.275; turn(br,G,k,2.65,[(.075,0),(.075,.018),(.03,.03),(.028,.13),(.075,.16),(.088,.20),(.066,.245),(0,.26)],14); slab(br,G,W-.215,W-.135,2.53,2.77,0,.018)
    grid(p,[[F(u,v,d) for d in(-t,t)] for u,v in((0,0),(W,0),(W,H),(0,H),(0,0))],[[(0,0)]*2]*5)
    for v in(.55,3.0,5.75): turn(br,lambda u,w,d,v=v:F(-.03+u,v+d,t*.6+w),0,0,[(0,0),(.05,0),(.05,.34),(0,.34)],8)   # hinges
