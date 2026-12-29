"""Builds one section of an ordinary deck from plans/build/<section>.json (written by decks.py): walls, floors, ceilings, doors, lamps, sidelights and furniture out of the library, then lights it.
blender -b --factory-startup -P deckkit.py -- <section> view|bake <quality> [rooms to look at: cabin numbers or room positions in the list]"""
import sys,os,re,json,math,time,importlib,traceback
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); os.chdir(HERE)
from furn import *
import geo,furn,kit
A_=sys.argv[sys.argv.index('--')+1:]; SEC,MODE,Q=A_[0],A_[1],float(A_[2]); ONLY=A_[3].split(',') if len(A_)>3 else []; T0=time.time(); say=lambda *a:print(*a,round(time.time()-T0),flush=True)
for m in('furn_first','styles_first','furn_steer','furn_service','furn_stores','furn_barber','furn_aft','furn_period1','styles_period1','furn_period2','styles_period2','stairs_lib'):
    if os.path.exists(f'{HERE}/{m}.py'):
        try: importlib.import_module(m)
        except Exception: print('MODULE',m); traceback.print_exc()
REP=furn.__dict__.get('REP',{}); J=json.load(open(f'plans/build/{SEC}.json')); SZ=json.load(open('plans/sz.json')); NR=len(J['rooms']); Z=J['z']; DK=J['deck']
FREE={'fl','cl'}
def darkcover():
    """third class rooms with the dark cover of Byron's photograph (bunk_tb): on F and G Deck every room of four berths and the rooms of two beside it; on E Deck the group round the room drawn after that photograph. All others keep the red and cream one"""
    T=[(i,int(r['k'][1:]),[sum(p[q] for p in r['p'])/len(r['p']) for q in(0,1)]) for i,r in enumerate(J['rooms']) if re.fullmatch(r'T\d+',r['k'])]
    if SEC=='deckE2': return {i for i,_,_ in T}
    if DK not in('F','G'): return set()
    F=[c for _,n,c in T if n==4]; O=[c for _,n,c in T if n>4]; d=lambda c,L:min([math.dist(c,q) for q in L] or [99.])
    return {i for i,n,c in T if n==4 or n==2 and d(c,F)<=d(c,O)}
DARKC=darkcover()
# ================ what the deck builder adds itself
mat('dk_white',(.70,.69,.66),.36,web=dict(k='enamel',cut=2.)); mat('dk_steel',(.66,.66,.62),.45,web=dict(k='paint',cut=2.)); mat('dk_wood',tex='c_walnut.jpg',rough=.34,bakecol=(.10,.045,.022),web=dict(k='varnish',cut=2.)); mat('dk_brass',(.62,.42,.17),.32,1.,web=dict(k='metal',cut=2.4)); mat('dk_sill',tex='c_walnut.jpg',rough=.5,bakecol=(.14,.08,.04),web=dict(k='wood',cut=2.))
mat('dk_std',(.70,.69,.65),.5,lm=True); mat('dk_stdf',(.22,.10,.07),.6,lm=True); mat('dk_box',(.42,.36,.30),.6); mat('dk_cap',(.62,.61,.58),.8,web=dict(noexport=1)); mat('dk_plate',tex='dk_plates.png',rough=.25,bakecol=(.8,.79,.74),web=dict(k='glaze'))
if 'pane' not in M: mat('pane',(.30,.36,.36),.03,0,web=dict(clear=1,**{'pass':1}),two=True,bakecol=(.9,.9,.9))
def standin(n):
    w,d,h=(SZ.get(n) or (2.,1.5,3.))[:3]
    if n.startswith('door'): LIB[n]=dict(fn=lambda:box('dk_white',0,2.4,-.06,.06,.05,6.5),w=2.4,d=.2,h=6.5,body=[],light=[],src='',far=None)
    elif n.startswith('lamp'): mat('dk_bulb',(1,.84,.62),.4,emit=9.,two=True); LIB[n]=dict(fn=lambda:lathe('dk_bulb',[(0,-.42),(.2,-.36),(.27,-.2),(.24,-.05),(0,0)],(0,0,0),12),w=.6,d=.6,h=0,body=[],light=[(0,0,-.6,330.,(1,.84,.64),.2)],src='',far=None)
    else: LIB[n]=dict(fn=lambda:box('dk_box',-w/2,w/2,0,d,0,h),w=w,d=d,h=h,body=[(-w/2,w/2,0,d,0,h)],light=[],src='',far=None)
    MISSING.setdefault(n,0)
MISSING={}
PSET=set(json.load(open('plans/period_sets.json')))
from kit import lamp as _lamp
def scaled(b,k,ky,m):
    """a copy of a piece k times as wide and ky times as deep, called m"""
    if m not in LIB:
        o=LIB[b]
        def sc(fn):
            def g():
                c={q:len(a['v']) for q,a in ACC.items()}; fn()
                for q,a in ACC.items():
                    if q[0]==GRP[0]: a['v'][c.get(q,0):]=[np.asarray(v,float)*[k,ky,1] for v in a['v'][c.get(q,0):]]
            return g
        LIB[m]=dict(o,fn=sc(o['fn']),far=sc(o['far']) if o['far'] else None,w=o['w']*k,body=[(x0*k,x1*k,y0*ky,y1*ky,*q) for x0,x1,y0,y1,*q in o['body']],light=[(x*k,y*ky,*q) for x,y,*q in o['light']])
    return m
