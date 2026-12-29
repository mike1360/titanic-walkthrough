from sidelights import sidelights,height
import re
"""Turns the traced deck plans into finished sections for deckkit.py: clean outlines, walls with their doors and portholes, lamps, and furniture set out room by room.
Plain Python with shapely and numpy (not Blender's). decks.py [section or deck ...] writes plans/build/<section>.json, web decks.json, and a picture of each in out/build_<section>.jpg"""
import json,math,os,sys,glob
import numpy as np
from shapely.geometry import Polygon,LineString,Point,box as Box,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
H=os.path.dirname(os.path.abspath(__file__)); PL=H+'/plans/'
BO=os.environ.get('PLANS_OUT') or PL+'build'   # where the finished sections go
DEPTH=dict(BOAT=0.,A=9.5,B=18.5,C=27.5,D=38.,E=47.,F=55.5,G=63.5,O=71.,T=79.); ORDER='BOAT A B C D E F G O T'.split(); UP=dict(zip(ORDER[1:],ORDER))
SPACE={'BOAT':'boatdeck','O':'orlop','T':'tank',**{d:'deck'+d for d in 'ABCDEFG'}}
rise=lambda d:DEPTH[d]-DEPTH[UP[d]] if d in UP else 9.
from deckkinds import KIND,kind,DOORH
import deckrooms,deckrooms_aft,stairlamps,passlamps
PERIOD=json.load(open(os.path.dirname(os.path.abspath(__file__))+'/plans/period.json'))   # the thirty-three decorated staterooms
# ---------- clean outlines
FLOORS={'deckF2':[(6030061,(-9.3,108.32,-7.4,110.49))]}   # pieces of floor that the tracing leaves out: room, box
def ang(p,q): return math.atan2(q[1]-p[1],q[0]-p[0])
def tidy(P,jog=.62,cham=1.35):
    """drop the little chamfers and steps the tracing leaves, square up what is nearly square"""
    P=[tuple(map(float,p)) for p in P]; P=[p for i,p in enumerate(P) if math.dist(p,P[i-1])>.02]
    def axis(a,b):
        dx,dy=abs(a[0]-b[0]),abs(a[1]-b[1]); return 'h' if dy<=.12*dx else 'v' if dx<=.12*dy else None
    for _ in range(60):
        n=len(P); done=True
        if n<=4: break
        for i in range(n):
            a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]; l=math.dist(b,c); k0,k1,k2=axis(a,b),axis(b,c),axis(c,d)
            if k1 is None and l<cham and k0 and k2 and k0!=k2:   # a cut corner: put the corner back
                q=(b[0],c[1]) if k0=='v' else (c[0],b[1]); P[i]=q; P.pop((i+1)%n); done=False; break
            if l<jog and k0 and k0==k2:   # a small step between two parallel runs: one line
                la,lc=math.dist(a,b),math.dist(c,d); j=1 if k0=='h' else 0; m=(b[j]*la+c[j]*lc)/(la+lc); f=lambda p:(p[0],m) if j else (m,p[1])
                P[i-1]=f(a); P[(i+2)%n]=f(d); [P.pop(q) for q in sorted((i,(i+1)%n),reverse=True)]; done=False; break
        if done: break
    n=len(P)
    for i in range(n):   # walls a hair off true
        a,b=P[i],P[(i+1)%n]; k=axis(a,b)
        if k=='h' and 0<abs(a[1]-b[1])<.35: m=(a[1]+b[1])/2; P[i]=(a[0],m); P[(i+1)%n]=(b[0],m)
        if k=='v' and 0<abs(a[0]-b[0])<.35: m=(a[0]+b[0])/2; P[i]=(m,a[1]); P[(i+1)%n]=(m,b[1])
    i=0
    while len(P)>3 and i<len(P):   # points along a straight wall
        a,b,c=P[i-1],P[i],P[(i+1)%len(P)]; t=abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/max(math.dist(a,c),1e-6)
        if t<.10 or math.dist(a,b)<.05: P.pop(i); i=max(i-1,0)
        else: i+=1
    return P
def ccw(P): return P if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))>0 else P[::-1]
def poly(P,holes=()): q=Polygon(P,holes); return q if q.is_valid else q.buffer(0)
def biggest(g): return max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') and len(g.geoms) else g
def ring(q): return ccw([tuple(p) for p in list(q.coords)[:-1]])
# ---------- one deck
class Room:
    def __init__(s,i,k,n,g): s.i,s.k,s.n,s.g=i,k,n,g; s.doors=[]; s.K=kind(k); s.put=[]; s.lamps=[]; s.ports=[]; s.cab=s.name=s.furn=None; s.wells=[]; s.ups=[]
    def edges(s):
        """walls as (A,B) with the room on the left, outline first and then the holes"""
        P=ring(s.g.exterior); out=[(P[i],P[(i+1)%len(P)]) for i in range(len(P))]
        for h in s.g.interiors: Q=ring(h)[::-1]; out+=[(Q[i],Q[(i+1)%len(Q)]) for i in range(len(Q))]
        return [e for e in out if math.dist(*e)>.03]
def load(d):
    J=json.load(open(f'{PL}{d}.json')); E=json.load(open(f'{PL}edits/{d}.json')) if os.path.exists(f'{PL}edits/{d}.json') else {}; gone=set(E.get('remove',[])); drop={tuple(sorted(x)) for x in E.get('drop_doors',[])}
    J['rooms']=[r for r in J['rooms'] if r['id'] not in gone]+[dict(holes=[],n='',**{k:v for k,v in r.items() if k not in('holes','n')}) if 'holes' not in r else r for r in E.get('add',[])]
    for q in J['rooms']:
        if str(q['id']) in E.get('shape',{}): q['p'],q['holes']=E['shape'][str(q['id'])],[]
    J['doors']=[q for q in J['doors'] if q['a'] not in gone and q['b'] not in gone and tuple(sorted((q['a'],q['b']))) not in drop]+E.get('doors',[]); CAB=json.load(open(PL+'cabins.json')).get(d,{}) if not E.get('cabins') else {**json.load(open(PL+'cabins.json')).get(d,{}),**E['cabins']}
    PO=json.load(open(PL+'ports.json')).get(d,{}); PO.update(E.get('windows',{})); return J,CAB,PO,E.get('names',{}),E
# four lockers stand in the corners of the boiler casings on F Deck (L R on the plate) and open on the third class dining saloon: the boiler rooms leave them out of the floor they claim
CORNERS={('F','boiler3'):unary_union([Box(-20.1,-88.4,-11.0,-79.5),Box(11.9,-88.4,20.9,-79.5)]),('F','boiler2'):unary_union([Box(-20.1,-144.0,-10.9,-135.4),Box(12.4,-144.0,20.9,-135.4)])}
def claims(d):
    out=[]; por=[]
    for f in sorted(glob.glob(PL+'rooms/*.json'))+[PL+'old_rooms.json']:
        if not os.path.exists(f): continue
        for J in (lambda j:j if isinstance(j,list) else [j])(json.load(open(f))):
            for c in J.get('claim',[]):
                if c['deck']==d: out.append((J['id'],unary_union([poly(p) for p in c['p']]).difference(CORNERS.get((d,J['id']),Polygon()))))
            for p in J.get('portals',[]):
                if p['to']==SPACE[d] or (p['to'][:-1]==SPACE[d] and p['to'][-1].isdigit()): por.append((J['id'],p))   # some rooms name the section, deckF2, others only the deck
    return out,por
def hull(d,R):
    """outer line of the ship on this deck: half breadth at y, from the rooms themselves"""
    U=unary_union([r.g.buffer(.6,join_style=2) for r in R]).buffer(-.55,join_style=2); return U
def deck(d):
    J,CAB,PO,NM,E=load(d); CL,POR=claims(d); R={}; TAKEN={}
    for r in J['rooms']:
        P=ccw(tidy(r['p'])); 
        if len(P)<3: continue
        g=biggest(poly(P,[tidy(h)[::-1] for h in r['holes'] if len(h)>2 and Polygon(h).area>1.5])); q=Room(r['id'],r['k'],'' if 'the plate' in r['n'] else r['n'],g); q.cab=CAB.get(str(r['id'])) or CAB.get(r['id']); q.name=NM.get(str(r['id'])); q.furn=E.get('furn',{}).get(str(r['id'])); R[r['id']]=q; per=PERIOD.get(f"{d}-{(q.cab or {}).get('n')}")
        if per: q.K=dict(q.K,st=per['st'],name=per['name']); q.per=per['set']
        no=re.sub(r'\D','',str((q.cab or {}).get('n') or q.n or ''))
        if d=='E' and q.k in('S2','S4') and no and 43<=int(no)<=88: q.K=dict(q.K,st='s_cabcar')     # sold as first or second class: carpet
    # named rooms take their floor first
    for who,c in CL:
        for i in list(R):
            r=R[i]; a=r.g.intersection(c).area
            if a<.02*r.g.area and a<4: continue
            g=r.g.difference(c.buffer(.3,join_style=2)); TAKEN.setdefault(getattr(r,'of',i),[]).append(who); L=[q for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>12 and not q.buffer(-.95).is_empty]; R.pop(i)
            if not r.K['corr']: L=sorted(L,key=lambda q:-q.area)[:1] if a<=.6*r.g.area else []
            for n,q in enumerate(sorted(L,key=lambda q:-q.area)):   # a hall can be left in several pieces round the great room
                m=Room(i if n==0 else 30000+(i%10000)*10+n+len(R)*1000000,r.k,r.n,Polygon(ccw(tidy(ring(q.exterior))),[tidy(list(h.coords)[:-1]) for h in q.interiors if Polygon(h).area>1.5])); m.cab,m.name,m.furn,m.of=r.cab,r.name,r.furn,getattr(r,'of',i); R[m.i]=m
    # nobody stands in anybody else: small rooms keep their outline, big ones give way
    L=sorted(R.values(),key=lambda r:r.g.area)
    for i,a in enumerate(L):
        for b in L[i+1:]:
            if a.g.bounds[0]>b.g.bounds[2]+.3 or b.g.bounds[0]>a.g.bounds[2]+.3 or a.g.bounds[1]>b.g.bounds[3]+.3 or b.g.bounds[1]>a.g.bounds[3]+.3: continue
            if a.g.distance(b.g)<.16:
                if b.g.contains(a.g.representative_point()) and not any(Polygon(h).contains(a.g.representative_point()) for h in b.g.interiors) and b.g.intersection(a.g).area>.9*a.g.area: g=b.g.difference(a.g.buffer(.25,join_style=2)); b.g=biggest(g); continue
                w=.17-a.g.distance(b.g) if a.g.intersection(b.g).area<.02 else .22; g=biggest(b.g.difference(a.g.buffer(max(w,.16),join_style=2)))
                if g.area>.8*b.g.area: b.g=Polygon(ccw(tidy(ring(g.exterior),.3,.4)),[list(h.coords)[:-1] for h in g.interiors if Polygon(h).area>1.5])
    return d,R,J['doors'],PO,POR,CL,E,TAKEN
