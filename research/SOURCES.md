# Forward Grand Staircase, A Deck and Boat Deck: source log

No photograph of Titanic's own staircase is known. Grades: **P** plan or period text covering both ships · **O** measured or read from 1911 photos of sister ship Olympic · **S** secondary source, original not checked · **G** best guess.

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Entrance hall | 56 x 33 ft | P | Boat Deck plan scaled from the 92 ft beam gives 55.8 x 32.4; Wikipedia states 56 x 33 |
| Stair width / well width | 16.4 ft at bottom newels / 20 ft | P | Same plan. Explains sources that say 16 ft and others that say 20 |
| Projection from bulkhead | 17 ft | P | Plan; same figure quoted from "Titanic: The Ship Magnificent" (seen second-hand only) |
| Boat Deck to A Deck | 9 ft 6 in | S | Encyclopedia Titanica forum, via search summary. TRMA lists 9 ft. Sets the scale of all heights here |
| Steps | 12 + 7 = 19, averaging 6 in | O | Twelve are visible in Rau’s views of Olympic. Titanic’s December 1911 first-class plan shows seven above the landing. This supersedes the first estimate of 18. The fitted model puts the landing at 76 in compared with 72 in for equal rises. See [the stair measurements](rooms/stairs2.md). |
| Dome opening | oval, about 20.4 x 23 ft | O | Photo rectified at ceiling height; the aft half is not visible and is mirrored |
| Clock panel, wall panels, balustrade, newels | see build.py | O | Read from rectified 1911 photos |
| Dome ironwork | oval / octagon / drop pattern | O | Rau, Boat Deck view |
| Floor: pale tile, dark medallions, border line | medallion spacing about 6 ft | O | Photo positions; overall layout beyond the photos is G |
| Colours: honey oak, blue seating, pale floor | - | P | 1911 White Star brochure painting (an artist's view) |
| Clock on Titanic | shown fitted | S | One account says a mirror stood in until the clock arrived |
| Outer columns, wall panels out of frame, furniture positions | - | G | Consistent with the photos, not documented |

Method: `solve2.py` recovers both camera positions from plan coordinates; `ortho.py` flattens the photos to scale. Typical misfit is a few pixels, worst about 14 px of 2121.

Images (all public domain on Wikimedia Commons): see `refs/sources.json`. Deck plans: The Shipbuilder, Midsummer 1911, via GG Archives.

Step count: recounted on two photos (12 risers from A Deck to the landing in each). The White Swan Hotel in Alnwick is reported to have a 13-step flight from Olympic's main staircase. That may be from another deck or count differently; not resolved.
Balustrade: *The Shipbuilder* (1911), as excerpted by GG Archives, calls it wrought-iron scrollwork recalling the French style of Louis XIV, under a large iron and glass dome. A bronze cherub was recovered from the wreck in 1987; RMS Titanic Inc. places it aft of the Grand Staircase, and accounts differ on exactly where it stood.


# Boat Deck

| Item | Grade | Basis |
|---|---|---|
| Outline, deckhouses, boats, funnels, vents, skylights | P | The Shipbuilder 1911, Plate III, scaled at .4637 ft per plan pixel |
| 14 lifeboats, 2 emergency boats, 4 collapsibles; 1,178 places; numbering | P | British inquiry report, Boats |
| Lifeboat hulls, covers, davits, name and flag on the bow | O | Rau 1911 (Olympic); photographs of Titanic, 11 April 1912 |
| Portholes and windows seen from outside | P/G | Every light belongs to a room of the deck plans. The Shipbuilder 1911, pages 69 and 106: sidelights "in groups of six and four" and "in double rows" at the first class dining saloon and the reception room. Page 91: "two large oblong sidelights, 22in. by 17in." to each first class cabin on C Deck. Lights of C to G Deck: White Star's plan of December 1911 where it lists them, else the builders' side view (research/plans/sidelights.py). Height and size of the double rows are a guess |
| Her side: name on both bows and the stern, edge of the black with its yellow line, anchors, hawse pipes, openings for the mooring ropes, rudder | P/G | Shape of the hull from the builders' plans; places and edge of the paint from F. G. O. Stuart's photograph of 10 April 1912 ([Wikimedia Commons](https://commons.wikimedia.org/wiki/File:RMS_Titanic_3.jpg)). Letters of the stern, tint of the yellow and shape of the rudder's foot are guesses |
| The long curve of the decks | P | Read from the lights in the builders' side view; its size from Stuart's photograph. The page shows it when she is seen from outside. On board the decks are level, so that rooms, doors and stairs fit |
| Masts, funnel tops, crow's nest | P | Heights from Stuart's photograph (research/plans/stuart.py) and, for the funnels, Thomas Barker's two pictures taken on board. The builders' side view draws the masts 5 ft and the funnels 8 ft taller. The tops of the four funnels stood level. The nest is as bright as the sky, the mast dark: white paint or a canvas cover, which of the two is not known |
| Forward screen of A Deck, 42 windows a side, pillars and swept ends on A and B Deck | P | Stuart's photograph for the forward end, Francis Browne's of 11 April 1912 for the after end. The screen comes out 191.6 ft long; the British inquiry's report gives 192 |
| Davit gearing, vents, bridge fittings, bow and stern gear | G | Simplified. Bridge fittings placed by eye |
| Sheer and camber of the deck | - | Left out |
| 37 seconds from order to collision | disputed | British inquiry report, from tests with Olympic; later writers argue for less |

Photo credits: Browne (gymnasium; Smith on the bridge), Barker (second class promenade, two views), Rau (Olympic). Two others were once credited to Browne: port side boats, and McElroy with Smith. All 11 April 1912 except Rau's. The man beside the gymnasium: books and web pages usually name Jacques Futrelle (for example https://laughingsquid.com/rare-photographs-taken-aboard-the-titanic-1912/, "believed to be"). Encyclopedia Titanica, "A Case of Mistaken Identity" (https://www.encyclopedia-titanica.org/a-case-of-mistaken-identity.html), finds little likeness to other pictures of Futrelle and a stronger one to Percival White, whom Aleteia names without a source (https://aleteia.org/2026/05/12/an-irish-jesuit-captured-the-last-of-the-titanic/). Not proven either way. Until 25 December our card called him Percival White as if it were certain.

# Swimming bath and Turkish baths

| Item | Grade | Basis |
|---|---|---|
| Rooms, bulkhead, dressing boxes, order of the hot rooms | P | The Shipbuilder 1911, Plate V |
| Tank 30 x 14 ft | P | The Shipbuilder text |
| Water just under 6 ft | P | Gracie, *The Truth about the Titanic*: "six-foot deep tank of salt water" |
| Pool room look | P | Period photograph; writers disagree which ship it shows |
| Cooling room: tiles, dado, gilt beams, dull red, lamps, Cairo screens | P/O | The Shipbuilder text; 1911 colour picture of Olympic's |
| Closing the watertight doors | P | Wheat, British inquiry |
| Tile colours at the pool, temperate, hot and steam rooms, door fittings | G | No picture known |

# Boiler room 3

| Item | Grade | Basis |
|---|---|---|
| Five double-ended boilers abreast, 15 ft 9 in x 20 ft, 17.5 ft apart; bunkers; bulkhead doors | P | The Shipbuilder text, Fig. 44, Plate VI |
| 159 furnaces | P | 24 x 6 + 5 x 3, from the text |
| Fronts and rivets | O | Works photograph, Fig. 45, for both ships. Furnace doors simplified |
| Telegraph case; white full, red stop, blue slow | P | Fig. 69; Barrett, British inquiry, Q. 1860 ("I think" for blue) |
| Escape ladder to the Boat Deck with a way off at E Deck, iron, on a slant | P | British inquiry report; Barrett Q. 1992 |
| Watertight door about 10 ft to starboard of centre | P | The Shipbuilder, Plate V, tank top; Halpern says the same |
| HALF light green | S | Halpern, *Titanic's Prime Mover* |
| Hoist at the aft port side; one ash ejector each side, aft | S | Halpern, for boiler room 3. Plate VI marks the ejectors in room 2 |
| Exact spots of telegraph, hoist, ladders, lamps; ejector shape; paint colour; barrows and tools | G | |

# Stateroom B-64

| Item | Grade | Basis |
|---|---|---|
| Layout, furniture, panelling, patterns of carpet and sofa | O | The Shipbuilder 1911, Fig. 104, printed in one colour before the ship was finished. Titanic's own B-64 was in the Empire style: Robert Welch, March 1912, https://commons.wikimedia.org/wiki/File:Titanic_B-64_suite.jpg |
| All colours | G | The coloured copies of Fig. 104 were tinted in modern times; checked against a scan of the original page |
| Room 13 x 17 ft | G | Estimated from the neighbouring suites in Fig. 91 (about 9.2 plan pixels to the foot) |
| Wood species, textile patterns, washstand fittings, lamps on the dressing table wall | G | |
| Occupant | - | None found |

# Gymnasium

| Item | Grade | Basis |
|---|---|---|
| 44 x 18 ft, 9 ft 6 in high, eight large windows, starboard side of the Boat Deck | P | The Shipbuilder 1911, text |
| Windows, white panels over an oak dado, beams, columns, floor with small dark diamonds | O | William H. Rau, Olympic, June 1911 (public domain). Positions measured from its perspective |
| Punch bag and board, rowing frame, belt cabinet, upright machines, height gauge, wicker chairs | O | Same photograph. Small mechanisms are simplified |
| Route map: frame, title, land | O | Same photograph. Redrawn from Natural Earth coastlines (public domain). Exact track lines approximate |
| Poster of the two ships | O/G | Some of the wording is legible in the photograph. The picture is our own drawing |
| Riding machines | P/G | The Shipbuilder and the 1911 brochure mention riding. The camel is from later accounts. Shape and place are guesses |
| Cycles and race dial | O | Robert Welch's photograph of Titanic's gymnasium, March 1912: two fixed cycles, the dial's numbers, both hands and their discs. The red and the blue of the discs come from later accounts |
| Door by the entrance porch | P | The Shipbuilder 1911, Plate III. The door's design is a guess |
| Maker: Rossel, Schwarz and Co., Wiesbaden | P | The Shipbuilder 1911 |
| All colours | G | |

# First class lounge

| Item | Grade | Basis |
|---|---|---|
| 59 x 63 ft, 12 ft 3 in high, Louis Quinze, details from Versailles | P | The Shipbuilder 1911, text |
| Walls, bays, posts, curved wall, door positions, every table, chair and sofa | P | The Shipbuilder 1911, Fig. 80, scaled from the printed plan |
| Panelling, bookcase, sconces, ceiling, oval and lamp, furniture shapes, cloth pattern | O | Robert Welch, Olympic, 1911 (public domain). Carving is simpler than the real work |
| Fireplace in the middle of the forward wall | P | Fig. 80; "homelike fireplace" in the 1911 brochure |
| Fireplace marble, mirror, grate | G | No clear photograph found |
| Diana of Versailles statue | P | Found on the wreck in 1986 and again in 2024 (RMS Titanic, Inc.). Ours is a simplified figure |
| Leaded windows | P/G | "Great windows of leaded-glass" in the brochure. The pattern is a guess |
| Oak shade, carpet and upholstery colours, clock faces, books | G | The photograph is black and white |
| Way aft from the lounge to the palm court | - | A shortcut. The smoking room and after staircase between them are not built |

# Verandah and palm court (starboard)

| Item | Grade | Basis |
|---|---|---|
| 30 x 25 ft, closed in except at the after end; one each side, revolving door from the smoking room on the port side only | P | The Shipbuilder 1911, text |
| Walls, bay, after opening, tables and chairs | P | The Shipbuilder 1911, Fig. 83, scaled from the printed plan |
| Trellis, cove, climbing plants, mirrored arches, terms and lamps, beams, checkered floor, wicker | O | Photograph of Olympic, printed 1912 (public domain); The Shipbuilder, Figs. 85 and 86 |
| "Treillage of the Louis XVI period" | P | White Star Line brochure 1911 |
| Windows in the bay and after wall | P/G | Bay windows are on the plan. The two beside the opening are guesses |
| Ceiling height 9 ft 6 in | G | The height of A Deck in our model |
| Sliding bronze doors | G | A reading of the dashed line on Fig. 83 |
| Green behind the trellis, floor and cushion colours, position of the potted palms | G | |
| No smoking on this side; children playing here | - | Later histories only |
| Stretch of open deck outside | G | A stand-in. The full deck is in the Boat Deck model |

# Reception room and staircase down to D Deck

| Item | Grade | Basis |
|---|---|---|
| Walls, pillars, wells beside the stairs, doors, every table and nearly every chair and sofa | P | The Shipbuilder 1911, deck plan, scaled from the 92 ft beam |
| Ceiling, beams, pillars, wall panels, oak round the stairs, foot of the stairs, wicker, sofas | O | William Rau, Olympic, 1911; Harland & Wolff, Olympic, 1913 (both public domain) |
| Tapestry: layout, light and dark | O | Rau, Olympic, June 1911, at full size (3874 px): two pairs of trees, water with a pale far bank, a man in a cap leaning forward with one leg back, a light border with darker ornament, a rosette in the middle of the long sides, blocks at the corners |
| Tapestry: subject | O | "Chasse de Guise", White Star brochure, 1911. Les Belles Chasses de Guise is the old name of the twelve Hunts of Maximilian in the Louvre ([French Wikipedia](https://fr.wikipedia.org/wiki/Tenture_Les_Chasses_de_Maximilien)). September has a man in the same pose, holding a hound, at its left edge. Likely, not proven |
| Tapestry: figures, leaves, colours | G | Taken from photographs of the Louvre's July and September scenes (Wikimedia Commons, public domain). Pale stockings and the dark hound between the legs follow the 1911 photograph. The border scrolls are ours |
| Candelabrum | O/G | Present in both photographs and the brochure drawing. The number of branches is a guess |
| Piano | P/G | Place on the 1911 plan. Plain case, no clear photograph found |
| Leaded windows | O | The Shipbuilder's picture of 1911 (one colour), adapted. Seen on the wreck by James Cameron's cameras |
| Carpet, green cloth, straw colour of the wicker | G | Guided by the brochure drawing, which is an artist's view |
| B and C Deck landings, painting on them | O/G | Olympic had framed paintings here. The subject is invented |
| C Deck entrance, purser's window | P/G | British inquiry report places the offices here. The counter and grille are guesses |
| Mrs Lines, Ismay and Smith | P | Deposition of Elizabeth Lines, 1913. Ismay disputed pressing for speed |
| Flight down to E Deck, entrance lobby by the gangway doors | - | Shown but not built |

# First class dining saloon

| Item | Grade | Basis |
|---|---|---|
| 92 x 114 ft, 532 seats, small tables | P | The Shipbuilder 1911, text and plan. The brochure rounds up to 550. We drew 528 |
| Walls, screens, bays, doors, every table | P | The Shipbuilder 1911, deck plan |
| Ceiling, pillars, beams, chairs, floor pattern, oak wall and piano | O | Underwood & Underwood, Olympic, about 1911 (public domain), camera solved and flattened to scale |
| Carving on the oak wall | G | Too small in the photograph to copy. Arches, panels and piano are placed from it |
| Chair leather green | O | White Star's coloured picture of the saloon, 1911; see MATERIALS-FIRST.md. An earlier line here said reddish brown after the brochure, which does not say so. Changed 24 December 2026 |
| Floor is linoleum; its colours | P/O | The Shipbuilder for the linoleum. Deep blue, red and yellow ochre from pieces of Titanic's floor on the sea bed (Ken Marschall). Which shape had which colour: G |
| Leaded bays, lit from behind | P/O | Plan and picture of 1911 (one colour); the pale yellow of the glass from White Star's own colour picture |
| Cloths, napkins, lamps | O | Bain Collection photograph of Olympic, 1911 (public domain). Red silk, roses and place settings are guesses |
| Captain's table | P | Frederick Ray, United States inquiry, and a table on the plan in that place |
| Captain Smith on the last night | P | He dined in the restaurant on B Deck, not here |
| Johnson and the stewards; Ward finds the room empty | P | British inquiry (Johnson), United States inquiry (Ward) |
| Pantry behind the after doors | - | Not built |

Measured sizes and the changes made after checking: `PARTS-D-DECK.md`.

# Third class cabin

| Item | Grade | Basis |
|---|---|---|
| Berths, washstand, towels, pillows, casing, beam | O | Byron Company photograph of Olympic, 1911 (public domain) |
| Size, blue of the checks, cover pattern, door wall, passage | G | |
| 706 carried, 178 saved | P | British inquiry report |

# The decks, A to the orlop: cabins, passages, crew and working rooms

These come from the plans through `blender/decks.py`; they are not modelled one by one. Each fabric, carpet, floor, wall and wood has its own row, with source and grade, in [MATERIALS-FIRST.md](MATERIALS-FIRST.md) and [MATERIALS-OTHER.md](MATERIALS-OTHER.md). Where Titanic differed from the 1911 plans is in [TITANIC-DIFFERENCES.md](TITANIC-DIFFERENCES.md). Who slept or worked where is in [PASSENGERS.md](PASSENGERS.md).

| Item | Value used | Grade | Basis |
|---|---|---|---|
| Rooms, walls, windows, hatches | Traced from the deck plates and set to ship feet | P | The Shipbuilder, June 1911, plates III to V. Drawn while both ships were building, and they show Olympic |
| Titanic's own arrangement | A and B Decks throughout; changed rooms on C, E, F and G Decks | P/S | White Star's plan of December 1911 and modern plans drawn from the builder's; every change has its source in TITANIC-DIFFERENCES.md |
| Doors | About 1,640 swings are drawn on the plates and used as drawn. About 500 more were needed and open on to the nearest passage | P/G | Plates. Ways in the plates leave out are a guess |
| Cabin numbers | A to E Decks | P/S | The printed first class plan, and the numbers survivors gave. F and G Deck cabins carry no number, because I found no list I trust |
| Watertight doorways on E Deck | Nine openings in Scotland Road and the starboard passage, 3 ft wide | P/G | The number follows the 1912 report and the 1911 plate; the width is a guess |
| Small stairs, ladders and spirals | About 190 flights, each with the steps drawn on the plate | P/G | Plates; "two ladders 4 ft wide" for third class, The Shipbuilder. Rise, rails and treads are a guess |
| First class cabins | White panelling, mahogany, brass or mahogany beds, carpet; oak in the oak rooms | P/O | The Shipbuilder, pp. 90 to 91, and its photographs of Olympic; MATERIALS-FIRST.md part 3 |
| Second class cabins | White enamel, mahogany berths, navy moquette with cream scrolls, patterned curtains, linoleum tiles | P/O | The Shipbuilder, p. 100; White Star brochure; photographs of Olympic's cabins (Greenwich G10779, G10780); MATERIALS-OTHER.md 2.7 |
| E-43 to E-88 | Second class berths, but a small diamond carpet, since they could be sold as first class | O/S/G | Photograph of Olympic's E-89 for the figure; its use in these rooms from Titanic: The Ship Magnificent, ch. 34; colour a guess |
| Third class cabins | White boards, bare painted steel on the ship's side, two-tier berths, red-brown floor, red and cream company coverlet | P/O | White Star brochure; Byron's photograph of an Olympic cabin; surviving coverlets; MATERIALS-OTHER.md 3.4 |
| Crew quarters | Galvanised two-tier bunks by the number on the plan, lockers, tables, bare red-brown floor | P/G | Numbers from the plates; bunks from The Shipbuilder, pp. 100 to 102. How they stood is a guess |
| Galleys, pantries, bakery, butcher | Ranges, ovens, sinks and shelves by the kind of room | P/G | The Shipbuilder on the galleys; the places inside each room are a guess unless the plate draws them |
| Hospitals, barber's shop, post office, mail room, hold | As far as testimony, photographs and the plates go, then plain working furniture | P/O/G | MATERIALS-OTHER.md parts 2, 4 and 5 |
| Names on the provision cases | Hibbert, Oakley & Watling, Palethorpes | S/G | Suppliers named for the ship; that their cases stood here is a guess |
| Lamp room | Oil lamps for the boats, about 10 in high and 6 in square; spare lanterns, oil tank, trimming bench | S/G | Boat lamps from Titanic: The Ship Magnificent, ch. 23. Shelves, bench and tank are a guess |
| Carpenter's shop | Bench, tools, timber rack | G | Only its name and place are on the 1911 plate |
| Places of furniture | First class as printed on White Star's plans, where they show it; elsewhere arranged to fit | P/G | Cabin plans of 1911; the rest is a guess |
| Number and place of lamps | One or more to each room by its size | G | The Shipbuilder gives about 10,000 lamps in all, not where they hung |

Not built yet, and closed off for now: the rooms listed under Status in [WHOLE-SHIP.md](WHOLE-SHIP.md).

# Ways about the ship (added so that every ladder and stair can be used)

| Item | Grade | Basis |
|---|---|---|
| Two stairs from the forward well deck to the forecastle; two crew ladders from it up to A Deck | S | ggarchives deck descriptions; Forecastle Deck article. Exact spots by eye |
| Crow's nest ladder | G | The real one ran inside the hollow foremast (NOAA Ocean Exploration; Titanic Pages). The rungs outside the mast are a stand-in |
| Docking bridge above the poop | P | British inquiry report. Its ladder is placed by eye |
| Rowe at the after bridge; the iceberg passing the stern | P | US Senate inquiry, Rowe; British inquiry, 24 May 1912 |
| Steps from the Boat Deck down to A Deck aft, ladders and steps at the after well deck, ladders to the officers' house roof and the bridge wings | G | Placed by eye |
| B Deck level of the staircase: forward walls and doors, lamps | G | Repeats the pattern of A Deck |
| Ladder to the compass platform | G | Platform on the 1911 plan; ladder by eye |

# The bridge and wheelhouse

Grades: P documented for Titanic, O based on Olympic, S stated in a secondary source, G best guess.

| Item | Grade | Basis |
|---|---|---|
| Outline of the bridge front, screens 27 ft apart, wheelhouse 28 ft wide with recessed side doorways | P | The Shipbuilder 1911, Plate III, measured on the plan |
| Wheelhouse front flat, not curved as on the plan | S | Encyclopedia Titanica and Titanic Connections, as quoted in search results: Olympic's was curved, Titanic's flat. The articles themselves could not be opened |
| Nine windows in front, five in the wheelhouse | S | Wikipedia, "Titanic navigation bridge" |
| Five telegraphs, matching engine pair at the two ends, relay, docking and emergency | S | Same, and Encyclopedia Titanica as quoted in search results |
| Which telegraph stands where between the ends, and all distances | G | By eye |
| Engine orders on the dial | S | Wikipedia. Layout of the dial by eye |
| Docking orders: slack away, let go tug, all clear, not clear | S | Quoted in search results from one source. Dial layout by eye |
| Both engine telegraphs at "Full speed astern" just after the impact | P | British inquiry, Boxhall, 15349 to 15350 |
| Watertight door lever on the bridge | P | US inquiry, Olliver; British inquiry, Boxhall, 15352. Its exact spot and shape are guesses |
| Course board with a small light; course N 71 W | P | British inquiry, Hichens, 939 to 941 and 1005; US inquiry, Hichens. Look and place by eye |
| List indicator "like a clock" in front of the compass; five degrees to starboard | P | US inquiry, Hichens. Look by eye |
| Two clocks in the wheelhouse | P | British inquiry, Hichens, 944. Place by eye |
| Blinds, closed after sunset (shown raised, because it is daytime here) | P | British inquiry, Hichens, 1002 to 1003 |
| Telephone from the crow's nest, answered by Moody | P | British inquiry, Hichens, 978 to 985 |
| Four telephones and where they led | S | Wikipedia. Type and place by eye |
| Main wheel with telemotor and compass; second wheel on the open bridge; helm indicator hung from its ceiling | S | Wikipedia. Shapes by eye |
| Submarine signal receiver, log desk, panelling, lamps, notice boards, small dials on the back wall | G | The receiver is in Wikipedia; its look and place are guesses |

# How she steers

The motion is in `web/src/ship.js`. `node web/src/handling.test.mjs` runs the ship through the trials below and fails if she drifts from them.

| Item | Grade | Basis | Our ship |
|---|---|---|---|
| Two points (22.5 degrees) in 37 s, hard over at 74 revolutions, about 21.5 knots; 1,200 to 1,300 ft run | O | British inquiry, Wilding, 25292 to 25293, test on Olympic | about 36 s, about 1,290 ft |
| Stopped from 60 revolutions, about 18 knots, in about 3 min 15 s and just over 3,000 ft, both engines reversed, helm amidships | P | Same, 25295. Wilding thought the engines were reversed slowly, so the distance may be on the long side | about 3 min 14 s, about 3,060 ft |
| Turning circle 3,850 ft wide at 21.5 knots | S | Roy Mengot, TRMA. The inquiry's own curves are not printed with the evidence | about 3,850 ft |
| Forward travel in the turn | S | Mengot gives about 2,100 ft. **Ours is about 2,750 ft.** Both cannot be met together with the 37 seconds, and we kept the sworn figure. Mengot doubts the 37 seconds | 2,750 ft |
| Revolutions: half 50, slow 30, dead slow 20, full 75 | S | Samuel Halpern, "Speed and Revolutions", from evidence by Fleming, Smith and McKimm. 75 was said of reduced full speed near the coast; he takes it for the open sea | same |
| Speed at each number of revolutions | S | Halpern's calculated table for Titanic: 22.15 knots at 75, 15.71 at 50, 8.83 at 30, about 6.2 at 20 | same |
| Middle propeller not used astern | S | Halpern; the inquiry report says the turbine drove ahead only | rudder weaker while the engines run astern; by how much is G |
| Rudder to 40 degrees | P | Hichens, 997 to 998: hard over was forty degrees | same |
| Hard over in 6.5 s | S | Mengot infers 5 to 7 s | same |
| Gaining speed, speed lost in a turn, full astern speed, slide in a turn | G | No source found. Fitted so the trials come out right | |
| Which way the wheel turned, and how far | G | Writers disagree. Ours turns the way the ship goes | |
| Starting course N 71 W | P | Hichens | |
| Orders named for the tiller, opposite to the way she turned | P | Hichens, 948 to 1014: "Hard-a-starboard", and she swung to port | |

Not read: "She turned two points in 37 seconds" at Encyclopedia Titanica, which blocks automated readers. The ship does not lean in a turn, because no figure was found.

# The night of the iceberg

The encounter is in `web/src/berg.js`. `node web/src/berg.test.mjs` replays the orders of that night and fails if the result stops matching the evidence.

| Item | Grade | Basis | Ours |
|---|---|---|---|
| Lamps and lighted windows on the open decks | O/G | The lamps hang where the photographs of 1911 and 1912 show them. How bright the deck was that night nobody recorded, so the strength is a guess |
| Darkness ahead of the bridge | P | British report, answer 12: the fore scuttle hatch "was closed to keep everything dark before the bridge" |
| 11.40 p.m., no moon, clear, flat calm, no wind | P | Fleet, 17245 to 17256; Lee, 2401 to 2407. Lee spoke of haze ahead, Fleet of a slight haze, and the Commissioner did not accept Lee's | clear |
| About 22 knots | P | Report on speed; Rowe's log, 17608 to 17613 | 22.15 knots |
| Seen about 500 yards off | P/G | The report's inference, not a witness's figure. Fleet could not say (17290). Lee: half a mile or more, perhaps less (2447) | 500 yards, with half a mile and a mile to try |
| Hard-a-starboard, then stop and full astern | P | Report; Boxhall, 15346 to 15355. The report has the order with the bells. **Hichens put half a minute between them (973)** | 3 s after the bell |
| Whether the engines were really reversing before the blow | P | Disputed. Barrett had a "stop" signal just before (1860 to 1868); Boxhall heard Murdoch say he had reversed | as the report |
| Order to blow: 37 s | P | Report, from the Olympic test, helm only | 43 s, because reversing weakens our rudder |
| Head swung two points at the blow | P | Hichens, 949 to 953 | 23.7 degrees |
| Struck about 20 ft from the stem, starboard | P | Fleet, US inquiry; Lee, 2452 | 20 to 25 ft |
| Damage over about 300 ft in about ten seconds | P | Report. **Wilding put the first and last holes about 500 ft apart (20422)** | 276 ft, 9.5 s |
| Six compartments opened | P | Report; Barrett, 1868 to 1937, for boiler rooms 6 and 5 | the same six |
| Hard-a-port after the blow | P | Olliver, US inquiry, alone. Boxhall reported Murdoch meant to but was too close (15355) | ordered once she is clear |
| Which floodings she could survive | P | Report; Wilding, 20364 and 20820. Mixes they did not cover are shown as "No one can say" | same |
| Head on: 80 or perhaps 100 ft of bow crushed, afloat, men in the bow killed | P | Wilding, 20266 to 20284 | 90 ft |
| Berg about 66 ft high | P | Fleet about 50 or 60 ft (US); Scarrott, about boat deck height (359); Olliver the same or a little higher. Boxhall saw it as low-lying | 66 ft |
| Long and low, like Gibraltar, white fringe on top | P/G | Scarrott, 361 to 362; Lee, 2441 to 2442. The detail is invented | |
| About 600 ft wide | G | No witness gave a width. It is what the report's distance and swing need if the ice lay dead ahead | 603 ft |
| How the ice pushes her aside | G | Fitted to the length of the damage | |
| Bright stars | S | Positions worked out for 41 46 N, 50 14 W, about 02.48 Greenwich time, from catalogue places entered from memory; Polaris, Capella and the Twins checked by hand. Faint stars are scattered at random; no planets | |
| Lit windows, bell pitch, sounds | G | Sounds are synthesised. Olliver: a long grinding, not many seconds | |
| Dark wheelhouse | P | Hichens, 1002 to 1005: blinds closed, only the compass and course board lit | |

Not read: later pages of Fleet, Lee, Scarrott, Olliver, Hichens and Barrett.

# Who had which cabin

The deck plan finds people by name and says who had a room. `research/people.py` makes that from `research/PASSENGERS.md`, which gives the source and grade of every line: the printed list of 10 April 1912 found on the steward Herbert Cave (Nova Scotia Archives), testimony of 1912, letters and memoirs, and later researchers. Where these disagree, the plan says "uncertain".

Everybody else, 963 passengers whose cabins no paper gives, comes from [Passengers of the Titanic](https://en.wikipedia.org/wiki/Passengers_of_the_Titanic) in Wikipedia (CC BY-SA 4.0; names, ages, homes and lifeboats), read on 25 December 2026. It was compared name by name with the titanic3 list of [Vanderbilt University](https://hbiostat.org/data/repo/titanic3.csv). Four things were put right where the other list and its context showed a slip: Thomas Clinton Pears' first name, a missing name (Aurora Adelia Landergren), and the fates of Ernst Adolf Sjöstedt and Len Lam, who were lost.

# How it is lit and surfaced

The fine grain in the paint, wood, metal, cloth and stone is drawn by our own code, not photographed. Sunlight outdoors is live. The sun's direction is chosen for looks.
