# First class smoking room, A Deck

Files: `blender/rooms/smoking.py`, `blender/tex_smoking.py` (textures `sm_*`), `web_next/src/rooms/smoking.js` (14 cards), `web_next/public/pics/smoking.jpg` and `smoking2.jpg`, `blender/plans/rooms/smoking.json` (floor and 7 doorways). Room frame = ship frame, z 0 at A Deck.

**Grades.** *Documented* = plan or text of 1911 that covers Titanic (P on the cards). *Olympic* = seen in a photograph of Olympic and used by analogy (O). *Later writer* (S; the cards say "likely"). *Guess* (G). No photograph of Titanic's own smoking room is known to us.

## Sources
| Short name | What | Link |
|---|---|---|
| SB | *The Shipbuilder*, June 1911, printed pp. 77 to 81, Figs. 82 to 84 (scans 270 to 274) | https://archive.org/details/the_shipbuilder_special_numbers_images_201909 |
| DEC11 | White Star Line, first class plan of **Titanic**, December 1911 | https://shiphistory.org/first-class-deck-plan-steamship-titanic |
| BRO | White Star Line brochure for Olympic **and Titanic**, 1911, p. 11 | https://www.ggarchives.com/OT/Titanic/25-ImageLibrary/WhiteStarLineBrochure-OlympicAndTitanic-1911.html |
| WS-SM | White Star's colour picture of the room | https://commons.wikimedia.org/wiki/File:Period_Drawing_of_1st_Class_Smoking_Room_aboard_Olympic.jpg |
| RAU | William H. Rau, Olympic's room from the forward port corner, 1911, signed on the negative; Library of Congress LC ds 10964, public domain | https://hdl.loc.gov/loc.pnp/ds.10964 |
| H1548 | Robert Welch (died 1936), Olympic's room from starboard, 1911, public domain | https://commons.wikimedia.org/wiki/File:SmokeRoom.jpg |
| H1549 | Robert Welch, the same room from the after starboard corner, 1911; for measuring | |
| RO-SMK | Olympic's room and its fate, with the list of fittings sold in 1935 | https://web.archive.org/web/20111103165044/http://www.rmsolympic.org/smoke.html |
| BRYANT | Nigel Bryant on Titanic's interiors: floor tiles seen in the wreck, the lost painting | https://trmaarchive.com/articles/nigelbryant/interior.shtml |
| LEE | Paul Lee, the sisters compared: flue, painting | https://www.paullee.com/titanic/switch.html |
| WPF | Later account after Beveridge 2009: only this room burned coal | https://en.wikipedia.org/wiki/First-class_facilities_of_the_Titanic |
| MARS2 | Notes on the wreck dives of 2001 and 2005: lamp of this pattern | https://web.archive.org/web/20100617011217/http://marconigraph.com:80/titanic/cameron/cameron2.html |
| ET1, ET2 | Forum: furniture, tile colours | https://www.encyclopedia-titanica.org/community/threads/first-class-smoke-room-furniture.17268/ , https://www.encyclopedia-titanica.org/community/threads/smoking-room-tile-colours.17870/ |
| GRACIE, BULLOCK, RHEIMS | The last evening | https://www.gutenberg.org/ebooks/67584 , https://www.gutenberg.org/ebooks/32166 , https://www.titanicinquiry.org/lol/depositions/rheims01.php |

**How it was measured.** The walls come from Fig. 83 of SB. The places of the cameras of RAU, H1548 and H1549 were solved against them, and then heights, windows, columns, seats and tables were read in at least two pictures where that was possible. The tables stand where DEC11 puts them. The forward port corner is set out as in RAU.

