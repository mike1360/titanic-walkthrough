# Stairs and ladders between decks (`blender/plans/flights.json`)

Frame: feet, x to starboard, y to the bow, y = 0 at the bulkhead just ahead of the forward Grand Staircase. Deck heights are those of `blender/GUIDE.md`.

Grades: P plan or period text, S later writer, G best guess.

The list holds 191 flights: 126 ladders, 26 crew and service stairs, 16 third class, 14 spiral, 7 first class and 2 second class. A flight is one climb between two decks, so one boiler room ladder from the stokehold to the Boat Deck counts as nine to eleven.

Positions were measured on White Star's 1911 plates: Boat and A Deck (plate 316), B to E (318), F to tank top (320), and the long sections through the boilers (322) and the engines (324). Each stair was measured on both decks it joins. Where the two disagree, the place used is the one that fits the rooms on both decks, and both measurements are kept in the JSON.

The big staircases with their own builders are left out of the JSON and listed further down.

`research/plans/flights_check.py` holds the measurements. It tests them, writes the JSON, draws `blender/out/flights_<deck>.jpg` and renews the tables in this file.

## Reading the JSON

| Field | Meaning |
|---|---|
| `x0 x1 y0 y1` | the whole run on plan |
| `out` | the hole needed in the upper deck. Shorter than the run where the plate shows a cabin or casing wall above the low end |
| `up` | unit vector, the way one walks going up. For an upright ladder (`vert`) it points at the wall the ladder is fixed to |
| `open` | sides of `out` that are not walls, a f p s. The first is where one steps off. Empty where a closed trunk only passes a deck |
| `foot`, `head` | where a person stands before and after the climb. Each was tested to lie in the room named in `bottom` and `top` |
| `w`, `lanes`, `steps` | clear width, number of ladders side by side, treads counted on the plate |
| `zb`, `zt` | heights of the two ends above the lower deck, for flights that start or end between decks |
| `landing` | landing between two flights: deck, height, outline |
| `on` | `forecastle` or `poop`, where the upper level carries the letter B |
| `hole` | false where no floor has to be cut |
| `casing` | true inside a boiler, engine or turbine casing |
| `exit` | the door that leads out of the casing |
| `use` | finer purpose: stewards, stores, firemen, escape and so on |
| `named` | the name of a public stair, otherwise false |
| `claimed` | another builder's room covers it |
| `sure` | false where the flight itself is in doubt |
| `lo`, `hi` | the stair as drawn on the lower and on the upper deck |
| `grade`, `src`, `note` | quality of the position, sources, remarks |

Stokehold galleries and the engine starting platform count as orlop level, stokehold plates and engine room floor as tank top.

## For the deck builder

- **Upright ladders (`vert`).** Step off towards `open[0]`. `up` points into the wall the ladder is fixed to. `foot` and `head` give the two places to stand.
- **Part heights (`zb`, `zt`).** The two legs of the stairs to the baths and three of the engine room ladders do not run the full height between decks.
- **Forecastle and poop (`on`).** These four ladders end above the well, where B Deck has no room. They must not make one there.
- **Casing ladders (`casing`).** They pass each deck on a grating inside the casing and need no walls of their own. `exit` is the way out.
- **Engine room (`claimed`).** These flights lie in the room of the `engine` builder, who has built ladders there from the same plate.
- **Stairs to the baths.** If the forward staircase already runs down to F, drop `fl_1b_ef1` and `fl_1b_ef2`.

## The flights, deck by deck

Room codes and numbers are those of the traced plans.

<!-- tables: written by research/plans/flights_check.py -->

### A Deck to Boat Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_ab_fp` | ladder | -34.4 to -31.6 | 95.1 to 102.0 | aft | 2.4 | f stair 1021, boatdeck 0 | P | Upper flight, port. The modern Titanic plan has it about 4 ft further aft, y 98 to 90, without the round hoods of Olympic. |
| `fl_ab_fs` | ladder | 32.3 to 34.9 | 95.0 to 101.5 | aft | 2.2 | f stair 1022, boatdeck 0 | P | Upper flight, starboard. The modern Titanic plan has it about 4 ft further aft. |
| `fl_ab_mp` | first | -19.6 to -16.4 | -174.9 to -167.2 | forward | 2.7 | f prom 0, locker 80 | P | Beside the lounge, port. Entered from the open promenade at its after end, comes out in the deck chair house. |
| `fl_ab_ms` | first | 20.7 to 24.0 | -174.8 to -166.9 | forward | 2.9 | f prom 0, locker 77 | P | Beside the lounge, starboard. Comes out by the officers' mess. |
| `fl_stew_boat` | crew | -4.0 to 3.9 | -196.8 to -194.0 | to starboard | 2.4 | f pantry 1014, boatdeck 0 | P | Stewards' stair, top flight. The 1911 plate leaves the opening out; the report, Wilding and the modern plan all bring it to the Boat Deck. |
| `fl_gal_boat` | spiral | -9.2 to -4.8 | -280.2 to -275.8 | turning | 1.9 | no way out, raised roof | P | Galley spiral in the corner of the turbine casing. Door to port at the head, y -278 to -275.5, on to the raised roof over the smoke room. Three or four steps at each end of that roof lead down to the Boat Deck. |
| `fl_vb_p` | ladder | -30.9 to -29.1 | -377.0 to -375.5 | upright, wall forward | 1.5 | f prom 0, boatdeck 0 | P | Upright iron ladder on the after edge of the Boat Deck, crew only. |
| `fl_vb_s` | ladder | 29.6 to 31.4 | -377.0 to -375.5 | upright, wall forward | 1.5 | f prom 0, boatdeck 0 | P | Upright iron ladder on the after edge of the Boat Deck, crew only. |

