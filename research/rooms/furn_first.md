# First class cabin furniture (`blender/furn_first.py`, pictures from `blender/tex_ff.py`)

## Where the work stands (24 December, 07:05, paused for the final lighting)

**Done.** 129 pieces, all in `lib.json`, all with a far version except `notices_f` (62 triangles as it is). Both modules load, and the 224 pieces of the other modules still build on them. Five sets (`mah`, `oak`, `wht`, `sat`, `wal`) of 22 pieces each: `bed bed4 bunk sofa ws1 ws2 dt wt ward ward2 drawers taboval tabround tabside chair chairarm easy stool` and the four narrow ones for D Deck `ward15 drawers22 drawers17 dt26`. Single pieces: `bed_brass bed4_brass bed_brassw heater mirror_f fire_f cabinet_f settee_f hall_stand tidy rack_f lamp_bed overbed_f notices_f fan_f curt_win curt_wina curt_port curt_portr`.

**Looked at.** All five sets in Blender (`blender/out/ff_sheet_mah.jpg`, `_oak`, `_wht`, `_sat`, `_wal`) and every piece close up in a small preview of my own. In the preview only, not yet in Blender: `bed4_brass`, `lamp_bed`, `fan_f`, `curt_wina`, and the last repairs of 06:57 to 07:01, which the sheets do not show. Those repairs closed narrow gaps where the wall showed through: round the stuffed backs of the white and oak chairs, under the easy chairs and sofa seats, between the doors of the double wardrobes, beside the glasses of the dressing tables, over the marble of the washstands, in the scroll of the walnut sofa and at the fireplace. No size changed.

**Still open.**
1. Run the check for faces turned away once more (my copy also names each small part that ends up the wrong way round). The last run, before the repairs, found 7 of 257 shapes, all small places: `easy_oak curt_win sofa_oak~ overbed_f bed4_wal fan_f dt26_wht`. The cords along the seams are now marked to show from both sides; whether that settles the first one is not yet checked.
2. Look at each set once on the page itself. This has not been done.
3. Triangles over the budget of `FURNITURE.md`: most beds and berths in oak and walnut and `bed4_mah`, `bunk_mah` (3,000 to 3,800 instead of 2,800, once the kit adds second sides to thin boards), and the washstands (1,600 to 3,100 instead of 1,200). Trim them if a deck needs it.
4. Rooms lit before 06:38 carry the older far versions, and rooms with white or satinwood furniture lit before 06:08 carry the older cloths.

Five sets of plain cabin furniture (`mah` mahogany, `oak`, `wht` white with gilt, `sat` satinwood, `wal` walnut) and the small things that stand or hang in every cabin. The six rooms by H. P. Mutters and the other decorated suites have their own furniture in other files.

**Grades.** P = period text or plan. O = photograph or surviving piece. S = later writer. G = guess. Where two letters stand together, the first is for the form or the pattern, the second for the colour. No colour photograph of either ship exists, so nearly every colour here is a guess that agrees with `MATERIALS-FIRST.md`, Part 3.

**Which ship.** All pictures in *The Shipbuilder* used here (Figs. 94 to 111) show Olympic, by their captions. Four pictures used here show Titanic herself: cabin A-37 (Browne, 11 April 1912), the sitting room B-51 and the Mutters rooms B-57 and B-58. The magazine says on p. 68 that the two ships were decorated alike.

**Two kinds of picture.** Figs. 99, 100 and 107 to 111 are photographs. Figs. 101, 102 and 103 are retouched wash drawings over photographs: good for shapes, weaker for small patterns.

## What each set follows

