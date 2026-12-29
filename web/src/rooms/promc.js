const CHERB = 'Titanic leaving for Cherbourg, seen from the port quarter, 10 April 1912 (public domain): https://commons.wikimedia.org/wiki/File:Titanic_in_her_way_to_Cherbourg.jpg'
const STUART = 'F. G. O. Stuart, Titanic leaving Southampton, 10 April 1912 (public domain): https://commons.wikimedia.org/wiki/File:RMS_Titanic_3_(cropped_to_ship).jpg'
const BOAT2 = 'Titanic’s second class Boat Deck, port side, April 1912 (public domain): https://commons.wikimedia.org/wiki/File:Titanic_portside_second_class_boat_deck.jpg'
const BEESLEY = 'Lawrence Beesley, <i>The Loss of the S.S. Titanic</i>, 1912, chapter 2: https://www.gutenberg.org/files/6675/6675-h/6675-h.htm'
const SB = 'The Shipbuilder, June 1911'
const PLAN = 'Deck plans of Olympic and Titanic, 1911'
export default {
  id: 'promc', name: 'The covered promenade', where: 'C Deck, second class', along: (-372 + 570) / 882, deck: 3, org: [0, 0, -27.5],
  spawn: [-40.6, -343.2, 0, 3.27, -.03],
  things: [
    { id: 'pc-corridor', name: 'The covered corridor', at: [-30.5, -363.8, 5.0], from: [-36.0, -361.8, 0], grade: 'P',
      text: '<p>The second class library lies behind these windows, and a covered promenade 84 feet long runs along each side of it. On Sunday 14 April it was too cold to sit on deck, and the library was full. Lawrence Beesley, a science teacher from London, looked out through its windows at the sunlight on the sea and at this deck, which he calls the covered corridor.</p><p>He writes that it was kept “by general consent as the children’s playground”.</p>',
      why: 'Length and use are from The Shipbuilder and from Beesley’s book, which he wrote in the weeks after he was saved.', src: BEESLEY + '. ' + SB + ', page 102' },
    { id: 'pc-boys', name: 'The two brothers', at: [-31.6, -372.8, 1.8], from: [-37.4, -374.6, 0], grade: 'P',
      text: '<p>That afternoon Beesley watched two small boys at play here with their father, who never left them. Later he learned who they were. The father was Michel Navratil. He had taken his sons away from their mother in Nice and was travelling under another name. He died that night. The boys were saved, and it took some time before anybody found out who they were and their mother could fetch them.</p><p>A young couple with two children was here as well, the man with a camera over his shoulder. Beesley never saw any of the four again.</p>',
      why: 'Told after Beesley, who was there. The seat and its place are ours.', src: BEESLEY },
    { id: 'pc-toys', name: 'Hoop and ball', at: [30.7, -376.9, 1.4], from: [36.2, -377.6, 0], grade: 'G',
      text: '<p>A wooden hoop with its stick leans on the wall, and a ball lies on the planks. Toys like these were common in 1912. No one has recorded what the children on Titanic played with, so both are here only to say whose deck this was.</p>',
      why: 'Both toys are our own addition.', src: BEESLEY },
    { id: 'pc-window', name: 'Twelve windows a side', at: [-45.2, -388.7, 6.1], from: [-41.4, -387.6, 0], grade: 'O',
      text: '<p>Four windows light the forward part of the corridor on each side and eight the after part. We counted and placed them on two photographs of Titanic, one of each side of the ship. The sills are almost five feet above the deck, too high for a child to look out.</p><p>The Shipbuilder says that the windows slid. There is not enough room between them to slide sideways, so ours slide down into the casing, like those of the screen on A Deck.</p>',
      why: 'Number, places and size of the glass are from the photographs. The frames, the rods and the sockets for a handle are a guess.', src: STUART + '. ' + CHERB + '. ' + SB + ', page 102' },
    { id: 'pc-silk', name: 'The library’s silk curtains', at: [30.55, -372.8, 5.0], from: [36.0, -371.6, 0], grade: 'P',
      text: '<p>Through the glass one sees the back of the library’s curtains. The Shipbuilder says that they were of silk. Its photograph of the same room on Olympic shows one curtain to each light, hung from the outer side and tied back low, so that the middle stays free.</p>',
      why: 'Silk and cut are from the text and the photograph. The grey green is a guess, taken from the brochure’s coloured plate of the library. From outside the curtains have never been photographed as far as we know.', src: SB + ', page 98 and figure 116. White Star Line, brochure for Olympic and Titanic, about 1911 to 1912: http://hdl.loc.gov/loc.wdl/wdl.11257' },
    { id: 'pc-trunk', name: 'The hatch trunk', at: [33.75, -393.2, 4.8], from: [39.0, -392.0, 0], grade: 'P',
      text: '<p>A cargo hatch passes through the ship at this place, on each side, and the promenade has to go round it. The plan shows the outline with its rounded corners. The two sides are not quite alike: the shaft to starboard stands about a foot and a half further out.</p>',
      why: 'Outline and place are from the plan. That it is closed up to the deckhead, and the plates and rivets, are a guess.', src: PLAN },
    { id: 'pc-gate', name: 'Doors in the ship’s side', at: [45.15, -367.0, 4.0], from: [40.6, -368.4, 0], grade: 'P',
      text: '<p>There are no windows in this stretch, because two doors open here in the ship’s side. The plan has two on each side of the deck. In port a gangway could be laid to them. At sea they were shut and held by the iron clamps round the edge.</p>',
      why: 'The doors are on the plan. We moved them a few feet to fit the gap between the windows on the photographs of Titanic. The clamps and hinges are a guess after common practice.', src: PLAN + '. ' + STUART },
    { id: 'pc-lift', name: 'To the staircase and the lift', at: [30.55, -355.25, 5.0], from: [35.8, -354.0, 0], grade: 'P',
      text: '<p>These doors lead to the forward second class staircase and its lift. The library has no door on the promenade. Whoever wanted to go from one to the other had to pass through the staircase.</p>',
      why: 'The doors are on the plan. Their make is a guess, and the plate is copied from one on a photograph of B Deck.', src: PLAN + '. ' + SB + ', page 107' },
    { id: 'pc-surgery', name: 'To the surgeon', at: [38.5, -327.7, 4.9], from: [38.2, -332.8, 0], grade: 'P',
      text: '<p>The plan shows the ship’s surgery behind this door and the passage of the hospital behind the next. The surgeons had their rooms close by. The other two doors in this wall lead into the long passages of the first class.</p>',
      why: 'The doors and rooms are on the plan. The make of the doors is a guess.', src: PLAN },
    { id: 'pc-well', name: 'The door to the well deck', at: [37.0, -414.3, 4.8], from: [37.2, -409.4, 0], grade: 'P',
      text: '<p>Behind this door the deck lies open to the sky. The after well deck was the promenade of the third class, and one of the few places in the open air that they had.</p>',
      why: 'The door is on the plan. The Shipbuilder names the well deck as the place where the third class could walk. The make of the door is a guess.', src: PLAN + '. ' + SB + ', page 102' },
    { id: 'pc-chairs', name: 'Chairs put away', at: [-28.6, -399.2, 2.2], from: [-31.6, -404.0, 0], grade: 'O',
      text: '<p>Folded steamer chairs stand in the corner behind the hatch trunk, two side by side and several deep. On a photograph of Titanic’s second class Boat Deck they are put away in the same manner.</p>',
      why: 'The way of stacking is on the photograph. The place is a guess.', src: BOAT2 },
    { id: 'pc-deck', name: 'Planks under cover', at: [-40.6, -399.6, .1], from: [-38.4, -404.2, 0], grade: 'L',
      text: '<p>The deck is planked like those in the open, with narrow pine planks caulked and pitched, and teak along the walls. The bright squares are sunlight through the port windows. The walls are of steel, painted white, with a strip over each joint of the plates.</p>',
      why: 'The plan marks this space as a promenade, and the other promenades were planked with pine. We have not seen a source for this deck by itself.', src: 'Art Braunschweiger on the deck planking: https://trmaarchive.com/articles/planking/Deck%20Planking.htm' }
  ]
}