def near(r,x,y,u,far=2.2):
    """the wall of r that a door at x,y with direction u stands in: (edge number, distance along it from A, gap)"""
    best=None
    for i,(A,B) in enumerate(r.edges()):
        l=math.dist(A,B); t=((B[0]-A[0])/l,(B[1]-A[1])/l)
        if abs(t[0]*u[0]+t[1]*u[1])<.93: continue
        s=(x-A[0])*t[0]+(y-A[1])*t[1]; k=abs(-(x-A[0])*t[1]+(y-A[1])*t[0]); o=max(0,-s,s-l)
        if k<far and o<1.6 and (best is None or k+o*2<best[3]): best=(i,s,k,k+o*2,l)
    return best
def facing(a,b,w=2.45,far=1.6):
    """a place for a door between two rooms that have none drawn: the longest pair of walls that face each other"""
    best=None
    for A,B in a.edges():
        l=math.dist(A,B)
        if l<w: continue
        t=((B[0]-A[0])/l,(B[1]-A[1])/l)
        for C,D in b.edges():
            m=math.dist(C,D); v=((D[0]-C[0])/m,(D[1]-C[1])/m)
            if t[0]*v[0]+t[1]*v[1]>-.97: continue
            k=(C[0]-A[0])*t[1]-(C[1]-A[1])*t[0]
            if not -.1<k<far: continue
            q=sorted(((p[0]-A[0])*t[0]+(p[1]-A[1])*t[1]) for p in(C,D)); lo,hi=max(0,q[0]),min(l,q[1])
            if hi-lo>w+.1 and (best is None or hi-lo>best[0]): best=(hi-lo,A,t,lo,hi,k)
    if not best: return None
    _,A,t,lo,hi,k=best; s=lo+w/2+.35 if hi-lo<9 else (lo+hi)/2; s=min(s,hi-w/2-.05); return dict(x=A[0]+t[0]*s+t[1]*k/2,y=A[1]+t[1]*s-t[0]*k/2,u=list(t),w=w,src='guess')
OUTWARD=[]
def tight(R,D):
    """The plates are read to about half a foot. In a cabin so narrow that berth and door get in each other's way, the door goes into the nearer corner and is as narrow as cabin doors were"""
    n=0
    for r in R.values():
        if r.k not in('T2','T4','T6','S2','S4') or len(r.doors)!=1 or r.furn: continue
        e,u,w,j=r.doors[0]
        if j<0 or D[j]['arch'] or D[j]['a'] is None or D[j]['b'] is None or w<2: continue
        (ax,ay),(bx,by)=r.edges()[e]; L=math.dist((ax,ay),(bx,by)); t=((bx-ax)/L,(by-ay)/L); q=[-t[1]*x+t[0]*y for x,y in r.g.exterior.coords]; dep=max(q)-min(q); B=2.3 if r.k[0]=='T' else 2.46
        if r.k[1:]!='2' and 5.7<L<8.8 and dep>5.2: c=L/2; w2=min(w,max(1.95,L-2*B-.2)); lim=1.7   # berths on both sides, the door between them
        elif L<=5.8: w2=min(w,2.1 if L>4.4 else 1.95); c=min((w2/2+.1,L-w2/2-.1),key=lambda q:abs(q-u)); lim=1.05   # one berth: the door beside it
        else: continue
        dl=c-u
        if L<w2+.2 or abs(dl)>lim: continue
        o=R[D[j]['b'] if D[j]['a']==r.i else D[j]['a']]; m=next((k for k,q in enumerate(o.doors) if q[3]==j),None)
        if m is None: continue
        e2,u2,_,_=o.doors[m]; (cx,cy),(dx,dy)=o.edges()[e2]; L2=math.dist((cx,cy),(dx,dy)); sg=t[0]*(dx-cx)/L2+t[1]*(dy-cy)/L2; v=u2+dl*sg
        if not w2/2+.04<v<L2-w2/2-.04 or any(k!=m and q[0]==e2 and abs(q[1]-v)<(q[2]+w2)/2+.1 for k,q in enumerate(o.doors)): continue
        r.doors[0]=type(r.doors[0])((e,c,w2,j)); o.doors[m]=type(o.doors[m])((e2,v,w2,j)); D[j]['w']=w2; n+=1
        for q in('pa','pb'): D[j][q]=type(D[j][q])((D[j][q][0]+t[0]*dl,D[j][q][1]+t[1]*dl))
    return n
def door_at(d,R,D,ED):
    """doors as White Star's plan of December 1911 prints them, a gap in the wall: {cabin number, or # and the room's number: [[x,y,width],...]}. The builder's plate has them up to three feet off"""
    T=ED.get('door_at',{}); out=[]
    for r in R.values():
        used=set()
        for x,y,w in T.get('#'+str(getattr(r,'of',r.i)),[])+(T.get(str(r.cab['n']),[]) if (r.cab or {}).get('n') else []):
            best=None
            for k,(e,u,_,j) in enumerate(r.doors):
                if j<0 or k in used or D[j]['a'] is None or D[j]['b'] is None: continue
                (ax,ay),(bx,by)=r.edges()[e]; L=math.dist((ax,ay),(bx,by)); t=((bx-ax)/L,(by-ay)/L); s=(x-ax)*t[0]+(y-ay)*t[1]; h=abs((y-ay)*t[0]-(x-ax)*t[1])
                if h<1.7 and abs(s-u)<7 and (best is None or abs(s-u)+2*h<best[0]): best=(abs(s-u)+2*h,k,t)
            if not best: out.append(((r.cab or {}).get('n') or r.i,'no door near',x,y)); continue
            _,k,t=best; j=r.doors[k][3]; used.add(k); o=R[D[j]['b'] if D[j]['a']==r.i else D[j]['a']]; m=next(z for z,q in enumerate(o.doors) if q[3]==j)
            if D[j].get('fix'): continue
            ea,eb=near(r,x,y,t,1.9),near(o,x,y,t,1.9)
            if not ea or not eb: out.append(((r.cab or {}).get('n') or r.i,'no wall there',x,y)); continue
            A,B=r.edges()[ea[0]]; C,E=o.edges()[eb[0]]; ta=((B[0]-A[0])/ea[4],(B[1]-A[1])/ea[4]); tb=((E[0]-C[0])/eb[4],(E[1]-C[1])/eb[4]); q=sorted((p[0]-A[0])*ta[0]+(p[1]-A[1])*ta[1] for p in(C,E)); lo,hi=max(0,q[0])+.06,min(ea[4],q[1])-.06; w=min(w,hi-lo)
            if w<1.45: out.append(((r.cab or {}).get('n') or r.i,'wall too short',x,y,round(w,2))); continue
            s=min(max(ea[1],lo+w/2),hi-w/2); pa=(A[0]+ta[0]*s,A[1]+ta[1]*s); v=(pa[0]-C[0])*tb[0]+(pa[1]-C[1])*tb[1]; pb=(C[0]+tb[0]*v,C[1]+tb[1]*v); r.doors[k]=(ea[0],s,w,j); o.doors[m]=(eb[0],v,w,j); q=D[j]; f=1 if q['a']==r.i else 0; q.update(w=w,fix=1,pa=list(pa if f else pb),pb=list(pb if f else pa)); f or q.update(ta=list(tb)); f and q.update(ta=list(ta))
        for k,(e,u,w,_) in enumerate(r.doors):   # two doors on one another
            for e2,u2,w2,_ in r.doors[:k]: e==e2 and abs(u-u2)<(w+w2)/2+.1 and out.append(((r.cab or {}).get('n') or r.i,'doors overlap',round(u,1),round(u2,1)))
    return out
