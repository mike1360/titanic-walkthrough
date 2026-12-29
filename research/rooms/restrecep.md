# Reception room of the restaurant (`restrecep`), B Deck

Ship frame in feet: x to starboard, y towards the bow, z up from B Deck. Page origin `[0, 0, -18.5]`. **Titanic only**: on Olympic's plan of 1911 there is a plain hall round the after stairs here; she got a reception room of her own (smaller, other walls) with her new restaurant in 1912/13.

Grades: **P** plan, period text or period picture of Titanic's own room, **O** Olympic, **S** later writer or likely (`L` on the cards), **G** guess.

## Sources

| Code | What | Where |
|---|---|---|
| G10671 | **Finished drawing** of this room (pen and wash, about 27 x 16.5 in), photographed by Bedford Lemere & Co. in March 1912 for Aldam Heaton & Co. Not a photograph of the room. Public domain, 3840 x 2331 | http://collections.rmg.co.uk/collections/objects/20395 , https://commons.wikimedia.org/wiki/File:First_Class_Restaurant_Reception_Room_on_the_%27Titanic%27_(1912)_RMG_G10671.tiff |
| ACC | Account of 1912 "White Star Liner Titanic, 46,326 tons. The Largest Vessel in the World": a large lounge in the Georgian style as reception room of the restaurant; settees and easy chairs in silk of carmine colour with embroideries applied. Seen as a search extract only, the site refuses programs | https://www.encyclopedia-titanica.org/white-star-liner-titanic-46326-tons-largest-vessel-world.html |
| FR | The same description in French, without source: carmine silk with embroidery, well proportioned panels, richly carved cornice | https://titanic-1912.fr/page73.htm |
| DOUGLAS | Mahala Douglas, statement of 2 May 1912: the musicians "played in the corridor outside" the restaurant | https://www.titanicinquiry.org/USInq/AmInq15Douglas01.php |
| TRIO | Two views of the restaurant's trio, with and without a piano | https://titanicpiano.blog/2012/04/12/titanics-second-band-trio-for-restaurant-and-cafe-parisien/ , https://en.wikipedia.org/wiki/Musicians_of_the_Titanic |
| PLAN | Bruce Beveridge's B Deck, reproduced by Mark Chirnside. Copyright: measurements and notes only | https://markchirnside.co.uk/wp-content/uploads/2022/11/Titanic_sA-deckPromenadeEnclosureBTS2016-MarkChirnside.pdf ; numbers in `TITANIC-DIFFERENCES.md`, section 3, item 9 |
| H1839 | Welch, the reception room of Olympic's restaurant after her refit, taken after December 1912: same family of cane chairs. Used for comparison only (page opened and checked, 24 December) | https://commons.wikimedia.org/wiki/File:Olympic%27s_First_Class_Restaurant_Entrance.jpg |

**New against `MATERIALS-FIRST.md`:** the colour of the seats is not "not documented". ACC and FR name carmine silk with applied embroidery, and the drawing shows just that: dark pads with an applied pattern.

## Where the artist stood

Eye at (-21.48, -247.81, 4.86), looking 126.6° from the bow over starboard, level. Lens 1545.5 px on a picture 3840 wide; the middle of the view lies off the middle of the sheet, at (2127, 1059). Solved from the walls of the galley shaft, the doors to the café, the after wall and the columns of `afterstair`. Errors 8 to 48 px, because the perspective is drawn by hand: the near chairs are too large for their distance, the stars of the floor lie 1 to 2 ft off our grid. As a centred camera: view `drawing` in `rooms/restrecep.py`, field 102° across. For `photos.js` the shifted centre has to be kept. The drawing for the page is `web_next/public/pics/rrdraw.jpg` (whole sheet, 1300 x 789); six details `rr*.jpg` beside it, all cut from G10671, public domain.

## Room

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Outline | x ±28.1, y -263.35 to -230.05, less the box of `afterstair` (x ±12.6, y -254.6 to -233.4) | S | PLAN; the drawing agrees within .5 ft |
| Galley shaft | front wall y -260.2, x ±7.5 | P | G10671 and PLAN |
| Ceiling | 8.4 ft, sunk fields to 8.65 | P | G10671; height from `afterstair` |
| Beams | across the ship at y -260.5, -257.3, -254.1 and then 3.39 ft apart; fore and aft at x ±13.1 and ±21.15 | P aft, G forward | the drawn beams fall within .5 ft of these |
| Girders over the columns | 1.06 ft wide, underside 7.5 ft, carved band at the top | P | G10671. Drawn only aft of y -254.6; see Open |
| Wall panels | 1.05 to 7.85 ft high, wide 3.5 and narrow 1.17 by turns, frames .17 ft with small leaves, wound ribbon at the foot, no dado | P after wall and shaft, G elsewhere | G10671 |
| Skirting, cornice | .80 ft; .36 ft deep with a row of long leaves | P | G10671 |
| Paint | the white of the staircase hall next door, so that no seam shows | P white, G tone | G10671, `afterstair` |
| Floor | pale 18 in tiles with dark stars, one grid with `afterstair` | P pattern, O grid, S rubber cork linoleum | G10671; H1579 |
| Doors to the corridors | (±12.53, -230.05), 3.2 ft wide, two leaves in green baize, brass nails and plates | S baize, G rest | note on PLAN |
| Doors to the café | y -262.28 to -257.52, 6.92 ft high; leaves belong to `cafe` | P | G10671, `cafe.md` |
| Way to the restaurant | dark opening 4.3 x 7.6 ft in the after wall, x 22.86 to 27.14; screen of dark polished wood with a pair of leaves 3.2 x 6.62 ft | P opening, G screen and leaves | G10671, PLAN (passage with coat hooks) |

