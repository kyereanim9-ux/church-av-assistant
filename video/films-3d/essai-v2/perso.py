import bpy,sys,os,math,glob
from mathutils import Vector as V
OUT=sys.argv[1]; who='E' if OUT=='D' else OUT
import addon_utils
bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('bl_ext.user_default.mpfb',default_set=True)
from bl_ext.user_default.mpfb.services import HumanService as H, TargetService as T, LocationService as L
P=L.get_user_data()+'/'; BT=os.path.join(os.path.dirname(open('mpfbdir').read().strip()),'data/targets/')
md=T.get_default_macro_info_dict()
C={'M':dict(gender=1,age=.56,muscle=.58,weight=.52,height=.46,proportions=.7),'G':dict(gender=0,age=.52,muscle=.45,weight=.52,height=.5,proportions=.75,cupsize=.45,firmness=.6),'E':dict(gender=.15,age=.115,muscle=.5,weight=.52,height=.5,proportions=.6)}[who]
C.update(dict(gender=0,age=.5,muscle=.45,weight=.5,cupsize=.4,firmness=.6)) if OUT=='D' else None; md.update(C); md['race']=dict(african=1.0 if who=='M' else .9,asian=0 if who=='M' else .05,caucasian=0 if who=='M' else .05)
b=H.create_human(macro_detail_dict=md,feet_on_ground=True,scale=.1); b.name=OUT+'_corps'
def tg(n,w):
    f=glob.glob(BT+'**/'+n+'.target.gz',recursive=True)+glob.glob(P+'targets/**/'+n+'.target',recursive=True)
    if not f: print('ABSENT',n); return
    T.load_target(b,f[0],weight=w,name=n)
DET=dict(M=[('head-scale-horiz-incr',.1),('r-eye-scale-incr',.55),('l-eye-scale-incr',.55),('nose-scale-horiz-decr',.25),('chin-width-incr',.2)],G=[('r-eye-scale-incr',.8),('l-eye-scale-incr',.8),('nose-scale-horiz-decr',.35),('mouth-scale-horiz-decr',.1),('head-oval',.4)],E=[('r-eye-scale-incr',.9),('l-eye-scale-incr',.9),('nose-scale-horiz-decr',.3)])[who]
for n,w in DET: tg(n,w)
SK={'M':'young_african_male','G':'young_african_female','E':'young_african_female'}[who]
H.set_character_skin(glob.glob(P+f'skins/{SK}/*.mhmat')[0],b,skin_type='ENHANCED_SSS')
rig=H.add_builtin_rig(b,'default')
def add(kind,pat,typ,mt='MAKESKIN'):
    f=glob.glob(P+f'{kind}/{pat}/*.mhclo'); 
    if not f: print('ABSENT',kind,pat); return
    try: o=H.add_mhclo_asset(f[0],b,asset_type=typ,subdiv_levels=1,material_type=mt); print('ok',pat,o); return o
    except Exception as e: print('ERR',pat,e)
add('eyes','high-poly','Eyes','PROCEDURAL_EYES'); add('eyebrows',{'M':'eyebrow001','G':'eyebrow010','E':'eyebrow010'}[who],'Eyebrows'); add('eyelashes','eyelashes02' if who=='G' else 'eyelashes01','Eyelashes')
add('teeth','*','Teeth'); add('tongue','*','Tongue')
sw=add('clothes',{'M':'toigo_fisherman_sweater','G':'toigo_fisherman_sweater','E':'toigo_fisherman_sweater'}[who],'Clothes')
pa=add('clothes',{'M':'toigo_wool_pants','G':'toigo_wool_pants','E':'toigo_harem_pants'}[who],'Clothes')
for f in glob.glob(P+'targets/faceunits/*.target')+glob.glob(P+'targets/visemes/*.target'): T.load_target(b,f,weight=0,name=os.path.basename(f)[:-7])