def gaps(d,R,D,H_):
    """Where the furniture stands as White Star's plan of December 1911 prints it, the door goes into the gap which that plan leaves between the pieces: the builder's plate puts it up to three feet off"""
    import io,contextlib
    from deckrooms import MISS,COLDROOM
    P={}; n=[]
    def put(r):   # pieces as they will stand, on trial
        if r.i not in P:
            P[r.i]=[]
            if r.furn or (r.K['rec'] and not r.K['corr'] and r.g.area<400):
                a,b,g=len(MISS),len(COLDROOM),getattr(r,'set',None)
                with contextlib.redirect_stdout(io.StringIO()):
                    try: f=Fit(r,d,H_); f.stairs(); RECIPE['plan_furn' if r.furn else r.K['rec']](f); P[r.i]=[q for p,q in f.put if not q.is_empty and SZ[p[0]][2]>=1.1 and p[3]<5. and SZ[p[0]][1]>.55]
                    except Exception: pass
                del MISS[a:],COLDROOM[b:]
        return P[r.i]
    seen=set()
    for r in R.values():
        if not r.furn: continue
        for k,(e,u,w,j) in enumerate(list(r.doors)):
            if j<0 or j in seen or D[j].get('fix') or D[j]['arch'] or D[j]['a'] is None or D[j]['b'] is None or w<1.9: continue
            seen.add(j); o=R[D[j]['b'] if D[j]['a']==r.i else D[j]['a']]; m=next((z for z,q in enumerate(o.doors) if q[3]==j),None)
            if m is None: continue
            (ax,ay),(bx,by)=r.edges()[e]; L=math.dist((ax,ay),(bx,by)); t=((bx-ax)/L,(by-ay)/L); nn=(-t[1],t[0]); e2,u2,_,_=o.doors[m]; (cx,cy),(dx,dy)=o.edges()[e2]; L2=math.dist((cx,cy),(dx,dy)); sg=1 if t[0]*(dx-cx)+t[1]*(dy-cy)>0 else -1
            busy=[]
            for room,sd in((r,1),(o,-1)):
                base=0 if room is r else (cx-ax)*nn[0]+(cy-ay)*nn[1]
                strip=Polygon([(ax+t[0]*q+nn[0]*(base+sd*h),ay+t[1]*q+nn[1]*(base+sd*h)) for q,h in((-.5,.02),(L+.5,.02),(L+.5,1.9),(-.5,1.9))])
                for q in put(room):
                    c=q.intersection(strip)
                    if c.area>.12: z=[(x-ax)*t[0]+(y-ay)*t[1] for x,y in c.exterior.coords] if c.geom_type=='Polygon' else []; z and busy.append((min(z),max(z)))
            for z,(f,s,v,_) in enumerate(r.doors): z!=k and f==e and busy.append((s-v/2-.15,s+v/2+.15))
            for z,(f,s,v,_) in enumerate(o.doors): z!=m and f==e2 and busy.append((u+(s-u2)*sg-v/2-.15,u+(s-u2)*sg+v/2+.15))
            lo=max(.06,min(u+(q-u2)*sg for q in(.06,L2-.06))); hi=min(L-.06,max(u+(q-u2)*sg for q in(.06,L2-.06))); free=[(lo,hi)]
            for a_,b_ in busy: free=[(x,y) for p,q in free for x,y in((p,min(q,a_)),(max(p,b_),q)) if y-x>1.7]
            if any(p-.02<=u-w/2+.12 and u+w/2-.12<=q+.02 for p,q in free): continue   # stands clear already
            best=min(((abs(c-u)+(w-v)*1.5,c,v) for p,q in free for v in(w,2.25,2.1,1.95,1.85) if v<=w and q-p>=v-.1 for c in(min(max(u,p+v/2),max(q-v/2,p+v/2)),)),default=None)
            if not best or best[0]>3.6: n.append((r.k,(r.cab or {}).get('n') or r.i,o.k,'no gap',round(u,1),[(round(p,1),round(q,1)) for p,q in free])); continue
            _,c,v=best; dl=c-u; D[j]['w']=v; r.doors[k]=type(r.doors[k])((e,c,v,j)); o.doors[m]=type(o.doors[m])((e2,u2+dl*sg,v,j)); n.append((r.k,(r.cab or {}).get('n') or r.i,o.k,round(dl,2),v))
            for q in('pa','pb'): D[j][q]=type(D[j][q])((D[j][q][0]+t[0]*dl,D[j][q][1]+t[1]*dl))
    return n
def doors(d,R,DO,away=()):
    """cut every door through both walls it stands in"""
    out=[]; used={}
    def clear(r,e,s,w):   # not on top of another door in the same wall
        return all(e!=f or abs(s-t)>=(w+v)/2+.2 for f,t,v in used.get(r.i,[]))
    for q in sorted(DO,key=lambda q:q['src']!='plan'):
        a,b=R.get(q['a']),R.get(q['b'])
        if not a or not b or a.K['solid'] or b.K['solid']: continue
        ea,eb=near(a,q['x'],q['y'],q['u']),near(b,q['x'],q['y'],q['u'])
        if not ea or not eb:
            f=facing(a,b)
            if not f: print('  no wall for door',d,a.i,a.k,b.i,b.k,q['x'],q['y'],q['src']); continue
            q=f; ea,eb=near(a,q['x'],q['y'],q['u']),near(b,q['x'],q['y'],q['u'])
            if not ea or not eb: continue
        Ea,Eb=a.edges()[ea[0]],b.edges()[eb[0]]; ta=np.subtract(Ea[1],Ea[0])/ea[4]; tb=np.subtract(Eb[1],Eb[0])/eb[4]; small=a if a.g.area<b.g.area else b; w=min(q.get('wide') or small.K['dw'],ea[4]-.12,eb[4]-.12)
        if w<1.45: print('  narrow',d,a.i,a.k,b.i,b.k,round(w,2)); continue
        # the stretch where both walls face each other
        s0=ea[1]; oa=np.array(Ea[0]); z=sorted(float((np.array(p)-oa)@ta) for p in Eb); lo,hi=max(0,z[0])+.10,min(ea[4],z[1])-.10
        if hi-lo<w: w=hi-lo
        if w<1.45: print('  no room for door',d,a.i,a.k,b.i,b.k,round(w,2)); continue
        s=min(max(s0,lo+w/2),hi-w/2)
        for off in [0]+[k*q_ for q_ in np.arange(.25,6,.25) for k in(1,-1)]:
            t=s+off
            if lo+w/2-1e-6<=t<=hi-w/2+1e-6:
                pb=float((oa+ta*t-np.array(Eb[0]))@tb)
                if clear(a,ea[0],t,w) and clear(b,eb[0],pb,w): s=t; break
        else: print('  crowded door',d,a.i,a.k,b.i,b.k); continue
        pb=float((oa+ta*s-np.array(Eb[0]))@tb); used.setdefault(a.i,[]).append((ea[0],s,w)); used.setdefault(b.i,[]).append((eb[0],pb,w)); pa=oa+ta*s; qb=np.array(Eb[0])+tb*pb; j=len(out); arch=a.K['arch'] and b.K['arch']
        hh=min(DOORH[a.K['door']],DOORH[b.K['door']]); hh=max(hh,7.75) if arch and any(q.k=='STAIRWELL' and q.ups for q in(a,b)) else hh   # high enough for the first treads behind it
        out.append(dict(a=a.i,b=b.i,pa=pa.tolist(),pb=qb.tolist(),ta=ta.tolist(),w=w,h=hh,src=q['src'],arch=arch)); a.doors.append((ea[0],s,w,j)); b.doors.append((eb[0],pb,w,j))
    # a room with no door drawn, and none guessed, opens on to the most likely neighbour
    for r in sorted(R.values(),key=lambda r:r.g.area):
        if r.K['solid'] or r.doors or r.i in away or getattr(r,'own_way',0) or r.k in('ASHPLACE','TRUNK') and getattr(r,'ups',0) or any(f.get('into') for f in getattr(r,'ups',[])+getattr(r,'wells',[])): continue   # an ash place is reached by its own stair
        best=None
        for q in R.values():
            if q is r or q.K['solid'] or r.g.distance(q.g)>2.4: continue
            f=facing(r,q,min(2.45,r.K['dw']),2.4) or facing(r,q,1.8,2.4)
            if not f: continue
            sc=(0 if q.K['corr'] else 1 if q.k in('F-LAV','T-LAV','S-LAV','MV-SALOON') else 2 if q.k==r.k else 3)+(0 if q.doors or q.K['corr'] else 2)+r.g.distance(q.g)*.3
            if best is None or sc<best[0]: best=(sc,q,f)
        if best: out+=doors_one(d,r,best[1],best[2],used,len(out))
    return out
def doors_one(d,a,b,q,used,j):
    ea,eb=near(a,q['x'],q['y'],q['u'],2.6),near(b,q['x'],q['y'],q['u'],2.6)
    if not ea or not eb: return []
    Ea,Eb=a.edges()[ea[0]],b.edges()[eb[0]]; ta=np.subtract(Ea[1],Ea[0])/ea[4]; tb=np.subtract(Eb[1],Eb[0])/eb[4]; oa=np.array(Ea[0]); z=sorted(float((np.array(p)-oa)@ta) for p in Eb); lo,hi=max(0,z[0])+.08,min(ea[4],z[1])-.08; w=min(a.K['dw'],b.K['dw'],q['w'],hi-lo)
    if w<1.45: return []
    for t in [min(max(ea[1],lo+w/2),hi-w/2)]+list(np.arange(lo+w/2,hi-w/2+.01,.4)):
        pb=float((oa+ta*t-np.array(Eb[0]))@tb)
        if all(eb[0]!=f or abs(pb-s)>=(w+v)/2+.2 for f,s,v in used.get(b.i,[])) and all(ea[0]!=f or abs(t-s)>=(w+v)/2+.2 for f,s,v in used.get(a.i,[])):
            used.setdefault(a.i,[]).append((ea[0],t,w)); used.setdefault(b.i,[]).append((eb[0],pb,w)); a.doors.append((ea[0],t,w,j)); b.doors.append((eb[0],pb,w,j)); pa=oa+ta*t; qb=np.array(Eb[0])+tb*pb; return [dict(a=a.i,b=b.i,pa=pa.tolist(),pb=qb.tolist(),ta=ta.tolist(),w=float(w),h=min(DOORH[a.K['door']],DOORH[b.K['door']]),src='auto',arch=a.K['arch'] and b.K['arch'])]
    return []
