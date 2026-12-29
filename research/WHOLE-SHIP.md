# The whole ship: how it was built up

**Finished on 25 December 2026.** What is left is in [NEXT.md](../NEXT.md).

Mike, 23 December 2026: finish the entire ship, every nook walkable, accurate enough for someone who knows her well, materials as good as possible.

## Main source, found 23 December
The Shipbuilder, Olympic and Titanic number, June 1911. Public domain scan at the Internet Archive, item `the_shipbuilder_special_numbers_images_201909`. Pages are 4035 x 5600, folded plates about 11,000 x 5,600.
Scan page numbers: text 189 to 341. Plate III (profile, Boat Deck, A) 316. Plate IV (B, C, D, E, poop, forecastle) 318. Plate V (F, G, orlop, tank top) 320. Plate VI (boiler rooms 1 and 2) 322. Engine room elevation 324. Engine room plan 326.
Local copies in `research/plans/` (not in git).

## Rules
- The plates show both ships as designed in 1911. Where Titanic differed, follow Titanic and say so on the marker.
- Grades: P plan or period text, O measured from Olympic photographs, S secondary source, G best guess.
- One frame for the whole ship: x to starboard, y forward from the bulkhead behind the Grand Staircase, z up from each deck. Feet.

## Materials (Mike, 23 December: his wife is acute to textures and textiles)
- Every fabric, carpet, wood, leather, tile and metal finish gets its own row in `MATERIALS.md`: where it is, what it was, colour, source with page, grade.
- The history card for a room names its materials and cites the source. Anything undocumented is marked as a guess on the card too, not only in the log.
- Recheck the rooms already built: lounge, palm court, reception room, saloon, gymnasium, Grand Staircase, B-64, Turkish baths, third class cabin.

## Status
- 25 Dec, 16:53 and 17:25: eighth and ninth release. Every deck in its last light, the ship from outside, fabrics and carpets redrawn after their photographs, no doorway blocked by furniture.
- 25 Dec, midday: seventh release. New: galley, port palm court, starboard palm court rebuilt, third class general room, smoking room, stairs and open space, squash court, dynamo room, shaft tunnels, holds; lifts that run from A to E Deck; the gymnasium door open as on 11 April 1912; the page "How she was built". Still to come: the last light on D4, E4 to E7, F, G, O, A, B, C2 to C4, D1, D2, and the refitted cooling room, café, palm courts and third class rooms.
- 25 Dec, 08:01: sixth release. Restaurant, smoking rooms, second and third class dining saloons, second class stairs, six boiler rooms, baths and Boat Deck rebuilt after photographs.
- 24 Dec, evening: third release. The whole first class staircase from the Boat Deck to D Deck with its three lifts, the lift lobby on D Deck with the way down to E and F, the redrawn Boat Deck with officers' quarters and Marconi rooms, the promenades of A, B and C Deck, the after first class staircase, the turbine room; lounge, palm court, gymnasium and reception room lit again with corrected textiles; B1 and C2; 21 of 29 deck stretches in the corrected layout. "Old photographs": 15 pictures in 8 places. Doorways blocked by furniture: 2 (F Deck, before 45), gone when F1 and F4 get their new light. How it was joined and what went wrong: `research/making/joining.md`.
- 24 Dec 17:34: second release. New on the page: first class reading and writing room, engine room; 26 deck sections packed again without the black furniture edges; two library markers moved.
**As it stood on 24 December 2026.** First release of the ordinary decks on 24 December, 15:45: D, E, F, G and the orlop whole, parts of A (forward cabins, after cabins) and C (forecastle machinery, steering gear), the reception room, dining saloon, Café Parisien and second class library, all joined by doors that open. 1,790 of 1,797 rooms can be reached on the plans. `blender/doorcheck.py` lists doorways where furniture still stands too close (29 on the corrected plans, not lit yet).
Waiting for new light in the corrected layout: E6, E7, F1, F3 to F6, C5. Waiting for the decorated staterooms: B2, B3, C3, C4. Next: the briefs in `keep/BRIEFS.md` (boilers, smoking rooms, second class dining, restaurant, third class rooms, galleys, suites, holds, tunnels).

