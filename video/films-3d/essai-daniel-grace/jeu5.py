import sys,os,json,random,numpy as np
A=sys.argv[:]; exec(open('decor.py').read()); FPS=24; exec(open('riche.py').read())
from mathutils import Matrix,Euler,Quaternion
def smooth(a,b,x): return ease((x-a)/(b-a)) if b!=a else float(x>=a)
def key(ks,t):   # interpolation fluide : la vitesse ne retombe pas à zéro à chaque clé
    if t<=ks[0][0]: return ks[0][1]
    if t>=ks[-1][0]: return ks[-1][1]
    n=len(ks); h=[ks[i+1][0]-ks[i][0] for i in range(n-1)]; d=[(ks[i+1][1]-ks[i][1])/h[i] for i in range(n-1)]
    m=[0]+[0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i]) for i in range(1,n-1)]+[0]
    for i in range(n-1):
        if t<=ks[i+1][0]:
            u=(t-ks[i][0])/h[i]; a,b=ks[i][1],ks[i+1][1]; return a*(1+2*u)*(1-u)**2+h[i]*m[i]*u*(1-u)**2+b*u*u*(3-2*u)+h[i]*m[i+1]*u*u*(u-1)
EMO=dict(neutre={},triste=dict(browInnerUp=1.3,mouthFrownLeft=.38,mouthFrownRight=.38,mouthShrugLower=.1,eyeSquintLeft=.18,eyeSquintRight=.18),
 choc=dict(browInnerUp=.7,browOuterUpLeft=.25,browOuterUpRight=.25,eyeWideLeft=.3,eyeWideRight=.3,mouthFrownLeft=.12,mouthFrownRight=.12),
 pleure=dict(browInnerUp=.95,browDownLeft=.3,browDownRight=.3,eyeSquintLeft=.55,eyeSquintRight=.55,cheekSquintLeft=.4,cheekSquintRight=.4,mouthFrownLeft=.55,mouthFrownRight=.55,mouthShrugLower=.15,mouthStretchLeft=.15,mouthStretchRight=.15),
 tendre=dict(browInnerUp=.9,eyeSquintLeft=.28,eyeSquintRight=.28,cheekSquintLeft=.2,cheekSquintRight=.2,mouthSmileLeft=.26,mouthSmileRight=.26),
 joie=dict(browInnerUp=.35,browOuterUpLeft=.15,browOuterUpRight=.15,eyeSquintLeft=.22,eyeSquintRight=.22,cheekSquintLeft=.45,cheekSquintRight=.45,mouthSmileLeft=.72,mouthSmileRight=.72),
 ferme=dict(eyeBlinkLeft=1,eyeBlinkRight=1,browInnerUp=.45,mouthSmileLeft=.22,mouthSmileRight=.22,cheekSquintLeft=.25,cheekSquintRight=.25),
 colere=dict(browDownLeft=.75,browDownRight=.75,noseSneerLeft=.25,noseSneerRight=.25,mouthFrownLeft=.3,mouthFrownRight=.3,eyeSquintLeft=.3,eyeSquintRight=.3))
