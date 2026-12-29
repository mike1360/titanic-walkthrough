# The new Boat Deck (built as `boatdeck2`, to become `boatdeck`)

Boat Deck with officers' house, wheelhouse and bridge as on Titanic; open ends of A Deck and B Deck, both well decks, forecastle, poop, the ship's outside.

Files: `blender/rooms/boatdeck2.py` (deck, raised roofs, boats, casings), `_house.py` (officers' house outside, wheelhouse, bridge, wing cabs, stairs down to A Deck), `_ends.py` (ship's side, open ends, wells, forecastle, poop, masts), `blender/plans/rooms/boatdeck2.json`. Textures `d_*`, `pm_*`, `of_*`. The inside of the house is the space `officers` (notes: `officers.md`), the promenades are `prom`, `promb`, `promc`.

Grades: **P** plan or period text, photograph of Titanic; **O** Olympic; **S** later writer, modern plan, wreck; **G** guess. Feet in the ship's frame. Positions from the modern plan are converted with y = 1.0147 y + 3.6, x = 1.0147 x.

## Sources beyond those in `officers.md` and `prom.md`
| Short name | What |
|---|---|
| BEV | Bruce Beveridge, plan of Titanic's officers' house and bridge (copyright: measurements only) |
| QUEENS | Captain Smith and Purser McElroy beside the house, starboard side, Queenstown, 11 April 1912 |
| BARKER | Thomas Barker, the after decks from the Boat Deck, 11 April 1912 (Wikimedia Commons, `Poop_Deck_from_Boat_Deck.jpg`) |
| BPORT, BSTB | Thomas Barker, after end of the Boat Deck, port and starboard side, 11 April 1912 (Wikimedia Commons, `Titanic_portside_second_class_boat_deck.jpg`, `Boat_Deck_of_Titanic.jpg`; here `research/refs2/c_2ndboat.jpg`, `c_boatdeck.jpg`) |
| NAMES | Port side boats and davit with the makers' name, 11 April 1912 (Wikimedia Commons, `Port's_lifeboats_on_Titanic.jpg`) |
| WELIN | *Engineering*, 1 July 1910, the Welin quadrant davit with the makers' drawings, https://trmaarchive.com/db/db-01/db_06.html |
| POOP | 1911 plates, poop and forecastle deck plans |
| INQ | British and US inquiries: Hichens, Olliver, Boxhall, Lightoller, Rowe |
| LEE, TDW | later articles listed in `TITANIC-DIFFERENCES.md`, section 1 |

## Officers' house, outside
| Item | Value | Grade | Basis |
|---|---|---|---|
| Outline | x -22.9 to 22.9, y 3.3 to 99.3, roof 9.4 high | S | BEV; end walls agree with the traced stair house |
| 26 windows, two sizes, bronze, top sash open | places from BEV; opening about 2.08 x 3.67 ft, z 4.15 to 7.73 (was 3.75 to 7.33) | S, size and height P | BEV; QUEENS fits the places and reads 4.27 ± .08 for the sill. .12 lower here, or the casing inside would run into the deck beams |
| Deck doors | starboard y 50.8, port y 47.6; white, round light | S, look P | BEV, QUEENS |
| Plating | laps at 1.25 and 3.48 ft, row of rivets, moulded roof edge | P | QUEENS |
| Deck lamps | starboard y 60.15, 84.75, z 7.2, 1.03 ft out from the wall, under a hood that is open to the stern and downwards | P; port side the same, G | QUEENS |
| The same lamps on the other houses | gymnasium y -47.25, z 6.8; entrance, fan house and the long sides of the after houses z 7.3; same white cowl, open to the stern | P beside the gymnasium (Browne); the other places S or G as before, now with this lamp instead of a flat disc | Browne, beside the gymnasium |
| Round lights at the foot of the wall | 1 ft across, 3 in thick, y 26.3, 41.5, 53.5, 65.9, 73.9, 82.8, 94.4 | P those from 53.5 forward, the rest S | QUEENS, BEV |
| No rail on the roof, ladder starboard y 47.8, port y 50.85 | | P for no rail, S ladders | QUEENS, BEV |
| Funnel casing | x -10.0 to 10.3, y 49.6 to 82.6 (traced -9.1 to 10.3) | S | BEV against the plate: .9 ft apart to port |
| Collapsibles A and B on the roof | x 17 and -17, y 66.5; starboard one under canvas | P that they lay there, S place | INQ, QUEENS (cover) |
| Six-pane skylight over the silent room, aerial insulator (-8.6, 22.75) | | S / G look | Parks Stephenson |
| Vents, four cowls, lift skylight on the roof | | G | places by eye |

## Wheelhouse and bridge
| Item | Value | Grade | Basis |
|---|---|---|---|
| Wheelhouse front | flat, y 108.9, wood, teak sill | S, sill on the wreck | BEV, LEE |
| Bridge front | curved bulwark, middle y 124.9; nine windows in front, one in each side screen | S | BEV; number of windows P (Browne, Olympic) |
| Window size | 30 x 37 in; cabs 34 x 31 in | S | LEE |
| Wing cabs | x 40.0 to 47.66, y 108.36 to 115.5, overhanging the side | S | LEE, BEV |
| Bulwark behind the wings, openings at its foot | y 108.6, 4.75 ft | S, look P | BEV, QUEENS |
| Wheels | wheelhouse (0, 104.2), 3 ft 6 in; bridge (0, 120.7), 3 ft 9 in | S | LEE |
| Five telegraphs | engine pair at x -11.4 and 11.4, emergency beside the wheel, docking and relay between | S; which is which G | LEE, *Shipbuilder* |
| Watertight door lever, course board, list indicator, four telephones, two clocks | | P that they were there, G place and look | INQ |
| Flag locker, signal locker, pelorus stands | | S | BEV |
| Bell over the middle window, blinds | | S, P | LEE, Hichens |

## Ends of the ship
| Item | Value | Grade | Basis |
|---|---|---|---|
| Foremast | y 199 on the forecastle deck, rake .185 | P | forecastle plan and side view; the C Deck plate shows it there too. `climbs.js` used y 184, in the well: not kept |
| Crow's nest | floor z 21.2 | P height, G shape | side view |
| Way into the mast | from the forecastle deck, through its side | G | really through an opening on C Deck (British report) |
| Docking bridge ladder | middle line, y -548 to -542, up forward | P | POOP, dashed like the bridge itself |
| Companion on the poop | x 13.05 to 16.05, y -545.4 to -537.9, door on the side towards the middle line | P | POOP; white front in BARKER |
| Docking bridge fittings | telegraphs x -5.2 and 5.2, wheel x 0, tall stand x 1.4, lifebuoys x -25.9, -15.6, 21, 28 | P places, G look of the stand | BARKER, measured |
| Stairs well to B Deck | (-11.8, 133.3) forward; aft (-16.4, -426) and (16.6, -426.6) | P | plates |

## Checked against photographs of Titanic, 24 and 25 December
Cameras are solved from points of the model. The same numbers stand in `research/photoset.py`, which feeds the page's "Old photographs". Yaw is positive to starboard here.

| Photograph (Wikimedia Commons, marked public domain) | Place x, y, z | Yaw, pitch, roll | f px / width | Error |
|---|---|---|---|---|
| Departure from Southampton, 10 April 1912, F. G. O. Stuart, `RMS_Titanic_3_(cropped_to_ship).jpg` 4804 x 2942 | 449.8, 847.0, -66.7 | -151.5, 7.6, -3.3 | 10936 / 4804 | 7.7 px; the ship's sheer is taken off (14.3 ft at the stem) |
| Captain Smith and Purser McElroy, 11 April 1912, 1667 x 1212 | 33.90, 45.51, 5.28 | -32.7, 1.1, .5 | 1901 / 1667, middle of the lens at 832, 303 | 4.3 px, worst 13.6 (the camera of 24 December: 18.4, worst 80) |
| After end of the Boat Deck, port side, BPORT 1280 x 816 | -29.91, -374.06, 6.05 | 3.9, -1.5, 1.6 | 1554 / 1280, middle at 619, 404 | the two together: 58 places, |
| The same, starboard side, BSTB 1280 x 887 | 28.06, -374.15, 5.16 | -5.6, .9, 1.0 | 1627 / 1280, middle at 573, 448 | 2.3 px, worst 7.6 |
| Beside the gymnasium, looking forward, `Titanic outdoor gym.jpg` 1190 x 900 (Browne) | about 40.7, -87, 3.96 | -12.6, 0, 0 if the middle of the print is the middle of the lens | about 1925 / 1190, horizon at 515, lines along the ship meet at u 1025 | solved from the wall alone: arched windows 6 ft apart, foot of the wall, upright posts. Heights and distances along the wall do not depend on the yaw, which stays open |

**Barker's pair was solved as one.** On 24 December each picture had its own camera, fitted to the model as it then was. The two disagreed: the same davit stood in two places. Now everything that stands alike on both sides of the ship (davit heads, rope wheels, boats, funnels) was one unknown for both pictures. Error in px of a 1280 px picture, old deck with the old cameras against new deck with the new ones (mean / worst):

| | Port, before | Port, after | Starboard, before | Starboard, after |
|---|---|---|---|---|
| Davit heads | 23 / 30 | 2.9 / 7.6 | 21 / 36 | 2.2 / 5.9 |
| Rope wheels | 18 / 22 | 3.5 / 4.7 | 26 / 33 | 3.1 / 4.2 |
| Boat covers | 27 / 28 | 2.3 / 3.5 | 16 / 23 | 6.1 / 7.3 |
| Funnel sides | 10 / 28 | 1.9 / 3.7 | 5 / 6 | 1.2 / 2.8 |
| Funnel tops, edge of the black | 13 / 15 | 2.0 / 2.8 | 34 / 50 | 1.9 / 2.6 |
| Raised deck | 9 / 16 | 1.1 / 1.8 | 7 / 15 | 1.7 / 2.2 |
| Houses on it and behind it | 13 / 30 | 2.6 / 5.2 | 27 / 47 | 1.7 / 2.6 |

### Boats and davits (BPORT, BSTB, NAMES, WELIN)
| Item | Value | Grade |
|---|---|---|
| Frames | y 68.8, 34.8, .8, -33.2; aft -218.1, -252.1, -286.1, -320.1, -354.2; one frame carries two arms | P aft, S forward (34 ft steps, side plan of 1911) |
| Middles of the boats | y 51.8, 17.8, -16.2; aft -235.1, -269.1, -303.1, -337.15; x 45.87 (was 45.1); cutters y 83.45 | P aft, S forward |
| Arms | tip x 45.89, z 13.61; lean .235 (13.5 degrees); pivot at z 3.45, 2.89 ft inside the end of the frame. Width .94 ft at 2 ft above the pivot, .84 at 4, .72 at 7, .5 at the head | P. In both pictures the two arms of a frame lie over one another; until 25 December they were measured as one, and ours were 1.3 ft broad. The picture of the davit behind boat 8 shows one alone |
| Quadrant | radius 3.27 ft to the middle of the teeth, two windows, legs 38 and 50 degrees off the arm, the steeper one inboard | shape from the drawing in WELIN, which shows it from the other side; BPORT and BSTB agree within .1 ft |
| Tackle | long oval blocks, the upper 1.24 x .66 ft, 1.23 ft below the head and .2 ft inboard of it | P (both, and the picture behind boat 8) |
| Bollard on the deck behind the frame | black | P |
| Rope wheels at the inboard end | x 39.63, 1.82 to each side of the frame's middle, z 3.98 | P |
| Wire between the heads of a pair | hangs .45 | P |
| Low rail on the deck inside the boats | x 42.25 | P |
| Covers of the boats | white edge .2 ft below the gunwale, under it a dark gap of a third of a foot (it was .6), then the grab line in loops 3 ft long and a foot deep | P (boats 13 to 16) |
| Lashings | from under the cover down to the deck, 6 ft from the boat's middle | P within half a foot |
| Open rail beside the frames | ends 1.95 ft from the frame's middle, where the boat begins. It ran on into the hull before | S |
| Boats hang half over the side, inboard bilge on a chock, no chock outboard | | P; WELIN says the outer boats were to be carried so at sea |
| Frame, rack, long screw in canvas sleeves, nut, toothed quadrant, handle | | P shape from WELIN's drawings and NAMES |
| Makers' name up the arm | WELIN QUADRANT DAVIT and a last word, 3 ft long, letters 2 in, ring 5 1/2 in | P, last word G, letters in the ring below G |
| Ship's name and LIVERPOOL, one on each side of the end, White Star flag below | on the end towards the stern to port | P (NAMES). Whether the other end had them stays open: in BPORT and BSTB the arms hide it |
| Second row of boats | planned by the makers for both ships in 1910, never fitted | P |

### Funnels (BPORT, BSTB, departure photograph, *The Shipbuilder*: 150 ft above the furnace bars)
Top 69.94 ft above the deck (was 76.5; Plate III of *The Shipbuilder* draws 78), lean .2017 ft in a foot (was .185), black 17.84 ft deep (was 19), half width 9.49, half length 12.26, middles at y 66.43, -50.65, -170.31, -288.12. Three sources that do not depend on one another agree. The guys of the fourth funnel and the third from the plate now fall within 2 px, those of the first and second within 4.

### Raised deck aft and what stands on it
| Item | Value (before) | Grade |
|---|---|---|
| Planks, coaming, after face, rail top | z 2.75 (3.1), 2.42 to 3.26, y -328.9, z 6.1 | P |
| Fan house | x -9.53 to 10.2, y -308.3 to -262.7, roof 9.45 (9.7) | P |
| Low dome house over the after stairs | y -254.4 to -232.9, wall 5.0, cover 6.2 (it was drawn as high as the others) | P |
| Tank rooms, engine skylight | roof 9.15; skylight eaves 11.0, flat top 13.4 (14.45 before), platform on it 14.1 | P, S |
| Second class entrance | x -9.9 to 9.8, after face y -332.87, roof about 9.4 (10.1), no name board on the porches: it would stand at the left edge of BSTB, and it is not there. Olympic had one | P |
| White box beside it | x 9.8 to 11.95, y -335.3 to -332.7 | P that it is there, use unknown |
| Bent pipes up the funnels | at -137, -108.4 and -47 degrees | P on 3 and 4, G on 1 and 2 |
| Bench against the after face, five stacks of folded chairs to port, one bench with its back to the starboard rail | benches 8 ft 1 in over all, seat 15 in, back 31 in high | P |
| Row of dark folded chairs on the raised deck | x -7.7 to 8.7, y -323 to -321, tops at z 6.55, two feet deep | P for both ends and the depth: they were solved from the two pictures together. The edge of the deck hides the feet in both, so the row stood at least 10 ft clear of the house (it was drawn against the wall). Eight chairs wide: G |
| Edge of the raised deck | white band, thin grey joint, white half round. The joint was black before | P (about a third of the white's brightness in BPORT) |
| Steps up to it | hand rails grey, not white and not black; they curl under and end on the string about 1.4 ft above the deck | P, metal G |
| Ladders on the fan house and the tank rooms | painted white, rungs too, rungs 1.04 and 1.07 ft apart | P |
| After wall and starboard side of the fan house | deck lamp .9 ft across with a dark ring, standing 1.7 ft off the wall (nearer to it, BPORT would show it); small grating and slit; grey cylinder; door with a louvre in its upper half; window behind white bars; three dark openings, no bars in them | P, the cylinder's use G |
| Deck planks | 5 in wide, as before. Only the dark lines between them were too strong | P |

### Also from the photographs
- After edge of the deck at y -374.2 (Browne's boy with the top, solved by the promenade builder, says 5.5 ft aft of the fan house wall, the builders' plate 6.5).
- One large white hooded ventilator before the first funnel, to starboard only, its mouth forward. Rail round the fore end of the house roof.
- Ten windows in the A Deck front under the bridge. White posts and frames round the bridge windows.
- Six arched windows in the side of the gymnasium at y -38.25 to -68.25, 6 ft apart, with a hand rail between them, and one in its after wall at x 22.55. With their frames they reach from 2.55 to 7.8 ft over the deck (3.1 to 8.3 before), as they do inside the room. The first class entrance has the same ones. The plate draws six too, though the text of *The Shipbuilder* speaks of eight.
- Corner between gymnasium and staircase (Browne): the roof itself runs out 2.45 ft over the two doors, with the same edge and the same rail round it. Before, a separate canopy hung .8 ft lower and reached 2 ft further out. BSTB gives the same reach (x 31.25 with the edge). The edge is a white board, a dark gap and a strip. Two wind screens under it, 2.45 ft deep, one forward of each door (there was one). A small white board stands out from the first, z 7.4 to 7.9. Skirting 1.3 ft high (1.6). Lamp .45 ft lower.
- Barrier abaft the engineers' promenade, y -227.3: it runs on to the boats (it ended at x 36.4), and a dark board of 1.6 by 1.3 ft hangs on it to starboard, x 34.9 to 36.5 (BSTB). Its words cannot be read, so ours is blank. To port people hide the place; a second board there is a guess.
- Taken away because the photographs show bare deck, sky or bare funnel in their place: three seats (one on each side at y -290, one at -55.9 to starboard), twelve steamer chairs at y -178 to -202, five small cowls on the gymnasium and the casing house.
- Engine room skylight: a white hood, x -7.7 to 8.2, y -227.5 to -206.4. Its lights stand open in both pictures, lifted above the level: outer edge at x -8.75, z 14.3 to port and x 9.05, z 14.6 to starboard. Open under the eaves at the after end and beside the aftermost light, pale plating farther forward. On its top is a small platform with a rail: the same posts found in both pictures, x -1.78 and 2.24, y -228.1, -222.6, -217.2, -212.0, -206.65, rail at z 17.5 (rest under 1.3 px). The walk we had drawn from the third funnel over the skylight to the fan house is in neither picture and is gone.
- Raised casing on the fore end of the fan house roof: its after corners are the same points in both pictures, x 9.15 either side, y -273 (rays pass within .1 ft); sides from 10.0 to 12.0, top cambered by .9. It stood 6 ft further forward and was .4 ft too high.
- White trunk on the port tank room, its pipe and the box on legs beside it: outline read off BPORT in the plane y -231.6.
- Bulwark at the deck edge runs aft to y 70.9, top 3.95 ft.
- The aerial hung well below the mastheads: its spreader reads z 127 at the foremast, 16.8 ft wide. A small flag flew at the fore.

### Still open against the photographs
- Settled: the gymnasium's deck door was 2.6 ft too far forward. Browne's photograph shows it 4.2 ft forward of the last window's middle, and the plate of 1911 agrees. It now stands at y -33.85, with the first wind screen at -31.2 and the canopy's after edge at -35.7 (`rooms/gym.py`, `DD`). Measured again on 25 December: doorway -34.7 to -32.3 over a sill of .66 ft, screens out to x 31.5, the white sign from 31.56 to 32.92.
- The roof edge over the gymnasium reads about .4 ft lower than ours. The rooms inside set that height.
- The deck door in the starboard side of the officers' house stood open, folded forward against the wall. Measured again on 25 December with the camera of `photos/deck_smith.jpg`: leaf 2.20 x 6.65 ft, .147 ft thick, foot .56 ft above the deck, opened to 168.4 degrees; round light 1.2 ft over its rim, its middle 5.5 ft over the foot; two sunk panels with cut upper corners; knob 2.65 ft over the foot, keyhole plate beside it. Drawn like this in `rooms/_deckdoor.py`; doorway y 49.42 to 51.60. The leaf has a box of its own, so that one walks round it.
- Two blurred things stand close to Barker in BPORT, at about (-31, -361) and (-24, -361), 3 to 4 ft high. Not identified, left out. So are one thin line there that is no guy, and a dark patch beside the third opening in the starboard side of the fan house.
- A level dark line crosses the raised casing in BPORT at z 11.1 and is not in BSTB. Not understood, left out. A low round-topped white thing, about 3 ft high, on the casing house roof near (8, -150.5) is not built.
- The foremast head reads about 2 ft lower than the 144 ft we use.
- Wing cabs end about 1.3 ft less outboard; A Deck windows sit about 1.5 ft further to port as a group; anchor of the sounding machine is a guess (gap between boats 1 and 3).
- Whether the hand rails between the davits were teak or painted.

### What the page draws from the photographers' places
Repeated things have a plain second shape for the distance. Barker stood 24 to 45 ft from the chairs, the seat and the nearest frames, so the page's comparison shows mostly those second shapes. Until 25 December they were bare boxes. Now the chairs and seats keep every slat, the seats their cast ends, the boats all ten planks and the grab line, and the davits their hollow arms, the windows of the quadrant, all six parts of the fall, the holes in the rope wheels and the loose rope.

## Walked without a browser, 25 December (trial light, `research/tools/nowalk` with the deck's own entry in `spaces.js`)
- Way map of half a foot for both boat areas and the raised deck: 201 pieces of floor, tops of boats and benches included, and from every one there is a way back. Nobody gets stuck between boat, frame, low rail and guys.
- Every card is reached on foot and its marker is in free sight, except the crow's nest, which is read up there. Head and foot of all eight ladders are free. The new bench on the after end of A Deck had narrowed the head of the port ladder, so it moved .4 ft.
- Surfaces that lay exactly in one another (they flicker on the page and bake black): searched for in the whole deck, taken apart in the davits, their frames and the wing cabs, and 38,000 triangles of rail posts that stood twice at the corners are gone.

## Walked on the test page, 24 December, 17:16 to 17:46 (trial light)
- Doorways to stairs hall, gymnasium, engine room, officers' house (six) and A Deck (seven open joins): through and back, walking and running. Way 13, the open passage behind the wheelhouse, counts as a fault in the test only because a wall stands 2.4 ft behind it.
- Both stairs down to A Deck: down and up on the keys. Until 17:26 they led nowhere, because the openings here had no number (`fl_ab_fp`, `fl_ab_fs`).
- All eight ladders both ways, boiler escapes, swimming; steering at both wheels; the iceberg night from the lookout's bell to the report at the end; every card seen from its place, except the crow's nest card, which is read up there.
- After these tests only boats and davits moved 1.2 ft outboard, and the sounding machine went from the collapsible boat into the gap between boats 1 and 3.

## When it takes over as `boatdeck`
1. Final light of `boatdeck2`, then the old `web_next/public/boatdeck` goes to `bak` and `public/boatdeck2` takes its name (nothing inside depends on the name). `prom` has to go on the page at the same time.
2. `python3 research/rooms/boatdeck2_takeover.py` changes the page code (six files) and keeps the old state in `web_next/src_before_boatdeck2`. It stops without writing if a place is not found exactly once.
3. `node tools/portals.mjs public` in `web_next`, then `cd $SP/t && node mknav.mjs boatdeck`.
4. `blender/plans/rooms/boatdeck2.json` becomes `boatdeck.json`.

What the script changes: `climbs.js` (line of the foremast; ladders `houses`, `housep`, `crews`, `crewp`, `afts`, `aftp`, `dock`, `nest`; `compass`, `wing`, `fore` and the old `aft` go; both boiler escapes arrive at y -44.9; bounds round the swung out boats), `main.js` (standing places at the wheels y 101.2 and 117.4), `night.js` (masthead lamp and compass glow), `spaces.js` (doors of stairs, gymnasium and boiler escape, places of 20 cards, seven sentences), `join.js` (arrival on the forward well deck), `rooms/engine.js` (arrival beside the tank room).

## Main guesses
Last word of the davit makers' plate and the ring of letters under it; the dark cylinder on the fan house (drawn as a fire extinguisher); the use of the white box beside the second class entrance; the pipes in front of funnels 1 and 2 (seen on 3 and 4 only); the chain at the starboard corner post; the flag at the fore (a flag is there, its pattern cannot be read); how many rows of folded chairs stood behind the first; what the dark board on the after barrier said, and a second one to port; the board that stands out beside the first class entrance (it is in Browne's photograph, its words cannot be read); how one climbed to the platform on the engine room skylight; the stays that held its lights open (none drawn). Vents, cowls and lift skylight on the roof; look of the aerial insulator; low teak step along the wing bulwark; helm indicator; places of telephones, lever, megaphone and hand lamp; Morse lamps on the cab roofs; the cover on the port roof boat; panelling inside the wheelhouse and bridge; which telegraph stood where.

## Conflicts
- The port deck door of the space `officers` opens inwards, because the page only swings doors into a room. BEV and QUEENS show both folded back outwards. The starboard one now stands open on deck, as photographed.
- The 1911 plate draws Olympic's longer house and curved wheelhouse. It is not used here.
- The four stair openings in `deckA2` that lead to the Boat Deck at (-17.8, -171.3), (22.4, -170.9), (-0.5, -195.1), (-7.0, -278.0) find no opening on the deck. They stay shut.
