# essais : ess.sh plan:image plan:image ... (2 à la fois, petite taille)
export HISTOIRE=${HISTOIRE:-an/demo.json} TH=1 EXP=.65; for x in "$@"; do echo ${x%:*} ${x#*:}; done | xargs -P 2 -L 1 bash -c 'timeout 200 ../assiette/bl/bin/python an/famille.py $0 $1 $PWD/an/f/ 4 ${RES:-560} > an/f/$0.log 2>&1; grep -h "Error\|^T " an/f/$0.log'
