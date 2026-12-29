"""Every stair and ladder between two decks, measured on the 1911 plates, with its tests.
  python flights_check.py          tests the list, writes blender/plans/flights.json and blender/out/flights_<deck>.jpg, and renews the tables in research/rooms/flights.md
  python flights_check.py -n       tests only
  python flights_check.py -v       also names the rooms at both ends of every flight
Needs Python with OpenCV and numpy
Boxes are (x0,x1,y0,y1) in ship feet, as the stair is drawn on its lower deck (lo) and on its upper deck (hi). The footprint used is the mean of the two."""
import json,math,os,sys
import numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.normpath(H+'/../..'); PL=ROOT+'/blender/plans/'
Z=dict(BOAT=0.,A=9.5,B=18.5,C=27.5,D=38.,E=47.,F=55.5,G=63.5,O=71.,T=79.); ORDER='BOAT A B C D E F G O T'.split()
CL=dict(D=-.2,E=.4,F=-1.3,G=-.8,O=-.5,T=.1)   # where each plate draws the centreline
V={'+x':(1.,0.),'-x':(-1.,0.),'+y':(0.,1.),'-y':(0.,-1.)}; SIDE={'+x':'s','-x':'p','+y':'f','-y':'a'}
L=[]
def S(id,lower,upper,kind,up,lo,hi,op,src,g='P',note='',**k):
    """op: sides of the opening on the upper deck that are not walls (a aft, f forward, p port, s starboard); the first is where one steps off"""
    L.append(dict(id=id,lower=lower,upper=upper,kind=kind,up=up,lo=lo,hi=hi,open=op,src=src,grade=g,note=note,**k))
P3,P4,P5='plate 316 (Boat, A)','plate 318 (B to E)','plate 320 (F to tank top)'; P45='plates 318 and 320'
REP='British report, accommodation'; WIL='Wilding, British inquiry day 18'; BEV='modern Titanic plan'

# ---------------------------------------------------------------- open decks
S('fl_fc_p','C','B','ladder','+y',(-19.2,-15.7,180.4,185.9),(-19.7,-15.7,181.5,187.6),'fpsa',P4,use='outside',on='forecastle',hole=False,steps=5,note='Forward well up to the forecastle, port.')
S('fl_fc_s','C','B','ladder','+y',(15.2,18.3,180.9,185.9),(16.1,19.4,181.5,187.2),'fpsa',P4,use='outside',on='forecastle',hole=False,steps=6,note='Forward well up to the forecastle, starboard.')
S('fl_well_f','C','B','ladder','-y',(-13.7,-10.2,133.7,138.7),(-13.4,-9.8,135.5,140.7),'afps',P4+'; '+REP,use='outside',hole=False,steps=6,note='The one ladder from the forward well to B Deck, port of centre.')
S('fl_ba_p','B','A','ladder','-y',(-35.2,-32.4,105.,113.1),(-34.,-31.2,106.3,113.),'afp',P3+', '+P4+'; '+WIL+' q. 19863 to 19866',use='outside',steps=10,note='Lower of two flights from B Deck to the Boat Deck, port. Landing on A at y 102 to 106.')
S('fl_ba_s','B','A','ladder','-y',(32.8,35.8,103.7,111.),(32.2,34.8,106.3,112.9),'afs',P3+', '+P4+'; '+WIL+' q. 19863 to 19866',use='outside',steps=9,note='Lower of two flights from B Deck to the Boat Deck, starboard. Landing on A at y 102 to 105.')
S('fl_ab_fp','A','BOAT','ladder','-y',(-34.,-31.2,95.2,102.),(-34.8,-32.,95.,101.9),'apfs',P3+'; '+WIL+' q. 19843',use='outside',steps=8,note='Upper flight, port. The modern Titanic plan has it about 4 ft further aft, y 98 to 90, without the round hoods of Olympic.')
S('fl_ab_fs','A','BOAT','ladder','-y',(32.2,34.8,94.3,101.9),(32.4,35.,95.7,101.),'asfp',P3+'; '+WIL+' q. 19843',use='outside',steps=8,note='Upper flight, starboard. The modern Titanic plan has it about 4 ft further aft.')
S('fl_ab_mp','A','BOAT','first','+y',(-19.5,-16.4,-174.8,-167.1),(-19.6,-16.5,-175.,-167.3),'f',P3+'; '+WIL+' q. 19846; UP and D on the '+BEV,steps=10,note='Beside the lounge, port. Entered from the open promenade at its after end, comes out in the deck chair house.')
S('fl_ab_ms','A','BOAT','first','+y',(21.,24.,-174.7,-166.9),(20.4,24.,-175.,-167.),'f',P3+'; '+WIL+' q. 19846; UP and D on the '+BEV,steps=10,note='Beside the lounge, starboard. Comes out by the officers\' mess.')
S('fl_poop_p','C','B','ladder','-y',(-23.4,-20.6,-470.,-463.5),(-24.8,-21.2,-471.1,-464.6),'apsf',P4,use='outside',on='poop',hole=False,steps=7,note='After well up to the poop, port.')
S('fl_poop_s','C','B','ladder','-y',(22.,24.6,-469.3,-463.3),(21.5,25.3,-471.,-465.1),'apsf',P4,use='outside',on='poop',hole=False,steps=7,note='After well up to the poop, starboard.')

# ---------------------------------------------------------------- forward, third class and crew
S('fl_3f_cd_p','D','C','third','-y',(-22.7,-14.8,193.,203.3),(-24.,-15.2,193.7,201.3),'a',P4+'; '+REP,lanes=2,box=(-23.7,-15.,193.4,203.),out=[(-23.7,193.4),(-15.0,193.4),(-15.0,201.4),(-23.7,201.4)],note='Double ladder, 4 ft each side, from the third class open space to the forward well, port.')
S('fl_3f_cd_s','D','C','third','-y',(15.,23.8,193.1,203.4),(15.7,24.,193.3,201.3),'a',P4+'; '+REP,lanes=2,box=(15.7,23.9,193.4,203.),out=[(15.7,193.4),(23.9,193.4),(23.9,201.4),(15.7,201.4)],note='Double ladder, 4 ft each side, from the third class open space to the forward well, starboard.')
S('fl_3f_de_s','E','D','third','-y',(17.4,24.,191.2,199.7),(15.,23.8,193.1,203.4),'aps',P4+'; '+REP,lanes=2,box=(16.4,24.,192.2,200.6),note='Double ladder, directly under the starboard one from D to C.')
S('fl_3f_ef_s','F','E','third','-y',(14.6,23.5,189.3,198.7),(17.4,24.,191.2,199.7),'aps',P45+'; '+REP,lanes=2,note='Double ladder, directly under the one from E to D.')
S('fl_3f_fg_s','G','F','third','-y',(14.4,19.,189.,198.5),(14.6,19.2,189.3,198.7),'a',P5+'; '+REP+'; UP on the '+BEV,note='Single ladder, under the one from F to E.')
S('fl_fire_cd_p','D','C','crew','-y',(-16.9,-11.9,213.7,219.9),(-18.5,-13.,211.3,220.),'a',P4,use='firemen',box=(-17.4,-12.4,212.2,220.),note='Firemen\'s stair to their mess and the well, port. Lobby at the head with a door aft, y 209.')
S('fl_fire_cd_s','D','C','crew','-y',(12.9,17.1,213.5,219.6),(13.1,18.3,213.2,221.5),'a',P4,use='firemen',box=(12.9,17.4,213.3,221.1),note='Firemen\'s stair, starboard.')
S('fl_sea_cd','D','C','crew','-x',(-4.4,4.4,204.9,208.5),(-4.9,3.3,205.2,208.9),'p',P4+'; seamen\'s stair, difference table row 15',use='seamen',box=(-4.9,2.3,204.9,208.6),bottom=dict(room=None,k='LANDING'),landing=dict(deck='D',p=[[2.3,204.9],[4.5,204.9],[4.5,212.4],[2.3,212.4]]),note='Seamen\'s stair, upper flight. Walled in on D Deck with no way out there. The plate fills the whole well with treads: the landing at its starboard end, 2.2 ft, is assumed.')
S('fl_sea_de','E','D','crew','+x',(-1.9,4.1,208.7,212.3),(-4.8,4.5,208.8,212.4),'s',P4,use='seamen',box=(-2.9,2.3,208.8,212.4),top=dict(room=None,k='LANDING'),landing=dict(deck='D',p=[[2.3,204.9],[4.5,204.9],[4.5,212.4],[2.3,212.4]]),note='Seamen\'s stair, lower flight, to the same landing.')
for s,n,x in (('p','port',-6.2),('s','starboard',6.2)):
    for lo,up_ in (('E','D'),('F','E'),('G','F'),('O','G'),('T','O')):
        S(f'fl_spi_{up_.lower()}{lo.lower()}_{s}',lo,up_,'spiral','-y',None,None,'a',foot='a' if lo!='T' else 's' if s=='p' else 'p',src=(P4 if lo=='E' else P45 if lo=='F' else P5)+'; Hendrickson, British inquiry q. 4867 to 4884',use='firemen',c=(x,218.),r=2.4,**{e:dict(room=None,k='TRUNK') for e,q in (('bottom',lo),('top',up_)) if q=='O'},note=f'Firemen\'s spiral stair, {n}.'+(' At the foot, open to the firemen\'s passage.' if lo=='T' else ' In a closed trunk on the orlop.' if lo=='O' else ''))

