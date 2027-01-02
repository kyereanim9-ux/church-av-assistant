# trouve où poser chaque main : la paume et les doigts touchent la cuisse (ou la jupe, ou l'autre main) sans entrer dedans
import sys; QUOI=sys.argv[1]; sys.argv=['x','A1','0','x/','1','100']
s=open('jeu5.py').read(); s=s[:s.index('shot,fr,out')]; exec(s)
from mathutils.bvhtree import BVHTree
T,g,d,pg,pd=couple(.5)
def sommets(a,test):   # sommets et faces, repère du personnage
    C.view_layer.update(); dg=C.evaluated_depsgraph_get(); I=a.rig.matrix_world.inverted(); vs=[];fs=[]
    for o in test:
        e=o.evaluated_get(dg); m=e.to_mesh(); M=I@e.matrix_world; n=len(vs); vs+=[M@v.co for v in m.vertices]; fs+=[tuple(i+n for i in p.vertices) for p in m.polygons]; e.to_mesh_clear()
    return vs,fs
def main_(a,sd):
    C.view_layer.update(); dg=C.evaluated_depsgraph_get(); I=a.rig.matrix_world.inverted(); b=a.body; e=b.evaluated_get(dg); m=e.to_mesh(); gi={x.index:x.name for x in b.vertex_groups}; M=I@e.matrix_world; V_=[];N_=[];ix={};F=[]
    for v in m.vertices:
        w=max(((w.weight,gi[w.group]) for w in v.groups if gi[w.group] in a.rig.data.bones),default=(0,''))[1]
        if w.endswith('.'+sd) and w.startswith(('wrist','finger','metacarpal')): ix[v.index]=len(V_); V_.append(M@v.co); N_.append(int(w[6]) if w.startswith('finger') else 0)
    F=[tuple(ix[i] for i in p.vertices) for p in m.polygons if all(i in ix for i in p.vertices)]; e.to_mesh_clear(); return np.array(V_),np.array(N_),F
def rot(P,sd,fd,pn):
    h=P.h; f0=(h('finger3-1.'+sd)-h('wrist.'+sd)).normalized(); t0=(h('finger2-1.'+sd)-h('finger5-1.'+sd)); n0=f0.cross(t0).normalized()*(-1 if sd=='L' else 1); F=lambda f,n:(lambda f,n:Matrix((f,n,f.cross(n))).transposed())(f.normalized(),(n-f.normalized()*n.dot(f.normalized())).normalized()); return F(V(fd),-V(pn))@F(f0,n0).transposed()
def poser(a,P,sd,pose,w,fd,pn,pole,B,curl=10,haut=.25,it=2200,dpos=(.02,.03),up=V((0,0,1))):
    """pose(mains) applique la pose ; B : surface d'appui ; renvoie (poignet, doigts, paume)"""
    pose({sd:(V(w),V(fd),V(pn),V(pole))}); doigts(a,sd,curl); C.view_layer.update(); w0=V(a.pb['wrist.'+sd].head); R0=np.array(rot(P,sd,fd,pn)); vs,nn,F=main_(a,sd); L=(vs-np.array(w0))@R0   # repère de la main
    rr=np.random.default_rng(3); sel=rr.permutation(len(L))[:420]; L=L[sel]; nn_=nn[sel]; U=np.array(up)
    def jeu(x):
        Rr=np.array(Euler([R(q) for q in x[3:6]]).to_matrix())@R0; v=L@Rr.T+np.array(w)+x[:3]; c=np.full(len(v),np.nan)
        for i,p in enumerate(v):
            q=V(p)+up*haut; h=B.ray_cast(q,-up,haut+.2)
            if h[0] is not None: c[i]=(V(p)-h[0]).dot(up)
        return c
    def cout(x,det=False):
        c=jeu(x); ok=~np.isnan(c); pen_=0; mi=[np.nanmin(c[nn_==f]) if ok[nn_==f].any() else .15 for f in range(6)]; pen=np.minimum(0,np.where(ok,c,1)-.001); k=(pen**2).sum()*400+sum((max(0,m-.002))**2*(4 if f==0 else 1.6) for f,m in enumerate(mi))*60+((x[0]/dpos[0])**2+(x[1]/dpos[1])**2)*1e-3+((x[3:]/14)**2).sum()*1.5e-3
        return (k,[round(m*1000,1) for m in mi]) if det else k
    x=np.zeros(6); x[2]=.03; b=cout(x); sg=1.; 
    for i in range(it):
        y=x+rr.standard_normal(6)*np.array([.006,.008,.01,5,5,5])*sg*(rr.random(6)<.5); c=cout(y)
        if c<b: x,b=y,c; sg=min(1.3,sg*1.25)
        else: sg=max(.02,sg*.985)
    Rr=Euler([R(q) for q in x[3:6]]).to_matrix(); r=(V(w)+V(x[:3]),(Rr@V(fd)).normalized(),(Rr@V(pn)).normalized()); print(a.rig.name,sd,cout(x,True),[round(float(q),3) for q in x],flush=True); return r
