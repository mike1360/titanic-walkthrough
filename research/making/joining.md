# Joining the rooms into one ship

Every room is modelled and lit as a file of its own. What makes them a ship is the page: it draws the next room through an open doorway, takes the visitor across the threshold, and fetches what lies ahead before one gets there. This is what had to be put right when the staircase, the open decks, the promenades and the cabins were joined on 24 December.

## How it works
- Each room lists its doorways: place, width, height, and the name of the space beyond. A doorway opens only if the space beyond has the same doorway at the same place (within about 2 ft).
- Rooms lie in the ship's own frame: feet from the bulkhead behind the Grand Staircase, from the middle line, and below the Boat Deck. A file made from one plan therefore fits a file made from another, or shows at once that it does not.
- For clicking, each named room has a map of every place one can stand on, found by walking the model itself, half a foot at a time, up every step and ladder.
- At most five spaces are held in memory. The nearest neighbour is fetched first.

## What went wrong, and how it was found
| What one saw | Why | What was done |
|---|---|---|
| Bronze boys, a ring round the dome and some beams of the after staircase were black | A few corners out of several hundred thousand got a light value that is not a number. Averaging spread it over the whole shape, and the file was written with no light for it | `blender/litout.py` gives such corners the light of the nearest sound one, and every file is read back after it is written. The first explanation (light lost while saving) was wrong: lighting the room again gave the same four black shapes |
| Two doorways on B Deck and two on C Deck opened on to the sea | The page asked only which stretch of deck lies at that height and place, not whether it has a doorway there. The rooms behind are not built yet | A doorway without its counterpart stays shut |
| The door from the officers' quarters to the port side of the Boat Deck was black | A plain wall, put there as a stand-in before the officers' rooms were modelled, stood in the doorway | The stand-in was moved behind the doorway |
| A click on the middle handrail of the Grand Staircase made the visitor climb on to it | The map of places holds everything one can climb, the rail too | A click on anything too narrow to stand on now means the steps beside it |
| A click on the staircase before the deck below had loaded dropped the visitor through the stairs | The opening in the floor was taken for a closed door | Openings in a floor are no longer treated as doors |
| Clicks did not lead from C Deck to D or from D to E | The two maps met in the middle of a flight, and neither knew the other's steps | Where a stair is in both maps, the way changes from one to the other on a step they share |
| In wide openings everyone was sent through the middle, on to a stair or a pillar | The way always went through the middle of a doorway | It now crosses where the line to the place clicked on goes through |
| One could walk into the gymnasium but not click one's way out | Its two doors had been drawn as part of the wall, shut for good. From outside nobody noticed, because a room is drawn only from its doorway inwards | They are real leaves now and swing the way the plan of June 1911 draws them: the inner one into the room, the deck door outward |
| Dark strip round the after dome | The back of the oak moulding lies in a gap a few inches high under the ceiling and got almost no light. Physically right, but it read as a black line | That strip was lifted to about half the light of the wood around it. This is a choice of the eye, not of the calculation |

## How it is checked
Every history card is opened, every ladder climbed both ways with real key presses, and every doorway is walked through by clicking, 200 and more of them. A visitor wanders at random to find places where one can get stuck or fall. The tests also steer the ship, run the iceberg night, open the page as a phone would, and measure the frame rate.
