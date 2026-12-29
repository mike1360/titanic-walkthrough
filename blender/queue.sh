#!/bin/zsh
# queue.sh [workers]: lights everything listed in keep/queue.txt at final quality, one or two at a time, and goes on where it stopped.
# A line is "<deck section or room> <quality>", the first ones first; add lines while it runs. Each one is tried once: results in keep/queue_done.txt, logs in out/light_<name>.txt. To stop after the current ones: touch keep/queue_stop
cd "$(dirname "$0")"; K=../keep; D=$K/queue_done.txt; C=$K/queue_claims; mkdir -p $C; touch $D $K/queue.txt; rm -f $K/queue_stop
one() { local n=$1 q=$2 s=$SECONDS e; if [[ $n == deck* || $n == orlop* || $n == tank* ]]; then ./deck.sh $n $q > out/light_$n.txt 2>&1; else ./room.sh $n $q > out/light_$n.txt 2>&1; fi; e=$?; if [ $e -eq 0 ] && grep -qE "DONE" out/light_$n.txt && ! grep -E "Error|rror:" out/light_$n.txt | grep -qvE "MTLCommandBuffer|Insufficient Memory"; then e=ok; else e="FAILED"; fi; echo "$(date +%H:%M) $n $q $e $((SECONDS-s)) s" >> $D; }
work() { while true; do [ -e $K/queue_stop ] && break; n=; while read -r a q r; do [ -z "$a" ] && continue; [[ $a == \#* ]] && continue; mkdir "$C/$a@$q" 2>/dev/null && { n=$a; break; }; done < $K/queue.txt; [ -z "$n" ] && break; one $n $q; done; }
for w in $(seq 1 ${1:-1}); do work & done; wait; echo "queue: $(grep -c ' ok ' $D) lit, $(grep -c FAILED $D) failed"
