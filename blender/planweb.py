#!/usr/bin/env python3
"""The deck plans for the page: reads plans/<deck>.json with plans/edits/<deck>.json on top, names every room, and writes web_next/public/plan.json.
Run it again whenever a plan, an edit, a cabin number or a room claim changes:   python3 planweb.py        (plain Python 3, under two seconds)
All wording lives in planweb_names.txt. Any kind without a name there is printed at the end.

plan.json: points are [y, x] of the ship in tenths of a foot (bow to the right, port at the top), each after the first as a step from the one before.
  kinds [[code, class, star, name, short names, line, search words]]      class: f s t first second third, c crew, m machinery, o stores, p passage
  decks [{id, name, z, hull: [rings], ghost: [rings], note, rooms: [{i id, k kind, p ring, h holes, n name, s short, c class, l line, w words, a space, z deck section, u 1 for a thing drawn with a fine line and not a wall, g [x, y, degrees to port, degrees up, feet above the deck] where to arrive}], doors: [first room, second room, y, x, degrees, width], stairs: [y0, y1, x0, x1, way, steps], art: [[style, smallest scale, points]]}]
  org {space: [x, y, z, degrees]}      where the rooms with a frame of their own stand in the ship, until SPACES says so itself"""
import json, math, os, re, sys, glob, time
from bisect import bisect_right

HERE = os.path.dirname(os.path.abspath(__file__)); PLANS = HERE + '/plans/'; OUT = HERE + '/../web_next/public/plan.json'
DECKS = [  # id, builders' name, name on its own, floor below the Boat Deck, note while there is no edits file for it
    ('BOAT', 'Boat Deck', 'Boat Deck', 0, 'The officers’ rooms and the Marconi rooms are drawn as on the builders’ plan of 1911. Titanic’s were arranged differently.'),
    ('A', 'A Deck', 'Promenade Deck', 9.5, 'Drawn from the builders’ plan of 1911. Titanic had two more staterooms aft, A-36 and A-37.'),
    ('B', 'B Deck', 'Bridge Deck', 18.5, 'Drawn from the builders’ plan of 1911. Titanic had many more staterooms here, two private promenades and the Café Parisien.'),
    ('C', 'C Deck', 'Shelter Deck', 27.5, 'Drawn from the builders’ plan of 1911. Titanic had staterooms C-40 to C-46 where the plan has a cloak room.'),
    ('D', 'D Deck', 'Saloon Deck', 38, 'Drawn from the builders’ plan of 1911. On Titanic the reception room ran further forward, past the lifts.'),
    ('E', 'E Deck', 'Upper Deck', 47, ''),
    ('F', 'F Deck', 'Middle Deck', 55.5, 'Drawn from the builders’ plan of 1911. Titanic’s Turkish baths were arranged differently.'),
    ('G', 'G Deck', 'Lower Deck', 63.5, 'Drawn from the builders’ plan of 1911. On Titanic the open berths forward were divided into cabins.'),
    ('O', 'Orlop', 'Orlop Deck', 71, ''),
    ('T', 'Tank top', 'Tank top', 79, '')]
DEPTH = {d[0]: d[3] for d in DECKS}

# ---------- the ship's outline at each deck: y, half breadth, read off the builders' plates
LINES = dict(
 C='-577.5,0 -576.5,15.8 -574.5,18.8 -573.5,19.4 -572.5,20.7 -571.5,21.2 -568.5,23.6 -563.5,26.2 -557.5,28.6 -552.5,30.2 -544.5,32.3 -537.5,33.8 -527.5,35.6 -518.5,37 -495.5,39.9 -476.5,41.7 -448.5,43.1 -438.5,43.8 -378.5,45.6 -363.5,46.5 -350.5,46.7 -131.5,47.2 6.5,47.1 35.5,46.9 76.5,46.2 114.5,44.6 138.5,42.9 154.5,42.2 165.5,40.7 180.5,39.4 191.5,39.1 200.5,38.4 215.5,36.5 229.5,34.3 248.5,30.2 254.5,28.5 270.5,22.6 283.5,16.6 297.5,8.9 306.5,3.1 309.5,2.1 310.5,0',
 D='-572,0 -571,9.6 -570,10.5 -569,12.6 -568,12.9 -566,17.1 -565,18.8 -564,19.9 -561,22.9 -558,24.9 -557,25.1 -554,26.8 -549,28.8 -539,31.7 -526,34.4 -504,37.9 -477,40.1 -449,41.9 -412,43.8 -386,44.9 -339,46.1 -291,47 -226,47.5 -159,47.3 -77,47.1 14,46.9 33,46.7 75,45.6 100,44.7 127,43.3 147,41.8 173,39 201,35.2 218,32 234,28.2 251,23.5 263,19.8 270,17.4 296,6.8 305,2.6 308,1.8 309,0',
 E='-545.5,0 -544.5,4.5 -541.5,6.5 -538.5,9.8 -535.5,12.8 -532.5,15.1 -522.5,22.2 -519.5,24.1 -516.5,25.5 -510.5,27.5 -485.5,33.1 -468.5,36.4 -458.5,37.9 -433.5,40.5 -412.5,42.1 -390.5,43.5 -362.5,44.6 -349.5,45.3 -272.5,46.7 -174.5,46.8 9.5,46.5 61.5,45.8 93.5,45 117.5,44.4 131.5,43.9 141.5,41.7 145.5,40.9 174.5,37.2 193.5,34.1 206.5,31.5 234.5,24.8 275.5,11.9 301.5,3.2 303.5,2.9 306.5,2.4 307.5,0',
 F='-545.5,0 -544.5,1.1 -539.5,2.5 -527.5,8.8 -524.5,10.6 -516.5,16 -505.5,22.7 -501.5,24.6 -487.5,28.3 -470.5,32.1 -460.5,33.7 -435.5,38.3 -424.5,40 -389.5,43.8 -355.5,45.6 -277.5,47.2 -193.5,47.5 -137.5,47.4 -93.5,46.9 -22.5,46.8 32.5,46.2 64.5,45.5 101.5,44 128.5,42.3 150.5,39.7 192.5,32.4 205.5,30.3 212.5,28.6 220.5,25.8 226.5,23.8 263.5,13.7 303.5,2.6 307.5,2 308.5,0',
 G='-543,0 -542,1.4 -538,2.1 -529,5.2 -520,9.8 -516,11.3 -508,13.7 -499,15.8 -478,22.3 -462,26.9 -443,31.6 -432,34.6 -426,36 -410,38.6 -384,41.9 -368,43.4 -347,44.8 -329,45.6 -293,46.7 -221,47.1 -93,47.3 10,46.9 41,46.2 68,45 88,43.9 119,41.4 136,39.6 174,33 195,28.9 208,26.2 239,19 276,9.7 305,2.1 308,1.8 309,0',
 O='-541,0 -540,2.9 -537,2.9 -533,3.4 -487,16.3 -449,26.3 -418,33.5 -386,38.6 -374,40.1 -357,41.8 -337,43.4 -314,44.7 -280,46.2 -222,47.1 -174,46.9 -113,46.9 6,46.1 50,45.2 70,44.3 89,43 108,41 125,38.6 153,33.7 170,30.5 229,18.3 303,2.1 307,2 308,0',
 T='-531,0 -530,1.4 -524,1.9 -514,3.7 -504,4.7 -495,6.4 -492,7.2 -484,10.1 -478,12 -451,18.2 -446,19.6 -436,23 -430,24.4 -421,25.8 -399,28.6 -374,32.6 -359,34.8 -341,37.2 -315,40.3 -287,43.2 -262,45.2 -216,47.2 -190,47.8 -168,48.1 -87,48.2 -28,48 3,47.4 31,46.3 53,45.1 65,44.1 89,41.7 111,38.6 121,38.2 126,37.8 162,31.6 177,28 213,20.5 225,17 229,16 292,3.5 301,2.1 302,0')
