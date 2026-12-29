# The second class smoking room (`smoke2`), B Deck, with its bar and lavatory

Frame: feet, x starboard, y towards the bow, z up from B Deck. Page origin `[0, 0, -18.5]`. The room runs from y −358.75 to −388.05, between bar and lavatory to −394.7. Sides x −30.95 and 31.1, ceiling 8.6.

Grades: P plan or period text, O Olympic, S later writer, G guess.

Sources
- **SB** *The Shipbuilder*, June 1911, p. 98: 36 ft by 62 ft, above the library; "a variation of the Louis Seize period"; panelling and dado of oak relieved with carving; furniture of oak in "plain dark green morocco leather"; floor of "linoleum tiles of special design". <https://archive.org/details/the_shipbuilder_special_numbers_images_201909>
- **PL** Deck plan of B Deck, 1911, in SB (`research/plans`): "Smoke Rm. Bar", "Smoke Rm. Lav.", three ventilation shafts behind the forward wall, door signs.
- **BL** Bedford Lemere & Co., Olympic, 1911, National Maritime Museum G10778, looking to port. Public domain. <https://commons.wikimedia.org/wiki/File:Second_Class_Smoking_Room_on_the_%27Olympic%27_(1911)_RMG_G10778.tiff>, <https://www.rmg.co.uk/collections/objects/rmgc-object-20502>
- **RW** Robert Welch, Olympic, May 1911, H1502, looking forward and to starboard. Public domain. <https://commons.wikimedia.org/wiki/File:2nd_Class_Smoking_Room.jpg>
- **DB** White Star brochure for both ships, Danish edition, Library of Congress. <http://hdl.loc.gov/loc.wdl/wdl.11257>
- **BE** Lawrence Beesley, *The Loss of the SS Titanic*, 1912, chapter 3. <https://www.gutenberg.org/ebooks/6675>
- **TM** Floor patterns collected by a model maker: "no confirmation" for this floor. <https://titanic-ma.weebly.com/floor-patterns.html>

## Things to know
1. No photograph of Titanic's own room is known to us. Whatever is photographed here is Olympic's.
2. **Both cameras were solved.** BL: eye at (29.79, −367.33, 4.88), yaw 1.712, picture 68.9° wide. RW: eye at (−29.04, −383.41, 4.8), yaw −.869, 69.4° wide. The two pictures agree on every wall, column and window.
3. **The colours of the floor are not on record.** `FLOOR='green'` in `rooms/smoke2.py` is a guess to go with the chairs; `'red'` gives the other one. "Red linoleum tiles" in our own work list has no source.
4. The pattern was flattened from BL: repeat 1.975 ft. RW shows no pattern at all. Perhaps the floor was covered or not yet laid.
5. DB says dark grey leather, SB dark green. In Danish the two words (grå, grøn) differ by two letters: taken as a slip.
6. **The recess with the seats** is 1.8 to 1.9 ft deep on PL and about 2.7 ft in RW. Built 2.45 ft deep, up to the ventilation trunk at −361.65. It is three booths, not one long seat: only an enlargement of RW shows the partitions.
7. Bar and lavatory have one door each on PL, both into this room, hung at the forward edge. Their after walls are unbroken. The list of doorways in `boatdeck` still has two there (−21.75 and 22.15, −401.9). They came from an automatic list and have to go.
8. The side windows stand in pairs 9 ft apart, at y −364.35, −373.35 and −382.35.
9. A polished ball, about .2 ft across, sits 3.05 ft up on the after side of the two forward columns. Both photographs show it. Use unknown.

## The room

| Item | Value | Grade | Basis |
|---|---|---|---|
| Walls, columns, doors, bar, lavatory, shafts | places | P | PL |
| Length and width | 35.95 by 62.05 ft | P | SB, PL |
| Dado, panels, pilasters with husks and acanthus, crests | dado cap 2.93 to 3.11, skirting .69 | O | BL, RW |
| Four fluted columns, two beams across the room | columns at x ±11, y −369.6 and −381.6; capitals .37 high, chains of nine husks | O | BL, RW |
| Ceiling | white fields with a thin moulding, one bare bulb in each, every 3 ft | O | BL, RW |
| Windows to the promenade | in pairs, oak frames | O | BL, RW |
| Two windows to the staircase | 8 by 4 panes | O | RW |
| View through them | a picture of our own staircase hall | G | `stair2f` |
| Doors to the staircase | oval glass, hung by us in `stair2f`'s openings | O | RW |
| Lattice doors | glass behind oak bars, grille above, panel below, 2.10 wide | O | RW, BL |
| Booths | seat edge 1.40, open below, back to 2.93 under an oak cap; piers .58 by .46 ft with turned columns, three arches | O | RW |
| Bar front | counter, two arched hatches with frosted glass | O | BL |
| Inside of the bar | shelves, sink, barrel, bottles, labels | G | only the walls and the door are on PL |
| Inside of the lavatory | two basins, two urinals, two closets | G | other lavatories of the ships, SB |

## The furniture

| Item | Value | Grade | Basis |
|---|---|---|---|
| 32 tub chairs, 2.65 ft high | places from the photographs | O, number G | BL, RW |
| 27 plain oak chairs with round seats | the same | O, number G | BL, RW |
| 6 high armchairs, 2.93 ft | two more in RW are left out: the camera of BL stood there | O | RW |
| Tables | 13 square, 5 long, 2 round | O | BL, RW |
| Fixed seats and four settees | corner seats with scrolled ends. The settee by the lavatory wall is a guess | O, G | BL, RW |
| Two writing tables with lamps, chairs at both ends | drawers, legs, paper rack, green shade are guesses | O, G | RW, BL |
| Carafes of ribbed cut glass, tumblers, match holders | | O | BL |
| Card game, whiskey glass | table and hands are our choice | event P, place G | BE |

## Fabrics and materials

| Place | What | Grade | Basis |
|---|---|---|---|
| Walls, columns, furniture | oak; tone from `stair2f` | wood P, tone G | SB |
| Seats, chairs, booths | plain dark green morocco (goatskin), #344736 | P, shade G | SB |
| Nails along the leather | brass | row O, metal G | BL, RW |
| Floor | linoleum tiles, small light crosses with stepped edges, about 5 in wide, in rows round dark squares | material P, pattern O | SB, BL |
| Its colours | green #3c5442 and buff #a69c7b | G | TM: no confirmation |
| Cloth behind the lattice | very fine pleats, about 38 to the foot | pleats O, green silk G | RW |
| Table tops | dark, polished | G | BL |
| Knobs, balls, hinges, grilles | brass, bronze for the grilles | shape O, metal G | RW |
| Ceiling | white paint | O | BL, RW |
| Lamps | white holders, china likely, bare bulbs | O | BL, RW |
| Lavatory | white tiles, white ware | G | |

## Checks
Leak test: 0 rays of light come through the walls. Trial light .1: `blackcheck.py` silent. Walk test: all 14 cards, both doors to the staircase, the door aft, bar and lavatory reached on foot and left again; every marker seen from its place. All 3 doorways meet the neighbour's. 51,200 triangles in the room itself; 159,000 to 262,000 drawn at once with chairs and tables, counted all round. From both photographers' places the model was laid beside the photograph: walls, windows, columns, booths, tables and chairs agree.
