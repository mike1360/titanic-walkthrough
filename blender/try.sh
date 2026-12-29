#!/bin/zsh
# try.sh <room> <quality .08 to .2>: quick light bake into the trial site (port 5393)
cd "$(dirname "$0")"; export PUB=public_try; D=../web_next/$PUB/$1; [ -L $D ] && rm $D; ./blend.sh -b --factory-startup -P rooms/$1.py -- bake ${2:-.1} 2>&1 | grep -E "FLIPPED  |TRIS|LIGHTMAP|FILE|HEALED|DONE|Error|line "; ${PY:-python3} packroom.py $1
