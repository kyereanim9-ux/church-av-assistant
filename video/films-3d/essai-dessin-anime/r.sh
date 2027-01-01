cd /tmp/claude-0/s/818852894577/scratchpad/toon; exec 9>r.lock; flock -n 9 || exit; mkdir -p f
for p in 1 2; do for w in 0 1; do TH=2 Q=3 ../assiette/bl/bin/python film.py $(python3 -c "print(','.join(str(i) for i in range($w,351,2)))") f/ > r$w.log 2>&1 9>&- & done; wait; done; echo FINI > r.fini
