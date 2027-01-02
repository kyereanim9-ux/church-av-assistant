#!/bin/bash
# version 7 : nouveau corps de petit enfant
cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>n7.lock; flock -n 9 || exit; mkdir -p n7 n7h
part(){ for k in 1 2 3; do TH=2 W=720 Q=16 ../assiette/bl/bin/python plans7.py $1 $2 n7/ --r >> n7_$1.log 2>&1 && return; done; }
export -f part
for s in P1 P2 P3 P4 P5; do printf "$s 0,2\n$s 1,2\n"; done | xargs -P 2 -L 1 bash -c 'part $0 $1'
for s in P1 P2 P3 P4 P5; do cv/bin/python stable.py "n7/${s}_*.jpg" n7s_$s/ 2 9; cv/bin/python halo3.py n7s_$s n7h; done
bash mont_n7.sh; echo ok > n7.fini