# ---------------------------------------------------------------- after end of the third class open space
S('fl_3a_de_p','E','D','third','+y',(-24.2,-16.5,141.9,150.3),(-25.7,-16.7,141.,150.7),'fps',P4+'; '+REP,lanes=2,box=(-24.1,-16.5,141.4,150.5),note='Double ladder up from the cross passage on E Deck, port.')
S('fl_3a_de_s','E','D','third','+y',(17.3,25.6,141.,149.7),(16.7,26.2,141.,150.3),'fps',P4+'; '+REP,lanes=2,note='Double ladder up from the cross passage on E Deck, starboard.')
S('fl_3a_ef_p','F','E','third','+y',(-23.4,-15.4,142.6,151.2),(-22.3,-14.4,143.7,151.2),'fs',P45+'; '+REP,lanes=2,note='Double ladder, directly under the port one from E to D. The well stands open in Scotland Road.')
S('fl_3a_fg_p','G','F','third','+y',(-19.6,-16.1,142.6,150.4),(-19.4,-15.7,142.6,150.3),'f',P5+'; UP on the '+BEV,note='Single ladder, under the one from F to E.')
S('fl_3b_ef_p','F','E','third','+y',(-26.7,-20.,124.2,133.3),(-24.,-17.8,123.7,132.8),'fs',P45,lanes=2,note='Second double ladder, port. Comes up in Scotland Road.')

# ---------------------------------------------------------------- squash court, post office and mail
S('fl_sq_de','E','D','first','-y',(15.2,18.8,102.2,110.5),(14.4,18.,102.,110.5),'a',P4,use='squash',named='Squash court stairs',box=(15.2,18.5,102.1,110.5),note='Squash stair, first flight down from D Deck.')
S('fl_sq_ef','F','E','first','-y',(10.3,13.4,118.,126.),(10.5,14.4,116.6,125.3),'a',P45+'; Chambers, US inquiry day 13',use='squash',named='Squash court stairs',note='Squash stair, second flight. Head marked DOWN at its after end on the December 1911 plan. Also the way up for the mail clerks, whose cabins and stair stand beside its foot.')
S('fl_sq_fg','G','F','first','+x',(-9.7,-1.5,114.2,117.7),(-10.5,-.5,114.3,118.),'s',P5,use='squash',named='Squash court stairs',note='From the gallery to the floor of the court.')
S('fl_post_fg','G','F','crew','-y',(10.6,14.7,129.7,137.4),(10.1,13.5,132.8,142.4),'a',P5+'; UP on the '+BEV,use='post office',box=(10.3,14.1,132.3,140.3),note='To the post office.')
S('fl_mail_go','O','G','crew','-y',(13.9,18.6,129.7,138.2),(15.3,19.,129.7,137.4),'as',P5+'; D on the '+BEV+'; Boxhall, British inquiry q. 15376',use='post office',steps=8,note='Post office to the mail room.')

# ---------------------------------------------------------------- service stairs amidships
S('fl_lav_ef','F','E','crew','+y',(-21.6,-18.,53.2,62.3),(-22.,-18.7,56.6,64.8),'f',P45,use='stewards',box=(-21.9,-18.4,55.6,62.6),note='Closed lobby at the head, door to Scotland Road at y 65 to 68.')
S('fl_wait_ef','F','E','crew','-y',(-23.7,-20.3,-54.7,-45.7),(-23.5,-19.,-52.7,-44.8),'a',P45+'; UP on the '+BEV,use='stewards',note='To the saloon waiters and third class stewards.')
S('fl_asst_ef','F','E','crew','-y',(-24.2,-20.5,-184.7,-175.8),(-24.2,-20.4,-182.7,-174.2),'a',P45,use='stewards',note='To the assistant stewards. Lobby at the head with a door aft, y -186.')
ST=WIL+' q. 19851 to 19856; '+REP+'; UP and D on the '+BEV
S('fl_stew_de','E','D','crew','+x',(-4.5,4.4,-194.8,-191.5),(-5.1,6.6,-195.7,-192.3),'s',P4+'; '+ST,use='stewards',steps=12,note='Stewards\' stair. Every flight climbs to starboard and stands over the one below: one steps off, walks round and goes on.')
S('fl_stew_cd','D','C','crew','+x',(-5.1,6.6,-195.7,-192.3),(-4.8,4.3,-197.,-193.7),'sa',P4+'; '+ST,use='stewards',note='Stewards\' stair. Closed in on D Deck, doors at x -8.4 and 7.7.')
S('fl_stew_bc','C','B','crew','+x',(-4.8,4.3,-197.,-193.7),(-3.1,2.6,-196.5,-193.7),'sa',P4+'; '+ST,use='stewards',box=(-4.2,3.4,-196.8,-193.7),note='Stewards\' stair.')
S('fl_stew_ab','B','A','crew','+x',(-3.1,2.6,-196.5,-193.7),(-3.1,3.7,-196.6,-194.),'sa',P3+', '+P4+'; '+ST,use='stewards',box=(-3.4,3.5,-196.6,-193.8),note='Stewards\' stair, to the lounge pantry.')
S('fl_stew_boat','A','BOAT','crew','+x',(-3.1,3.7,-196.6,-194.),(-7.,4.6,-197.,-194.),'sa',BEV+'; '+ST,use='stewards',box=(-4.,3.9,-196.8,-194.),note='Stewards\' stair, top flight. The 1911 plate leaves the opening out; the report, Wilding and the modern plan all bring it to the Boat Deck.')
GAL=dict(BOAT=dict(room=None,k='RAISED ROOF'),A=dict(room=None,k='NO WAY OUT'),B=dict(room=1145,k='RESTGALLEY'),C=dict(room=363,k='LIGHTAIR'),D=dict(room=9,k='GALLEY'))
for lo,up_,op,nt in (('A','BOAT','p','Door to port at the head, y -278 to -275.5, on to the raised roof over the smoke room. Three or four steps at each end of that roof lead down to the Boat Deck.'),('B','A','','Closed in, no door drawn on A Deck.'),('C','B','p','Door to the restaurant galley at the head.'),('D','C','f','Foot in the main galley. Door on C Deck at the forward side.')):
    S(f'fl_gal_{up_.lower()}',lo,up_,'spiral','-x' if op!='f' else '+y',None,None,op,(P3 if lo=='A' else P3+', '+P4 if lo=='B' else P4)+'; The Shipbuilder, scan 297',use='galley',foot={'A':'p','B':'p','C':'f','D':'f'}[lo],c=(-7.,-278.),r=2.2,bottom=GAL[lo],top=GAL[up_],note='Galley spiral in the corner of the turbine casing. '+nt)
