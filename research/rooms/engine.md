# The reciprocating engine room (`engine`)

Frame: feet, x starboard, y towards the bow, z up. **z = 0 is the top of the engine room floor plates.** The real tank top lies about 4.9 ft lower, under the plates (Fig. 53), and is not built. Page origin `[0, 0, -79]`.

Grades: P plan or period text, O photograph of Olympic, S later writer, G guess.
SB = *The Shipbuilder*, Olympic and Titanic number, June 1911. Printed page = scan page − 191 in the machinery chapter.

## One thing to know about heights
The engines are true to size from the floor plates up (Fig. 53, Plate VII). The decks are at the heights used for the whole model (G 15.5, F 23.5, E 32, D 41). From G Deck up these come about 2 ft lower against the engines than on Plate VII. So the platforms stand at the printed heights above the floor, and only the landings at the doors follow the deck heights.

## Room

| Item | Value | Grade | Basis |
|---|---|---|---|
| Length between bulkheads K and L | y −205.72 to −274.5 (68.8 ft) | P | Plates V, VII, VIII; T, O plans. Both engine rooms together 123 ft, SB p. 44 |
| Ship's side | half width 41.7 ft at the floor, 43.2 at z 4, 44.3 at z 8, 44.9 at G Deck | P | T, O and G plans, Fig. 53 |
| Casing half widths | 28.2 G to F, 26.1 F to E, 22.6 E to D, 10 above D | P | Fig. 53, checked against G, F, E, D plans |
| Light and air shaft | x ±10, y −229 to −204.6, D Deck to skylight | P | A to D and Boat plans; SB p. 66 |
| Skylight | 14 × 17 ft over the shaft, roof 9 ft above the Boat Deck | G | SB p. 66 says only "a large skylight" |
| Centre pillars | x 0, y −223.72, −238.72, −253.72, r .52 | P place, G size | Fig. 53, Plate VIII |
| Wing pillars | x ±28.45, same y | P | Fig. 53, Plate VIII |
| Refrigerating flat | port side, z 8, aft of y −237.7 | P | Plate V, O plan |
| Watertight door K, to boiler room 1 | centre x +8.8, opening 2.73 × 6.1 ft, sill .3 | P | Plate V and VII. The JSON plan has two doors at −4.4 and −38.9 instead |
| Watertight door L, to the turbine room | centre x +4.42, same size | P | Plate V and VIII |
| Working of the doors | drop doors, friction clutch, electromagnet, oil cylinder, float, warning bell | P | SB p. 26, Fig. 21. Gearing simplified |
| Doors on G Deck | port and starboard (±28.2, −262.7), floor 15.5; port to the oil tank room, starboard to the G Deck passage | P | G plan, Plate VII shows a landing here. The landing is lowered from the printed 17.3 to the deck's 15.5 |
| Doors on F Deck | port and starboard y −259.3, starboard y −216.5 | P | F plan, Fig. 53 |
| Doors on E Deck | port and starboard y −267.4 | P | E plan, Fig. 53; report of the British inquiry (emergency way for second class) |
| Orlop doors to the brine pump room | x −35.93 and −30.95, y −237.7, z 8 | P | O plan |
| Door to the Boat Deck | port side of the shaft, y −228.6 to −226.0, into the port tank room | G | The inquiry says the ladders led to the Boat Deck, not where they came out. Aft of the shaft lies the dome of the staircase, so the way out goes through the tank room, which has doors to the deck on the 1911 Boat Deck plan. The page steps from this door to the open deck |
| B Deck lockers | none | P | No locker or door on the B plan touches the shaft |
| Watertight door at (−7, −291.6) on E Deck | not here | P | The plans list gives it to this room, but it lies in the casing over the turbine room and is built there |

## Main engines (two, mirror images)

| Item | Value | Grade | Basis |
|---|---|---|---|
| Type | four-cylinder triple expansion, Yarrow, Schlick and Tweedy balance | P | SB p. 52 |
| Cylinders | 54, 84, 97, 97 in; stroke 75 in | P | SB p. 52 |
| Order from forward | LP, HP, IP, LP | P | SB p. 55 |
| Valves | HP one piston valve, IP two, each LP two slide valves, Stephenson link motion | P | SB p. 55 |
| Steam and power | 215 lb, exhaust about 9 lb absolute, about 15,000 IHP at 75 rpm each | P | SB p. 52 |
| Weights | bedplate 195 tons, columns 21 tons each, heaviest cylinder about 50 tons, crankshaft 118 tons | P | SB pp. 55, 56 |
| Crankshaft | 27 in, bored 9 in | P | SB p. 56, Fig. 59 |
| Centre lines | x ±16.9 | P | Plate VIII, Fig. 53 |
| Cylinder centres y | −214.1 (fwd LP), −229.8 (HP), −250.0 (IP), −265.6 (aft LP) | P | Plates VII, VIII |
| Shaft centre | z 1.15 | P | Fig. 53 |
| Connecting rod | 13.75 ft between centres | P | read off Fig. 53 |
| Columns, bedplate, covers, lagging lines | as drawn and photographed | P, O | Figs. 53, 54, Plate VII |
| Crank order and angles | 0 HP, 106 IP, 206 fwd LP, 260 aft LP | S | S. Halpern, *Titanic's Prime Mover* |
| Eccentrics, links, pins, oil boxes, guides | normal practice | G | partly seen in Fig. 54 |
| Position at which the engines stand | starboard HP crank 226°, port 100° | G | choice |

