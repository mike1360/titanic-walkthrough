# voids.py deck...: floor inside the ship that no traced room covers. Prints each and makes sheets of the plate round them: void_<deck>_<n>.jpg
import json,sys,cv2,numpy as np
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
from voids_crop import crop
for d in sys.argv[1:]:
    J=json.load(open(f'../../blender/plans/{d}.json')); P=[Polygon(r['p'],r['holes']).buffer(0) for r in J['rooms']]; U=unary_union([p.buffer(.45,join_style=2) for p in P]); hull=unary_union([p.buffer(6) for p in P]).buffer(-6.3); hull=unary_union([Polygon(g.exterior) for g in(hull.geoms if hasattr(hull,'geoms') else [hull])]); V=hull.difference(U).buffer(-1.1,join_style=2).buffer(1.1,join_style=2); L=sorted([g for g in(V.geoms if hasattr(V,'geoms') else [V]) if g.area>22],key=lambda g:-g.bounds[3]); cells=[]
    for k,g in enumerate(L):
        x0,y0,x1,y1=g.bounds; c=((x0+x1)/2,(y0+y1)/2); s=max(x1-x0,y1-y0)/2+7; Z=300/(2*s); im=crop(d,c[1]-s,c[1]+s,c[0]-s,c[0]+s,Z)[:300,:300]; im=cv2.copyMakeBorder(im,0,300-im.shape[0],0,300-im.shape[1],cv2.BORDER_CONSTANT,value=(255,255,255)); T=lambda p:(int((p[1]-c[1]+s)*Z),int((p[0]-c[0]+s)*Z)); ov=im.copy(); cv2.fillPoly(ov,[np.array([T(p) for p in g.exterior.coords])],(120,210,255)); im=cv2.addWeighted(ov,.4,im,.6,0)
        for r,p in zip(J['rooms'],P):
            if p.distance(g)<3: q=p.intersection(box(c[0]-s,c[1]-s,c[0]+s,c[1]+s)); q.is_empty or cv2.putText(im,r['k'][:9],(max(0,T(q.representative_point().coords[0])[0]-20),T(q.representative_point().coords[0])[1]),0,.34,(200,60,0),1,cv2.LINE_AA)
        cv2.putText(im,f'{d}{k}',(4,18),0,.6,(0,0,220),2); cv2.rectangle(im,(0,0),(299,299),(0,0,0),1); cells.append(im); print(f'{d}{k} area {g.area:.0f} x {x0:.1f}..{x1:.1f} y {y0:.1f}..{y1:.1f}')
    for s in range(0,len(cells),30):
        c=cells[s:s+30]; c+=[np.full((300,300,3),255,'u1')]*(-len(c)%6); cv2.imwrite(f'void_{d}_{s//30}.jpg',np.vstack([np.hstack(c[i:i+6]) for i in range(0,len(c),6)]))
