# The furniture and finishes library for whole decks

Read `GUIDE.md` first (who it is for, sources, grades, kit, rules). This page is for people making the pieces and wall finishes that the deck builder places in about 1,500 ordinary rooms: cabins, corridors, bathrooms, stores, crew quarters.

## How it fits together
`furn.py` is the core: `piece`, `far`, `put`, `onwall`, `style`. You write one module that begins with `from furn import *`, defines materials with `mat(...)`, draws pieces with `@piece(...)` and wall finishes with `style(...)`. The deck builder imports the modules and places things. Read `furn.py` (one page) before anything else.

```python
@piece('ws1_mah', 2.6, 1.7, 4.6, src='Shipbuilder 1911 p. 107, Fig. 126')
def _():
    box('ff_mahog', -1.3, 1.3, 0, 1.6, 0, 2.6)   # back on y=0, front towards +y, centred on x=0
@far('ws1_mah')
def _(): ...                                      # the plain distant version, under about 60 triangles
```
A wall finish:
```python
def wall(F, L, H, holes):    # F(u,v,d): u along the wall 0..L, v up 0..H, d into the room. holes: [(a,b,c,e,kind)]
    wallr('ff_white', F, 0, L, 0, H, [h[:4] for h in holes])      # one flat lm=True base with the holes left open
    ...                      # skirting, panels between the holes, dado, frieze, cornice, and the surround of each door, port or window
style('f_plain', wall, floor='ff_lino', ceil='ff_white', ceiling=None, beams=None, lamp='lamp_f', bracket='lamp_fwall', door='door_f', set='mah')
```
- Walls come in any length from 0.4 to 300 ft and any height from 7.2 to 10.5 ft. Panels must be laid out by a rule: equal bays of a natural width between corners, doors and windows, nothing squashed, a plain strip where there is under a foot. Very short walls get skirting and cornice only.
- Mouldings run the full length, so two walls meeting in an inner corner look right. Outer corners get no special piece.
- Hole kinds: `door`, `arch` (no leaf), `port` (round or oblong sidelight: draw the wooden surround, the rim, the glass is the deck builder's job), `window`, `grille`.
- `beams=dict(depth=.75, mat='name')` means bare deck beams every 3 ft are drawn by the deck builder; `ceiling(x0,x1,y0,y1,H)` draws raised ceiling work instead.
- `lm=True` only for the big flat bases, floors and ceilings. Mouldings and furniture are lit per vertex.
- A door piece is the leaf only: hinge on the z axis, running along **+x** when shut, 2.4 ft wide, 6.45 ft high, bottom at z .05, thickness centred on y=0, both faces finished, handle on both sides. Register with `body=()`.
- Lamps: `light=[(x,y,z,energy,colour,radius)]`; material named with `bulb` for the lit glass. One ordinary cabin lamp should give about energy 260 to 420.
- Repeat sizes: carpets and tiles as `lm=True` materials whose texture covers 4 ft by 4 ft (or say otherwise in a comment: `REP['name']=2.0`; the builder maps floors in feet divided by that number, default 4).

## Budget
Triangles: a chair or washstand 300 to 1,200, a bed with its bedding up to 2,800, a door leaf under 400, an ordinary cabin all told under 12,000. Wall finish: under 90 triangles per foot of wall for the richest, under 40 for ordinary cabins and corridors. Every piece used more than a dozen times has a `far` version. At most 14 new textures per module, 512 or 1024 px (2048 only for a carpet or a damask with a big repeat).

## Looking at your work
`blender/furn.sh piece <module> name1,name2 .15` renders `out/furn_<name>.jpg` and `out/furn_<name>_b.jpg` (closer). `name*` and `all` work too. `blender/furn.sh style <module> <style> .15` shows a finish in a 13 by 17 ft room with a door, two windows and a side door (`_b`, `_c` other views). Compare side by side with the period photographs, again and again. Look hard at cloth, wood grain direction, edges, proportions.

## Names the deck builder uses (make exactly these; add more if the sources show more, and list them in your report)

**Sets of first class furniture**: `mah` plain mahogany (ordinary rooms on A, D and E Decks), `oak`, `wht` white with gilt, `sat` satinwood or sycamore, `wal` walnut. `X` below stands for the set.
**`furn_first.py`** (materials and textures start `ff_`): `bed_X` single bedstead 3 ft (6 ft 6 long) with bedding, `bed4_X` 4 ft bedstead, `bed_brass`, `bunk_X` fixed bed with a folding Pullman upper berth over it, `sofa_X` 6 ft, `ws1_X` washstand, `ws2_X` two basins, `dt_X` dressing table with mirror, `wt_X` writing table, `ward_X` wardrobe about 2.2 ft, `ward2_X` 3.6 ft, `drawers_X`, `taboval_X`, `tabround_X` 3 ft, `tabside_X`, `chairarm_X`, `chair_X`, `easy_X` easy chair, `stool_X`; and once each: `heater`, `fan`, `hooks_f`, `bell`, `trunk`, `lifebelts`, `mirror_f`, `lamp_desk`, `clock_f`, `fire_f` mantelpiece with electric heater, `cabinet_f`, `settee_f`, `curt_port` (curtains for a sidelight 1.9 ft wide, origin at the bottom centre of the opening), `curt_win` (window 2 ft 6 wide), `tidy` (carafe, glasses and rack), `rug_f`.
**`styles_first.py`** (`sf_`): finishes `f_plain`, period finishes named `f_<period>` for the B and C Deck rooms, `f_corr` corridors, `f_bath` private bathrooms, `f_bathpub` public bathrooms, `f_lav` lavatories, `f_office` purser's and enquiry offices, `f_lobby` small lobbies and entrance vestibules; pieces `door_f`, `door_fb` (bathroom), `lamp_f` (ceiling), `lamp_fwall` (bracket), `lamp_fcorr`, `rail_f` handrail section 6 ft, `plate_f` cabin number plate blank; a table `STYLE_OF={'C62': 'f_...', ...}` for the rooms whose style is known, and `STYLE_POOL` for the rest.
**`furn_steer.py`** second and third class (`fs_`): finishes `s_cabin`, `s_corr`, `s_lav`, `s_bath`, `t_cabin`, `t_corr`, `t_lav`, `t_entr`; pieces `bunk_s` two-tier mahogany berths with curtain, `sofa_s`, `ws_s`, `mirror_s`, `ward_s`, `ladder_s`, `hooks_s`, `curt_s` (sidelight curtain), `lamp_s` (ceiling), `lamp_scab`, `door_s`; `bunk_t` two-tier third class berths, `ws_t`, `seat_t`, `hooks_t`, `lamp_t`, `door_t` (louvred lower panel, pierced fret above), `bench_t`, `table_t`, `bunk_iron` two-tier galvanised berths, `partition_t` portable partition 6 ft section.
**`furn_service.py`** (`fv_` is taken, use `fc_`): finishes `c_steel` crew rooms, `c_corr` the long working passage, `c_store`, `c_cold` cold stores in polished pine, `c_galley`, `c_lav`, `c_hosp`, `c_office`, `c_engmess`; pieces `bath_f`, `bath_shower`, `bath_plain`, `wc_f`, `wc_s`, `wc_t`, `stall_f` and `stall_t` (one closet division with door, 2.8 ft wide), `urinal_f`, `urinal_t` (2 ft unit), `basin_f`, `basin_t` (2 ft unit), `mirror_bar`; `shelf_linen`, `shelf_store`, `shelf_china` (4 ft units, 6.6 ft high), `bins`, `crates`, `barrels`, `sacks`, `casks`, `meatrail`, `counter_p` pantry counter 4 ft, `sink_p`, `hotpress`, `dresser_p`, `table_work`, `range_s`, `table_mess`, `bench_mess`, `locker` (1 ft), `hookrail_c`, `cot_h`, `cabinet_med`, `desk_c`, `pigeon`, `safe`, `chair_c`, `barberchair`, `basinbar`, `press_print`, `lamp_c` guarded lamp, `lamp_g` galley, `door_c`, `door_steel`, `door_cold`, `wtd` vertical watertight door raised in its frame (opening 2.7 by 5.6 ft), `hose` fire hose box, `ventgrille`, `phone`, `stair_steel` (steep crew stair for a height given: a function `steps(x0,x1,y0,y1,z0,z1,dir)` is better, export it), `ladder_iron(h)`.