## Furniture, cloth, metal

| Item | What we made | Grade | Basis |
|---|---|---|---|
| Armchairs (27) | Louis XVI, 3.76 ft high to the crest, arms 2.36, seat 1.57; back and sides of cane, spirally fluted legs, acanthus on the arm supports, rosette blocks, ribbon bow with leaves on top | P form | five drawn chairs, fitted one by one |
| Sofas (9) | the same, 5.0 ft wide, wide oval of cane in the back, four legs | P form | G10671 |
| Wood of the seats | light French walnut, waxed | G | the chairs of the restaurant were of it (*The Shipbuilder*, June 1911, p. 77); the drawing shows a light wood |
| Cane | six way pattern, holes 5/8 in apart, natural straw colour | P cane, G pattern | the drawing shows cane, not the weave |
| Seat pads | loose, carmine silk with fine cross ribs; applied pattern in darker silk edged with cord: broad line with a scroll at each front corner, square key, tuft of leaves; twisted cord round the edge | P silk, carmine, pattern; G shade, ribs, colour of ornament | ACC, FR, G10671 |
| Rugs (2) | cut pile, 11.26 x 25.26 ft, 131 tufts to the foot; large flower heads and saw edged leaves on a dark ground, border with rosettes, dotted guard line, plain edge | P pattern and place, G colours, wool and length | G10671. Colours: wine, sage, fawn, brick, bronze |
| Round tables (4) | 3.04 ft across, 2.44 high, dark polished inset top, pale rim, panelled frieze, fluted blocks and legs | P form (one drawn), G number, wood | G10671, PLAN |
| Oblong tables (3) | the same in 2.2 x 1.25 ft | S place, G form | PLAN |
| Lamps (26) | bowl of cut glass 1.13 ft across in a gilt rim cast with leaves, leaf cap and glass ball below | P form and first six places, G rest and the colour of the metal | G10671 |
| Bracket and letters | "B DECK" 2.0 ft long, a large B .46 ft high and small capitals .32 ft. The drawing shows roman letters with serifs, too small to trace, so the outlines are those of a printing face of 1911 (Goudy Bookletter 1911, free copy); bracket 2.2 ft high with an oval light, urn and tapering foot | P | G10671 |
| Palms (6) | 6 ft high, round fluted tub on four bent legs | P two, S four; G kentia, cream and gold | G10671, PLAN |
| Heater cases (2) | dark wood, slats, carved lid, 1.7 x 3.0 ft | P one, S use and the second, G wood | G10671, PLAN |

## Left out

- A piano. The drawing shows none; later writers disagree (TRIO).
- Doors to the promenade: on Titanic cabins B-93 to B-98, a larder and the fish room lay outboard of this room, so there were none.
- Curtains, ashtrays, bell pushes, a clock: none is drawn, none is reported.

## Lamps, for neighbours that need this room's light

26 lamps, each .9 ft below the ceiling (z 7.5 over B Deck), radius .35. Strength by row: x ±17.12 (y -258.9, -252.4, -245.6, -238.8, -232.1) 136; x ±24.45 (y -261.8, -255.7, -249.0, -242.2, -235.5) 162, both of colour (1, .85, .655); the six in the small fields aft, (±11.88, -261.8) 150, (±11.88, -256.1) 109, (±6.0, -257.9) 229, of colour (1, .90, .74). The bracket at (0, -259.8, 6.4) has 34. The strengths of the rows were fitted to the floor of `afterstair` along the line where the tiles meet: its floor was lit with eight lamps of 300 standing in for this room.

## Open

- `afterstair`: the drawing has girders 1.1 ft wide (z 7.5 to 8.4, carved band at the top) over the free columns: two fore and aft at x ±9.85 and one across. They begin in our room and stop at the edge of the staircase's box (y -254.6), because that space is not ours. If `afterstair` draws them from y -254.6 to -233.4 and across the columns, set `CROSS = False` in `rooms/restrecep.py`. The drawing and PLAN also have the free columns about 1 ft further aft (y -253.8). A lamp is drawn at (-10.3, -249.1), in that space too.
- `afterstair`: over its after corner post on the port side (-10.1, -247.4) a gap shows between the straight beam and the curved one, z 7.6 to 8.4; it is in the first view of this room. The starboard post is closed. Near the free columns at x ±9.85 its floor is darker than ours, because its light was made with stand-ins. One more light with the lamps above would close the line. Its door frames on A Deck (material `soak`: smoking room, y -262.3; sides, x ±27.9 and ±20.3) run round all four sides, and the lowest piece lies .25 to .58 ft under that floor. Our ceiling panels are sunk to z 8.65, so from inside the staircase these pieces show in them as brown patches, clearest at (±11.5 to ±15, -262.1). Leaving out the piece under the floor cures it.
- `cafe`: its two door leaves at (28.31, -259.9) are black seen from here, since they are lit from inside only. A stand-in lamp on this side, about (24, -259.9, 7.5), would cure it.
- The doors at (±12.53, -230.05) and (25.0, -263.35) have no neighbour yet (corridors, restaurant).
