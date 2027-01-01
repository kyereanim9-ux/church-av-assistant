# efface les joints noirs du mur extérieur (plan P5)
import cv2,glob,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
os.makedirs('hj_P5',exist_ok=True)
def f(p):
    i=cv2.imread(p); m=cv2.medianBlur(i,31); k=cv2.medianBlur(m,5).astype(int); mur=(k[...,2]>k[...,0]*1.12)&(k[...,2]>k[...,1]*1.15); mur=cv2.erode(mur.astype(np.uint8),np.ones((3,3)))
    h=i.shape[0]; cols=np.where((i.max(2)<250))[0]; g=i.max(2).astype(int); bh=cv2.morphologyEx(i.max(2),cv2.MORPH_BLACKHAT,np.ones((3,25),np.uint8)); M=((bh>14)&(mur>0)).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(M,connectivity=8); keep=np.zeros_like(M)
    for j in range(1,n):
        if s[j][3]>60 and s[j][2]<30 and (s[j][1]+s[j][3]<h*.20 or s[j][1]>h*.66): keep[l==j]=1
    keep[int(h*.2):int(h*.66)]=0; keep=cv2.dilate(keep,np.ones((9,7),np.uint8)); o=cv2.inpaint(i,keep,5,cv2.INPAINT_TELEA); cv2.imwrite('hj_P5/'+os.path.basename(p),o); return int(keep.sum())
with ProcessPoolExecutor(3) as e: print(list(e.map(f,sorted(glob.glob('hs_P5/*.png')))))
