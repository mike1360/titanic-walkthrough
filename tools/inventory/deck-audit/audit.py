"""Run python3 audit.py [repo] with Shapely and the repo's web dependencies installed.
All products are written beside this script. No network or model changes."""
import sys, json, collections, csv, math, re, subprocess, os
from pathlib import Path
from shapely.geometry import Point, Polygon
sys.dont_write_bytecode=True
here=Path(__file__).resolve().parent
repo=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else here.parents[2]
pub=repo/'web/public'
sys.path.insert(0,str(repo/'blender'))
from deckkinds import KIND
def get(p): return json.loads(p.read_text())
if not os.environ.get('REUSE_GEOMETRY'):
    subprocess.run(['node',str(here/'decode.mjs'),str(repo)],check=True,stdout=subprocess.DEVNULL)
models=get(here/'geometry.json')
plan=get(pub/'plan.json')
listed={r['id'] for L in get(pub/'decks.json').values() for r in L}
def xy(p):
    u=v=0
    for y,x in zip(p[::2],p[1::2]):
        u+=x;v+=y;yield (u/10,v/10)
def poly(p,holes):return Polygon(p,holes).buffer(0)
def csvout(name,L):
    with open(here/name,'w',newline='') as f:
        if not L:return
        w=csv.DictWriter(f,fieldnames=list(L[0]));w.writeheader();w.writerows(L)
def count(L):return dict(collections.Counter(L).most_common())
def brief(L):return ', '.join(str(n)+' '+k if n>1 else k for k,n in count(L).items())
def label(r,d):
    n=str(r['n']);nm=r['name']
    ident=f'{d}-{n}' if re.fullmatch(r'\d+[A-Z]?',n) else None
    return (ident+' '+nm if ident and ident not in nm else nm)
rooms={};geometry={};plans={};unassigned=[];unmatched=[];issues=[];detail=[]
for s,m in models.items():
    d=rooms[s]=get(pub/s/'room.json')
    for r in d['rooms']:geometry[s,r['r']]=poly(r['p'],r.get('holes',[]))
    for t in m['materials']:
        mat=d['mats'].get(t)
        if not mat:issues.append([s,'missing material',t]);continue
        for k in ['tex','nrm']:
            if mat.get(k) and not (pub/'tex'/mat[k]).is_file():issues.append([s,'missing texture',mat[k]])
    for file in ['lm.jpg']+[f'env{i}.jpg' for i in range(len(d['probes']))]:
        if not (pub/s/file).is_file():issues.append([s,'missing file',file])
    for it in set(d['inst'])-set(m['templates']):issues.append([s,'no near mesh',it])
    if s not in listed:issues.append([s,'not indexed'])
for deck in plan['decks']:
    for p in deck['rooms']:
        s=p.get('z')
        pk,_,_,kind,*_=plan['kinds'][p['k']]
        g=poly(list(xy(p['p'])),[list(xy(q)) for q in p.get('h',[])])
        entry=dict(deck=deck['id'],plan_id=p['i'],kind=pk,name=p.get('n',kind),map_section=s or '',area_sqft=round(g.area,1))
        if p.get('a') and not s:continue
        if not s:
            likely=[]
            if not KIND.get(pk,{}).get('solid',True):
                likely=['working or storage space']
            entry.update(review='check owner' if likely else 'structure or separate model',x_ft=round(g.centroid.x,2),y_ft=round(g.centroid.y,2))
            unassigned.append(entry);continue
        if s not in models:unmatched.append(entry);continue
        hits=[]
        for r in rooms[s]['rooms']:
            k=(s,r['r']);h=geometry[k];overlap=g.intersection(h).area
            if overlap>.01:hits.append((overlap/g.union(h).area,r['k']==pk,k))
        if not hits:unmatched.append(entry);continue
        iou,same,key=max(hits)
        if not same or iou<.4:unmatched.append(entry)
        plans.setdefault(key,[]).append((entry,iou,same))
