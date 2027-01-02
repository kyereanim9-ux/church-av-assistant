# vérifie que le bras opposé avance avec la jambe (corrélation attendue : proche de -1)
import re,math,numpy as np
s=open('an/famille.py').read(); from math import *
R=math.radians
def rM(ax,d):
    a=R(d);c,n=cos(a),sin(a); return np.array({'X':[[1,0,0],[0,c,-n],[0,n,c]],'Y':[[c,0,n],[0,1,0],[-n,0,c]],'Z':[[c,-n,0],[n,c,0],[0,0,1]]}[ax])
ENF=float(re.search(r'^ENF=([.\d]+)',s,re.M)[1]); i=s.index('sm5=lambda'); j=s.index('GE=dict('); exec(s[i:j])
H={k:[] for k in('Left','Right')}; F={k:[] for k in H}
for t in np.arange(.6,1.9,1/24):
    f=e_marcher(t,3,dist=1.5); h=np.array(f['hip'])
    for k in H: F[k].append(h[1]-f['pieds'][k][0][1]); H[k].append(-f['mains'][k][0][1])
for k in H: print(k,'même côté',round(float(np.corrcoef(F[k],H[k])[0,1]),2),'balancement pied',round(np.ptp(F[k])*ENF*100),'cm, main',round(np.ptp(H[k])*ENF*100),'cm')
