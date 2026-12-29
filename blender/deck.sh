#!/bin/zsh
# deck.sh <section> <quality> [rooms]: with rooms, stills of them in out/<section>_<room>.jpg; without, light the section, pack it and put it in the site (PUB=public_try for the trial site)
cd "$(dirname "$0")"; F='DRAWN|OUTWARD|ORIENTED|LAYOUT|MESHES|REFLECTIONS|LIGHT|PLACINGS|FILE|HEALED|DONE|VIEW|STAND-INS|PLAIN|WALL |MODULE|Error|rror:|line |no room'
if [ -n "$3" ]; then ./blend.sh -b --factory-startup -P deckkit.py -- $1 view $2 $3 2>&1 | grep -E "$F"; else mkdir -p raw/$1; cp plans/build/$1.json raw/$1/plan.json; ./blend.sh -b --factory-startup -P deckkit.py -- $1 bake $2 2>&1 | grep -E "$F" && { /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P backs.py -- $1 2>&1 | grep -E "BACKS|rror"; ./packing.sh ${PY:-python3} packdeck.py $1; }; fi
