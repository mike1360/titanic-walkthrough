"""The old photographs a visitor can stand in: writes web/src/photos.js and the pictures in web/public/photos. photoset.py [web folder]
Each line: space, file, source picture, ship, caption, camera. A camera is either nine numbers in pixels of the source (focal length, middle x, y, turn, place),
or a dict with place, yaw, pitch, roll in degrees (yaw 0 = towards the bow, positive to port; roll positive = right side up), f and middle, for a source of width w."""
import os,sys,json,numpy as np,cv2
H=os.path.dirname(os.path.abspath(__file__)); WEB=sys.argv[1] if len(sys.argv)>1 else H+'/../web_next'; R=H+'/refs/'; R2=H+'/refs2/'; K=H+'/../keep/making/'
def turn(yaw,pitch,roll):
    y,p,r=np.radians([yaw,pitch,roll]); f=np.array([-np.sin(y)*np.cos(p),np.cos(y)*np.cos(p),np.sin(p)]); a=np.array([np.cos(y),np.sin(y),0]); u=np.cross(a,f); c,s=np.cos(r),np.sin(r)
    return cv2.Rodrigues(np.array([c*a+s*u,-(-s*a+c*u),f]))[0].ravel()
def cam(place,yaw,pitch,roll,f,cx,cy): return [f,cx,cy,*turn(yaw,pitch,roll),*place]
D=np.degrees
def P(w,v): k=w/min(2000,w); return [v[0]*k,v[1]*k,v[2]*k,*v[3:]]   # a camera as tools/photofit.mjs prints it, for the picture as the page shows it
def eul(f,yaw,pitch,roll,x,y,z,cx,cy): return cam((x,y,z),D(yaw),D(pitch),D(roll),f,cx,cy)
# Titanic's cooling room, solved again on 25 December (research/rooms/baths.md): focal length, middle of the picture, place and turn free, from 580 lines of the walls, 144 dots of the tiles, floor tiles, posts, beams and three couches.
# COOL_OLD is the camera before that. It was fitted to walls with posts 4.83 ft apart; the photograph has them 6.0 ft apart. The walls of the room were rebuilt to the new camera on 25 December, 11:00; COOL_OLD is kept only for the story.
COOL=cam((15.22,1.57,4.40),D(3.7170),D(-0.0440),D(0.0214),4422.9,1701.4,1246.6); COOL_OLD=cam((16.40,-1.88,4.30),D(3.804),D(-.031),D(.025),3539/2/np.tan(np.radians(25.7)),1769.5,1151)
# crop: the part of the print without its white border, in pixels of the file. near: how far from the eye the model begins, in feet, where the photographer stood behind something
EXTRA={'photos/stuart.jpg':dict(out=1),'photos/smoking_rau.jpg':dict(crop=(66,66,2930,2195)),'photos/pool_titanic.jpg':dict(near=3.0),
 'photos/palmp_loc.jpg':dict(crop=(57,50,1768,1446),near=4.5),'photos/palm_press.jpg':dict(crop=(15,11,1485,1053)),'photos/stair2f_lemere.jpg':dict(crop=(14,18,1262,1038)),'photos/afterstair_lemere_1920.jpg':dict(crop=(0,0,1920,1396))}
