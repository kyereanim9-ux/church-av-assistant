import json
src=open('mains.py').read().split("if __name__")[0]; exec(src)
from mathutils import noise
POSE_DOIGTS=lambda k:(doigts(g,'R',0),doigts(d,'R',0))
pg.appliquer(grace(pg,12,tete=(20,-16,3),lat=0,mains=mains_grace(pg,g,1,0))); pd.appliquer(daniel_genou(pd,d,3,1,1)); POSE_DOIGTS(1); C.view_layer.update()
def prep_(a):
    v,f,k,n=main_mesh(a,'R'); B=a.rig.data.bones; b=a.body; gi={x.index:x.name for x in b.vertex_groups}; hb=[x.name for x in B if x.name.endswith('.R') and x.name.startswith(('wrist','metacarpal','finger'))]; ix={q:i for i,q in enumerate(hb)}
    e=b.evaluated_get(dg); m=e.to_mesh(); W=np.zeros((len(k),len(hb)))
    for r,i in enumerate(k):
        for w in m.vertices[i].groups:
            if gi[w.group] in ix: W[r,ix[gi[w.group]]]=w.weight
    e.to_mesh_clear(); W/=W.sum(1,keepdims=True); mp={i:r for r,i in enumerate(k)}; F=[tuple(mp[i] for i in q) for q in f]; P0=np.array([[*v[i],1] for i in k]); M0={q:np.array(a.rig.matrix_world@a.pb[q].matrix) for q in hb}; rel={q:np.array((a.rig.matrix_world@a.pb[B[q].parent.name].matrix).inverted()@a.rig.matrix_world@a.pb[q].matrix) for q in hb if q!='wrist.R'}
    return dict(W=W,F=F,P0=P0,M0=M0,rel=rel,hb=hb,par={q:B[q].parent.name for q in hb},n=[n[i] for i in k])
G_,D_=prep_(g),prep_(d)
def main_(H,c,X=np.eye(4)):   # c : 5 doigts x (base, bout), pouce en premier, plus écart du pouce
    M={}; A=[]
    for q in H['hb']:
        if q=='wrist.R': M[q]=X@H['M0'][q]
        else:
            M[q]=M[H['par'][q]]@H['rel'][q]
            if q.startswith('finger'): f,j=int(q[6]),int(q[8]); a=c[2*(f-1)] if j==1 else c[2*(f-1)+1]; M[q]=M[q]@np.array(Euler((R(a),0,R(c[10]) if f==1 and j==1 else 0)).to_matrix().to_4x4())
        A.append(M[q]@np.linalg.inv(H['M0'][q]))
    return np.einsum('vb,bij,vj->vi',H['W'],np.array(A),H['P0'])[:,:3]
piv=np.array(G_['M0']['wrist.R'][:3,3])
def X_(o,r): T=np.eye(4); T[:3,:3]=np.array(Euler([R(x) for x in r]).to_matrix()); T[:3,3]=piv+o-T[:3,:3]@piv; return T
def sd(V1,V2,F2):
    B=BVHTree.FromPolygons(V2.tolist(),F2); o=np.full(len(V1),.05)
    for i,p in enumerate(V1):
        h=B.find_nearest(p,.05)
        if h[0] is not None: o[i]=h[3]*(1 if (V(p)-h[0]).dot(h[1])>0 else -1)
    return o
nG=np.array([int(x[6]) if x.startswith('finger') else 0 for x in G_['n']])
def cout(x,det=False):
    vG=main_(G_,x[6:17],X_(x[:3]/100,x[3:6])); vD=main_(D_,x[17:28]); a=sd(vG,vD,D_['F']); b=sd(vD,vG,G_['F']); pen=(np.maximum(0,.0006-a)**2).sum()+(np.maximum(0,.0006-b)**2).sum(); ga=[max(0,a[nG==f].min()-.001) for f in range(2,6)]+[max(0,a[nG==0].min()-.001)]
    cg,cd=x[6:17],x[17:28]; nat=sum((cg[2*i]-cg[2*i+2])**2+(cg[2*i+1]-cg[2*i+3])**2+(cd[2*i]-cd[2*i+2])**2+(cd[2*i+1]-cd[2*i+3])**2 for i in range(1,4))*2e-6+((x[3:6]/15)**2).sum()*2e-4+((cg-N0)**2).sum()*3e-7+((cd-N1)**2).sum()*3e-7; lim=sum(max(0,-3-q)**2 for q in np.r_[cg[:10],cd[:10]])*1e-4
    c=pen*900+sum(q*q for q in ga)*6+nat+lim; return (c,min(a.min(),b.min())*1000,[round(q*1000,1) for q in ga]) if det else c
N0=np.array([8,10,14,16,14,18,15,20,16,20,0.]); N1=np.array([14,16,16,22,18,26,20,28,22,28,0.]); x=np.r_[0,0,2.5,0,0,0,N0,N1]; sg=np.r_[1.2,1.2,1.0,6,6,6,np.full(10,8),8,np.full(10,8),8]
print('départ',cout(x,True),flush=True); import time; t0=time.time(); rr=np.random.default_rng(int(os.environ.get('GR','1'))); best=cout(x); s=1.0; n=0; ok=0
while time.time()-t0<float(os.environ.get('DU','40')):
    m=rr.random(28)<.3; y=x+rr.standard_normal(28)*sg*s*m; c=cout(y); n+=1
    if c<best: x,best=y,c; s=min(1.2,s*1.25)
    else: s=max(.02,s*.985)
print(n,'fin',cout(x,True),np.round(x,1).tolist(),flush=True); json.dump([best,x.tolist()],open(f"opt{os.environ.get('GR','1')}.json",'w'))
