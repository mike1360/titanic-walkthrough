"""The officers' house, wheelhouse and bridge for the deck plans, taken from the rooms as they are built (rooms/officers.py, rooms/_house.py) instead of the builders' plate of 1911,
which shows Olympic's arrangement. Writes plans/edits/BOAT.json. Run from blender/ with a Python that has shapely:   $PY plans/boathouse.py && python3 planweb.py"""
import json,re,sys
from math import pi
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
L=open('rooms/officers.py').read().split('\n'); V=dict(pi=pi,HC=8.5,XO=22.35,YA=3.7,YF=98.9,t_=.13,DW=1.95,DH=6.3,print=print); a=next(i for i,l in enumerate(L) if l.startswith('RM={}')); b=next(i for i,l in enumerate(L) if l.startswith('for y in(90.15')); exec('\n'.join(L[a:b]),V); RM,DR=V['RM'],V['DR']
g=lambda *n:unary_union([box(RM[q]['b'][0]-.14,RM[q]['b'][2]-.14,RM[q]['b'][1]+.14,RM[q]['b'][3]+.14) for q in n])   # walls are .26 ft thick: half of each belongs to the room
R=[('Z','F2','Z'),('Y','F2','Y'),('bath','BR','bath'),('wc','WC','wc'),('X','F2','X','Xa'),('W','F2','W'),('U','F2','U'),('T','F2','T'),
 ('six','OFFICER','six','sixa'),('fifth','OFFICER','fifth'),('third','OFFICER','third'),('second','OFFICER','second'),('first','OFFICER','first'),('chief','OFFICER','chief'),('fourth','OFFICER','fourth'),
 ('pantry','OFFPANTRY','pantry'),('smoke','OFFSMOKE','smoke'),('clav','CAPTBATH','clav'),('cbed','CAPTBED','cbed'),('csit','CAPTSITTING','csit'),('nav','NAVROOM','nav'),('chart','CHARTROOM','chart'),('pilot','PILOT','pilot'),
 ('silent','SILENTROOM','silent'),('marconi','MARCONIROOM','marconi'),('mbed','MARCONIBED','mbed'),('lavwc','OFFLAV','lavwc'),('lav','OFFLAV','lav','lava'),('lavb','OFFLAV','lavb'),('oil','LOCKER','oil'),('stew','STEWARD','stew'),
 ('fcorr','F-CORR','fp','fpj','pc1','cc','sc1'),('ocorr','OFFCORR','cs','pc2','pc3','dp','sp','sc2')]
add=[]; ID={}; 
for i,(n,k,*q) in enumerate(R):
    P=g(*q).buffer(.02,join_style=2).buffer(-.02,join_style=2); P=P if P.geom_type=='Polygon' else max(P.geoms,key=lambda p:p.area); ID.update({x:8001+i for x in(n,*q)}); add.append(dict(id=8001+i,k=k,n='',p=[[round(x,2),round(y,2)] for x,y in list(P.exterior.coords)[:-1]],holes=[[[round(x,2),round(y,2)] for x,y in list(h.coords)[:-1]] for h in P.interiors],a=round(P.area,1)))
# the wheelhouse, and the bridge before it with its curved front
V2=dict(crom=None); H=open('rooms/_house.py').read(); NP=eval(re.search(r'_NP=crom\((\[.*?\]),6\)',H)[1]); WB,WO=10.05,109.05
add+=[dict(id=8101,k='WHEELHOUSE',n='',p=[[-WB,95.6],[WB,95.6],[WB,WO],[-WB,WO]],holes=[],a=270.),
      dict(id=8102,k='BRIDGE',n='',p=[[-13.95,99.5],[-WB,99.5],[-WB,WO],[WB,WO],[WB,99.5],[13.95,99.5]]+[[x,y] for x,y in NP if x<13.9][::-1]+[[-x,y] for x,y in NP if 0<x<13.9],holes=[],a=560.)]
add.append(dict(id=8103,k='LIFTGEAR',n='',p=[[-9.98,3.6],[9.98,3.6],[9.98,15.9],[-9.98,15.9]],holes=[],a=245.))
J=json.load(open('plans/BOAT.json')); keep={'CASING','TRUNK','FAN','VENT'}; gone=[]
for r in J['rooms']:
    X=[p[0] for p in r['p']]; Y=[p[1] for p in r['p']]
    if min(Y)>3.6 and max(Y)<112 and max(map(abs,X))<24 and r['k'] not in keep: gone.append(r['id'])
def at(x,y,no=()):
    from shapely.geometry import Point
    B=[(Polygon(r['p'],r['holes']).distance(Point(x,y)),r['id']) for r in add if r['id'] not in no]; d,i=min(B); return i if d<.5 else 0
doors=[]
for q in DR:
    if q['k'] in('stairs',): continue
    c=(q['a']+q['b'])/2; w=(q['p'][0]+q['p'][1])/2; x,y=(w,c) if q['ax']=='x' else (c,w); u=[0.,1.] if q['ax']=='x' else [1.,0.]; o=(.6,0) if q['ax']=='x' else (0,.6); A=at(x-o[0],y-o[1]); B=at(x+o[0],y+o[1],(A,)) 
    if not B and abs(y)<98 and abs(x)<22: B={'lift':8103,'fan':45}.get(q['n'])
    if B is None: continue   # the door across the officers' passage: the same room on both sides
    doors.append(dict(a=A,b=B,x=round(x,2),y=round(y,2),u=u,w=1.95,src='built'))
for s in(-1,1):
    doors.append(dict(a=8001+[r[0] for r in R].index('fcorr'),b=2,x=s*11.74,y=3.5,u=[1.,0.],w=1.95,src='built')); doors.append(dict(a=8101,b=8102,x=s*10.05,y=101.95,u=[0.,1.],w=2.3,src='built'))
json.dump(dict(deck='BOAT',remove=gone,add=add,doors=doors,drop_doors=[],notes=['Rooms of the officers, the captain and the Marconi operators, staterooms T to Z, wheelhouse and bridge as built in rooms/officers.py and rooms/_house.py.']),open('plans/edits/BOAT.json','w'),indent=0)
print(len(gone),'traced rooms out,',len(add),'in,',len(doors),'doors;',[(d['x'],d['y']) for d in doors if not d['a'] or not d['b']])