S('fl_hosp_cd','D','C','crew','-y',(29.2,32.2,-320.2,-309.2),(28.9,32.9,-322.,-315.6),'a',P4,use='hospital',box=(29.1,32.5,-321.6,-310.),out=[(29.1,-321.6),(32.5,-321.6),(32.5,-315.6),(29.1,-315.6)],steps=8,note='Hospital stair. Closed lobby at the head with doors to the promenade and the surgery.')
S('fl_hoist_de','E','D','crew','+y',(-35.5,-32.3,-331.5,-321.1),(-36.2,-32.5,-329.6,-322.1),'f',P4+'; UP on the '+BEV,use='stores',steps=10,box=(-35.9,-32.4,-329.6,-321.6),note='Beside the stores hoist. Foot in the gap at the head of the stair from below, so the two make one run.')
S('fl_store_ef','F','E','crew','+y',(-36.,-33.,-344.9,-335.),(-35.5,-32.,-342.,-334.9),'f',P45,use='stores',note='Stores stair. On F Deck it stands in a closed trunk with its neighbour and has no door to the second class passage.')
S('fl_store_fg','G','F','crew','-y',(-32.9,-30.2,-343.4,-334.2),(-32.3,-29.,-344.9,-335.),'ap',P5,use='stores',note='Stores stair, comes up to a closed landing on F Deck and turns back.')
S('fl_store_go','O','G','crew','-y',(-32.,-27.7,-342.5,-334.),(-32.9,-30.2,-343.4,-334.2),'asf',P5,use='stores',note='Stores stair, lowest flight.')
S('fl_2x_de','E','D','second','-x',(1.7,10.1,-331.1,-327.8),(.3,9.,-332.4,-329.4),'p',P4+'; '+WIL+' q. 19900 to 19904; UP on the '+BEV,note='Way out for second class if the watertight door is shut: up into the serving space before their saloon. Foot at the starboard end, open to the passage on the December 1911 plan. The 1911 plate draws a line across it.')
S('fl_2x_ef','F','E','second','-x',(28.8,36.5,-330.9,-329.),(29.,36.5,-330.9,-327.9),'p',P45+'; '+WIL+' q. 19900 to 19904; D on the '+BEV,steps=9,box=(28.9,36.5,-330.9,-328.2),note='Lower half of the second class way out, F to E.')
S('fl_engr_ef','F','E','crew','-y',(-34.8,-31.7,-265.3,-258.7),(-34.3,-30.6,-265.2,-257.3),'a',P45+'; D on the '+BEV,use='engineers',note='Engineers\' stair from their quarters. Lobby at the head.')
S('fl_eng_ef','F','E','crew','-x',(14.,23.5,-273.3,-270.),(15.,22.4,-272.9,-270.),'p',P45+'; D on the '+BEV,use='engineers',steps=11,note='Engineers\' entrance stair inside the engine casing. Platform at the head, x 7 to 15, reached from Scotland Road by the strip along the bulkhead.')
S('fl_3p_ef','F','E','third','+y',(-23.4,-18.6,-417.2,-408.1),(-19.7,-15.3,-417.2,-409.2),'fs',P45,box=(-20.2,-16.6,-417.2,-408.7),bottom=dict(room=303,k='T-STAIRF'),note='After third class, port. Set where the E Deck plate has it, between the cabins and the passage. The F Deck plate draws it 3 ft further to port: the narrow strip T-STAIRF 303 there has to be opened to it.')
S('fl_3p_fg','G','F','third','-y',(-30.4,-26.,-417.,-407.6),(-31.9,-26.9,-417.2,-408.1),'a',P5,box=(-30.6,-26.3,-416.8,-407.8),note='After third class, port. Its head is in the lobby on F Deck from which the next stair goes up to E.')

# ---------------------------------------------------------------- ash places
S('fl_ash6','F','E','crew','-x',(-36.4,-31.2,65.6,68.2),(-39.5,-33.7,66.9,69.1),'p',P45,use='ash place',box=(-38.4,-32.6,66.5,68.9),note='Between the ash place and the ash ejector of No.6 boiler room, port. No door is drawn to the ejector room on F Deck.')
S('fl_ash4','F','E','crew','+x',(35.2,40.2,-5.5,-3.),(33.7,39.7,-3.5,-.6),'s',P45+'; UP on the '+BEV,use='ash place',box=(34.2,40.,-5.2,-2.8),note='No.4 boiler room, starboard. Not drawn on the F Deck plate, place there from the modern plan.')
S('fl_ash3','F','E','crew','-x',(-39.3,-32.5,-106.4,-103.6),(-39.3,-34.6,-104.6,-101.9),'p',P45,use='ash place',box=(-39.3,-33.6,-104.7,-102.2),bottom=dict(room=110,k='ASHEJECTOR'),note='No.3 boiler room, port.')
S('fl_ash2','F','E','crew','+x',(36.,40.8,-166.4,-163.8),None,'s',P5+'; plate 322 shows it dashed, 11 or 12 rungs',use='ash place',box=(35.6,40.8,-164.7,-162.2),note='No.2 boiler room, starboard. Not drawn on E Deck: moved 1.7 ft forward so that it comes up inside the ash place there.')

# ---------------------------------------------------------------- after well to B Deck, set across the corner of the house
for s,E_,u in (('p',((-17.3,-424.9),(-15.4,-427.9)),(.845,.535)),('s',((17.4,-425.2),(15.8,-428.4)),(-.894,.447))):
    q=[E_[0],E_[1],(E_[1][0]-4.8*u[0],E_[1][1]-4.8*u[1]),(E_[0][0]-4.8*u[0],E_[0][1]-4.8*u[1])]; xs,ys=[a for a,b in q],[b for a,b in q]
    S('fl_well_a'+s,'C','B','ladder',u,(min(xs),max(xs),min(ys),max(ys)),None,('p' if s=='p' else 's')+'a','plate 318 (B to E); '+WIL+' q. 19918',use='outside',hole=False,out=q,w=3.1,steps=5,note='From the after well to B Deck, '+('port' if s=='p' else 'starboard')+', set square to the slanting deck edge.')
# ---------------------------------------------------------------- iron ladders at the after ends of the Boat Deck and A Deck
for s,a,b in (('p',(-31.5,-28.5),(-23.5,-20.)),('s',(29.,32.),(20.3,24.))):
    S('fl_vb_'+s,'A','BOAT','ladder','+y',(a[0]+.6,a[1]-.6,-377.,-375.5),None,'f','plate 316 (Boat, A); '+REP,vert=True,use='outside',hole=False,w=1.5,note='Upright iron ladder on the after edge of the Boat Deck, crew only.')
    S('fl_va_'+s,'B','A','ladder','+y',(b[0]+.8,b[1]-.8,-402.2,-400.7),None,'f','plate 316 (Boat, A)',vert=True,use='outside',hole=False,w=1.5,note='Upright iron ladder on the after edge of A Deck, crew only. The B Deck plate draws no foot, only the wall it stands against.')
# ---------------------------------------------------------------- after third class main stair
MA=REP+'; '+WIL+' q. 19917'; MN='After third class main stair. All flights climb forward, one over the other: C Deck has a wall at the after end and G Deck a locker at the forward end. '
S('fl_3m_cd','D','C','third','+y',(-9.8,8.8,-496.8,-485.8),(-8.6,10.,-494.3,-485.5),'f',P4+'; '+MA,named='Third class main stairs',lanes=4,box=(-9.,9.3,-495.8,-485.6),out=[(-8.8,-494.2),(9.3,-494.2),(9.3,-485.6),(-8.8,-485.6)],note=MN+'Four lanes between handrails.')
S('fl_3m_de','E','D','third','+y',(-8.3,9.6,-494.2,-483.3),(-9.8,8.8,-496.8,-485.8),'fps',P4+'; '+MA,named='Third class main stairs',lanes=4,box=(-9.,9.2,-495.5,-484.6),note=MN)
S('fl_3m_ef','F','E','third','+y',(-2.7,5.3,-493.,-485.2),(-8.3,9.6,-494.2,-483.3),'fps',P45+'; '+MA,named='Third class main stairs',lanes=2,box=(-3.4,4.6,-493.4,-484.6),note=MN+'Half the width from here down. The E Deck plate shows only the flight above.')
S('fl_3m_fg','G','F','third','+y',(-3.3,1.3,-491.5,-482.8),(-2.7,5.3,-493.,-485.2),'fps',P5+'; '+MA,named='Third class main stairs',box=(-2.9,1.6,-492.2,-484.),note=MN+'Single flight.')
# ---------------------------------------------------------------- first class, E Deck to the Turkish bath
S('fl_1b_ef1','F','E','first','-x',(-3.5,5.7,-5.8,0.),None,'pa',P45,named='Stairs to the baths',zb=0.,zt=5.2,out=[(-3.5,-5.8),(1.8,-5.8),(1.8,0.),(-3.5,0.)],landing=dict(deck='F',z=5.2,p=[[-10.4,-5.8],[-3.5,-5.8],[-3.5,0.],[-10.4,0.]]),top=dict(room=None,k='LANDING'),note='Forward staircase carried on from E Deck to the bath corridor, first leg, up to a half landing. The E Deck plate has this strip 2.7 ft further forward.')
S('fl_1b_ef2','F','E','first','-y',(-10.5,-4.5,-9.6,-5.8),(-9.1,-3.5,-12.,-3.1),'a',P45,named='Stairs to the baths',zb=5.2,zt=8.5,box=(-9.4,-3.9,-11.6,-5.8),landing=dict(deck='F',z=5.2,p=[[-10.4,-5.8],[-3.5,-5.8],[-3.5,0.],[-10.4,0.]]),bottom=dict(room=None,k='LANDING'),note='Second leg, from the half landing to E Deck, port side of the foot of the stair from D Deck.')
# ---------------------------------------------------------------- boiler room escapes, port side of each casing, stokehold to Boat Deck
BE=WIL+' q. 19919, 19920'; UPS=('A','BOAT'),('B','A'),('C','B')
def boiler(n,P,src,g,door,note):
    """P: per interval (low,high y) and '|' for an upright ladder or '+y' '-y' for a sloping one"""
    for (lo,up_),v in P.items():
        for k,(a,b,d) in enumerate(v if isinstance(v,list) else [v]):
            x=(-9.,-7.) if d=='|' else (-6.7,-4.5) if n==1 else (-9.4,-7.2)
            S(f'fl_br{n}_{up_.lower()}{lo.lower()}'+('b' if k else ''),lo,up_,'ladder','-x' if d=='|' else d,(x[0],x[1],a,b),None,'s' if d=='|' else {'+y':'f','-y':'a'}[d],src+'; '+BE,g,(f'Boiler room {n} escape. '+note+(' Steel door to Scotland Road at y %.0f, never locked.'%door if up_=='E' and not k else '')+(' This top length is on no plate; the ladder below is carried on.' if up_=='BOAT' else '')).strip(),use='escape',vert=d=='|',casing=True,w=1.25 if d=='|' else 1.8,**(dict(exit=dict(deck='E',room=0,k='SCOTLANDROAD',x=-10.,y=door)) if up_=='E' else dict(exit=dict(deck='BOAT',room=0,k='BOATDECK')) if up_=='BOAT' else {}))