LINES = {d: [tuple(map(float, q.split(','))) for q in s.split()] for d, s in LINES.items()}
def fair(L):
    """the same line drawn with a batten: a point every foot, evened out along the side and left full at the two ends, then only the points that matter"""
    y0, y1 = L[0][0], L[-1][0]; Y = [a for a, _ in L]
    def raw(y):
        i = min(max(bisect_right(Y, y) - 1, 0), len(L) - 2); (a, p), (b, q) = L[i], L[i + 1]; t = (y - a) / (b - a); return q * math.sqrt(t) if i == 0 else p * math.sqrt(1 - t) if i == len(L) - 2 else p + (q - p) * t
    n = int(y1 - y0); V = [raw(y0 + (y1 - y0) * i / n) for i in range(n + 1)]; W = []
    for i in range(n + 1):
        k = min(9, .28 * min(i, n - i)); m = int(2.5 * k)
        if m < 1: W.append(V[i]); continue
        g = [math.exp(-.5 * (j / k) ** 2) for j in range(-m, m + 1)]; W.append(sum(a * V[i + j] for a, j in zip(g, range(-m, m + 1))) / sum(g))
    P = [(y0 + (y1 - y0) * i / n, b) for i, b in enumerate(W)]; P[1:1] = [(y0 + e, raw(y0 + e)) for e in (.12, .45)]; P[-1:-1] = [(y1 - e, raw(y1 - e)) for e in (.45, .12)]
    keep = {0, len(P) - 1}; todo = [(0, len(P) - 1)]
    while todo:
        a, b = todo.pop(); (u, v), (x, z) = P[a], P[b]; l = math.hypot(x - u, z - v); w, i = max(((abs((x - u) * (P[j][1] - v) - (z - v) * (P[j][0] - u)) / l, j) for j in range(a + 1, b)), default=(0, 0))
        if w > .07: keep.add(i); todo += [(a, i), (i, b)]
    return [P[i] for i in sorted(keep)]
LINES = {d: fair(L) for d, L in LINES.items()}; FRAMES = {d: [y for y, _ in L] for d, L in LINES.items()}
def half(d, y):
    L = LINES[d]; i = bisect_right(FRAMES[d], y) - 1
    if i < 0 or i > len(L) - 2: return 0
    (a, p), (b, q) = L[i], L[i + 1]; return p + (q - p) * (y - a) / (b - a)
def shell(d, P, off=.75, reach=3.7):
    """rooms against the ship's side: the tracing left those walls in steps, so they are laid along the side again"""
    if d not in LINES: return P
    Q = []
    for x, y in P: b = half(d, y); on = (y < -300 or y > 60) and b > 5 and -7 < b - abs(x) < reach; Q.append((math.copysign(b - off, x) if on else x, y, on))
    out = []
    for i, (x, y, on) in enumerate(Q):
        out.append((x, y)); u, v, too = Q[(i + 1) % len(Q)]; n = int(abs(v - y) // 5)
        if on and too and x * u > 0 and n: out += [(math.copysign(half(d, y + (v - y) * j / (n + 1)) - off, x), y + (v - y) * j / (n + 1)) for j in range(1, n + 1)]
    return thin(out) if abs(abs(area(out)) - abs(area(P))) < .3 * abs(area(P)) else P
def thin(P, t=.09):
    i = 0
    while len(P) > 3 and i < len(P):
        a, b, c = P[i - 1], P[i], P[(i + 1) % len(P)]
        if abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / max(math.dist(a, c), 1e-6) < t: P.pop(i); i = max(i - 1, 0)
        else: i += 1
    return P
def curve(P, n=4):
    """a smooth line through these points"""
    Q = [P[0]] + list(P) + [P[-1]]; out = []
    for a, b, c, d in zip(Q, Q[1:], Q[2:], Q[3:]): out += [tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)) for t in (i / n for i in range(n))]
    return out + [P[-1]]
def ship_ring(d, y0=-999, y1=999):
    """the outline of deck d between two frames, as [x, y] points"""
    L = LINES[d]; M = [(y, b) for y, b in L if y0 < y < y1]
    if y0 > L[0][0]: M.insert(0, (y0, half(d, y0)))
    if y1 < L[-1][0]: M.append((y1, half(d, y1)))
    return [[b, y] for y, b in M] + [[-b, y] for y, b in reversed(M) if b]
def both(P): return [[x, y] for x, y in P] + [[-x, y] for x, y in reversed(P) if x]
BOATRING = both([(47, -359.3)] + curve([(47, 115.3), (40, 115.3), (33.8, 115.75), (28, 117.85), (22.7, 120.65), (16.4, 123.5), (13.2, 124.35), (10, 124.8)]) + [(0, 124.87)]); BOATRING = [[-32.7, -359.3], [-32.7, -374], [32.7, -374], [32.7, -359.3]] + BOATRING
ARING = both([(10.2, -425.5), (10.2, -398.6), (24.6, -398.6), (24.6, -386.5), (32.2, -386.5), (32.2, -380), (46.7, -380), (46.7, 125.3)])
BRING = both([(14, -430.2), (19.5, -419), (21.2, -415.2), (46.3, -415.2), (46.3, 134.7)])
STAIRHEAD = dict(fwd=(-12, 12, -21, 4.8), aft=(-12, 12, -257, -233))   # the two Grand Staircases are drawn whole, so the scraps the tracing found there go
GRAND = {'BOAT': ['fwd'], 'A': ['fwd', 'aft'], 'B': ['fwd', 'aft'], 'C': ['fwd', 'aft'], 'D': ['fwd']}
FIX = {('D', 10): ('F-CORR', 'F3', '26')}   # room, the wrong kind, the right one, its number: the plate has a three berth cabin here, D-26
HULL = dict(BOAT=[BOATRING], A=[ARING], B=[BRING, ship_ring('C', y1=-470.5), ship_ring('C', y0=191.6)], **{d: [ship_ring(d)] for d in 'CDEFGOT'})

