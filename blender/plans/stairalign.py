"""One place for every straight stair on all the decks it touches. The 1911 plates were traced one by one and lie up to a foot and a half apart, so a stair drawn from one did not meet its opening on the next.
Looks for the shift (and at most a slightly narrower stair) that takes least from the rooms beside it on every deck. Writes plans/flights_fit.json, which decks.py reads."""
import json,os,sys,itertools
H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.dirname(H),H]; os.chdir(os.path.dirname(H)); os.environ['NOFIT']='1'
import decks as D
from stacks import stacks,box_
from shapely.geometry import box
F=D.flights(); two={f['id'] for f in F if f['zb'] and f.get('landing')}; two|={q['id'] for f in F if f['id'] in two for q in F if q is not f and str((q.get('landing') or {}).get('p') if isinstance(q.get('landing'),dict) else q.get('landing'))==str(f['landing'].get('p') if isinstance(f['landing'],dict) else f['landing'])}; F=[f for f in F if f['id'] not in two]; R={d:D.deck(d)[1] for d in 'ABCDEFGO'}; out={}; tot=[0,0]; DONE={d:[] for d in 'ABCDEFGO'}
for L in stacks(F):
    r0=[sum(v)/len(L) for v in zip(*(box_(f['run']) for f in L))]; along=0 if abs(L[0]['up'][0])>.5 else 1; decks=[]
    for f in L:
        for d in(f['lower'],f['upper'] if f['top_'] else None):
            if d in R and d not in decks: decks.append(d)
    def rooms(d):
        b=box(r0[0]-3,r0[2]-3,r0[1]+3,r0[3]+3); return [q for q in R[d].values() if q.g.intersects(b)]
    N={d:rooms(d) for d in decks}
    def cost(r):
        g=box(r[0],r[2],r[1],r[3]); c=0
        for d in decks:
            c+=4*sum(g.buffer(.2,join_style=2).intersection(q).area for q in DONE[d])   # clear of the stairs beside it
            O=[(q.g.intersection(g.buffer(.2,join_style=2)).area,q) for q in N[d]]; O=[o for o in O if o[0]>0]; host=max(O,key=lambda o:o[0]+(0 if o[1].K['solid'] else -.5*g.area),default=None)
            if host and host[0]>.6*g.area: c+=max(0,g.area-host[1].g.intersection(g).area); O=[o for o in O if o[1] is not host[1]]
            c+=sum(a*(.4 if q.K['solid'] else 1.6 if q.K['corr'] else 1) for a,q in O)
        return c
    best=None
    for dx,dy in itertools.product([i*.25 for i in range(-7,8)],repeat=2):
        for k in(1,.94,.88):
            r=[r0[0]+dx,r0[1]+dx,r0[2]+dy,r0[3]+dy]; i=0 if along==1 else 2; m=(r[i]+r[i+1])/2; h=(r[i+1]-r[i])/2*k
            if h*2<2.1 and k<1: continue
            r[i],r[i+1]=m-h,m+h; c=cost(r)+.35*(dx*dx+dy*dy)*len(decks)+(1-k)*30
            if best is None or c<best[0]: best=(c,r)
    a=sum(cost(list(box_(f['run']))) for f in L)/len(L); r=best[1]; tot[0]+=a; tot[1]+=cost(r)
    for d in decks: DONE[d].append(box(r[0],r[2],r[1],r[3]))
    for f in L:
        b=box_(f['run']); v=dict(x0=round(r[0],2),x1=round(r[1],2),y0=round(r[2],2),y1=round(r[3],2)); s=[(r[0]+r[1]-b[0]-b[1])/2,(r[2]+r[3]-b[2]-b[3])/2]; u=f['up']
        for e,w in(('foot',-1),('head',1)):   # the ends keep their distance from the first and the last step
            p=list(f[e]); q=along; p[1-q]+=s[1-q]; o=(b[2*q+1] if w*u[q]>0 else b[2*q]); n=(r[2*q+1] if w*u[q]>0 else r[2*q]); p[q]+=n-o; v[e]=[round(x,2) for x in p]
        if f.get('out'):
            c=box_(f['out']); v['out']=[round(c[i]+r[i]-b[i],2) for i in range(4)]
        if v.get('out') and f['top_'] and not f['zb'] and not f.get('landing'):   # where the opening above is shorter than the stair, the stair is made steeper from the foot until a head passes under its edge
            q=along; up=u[q]>0; a='xy'[q]+('0' if up else '1'); z='xy'[q]+('1' if up else '0'); edge=v['out'][2*q+(0 if up else 1)]; full=abs(v[z]-v[a]); H=f['zt']-f['zb']; l=full
            def head(l): lo=v[z]-(l if up else -l); return f['rise']-.5-f['zb']-max(0,(edge-lo) if up else (lo-edge))/l*H
            while head(l)<6.35 and l>H/1.33: l-=.1
            if l<full: n=round(v[z]-(l if up else -l),2); v['foot'][q]=round(v['foot'][q]+n-v[a],2); print('  steeper:',f['id'],'%.1f -> %.1f ft long, headroom %.1f'%(full,l,head(l))); v[a]=n
        out[f['id']]=v
json.dump(out,open('plans/flights_fit.json','w'),indent=0); print(len(out),'flights placed; ground taken from other rooms %.0f -> %.0f sq ft'%tuple(tot))