def up3(a,b): return {('A','BOAT'):(a,b,'|'),('B','A'):(a,b,'|'),('C','B'):(a,b,'|')}
V6='plate 322 (section through the boiler rooms)'; AN='Drawn for No.2 only: the same set here, placed by the door in the E Deck casing and the casing walls of each deck.'
boiler(1,{**up3(-187.5,-186.1),('D','C'):(-185.,-183.7,'|'),('E','D'):(-186.,-184.6,'|'),('F','E'):(-186.,-184.6,'|'),('G','F'):(-182.4,-178.2,'+y'),('O','G'):(-183.9,-182.4,'|'),('T','O'):(-183.3,-181.9,'|')},V6,'P',-186,'')
for f in L:
    if f['id']=='fl_br1_fg': f['note']+=' Climbs the sloping after wall of the coal bunker: the G Deck plan shows that wall at floor level only, so the ladder leans over the bunker.'
boiler(2,{**up3(-156.6,-155.2),('D','C'):(-158.5,-157.,'|'),('E','D'):(-157.,-153.8,'-y'),('F','E'):(-150.9,-141.,'-y'),('G','F'):(-139.5,-131.2,'-y'),('O','G'):[(-124.8,-123.3,'|'),(-158.9,-157.4,'|')],('T','O'):[(-124.1,-122.6,'|'),(-159.4,-158.,'|')]},V6,'P',-151.5,'')
boiler(3,{**up3(-67.6,-66.2),('D','C'):(-65.9,-64.5,'|'),('E','D'):(-69.3,-66.1,'+y'),('F','E'):(-81.9,-72.,'+y'),('G','F'):(-91.9,-83.6,'+y'),('O','G'):[(-99.2,-97.7,'|'),(-65.1,-63.6,'|')],('T','O'):[(-99.9,-98.4,'|'),(-64.5,-63.1,'|')]},V6,'G',-70.6,AN)
boiler(4,{**up3(-40.4,-39.),('D','C'):(-42.3,-40.9,'|'),('E','D'):(-40.8,-37.6,'-y'),('F','E'):(-35.3,-25.4,'-y'),('G','F'):(-23.6,-15.3,'-y'),('O','G'):[(-8.1,-6.6,'|'),(-42.2,-40.7,'|')],('T','O'):[(-7.4,-5.9,'|'),(-42.,-40.6,'|')]},V6+'; Cavell, British inquiry q. 4229, 4230','G',-36.3,AN)
boiler(5,{**up3(49.8,51.2),('D','C'):(51.2,52.6,'|'),('E','D'):(47.8,51.,'+y'),('F','E'):(39.,45.,'+y'),('G','F'):(28.2,36.5,'+y'),('O','G'):[(18.5,20.,'|'),(51.7,53.2,'|')],('T','O'):[(17.8,19.3,'|'),(51.6,53.1,'|')]},V6+'; Barrett, British inquiry q. 1931 to 1934, 1992, 1993','G',46.3,AN)
boiler(6,{**up3(74.6,76.),('D','C'):(72.6,74.,'|'),('E','D'):(74.2,77.4,'-y'),('F','E'):(79.2,86.6,'-y'),('G','F'):(88.2,96.5,'-y'),('O','G'):[(104.7,106.2,'|'),(71.,72.5,'|')],('T','O'):[(105.4,106.9,'|'),(70.1,71.5,'|')]},V6+'; Barrett, British inquiry q. 1931 to 1934','G',78.9,AN)
# ---------------------------------------------------------------- ladders in the trunks under the ash places, F Deck to the stokehold galleries
for n,s,x,y,g,op,feet in ((2,'s',(33.7,35.3),(-162.7,-160.9),'P','a','p'),(3,'p',(-36.4,-34.6),(-102.1,-100.6),'G','s','sf'),(4,'s',(33.4,35.2),(-7.4,-6.),'G','s','p'),(6,'p',(-34.9,-33.1),(69.4,70.8),'G','s','s')):
    for lo,up_ in (('G','F'),('O','G')):
        S(f'fl_tr{n}_{up_.lower()}{lo.lower()}',lo,up_,'ladder','-x' if s=='p' else '+x',(*x,*y),None,op if up_=='F' else '',P5+' for the trunk; plate 322'+('' if g=='P' else ', where the ladder is drawn for No.2 only'),g,f'Upright ladder in the ash trunk of No.{n} boiler room, '+('port' if s=='p' else 'starboard')+'. Passes G Deck without a way out.'+(' The F and G Deck plates put the trunk up to 1.4 ft further outboard than the orlop plate does, so the recess in the stokehold gallery has to reach out to it.' if n==2 and lo=='O' else ''),use='ash place',vert=True,w=1.2,feet=feet,**(dict(top=dict(room=None,k='TRUNK')) if up_=='G' else dict(bottom=dict(room=None,k='TRUNK'))),**(dict(bottom=dict(room={2:2,3:4,4:5,6:6}[n],k='BOILERUPPER')) if lo=='O' else {}))
# ---------------------------------------------------------------- engine rooms
V7='plate 324 (section through the engine rooms)'
S('fl_en_1','F','E','ladder','-y',(-5.,-3.,-274.,-272.),None,'a',V7,use='engine room',casing=True,hole=False,zb=4.9,zt=8.5,steps=5,note='Five steps from the casing stair landing at E Deck to the upper platform, 3.6 ft below E.')
S('fl_en_2','G','F','ladder','-y',(-5.,-3.,-270.,-264.5),None,'a',V7,use='engine room',casing=True,hole=False,zb=4.3,zt=12.9,note='Between the engines, from the middle platform (12.2 ft below E) to the upper one.')
S('fl_en_3','O','G','ladder','-y',(-5.,-3.,-261.7,-253.9),None,'a',V7,use='engine room',casing=True,hole=False,zb=0.,zt=11.8,note='Between the engines, from the starting platform to the middle platform.')
S('fl_en_4a','T','O','ladder','-y',(-5.,-3.,-250.3,-241.8),None,'a',V7,use='engine room',casing=True,note='Engine room floor to the starting platform, after ladder.')
S('fl_en_4b','T','O','ladder','-y',(-5.,-3.,-234.,-225.6),None,'a',V7,use='engine room',casing=True,note='Engine room floor to the starting platform, forward ladder.')
S('fl_en_5','G','F','ladder','-y',(-25.,-23.,-270.1,-264.2),None,'a',V7,use='engine room',casing=True,hole=False,note='Outboard of the port engine, drawn dashed.')
S('fl_en_6','O','G','ladder','-y',(-25.,-23.,-260.8,-256.5),None,'a',V7,use='engine room',casing=True,hole=False,note='Outboard of the port engine, drawn dashed. No matching pair is drawn to starboard.')
for i,(lo,up_) in enumerate((('E','D'),('D','C'),('C','B'),('B','A'),('A','BOAT'))):
    a=i%2==0; S(f'fl_enx_{up_.lower()}{lo.lower()}',lo,up_,'ladder','-y' if a else '+y',(-9.2,-7.2,-213.5,-207.5) if a else (-7.,-5.,-213.5,-207.5),None,'a' if a else 'f',WIL+' q. 19891 to 19895, 19921','G','Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess.',use='engine room',casing=True,w=1.6)
for lo,up_ in (('E','D'),('D','C'),('C','B'),('B','A'),('A','BOAT')):
    S(f'fl_tux_{up_.lower()}{lo.lower()}',lo,up_,'ladder','-x',(-9.,-7.,-290.5,-289.),None,'s',WIL+' q. 19922; Ranger, British inquiry q. 4027 to 4033, 4109','G','Ladder in the turbine casing up the base of the fourth funnel to the Boat Deck. The evidence is plain that it existed; no plate draws it, so the corner is a best guess.',use='escape',casing=True,vert=True,w=1.25)
# ---------------------------------------------------------------- upright escapes at the bulkheads
def esc(tag,x,y,up,seq,op,src,note,last,B,ends={},feet=None):
    """B: the trunk as each plate draws it"""
    for i,(lo,up_) in enumerate(seq):
        e={k:v for k,v in dict(bottom=ends.get(lo),top=ends.get(up_)).items() if v}
        S(f'fl_{tag}_{up_.lower()}{lo.lower()}',lo,up_,'ladder',up,B.get(lo),B.get(up_),op if (lo,up_)==seq[-1] else '',src,'P' if B.get(lo) or B.get(up_) else 'S',(note+(last if (lo,up_)==seq[-1] else '')).strip(),use='escape',vert=True,w=1.4,box=(*x,*y),**(dict(feet=feet) if feet else {}),**e)
