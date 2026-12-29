"""Pictures of pieces or wall styles in a plain room. Use furn.sh."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); os.chdir(sys.path[0])
a=sys.argv[sys.argv.index('--')+1:]; what,mod,names,q=a[0],a[1],a[2].split(','),a[3]; sys.argv=sys.argv[:sys.argv.index('--')+1]+['view',q]
from furn import *
import importlib; importlib.import_module(mod)
mat('fv_wall',(.70,.69,.65),.5,lm=True); mat('fv_floor',(.22,.10,.07),.6,lm=True); V={}; H=8.2
if what in('piece','line'):
    names=[n for k in names for n in(LIB if k=='all' else [m for m in LIB if m.startswith(k[:-1])] if k.endswith('*') else [k])]; x=0.; at=[]
    for n in names: w=max(LIB[n]['w'],1.6); at.append(x+w/2); x+=w+1.2
    X=x+1.; rect('fv_floor',lambda u,v,d:(u,v,0.),-2,X,0,12); rect('fv_wall',WY(0),-2,X,0,H); rect('fv_wall',lambda u,v,d:(u,v,H),-2,X,0,12)
    for u in np.arange(1.,X,7.): lamp(u,5.5,H-1.1,420,(1,.88,.70),.25)
    for n,u in zip(names,at):
        p=LIB[n]; ce=p['h']<=0 and not p.get('zc') or p.get('ceiling'); put(n,u,0. if not ce else 3.,H if ce else 0.); s=max(p['w'],p['h'] if not ce else 1.5,p['d'],1.2); zc=(p.get('zc') or min(p['h']*.5,3.2)) if not ce else H-.5; yc=p['d']*.4 if not ce else 3.
        V[n]=((u-s*1.05,yc+s*1.9+1.5,zc+s*.55+(.7 if not ce else -1.9)),(u,yc,zc),44); V[n+'_b']=((u+s*.75,yc+s*1.05+1.,zc+s*.36+(.3 if not ce else -1.)),(u,yc,zc),42)
    if what=='line':   # four pieces to a picture
        V={f'line{i//4}':(((at[i]+at[min(i+3,len(at)-1)])/2-1.5,11.2,6.1),((at[i]+at[min(i+3,len(at)-1)])/2,.8,2.7),76) for i in range(0,len(at),4)}
    eyes=[(u,y,z) for u in np.arange(-1.,X-1,1.7) for y in(2.5,5,9) for z in(.5,2.5,5.2,7.)]
else:
    for i,n in enumerate(names):
        s=STYLE[n]; ox=i*30.; L,W=13.,17.; f=lambda F:F
        rect(s['floor'],lambda u,v,d:(u,v,0.),ox,ox+L,0,W,sc=(4,4)); rect(s['ceil'],lambda u,v,d:(u,v,H),ox,ox+L,0,W,sc=(4,4))
        walls=[(lambda u,v,d,ox=ox:(ox+u,W-d,v)[:0] or (ox+L-u,0+0+d,v),L,[(2.,4.45,0.,6.5,'door')]),(lambda u,v,d,ox=ox:(ox+u,W-d,v),L,[(2.6,4.4,3.6,5.7,'window'),(8.4,10.2,3.6,5.7,'window')]),(lambda u,v,d,ox=ox:(ox+d,u,v),W,[]),(lambda u,v,d,ox=ox:(ox+L-d,W-u,v),W,[(12.,14.4,0.,6.5,'door')])]
        for F,l,h in walls: s['wall'](F,l,H,h)
        if s.get('ceiling'): s['ceiling'](ox,ox+L,0,W,H)
        lamp(ox+L/2,W/2,H-1.2,520,(1,.88,.70),.25); [lamp(ox+x,W-.3,4.6,130,(.85,.93,1.),1.6,'AREA',h=1.9,to=(ox+x,0,3.)) for x in(3.5,9.3)]
        V[n]=((ox+1.2,1.2,5.4),(ox+9.,14.,3.9),74); V[n+'_b']=((ox+11.6,15.4,5.4),(ox+3.,1.,3.8),74); V[n+'_c']=((ox+6.5,9.,4.6),(ox+13.,7.,4.2),62)
    eyes=[(i*30.+x,y,z) for i in range(len(names)) for x in(1.5,4.,6.5,9.,11.5) for y in(1.5,5,8.5,12,15.5) for z in(.6,3.,5.4,7.4)]
finish('furn',eyes,V,[(3,5,4.5)],None,sky=((.7,.8,.9),.3),exposure=.8)
