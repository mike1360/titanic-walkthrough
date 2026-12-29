"""Turns the differences between the 1911 plates and Titanic as completed (../TITANIC-DIFFERENCES.md) into plan data for the deck builder.
Writes ../../blender/plans/edits/<deck>.json:  python titanic_edits.py [deck ...]      check and draw with  python titanic_edits.py check [deck ...]
Ship feet, x to starboard, y to the bow. Walls are given by their centre lines; outlines come out half a partition (.175 ft) inside them.
Sources in short.  DEC11: White Star's own first class plan of Titanic, December 1911 (period). BOT: British inquiry, description of the ship. BEV: Bruce Beveridge's plan of Titanic, measured only, nothing copied.
A position marked "plan" was read on a drawing (a door swing or a gap in the wall), "guess" was put where it must have been."""
import json,os,sys,math
HERE=os.path.dirname(os.path.abspath(__file__)); PL=os.path.join(HERE,'../../blender/plans/'); H=.175
# ------------------------------------------------------------------ geometry
def area(P): return .5*sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P)))
def tidy(P):
    Q=[p for i,p in enumerate(P) if math.dist(p,P[i-1])>1e-3]; n=len(Q)
    return [Q[i] for i in range(n) if abs((Q[i][0]-Q[i-1][0])*(Q[(i+1)%n][1]-Q[i][1])-(Q[i][1]-Q[i-1][1])*(Q[(i+1)%n][0]-Q[i][0]))>1e-4*math.dist(Q[i],Q[i-1])*math.dist(Q[i],Q[(i+1)%n])]
def inset(P,d=H):
    """moves every edge to its left by d: inwards for an anticlockwise outline, away from the hole for a clockwise one"""
    P=tidy(P); n=len(P); E=[]
    for i in range(n):
        a,b=P[i],P[(i+1)%n]; l=math.dist(a,b); u=((b[0]-a[0])/l,(b[1]-a[1])/l); E.append(((a[0]-u[1]*d,a[1]+u[0]*d),u))
    O=[]
    for i in range(n):
        (p,u),(q,v)=E[i-1],E[i]; c=u[0]*v[1]-u[1]*v[0]; t=((q[0]-p[0])*v[1]-(q[1]-p[1])*v[0])/c; O.append((p[0]+u[0]*t,p[1]+u[1]*t))
    return O
def union(R):
    """outline and holes of a set of upright rectangles (x0,x1,y0,y1); region on the left of every edge"""
    R=[(min(a,b),max(a,b),min(c,d),max(c,d)) for a,b,c,d in R]; X=sorted({round(v,4) for r in R for v in r[:2]}); Y=sorted({round(v,4) for r in R for v in r[2:]}); S=set()
    for i in range(len(X)-1):
        for j in range(len(Y)-1):
            m,n=(X[i]+X[i+1])/2,(Y[j]+Y[j+1])/2
            if any(a<m<b and c<n<d for a,b,c,d in R): S.add((i,j))
    E={}
    for i,j in S:
        for (di,dj),(p,q) in {(0,-1):((i,j),(i+1,j)),(1,0):((i+1,j),(i+1,j+1)),(0,1):((i+1,j+1),(i,j+1)),(-1,0):((i,j+1),(i,j))}.items():
            if (i+di,j+dj) not in S: E.setdefault(p,[]).append(q)
    L=[]
    while E:
        s=next(iter(E)); P=[s]; c=E[s].pop(); 
        if not E[s]: del E[s]
        while c!=s:
            P.append(c); o=E[c]
            if len(o)>1: d=(P[-1][0]-P[-2][0],P[-1][1]-P[-2][1]); o.sort(key=lambda q:-(d[0]*(q[1]-c[1])-d[1]*(q[0]-c[0])))
            q=o.pop(0)
            if not o: del E[c]
            c=q
        L.append(tidy([(X[i],Y[j]) for i,j in P]))
    L.sort(key=lambda P:-abs(area(P))); assert len([P for P in L if area(P)>0])==1,('union falls apart',[P for P in L if area(P)>0]); return L[0],L[1:]
def clip(P,f):
    """keeps the part of an outline where f(x,y) >= 0 (f linear)"""
    O=[]
    for i,q in enumerate(P):
        p=P[i-1]; a,b=f(*p),f(*q)
        if (a<0)!=(b<0): t=a/(a-b); O.append((p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t))
        if b>=0: O.append(tuple(q))
    return O
def lerp(v,X,Y):
    if v<=X[0]: return Y[0]
    for a,b,c,d in zip(X,X[1:],Y,Y[1:]):
        if v<=b: return c+(d-c)*(v-a)/(b-a)
    return Y[-1]
class Deck:
    def __init__(s,d):
        s.d=d; s.J=json.load(open(PL+d+'.json')); s.old={r['id']:r for r in s.J['rooms']}; s.rm=[]; s.new={}; s.doors=[]; s.drop=[]; s.cab={}; s.win={}; s.names={}; s.notes=[]; s.x={}; s.q=[]; s.wide=set()
    def room(s,i,k,P,name=None,holes=(),n='',t=None,sd='',ins=True):
        assert i>=1000 and i not in s.new,(s.d,i); P=list(P); P=P[::-1] if area(P)<0 else P
        if ins: P=inset(P); holes=[inset(h) for h in holes]
        P=tidy(P); s.new[i]=dict(id=i,k=k,n='',p=[[round(x,2),round(y,2)] for x,y in P],holes=[[[round(x,2),round(y,2)] for x,y in h] for h in holes],a=round(area(P)-sum(abs(area(h)) for h in holes),1))
        if name: s.names[i]=name
        if n: s.cab[i]=dict(n=n,t=t,s=sd)
        return i
    def rect(s,i,k,x0,x1,y0,y1,name=None,**q): return s.room(i,k,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],name,**q)
    def runs(s,i,k,R,name=None): P,Q=union(R); return s.room(i,k,P,name,holes=Q)
    def remove(s,*ids): s.rm+=[i for i in ids if i not in s.rm]
    def get(s,i): return s.new.get(i) or s.old[i]
    def door(s,a,b,x,y,w=2.45,src='plan'): s.q.append((a,b,x,y,w,src))
    def _door(s,a,b,x,y,w,src):
        """a door near (x,y) in the wall between rooms a and b; snapped to the outline of a and to a stretch of wall that both rooms share"""
        def edges(r): return [(L[i-1],L[i]) for n,L in enumerate([r['p']]+r['holes']) for L in [L if (area(L)>0)==(n==0) else L[::-1]] for i in range(len(L))]
        best=None
        for p,q in edges(s.get(a)):
            l=math.dist(p,q)
            if l<.5: continue
            u=((q[0]-p[0])/l,(q[1]-p[1])/l); t=(x-p[0])*u[0]+(y-p[1])*u[1]; d=abs((x-p[0])*u[1]-(y-p[1])*u[0])
            for g,h in edges(s.get(b)):
                m=math.dist(g,h)
                if m<.5: continue
                v=((h[0]-g[0])/m,(h[1]-g[1])/m)
                if u[0]*v[0]+u[1]*v[1]>-.98: continue
                gap=(g[0]-p[0])*u[1]-(g[1]-p[1])*u[0]
                if not -.05<=gap<=2.1: continue
                lo,hi=sorted([(z[0]-p[0])*u[0]+(z[1]-p[1])*u[1] for z in(g,h)]); lo=max(lo,0); hi=min(hi,l)
                if hi-lo<1.5: continue
                W=min(w,hi-lo-.1); T=min(max(t,lo+W/2),hi-W/2); c=d+abs(T-t)*1.5
                if best is None or c<best[0]: best=(c,p[0]+u[0]*T,p[1]+u[1]*T,u,W,T-t)
        if best is None or best[0]>1.6: print('!! door',s.d,a,b,x,y,'no shared wall' if best is None else 'off by %.1f'%best[0]); 
        if best is None: return
        c,X,Y,u,W,_=best; u=(-u[0],-u[1]) if (u[0] if abs(u[0])>abs(u[1]) else u[1])<0 else u; s.doors.append(dict(a=a,b=b,x=round(X,2),y=round(Y,2),u=[round(u[0],3)+0.,round(u[1],3)+0.],w=round(W,2),src=src,**({'wide':round(W,2)} if (a,b) in s.wide else {})))
    def write(s):
        for q in s.q: s._door(*q)
        K=lambda i:s.get(i)['k']; dd=[[q['b'] if K(q['a']) in OPEN else q['a'],q['x'],q['y'],*q['u'],q['w']] for q in s.doors if (K(q['a']) in OPEN)!=(K(q['b']) in OPEN)]
        if s.d not in 'AB': gone=set(s.rm); cut={tuple(sorted(q)) for q in s.drop}; dd+=[[q['b'] if K(q['a']) in OPEN else q['a'],round(q['x'],2),round(q['y'],2),*q['u'],round(q['w'],2)] for q in s.J['doors'] if not {q['a'],q['b']}&gone and tuple(sorted((q['a'],q['b']))) not in cut and (K(q['a']) in OPEN)!=(K(q['b']) in OPEN)]
        if dd: s.x['deck_doors']=dd; s.x['deck_doors_key']='room, x, y, direction along the wall, width: doors from a room to an open deck'
        gone=set(s.rm); s.drop+= [[q['a'],q['b']] for q in s.J['doors'] if (q['a'] in gone or q['b'] in gone) and [q['a'],q['b']] not in s.drop]
        O=dict(deck=s.d,remove=sorted(s.rm),add=list(s.new.values()),doors=s.doors,drop_doors=s.drop,cabins={str(k):v for k,v in s.cab.items()},windows=s.win,names={str(k):v for k,v in s.names.items()},notes=s.notes,**s.x)
        os.makedirs(PL+'edits',exist_ok=True); f=PL+f'edits/{s.d}.json'
        with open(f,'w') as g:
            g.write('{\n'+',\n'.join(json.dumps(k)+': '+('[\n'+',\n'.join(json.dumps(v) for v in V)+'\n]' if isinstance(V,list) and V and isinstance(V[0],(dict,str)) else '{\n'+',\n'.join(json.dumps(a)+': '+json.dumps(b) for a,b in V.items())+'\n}' if isinstance(V,dict) and V else json.dumps(V)) for k,V in O.items())+'\n}\n')
        json.load(open(f)); print(s.d,'removed',len(s.rm),'added',len(s.new),'doors',len(s.doors),'cabins',len(s.cab),'windows',{k:len(v) for k,v in s.win.items()})
DECKS={}
OPEN={'F-PROM','PROMB','S-PROM','T-PROM','BOATDECK','WELLAFT','WELLFWD','OPENPOOP','FORECASTLE'}
FANTR='Fan trunk: a shaft that takes air from the Boat Deck down to the boiler room fans on F Deck'
# ------------------------------------------------------------------ B Deck
HY=[-427,-406,-390,-374,-358,-342,-326,-310,-250,-190,-126,-60,-22,-6,10,26,42,58,74,90,106,122,134]
HX=[43.7,44.3,44.7,45.1,45.6,45.9,46.15,46.3,46.27,46.33,46.45,46.35,46.2,46.07,45.97,45.8,45.6,45.4,45.13,44.85,44.5,44.1,43.75]
hull=lambda y:lerp(y,HY,HX)                     # outside of the plating
def B():
    D=Deck('B'); keep={4,6,14,61,62,63,64,114,124,137,149,155,164,188,195,198,206}                # the second class house aft, the same on both ships
    D.remove(*[i for i in D.old if i not in keep]); lin=lambda y:hull(y)-.6+H                     # centre line that gives the inside of the ship's side after the inset
    def hr(s,x,y0,y1,extra=()):
        """outline of a room against the ship's side s: inner wall at x, plus extra corner points on the inner side, given from y1 back to y0"""
        return [(s*x,y0),(s*lin(y0),y0),(s*lin(y1),y1),(s*x,y1)]+[(s*a,b) for a,b in extra]
    IN,A2='Stateroom B-%d','Stateroom B-%d, an inside room'
    # ---- fore part: blocks of three rooms, numbers odd to starboard and even to port
    M=[]                                                                                          # (cabin id, passage side) for the doors
    for s,o in((1,1),(-1,0)):
        N=lambda st,pt:st if s>0 else pt; c=1101 if s>0 else 1100
        def trio(a,b,h,y0,y1,x,z,aft,fr=None):
            """inner, middle and hull room between y0 and y1. aft: the passage runs along the after side. The middle room reaches the ship's side by a 3 ft strip on the other side"""
            q=(lambda y:y0+y1-y) if not aft else (lambda y:y); w=3.05; ys=y1-w if aft else y0+w
            D.room(1000+a,'F1',[(s*14.85,y0),(s*x,y0),(s*x,y1),(s*14.85,y1)],IN%a,n=str(a),t='BI',sd='f' if aft else 'a')
            if aft: P=[(s*x,y0),(s*z,y0),(s*z,ys),(s*lin(ys),ys),(s*lin(y1),y1),(s*x,y1)]
            else: P=[(s*x,y0),(s*lin(y0),y0),(s*lin(ys),ys),(s*z,ys),(s*z,y1),(s*x,y1)]
            D.room(1000+b,'F1',P,IN%b,n=str(b),t='BM',sd='f' if aft else 'a')
            g=(y0,ys) if aft else (ys,fr or y1); D.room(1000+h,'F3',hr(s,z,*g),IN%h,n=str(h),t='BH',sd='f' if aft else 'a')
        trio(N(37,36),N(39,38),N(41,40),31.05,43.1,23.35,31.98,0); trio(N(31,30),N(33,32),N(35,34),46.2,58.35,23.2,31.95,1)
        trio(N(25,24),N(27,26),N(29,28),58.35,70.4,23.2,31.9,0); trio(N(19,18),N(21,20),N(23,22),73.5,85.6,22.95,31.68,1); trio(N(11,12),N(15,14),N(17,16),85.6,97.7,22.95,31.45,0,100.45)
        # beside the entrance hall
        a,b=N(47,46),N(49,48); D.room(1000+a,'F3',[(s*19.1,3.75),(s*32.03,3.75),(s*32.03,12.8),(s*19.1,12.8)],IN%a,n=str(a),t='BK',sd='a'); D.room(1000+b,'F3',hr(s,32.03,3.75,12.8),IN%b,n=str(b),t='BH',sd='f')
        a,b=N(43,42),N(45,44); D.room(1000+a,'F3',[(s*19.15,16.0),(s*31.95,16.0),(s*31.95,24.95),(s*lin(24.95),24.95),(s*lin(28.0),28.0),(s*19.15,28.0)],IN%a,n=str(a),t='BL',sd=''); D.room(1000+b,'F3',hr(s,31.95,16.0,24.95),IN%b,n=str(b),t='BH',sd='f')
        D.room(1500+a,'WARDROBE',[(s*14.8,23.35),(s*19.15,23.35),(s*19.15,28.0),(s*14.8,28.0)],'Wardrobe room of B-%d'%a); D.room(1160+o,'TRUNK',[(s*14.8,21.9),(s*19.15,21.9),(s*19.15,23.35),(s*14.8,23.35)],'Pipe and air trunk'); D.door(1500+a,1000+a,s*19.15,25.7)
        D.room(1162+o,'LOCKER',hr(s,17.6,28.28,30.77),'Space at the forward expansion joint, used as a locker')
        # front of the house
        a,b,c6,d=N(7,8),N(9,10),N(5,6),N(3,4)
        D.room(1000+b,'F1',[(s*22.7,100.4),(s*31.05,100.4),(s*31.05,109.85),(s*22.7,109.85)],IN%b,n=str(b),t='BF1'); D.room(1000+a,'F1',[(s*14.85,100.4),(s*22.7,100.4),(s*22.7,109.85),(s*31.05,109.85),(s*31.05,112.95),(s*14.85,112.95)],IN%a,n=str(a),t='BF2')
        D.room(1000+c6,'F2',[(s*21.65,112.95),(s*31.05,112.95),(s*31.05,124.4),(s*21.65,124.4)],IN%c6,n=str(c6),t='BF3'); D.room(1000+d,'F1',[(s*14.85,116.0),(s*21.65,116.0),(s*21.65,124.4),(s*14.85,124.4)],IN%d,n=str(d),t='BF4')
        a=N(1,2); D.rect(1000+a,'F2',*((.05,10.1) if s>0 else (-9.95,.05)),113.0,124.4,IN%a,n=str(a),t='BF5')
    # ---- passages of the fore part
    F=[(-14.85,-10.0,21.9,124.4),(10.15,14.85,21.9,124.4),(-17.6,-14.85,28.2,31.1),(14.85,17.6,28.2,31.1)]+[(-10.0,10.15,a,b) for a,b in((28.2,31.1),(100.75,103.9),(109.95,113.0))]
    for a,b,x in((43.1,46.2,43.15),(70.4,73.5,42.65),(97.7,100.4,31.45),(112.95,116.0,21.65)): F+=[(-x,-14.85,a,b),(14.85,x,a,b)]
    D.runs(1110,'F-CORR',F,'First class passages, forward')
    for s,o in((1,1),(-1,0)):
        D.room(1112+o,'F-CORR',[(s*19.05,12.8),(s*43.45,12.8),(s*43.45,16.0),(s*19.05,16.0)],'Passage to the rooms beside the entrance'); 
        for j,(a,b,x) in enumerate(((12.8,16.0,43.45),(43.1,46.2,43.15),(70.4,73.5,42.65))): D.room(1164+2*j+o,'LOCKER',hr(s,x,a,b),'Locker under the window'); D.door(1164+2*j+o,1112+o if j==0 else 1110,s*x,(a+b)/2,2.2)
    # ---- entrance hall (the staircase room takes its own part) and the two lobbies at the gangway doors
    P,Q=union([(-27.2,27.2,-28.3,3.4),(-9.95,10.15,-29.5,-28.3)]); D.room(1120,'F-ENTFWD',P,'First class entrance, B Deck, round the Grand Staircase')
    D.runs(1121,'F-ENTRANCE',[(-19.1,-10.1,3.4,21.9),(10.35,19.1,3.4,21.9),(-10.1,10.35,11.05,21.9)],'Lift lobby, B Deck'); D.door(1120,1121,-14.6,3.4,8.0); D.door(1120,1121,14.7,3.4,8.0)
    for i,(a,b) in enumerate(((-9.95,-3.3),(-3.3,3.4),(3.4,10.2))): D.rect(1122+i,'LIFT',a,b,4.0,11.05,'First class lift')
    for s,o in((1,1),(-1,0)):
        D.room(1126+o,'F-ENTRANCE',hr(s,27.6,-29.15,3.55),'First class entrance lobby at the gangway doors'); D.door(1126+o,1120,s*27.4,-21.2,5.0); D.door(1126+o,1120,s*27.4,-4.8,5.0)
        D.door(1112+o,1121,s*19.05,14.4,2.8); D.door(1110,1121,s*12.45,21.9,4.4)
    # ---- parlour suites with their private promenades
    for s,o in((1,51),(-1,52)):
        side='starboard' if s>0 else 'port'; a,b,c=o,o+2,o+4
        def S(i,k,x0,x1,y0,y1,name,**q): return D.room(i,k,[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)],name,**q)
        S(1000+a,'F-SITTING',14.95,31.33,-44.85,-28.85,f'B-{a}, sitting room of the {side} parlour suite',n=str(a),t='BP1'); S(1000+b,'F2',14.95,31.33,-56.85,-44.85,f'B-{b}, forward bedroom of the {side} parlour suite',n=str(b),t='BP2'); S(1000+c,'F2',14.95,31.33,-78.2,-66.0,f'B-{c}, after bedroom of the {side} parlour suite',n=str(c),t='BP3')
        S(1200+c,'BR',14.95,23.95,-66.0,-59.85,'Bathroom of the parlour suite'); S(1300+c,'WC',14.95,21.65,-59.85,-56.85,'Water closet of the parlour suite'); P,_=union([(23.95,27.05,-66.0,-56.85),(21.65,23.95,-59.85,-56.85)]); D.room(1400+c,'LOBBY',[(s*x,y) for x,y in P],'Lobby between the bedrooms of the parlour suite')
        S(1500+c,'WARDROBE',27.05,31.33,-66.0,-61.45,f'Wardrobe room of B-{c}'); S(1500+b,'WARDROBE',27.05,31.33,-61.45,-56.85,f'Wardrobe room of B-{b}')
        D.room(1130+(s>0),'PRIVPROM',[(s*31.65,-78.05),(s*lin(-78.05),-78.05),(s*lin(-29.55),-29.55),(s*31.65,-29.55)],f'Private promenade of the {side} parlour suite'); q=1130+(s>0)
        D.door(q,1126+(s>0),s*38.7,-29.35,5.0); D.door(1000+a,q,s*31.5,-37.3); D.door(1000+b,1000+a,s*19.6,-44.85); D.door(1400+c,1000+c,s*25.5,-66.0); D.door(1400+c,1000+b,s*25.5,-56.85); D.door(1500+c,1000+c,s*28.5,-66.0); D.door(1500+b,1000+b,s*28.5,-56.85); D.door(1200+c,1400+c,s*22.8,-59.85,2.2); D.door(1300+c,1400+c,s*21.65,-58.4)
    # ---- suite rooms: twelve modules of about 12 ft, a room at the ship's side with either a bathroom or an inside cabin behind it
    Y=[-78.2,-90.3,-102.5,-114.7,-126.75,-138.95,-150.95,-163.05,-175.2,-187.3,-199.3]; Q2=[-202.7,-214.7,-226.7]; mod=[(b,a) for a,b in zip(Y,Y[1:])]+[(b,a) for a,b in zip(Q2,Q2[1:])]
    #         hull room (starboard), inside room, where the closet is (a = after end)
    rows=[(57,0,'a'),(59,61,0),(63,0,'f'),(65,67,0),(69,0,'f'),(71,73,0),(75,0,'a'),(77,79,0),(81,0,'a'),(83,85,0),(87,0,'f'),(89,91,0)]
    F=[(-14.9,-10.0,-226.7,-28.55),(10.15,14.9,-226.7,-28.55),(-14.9,-9.9,-229.9,-226.7),(10.1,14.9,-229.9,-226.7)]+[(-10.0,10.15,a,b) for a,b in((-90.15,-87.2),(-111.45,-108.4),(-132.75,-129.7),(-202.55,-199.4))]
    for s in(1,-1):
        for (y0,y1),(h,i,wc) in zip(mod,rows):
            h+=s<0; i+=(s<0)*(i>0); yp=y1-3.0
            D.room(1000+h,'F2',[(s*19.9,yp),(s*27.72,yp),(s*27.72,y0),(s*lin(y0),y0),(s*lin(y1),y1),(s*19.9,y1)],IN%h,n=str(h),t='BS'); F.append((min(s*14.9,s*19.9),max(s*14.9,s*19.9),yp,y1)); D.door(1000+h,1111,s*19.9,(yp+y1)/2)
            D.room(1500+h,'WARDROBE',[(s*24.2,y0+2.3),(s*27.72,y0+2.3),(s*27.72,yp),(s*24.2,yp)],'Wardrobe room of B-%d'%h); D.room(1600+h,'TRUNK',[(s*24.2,y0),(s*27.72,y0),(s*27.72,y0+2.3),(s*24.2,y0+2.3)],'Shelves or trunk behind the wardrobe room'); D.door(1500+h,1000+h,s*26.2,yp)
            if i: D.room(1000+i,'F2',[(s*14.9,y0),(s*24.2,y0),(s*24.2,yp),(s*14.9,yp)],A2%i,n=str(i),t='BN'); D.door(1000+i,1111,s*18.5,yp)
            else:
                m=y0+3.05 if wc=='a' else yp-3.05; W=(y0,m) if wc=='a' else (m,yp); T=(m,yp) if wc=='a' else (y0,m)
                D.room(1200+h,'BR',[(s*14.9,T[0]),(s*21.7,T[0]),(s*21.7,T[1]),(s*14.9,T[1])],'Private bathroom'); D.room(1300+h,'WC',[(s*14.9,W[0]),(s*19.9,W[0]),(s*19.9,W[1]),(s*14.9,W[1])],'Private water closet')
                P,_=union([(21.7,24.2,y0,yp),(19.9,21.7,*W)]); D.room(1400+h,'LOBBY',[(s*x,y) for x,y in P],'Bathroom lobby, with a door to the room on either side'); D.door(1400+h,1000+h,s*22.95,yp); D.door(1300+h,1400+h,s*19.9,sum(W)/2); D.door(1200+h,1400+h,s*21.7,T[1]-1.7 if wc=='a' else T[1]-1.5,2.2)
        # doors in the partitions between neighbours
        for (y0,y1),(h,i,wc),(h2,i2,w2) in zip(mod,rows,rows[1:]):
            if h==83: continue
            D.door(1000+h+(s<0),1000+h2+(s<0),s*33.4,y0)
            if not i: D.door(1400+h+(s<0),1000+h2+(s<0),s*22.95,y0)
        # after expansion joint, and the three rooms by the restaurant reception
        D.room(1174+(s>0),'LOCKER',hr(s,16.75,-202.5,-199.5),'Space at the after expansion joint, used as a locker')
        a,b,c=[n+(s<0) for n in(93,95,97)]
        D.room(1000+a,'F2',hr(s,32.1,-235.95,-226.7),IN%a,n=str(a),t='BA1'); D.room(1000+b,'F2',hr(s,32.7,-244.9,-235.95),IN%b,n=str(b),t='BA2')
        D.room(1000+c,'F3',[(s*28.25,-253.7),(s*lin(-253.7),-253.7),(s*lin(-244.9),-244.9),(s*32.7,-244.9),(s*32.7,-239.05),(s*28.25,-239.05)],IN%c,n=str(c),t='BA3')
        F+=[tuple(sorted((s*p,s*q)))+(a_,b_) for p,q,a_,b_ in((14.9,32.1,-229.9,-226.7),(28.25,32.1,-235.95,-229.9),(28.25,32.7,-239.05,-235.95),(14.9,16.75,-202.55,-199.4))]
    D.runs(1111,'F-CORR',F,'First class passages, amidships')
    # ---- the block along the middle: baths, lavatories, casings, shafts
    c=[0]
    def C(i,k,x0,x1,y0,y1,name,*doors,**q):
        D.rect(i,k,x0,x1,y0,y1,name,**q)
        for b,x,y in doors: D.door(i,b,x,y)
    X0,X1=-9.95,10.15
    def shafts(i,y0,y1,a,b,e):
        for j,k,p,q,n in((0,'VENT',X0,a,'Ventilation shaft'),(1,'TRUNK',a,e,FANTR),(3,'VENT',e,X1,'Ventilation shaft')): C(i+j,k,p,q,y0,y1,n)
    for j,(a,b,x) in enumerate(((X0,-3.6,-5.6),(-3.6,3.7,.9),(3.7,X1,5.9))): C(1800+j,'BR',a,b,21.9,28.2,'Bathroom',(1110,x,28.2))
    C(1050,'F1',X0,-2.9,31.1,41.7,'Stateroom B-50, an inside room',(1110,X0,35.4),n='50',t='BC1'); C(1810,'F-LAV',-2.9,X1,31.1,41.7,'First class ladies’ lavatory',(1110,-.4,31.1))
    shafts(1820,41.7,49.1,-6.1,.1,6.2); C(1824,'CASING',X0,X1,49.1,82.5,'Casing of boiler rooms 5 and 6'); shafts(1826,82.5,88.6,-6.2,.1,6.1)
    C(1811,'F-LAV',X0,3.4,88.6,100.75,'First class gentlemen’s lavatory',(1110,-1.2,100.75)); C(1812,'F-SERVICE',3.4,X1,88.6,93.0,'Service room',(1110,X1,90.3)); C(1813,'F-PANTRY',3.4,X1,93.0,100.75,'Stewards’ pantry, forward',(1110,X1,99.2))
    for j,(a,b,x) in enumerate(((X0,-3.3,-5.2),(-3.3,3.5,1.7),(3.5,X1,5.9))): C(1803+j,'BR',a,b,103.9,109.95,'Bathroom',(1110,x,103.9))
    D.door(1002,1110,-5.0,113.0); D.door(1001,1110,4.9,113.0)
    shafts(1830,-35.7,-29.5,-6.0,.1,6.5); C(1834,'CASING',X0,X1,-69.0,-35.7,'Casing of boiler rooms 3 and 4'); shafts(1836,-76.7,-69.0,-5.9,0,5.9)
    C(1814,'STEWARDESS',X0,-3.0,-87.2,-76.7,'Stewardesses’ cabin',(1111,X0,-84.5)); C(1815,'F-LAV',-3.0,X1,-87.2,-76.7,'First class ladies’ lavatory',(1111,-.9,-87.2))
    for j,(a,b,x) in enumerate(((X0,-3.3,-5.6),(-3.3,3.4,0.))): C(1806+j,'BR',a,b,-97.05,-90.15,'Bathroom',(1111,x,-90.15))
    C(1816,'LINEN',3.4,X1,-97.05,-90.15,'Linen locker',(1111,X1,-92.0))
    for n,a,b,y0,y1,yd,x in((102,X0,.05,-108.4,-97.05,-108.4,-4.2),(101,.05,X1,-108.4,-97.05,-108.4,4.3),(100,X0,.05,-123.0,-111.45,-111.45,-4.2),(99,.05,X1,-123.0,-111.45,-111.45,4.3)): C(1000+n,'F3',a,b,y0,y1,A2%n,(1111,x,yd),n=str(n),t='BC3',sd='a' if n>100 else 'f')
    for j,(a,b,x) in enumerate(((X0,-3.3,-5.7),(-3.3,3.4,-1.7),(3.4,X1,5.0))): C(1808+j if j<2 else 1817,'BR',a,b,-129.7,-123.0,'Bathroom',(1111,x,-129.7))
    P,_=union([(X0,.7,-146.45,-141.7),(X0,4.2,-141.7,-132.75)]); D.room(1818,'F-LAV',P,'First class gentlemen’s lavatory'); D.door(1818,1111,-4.0,-132.75)
    C(1819,'F-SERVICE',.7,X1,-146.45,-141.7,'Service room',(1111,X1,-143.3)); C(1840,'F-PANTRY',4.2,X1,-141.7,-132.75,'Stewards’ pantry, midships',(1111,X1,-134.2))
    shafts(1842,-153.9,-146.45,-5.7,0,5.8); C(1846,'CASING',X0,X1,-188.3,-153.9,'Casing of boiler rooms 1 and 2'); shafts(1848,-193.3,-188.3,-5.9,0,6.3)
    C(1852,'LOCKER',X0,-7.85,-199.4,-193.3,'Locker',(1111,-8.9,-199.4)); C(1853,'STAFFSTAIR',-7.85,7.55,-199.4,-193.3,'Stewards’ staircase',(1111,-6.5,-199.4)); C(1854,'LOCKER',7.55,X1,-199.4,-193.3,'Locker',(1111,8.9,-199.4))
    for j,(a,b,x) in enumerate(((X0,-3.4,-6.3),(-3.4,3.6,.4),(3.6,X1,6.4))): C(1855+j,'LOCKER',a,b,-205.5,-202.55,'Locker',(1111,x,-202.55))
    C(1858,'CASING',X0,X1,-229.85,-205.5,'Casing over the reciprocating engines'); C(1859,'LIGHTAIR',X0,X1,-232.95,-229.85,'Light and air shaft')
    # doors of the outer cabins
    for s in(1,-1):
        for n,x,y in((37,18.8,43.1),(39,27.1,43.1),(41,35.4,43.1),(31,18.8,46.2),(33,27.1,46.2),(35,35.4,46.2),(25,18.8,70.4),(27,27.1,70.4),(29,35.1,70.4),(19,18.8,73.5),(21,27.0,73.5),(23,35.0,73.5),(11,18.8,97.7),(15,27.0,97.7),(17,31.45,99.1),(9,26.5,100.4),(7,18.8,100.4),(5,21.65,114.5),(3,18.4,116.0)):
            m=n-1 if s<0 and n>15 else {11:12,15:14,9:10,7:8,5:6,3:4}.get(n,n) if s<0 else n; D.door(1000+m,1110,s*x,y)
        for n,x,y in((47,23.6,12.8),(49,36.1,12.8),(43,23.4,16.0),(45,36.0,16.0)): D.door(1000+n-(s<0),1112+(s>0),s*x,y)
        D.door(1045-(s<0),1043-(s<0),s*36.0,24.95); D.door(1162+(s>0),1110,s*17.6,29.5)
        for n,x in((55,69.4),(53,48.4),(51,40.2)): D.door(1000+n+(s<0),1111,s*14.95,-x)
        D.door(1111,1120,s*12.45,-28.45,4.4); D.door(1174+(s>0),1111,s*16.75,-201.0)
        for n,x,y in((93,32.1,-228.4),(95,32.7,-237.5),(97,30.8,-239.05)): D.door(1000+n+(s<0),1111,s*x,y)
    # ---- restaurant and what belongs to it
    F_=lambda P,**q:dict(P=P)
    D.room(1140,'RESTRECEP',[(-28.0,-263.0),(-7.8,-263.0),(-7.8,-259.85),(8.0,-259.85),(8.0,-263.0),(27.75,-263.0),(27.75,-230.05),(10.33,-230.05),(10.33,-233.12),(-10.13,-233.12),(-10.13,-230.05),(-28.0,-230.05)],'Reception room of the à la carte restaurant, at the after staircase',ins=False)
    bay=[(27.8,-324.3),(28.6,-322.3),(30.0,-319.9),(30.65,-316.2),(30.0,-312.6),(28.6,-310.1),(27.8,-308.1)]
    D.room(1141,'RESTAURANT',[(-45.4,-338.4),(-10.1,-338.4),(-10.1,-327.2),(-9.05,-327.2),(-9.05,-332.2),(9.2,-332.2),(9.2,-327.3),(10.3,-327.3),(10.3,-338.35),(27.8,-338.35)]+bay+[(27.8,-296.7),(19.3,-296.7),(19.3,-296.3),(21.95,-296.3),(21.95,-291.05),(10.75,-291.05),(10.75,-294.2),(-45.55,-294.2)],'The à la carte restaurant',ins=False)
    D.room(1142,'CAFE',[(28.5,-338.7),(44.9,-338.7),(45.35,-318),(45.55,-300),(45.6,-254.4),(28.5,-254.4),(28.5,-308.0),(29.3,-309.7),(30.75,-312.3),(31.4,-316.2),(30.75,-320.2),(29.3,-322.7),(28.5,-324.4)],'Café Parisien',ins=False)
    D.room(1143,'CLOAK',[(22.55,-296.35),(27.8,-296.35),(27.8,-263.35),(22.35,-263.35),(22.35,-281.35),(21.1,-281.35),(21.1,-290.2),(22.55,-290.2)],'Way from the reception room to the restaurant, with a recess for coats and hats',ins=False)
    D.door(1140,1111,12.5,-230.0,4.4); D.door(1140,1111,-12.5,-230.0,4.4); D.door(1140,1142,28.1,-260.1,5.0); D.door(1143,1140,25.0,-263.2,5.2); D.door(1143,1142,28.15,-294.4,5.0); D.door(1143,1141,22.2,-293.8,4.6)
    L=lambda y:-(hull(y)-.6+H)
    D.room(1144,'RESTPANTRY',[(L(-293.7),-293.7),(X0,-293.7),(X0,-281.35),(L(-281.35),-281.35)],'Pantry of the restaurant'); D.door(1144,1141,-12.4,-293.8,4.6); D.door(1144,1145,-16.4,-281.35)
    P,_=union([(-28,X1,-274.95,-263.3),(-28,X0,-281.35,-263.3)]); G=[(L(-281.35),-281.35),(X0,-281.35),(X0,-274.95),(X1,-274.95),(X1,-263.3),(-38.1,-263.3),(-38.1,-269.2),(L(-269.2),-269.2)]
    D.room(1145,'RESTGALLEY',G,'Galley and scullery of the restaurant',holes=[[(-36.9,-281.15),(-36.9,-272.1),(-27.3,-272.1),(-27.3,-281.15)]]) if 0 else D.room(1145,'RESTGALLEY',[(L(-281.35),-281.35),(-36.9,-281.35),(-36.9,-272.1),(-27.3,-272.1),(-27.3,-281.35)]+G[1:],'Galley and scullery of the restaurant')
    D.rect(1146,'BAKERY',-36.9,-27.3,-281.35,-272.1,'Confectioner of the restaurant'); D.door(1146,1145,-29.2,-272.1); D.room(1147,'CHEFOFFICE',[(L(-269.2),-269.2),(-38.1,-269.2),(-38.1,-263.3),(L(-263.3),-263.3)],'Chef’s office'); D.door(1147,1145,-38.1,-267.6)
    D.room(1148,'BUTCHER',[(L(-263.3),-263.3),(-34.4,-263.3),(-34.4,-253.95),(L(-253.95),-253.95)],'Butcher’s larder of the restaurant'); D.rect(1149,'LARDER',-34.4,-28.25,-263.3,-253.95,'Fish larder of the restaurant'); D.door(1148,1145,-36.6,-263.3); D.door(1149,1145,-31.0,-263.3)
    C(1150,'CASING',X0,X1,-293.7,-281.35,'Casing over the turbine engine'); C(1151,'SPIRAL',X0,-4.2,-281.35,-274.95,'Spiral stairs for the engineers',(1145,X0,-277.0)); C(1152,'LIGHTAIR',-4.2,X1,-281.35,-278.3,'Light and air to the engineers’ rooms'); C(1153,'LIGHTAIR',-4.2,X1,-278.3,-274.95,'Light and air to the galley')
    C(1159,'LIGHTAIR',-7.6,7.8,-263.15,-260.0,'Light and air to the first and second class galley')
    C(1154,'STOREPASS',X1,13.9,-290.65,-275.15,'Service passage',(1141,12.1,-290.9)); C(1155,'CHEFOFFICE',13.9,20.9,-290.4,-284.4,'Restaurant manager’s office',(1154,13.9,-286.0)); D.room(1156,'WINEROOM',[(13.9,-284.4),(20.9,-284.4),(20.9,-281.3),(22.15,-281.3),(22.15,-275.15),(13.9,-275.15)],'Wine room'); D.door(1156,1154,13.9,-281.4)
    C(1157,'LARDERSMALL',X1,22.15,-275.15,-269.2,'Fruit and flowers',(1154,12.2,-275.15)); C(1158,'LARDER',X1,22.15,-269.2,-263.3,'Chef’s larder',(1145,X1,-265.6))
    # ---- open decks
    D.room(1172,'PROMB',[(-31.4,100.75),(-31.4,125.0),(31.4,125.0),(31.4,100.75),(lin(100.75),100.75),(lin(133.4),133.4),(-lin(133.4),133.4),(-lin(100.75),100.75)],'Open deck in front of the first class cabins'); [D.door(1110,1172,s*12.45,124.7,3.6) for s in(1,-1)]
    for i,o in((1170,0),(1171,1)): D.room(i,'PROMB',clip(D.old[o]['p'],lambda x,y:-339.3-y),'Second class promenade, B Deck',ins=False)
    m={0:1170,1:1171}
    for q in D.J['doors']:
        a,b=m.get(q['a'],q['a']),m.get(q['b'],q['b'])
        if q['y']<-339.5 and (a>999 or b>999) and all(i>999 or i in keep for i in(a,b)): D.door(a,b,q['x'],q['y'],q['w'],q['src'])
    D.door(1142,1171,36.4,-339.0)
    b_furniture(D); b_rest(D)
    return D
DECKS['B']=B
def b_rest(D):
    """windows, doors in the ship's side, furniture types and the source notes of B Deck"""
    cab,prom=(1.75,3.8,2.92),(2.58,3.7,3.08); W=lambda L,t:[[y,*t] for y in L]
    fore=[8.3,14.3,20.3,26.5,32.6,38.7,44.6,50.8,56.8,59.9,65.9,71.9,78.0,84.0,87.1,93.1]; mid=[-.2,-9.2,-18.2,-22.7,-27.4,-31.8,-36.5,-41.0,-45.4,-50.1,-54.6,-59.2,-63.7,-68.4,-73.0]
    aft=[-79.8,-85.7,-91.8,-97.8,-104.0,-110.0,-116.0,-122.1,-128.2,-134.2,-140.3,-146.4,-152.4,-158.5,-164.6,-170.7,-176.7,-182.8,-188.8,-194.8,-203.9,-210.1,-216.1,-222.2,-231.3,-240.4,-249.4]
    D.win={'P':W(fore,cab)+W(mid,prom)+W(aft,cab)+W([-261.6,-267.7,-277.0,-285.9,-288.9,-298.0,-301.0,-304.1,-313.1,-316.2,-319.2,-328.4,-331.3,-334.4],cab),
           'S':W(fore,cab)+W([y for y in mid if y!=-68.4],prom)+W(aft,cab)+W([-262.4,-266.9,-271.5,-276.0,-280.6,-285.3,-289.7,-294.2,-298.8,-303.4,-308.0,-312.5,-317.1,-321.6,-326.3,-330.9,-335.3],prom)}
    M=[]
    for s in(1,-1):
        M+=[[s*31.25,y,0,1,1.75,3.8,2.92,'side of the front block'] for y in(105.3,111.4,117.4)]+[[s*x,124.7,1,0,1.75,3.8,2.92,'front of the house'] for x in(26.3,18.1,6.3)]+[[s*39.7,100.6,1,0,1.75,3.8,2.92,'forward window of B-%d'%(17 if s>0 else 16)]]
        M+=[[s*31.5,y,0,1,1.96,3.3,3.42,'teak framed, from the suite to its promenade'] for y in(-73.7,-70.6,-52.4,-49.4,-43.4,-31.2)]+[[s*27.4,-13.1,0,1,2.17,2.5,4.5,'teak framed, between hall and lobby']]
    M+=[[28.15,y,0,1,2.17,2.5,4.5,'teak framed, passage to café'] for y in(-289.0,-282.9,-276.8,-270.9)]+[[28.15,-331.5,0,1,5.83,2.8,3.42,'brass framed, restaurant to café'],[31.0,-316.2,0,1,5.83,2.8,3.42,'brass framed, in the bow window'],[28.15,-301.4,0,1,5.83,2.8,3.42,'brass framed, restaurant to café']]
    D.x['more_windows']=M; D.x['window_key']='windows: y, width, sill above the deck, height (glass). more_windows: x, y, direction along the wall, width, sill, height, where'
    D.x['shell_doors']=[[k,y,w,t] for y,w,t in((-13.6,4.0,'gangway door in the entrance lobby'),(-4.4,4.0,'gangway door in the entrance lobby'),(-348.2,4.75,'second class gangway door'),(-357.4,4.75,'second class gangway door'),(-399.0,10.0,'folding gangway door in the bulwark'),(112.0,4.5,'door in the bulwark of the fore deck')) for k in 'PS']+[['S',-68.4,4.5,'gangway door in the starboard private promenade, no window here'],['S',-258.5,4.5,'gangway door in the café']]
    D.x['types']={
     'BI':'Single room on the passage, one of a block of three. s: the side its door is on (a, f). Going away from the passage wall: wardrobe .2-2.1, washstand 2.8-4.9, bed 5.8-11.8 all along the partition to the middle room; sofa .2-6.2 along the main passage wall; dressing table against the far wall, 1.4 ft from the passage corner.',
     'BM':'Single room in the middle of a block of three. The mirror image of BI about the partition between them: bed, washstand and wardrobe on it, sofa along the partition to the hull room, dressing table on the far wall. A 3 ft strip on the far side runs out to the ship’s side, with a window and a chest of drawers under it.',
     'BH':'Three berth room at the ship’s side. s: the side its door is on. Bed with a folding berth above it along the inner partition, the wardrobe between it and the door; third bed along the ship’s side; washstand with two basins on the door side, dressing table on the far wall, second wardrobe in the far corner at the ship’s side. In B-48 and B-49 washstand and dressing table change walls; B-16 and B-17 have a wide wardrobe and a second window looking forward.',
     'BK':'B-46, B-47: bed with berth above along the inner wall, wardrobe between it and the door, washstand with two basins on the after wall, dressing table on the door wall, third bed along the hull room’s partition.',
     'BL':'B-42, B-43: the same furniture as BK turned round, with its own wardrobe room inboard and a strip out to a window with a chest of drawers.',
     'BS':'Suite room at the ship’s side, 12 ft by 18, with a private passage 3 ft wide on its forward side. s: five letters, after or forward partition for the bed on the wardrobe wall, the sofa, the bed along the ship’s side, the washstand and the dressing table; - for none. The bed on the wardrobe wall is the wide one except in B-69, 70, 81 and 82, where the wide bed is along the ship’s side.',
     'BN':'Inside room behind a suite room: bed along the main passage, wardrobe at its foot by the door, dressing table on the after wall, sofa along the wardrobe room, washstand forward of the sofa.',
     'BP1':'Sitting room of a parlour suite: fireplace in the middle of the forward wall, round table with four chairs, settee in the outer forward corner, writing table across the outer after corner, sideboards on the after and passage walls, easy chairs in the corners.','BP2':'Forward bedroom of a parlour suite: wide bed along the outer wall against the sitting room, second bed along the passage wall, dressing table and wardrobe room aft.','BP3':'After bedroom of a parlour suite: wide bed along the passage wall, second bed along the outer wall, settee and dressing table on the after wall, washstand forward.',
     'BF1':'B-9, B-10: bed inboard, sofa along the outer wall, dressing table forward.','BF2':'B-7, B-8: bed along the passage wall, sofa on the partition to the next room, strip with drawers to a side window.','BF3':'B-5, B-6: bed with berth above in the forward inner corner, sofa and dressing table along the outer wall.','BF4':'B-3, B-4: bed along the outer partition, dressing table and washstand along the passage wall.','BF5':'B-1, B-2: two beds, one on the middle partition and one by the passage.',
     'BA1':'B-93, B-94','BA2':'B-95, B-96: bed inboard, second bed along the ship’s side, washstand with two basins on one partition, dressing table on the other.','BA3':'B-97, B-98: three berths; wardrobes and drawers along the inner wall by the door.','BC1':'B-50, inside single.','BC3':'B-99 to B-102, inside, three berths: bed with berth above on the centre partition, third bed along the passage wall.'}
    sd=dict(zip((57,59,63,65,69,71,75,77,81,83,87,89),'aaaff aaaf- aaaff aaaff a-afa aaaff aaaff afaaf a-faf afaaa afafa afaaa'.split()))
    for n,v in sd.items():
        for k in(n,n+1): D.cab[1000+k]['s']=v
    D.notes=['B Deck is redrawn from the front of the house to the second class entrance. The 1911 plate shows an open first class promenade outside the cabins; Titanic had none. (DEC11; BOT; TITANIC-DIFFERENCES.md, B Deck 1 to 12)',
     'Hull cabins, inside cabins, bathrooms, wardrobe rooms, numbers and beds: DEC11, checked wall by wall against BEV-B; the two agree within about half a foot.',
     'There is no B-13. Odd numbers are to starboard, even to port. (DEC11)',
     'Suites B-51, 53, 55 and B-52, 54, 56 with private promenades. The promenade door to the entrance lobby, the sitting room door and the door between the bedrooms and the sitting room are drawn on DEC11.',
     'Expansion joints at y 28 to 31 and -203 to -199: narrow closed spaces out to the ship’s side, with a door from the passage (BEV-B; blank on DEC11).',
     'Galley, pantries and larders of the restaurant are blank on DEC11 apart from the main walls. Their division here follows BEV-B, which marks galley, pantry, scullery and wine room as an informed guess. Grade S to G.',
     'Restaurant carried out to the port side, reception room round the after staircase, café on the starboard side (BOT; DEC11, which still calls the café space a promenade).',
     'Hull windows: counted on BEV-B and matched to its lists: 27 cabin windows each side aft, 46 for the fore part with the front of the house, 15 to port and 14 to starboard for promenades and lobbies, 17 in the café. The whole port row, single, pair and wide windows in the same order from the front of the house to the last suite, was compared with a photograph of Titanic leaving Southampton on 10 April 1912 (O).',
     'Window sills are measured off the same photograph, 3.8 ft for the cabins with the head at about 6.7 ft (O, give or take .3 ft); inner windows are guessed (G).',
     'Between the lobby and the hall there is one large window between the two pairs of doors, each side (DEC11, BEV-B).',
     'The passages to the fore part and to the after part are closed by double swing doors covered in green baize (BEV-B), at y 21.9, -28.5 and about -226; DEC11 draws the after pair at y -231.',
     'Steps from the fore deck up to A Deck: |x| 31.4 to 34.4, y 106.7 to 112.5, foot aft of the head as drawn on BEV-B. Not a room here.',
     'The second class house aft of y -339 stays as traced. The after end of the 1911 plate reads 1 to 2.5 ft further aft than BEV-B there; left alone so that it stays in line with the decks below.',
     'furn gives each cabin’s furniture in ship feet: what, x from, x to, y from, y to, and the side its back is on (a aft, f forward, p port, s starboard). Read off BEV-B and compared with DEC11. Port is drawn as the mirror image of starboard; small stands and chairs can differ.']
# furniture of the B Deck cabins as drawn on both plans: what, x from, x to, y from, y to. Starboard; port is its mirror image
KINDS={'bed1':'bed, first berth','bed3':'bed, third berth (or second bed)','bed12':'bed with a folding berth above it','sofa':'straight sofa','settee':'settee with back and arms','chaise':'sofa with one raised end','table':'small table','round':'round table','dt':'dressing table with mirror','basin1':'washstand with one basin','basin2':'washstand with two basins','w':'wardrobe','d':'chest of drawers','chair':'chair','heater':'electric heater on the wall','sb':'sideboard','wt':'corner writing table','fire':'fireplace','stand':'night table'}
BF={57:"bed1 27.8 32 -90 -83.9;chaise 35.9 41.4 -90.1 -87.9;table 37.3 39.4 -87.2 -85.8;chair 37.6 39 -85.4 -84.2;bed3 43.1 45.6 -89.6 -83.5;chair 42.7 44 -82 -80.7;chair 33.6 35 -80 -78.9;basin1 36 38.5 -80.2 -78.5;dt 38.6 41.8 -80.2 -78.4;heater 45 45.5 -81.9 -80.8",
59:"bed1 27.8 32 -102.2 -96.2;chaise 36 41.4 -102.2 -100;table 37.6 39.5 -99.2 -97.9;chair 37.9 39.3 -97.4 -96.2;bed3 43.1 45.6 -101.7 -95.6;chair 42.9 44.2 -94.5 -93.3;basin2 35.4 42.2 -92.1 -90.5;heater 44.8 45.4 -92.4 -91.3",
63:"bed1 28 32.1 -114.4 -108.3;chaise 36 41.4 -114.4 -112.2;table 37.3 40.2 -111.7 -110;chair 38 39.4 -109.6 -108.4;bed3 43.1 45.6 -113.9 -107.8;chair 44 45.3 -106.5 -105.3;chair 34.8 36.2 -104.1 -102.9;basin1 36.7 39.2 -104.3 -102.7;dt 39.3 42.4 -104.3 -102.6;heater 44.9 45.4 -104.4 -103.3",
65:"bed1 28.1 32.3 -126.2 -120.1;settee 35.4 41.2 -126.5 -124.4;table 36.7 39.6 -123.9 -122.2;bed3 43.1 45.6 -126 -119.9;chair 42.4 43.7 -118.8 -117.5;dt 41.8 45 -116.5 -114.8;basin2 35.4 40.2 -116.5 -114.9;heater 45 45.6 -118.6 -117.4",
69:"bed3 28 30.6 -138.5 -132.3;dt 35.4 38.6 -138.7 -136.8;chair 36.4 37.7 -136.4 -135.2;stand 39.5 40.4 -138.6 -137.7;bed1 41.6 45.7 -138.3 -132.2;basin1 36.5 39.1 -128.5 -126.9;heater 45 45.5 -129.8 -128.7",
71:"bed1 28 32.2 -150.6 -144.4;settee 35.5 41.3 -150.7 -148.6;table 36.8 39.6 -148.1 -146.4;bed3 43.1 45.6 -150.2 -144.1;chair 42.6 43.9 -143.1 -141.9;dt 42.1 45.2 -140.8 -139;basin2 35.4 40.2 -140.7 -139.1;heater 45 45.6 -142.9 -141.8",
75:"bed1 28 32.2 -162.6 -156.4;settee 35.3 41.1 -162.7 -160.6;table 36.6 39.4 -160.2 -158.4;bed3 43.1 45.7 -162.7 -156.6;dt 35.3 38.4 -153 -151.2;chair 36.2 37.5 -154.7 -153.4;basin1 38.7 41.3 -153 -151.2;heater 45.1 45.6 -155 -153.8",
77:"bed1 28 32.2 -174.8 -168.7;basin2 35.2 40.1 -175 -173.4;bed3 43.1 45.7 -175.1 -169;settee 35.3 41.1 -165.5 -163.3;table 36.5 39.4 -167.7 -165.9;chair 43.4 44.7 -166.6 -165.3;dt 42.6 45.6 -165 -163.2;heater 45.1 45.6 -168 -166.9",
81:"bed3 28 30.6 -186.9 -180.8;basin1 35.4 38.4 -187.1 -185.5;round 42 44.8 -186.4 -183.5;bed1 41.6 45.8 -181.5 -175.4;dt 36 39.2 -177.2 -175.4;chair 37.2 38.5 -178.8 -177.6;stand 39.6 40.9 -177 -175.6;heater 45.1 45.7 -183.4 -182.3",
83:"bed1 28 32.2 -198.8 -192.6;basin2 33.3 38.2 -199 -197.3;dt 39.4 42.6 -199 -197.2;chair 40.5 41.8 -196.8 -195.6;bed3 43.1 45.7 -198.8 -192.7;settee 38.7 44.5 -189.7 -187.6;table 39 41.9 -191.9 -190.1;heater 44.9 45.4 -192 -190.8",
87:"bed1 28 32.2 -214.4 -208.2;dt 35.9 39.1 -214.5 -212.6;chair 36.8 38.1 -212.3 -211;bed3 43 45.6 -213.5 -207.4;basin1 35.5 37.8 -204.9 -203;settee 39.5 44.5 -205.1 -203;table 39.2 42.1 -207.3 -205.5;heater 44.8 45.4 -206.6 -205.4",
89:"bed1 28 32.2 -226.4 -220.2;basin2 33.5 38.4 -226.5 -224.8;dt 38.7 41.9 -226.5 -224.7;chair 39.9 41.2 -224.4 -223.1;bed3 43 45.6 -225.9 -219.8;settee 39.4 44.3 -217.1 -214.9;table 38.8 41.8 -219.1 -217.2;heater 44.7 45.3 -219.1 -217.9",
93:"bed1 32.2 34.8 -235.7 -229.5;bed3 43 45.6 -233 -226.9;basin2 37 41.9 -228.5 -226.9;dt 38.3 41.5 -235.8 -234;w 43.2 45.6 -235.7 -233.7;heater 35.7 36.9 -235.5 -234.9",
95:"bed1 33 35.6 -244.7 -238.6;bed3 43 45.6 -242.3 -236.1;basin2 37.3 42.2 -244.8 -243.1;dt 38.3 41.5 -237.9 -236.1;w 43.2 45.5 -244.6 -242.7;heater 35.8 36.9 -236.8 -236.2",
97:"bed12 28.6 31.2 -253.1 -246.9;d 28.4 29.9 -246.1 -243;w 28.4 29.9 -243 -241.1;w 28.4 29.9 -241.1 -239.2;dt 32.3 35.5 -253.5 -251.6;chair 33.3 34.6 -251.3 -250;basin2 35.2 40.2 -246.8 -245.1;bed3 43 45.6 -251.3 -245.2;w 43.3 45.5 -253.4 -251.5;heater 38.1 39.2 -253.3 -252.7",
51:"round 21.2 25.2 -38.7 -34.7;chair 19.6 20.9 -37.4 -36.1;chair 25.5 26.8 -37.4 -36.1;chair 22.6 23.9 -40.3 -39;chair 22.6 23.9 -34.6 -33.3;sb 15.1 16.4 -35.9 -32.5;sb 21.5 25 -44.8 -43;fire 20.5 25.2 -30.5 -29;chair 18.6 19.9 -30.7 -29.5;chair 25.5 26.8 -30.7 -29.5;settee 28.8 30.8 -35.1 -29.6;wt 28.5 31.1 -44.9 -42.5;chair 15.6 16.9 -44 -42.7;chair 15.6 16.9 -31.3 -30;chair 27.8 29.1 -42.8 -41.5;heater 17.4 18.5 -44.6 -44;heater 26.3 27.4 -44.6 -44",
53:"bed3 15.1 17.8 -56.8 -50.6;dt 19 22.2 -56.8 -54.9;chair 19.9 21.2 -54.4 -53.2;bed1 26.9 31.1 -51.2 -45;stand 25.2 26.2 -46.1 -45;basin1 22.1 24.7 -46.8 -45;heater 30.3 30.9 -56 -54.9",
55:"bed1 15.1 19.3 -78 -71.8;dt 19.8 23 -78 -76.1;settee 23.4 28 -77.4 -75.6;bed3 28.4 31.1 -77.5 -71.3;basin1 21.2 23.7 -67.9 -66.1;heater 30.3 30.9 -68.7 -67.5",
47:"bed12 19.2 21.8 4.2 10.3;w 19.2 21.2 10.7 12.7;basin2 22.4 26.6 3.9 5.4;dt 25.2 28.3 10.8 12.7;chair 26.1 27.3 9.1 10.3;bed3 29.4 31.9 6.4 12.5;w 29.8 31.9 3.9 5.9;heater 27.4 28.4 4 4.5",
43:"bed12 19.2 21.8 16.1 22.3;dt 25.2 28.3 16.1 17.9;chair 26 27.2 18.4 19.6;bed3 29.2 31.9 16.1 22.3;basin2 23.8 28 26.4 28;d 43.3 45.3 25 28;heater 31.3 31.9 23.2 24.2",
50:"bed1 3.2 5.8 35.4 41.6;dt 3.1 4.8 31.2 34.4;w 7.7 10 31.2 32.7;basin1 6.7 8.9 40 41.6;chair 8.6 9.8 37.7 38.9;heater 6 7 31.2 31.8",
1:"bed1 .2 2.8 115.1 121.3;dt .2 1.9 121.4 124.2;bed3 7.3 9.9 117.9 124.1;w .2 1.9 113.1 115;basin1 8.5 10 115.4 117.6;w 8.5 10 113.1 115.1;chair 4.3 5.4 122.5 123.7;heater 6.4 7.5 113 113.6",
3:"bed1 19.6 21.6 118.1 124.2;w 19.8 21.6 116.2 117.7;dt 15 16.5 118 120.9;basin1 15 16.5 121.7 124;heater 15.5 16.6 116.2 116.8",
5:"bed12 22 24.7 118 124.2;sofa 28.4 30.8 113.1 118.7;dt 28.8 30.5 119.2 122.1;w 28.8 30.5 122.4 124.2;basin1 25.7 27.9 113.1 114.7;heater 21.9 22.4 116.4 117.4",
7:"bed1 15 17.6 106.5 112.7;sofa 20.5 22.5 100.5 106.2;dt 18.3 21.5 110.9 112.7;d 28.9 30.9 109.9 112.9;w 15 16.5 100.5 102.6;basin1 15 16.6 103.4 105.6;heater 22 22.5 107.8 108.8",
9:"bed1 22.8 25.3 103.4 109.6;sofa 28.6 30.8 104 109.7;dt 25.5 28.4 108 109.7;basin1 29.2 30.8 101.1 103.3;w 22.8 24.4 100.5 102.5;heater 27.6 28.7 100.5 101"}
def backs(P,L):
    """adds the side (a f p s) that each piece turns its back to: the wall along its long side, or for a chair away from the table it belongs to"""
    W=[(P[i-1],P[i]) for i in range(len(P))]; T=[q for q in L if q[0] in('dt','wt','round','table','sb')]
    def wall(d,x0,x1,y0,y1):
        """distance from side d of the box to the wall that faces it"""
        b=99.; cx,cy=(x0+x1)/2,(y0+y1)/2
        for a,c in W:
            if d in'ps' and abs(a[0]-c[0])<.3*abs(a[1]-c[1]) and min(a[1],c[1])<cy<max(a[1],c[1]):
                v=(a[0]+c[0])/2
                if (v<cx)==(d=='p'): b=min(b,abs((x0-v) if d=='p' else (v-x1)))
            if d in'af' and abs(a[1]-c[1])<.3*abs(a[0]-c[0]) and min(a[0],c[0])<cx<max(a[0],c[0]):
                v=(a[1]+c[1])/2
                if (v<cy)==(d=='a'): b=min(b,abs((y0-v) if d=='a' else (v-y1)))
        return b
    for q in L:
        k,x0,x1,y0,y1=q; w,h=x1-x0,y1-y0; cx,cy=(x0+x1)/2,(y0+y1)/2
        if k=='chair':
            n=min(((max(t[1]-cx,0,cx-t[2])+max(t[3]-cy,0,cy-t[4]),t) for t in T),default=(9,None),key=lambda z:z[0]); z=min((wall(d,x0,x1,y0,y1),d) for d in'afps')
            if n[0]<1.7 and n[1]: t=n[1]; dx,dy=max(t[1]-cx,0)-max(cx-t[2],0),max(t[3]-cy,0)-max(cy-t[4],0); q.append(('p' if dx>0 else 's') if abs(dx)>abs(dy) else ('a' if dy>0 else 'f'))
            else: q.append(z[1])
        elif k in('round','table','stand'): q.append('')
        else: q.append(min((wall(d,x0,x1,y0,y1)+(0 if (h>w)==(d in'ps') or abs(h-w)<.12 else 1.2),d) for d in'afps')[1])
    return L
def b_furniture(D):
    """writes D.x['furn']: {room id: [[what, x0, x1, y0, y1], ...]}"""
    O={}
    def put(n,L):
        i=1000+n
        if i in D.new: O[str(i)]=backs(D.new[i]['p'],[[k]+[round(v,2)+0. for v in q] for k,*q in L])
    for n,t in BF.items():
        L=[(q.split()[0],*map(float,q.split()[1:])) for q in t.split(';')]
        if n==50: put(50,[(k,-b,-a,c,d) for k,a,b,c,d in L]); continue
        m={1:2,3:4,5:6,7:8,9:10}.get(n,n+1 if n>50 else n-1); put(n,L); put(m,[(k,-b,-a,c,d) for k,a,b,c,d in L])
    # inside cabins of the suite rooms: y from the after wall
    for n,y in((61,-102.5),(67,-126.75),(73,-150.95),(79,-175.2),(85,-199.3),(91,-226.7)):
        L=[(k,a,b,y+c,y+d) for k,a,b,c,d in(('bed1',15.1,17.7,.2,6.4),('w',15.1,17.2,6.9,8.8),('dt',18.2,21.4,.2,1.9),('sofa',21.9,24.1,.2,5.7),('basin1',22.4,24.1,6.2,8.3),('heater',20.2,21.2,8.5,9.1))]; put(n,L); put(n+1,[(k,-b,-a,c,d) for k,a,b,c,d in L])
    # three berth rooms in the middle
    for n,s,m,f in((99,1,-122.9,1),(100,-1,-122.9,1),(101,1,-97.1,-1),(102,-1,-97.1,-1)):
        put(n,[(k,*sorted((s*a+.05,s*b+.05)),*sorted((m+f*c,m+f*d))) for k,a,b,c,d in(('bed12',.2,2.7,.2,6.3),('bed3',7.3,9.8,.2,6.3),('dt',3.6,6.7,.2,2),('basin2',5.1,9.9,9.5,11.2),('w',.2,2.2,9.4,11.3),('chair',.6,1.8,7.6,8.8))])
    # the blocks of three: distances u from the passage wall
    for (i,m,h),(y,f),x,z,q in ((((37,36),(39,38),(41,40)),(43.1,-1),23.35,31.98,0),(((31,30),(33,32),(35,34)),(46.2,1),23.2,31.95,0),(((25,24),(27,26),(29,28)),(70.4,-1),23.2,31.9,.25),(((19,18),(21,20),(23,22)),(73.5,1),22.95,31.68,.4),(((11,12),(15,14),(17,16)),(97.7,-1),22.95,31.45,.7)):
        g=43.2+q*-1.
        for j,s in((0,1),(1,-1)):
            def tri(n,L): put(n,[(k,*sorted((s*a,s*b)),*sorted((y+f*c,y+f*d))) for k,a,b,c,d in L])
            tri(i[j],[('sofa',14.95,17.45,.15,6.2),('bed1',x-2.7,x-.2,5.8,11.8),('dt',16.2,19.3,10.1,11.8),('basin1',x-1.6,x-.2,2.8,4.9),('w',x-1.7,x-.2,.2,2.1),('heater',15,15.5,7.8,8.8)])
            tri(m[j],[('sofa',z-2.6,z-.1,.15,6.2),('bed1',x+.2,x+2.7,5.8,11.8),('dt',x+3.4,x+6.5,10.1,11.8),('basin1',x+.2,x+1.7,2.8,4.9),('w',x+.2,x+1.7,.2,2.1),('heater',z-.6,z-.1,6.8,7.8),('d',g,g+2,9.1,11.95)])
            if h[j]>17: tri(h[j],[('bed12',z+.2,z+2.75,2.7,8.8),('w',z+.2,z+2.2,.2,2.1),('basin2',37-q,41.3-q,.2,1.7),('dt',36-q,39.1-q,7.1,8.9),('chair',37-q,38.2-q,5.4,6.6),('bed3',42.4-q,45-q,.2,6.3),('w',42.9-q,44.9-q,6.9,8.9),('heater',41.6-q,42.1-q,.2,1.2)])
            else: tri(h[j],[('bed12',31.7,34.4,2.8,8.9),('basin2',35,39.2,7.5,9),('w',42.4,44.3,6,8.9),('dt',35.1,38.2,-2.5,-.7),('chair',35.9,37.1,-.3,.9),('bed3',41.5,44.1,-2.4,3.8),('heater',31.7,32.2,1,2)])
    for n,s in((49,1),(48,-1)): put(n,[(k,*sorted((s*a,s*b)),c,d) for k,a,b,c,d in(('bed12',32.2,34.8,4,10.2),('w',32.2,34.2,10.7,12.6),('basin2',35.3,39.5,3.95,5.4),('dt',38.1,41.3,10.9,12.65),('chair',39.1,40.3,9.1,10.3),('bed3',42.7,45.3,6.4,12.5),('w',43.3,45.3,3.95,5.9),('heater',40.4,41.5,4,4.5))])
    for n,s in((45,1),(44,-1)): put(n,[(k,*sorted((s*a,s*b)),c,d) for k,a,b,c,d in(('bed12',32.1,34.7,18.6,24.8),('w',32.1,34.2,16.15,18.1),('basin2',37.5,41.7,16.15,17.5),('dt',37.4,40.5,22.9,24.75),('chair',38.3,39.5,21.1,22.3),('bed3',42.6,45.2,18.3,24.5),('w',43.2,45.2,16.15,18.1),('heater',41,42,24.2,24.8))])
    D.x['furn']=O; D.x['furn_kinds']=KINDS
# ------------------------------------------------------------------ helpers shared by the other decks
def bb(P): return min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P)
def trunks(D,L,base):
    """the tracing cut each fan trunk in two at the centre line and called one half a fan room; it is one shaft"""
    for n,q in enumerate(L):
        a,b,c,d=bb([p for i in q for p in D.old[i]['p']]); D.remove(*q); D.room(base+n,'TRUNK',[(a,c),(b,c),(b,d),(a,d)],FANTR,ins=False)
def redo(D,i,k,name=None,old=None,**q):
    """a traced room that keeps its walls but was used for something else"""
    r=D.old[old or i-1000]; D.remove(r['id']); return D.room(i,k,r['p'],name,holes=r['holes'],ins=False,**q)
def mirror(P,s): return [(s*x,y) for x,y in P]
# ------------------------------------------------------------------ A Deck
def A():
    D=Deck('A'); D.remove(1,2,13,95,100,123)
    # ---- forward house. The hall belongs to the staircase; lift lobby and passages are ordinary rooms
    D.room(1001,'F-ENTFWD',[(-21.5,-28.2),(21.5,-28.2),(21.5,-21.85),(27.4,-21.85),(27.4,3.2),(-27.4,3.2),(-27.4,-21.85),(-21.5,-21.85)],'First class entrance, A Deck, round the Grand Staircase',holes=[[(-10.4,-12.2),(-10.4,2.95),(10.4,2.95),(10.4,-12.2)]],ins=False)
    D.room(1002,'F-ENTRANCE',[(-18.65,3.55),(-10.4,3.55),(-10.4,11.05),(10.4,11.05),(10.4,3.55),(18.95,3.55),(18.95,15.75),(14.75,15.75),(14.75,21.35),(10.0,21.35),(10.0,20.65),(-10.2,20.65),(-10.2,21.35),(-14.7,21.35),(-14.7,15.8),(-18.65,15.8)],'Lift lobby, A Deck',ins=False)
    S=[(14.75,21.7),(14.75,26.1),(13.9,26.6),(13.9,30.6),(14.7,31.2),(14.7,42.95),(28.55,42.95),(28.55,45.65),(14.7,45.65),(14.7,66.95),(28.25,66.95),(28.25,70.35),(14.95,70.35),(14.95,91.3),(27.75,91.3),(27.75,93.85),(14.95,93.85),(14.95,111.9),(10.45,111.9),(10.45,100.25)]
    P=[(-10.0,100.25),(-10.0,111.95),(-14.25,111.95),(-14.25,94.3),(-28.05,94.3),(-28.05,91.65),(-14.25,91.65),(-14.25,81.2),(-14.25,70.05),(-28.25,70.05),(-28.25,67.15),(-14.4,67.15),(-14.4,45.95),(-28.5,45.95),(-28.5,43.3),(-14.6,43.3),(-14.6,31.6),(-13.8,31.0),(-13.8,26.6),(-14.7,26.1),(-14.7,21.7),(-10.2,21.7),(-10.2,27.95),(10.0,27.95),(10.0,21.7)]
    D.room(1003,'F-CORR',S+P,'First class passages, A Deck',holes=[[(-10.2,30.6),(-10.2,97.5),(10.3,97.5),(10.3,30.6)]],ins=False)
    D.door(1002,1003,-12.4,21.5,4.4); D.door(1002,1003,12.4,21.5,4.4)
    D.door(1001,1002,-14.6,3.4,8.0); D.door(1001,1002,14.7,3.4,8.0)                               # the hall runs through on both sides of the lifts
    for s,i in((-1,1004),(1,1005)):
        D.room(i,'LOBBY',mirror([(19.1,13.3),(28.8,13.3),(28.8,15.75),(19.1,15.75)],s) if s>0 else mirror([(18.95,13.35),(28.6,13.35),(28.6,15.8),(18.95,15.8)],s),'Lobby of cabins A-31, 33 and 35' if s>0 else 'Lobby of cabins A-30, 32 and 34',ins=False); D.door(i,1002,s*18.95,14.5,2.2)
    # lockers at the outer ends of the cross passages and at the front of the long ones
    for i,k,x0,x1,y0,y1 in((1030,1004,-31.1,-28.95,13.35,15.8),(1031,1005,29.15,31.1,13.3,15.75),(1032,1003,-30.75,-28.85,43.3,45.95),(1033,1003,28.9,30.8,42.95,45.65),(1034,1003,10.45,14.95,112.25,114.3)): D.room(i,'LOCKER',[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'Locker at the end of the passage',ins=False); D.door(i,k,(x0+x1)/2 if i==1034 else (x0 if x0>0 else x1),y0 if i==1034 else (y0+y1)/2,2.1)
    for i in(119,120,121,124): D.drop.append([i,1]); a,b,c,d=bb(D.old[i]['p']); D.door(i,1003,a if a>0 else b,(c+d)/2,2.1); D.names[i]='Locker at the end of the passage'
    D.door(118,1003,-12.1,112.1,2.3); D.names[118]='Locker at the end of the passage'
    # doors of the cabins, all on to the cross passages (DEC11)
    n={v['n']:int(k) for k,v in json.load(open(PL+'cabins.json'))['A'].items()}
    for c,x in dict(zip('34 32 30 28 26 24 22 20 18 16 14 12 10 8 6 35 31 33 27 29 23 25 19 21 15 17 9 11 5 7'.split(),(-21.9,-25.35,-20.05,-25.65,-17.2,-25.65,-17.2,-25.9,-17.4,-25.75,-17.5,-26.05,-17.2,-25.8,-17.3,23.05,21.2,26.95,18.5,27.15,18.5,27.15,18.4,26.7,18.3,26.65,18.5,26.8,18.2,26.6))).items():
        r=D.old[n[c]]; a,b,c0,c1=bb(r['p']); f=c in('34','35','28','26','20','18','12','10','27','29','19','21','9','11'); D.door(n[c],(1004 if x<0 else 1005) if c in('34','32','30','35','31','33') else 1003,x,c1 if f else c0)
    D.door(n['3'],1003,15.0,105.8); D.door(n['4'],1003,-14.4,105.7); D.door(n['1'],1003,10.3,109.4); D.door(n['2'],1003,-9.8,109.3)
    for q in D.J['doors']:
        a,b=D.old[q['a']],D.old[q['b']]
        if q['src']=='guess' and a['k'] in('F1','F3') and b['k'] in('F1','F3','BR'): D.drop.append([q['a'],q['b']])
    # middle rooms (DEC11 shows their doors)
    D.drop+=[[72,63],[85,132],[77,132],[60,54],[67,3],[79,1],[88,4],[90,125],[83,0],[81,0],[28,0],[19,0],[67,71],[49,120],[50,120]]
    D.door(70,1003,-4.4,27.8,2.2); D.door(5001,1003,2.0,27.6,2.2); D.door(5002,1003,9.8,24.6,2.2); D.door(54,1003,-9.9,33.4); D.door(5003,1003,.4,30.8); D.door(132,1003,-3.0,97.3); D.door(85,1003,10.1,94.6); D.door(73,1003,-4.95,100.5,2.2); D.door(63,1003,1.9,100.4,2.2); D.door(72,1003,10.2,104.6)
    for s,i in((-1,81),(1,83)): D.door(i,0,s*24.7,-28.6); D.door(i,1001,s*21.7,-25.1); D.door(1001,0,s*27.9,-12.0)
    trunks(D,((60,64),(67,71),(77,78),(79,86),(88,89),(90,52)),1060)
    D.remove(113,116); D.room(1021,'F-STAIR',[(-34.5,94.3),(-31.65,94.3),(-31.65,112.6),(-34.5,112.6)],'Steps at the front corner of the house, up to the Boat Deck and down to B Deck, port',ins=False); D.room(1022,'F-STAIR',[(32.0,94.3),(35.2,94.3),(35.2,112.6),(32.0,112.6)],'Steps at the front corner of the house, up to the Boat Deck and down to B Deck, starboard',ins=False)
    # ---- passages aft: starboard to the reading room and lounge, port from the lounge to the after stairs
    D.room(1006,'F-CORR',[(11.0,-102.35),(15.85,-102.35),(15.85,-28.65),(11.0,-28.65)],'Passage from the Grand Staircase to the reading room and the lounge',ins=False); D.door(1001,1006,13.4,-28.4,3.4); D.door(1006,3,10.7,-83.1,3.0); D.door(1006,125,13.4,-102.6,3.4)
    D.room(1007,'F-CORR',[(-15.35,-230.1),(-10.4,-230.1),(-10.4,-162.6),(-15.35,-162.6)],'Passage from the lounge to the after staircase',ins=False); D.door(1007,0,-15.6,-195.4); D.door(1007,125,-12.9,-162.2,3.4)
    # ---- after entrance: the two bays of the 1911 plate became cabins A-36 and A-37
    D.room(1008,'F-ENTAFT',[(-27.6,-262.2),(-7.6,-262.2),(-7.6,-259.9),(7.6,-259.9),(7.6,-262.2),(27.6,-262.2),(27.6,-247.4),(20.3,-247.4),(20.3,-230.6),(10.35,-230.6),(10.35,-238.8),(10.35,-251.0),(9.5,-252.6),(7.5,-253.7),(-7.6,-253.7),(-9.4,-252.6),(-10.2,-251.4),(-10.2,-230.6),(-20.3,-230.6),(-20.3,-247.4),(-27.6,-247.4)],'After entrance, A Deck, round the after staircase',ins=False)
    D.door(1007,1008,-12.9,-230.3,4.7); D.door(1008,0,-28.0,-255.8); D.door(1008,0,28.0,-255.8)
    F=[('basin1',29.9,31.9,-246.55,-244.6),('bed3',29.5,31.95,-243.6,-237.6),('dt',22.6,25.4,-246.6,-245.0),('bed1' ,20.75,23.2,-246.6,-240.6),('chair',26.5,27.8,-246.3,-245.0),('w',26.4,28.7,-239.2,-237.55),('heater',28.9,29.5,-246.6,-245.6)]; B_=[('tub',29.5,31.95,-236.8,-231.0),('basin1',23.2,24.8,-232.0,-230.5)]; O={}
    for s,c in((-1,36),(1,37)):
        m=lambda x0,x1,y0,y1:[(s*x0,y0),(s*x1,y0),(s*x1,y1),(s*x0,y1)]
        D.room(1000+c,'F3',m(20.65,32.05,-246.7,-237.4),'Stateroom A-36, Thomas Andrews’s cabin' if c==36 else 'Stateroom A-37',n=str(c),t='AN',ins=False); D.room(1200+c,'BATHWC',m(23.05,32.05,-237.05,-230.4),'Private bathroom of A-%d'%c,ins=False); D.room(1400+c,'LOBBY',m(20.65,22.7,-237.05,-230.4),'Entrance lobby of A-%d'%c,ins=False)
        D.door(1400+c,1008,s*20.5,-232.0,2.3); D.door(1400+c,1000+c,s*21.7,-237.2,1.95); D.door(1200+c,1400+c,s*22.9,-234.3,2.2)
        for i,L in((1000+c,F),(1200+c,B_)): O[str(i)]=backs(D.new[i]['p'],[['bed12' if k=='bed1' and c==37 else k,*sorted((round(s*a,2),round(s*b,2))),y0,y1] for k,a,b,y0,y1 in L])
    D.x['furn']=O; D.x['furn_kinds']={**KINDS,'tub':'bath'}
    # ---- small rooms on the starboard side by the after stairs, and by the lounge
    D.room(1010,'CLOAK',[(10.55,-228.95),(20.4,-228.95),(20.4,-221.3),(10.55,-221.3)],'Cloak room by the after staircase',ins=False); D.door(1010,0,20.6,-225.6)
    D.room(1011,'LOCKER',[(10.55,-220.95),(20.4,-220.95),(20.4,-215.4),(10.55,-215.4)],'Shelved store behind the cloak room',ins=False); D.door(1011,1010,18.6,-221.1,2.2,'guess')
    D.room(1012,'TANKROOM',[(10.55,-215.05),(20.4,-215.05),(20.4,-205.7),(10.55,-205.7)],'Tank room',ins=False)
    redo(D,1013,'CLOAK','Starboard cloak room by the lounge',old=28); D.door(1013,0,26.2,-174.7); D.door(19,0,-23.4,-175.0)
    D.room(1023,'F-STAIR',[(-19.25,-174.7),(-16.6,-174.7),(-16.6,-167.6),(-19.25,-167.6)],'Steps up to the Boat Deck, behind a door from the promenade, port',ins=False); D.room(1024,'F-STAIR',[(21.0,-174.4),(23.9,-174.4),(23.9,-167.0),(21.0,-167.0)],'Steps up to the Boat Deck, behind a door from the promenade, starboard',ins=False); D.door(1023,0,-17.9,-175.0); D.door(1024,0,22.4,-174.8)
    redo(D,1014,'F-PANTRY','Lounge pantry',old=4); redo(D,1015,'BAR','Lounge bar',old=20); redo(D,1016,'LOBBY','Lobby between the lounge and its bar',old=51)
    D.door(1014,1015,14.8,-181.1); D.door(1015,1016,15.7,-169.5); D.door(1014,0,20.8,-195.0); D.door(1014,1007,-10.1,-195.7); D.door(1016,125,16.0,-162.1)
    D.names[19]='Port cloak room by the lounge'; D.names[54]='Stewardess'; D.names[132]='Gentlemen’s lavatory'; D.names[5003]='Ladies’ lavatory'; D.names[85]='Service room'; D.names[72]='Stewards’ pantry'
    # ---- windows. The list by sides is the screen at the ship's side; the rest are windows of the deck house
    k=[90.0-4.538*i for i in range(43) if i!=13]; D.win={q:[[round(y,1),2.58,3.8,3.08] for y in k] for q in'PS'}
    M=[]; cab=(1.83,3.0,3.58); hall=(2.5,2.0,5.33)
    def on(i,s,y,x=None,w=cab,t='brass framed'):
        a,b,c,d=bb(D.get(i)['p']); y=min(max(y,c+w[0]/2+.15),d-w[0]/2-.15); M.append([round(s*(max(abs(a),abs(b))+.2) if x is None else x,2),round(y,2),0,1,*w,t])
    for s,L in((-1,'34 9.2;32 18.5;32 24.5;28 34.7;28 41.3;24 47.2;24 52.5;20 59.3;20 65.1;16 71.2;16 77.4;12 83.5;12 89;8 98.1'),(1,'35 9.5;33 18.2;33 24.8;29 35.2;29 41.7;25 47.9;25 53.3;21 59.8;21 65.3;17 71.5;17 77.9;11 83.6;11 89.6;7 99')):
        for q in L.split(';'): c,y=q.split(); on(n[c],s,float(y),t='brass framed, A-'+c)
        M+=[[s*31.3,y,0,1,*cab,'brass framed, in the locker at the end of a cross passage'] for y in(14.55,44.4,68.6,92.8)]
        M+=[[s*x,114.5,1,0,*cab,'front of the house, '+t] for x,t in((25.7,'A-%d'%(3 if s>0 else 4)),(19.3,'A-%d'%(3 if s>0 else 4)),(12.2,'in the locker at the end of the passage'),(4.3,'A-%d'%(1 if s>0 else 2)))]
        M+=[[s*27.7,y,0,1,*hall,'teak framed, entrance hall'] for y in(-23.6,-17.3,-6.0,0.)]
        M+=[[s*32.3,y,0,1,*hall,'teak framed, %s of A-%d'%(t,36 if s<0 else 37)] for y,t in((-243.6,'bedroom'),(-234.6,'bathroom'))]+[[s*21.7,-230.3,1,0,1.6,2.0,5.33,'teak framed, lobby of A-%d'%(36 if s<0 else 37)]]
    M+=[[16.05,y,0,1,*hall,'teak framed, passage to the lounge'] for y in(-96.2,-87.7,-78.7,-70.0,-61.3,-53.0,-43.9,-35.2)]+[[-15.55,y,0,1,*hall,'teak framed, passage to the after stairs'] for y in(-221.3,-212.5,-203.9,-188.9,-180.2)]
    D.x['more_windows']=M; D.x['window_key']='windows: the screen at the ship’s side: y, width, sill above the deck, height of the glass. more_windows: windows of the deck house: x, y, direction along the wall, width, sill, height, where'
    D.x['screen']=dict(what='Steel screen in line with the ship’s side that closes the forward part of the promenade. Titanic only.',after_end_y=-103.3,after_curve_to_rail_y=-109.5,forward_corner_y=92.7,forward_curve_to_rail_y=98.6,expansion_joint_y=31.0,windows='42 each side: 13 forward of the joint, 29 aft of it, 4.54 ft apart',
        weather_wall=[[[46,91.5],[39.8,94.8],[31,95.5]],[[-46,91.5],[-39.8,94.8],[-31,95.5]]],weather_wall_door='sliding door at |x| 35 to 38',weather_wall_window='one teak framed window, 3 ft by 3 ft 1 in, in the slanting part',outside_stairs='|x| 30.2 to 33.5, y 94.7 to 112.3: flights up to the Boat Deck and down to B Deck at the front corners of the house')
    D.x['revolving_doors']=[[13.4,-47.9,2.5,'starboard passage, between the entrance and the reading room door'],[-12.9,-184.7,2.5,'port passage, just aft of the lounge']]
    D.x['types']={'AN':'A-36 and A-37, three berths. Door from the lobby in the inner forward corner. First berth along the inner wall (in A-37 with a folding berth above it, seen in Father Browne’s photograph), third berth along the outer wall under the window, dressing table on the after wall between them, washstand in the outer after corner, wardrobe against the bathroom.'}
    D.notes=['Forward screen: Titanic’s promenade was closed with windows from the front of the house to y -103; the 1911 plate shows it open all along. Window places measured on Beveridge’s coloured plan (S), number and the gap at the joint counted on a photograph of 10 April 1912 (O), length 192 ft in the British inquiry’s description (P).',
     'The 1911 plate is wrong for Titanic from y 92.7 forward: a weather wall slants in from the ship’s side to the corner of the house (S, O).',
     'A-36 and A-37 fill the two window bays of the after entrance hall (S; A-36 was given to Thomas Andrews; Father Browne photographed A-37 (O)). DEC11 still shows the bays open.',
     'The hall door into the little lobby of each cabin is drawn at y -232, not -238.',
     'Photographers’ dark room became the starboard cloak room; a second cloak room, a shelved store and the tank room fill the blank room beside the engine casing (DEC11 shows both cloak rooms; division of the rest S).',
     'Doors of cabins, baths, lavatories and pantries are where DEC11 leaves gaps in the walls. DEC11 runs up to 6 ft forward of the plate aft of the lounge; corrected against the casing and the lounge walls.',
     'Door from the port passage to the promenade at y -195.4: the 1911 plate and Beveridge’s plan agree; DEC11 has it 3.5 ft further aft with a window in its place.',
     'Both cloak rooms by the lounge keep the steps to the Boat Deck beside them (1911 plate, BEV). BEV draws a line about 3 ft in from the outer and forward walls of the port one: a counter with the cloaks behind it.',
     'Lockers with a door at the outer end of every cross passage and at the front of both long passages: the 1911 plate and Beveridge’s plan agree; DEC11 leaves them out. The end windows are inside them.',
     'Swing doors covered in baize close both long passages just ahead of the lift lobby, y 21.5 (BEV; the 1911 plate draws a dashed line there).',
     'Revolving doors in the two long passages: on Beveridge’s plan only (S).',
     'Windows of the deck house: DEC11 for the places. Hall, passage and A-36/A-37 windows 64 by 30 in, teak framed, from the key of the coloured plan (S). The cabin windows are brass framed; their size is barely legible there, about 3 ft 6 in high, and is taken as the 22 in by 3 ft 7 in of the officers’ house (S to G). Sills are guessed (G).',
     'Fan trunks were traced as two rooms each; they are shafts and have no floor.']
    return D
DECKS['A']=A
# ------------------------------------------------------------------ furniture written from two walls of a room
OPP=dict(a='f',f='a',p='s',s='p')
def lay(D,i,U,V,spec):
    """furniture of room i. u runs towards side U from the opposite wall, v towards side V; 'r2.5' means 2.5 ft short of the far wall. Item: what u0 u1 v0 v1 back, back = l (wall at u 0), r (far wall in u), n (wall at v 0), o (far wall in v)"""
    a,b,c,d=bb(D.get(i)['p']); out=[]; ext=lambda q:(b-a) if q in 'ps' else (d-c)
    def at(q,t): return dict(s=a+t,p=b-t,f=c+t,a=d-t)[q]
    for it in spec.split(';'):
        if not it.strip(): continue
        w,*n,k=it.split(); n=[(ext(U if j<2 else V)-float(t[1:])) if t[0]=='r' else float(t) for j,t in enumerate(n)]
        P=sorted([at(U,n[0]),at(U,n[1])]); Q=sorted([at(V,n[2]),at(V,n[3])]); X,Y=(P,Q) if U in 'ps' else (Q,P)
        out.append([w,round(X[0],2),round(X[1],2),round(Y[0],2),round(Y[1],2),dict(l=OPP[U],r=U,n=OPP[V],o=V)[k]])
    D.x.setdefault('furn',{})[str(i)]=out
# ------------------------------------------------------------------ C Deck
# first class cabins against the ship's side, read cabin by cabin on DEC11 (u from the after wall, v from the passage wall); beds are given their real length
CH={102:"bed1 0 6.6 0 4.1 n;sofa 0 2.3 5.2 11.4 l;table 2.6 4.4 7.4 10.4 l;chair 3.9 5.5 5.7 7.3 n;basin1 r1.7 r0 5.6 8.2 r;dt r1.6 r0 9.5 12.9 r;bed3 r6.6 r0 r3 r0 o;w 0 1.8 r4 r1.6 l",
100:"bed1 r6.6 r0 0 4.1 n;sofa r2.3 r0 6.3 12.3 r;table r5.4 r3.4 8.8 12 r;chair r5.9 r4.3 7.0 8.6 n;basin1 0 1.7 5.7 8.3 l;dt 0 1.6 9.7 13.1 l;bed3 0 6.6 r3 r0 o;w r1.8 r0 r3.4 r1.4 r",
98:"bed1 0 6.6 0 4.1 n;sofa 0 2.3 6.4 12.4 l;table 3 5 8.8 12 l;chair 3.6 5.2 6.7 8.4 n;basin1 r1.7 r0 6.2 8.8 r;dt r1.6 r0 9.7 13.1 r;bed3 r6.6 r0 r3 r0 o;w 0 1.8 r3.6 r1.6 l;d 0 1.5 r1.6 r.1 l",
96:"bed1 r6.6 r0 0 4.1 n;sofa r2.3 r0 6.4 12.4 r;table r5.3 r3.3 8.7 11.9 r;chair r6 r4.3 6.9 8.5 n;dt 0 1.6 5.5 8.9 l;basin1 0 1.7 9 11.6 l;bed3 0 6.6 r3 r0 o;w r1.8 r0 r4 r1.8 r;d r1.5 r0 r1.8 r.1 r",
94:"bed1 r6.6 r0 0 4.1 n;sofa r2.3 r0 6.3 12.3 r;table r5.6 r3.6 8.8 12 r;chair r6.2 r4.4 6.7 8.4 n;basin2 0 1.8 5.5 9.8 l;dt 0 1.6 9.9 13.3 l;bed3 r6.6 r0 r3 r0 o;w 0 1.8 r3.2 r.9 l",
92:"bed1 0 6.6 0 4.1 n;sofa .1 2.4 6.6 12.7 l;table 3.1 5.1 9 12.1 l;chair 3.9 5.6 7.3 9 n;w r1.8 r0 2.9 5 r;d r1.6 r0 5.1 6.9 r;dt r1.6 r0 7.2 10.6 r;basin1 r1.7 r0 12.7 15.3 r;bed3 0 6.6 r3 r0 o",
90:"bed1 r6.6 r0 0 4.1 n;table r3.2 r1.2 5 6.5 n;dt 0 1.6 8 11.5 l;chair 1.8 3.4 9 10.6 r;w r1.8 r0 9.4 11.4 r;basin1 r1.7 r0 11.5 14.1 r;d r1.5 r0 14.2 16 r;bed3 0 6.6 r3 r0 o",
88:"bed1 0 6.6 0 4.1 n;table 1.2 3.2 5.2 6.8 n;dt r1.6 r0 8.8 12.2 r;chair r3.4 r1.8 9.7 11.3 l;w 0 1.8 9.4 11.4 l;basin1 0 1.7 11.5 14.1 l;d 0 1.5 14.2 16 l;bed3 r6.6 r0 r3 r0 o",
86:"bed1 r6.6 r0 0 4.2 n;table 5.5 8 4.9 6.5 n;dt 0 1.6 10 13.4 l;chair 1.8 3.4 10.9 12.5 r;w r1.8 r0 10.2 12.2 r;basin1 r1.7 r0 12.3 14.9 r;d r1.5 r0 15 16.8 r;bed3 0 6.6 r3 r0 o",
84:"bed1 r6.6 r0 .3 4.4 n;table r4.6 r2.3 5 6.6 n;dt r1.6 r0 10.1 13.5 r;chair r3.5 r1.9 10.9 12.5 l;w 0 1.8 4.4 6.6 l;d 0 1.5 9.3 11.8 l;basin2 0 1.8 12.1 16.3 l;bed3 r6.6 r0 r3 r0 o",
82:"bed1 0 6.6 .2 4.3 n;table .7 3.3 5.5 7.1 n;dt 0 1.6 10.2 13.6 l;chair 1.8 3.4 11.2 12.9 r;basin1 r1.7 r0 9 11.6 r;bed3 r6.6 r0 r3 r0 o",
80:"bed1 r6.6 r0 .2 4.3 n;sofa r2.3 r0 7.6 13.6 r;table r5.1 r3.1 9.2 12.4 r;chair r5.6 r3.8 7.2 8.8 n;dt 0 1.6 8.3 11.7 l;basin1 0 1.7 12 14.6 l;bed3 r6.6 r0 r3 r0 o",
78:"bed1 r6.6 r0 .2 4.3 n;sofa r2.3 r0 7.6 13.8 r;table r5.3 r3.3 9.4 12.6 r;chair r6.2 r4.4 7.5 9.1 n;basin2 0 1.8 6.8 11 l;w 0 1.8 11.1 13.3 l;d 0 1.6 r3 r.2 l;bed3 r6.6 r0 r3 r0 o",
76:"bed1 0 6.6 .2 4.3 n;sofa 0 2.3 7.6 13.8 l;table 3.4 5.4 9.4 12.6 l;chair 4.2 5.9 7.5 9.2 n;dt r1.6 r0 8.1 11.5 r;basin1 r1.7 r0 11.9 14.5 r;bed3 0 6.6 r3 r0 o",
74:"bed1 r6.6 r0 .2 4.3 n;bed3 r6.6 r0 7.2 10.2 n;sofa r2.3 r0 10.8 16.9 r;chair 4.8 6.4 10.8 12.4 n;round 5.2 7.4 12.8 15 n;w 0 1.8 8.9 10.9 l;d 0 1.6 11 12.9 l;basin1 0 1.7 13 15.6 l;dt 2.6 6 r1.6 r0 o;chair 3.4 5 r3.4 r1.8 n",
72:"bed1 r6.6 r0 .2 4.4 n;bed3 r6.6 r0 7.1 10.1 n;sofa r2.3 r0 10.7 17.2 r;chair 5.4 7.1 10.7 12.4 n;round 5.7 7.9 12.8 15 n;chair .2 1.8 2.7 4.3 r;basin1 0 1.7 8.6 11.2 l;w 0 1.8 11.3 14.5 l;basin1 0 1.7 14.6 17.2 l;dt 3.6 7 r1.6 r0 o;chair 4.4 6 r3.4 r1.8 n",
70:"bed1 0 6.6 .2 4.4 n;bed3 0 6.6 7.1 10.1 n;sofa 0 2.3 10.7 17.2 l;chair 3.6 5.3 10.8 12.5 n;round 2.9 5.1 13 15.2 n;w r1.8 r0 9 11 r;basin1 r1.7 r0 11.1 13.7 r;d r1.6 r0 13.8 15.6 r;dt 4.1 7.5 r1.6 r0 o;chair 5 6.6 r3.4 r1.8 n",
68:"bed1 r6.6 r0 .2 4.3 n;sofa r2.3 r0 7.9 14.1 r;table r5.1 r3.1 9.9 13.1 r;chair r5.8 r4 7.7 9.4 n;dt 0 1.6 8.3 11.7 l;basin1 0 1.7 11.9 14.5 l;bed3 r6.6 r0 r3 r0 o",
66:"bed1 0 6.6 .2 4.3 n;sofa 0 2.3 7.9 14.1 l;table 2.9 4.8 9.9 13 l;chair 3.3 4.9 7.7 9.3 n;dt r1.6 r0 8.4 11.8 r;basin1 r1.7 r0 12.2 14.8 r;bed3 0 6.6 r3 r0 o",
64:"bed1 r6.7 r0 .4 4.5 n;round r4.4 r2.3 5.2 7.1 n;dt 0 1.6 9.6 13 l;chair 1.9 3.5 10.5 12.1 r;basin1 r1.7 r0 11.2 13.8 r;bed3 0 6.6 r3 r0 o",
62:"sb 0 1.5 1.3 6.5 l;chair 5 6.8 .2 1.9 n;chair r3 r1.2 .8 2.6 n;fire r1.3 r0 6.9 11.9 r;chair r1.9 r.2 5 6.6 r;chair r1.9 r.2 12.1 13.7 r;round 3.7 7.3 7.9 11.5 n;chair 4.6 6.4 6 7.7 n;chair 4.6 6.4 11.7 13.4 o;chair 1.9 3.6 8.8 10.6 l;chair 7.4 9.1 8.8 10.6 r;sofa 0 2.3 11.2 17.4 l;wt r3.2 r0 r1.8 r0 o;settee 3 7.4 r1.6 r0 o",
93:"bed1 r6.6 r0 0 4.1 n;basin2 0 1.8 5.5 9.7 l;dt 0 1.6 9.8 13.2 l;sofa r2.3 r0 6 12 r;table r5.1 r3.1 8.2 11.2 r;chair r5.8 r4.1 6.5 8.1 n;bed3 0 6.6 r3 r0 o;w r1.8 r0 r4.2 r2 r;d r1.5 r0 r1.9 r.1 r",
91:"bed1 0 6.6 0 4.1 n;sofa 0 2.3 6.1 12.1 l;table 3.5 5.5 8.2 11.2 l;chair 4.5 6.2 6.4 8 n;basin1 r1.7 r0 6.2 8.8 r;dt r1.6 r0 9.8 13.2 r;bed3 r6.6 r0 r3 r0 o;w 0 1.8 r4 r1.9 l;d 0 1.5 r1.8 r.1 l",
89:"bed1 r6.6 r0 0 4.1 n;d 0 1.6 5.6 8.2 l;basin1 0 1.7 8.6 11.2 l;sofa r2.3 r0 6.9 13 r;table r4.6 r2.6 8.9 11.9 r;chair r5.7 r4 7 8.6 n;bed3 0 6.6 r3 r0 o;w r1.8 r0 r3.4 r1.1 r",
87:"bed1 r6.6 r0 0 4.1 n;basin2 0 1.8 6.6 10.8 l;dt 0 1.6 10.9 13.5 l;w 0 1.8 r2.6 r.4 l;sofa r2.3 r0 7 13.1 r;table r5 r3 9.1 12.1 r;chair r5.8 r4.1 7.3 8.9 n;bed3 r6.6 r0 r3 r0 o",
85:"bed1 0 6.6 0 4.1 n;sofa 0 2.3 7 13.1 l;table 3.3 5.3 9.2 12.2 l;chair 3.9 5.6 7.4 9 n;w r1.8 r0 2.9 5 r;d r1.5 r0 5.1 6.9 r;dt r1.6 r0 7 10.4 r;basin1 r1.7 r0 12.5 15.1 r;bed3 0 6.6 r3 r0 o",
83:"bed1 r6.6 r0 0 4.1 n;round r2.6 r.7 5.1 6.9 n;dt 0 1.6 9.4 12.8 l;chair 1.9 3.5 10.2 11.8 r;w r1.8 r0 9.4 11.4 r;basin1 r1.7 r0 11.7 14.3 r;d r1.5 r0 14.6 16.4 r;bed3 0 6.6 r3 r0 o",
81:"bed1 0 6.6 0 4.1 n;table 1.2 3.4 5.3 6.8 n;dt r1.6 r0 9 12.4 r;chair r3.5 r1.9 10 11.6 l;w 0 1.8 9.4 11.4 l;basin1 0 1.7 11.8 14.4 l;d 0 1.5 14.7 16.5 l;bed3 r6.6 r0 r3 r0 o",
79:"bed1 r6.6 r0 0 4.1 n;round r3 r1.1 4.8 6.7 n;dt 0 1.6 9.9 13.3 l;chair 1.9 3.5 10.8 12.4 r;w r1.8 r0 9.5 11.5 r;basin1 r1.7 r0 11.8 14.4 r;d r1.5 r0 14.7 16.5 r;bed3 0 6.6 r3 r0 o",
77:"bed1 r6.6 r0 0 4 n;round r3 r1 4.7 6.6 n;w 0 1.8 4.1 6.3 l;d 0 1.6 9.7 11.6 l;basin2 0 1.8 11.7 15.9 l;dt r1.6 r0 10 13.4 r;chair r3.7 r2 10.8 12.4 l;bed3 r6.6 r0 r3 r0 o",
75:"bed1 0 6.6 0 4 n;table .6 3.2 5.1 6.7 n;dt 0 1.6 10 13.4 l;chair 1.9 3.6 10.9 12.5 r;basin1 r1.7 r0 8.6 11.2 r;bed3 r6.6 r0 r3 r0 o",
73:"bed1 r6.6 r0 0 4 n;dt 0 1.6 7.9 11.3 l;basin1 0 1.7 11.4 14 l;sofa r2.3 r0 7.2 13.3 r;table r4.8 r2.8 9 12.2 r;chair r5.9 r4 7.3 9 n;bed3 r6.6 r0 r3 r0 o",
71:"bed1 r6.6 r0 0 4.1 n;basin2 0 1.8 6.9 11.1 l;dt 0 1.6 11.2 14.6 l;w 0 1.8 r2.8 r.6 l;sofa r2.3 r0 7.2 13.5 r;table r5 r3 9.4 12.6 r;chair r6.1 r4.2 7.6 9.4 n;bed3 r6.6 r0 r3 r0 o",
69:"bed1 0 6.6 0 4.1 n;sofa 0 2.3 7.2 13.5 l;table 3.6 5.6 9.4 12.6 l;chair 4 5.8 7.5 9.3 n;dt r1.6 r0 7.6 11 r;basin1 r1.7 r0 11.5 14.1 r;bed3 0 6.6 r3 r0 o",
67:"bed1 r6.6 r0 .2 4.3 n;bed3 r6.6 r0 7.2 10.2 n;sofa r2.3 r0 10.6 17 r;chair 4.8 6.5 10.7 12.4 n;round 5.5 7.7 12.7 14.9 n;w 0 1.8 8 10 l;basin1 0 1.7 10.1 12.7 l;d 0 1.6 12.8 15.2 l;dt 2 5.4 r1.6 r0 o;chair 2.9 4.5 r3.4 r1.8 n",
65:"bed1 r6.6 r0 .1 4.2 n;bed3 r6.6 r0 7.2 10.2 n;sofa r2.3 r0 10.6 17 r;chair 5.4 7 10.6 12.3 n;round 6.2 8.2 12.5 14.5 n;chair .3 1.9 3.6 5.2 r;basin1 0 1.7 7.8 10.4 l;w 0 1.8 10.5 13.6 l;basin1 0 1.7 13.7 16 l;d 0 3 r1.6 r0 o;dt 3.4 6.6 r1.6 r0 o;chair 4.3 5.9 r3.4 r1.8 n",
63:"bed1 0 6.6 .2 4.2 n;bed3 0 6.6 7.2 10.2 n;sofa 0 2.3 10.7 17.2 l;chair 4.2 5.9 10.8 12.4 n;round 3 5.2 12.5 14.7 n;w r1.8 r0 8.6 10.6 r;basin1 r1.7 r0 10.8 13.3 r;basin1 r1.7 r0 13.5 16 r;dt 4.6 8 r1.6 r0 o;chair 5.6 7.2 r3.4 r1.8 n",
61:"bed1 r6.6 r0 .3 4.4 n;dt 0 1.6 7.9 11.3 l;basin1 0 1.7 11.4 14 l;sofa r2.3 r0 7.6 13.7 r;table r4.9 r2.8 9.5 12.7 r;chair r6.2 r4.3 7.6 9.4 n;bed3 r6.6 r0 r3 r0 o",
59:"bed1 0 6.6 .3 4.4 n;sofa 0 2.3 7.6 13.8 l;table 3.1 5.1 9.5 12.7 l;chair 4 5.9 7.7 9.4 n;dt r1.6 r0 7.8 11.2 r;basin1 r1.7 r0 11.6 14.2 r;bed3 0 6.6 r3 r0 o",
57:"bed1 r6.7 r0 .3 4.4 n;round r2.8 r.9 5.2 7.1 n;dt 0 1.6 10.2 13.6 l;chair 1.9 3.6 11 12.7 r;basin1 r1.7 r0 10.7 13.3 r;bed3 r6.6 r0 r3 r0 o",
55:"settee 5.5 10.4 .1 2.4 n;sb 0 1.5 1.5 6.5 l;fire r1.3 r0 6.6 11.6 r;chair r1.9 r.2 4.8 6.4 r;chair r1.9 r.2 11.8 13.4 r;round 3.7 7.3 7.6 11.2 n;chair 4.6 6.4 5.7 7.4 n;chair 4.6 6.4 11.4 13.1 o;chair 1.9 3.6 8.5 10.3 l;chair 7.4 9.1 8.5 10.3 r;chair .4 2.2 11.4 13.2 l;chair .7 2.4 15.2 16.9 l;wt r3.2 r0 r1.8 r0 o;settee 3 7.2 r1.6 r0 o"}
CD={102:8.9,100:1.8,98:8.4,96:2.15,94:1.9,92:8.4,90:2.1,88:8.1,86:2.1,84:2.05,82:8.8,80:2.4,78:1.95,76:9.2,74:2.05,72:2.2,70:8.9,68:1.8,66:8.1,64:2.05,62:4.4,93:2,91:9.1,89:2.8,87:2.6,85:8.7,83:2.2,81:8.7,79:2.3,77:1.9,75:8.5,73:2.1,71:2.5,69:8.8,67:2.15,65:2.8,63:9.2,61:1.8,59:8.6,57:1.7,55:4.15,
148:8.7,146:2.6,144:9.3,142:5.25,140:7.5,138:2.9,136:2.8,134:7.5,132:2.6,130:7.8,128:2.8,126:7.8,112:2.7,110:7.1,108:2.8,106:7.6,104:2.6,127:2.7,125:7.6,123:2.7,121:7.3,119:2.8,117:2.85,115:8.6,101:7.8,99:2.95,97:1.65,95:2.75,103:6.95,105:6.6,107:1.2,114:1.2,124:7.3}
# doors between neighbouring cabins: port and starboard pairs with the distance from the passage wall (DEC11)
CC=[(102,100,4.4),(100,98,5.35),(96,94,5.15),(94,92,5.15),(90,88,7.7),(86,84,8.3),(84,82,8.75),(80,78,5.3),(78,76,5.5),(74,72,5.75),(72,70,5.5),(68,66,6.35),(64,62,9.4),(93,91,5.3),(89,87,5.6),(87,85,5.5),(83,81,8.5),(79,77,8.05),(77,75,8.3),(73,71,5.5),(71,69,5.2),(67,65,5.9),(65,63,5.7),(61,59,6.35),(57,55,9.1)]
# inner cabins: A = door at the after end of the passage wall, F = the same turned round
CI="w 0 1.8 .2 2.4 l;bed12 r6.5 r0 0 2.7 n;basin2 0 1.8 4.4 8.6 l;table 5 6.8 4.8 8 r;sofa r2.3 r0 3.6 9.5 r;bed3 r6.6 r0 r3 r0 o;dt .1 3.5 r1.6 r0 o"
CN={97:('f',"bed1 r7.1 r.4 0 3.1 n;dt 0 1.6 4.5 7.9 l;basin2 r1.8 r0 4 8.2 r;chair 4 5.7 7.6 9.2 n;bed3 2.3 8.9 r3 r0 o;w 0 1.8 r2.5 r.3 l"),
103:('f',"bed1 0 6.4 0 3.1 n;basin2 0 1.8 4.4 8.6 l;dt r1.6 r0 4.8 8.2 r;chair 3.3 4.9 7.6 9.2 n;bed3 0 6.4 r3 r0 o;w r1.8 r0 r2.4 r.2 r"),105:('f',"bed1 0 6.2 0 3.1 n;basin2 0 1.8 4.4 8.6 l;dt r1.6 r0 4.8 8.2 r;chair 3.1 4.7 7.6 9.2 n;bed3 0 6.1 r3 r0 o;w r1.8 r0 r2.4 r.2 r"),
107:('f',"bed1 r6.2 r0 0 3 n;dt 0 1.6 6 9.4 l;basin2 r1.8 r0 3.4 7.6 r;chair 2.9 4.6 7.6 9.3 n;bed3 0 6.4 r3 r0 o;w r1.8 r0 r2.4 r.2 r"),114:('f',"bed1 r6.3 r0 0 3 n;dt 0 1.6 6 9.4 l;basin2 r1.8 r0 3.4 7.6 r;chair 3.2 4.8 7.4 9.1 n;bed3 0 6.5 r3 r0 o;w r1.8 r0 r2.4 r.2 r"),
109:('f',"bed1 1.7 8.2 0 3 n;chair 3 4.6 3.1 4.7 o;dt 0 1.6 4.6 8 l;basin2 r1.8 r0 4.5 8.7 r;bed3 r6.4 r0 r3 r0 o;w 0 1.8 r2.5 r.3 l"),116:('f',"bed1 1.5 8 0 3 n;chair 3 4.6 3.1 4.7 o;dt 0 1.6 5.6 9 l;basin2 r1.8 r0 4.9 9.1 r;bed3 r6.2 r0 r3 r0 o;w 0 1.8 r2.5 r.3 l"),
124:('f',"bed1 0 6.5 0 3 n;basin2 0 1.8 4.2 8.4 l;chair 2.6 4.3 7.7 9.3 n;dt r1.6 r0 5.8 9.2 r;bed3 r6.4 r0 r3 r0 o;w 0 1.8 r2.3 r.1 l"),122:('f',"bed1 .4 7 0 3 n;basin2 0 1.8 4.4 8.6 l;chair 3.5 5.2 7.5 9.1 n;dt r1.6 r0 5.8 9.2 r;bed3 0 6.5 r3 r0 o;w r1.8 r0 r2.4 r.2 r"),
142:('f',"w 0 1.8 3.1 5 l;chair 4.6 6.2 4.4 6 n;basin1 0 1.7 6.7 9.3 l;dt r1.6 r0 6.5 9.9 r;bed1 0 6.6 r3 r0 o"),
111:('f',"basin2 0 1.8 .1 4.3 l;bed3 r6.5 r0 0 3 n;dt r1.6 r0 3.2 6.6 r;chair 2 3.6 r2 r.4 o;w 0 1.8 r2.2 r0 l;bed1 r6 r0 r3 r0 o"),118:('f',"basin2 0 1.8 .1 4.3 l;bed3 r6.5 r0 0 3 n;dt r1.6 r0 3.2 6.6 r;chair 2 3.6 r2 r.4 o;w 0 1.8 r2.2 r0 l;bed1 r6 r0 r3 r0 o"),
113:('f',"bed1 0 6.6 0 3 n;chair 7.2 8.8 .2 1.8 n;w r1.8 r0 0 2.2 r;dt 0 1.6 3.1 6.5 l;bed3 0 6.6 r3 r0 o;basin1 r3.3 r.7 r1.7 r0 o"),120:('f',"bed1 0 6.6 0 3 n;chair 7.2 8.8 .2 1.8 n;w r1.8 r0 0 2.2 r;dt 0 1.6 3.1 6.5 l;bed3 0 6.6 r3 r0 o;basin1 r3.3 r.7 r1.7 r0 o")}
# single cabins forward: bed at the after end (True) or the forward end of the passage wall
CS="bed1 0 6.6 0 2.7 n;w r1.8 r0 .1 2 r;dt 0 1.6 2.8 5.6 l;sofa 0 6 r2.3 r0 o;basin1 r3.2 r.6 r1.7 r0 o"
def lobby_block(D,s,A,F,br,wc,lob,wa,wf,line,nook):
    """bath and closet shared by two cabins A (aft) and F (forward) through a small lobby, and a wardrobe room for each"""
    y0,y1=min(D.get(i)['p'][j][1] for i in(br,lob) for j in range(len(D.get(i)['p']))),max(D.get(i)['p'][j][1] for i in(br,lob) for j in range(len(D.get(i)['p'])))
    for q in((lob,A),(lob,F),(br,lob),(wc,lob),(wa,A),(wf,F),(wc,A),(wc,F),(wc,br),(br,A),(br,F),(wa,0),(wf,0),(wa,wf),(wa,lob),(wf,lob),(wa,F),(wf,A)): D.drop.append(list(q))
    D.door(lob,A,s*35.9,y0-.17,2.3); D.door(lob,F,s*35.9,y1+.17,2.3); D.door(br,lob,-38.3 if s<0 else 39.5,line,1.8); D.door(wc,lob,s*39.6,line+(1.75 if nook=='f' else -1.6),2.0); D.door(wa,A,s*31.7,y0-.17,2.2); D.door(wf,F,s*31.7,y1+.17,2.2)
def C():
    D=Deck('C'); N={int(v['n']):int(i) for i,v in json.load(open(PL+'cabins.json'))['C'].items()}; drop=lambda *q:D.drop.extend(list(t) for t in q)
    # ---- the forward hall and the four cabins that took the place of the port cloak room
    D.remove(6,365,117,279,353,290)
    D.room(1200,'F-GRANDFWD',[(-23.1,21.3),(-23.1,-.45),(-27.85,-.45),(-27.85,-29.8),(32.7,-29.8),(32.7,-12.9),(32.2,-12.5),(32.2,-.4),(24.0,-.4),(23.2,.1),(23.2,21.3)],'First class entrance, C Deck, round the Grand Staircase',holes=[[tuple(p) for p in h] for h in D.old[6]['holes']],ins=False)
    hu=45.93
    for n,a,b in((46,-30.1,-18.4),(42,-15.3,-3.55)):
        D.room(1000+n,'F1',[(-hu,a+3.1),(-36.4,a+3.1),(-36.4,b),(-hu,b)],'Stateroom C-%d'%n,n=str(n)); m=n-2; D.room(1000+m,'F1',[(-hu,a),(-28.0,a),(-28.0,b),(-36.4,b),(-36.4,a+3.1),(-hu,a+3.1)],'Stateroom C-%d'%m,n=str(m))
        p,q,y0,y1=(1201,1301,-18.4,-15.3) if n==46 else (1202,1302,-3.55,-.27)
        D.rect(p,'F-CORR',-43.15,-28.0,y0,y1,'Passage to C-44 and C-46' if n==46 else 'Passage to C-38, C-40 and C-42'); D.rect(q,'LOCKER',-hu,-43.15,y0,y1,'Locker at the end of the passage'); D.door(q,p,-43.15,(y0+y1)/2,2.0); D.door(p,1200,-28.0,(y0+y1)/2,2.75)
        D.door(1000+n,p,-39.9,b,2.3); D.door(1000+m,p,-31.6,b)
        lay(D,1000+n,'f','p',"sofa 0 6 r2.3 r0 o;basin1 r1.7 r0 r2.6 r0 r;dt 0 1.6 3.1 6.5 l;bed12 0 6.5 0 2.6 n;w r1.8 r0 0 2.2 r"); lay(D,1000+m,'f','p',"bed1 0 6.6 0 2.9 n;basin1 r4.7 r2.3 0 1.7 n;w r2.2 r0 0 1.8 n;dt 0 1.6 3.2 6.5 l;sofa r6.2 r0 5.9 8.2 o;d 0 2.9 r1.6 r0 o")
    D.rect(1203,'F-CORR',32.42,42.8,-3.4,-.33,'Passage to C-39'); D.rect(1303,'LOCKER',42.8,hu+.05,-3.4,-.33,'Locker at the end of the passage'); D.door(1303,1203,42.8,-1.85,2.0); D.door(1203,1200,32.4,-1.85,2.45)
    drop((121,290),(366,38),(121,366),(121,6)); D.door(121,1200,32.4,-5.8); D.door(121,366,39.2,-12.8)
    # ---- the five blocks of three cabins and a bath on each side, forward
    T={-1:[(-.27,9.1,12.5,21.6,(38,36,34),(113,185,115,24)),(24.5,33.4,35.95,44.87,(32,30,28),(125,199,131,32)),(48.1,57.2,59.75,69.2,(26,24,22),(123,190,118,26)),(72.6,81.65,84.5,93.5,(20,18,16),(139,193,146,31)),(97.3,106.25,108.9,117.7,(14,12,10),(155,194,158,35))],
       1:[(-.2,8.95,12.5,21.3,(39,37,35),(126,183,133,25)),(24.5,33.4,35.75,44.8,(33,31,29),(134,184,135,29)),(47.95,57.3,59.6,69.15,(27,25,23),(120,180,124,27)),(72.35,81.35,83.6,93.45,(21,19,17),(137,187,132,28)),(96.75,105.65,108.0,117.45,(15,11,9),(152,188,154,34))]}
    HL=lambda y:lerp(y,[-30,0,12,25,36,48,60,73,84,97,109,118],[46.07,46.07,45.98,45.83,45.68,45.58,45.27,44.98,44.6,44.13,43.55,43.2])
    for s,L in T.items():
        side='p' if s<0 else 's'
        for k,(ya,yb,yc,ye,(h,m,n),old) in enumerate(L):
            cor=1204 if k else (1202 if s<0 else 1203); j=yc+2.1; q=lambda *P:[(s*x,y) for x,y in P]; D.remove(*old); H,M,I,B=1000+h,1000+m,1000+n,1400+h
            D.room(H,'F3',q((32.0,ya),(HL(ya),ya),(HL(yb),yb),(32.0,yb)),'Stateroom C-%d'%h,n=str(h)); D.room(B,'BATHWC',q((23.45,ya),(32.0,ya),(32.0,yb),(23.45,yb)),'Bathroom of C-%d and C-%d'%(h,n))
            D.room(M,'F3',q((33.6,yc),(HL(yc),yc),(HL(ye),ye),(32.0,ye),(32.0,j),(33.6,j)),'Stateroom C-%d'%m,n=str(m)); D.room(I,'F3',q((23.45,yb),(HL(yb),yb),(HL(yc),yc),(33.6,yc),(33.6,j),(32.0,j),(32.0,ye),(23.45,ye)),'Stateroom C-%d'%n,n=str(n))
            D.door(H,cor,s*{38:38.0,39:38.0,32:35.7,33:37.5,26:37.0,27:36.4,20:36.9,21:35.2,14:36.5,15:36.6}[h],ya); D.door(H,I,s*{38:42.3,39:42.5,32:39.5,33:40.5,26:40.7,27:41.8,20:40.3,21:41.6,14:39.3,15:40.6}[h],yb,2.2); D.door(H,B,s*32.0,ya+1.35,2.1); D.door(B,I,s*27.6,yb,2.2)
            if k: D.door(B,1204,s*23.45,ya+1.5,2.1)
            D.door(M,I,s*37.0,yc,2.0); far={36:0,37:0,30:1,31:1,24:0,25:0,18:0,19:0,12:1,11:1}[m]; D.door(M,1204,s*((40.4 if k<4 else 38.6) if far else 36.6),ye); D.door(I,1204,s*27.2,ye)
            c32=h in(32,33); lay(D,H,'f',side,"bed12 r6.5 r0 0 2.7 n;dt r1.6 r0 3 6.4 r;%s;basin1 0 1.7 7.2 9.8 l;bed3 0 6.6 r3 r0 o;w r2.3 r.1 r1.8 r0 o"%('chair 2.8 4.4 r4.6 r3 r' if c32 else 'chair r1.9 r.2 6.5 8.2 r'))
            a36=m in(36,37); dn=m in(24,25,18,19)
            lay(D,M,'f',side,"bed12 r6.6 r0 0 2.7 n;w 0 1.8 1.7 3.8 l;%s;%s;%s"%("bed3 r6.6 r0 r3 r0 o;w 0 2.1 r1.8 r0 o" if a36 else "bed3 0 6.6 r3 r0 o;w r2.1 r0 r1.8 r0 o","chair r4.6 r3 r5 r3.3 o" if a36 else "chair 3.7 5.4 r5 r3.3 o",
                "dt 0 1.6 6.2 9.6 l;basin1 r1.7 r0 6.4 9 r" if dn else "basin1 0 1.7 6.5 9.1 l;dt r1.6 r0 "+("6.7 10.1 r" if a36 else "3 6.4 r")))
            lay(D,I,'f',side,"bed12 0 6.5 0 2.7 n;dt 6.6 9.9 0 1.6 n;w r2.2 r0 0 1.8 n;bed3 r6.6 r0 5.4 8.4 o;chair 3 4.6 6.2 7.8 n;basin1 0 1.7 5.5 8.1 l;d .1 2.9 r1.6 r0 o"); lay(D,B,'f',side,"tub r6 r.1 0 2.5 n;basin1 2.6 4.6 r1.7 r0 o;wc r2.3 r0 r2.5 r.9 r")
    # ---- forward passages with a locker at the end of every cross passage
    D.remove(1,218,267,280,370,349,357,355,359)
    P=[(-42.8,21.8),(42.9,21.8),(42.9,24.2),(23.1,24.2),(23.1,45.1),(42.7,45.1),(42.7,47.6),(23.1,47.6),(23.1,69.4),(41.8,69.4),(41.8,72.05),(23.1,72.05),(23.1,93.7),(41.4,93.7),(41.4,96.45),(23.2,96.45),(23.2,117.75),(40.2,117.75),(40.2,120.9),(-39.5,120.9),(-39.5,118.0),(-23.2,118.0),(-23.2,97.0),(-40.9,97.0),(-40.9,93.75),(-23.2,93.75),(-23.2,72.3),(-41.8,72.3),(-41.8,69.45),(-23.2,69.45),(-23.2,47.8),(-42.7,47.8),(-42.7,45.15),(-23.2,45.15),(-23.2,24.2),(-42.8,24.2)]
    H1=[[(-18.9,109.2),(-18.9,117.0),(18.7,117.0),(18.7,109.2)],[(-19.0,105.9),(18.7,105.9),(18.7,33.6),(9.9,33.6),(9.9,30.65),(18.6,30.65),(18.6,24.25),(-18.9,24.25),(-18.9,30.75),(-10.6,30.75),(-10.6,33.55),(-19.0,33.55)]]
    D.room(1204,'F-CORR',P,'First class passages, C Deck forward',holes=H1,ins=False)
    for i,(s,a,y0,y1) in enumerate(((-1,42.8,21.8,24.2),(1,42.9,21.8,24.2),(-1,42.7,45.15,47.8),(1,42.7,45.1,47.6),(-1,41.8,69.45,72.3),(1,41.8,69.4,72.05),(-1,40.9,93.75,97.0),(1,41.4,93.7,96.45),(-1,39.5,118.0,120.9),(1,40.2,117.75,120.9))):
        x1=HL((y0+y1)/2)-.17; D.room(1304+i,'LOCKER',[(s*(a+.35),y0),(s*x1,y0),(s*(HL(y1)-.17),y1),(s*(a+.35),y1)],'Locker at the end of the cross passage',ins=False); D.door(1304+i,1204,s*(a+.17),(y0+y1)/2,1.9)
    # inner cabins forward: single cabins, front row, stewardess and purser
    for n,aft in((60,1),(58,0),(56,1),(54,0),(52,1),(50,0),(53,0),(51,1),(49,0),(47,1),(45,0)):
        i=N[n]; a,b,c,d=bb(D.old[i]['p']); s=-1 if a<0 else 1; drop((i,1)); D.door(i,1204,s*18.7,(d-2.95) if aft else (c+2.95),2.3); lay(D,i,'f' if aft else 'a','p' if s>0 else 's',CS)
    for n,x in((48,-10.9),(41,-2.4),(43,10.2)): i=N[n]; drop((i,1)); D.door(i,1204,x,116.85)
    lay(D,N[48],'s','f',"bed3 0 3 .1 6.6 l;chair 3.3 4.9 .9 2.5 n;dt 5.9 9.3 0 1.6 n;basin1 3.2 5.8 r1.7 r0 o;bed12 r2.7 r0 0 6.5 r;w r4 r2.2 r1.9 r0 o")
    lay(D,N[41],'s','f',"bed12 0 2.7 0 6.5 l;dt 2.8 6 0 1.6 n;basin1 5 7.6 r1.7 r0 o;chair 7.1 8.7 2.8 4.4 l;d r2.2 r0 0 1.2 n;bed3 r3 r0 r6.6 r.1 r"); lay(D,N[43],'s','f',"bed12 0 2.7 0 6.5 l;dt 2.9 6.3 0 1.6 n;basin1 5.3 7.9 r1.7 r0 o;chair 7.2 8.8 1.9 3.5 l;w r2.2 r0 0 1.2 n;bed3 r3 r0 r6.6 r.1 r")
    for n,x in((8,-37.0),(6,-25.0),(4,-17.4),(2,-3.9),(1,3.2),(3,17.1),(5,25.0),(7,36.0)):
        i=N[n]; drop((i,1),(i,5)); D.door(i,1204,x,121.0); U='s' if n in(4,1,5) else 'p'
        if n in(8,7): lay(D,i,'p' if n==8 else 's','f',"bed12 0 2.7 0 6.5 l;w 0 1.8 6.7 8.8 l;d 0 1.6 8.9 10.6 l;dt 4.7 8 0 1.6 n;bed3 r3 r0 0 6.6 r;chair r2 r.4 7.4 9 r;basin1 3.9 6.5 r1.7 r0 o")
        else: lay(D,i,U,'f',"bed1 0 3 r6.6 r0 l;w 0 1.8 0 2.2 l;d 0 1.6 2.3 4.1 l;chair 3.5 5.1 6.4 8 o;basin1 3.7 6.3 r1.7 r0 o;w r1.8 r0 r3.8 r1.2 r;bed3 r3 r0 0 6.6 r;dt r6.6 r3.2 0 1.6 n")
    redo(D,1182,'PURSERCABIN','Purser’s bedroom'); redo(D,1211,'STEWARDESS','Stewardess'); drop((182,1),(211,1)); D.door(1182,1204,18.5,41.3); D.door(1211,1204,-18.9,39.0)
    for i,x in((232,-11.7),(224,11.4)): drop((i,1)); D.door(i,1204,x,30.5,2.1)
    drop((220,285),(220,371),(220,1),(285,278)); D.door(278,1204,-6.5,24.4,2.2); D.door(285,1204,-1.4,24.4,2.2); D.door(220,1204,2.3,24.4,2.2)
    # gentlemen's lavatory forward with its passage between the baths
    D.runs(1370,'F-LAV',[(-10.0,9.55,87.15,99.2),(-3.7,-.95,99.2,105.7)],'Gentlemen’s lavatory'); D.new[1370]['n']='gents4'; D.door(1370,1204,-2.3,105.8,2.2)
    for i,a,b,x in((1371,-10.0,-3.7,-5.2),(1372,-.95,5.75,.45),(1373,5.75,11.7,7.6)): D.rect(i,'BR',a,b,99.2,105.7,'Bathroom'); D.door(i,1204,x,105.8,2.1)
    drop((266,267),(316,1),(371,1)); D.names[266]='Linen locker'; D.door(266,316,15.2,102.45,2.0); D.door(316,1204,18.6,104.0,2.0); D.door(371,1204,-9.9,32.1,2.3); D.door(371,1204,9.75,32.1,2.3);
    for x in(-20.95,20.95): D.door(1200,1204,x,21.55,4.1)                                            # the hall is open to both long passages, forward and aft
    for x in(-25.45,25.75): D.door(1200,0,x,-30.2,3.9)
    # ---- after passages: every cabin door where DEC11 leaves the gap
    for n,u in CD.items():
        i=N[n]; a,b,c,d=bb(D.old[i]['p']); s=-1 if a+b<0 else 1; drop((i,0)); hu=max(-a,b)>38; x=s*(min(abs(a),abs(b)) if hu else max(abs(a),abs(b))); D.door(i,0,x,c+u)
        if n in CH: lay(D,i,'f','p' if s<0 else 's',CH[n])
        elif n in CN: lay(D,i,CN[n][0],'s' if s<0 else 'p',CN[n][1])
        else: lay(D,i,'f' if u<(d-c)/2 else 'a','s' if s<0 else 'p',CI)
    for n,x,y in((109,19.9,-111.),(116,-18.8,-111.1),(122,-18.7,-115.),(111,4.1,-111.1),(118,-3.8,-111.1),(113,5.1,-115.1),(120,-4.9,-115.1)):
        i=N[n]; drop((i,0)); D.door(i,0,x,y); lay(D,i,CN[n][0],'s' if x<0 else 'p',CN[n][1])
    for p,q,v in CC:
        i,j=N[p],N[q]; a,b,c,d=bb(D.old[i]['p']); e=bb(D.old[j]['p']); s=-1 if a<0 else 1; y=(d+e[2])/2 if e[2]>c else (c+e[3])/2; D.door(i,j,s*(min(abs(a),abs(b))+v),y,2.2)
    drop((365,36),(366,38),(103,0),(364,0),(364,16)); D.door(103,0,20.15,-178.9,1.9); D.door(364,0,-10.1,-201.1); D.door(364,16,10.15,-195.2,2.0); drop((16,0),(206,16)); D.door(16,0,12.9,-239.1)
    # ---- baths and closets between the cabins at the ship's side
    for i,q in((358,(-46.0,-39.6,-87.3,-84.5)),(335,(-46.0,-39.75,-57.1,-54.4)),(337,(40.75,45.75,-172.4,-169.0)),(347,(40.85,45.9,-135.8,-133.0)),(354,(40.65,45.9,-87.25,-84.15)),(346,(-33.75,-28.35,-250.95,-249.0)),(352,(40.0,45.4,-243.95,-241.75))): D.remove(i); D.rect(1000+i,'WC',*q,'Water closet',ins=False)
    for s,A,F,*q in((-1,49,56,236,309,245,306,289,-172.95,'f'),(-1,50,47,217,329,241,300,286,-133.45,'a'),(-1,41,46,225,1358,244,292,299,-87.55,'f'),(-1,73,37,231,1335,238,294,282,-57.35,'f'),
                    (1,66,72,272,1337,237,288,287,-172.6,'f'),(1,57,51,240,1347,228,303,281,-132.8,'a'),(1,40,63,261,1354,233,298,284,-87.45,'f'),(1,71,39,258,381,239,301,283,-57.3,'f')): lobby_block(D,s,A,F,*q)
    for a,b,x,y in((64,210,-32.7,-294.1),(59,377,-40.4,-284.9),(53,203,-39.8,-251.3),(77,191,-32.1,-242.1),(74,81,-33.0,-221.1),(48,376,-37.6,-211.9),(69,209,33.2,-293.5),(65,200,41.6,-284.4),(70,195,39.3,-251.1),(79,192,33.2,-241.6),(75,205,32.9,-220.6),(60,196,38.0,-211.4)): drop((a,b)); D.door(a,b,x,y,2.2)
    for b,w,x in((210,342,-39.3),(377,322,-34.4),(203,1346,-34.2),(191,334,-39.4),(81,333,-39.1),(376,380,-34.2),(209,339,39.8),(200,326,34.3),(195,341,34.4),(192,1352,39.8),(205,343,39.9),(196,331,34.5)): y=bb(D.get(w)['p']); drop((b,w)); D.door(b,w,x,(y[2]+y[3])/2,2.0)
    drop((81,376),(196,205),(203,191),(210,377),(326,0),(326,65),(331,205),(331,60),(333,74),(334,203),(334,77),(339,200),(341,0),(341,70),(342,64),(343,75),(1346,53),(380,0),(192,0))
    # ---- baths, lavatories and pantries between the casings
    for i,x,y in((254,-5.1,-133.1),(262,1.5,-133.1),(269,5.5,-133.1),(255,11.8,-133.1),(247,-4.8,-93.6),(234,1.2,-93.6),(256,5.3,-93.6),(257,-18.0,-306.2),(277,-12.0,-306.2),(276,12.2,-306.0),(251,18.2,-306.0)): D.door(i,0,x,y,2.1)
    drop((269,0),(262,254),(255,269),(269,262),(234,247),(234,256),(256,145),(257,87),(257,277),(276,251),(276,372),(372,98),(375,84),(362,93),(250,362),(362,368),(367,227),(61,0),(216,0),(221,0),(369,0),(373,0),(369,373),(58,369),(58,373),(305,0),(227,0))
    D.door(375,0,23.3,-129.2,2.0); D.door(305,0,-8.9,-90.1,2.0); D.door(227,0,-9.8,-84.0,2.0); D.door(61,0,-14.6,-239.0); D.door(216,0,23.6,-313.5,2.0); D.door(221,0,-23.2,-313.5,2.0); D.door(369,0,11.6,-309.1); D.door(373,0,-11.6,-309.7)
    D.remove(208,368,361); D.rect(1208,'STEWARD',-22.8,-12.6,-89.9,-82.7,'Steward',ins=False); D.door(1208,0,-18.6,-90.0); D.rect(1361,'CASING',-9.8,9.9,-188.0,-154.6,ins=False)
    D.rect(1368,'F-PANTRY',10.3,23.35,-146.65,-142.0,'Stewards’ service room',ins=False); D.rect(1369,'F-PANTRY',10.3,23.35,-141.65,-136.3,'Stewards’ pantry',ins=False); D.door(1368,0,23.5,-145.0,2.2); D.door(1369,0,23.5,-139.1,2.2)
    D.remove(291,295); D.rect(1291,'LIGHTAIR',-10.0,10.0,-232.6,-229.9,'Light and air shaft behind the staircase',ins=False)
    trunks(D,[(250,229),(253,246),(270,275),(274,265),(293,304)],1400); D.new[1400]['p']=[[x,min(y,-147.55)] for x,y in D.new[1400]['p']]; D.remove(226,201); D.rect(1405,'TRUNK',-6.8,6.8,40.8,47.8,FANTR,ins=False); D.rect(1406,'VENT',7.15,9.5,40.8,47.7,ins=False)
    # ---- the row of officers' and staff rooms at the after end
    redo(D,1162,'MANAGER','Chief steward'); redo(D,1176,'MANAGER','Restaurant manager'); D.remove(374); D.rect(1374,'ASSTDOCTOR',-1.4,7.5,-326.8,-318.75,'Assistant surgeon',ins=False); redo(D,1379,'DOCTOR','Second room of the surgeon'); drop((197,0),(374,2)); D.names[197]='Surgeon'
    D.door(1162,0,-15.8,-318.5); D.door(1176,0,-6.2,-318.5); D.door(1374,0,3.6,-318.8); D.door(1379,197,15.15,-320.0,2.0); D.door(197,0,23.7,-320.2,2.2)
    # ---- third class entrance and the steering gear
    drop((14,3),(14,10),(14,9),(186,3),(213,9),(214,10),(7,10),(249,96),(249,3),(263,96),(5,138),(5,148),(114,7),(273,7),(296,7))
    D.door(14,3,-14.0,-478.0,4.5); D.door(14,3,14.6,-477.5,4.5); D.door(14,3,-12.0,-470.3); D.door(14,3,12.0,-470.3); D.door(14,9,-11.6,-494.3,2.4); D.door(14,10,12.6,-493.9,2.0); D.door(186,3,-30.3,-482.9); D.door(213,7,-26.5,-530.1); D.door(214,7,27.6,-529.5)
    D.door(249,12,13.2,-420.7,2.2,'guess'); D.door(263,12,-13.2,-421.0,2.2,'guess')
    D.x['tables']={'16':dict(what='Maids’ and valets’ saloon: six tables athwartships, each with two rows of four stools; long sofa at both ends (its table has stools on one side only); sideboard on the inner wall',table=[[14.9,22.7,round(a+1.2,1),round(b+1.2,1)] for a,b in((-236.7,-234.3),(-227.7,-225.0),(-218.7,-216.3),(-210.4,-207.8),(-202.4,-199.7),(-193.7,-191.6))],stools=dict(x=[15.8,17.8,19.8,21.8],y=[round(v+1.2,1) for v in(-233.1,-229.2,-223.9,-220.0,-215.1,-211.8,-206.6,-203.5,-198.3,-194.9)]),sofa=[[14.9,22.7,-238.5,-236.0,'a'],[14.9,22.7,-190.4,-188.3,'f']],sideboard=[10.6,12.6,-202.1,-197.9,'p'])}
    D.x['fittings']={'366':dict(counter=[32.9,35.1,-30.0,-13.2],flap_y=-21.0,table=[38.5,40.0,-25.6,-17.8],stools=4,shelf=[44.0,45.6,-26.0,-13.2]),'121':dict(desk=[32.8,34.8,-12.4,-5.9],cabinets='two at the outer corners with two stools between'),'key':'S, from a modern plan: the enquiry office is open to the hall over a double counter in about seven bays'}
    D.x['hall_seats']=dict(sofas=[[-22.0,-15.0,'a'],[-5.0,4.5,'a'],[12.0,21.5,'a']],chairs_after_wall=[-7.5,7.5],armchairs_forward_wall=[-10.0,-6.2,-3.0,1.5,4.8,8.2],source='DEC11 (P)')
    D.x['poop_companion']=dict(x=[12.5,15.0],y=[-544.0,-536.0],note='Small companion stair with a door at its forward end on the 1911 poop deck: the only way down to the steering gear that any plan shows. Not in flights.json.')
    D.x['types']={'folding washstand':'In the forward cabins C-9 to C-39, C-41, C-43, C-48 and C-1 to C-8 DEC11 draws the washstand as a thin dark bar with two open leaves: a cabinet with a tip-up basin (compactum). Listed here as basin1.'}
    D.notes=['Port side by the staircase: C-40, C-42, C-44 and C-46 with two short passages, where the 1911 plate has a cloak room and one cabin. Arrangement DEC11 (P), sizes from a modern plan (S), walls within half a foot.',
     'Hall outline follows: its port side stands at x -28, 4 ft further in than on the 1911 plate. Openings to the four long passages from DEC11 (P).',
     'Purser’s bedroom to starboard, stewardess to port: the other way round from the 1911 plate (DEC11, P). Purser’s office door at y -5.8 from the 1911 plate and the modern plan; DEC11 puts it at y -11.',
     'Forward blocks of three cabins: the wall between the middle and the inner cabin is straight with a step round a wardrobe (DEC11, both sides). The 1911 plate slants it; the modern plan slants it to port only.',
     'Baths of these blocks open on the long passage, on the outer cabin and on the inner cabin (DEC11). The bath of C-38 and that of C-39 have no door to the hall (DEC11; a modern plan shows one).',
     'Three baths beside the gentlemen’s lavatory forward are of one width, with the way into the lavatory between the first and the second (DEC11).',
     'All cabin doors, and the doors between neighbouring cabins, are where DEC11 leaves gaps (measured, about 0.5 ft). In the lobby blocks the wardrobe openings are DEC11, the lobby doors 1911 plate and DEC11.',
     'Each bath between two cabins with a slanting wall belongs to one cabin; its closet opens from the bath (DEC11 and plate).',
     'After row: chief steward, restaurant manager, assistant doctor, a room without a name, doctor (DEC11, P). The nameless room opens on the doctor’s; that it was his second room is a guess (G). The 1911 plate has the manager and the assistant doctor one room further to starboard.',
     'Maids’ and valets’ saloon: DEC11 shows six tables and 40 stools besides the sofas, not eight tables. See "tables".',
     'Serving pantry and service room starboard at y -147 to -136: two rooms with a door each to the passage (plate and DEC11).',
     'The narrow space behind the after staircase is lettered L & A on the 1911 plate: a light and air shaft, not lavatories.',
     'Furniture of the first class cabins: read piece by piece from DEC11 (P). Places are good to about half a foot, beds and washstands have the size of the model’s pieces. Sofa at the window of C-55 and C-62: only a dotted shape on the plan (G).',
     'Third class entrance: double doors to the well deck, single doors forward, one door each to the smoke room and the general room (1911 plate). No door is drawn between the public rooms and the steering gear.',
     'Doors of the two deck stores behind the second class entrance are guesses (G); no plan shows them.',
     'Lockers at the ends of the cross passages: 1911 plate; door inboard (modern plan, S).',
     'Fan trunks were traced as two rooms each; they are shafts and have no floor.']
    return D
DECKS['C']=C
# ------------------------------------------------------------------ D Deck
_F="basin1 0 1.7 5.9 8.5 l;dt r1.6 r0 2.8 5.8 r;chair r4.9 r3.3 8.5 10.1 n;bed3 0 6.6 r3 r0 o;w r2.1 r0 r1.8 r0 o"
DO={36:"basin1 0 1.7 6 8.6 l;dt r1.6 r0 3 5.9 r;chair 5 6.6 8.8 10.4 n;bed3 0 6.6 r3 r0 o;w r2.1 r0 r1.8 r0 o",28:"basin1 0 1.7 6.2 8.8 l;dt r1.6 r0 7.2 10.2 r;chair 2.5 4.1 8.8 10.4 n;bed3 r6.6 r0 r3 r0 o;w 0 2.1 r1.8 r0 o",
 20:"basin1 0 1.7 5.6 8.2 l;dt r1.6 r0 6.6 9.6 r;chair 2.3 3.9 8.2 9.8 n;bed3 r6.6 r0 r3 r0 o;w 0 2.1 r1.8 r0 o",12:"basin1 0 1.7 5.4 8 l;chair 2.8 4.4 7.2 8.8 n;bed3 0 6.6 r3 r0 o;d r1.8 r.1 r1.6 r0 o",
 37:"basin1 0 1.7 5.9 8.5 l;dt r1.6 r0 3.2 6.1 r;chair 3.5 5.1 8.8 10.4 n;bed3 0 6.6 r3 r0 o;w r2.1 r0 r1.8 r0 o",29:"basin1 0 1.7 5.4 8 l;dt r1.6 r0 6.6 9.8 r;chair 2.6 4.2 8.5 10.1 n;bed3 r6.6 r0 r3 r0 o;w 0 2.1 r1.8 r0 o",
 21:"basin1 0 1.7 5.4 8 l;dt r1.6 r0 6.5 9.4 r;chair 3 4.6 7.9 9.5 n;bed3 r6.6 r0 r3 r0 o;w 0 2.1 r1.8 r0 o",11:"basin1 0 1.7 5.4 8 l;chair 3.8 5.4 6.7 8.3 n;bed3 0 6.6 r3 r0 o;d r1.8 r.1 r1.6 r0 o",32:_F,24:_F,16:_F,33:_F,25:_F,17:_F}
D_NOTES=['Reception room: the wall and the cross passage ahead of the lifts are gone, the lobby runs on to the cabin block (DEC11, P; British report: 83 ft; Olympic was altered the same way late in 1911, S, Chirnside). Outline within about half a foot.',
 'Vestibules L-shaped, 15.5 ft deep aft and 26.5 ft forward (DEC11, P). Plate: a plain rectangle, and to port a small third class stair that Titanic did not have (DEC11, P).',
 'Doors from the vestibules to the reception room: DEC11 (P) leaves a gap of 2.5 to 3 ft at y 4 to 4.6, a modern plan (S) draws double doors 5.5 ft wide with their middle at y 6.1. Taken: double doors at y 5.',
 'Gangway doors: two pairs of leaves on each side, middle at y 6.1 and 17.1 (S, modern plan; the 1911 plate has the same places, P). Rectangular sliding windows and folding gates (S).',
 'Forward passages: one room. The after cross passage between the forward baths and the front row is 2.6 ft wide from side to side: D-38 to D-41 are 2 ft longer than on the 1911 plate (DEC11, P).',
 'D-26 was traced as a passage; it is a cabin (both plans). D-50 is new: on DEC11 it stands where the 1911 plate has the chief and the second second class steward, with an open, unlabelled recess of the passage aft of it (P).',
 'Single cabins: walls from DEC11 (P), up to a foot from the plate. Pantry starboard 6.3 ft long instead of 7.4.',
 'Pairs of cabins at the ship’s side: the strip of the inner room is 3.2 ft wide at the partition and 2.65 ft at the ship’s side (DEC11, P, the same on both sides); the 1911 plate narrows it from 4 ft to 2.2 ft.',
 'All cabin doors and the doors between neighbouring cabins stand where DEC11 leaves gaps, measured to about half a foot (P). The bath doors as well.',
 'Ladies’ lavatory: entered from the two short passages between the baths, not from aft (both plans, P). Gentlemen’s lavatory: door at x -3.8 (DEC11).',
 'D-41: its wardrobe stands in a recess taken from the store beside the squash stair (DEC11, P). The store has its door aft.',
 'Furniture of the first class cabins read piece by piece from DEC11 (P). Two narrow wardrobes, 1.5 by 1.9 ft, stand side by side in each outer room; chests at the end of the strips are 2.2 ft wide. The washstands of the outer, inner, front and two middle rooms are drawn as a dark bar with two open leaves, a cabinet with a folding basin; the single cabins have an open washstand.',
 'Saloon: one pair of swing doors to the serving passage on each side, next to the casing, not two (DEC11, P; Andrews’ note on Olympic’s first voyage). See "great".',
 'Pantry, galley, second class pantry, hospital: 1911 plate (P), no plan of Titanic shows them otherwise. Doors were read again from the door marks; those marked guess have none on the plate.',
 'Emergency dynamos: no door on the plate. The Shipbuilder puts them on a flat in the turbine casing, so the door leads there (G).',
 'Hospital: no door between the hospital passage and the working passage is drawn; one comes down by the stair from C Deck (plate, P).',
 'Second class cabins: two four-berth cabins to starboard and one to port had been cut in two by the tracing. Each inner cabin reaches a port by a strip along the next cabin (plate, P).',
 'The two lavatories just behind the bulkhead belong to second class: their doors open on the second class passages (plate, P). The third class ones lie further aft and open on the third class entrance.',
 'Third class entrance to the after cabins: the plate draws the wall through, but the passage between the baths leads nowhere else. Door guessed (G).',
 'The space aft of y -546 is closed on the plate: no door is drawn, only the V of the rudder trunk.',
 'Firemen’s lobby: one room across the ship; no way from there or from the firemen’s wash place into the third class space (plate, P).',
 'T.R.S. on the plate: a small room with a door to the third class open space. The meaning of the letters was not found.',
 'Doors of the lockers at the ends of the cross passages are guesses (G); the boxes are on both plans.',
 'The collision bulkhead has no door on the plate; the door to the bow store from the firemen’s room is a guess of the tracing (G).']
def D_():
    D=Deck('D'); CB=json.load(open(PL+'cabins.json'))['D']; N={int(v['n']):int(i) for i,v in CB.items()}; drop=lambda *q:D.drop.extend(list(t) for t in q)
    # ---- reception room as enlarged, with an L-shaped vestibule on each side. The part forward of y -3.2 belongs to the room `dlobby`, the rest to `recep`
    D.remove(1,4,6)
    D.room(1001,'F-RECEPTION',[(-45.6,-56.5),(-10.6,-56.5),(-10.6,-30.0),(-10.3,-29.7),(10.1,-29.7),(10.5,-30.1),(10.5,-56.3),(45.6,-56.3),(45.6,-3.2),(28.95,-3.2),(28.95,11.85),(18.05,11.85),(18.05,27.05),(-18.4,27.05),(-18.4,11.85),(-29.5,11.85),(-29.5,-3.2),(-45.6,-3.2)],'First class reception room',holes=[[tuple(p) for p in h] for h in D.old[1]['holes']],ins=False)
    D.room(1006,'F-ENTRANCE',[(-45.45,-2.6),(-29.85,-2.6),(-29.85,12.2),(-18.75,12.2),(-18.75,27.5),(-45.45,27.5)],'First class entrance, D Deck, port: the vestibule at the gangway doors',ins=False)
    D.room(1004,'F-ENTRANCE',[(29.3,-2.6),(45.2,-2.6),(45.2,27.5),(18.4,27.5),(18.4,12.2),(29.3,12.2)],'First class entrance, D Deck, starboard: the vestibule at the gangway doors',ins=False)
    # ---- passages of the forward cabins: one room, with the block of baths and inner cabins as a hole
    P=[(-22.75,27.9),(-18.5,27.9),(-18.5,34.75),(-10.35,34.75),(-10.35,36.55),(-18.5,36.55),(-18.5,43.25),(-10.65,43.25),(-10.65,46.35),(-18.5,46.35),(-18.3,99.75),(18.4,99.55),(18.4,36.65),(10.15,36.65),(10.15,34.6),(18.35,34.6),(18.35,27.9),(22.75,27.9),
       (22.75,39.25),(41.75,39.25),(41.75,41.8),(22.75,41.8),(22.75,66.2),(41.25,66.2),(41.25,68.8),(22.75,68.8),(22.75,93.15),(40.55,93.15),(40.55,96.3),(22.75,96.3),(22.75,120.85),(40.05,120.85),(40.05,123.45),
       (-39.85,123.6),(-39.85,121.0),(-22.05,121.0),(-22.1,96.45),(-40.65,96.45),(-40.65,93.45),(-22.25,93.45),(-22.4,68.95),(-41.35,68.95),(-41.35,66.3),(-22.45,66.3),(-22.6,42.05),(-41.95,42.05),(-41.95,39.75),(-22.65,39.75)]
    D.room(1002,'F-CORR',P,'First class passages, D Deck',holes=[[(-18.25,102.25),(-18.25,120.9),(18.45,120.8),(18.45,102.1)]],ins=False)
    D.door(1006,1002,-20.65,27.7,3.9); D.door(1004,1002,20.55,27.7,4.2)
    for a,b,x,y,w in((1006,1001,-29.65,5.0,4.8),(1004,1001,29.1,5.0,4.8),(1006,1001,-18.6,20.2,6.0),(1004,1001,18.2,20.2,6.0),(0,1001,-13.45,-56.8,5.4),(0,1001,13.3,-56.65,5.0),(0,14,-13.45,-171.5,5.4),(0,1016,13.3,-171.1,5.0),(8,2,-23.6,-329.7,2.45),(8,2,-12.7,-329.7,2.45),(8,2,13.4,-329.3,2.45),(8,2,21.7,-329.3,2.45)): D.door(a,b,x,y,w)      # between great rooms: see also D.x['great']
    for i,x0,x1,y0,y1 in((1301,-45.1,-42.3,39.8,42.0),(1302,-44.5,-41.7,66.35,68.9),(1303,-43.6,-41.0,93.5,96.4),(1304,-42.15,-40.2,121.05,123.5)): D.rect(i,'LOCKER',x0,x1,y0,y1,'Locker at the end of the cross passage',ins=False); D.door(i,1002,x1+.17,(y0+y1)/2,1.9,'guess')
    for i,x in((261,41.95),(258,41.4),(249,40.7),(265,40.2)): y=bb(D.old[i]['p']); D.door(i,1002,x,(y[2]+y[3])/2,1.9,'guess'); D.names[i]='Locker at the end of the cross passage'
    # ---- fourteen pairs of cabins at the ship's side: an outer room, and an inner room that reaches the ship's side by a strip
    #   inner id, outer id, side, strip aft (1) or forward (0), y of the after and forward wall, ship's side, doors on the cross passage inner, outer
    Q=[(35,72,-1,1,27.9,39.4,45.25,26.4,40.7),(39,79,-1,0,42.4,53.45,45.0,26.1,40.7),(10,74,-1,1,53.8,65.95,44.8,26.1,35.1),(46,80,-1,0,69.3,80.3,44.2,26.1,40.9),(33,82,-1,1,80.65,93.05,43.9,25.9,35.4),(41,86,-1,0,96.8,108.6,43.1,26.0,38.9),(44,92,-1,1,108.95,120.6,42.75,25.7,34.9),
       (42,83,1,1,28.1,38.95,45.05,26.8,40.45),(38,75,1,0,42.15,53.4,44.85,26.5,40.45),(34,76,1,1,53.75,65.85,44.7,26.5,36.3),(45,81,1,0,69.2,80.3,44.3,26.5,40.75),(37,84,1,1,80.65,92.75,44.05,26.6,36.9),(43,90,1,0,96.75,108.5,43.25,26.4,39.85),(47,95,1,1,108.85,120.45,42.9,26.2,36.1)]
    num=lambda i:'26' if i==10 else CB[str(i)]['n']; ST=[]
    for i,o,s,aft,ya,yb,H,di,do in Q:
        a,b=bb(D.old[i]['p'])[:2]; xi=min(abs(a),abs(b)); p=30.95; D.remove(i,o); m=(lambda y:y) if aft else (lambda y:ya+yb-y); c1,c2=ya+2.98,ya+2.43     # middle of the strip's wall at the partition and at the ship's side
        F=lambda L:[(s*x,m(y)) for x,y in L]; ni,no=num(i),num(o)
        D.room(1000+i,'F3',F([(xi,ya),(H,ya),(H,c2-.175),(p-.175,c1-.175),(p-.175,yb),(xi,yb)]),f'Stateroom D-{ni}',n=ni,t='TI',ins=False); D.room(1000+o,'F3',F([(p+.175,c1+.175),(H,c2+.175),(H,yb),(p+.175,yb)]),f'Stateroom D-{no}',n=no,t='TH',ins=False)
        y=yb+.17 if aft else ya-.17; D.door(1000+i,1002,s*di,y); D.door(1000+o,1002,s*do,y); D.door(1000+o,1000+i,s*35.4,m((c1+c2)/2),2.0)
        U,V='fa'[not aft],'ps'[s>0]; v=p-.175-xi; lay(D,1000+i,U,V,f"bed12 0 6.5 0 2.6 n;dt 6.7 9.5 0 1.6 n;w r2.2 r0 0 1.8 n;basin1 0 1.7 3.2 5.8 l;chair 3.4 5 {v-2.7} {v-1.1} n;bed3 r6.6 r0 {v-3.1} {v} o;d .1 2.2 r1.6 r0 o"); ST.append(1000+o)
        lay(D,1000+o,U,V,"w 0 1.9 .1 1.5 l;w 0 1.9 1.6 3 l;bed12 r6.5 r0 0 2.6 n;"+DO[int(no)])
    for a,b,x,y in((39,10,-35.5,53.6),(46,33,-35.5,80.5),(41,44,-35.1,108.8),(38,34,36.1,53.6),(45,37,35.85,80.5),(43,47,35.9,108.65)): D.door(1000+a,1000+b,x,y,2.0)
    # ---- inner rooms: baths, a single cabin more in place of two stewards, the others with the walls of the December plan
    D.remove(78,174,123,133,129,125,135,119,164,202,141,113,105,137,226,181,168,166)
    for i,k,x0,x1,y0,y1,name,dx,dy in((1168,'BR',-18.15,-10.5,27.85,34.4,'Bathroom',-12.4,34.55),(1181,'BR',10.1,17.95,27.85,34.25,'Bathroom',11.0,34.4),(1078,'BR',-18.15,-10.5,36.9,42.9,'Bathroom',-12.4,36.7),(1166,'BR',10.1,17.95,37.0,43.95,'Bathroom',11.1,36.8)): D.rect(i,k,x0,x1,y0,y1,name,ins=False); D.door(i,1002,dx,dy,2.2)
    D.rect(1202,'STEWARDESS',10.1,17.95,44.3,50.7,'Stewardess',ins=False); D.door(1202,1002,18.2,45.5,2.3); D.rect(1164,'PANTRYSMALL',10.2,18.0,92.85,99.2,'Small pantry',ins=False); D.door(1164,1002,18.2,97.4,2.0)
    for n,i,s,y0,y1,d in((50,1174,-1,46.7,56.3,49.6),(48,1123,-1,56.65,66.9,59.2),(46,1133,-1,67.25,77.75,70.1),(44,1120,-1,78.1,88.5,80.8),(42,1124,-1,88.85,99.4,91.4),(49,1129,1,51.05,61.0,53.4),(47,1125,1,61.35,72.05,63.9),(45,1135,1,72.4,82.0,74.5),(43,1119,1,82.35,92.5,84.9),(40,1141,-1,109.6,120.55,112.6)):
        x=(-18.1,-10.45) if s<0 else (10.2,18.0)
        if i in(1120,1124): D.remove(i-1000)
        D.rect(i,'F1',*x,y0,y1,f'Stateroom D-{n}',ins=False,n=str(n),t='I3',sd='a'); D.door(i,1002,s*18.25,d); lay(D,i,'f','s' if s<0 else 'p',"bed1 r6.6 r0 0 2.7 n;w 0 1.8 0 2.2 l;dt r1.6 r0 2.9 5.9 r;sofa r6 r0 r2.3 r0 o;basin1 .5 3.1 r1.7 r0 o")
    D.rect(1113,'F2',-10.1,-.2,109.6,120.5,'Stateroom D-38',ins=False,n='38',t='I2',sd='f'); D.rect(1105,'F2',.2,9.85,109.5,120.5,'Stateroom D-39',ins=False,n='39',t='I2',sd='f'); D.door(1113,1002,-6.5,120.7); D.door(1105,1002,5.7,120.7)
    for i,V in((1113,'s'),(1105,'p')): lay(D,i,'f',V,"bed12 0 6.5 0 2.6 n;w r2.2 r0 0 1.8 n;basin1 0 1.7 3.2 5.8 l;chair r1.8 r.1 5.2 6.7 r;bed3 0 6.6 r3 r0 o;dt r3.6 r.2 r1.6 r0 o")
    # D-41 beside the squash stair: its wardrobe stands in a recess of the store aft of it
    D.room(1137,'F1',[(10.2,109.5),(11.6,109.5),(11.6,107.55),(13.9,107.55),(13.9,112.65),(18.0,112.65),(18.0,120.5),(10.2,120.5)],'Stateroom D-41',n='41',t='I3',sd='x',ins=False); D.door(1137,1002,18.2,113.95)
    lay(D,1137,'f','s',"w 0 1.8 1.4 3.6 l;basin1 2.5 5.1 0 1.7 n;bed1 r6.6 r0 0 2.7 n;dt r1.6 r0 2.9 5.4 r;sofa r6 r0 r2.3 r0 o")
    D.room(1226,'LOCKER',[(10.2,102.5),(13.85,102.5),(13.85,107.2),(11.25,107.2),(11.25,109.0),(10.2,109.0)],'Store beside the squash racquet stair (lettered S on the 1911 plan)',ins=False); D.door(1226,1002,12.2,102.25,2.0)
    D.rect(1300,'STAIRWELL',14.25,18.05,102.5,112.25,'Stair down to the squash racquet court',ins=False); D.door(1300,1002,16.2,102.25,3.1)
    drop((177,141),(177,188),(188,189),(188,113),(189,198),(189,105),(272,206),(272,168),(271,212),(271,124))
    for i,x in((177,-11.4),(188,-8.6),(189,-2.2),(198,4.7)): D.door(i,1002,x,102.3,2.1)
    D.door(271,1002,-3.8,99.45,2.3); D.names[271]='Gentlemen’s lavatory'; D.names[272]='Ladies’ lavatory'; D.door(272,1002,-10.2,35.65,1.9); D.door(272,1002,9.97,35.6,1.9)
    # ---- front row
    for n,x in((8,-34.7),(6,-23.4),(4,-13.4),(2,-3.7),(1,4.8),(3,14.8),(5,24.0),(7,35.2)):
        i=N[n]; D.door(i,1002,x,123.75)
        if n in(8,7): lay(D,i,'p' if n==8 else 's','f',"w 0 2.2 0 1.8 n;bed12 0 2.6 r6.5 r0 l;basin1 3.9 6.5 r1.7 r0 o;chair 6.3 7.9 2.9 4.5 n;%s;bed3 r3 r0 r6.6 r0 r"%('d r2 r.2 0 1.6 n' if n==8 else 'w r2.2 r0 0 1.8 n'))
        else: lay(D,i,'s' if n in(6,4,2) else 'p','f',"d 0 2 0 1.6 n;bed1 0 3 r6.6 r0 l;chair 3.3 4.9 3 4.6 n;basin1 4 6.6 r1.7 r0 o;w r2.2 r0 0 1.8 n;bed3 r3 r0 r6.6 r0 r")
    # ---- first class pantry behind the saloon
    D.remove(184,132,178,16); D.rect(1184,'PRINTER',-45.9,-34.8,-192.3,-186.85,'Printer’s room',ins=False); D.door(1184,14,-34.6,-189.5,2.2,'guess'); D.names[127]='Chief second class steward’s or saloon steward’s office (lettered STEW OFF)'
    D.room(1132,'SALOONBAR',[(33.1,-188.8),(45.8,-188.8),(45.8,-177.7),(36.4,-177.7),(36.4,-183.1),(34.5,-183.1),(34.5,-185.8),(33.1,-185.8)],'Saloon bar',ins=False)
    D.room(1016,'SERVEPASS',[(20.4,-207.8),(32.75,-207.8),(32.75,-185.45),(34.15,-185.45),(34.15,-182.75),(36.05,-182.75),(36.05,-177.35),(45.7,-177.35),(45.7,-171.4),(10.3,-171.4),(10.3,-180.3),(19.8,-180.3),(20.4,-180.7)],'Serving passage of the saloon, starboard',ins=False); D.names[14]='Serving passage of the saloon, port'
    D.rect(1178,'COLDSTORE',29.95,35.45,-227.7,-220.1,'Cold store',ins=False)
    drop((14,7),(14,127),(20,214),(101,57),(158,9),(147,7),(173,218),(115,7),(132,7),(57,9),(77,9))
    D.door(127,14,-41.0,-177.45,2.3); D.door(1132,1016,36.2,-180.4,2.3); D.door(14,7,-13.4,-180.95); D.door(1016,7,14.7,-180.55); D.door(101,7,-33.2,-222.0); D.door(158,7,-26.1,-228.5); D.door(147,7,-15.2,-218.7); D.door(173,7,13.5,-218.8); D.door(1178,7,31.9,-219.2,2.1); D.door(115,7,41.5,-218.55); D.door(77,9,29.0,-233.2)
    # ---- galley
    D.remove(207,237,201,87); D.rect(1207,'CHEFOFFICE',-45.8,-38.3,-245.9,-239.95,'Chef’s office',ins=False); D.door(1207,9,-38.05,-242.0,2.3); D.rect(1201,'CASING',-3.65,6.95,-273.65,-268.25,ins=False); redo(D,1087,'COAL','Galley coal')
    drop((67,9),(71,275),(71,235),(185,9),(175,9),(130,8),(73,58),(60,149),(191,8),(149,17),(149,58),(17,58),(17,8),(195,235),(8,19),(19,111),(229,8),(195,19))
    D.door(67,9,28.4,-244.7); D.door(71,9,28.4,-265.8); D.door(36,9,28.4,-254.6); drop((36,9)); D.door(185,9,-31.0,-264.8); D.door(1087,9,-41.5,-264.85,2.45,'guess'); D.names[185]='Galley coke'; D.names[67]='Galley coal'; D.names[36]='First class galley scullery'; D.names[71]='Vegetable preparing room'
    D.door(175,8,19.45,-276.2); D.door(130,8,19.5,-284.7); D.door(60,8,-22.55,-280.2); D.door(191,8,-22.4,-318.4); D.door(17,8,-22.5,-309.8); D.door(229,8,-43.0,-318.6,2.2,'guess')
    # ---- second class china: two rooms
    D.remove(73); D.rect(1073,'CHINA',10.3,19.3,-301.7,-295.7,'Second class china',ins=False); D.rect(1305,'CHINA',10.3,19.3,-295.3,-288.5,'Second class china',ins=False); D.door(1073,8,19.5,-299.1); D.door(1305,8,19.5,-291.7); D.door(58,26,-3.0,-292.6,2.4,'guess'); D.names[58]='Emergency dynamos'
    # ---- hospital
    D.remove(96); D.room(1096,'HOSPITALINF',[(33.95,-329.0),(45.1,-329.0),(45.1,-319.25),(35.55,-319.25),(35.55,-321.85),(33.95,-321.85)],'Infectious hospital',ins=False); D.door(1096,19,35.35,-320.4,2.2); D.door(111,19,35.35,-317.8,2.2); D.names[111]='Infectious hospital'
    for i,x,y in((195,27.2,-277.35),(235,31.9,-277.3),(275,34.7,-277.6)): D.door(i,19,x,y,2.0,'guess')
    drop((186,19),(239,19)); D.door(186,19,27.6,-321.75,2.1,'guess'); D.door(239,19,32.2,-321.7,2.0,'guess')
    # ---- second class cabins
    D.remove(273,53,274,54,59,266); s4=lambda i,P,old:D.room(i,'S4',P,'Second class cabin, four berths',ins=False)
    s4(1273,[(23.3,-433.4),(31.3,-433.4),(31.3,-424.0),(41.25,-424.0),(41.25,-421.75),(23.3,-421.75)],0); D.door(1273,5,26.7,-433.6); D.door(252,1273,25.1,-421.6,2.0,'guess'); drop((252,51))
    s4(1274,[(23.3,-459.3),(30.75,-459.3),(30.75,-450.75),(40.45,-450.75),(40.45,-448.05),(23.3,-448.05)],0); D.door(1274,5,27.1,-459.55); D.remove(165,152); D.rect(1165,'S2',15.3,22.95,-433.15,-426.0,ins=False); D.rect(1152,'S2',14.7,22.95,-459.35,-451.95,ins=False); D.door(1165,5,18.6,-433.3); D.door(1152,5,18.2,-459.55)
    s4(1059,[(-22.3,-459.95),(-22.3,-448.95),(-40.6,-448.95),(-40.6,-451.85),(-30.1,-451.85),(-30.1,-459.95)],0); D.door(1059,5,-26.2,-460.15)
    drop((5,88),(5,145),(146,269),(146,250),(187,269),(194,270),(139,243),(162,241),(144,5),(103,251),(126,54),(138,5),(5,18),(269,268),(270,18),(270,267),(268,11),(267,11),(15,31),(148,5),(160,5),(54,5))
    D.door(88,5,30.9,-462.6); D.door(148,5,-14.65,-423.3); D.door(160,5,-13.6,-450.1); D.door(251,5,-38.05,-435.7,2.0,'guess'); D.door(250,5,-35.35,-473.4,1.9,'guess'); D.door(138,121,-.35,-474.2,2.2); D.door(5,18,-12.6,-477.0)
    for i in(243,241): redo(D,1000+i,'TRUNK','Pipe and air trunk between two cabins')
    # ---- second class lavatories behind the bulkhead, third class entrance and after cabins
    for i,nm in((269,'Second class gentlemen’s lavatory'),(270,'Second class ladies’ lavatory')): redo(D,1000+i,'S-LAV',nm); D.new[1000+i]['n']=D.old[i].get('n','')
    D.door(1269,5,-19.3,-476.75,2.3); D.door(1270,5,18.6,-476.8,2.3); D.door(18,11,-.5,-505.75,2.6,'guess'); redo(D,1015,'VOID','Space under the steering gear, round the rudder trunk')
    # ---- bow: firemen's lobby with the two spiral stairs is one room; the open space with both hatches
    D.remove(28,29,3,64,205); D.room(1028,'CREWCORR',[(-27.6,224.6),(-27.6,223.1),(-18.7,223.1),(-17.4,222.0),(-16.7,220.0),(-11.8,220.0),(-11.8,214.7),(-9.7,214.7),(-9.7,212.75),(12.7,212.75),(12.7,219.7),(17.1,219.7),(17.1,222.3),(18.6,222.9),(27.0,222.9),(27.0,224.6)],'Firemen’s lobby, with the spiral stairs down to the firemen’s passage',ins=False)
    D.door(1028,13,-12.3,225.0); D.door(1028,12,13.0,225.0); D.door(1028,30,-19.9,222.85,2.3); D.door(1028,27,20.5,222.75,2.3); drop((3,30),(3,27))
    D.room(1003,'T-OPENSPACE',[(-40.35,133.35),(-2.95,133.35),(-2.95,135.5),(2.75,135.5),(2.75,133.2),(40.85,133.2),(40.75,148.0),(38.25,168.7),(35.7,188.0),(33.4,200.0),(32.1,206.95),(9.75,206.95),(9.75,204.6),(-4.95,204.6),(-4.95,212.4),(-9.9,212.4),(-9.9,207.2),(-32.5,207.2),(-33.9,200.0),(-35.95,188.0),(-38.35,168.7),(-40.3,148.0)],'Third class open space',ins=False,
        holes=[[(16.7,141.1),(16.7,149.2),(26.4,149.2),(26.4,141.1)],[(15.1,193.3),(15.1,203.5),(23.7,203.5),(23.7,193.3)],[(-22.8,193.2),(-22.8,203.2),(-14.7,203.2),(-14.7,193.2)],[(-25.7,141.1),(-25.7,150.6),(-16.5,150.6),(-16.5,141.1)],[(-10.1,148.1),(-10.1,160.0),(10.1,160.0),(10.1,148.1)],[(-9.9,168.5),(-9.9,185.8),(10.6,185.8),(10.6,168.5)]])
    D.rect(1064,'HATCH',-9.8,9.8,148.4,159.7,'Bunker hatch',ins=False); D.rect(1306,'HATCH',-9.6,10.3,168.8,185.5,'Number 2 cargo hatch',ins=False); D.rect(1205,'LOCKER',4.75,9.4,205.0,212.4,'Small room lettered T.R.S. on the 1911 plan',ins=False); D.door(1205,1003,6.4,204.8,2.2)
    # ---- fan shafts
    trunks(D,[(212,211),(206,208),(204,244),(167,203),(214,240)],1400); D.new[1400]['p']=[[x,min(y,86.05)] for x,y in D.new[1400]['p']]; redo(D,1108,'TRUNK',FANTR)
    # ---- what the great rooms need
    p=lambda x,y,u,n,w,k,note,h=6.62:dict(to='deckD',c=[x,y,0],u=u,n=n,w=w,h=h,k=k,note=note); X,Y=[1,0],[0,1]
    D.x['great']={'recep':dict(claim=[[-45.6,-57.0],[45.6,-57.0],[45.6,-3.2],[-45.6,-3.2]],portals=[],note='Cut the claim at y -3.2. Open to dlobby from x -29.5 to 28.95; outside of that a wall. Double doors to the saloon at x -13.45 and 13.3, 5.4 ft wide (both plans).'),
        'dlobby':dict(claim=[[-29.5,-3.2],[28.95,-3.2],[28.95,11.85],[18.05,11.85],[18.05,27.05],[-18.4,27.05],[-18.4,11.85],[-29.5,11.85]],portals=[p(-29.65,5.0,Y,[1,0],4.8,'door','double doors to the port vestibule: place DEC11 (P), two leaves from a modern plan (S)'),p(29.1,5.0,Y,[-1,0],4.8,'door','double doors to the starboard vestibule'),p(-18.6,20.2,Y,[1,0],6.0,'open','arched opening to the port vestibule and the cabins (DEC11, P; width G)',7.4),p(18.2,20.2,Y,[-1,0],6.0,'open','arched opening, starboard',7.4)],
            sofas=[[-14.5,-8.0,24.3,26.6,'f'],[-3.3,2.3,24.3,26.6,'f'],[8.4,15.2,24.3,26.6,'f'],[-27.5,-21.0,9.5,11.7,'f'],[20.5,27.0,9.5,11.7,'f']],chairs=[[-16.5,25.4],[-5.7,25.4],[5.5,25.4]],note='The lobby runs on to the wall of the cabin block: no wall and no cross passage ahead of the lifts (DEC11, P). Sofas and chairs from DEC11.'),
        'saloon':dict(portals=[p(-13.45,-171.55,X,[0,1],5.4,'door','pair of swing doors to the serving passage, port'),p(13.3,-171.2,X,[0,1],5.0,'door','pair of swing doors to the serving passage, starboard')],note='Only one pair of swing doors on each side, next to the casing. The 1911 plate has a second pair at x 26 to 34; DEC11 (P) draws the bulkhead whole there with tables for four against it, as Andrews had proposed after Olympic’s first voyage.'),
        'galley_dining2':[p(x,-329.6,X,[0,1],2.45,'door','service door between the working passage and the second class saloon (1911 plate, P)') for x in(-23.6,-12.7,13.4,21.7)]}
    D.x['great_key']='claim: outline on D Deck; portals in the form of plans/rooms/*.json, ship feet. For the builders of the great rooms.'
    D.x['doors_across']=[dict(room=8,x=21.9,y=-316.6,u=X,w=2.45,note='door across the starboard working passage'),dict(room=19,x=26.4,y=-316.5,u=X,w=2.3,note='door between the general and the infectious hospital; the wall runs on to x 35.3 under the stair')]
    D.x['fittings']={'14':dict(screens=[[-34.4,-26.2,-175.3],[-15.9,-10.6,-176.2]],counter=[-28.0,-210.0,-181.3]),'1016':dict(screens=[[25.2,33.6,-174.8],[10.6,15.7,-175.9]],counter=[26.8,-205.3,-179.3]),'key':'1911 plate (P): screens stand athwartships in front of the doors to the saloon: x from, x to, y. counter: a line drawn fore and aft at x, y from, y to, one to each serving passage. The screens before the outer doors go with those doors, which Titanic did not have. The long walls of the serving passages have no doors on the plate and may be counters (G).',
        '9':dict(hoist=[-38.1,-35.0,-264.9,-261.8],pillar=[-21.6,-18.9,-264.6,-261.6],partition=[-46,-41,-254.0]),'1006':'sideboard on the after wall, folding gate and sliding windows at the gangway doors (S)','1004':'the same (S)','1003':dict(frames=[[-40.5,-35.3,148.0],[-38.2,-32.3,168.7],[-34.2,-28.6,200.0],[40.6,34.8,147.3],[38.2,32.3,168.7],[33.4,28.7,200.0]],key='web frames standing out from the ship’s side: x from, x to, y')}
    D.x['shell_doors']=[[s,y,5.6,'first class gangway doors, two leaves'] for s in 'PS' for y in(6.1,17.1)]
    D.win={'P':[[-48.9,1.2],[-28.3,1.8],[-7.1,4.2],[29.2,1.4],[35.1,1.4],[41.0,1.4],[47.9,1.4],[52.1,1.4],[55.1,1.4],[62.2,1.4],[67.6,1.4],[75.3,1.4],[79.0,1.4],[82.0,1.4],[88.9,1.4],[94.9,1.4],[102.1,1.4],[107.3,1.4],[110.3,1.4],[115.1,1.4],[122.2,1.4],[129.8,1.4]],
           'S':[[-54.3,2.7],[-48.7,1.2],[-41.8,4.3],[-7.2,3.5],[29.2,1.4],[34.4,1.4],[40.6,1.4],[48.2,1.4],[52.1,1.4],[55.0,1.4],[61.7,1.4],[67.5,1.4],[74.5,1.4],[79.0,1.4],[81.9,1.4],[89.1,1.4],[94.8,1.4],[101.9,1.4],[107.2,1.4],[110.1,1.4],[114.7,1.4],[122.2,1.4],[129.6,1.4]]}
    # the small house on the centre line aft: the escape trunk ahead, the way down to the stern stores behind a door in the after end
    D.remove(253,259); D.rect(1253,'STAIRWELL',-2.25,1.6,-522.,-517.98,'Escape from the shaft tunnel',ins=False); D.rect(1254,'STAIRWELL',-2.25,1.6,-527.93,-524.6,'Ladder to the stern stores',ins=False)
    D.door(1253,11,-2.42,-519.4,2.2,'guess'); D.door(1254,11,-.3,-528.1,2.3)
    D.notes=D_NOTES+['Small house on the centre line aft (y -528.3 to -517.7): a door in its after end (1911 plate, P); the boxes of the same size under it on E and F Deck stand in the stern stores, which have no door drawn, so the way down to them is taken to be here (ladder: guess). The fore part is the shaft tunnel escape; the centre line had cut it in two, and its door on this deck is a guess.']
    return D
DECKS['D']=D_
# ------------------------------------------------------------------ E Deck (so far only the stores hoist and the musicians; the first four doors are the coordinator's)
# E Deck laid over the 1911 plate door by door: where lettering crosses a wall the tracing had read a door, and it had cut rooms along lettering and along the centre line
E_POLY={"1000":[[[-29.64,-192.4],[-29.64,-203.29],[-15.45,-203.29],[-15.45,-197.77],[-14.95,-197.4],[5.2,-197.4],[6.66,-194.77],[-4.51,-194.77],[-4.51,-192.81],[-3.46,-192.81],[-3.46,-191.88],[-9.94,-191.88],[-10.32,-191.41],[-10.32,-122.12],[-9.82,-121.72],[10.08,-121.72],[10.08,-114.7],[-9.92,-114.7],[-10.29,-114.4],[-10.29,-105.64],[-9.75,-105.34],[-0.68,-105.34],[-0.68,-97.69],[-10.06,-97.69],[-10.06,131.89],[-8.7,133.08],[-2.03,133.08],[-2.03,134.88],[-0.07,134.88],[-0.07,147.56],[-8.63,147.56],[-9.31,148.26],[-9.31,158.05],[-7.91,159.35],[-0.02,159.35],[-0.02,161.61],[-8.97,161.61],[-9.4,162.31],[-13.77,162.31],[-13.77,156.59],[-21.13,156.59],[-21.13,153.98],[-24.14,153.98],[-24.14,151.18],[-14.29,151.18],[-14.29,143.61],[-16.37,143.61],[-16.37,141.8],[-39.12,141.8],[-39.12,133.07],[-28.48,133.07],[-28.48,123.98],[-29.04,123.15],[-40.63,123.15],[-40.63,121.02],[-28.62,121.02],[-28.4,120.8],[-28.4,109.25],[-29.38,108.58],[-41.9,108.58],[-41.9,106.72],[-28.33,106.72],[-28.33,96.99],[-25.64,96.99],[-25.64,106.05],[-25.11,106.57],[-17.99,106.57],[-17.99,5.96],[-18.72,5.05],[-23.27,5.05],[-23.27,0.94],[-19.52,0.94],[-18.71,0.0],[-18.71,-79.1],[-18.65,-79.1],[-18.65,-95.65],[-18.6,-95.65],[-18.6,-169.77],[-19.31,-170.97],[-45.51,-170.97],[-45.51,-173.83],[-20.68,-173.83],[-20.11,-174.4],[-20.11,-186.44],[-24.16,-186.44],[-24.16,-189.69],[-45.65,-189.69],[-45.65,-192.4]],[[-25.82,123.6],[-26.14,124.08],[-26.14,132.51],[-25.64,133.01],[-23.81,133.01],[-23.81,131.85],[-17.66,131.85],[-17.66,108.48],[-25.83,108.48],[-26.15,108.9],[-26.15,120.53],[-25.5,121.17],[-24.06,121.17],[-24.06,123.6]]],"1001":[[[10.31,122.9],[-4.75,122.9],[-4.75,120.6],[0.27,120.6],[0.27,120.27],[7.64,120.27],[7.64,110.71],[18.15,110.71],[18.71,110.13],[18.71,102.08],[6.62,102.08],[6.62,100.0],[18.18,100.0],[18.59,99.72],[18.59,28.92],[8.33,28.92],[8.33,20.69],[-9.64,20.69],[-9.64,11.38],[18.34,11.38],[18.34,-12.07],[9.83,-12.07],[9.83,-3.34],[3.72,-3.34],[3.72,-12.02],[-0.11,-12.02],[-0.11,-19.94],[22.61,-19.94],[22.61,-12.17],[44.72,-12.17],[44.72,-9.31],[22.65,-9.31],[22.65,12.3],[42.03,12.3],[42.03,13.31],[43.47,13.31],[43.47,15.25],[22.77,15.25],[22.77,39.83],[44.18,39.83],[44.18,42.39],[22.9,42.39],[22.9,65.24],[23.51,65.64],[41.72,65.64],[41.72,68.72],[23.45,68.72],[23.05,69.05],[23.05,92.9],[23.46,93.22],[40.79,93.22],[40.79,96.04],[23.02,96.04],[23.02,120.18],[23.39,120.54],[41.9,120.54],[41.9,122.92],[23.5,122.92],[22.95,123.48],[22.95,132.37],[19.15,132.37],[19.15,117.4],[14.5,117.4],[14.5,116.65],[10.74,116.65],[10.31,117.18]],[[10.1,21.02],[10.1,26.83],[10.56,27.13],[18.34,27.13],[18.34,21.02]]],"1007":[[[-0.3,-327.8],[-0.3,-327.61],[10.45,-327.61],[10.45,-331.06],[29.03,-331.06],[29.03,-328.08],[27.49,-328.08],[26.65,-327.61],[26.65,-318.34],[44.21,-318.34],[44.21,-317.39],[41.79,-317.39],[41.79,-315.77],[27.34,-315.77],[26.58,-315.28],[26.58,-303.33],[44.89,-303.33],[44.89,-300.99],[26.84,-300.99],[26.29,-300.62],[26.29,-276.57],[42.48,-276.57],[42.48,-273.29],[22.27,-273.29],[22.27,-325.14],[1.88,-325.14],[1.88,-312.75],[-0.65,-312.75],[-1.9,-312.74],[-1.9,-325.24],[-9.45,-325.24],[-9.45,-327.72],[-0.7,-327.72],[-0.7,-327.8]]],"1013":[[[-22.2,224.69],[-22.2,224.8],[-25.5,224.8],[-25.5,222.77],[-22.6,222.77],[-22.6,222.66],[-9.12,222.66],[-8.67,222.21],[-8.67,212.57],[11.49,212.57],[11.49,222.11],[26.58,222.11],[26.58,224.32],[11.38,224.32],[11.38,239.33],[1.25,239.33],[1.25,256.28],[-0.95,256.28],[-0.95,236.79],[6.81,236.79],[8.19,235.85],[8.19,225.34],[7.3,224.69]],[[9.31,214.09],[5.38,214.09],[4.63,214.51],[4.63,217.25],[9.31,217.25]],[[-3.22,214.09],[-6.77,214.09],[-7.69,214.76],[-7.69,217.34],[-2.87,217.34],[-2.87,214.52]]],"1010":[[[-36.5,-442.32],[-37.92,-442.32],[-37.92,-444.92],[-12.75,-444.92],[-12.75,-450.49],[-8.65,-450.49],[-8.65,-426.47],[-10.1,-426.47],[-10.1,-395.62],[-14.83,-395.62],[-14.83,-402.18],[-41.15,-402.18],[-41.15,-405.2],[-20.62,-405.2],[-20.14,-405.6],[-20.14,-409.02],[-15.28,-409.02],[-15.28,-417.22],[-19.98,-417.22],[-20.35,-417.82],[-39.26,-417.82],[-39.26,-419.59],[-38.92,-420.19],[-15.14,-420.19],[-15.14,-426.69],[-37.94,-426.69],[-37.94,-429.48],[-12.97,-429.48],[-12.97,-442.11],[-36.5,-442.11]]],"1003":[[[-25.33,-507.61],[-25.33,-509.56],[-17.31,-509.56],[-16.7,-509.59],[-4.59,-509.59],[-4.11,-510.2],[-4.11,-516.41],[-1.39,-516.41],[-1.39,-501.05],[3.59,-501.05],[3.59,-516.34],[6.21,-516.34],[6.21,-509.49],[17.42,-509.49],[17.46,-509.42],[19.8,-509.42],[25.57,-509.39],[26.21,-506.93],[19.16,-506.93],[19.13,-506.98],[6.49,-506.98],[6.49,-500.55],[13.78,-500.55],[13.78,-494.04],[30.42,-494.04],[30.42,-491.63],[13.89,-491.63],[13.89,-478.48],[33.44,-478.48],[33.44,-475.75],[13.68,-475.75],[13.68,-462.03],[14.19,-461.53],[33.39,-461.53],[33.39,-461.45],[36.08,-461.44],[36.08,-458.7],[33.48,-458.7],[33.48,-458.75],[14.0,-458.75],[13.69,-458.44],[13.69,-453.25],[9.77,-453.25],[9.77,-475.92],[-8.4,-475.92],[-8.4,-451.05],[-13.06,-451.05],[-13.06,-459.12],[-13.57,-459.49],[-35.66,-459.49],[-35.66,-462.01],[-13.88,-462.01],[-13.21,-462.38],[-13.21,-476.28],[-32.79,-476.28],[-32.79,-479.14],[-13.37,-479.14],[-13.37,-492.43],[-29.43,-492.43],[-29.43,-494.6],[-13.41,-494.6],[-13.41,-501.0],[-8.47,-501.0],[-8.47,-507.5],[-16.7,-507.5],[-16.7,-507.6]],[[9.85,-483.39],[9.85,-493.98],[-8.36,-493.98],[-8.36,-483.39]]],"1004":[[[1.0,-367.75],[10.59,-367.73],[10.59,-380.44],[1.03,-380.44],[1.03,-383.21],[10.74,-383.21],[10.74,-394.71],[14.72,-394.71],[14.72,-387.16],[20.21,-387.16],[20.21,-385.38],[14.95,-385.38],[14.68,-385.1],[14.68,-371.45],[43.01,-371.45],[43.01,-368.9],[14.57,-368.9],[14.57,-355.48],[43.76,-355.48],[43.76,-346.69],[24.46,-346.69],[24.46,-334.07],[44.41,-334.07],[44.41,-331.54],[19.01,-331.54],[19.01,-341.34],[10.33,-341.34],[10.33,-345.8],[3.59,-345.8],[3.59,-346.66],[-1.92,-346.66],[-2.38,-345.88],[-9.58,-345.88],[-9.58,-355.72],[10.0,-355.72],[10.42,-356.15],[10.42,-365.56],[-6.85,-365.56],[-6.85,-367.75]]],"1002":[[[26.94,-203.23],[26.94,-194.67],[27.64,-193.88],[45.37,-193.88],[45.37,-191.57],[22.39,-191.57],[22.39,-167.75],[42.0,-167.75],[42.0,-164.93],[22.43,-164.93],[22.43,-146.25],[42.33,-146.25],[42.33,-143.81],[22.39,-143.81],[22.39,-118.77],[41.87,-118.77],[41.87,-116.49],[22.5,-116.49],[22.5,-92.22],[41.59,-92.22],[41.59,-90.08],[22.93,-90.08],[22.44,-89.33],[22.44,-87.32],[22.2,-87.13],[18.13,-87.13],[18.13,-93.28],[6.97,-93.28],[6.97,-104.66],[10.01,-104.66],[10.33,-104.26],[17.43,-104.26],[18.13,-104.79],[18.13,-124.66],[17.01,-125.25],[10.76,-125.25],[10.04,-124.79],[10.04,-122.09],[6.65,-122.09],[6.65,-127.23],[17.6,-127.23],[18.33,-127.86],[18.33,-191.5],[17.73,-191.83],[2.74,-191.83],[2.74,-194.17],[18.22,-194.17],[18.22,-203.23]],[[10.64,-102.09],[10.05,-101.65],[10.05,-96.02],[10.43,-95.55],[18.2,-95.55],[18.2,-101.22],[17.71,-102.09]]],"1012":[[[26.78,-203.6],[22.97,-203.6],[22.97,-272.4],[27.03,-272.4],[27.03,-263.95],[42.27,-263.95],[42.27,-261.05],[27.58,-261.05],[27.23,-260.76],[27.23,-236.94],[42.89,-236.94],[42.89,-234.38],[27.56,-234.38],[27.18,-234.0],[27.18,-215.58],[45.3,-215.58],[45.3,-213.14],[27.47,-213.14],[26.78,-212.54]]]}
# rooms whose traced walls had jogs at lettering, door arcs or the dashed waterline, where the plate draws straight walls
E_JOG={"58":[[11.83,221.67],[27.05,221.67],[28.45,215.06],[28.75,215.06],[29.78,211.03],[29.78,209.04],[11.83,209.04]],"106":[[25.94,141.44],[25.94,149.9],[39.0,149.9],[39.0,144.99],[40.32,144.99],[40.32,141.44]],"257":[[-19.07,-95.98],[-19.07,-104.87],[-24.7,-104.87],[-24.7,-95.98]],"190":[[18.49,-331.7],[18.49,-340.91],[10.47,-340.91],[10.47,-331.7]],"85":[[-44.02,-346.6],[-44.02,-331.98],[-35.5,-331.98],[-35.5,-341.19],[-34.94,-341.95],[-32.35,-341.95],[-32.35,-346.6]],"355":[[-24.83,-410.98],[-24.83,-405.6],[-20.57,-405.6],[-20.57,-410.98]],"342":[[-25.18,-405.66],[-25.18,-411.03],[-30.21,-411.03],[-30.21,-405.66]],"139":[[27.92,-434.84],[27.92,-426.3],[39.33,-426.3],[39.33,-434.84]],"134":[[14.63,-428.71],[14.63,-426.36],[22.27,-426.36],[22.27,-438.25],[13.67,-438.25],[13.67,-429.74]],"360":[[-12.94,-445.2],[-12.94,-450.45],[-17.09,-450.45],[-17.09,-445.2]]}
# Scotland Road between bulkheads K and L, and between L and M
E_ROAD={"1501":[[[-45.28,-268.94],[-45.28,-273.0],[-22.91,-273.0],[-22.91,-203.64],[-29.64,-203.64],[-29.64,-212.82],[-45.64,-212.82],[-45.64,-214.82],[-29.97,-214.82],[-29.69,-215.19],[-29.69,-252.46],[-30.18,-252.85],[-34.53,-252.85],[-34.53,-257.14],[-30.96,-257.14],[-30.47,-257.63],[-30.47,-268.47],[-31.17,-268.94]]],"1502":[[[-10.22,-331.17],[-10.22,-273.35],[-45.28,-273.35],[-45.28,-275.92],[-28.9,-275.92],[-27.48,-276.64],[-26.33,-278.02],[-26.33,-281.2],[-16.44,-281.2],[-16.44,-331.17]]]}
E_BOX={300:(-24.9,-19.15,-161.8,-155.4),366:(-9.65,-4.65,-306.45,-300.75),341:(-9.48,2.15,-331.23,-328.04),194:(-45.6,-36.15,-223.25,-215.4),303:(-35.8,-30.45,-223.1,-215.3),251:(-45.7,-36.3,-212.5,-206.7),253:(-9.6,-5.9,27.8,41),391:(-9.3,-5.2,108.45,111.05),413:(27.4,45.2,-212.78,-204.1),340:(4.45,9.13,102.45,108.01),
 411:(-9.7,4.4,-380.25,-368.2),372:(-9.68,-4.25,-383.05,-380.65),382:(-3.9,.7,-383.05,-380.65),255:(2.75,10.3,-402.85,-395.6),264:(-9.7,2.4,-402.85,-395.6),362:(-1.05,3.25,-523.1,-505.05),378:(-1.05,3.25,-504.7,-501.25),345:(-9.5,-.05,-276.3,-273.5),357:(-9.67,9.88,-358.45,-356.25),203:(32.4,42.2,-394.45,-385.3)}
E_OUT={398:[(-45.35,-95.59),(-19,-95.59),(-19,-79.05),(-42.03,-79.05),(-42.03,-80.26),(-45.3,-80.26)],406:[(-9.63,-310.2),(-1.7,-310.2),(-1.7,-312.2),(10.15,-312.2),(10.15,-300.55),(-4.3,-300.55),(-4.3,-306.8),(-9.63,-306.8)],299:[(-44.85,-304.2),(-36.59,-304.2),(-36.59,-297.85),(-44.9,-297.85)],
 272:[(-9.35,86.7),(-5.55,86.7),(-5.55,93.05),(-6.6,93.05),(-6.6,99.3),(-9.35,99.3)],127:[(-8.98,120.6),(-5.1,120.6),(-5.1,123.35),(-.13,123.35),(-.13,132.52),(-8.98,132.52)],108:[(-.96,108.36),(9.16,108.36),(9.16,110.35),(7.33,110.35),(7.33,119.88),(-.96,119.88)],
 216:[(-6.1,200.3),(1,200.3),(1,203.65),(2.95,203.65),(2.95,207.9),(-6.1,207.9)],
 19:[(-18.33,-523.74),(-18.33,-524.76),(-16.02,-528.76),(-9.66,-536.79),(-4.32,-541.42),(-1.22,-543.49),(2.1,-543.11),(4.35,-541.75),(10.73,-536.24),(16.32,-529.6),(19.4,-524.33),(19.4,-523.54),(2.87,-523.54),(2.87,-526.95),(-1.3,-526.95),(-1.3,-523.74)],
 235:[(-5.75,-450.43),(-3.23,-450.43),(-3.23,-438.73),(-8.09,-438.73),(-8.09,-447.35),(-5.75,-447.35)],412:[(-7.35,-395.05),(4.5,-395.05),(4.5,-383.5),(-9.7,-383.5),(-9.7,-392.35),(-7.35,-392.35)],246:[(4.75,-380.2),(10.1,-380.2),(10.1,-373.15),(7.95,-373.15),(7.95,-374.95),(4.75,-374.95)],377:[(4.75,-374.6),(7.6,-374.6),(7.6,-372.8),(10.1,-372.8),(10.1,-368.2),(4.75,-368.2)],
 419:[(-2.8,-450.3),(9.4,-450.3),(9.4,-448.3),(5.8,-448.3),(5.8,-444.8),(-2.8,-444.8)],252:[(9.79,-450.2),(22.33,-450.2),(22.33,-446.14),(13.49,-446.14),(13.49,-448.17),(9.79,-448.17)]}
# pairs of rooms between which the plate draws no door (or draws it elsewhere: then it comes back below)
E_FALSE='''26 34,89 26,283 89,231 132,34 23,51 23,51 32,32 401,24 401,35 82,257 35,35 28,28 33,33 404,400 404,323 400,323 0,300 400,300 0,400 0,88 92,88 0,92 0,87 96,87 0,96 0,157 0,157 210,226 210,319 226,65 319,65 265,265 210,197 0,165 27,27 0,194 27,303 27,303 0,251 0,
 78 406,244 97,256 247,406 243,406 247,80 243,80 7,286 7,383 341,413 12,413 107,421 306,307 421,405 1,253 405,205 258,205 195,395 258,313 297,297 1,276 340,340 408,391 408,314 180,225 314,108 1,160 0,127 0,268 0,268 288,414 268,414 288,414 0,267 2,410 0,410 260,266 410,302 410,2 285,271 2,248 261,248 0,0 2,0 221,221 2,209 2,
 95 36,95 14,58 6,83 36,83 13,354 36,20 22,22 18,18 13,106 397,397 403,397 6,403 6,402 172,402 14,278 326,278 1,216 36,216 6,270 0,294 6,159 6,
 234 4,61 4,190 4,117 9,117 237,203 60,134 8,164 8,169 9,196 10,235 419,235 325,236 419,245 8,246 377,246 4,255 8,255 344,264 10,284 10,304 252,305 325,305 8,310 420,310 4,316 10,324 344,324 4,346 10,355 10,372 412,409 9,411 9,411 372,411 4,412 264,412 245,412 9,420 289,
 419 259,419 325,229 10,240 10,242 10,281 10,332 10,347 10,342 10,357 4,363 4,360 10,382 412,411 375,375 8,252 280,345 0,112 3,150 3,145 3,174 3,232 3,120 150,120 370,131 3,292 3,215 3,128 3,298 3,308 3,367 105,362 3,374 3,19 104,385 83'''
# what stands there instead: a, b, x, y, width, p = read on the plate, k = the traced door nearest to it stays, d = gap in the wall on DEC11, g = guess
E_DOORS='''26 0 -18.6 52.6 2.45 p,210 0 -16.8 -296.2 2.3 p,283 0 -18.4 71.9 2.2 g,323 400 -22 -164.9 2.1 g,300 400 -22 -161.9 2.1 g,400 0 -18.8 -163.3 2.45 p,88 0 -29.1 -189.2 2.45 g,92 0 -33 -174.3 2.45 g,87 0 -34.3 -192.7 2.45 p,96 0 -34.2 -212.5 2.45 p,157 210 -22.4 -297.8 2.45 p,
 226 210 -38.3 -294.8 2.45 g,197 0 -37.6 -267.8 2.45 p,165 27 -38.6 -252.5 2.45 p,27 0 -33.3 -252.5 2.45 p,194 0 -41.2 -215.1 2.45 p,303 0 -32.6 -215.1 2.45 p,251 0 -41.4 -212.7 2.45 p,78 0 -10.1 -296 2.45 g,244 7 -2 -319.1 2.2 d,256 7 -2 -315.6 2.2 d,406 7 .2 -312.5 2.3 p,243 7 2 -317.9 2.2 d,
 80 7 18.3 -325 2.45 d,286 7 8.6 -325 2.2 d,413 12 31.2 -213 2.45 d,306 12 31.6 -215.9 2.1 d,307 12 40.8 -215.9 2.1 d,405 1 8.3 22.8 2.45 d,258 1 11.6 29.1 2.1 d,395 1 9.4 29 1.5 g,297 1 10.7 99.7 2.2 d,313 1 14.1 99.8 2 d,340 1 7 102.3 2.2 d,276 1 10.9 102.2 2 d,108 1 4.3 119.9 2.45 p,
 160 1 -3 120.25 2.1 p,127 1 -4.9 121.75 2.1 p,268 0 -10.3 -134 2.45 p,288 0 -9.9 -126.5 2.3 g,267 2 11.7 -127.7 2.1 d,302 2 8.1 -93 2.1 d,285 2 12 -95.5 2.1 d,271 2 12 -92.9 2.1 d,248 0 -2.4 -197.7 2.45 g,221 2 17.9 -201.6 2.45 p,209 2 17.9 -174.3 2.45 p,
 95 14 -22.5 199.2 2.45 k,83 13 -9.1 220.5 2.45 k,354 83 -15 215.5 2.3 g,18 13 9.7 239.8 2.45 k,22 13 .15 256.45 2 p,397 6 23.1 152.8 2.45 k,403 6 24.4 182.8 2.45 k,159 6 26.5 197.7 2.45 k,216 6 1.2 201.8 2.45 p,270 0 -6 161.9 2.45 p,294 6 8.3 161.9 2.45 p,
 234 4 14.91 -358.67 2.45 k,61 4 28.85 -334.59 2.45 k,61 4 35.64 -346.21 2.45 k,190 4 19.01 -334.22 2.45 k,117 9 -32.58 -385.39 2.45 k,134 8 16.44 -438.25 2.45 k,164 8 18.39 -407.76 2.45 k,284 10 -17.46 -430.02 2.45 k,169 9 -15.3 -391.5 2.45 p,196 10 -29.6 -441.9 2.45 p,281 10 -16.4 -441.7 2.45 p,
 360 10 -14.5 -445.2 2.1 p,237 10 -35 -402 2.45 p,316 10 -18 -402 2.45 p,229 10 -34.4 -417.4 2.45 p,242 10 -33.5 -405.7 2.45 g,342 10 -28.6 -405.7 2.3 p,355 10 -23.4 -405.7 2.3 p,240 10 -33.3 -420.5 2.45 p,332 10 -27.6 -420.5 2.3 p,347 10 -23 -420.5 2.3 p,346 10 -18.3 -420.5 2.3 p,
 264 8 .3 -403 2.3 p,255 8 10.5 -399.3 2.45 g,412 4 3.1 -383.35 2.2 g,382 4 .9 -381.9 1.9 g,372 9 -9.9 -381.9 1.9 g,396 9 -9.9 -366.7 1.6 g,411 4 -2 -368 2.45 p,246 4 6.7 -380.35 2.3 g,377 4 7.2 -368 2.3 g,310 4 7.2 -365.5 2.3 g,420 4 1 -365.5 2.3 g,289 4 -4.5 -365.5 2.3 g,
 324 4 7.5 -383.4 2.3 g,344 4 10.5 -392.4 2.3 g,409 9 -27.2 -382.5 2.45 p,419 8 6 -446.4 2.2 g,325 419 1.2 -444.6 2.3 g,305 8 7.7 -444.8 2.3 g,235 10 -8.4 -444 2.45 g,252 8 11.5 -448 2.3 g,112 3 -22.07 -475.92 2.45 k,150 3 -16.05 -494.94 2.45 k,145 3 18.08 -494.52 2.45 k,
 174 3 23.59 -478.85 2.45 k,232 3 -3.78 -475.55 2.45 k,131 3 -17.5 -492.2 2.45 p,292 3 9.2 -500.7 2.45 p,215 3 29.5 -462 2.45 p,128 3 -26.5 -459.6 2.45 g,298 3 -20.8 -459.6 2.3 g,308 3 -15.6 -459.6 2.3 g'''
# openings of the watertight doors in the passages: a, b, x, y, width. Bulkheads K to O alone rose above E Deck. The plate marks K and L, the inquiry counts two each at K, L, M and N and one at O
E_WTD=((1000,1501,-25,-203.5,3.1),(1002,1012,25.2,-203.4,3),(1501,1502,-25.2,-273.2,3.1),(1012,1007,25.2,-272.85,3),(1502,9,-13.2,-331.5,3.1),(1007,1004,21.9,-331.3,3.1),(9,1010,-12.5,-395.3,3.1),(1004,8,12.7,-395.1,3),(1010,1003,-10.7,-450.8,3))
# their leaves drawn back along the bulkhead, where the passage is wide enough: room, x, y of the back, turn
E_LEAF=((1000,-20.35,-203.29,0),(1002,20.9,-203.23,0),(1501,-29.6,-273.,0),(1007,29.9,-273.29,180),(1007,26.3,-331.06,0))
def e_part(i,y): return i if i!=1000 or y>-203.47 else 1501 if y>-273.2 else 1502
def e_rooms(D):
    M={97:1007,247:1406,383:1341,385:1013,392:1010,370:1003,367:1003,386:1003,375:1004,245:1264,363:1357,374:1362}; D.remove(*M); K={194:'STEWARDESS',341:'S-CORR',264:'PURSEROFFICE',252:'LOCKER',345:'TRUNK',357:'TRUNK',203:'HATCH',362:'CREWCORR'}
    N={362:'Escape way from the shaft tunnel',341:'Lobby of the stair to F Deck',194:'Two stewardesses',366:'Fan store',264:'Assistant purser’s office',419:'Ladies’ lavatory',412:'Ladies’ lavatory',411:'Gentlemen’s lavatory'}
    for i,L in E_ROAD.items(): D.room(int(i),'SCOTLANDROAD',L[0],holes=L[1:],ins=False)
    for i,L in E_POLY.items(): i=int(i); D.remove(i-1000); D.room(i,D.old[i-1000]['k'],L[0],holes=L[1:],ins=False); M[i-1000]=i
    for i,P in{**{int(j):q for j,q in E_JOG.items()},**{i:[(a,c),(b,c),(b,d),(a,d)] for i,(a,b,c,d) in E_BOX.items()},**E_OUT}.items():
        D.remove(i); q=dict(n='200',t='',sd='') if i==127 else dict(n='203',t='',sd='') if i==108 else {}; D.room(1000+i,K.get(i,D.old[i]['k']),P,N.get(i),ins=False,**q); M[i]=1000+i
    D.cab[160]=dict(n='202',t='',s=''); D.cab[154]=dict(n='201',t='',s='')
    D.room(1182,'S-PANTRY',[(4.2,-203.3),(10.07,-203.3),(10.07,-195),(6.93,-195),(5.41,-197.75),(4.2,-197.75)],'Second class pantry',ins=False)
    D.rect(1503,'STAIRWELL',-.95,2.52,-526.6,-523.85,'Ladder to the stern stores',ins=False)
    trunks(D,[(312,295),(315,296),(311,274),(371,336),(287,249),(350,198)],1400); D.x['pieces']=[dict(room=i,piece='wtd_h',x=x,y=y,deg=t) for i,x,y,t in E_LEAF]; return M
def e_doors(D,M):
    bad={tuple(sorted(map(int,q.split()))) for q in E_FALSE.replace('\n','').split(',')}; m=lambda i:M.get(i,i); D.q=[(m(a),m(b),*q) for a,b,*q in D.q]; have={tuple(sorted(q[:2])) for q in D.q}
    for q in D.J['doors']:
        a,b=q['a'],q['b']
        if tuple(sorted((a,b))) in bad: D.drop.append([a,b]); continue
        if (a in M or b in M) and m(a)!=m(b) and not {a,b}-set(M)&set(D.rm):
            if {a,b}&(set(E_BOX)|set(E_OUT)): D.door(m(a),m(b),q['x'] if a!=0 or b!=398 else -18.8,q['y'],q['w'],q['src'])
            else: D.doors.append(dict(q,a=m(a),b=m(b)))   # the passages kept their walls: the door stays where it was read
    for q in E_DOORS.replace('\n','').split(','):
        a,b,x,y,w,s=q.split(); a,b,x,y,w=int(a),int(b),float(x),float(y),float(w)
        if s=='k': t=min((t for t in D.J['doors'] if {t['a'],t['b']}=={a,b}),key=lambda t:math.dist((t['x'],t['y']),(x,y))); D.doors.append(dict(t,a=m(t['a']),b=m(t['b'])))   # k: this one of the traced doors is right, the others between the two rooms are not
        else: D.door(m(a),m(b),x,y,w,'guess' if s=='g' else 'plan')
    D.door(1182,1000,6.05,-196.1,2.1,'guess'); D.door(1503,1019,2.7,-525.2,2.,'guess'); D.q=[(e_part(a,y),e_part(b,y),x,y,*t) for a,b,x,y,*t in D.q]
    for q in D.doors: q['a']=e_part(q['a'],q['y']); q['b']=e_part(q['b'],q['y'])
    for a,b,x,y,w in E_WTD: D.door(a,b,x,y,w); D.wide.add((a,b))
# inner cabins with an arm to the porthole and the outer cabins they enclose, as DEC11 draws them: side of the arm, partition (from the passage wall), centre of the slanting wall at the partition and at the ship's side (from the after wall), doors of the inner and of the outer cabin (from the passage wall), feet. Six arms are up to half a foot wider at the ship's side than drawn, or no sidelight would fit
E_WALL={('3','4'):('a',8.45,4,3.1,3.5,11.7),('5','6'):('f',8.4,8.3,8.95,3.9,15.3),('7','8'):('a',8.1,3.6,2.8,4,12.5),('9','10'):('f',9.5,8.4,8.95,3.5,13.2),('16','17'):('a',9.3,3.5,2.7,3.4,12.9),('18','19'):('f',9.3,8.2,8.95,3.5,13),
 ('20','21'):('a',9.3,3.4,2.9,3.6,13.1),('22','23'):('f',9.4,8.6,9.5,3.6,13.3),('24','25'):('a',9.5,3.4,2.9,3.4,13.5),('28','29'):('a',9.7,3.5,2.9,3.6,13.9),('30','31'):('f',9.8,8.3,8.65,3.8,14.3),('32','33'):('a',9.6,3.5,2.8,3.8,14.1),
 ('34','35'):('f',9.6,8.4,9,3.8,13.8),('36','37'):('a',9.6,3.7,2.9,3.8,13.7),('43','44'):('f',9.5,7.8,9.15,4,13.5),('45','46'):('a',9.4,3.6,2.45,4.1,13.5),('49','50'):('f',9.5,8,8.8,3.8,13.4),('51','52'):('a',9.4,4,2.7,3.9,13.4),
 ('53','54'):('f',9.5,7.8,8.9,3.2,13.4),('64','65'):('a',9.5,4.2,2.45,3.7,13.3),('66','67'):('f',9.5,7,8.2,3.5,13.1),('69','70'):('f',8.4,8.9,8.9,4.2,12.1),('71','72'):('a',8.4,2.9,2.8,4.3,11.9),('73','74'):('f',8.4,9.1,8.9,4.2,12.4),
 ('77','78'):('a',9,3,3,4.1,12.7),('83','84'):('f',9.1,9.1,9,4.4,12.8),('85','86'):('f',8.8,8.6,9.15,4,12.9)}
def e_pairs(D):
    CB=json.load(open(PL+'cabins.json'))['E']; C={v['n']:int(k) for k,v in CB.items()}
    def corridor(x,y):
        for r in [*D.new.values(),*[q for i,q in D.old.items() if i not in D.rm]]:
            P=r['p']; n=len(P); c=False
            if 'CORR' not in r['k']: continue
            for i in range(n):
                (a,b),(p,q)=P[i-1],P[i]
                if (b>y)!=(q>y) and x<a+(y-b)*(p-a)/(q-b): c=not c
            if c: return r['id']
        print('!! no passage at',x,y)
    for (a,b),(s,P,u0,u1,di,do) in E_WALL.items():
        x0,x1,y0,y1=bb(D.old[C[a]]['p']); X0,X1,Y0,Y1=bb(D.old[C[b]]['p']); X1=min(X1,x1+.3); V,V2=x1-x0,X1-x0; S=lambda v:y0+u0+(u1-u0)*(v-P)/(V-P); h=.178; p,q=x0+P-.175,x0+P+.175; D.remove(C[a],C[b])
        if s=='a': I=[(x0,y0),(x1,y0),(x1,S(V)-h),(p,S(P)-h),(p,y1),(x0,y1)]; O=[(q,S(P)+h),(X1,S(V2)+h),(X1,Y1),(q,Y1)]; w,k=y1,1
        else: I=[(x0,y0),(p,y0),(p,S(P)+h),(x1,S(V)+h),(x1,y1),(x0,y1)]; O=[(q,Y0),(X1,Y0),(X1,S(V2)-h),(q,S(P)-h)]; w,k=y0,-1
        for n,G,v in((a,I,di),(b,O,do)):
            i=C[n]; c=CB[str(i)]; D.room(1000+i,'F4' if n in('69','73','83') else D.old[i]['k'],G,ins=False,n=n,t=c['t'],sd=c['s']); t=corridor(x0+v,w+k*.9); t is None or D.door(1000+i,t,x0+v,w+k*.17)
def e_ports(D):
    """sidelights of the starboard side: one in the arm of every inner cabin, one in every outer cabin, one at the end of every cross passage, as DEC11 prints them; its places carried over wall by wall, those of the arms put in the middle of the arm"""
    L=[-329.0, -323.0, -317.0, -310.5, -305.0, -301.8, -295.6, -289.8, -287.2, -281.3, -275.8, -269.1, -262.2, -256.5, -250.3, -247.3, -241.4, -235.5, -229.6, -224.1, -217.7, -214.4, -205.6, -199.7, -193.4, -187.2, -181.5, -179.2, -172.9, -166.7, -150.6, -144.8, -138.5, -133.1, -130.0, -124.1, -117.8, -111.4, -105.8, -103.3, -97.5, -91.6, -85.2, -79.3, -76.2, -70.2, -64.4, -58.6, -52.4, -49.4, -43.1, -37.4, -30.6, -25.0, -22.4, -17.2, 1.4, 8.3, 14.0, 21.1, 26.1, 29.4, 35.0, 41.6, 46.9, 53.2, 55.9, 62.8, 67.8, 72.2, 81.0, 89.4, 94.7, 103.2, 106.8, 109.5, 116.2]; A=[]
    for (a,b),(s,P,*_) in E_WALL.items():
        for r in D.new.values():
            if D.cab.get(r['id'],{}).get('n')==a: X=max(p[0] for p in r['p']); Y=[p[1] for p in r['p'] if p[0]>X-.05]; A.append((min(Y),max(Y)))
    for p,q in A: L=[y for y in L if not p-.3<y<q+.3]+[round((p+q)/2,1)]
    for a,b in((-301.8,-302.1),(-193.4,-192.8),(-37.4,-37),(41.6,41.1)): L[L.index(a)]=b
    D.win={'S':[[y,1.4] for y in sorted(L)+[122.4,129.1]]}
# furniture of the first class and alternative cabins on E Deck as printed on DEC11. Both rooms of a pair are read in the frame of the inner one: u from its after wall, v from the passage wall (feet); r = short of the far wall
def e_furniture(D):
    C={v['n']:int(k) for k,v in json.load(open(PL+'cabins.json'))['E'].items()}; two={n for q in E_WALL for n in q}; C={n:1000+i if n in two else i for n,i in C.items()}; C.update({'200':1127,'201':154,'202':160,'203':1108})
    def lay_in(ref,n,spec,inv=False,P=None,Q=None):   # inv: v runs from the passage wall inwards, for the cabins between the casing and the passage. P: the partition between the two rooms as drawn, Q: as traced (they differ by up to 1 ft); pieces move with it
        a,b,c,d=bb(D.get(C[ref])['p']); out=[]; W=d-c; V=b-a; mv=lambda v:v if P is None else v*Q/P if v<P else Q+(v-P)*(V-Q)/(V-P)
        for it in spec.split(';'):
            if not it.strip(): continue
            w,*q,k=it.split(); q=[((W if j<2 else V)-float(t[1:])) if t[0]=='r' else float(t) for j,t in enumerate(q)]
            y=sorted(q[:2]); x=sorted(q[2:]); m=(x[1]+.2 if k=='o' and x[1]<V-.5 else x[0]-.2 if k=='n' and x[0]>3 and n!=ref and w!='chair' else sum(x)/2); t=mv(m)-m; x=[x[0]+t,x[1]+t]; x=[b-x[1],b-x[0]] if inv else [a+x[0],a+x[1]]; out.append([w,round(x[0],2),round(x[1],2),round(c+y[0],2),round(c+y[1],2),dict(l='a',r='f',n='s' if inv else 'p',o='p' if inv else 's')[k]])
        D.x.setdefault('furn',{})[str(C[n])]=out
    B12=' 0 2.6 n'
    PAIRS={
     ('3','4'):("bed12 0 6.5 0 2.6 n;dt 6.6 9.4 0 1.6 n;w 9.9 12 0 1.9 n;basin1 0 1.7 3.8 6.4 l;chair 3.8 5.4 6.5 8.1 o;bed3 5.6 12.1 5.4 8.3 o;d .9 2.6 r1.6 r0 o",
      "w 4 5.8 8.7 10.1 l;w 4 5.8 10.2 11.6 l;bed12 5.6 12.1 8.6 11.2 n;basin1 3.7 5.4 13 15.6 l;chair 6.5 8.1 14 15.6 n;dt r1.6 r0 13.3 16.1 r;w 3.4 5.2 r1.9 r0 o;bed3 5.5 12.1 r2.9 r0 o"),
     ('5','6'):("w 0 1.8 0 1.9 n;dt 2 4.7 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 3.8 6.4 r;bed3 0 6.5 5.4 8.3 o;chair 6.2 7.8 6.5 8.1 o;d r2.6 r.7 r1.6 r0 o",
      "bed12 0 6.5 8.6 11.2 n;w 6.4 8.2 8.6 10 r;w 6.4 8.2 10.1 11.5 r;dt 0 1.6 11.6 14.3 l;chair 4.3 5.9 14.3 15.9 n;basin1 7 8.6 13.2 15.8 r;w .3 2.3 r1.8 r0 o;bed3 2.4 8.7 r2.9 r0 o"),
     ('7','8'):("bed12 0 6.5 0 2.6 n;dt 6.8 9.4 0 1.6 n;w 9.9 11.8 0 1.9 n;basin1 0 1.7 3.5 6.1 l;chair 3.7 5.3 6.2 7.8 o;bed3 5.4 11.9 5.1 8 o;d .9 2.6 r1.6 r0 o",
      "w 3.7 5.5 8.4 9.8 l;w 3.7 5.5 9.9 11.3 l;bed12 5.4 11.9 8.4 11 n;basin1 3.6 5.2 13 15.6 l;chair 6.3 7.9 15.3 16.9 n;dt r1.6 r0 13.9 16.6 r;w 3.2 5.2 r1.9 r0 o;bed3 5.3 11.9 r2.9 r0 o"),
     ('9','10'):("w 0 1.8 0 1.9 n;dt 2 4.6 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 3.9 6.5 r;bed3 0 6.5 6.4 9.3 o;chair 6.4 8 7.6 9.2 o;d r2.5 r.6 r1.6 r0 o",
      "bed12 0 6.5 9.7 12.3 n;w 6.5 8.2 9.7 11.1 r;w 6.5 8.2 11.2 12.6 r;basin1 0 1.7 14.6 17.2 l;chair 3.3 4.9 15.5 17.1 n;dt 6.9 8.5 13.3 16 r;bed3 0 6.5 r2.9 r0 o;w 6.7 8.6 r1.9 r0 o"),
     ('16','17'):("bed12 0 6.4 0 2.6 n;dt 6.4 8.9 0 1.6 n;w 9 10.5 0 1.9 n;basin1 0 1.7 3.5 6.1 l;chair 3.2 4.8 7.4 9 o;bed3 r6.5 r0 6.2 9.1 o;d .7 2.4 r1.6 r0 o",
      "w 3.4 5.2 9.5 10.9 l;w 3.4 5.2 11 12.4 l;bed12 r6.5 r0 9.5 12.1 n;basin1 3.2 4.9 13.6 16.2 l;chair 5.9 7.5 15.4 17 n;dt r1.6 r0 14 16.7 r;w 2.8 4.6 r1.9 r0 o;bed3 r6.4 r0 r2.9 r0 o"),
     ('18','19'):("w 0 1.8 0 1.9 n;dt 2 4.7 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 3.4 6 r;bed3 0 6.5 6.1 9 o;chair 6.7 8.3 7.3 8.9 o;d r2.4 r.6 r1.6 r0 o",
      "bed12 0 6.5 9.5 12.1 n;w 6.5 8.2 9.5 10.9 r;w 6.5 8.2 11 12.4 r;basin1 0 1.7 14.6 17.2 l;chair 3.8 5.4 15.9 17.5 n;dt 6.8 8.4 13.5 16.3 r;bed3 .8 7.3 r2.9 r0 o;w 7.4 9 r1.9 r0 o"),
     ('20','21'):("bed12 0 6.5 0 2.6 n;dt 6.8 9.4 0 1.6 n;w 9.8 11.5 0 1.9 n;basin1 0 1.7 3.4 6 l;chair 3.6 5.2 7.4 9 o;bed3 5 11.5 6.2 9.1 o;d .7 2.4 r1.6 r0 o",
      "w 3.4 5.2 9.5 10.9 l;w 3.4 5.2 11 12.4 l;bed12 r6.4 r0 9.5 12.1 n;basin1 3.3 5 14.1 16.7 l;chair 5.4 7 16 17.6 n;dt r1.6 r0 14.7 17.4 r;bed3 3.1 9.6 r2.9 r0 o;w r1.8 r0 r1.9 r0 o"),
     ('22','23'):("w 0 1.8 0 1.9 n;dt 2.1 4.8 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 3.5 6.1 r;bed3 0 6.5 6.2 9.1 o;chair 6.8 8.4 7.4 9 o;d r2.4 r.6 r1.6 r0 o",
      "bed12 0 6.5 9.6 12.2 n;w 6.7 8.5 9.6 11 r;w 6.7 8.5 11.1 12.5 r;dt 0 1.6 14.6 17.4 l;basin1 6.8 8.5 13.8 16.4 r;chair 5.3 6.9 16.6 18.2 n;w .2 2.2 r1.9 r0 o;bed3 2.4 8.9 r2.9 r0 o"),
     ('24','25'):("bed12 0 6.5 0 2.6 n;dt 7.1 10 0 1.6 n;w 10.5 12.3 0 1.9 n;basin1 0 1.7 3.5 6.1 l;chair 3.3 4.9 7.6 9.2 o;bed3 5.7 12.2 6.4 9.3 o;d .5 2.2 r1.6 r0 o",
      "w 3.4 5.2 9.7 11.1 l;w 3.4 5.2 11.2 12.6 l;bed12 5.6 12.1 9.7 12.3 n;basin1 3.3 5 14.7 17.3 l;chair 6.7 8.3 16.8 18.4 n;dt r1.6 r0 14.4 17.2 r;w 2.9 4.8 r1.9 r0 o;bed3 4.9 11.4 r2.9 r0 o"),
     ('28','29'):("bed12 0 6.5 0 2.6 n;dt 6.6 9.2 0 1.6 n;w 9.5 11.3 0 1.9 n;basin1 0 1.7 3.4 6 l;chair 3.4 5 7.8 9.4 o;bed3 r6.4 r0 6.6 9.5 o;d .6 2.3 r1.6 r0 o",
      "w 3.4 5.2 9.9 11.3 l;w 3.4 5.2 11.4 12.8 l;bed12 r6.2 r0 9.9 12.5 n;basin1 3.2 4.9 14.6 17.2 l;chair 5.5 7.1 17.2 18.8 n;dt r1.6 r0 15.3 18.1 r;bed3 2.9 9.3 r2.9 r0 o;w r1.8 r0 r1.9 r0 o"),
     ('30','31'):("w 0 1.8 0 1.9 n;dt 2.3 4.6 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 3.4 6 r;bed3 0 6.4 6.7 9.6 o;chair 6.5 8.1 7.8 9.4 o;d r2.4 r.6 r1.6 r0 o",
      "bed12 0 6.3 10 12.6 n;w 6.3 8.1 10 11.4 r;w 6.3 8.1 11.5 12.9 r;dt 0 1.6 15.6 18.4 l;basin1 6.6 8.3 14.4 17 r;chair 5.2 6.8 17.2 18.8 n;w .2 2.1 r1.9 r0 o;bed3 2.3 8.7 r2.9 r0 o"),
     ('32','33'):("bed12 0 6.5 0 2.6 n;dt 6.7 9.4 0 1.6 n;w 9.9 11.9 0 1.9 n;basin1 0 1.7 3.9 6.5 l;chair 3.6 5.2 7.8 9.4 o;bed3 5.4 11.9 6.5 9.4 o;d .5 2.2 r1.6 r0 o",
      "w 3.5 5.3 9.9 11.3 l;w 3.5 5.3 11.4 12.8 l;bed12 5.4 11.9 9.9 12.5 n;basin1 3.2 4.9 14.4 17 l;chair 5.7 7.3 17.2 18.8 n;dt r1.6 r0 15.5 18.3 r;bed3 3 9.5 r2.9 r0 o;w r2 r0 r1.9 r0 o"),
     ('34','35'):("w 0 1.8 0 1.9 n;dt 2.1 4.7 0 1.6 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 4 6.6 r;bed3 0 6.5 6.5 9.4 o;chair 6.6 8.2 7.7 9.3 o;d r2.4 r.6 r1.6 r0 o",
      "bed12 0 6.5 9.9 12.5 n;w 6.5 8.3 9.9 11.3 r;w 6.5 8.3 11.4 12.8 r;dt 0 1.6 15.3 18.1 l;basin1 6.7 8.4 14.6 17.2 r;chair 5 6.6 17.2 18.8 n;w 0 1.8 r1.9 r0 o;bed3 2 8.5 r2.9 r0 o"),
     ('36','37'):("bed12 0 6.5 0 2.6 n;dt 6.8 9.4 0 1.6 n;w 9.8 11.5 0 1.9 n;basin1 0 1.7 3.8 6.4 l;chair 3.5 5.1 7.7 9.3 o;bed3 r6.3 r0 6.5 9.4 o;d .9 2.6 r1.6 r0 o",
      "w 3.7 5.5 9.9 11.3 l;w 3.7 5.5 11.4 12.8 l;bed12 r6.2 r0 9.9 12.5 n;basin1 3.5 5.2 14.7 17.3 l;chair 5.9 7.5 17.1 18.7 n;dt r1.6 r0 15.3 18.1 r;bed3 3.1 9.5 r2.9 r0 o;w r1.8 r0 r1.9 r0 o"),
     ('43','44'):("w .1 2.1 0 1.7 n;w 2.9 4.9 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 4 6.4 r;sofa 0 5.7 7.1 9.4 o;d 5.8 7.5 7.7 9.3 o;d r2.4 r.5 r1.6 r0 o",
      "w 0 1.7 9.8 11.8 l;bed12 1.7 8 9.8 12.3 n;basin1 6.5 8.2 14.6 17 r;d 0 1.6 14.9 17.9 l;w 0 2 r1.7 r0 o;sofa 2.6 8.3 r2.3 r0 o"),
     ('45','46'):("bed12 0 6.4 0 2.6 n;w 6.9 8.9 0 1.7 n;w 9.1 11.1 0 1.7 n;basin1 0 1.6 3.6 6 l;d 3.9 5.6 7.7 9.3 o;sofa 5.8 11.5 7 9.3 o;d .3 2 r1.6 r0 o",
      "bed12 3.6 9.9 9.7 12.2 n;w r1.7 r0 9.8 11.8 r;basin1 3.3 5 14.5 16.9 l;d r1.6 r0 14.7 17.7 r;sofa 2.6 8.4 r2.3 r0 o;w 9 11 r1.7 r0 o"),
     ('49','50'):("w 0 2 0 1.7 n;w 2.3 4.3 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 3.7 6.1 r;sofa 0 5.7 7.1 9.4 o;d 5.8 7.5 7.7 9.3 o;d r2.4 r.5 r1.6 r0 o",
      "w 0 1.7 9.8 11.8 l;bed12 1.8 8.1 9.8 12.3 n;basin1 6.4 8.1 14.6 17 r;d 0 1.6 15.1 18.1 l;w .1 2.1 r1.7 r0 o;sofa 2.3 8.2 r2.3 r0 o"),
     ('51','52'):("bed12 0 6.4 0 2.6 n;w 7.6 9.6 0 1.7 n;w 9.7 11.6 0 1.7 n;basin1 0 1.6 3.3 5.7 l;d 4.3 6 7.6 9.2 o;sofa 6 11.7 6.9 9.2 o;d .3 2.1 r1.6 r0 o",
      "bed12 3.8 10 9.6 12.1 n;w r1.7 r0 9.8 11.8 r;basin1 3.4 5.1 14.4 16.8 l;d r1.6 r0 15.1 18.1 r;sofa 2.7 8.5 r2.3 r0 o;w 9.5 11.5 r1.7 r0 o"),
     ('53','54'):("w .1 2.1 0 1.7 n;w 2.3 4.3 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 3.5 5.9 r;sofa 0 5.5 7 9.3 o;d 5.5 7.2 7.6 9.2 o;d r2.6 r.6 r1.6 r0 o",
      "w 0 1.7 9.7 11.7 l;bed12 1.7 8 9.7 12.2 n;basin1 6.7 8.4 16.1 18.5 r;d 0 1.6 15.3 18.3 l;w .2 2.2 r1.7 r0 o;sofa 2.5 8.4 r2.3 r0 o"),
     ('64','65'):("bed12 0 6.4 0 2.6 n;w 7.6 9.6 0 1.7 n;w 9.7 11.7 0 1.7 n;basin1 0 1.6 3.4 5.8 l;d 4.5 6.1 7.7 9.3 o;sofa 6.2 11.7 7 9.3 o;d .3 2 r1.6 r0 o",
      "bed12 4.1 10.3 9.7 12.2 n;w r1.6 r0 9.7 11.7 r;basin1 3.3 5 14.6 17 l;d r1.6 r0 15.4 18.4 r;sofa 2.5 8.4 r2.3 r0 o;w 9 11 r1.7 r0 o"),
     ('66','67'):("w .1 2.1 0 1.7 n;w 2.2 4.1 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 3.4 5.8 r;sofa 0 5.5 7 9.3 o;d 5.4 7.1 7.7 9.3 o;d r2.4 r.6 r1.6 r0 o",
      "w 0 1.6 9.8 11.8 l;bed12 1.3 7.6 9.8 12.3 n;basin1 5.9 7.6 14.4 16.8 r;d 0 1.6 15.5 18.5 l;w 0 2 r1.7 r0 o;sofa 2.2 7.9 r2.3 r0 o"),
     ('69','70'):("w .2 2.2 0 1.7 n;w 2.3 4.3 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 3.8 6.2 r;sofa .1 5.9 5.9 8.2 o;d 6.1 7.8 6.5 8.1 o;d r2.4 r.6 r1.6 r0 o",
      "w .2 2.2 8.7 10.4 n;bed12 2.5 8.8 8.7 11.2 n;basin1 7.2 8.8 11.3 13.7 r;d 0 1.6 13 14.8 l;w .4 2.4 r1.7 r0 o;sofa 2.9 8.7 r2.3 r0 o"),
     ('71','72'):("bed12 0 6.4 0 2.6 n;w 7.2 9.2 0 1.7 n;w 9.3 11.3 0 1.7 n;basin1 0 1.6 3.5 5.9 l;d 3.6 5.3 6.6 8.2 o;sofa 5.4 11.2 5.9 8.2 o;d .5 2.2 r1.6 r0 o",
      "bed12 2.7 9 8.6 11.1 n;w r2.1 r.1 8.6 10.3 n;basin1 2.7 4.4 11.9 14.3 l;d r1.6 r0 12.8 14.6 r;sofa 2.9 8.7 r2.3 r0 o;w 9 11 r1.7 r0 o"),
     ('73','74'):("w .2 2.2 0 1.7 n;w 2.3 4.4 0 1.7 n;bed12 r6.4 r0 0 2.6 n;basin1 r1.6 r0 3.7 6.1 r;sofa .1 6 5.9 8.2 o;d 6.2 7.9 6.5 8.1 o;d r2.5 r.6 r1.6 r0 o",
      "w .2 2.2 8.7 10.4 n;bed12 2.5 8.8 8.7 11.2 n;basin1 7.1 8.7 11.3 13.7 r;d 0 1.6 13 14.8 l;sofa .1 5.9 r2.3 r0 o;w 7 8.7 14.1 16 r"),
     ('77','78'):("bed12 0 6.4 0 2.6 n;w 7.3 9.3 0 1.7 n;w 9.4 11.4 0 1.7 n;basin1 0 1.6 4 6.4 l;d 3.8 5.5 7.2 8.8 o;sofa 5.7 11.5 6.5 8.8 o;d .6 2.3 r1.6 r0 o",
      "bed12 3 9.3 9.2 11.7 n;w r2.2 r.1 9.2 10.9 n;basin1 3 4.7 12.2 14.6 l;d r1.6 r0 13.9 15.7 r;sofa 3.1 8.9 r2.3 r0 o;w 9.2 11.3 r1.7 r0 o"),
     ('83','84'):("w .3 2.3 0 1.7 n;w 2.5 4.5 0 1.7 n;bed12 r6.2 r0 0 2.6 n;basin1 r1.6 r0 3.9 6.3 r;sofa .1 6.2 6.7 9 o;d 6.5 8.4 7.3 8.9 o;d r2.4 r.5 r1.6 r0 o",
      "w .2 2.3 9.3 11 n;bed12 2.6 8.9 9.3 11.8 n;basin1 7.3 8.9 12.9 15.3 r;d 0 1.6 14.2 15.9 l;w .4 2.4 r1.7 r0 o;sofa 2.9 8.7 r2.3 r0 o"),
     ('85','86'):("w .3 2.3 0 1.7 n;w 2.6 4.7 0 1.7 n;bed12 r6.2 r0 0 2.6 n;basin1 r1.6 r0 3.4 5.8 r;bed3 .1 6.4 6 8.7 o;d 6.6 8.3 7.1 8.7 o;d r2.4 r.5 r1.6 r0 o",
      "w .2 2.3 9 10.7 n;bed12 2.4 8.6 9 11.5 n;basin1 7.1 8.8 12.2 14.6 r;d 0 1.6 14 15.7 l;w .5 2.5 r1.7 r0 o;sofa 2.7 8.5 r2.3 r0 o")}
    for (a,b),(p,q) in PAIRS.items(): P=E_WALL[a,b][1]; lay_in(a,a,p,P=P,Q=P); lay_in(a,b,q,P=P,Q=P)
    ONE={'1':"w 0 1.8 0 1.9 n;bed12 r6.5 r0 0 2.6 n;basin1 r1.7 r0 2.9 5.5 r;dt 2.6 5.4 r1.6 r0 o;w 6.1 8 r1.9 r0 o",
     '2':"w 0 1.7 0 1.9 l;bed1 r6.6 r0 0 2.9 n;basin1 r1.7 r0 3.4 6 r;chair 2.7 4.3 4.8 6.4 n;w 0 1.8 r2 r0 o;bed3 r6.6 r0 r3 r0 o",
     '55':"bed12 0 6.4 0 2.6 n;w 6.6 8.5 0 1.7 n;basin1 0 1.7 3.2 5.6 l;sofa .2 6 r2.3 r0 o;w 6.5 8.4 r1.7 r0 o",
     '56':"bed12 0 6.4 0 2.6 n;w r2 r0 0 1.7 n;basin1 0 1.6 4.8 7.2 l;d r1.6 r0 5.8 8.8 r;sofa 0 5.8 r2.3 r0 o;w r2.1 r.1 r1.7 r0 o",
     '68':"bed12 0 6.4 0 2.6 n;w r2.2 r.1 0 1.7 n;basin1 0 1.6 5.5 7.9 l;d r1.6 r0 6.4 9.4 r;sofa .2 6 r2.3 r0 o;w 6.4 8.4 r1.7 r0 o",
     '75':"bed12 .7 7 0 2.5 n;w r1.6 r0 0 1.7 n;basin1 0 1.6 2.8 5.2 l;d r1.6 r0 3.6 5.3 r;sofa 0 5.9 r2.3 r0 o;w r2 r0 r1.7 r0 o",
     '76':"bed12 0 6.3 0 2.5 n;w r1.7 r0 0 1.9 n;basin1 0 1.6 3.6 6 l;d r1.6 r0 5.1 6.8 r;sofa 0 5.7 r2.3 r0 o;w r2.1 r.1 r1.7 r0 o",
     '87':"bed12 .1 6.5 0 2.5 n;w r2.4 r.4 0 1.7 n;basin1 .1 1.8 2.9 5 l;sofa r5.8 r0 5.3 7.6 o",
     '200':"dt .1 2.9 0 1.6 n;bed1 r7 r.4 0 2.6 n;basin1 r1.7 r0 3.7 6.2 r;chair 6.4 8 3.6 5.2 n;bed12 r6.9 r.4 r2.6 r0 o;w 2.75 4.25 r2.2 r.2 l",
     '201':"w 0 1.5 .1 2.1 l;bed12 r6.8 r.3 0 2.6 n;basin1 r1.7 r0 3.6 6.2 r;chair 4 5.6 3 4.6 n;bed12 r6.8 r.3 r2.6 r0 o;w 0 1.5 r2.2 r.2 l",
     '202':"bed12 .1 6.6 r2.6 r0 o;dt 7 9.6 r1.7 r0 o;basin1 r1.7 r0 2.7 5.2 r;bed1 r7.2 r.6 0 2.6 n;w 3 4.4 0 1.9 l;chair 5.4 7 3.2 4.8 o",
     '203':"bed12 .3 6.8 0 2.6 n;dt 7.3 10 0 1.6 n;chair 5.2 6.8 2.8 4.4 n;basin1 0 1.7 3.3 5.8 l;bed12 r6.9 r.3 r4.4 r1.83 o;w 2.1 4 r3.6 r1.83 o;w .2 1.8 r1.9 r0 o",
     '88':"bed12 3.6 8.9 0 2.5 n;basin1 .3 2 4.2 6.6 l;d r1.6 r0 4.9 6.7 r;sofa .1 6 r2.3 r0 o;w r2.3 r.3 r1.7 r0 o"}
    for n,s in ONE.items(): lay_in(n,n,s)
    # inside cabins: E-11 to 42 have one berth and a sofa, the others two berths and a sofa
    for n in('11','12','14','15','26','27','38','39','40','41','42'): lay_in(n,n,"w 0 1.6 0 1.9 l;bed1 r6.4 r0 0 2.4 n;dt r1.6 r0 2.6 5.1 r;basin1 .8 3.4 r1.7 r0 o;sofa r6 r0 r2.2 r0 o",True)
    lay_in('47','47',"bed12 r6.4 r0 0 2.4 n;basin1 r1.6 r0 2.5 4.8 r;w .7 2.7 r1.7 r0 o;sofa r5.8 r0 r2.2 r0 o",True); lay_in('48','48',"bed12 r5 r0 0 2.4 n;basin1 r1.6 r0 2.5 4.8 r;w .3 2.2 r1.7 r0 o;sofa r4.6 r0 r2.2 r0 o",True)
    for n in('57','58','59','60','61','62','63'): lay_in(n,n,"bed12 0 6.3 0 2.4 n;basin1 0 1.6 2.5 4.8 l;sofa .1 5.8 r2.2 r0 o;w r2.1 r.2 r1.7 r0 o",True)
    # E-79: the stair beside it leaves 7 ft of the 8.5 ft drawn, so its wardrobe has no room
    lay_in('79','79',"bed12 .6 6.9 0 2.4 n;d 0 1.6 4.3 6.4 l;basin1 5.4 7 3.8 6.2 r;sofa 1.2 7 r2.3 r0 o",True)
    for n in('80','81','82'): lay_in(n,n,"bed12 r6.2 r0 0 2.4 n;d 0 1.6 4.3 6.4 l;basin1 r1.6 r0 3.8 6.2 r;w .5 2.4 r1.7 r0 o;sofa r5.8 r0 r2.3 r0 o",True)
def E_():
    D=Deck('E'); drop=lambda *q:D.drop.extend(list(t) for t in q); D.door(2,11,20.49,-86.5,3.2); D.door(11,1,20.53,-20.58,3.2); D.door(364,102,-30.25,-327.75,3.2)
    D.remove(30,181); D.rect(1181,'MUSICIANS',-44.45,-35.6,-331.35,-316.2,'Musicians, five berths',ins=False)
    D.room(1030,'CREWCORR',[(-32.2,-322.25),(-16.9,-322.25),(-16.9,-319.55),(-35.3,-319.55),(-35.3,-321.7),(-32.2,-321.7)],'Lobby to the musicians’ cabin',ins=False)
    D.door(364,1030,-30.26,-322.48,3.2); D.door(1030,0,-16.75,-320.9,2.4); D.door(1181,1030,-35.45,-320.6,1.9); D.door(1030,327,-22.2,-322.5)
    drop((86,9),(86,327),(85,9),(102,9)); D.door(86,102,-27.6,-343.1); D.door(85,102,-32.2,-345.1,2.2); D.names[364]='Stores hoist'; D.names[102]='Lobby of the stores stair'; M=e_rooms(D); e_pairs(D); e_doors(D,M); e_furniture(D); e_ports(D)
    D.notes=['Musicians: one cabin for five up to the stair, entered from a small lobby with a door on Scotland Road at y -320.9 (1911 plate, P). The tracing had cut the cabin in two at the lettering and lost that door.',
     'Potato store: its door opens on the lobby of the stores stair, y -343.1, and so does the potato wash place, y -345.1 (plate, P). The doors traced at the lettering POTATOES and POTATO WASHER are gone.',
     'Room 364 between the two is the stores hoist: the same box stands on D and G Deck, where it is lettered H and HOIST (plate, P). The plate draws no opening in it; the two doors through it are the coordinator’s and keep the way open.',
     'Doors: every traced door was laid over the 1911 plate (P) and, for first class baths and lavatories, over the White Star plan of December 1911 (P). About 150 stood where only lettering, the dashed waterline or the centre line crosses a wall and are gone. Doors with src guess have no mark on either plan.',
     'Scotland Road is divided where bulkheads K (y -203.5), L (-273.2) and M (-331.5) cross it; the third class passage at N (-395.3) and O (-450.8), the second class passages to starboard at K, L, M and N. Nine watertight doors: the plate marks four of them (K, L), the British inquiry counts two each at K, L, M, N and one at O (P). Bulkheads C to J stopped at the floor of this deck, so nothing crosses the passages further forward (inquiry, P). Width of the openings 3 ft: guess. Leaves (key pieces) drawn back on the wide side of the bulkhead; at M port, N and O the passages are too narrow to show them.',
     'Cabins E-200, 201, 202 and 203 (three and four berths, ahead of No. 6 casing) with numbers, outlines, doors and furniture from December 1911 (P). The recess of E-203 is deeper there than on the 1911 plate.',
     'The 25 pairs of cabins on the starboard side, each with an arm of the inner cabin out to its own sidelight, are redrawn from December 1911 (P), with their doors on the cross passages. The slanting partitions are Titanic’s; the 1911 plate has a square corner. Six arms are up to half a foot wider at the ship’s side than drawn so that a sidelight fits.',
     'Starboard sidelights, 80, from December 1911 (P): one for every cabin and one at the end of each cross passage.',
     'Furniture of the cabins on the first class plan of December 1911 (P): berth numbers, sofas, wardrobes, dressing tables, basins and chairs stand where they are printed, to about half a foot. E-79 lost its wardrobe: the stair beside it leaves 7 of the 8.5 ft drawn.',
     'E-69, E-73 and E-83 were let to either class (coordinator’s materials check): finished as first class.',
     'Fan trunks 1400 to 1405 were each cut in two along the centre line; the halves that were lettered FAN had been read as fan rooms.',
     'Second class baths and lavatories between the two second class stairs: walls from the plate (P); it draws no doors for the baths, the ladies’ lavatories and the linen lockers there, so their doors onto the nearest short passage are guesses (G).',
     'Assistant purser’s office is one room with its door on the after second class stair hall at x 0.3, y -403 (plate, P): that hall has to offer the doorway.',
     'Third class passages aft run out to the ship’s side: the dashed waterline had cut their ends off as stores. The narrow row on the centre line between y -523 and -505 is the escape way from the shaft tunnel (inquiry and plate, P); its cross lines are read as beams (G).',
     'Stern store: the plate draws no door on this deck, only a box at its fore end (P). The small house right above it on D Deck has a door in its after end; the ladder down from there through the box, and on to the store on F Deck, is a reading of these lines (guess), and so is the door from the box into the store.',
     'Heads of the escape trunks from the electric engine room (y -394) and from the shaft tunnel (y -449): the plate of this deck draws no box, the inquiry evidence brings them up to E Deck. They stand in the corner of the ladies’ lavatory and of the attendant’s cabin, opening on the third class passage (place: guess).',
     'Starboard store entrance at No. 4 hatch has only its door in the ship’s side and the hatch beside it (plate, P): closed to visitors.',
     'Shut doors into the boiler casings and from the electrician’s store into the turbine casing: key casing_doors, x, y, along the wall, width, room behind, direction into it (plate, P).']
    D.x['casing_doors']=[[-10.1,y,0,1,2.45,f'boiler{n}',1,0] for n,y in((6,79.2),(5,46.3),(4,-35.7),(3,-69.2),(2,-151.3),(1,-184.8))]+[[-7,-291.6,1,0,2.45,'engine',0,1],[.3,-402.95,1,0,2.3,'stair2a',0,-1]]
    return D
DECKS['E']=E_
# ------------------------------------------------------------------ G Deck
G_NOTES=['Forward third class block between bulkheads A and B: Titanic had enclosed cabins where the 1911 plate shows open berths. The British report counts 26 rooms with 106 berths here; the arrangement is taken from a modern plan (S, its author marks most of it as an informed guess) whose 26 rooms and 106 berths agree with that count. The numbers on that plan are guesses as well and stand in numbers_guess only. The passage between the two inner rows is 5 inches wider than on that plan so that one can walk it.',
 'Third class cabins to port of the squash court (seven): modern plan (S). It shows 26 berths, the British report gives 34 between bulkheads B and D on this deck: an open conflict.',
 'Bow: both spiral stairs stand in one lobby with the firemen’s wash place to port, the washing place to starboard, and the doors to the greasers and the firemen ahead (1911 plate, P). The tracing had cut the lobby along the centre line. Doors of the closets are guesses (G).',
 'No door through any watertight bulkhead on this deck: the British report lists none on G (P). Doors traced through bulkheads A, B, D, K, L, N, O and P are gone.',
 'First class baggage: one room round the bunker hatch, which has double doors on both sides (1911 plate, P). The tracing had cut it along the centre line. The stair from the baggage room on the orlop comes up in it at (-18, 151), under the third class stair to F Deck.',
 'Post office: the stair from F Deck ends in a lobby with doors to the post office and to the baggage room (1911 plate, P). The door to the registered letters is a guess.',
 'Squash court: the plate shows the lobby at the foot of the stair at y 114 to 120.8, a wall with a door at x -12.4 and a small room behind it at y 120.8 to 127. It draws no door from there into the court; the door at (-10.5, 123.9) is a guess (G).',
 'Coal bunkers: one ring round each boiler casing (1911 plate, P; the tracing had cut them along the centre line). The box at x 27.7 to 42, y 24 to 56 is the tank of the swimming bath above (30 by 14 ft), not coal.',
 'Beside the engines (1911 plate, P): engineers’ store to port and to starboard, workshop, paint store, brine room, and a room with three oil tanks, here solid boxes up to the deckhead (its kind is BRINE only for the bare steel finish). Doors of both stores and of the paint store as drawn; the doors of the brine tank room, and from the workshop and the oil tanks to the engine room, are guesses (G).',
 'Provision stores: one cold passage round the cold rooms with a door to a second one at (-6.9, -331), all doors as drawn on the 1911 plate (P). The stores stair stands in a lobby of that passage. The two hatch trunks and three ventilators are closed boxes. Door of the hoist: guess (G).',
 'Second class cabins (1911 plate, P): one passage on both sides, one cabin that the tracing had missed (1150) and two that it had taken for one (1049, 1149). The six four berth cabins at y -449 to -441 are second class: the plate changes class at bulkhead O. The British report calls all cabins on this deck third class; its count for the two compartments (60 rooms, 186 berths) agrees with the plate. The closed escape from the shaft tunnels stands 1 ft further inboard than on the plate, under its place on F Deck.',
 'Third class cabins aft (1911 plate, P): one passage round the hatch, two cabins that the tracing had missed (1160, 1161), doors as drawn. The two six berth cabins 66 and 59 lie aft of bulkhead P, in which the British report lists no door; the plate draws their doors through it. They stay as on the plate.',
 'Portholes: nine inch sidelights after a modern plan (S); the 1911 plate shows none on this deck.']
def G_():
    D=Deck('G'); drop=lambda *q:D.drop.extend(list(t) for t in q); g='guess'; H7=([118,125,133,142.5,169,180,190,200,212.9],[39.6,38.9,37.9,36.6,31.8,30.1,28.3,26.2,23.5]); h=lambda y:lerp(y,*H7)+H
    KN=dict(T2='two',T4='four',T6='six',S2='two',S3='three',S4='four'); nm=lambda k:('Third' if k[0]=='T' else 'Second')+f' class cabin, {KN[k]} berths'
    def again(ids,new,pas,skip=()):
        """give the rooms ids their traced plan doors on the old passages pas back, now on the passage new"""
        for q in D.J['doors']:
            a,b=(q['a'],q['b']) if q['a'] in ids else (q['b'],q['a'])
            if a in ids and b in pas and q['src']=='plan' and (a,round(q['x'],1)) not in skip: D.door(a if a not in D.rm else 1000+a,new,q['x'],q['y'],q['w'])
    # ---- bow
    D.remove(61,67,60); D.rect(1061,'CREWCORR',-10.5,9.7,213.2,225.45,'Lobby of the firemen’s spiral stairs',ins=False)
    D.room(1060,'FIREMENWASH',[(10.05,219.15),(15.6,219.15),(15.6,213.2),(23.1,213.2),(20.3,225.5),(10.05,225.5)],'Firemen’s wash place, starboard',ins=False); D.names[57]='Firemen’s wash place, port'
    D.door(1061,28,-9.35,225.8); D.door(1061,21,8.3,225.8); D.door(1061,57,-10.7,222.5); D.door(1061,1060,9.9,222.7)
    for a,b,x,y in((136,57,-14.7,218.95),(141,57,-11.9,218.95),(140,1060,11.2,218.85),(138,1060,14.0,218.8)): D.door(a,b,x,y,1.9,g)
    drop((28,21),(28,57),(141,136),(140,138),(37,69),(63,69),(7,22),(7,57))
    # ---- third class cabins, 26 rooms
    D.remove(7,45); C={}
    def cab(n,k,P,x,y): C[n]=(x,y); D.room(1000+n,k,P,nm(k))
    R=lambda x0,x1,y0,y1:[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]; port=lambda x,y0,y1:[(-h(y0),y0),(x,y0),(x,y1),(-h(y1),y1)]; star=lambda x,y0,y1:[(x,y0),(h(y0),y0),(h(y1),y1),(x,y1)]; a,b=-14.4,-11.7
    for q in((250,'T6',port(-23.7,168.9,177.75),-23.7,176.3),(248,'T6',R(-23.7,-10.6,168.9,174.9),-19.3,174.9),(246,'T4',port(-19.95,177.75,186.5),-22.2,177.75),(244,'T4',R(-16.9,-10.6,174.9,186.5),-13.3,186.5),
      (242,'T4',port(-19.95,189.3,196.4),-22.7,189.3),(240,'T2',R(-19.95,a,189.3,196.4),-17.3,189.3),(234,'T6',port(a,196.4,202.7),-17.3,202.7),(238,'T4',R(b,-5.35,189.3,195.7),-8.45,189.3),(236,'T2',R(-5.35,0,189.3,195.7),-2.2,189.3),
      (235,'T2',R(0,5.4,189.3,195.7),2,189.3),(237,'T4',R(5.4,11.9,189.3,195.7),8.6,189.3),(232,'T4',R(b,-5.35,195.7,202.7),-8.7,202.7),(230,'T2',R(-5.35,0,195.7,202.7),-2.2,202.7),(231,'T2',R(0,5.4,195.7,202.7),2,202.7),(233,'T4',R(5.4,11.9,195.7,202.7),8.6,202.7),
      (226,'T4',R(-12.2,-5.5,206.5,212.9),-8.9,206.5),(224,'T2',R(-5.5,0,206.5,212.9),-2,206.5),(225,'T2',R(0,5.6,206.5,212.9),2,206.5),(227,'T4',R(5.6,12.2,206.5,212.9),8.8,206.5),
      (228,'T6',[(-12.2,206.5),(-12.2,212.9),(-h(212.9),212.9),(-h(205.3),205.3),(-17.9,205.3),(-16.8,206.5)],-19.2,205.3),(229,'T6',[(12.2,206.5),(16.8,206.5),(17.9,205.3),(h(205.3),205.3),(h(212.9),212.9),(12.2,212.9)],19.2,205.3),
      (245,'T6',R(10.6,23.7,168.9,174.9),19.9,174.9),(247,'T6',star(23.7,168.9,177.75),23.7,176.4),(241,'T4',R(10.6,17,174.9,186.5),11.9,186.5),(243,'T6',star(20,177.75,186.5),22.7,177.75),(239,'T4',star(19.8,189.3,202.7),23.2,189.3)): cab(*q)
    D.runs(1007,'T-CORR',[(-28.5,28.5,186.5,189.3),(-25.2,25.2,202.7,205.3),(-16.9,16.9,205.3,206.5),(a,b,189.3,202.7),(11.9,19.8,189.3,202.7),(-19.95,-16.9,174.9,186.5),(-23.7,-16.9,174.9,177.75),(17,20,174.9,186.5),(17,23.7,174.9,177.75)],'Third class passage, G Deck forward')
    for n,(x,y) in C.items(): D.door(1000+n,1007,x,y)
    D.rect(1045,'HATCH',-10.1,10.2,169.1,186.4,'Trunk of No. 2 cargo hatch',ins=False)
    # ---- third class cabins to port of the squash court
    D.remove(24); C.clear()
    for q in((257,'T4',[(-28.8,126.5),(-28.8,132.9),(-35.1,132.9),(-35.1,130.1),(-h(130.1),130.1),(-h(126.5),126.5)],-32.3,132.9),(256,'T6',R(-28.8,-18,126.5,132.9),-22,132.9),(254,'T6',port(-28.4,135.2,142.5),-31.6,135.2),(253,'T4',R(-28.4,-20.3,135.2,142.5),-24.4,135.2),
      (255,'T2',R(-15.1,-10.45,127.1,132.9),-15.1,128.6),(252,'T2',R(-15.1,-10.45,132.9,139),-15.1,134.6),(251,'T2',R(-15.1,-10.45,139,147.6),-15.1,141)): cab(*q)
    D.runs(1024,'T-CORR',[(-39,-14.8,118,126.5),(-37.9,-15.1,132.9,135.2),(-18,-15.1,118,142.6),(-20.3,-15.1,135.2,142.6)],'Third class passage beside the squash court')
    for n,(x,y) in C.items(): D.door(1000+n,1024,x,y)
    drop((24,10),(24,103),(103,10))
    # ---- baggage and post office
    D.remove(22,23,92)
    D.room(1022,'F-BAGGAGE',[(-36.1,142.9),(-19.95,142.9),(-19.95,150.75),(-15.5,150.75),(-15.5,147.8),(-10.5,147.8),(-10.5,160.2),(10.5,160.2),(10.5,147.8),(22.3,147.8),(22.3,145.1),(31.1,145.1),(31.1,146.3),(32.4,146.3),(32.4,148.0),(35.2,148.0),(35.2,150.6),(34.3,150.6),(34.3,156.7),(31.7,156.7),(30.8,157.2),(30.8,159.7),(31.2,160.0),(32.8,160.0),(32.8,164.7),(31.9,164.7),(31.9,168.6),
      (-32.7,168.6),(-33.7,162.8),(-33.2,162.8),(-33.2,160.4),(-30.8,160.4),(-30.8,157.8),(-31.5,157.4),(-34.0,157.4),(-34.0,156.6),(-35.4,156.6),(-35.4,148.5),(-32.7,148.5),(-32.7,145.3),(-36.7,145.3),(-36.7,144.2),(-36.1,144.2)],'First class baggage room',ins=False)
    D.rect(1200,'STAIRWELL',-19.6,-16.35,142.6,150.45,'Stairs: up to F Deck from the third class passage, down to the baggage hold from the baggage room',ins=False); D.doors.append(dict(a=1200,b=1022,x=-18.05,y=152.8,u=[1.,0.],w=2.45,src='plan'))       # the builder adds a landing of 2.6 ft at the head
    D.rect(1092,'HATCH',-10.1,10.1,147.9,159.8,'Bunker hatch',ins=False); D.door(1092,1022,-10.3,154.6,4); D.door(1092,1022,10.3,153.5,4); drop((110,25)); D.door(110,25,15.1,140.6); D.door(110,1022,13.2,147.6); D.door(46,25,22.2,142.8,2.2,g)
    # ---- bunkers
    D.remove(10,9,2,32,5,8,13,12,30)
    for i,P,Q,n in((1010,[(-41.5,63),(40.6,63),(40.6,117),(-.4,117),(-.4,113.9),(-14.6,113.9),(-15,114.5),(-15,117.4),(-40.2,117.4),(-40.2,113.6),(-41.5,112.3)],(-19.5,19.4,70.1,108.6),6),(1002,[(-44.9,5.4),(45.2,5.4),(45.2,23.3),(27.5,23.3),(27.5,56.5),(42.4,56.5),(42.4,56.1),(43.9,56.1),(43.9,62.35),(-44.9,62.4)],None,5),
      (1005,[(-45.3,-51.4),(45.3,-51.5),(45.3,4.6),(-45.3,4.7)],(-38.1,37.3,-42.8,-3.1),4),(1012,[(-45.2,-204.5),(45.5,-204.7),(45.5,-169.8),(-45.2,-169.8)],(-38,36.4,-199.5,-181.2),1)):
        D.room(i,'COALBUNKER',P if Q else P[:3]+[(27.5,15.95),(-28.6,15.95),(-28.6,53.85),(27.5,53.85)]+P[4:],f'Coal bunkers of boiler room {n}',holes=[] if not Q else [[(Q[0],Q[2]),(Q[0],Q[3]),(Q[1],Q[3]),(Q[1],Q[2])]],ins=False)
    D.rect(1030,'VOID',27.7,42,23.9,55.6,'Tank of the swimming bath above',ins=False)
    # ---- beside the engines
    D.remove(137,27,4,101,36,35,152); D.room(1035,'ENGSTORE',[(28.15,-205.5),(28.15,-223.95),(40.6,-223.95),(43.1,-222.4),(45.45,-222.4),(45.45,-205.5)],'Engineers’ store, starboard',ins=False); D.room(1152,'WORKSHOP',[(28.15,-273),(45.3,-273),(45.3,-222.9),(43.25,-222.9),(40.75,-224.45),(28.15,-224.45)],'Engineers’ workshop',ins=False)
    D.room(1036,'ENGSTORE',[(-45.3,-222.4),(-41.9,-222.4),(-39.05,-224),(-28.85,-224),(-28.85,-205.4),(-45.3,-205.4)],'Engineers’ store, port',ins=False)
    D.room(1137,'BRINE',[(-45.3,-272.2),(-36.7,-272.2),(-36.7,-258.5),(-39.3,-256.8),(-45.3,-256.8)],'Brine tank room',ins=False)
    D.room(1027,'BRINE',[(-28.9,-273)]+[q for y0,y1 in((-254.2,-250),(-244.8,-240.7),(-238.6,-234)) for q in((-28.9,y0),(-35.9,y0),(-35.9,y1),(-28.9,y1))]+[(-28.9,-224.5),(-39.2,-224.5),(-42.05,-222.87),(-45.3,-222.87),(-45.3,-237.5),(-39.5,-237.5),(-39.5,-253),(-45.2,-253),(-45.2,-256),(-38.7,-256),(-35.5,-258),(-35.5,-273)],'Oil tanks of the engines',ins=False)
    D.room(1004,'CASING',[(-28.6,-327.3),(29.9,-327.3),(29.9,-288.5),(30.7,-288),(45.1,-288),(45.1,-273.8),(-45.2,-273.8),(-45.2,-288.6),(-33.5,-288.6),(-33.5,-322),(-28.6,-322)],'Upper part of the turbine room',ins=False)
    D.door(1137,1027,-42.5,-256.4,2.45,g); D.door(1036,1027,-40.5,-223.4); D.door(83,1027,-41.3,-237.7); D.door(1027,3,-28.7,-262.7,2.45,g); D.door(1152,1035,41.9,-223.4); D.door(1152,3,28.05,-262.7,2.45,g); D.names[83]='Paint store'
    # ---- provision stores
    D.remove(139,131,20,6,38,116,123)
    D.room(1020,'COLDPASS',[(-6.1,-333.8),(34.1,-333.8),(34.1,-300.8),(31.2,-300.8),(31.2,-328.7),(-6.1,-328.7)],'Passage of the cold stores',ins=False)
    D.room(1006,'COLDPASS',[(-44,-328.2),(-44,-337.8),(-43.4,-339.1),(-43.4,-340.8),(-41.6,-340.8),(-41.6,-334.1),(-34.1,-334.1),(-34.1,-348.7),(-26.1,-348.7),(-26.1,-334.4),(-17.4,-334.4),(-17.4,-386.5),(-24.3,-386.5),(-24.3,-395.1),(-9.8,-395.1),(-9.8,-392.7),(-7.1,-392.7),(-7.1,-395.1),(24.5,-395.1),(24.5,-384.2),(15.7,-384.2),(15.7,-389.5),(-5.6,-389.5),(-10.8,-387.2),(-10.8,-334.2),(-7.7,-334.2),(-7.7,-328.4),(-28.9,-328.4),(-28.9,-328.2)],'Passage of the provision stores',ins=False)
    D.rect(1116,'HATCH',-30.8,-24.8,-394.9,-386.9,'Trunk of No. 4 cargo hatch, port',ins=False); D.rect(1123,'HATCH',24.8,30.7,-394.9,-386.4,'Trunk of No. 4 cargo hatch, starboard',ins=False); D.rect(1139,'TRUNK',-10.2,9.9,-357.9,-355.6,'Three ventilators',ins=False); D.rect(1201,'TRUNK',-9.45,-7.45,-395.1,-393.05,'Escape from the electric engine room, a closed trunk',ins=False)
    D.door(1020,1006,-6.9,-331,3.2)
    for a_,x,y in((34,-17.9,-380.6),(41,-17.9,-368.5),(97,-17.9,-357.7),(56,-30.5,-349.5),(50,-25.95,-341.8),(81,-38.4,-334.7),(58,-10.3,-382.7),(68,-10.3,-365.2),(26,-10.2,-343.5),(31,-35.9,-328),(40,17.9,-383.6)): D.door(a_,1006,x,y)
    for a_,b_,x,y in((53,40,15,-379.4),(51,40,14.9,-366.7),(40,153,17.5,-358.8),(40,33,25.6,-379.6),(40,39,25.7,-361.4),(62,1020,10.3,-334.5),(107,1020,21.7,-334.4),(43,1020,31.8,-334.3),(96,1020,34.9,-321.7),(120,1020,34.9,-311.2),(117,1020,34.9,-304.2),(55,1020,32.4,-300.5)): D.door(a_,b_,x,y)
    D.door(5001,1006,-31.4,-327.9,2.2,g); D.names[5001]='Stores hoist'
    drop((34,41),(97,56),(62,153),(62,107),(107,153),(107,43),(43,39),(39,33),(40,33),(40,39),(40,53),(40,51),(40,153),(55,117),(117,120),(120,96),(41,97),(56,41),(58,68),(68,26),(26,153),(50,26),(81,56),(50,97))
    # ---- second class cabins
    S=[89,112,94,106,91,84,88,111,118,80,78,74,121,122,104,109,105,113,125,70,64,129,128,114,127,73,143]; D.remove(18,19,49,144,146)
    D.room(1144,'LOCKER',[(-38.35,-406.4),(-33.55,-406.4),(-33.55,-404.2),(-38.7,-404.2)],'Locker at the end of the passage',ins=False); D.room(1146,'LOCKER',[(33.4,-406.4),(37.0,-406.4),(37.4,-404.35),(33.4,-404.35)],'Locker at the end of the passage',ins=False)
    for i in(52,90,93,54): redo(D,1000+i,'S4',nm('S4'))
    D.remove(86,95); D.room(1086,'S4',[(-16.4,-449.5),(-9.35,-449.5),(-9.35,-446.65),(-8.57,-446.65),(-8.57,-441.24),(-16.4,-441.24)],nm('S4'),ins=False); D.room(1095,'S4',[(-5.95,-449.45),(-1.02,-449.45),(-1.02,-441.2),(-8.2,-441.2),(-8.2,-446.65),(-5.95,-446.65)],nm('S4'),ins=False); D.rect(1151,'TRUNK',-9.0,-6.3,-449.8,-447,'Escape from the shaft tunnels, a closed trunk',ins=False)
    D.room(1049,'S4',[(25.8,-422.95),(34.3,-422.95),(35.8,-414.6),(28.5,-414.6),(28.2,-415.5),(25.8,-415.5)],nm('S4'),ins=False); D.room(1149,'S4',[(28.6,-414.4),(35.9,-414.4),(36.7,-406.8),(32,-406.8),(32,-407.48),(25.8,-407.48),(25.8,-415.3),(28.2,-415.3)],nm('S4'),ins=False); D.rect(1150,'S2',11.95,18.9,-431.35,-425.75,nm('S2'))
    D.runs(1018,'S-CORR',[(-30.9,31.8,-407.3,-404.25),(-33.5,-30.9,-406.45,-404.25),(31.8,33.2,-406.6,-404.25),(-30.6,30.8,-426,-423.2),(-22.9,24,-440.95,-437.9),(-13.1,-9.7,-440.95,-404.25),(-14.9,-9.7,-417,-404.25),(8.75,11.95,-440.95,-404.25),(8.75,13,-416.8,-404.25),(-9.7,-4.6,-423.2,-419.6)],'Second class passage, G Deck')
    again(S+[52,86,95,90,93,54],1018,{18,19},{(122,-13.3),(114,14.5)})
    D.door(108,1018,-1.2,-423.1); D.door(1134,1018,-15.2,-437.9); D.door(1133,1018,-14.7,-426.1); D.door(130,1018,21.8,-425.6); D.door(99,1018,-32.2,-406.3,2.45,g); D.door(1049,1018,28.8,-423); D.door(1149,1018,29.7,-407.2); D.door(1150,1018,15.1,-425.7)
    for i,x,y in((1144,-33.4,-405.3),(1146,33.3,-405.5),(142,-30.7,-424.7),(145,30.95,-424.5)): D.door(i,1018,x,y,1.9,g)
    D.remove(133,134); D.rect(1134,'S2',-17.3,-13.1,-437.95,-432.15,nm('S2')); D.rect(1133,'S2',-17.3,-13.1,-432.15,-426,nm('S2')); drop((64,142),(73,145),(54,77),(52,76),(93,119),(95,100),(86,126),(90,98))
    # ---- third class aft
    D.remove(17,15,132,147,148); T=[(76,-21.4,-458.5),(126,-14.6,-458.4),(100,-10,-454.6),(98,8.4,-454),(119,12.9,-458.2),(77,19.4,-458.2),(115,-9.1,-474.2),(102,-.9,-474.2),(124,6.6,-474.2),(87,-16.6,-475.5),(82,-17.6,-461),(85,15,-475.1),(79,14.9,-460.8),(75,-10.4,-478.7),(72,8.2,-478.4),(71,-9.4,-496),(65,7.4,-495.9),(66,-4.4,-508.5),(59,2.8,-508.5)]
    P,_=union([(-26,-10,-460.9,-458.4),(8.4,25.7,-460.9,-458.4),(-12.2,-10,-458.4,-452),(8.4,11,-458.4,-452),(-13,-10,-474.2,-458.4),(8.4,11.5,-474.2,-458.4),(-21.4,20.9,-478.6,-475.4),(-13,11.5,-475.4,-474.2),(-6.3,-2.9,-493.4,-478.6),(1.3,4.9,-493.4,-478.6),(-2.9,1.3,-493.4,-482.8),(-15.9,15.2,-496,-493.4),(-5.5,4,-498,-496),(-5.5,-2.9,-508.4,-498),(1.7,4,-508.4,-498)])
    cut={(-6.3,-493.4):[(-8.6,-493.4),(-6.3,-491.6)],(4.9,-493.4):[(4.9,-491.6),(7.2,-493.4)]}; O=[]
    for k,p in enumerate(P):
        r=next((v for c_,v in cut.items() if math.dist(c_,p)<.05),None)
        if r: z=P[k-1]; r=r if math.dist(z,r[0])<math.dist(z,r[1]) else r[::-1]; O+=r
        else: O.append(p)
    D.room(1017,'T-CORR',O,'Third class passage, G Deck aft',holes=_)
    hl=lambda s,y:lerp(y,[-508.4,-496,-493.4,-486.2,-478.5],[11.6,15.6,16.45,18.7,21.3] if s<0 else [10.5,14.8,15.8,18.1,20.5])+H
    D.room(1160,'T4',[(-hl(-1,-493.4),-493.4),(-8.6,-493.4),(-6.3,-491.6),(-6.3,-486.2),(-hl(-1,-486.2),-486.2)],nm('T4')); D.room(1161,'T4',[(hl(1,-493.4),-493.4),(hl(1,-486.2),-486.2),(4.9,-486.2),(4.9,-491.6),(7.2,-493.4)],nm('T4')); D.door(1160,1017,-7.45,-492.5,2.3); D.door(1161,1017,6.05,-492.5,2.3)
    D.rect(1132,'T2',-2.9,1.7,-504,-498,nm('T2')); D.door(1132,1017,.2,-497.9); D.rect(1148,'TRUNK',-2.9,1.7,-508.3,-504,'Ventilator of the shaft tunnel')
    for i,x,y in T: D.door(i,1017,x,y)
    D.door(135,1017,-2.7,-480.2,2,g); D.door(44,59,3.1,-521.7,2.45,g)
    drop((82,87),(79,85),(102,115),(102,124),(59,66),(71,65),(66,71),(59,65),(75,135),(72,135),(100,126),(98,119),(119,77),(126,76),(44,59),(44,66))
    for i,k in((100,'T4'),(98,'T4'),(119,'T2'),(77,'T4'),(126,'T2'),(76,'T4')): D.names[i]=nm(k)
    D.win={'P':[[y,.75] for y in(125,128,137.5,176,181.5,187.9,192.8,198.4,204,209)],'S':[[y,.75] for y in(176,181.4,187.9,192.6,198.4,204.1,209)]}
    D.x['numbers_guess']={str(1000+n):str(n) for n in[*range(224,258)] if 1000+n in D.new}; D.x['numbers_guess_key']='a modern author’s informed guesses (even to port): not for the doors'
    D.x['great']={'squash':'The plate has the lobby at the foot of the stair at y 114 to 120.8, a wall with a door at x -12.4, then a small room to y 127; no door into the court is drawn, the one at (-10.5, 123.9) is a guess.','holds':'Bunker hatch 1092: double doors to the baggage room at (-10.3, 154.6) and (10.3, 153.5), 4 ft wide (plate, P).','engine':'Two doors, both guesses: to the oil tanks at (-28.2, -262.7) and to the workshop at (28.2, -262.7), beside the landing of the ladders to F Deck (now 17.3 above the plates, G Deck lies at 15.5: lower the landing or put three steps in the doorway). All other traced doorways of this deck into the engine room were false.'}
    D.x['fittings']={'1027':{'oil tanks':[[-35.9,-28.9,-254.2,-250],[-35.9,-28.9,-244.8,-240.7],[-35.9,-28.9,-238.6,-234]]},'1024':{'coal shoot':[[-40,-35.3,130.2,133.2]]},'1007':{'pillars':[[-11.5,185.7],[-11.4,202.8],[11.4,202.8]]},'25':{'shaft':[[15.5,19,117.7,121.5]]},'key':'boxes as x0 x1 y0 y1 (plate, P; the pillars from a modern plan, S)'}
    redo(D,1110,'CREWCORR','Stair of the post office'); D.door(1110,25,14.9,140.6); D.door(1110,1022,13.2,147.4)
    D.notes=G_NOTES+['Lobby 1110 at the foot of the post office stair, with a door to the post office and one to the first class baggage (plate, P): a working passage, not a part of the squash court. The stair leads up to the two cabins of the mail clerks on F Deck.']; return D
DECKS['G']=G_
# ------------------------------------------------------------------ Orlop
def framed(H,F):
    """ship's side from aft forward: lining H as (y, x), web frames F as (y aft, y forward, x of the inner end)"""
    Y=[q[0] for q in H]; X=[q[1] for q in H]; L=[(b,a) for a,b in H if not any(y0<=a<=y1 for y0,y1,_ in F)]
    for y0,y1,x in F: L+=[(lerp(y0,Y,X),y0),(x,y0+.001),(x,y1-.001),(lerp(y1,Y,X),y1)]
    return sorted(L,key=lambda p:p[1])
def O_():
    D=Deck('O'); drop=lambda *q:D.drop.extend(list(t) for t in q); g='guess'
    # ---- fore part
    D.remove(52,55,65,66); D.room(1052,'STORE',[(-6.4,280.75),(4.6,280.75),(.1,302.3),(-1.3,302.3)],'Store in the bow',ins=False)
    D.rect(1065,'SPIRALFWD',-8.8,8.1,215.6,220.85,'Firemen’s spiral stairs',ins=False); D.door(1065,7,-.3,215.45,2.2,g); D.door(1065,13,-7.2,221.2,2.2,g); D.names.update({7:'No. 2 hold: cargo or motor cars',13:'No. 1 hold',58:'Specie room'})
    D.remove(10,11)
    D.room(1010,'BAGGAGE',[(-.2,118),(-.2,147.9),(-10.45,147.9),(-10.45,160),(-.2,160),(-.2,168.7)]+framed([(118,-38.3),(132.4,-36.2),(147.8,-33.5),(168.7,-29.6)],[(129.55,132.55,-32.55),(144.75,148.05,-30.65),(157.05,160.15,-29.05)])[::-1],'First and second class baggage',ins=False)
    D.room(1011,'MAILROOM',[(.2,118),(14.1,118),(14.1,121.25),(18.65,121.25),(18.65,122.75),(22.75,122.75),(22.75,118)]+framed([(118,38.3),(133.6,35.6),(144.5,33.6),(157,31),(168.5,28.9)],[(129.35,132.95,32.65),(144.75,148.05,29.35),(157.05,160.15,27.35)])+[(9.85,168.5),(9.85,148),(.2,148)],'Mail room',ins=False)
    D.door(1010,1011,0,133.5); D.door(1010,45,-10.25,154.2,4.4); D.door(1011,45,9.65,154.2,4.4); D.door(58,45,5.7,159.85)
    # ---- ship's stores abaft the turbine room
    D.remove(14,61,21,49,70,50,51,12); K=lambda i,k,P,n:D.room(i,k,P,n,ins=False)
    K(1200,'STOREPASS',[(-17.35,-377.95),(-13.3,-377.95),(-13.3,-340.5),(-23.05,-330.35),(-23.05,-327.95),(-34.4,-327.95),(-34.4,-344.45),(-30.9,-344.45),(-30.9,-335.55),(-24.1,-335.55),(-17.95,-342.4),(-17.65,-358)],'Passage of the ship’s stores')
    K(1014,'WINESPIRITS',[(-27.3,-347.8),(-27.3,-344.8),(-34.8,-344.8),(-34.8,-328.9)]+framed([(-347.8,-41.1),(-340.4,-41.8),(-328.9,-42.6)],[(-341.2,-339.6,-37.3)])[::-1],'Wine and spirits')
    K(1061,'CHAMPAGNE',[(-26.3,-347.65),(-19.2,-347.65),(-19.2,-342.9),(-24.3,-337),(-26.3,-337)],'Champagne'); D.names.update({47:'Fruit and vegetables',30:'Groceries',43:'Mineral waters',24:'Switchboard platform'})
    hole=[(.1,-393.15),(6.95,-393.15),(6.95,-387.85),(.1,-387.85)]
    K(1021,'BULKSTORE',[(-34.6,-394.45),(-9.6,-394.45),(-9.6,-391.75),(-6.6,-391.75),(-6.6,-394.45),(15,-394.45),(15,-382.85),(-13.2,-382.85),(-13.2,-378.3),(-17.55,-378.3),(-17.55,-376.65),(-37.9,-376.65)],'Bulk store')
    r=D.new[1021]; r['holes']=[[list(p) for p in hole[::-1]]]; r['a']=round(r['a']-abs(area(hole)),1)
    D.rect(1070,'TRUNK',.45,6.6,-392.8,-388.2,'Closed box, not named on the plan',ins=False); D.rect(1201,'TRUNK',-9.25,-6.95,-394.45,-392.1,'Escape from the electric engine room, a closed trunk',ins=False)
    K(1051,'STEWSTORES',[(-12.75,-382.35),(-3.5,-382.35),(-3.5,-370.65),(-12.75,-370.65)],'Stewards’ work stores'); K(1050,'EMPTIES',[(-3.1,-382.35),(15,-382.35),(15,-370.5),(-3.1,-370.5)],'Empties')
    K(1012,'COLDCARGO',[(16.45,-384.6),(16.45,-341.2),(27.1,-341.2),(27.1,-328.1)]+framed([(-381,38.5),(-373,39.3),(-360.8,40.4),(-348.9,41.4),(-340,41.8),(-328.1,42.6)],[(-373.7,-372.1,33.3),(-361.6,-359.9,34.8),(-349.9,-347.9,36),(-340.9,-339.1,36.4)])[::-1]+[(34.2,-381),(33.2,-384.6)],'Refrigerated cargo')
    K(1112,'CARGO',[(15.6,-394.1),(15.6,-386),(34.2,-385.4),(35,-382.5),(38.2,-382.5),(37,-394.1)],'Under No. 4 hatch, starboard')
    for a,b,x,y,w in((1014,1200,-34.6,-331.4,2.45),(1061,1200,-21.2,-339.6,2.45),(47,1200,-18.6,-352.4,2.45),(30,1200,-17.8,-362.3,2.45),(1021,1200,-15.6,-378.1,2.45),(1051,1200,-13.1,-375.7,2.45),(43,1200,-12.6,-360.6,2.45),(24,1200,-21.5,-331.6,2.45),(1050,1021,12.9,-382.6,2.45),(1021,1112,15.3,-390.3,2.45),(1112,1012,23.2,-385.2,2.45)): D.door(a,b,x,y,w)
    drop((43,50),(30,21),(24,26))
    # ---- refrigerated holds between bulkheads N and O
    D.remove(15,16,19,46,68,62,59,54,22,60,42,72,63,64)
    K(1016,'COLDCARGO',[(.1,-396.3),(.1,-421.1),(-8.7,-421.1),(-8.7,-438.2),(.1,-438.2),(.1,-448.3),(-4.95,-448.3),(-4.95,-445.1),(-10.1,-445.1),(-10.1,-448.3)]+framed([(-448.3,-23.8),(-437,-26.6),(-424.7,-29.4),(-413,-31.8),(-404.2,-33.4),(-396.3,-35)],[(-438,-436.2,-20.8),(-425.6,-423.9,-23),(-414,-412.2,-25.2),(-405,-403.1,-27.1)]),'Refrigerated cargo, port')
    K(1015,'COLDCARGO',[(2.75,-395.9),(2.75,-421.1),(12.15,-421.1),(12.15,-438.2),(2.75,-438.2),(2.75,-448)]+framed([(-448,26.4),(-435.9,29.3),(-423.7,31.8),(-411.5,34.4),(-402.1,36.1),(-395.9,37)],[(-437.8,-435.9,24.3),(-425.5,-423.7,26.6),(-413.4,-411.5,28.8),(-404.2,-402,30.4)]),'Refrigerated cargo, starboard')
    D.rect(1072,'TRUNK',-8.6,-6,-449.1,-446.5,'Escape from the shaft tunnels, a closed trunk',ins=False); D.rect(1064,'TRUNK',-2.6,5,-506.9,-502.95,'Ventilator and escape of the shaft tunnel',ins=False)
    D.remove(44); D.rect(1044,'HATCH',-7.3,10.2,-436.4,-423,'No. 5 hatch',ins=False); D.door(1016,1044,-8,-431.3,4.4); D.door(1015,1044,11.2,-431.3,4.4); D.door(1112,1015,20.5,-395,2.45,g); D.names[8]='No. 6 hold'
    # ---- refrigerating flat beside the engines
    D.remove(33); K(1033,'CO2ROOM',[(-30.4,-271.8),(-30.4,-268.5),(-29.6,-268.1),(-29.6,-247.2)]+framed([(-271.8,-44.5),(-247.2,-44.5)],[(-264.4,-263,-40.5),(-258.8,-257.4,-40.5),(-252.8,-251.7,-40.7)])[::-1],'Carbonic acid evaporator room'); D.door(1033,53,-37.2,-246.5); D.names[53]='Brine pump room'
    D.x['great']={'holds':'Bunker hatch 45: double doors to the baggage at (-10.25, 154.2) and to the mail room at (9.65, 154.2), one door to the specie room at (5.7, 159.85) (plate, P). Lay the hatch covers so that one can cross to the specie room. No. 5 hatch 1044: a wide door to each refrigerated hold at (-8, -431.3) and (11.2, -431.3) (P). Hatches 48 and 41 are openings in the floor of holds No. 1 and 2, not closed trunks (P). No. 4 hatch comes down through the ceilings of 1021 (x -29.7 to -23.6, y -394 to -387.7) and 1112 (x 25.8 to 31.7, y -394 to -386.2), No. 6 through that of room 8 (x -7.6 to 10.7, y -466.3 to -456.2), all as broken lines on the plate (P). Levels on the profile in Plate III, in feet above the flat part of the tank top (P, +-0.3): orlop 20.7 in the mail and baggage rooms, 18.8 rising to 19.9 in hold No. 2 (a step down of about 2 at bulkhead C), 22.6 rising to 24.8 in hold No. 1; G Deck 31 at bulkhead B. LOWER ORLOP, in hold No. 1 only (own small plan on Plate V, not in plans/): a deck 15.5 rising to 17.4, so 7.2 under the orlop, y 221.3 to 267.4, half width inside 17 at bulkhead B and 7 at A, with the hatch opening x -7 to 7, y 226 to 238.5; ahead of bulkhead A on that level the peak tank. The tank top itself climbs from 0 at y 230 to 6 at bulkhead A.',
     'dynamo':'The switchboard platform 24 looks on to the open space over the dynamos along y -340.2, x -13 to 25.7: the plate names them platform and air space, so a rail and no wall there (S, my reading).'}
    D.x['fittings']={'24':{'partition or step':[[-19.4,-333.6,-327.7]]},'key':'x, y from, y to: a line on the plate just inside the door of the platform'}
    D.notes=['Mail room and baggage: one wall on the centre line with one door; three coal shoots on each side and two shafts at bulkhead D stand in the rooms, the mail stair stands open in the mail room (plate, P).',
     'Ship’s stores: the passage from the foot of the stores stair runs inboard and aft with a door to every store: wine and spirits, champagne, fruit and vegetables, groceries, mineral waters, stewards’ work stores, bulk store, and to the switchboard platform (1911 plate, P). The tracing had taken it for a part of the wine store. The stair stands 2.7 ft further to port than on the plate, in its common place on all decks, and the wine store gives way.',
     'Bulk store: one room across the ship round a closed box that the plate does not name, with doors to the empties and to the space under No. 4 hatch, and from there to the refrigerated cargo (plate, P). The tracing had cut it along the centre line.',
     'Refrigerated holds between bulkheads N and O: two chambers up to the lined ship’s side with insulated web frames, entered from No. 5 hatch by a wide door on each side (plate, P). A thin line 4 to 8 ft inside the walls was traced as a wall; the frames and the lining stand outside of it, so it is none (S, my reading).',
     'Bulkhead N: the British report lists one watertight door on this deck (P) and the plate does not show it. The door at (20.5, -395) is a guess (G).',
     'Specie room, baggage and mail room open on the bunker hatch (plate, P). The door from the baggage room into the coal bunker was false: no door in bulkhead D on this deck (British report, P).',
     'Firemen’s spiral stairs: one closed box for both (plate, P). Its two doors to holds No. 1 and 2 are not on the ship: they only let a visitor in (G). The British report has no door in bulkhead B. Hold No. 6 is reached by its hatch only.',
     'Store in the bow, stewards’ stores and empties: walls after the plate (P); the tracing had followed the centre line.']
    return D
DECKS['O']=O_
# ------------------------------------------------------------------ Tank top
def T_():
    D=Deck('T'); drop=lambda *q:D.drop.extend(list(t) for t in q); K=lambda i,k,P,n:D.room(i,k,P,n,ins=False)
    D.remove(28,50,31,62,64); K(1028,'FIREMENPASS',[(-3.65,118.1),(5.1,118.1),(5.1,215.5),(9.7,215.5),(9.7,220.6),(-7.5,220.6),(-7.5,215.5),(-3.65,215.5)],'Firemen’s passage and pipe tunnel')
    K(1062,'WTDOOR',[(-7.2,108.8),(8.2,108.8),(9.2,116.7),(9.2,117.4),(-7.2,117.4)],'Way through the bunkers to boiler room 6'); D.door(1028,1062,.7,117.75,3)
    # holds: the slanting lines are the edge of the inner bottom, not walls
    D.remove(20,22,27,14,45,16,46,59,70,71,60,15,24,23,12)
    K(1027,'CARGO',[(-16.8,221.3),(17,221.3),(8.6,267.5),(-7.6,267.5)],'No. 1 hold'); K(1016,'CARGO',[(-28.4,169.6),(-4,169.6),(-4,215.1),(-7.9,215.1),(-7.9,220.4),(-18,220.4)],'No. 2 hold, port'); K(1014,'CARGO',[(5.6,169.3),(29.3,169.3),(19,220.4),(10.1,220.4),(10.1,215.1),(5.6,215.1)],'No. 2 hold, starboard')
    K(1059,'FWTANK',[(-31,163.5),(-4,163.5),(-4,168.7),(-30,168.7)],'Fresh water tank'); K(1060,'FWTANK',[(5.6,163.1),(31.3,163.1),(30.2,168.4),(5.6,168.4)],'Fresh water tank')
    K(1015,'CARGO',[(-37.9,118.4),(-4,118.4),(-4,162.8),(-31.2,162.8)],'No. 3 hold, port: cargo or reserve coal'); K(1023,'CARGO',[(5.5,118),(39.3,118),(31.7,162.5),(5.5,162.5)],'No. 3 hold, starboard: cargo or reserve coal'); D.door(1062,1015,-5.7,117.9); D.door(1062,1023,7.2,117.7)
    # electric engine room and tunnels
    D.remove(4,33,35,57,11); K(1004,'DYNAMOROOM',[(-19.9,-395.9),(21.8,-395.9),(21.8,-328.9),(11,-328.9),(9,-332.7),(-7.6,-332.7),(-9.6,-328.9),(-19.9,-328.9)],'Electric engine room')
    K(1011,'TUNNEL',[(-28,-397),(28.3,-397),(26.5,-413),(17.8,-450.6),(-14.2,-450.6),(-20,-427),(-26.5,-405)],'Shaft tunnels'); D.door(3,1004,14.7,-328.3,3); D.door(1004,1011,4.6,-396.4,3); D.door(1011,36,5.0,-451.2,3)
    D.x['great']={'tunnels':'Firemen’s passage on the profile in Plate III (P, +-0.3 ft): floor 2.2 ft over the tank top, crown 10.0 ft over it, so 7.8 ft clear, level from the spiral stairs to boiler room 6. The lobby and the casing of both spirals stand abaft bulkhead B, y 215.5 to 220.6, and run up closed through hold No. 2 and the orlop to G Deck.'}
    D.notes=['Firemen’s passage: one tunnel from the lobby at the foot of both spiral stairs to boiler room 6, through bulkhead C without a door; one sliding watertight door at its after end (1911 plate and British report, P). The tracing had cut it into three.',
     'Two hinged doors beside that end lead from the way through the bunkers into the reserve coal hold (plate, P).',
     'Slanting lines from bulkhead B to D and from M to the stern are the edge of the inner bottom, not walls (S, my reading of the plate against the sections): holds, fresh water tanks, electric engine room and shaft tunnel run to the ship’s side or to the tanks.',
     'Watertight doors in bulkheads M, N and O at x 14.7, 4.6 and 5 as lettered on the plate (P).']
    return D
DECKS['T']=T_
# ------------------------------------------------------------------ F Deck
F_POLY={   # clear outlines: kind, name for the visitor, outline, holes
1000:["S-CORR","",[[-41.23,-350.26],[-41.23,-353.24],[-15.51,-353.25],[-15.51,-362.12],[-15.74,-362.34],[-15.96,-362.69],[-40.54,-362.69],[-40.54,-365.49],[-15.59,-365.49],[-15.59,-383.36],[-15.9,-383.83],[-16.12,-384.15],[-39.6,-384.15],[-39.6,-386.65],[-15.71,-386.65],[-15.71,-386.72],[-15.68,-386.72],[-15.68,-395.26],[-10.96,-395.26],[-10.95,-383.73],[-1.78,-383.73],[-1.78,-395.16],[1.05,-395.15],[1.05,-383.83],[10.19,-383.83],[10.19,-383.85],[10.4,-383.85],[10.4,-386.39],[38.7,-386.39],[38.7,-383.99],[14.58,-383.99],[14.58,-362.75],[15.13,-362.03],[40.5,-362.03],[40.5,-359.11],[14.81,-359.11],[14.81,-359.05],[14.67,-359.05],[14.67,-346.78],[41.11,-346.78],[41.11,-344.03],[10.17,-344.03],[10.17,-347.26],[-10.81,-347.26],[-10.81,-332.26],[-15.45,-332.26],[-15.45,-350.08],[-15.52,-350.08],[-15.52,-350.24],[-25.57,-350.24],[-25.57,-350.08],[-25.73,-350.08],[-25.73,-332.42],[-36.23,-332.42],[-36.23,-334.91],[-28.72,-334.91],[-28.72,-350.28]],[[-10.75,-359.24],[-10.67,-359.24],[-10.67,-355.47],[10.12,-355.47],[10.12,-366.49],[-10.75,-366.49]],[[2.5,-381.29],[-11.31,-381.29],[-11.31,-368.61],[10.05,-368.61],[10.05,-381.4],[2.5,-381.4]]],
1003:["T-CORR","",[[-28.9,-478.74],[-5.88,-478.74],[-5.88,-491.95],[-23.4,-491.95],[-23.4,-493.73],[-5.0,-493.73],[-5.0,-506.49],[-17.38,-506.49],[-17.38,-507.18],[-16.67,-508.72],[-5.11,-508.72],[-5.11,-515.22],[-2.42,-515.22],[-2.42,-499.79],[1.6,-499.79],[1.61,-515.23],[4.83,-515.23],[4.83,-508.49],[16.05,-508.49],[16.71,-506.31],[4.77,-506.31],[4.77,-497.01],[9.16,-497.01],[9.16,-493.66],[22.2,-493.65],[22.2,-491.75],[9.32,-491.75],[9.32,-491.66],[9.23,-491.66],[9.23,-478.6],[27.52,-478.6],[27.52,-475.85],[12.89,-475.85],[12.89,-475.83],[12.75,-475.83],[12.75,-461.05],[13.46,-461.01],[13.6,-460.87],[31.91,-460.87],[31.91,-458.5],[12.12,-458.5],[11.78,-458.16],[11.78,-450.75],[9.55,-450.75],[9.55,-473.85],[8.95,-474.02],[8.95,-475.03],[-9.65,-475.03],[-9.65,-450.85],[-11.59,-450.85],[-11.59,-458.94],[-11.7,-458.94],[-11.7,-459.03],[-32.12,-459.03],[-32.12,-461.1],[-13.0,-461.1],[-12.74,-461.12],[-12.74,-475.74],[-28.9,-475.75]],[[-2.51,-492.9],[-2.51,-485.05],[4.96,-485.05],[5.33,-485.35],[5.33,-492.39],[4.92,-492.9]]],
1005:["S-CORR","",[[-42.85,-298.43],[-42.85,-301.33],[-25.96,-301.33],[-25.5,-301.8],[-25.5,-319.43],[-25.64,-319.5],[-25.64,-320.09],[-26.75,-320.09],[-26.8,-320.15],[-42.04,-320.15],[-42.04,-322.71],[-25.61,-322.71],[-25.32,-323.08],[-25.32,-331.5],[28.81,-331.51],[28.81,-329.2],[29.22,-328.8],[36.57,-328.8],[36.57,-331.47],[40.98,-331.47],[40.98,-326.01],[25.68,-326.01],[25.68,-301.01],[43.0,-301.0],[43.0,-298.35],[25.72,-298.35],[25.72,-289.02],[45.63,-289.02],[45.63,-286.55],[35.56,-286.55],[35.56,-286.49],[35.41,-286.49],[35.41,-273.45],[32.82,-273.45],[32.81,-286.71],[21.92,-286.71],[21.92,-325.07],[21.79,-325.15],[21.79,-326.0],[18.12,-326.0],[18.12,-328.0],[-11.02,-328.0],[-11.02,-326.16],[-20.82,-326.16],[-20.93,-326.0],[-21.4,-326.0],[-21.4,-325.28],[-21.59,-324.99],[-21.59,-286.1],[-31.36,-286.1],[-31.4,-286.02],[-31.74,-286.02],[-31.74,-273.38],[-34.32,-273.38],[-34.32,-285.89],[-34.45,-285.89],[-34.45,-286.1],[-42.18,-286.1],[-42.18,-288.84],[-41.74,-289.1],[-25.52,-289.1],[-25.52,-298.43]]],
1006:["T-CORR","",[[-43.16,95.46],[-43.16,93.24],[-20.89,93.24],[-20.89,93.14],[-20.86,93.14],[-20.86,80.6],[-20.93,80.6],[-20.93,80.57],[-43.65,80.57],[-43.65,77.98],[-21.18,77.98],[-21.14,77.9],[-20.87,77.9],[-20.87,77.42],[-20.66,77.03],[-20.7,70.81],[-20.88,67.6],[-19.31,67.6],[-17.8,71.14],[-17.8,77.76],[-17.78,78.0],[-12.6,78.0],[-12.6,80.57],[-17.75,80.57],[-17.75,80.68],[-17.83,80.68],[-17.83,93.18],[-17.75,93.18],[-17.75,93.29],[-12.6,93.29],[-12.6,95.64],[-17.9,95.64],[-17.9,108.42],[-9.3,108.42],[-9.3,110.3],[-6.4,110.3],[-6.4,108.32],[17.91,108.32],[17.91,95.58],[12.65,95.58],[12.65,93.35],[17.98,93.35],[17.98,80.5],[12.65,80.5],[12.65,77.83],[18.17,77.83],[18.16,64.81],[12.65,64.81],[12.65,62.64],[30.12,62.64],[30.12,64.77],[21.99,64.77],[21.99,65.22],[21.95,65.24],[21.95,77.79],[43.25,77.79],[43.25,80.25],[21.98,80.25],[21.98,80.28],[21.89,80.28],[21.89,93.52],[42.2,93.53],[42.2,95.66],[21.74,95.66],[21.74,108.29],[41.23,108.29],[41.23,110.94],[21.64,110.96],[21.64,114.23],[17.12,114.23],[16.9,113.96],[-10.01,113.96],[-10.94,114.68],[-10.94,117.79],[-19.48,117.79],[-19.91,118.22],[-19.91,124.05],[-26.57,124.05],[-26.57,110.81],[-42.31,110.81],[-42.31,107.49],[-37.23,107.49],[-37.23,108.3],[-20.95,108.28],[-20.95,95.46]]],
1012:["T-CORR","",[[10.35,162.25],[10.35,148.72],[12.22,148.72],[12.22,157.22],[22.46,157.22],[22.46,130.11],[24.6,130.11],[24.6,139.87],[38.13,139.87],[38.13,142.2],[24.68,142.2],[24.68,160.44],[35.21,160.44],[35.21,161.43],[34.53,161.43],[34.53,162.25]]],
1014:["S-CORR","",[[-39.0,-424.13],[-39.0,-426.65],[-13.9,-426.65],[-13.9,-438.75],[-36.6,-438.75],[-36.6,-441.43],[-7.24,-441.43],[-7.24,-438.63],[-9.26,-438.63],[-9.8,-438.62],[-9.8,-437.74],[-9.81,-437.72],[-9.81,-427.22],[-10.67,-426.86],[-11.36,-426.86],[-11.36,-395.98],[-15.78,-395.98],[-15.78,-405.44],[-38.27,-405.44],[-38.27,-407.94],[-15.98,-407.94],[-15.98,-423.98],[-16.0,-424.11]]],
1015:["E-CORR","",[[27.2,-214.2],[27.2,-272.6],[30.35,-272.6],[30.35,-252.85],[45.9,-252.85],[45.9,-250.65],[30.35,-250.65],[30.35,-228.8],[46.05,-228.8],[46.05,-226.8],[30.35,-226.8],[30.35,-216.0],[36.95,-216.0],[36.95,-214.2]]],
1018:["S-CORR","",[[10.07,-426.86],[8.61,-426.86],[8.61,-438.62],[6.47,-438.62],[6.47,-441.24],[35.72,-441.24],[35.72,-438.5],[14.11,-438.5],[14.11,-429.53],[14.31,-429.53],[14.31,-429.4],[34.13,-429.4],[34.13,-426.92],[14.67,-426.92],[14.67,-407.69],[15.3,-407.69],[15.34,-407.64],[36.96,-407.64],[36.96,-405.27],[13.99,-405.27],[13.54,-405.0],[13.54,-402.67],[10.17,-402.67],[10.17,-426.15],[10.07,-426.22]]],
1019:["CASING","",[[20.76,-162.81],[20.76,-143.95],[12.45,-143.95],[12.45,-135.5],[-10.95,-135.5],[-10.95,-143.95],[-19.92,-143.95],[-19.92,-162.81]]],
1020:["T-CORR","",[[-15.64,186.49],[-15.4,186.24],[-15.14,185.98],[-15.14,169.78],[-11.0,169.78],[-11.0,185.89],[-10.9,185.96],[-10.9,186.75],[8.45,186.76],[8.5,186.73],[9.26,186.73],[10.18,186.02],[10.18,169.77],[12.69,169.77],[12.69,183.54],[23.74,183.54],[23.74,186.64],[29.62,186.64],[29.92,187.0],[29.92,189.24],[15.07,189.24],[14.67,189.65],[14.67,198.86],[26.31,198.86],[26.31,203.54],[23.02,203.54],[23.02,203.64],[22.87,203.64],[22.87,206.0],[-27.09,206.0],[-27.65,205.28],[-27.65,203.62],[-14.47,203.61],[-14.47,189.41],[-30.83,189.41],[-30.83,186.49]],[[-11.25,203.71],[-11.25,203.76],[10.22,203.74],[10.22,189.57],[-11.22,189.57],[-11.22,189.68],[-11.3,189.68],[-11.3,203.71]]],
1021:["CASING","",[[11.95,-88.01],[11.95,-79.55],[20.65,-79.55],[20.65,-60.99],[-19.93,-60.99],[-19.93,-79.55],[-11.05,-79.55],[-11.05,-88.01]]],
1022:["CASING","",[[-20.4,-30.25],[-20.4,-45.74],[20.2,-45.74],[20.2,-30.25],[12.6,-30.25],[12.6,-18.8],[-12.0,-18.8],[-12.0,-30.25]]],
1024:["SWIMMING","",[[18.65,14.95],[34.55,14.95],[34.55,17.65],[45.05,17.65],[44.75,59.5],[41.2,59.5],[41.2,62.2],[18.65,62.2]]],
1025:["STEWARDS42","Third class stewards, 42 berths",[[-45.37,-42.3],[-24.1,-42.3],[-24.1,-36.55],[-20.8,-36.55],[-20.8,-18.67],[-20.56,-18.37],[-12.25,-18.37],[-12.25,-16.8],[-45.37,-16.8],[-45.37,-27.91],[-42.2,-27.91],[-42.2,-30.92],[-45.35,-30.92]]],
1026:["E-CORR","",[[-31.25,-262.05],[-26.0,-262.05],[-26.0,-214.3],[-45.6,-214.3],[-45.6,-217.25],[-28.9,-217.25],[-28.9,-235.65],[-45.6,-235.65],[-45.6,-238.2],[-28.9,-238.2],[-28.9,-256.55],[-40.05,-256.55],[-40.05,-258.35],[-31.25,-258.35]]],
1027:["TB-CORR","",[[-36.1,-0.75],[-36.1,-6.8],[-33.3,-6.8],[-33.3,-3.15],[-10.95,-3.15],[-10.95,0.43],[6.35,0.43],[6.35,-6.05],[12.4,-6.05],[12.4,7.8],[-13.85,7.8],[-13.85,-0.75]]],
1028:["STEWARDS34","Third class stewards, 34 berths",[[-45.65,-205.11],[-10.09,-205.11],[-10.09,-190.98],[-20.9,-190.98],[-20.9,-184.87],[-29.27,-184.87],[-29.27,-190.5],[-42.58,-190.5],[-42.58,-193.79],[-45.65,-193.79]]],
1029:["LINENDRY","Linen drying room",[[-44.56,35.6],[-23.25,35.6],[-23.25,53.15],[-21.5,53.15],[-21.5,62.1],[-41.1,62.1],[-41.1,59.7],[-44.56,59.7]]],
1030:["COOLING","Cooling room of the Turkish baths",[[13.1,-17.2],[21.7,-17.2],[21.7,-27.8],[28.9,-27.8],[28.9,7.8],[17.75,7.8],[17.75,3.1],[13.1,3.1]]],
1036:["STORE","Forepeak store",[[-8.63,279.44],[-2.72,279.44],[-2.72,282.55],[0.47,282.55],[0.47,279.42],[6.63,279.42],[5.2,285.0],[0.5,303.5],[-2.3,303.5]]],
1039:["STORE","Stern store",[[-10.0,-522.5],[-0.95,-540.7],[0.44,-540.7],[9.06,-523.56],[9.06,-522.5],[2.87,-522.5],[2.87,-526.95],[-1.3,-526.95],[-1.3,-522.5]]],
1041:["TEMPERATE","Temperate room",[[33.3,-42.7],[33.3,-39.2],[21.7,-39.2],[21.7,-28.4],[45.4,-28.4],[45.4,-42.7]]],
1047:["TB-CORR","",[[-2.15,8.45],[45.1,8.45],[45.1,10.4],[42.45,10.4],[42.45,14.52],[-2.15,14.54]]],
1056:["TB-CORR","Passage of the Turkish baths",[[29.3,-27.8],[32.3,-27.8],[32.3,1.95],[29.3,1.95]]],
1064:["E-LAV","Engineers’ lavatory",[[-45.45,-272.6],[-26.05,-272.6],[-26.05,-262.4],[-31.6,-262.4],[-31.6,-264.0],[-31.15,-264.0],[-31.15,-265.55],[-45.45,-265.55]]],
1067:["ENG2","Two fourth engineers",[[-45.6,-247.2],[-45.6,-238.55],[-36.15,-238.55],[-36.15,-245.5],[-38.3,-245.5],[-38.3,-247.2]]],
1069:["BAKERS8","Bakers, 8 berths",[[-29.69,-179.35],[-29.69,-190.13],[-45.8,-190.13],[-45.8,-179.35]]],
1073:["T4","",[[-13.12,-515.6],[-13.12,-516.34],[-10.4,-521.95],[-0.3,-521.95],[-0.3,-515.6]]],
1074:["T8","",[[-35.14,169.93],[-25.03,169.93],[-25.03,185.85],[-31.9,185.85]]],
1076:["ENG2","Two assistant third engineers",[[30.7,-226.45],[30.7,-216.35],[36.95,-216.35],[36.95,-223.95],[46.05,-223.95],[46.05,-226.45]]],
1077:["ENG2","Two assistant electricians",[[-34.35,-213.95],[-34.35,-208.4],[-45.7,-208.4],[-45.7,-205.9],[-26.2,-205.9],[-26.2,-213.95]]],
1078:["T8","",[[24.18,169.75],[33.9,169.75],[30.0,186.22],[24.18,186.22]]],
1079:["CHIEFENG","Chief engineer",[[46.05,-223.6],[37.3,-223.6],[37.3,-205.95],[46.05,-205.95]]],
1080:["T8","",[[-40.73,126.88],[-29.54,126.88],[-29.54,139.75],[-39.04,139.93],[-39.9,133.2],[-36.83,133.2],[-36.83,130.3],[-40.4,130.3]]],
1081:["ENG2","Two assistant engineers",[[-35.65,-235.3],[-35.65,-228.7],[-45.6,-228.7],[-45.6,-226.4],[-29.25,-226.4],[-29.25,-235.3]]],
1083:["S4","",[[-34.5,-450.1],[-13.85,-450.1],[-13.85,-441.9],[-22.85,-441.9],[-22.85,-447.85],[-34.85,-447.85]]],
1084:["T10","",[[41.82,96.06],[30.04,96.06],[30.04,107.89],[41.82,107.89]]],
1087:["PURSERCLERKS","Three writers",[[30.7,-250.3],[30.7,-241.45],[45.95,-241.45],[45.95,-243.45],[37.0,-243.45],[37.0,-250.3]]],
1088:["ENG2","Two sixth engineers",[[-45.6,-226.05],[-45.6,-223.7],[-35.65,-223.7],[-35.65,-217.6],[-29.25,-217.6],[-29.25,-226.05]]],
1089:["ELECBATH","Electric bath",[[33.55,-0.5],[45.3,-0.5],[45.3,7.8],[33.55,7.8]]],
1091:["ASHPLACE","Ash place of boiler room No. 6",[[-43.9,62.85],[-28.65,62.85],[-28.65,71.35],[-43.7,71.35],[-43.7,68.2],[-41.0,68.2],[-41.0,65.1],[-43.9,65.1]]],
1095:["S4","",[[-38.5,-427.4],[-37.25,-435.75],[-23.6,-435.75],[-23.6,-427.4]]],
1096:["POTATOWASH","Potato washing place",[[37.45,-199.1],[45.1,-199.1],[45.1,-195.25],[44.0,-194.5],[44.0,-191.05],[37.45,-191.05]]],
1099:["BRINEPUMP","Hot air plant of the Turkish baths",[[29.6,-54.5],[21.2,-54.5],[21.2,-40.2],[29.6,-40.2]]],
1102:["T8","",[[-41.48,118.43],[-27.25,118.43],[-27.25,126.5],[-40.6,126.5]]],
1103:["TBATTENDANTS","Turkish bath attendants",[[-33.4,-16.4],[-45.35,-16.4],[-45.35,-7.15],[-33.4,-7.15]]],
1105:["ENG2","Assistant second and assistant third engineer",[[30.7,-262.1],[30.7,-253.2],[37.0,-253.2],[37.0,-259.9],[45.85,-259.9],[45.85,-262.1]]],
1106:["T6","",[[-37.49,151.38],[-24.89,151.38],[-24.89,160.06],[-34.13,160.06],[-34.13,157.4],[-36.7,157.4]]],
1107:["T6","",[[30.5,62.75],[44.0,62.75],[44.0,64.8],[40.9,64.8],[40.9,67.9],[36.5,67.9],[36.5,71.2],[30.5,71.2]]],
1108:["S4","",[[28.58,-404.83],[39.2,-404.83],[40.5,-395.96],[28.58,-395.96]]],
1109:["BAKERY","Third class bakery",[[11.3,-205.2],[11.3,-191.15],[20.85,-191.15],[20.85,-199.55],[23.45,-199.55],[23.45,-205.2]]],
1110:["ASHPLACE","Ash place of boiler room No. 3",[[-45.3,-109.0],[-32.35,-109.0],[-32.35,-100.4],[-45.3,-100.4],[-45.3,-104.0],[-42.25,-104.0],[-42.25,-106.6],[-45.3,-106.6]]],
1111:["ASHPLACE","Ash place of boiler room No. 2",[[45.9,-169.2],[33.9,-169.2],[33.9,-160.75],[45.9,-160.75]]],
1112:["OFFICER","Senior second engineer",[[45.95,-238.4],[37.25,-238.4],[37.25,-229.15],[45.95,-229.15]]],
1115:["MAILCLERKS","Two mail clerks",[[24.9,121.45],[29.45,121.45],[29.45,124.85],[39.45,124.85],[38.75,129.95],[24.9,129.95]]],
1118:["S4","",[[39.55,-417.05],[28.3,-417.05],[28.3,-408.0],[39.55,-408.0]]],
1119:["CELLLAV","Lavatory",[[-2.5,8.6],[-17.2,8.6],[-17.2,14.4],[-2.5,14.4]]],
1121:["T6","",[[24.94,142.55],[36.9,142.55],[36.2,150.65],[24.94,150.65]]],
1129:["S4","",[[-43.13,-374.58],[-33.1,-374.58],[-33.1,-383.8],[-43.13,-383.8]]],
1130:["S4","",[[-43.91,-353.59],[-33.15,-353.59],[-33.15,-362.34],[-43.91,-362.34]]],
1131:["OFFICER","Junior second engineer",[[-45.55,-265.2],[-45.55,-256.55],[-40.4,-256.55],[-40.4,-258.7],[-34.95,-258.7],[-34.95,-265.2]]],
1133:["SHAMPOO","Shampooing room",[[32.7,-17.2],[45.4,-17.2],[45.4,-6.9],[37.75,-6.9],[37.75,-9.85],[32.7,-9.85]]],
1134:["SHAMPOO","Shampooing room",[[32.7,-27.8],[45.4,-27.8],[45.4,-17.6],[32.7,-17.6]]],
1150:["S4","",[[-43.58,-365.87],[-33.2,-365.87],[-33.2,-374.06],[-43.58,-374.06]]],
1152:["S4","",[[42.18,-383.53],[33.39,-383.53],[33.39,-374.23],[42.18,-374.23]]],
1156:["S4","",[[31.67,-395.03],[31.67,-386.8],[41.5,-386.8],[41.5,-395.03]]],
1165:["S4","",[[-42.43,-387.12],[-32.75,-387.12],[-32.75,-395.13],[-42.43,-395.13]]],
1169:["ENG2","Two assistant second engineers",[[30.7,-241.1],[30.7,-229.15],[36.9,-229.15],[36.9,-238.75],[45.95,-238.75],[45.95,-241.1]]],
1174:["HOTROOM","Hot room",[[38.4,-54.4],[30.4,-54.4],[30.4,-43.1],[38.4,-43.1]]],
1177:["CHIEFENGLAV","Chief engineer’s bathroom",[[36.95,-213.85],[27.3,-213.85],[27.3,-206.0],[36.95,-206.0]]],
1182:["S2","",[[-35.64,-441.94],[-35.64,-445.09],[-34.9,-447.5],[-23.2,-447.5],[-23.2,-441.94]]],
1183:["T4","",[[-27.65,206.62],[-16.56,206.62],[-16.56,213.08],[-26.2,213.08]]],
1184:["OFFICER","Third engineer",[[-34.95,-256.2],[-45.55,-256.2],[-45.55,-249.75],[-34.95,-249.75]]],
1189:["T4","",[[38.82,135.12],[38.21,135.12],[38.21,133.54],[36.99,133.54],[36.64,133.1],[36.64,130.42],[31.23,130.42],[31.23,139.59],[38.82,139.59]]],
1192:["MAILCLERKS","Two mail clerks",[[40.1,117.95],[29.8,117.95],[29.8,124.45],[40.1,124.45]]],
1193:["ASHPLACE","Ash place of boiler room No. 4",[[32.65,-6.55],[35.85,-6.55],[35.85,-3.7],[41.55,-3.7],[41.55,-6.55],[45.4,-6.55],[45.4,-0.85],[32.65,-0.85]]],
1194:["T4","",[[15.19,206.35],[25.0,206.35],[23.6,213.16],[15.19,213.16]]],
1205:["LOCKER","",[[34.46,162.68],[24.82,162.68],[24.82,169.02],[34.46,169.02]]],
1208:["LINEN","Linen",[[-15.4,118.3],[-19.15,118.3],[-19.15,124.85],[-15.4,124.85]]],
1211:["T4","",[[-25.55,168.89],[-25.55,163.17],[-35.76,163.17],[-35.76,168.89]]],
1213:["ENG2","Two assistant fourth engineers",[[-36.0,-235.3],[-45.6,-235.3],[-45.6,-229.05],[-36.0,-229.05]]],
1216:["ENG2","Two engineers",[[-34.7,-213.95],[-45.7,-213.95],[-45.7,-208.75],[-34.7,-208.75]]],
1218:["LOCKER","Locker",[[-25.9,-331.6],[-28.2,-331.6],[-28.2,-323.05],[-25.9,-323.05]]],
1220:["ENG2","Two fifth engineers",[[-36.0,-223.35],[-45.6,-223.35],[-45.6,-217.6],[-36.0,-217.6]]],
1225:["T4","",[[-0.35,-457.0],[-8.8,-457.0],[-8.8,-450.8],[-0.35,-450.8]]],
1227:["ASSTSTEWARD","Assistant second steward",[[27.95,-417.1],[21.8,-417.1],[21.8,-408.0],[27.95,-408.0]]],
1245:["T2","",[[23.61,189.63],[28.9,189.63],[26.9,198.51],[23.61,198.51]]],
1255:["T4","",[[-19.54,151.56],[-24.54,151.56],[-24.54,160.17],[-19.54,160.17]]],
1267:["OFFICER","Second engineer",[[45.85,-259.55],[37.35,-259.55],[37.35,-253.2],[45.85,-253.2]]],
1274:["BREAD","Bread room",[[28.4,-199.2],[21.4,-199.2],[21.4,-193.65],[28.4,-193.65]]],
1278:["STEAMROOM","Steam room",[[45.3,-54.5],[38.8,-54.5],[38.8,-46.3],[45.3,-46.3]]],
1282:["LOCKER","",[[16.25,162.65],[10.39,162.65],[10.39,169.05],[16.25,169.05]]],
1284:["BR","Engineers’ bathroom",[[36.9,-272.7],[30.7,-272.7],[30.7,-267.1],[36.9,-267.1]]],
1286:["T2","",[[12.2,-458.11],[12.2,-450.79],[16.94,-450.79],[16.94,-458.11]]],
1290:["T2","",[[8.6,-474.65],[4.1,-474.65],[4.1,-467.5],[8.6,-467.5]]],
1294:["BR","Engineers’ bathroom",[[-29.25,-256.2],[-34.6,-256.2],[-34.6,-249.75],[-29.25,-249.75]]],
1296:["LOCKER","Steward’s locker",[[9.7,-373.8],[2.9,-373.8],[2.9,-369.1],[9.7,-369.1]]],
1301:["T4","",[[3.75,-474.65],[-3.95,-474.65],[-3.95,-467.5],[3.75,-467.5]]],
1304:["T2","",[[-20.07,163.15],[-25.07,163.15],[-25.07,169.05],[-20.07,169.05]]],
1311:["TRUNK","",[[-33.9,14.8],[-44.8,14.8],[-44.8,17.0],[-33.9,17.0]]],
1312:["T2","",[[-19.6,163.16],[-19.6,168.97],[-15.46,168.97],[-15.46,163.16]]],
1315:["T2","",[[-5.44,-499.42],[-9.93,-499.42],[-9.93,-494.24],[-5.44,-494.24]]],
1317:["TRUNK","",[[45.0,14.9],[34.9,14.9],[34.9,17.3],[45.0,17.3]]],
1318:["TRUNK","",[[-36.9,-163.4],[-45.6,-163.4],[-45.6,-160.8],[-36.9,-160.8]]],
1320:["ASHEJECTOR","",[[-36.5,-6.75],[-45.3,-6.75],[-45.3,-4.3],[-36.5,-4.3]]],
1325:["BR","Bathroom",[[3.0,-366.0],[-3.3,-366.0],[-3.3,-359.4],[3.0,-359.4]]],
1329:["T2","",[[2.8,189.95],[-3.85,189.95],[-3.85,196.75],[2.8,196.75]]],
1333:["T2","",[[2.35,206.55],[-3.95,206.55],[-3.95,213.2],[2.35,213.2]]],
1335:["T2","",[[2.75,197.1],[-3.85,197.1],[-3.85,203.4],[2.75,203.4]]],
1343:["TRUNK","",[[42.1,-103.3],[36.6,-103.3],[36.6,-101.1],[42.1,-101.1]]],
1348:["COOLROOM","Cold box of the butcher’s shop",[[28.0,-204.6],[24.4,-204.6],[24.4,-199.8],[28.0,-199.8]]],
1354:["LOCKER","Locker",[[-41.08,-365.5],[-43.4,-365.5],[-43.4,-362.74],[-41.08,-362.74]]],
1359:["LOCKER","Locker",[[-17.9,39.85],[-19.8,39.85],[-19.8,43.3],[-17.9,43.3]]],
1366:["LOCKER","Locker",[[-8.65,-392.4],[-10.6,-392.4],[-10.6,-388.7],[-8.65,-388.7]]],
1368:["LOCKER","Locker",[[-17.9,43.65],[-19.8,43.65],[-19.8,46.95],[-17.9,46.95]]],
1370:["TRUNK","Escape trunk from the shaft tunnel",[[1.25,-509.1],[-1.95,-509.1],[-1.95,-504.75],[1.25,-504.75]]],
1375:["TRUNK","Escape trunk from the shaft tunnel",[[-7.2,-450.1],[-8.9,-450.1],[-8.9,-447.95],[-7.2,-447.95]]],
1376:["LOCKER","Locker",[[12.3,77.85],[10.4,77.85],[10.4,80.4],[12.3,80.4]]],
1384:["E-LAV","Engineers’ lavatory",[[37.25,-272.9],[37.25,-266.75],[30.7,-266.75],[30.7,-262.55],[45.8,-262.55],[45.8,-272.9]]],
1385:["S4","",[[-23.2,-427.25],[-23.2,-436.1],[-37.1,-436.1],[-36.75,-438.4],[-14.25,-438.4],[-14.25,-430.35],[-15.55,-430.35],[-15.55,-427.25]]],
1390:["S-LAV","Ladies’ lavatory",[[10.05,-395.3],[1.4,-395.3],[1.4,-384.2],[10.05,-384.2]]],
1392:["T6","",[[-10.4,62.75],[-10.4,71.3],[-17.35,71.3],[-18.95,67.55],[-18.95,67.25],[-20.55,67.25],[-20.55,62.75]]],
1508:["LINEN","Linen",[[-15.4,125.2],[-19.15,125.2],[-19.15,132.9],[-15.4,132.9]]],
1520:["LOCKER","Locker",[[-10.45,77.95],[-12.25,77.95],[-12.25,80.5],[-10.45,80.5]]],
1521:["LOCKER","Locker",[[-10.45,93.25],[-12.25,93.25],[-12.25,95.55],[-10.45,95.55]]],
1522:["LOCKER","Locker",[[12.3,62.8],[10.4,62.8],[10.4,64.85],[12.3,64.85]]],
1523:["LOCKER","Locker",[[12.3,93.3],[10.4,93.3],[10.4,95.6],[12.3,95.6]]],
1524:["TRUNK","Escape trunk from the firemen’s passage",[[-6.75,108.45],[-8.95,108.45],[-8.95,109.95],[-6.75,109.95]]],
1525:["ASHEJECTOR","",[[44.2,68.25],[36.85,68.25],[36.85,71.2],[44.2,71.2]]],
1526:["LINENCORR","Passage and stair to the linen rooms",[[-22.9,35.6],[-20.15,35.6],[-20.15,47.3],[-17.9,47.3],[-17.9,52.8],[-22.9,52.8]]],
1527:["LOCKER","Locker",[[-17.9,35.6],[-19.8,35.6],[-19.8,39.5],[-17.9,39.5]]],
1530:["LINEN","Clothes pressing room",[[-22.8,-16.4],[-32.95,-16.4],[-32.95,-3.5],[-22.8,-3.5]]],
1531:["ASSTSTEWARD","Two assistant second stewards",[[-12.2,-16.4],[-22.45,-16.4],[-22.45,-3.5],[-12.2,-3.5]]],
1532:["ATTENDANT","Second steward",[[-42.2,-3.9],[-36.5,-3.9],[-36.5,7.8],[-45.3,7.8],[-45.3,-0.55],[-42.2,-0.55]]],
1533:["STEWARD","Baggage master and squash racquets professional",[[-25.1,-0.4],[-36.15,-0.4],[-36.15,7.8],[-25.1,7.8]]],
1534:["STEWARD","Turkish bath stewardesses",[[-14.2,-0.4],[-24.75,-0.4],[-24.75,7.8],[-14.2,7.8]]],
1535:["TB-CORR","Lobby of the cooling room",[[17.4,3.45],[13.1,3.45],[13.1,7.8],[17.4,7.8]]],
1536:["TB-CORR","Lobby between the baths",[[29.3,2.3],[33.2,2.3],[33.2,7.8],[29.3,7.8]]],
1537:["TRUNK","Ash hoist trunk",[[32.7,-9.5],[37.4,-9.5],[37.4,-6.9],[32.7,-6.9]]],
1538:["TB-CORR","Lobby of the steam room",[[42.0,-45.95],[38.8,-45.95],[38.8,-43.1],[42.0,-43.1]]],
1539:["TB-CORR","Air lock",[[32.95,-42.75],[29.95,-42.75],[29.95,-40.2],[32.95,-40.2]]],
1540:["CREWCORR","Lobby of the stewards’ stair",[[-20.8,-45.65],[-23.75,-45.65],[-23.75,-36.9],[-20.8,-36.9]]],
1541:["LOCKER","Locker in the casing",[[-12.35,-29.9],[-20.0,-29.9],[-20.0,-19.0],[-12.35,-19.0]]],
1542:["LOCKER","Locker in the casing",[[20.2,-29.9],[12.95,-29.9],[12.95,-19.0],[20.2,-19.0]]],
1543:["LOCKER","Locker in the casing",[[-11.4,-87.95],[-19.7,-87.95],[-19.7,-79.9],[-11.4,-79.9]]],
1544:["LOCKER","Locker in the casing",[[20.5,-87.95],[12.3,-87.95],[12.3,-79.9],[20.5,-79.9]]],
1545:["LOCKER","Locker in the casing",[[-11.3,-143.6],[-19.7,-143.6],[-19.7,-135.75],[-11.3,-135.75]]],
1546:["LOCKER","Locker in the casing",[[20.5,-143.6],[12.8,-143.6],[12.8,-135.75],[20.5,-135.75]]],
1547:["POTATOWASH","Potato washing place",[[37.45,-205.3],[46.25,-205.3],[46.25,-200.75],[45.1,-200.75],[45.1,-199.45],[37.45,-199.45]]],
1550:["PURSERCLERKS","Three assistant electrical engineers",[[-45.6,-249.4],[-45.6,-247.55],[-35.8,-247.55],[-35.8,-238.55],[-29.25,-238.55],[-29.25,-249.4]]],
1551:["OFFICER","Third engineer",[[45.95,-250.3],[37.35,-250.3],[37.35,-243.8],[45.95,-243.8]]],
1552:["LOCKER","Locker",[[-43.2,-301.35],[-45.35,-301.35],[-45.35,-298.65],[-43.2,-298.65]]],
1553:["LOCKER","Locker",[[-8.65,-388.35],[-10.6,-388.35],[-10.6,-384.15],[-8.65,-384.15]]],
1554:["TRUNK","Escape trunk from the electric engine room",[[-8.65,-395.15],[-10.6,-395.15],[-10.6,-392.75],[-8.65,-392.75]]],
1560:["T4","",[[9.2,-457.0],[0.0,-457.0],[0.0,-450.8],[9.2,-450.8]]],
1561:["LOCKER","Locker",[[-19.75,-405.1],[-23.2,-405.1],[-23.2,-403.5],[-19.75,-403.5]]],
1562:["LOCKER","Locker",[[-16.15,-405.1],[-19.4,-405.1],[-19.4,-403.5],[-16.15,-403.5]]],
1563:["T4","",[[0.05,-515.6],[0.05,-521.95],[9.75,-521.95],[12.65,-516.61],[12.65,-515.6]]],
1564:["STAIRWELL","Ladder to the stern stores",[[2.52,-526.6],[-0.95,-526.6],[-0.95,-522.75],[2.52,-522.75]]],
1565:["ASHEJECTOR","",[[41.2,-6.55],[36.2,-6.55],[36.2,-4.05],[41.2,-4.05]]],
1566:["LOCKER","Locker",[[-39.95,-386.6],[-42.0,-386.6],[-42.0,-384.25],[-39.95,-384.25]]],
1567:["LOCKER","Locker",[[41.4,-386.6],[39.05,-386.6],[39.05,-384.25],[41.4,-384.25]]],
1568:["LOCKER","Locker",[[-28.6,-328.2],[-32.35,-328.2],[-32.35,-323.05],[-28.6,-323.05]]],
1569:["TRUNK","",[[-28.6,-331.6],[-32.35,-331.6],[-32.35,-328.6],[-28.6,-328.6]]]}
F_GONE='287 329 307 335 314 333 313 115 192 208 20 23 392 376 107 119 29 359 368 311 317 6 8 24 374 346 360 369 362 355 358 347 339 344 342 340 323 330 103 320 123 27 345 56 134 316 309 324 193 133 89 97 30 41 326 99 174 278 47 25 110 111 32 91 343 318 378 389 22 21 19 109 187 274 348 96 64 131 184 294 67 213 81 88 220 216 77 384 284 105 267 87 169 112 76 79 177 26 15 325 328 296 366 390 5 7 0 95 385 182 83 118 301 319 290 225 357 349 372 351 332 350 353 73 39 14 18 3 78 245 183 194 74 304 282 80 102 106 121 255 152 84 108 354 28 36 12 227 218 375 370 312 211 205 189 69 130 150 129 156 165 286 315'
F_FALSE='1 49,2 35,2 37,2 50,10 379,11 51,11 86,13 37,13 122,33 85,33 86,33 92,34 306,37 82,52 66,54 379,65 66,100 382,139 356,149 352,178 203,188 229,206 386,226 386,231 300,250 281,291 300,293 382,310 387'   # traced doors where only lettering, the dashed waterline or the centre line crosses a wall
F_KEPT='''2 35 26.1 -152.7 2.45 p,33 92 10 221.4 2.45 p,100 382 8.2 -404.8 2.45 p,58 1005 30.2 -325.7 2.45 p,59 1000 27.8 -343.5 2.45 p,60 1005 30.4 -301.4 2.45 p,61 1000 28.7 -347.3 2.45 p,63 1000 28.9 -362.4 2.45 p,70 1006 -32.2 108 2.45 p,71 1018 17 -441.6 2.45 p,1020 1074 -27.1 185.8 2.45 p,1020 1078 24.2 184.8 2.45 p,10 1080 -32.9 139.9 2.45 p,1006 1084 34 107.9 2.45 p,93 1018 26.8 -426.4 2.45 p,94 1018 25.6 -429.8 2.45 p,101 1003 -17.2 -475.4 2.45 p,10 1106 -28.9 160.1 2.45 p,1018 1108 31.7 -404.8 2.45 p,113 1012 27.9 160.2 2.45 p,114 1005 -35.8 -323.1 2.45 p,116 1003 13.5 -478.9 2.45 p,120 1012 22.1 140.2 2.45 p,1012 1121 28.3 142.6 2.45 p,125 1012 22.1 148.4 2.45 p,126 1018 24.2 -404.9 2.45 p,127 1020 -18.5 203.3 2.45 p,128 1000 36.8 -343.4 2.45 p,1000 1129 -36.7 -383.8 2.45 p,1000 1130 -36.6 -353.6 2.45 p,135 1014 -34.8 -405.1 2.45 p,136 1006 -33 77.6 2.45 p,137 1020 -15.5 177.6 2.45 p,
138 1003 13.3 -491.3 2.45 p,139 1003 8.4 -506 2.45 p,140 1003 -23.4 -461.5 2.45 p,141 1000 36.9 -347.1 2.45 p,142 1005 38.8 -301.4 2.45 p,143 1003 21.4 -461.2 2.45 p,144 1005 -39.1 -319.8 2.45 p,145 1000 -20.5 -383.7 2.45 p,146 1000 -25.2 -339.9 2.45 p,147 1005 -39.3 -301.7 2.45 p,148 1006 -32.6 92.8 2.45 p,149 1005 -39.8 -298.1 2.45 p,1000 1150 -36.5 -365.9 2.45 p,151 1006 -33.1 81 2.45 p,1000 1152 36.1 -383.5 2.45 p,153 1018 18.1 -426.6 2.45 p,154 1003 -17.9 -479.1 2.45 p,155 1000 37.2 -362.4 2.45 p,1000 1156 35.1 -386.8 2.45 p,157 1000 -19.1 -353.6 2.45 p,158 1005 38.9 -297.9 2.45 p,159 1005 39 -325.6 2.45 p,160 1005 -30.4 -319.7 2.45 p,162 1005 30.6 -298 2.45 p,163 1005 -30.8 -301.8 2.45 p,164 1006 33.8 80.6 2.45 p,1000 1165 -35.9 -387.1 2.45 p,166 1005 -31 -298 2.45 p,168 1000 29.1 -383.6 2.45 p,170 1006 33.6 77.4 2.45 p,171 1000 21.3 -343.6 2.45 p,172 1000 -20.8 -349.9 2.45 p,
173 1000 -19.9 -387.1 2.45 p,179 1006 33.6 93.2 2.45 p,180 1018 25.9 -441.6 2.45 p,181 1000 -36.7 -333.8 2.45 p,1020 1183 -20.3 206.6 2.45 p,185 1020 -23.1 189.8 2.45 p,186 1020 13.2 174.5 2.45 p,188 1014 -26.8 -405.1 2.45 p,1012 1189 33.1 139.6 2.45 p,190 1003 -14 -494.1 2.45 p,191 1000 -39.4 -349.9 2.45 p,1020 1194 18.7 206.3 2.45 p,195 1020 18.9 183.2 2.45 p,196 1006 32.5 111.3 2.45 p,197 1003 6.8 -508.8 2.45 p,198 1000 -29.1 -383.8 2.45 p,1199 1003 11.2 -494 2.45 p,201 1000 22.1 -358.8 2.45 p,202 1014 -34.2 -423.5 2.45 p,204 1014 -35 -408.3 2.45 p,1012 1205 27.9 162.7 2.45 p,207 1000 -28.6 -353.6 2.45 p,209 1006 -21.2 69.1 2.45 p,210 1018 17.4 -429.9 2.45 p,212 1000 19.4 -386.8 2.45 p,214 1012 16.9 156.9 2.45 p,215 1012 28.1 139.6 2.45 p,217 1000 -29.2 -365.9 2.45 p,222 1000 12.8 -386.8 2.45 p,223 1012 20.6 162.7 2.45 p,228 1020 -18.5 186 2.45 p,230 1012 23.1 129.8 2.45 p,
231 1005 -23.9 -285.5 2.45 p,233 1006 25.1 107.9 2.45 p,234 1006 -36.9 111.2 2.45 p,235 1006 -26.9 115.2 2.45 p,237 1006 25.6 77.4 2.45 p,238 1006 13.7 65.2 2.45 p,239 1020 5.9 206.4 2.45 p,241 1020 6.1 189.9 2.45 p,243 1006 26.8 111.3 2.45 p,244 1020 -8.2 206.6 2.45 p,246 1006 13.7 80.8 2.45 p,247 1006 14.4 107.9 2.45 p,248 1006 13.8 93 2.45 p,249 1006 13.7 77.5 2.45 p,10 1255 -22 160.2 2.45 p,256 1020 6.5 203.4 2.45 p,257 1003 -21.9 -458.6 2.45 p,258 1003 -16.1 -458.6 2.45 p,260 1006 14.3 95.9 2.45 p,262 1006 -25.1 95.9 2.45 p,270 1006 -14.3 92.9 2.45 p,271 1003 -10.2 -479.1 2.45 p,272 1006 -25.2 92.9 2.45 p,273 1003 19.9 -458 2.45 p,276 1006 -24.6 77.5 2.45 p,277 1006 -24.8 107.9 2.45 p,281 1005 32.5 -275.8 2.45 p,1012 1282 13.5 163.3 2.45 p,283 1003 -6.8 -474.7 2.45 p,289 1003 -16.3 -461.5 2.45 p,295 1020 13.3 206.4 2.45 p,298 1003 16.2 -461.4 2.45 p,299 1020 -18 189.9 2.45 p,
302 1020 -14.7 206.6 2.45 p,10 1304 -22 163.2 2.45 p,305 1003 -9.2 -491.6 2.45 p,310 1005 -34.8 -276.4 2.45 p,364 1018 34.6 -428.1 2.45 p,367 1000 -41.7 -351.8 2.45 p,371 1005 -42.6 -321.5 2.45 p,383 1000 -4.8 -369 2.45 p,386 1014 -6.8 -440 2.45 p,386 1018 5.8 -440.3 2.45 p,387 1005 -34.7 -283.5 2.45 p,388 1005 35.8 -284.4 2.45 p,391 1000 19.3 -383.6 2.45 p,51 1036 2.4 279.4 2.45 g,72 1014 -11 -420.7 2.45 g,117 1014 -29 -423.7 2.45 g,219 1018 15.1 -410 2.45 g,253 1018 11.9 -402.2 2.45 g,264 1005 32.4 -284.4 2.45 g,1020 1245 25.5 189.6 2.45 g,280 1027 -5.3 0.1 2.45 g,1287 1000 -28.9 -347.6 2.45 g,303 1014 -16.4 -421.8 2.45 g,321 1014 -25.1 -408.3 2.45 g,331 1005 41.5 -327.9 2.45 g,361 1018 15.6 -404.9 2.45 g,363 1000 40.9 -360.5 2.45 g,365 1000 41.7 -345.3 2.45 g,1000 1354 -41.1 -364.1 2.45 g,373 1020 24.6 204 2.45 g,377 1005 43.5 -299.5 2.45 g,1012 5004 10.4 161.7 2.45 p'''   # doors read right, on rooms drawn anew: rooms, place, width, p: on the plate, g: guess
F_DOORS='''1329 1020 -2.5 189.6 2.45 p,1335 1020 -2.5 203.5 2.45 p,1333 1020 -2.6 206.3 2.45 p,240 1020 -8 189.8 2.45 p,261 1020 -7.9 203.5 2.45 p,1102 10 -27.8 126.8 2 p,1211 10 -30.3 162.7 2.45 p,1312 10 -17.2 162.7 2.45 p,85 33 -11.2 220.8 2.45 p,86 33 11.3 226.1 2.45 p,1208 10 -15.2 121.7 2.45 g,1508 10 -15.2 129.2 2.45 g,1115 1017 27.1 121.2 2.2 p,1192 1017 29.6 120 2.2 p,263 1006 -14.3 77.8 2.45 p,259 1006 -14.3 95.6 2.45 p,269 1006 -25 80.9 2.45 p,265 1006 -14.6 80.9 2.45 p,266 1006 -14.4 107.9 2.45 p,242 1006 26 93.1 2.45 p,232 1006 26.3 80.6 2.45 p,236 1006 26.2 65.1 2.45 g,254 1006 26.2 95.8 2.45 p,1392 1006 -18.2 69.5 2.3 p,1107 1006 30.4 63.8 2.1 p,1520 1006 -12.4 79.2 1.9 g,1521 1006 -12.4 94.4 1.9 g,1522 1006 12.5 63.9 1.8 g,1376 1006 12.5 79.2 1.9 g,1523 1006 12.5 94.4 1.9 g,43 1006 4.5 108.1 2.45 g,341 1006 19.3 114.4 2.3 p,1119 203 -17.5 10.4 2.45 p,1119 178 -14.3 14.6 2.45 p,
1119 1047 -2.3 12.6 2.45 p,48 1047 .4 14.7 2.45 p,175 1047 15.6 14.7 2.45 p,1024 1047 31.9 14.7 2.45 p,1526 52 -21.6 35.4 2.3 p,1526 1029 -23.1 50.7 2.45 p,1527 1526 -20 37.5 2.2 g,1359 1526 -20 41.6 2.2 g,1368 1526 -20 45.3 2.2 g,1103 1027 -34.8 -7 2.3 p,1530 1027 -26.5 -3.3 2.45 p,1531 1027 -16.1 -3.3 2.45 p,1532 1027 -36.3 -2 2.3 p,1533 1027 -31.8 -.6 2.45 p,1534 1027 -21 -.6 2.45 p,44 1027 10.4 -6.3 2.45 p,1535 1027 12.7 5.7 2.45 p,1535 1030 15.4 3.3 2.45 p,1030 1536 29.1 3.9 2.45 p,1536 1056 30.8 2.1 2.45 p,1056 1041 30.8 -28.1 2.6 p,1056 1133 32.5 -13 2.6 p,1056 1134 32.5 -23.4 2.6 p,1056 1089 32.9 .7 2.2 p,1041 1174 35.7 -42.9 2.8 p,1041 1538 40.4 -42.9 2.3 p,1538 1278 40.4 -46.1 2.3 p,1099 1539 29.8 -41.4 2.2 p,1539 1041 33.1 -41.4 2.2 p,1540 53 -24 -44.7 1.9 p,1540 1025 -22.3 -36.7 2.3 p,1541 1025 -20.4 -20.6 2.45 p,1542 1030 16.6 -18 2.45 p,1543 1 -13.3 -88.4 2.45 p,
1544 1 14.3 -88.4 2.45 p,1545 2 -13 -135.4 2.45 p,1546 2 14.9 -135.4 2.45 p,49 1 -.8 -100.2 2.45 p,50 2 -.4 -123.6 2.45 p,37 2 -22.7 -157.8 2.45 p,53 1 -27.5 -54.9 3 g,1028 13 -27 -184.6 2.45 g,1028 45 -10 -202.1 2.45 p,82 13 -29.4 -172.4 2.45 p,1109 13 21 -192.6 2.2 p,1274 13 24.4 -193.4 2.45 p,122 13 33.2 -193.4 2.45 p,1096 13 37.3 -192.1 2.1 g,1096 1547 41 -199.3 2.45 g,1348 122 28.5 -202.2 2 g,1069 13 -29.5 -181 2.45 p,1064 1026 -28.5 -262.2 2.45 p,1131 1026 -37.5 -258.5 2.45 p,1184 1026 -37.6 -256.4 2.45 p,1294 1026 -32.2 -256.4 2.45 g,1067 1026 -41.5 -238.4 2.45 p,1550 1026 -33 -238.4 2.45 p,1213 1026 -41.2 -235.5 2.45 p,1081 1026 -33 -235.5 2.45 p,1088 1026 -32.8 -217.4 2.45 p,1220 1026 -39.5 -217.4 2.45 p,1216 1026 -38.3 -214.1 2.45 p,1077 1026 -31 -214.1 2.45 p,1384 1015 30.5 -265 2.45 p,1284 1384 33.5 -266.9 2.45 g,1105 1015 33.7 -253 2.45 p,1267 1015 41.2 -253 2.45 p,
1087 1015 34 -250.5 2.45 p,1551 1015 41.8 -250.5 2.45 p,1169 1015 33.3 -229 2.45 p,1112 1015 41.2 -229 2.45 p,1076 1015 34.5 -226.6 2.45 p,1079 1015 37.1 -215.1 1.6 p,1177 1015 31.8 -214 2.45 p,352 1005 -42.2 -287.7 2.2 p,1552 1005 -43 -300 2.2 g,291 1005 -31.6 -282.8 2.45 g,300 1005 -31.6 -276.5 2.45 g,250 1005 24 -286.5 2.45 g,1218 1005 -25.7 -329.7 2.45 g,1568 1005 -30.5 -322.9 2.45 g,293 1000 -1.8 -393 2.45 p,288 1000 -1.8 -386.6 2.45 g,1390 1000 1.2 -393.7 2.45 p,167 1000 -19.7 -365.7 2.45 p,395 1000 14.9 -372.1 2.2 p,394 1000 19.7 -362.4 2.45 p,221 1000 19.3 -347 2.45 p,393 1000 12.3 -343.9 2.45 p,1325 1000 0 -366.3 2.45 g,252 1000 -10.6 -363.1 2.45 g,251 1000 9.9 -363.2 2.45 g,1366 1000 -10.8 -390.5 2.2 g,1553 1000 -10.8 -386.2 2.2 g,1296 1000 8.4 -368.9 2.2 p,292 1000 4.5 -381.3 2.45 g,1566 1000 -39.8 -385.4 2 g,1567 1000 38.9 -385.4 2 g,161 1003 -25.6 -459 2.45 p,
124 1003 -8.8 -506.4 2.45 p,176 1003 26.8 -458.4 2.45 p,1286 1003 15.5 -458.4 2.45 p,1095 1014 -27.6 -427.1 2.45 p,1385 1014 -18.5 -427 2.45 p,1182 1014 -27 -441.7 2.45 p,132 1003 -14.3 -491.7 2.45 p,200 1003 -7.2 -508.9 2.45 p,1290 1003 5.6 -474.9 2.2 p,1301 1003 -1.3 -474.9 2.45 p,1315 1003 -8.8 -494 2.2 p,1560 1003 9.5 -454.2 2.45 p,1225 1003 -9.1 -455.4 2.45 p,1073 1003 -3.6 -515.4 2.45 p,1563 1003 3.4 -515.4 2.45 p,104 1003 17.2 -475.7 2.45 g,229 1014 -16 -399.8 2.45 g,1561 1014 -21.5 -405.3 2.2 g,1562 1014 -17.8 -405.3 2.2 g,226 1014 -10.5 -441.6 2.45 g,206 1018 10.3 -441.5 2.45 g,1227 1018 25.3 -407.8 2.45 p,1118 1018 31.8 -407.8 2.45 p,1083 1014 -17.6 -441.7 2.45 p,356 1003 7 -497.2 2.2 g,1039 1564 2.7 -525.2 2 g'''
F_WTD=((10,1020,-13,169.4,3),(10,1006,-12.85,118,3),(1006,1024,26.5,62.4,3),(1027,1047,9,8.1,3),(1536,1047,31.2,8.1,3),(37,13,-25.4,-169.5,3),(35,13,23,-169.5,3),(1000,1005,-13.1,-331.9,3),(1014,1000,-13.4,-395.6,3))
F_LEAF=((13,-21.2,-169.93,180),(13,18.8,-169.93,180),(1047,13.2,8.45,0),(1047,35.4,8.45,0),(1005,-17.4,-331.5,0),(1006,-16.9,117.77,180),(1006,22.4,62.66,0))
F_NOTES=['Doors: every traced door was laid over the 1911 plate (P). About 100 stood where only lettering, the dashed waterline or the centre line crosses a wall and are gone; some 70 doors that the tracing had missed are added. Doors with src guess have no mark on the plate.',
 'Turkish baths and the rooms opposite, between bulkheads F (y 8.1) and G (y -54.9), are Titanic’s and not those of the 1911 plate: cooling room next to the boiler casing with its lobby, corridor along it with two shampooing rooms, electric bath, temperate room, hot room and steam room with a lobby each. Places from a modern plan of the completed ship (S, measured, not copied); the attendants and the clothes pressing room also on the White Star plan of December 1911 (P).',
 'Second steward on the ship’s side, two assistant second stewards inside, two watertight doors at the baths, one nearly amidships and one further to starboard: evidence of the assistant second steward J. T. Wheat, British inquiry, questions 10882 to 10886 and 10922 to 10934 (P), https://www.titanicinquiry.org/BOTInq/BOTInq09Wheat01.php',
 'Baggage master with the squash racquets professional, and the two Turkish bath stewardesses: rooms from the modern plan (S). The linen locker, the pantry and the two electric baths that the 1911 plate has there are gone.',
 'Clothes pressing room: finished as a linen room; ironing tables would be right (G).',
 'Swimming bath: the two showers (y 14.8 to 18.6 and 18.8 to 23.4) and the thirteen dressing boxes up to y 62.3 are part of the bath room 1024 (plate, P). They stand along the casing, x 18.6 to 23.4, each with its own door to the bath.',
 'Watertight doors, number per bulkhead from the British inquiry (P): C 1, D 1, E 1, F 2, G 1, H 2, J 2, M 1, N 1, none in A, B, K, L, O and P. The plate marks none on this deck. They stand where a passage meets the bulkhead (G); E opens from the third class passage to the swimming bath, G from the cooks’ quarters to the dining saloon, J from the two pantries to the working passage. H, two doors between the two halves of the dining saloon, is left to that room.',
 'Engineers’ quarters: 24 rooms with the names lettered on the plate (P). The tracing had cut or joined eight of them. One pair of berths next to bulkhead K has a legend that cannot be read: Two engineers. The ends of the inner cabins that run behind the outer ones to the ship’s side are the arms for their sidelights (P).',
 'Rooms for three writers and for three assistant electrical engineers use the plain crew cabin for three.',
 'Ash places of boiler rooms 6, 4, 3 and 2: no door on the plate (P). Each is reached by its own stair from E Deck.',
 'Passage of the two mail clerks’ cabins and its stair from the post office (plate, P): no door to the passenger passage. The gallery of the squash racquet court beside it is closed off as well.',
 'Lockers lettered L in the passages and L R in the corners of the boiler casings (plate, P). The ones in the casings are lockers on a modern plan (S); their doors are marked on the plate for the stewards’ dormitory and for the cooling room of No. 4, and those of No. 3 and No. 2 open on the dining saloon.',
 'Linen drying room: passage with three lockers and the stair from E Deck, one door to the drying room and one to the soiled linen (plate, P).',
 'Middle cabins, third class: two berths each at y 190, 197 and 206, four berths at y -475, one more cabin for four abreast of the after hatch, two cabins for four in the last room aft. The tracing had cut them along the centre line. The partition between the two in the last room is not drawn (G); the plate gives two numbers and two doors (P).',
 'Two boxes on the centre line aft, y -515 and -504, are lettered 2 but are under 6 by 3.5 ft: shut as lockers (G). The crossed box between them is the escape trunk from the shaft tunnel (P).',
 'Cabin 1199 is lettered 3 and cabin 116 is lettered 5 (P): fitted with two and three pairs of berths.',
 'Lockers at the ends of the cross passages at the ship’s side: drawn as boxes, some lettered L (P); their doors are guesses.',
 'Double-walled box between the bakery and the butcher’s shop: not named; taken for a cold box of the butcher (G).',
 'Stern store: the box at its fore end takes the ladder from E Deck (G, see E Deck).']
def F_():
    D=Deck('F'); D.remove(*map(int,F_GONE.split())); D.drop+=[list(map(int,q.split())) for q in F_FALSE.split(',')]
    for i,(k,n,P,*H) in F_POLY.items(): D.room(i,k,P,n or None,holes=H,ins=False)
    redo(D,1017,'CREWCORR','Passage of the mail clerks'); redo(D,1199,'T4'); D.rect(1287,'STAIRWELL',-36.1,-29.1,-349.9,-335.2,'Stairs of the stores',ins=False); D.names.update({54:'Gallery of the squash racquet court',53:'Cooks, 15 berths',65:'Linen',66:'Linen',52:'Soiled linen',30:'Cooling room'}); D.names.pop(30)
    for q in (F_KEPT+','+F_DOORS).replace('\n','').split(','): a,b,x,y,w,s=q.split(); D.door(int(a),int(b),float(x),float(y),float(w),'guess' if s=='g' else 'plan')
    for a,b,x,y,w in F_WTD: D.door(a,b,x,y,w); D.wide.add((a,b))
    D.x['pieces']=[dict(room=i,piece='wtd_h',x=x,y=y,deg=t) for i,x,y,t in F_LEAF]
    D.x['great']={'baths':'Swimming bath 1024 with two showers and thirteen dressing boxes along the casing; cooling room 1030 as Titanic had it, with doors to the lobby 1535 at (15.4, 3.3), to the lobby 1536 at (29.1, 3.9) and to the locker in the casing at (16.6, -18), three curtained dressing rooms along y -28 to -21.9 and the drinking fountain on the forward wall (S).',
     'dining3':'Two stairs from Scotland Road come down between the saloons: fl_3d_ef_p opens aft into the after saloon, fl_3d_ef_s forward into the forward one. Two watertight doors between the saloons (British inquiry, P; places unknown). Lockers 1543 to 1546 in the corners of the casings and the two pantries open on the saloon.',
     'squash':'The gallery 54 looks on to the court and is reached only by the squash stairs. The mail clerks’ passage 1017 and the post office stair do not belong to it.'}
    D.notes=F_NOTES; return D
DECKS['F']=F_
# ------------------------------------------------------------------ checks: overlaps, holes in the plan, doors, ways through the ship
SHUT={'CASING','VENT','FAN','TRUNK','LIGHTAIR','LIFT','AIRSHAFT','STAIRWELL','HATCH','CRANESTEP','LIFTGEAR','S-LIFT','TANK','ASHEJECTOR','BUNKER','SHAFT','BANDSTAND'}
def merged(d):
    J=json.load(open(PL+d+'.json')); f=PL+f'edits/{d}.json'; E=json.load(open(f)) if os.path.exists(f) else {}; rm=set(E.get('remove',[])); dr={tuple(sorted(q)) for q in E.get('drop_doors',[])}
    R={r['id']:r for r in J['rooms'] if r['id'] not in rm}; R.update({r['id']:r for r in E.get('add',[])}); return R,[q for q in J['doors'] if tuple(sorted((q['a'],q['b']))) not in dr]+E.get('doors',[]),E
def check(d,Z=12):
    import numpy as np,cv2
    R,Q,E=merged(d); X0,Y0=-50,min(p[1] for r in R.values() for p in r['p'])-2; Y1=max(p[1] for r in R.values() for p in r['p'])+2; W,Hh=int((Y1-Y0)*Z),100*Z; n=np.zeros((Hh,W),'u1'); lab=np.full((Hh,W),-1,'i4'); bad={}
    px=lambda P:np.array([[(y-Y0)*Z*16,(x-X0)*Z*16] for x,y in P]).round().astype('i4'); new=set(r['id'] for r in E.get('add',[])); K=np.ones((3,3),'u1')
    for i,r in R.items():
        m=np.zeros((Hh,W),'u1'); a=np.array(r['p']); cv2.fillPoly(m,[px(r['p'])],1,cv2.LINE_8,4)
        for h in r['holes']: cv2.fillPoly(m,[px(h)],0,cv2.LINE_8,4)
        s=slice(max(0,int((a[:,1].min()-Y0)*Z)-4),int((a[:,1].max()-Y0)*Z)+4); m=cv2.erode(m[:,s],K); o=(m>0)&(lab[:,s]>=0)
        if o.sum()>Z*Z*.15:
            for j in np.unique(lab[:,s][o]): bad[(i,int(j))]=round(float(((lab[:,s]==j)&(m>0)).sum())/Z/Z,2)
        lab[:,s][m>0]=i
    bad={k:v for k,v in bad.items() if k[0] in new or k[1] in new}; print(d,'rooms',len(R),'doors',len(Q),'overlaps',[(k,R[k[0]]['k'],R[k[1]]['k'],v) for k,v in bad.items()] or 'none')
    # unclaimed floor inside the ship wider than 1.3 ft
    free=(lab<0).astype('u1'); solid=np.zeros_like(free); hullm=cv2.morphologyEx((lab>=0).astype('u1'),cv2.MORPH_CLOSE,np.ones((int(6*Z),int(6*Z)),'u1')); op=cv2.morphologyEx(free&hullm,cv2.MORPH_OPEN,np.ones((int(1.3*Z),int(1.3*Z)),'u1')); c,l,st,ce=cv2.connectedComponentsWithStats(op)
    print('   empty floor:',[(round(float(ce[k][1])/Z+X0,1),round(float(ce[k][0])/Z+Y0,1),round(st[k][4]/Z/Z,1)) for k in sorted(range(1,c),key=lambda k:-st[k][4]) if st[k][4]>3*Z*Z][:24])
    def dist(P,x,y):
        b=9e9
        for i in range(len(P)): (a,c),(e,f)=P[i-1],P[i]; l=max((e-a)**2+(f-c)**2,1e-9); t=min(max(((x-a)*(e-a)+(y-c)*(f-c))/l,0),1); b=min(b,math.hypot(a+t*(e-a)-x,c+t*(f-c)-y))
        return b
    G={}
    for q in Q:
        if q['a'] not in R or q['b'] not in R:
            if q['a'] in new or q['b'] in new: print('   !! door to a missing room',q)
            continue
        G.setdefault(q['a'],set()).add(q['b']); G.setdefault(q['b'],set()).add(q['a'])
        if q['a'] in new or q['b'] in new:
            for i in(q['a'],q['b']):
                v=min(dist(L,q['x'],q['y']) for L in [R[i]['p']]+R[i]['holes'])
                if v>2.2: print('   !! door',q['a'],q['b'],'is',round(v,1),'ft from room',i)
    seen=set(); st_=[max((r['a'],i) for i,r in R.items() if r['k'].endswith(('CORR','PROM','PROMB','DECK','OPENDECK')) or 'CORR' in r['k'])[1]] if any('CORR' in r['k'] for r in R.values()) else [max((r['a'],i) for i,r in R.items())[1]]
    while st_:
        i=st_.pop()
        if i in seen: continue
        seen.add(i); st_+=G.get(i,())
    l=[(i,R[i]['k'],R[i].get('n','')) for i in R if i not in seen and R[i]['k'] not in SHUT]; print('   no way in:',len(l),l[:40]); return R,Q
if __name__=='__main__':
    a=[v for v in sys.argv[1:] if v!='check'] or list(DECKS)
    for d in a: check(d) if 'check' in sys.argv else DECKS[d]().write()
