"""Extra fittings in ship feet. Run before build.mjs. Needs Shapely, as do the original deck plans."""
from pathlib import Path
import json
import sys
from shapely.geometry import Polygon, box, Point
from shapely.affinity import rotate

repo=Path(__file__).resolve().parents[2]
web=repo/(sys.argv[1] if len(sys.argv)>1 else ('web' if (repo/'web/src/outfit.js').exists() else 'web'))
data = {}
plan = {}
footprints = {}
first = 'research/MATERIALS-FIRST.md'
other = 'research/MATERIALS-OTHER.md'
recipes = 'blender/deckrooms.py'
def section(s):
    if s not in data:
        data[s]=json.loads((web/'public'/('deck'+s)/'room.json').read_text())
    return data[s]

def entry(s,i,evidence,source,confidence='Interpretive fittings and placement'):
    r=section(s)['rooms'][i]
    assert r['r']==i
    items=plan.setdefault('deck'+s,[])
    for a in items:
        if a['room_id']==i:
            a['evidence']+=' '+evidence
            if source not in a['source']: a['source']+=' / '+source
            return a
    a=dict(room_id=i,name=r['name'],evidence=evidence,source=source,confidence=confidence,placements=[],replacements=[])
    items.append(a)
    return a

def place(s,i,evidence,source,confidence='Interpretive fittings and placement'):
    row=entry(s,i,evidence,source,confidence)
    r=section(s)['rooms'][i]
    polygon=Polygon(r['p'],r['holes']).buffer(.001)
    def add(model,size,x,y,a=0,z=0,solid=True):
        w,d,h=size
        x,y=round(x,4),round(y,4)
        footprint=rotate(box(x-w/2,y-d/2,x+w/2,y+d/2),a)
        label=(s,i,model,x,y)
        assert polygon.covers(footprint), ('wall',label,footprint.difference(polygon))
        assert z+h<r['h'] and z>=0,('ceiling',label,r['h'])
        for v in section(s)['doors']+section(s)['portals']:
            if 'a' in v and i in(v['a'],v['b']): p=Point(v['x'],v['y'])
            elif v.get('r')==i and 'c' in v: p=Point(v['c'][:2])
            else: continue
            assert not solid or footprint.distance(p)>.77, ('threshold',label,p)
        others=footprints.setdefault((s,i),[])
        for key,shape,b,t in others:
            assert z>=t or z+h<=b or not footprint.intersects(shape),('overlap',label,key)
        others.append((label,footprint,z,z+h))
        row['placements'].append(dict(model=model,pose=[x,y,z,a],size=size,solid=solid))
    return add

# The original decorators could not turn a 4-foot linen press or a cleaning stand into these recesses.
# Use the long wall behind each doorway. Keep low shelves clear of the B Deck windows.
for s in 'A1 A2 B1 C1 C2 C3 D2 D4 E2 E3 E5 E6 E7 F1 F2 F5 F6 G4'.split():
    J=section(s)
    for r in J['rooms']:
        i=r['r']
        if r['k'] not in ('LOCKER','STORE'):continue
        if r['k']=='STORE' and (s,i) not in (('E2',26),('E2',27),('E3',22),('E5',30),('E5',31)):continue
        if any(p[7]==i for k,v in J['inst'].items() for p in v if not k.startswith(('lamp','door','stair','guard'))):continue
        x0,y0,x1,y1=Polygon(r['p']).bounds
        if (s,i)==('E2',26):y0=65.4
        door=next(d for d in J['doors'] if i in (d['a'],d['b']))
        if door['x']>x1-.05: x,y,a=x0+.385,(y0+y1)/2,-90
        elif door['x']<x0+.05: x,y,a=x1-.385,(y0+y1)/2,90
        elif door['y']<y0+.05: x,y,a=(x0+x1)/2,y1-.385,180
        else: x,y,a=(x0+x1)/2,y0+.385,0
        if (s,i)==('A2',4): x,y,a=x1-.38,(y0+y1)/2,90  # double-ended to the promenade
        if (s,i)==('E2',33): x,y,a=-8.18,110.658,180  # keep the ladder well clear
        width=y1-y0 if abs(a)==90 else x1-x0
        model='stores' if r['k']=='STORE' else ('linen' if (s=='B1' or i%3!=1) else 'polish')
        if model=='stores': contents='Lipped deal shelves with tins and tied parcels.'
        elif model=='linen': contents='Folded linen and rolled towels on a shallow deal rack.'
        else: contents='Housekeeping rack with brushes, tins and dusters.'
        if width>3.7 and s!='E2':
            model+='_wide'
            w=3.12
        elif width<2.0:
            model+='_small'
            w=1.42
        else:w=1.77
        put=place(s,i,contents,recipes+' / '+('locker' if r['k']=='LOCKER' else 'store'))
        put(model,[w,.665,2.25],x,y,a,.52 if s=='B1' else (2.32 if i%2 else 2.58))

