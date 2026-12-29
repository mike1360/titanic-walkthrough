// Boiler room 1, the last before the engines. z = 0 is the stokehold plates, the gallery is at 11.6 ft, the top of the bunker at 24.6 ft, the door to E Deck at 32 ft.
import { CLIMBS } from '../climbs.js'
CLIMBS.boiler1 = [
  { id:'b1f', name: ['Climb to the gallery', 'Climb down to the stokehold'], p: [[-8, -186, 0], [-8, -183.8, .2], [-8, -183.8, 11.6], [-5.7, -183.8, 11.6]] },
  { id:'b1u', name: ['Climb to the top of the bunker', 'Climb down to the gallery'], p: [[-10.9, -185.8, 11.6], [-10.9, -183.8, 11.8], [-10.9, -183.8, 24.57], [-10.9, -181.2, 24.57]] }]
export default { id: 'boiler1', name: 'Boiler room 1', where: 'Bottom of the ship, just ahead of the engines', along: .434, deck: 9, org: [0, 0, -79], spawn: [9.6, -186.6, 0, 1.75, .02],
  things: [
    { id: 'b1-cold', name: 'Boilers without fires', at: [1, -188.6, 6.1], from: [3.2, -185.6, 0], r: 16, grade: 'P', pic: ['boilers.jpg', 'Boilers for Olympic and Titanic at the Harland and Wolff works.'],
      text: '<p>These five boilers are shorter, with furnaces at one end only, and were useful in port, when little steam was wanted. Thomas Dillon came through after the collision. Were the boilers lit? “No.” None of them? “No.”</p>',
      why: 'Dillon’s answer is why no fire burns here. The size, 11 feet 9 inches long with three furnaces, is printed. The plain back ends are guesses.', src: 'British inquiry, day 5, Thomas Dillon, questions 3746 to 3750. The Shipbuilder, 1911, p. 44, Plate VI.', link: 'https://www.titanicinquiry.org/BOTInq/BOTInq05Dillon01.php' },
    { id: 'b1-valve', name: 'Shut in a few seconds', at: [10.75, -202.9, 15.6], from: [8.7, -203.7, 0], r: 22, grade: 'P',
      text: '<p>Both main steam pipes have an emergency valve here, on the last bulkhead before the engines. If a pipe burst, the valve could be closed in a few seconds.</p>',
      why: 'The two valves are printed and drawn on the plate. The shape of the casing is simplified.', src: 'The Shipbuilder, 1911, p. 49, Plate VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
    { id: 'b1-engine', name: 'The door to the engine room', at: [8.8, -204.8, 5], from: [8.7, -200.6, 0], r: 15, grade: 'P',
      text: '<p>The watertight door hangs on the other side of this bulkhead. Dillon and his mates lifted it by hand, with a wheel that worked a pump, high enough to crawl under. That opened the way for the engineers to the boiler rooms.</p>',
      why: 'The place is on the 1911 plan, a little to starboard. The height of the sill is a guess.', src: 'British inquiry, day 5, Thomas Dillon, questions 3738 to 3746. The Shipbuilder, 1911, Plates V to VII.', link: 'https://www.titanicinquiry.org/BOTInq/BOTInq05Dillon01.php' },
    { id: 'b1-top', name: 'On top of the bunker', at: [-12.6, -173.4, 25.8], from: [-12.8, -177.4, 24.57], r: 12, grade: 'G',
      text: '<p>Here you stand on the coal bunker between two boiler rooms. The steps go up to the door on E Deck. Beside you the smoke channels of ten boilers join under the third funnel.</p>',
      why: 'The 1911 drawing has a platform and an upright ladder on this side. In this model the decks lie lower and the smoke channels leave no room there, so the way up was moved to the top of the bunker.', src: 'The Shipbuilder, 1911, pp. 44 and 45, Plate VI.', link: 'https://archive.org/details/the_shipbuilder_special_numbers_images_201909' },
  ] }