| Set | Drawn after | Made up in the same manner |
|---|---|---|
| `mah` | A-37 on Titanic (bed, dressing table) [A37]; Fig. 100, B 63 (washstand, round table, dressing table); Fig. 107, single room on A Deck (sofa, bed, side of the wardrobe); Fig. 108, single room on B Deck; Figs. 109 to 111, rooms on C Deck (chairs, chest of drawers, double washstand, oval table, folding berth) [SB] | writing table, side table, stool, arms of the armchair, doors of the wardrobe, towel rails |
| `oak` | Fig. 99, C 63 (bed, dressing table, washstand, oval table, door panels) [SB] | chairs, sofa, wardrobes as separate pieces, chest, writing table, round and side tables |
| `wht` | Fig. 102, C 84, Adams style (chairs, dressing table, bow fronted washstand); bed ends after the panelled bed of Fig. 101 [SB] | sofa, wardrobes, chest, tables, writing table, glass over the washstand |
| `sat` | Fig. 101, C 76, Italian Renaissance (bed, chair, sofa, dressing table, washstand) [SB], [C76] | wardrobes, chest, tables, writing table |
| `wal` | Fig. 103, C 80, Georgian (bed, dressing table with three glasses, round table, high backed chair); arm of the sofa from Fig. 108 [SB] | washstands, wardrobes, chest, writing table, side table |

Easy chairs of all sets: the shape of the deep chairs in Figs. 94 and 95, sitting rooms of the parlour suites. As cabin furniture they are a guess.

Beds: "all the lower berths consist of cot beds in brass, mahogany, and oak, many of them being 4 ft. wide" (P, [SB] p. 100). The folding upper berth over a fixed bed is described on p. 91 and shown in Fig. 109.

## Cloths, one line each

| Picture or material | Where | What it is | Why | Grade | Link |
|---|---|---|---|---|---|
| `ff_cret` | bed valances of `mah` and `wht`, window curtains (`ff_curt`) | printed cretonne, climbing roses between fine stripes, repeat 1.5 ft | flowered cotton valances show in Titanic's A-37 and in Figs. 100, 107 and 109 to 111 | O, colours G | [A37], [SB] |
| `ff_curtl` | lining of the window curtains | plain cream cotton | the pictures show no lining clearly | G | |
| `ff_moq` | sofa and easy chair of `mah` | moquette with cut pile, wreath round a basket, C-shaped leaves, rosettes; repeat 2 ft | pattern after the sofa of Fig. 107. *The Shipbuilder* names moquette on mahogany only for second class cabins (p. 100) | O, colours G | [SB] |
| `ff_hair` | seats of the `mah` chairs and stool | black horsehair with a small light spot in rows | spotted seats in Fig. 109; horsehair is named by later writers | O form, S material, G black | [SB], [WPF] |
| `ff_broc` | bed valance, seats of `oak` | figured silk, leafy ribbons and flower sprays, repeat 2 ft | the gathered valance of C 63 in Fig. 99. On the seats it is a guess: no chair shows | O valance, G seats and colour | [SB] |
| `ff_adam` | seats of `wht` | scroll damask: a climbing stem that rolls up round rosettes, in facing pairs, light on dark; repeat 1.5 ft | the painted chairs of Fig. 102. Palmettes and husks between the scrolls are added in the manner of the style | O scrolls, G colour (dark rose) | [SB], [H1588] |
| `ff_ring` | seats of `sat` | small flower garlands bent into rings, about 4 in across, in staggered rows; repeat 1 ft | the chair of Fig. 101 shows light rings on a darker cloth. The flowers in them are a reading of a retouched drawing | O rings, G flowers and blue ground | [SB], [C76] |
| `ff_acan` | seats of `wal` | moquette, palmettes and small scrolls in a light line; repeat 1 ft | the sofa of Fig. 108. Purple and golden yellow are colours the firm of Mutters named in 1912 for another cloth, the damask of its Queen Anne rooms | O pattern, G colours | [SB], [HC-1912] |
| `ff_spread` | beds of `mah`, `wht`, brass beds | white damask cover with garter and star, WHITE STAR LINE, shells, leaf sprays, key border, lozenge edge | redrawn from surviving White Star first class covers; their date is not fixed | O, S for the date | [PL] |
| `ff_cover` | beds of `oak` | plain cream cover | Fig. 99 | O, colour G | [SB] |
| `ff_white_l`, `ff_lace` | beds of `sat` and `wal` | white linen cover with openwork edge over a gold satin lining | Figs. 101 and 103; openwork pattern and lining are guesses | O, details G | [SB] |
| `ff_linen` | sheets, pillow cases, towels | white linen | all pictures | O | [SB], [A37] |
| `ff_blank`, `ff_blue` | under the cover at the head | cream wool blanket with blue stripes | stripes show in Fig. 107 | O stripes, G colours | [SB] |
| `ff_down_*` | folded or laid on several beds | satin down quilt, channels round the edge, lobes round two medallions | B-58 and B-57 on Titanic, C 64 on Olympic | O form, G colour | [H1728], [H1724], [RO-C64] |
| `ff_lace` half curtain | lower half of the windows | sprigged net on a rod | Fig. 107 | O form, G sprigs | [SB] |
| lamp shade of `lamp_bed` | bedside lamp | pleated shade with fringe | Figs. 107, 108, 110 | O form, G colour | [SB] |
| `ff_gimp_*` | edges of seats, tie-backs, cushions | braid and cord | hardly visible in the pictures | G | |
| `ff_leath`, `ff_baize` | writing tables, trays | tooled leather, green baize | usual for the period, not shown | G | |