## Moving parts and their pivots
Material names carry the part, so that they can be turned later. `t` is s (starboard) or p (port), `k` is al, ip, hp or fl.

| Names | Part | Pivot or path |
|---|---|---|
| `c<t>_steel`, `c<t>_web`, `c<t>_wheel` | crankshaft, webs and balance, turning wheel | turn about the fore and aft axis x ±16.9, z 1.15 |
| `r<t><k>_steel`, `_bronze` | connecting rod | big end on the crank pin, small end at the crosshead |
| `h<t><k>_steel`, `_bronze` | crosshead and piston rod | up and down only |
| `e<t><k>_steel` | both eccentric straps and rods | planes at VY ±.62, throw .42, rods 12.5 ft |
| `l<t><k>_steel` | link | hung from the weigh shaft at 6.8 ft inboard of the engine centre, z 18.1 |
| `v<t><k>_steel`, `_bronze` | die block and valve spindle | up and down only |

With θ measured from top dead centre, over the top outboard: crank pin at x = ±(16.9 + 3.125 sin θ), z = 1.15 + 3.125 cos θ, y = cylinder centre. Crosshead z = pin z + √(13.75² − (3.125 sin θ)²). θ for a cylinder = A − lag, with A 226° starboard and 100° port, lag 0 HP, 106 IP, 206 fl, 260 al. Eccentrics stand at θ ± 125°. Valve centres VY: al −258.7, ip −243.0, hp −237.05, fl −221.4.

## Other machinery