# ---------- sections
# where each deck is cut, from the bow aft. E, F and G are cut at their real watertight bulkheads
CUT=dict(A=[-20.],B=[-32.,-150.],C=[128.,0.,-180.,-332.],D=[128.,0.,-331.],E=[118.,7.6,-109.1,-204.1,-331.3,-450.9],F=[118.,7.6,-169.2,-273.5,-395.2],G=[118.,-169.,-395.1],O=[0.],T=[],BOAT=[])
BULK=dict(E=[-450.9,-395.5,-331.3,-273.2,-204.1,212.8],F=[-450.1,-395.2,-331.6,-273.5,-205.1,-169.2,-109.1,-54.6,7.6,61.9,118.,168.9,213.],G=[-450.3,-395.1,-331.,-272.9,-168.9,-108.9,5.6,62.1,118.,169.4,213.4],D=[],C=[])
def parts(g):
    """floor pieces: triangles, grouped so that every group fills its own rectangle well"""
    from shapely import constrained_delaunay_triangles as cdt
    x0,y0,x1,y1=g.bounds; out=[]
    if g.area>.52*(x1-x0)*(y1-y0): P=[g]
    else:
        P=[]; rest=g
        for r in rects(g,6.): c=Box(*r).intersection(rest); P+=[q for q in(c.geoms if hasattr(c,'geoms') else [c]) if q.geom_type=='Polygon' and q.area>.02]; rest=rest.difference(Box(*r))
        P+=[q for q in(rest.geoms if hasattr(rest,'geoms') else [rest]) if q.geom_type=='Polygon' and q.area>.005]
    for q in P:
        T=[ring(t) if False else [tuple(p) for p in list(t.exterior.coords)[:3]] for t in cdt(q).geoms]; T=[t if (t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[1][1]-t[0][1])*(t[2][0]-t[0][0])>0 else t[::-1] for t in T]; out.append(dict(bb=[round(v,3) for v in q.bounds],t=[[[round(a,3),round(b,3)] for a,b in t] for t in T]))
    return out
from deckrooms import rects,Fit,R as RECIPE,SZ,FIX11
def pieces(g): return [p for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>.4 for p in parts(q)]
def step_door(r,n,p,w):
    """the place in the wall between a stair and its neighbour that lies nearest to where one steps off"""
    best=None
    for A,B in r.edges():
        l=math.dist(A,B)
        if l<w+.05: continue
        t=((B[0]-A[0])/l,(B[1]-A[1])/l)
        for C,D in n.edges():
            m=math.dist(C,D); v=((D[0]-C[0])/m,(D[1]-C[1])/m); k=(C[0]-A[0])*t[1]-(C[1]-A[1])*t[0]
            if t[0]*v[0]+t[1]*v[1]>-.97 or not -.1<k<1.6: continue
            q=sorted(((c[0]-A[0])*t[0]+(c[1]-A[1])*t[1]) for c in(C,D)); lo,hi=max(0,q[0])+w/2+.02,min(l,q[1])-w/2-.02
            if hi<lo: continue
            s=min(max((p[0]-A[0])*t[0]+(p[1]-A[1])*t[1],lo),hi); x,y=A[0]+t[0]*s+t[1]*k/2,A[1]+t[1]*s-t[0]*k/2; e=math.dist((x,y),p)
            if best is None or e<best[0]: best=(e,dict(x=x,y=y,u=list(t),w=w,src='plan'))
    return best
SOFT=set('STAIRWELL SPIRAL OPENING LANDING VOID BLANK43 T-STAIRF T-STAIRFWD SQUASHSTAIR STAFFSTAIR TRUNK LIGHTAIR PIPE ASHEJECTOR VENT AIRSHAFT'.split())   # small blanks on the plan that a stair may use
ROOMOF={k:v for v,K in dict(smoking='SMOKING',restaurant='RESTAURANT',restrecep='RESTRECEP',smoke3='T-SMOKE',general3='T-GENERAL',dining2='S-SALOON',open3='T-OPENSPACE',galley='GALLEY GALLEYPASS S-PANTRY',dining3='T-DINING',baths='SWIMMING COOLING',squash='SQUASH SQUASHSTAIR',stair3='T-STAIRF T-STAIRFWD',holds='CHAIN HATCH PEAKTANK',turbine='TURBINEUPPER',dynamo='DYNAMOUPPER SWITCHBOARD',cafe='CAFE',reading='READING',library2='S-LIBRARY',smoke2='S-SMOKE').items() for k in K.split()}
AUTO=[]; CASDOORS={}   # doors of the casings, shut until the boiler and engine rooms offer their side: key casing_doors in plans/edits
def roomof(q,y):
    """the great room that will fill a blank of the plan: boilers, engines and their bunkers go by their place in the ship"""
    if q.k in ROOMOF: return ROOMOF[q.k]
    if q.k in('COALBUNKER','BOILERUPPER','ASHEJECTOR','CASING','F-STAIR','OILTANKS','ENGTANKS','HOTAIRTANKS'): return next((n for n,a in(('boiler6',62),('boiler5',6),('boiler4',-54),('boiler3',-109.1),('boiler2',-169.4),('boiler1',-204.1),('engine',-273.2),('turbine',-331.3)) if y>a),None)
def auto_doors(d,R,DO,POR):
    """doorways that the plan draws into rooms not built yet, so that their holes are cut now and the builder finds them in plans/rooms_auto.json"""
    out=[p for p in AUTO if p[2]==d]+[(who,dict(to=SPACE[d],c=[x,y,0],u=[ux,uy],n=[nx,ny],w=w,h=6.62,k='door'),d) for x,y,ux,uy,w,who,nx,ny in CASDOORS.get(d,[])]
    for q in DO:
        for a,b in((q['a'],q['b']),(q['b'],q['a'])):
            g,n=R.get(a),R.get(b) or next((v for v in R.values() if getattr(v,'of',None)==b),None)
            if g is None or n is None or not g.K['solid'] or n.K['solid']: continue
            who=roomof(g,q['y'])
            if not who: continue
            m=(q['u'][1],-q['u'][0]); e=[g.g.distance(Point(q['x']+k*m[0],q['y']+k*m[1])) for k in(1.2,-1.2)]; m=m if e[0]<=e[1] else(-m[0],-m[1]); out.append((who,dict(to=SPACE[d],c=[round(q['x'],2),round(q['y'],2),0],u=[abs(q['u'][0]),abs(q['u'][1])],n=[round(m[0],3),round(m[1],3)],w=min(q.get('w') or 2.4,3.2),h=6.62,k='door'),d))
    good=[]
    for who,p,_ in out:
        if all(math.hypot(o['c'][0]-p['c'][0],o['c'][1]-p['c'][1])>=3.2 for _,o in POR+good): good.append((who,p))
    return good
def ends(d,R,DO,f,r):
    """room to step off: straight ahead of the first and the last step there is a passage, joined over the whole width of the stair, or else two and a half feet of floor"""
    low=d==f['lower']; u=f['up']; o=(-u[0],-u[1]) if low else tuple(u); P=f['run'] if low else f['out']; c=(u[1],-u[0]); word='foot' if low else 'head'
    if low and f['zb'] or not low and not f['top_']: return
    al=[p[0]*o[0]+p[1]*o[1] for p in P]; ac=[p[0]*c[0]+p[1]*c[1] for p in P]; e=max(al); a0,a1=min(ac)+.1,max(ac)-.1
    def rect(l0,l1): return Polygon([(o[0]*l+c[0]*a,o[1]*l+c[1]*a) for l,a in((l0,a0),(l1,a0),(l1,a1),(l0,a1))])
    G=rect(e,e+2.6)
    if r.g.intersection(G).area>.9*G.area: return
    for a,n in sorted(((n.g.intersection(G).area/G.area,n) for n in R.values() if n is not r and not n.K['solid'] and (n.K['corr'] or n.K['arch'])),key=lambda t:-t[0])[:2]:
        I=n.g.intersection(rect(e,e+1.4))
        if a<.4 or I.is_empty: continue
        B=[p[0]*c[0]+p[1]*c[1] for q in(I.geoms if hasattr(I,'geoms') else [I]) if q.geom_type=='Polygon' for p in q.exterior.coords]; b0,b1=max(a0,min(B)),min(a1,max(B))
        if b1-b0<2.: continue
        m=(b0+b1)/2; x,y=o[0]*(e+.1)+c[0]*m,o[1]*(e+.1)+c[1]*m; w=round(b1-b0-.05,2)
        DO[:]=[q for q in DO if not({q['a'],q['b']}=={r.i,n.i} and math.dist((q['x'],q['y']),(x,y))<w/2+1.6)]; DO.append(dict(a=r.i,b=n.i,x=round(x,2),y=round(y,2),u=[abs(c[0]),abs(c[1])],w=w,wide=w,src='plan')); f['opened']=1; print('  open',word,d,f['id'],'%.1f ft to'%w,n.k,n.i); return
    for a,n in sorted(((n.g.intersection(G).area/G.area,n) for n in R.values() if n is not r and n.K['solid']),key=lambda t:-t[0])[:1]:
        who=roomof(n,n.g.representative_point().y) if n.k not in SOFT else None; who=None if who=='dining3' and f['kind']=='crew' else who
        if a>.4 and who: m=(a0+a1)/2; AUTO.append((who,dict(to=SPACE[d],c=[round(o[0]*(e+.1)+c[0]*m,2),round(o[1]*(e+.1)+c[1]*m,2),0],u=[abs(c[0]),abs(c[1])],n=[float(o[0]),float(o[1])],w=round(a1-a0-.1,2),h=6.9,k='open'),d)); f['opened']=f['into']=1; print('  open',word,d,f['id'],'into',who); return
    S=[q.g.buffer(.2,join_style=2) for q in R.values() if q is not r and q.K['solid'] and q.k not in SOFT and q.g.distance(G)<.3]; A=biggest(G.difference(unary_union(S))) if S else G; al=[p[0]*o[0]+p[1]*o[1] for p in A.exterior.coords] if not A.is_empty else [e]
    if A.is_empty or min(al)>e+.3 or A.area<.3*G.area: print('  NO FLOOR at the',word,d,f['id'],'for',[q.k for q in R.values() if q.K['solid'] and q.k not in SOFT and q.g.distance(G)<.3][:3]); return
    T=['%s %d (%.0f sq ft)'%(q.k,q.i,q.g.intersection(A).area) for q in R.values() if q is not r and q.g.intersection(A).area>.4]
    v=biggest(unary_union([r.g.buffer(.12,join_style=2),A.buffer(.12,join_style=2)]).buffer(-.12,join_style=2)); t=poly(ccw(tidy(ring(v.exterior))),[tidy(ring(h))[::-1] for h in v.interiors if Polygon(h).area>1.5]); r.g=t if t.is_valid and t.buffer(.2).contains(A) else v; give_way(R,A,r); print('  floor at the',word,d,f['id'],'%.1f ft deep, from'%(max(al)-e),T)
