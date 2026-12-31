cd /tmp/claude-0/s/818852894577/scratchpad/v2
one(){ set -- $1; ../assiette/bl/bin/python jeu.py $1 $2 $PWD/ff/ 10 800 --range --un > logs/$1_$2.log 2>&1; }; export -f one
for r in 1 2; do xargs -a jobs.txt -d '\n' -P 4 -I{} bash -c 'one "{}"'; done; echo FINI > fini.txt