Order of work: 1 trace plans, 2 sources for materials, 3 recheck textiles in built rooms, 4 Marconi + officers + smoking + reading rooms, 5 restaurant + Cafe Parisien + B and C decks, 6 E Deck + squash + mail, 7 second class, 8 third class + galleys + crew, 9 engine, turbine, boilers, 10 holds, tunnels, deck curve, 11 checks, 12 release.

### Done
- Every deck of the 1911 plates traced and named (`plans/lab/*.json`, names pinned to points on the plate, so re-tracing is safe. Do NOT re-run lab.py: the .txt numbering is older than the wall fixes. Additions go in `lab/more.json`).
- `plans/feet.py`: plate pixels to ship feet for every deck. x to starboard, y to the bow from the bulkhead behind the Grand Staircase.
- `plans/rooms.py <deck> [pic]`: rooms with straight walls and doors, written to `blender/plans/<deck>.json` as {deck, rooms:[{id,k,n,p,holes,a}], doors:[{a,b,x,y,u,w,src}]}. src plan = swing drawn on the plate, guess = put on to the nearest passage. About 2,100 rooms, 1,600 doors on the plate.
- `plans/stairs.py`: every flight of steps on the plates in ship feet (`stairs.json`).
- Deck heights in feet below the Boat Deck: A 9.5, B 18.5, C 27.5, D 38, E 47, F 55.5, G 63.5, orlop 71, tank top 79.

### How the whole ship fits together (decided 23 December, evening)
- Every new space uses ship x and y, with z = 0 at its own deck floor, and `org: [0, 0, -depth]` in its page entry. Older rooms keep their own frames and get an `org` too.
- Named rooms are modelled one by one from photographs (`blender/rooms/<id>.py`, guide in `blender/GUIDE.md`, not in git). Each writes its floor outline and doorways to `blender/plans/rooms/<id>.json`.
- Everything else (cabins, passages, service rooms, stores) comes from `blender/deckkit.py`, which reads the plan of a deck, leaves out the claimed floors, and dresses each room by its kind.
- Doorways are `portals`. The page draws the space behind an open doorway in a second pass with the camera moved into that space's frame, on the same depth buffer, so there is no loading screen between rooms.
- Trial bakes go to `web_next/public_try` (port 5393), finished ones to `web_next/public` (port 5392), released ones to `web/public` (port 5391).

### Rooms being built by helpers, 23 December
Wave 1: officers (with boatdeck exterior), smoking, reading + afterstair, restaurant + cafe, library2 + smoke2 + stair2f + stair2a, engine + turbine.
Wave 2, not started: suites, dining2 + galley, general3 + smoke3 + dining3 + open3 + stair3, baths (Titanic layout), squash + mail, boilers and bunkers, service rooms (purser, barbers, hospitals, maids' saloon), poop and forecastle, dynamo and tunnels, holds.

### Next
- `blender/deckkit.py`, first test on C Deck.

## Show our work (Mike, 24 December, 16:40)
At the end he wants to see how all this was done and from which sources; it becomes a behind-the-scenes video. "The more pics the better": the person it is for will want to compare the pictures with the virtual ship.
- **Record of each room:** `research/making/<room>.md` (sources with links and licences, method, what went wrong, what stays a guess) and the pictures of the way there in `keep/making/<room>/` (not in the repository). `python3 keep/making/snap.py` keeps every trial picture before it is written over: 8,627 so far.
- **Compare with the photograph:** the first Grand Staircase has "Old photographs": the visitor stands where the photographer stood and fades between model and picture. Every room with a free photograph gets the same. Titanic's own photographs come first, then Olympic's, each labelled with the ship, the photographer and the date.
- **Then:** one page that tells the whole way, with the sources, as the script for the video.
