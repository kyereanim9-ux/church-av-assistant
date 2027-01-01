import json; from mocap import *
P,Q=lire('Male1_B19_WalkToPickUpBox_Working'); i0=int(.4*24); P={k:v[i0:int(8.2*24)] for k,v in P.items()}; R=[]
for s in('Left','Right'):
    z=P[s+'Foot'][:,2]; v=np.r_[0,np.linalg.norm(np.diff(P[s+'Foot'][:,:2],axis=0),axis=1)*24]; f=v>.35
    R+=[i/24 for i in range(1,len(f)) if f[i-1] and not f[i]]
ip=5.208; L=[]
for a,b,t0 in((0,2.3,0),(ip-3.3,1.9,2.3),(ip-1.0,3.1,4.2)): L+=[round(t0+x-a,2) for x in R if a<=x<a+b]
L=sorted(L); L=[x for i,x in enumerate(L) if i==0 or x-L[i-1]>.15]; print(L); json.dump(L,open('pas.json','w'))
