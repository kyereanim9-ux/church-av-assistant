cd /tmp/claude-0/s/818852894577/scratchpad/v2; B=../assiette/bl/bin/python; i=0
for r in "S1 0,87" "S2 0,65" "S3 0,84" "S3 84,168"; do set -- $r; i=$((i+1)); $B jeu.py $1 $2 $PWD/fr/ 12 800 --range --un > g$i.log 2>&1 & done; wait; echo FINI > fini.txt
