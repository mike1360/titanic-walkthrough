#!/bin/zsh
# blend.sh <arguments for Blender>: waits for one of two places, so several builders can share the graphics chip.
# While the owner's own film render (render4k.py) uses the chip there is only one place.
# With the display asleep, Blender on a Mac can stop dead at its first picture until the display wakes. If it uses no processor time for a minute and a half, the display is woken for a moment.
L=${TMPDIR:-/tmp}/titanic-blender; mkdir -p $L; slot=; B=; W=; small=
light() { case " $1 " in *furnview.py*|*' view '*|*zz_batch*) [ ! -d $L/p ] && [ $(memory_pressure 2>/dev/null | awk '/free percentage/{print int($NF)}') -gt 22 ] && echo 3;; esac }   # a third place for stills and small tests, while there is memory to spare
while [ -z "$slot" ]; do for i in $(pgrep -f render4k.py >/dev/null && echo 1 || echo 1 2 $(light "$*")); do if mkdir $L/$i 2>/dev/null; then echo $$ > $L/$i/pid; slot=$i; break; else p=$(cat $L/$i/pid 2>/dev/null); [ -n "$p" ] && ! kill -0 $p 2>/dev/null && rm -rf $L/$i; fi; done; [ -z "$slot" ] && sleep 2; done
trap 'rm -rf $L/$slot; [ -n "$W" ] && kill $W 2>/dev/null' EXIT
trap '[ -n "$B" ] && kill $B 2>/dev/null; exit 143' INT TERM
/Applications/Blender.app/Contents/MacOS/Blender "$@" &
B=$!
( last=x; same=0; while kill -0 $B 2>/dev/null; do sleep 15; c=$(ps -o cputime= -p $B 2>/dev/null); if [ "$c" = "$last" ]; then same=$((same+1)); else same=0; fi; last=$c; if [ $same -ge 6 ]; then echo "blend.sh: no progress, waking the display" >&2; caffeinate -u -t 3; same=0; fi; done ) &
W=$!
wait $B; exit $?