# ---------- pieces the tracing left apart, and the tank top, where the boilers and engines broke the outlines up
JOIN = [('A', 'SMOKING'), ('D', 'GALLEY'), ('F', 'BAKERY'), ('G', 'COLDPOULTRY'), ('O', 'TURBINEUPPER'), ('O', 'STORE')]
MEND = {'T': dict(  # kinds redrawn from the plate: used only while the tracing still has the broken pieces and nobody has edited the deck
    gone='BOILERROOM1 BOILERROOM2 BOILERROOM3 BOILERROOM4 BOILERROOM5 BOILERROOM6 ENGINEROOM TURBINEROOM DYNAMOROOM CARGO FIREMENPASS TUNNEL VOID WTDOOR'.split(),
    add=[('BOILERROOM1', [(-45, -204.8), (45.4, -204.8), (45.4, -182.7), (-45, -182.7)]),
         ('BOILERROOM2', [(-45.7, -160.4), (7.5, -160.4), (7.5, -181.8), (12.9, -181.8), (12.9, -160.4), (46.1, -160.4), (46.1, -122.4), (-45.7, -122.4)]),
         ('BOILERROOM3', [(-45.9, -99.8), (-2, -99.8), (7.2, -99.8), (7.2, -121.8), (12.6, -121.8), (12.6, -108.8), (46, -108.8), (46, -61.8), (-45.9, -61.8)]),
         ('BOILERROOM4', [(-45.6, -42.6), (7, -42.6), (7, -61), (12.6, -61), (12.6, -42.6), (45.4, -42.6), (45.4, -5.4), (-45.6, -5.4)]),
         ('BOILERROOM5', [(-43.7, 16.6), (6.7, 16.6), (6.7, -4.6), (12.5, -4.6), (12.5, 16.6), (43.7, 16.6), (41.5, 53.7), (-41.5, 53.7)]),
         ('BOILERROOM6', [(-39.3, 71.2), (7, 71.2), (7, 54.6), (12.8, 54.6), (12.8, 71.4), (39.2, 71.4), (36.9, 92), (33.9, 107.6), (-33.9, 107.8), (-36.8, 92)]),
         ('ENGINEROOM', [(-43.4, -205.5), (-43.4, -260), (-41, -260), (-41, -273.2), (41.3, -273.2), (41.3, -260), (44, -260), (44, -205.5)]),
         ('TURBINEROOM', [(-37.8, -274.2), (-37.8, -298.7), (-34.2, -328), (-9.3, -328), (-7.9, -331.8), (9, -331.8), (10.9, -327.8), (35.4, -327.8), (39.9, -291), (39.9, -274.2)]),
         ('DYNAMOROOM', [(-19.5, -329), (-19.5, -340.3), (-13.7, -377.2), (-12.2, -396), (12.6, -396), (14.8, -383), (17.7, -361.8), (21.4, -339.3), (21.4, -328.9), (11, -328.9), (9.5, -332.5), (-7.9, -332.5), (-9.2, -329)]),
         ('VOID', [(13.5, -395.8), (21.7, -395.8), (21.7, -345.5), (20.7, -345.5), (16.5, -372.8)]), ('VOID', [(-13, -396), (-13.7, -384.7), (-18.8, -346.3), (-19.8, -346.3), (-19.8, -396)]),
         ('TUNNEL', [(-10.9, -397.2), (-4.4, -450.6), (5.9, -450.6), (12.6, -397.2)]), ('TUNNEL', [(-3.9, -451.8), (-1.1, -488.8), (3.1, -488.8), (5.8, -451.8)]),
         ('TUNNEL', [(-28.3, -397.2), (-11.6, -397.2), (-5.1, -450.6), (-15.2, -450.6), (-26.3, -408)]), ('TUNNEL', [(13.3, -397.2), (28.5, -397.2), (26.4, -409), (16.3, -450.6), (6.6, -450.6)]),
         ('VOID', [(-2.6, -509.9), (0, -527.9), (2.1, -527.9), (4.8, -509.9)]),
         ('FIREMENPASS', [(-3.6, 117.6), (5.2, 117.6), (5.2, 220.6), (-3.6, 220.6)]),
         ('WTDOOR', [(-1.5, 108.8), (8.3, 108.8), (8.3, 116.8), (-1.5, 116.8)]),
         ('CARGO', [(-37.9, 118.4), (-4.3, 118.4), (-4.3, 162.6), (-30.8, 162.6)]), ('CARGO', [(5.8, 118), (39.3, 117.8), (36.6, 135), (31.5, 162.4), (5.8, 162.4)]),
         ('CARGO', [(-28.4, 169.8), (-4.3, 169.8), (-4.3, 220.4), (-18, 220.4), (-25.3, 187.2)]), ('CARGO', [(5.9, 169.2), (29.3, 169.1), (19, 220.5), (5.9, 220.5)]),
         ('CARGO', [(-16.8, 221.3), (17, 221.2), (8.4, 267.5), (-7.7, 267.5), (-11.2, 250)]),
         ('COALBUNKER', [(13.4, -61.2), (46, -61.2), (45.7, -53.2), (13.4, -53.2)]), ('COALBUNKER', [(-45.6, -4.8), (-.6, -4.8), (-.6, 4.4), (-45.2, 4.4)]), ('COALBUNKER', [(-40.7, 62.8), (-.8, 62.8), (-.8, 70.6), (-39.6, 70.6)])])}

