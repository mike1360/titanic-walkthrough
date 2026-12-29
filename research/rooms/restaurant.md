# À la carte restaurant (`restaurant`), B Deck

Ship frame in feet: x to starboard, y towards the bow, z up from B Deck. Page origin `[0, 0, -18.5]`. **Shape and tables are Titanic's, looks are Olympic's.** We know of no photograph of this room on Titanic. Hers was larger than Olympic's of 1911 and ran across to the port side; Olympic's was enlarged in the same way in the winter of 1912/13, and one photograph shows it after that.

Grades: **P** documented for Titanic or for both ships together, **O** Olympic, **L** likely, **G** guess.

## Sources

| Code | What | Where |
|---|---|---|
| SB | *The Shipbuilder*, Olympic and Titanic number, June 1911, printed pp. 72 and 77 (scans 263 and 270). Describes the restaurant for both ships. Its Fig. 78 was looked at only | https://commons.wikimedia.org/wiki/Category:The_Shipbuilder,_Olympic_and_Titanic_(1911) |
| H1840 | **Robert Welch, after December 1912: Olympic's restaurant enlarged to port.** National Museums NI, HOYFM.HW.H1840, 4921 x 3672, public domain. The main picture for every size | https://commons.wikimedia.org/wiki/File:Olympic%27s_First_Class_Restaurant.jpg |
| H1575 | Robert Welch, May 1911: Olympic's restaurant, buffet, dumb waiters. National Museums NI, HOYFM.HW.H1575, 4903 x 3696, public domain | https://commons.wikimedia.org/wiki/File:1st_Class_%C3%81_la_Carte_Restaurant.jpg |
| COL | White Star Line's colour picture, about 1911. Artist's view, colours of a printer | https://commons.wikimedia.org/wiki/File:Ca._1911_Period_Illustration_of_Titanic_1st_Class_Restaurant.jpg |
| BOOK | White Star booklet of 1912, tables laid | https://commons.wikimedia.org/wiki/File:Titanic_A_La_Carte_restaurant.jpg |
| PLAN | Bruce Beveridge's B Deck, reproduced by Mark Chirnside. Copyright: measurements and notes only | https://markchirnside.co.uk/wp-content/uploads/2022/11/Titanic_sA-deckPromenadeEnclosureBTS2016-MarkChirnside.pdf |
| ANDREWS | Thomas Andrews' notes on Olympic's first voyage, June 1911, nos. 10 (eleven more tables for four) and 11 (screen beside the service door) | https://markchirnside.co.uk/wp-content/uploads/2025/07/ThomasAndrewsOlympicMaidenVoyageNotes1911-v2025.pdf |
| SALE | Sale catalogue of Olympic's fittings, 1935, as quoted: French walnut and carved gilt, leaf and ribbon ornament, "carved, reeded and ribbon pillar casings", partitions with oval openings "two of which are glazed" | https://web.archive.org/web/20120411094123/http://www.rmsolympic.org/rest.html |
| CHINA | A collector on the orders for the restaurant's service: Royal Crown Derby, registered no. 575573 (1910); ordered for Olympic on 31 January 1911, again for Titanic for 1 March 1912; pieces salvaged from the wreck | https://web.archive.org/web/20100419192913/http://marconigraph.com:80/titanic/china/mgy_china.html |
| REISSUE | The factory's own reissue of that pattern, looked at only | https://www.superyachtnews.com/fleet/titanic-china |
| DOUGLAS | Mahala Douglas, statement of 2 May 1912 (musicians "in the corridor outside"). Her pink roses and white daisies only as later writers quote her | https://www.titanicinquiry.org/USInq/AmInq15Douglas01.php , https://www.titanicpages.com/mahaladouglas |
| MINAHAN | Daisy Minahan, affidavit of 13 May 1912 | https://www.titanicinquiry.org/USInq/AmInq16Minahan01.php |
| STAFF | Hours, staff of about 69, three saved | https://www.titanicpages.com/alacarterestaurant , https://www.titanicinquiry.org/BOTInq/BOTInq19Mauge01.php |

