"""Lamps the traced plans left out. Many outer staterooms on B Deck are entered by a passage of their own, eight feet long and under three wide; its walls lay in the dark behind the open door. Every such arm of a room gets one lamp of the ordinary kind in its middle.
The surgery had a single caged crew lamp: it gets two glass bowls like the rooms round it, and so does the passage of the hospital. Where the lamps really hung in these places is not recorded.
The hospital wards had caged crew lamps too and were the dimmest rooms on D Deck: they get glass bowls. And an arm of a passage that ends more than twelve feet from every lamp gets one more of the passage's own kind.
passlamps(J) works on a finished section (plans/build/<section>.json) and may be run again without harm. `python passlamps.py write` changes the finished sections, without `write` it shows what it would do."""
import json,glob,os,sys,math,heapq
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
def dark(r,lim=12.4):
    """the spots of a passage that lie more than lim feet of walking from its lamps: [(feet, x, y)], one for each dark arm"""
    P=Polygon(r['p'],r.get('holes') or []).buffer(0); I=P.buffer(-.6)
    if I.is_empty or P.area<60: return []
    Q=prep(I); x0,y0,x1,y1=P.bounds; N={}; h=[]
    for a in range(int(x1-x0)+1):
        for b in range(int(y1-y0)+1):
            if Q.contains(Point(x0+a,y0+b)): N[a,b]=1e9
    for a,b in N:
        d=min((math.hypot(x0+a-l[1],y0+b-l[2]) for l in r['lamps']),default=1e9)
        if d<1.6: N[a,b]=d; h.append((d,(a,b)))
    heapq.heapify(h)
    while h:
        d,(a,b)=heapq.heappop(h)
        if d>N[a,b]: continue
        for da,db in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
            e=(a+da,b+db); t=d+math.hypot(da,db)
            if e in N and t<N[e]-1e-6: N[e]=t; heapq.heappush(h,(t,e))
    F=sorted(((d,x0+a,y0+b) for (a,b),d in N.items() if lim<d<1e8),reverse=True); out=[]
    for q in F:
        if all(math.hypot(q[1]-o[1],q[2]-o[2])>10 for o in out): out.append(q)
    W=P.boundary; got=[]
    for d,x,y in out:   # the lamp hangs four to seven feet back from the end, in the middle of the passage
        C=[(W.distance(Point(x0+a,y0+b)),-abs(math.hypot(x0+a-x,y0+b-y)-5.5),x0+a,y0+b) for (a,b),e in N.items() if 4<=math.hypot(x0+a-x,y0+b-y)<=7 and d-7.5<e<d-3]
        if C:
            m=max(c[0] for c in C); c=max((c for c in C if c[0]>m-.35),key=lambda c:c[1]); got.append((round(d,1),round(c[2],2),round(c[3],2)))
    return got
NOT=set('CASING SCOTLANDROAD PROM STAFFSTAIR STAIRWELL'.split())
def passlamps(J):
    out=[]
    for r in J['rooms']:
        if r['k']=='SURGERY' and all(l[0]=='lamp_c' for l in r['lamps']):
            G=Polygon(r['p']); x0,y0,x1,y1=G.bounds; r['lamps']=[['lamp_f',round(x0+(x1-x0)*f,2),round((y0+y1)/2,2),0.] for f in(.3,.72)]; out.append(('SURGERY',2))
        if r['k']=='HOSPITALCORR' and [l[0] for l in r['lamps']]==['lamp_c']:   # C Deck: two arms, and one small caged lamp between them
            r['lamps']=[['lamp_f',30.6,-323.2,0.],['lamp_f',32.4,-316.6,0.]]; assert all(Polygon(r['p']).buffer(-1.4).contains(Point(l[1],l[2])) for l in r['lamps']),'hospital passage'; out.append(('HOSPITALCORR',2))
        if r['k'] in('HOSPITAL','HOSPITALINF') and any(l[0]=='lamp_c' for l in r['lamps']):
            r['lamps']=[['lamp_f',*l[1:]] for l in r['lamps']]
            out.append((r['k'],len(r['lamps'])))
        if ('CORR' in r['k'] or r['k']=='SCOTLANDROAD') and r['lamps']:
            for d,x,y in dark(r): nm=max(set(l[0].lstrip('~=') for l in r['lamps']),key=[l[0].lstrip('~=') for l in r['lamps']].count); r['lamps'].append([nm,x,y,0.]); out.append((r['k'],r['i'] if 'i' in r else r['id'],d,x,y))
        if 'CORR' in r['k'] or r['k'] in NOT or not r['lamps']: continue
        G=Polygon(r['p']).buffer(0); O=G.buffer(-2.15).buffer(2.3); D=G.difference(O)
        for q in getattr(D,'geoms',[D]):
            if q.is_empty or q.area<13 or any(q.buffer(.6).contains(Point(l[1],l[2])) for l in r['lamps']) or min(Point(l[1],l[2]).distance(q.centroid) for l in r['lamps'])<3: continue
            c=q.centroid if q.buffer(-.8).contains(q.centroid) else q.representative_point(); nm=r['lamps'][0][0].lstrip('~=')
            r['lamps'].append(['='+nm,round(c.x,2),round(c.y,2),0.]); out.append((r['k'],r.get('n') or r['name']))
    return out
if __name__=='__main__':
    for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plans/build/deck*.json'))):
        J=json.load(open(f))
        if 'rooms' not in J: continue
        o=passlamps(J)
        if o: print(J['id'],len(o),o[:16])
        if o and 'write' in sys.argv: json.dump(J,open(f+'.tmp','w')); os.replace(f+'.tmp',f)
