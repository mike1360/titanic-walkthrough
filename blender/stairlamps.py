"""Lamps for stairs closed in by walls. They only had the light that falls from the deck above, and stood black underneath.
Each gets a bulkhead lamp near the foot (or over the opening, where the stair goes down) and one below the upper half of the flight.
stairlamps(J) works on a finished section (plans/build/<section>.json) before it is written. `python stairlamps.py [folder]` shows what it would do."""
import json,math,sys,glob,os
KINDS=set('STAIRWELL SQUASHSTAIR SPIRAL SPIRALFWD T-STAIRF T-STAIRFWD STAFFSTAIR ESCAPE'.split()); UP=6.3
def inside(p,x,y):
    c=False
    for i in range(len(p)):
        a,b=p[i],p[i-1]
        if (a[1]>y)!=(b[1]>y) and x<(b[0]-a[0])*(y-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
def tread(f,x,y):   # how high the steps are at this spot, or None beside the flight
    if f.get('vert') or f['kind'] in('spiral','ladder') or not inside(f['run'],x,y): return None
    d=f['dir']; T=[p[0]*d[0]+p[1]*d[1] for p in f['run']]; return f['rise']*min(1.,max(0.,(x*d[0]+y*d[1]-min(T))/(max(T)-min(T)+1e-6)))
def stairlamps(J,say=None):
    FL={f['id']:f for f in J['flights']}; n=0
    for i,r in enumerate(J['rooms']):
        if r['k'] not in KINDS or any(l[0][0]!='~' for l in r['lamps']) or any('lamp_w' in p[0] or 'lamp_fw' in p[0] for p in r['put']): continue
        ups=[FL[q] for q in r['ups'] if q in FL]; downs=[FL[q] for q in r['wells'] if q in FL]
        if not ups+downs: continue
        nm='lamp_fwall' if r['st'][:2]=='f_' else 'lamp_wg'; C=[]
        for ax,ay,bx,by,hs in r['e']:
            l=math.hypot(bx-ax,by-ay); t=((bx-ax)/max(l,1e-6),(by-ay)/max(l,1e-6)); m=(-t[1],t[0]); u=.7
            while u<l-.7:
                if all(u<a-.55 or u>b+.55 for a,b,*_ in hs):
                    x,y=ax+t[0]*u,ay+t[1]*u; X,Y=x+m[0]*.45,y+m[1]*.45; h=[q for q in(tread(f,X,Y) for f in ups) if q is not None]; deg=math.degrees(math.atan2(-m[0],m[1]))
                    if not h: C.append(('up',x,y,0.,deg))
                    else:
                        if max(h)+UP<r['H']-.55: C.append(('up',x,y,max(h),deg))
                        z=min(6.2,min(h)-1.9)
                        if z>=4.5: C.append(('low',x,y,z-UP,deg))
                u+=.5
        got=[]
        a=(ups or downs)[0]; s=a['foot'] if ups else a['head']; s=s if s else a['run'][0]
        A=sorted((math.hypot(x-s[0],y-s[1])+.6*z,k,x,y,z,g) for k,x,y,z,g in C if k=='up')
        if A: got.append(A[0][2:])
        B=sorted((-min([math.hypot(x-q[0],y-q[1]) for q in got] or [0.]),k,x,y,z,g) for k,x,y,z,g in C if k=='low')
        if B and (not got or -B[0][0]>3.5): got.append(B[0][2:])
        if not got: say and say('nowhere for a lamp',J['id'],i,r['name']); continue
        for x,y,z,g in got: r['put'].append([nm,round(x,3),round(y,3),round(z,2),round(g,1)%360,False])
        n+=len(got); say and say(J['id'],i,r['name'][:22],'H',r['H'],nm,[(round(x,1),round(y,1),round(z+UP,1)) for x,y,z,g in got])
    return n
if __name__=='__main__':
    H=os.path.dirname(os.path.abspath(__file__)); D=sys.argv[1] if len(sys.argv)>1 else H+'/plans/build'; print(sum(stairlamps(json.load(open(f)),print) for f in sorted(glob.glob(D+'/deck??.json')+glob.glob(D+'/orlop?.json'))),'lamps')
