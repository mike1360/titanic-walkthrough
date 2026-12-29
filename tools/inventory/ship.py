"""Compile a local, searchable register. Preserve the c3f9cd9 audit as the baseline."""
from pathlib import Path
import csv,json,subprocess,sys,base64
base=Path(__file__).resolve().parent
root=base.parents[1]
web=root/'web'
src=web/'src'
def read(s):
    with (base/(s+'.csv')).open() as f:return list(csv.DictReader(f))
def data(p):return json.loads(p.read_text())
audit=data(Path(sys.argv[1]) if len(sys.argv)>1 else base/'walk.json')
assert sum(len(v) for v in audit.values())==1784
assert all(q.get('pose') and q.get('visible') for entries in audit.values() for q in entries)
if len(sys.argv)>1:(base/'walk.json').write_text(json.dumps(audit,separators=(',',':'))+'\n')
deep=json.loads(subprocess.check_output(['node','--input-type=module','-e',"import {deepSpaces as d} from './deep.js'; console.log(JSON.stringify(d))"],cwd=src))
visits={k:o for o in deep for k in o['planRefs']}
houses={o['deck']+':'+str(o['room_id']):o for o in data(base.parent/'deckhouse-inventory.json')}
fits={(i,str(o['room_id'])):o for i,v in data(src/'outfit-plan.json').items() for o in v}
beds={(i,str(o['r'])):o for i,v in data(src/'accommodation.json').items() for o in v}
queue={(r['space'],r['room_id']) for r in read('deck-audit/review')}
review=data(src/'plan-review.json')
trim=data(base/'circulation.json')
named=data(base/'named-details.json')
assert len(trim)==207 and len(named)==33
views={r['deck']+':'+r['room_id']:{'host':r['space'],**{k:o[k] for k in ('view','confidence','evidence')}} for r in read('named-audit/named-areas')
       if 'view' in (o:=named.get(r['deck']+':'+r['room_id'],{}))}
