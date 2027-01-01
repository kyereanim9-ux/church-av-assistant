cd /tmp/claude-0/s/818852894577/scratchpad/dg; rm -f an/o/?_000?.jpg an/o/fini
for w in R N; do TH=2 EXP=.45 ../assiette/bl/bin/python jeu3.py $w 0,1 $PWD/an/o/ 12 640 > an/o/$w.log 2>&1 & done; wait
python3 -c "
from PIL import Image;import glob
F=sorted(glob.glob('an/o/[RN]_*.jpg'));im=Image.new('RGB',(360*len(F),640))
for i,f in enumerate(F): im.paste(Image.open(f),(i*360,0))
im.save('an/p.png')"; echo > an/o/fini