import numpy as np, random
# yeux bruns
eye=[o for o in bpy.data.objects if 'high-poly' in o.name][0]
m=bpy.data.materials.new('oeil'); m.use_nodes=True; n_=m.node_tree.nodes; im=n_.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(P+'eyes/materials/brown_eye.png'); im.image.pack(); p_=n_['Principled BSDF']; hs=n_.new('ShaderNodeHueSaturation'); hs.inputs['Value'].default_value=.62; hs.inputs['Saturation'].default_value=.9; m.node_tree.links.new(im.outputs[0],hs.inputs['Color']); m.node_tree.links.new(hs.outputs[0],p_.inputs['Base Color']); p_.inputs['Roughness'].default_value=.4; p_.inputs['Specular IOR Level'].default_value=.3; p_.inputs['Coat Weight'].default_value=.45; p_.inputs['Coat Roughness'].default_value=.02; m.node_tree.links.new(im.outputs[1],p_.inputs['Alpha']); eye.data.materials.clear(); eye.data.materials.append(m)
for m in b.data.materials:
    for n in m.node_tree.nodes:
        if n.type=='GROUP' and 'SSS strength' in n.inputs: n.inputs['SSS radius scale'].default_value=.025; n.inputs['SSS strength'].default_value=.25; n.inputs['Roughness'].default_value=.52 if 'lips' not in m.name else .42; n.inputs['Clearcoat'].default_value=.05
# tissus
def cloth(o,col,bump,scale,rough=.95):
    m=bpy.data.materials.new('tissu'); m.use_nodes=True; n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF']; p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=rough;p.inputs['Sheen Weight'].default_value=.12
    tc=n.new('ShaderNodeTexCoord'); w=n.new('ShaderNodeTexWave'); w.bands_direction='X'; w.inputs['Scale'].default_value=scale; w.inputs['Distortion'].default_value=1.2; w.inputs['Detail Scale'].default_value=3; no=n.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=scale*6; ad=n.new('ShaderNodeMath'); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.004
    l.new(tc.outputs['Object'],w.inputs['Vector']); l.new(tc.outputs['Object'],no.inputs['Vector']); l.new(w.outputs['Fac'],ad.inputs[0]); l.new(no.outputs[0],ad.inputs[1]); l.new(ad.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],p.inputs['Normal'])
    o.data.materials.clear(); o.data.materials.append(m)
if sw: cloth(sw,(.55,.27,.06) if OUT=='D' else {'M':(.018,.045,.15),'G':(.60,.47,.32),'E':(.16,.34,.62)}[who],{'M':.9,'G':.9,'E':.25}[who],{'M':55,'G':55,'E':120}[who])
if pa: cloth(pa,{'M':(.05,.05,.06),'G':(.03,.045,.09),'E':(.16,.34,.62)}[who],.3,150)
# ---------- cheveux ----------
dg=bpy.context.evaluated_depsgraph_get(); 
for m in b.modifiers:
    if m.type=='MASK': m.show_viewport=False
dg.update(); me=b.evaluated_get(dg).data
gi=b.vertex_groups['scalp'].index; co=np.array([v.co[:] for v in me.vertices]); no=np.array([v.normal[:] for v in me.vertices]); sc=set(v.index for v in b.data.vertices if any(g.group==gi and g.weight>.5 for g in v.groups))
F=[p.vertices[:] for p in me.polygons if all(i in sc for i in p.vertices)]
hb=rig.data.bones['head']; ez=rig.data.bones['eye.L'].head_local.z; ec=rig.data.bones['eye.L'].head_local
lo=co[list(sc)].min(0); hi=co[list(sc)].max(0); cen=(lo+hi)/2; cen[2]=hi[2]-.095; print('scalp',lo,hi,'faces',len(F))
rng=np.random.default_rng(3); 
def area(f): a=co[f[0]];return np.linalg.norm(np.cross(co[f[1]]-a,co[f[2]]-a))
A=np.array([area(f) for f in F]); A/=A.sum()
def roots(n):
    k=rng.choice(len(F),n,p=A); w=rng.dirichlet((1,1,1,1),n); f=np.array([(F[i]+(F[i][-1],))[:4] if len(F[i])==3 else F[i][:4] for i in k]); p=(co[f]*w[...,None]).sum(1); q=(no[f]*w[...,None]).sum(1); q/=np.linalg.norm(q,axis=1)[:,None]; return p,q
