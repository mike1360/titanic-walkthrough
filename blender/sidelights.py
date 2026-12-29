"""Which light in the ship's side belongs to which room. sidelights(d, R, PO, outside) -> {(room, edge): [ship y, ...]}
Places: White Star's plan of Titanic, December 1911, where it marks them (plans/ports.json, edits 'windows'); elsewhere the builders' side view of 1911, which shows the starboard side
of Olympic (plans/side_lights.json, read by research/plans/sidelights.py and siderows.py). For the port side of E, F and G Deck the starboard lights are used: no source shows that side.
A light that falls on a partition moves into the room beside it, by 2 ft at most: the plans disagree by a foot or so, and no light ever sat on a wall."""
import json,os
from collections import defaultdict
HERE=os.path.dirname(os.path.abspath(__file__)); SV=json.load(open(HERE+'/plans/side_lights.json'))
# The forecastle of Titanic, in the white band: 15 lights to starboard, read from F. G. O. Stuart's photograph of 10 April 1912 (research/plans/stuart.py). To port 16, two more than at her launch (Steve Hall, on
# titanicswitch.com): fourteen like those to starboard, and the two extra ones about a third of a space forward of the second and a third aft of the fourth, as a port side photograph of the same day shows them
BOW={'S':[189.,197.8,206.,211.5,219.,227.3,234.8,239.5,246.8,253.5,260.3,269.3,276.5,282.3,289.8],'P':[189.5,197.6,200.3,205.6,210.9,213.5,221.6,229.8,239.5,246.8,253.5,260.3,269.3,276.5,282.3,289.8]}
def height(d,y):
    """middle of a light above its deck: from the side view, by deck lines traced on it"""
    return {'C':6.5 if y>180 or y<-480 else 6.1,'D':6.5 if y>140 or y<-480 else 6.,'E':6.4,'F':6.,'G':5.9}.get(d,6.)
NONE={'COAL','ASHPLACE','FAN','CASING'}
def master(d,side,PO):
    L=sorted(q[0] for q in (PO.get(side) or [])); S=[q[0] for q in SV.get(d,[])]; out=list(L)
    if d=='B': return out
    for y in S:
        if d=='C' and (-500<y<-330 or y>180): continue        # second class library and promenade are named rooms; the forecastle has its own list
        gap=min([abs(y-q) for q in L],default=99.)
        if not L or gap>9.5 or y<L[0]-4 or y>L[-1]+4: out.append(y)
    if d=='C': out=[y for y in out if y<=180]+BOW[side]
    out.sort(); keep=[]
    for y in out:
        if not keep or y-keep[-1]>1.75: keep.append(y)
    return keep
def sidelights(d,R,PO,edges):
    """edges: [(room, edge, side, y0, y1, light width, wants)]"""
    got=defaultdict(list); lost=[]
    for side in 'PS':
        E=[e for e in edges if e[2]==side and e[0].k not in NONE]; free=[]
        ok=lambda e,y:e[3]+e[5]/2+.14<=y<=e[4]-e[5]/2-.14 and all(abs(y-q)>=e[5]+.45 for q in got[e[0].i,e[1]])
        M=master(d,side,PO)
        for y in M:
            c=[e for e in E if ok(e,y)]
            (got[c[0][0].i,c[0][1]].append(y) if c else free.append(y))
        for y in free:
            best=None
            for e in E:
                lo,hi=e[3]+e[5]/2+.14,e[4]-e[5]/2-.14
                if hi<lo or y<lo-2. or y>hi+2.: continue
                for t in sorted({min(max(y,lo),hi),*[q+s*(e[5]+.5) for q in got[e[0].i,e[1]] for s in(1,-1)]},key=lambda t:abs(t-y)):
                    if abs(t-y)<=2. and ok(e,t): n=len(got[e[0].i,e[1]]); v=abs(t-y)+.8*n; best=min(best,(v,e[0].i,e[1],t)) if best else (v,e[0].i,e[1],t); break
            if best: got[best[1],best[2]].append(best[3])
            else: lost.append((side,round(y,1)))
        for e in E:   # an outside cabin without any mark still had its light
            if e[6] and not got.get((e[0].i,e[1])) and e[4]-e[3]>3.: got[e[0].i,e[1]].append((e[3]+e[4])/2)
    n=sum(len(v) for v in got.values()); print(f'  lights in the side: {n} placed, {len(lost)} not in any room: {lost[:26]}'); return {k:sorted(v) for k,v in got.items() if v}
