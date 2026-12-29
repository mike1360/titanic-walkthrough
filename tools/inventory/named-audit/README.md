# Named scene and plan audit

Run `python3 audit.py /path/to/titanic-walkthrough` from this folder with Python 3.9+, Node.js and the project's installed web dependencies. The checkout needs the release files under `web/public`. No Python packages or Blender required. The script writes sibling CSV files and a JSON summary. It reads the game files without modifying them.

- `named-audit.csv` lists each active scene outside the generated deck sections. A scene can contain many rooms. Its deck is the registry's default.
- `named-areas.csv` lists map features assigned to those scenes. Four locker polygons on F also belong to deckF3. Count each just once.
- `unassigned.csv` lists every plan feature with neither a live named scene assignment nor a deck section. A promenade can exist in 3D even if the plan lacks a link.
- `summary.json` gives row and status counts. The 2,313 polygons include shafts, landings, equipment and overlapping levels. They cannot serve as a count of rooms.

## How the check works

The scanner intersects the scene registry with the live portal table. It opens each named GLB with the project's Three.js and Meshopt decoder, skips collision meshes, matches instanced models to their placement lists, and checks required material records and nonempty files for navigation, referenced color and normal maps, lightmaps and reflection probes. Mesh counts include prototypes and distance variants. File checks can repeat shared textures across scenes.

For each assigned feature, it tests the transformed centers of placed model bounds and the vertices of fixed geometry against the plan outline, holes and deck interval. The interval starts 0.2 feet below each deck and ends 0.2 feet below the next. Unassigned candidate interiors, routes and selected equipment labels are checked against all named scenes. Blank sample counts mean the scanner only classified the map feature. Bounding boxes are in feet, ordered from minimum transverse and longitudinal coordinates to their maxima.

The evidence column shows selected model IDs and placement counts or fixed material names. The model list in audit.py comes from the Blender scene builders. Material matches are weaker clues. Generic lamps, door panels and wall finishes alone do not establish equipment in a cabin. The source-based judgments about closed deckhouses, purposeful omissions and sparse spaces apply to this version. Revisit them after any rebuild.

## Limits

A long beam can cross a room with no vertex inside it. Deck intervals can catch equipment above or below, and polygons can overlap. A placement is evidence of content, without proving visibility or accessibility. This audit cannot certify historical accuracy, clear walking paths, lighting quality, or the state of every corner. Inspect review rows and map conflicts in the game. The excluded spaces described in NEXT.md also include Hold 6 and the area beneath the engine-room floor, which have no independent named-room result here.
