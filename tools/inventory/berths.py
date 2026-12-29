"""Fit-out review. Offsets in feet from each compartment's min x and min y.
Beds on these plans are inferred arrangements, not measured furnishings.
Run from any directory with python3 and Shapely installed."""
import csv,json
from pathlib import Path
from shapely.geometry import Polygon, box, Point
root=Path(__file__).resolve().parents[2]
web=root/'web'
plans=json.loads((root/'blender/plans/edits/E.json').read_text())
# Left, bottom, right, top and the side against the bulkhead. Fore is up.
# h = hooks, w = basin, l = locker, s = seat. Width of the seat can vary.
fits={
'E1/18': '0 0 1.96 5.64 L, 3.62 0 5.64 5.96 R, 5.65 0 7.72 5.96 L; w 7.72 7.36 R, h 4.44 8.49 T',
'E1/19': '0.86 1.42 3 7.64 L, 5.57 1.42 7.84 7.64 R; w 4.25 7.65 T, h 1.33 0 B, s 6.3 0 B',
'E4/19': '0 0 2.04 5.62 L, 7.14 0 9.3 5.62 R; l 5.49 0 B, l 6.52 0 B',
'E4/21': '0 0 2.17 5.45 L, 6.76 0 8.74 5.45 R; l 2.73 0 B, l 3.77 0 B',
'E5/11': '0 0 2.2 6.18 L, 4.15 0 6.23 6.18 R, 8.36 0 10.29 6.18 R; l .56 8.42 T, l 1.6 8.42 T, l 2.64 8.42 T, l 3.68 8.42 T, l 4.72 8.42 T, l 5.76 8.42 T',
'E7/25': '0 0 1.89 5.62 L, 5 0 7 5.62 R; l 4.41 0 B, w 2.92 0 B, h 4.16 5.62 T',
'F1/15': '0 0 1.96 6.04 L, 5.42 0 7.37 6.04 L, 7.39 0 9.43 6.04 R; w 2.88 0 B, h 4.55 0 B',
'F2/5': '0 2.78 2.2 8.96 L, 0 9 6.17 11.25 T, 3.16 0 9.36 2.25 B, 11.69 0 13.95 6.19 R, 4.34 4.38 10.54 6.61 T; w 10.5 0 B, h 7.21 12.03 T, s 13.94 8.1 R',
'F2/45': '0 0 2.24 6.2 L, 2.3 0 8.5 2.24 B, 9.94 0 11.76 6.2 R, 5.54 9.5 11.74 11.74 T, 4.34 4.42 9.9 6.58 T; w 0 10.35 L, h 1.61 11.74 T, s 11.75 7.93 R',
'F2/47': '7.18 0 13.38 1.96 B, 4.18 2.91 10.35 5.15 T, 0 6.21 5.96 8.42 T; w 0 4.55 L, h 4.46 0 B',
'F2/52': '0 .25 6.14 2.42 B, 4.01 6.23 10.15 8.42 T, 7.94 0 10.16 6.19 R; w 0 3.5 L, h 7.07 0 B',
'F4/17': '0 0 1.96 5.93 L, 0 5.99 6.2 8.82 T1; w 7.31 6.94 B, l 8.94 6.94 B, h 10.45 6.94 B',
'G1/12': '.91 0 2.69 5.7 R, 2.71 0 4.5 5.7 L, 6.06 0 7.87 5.93 R; w 2.54 8.46 T, h 4.3 8.46 T',
'G1/18': '1.25 0 3.36 5.86 L, 5.47 0 7.62 5.86 R, 10.43 0 12.25 5.86 R; w 8.96 0 B, h 4.36 5.86 T',
'G1/34': '0 0 1.81 5.93 L, 3.37 0 5.16 5.7 R, 5.18 0 6.96 5.7 L; w 5.34 8.46 T, h 3.57 8.46 T',
'G1/36': '0 2.21 1.88 8.39 L, 3.52 2.21 5.36 8.39 R, 6.98 2.21 8.77 8.39 R; w 8.36 0 B, h 4.21 0 B',
'G1/39': '.52 0 6.72 2.18 B, 7.66 0 9.65 5.93 R; w 3.84 4.36 L, h 1.6 3.18 T',
'G1/41': '1.03 .62 3.24 6.82 L, 3.26 .62 5.12 6.82 R, 7.13 .62 8.96 6.82 R; w 6.12 6.82 T, h 1.73 0 B'
}
# Sides of furniture facing an aisle can be used on either hand. Check access
# and circulation independently from mere polygon containment.
out={}
angles={'L':-90,'R':90,'B':0,'T':180}
for q in csv.DictReader((root/'tools/inventory/deck-audit/review.csv').open()):
    id=q['space'];r=int(q['room_id']);key=id[4:]+'/'+str(r)
    if key not in fits and q['kind'] not in ('S4','F4'): continue
    entry=dict(id=id,r=r,plan=q['plan_ids'])
    out.setdefault(id,[]).append(entry)
    if key not in fits:
        codes=[k[0] for k in plans['furn'][q['plan_ids']]]
        assert 'bed12' in codes and 'sofa' in codes
        entry.update(basis='DEC11')
        continue
    j=json.loads((web/'public'/id/'room.json').read_text())
    p=Polygon(j['rooms'][r]['p']);x0,y0,_,_=p.bounds
    n=next(n for n,v in j['inst'].items() if n.startswith('bunk_') and any(t[7]==r for t in v)).split('_')
    bunk='_'.join(n[:2])
    if bunk not in j['inst']:bunk+='_m'
    items=[];used=[]
    def add(name,x,y,a,w,d,W,D):
        items.append([name,round(x+x0,4),round(y+y0,4),angles[a],round(w/W,5),round(d/D,5)])
        l,h=(w/2,d) if a in 'BT' else (d,w/2)
        x+=x0;y+=y0
        v=box(x-(0 if a=='L' else l),y-(0 if a=='B' else h),x+(0 if a=='R' else l),y+(0 if a=='T' else h))
        if not p.buffer(.025).covers(v) or any(v.intersection(u).area>.005 for u in used) or name not in j['inst'] or w/W<.85 or d/D<.77: raise ValueError('CHECK',key,items[-1],v.difference(p).area,[round(v.intersection(u).area,2) for u in used])
        used.append(v)
    beds,other=fits[key].split(';')
    for b in beds.split(','):
        *v,side=b.split();x,y,X,Y=map(float,v);a=side[0];w=X-x;d=Y-y
        if a in 'LR':w,d=d,w
        u=(X+x)/2 if a in 'BT' else x if a=='L' else X
        t=(Y+y)/2 if a in 'LR' else y if a=='B' else Y
        if side=='T1':add('bed_mah',u,t,a,w,d,6.6,3.1)
        else:add(bunk,u,t,a,w,d,6.2,2.3)
    for b in other.split(','):
        m,x,y,a=b.split()
        name,w,d={'w':('ws_t',1.6,1.2),'s':('seat_t',2.6,1.2),'h':('hooks_t',1.6,.25),'l':('locker',1,1.5)}[m]
        add(name,float(x),float(y),a,w,d,w,d)
    entry.update(basis='fitted',items=items,expected=int(q['expected_berths']))
(web/'src/accommodation.json').write_text(json.dumps(out,indent=1)+'\n')
