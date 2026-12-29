# Lower holds and working spaces

The plan identifies each compartment. Fits, stowage, tools, paint colours, lighting and routes are reconstructions unless specified below. Counts describe the model. They do not establish what was aboard in April 1912. The generated room files record equipment counts in `room.json` under `inventory`. The two existing deck stores get an additional mesh at runtime.

| Plan reference | Visit | Fittings and evidence |
| --- | --- | --- |
| T 1027 | deep1 | 18 cases, 15 bales, 12 casks, line, ladder and closed overhead hatch. The narrowing footprint comes from the corrected tank top plan. |
| T 1016 | deep2p | 15 cases, 13 bales, 15 casks, line and a ladder on the port side of the firemen’s passage. |
| T 1014 | deep2s | 16 cases, 11 bales, 14 casks, line and a ladder on the starboard side. The corner steps round the spiral stair. The two sides are separate visits. |
| BOAT 8103 | deepLift | Three winding sets and switch panels. The three rope runs meet the cage model at x −6.7, 0 and 6.7 ft. Four ropes per cage follow `stairs2.py`. The mechanism is a static interpretation. |
| T 2, 13, 18, below the plates | deepEngine | Two engine beds, nine pillar feet, six drain tanks, six side tanks, ten mains and fittings. Enter from the reciprocating engine room. The floor is 4.9 ft below its datum. The pillars and bed profiles follow the engine drawings. |
| E 1257 | deepFan | A centrifugal fan with intake grille and a separate tank with inspection plate. Door position from the E Deck plan. Fan type and connections inferred. |
| A 1012 | deepTank | Riveted tank with level glass and stop valve, plus five piped valves. The purpose of the tank is unspecified. |
| B 1855 | deepLockers, port | Three coils of line, four cases, eight rolls and five shelves. |
| B 1856 | deepLockers, middle | Seven tins, four cases, eight rolls and five shelves. |
| B 1857 | deepLockers, starboard | Four cases, fourteen rolls and five shelves. Each of the three lockers is entered separately at the position of its own door. |
| T 63 | deepCoal1 | Forward cell at boiler room 1. Stiffened steel sides, coal, trimming shovel and caged light. |
| T 68 | deepCoal4 | Forward cell at boiler room 4. Stiffened steel sides, coal, trimming shovel and caged light. |
| T 69 | deepCoal5 | Forward cell beside the passage at boiler room 5. Footprint from the plan. Separate from the existing fire-damaged bunker T 54, which remains untouched. |
| T 30 and O 27 | deepCoalPort | One full-height port bunker at boiler room 5. Both plan entries visit the same tank top. Two closed sliding doors, five lights, coal and shovel. The change of section between plans is approximated by a stringer. |
| C 249 | deckC5 room 4 | Two hanks of line, a block with hook, and a lashed canvas roll above the existing double bin. |
| C 263 | deckC5 room 5 | A hank of line and three lashed canvas rolls above the existing double bin. |

The No. 6 hold and the space under No. 4 hatch already have fitted models in `deckO2`, rooms 0 and 11. The lower holds are plan visits with continuous hatch boards. Nothing here opens a cargo hatch or a watertight door.

## References

- [Holds](../research/rooms/holds.md) and [firemen’s passage](../research/rooms/tunnels.md). Corrected T Deck footprints are in [the edited plan](../blender/plans/edits/T.json).
- [Forward staircase and lifts](../research/rooms/stairs2.md), [officers’ house](../research/rooms/officers.md) and [Waygood electric lift gear advertisement](https://www.usmodernist.org/AAUK/AAUK-21.pdf#page=128). The advertisement illustrates the manufacturer’s general machinery.
- [Reciprocating engines](../research/rooms/engine.md), especially Fig. 53 and Plates VII and VIII of *The Shipbuilder*, June 1911. The existing [engine model](../blender/rooms/engine.py) sets the clearances.
- [Boiler rooms](../research/rooms/boilers.md), [materials §6.9](../research/MATERIALS-OTHER.md#69-coal-bunkers) and [boiler room geometry](../blender/rooms/_boilers.py). The coal level leaves space to inspect each compartment.
- [Dining room doors](../research/rooms/dining3.md), [working stores](../research/rooms/stores.md) and the [bin profile](../blender/furn_stores.py). The original support battens and sloping lids remain in place.

## Rebuild and check

Run from the repository root with the web dependencies installed and Vite serving the target tree. The tools select `web` when present, otherwise `web`. Set `WEB=web` to select the published tree explicitly. The Chrome tools also require the existing Puppeteer installation under `tools/t`. Set `CHROME` to use a different browser executable and `PORT` to choose a different Vite port.

```sh
node tools/deep-build.mjs
PORT=5402 node tools/deep-browser.mjs --nav
node --test tools/deep.test.mjs
PORT=5402 node tools/deep-browser.mjs
PORT=5402 node tools/deep-stores.mjs
```

The builder batches geometry by material, traces lamp shadows and local occlusion, captures each room’s reflection panorama and writes meshopt-compressed GLBs. The browser builds `nav.bin` by walking the actual collision meshes. The second browser pass checks standing positions, routes, marker sightlines and both engine-room transitions. Set `SHOTS` to a scratch folder to inspect the resulting views.