def plier(a,sd,B,haut=.06):   # chaque doigt se plie juste assez pour toucher
    R_={f:(9,14) for f in range(1,6)}
    for c in range(0,58,4):
        doigts5(a,sd,[c]*5); v,nn,_=main_(a,sd)
        for f in range(1,6):
            q=[(V(p)-h[0]).z for p in v[nn==f][::3] for h in [B.ray_cast(V(p)+V((0,0,haut)),V((0,0,-1)),haut+.1)] if h[0] is not None]
            if len(q)<8: continue
            m=min(q); k=abs(m-.0015) if m>-.0005 else .02+abs(m)*3
            k+=max(0,c-30)*.0002+abs(c-12)*.00005
            if k<R_[f][0]: R_[f]=(k,c)
    r=[R_[f][1] for f in range(1,6)]; r[1:]=[(r[i]*2+r[max(1,i-1)]+r[min(4,i+1)])/4 for i in range(1,5)]; doigts5(a,sd,r); print('doigts',a.rig.name,sd,r,flush=True); return r
def doigts5(a,sd,L):
    for f in range(1,6):
        for j in(1,2,3): p=a.pb[f'finger{f}-{j}.{sd}']; p.rotation_mode='XYZ'; p.rotation_euler=(R(L[f-1]*(.5 if f==1 else 1)),0,0)
def cuisse(a,P,sd,r,pole):   # exprime le contact dans le repère de la cuisse
    b='upperleg01.'+sd; M=a.pb[b].matrix.to_3x3()@a.rig.data.bones[b].matrix_local.to_3x3().inverted(); o=V(a.pb[b].head); I=M.transposed(); return [list(I@(r[0]-o)),list(I@r[1]),list(I@r[2]),list(pole)]
out={}
if QUOI=='D':
    pa=[o for o in d.o if 'pants' in o.name]
    def assise(m):
        M={'L':(V((.30,-.10,.75)),V((0,-1,0)),V((0,0,-1)),V((.8,.5,-.4))),'R':(V((-.30,-.10,.75)),V((0,-1,0)),V((0,0,-1)),V((-.8,.5,-.4)))}; M.update(m); pd.appliquer(assis(pd,0,1,lean=12,tete=(20,-10,2),lat=-4,mains=M))
    assise({}); v,f=sommets(d,pa); B=BVHTree.FromPolygons(v,f)
    for sd,sg in(('L',1),('R',-1)):
        po=(sg*.50,.75,-.45); q=(sg*(.135 if sg>0 else .130),-.325 if sg>0 else -.350,.70); r=poser(d,pd,sd,assise,q,(-sg*.16,-1,-.10),(0,0,-1),po,B,9); out[sd]=cuisse(d,pd,sd,r,po); out['r'+sd]=[list(x) for x in r]; assise({sd:(*r,V(po))}); out['d'+sd]=plier(d,sd,B)
