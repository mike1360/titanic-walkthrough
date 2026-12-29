"""Sets out the two machinery rooms of C Deck: the steering gear and the anchor windlass (pieces: furn_aft.py, sources: research/rooms/aft.md).
The machines have one place each, so they are put there by their ship coordinates and not fitted to walls. The rooms' outlines must be without the 'openings' that the tracing made of these same machines: research/rooms/aft_plan_edits.json."""
from deckrooms import rec,sizes,SZ
for n,w,d,h in(('steer_quadrant_stand',23.6,15.8,8.6),('steer_engine_stand',16.4,9.6,9.7),('steer_control_stand',33.8,24.9,8.72),('steer_sky_stand',11.8,5.5,3.1),('steer_sheave_stand',3.4,2.4,1.1),('capst_gear_stand',13.7,3.6,8.72),('capst_side_stand',10.5,7.3,8.72),('capst_drum_stand',4.4,6.7,4.),('aft_shaft_stand',4.,1.3,2.4),
    ('windlass_stand',19.2,13.5,8.72),('cable_gear_stand',7.2,7.2,8.72),('capst_wheel_stand',5.9,5.9,8.72),('cable_pipe_stand',2.6,7.2,8.72),('windlass_pipes_stand',44.,14.5,8.),('hawser_drum_stand',12.,18.5,8.72),('bollards_stand',6.3,2.5,3.25),('crane_post_stand',2.8,2.8,8.72),('thermotank_stand',4.,6.6,8.72),('aft_bulk_stand',36.2,.6,8.72)):
    if not dict.__contains__(SZ,n): sizes(n,w,d,h)
def lamps(f,L): f.r.lamps+=[(f.K['lamp'],x,y,0.) for x,y in L]   # between the beams, which cross the ship every three feet
SPARE=.35   # how far the engine that is not at work is drawn out of gear. Nobody wrote down which of the two it was in April 1912: starboard here is a guess
@rec
def steergear(f):
    a=f.add; Y=-549.   # the rudder's axis stands on the centre line
    a('steer_quadrant_stand',0,Y-2.9,0); a('steer_control_stand',0,Y+1.2,0); a('steer_engine_stand',-8.25,Y+10.35,0); a('steer_engine_stand',8.25,Y+10.35+SPARE,0,True)
    f.r.sky=[(x-5.9,-534.45,x+5.9,-528.95) for x in(-10.55,10.15)]   # openings in the ceiling: the cylinders stand up into the skylights of the poop
    for x in(-10.55,10.15): a('steer_sky_stand',x,-534.45,0,z=f.H)
    for s in(-1,1):
        a('capst_gear_stand',s*23.8,-532.2,s*90,s>0); a('capst_side_stand',s*11.,-559.9,0,s>0); a('steer_sheave_stand',s*23.6,-546.2,-s*90,s<0)
    a('capst_drum_stand',2.4,-558.1,90); a('aft_shaft_stand@52',-5.27,-558.75,0)
    lamps(f,[(0,-526.6)]+[(s*x,y) for s in(-1,1) for x,y in((15.,-526.6),(18.4,-541.6),(28.,-538.6),(6.,-544.6),(21.,-550.6),(5.5,-553.6),(23.,-562.6),(10.5,-565.6),(3.2,-571.6))])
@rec
def windlass(f):
    f.r.floor='aft_teak'; a=f.add; Y=258.   # after edge of the bed of the cross shaft
    a('windlass_stand',0,Y,0); a('hawser_drum_stand',0,Y+13.,0); a('capst_drum_stand',0,248.,0); a('aft_shaft_stand@80',.65,256.2,90)
    for s in(-1,1):
        a('cable_gear_stand',s*4.75,Y-2.55-3.6,0,s>0); a('capst_wheel_stand',s*8.1,Y+12.2-2.95,0,s>0); a('cable_pipe_stand',s*5.95,Y+.4,0,s<0); a('windlass_pipes_stand',0,Y-6.3,0,s<0); a('capst_gear_stand',s*8.58,241.4,0,s>0); a('bollards_stand',s*16.7,262.4,s*108.5)
    a('thermotank_stand',13.4,245.8,0); a('crane_post_stand',0,287.9,0); a('aft_bulk_stand',0,276.9,0)
    lamps(f,[(s*10.35,y) for s in(-1,1) for y in(200.,217.4,232.4)]+[(0,240.),(0,247.4),(0,256.4),(0,265.4),(0,274.4),(0,280.4)]+[(s*x,y) for s in(-1,1) for x,y in((9.5,247.9),(11.,259.4),(19.,256.4),(12.8,268.4),(8.6,275.),(8.8,283.4))])
