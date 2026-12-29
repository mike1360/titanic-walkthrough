#!/bin/zsh
# view.sh <room> <quality .1 to .4> [view,view]: stills to out/<room>_<view>.jpg
cd "$(dirname "$0")"; ./blend.sh -b --factory-startup -P rooms/$1.py -- view ${2:-.2} $3 2>&1 | grep -E "FLIPPED  |TRIS|VIEW|Error|error|line |  i_" | tail -40
