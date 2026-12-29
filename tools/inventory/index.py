"""Assemble the two static ship scans into an offline exception register."""
import csv
import json
from pathlib import Path
import sys

directory = Path(__file__).resolve().parent
root = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else directory
target = Path(sys.argv[2]) if len(sys.argv)>2 else root / 'Room Inventory.html'

def read(key):
    with (root / (key+'.csv')).open(encoding='utf-8') as f:
        return list(csv.DictReader(f))

rows=[]
queue={(r['space'],r['room_id']) for r in read('deck-audit/review')}
for key,origin in [('deck-audit/ordinary-decks','Deck group'),('named-audit/named-areas','Named area'),
                   ('named-audit/unassigned','Unassigned plan'),('named-audit/named-audit','Whole scene')]:
    for r in read(key):
        s=r['status']
        status={'exterior_only':'Exterior only','omitted':'Excluded interior','review_equipment':'Equipment review',
                'review_route':'Route review','review_locker':'Locker review','review_bunker':'Bunker review',
                'plan_conflict':'Plan conflict','tank_enclosure':'Tank enclosure','content_evidence':'Contents sampled',
                'model_evidence':'Model detected','material_evidence':'Materials only','also_in_section':'Shared with deck',
                'deliberately_sparse':'Intentionally sparse'}.get(s,s.replace('_',' ').capitalize())
        issue=(s.startswith('review_') or s in ['plan_conflict','exterior_only','omitted','tank_enclosure','deliberately_sparse'])
        if origin=='Deck group':
            issue=(r['space'],r['room_id']) in queue
            if status=='Contents detected' or status=='Circulation':
                if r['connected_to_portal']=='False': status='No mapped route'
                elif r['fallbacks']: status='Simplified assets'
                elif r['check_first_class_layout']=='True': status='Check layout'
                elif issue: status='Check plan shape'
        rows.append([r['deck'],r['name'],status,r['evidence'],r['notes'],r['space'],r['room_id'],origin,r.get('kind',''),issue,r.get('plan_ids','')])
assert len(rows)==2435 and len(queue)==241
assert sum(x[2]=='Exterior only' for x in rows)==5
assert sum(x[2]=='No contents detected' for x in rows)==114
assert sum(x[2]=='Missing fixture' for x in rows)==11
priority=['Exterior only','Missing fixture','No contents detected','No mapped route','Excluded interior','Plan conflict','Tank enclosure']
rows.sort(key=lambda x:(priority.index(x[2]) if x[2] in priority else (8 if x[9] else 9),x[2],x[0],x[1]))
out=(directory/'template.html').read_text().replace('RECORDS_JSON',json.dumps(rows,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
target.write_text(out)
print('Records',len(rows),'review',sum(x[9] for x in rows))
