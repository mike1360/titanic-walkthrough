"""Can every room on the plans be reached on foot? Joins doors, passages between sections, great rooms and the small stairs, and lists what is cut off.
usage: python plans/reach.py   (after decks.py has made plans/build)"""
import json,glob,os,collections
H=os.path.dirname(os.path.abspath(__file__))+'/'; P={}
def f(a):
    P.setdefault(a,a)
    while P[a]!=a: P[a]=P[P[a]]; a=P[a]
    return a
def join(a,b): P[f(a)]=f(b)
R={}; fl=collections.defaultdict(list); cutp=collections.defaultdict(list); deckp=[]
for fn in sorted(glob.glob(H+'build/deck*.json')):
    if fn.endswith('decks.json'): continue
    J=json.load(open(fn)); s=J['id']
    for i,r in enumerate(J['rooms']): R[(s,i)]=r; f((s,i))
    for q in J['doors']:
        if q['a']>=0 and q['b']>=0: join((s,q['a']),(s,q['b']))
        elif (q.get('to') or '').startswith('deck'): deckp.append((J['deck'],s,max(q['a'],q['b']),q['to'],*q['pa']))
    for p in J['portals']:
        if p['k']=='well': fl[p['id']].append((s,p['a'])); continue
        x,y=p['c'][0],p['c'][1]
        if p['to'].startswith('deck') and p['to']!=s: cutp[(J['deck'],round(x/3),round(y/3))].append((s,p['a'],p['to'],x,y)); deckp.append((J['deck'],s,p['a'],p['to'],x,y))
        else: join((s,p['a']),('space',p['to']))
for a in deckp:      # the same opening is listed from both sides
    for b in deckp:
        if a[0]==b[0] and a[1]!=b[1] and a[3]==b[1] and abs(a[4]-b[4])+abs(a[5]-b[5])<3.2: join((a[1],a[2]),(b[1],b[2]))
F=json.load(open(H+'flights.json')); F=F if isinstance(F,list) else F['flights']
for q in F:
    L=fl.get(q['id'],[]); ends=(q['lower'],q['upper'])
    if 'BOAT' in ends or len(L)<2: L=L+[('space','prom')] if q['kind']!='x' else L
    for a in L[1:]: join(L[0],a)
join(('space','prom'),('space','boatdeck'))
G=collections.defaultdict(list)
for k in P: G[f(k)].append(k)
C=sorted(G.values(),key=lambda c:-sum(k in R for k in c)); print(len(R),'rooms on the plans,',sum(k in R for k in C[0]),'in the largest walkable group; its great rooms:',sorted(k[1] for k in C[0] if k[0]=='space'))
for c in C[1:]:
    n=[k for k in c if k in R]; g=[k[1] for k in c if k[0]=='space']
    if not n and not g: continue
    print(len(n),'rooms',('+ '+','.join(g)) if g else '',[(k[0][4:],R[k]['k'],R[k]['n'],round(sum(p[0] for p in R[k]['p'])/len(R[k]['p'])),round(sum(p[1] for p in R[k]['p'])/len(R[k]['p']))) for k in n][:9])
