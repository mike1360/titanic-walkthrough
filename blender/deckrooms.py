"""Sets out the furniture. Every recipe gets a Fit: the room, its walls, doors to keep clear, and what already stands there."""
import math,json,os,random
import numpy as np
from shapely.geometry import Polygon,Point,box as Box,LineString
from shapely import affinity
from shapely.ops import unary_union
H=os.path.dirname(os.path.abspath(__file__))
# sizes to use until the library says otherwise: width along the wall, depth, height
PSET=set(json.load(open(H+'/plans/period_sets.json')))
class Sizes(dict):
    """a decorated stateroom's piece that has no size of its own yet has the size of the plain mahogany one"""
    def __missing__(s,n):
        if '@' in n: b,p=n.split('@'); l,_,q=p.partition('x'); w,d,h=s[b][:3]; s[n]=(round(w*int(l)/100,3),round(d*int(q or 100)/100,3),h); return s[n]
        b,_,x=n.rpartition('_')
        if x in PSET and b+'_mah' in s: return s[b+'_mah']
        raise KeyError(n)
    def __contains__(s,n):
        n=n.split('@')[0]; b,_,x=n.rpartition('_'); return dict.__contains__(s,n) or x in PSET and dict.__contains__(s,b+'_mah')
SZ=Sizes()
def sizes(s,w,d,h): SZ.update({n:(w,d,h) for n in s.split()})
for X in('mah','oak','wht','sat','wal'):
    for n,w,d,h in(('bed',6.6,3.1,3.4),('bed4',6.7,4.1,3.6),('bunk',6.5,2.6,6.2),('sofa',6.,2.3,2.9),('ws1',2.6,1.7,4.6),('ws2',4.2,1.8,4.8),('dt',3.4,1.6,5.2),('wt',3.2,1.8,3.4),('ward',2.2,1.8,6.6),('ward2',3.6,1.8,6.7),('drawers',3.,1.6,3.2),('taboval',2.4,1.6,2.4),('tabround',3.,3.,2.4),('tabside',1.3,1.3,2.3),('chairarm',2.,2.,3.),('chair',1.5,1.6,3.),('easy',2.5,2.6,3.2),('stool',1.4,1.4,1.5)): SZ[n+'_'+X]=(w,d,h)
sizes('bed_brass',6.6,3.1,4.); sizes('heater',1.6,.5,1.8); sizes('hooks_f',2.,.3,5.8); sizes('mirror_f',1.8,.1,5.6); sizes('fire_f',5.2,1.3,4.4); sizes('cabinet_f',4.,1.5,4.6); sizes('settee_f',4.4,2.2,3.); sizes('trunk',3.2,1.7,1.9); sizes('tidy',1.3,.5,4.6)
sizes('bunk_s',6.3,2.4,6.4); sizes('sofa_s',5.6,2.1,2.8); sizes('ws_s',2.1,1.3,5.8); sizes('mirror_s',1.4,.1,5.8); sizes('ward_s',1.9,1.6,6.6); sizes('hooks_s',2.,.3,5.8); sizes('ladder_s',1.2,.4,5.)
sizes('bunk_t',6.2,2.3,5.4); sizes('ws_t',1.6,1.2,5.6); sizes('seat_t',2.6,1.2,1.6); sizes('hooks_t',1.6,.25,5.8); sizes('bench_t',5.,1.4,2.8); sizes('table_t',5.,2.4,2.5); sizes('bunk_iron',6.2,2.3,5.2); sizes('partition_t',6.,.2,6.4)
sizes('bath_f',5.8,2.5,2.1); sizes('bath_shower',6.,2.6,7.4); sizes('bath_plain',5.6,2.4,2.); sizes('wc_f wc_s wc_t',1.6,2.3,2.8); sizes('stall_f stall_t',2.8,4.6,6.6); sizes('urinal_f urinal_t',2.,1.2,4.4); sizes('basin_f basin_t',2.,1.7,4.8); sizes('mirror_bar',2.,.2,5.8)
sizes('shelf_linen shelf_store shelf_china',4.,1.5,6.6); sizes('bins',4.,2.,3.2); sizes('crates',3.4,2.4,4.); sizes('barrels',4.4,2.2,3.); sizes('sacks',4.2,2.6,3.2); sizes('casks',4.8,2.4,4.6); sizes('meatrail',4.,1.6,7.); sizes('counter_p',4.,2.,3.1); sizes('sink_p',4.,2.,3.6); sizes('hotpress',4.,2.2,3.2); sizes('dresser_p',4.,1.6,6.8); sizes('table_work',6.,2.8,3.); sizes('range_s',5.,3.2,3.4); sizes('table_mess',6.,2.2,2.5); sizes('bench_mess',6.,1.,1.5); sizes('locker',1.,1.5,6.2); sizes('hookrail_c',4.,.3,5.8)
sizes('cot_h',6.4,2.6,3.2); sizes('cabinet_med',2.6,1.2,6.); sizes('desk_c',4.,2.,3.2); sizes('pigeon',4.,1.3,6.4); sizes('safe',2.4,2.2,4.2); sizes('chair_c',1.5,1.6,2.9); sizes('barberchair',2.4,3.4,4.4); sizes('basinbar',2.4,1.6,5.8); sizes('press_print',4.,3.,4.6); sizes('hose',1.8,.6,5.2); sizes('phone',.8,.5,5.4); sizes('ventgrille',1.4,.1,7.2); sizes('sirocco',4.2,4.,5.)
def lib():
    f=H+'/plans/lib.json'
    if os.path.exists(f):
        for n,v in json.load(open(f)).items(): SZ[n]=tuple(v[:3])
