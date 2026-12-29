# After first class staircase, A, B and C Decks

Files: `blender/rooms/afterstair.py`, `blender/tex_afterstair.py` (textures `as_*`), `web_next/src/rooms/afterstair.js` (12 cards), `blender/plans/rooms/afterstair.json` (floor and 16 doorways). Room frame = ship frame, z 0 at A Deck, -9 at B, -18 at C.

**Grades.** *Documented* = plan, builders' text or a picture made for Titanic (P on the cards). *Olympic* = seen in a photograph of Olympic and used by analogy (O). *Later writer* (S). *Guess* (G). No photograph of Titanic's own after staircase is known to us.

## Sources
| Short name | What | Link |
|---|---|---|
| WELCH | Robert Welch, photograph H1579, Olympic's A Deck hall and landing, 1911, public domain; `refs/aft_welch.jpg` | https://commons.wikimedia.org (file name in `refs/log.json`) |
| CHERUB | Robert Welch, the bronze boy on Olympic's B Deck, May 1911, public domain, 636 x 410 | https://commons.wikimedia.org/wiki/File:RMSOlympicAFTStaircase.png |
| L20 | Bedford Lemere & Co., Olympic's A Deck hall, about 1920, public domain | https://commons.wikimedia.org/wiki/File:First_Class_Aft_Stairway_A-Deck_of_the_SS_Olympic.jpg |
| G10671 | Finished drawing for **Titanic's** restaurant reception room with these stairs, photographed March 1912 for Aldam Heaton & Co., National Maritime Museum, public domain | http://collections.rmg.co.uk/collections/objects/20395 |
| DEC11 | White Star Line, first class plan of **Titanic**, December 1911 | https://shiphistory.org/first-class-deck-plan-steamship-titanic |
| SB | *The Shipbuilder*, June 1911, printed pp. 68 to 69, 77, 112, 117 and the deck plates | https://archive.org/details/the_shipbuilder_special_numbers_images_201909 |
| ETCHES | Henry S. Etches, bedroom steward, United States inquiry, day 9 | https://www.titanicinquiry.org/USInq/AmInq09Etches01.php |
| TC | Studies of the bronze figures | https://www.titanicclock.com/the-titanic-cherub , https://www.titanicclock.com/sculpting-the-cherub |
| P87 | The smaller figure raised in 1987 | https://money.cnn.com/galleries/2012/pf/1203/gallery.titanic-auction/3.html , https://www.titanicconnections.com/?p=3079 (seen only as a search extract) |
| WP | Later account without its sources | https://en.wikipedia.org/wiki/Grand_Staircase_of_the_Titanic |
| CUN | Notes of a Cunard visitor on Olympic, 1911, quoted in a forum | https://www.encyclopedia-titanica.org/community/threads/decor-of-passageways.17039/ |
| MAT | `research/MATERIALS-FIRST.md` 1.1, 2.4, 3.7, Part 4 | |

**How it was measured.** The camera of WELCH and the shape of the stairs were solved together, with the stairs held to be the same left and right and each step 6 inches high. About 45 readings, typical error 1 to 2 units on a picture 1500 wide, worst 6. The stairwell that came out agrees with DEC11, and CHERUB was then solved on its own against the same stairs: first nosing 6.80 ft from the wall, steps .95 ft deep, rail 2.4 ft above the nosings in both.

