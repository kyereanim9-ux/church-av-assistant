cd /tmp/claude-0/s/818852894577/scratchpad/v2
exec 9>w3.lock; flock -n 9 || exit
one(){ set -- $1; n=0; for i in $(seq ${2%,*} $((${2#*,}-1))); do [ -s $(printf "f3/%s_%04d.jpg" $1 $i) ] || n=1; done; [ $n = 0 ] && exit; ../assiette/bl/bin/python jeu.py $1 $2 $PWD/f3/ 3 1920 --range --un > logs3/$1_$2.log 2>&1; }; export -f one
for r in 1 2; do xargs -a jobs3.txt -d '\n' -P 4 -I{} bash -c 'one "{}"' 9>&-; done; echo FINI > fini3.txt
