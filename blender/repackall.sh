#!/bin/zsh
# repackall.sh: packs every lit room and section again, except those named in keep/queue.txt that are still waiting for new light
cd "$(dirname "$0")"; wait_=($(python3 - <<'P'
done={l.split()[1]+' '+l.split()[2] for l in open('../keep/queue_done.txt') if ' ok ' in l}; print(' '.join(l.split()[0] for l in open('../keep/queue.txt') if l.strip() and ' '.join(l.split()[:2]) not in done))
P
)); echo "waiting for light: $wait_"; for r in palm gym b64 baths boiler third prom; do (( ${wait_[(Ie)$r]} )) && continue; [ -f raw/$r/lm.npy ] || continue; ${PY:-python3} packroom.py $r > out/pack_$r.txt 2>&1; echo "$(date +%H:%M) $r exit $? $(grep -i -m1 error out/pack_$r.txt | cut -c1-120)"; done
S=(); for d in raw/deck*/; do s=${${d%/}##*/}; [ $s = deckC3 ] && continue; (( ${wait_[(Ie)$s]} )) && continue; S+=$s; done; ./repack.sh $S