DROP=mat('larme2',(.9,.75,.65),.04); _d=DROP.node_tree.nodes['Principled BSDF']; _d.inputs['Alpha'].default_value=.22; _d.inputs['Specular IOR Level'].default_value=1; _d.inputs['Coat Weight'].default_value=1; _d.inputs['Coat Roughness'].default_value=.02
def finition(o,who):
    """matières plus fines et avant-bras sous la manche"""
    for m in [m for x in o if x.type=='MESH' for m in x.data.materials if m]:
        n=m.node_tree.nodes; l=m.node_tree.links
        if m.name.startswith('tissu'):
            b0=[x for x in n if x.type=='BSDF_PRINCIPLED'][0]; col=dict(N=dict(pull=(3.0,1.55,.30),jean=(.22,.42,.80)),R=dict(pull=(2.35,.86,.48),top=(3.9,3.4,2.7)))[who][m.name.split('_')[1].split('.')[0]]
            pbr(m,'knitted_fleece',TRI,col,1.0,1.,coord='UV',gris=True,plat=True); b0.inputs['Sheen Weight'].default_value=.25
        for g in n:
            if g.type=='GROUP' and 'Pore strength' in g.inputs:
                g.inputs['Pore strength'].default_value=.38; g.inputs['Pore scale'].default_value=750; gn=g.node_tree.nodes; tc=[x for x in gn if x.type=='TEX_COORD'][0]; nt=[x for x in gn if x.type=='TEX_NOISE'][0]; g.node_tree.links.new(tc.outputs['Generated'],nt.inputs['Vector'])
    b=[x for x in o if x.name.startswith(who+'_corps') and x.type=='MESH' and len(x.data.vertices)>15000][0]; rig=[x for x in o if x.type=='ARMATURE'][0]
    for x in o:
        if x.type=='MESH' and 'sweater' in x.name: md=x.modifiers.new('gonfle','DISPLACE'); md.strength=.007; md.mid_level=0
        if x.name.endswith('_corps') and x.type=='MESH': print('oeil',who,round([y for y in o if y.type=='ARMATURE'][0].data.bones['eye.L'].head_local.x,4))
    c=b.copy(); c.data=b.data.copy(); c.name='avantbras'; C.collection.objects.link(c); kk=c.shape_key_add(name='mix',from_mix=True); co=np.zeros(len(c.data.vertices)*3); kk.data.foreach_get('co',co); c.shape_key_clear(); c.data.vertices.foreach_set('co',co)
    for md in list(c.modifiers):
        if md.type=='MASK': c.modifiers.remove(md)
    vg=c.vertex_groups.new(name='manche'); ids=[]
    for sd in 'LR':
        p=rig.data.bones['wrist.'+sd].head_local; e=rig.data.bones['lowerarm02.'+sd].head_local; ax=(e-p).normalized(); sc=(rig.data.bones['wrist.'+sd].head_local-rig.data.bones['lowerarm01.'+sd].head_local).length
        bg=c.vertex_groups['body'].index
        for v in c.data.vertices:
            if not any(g.group==bg and g.weight>.5 for g in v.groups): continue
            q=v.co-p; k=q.dot(ax); rr=q-ax*k
            if -.12*sc<k<.40*sc and rr.length<.22*sc: ids.append(v.index); v.co=p+ax*k+rr*(1.05-.20*smooth(.07,.20,k/sc))
    vg.add(ids,1,'REPLACE'); md=c.modifiers.new('m','MASK'); md.vertex_group='manche'; sh=c.modifiers.new('s','DISPLACE'); sh.strength=-.0012; sh.mid_level=0; print('avant-bras',len(ids))
