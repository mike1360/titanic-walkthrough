"""Doors take the light of the wall beside them, on each side. All doors of one kind share one shape, lit where the first of them hangs: hung in a dim passage, it left every cabin door of its kind grey.
sides(glb,light,J): {piece: [[front rgb, back rgb] for each placing]}, as roots of the light. Front is the side the leaf shows towards -y when it lies along +x. The page evens out the shape's own light and multiplies by this (doors.js)."""
import json, math, os, re, numpy as np, lightpic
from scipy.spatial import cKDTree
def samples(glb,light):
    """points on all fixed upright surfaces: place, the way they face, light, share of area"""
    G,acc,_,_=lightpic.read(glb); H=light.shape[0] if light is not None else 0; S=[];SN=[];SL=[];SW=[]; rng=np.random.default_rng(5)
    for nd in G['nodes']:
        if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID')): continue
        for p in G['meshes'][nd['mesh']]['primitives']:
            at=p['attributes']; pic=G['materials'][p['material']]['name'].startswith('m_') and 'TEXCOORD_1' in at and light is not None
            if not pic and 'COLOR_0' not in at: continue
            P=acc(at['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048+np.array(nd.get('translation',[0,0,0]))/.3048; I=acc(p['indices']).reshape(-1,3).astype(int); A,B,C=P[I[:,0]],P[I[:,1]],P[I[:,2]]; X=np.cross(B-A,C-A); a=np.linalg.norm(X,axis=1)/2; ok=(a>2e-3)&(np.abs(X[:,1])<.5*a); I,A,B,C,X,a=I[ok],A[ok],B[ok],C[ok],X[ok],a[ok]
            if not len(I): continue
            m=np.clip(np.ceil(a*4),1,4000).astype(int); T=np.repeat(np.arange(len(I)),m); r=rng.random((len(T),2)); f=r.sum(1)>1; r[f]=1-r[f]; w=np.c_[1-r.sum(1),r]; mix=lambda V:V[I[T,0]]*w[:,:1]+V[I[T,1]]*w[:,1:2]+V[I[T,2]]*w[:,2:]
            S.append(mix(P)); SN.append((X/(2*a[:,None]))[T]); SW.append((a/m)[T])
            if pic: uv=mix(acc(at['TEXCOORD_1'])); SL.append(light[np.clip((uv[:,1]*H).astype(int),0,H-1),np.clip((uv[:,0]*H).astype(int),0,H-1)])
            else: SL.append((mix(acc(at['COLOR_0'])[:,:3].astype('f8'))/65535.)**2*6)
    if not S: return None
    S,SN,SL,SW=map(np.concatenate,(S,SN,SL,SW)); return np.c_[S[:,0],-S[:,2],S[:,1]],np.c_[SN[:,0],-SN[:,2],SN[:,1]],SL,SW   # x to starboard, y to the bow, z up
def lit(Z): S,N,L,W=Z; lum=L.mean(1); ok=lum>1e-5; return S[ok],N[ok],L[ok],W[ok],lum[ok],cKDTree(S[ok])
def beside(Y,mid,u,n,half,lo,top,z0):
    """light of the wall beside and over a door, on the side that n points to"""
    S,N,L,W,lum,tr=Y
    for rad,cos,off,far in((half+4.2,.9,.8,2.6),(half+5.5,.9,1.6,4.),(half+6.5,.55,3.,5.)):
        q=np.array(tr.query_ball_point(mid,rad),int)
        if not len(q): continue
        d=S[q]-mid; s=np.abs(d[:,0]*u[0]+d[:,1]*u[1])-half; e=d[:,0]*n[0]+d[:,1]*n[1]; z=S[q][:,2]-z0; f=(N[q][:,0]*n[0]+N[q][:,1]*n[1]>cos)&(np.abs(e)<off)&(s<far)&(z>.9)&(z<top+1.4)&((s>-.05)|(z>lo+top+.05)); q,s=q[f],s[f]
        if len(q)<10: continue
        o=lum[q]; g=(o>=np.quantile(o,.30))&(o<=np.quantile(o,.92)); w=W[q]*g/(.5+np.maximum(s,0)); return (L[q]*w[:,None]).sum(0)/w.sum()
NEXT={}
def beyond(sec):
    """the next section of the same deck, if it has been lit: samples of its walls"""
    if sec not in NEXT:
        r=os.path.dirname(os.path.abspath(__file__))+'/raw/'+sec; NEXT[sec]=None
        if os.path.exists(r+'/room_p.glb') and os.path.exists(r+'/lm.npy'): Z=samples(r+'/room_p.glb',np.load(r+'/lm.npy')[...,:3].astype('f8')); NEXT[sec]=lit(Z) if Z is not None else None
    return NEXT[sec]
def sides(glb,light,J):
    names={q['s'] for q in (J.get('swing') or [])+(J.get('standins') or [])}|{k for k in J.get('inst',{}) if k.startswith('door') and '~' not in k}; names&=set(J.get('inst',{}))
    if not names: return {}
    Z=samples(glb,light)
    if Z is None: return {}
    Y=lit(Z); wide={q['s']:q.get('w') for q in (J.get('swing') or [])+(J.get('standins') or []) if q.get('w')}; G,acc,_,_=lightpic.read(glb); box={}
    for nd in G['nodes']:
        nm=nd['name']
        if nm.startswith('I_') and nm[2:].split('__')[0] in names:
            k=nm[2:].split('__')[0]
            for p in G['meshes'][nd['mesh']]['primitives']: X=acc(p['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048+np.array(nd.get('translation',[0,0,0]))/.3048; b=box.setdefault(k,[X.min(0),X.max(0)]); b[0]=np.minimum(b[0],X.min(0)); b[1]=np.maximum(b[1],X.max(0))
    out={}; miss=0
    for k in sorted(names):
        lo,hi=box.get(k,(np.zeros(3),np.array([wide.get(k) or 2.4,6.6,0]))); x0,x1,top=lo[0],hi[0],hi[1]; R=[]
        for p in J['inst'][k]:
            a=math.radians(p[3]); u=np.array([math.cos(a),math.sin(a)]); mid=np.array([p[0]+u[0]*(x0+x1)/2,p[1]+u[1]*(x0+x1)/2,p[2]+lo[1]+min(top,7)*.55]); half=(x1-x0)/2; two=[]
            for n in((math.sin(a),-math.cos(a)),(-math.sin(a),math.cos(a))):
                got=beside(Y,mid,u,n,half,lo[1],top,p[2])
                two.append(got)
            if two[0] is None and two[1] is None: miss+=1; R.append(None); continue
            f,b=(two[0] if two[0] is not None else two[1]),(two[1] if two[1] is not None else two[0]); R.append([[round(float(v)**.5,3) for v in f],[round(float(v)**.5,3) for v in b]])
        known=[r for r in R if r]
        if known: md=np.median(np.array(known),0).round(3).tolist(); out[k]=[r or md for r in R]
    if miss: print('doors with no wall beside them',miss)
    return openair(os.path.basename(os.path.dirname(os.path.abspath(glb))),J,outside(J,out))
OPEN={'boatdeck','prom','promb','promc'}
def outside(J,S):
    """a door to the next section: beyond it lies nothing while this one is lit, so its far side only saw the sky and came out blue. It takes the light of the wall it closes there; if that section has not been lit yet, the light of the near side, a little less. Doors to the open decks keep their daylight"""
    if J.get('sun'): return S   # the open decks themselves
    W=[p for p in J.get('portals') or [] if p['k']!='well' and p.get('to') not in OPEN and len(p.get('n') or [])>1]; wide={q['s']:q.get('w') for q in (J.get('swing') or [])+(J.get('standins') or []) if q.get('w')}; c=t=0
    for k,R in S.items():
        for r,p in zip(R,J['inst'][k]):
            a=math.radians(p[3]); u=(math.cos(a),math.sin(a)); w=wide.get(k) or 2.4; m=(p[0]+u[0]*w/2,p[1]+u[1]*w/2); f=(math.sin(a),-math.cos(a))   # f: where the front looks; a portal's n looks into our own room
            for q in W:
                n=q['n']; d=(m[0]-q['c'][0],m[1]-q['c'][1])
                if abs(d[0]*n[0]+d[1]*n[1])>.8 or abs(d[0]*n[1]-d[1]*n[0])>q['w']/2+.2 or abs(p[2]-(q['c'][2] if len(q['c'])>2 else 0))>2 or abs(f[0]*n[0]+f[1]*n[1])<.9: continue
                o=1 if f[0]*n[0]+f[1]*n[1]>0 else 0; g=None; Y=beyond(q['to']) if re.match(r'deck[A-GO]\d$',q['to']) else None
                if Y is not None: g=beside(Y,np.array([m[0],m[1],p[2]+3.6]),np.array(u),(-n[0],-n[1]),w/2,0.,6.5,p[2])
                r[o]=[round(v*.96,3) for v in r[1-o]] if g is None else [round(float(v)**.5,3) for v in g]; t+=g is not None; c+=1; break
    print('doors to the next section:',c,'| far side lit like the wall there:',t); return S
RAW={'boatdeck':'boatdeck2'}; WALLS={}
def org(id):
    """where a room's own frame lies in the ship, from the page's list of places"""
    H=os.path.dirname(os.path.abspath(__file__))+'/../web_next/src/'; id={v:k for k,v in RAW.items()}.get(id,id)
    for f in [H+f'rooms/{id}.js',H+'spaces.js']:
        m=re.search(r"id: '"+id+r"'.{0,400}?org: \[([^\]]+)\]",open(f).read(),re.S) if os.path.exists(f) else None
        if m: return np.array([float(eval(v)) for v in m[1].split(',')[:3]])
def open_to(deck,p,d):
    """does the sun reach this place on the deck? One line towards it past the fixed shapes of that deck"""
    if deck not in WALLS:
        G,acc,_,_=lightpic.read(f'{os.path.dirname(os.path.abspath(__file__))}/raw/{RAW.get(deck,deck)}/room_p.glb'); V=[]
        for nd in G['nodes']:
            if 'mesh' not in nd or nd['name'].startswith(('I_','SOLID')): continue
            for q in G['meshes'][nd['mesh']]['primitives']:
                if re.search('glass|pane',G['materials'][q['material']]['name']): continue
                P=acc(q['attributes']['POSITION']).astype('f8')*np.array(nd.get('scale',[1,1,1]))/.3048+np.array(nd.get('translation',[0,0,0]))/.3048; V.append(np.c_[P[:,0],-P[:,2],P[:,1]][acc(q['indices']).reshape(-1,3).astype(int)])
        WALLS[deck]=np.concatenate(V)
    V=WALLS[deck]; e1,e2=V[:,1]-V[:,0],V[:,2]-V[:,0]; h=np.cross(d,e2); a=(e1*h).sum(1); f=1/np.where(np.abs(a)<1e-9,1e9,a); s=p-V[:,0]; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d); t=f*(e2*q).sum(1); return not ((u>=0)&(v>=0)&(u+v<=1)&(t>.01)).any()
def openair(id,J,S):
    """a door to an open deck: its outer side takes the light of the deck's own wall beside it, daylight and, at the ship's first heading, the sun if it falls there. The deck draws the room beyond with that room's exposure, so the light is given in its measure"""
    if J.get('sun'): return S
    o=org(id); W=[p for p in J.get('portals') or [] if p.get('to') in OPEN and p['k']=='door' and len(p.get('n') or [])>1]; c=0
    if o is None or not W: return S
    for q in J.get('swing') or []:
        k,i=q['s'],q['i']; R=S.get(k)
        if not R: continue
        p=J['inst'][k][i]; a=math.radians(p[3]); u=np.array([math.cos(a),math.sin(a)]); w=q.get('w') or 2.4; m=np.array(p[:2])+u*w/2; f=(math.sin(a),-math.cos(a))
        for e in W:
            n=np.array(e['n'][:2]); d=m-np.array(e['c'][:2])
            if abs(d@n)>1.2 or abs(d[0]*n[1]-d[1]*n[0])>e['w']/2+.2 or abs(p[2]-e['c'][2])>2 or abs(np.dot(f,n))<.9: continue
            r=os.path.dirname(os.path.abspath(__file__))+f"/../web_next/public/{e['to']}/room.json"
            if not os.path.exists(r): break
            D=json.load(open(r)); Y=beyond(RAW.get(e['to'],e['to'])); od=org(e['to'])
            if Y is None or od is None: break
            sh=o-od; z0=p[2]+sh[2]; M=np.array([m[0]+sh[0],m[1]+sh[1],z0+3.6]); M[:2]-=n*(m-np.array(e['c'][:2]))@n*0; g=beside(Y,M,u,-n,w/2,0.,6.5,z0)
            if g is None: break
            g=np.array(g,float); sd=np.array(D['sun']['d'],float); sd/=np.linalg.norm(sd); cs=float(-(n[0]*sd[0]+n[1]*sd[1])); lit_=False
            if cs>.03: lit_=open_to(e['to'],M+np.array([-n[0]*.9,-n[1]*.9,.6]),sd)
            if lit_: g=g+np.array(D['sun']['c'])*cs/math.pi
            g=g*(D.get('exposure',1.)/J.get('exposure',1.)); R[i][1 if np.dot(f,n)>0 else 0]=[round(float(v)**.5,3) for v in g]; c+=1
            if os.environ.get('SAY'): print('  ',id,k,i,'to',e['to'],M.round(1).tolist(),'in the sun' if lit_ else 'shade',R[i][1 if np.dot(f,n)>0 else 0])
            break
    if c: print('doors to the open decks lit like the wall outside:',c)
    return S
if __name__=='__main__':   # python leaves.py <room.json> ... : the same for rooms that are packed already
    import json,sys,os
    for f in sys.argv[1:]:
        J=json.load(open(f))
        if not J.get('sides'): continue
        print(os.path.basename(os.path.dirname(f)),end=' '); outside(J,J['sides']); openair(os.path.basename(os.path.dirname(os.path.abspath(f))),J,J['sides']); json.dump(J,open(f+'.tmp','w'),separators=(',',':')); os.replace(f+'.tmp',f)