def have(n):
    if '@' in n: b,p=n.split('@'); l,_,q=p.partition('x'); return scaled(have(b),int(l)/100,int(q or 100)/100,f'{b}_L{p}')
    b,_,x=n.rpartition('_')
    if n not in LIB and x in PSET: MISSING['~'+n]=MISSING.get('~'+n,0)+1; n=b+'_mah'
    if n not in LIB: standin(n)
    if n in MISSING: MISSING[n]+=1
    return n
def plain(F,L,H,holes): wallr('dk_std',F,0,L,0,H,[h[:4] for h in holes]); [slab('dk_white',F,a,b,0,.5,0,.05) for a,b in gaps(L,holes)]
def gaps(L,holes,v=.2):
    x=0.; o=[]
    for a,b,c,e,k in sorted(holes):
        if c<v:
            if a-x>.05: o.append((x,a))
            x=max(x,b)
    return o+[(x,L)] if L-x>.05 else o
NOST={}
def styleof(n):
    if n in STYLE: return STYLE[n]
    if n[:2]=='p_' and 'f_plain' in STYLE: NOST[n]=1; return STYLE['f_plain']
    if n not in NOST: NOST[n]=1
    return dict(wall=plain,floor='dk_stdf',ceil='dk_std')
FR={}   # chart frames: (room, part ...) -> how to flatten it
def tri(m,P,z,up,key):
    """floor or ceiling triangles as one piece"""
    r=REP.get(m,4.); V=[(x,y,z) for t in P for x,y in t]; F=[(i,i+1,i+2) if up else (i+2,i+1,i) for i in range(0,len(V),3)]; ROOM[0]=key; KEEP.add(CID[0]); add(m,V,F,[[(V[i][0]/r,V[i][1]/r) for i in f] for f in F],'main')
def q4(m,p,uv,want):
    """one quad that looks towards want"""
    a=np.array(p,float); n=np.cross(a[1]-a[0],a[2]-a[0]); KEEP.add(CID[0])
    if np.dot(n,want)<0: p=p[::-1]; uv=uv[::-1]
    quad(m,p,uv)
def spans(room,y):
    """where the line across the ship at y crosses a room"""
    o=[]
    for f in room['fl']:
        if not f['bb'][1]<y<f['bb'][3]: continue
        for t in f['t']:
            x=[]
            for i in range(3):
                (a,b),(c,d)=t[i],t[(i+1)%3]
                if (b-y)*(d-y)<0: x.append(a+(c-a)*(y-b)/(d-b))
                elif b==y: x.append(a)
            if len(x)>1: o.append((min(x),max(x)))
    o.sort(); r=[]
    for a,b in o:
        if r and a<r[-1][1]+.02: r[-1][1]=max(b,r[-1][1])
        else: r.append([a,b])
    return [q for q in r if q[1]-q[0]>.5]
CUTS={}
for p in J['portals']:
    if p['k']=='cut': CUTS.setdefault(p['a'],[]).append((p['c'][1],p['c'][0]-p['w']/2,p['c'][0]+p['w']/2,p['n'][1]))
def cap(P,Qp,h,n):
    """a pale board just outside an opening, so that light meets something while the section is lit; never exported"""
    ROOM[0]=(-1,); a=[(P[0]-n[0]*.5,P[1]-n[1]*.5),(Qp[0]-n[0]*.5,Qp[1]-n[1]*.5)]; q4('dk_cap',[(*a[0],0),(*a[1],0),(*a[1],h),(*a[0],h)],[(0,0)]*4,(n[0],n[1],0))
EYES=[]; VIEWS={}
def clear_of(bb,r):
    """the stretches of a ceiling on either side of the stair openings in it: pipes and trunks do not cross an opening"""
    x0,y0,x1,y1=bb; al=y1-y0>=x1-x0; O=[(min(p[0] for p in q['out']),min(p[1] for p in q['out']),max(p[0] for p in q['out']),max(p[1] for p in q['out'])) for q in J['flights'] if q.get('up') and q.get('out')]
    L=sorted((max(a if not al else b,x0 if not al else y0),min(c if not al else d,x1 if not al else y1)) for a,b,c,d in O if a<x1-.1 and c>x0+.1 and b<y1-.1 and d>y0+.1)
    if not L: return [bb]
    e=x0 if not al else y0; out=[]
    for a,b in L+[(x1 if not al else y1,)*2]:
        if a-.2-e>3.: out.append((e,y0,a-.2,y1) if not al else (x0,e,x1,a-.2))
        e=max(e,b+.2)
    return out
