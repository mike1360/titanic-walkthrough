# fixes.py: corrections to the traced plans, read off the 1911 plates by eye with grid.py. Reads traced/<deck>.json, writes ../../blender/plans/<deck>.json
import json,os,shutil,math
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
B='../../blender/plans/'; X=lambda x0,y0,x1,y1:[[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
F={d:dict(set={},add=[],gone=[],merge=[],doors=[],drop=[]) for d in 'BOAT A C D E F G O'.split()}
def S(d,i,p=None,**k): F[d]['set'][i]=dict(k,**({'p':p} if p else {}))
def A(d,i,k,p,n=''): F[d]['add'].append(dict(id=i,k=k,n=n,p=p,holes=[]))
def J_(d,i,b): F[d].setdefault('join',[]).append((i,b))
def M(d,keep,*gone): F[d]['merge'].append((keep,gone))
def D(d,a,x,y,u,b=None): F[d]['doors'].append((a,b,x,y,u))
V,Hz=(0,1),(1,0)   # door in a wall that runs fore and aft / athwart
# ---- A
F['A']['gone']+=[133]; A('A',5001,'BR',X(-3.0,21.0,3.2,27.3)); A('A',5002,'BR',X(3.8,21.0,9.5,27.3)); A('A',5003,'F-LAV',X(-2.9,30.9,9.6,40.9),'ladies3'); D('A',5003,.2,30.7,Hz); S('A',54,X(-9.8,31.0,-3.4,41.0)); D('A',54,-10.0,39.3,V); S('A',83,X(21.9,-28.2,27.4,-22.2)); [D('A',i,x,20.8,Hz) for i,x in((70,-6.7),(5001,.1),(5002,6.6))]
J_('A',1,(-3.2,16.7,10.1,20.7))
# ---- C
A('C',5001,'F3',X(10.4,-167.1,23.0,-157.2)); D('C',5001,23.2,-163.9,V)
S('C',362,X(-9.9,-147.2,9.8,-136.3)); D('C',362,-1.6,-136.1,Hz); S('C',368,X(10.3,-147.2,26.4,-136.3)); S('C',363,X(-10,-275.8,9.7,-268.2),k='LIGHTAIR',n=''); S('C',310,k='LIGHTAIR'); S('C',315,k='LIGHTAIR'); S('C',198,[[-10,-267.8],[9.7,-267.8],[9.7,-260.6],[7.1,-260.6],[7.1,-263.4],[-7.7,-263.4],[-7.7,-260.6],[-10,-260.6]],k='F-SERVICE'); D('C',198,-8.9,-260.3,Hz); D('C',198,8.5,-260.3,Hz)
S('C',364,X(-9.8,-205,9.8,-193.6)); S('C',367,X(-4.0,-90.2,10.2,-76.9)); D('C',367,4.,-90.5,Hz)
S('C',373,[[-13,-315.4],[.1,-315.4],[.1,-303.3],[-9.8,-303.3],[-9.8,-310.3],[-13,-310.3]]); S('C',369,[[.5,-315.4],[13.3,-315.4],[13.3,-310.3],[9.9,-310.3],[9.9,-303.3],[.5,-303.3]]); D('C',373,-11.5,-310.,Hz); D('C',369,11.7,-310.,Hz)
S('C',370,[[-9.8,87.3],[9.4,87.3],[9.4,98.6],[.8,98.6],[.8,105.5],[-1.7,105.5],[-1.7,98.6],[-9.8,98.6]]); S('C',218,X(-9.8,99.0,-2.1,105.1)); S('C',280,X(1.2,99.0,5.0,105.1)); D('C',370,-.45,105.7,Hz)
F['C']['gone']+=[156]; S('C',371,X(-9.7,30.6,9.6,40.4)); D('C',371,-9.9,31.95,V); D('C',371,9.8,31.95,V); S('C',374,X(-1.5,-327.6,7.3,-319.2)); D('C',374,4.,-318.9,Hz); D('C',176,-7.,-318.9,Hz)
A('C',5002,'HOSPITALCORR',X(28.7,-326.7,32.7,-315.7)); D('C',5002,30.4,-326.9,Hz,2); D('C',5002,32.9,-324.2,V,94)
# ---- D
F['D']['gone']+=[61,63,70,176]; A('D',5001,'ATTENDANTH',[[28.3,-306.4],[35.5,-306.4],[35.5,-298.1],[45.1,-298.1],[45.1,-295.7],[28.3,-295.7]]); A('D',5002,'HOSPITAL',X(35.9,-307,45.3,-298.5)); A('D',5003,'HOSPITAL',[[28.3,-292.4],[35.8,-292.4],[35.8,-282.6],[45.5,-282.6],[45.5,-279.9],[28.3,-279.9]]); A('D',5004,'HOSPITAL',X(36.1,-292.4,45.6,-283))
D('D',5001,29.6,-306.6,Hz,19); D('D',5002,39.4,-307.2,Hz,19); D('D',5003,31.,-292.6,Hz,19); D('D',5004,40.,-292.6,Hz,19); D('D',110,35.95,-277.9,V,19)
S('D',271,X(-10.1,86.3,9.8,99.2)); D('D',271,-2.5,99.4,Hz,10); S('D',272,X(-10,27.4,9.8,40.4)); D('D',272,0,27.2,Hz)
# ---- E
S('E',26,[[-44,48.9],[-18.7,48.9],[-18.7,56.3],[-22.3,56.3],[-22.3,68.1],[-24.8,68.1],[-24.8,66.4],[-44,66.4]]); M('E',26,399); S('E',231,[[-29.8,81.7],[-18.5,81.7],[-18.5,86.8],[-29.8,86.8]]); A('E',5001,'WC',X(-27.6,75.6,-22.8,81.3)); D('E',5001,-25.2,81.5,Hz,231)
S('E',400,[[-44.9,-171.1],[-25.4,-171.1],[-25.4,-164.7],[-19,-164.7],[-19,-161.9],[-25.4,-161.9],[-25.4,-155.5],[-44.9,-155.5]]); D('E',400,-18.8,-163.3,V); S('E',404,X(-44.9,-154.9,-18.9,-143.7)); D('E',404,-18.7,-153,V)
S('E',401,[[-44.9,-29.2],[-19.3,-29.2],[-19.3,-19],[-24.7,-19],[-24.7,-11.9],[-44.9,-11.9]]); D('E',401,-19.1,-21.7,V); S('E',405,[[-9.7,20.9],[8.2,20.9],[8.2,32.2],[-5.8,32.2],[-5.8,27.4],[-9.7,27.4]]); D('E',405,0,20.7,Hz)
S('E',408,[[-6.2,93.4],[6.2,93.4],[6.2,102],[4.1,102],[4.1,108],[-8.8,108],[-8.8,99.4],[-6.2,99.4]]); D('E',408,6.4,100.9,V); S('E',410,[[-9.8,-97.6],[6.4,-97.6],[6.4,-93.5],[3.6,-93.5],[3.6,-86.7],[-4.3,-86.7],[-4.3,-89.4],[-9.8,-89.4]]); D('E',410,6.6,-95.5,V)
S('E',403,[[15.9,167.4],[37.4,167.4],[35.2,184],[24.6,184],[24.6,181.3],[15.9,181.3]]); D('E',403,24.4,182.8,V); S('E',406,[[.3,-313.2],[11,-313.2],[11,-301.3],[-4,-301.3],[-4,-307.6],[.3,-307.6]]); F['E']['gone']+=[388]
S('E',265,[[-29.2,-294.5],[-16.9,-294.5],[-16.9,-281.5],[-26,-281.5],[-26,-288.1],[-29.2,-288.1]]); D('E',265,-16.7,-291,V)
S('E',409,X(-42.2,-382.2,-25,-369.7)); D('E',409,-30,-382.5,Hz); S('E',407,X(-43.1,-368.8,-25,-356.2)); S('E',330,k='T-CORR',n=''); D('E',407,-24.8,-358.1,V,330); D('E',330,-15.4,-358.1,V); S('E',412,X(-9.7,-395.8,4.3,-384.3)); S('E',411,X(-9.7,-381.3,4.3,-368.6)); S('E',375,X(-6.2,-367.9,.4,-365.6),k='S-CORR',n=''); D('E',411,-3,-368.3,Hz,375); D('E',375,.5,-366.75,V,8)
S('E',264,X(-9.7,-403.6,-3.2,-396.4)); S('E',245,X(-2.8,-403.6,2.4,-396.4),k='PURSEROFFICE'); S('E',255,X(2.9,-403.6,10,-396.4)); S('E',413,X(27.4,-213.4,45.2,-204.1)); S('E',421,X(33.9,-222.3,39.4,-215.9)); S('E',420,X(-2.5,-365.2,4.2,-359.3)); S('E',419,[[-2.7,-450.1],[9.2,-450.1],[9.2,-447.9],[6,-447.9],[6,-444.9],[-2.7,-444.9]]); S('E',252,k='T-CORR',n=''); S('E',357,k='TRUNK'); S('E',363,k='TRUNK')
S('E',417,[[-42.7,85.2],[-34.6,85.2],[-34.6,91],[-36.3,93.8],[-42.5,93.8]]); S('E',70,[[-42.4,94.4],[-36.2,94.4],[-33.9,91.5],[-33.9,90.2],[-28.8,90.2],[-28.8,99.4],[-42.1,99.4]]); S('E',171,X(-42,99.9,-28.8,105.9)); D('E',417,-34.4,88.3,V,132); D('E',70,-31,90,Hz,132); S('E',418,X(-17.1,199.4,-9.6,209.3)); D('E',418,-9.3,203.7,V)
S('E',191,X(-38.6,142.2,-24.7,148.4))
# ---- F
S('F',380,X(-10.3,143,10,160.2)); [A('F',5001+i,'T2',X(a,163.4,b,169)) for i,(a,b) in enumerate(((-10.2,-4.3),(-3.9,3.1),(3.5,9.8)))]; A('F',5004,'T-CORR',X(-10.6,160.5,10.2,162.9)); [D('F',5001+i,x,163.1,Hz,5004) for i,x in enumerate((-8.3,-2.,5.2))]; D('F',5004,-10.8,161.7,V); D('F',5004,10.4,161.7,V)
S('F',64,k='E-LAV'); M('F',64,381); S('F',310,k='LOCKER',n=''); S('F',227,X(21.8,-417.1,30,-408))
# ---- G
A('G',5001,'HOIST',X(-33.5,-327.6,-29.2,-322.7)); S('G',68,X(-9.9,-373.1,1.5,-359.6))
if __name__=='__main__':
    for d,Q in F.items():
        if not os.path.exists(f'traced/{d}.json'): shutil.copy(f'{B}{d}.json',f'traced/{d}.json')
        J=json.load(open(f'traced/{d}.json')); R={r['id']:r for r in J['rooms']}; n=sum('rect' in l for l in json.load(open(f'lab/{d}.json'))+json.load(open('lab/more.json')).get(d,[])); top=max(R); hand={i for i in R if i>top-n}
        Hu=unary_union([Polygon(r['p']).buffer(.05) for i,r in R.items() if i not in hand]).convex_hull
        for i in Q['gone']: R.pop(i,None)
        for i,v in Q['set'].items():
            if i not in R: print('no room',d,i); continue
            R[i].update(v)
            if 'p' in v: R[i]['holes']=[]
        for a in Q['add']: R[a['id']]=dict(a)
        for i,b in Q.get('join',[]):
            g=unary_union([Polygon(R[i]['p'],[h for h in R[i]['holes'] if len(h)>2]).buffer(0),box(*b)]).buffer(.35,join_style=2).buffer(-.35,join_style=2); g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g; R[i]['p']=[list(p) for p in g.exterior.coords[:-1]]; R[i]['holes']=[[list(p) for p in h.coords[:-1]] for h in g.interiors]
        ren={}
        for keep,gone in Q['merge']:
            if 'p' not in Q['set'].get(keep,{}): g=unary_union([Polygon(R[i]['p']).buffer(.5,join_style=2) for i in(keep,*gone)]).buffer(-.5,join_style=2); g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g; R[keep]['p']=[list(p) for p in g.exterior.coords[:-1]]
            for i in gone: ren[i]=keep; R.pop(i,None)
        for i in hand&set(R):   # nothing sticks out through the ship's side
            g=Polygon(R[i]['p']).buffer(0)
            if g.difference(Hu).area>1.5: g=g.intersection(Hu); g=max(g.geoms,key=lambda q:q.area) if hasattr(g,'geoms') else g; R[i]['p']=[[round(a,3),round(b,3)] for a,b in g.exterior.coords[:-1]]
        for r in R.values(): r['a']=round(Polygon(r['p']).area,1)
        # a room that a corrected one now covers was a fragment of it
        fixed=[i for i,v in Q['set'].items() if 'p' in v and i in R]+[a['id'] for a in Q['add']]; P={i:Polygon(r['p'],[h for h in r['holes'] if len(h)>2]).buffer(0) for i,r in R.items()}
        for i in fixed:
            for j in list(R):
                if j!=i and j not in fixed and P[j].intersection(P[i]).area>.6*P[j].area: print(d,'fragment',j,R[j]['k'],'into',i,R[i]['k']); ren[j]=i; R.pop(j)
        new={i for i,_,_,_,_ in Q['doors']}; DO=[]
        for q in J['doors']:
            a,b=ren.get(q['a'],q['a']),ren.get(q['b'],q['b'])
            if a not in R or b not in R or a==b: continue
            if q['src']!='plan' and (a in new or b in new): continue   # a guess gives way to what the plate shows
            DO.append(dict(q,a=a,b=b))
        for a,b,x,y,u in Q['doors']:
            if b is None:
                z=[(P[j].distance(Point(x,y)),j) for j in R if j!=a and P[j].distance(Point(x,y))<1.6 and P[a].distance(Point(x,y))<1.6]; z=[t for t in z if (P[t[1]].intersection(box(x-1.2,y-1.2,x+1.2,y+1.2)).area>.5)]
                if not z: print('no room across the door',d,a,R.get(a,{}).get('k'),x,y); continue
                b=min(z)[1]
            DO=[q for q in DO if not({q['a'],q['b']}=={a,b} and math.dist((q['x'],q['y']),(x,y))<6)]; DO.append(dict(a=a,b=b,x=x,y=y,u=list(u),w=2.4,src='plan'))
        J['rooms']=[R[i] for i in sorted(R)]; J['doors']=DO; json.dump(J,open(f'{B}{d}.json','w'),separators=(',',':')); print(d,len(R),'rooms',len(DO),'doors')
    C=json.load(open(B+'cabins.json')); C['C']['5001']=dict(n='119',t='I1',s='a'); json.dump(C,open(B+'cabins.json','w'),separators=(',',':'))
