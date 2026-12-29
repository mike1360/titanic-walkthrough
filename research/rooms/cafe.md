# Café Parisien (`cafe`), B Deck, starboard side aft

Ship frame in feet: x to starboard, y towards the bow, z up from B Deck. Page origin `[0, 0, -18.5]`. Titanic only: in April 1912 Olympic had no such room.

Grades: **P** plan, period text or a photograph of Titanic's own café, **O** Olympic, **S** later writer, **G** guess. Almost everything here rests on photographs of Titanic herself, so those rows are marked P and name the picture.

## Sources

| Code | What | Where |
|---|---|---|
| EARLY | Harland and Wolff glass negative H1733, Robert John Welch, dated 03/1912: "First class Parisienne on B deck". Before the runner, the cushions and most of the plants. Public domain copy, 5934 × 4495 | https://collections.nationalmuseumsni.org/object-hoyfm-hw-h1733 and https://commons.wikimedia.org/wiki/File:Titanic_cafe_parisien.jpg |
| DONE | The finished café, *The Illustrated London News*, 4 May 1912, 2048 × 1488. Also in a Dutch press clipping of 1912 (cropped, 3545 × 1487) | https://commons.wikimedia.org/wiki/File:1st_Class_Cafe_Parisien_Completed.jpg and https://commons.wikimedia.org/wiki/File:Scheepvaart,_scheepsrampen,_SFA022806853.jpg |
| TEXT | *The Shipbuilder*, 1912, quoted by a later site: "the appearance of a charming sun-lit verandah, tastefully decorated in French trellis-work with ivy and other creeping plants" | https://www.titanicpages.com/cafeparisien |
| DEC11 | White Star's first class plan of December 1911: the space is still a promenade | https://shiphistory.org/first-class-deck-plan-steamship-titanic |
| PLAN | Bruce Beveridge's B Deck, reproduced by Mark Chirnside. Copyright: measurements and notes only | see `TITANIC-DIFFERENCES.md`, section 3, item 12 |
| SB | *The Shipbuilder*, Olympic and Titanic number, June 1911 | scan in `research/plans` |

The file names on Commons are misleading: "Titanic cafe parisien" is the early picture, "Completed" the later one.

**Cameras.** Both pictures were taken from the after end looking forward. They were solved together on 25 December 2026. EARLY: (42.37, -333.66, 5.05), turned 21.0° to port, level, with the lens raised: the true middle of the picture lies 62 px of 2000 above the middle of the plate. DONE: (42.75, -334.91, 5.02), turned 14.2° to port, tilted down 1.1°. The two lines in `photoset.py` use them. The views `early` and `photo` in `rooms/cafe.py` are close to them, but cannot raise a lens. Beams and lamps then agree within .1 ft.

What still does not agree, and was left as PLAN has it: the forward wall reads about 2 ft further forward; the after double door .3 to .8 ft further aft; along the inner wall the two pictures differ by about .3 ft from each other. The posts at the right edge of EARLY lean about 1.5° against ours, and the uprights in DONE about 1°. The posts were built upright: the lean differs between the two pictures, so it belongs to the cameras, the lens or the camber of the deck.

**Which state is shown.** The finished room, DONE. So a visitor who compares with EARLY will see things that were not there yet or stood elsewhere: the runner, the cushions, plants on every panel but one, the net drawn across the panes, the chairs moved, and one leaf of the after door shut (dark and open in EARLY).