def room(ri,r):
    S=styleof(r['st']); H=r['H']; k=0
    for pi,f in enumerate(r['fl']):
        FR[(ri,'f',pi)]=FR[(ri,'c',pi)]=('flat',f['bb']); tri(r.get('floor') or S['floor'],f['t'],0.,1,(ri,'f',pi)); None if 'cl' in r else tri(S['ceil'],f['t'],H,0,(ri,'c',pi))
        if S.get('ceiling') and abs(sum(abs((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]))/2 for a,b,c in f['t'])-(f['bb'][2]-f['bb'][0])*(f['bb'][3]-f['bb'][1]))<.5: ROOM[0]=(ri,'x'); [S['ceiling'](x0,x1,y0,y1,H) for x0,y0,x1,y1 in clear_of(f['bb'],r)]
    for pi,f in enumerate(r.get('cl',())): FR[(ri,'c',pi)]=('flat',f['bb']); tri(S['ceil'],f['t'],H,0,(ri,'c',pi))
    if S.get('beams'):   # bare deck beams on every frame, three feet apart
        b=S['beams']; ROOM[0]=(ri,'x'); rc=dict(fl=r.get('cl',r['fl'])); y0=min([f['bb'][1] for f in rc['fl']] or [0]); y1=max([f['bb'][3] for f in rc['fl']] or [0]); m=b['mat']; d=b['depth']
        for n in range(math.ceil((y0+.1)/3),math.floor((y1-.1)/3)+1):
            for a,c in spans(rc,n*3.+.013):
                y=n*3.; KEEP.update((CID[0],CID[0]+1,CID[0]+2,CID[0]+3,CID[0]+4)); quad(m,[(a,y,H-d),(c,y,H-d),(c,y,H),(a,y,H)],[(0,0),((c-a)/4,0),((c-a)/4,d/2),(0,d/2)]); quad(m,[(c,y+.05,H-d),(a,y+.05,H-d),(a,y+.05,H),(c,y+.05,H)],[(0,0),((c-a)/4,0),((c-a)/4,d/2),(0,d/2)]); quad(m,[(a,y+.05,H-d),(c,y+.05,H-d),(c,y-.24,H-d),(a,y-.24,H-d)],[(0,0),((c-a)/4,0),((c-a)/4,.15),(0,.15)]); quad(m,[(a,y-.24,H-d+.05),(c,y-.24,H-d+.05),(c,y,H-d+.05),(a,y,H-d+.05)],[(0,0),((c-a)/4,0),((c-a)/4,.12),(0,.12)]); quad(m,[(a,y-.24,H-d),(c,y-.24,H-d),(c,y-.24,H-d+.05),(a,y-.24,H-d+.05)],[(0,0),((c-a)/4,0),((c-a)/4,.02),(0,.02)])
    mitre={}; ST={(round(e[0],2),round(e[1],2)):e for e in r['e']}
    for e in r['e']:
        q=ST.get((round(e[2],2),round(e[3],2)))
        if q:
            a1,a2=math.atan2(e[3]-e[1],e[2]-e[0]),math.atan2(q[3]-q[1],q[2]-q[0]); w=(a2-a1+math.pi)%(2*math.pi)-math.pi
            if -2.4<w<-.25: mitre[(round(e[2],2),round(e[3],2))]=math.tan(-w/2)
    for ei,(ax,ay,bx,by,hs) in enumerate(r['e']):
        l=math.hypot(bx-ax,by-ay); t=((bx-ax)/l,(by-ay)/l); n=(-t[1],t[0]); skip=False; holes=[(l-b,l-a,c,e,k_) for a,b,c,e,k_ in hs]
        for y,x0,x1,s in CUTS.get(ri,[]):
            if abs(ay-y)<.03 and abs(by-y)<.03 and n[1]*s>0:
                lo,hi=max(min(ax,bx),x0),min(max(ax,bx),x1)
                if hi-lo>l-.12: skip=True
                elif hi-lo>.5: u=sorted(((ax-t[0]*0-lo)/-t[0] if t[0]<0 else (lo-ax)/t[0],(ax-hi)/-t[0] if t[0]<0 else (hi-ax)/t[0])); holes.append((l-u[1],l-u[0],0.,H,'arch'))
        m0,m1=mitre.get((round(bx,2),round(by,2)),0.),mitre.get((round(ax,2),round(ay,2)),0.)   # at an outside corner raised work runs on by its own depth, so the two walls close in a mitre
        def F(u,v,d,bx=bx,by=by,t=t,n=n,l=l,m0=m0,m1=m1): w=u-d*m0*max(0.,1-u/.4)+d*m1*max(0.,1-(l-u)/.4); return (bx-t[0]*w+n[0]*d,by-t[1]*w+n[1]*d,v)
        if skip: cap((ax,ay),(bx,by),H,n); continue
        FR[(ri,ei)]=('wall',(bx,by),(-t[0],-t[1]),n,l,H); ROOM[0]=(ri,ei); holes.sort()
        if r.get('per'): wallr(S.get('jamb') or 'dk_white',F,0,l,0,H,[h[:4] for h in holes],-.045)   # a backing: no light shines through the joints between boards, silk and door frames
        try: S['wall'](F,l,H,holes)
        except Exception as x: print('WALL',SEC,ri,r['k'],r['st'],round(l,2),[tuple(round(v,2) if not isinstance(v,str) else v for v in h) for h in holes],type(x).__name__,x); ROOM[0]=(ri,ei); plain(F,l,H,holes)
    for ei,s,w,z0,h in r['ports']: port(ri,r,int(ei),s,w,z0,h)
    ROOM[0]=(ri,'x')
    own=lambda n:n[:-1]+r['per'] if r.get('per') and n[-2:]=='_f' and n[:-1]+r['per'] in LIB else n   # a decorated stateroom's own lamp, settee, mantel
    r['lamps']=[l for i,l in enumerate(r['lamps']) if not any(m[0]==l[0] and abs(m[1]-l[1])<.3 and abs(m[2]-l[2])<.3 for m in r['lamps'][:i])]   # the plan names some lamps twice
    for nm,x,y,a in r['lamps']:
        if nm[0]=='=': put(have(nm[1:]),x,y,H,a); continue   # the plain lamp of the entrance passage (passlamps.py), in the decorated rooms too
        if nm[0]!='~': put(have(own(nm)),x,y,H,a); continue
        for lx,ly,lz,e,col,rr in LIB[have(own(nm[1:]))]['light'][:1]: _lamp(x,y,H+3.2,e*1.6,col,rr)   # a stair is lit by the lamp of the deck above
    if not r['lamps']:   # a closet or stair without a lamp is only seen with its door open: light falls in from the passage
        for ax,ay,bx,by,hs in r['e']:
            l=math.hypot(bx-ax,by-ay); t=((bx-ax)/l,(by-ay)/l); n=(-t[1],t[0])
            for a,b,c,e,k_ in hs:
                if c<1.2 and e>4.5: m=(ax+t[0]*(a+b)/2,ay+t[1]*(a+b)/2); w,h=b-a,min(e,6.4)-.4; lamp(m[0]+n[0]*.16,m[1]+n[1]*.16,h/2+.3,9.*w*h,(1.,.86,.68),w*.9,'AREA',h=h,to=(m[0]+n[0]*3.,m[1]+n[1]*3.,h/2-.1))
    VARY={'shelf_store','shelf_linen','crates','trunk'}
    SACK=next((v for w,v in(('BAKER BAKEHOUSE BAKERY FLOUR GROCERY','sacks'),('POTATOES POTATOSTORE POTATOWASH VEGETABLE VEGPREP FRUITVEG','sacks_b'),('MAILROOM POSTOFFICE MAILCLERKS','sacks_mail')) if r['k'] in w.split()),'sacks_plain')   # flour, potatoes, mail; elsewhere plain canvas
    def var(n,x,y):   # shelves, crates, trunks: more than one arrangement of the same piece
        if n=='sacks': return SACK if SACK in LIB else n
        if n=='crates' and r['k'] in('CARGO','COLDCARGO','BAGGAGE','F-BAGGAGE','SPECIE','STORE','EMPTIES','DKSTORE','ENGSTORE'): return ('crates_plain','crates_plain_b')[int(abs(x*7.13+y*3.71))%2]
        L=[n]+[n+q for q in('_b','_c') if n+q in LIB and n in VARY]; return L[int(abs(x*7.13+y*3.71))%len(L)]
    for nm,x,y,z,a,mi in r['put']: put(var(have(own(nm.replace('bunk_t','bunk_tb') if ri in DARKC and nm.partition('@')[0]=='bunk_t' else nm)),x,y),x,y,z,a,mi)
    # places to stand and look
    P=[]
    for f in r['fl'] or r.get('cl',[]):
        for t in f['t']: ar=abs((t[1][0]-t[0][0])*(t[2][1]-t[0][1])-(t[1][1]-t[0][1])*(t[2][0]-t[0][0]))/2; P.append((ar,sum(q[0] for q in t)/3,sum(q[1] for q in t)/3))
    P.sort(reverse=True); got=[]
    for ar,x,y in P:
        if len(got)<(5 if not r['corr'] else 24) and all(math.hypot(x-a,y-b)>(3. if not r['corr'] else 7.) for a,b in got): got.append((x,y))
    if not got:   # nothing but a stairwell: no floor or ceiling of its own, so stand at its roomiest point
        p=r['p']; n=len(p); xs=[q[0] for q in p]; ys=[q[1] for q in p]; best=(-1.,sum(xs)/n,sum(ys)/n)
        for i in range(1,16):
            for j in range(1,16):
                x=min(xs)+(max(xs)-min(xs))*i/16; y=min(ys)+(max(ys)-min(ys))*j/16; inn=False; d=1e9
                for k in range(n):
                    (ax,ay),(bx,by)=p[k][:2],p[(k+1)%n][:2]; L=(bx-ax)**2+(by-ay)**2 or 1e-9; t=max(0.,min(1.,((x-ax)*(bx-ax)+(y-ay)*(by-ay))/L)); d=min(d,math.hypot(x-ax-t*(bx-ax),y-ay-t*(by-ay)))
                    if (ay>y)!=(by>y) and x<(bx-ax)*(y-ay)/(by-ay)+ax: inn=not inn
                if inn and d>best[0]: best=(d,x,y)
        got=[best[1:]]
    EYES.extend((x,y,z) for x,y in got for z in(.7,3.2,5.3,H-1.)); r['eye']=got[0]
