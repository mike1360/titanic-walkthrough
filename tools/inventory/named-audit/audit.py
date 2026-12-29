"""Audit the shipping web tree without modifying it. Run with python3 audit.py [project-root]."""
import csv, json, sys, subprocess, re
from collections import Counter
from pathlib import Path

here = Path(__file__).resolve().parent
repo = Path(sys.argv[1]) if len(sys.argv)>1 else here.parents[2]
mesh = json.loads(subprocess.check_output(['node',str(here/'scan.mjs'),str(repo)]))

# Use model IDs from the scene builders. Exclude generic lights, windows and doors
# as evidence of furniture, equipment or stores in an ordinary room.
models = re.compile(r'^(?:bench|boat|chair.*|crane|s?winch|caps|boll|table.*|settle.*|set[0-9]?|liftcar|gymcycle|oarstand|horse|case|couch|cchair|basin|slab|needle|slchair|bshell|shovel|bucket|barrow|tele|cpw.*|cpt.*|dish|jug|loaf|hathook|panel|pfeed|pdup|ov|bas|mix|urn|chr|chl|tab|lk[abc]|wing|wri|bed.*|berth.*|bunk|bath.*|desk.*|bn|tbo|ftn|palm.*|rde.|rdwt|rdso|ra_chair.*|ra_table.*|ra_palm.*|rr_chair|rr_sofa|rr_table|sm\w*chair|smtable.*|smsettee|s2settle|s2chair.*|s2lift|s2table|piano|pstool|cherub|chest|pbl[wc]|pcir[AB]|poil|so[fv].*|easy|tub|ctab|stool|boots|oilc|wcp|smbot\d+|sv_urinal_f|sv_basin_f|bdoor|box|arc|lumps|coll|dav[abc])$')
static={
'BRIDGE':'tele w2_teak', 'WHEELHOUSE':'w1_teak clockf', 'WINGCAB':'lampg b_brass',
'COMPASS':'brass', 'SILENTROOM':'mach cable dial', 'OFFPANTRY':'china silver',
'STEAMROOM':'teakt copper', 'SQUASH':'grip gut rubber ash bulb', 'CHAIN':'chain',
'CARGO':'sack deal', 'ENGINEUPPER':'dial dkpump', 'TURBINEUPPER':'pump pflange',
'DYNAMOUPPER':'cast lead', 'ENGCASING':'dkpump lad','ENGINEROOM':'cp_web cp_wheel',
'ASHEJECTOR':'pump dial','COALBUNKER':'coal scorch'
}
def hits(row, kind):
    items = row.get('placed',row.get('instances',{}))
    keys = sorted((k for k in items if models.fullmatch(k)), key=items.get,reverse=True)
    if kind == 'stairs2': keys = sorted(keys,key=lambda k:k not in ('piano','pstool','cherub','liftcar'))
    evidence = [f'{k} × {items[k]}' for k in keys[:7]]
    fixed = row['fixed']
    fields = [k for k in static.get(kind,'').split() if k in fixed]
    if fields: evidence.append('GLB materials '+', '.join(fields))
    return ' / '.join(evidence)
def structural(row):
    return ' / '.join(filter(None, [
        'Models '+', '.join(list(row['placed'])[:5]) if row['placed'] else '',
        'GLB materials '+', '.join(list(row['fixed'])[:5]) if row['fixed'] else ''
    ]))
def area(row):
    k=row['kind']
    ev=hits(row,k)
    if row['section']:
        return 'also_in_section',row['section'],'See deck section results for locker contents. The boiler scene is a second assignment.'
    if k=='LIFTGEAR':
        return 'omitted', 'NEXT.md line 44','The registry assignment covers a door and a light. The lift gear room was left out.'
    if k=='FAN': return 'review_equipment',structural(row),'Fan room assigned to officers’ quarters. No clear machinery sample.'
    if k in 'CASING CASINGLINING VENT TRUNK FUNNEL VOID LIGHTAIR HATCH'.split():
        return 'structure',structural(row),'Structural or service feature. No movable furnishings expected.'
    if k in 'BOATDECK ROOFLOUNGE ROOFSMOKE POOP FCSLE WELLAFT WELLFWD S-PROM CUTTER COLLAPSIBLE LIFEBOAT'.split():
        return 'exterior',ev or structural(row),'Deck, roof or exterior equipment.'
    if k in 'STAIRWELL F-STAIR LIFT S-LIFT VESTIBULE OFFCORR F-CORR TB-CORR S-ENTR S-ENTAFT S-ENTFWD F-ENTFWD F-ENTAFT F-ENTRANCE F-ENTBOAT F-GRANDFWD T-ENTRANCE T-STAIRFWD T-STAIRF GALLEYPASS SQUASHSTAIR WTDOOR'.split():
        return ('circulation',ev or structural(row),'Passage, landing, shaft or stair.') if ev or structural(row) else ('review_route','','No geometry sample inside this polygon. Inspect the adjacent landings and the level below.')
    if k=='COALBUNKER':
        if row['deck']!='T':
            if not structural(row): return 'review_bunker','','No geometry sample. May be part of a bunker below.'
            return 'upper_bunker',ev or structural(row),'Upper part of a multi-level bunker. Coal may be on T.'
        if row['room_id']==54:
            return 'deliberately_sparse', ev,'Boiler 5. The builder depicts fire damage in a bunker cleared of coal. See research/making/boilers.md.'
        if not ev: return 'review_bunker',structural(row),'No sampled coal. Check the storage area and nearby walls.'
    if k=='SQUASH' and row['deck']=='F': return 'upper_level',ev,'Upper court level. Equipment is on G.'
    if k in ['ENGINEUPPER','TURBINEUPPER','DYNAMOUPPER','ENGCASING']:
        return 'upper_level',ev or structural(row),'Part of a multi-level machinery room.'
    if k=='CARGO': return 'deliberately_sparse',ev,'Cargo in a partially filled hold. See research/making/holds.md.'
    if not ev: return 'review_contents',structural(row),'No recognized fitting sampled in this polygon.'
    notes={'STEAMROOM':'Slatted benches and piping in baths.py.', 'SQUASH':'Racquets and balls in squash.py.', 'WINGCAB':'Bridge wing lamp and brasswork in boatdeck2.py.', 'OFFPANTRY':'Service ware in officers.py. The separate mess pantry is missing.'}
    return ('model_evidence' if '×' in ev else 'material_evidence'), ev, notes.get(k,'')
