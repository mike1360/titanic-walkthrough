# quality -> bake, pack, compress
B=./blend.sh; P=${PY:-python3}
$B -b stair.blend -P bake.py -- $1 2>&1 | grep -E "SPLIT|TRIM|BAKED|DONE|Error|line " ; $P pack.py raw & (cd ../web_next && npx gltf-transform meshopt ../blender/raw/ship.glb public/ship/ship.glb --level medium 2>&1 | grep -E "info: ship|rror") & wait
$P lampjson.py
