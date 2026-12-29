cd "$(dirname "$0")"; /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup -P build.py 2>&1 | grep -E "TRIS|FLIPPED|volume|Error|line " && zsh ship.sh ${1:-.55}
