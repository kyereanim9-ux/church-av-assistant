import cv2,glob,os,shutil
from neige import corrige
os.makedirs("n7n",exist_ok=True)
for f in sorted(glob.glob("n7h/P?_*.png")):
    o="n7n/"+os.path.basename(f)
    if os.path.basename(f)[:2] in("P3","P4"): cv2.imwrite(o,corrige(cv2.imread(f)))
    else: shutil.copy(f,o)
