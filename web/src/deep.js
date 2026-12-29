// Additional visits from the plan. A plan reference names the traced compartment.
// A map visit does not turn a hatch, bulkhead or working machine into a doorway.
const tank = 'Tank top plan', issue = 'The Shipbuilder, June 1911'
const hatch = 'The hatch covers stay in place at sea. Use the plan to leave the hold.'
const store = 'The plans give the outline. The goods, their positions, the lights and the timber lining are a reconstruction.'
const two = 'The firemen’s passage divided the second hold down the middle. The men could walk from their quarters to the boilers without crossing the cargo space.'
const lockers = [
  ['B:1855', -6.67, 'Port locker', 'The coils could be taken off the pegs without disturbing the cases.'],
  ['B:1856', .1, 'Middle locker', 'Shallow shelves leave just enough room to stand inside.'],
  ['B:1857', 6.87, 'Starboard locker', 'Here the spare canvas is rolled and tied to keep the bundles together.']
]
const lockerView = x => [x-1.96,-203.71,0,-1.93,-.54]
const note = (name,at,from,text,grade='G') => ({name,at,from,text,grade})
function compartment(id, name, where, deck, z, planRefs, spawn, evidence, source, cards, extra = {}) {
  return { id, name, where, deck, org:[0,0,z], along: (spawn[1]+570)/882, spawn,
    planRefs, evidence, source, confidence: 'Reconstruction', doors: [],
    things: cards.map(({name,at,from,text,grade},i) => ({
      id: id + '-' + i, name, at, from, grade, r: 12,
      ...(id==='deepLift'?{link:'https://www.usmodernist.org/AAUK/AAUK-21.pdf#page=128'}:{}), text:'<p>'+text+'</p>', src:source, why:evidence
    })), ...extra }
}

// A bunker spans deck levels. The orlop outline is a section through
// the same space, so both plan entries lead to the tank top.
const coalSource=issue+', Plates V and VI, p. 47. British inquiry, Charles Hendrickson, questions 5232–5251.'
const coalNote='Painted plating and cross bunkers are documented. Coal levels, trimming clearances, colours, lighting and tools are estimates.'
const bunker=(number,ref,x,y,at)=>compartment('deepCoal'+number,'Forward coal cell by boiler room '+number,
  'Tank top, beside the watertight passage',9,-79,['T:'+ref],[x+.39,y,0,.226,-.37],
  coalNote,'Tank top plan, compartment '+ref+'. '+coalSource,
  [note('Trimming the coal',[x,at,2.96],[x,y,0],
    'Coal took up much of this space between the stokehold and the next bulkhead. The trimmers shifted it to keep the furnaces supplied. We have left a working space here so you can see the stiffeners on the plating.')])

