# D Deck lift lobby, last flight down to E Deck and stair to F Deck (space `dlobby`)

Files: `blender/rooms/dlobby.py`, helper `blender/rooms/_dlobby_stair.py` if present, `web_next/src/rooms/dlobby.js` (10 cards), `blender/plans/rooms/dlobby.json` (floor and doorways). Many shapes are taken straight from `rooms/stairs2.py` and `tex_fix_stair.py`, so those two have to stay beside it. State: see the end of this file.
Frame: ship feet, x to starboard, y to the bow, z 0 = D Deck; E Deck -9, F Deck -17.5. org [0, 0, -38]. The wall with the clock, and so the lift trunk, begins at y +3.4.
Grades as in `stairs2.md`: P plan or 1911 text, O photograph of Olympic or the wreck, S later writer, G guess.

## Sources used
| Short name | What | Link |
|---|---|---|
| DEC11 | White Star's *Titanic* first class plan, December 1911, facts only, good to 1 to 1.5 ft | https://shiphistory.org/first-class-deck-plan-steamship-titanic |
| SB | *The Shipbuilder* 1911, plates of D, E and F Deck; Fig. 74 (lifts on D Deck) | https://archive.org/details/the_shipbuilder_special_numbers_images_201909 |
| RAU-R | William H. Rau, Olympic, reception room looking to the stairs, 1911; `refs2/d_recep2.jpg`, camera solved from the staircase | https://commons.wikimedia.org/wiki/File:1st_Class_D_Deck_Reception_Room.jpg |
| REPORT | British inquiry, description of the first class: main stairs and lifts reached E Deck, reception room with staircase 83 ft long | https://www.titanicinquiry.org/BOTInq/BOTReport/botRepAccomo.php |
| WP-GS | Wikipedia, no citations given there: on E Deck the flight was narrower, straight, in the same oak and iron; a modest single flight led to F Deck | https://en.wikipedia.org/wiki/Grand_Staircase_of_the_Titanic |
| BEV | modern plan after Beveridge, facts only | see `research/SOURCES.md` |

## Measured
| Item | Value | Grade | Basis |
|---|---|---|---|
| Main flight from C Deck | 14 risers of 0.500 ft and 13 goings of 1.00 ft from the landing (z 7.00, edge y -2.6) to the lowest nosing at y -15.6; then 7 risers of 0.500 ft at each side up to C Deck. Table and basis in `stairs2.md`, "The steps" | P, O | DEC11, RAU-R |
| Open wells beside the foot | x +-6.5 to +-10, y -12.4 to -2.5; the posts stand 9.9 ft apart | P, O | DEC11 9.9, RAU-R 9.96, BEV 9.1. `recep` has only 7.9 |
| Square fluted oak columns on those posts, rail top 2.9 to 3.2 ft, same ironwork | | O | RAU-R |
| Side flights down | 6 steps from the post inwards, first riser at x +-9.7, going 1.0, landing between x +-4.7, y -2.9 to 3.4, z -3.18 | O for the start at the post, P for the rest | RAU-R: the rail begins at the post with a steep swan neck. The E Deck plan draws the steps from 8.2 to 3.85 |
| Wide flight to E Deck | 11 risers of .529 ft, top riser y -2.9, going .9, foot y -11.9, x -3.3 to 3.3, straight, no rail in the middle | P, S for no middle rail | SB, DEC11, WP-GS |
| Stair E to F | 19 risers of .447 ft: 8 towards the bow from y -11.6 to -5.7 at x -9.4 to -3.9; half landing x -10.4 to -3.5, y -5.7 to 0, z -12.58; 11 to starboard at y -5.8 to 0, foot at x 5.1 to 5.7 | P | SB, DEC11 |
| Oak wall under the half landing | a tall framed panel in the middle, 2.9 ft wide inside, z -.05 to 4.8, carved sides, a festoon above it to z 5.7; flat pilaster strips and tall oak panels beside it. What the panel held cannot be made out | O | RAU-R |
| Bowl lamp under the middle of the half landing | 1.2 ft wide, z 5.6 to 6.7 | O | RAU-R |
| Lift gates | two leaves with their halves of the round head, sliding back behind the front; two open arches in Fig. 74 show neither leaf nor head | O for the picture, L for the sliding | Fig. 74 |
| Cages | dark mahogany, glass roof, lamp, movable upholstered seat, collapsible gate with an electric lock, 100 ft a minute | P | SB p. 107 (scan 300) |
| Landing on E Deck | three lifts side by side, open forward on the cross passage y 11 to 20 | P | SB, plan of E Deck; the plain white front with the same gates: G |
| Lift fronts | openings 3.28 ft wide, 6.7 ft apart, crown 6.8, pilasters to 7.4, entablature to 7.9, pediments to 9.2, cornice 9.6 ft | O | Fig. 74 |
| Lobby floor and ceiling | star floor; the white strapwork ceiling of the reception room carried on | O, S | Fig. 74, TITANIC-DIFFERENCES |
| Outer walls of the lobby | pale; white Jacobean panelling as in the reception room | O that they are pale, G for the pattern | Fig. 74 |
| Double doors to the vestibules | y 5, about 4.8 ft wide, two leaves | P, two leaves S | DEC11, BEV |
| Arched openings | y 15.6 to 23.8 in the walls at x -18.7 and 17.3 | P | DEC11 |
| Seats | five sofas, three chairs, places in `d_plan` of `plans/rooms/dlobby.json` | P | DEC11 |
| More columns | (+-18.4, 3.5), (+-18.4, 9.7), (+-10.3, 18.8) | S | BEV |
| Hat and coat hooks on the bulkhead facing the lifts | | P, as a proposal | TITANIC-DIFFERENCES, Andrews' notes |