assert len(views)==15
(src/'bunker-views.json').write_text(json.dumps(views,ensure_ascii=False,indent=1)+'\n')
rows=[]
for key,origin in [('deck-audit/ordinary-decks','Deck group'),('named-audit/named-areas','Named area'),
                   ('named-audit/unassigned','Plan feature'),('named-audit/named-audit','Whole scene')]:
 for r in read(key):
    s,id,n,d=r['status'],r['space'],r['room_id'],r['deck']
    name,ev,notes=r['name'],r['evidence'],r['notes']
    ref=d+':'+n
    old=(s.startswith('review_') or s in ['plan_conflict','exterior_only','omitted','tank_enclosure','deliberately_sparse'])
    original=s.replace('_',' ').capitalize()
    status={'content_evidence':'Scene fitted','model_evidence':'Model present','material_evidence':'Material sample','also_in_section':'Shared with deck','upper_bunker':'Bunker above coal level','upper_level':'Upper level'}.get(s,original)
    url=id or ''
    check=None
    kind=r.get('kind','')
    plan=r.get('plan_ids','')
    if origin=='Deck group':
        pair=id,n
        old=pair in queue
        url=id+'/'+n
        result=next(x for x in audit[id] if str(x['r'])==n)
        o=fits.get(pair)
        if o and o['placements']:
            status='Fitted interior'
            ev=o['evidence']
            notes=o['confidence']+'. '+o['source']
        elif o and o['replacements'] or 'door_cold' in r['fallbacks']:
            status='Detailed fittings'
            ev='Insulated cold-store door with securing hardware.' if 'door_cold' in r['fallbacks'] else o['evidence']
            notes='The original hinges and door swing are preserved.' if 'door_cold' in r['fallbacks'] else o['confidence']
        elif pair in beds:
            if beds[pair]['basis']=='fitted':
                status='Berths refitted'
                ev=str(beds[pair]['expected'])+' places. '+', '.join(m[0] for m in beds[pair]['items'])
                notes='Layout inferred from room size and the number of berths. The positions are provisional.'
            else:
                status='Traced arrangement'
                ev='One two-tier berth and a sofa in the traced E Deck layout.'
                notes='The generic class code suggests four places. Additional sleeping arrangements are uncertain.'
        elif r['check_first_class_layout']=='True':
            k=[u[0] for u in data(root/'blender/plans/edits'/(d+'.json'))['furn'][r['plan_ids']]]
            assert ('bed1' in k and ('sofa' in k or 'bed3' in k))
            status='Traced arrangement'
            notes=('Two bed outlines in A-36. A third sleeping place is unconfirmed.' if 'bed3' in k else 'One bed and a sofa in the traced B Deck layout. A separate second bed is unconfirmed.')
        elif id=='deckC5' and n in ('4','5'):
            status='Well deck access'
            name=('Starboard' if n=='4' else 'Port')+' deck store'
            notes='Twin bins, rope and gear. Use the blue door marker to return to the well deck. Contents inferred.'
        elif 'stair_fl_' in r['fallbacks']:
            status='Iron ladder'
            notes='Iron finish on the existing ladder, brackets and rungs.'
        elif url=='deckE1/30':
            status='Hanging recess'
            notes='The shallow rail is reached from the passage. Its outline differs between the two plans.'
        elif url=='deckB3/0':
            status='Well deck access'
            notes='The steps down to C Deck are modelled in the outdoor scene, including the port-side handrails.'
        elif 'Low map overlap' in notes:
            check=d+':'+plan
            assert check in review
        if result.get('approach'):notes+=' View from the adjoining landing.'
        elif result.get('threshold'):notes+=' View from the threshold.'
        if o and o.get('trim',{}).get('model')=='stair_locker':
            ev+=' '+o['evidence']
            notes=o['confidence']+'.'
        if url=='deckO2/0':name='No. 6 cargo hold';notes='Cargo and lamps are already fitted here. The hatch above remains shut.'
    elif ref in houses:
        o=houses[ref]
        status='Boat Deck fit-out' if d=='BOAT' else 'Ash ejector'
        id=o['space'];ev=o['evidence'];notes=o['source']+'. '+o['confidence']
        url=id+('/p'+n if d=='BOAT' else '')
        if ref=='BOAT:21':name='Deck games and chair store'
        if ref=='BOAT:43':name='Cloak room and deck stores'
    elif ref in visits:
        o=visits[ref];id=o['id'];url=id+'/p'+n
        status='New compartment'
        ev=o['evidence'];notes=o['source']+'. '+o['confidence']
        if id=='deepCoalPort':notes+=' O and T show the same bunker at different levels.'
    elif ref in review:
        check=ref
    elif ref in named and s=='material_evidence':
        o=named[ref]
        status='Coal at the chute' if kind=='COALBUNKER' else 'Fixed fittings'
        ev=o['evidence']
        notes=o['confidence']+' '+o['source']
        if ref in ('BOAT:9003','BOAT:9004') or 'view' in o:url=id+'/p'+n
    elif s=='deliberately_sparse':
        status='Sparse by design';notes='The fire-affected bunker retains scattered coal and heat damage.' if n=='54' else 'A partial cargo of sacks and cases leaves a working aisle.'
    elif s=='review_route':
        status='Route traced'
        if ref=='C:1601':
            url='deckC5/6';notes='Shaft escape landing, continuous with the ladder below.';ev='C5 landing 6 and D4 ladder 80'
        else:
            url='stair2a';notes='Flights in the after second class staircase connect B through G. The visit begins in its entrance hall.';ev='research/rooms/stair2a.md'
    if id=='stair2a' and ref in ('B:164','C:345','E:318','F:308'):
        name='Open well of the after second class staircase'
        kind='STAIRWELL'
        status='Open stairwell'
        notes='A rail surrounds the opening between flights. The second class lift was at the forward stair. Visit the C Deck railing.'
        ev='The Shipbuilder, p. 107 and the Olympic purser’s office photograph. See research/rooms/stair2a.md.'
        url='stair2a/well'
    if check:
        o=review[check]
        status=o['status']
        name=o['name']
        ev=o['evidence']+' '+o['source']+'.'
        notes=o['confidence']
        plan=check.split(':')[1]
        host=o['sections'][0].split('/')[0]
        if origin!='Deck group':
            id=host
            kind='LOCKER' if check=='E:393' else 'STAIRWELL'
        url=host+'/p'+plan
    if origin=='Deck group' and id+'/'+n in trim:
        item=trim[id+'/'+n]
        ev=item['evidence']+' '+ev if check else item['evidence']
        if not check and status=='Circulation':notes='Route kept clear for passage.'
    if origin=='Named area' and ref=='T:30':
        ev+=' '+named[ref]['evidence']
    if origin=='Whole scene' and id=='engine':notes='Use the blue floor marker to visit beneath the plates.'
    if status in ('Structure','Hatch') and not id:notes='Structural feature. No separate walkable room is indicated.'
    rows.append([d,name,status,ev,notes.strip(),id,n,origin,kind,bool(check),plan,url,old,original])
