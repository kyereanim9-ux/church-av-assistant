#!/bin/bash
# version 3 : attend Daniel et Grace, puis calcule toutes les images (720p, 4 fois plus de finesse) ; reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>n3.lock; flock -n 9 || exit; mkdir -p n3
while [ ! -f ../dg/hd.fini ]; do sleep 30; done
for p in "0,4" "2,4" "1,2"; do for s in P1 P2 P3 P4 P5; do echo "$s $p"; done; done | xargs -P 2 -L 1 bash -c 'for k in 1 2 3; do TH=2 W=720 Q=16 ../assiette/bl/bin/python plans3.py $0 $1 n3/ --r >> n3_$0.log 2>&1 && break; done'
for s in P1 P2 P3 P4 P5; do cv/bin/python stable.py "n3/${s}_*.jpg" n3s_$s/ 2 9; cv/bin/python halo3.py n3s_$s n3h; done
bash mont_n3.sh; echo ok > n3.fini