### B Deck to A Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_ba_p` | ladder | -34.6 to -31.8 | 105.7 to 113.0 | aft | 2.4 | promb 1172, f stair 1021 | P | Lower of two flights from B Deck to the Boat Deck, port. Landing on A at y 102 to 106. |
| `fl_ba_s` | ladder | 32.5 to 35.3 | 105.0 to 112.0 | aft | 2.4 | promb 1172, f stair 1022 | P | Lower of two flights from B Deck to the Boat Deck, starboard. Landing on A at y 102 to 105. |
| `fl_stew_ab` | crew | -3.4 to 3.5 | -196.6 to -193.8 | to starboard | 2.4 | staffstair 1853, f pantry 1014 | P | Stewards' stair, to the lounge pantry. |
| `fl_gal_a` | spiral | -9.2 to -4.8 | -280.2 to -275.8 | turning | 1.9 | restgalley 1145, no way out | P | Galley spiral in the corner of the turbine casing. Closed in, no door drawn on A Deck. |
| `fl_va_p` | ladder | -22.7 to -20.8 | -402.2 to -400.7 | upright, wall forward | 1.5 | promb 1170, f prom 0 | P | Upright iron ladder on the after edge of A Deck, crew only. The B Deck plate draws no foot, only the wall it stands against. |
| `fl_va_s` | ladder | 21.1 to 23.2 | -402.2 to -400.7 | upright, wall forward | 1.5 | promb 1171, f prom 0 | P | Upright iron ladder on the after edge of A Deck, crew only. The B Deck plate draws no foot, only the wall it stands against. |

### C Deck to B Deck, forecastle and poop

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_fc_p` | ladder | -19.4 to -15.7 | 180.9 to 186.8 | forward | 3.4 | wellfwd 5, forecastle deck | P | Forward well up to the forecastle, port. |
| `fl_fc_s` | ladder | 15.7 to 18.9 | 181.2 to 186.6 | forward | 2.8 | wellfwd 5, forecastle deck | P | Forward well up to the forecastle, starboard. |
| `fl_well_f` | ladder | -13.6 to -10.0 | 134.6 to 139.7 | aft | 3.1 | wellfwd 5, promb 1172 | P | The one ladder from the forward well to B Deck, port of centre. |
| `fl_poop_p` | ladder | -24.1 to -20.9 | -470.6 to -464.1 | aft | 2.8 | wellaft 3, poop deck | P | After well up to the poop, port. |
| `fl_poop_s` | ladder | 21.8 to 24.9 | -470.1 to -464.2 | aft | 2.8 | wellaft 3, poop deck | P | After well up to the poop, starboard. |
| `fl_stew_bc` | crew | -4.2 to 3.4 | -196.8 to -193.7 | to starboard | 2.7 | mv pantry 364, staffstair 1853 | P | Stewards' stair. |
| `fl_gal_b` | spiral | -9.2 to -4.8 | -280.2 to -275.8 | turning | 1.9 | lightair 363, restgalley 1145 | P | Galley spiral in the corner of the turbine casing. Door to the restaurant galley at the head. |
| `fl_well_ap` | ladder | -21.4 to -15.4 | -430.5 to -424.9 | forward and inboard | 3.1 | wellaft 3, promb 1170 | P | From the after well to B Deck, port, set square to the slanting deck edge. |
| `fl_well_as` | ladder | 15.8 to 21.7 | -430.6 to -425.2 | forward and inboard | 3.1 | wellaft 3, promb 1171 | P | From the after well to B Deck, starboard, set square to the slanting deck edge. |

### D Deck to C Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_3f_cd_p` | third | -23.7 to -15.0 | 193.4 to 203.0 | aft | 8.3 | t openspace 3, t stairfwd 212 | P | Double ladder, 4 ft each side, from the third class open space to the forward well, port. |
| `fl_3f_cd_s` | third | 15.7 to 23.9 | 193.4 to 203.0 | aft | 7.8 | t openspace 3, t stairfwd 219 | P | Double ladder, 4 ft each side, from the third class open space to the forward well, starboard. |
| `fl_fire_cd_p` | crew | -17.4 to -12.4 | 212.2 to 220.0 | aft | 4.6 | crewcorr 28, opening 328 | P | Firemen's stair to their mess and the well, port. Lobby at the head with a door aft, y 209. |
| `fl_fire_cd_s` | crew | 12.9 to 17.4 | 213.3 to 221.1 | aft | 4.1 | crewcorr 29, opening 321 | P | Firemen's stair, starboard. |
| `fl_sea_cd` | crew | -4.9 to 2.3 | 204.9 to 208.6 | to port | 3.3 | landing, opening 348 | P | Seamen's stair, upper flight. Walled in on D Deck with no way out there. The plate fills the whole well with treads: the landing at its starboard end, 2.2 ft, is assumed. |
| `fl_stew_cd` | crew | -5.0 to 5.5 | -196.3 to -193.0 | to starboard | 3.0 | f pantry 7, mv pantry 364 | P | Stewards' stair. Closed in on D Deck, doors at x -8.4 and 7.7. |
| `fl_gal_c` | spiral | -9.2 to -4.8 | -280.2 to -275.8 | turning | 1.9 | galley 9, lightair 363 | P | Galley spiral in the corner of the turbine casing. Foot in the main galley. Door on C Deck at the forward side. |
| `fl_hosp_cd` | crew | 29.1 to 32.5 | -321.6 to -310.0 | aft | 3.0 | hospitalcorr 19, hospitalcorr 5002 | P | Hospital stair. Closed lobby at the head with doors to the promenade and the surgery. |
| `fl_3m_cd` | third | -9.0 to 9.3 | -495.8 to -485.6 | forward | 17.9 | t entrance 18, t entrance 14 | P | After third class main stair. All flights climb forward, one over the other: C Deck has a wall at the after end and G Deck a locker at the forward end. Four lanes between handrails. |

