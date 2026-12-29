# Grand Staircase walk • 26 December 2026

Follow the [setup instructions](../README.md), then open [the staircase](http://localhost:5391/#stairs2) on the local Vite server.

## Try it

Start beside the central newel on A Deck. Look around by dragging. Click a tread or roll the mouse wheel to walk. Trackpad users can select **Controls → Trackpad** and swipe with two fingers to walk or turn. Under Controls, try Ultra for close inspection. H reveals the history markers, L lights the beaded bowls and P opens the camera. The ordinary keyboard controls still work. Choose **Old photographs** to compare the hall from the same place as the photographer.

## What is documented

The 1911 [first-class plan](https://shiphistory.org/first-class-deck-plan-steamship-titanic/) and the photographs of Olympic support twelve steps to the landing and seven above. The current model places that landing at 76 inches. Equal six-inch rises would put it at 72 inches. We retained the fitted height because it preserves the sightlines to the clock and handrails. The flights from B and C have similar six-inch discrepancies. See [measurements](../research/rooms/stairs2.md) and [photographs and camera positions](../research/making/stairs2.md).

The daylight setting follows the contrast in Rau’s photographs of Olympic. The original light bake remains in use. Window reflections, the distribution of daylight, colours, the clock rim and the fastener spacing are interpretations. The lamp control changes the upper hall's fill light and the beaded fixtures. It does not change the time of day. Physical lighting and collision checks for other rooms are outside this review.

## Reproduce


Run `cd web && npm test && npm run build` for the Node tests and production build. From web, use `npm run preview -- --host localhost --port 5403` to serve the build. For the interactive tests, start `npm run dev -- --port 5402` in web, then run `node tools/t/staircase-review.mjs` from the repository root. These tests use Chrome on macOS and the local development server. Trackpad gestures are synthetic browser events.

## Ship inventory

Run `python3 -B tools/inventory/run.py` from the root with Shapely, Node, web dependencies and the complete release assets. The scan creates CSV evidence and an offline HTML index under tools/inventory. The index asserts baseline counts so a new bake with changed totals requires reviewing the summary text. See [ordinary groups](inventory/deck-audit/METHOD.md) and [named spaces](inventory/named-audit/README.md). Scene summaries overlap plan areas. Neither is a count of complete rooms. Walk and inspect flagged spaces before claiming completion.
