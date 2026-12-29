const CHERB = 'Titanic leaving for Cherbourg, seen from the port quarter, 10 April 1912 (public domain): https://commons.wikimedia.org/wiki/File:Titanic_in_her_way_to_Cherbourg.jpg'
const DOCK = 'Robert Welch, Titanic in the Thompson dry dock, 1912 (public domain): https://commons.wikimedia.org/wiki/File:RMS_Titanic_in_Thompson_Graving_Dock.jpg'
const STUART = 'F. G. O. Stuart, Titanic leaving Southampton, 10 April 1912 (public domain): https://commons.wikimedia.org/wiki/File:RMS_Titanic_3_(cropped_to_ship).jpg'
const BARKER = 'Thomas Barker, Titanic’s poop and after decks seen from the Boat Deck, 11 April 1912 (public domain): https://commons.wikimedia.org/wiki/File:Poop_Deck_from_Boat_Deck.jpg'
const BOAT2 = 'Titanic’s second class Boat Deck, port side, April 1912 (public domain): https://commons.wikimedia.org/wiki/File:Titanic_portside_second_class_boat_deck.jpg'
const WILDING = 'Edward Wilding’s evidence in the American limitation of liability case, 1915: https://www.titanicinquiry.org/lol/depositions/wilding04.php'
const BROCHURE = 'White Star Line, brochure for Olympic and Titanic, Danish edition, about 1911 to 1912, plate of a second class deck: http://hdl.loc.gov/loc.wdl/wdl.11257'
const SB = 'The Shipbuilder, June 1911'
const PLAN = 'Deck plans of Olympic and Titanic, 1911, and White Star’s plan of December 1911'
export default {
  id: 'promb', name: 'B Deck promenade', where: 'B Deck, forward and aft', along: (-360 + 570) / 882, deck: 2, org: [0, 0, -18.5],
  spawn: [-42.2, -376.4, 0, -.32, -.03],
  things: [
    { id: 'pb-side', name: 'What is left of the promenade', at: [-46.1, -369.6, 3.75], from: [-40.4, -369.6, 0], grade: 'O',
      text: '<p>On Olympic this deck was a promenade along almost its whole length. On Titanic most of that space went to cabins that reach out to the ship’s side, to two private promenades and to the Café Parisien. Two short stretches on each side stayed open: one far forward for the first class, and this one for the second class.</p><p>Edward Wilding of Harland and Wolff named the cabins on this deck and the size of the restaurant as the chief difference between the two ships.</p>',
      why: 'The white bulwark, the slim pillars and the straight upper edge are on photographs of Titanic. The pillars stand where we measured them there, to within about two feet.', src: CHERB + '. ' + DOCK + '. ' + WILDING },
    { id: 'pb-curve', name: 'The curved plate', at: [-46.15, -342.6, 5.2], from: [-41.0, -349.4, 0], grade: 'O',
      text: '<p>At its forward end the opening is closed by a plate cut to a quarter curve, steep at the top and flat where it meets the rail. Photographs of Titanic show the same curve on three decks: on A Deck behind the last window of the screen, here, and on C Deck behind the enclosed promenade.</p>',
      why: 'Outline and place are measured on photographs of both sides of the ship.', src: CHERB + '. ' + STUART },
    { id: 'pb-bench', name: 'A seat of Titanic’s own pattern', at: [-33.4, -364.9, 1.9], from: [-38.6, -364.9, 0], grade: 'O',
      text: '<p>This seat is drawn from two photographs of Titanic’s second class decks, taken in April 1912. Long teak slats lie on three dark iron supports, and the front slat is bent down over the edge. At each end the arm is a closed loop with two scrolls in it. Two more scrolls stand between the legs.</p>',
      why: 'The shape is taken from the photographs. The length and the number of slats are read from them only roughly. That a seat stood at this very wall is a guess.', src: BOAT2 + '. ' + BARKER },
    { id: 'pb-chairs', name: 'Steamer chairs for the second class', at: [-34.3, -373.4, 1.6], from: [-39.8, -373.6, 0], grade: 'P',
      text: '<p>The second class had steamer chairs too. White Star’s brochure has a coloured plate of a second class deck on which people sit in them with rugs over their knees.</p><p>Chairs that nobody needed were folded and put away against a wall, several deep, as at the forward end of this deck. We know that from a photograph of Titanic’s second class Boat Deck.</p>',
      why: 'That the second class had the same pattern of chair as the first is a guess, and so are the places here.', src: BROCHURE + '. ' + BOAT2 },
    { id: 'pb-entrance', name: 'Second class entrance', at: [28.4, -347.5, 6.9], from: [33.6, -348.8, 0], grade: 'O',
      text: '<p>Two doors on each side lead to the forward second class staircase. A lift ran beside it. The Shipbuilder calls a passenger lift for the second class a novel feature. It came from Waygood, like the lifts of the first class, and had a plainer cage.</p><p>A photograph of Titanic’s after entrance on this deck shows a white plate above the door. We have put the same plate here.</p>',
      why: 'The doors are on the plan. On the photograph the words on the plate are too blurred to read with certainty, so the wording is our guess. The make of the doors is a guess too.', src: BARKER + '. ' + SB + ', pages 107 and 114. ' + PLAN },
    { id: 'pb-smoke', name: 'The smoking room from outside', at: [32.45, -364.9, 5.0], from: [39.4, -365.2, 0], grade: 'G',
      text: '<p>The second class smoking room lies behind this wall. The Shipbuilder printed a photograph of the same room on Olympic. Its windows stand in pairs with a post between them, and each has six panes. We drew them from there, as they would look from the deck.</p>',
      why: 'We know of no photograph of Titanic’s own room. The places of the windows along the wall are a guess.', src: SB + ', figure 117' },
    { id: 'pb-rug', name: 'A rug for the voyage', at: [34.6, -363.7, 1.7], from: [39.4, -362.0, 0], grade: 'O',
      text: '<p>Heavy wool rugs could be hired for the crossing. This one has the pattern of a rug that was sold as having been used in one of Titanic’s lifeboats. The cloth is woven double, so its two faces differ: a small check of dark green and black crossed by wide bands of salmon and tan, and on the other side navy with rust and cream.</p>',
      why: 'Pattern, size and colours are taken from the auction’s photographs of the rug. That it was in a lifeboat is the seller’s account. That the second class was given the same rugs is our guess.', src: 'Henry Aldridge and Son, sale record: https://www.the-saleroom.com/en-gb/auction-catalogues/henryaldridgeandsonltd/catalogue-id-henry-10046/lot-20c52299-7387-4e5d-b252-b09900b1e55f. ' + BROCHURE },
    { id: 'pb-cafe', name: 'The back door of the café', at: [36.5, -339.85, 4.9], from: [36.6, -345.0, 0], grade: 'L',
      text: '<p>The Café Parisien lies behind this wall. It belonged to the restaurant of the first class, and only Titanic had it. A plan of this deck shows a narrow door in the café’s after wall, which opens here on the promenade of the second class.</p><p>What the door was for is not recorded. It was hardly meant for passengers.</p>',
      why: 'The door is on a later plan of Titanic’s B Deck. Its make on this side is a guess.', src: 'Bruce Beveridge’s plan of B Deck, used for measurements only' },
    { id: 'pb-gate', name: 'A door in the bulwark', at: [46.15, -359.4, 2.4], from: [41.4, -358.6, 0], grade: 'P',
      text: '<p>Part of the bulwark can be opened. The plan marks two such doors on each side of this deck, and one more at each side of the forward stretch. The teak rail is cut above them, since it has to give way as well.</p><p>In port a gangway could be laid to an opening like this.</p>',
      why: 'The places and widths are from the plan. Hinges, bolts, the cut in the rail and the use are guesses.', src: PLAN },
    { id: 'pb-fore', name: 'The forward stretch', at: [-46.1, 116.4, 3.75], from: [-40.0, 116.2, 0], grade: 'O',
      text: '<p>This short piece of deck belonged to the first class. It is open towards the bow, where it looks over the forward well deck. Three white pillars stand at the side. We placed them on the photograph taken as Titanic left Southampton.</p><p>On Titanic the deck ends at this wall, because the next cabins, B-16 to port and B-17 to starboard, reach out to the ship’s side.</p>',
      why: 'Pillars, bulwark and the curved plate are on the photograph. The cabins are on White Star’s plan of December 1911.', src: STUART + '. ' + PLAN },
    { id: 'pb-stairs', name: 'Up to A Deck', at: [33.6, 107.6, 3.8], from: [38.6, 109.8, 0], grade: 'P',
      text: '<p>A steep stair on each side leads up to the first class promenade on A Deck. The plan shows both, a little apart from each other in length and place.</p>',
      why: 'Place, width and length are from the plan. The teak treads and the hand rails are a guess after ordinary ship’s stairs of the time.', src: PLAN },
    { id: 'pb-window', name: 'Cabin windows', at: [31.6, 117.4, 5.3], from: [36.6, 119.0, 0], grade: 'O',
      text: '<p>The cabins in this block, B-1 to B-10, have windows on the open deck. The upper pane is low and the lower one tall, as in the windows of the cabins along the ship’s side. The frames are of bronze.</p>',
      why: 'The size is measured on the windows in the ship’s side on the Southampton photograph. The places along this wall are read from a plan. The bronze is a guess.', src: STUART + '. ' + PLAN }
  ]
}