lib()
DIR=dict(a=(0,-1),f=(0,1),p=(-1,0),s=(1,0))
class Fit:
    def __init__(s,r,d,H):
        s.r,s.d,s.H=r,d,H; s.g=r.g; s.E=r.edges(); s.keep=[]; s.put=[]; s.rng=random.Random(r.i*7+ord(d[0])); s.K=r.K; x0,y0,x1,y1=s.g.bounds; s.x0,s.y0,s.x1,s.y1=x0,y0,x1,y1
        s.L=[math.dist(*e) for e in s.E]; s.t=[((b[0]-a[0])/l,(b[1]-a[1])/l) for (a,b),l in zip(s.E,s.L)]; s.n=[(-t[1],t[0]) for t in s.t]
        for e,u,w,j in r.doors: s.keep.append(s.quad(e,u-w/2-.05,u+w/2+.05,0,min(w+.25,2.6)))
        ds=sorted(r.doors,key=lambda q:-q[2]); s.door=ds[0] if ds else None; s.din=(-s.n[ds[0][0]][0],-s.n[ds[0][0]][1]) if ds else (0,1)   # the way out
        s.cor=min('afps',key=lambda c:-(DIR[c][0]*s.din[0]+DIR[c][1]*s.din[1])); s.opp=dict(a='f',f='a',p='s',s='p')[s.cor]
        x=(s.x0+s.x1)/2; s.out='p' if x<0 else 's'; s.inn='s' if x<0 else 'p'
    def stairs(s):
        """keep the foot and the head of every small stair clear, and lamps out of the opening above"""
        s.gl=s.g; s.up_=[Polygon(f['out']).buffer(.45) for f in s.r.ups if f.get('out')]
        for f in s.r.wells+s.r.ups:
            q=Polygon(f['out']); ux,uy=f['up']; s.keep+=[q.buffer(.25,join_style=2),affinity.translate(q,-ux*2.6,-uy*2.6) if f in s.r.ups else affinity.translate(q,ux*2.6,uy*2.6)]
            if f in s.r.ups: s.gl=s.gl.difference(q.buffer(.4))
        if s.gl.is_empty or s.gl.area<6: s.gl=s.g
        if s.gl.geom_type!='Polygon': s.gl=max(s.gl.geoms,key=lambda q:q.area)
    def quad(s,e,a,b,d0,d1):
        A=s.E[e][0]; t,n=s.t[e],s.n[e]; P=lambda u,d:(A[0]+t[0]*u+n[0]*d,A[1]+t[1]*u+n[1]*d); return Polygon([P(a,d0),P(b,d0),P(b,d1),P(a,d1)])
    def foot(s,name,x,y,deg,pad=0.):
        w,d=SZ[name][:2]; return affinity.translate(affinity.rotate(Box(-w/2-pad,0,w/2+pad,d+pad),deg,origin=(0,0)),x,y)
    def ok(s,q,tol=.02,pad=0.,keep=True):
        if q.difference(s.g.buffer(tol)).area>.03: return False
        if keep and any(q.intersection(k).area>.05 for k in s.keep): return False
        return all(q.intersection(o).area<.03 for _,o in s.put)
    def add(s,name,x,y,deg,mirror=False,q=None,z=0.): s.put.append(((name,round(x,3),round(y,3),round(z,3),round(deg,2),bool(mirror)),q if q is not None else s.foot(name,x,y,deg)))
    def wall(s,side,minl=.9):
        """the walls on one side (a aft, f forward, p port, s starboard), longest first"""
        v=DIR[side]; return sorted((i for i in range(len(s.E)) if s.L[i]>=minl and -(s.n[i][0]*v[0]+s.n[i][1]*v[1])>.93),key=lambda i:-s.L[i])
    def on(s,name,e,u,d=0.,mirror=False,keep=True,hang=False):
        """stand a piece with its back to wall e, middle at u from the wall's start; False if it does not fit"""
        A=s.E[e][0]; t,n=s.t[e],s.n[e]; x,y=A[0]+t[0]*u+n[0]*d,A[1]+t[1]*u+n[1]*d; deg=math.degrees(math.atan2(-n[0],n[1])); q=s.foot(name,x,y,deg)
        if not hang and not s.ok(q,keep=keep): return False
        if hang and q.difference(s.g.buffer(.05)).area>.05: return False
        s.add(name,x,y,deg,mirror,Polygon() if hang else q); s.last=(e,u); return True
    def pl(s,name,side,near='mid',head=None,far=99.,d=0.,gap=0.,step=.2,keep=True):
        """against the walls of one side, as near as it will go to: 'mid', or a corner named by the side it is on (a f p s), or a number of feet from the wall's start"""
        w=SZ[name][0]
        for e in s.wall(side,w+.02):
            L=s.L[e]; t=s.t[e]
            if near=='mid': c=L/2
            elif isinstance(near,str): v=DIR[near]; c=L-w/2-gap if t[0]*v[0]+t[1]*v[1]>0 else w/2+gap
            else: c=near
            m=False
            if head: v=DIR[head]; m=t[0]*v[0]+t[1]*v[1]>0
            for k in range(int(min(far,L)/step)+1):
                for sg in((1,-1) if k else (1,)):
                    u=min(max(c+sg*k*step,w/2),L-w/2)
                    if s.on(name,e,u,d,m,keep): return True
        return False
    def any(s,name,sides='',near=(),head=None,keep=True):
        for q in sides or 'afps':
            for c in(near or ('a','f','mid') if q in 'ps' else near or ('p','s','mid')):
                if s.pl(name,q,c,head,keep=keep): return True
        return False
    def shut(s,B,need=None,rad=.76):
        """doors nobody gets through when these footprints stand in the room; a visitor takes .74 ft to each side"""
        g=s.g.difference(unary_union(B)) if B else s.g; D=s.r.doors; er=unary_union([g]+[s.quad(e,u-w/2,u+w/2,-1.3,.12) for e,u,w,_ in D]).buffer(-rad,quad_segs=3); P=list(er.geoms) if er.geom_type=='MultiPolygon' else [er]; got=[]
        for e,u,w,_ in D: c=[k for k,p in enumerate(P) if not p.is_empty and p.intersects(s.quad(e,u-w/2,u+w/2,-.6,-.3))]; k=max(c,key=lambda k:P[k].intersection(s.g).area,default=-1); got.append((P[k].intersection(s.g).area if k>=0 else 0.,k))
        if need is None: return got
        main=max(got)[1]; return [k for k,(a,c) in enumerate(got) if a<min(1.5,.5*need[k][0]) or (c!=main and need[k][1]==max(need)[1])]
    def thin(s,name):
        """the same piece a little shorter or narrower: berths and beds were made to fit"""
        b,_,p=name.partition('@'); l,_,q=(p or '100').partition('x'); l,q=int(l),int(q or 100); return [f'{b}@{a}x{c}' for a,c in((max(l-7,72),q),(l,max(q-9,76)),(max(l-7,72),max(q-9,76))) if (a,c)!=(l,q)] if b.startswith(('bed','bunk','sofa','ward')) else []
    def clear(s):
        """no bed or wardrobe in a doorway: what stands in the way moves as little as it can, or is a little smaller"""
        if not s.r.doors or s.g.area>900: return None
        need=s.shut([]); std=[k for k,(p,q) in enumerate(s.put) if not q.is_empty]; blk=lambda p:SZ[p[0]][2]>=1.1 and p[3]<5.; Q={k:s.put[k][1] for k in std}; B=lambda M:[q for k,q in M.items() if blk(s.put[k][0])]; bad=s.shut(B(Q),need)
        bad=[k for k in bad if need[k][0]>2.5]
        if not bad: return None
        hung=[s.foot(*p[:3],p[4]) for p,q in s.put if q.is_empty and p[0] not in('heater',) and p[3]<6]; wl=[Polygon(f['out']).buffer(.2) for f in s.r.wells+s.r.ups if f.get('out')]; lane=unary_union([s.quad(*s.r.doors[k][:1],s.r.doors[k][1]-s.r.doors[k][2]/2,s.r.doors[k][1]+s.r.doors[k][2]/2,0,2.4) for k in bad]); mid=lambda q:(q.centroid.x,q.centroid.y)
        def home(k):   # the wall it stands against
            n,x,y,z,dg,m=s.put[k][0]; a=math.radians(dg); v=(-math.sin(a),math.cos(a)); return next((e for e in range(len(s.E)) if s.n[e][0]*v[0]+s.n[e][1]*v[1]>.97 and abs((x-s.E[e][0][0])*s.n[e][0]+(y-s.E[e][0][1])*s.n[e][1])<.7),None)
        def places(k):
            p=s.put[k][0]; h=home(k); c0=mid(Q[k]); out=[]
            for i,nm in enumerate([p[0]]+s.thin(p[0])):
                W,D,H_=SZ[nm][:3]
                if h is None:
                    for dx in range(-7,8):
                        for dy in range(-7,8): x,y=p[1]+dx*.4,p[2]+dy*.4; out.append((math.hypot(dx,dy)*.4,(nm,x,y,p[3],p[4],p[5]),s.foot(nm,x,y,p[4])))
                    break
                for e in range(len(s.E)):
                    L=s.L[e]
                    if L<W+.03: continue
                    for t in range(int((L-W-.04)/.2)+2):
                        u=min(W/2+.02+t*.2,L-W/2-.02); A=s.E[e][0]; x,y=A[0]+s.t[e][0]*u,A[1]+s.t[e][1]*u; dg=math.degrees(math.atan2(-s.n[e][0],s.n[e][1])); q=s.foot(nm,x,y,dg); m=p[5]
                        if e!=h and p[0].startswith(('bed','bunk')): f=lambda sg:min(math.hypot(x+sg*s.t[e][0]*W/2-(s.E[d[0]][0][0]+s.t[d[0]][0]*d[1]),y+sg*s.t[e][1]*W/2-(s.E[d[0]][0][1]+s.t[d[0]][1]*d[1])) for d in s.r.doors); m=f(1)>f(-1)
                        c=math.dist(c0,mid(q))*(1+.08*W)+(2.5 if e!=h else 0)+.6*(i>0)+.3*i+(3. if H_>4.6 and any(i_==e and abs(s_-u)<(W+w_)/2 for i_,s_,w_,*_ in s.r.ports) else 0); out.append((c,(nm,x,y,p[3],dg,m),q))
            hk=[h_ for h_ in hung if h_.intersection(Q[k]).area<.02]; return sorted((o for o in out if o[2].difference(s.g.buffer(.02)).area<.03 and not any(o[2].intersection(h_).area>.03 for h_ in hk+wl)),key=lambda o:o[0])
        was={(a,b):Q[a].intersection(Q[b]).area for a in Q for b in Q if a!=b}; hit=lambda k,q,j,o:q.intersection(o).area>=max(.03,was[k,j]+.02); near=sorted((k for k in std if blk(s.put[k][0]) and Q[k].distance(lane)<1.),key=lambda k:Q[k].area); best=None; PL={}
        for k in near:
            PL[k]=places(k); M=dict(Q)
            for c,p,q in PL[k]:
                if best and c>=best[0]: break
                if any(hit(k,q,j,o) for j,o in Q.items() if j!=k): continue
                M[k]=q
                if not [z for z in s.shut(B(M),need) if z in bad or z not in bad and need[z][0]>2.5]: best=(c,{k:(p,q)}); break
        if not best or best[0]>4.:   # two or more pieces change places, the largest chosen first
            order=sorted(set(near)|{k for k in std if Q[k].distance(lane)<4.5},key=lambda k:-Q[k].area)[:6]; rest={k:q for k,q in Q.items() if k not in order}; beam=[(0.,{})]
            inner=unary_union([s.quad(e,u-w/2+.3,u+w/2-.3,-.1,1.7) for e,u,w,_ in s.r.doors])
            for k in order:
                nx=[]; P_=PL.get(k) or places(k)
                for c0,M in beam:
                    n=0
                    for c,p,q in P_:
                        if blk(p) and q.intersection(inner).area>.12: continue
                        if any(hit(k,q,j,o) for j,o in rest.items()) or any(hit(k,q,j,v[1]) for j,v in M.items() if v): continue
                        nx.append((c0+c,{**M,k:(p,q)})); n+=1
                        if n>=14: break
                    nx.append((c0+(6+Q[k].area*.8 if s.put[k][0][0].startswith(('chair','drawers','tab','trunk','shelf','stall','urinal','heater','easy','stool')) else 60),{**M,k:None}))
                beam=sorted(nx,key=lambda b:b[0])[:160]
            for c,M in beam:
                if best and c>=best[0]: break
                T={**rest,**{k:v[1] for k,v in M.items() if v}}
                if not [z for z in s.shut(B(T),need) if need[z][0]>2.5]: best=(c,M); break
        if not best:   # among store shelves the one that stands in the way is simply not put there
            cut=[k for k in near if s.put[k][0][0].startswith(('shelf_store','crate','sack','cask','bin_','case_')) and Q[k].distance(lane)<.6]
            if not cut: return [('CANNOT',[s.put[k][0][0] for k in near])]
            out=[(s.put[k][0][0],'left out') for k in cut]
            for k in cut: s.put[k]=None
            s.put=[v for v in s.put if v]; return out
        out=[]
        for k,v in best[1].items():
            p0=s.put[k][0]
            if v is None: out.append((p0[0],'left out')); s.put[k]=None; continue
            p,q=v; mv=math.dist(mid(Q[k]),mid(q))
            if mv>.05 or p[0]!=p0[0]: out.append((p0[0],p[0] if p[0]!=p0[0] else '',round(mv,1),'other wall' if abs((p[4]-p0[4]+180)%360-180)>5 else ''))
            s.put[k]=((p[0],round(p[1],3),round(p[2],3),round(p[3],3),round(p[4],2),bool(p[5])),q)
        s.put=[v for v in s.put if v]; return out
    def layout(s,T):
        """pieces measured on White Star's plan set out together: every one on the wall and in the order the plan prints, moved or made smaller only as far as our walls and doorways force it.
        T: [what, names from the printed size downwards, edge or None, u or (x,y), degrees, mirror]. Returns what found no place"""
        lane=unary_union([s.quad(e,u-min(.86,w/2),u+min(.86,w/2),-.1,1.6) for e,u,w,_ in s.r.doors]) if s.r.doors else Polygon(); fl=unary_union([Polygon(f['out']).buffer(.2) for f in s.r.wells+s.r.ups if f.get('out')]) if s.r.wells+s.r.ups else Polygon(); g=s.g.buffer(.02); need=s.shut([]) if s.r.doors else []; L_=[]; CP={}
        OUT=dict(bed1=90,bed3=90,bed12=90,basin1=40,basin2=40,sofa=25,settee=25,dt=26,w=19,sb=19,d=13,table=8,round=9,chair=8,stand=6); LOOSE=('chair','table','round','stand')
        free=lambda nm,q:q.difference(g).area<=.04 and q.intersection(fl).area<=.03 and (SZ[nm][2]<1.1 or q.intersection(lane).area<=.04)
        for i,(what,N,e,u,dg,m) in enumerate(T):
            C=[]; big=what[:3]=='bed' or what in('sofa','settee'); D0=SZ[N[0]][1]; a0=math.radians(dg); b0=(s.E[e][0][0]+s.t[e][0]*u,s.E[e][0][1]+s.t[e][1]*u) if e is not None else u; CP[i]=(b0[0]-math.sin(a0)*D0/2,b0[1]+math.cos(a0)*D0/2)
            for k,nm in enumerate(N):
                if big and k not in(0,2,3,5,7): continue   # the sizes between are tried at the end
                W,D,H_=SZ[nm][:3]; sh=k*(.4 if big else .3)
                if e is not None:
                    A=s.E[e][0]; t,n=s.t[e],s.n[e]; L=s.L[e]
                    if L<W-.05: continue
                    for q in ((0,.3,-.3,.7,-.7,1.2,-1.2,-9,9) if big else (*np.arange(-2.4,2.41,.1),-9,9)):   # flush with either end of the wall too
                        v=min(max(u+q,W/2+.01),L-W/2-.01) if L>W+.02 else L/2; c=abs(v-u)*(1.3 if big else 1.)+max(0,abs(v-u)-.9)*1.5+sh; C.append((round(c,3),nm,A[0]+t[0]*v,A[1]+t[1]*v,dg,m))
                else: C+=[(round(math.hypot(qx,qy)*.7+sh,3),nm,u[0]+qx,u[1]+qy,dg,m) for qx in np.arange(-1.2,1.21,.3) for qy in np.arange(-1.2,1.21,.3)]
            if what=='chair':   # a chair can stand anywhere, best near its place
                C+=[(1.2+math.hypot(qx,qy)*.6,N[0],b0[0]+qx,b0[1]+qy,dg,m) for qx in np.arange(-3.6,3.61,.45) for qy in np.arange(-3.6,3.61,.45)]+[(1.6+(math.hypot(qx,qy)*.45 if math.hypot(qx,qy)<6 else 2.7+math.hypot(qx,qy)*.1),N[0],b0[0]+qx,b0[1]+qy,dg+tw,m) for qx in np.arange(-15.,15.1,.75) for qy in np.arange(-9.,9.1,.6) for tw in(0,90)]
            seen=set(); K=[]
            for c in sorted(C,key=lambda c:c[0]):
                key=(c[1],round(c[2],2),round(c[3],2),c[4])
                if key in seen: continue
                seen.add(key); q=s.foot(c[1],c[2],c[3],c[4])
                if free(c[1],q): K.append((c[0],c[1:],q))
                if len(K)>=(560 if what=='chair' else 200): break
            if what in('w','d','dt','sb'):   # in the same corner with its back to the other wall (the print does not say which is its back); and rather against another wall than not at all
                for f in range(len(s.E)):
                    if f==e: continue
                    dg_=math.degrees(math.atan2(-s.n[f][0],s.n[f][1]))
                    for k,nm in enumerate(N):
                        W,D=SZ[nm][:2]
                        for j,v in enumerate([W/2+.02,s.L[f]-W/2-.02,*np.arange(W/2+.2,s.L[f]-W/2-.02,.2)] if s.L[f]>W+.04 else []):
                            x,y=s.E[f][0][0]+s.t[f][0]*v,s.E[f][0][1]+s.t[f][1]*v; z=math.hypot(x+s.n[f][0]*D/2-CP[i][0],y+s.n[f][1]*D/2-CP[i][1])
                            if z>1.2 and (k>2 or j%2): continue
                            q=s.foot(nm,x,y,dg_)
                            if free(nm,q) and all(abs(s_-v)>(W+w_)/2-.1 for i_,s_,w_,*_ in s.r.ports if i_==f): K.append(((.5+z if z<=1.2 else {'d':8,'dt':13}.get(what,11)+z*.4)+k*.3,(nm,x,y,dg_,m),q))
            L_.append((SZ[N[0]][0]*SZ[N[0]][1],i,K,OUT.get(what,8),big,what))
        L_.sort(key=lambda q:(0 if q[4] else 1 if q[5] in('w','d','sb') else 3 if q[5] in LOOSE else 2,-q[0])); LO=[q for q in L_ if q[5] in LOOSE]; L_=[q for q in L_ if q[5] not in LOOSE]; n=len(L_); CO=[np.array([c for c,*_ in q[2]]+[q[3]]) for q in L_]; box=[]
        for q in L_: box.append(np.array([[p[1]-math.sin(math.radians(p[3]))*SZ[p[0]][1]/2,p[2]+math.cos(math.radians(p[3]))*SZ[p[0]][1]/2,math.radians(p[3]),SZ[p[0]][0]/2,SZ[p[0]][1]/2] for _,p,_ in q[2]]+[[1e4+9*len(box),1e4,0,.1,.1]]))
        def hit(A,B):   # rectangles that stand in one another by more than a hair: no line between them
            dx,dy=B[None,:,0]-A[:,None,0],B[None,:,1]-A[:,None,1]; r=np.ones(dx.shape,bool)
            for C,M in((A[:,None],B[None]),(B[None],A[:,None])):
                co,si=np.cos(C[...,2]-M[...,2]),np.sin(C[...,2]-M[...,2])
                for ax,h,k in((0,3,(3,4)),(1,4,(4,3))):
                    ux,uy=(np.cos(C[...,2]),np.sin(C[...,2])) if ax==0 else (-np.sin(C[...,2]),np.cos(C[...,2])); r&=np.abs(dx*ux+dy*uy)<C[...,h]+np.abs(co)*M[...,k[0]]+np.abs(si)*M[...,k[1]]-.03
            return r
        def bins(q):   # which candidates stand in nearly the same place
            B={}
            for k,(_,p,_) in enumerate(q[2]): B.setdefault((round(p[1]/.45),round(p[2]/.45),round(p[3])),[]).append(k)
            L=list(B.values())+[[len(q[2])]]; m=max(map(len,L)); return np.array([l+[l[-1]]*(m-len(l)) for l in L])
        def spread(c,P,k):
            m=c[:,P].min(2) if c.shape[0]*P.size<4e7 else np.vstack([c[i:i+500][:,P].min(2) for i in range(0,len(c),500)]); k=min(k,m.shape[1]); z=np.argpartition(m,k-1,1)[:,:k]; a=np.repeat(np.arange(len(c)),k); z=z.ravel(); w=m[a,z]<1e8; a,z=a[w],z[w]; return a,P[z,c[a[:,None],P[z]].argmin(1)]
        BN=[bins(q) for q in L_]
        HIT={(i,j):hit(box[i],box[j]) for i in range(n) for j in range(i+1,n)}; ST=np.zeros((1,0),int); c0=np.zeros(1); G=np.zeros(1,int)   # G: which way the beds stand
        for j in range(n):
            ok=np.ones((len(ST),len(CO[j])),bool)
            for i in range(j): ok&=~HIT[i,j][ST[:,i]]
            c=np.where(ok,c0[:,None]+CO[j][None],1e9)
            if L_[j][4]: a,b=np.nonzero(c<1e8)
            else:   # every layout goes on with its eight best places for this piece, half a foot apart; every way the beds stand keeps its best layouts
                a,b=spread(c,BN[j],8)
            f=c[a,b]; z=np.argsort(f,kind='stable'); a,b,f=a[z],b[z],f[z]; g_=G[a]*(len(CO[j])+1)+b if L_[j][4] else G[a]; _,g_=np.unique(g_,return_inverse=True); g_=g_.ravel()
            if len(f)>7000:
                o_=np.argsort(g_,kind='stable'); st=np.r_[0,np.nonzero(np.diff(g_[o_]))[0]+1]; rk=np.empty(len(f),int); rk[o_]=np.arange(len(f))-np.repeat(st,np.diff(np.r_[st,len(f)])); keep=(rk<max(1,5000//len(st)))|(np.arange(len(f))<2500); a,b,f,g_=a[keep][:9000],b[keep][:9000],f[keep][:9000],g_[keep][:9000]
            ST=np.hstack([ST[a],b[:,None]]); c0=f; G=g_
        best=None; pick=lambda t:[(L_[j][1],*L_[j][2][k][1:]) for j,k in enumerate(t) if k<len(L_[j][2])]; solid=lambda M:[q for _,p,q in M if SZ[p[0]][2]>=1.1]; bad=lambda M:need and [z for z in s.shut(solid(M),need,.8) if need[z][0]>2.5]
        order=list(range(min(300,len(ST)))); seen=set()
        for i in range(300,len(ST)):   # then the best of every group that differs in how the beds stand and against which wall the others
            key=(int(G[i]),)+tuple(None if ST[i,j]>=len(L_[j][2]) else round(L_[j][2][ST[i,j]][1][3]) for j in range(n) if not L_[j][4])
            if key not in seen: seen.add(key); order.append(i)
            if len(order)>=1000: break
        good=[]; tests=0; low=sum(min(float(q[2][0][0]) if q[2] else 1e9,q[3]) for q in LO)
        for i_ in order:
            if len(good)>=(100 if LO else 1) or (good and best and float(c0[i_])+low>=best[0]): break
            M=pick(ST[i_])
            if bad(M): continue
            good.append(i_); tot=float(c0[i_])
            for _,i,K,o,_,_ in LO:   # the largest first, each at the nearest place where nobody has to climb over it
                T_=[q for *_,q in M]; got=None
                for c,p,q in K:
                    if c>=o or tests>6000 or (best and tot+c>=best[0]): break
                    if any(q.intersection(o2).area>.03 for o2 in T_): continue
                    tests+=1
                    if not bad(M+[(i,p,q)]): got=(c,p,q); break
                if got: M=M+[(i,got[1],got[2])]; tot+=got[0]
                else: tot+=o
            if best is None or tot<best[0]: best=[tot,M]
        if best is None: best=[float(c0[0])+100,pick(ST[0])]
        for h,(i,p,q) in enumerate(best[1]):   # a bed as long as there is room for
            N=T[i][1]; k=N.index(p[0]) if p[0] in N else 0
            if not(T[i][0][:3]=='bed' or T[i][0] in('sofa','settee')) or k==0 or best[0]>=100 or T[i][2] is None: continue
            t=s.t[T[i][2]]; others=unary_union([o for z,(_,_,o) in enumerate(best[1]) if z!=h]).buffer(-.02); done=False
            for k2 in range(k):
                for dl in(0,.1,-.1,.2,-.2,.3,-.3,.4,-.4):
                    x,y=p[1]+t[0]*dl,p[2]+t[1]*dl; q2=s.foot(N[k2],x,y,p[3])
                    if free(N[k2],q2) and q2.intersection(others).area<.02:
                        M=list(best[1]); M[h]=(i,(N[k2],x,y,*p[3:]),q2)
                        if not bad(M): best=[best[0]-(k-k2)*.4,M]; done=True; break
                if done: break
        for i,(nm,x,y,dg,m),q in best[1]: s.add(nm,x,y,dg,m,q)
        s.moved=[T[i][0] for i,p,q in best[1] if T[i][0]!='chair' and math.hypot(p[1]-math.sin(math.radians(p[3]))*SZ[p[0]][1]/2-CP[i][0],p[2]+math.cos(math.radians(p[3]))*SZ[p[0]][1]/2-CP[i][1])>1.9]
        s.lay=best[1]; s.cost=round(best[0],2); got={i for i,*_ in best[1]}; return [T[i][0] for i in range(len(T)) if i not in got]
    def free(s,name,x,y,deg,mirror=False,keep=True):
        """standing free, x y the middle of its back edge"""
        q=s.foot(name,x,y,deg)
        if not s.ok(q,keep=keep): return False
        s.add(name,x,y,deg,mirror,q); return True
    def before(s,name,d=.25,turn=180.,shift=0.,keep=True):
        """in front of the piece placed last, facing it (turn 180) or sharing its back"""
        (n0,x,y,z,deg,m),_=s.put[-1]; w0,d0=SZ[n0][:2]; w,dd=SZ[name][:2]; a=math.radians(deg); f=(-math.sin(a),math.cos(a)); r=(math.cos(a),math.sin(a)); k=d0+d+(dd if turn==180. else 0); return s.free(name,x+f[0]*k+r[0]*shift,y+f[1]*k+r[1]*shift,deg+turn,keep=keep)
    def rows(s,name,gap=2.5,back=True,n=999,margin=.1,longways=None,m=None):
        """fill the floor with rows, back to back, leaving aisles"""
        w,dp=SZ[name][:2]; best=[]
        for dg in((0,90) if longways is None else ((0,) if longways=='x' else (90,))):
            g=affinity.rotate(s.g,-dg,origin=(0,0)); X0,Y0,X1,Y1=g.bounds
            for first in(0,1):
                for sh in np.arange(0,gap+.01,.5):
                    got=[]; y=Y0+margin+sh; single=first
                    while y+dp<=Y1:
                        k=1 if single else 2; single=0
                        for j in range(k):
                            yy=y+dp if j==0 and k==2 else y; dd=180 if j==0 and k==2 else 0
                            if k==2 and j==1: yy=y+dp
                            x=X0+margin+w/2
                            while x+w/2<=X1:
                                p=affinity.rotate(Point(x,yy),dg,origin=(0,0)); q=s.foot(name,p.x,p.y,dd+dg)
                                if s.ok(q) and not any(q.intersection(o).area>.03 for _,o in got): got.append(((name,p.x,p.y,dd+dg),q)); x+=w+.12
                                else: x+=.25
                        y+=dp*k+gap
                    if len(got)>len(best): best=got
        for (nm,x,y,dg),q in best[:n]: s.add(nm,x,y,dg,False,q)
        return len(best)
    def lampat(s,name=None,n=1):
        """ceiling lamps: one in the middle of the clear floor, or several along the room"""
        name=name or s.K['lamp']; g=getattr(s,'gl',s.g); x0,y0,x1,y1=g.bounds; w,h=x1-x0,y1-y0; nx=max(1,round(w/11.)); ny=max(1,round(h/11.)); out=[]
        for i in range(nx):
            for j in range(ny):
                c=Box(x0+w*i/nx,y0+h*j/ny,x0+w*(i+1)/nx,y0+h*(j+1)/ny).intersection(g)
                if c.area<18 and nx*ny>1: continue
                c=c if c.geom_type=='Polygon' else max(c.geoms,key=lambda q:q.area); p=c.centroid if c.contains(c.centroid) else c.representative_point(); out.append((name,round(p.x,2),round(p.y,2),0.))
        s.r.lamps+=[s.hung(q) for q in out]
    def hung(s,q,along=None):
        """no lamp hangs in the opening of a stair: it moves along the passage to the next piece of ceiling, or the light comes down from the deck above ('~': light without a fitting)"""
        U=getattr(s,'up_',[]); bad=lambda x,y:any(u.contains(Point(x,y)) for u in U)
        if not bad(q[1],q[2]): return q
        for d in(np.arange(.5,6.,.5) if along else ()):
            for k in(1,-1):
                x,y=q[1]+along[0]*d*k,q[2]+along[1]*d*k
                if not bad(x,y) and s.g.contains(Point(x,y).buffer(.4)): return (q[0],round(x,2),round(y,2),q[3])
        return ('~'+q[0],*q[1:])
def rects(g,mina=3.,most=60):
    """cover a squared-up outline with big rectangles, largest first"""
    out=[]; g=g.buffer(0)
    for _ in range(most):
        if g.is_empty or g.area<mina: break
        P=[p for q in(g.geoms if hasattr(g,'geoms') else [g]) if q.geom_type=='Polygon' for h in [q.exterior,*q.interiors] for p in h.coords]; xs=sorted({round(p[0],2) for p in P}); ys=sorted({round(p[1],2) for p in P}); nx,ny=len(xs)-1,len(ys)-1
        from shapely import contains_xy
        cx=np.array([(a+b)/2 for a,b in zip(xs,xs[1:])]); cy=np.array([(a+b)/2 for a,b in zip(ys,ys[1:])]); X,Y=np.meshgrid(cx,cy); I=contains_xy(g,X.ravel(),Y.ravel()).reshape(Y.shape); best=(0,)
        for a in range(ny):
            run=np.ones(nx,bool)
            for b in range(a,ny):
                run&=I[b]
                if not run.any(): break
                hh=ys[b+1]-ys[a]; i=0
                while i<nx:
                    if not run[i]: i+=1; continue
                    j=i
                    while j<nx and run[j]: j+=1
                    A=(xs[j]-xs[i])*hh
                    if A>best[0]: best=(A,xs[i],ys[a],xs[j],ys[b+1])
                    i=j
        if best[0]<mina: break
        out.append(best[1:]); g=g.difference(Box(*best[1:]).buffer(.01))
    return out
# ================= recipes
R={}
def rec(f): R[f.__name__]=f; return f
@rec
def none(f): pass
@rec
def corr(f):
    nm=f.K['lamp']; gap=dict(f_corr=13.,s_corr=12.,t_corr=14.).get(f.K['st'],15.)
    for x0,y0,x1,y1 in rects(f.g,14.):
        w,h=x1-x0,y1-y0; n=max(1,round(max(w,h)/gap)); 
        for i in range(n):
            t=(i+.5)/n; x,y=(x0+w*t,(y0+y1)/2) if w>h else ((x0+x1)/2,y0+h*t)
            if all(math.hypot(x-a[1],y-a[2])>gap*.55 for a in f.r.lamps): f.r.lamps.append(f.hung((nm,round(x,2),round(y,2),0. if h>w else 90.),(1,0) if w>h else (0,1)))
@rec
def lobby(f): f.lampat()
def pick(f,*names): return f.rng.choice(names)
SETS='mah oak wht sat wal'.split()
def setof(f):
    if getattr(f.r,'per',None): return f.r.per
    c=(f.r.cab or {}).get('n','')
    if f.d in 'AE' or (f.d=='D'): return 'mah' if f.rng.random()<.75 else 'oak'
    return f.rng.choice(['oak','mah','wht','wht','sat','wal'])
@rec
def cabin_f(f):
    X=setof(f); c=f.r.cab or {}; t,s=c.get('t',''),c.get('s',''); q=lambda n:n+'_'+X; f.r.set=X; O=dict(a='f',f='a',p='s',s='p'); co,op=f.cor,f.opp
    four=c.get('n','') in {str(i) for i in(57,59,61,*range(63,95),96,98,100,102)} and f.d=='C'; bed=q('bed4' if four else 'bed'); done=False
    if t=='S1' and len(s)==2:
        a,b=s; f.pl(bed,co,a,a); f.pl(q('bed'),op,b,b); f.pl(q('sofa'),a,'mid',O[co]); f.before(q('taboval'),.3); f.pl(q('ward2'),a if b!=a else O[a],op) or f.any(q('ward')); f.pl(q('dt'),O[a],op); f.pl(q('ws1'),O[a],co); f.any(q('chairarm'),near=('mid',)); done=True
    elif t=='S2' and len(s)==4:
        a,b,w,ws=s; f.pl(bed,co,a,a); f.pl(q('bed'),op,b,b); f.pl(q('ws1'),ws,op); f.pl(q('ward'),ws,op); f.pl(q('wt'),w,'mid') and f.before(q('chair'),.0); f.any(q('dt')); f.pl(q('tabside'),co,a); done=True
    elif t=='S3' and s:
        a=s[0]; f.pl(bed,co,a,a); e=f.last[0] if f.put else 0
        (n0,x,y,z,dg,m),_=f.put[-1]; n=f.n[e]; f.free(q('bed'),x+n[0]*(SZ[n0][1]+1.7),y+n[1]*(SZ[n0][1]+1.7),dg,m); f.pl(q('sofa'),a,op); f.pl(q('wt'),op,O[a]) and f.before(q('chair'),.0); f.pl(q('ws1'),O[a],'mid'); f.pl(q('dt'),O[a],op); f.any(q('ward2')) or f.any(q('ward')); done=True
    elif t=='SR':
        f.pl('fire_f','a',f.inn); f.pl(q('sofa'),co,'f'); f.pl(q('cabinet') if q('cabinet') in SZ else 'cabinet_f','f','mid'); f.pl('settee_f',op,'f'); f.pl(q('wt'),'f',op) and f.before(q('chair'),0.); x,y=(f.x0+f.x1)/2,(f.y0+f.y1)/2; f.free(q('tabround'),x,y-1.5,0)
        for dg in(0,90,180,270): a=math.radians(dg); f.free(q('chairarm'),x+math.sin(a)*3.7,y-math.cos(a)*3.7,dg+0.)
        f.pl(q('easy'),op,'a'); done=True
    elif t in('I1','I2','I3','I4') and s:
        a=s[0]
        if a not in 'afps' or a in(co,op): a=(set('af') if co in 'ps' else set('ps')).pop()
        b=O[a]
        if t=='I1': f.pl(q('bunk'),co,a,a); f.pl(q('bed'),op,a,a); f.pl(q('sofa'),a,'mid'); f.pl(q('ws2'),b,'mid') or f.pl(q('ws1'),b,'mid'); f.pl(q('dt'),b,op); f.any(q('ward'),co+b+a); f.any(q('chair'))
        elif t in('I2','I4'): f.pl(bed,co,a,a); f.pl(q('bed'),op,a,a); f.pl(q('ws2'),b,'mid') or f.pl(q('ws1'),b,'mid'); f.pl(q('dt'),a,'mid') or f.any(q('dt')); f.any(q('ward')); f.any(q('chair'))
        else: f.pl(bed,co,a,a); f.pl(q('sofa'),op,a); f.pl(q('dt'),a,'mid'); f.pl(q('ws1'),b,op); f.any(q('ward'),b+co+op); f.any(q('chair'))
        done=True
    elif t in('TH','EH'):
        f.pl(bed,f.out,'a','a') or f.pl(bed,f.out,'f','f'); f.pl(q('bunk'),f.inn,'mid') or f.any(q('bunk')); f.any(q('ws1'),'af'); f.any(q('dt'),'af'); f.any(q('ward')); f.any(q('chair')); done=True
    elif t in('TI','EI'):
        f.pl(q('bunk'),f.inn,'mid'); f.pl(q('bed'),f.out,'mid'); f.any(q('ws1'),'af'); f.any(q('dt')); f.any(q('ward')); f.any(q('chair')); done=True
    elif t=='EN': f.pl(q('bunk'),op,'mid') or f.any(q('bunk')); f.any(q('sofa')); f.any(q('ws1')); f.any(q('ward')); f.any(q('dt')); done=True
    elif t=='FR':
        f.pl(bed,'p','a','a') or f.any(bed); f.pl(q('bed'),'s','a','a') or f.any(q('bed')); f.pl(q('ws1'),'f','mid') or f.any(q('ws1')); f.any(q('dt')); f.any(q('ward')); f.any(q('chair')); done=True
    elif t in('AS','AT'):
        f.pl(bed,f.inn if co!=f.inn else f.out,'mid') or f.any(bed); 
        if t=='AT': f.any(q('bunk'))
        f.any(q('sofa'),f.out+op); f.any(q('ws1')); f.any(q('dt')); f.any(q('ward')); f.any(q('chair')); done=True
    if not done or not any(p[0][0].startswith(('bed','bunk')) for p in f.put):
        n=dict(F1=1,F2=2,F3=3,F4=4).get(f.r.k,0)
        if f.r.k=='F-SITTING': f.pl('fire_f','a','mid') or f.any('fire_f'); f.any(q('sofa')); f.any(q('wt')) and f.before(q('chair'),0.); f.any(q('easy')); f.any(q('easy')); f.any('cabinet_f'); f.free(q('tabround'),(f.x0+f.x1)/2,(f.y0+f.y1)/2-1.5,0)
        else:
            f.any(bed,op+f.out); n-=1
            if n>=2: n-=2 if f.any(q('bunk')) else 0
            if n>=1: f.any(q('bed'))
            f.any(q('ws1')); f.any(q('ward')); f.any(q('dt')); f.any(q('sofa')); f.any(q('chair'))
    f.any('heater',near=('mid',)); f.lampat()
MENU=dict(ward=(('ward15',90),('ward15',100),('ward15',110),('ward',80),('ward',90),('ward',100),('ward',110),('ward2',80),('ward2',90),('ward2',100)),dt=(('dt26',80),('dt26',90),('dt26',100),('dt',100),('dt',110)),drawers=(('drawers17',90),('drawers17',100),('drawers17',110),('drawers22',90),('drawers22',100),('drawers22',110),('drawers',90),('drawers',100),('drawers',110)),
 ws1=(('ws1',80),('ws1',90),('ws1',100),('ws1',110)),ws2=(('ws2',80),('ws2',90),('ws2',100)),sofa=tuple(('sofa',k) for k in(75,85,95,100,105,115)),ward_s=tuple(('ward_s',k) for k in(70,80,90,100,110)),ws_s=tuple(('ws_s',k) for k in(80,90,100,110)),sofa_s=tuple(('sofa_s',k) for k in(80,90,100,110)))
def printed(n,X,long,deep):
    """the library piece nearest to the size White Star's plan prints, a little scaled where that is needed"""
    nm=lambda b:b if b in SZ else b+'_'+X
    if n in('bed','bed4'): return min(((nm(b)+(f'@100x{q}' if q!=100 else '')) for b,q in(('bed',81),('bed',90),('bed',100),('bed4',90),('bed4',100)) if nm(b) in SZ),key=lambda v:abs(SZ[v][1]-deep))
    if n not in MENU: return nm(n)
    C=[(b,k) for b,k in MENU[n] if dict.__contains__(SZ,nm(b))] or [(n,k) for k in(70,80,90,100,110)]; b,k=min(C,key=lambda c:(abs(SZ[nm(c[0])][0]*c[1]/100-long),abs(c[1]-100))); q=90 if n!='sofa' and deep<.92*SZ[nm(b)][1] else 100
    return nm(b)+('' if k==q==100 else f'@{k}x{q}')
WORD=dict(bed1='bed',bed3='bed',bed12='bunk',sofa='sofa',settee='settee_f',chaise='chaise',table='tabside',round='tabround',dt='dt',basin1='ws1',basin2='ws2',w='ward',d='drawers',chair='chair',heater='heater',sb='cabinet_f',wt='wt',fire='fire_f',stand='tabside',tub='bath_f',wc='wc_f',bidet='wc_f')
@rec
def plan_furn(f):
    """the furniture exactly where the plan shows it: what, x from, x to, y from, y to, the side its back is on"""
    X=setof(f); f.r.set=X; door=None
    if f.door: e,u,w,_=f.door; A=f.E[e][0]; door=(A[0]+f.t[e][0]*u,A[1]+f.t[e][1]*u)
    if any(len(q)>6 for q in f.r.furn):   # measured on the plan of December 1911
        T=[]
        for what,x0,x1,y0,y1,b,*_ in f.r.furn:
            w,h=x1-x0,y1-y0; long,deep=(h,w) if b in 'ps' else (w,h); n=WORD[what]; S_=f.K.get('cls')=='s'
            if S_: n=dict(bed12='bunk_s',bed1='bunk_s',bed3='bunk_s',sofa='sofa_s',w='ward_s',basin1='ws_s',basin2='ws2_s').get(what,n)
            if n=='bed' and deep>3.55: n='bed4'
            if n=='tabside' and max(w,h)>1.9: n='taboval'
            if n[:2]=='ws' and f.r.k in('BATHWC','BR','WC','F-LAV'): n='basin_f'
            if n in('taboval','tabround'): k_=int(min(max(round(max(w,h)/SZ[n+'_'+X][0]*10)*10,60),130)); n=n+'_'+X+(f'@{k_}x{k_}' if k_!=100 else '')
            nm=printed(n,X,long,deep) if n!='basin_f' and n[:4]!='tabo' and n[:4]!='tabr' else n; nm=nm if nm in SZ else ('sofa_' if n=='chaise' else 'tabside_')+X; b0,_,pc=nm.partition('@'); l,_,q=(pc or '100').partition('x'); l,q=int(l),int(q or 100); N=[nm]
            if what[:3]=='bed': N+=[f'{b0}@{a}x{min(q,z)}' for a,z in((96,q),(93,q),(90,q),(93,81),(90,81),(87,81),(84,78))]
            elif what in('sofa','settee','w','d','dt','basin1','basin2','sb') and n!='basin_f': N+=[f'{b0}@{round(l*a)}x{round(q*z)}' for a,z in((.92,1),(.85,1),(1,.9),(.85,.9),(1,.8),(.78,.9),(.85,.8),(.7,.9)) if SZ[b0][0]*l*a/100>(1.15 if what=='w' else 1.4)]
            x,y=dict(p=(x0,(y0+y1)/2),s=(x1,(y0+y1)/2),a=((x0+x1)/2,y0),f=((x0+x1)/2,y1))[b]; e_=None
            if what not in('chair','table','round','stand') or min(abs((x-f.E[e][0][0])*f.n[e][0]+(y-f.E[e][0][1])*f.n[e][1]) for e in range(len(f.E)))<.15:
                for e in f.wall(b,.9):
                    A=f.E[e][0]; t,n_=f.t[e],f.n[e]; u=(x-A[0])*t[0]+(y-A[1])*t[1]; k=(x-A[0])*n_[0]+(y-A[1])*n_[1]
                    if abs(k)<1.1 and -.6<u<f.L[e]+.6 and (e_ is None or abs(k)<e_[2]): e_=(e,u,abs(k))
            nx,ny=dict(p=(1,0),s=(-1,0),a=(0,1),f=(0,-1))[b]; t=f.t[e_[0]] if e_ else (ny,-nx); dg=math.degrees(math.atan2(-f.n[e_[0]][0],f.n[e_[0]][1])) if e_ else math.degrees(math.atan2(-nx,ny)); W=SZ[nm][0]
            r=[f.g.exterior.distance(Point(x+t[0]*k*W/2,y+t[1]*k*W/2)) for k in(-1,1)]; far=[0,0] if not door else [math.hypot(x+t[0]*k*W/2-door[0],y+t[1]*k*W/2-door[1]) for k in(-1,1)]; mir=(r[1]<r[0]) if abs(r[0]-r[1])>1.2 else far[1]>far[0]
            T.append((what,N,e_[0] if e_ else None,e_[1] if e_ else (x,y),dg,mir))
        for what in f.layout(T): MISS.append((f.d,(f.r.cab or {}).get('n'),what,'')); print('  no place',f.d,(f.r.cab or {}).get('n') or f.r.i,what)
        if f.cost>3: print('  far from the print',f.d,(f.r.cab or {}).get('n') or f.r.i,f.cost,'other wall:',f.moved)
    for what,x0,x1,y0,y1,b,*ms in sorted([] if any(len(q)>6 for q in f.r.furn) else f.r.furn,key=lambda q:-(q[2]-q[1])*(q[4]-q[3])):
        if what not in WORD: print('  furniture word?',f.d,f.r.i,what); continue
        w,h=x1-x0,y1-y0; b=b if b in tuple('afps') else ('a' if w>h else 'p'); long=h if b in 'ps' else w; n=WORD[what]
        if f.K.get('cls')=='s': n=dict(bed12='bunk_s',bed1='bunk_s',bed3='bunk_s',sofa='sofa_s',w='ward_s',basin1='ws_s',basin2='ws2_s').get(what,n)
        if n=='bed' and min(w,h)>3.55: n='bed4'
        if n=='ward' and long>2.9 and not ms: n='ward2'
        if n=='tabside' and max(w,h)>1.9: n='taboval'
        if n[:2]=='ws' and f.r.k in('BATHWC','BR','WC','F-LAV'): n='basin_f'
        nm=n if n in SZ else n+'_'+X
        if nm not in SZ: nm=('sofa_' if n=='chaise' else 'tabside_')+X
        if ms and n!='basin_f': nm=printed(n,X,long,w if b in 'ps' else h)
        x,y=dict(p=(x0,(y0+y1)/2),s=(x1,(y0+y1)/2),a=((x0+x1)/2,y0),f=((x0+x1)/2,y1))[b]
        L_=[nm]+[q for q in(m.partition('@')[0]+'_'+X+('@'+m.partition('@')[2] if '@' in m else '') for m in NARROW.get(n,())) if q in SZ and (not ms or SZ[q][0]*SZ[q][1]<SZ[nm][0]*SZ[nm][1]-.05)]
        if n=='bed' and min(w,h)<2.75 and not ms: L_=L_[::-1]   # berths printed 2 ft 5 in wide on E Deck
        for nm in L_:   # a narrower piece where the drawn one has no room
            W,D=SZ[nm][:2]; done=False; mir=False
            def turn(t):   # the pillow goes to the end that stands against a wall; between two walls, away from the door
                nonlocal mir
                r=[f.g.exterior.distance(Point(x+t[0]*k*W/2,y+t[1]*k*W/2)) for k in(-1,1)]; far=[0,0] if not door else [math.hypot(x+t[0]*k*W/2-door[0],y+t[1]*k*W/2-door[1]) for k in(-1,1)]
                mir=(r[1]<r[0]) if abs(r[0]-r[1])>1.2 else far[1]>far[0]
            for e in f.wall(b,min(W,1.)):
                A=f.E[e][0]; t,n_=f.t[e],f.n[e]; u=(x-A[0])*t[0]+(y-A[1])*t[1]; k=(x-A[0])*n_[0]+(y-A[1])*n_[1]
                if abs(k)>1.1 or not -.4<u<f.L[e]+.4: continue
                turn(t); u=min(max(u,W/2+.02),f.L[e]-W/2-.02) if f.L[e]>W+.05 else f.L[e]/2
                if what=='heater': done=f.on(nm,e,u,0.,False,keep=False,hang=True); break
                for q in(0,.15,-.15,.3,-.3,.5,-.5,.75,-.75,1.,-1.):
                    if W/2-.01<=u+q<=f.L[e]-W/2+.01 and f.on(nm,e,u+q,0.,mir,keep=False): done=True; break
                if not done and what not in('chair','table','stand'): dg=math.degrees(math.atan2(-n_[0],n_[1])); q=f.foot(nm,A[0]+t[0]*u,A[1]+t[1]*u,dg); done=q.difference(f.g.buffer(.05)).area<.5 and all(q.intersection(o).area<.7 for _,o in f.put); done and f.add(nm,A[0]+t[0]*u,A[1]+t[1]*u,dg,mir,q)
                break
            if done: break
            nx,ny=dict(p=(1,0),s=(-1,0),a=(0,1),f=(0,-1))[b]; dg=math.degrees(math.atan2(-nx,ny)); turn((ny,-nx))
            for q in((0,0),(.2,0),(-.2,0),(0,.2),(0,-.2),(.4,0),(-.4,0),(0,.4),(0,-.4)):
                if f.free(nm,x+q[0],y+q[1],dg,mir,keep=False): done=True; break
            if done: break
        if not done: MISS.append((f.d,(f.r.cab or {}).get('n'),what,nm)); print('  no place',f.d,(f.r.cab or {}).get('n') or f.r.i,what,nm)
    if f.r.k[0]=='F' and f.r.k[1:] in('1','2','3','4','-SITTING') and not any(p[0][0]=='heater' for p in f.put): f.any('heater',near=('mid',)) or f.any('heater') or COLDROOM.append((f.d,(f.r.cab or {}).get('n')))   # every first class room had an electric heater (Shipbuilder 1911, p. 105)
    f.lampat()
COLDROOM=[]
MISS=[]
NARROW=dict(bed=('bed@100x81',),ward2=('ward','ward15','ward15@90'),ward=('ward15','ward15@90'),drawers=('drawers22','drawers17'),dt=('dt26',))
@rec
def wardrobe(f): f.any('ward2_mah'); f.any('ward2_mah'); f.any('ward_mah'); f.any('trunk'); f.lampat()
@rec
def bath(f):
    c=f.K.get('cls','f'); wc='wc_f' if f.d in 'ABC' or c=='f' else 'wc_s'; b='bath_shower' if f.d in 'BC' and f.rng.random()<.5 else 'bath_f' if f.d in 'ABCD' else 'bath_plain'
    f.pl(b,f.opp,'mid') or f.any(b) or f.any('bath_plain')
    if f.K.get('wc') or f.g.area>44: f.any(wc); f.any('basin_f' if f.d in 'ABCD' else 'basin_t')
    f.any('hooks_f'); f.lampat()
@rec
def wc(f): c='wc_f' if f.d in 'ABC' else 'wc_t'; f.pl(c,f.opp,'mid') or f.any(c); f.lampat()
FIX11=json.load(open(H+'/plans/fixed11.json')); SIDE11=dict(l='a',r='f',t='p',b='s'); TABLES11={'C':json.load(open(H+'/plans/edits/C.json')).get('tables',{})}
@rec
def plan11(f):
    """furniture where White Star's own plan of December 1911 draws it (plans11.py)"""
    q=FIX11[f.d][str(f.r.i)]
    if q=='tables':
        T=TABLES11[f.d][str(f.r.i)]
        for x0,x1,y0,y1 in T['table']: f.add('table_mv',(x0+x1)/2,y0,0.)
        for x0,x1,y0,y1,s in T['sofa']: f.add('sofa_mah@%d'%round((x1-x0)/6.*100),(x0+x1)/2,f.y0 if s=='a' else f.y1,0. if s=='a' else 180.)
        x0,x1,y0,y1,s=T['sideboard']; f.add('drawers_mah@%d'%round((y1-y0)/SZ['drawers_mah'][0]*100),f.x0 if s=='p' else f.x1,(y0+y1)/2,-90. if s=='p' else 90.)
        for x in T['stools']['x']:
            for y in T['stools']['y']: f.add('stool_mah',x,y-.7,0.)
        f.lampat(n=5); return
    def at(n,side,c,y=None):
        w=SZ[n][0]
        if side=='s':
            p=Point(c,y); E=[e for e in range(len(f.E)) if max(abs(f.n[e][0]),abs(f.n[e][1]))<.97] or list(range(len(f.E))); e=min(E,key=lambda e:LineString(f.E[e]).distance(p)); A=f.E[e][0]; t,m=f.t[e],f.n[e]; u=min(max((c-A[0])*t[0]+(y-A[1])*t[1],w/2),max(f.L[e]-w/2,w/2)); f.add(n,A[0]+t[0]*u,A[1]+t[1]*u,math.degrees(math.atan2(-m[0],m[1]))); return
        k=0 if side in 'lr' else 1; lo,hi=((f.x0,f.x1),(f.y0,f.y1))[k]; c=min(max(c,lo+w/2),hi-w/2); L=[e for e in f.wall(SIDE11[side],.3)]; sg=1 if side in 'lt' else -1
        ov=lambda e:min(max(f.E[e][0][k],f.E[e][1][k]),c+w/2)-max(min(f.E[e][0][k],f.E[e][1][k]),c-w/2); O=[e for e in L if ov(e)>.12] or L; back=(max if sg>0 else min)(f.E[e][0][1-k] for e in O)
        f.add(n,*((c,back) if k==0 else (back,c)),dict(l=0.,r=180.,t=-90.,b=90.)[side])
    if 'tub' in q:
        s,a=q['tub']; ly=f.y1-f.y0; n='bath_shower' if f.d in 'BC' and ly>6.1 and f.rng.random()<.5 else 'bath_f' if f.d in 'ABCD' else 'bath_plain'; w=SZ[n][0]
        if w>ly-.03: n+='@%d'%int((ly-.03)/w*100); w=SZ[n][0]
        at(n,s,dict(m=(f.y0+f.y1)/2,l=f.y0+w/2+.05,r=f.y1-w/2-.05)[a])
    else: f.r.tiled=1
    for v in q['put']: at(*v)
    if 'tub' in q: f.any('hooks_f')
    f.lampat()
LADIES=[('D',-.1,33.9),('A',3.3,35.9),('C',0,35.5),('C',3.1,-83.6),('C',7.9,-309.7),('E',-2.4,26.8),('E',1.6,-128),('E',36.3,-208.8),('E',-2.7,-390.1),('E',4.2,-447.6),('F',40.7,-279.8),('F',-.5,-444.2)]   # named as ladies' on the plans
@rec
def lav(f):
    c={'f':'f','s':'f','t':'t','c':'t'}[f.K['cls']]; st,ur,ba='stall_'+c,'urinal_'+c,'basin_'+c; W=sorted((e for q in 'afps' for e in f.wall(q,2.8)),key=lambda e:-f.L[e]); f.r.tiled=1
    def fill(e,name,most,z=.0):
        n=0; w=SZ[name][0]; u=w/2
        while u<=f.L[e]-w/2+1e-6 and n<most: k=f.on(name,e,u); n+=k; u+=w if k else .2
        return n
    if f.g.area<34: f.any('wc_'+('f' if c=='f' else 't')); f.any(ba); f.lampat(); return
    a=f.g.area; ns=max(1,int(a/34)); nb=max(1,int(a/38)); nu=max(1,int(a/60)); got=0; lady=any(d==f.d and f.g.buffer(.4).contains(Point(x,y)) for d,x,y in LADIES)
    if lady: ns+=nu; nu=0
    for e in W:
        if got<ns: got+=fill(e,st,ns-got)
    got=0
    for e in W:
        if got<nb: got+=fill(e,ba,nb-got)
    got=0
    for e in W:
        if got<nu: got+=fill(e,ur,nu-got)
    f.lampat()
@rec
def wash(f):
    n=0
    for e in sorted((e for q in 'afps' for e in f.wall(q,2.)),key=lambda e:-f.L[e]):
        u=1.
        while u<=f.L[e]-1 and n<int(f.g.area/22)+1: k=f.on('basin_t',e,u); n+=k; u+=2. if k else .2
    f.lampat()
BARE=[]
def berths(f,nm,k,P,o):
    """k berths (each with one above it), heads towards the side o. The plates are read to about half a foot, so where berths do not fit by inches they may be a little shorter or narrower, and at last the door opens outwards. Of all the ways to set them the one that holds most, then the longest ones, on the walls beside the door"""
    D=f.r.doors; de={e for e,*_ in D}; dt=[f.t[e] for e in de]
    def spots(deps,ps=(100,96,92,88,84)):
        C=[]
        for e in range(len(f.E)):
            L=f.L[e]; A=f.E[e][0]; t,m=f.t[e],f.n[e]; deg=math.degrees(math.atan2(-m[0],m[1])); side=e not in de and all(abs(t[0]*a[0]+t[1]*a[1])<.3 for a in dt)
            for dp in deps:
                for p in ps:
                    n=nm if (p,dp)==(100,100) else f'{nm}@{p}' if dp==100 else f'{nm}@{p}x{dp}'; w=SZ[n][0]
                    if w>L+.02: continue
                    U=[w/2,L-w/2]+([L/2] if L>w+1.2 else [])+([w/2+w*z for z in range(1,int(L/w))]+[L-w/2-w*z for z in range(1,int(L/w))] if L>=2*w else [])
                    for c,u in enumerate(U):
                        x,y=A[0]+t[0]*u,A[1]+t[1]*u
                        if any(abs(x-q[2])+abs(y-q[3])<.5 and q[6]==(e,dp) for q in C): continue   # a longer one stands here already
                        q=f.foot(n,x,y,deg)
                        if f.ok(q): C.append((p/100+.35*(dp==100)+.5*side-.02*c,n,x,y,deg,q,(e,dp),t))
        return sorted(C,key=lambda c:-c[0])[:40 if k<3 else 30 if k==3 else 70]
    def best(C):
        X=[[a[5].intersection(b[5]).area>.03 for b in C] for a in C]; B=(0,0.,[])
        def go(i,S,v):
            nonlocal B
            if (len(S),v)>B[:2]: B=(len(S),v,S)
            if len(S)<k:
                for j in range(i,len(C)):
                    if not any(X[j][s] for s in S): go(j+1,S+[j],v+C[j][0])
        if k<4: go(0,[],0.); return B
        for a in range(len(C)):   # many berths: start with each in turn and add whatever fits
            S=[a]
            for j in range(len(C)):
                if len(S)<k and j!=a and not any(X[j][s] for s in S): S.append(j)
            B=max(B,(len(S),sum(C[s][0] for s in S),S),key=lambda q:q[:2])
        return B
    K=list(f.keep); res=None
    for deps,slim in(((100,),0),((100,87),0),((100,),1),((100,87),1),((87,80),2)):
        if slim:
            if len(D)!=1: break
            e,u,w,j=D[0]; f.keep=[f.quad(e,u-w/2+.2,u+w/2-.2,0,1.6)]+K[1:]
        if slim==2 and res[0]: break   # shorter than anybody is tall: only where there would be no berth at all
        C=spots(deps,(84,80,76)) if slim==2 else spots(deps); b=best(C)
        if res is None or b[0]>res[0]: res=(b[0],[C[i] for i in b[2]],slim,list(f.keep))
        if res[0]>=k: break
    n,S,slim,f.keep=res
    if slim: f.r.outward=1
    for _,nn,x,y,deg,q,_,t in S: f.add(nn,x,y,deg,t[0]*DIR[o][0]+t[1]*DIR[o][1]>0,q)
    if n<k: BARE.append((f.d,f.r.k,n,round(f.g.centroid.x),round(f.g.centroid.y),round(f.g.area)))
    return n
@rec
def cabin_s(f):
    n=int(f.r.k[1]); o=f.opp; hull=bool(f.r.ports); f.any('ladder_s') if 0 else None
    A=f.out if hull else o
    if n==2: berths(f,'bunk_s',1,'af' if A in 'ps' else 'ps',A); f.any('sofa_s'); f.any('ws_s'); f.any('ward_s')
    else:
        P='af' if A in 'ps' else 'ps'; berths(f,'bunk_s',2,P,A); f.pl('ws_s',A,'mid') or f.any('ws_s'); f.any('sofa_s'); f.any('ward_s')
    f.any('hooks_s'); f.lampat()
@rec
def cabin_t(f):
    n=int(f.r.k[1:]); o=f.opp; P='af' if o in 'ps' else 'ps'; k=n//2
    berths(f,'bunk_t',k,P,o)
    f.pl('ws_t',o,'mid') or f.any('ws_t'); n>=4 and f.any('seat_t'); f.any('hooks_t'); f.lampat()
@rec
def openberths(f): f.rows('bunk_t',2.6); f.lampat()
@rec
def dorm(f):
    n=(f.K['n']+1)//2; m=min(8,max(2,f.K['n']//6)); got=0
    if f.K['n']>=20 and f.g.area>420:   # a table in the middle for the watch below
        c=f.g.centroid; f.free('table_mess',c.x,c.y-1.1,0) and (f.free('bench_mess',c.x,c.y+1.25,0),f.free('bench_mess',c.x,c.y-2.25,0))
    W=sorted((e for q in 'afps' for e in f.wall(q,6.3)),key=lambda e:-f.L[e])
    got=f.rows('bunk_iron',2.3,n=n); 
    for e in W+[e for q in 'afps' for e in f.wall(q,1.2)]:
        u=.6
        while u<f.L[e]-.5 and m>0:
            if f.on('locker',e,u): m-=1; u+=1.
            else: u+=.3
    f.lampat()
@rec
def cabin_c(f):
    n=f.K['n']; good=f.K.get('good') or f.K['st']=='c_office'
    if n==1: f.pl('bed_mah' if good else 'bunk_iron',f.opp,'mid') or f.any('bed_mah' if good else 'bunk_iron') or f.any('bunk_iron')
    for _ in range((n+1)//2 if n>1 else 0): f.any('bunk_s' if good else 'bunk_iron')
    f.any('ws_s' if good else 'ws_t'); f.any('ward_s' if good else 'locker'); good and (f.any('desk_c') and f.before('chair_c',0.)); f.any('hooks_t'); f.lampat()
def walls_full(f,name,most=99,gap=.0,keepfree=2.4):
    n=0; w,d=SZ[name][:2]
    for e in sorted((e for q in 'afps' for e in f.wall(q,w)),key=lambda e:-f.L[e]):
        u=w/2+.02
        while u<=f.L[e]-w/2 and n<most:
            k=f.on(name,e,u) if min(f.x1-f.x0,f.y1-f.y0)>d+keepfree or e==f.wall(f.opp,w)[0:1] else 0; n+=bool(k); u+=w+gap if k else .25
    return n
@rec
def shelves(f): walls_full(f,'shelf_store') or f.any('shelf_store'); f.lampat()
@rec
def store(f):
    if f.g.area<30: f.pl('shelf_store',f.opp,'mid') or f.any('bins') or f.any('hookrail_c'); f.lampat(); return
    walls_full(f,'shelf_store',max(2,int(f.g.area/45))); 
    for i in range(int(f.g.area/90)+1): f.any(f.rng.choice(['crates','barrels','sacks','bins']))
    f.lampat()
@rec
def linen(f): walls_full(f,'shelf_linen') or f.any('shelf_linen'); f.g.area>200 and f.rows('shelf_linen',2.6); f.lampat()
@rec
def bottles(f): walls_full(f,'casks',2); walls_full(f,'shelf_china'); f.lampat()
@rec
def sacks(f): walls_full(f,'sacks',int(f.g.area/30)+1); f.lampat()
@rec
def locker(f): f.pl('shelf_linen',f.opp,'mid') or f.any('shelf_linen') or f.any('cleaners') or f.any('hookrail_c'); f.g.area>20 and f.lampat()
@rec
def hang(f): walls_full(f,'hooks_f'); f.any('hall_stand') if 'hall_stand' in SZ else 0; f.lampat()
@rec
def china(f): walls_full(f,'shelf_china'); f.g.area>120 and f.free('table_work',f.g.centroid.x,f.g.centroid.y-1.4,0); f.lampat()
@rec
def pantry(f): f.any('sink_p'); f.any('hotpress'); walls_full(f,'dresser_p',max(1,int(f.g.area/50))); walls_full(f,'counter_p',max(1,int(f.g.area/50))); f.lampat()
@rec
def scullery(f): walls_full(f,'sink_p',max(1,int(f.g.area/45))); f.any('dresser_p'); f.lampat()
@rec
def larder(f): walls_full(f,'counter_p',max(1,int(f.g.area/50))); f.any('shelf_store'); f.lampat()
@rec
def bakery(f): f.any('range_s'); f.any('table_work'); f.any('bins'); f.any('shelf_store'); f.any('sacks'); f.lampat()
@rec
def butcher(f): f.any('table_work'); walls_full(f,'meatrail',2); f.any('sink_p'); f.lampat()
@rec
def galley3(f): walls_full(f,'range_s',3); f.any('sink_p'); f.any('dresser_p'); c=f.g.centroid; f.free('table_work',c.x,c.y-1.4,0); f.lampat()
@rec
def meat(f): walls_full(f,'meatrail'); f.lampat()
@rec
def coldshelf(f): walls_full(f,'shelf_store'); f.any('crates'); f.lampat()
@rec
def mess(f):
    good=f.K.get('good'); w,d=6.,5.2; x0,y0,x1,y1=f.g.bounds; cs=[(x,y) for x in np.arange(x0+4,x1-3,8.2) for y in np.arange(y0+3.4,y1-3,7.)]
    for x,y in cs: f.free('table_mess',x,y-1.1,0) and (f.free('bench_mess',x,y+1.3,0),f.free('bench_mess',x,y-2.3,0))
    f.any('dresser_p'); f.any('hookrail_c'); f.lampat()
@rec
def tables(f):
    x0,y0,x1,y1=f.g.bounds; n=f.K['n']; L=max(x1-x0,y1-y0); al=y1-y0>x1-x0; m=max(1,int(L/6.2)); two=min(x1-x0,y1-y0)>11
    for i in range(m):
        for r in((.28,.72) if two else (.5,)):
            t=(i+.5)/m; x,y=((x0+(x1-x0)*r,y0+(y1-y0)*t) if al else (x0+(x1-x0)*t,y0+(y1-y0)*r))
            if f.free('tabround_mah',x,y-1.5,0): [f.free('chair_mah',x+math.sin(math.radians(a))*3.1,y-math.cos(math.radians(a))*3.1,a) for a in(0,90,180,270)]
    f.any('sofa_mah'); f.any('sofa_mah'); f.lampat()
@rec
def waiting(f): walls_full(f,'bench_t',2); f.lampat()
@rec
def office(f):
    f.any('desk_c') and f.before('chair_c',0.); [f.any(q) for q in f.K.get('more',())]; f.any('pigeon'); f.K.get('safe') and f.any('safe'); f.g.area>90 and f.any('desk_c') and f.before('chair_c',0.); f.any('phone'); f.lampat()
@rec
def pigeon(f): walls_full(f,'pigeon'); f.lampat()
@rec
def postoffice(f): walls_full(f,'pigeon'); c=f.g.centroid; f.free('table_work',c.x,c.y-1.4,0); f.any('sacks'); f.lampat()
@rec
def barber(f):
    """after Greenwich G10781: basins side by side along one wall with a chair at each, a buttoned bench under the glass cases, pennants across the ceiling"""
    W=[e for q in 'afps' for e in f.wall(q,4.2)]; best=(0,)
    for e in W:
        for u0 in np.arange(2.12,f.L[e]-2.1,.3):
            n0=len(f.put); k=0
            while k<2 and f.on('basinbar',e,u0+k*4.2) and f.before('barberchair',.15): k+=1
            del f.put[n0:]
            if k>best[0]: best=(k,e,u0)
    for k in range(best[0]): f.on('basinbar',best[1],best[2]+k*4.2); f.before('barberchair',.15)
    walls_full(f,'barberbench',2); f.lampat(); g=f.g.bounds; c=((g[0]+g[2])/2,(g[1]+g[3])/2); w=g[2]-g[0]>=g[3]-g[1]
    if max(g[2]-g[0],g[3]-g[1])>8.8: f.r.lamps.append(('barberline',c[0]+(0 if w else 1.6),c[1]+(1.6 if w else 0),0. if w else 90.))
@rec
def surgery(f): f.any('cabinet_med'); f.any('cabinet_med'); f.any('desk_c') and f.before('chair_c',0.); f.any('cot_h'); f.any('basin_f'); f.lampat()
@rec
def hospital(f): walls_full(f,'cot_h',max(2,int(f.g.area/55))); f.any('basin_t'); f.any('cabinet_med'); f.lampat()
@rec
def drying(f): walls_full(f,'hookrail_c'); f.lampat()
@rec
def bar(f): walls_full(f,'counter_p',2); walls_full(f,'shelf_china',3); f.any('casks'); f.lampat()
@rec
def darkroom(f): f.any('counter_p'); f.any('sink_p'); f.any('shelf_store'); f.lampat()
@rec
def baggage(f): f.rows('trunk',1.6); f.lampat()
@rec
def cargo(f):
    """the hold as the manifest has it: cases, barrels, bales and casks of many shippers, stowed in blocks with a way through the middle. What stood where is not known"""
    y=f.y0+1.6; cx=(f.x0+f.x1)/2
    while y<f.y1-1.2:
        x=f.x0+2.2
        while x<f.x1-1.:
            if abs(x-cx)>4.2 or f.rng.random()<.12:
                n=f.rng.choices(['crates','barrels','sacks','casks',None],[5,2,2,1,1])[0]; d=f.rng.choice([0,0,90,180])
                if n and f.free(n,x,y,d+f.rng.uniform(-4,4)) and n=='crates' and f.H>8.1 and f.rng.random()<.3: f.add('crates',x,y,d,False,Polygon(),4.)
            x+=4.9
        y+=4.3
    f.lampat()
@rec
def specie(f): f.any('crates',near=('mid',)); f.any('crates'); f.lampat()   # locked, for bullion and valuables; nothing on her last voyage says what lay here
@rec
def bare(f): f.lampat()
@rec
def fan(f): f.free('sirocco',f.g.centroid.x,f.g.centroid.y-2,0) or f.any('sirocco'); f.lampat()
@rec
def machine(f): f.lampat()
@rec
def lamps(f): f.pl('bench_lamp',f.opp,'mid') or f.any('bench_lamp'); f.any('oiltank'); walls_full(f,'shelf_lamps',3); f.lampat()
@rec
def joiner(f): f.any('bench_joiner',near=('mid',)); f.any('rack_timber') or f.any('shelf_store'); f.lampat()
@rec
def workshop(f): walls_full(f,'table_work',3); f.any('shelf_store'); f.lampat()
@rec
def coal(f): f.lampat()
@rec
def promenade(f): f.lampat()