if QUOI=='G':
    pg.appliquer(grace(pg,0)); C.view_layer.update(); J=jupe(pg,g,OLIVE)
    def assise(m):
        M={'L':(V((.30,-.10,.75)),V((0,-1,0)),V((0,0,-1)),V((.8,.5,-.4))),'R':(V((-.30,-.10,.75)),V((0,-1,0)),V((0,0,-1)),V((-.8,.5,-.4)))}; M.update(m); pg.appliquer(grace(pg,0,mains=M))
    assise({}); v,f=sommets(g,[J]); B=BVHTree.FromPolygons(v,f); po=(.8,.5,-.35)
    rL=poser(g,pg,'L',assise,(.105,-.225,.68),(-.72,-.70,-.05),(0,0,-1),po,B,13); out['L']=[list(x) for x in rL]+[list(po)]
    assise({'L':(*rL,V(po))}); out['dL']=plier(g,'L',B); v2,_,f2=main_(g,'L'); n=len(v); B=BVHTree.FromPolygons(v+[V(x) for x in v2],f+[tuple(i+n for i in q) for q in f2]); po=(-.8,.5,-.35)
    rR=poser(g,pg,'R',assise,(-.085,-.245,.77),(.80,-.60,-.05),(0,0,-1),po,B,13); out['R']=[list(x) for x in rR]+[list(po)]; assise({'L':(*rL,V((.8,.5,-.35))),'R':(*rR,V(po))}); doigts5(g,'L',out['dL']); out['dR']=plier(g,'R',B)
if QUOI=='M':   # la main droite de Grace posée dans celle de Daniel
    CG=json.load(open('contact_G.json')); pd.appliquer(daniel_genou(pd,d,3,1,1)); doigts5(d,'R',[0,9,10,11,12]); v,_,f=main_(d,'R'); Md=g.rig.matrix_world.inverted()@d.rig.matrix_world; v=[Md@V(x) for x in v]; B=BVHTree.FromPolygons(v,f)
    def assise(m): M={'L':tuple(V(x) for x in CG['L'])}; M.update(m); pg.appliquer(grace(pg,12,tete=(20,-16,3),lat=0,mains=M))
    po=(-.8,.3,-.5); w=loc(g,HM+V((.000,.085,.075))); r=poser(g,pg,'R',assise,w,locd(g,V((-.28,-1,-.12))),locd(g,V((.05,-.05,-1))),po,B,10,haut=.12,dpos=(.03,.03)); assise({'R':(*r,V(po))}); out['R']=[list(x) for x in r]+[list(po)]; out['dR']=plier(g,'R',B)
    # le pouce de Daniel vient se poser sur le dos de la main de Grace
    Mg=d.rig.matrix_world.inverted()@g.rig.matrix_world; vg,_,fg=main_(g,'R'); B2=BVHTree.FromPolygons([Mg@V(x) for x in vg],fg); best=(9,0,0)
    for z in range(-50,51,10):
        for c in(0,15,30):
            doigts5(d,'R',[c,9,10,11,12]); d.pb['finger1-1.R'].rotation_euler.z=R(z); vv,nn,_=main_(d,'R'); q=[h[3]*(1 if (V(p)-h[0]).dot(h[1])>0 else -1) for p in vv[nn==1][::3] for h in [B2.find_nearest(V(p),.1)] if h[0] is not None]
            if q: m=min(q); k=abs(m-.001) if m>0 else .05-m; best=min(best,(k+abs(z)*1e-5,z,c))
    print('pouce rig',best,flush=True); out['pouce']=best[1:]

if QUOI=='K':   # Daniel à genoux : main gauche posée sur sa cuisse levée
    pa=[o for o in d.o if 'pants' in o.name]; LIB[0]=(V((.45,-.10,.95)),V((0,-1,0)),V((0,0,-1)),V((.5,.75,-.45)))
    def assise(m): LIB[0]=m.get('L',LIB[0]); pd.appliquer(daniel_genou(pd,d,3,1,1))
    assise({}); v,f=sommets(d,pa); B=BVHTree.FromPolygons(v,f); k=V(d.pb['lowerleg01.L'].head); print('genou rig',k); po=(.5,.75,-.45); w=V((k.x+.01,k.y+.155,k.z+.14)); r=poser(d,pd,'L',assise,w,(-.12,-1,-.12),(0,0,-1),po,B,9); out['L']=cuisse(d,pd,'L',r,po); assise({'L':(*r,V(po))}); out['dL']=plier(d,'L',B)
json.dump(json.loads(json.dumps(out,default=float)),open(f'contact_{QUOI}.json','w'),indent=0)