for side,i in [(1,19),(-1,45)]:
    put=place('B1',i,'Mahogany wardrobe against the inboard wall.',recipes+' / wardrobe')
    put('ward_mah',[2.21,1.76,6.6],side*15.97,25.67,-90*side)
for i,y in [(49,121.5),(59,129.05)]:
    put=place('F1',i,'Linen press stocked with folded and rolled laundry.',recipes+' / linen')
    put('shelf_linen',[4,1.5,6.55],-18.10,y,-90)
for s,i,x,y,a in [('A2',13,-27,-236.07,0),('A2',16,27,-236.07,0),('C4',58,44.17,-292.2,90),('D3',29,-44.00,-315.93,-90)]:
    put=place(s,i,'High cistern, flush pipe and lavatory pan.',recipes+' / bath and wc')
    put('wc_t' if s=='D3' else 'wc_f',[1.46,1.84,7.15],x,y,a)
for s,i,x,y,a,small in [
    ('E1',27,-10.33,165.76,90,True),('E2',25,-21.4,78.78,-90,True),
    ('E6',39,8.88,-361.51,90,True),('E6',41,9.31,-386.87,90,True),
    ('E6',75,9.13,-376.88,90,True),('E6',76,7.43,-371.79,0,True),
    ('F4',33,-30.44,-252.82,90,False),('F5',43,-5.27,-391.09,180,False)]:
    put=place(s,i,'Enamel bath and supply fittings sized to the bay. Existing towel pegs retained.',recipes+' / bath')
    put('bath_short' if small else 'bath_plain',[4.96,1.86,7.15] if small else [5.61,2.22,7.15],x,y,a)
put=place('E5',41,'Two-tier iron berth with bedding beside the existing washstand and locker.',recipes+' / berths','Two berths on plan, fitted position interpretive')
put('bunk_iron',[6.07,1.94,5.65],-31.49,-219.38,90)

for side,i in [(1,8),(-1,17)]:
    put=place('B2',i,'Natural cane chairs, round tables, a settee and two loungers. Potted foliage at the ends.',first+' §3.3 / [BULL], blender/rooms/palm.py and prom.py','Cane chairs, tables and loungers documented. Arrangement and plants interpretive')
    # The upper framing follows each window and the two thresholds on room.glb.
    row=entry('B2',i,'Half-timbered framing and grey-buff roughcast.',first+' §3.3 / [BULL], [MARS3], [SB] p.90')
    row['confidence']+='. Framing material documented, colour and arrangement inferred'
    row['trim']=dict(model='frame_s' if side>0 else 'frame_p',pose=[side*38.7625,-53.805,.02,0],size=[13.796,48.05,8.23])
    def seat(model,size,x,y,a=0):put(model,size,side*x,y,a*side)
    for y in (-44,-67):
        seat('tableq',[2.88,2.90,2.42],42,y)
        seat('chairq',[2.30,1.95,3.04],42.2,y-3.15,8)
        seat('chairu',[2.4,2,2.66],42.35,y+3.19,163)
        seat('chairv',[2.30,1.95,2.96],38.88,y,-87)
    seat('settleb',[6.23,1.95,3.14],33.15,-74.0,-89)
    seat('palmc',[3.73,2.1,5.87],43.24,-76.4,0)
    seat('palmd',[3.66,2.08,5.70],43.40,-31,180)
    for x,y,a in [(42.27,-52.4,8),(42.27,-58.2,-8)]:seat('lounger',[4.58,1.88,3.20],x,y,a)
    seat('tableq',[2.88,2.90,2.42],42.8,-55.3)

