# boatdeck2_takeover.py [folder of the page, default web_next beside this project] : changes the page code so that the new Boat Deck can take the place of the old one.
# It works on a copy first and only writes when every place was found exactly once; the old files are kept in <page>/src_before_boatdeck2.
import os,re,sys,shutil,tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); W=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else HERE+'/../../web_next'); T=tempfile.mkdtemp(); shutil.copytree(W+'/src',T+'/src')
def ed(f,*L):
    p=T+'/src/'+f; s=open(p).read()
    for a,b in L:
        n=s.count(a); assert n==1,(f,n,a[:100]); s=s.replace(a,b)
    open(p,'w').write(s)
ed('climbs.js',
 ("// Head of a ladder can lead","// The Boat Deck of December 2026 follows Titanic's own plan: rooms/boatdeck.py\n// Head of a ladder can lead"),
 ("const mastY = z => 181 - 13 * (z + 27.5) / 171.5 + 1.5 - 1.05 * (z + 27.5) / 171.5 + 1.72","const mastY = z => 199 - .185 * (z + 18.5) - .45   // inside the foremast, facing the rungs"),
 ("    ...both(['Climb to the officers’ house roof', 'Climb down to the Boat Deck'], 'house', [[25.3, 47.8, 0], [24.8, 47.8, .5], [24.8, 47.8, 9.8], [23, 47.4, 10.1], [21, 45.6, 9.5]]),\n    { id: 'compass', name: ['Climb to the compass platform', 'Climb down from the platform'], p: [[8.4, -113.6, 3.1], [7.6, -113.6, 3.6], [6.5, -113.6, 14], [5, -113.4, 14.2], [3.4, -112.2, 14]] },\n    ...both(['Climb to the bridge wing', 'Climb down to A Deck'], 'wing', [[38, 115.3, -9.5], [38, 114.6, -9], [38, 114.6, 4.4], [38, 112.8, 5], [38, 110.4, 0]]),\n    ...both(['Climb the crew ladder to A Deck', 'Climb down to the forward well deck'], 'fore', [[36, 130.2, -27.5], [36, 129.3, -27], [36, 129.3, -9.4], [36, 127.6, -9.1], [36, 125.4, -9.5]]),\n    ...both(['Climb to A Deck', 'Climb down to the after well deck'], 'aft', [[30, -431.8, -27.5], [30, -430.8, -27], [30, -430.8, -9.4], [30, -429, -9.1], [30, -426.8, -9.5]]),\n    { id: 'dock', name: ['Climb to the docking bridge', 'Climb down to the poop deck'], p: [[-22, -513.2, -18.5], [-22, -514.2, -18], [-22, -514.2, -8.3], [-22, -515.9, -8], [-22, -517.8, -8.4]] },\n    { id: 'nest', name: ['Climb to the crow’s nest', 'Climb down to the well deck'], p: [[3.2, 182.4, -27.5], [1, 183.6, -27.2], [0, mastY(-26), -26], [0, mastY(20), 20], [0, 179.7, 21.9]] }],",
  "    ...[[1, 47.8], [-1, 50.85]].map(([s, y]) => ({ id: s > 0 ? 'houses' : 'housep', name: ['Climb to the officers’ house roof', 'Climb down to the Boat Deck'], p: [[25.3 * s, y, 0], [24.8 * s, y, .5], [24.8 * s, y, 9.8], [23 * s, y - .4, 10.1], [20.6 * s, y - 2.2, 9.5]] })),\n    ...[[30.5, 's'], [-30, 'p']].map(([x, k]) => ({ id: 'crew' + k, name: ['Climb the crew ladder to the Boat Deck', 'Climb down to A Deck'], p: [[x, -378.7, -9.5], [x, -377.5, -9], [x, -374.8, .3], [x, -373.5, .4], [x, -371.8, 0]] })),\n    ...[[22.15, 's'], [-21.75, 'p']].map(([x, k]) => ({ id: 'aft' + k, name: ['Climb the crew ladder to A Deck', 'Climb down to B Deck'], p: [[x, -402.7, -18.5], [x, -401.5, -18], [x, -399, -9.2], [x, -397.7, -9.1], [x, -396, -9.5]] })),\n    { id: 'dock', name: ['Climb to the docking bridge', 'Climb down to the poop deck'], p: [[0, -548, -18.5], [0, -546.6, -18], [0, -542.4, -9.4], [0, -541.1, -9.2], [0, -539.4, -9.7]] },\n    { id: 'nest', name: ['Climb inside the mast to the crow’s nest', 'Climb down to the forecastle deck'], p: [[3.4, 199.6, -18.5], [1.3, 199, -18.1], [0, mastY(-17), -17], [0, mastY(20), 20], [0, 194.2, 21.2]] }],"),
 ("arrive: [-14.6, -46, 0, 1.0, .12] },\n","arrive: [-14.6, -44.9, 0, 1.0, .12] },\n"),("arrive: [-14.6, -46, 0, 1.0, .12] }],","arrive: [-14.6, -44.9, 0, 1.0, .12] }],"),
 ("(Math.abs(y - 75) < 12 && Math.abs(x) < 54 && z > 3)","(Math.abs(y - 84.6) < 12.6 && Math.abs(x) < 54.3 && z > 3)"))
