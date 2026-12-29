# The twelve staterooms of H. P. Mutters & Zoon, The Hague (sets `em qa l6 od do ds`)

Six designs, two rooms of each: Empire B-64, C-67. Queen Anne B-60, C-65. Louis XVI B-58, C-63. Old Dutch B-59, C-72. Modern Dutch in light oak B-57, C-70. Modern Dutch in grey sycamore B-63, C-74. Modules: `furn_period1.py`, `styles_period1.py`, `tex_period1.py`. Cards: `cards_period1.json`.

Grades: **P** paper or photograph of Titanic's own room, **O** taken from Olympic, **L** researchers agree but no paper of 1912 says so, **G** our guess. The six rooms on B Deck are photographed. **No photograph of the six on C Deck is known to us**: they are drawn after their twins, and which room is the twin is L.

## Sources

| Code | What | Where |
|---|---|---|
| H1724 to H1732 | Harland & Wolff photographs, March 1912: B-57 (H1724), B-59 (H1725, H1732), B-60 (H1726), B-58 (H1728), B-64 (H1729) | https://collections.nationalmuseumsni.org/object-hoyfm-hw-h1724 and so on; large copies on Wikimedia Commons |
| B63 | Photograph of B-63, March 1912 | https://commons.wikimedia.org/wiki/File:Titanic_B-63_stateroom.png |
| DNC-1 | The makers describe woods, wall cloth and fittings of all six kinds, De Nieuwe Courant, 25 November 1910 | https://resolver.kb.nl/resolve?urn=MMKB15:000787096:mpeg21:a00077 |
| HC-1912 | The same firm in the Haagsche Courant, April 1912: silks purple, green or golden yellow; Utrecht velvet | https://resolver.kb.nl/resolve?urn=MMKB04:000138687:mpeg21:a0061 |
| H1586 | Olympic, "C-64": the modern Dutch room the same firm made for her | https://commons.wikimedia.org/wiki/File:Olympic_C-64.jpg |
| List | Which room had which style: specialists' posts, put together in `MATERIALS-FIRST.md` 3.0 | there |

## How the cloth was drawn

1. The photograph was straightened, so that a wall or a floor lies flat, and measured against something of known size: the door, the bed, a table in the same plane.
2. Where a cloth repeats often enough, all repeats were laid over each other and averaged. Grain and scratches cancel out, the pattern stays. That gave the wall silks of B-58 and B-60, the wall velvet of B-59 and the carpets of B-57 to B-60 (`tex/p1_src_*.png`).
3. The other cloths were drawn line by line over the enlargement.
4. Threads and tufts are made at real size: a damask is one silk woven two ways, so figure and ground differ in shine more than in colour and change places as you walk past. A cut pile has one colour to a tuft.

## Cloth and carpet

| Room | What | Repeat (inches) | Drawing | Colour |
|---|---|---|---|---|
| B-64 | Wall silk and bed curtains: slanting lattice of laurel | diamond 5.0 x 5.1 | P | G crimson, after Olympic's matching room sold in 1935 |
| B-64 | Sofa, chairs: velvet with a net of six-sided cells, a pale disc of eight lobes in each | 7.1 x 8.2 | P | G |
| B-64 | Carpet: pale, flower of eight petals, a small one halfway | 16.8 | P | G |
| B-60, C-65 | Wall damask: palmettes, acanthus, scale ground | 24 x 26.9 | P | P for the range of three colours, G for gold here and purple there |
| B-60 | Sofa, chairs: pressed velvet of curling leaves with fine ribs | 10 x 12 | P | G |
| B-60 | Carpet: pale with a darker fret of small crosses | 3 | P | G |
| B-58, C-63 | Wall silk: ovals with a bunch of flowers, wreath and beads, rows turned about | 6 x 16 | P | G straw gold |
| B-58 | Sofa, chairs: ribbon trellis with two sprigs, light and dark change places on the front border | 3.4 x 4.6 | P | G |
| B-58 | White cushion: lattice of laurel with roses | 5.2 | P | G |
| B-58 | Carpet: small diamond of leaf sprays | 1.75 | P | G |
| B-59, C-72 | Walls: Utrecht velvet, dense flowers and leaves | 27 x 20.3 | P, stuff P | G olive on tobacco |
| B-59 | Tub chair, sofa: flower baskets in thin scrolls, double braid | 11 x 13 | P | G |
| B-59 | Carpet: pointed ovals of leaves tied with bands, a spray in each | 8 to 9 | P | G |
| B-59 | Bed curtains: plain plush with galloon | none | P | G |
| B-57, C-70 | Walls: plain velvet, interlaced braid with square knots | braid | P | braid P (old gold), velvet G dark green |
| B-57 | Chairs, sofa: dark velvet with six-sided cells, a ring of petals in each | 1.7 x 1.96 | P | G |
| B-57 | White cushion: pairs of sprigs on a fine lattice | 2.9 x 2.6 | P | G |
| B-57 | Carpet: small flowers of four light petals, dark eyes between | 1.5 | P | G |
| B-63, C-74 | Walls: plain velvet with braid | none | P | G blue grey |
| B-63 | Seats: pale with a tiny sprig; cushion: white lattice, dark squares | 1.5 x 1.7; 1.2 | P | G |

## Wood, paint, light

| Item | Grade |
|---|---|
| Dark mahogany with brass, grey lacquer (em); polished mahogany with rosewood (qa); cream lacquer, satin mahogany (l6); fumed oak, high wainscot (od); light oak with green ash (do); grey sycamore with rosewood and satinwood (ds) | P, the makers' words |
| Lion masks, fluted pilasters, beams and four-post bed of B-59; griffins over the door of B-64; ceilings of B-58, B-60, B-64 | P, photographs |
| White enamelled bedsteads with brass in B-58 | P for white, G for enamel |
| Cut-glass bowls with a pine cone on the ceiling | P in B-58 and B-64, G elsewhere |
| Leaded windows in oak frames and the couch with one high end in the modern Dutch rooms | O, H1586. Colours of the glass G |
| Upright slats in the lowest panel of the doors of B-57, B-58, B-59 to the passage (`door_do_e`, `door_l6_e`, `door_od_e`) | P on the room side, G on the passage side |
| Larger tables, desks and chests the plan asks for but no photograph shows | G, in the forms of the same room |

## What we know to be different

- H1724 and H1725 show the door of the wardrobe room in the wall of the great bed, right beside the lobby. The plan has it round the corner, and so has the model.
- In B-57, B-59 and B-63 table and armchair stand where the photographs show them. Elsewhere they stand where the plan has them.
- H1586 is filed as Olympic's C-64. Titanic's own C-64 was Adam according to every list; both can be true, the numbers of the two ships differ.
- One forum post says embossed linoleum paper for the walls. The makers say velvet and silk. We follow the makers.