### E Deck to D Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_3f_de_s` | third | 16.4 to 24.0 | 192.2 to 200.6 | aft | 7.2 | t corr 6, t openspace 3 | P | Double ladder, directly under the starboard one from D to C. |
| `fl_sea_de` | crew | -2.9 to 2.3 | 208.8 to 212.4 | to starboard | 3.2 | crewcorr 36, landing | P | Seamen's stair, lower flight, to the same landing. |
| `fl_spi_de_p` | spiral | -8.6 to -3.8 | 215.6 to 220.4 | turning | 2.0 | crewcorr 13, crewcorr 28 | P | Firemen's spiral stair, port. |
| `fl_spi_de_s` | spiral | 3.8 to 8.6 | 215.6 to 220.4 | turning | 2.0 | crewcorr 13, crewcorr 29 | P | Firemen's spiral stair, starboard. |
| `fl_3a_de_p` | third | -24.1 to -16.5 | 141.4 to 150.5 | forward | 7.2 | scotlandroad 0, t openspace 3 | P | Double ladder up from the cross passage on E Deck, port. |
| `fl_3a_de_s` | third | 17.0 to 25.9 | 141.0 to 150.0 | forward | 8.5 | t corr 6, t openspace 3 | P | Double ladder up from the cross passage on E Deck, starboard. |
| `fl_sq_de` | first | 15.2 to 18.5 | 102.1 to 110.5 | aft | 2.9 | f corr 1, f entrance 4 | P | Squash stair, first flight down from D Deck. |
| `fl_stew_de` | crew | -4.8 to 5.5 | -195.2 to -191.9 | to starboard | 3.0 | scotlandroad 0, f pantry 7 | P | Stewards' stair. Every flight climbs to starboard and stands over the one below: one steps off, walks round and goes on. |
| `fl_hoist_de` | crew | -35.9 to -32.4 | -329.6 to -321.6 | forward | 3.1 | storepass 102, galleypass 8 | P | Beside the stores hoist. Foot in the gap at the head of the stair from below, so the two make one run. |
| `fl_2x_de` | second | 1.0 to 9.6 | -331.8 to -328.6 | to port | 2.8 | s corr 7, galleypass 8 | P | Way out for second class if the watertight door is shut: up into the serving space before their saloon. Foot at the starboard end, open to the passage on the December 1911 plan. The 1911 plate draws a line across it. |
| `fl_3m_de` | third | -9.0 to 9.2 | -495.5 to -484.6 | forward | 17.8 | t corr 3, t entrance 18 | P | After third class main stair. All flights climb forward, one over the other: C Deck has a wall at the after end and G Deck a locker at the forward end.  |
| `fl_bow_de` (not settled) | ladder | -1.2 to 1.2 | 278.6 to 281.3 | upright, wall aft | 1.4 | store 25, store 23 | G | Bow stores ahead of the collision bulkhead: the same 3.4 ft square hatch is drawn against the bulkhead on D, E, F and G Decks. The ladder in it is not drawn, it is assumed. |

