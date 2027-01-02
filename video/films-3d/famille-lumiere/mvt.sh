export HISTOIRE=an/demo.json TH=1 EXP=.65; mkdir -p an/m; for x in "$@"; do echo $x; done | xargs -P 2 -L 1 bash -c 'rm -f an/m/$0_*; timeout 110 ../assiette/bl/bin/python an/famille.py $0 $(seq -s, 0 8 70) $PWD/an/m/ 1 300 > an/m/$0.log 2>&1; grep -h "Error" an/m/$0.log'
for x in "$@"; do ffmpeg -v error -y -pattern_type glob -i "an/m/${x}_*.jpg" -vf "tile=9x1" -frames:v 1 an/m/p_$x.png; done
