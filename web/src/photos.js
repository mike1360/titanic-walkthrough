// Old photographs, and the spot each was taken from. The visitor stands there and fades between the picture and the model. Written by research/photoset.py, change it there.
// cam: focal length, middle of the picture (x, y), rotation vector (3) and place (3), found from points known in the room. In pixels of a picture w by h, and in the frame of the space.
// near: the model begins this many feet from the eye (the photographer stood behind a door post or outside the room).
// out: taken from outside the ship, so the decks are shown with their curve.
// ship: whose room the picture shows. pic: the picture on a card that is the same photograph: that card gets a button that leads here.
const PHOTOS = {
 stairs: [
  { f: 'photoA.jpg', w: 2121, h: 1736, ship: 'Olympic', c: 'Olympic’s staircase from A Deck, photographed by William Rau in June 1911.', cam: [1852.349, 1060.192, 762.212, 1.42382, 0.28862, -0.32364, 8.7805, -30.84802, 4.75738] },
  { f: 'photoB.jpg', w: 1385, h: 1067, ship: 'Olympic', c: 'Olympic’s staircase from the other side, photographer unknown, before 1914.', cam: [967.121, 716.184, 495.021, 1.46291, -0.27299, 0.27214, -7.73474, -27.50982, 4.96934] }],
 stairs2: [
  { f: 'photoA.jpg', w: 2121, h: 1736, ship: 'Olympic', c: 'Olympic’s staircase from A Deck, photographed by William Rau in June 1911.', cam: [1856.181, 1059.094, 756.925, 1.42101, 0.2885, -0.32427, 8.796, -27.49, 4.752] },
  { f: 'photoB.jpg', w: 1385, h: 1067, ship: 'Olympic', c: 'Olympic’s staircase from the other side, photographer unknown, before 1914.', cam: [967.891, 716.418, 494.067, 1.46198, -0.27304, 0.2724, -7.739, -24.122, 4.969] },
  { f: 'photos/stairs_boat.jpg', w: 2000, h: 1552, ship: 'Olympic', c: 'Olympic’s Boat Deck hall, photographed by William Rau in June 1911.', cam: [1601.148, 1049.351, 888.409, 1.49489, -0.71144, 0.693, -17.37, -25.221, 15.016] }],
 reading: [
  { f: 'photos/reading_rau.jpg', w: 2000, h: 1558, ship: 'Olympic', c: 'Olympic’s reading and writing room, looking aft to the fireplace. William H. Rau, June 1911.', cam: [1409.797, 1000.0, 779.0, 1.00997, -1.51208, 1.51197, -28.10902, -83.6013, 5.27951] },
  { f: 'photos/reading_oly.jpg', w: 1330, h: 1100, ship: 'Olympic', c: 'Olympic’s reading and writing room from the door, 1911. The photographer is not known.', cam: [1074.276, 663.265, 609.05, 0.77125, 1.77623, -1.69117, 0.64637, -81.59385, 5.18945] },
  { f: 'photos/reading_welch.jpg', w: 1900, h: 1446, ship: 'Olympic', c: 'Olympic’s reading and writing room, looking forward. Robert Welch, 1911.', cam: [1508.529, 1164.46, 727.115, 1.58086, -0.24369, 0.28972, -24.71301, -100.04649, 4.50593] }],
 prom: [
  { f: 'photos/prom_port.jpg', w: 2000, h: 1489, ship: 'Titanic', c: 'A Deck on Titanic herself, port side, looking aft. Francis Browne, 11 April 1912.', cam: [3170.0, 1000.0, 744.667, 0.13042, 2.18561, -2.14583, -38.78, -90.34, 4.29] }],
 gym: [
  { f: 'photos/gym_titanic.jpg', w: 1900, h: 1453, ship: 'Titanic', c: 'Titanic’s own gymnasium, photographed by Robert Welch in March 1912.', cam: [1329.9, 1001.6, 766.0, 0.55769, 1.93465, -1.91363, 13.01, -4.92, 5.07] },
  { f: 'photos/gym_rau.jpg', w: 2000, h: 1530, ship: 'Olympic', c: 'Olympic’s gymnasium, photographed by William Rau in June 1911.', cam: [1498.98, 982.449, 737.449, 0.31425, 2.02333, -2.05129, 12.42, -3.66, 4.95] }],
 lounge: [
  { f: 'photos/lounge_welch.jpg', w: 2000, h: 1508, ship: 'Olympic', c: 'Olympic’s lounge, looking aft. Photographed by Robert Welch in 1911.', cam: [1442.146, 1000.0, 753.824, 0.35653, -2.0359, 2.03045, -18.057, 54.231, 4.972] }],
 recep: [
  { f: 'photos/recep_rau.jpg', w: 1920, h: 1403, ship: 'Olympic', c: 'Olympic’s reception room, photographed by William Rau in June 1911.', cam: [1534.142, 948.65, 664.91, 1.15861, 1.22114, -1.25992, 42.69747, -15.45931, 5.27802] }],
 afterstair: [
  { f: 'photos/after_welch.jpg', w: 2000, h: 1508, ship: 'Olympic', c: 'Olympic’s after staircase from A Deck, photographed by Robert Welch in 1911.', cam: [1501.053, 934.4, 671.549, 1.38418, -0.88301, 0.88301, -11.388, -246.468, 4.781] },
  { f: 'photos/afterstair_lemere_1920.jpg', w: 1920, h: 1396, ship: 'Olympic', c: 'Olympic’s after staircase about 1920, photographed by Bedford Lemere. The carpet, the seats and the floor are later than 1912.', cam: [1419.75, 1003.11, 699.81, 1.55927, 0.66398, -0.63102, 19.864, -259.646, 5.118] }],
 baths: [
  { f: 'photos/cooling_titanic.jpg', w: 2000, h: 1301, ship: 'Titanic', c: 'Titanic’s own cooling room in the Turkish baths, 1912. The photographer is not known to us.', cam: [2499.52, 961.515, 704.493, 0.59727, -1.94177, 1.86996, 15.22, 1.57, 4.4] },
  { f: 'photos/pool_titanic.jpg', w: 2000, h: 1325, ship: 'Titanic', c: 'The swimming bath, still empty. Usually captioned as Titanic’s own; some writers think it is Olympic’s.', cam: [2695.455, 1000.0, 662.774, 1.65977, 0.01328, 0.01822, 33.297, 12.164, 4.428], near: 3 }],
 restaurant: [
  { f: 'photos/restaurant_h1840.jpg', w: 2000, h: 1493, ship: 'Olympic', c: 'Olympic’s restaurant after it was enlarged in the winter of 1912 to 1913. Robert Welch.', cam: [1376.993, 1063.84, 703.382, 1.49757, -0.60512, 0.60144, -41.05161, -330.19377, 5.26774] },
  { f: 'photos/restaurant_h1575.jpg', w: 2000, h: 1507, ship: 'Olympic', c: 'Olympic’s first, smaller restaurant with its buffet. Robert Welch, May 1911.', cam: [1467.651, 930.092, 703.662, 1.54429, -0.21458, 0.24145, -18.42128, -333.62242, 5.0363] }],
 smoking: [
  { f: 'photos/smoking_rau.jpg', w: 2000, h: 1487, ship: 'Olympic', c: 'Olympic’s first class smoking room, photographed by William Rau in June 1911.', cam: [1662.38, 883.141, 636.655, 0.52314, -1.89715, 1.94163, -27.20174, -262.75237, 5.78457] },
  { f: 'photos/smoking_h1548.jpg', w: 2000, h: 1507, ship: 'Olympic', c: 'The fireplace in Olympic’s first class smoking room. Robert Welch, 1911.', cam: [1456.501, 1189.215, 783.615, 0.52187, 1.91087, -1.93941, 20.6429, -279.66939, 5.82912] }],
 smoke2: [
  { f: 'photos/smoke2_g10778.jpg', w: 2000, h: 1661, ship: 'Olympic', c: 'Olympic’s second class smoking room, photographed by Bedford Lemere in 1911.', cam: [1470.474, 1012.511, 798.191, 1.11647, 1.30773, -1.31087, 29.933, -367.15384, 4.83521] },
  { f: 'photos/smoke2_h1502.jpg', w: 2000, h: 1512, ship: 'Olympic', c: 'The same room from the opposite corner. Robert Welch, 1911.', cam: [1443.039, 968.728, 659.233, 1.41603, -0.61049, 0.67387, -29.47626, -384.57962, 4.959] }],
 dining2: [
  { f: 'photos/dining2_lemere.jpg', w: 1242, h: 1024, ship: 'Olympic', c: 'Olympic’s second class dining saloon, photographed by Bedford Lemere.', cam: [806.9, 610.2, 427.8, 0.325, 1.98, -2.045, 36.955, -332.478, 5.079] }],
 restrecep: [
  { f: 'photos/after_boy.jpg', w: 636, h: 410, ship: 'Olympic', c: 'The bronze boy at the foot of Olympic’s after staircase, B Deck. Robert Welch, May 1911. The drawing made for Titanic gives him a round carved stand.', cam: [574.044, 319.278, 263.654, 1.50478, -0.542, 0.52719, -5.232, -255.408, 4.531] },
  { f: 'photos/reception_drawing.jpg', w: 2000, h: 1214, ship: 'Titanic', c: 'A drawing, not a photograph: the reception room planned for Titanic’s restaurant, March 1912.', cam: [804.948, 1107.812, 551.562, 0.836, -1.66221, 1.66221, -21.48, -247.81, 4.86] }],
 dining3: [
  { f: 'photos/dining3_lemere.jpg', w: 1600, h: 1317, ship: 'Olympic', c: 'Olympic’s third class dining saloon, photographed by Bedford Lemere in 1911.', cam: [1138.333, 800.0, 592.917, 1.5706, -0.02879, 0.02879, 22.54, -112.18, 5.165] }],
 stair2f: [
  { f: 'photos/lift2_byron.jpg', w: 800, h: 549, ship: 'Olympic', c: 'The second class lift and staircase on Olympic, C Deck. Byron Company, about 1911.', cam: [539.274, 369.334, 202.258, 1.36739, 0.55805, -0.68675, 12.36731, -356.65117, -22.8582] },
  { f: 'photos/stair2f_lemere.jpg', w: 1248, h: 1020, ship: 'Olympic', c: 'Olympic’s second class entrance on B Deck, photographed by Bedford Lemere. The museum dates the picture 1914.', cam: [906.12, 607.1, 608.12, 1.14086, 1.30067, -1.30436, 22.854, -349.179, -13.666] }],
 saloon: [
  { f: 'photos/saloon_underwood.jpg', w: 1920, h: 1559, ship: 'Olympic', c: 'Olympic’s first class dining saloon, about 1911. Underwood & Underwood.', cam: [1264.551, 877.225, 774.836, 1.57521, -0.27876, 0.27166, -9.56248, 29.63617, 4.97356] }],
 deckB2: [
  { f: 'photos/b51_titanic.jpg', w: 1466, h: 1022, ship: 'Titanic', c: 'Titanic’s own sitting room B-51, March 1912. The photographer is not known to us.', cam: [1777.9, 733.0, 510.6, 1.64494, -0.36844, 0.33353, 17.862, -44.5, 5.408] }],
 boatdeck: [
  { f: 'photos/deck_smith.jpg', w: 1667, h: 1212, ship: 'Titanic', c: 'Captain Edward Smith and Purser Hugh McElroy beside the officers’ house, 11 April 1912.', cam: [1901.125, 831.917, 302.961, 1.50735, 0.43589, -0.45658, 33.89866, 45.50964, 5.27651] },
  { f: 'photos/deck_port.jpg', w: 1280, h: 816, ship: 'Titanic', c: 'The after end of Titanic’s Boat Deck, port side, for second class. Thomas Barker, 11 April 1912.', cam: [1554.465, 618.77, 404.174, 1.59527, -0.07699, 0.03048, -29.90797, -374.0622, 6.0542] },
  { f: 'photos/deck_starboard.jpg', w: 1280, h: 887, ship: 'Titanic', c: 'The same part of Titanic’s Boat Deck on the starboard side. Thomas Barker, 11 April 1912.', cam: [1627.499, 572.699, 448.357, 1.55394, 0.06206, -0.09175, 28.05861, -374.15196, 5.15644] },
  { f: 'photos/prom_top.jpg', w: 2000, h: 1503, ship: 'Titanic', c: 'The after end of A Deck on Titanic: a boy spins his top. Francis Browne, 11 April 1912.', cam: [2517.067, 1000.0, 751.333, 1.28531, -1.17978, 1.13472, -16.13, -376.18, -6.3] },
  { f: 'photos/deck_gymnasium.jpg', w: 1190, h: 900, ship: 'Titanic', c: 'Beside Titanic’s gymnasium on the Boat Deck. Francis Browne, 11 April 1912. The man is usually said to be the writer Jacques Futrelle, sometimes Percival White; neither is proven.', cam: [1800.03, 595.0, 450.0, 1.52941, 0.16692, -0.17367, 40.292, -85.135, 4.064] },
  { f: 'photos/stuart.jpg', w: 2000, h: 1471, ship: 'Titanic', c: 'Titanic leaves Southampton, 10 April 1912, about noon. Photographed by F. G. O. Stuart.', cam: [4131.693, 1322.776, 400.188, 0.49689, 1.72316, -1.98812, 435.57, 807.25, -48.28], out: 1 }],
 cafe: [
  { f: 'photos/cafe_h1733.jpg', w: 2000, h: 1515, ship: 'Titanic', c: 'Titanic’s own Café Parisien, photographed by Robert Welch in March 1912, before the runner, the cushions and most of the plants were in.', cam: [1457.44, 1003.64, 695.83, 1.54644, 0.29015, -0.28363, 42.369, -333.659, 5.054] },
  { f: 'photos/cafe_iln.jpg', w: 1280, h: 930, ship: 'Titanic', c: 'Titanic’s Café Parisien, finished. The Illustrated London News, 4 May 1912.', cam: [1725.15, 640.0, 465.0, 1.58553, 0.16798, -0.22273, 42.747, -334.91, 5.02] }],
 palmp: [
  { f: 'photos/palmp_rau.jpg', w: 1280, h: 979, ship: 'Olympic', c: 'Olympic’s verandah and palm court on the port side, photographed by William Rau in June 1911.', cam: [936.0, 642.0, 443.0, 1.53816, -0.32134, 0.2993, -27.89, -353.22, 5.19] },
  { f: 'photos/palmp_loc.jpg', w: 1711, h: 1396, ship: 'Olympic or Titanic', c: 'The verandah and palm court on the port side. The Library of Congress keeps this picture as Titanic’s, but which of the two ships it shows is not settled.', cam: [1337.87, 880.44, 805.88, 1.58044, 0.07449, -0.09497, -19.11, -362.25, 5.37], near: 4.5 }],
 palm: [
  { f: 'photos/palm_press.jpg', w: 1470, h: 1042, ship: 'Olympic or Titanic', c: 'The verandah and palm court on the starboard side. A press photograph of April 1912; whether it shows Titanic or Olympic is not settled.', cam: [2004.7, 731.0, 521.0, 1.59621, 0.40112, -0.3788, 29.46, -355.71, 4.89] }],
 general3: [
  { f: 'photos/general3_lemere.jpg', w: 1192, h: 984, ship: 'Olympic', c: 'Olympic’s third class general room, photographed by Bedford Lemere in 1911.', cam: [825.08, 586.28, 438.26, 0.42174, 1.97169, -2.00664, 33.286, -493.721, 4.956] }],
 smoke3: [
  { f: 'photos/smoke3_lemere.jpg', w: 1245, h: 1024, ship: 'Olympic', c: 'Olympic’s third class smoking room, photographed by Bedford Lemere in 1911.', cam: [820.46, 618.99, 481.58, 0.42116, -2.01492, 1.98411, -31.205, -492.798, 4.845] }],
 stair3: [
  { f: 'photos/stair3_lemere.jpg', w: 1226, h: 1024, ship: 'Olympic', c: 'Olympic’s third class entrance on C Deck, photographed by Bedford Lemere in 1911.', cam: [813.82, 606.97, 482.11, 0.48594, 1.92042, -1.94312, 11.713, -471.252, -22.405] }]
}
// Keep the original camera calibrations for research. Offer only images
// included in this distribution, so every comparison has a matching file.
const included = new Set(["photoA.jpg", "photos/cafe_iln.jpg", "photos/deck_port.jpg", "photos/deck_starboard.jpg", "photos/gym_rau.jpg", "photos/lift2_byron.jpg", "photos/palmp_loc.jpg", "photos/palmp_rau.jpg", "photos/reading_rau.jpg", "photos/recep_rau.jpg", "photos/saloon_underwood.jpg", "photos/smoking_rau.jpg", "photos/stairs_boat.jpg"])
export const shots = id => (PHOTOS[id] || []).filter(q => included.has(q.f))