A4=[('T','O'),('O','G'),('G','F'),('F','E')]
R=lambda i,k: dict(room=i,k=k)
esc('bh6',(-7.4,-5.4),(108.5,110.5),'-y',A4,'p',P5+'; difference table (trunk 24 by 30 inches, 42 ft of ladder)','Closed trunk ahead of No.6 boiler room, from the lobby of the watertight door. ','Comes up in a closet with a door to Scotland Road.',dict(E=(-8.9,-5.,108.3,111.),F=(-9.,-6.5,108.1,110.),G=(-8.2,-5.6,108.3,110.2),O=(-11.5,-7.4,108.3,111.)),dict(T=R(64,'WTDOOR'),O=R(None,'TRUNK'),G=R(None,'TRUNK'),F=R(None,'TRUNK'),E=R(391,'LOCKER')))
esc('elec',(-9.9,-8.),(-395.1,-393.),'-y',A4,'p',P5+'; '+WIL+' q. 19923','Closed trunk from the after end of the electric engine room. ','The E Deck plate draws no box. By the evidence it reached E: just inside the lavatory wall, beside the after passage.',dict(T=(-10.,-7.4,-396.3,-393.7),O=(-9.6,-6.9,-395.,-391.9),G=(-9.7,-7.1,-395.,-392.8),F=(-11.,-8.7,-395.2,-392.6)),dict(T=R(4,'DYNAMOROOM'),O=R(None,'TRUNK'),G=R(None,'TRUNK'),F=R(None,'TRUNK'),E=R(9,'T-CORR')))
esc('tun',(-8.3,-6.4),(-450.1,-448.),'-y',A4,'p',P5+'; '+WIL+' q. 19924','Closed trunk from the shaft tunnel, entered through the port side of the tunnel. ','The E Deck plate draws no box. By the evidence it reached E, beside the after passage.',dict(T=(-7.8,-5.1,-451.4,-448.7),O=(-8.9,-5.8,-449.5,-446.4),G=(-10.2,-7.2,-450.2,-446.6),F=(-9.3,-7.1,-450.2,-447.6)),dict(T=R(11,'TUNNEL'),O=R(None,'TRUNK'),G=R(None,'TRUNK'),F=R(None,'TRUNK'),E=R(10,'T-CORR')),feet='s')
SC='; '+WIL+' q. 19925; Scott, British inquiry q. 5554 to 5587'
esc('tua',(-1.3,.9),(-508.8,-506.7),'-y',A4,'a',P5+SC,'Closed trunk from the after end of the shaft tunnel. The tank top plate draws the tunnel walls only as far as y -489, so the tunnel floor has to be carried on to the ladder. ','On E Deck a row of boxes runs aft from here to y -527, and the ladder must have moved aft inside them.',dict(T=(-4.5,5.5,-510.8,-508.4),O=(-2.5,5.5,-508.,-503.5),G=(-3.,1.5,-508.8,-504.5),F=(-2.2,1.4,-509.7,-505.)),dict(T=R(None,'SHAFT TUNNEL'),O=R(None,'TRUNK'),G=R(None,'TRUNK'),F=R(None,'TRUNK'),E=R(None,'TRUNK')))
esc('tub',(-1.,1.5),(-522.6,-520.5),'-y',[('E','D'),('D','C')],'a',P4+SC,'Upper part of the after tunnel escape, 14 ft further aft from E Deck up. ','Comes up in the steering gear house.',dict(E=(-1.2,3.5,-524.,-518.),D=(-2.5,1.9,-523.5,-518.8),C=(-2.,3.3,-523.,-520.)),dict(E=R(None,'TRUNK'),D=R(None,'TRUNK'),C=R(7,'STEERING')))
# ---------------------------------------------------------------- not settled
for lo,up_,b in (('E','D',(-1.7,1.7,278.2,281.9)),('F','E',(-1.7,1.7,278.2,281.9)),('G','F',(-1.7,1.7,279.4,282.4)),('O','G',(-1.7,1.7,280.4,283.4))):
    S(f'fl_bow_{up_.lower()}{lo.lower()}',lo,up_,'ladder','-y',(-1.2,1.2,b[2]+.4,b[3]-.6),None,'f',(P4 if lo=='E' else P45 if lo=='F' else P5)+' for the hatch','G','Bow stores ahead of the collision bulkhead: the same 3.4 ft square hatch is drawn against the bulkhead on D, E, F and G Decks. The ladder in it is not drawn, it is assumed.',use='hold',vert=True,w=1.4,sure=False)
S('fl_bag_go','O','G','crew','+y',(-19.6,-16.1,142.6,150.4),None,'f',BEV+' only: marked D on G Deck','S','Under the third class ladder, to the baggage on the orlop. The 1911 orlop plate shows no foot here. Not settled.',sure=False)

# ================================================================ working
def rooms_of(d):
    J=json.load(open(f'{PL}{d}.json')); e=f'{PL}edits/{d}.json'; E=json.load(open(e)) if os.path.exists(e) else {}; gone=set(E.get('remove',[])); drop={tuple(sorted(x)) for x in E.get('drop_doors',[])}
    R=[r for r in J['rooms'] if r['id'] not in gone]+E.get('add',[]); D=[q for q in J['doors'] if q['a'] not in gone and q['b'] not in gone and tuple(sorted((q['a'],q['b']))) not in drop]+E.get('doors',[])
    return R,D
PPF=6; X0,X1,Y0,Y1=-50.,50.,-600.,300.; W_,H_=int((X1-X0)*PPF),int((Y1-Y0)*PPF)
px=lambda P:np.round([[(x-X0)*PPF,(y-Y0)*PPF] for x,y in P]).astype(np.int32)
class Deck:
    def __init__(s,d):
        s.d=d; s.R,s.D=rooms_of(d); s.by={r['id']:r for r in s.R}; s.im=np.zeros((H_,W_),np.int32)
        for r in sorted(s.R,key=lambda r:-r.get('a',cv2.contourArea(px(r['p']).astype(np.float32)))):
            m=np.zeros((H_,W_),np.uint8); cv2.fillPoly(m,[px(r['p'])],1)
            for h in r.get('holes') or []: cv2.fillPoly(m,[px(h)],0)
            s.im[m>0]=r['id']+1
        m=(s.im>0).astype(np.uint8); k=np.ones((2*PPF+1,)*2,np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((8*PPF+1,)*2,np.uint8)); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); s.hull=np.zeros((H_,W_),np.uint8); cv2.fillPoly(s.hull,c,1); s.hull=cv2.dilate(s.hull,k)
    def at(s,x,y,skip=()):
        i,j=int((x-X0)*PPF),int((y-Y0)*PPF); v=int(s.im[j,i])-1 if 0<=j<H_ and 0<=i<W_ else -1
        return None if v<0 or v in skip else v
    def near(s,pts):
        """the room met first and most often along a set of probe points, nearest first"""
        for ring in pts:
            v=[s.at(*p) for p in ring]; v=[q for q in v if q is not None]
            if v: return max(set(v),key=v.count)
_D={}
def deck(d):
    if d not in _D: _D[d]=Deck(d)
    return _D[d]
def poly(b): x0,x1,y0,y1=b; return [[x0,y0],[x1,y0],[x1,y1],[x0,y1]]
def probe(box,u,end,lat=.25):
    """probe points beyond one end of a run: end +1 the top, -1 the foot"""
    x0,x1,y0,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2; hx,hy=(x1-x0)/2,(y1-y0)/2; n=(-u[1],u[0]); hw=abs(n[0])*hx+abs(n[1])*hy; hl=abs(u[0])*hx+abs(u[1])*hy
    return [[(cx+u[0]*end*(hl+d)+n[0]*hw*t,cy+u[1]*end*(hl+d)+n[1]*hw*t) for t in (0,-.5,.5)] for d in (.5,1.,1.6,2.3,3.)]
def side(box,s,d=1.):
    x0,x1,y0,y1=box; return {'a':((x0+x1)/2,y0-d),'f':((x0+x1)/2,y1+d),'p':(x0-d,(y0+y1)/2),'s':(x1+d,(y0+y1)/2)}[s]