# ---------- which rooms belong to the places already built. A claim in plans/rooms/<id>.json or plans/old_rooms.json takes over from the line here
HOME = dict(boatdeck=[('BOAT', k) for k in 'BOATDECK WHEELHOUSE BRIDGE WINGCAB ROOFLOUNGE ROOFSMOKE COMPASS FUNNEL LIFEBOAT CUTTER COLLAPSIBLE'.split()] + [('B', 'FCSLE'), ('B', 'POOP'), ('C', 'WELLFWD'), ('C', 'WELLAFT')], stairs=[('BOAT', 'F-ENTBOAT'), ('A', 'F-ENTFWD'), ('B', 'F-ENTFWD'), ('C', 'F-GRANDFWD')], recep=[('D', 'F-RECEPTION')], saloon=[('D', 'F-SALOON')], gym=[('BOAT', 'GYMNASIUM')],
            lounge=[('A', 'LOUNGE')], palm=[('A', 'VERANDAH', 1)], baths=[('F', k, 1) for k in 'SWIMMING DRESSBOX COOLING TEMPERATE HOTROOM STEAMROOM SHAMPOO TB-CORR'.split()], boiler=[('T', 'BOILERROOM3')], b64=[('B', '64')], third=[('F', 'T4@')])
THIRD = (-4.7, -453.8)   # the third class cabin that was built, a four berth room on F Deck
STAND = {('BOAT', 'WHEELHOUSE'): (3.4, 97.4, 20), ('BOAT', 'BRIDGE'): (1.2, 111, 0), ('B', 'FCSLE'): (6, 214, 8), ('B', 'POOP'): (12, -485, 160), ('C', 'WELLFWD'): (25, 145, 20), ('C', 'WELLAFT'): (25, -440, 150)}   # x, y and the way to face (degrees to port of the bow) where a door is no guide
# ---------- shapes
def area(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2
def ccw(P): return P if area(P) > 0 else P[::-1]
def box(P): X = [p[0] for p in P]; Y = [p[1] for p in P]; return min(X), max(X), min(Y), max(Y)
def inside(x, y, P):
    c = False
    for (a, b), (d, e) in zip(P, P[1:] + P[:1]):
        if (b > y) != (e > y) and x < (d - a) * (y - b) / (e - b) + a: c = not c
    return c
def edge(x, y, r):
    """how far a point is from the walls of a room"""
    best = 1e9
    for P in [r['p']] + r['h']:
        for (a, b), (c, e) in zip(P, P[1:] + P[:1]): u, v = c - a, e - b; t = max(0, min(1, ((x - a) * u + (y - b) * v) / (u * u + v * v or 1))); best = min(best, math.hypot(x - a - t * u, y - b - t * v))
    return best
def tidy(P, jog=.62, cham=1.35):
    """what decks.py does to the same outlines: corners the tracing cut are put back, small steps go, walls a hair off true are squared"""
    P = [tuple(map(float, p)) for p in P]; P = [p for i, p in enumerate(P) if math.dist(p, P[i - 1]) > .02]
    def axis(a, b): dx, dy = abs(a[0] - b[0]), abs(a[1] - b[1]); return 'h' if dy <= .12 * dx else 'v' if dx <= .12 * dy else None
    for _ in range(80):
        n = len(P); done = True
        if n <= 4: break
        for i in range(n):
            a, b, c, d = P[i - 1], P[i], P[(i + 1) % n], P[(i + 2) % n]; l = math.dist(b, c); k0, k1, k2 = axis(a, b), axis(b, c), axis(c, d)
            if k1 is None and l < cham and k0 and k2 and k0 != k2: P[i] = (b[0], c[1]) if k0 == 'v' else (c[0], b[1]); P.pop((i + 1) % n); done = False; break
            if l < jog and k0 and k0 == k2:
                la, lc = math.dist(a, b), math.dist(c, d); j = 1 if k0 == 'h' else 0; m = (b[j] * la + c[j] * lc) / (la + lc); f = lambda p: (p[0], m) if j else (m, p[1])
                P[i - 1] = f(a); P[(i + 2) % n] = f(d); [P.pop(q) for q in sorted((i, (i + 1) % n), reverse=True)]; done = False; break
        if done: break
    n = len(P)
    for i in range(n):
        a, b = P[i], P[(i + 1) % n]; k = axis(a, b)
        if k == 'h' and 0 < abs(a[1] - b[1]) < .35: m = (a[1] + b[1]) / 2; P[i] = (a[0], m); P[(i + 1) % n] = (b[0], m)
        if k == 'v' and 0 < abs(a[0] - b[0]) < .35: m = (a[0] + b[0]) / 2; P[i] = (m, a[1]); P[(i + 1) % n] = (m, b[1])
    i = 0
    while len(P) > 3 and i < len(P):
        a, b, c = P[i - 1], P[i], P[(i + 1) % len(P)]; t = abs((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])) / max(math.dist(a, c), 1e-6)
        if t < .10 or math.dist(a, b) < .05: P.pop(i); i = max(i - 1, 0)
        else: i += 1
    return P
def splice(A, B, gap=1.5):
    """two rooms with a thin gap between them become one outline, across the longest stretch where they face each other"""
    A, B = ccw(list(map(tuple, A))), ccw(list(map(tuple, B))); best = None
    for i, a in enumerate(A):
        b = A[(i + 1) % len(A)]; l = math.dist(a, b)
        if l < 1: continue
        t = ((b[0] - a[0]) / l, (b[1] - a[1]) / l)
        for j, c in enumerate(B):
            d = B[(j + 1) % len(B)]; m = math.dist(c, d)
            if m < 1 or (t[0] * (d[0] - c[0]) + t[1] * (d[1] - c[1])) / m > -.97: continue
            k = (c[0] - a[0]) * t[1] - (c[1] - a[1]) * t[0]; s = sorted((p[0] - a[0]) * t[0] + (p[1] - a[1]) * t[1] for p in (c, d)); lo, hi = max(0, s[0]), min(l, s[1])
            if -.3 < k < gap and hi - lo > 1 and (best is None or hi - lo > best[0]): best = (hi - lo, i, j, t, lo, hi, k)
    if not best: return None
    _, i, j, t, lo, hi, k = best; a = A[i]; at = lambda s, o=0: (a[0] + t[0] * s + t[1] * o, a[1] + t[1] * s - t[0] * o); n, m = len(A), len(B)
    return A[:i + 1] + [at(lo), at(lo, k)] + [B[(j + 1 + q) % m] for q in range(m)] + [at(hi, k), at(hi)] + A[i + 1:]
def flat(P):
    """[x, y] feet to a run of whole tenths, y first, each point as a step from the last"""
    out = []; u = v = 0
    for x, y in P:
        a, b = round(y * 10), round(x * 10)
        if out and (a, b) == (u, v): continue
        out += [a - u, b - v]; u, v = a, b
    return out

