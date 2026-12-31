cd /tmp/claude-0/s/818852894577/scratchpad/assiette
python3 -c "
import json
for s in json.load(open('tl.json'))['shots']:
    if s['n']!='Z':
        n=round(s['d']*12)+1; print(s['n'],n*$1//4,n*($1+1)//4)" | while read s a b; do bl/bin/python film.py $s $a,$b,1 $PWD/fr/ 6 800 --range < /dev/null 2>&1 | grep -aE "^T |Error"; done