def hgt(f,p):
    """how high the treads are at a point of a straight flight"""
    u=f['up']; al=[a*u[0]+b*u[1] for a,b in f['run']]; return f['rise']*(p.x*u[0]+p.y*u[1]-min(al))/max(.1,max(al)-min(al))
def stair_doors(R,DO):
    """no stair without a way on and off: one that the plan leaves shut opens to the passage beside its first or last step"""
    for r in list(R.values()):
        if r.k!='STAIRWELL' or not(r.wells or r.ups) or getattr(r,'own_way',0) or any(f.get('into') for f in r.wells+r.ups): continue
        mine=[q for q in DO if r.i in(q['a'],q['b'])]; good=[q for q in mine if near(r,q['x'],q['y'],q['u']) and any((q['b'] if q['a']==r.i else q['a']) in(n.i,getattr(n,'of',n.i)) and near(n,q['x'],q['y'],q['u']) for n in R.values())]
        # a door may stand at a landing, never beside the opening or half way up the treads
        def step_(q):
            for sg in(1.1,-1.1):
                p=Point(q['x']+sg*q['u'][1],q['y']-sg*q['u'][0])
                if not r.g.buffer(.1).contains(p): continue
                al=lambda f,P:[a*f['up'][0]+b*f['up'][1] for a,b in P]; at=lambda f:q['x']*f['up'][0]+q['y']*f['up'][1]; st=lambda f:not f.get('vert') and f['kind']!='spiral'
                if any(f.get('out') and st(f) and Polygon(f['out']).buffer(.1).contains(p) and at(f)>max(al(f,f['out']))-.7 for f in r.wells): continue   # at the head of the flight down
                if any(Polygon(f['out']).buffer(-.25).contains(p) and not(st(f) and at(f)>max(al(f,f['out']))-.7) for f in r.wells if f.get('out') and st(f) and not any(Polygon(g['run']).contains(p) and hgt(g,p)<1.3 for g in r.ups)): return True
                if any(Polygon(g['run']).buffer(-.25).contains(p) and at(g)>min(al(g,g['run']))+1.6 for g in r.ups if st(g)): return True
            return False
        bad=[q for q in good if step_(q)]
        if bad: print('  a door opened on to the treads:',r.i,[f['id'] for f in r.wells+r.ups],[(round(q['x'],1),round(q['y'],1)) for q in bad]); [DO.remove(q) for q in bad]; good=[q for q in good if q not in bad]; mine=[q for q in mine if q not in bad]
        if good: continue
        for q in mine: DO.remove(q)
        P=[f['foot'] for f in r.ups if not f['zb']]+[f['head'] for f in r.wells]; c=[]
        for n in R.values():
            if n is r or n.K['solid'] or n.g.distance(r.g)>1.6: continue
            for p in P:
                for w in(2.45,2.1,1.8):
                    e=step_door(r,n,p,w)
                    if e: c.append((e[0]+(0 if n.K['corr'] else 2.5)+(2.45-w),n.i,e[1])); break
        if c: e=min(c,key=lambda t:t[0]); DO.append(dict(e[2],a=r.i,b=e[1])); print('  stair opened:',r.i,[f['id'] for f in r.wells+r.ups],'to',R[e[1]].k,e[1],'%.1f ft from the step'%e[0])
        else: print('  stair still shut:',r.i,[f['id'] for f in r.wells+r.ups],r.g.bounds)
def flights():
    """the small stairs and ladders that belong to the decks. Those inside a boiler, engine or turbine casing belong to the builder of that room, and those up to the forecastle and poop to the open decks.
    out: the opening in the upper deck; run: the ground the flight covers; zb, zt: heights of its two ends above the lower deck; foot, head: where one stands before and after"""
    f=os.environ.get('FLIGHTS',PL+'flights.json'); J=json.load(open(f)) if os.path.exists(f) else []; J=J if isinstance(J,list) else J['flights']; out=[]; land={}
    fit=json.load(open(PL+'flights_fit.json')) if os.path.exists(PL+'flights_fit.json') and not os.environ.get('NOFIT') else {}
    for f in J:
        if f.get('casing') or f.get('claimed'): continue
        f=dict(f); v=fit.get(f['id'])
        if v: q=v.get('out'); f.update({k:v[k] for k in('x0','x1','y0','y1','foot','head')}); f.update(out=[[q[0],q[2]],[q[1],q[2]],[q[1],q[3]],[q[0],q[3]]]) if q else None
        f['run']=[[f['x0'],f['y0']],[f['x1'],f['y0']],[f['x1'],f['y1']],[f['x0'],f['y1']]]; f['zb']=f.get('zb') or 0.; f['zt']=f.get('zt') or f['rise']; f['top_']=f['zt']>f['rise']-.05
        if f.get('landing') and not f['top_']: land[str(f['landing']['p'])]=f
        out.append(f)
    for f in out:   # two legs with a landing between them: the opening above is one, and belongs to the upper leg
        q=land.get(str((f.get('landing') or {}).get('p')))
        if q is not None and q is not f: g=unary_union([Polygon(f['out']).buffer(.02,join_style=2),Polygon(q['out']).buffer(.02,join_style=2),Polygon(f['landing']['p']).buffer(.02,join_style=2)]); f['out']=[[round(a,2),round(b,2)] for a,b in tidy(ring(g.exterior))]; f['stage']=f['landing']['p']; u=unary_union([Polygon(p).buffer(.05,join_style=2) for p in(f['run'],q['run'],f['stage'])]); f['ground']=q['ground']=[[round(a,2),round(b,2)] for a,b in ring(biggest(u).exterior)]
    return out
GREAT=dict(fl_tr2='boiler2',fl_tr3='boiler3',fl_tr4='boiler4',fl_tr6='boiler6',fl_bh6='boiler6',fl_tun='tunnels',fl_tua='tunnels',fl_elec='dynamo')   # closed trunks: below F Deck they belong to the room they lead to
ENDS={('fl_3m_cd','C'):'stair3',('fl_3m_cd','D'):'stair3',('fl_3m_de','D'):'stair3'}   # this end of the flight is built by a named room, so the deck section leaves it out
def own(f): return None if f['lower']=='F' else next((v for k,v in GREAT.items() if f['id'].startswith(k)),None)
STAIRK=dict(first='F-CORR',second='S-CORR',third='T-CORR',crew='CREWCORR',spiral='CREWCORR',ladder='CREWCORR')
def give_way(R,g,me=None):
    """stairs keep their width on every deck: the rooms beside them give way"""
    for q in list(R.values()):
        if q is me or q.g.distance(g)>.18 or q.K['solid'] and q.k not in SOFT: continue
        n=biggest(q.g.difference(g.buffer(.2,join_style=2)))
        if q.g.area-n.area>.02:
            if n.is_empty or n.area<.5*q.g.area: print('  a stair takes most of',q.k,q.i,round(q.g.area),'->',round(n.area))
            if n.is_empty or n.area<max(4,.0) or q.k=='STAIRWELL' and n.area<.5*q.g.area and not(q.wells or q.ups): R.pop(q.i)   # a cupboard that lay in the stair's own place
            else: q.g=n