# Titanic's two café pictures were solved together on 25 December. The walls of the model fit both, but only if beams, wheels and lamps move: near edges of the beams at y -324.19+3k (built: -323.30+3k),
# starboard lamps -322.44+6k at x 39.86, port lamps -325.44+6k at x 31.30, so the two rows hang one wheel apart. Then windows are 8 to 10 px off, beams and lamps 2 to 6 of 2000, with the lens in the middle of the plate.
# blender/rooms/cafe.py has them there since 25 December 2026, so both true cameras are used. The March camera was fitted once more that day, with the middle of the picture free: the lens had been raised, which is why the posts at the right edge leaned (771 patches of walls and ceiling, median 5 of 2000 px). The other two are the makeshift ones for the café as it was built before.
CAFE_CEIL=True
SHOTS=[
 ('stairs','photoA.jpg',None,2121,1736,'Olympic','Olympic’s staircase from A Deck, photographed by William Rau in June 1911.',[1852.349,1060.192,762.212,1.42382,.28862,-.32364,8.78050,-30.84802,4.75738]),
 ('stairs','photoB.jpg',None,1385,1067,'Olympic','Olympic’s staircase from the other side, photographer unknown, before 1914.',[967.121,716.184,495.021,1.46291,-.27299,.27214,-7.73474,-27.50982,4.96934]),
 ('stairs2','photoA.jpg',None,2121,1736,'Olympic','Olympic’s staircase from A Deck, photographed by William Rau in June 1911.',[1856.181,1059.094,756.925,1.42101,.2885,-.32427,8.796,-27.49,4.752]),
 ('stairs2','photoB.jpg',None,1385,1067,'Olympic','Olympic’s staircase from the other side, photographer unknown, before 1914.',[967.891,716.418,494.067,1.46198,-.27304,.2724,-7.739,-24.122,4.969]),
 ('stairs2','photos/stairs_boat.jpg',K+'stairs2/photo_boat_deck_2040.jpg',2040,1583,'Olympic','Olympic’s Boat Deck hall, photographed by William Rau in June 1911.',[1633.171,1070.338,906.177,1.49489,-.71144,.693,-17.37,-25.221,15.016]),
 ('reading','photos/reading_rau.jpg',None,2000,1558,'Olympic','Olympic’s reading and writing room, looking aft to the fireplace. William H. Rau, June 1911.',[1409.797,1000,779,1.00997,-1.51208,1.51197,-28.10902,-83.6013,5.27951]),
 ('reading','photos/reading_oly.jpg',None,1330,1100,'Olympic','Olympic’s reading and writing room from the door, 1911. The photographer is not known.',[1074.276,663.265,609.050,.77125,1.77623,-1.69117,.64637,-81.59385,5.18945]),
 ('prom','photos/prom_port.jpg',K+'prom/01_source_browne_titanic_port_side_1912.jpg',3000,2234,'Titanic','A Deck on Titanic herself, port side, looking aft. Francis Browne, 11 April 1912.',[4755,1500,1117,.130423,2.185606,-2.145828,-38.78,-90.34,4.29]),
 ('gym','photos/gym_titanic.jpg',K+'gym/01_source_titanic_welch_march_1912.jpg',1900,1453,'Titanic','Titanic’s own gymnasium, photographed by Robert Welch in March 1912.',cam((13.01,-4.92,5.07),D(2.600),D(-.0164),-1.13,1329.9,950+51.6,726.5+39.5)),
 ('gym','photos/gym_rau.jpg',R2+'g_gym_full.jpg',1960,1500,'Olympic','Olympic’s gymnasium, photographed by William Rau in June 1911.',cam((12.42,-3.66,4.95),D(2.8165),D(.0165),.97,1469.,980-17.2,750-27.3)),
 ('lounge','photos/lounge_welch.jpg',R2+'g_lounge_full.jpg',4903,3696,'Olympic','Olympic’s lounge, looking aft. Photographed by Robert Welch in 1911.',cam((-18.057,54.231,4.972),D(-2.79487),D(-.00268),0,3535.42,2451.5,1848)),
 ('recep','photos/recep_rau.jpg',R2+'d_recep2.jpg',1920,1403,'Olympic','Olympic’s reception room, photographed by William Rau in June 1911.',[1534.142,948.650,664.910,1.15861,1.22114,-1.25992,42.69747,-15.45931,5.27802]),
 ('afterstair','photos/after_welch.jpg',R+'aft_welch.jpg',3800,2866,'Olympic','Olympic’s after staircase from A Deck, photographed by Robert Welch in 1911.',cam((-11.388,-246.468,4.781),-65.07,0,0,2852,.4672*3800,.4452*2866)),
 ('baths','photos/cooling_titanic.jpg',K+'photos/cooling_titanic_sfa022806845.jpg',3539,2302,'Titanic','Titanic’s own cooling room in the Turkish baths, 1912. The photographer is not known to us.',COOL),
 ('baths','photos/pool_titanic.jpg',K+'photos/titanic_sfa022806878.jpg',3511,2327,'Titanic','The swimming bath, still empty. Usually captioned as Titanic’s own; some writers think it is Olympic’s.',cam((33.297,12.164,4.428),D(-.004),D(-.089),D(.02),1482.5*3511/1100,3511/2,2327/2)),
 ('restaurant','photos/restaurant_h1840.jpg',K+'photos/restaurant_welch_h1840.jpg',4921,3672,'Olympic','Olympic’s restaurant after it was enlarged in the winter of 1912 to 1913. Robert Welch.',P(4921,[1376.99326,1063.84013,703.38153,1.49757,-.60512,.60144,-41.05161,-330.19377,5.26774])),
 ('restaurant','photos/restaurant_h1575.jpg',K+'photos/restaurant_welch_h1575.jpg',4903,3696,'Olympic','Olympic’s first, smaller restaurant with its buffet. Robert Welch, May 1911.',P(4903,[1467.65102,930.09236,703.66216,1.54429,-.21458,.24145,-18.42128,-333.62242,5.0363])),
 ('smoking','photos/smoking_rau.jpg',K+'photos/smoking_rau.jpg',8000,6039,'Olympic','Olympic’s first class smoking room, photographed by William Rau in June 1911.',P(8000,[1587.0185,887.10481,651.7934,.52314,-1.89715,1.94163,-27.20174,-262.75237,5.78457])),
 ('smoking','photos/smoking_h1548.jpg',K+'photos/smoking_welch_h1548.jpg',1900,1432,'Olympic','The fireplace in Olympic’s first class smoking room. Robert Welch, 1911.',P(1900,[1383.67605,1129.75424,744.43406,.52187,1.91087,-1.93941,20.6429,-279.66939,5.82912])),
 ('smoke2','photos/smoke2_g10778.jpg',K+'photos/smoke2_lemere_g10778.jpg',3800,3156,'Olympic','Olympic’s second class smoking room, photographed by Bedford Lemere in 1911.',P(3800,[1470.47361,1012.51143,798.1906,1.11647,1.30773,-1.31087,29.933,-367.15384,4.83521])),
 ('smoke2','photos/smoke2_h1502.jpg',K+'photos/smoke2_welch_h1502.jpg',6000,4535,'Olympic','The same room from the opposite corner. Robert Welch, 1911.',P(6000,[1443.03928,968.72762,659.23314,1.41603,-.61049,.67387,-29.47626,-384.57962,4.959])),
 ('dining2','photos/dining2_lemere.jpg',K+'photos/dining2_lemere.jpg',1242,1024,'Olympic','Olympic’s second class dining saloon, photographed by Bedford Lemere.',[806.9,610.2,427.8,.325,1.980,-2.045,36.955,-332.478,5.079]),
 ('restrecep','photos/after_boy.jpg',K+'afterstair/01_source_welch_bronze_boy_1911.jpg',1145,738,'Olympic','The bronze boy at the foot of Olympic’s after staircase, B Deck. Robert Welch, May 1911. The drawing made for Titanic gives him a round carved stand.',cam((-5.232,-255.408,4.531),D(.8878)-90,-.226,-.484,1033.46,574.8,474.66)),
 ('dining3','photos/dining3_lemere.jpg',K+'dining3/01_source_photograph_olympic.jpg',1920,1580,'Olympic','Olympic’s third class dining saloon, photographed by Bedford Lemere in 1911.',cam((22.54,-112.18,5.165),-2.1,0,0,1366,960,711.5)),
 ('stair2f','photos/lift2_byron.jpg',K+'photos/lift2_byron.jpg',800,549,'Olympic','The second class lift and staircase on Olympic, C Deck. Byron Company, about 1911.',P(800,[539.27432,369.33383,202.25755,1.36739,.55805,-.68675,12.36731,-356.65117,-22.8582])),
 ('restrecep','photos/reception_drawing.jpg',K+'photos/reception_drawing_g10671.jpg',3840,2331,'Titanic','A drawing, not a photograph: the reception room planned for Titanic’s restaurant, March 1912.',cam((-21.48,-247.81,4.86),-126.6,0,0,1545.5,2127,1059)),
 ('saloon','photos/saloon_underwood.jpg',R2+'d_dining.jpg',1920,1559,'Olympic','Olympic’s first class dining saloon, about 1911. Underwood & Underwood.',P(1920,[1264.55056,877.22523,774.83603,1.57521,-.27876,.27166,-9.56248,29.63617,4.97356])),
 ('reading','photos/reading_welch.jpg',K+'photos/reading_welch_page.jpg',1900,1446,'Olympic','Olympic’s reading and writing room, looking forward. Robert Welch, 1911.',P(1900,[1508.52939,1164.46039,727.11505,1.58086,-.24369,.28972,-24.71301,-100.04649,4.50593])),
 ('deckB2','photos/b51_titanic.jpg',K+'staterooms/01_source_b51_titanic_march_1912.jpg',1466,1022,'Titanic','Titanic’s own sitting room B-51, March 1912. The photographer is not known to us.',cam((17.862,-44.500,5.408),-25.310,-5.960,0.060,1777.9,733.0,510.6)),
 ('boatdeck','photos/deck_smith.jpg',R2+'c_mcelroy.jpg',1667,1212,'Titanic','Captain Edward Smith and Purser Hugh McElroy beside the officers’ house, 11 April 1912.','smith'),
 ('boatdeck','photos/deck_port.jpg',R2+'c_2ndboat.jpg',1280,816,'Titanic','The after end of Titanic’s Boat Deck, port side, for second class. Thomas Barker, 11 April 1912.',[1554.465,618.7696,404.1743,1.595272,-0.07699,0.030483,-29.907968,-374.0622,6.054196]),   # this one and the next were solved together: what stands alike on both sides of the ship (davits, wheels, boats, funnels) was common to both. 58 places, 2.4 px off on average, 9.5 at worst; see research/rooms/boatdeck2.md
 ('boatdeck','photos/deck_starboard.jpg',R2+'c_boatdeck.jpg',1280,887,'Titanic','The same part of Titanic’s Boat Deck on the starboard side. Thomas Barker, 11 April 1912.',[1627.499,572.699,448.3574,1.553944,0.062064,-0.091753,28.058607,-374.151959,5.156445]),
 ('boatdeck','photos/prom_top.jpg',K+'prom/01_source_browne_titanic_boy_with_top_1912.jpg',3000,2254,'Titanic','The after end of A Deck on Titanic: a boy spins his top. Francis Browne, 11 April 1912.',[3775.6,1500,1127,1.285313,-1.179784,1.134723,-16.13,-376.18,-6.3]),   # he stood 2 ft aft of the promenade's end, on the open deck
 ('cafe','photos/cafe_h1733.jpg',K+'photos/cafe_h1733_welch_march_1912.jpg',2000,1515,'Titanic','Titanic’s own Café Parisien, photographed by Robert Welch in March 1912, before the runner, the cushions and most of the plants were in.',[1457.44,1003.64,695.83,1.54644,0.29015,-0.28363,42.369,-333.659,5.054] if CAFE_CEIL else [1487.4,1550.44,728.13,1.58883,0.022,0.02617,42.685,-336.693,5.442]),   # built: windows 6 px off, forward wall 13, beams at the girder 41 of 2000
 ('cafe','photos/cafe_iln.jpg',K+'photos/cafe_iln_4_may_1912.jpg',1280,930,'Titanic','Titanic’s Café Parisien, finished. The Illustrated London News, 4 May 1912.',[1725.15,640,465,1.58553,0.16798,-0.22273,42.747,-334.91,5.02] if CAFE_CEIL else [1731.91,640,465,1.59289,0.18141,-0.20358,42.933,-335.614,5.42]),   # built: windows 13 px off, starboard lamps 8, beams 95 of 2000
 ('palmp','photos/palmp_rau.jpg',K+'palm/01_source_rau_port_verandah_1911.jpg',1280,979,'Olympic','Olympic’s verandah and palm court on the port side, photographed by William Rau in June 1911.',[936,642,443,1.53816,-0.32134,0.2993,-27.89,-353.22,5.19]),
 ('palmp','photos/palmp_loc.jpg',K+'palmp/01_source_loc_ds11022.jpg',1800,1488,'Olympic or Titanic','The verandah and palm court on the port side. The Library of Congress keeps this picture as Titanic’s, but which of the two ships it shows is not settled.',[1337.87,937.44,855.88,1.58044,0.07449,-0.09497,-19.11,-362.25,5.37]),
 ('palm','photos/palm_press.jpg',K+'photos/palm_press_april_1912_straightened.jpg',1500,1064,'Olympic or Titanic','The verandah and palm court on the starboard side. A press photograph of April 1912; whether it shows Titanic or Olympic is not settled.',[2004.7,746,532,1.59621,0.40112,-0.3788,29.46,-355.71,4.89]),   # the bent edges of the print (pincushion, k1 .09) were straightened first
 ('general3','photos/general3_lemere.jpg',K+'general3/01_source_photograph_olympic.jpg',1192,984,'Olympic','Olympic’s third class general room, photographed by Bedford Lemere in 1911.',[825.08, 586.28, 438.26, 0.42174, 1.97169, -2.00664, 33.286, -493.721, 4.956]),
 ('smoke3','photos/smoke3_lemere.jpg',K+'smoke3/01_source_photograph_olympic.jpg',1245,1024,'Olympic','Olympic’s third class smoking room, photographed by Bedford Lemere in 1911.',[820.46, 618.99, 481.58, 0.42116, -2.01492, 1.98411, -31.205, -492.798, 4.845]),
 ('stair3','photos/stair3_lemere.jpg',K+'stair3/01_source_photograph_olympic.jpg',1226,1024,'Olympic','Olympic’s third class entrance on C Deck, photographed by Bedford Lemere in 1911.',[813.82, 606.97, 482.11, 0.48594, 1.92042, -1.94312, 11.713, -471.252, -22.405]),
 ('boatdeck','photos/deck_gymnasium.jpg',R2+'c_gym_deck.jpg',1190,900,'Titanic','Beside Titanic’s gymnasium on the Boat Deck. Francis Browne, 11 April 1912. The man is usually said to be the writer Jacques Futrelle, sometimes Percival White; neither is proven.',[1800.03,595,450,1.52941,0.16692,-0.17367,40.292,-85.135,4.064]),
 ('stair2f','photos/stair2f_lemere.jpg',K+'photos/stair2f_g10776_olympic.jpg',1280,1072,'Olympic','Olympic’s second class entrance on B Deck, photographed by Bedford Lemere. The museum dates the picture 1914.',[906.12, 621.1, 626.12, 1.14086, 1.30067, -1.30436, 22.854, -349.179, -13.666]),
 ('afterstair','photos/afterstair_lemere_1920.jpg',K+'afterstair/01_source_lemere_olympic_1920.jpg',1920,1414,'Olympic','Olympic’s after staircase about 1920, photographed by Bedford Lemere. The carpet, the seats and the floor are later than 1912.',[1419.75,1003.11,699.81,1.55927,0.66398,-0.63102,19.864,-259.646,5.118]),
 ('boatdeck','photos/stuart.jpg',K+'boatdeck/20_source_stuart_10_april_1912.jpg',3840,2824,'Titanic','Titanic leaves Southampton, 10 April 1912, about noon. Photographed by F. G. O. Stuart.',[7932.85,2539.73,768.36,.49689,1.72316,-1.98812,435.57,807.25,-48.28]),   # solved along her side, rail, windows and funnels (research/plans/stuart.py); shown with the curve of the decks
]
SMITH=[1901.125,831.9167,302.9607,1.50735,0.435889,-0.456583,33.89866,45.509636,5.27651]   # solved on the corrected house from 60 places on its wall: six windows, both laps of the plating, the foot of the wall. 4.3 px off on average (of 1667). The print is cut from a taller picture, so the middle of the lens lies 300 px above its middle
def main():
    os.makedirs(WEB+'/public/photos',exist_ok=True); by={}
    for sp,f,src,w,h,ship,c,v in SHOTS:
        if v=='smith': v=SMITH
        W=w
        if src:
            i=cv2.imread(src); assert i is not None,src; q=EXTRA.get(f,{}).get('crop')
            if q: r=w/i.shape[1]; v=[v[0],v[1]-q[0]*r,v[2]-q[1]*r,*v[3:]]; w,h=(q[2]-q[0])*r,(q[3]-q[1])*r; i=i[q[1]:q[3],q[0]:q[2]]
            W=min(2000,i.shape[1]); hh=round(W*i.shape[0]/i.shape[1]); t=WEB+'/public/'+f
            if q or not os.path.exists(t) or os.path.getmtime(t)<os.path.getmtime(src): cv2.imwrite(t,cv2.resize(i,(W,hh),interpolation=cv2.INTER_AREA) if W<i.shape[1] else i,[1,87])
            assert abs(hh-h*W/w)<3,(f,hh,h*W/w); h=hh
        k=W/w; v=[round(x*k,3) for x in v[:3]]+[round(float(x),5) for x in v[3:]]
        by.setdefault(sp,[]).append(f"  {{ f: '{f}', w: {W}, h: {h}, ship: '{ship}', c: '{c}', cam: {json.dumps(v)}{', near: %g'%EXTRA[f]['near'] if 'near' in EXTRA.get(f,{}) else ''}{', out: 1' if 'out' in EXTRA.get(f,{}) else ''} }}")
    s="""// Old photographs, and the spot each was taken from. The visitor stands there and fades between the picture and the model. Written by research/photoset.py, change it there.
// cam: focal length, middle of the picture (x, y), rotation vector (3) and place (3), found from points known in the room. In pixels of a picture w by h, and in the frame of the space.
// near: the model begins this many feet from the eye (the photographer stood behind a door post or outside the room).
// out: taken from outside the ship, so the decks are shown with their curve.
// ship: whose room the picture shows. pic: the picture on a card that is the same photograph: that card gets a button that leads here.
const PHOTOS = {\n"""+',\n'.join(f' {k}: [\n'+',\n'.join(v)+']' for k,v in by.items())+"\n}\nexport const shots = id => PHOTOS[id] || []\n"
    open(WEB+'/src/photos.js','w').write(s); print({k:len(v) for k,v in by.items()})
if __name__=='__main__': main()