## What other spaces have to change for it
**`recep`** (nothing changed there by me):
1. Move its copy of the staircase 3.4 ft towards the bow, and set the posts of the wells beside the foot 9.9 ft apart (y about -12.4 and -2.5).
2. Take out its lobby walls beside the lifts (`XL` 23.7, `YL` 9).
3. Leave its floor open beside and under the stairs, x -10 to 10, y about -12.4 to -3.2, and take out the closed box below it at z -9.
4. Be open to `dlobby` from x -29.5 to 28.95 at y -3.2, with a wall outside of that.
5. Offer a `well` opening in its ceiling to `stairs` (centre 0, -3.35, z 10.5; 20 by 13.5 ft) and one in its floor to `dlobby`.
6. Drop its own C Deck walls and floor in favour of the halls of `stairs2`. Of its cards, `r-purser` and `r-andrews` are now told in `stairs2`; `r-gate` and `r-well` belong to `dlobby`.

**`deckE3`**: the starboard well looks down into a bay (x 3.7 to 9.8, y -12 to -3.3) that this section now draws as part of its corridor, with a ceiling. The bay should go to `dlobby`; then `deckE3` has to be cut and baked again.
**`deckF3`**: room 27 has a closed wall at y .4 where the lowest flight had an open balustrade on its bow side. To be opened only if that section is baked again anyway.

## recep staircase, final
Built 24 December in `rooms/recep.py`; the drawing code is `blender/tex_fix_stair.py` (its own frame: the wall with the clock is y 0; `SY` = 3.4 moves it to ship feet). All numbers below are ship feet, z from D Deck. Basis: Rau's photograph of Olympic's room, 1911, solved again with these places (posts, steps, rails, columns and lamps fall within 6 pixels of 1920), the plan of December 1911, and the step count in `stairs2.md`.

| Item | Final value |
|---|---|
| Wall with the clock | y 3.4 |
| Half landing | z 7.00, x -4.5 to 4.5, y -2.5 to 3.4 |
| Main flight | 14 risers of .500, 13 goings of 1.00. Nosing t (0 at the landing, 13 at the foot): z = 7 - .5t; y = -(2.6 + t) + 1.87 (t/13)^1.3 (x/w)^2 with w = 4.15 + 4.6 (t/13)^2.2, at most 9.4. Lowest nosing: y -15.6 in the middle, -13.35 at x +-9.6 |
| Line of the outer strings | Bezier curve (4.15,-2.6) (4.18,-8.63) (4.34,-8.31) (9.68,-11.69), mirrored |
| Outer handrails | 3.2 above the nosings to y -10.2, then a swan's neck down to z 4.5, level into the square column at (+-9.9,-12.0) |
| Middle handrail | 3.1 above the nosings to y -13.1, then down to z 3.74 into the post of the candelabrum |
| Post of the candelabrum | centre (0,-14.6), half width .50, top 3.71 |
| Side flights up to C Deck | 7 risers of .500, nosings x +-4.5 to +-10 every .917, y -2.45 to 3.4 |
| Posts of the wells | centres (+-10,-2.5) and (+-10,-12.4), top 3.23; square fluted oak columns on them to z 9.25 |
| Rail along the wells | x +-10, y -2.9 to -12.0, top 3.2 |
| Opening in the floor | x -10 to 10, y -12.4 to -3.2 |
| Edge of the opening overhead | from column to column, swelling aft to y -14.2 in the middle: y = -12.4 - 1.8 (1 - (x/10)^2). White moulding towards the room, oak towards the stairs, z 9.2 to 10.5 |
| Down: side flights | 6 risers of .53 inwards from x +-9.7, going 1.0, landing x -4.7 to 4.7, y -2.9 to 3.4, z -3.18 |
| Down: wide flight | 11 risers of .529 aft from y -2.9, going .9, foot at y -11.9, x -3.3 to 3.3 with its rails along both edges |

**For whoever draws `dlobby`:** as soon as `web_next/public/dlobby/room.json` exists, `recep.py` leaves out its stand-in for the lobby and the flight down, opens its edge at y -3.2 and offers two doorways to `dlobby`: `open` at y -3.2 from x -29.5 to 28.95, 9.6 high, and a `well` in its floor, centre (0,-4.5,0), 20 by 15.8 ft. It has to be lit again then. The stand-in (from `if not LOBBY:` on) can be taken over as a start. In the photograph a white column stands at about (+-16.2,-1.1) beside the lifts.
**For `stairs2`:** (1) the shift of 3.4 ft in its `through` entry for `recep` becomes 0 once this version of `recep` is on the page: the two have to go out together. (2) Its opening in the C Deck floor ends at y -10.1; below, the posts stand at -12.4 and the photograph shows the edge swelling to -14.2. `recep` closes the strip between with a plain white soffit at z 10.46.