exec(open('final/style.py').read()); exec(open('final/peau.py').read()); exec(open('an/anime2.py').read()); exec(open('an/tete2.py').read())
class Acteur:
    def __init__(s,who,loc,turn,seed=1):
        with bpy.data.libraries.load(os.path.abspath(who+'.blend')) as (a,b): b.objects=list(a.objects)
        s.o=[o for o in b.objects if o]; 
        for o in s.o: C.collection.objects.link(o)
        stylise(s.o,who); peau(s.o,who); finition(s.o,who); anime(s.o,who); s.rig=[o for o in s.o if o.type=='ARMATURE'][0]; s.body=[o for o in s.o if o.name.startswith(who+'_corps') and o.type=='MESH' and 'jaw' not in o.name and len(o.data.vertices)>15000][0]
        s.rig.location=loc; s.rig.rotation_euler=(0,0,turn); C.view_layer.update(); s.k=s.body.data.shape_keys.key_blocks; s.pb=s.rig.pose.bones
        coiffer(s,who)
        for p in s.pb: p.rotation_mode='XYZ'
        s.rnd=random.Random(seed); s.ph=seed*1.7; s.bl=[]; x=.6+s.rnd.random()
        while x<60: s.bl.append(x); x+=s.rnd.uniform(2.0,4.6)
        s.homme=who in 'MN'; s.gaze=empty((0,0,0)); s.lip=None; s.drops=[]
        for e in('eye.L','eye.R'): c=s.pb[e].constraints.new('DAMPED_TRACK'); c.target=s.gaze; c.track_axis='TRACK_Y'
        s.ik={}
        s.units=set(k for d in EMO.values() for k in d)|{'eyeBlinkLeft','eyeBlinkRight','eyeLookDownLeft','eyeLookDownRight','mouthFunnel','mouthPucker','mouthPressLeft','mouthPressRight','mouthRollLower','mouthStretchLeft','mouthStretchRight','mouthUpperUpLeft','mouthUpperUpRight','mouthLowerDownLeft','mouthLowerDownRight'}
    def head(s,x=0,y=0,z=0,n=.45):   # tangage, lacet, roulis (degrés)
        for b,w in(('head',1-n),('neck02',n/2),('neck01',n/2)): s.pb[b].rotation_euler=(R(x*w),R(y*w),R(z*w))
    def eye(s): return s.rig.matrix_world@((s.pb['eye.L'].head+s.pb['eye.R'].head)/2)
    def hand(s,side,l,pole=None,rot=None):
        if side not in s.ik:
            e=empty((0,0,0)); c=s.pb['lowerarm02.'+side].constraints.new('IK'); c.target=e; c.chain_count=4; c.use_stretch=False; s.ik[side]=(e,c)
            if pole: p=empty(pole); c.pole_target=p
        s.ik[side][0].location=l
        if rot: s.pb['wrist.'+side].rotation_euler=[R(x) for x in rot]
    def fingers(s,side,c):
        for f in range(1,6):
            for j in range(1,4):
                n=f'finger{f}-{j}.{side}'
                if n in s.pb: s.pb[n].rotation_euler=(R(c*(.5 if f==1 else 1)),0,0)
    def face(s,t,emo,gaze,lid=0,tears=0,tstart=0):
        v={u:0 for u in s.units}
        for n,w in emo.items():
            for u,x in EMO[n].items(): v[u]+=x*w
        jaw=0
        if s.lip is not None:
            i=min(len(s.lip)-1,max(0,int(t*48))); q=s.lip[i]; jaw=q[0]
            v['mouthFunnel']+=q[1]; v['mouthPucker']+=q[2]; v['mouthStretchLeft']+=q[3]; v['mouthStretchRight']+=q[3]; v['mouthPressLeft']+=q[4]; v['mouthPressRight']+=q[4]; v['mouthRollLower']+=q[5]; v['mouthUpperUpLeft']+=q[0]*.35; v['mouthUpperUpRight']+=q[0]*.35
            m=min(1,q[0]*2+q[1]+q[2]); 
            for u in('mouthShrugLower','mouthFrownLeft','mouthFrownRight'): v[u]*=1-.45*m
        b=max([max(0,smooth(x-.09,x,t) if t<x else 1-smooth(x+.03,x+.20,t)) for x in s.bl]+[0]); b=max(b,lid)
        for sd in('Left','Right'): v['eyeBlink'+sd]=min(1.0,max(v['eyeBlink'+sd],b)); v['eyeSquint'+sd]*=1-v['eyeBlink'+sd]*.8
        g=V(gaze)+V((.004*sin(t*7.1+s.ph),0,.003*sin(t*5.3))); C.view_layer.update(); _e=s.eye(); _m=(s.rig.matrix_world@s.pb['head'].matrix@s.rig.data.bones['head'].matrix_local.inverted()).to_3x3().normalized(); _d=_m.transposed()@(g-_e); _L=_d.length; _h=math.atan2(_d.x,-_d.y); _v=math.asin(max(-1,min(1,_d.z/_L))); _c=lambda x,l:l*math.tanh(x/l); _h=_c(_h,R(21)); _v=_c(_v,R(13)); g=_e+_m@V((sin(_h)*cos(_v),-cos(_h)*cos(_v),sin(_v)))*max(.5,_L); s.gaze.location=g; C.view_layer.update(); e=s.eye(); dz=max(0,(e.z-g.z)/max(.05,(V((g.x,g.y,0))-V((e.x,e.y,0))).length)); 
        for sd in('Left','Right'): v['eyeLookDown'+sd]=min(.9,dz*1.3)*(1-v['eyeBlink'+sd])
        for u in('eyeWideLeft','eyeWideRight'): v[u]=v.get(u,0)+OUV*(.6 if s.homme else 1)*(1-v['eyeBlink'+u[7:]])
        for u,x in v.items(): s.k[u].value=max(0,min(1,x))
        s.pb['jaw'].rotation_euler=(R(JAW*jaw),0,0)
        # respiration
        s.pb['spine02'].rotation_euler=(R(.8*sin(t*1.9+s.ph)),R(.35*sin(t*.7+s.ph*2)),R(.5*sin(t*.53+s.ph)))
        if tears: s.tear(t,tears,tstart)
    def tear(s,t,n,t0):
        if not s.drops:
            for i in range(n*9): s.drops.append(ell((0,0,0),(1,1,1),DROP,seg=14))
        C.view_layer.update(); dg=C.evaluated_depsgraph_get(); be=s.body.evaluated_get(dg); inv=s.body.matrix_world.inverted()
        hm=s.rig.matrix_world@s.pb['head'].matrix; hl=hm.inverted()
        for j in range(n):
            side='L' if j%2==0 else 'R'; ec=s.pb['eye.'+side].head; r0=s.rig.data.bones['eye.'+side].head_local; x0=r0.x*(1.05 if j<2 else .72); st=t0+j*1.15; q=(t-st)/3.2
            for i in range(9):
                o=s.drops[j*9+i]; u=min(1.05,max(0,ease(q)*1.05))-i*.028
                if t<st or u<0 or q>1.0: o.hide_render=True; continue
                # point au repos devant le visage, puis suivi de la tête
                kh=abs(r0.x)/.0325; p0=V((x0+(.006 if side=='L' else -.006)*u*2,-.35,r0.z-(.017+.050*u)*min(1,kh))); M=s.rig.matrix_world@s.pb['head'].matrix@s.rig.data.bones['head'].matrix_local.inverted(); a=inv@(M@p0); d=(inv.to_3x3()@(M.to_3x3()@V((0,1,0)))).normalized()
                ok,h,nn,_=be.ray_cast(a,d); o.hide_render=not ok
                if ok: o.location=s.body.matrix_world@h; o.rotation_euler=(s.body.matrix_world.to_3x3()@nn).to_track_quat('Y','Z').to_euler(); g=(1 if i==0 else .55-.03*i)*(1-smooth(.82,1.0,q)+.001); o.scale=(.0013*g,.0005*g,.0022*g if i==0 else .0021)
