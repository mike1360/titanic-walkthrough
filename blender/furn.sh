#!/bin/zsh
# furn.sh piece|style <module> <name,name*,all> <quality>: pictures to out/furn_<name>.jpg and furn_<name>_b.jpg
cd "$(dirname "$0")"; ./blend.sh -b --factory-startup -P furnview.py -- $1 $2 "$3" ${4:-.15} 2>&1 | grep -E "VIEW|Error|error|line |  i_|TRIS|FLIPPED  " | tail -60
