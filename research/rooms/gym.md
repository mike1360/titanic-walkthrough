# Gymnasium: notes and open points (24 December, 17:40)
Files: blender/rooms/gym.py (new, after Titanic's own photograph), blender/tex_fix_gym.py, tex_fix_chairs.py, textures tf_g*.
**New frame.** X 0 = inner wall behind the oak case line, 16.1 = windows; Y 0 = forward wall, -45.6 = aft wall; ceiling 9.5. In ship feet add 11.7 to X; add -29.5 to Y with the new Boat Deck (boatdeck2), -33.2 with the one on the page now. `mfix/gymspace.py old|new write` enters org, spawn, door and cards into spaces.js.
**Cameras.** Welch, March 1912, TITANIC (Wikimedia Commons, "Titanic's first class gymnasium.jpg", public domain, 1900 x 1453): eye 13.01, -4.92, 5.07; yaw 2.600, pitch -.0164, roll 1.13 degrees; lens 1329.9 px, vertical field 57.29 degrees; centre shift 51.6, 39.5 px; middle miss 5.9 px. Rau, June 1911, Olympic (research/refs2/g_gym_full.jpg at 1960 x 1500): eye 12.42, -3.66, 4.95; yaw 2.8165, pitch .0165, roll -.97 degrees; lens 1469.2 px, vertical field 54.09 degrees; shift -17.2, -27.3; middle miss 3.6 px, more than 150 floor stones within about 1 px (the count depends on how strictly a spot is taken for a stone: 159, 170 and 193 at three settings).
**Measured.** Tiles 12 in, columns 12 ft apart, beams 3 ft apart, windows 6 ft apart (six along the deck, one aft), 16.1 ft between the walls.
## For the neighbours
- `boatdeck2`: gymnasium windows belong at ship y -38.25, -44.25, -50.25, -56.25, -62.25, -68.25 (six, 6 ft apart), and an arched window in the aft wall at ship x 22.55, 2.3 ft wide, z 2.7 to 7.65 over the gymnasium floor. It now draws eight at 5.35 ft, and portholes and a shut door aft.
- `stairs2`: its door to the gymnasium can open: ship x 23.35 to 25.85, 6.75 ft high.
## Open
- The forward wall is in no photograph: plain panels, a guess. The two cane chairs come from Olympic.
- The gauge between the machines, small parts and all colours but wood and white are guesses.

**Open, added 24 December 17:47**
- Changed after the only trial light and since then checked by a dry run only: the padded stand as a piece of its own, the wall above the oak case, lighter oak, darker leather, white window bars, the second chair at [14.70, -8.35]. The second trial never left the queue and was stopped before the pause.
- The map card now stands at [4.6, -28.6]: from the old place a column hid part of the map.

## Doors (24 December, evening)
Both are moving leaves now (`gleafv` to the staircase hall, `gleafd` to the deck). The swings follow the Boat Deck plate of The Shipbuilder, June 1911: inner door into the room, hinged inboard; deck door outward, hinged at its forward side. The deck door stands where the plate has it, next to the first window. Father Browne's photograph beside Titanic's gymnasium shows the same place: the door's middle 4.2 ft forward of that window's middle. Until 25 December ours stood 2.6 ft too far forward. The inner door's panels, glass bars and brass plate are guesses: neither Rau's nor Welch's picture shows a door.

**The deck door itself (25 December).** In Browne's photograph it stands open at a right angle, hinged forward (P). Measured with the solved camera, ship feet: doorway from y -34.7 to -32.3, sill .66 high, leaf from z .70 to 6.87, hinges at 1.55 and 6.47, knob 3.37 over the deck, lock rail 2.99 to 3.71, a low panel under it and a tall one over it. The face one sees is the inner one. It is nearly black in the print, as dark as the window frames, and the white wind screen right behind it does not shine through: so no clear glass. The kind of wood (dark varnished teak, `tf_gdoor.jpg`) is a guess. The leaf stays open on the page (`stay`), as on 11 April 1912.