## Shape and joinery

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Outline | x 28.3 to 45.1 (the ship's plating), y -339.2 to -253.95. The face of the posts at the ship's side stands at x 44.49 | S, P | PLAN, scaled; no printed size found. The posts from EARLY |
| Bay of the restaurant window | stands 2.55 ft into the café, y -325 to -308.1 | S | PLAN, checked in both photographs |
| Heights | ceiling 8.74, lattice 8.38, lower edge of the beams 8.00, girder 7.60 and the trellis below it 7.51, window sills 3.90 | P | both photographs, camera solved. In EARLY four beams agree within .02 ft |
| Beams | thin, about .2 ft, with a thickened lower edge; 3 ft apart, near edges at y -324.19 + 3k. At the ship's side a thin curved bracket: a small one at -324.19 + 9k, a large one at -321.19 + 9k, none at -318.19 + 9k | P | EARLY and DONE solved together. SB p. 19: frames 3 ft apart amidships. The brackets are read off the six nearest beams in EARLY and repeated, G; the large one nearest the camera is larger than the next. The forward faces of the beams are turned away from both cameras, G |
| Girder box | x 34.27 to 36.40. Side: seven sunk panels to each beam. Underside: a woven trellis in framed panels 6 ft long, with a plain block at every second beam (y -321.1 + 6k) | P | EARLY. The port side is seen by neither camera and is taken to be the same, G |
| Ceiling lattice | crossed battens .685 ft apart with a twelve spoked wheel 1.7 ft across in each bay, between two rails with 15 small blocks to a side. Two lanes: wheels at x 39.86 (rails 36.92 and 43.64), and at 31.30, or 32.30 in front of the bay | P | EARLY, laid flat and measured, and DONE. The rails of the port lane are placed by comparison, G |
| Crown mould | a small mould .1 ft deep along the walls and the girder, z 8.11 to 8.39, plain board above it | P | EARLY |
| Forward wall | five arches 2.66 ft wide and 3.33 ft apart, three hoops, seven spokes, squares .443 × .456 ft, crossed strips between | P | EARLY, flattened and measured |
| Crossed strips | lozenges .38 × .585 ft, battens 1.2 in broad | P | EARLY, flattened and measured on the bay |
| Beside the bay window | crossed strip, arch 2.56 ft wide, narrow crossed strip | P, G | EARLY for the after side. The forward side is turned away from both cameras and is taken to be the same |
| Between the arched windows | upright battens .365 ft apart whose heads spring over one another, a narrow ladder on either side | P | EARLY, flattened and measured |
| Under the large windows | slotted ventilators, squares, a crossed lattice cut by a wheel 1.7 ft across, squares | P | EARLY, under the bay window; the same under the other two |
| Frieze | hoops 7 in wide and 6.8 in high, 3.5 in from hoop to hoop, so that each just touches the next but one; on all walls | P | EARLY, drawn over the photograph |
| After wall | repeated from the forward wall | G | behind the camera in both pictures |
| Windows to the sea | 17, centres from PLAN, brass, 37 × 31 in, sliding down | S | PLAN; the row and the toothed strips are seen in EARLY. The spacing in the picture, 4.57 ft, agrees |
| Ship's side | trellised posts 1.3 ft wide. Between them recesses to the floor, .55 ft deep: thick rounded sill, sunk panels up the sides, painted casing, sash and toothed racks, trellis below the sill, pierced plate in the floor | P, G | EARLY. Brass for the sash follows PLAN; in the picture only its tone is seen |
| Windows to the restaurant | three of three lights (one in the bay, one on each side of it) 5 ft 10 in × 3 ft 5 in; four arched ones 4 ft 6 in × 26 in | S, P | PLAN for number and size, EARLY and DONE for the bars |
| Double doors | two pairs, 4.6 ft wide openings, round window in a ring of 16 short spokes, diagonal battens on the café side, dark polished wood on the other | P | EARLY and DONE; places from PLAN |
| The open leaf | the after leaf of the after pair stands open in both pictures. The other leaf is open in EARLY and shut in DONE; shown shut | P | EARLY, DONE. In DONE the shut leaf is seen through the round window of the open one |
| After door | single, 1.93 ft | S | PLAN |
| Radiator cases | dark wood top and ends, front of a lighter wood with two dark panels in a basket pattern, 3.3 ft high; centres y -302.1, -287.7, -276.35 | P | EARLY and DONE. A fourth under the after window, behind the cameras, is a guess |
| Stand | three tiers at 3.10, 4.07 and 4.86 ft, canted corners, small drawers, centre (36.9, -284.95), nothing on it | P | EARLY, DONE; PLAN draws a round one further forward |
| Dressers | forward wall and after wall, four drawers, three shelves, boarded back; the forward one bare | P, S | EARLY and DONE for the forward one, PLAN for the place of the after one |

## Textiles, plants and materials

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Floor | bare pine planks fore and aft, about 4.7 in wide, pale and even in tone | P form, G wood | EARLY, DONE. On the print the planks are about .7 as light as the wall beside them |
| Runner, form | one strip x 34.8 to 39.1 (4.3 ft), fine ribs along its length, plain lighter border 3.6 in each side | P | DONE. It is absent in EARLY |
| Runner, colour | greyed moss green, about #828571; border #A09E85 | G | No source. Only the lightness is measured: on the print the runner is .48 and the border .64 of the planks beside them, so a middle tone, not a dark one. Web pages that say red name no source |
| Runner, fibre | modelled as a ribbed cord or matting | G | no source |
| Cushions, form | loose squab about 4 in thick with corded edges, very dark plain cloth | P | DONE. Absent in EARLY |
| Cushions, colour and cloth | dark green plain woven cotton, about #3D513D | G | No source. Red photographs as dark as green on plates of the time |
| Table linen | none | P for the pictures, G for use | No cloth or napkin in either photograph. No record found of cloths at meals |
| Net at the restaurant windows | sprigs and scalloped hem, light in tone, ivory cotton | P form, G colour and fibre | DONE. Sprigs redrawn from what shows through the glass. The ground of the net is painted in the tone of thin net before a dim room, because the page cannot draw it half open. The dark strip at its forward edge is as in DONE |
| Pelmets and side curtains behind the glass | fringed pelmet, pale curtain, painted on a board behind the panes | P form | EARLY. SB p. 72 for the restaurant's fawn silk, both ships |
| Ivy | five lobed leaves 1.5 to 3 in. Thick between the bay and the second window and between the arched windows, one trail by the door, garlands on the forward wall (traced), strands on the posts by the sea. Bare: the strip forward of the bay window | P | EARLY (one planted panel), DONE (all that can be seen) |
| Ivy, alive or artificial | not stated on the page as either | none | No source. Full height within weeks speaks for grown plants brought aboard, or artificial ones |
| "Other creeping plants" | left out | none | TEXT names none |
| Chairs, forms | 2.97 ft high. Armchair, back 1.64 ft wide: close middle panel with three small holes, open canes on either side. Side chair, 1.35 ft: woven lozenge. Crossed stretchers, light feet | P | EARLY, DONE |
| Chairs, material | peeled cane, natural pale colour, about #DFD4B8 | P form, G colour | In EARLY the cane is nearly as light as the painted trellis |
| Chairs, maker | not named | none | No source links any firm to these chairs |
| Tables | square 3.3 × 2.6 ft and round 2.9 ft, 2.5 ft high, frame 5 in deep, finger joints, round reeded legs with a ringed collar, inset top | P | EARLY, DONE |
| Table wood and top | pale waxed oak, nearly as light as the cane. Top smooth, leather or linoleum, middle grey green (#808479) | G | Against the frame the tops are .55 to .63 as light beside the windows and .10 to .19 in the inner row. That is sheen, so neither the tone nor the colour can be read. `MATERIALS-FIRST.md` had cane tables with brown tops; corrected there |
| Rim fittings | small brass sockets | P form, G metal and use | EARLY |
| Trellis and frieze paint | white (.80, .79, .74) | G | light tone in both photographs |
| Ground behind the trellis | pale grey green (.62, .65, .56) | G | in EARLY it is only about a sixth less light than the battens. Any tint is a guess |
| Doors, passage side | dark polished wood with moulded ring | P form, G wood | EARLY |
| Lamps | bare glass globes 3 in across in small fluted husks, centre 7.96 ft up, below every second wheel. Starboard y -322.44 + 6k, port -325.44 + 6k: the rows alternate | P form, G husk of white painted plaster | EARLY, DONE |
| Light | daylight from the windows leads, falling downwards as from the sky; the lamps burn softly | G | Both photographs were taken by daylight with the lamps out. That ours burn is our choice |
| Pipe covers along the walls | pierced iron | P form, G metal | EARLY |
| China | plates only on the after dresser: the restaurant's own pattern, white with gold bands and green laurel, by Royal Crown Derby | G | none in the photographs. The pattern is known (`restaurant.md`, `MATERIALS-FIRST.md`); that it was used in the café is a guess, because the restaurant served it. An earlier version had a cobalt rim, which is the first class pattern: wrong |

## Numbers

16 tables and 49 chairs. 15 tables and 38 chairs stand where the photographs show them: the near ones to about .2 ft, the farthest to about 1 ft, and the chairs at the last three tables only roughly. The table at y -332.8 is from PLAN. PLAN draws 21 tables and 68 chairs.

In the photographs the tables stand about 7.6 ft apart as far as y -286, further forward 9 to 11 ft. No table stands in front of the double doors.

## Guesses in short

Every colour. The fibre of runner and cushions, the wood of tables, doors and radiator cases, the material of the table tops. The after wall. The plates on the after dresser. One radiator case. The forward side of the bay, and that nothing grows beside the bay window. The ivy aft of the bay and forward of the forward doors. One table and eleven chairs that neither photograph shows.

## Left out or simplified

- The panes do not slide. They are shown shut.
- The gangway door in the ship's side is a plain panelled leaf.
- Menu cards, bells and waiters' equipment: nothing is known of them.
- The proposed design for this café, photographed by Bedford Lemere in March 1912 (Historic England BL21522/002, commissioned by Aldam Heaton and Co), could not be seen: the site refuses automated requests. It would be the first thing to look at.
- National Maritime Museum G10679 (30 October 1912) and leaflet LMQ/1/13/17 concern Olympic's later café and were not used as evidence.

## Doorways

| Where | To | Size |
|---|---|---|
| x 28.31, y -295.62 to -291.02 | passage and cloak room by the restaurant | 6.92 ft high |
| x 28.31, y -262.28 to -257.52 | restaurant reception room | 6.92 ft high |
| y -339.2, x 35.52 to 37.45 | second class promenade | 6.8 ft high |
