import cv2,glob,sys,numpy as np
# halo doux et image éclaircie, comme au montage
def halo(a):
    f=a.astype(np.float32); m=np.clip(f-195,0,60)*1.6; h=a.shape[0]; return np.clip(f+.55*cv2.GaussianBlur(m,(0,0),h*.008)+.45*cv2.GaussianBlur(m,(0,0),h*.03),0,255)
if __name__=='__main__':
    L=[]
    for f in sorted(glob.glob(sys.argv[1]+'/*.jpg')): a=cv2.resize(halo(cv2.imread(f)),(450,800)); L.append(255*(a/255)**.82)
    cv2.imwrite(sys.argv[2],np.hstack(L).astype(np.uint8))
