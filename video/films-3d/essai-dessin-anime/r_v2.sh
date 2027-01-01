cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>r.lock; flock -n 9 || exit; mkdir -p fb fm
for p in 1 2; do for w in 0 1; do (TH=2 Q=3 ../assiette/bl/bin/python marche.py joie $w,999,2 fm/ --r; TH=2 Q=3 ../assiette/bl/bin/python marche.py triste $w,999,2 fm/ --r) > rm$w.log 2>&1 9>&- & done; wait; done; bash mont_m.sh > montm.log 2>&1; echo FINI > mvt.fini
for p in 1 2; do for w in 0 1; do TH=2 Q=3 ../assiette/bl/bin/python film.py $(python3 -c "print(','.join(str(i) for i in range($w,351,2)))") fb/ > r$w.log 2>&1 9>&- & done; wait; done; echo FINI > priere.fini
bash mont.sh > mont.log 2>&1; echo FINI > montage.fini; bash ../v2/w3.sh 9>&-
