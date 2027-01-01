
def attr(b,nom,val):
    a=b.data.attributes.new(nom,'FLOAT','POINT'); a.data.foreach_set('value',np.asarray(val,dtype=np.float32))
def anime(o,who):
    """style film animé : peau lisse, barbe nette peinte, bras et mains fins, joues douces"""
    rig=[x for x in o if x.type=='ARMATURE'][0]; B=rig.data.bones; h=lambda n:np.array(B[n].head_local); t_=rig.pose.bones['head'].scale.copy(); rig.pose.bones['head'].scale=(1,1,1); C.view_layer.update()
    b=[x for x in o if x.name.endswith('_corps') and x.type=='MESH'][0]; n=len(b.data.vertices); X=np.zeros(n*3); b.data.vertices.foreach_get('co',X); X=X.reshape(-1,3); N=np.zeros(n*3); b.data.vertices.foreach_get('normal',N); N=N.reshape(-1,3); eyes=[h('eye.L'),h('eye.R')]; u=abs(eyes[0][0])/.0298
    # bras plus fins (pull et peau), épaules plus douces
    kb=dict(R=(.66,.74,.78),N=(.86,.90,.92))[who]
    def bras(Y):
        Y=Y.copy()
        for sd,sg in(('L',1),('R',-1)):
            S0,E,W_=h('upperarm01.'+sd),h('lowerarm01.'+sd),h('wrist.'+sd)
            best=np.full(len(Y),9.); cen=np.zeros_like(Y); f=np.ones(len(Y))
            for a,z,k0,k1 in((S0,E,1.0 if who=='N' else .90,kb[0]),(E,W_,kb[0],kb[1])):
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
    rig.pose.bones['head'].scale=t_; C.view_layer.update()
