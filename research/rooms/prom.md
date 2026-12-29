# A Deck promenade, port and starboard

Files: `blender/rooms/prom.py` (layout), `blender/rooms/_prom.py` (pieces shared with B and C Deck), `blender/tex_prom.py` (textures `pm_*`), `web_next/src/rooms/prom.js` (12 cards), `blender/plans/rooms/prom.json` (floor, doorways, stair openings).

**Grades.** P = plan, sworn evidence or builders' text. O = photograph; "Titanic" or "Olympic" says of which ship. S = later writer. G = guess.

## Sources
| Short name | What | Link |
|---|---|---|
| BOT | British inquiry, report, description of the ship: screen 192 ft long "with large windows in it" | https://www.titanicinquiry.org/BOTInq/BOTReport/botRepAccomo.php |
| LIGHT | Lightoller's evidence, day 12, questions 13834 to 13845 and 13936 to 13949 | https://www.titanicinquiry.org/BOTInq/BOTInq12Lightoller01.php, https://www.titanicinquiry.org/BOTInq/BOTInq12Lightoller02.php |
| BROWNE | Francis Browne, Titanic's A Deck, port side, looking aft, 11 April 1912 | https://commons.wikimedia.org/wiki/File:Titanic%27s_A_Deck_promenade_on_portside.png |
| BROWNE2 | Browne, passengers at the after end of Titanic's A Deck, same day | https://commons.wikimedia.org/wiki/File:Passengers_of_the_RMS_Titanic.jpg |
| STUART | F. G. O. Stuart, Titanic leaving Southampton, 10 April 1912, starboard side | https://commons.wikimedia.org/wiki/File:RMS_Titanic_3_(cropped_to_ship).jpg |
| OLY-A | Olympic's A Deck by the forward entrance, about 1912 | https://commons.wikimedia.org/wiki/File:RMS_Olympic_promenade_deck.jpg |
| WELCH | Robert Welch, Olympic's enclosed B Deck promenade, May 1911 | https://commons.wikimedia.org/wiki/File:RMS-Olympic-Enclosed-Promenade.png |
| SB | *The Shipbuilder*, Olympic and Titanic number, June 1911: p. 22 (beams, camber), p. 102 (promenades), Fig. 84 (deck outside the smoking room), expansion joints on our scan 210 | https://archive.org/details/the_shipbuilder_special_numbers_images_201909 |
| CHIRN | Mark Chirnside, *Titanic's "A" Deck promenade enclosure*: fitted 9 to 31 March 1912; weather wall sketched on the plan on 14 February 1912 | https://markchirnside.co.uk/wp-content/uploads/2022/11/Titanic_sA-deckPromenadeEnclosureBTS2016-MarkChirnside.pdf |
| MENGOT | Roy Mengot on the builders' plans | https://trmaarchive.com/db/db-01/db_09.html |
| TRMA-W | Art Braunschweiger on the deck planking | https://trmaarchive.com/articles/planking/Deck%20Planking.htm |
| TRMA-C | Art Braunschweiger, paint and colour reference | https://trmaarchive.com/paint |
| MCNY | Deck chair from Titanic, Museum of the City of New York 2013.4 (read through a search result; the site refuses automated visits) | https://collections.mcny.org/asset-management/24UAKVKOL0 |
| BELFAST | Titanic Belfast, list of artefacts: chair with emblem and brass name holder | https://titanicbelfast.com/history-of-titanic/artefacts |
| RUG | Henry Aldridge and Son, steamer rug sold as used in a lifeboat | https://www.the-saleroom.com/en-gb/auction-catalogues/henryaldridgeandsonltd/catalogue-id-henry-10046/lot-20c52299-7387-4e5d-b252-b09900b1e55f |

How the measures were taken: the cameras of BROWNE and BROWNE2 were solved from points whose place is known from the plan (45 measurements on the first; mean error 4.6 and 6.5 px in pictures 3000 px wide). Everything else in the pictures was then turned into ship feet from them. Views `tport` and `tpass` stand at his two places; the numbers are in `research/making/prom.md`. The windows of the screen were measured on STUART against known points of the plan; they fit an even spacing of 4.54 ft within half a foot. OLY-A was tried too and gives only a rough stand (21.5 px), so nothing is measured on it.

