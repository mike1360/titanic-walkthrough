# Boat Deck service rooms

The working build cuts openings in the existing static meshes before the collision trees are built. It adds floor cells to the original navigation map in memory, without changing the release files. These doorways stay open. The cases above the galley spiral and both companions lead to three existing A Deck flights.

Use `node tools/deckhouse-inventory.mjs` to list all 18 Boat Deck plan features and three F Deck machinery labels. The JSON copy is a snapshot. A single ship space can hold several features.

## Evidence and limits

- The ship drawing and the shell in `blender/rooms/boatdeck2.py` locate the officers’ mess, pantry and port deck chair store. The number of seats, table service, internal door from the mess to the pantry and materials are interpretations. The side stairs descend beside the mess and the port store. The plan puts an engineers’ space near the starboard tank room, with unclear boundaries.
- The 1911 Olympic labels above the smoking room differ from the later Titanic comparison. See `research/TITANIC-DIFFERENCES.md` items 12 through 16. Number 21 contains chairs and deck games. Number 43 combines coat storage, a bench and stores. Their precise division is uncertain.
- The service passages and machinery in the fan rooms, and the number and shape of the tanks, are estimates fitted to the available space. The port tank room preserves the existing route into the engine room.
- The galley spiral came with some end points outside its walls. New short steel landings keep the A and C Deck ends in the casing. The catalogue treats the three Boat Deck stair heads as route connections.
- The See ash ejectors use the existing model’s hoppers, pumps and iron risers. The upper bends, collars and sleeve positions are estimated. The F Deck labels describe equipment. The adjacent ash places have separate stair access. See `research/MATERIALS-OTHER.md` section 6.8, `research/rooms/boilers.md`, `research/plans/titanic_edits.py` and `blender/rooms/_boilers.py` lines 367–374.

## Checks

Run `node --test web/src/deckhouse.test.mjs` and `node tools/ash-check.mjs` from the project root. With a Vite server on 5402 and the browser test dependencies installed under tools/t, run `node tools/deckhouse-review.mjs 5402`. The browser check visits all stops, exercises the game’s collision and route logic, walks the three Boat Deck flights both ways, checks the A and C landings and loads all five boiler rooms with ejectors. It leaves the game and release files unchanged.
