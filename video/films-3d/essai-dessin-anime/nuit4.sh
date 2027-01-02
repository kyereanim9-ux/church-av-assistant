#!/bin/bash
# version 4 : nouvelle marche d'enfant (plans P1 à P3), reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>n4.lock; flock -n 9 || exit; mkdir -p n4
for p in "0,4" "2,4" "1,2"; do for s in P3 P2 P1; do for k in 1 2 3; do TH=${TH:-2} W=720 Q=16 ../assiette/bl/bin/python plans4.py $s $p n4/ --r >> n4_$s.log 2>&1 && break; done; done; done
echo ok > n4.fini
