# Doors and furniture of the first class cabins, checked against White Star's plan of December 1911

Helper "cabins11", 24 December. Covers every first class cabin on C, D and E Decks (with the second class cabins of E that were also sold as first) and the forward cabins of A Deck, A 1 to A 35. B Deck is not part of it, apart from one cleaners' locker.

## Sources
| Short name | What | Good to |
|---|---|---|
| DEC11 | White Star's own printed *Titanic* first class plan, December 1911, https://shiphistory.org/first-class-deck-plan-steamship-titanic (photograph of the sheet, 5085 x 3934, about 6 px to the foot; site licence CC BY-NC) | 1 to 1.5 ft along the ship, 0.2 to 0.3 ft inside a cabin once its own walls are matched |
| SB | *The Shipbuilder*, Olympic and Titanic number, June 1911, folded plates (public domain). Our walls follow them | 0.3 to 0.5 ft |

The two do not agree everywhere: walls between the same two cabins lie up to 2.6 ft apart. The walls were kept (they are the builder's), and doors and furniture were carried over from wall to wall, cabin by cabin.

## What was wrong
1. **Doors.** They came from the builder's plate, one drawing for both sisters. White Star's plan of Titanic leaves the gap for the door elsewhere in many cabins; ours was up to 4 ft off, and a berth, a wardrobe or a washstand stood in the way.
2. **Sizes.** Wardrobes, dressing tables and washstands came in one or two sizes. The print has wardrobes from 1.2 to 3.0 ft wide, half of them 1.8 ft or less; ours were 2.2 ft.
3. **Missing or wrong pieces.** Some letters had been misread (a D for a W and the other way round); wardrobes at the foot of a berth, chairs, tables and second washstands were missing.
4. **Doors between light passages.** On E Deck twelve pairs of cabins share a passage to the ship's side, with a door between the two halves on the print. We had walls there.

## How it was done
For every door the program looks along its wall on the photograph for the gap in the black line; for every piece of furniture it fits the printed box. Both were then looked at crop by crop; the doors of 80 cabins and the furniture of 58 were read by eye. All pieces of a cabin are then set out together: each on its printed wall, in the printed order, at its printed size, and moved or made smaller only as far as our walls and the doorways force it. A visitor (a column of 0.74 ft to each side) must get from every door to every other.

| Deck | Cabins | exactly as printed | Pieces | left out | Doors with a gap found | half of them moved more than | moved more than 1 ft |
|---|---|---|---|---|---|---|---|
| A | 34 | 26 | 180 | 0 | 57 | 0.2 ft | 3 |
| C | 147 | 86 | 1002 | 0 | 343 | 0.4 ft | 52 |
| D | 49 | 20 | 323 | 0 | 138 | 0.5 ft | 31 |
| E | 91 | 42 | 564 | 0 | 191 | 0.9 ft | 85 |

"As printed" means: every piece at least 98.5 % of its printed size and within 0.95 ft of its printed place (chairs 1.9 ft), no door moved away from its printed gap.

## New words in `blender/plans/edits/<deck>.json`
- `door_at`: `{cabin number or "#room id": [[x, y, width], ...]}`. The door nearest to this point, on that room, goes there and stays (`decks.py door_at()`, before `gaps()`).
- `furn`: a seventh value 1 behind the box means "measured on the print". Such cabins go through `Fit.layout()` in `deckrooms.py`, all others through the old way.
- `no_guess`: list of rooms that get no invented door. C 198 (service room beside C 142) had one into the cabin.
- `moves`: `{room, piece, at, to:[x, y, degrees], as}` moves one piece by hand after everything else.
- `piece@93x81` is the same piece, 93 % long and 81 % deep.
To change a cabin later: edit its `door_at` and `furn`, run `decks.py <deck>`, then `doorcheck.py`. The measuring programs are not needed for that; they are kept with the readings in `keep/making/decks/tools/`.

## Departures from the print, cabin by cabin
Every bed, berth, sofa and washstand of the print is there. "Shorter" is along the ship, "narrower" across it, compared with the print. "Doorway" means that the printed place would leave less than 1.7 ft to walk. The program fills in the reason: the difference in size where there is one, otherwise the doorway.

### A Deck
| Cabin | Departure | Reason |
|---|---|---|
| A 2 | wardrobe depth 80 % | doorway |
| A 4 | bed 1 length 93 % | doorway |
| A 7 | dressing table length 92 % | our cabin is 0.3 ft shorter |
| A 17 | dressing table length 92 % | doorway |
| A 30 | dressing table length 85 %; washstand length 92 % | doorway |
| A 31 | dressing table length 92 % | doorway |
| A 34 | bed 3 length 96 %; wardrobe length 92 % | doorway |
| A 35 | bed 3 length 96 %; wardrobe length 85 % | doorway |

### C Deck
| Cabin | Departure | Reason |
|---|---|---|
| C 8 | dressing table length 84 % | doorway |
| C 9 | dressing table length 92 %, 1.1 ft off (+0.0,+1.1) | doorway |
| C 10 | dressing table length 85 %; chair 3.6 ft off (+3.6,-0.5) | doorway |
| C 11 | wardrobe depth 90 %, turned in its corner | doorway |
| C 12 | berth 1/2 length 96 %; wardrobe length 85 %; wardrobe turned in its corner; dressing table length 78 %, depth 90 %; door 0.2 ft from the printed gap | doorway |
| C 14 | berth 1/2 length 90 %; bed 3 length 93 %, depth 81 % | doorway |
| C 15 | berth 1/2 length 93 %; dressing table length 85 %; bed 3 length 93 % | doorway |
| C 17 | drawers turned in its corner | doorway |
| C 20 | berth 1/2 length 90 % | doorway |
| C 21 | berth 1/2 length 96 % | doorway |
| C 22 | wardrobe turned in its corner; drawers length 92 % | doorway |
| C 23 | berth 1/2 length 96 %; dressing table length 92 %; drawers length 85 % | doorway |
| C 26 | berth 1/2 length 93 % | doorway |
| C 27 | berth 1/2 length 96 % | doorway |
| C 28 | bed 3 length 93 % | doorway |
| C 29 | dressing table length 85 %; bed 3 length 93 % | doorway |
| C 30 | bed 3 length 93 % | doorway |
| C 32 | berth 1/2 length 93 %; wardrobe length 92 % | doorway |
| C 33 | berth 1/2 length 90 %; wardrobe length 92 % | doorway |
| C 36 | bed 3 length 93 % | our cabin is 0.6 ft narrower |
| C 37 | berth 1/2 length 96 %; bed 3 length 93 % | doorway |
| C 38 | berth 1/2 length 93 % | doorway |
| C 41 | berth 1/2 length 84 %, depth 78 %; wardrobe depth 90 %; bed 3 length 84 %, depth 87 %; wardrobe length 84 % | doorway |
| C 43 | berth 1/2 length 84 %, depth 78 %; wardrobe depth 80 %; bed 3 length 90 % | doorway |
| C 48 | berth 1/2 length 84 %, depth 78 %; wardrobe length 85 % | our cabin is 0.5 ft narrower |
| C 51 | wardrobe length 92 %, turned in its corner; door 0.2 ft from the printed gap | our cabin is 0.6 ft narrower |
| C 52 | bed 1 length 96 % | our cabin is 0.6 ft narrower |
| C 54 | bed 1 length 96 %; wardrobe turned in its corner | our cabin is 0.5 ft narrower |
| C 58 | wardrobe turned in its corner; dressing table length 78 %, depth 90 % | our cabin is 0.7 ft narrower |
| C 61 | dressing table length 92 % | our cabin is 0.3 ft shorter |
| C 67 | washstand length 92 % | doorway |
| C 73 | dressing table length 92 % | doorway |
| C 89 | wardrobe turned in its corner; drawers 1.3 ft off (-1.3,+0.0) | our cabin is 0.6 ft shorter |
| C 91 | drawers length 92 % | our cabin is 0.3 ft shorter |
| C 93 | bed 1 length 93 %; drawers length 92 % | our cabin is 0.4 ft shorter |
| C 101 | wardrobe depth 90 % | our cabin is 0.6 ft narrower |
| C 103 | bed 1 length 90 %; bed 3 length 93 % | our cabin is 0.3 ft narrower |
| C 104 | wardrobe depth 90 % | our cabin is 0.6 ft narrower |
| C 105 | bed 1 length 84 %, depth 78 %; bed 3 length 90 % | our cabin is 0.3 ft narrower |
| C 106 | dressing table length 92 % | our cabin is 0.7 ft narrower |
| C 107 | bed 1 length 93 % | our cabin is 0.3 ft narrower |
| C 108 | wardrobe length 92 %, turned in its corner | our cabin is 0.4 ft shorter and 0.7 ft narrower |
| C 109 | bed 3 length 96 % | our cabin is 0.4 ft narrower |
| C 110 | berth 1/2 length 93 % | our cabin is 0.7 ft narrower |
| C 111 | bed 1 length 96 % | doorway |
| C 112 | wardrobe depth 80 %; berth 1/2 length 96 % | our cabin is 0.8 ft narrower |
| C 115 | wardrobe depth 90 % | our cabin is 1.1 ft shorter and 0.5 ft narrower |
| C 116 | bed 3 length 93 % | our cabin is 0.7 ft narrower |
| C 117 | berth 1/2 length 93 % | our cabin is 0.8 ft narrower |
| C 118 | bed 1 length 93 % | doorway |
| C 119 | berth 1/2 length 96 % | our cabin is 0.8 ft narrower |
| C 121 | wardrobe depth 90 % | our cabin is 0.7 ft narrower |
| C 123 | wardrobe depth 80 % | our cabin is 0.3 ft shorter and 0.9 ft narrower |
| C 125 | wardrobe depth 90 % | our cabin is 0.8 ft narrower |
| C 126 | wardrobe length 92 %, turned in its corner | our cabin is 0.6 ft narrower |
| C 130 | wardrobe turned in its corner | our cabin is 0.8 ft narrower |
| C 132 | wardrobe turned in its corner | our cabin is 0.8 ft narrower |
| C 134 | wardrobe length 92 %, turned in its corner | our cabin is 0.8 ft narrower |
| C 138 | berth 1/2 length 96 % | our cabin is 0.3 ft shorter and 0.7 ft narrower |
| C 144 | wardrobe length 92 %; double washstand 1.2 ft off (+0.0,-1.2) | our cabin is 0.5 ft shorter and 0.4 ft narrower |
| C 146 | wardrobe depth 80 % | our cabin is 0.6 ft narrower |

### D Deck
| Cabin | Departure | Reason |
|---|---|---|
| D 9 | wardrobe depth 80 % | doorway |
| D 11 | wardrobe length 85 % | our cabin is 1.1 ft narrower |
| D 12 | wardrobe length 70 %, depth 90 % | our cabin is 0.6 ft narrower |
| D 15 | dressing table length 92 % | doorway |
| D 16 | wardrobe length 78 %, depth 90 %; wardrobe length 92 % | our cabin is 0.5 ft narrower |
| D 17 | wardrobe turned in its corner; wardrobe length 85 % | our cabin is 0.5 ft narrower |
| D 19 | drawers length 92 % | doorway |
| D 20 | wardrobe length 85 %; door 0.6 ft from the printed gap | our cabin is 0.5 ft shorter and 0.7 ft narrower |
| D 22 | dressing table length 92 %; bed 3 length 96 %; drawers length 92 % | doorway |
| D 23 | dressing table length 92 %; wardrobe turned in its corner; chair 2.9 ft off (-2.2,+1.8) | doorway |
| D 24 | wardrobe length 92 %; wardrobe length 92 %; berth 1/2 length 93 %; wardrobe turned in its corner | our cabin is 0.3 ft narrower |
| D 25 | berth 1/2 length 93 %; bed 3 length 96 % | our cabin is 0.7 ft narrower |
| D 28 | wardrobe length 85 % | our cabin is 0.3 ft shorter and 0.8 ft narrower |
| D 30 | dressing table length 92 % | doorway |
| D 31 | bed 3 length 96 % | doorway |
| D 32 | berth 1/2 length 93 %; bed 3 length 93 %; wardrobe length 92 % | our cabin is 0.8 ft narrower |
| D 33 | berth 1/2 length 96 %; wardrobe length 92 % | our cabin is 0.9 ft narrower |
| D 34 | dressing table length 85 %; bed 3 length 96 % | doorway |
| D 35 | dressing table length 92 %; chair against another wall, 4.4 ft off (-3.0,+3.2) | doorway |
| D 36 | wardrobe length 92 %; door 0.2 ft from the printed gap | our cabin is 0.9 ft narrower |
| D 37 | wardrobe depth 90 %; wardrobe length 78 %, depth 90 %; berth 1/2 length 90 %; bed 3 length 96 % | our cabin is 0.7 ft narrower |
| D 41 | sofa length 92 % | doorway |
| D 42 | dressing table length 92 % | our cabin is 0.4 ft shorter |
| D 44 | dressing table length 92 % | doorway |
| D 45 | bed 1 length 96 %; wardrobe depth 90 % | our cabin is 0.6 ft narrower |
| D 46 | dressing table length 85 % | doorway |
| D 48 | wardrobe depth 90 % | doorway |
| D 49 | wardrobe depth 80 % | our cabin is 0.4 ft narrower |
| D 50 | bed 1 length 90 % | doorway |

### E Deck
| Cabin | Departure | Reason |
|---|---|---|
| E 2 | wardrobe depth 90 %, turned in its corner; bed 3 length 90 % | our cabin is 0.5 ft shorter |
| E 4 | berth 1/2 length 93 %; wardrobe length 85 % | doorway |
| E 5 | dressing table length 92 %; bed 3 length 93 % | doorway |
| E 6 | wardrobe depth 90 %; bed 3 length 96 % | doorway |
| E 8 | wardrobe 1.1 ft off (+1.1,-0.1); berth 1/2 length 96 %; wardrobe length 85 % | doorway |
| E 9 | drawers length 92 % | doorway |
| E 10 | berth 1/2 length 96 %; wardrobe 1.2 ft off (+1.2,+0.1) | doorway |
| E 11 | bed 1 length 87 % | doorway |
| E 12 | bed 1 length 93 % | doorway |
| E 14 | bed 1 length 84 %, depth 87 % | doorway |
| E 15 | bed 1 length 90 %; dressing table length 92 %; door 0.2 ft from the printed gap | doorway |
| E 16 | dressing table length 92 %; wardrobe turned in its corner | doorway |
| E 17 | wardrobe turned in its corner; berth 1/2 length 84 %, depth 78 %; wardrobe depth 90 %, turned in its corner; bed 3 length 90 % | doorway |
| E 19 | berth 1/2 length 93 % | doorway |
| E 20 | wardrobe length 92 % | doorway |
| E 21 | wardrobe 1.1 ft off (+1.1,-0.0); berth 1/2 length 96 %; bed 3 length 96 %; wardrobe length 92 % | doorway |
| E 27 | wardrobe depth 90 % | doorway |
| E 28 | dressing table length 92 %; bed 3 length 93 % | doorway |
| E 29 | wardrobe turned in its corner; berth 1/2 length 90 %; wardrobe length 92 % | doorway |
| E 30 | wardrobe length 92 %; dressing table length 85 %; drawers length 84 % | doorway |
| E 31 | berth 1/2 length 96 %; wardrobe length 92 % | doorway |
| E 33 | wardrobe 1.1 ft off (+1.1,-0.1) | doorway |
| E 34 | drawers length 92 % | doorway |
| E 35 | berth 1/2 length 96 %; wardrobe turned in its corner | doorway |
| E 36 | bed 3 length 96 % | doorway |
| E 37 | berth 1/2 length 93 % | doorway |
| E 39 | wardrobe turned in its corner; door 0.2 ft from the printed gap | doorway |
| E 42 | wardrobe length 92 %, turned in its corner; dressing table length 85 % | our cabin is 0.3 ft shorter |
| E 43 | drawers length 92 % | doorway |
| E 44 | berth 1/2 length 96 % | doorway |
| E 46 | berth 1/2 length 96 % | doorway |
| E 48 | sofa depth 90 %; berth 1/2 length 84 %, depth 78 %; washstand length 92 % | doorway |
| E 50 | berth 1/2 length 96 % | doorway |
| E 52 | berth 1/2 length 96 % | doorway |
| E 53 | sofa length 92 % | doorway |
| E 54 | berth 1/2 length 93 % | doorway |
| E 57 | berth 1/2 length 96 % | doorway |
| E 61 | berth 1/2 length 96 % | doorway |
| E 63 | berth 1/2 length 96 % | doorway |
| E 65 | berth 1/2 length 96 % | doorway |
| E 66 | sofa length 92 %; drawers length 92 % | doorway |
| E 67 | wardrobe depth 80 %; berth 1/2 length 87 %, depth 81 % | doorway |
| E 73 | sofa length 92 % | doorway |
| E 74 | drawers length 92 %; sofa depth 90 % | doorway |
| E 75 | wardrobe length 85 %; door 0.2 ft from the printed gap | doorway |
| E 78 | wardrobe length 92 % | our cabin is 0.3 ft narrower |
| E 80 | berth 1/2 length 90 %; sofa length 92 % | doorway |
| E 202 | washstand length 85 %; door 0.2 ft from the printed gap, 2.25 ft wide | doorway |
| E 203 | wardrobe length 92 % | doorway |

Set out by hand, because our cabin has another shape than the printed one:
- **E 14**: door only 1.95 ft and wardrobe 1.15 ft wide, so that both fit between passage and bed.
- **E 48**: berth 1/2 stands along the forward wall, not along the passage.
- **E 79**: the stair beside it takes 1.4 ft, so our cabin is 7.0 ft long, on both plans it is 8.5 ft or a little more. Berth 1/2 stands along the forward wall.
- **Bathroom 258 on C Deck** (starboard, y -57 to -63): its door is only 1.6 ft wide, so that it fits between basin and bath.
Hot water pipes and heaters are not on this print. They stand where a wall is free (guess).

## Doubtful readings
- **C 142**: a box with a rounded end stands beside the wardrobe in the recess at the passage, without a letter. Read as the casing of a pipe or air trunk and left out.
- **E 79 to E 82**: small grey squares without a letter, taken as drawers. They could be chairs.
- **A 1, A 2, A 34, A 35**: dark squares, taken as chairs. **A 3, A 4**: a grey bar on the forward wall, taken as the heater.
- **A 36 and A 37** are not on this print and were not checked.
- The starboard cabins of A Deck were entered as the mirror image of the port ones and then compared with the print by eye.

## Rooms outside first class where a piece stood in the door
| Room | Change |
|---|---|
| B Deck, cleaners' locker aft (room 1852) | cupboard 10 % less deep and against the far wall |
| C Deck, bathroom 209 | basin on the slanted wall |
| D Deck, hospital 110 | medicine cabinet on the wall beside the cot |
| E Deck, third class cabin 361 | berth 76 % long, washstand narrower |
| G Deck, lockers 143 and 1146, cabins 129, 130, 1133, 1134 | cupboards to the far end, hooks in place of wardrobes, berth in 1134 84 % long |
| G Deck, room 1110 beside the post office | door moved out of a slot only 1 ft wide |

## Door check of the trial layout, all decks
`doorcheck.py` on `plans/build_try`, scripts and edits as handed back. Blocked: 0 of 1846 doors. The one closet in the list is a store beside Scotland Road (room 373, E1, x -25.8, y 130.8): the stair next to it takes its floor and leaves half a foot behind the door. "Narrow" means too tight for the visitor even without furniture.

| Section | Doors | Narrow | Blocked |
|---|---|---|---|
| A1 | 54 | 0 | 0 |
| A2 | 14 | 0 | 0 |
| B1 | 73 | 0 | 0 |
| B2 | 105 | 0 | 0 |
| B3 | 85 | 0 | 0 |
| C1 | 21 | 0 | 0 |
| C2 | 125 | 0 | 0 |
| C3 | 137 | 0 | 0 |
| C4 | 93 | 0 | 0 |
| C5 | 4 | 0 | 0 |
| D1 | 8 | 0 | 0 |
| D2 | 94 | 0 | 0 |
| D3 | 33 | 0 | 0 |
| D4 | 86 | 0 | 0 |
| E1 | 50 | 0 | 0 |
| E2 | 61 | 0 | 0 |
| E3 | 48 | 0 | 0 |
| E4 | 51 | 0 | 0 |
| E5 | 71 | 0 | 0 |
| E6 | 87 | 0 | 0 |
| E7 | 40 | 0 | 0 |
| F1 | 65 | 0 | 0 |
| F2 | 61 | 0 | 0 |
| F3 | 24 | 0 | 0 |
| F4 | 40 | 0 | 0 |
| F5 | 83 | 0 | 0 |
| F6 | 67 | 0 | 0 |
| G1 | 50 | 0 | 0 |
| G2 | 0 | 0 | 0 |
| G3 | 29 | 0 | 0 |
| G4 | 70 | 0 | 0 |
| O1 | 3 | 0 | 0 |
| O2 | 14 | 0 | 0 |

## Open
- **Bathrooms and washrooms of the first class (25 December).** 81 bathrooms, 17 washrooms and the maids' and valets' saloon now stand as the print draws them (`blender/plans11.py`): every bath along the ship, basin, closets, urinals and settees at their printed places, good to about half a foot. The dark square beside a bath is read as the wash-basin. The seven rooms the print leaves out (A-36, A-37 and five on E Deck) follow a rule. The form of the saloon's tables and round stools is a guess; the print gives only their outline.
- **C 142**: what the box with the rounded end is.
- **Small boxes without a letter** on E Deck, see "Doubtful readings".
- **Chairs** in C 10, D 23, D 35: the printed place lies in the way from door to door in our cabin. They stand 2.9 to 4.4 ft away from it.

## Sections whose doors or furniture changed
Against the state before this work (scripts and edits of 15:30). **These need new light**, in this order: D2, G4, E5, E2 with E1, C3, C4, C2, E3, E4, A1, D3, B3, G1. E1 and E2 belong together: cabin E 3 went from section E1 to E2 with its new door to E 5.

| Section | Doors moved | Rooms with other furniture |
|---|---|---|
| deckA1 | 33 | 34: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35 |
| deckB3 | 0 | 1: LOCKER |
| deckC2 | 105 | 64: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 41, 43, 45, 47, 48, 49, 50, 51, 52, 53, 54, 56, 58, 60, BATHWC, BR, F-PANTRY |
| deckC3 | 104 | 71: 40, 42, 44, 46, 55, 57, 59, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 76, 78, 80, 95, 97, 99, 101, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 124, 126, 128, 130, 132, BR, F-PANTRY, STEWARD, WARDROBE, gents4, ladies5 |
| deckC4 | 61 | 45: 75, 77, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 96, 98, 100, 102, 123, 125, 127, 134, 136, 138, 140, 142, 144, 146, 148, ASSTDOCTOR, BR, MANAGER, MV-PANTRY, WC |
| deckD2 | 73 | 53: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, BR, ladies5 |
| deckD3 | 0 | 1: HOSPITAL |
| deckE1 | 6 | 8: 1, 2, 4, 200, 201, 202, 203, T2 |
| deckE2 | 28 | 23: 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, BR, ladies5 |
| deckE3 | 27 | 23: 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, BR, gents3 |
| deckE4 | 26 | 25: 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, LOCKER, ladies3 |
| deckE5 | 27 | 21: 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, S-LAV |
| deckG1 | 1 | 0:  |
| deckG4 | 0 | 6: LOCKER, S2 |

Not part of this work: the change to `gaps()` and `clear()` made just before it (15:30) also moved doors or furniture in A2, B1, B2, F1 and F4, compared with `plans/build` of 15:21.

Against `plans/build` as it stands (built at 16:04 with a half finished state of this work). C1, D1, D4 and E6 are in this second list only: at 16:04 they had doors read from parts of the sheet that White Star left blank. They are back to where they were and need no new light on account of the cabins.

| Section | Doors moved | Rooms with other furniture |
|---|---|---|
| deckA1 | 33 | 34: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35 |
| deckA2 | 0 | 0:  |
| deckB3 | 0 | 1: LOCKER |
| deckC1 | 1 | 1: LOCKER |
| deckC2 | 4 | 36: 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12, 14, 15, 17, 20, 22, 24, 28, 29, 30, 32, 35, 36, 37, 39, 41, 43, 48, 51, 52, 54, 58, BATHWC, BR |
| deckC3 | 8 | 25: 59, 61, 63, 66, 67, 70, 72, 73, 78, 95, 97, 99, 101, 103, 105, 106, 107, 108, 112, 117, 118, 121, 126, 130, 132 |
| deckC4 | 7 | 16: 77, 83, 89, 92, 93, 94, 98, 100, 102, 123, 125, 134, 138, 142, 146, BR |
| deckD1 | 1 | 1: FIREMENWC |
| deckD2 | 4 | 27: 9, 10, 11, 12, 16, 17, 18, 20, 22, 23, 24, 25, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 41, 45, 48, 49 |
| deckD3 | 0 | 1: HOSPITAL |
| deckD4 | 3 | 2: S2, S4 |
| deckE1 | 2 | 3: 2, 202, T2 |
| deckE2 | 9 | 16: 3, 5, 6, 7, 8, 10, 11, 12, 14, 15, 16, 17, 19, 20, 21, 23 |
| deckE3 | 4 | 12: 27, 28, 29, 31, 33, 35, 36, 37, 39, 42, 44, 46 |
| deckE4 | 4 | 11: 48, 49, 51, 53, 54, 55, 57, 61, 63, 65, 67 |
| deckE5 | 5 | 21: 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, S-LAV |
| deckE6 | 5 | 4: ATTENDANT, T2 |
| deckG1 | 1 | 0:  |
| deckG4 | 0 | 6: LOCKER, S2 |
| deckO2 | 0 | 0:  |