## The screen
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Length | 192 ft with the weather wall; plated from y 92.3 to -102.9 | P | BOT; STUART |
| Windows | 42 a side: 13 forward of the joint at y 31, 29 aft of it, 4.54 ft apart | O, Titanic | STUART, starboard side counted one by one; port as its mirror |
| Clear size | 2.58 x 3.08 ft (31 x 37 in), sill 3.80 ft over the deck | O, S | STUART for sill and head; 37 x 31 in is the size modern writers give for the same pattern on B Deck |
| Ends of the plating | swept down to the rail in a curve | O, Titanic | STUART (both ends), BROWNE (after end) |
| Windows slide down, worked with loose handles | yes | P | LIGHT: "find the handles and lower the windows" |
| Form of handle, socket, guide rod; bronze sashes | crank with wooden grip on a square socket | G | no picture or text found |
| Inner lining: flat white panels, pale sill, cover strips | as Olympic's B Deck | O, Olympic | WELCH |
| Which windows are open | two under boat 4 to port, three others | G | LIGHT for boat 4, not which windows |
| Weather wall across the deck with one window and a sliding door | from y 88.1 at the side to 91.3 at the house, door 3 ft wide | P | Place from STUART (10 April 1912, solved with research/plans/stuart.py); window and door from CHIRN, MENGOT. Until 25 December it stood three feet too far forward, after a modern plan |
| Teak frames and panels of that door | | G | |

## Deck, walls, metal
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Planks | 5.0 in with black seam, laid fore and aft | S, O | TRMA-W; 5.3 to 5.9 in with the seam measured on BROWNE |
| Wood | yellow pine; teak margin along houses and side | S | TRMA-C. Tint: guess |
| Waterway | black | S | TRMA-C |
| Rail | teak cap, oiled, pale golden brown, 3.6 ft high | O, S | BROWNE for section and height; TRMA-C for the finish |
| Pillars, curved knees, bracket feet, plate stays | 9.08 ft apart, stays about 3 ft | O, Titanic | BROWNE |
| Line through rings on the pillars | taken for the coaling wire Lightoller names | O; link G | BROWNE, LIGHT |
| Overhead | bare plating with rivets, beams 10 in deep at every frame, box girder, pipes with collars | O, Titanic; P | BROWNE; SB p. 22 |
| Pipes to starboard | | O, Olympic | OLY-A |
| Lamps | shallow glass dish in a dark ring between two beams | O, Olympic | SB Fig. 84; BROWNE shows the places of some |
| Handrail on the houses | black, ball ends | S, O | TRMA-C; OLY-A |
| Lounge windows | dark wood casements with a transom, rounded corners | O, Titanic | BROWNE |
| Smoking room windows | the same, painted leaded lights standing behind clear glass | O, Olympic | SB Fig. 84. Pattern of the leads simplified |
| Hall windows | round-headed, half-round eye with bars, iron hooks at the edge | O, Olympic | OLY-A |
| Reading room bow | three lights with dark sashes | P, O | plate; outside form after OLY-A's neighbours |
| Cabin windows | brass frames | P | plan edits, "brass framed". TRMA-C says teak: conflict not settled |
| Doors to the entrances | varnished teak, one tall panel, oval light in a carved ring, hand board, slatted mat | O, Olympic | OLY-A |
| Other outside doors | white, long varnished oval round the knob | S | TRMA-C |
| Steel doors of the lockers and the fan room | white, long pull | O, Titanic | BROWNE2 |
| Sign plates over doors | form from OLY-A, where the words cannot be read; "1st Class Entrance" from a hanging sign on Olympic's B Deck; "Smoking Room", "Cloak Room" | O; words G | OLY-A, WELCH |

## Chairs and rug
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Chair | beech, cane seat, 37 3/4 x 22 1/2 x 54 in, bronze fittings | O, Titanic | MCNY |
| Star on the crest, brass holder with card behind | | O, Titanic | BELFAST |
| Curved slatted back, bowed leg rest of nine slats | | O | BROWNE, OLY-A |
| Folded chairs along the wall by the entrance | | O, Olympic | OLY-A |
| Varnish | red-brown | G | |
| Rug | double wool cloth, 59 x 59 in, green and black check with salmon and tan bands; back navy with rust and cream; round mark with star | O, Titanic by the seller's account | RUG |
| Folded rugs, corner turned back | | G | |
| Teak benches at the after end, to port | teak slats on dark cast supports with scrolls | O, Titanic; places G | pattern as in promb.md; BROWNE2 shows a chair with a rug to starboard, and that stands where it was |

