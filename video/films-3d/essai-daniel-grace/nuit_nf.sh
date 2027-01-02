#!/bin/bash
# Daniel et Grace, style animé : attend la petite fille, calcule (720p, 12 échantillons), reprend où il s'est arrêté
cd /tmp/claude-0/s/818852894577/scratchpad/dg; exec 9>nf.lock; flock -n 9 || exit; mkdir -p nf nfh
until [ -f ../toon/n7.fini ] || ! pgrep -f nuit7.sh >/dev/null; do sleep 20; done

for p in "0 4" "2 4" "1 2"; do for s in "A1 82" "D1 58" "L1 56" "G1 70" "M1 46" "F1 50" "S1 36"; do echo "$s $p"; done; done | xargs -P 2 -L 1 bash -c 'for k in 1 2 3; do TH=2 EXP=.65 ../assiette/bl/bin/python jeu5.py $0 $(seq -s, $2 $3 $1) $PWD/nf/ 12 1280 --r >> nf_$0.log 2>&1 && break; done'
for s in A1 D1 L1 G1 M1 F1 S1; do ../toon/cv/bin/python ../toon/stable.py "nf/${s}_*.jpg" nfs_$s/ 2 9; (cd ../toon; cv/bin/python halo3.py ../dg/nfs_$s ../dg/nfh); done
bash mont_nf.sh; echo ok > nf.fini