## Leather, floor, wood, shell, glass, metal
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Seats, cover | "embossed leather of a delicate green", one colour: #6D836A in the hollows to #9BAF93 on the ridges | words documented (BRO p. 11, both ships); exact green: guess | some later writers want dark red and say they have no proof (ET1) |
| Pattern in the leather | traced: one repeat 12 x 13 1/2 in, all over, also on the outside of the backs | Olympic (RAU) | part `trace` of `tex_smoking.py`: 301 matches in the back of the settee, 1 to 4 repeats laid over each other; found again in the plate at 177 points. Light to dark on the back of the settee is 1.44 in the plate, soft, and almost nothing on the polished seats: so one colour with a pressed relief and a sheen, not two tones. Depth of the relief: guess |
| Edges of the covers | rows of round brass nails | Olympic (RAU, H1548) | |
| Floor | linoleum tiles, unit of 16 in turned on its corner, red #984032 and blue #2E606E, colours change places from one unit to the next; plain border | pattern Olympic (RAU, 20 units averaged); red and blue later writer (BRYANT, wreck) | Olympic's surviving tiles are grey-green and brown. A Cunard visitor of 1911 calls the material rubber cork linoleum. The same tiles lay in Harland and Wolff's offices (RO-SMK) |
| Walls | mahogany, French polish, #723C29; panels of the same wood with a quiet figure | wood documented (SB p. 77); figure of the panels: guess | tone after WS-SM |
| Inlay | mother-of-pearl, #DDE0D6, let in flush: arabesques 1.45 x 5.1 ft, upright strips in three parts, palmettes, scrolls in the frieze, slanting blocks over the windows | material documented (SB p. 77); drawing Olympic (RAU, H1548) | seven pieces traced from RAU, the rest drawn after them |
| Carving | brackets under the columns, capitals, garlands, drops of flowers, cartouches | Olympic | modelled by eye |
| Painted windows of the casing | nine, painted glass in leads: three ships in rings, six figures, borders of small round panes, 6.3 and 2.8 ft wide | places and frames Olympic (RAU, H1548); lamps behind them: follows from the casing | schooner and sculptor traced from RAU, lyre player from H1548. The other pictures and all colours: guess |
| Bay windows | pairs of tall leaded casements with small ones above, landscapes and ships in eight-sided frames, four half-round lights over each bay | documented (SB p. 77, Figs. 83, 84); pictures and colours: guess | plain storm panes outside are in SB, not built (they cannot be seen from inside) |
| Fireplace | white marble, brass lattice at the sides, steel hood, two brass dogs, basket grate | place documented (SB p. 77, plans); form Olympic (H1548) | inside of the grate: guess |
| Lamps | gilt brass scrolls, cut glass globes hanging like acorns: 5 of nine lights, 7 of five, 16 of three; brackets of three candles | form and places Olympic; same kind seen in the wreck (MARS2) | RO-SMK lists 8, 11 and 20. The missing eleven are left out |
| Pipe covers | pierced brass skirting | Olympic (RAU; RO-SMK) | |
| Drinking glasses | carafe, two tumblers, plated tray on some tables | guess | not on any photograph of 1911 |
| Table tops | pale #B5AA8E, in a mahogany rim | pale tone Olympic (RAU, WS-SM); colour and material: guess | |
| Shades of the writing table lamps | pale gold silk in 40 pleats, a knotted fringe below, on a brass stem over a stationery box | form Olympic (RAU); silk, colour and number of pleats: guess | |

