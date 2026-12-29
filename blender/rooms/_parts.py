"""Test bench for the shared dining parts: one bay of ceiling, two columns, a table and its chairs."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(sys.path[0])
from kit import *
exec(open('rooms/_dining.py').read())
mat('lino',tex='tf_lino.jpg',rough=.30,lm=True,bakecol=(.115,.085,.115),web=dict(k='glaze'))
rect('lino',lambda u,v,d:(u,v,0.),-12,12,-12,12,sc=(1.82,1.82)); rect('ceil',lambda u,v,d:(u,-v,HC),-12,12,-12,12)
F,L=F_((12,12),(-12,12)); wallr('wall',F,0,L,0,HC); dado(F,0,L); corn(F,0,L); panel(F,1,4); shellu(F,7,shelf=True); flute(F,10); win(F,12,14.6); awin(F,18,1.4); flute(F,21)
for x in(-9.5,9.5): col4(x,-4); col8(x,5)
beam((-9.5,-12),(-9.5,12)); beam((9.5,12),(9.5,-12))
lattice((-8.8,8.8,-12,11.5),[-4.8,4.8],[-4.7,4.7],9.6,9.4)
lamps()
table('t4',3.2,3.6,'rect',sides(3.2,3.6,1,1)); table('t8',3.6,7.2,'rect',sides(3.6,7.2,2,1)+[(s*2.42,0,s*pi/2) for s in(1,-1)],2); table('r8',5.2,5.2,'round',roundseats(5.2,5.2,8),2)
chair(); chair(True); furnish([('t4',-3,-5,0),('t8',4,-2,0),('r8',-3.5,3.5,0)]); finish_furniture()
finish('parts',[(0,-9,5),(0,0,5),(6,6,5),(-7,-2,5),(0,8,5),(7,-7,5)],{'a':((0,-10.5,5.2),(0,4,4.2),80),'chair':((-.2,-7.6,3.6),(-3.2,-5,2.2),45),'seat':((-3.0,-10.2,3.3),(-3.0,-7.6,1.9),42),'back':((-6.6,-8.6,4.),(-3.5,-6.2,2.2),50),'table':((-4.6,-7.4,4.3),(-2.8,-5.,2.5),50),'ceil':((0,-6,5),(0,2,9.8),85),'wall':((3,4,5),(4,12,5.4),85)},(0,0,5),lambda:None)
