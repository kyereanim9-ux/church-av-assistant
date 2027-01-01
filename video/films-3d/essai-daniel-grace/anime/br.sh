cd /tmp/claude-0/s/818852894577/scratchpad/dg; mkdir -p an/br; rm -f an/br/fini
printf 'L1 56\nM1 46\nG1 70\nF1 87\nD1 58\nA1 82\n' | xargs -P 2 -L 1 bash -c 'DIT=1 TH=2 EXP=.65 ../assiette/bl/bin/python jeu3.py $0 $(seq -s, 0 3 $1) $PWD/an/br/ 5 400 --r > an/br/$0.log 2>&1'
echo > an/br/fini