rows=[];fallbacks=[]
other={'door','lamp','wl','curt','bl','guard','stair','wtd'}
circulation={'corr','lobby'}
for s,m in models.items():
    d=rooms[s];inst=collections.defaultdict(list);flagged=collections.defaultdict(list)
    reached={p['r'] for p in d['portals']}
    while True:
        initial=len(reached)
        for e in d['doors']:
            if e['a'] in reached or e['b'] in reached: reached.update((e['a'],e['b']))
        if initial==len(reached):break
    for name,vs in d['inst'].items():
        shape=m['templates'].get(name)
        if not shape:continue
        for v in vs:
            group=v[7]
            if shape['fallback']:
                desc='Simplified stair material' if name.startswith(('stair','guard')) else 'Fallback door slab' if name.startswith('door') else 'Fallback box'
                adj=next(([e['a'],e['b']] for e in d['doors'] if e['r']==group),[group])
                fallbacks.append(dict(space=s,deck=d['deck'],group=group,rooms=' '.join(map(str,adj)),asset=name,material=shape['fallback'],finding=desc))
                for i in adj: flagged[i].append(desc+' '+name)
            if (s,group) not in geometry:continue # independent door groups
            b=shape['bounds'];x=(b[0]+b[3])/2;y=-(b[2]+b[5])/2;t=math.radians(v[3])
            u=v[0]+x*math.cos(t)-y*math.sin(t);w=v[1]+y*math.cos(t)+x*math.sin(t)
            dist=geometry[s,group].distance(Point(u,w))
            inst[group].append((name,shape['triangles'],dist))
    for r in d['rooms']:
        group=r['r'];k=r['k'];key=(s,group);kind=KIND[k];rec=kind['rec'];geom=geometry[key];name=label(r,d['deck'])
        stats=m['static'].get(str(group),{});tri=stats.get('triangles',0);mat=stats.get('materials',{})
        items=inst[group];obj=[(nm,n,dist) for nm,n,dist in items if nm.split('_')[0] not in other]
        names=[j[0] for j in obj];fx=[j[0] for j in items if j[0] not in names]
        lamps=[n for n in fx if n.startswith(('lamp','wl'))]
        valid=[n for n,_,dist in obj if dist<=.5]
        prefix=lambda *s:sum(n.startswith(s) for n in valid)
        reason=[];status='Contents detected';expected=found='';class_review=False
        if not tri:status='Missing geometry';reason.append('No static draw group')
        elif rec in circulation or rec is None:
            status='Circulation';reason.append('Stair, shaft or landing' if rec is None else 'Passage, entrance or lobby')
        elif not valid:
            if obj:status='Check placement';reason.append('All object centres outside footprint by more than six inches')
            else:
                status='No contents detected'
                if rec=='locker':reason.append('No shelving, cleaning equipment or hook rail')
                elif rec=='machine':reason.append('No machinery placed. deckrooms.py machine() only places a light')
                elif rec=='bare':reason.append('Ash access. Builder specifies bare room')
                elif rec=='coal':reason.append('No fuel or bins. Builder specifies lighting only')
                elif rec=='promenade':reason.append('Private promenade. Check for seating against the plans')
                elif rec=='wc':reason.append('No toilet fixture')
                elif rec=='wardrobe':reason.append('No wardrobe or trunk')
                elif rec=='none':reason.append('Hoist. Check equipment or shaft in adjoining space')
                elif k=='COLDSTORE' and 'fc_galv' in mat:reason.append('Built-in brine pipes, no stock or meat rail. See furn_service.py w_cold')
                else:reason.append('No room-specific equipment or stores')
        elif rec=='bath' and not prefix('bath'):
            status='Missing fixture';reason.append('No bathtub or shower. Hooks only' if all(n.startswith('hooks') for n in valid) else 'No bath or shower found')
        elif k=='BATHWC' and not prefix('wc'):
            status='Missing fixture';reason.append('Bath present, no WC for a BATHWC room')
        elif rec in ('cabin_f','cabin_s','cabin_t','cabin_c','dorm') and k!='F-SITTING':
            if not prefix('bed','bunk'):status='Missing fixture';reason.append('No bed or bunk')
            expected=kind.get('n') or int(k[1:])
            found=prefix('bunk')*2+prefix('bed')
            if rec=='cabin_f':
                class_review=found<expected
                if class_review:reason.append('First-class layout differs from the type number. Verify printed arrangement before changing beds or convertible seating')
            else:
                if found<expected:
                    if found:status='Check berth count'
                    reason.append(f'{found} apparent berth positions for {expected} in room type. Check other sleeping arrangements')
        elif rec=='hospital' and not prefix('cot'):status='Missing fixture';reason.append('No cot')
        elif rec in ['galley3','bakery'] and not prefix('range'):status='Missing fixture';reason.append('No cooking range')
        elif rec=='lav' and not prefix('wc','stall','urinal'):status='Missing fixture';reason.append('No WC, stall or urinal')
        if names and any(dist>.5 for _,_,dist in obj):reason.append('Check object centres beyond room outline')
        pl=plans.get(key,[])
        if not pl and status!='Circulation':reason.append('No matching map section polygon')
        doors=sum(group in (a['a'],a['b']) for a in d.get('doors',[]))
        ports=sum(group==a.get('r') for a in d.get('portals',[]))
        if group not in reached:reason.append('No path through local door graph to a portal. Check in walkthrough')
        if pl and pl[0][1]<.4:reason.append('Low map overlap. Check section boundaries or shape')
        if flagged[group]:reason.append(brief(flagged[group]))
        evidence=brief(names) or ('Other placements only: '+brief(fx) if fx else 'Static surfaces only')
        a=geom.representative_point()
        row=dict(space=s,deck=d['deck'],room_id=group,name=name,status=status,evidence=evidence,notes='. '.join(reason),kind=k,recipe=rec or '',area_sqft=round(geom.area,1),x_ft=round(a.x,2),y_ft=round(a.y,2),static_triangles=tri,object_count=len(obj),object_triangles=sum(q[1] for q in obj),other_placements=brief(fx),lights=len(lamps),doors=doors,portals=ports,plan_ids=' '.join(str(q[0]['plan_id']) for q in pl),plan_overlap=' '.join(str(round(q[1],3)) for q in pl),expected_berths=expected,approx_berths=found)
        row.update(connected_to_portal=group in reached,check_first_class_layout=class_review,fallbacks=brief(flagged[group]))
        rows.append(row)
        detail.append(dict(**row,materials=mat,objects=obj,plan=pl))