def port(ri,r,ei,s,w,z0,h):
    """a light in the ship's side: the tunnel through the plating, the glass, and the daylight"""
    ax,ay,bx,by=r['e'][ei][:4]; l=math.hypot(bx-ax,by-ay); t=((bx-ax)/l,(by-ay)/l); n=(-t[1],t[0]); c=(ax+t[0]*s,ay+t[1]*s,z0+h/2); D=.62; ROOM[0]=(ri,'x'); win=any(q[4]=='window' and abs((q[0]+q[1])/2-s)<.05 for q in r['e'][ei][4])
    at=lambda u,v,d:(c[0]+t[0]*u+n[0]*d,c[1]+t[1]*u+n[1]*d,c[2]+v); a,b=w/2,h/2
    if win: R_=[(-a,-b),(a,-b),(a,b),(-a,b)]
    else:   # round, or oblong with round ends
        k=max(0.,b-a); R_=[(a*math.cos(q),a*math.sin(q)+(k if 0<=q<=math.pi+1e-6 else -k)) for q in np.linspace(0,2*np.pi,25)[:-1]]
    cu=curtain(r,win)
    if cu: put(cu,ax+t[0]*s+n[0]*.01,ay+t[1]*s+n[1]*.01,z0,math.degrees(math.atan2(-n[0],n[1])))
    N=len(R_)
    for i in range(N):
        p,q=R_[i],R_[(i+1)%N]; m=((p[0]+q[0])/2,(p[1]+q[1])/2); q4('dk_steel',[at(*p,0),at(*q,0),at(*q,-D),at(*p,-D)],[(0,0),(.1,0),(.1,.3),(0,.3)],(-t[0]*m[0],-t[1]*m[0],-m[1]) )
    KEEP.add(CID[0]); add('pane',[at(*p,-D+.12) for p in R_],[tuple(range(N))],[[(0,0)]*N])
    if r['k']=='PRIVPROM' and n[0]*c[0]>0: return   # the promenade side of a cabin window: no daylight comes from inside the cabin
    g=(c[0]-n[0]*(D+.35),c[1]-n[1]*(D+.35),c[2]+.25); lamp(*g,62.*w*h/1.44*(1. if not win else .8),(.86,.93,1.),w*1.25,'AREA',h=h*1.25,to=(c[0]+n[0]*3.,c[1]+n[1]*3.,c[2]-1.1))