def hairmat(col):
    m=bpy.data.materials.new('chev'); m.use_nodes=True; n=m.node_tree.nodes; n.remove(n['Principled BSDF']); h=n.new('ShaderNodeBsdfHairPrincipled'); h.parametrization='MELANIN'; h.inputs['Melanin'].default_value=.96; h.inputs['Roughness'].default_value=.38; h.inputs['Radial Roughness'].default_value=.5; h.inputs['Random Roughness'].default_value=.3; m.node_tree.links.new(h.outputs[0],n['Material Output'].inputs[0]); return m
HM=hairmat(0)
def strands(name,P,rad):   # P : (n, k, 3)
    n,k,_=P.shape; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n); c.attributes['position'].data.foreach_set('vector',P.astype(np.float32).ravel()); r=c.attributes.new('radius','FLOAT','POINT'); t=np.linspace(1,.55,k); r.data.foreach_set('value',np.tile(t*rad,n).astype(np.float32)); c.materials.append(HM); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); return o
def basis(d):
    a=np.where(np.abs(d[:,2:3])<.9,np.array([[0,0,1.]]),np.array([[1.,0,0]])); u=np.cross(d,a); u/=np.linalg.norm(u,axis=1)[:,None]; return u,np.cross(d,u)
def coil(p,d,L,R,turns,k,frizz=.0012):
    """mèches bouclées : p racines, d direction, L longueur, R rayon de boucle"""
    n=len(p); u,v=basis(d); ph=rng.uniform(0,6.28,n)[:,None]; s=np.linspace(0,1,k)[None]; L=np.asarray(L).reshape(-1,1); a=ph+s*turns*6.283*rng.uniform(.8,1.25,(n,1)); g=np.minimum(1,s*5)*R*rng.uniform(.7,1.3,(n,1))
    Q=p[:,None]+d[:,None]*(s*L)[...,None]+u[:,None]*(np.cos(a)*g)[...,None]+v[:,None]*(np.sin(a)*g)[...,None]; return Q+rng.normal(0,frizz,Q.shape)*s[...,None]
# cacher le corps sous les vêtements
nm={g.index:g.name for g in b.vertex_groups}; bn=set(x.name for x in rig.data.bones); nz=rig.data.bones['neck01'].head_local.z
vis=b.vertex_groups.new(name='visible'); kk=[]
for v in b.data.vertices:
    w=max(((g.weight,nm[g.group]) for g in v.groups if nm[g.group] in bn),default=(0,''))[1]
    if w.startswith(('wrist','finger','metacarpal')) or (co[v.index][2]>nz-.075 and abs(co[v.index][0])<.085) or w.startswith(('foot','toe')) or (who=='E' and w.startswith('lowerleg02') and co[v.index][2]<.16): kk.append(v.index)
vis.add(kk,1,'REPLACE'); mk=b.modifiers.new('habille','MASK'); mk.vertex_group='visible'; mk.show_viewport=False
# cuir chevelu sombre sous les cheveux
at_=b.data.color_attributes.new('cuir','FLOAT_COLOR','POINT'); nb=__import__('collections').Counter()
sv=set(sc); lz=ez+.035
for v in b.data.vertices:
    k=1.0 if v.index in sv else 0.0; at_.data[v.index].color=(k,k,k,1)
for m in b.data.materials:
    nt=m.node_tree; out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]
    if out.inputs[0].links:
        src=out.inputs[0].links[0].from_socket; a_=nt.nodes.new('ShaderNodeAttribute'); a_.attribute_name='cuir'; pr=nt.nodes.new('ShaderNodeBsdfPrincipled'); pr.inputs['Base Color'].default_value=(.012,.007,.005,1); pr.inputs['Roughness'].default_value=.9; mx=nt.nodes.new('ShaderNodeMixShader'); mm=nt.nodes.new('ShaderNodeMath'); mm.operation='MULTIPLY'; mm.inputs[1].default_value=.93
        nt.links.new(a_.outputs['Fac'],mm.inputs[0]); nt.links.new(mm.outputs[0],mx.inputs[0]); nt.links.new(src,mx.inputs[1]); nt.links.new(pr.outputs[0],mx.inputs[2]); nt.links.new(mx.outputs[0],out.inputs[0])