ed('main.js',("{ w1: [0, 92.3], w2: [0, 111] }","{ w1: [0, 101.2], w2: [0, 117.4] }"),
 ("$('#steer').blur(); if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 111, 0, 0, .02])","$('#steer').blur(); if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 117.4, 0, 0, .02])"),
 ("bridge: async () => { if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 111, 0, 0, .02])","bridge: async () => { if (sp?.id !== 'boatdeck') await enter('boatdeck', [0, 117.4, 0, 0, .02])"))
ed('night.js',("v3(0, 176, 62)","v3(0, 192.2, 31.8)"),("v3(0, 116.2, 4.6)","v3(0, 123.25, 4)"))
def place(L,texts=()):
    """new places of cards in the entry 'boatdeck'"""
    p=T+'/src/spaces.js'; s=open(p).read(); i=s.index("{ id: 'boatdeck', org"); j=s.index("\n  { id: ",i+10); t=s[i:j]
    for id_,at,fr,look in L:
        n,k=re.subn(r"(\{ id: '"+id_+r"', name: '(?:[^'\\]|\\.)*', at: )\[[^\]]*\](, from: )\[[^\]]*\](, look: )?(\[[^\]]*\])?",lambda m:m[1]+at+m[2]+fr+((', look: '+look) if look else (m[3] or '')+(m[4] or '')),t); assert k==1,(id_,k); t=n
    for a,b in texts: assert t.count(a)==1,(t.count(a),a[:80]); t=t.replace(a,b)
    open(p,'w').write(s[:i]+t+s[j:])
place([
 ('d-boats','[37.8, -19, 5]','[31.4, -27.6, 0]',None),
 ('d-davit','[37.7, -2.9, 6.2]','[33.2, -4.6, 0]','[39.8, -2.3, 7]'),
 ('d-name','[-37.8, -9.4, 4.7]','[-32.4, -9, 0]',None),
 ('d-cutter','[45.2, 80.3, 5]','[28.5, 79, 0]','[48, 82, 5]'),
 ('d-collapse','[32.8, 76.5, 2.9]','[27.4, 71.5, 0]','[34, 78, 1.6]'),
 ('d-gym','[28.4, -53.2, 5.2]','[33.4, -49, 0]',None),
 ('d-chairs','[-20.8, -334.2, 3.5]','[-19.2, -339.2, 0]','[-21.2, -332.6, 2.2]'),
 ('d-second','[10.6, -349.4, 6.2]','[16.8, -356, 0]','[12, -348.6, 5.4]'),
 ('d-officers','[23.2, 28, 6]','[29.6, 19.6, 0]','[22.9, 34, 5]'),
 ('d-bridge','[3.7, 123.4, 5.2]','[2.4, 117, 0]','[3.6, 126, 5]'),
 ('d-telegraph','[11.4, 120.8, 4.9]','[8.9, 117.4, 0]','[11.4, 121.2, 3.8]'),
 ('d-lever','[-3.75, 109.8, 3.9]','[-2.6, 113.2, 0]','[-3.75, 109.2, 3.2]'),
 ('d-wheel','[0, 104.2, 4.7]','[1.4, 100.2, 0]','[0, 107, 4.4]'),
 ('d-handling','[0, 120.7, 4.9]','[1.6, 116.7, 0]','[0, 124, 4.4]'),
 ('d-ice','[-6.2, 123.2, 5.4]','[-5.8, 118, 0]','[-6.2, 127, 5.2]'),
 ('d-course','[1.95, 108.3, 7.4]','[2.6, 102.6, 0]','[1.4, 108.8, 7.6]'),
 ('d-phones','[2.7, 96.2, 5.7]','[2.4, 100, 0]','[2.7, 95.4, 5.3]'),
 ('d-bow','[17, 122.6, 5.2]','[17, 119.8, 0]','[2, 199, -4]'),
 ('d-nest','[1.5, 194.9, 25.3]','[0, 193.9, 21.2]','[1.9, 198, 25]'),
 ('d-docking','[-2.6, -536, -5]','[-3.2, -540, -9.7]','[-1, -534.4, -6.2]')],
 [("The outline is on the plan and the steps are in photographs. The plan also shows gentle curves along the edge, which are straightened here.","The outline, with its gentle curves along the edge, is on the plan. The steps are in photographs."),
  ("The house is on the plan, and the windows follow the photograph. Their exact spacing is estimated.","The 1911 plan shows Olympic’s house, which was different. This one follows a modern plan of Titanic herself, window by window, and we checked it against the photograph. Go in by the door in the side of the house."),
  ("The outline is on the 1911 plan. The windows, wheel, compass and five telegraphs are in written descriptions.","The outline, the number of windows and the cabs at the ends follow a modern plan of Titanic. The wheel, compass and five telegraphs are in written descriptions."),
  ("The plan shows Olympic’s curved front. Titanic’s is described as flat, and that is what we built.","The 1911 plan shows Olympic’s curved front. Titanic’s is described as flat, and built of wood to keep iron away from the compass."),
  ("The rungs you climbed are ours, put on the outside of the mast because the inside is not modelled.","The way into the mast was one deck further down, in the crew’s quarters. We let you start from the forecastle deck, straight through the side of the mast."),
  ("The bridge above the poop is described in the inquiry report. Its ladder and fittings are placed by eye.","The bridge above the poop is described in the inquiry report, and its ladder is on the 1911 plan. The telegraphs, the wheel and the lifebuoys stand where a photograph of 11 April 1912 shows them.")])