def unassigned(row):
    d,k,i=row['deck'],row['kind'],row['room_id']
    if k=='CARGO': return 'omitted','NEXT.md line 44','Lower holds 1 and 2 deliberately omitted.'
    if d=='BOAT':
        if i in (13,41,35): return 'exterior_only','boatdeck2.py lines 259–268','Closed house near funnel three. No interior or equipment found.'
        if i in (21,43): return 'exterior_only','boatdeck2.py lines 327–340','Outer walls, roof and surface doors over the smoking room. No store interior found.'
        if i in (10,11): return 'tank_enclosure','boatdeck2.py lines 269–277','Tank room exterior. A passage through the port side reaches the engine room.'
        if i in (77,80,84): return 'review_route',structural(row),'Stair label inside a closed deckhouse. No linked stair route found.'
        if i==8: return 'structure',structural(row),'Glazed housing over the after staircase.'
    if k in ('F-PROM','PROMB'):
        return 'exterior_overlap',hits(row,k) or structural(row),'Promenade or open deck. Nearby scenes cover this footprint despite missing map assignment.'
    if d=='B' and k=='LOCKER': return 'review_locker',structural(row),'Only engine framing sampled. No separate locker fit-out found.'
    if d=='E' and k=='STORE':
        target={376:'deckE4 46',379:'deckE3 44',380:'deckE5 63',393:'deckE1 47'}[i]
        return 'plan_conflict', target,'Store footprint overlaps a stair group in the released deck section. Check the intended use.'
    if k=='COALBUNKER': return 'upper_bunker',structural(row),'Boiler geometry in the upper volume. Check coal at the tank top.'
    if k=='ASHEJECTOR': return 'review_equipment',structural(row),'Structural geometry only here. Pumps occur at tank-top level.'
    if k in ('FAN','FANTANK'): return 'review_equipment',structural(row),'Service area. Check fan machinery and access.'
    if k=='TANKROOM': return 'review_equipment',structural(row),'No separately assigned tank room.'
    if k=='STAIRWELL': return 'review_route',structural(row),'Check the adjoining decks.'
    if k=='HATCH': return 'hatch','NEXT.md line 44','Hatch label. Cargo hatches deliberately closed. Individual hatch state unverified.'
    return 'structure',structural(row),'Structural, service or equipment label. No independent room presumed.'
def make(row,fn):
    status,ev,notes=fn(row)
    return {key:row[key] for key in ['space','deck','room_id','name']} | dict(status=status,evidence=ev,notes=notes,kind=row['kind'],overlapping_scenes=', '.join(row.get('nearby',{})),bbox_feet=', '.join(map(str,row['bbox'])),model_centres=sum(row['placed'].values()) if row.get('sampled') else '',fixed_vertices=sum(row['fixed'].values()) if row.get('sampled') else '')
def scene(row):
    id=row['space']
    ev=hits(row,{'squash':'SQUASH','holds':'CARGO'}.get(id,id))
    if id=='stair3':
        ev='Stair materials '+', '.join(k for k in row['fixed'] if k in ('st_rod','st_teak','st_tract'))
    status='asset_problem' if row['missing'] or not row['meshes'] else 'circulation' if id=='stair3' else 'content_evidence' if ev else 'review_contents'
    source={'boatdeck':'boatdeck2'}.get(id,'_boilers' if id.startswith('boiler') else id)
    return dict(space=id,deck=row['deck'],room_id='',name=row['name'],status=status,evidence=ev,notes='Scene-wide sample. See plan areas for exceptions.',builder='blender/rooms/'+source+'.py',meshes=row['meshes'],file_checks=row['files'],missing=', '.join(row['missing']),portal_links=row['portals'],linked_polygons=sum(r['space']==id for r in mesh['areas']))
summary = dict(plan_polygons=mesh['planCount'],unregistered=mesh['missing'],missing_files_or_models=sum(len(r['missing']) for r in mesh['spaces']))
for name,rows in [('named-audit',list(map(scene,mesh['spaces']))),('named-areas',[make(r,area) for r in mesh['areas'] if r['space']]),('unassigned',[make(r,unassigned) for r in mesh['areas'] if not r['space']])]:
    with open(here/(name+'.csv'),'w',encoding='utf-8',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary[name]={'count':len(rows),'statuses':Counter(r['status'] for r in rows)}
    for r in rows:
        if r['status']=='review_contents':print(r['space'],r['deck'],r['room_id'],r['name'],r['evidence'])
print(json.dumps(summary,indent=2))
(here/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
