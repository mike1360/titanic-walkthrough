#!/bin/zsh
# room id, quality -> light, pack, compress
cd "$(dirname "$0")"; ./blend.sh -b --factory-startup -P rooms/$1.py -- bake $2 2>&1 | grep -E "FLIPPED|WALK|TRIS|LIGHTMAP|FILE|HEALED|DONE|Error|line " ; /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P backs.py -- $1 2>&1 | grep -E "BACKS|rror"; ./packing.sh ${PY:-python3} packroom.py $1
