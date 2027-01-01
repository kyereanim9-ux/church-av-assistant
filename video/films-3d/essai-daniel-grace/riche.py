# matières photographiées et vrais objets (Poly Haven, CC0)
TRI=float(os.environ.get('TRI','1.6'))
PH=os.path.abspath('../ph')+'/'
def pbr(m,nom,ech,teinte=None,nor=.8,rmul=1.,coord='Object',gris=False,blend=.2,coat=None,plat=False,doux=0):
    """plaque une vraie matière (couleur, brillance, relief) par projection cubique"""
    n=m.node_tree.nodes; l=m.node_tree.links; b=[x for x in n if x.type=='BSDF_PRINCIPLED'][0]
    for s in('Base Color','Roughness','Normal'):
        for k in list(b.inputs[s].links): l.remove(k)
    tc=n.new('ShaderNodeTexCoord'); mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(ech,)*3 if not isinstance(ech,tuple) else ech; l.new(tc.outputs[coord],mp.inputs[0])
    def im(s,data):
        t=n.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(PH+f'tex/{nom}_{s}.jpg',check_existing=True); t.projection='FLAT' if plat else 'BOX'; t.projection_blend=blend; l.new(mp.outputs[0],t.inputs[0])
        if data: t.image.colorspace_settings.name='Non-Color'
        return t.outputs[0]
    d=im('d',False)
    if doux:
        g=n.new('ShaderNodeMix'); g.data_type='RGBA'; g.inputs[0].default_value=doux; l.new(d,g.inputs[6]); g.inputs[7].default_value=(.055,.055,.055,1); d=g.outputs[2]
    if teinte:
        h=n.new('ShaderNodeHueSaturation'); h.inputs['Saturation'].default_value=0 if gris else 1; l.new(d,h.inputs['Color']); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; l.new(h.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(*teinte,1); d=mx.outputs[2]
    l.new(d,b.inputs['Base Color'])
    q=n.new('ShaderNodeMath'); q.operation='MULTIPLY'; q.inputs[1].default_value=rmul; l.new(im('r',True),q.inputs[0]); l.new(q.outputs[0],b.inputs['Roughness'])
    # relief : on dérive la hauteur de la luminance, valable quelle que soit l'orientation de la face
    bw=n.new('ShaderNodeRGBToBW'); l.new(im('d',False),bw.inputs[0]); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=nor; bp.inputs['Distance'].default_value=.004; l.new(bw.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if coat is not None: b.inputs['Coat Weight'].default_value=coat
pbr(FLOOR,'rectangular_parquet',.55,(.85,.72,.60),.35,.75,coat=.25)
pbr(WOOD,'wood_table_001',1.1,(.95,.75,.60),.35,.8,coat=.2)
pbr(WALL,'painted_plaster_wall',.5,(1.0,.86,.68),.5,gris=True)
pbr(DOOR,'wood_table_001',(1.6,1.6,.30),(7.0,5.3,3.7),.10,.9,doux=.55,gris=True)
def objet(nom,l,rot=0,ech=1.):
    a=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=PH+f'mod/{nom}/{nom}.gltf'); N=[o for o in bpy.data.objects if o not in a]; e=empty((0,0,0))
    for o in N:
        if o.parent is None: o.parent=e
    e.location=l; e.rotation_euler=(0,0,R(rot)); e.scale=(ech,)*3; return e
_kit=kitchen
def kitchen(h,m):
    r=_kit(h,m)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('rideau') and 'pbr' not in o.data.materials[0]: o.data.materials[0]['pbr']=1; pbr(o.data.materials[0],'rough_linen',2.2,(.75,.30,.17),.6,gris=True)
    objet('painted_wooden_cabinet',(-.72,1.62,0),0,.95); z=1.12
    objet('pot_enamel_01',(-.95,1.60,z),25,1.1); objet('ceramic_vase_02',(-.42,1.62,z),0,.8); objet('wooden_bowl_01',(-.67,1.55,z),0,.8)
    for i,(x,y) in enumerate(((-.70,1.56),(-.63,1.53),(-.66,1.60))): objet('lemon',(x,y,z+.065),50*i)
    objet('potted_plant_04',(.14,1.90,.925),20,.95); objet('brass_pot_01',(.74,1.90,.925),0,.42)
    return r
_cor=corridor
def corridor(ajar=13):
    a=set(bpy.data.objects); _cor(ajar)
    return
