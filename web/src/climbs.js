// Every ladder on the ship, as a line for the feet from the bottom standing place to the top one. Feet, in each room's own frame.
// The Boat Deck of December 2026 follows Titanic's own plan: rooms/boatdeck.py
// Head of a ladder can lead to another space (to, arrive).
const both = (n, id, a) => [1, -1].map(s => ({ id: id + (s > 0 ? 's' : 'p'), name: n, p: a.map(([x, y, z]) => [x * s, y, z]) }))
const mastY = z => 199 - .185 * (z + 18.5) - .45   // inside the foremast, facing the rungs
export const CLIMBS = {
  boatdeck: [
    ...[[1, 47.8], [-1, 50.85]].map(([s, y]) => ({ id: s > 0 ? 'houses' : 'housep', name: ['Climb to the officers’ house roof', 'Climb down to the Boat Deck'], p: [[25.3 * s, y, 0], [24.8 * s, y, .5], [24.8 * s, y, 9.8], [23 * s, y - .4, 10.1], [20.6 * s, y - 2.2, 9.5]] })),
    ...[[30.5, 's'], [-30, 'p']].map(([x, k]) => ({ id: 'crew' + k, name: ['Climb the crew ladder to the Boat Deck', 'Climb down to A Deck'], p: [[x, -378.7, -9.5], [x, -377.5, -9], [x, -374.8, .3], [x, -373.5, .4], [x, -371.8, 0]] })),
    ...[[22.15, 's'], [-21.75, 'p']].map(([x, k]) => ({ id: 'aft' + k, name: ['Climb the crew ladder to A Deck', 'Climb down to B Deck'], p: [[x, -406.3, -18.5], [x, -404.7, -18], [x, -402.5, -9.3], [x, -401.2, -9.2], [x, -399.6, -9.5]] })),
    { id: 'dock', name: ['Climb to the docking bridge', 'Climb down to the poop deck'], p: [[0, -548, -18.5], [0, -546.6, -18], [0, -542.4, -9.4], [0, -541.1, -9.2], [0, -539.4, -9.7]] },
    { id: 'nest', name: ['Climb inside the mast to the crow’s nest', 'Climb down to the forecastle deck'], p: [[3.4, 199.6, -18.5], [1.3, 199, -18.1], [0, mastY(-17), -17], [0, mastY(20), 20], [0, 194.2, 21.2]] }],
  boiler: [
    { id: 'b1', to: 'boatdeck', name: ['Climb the escape ladder to the Boat Deck'], p: [[41.4, 13, 0], [41.6, 12.3, .5], [41.6, 11.6, 15.5]], arrive: [-14.6, -44.9, 0, 1.0, .12] },
    { id: 'b2', to: 'boatdeck', name: ['Climb the escape ladder to the Boat Deck'], p: [[-41.4, 44, 0], [-41.6, 44.7, .5], [-41.6, 45.4, 15.5]], arrive: [-14.6, -44.9, 0, 1.0, .12] }],
  // the third class cabin with four berths on E Deck, port side
  deckE2: [{ id: 'berth', name: ['Climb into the top berth', 'Climb down'], p: [[-25.2, 93.5, 0], [-25.2, 92.95, .5], [-25.2, 92.95, 4.4], [-25.2, 92.2, 5.3], [-25.2, 91.3, 5.1]] }]
}
// How far out a visitor may go on the open decks: the ship's side, and the two boats swung out over it
const side = y => 46.3 * (y > 110 ? Math.max(0, 1 - ((y - 110) / 203) ** 2.5) : y < -330 ? Math.max(0, 1 - ((-330 - y) / 240) ** 3) ** .8 : 1)
export const BOUNDS = { boatdeck: (x, y, z) => y > -568 && y < 311 && (Math.abs(x) < side(y) - .9 || (Math.abs(y - 83.45) < 12.6 && Math.abs(x) < 54.3 && z > 3)) }