export const deepSpaces = [
  bunker(1,63,3.65,-180.47,-173.18),
  bunker(4,68,3.05,-3.27,1.13),
  bunker(5,69,3.16,55.85,59.2),
  compartment('deepCoalPort','After coal bunker by boiler room 5, port','Tank top to G Deck, port',9,-79,['T:30','O:27'],[-5.6,12.14,0,1.76,-.237],
    coalNote,'Tank top and orlop plans, compartments 30 and 27. '+coalSource,
    [note('One tall bunker',[-11,6.9,4.1],[-8,12.45,0],'The tank top and orlop plans cut through this same tall bunker at two heights. The working floor is on the tank top.', 'P'),
     note('Taking coal to the fires',[-16.4,15.94,1.97],[-16.4,11.65,0],'A small sliding door in the steel front let a trimmer pass coal into the stokehold. These shutters stay closed during your visit.')]),

  compartment('deep1', 'No. 1 lower hold', 'Tank top, forward', 9, -79, ['T:1027'], [1.8,225,0,.11,-.17],
    store, tank + ', compartment 1027. Orlop deck plan, hatch 48. ' + issue + ', hatchways.',
    [note('Beneath the forward hatch', [1,232,7.45], [1.8,225,0], 'Cargo came down through the opening above you. On the orlop deck another cargo space occupied the same end of the ship. '+hatch, 'P'),
     note('The narrowing bow', [-7.4,261,3.7], [0,254,0], 'Follow the battens forward. In the length of the hold the ship narrows from about 34 feet to just 16.', 'P')]),
  compartment('deep2p', 'No. 2 lower hold, port', 'Tank top beside the firemen’s passage', 9, -79, ['T:1016'], [-11.5,172,0,.12,-.16],
    store, tank + ', compartment 1016. Orlop deck plan, hatch 41. ' + issue + ', firemen’s passage.',
    [note('The tunnel wall', [-4.15,183,4], [-10,180,0], two+' '+hatch, 'P'),
     note('Protecting the cargo', [-20.55,204,4], [-13,203,0], 'These wooden strips keep goods clear of the cold steel of the hull. Condensation can run down behind them.')]),
  compartment('deep2s', 'No. 2 lower hold, starboard', 'Tank top beside the firemen’s passage', 9, -79, ['T:1014'], [12.6,172,0,-.11,-.17],
    store, tank + ', compartment 1014. Orlop deck plan, hatch 41. ' + issue + ', cargo handling and firemen’s passage.',
    [note('Room for motor cars', [7.9,176.2,7.65], [12.6,173,0], 'The plan allows space for motor cars one level above this hold. A derrick on the foremast could lift them aboard. '+hatch, 'P'),
     note('The firemen’s stair', [10.33,217.8,3.2], [15.6,217.45,0], two+' The corner ahead makes room for a spiral stair.', 'P')]),
  compartment('deepLift', 'First class lift machinery', 'Boat Deck, above the three lifts', 0, 0, ['BOAT:8103'], [8.3,14,0,2.32,-.26],
    'The room and the three lift positions follow the plans. The winding gear, brake assemblies and control cabinets are conjectural.',
    'Boat Deck plan, compartment 8103. '+issue+', pp. 106–107. R. Waygood and Co., electric lift gear advertisement.',
    [note('The three winding sets', [0,9.55,3.39], [2.4,13.65,0], 'R. Waygood and Co. supplied the three passenger lifts below. The cages ran from A Deck to E Deck at 100 feet a minute. Here each has its own motor and drum.'),
     note('Steel ropes', [-6.7,9.55,1.9], [-6.7,12.2,0], 'The ropes line up with the roof of the port cage below. The design shown here follows the ropes in the reconstruction. We have no photograph of the machinery in this room.')]),
  compartment('deepEngine', 'Beneath the engine-room floor', 'Under the reciprocating engines', 9, -83.9, [], [3.6,-211.6,0,Math.PI,-.17],
    'The section gives the headroom and engine beds. Drain tank sizes, pipe routes, inspection lamps and the route between them are inferred.',
    issue + ', Fig. 53 and Plates VII–VIII. Tank top plan, reciprocating engines.',
    [note('Below the floor plates', [6.94,-222,1.4], [3.6,-218,0], 'The steel floor of the engine room is only about 4 feet 11 inches above the tank top. Here you stoop between the foundations of the two engines.', 'P'),
     note('Collecting drains', [4.4,-235,1.35], [2.4,-231,0], 'Below the floor plates there was room for drain tanks and the pipework around them. The tanks in this reconstruction sit alongside the engine beds.'),
     note('The line of the pillars', [.275,-253.26,2.65], [3.6,-249,0], 'Three pillars on the centre line stand 15 feet apart. A second row on each side runs outside the two engine beds.', 'P'),
     note('Outboard of the engine beds', [35.4,-221.14,1.8], [32,-222,0], 'The two engine beds leave narrow spaces along the sides of the ship. Here we have shown a possible route for the pipes beneath the pumps.') ],
    {underRefs:['T:2','T:13','T:18']}),
  compartment('deepFan', 'Fan and tank', 'E Deck, port, beside the third class dining room', 5, -47, ['E:1257'], [-20.42,-101.95,0,.37,-.26],
    'The plan names both pieces of equipment and gives the position of the door. The fan casing, tank shape and connections are inferred.',
    'E Deck plan, compartment 1257. Third class dining room research, locker and fan doors.',
    [note('The fan intake', [-22,-98.7,3.9], [-20.42,-101.95,0], 'A grille keeps the rotating blades out of reach. In this reconstruction air enters through the centre of the fan and leaves through the duct above.'),
     note('A shared compartment', [-22.45,-102.83,3.5], [-20.67,-101,0], 'The plan puts both a tank and a fan in a space less than six feet across. It does not tell us what this tank held.')]),
  compartment('deepTank', 'Tank room', 'A Deck, starboard of the engine casing', 1, -9.5, ['A:1012'], [18.84,-207.14,0,2.42,-.24],
    'The outline and purpose of this room come from the plan. The tank form, gauge, fittings and clearances are estimates.',
    'A Deck plan, compartment 1012.',
    [note('The tank by the casing', [16.96,-210.68,4.15], [18.8,-207.38,0], 'This room sat beside the engine casing. Its plan gives little indication of the equipment, so we have shown a riveted tank and left space along its sides for inspection.')]),
  compartment('deepLockers', 'Three equipment lockers', 'B Deck, forward of the engine casing', 2, -18.5, lockers.map(l=>l[0]), lockerView(.1),
    'The plan locates three separate lockers and their doors. The shelving and contents illustrate possible uses. No inventory is known here.',
    'B Deck plan, compartments 1855, 1856 and 1857.',
    lockers.map(([,x,name,text]) => note(name,[x+.82,-204.72,4.05],lockerView(x).slice(0,3),text+' The three lockers are separate. Select one on the plan to visit it.')),
    {planSpawns:Object.fromEntries(lockers.map(([key,x]) => [key,lockerView(x)]))})
]