u=next(o for o in deep if o['id']=='deepEngine')
rows.append(['T',u['name'],'New compartment',u['evidence'],u['source'],'deepEngine','','Whole scene','MACHINERY',False,'','deepEngine',False,'No separate record'])
assert len(rows)==2436 and sum(r[12]for r in rows)==286
priority=['Boat Deck fit-out','New compartment','Fitted interior','Berths refitted','Detailed fittings','Well deck access','Probable locker','Stair landing','Passage matched']
rows.sort(key=lambda x:(priority.index(x[2])if x[2]in priority else 10, x[2],x[0],x[1]))
template=(base/'template.html').read_text()
a=template.index('<h1>');b=template.index('<form>')
html=template[:a].replace('<title>', '<link rel="icon" href="data:,"><title>')+'''<h1>Room inventory</h1>
<p>Choose a room to step aboard. You can check its fittings here, see where the evidence is uncertain and export any part of the inventory.</p>
</div></header><main>
<div class="tour"><a data-hash="stairs2">Grand Staircase</a><a data-hash="boatdeck/p13">Officers’ mess</a><a data-hash="smoking">Smoking room</a><a data-hash="deckG1/12">Third class cabin</a><a data-hash="deepLift">Lift machinery</a><a data-hash="deep1">No. 1 hold</a><a data-hash="deepEngine">Below the engines</a></div>
<nav aria-label="Filter findings">
<button data-group="original"><b>286</b>Original findings</button><button data-group="Fitted interior"><b>132</b>Interiors fitted</button><button data-group="Boat Deck fit-out"><b>18</b>Boat Deck stops</button><button data-group="allReview"><b id="num"></b>Plan review</button><button data-group="all"><b>2,436</b>All records</button></nav>
<p class="review"><a id="review" href="review.html">Explore the nine plan findings and walk to each location →</a></p>
<details><summary>What was checked and what remains uncertain</summary>
<p>The register retains all 2,435 original records and adds the space below the engine-room floor. A plan label, a rendered room and a scene may describe the same place. The total includes shafts, hatches and other structures.</p>
<p>In Chrome, 1,780 deck groups had an interior or doorway view. The exterior stair and three open ladderways were checked at their adjoining landings. These checks cover the camera, floor and visibility. They cannot establish the exact contents on the voyage.</p>
<p>114 spaces lacked detectable fittings and 11 lacked a key fixture. All have been fitted. The total of 132 includes seven additional service rooms and bar lobbies formerly counted as circulation. Arrangements of stores, machinery, bunks and equipment can be inferred even where the walls are documented. The survey found furniture or equipment beyond stair and door hardware in 1,577 groups. The remaining 207 are circulation spaces with modelled trim, lighting or ladders. A lobby can have no lamp of its own. Gaps in the historical record remain, including the exact use of the locker beside the forward stair.</p>
<p>The 33 former material samples now identify the fittings or stock in the scene. Fifteen cross bunkers show coal from the stoking floor. The full interiors behind those piles are inaccessible. See the <a href="https://shiphistory.org/first-class-deck-plan-steamship-titanic/">White Star plan</a> and <a href="https://www.encyclopedia-titanica.org/passenger-accommodation.html">1911 account of the accommodation</a>. Olympic photographs are comparisons. On a large named set, “Visit scene” takes you to the entrance. Narrow cupboards open from the passage. Select a new visit to leave a sealed hold.</p>
</details>'''+template[b:]
html=html.replace('</style>','''.tour{display:flex;flex-wrap:wrap;gap:7px 18px;margin-top:22px}.tour b{color:#845d26}a{color:#14605b;text-underline-offset:3px;cursor:pointer}td a{display:inline-block;font-weight:650;margin-top:7px}td span{overflow-wrap:anywhere}td{overflow-wrap:anywhere}button:focus-visible,a:focus-visible{outline:2px solid #af672d}nav{margin-top:18px}.review{margin:0 0 18px;font-weight:600}</style>''')
html=html.replace("let group='allReview'","""const host=location.protocol==='file:'?'http://localhost:5404/':'/'
if(location.protocol==='file:')$('#review').href='Plan Review.html'
const visit=hash=>host+'?visit#'+hash
for(const a of document.querySelectorAll('[data-hash]'))a.href=visit(a.dataset.hash)
let group=location.hash==='#review'?'allReview':'original'""").replace("group==='allReview'?r[9]:","group==='original'?r[12]:group==='allReview'?r[9]:")
html=html.replace("    cell(r[4]||", """    if(r[11]){
      const a=document.createElement('a')
      a.href=visit(r[11])
      a.textContent=r[7]==='Named area'&&!r[11].includes('/')?'Visit scene →':'Visit →'
      a.setAttribute('aria-label','Visit '+r[1])
      tr.cells[1].append(a)
    }
    if(r[9]){
      const link=document.createElement('a')
      link.textContent='Plan '+r[0]+' '+r[10]+' ↗'
      link.href=$('#review').href+'#'+r[0]+r[10]
      tr.cells[2].append(link)
    }
    if(r[12]){const s=document.createElement('span');s.textContent='Originally · '+r[13];tr.cells[2].append(s)}
    cell(r[4]||""")
