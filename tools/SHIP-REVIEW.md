# Titanic walkthrough, local review of 26 December 2026

See the [README](../README.md) for setup. The links below use the optional private preview port. The Vite development server uses port 5391.

## Nine places checked against plans

Open [the illustrated study](http://localhost:5404/directory/review.html). The 1911 **Shipbuilder** plans cover the sister ships and predate the final fitting out. Use [Plate IV](https://archive.org/details/the_shipbuilder_special_numbers_images_201909/page/n318/mode/1up) for E and [Plate V](https://archive.org/details/the_shipbuilder_special_numbers_images_201909/page/n320/mode/1up) for F. Numbers below are project trace IDs.

| Trace | Finding | Limits |
| --- | --- | --- |
| E376, E379 | Stair heads by the stewards and waiters. Both match the lower flights. | The waiters’ side access follows [Beveridge](https://www.encyclopedia-titanica.org/titanic-deckplans/e-deck.html). |
| E380 | Plate IV and Beveridge agree on an inboard door. The game now has an opening, sill and working door there. The earlier aft opening is closed. | The [1911 description](https://www.encyclopedia-titanica.org/working-arrangements-of-the-ships.html) confirms the connection. Measurements and hardware are fitted to the model. |
| E393 | A narrow strip by the double stair. Beveridge marks L, a [locker](https://www.encyclopedia-titanica.org/deck-plan-key.html). | The early plate leaves it blank. The closed louvred face on the cabin side is an interpretation. No surviving image examined confirms its finish or contents. |
| F321 | The tracing picked up the third class lettering between two hatched flights. Visit the adjoining landing. | The E and F drawings disagree on the precise position of the upper flight. |
| E1000, E1001, E1002, F1006 | Four passages map to 12 model groups joined by nine reciprocal openings. The separately built lobby accounts for about 136 square feet of the apparent E1001 gap. | The [British report](https://titanicinquiry.org/BOTInq/BOTReport/botRepAccomo.php) describes passage use. Section overlap measures geometric agreement only. |

The swimming-bath entrance has one sliding watertight door. The old fixed panel crossed its opening. The [1912 account](https://titanicinquiry.org/BOTInq/BOTReport/botRepTitanic.php) supports horizontal movement. The [bath photograph](https://commons.wikimedia.org/wiki/File:Scheepvaart,_scheepsrampen,_SFA022806878.jpg) leaves the corner obscured. The precise travel direction remains inferred. The pair of whistle switches in each bridge wing follows [Read, figs. 13 and 19](https://titanic-cad-plans.website/wp-content/uploads/2024/11/The-Instruments-and-Equipment-of-Titanics-Navigating-Bridge.pdf#page=14) and [The Shipbuilder, Whistles](https://www.encyclopedia-titanica.org/the-propelling-machinery.html). The port arrangement is mirrored. The engraved switches are static.

## What changed

- The earlier [Grand Staircase study](STAIRCASE-REVIEW.md) remains. The common renderer now locates glazed surfaces, sidelights and fire openings and adds view-dependent reflected light. It suppresses the window contribution at night and restricts it by room in deck sections. Existing light maps, reflection captures and material textures remain the basis for the picture. This is real-time shading, with approximations for highlights and occlusion.
- [Boat Deck](deckhouse-notes.md) has 18 fitted destinations including three stairs, plus extended ash-ejector hardware in the stokeholds. The visually similar 1911 Olympic is supporting evidence. The division of stores, cloakroom and games equipment at positions 21 and 43 is uncertain.
- [Ordinary rooms](outfit/README.md) have 192 added placements across 132 rooms including 114 originally lacking detectable contents, 11 missing key fixtures and seven service or bar spaces initially coded as circulation. Three safes and 22 insulated doors retain their original locations. Cases, drapery, loose supplies and storage arrangements are reconstructions.
- [Lower spaces and cargo](deep-inventory.md) include 12 additional scenes, including the hold divided by the firemen’s passage, the lift machinery, three B Deck lockers, equipment spaces and four bunker visits. Two plan levels describe one full-height bunker. The fire-affected bunker in boiler room 5 remains sparsely stocked. The original No. 6 hold is O2 group 0. The after stores now have gear, a door from each side of the well and a return path.
- The [first-class plan collection](https://shiphistory.org/first-class-deck-plan-steamship-titanic/) and [contemporary accommodation account](https://www.encyclopedia-titanica.org/passenger-accommodation.html) give context for the cabin study. The precise object codes come from the repository's traces in `blender/plans/edits`. The 36 E Deck layouts marked bed12 and sofa were kept. Twelve B Deck layouts with one bed and sofa and A-36 with two separate bed outlines were also retained. Extra beds or couch conversions are unconfirmed. Eighteen crowded crew and third-class layouts redistribute furniture within the room polygon. Bed dimensions and aisles in these are estimates. Their collision boxes move with the new geometry.
- The open well between flights of the after second class staircase follows the comparisons in [stair2a.md](../research/rooms/stair2a.md). The second class lift was forward. The map identifies the same open well on B, C, E and F. The original trace and audit remain available.
- The lighting pass reduces glare on the lower landing, limits shimmer on small reflective edges and distinguishes the sheen of steel, enamel and linoleum. Connected stairs and long passage views load ahead on direct arrival.
- The current check covers 1,577 ordinary groups with an object beyond lamps, doors, stairways and guards, plus 207 circulation groups with measured trim or fittings. Of those, 202 have lamps, three have escape ladders and two have fitted trim between open doorways. The 33 named areas formerly identified by material samples now describe their equipment or stock. Fifteen stocked bunker views start on the stoking floor. The visitor cannot enter the volume behind the coal. A separate visit covers the port bunker by boiler room 5.

## Checks and reproduction

Install the model files and dependencies as described in the README.

- `npm --prefix web test` checks the models, room assignments, recorded visits, navigation, lighting and controls plus decoded ash-pipe connections.
- `npm --prefix web run test:ship` starts a private dev server and runs the browser checks as well. Chrome's path can be set in CHROME. The script prints the location of the new survey. Gesture tests send browser events. They cannot check a physical trackpad's settings.
- `npm --prefix web run build:ship` creates `web/dist-ship` for the optional home preview.
- The original 2,435 records and 286 findings remain in `tools/inventory`. The new directory adds one record beneath the engine plates. It preserves plan features and whole-scene summaries, so the number of entries exceeds the number of rooms. A visit to a named scene begins at its principal entrance unless a finer destination is known. The [recorded walk](inventory/walk.json) covers 33 sections with 1,780 interior or threshold views and four approaches to open shafts or stairs. An approach tests the actual floor at the adjoining landing. Visibility checks establish that the room was rendered and an instance issued for drawing. They cannot verify every item against a historical photograph or prove all possible routes.
- `python3 tools/inventory/ship.py` rebuilds the searchable directory from the saved walk. Supply a new survey JSON as the first argument to replace the snapshot after review. `python3 tools/inventory/berths.py` reproduces the bunk fit with Shapely. The outfit, Boat Deck and lower spaces have separate build notes linked above.

Refresh the evidence with `node tools/inventory/circulation.mjs --write` after checking a new walk. Run `python3 tools/inventory/ship.py` to publish the register and the bunker viewpoints. Run `node tools/t/plan-review.mjs 5402 tools/inventory/plates` against Vite on the given port to recapture the nine views. Rebuild the illustrated page with `python3 tools/inventory/review.py` and Shapely. Run the production build last. 

## Check for covered stairwells, 2026-12-28

From the repository run node tools/t/openings.mjs with loopback port 5567 available. This uses the live loader and checks the D Deck camera first. It reports unresolved portals separately from covers that stay up after loading. 407 checked, zero stuck covers and two unmatched entries. The strict audit exits nonzero for unresolved entries. B Deck deckB3/0 fl_well_ap has a dedicated boatdeck landing in visits.js, tested by the full survey. 

## Stewards’ stair, 2026-12-28

Use /?visit#deckA2/26 to start at the foot facing starboard. Hold W to climb, turn around and walk down. The top flight is supported by research/rooms/flights.md. Its exact landing and painted guards are inferred. The loaded Boat Deck shell in boatdeck2.py ends at y -193.9 here. The opening follows the exported A Deck stair at y -195.07. The change also removes the deck-level walking cells over the opening and remaps links. This supersedes the earlier unmatched A Deck finding.

Run node tools/t/steward.mjs PORT against localhost Vite or use npm --prefix web run test:ship. The cold-load test uses W in both directions without jumping between decks. Before the fix the player stopped at 4.43 feet. The first pass left 16 stale floor cells. The final run reached the exterior deck and walked back down with zero stale cells.