## Doorways and stairs
Taken from `plans/prom_doors.json` and `web_next/public/portals.json` of 24 December. Stairs from `plans/flights_fit.json`: up to the Boat Deck fl_ab_fp, fl_ab_fs; openings down to B Deck fl_ba_p, fl_ba_s.
The plan shows the small houses over the steps up to the Boat Deck standing out into the recess aft of the lounge; they are built so.

## Guesses in one place
Window gear; which windows were open; where chairs and rugs stood, except the port group behind the lounge (BROWNE); words on the sign plates; tints of wood, varnish and planks; leaded pattern; that the starboard pillars and stays match the port side.

## What BROWNE and BROWNE2 changed on 24 December (after 17:00)
| Item | Before | Now, measured | Good to |
|---|---|---|---|
| Lounge bays, fronts | x 31.75 | x 32.45 and 32.33, y -116.7 to -126.5 and -138.0 to -147.7 | .2 ft |
| Lounge windows | .65 ft lower | 3.7 to 8.9 ft over the deck, 3.45 ft wide in the fronts, 1.9 ft in the slanting sides | .2 ft |
| Thin columns by the recess | 1.5 to 7 ft off | y -175.6, -184.7, -193.8, -199.1, -208.9, -218.3 | .5 ft |
| Round pillar between the bays | missing | x 32.7, y -132.1, 8.5 in thick | .3 ft |
| Box girder and pipes | .1 to .4 ft off | girder x 37.78 to 38.36; pipes at 37.2, 36.25 and 40.4, with a cross pipe into the house at y -153.8 | .1 ft |
| Pillars at the after end | thick | 3 in, at x -1.9, 14.2, -14.2, y -373.5 | .2 ft |
| Wall at y -368.1 | doors and windows by guess | steel doors at x -.81 and 4.9, round-headed windows at x 11.15, four pairs of high lights of ribbed glass 6.0 to 7.9 ft up | .3 ft; port half is a mirror, G |
| After edge of the Boat Deck | y -375.6 | y -374.2, between BROWNE2 (-373.6) and the plate (-374.6) | .7 ft |
| Lamps at the after end | under the beams | on flat bars, .27 ft lower, x 3.2, 11.2, 19.2, 26.9 | .3 ft |
| Strip across the planks | at the joint, y -200.45 | y -209.6. The joint in side and overhead stays where plan and doubled pillars have it | 1 ft |

Still different from the photographs: the deck's camber of 3 in is not built (the foot of the bulwark lies .25 ft lower on BROWNE2), and the first group of chairs does not lie exactly on Browne's.

## Left out
Steam whistle pipes and hoses that BROWNE shows without telling what they are; deck games; people; the two cranes of the after end, which stand on the open deck (Boat Deck).

## State on 24 December, 17:45
Finished, ready for its final light at .63. 103,440 triangles in the main shape, 176,240 in repeated shapes, 5.1 MB, 30 doorways. Trial at .1 of 17:20: all 12 markers seen from where they put the visitor, all doorways walked both ways, both flights to B Deck and both to the Boat Deck climbed up and down.
Border with the Boat Deck: y 113.4 forward, y -360 and -374.2 aft, x 32. `YA2` must be the same number in `prom.py` and `boatdeck2.py`.

## Open
1. The night lamps: a tested patch for the page's own files lies beside this work (see the report); without it the lamps glow by night but light nothing.
2. A Deck by night with that patch has not been looked at; B Deck and C Deck have.
3. Camber of the deck; places of the chairs to a foot.

**Doorways to the verandahs, 25 December 2026.** Head raised from 7.3 to 8.3 ft on both sides: the Library of Congress photograph ds.11022, taken from this deck through the port doorway, shows no lintel up to at least 8 ft (`palmp.md`). The opening is a flat arch like the vault behind it, crown 8.27 ft, and the wall closes the two corners over it. The bronze frame stands .12 ft clear of the opening, so that the café's own jambs show, and the inner skin of the wall is cut to the full opening. Portals to `palm` and `palmp`: 8.6 x 8.3 ft at (+-21.3, -358.25).
**The dark blue panelled surface behind the rail** is not part of this room. It is the page's plain stand-in panel for the open doorways to `boatdeck` (after end, 64 ft wide, and both sides), tinted by the dusk light here, and it goes as soon as that room has loaded (looked at with nine seconds of waiting: open deck, benches, mast, sea).


**Corrected on 25 December 2026 from STUART.** Forward screen y 88.7 to −102.9 (191.6 ft; the British inquiry says 192), windows 86.4 to −100.6, pillars of the open part at 107.4 and 98.4 forward, after end after BROWNE. Where a number further up in this file differs, these hold.