def curtain(r,win):
    """what hangs at a cabin's window: the pattern is in research/MATERIALS-FIRST.md and MATERIALS-OTHER.md"""
    st=r['st']; d=SEC[4:5]
    if st.startswith(('f_plain','f_dado','f_oak','p_')): n={'A':'curt_wina','B':'curt_win','C':'curt_port'}.get(d,'curt_portr'); n=f"curt_{r['per']}" if r.get('per') and f"curt_{r['per']}" in LIB else n
    elif st in('s_cabin','s_cabcar'): n='curt_s'
    else: return None
    return n if n in LIB else None
LEAF={}
def leaf(n,w):
    """a door leaf made to the width of its opening"""
    have(n); k=max(.6,round(w/2.4*20)/20); m=n if abs(k-1)<.02 else f'{n}_{int(k*100)}'
    if m not in LIB:
        o=LIB[n]
        def sc(fn,k=k):
            def g():
                b={q:len(a['v']) for q,a in ACC.items()}; fn()
                for q,a in ACC.items():
                    if q[0]==GRP[0]: a['v'][b.get(q,0):]=[np.asarray(v,float)*[k,1,1] for v in a['v'][b.get(q,0):]]
            return g
        LIB[m]=dict(o,fn=sc(o['fn']),far=sc(o['far']) if o['far'] else None,w=o['w']*k)
    return m
DR=[]; STAND=[]
def hang(name,h,e,m,w,z=.0):
    """hang a leaf: hinge at h, running along e when shut, opening towards m"""
    n=leaf(name,w); put(n,h[0],h[1],z,math.degrees(math.atan2(e[1],e[0])),lit=False); DOORS.append(dict(s=n,i=len(INST[n])-1,t=1 if -e[1]*m[0]+e[0]*m[1]>0 else -1,w=round(w,2))); return len(DOORS)-1
OTHER={}
def across(q,k):
    """the room on side a or b of a doorway, also when it lies in the next section"""
    if q[k]>=0: return J['rooms'][q[k]]
    t=q.get('to'); f=f'plans/build/{t}.json'
    if not t or not os.path.exists(f): return None
    P=OTHER.setdefault(t,None) or OTHER.update({t:json.load(open(f))}) or OTHER[t]; c=(np.array(q['pa'])+q['pb'])/2; best=min(((float(np.hypot(*((np.array(d['pa'])+d['pb'])/2-c))),i) for i,d in enumerate(P['doors']) if (d['a']<0)!=(d['b']<0)),default=(9,0))
    if best[0]>.8 or P['z']!=J['z']: return None
    d=P['doors'][best[1]]; return P['rooms'][max(d['a'],d['b'])]