## Cloth, floor, wood, metal, glass
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Seats, cloth | plain ribbed cloth, slate blue #3F5468, cord on the edges of the arms | colour borrowed from White Star's print of the forward stairs; weave and cord: guess | MAT. WELCH shows dark, plain settees. L20 shows figured cloth, about 1920, left out |
| Seats, form | low, rolled arms, short turned feet with brass cups | form Olympic (WELCH); feet: guess | |
| Seats, places | eight single seats on A Deck, long settees and chairs on C Deck | documented | DEC11 |
| Floor | linoleum tiles of 18 inches, pale #D9D3C2, dark star #3A3733 in every fourth place, rows shifted by two | Olympic on A Deck (WELCH), documented on B Deck (G10671), C Deck: guess | size: MAT after photographs of the wreck; material: CUN "rubber cork linoleum" |
| Dark line along the well and the lowest steps | 3 inches | Olympic (WELCH); its run round the curve and on C Deck: guess | |
| Treads and landings | pale linoleum #CFC6B2, metal edge | Olympic (WELCH); brass: guess | |
| Walls on A Deck, stairs, posts, rails | oak, honey brown #9A6B3F | oak documented for the forward stairs (SB p. 69, "exactly similar" for these); tone MAT | |
| Walls beside the stairs on B Deck | white panels | documented | G10671 |
| Walls on C Deck | oak | guess | as on the forward stairs |
| Balustrade | black iron #1F1D1A, garlands, rosettes and ovals in gilded bronze #A8813F, band of carved leaves under the rail | drawing Olympic (WELCH); "relieved by occasional touches of bronze in the form of flowers and foliage" SB p. 69; gilt tone MAT | |
| Bronze boy | dark bronze #4B3A28, torch in his right hand, on a round gadrooned oak stand | documented (G10671), pose CHERUB | our forward figure turned left for right; TC: very near, not an exact mirror image |
| Smaller bronze boys on C Deck | two, about half the size of the large one | later writer (P87); place disputed; pair, pose and size: guess | |
| Pineapples | oak, cone in a cup of curled acanthus leaves on four spreading leaves | Olympic (WELCH, CHERUB) and G10671 | on the middle post of C Deck: guess |
| Bead bowls | strung glass in gilded rims, 24 on A Deck, one under each half landing | form and most places Olympic (WELCH, L20) | row by the smoking room and lamps under the landings: by the same rule |
| Cut glass bowls on C Deck | 20 | guess | after SB Fig. 74 |
| Dome | 24 bays, pale glass in dark leads, 360 blocks, 120 brackets | Olympic (WELCH, L20) | crown and tint: guess |
| Clock | oak case, white dial, husks at the sides, near twenty past nine | Olympic (WELCH) | one of the 48 electric clocks of SB p. 117: likely, not recorded |

**The photograph of about 1920 (G10671) and the wood.** Checked on 25 December with the camera of `photos.js`: columns, rail, clock wall and floor fall on the photograph. Two things were redone after it: the carved band under the beam, now a row of upright acanthus leaves with turned-over tips on a rounded moulding (`tex_afterstair.py`, `frieze`; the leaf is drawn by us after the photograph), and the capitals of the columns further away, which had been plain lumps. The oak looks darker in the print than ours. We left ours light: the print is eight years younger than Titanic, and film of that time darkens brown. The pictures of 1911 and 1912 show pale oak.

## Building
| Item | Value used | Grade | Basis |
|---|---|---|---|
| Decks | A to C only, dome above, no way out to the Boat Deck | documented | SB p. 69 |
| Lifts | none here, all three are at the forward stairs | documented | SB pp. 68 to 69, DEC11 |
| Side flights | 7 risers, first one 4.5 ft from the middle, treads 11 inches | Olympic (WELCH) | |
| Main flights | 11 risers, steps bowed, .96 ft deep in the middle | Olympic (CHERUB); number documented by the deck height and DEC11 | |
| Side rails, lower flight | hand rail 2.90 ft over the nosings at the landing, falling to 2.50 at the foot, then level, 3.94 ft over the deck, into a square post at x +-8.05, y -13.45 (staircase frame), 3.44 ft high, turned 39.5 degrees on its own small foot | Olympic (CHERUB), measured on 25 December in the solved camera: eye -5.232, -255.408, 4.531, f 1033.5 px of 1145 | the first version curved the rail down to a square post that stood straight |
| The bronze boy's pedestal | round, carved | Titanic (G10671, the company's drawing) | Olympic's stands straight on the post (CHERUB) |
| Middle rail | swan neck on the landing, curl down to the post of the bronze boy | Olympic (CHERUB) | |
| Stairwell | corner posts 20.2 ft apart and 8.5 ft fore and aft | documented | DEC11, same in WELCH |
| Middle of the bow on A Deck | one post at the apex | Olympic | DEC11 draws two small circles instead |
| Side bays on A Deck | closed off as cabins A-36 (port) and A-37 (starboard), doors at (-20.6, -232) and (20.6, -232) | documented that both cabins existed (ETCHES); sides and doors: later plan | DEC11 still draws the bays open |
| Smoking room doors | x -13.1 and 13.5, 2.6 x 6.9 | plan of June 1911 | DEC11 draws the port one at x -15.4; kept, because the smoking room matches |
| Promenade doors | y -255.8, 2.8 x 6.9 | plan of June 1911 | DEC11 about 2 ft further aft; kept, because the promenade matches |
| B Deck | this space ends at x +-12.6, y -254.6; open on three sides to the reception room | documented | G10671 |
| Three free columns behind the stairs on B Deck | at x +-9.85 and 0 | documented | G10671. CHERUB shows none on Olympic at this place |
| C Deck doors | forward wall x -14.45 to -11.95 and 11.4 to 13.9; after wall x -10.1 to -7.6 and 7.4 to 9.8 | documented | DEC11 |
| Low doors under the side flights on C Deck | closed; small lavatories | documented (DEC11); look: guess | |

