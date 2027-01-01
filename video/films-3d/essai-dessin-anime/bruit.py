# mesure des « pixels qui bougent » : même image, deux tirages de bruit différents -> ce qui change est du scintillement
import sys; AA=sys.argv[:]; sys.argv=['x','joie','0','x']
src=open('marche.py').read().split("print('N'")[0]; exec(src)
def lireimg(p):
    i=bpy.data.images.load(p,check_existing=False); a=np.array(i.pixels[:]).reshape(i.size[1],i.size[0],4)[...,:3].mean(2)*255; bpy.data.images.remove(i); return a
conf=AA[1]; spp=int(AA[2]); c=S.cycles; S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_max_x,S.render.border_min_y,S.render.border_max_y=.15,.85,.40,.80
c.samples=spp; c.use_adaptive_sampling=False
if 'acc' in conf: c.denoising_prefilter='ACCURATE'; c.denoising_quality='HIGH'
if 'sss' in conf:
    for m in bpy.data.materials:
        if m.use_nodes and 'Principled BSDF' in m.node_tree.nodes: m.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0
if 'bump' in conf:
    for m in bpy.data.materials:
        for n in m.node_tree.nodes:
            if n.type=='BUMP': n.inputs['Strength'].default_value*=.3
if 'reb' in conf: c.max_bounces=2; c.diffuse_bounces=1; c.glossy_bounces=1
if 'clamp' in conf: c.sample_clamp_indirect=1.5; c.sample_clamp_direct=4; c.blur_glossy=1
upd(70); im=[]; T=[]
for s in(1,2,3):
    c.seed=s; p=os.path.abspath(f'br_{conf}_{spp}_{s}.jpg'); S.render.filepath=p; t0=time.time(); bpy.ops.render.render(write_still=True); T.append(time.time()-t0); im.append(lireimg(p))
d=np.std(im,0); print('B',conf,spp,'scint moyen',d.mean().round(2),'p95',np.percentile(d,95).round(2),'temps',round(np.mean(T[1:]),1),flush=True)
