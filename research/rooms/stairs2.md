# Forward Grand Staircase: halls on Boat Deck, A, B and C Decks, and the three lifts

Files: `blender/rooms/stairs2.py`, `blender/tex_stairs2.py` (textures `gs_*`), `web_next/src/rooms/stairs2.js` (22 cards), `blender/plans/rooms/stairs2.json` (floor and doorways), entry `stairs` in `blender/plans/old_rooms.json`.
Frame: ship feet, x to starboard, y to the bow, z 0 = A Deck; Boat +9.5, B -9, C -18.

Grades: **P** plan, 1911 text or the company's own picture; **O** photograph of Olympic, or a piece or view of the wreck; **S** later writer; **G** guess.

## Read this first
1. **The wall with the clock stands at y +3.4, not at y 0.** The first model put it at 0. Laid over the plates of all five decks the old staircase is 3.4 ft too far aft on every one; moved forward by 3.4 ft it fits within 0.3 to 1 ft, and Titanic's plan of December 1911 agrees. The outlines in the brief already have it so (Boat Deck wall "about 3.5", lifts from y 3.6). In this file the whole old staircase is moved by `SY = 3.4`.
2. **No wall beside the stairs on A, B and C Decks.** One hall runs round the staircase and the lifts.
3. **Two doors of the first brief are left out:** Boat Deck (-28.7, -7.6) and (28.9, -5.7). Titanic's plan has windows there, no doors. The marks on the 1911 plate are most likely the barrier across the open deck.
4. **C Deck ends at y 21.3 and its port wall stands at x -27.85** (DEC11, and `plans/edits/C.json`, hall 1200). The plate of 1911 has 24.3 and -31.9. On Titanic cabins C-44 and C-46 stand where the plate has an open side to port.

## Sources
| Short name | What | Link |
|---|---|---|
| SB | *The Shipbuilder*, Olympic and Titanic number, 1911: p. 69 staircase and lifts, pp. 106-107 lifts, Fig. 73 (A Deck hall, retouched), Fig. 74 (lifts on D Deck), Plates III and IV | https://archive.org/details/the_shipbuilder_special_numbers_images_201909 |
| DEC11 | White Star's own *Titanic* first class plan, December 1911. Used for facts only (site licence CC BY-NC). Good to about 1 to 1.5 ft | https://shiphistory.org/first-class-deck-plan-steamship-titanic |
| RAU-A | William H. Rau, Olympic, A Deck, 1911; `refs/rau_adeck.jpg` | https://commons.wikimedia.org/wiki/File:Grand_Staircase_aboard_the_RMS_Olympic_(William_H._Rau_1911).jpg |
| RAU-B | William H. Rau, Olympic, Boat Deck, 1911; `refs/rau_boatdeck.jpg` | same photographer, see `research/SOURCES.md` |
| RAU-R | William H. Rau, Olympic, reception room looking to the staircase, 1911; `refs2/d_recep2.jpg` | https://commons.wikimedia.org/wiki/File:1st_Class_D_Deck_Reception_Room.jpg |
| PRE14 | Olympic, A Deck, before 1914, photographer unknown, public domain; `refs/pre1914.jpg` | https://commons.wikimedia.org/wiki/File:Olympic_First_Class_Staircase.jpg |
| WS-GS | White Star's own colour picture of the staircase, about 1911, painted before the room was finished | https://commons.wikimedia.org/wiki/File:Olympic_%26_Titanic_Grand_Staircase.jpg |
| MARS3, MARS4 | Ken Marschall's notes on the wreck, dives of 2001 | https://web.archive.org/web/20100708001151/http://marconigraph.com:80/titanic/cameron/cameron3.html , .../cameron4.html |
| RO-GS | rmsolympic.org, Grand Staircase (1935 sale, C. Wilson, green paint of about 1933) | https://web.archive.org/web/20120409164715/http://www.rmsolympic.org/grand.html |
| TILE-MA | Linoleum tiles of the two ships | https://titanic-ma.weebly.com/floor-patterns.html |
| DNC-2 | Dutch newspaper on the wicker order for Van Vliet, The Hague | https://resolver.kb.nl/resolve?urn=MMKB15:000779048:mpeg21:a00003 |
| WPF | Wikipedia, first class facilities, after Beveridge and others | https://en.wikipedia.org/wiki/First-class_facilities_of_the_Titanic |
| MAT | `research/MATERIALS-FIRST.md` 1.1, 3.7, 3.8 and part 4 | |

