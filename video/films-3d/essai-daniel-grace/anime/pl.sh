cd /tmp/claude-0/s/818852894577/scratchpad/dg; mkdir -p $1; rm -f $1/fini
xargs -P 2 -L 1 bash -c 'DIT=1 TH=2 EXP=${EXP:-.8} ../assiette/bl/bin/python jeu3.py $0 $1 '$PWD/$1'/ 8 '${RS:-640}' > '$1'/$0.log 2>&1'
echo > $1/fini