def stairs(d,R,DO,ED):
    """small stairs and ladders: the opening in this floor for a flight that comes up from the deck below, the opening in this ceiling for one that goes up"""
    for f in flights():
        if d not in(f['lower'],f['upper']) or (f['id'],d) in ENDS or d==f['upper'] and(f.get('on') or not f['top_']) or own(f) and not(d==f['upper']=='F'): continue
        g=Polygon(ccw((f.get('ground') or f['run']) if d==f['lower'] else f['out'])); L=sorted(((r.g.intersection(g).area,r) for r in R.values()),key=lambda q:-q[0]); L=[q for q in L if q[0]>.35*g.area]; easy=not f.get('vert') and f['kind']!='spiral'; r=L[0][1] if easy and L and L[0][0]>.55*g.area and L[0][1].k=='STAIRWELL' else next((q for a,q in L if not q.K['solid']),None) or next((q for a,q in L if q.k in OPENAIR),None) or (L[0][1] if L else None)
        if r is None and f.get('use')=='outside' or r is not None and r.k in OPENAIR: WELLS.append(dict(id=f['id'],deck=d,out=f['out'],to=opendeck(d,*f['c'][:2]))); continue
        if easy and r is not None and r.k=='STAIRWELL':   # one stair traced as two pieces
            for a,q in sorted(((q.g.intersection(g).area,q) for q in R.values() if q is not r and q.k=='STAIRWELL'),key=lambda t:-t[0]):
                if a>.12*g.area: u=biggest(unary_union([r.g.buffer(.2,join_style=2),q.g.buffer(.2,join_style=2)]).buffer(-.2,join_style=2)); r.g=poly(ccw(ring(u.exterior))); r.wells+=q.wells; r.ups+=q.ups; r.doors+=q.doors; R.pop(q.i,None)
        if r is None or r.K['solid'] and r.g.area>4*g.area+60:
            g=g.buffer(.12 if easy else .3,join_style=2)
            if easy: give_way(R,g)
            for q in R.values():   # a closed trunk stands clear of its neighbours
                if not easy and not q.K['solid'] and q.g.intersection(g).area>.05: g=biggest(g.difference(q.g.buffer(.2,join_style=2)))
            r=Room(max(R)+1,'STAIRWELL','',Polygon(ccw(tidy(ring(g.exterior))))); R[r.i]=r
        elif easy and not r.g.buffer(.03).contains(g):
            u=unary_union([r.g.buffer(.06,join_style=2),g.buffer(.1,join_style=2)]).buffer(-.06,join_style=2); u=biggest(u); t=poly(ccw(tidy(ring(u.exterior))),[tidy(ring(h))[::-1] for h in u.interiors if Polygon(h).area>1.5]); r.g=t if t.is_valid and t.buffer(.15).contains(g) else u; give_way(R,g,r)
        if r.K['solid']: r.K=dict(kind(STAIRK.get(f['kind'],'CREWCORR')),name=f.get('named') or 'Stairs')
        elif f.get('named') and r.k=='STAIRWELL': r.K['name']=f['named']
        (r.wells if d==f['upper'] else r.ups).append(f)
        if easy: ends(d,R,DO,f,r)
        if r.k=='STAIRWELL' and not f.get('opened'):   # an enclosed stair opens where one steps on or off
            e='bottom' if d==f['lower'] else 'top'; to=f.get(e) or {}; px,py=f['foot'] if d==f['lower'] else f['head']; x0,y0,x1,y1=r.g.bounds; k=max(range(4),key=lambda k:(x0-px,px-x1,y0-py,py-y1)[k]); x=(x0,x1,min(max(px,x0+.9),x1-.9) if x1-x0>1.8 else (x0+x1)/2)[min(k,2)]; y=(y0,y1)[k-2] if k>1 else (min(max(py,y0+.9),y1-.9) if y1-y0>1.8 else (y0+y1)/2); u=[0.,1.] if k<2 else [1.,0.]; room=(y1-y0 if k<2 else x1-x0)-.3; w=min(max(f.get('w') or 2.4,2.2),4.,max(room,1.6)); r.K['dw']=max(r.K['dw'],w)
            if to.get('k') in OPENAIR: ED.setdefault('deck_doors',[]).append([r.i,round(x,2),round(y,2),*u,min(w,2.45)])
            elif to.get('room') is not None and to['room']!=r.i: DO.append(dict(a=r.i,b=to['room'],x=round(x,2),y=round(y,2),u=u,w=w,src='plan'))