H=[]
if who=='M':
    p,q=roots(46000); h=(p[:,2]-ez)/(hi[2]-ez); L=np.clip(.002+.017*np.clip((h-.12)/.55,0,1)**1.3,.002,.02)*rng.uniform(.8,1.2,len(p)); d=q+rng.normal(0,.25,q.shape); d/=np.linalg.norm(d,axis=1)[:,None]; H.append(strands('cheveux',coil(p,d,L*.75,.0022,2.4,14,.0004),.00011))
else:
    # cheveux tirés vers les attaches puis pompons bouclés
    if who=='G': ties=[(np.array([0,cen[1]+.035,hi[2]+.010]),.062,15000)]
    else: ties=[(np.array([s*.070,cen[1]+.005,hi[2]-.012]),.052,9000) for s in(-1,1)]
    p,q=roots(17000); T_=np.stack([t[0] for t in ties]); 
    side=np.zeros(len(p),int) if len(ties)==1 else (p[:,0]>0).astype(int); tg_=T_[side]; k=22; s=np.linspace(0,1,k); lift=rng.uniform(-.0012,.0035,len(p))
    Q=np.zeros((len(p),k,3)); r0=np.linalg.norm(p-cen,axis=1)
    for i,t in enumerate(s):
        x=p*(1-t)+tg_*t; e=x-cen; r=np.linalg.norm(e,axis=1); rt=r0*(1-t)+np.linalg.norm(tg_-cen,axis=1)*t; Q[:,i]=cen+e/r[:,None]*np.maximum(r*.2,rt+.0012+(.0035+lift)*np.sin(np.pi*min(1,t*1.15)))[:,None]
    w=rng.uniform(0,6.28,(len(p),1)); u,v=basis(q); a=w+s[None]*46; Q+=rng.normal(0,.0005,Q.shape)*np.minimum(1,s*3)[None,:,None]; Q+=u[:,None]*(np.cos(a)*.0016*np.minimum(1,s*4))[...,None]+v[:,None]*(np.sin(a)*.0016*np.minimum(1,s*4))[...,None]
    H.append(strands('cheveux',Q,.00013))
    for c,R,n in ties:
        d=rng.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c2=c+np.array([0,.004,R*.55]) if who=='G' else c+np.array([np.sign(c[0])*R*.45,0,R*.45]); st=c2+d*R*.25*rng.uniform(.2,1,(n,1)); H.append(strands('pompon',coil(st,d,R*.78*rng.uniform(.75,1.12,n),.0042,4.2,34,.0007),.00014))
    # petits cheveux du bord
    p2,q2=roots(9000); d=(T_[0 if len(ties)==1 else (p2[:,0]>0).astype(int)]-p2); d/=np.linalg.norm(d,axis=1)[:,None]; d=d*.75+q2*.55+rng.normal(0,.3,q2.shape); d/=np.linalg.norm(d,axis=1)[:,None]; H.append(strands('duvet',coil(p2,d,rng.uniform(.006,.016,len(p2)),.0018,2.2,12,.0004),.0001))
for o in H:
    o.parent=rig; o.parent_type='BONE'; o.parent_bone='head'; o.matrix_parent_inverse=(rig.matrix_world@rig.data.bones['head'].matrix_local@__import__('mathutils').Matrix.Translation((0,rig.data.bones['head'].length,0))).inverted()
for m in b.modifiers:
    if m.type=='MASK': m.show_viewport=True
mk.show_viewport=True; bpy.context.view_layer.update()
# cils et sourcils collés à la peau (suivent les expressions)
for o in list(bpy.data.objects):
    if 'eyebrow' in o.name or 'eyelash' in o.name:
        for m in list(o.modifiers):
            if m.type in('ARMATURE',): o.modifiers.remove(m)
        o.parent=rig; o.matrix_parent_inverse=rig.matrix_world.inverted(); d=o.modifiers.new('colle','SURFACE_DEFORM'); d.target=b; bpy.context.view_layer.objects.active=o; o.select_set(True); r=bpy.ops.object.surfacedeform_bind(modifier='colle'); print('colle',o.name,d.is_bound); o.modifiers.move(len(o.modifiers)-1,0)
bpy.ops.wm.save_as_mainfile(filepath=f'{os.getcwd()}/{OUT}.blend'); print('FINI',OUT)