### F Deck to E Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_3f_ef_s` | third | 16.0 to 23.8 | 190.2 to 199.2 | aft | 7.3 | t corr 20, t corr 6 | P | Double ladder, directly under the one from E to D. |
| `fl_spi_ef_p` | spiral | -8.6 to -3.8 | 215.6 to 220.4 | turning | 2.0 | crewcorr 33, crewcorr 13 | P | Firemen's spiral stair, port. |
| `fl_spi_ef_s` | spiral | 3.8 to 8.6 | 215.6 to 220.4 | turning | 2.0 | crewcorr 33, crewcorr 13 | P | Firemen's spiral stair, starboard. |
| `fl_3a_ef_p` | third | -22.9 to -14.9 | 143.2 to 151.2 | forward | 7.5 | t corr 10, scotlandroad 0 | P | Double ladder, directly under the port one from E to D. The well stands open in Scotland Road. |
| `fl_3b_ef_p` | third | -25.4 to -18.9 | 124.0 to 133.1 | forward | 6.0 | t corr 6, scotlandroad 0 | P | Second double ladder, port. Comes up in Scotland Road. |
| `fl_sq_ef` | first | 10.4 to 13.9 | 117.3 to 125.7 | aft | 3.1 | squashstair 54, f corr 1 | P | Squash stair, second flight. Head marked DOWN at its after end on the December 1911 plan. Also the way up for the mail clerks, whose cabins and stair stand beside its foot. |
| `fl_lav_ef` | crew | -21.9 to -18.4 | 55.6 to 62.6 | forward | 3.1 | linendry 29, store 381 | P | Closed lobby at the head, door to Scotland Road at y 65 to 68. |
| `fl_wait_ef` | crew | -23.6 to -19.6 | -53.7 to -45.2 | aft | 3.5 | stewards42 25, store 379 | P | To the saloon waiters and third class stewards. |
| `fl_asst_ef` | crew | -24.2 to -20.4 | -183.7 to -175.0 | aft | 3.4 | crewcorr 13, store 376 | P | To the assistant stewards. Lobby at the head with a door aft, y -186. |
| `fl_store_ef` | crew | -35.8 to -32.5 | -343.4 to -334.9 | forward | 2.9 | stairwell 287, storepass 102 | P | Stores stair. On F Deck it stands in a closed trunk with its neighbour and has no door to the second class passage. |
| `fl_2x_ef` | second | 28.9 to 36.5 | -330.9 to -328.2 | to port | 2.3 | s corr 5, s corr 7 | P | Lower half of the second class way out, F to E. |
| `fl_engr_ef` | crew | -34.5 to -31.1 | -265.2 to -258.0 | aft | 3.0 | e corr 26, store 380 | P | Engineers' stair from their quarters. Lobby at the head. |
| `fl_eng_ef` | crew | 14.5 to 22.9 | -273.1 to -270.0 | to port | 2.7 | e corr 15, engcasing 5 | P | Engineers' entrance stair inside the engine casing. Platform at the head, x 7 to 15, reached from Scotland Road by the strip along the bulkhead. |
| `fl_3p_ef` | third | -20.2 to -16.6 | -417.2 to -408.7 | forward | 3.2 | t stairf 303, t corr 10 | P | After third class, port. Set where the E Deck plate has it, between the cabins and the passage. The F Deck plate draws it 3 ft further to port: the narrow strip T-STAIRF 303 there has to be opened to it. |
| `fl_ash6` | crew | -38.4 to -32.6 | 66.5 to 68.9 | to port | 2.0 | ashejector 91, ashplace 89 | P | Between the ash place and the ash ejector of No.6 boiler room, port. No door is drawn to the ejector room on F Deck. |
| `fl_ash4` | crew | 34.2 to 40.0 | -5.2 to -2.8 | to starboard | 2.0 | ashejector 193, f stair 81 | P | No.4 boiler room, starboard. Not drawn on the F Deck plate, place there from the modern plan. |
| `fl_ash3` | crew | -39.3 to -33.6 | -104.7 to -102.2 | to port | 2.1 | ashejector 110, ashplace 82 | P | No.3 boiler room, port. |
| `fl_ash2` | crew | 35.6 to 40.8 | -164.7 to -162.2 | to starboard | 2.1 | ashejector 111, ashplace 73 | P | No.2 boiler room, starboard. Not drawn on E Deck: moved 1.7 ft forward so that it comes up inside the ash place there. |
| `fl_3m_ef` | third | -3.4 to 4.6 | -493.4 to -484.6 | forward | 7.6 | t corr 3, t corr 3 | P | After third class main stair. All flights climb forward, one over the other: C Deck has a wall at the after end and G Deck a locker at the forward end. Half the width from here down. The E Deck plate shows only the flight above. |
| `fl_1b_ef1` | first | -3.5 to 5.7 | -5.8 to 0.0 | to port | 5.4 | tb corr 27, landing | P | Forward staircase carried on from E Deck to the bath corridor, first leg, up to a half landing. The E Deck plate has this strip 2.7 ft further forward. |
| `fl_1b_ef2` | first | -9.4 to -3.9 | -11.6 to -5.8 | aft | 5.1 | landing, f stair 217 | P | Second leg, from the half landing to E Deck, port side of the foot of the stair from D Deck. |
| `fl_bow_ef` (not settled) | ladder | -1.2 to 1.2 | 278.6 to 281.3 | upright, wall aft | 1.4 | store 36, store 25 | G | Bow stores ahead of the collision bulkhead: the same 3.4 ft square hatch is drawn against the bulkhead on D, E, F and G Decks. The ladder in it is not drawn, it is assumed. |

### G Deck to F Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_3f_fg_s` | third | 14.5 to 19.1 | 189.2 to 198.6 | aft | 4.2 | t openberths 7, t corr 20 | P | Single ladder, under the one from F to E. |
| `fl_spi_fg_p` | spiral | -8.6 to -3.8 | 215.6 to 220.4 | turning | 2.0 | crewcorr 67, crewcorr 33 | P | Firemen's spiral stair, port. |
| `fl_spi_fg_s` | spiral | 3.8 to 8.6 | 215.6 to 220.4 | turning | 2.0 | crewcorr 61, crewcorr 33 | P | Firemen's spiral stair, starboard. |
| `fl_3a_fg_p` | third | -19.5 to -15.9 | 142.6 to 150.3 | forward | 3.2 | t openberths 24, t corr 10 | P | Single ladder, under the one from F to E. |
| `fl_sq_fg` | first | -10.1 to -1.0 | 114.2 to 117.8 | to starboard | 3.2 | squashstair 103, squashstair 54 | P | From the gallery to the floor of the court. |
| `fl_post_fg` | crew | 10.3 to 14.1 | 132.3 to 140.3 | aft | 3.4 | squashstair 110, squashstair 17 | P | To the post office. |
| `fl_store_fg` | crew | -32.6 to -29.6 | -344.1 to -334.6 | aft | 2.6 | coldpass 6, stairwell 287 | P | Stores stair, comes up to a closed landing on F Deck and turns back. |
| `fl_3p_fg` | third | -30.6 to -26.3 | -416.8 to -407.8 | aft | 3.9 | s corr 19, t stairf 117 | P | After third class, port. Its head is in the lobby on F Deck from which the next stair goes up to E. |
| `fl_3m_fg` | third | -2.9 to 1.6 | -492.2 to -484.0 | forward | 4.1 | t4 17, t corr 3 | P | After third class main stair. All flights climb forward, one over the other: C Deck has a wall at the after end and G Deck a locker at the forward end. Single flight. |
| `fl_bow_fg` (not settled) | ladder | -1.2 to 1.2 | 279.8 to 281.8 | upright, wall aft | 1.4 | store 37, store 36 | G | Bow stores ahead of the collision bulkhead: the same 3.4 ft square hatch is drawn against the bulkhead on D, E, F and G Decks. The ladder in it is not drawn, it is assumed. |