for s,i,x,y in [('D3',27,17.88,-223.65),('F4',34,24.98,-202.20)]:
    put=place(s,i,'Meat hooks and hanging provisions on a galvanised rail beneath the ceiling.',other+' §5.6 / [TTSM ch.36–37]','Rail type documented, contents and placement interpretive')
    put('meatrail',[4,.65,5.62],x,y,-90,1.98)
    if s=='D3':
        put('cold_shelf',[2.7,1.2,6.55],19.69,-226.52)
        entry(s,i,'Shelved provisions in the aft bay.','blender/tex_fc.py / provision stencils')
for i,spots in [(9,[(32.6,-239.68,180),(38,-239.68,180),(43.3,-239.68,180),(43.3,-244.37,0)]),
               (23,[(-31.2,-272.25,0)]),(42,[(-43.95,-270,-90),(-35.9,-269.75,90)])]:
    put=place('D3',i,'Iron fuel bins, broken '+('coke' if i==23 else 'coal')+' and a long-handled shovel.',other+' §§5.2, 6.9 / galley fuel handling')
    for k,(x,y,a) in enumerate(spots):put('coke' if i==23 else ('coal' if k%2==0 else 'coal_low'),[4.36,2.98,4.42],x,y,a)
for s,i,x,y,a in [('D3',28,-30,-329,0),('G3',24,-31.35,-323.08,180)]:
    put=place(s,i,'Riveted guides with an overhead sheave, load chain and hook.',other+' / [HOIST]')
    put('hoist',[3.54,.63,7.35],x,y,a)
for s,i,spots in [
 ('E2',4,[(-27.1,68,0),(-27.1,73.95,180)]),('E3',6,[(-27.1,-103.39,0),(-27.1,-97.3,180)]),
 ('E4',3,[(43.37,-157.11,180),(43.37,-163.09,0)]),('F2',46,[(-30.63,64.10,0)]),
 ('F3',7,[(-43.18,-107.76,0)]),('F3',8,[(43.77,-167.86,0)]),('F3',9,[(43.38,-5.26,0)])]:
    put=place(s,i,'Iron ash skips with lifting bails, shovels and wire slings at the handling station.',other+' §§6.8, 6.9 / [SB] pp.47–49')
    for x,y,a in spots:put('ash',[3.3,1.81,4.42],x,y,a)

put=place('D3',7,'A pair of 30 kW emergency generating sets with reciprocating steam engines, copper commutators, flywheels and instrument board.',other+' §§6.4–6.5 / [BOT-E], [SB] p.108','Two 30 kW sets documented. Mechanical details, colour and position interpretive')
for x in (-4.4,3.35):put('dynamo',[7.05,3.18,5.74],x,-299.74)
put('switchboard',[4.12,1.09,6.88],-9.40,-296.31,-90)
put=place('F3',5,'Sirocco centrifugal fan and ducted hot-air heating bank for the Turkish baths.',other+' / Turkish baths and '+recipes+' / fan','Hot air plant on plan. Equipment and position interpretive')
put('sirocco',[4.33,3.17,4.95],23.53,-46.8,-90)
put('heater',[6.45,2.65,6.81],25.32,-52.9)
put=place('G3',8,'Refrigeration service bay with chilled pipe returns, a valved pump and an instrument board.',other+' §6.6 / [SB] pp.66–67','Interpretive ancillary fittings. Principal refrigerating engines located separately')
put('brine_pump',[5.8,2.81,4.67],-21.71,-349.26)
put('switchboard',[4.12,1.09,6.88],-24.94,-337.56,-90)
put('cooling',[7.10,1.22,6.5],-18.57,-341.3,90)
put=place('G3',28,'Riveted brine tank with sight gauge, valve manifold and guarded pipe return.',other+' §§5.6, 6.6 / [SB] p.67')
put('brine_tank',[7.41,3.23,6.55],-38.63,-266.60,90)
put('cooling',[7.10,1.22,6.5],-44.51,-265.75,-90)
put=place('G3',29,'Engine oil storage with fill pipes, riveted tank seams, drain valves and level glasses.',recipes+' / lamps and plan room name','Engine oil tanks on plan. Sizes, count and hardware interpretive')
for x,y,a in [(-30.77,-268.73,90),(-30.77,-258.17,90),(-32.89,-226.21,180),(-43.49,-229.45,-90)]:
    put('oil_tank',[7.25,2.94,6.07],x,y,a)
for y in (-252.02,-247.39,-242.61,-236.46):
    put('oil_drum',[2.32,2.14,4.54],-37.92,y,-90)
