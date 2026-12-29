"""a place to stand for a picture of a small stair: python plans/eye.py <section> <flight id> -> the room argument for deck.sh"""
import json,sys,os,math,random
from shapely.geometry import Polygon,LineString,Point
H=os.path.dirname(os.path.abspath(__file__)); J=json.load(open(f'{H}/build/{sys.argv[1]}.json')); q=next(q for q in J['flights'] if q['id']==sys.argv[2]); r=J['rooms'][q['room']]; g=Polygon(r['p'],r['holes']).buffer(-.7); c=Polygon(q['out']); m=c.centroid; best=None; R=random.Random(1); x0,y0,x1,y1=m.x-14,m.y-14,m.x+14,m.y+14
for _ in range(4000):
    p=Point(R.uniform(x0,x1),R.uniform(y0,y1))
    if not g.contains(p) or c.buffer(1).contains(p): continue
    l=LineString([p,m]); s=l.difference(c)
    if not g.buffer(.6).contains(s): continue
    d=p.distance(m); k=abs(d-8.5)
    if best is None or k<best[0]: best=(k,p)
p=best[1] if best else g.representative_point(); print(f"#{q['room']}>{p.x:.1f}/{p.y:.1f}/{m.x:.1f}/{m.y:.1f}")
