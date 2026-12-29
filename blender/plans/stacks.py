"""stacks of straight flights: those over one another that rise the same way"""
import json,math,os
P=os.path.dirname(os.path.abspath(__file__))+'/'
def box_(p): return (min(q[0] for q in p),max(q[0] for q in p),min(q[1] for q in p),max(q[1] for q in p))
def iou(a,b): w=max(0,min(a[1],b[1])-max(a[0],b[0])); h=max(0,min(a[3],b[3])-max(a[2],b[2])); A=(a[1]-a[0])*(a[3]-a[2]); B=(b[1]-b[0])*(b[3]-b[2]); return w*h/(A+B-w*h)
def stacks(F):
    F=[dict(f,run=f.get('run') or [[f['x0'],f['y0']],[f['x1'],f['y0']],[f['x1'],f['y1']],[f['x0'],f['y1']]]) for f in F]; S=[f for f in F if not f.get('vert') and f['kind']!='spiral' and not f.get('on')]; G={f['id']:f['id'] for f in S}
    def root(i):
        while G[i]!=i: i=G[i]
        return i
    for a in S:
        for b in S:
            if a['upper']==b['lower'] and iou(box_(a['run']),box_(b['run']))>.45 and a['up'][0]*b['up'][0]+a['up'][1]*b['up'][1]>.9: G[root(a['id'])]=root(b['id'])
    O={}
    for f in S: O.setdefault(root(f['id']),[]).append(f)
    return sorted(O.values(),key=lambda L:-len(L))
if __name__=='__main__':
    F=json.load(open(P+'flights.json')); F=F if isinstance(F,list) else F['flights']
    for L in stacks(F):
        if len(L)>1: print(' ; '.join(f"{f['id'][3:]} {f['lower']}{f['upper']} "+'x %.1f..%.1f y %.1f..%.1f'%box_(f['run'])+(' OUT %.1f..%.1f %.1f..%.1f'%box_(f['out']) if f.get('out') and max(abs(p-q) for p,q in zip(box_(f['run']),box_(f['out'])))>.3 else '') for f in sorted(L,key=lambda f:f['upper'])))
    print(sum(len(L)==1 for L in stacks(F)),'single flights')