| Item | Value | Grade | Basis |
|---|---|---|---|
| Reversing engines | Brown's, one each side, x ±6.9, y −232.3 | P | SB p. 55, Fig. 53, Plate VII |
| Turning engines | steam, at the after end of each engine | P | SB p. 55, Plate VIII; shape G |
| Main stop valves and separators | x ±8.7, y −208.2 | P | SB p. 49, Plate VII |
| Exhaust pipes | 61 in bore, bellows joints of two thin discs | P | SB p. 50, Plate VII, Fig. 53 |
| Feed pumps | four Weir pairs, 14 × 28 in, steam 19 in | P | SB p. 63, Fig. 67, Plate VIII |
| Hotwell pumps | four Weir, 14 × 24 in | P | SB p. 63, Plate VIII; shape after Fig. 67 |
| Feed filters | four by Railton, Campbell and Crawford, doors lettered S.S. TITANIC, PORT, STBD | P | SB p. 63, Fig. 65 (Titanic's own set) |
| Contact heater | drum 6 ft across, high on bulkhead K | P | SB p. 63, Fig. 66, Plate VII |
| Surface heater | drum over the way through at bulkhead K | P that it was here, G place and shape | SB pp. 44, 63 |
| Three small Weir pumps, starboard | (30.6, −227.0, −223.9, −220.8) | P number, G place | most likely the three fresh water pumps of SB p. 64. The three oil pumps stood in the turbine room (SB p. 44, *Engineering*, 21 Oct 1910) |
| Auxiliary condenser | starboard wing, 3,600 sq ft | P | SB pp. 60, 61, Plate VIII; shape G |
| Circulating and air pump for it | beside it | P, shape G | SB p. 61, Plate VIII |
| Refrigerating machines | two duplex CO2 machines by J. and E. Hall, port side | P | SB p. 67, Fig. 72, Plate VIII |
| Other pumps in the wings | vertical duplex, 10 places | P place, G shape | Plate VIII |
| Lifting gear | electric, one trolley over each engine | P that it existed, G shape | SB pp. 55, 114 |
| Air trunks | from the skylight fan to the starting platform | P that they existed, G route | SB p. 66 |
| Mains overhead in the wings | three pipes a side | G | normal practice |

## Starting platform (layout is a guess throughout)

| Item | Value | Grade | Basis |
|---|---|---|---|
| Place | centre of the room, between the engines, forward end | P, S for the end | SB p. 49; Halpern |
| Main stop valve wheels | two, worked through shafts and screws | P, shape G | SB p. 49 |
| Levers | throttle and turbine change valve beside each reversing engine | P that they were close together | SB p. 50 |
| Telegraphs | two main, two emergency, dials of the bridge telegraph | P number, G place and stand | British inquiry Q5523 to 5544; SB p. 64 "usual type" |
| Boiler room telegraph | Evershed and Vignoles, four lit windows | P shape, G place | SB pp. 64 to 66, Fig. 69 |
| Kilroy's regulator | as pictured | P shape, G place | SB p. 65, 66, Fig. 70 |
| Telephones | three Graham loud speaking instruments | P number, G shape and place | SB p. 118 |
| Clock | driven from the ship's master clocks, stands at 11.20 | P that there was one, G shape | SB p. 117; British inquiry Q3808 |
| Gauge board | mahogany, 13 gauges and the clock | G | normal practice |
| Log desk | | G | juniors logged the orders, Halpern |

## Ladders and gratings

| Item | Value | Grade | Basis |
|---|---|---|---|
| Levels | 11.7, 14.6, 22.1 and 30.1 ft above the plates, landing at G Deck 15.5 (17.3 on the plate) | P | Plate VII |
| Places along the ship of the ladders | as Plate VII | P | Plate VII |
| Places across the ship | set where there is room | G | not shown on any plan seen |
| Outer ladder, floor to F Deck | port on Plate VII, repeated to starboard | P, G | Plate VII |
| Upright ladder to the forward F Deck door | starboard | G | the door is on the plan |
| Five flights in the shaft | | G | the inquiry says ladders and gratings led to the Boat Deck |
| Handrails, treads, bars | two rails on ball stanchions, chequered treads, bars 2 in apart | G | normal practice, rails as in Fig. 54 |

## Materials and colours
No photograph of the finished engine room of Olympic or Titanic was found, and no note of the paint. **Every colour here is a guess.** What is known is the material.

| Material | Where | Grade | Basis |
|---|---|---|---|
| Cast iron, painted pale grey green | columns, bedplates, covers, casings | P material, G colour | SB pp. 55, 61; light paint in Fig. 54 |
| Bright forged steel, oiled | rods, shafts, valve gear | P material, G finish | SB p. 56, Figs. 54, 59 |
| Planished sheet steel over lagging | cylinders, steam drums, pump cylinders | O | lines of the sheets in Fig. 54; colour G |
| Painted canvas over lagging | steam and exhaust pipes | G | normal practice |
| Gunmetal and brass | bearings, glands, oil boxes, gauges, lamps, telegraphs | P for gunmetal in the pumps, else G | SB p. 63 |
| Copper | small pipes, air vessels | G | normal practice |
| Galvanized iron | brine pipes (P), air trunks (G) | P, G | SB p. 67 |
| Chequered steel plate | floor and treads | G | normal practice, plates drawn in Fig. 53 |
| Steel bar gratings | galleries | P | British inquiry report; bars G |
| White paint | bulkheads, casing, deck beams, pillars | G | normal practice |
| Dark green enamel | refrigerating machines | G | |
| Mahogany | gauge board, telephones, desk | G | |
| Electric lamps in brass guards | all levels | G | the ship was lit by electricity throughout |

## Left out or not found
- The tank top under the plates, the drain tanks and the pipes there.
- The engineers' workshop (SB p. 44) lies on G Deck to starboard, x 28 to 45, y −272 to −224, outside this space. No door to it from the engine room is on the plan.
- The two side ventilating fans (SB p. 66): places not known.
- Aspinall governors, indicator gear and most drain and jacket pipes.
- Oil stains and wear: she was new.

## More sources found on 24 December
- *The Engineer*, 3 March 1911, pp. 209 to 215 with four double supplements: elevation and plan of both engine rooms, section of the turbine room, the electric engine room with plan and sections, photographs of the turbine rotor and casing. Open at archive.org, item `sim_engineer_january-june-1911_111`, leaves 226 to 232 and 253 to 260.
- *Engineering*, 21 October 1910, pp. 564 to 572 with plates LIII to LX: turbine casing from the front, change valve, condenser, after end of the starboard engine. Item `sim_engineering_july-december-1910_90`, leaves 648 to 665.
Both print the same drawings as *The Shipbuilder*, with clearer lines. Nothing in them contradicts this room.

## Tested on the page, 24 December
Trial bake with the present kit, page copy with this room and its neighbours: every card seen and reached from its own place, all doorways that lead to a built place walked through and back (orlop two, G two, F three, E two), the way from the plates to the top door walked in one go, the upright ladder climbed. The doorways to boiler room 1 and the turbine room stay shut until those rooms are on the page.

## Held against the photograph (Fig. 54), 24 December, still open
Camera solved from 32 measurements, 7.7 px of 1,145 on average, about 0.2 ft (`research/making/engine.md`). Cylinder, column heads, foot plates, turning wheel and worm wheel lie on the photograph. Still open, for the next time the shape of this room is touched:
- The inner edges of the column legs come 0.3 to 0.5 ft too far inward. In `column()` the line `o0` should run about .3 ft further out at z 3 and z 12 and .5 at z 7.
- The after low pressure cylinder has two cocks on the photograph (upper left, lower right) and an indicator pipe on its inboard edge. Ours has cocks all round.
