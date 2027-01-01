ST=dict(M=dict(s=.24,tete=1.10,m=.0),G=dict(s=.32,tete=1.14,m=.0),E=dict(s=.36,tete=1.20,m=.0),D=dict(s=.32,tete=1.14,m=.0),N=dict(s=.42,tete=1.20,m=.0),R=dict(s=.58,tete=1.26,m=.0))
def stylise(o,who):
    """visage de film d'animation : grands yeux, mâchoire plus fine, tête un peu plus grande"""
    p=ST[who]; rig=[x for x in o if x.type=='ARMATURE'][0]; b=[x for x in o if x.name.endswith('_corps') and x.type=='MESH'][0]
    eyes=[np.array(rig.data.bones['eye.'+s].head_local) for s in 'LR']; u=abs(eyes[0][0])/.0298; ez=eyes[0][2]; yc=eyes[0][1]
    def W(X):
        d=np.zeros_like(X)
        for c in eyes:
            q=X-c; r=np.linalg.norm(q,axis=1)/u; f=np.clip((.060-r)/(.060-.017),0,1); f=f*f*(3-2*f); front=np.clip((yc+.030*u-X[:,1])/(.03*u),0,1); d+=q*(p['s']*f*front)[:,None]
        Y=X+d
        # mâchoire plus étroite, nez plus petit
        zz=(ez-X[:,2])/u; fr=np.clip((yc+.06*u-X[:,1])/(.05*u),0,1); j=np.clip((zz-.075)/.05,0,1)*np.clip((.16-zz)/.04,0,1)*fr; Y[:,0]*=1-(.15 if who not in 'MN' else .06)*j
        nc=np.array([0,yc-.030*u,ez-.040*u]); q=X-nc; r=np.linalg.norm(q/np.array([1,1.2,1]),axis=1)/u; f=np.clip((.034-r)/.024,0,1); f=f*f*(3-2*f); Y-=q*((.40 if who not in 'MN' else .30)*f)[:,None]
        return Y
    K=b.data.shape_keys.key_blocks; n=len(b.data.vertices); g=lambda k:(lambda a:(k.data.foreach_get('co',a),a.reshape(-1,3))[1])(np.zeros(n*3))
    B=g(K[0]); D_={k.name:g(k)-g(k.relative_key) for k in K[1:]}; X=B+sum(D_[k.name]*k.value for k in K[1:] if k.value); WX=W(X)
    for k in K[1:]:
        z=WX if k.value else WX+(W(X+D_[k.name])-WX); k.data.foreach_set('co',z.ravel())
    K[0].data.foreach_set('co',WX.ravel()); b.data.vertices.foreach_set('co',WX.ravel()); b.data.update()
    e=[x for x in o if 'high-poly' in x.name][0]; n=len(e.data.vertices); a=np.zeros(n*3); e.data.vertices.foreach_get('co',a); a=a.reshape(-1,3)
    for c,sg in zip(eyes,(1,-1)): m=a[:,0]*sg>0; a[m]=c+(a[m]-c)*(1+p['s'])
    e.data.vertices.foreach_set('co',a.ravel())
    if e.data.shape_keys:
        for k in e.data.shape_keys.key_blocks: k.data.foreach_set('co',a.ravel())
    e.data.update(); rig.pose.bones['head'].scale=(p['tete'],)*3
    for x in o:
        if x.type!='MESH': continue
        for m in x.data.materials:
            if not m or not m.use_nodes: continue
            for n in m.node_tree.nodes:
                if n.type=='TEX_IMAGE' and n.image:
                    if x is e: n.image=bpy.data.images.load(os.path.abspath('oeil_film.png'),check_existing=True)
                    if 'eyebrow' in x.name: n.image=bpy.data.images.load(os.path.abspath(('eyebrow001' if who in 'MN' else 'eyebrow010')+'_film.png'),check_existing=True)
                if n.type=='HUE_SAT' and x is e: n.inputs['Value'].default_value=1; n.inputs['Saturation'].default_value=1
                if n.type=='GROUP' and 'Brightness' in n.inputs: n.inputs['Brightness'].default_value=.018; n.inputs['Contrast'].default_value=.06; n.inputs['SSS strength'].default_value=.35
            if x is e: q=[n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED'][0]; q.inputs['Coat Weight'].default_value=1; q.inputs['Roughness'].default_value=.25
