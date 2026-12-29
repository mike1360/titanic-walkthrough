"""rooms of the plans that a builder still has to make, with the number of doors drawn between them and the finished passages: solids.py"""
import collections,json,os,sys
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.dirname(H)); os.chdir(os.path.dirname(H))
import decks as D
O=collections.OrderedDict()
for d in 'ABCDEFGO':
    dd,R,DO,PO,POR,CL,ED,TAKEN=D.deck(d)
    for r in R.values():
        if r.K['solid']: e=O.setdefault(r.k,{}).setdefault(d,[0,0,0]); e[0]+=1; e[1]+=int(r.g.area)
    for q in DO:
        a,b=R.get(q['a']),R.get(q['b'])
        for u,v in((a,b),(b,a)):
            if u is not None and v is not None and u.K['solid'] and not v.K['solid']: O[u.k][d][2]+=1
if __name__=='__main__': print('; '.join(f"{k} "+' '.join(f"{d}{v[0]}/{v[1]}/{v[2]}" for d,v in x.items()) for k,x in O.items() if any(v[2] or v[1]>150 for v in x.values()))); print(D.SPACE)