# decks on which the stair stands in the open, with a rail and not walls round it (judged from the plates)
FREE={'fl_3f_cd_p':'D','fl_3f_cd_s':'D','fl_3f_de_s':'E D','fl_3f_ef_s':'F E','fl_3f_fg_s':'G','fl_3a_de_p':'E D','fl_3a_de_s':'D','fl_3a_ef_p':'E','fl_3a_fg_p':'G','fl_3b_ef_p':'E','fl_sq_fg':'G','fl_mail_go':'O G','fl_store_go':'O','fl_3m_cd':'D','fl_3m_de':'E D','fl_3m_ef':'F E','fl_3m_fg':'G F','fl_3p_ef':'E','fl_ash6':'F E','fl_ash4':'F E','fl_ash3':'F E','fl_ash2':'F E','fl_bag_go':'O'}
UP2={'+x':'s','-x':'p','+y':'f','-y':'a'}; BACK={'+x':'p','-x':'s','+y':'a','-y':'f'}; DV=dict(a=(0,-1),f=(0,1),p=(-1,0),s=(1,0))
def stand(f,e,D_,sides):
    """where a person stands before (foot) or after (head) the climb: just off the end of the run, in the room named for that end"""
    q=f['bottom' if e=='foot' else 'top']; k,rm=q['k'],q['room']; b=(f['x0'],f['x1'],f['y0'],f['y1']); c=f['c']; u=f['up']; r_=lambda p:[round(p[0],2),round(p[1],2)]
    if k=='LANDING': P=f['landing']['p']; return r_(np.array(P).mean(0))
    if rm is None and k in ('TRUNK','NO WAY OUT') and not (e=='head' and f['open'] and f['kind']!='spiral'): return r_((c[0]+u[0]*f['r']*.6,c[1]+u[1]*f['r']*.6)) if f['kind']=='spiral' else r_(c)
    if abs(u[0]) not in (0,1): s=1 if e=='head' else -1; B_=[((c[0]+u[0]*s*2.2,c[1]+u[1]*s*2.2),(u[0]*s,u[1]*s))]
    else: B_=[(side(b,s,0),DV[s]) for s in sides]
    for p,v in B_:
        for l in (0,-.8,.8,-1.5,1.5):
            for d in (1.3,1.1,.9,.7,1.6,2.,2.5,3.):
                z=(p[0]+v[0]*d-v[1]*l,p[1]+v[1]*d+v[0]*l)
                if rm is None or D_.at(*z)==rm: return r_(z)
    p,v=B_[0]; f.setdefault('off',[]).append(e); return r_((p[0]+v[0]*1.3,p[1]+v[1]*1.3))
def build():
    out=[]
    for f in L:
        f=dict(f); lo,hi=f['lo'],f['hi']; way=f['up']; fs=f.pop('feet',None); A,B=deck(f['lower']),deck(f['upper']); u=V[f['up']] if isinstance(f['up'],str) else tuple(f['up']); on=f.get('on')
        if f['kind']=='spiral':
            c,r=f['c'],f['r']; f['x0'],f['x1'],f['y0'],f['y1']=c[0]-r,c[0]+r,c[1]-r,c[1]+r; f['out']=[[round(c[0]+r*math.cos(i*math.pi/8),2),round(c[1]+r*math.sin(i*math.pi/8),2)] for i in range(16)]; f['w']=f.get('w',round(r-.35,2)); bb=(f['x0'],f['x1'],f['y0'],f['y1'])
            ft=f.pop('foot',f['open']); fs=ft; f.setdefault('bottom',A.near([[side(bb,s,d) for s in ft] for d in (.5,1.2,2.,3.)]) if ft else None); f.setdefault('top',B.near([[side(bb,f['open'][0],d)] for d in (.5,1.2,2.,3.)]) if f['open'] else None)
        else:
            box=f.get('box') or (tuple((a+b)/2 for a,b in zip(lo,hi)) if hi else lo); f['x0'],f['x1'],f['y0'],f['y1']=[round(v,2) for v in box]; f['out']=[[round(a,2),round(b,2)] for a,b in f.get('out') or poly(box)]
            wd=(box[1]-box[0]) if abs(u[1])>abs(u[0]) else (box[3]-box[2]); f['w']=f.get('w',round(wd-.4,2)); f['c']=[round((box[0]+box[1])/2,2),round((box[2]+box[3])/2,2)]; f['r']=None
            if f.get('vert'): b=[[side(box,{'+x':'p','-x':'s','+y':'a','-y':'f'}[f['up']],d)] for d in (.3,.8,1.5,2.5)]; t=[[side(box,f['open'][0] if f['open'] else 's',d)] for d in (.3,.8,1.5,2.5)]
            else: b=probe(lo or box,u,-1); t=probe(hi or box,u,1)
            if 'bottom' not in f: f['bottom']=A.near(b)
            if 'top' not in f: f['top']=None if on else B.near(t)
        if f.get('casing') and not f.get('vert') and f.get('hole',True) and f['kind']=='ladder':
            y0,y1=f['y0'],f['y1']; cx=(f['x0']+f['x1'])/2; s=1 if u[1]<0 else -1; y=y0 if s>0 else y1; top=y
            ok=lambda y:(lambda v:v is not None and ('CASING' in B.by[v]['k'] or 'UPPER' in B.by[v]['k']))(B.at(cx,y))
            while (y<y1 if s>0 else y>y0) and (ok(y) or abs(y-top)<.6): y+=.1*s
            y=min(max(y,y0),y1); a,b=sorted((top,y)); f['out']=[[f['x0'],round(a,2)],[f['x1'],round(a,2)],[f['x1'],round(b,2)],[f['x0'],round(b,2)]]
        for e,D_ in (('bottom',A),('top',B)):
            v=f[e]
            if not isinstance(v,dict): f[e]=dict(room=v,k=D_.by[v]['k'] if v in D_.by else None)
        if on: f['top']=dict(room=None,k=on.upper()+' DECK')
        if f.get('vert') and (f.get('casing') or f.get('use')=='ash place') and f['y1']-f['y0']<2.2:   # a grating is cut wide enough for a person
            m=(f['y0']+f['y1'])/2; f['out']=[[f['x0'],round(m-1.1,2)],[f['x1'],round(m-1.1,2)],[f['x1'],round(m+1.1,2)],[f['x0'],round(m+1.1,2)]]
        f['up']=[round(v,3) for v in u]; f['open']=list(f['open']); f.setdefault('named',False); f.setdefault('steps',None); f.setdefault('hole',True); f.setdefault('sure',True)
        f['foot']=stand(f,'foot',A,fs or (BACK[way] if isinstance(way,str) else '')); f['head']=stand(f,'head',B,f['open'] or 'a')
        f['rise']=round(Z[f['lower']]-Z[f['upper']],2); fr=f.get('use')=='outside' or f['kind']=='spiral' and f.get('use')=='firemen'; tr='TRUNK'; cs=f.get('casing') or f.get('use')=='hold'
        for e,q in (('enclosed_lower','bottom'),('enclosed_upper','top')): f[e]=f[q]['k']==tr if f[q]['k']==tr or f.get('use')=='firemen' and f['kind']=='spiral' else not(fr or cs or f[e[9:]] in FREE.get(f['id'],'').split())
        f['lo']=list(lo) if lo else None; f['hi']=list(hi) if hi else None; f.pop('box',None); out.append(f)
    return out
KEYS='id lower upper kind use x0 x1 y0 y1 out up w open foot head c r steps lanes rise zb zt vert casing hole on landing bottom top exit enclosed_lower enclosed_upper named claimed sure lo hi grade src note'.split()
def claims(F):
    """rooms other builders have taken: a flight whose middle lies inside one on both its decks is theirs to build"""
    import glob
    C=[]
    for q in sorted(glob.glob(PL+'rooms/*.json')):
        try: j=json.load(open(q)); C+=[(j['id'],c['deck'],np.array(p,np.float32)) for c in j.get('claim',[]) for p in c['p']]
        except Exception as e: print('unreadable claim',q,e)
    for f in F:
        m=((f['x0']+f['x1'])/2,(f['y0']+f['y1'])/2); s=[{i for i,d,p in C if d==f[e] and cv2.pointPolygonTest(p,m,False)>=0} for e in ('lower','upper')]
        if s[0]&s[1]: f['claimed']=sorted(s[0]&s[1])[0]
def write(F):
    J=[{k:f[k] for k in KEYS if k in f} for f in F]
    s='[\n'+',\n'.join(' '+json.dumps(j,ensure_ascii=False,separators=(',',':')) for j in J)+'\n]\n'; json.loads(s); t=PL+'flights.json'; open(t+'.tmp','w').write(s); os.replace(t+'.tmp',t); return t

# ================================================================ tests
PASS=('CORR','STAIR','OPEN','ENTRANCE','LOBBY','LANDING','CASING','PASS','PROM','WELL','BOATDECK','SCOTLAND','SPIRAL','HATCH','SQUASH','VOID','TRUNK','TUNNEL','UPPER','ROOM','LOCKER','STORE','PANTRY','ASH','STAFF','DECK','GALLEY','RECEPTION','LIGHTAIR')
def mask(P): m=np.zeros((H_,W_),np.uint8); cv2.fillPoly(m,[px(P)],1); return m
BLIND=('CASING','VENT','FAN','TRUNK','HATCH','VOID','LIFT','BUNKER','TANK','OPENING','LIGHT','PIPE','CHAIN','SPIRAL','STAIRWELL','UPPER','CARGO','STORE','LOCKER')
# ways through that the plates show and the traced plans leave out
JOINS=[('E',11,1),('E',11,2),('F',8,6),('G',38,6),('G',6,131),('G',131,20),('G',17,82),('G',17,87),('G',17,66),('G',15,59),
 ('BOAT','gal',0),*(('O',14,i) for i in (21,24,30,43,47,51,61)),('O',49,50),('O',11,58),('T',17,19),('T',11,36),('T',62,31),('D',1,4),('D',1,6),('T', 2, 3)]
