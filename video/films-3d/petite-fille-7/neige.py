# Adoucit les flocons flous granuleux : seulement dans le ciel bleu de la fenetre
import sys,cv2,numpy as np
def corrige(im,dbg=False):
    h=cv2.cvtColor(cv2.GaussianBlur(im,(0,0),9),cv2.COLOR_BGR2HSV).astype(int)
    b=cv2.GaussianBlur(im,(0,0),9).astype(int)
    # ciel : bleu net, zone haute/droite ; le mur bleu est uni donc sans risque s'il est touche
    sky=((h[...,0]>100)&(h[...,0]<122)&(h[...,1]>70)).astype(np.uint8)*255
    n,l,s,_=cv2.connectedComponentsWithStats(sky)
    sky=cv2.erode(sky,np.ones((15,15),np.uint8))
    H,W=sky.shape
    sky[int(H*.45):]=0
    m=cv2.GaussianBlur(sky,(0,0),5).astype(np.float32)[...,None]/255
    f=cv2.GaussianBlur(im,(0,0),4)
    o=(im*(1-m)+f*m).astype(np.uint8)
    return (o,sky) if dbg else o
if __name__=="__main__":
    for a,b in zip(sys.argv[1::2],sys.argv[2::2]): cv2.imwrite(b,corrige(cv2.imread(a)),[1,97])
