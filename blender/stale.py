"""stale.py: which lit sections no longer match their plan (plans/build against the copy kept at the last lighting)"""
import json,glob,os
def flat(v):
    if isinstance(v,float): return round(v,1)
    if isinstance(v,list): return [flat(x) for x in v]
    if isinstance(v,dict): return {k:flat(x) for k,x in v.items()}
    return v
for f in sorted(glob.glob('plans/build/deck??.json')):
    s=os.path.basename(f)[:-5]; o=f'raw/{s}/plan.json'
    if not os.path.exists(o): print(s,'no copy'); continue
    A,B=json.load(open(o)),json.load(open(f)); a={r['id']:r for r in A['rooms']}; b={r['id']:r for r in B['rooms']}
    d=[b[i]['k'] for i in b if i not in a or flat(a[i])!=flat(b[i])]+['gone '+a[i]['k'] for i in a if i not in b]
    print(s,'ok' if not d else f'{len(d)} rooms differ: '+' '.join(d[:12]))