## Cameras of the photographs (for "Old photographs")
Page yaw: 0 = bow, positive to port. Sizes of the field are for the whole picture.
| Photograph | Place (x, y, z over A Deck) | Yaw, pitch, roll | Field | Centre of the lens in the picture | Error |
|---|---|---|---|---|---|
| WELCH, 3800 x 2866 | -11.388, -246.468, 4.781 | -65.07, 0, 0 | 67.3 x 53.4 | x .4672, y .4452 of width and height | 1 to 2 of 1500, worst 6 |
| CHERUB, 636 x 410 | -5.232, -255.408, -4.469 | -39.1, -.2, -.5 | 58.0 x 39.3 | see `rdas/ch2_cam.json` | mostly under 5 of 1145, worst 25 |
| L20, 2523 x 1858 | 19.600, -259.392, 5.157 | 46.4, -3.1, -.7 | 68.5 x 53.3 | see `rdas/b_cam.json` | fitted earlier, by eye |

## Guesses
Panels over the lower half landing and beside the lower flight, undersides of the flights, look of the low doors, of the smoking room and cabin doors, walls, lamps and ceiling panels of C Deck, line round the bow on A and C Deck, crown of the dome, weave of the cloth, pineapple on the middle post of C Deck, places and size of the small bronze boys, the louvred cases taken for heaters, the lower flight on C Deck as a copy of the upper one.

## Left out, because nothing shows it for Titanic
Palms, rugs, carpets, curtains, figured cloth, number plates, signs.

## For the neighbours
- `restrecep` (B Deck reception room): our box is x -12.6 to 12.6, y -254.6 to -233.4, open on three sides, ceiling underside 8.4 ft above the deck. Floor tiles run from the clock wall: star on the middle line at y -250.4, stars 6 ft apart across, rows 3 ft apart and shifted by half. Free columns at x -9.85, 0 and 9.85, y -252.8. The walls beside the stairs are white panelling.
- `deckC`: forward doors at x -14.45 to -11.95 and 11.4 to 13.9 (moved after DEC11 from -14.85 and 13.8), after doors at x -10.1 to -7.6 and 7.4 to 9.8, open sides at x +-23.2, 8.3 ft high.
- `prom`: our arched windows stand at y -251.7 in the walls x +-28.35: 2.15 ft wide, sill 2.75, top 7.25. The promenade draws no window there yet.

## Open (24 December, 17:54)
- The trial light of 17:46 was looked at on the page from twelve places: dome, ceilings, stairs, bronze boys, floors and cloth are in order. After it one thing was changed and has not been seen with light: the two corner posts on B Deck at (+-10, -247.5) got a light of their own, because the panel beside the short rail was black.
- Empty colour layers: in the trial of 17:25 five of 217 shapes, in that of 17:46 one (the gilt of `standbal1~`, a far version of a balustrade) left Blender with a layer of zeros and are black in the page. Cause not found. The layer is still in order after the last light (`afterstair.py`, lines 6 to 25, looks and would mend it), so it is lost between there and the exported file. Test after each light: `rdas/zero.py blender/raw/afterstair/room.glb` must show no near shape with "black 1.00".
- Triangles drawn on the page: 275,000 to 369,000, but 426,000 in front of the bronze boy on B Deck. That is over the limit of 400,000.
- As long as `restrecep` is missing, the white partition of the page stands .12 ft above the floor of A Deck and shows as a black line at x +-12.9.
- The doors have not been tried as a passage on the page.
- Hands and dial of the clock were not compared again after the last change of the case.
- The cameras of the three photographs are not yet in `photos.js`.

## Light
- The oak moulding round the dome lies in a gap a few inches high under the ceiling and came out nearly black. After each new light its corners are lifted to about .13 (half the light of the wood around it) in a ring round (0, -243.3), then the room is packed again. A choice of the eye.