csvout('ordinary-decks.csv',rows)
csvout('unassigned.csv',unassigned);csvout('unmatched.csv',unmatched)
csvout('fallbacks.csv',fallbacks)
csvout('review.csv',[r for r in rows if r['status'] not in ('Contents detected','Circulation') or not r['connected_to_portal'] or r['check_first_class_layout'] or r['fallbacks'] or 'Low map overlap' in r['notes']])
(here/'ordinary-decks.json').write_text(json.dumps(detail,ensure_ascii=False,indent=1))
summary=dict(sections=len(models),listed_sections=len(listed),absent=sorted(listed-set(models)),rooms=len(rows),status=count(r['status'] for r in rows),objects=sum(r['object_count'] for r in rows),geometry=len([r for r in rows if r['static_triangles']]),no_contents=count(r['kind'] for r in rows if r['status']=='No contents detected'),missing_fixture=count(r['kind'] for r in rows if r['status']=='Missing fixture'),map_links=sum(len(L) for L in plans.values()),unmatched=len(unmatched),extra_groups=count(r['kind'] for r in rows if not r['plan_ids']),unassigned=len(unassigned),unassigned_check=count(r['deck'] for r in unassigned if r['review']=='check owner'),issues=issues,without_access=count(r['kind'] for r in rows if not r['doors']+r['portals']))
summary.update(fallback_placements=count(t['finding'] for t in fallbacks),first_class_layout_review=sum(t['check_first_class_layout'] for t in rows),
    no_placed_objects=sum(not t['object_count'] and not t['other_placements'] and t['status']!='Circulation' for t in rows),
    door_graph_isolates=[(t['space'],t['room_id']) for t in rows if not t['connected_to_portal']],
    plan_without_same_kind=sum(not same for v in plans.values() for e,iou,same in v))
(here/'summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2)[:2800])
