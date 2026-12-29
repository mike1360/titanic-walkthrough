// Boiler room 3. z = 0 is the stokehold plates, the galleries are at 11.6 ft, the door to E Deck at 32 ft.
import { CLIMBS } from '../climbs.js'
CLIMBS.boiler3 = [
  { id:'b3a', name: ['Climb to the gallery', 'Climb down to the stokehold'], p: [[-8, -96.9, 0], [-8, -99.1, .2], [-8, -99.1, 11.6], [-5.7, -99.1, 11.6]] },
  { id:'b3u', name: ['Climb to the casing', 'Climb down to the gallery'], p: [[-10.9, -97.1, 11.6], [-10.9, -99.1, 11.8], [-10.9, -99.1, 19.4], [-8.4, -99.1, 19.4]] },
  { id:'b3f', name: ['Climb to the gallery', 'Climb down to the stokehold'], p: [[-8, -64.85, 0], [-8, -62.65, .2], [-8, -62.65, 11.6], [-5.7, -62.65, 11.6]] }]
export default { id: 'boiler3', name: 'Boiler room 3', where: 'Bottom of the ship, behind the second funnel', along: .555, deck: 9, org: [0, 0, -79], spawn: [9.6, -65.8, 0, 1.75, .02],
  things: [
    { id: 'b3-boilers', name: 'Five boilers across', at: [1, -67.9, 6.1], from: [3.4, -65.2, 0], r: 16, grade: 'P', pic: ['boilers.jpg', 'Boilers for Olympic and Titanic at the Harland and Wolff works.'],
      text: '<p>The ship was wide enough for five boilers side by side. Four rooms, this one among them, had five such boilers and 30 furnaces each. The steam left the boilers at 215 pounds to the square inch.</p>',
      why: 'The sizes and the pressure are printed. The spacing is on the 1911 cross section, and the fronts and rivets follow the works photograph.', src: 'The Shipbuilder, 1911, pp. 44 and 45, Figs. 44 and 45, Plates V and VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b3-fire', name: 'Inside a furnace', at: [-17.3, -90.6, 2.7], from: [-15.2, -95.2, 0], r: 14, grade: 'P',
      text: '<p>The coal burns on iron bars that run about six feet into the boiler. Air comes in from below, where the ash falls. The fireman spreads new coal, breaks the crust with a long iron and rakes the ash out at the bottom. Behind this front the furnace is a ribbed steel tube, 3 feet 9 inches wide.</p>',
      why: 'The kind of furnace, its size and the makers of fronts and bars are printed. The length of the bars, the look of the fire and the men’s irons are general practice of the time.', src: 'The Shipbuilder, 1911, p. 44, Fig. 45.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b3-gauge', name: 'The water glass', at: [5.9, -92.5, 7.9], from: [5, -95.4, 0], look: [6.4, -90.5, 9.4], r: 14, grade: 'G',
      text: '<p>The water had to stand halfway up this glass tube. Too little, and the furnace tops could burn through. When the light failed in the night of 14 April, the engineer Jonathan Shepherd told Charles Hendrickson to light oil lamps and hang them by the water gauges.</p>',
      why: 'Hendrickson’s words prove the gauges and what they were for. The works photograph was taken before they were fitted, so shape and place are guesses.', src: 'British inquiry, day 5, Charles Hendrickson, questions 4901 to 4905.', link: 'https://www.titanicinquiry.org/BOTInq/BOTInq05Hendrickson01.php' },
    { id: 'b3-bunker', name: 'Where the coal comes from', at: [17, -99.4, 2.4], from: [18.6, -95.2, 0], r: 14, grade: 'P',
      text: '<p>Coal was loaded through the ship’s side into long bunkers two decks up. From there it was moved down into bunkers like this one, which run right across the ship at both ends of the room. The doors open opposite the furnaces, so nobody had to carry coal far.</p>',
      why: 'The way of the coal and the doors are printed. How many doors there were, their size and the heaps are guesses.', src: 'The Shipbuilder, 1911, p. 47, Fig. 44, Plate VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b3-hoist', name: 'The ash hoist', at: [-33.6, -98.9, 5.6], from: [-30.2, -94.6, 0], r: 13, grade: 'P', pic: ['hoist.jpg', 'The hoist as drawn in 1911.'],
      text: '<p>This was for use in port. It lifted the ash in bags to small rooms higher up, to be taken off the ship. The ladder in the trunk leads to F Deck.</p>',
      why: 'The machine follows the 1911 picture and the trunk is on the plans. The bag and the ladder are guesses.', src: 'The Shipbuilder, 1911, p. 49, Fig. 48, Plate V.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
  ] }
