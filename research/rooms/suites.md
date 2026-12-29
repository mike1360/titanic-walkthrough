# Decorated staterooms: where the work stands (24 December, 23:15, finished but for the final light)

Thirty-three rooms, sixteen designs. The twelve rooms of H. P. Mutters & Zoon: `blender/furn_period1.py`, `styles_period1.py`, `tex_period1.py`, notes in `period1.md`, cards in `cards_period1.json`. The twenty-one of Harland & Wolff: `furn_period2.py`, `styles_period2.py`, `tex_period2.py`, `period2.md`, `cards_period2.json`. How it was made: `research/making/suites.md`, a short version for the page in `research/making/staterooms.md`, pictures in `keep/making/staterooms/`.

| Section | Rooms | Looked at in a still | Quick picture only | Not looked at one by one (same design as another room) |
|---|---|---|---|---|
| B2 | B-51 to 54, 57 to 60, 63, 64, 69, 70 | 51, 52, 53, 54, 58, 59, 60, 64, 69, 70 | 57, 63 (couch, windows and bed lights changed after their stills) | |
| B3 | B-81, B-82 | both | | |
| C3 | C-55, 57, 62, 63, 64, 65, 67, 70, 72, 74 | all | | |
| C4 | C-75, 77, 79, 81, 83, 84, 86, 88, 90 | 77, 79 | | 75, 81, 83, 84, 86, 88, 90 |

## For whoever builds and lights the decks

- The entrance doors of B-57, B-58 and B-59 have upright slats in the lowest panel. The pieces are in the library (`door_do_e`, `door_l6_e`, `door_od_e`, passage side `_e_b`); the deck builder needs one line to choose them. In `deckkit.py`, `door()`, `face(e)`, just before `return n if n in LIB else q['leaf']`:
  `k=n[:-2]+'_e_b' if n[-2:]=='_b' else n+'_e'; n=k if k in LIB and J['deck']=='B' and {'57','58','59'}&{str(J['rooms'][q[i]]['n']) for i in 'ab' if q[i]>=0} and 'F-CORR' in [J['rooms'][q[i]]['k'] for i in 'ab' if q[i]>=0] else n`
  Tried on the plans of B1 to B3 and C2 to C4 (24 December, 23:14): it changes three doors of B2 (18, 23, 51) and no other.
- H1724 and H1725 show the door of the wardrobe room of B-57 and B-59 in the wall of the great bed, right beside the lobby. The plan has it round the corner, in the lobby.
- In B-51, B-57, B-59 and B-63 table and armchair stand where the photographs show them. Elsewhere they stand where the plan has them, and the chair next to the table becomes the armchair that the Dutch makers list for every room.
- The satin eiderdowns of the Dutch rooms got their proper quilting at 22:13 on 24 December. A section lit before that needs its shapes packed again.
- These rooms are heavier than the guideline: about 33,000 to 45,000 triangles each, furniture included.

## A find for the two modern Dutch designs

The Commons picture "Olympic C-64" (H1586) shows the modern Dutch room that the same firm made for Olympic: the same braid on the velvet, the same chairs, table and bed lights as Titanic's B-57. For Titanic's own C-64 the lists say Adam, and that stays. The picture shows what no photograph of Titanic shows: the windows (leaded light in an oak frame between fluted pilasters), the couch with a high back across one end, the washstand of veined marble. Couch and windows of B-57, B-63, C-70 and C-74 follow it. The colours of the leaded glass are a guess.

## Rooms whose design has no picture

B-81 and C-88 (Louis XVI in oak): no picture from either ship, everything is a guess. All other designs follow a photograph or a printed view: of Titanic's own room in B-51, B-57, B-58, B-59, B-60, B-63, B-64; of the Titanic twin in C-63, C-65, C-67, C-70, C-72, C-74; of Olympic's room in the same style in the rest. In B-70 and C-75 the picture shows a sitting room, so the bedroom furniture is ours. In B-54 and C-83 the cloth of the seats is ours.

Checked at 23:13: the six new doors and every piece of C-57 and C-84 show no face turned away (the test of `facecheck.py`, on these pieces only). C-75, C-81, C-83, C-84, C-86, C-88 and C-90 share their designs with rooms we looked at, but nobody has looked at each of them.

## Open

- B-55, B-56 and C-66 were special rooms, too. Their style is not documented; they have ordinary furniture.
- Any photograph of B-52 to B-54, B-69, B-70, B-81, B-82 or of a decorated room on C Deck would be worth more than all our guesses.
