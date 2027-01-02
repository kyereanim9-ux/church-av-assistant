# Plan de la fenetre : lisse le grain des flocons proches sans toucher au personnage ni aux traits nets
import cv2,numpy as np,glob,sys
from concurrent.futures import ThreadPoolExecutor
def fix(im):
    f=im.astype(np.float32); med=cv2.GaussianBlur(cv2.medianBlur(im,5),(0,0),2.2).astype(np.float32)
    g=cv2.cvtColor(im,6).astype(np.float32)
    loc=cv2.GaussianBlur(g,(0,0),5); flat=np.abs(cv2.GaussianBlur(g,(0,0),3)-loc)     # structure = difference de moyennes
    hsv=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),5),cv2.COLOR_BGR2HSV)
    ok=((hsv[...,0]>92)&(hsv[...,0]<135)&(hsv[...,1]<110)&(hsv[...,1]>18)&(flat<3.2)).astype(np.float32)
    ok=cv2.erode(ok,np.ones((7,7)));m=cv2.GaussianBlur(ok,(0,0),3)[...,None]
    sm=cv2.GaussianBlur(im,(0,0),3.2).astype(np.float32)
    return np.clip(f*(1-m)+sm*m,0,255).astype(np.uint8),ok
if __name__=="__main__":
    if sys.argv[1:]==["tout"]:
        def un(p): cv2.imwrite(p.replace("n7h","n7n"),fix(cv2.imread(p))[0])
        list(ThreadPoolExecutor(4).map(un,sorted(glob.glob("n7h/P5_*.png"))))
    else:
        i=cv2.imread("n7h/P5_0070.png");o,k=fix(i);y,x=slice(330,720),slice(60,620)
        cv2.imwrite("n5.jpg",np.vstack([i[y,x],o[y,x],cv2.cvtColor((k*255).astype(np.uint8),8)[y,x]]),[1,96])
