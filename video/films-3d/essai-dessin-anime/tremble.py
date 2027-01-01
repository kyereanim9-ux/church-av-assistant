import cv2,glob,numpy as np,sys
sys.path.insert(0,'.'); from stable import flot,warp
for p,d in (('hs_P1/P1_*.png','P1'),('hs_P2/P2_*.png','P2'),('hs_P3/P3_*.png','P3'),('hs_P4/P4_*.png','P4'),('hj_P5/P5_*.png','P5')):
    F=sorted(glob.glob(p)); M=0; n=0
    for i in range(0,len(F)-1,4):
        a,b=[cv2.resize(cv2.imread(x),(540,960),interpolation=cv2.INTER_AREA) for x in(F[i],F[i+1])]
        M=M+np.abs(warp(b,flot(a,b)).astype(float)-a).mean(2); n+=1
    M/=n; h=cv2.applyColorMap(np.clip(M*25,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)
    cv2.imwrite(f'vu/t_{d}.png',np.hstack([cv2.convertScaleAbs(a,alpha=1.5),h]))
import subprocess
