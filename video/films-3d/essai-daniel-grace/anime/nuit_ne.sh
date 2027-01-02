#!/bin/bash
# Daniel et Grace, style animé : attend la petite fille, calcule (720p, 12 échantillons), reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/dg; exec 9>ne.lock; flock -n 9 || exit; mkdir -p ne

for p in "0 4" "2 4" "1 2"; do for s in "A1 82" "D1 58" "L1 56" "G1 70" "M1 46" "F1 50" "S1 36"; do echo "$s $p"; done; done | xargs -P 1 -L 1 bash -c 'for k in 1 2 3; do TH=2 EXP=.65 ../assiette/bl/bin/python jeu4.py $0 $(seq -s, $2 $3 $1) $PWD/ne/ 12 1280 --r >> ne_$0.log 2>&1 && break; done'
for s in A1 D1 L1 G1 M1 F1 S1; do ../toon/cv/bin/python ../toon/stable.py "ne/${s}_*.jpg" nes_$s/ 2 9; (cd ../toon; cv/bin/python halo3.py ../dg/nes_$s ../dg/neh); done
bash mont_ne.sh; echo ok > ne.fini
