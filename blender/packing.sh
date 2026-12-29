#!/bin/zsh
# packing.sh <command ...>: one packing job at a time, and only while there is memory to spare. While it runs, blend.sh keeps its third place shut.
L=${TMPDIR:-/tmp}/titanic-blender; mkdir -p $L
while ! mkdir $L/p 2>/dev/null; do p=$(cat $L/p/pid 2>/dev/null); [ -n "$p" ] && ! kill -0 $p 2>/dev/null && rm -rf $L/p; sleep .7; done
echo $$ > $L/p/pid; trap 'rm -rf $L/p' EXIT; trap 'exit 143' INT TERM
for i in {1..90}; do [ $(memory_pressure 2>/dev/null | awk '/free percentage/{print int($NF)}') -gt 26 ] && break; sleep 2; done
"$@"