def reach(F):
    """walk from the Boat Deck through doors and flights: rooms and decks that stay out of reach"""
    G={}
    def e(a,b): G.setdefault(a,set()).add(b); G.setdefault(b,set()).add(a)
    tag=lambda i: {'tua':'tu','tub':'tu'}.get(i.split('_')[1],i.split('_')[1])+(i[-2:] if i.startswith('fl_spi') else '')
    for d in ORDER:
        for q in deck(d).D: e((d,q['a']),(d,q['b']))
    for d,a,b in JOINS: e((d,a),(d,b))
    for f in F:
        n=[]
        for s,d in (('bottom',f['lower']),('top',f['upper'])):
            v=f[s]['room']; n.append((d,v) if v is not None else (d if f[s]['k'] not in ('FORECASTLE DECK','POOP DECK') else f[s]['k'],tag(f['id'])))
        e(*n)
        if f.get('exit'): e((f['exit']['deck'],f['exit']['room']),n[1] if f['exit']['deck']==f['upper'] else n[0])
    for nm,ds,b in BIG:
        pr=None
        for d in ds.split():
            D=deck(d); k=(d,'big '+nm)
            for q in [(x,y) for x in np.arange(b[0]-1.5,b[1]+1.6,1.) for y in np.arange(b[2]-1.5,b[3]+1.6,1.)]:
                v=D.at(*q)
                if v is not None and not any(s in D.by[v]['k'] for s in ('CASING','LIFT','VENT','FAN','TRUNK')) and D.by[v]['k'].split('-')[-1][:4] in ('ENTR','STAI','CORR','RECE','PROM','SMOK','DINI','SALO','CLAS','BOAT','LOBB'): e(k,(d,v))
            if pr: e(pr,k)
            pr=k
    seen={('BOAT',0)}; st=[('BOAT',0)]
    while st:
        for b in G.get(st.pop(),()):
            if b not in seen: seen.add(b); st.append(b)
    out={}
    for d in ORDER:
        D=deck(d); out[d]=[(r['k'],r['id'],round(r.get('a',0)),[round(v) for v in np.array(r['p']).mean(0)]) for r in D.R if (d,r['id']) not in seen and not any(s in r['k'] for s in BLIND)]
    return out,seen
def boxpts(b,k=.3): x0,x1,y0,y1=b; return [(x,y) for x in np.arange(x0+k,x1-k+.01,.4) for y in np.arange(y0+k,y1-k+.01,.4)] or [((x0+x1)/2,(y0+y1)/2)]
def tests(F):
    bad=[]; say=lambda f,s: bad.append((f['id'],s))
    for f in F:
        A,B=deck(f['lower']),deck(f['upper']); b=(f['x0'],f['x1'],f['y0'],f['y1']); out=f.get('hole') is False and f.get('use')=='outside'; m=mask(f['out'])
        # 1 inside the hull
        for e,D_ in (('lower',A),('upper',B)):
            if e=='upper' and out: continue
            h=D_.hull if D_.d!='T' else D_.hull|deck('O').hull; o=int(((m>0)&(h==0)).sum())/PPF**2
            if o>.5: say(f,f'{o:.1f} sq ft outside the hull on {f[e]}')
        # 2 rooms at the ends
        for e in ('bottom','top'):
            if f[e]['room'] is None and not f[e]['k']: say(f,f'no room at the {e}')
        for e in f.get('off',[]): say(f,f"the {e} does not stand in {f['bottom' if e=='foot' else 'top']}")
        # 3 run against rise
        if f['kind']!='spiral' and not f.get('vert'):
            run=(f['x1']-f['x0'])*abs(f['up'][0])+(f['y1']-f['y0'])*abs(f['up'][1]) if abs(f['up'][0]) in (0,1) else 4.8
            h=f['zt']-f['zb'] if 'zt' in f else f['rise']; lim=.3 if f['kind']=='ladder' or f.get('use')=='ash place' else .55 if f.get('use')=='seamen' else .7
            if run<lim*h: say(f,f'run {run:.1f} ft is short for a climb of {h:.1f} ft')
        # 4 the two plates against each other, centreline put right
        if f.get('lo') and f.get('hi'):
            a,c=CL.get(f['lower'],0),CL.get(f['upper'],0); d=max(abs((f['lo'][0]+f['lo'][1])/2-a-(f['hi'][0]+f['hi'][1])/2+c),0); g=abs((f['lo'][2]+f['lo'][3])/2-(f['hi'][2]+f['hi'][3])/2)
            if max(d,g)>1.5: say(f,f'plates disagree: {d:.1f} ft across, {g:.1f} ft along')
        # 5 cutting into rooms that are not passages or stairs
        if not out and not (f.get('vert') and f.get('use') in ('escape','ash place')):
            for e,D_ in (('lower',A),('upper',B)):
                P=[q for q in boxpts(b) if e=='lower' or cv2.pointPolygonTest(np.array(f['out'],np.float32),(float(q[0]),float(q[1])),False)>=0]; n={}
                for q in P:
                    v=D_.at(*q)
                    if v is not None and v!=f['bottom' if e=='lower' else 'top']['room'] and not any(s in D_.by[v]['k'] for s in PASS): n[v]=n.get(v,0)+1
                for v,c in n.items():
                    ar=c/len(P)*(b[1]-b[0])*(b[3]-b[2])
                    if ar>1.5: say(f,f"stands in {D_.by[v]['k']}:{v} on {f[e]}, {ar:.1f} sq ft")
    # 6 two flights in the same place, and openings where someone has to stand
    for i,f in enumerate(F):
        for g in F[i+1:]:
            if (f['lower'],f['upper'])==(g['lower'],g['upper']) and f.get('on')==g.get('on'):
                o=int((mask(f['out'])&mask(g['out'])).sum())/PPF**2
                if o>.4: say(f,f"overlaps {g['id']}, {o:.1f} sq ft")
    for f in F:
        for e,s,q in (('lower','foot','bottom'),('upper','head','top')):
            if f[q]['k'] in ('TRUNK','LANDING','NO WAY OUT') or f.get('zb') and e=='lower' or 'zt' in f and f['zt']<f['rise']-.1 and e=='upper': continue
            for g in F:
                if g is not f and g['upper']==f[e] and g.get('hole',True) and g.get('on')==(f.get('on') if e=='upper' else None) and cv2.pointPolygonTest(np.array(g['out'],np.float32),tuple(f[s]),False)>0: say(f,f"the {s} on {f[e]} stands over the opening of {g['id']}")
    return bad
# stairs other builders have: (name, decks, (x0,x1,y0,y1))
BIG=[('forward first class','BOAT A B C D E',(-14,14,-14,4)),('after first class','A B C',(-14,14,-262,-230)),('forward second class','BOAT A B C D E F',(-12,12,-358,-331)),('after second class','B C D E F G',(-12,12,-429,-398)),('third class dining','E F',(-13,13,-120,-88))]
def leftovers(F):
    """treads the automatic search found on the plates that no flight of the list explains"""
    S_=json.load(open(H+'/stairs.json')); o=[]
    for d,v in S_.items():
        for s in v:
            if 'ft' not in s: continue
            x0,x1,y0,y1=s['ft']; c=((x0+x1)/2,(y0+y1)/2)
            if any(d in q.split() and b[0]<c[0]<b[1] and b[2]<c[1]<b[3] for _,q,b in BIG): continue
            if not any(d in (f['lower'],f['upper']) and f['x0']-2.5<c[0]<f['x1']+2.5 and f['y0']-3.5<c[1]<f['y1']+3.5 for f in F): o.append((d,[round(q,1) for q in s['ft']],s['steps'],s['dir']))
    return o