**Corrects `MATERIALS-FIRST.md` 2.3:** the cobalt and gilt china named there was, after CHINA, a very small special service. The restaurant's own was white with gold and green laurel. **Contradiction in SB:** another article in the same volume (printed p. 137, scan 150) counts the restaurant among the rooms in Austrian oak; the long description and SALE both say French walnut, which we follow.

## Cameras

Solved from the lines of the room in three directions and from two columns; Olympic's columns fall on Titanic's plan within about 1 ft. Ready for `SHOTS` in `research/photoset.py` (the page then gets its "Old photographs"):

- H1840: `cam((-41.626,-331.233,5.102),-40.839,-1.595,.543,3655.3,2460.5,1836)`, picture 4921 x 3672, ship Olympic. Good.
- H1575: `cam((-19.72,-335.26,4.86),-19.4,-.69,-.63,3793,2451.5,1848)`, picture 4903 x 3696, ship Olympic. Rougher: this is the smaller room of 1911, so the port side can not agree.

## Cloth and carpet

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Carpet, make and colour | Axminster, cut pile, "Rose du Barri". Named colour #C4777C; four tones drawn paler (#CE8996 to #EABFC2), because the yellow light of the lamps darkens them to that | P name, G the four tones | SB p. 72; COL |
| Carpet, pattern | garlands of small leaves crossing as a loose trellis, repeat 2.73 ft; strips 27 in wide, laid across the ship; 7 tufts to the inch | O | Traced from H1840 after the floor was flattened by calculation. Tufts to the inch: G |
| Chair cloth | Aubusson tapestry, fine upright ribs, sprays of roses in half drop: ground #D6CDA9, roses #BE6C74 to #7A2C3B, leaves #8A9868 to #48592F | P cloth, O pattern, G colours | SB "in quiet tones, representing a treillage of roses"; traced from a chair back in H1840 |
| Braid on the chairs | straw gold gimp over the tacks | O form, G colour | H1840 |
| Curtains | plain fawn silk #CDB993, flowered border along the free edge, tied back with cord and tassel | P silk, colour, border; G drawing of the flowers, cord, tassel | SB; H1575 |
| Pelmets | same silk, embroidered garlands of roses, two to a scallop | P "richly embroidered", G design | SB; H1575 |
| Net behind the café windows | ivory, sprigs and scalloped hem, painted over a view of our own café | P form, G fibre | Titanic's finished café, *The Illustrated London News*, 4 May 1912, see `cafe.md` |
| Lamp shades | pleated rose silk, lit from inside | P "rose-coloured shades", G silk and pleats | SB; COL |
| Tablecloths, napkins | white damask hanging to about a foot from the floor, napkins folded to stand | L; G pattern in the damask | BOOK, COL |

