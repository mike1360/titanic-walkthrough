"""Furniture and fittings shared by every deck: a piece is drawn once and placed many times.
A piece stands on the floor (z=0) with its back on the line y=0, its front towards +y, centred on x=0. When you face the wall it stands against, +x is on your LEFT.
A bed or sofa lies along the wall (long side at the back) with its head or its fixed end at -x. put(..., mirror=True) gives the other hand, so draw one hand only.
Things that hang (lamps, shelves, hooks) use their real height: draw them at that height. Ceiling lamps: origin on the ceiling, drawn downwards (negative z)."""
from kit import *
LIB={}; _made=set(); IGRP={}
def piece(name,w,d,h,body=None,light=(),src='',**info):
    """decorator for the function that draws a piece. w,d,h: size in feet. body: boxes (x0,x1,y0,y1,z0,z1) that stop a visitor, default one box of the whole size, () for none. light: [(x,y,z,energy,(r,g,b),radius)] for lamps. src: where the design comes from"""
    def deco(f): LIB[name]=dict(fn=f,w=w,d=d,h=h,body=[(-w/2,w/2,0,d,0,h)] if body is None else list(body),light=list(light),src=src,far=None,**info); return f
    return deco
def far(name):
    """decorator for a plain version of a piece for the distance (under about 60 triangles)"""
    def deco(f): LIB[name]['far']=f; return f
    return deco
def _build(n,name,mirror):
    old=GRP[0]
    for g,fn in((f'i_{n}',LIB[name]['fn']),(f'i_{n}~',LIB[name]['far'])):
        if not fn: continue
        GRP[0]=g; fn(); GRP[0]=old
        if mirror:
            for (gg,m),a in list(ACC.items()):
                if gg==g: a['v']=[np.asarray(v,float)*[-1,1,1] for v in a['v']]; a['f']=[f[::-1] for f in a['f']]; a['uv']=[u[::-1] for u in a['uv']]
    _made.add(n); INST.setdefault(n,[])
def put(name,x,y,z=0.,deg=0.,mirror=False,lit=True):
    n=name+('_m' if mirror else '')
    if n not in _made: _build(n,name,mirror)
    p=(x,y,z,deg); INST[n].append(p); IGRP.setdefault(n,[]).append(ROOM[0]); a=math.radians(deg); s=-1 if mirror else 1
    for x0,x1,y0,y1,z0,z1 in LIB[name]['body']: SOLID.append((*sorted((s*x0,s*x1)),y0,y1,z0,z1,p))
    if lit:
        for lx,ly,lz,e,col,r in LIB[name]['light']: lx*=s; lamp(x+lx*math.cos(a)-ly*math.sin(a),y+lx*math.sin(a)+ly*math.cos(a),z+lz,e,col,r)
def onwall(name,F,u,d=0.,z=0.,mirror=False,turn=0.):
    """stand a piece against wall F with its middle at u, its back d away from the wall"""
    o=np.array(F(u,0.,0.),float); n=np.array(F(u,0.,1.),float)-o; q=o+n*d; put(name,q[0],q[1],q[2]+z,math.degrees(math.atan2(-n[0],n[1]))+turn,mirror)
STYLE={}
def style(name,wall,floor,ceil,**k):
    """a way of finishing a room. wall(F,L,H,holes): draws one wall, u from 0 to L, v from 0 to H, d into the room; holes: [(a,b,c,e,kind)] with kind 'door','arch','port','window','grille': leave them open and draw their surround. floor, ceil: names of lm=True materials. ceiling(x0,x1,y0,y1,H): optional, draws the raised work of a ceiling over a rectangle. lamp, bracket, door: names of pieces"""
    STYLE[name]=dict(wall=wall,floor=floor,ceil=ceil,**k)