# ---------- names
class Names:
    def __init__(s, path):
        s.kind = {}; s.place = []; s.person = {}; s.used = set()
        for n, l in enumerate(open(path, encoding='utf-8'), 1):
            l = l.strip()
            if not l or l[0] == '#': continue
            f = [q.strip() for q in l.split('|')]
            if l[0] == '=': s.person.update({c: f[1] for c in f[0][1:].split()}); continue
            f += [''] * (6 - len(f))
            if l[0] == '@': d, k, a, b, *c = f[0][1:].split(); s.place.append(dict(line=n, deck=None if d == '*' else d.split(','), kind=k, y=(float(b), float(c[0])) if a == 'y' else None, at=None if a == 'y' else (float(a), float(b)), f=f[1:])); continue
            s.kind[f[0]] = f[1:]
    def at(s, d, r):
        """the special name for this room, if the list has one"""
        for q in s.place:
            if (q['deck'] and d not in q['deck']) or q['kind'] != r['k']: continue
            if q['y'] and q['y'][0] <= r['c'][1] < q['y'][1] or q['at'] and inside(*q['at'], r['p']): s.used.add(q['line']); return q['f']
OWNER = [('F-', 'f'), ('S-', 's'), ('T-', 't'), ('MV-', 'f'), ('F1', 'f'), ('F2', 'f'), ('F3', 'f'), ('F4', 'f'), ('S2', 's'), ('S3', 's'), ('S4', 's'), ('T2', 't'), ('T4', 't'), ('T6', 't'), ('T8', 't'), ('T10', 't'), ('T16', 't'), ('CREWCORR', 'c'), ('SCOTLAND', 'c'), ('E-', 'c'), ('OFF', 'c'), ('LINENCORR', 'c'), ('STOREPASS', 'c'), ('GALLEYPASS', 'c')]
def owner(k, table):
    for a, c in OWNER:
        if k.startswith(a): return c
    c = table.get(k, ['?'])[0]; return c if c in 'fstc' else None
PLAIN = re.compile(r'^(Bathroom|Fan|Air trunk|Ventilation shaft|Locker|First class lift|Service room|Lobby.*|Bathroom lobby.*|Shelves or trunk.*|First class passages.*|Passage to .*|Light and air shaft|Private water closet|Pipe and air trunk|Space at .*)$')
def given(r, name, table):
    """a name written by whoever edited the plan: returns name, line"""
    m = re.match(r'^Stateroom ([A-G]-\d+)(?:, (.*))?$', name)
    if m: return None, ('An inside room, with no window of its own.' if m[2] and 'inside' in m[2] else '')
    if PLAIN.match(name) and r['k'] in table: return None, ''
    return name.replace("'", '’').replace('athroom', 'ath room'), ''

# ---------- drawing that is not a room: boats, funnels, boilers, stairs. Style 0 a thin line, 1 a closed shape laid on the floor, 2 a closed shape left empty, 3 like 1 but the name of the room may stand on it
def oval(cx, cy, rx, ry, n=20): return [(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
def oblong(x0, x1, y0, y1, r=0):
    if not r: return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    q = [(cx + r * math.cos(a), cy + r * math.sin(a)) for cx, cy, s in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)) for a in (math.radians(s + t) for t in (0, 45, 90))]; return q
def boat(x, y, l=30, w=9.1, n=9): T = [math.sin(math.pi / 2 * i / n) for i in range(-n, n + 1)]; return [(x + q * w / 2 * (1 - abs(t) ** 2.3), y + q * t * l / 2) for q in (1, -1) for t in T[:-1]]
def flight(y0, y1, w0, w1, n, bow=1.4, x=0): return [[(x + w * (i / 6 - 1), y - s * bow * t * (1 - (i / 6 - 1) ** 2)) for i in range(13)] for t, y, w, s in ((q / n, y0 + (y1 - y0) * q / n, w0 + (w1 - w0) * (q / n) ** 1.4, 1 if y1 < y0 else -1) for q in range(n + 1))]
def grand(y, side, foot, top=True):
    """one floor of a Grand Staircase: the middle flight widening to its foot, and a flight up each side. y is the edge of the half landing, side the far end of the side flights"""
    A = [(0, 1.6, t) for t in flight(y, foot, 4.6, 8.8, 7)]; n = 6
    for s in (-1, 1):
        A += [(0, 1.6, [(s * 4.9, y + (side - y) * i / n), (s * 9.9, y + (side - y) * i / n)]) for i in range(n + 1)]
        A += [(0, .8, [(s * 9.9, side), (s * 9.9, foot + 4.4), (s * 9.2, foot + 1), (s * 8.6, foot)]), (0, .8, [(s * 4.9, side), (s * 4.9, y - .6), (s * 6, foot + 5.6), (s * 8.4, foot + .5)])]
    return A
FUNNELS = [66, -54, -172, -288]
BOATS = [75, 39.9, -.5, -32.5, -233.7, -267.5, -303, -341]   # where the model has them, bow to stern: odd numbers to starboard, even to port
ROOF = [(-9.65, -162.9), (-28.7, -162.9), (-28.7, -151.9), (-32.1, -148.3), (-32.1, -137.9), (-28.7, -134.5), (-28.7, -129.3), (-32.2, -126.2), (-32.2, -115.9), (-28.6, -111.9), (-28.6, -97.2)] + curve([(-28.6, -97.2), (-31, -93), (-32, -88.2), (-31, -83.4), (-28.5, -79.2)]) + [
        (-28.5, -59.4), (-9.65, -59.4), (-9.65, -75.8), (16.6, -75.8), (16.6, -101.5), (28.6, -101.5), (28.6, -111.9), (32.6, -115.3), (32.6, -125.2), (28.7, -129.2), (28.7, -133.7), (32.6, -136.9), (32.6, -147.7), (28.8, -151.3), (28.8, -162.9), (10.9, -162.9), (10.9, -147.1), (-9.65, -147.1)]