One curtain colour is on record: Lady Duff Gordon remembered pink curtains in A-20 (her memoir, quoted by [TTSM6]). The roses of the cretonne lean that way.

## Woods

| Wood | Why | Grade |
|---|---|---|
| Mahogany, French polished, thin light lines let in | beds [SB] p. 100; dark red-brown furniture in A-37. The light lines show in Figs. 100 and 109 | P for the beds, O lines |
| Oak, varnished | "Bedroom A", fourteen rooms in simply carved oak with curved legs [TTSM2]; Fig. 99 | S wood, O form |
| White enamel with gilt lines | painted furniture in Fig. 102 and in [H1588]. Gilding does not show clearly | O white, G gilt |
| Satinwood with walnut bands | satinwood with a strong golden orange figure is reported from Olympic's C 82, a room in the same Italian Renaissance style [RO-C82]; light figured veneer in Fig. 101 | O, bands G |
| Walnut, quartered veneer | dark figured panels in Fig. 103 and Olympic's C 86 [RO-C86]. No source names the wood | O tone, G kind of wood |

## Metal, stone, china

| Item | Why | Grade |
|---|---|---|
| Brass bedsteads, clear lacquer | made by Hoskins and Sewell of Birmingham for both ships, lacquered by their "Varnoid" process, [SB] p. 100; shape after Fig. 111 | P, O form |
| White brass bed with a few bright lines (`bed_brassw`) | reported for A-1 and A-2 on Titanic [TTSM6] | S |
| Brass drawer pulls, keyholes, galleries on the tables | Figs. 100, 107, 109; brass pulls were seen on the wreck [MARS3] | O |
| Nickel taps, tooth glass rack, towel rails | [TTSM3], [MARS3]; towel rails made up | S, O; G rails |
| Marble tops, white with grey veins (`mah`, `sat`, `wal`), dark St Anne's (`oak`, `wht`) | both named for first class washstands [TTSM3]; the dark top of the bow fronted stand in Fig. 102 | S, O |
| White china basins | Doulton [TTSM3] | S |
| Electric heater (`heater`) | 520 in each ship, "Promotheus type", [SB] p. 112 and Fig. 128. Dark bronze is a guess; one yellow heater was seen on the wreck [STEPH05] | P type, O form, G colour |
| Mantelpiece (`fire_f`) | the white mantel, veined slips and brass grate of B-51 on Titanic [B51]; an electric fire in the grate | O |

## Single pieces

- After pictures: `rack_f` hat rack over the bed (Figs. 107, 108, 110), `tidy` wall basket and `lamp_bed` (also in Fig. 100), `overbed_f` (the three together as they hang over a bed), `notices_f` (two framed notices in Figs. 107 and 108; the words cannot be read, so they are only ruled lines), `fan_f` (Figs. 100 and 107), `bed_brass`, `bed4_brass` (Fig. 111), curtains `curt_win` and `curt_wina` (tied back low, Fig. 107).
- Made up, no picture found: `hall_stand`, `mirror_f`, `cabinet_f`, `settee_f`, the short curtains `curt_port` and `curt_portr` for sidelights.
- `ward15_X`, `drawers22_X`, `drawers17_X`, `dt26_X`: the widths come from the furniture drawn on White Star's plan of D Deck of December 1911 (P). The pieces are those of each set, made narrower (G).

