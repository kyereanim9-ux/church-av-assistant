import cv2,glob,sys,os; from col import halo; os.makedirs(sys.argv[2],exist_ok=True)
for f in sorted(glob.glob(sys.argv[1]+'/*.png')): cv2.imwrite(sys.argv[2]+'/'+os.path.basename(f),halo(cv2.imread(f)).astype('uint8'))