## Building and furniture
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Size | 65 x 63 ft over the bays, 12 ft 3 in high | documented | SB p. 77. RO-SMK: 64 ft x 62 ft 6 in x 11 ft 6 in |
| Style | "free adaptation of early Georgian of about 1720" | documented | SB p. 77 |
| Casing | x +-10.45, y -262.7 to -292.4, under the fourth funnel | documented | SB Fig. 83, DEC11 |
| Doors to the stairs | x -13.1 and 13.5, 2.6 x 6.9 ft, upper panels of plate glass | plan; glass: Olympic (RO-SMK) | same places as `afterstair` |
| Lavatory doors | (+-10.45, -268.6), panelled | documented (DEC11); RO-SMK "two panelled doors to lavatories" | |
| Bar | door at (10.45, -325.5), a second one to the starboard verandah | documented (DEC11) | look of the door: guess. Olympic's serving hatch beside the fire is told on the card |
| Revolving door | axis (-16.6, -328.1), drum 3.40 ft in radius inside, wings 3.20 ft, ceiling 7.32 ft | documented (SB p. 81 "draught-proof", plans); size: Olympic, measured in two photographs of the café side (`palmp.md`); "folding revolving door" RO-SMK | DEC11 draws the circle about 2.75 ft in radius. On the page the drum does not turn. Both half doorways are open without a leaf, and the three wings lie folded together against the port side of the drum: guess, because two photographs of the café look through the opening and show no wing (`palmp.md`) |
| Dividers with mirrors | x +-20 to +-27.6, y -294.6 and -295.7 | documented (plans); drawing Olympic (RAU, one face) | the camera of RAU puts the divider a foot or two further forward. The plan was kept |
| Ceiling | circles, eight-pointed stars, pockets; ribs 6 3/4 in wide | Olympic (RAU, H1548, H1549) | bay ceilings "moulded and painted panelled" (RO-SMK), their pattern: guess |
| Painting | our own view of shipping off Plymouth, 68 x 31 in | place and Wilkinson: SB; "Plymouth Harbour" later writers (BRYANT, LEE); lost | size after RO-SMK (Olympic's). Rodney Wilkinson's painting of 1996 is in copyright and was not used |
| Winged settee | 5.9 ft wide, 3.8 ft high | Olympic (RAU) | also used along the walls, where DEC11 shows settees |
| Curved settees by the fire | two | documented (DEC11); form: guess | Olympic had a straight high one before the fire (H1548) |
| Tub chairs, scroll-back, high and low chairs | 2.2 to 2.5 ft wide | Olympic (RAU, H1548) | which kind stood where outside the pictures: guess |
| Card tables | 2.5 ft square, raised rim, three-lobed trays under the corners | Olympic (RAU); places DEC11 | |
| Three-tier stands | 2.65 x 1.5 ft, 2.95 ft high, pierced brass rails | Olympic (RAU, H1548) | use unknown |
| Notice board by the revolving door | frame | Olympic; papers: guess, no words on them | |

## Cameras of the photographs (for "Old photographs")
Page yaw: 0 = bow, positive to port. Fields are for the whole picture.
| Photograph | Place (x, y, z over A Deck) | Yaw, pitch, roll | Field | Centre of the lens in the picture | Error |
|---|---|---|---|---|---|
| RAU, 8000 x 6039 | -26.65, -264.47, 5.82 | -147.9, .2, .2 | 68.3 x 54.2 | x .4275, y .4513 of width and height | half of 35 points under 7.6 of 1900, mean 9.7, worst 32 (pillar) |
| H1548, 1900 x 1432 | 20.86, -279.09, 5.53 | 152.4, .7, 0 | 71.1 x 56.6 | x .540, y .509 | see `smk/s_h48b.py` |
| H1549 | 24.94, -323.66, 5.31 | 25.8, 1.7, 0 | 65 | near the middle | fitted for measuring only |

## Guesses
Colours of all painted glass and six of the nine casing pictures, pictures in the bays, green of the leather, tone of the red and blue, figure of the panels, table tops, lampshades, inside of the grate, the clock, papers on the notice board, glasses and cards on the tables, pattern of the bay ceilings, second face and starboard copy of the dividers, look of the bar and lavatory doors, curved settees.

## Left out, because nothing shows it for Titanic
Spittoons, ashtrays, carpet, curtains (none in any photograph or text of 1911). Bell pushes (RO-SMK names them, no picture shows where). Eleven lamps. "Lights out at midnight" and the hour at which Andrews was seen: no source checked. The famous scene with the painting: BULLOCK does not mention it.

## Open
The after half of the revolving drum belongs to `palmp`. The two half doorways: x -20.0 to -16.6 and -16.6 to -13.2, 7.30 ft high, wall at y -327.6 (changed on 25 December 2026, together with `palmp`; open doorways without a leaf since wave 6). In the bake a lit box behind the doorway stands for the café, so the wings and the lining have light from that side; it is not exported.