How the measures were taken: the cameras of RAU-A, RAU-B, PRE14 and of Fig. 73 were solved from the staircase itself (known steps, posts and rails), and points on known planes were turned into ship feet. RAU-A and PRE14 agree with each other. Fig. 73 fits within about 20 of 1991 pixels, one capital 48. Heights of doors and windows are good to about 0.2 ft, places far from the stairs to about 1 ft.

## Cloth, floor, wood, metal
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Carpet | none | P/O | WS-GS, RAU-A, Fig. 73. **But PRE14 shows a large patterned carpet on Olympic's A Deck to port of the stairs** (edge at x -10.95, dark striped guard to -11.4, pale border with dark scrolls to -12.3, patterned field beyond). It contradicts "none in any photograph" in MAT 1.1. Nothing like it is known for Titanic, so it is told on the floor card and not laid |
| Stair runner | none | O | every photograph |
| Star floor, drawing | star in an 18 in square; stars 6 ft apart in a row, rows 3 ft apart, every other row shifted 3 ft | O | MAT part 4; RAU-A; checked again in Fig. 73 (within about 1 ft) |
| Star floor, place | a star on the centre line at y -13.6, the next row at -16.6 | O on A Deck | RAU-A. Boat Deck, B, C and the parts out of sight: carried on, G |
| Star floor, colours | drawn ground #D9D3C2, dark #3A3733; the page warms it a little, so the mean shown is about #CAC2AB | G | "not bright", MAT 3.7; tones after RAU-A |
| Border line | about 3 in wide, follows the bottom step 0.7 ft in front of it, cuts the nearest stars; plain floor inside it | O | measured in RAU-A. Its way forward beside the well on A, B and C Decks: G |
| Border line on the Boat Deck | runs along the balustrade at x 10.30 to 10.55 | O | RAU-B. Round the curve: G |
| Treads | plain pale linoleum, brass nosing. Documented about #CFC6B2; shown about #C4B89E, between that and the look the owner approved (#BCAC93) | P/S for pale and plain, the exact tone G | WS-GS, TILE-MA |
| Sofas, cloth | plain blue rep, #3F5468 | P for the blue | WS-GS (print #51595C). The weave: G |
| Sofas, form | rolled arms, low straight back, two or three square cushions, short turned feet on castors | O, details G | RAU-B and Fig. 73 show little of them |
| Loose cushions | #46607A, square, piped | P colour, O form | WS-GS, RAU-B |
| Cane tub chairs | by Van Vliet, straw colour #C9A873, blue cushions | P maker, P/G colour | DNC-2, WS-GS. Form as in the reception room, O |
| Swing doors, B Deck | green baize #3F5A3C, brass nails, kick plate and push plate | S, colour G | WPF. Plates: G |
| Oak | honey oak, mean #9A6B3F, polished | P | SB p. 69, WS-GS. Same texture as the released staircase |
| Iron and bronze of the balustrade | iron near black, flowers and medallions gilt bronze | P, O | SB p. 69; still gilt on the wreck, MARS4 |
| Underside of the side flights | pale plaster in moulded frames | O | RAU-A: clearly lighter than the oak beside it. White: G |
| Underside and cheeks of the half landings | the same pale plaster, two moulded frames | G | by analogy with the side flights |
| Ceilings | white plaster | O | RAU-A, RAU-B, Fig. 73 |
| Lift cage | dark mahogany #4F2219, glass roof with ventilator | P | SB pp. 106-107 |
| Lift seat | loose upholstered seat across the back; red plush | P that there was one, G form and cloth | SB p. 107 |
| Lift gates | wrought iron, painted black | O | Fig. 74 (Olympic, D Deck); seen on the wreck, MARS3 |
| Marble of the enquiry counter | pale, warm grey | O that it was marble | MARS3. Veining: G |

## The steps, and the exact place of the flight from C Deck to D Deck
Counted and measured again on 24 December. Heights: z 0 = A Deck (D Deck is -28.5).

| Flight | Risers | Basis | Grade |
|---|---|---|---|
| A to Boat Deck, 9 ft 6 in | 12 to the landing, 7 at each side, 19 of 6 in | RAU-A: twelve can be counted; three steps of the port side flight stand against the wall, 0.489 and 0.499 ft high and 0.90 ft deep. With 6 in risers the solved camera puts the landing at 6.06 and those steps at 7.06, 7.55 and 8.05. With 6.33 in, the old value, they fall between the steps. DEC11 draws 12 and 7 lines | O, P |
| B to A and C to B, 9 ft | 11 and 7, 18 of 6 in | DEC11 draws 11 (B) and 11 or 12 (C) lines, and 7 at each side | P |
| D to C, 10 ft 6 in | 14 and 7, 21 of 6 in | DEC11 draws 13 lines 1.01 ft apart from y -15.5 to -3.4, a fourteenth falls on the edge of the landing; 7 at each side. RAU-R: slope of the string .509, risers of the lowest steps .47 to .53 ft by a fit | P, O |

