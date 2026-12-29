# How the Grand Staircase halls were made

**What we had.** No photograph of Titanic's staircase is known. Everything seen here comes from her sister Olympic, from Titanic's plans and from the wreck.
- William H. Rau's photographs of Olympic, June 1911, A Deck and Boat Deck (public domain): https://commons.wikimedia.org/wiki/File:Grand_Staircase_aboard_the_RMS_Olympic_(William_H._Rau_1911).jpg
- Olympic, A Deck, before 1914, photographer unknown (public domain): https://commons.wikimedia.org/wiki/File:Olympic_First_Class_Staircase.jpg
- *The Shipbuilder*, 1911: pictures of the hall and lifts, text on the lifts, deck plans (public domain): https://archive.org/details/the_shipbuilder_special_numbers_images_201909
- White Star's plan of Titanic, December 1911 (CC BY-NC, so used for measures only, not shown): https://shiphistory.org/first-class-deck-plan-steamship-titanic

**How it was done.** We worked out where each photographer stood. Steps, posts and lamps have known places, so their positions in the picture give the place of the camera. After that any point in the photograph can be measured in feet. Every piece is a small program: a rail panel, an urn or a chair is drawn once and set down many times. The urns are built leaf by leaf, eight acanthus leaves round a pine cone. The carved bands take their relief from the photographs. The two pictures on the landings and Honour and Glory are our own work.

**What went wrong.** (1) The first staircase had walls beside it on every deck, and stood 3.4 ft too far aft. The plans show one open hall round stairs and lifts. (2) Held against Rau's photographs, the model showed urns where columns stand, a beam across the dome that never was there, a dome opening of the wrong shape, sixteen bays of ironwork in the glass instead of twenty-four, smooth vases for carved urns, and columns up to 0.9 ft off. All were built again. (3) Some post panels came out black, because a repeated shape was lit from one place only.

**What stays a guess.** We have no photographs of the B and C Deck halls on either ship. Their lamps, ceilings and panels follow A and D Deck. Also the colour of the floor tiles, the weave of the blue cloth, the seats in the lifts, and the letters after ELEV on the lift sign.

**Three things to look for.** Count twelve steps to the clock and seven more to the Boat Deck. Six inches is the average rise. Our A Deck landing sits four inches above the height that equal rises would give. The stairs follow the photographs of Olympic, with plain linoleum and metal edging. Beside the lifts on A Deck a small white sign stands out from the wall: Rau's photograph shows its first four letters, ELEV.

**Cameras** (frame of `stairs2`, feet, z 0 = A Deck; yaw 0 to the bow, positive to port). Rau A Deck: 8.80, −27.49, 4.75; yaw 22.8°, pitch 7.4°, roll 0.1°; upright field 50.1°; error 5.2 of 2,121 px, 14 at worst. Before 1914: −7.74, −24.12, 4.97; yaw −20.2°, pitch 5.1°, roll −0.9°; 57.7°; 3.7 of 1,385 px, 7 at worst. Rau Boat Deck: −17.37, −25.22, 15.02; yaw −51.3°, pitch −2.3°, roll 0.4°; 51.7°; 13 of 2,040 px, 26 at worst. Fig. 73 (a painted picture): 6.35, −26.19, 4.35; yaw 35.4°, pitch −0.6°, roll −0.3°; 79.9°; 16 of 1,991 px, 47 at worst.
The corrected camera positions in `photos.js` follow.
  { f: 'photoA.jpg', w: 2121, h: 1736, ship: 'Olympic', c: 'Olympic’s staircase from A Deck, photographed by William Rau in June 1911.', cam: [1856.181, 1059.094, 756.925, 1.42101, 0.2885, -0.32427, 8.796, -27.49, 4.752] },
  { f: 'photoB.jpg', w: 1385, h: 1067, ship: 'Olympic', c: 'Olympic’s staircase from the other side, photographer unknown, before 1914.', cam: [967.891, 716.418, 494.067, 1.46198, -0.27304, 0.2724, -7.739, -24.122, 4.969] },
  { f: 'photos/stairs_boat.jpg', w: 2040, h: 1583, ship: 'Olympic', c: 'Olympic’s Boat Deck hall, photographed by William Rau in June 1911.', cam: [1633.171, 1070.338, 906.177, 1.49489, -0.71144, 0.693, -17.37, -25.221, 15.016] },
  { f: 'photos/stairs_fig73.jpg', w: 1991, h: 1415, ship: 'Olympic', check: true, c: 'A Deck hall, painted picture in The Shipbuilder, 1911.', cam: [844.911, 910.968, 803.648, 1.52843, 0.48278, -0.48558, 6.349, -26.194, 4.354] }
File for the third: `keep/making/stairs2/photo_boat_deck_2040.jpg`. Pictures of the work: `keep/making/stairs2/`.