ed('spaces.js',
 ("{ at: [28.3, -30.6, 4], from: [31, -30.8, 0], to: 'stairs', name: 'In to the Grand Staircase', arrive: [24.5, -30, 9.5, PI * .42, 0] }, { at: [-28.3, -30.6, 4], from: [-31, -30.8, 0], to: 'stairs', name: 'In to the Grand Staircase', arrive: [-24.5, -30, 9.5, -PI * .42, 0] }, { at: [-10.7, -46, 4], from: [-14.4, -46, 0]","{ at: [28.3, -26, 4], from: [31, -26, 0], to: 'stairs', name: 'In to the Grand Staircase', arrive: [24.5, -30, 9.5, PI * .42, 0] }, { at: [-25.4, -28.4, 4], from: [-25.4, -31.2, 0], to: 'stairs', name: 'In to the Grand Staircase', arrive: [-24.5, -30, 9.5, -PI * .42, 0] }, { at: [-10.7, -44.9, 4], from: [-14.4, -44.9, 0]"),
 ("{ at: [28.3, -34.95, 4], from: [31.4, -35.6, 0], to: 'gym', name: 'In to the gymnasium' }","{ at: [28.3, -31.25, 4], from: [31.4, -31.9, 0], to: 'gym', name: 'In to the gymnasium' }"),
 ("{ id: 'gym', org: [9.4, -33.2, 0]","{ id: 'gym', org: [9.4, -29.5, 0]"),
 ("name: 'Out to the open deck', arrive: [31.8, -37.2, 0, -PI * .62, .04] }],","name: 'Out to the open deck', arrive: [31.8, -33.5, 0, -PI * .62, .04] }],"))

ed('spaces.js',(", { at: [14.9, -376.1, -5.4], from: [14.9, -380, -9.5], to: 'palm', name: 'In to the verandah and palm court', arrive: [10.7, -9, 0, 0, 0] }, { at: [-10.7, 184.8, -23.2], from: [-10.7, 181, -27.5], to: 'deckC1', name: 'In under the forecastle deck', arrive: [-10.7, 195.2, 0, 0, 0], face: { c: [-10.7, 184.86, -27.5], n: [0, -1], w: 2.45, h: 6.4 } }, { at: [10.8, 184.8, -23.2], from: [10.8, 181, -27.5], to: 'deckC1', name: 'In under the forecastle deck', arrive: [10.2, 195.2, 0, 0, 0], face: { c: [10.8, 184.86, -27.5], n: [0, -1], w: 2.45, h: 6.4 } }]","]"))   # real doorways stand there now: deckC1 under the forecastle, and prom leads on to the palm court
ed('join.js',("arrive: [x, 180.6, -27.5, Math.PI, 0]","arrive: [x, 188.8, -27.5, Math.PI, 0]"))
ed('rooms/engine.js',("arrive: [-15.6, -236.4, 0, Math.PI * .75, .02]","arrive: [-8, -231, 0, Math.PI * .5, .02]"))
ed('spaces.js',("lad: 'b1', arrive: [-14.6, -46, 0, PI * .3, .12]","lad: 'b1', arrive: [-14.6, -44.9, 0, PI * .3, .12]"),("lad: 'b2', arrive: [-14.6, -46, 0, PI * .3, .12]","lad: 'b2', arrive: [-14.6, -44.9, 0, PI * .3, .12]"))

old=W+'/src_before_boatdeck2'
if not os.path.exists(old): shutil.copytree(W+'/src',old)
for d,_,F in os.walk(T+'/src'):
    for f in F:
        a=os.path.join(d,f); b=W+a[len(T):]
        if open(a,'rb').read()!=open(b,'rb').read(): shutil.copyfile(a,b); print('changed',b[len(W)+1:])
shutil.rmtree(T)