JAW=11; OUV=.12
Acteur.eye=_eye; Acteur.face=_face
def levres(wavid,start,total):
    """lèvres calées sur les mots : (mâchoire, rond, avancé, étiré, fermé, f/v) à 48 images/s"""
    out=np.zeros((int(total*48)+48,6)); f=f'vx/{wavid}.json'
    if not os.path.exists(f): return out
    J=json.load(open(f)); env=J['env']
    for w,a,b in J['mots']:
        x=w.lower().strip(" .,…?!«»"); L=[]; i=0
        while i<len(x):
            g=x[i:i+3]; 
            for pat,v in(('eau',(.18,.55,0,0,0,0)),('ou',(.07,.2,.75,0,0,0)),('oi',(.32,.35,0,0,0,0)),('au',(.18,.55,0,0,0,0)),('on',(.16,.6,0,0,0,0)),('an',(.32,.15,0,0,0,0)),('en',(.3,.15,0,0,0,0)),('eu',(.14,.35,.2,0,0,0)),('ch',(.07,.5,.2,0,0,0)),('a',(.42,0,0,.05,0,0)),('à',(.42,0,0,.05,0,0)),('o',(.24,.5,0,0,0,0)),('u',(.06,.1,.7,0,0,0)),('i',(.12,0,0,.32,0,0)),('é',(.18,0,0,.25,0,0)),('è',(.28,0,0,.15,0,0)),('ê',(.28,0,0,.15,0,0)),('e',(.16,.1,0,0,0,0)),('m',(0,0,0,0,.6,0)),('b',(0,0,0,0,.6,0)),('p',(0,0,0,0,.65,0)),('f',(.04,0,0,0,0,.6)),('v',(.04,0,0,0,0,.55)),('l',(.16,0,0,0,0,0)),('r',(.12,.05,0,0,0,0))):
                if g.startswith(pat): L.append((v,1.4 if pat[0] in'aeiouéèàê' else .8)); i+=len(pat); break
            else: L.append(((.08,0,0,.06,0,0),.6)); i+=1
        T=sum(z for _,z in L) or 1; c=a
        for v,z in L:
            d=(b-a)*z/T; i0=int((start+c)*48); i1=max(i0+1,int((start+c+d)*48)); out[i0:i1]=v; c+=d
    k=np.hanning(9); k/=k.sum(); out=np.stack([np.convolve(out[:,j],k,'same') for j in range(6)],1)
    for i in range(len(out)):
        q=int((i/48-start)*48); e=env[q] if 0<=q<len(env) else 0; out[i,0]*=.45+.8*min(1,e)
    return out