def cut(d,R):
    """long passages and halls are divided where a section ends"""
    J=[]
    for c in CUT.get(d,[]):
        for i in list(R):
            r=R[i]; y0,y1=r.g.bounds[1],r.g.bounds[3]
            if not r.K['corr'] or r.K['solid'] or y0>c-6 or y1<c+6: continue
            up=r.g.intersection(Box(-99,c,99,999)); dn=r.g.intersection(Box(-99,-999,99,c)); P=[q for g in(up,dn) for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' and q.area>3]; R.pop(i); new=[]
            for n,q in enumerate(P): m=Room(i if n==0 else 20000+i*10+n+int(abs(c))%7*1000000,r.k,r.n,Polygon(ccw(ring(q.exterior)),[list(h.coords)[:-1] for h in q.interiors])); m.name=r.name; m.of=getattr(r,'of',i); R[m.i]=m; new.append(m)
            for a in new:
                for b in new:
                    if a.i<b.i:
                        t=a.g.intersection(b.g)
                        for s in(t.geoms if hasattr(t,'geoms') else [t]):
                            if s.geom_type=='LineString' and s.length>1.2: J.append((a.i,b.i,c,min(p[0] for p in s.coords),max(p[0] for p in s.coords)))
    return J
_OD={}
def opendeck(d,x,y):   # which of the open decks lies at this place: that is where a door or a stair leads
    n={'A':'prom','B':'promb','C':'promc'}.get(d)
    if n and n not in _OD:
        f_=PL+f'rooms/{n}.json'; J=json.load(open(f_)) if os.path.exists(f_) else {}; _OD[n]=[Polygon(p) for c in J.get('claim',[]) if c['deck']==d for p in c['p'] if len(p)>2]
    return 'prom' if d=='A' else n if n and any(g.distance(Point(x,y))<2.5 for g in _OD[n]) else 'boatdeck'
WANT=[]; WELLS=[]; PROM=[]; AUTODOORS={}; OPENAIR='F-PROM PROMB S-PROM WELLAFT WELLFWD OPENPOOP BOATDECK'.split()
def build(d,want=None,draw=True):
    d,R,DO,PO,POR,CL,ED,TAKEN=deck(d); CASDOORS[d]=ED.get('casing_doors',[]); joins=cut(d,R); stairs(d,R,DO,ED)
    for r in R.values(): r.own_way=any(q[0]==r.i for q in ED.get('deck_doors',[]))
    stair_doors(R,DO)
    part={}
    for r in R.values(): part.setdefault(getattr(r,'of',r.i),[]).append(r)
    def pick(i,x,y): L=part.get(i) or ([R[i]] if i in R else None); return min(L,key=lambda r:r.g.distance(Point(x,y))).i if L else None
    KO={r['id']:r['k'] for r in json.load(open(f'{PL}{d}.json'))['rooms']+ED.get('add',[])}
    for q in DO:
        for a,b in((q['a'],q['b']),(q['b'],q['a'])):
            if q['src']!='plan' or a not in TAKEN or not part.get(b): continue
            r=pick(b,q['x'],q['y']); m=[p for p in part.get(a,[]) if p.g.distance(Point(q['x'],q['y']))<2.6]
            if m or R[r].K['solid'] or any(who in TAKEN[a] and math.hypot(p['c'][0]-q['x'],p['c'][1]-q['y'])<max(3.2,p['w']/2+1.4) for who,p in POR): continue
            WANT.append(dict(deck=d,x=round(q['x'],1),y=round(q['y'],1),u=q['u'],of=TAKEN[a],room=KO.get(a),to=KO.get(b)))
    DO0=list(DO); DO=[dict(q,a=pick(q['a'],q['x'],q['y']),b=pick(q['b'],q['x'],q['y'])) for q in DO]; away={q[x] for q in DO for x,y in(('a','b'),('b','a')) if q['src']=='plan' and q[x] is not None and (q[y] is None or R[q[y]].K['solid'])}|{r.i for x,y,*_ in CASDOORS[d] for r in R.values() if not r.K['solid'] and r.g.distance(Point(x,y))<.6}|set(ED.get('no_guess',[])); D=doors(d,R,[q for q in DO if q['a'] is not None and q['b'] is not None],away)   # away: the plan gives it a door into a great room, so none is guessed
    print('  small cabins with their door moved into the corner:',tight(R,D))
    q_=door_at(d,R,D,ED)
    if q_: print('  door_at:',q_)
    H_=rise(d)
    for r in R.values(): r.H=round(H_-(.62 if r.K['st'] and r.K['st'][0]=='f' else .28 if r.K['st'] else 0),2)
    # doorways into the great rooms
    por=auto_doors(d,R,DO0,POR); POR=POR+por; AUTODOORS[d]=[dict(who=w,**p) for w,p in por]; links=[]
    for who,p in POR:
        c,n,u=p['c'],p['n'],p['u']; best=None
        for r in R.values():
            if r.K['solid']: continue
            e=near(r,c[0],c[1],u,3.2)
            if not e: continue
            A,B=r.edges()[e[0]]; t=((B[0]-A[0])/e[4],(B[1]-A[1])/e[4]); inn=(-t[1],t[0])
            if inn[0]*n[0]+inn[1]*n[1]>-.9: continue
            if best is None or e[3]<best[0]: best=(e[3],r,e)
        if not best:
            if any(r.K['solid'] and r.k in OPENAIR and r.g.distance(Point(c[0],c[1]))<3. for r in R.values()): PROM.append(dict(deck=d,of=who,x=round(c[0],2),y=round(c[1],2),u=[round(v,3) for v in u],w=round(p['w'],2),h=p['h'],k=p['k']))
            else: print('  portal finds no room:',who,'->',d,[round(v,1) for v in c])
            continue
        _,r,e=best; w=min(p['w'],e[4]-.1); s=min(max(e[1],w/2+.05),e[4]-w/2-.05); links.append((r,e[0],s,w,p['h'],who,p['k'])); r.doors.append((e[0],s,w,-len(links)))
    for a,x,y,ux,uy,w in ED.get('deck_doors',[]):   # doors on to the promenades and open decks
        if any(who in('prom','promb','promc','boatdeck','boatdeck2') and math.hypot(p['c'][0]-x,p['c'][1]-y)<2. for who,p in POR): continue   # the open deck itself has named this door: it is cut above
        L=[(near(r,x,y,(ux,uy),2.),r) for r in part.get(a,[]) if r.i in R and not r.K['solid']]; L=[q for q in L if q[0]]
        if L: e,r=min(L,key=lambda q:q[0][3]); w=min(w,e[4]-.1); s=min(max(e[1],w/2+.05),e[4]-w/2-.05); links.append((r,e[0],s,w,6.5,opendeck(d,x,y),'door')); r.doors.append((e[0],s,w,-len(links))); PROM.append(dict(deck=d,of=SPACE[d],x=round(x,2),y=round(y,2),u=[ux,uy],w=round(w,2),h=6.5,k='door'))
        elif not any(math.hypot(p['c'][0]-x,p['c'][1]-y)<3.2 for who,p in POR): WANT.append(dict(deck=d,x=round(x,1),y=round(y,1),u=[ux,uy],of=TAKEN.get(a,['?']),room=KO.get(a),to='the open deck'))
    # sections: every room goes with the passage it opens from
    G={i:[] for i in R}
    for q in D: G[q['a']].append(q['b']); G[q['b']].append(q['a'])
    cuts=sorted(CUT.get(d,[]),reverse=True); sec=lambda y:sum(y<c for c in cuts)+1; S={}; Q=[]
    for r in R.values():
        if r.K['corr'] and not r.K['solid']: S[r.i]=sec(r.g.representative_point().y if r.g.bounds[3]-r.g.bounds[1]<12 else (r.g.bounds[1]+r.g.bounds[3])/2); Q.append(r.i)
    while Q:
        i=Q.pop(0)
        for j in G[i]:
            if j not in S: S[j]=S[i]; Q.append(j)
    for r in sorted(R.values(),key=lambda r:-r.g.area):
        if r.i in S and not r.K['corr']:
            c=sec(r.g.centroid.y)
            if c!=S[r.i] and any(S.get(j)==c for j in G[r.i]): S[r.i]=c
    lost=[r for r in R.values() if r.i not in S and not r.K['solid']]
    for r in lost: S[r.i]=sec(r.g.centroid.y)
    alone=[r for r in R.values() if not r.K['solid'] and not r.doors]
    if alone: print(' ',d,'rooms without a door:',len(alone),[(r.i,r.k,round(r.g.centroid.x),round(r.g.centroid.y)) for r in alone][:40])
    allr=unary_union([r.g.buffer(.5,join_style=2) for r in R.values()]+[c for _,c in CL]).buffer(1.2,join_style=2).buffer(-1.2,join_style=2); out={}
    g_=gaps(d,R,D,H_)
    if g_: print('  doors moved into the gap of the 1911 plan:',g_)
    HE=[]   # the parts of the ship's side that belong to a room
    for r in R.values():
        if r.K['solid'] or d in('B','O','T','A','BOAT'): continue
        for i,(A,B) in enumerate(r.edges()):
            l=math.dist(A,B); t=((B[0]-A[0])/l,(B[1]-A[1])/l); n=(-t[1],t[0]); m=((A[0]+B[0])/2-n[0]*2.4,(A[1]+B[1])/2-n[1]*2.4)
            if abs(n[0])<.6 or l<2.2 or allr.contains(Point(m)) or abs(m[0])<8: continue
            HE.append((r,i,'P' if m[0]<0 else 'S',min(A[1],B[1]),max(A[1],B[1]),1.42 if d in 'CD' and r.K.get('cls')=='f' and r.k[0]=='F' else 1.2,bool(r.K.get('cls')) and r.k not in('WC','BATHWC')))
    LIT=sidelights(d,R,PO,HE) if HE else None
    for r in R.values():
        if r.K['solid'] or (want and f'deck{d}{S[r.i]}'!=want and want!=d): continue
        E=r.edges(); r.holes={i:[] for i in range(len(E))}
        for e,s,w,j in r.doors:
            h=D[j]['h'] if j>=0 else links[-j-1][4]; k='arch' if (j>=0 and D[j]['arch']) or (j<0 and links[-j-1][6]=='open') else 'door'; r.holes[e].append((s-w/2,s+w/2,0.,min(h,r.H-.3),k,j))
        hullw=[]
        for i,(A,B) in enumerate(E):   # lights in the ship's side
            l=math.dist(A,B); t=((B[0]-A[0])/l,(B[1]-A[1])/l); n=(-t[1],t[0]); m=((A[0]+B[0])/2-n[0]*2.4,(A[1]+B[1])/2-n[1]*2.4)
            if abs(n[0])<.6 or l<2.2 or allr.contains(Point(m)) or abs(m[0])<8 or d in('O','T'): continue
            hullw.append(i); side='P' if m[0]<0 else 'S'; L=PO.get(side) or []; a,b=min(A[1],B[1]),max(A[1],B[1]); mk=[q for q in L if a+.85<q[0]<b-.85]; win=d in 'AB' and len(L) and len(L[0])>2
            if not L or not(min(q[0] for q in L)-9<a and b<max(q[0] for q in L)+9): c=max(1,int((b-a)/6.2)); mk=[(a+(b-a)*(z+.5)/c,1.2) for z in range(c)]
            if LIT is not None: mk=[(y,) for y in LIT.get((r.i,i),[])]
            oval=d in 'CD' and r.K.get('cls')=='f' and r.k[0]=='F'
            for q in mk:
                s=(q[0]-A[1])/(B[1]-A[1])*l
                if win and len(q)>3: w,z0,h=q[1],q[2],q[3]
                else: w,h=(1.42,1.83) if oval else (1.2,1.2); z0=height(d,q[0])-h/2
                if all(s+w/2+.12<x[0] or s-w/2-.12>x[1] for x in r.holes[i]) and w/2+.1<s<l-w/2-.1: r.holes[i].append((s-w/2,s+w/2,z0,min(z0+h,r.H-.25),'window' if win else 'port',-99)); r.ports.append((i,s,w,z0,h))
        for x,y,dx,dy,w,z0,h,_ in ED.get('more_windows',[]):   # windows that do not look out abeam
            e=near(r,x,y,(dx,dy),1.6)
            if e and e[3]<1.7 and w/2+.05<e[1]<e[4]-w/2-.05 and all(e[1]+w/2+.1<q[0] or e[1]-w/2-.1>q[1] for q in r.holes[e[0]]): r.holes[e[0]].append((e[1]-w/2,e[1]+w/2,z0,min(z0+h,r.H-.25),'window',-99)); r.ports.append((e[0],e[1],w,z0,h))
        r.shell=[]
        for side,y,w,_ in ED.get('shell_doors',[]):   # gangway doors in the ship's side, shut
            for i in hullw:
                A,B=E[i]
                if (A[0]<0)==(side=='P') and min(A[1],B[1])+w/2+.1<y<max(A[1],B[1])-w/2-.1: s=(y-A[1])/(B[1]-A[1])*math.dist(A,B); r.holes[i]=[q for q in r.holes[i] if q[1]<s-w/2-.1 or q[0]>s+w/2+.1]; r.ports=[q for q in r.ports if q[0]!=i or abs(q[1]-s)>w/2+q[2]/2+.1]; r.shell.append((i,round(s,3),w))
        f=Fit(r,d,H_); f.stairs()
        fn=RECIPE['plan11'] if str(r.i) in FIX11.get(d,{}) else RECIPE['plan_furn'] if r.furn else RECIPE.get(r.K['rec'] or 'none')
        try: fn(f)
        except Exception as x: print('  recipe',r.i,r.k,type(x).__name__,x)
        if getattr(r,'outward',0) and r.doors[0][3]>=0:   # no room for the leaf inside: it opens into the passage
            q=D[r.doors[0][3]]; q['into']='b' if q['a']==r.i else 'a'; OUTWARD.append((d,r.k))
        for q in ED.get('pieces',[]):   # single pieces the plan helper places
            if q['room'] in(r.i,getattr(r,'of',r.i)) and r.g.distance(Point(q['x'],q['y']))<.3: f.add(q['piece'],q['x'],q['y'],q['deg'])   # a long passage is cut into lengths
        for q in ED.get('moves',[]):   # a piece of a recipe that stood in a doorway: to another place, as a smaller piece, or away
            if q['room'] not in(r.i,getattr(r,'of',r.i)): continue
            k=next((k for k,(p,_) in enumerate(f.put) if p[0].partition('@')[0]==q['piece'] and ('at' not in q or math.dist(p[1:3],q['at'])<.8)),None)
            if k is None: print('  no such piece to move',d,q); continue
            del f.put[k]
            if 'to' in q: f.add(q.get('as',q['piece']),*q['to'])
        if r.k not in('FORECASTLE','STEERING'):   # a visitor gets through every doorway
            m_=f.clear()
            if m_: print('  doorway cleared',d,r.k,(r.cab or {}).get('n') or r.i,m_)
        r.put=[p for p,_ in f.put]; out.setdefault(S[r.i],[]).append(r)
    W={}
    for s,L in out.items():
        sid=f'deck{d}{s}'; ids={r.i:n for n,r in enumerate(L)}; rm=[]; dr=[]; pt=[]
        for r in L:
            E=r.edges(); rm.append(dict(id=r.i,k=r.k,n=(r.cab or {}).get('n') or r.n or '',name=r.name or r.K['name'],st=r.K['st'],per=getattr(r,'per',None),env=r.K['env'],H=r.H,p=[[round(a,3),round(b,3)] for a,b in ring(r.g.exterior)],holes=[[[round(a,3),round(b,3)] for a,b in ring(h)[::-1]] for h in r.g.interiors],e=[[*(round(v,3) for v in A),*(round(v,3) for v in B),[[round(h[0],3),round(h[1],3),round(h[2],3),round(h[3],3),h[4]] for h in r.holes[i]]] for i,(A,B) in enumerate(E)],fl=pieces(r.g.difference(unary_union([Polygon(f['out']) for f in r.wells]))) if r.wells else parts(r.g),**(dict(cl=pieces(r.g.difference(unary_union([Polygon(f['out']) for f in r.ups if f['top_']])))) if r.ups else {}),wells=[f['id'] for f in r.wells],ups=[f['id'] for f in r.ups],put=r.put,lamps=r.lamps,door=r.K['door'],bracket=r.K.get('bracket'),corr=r.K['corr'],ports=[[*(round(float(v),3) for v in q)] for q in r.ports],shell=r.shell,cls=r.K.get('cls','')))
            if getattr(r,'floor',None): rm[-1]['floor']=r.floor
            if getattr(r,'sky',None): rm[-1]['cl']=pieces(r.g.difference(unary_union([Polygon(f['out']) for f in r.ups if f['top_']]+[Box(*q) for q in r.sky])))
        fls=[]
        for r in L:
            for f in r.wells+r.ups:
                up=f in r.ups; o=f['upper'] if up else f['lower']; ux,uy=f['up']; A=[x*uy-y*ux for x,y in f['out']]; B=[x*ux+y*uy for x,y in f['out']]; a0,b0=(min(A)+max(A))/2,(min(B)+max(B))/2; c=(a0*uy+b0*ux,-a0*ux+b0*uy); z=rise(f['lower']); W_=[x*uy-y*ux for x,y in f['run']]
                fls.append(dict(id=f['id'],room=ids[r.i],kind=f['kind'],up=up,out=f['out'] if f['top_'] else None,run=f['run'],dir=f['up'],w=f.get('w') or max(W_)-min(W_),rise=z,zb=f['zb'],zt=z if f['top_'] else f['zt'],vert=bool(f.get('vert')),foot=f['foot'],head=f['head'],stage=f.get('stage'),stagez=f['zb'],open=f.get('open','afps')))
                if not f['top_']: continue
                pt.append(dict(k='well',a=ids[r.i],c=[round(c[0],3),round(c[1],3),round(z if up else 0.,3)],u=f['up'],n=[0,0,-1 if up else 1],w=round(max(A)-min(A),3),h=round(max(B)-min(B),3),to=own(f) or ENDS.get((f['id'],o)) or SPACE[o],id=f['id']))
        for j,q in enumerate(D):
            a,b=q['a'] in ids,q['b'] in ids
            if not a and not b: continue
            other=None if a and b else f"deck{d}{S[q['b'] if a else q['a']]}"; small=min((q['a'],q['b']),key=lambda i:R[i].g.area)
            dr.append(dict(a=ids.get(q['a'],-1),b=ids.get(q['b'],-1),pa=q['pa'],pb=q['pb'],t=q['ta'],w=round(q['w'],3),h=q['h'],arch=q['arch'],leaf=R[small].K['door'],into='a' if small==q['a'] else 'b',to=other,own=other is None or small in ids,src=q['src']))
        for a,b,c,x0,x1 in joins:
            for me,you,sg in((a,b,1),(b,a,-1)):
                if me in ids and S.get(you)!=S.get(me): up=R[me].g.representative_point().y>c; pt.append(dict(a=ids[me],c=[(x0+x1)/2,c],u=[1,0],n=[0,1 if up else -1],w=x1-x0,to=f'deck{d}{S[you]}',k='cut'))
        for r,e,s_,w,h,who,k_ in links:
            if r.i in ids: A,B=r.edges()[e]; l=math.dist(A,B); t=((B[0]-A[0])/l,(B[1]-A[1])/l); pt.append(dict(a=ids[r.i],c=[A[0]+t[0]*s_,A[1]+t[1]*s_],u=list(t),n=[-t[1],t[0]],w=w,h=h,to=who,k=k_))
        y0=min(r.g.bounds[1] for r in L); y1=max(r.g.bounds[3] for r in L); J=dict(id=sid,deck=d,z=-DEPTH[d],rise=H_,y0=round(y0,1),y1=round(y1,1),rooms=rm,doors=dr,portals=pt,flights=fls,bulk=[b for b in BULK.get(d,[]) if y0<b<y1]); stairlamps.stairlamps(J); passlamps.passlamps(J); [r['fl'].append(dict(bb=list(b),t=[[[b[0],b[1]],[b[2],b[1]],[b[2],b[3]]],[[b[0],b[1]],[b[2],b[3]],[b[0],b[3]]]])) for i,b in FLOORS.get(sid,()) for r in J['rooms'] if r['id']==i]; os.makedirs(BO,exist_ok=True); json.dump(J,open(f'{BO}/{sid}.json','w'),separators=(',',':')); W[s]=(sid,round(y0,1),round(y1,1))
        a=sum(r.g.area for r in L); print(sid,'rooms',len(L),'doors',len(dr),'ways out',[(p['to'],p['k']) for p in pt][:8],'floor',round(a),'sq ft, pieces',sum(len(r.put) for r in L),'lamps',sum(len(r.lamps) for r in L),'y',round(y0),round(y1))
        if draw: picture(sid,L,D,R)
    return W
def picture(sid,L,D,R,Z=15.):
    import cv2
    y0=min(r.g.bounds[1] for r in L)-1; y1=max(r.g.bounds[3] for r in L)+1; x0=min(r.g.bounds[0] for r in L)-1; x1=max(r.g.bounds[2] for r in L)+1; Z=min(Z,3800/(y1-y0)); T=lambda p:(int((p[1]-y0)*Z*8),int((p[0]-x0)*Z*8)); im=np.full((int((x1-x0)*Z),int((y1-y0)*Z),3),90,'u1'); ln=lambda P,c,w=1:cv2.polylines(im,[np.array([T(p) for p in P])],True,c,w,cv2.LINE_AA,3)
    for r in L:
        cv2.fillPoly(im,[np.array([T(p) for p in q]) for q in [ring(r.g.exterior)]+[ring(h) for h in r.g.interiors]],(238,244,246) if r.K['corr'] else (255,255,255),cv2.LINE_AA,3)
    for r in L:
        for p in r.put:
            w,d=SZ[p[0]][:2]; a=math.radians(p[4]); q=[(p[1]+x*math.cos(a)-y*math.sin(a),p[2]+x*math.sin(a)+y*math.cos(a)) for x,y in((-w/2,0),(w/2,0),(w/2,d),(-w/2,d))]; c={'b':(205,190,235),'s':(190,225,200),'w':(235,215,180),'d':(180,215,240),'t':(200,235,240),'c':(220,220,200)}.get(p[0][0],(225,225,225)); cv2.fillPoly(im,[np.array([T(k) for k in q])],c,cv2.LINE_AA,3); ln(q,(90,90,90)); hd=-w/2+.5 if not p[5] else w/2-.5
            if p[0].startswith(('bed','bunk')): ln([(p[1]+(hd+x)*math.cos(a)-y*math.sin(a),p[2]+(hd+x)*math.sin(a)+y*math.cos(a)) for x,y in((-.4,.3),(.4,.3),(.4,d-.3),(-.4,d-.3))],(120,90,160))
        for n,x,y,a in r.lamps: q=T((x,y)); cv2.circle(im,(q[0]//8,q[1]//8),4,(0,170,255),-1,cv2.LINE_AA)
        ln(ring(r.g.exterior),(20,20,20),2); [ln(ring(h),(20,20,20),2) for h in r.g.interiors]
        for i,s,w,z0,h in r.ports: A,B=r.edges()[i]; l=math.dist(A,B); P=[(A[0]+(B[0]-A[0])*k/l,A[1]+(B[1]-A[1])*k/l) for k in(s-w/2,s+w/2)]; cv2.line(im,T(P[0]),T(P[1]),(230,140,0),4,cv2.LINE_AA,3)
        for e,s,w,j in r.doors: A,B=r.edges()[e]; l=math.dist(A,B); P=[(A[0]+(B[0]-A[0])*k/l,A[1]+(B[1]-A[1])*k/l) for k in(s-w/2,s+w/2)]; cv2.line(im,T(P[0]),T(P[1]),(0,0,230) if j>=0 and D[j]['src']=='plan' else (0,150,255) if j>=0 else (0,200,0),5,cv2.LINE_AA,3)
        c=r.g.representative_point(); q=T((c.x,c.y)); cv2.putText(im,f"{(r.cab or {}).get('n','')} {r.k[:10]}",(q[0]//8-22,q[1]//8),0,.36,(150,0,60),1,cv2.LINE_AA)
    cv2.imwrite(f'{H}/out/build_{sid}.jpg',im,[1,90])
if __name__=='__main__':
    want=sys.argv[1:] or [d for d in ORDER if d not in('BOAT','T')]; f=BO+'/decks.json'; NEW={}
    if len(want)>1 and not os.environ.get('ONE'):   # every deck by itself, four at a time
        import subprocess,time; todo=sorted(want,key=lambda w:'EFGCBDAO'.find(w[0])); run=[]; bad=[]
        while todo or run:
            bad+=[q.args[-1] for q in run if q.poll()]; run=[q for q in run if q.poll() is None]
            while todo and len(run)<4: run.append(subprocess.Popen([sys.executable,__file__,todo.pop(0)]))
            time.sleep(.3)
        sys.exit('FAILED: '+' '.join(bad) if bad else 0)
    for w in want:
        d=w if w in ORDER else w[4]; W=build(d,None if w in ORDER else w)
        if w in ORDER: NEW[SPACE[d]]=[dict(id=a,y0=b,y1=c) for _,(a,b,c) in sorted(W.items())]
    import fcntl; os.makedirs(BO,exist_ok=True); lk=open(BO+'/.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX); rd=lambda q,e:json.load(open(q)) if os.path.exists(q) else e
    DJ=rd(f,{}); DJ.update(NEW); json.dump(DJ,open(f,'w'),separators=(',',':')); done={w if w in ORDER else w[4] for w in want}
    p_=PL+'rooms_auto.json'; J_=json.load(open(p_)) if os.path.exists(p_) else {}; J_.update(AUTODOORS); json.dump(J_,open(p_,'w'),indent=0)
    for q,L in(('prom_wells.json',WELLS),('prom_doors.json',PROM)): O=rd(PL+q,[]); json.dump([v for v in O if v['deck'] not in done]+L,open(PL+q,'w'),indent=0)
    fcntl.flock(lk,fcntl.LOCK_UN)
    if WANT: print('DOORWAYS ON THE PLAN THAT A GREAT ROOM DOES NOT OFFER'); [print('  ',q['deck'],(q['x'],q['y']),'along',[round(v,1) for v in q['u']],q['room'],q['of'],'<->',q['to']) for q in WANT]
