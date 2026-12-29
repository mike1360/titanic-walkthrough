"""Puts the history cards of the ordinary decks on the plan: reads research/rooms/cards_*.json and writes web_next/src/deckcards.json.
A card names its room by cabin number ("B-51"), by kind ("E:SCOTLANDROAD"), or by a place [x, y] in ship feet with a deck. Run with the geometry Python after decks.py."""
import json,glob,os,re,sys
from shapely.geometry import Polygon,Point,box
from shapely.ops import unary_union,polylabel
from shapely import affinity
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H); SZ=json.load(open('plans/lib.json')) if os.path.exists('plans/lib.json') else {}; SZ={**json.load(open('plans/sz.json')),**SZ}
ROOM={}; KIND={}; ALL=[]
for f in sorted(glob.glob('plans/build/deck*.json')):
    if f.endswith('decks.json'): continue
    J=json.load(open(f))
    for i,r in enumerate(J['rooms']):
        k=(J['id'],i,r); ALL.append((J['deck'],k)); KIND.setdefault((J['deck'],r['k']),[]).append(k)
        if r['n']: ROOM.setdefault(f"{J['deck']}-{r['n']}",k)
def spot(r):
    """the middle of the largest clear patch of floor"""
    g=Polygon(r['p'],r['holes']); out=[]
    for nm,x,y,z,a,_ in r['put']:
        w,d,h=(SZ.get(nm) or [2,2,3])[:3]
        if h>.6 and z<3: out.append(affinity.translate(affinity.rotate(box(-w/2,0,w/2,d),a,origin=(0,0)),x,y))
    c=g.buffer(-.8).difference(unary_union(out)) if out else g.buffer(-.8); c=c if c.geom_type=='Polygon' else max(c.geoms,key=lambda q:q.area) if getattr(c,'geoms',None) and len(c.geoms) else g
    try: p=polylabel(c,.2)
    except Exception: p=g.representative_point()
    return [round(p.x,2),round(p.y,2),4.4]
OUT=[]; bad=[]; used={}
for f in sorted(glob.glob('../research/rooms/cards_*.json')):
    if f.endswith('cards_fix.json'): continue
    for c in json.load(open(f)):
        rm=c.get('room') or ''; k=None; at=c.get('at')
        m=re.fullmatch(r'([A-G])[- ]?(\d+)',rm.strip())
        if m: k=ROOM.get(f'{m[1]}-{m[2]}')
        elif ':' in rm: k=(KIND.get(tuple(rm.split(':')[:2])) or [None])[0]
        if at and not k:
            d=c.get('deck'); L=[q for q in ALL if q[0]==d and Polygon(q[1][2]['p']).buffer(.5).contains(Point(at[0],at[1]))]; k=L[0][1] if L else None
        if not k: bad.append((os.path.basename(f)[6:-5],rm or c.get('where') or '?',c['name'])); continue
        s,i,r=k; n=used.get((s,i),0); used[(s,i)]=n+1; p=[at[0],at[1],at[2] if len(at)>2 else 4.4] if at else spot(r); p[2]=round(p[2]+(0 if at and len(at)>2 else .75*n),2)
        c['grade']={'documented':'P','likely':'L','uncertain':'G'}.get(c.get('grade'),c.get('grade'))   # L: researchers agree, the papers of 1912 do not say so
        OUT.append(dict(section=s,room=i,at=p,**{q:c[q] for q in('name','text','grade','source','link','pic','why') if c.get(q)}))
json.dump(OUT,open('../web_next/src/deckcards.json','w'),indent=0,ensure_ascii=False); print(len(OUT),'cards placed,',len(bad),'without a place'); [print('  ',b) for b in bad[:60]]
