"""How far a visitor's eyes open in the dark panelled staterooms, so that the cloth can be seen: factor on the exposure, for each such room, measured from pictures of the finished rooms (median brightness).
eyes(section) -> list of [x0,x1,y0,y1,z0,z1,factor] for room.json ("eye"); python3 eyes.py writes it into the packed sections that are there"""
import json,os,sys
H=os.path.dirname(os.path.abspath(__file__))+'/'
K={'C-77':2.3,'C-81':2.3,'C-86':2.3,'C-72':2.1,'B-59':1.9,'C-65':2.0,'C-55':1.9,'C-62':1.5,'C-67':1.5,'B-53':1.4,'B-57':1.4,'C-70':1.35,'B-70':1.35,'B-52':1.3,'B-60':1.3,'B-64':1.25,'C-75':1.25,'C-83':1.2}
def eyes(i):
    f=H+f'plans/build/{i}.json'
    if not i.startswith('deck') or not os.path.exists(f): return []
    J=json.load(open(f)); return [[round(q['bb'][0],2),round(q['bb'][2],2),round(q['bb'][1],2),round(q['bb'][3],2),0,9,K[f"{J['deck'] if isinstance(J['deck'],str) else i[4]}-{r['n']}"]] for r in J['rooms'] if f"{i[4]}-{r['n']}" in K and r.get('per') for q in r['fl']]
if __name__=='__main__':
    for pub in sys.argv[1:] or ['../web_next/public']:
        for i in sorted(os.listdir(pub)):
            p=f'{pub}/{i}/room.json'; E=eyes(i)
            if E and os.path.exists(p): J=json.load(open(p)); J['eye']=E; json.dump(J,open(p+'.tmp','w'),separators=(',',':')); os.replace(p+'.tmp',p); print(i,len(E),'boxes')
