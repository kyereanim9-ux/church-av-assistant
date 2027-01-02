
def attr(b,nom,val):
    a=b.data.attributes.new(nom,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(val,dtype=np.float32))
def anime(o,who):
    """style film animé : peau lisse, barbe nette peinte, bras et mains fins, joues douces"""
    rig=[x for x in o if x.type=='ARMATURE'][0]; B=rig.data.bones; h=lambda n:np.array(B[n].head_local); t_=rig.pose.bones['head'].scale.copy(); rig.pose.bones['head'].scale=(1,1,1); C.view_layer.update()
    b=[x for x in o if x.name.endswith('_corps') and x.type=='MESH'][0]; n=len(b.data.vertices); X=np.zeros(n*3); b.data.vertices.foreach_get('co',X); X=X.reshape(-1,3); N=np.zeros(n*3); b.data.vertices.foreach_get('normal',N); N=N.reshape(-1,3); eyes=[h('eye.L'),h('eye.R')]; u=abs(eyes[0][0])/.0298
    # bras plus fins (pull et peau), épaules plus douces
    kb=dict(R=(.66,.74,.78),N=(1.03,.95,.93))[who]
    def bras(Y):
        Y=Y.copy()
        for sd,sg in(('L',1),('R',-1)):
            S0,E,W_=h('upperarm01.'+sd),h('lowerarm01.'+sd),h('wrist.'+sd)
            best=np.full(len(Y),9.); cen=np.zeros_like(Y); f=np.ones(len(Y))
            for a,z,k0,k1 in((S0,E,1.06 if who=='N' else .90,kb[0]),(E,W_,kb[0],kb[1])):
                ax=z-a; L=np.linalg.norm(ax); ax=ax/L; s=(Y-a)@ax/L; sc=np.clip(s,0,1); ce=a+sc[:,None]*ax*L; d=np.linalg.norm(Y-ce,axis=1); m=(d<best)&(d<.14)&(s>0 if a is S0 else True); cen[m]=ce[m]; best[m]=d[m]; e=np.clip(sc/.45,0,1) if a is S0 else sc; f[m]=(k0+(k1-k0)*e)[m]
            w=f*(Y[:,0]*sg>S0[0]*sg*1.0); on=(f<1)&(Y[:,0]*sg>abs(S0[0])); Y[on]=cen[on]+(Y[on]-cen[on])*f[on][:,None]
        return Y
    for x in o:
        if x.type=='MESH' and ('sweater' in x.name):
            for md in x.modifiers:
                if md.type=='DISPLACE': md.strength=.008 if who=='R' else .007
            k=len(x.data.vertices); a=np.zeros(k*3); x.data.vertices.foreach_get('co',a); x.data.vertices.foreach_set('co',bras(a.reshape(-1,3)).ravel()); x.data.update()
    for x in o:
        if 'camisole' in x.name: g=x.vertex_groups.new(name='devant'); ys=h('spine01')[1]; g.add([v.index for v in x.data.vertices if abs(v.co.x)<.088 and v.co.y<ys+.01],1,'REPLACE'); md=x.modifiers.new('dv','MASK'); md.vertex_group='devant'; x.modifiers.move(len(x.modifiers)-1,0); md=x.modifiers.new('rentre','DISPLACE'); md.strength=-.005; md.mid_level=0
    for x in bpy.data.objects:
        if x.name.startswith('avantbras') and x.parent==rig and not x.get('fin'): x['fin']=1; k=len(x.data.vertices); a=np.zeros(k*3); x.data.vertices.foreach_get('co',a); x.data.vertices.foreach_set('co',bras(a.reshape(-1,3)).ravel()); x.data.update()
    for sd in 'LR': rig.pose.bones['wrist.'+sd].scale=((.80,.88,.80) if who=='R' else (.95,)*3)
    silhouette(o,who,rig,b)
    rig.pose.bones['head'].scale=t_; C.view_layer.update()