## Weak points

1. Chairs of the oak set, all wardrobes as separate pieces, and most small tables have no picture behind them.
2. Walnut is read from tone and figure in black and white pictures. No text names it.
3. The colours of all seats are guesses. Dark rose and dark green were chosen because red, brown and green came out dark on the plates of 1911; dark blue is possible too.
4. In Fig. 109 the spotted seats could be a woven or printed cloth and not horsehair.

## Technical notes

- Pictures of my own, fourteen: `ff_mahog`, `ff_satin`, `ff_walnut` (4 by 2 ft, grain across), `ff_anne` (2.5 ft), `ff_moq` with `ff_moq_n`, `ff_broc` (2 ft), `ff_adam`, `ff_cret` (1.5 ft), `ff_ring`, `ff_acan` (1 ft), `ff_hair` (.5 ft), `ff_open` (lace, net, cane and gallery), `ff_bed_n` (relief of the damask cover and of the down quilt). `ff_spread_n.png` is only there for rooms that were lit before 24 December, 07:00, and can go once they are lit again; `ff_quilt_n.png` stays for the decorated staterooms (`furn_period1.py`).
- Shared with others: `oak.jpg`, `c_marble.jpg`, `c_linen.jpg`, `s_leather.jpg`, `sf_band_n.png`, `r_clock.jpg`, `lb_fringe.png`.
- All patterns are drawn by the program. No photograph is used in a picture.
- A wardrobe with one door opens to the other side when it is placed with `mirror=True`.
- Every piece used often has a plain version for the distance (20 to 110 triangles). It keeps the outline of the full piece: open bed ends, lee-boards, arms, legs, three-part glasses. The cloth keeps its true size and place, so the pattern does not jump when you walk up to it.

## Links

[SB]: <https://archive.org/details/the_shipbuilder_special_numbers_images_201909> *The Shipbuilder*, special number, June 1911
[A37]: <https://commons.wikimedia.org/wiki/File:Titanic%27s_cabin_A-37.png>
[B51]: <https://commons.wikimedia.org/wiki/File:B-51.jpg>
[H1728]: <https://commons.wikimedia.org/wiki/File:B-58.jpg>
[H1724]: <https://commons.wikimedia.org/wiki/File:B-57_Titanic_suite.jpg>
[H1588]: <https://collections.nationalmuseumsni.org/object-hoyfm-hw-h1588>
[C76]: <https://commons.wikimedia.org/wiki/File:Olympic_C-76.jpg>
[PL]: <https://www.purserslocker.co.uk/blogs/news/white-star-line-rms-olympic-titanic-era-blankets-as-used-onboard-c-1911>
[HC-1912]: <https://resolver.kb.nl/resolve?urn=MMKB04:000138687:mpeg21:a0061>
[RO-C64]: <https://web.archive.org/web/20131031045239/http://rmsolympic.org/c64.html>
[RO-C82]: <https://web.archive.org/web/20130610070028/http://www.rmsolympic.org/c82.html>
[RO-C86]: <https://web.archive.org/web/20131031031312/http://rmsolympic.org/c86.html>
[TTSM2]: <https://web.archive.org/web/20080721004559/http://titanic-theshipmagnificent.com/synopsis/chapter25-02/>
[TTSM3]: <https://web.archive.org/web/20080721191407/http://titanic-theshipmagnificent.com/synopsis/chapter26-03/>
[TTSM6]: <https://web.archive.org/web/20080720053859/http://titanic-theshipmagnificent.com/synopsis/chapter30-06/>
[MARS3]: <https://web.archive.org/web/20100708001151/http://marconigraph.com:80/titanic/cameron/cameron3.html>
[STEPH05]: <https://web.archive.org/web/20100615153237/http://marconigraph.com:80/titanic/dive/mgy_05observations.html>
[WPF]: <https://en.wikipedia.org/wiki/First-class_facilities_of_the_Titanic>
