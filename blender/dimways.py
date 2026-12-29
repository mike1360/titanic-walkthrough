"""dimways.py <build folder> [section ...]: passages whose floor lies far from every lamp. Walks the floor (half a foot steps) and lists the spots more than LIM feet from the nearest lamp of the same room."""
import json,glob,os,sys,math,heapq
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
D=sys.argv[1]; W=set(sys.argv[2:]); LIM=float(os.environ.get('LIM','11'))
for f in sorted(glob.glob(D+'/deck*.json')):
    s=os.path.basename(f)[:-5]
    if W and s not in W: continue
    J=json.load(open(f))
    for i,r in enumerate(J.get('rooms',[])):
        k=r['k']
        if not(k.endswith('CORR') or k in('SCOTLANDROAD','LOBBY','F-ENTRANCE') or k.endswith('-STAIR')): continue
        P=Polygon(r['p'],r.get('holes') or [])
        if P.area<30: continue
        Q=prep(P.buffer(-.6) if not P.buffer(-.6).is_empty else P); x0,y0,x1,y1=P.bounds; st=1.
        L=[(l[1],l[2]) for l in r['lamps']]; N={}
        for a in range(int((x1-x0)/st)+1):
            for b in range(int((y1-y0)/st)+1):
                q=(x0+a*st,y0+b*st)
                if Q.contains(Point(q)): N[(a,b)]=1e9
        h=[]
        for (a,b) in N:
            q=(x0+a*st,y0+b*st)
            for l in L:
                d=math.hypot(q[0]-l[0],q[1]-l[1])
                if d<1.6: heapq.heappush(h,(d,(a,b))); N[(a,b)]=min(N[(a,b)],d)
        while h:
            d,c=heapq.heappop(h)
            if d>N[c]: continue
            for da in(-1,0,1):
                for db in(-1,0,1):
                    e=(c[0]+da,c[1]+db)
                    if e in N and d+math.hypot(da,db)<N[e]-1e-6: N[e]=d+math.hypot(da,db); heapq.heappush(h,(N[e],e))
        far=[(d,c) for c,d in N.items() if d>LIM]
        while far:
            d,c=max(far); q=(x0+c[0]*st,y0+c[1]*st); print(f"{s} {i} {r['id']} {k} {r['n'][:40]!r} at {q[0]:.1f},{q[1]:.1f} {'no lamp' if d>1e8 else round(d,1)} lamps {len(L)} area {P.area:.0f}")
            far=[(d2,c2) for d2,c2 in far if math.hypot(c2[0]-c[0],c2[1]-c[1])*st>9]