## Built on 24 December
| Part | What stands there | Grade |
|---|---|---|
| Lobby, D Deck | one hall from the stairs to the cabin wall, y -3.2 to 27.05; port wall x -29.5, starboard 28.95, narrower ahead of y 11.85 (x -18.4 to 18.05) | P, DEC11 |
| Lift front | three arches 3.28 ft wide and 6.8 ft high, 6.7 ft apart, pilasters, entablature 7.4 to 7.9, pediments to 9.1, the middle one round with a shield; since 25 December the middle car waits here with moving gates, the other two gates are shut; the ways are painted light grey so that the gates stand out as in the picture; carved cartouche 1.66 by 1.2 ft that laps over the round pediment (`tex_lift.py`), measured 1.68 by 1.2 ft in the picture. In the picture the pilasters are much lighter than the wall: paint or light cannot be told, kept oak | O, Fig. 74 |
| Pale walls | fluted pilasters in pairs, tall plain panels, deep entablature with roses | O that they are pale and have pilasters (edge of Fig. 74); lay-out G |
| Arched openings | flat ellipse 6 ft wide, 7.1 ft high, moulded edge, keystone | P place and width; form G |
| Doors to the entrance halls | pairs of mahogany leaves with bronze grilles, brass handles and push plates | P place; O form (wreck, MARS4); that such doors hung here G |
| Floor | star tiles as above; one row lies in front of the lift gates | O, Fig. 74; colours G |
| Ceiling and lamps | white strapwork and bowls of the reception room carried on | O form, Fig. 74; lay-out S and G |
| Columns | square white columns under white beams at (+-19.0, 3.5 and 9.7) and (+-9.95, 18.8) | S, BEV |
| Sofas and chairs | five sofas, three cane chairs | P place, DEC11; blue cloth as above, G here |
| Hat and coat hooks | two mahogany boards with six brass hooks each, x +-5.15 to +-7.85, 5.5 ft up | proposed in Andrews' notes, P; that they were put up, form and number G |
| Wall under the half landing | tall framed panel, carved sides, garland above, flat strips and tall panels beside it | O down to about z 0 (edge of RAU-R); below G. What the panel held cannot be seen |
| Flight to E Deck | six steps inward from each side, landing z -3.18, eleven steps aft without a middle rail; oak, iron and gilt as above | P steps; look S (WP-GS) |
| Hall on E Deck | x -9.7 to 10.1, y -19.8 to 2.7, white panelled walls, linoleum with small dark diamonds, two lamps | P walls and openings, O corridor walls white (passenger's letter); lamps and panels G |
| Stair to F Deck | 8 steps, half landing, 11 steps; white walls, plain rails, two wall lamps | P steps; finish G |

**The claim on E Deck is larger than the one reserved this morning**: it takes the bay under the starboard well as well, up to x 10.1. The open doorway to `deckE` is therefore at (10.1, -16.0, -9), 7.0 wide and 6.9 high, and no longer at (-0.2, -16). `deckE3` has to be cut and lit again for it.

**One line in `recep.py`** has to change with it (the doorway must reach down to the landing under the stairs, and the opening in the floor must end where the lobby begins):
`if LOBBY: portal(lambda u,v,d:(u,YF-d,v),-XP,XS,13.3,'dlobby',z=-3.7,kind='open'); PORTALS.append(dict(c=[0.,-8.15,0.],u=[0.,1.],n=[0.,0.,1.],w=20.,h=8.5,to='dlobby',k='well'))`
Also worth adding there: along the wells (x +-10, y -12.4 to -3.2, z 9.1 to 9.8) RAU-R shows a white beam with roses and scrolls. This room draws it forward of y -3.2.

## Open
State 24 December, 17:52: **ready for the final light, quality .62** (id `dlobby`, exposure 2.4 in the file). 170,700 triangles, 43 lamps, 9 doorways, 10 cards; trial light at .1 without errors, in `web_next/public_try/dlobby` with its walking map.
Walked on the page with a private copy of `recep` that has the line above: D to E by both flights, E to F and back, lobby to the reception room and back, round the lifts, and all seven doorways into the deck sections, out and back.
- `recep` has to be lit again with the line above, otherwise a white stand-in lies over the opening in its floor.
- `deckE3` has to be cut and lit again for the larger claim on E Deck. Until then its old wall at x -0.11 still stops the visitor in the hall, at about (0.1, -18.4).
- After the light: walking map, one look at the arrival place and the ten markers.
- `research/making/dlobby.md`, `keep/making/dlobby/` and the cameras of Fig. 74 and of RAU-R in this frame are still to be made.
- Hooks, colour of the seats, mouldings of the arches, lamps and panels on E Deck, finish of the stair to F: guesses, said so on the cards.
