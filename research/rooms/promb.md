# B Deck, open parts forward and aft (space `promb`)

Files: `blender/rooms/promb.py`, `blender/rooms/_prom.py` (pieces shared with A and C Deck), `blender/tex_prom.py`, `web_next/src/rooms/promb.js` (12 cards), `blender/plans/rooms/promb.json`. Grades as in prom.md. y in ship feet, z from B Deck's floor.

## Sources
| Short name | What | Link |
|---|---|---|
| BARKER | Thomas Barker, Titanic, looking aft and down from the Boat Deck, 11 April 1912 | https://commons.wikimedia.org/wiki/File:Poop_Deck_from_Boat_Deck.jpg |
| CHERB | Titanic from the port quarter, 10 April 1912 | https://commons.wikimedia.org/wiki/File:Titanic_in_her_way_to_Cherbourg.jpg |
| DOCK | Robert Welch, Titanic in the Thompson dry dock, 1912, port quarter | https://commons.wikimedia.org/wiki/File:RMS_Titanic_in_Thompson_Graving_Dock.jpg |
| STUART | as in prom.md, starboard side | |
| RAU | William Rau, Olympic's after decks, June 1911 | https://commons.wikimedia.org/wiki/File:Steamship_Olympic_after_deck_with_New_Jersey_shoreline_in_background_LCCN2002721357.jpg |
| Plan | 1911 plate with `plans/edits/B.json` | |

How it was measured: on CHERB upright lines are upright, so one fit along the ship serves, calibrated on A Deck's pillars. It puts the end of A Deck's bulwark at y -382.0 (plan -380.2) and the end of B Deck's at -416.3 (plan -415.4), so the places below are good to about 2 ft. On STUART the first fit leaned; the new one (`side3.py`) holds window edges upright.

## After end, second class
| Item | Value | Grade | Basis |
|---|---|---|---|
| Side aft of the restaurant and the café | open over a solid white bulwark as high as A Deck's | O, Titanic | CHERB, DOCK, STUART |
| Forward end of the opening | plating swept down to the rail in a curve, top about y -341.5, foot about -348.5 | O, Titanic | CHERB, STUART |
| Pillars | slim, white; y -356.6, -365.7, -374.7 (midway between those of A Deck), one at A Deck's corner about -379.6, one more under its slanting after edge about (43.8,-381.4) | O, Titanic | CHERB, DOCK. The last one: G for its place across the ship |
| After end of the opening | no second curved plate: A Deck's bulwark simply ends and B Deck's runs on, straight, to y -415.4 | O, Titanic | CHERB, DOCK. STUART can be misread here |
| Upper edge | straight, about 4.5 ft over the rail | O, Titanic | STUART |
| Gangway doors in the bulwark | y -348.2 and -357.4, 4.75 ft wide; folding one at y -399, 10 ft wide; both sides | P | `shell_doors` |
| After entrance, starboard wall, from aft forward | window with rounded corners and six lights, round lamp beside it, seat against the wall, door with a white sign plate above it | O, Titanic | BARKER; words cannot be read |
| After entrance, port wall | two tall windows towards its after end | O, Titanic | DOCK |
| After edge of the deck | open white rail of five rods under a thick round teak handrail, low plate at its foot | O, Titanic | BARKER |
| Seats | teak slats, dark cast ends with scrolls | O, Titanic | BARKER |
| Smoking room, after wall to port | white, with two tall dark openings, windows or doors | O, Titanic | DOCK |

Walls of the houses: outlines in `plans/rooms/stair2f.json`, `stair2a.json`, `smoke2.json`, `cafe.json` and `plans/B.json`.
Doorways to answer: `cafe` (36.48,-339.2); `smoke2` (-0.38,-394.7); `stair2f` (-27.2,-348.2), (-27.2,-355.7), (27.4,-347.5), (27.4,-355.6); `stair2a` (-9.2,-410.2), (9.6,-409.5); `deckB` (-21.75,-402.5), (22.15,-402.5), (16.68,-426.56).

## Forward end, first class
Wall across at y 100.6 with one window at x 39.7 (B-16, B-17), house sides at x 31.25 with windows at y 105.3, 111.4, 117.4, house front at y 124.2 with windows at x 26.3, 18.1, 6.3 (all 1.75 ft wide, sill 3.8, 2.92 high, brass) (plan edits). Three white pillars at the side, solid bulwark round the front, curved plate at the after end of the opening (O, STUART). Bulwark front about y 133.4 with a gate at x -11.78; doors in the bulwark at y 112, 4.5 ft wide (P). Doorways: `deckB` (12.45,124.23), (-12.45,124.23), gate (-11.78,133.48). Stairs from A Deck: fl_ba_p, fl_ba_s, with their `climbs` kept here.

## Built, where the sources left something open
| Item | Value | Grade |
|---|---|---|
| Space | from y -339.75 (after wall of restaurant and café) to -380.2 (end of A Deck above), and from y 100.92 to 124.5 forward; the parts open to the sky are drawn with the Boat Deck | P |
| Height | 8.70 ft to the plating, 7.87 under the beams, beams on the ship's frames 3.03 ft apart | P |
| Smoking room windows, outside | pairs with a post between, six panes each, dark wood | G, after an inside view of Olympic's (O) |
| Plate over the entrance doors | white, "2nd Class Entrance" | place O, Titanic (BARKER); words G |
| Round lamp on the wall | glass disc in a dark ring with two bars | place O, Titanic (BARKER); form G |
| Seats | long teak slats on three dark supports with scrolls | O, Titanic |
| Chairs of the second class | the pattern of A Deck without star and name holder, a little narrower | that there were some P (White Star's brochure); pattern and places G |
| Rug | as on A Deck | O by the seller's account; that second class had the same G |
| Chairs folded against the wall | several deep | O, Titanic, second class Boat Deck |
| Paint, planks, rail | as A Deck | by analogy |
| Doors in the bulwark: hinges and clamps | | G |

The private promenades of the parlour suites belong to the suites.

## State on 24 December, 17:45
Finished, ready for its final light at .61. 15,176 triangles in the main shape, 41,248 in repeated shapes, 1.35 MB, 11 doorways. Trial at .1 of 16:41 looked at on the page by day (12 markers) and by night with the lamps patch; doorways walked both ways, both flights to A Deck climbed.

## Open
1. The leaf of the café's back door (36.48,-339.2) belongs to `cafe`; from this side it must be white and panelled.
2. No photograph taken on this deck is known to us.

**Corrected on 25 December 2026 from STUART.** Two white pillars at the side forward, y 110.4 and 116.5; gangway door in the bulwark at y 113.4, 4.5 ft wide; swept plating from y 101.9 to 110.4. Where a number further up differs, these hold.
