#!/bin/bash
# image finale : 1 sur 4 d'abord, puis tout ; reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>hd.lock; flock -n 9 || exit; mkdir -p hd
for p in "0,4" "2,4" "1,2"; do for s in P1 P2 P3 P4 P5; do echo "$s $p"; done; done | xargs -P 2 -L 1 bash -c 'for k in 1 2 3; do TH=2 W=1080 Q=4 ../assiette/bl/bin/python plans_hd.py $0 $1 hd/ --r >> hd_$0.log 2>&1 && break; done'
# contrôle anti-pixels, par plan, puis montage
for s in P1 P2 P3 P4 P5; do cv/bin/python stable.py "hd/${s}_*.jpg" hs_$s/ 3 9; done
bash mont2.sh; echo ok > hd.fini