**In this model** the count is now right on every deck. The landings of the two flights below A Deck stand 6 in too high and that of the A Deck flight 4 in, because the clock wall, the paintings and the rails were fitted to them first and the owner approved that look. To put this right the clock, the landings and the wall below them would all have to come down by that much.

**Flight from C to D, for `recep` and `dlobby`** (their z 0 is D Deck):

| Item | Place |
|---|---|
| Wall with the clock line | y +3.4 |
| Half landing | z 7.00 (-21.50 from A Deck), x -4.5 to 4.5, y -2.5 to 3.4 |
| Side flights up to C Deck | 7 risers of 0.500 ft, nosings at x +-4.5 to +-10 every 0.917 ft, y -2.45 to 3.4 |
| Main flight | 14 risers of 0.500 ft, 13 goings of 1.00 ft, top nosing y -2.6, lowest nosing at the centre y -15.6 (DEC11 -15.5, RAU-R -15.5 to -16.0) |
| Oak post with the candelabrum | centre x 0, y -14.7, on the first tread |
| Well posts and square columns | x +-10, y -2.5 and y -12.4 |

## Halls, walls and fittings
| Item | Value | Grade | Basis |
|---|---|---|---|
| Outlines of the four halls | see `plans/rooms/stairs2.json` | P | SB plates and DEC11 together, about 0.5 to 1 ft |
| Windows, Boat Deck | port y -25.1, -17.7, -11.8, -6.0, +0.3; starboard -19.6, -13.5, -6.3, -0.3 | P place, O form | DEC11; RAU-B: clear width 2.45, sill 3.3, spring 6.9, crown about 8.1 |
| Windows, A Deck | y -17.4, -5.9, -0.2 on both sides, one in each vestibule; two in the aft wall at x -19.0, -14.1 | P place, O form | DEC11, Fig. 73. Heads 0.75 ft lower to suit the ceiling |
| Promenade doors, A Deck | y -12.0, one leaf with a round light | P place, O form | SB plate, DEC11, Fig. 73 |
| Vestibules, Boat Deck and A Deck | inboard walls x -22.0 / 21.4 (Boat), +-21.9 (A); outer doors Boat x -25.4 aft and y -26.0 side; A x +-24.7 aft | P | DEC11, SB plates. Glass above, panels below: G |
| Doors to the officers' quarters | x +-11.75, 2.0 ft wide | P that they were there | DEC11, both sides. RAU-B measures Olympic's at 12.14; moved 0.4 ft inward so that they meet the doors of `officers` |
| Panels and pilasters beside the clock and on the Boat Deck's forward wall, A Deck wall at y 4.4 | measured one by one | O | RAU-A, RAU-B |
| All other panels | bays of about 4 ft between fluted pilasters | G widths, O style | |
| Columns, Boat Deck | outer pairs at (+-20.2, -8.7) and (+-20.2, -18.4) on carved pedestals; two on the after posts of the balustrade at (+-2.6, -22.6); two at (+-10, -23.8) | O | RAU-B. The first model had urns on the two after posts |
| Columns, A Deck | four under the cross beam at y -23.8, x +-10 and +-4.05; pairs at the side flights at (+-10, -10.4 +-.42) | O | RAU-A, Fig. 73. No column stands under the after corners of the well at (+-10, -17.5): the photograph shows the floor there; the painted pictures (Fig. 73, WS-GS) have one |
| Capitals | small Ionic, volutes at the four corners, carved neck | O | RAU-A at full size |
| Urns on the posts | 1.36 ft high: square plinth, scrolled foot, row of beads, four low and four tall acanthus leaves, pine cone | O | RAU-A at full size |
| After end of the well | part of a circle: middle at y -13.96, radius 8.99 ft, corners at (+-8.15, -17.75), farthest point y -22.95 | O | RAU-A (radius 9.0, middle -14.1), RAU-B (farthest point about -22.65); DEC11 has the same form |
| Beam round the well | underside .85 ft wide between mouldings at z 8.42; carved frieze to the hall and a hollow one to the well | O | RAU-A |
| Posts of the Boat Deck balustrade | x +-10: y -2.5, -9.95, -17.75; curve: x +-8.15 and +-2.6 | O | RAU-B, fitted together with the camera, about .3 ft |
| Slatted cases by the Boat Deck columns | 1.9 ft wide, 3.8 ft high | O form | RAU-B. That they held heaters: G |
| Boat Deck ceiling | cross ribs at y .4, -2.85, -6, -9.6, -12.7, -15.5, -18.3, -21.2, -24.2; a beaded line in every field; two oak beams each side with a carved band. No beam across the hall aft of the dome | O | RAU-B |
| Opening of the dome | oval, 19.4 ft across and 25 ft fore and aft, middle at y -10.4; oak ring with a carved band from 18.4 to 18.95, white cornice with 120 dentils to 19.98 ft | O | RAU-B and PRE14 give the same heights within .1 ft |
| Glass and ironwork of the dome | springs at 19.98 ft, 17.2 by 22.8 ft; 24 ribs at equal steps round the rim; small ovals on the rim in every other bay with a line of leaves above, ovals and octagons in turn between them, small rings on the ribs; an octagon stands abeam, an oval over the clock | O | RAU-B, PRE14. The first drawing had 16 bays. Rise of 4 ft: fitted (3.5 to 5 would do); crown and everything above the middle of the large panels: G |
| A Deck ceiling | rectangular fields, ribs both ways, moulded panel aft of the cross beam | O | Fig. 73. Farther out: G |
| B and C Deck ceilings | large sunk panels with a stepped frame and an inner line, notched corners before the lifts | O for the form | Fig. 74 shows D Deck. Lay-out: G |
| Lamps, Boat Deck and A Deck | bowls of strung beads in gilt frames on a short neck, drop about 1 ft; Boat Deck rows at x +-13.2 and +-16.9, y -1.25, -7.7, -14, -19.8, one at (+-7.7, -21.6) | O | RAU-A, RAU-B; Titanic wreck, MARS3 and MARS4. Places: about half read off, the rest carried on in the same rows |
| Lamps, B and C Deck | cut glass bowls in gilt frames | O form | Fig. 74; wreck. Number and places: G |
| One bowl lamp under the middle of each half landing | beaded under the Boat Deck flight, cut glass under the two below | O under the last landing above D Deck, G on A, B and C | RAU-R, the reception room photograph below; the upper ones by analogy |
| Paintings on the landings | ruins on A Deck, bathing nymphs on B Deck | S | RO-GS, list of 1935 for Olympic. Both pictures are our own |
| Lifts | R. Waygood and Co., three side by side, cages 5 ft 4 in x 6 ft x 7 ft, A to E, 37 ft 6 in, 100 ft a minute, 15 cwt, collapsible gates with electric lock, car switch with loose handle, round steel runners | P | SB pp. 106-107 |
| Lift fronts on A, B and C | arches 3.04 ft wide 6.7 ft apart, keystones, pilasters, three pediments (rounded in the middle with a shield) | O | Fig. 74 (D Deck, 9.6 ft high), lowered to fit. That these decks looked the same: G |
| Brass plate "Elevator No. 1" (2, 3) | on the pilaster beside each lift | O | wreck, MARS3. Exact place: G |
| Floor indicator | none | | not mentioned in any source |
| White lift sign | plate about 9 x 3 in standing out from the side of the lift trunk at 7.85 to 8.08 ft, black letters | O on A Deck to starboard | RAU-A at full size: ELEV can be read, the rest stands behind a column. ELEVATORS, and the same plate to port and on B and C Decks: G |
| Brass letters "A DECK" | separate letters on the oak | O | wreck, MARS3. Place on the sides of the lift trunk, height 5 in, and "B DECK", "C DECK": G |
| Sofas and chairs | 22 sofas, 33 chairs | P for number and place | DEC11, all four decks |
| Upright piano, Boat Deck | port forward corner, at 45 degrees | P place | DEC11. Oak case: G |
| Enquiry office | open counter 16.2 ft long, purser's door forward of it | P | DEC11, SB plate. Seven bays, height 3.4 ft, name boards: G. Heavy oak surround, marble and gilt queue rails: O, wreck, MARS3 |
| Palms | none | | no picture or plan of these halls shows any |

