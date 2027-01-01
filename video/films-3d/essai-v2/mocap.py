# Mouvements de vraies personnes (ACCAD, Ohio State University, CC BY 3.0) -> positions et rotations dans le repère Blender (z en haut, mètres)
import numpy as np,re,glob
def rx(a,ax):
    c,s=np.cos(a),np.sin(a); z=np.zeros_like(a); o=z+1
    return np.stack({'X':[o,z,z,z,c,-s,z,s,c],'Y':[c,z,s,z,o,z,-s,z,c],'Z':[c,-s,z,s,c,z,z,z,o]}[ax],-1).reshape(-1,3,3)
K=np.array([[1,0,0],[0,0,-1],[0,1,0.]])
def lire(nom,fps=24,base='../mocap'):
    p=glob.glob(f'{base}/**/{nom}.bvh',recursive=True)[0]; s=open(p,errors='ignore').read(); h,m=s.split('MOTION'); J=[];st=[];cur=None
    for l in h.splitlines():
        w=l.split()
        if not w: continue
        if w[0] in('ROOT','JOINT','End'): cur=dict(n=w[1] if w[0]!='End' else J[st[-1]]['n']+'_fin',p=st[-1] if st else -1,ch=[]); J.append(cur)
        elif w[0]=='{': st.append(len(J)-1)
        elif w[0]=='}': st.pop()
        elif w[0]=='OFFSET': cur['o']=np.array([float(x) for x in w[1:4]])
        elif w[0]=='CHANNELS': cur['ch']=w[2:]
    dt=float(re.search(r'Frame Time:\s*([\d.eE-]+)',m)[1]); D=np.array([[float(x) for x in l.split()] for l in m.split('Frame Time:')[1].splitlines()[1:] if l.strip()])
    P={};Q={};i=0;n=len(D)
    for j in J:
        o=np.tile(j['o'],(n,1)); M=np.tile(np.eye(3),(n,1,1))
        for c in j['ch']:
            v=D[:,i]; i+=1
            if c.endswith('position'): o[:,'XYZ'.index(c[0])]=v
            else: M=M@rx(np.radians(v),c[0])
        if j['p']<0: P[j['n']],Q[j['n']]=o,M
        else: a=J[j['p']]['n']; P[j['n']]=P[a]+np.einsum('nij,nj->ni',Q[a],o); Q[j['n']]=Q[a]@M
    t=np.arange(0,(n-1)*dt,1/fps)/dt; a=t.astype(int); f=(t-a)
    for k in P: x=P[k]@K.T/100; P[k]=x[a]*(1-f[:,None])+x[np.minimum(a+1,n-1)]*f[:,None]
    for k in Q:
        x=K@Q[k]@K.T; y=x[a]*(1-f[:,None,None])+x[np.minimum(a+1,n-1)]*f[:,None,None]; u,_,v=np.linalg.svd(y); Q[k]=u@v
    return P,Q
def nrm(x): return x/np.linalg.norm(x,axis=-1,keepdims=True)
def repere(prim,sec):   # z=prim, x≈sec
    z=nrm(prim); y=nrm(np.cross(z,sec)); x=np.cross(y,z); return np.stack([x,y,z],-1)
def lisse(x,s):
    r=int(3*s)+1; k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); y=np.pad(x,[(r,r)]+[(0,0)]*(x.ndim-1),'edge'); return np.stack([np.convolve(y[:,i],k,'valid') for i in range(y.shape[1])],1)
if __name__=='__main__':
    import sys; from PIL import Image,ImageDraw
    L=[('Hips','Spine1'),('Spine1','Neck'),('Neck','Head'),('Head','Head_fin')]+[(a+x,a+y) for a in('Left','Right') for x,y in(('Arm','ForeArm'),('ForeArm','Hand'),('UpLeg','Leg'),('Leg','Foot'),('Foot','ToeBase'))]+[('LeftArm','RightArm'),('LeftUpLeg','RightUpLeg')]
    im=Image.new('RGB',(1600,230*len(sys.argv[1:])),'white'); d=ImageDraw.Draw(im)
    for r,n in enumerate(sys.argv[1:]):
        P,Q=lire(n); N=len(P['Hips']); d.text((5,230*r+4),f"{n} {N/24:.1f}s dep {np.round(P['Hips'][-1]-P['Hips'][0],1)} bassin {P['Hips'][0,2]:.2f}",fill='red')
        for i in range(16):
            f=int(i*(N-1)/15); c=P['Hips'][f]; fw=np.cross(P['LeftUpLeg'][0]-P['RightUpLeg'][0],[0,0,1]); fw/=np.linalg.norm(fw); sd=np.cross([0,0,1],fw); v=.8*sd+.6*fw
            for a,b in L: q=[(50+100*i+float((P[k][f]-c)@v)*85,230*r+215-float(P[k][f][2])*105) for k in(a,b)]; d.line(q,fill='blue' if 'Left' in a else 'black',width=3)
    im.save('mc.png')
