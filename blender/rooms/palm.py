"""Starboard verandah and palm court, A Deck aft, abaft the first class smoking room. Ship frame in feet: x to starboard, y to the bow, z up from A Deck.
Drawn on the port room's lines (rooms/_palm.py, x negative) and turned over at the end. What is this room's own: the forward wall with four looking glasses and no revolving door, the small door close to the corner with its broad comb border, both after the press photograph SFA022806844 (camera solved, research/rooms/palm.md), and every table and chair, after White Star's plan of December 1911 and that photograph."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
UY=(-354.3,-348.35,-342.40,-336.45); DR=(-330.77,-328.40,.36); YS=-333.40; NOTCH=None; HF=(-13.2,-28.5); SX=-.23; LR=.22; LEAF=(.24,.36); DN=32; PH=.79; GAP=None; XF=-30.47; A1=(2.10,1.65,-.55); CWF=2.97; JX=(-19.50,-20.0,-25.85,-26.35); XK=(-29.9,-28.1,-23.85,-21.8,-17.2,-15.5); SEED=34
exec(open('rooms/_palm.py').read())
# ---------------- forward wall: four looking glasses, the first directly after the corner. The photograph shows three; the fourth lies as far from its corner as the first
UF=(2.36,7.53,12.70,17.32); m_=[(a+b)/2 for a,b in zip(UF,UF[1:])]; E0=[S0(0)]+m_+[S1(0)]; [archseg(F0,NR(E0[k]) if k else E0[0],NL(E0[k+1]) if k<3 else E0[4],c,1.72,-.05,oval=False) for k,c in enumerate(UF)]; lowwall(F0,((0,L0),),UF)
# ---------------- climbing plants, lamps, palms: free down to the low wall between the first two glasses, out of a trough between the next two
sconces([(F0,m_[1],.56),(F0,m_[0],.56),(F0,m_[2],.56),SCO[0],(F7,DU,.68)]+SCO[1:]); palms(F0,(UF[1],UF[0])); palms(F0,(UF[2],),1)
plants([(F0,.12,.12,1.5,7.7,0),(F0,m_[0],.64,1.45,7.5,0),(F0,m_[1],.62,2.75,7.5,.71,2.28),(F0,m_[2],.64,1.45,7.5,0),(F0,19.55,.12,1.5,7.6,0)]+IVY+[(F7,24.22,.36,1.6,7.3,0),(F7,25.66,1.06,2.72,7.6,.84,2.24)]); garland(F7,f0-1.75,f1-.02,6.42,8.0,470)
# ---------------- furniture where the plan of December 1911 has it: plan readings, brought to the ship's walls
PX=lambda x:-float(np.interp(x,[10.85,31.55,35.75],[10.8,30.95,34.95])); PY=lambda y:float(np.interp(y,[-350.3,-345.8,-341.2,-330.5,-326.,-322.2],[-357.85,-351.87,-347.37,-336.45,-332.15,-327.95]))
RT=[(PX(17.76),PY(-335.8)),(PX(25.95),PY(-340.94)),(PX(25.75),PY(-331.44))]; [put('tableq',x,y,0,1) for x,y in(RT[2],RT[1],RT[0])]
for (x,y),ty in zip(RT[1:],(('chairq','chairu','chairv','chairq'),('chairu','chairq','chairq','chairv'))): [put(n,x+a*1.79,y+b*1.79,-a,-b,rs.uniform(-7,7)) for n,(a,b) in zip(ty,((1,-1),(1,1),(-1,1),(-1,-1)))]
x,y=RT[0]; [put(n,x+a*2.52,y+b*2.52,-a,-b,rs.uniform(-6,6)) for n,(a,b) in zip(('chairv','chairu','chairq'),((1,0),(-1,0),(0,-1)))]; put('chairq',x+.75,y+2.75,-.33,-.94)
for y,ty in((PY(-342.0),('chairv','chairq','chairu')),(PY(-330.26),('chairq','chairu','chairq'))): put('tablesq',-12.2,y,0,1); put(ty[0],-12.24,y-2.52,0,1,rs.uniform(-5,5)); put(ty[1],-12.24,y+2.52,0,-1,rs.uniform(-5,5)); put(ty[2],-14.42,y-.05,1,0,rs.uniform(-7,7))
put('settleb',-34.0,PY(-335.9),1,0); put('tableb',-31.72,PY(-335.95),0,1); put('chairu',-29.75,PY(-336.0),-1,0,4); put('chairq',-33.1,PY(-340.55),.72,.70); put('chairv',-33.15,PY(-331.35),.75,-.66); put('chairq',-30.95,-350.1,.7474,.6644); put('chairw',-30.45,-333.75,.732,-.681)
put('tablesq',-20.95,-331.45,0,1); put('chairu',-23.35,-331.4,1,0,5); put('chairq',-18.5,-331.3,-1,0,-4); put('chairv',-20.8,-334.0,.05,1,3); X,Y=PX(28.35),PY(-323.3); put('tablesq',X,Y,0,1); put('chairq',X+2.35,Y-.05,-1,0,-3); put('chairv',X-2.05,Y-.25,1,0,3); put('chairq',X-.1,Y-2.5,0,1,5); [put(n,x,-356.62,0,1,t) for n,x,t in(('chairv',PX(30.3),-5),('chairu',-26.78,3),('chairq',-15.45,-4),('chairv',-12.05,5))]
seated(); turn_over()
# ---------------- from here on in the ship's own coordinates: doorway, views
portal(lambda u,v,d:(u,-358.25+d,v),17.0,25.6,OHD,'prom',kind='open'); claim('A',[(-x,y) for x,y in CLP[::-1]]); eyes=[(-x,y,z) for x,y,z in EYES]+[(28.6,-329.6,z) for z in(3.2,5.4)]
VIEWS=dict(press=cam(29.46,-355.71,4.89,.4935,0,56),aft=((14.6,-334.,5.4),(24.5,-357.,4.6),86),bay=((15.5,-338.4,5.4),(34.,-343.,4.4),80),door=((16.0,-337.4,5.3),(10.9,-329.8,4.6),66),fwd=((21.6,-344.6,5.4),(19.4,-328.,4.6),84),seat=((28.2,-338.6,5.2),(33.6,-342.4,2.2),62),arch=((15.2,-342.6,5.2),(10.9,-341.2,6.2),64),up=((24.,-345.,4.6),(19.,-334.,10.4),88))
plain_uv()
if __name__=='__main__': finish('palm',eyes,VIEWS,[(20.5,-336.,5.),(28.5,-342.5,5.),(19.5,-350.,5.)],None,**EX)
