#!/bin/zsh
# repack.sh <section> ...: packs lit sections again (after a change in packdeck.py, clean.py, soften.py), one at a time, without lighting them
cd "$(dirname "$0")"; for s in "$@"; do [ -f raw/$s/lm.npy ] && [ -f raw/$s/room.glb ] || { echo "$s: no raw light"; continue; }; t=$SECONDS; nice -n 5 ${PY:-python3} packdeck.py $s > out/pack_$s.txt 2>&1; echo "$(date +%H:%M) $s exit $? $((SECONDS-t)) s $(grep -o 'light moved by [0-9.]*%' out/pack_$s.txt) $(grep -i -m1 'error' out/pack_$s.txt | cut -c1-120)"; done
