"""For every flight, on both decks: does a floor of the upper deck lie over the treads, does a wall stand in the way. stairfit.py [-v]"""
import json,glob,os,sys
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
P=os.path.dirname(os.path.abspath(__file__))+'/'; ROOMS={}; F={}
for p in sorted(glob.glob(P+'build/deck[A-GO][0-9].json')):
    J=json.load(open(p)); ROOMS[J['id']]=J
    for f in J['flights']: F.setdefault(f['id'],{})['lo' if f['up'] else 'hi']=(J['id'],f)
bad=0; n=0
for i,e in sorted(F.items()):
    f=next(iter(e.values()))[1]
    if f['vert'] or f['kind']=='spiral': continue
    n+=1; R=Polygon(f['run']); x0,y0,x1,y1=R.bounds; core=R.buffer(-.35,join_style=2); out=[]
    for side,(s,q) in e.items():
        deck=ROOMS[s]['deck']; ov=0; cr=[]; core=Polygon(q['out'] if side=='hi' and q.get('out') else f['run']).buffer(-.35,join_style=2)
        if side=='hi' and q.get('out'):   # where the opening is shorter than the stair there must still be room for a head
            u=q['dir']; lo=min(p[0]*u[0]+p[1]*u[1] for p in f['run']); hi=max(p[0]*u[0]+p[1]*u[1] for p in f['run']); o=min(p[0]*u[0]+p[1]*u[1] for p in q['out']); z=(o-lo)/(hi-lo)*(q['zt']-q['zb'])+q['zb']
            if o-lo>.3 and q['rise']-.5-z<5.9: out.append(f"only {q['rise']-.5-z:.1f} ft of headroom in {s}")
        for t in(k for k in ROOMS if ROOMS[k]['deck']==deck):
            J=ROOMS[t]; W=[Polygon(w['out']) for w in J['flights'] if not w['up'] and w.get('out')]
            for r in J['rooms']:
                g=Polygon(r['p'],r['holes'])
                if not g.is_valid: g=g.buffer(0)
                if side=='hi':
                    fl=g.difference(unary_union(W)) if W else g; a=fl.intersection(core).area
                    if a>.3: ov+=a
                l=g.boundary.intersection(core).length
                if l>.6: cr.append(f"{r['k']}#{r['id']} {l:.1f} ft")
        # straight on from the end one steps off: floor for two feet and more, through no wall
        if side=='lo' and not q['zb'] or side=='hi':
            u=q['dir']; o=(-u[0],-u[1]) if side=='lo' else u; P_=f['run'] if side=='lo' else (q.get('out') or f['run']); c=(u[1],-u[0]); al=max(p[0]*o[0]+p[1]*o[1] for p in P_); ac=[p[0]*c[0]+p[1]*c[1] for p in P_]; wd=max(ac)-min(ac); m=(max(ac)+min(ac))/2; free=[]
            for t in(k for k in ROOMS if ROOMS[k]['deck']==deck):
                J=ROOMS[t]; free+=[Polygon(r['p'],r['holes']).buffer(.03) for r in J['rooms']]
                for g in J['doors']: d_=g['t']; pa,pb=g['pa'],g['pb']; h=g['w']/2; free.append(LineString([pa,pb]).buffer(.05).union(Polygon([(pa[0]+d_[0]*h,pa[1]+d_[1]*h),(pa[0]-d_[0]*h,pa[1]-d_[1]*h),(pb[0]-d_[0]*h,pb[1]-d_[1]*h),(pb[0]+d_[0]*h,pb[1]+d_[1]*h)]).convex_hull.buffer(.04)))
            strip=lambda a:Polygon([(o[0]*l+c[0]*b,o[1]*l+c[1]*b) for l,b in((al-.1,a-.8),(al+2.1,a-.8),(al+2.1,a+.8),(al-.1,a+.8))]); F_=unary_union([g for g in free if g.distance(strip(m))<wd]); lanes=[m] if wd<=6 else [m-wd/4,m+wd/4]
            if not any(strip(a).difference(F_).area<.2 for a in lanes): out.append(('foot' if side=='lo' else 'head')+f" blocked in {s} ({min(strip(a).difference(F_).area for a in lanes):.1f} of 3.5)")
        # the opening of a flight down may lie wholly under a flight up, or beside it, never half under it or right at its foot
        if side=='lo':
            for k in ROOMS:
                if ROOMS[k]['deck']!=deck: continue
                for g in ROOMS[k]['flights']:
                    if g['up'] or not g.get('out') or g['id']==q['id']: continue
                    A=Polygon(g['out']); B=Polygon(f['run']); ia=A.intersection(B).area; al_=lambda P:[p[0]*q['dir'][0]+p[1]*q['dir'][1] for p in P]; same=abs(g['dir'][0]*q['dir'][0]+g['dir'][1]*q['dir'][1])>.9
                    lo_=min(al_(g['out'])); under=same and min(al_(f['run']))-.3<=lo_<=max(al_(f['run'])) and ia>.5*A.area
                    if ia>.6 and not under: out.append(f"{g['id']} lies partly under it in {s} ({ia:.1f} sq ft)")
        if ov: out.append(f"floor over {ov:.1f} of {R.area:.0f} sq ft in {s}")
        if cr: out.append(f"walls in it on {s}: "+', '.join(cr[:4]))
    if out: bad+=1; print(i,f['kind'],'|',' | '.join(out)) if '-v' in sys.argv else None
print(f'{bad} of {n} flights do not fit')