html=html.replace("r.slice(0,9).join(' ')","[...r.slice(0,9),r[10],r[0]+':'+r[10]].join(' ')").replace("'Flagged','Plan IDs'","'Plan differences','Plan IDs','Visit','Original review','Original finding'").replace('RECORDS_JSON',json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
html=html.replace('</style>',"""
.tour{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:12px}.tour a{font-size:14px;font-weight:600;line-height:1.2;text-decoration:none}
.tour img{width:100%;aspect-ratio:16/9;display:block;object-fit:cover;margin:0 0 9px;border-radius:3px}
.tour a:hover img{outline:2px solid #98743a;outline-offset:2px}
@media(max-width:900px){.tour{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media(max-width:580px){.tour{display:flex;flex-wrap:nowrap;overflow:auto;padding:4px}.tour a{min-width:42%}}
</style>""")
for slug,key in zip(['hall','mess','smoke','berth','lift','cargo','under'],['stairs2','boatdeck/p13','smoking','deckG1/12','deepLift','deep1','deepEngine']):
    pic=base64.b64encode((base/'views'/f'{slug}.jpg').read_bytes()).decode()
    tag=f'<a data-hash="{key}">'
    html=html.replace(tag,tag+f'<img alt="" src="data:image/jpeg;base64,{pic}">')
folder=web/'public/directory' ;folder.mkdir(exist_ok=True)
(folder/'index.html').write_text(html)
print('Records',len(rows),'original findings',sum(r[12]for r in rows),'plan differences',sum(r[9]for r in rows))