## Wood

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Walls | French walnut, floor to ceiling, "delicate light fawn brown": #B19570, waxed to a sheen | P wood and colour, G figure of the veneer | SB; SALE |
| Panels | wide ones 2.12 ft in the frame, z 3.30 to 7.25, veneers meeting in a V; narrow ones between, middles 3.5 ft apart; no dado rail | O | Measured in H1840 |
| Partitions with ovals | openings 1.7 x 3.3 ft, all left open (two of Olympic's were glazed) | O | H1840, SALE; places from PLAN |
| Columns | walnut, about 20 reeds, .55 ft thick; two gilt ribbons wound in opposite directions, once round in 1.52 ft, or in 2.20 ft on columns against a partition | O; G the pitch of some and the turn of each | H1840, SALE; number and places PLAN |
| Beams | sides with six reeds bound by crossed ribbons under a rose; underside z 7.80 | O | H1840, SALE "reeded" |
| Chairs (140) | light French walnut, carved and waxed; seat rail z 1.03 to 1.17, arms 2.23, back 3.06; spiral fluted legs, crossed bars with a carved rose | P wood, O form | SB; three chairs measured in H1840 |
| Tables | walnut, for two to eight, mostly hidden by cloths; four without chairs on PLAN are shown bare | P numbers "two to eight", S places, G that the four are side tables | SB; PLAN; form H1840 |
| Buffet | walnut front with carved frames, little wreaths and roses; about 19 ft long, rounded ends | O form, S length | H1575; PLAN |
| Dumb waiters (2) | round, 2.74 ft across, marble at z 3.1, frieze of carved scrolls, three shelves | P that there were several "encircling the columns", O form, L that PLAN's two rings are these | SB p. 72; H1575 |

## Metal, marble, plaster, glass, china

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Gilding on wood | frames, crests, husks, ribbons, twisted rope under the ceiling | P "richly carved and gilded", O form | SB; H1840 |
| Wall brackets (18) | brass, cast, chased and gilt, three candle lamps, 2.57 ft high | P metal, O form, S number | SB; H1840 |
| Ceiling lamps (16) | shallow bowls of cut glass 1.54 ft across, rim z 7.55, gilt metal, six hooks, chains and tassels | P "chased metal gilt and crystals", O form, G number and strength | SB; H1840, H1575 |
| Gallery of the dumb waiters | pierced gilt metal in four pieces | O | H1575 |
| Window bars | gilt, squares with a small rose at each crossing | P "divided into squares by ornamental metal bars", G rose | SB |
| Marble | fleur de pêche, pale and clouded with violet and rose, on buffet and dumb waiters | P on the buffet, L on the waiters, G veins | SB; H1575 |
| Ceiling | cream plaster in low relief: garlands of laurel along the beams, a wreath of roses with four lobes round each lamp | P flowers in low relief, O design, G cream #ECE8DA | SB; H1840 |
| Mirrors | five round headed ones over the buffet, divided by gilt bars | O | H1575; SALE counts nine in the room |
| China | white, gold line and gold band, fourteen laurel wreaths with festoons, pale ribbons, OSNC in the middle, drawn anew | P maker, pattern and order; L our drawing of it | CHINA; REISSUE |
| Lamp feet | clear cut crystal | P crystal, G shape | SB; COL |
| Silver, glasses | plain, laid for a meal to come | G | |
| Flowers | pink roses and white daisies | P that there were, as a memory; G arrangement | DOUGLAS |

## Guesses worth knowing

The beam fore and aft over the three middle columns and two bowls in each middle field, instead of Olympic's oval cluster of lights. One pelmet and one pair of curtains for each group of three port windows. The screen by the service door: PLAN has a short wall there, and we read it as the one ANDREWS asked for. The doors (after the arched glazed doors in H1575). Four small circles on PLAN read as palms. The white fitting with a brass ring at the foot of the columns is in H1840, its use is not known. All things on buffet and waiters. Carpet in the vestibule.

## Left out

- A platform for musicians and a piano. Olympic had the platform in 1911 (SB); PLAN has tables there, and DOUGLAS puts the players in the corridor outside.
- Olympic's large cluster of lights of 1911.
- The square walnut cabinet with a parquet door that stands beside a column in H1840. PLAN has only rings round two columns, so we built round dumb waiters after H1575.
- Heaters, bell pushes, a cash desk: not found in any source for this room.

## Doorways

| Place | Width | Leads to |
|---|---|---|
| (22.3, -293.8), facing starboard | 3.2, two leaves | cloak passage of `deckB`, which comes from the reception room and opens to the café too |
| (-12.42, -293.85), facing forward | 3.2, two leaves | pantry, `deckB` |
| (12.1, -290.7), facing forward | 2.45 | store passage, `deckB` |

Neither café nor reception room opens straight into the restaurant on PLAN.

## Checks (25 December 2026, trial light .15)

- On foot (`research/tools/nowalk`): all 14 cards, the three doors and three far corners are reached and left again.
- `blackcheck.py` prints nothing. It only finds shapes that are black all over, so the finished file was also tested by the volume of every closed shape. Four were inside out: the drum of the dumb waiters, one pile of plates in them, the tail of the wall brackets, the handle of the palm tubs. `solid()` in `blender/rooms/restaurant.py` turns them.
- Triangles, counted from `room.json` over a grid of standpoints: 224,000 to 333,000 drawn at once, 289,000 in the middle. The room without its furniture has 55,000.
- Red corners in the quick light are noise: 444 bright ones at .1, 218 at .15, 23 at .4, and only 4 in 100 stay in the same place. The final light should have .64 or more.
- Doorways lie .25, .33 and .23 ft from the deck builder's.
- Lamps, for rooms that look in: the list `LP` in `blender/rooms/restaurant.py`, 16 bowls, 520 each times its last number, colour (1, .91, .78).