FRONT = curve([(-14, 103.2), (-11.6, 104.8), (-6.4, 106.4), (.2, 107.2), (7, 106.4), (12, 104.8), (14.4, 103.2)], 3)   # the curved front of the wheelhouse
HOUSE = [(14.4, 98.7), (11, 98.7), (11, 95), (14.4, 95), (14.4, 88.9), (-14, 88.9), (-14, 95), (-10.9, 95), (-10.9, 98.7), (-14, 98.7)]
def extra(d):
    """places the tracing could not see, as (kind, outline, more): the two decks at bow and stern, and on the Boat Deck the roofs, the bridge, the funnels and the boats"""
    if d == 'B': return [('FCSLE', ship_ring('C', y0=192.2), {}), ('POOP', ship_ring('C', y1=-471), {})]
    if d != 'BOAT': return []
    L = [('ROOFLOUNGE', ROOF, dict(g=[24, -96, 125, 0, 3.1])), ('ROOFSMOKE', oblong(-28.1, 29.1, -329, -262.9, 1.6), dict(g=[21, -323, 25, 0, 3.1])), ('COMPASS', oblong(-5, 5, -118.6, -108.6), dict(g=[14, -100, 145, 12, 3.1])),
         ('WHEELHOUSE', FRONT + HOUSE, dict(g=[1.4, 91.2, 6])), ('BRIDGE', FRONT + [(14.4, 126.2), (-13.8, 126.2)], dict(g=[1.2, 111, 0]))]
    L += [('WINGCAB', oblong(min(a, b), max(a, b), 108.4, 115.5), dict(n='Bridge wing cab, ' + ('starboard' if s > 0 else 'port'), g=[s * 38, 106, -s * 30])) for s in (1, -1) for a, b in [(s * 40, s * 47.6)]]
    L += [('FUNNEL', oval(.3, y, 9.5, 12.25, 28), dict(u=1, n=n + ' funnel', s=n + ' funnel', l=l, g=[33, y - 25, 52, 36])) for y, n, l in zip(FUNNELS, ('First', 'Second', 'Third', 'Fourth'), ('It took the smoke of boiler rooms 5 and 6.', 'It took the smoke of boiler rooms 3 and 4.', 'It took the smoke of boiler rooms 1 and 2.', 'It took no smoke from the boilers. It aired the turbine room, and the galley chimney was built into it.'))]
    for i, y in enumerate(BOATS):
        for s in (1, -1):
            n = 2 * i + (1 if s > 0 else 2); more = dict(u=1, n=f'Lifeboat No. {n}', s=f'Lifeboat {n}/No. {n}', w=f'boat {n}')
            L.append(('LIFEBOAT', boat(s * 41.2, y), dict(more, g=[s * 32.4, y - 7, -s * 52])) if i else ('CUTTER', boat(s * 50.9, y, 25.2, 7.2), dict(more, g=[s * 31.4, 66, -s * 65])))
    return L + [('COLLAPSIBLE', boat(s * 36.2, 73, 27.4, 8), dict(u=1, n='Collapsible boat ' + c, s=f'Collapsible {c}/{c}', w='lifeboat ' + c, g=[s * 29, 62, -s * 35])) for s, c in ((1, 'C'), (-1, 'D'))]
def art(d):
    A = []
    if d == 'BOAT':
        ring = lambda P: (0, 2.6, P + P[:1])
        for y in FUNNELS: A += [ring(oval(.3, y, 8.3, 11, 28))]
        for y in BOATS[1:]: A += [ring(boat(s * 41.2, y, 27.6, 7.7)) for s in (1, -1)]
        A += [ring(boat(s * 50.9, BOATS[0], 23, 6)) for s in (1, -1)] + [ring(boat(s * 36.2, 73, 24.6, 5.6)) for s in (1, -1)]
        A += [(0, 1.6, [(-40, 109.9), (-21.6, 109.9), (-21.6, 96.2)]), (0, 1.6, [(40.6, 109.9), (22.8, 109.9), (22.8, 96.2)]), (0, 3.4, oval(-.5, 122.2, 1.3, 1.3, 12))] + [(2, 3.4, oval(x, 121.6, .75, .75, 10)) for x in (-11.4, -7.7, -3.6, 8.2, 11.6)]
        for s in (1, -1): A += [(0, 2, [(s * 9.9, 3.2)] + curve([(s * 9.9, -14.6), (s * 7.2, -19), (s * 3.4, -21.2), (0, -21.8)]))]
    if d in ('BOAT', 'A', 'B', 'C', 'D'): A += grand(-2.8, 3.2, -12.4)
    if d in 'ABC': A += grand(-240.2, -234.2, -250.2)
    if d == 'T':
        for y0, y1, xs in ((-151.7, -131.4, 0), (-90, -69.9, 0), (-33.8, -13.6, 0), (25, 45.1, 0), (79.2, 99.4, 6), (-202, -190.5, 1)):
            for x in ((-26.3, -8, 9.5, 27.4) if xs == 6 else (-34.9, -17, .7, 18.2, 35.2)):
                A += [(3, .9, oblong(x - 7.9, x + 7.9, y0, y1, 1.1))] + [(0, 2.6, [(x - 7.9, y), (x + 7.9, y)]) for y in ((y0 + 1.6, y1 - 1.6) if xs != 1 else (y1 - 1.6,))] + [(0, 6, oval(x + q, y0 + .8 if e else y1 - .8, 1.6, .55, 10)) for q in (-4.6, 0, 4.6) for e in ((0, 1) if xs != 1 else (0,))]
        for x in (-16.6, 17.2):   # the reciprocating engines: low, high, intermediate, low pressure cylinders
            A += [(1, .9, oblong(x - 7.4, x + 7.4, -269.6, -210.4, 1.2))] + [(0, 2, oval(x, y, r, r)) for y, r in ((-218.6, 4.9), (-232.6, 2.9), (-245.4, 3.9), (-260, 4.9))]
        A += [(1, .9, [(-5.5, -325), (-3, -318), (-3, -312), (-9.5, -308), (-12.6, -299), (-12.6, -286), (-6, -278.4), (8, -278.4), (14.4, -286), (14.4, -299), (11.4, -308), (4.8, -312), (4.8, -318), (7.2, -325)]), (0, 2, oval(.9, -292.5, 8.6, 9)), (0, 2.6, [(.9, -278.4), (.9, -325)]), (1, .9, oblong(-31, -17.8, -322, -303.2, 1.4)), (1, .9, oblong(19.9, 32.7, -322, -303.2, 1.4))]
        for x in (-8.4, 9): A += [(1, 1.4, oblong(x - 3.6, x + 3.6, y, y + 19.6, 1.2)) for y in (-387, -360)] + [(0, 3, oval(x, y, 2.6, 2.6)) for y in (-371.5, -344.5)]
        A += [(0, .5, [(s * 17, -269.6), (s * 20.4, -514)]) for s in (-1, 1)] + [(0, .5, [(.9, -325), (.9, -531)])]
        for x, y, r in ((-20.4, -516, 11.6), (20.4, -516, 11.6), (.9, -534.5, 8.2)): A += [(1, .5, oval(x, y + .4, r * .16, 1.9, 12))] + [(1, .5, [(x + s * r * a, y + b) for a, b in ((.14, .9), (.5, 1.5), (.9, 1.1), (1, 0), (.9, -1), (.5, -1.2), (.14, -.7))]) for s in (-1, 1)]
    return A

