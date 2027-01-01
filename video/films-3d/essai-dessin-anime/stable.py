# Stabilise le bruit : chaque image est moyennée avec ses voisines, recalées sur le mouvement (rien n'est inventé, aucune image ajoutée)
import cv2,sys,glob,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
def flot(a,b): 
    g=[cv2.cvtColor(cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY) for x in(a,b)]; d=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); f=d.calc(g[0],g[1],None); return cv2.resize(f,(a.shape[1],a.shape[0]))*2
def warp(b,f): h,w=f.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); return cv2.remap(b,x+f[...,0],y+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
def une(a):
    F,i,out,r,s=a; c=cv2.imread(F[i]); C=c.astype(np.float32); S=C.copy(); W=np.ones(c.shape[:2],np.float32); cb=cv2.GaussianBlur(C,(0,0),2)
    for j in range(max(0,i-r),min(len(F),i+r+1)):
        if j==i: continue
        b=cv2.imread(F[j]); w=warp(b,flot(c,b)).astype(np.float32); d=np.abs(cv2.GaussianBlur(w,(0,0),2)-cb).max(2); k=np.exp(-(d/s)**2); S+=w*k[...,None]; W+=k
    cv2.imwrite(out+os.path.basename(F[i])[:-4]+'.png',np.clip(S/W[...,None],0,255).astype(np.uint8),[cv2.IMWRITE_PNG_COMPRESSION,1])
def mesure(F):
    v=[]
    for i in range(len(F)-1): a,b=cv2.imread(F[i]),cv2.imread(F[i+1]); w=warp(b,flot(a,b)); d=np.abs(w.astype(float)-a).mean(2); v.append((np.median(d),d.mean(),np.percentile(d,90)))
    return np.mean(v,0).round(2)
if __name__=='__main__':
    pat,out,r,s=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); F=sorted(glob.glob(pat)); os.makedirs(out,exist_ok=True); cv2.setNumThreads(1)
    with ProcessPoolExecutor(4) as e: list(e.map(une,[(F,i,out,r,s) for i in range(len(F))]))
    if '--m' in sys.argv: print('avant',mesure(F),'après',mesure(sorted(glob.glob(out+'*.png'))))