def silhouette(o,who,rig,b):
    """Daniel : épaules larges et taille fine ; Grace : taille marquée ; vêtements qui tombent bien"""
    from mathutils.bvhtree import BVHTree
    h=lambda n:np.array(rig.data.bones[n].head_local); G=(lambda x:lambda k:np.interp(x,*zip(*k)))
    KX,KY=(([(.94,1),(1.02,.97),(1.11,.92),(1.22,1.0),(1.33,1.07),(1.42,1.08),(1.50,1.03),(1.55,1)],[(.94,1),(1.10,.93),(1.22,1.0),(1.32,1.06),(1.42,1.02),(1.5,1)]) if who=='N' else ([(.86,1.03),(.93,1.02),(1.01,.90),(1.06,.88),(1.14,.97),(1.22,1),(1.5,1)],[(.86,1),(.96,.97),(1.04,.90),(1.14,.99),(1.22,1),(1.5,1)]))
    lx=.19 if who=='N' else .15; yc=-.02
    def sil(X):
        X=X.copy(); kx=np.interp(X[:,2],*zip(*KX)); ky=np.interp(X[:,2],*zip(*KY)); bras=np.clip((abs(X[:,0])-lx)/.05,0,1); kx0=np.where(bras>0,np.interp(h('upperarm01.L')[2],*zip(*KX))*bras+kx*(1-bras),kx); X[:,0]+=np.sign(X[:,0])*np.minimum(abs(X[:,0]),lx)*(kx0-1); X[:,1]+=(X[:,1]-yc)*(ky-1)*(1-bras); return X
    def co(x): a=np.zeros(len(x.data.vertices)*3); x.data.vertices.foreach_get('co',a); return a.reshape(-1,3)
    def poser(x,X): x.data.vertices.foreach_set('co',X.ravel()); x.data.update()
    # dessous : la même laine sous le pull, pour ne jamais voir de vide au col ni dans le dos
    if who=='N':
        c=b.copy(); c.data=b.data.copy(); c.name='dessous'; C.collection.objects.link(c); k_=c.shape_key_add(name='mix',from_mix=True); a=np.zeros(len(c.data.vertices)*3); k_.data.foreach_get('co',a); c.shape_key_clear(); X=a.reshape(-1,3); dos=np.clip((X[:,1]-.0)/.04,0,1); X[:,1]+=dos*(0+.020*np.clip((X[:,2]-1.45)/.05,0,1)); poser(c,X)
        for m in list(c.modifiers):
            if m.type in('MASK','DISPLACE'): c.modifiers.remove(m)
        bg=c.vertex_groups['body'].index; ids=[v.index for v in c.data.vertices if any(g.group==bg and g.weight>.5 for g in v.groups) and 1.25<v.co.z<h('neck01')[2]+.016 and abs(v.co.x)<.185]; vg=c.vertex_groups.new(name='torse'); vg.add(ids,1,'REPLACE'); m=c.modifiers.new('t','MASK'); m.vertex_group='torse'; m=c.modifiers.new('r','DISPLACE'); m.strength=-.003; m.mid_level=0
        pull=[m for x in o if x.type=='MESH' and 'sweater' in x.name for m in x.data.materials][0]
        for i in range(len(c.data.materials)): c.data.materials[i]=pull
        o.append(c)
        c2=c.copy(); c2.data=c.data.copy(); c2.name='dessous_jean'; C.collection.objects.link(c2); vg=c2.vertex_groups.new(name='bassin'); vg.add([v.index for v in c2.data.vertices if any(g.group==bg and g.weight>.5 for g in v.groups) and .90<v.co.z<1.10 and abs(v.co.x)<.20],1,'REPLACE')
        for m in c2.modifiers:
            if m.type=='MASK': m.vertex_group='bassin'
            if m.type=='DISPLACE': m.strength=.001
        je=[m for x in o if x.type=='MESH' and 'pants' in x.name for m in x.data.materials][0]
        for i in range(len(c2.data.materials)): c2.data.materials[i]=je
        o.append(c2); w_=[x for x in o if 'sweater' in x.name][0]; X=co(w_); k=np.clip((1.06-X[:,2])/.05,0,1)*(abs(X[:,0])<.22); X[:,1]+=k*np.clip((X[:,1]+.02)/.06,-.5,1)*.016; X[:,0]*=1+.03*k; poser(w_,X)
    for x in list(o)+[y for y in bpy.data.objects if y.name.startswith('dessous') and y.parent==rig and y not in o]:
        if x.type=='MESH' and any(k in x.name for k in('sweater','camisole','dessous')): poser(x,sil(co(x)))
    if who=='R':
        sw=[x for x in o if 'sweater' in x.name][0]; ca=[x for x in o if 'camisole' in x.name][0]; S_=co(sw); B_=BVHTree.FromPolygons(S_.tolist(),[tuple(p.vertices) for p in sw.data.polygons]); X=co(ca); cv=np.zeros(len(X),bool)
        for i,v in enumerate(X):
            r=B_.ray_cast(V((v[0],v[1]-.12,v[2])),V((0,1,0)),.16); cv[i]=r[0] is not None
        nb=[set() for _ in X]
        for e in ca.data.edges: i,j=e.vertices; nb[i].add(j); nb[j].add(i)
        d=np.where(cv,99,0); fr_=[i for i in range(len(X)) if not cv[i]]; n=0
        while fr_ and n<9:
            n+=1; nx=[]
            for i in fr_:
                for j in nb[i]:
                    if d[j]>n: d[j]=n; nx.append(j)
            fr_=nx
        X[:,1]+=np.clip(d,0,5)/5*.034*cv; poser(ca,X); g=ca.vertex_groups.new(name='vu'); g.add([i for i in range(len(X)) if d[i]<6],1,'REPLACE'); m=ca.modifiers.new('vu','MASK'); m.vertex_group='vu'; ca.modifiers.move(len(ca.modifiers)-1,0); print('chemise',int(cv.sum()),'cachés sur',len(X),'gardés',int((d<6).sum()))
    # base du cou : la peau du buste rentre sous le cou, sans marque
    K=b.data.shape_keys.key_blocks; n=len(b.data.vertices); a=np.zeros(n*3); K[0].data.foreach_get('co',a); X=a.reshape(-1,3); n1,n2=h('neck01'),h('neck02'); rc=.050 if who=='R' else .064; ax=(n2-n1)/np.linalg.norm(n2-n1); q=X-n1; s_=q@ax; ce=n1+s_[:,None]*ax; r=np.linalg.norm(X-ce,axis=1); w=np.clip((s_+.030)/.045,0,1); w=w*w*(3-2*w)*(r<.115)*(s_<.12); cib=np.minimum(r,rc*.90+np.maximum(0,.012-s_)*.9); Y=X+(ce-X)*(((1-cib/np.maximum(r,1e-6))*w)[:,None]); k=b.shape_key_add(name='cou',from_mix=False); k.data.foreach_set('co',Y.ravel()); k.value=1
