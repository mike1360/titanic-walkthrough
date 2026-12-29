# The second class dining saloon (`dining2`), D Deck

Frame: feet, x starboard, y towards the bow, z up from D Deck (the saloon deck). Page origin `[0, 0, -38]`.

Grades: P plan or period text, O photograph of Olympic, S later writer, L likely, G guess.

Sources
- **SB** *The Shipbuilder*, Olympic and Titanic number, June 1911, printed pages. <https://archive.org/details/the_shipbuilder_special_numbers_images_201909>
- **PH** Photograph of Olympic's room, Bedford Lemere & Co., 1911, National Maritime Museum G10775, public domain. Starboard side, looking aft. <https://commons.wikimedia.org/wiki/File:Second_Class_Dining_Saloon_on_the_%27Olympic%27_(1911)_RMG_G10775.jpg>
- **F113, F114** SB Fig. 113, p. 99, a drawing of the room; Fig. 114, p. 100, a photograph of the panelling round one pair of windows.
- **BR** White Star Line brochure for Olympic and Titanic, Danish edition, pp. 9 and 10 and colour plate, Library of Congress. <http://hdl.loc.gov/loc.wdl/wdl.11257>
- **AV** Painted view looking forward, about 1911, public domain. <https://commons.wikimedia.org/wiki/File:Second_class_dining_room_on_RMS_Olympic.jpg>
- **BE** Lawrence Beesley, *The Loss of the SS Titanic*, 1912, chapter 2. He sat at the purser's table in this room on Titanic. <https://www.gutenberg.org/ebooks/6675>
- **ME** Two printed menus of 14 April 1912, National Maritime Museum LMQ/1/7 (saved by Charlotte Collyer) and LMQ/1/12/2 (kept by Bertha Watt; that she was twelve and that Mr and Mrs Carter were both lost: Encyclopedia Titanica, <https://www.encyclopedia-titanica.org/>). <https://www.rmg.co.uk/collections/archive/rmgc-object-484157>
- **D** Plan of the saloon deck in SB, traced in `blender/plans/D.json`.

No photograph of Titanic's own room was found, and no plan of either ship that shows its tables. White Star's printed plan of December 1911 leaves this room out.

## How PH was measured
Camera solved from 28 corners of floor tiles, which are one foot square: eye at (36.955, -332.478, 5.079), about 75 degrees wide, mean error 1.06 px and worst 2.86 px in a picture 1242 px wide. The ceiling, the pillars (9 ft apart, as SB p. 22 says) and the beam fit the same camera. Sizes marked "measured" were read through it and are good to about an inch near the lens and half a foot at the far end. A second solution was thrown out because ceiling and beam did not agree in it.

## Room

| Item | Value | Grade | Basis |
|---|---|---|---|
| Size | 71 ft long, full breadth of the ship (87.8 ft between the panelled sides) | P | SB p. 95; BR; D |
| Seats | 394, all built | P | SB p. 95 |
| Outline | two casings cut into it: the forward second class stairs (x 10.8 / -10.5, y -330 to -361.9) and the hatches aft (x 24.8 to 32.0, y -385.3 to -402.1) | P | D |
| Ceiling | 9.8 ft; two cased beams a side, 1.5 ft wide, underside 9.2 | O | measured |
| Pillars | iron cased in oak, x ±24.9 and ±9.8, 9 ft apart, shaft .8 ft; square foot 2.7 ft high | O; the row at ±9.8 aft L | PH; SB p. 22 for the spacing |
| Doors to the forward stairs | y -353.3 and -353.5, 2.6 ft wide, columns in pairs and a carved lozenge above | P place, O look | D; PH |
| Door to the after stairs | x -2.95 to 1.80, two leaves | P place, G look | D |
| Service doors | x -23.6, -12.7, 13.4, 21.7 | P place, G look | D |
| Windows | 12 pairs, 5.6 ft from outer column to outer column; round sidelight 1.24 ft across behind each | O and P for the panelling; the places aft and to port L; sidelight size G | F114; PH; BR ("double swinging windows") |
| Table plan | see below | O, L | PH; AV; SB |

**Tables.** PH shows short tables in two rows between the pillars and the ship's side, 9 ft apart fore and aft, and a long table inboard of the pillars. AV shows two long tables beside a wide middle aisle. Measured: tables 3 ft wide, tops 2.46 ft high, chairs 1.95 ft apart. The crosswise tables between pillars and ship's side are 7.72 ft long with their middle at x 29.74, those by the windows 7.45 ft at x 39.68. Drawn back over PH the column of the chair in the middle foreground lies within 3 px, the corners of the three nearest tables within about 8 px. Six and six tables with 8 seats and one with 4 make 100 a side. Six long tables of 32 make 192. That is 392, so one chair stands at the forward head of each middle table. The starboard forward quarter is measured, port is its mirror image, the long tables aft and the two chairs are fitted to the number.

## Materials

| Item | Value used | Grade | Basis |
|---|---|---|---|
| **Oak, walls** | quarter sawn, polished, #A77947 | wood P, shade G | SB p. 95, BR p. 9; BR paints it pale, PH shows it darker |
| **Oak, carving** | arcade with a leaf spray under the cornice, one arch every .52 ft; lozenges, brackets, leaf scrolls | O | PH; F114. Model "first part of the 17th century": BR |
| **Mahogany, chairs** | red brown, #71381F (piano stool #753B20) | wood P, shade G | BR p. 10 ("furniture of mahogany with red leather") |
| **Red leather, seats** | round stuffed seat, #873021 | P, shade G | BR text and plate. A later writer shows a much darker red cloth |
| Chair | back and arms one bent board, back 2.88 ft high, 2 slots, carved inside and plain outside; small white oval on the cap | O; oval as seat number L | PH, both near chairs unrolled and laid over each other |
| Chair column | cast iron, bronzed: short fluted column with a rope collar, three heavy lion's feet that begin in a scroll, spread 1.1 ft | shape O, bronze G | PH, the chair in the middle foreground |
| Metal plate in the floor | round, .6 ft across, at (33.57, -343.36), half under the cloth of a table | O | PH; nobody says what it was for |
| **Linoleum** | 12 in tiles laid cornerwise, light and dark changing places; buff #BAAC8F and brown #79664D | linoleum P, pattern O, colours P (weak) | BR p. 10 and plate; PH |
| **Plaster ceiling** | white straps in low relief, repeat 3.23 by 3.16 ft | O; plaster L | PH |
| **Table linen** | plain white, hanging to about 1 ft from the floor, one deep fold at each corner | O; plain rather than damask G | PH |
| **Napkins** | stiff three cornered tents, about .5 ft high | O | PH |
| Cutlery | silver plate, groups of two and three, the fruit spoon across; no plates | O | PH |
| Glass | tumblers, water carafes, casters with metal tops | O | PH |
| Fruit | dishes with a standing pineapple | O; the other fruit G | PH |
| Flower vases | tall, one on every third table | L (F113), flowers G | F113 |
| Lamps | cut glass acorn in a ring of metal leaves; about 4 ft apart across, 9 ft fore and aft, set like the spots on dice; 122 built | O; metal G | PH |
| Sideboard | whole after wall, carved cupboards with raised squares, looking glass behind slim columns | P, O; lower front G | BR p. 10; PH, far end |
| Piano | middle of the forward wall, "made to a special design" | place P, look G | BR p. 10; AV for the niche and mirrors |
| Menu cards | text of the dinner of 14 April 1912 | P; lettering and flag ours | ME |
| Hymn book | "Eternal Father" among the hymns sung | L | BE: "For those in peril on the Sea" |

## Left out
Electric fans, bells other than two by the doors, the seat numbers themselves (nobody knows the numbering), lettering on china and linen, stewards' trays. Nothing of these is visible in PH clearly enough.
