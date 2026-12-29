# Walking tests without a browser

They use the page's own code for the body and the way-finding (`body.js`, `navmake.js`, `nav.js`), on the baked room in `web_next/public_try/<room>`. `PUB=/abs/folder` takes the rooms from another place. Only rooms with a file in `web_next/src/rooms`.

1. `./mk.sh` first, and after every change in `web_next/src`.
2. `node nav_make.mjs <room> [out.bin]` walks through the room and writes the way map (here `nav_<room>.bin`; for the page give `web_next/public_try/<room>/nav.bin` as out).
3. `node cards.mjs <room> [x,y,z ...]` goes on foot from the start to every card and to further points. It names scrambles, strays and markers out of sight, and says where a hidden marker could go.
4. `node why.mjs <room> name=x,y,z/x,y,z/...` walks along a line and names the shape that stops you.
5. A map of all places, one colour for each part that hangs together on foot: `node parts.mjs nav_<room>.bin p.json; node solids.mjs <room> s.json; python map.py p.json map.jpg X0,X1,Y0,Y1 -1:4.6,4.6:20 10 x,y,z s.json` (python with cv2).

Checked against the browser on the engine room: 38,122 places here, 38,099 there, the same levels.

Not covered: walking through a doorway into the next room, doors that open, clicks, pictures, speed.

Ladders: the click map has a grid of .5 ft. A ladder 1.9 ft wide is joined on it only if its middle lies within .2 ft of a multiple of .5 ft. With the keys one can climb it anyway.
