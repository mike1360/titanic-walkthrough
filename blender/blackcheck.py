"""Shapes whose light never reached the exported file (every corner 0, opacity too): they would show up black. blackcheck.py [id ...] : lists them for raw/<id>/room_p.glb"""
import os,sys,tjoin
H=os.path.dirname(os.path.abspath(__file__))
def black(p):
    G,acc=tjoin.read(p); nm={}; L=[]
    for n in G['nodes']:
        if 'mesh' in n: nm.setdefault(n['mesh'],n['name'])
    for i,m in enumerate(G['meshes']):
        for k,q in enumerate(m['primitives']):
            if 'COLOR_0' in q['attributes']:
                a=acc(q['attributes']['COLOR_0'])
                if a[...,:3].max()==0: L.append((i,k,nm.get(i,'?'),len(a)))
    return L
def meshes(p):
    G,_=tjoin.read(p); return sorted({G['meshes'][i].get('name') for i,*_ in black(p)})
if __name__=='__main__':
    for i in sys.argv[1:] or sorted(os.listdir(H+'/raw')):
        p=f'{H}/raw/{i}/room_p.glb'
        if os.path.exists(p):
            L=black(p)
            if L: print(i,len(L),'black:',', '.join(f'{n} {c}' for _,_,n,c in L[:9]))