put=place('O2',4,'Brine circulation pumps with duplex cylinders, shared flanged valve headers and pressure dials.',other+' §§5.6, 6.6 / [SB] p.67')
for x in (-41.42,-32.26):put('brine_pump',[5.8,2.81,4.67],x,-243.35,0)
put=place('O2',14,'Insulated evaporator banks, guarded zinc coils and brine return manifolds.',other+' §§5.6, 6.6 / [SB] p.67','Evaporators at orlop level documented. Casing and pipe routes interpretive')
for y in (-252,-259.87,-267.78):put('evaporator',[7.25,3.18,6.62],-32.28,y,90)
for y in (-251.77,-259.5,-267.13):put('cooling',[7.10,1.22,6.5],-39.68,y,-90)

assert sum(len(v)for v in plan.values())==125
# Seven single-door areas are tagged as circulation. The A bar lobbies
# get serving china. Leave the centre free of furniture. Other lobbies
# and the cross passage on C have through traffic.
sources='Service outlines in blender/plans/edits. Fittings from furniture library, furn_stores.py'
put=place('A1',39,'Steward’s linen rack and a wall rack of cleaning supplies.',sources)
put('shelf_linen',[4,1.5,6.55],7.01,90.58,-90)
put('polish',[1.77,.665,2.25],8.23,96.37,180,2.48)
put=place('B1',69,'Towel rack and cleaning supplies in a shallow service bay.',sources)
put('linen_wide',[3.12,.665,2.25],4.02,90.79,-90,3.21)
put('polish',[1.77,.665,2.25],6.12,89.25,0,2.27)
put=place('B2',79,'Linen press, service china and tied bundles by the pantry.',sources)
put('shelf_linen',[4,1.5,6.55],1.8,-144.1,-90)
put('crockery',[3.92,1.46,6.48],4.83,-145.44)
put('stores',[1.77,.665,2.25],8.11,-145.81,0,2.89)
for i,x,y,a in [(47,14.43,-312.2,-90),(48,-14.55,-312.38,90)]:
    put=place('C4',i,'Steward’s press with folded linen and a separate housekeeping rack.',sources)
    put('shelf_linen',[4,1.5,6.55],x,y,a)
    put('polish_wide',[3.12,.665,2.25],x+(-3.01 if a==90 else 3.01),y+2.28,180,2.37)
put=place('A2',6,'Shallow shelf of serving china at the bar end of the lobby.',sources)
put('bar_china',[2.76,1.15,5.12],9.14,-329.94,90)
put=place('A2',24,'Service dresser and crockery at the sides of the bar lobby.',sources)
put('sideboard',[4,1.69,6.35],11.86,-165.85,-90)
put('crockery',[3.92,1.46,6.48],19.74,-166.78,90)
assert sum(len(v)for v in plan.values())==132
for s in ['C3','D3','E6','G3','O2']:
    J=section(s)
    for model in ('safe','door_cold'):
        for k,p in enumerate(J['inst'].get(model,[])):
            if model=='safe':
                row=entry(s,p[7],'Plate safe with recessed door, pinstriping, dial, exposed hinges and spoked locking handle.',recipes+' / office safe footprint')
            else:
                d=next(d for d in J['doors'] if d['r']==p[7])
                i=d['b'] if d['a']==0 or (s=='G3' and d['a']==5) else d['a']
                row=entry(s,i,'Insulated pine door with iron straps, hinge pins and lever latch.',other+' §5.6 / [TTSM ch.36]','Construction documented. Hardware details interpretive')
            row['replacements'].append(dict(model=model,index=k))
# E393 is the thin band between the twin stair and the four-berth cabin.
# The reconstruction key says L. Show only an inset face above the bench.
row=entry('E1',14,'Painted locker front with louvres and a brass catch above the seat.','The Shipbuilder, Plate IV and Beveridge E Deck, L','Probable locker. The access side and joinery are inferred.')
row['trim']=dict(model='stair_locker',pose=[-24.67,150.03,2.78,90],size=[2.38,.26,3.46])
plan={k:sorted(v,key=lambda a:a['room_id'])for k,v in sorted(plan.items())}
(web/'src/outfit-plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=1)+'\n')
print('Sections',len(plan),'rooms',sum(map(len,plan.values())),'placements',sum(len(v)for v in footprints.values()))
