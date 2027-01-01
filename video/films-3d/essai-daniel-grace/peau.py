def peau(o,who):
    """peau naturelle : moins rouge, grain et brillance photographiés, petites variations de teint"""
    sk='/root/.config/blender/5.1/extensions/.user/user_default/mpfb/data/skins/mindfront_skin_male_african_middleage/skin_male_african_middleage_'; vus=set()
    for x in o:
        if x.type!='MESH': continue
        for m in x.data.materials:
            if not m or not m.use_nodes: continue
            for g in m.node_tree.nodes:
                if g.type!='GROUP' or 'SSS strength' not in g.inputs: continue
                I=g.inputs; I['colorMixIn'].default_value=(.45,.24,.13,1); I['colorMixInStrength'].default_value=.10; I['SSS radius R'].default_value=.8; I['SSS radius G'].default_value=.3; I['SSS radius B'].default_value=.15
                I['Roughness'].default_value=.40 if 'lips' in m.name else .47; I['Contrast'].default_value=.03; I['Brightness'].default_value=.012
                t=g.node_tree
                if t.name in vus: continue
                vus.add(t.name); n=t.nodes; l=t.links; b=[y for y in n if y.type=='BSDF_PRINCIPLED'][0]; c=b.inputs['Base Color']
                tc=n.new('ShaderNodeTexCoord')
                if c.links:
                    s=c.links[0].from_socket; h=n.new('ShaderNodeHueSaturation'); h.inputs['Hue'].default_value=.508; h.inputs['Saturation'].default_value=.93; h.inputs['Value'].default_value=1.10; l.new(s,h.inputs['Color'])
                    nz=n.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=38; nz.inputs['Detail'].default_value=8; nz.inputs['Roughness'].default_value=.7; l.new(tc.outputs['Generated'],nz.inputs['Vector'])
                    r=n.new('ShaderNodeMapRange'); r.inputs[1].default_value=.3; r.inputs[2].default_value=.7; r.inputs[3].default_value=.84; r.inputs[4].default_value=1.12; l.new(nz.outputs[0],r.inputs[0]); k=n.new('ShaderNodeVectorMath'); k.operation='SCALE'; l.new(h.outputs[0],k.inputs[0]); l.new(r.outputs[0],k.inputs['Scale']); l.new(k.outputs[0],c)
                # relief photographié (front, paupières, lèvres) par-dessus les pores
                im=n.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(sk+'NRM.png',check_existing=True); im.image.colorspace_settings.name='Non-Color'; l.new(tc.outputs['UV'],im.inputs[0]); nm=n.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=dict(M=1.3,G=.7,D=.7,E=.35,N=.7,R=.6)[who]; l.new(im.outputs[0],nm.inputs['Color'])
                q=b.inputs['Normal']
                if q.links and q.links[0].from_node.type=='BUMP': l.new(nm.outputs[0],q.links[0].from_node.inputs['Normal'])
                else: l.new(nm.outputs[0],q)
                rr=b.inputs['Roughness']; nz2=n.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value=90; nz2.inputs['Detail'].default_value=5; l.new(tc.outputs['Generated'],nz2.inputs['Vector']); a=n.new('ShaderNodeMath'); a.operation='MULTIPLY_ADD'; a.inputs[1].default_value=.28; l.new(nz2.outputs[0],a.inputs[0]); a.inputs[2].default_value=.33
                l.new(a.outputs[0],rr)