## State on 24 December, 17:45: ready for the final light
**Room id `stairs2`, quality .62.** The light of 16:41 is of an older state and is not to be used.

**Changed after 16:45, from the photographs** (four cameras solved, see `research/making/stairs2.md`): two columns on the after posts of the Boat Deck in place of urns, round after end of the well with its own beam, oval dome opening with a carved ring, the ironwork of the dome drawn again with its 24 ribs, no beam aft of the dome, posts and columns moved by up to 0.9 ft, carved urns and Ionic capitals, lamps on a neck, the lift sign.

**Mended earlier in the day**
- Post panels and door leaves are lit on all sides (`evened` in the room file: a side of a repeated shape that saw no light where its first copy stands takes the light of its other sides). No face near a visitor is turned away any more: red test on all four decks, only specks of a few pixels left. (The red field over the B Deck landing in that test is the page's own closing lid, not a wall.)
- Risers of the side flights, tread ends of the main flight, the strip under the strings, the ends of the lift casing and its cornice, frames of the enquiry counter, the lining behind the settees.
- The grain runs on round arches. The wicker armchairs are those of the reception room, in the halls' blue cloth.
- Light: lamps of A, B and C Deck lowered (57 Boat; 64, 100 and 215 on A; 150 and 205 on B and C; 58 under the half landings; dome 3250). Against the approved pictures of the old staircase the middle brightness is now 1.16 to 1.38 times on the Boat Deck and A, 1.5 times on B.
- What the bright reception room sends up through the opening in the floor of C Deck is a lamp of its own (500, seen by nobody). The wall under the clock now has the same brightness on both sides of the join; before it was five times darker above.
- Doors between B Deck hall and entrance lobbies: the leaves stood behind the page's dark plate and looked black. They stand further out now, and their panes are the same dimmed glass as the window between them (G).
- Ten unseen steps below the landing carry a visitor who goes down to the reception room until the page has changed rooms.

**Walked on the page** (`t/walk_s2.mjs`, private copy of the page on 5401)
- Boat Deck to D Deck and back by every flight, port and starboard: goes through. This needs `recep` lit again without its stand-in for C Deck; tried with a private copy of `rooms/recep.py` (`UPPER=False`), and its opening and mine join by themselves.
- Lifts: one car stands open on each deck (A port, B middle, C starboard); one can walk in and out. The other gates are shut.
- Doorways that work both ways: promenade (4), lounge passage and four to A1, all to B1 (8), two to C2, two to the Boat Deck.
- Doorways with nothing behind them yet: B aft (+-12.45, -28.1) want `deckB2`; C aft (-25.45 and 25.75, -29.8), C port (-27.85, -16.85 and -1.95), C starboard (32.7, -1.95 and -5.8) and the enquiry counter want `deckC3` with the doorways of the present plan (the trial of 15:15 has none of them). `decks.py` finds a room behind every one.
- The veiled door from the old staircase to A1 is gone as soon as `stairs2` is there. One looks straight down the white passages.

**What the coordinator has to change when it goes on the page**
- `stairs2` and a newly lit `recep` go on together. In spaces.js: `recep` loses its first `through` (to the old `stairs`) and the two cards `r-purser` and `r-andrews`, which are here now; the old `stairs` entry and its loader in world.js go. `stairs2.js` has no `through` of its own any more.
- `nav.bin` has to lie beside the final room file (from `public_try/stairs2`, or run mknav again).
- If the id becomes `stairs`, `plans/rooms/stairs2.json` becomes `stairs.json`, and the links of `baths`, `b64`, `lounge` and `boatdeck` follow.
- The dark plates behind shut doors (web_next/src/doors.js) stop .5 ft below the door now; nothing left to do there.

**Open**
- One look and one walk on the page after the final light (arrival place, 21 markers, one flight, one lift); the walks above were made before the last corrections, which moved posts and columns by less than a foot.
- The landings stand 4 to 6 in too high on three flights, as in the approved staircase.
- No floor indicator for the lifts, since no source names one. The paintings on the landings are my own.
- RAU-B still differs from the model by up to 26 of 2,040 px near the photographer: the after rail stands about .2 ft off.

## Neighbours that do not fit yet
| Space | What does not fit |
|---|---|
| `boatdeck` | the entrance house is drawn from y -33 to 0; it should be -28 to +3.4. Windows and outer doors differ too. A newer file, `boatdeck_new`, has it right |
| `gym` | its forward wall stands about 5 ft aft of this space's aft wall. The gymnasium door in the starboard vestibule is therefore a fixed leaf |
| `officers` | doors at x +-11.4; these stand at +-11.75. They meet well enough to walk through |

## What each picture was used for
| Picture | Use |
|---|---|
| `research/pages/261_full.jpg` (Fig. 73) | A Deck: windows, door, columns, beams, ceiling, lamps |
| `research/pages/262_full.jpg` (Fig. 74) | lifts, gates, ceiling pattern and lamps of the lower decks |
| `research/pages/300_full.jpg` | text on the lifts |
| `refs/rau_adeck.jpg`, `refs/rau_boatdeck.jpg`, `refs/pre1914.jpg` | everything near the stairs |