SC={}
exec(open('final/mocap_rig.py').read()); exec(open('an/dg3.py').read())
shot,fr,out,SPP,RES=A[1],[int(x) for x in A[2].split(',')],A[3],int(A[4]),int(A[5])
upd=SC[shot]()
S.render.engine='CYCLES'; c=S.cycles; c.samples=SPP; c.denoising_quality='FAST'; c.denoising_prefilter='FAST'; c.adaptive_min_samples=2; c.use_denoising=True; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.use_adaptive_sampling=True; c.adaptive_threshold=.06; c.max_bounces=4; c.diffuse_bounces=1; c.glossy_bounces=2; c.transparent_max_bounces=12; c.use_light_tree=False; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=3; c.seed=1
if os.environ.get('TH'): S.render.threads_mode='FIXED'; S.render.threads=int(os.environ['TH'])
if '--un' in A: S.render.threads_mode='FIXED'; S.render.threads=1
S.render.use_persistent_data=True
if os.environ.get('CROP'): S.render.use_border=True; S.render.use_crop_to_border=True; S.render.border_min_x,S.render.border_min_y,S.render.border_max_x,S.render.border_max_y=[float(x) for x in os.environ['CROP'].split(',')]
if 1: S.render.resolution_y=RES; S.render.resolution_x=RES*9//16//2*2; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast'; S.view_settings.exposure=float(os.environ.get('EXP','.8')); S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
import time
for f in (range(fr[0],fr[1]) if '--range' in A else fr):
    p=f'{out}{shot}_{f:04d}.jpg'
    if os.path.exists(p) and '--range' in A: continue
    if '--r' in A and os.path.exists(p) and os.path.getsize(p)>20000: continue
    t0=time.time(); [(upd(f/FPS),C.view_layer.update()) for _ in range(4)]; t1=time.time(); S.render.filepath=p; bpy.ops.render.render(write_still=True); print('T',shot,f,round(t1-t0,1),round(time.time()-t1,1),flush=True)