NAMES=dict(BOAT='Boat Deck',A='A Deck',B='B Deck',C='C Deck',D='D Deck',E='E Deck',F='F Deck',G='G Deck',O='orlop',T='tank top')
WAY={(0,1):'forward',(0,-1):'aft',(1,0):'to starboard',(-1,0):'to port'}
SERIES=('br','tr','en','enx','tux','bh6','elec','tun','tua','tub')
def tables(F):
    """the tables of research/rooms/flights.md, put between its two marks; the text round them is written by hand"""
    md=ROOT+'/research/rooms/flights.md'
    if not os.path.exists(md): return
    n=lambda v:f'{v:.1f}'; sr=lambda f:f['id'].split('_')[1].rstrip('0123456789') if f['id'].startswith(('fl_br','fl_tr')) else f['id'].split('_')[1]; o=[]
    way=lambda f:WAY.get(tuple(round(v) for v in f['up'])) if abs(f['up'][0]) in (0,1) else 'forward and inboard'
    end=lambda q:q['k'].lower().replace('-',' ')+(f" {q['room']}" if q['room'] is not None else '')
    for lo,up in zip(ORDER[1:],ORDER):
        G=[f for f in F if f['lower']==lo and sr(f) not in SERIES]
        if not G: o+=[f"### {NAMES[lo].capitalize() if lo in 'OT' else NAMES[lo]} to {NAMES[up]}",'','Only the ladders in casings and trunks, below.','']; continue
        a=NAMES[lo]; b=NAMES[up]+(', forecastle and poop' if up=='B' else ''); o+=[f"### {a[0].upper()+a[1:]} to {b}",'','| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |','|---|---|---|---|---|---|---|---|---|']
        for f in G: o.append('| '+' | '.join([f"`{f['id']}`"+('' if f['sure'] else ' (not settled)'),f['kind'],f"{n(f['x0'])} to {n(f['x1'])}",f"{n(f['y0'])} to {n(f['y1'])}",('upright, wall '+way(f).replace('to ','') if f.get('vert') else 'turning' if f['kind']=='spiral' else way(f)),n(f['w']),end(f['bottom'])+', '+end(f['top']),f['grade'],f['note']])+' |')
        o.append('')
    I={f['id']:f for f in F}; cell=lambda f:'' if f is None else (f"{n((f['y0']+f['y1'])/2)}" if f.get('vert') else f"{n(f['y0'])} to {n(f['y1'])}, up {way(f)}")
    o+=['### Ladders in the boiler casings','','All on the port side of the casing. Upright ones stand at x -9.0 to -7.0 against the casing wall and one figure is given, the middle in y. Sloping ones are at x -9.4 to -7.2 (No.1: -6.7 to -4.5).','','| Boiler room | Tank top to orlop | Orlop to G | G to F | F to E | E to D | D to C | C to Boat Deck | Door to Scotland Road, y | Grade |','|---|---|---|---|---|---|---|---|---|---|']
    for k in range(1,7):
        g=lambda s:I.get(f'fl_br{k}_{s}'); two=lambda s:' and '.join(cell(q) for q in (g(s),g(s+'b')) if q); o.append(f"| {k} | {two('ot')} | {two('go')} | {cell(g('fg'))} | {cell(g('ef'))} | {cell(g('de'))} | {cell(g('cd'))} | {cell(g('bc'))} | {n(g('ef')['exit']['y'])} | {g('ef')['grade']} |")
    o+=['','### Other ladders in casings and trunks','','| Id | Decks | x | y | Goes up | Head comes out | Grade | What it is |','|---|---|---|---|---|---|---|---|']
    for s in SERIES[1:]:
        G=[f for f in F if sr(f)==s]
        G=sorted(G,key=lambda f:(f['id'].split('_')[1],-ORDER.index(f['lower'])))
        seen=[]
        for f in G:
            q=(f['id'].split('_')[1],f['x0'],f['y0'],bool(f.get('vert')))
            if f.get('vert') and seen and seen[-1][0]==q: seen[-1][1].append(f)
            else: seen.append((q,[f]))
        for _,L_ in seen:
            f,l=L_[0],L_[-1]; ids=', '.join(f"`{q['id']}`" for q in L_) if len(L_)<3 else f"`{f['id']}` to `{l['id'].split('_')[-1]}`"; o.append('| '+' | '.join([ids,f"{NAMES[f['lower']]} to {NAMES[l['upper']]}",f"{n(f['x0'])} to {n(f['x1'])}",f"{n(f['y0'])} to {n(f['y1'])}",'upright, wall '+way(f).replace('to ','') if f.get('vert') else way(f),end(l['top']),f['grade'],l['note']])+' |')
    T='\n'.join(o); s=open(md).read(); A,B='<!-- tables: written by research/plans/flights_check.py -->','<!-- end of tables -->'
    if A not in s or B not in s: print('no marks for the tables in',md); return
    open(md,'w').write(s[:s.index(A)+len(A)]+'\n\n'+T+'\n\n'+s[s.index(B):])
def draw(F,only=None):
    """blender/out/flights_<deck>.jpg: the traced plan in four strips, bow to the right. Red = opening of a flight coming up from below, blue = flight going up from this deck, orange = not certain, grey = staircase of another builder"""
    S_=6.4; W=225; hx=48; os.makedirs(ROOT+'/blender/out',exist_ok=True)
    for d in ORDER:
        if only and d not in only: continue
        D=deck(d); im=np.full((int(2*hx*S_)*4+30,int(W*S_),3),255,np.uint8); P=lambda x,y,k:(int((y+600-k*W)*S_),int((3-k)*2*hx*S_+(x+hx)*S_)+30)
        cv2.putText(im,f'{d} Deck: red = opening of a flight from the deck below, blue = flight going up from here, orange = not certain, grey = built by others, dots = where one stands before and after',(8,20),0,.5,(0,0,0),1,cv2.LINE_AA)
        if d=='B': cv2.putText(im,'(forecastle and poop are drawn here too)',(1160,20),0,.5,(0,0,0),1,cv2.LINE_AA)
        def pl(p,c,th,fill=None,name=None,arrow=None,below=False):
            p=np.array(p,float)
            for k in range(4):
                a,b=-600+k*W,-600+(k+1)*W
                if p[:,1].max()<a or p[:,1].min()>b: continue
                q=np.array([P(x,y,k) for x,y in p]); y0,y1=P(0,0,k)[1]-int(hx*S_),P(0,0,k)[1]+int(hx*S_); v=im[y0:y1]; q=q-[0,y0]
                if fill is not None: cv2.fillPoly(v,[q],fill)
                cv2.polylines(v,[q],True,c,th,cv2.LINE_AA)
                if arrow: s,e=[tuple(int(w) for w in np.array(P(*z,k))-[0,y0]) for z in arrow]; cv2.arrowedLine(v,s,e,c,1,cv2.LINE_AA,tipLength=.3)
                if name: cv2.putText(v,name,(int(q[:,0].min()),int(q[:,1].max())+10 if below else int(q[:,1].min())-2),0,.34,c,1,cv2.LINE_AA)
        for r in D.R:
            k=r['k']; pl(r['p'],(170,170,170),1,(225,240,250) if any(s in k for s in ('CORR','PASS','SCOTLAND','PROM','DECK','WELL','OPENSP','ENTRANCE')) else (238,238,238) if 'CASING' in k else (250,250,250))
        for nm,ds,b in BIG:
            if d in ds.split(): pl(poly(b),(150,150,150),2,None,nm)
        for f in F:
            for e,c in (('lower',(210,90,0)),('upper',(0,0,220))):
                if f[e]!=d: continue
                p=f['out'] if e=='upper' or f['kind']=='spiral' or abs(f['up'][0]) not in (0,1) else poly((f['x0'],f['x1'],f['y0'],f['y1'])); m=np.array(p).mean(0); h=(np.ptp(np.array(p)[:,0])*abs(f['up'][0])+np.ptp(np.array(p)[:,1])*abs(f['up'][1]))/2
                pl(p,c if f['sure'] else (0,150,255),2 if e=='upper' else 1,None,f['id'][3:],None if f.get('vert') else ((m[0]-f['up'][0]*h,m[1]-f['up'][1]*h),(m[0]+f['up'][0]*h,m[1]+f['up'][1]*h)),e=='lower')
        for f in F:
            for e,s,c in (('lower','foot',(210,90,0)),('upper','head',(0,0,220))):
                if f[e]!=d: continue
                x,y=f[s]; k=min(3,max(0,int((y+600)//W))); cv2.circle(im,P(x,y,k),3,c,-1,cv2.LINE_AA)
        cv2.imwrite(f'{ROOT}/blender/out/flights_{d}.jpg',im,[1,88])
if __name__=='__main__':
    F=build(); claims(F); bad=tests(F)
    if '-n' not in sys.argv: write(F); draw(F); tables(F)
    if '-v' in sys.argv:
        for f in F: print(f"{f['id']:16}{f['lower']:>2}-{f['upper']:5}{f['kind']:7}{str(f['up']):13} x {f['x0']:6.1f}..{f['x1']:6.1f} y {f['y0']:7.1f}..{f['y1']:7.1f} w {f['w']:4.1f} open {''.join(f['open']):5} foot {f['bottom']['k']}:{f['bottom']['room']}  top {f['top']['k']}:{f['top']['room']} {f.get('claimed','')}")
    print(len(F),'flights;',len(bad),'remarks'); [print(f'  {a:15}{b}') for a,b in bad]
    print('treads on the plates not explained:'); [print('  ',*q) for q in leftovers(F)]
    R_,seen=reach(F); print('rooms out of reach, by deck:'); [print(f'  {d}: {len(v)}  '+', '.join(f'{k}:{i} at {c}' for k,i,a,c in sorted(v,key=lambda q:-q[2])[:14])) for d,v in R_.items()]