def door(di,q):
    g=NR+di; pa,pb=np.array(q['pa']),np.array(q['pb']); t=np.array(q['t']); na=np.array((-t[1],t[0])); gap=float((pa-pb)@na); w,h=q['w'],q['h']; ROOM[0]=(g,'x'); c=pa-na*gap/2; o=pa-t*w/2; F=lambda u,v,d:(o[0]+t[0]*u-na[0]*d,o[1]+t[1]*u-na[1]*d,v)
    sm=across(q,'b' if q['into']=='a' else 'a') or J['rooms'][q['a'] if q['a']>=0 else q['b']]; f=(sm['st'] or 'c')[0];   # the leaf closes flush with the side it opens to: the lining belongs to the room on its other side
    S=styleof(sm['st']); m=S.get('jamb') or ('dk_white' if f in 'fst' else 'dk_steel')
    if gap>.02 and q['own']:
        q4(m,[F(0,0,0),F(0,0,gap),F(0,h,gap),F(0,h,0)],[(0,0),(gap/4,0),(gap/4,h/2),(0,h/2)],(t[0],t[1],0)); q4(m,[F(w,0,0),F(w,0,gap),F(w,h,gap),F(w,h,0)],[(0,0),(gap/4,0),(gap/4,h/2),(0,h/2)],(-t[0],-t[1],0)); q4(m,[F(0,h,0),F(w,h,0),F(w,h,gap),F(0,h,gap)],[(0,0),(w/4,0),(w/4,gap/2),(0,gap/2)],(0,0,-1)); q4('dk_sill',[F(0,.012,-.03),F(w,.012,-.03),F(w,.012,gap+.03),F(0,.012,gap+.03)],[(0,0),(w/4,0),(w/4,gap/2),(0,gap/2)],(0,0,1))
    sw=[]; A,B=[(across(q,k) or {}).get('per') for k in('a','b')]
    def face(e):   # a decorated stateroom has its own door: its wood on its side, white on the passage side
        if not(A or B): return q['leaf']
        p,m=(A,B) if -e[1]*na[0]+e[0]*na[1]>0 else (B,A); n=f'door_{p}_{m}' if p and m else f'door_{p}' if p else f'door_{m}_b'
        k=n[:-2]+'_e_b' if n[-2:]=='_b' else n+'_e'; R=[J['rooms'][q[i]] for i in 'ab' if q[i]>=0]; n=k if k in LIB and J['deck']=='B' and {'57','58','59'}&{str(r['n']) for r in R} and 'F-CORR' in [r['k'] for r in R] else n   # their entrance doors have upright slats below (photographs of March 1912)
        return n if n in LIB else q['leaf']
    if not q['arch'] and q['own']:
        m_=na if q['into']=='a' else -na; d=.05 if q['into']=='a' else gap-.05; P=lambda u:pa-t*w/2+t*u-na*d
        if w>3.3: sw=[hang(face(t),P(.02),t,m_,w/2-.03),hang(face(-t),P(w-.02),-t,m_,w/2-.03)]
        else:   # hinge on the side of the nearer corner, so the open door lies against a wall
            r=J['rooms'][q[q['into']]] if q[q['into']]>=0 else None; near=1
            if r:
                p=pa if q['into']=='a' else pb; best=None
                for ax,ay,bx,by,_ in r['e']:
                    l=math.hypot(bx-ax,by-ay); T=np.array(((bx-ax)/l,(by-ay)/l)); s=float((p-(ax,ay))@T); k=abs(float((p-(ax,ay))@np.array((-T[1],T[0]))))
                    if k<.1 and -.1<s<l+.1: best=(s,l,float(T@t))
                if best: near=1 if (best[0]<best[1]/2)==(best[2]>0) else -1
            sw=[hang(face(t*near),P(.02 if near>0 else w-.02),t*near,m_,w-.04)]
    DR.append(dict(r=g,a=q['a'],b=q['b'],x=round(float(c[0]),2),y=round(float(c[1]),2),u=[round(float(v),4) for v in t],w=round(w,2),h=h,sw=sw,k='open' if q['arch'] else 'door',**({'to':q['to']} if q.get('to') else {})))
    if q['b']<0 or q['a']<0:   # the room on the other side belongs to another section
        n=na if q['b']<0 else -na; e=(pa if q['b']<0 else pb)-n*(gap if q['own'] else 0); PORTALS.append(dict(c=[round(float(e[0]),3),round(float(e[1]),3),0.],u=[round(float(v),4) for v in t],n=[round(float(v),4) for v in n],w=round(w,3),h=h,to=q['to'],k='open' if q['arch'] else 'door',r=q['a'] if q['b']<0 else q['b'])); p=e-t*w/2; k=e+t*w/2; cap(p,k,h,n)
def inside(r,x,y): return any(all((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0])>-.02 for a,b in zip(t,t[1:]+t[:1])) for f in r['fl'] for t in f['t'])
def stair_std(kind,W,L,R):
    """a plain flight, foot at y 0, head at y L, up along +y: strings, treads and a rail each side. The furniture library's own flights replace it"""
    N=round(R/.62) if L/max(1,round(R/.62)-1)>.6 else round(R/.8); g=min(.9,L/(N-1)); y0=L-(N-1)*g; h=R/N; t='c_teak' if 'c_teak' in M else 'dk_box'; i='c_iron' if 'c_iron' in M else 'dk_box'
    for k in range(N-1): box(t,-W/2+.1,W/2-.1,y0+k*g-.08,y0+(k+1)*g,(k+1)*h-.12,(k+1)*h)
    for s in(-1,1): beam(i,(s*(W/2-.05),y0-.1,-.05),(s*(W/2-.05),L,R-.3),.1,.75); beam(t,(s*(W/2-.05),y0,2.9),(s*(W/2-.05),L,R+2.75),.16,.14); [rod(i,(s*(W/2-.05),y0+k*(L-y0)/4,k*(R-h)/4+.2),(s*(W/2-.05),y0+k*(L-y0)/4,k*(R-h)/4+2.95),.05) for k in range(5)]
def beam(m,p,q,w,d):
    """a straight board of width w and depth d from p to q, running fore and aft and up"""
    (x,a,z),(_,b,e)=p,q; P=[(x-w/2,a,z),(x+w/2,a,z),(x+w/2,b,e),(x-w/2,b,e)]; U=[(c[0],c[1],c[2]+d) for c in P]; l=math.hypot(b-a,e-z)
    for f in(U,P[::-1],[P[1],P[2],U[2],U[1]],[P[3],P[0],U[0],U[3]],[P[0],P[1],U[1],U[0]],[P[2],P[3],U[3],U[2]]): quad(m,f,[(0,0),(l/2,0),(l/2,.2),(0,.2)] if f is not U else [(0,0),(.1,0),(.1,l/2),(0,l/2)])
def upright(W,L,R):
    """an upright iron ladder against the wall at y L, its sides carried up past the deck above as hand holds"""
    m='c_iron' if 'c_iron' in M else 'dk_box'; y=L-.62; x=min(W,1.45)/2-.04
    for s in(-1,1): box(m,*sorted((s*x-.028,s*x+.028)),y-.115,y+.115,0,R+3.05); [box(m,s*x-.02,s*x+.02,y+.115,L-.02,z-.07,z+.07) for z in np.arange(1.4,R,3.2)]
    [rod(m,(-x,y,z),(x,y,z),.036) for z in np.arange(1.,R+2.7,1.)]
