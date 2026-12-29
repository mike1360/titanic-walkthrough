# Extra fittings on ordinary decks

The original audit identified 114 rooms with no visible furnishings and 11 missing a primary fixture. Their stable section and room numbers are in `src/outfit.test.mjs`. Another 24 rooms share changes to the old safe and insulated door placeholders. For each group, `src/outfit-plan.json` records the supporting source, what was added, degrees of confidence and exact transforms. The 178 placements include grouped objects such as a loaded linen rack. The two B Deck framing assemblies are recorded as trim. The 25 replacements retain their original placement indices, including every door's pivot, sides and swing data.

## Research and limits

* The base plans and room names govern the equipment selection. The machinery in the Turkish baths hot air plant and the engine oil tank room follows the labelled purpose even where a generic recipe suggested brine plant.
* The parlour suite promenades use the dark framing and roughcast finish in `research/MATERIALS-FIRST.md` §3.3, citing BULL, MARS3 and The Shipbuilder p.90. Cane chairs, tables and loungers are documented. The planned green stain is omitted. Timber spacing follows the existing openings. The plants, individual seats and grey-buff finish are interpretations.
* In `research/MATERIALS-OTHER.md` §§5.6 and 6.4–6.9, the Board of Trade and The Shipbuilder support two 30 kW sets on D Deck, insulated pine doors, evaporators on the orlop and the other principal plant types. The detailing, colours, pipework, positions and auxiliary machines are inferred. Main refrigerating engines remain outside the ordinary deck groups.
* Local locker contents and most stowage are illustrative. The cold-store provision labels use the project's own stencils from `blender/tex_fc.py`. Ash skips and shovels at the working places are distinct from the three ash ejector footprints within the boiler room models.
* The two-tier storekeeper berth and sanitary equipment reuse the existing room catalogue. Some models are shortened for small alcoves. Fitting checks cover room polygons, heights, new furniture footprints and clearance at the centre of an opening. They do not prove every original moving door clears every object throughout its swing. The browser harness also checks for a standing position or threshold view.

## Rebuilding and checking

Use the project dependencies installed in the web client and Python with Shapely. The source room GLBs and material descriptions in `public` must be present. Run from the repository root. The default client is `web` when available, otherwise `web`. Pass `web` as the Python argument and `WEB=web` for the JavaScript tools to explicitly use the published tree.

```sh
python3 tools/outfit/plan.py
node tools/outfit/build.mjs
cd web
node --test src/outfit.test.mjs
```

The builder reads only the original GLBs. It bakes short-range ambient occlusion for purpose-built fittings, retains the light and material attributes on reused models, and writes 27 Meshopt-compressed sections under `public/outfit`. The runtime loads just the current section. It adds native instance templates before room visibility, lighting and collision trees are constructed. Shadow meshes belong to the same visibility group and have no collision.

With the Vite development server running, execute `node tools/outfit/check.mjs 5402` from the repository root, replacing the port as appropriate. Set `OUTFIT_SHOTS` to a scratch directory to capture selected sightlines, or append a list of section names to limit the run. The harness uses the existing `tools/t` Puppeteer installation and the Chrome executable at `CHROME` or the default macOS path.

A second pass examined single-door spaces assigned to circulation. The three service rooms on A and B, two service bays on C and two A Deck bar lobbies now have housekeeping gear, folded linen and serving china. Their layouts are interpreted. This brings the total to 192 placements in 132 rooms, plus replacements in 24 other groups.