### Orlop to G Deck

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_spi_go_p` | spiral | -8.6 to -3.8 | 215.6 to 220.4 | turning | 2.0 | trunk, crewcorr 67 | P | Firemen's spiral stair, port. In a closed trunk on the orlop. |
| `fl_spi_go_s` | spiral | 3.8 to 8.6 | 215.6 to 220.4 | turning | 2.0 | trunk, crewcorr 61 | P | Firemen's spiral stair, starboard. In a closed trunk on the orlop. |
| `fl_mail_go` | crew | 14.6 to 18.8 | 129.7 to 137.8 | aft | 3.8 | mailroom 11, postoffice 25 | P | Post office to the mail room. |
| `fl_store_go` | crew | -32.5 to -28.9 | -342.9 to -334.1 | aft | 3.1 | winespirits 14, coldpass 6 | P | Stores stair, lowest flight. |
| `fl_bow_go` (not settled) | ladder | -1.2 to 1.2 | 280.8 to 282.8 | upright, wall aft | 1.4 | store 52, store 37 | G | Bow stores ahead of the collision bulkhead: the same 3.4 ft square hatch is drawn against the bulkhead on D, E, F and G Decks. The ladder in it is not drawn, it is assumed. |
| `fl_bag_go` (not settled) | crew | -19.6 to -16.1 | 142.6 to 150.4 | forward | 3.1 | baggage 10, f baggage 22 | S | Under the third class ladder, to the baggage on the orlop. The 1911 orlop plate shows no foot here. Not settled. |

### Tank top to orlop

| Id | Kind | x | y | Goes up | Clear width | From, to | Grade | What it is |
|---|---|---|---|---|---|---|---|---|
| `fl_spi_ot_p` | spiral | -8.6 to -3.8 | 215.6 to 220.4 | turning | 2.0 | firemenpass 50, trunk | P | Firemen's spiral stair, port. At the foot, open to the firemen's passage. |
| `fl_spi_ot_s` | spiral | 3.8 to 8.6 | 215.6 to 220.4 | turning | 2.0 | firemenpass 28, trunk | P | Firemen's spiral stair, starboard. At the foot, open to the firemen's passage. |

### Ladders in the boiler casings

All on the port side of the casing. Upright ones stand at x -9.0 to -7.0 against the casing wall and one figure is given, the middle in y. Sloping ones are at x -9.4 to -7.2 (No.1: -6.7 to -4.5).

| Boiler room | Tank top to orlop | Orlop to G | G to F | F to E | E to D | D to C | C to Boat Deck | Door to Scotland Road, y | Grade |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -182.6 | -183.2 | -182.4 to -178.2, up forward | -185.3 | -185.3 | -184.3 | -186.8 | -186.0 | P |
| 2 | -123.3 and -158.7 | -124.0 and -158.2 | -139.5 to -131.2, up aft | -150.9 to -141.0, up aft | -157.0 to -153.8, up aft | -157.8 | -155.9 | -151.5 | P |
| 3 | -99.2 and -63.8 | -98.5 and -64.3 | -91.9 to -83.6, up forward | -81.9 to -72.0, up forward | -69.3 to -66.1, up forward | -65.2 | -66.9 | -70.6 | G |
| 4 | -6.7 and -41.3 | -7.3 and -41.5 | -23.6 to -15.3, up aft | -35.3 to -25.4, up aft | -40.8 to -37.6, up aft | -41.6 | -39.7 | -36.3 | G |
| 5 | 18.6 and 52.4 | 19.2 and 52.5 | 28.2 to 36.5, up forward | 39.0 to 45.0, up forward | 47.8 to 51.0, up forward | 51.9 | 50.5 | 46.3 | G |
| 6 | 106.2 and 70.8 | 105.5 and 71.8 | 88.2 to 96.5, up aft | 79.2 to 86.6, up aft | 74.2 to 77.4, up aft | 73.3 | 75.3 | 78.9 | G |

### Other ladders in casings and trunks

| Id | Decks | x | y | Goes up | Head comes out | Grade | What it is |
|---|---|---|---|---|---|---|---|
| `fl_tr2_go`, `fl_tr2_fg` | orlop to F Deck | 33.7 to 35.3 | -162.7 to -160.9 | upright, wall starboard | ashejector 111 | P | Upright ladder in the ash trunk of No.2 boiler room, starboard. Passes G Deck without a way out. |
| `fl_tr3_go`, `fl_tr3_fg` | orlop to F Deck | -36.4 to -34.6 | -102.1 to -100.6 | upright, wall port | ashejector 110 | G | Upright ladder in the ash trunk of No.3 boiler room, port. Passes G Deck without a way out. |
| `fl_tr4_go`, `fl_tr4_fg` | orlop to F Deck | 33.4 to 35.2 | -7.4 to -6.0 | upright, wall starboard | ashejector 193 | G | Upright ladder in the ash trunk of No.4 boiler room, starboard. Passes G Deck without a way out. |
| `fl_tr6_go`, `fl_tr6_fg` | orlop to F Deck | -34.9 to -33.1 | 69.4 to 70.8 | upright, wall port | ashejector 91 | G | Upright ladder in the ash trunk of No.6 boiler room, port. Passes G Deck without a way out. |
| `fl_en_4a` | tank top to orlop | -5.0 to -3.0 | -250.3 to -241.8 | aft | engineupper 0 | P | Engine room floor to the starting platform, after ladder. |
| `fl_en_4b` | tank top to orlop | -5.0 to -3.0 | -234.0 to -225.6 | aft | engineupper 0 | P | Engine room floor to the starting platform, forward ladder. |
| `fl_en_3` | orlop to G Deck | -5.0 to -3.0 | -261.7 to -253.9 | aft | casing 3 | P | Between the engines, from the starting platform to the middle platform. |
| `fl_en_6` | orlop to G Deck | -25.0 to -23.0 | -260.8 to -256.5 | aft | casing 3 | P | Outboard of the port engine, drawn dashed. No matching pair is drawn to starboard. |
| `fl_en_2` | G Deck to F Deck | -5.0 to -3.0 | -270.0 to -264.5 | aft | casing 4 | P | Between the engines, from the middle platform (12.2 ft below E) to the upper one. |
| `fl_en_5` | G Deck to F Deck | -25.0 to -23.0 | -270.1 to -264.2 | aft | casing 4 | P | Outboard of the port engine, drawn dashed. |
| `fl_en_1` | F Deck to E Deck | -5.0 to -3.0 | -274.0 to -272.0 | aft | s corr 345 | P | Five steps from the casing stair landing at E Deck to the upper platform, 3.6 ft below E. |
| `fl_enx_de` | E Deck to D Deck | -9.2 to -7.2 | -213.5 to -207.5 | aft | casing 24 | G | Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess. |
| `fl_enx_cd` | D Deck to C Deck | -7.0 to -5.0 | -213.5 to -207.5 | forward | casing 21 | G | Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess. |
| `fl_enx_bc` | C Deck to B Deck | -9.2 to -7.2 | -213.5 to -207.5 | aft | casing 1858 | G | Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess. |
| `fl_enx_ab` | B Deck to A Deck | -7.0 to -5.0 | -213.5 to -207.5 | forward | casing 8 | G | Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess. |
| `fl_enx_boata` | A Deck to Boat Deck | -9.2 to -7.2 | -213.5 to -207.5 | aft | casing 7 | G | Sloping steel ladders at the forward end of the engine casing, up through the skylight to the Boat Deck. The evidence is plain that they existed; no plate draws them, so side, slope and turns are a best guess. |
| `fl_tux_de` to `boata` | E Deck to Boat Deck | -9.0 to -7.0 | -290.5 to -289.0 | upright, wall port | casing 9 | G | Ladder in the turbine casing up the base of the fourth funnel to the Boat Deck. The evidence is plain that it existed; no plate draws it, so the corner is a best guess. |
| `fl_bh6_ot` to `ef` | tank top to E Deck | -7.4 to -5.4 | 108.5 to 110.5 | upright, wall aft | locker 391 | P | Closed trunk ahead of No.6 boiler room, from the lobby of the watertight door. Comes up in a closet with a door to Scotland Road. |
| `fl_elec_ot` to `ef` | tank top to E Deck | -9.9 to -8.0 | -395.1 to -393.0 | upright, wall aft | t corr 9 | P | Closed trunk from the after end of the electric engine room. The E Deck plate draws no box. By the evidence it reached E: just inside the lavatory wall, beside the after passage. |
| `fl_tun_ot` to `ef` | tank top to E Deck | -8.3 to -6.4 | -450.1 to -448.0 | upright, wall aft | t corr 10 | P | Closed trunk from the shaft tunnel, entered through the port side of the tunnel. The E Deck plate draws no box. By the evidence it reached E, beside the after passage. |
| `fl_tua_ot` to `ef` | tank top to E Deck | -1.3 to 0.9 | -508.8 to -506.7 | upright, wall aft | trunk | P | Closed trunk from the after end of the shaft tunnel. The tank top plate draws the tunnel walls only as far as y -489, so the tunnel floor has to be carried on to the ladder. On E Deck a row of boxes runs aft from here to y -527, and the ladder must have moved aft inside them. |
| `fl_tub_de`, `fl_tub_cd` | E Deck to C Deck | -1.0 to 1.5 | -522.6 to -520.5 | upright, wall aft | steering 7 | P | Upper part of the after tunnel escape, 14 ft further aft from E Deck up. Comes up in the steering gear house. |

<!-- end of tables -->

## Not certain, and why

### The flight itself is in doubt

- **Bow hatch, `fl_bow_de` to `fl_bow_go`.** A hatch 3.4 ft square is drawn against the collision bulkhead on D, E, F and G Deck. No ladder is drawn in it, so the ladder is assumed. On C Deck a winch stands above, and nothing shows how one got down to the store on D.
- **Baggage stair, `fl_bag_go`.** Only a modern plan of Titanic has it, under the third class ladder on G Deck. The 1911 orlop plate shows no foot. Nothing depends on it: the orlop baggage room has a door from the mail room at x 0, y 133.

### The flight is certain, its place or shape is not

- **Boiler room escapes No.3 to 6.** Wilding speaks of one at each end of every funnel, Barrett used those of No.5 and No.6, Cavell that of No.4. Barrett says they were iron ladders on a slant over the boilers, coming out in the main alleyway on E Deck. Plate 322 draws the ladders for No.1 and No.2 only. The others repeat the set of No.2, placed by the doors in the E Deck casing.
- **Top length of all boiler room escapes, A Deck to Boat Deck.** On no plate. The evidence says they reached the Boat Deck, so the ladder below is carried on. The door on the Boat Deck is not drawn.
- **Ladders above E Deck in the engine and turbine casings, `fl_enx`, `fl_tux`.** The evidence is plain that both led to the Boat Deck. Side, slope and turns are a guess. Wilding says the turbine engine room had such ladders too, but no plate shows any below E Deck, so the list has none there.
- **E Deck heads of the electric room and tunnel escapes, `fl_elec_ef`, `fl_tun_ef`.** The trunks are drawn from the tank top to F. By the evidence they reached E, but the E Deck plate draws no box.
- **After tunnel escape, `fl_tua`, `fl_tub`.** The trunk is drawn at y -508 up to F and at y -521 from E to C. On E Deck a row of boxes lies between, and the way through them is assumed.
- **Ash trunk ladders, `fl_tr`.** Drawn for No.2 only. The trunks themselves are drawn for all four, but the orlop and G Deck plates put them 1.4 to 5.6 ft apart.
- **Ash place stairs, `fl_ash`.** No.2 is not drawn on E and No.4 is not drawn on F.
- **Seamen's stair, `fl_sea`.** The plate fills the whole well on D Deck with treads and shows no landing. The landing at the starboard end is assumed.
- **Stairs to the baths, `fl_1b_ef1`, `fl_1b_ef2`.** The E and F plates are 2.7 ft apart along the ship. The height of the half landing, 5.2 ft, was worked out from the length of the two legs.
- **After third class stair, port, `fl_3p_ef`.** The F Deck plate draws it 3 ft further to port than the E Deck plate, where it would stand in a cabin.
- **Post office stair and lavatory stair, `fl_post_fg`, `fl_lav_ef`.** The two plates are 3 to 4 ft apart along the ship. No stair for the post office is drawn on E Deck. The clerks came up the squash stair: the passenger Norman Chambers met them at its head on E Deck with the registered mail (US inquiry, day 13).
- **Stewards' stair, top flight, `fl_stew_boat`.** Not on the 1911 plate. The British report, Wilding and the modern plan all bring it to the Boat Deck.
- **Second class way out, `fl_2x_de`.** The 1911 plate draws a line across the foot. White Star's plan of December 1911 leaves it open.
- **Forward ladders from A Deck, `fl_ab_fp`, `fl_ab_fs`.** The table of Titanic differences has them at y 90 to 98. The plate has y 95 to 102, and that is used because the A Deck plan in the model keeps it.
- **Third class main stair, `fl_3m`.** No arrow is printed. It climbs forward because C Deck has a wall at the after end of the stair and G Deck a locker at the forward end.
- **Spiral stairs.** The plates do not show which way they turn. No door is drawn to the galley spiral on A Deck.
- **Upright ladder from B Deck, `fl_va`.** The B Deck plate draws no foot.

## Staircases built by others

| Staircase | Decks | x | y |
|---|---|---|---|
| Forward first class | Boat, A, B, C, D, E | -14 to 14 | -14 to 4 |
| After first class | A, B, C | -14 to 14 | -262 to -230 |
| Forward second class (`stair2f`) | Boat, B, C, D, E, F. Passes A without a door | -12 to 12 | -358 to -331 |
| After second class (`stair2a`) | B, C, D, E, F, G | -12 to 12 | -429 to -398 |
| Third class dining stair, 20 ft wide | E, F | -13 to 13 | -120 to -88 |

In the JSON with a name: the third class main stairs (C to G), the squash court stairs (D to G) and the stairs to the baths (E to F).

## Lifts

Not in the JSON.

| Lift | Decks | x | y | Grade |
|---|---|---|---|---|
| Three first class lifts | A to E | -9.7 to 10.0 | 3.5 to 11.0 | P |
| Second class lift | Boat to F, not A | -3.0 to 3.0 | -348 to -340 | P |
| Stores lift, 10 cwt | D | -32.2 to -28.0 | -329.4 to -324.0 | P |
| | E | -32.0 to -28.3 | -327.7 to -322.9 | P |
| | F | -32.4 to -28.3 | -331.6 to -323.0 | P |
| | G | -33.5 to -29.2 | -327.6 to -322.7 | P |
| | orlop | -30.3 to -26.3 | -327.0 to -321.5 | P |
| Hoist to the engineers' pantry | D, E | -38.4 to -35.2 | -264.6 to -261.5 | P |
| Mail lift, 8 cwt | G | 15.3 to 19.0 | 117.7 to 121.4 | P |
| | orlop | 14.3 to 18.6 | 117.7 to 121.0 | P |
| Small lifts, 3 cwt, in the officers' pantry and in the restaurant pantry (D to B) | | not drawn | | P, text only |

## Above the Boat Deck and the poop

Not in the JSON.

| Steps or ladder | x | y |
|---|---|---|
| To the raised roofs by the lounge | -31.9 to -29.0 and 29.0 to 31.8 | -161.3 to -158.5 |
| Roof steps, port | -15.4 to -13.2 | -59.4 to -55.4 |
| Roof steps, starboard | 21.1 to 23.5 | -101.6 to -98.9 |
| Smoke room roof, after end | -17.0 to -14.1 and 15.3 to 17.4 | -332.0 to -329.1 |
| Smoke room roof, forward end | -18.0 to -15.8 and 15.1 to 17.2 | -262.8 to -260.0 |
| Compass platform, up forward | -1.7 to 1.6 | -121.9 to -115.4 |
| Docking bridge, up forward | 13.8 to 16.2 | -546.3 to -538.3 |
| Crow's nest: upright iron ladder inside the foremast | 0 | 199 |

The British report says the foremast ladder had its opening on C Deck and another at the lookout cage. The foremast stands at y 199 on the C Deck plan, the forecastle plan and the side view, 11 ft ahead of the break of the forecastle (y 187.5). `web/src/climbs.js` starts the climb at about y 184, in the forward well.

## What hangs on a single stair

Counting only the doors that the plates draw.

| Deck | Place | Its only stair |
|---|---|---|
| F | third class cabins abreast of No.6 boiler casing, y 62 to 117, about 40 rooms | `fl_3b_ef_p` |
| F | third class cabins, y 117 to 168 | `fl_3a_ef_p` |
| F | third class cabins, y 168 to 212 | `fl_3f_ef_s` |
| F | ash ejector rooms of No.2 and No.3 boiler rooms | `fl_ash2`, `fl_ash3` |
| G | floor of the squash court | `fl_sq_fg` |
| G, orlop | post office, and through it the mail, baggage and specie rooms | `fl_post_fg` |
| G | after third class cabins, y -521 to -452 | `fl_3m_fg` |
| G, orlop | cold stores and the dry stores below them | `fl_store_fg` (and the stores lift) |

Stairs that pass a deck without a door: the seamen's stair on D, the stores stair on F, the galley spiral on A, the ash trunks on G.

## Where no stair leads

Every deck can be reached. The script walks from the Boat Deck through the doors and flights and finds every cabin and passage. The few rooms it misses have no door in the traced plans.

No stair or ladder is drawn to the cargo holds, chain lockers, coal bunkers or peak tanks, nor to the fan rooms, the ventilators or the inside of the funnels. None was added.

The turbine engine room has no ladder of its own in the list. On the tank top it opens to the engine room and the electric engine room through watertight doors.

## Looked for and left out

- Small stair in the port vestibule, D to E, y 4 to 12. On the 1911 plate for Olympic, not on Titanic.
- C Deck, y 281 to 285: looks like treads, is the drum of a winch.
- F Deck, x 40 to 42, y 52 to 55: steps down into the swimming bath.
- Two small boxes on G Deck at x -11 and 11, y -452 to -450. Nothing stands above or below them.

## Gaps in the traced plans

Doors and passages that the plates show and the plan files lack. The script bridges them for its walk.

| Deck | Place | What the plate shows |
|---|---|---|
| D | F-ENTRANCE 4 and 6 | the two entrance vestibules, open to the reception room |
| E | F-CORR 11, y -86 and -21 | open to the passages at both ends |
| E | STORE 381, 379, 376, 380 | closed lobbies at the heads of the lavatory, waiters', assistant stewards' and engineers' stairs |
| E | F-STAIR 81 | the ash place of No.4 boiler room with its stair |
| F | T-CORR 6 and 8 | one passage, cut by the drawn centreline |
| F | SQUASHSTAIR 54 and 17, y 130 | no door is drawn between the foot of the squash stair and the head of the post office stair. The clerks' way up shows there was one |
| F | T-STAIRF 303 | has to be opened to the lobby T-STAIRF 117 for `fl_3p_ef` |
| G | COLDPASS 6 and 38 | one passage, cut by the centreline |
| G | LOCKER 131 | the port end of passage COLDPASS 20, with a door to COLDPASS 6 at x -8, y -332 |
| G | T4 17 and T4 15 | the after passage, not cabins. T4 82, T4 87, T6 66 and T6 59 open to it |
| Orlop | x -18 to -13, y -381 to -331 | the passage between the stores, not traced. Doors to every store |
| Orlop | SPECIE 58 | door to the hatch trunk, which has double doors to the mail room |
| Tank top | x -8 to 9.5, y 215 to 220.5 | the foot of the spiral stairs, open to the firemen's passage. Traced as part of the cargo holds |
| Tank top | BOILERROOM1 17 and 19, TUNNEL 11 and 36 | one boiler room. The two tunnel lengths are joined by a watertight door |
| Tank top | ENGINEROOM 2 and TURBINEROOM 3 | joined by a watertight door |

## Heights

The model has 15.5 ft from G Deck to the tank top. Plates 322 and 324 scale to about 20.8 ft from G to the stokehold plates and 22 to 23 ft to the tank top. The ladders follow the model, so the lowest ones are shorter than the real ones.

## Sources

- White Star's 1911 plates 316, 318, 320, 322 and 324, and the first class plan of December 1911.
- British inquiry, report: accommodation, ladderways and crew ladders.
- British inquiry, evidence: Wilding, day 18, q. 19843 to 19925 (passenger ways up, escapes from the boiler rooms, engine rooms, electric room and tunnel). Hendrickson q. 4867 to 4884 (firemen's spiral stairs). Barrett q. 1931 to 1934, 1992, 1993. Cavell q. 4229, 4230. Ranger q. 4027 to 4033, 4109, 4170, 4171. Scott q. 5554 to 5587 (tunnel escape). Boxhall q. 15376 (mail room stair).
- US inquiry, evidence: Norman Chambers, day 13 (stair to the mail clerks' cabins).
- *The Shipbuilder*, Olympic and Titanic number, scans 217 (escapes in every engine and boiler compartment), 297 (galley spiral) and 307 (small lifts).
- A modern measured plan of Titanic, for measurements and for the marks UP and D only.