def area_(P): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(P,P[1:]+P[:1]))/2
def stair(f):
    """the flight up from this room with the sides of its opening, or the rails round the opening of a flight that comes up here"""
    r=J['rooms'][f['room']]; ri=f['room']; S=styleof(r['st']); ux,uy=f['dir']; P=f['out']; P=P if P is None or area_(P)>0 else P[::-1]; G=f.get('run') or P; A=[x*uy-y*ux for x,y in G]; B=[x*ux+y*uy for x,y in G]; a0,b0,b1=(min(A)+max(A))/2,min(B),max(B); W=min(f['w'],max(A)-min(A)); L=b1-b0; H=f['rise']; zb,zt=f.get('zb') or 0.,f.get('zt') or H; R=zt-zb; dg=math.degrees(math.atan2(-ux,uy)); at=lambda a,b:(a*uy+b*ux,-a*ux+b*uy)
    if f['up']:
        ROOM[0]=(ri,'x'); nm='stair_'+re.sub(r'\W','_',str(f['id'])); N=round(R/.62) if L/max(1,round(R/.62)-1)>.6 else round(R/.8); g=min(.9,L/(N-1)); y0=L-(N-1)*g; x,y=at(a0,b0)
        sl=sys.modules.get('stairs_lib'); kd=f['kind']; W=L if kd=='spiral' else W   # a spiral fills its round opening; w is only the width of a tread
        if kd in('ladder','spiral'):   # climbed along a line for the feet, foot to head, in this section's own feet
            c_=lambda T:[[round(at(a0+u,b0+v)[0],2),round(at(a0+u,b0+v)[1],2),round(z+zb,2)] for u,v,z in T]; ft,hd=f.get('foot'),f.get('head')
            if kd=='spiral': D=L; r0=.56*D/2; T=c_([(0.,D+1.3,0.)]+[(r0*math.cos(math.pi/2+2*math.pi*k/24),D/2+r0*math.sin(math.pi/2+2*math.pi*k/24),R*k/24) for k in range(25)]+[(0.,D+1.3,R)]); bd=[(-.25,.25,D/2-.25,D/2+.25,0,R+3)]
            elif f.get('vert'): v=L-1.35; T=[[*ft,round(zb,2)],*c_([(0.,v,.35),(0.,v,R-.25)]),[*hd,round(zt,2)]]; bd=[(-min(W,1.45)/2,min(W,1.45)/2,L-.75,L-.4,0,R+3.)]
            else: y1=max(0.,L-R/3); T=c_([(0.,y1-1.4,0.),(0.,y1-.35,.4),(0.,L-.5,R-.6),(0.,L+.15,R),(0.,L+1.5,R)]); T=T if not ft else [[*ft,round(zb,2)],*T[1:-1],[*hd,round(zt,2)]]; bd=[(s*W/2-.06,s*W/2+.06,y1+k*(L-y1)/6,y1+(k+1)*(L-y1)/6,k*R/6,k*R/6+3.) for s in(-1,1) for k in range(6)]
            CLIMBS.append(dict(id=f['id'],kind=kd,r=ri,to=next((p['to'] for p in J['portals'] if p.get('id')==f['id'] and p['k']=='well'),None),p=T))
            piece(nm,W,L,R,body=bd,src='')(lambda:(upright(W,L,R) if f.get('vert') else (sl.flight if sl else stair_std)(kd,W,L,R)))
        else: piece(nm,W,L,R,body=[(-W/2,W/2,y0+k*g,y0+(k+1)*g+.02,max(0.,(k+1)*R/N-.7),(k+1)*R/N) for k in range(N-1)]+[(s*W/2-.06,s*W/2+.06,y0+k*(L-y0)/6,y0+(k+1)*(L-y0)/6,k*R/6,k*R/6+3.4) for s in(-1,1) for k in range(6)]+(list(sl.body(kd,W,L,R)) if sl and hasattr(sl,'body') else []),src='')(lambda:(sl.flight if sl else stair_std)(kd,W,L,R))
        put(nm,x,y,zb,dg)
        if f.get('stage'):   # the landing between two legs
            Q=f['stage']; qx,qy=[q[0] for q in Q],[q[1] for q in Q]; w,l=max(qx)-min(qx),max(qy)-min(qy); z=f['stagez']; n2=nm+'_landing'; fl=S.get('floor') or 'dk_box'
            piece(n2,w,l,.5,body=[(-w/2,w/2,0,l,-.5,0)],src='')(lambda:(quad(fl,[(-w/2,0,0),(w/2,0,0),(w/2,l,0),(-w/2,l,0)],[(0,0),(w/4,0),(w/4,l/4),(0,l/4)]),box(S['ceil'],-w/2,w/2,0,l,-.5,-.02))); put(n2,(min(qx)+max(qx))/2,min(qy),z,0)
        ROOM[0]=(ri,'x')
        for a,b in zip(P or [],(P or [])[1:]+(P or [])[:1]):
            l=math.dist(a,b); n=(-(b[1]-a[1])/l,(b[0]-a[0])/l); q4(S['ceil'],[(*a,r['H']-.02),(*b,r['H']-.02),(*b,H),(*a,H)],[(0,0),(l/4,0),(l/4,.3),(0,.3)],(*n,0))
        ROOM[0]=(-1,); black(P,H+7.,-1)
    else:
        # where the next flight up starts over the opening, its own treads close it: no rail across its foot
        over=[g['run'] for g in J['flights'] if g['up'] and g is not f and g.get('run') and not g.get('vert') and g['kind']!='spiral']
        E=[]
        for a,b in zip(P,P[1:]+P[:1]):
            l=math.dist(a,b)
            if l<.05: continue
            t=((b[0]-a[0])/l,(b[1]-a[1])/l); k=max(1,round(l/.2)); fr=[not any(min(p[0] for p in Q)-.35<a[0]+t[0]*l*(i+.5)/k<max(p[0] for p in Q)+.35 and min(p[1] for p in Q)-.35<a[1]+t[1]*l*(i+.5)/k<max(p[1] for p in Q)+.35 for Q in over) for i in range(k)]; i=0
            while i<k:
                if not fr[i]: i+=1; continue
                j=i
                while j<k and fr[j]: j+=1
                E.append(((a[0]+t[0]*l*i/k,a[1]+t[1]*l*i/k),(a[0]+t[0]*l*j/k,a[1]+t[1]*l*j/k))); i=j
        for a,b in E:
            l=math.dist(a,b)
            if l<.3: continue
            t=((b[0]-a[0])/l,(b[1]-a[1])/l); n=(t[1],-t[0]); m=((a[0]+b[0])/2,(a[1]+b[1])/2)
            hd=f.get('head'); off=n[0]*ux+n[1]*uy>.7 if not f.get('vert') or not hd else (hd[0]-m[0])*n[0]+(hd[1]-m[1])*n[1]>.3 and abs((hd[0]-m[0])*t[0]+(hd[1]-m[1])*t[1])<l/2+.2
            if off or l<.6 or not inside(r,m[0]+n[0]*.8,m[1]+n[1]*.8): continue
            sl=sys.modules.get('stairs_lib'); own_=getattr(sl,'guard',None); nm=f"guard_{f['kind'] if own_ else ''}{round(l*4)}"
            if nm not in LIB: q=round(l*4)/4; piece(nm,q,.16,3.3,body=[(-q/2,q/2,0,.16,0,3.3)],src='')((lambda q=q:own_(f['kind'],q)) if own_ else (lambda q=q:(box('c_teak' if 'c_teak' in M else 'dk_box',-q/2,q/2,0,.16,3.1,3.24),[rod('c_iron' if 'c_iron' in M else 'dk_box',(-q/2,.08,z),(q/2,.08,z),.035) for z in(1.1,2.1)],[rod('c_iron' if 'c_iron' in M else 'dk_box',(x,.08,0),(x,.08,3.12),.05) for x in np.linspace(-q/2+.08,q/2-.08,max(2,round(q/2.5)+1))])))
            ROOM[0]=(ri,'x'); put(nm,m[0]+n[0]*.02,m[1]+n[1]*.02,0,math.degrees(math.atan2(-n[0],n[1])))
        ROOM[0]=(-1,); black(P,-H+.5,1)
