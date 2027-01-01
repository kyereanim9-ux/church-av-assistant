#!/bin/bash
# attend la fin de l'autre calcul, puis images finales ; reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/dg; exec 9>hd.lock; flock -n 9 || exit; mkdir -p hd
while [ ! -f ../toon/hd.fini ]; do sleep 30; done
for p in "0 4" "2 4" "1 2"; do for s in "A1 82" "D1 58" "L1 56" "G1 70" "M1 46" "F1 87"; do echo "$s $p"; done; done | xargs -P 2 -L 1 bash -c 'for k in 1 2 3; do TH=2 ../assiette/bl/bin/python jeu_hd.py $0 $(seq -s, $2 $3 $1) $PWD/hd/ 4 1920 --r >> hd_$0.log 2>&1 && break; done'
for s in A1 D1 L1 G1 M1 F1; do ../toon/cv/bin/python ../toon/stable.py "hd/${s}_*.jpg" hs_$s/ 3 9; done
bash mont.sh; echo ok > hd.fini
