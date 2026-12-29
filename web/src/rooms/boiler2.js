// Boiler room 2. z = 0 is the stokehold plates, the galleries are at 11.6 ft, the door to E Deck at 32 ft.
import { CLIMBS } from '../climbs.js'
CLIMBS.boiler2 = [
  { id:'b2f', name: ['Climb to the gallery', 'Climb down to the stokehold'], p: [[-8, -126, 0], [-8, -123.8, .2], [-8, -123.8, 11.6], [-5.7, -123.8, 11.6]] },
  { id:'b2u', name: ['Climb to the casing', 'Climb down to the gallery'], p: [[-10.9, -125.8, 11.6], [-10.9, -123.8, 11.8], [-10.9, -123.8, 19.4], [-8.4, -123.8, 19.4]] },
  { id:'b2a', name: ['Climb to the gallery', 'Climb down to the stokehold'], p: [[-8, -157.25, 0], [-8, -159.45, .2], [-8, -159.45, 11.6], [-5.7, -159.45, 11.6]] }]
export default { id: 'boiler2', name: 'Boiler room 2', where: 'Bottom of the ship, under the third funnel', along: .488, deck: 9, org: [0, 0, -79], spawn: [9.6, -127.2, 0, 1.75, .02],
  things: [
    { id: 'b2-ladder', name: 'The room on the drawing', at: [-8, -124.2, 6.2], from: [-6.6, -128, 0], r: 15, grade: 'P',
      text: '<p>This boiler room and the one behind it were printed as a section in 1911. The drawing shows the ladder at the bunker, the gratings over the boilers and the steep steps up beside the smoke channels to E Deck. The other boiler rooms in this model copy it.</p>',
      why: 'The ladders and gratings are measured from the drawing. It does not show how far to port they stood. The door on E Deck, which is on the deck plan, gives the side.', src: 'The Shipbuilder, 1911, Plate VI, Fig. 44.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b2-steam', name: 'The main steam pipes', at: [10.75, -126.6, 16.4], from: [12.6, -128.6, 0], r: 24, grade: 'P',
      text: '<p>Two pipes, one on each side, collect the steam of all the boilers and take it to the engines. They grow thicker from room to room on the way aft. Each boiler has its own valve, so that one can be shut off while the others work.</p>',
      why: 'The two pipes and their growing size are printed. They are drawn a little thinner and lower than on the plate, to leave room under the deck. The canvas over the lagging is the usual finish of the time.', src: 'The Shipbuilder, 1911, p. 49, Plate VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b2-phone', name: 'Seventy-five turns a minute', at: [14.1, -159.5, 5.3], from: [13.2, -155.8, 0], r: 14, grade: 'P',
      text: '<p>There was a telephone in every section. The engineer gave the leading fireman the number of turns he wanted from the engines, and on that Sunday it was 75 a minute. If the steam fell short, the engine room rang through.</p>',
      why: 'Barrett described the calls. The hooded instrument is modelled on ship telephones of the time, and its place is a guess.', src: 'British inquiry, day 3, Frederick Barrett, question 1972. Day 4, questions 2208 to 2211: https://www.titanicinquiry.org/BOTInq/BOTInq04Barrett01.php', link: 'https://www.titanicinquiry.org/BOTInq/BOTInq03Barrett02.php' },
    { id: 'b2-ejector', name: 'Ashes into the sea', at: [25, -158.4, 3.6], from: [23.8, -155.8, 0], r: 13, grade: 'P',
      text: '<p>The ashes were tipped in here. A jet of water at 150 pounds to the square inch, from the pump in the little room beside the passage, carried them up the pipe and threw them 20 feet clear of the ship.</p>',
      why: 'The working is printed, and the plate marks the two ejectors of this room. The shape of the hopper is a guess.', src: 'The Shipbuilder, 1911, p. 47, Plate VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b2-doors', name: 'Dillon’s way forward', at: [9.8, -161.6, 5.4], from: [9.9, -156.4, 0], r: 15, grade: 'P',
      text: '<p>After the collision Thomas Dillon and others came through here from the engine room. They had raised the watertight doors by hand, just high enough to get under. The boilers in the last room had no fires. In this one the fires were burning.</p>',
      why: 'The passage through the bunker is on the plan. Its lamp and pipes are guesses.', src: 'British inquiry, day 5, Thomas Dillon, questions 3738 to 3792. The Shipbuilder, 1911, Plates V and VI.', link: 'https://www.titanicinquiry.org/BOTInq/BOTInq05Dillon01.php' },
  ] }