def black(P,z,up):
    """what shows through an opening while the deck beyond it is not loaded"""
    if P: q4('dk_cap',[(min(p[0] for p in P),min(p[1] for p in P),z),(max(p[0] for p in P),min(p[1] for p in P),z),(max(p[0] for p in P),max(p[1] for p in P),z),(min(p[0] for p in P),max(p[1] for p in P),z)],[(0,0)]*4,(0,0,up))
CLIMBS=[]
def ways(p):
    if p['k']=='well': PORTALS.append(dict(c=p['c'],u=p['u'],n=p['n'],w=p['w'],h=p['h'],to=p['to'],k='well',r=p['a'],id=p['id'])); return
    if p['k']=='cut': PORTALS.append(dict(c=[round(p['c'][0],3),round(p['c'][1],3),0.],u=p['u'],n=p['n'],w=round(p['w'],3),h=J['rooms'][p['a']]['H'],to=p['to'],k='open',r=p['a'])); return
    c,u,n=np.array(p['c']),np.array(p['u']),np.array(p['n']); w,h=p['w'],p['h']; PORTALS.append(dict(c=[round(float(c[0]),3),round(float(c[1]),3),0.],u=[round(float(v),4) for v in u],n=[round(float(v),4) for v in n],w=round(w,3),h=h,to=p['to'],k=p['k'],r=p['a'])); cap(c-u*w/2,c+u*w/2,h,n)
    if p['k']=='door': ROOM[0]=(p['a'],'x'); r=J['rooms'][p['a']]; nm=leaf(r['door'] or 'door_c',w-.04 if w<3.3 else w/2-.03); a=math.degrees(math.atan2(u[1],u[0])); q=c-u*(w/2-.02)-n*.12; put(nm,q[0],q[1],0,a,lit=False); STAND.append(dict(s=nm,i=len(INST[nm])-1,x=round(float(c[0]),2),y=round(float(c[1]),2)))
for ri,r in enumerate(J['rooms']): room(ri,r)
for di,q in enumerate(J['doors']): door(di,q)
for p in J['portals']: ways(p)
for f in J.get('flights',[]): stair(f)
if MISSING: print('STAND-INS',dict(sorted(MISSING.items())))
if NOST: print('PLAIN WALLS FOR',sorted(map(str,NOST)))
say('DRAWN',len(J['rooms']),'rooms',sum(len(v) for v in INST.values()),'placings of',len(INST),'shapes',len(LIGHTS),'lamps')
LMR={}
def cor(v): return v[0] if isinstance(v,tuple) else v
import deckfin
deckfin.run(dict(SEC=SEC,MODE=MODE,Q=Q,ONLY=ONLY,J=J,FR=FR,EYES=EYES,DR=DR,STAND=STAND,CLIMBS=CLIMBS,NR=NR,T0=T0))