def deck(d, N):
    J = json.load(open(PLANS + d + '.json')); f = PLANS + 'edits/' + d + '.json'; E = json.load(open(f)) if os.path.exists(f) else {}; gone = set(E.get('remove', [])); drop = {tuple(sorted(q)) for q in E.get('drop_doors', [])}
    R = [r for r in J['rooms'] if r['id'] not in gone] + E.get('add', []); doors = [q for q in J['doors'] if q['a'] not in gone and q['b'] not in gone and tuple(sorted((q['a'], q['b']))) not in drop] + E.get('doors', [])
    cab = {**{k: v for k, v in CAB.get(d, {}).items()}, **E.get('cabins', {})}; said = E.get('names', {}); rooms = []; same = {}
    mend = MEND.get(d) if not E else None
    heads = [STAIRHEAD[q] for q in GRAND.get(d, [])]; head = lambda P: any(a < (x0 + x1) / 2 < b and c < (y0 + y1) / 2 < e for x0, x1, y0, y1 in [box(P)] for a, b, c, e in heads)
    more = [(k, P, {}) for k, P in (mend['add'] if mend else [])] + [q for q in extra(d) if not any(r['k'] == q[0] for r in E.get('add', []))]; over = {q[0] for q in more} if d == 'BOAT' else set(); roofs = [q[1] for q in more if q[0].startswith('ROOF')]
    for r in R:
        if mend and r['k'] in mend['gone'] or r['k'] in over or r['k'] == 'STAIRWELL' and head(r['p']): continue
        P = tidy(r['p']); k = r['k']
        if d == 'BOAT' and k == 'BOATDECK': P = BOATRING
        if len(P) < 3 or abs(area(P)) < 2: continue
        if (d, r['id']) in FIX and FIX[d, r['id']][0] == k: _, k, n = FIX[d, r['id']]; cab[str(r['id'])] = dict(n=n)
        H = [h for h in (tidy(h, .5, .9) for h in r.get('holes') or []) if len(h) > 2 and abs(area(h)) > 5 and not head(h) and not (k == 'BOATDECK' and abs(sum(box(h)[:2])) > 68)]   # on the Boat Deck the plate's lifeboats came out as holes; H = [h for h in H if not any(inside((b[0] + b[1]) / 2, (b[2] + b[3]) / 2, q) for b in [box(h)] for q in roofs)]
        rooms.append(dict(id=r['id'], k=k, p=ccw(shell(d, P)), h=H, n=r.get('n') or ''))
    rooms += [dict(id=9000 + i, k=k, p=ccw([tuple(p) for p in P]), h=[], n='', more=m) for i, (k, P, m) in enumerate(more)]
    for dk, k in JOIN:
        L = sorted((r for r in rooms if r['k'] == k), key=lambda r: -abs(area(r['p']))) if dk == d else []
        while len(L) > 1:
            for b in L[1:]:
                P = splice(L[0]['p'], b['p'])
                if P: L[0]['p'] = ccw(tidy(P, .5, .3)); L[0]['h'] += b['h']; same[b['id']] = L[0]['id']; rooms.remove(b); L.remove(b); break
            else: L.pop(0)
    for r in rooms: r['a'] = abs(area(r['p'])); r['b'] = box(r['p']); s = area(r['p']) * 6 or 1; Q = list(zip(r['p'], r['p'][1:] + r['p'][:1])); r['c'] = (sum((a[0] + b[0]) * (a[0] * b[1] - b[0] * a[1]) for a, b in Q) / s, sum((a[1] + b[1]) * (a[0] * b[1] - b[0] * a[1]) for a, b in Q) / s)
    rooms.sort(key=lambda r: -r['a']); at = {r['id']: i for i, r in enumerate(rooms)}
    DR = []
    for q in doors:
        a, b = (at.get(same.get(q[k], q[k]), -1) for k in 'ab')
        if a == b or a < 0 and b < 0 or min(edge(q['x'], q['y'], rooms[i]) for i in (a, b) if i >= 0) > 1.6: continue   # a door with no wall near it is a slip of the tracing
        u = q.get('u') or [1, 0]; DR.append((a, b, q['x'], q['y'], round(math.degrees(math.atan2(u[0], u[1]))) % 180, q.get('w') or 2.4))
    # whose is it: a bath room, a locker or a water closet belongs with the rooms its door and its walls touch
    for i, r in enumerate(rooms):
        r['cls'] = N.kind.get(r['k'], ['?'])[0]
        if r['cls'] in 'fstcmop': continue
        votes = {}
        for a, b, *_ in DR:
            o = b if a == i else a if b == i else -1
            if o >= 0: c = owner(rooms[o]['k'], N.kind); votes[c] = votes.get(c, 0) + 3
        for o in rooms:
            if o is r or o['a'] > 4000: continue
            g = max(o['b'][0] - r['b'][1], r['b'][0] - o['b'][1], 0) + max(o['b'][2] - r['b'][3], r['b'][2] - o['b'][3], 0)
            if g < 9: c = owner(o['k'], N.kind); votes[c] = votes.get(c, 0) + 1 / (1 + g)
        votes.pop(None, None); r['cls'] = max(votes, key=votes.get) if votes else 'c'
    out = []
    for r in rooms:
        k = r['k']; c, name, short, line, words = (N.kind.get(k) or ['c', k.replace('-', ' ').capitalize(), '', '', ''])[:5]; name = name.lstrip('*'); o = dict(i=r['id'], k=k, p=flat(r['p']))
        if r['h']: o['h'] = [flat(h) for h in r['h']]
        if r['cls'] != c: o['c'] = r['cls']
        if k not in N.kind: MISSING.setdefault(k, []).append(d)
        num = cab.get(str(r['id'])) or {}; num = f"{d}-{num['n']}" if num.get('n') else ''; q = N.at(d, r)
        if q:
            if q[0]: o['c'] = q[0]
            for key, v in zip('nslw', q[1:]):
                if v: o[key] = v.lstrip('*')
            if q[1].startswith('*'): o['t'] = 1
        if str(r['id']) in said:
            t, l = given(r, said[str(r['id'])], N.kind)
            if t: o['n'] = t
            if l: o['l'] = l
        w = re.search(r'(\d+)\s*$', r['n']) if re.match(r'^(gents|ladies|men|women|six|eng)', r['n']) else None
        if w and k.endswith('LAV'): lead = {'g': 'gentlemen’s ', 'l': 'ladies’ ', 'm': 'gentlemen’s ', 'w': 'ladies’ '}.get(r['n'][0], ''); o.setdefault('n', re.sub(r'(class|room) ', r'\1 ' + lead, name, count=1) if lead else name)
        if num:
            o['s'] = num
            if 'n' not in o: o['n'] = num + ', sitting room of a parlour suite' if k == 'F-SITTING' else ('Stateroom ' if k[0] == 'F' else 'Cabin ') + num
            if num in N.person: o['l'] = N.person[num]; NUMBERED.add(num)
            NUMS.append(num)
        if o.get('n') == name: del o['n']
        if (d, k) in STAND: o['g'] = STAND[d, k]
        o.update(r.get('more') or {})
        r['out'] = o; r['num'] = num; out.append(o)
    # what is built: a claim that covers most of the room, or the line in HOME
    for r in rooms:
        for who, dk, P in CLAIMS:
            if dk != d: continue
            x0, x1, y0, y1 = r['b']; n = m = 0
            for i in range(9):
                for j in range(9):
                    x, y = x0 + (x1 - x0) * (i + .5) / 9, y0 + (y1 - y0) * (j + .5) / 9
                    if inside(x, y, r['p']): n += 1; m += any(inside(x, y, p) for p in P)
            if n and m >= .5 * n: r['out']['a'] = who; break
        else:
            for who, L in HOME.items():
                if who in CLAIMED: continue
                for dk, k, *side in L:
                    if dk == d and (k == r['k'] and (not side or r['c'][0] * side[0] > 0) or r['num'] == f'{d}-{k}' or k == 'T4@' and r['k'] == 'T4' and inside(*THIRD, r['p'])): r['out']['a'] = who
    for f in sorted(glob.glob(f'{PLANS}build/deck{d}[0-9]*.json')):   # which section of the deck the builder put each room in
        ids = {q['id'] for q in read(f, {}).get('rooms', [])}
        for r in rooms:
            if r['id'] in ids: r['out']['z'] = os.path.basename(f)[:-5]
    S = []; big = heads
    for q in STAIRS.get(d, []):
        if 'ft' not in q: continue
        x0, x1, y0, y1 = q['ft']; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        if any(a < cx < b and c < cy < e for a, b, c, e in big): continue
        S.append([round(v * 10) for v in (y0, y1, x0, x1)] + [int(q['dir'] == 'athwart'), q['steps']])
    name = next(q for q in DECKS if q[0] == d); J = dict(id=d, name=name[1], full=name[2], z=name[3], hull=[flat(P) for P in HULL[d]], rooms=out, doors=[v for q in DR for v in (q[0], q[1], round(q[3] * 10), round(q[2] * 10), q[4], round(q[5] * 10))], stairs=S, art=[[s, z, flat(P)] for s, z, P in art(d)])
    if d in ('BOAT', 'A', 'B'): J['ghost'] = [flat(P) for P in HULL['C']]
    if name[4] and not E: J['note'] = name[4]
    print(f"{d:5}{len(rooms):5} rooms {len(DR):4} doors {len(S):3} stairs  built {sum('a' in o for o in out):3}  {'with edits' if E else ''}{' mended' if mend else ''}")
    return J, rooms

def org(R):
    """where the first rooms, modelled in frames of their own, stand in the ship"""
    f = lambda d, t: next((r for r in R[d] if t(r)), None); O = dict(stairs=[0, 0, -9.5, 0], recep=[0, 0, -38, 0], boatdeck=[0, 0, 0, 0], saloon=[0, -171.7, -38, 0])
    for who, d, t, put in (('gym', 'BOAT', lambda r: r['k'] == 'GYMNASIUM', lambda b: (b[0], b[3], 0)), ('lounge', 'A', lambda r: r['k'] == 'LOUNGE', lambda b: (0, b[2], 0)), ('palm', 'A', lambda r: r['k'] == 'VERANDAH' and r['c'][0] > 0, lambda b: (b[0], b[2], 0)),
                           ('baths', 'F', lambda r: r['k'] == 'SWIMMING', lambda b: (0, b[2], 0)), ('boiler', 'T', lambda r: r['k'] == 'BOILERROOM3', lambda b: (0, b[2], 0)), ('b64', 'B', lambda r: r['num'] == 'B-64', lambda b: (b[1], b[2], 90)), ('third', 'F', lambda r: r['k'] == 'T4' and inside(*THIRD, r['p']), lambda b: ((b[0] + b[1]) / 2, b[3], 180))):
        r = f(d, t)
        if r: x, y, a = put(r['b']); O[who] = [round(x, 1), round(y, 1), -DEPTH[d], a]
    return O

if __name__ == '__main__':
    t0 = time.time(); N = Names(HERE + '/planweb_names.txt'); MISSING = {}; NUMS = []; NUMBERED = set(); read = lambda f, e: json.load(open(f)) if os.path.exists(f) else e
    CAB = read(PLANS + 'cabins.json', {}); STAIRS = read(HERE + '/../research/plans/stairs.json', {}); CLAIMS = []
    for f in sorted(glob.glob(PLANS + 'rooms/*.json')) + [PLANS + 'old_rooms.json']:
        J = read(f, []); CLAIMS += [(j['id'], c['deck'], c['p']) for j in (J if isinstance(J, list) else [J]) for c in j.get('claim') or []]
    CLAIMED = {c[0] for c in CLAIMS}; ds = {d[0]: deck(d[0], N) for d in DECKS}; codes = sorted({o['k'] for J, _ in ds.values() for o in J['rooms']}); at = {k: i for i, k in enumerate(codes)}
    for J, _ in ds.values():
        for o in J['rooms']: o['k'] = at[o['k']]
    kinds = [[k, f[0], int(f[1].startswith('*')), f[1].lstrip('*'), f[2], f[3], f[4]] for k in codes for f in [N.kind.get(k) or ['c', k.replace('-', ' ').capitalize(), '', '', '']]]
    W = dict(kinds=kinds, decks=[J for J, _ in ds.values()], org=org({d: R for d, (_, R) in ds.items()}))
    os.makedirs(os.path.dirname(OUT), exist_ok=True); s = json.dumps(W, ensure_ascii=False, separators=(',', ':')); open(OUT + '.new', 'w', encoding='utf-8').write(s); os.replace(OUT + '.new', OUT)
    print(f"{sum(len(J['rooms']) for J, _ in ds.values())} rooms, {len(codes)} kinds, {len(NUMS)} numbered, {len(s.encode()) / 1024:.0f} KB, {time.time() - t0:.1f} s")
    if MISSING: print('NO NAME YET:', MISSING)
    dup = {n for n in NUMS if NUMS.count(n) > 1}
    if dup: print('number twice:', sorted(dup))
    if '-v' in sys.argv: print('names with no room now, lines', [q['line'] for q in N.place if q['line'] not in N.used]); print('people with no room now', sorted(set(N.person) - NUMBERED)); print(W['org'])
