TETE=.76; ECH=.46
import bpy,sys,os,math,random,time,numpy as np
from math import sin,cos,pi,radians as R,exp
from mathutils import Vector as V,Matrix,Euler
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=bpy.context
ease=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)))
def smooth(a,b,x): return ease((x-a)/(b-a))
def lerp(a,b,k): return a+(b-a)*k
def key(ks,t):
    if t<=ks[0][0]: return ks[0][1]
    for (a,x),(b,y) in zip(ks,ks[1:]):
        if t<=b: return x+(y-x)*ease((t-a)/(b-a))
    return ks[-1][1]
def mat(name,col,rough=.5,sss=0,coat=0,sheen=0,bump=0,bs=60,emit=0,col2=None,cs=4,rad=(1,.35,.2),ss=.08):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']; c=(*col,1)
    b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.08; b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.4
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=rad; b.inputs['Subsurface Scale'].default_value=ss
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    tc=n.new('ShaderNodeTexCoord')
    if bump:
        t=n.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bs; t.inputs['Detail'].default_value=4; l.new(tc.outputs['Object'],t.inputs['Vector']); bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.02; l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if col2:  # petits pois
        vo=n.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=cs; vo.inputs['Randomness'].default_value=.25; l.new(tc.outputs['Object'],vo.inputs['Vector']); mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.15; mr.inputs[2].default_value=.18; mr.inputs[3].default_value=1; mr.inputs[4].default_value=0; l.new(vo.outputs['Distance'],mr.inputs[0]); mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=c; mx.inputs[7].default_value=(*col2,1); l.new(mr.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],b.inputs['Base Color'])
    return m
SKC=(.36,.165,.075)
SKIN=mat('peau',SKC,.42,sss=.45,bump=.06,bs=70,coat=.08); HAIR=mat('cheveux',(.030,.014,.009),.42,sheen=.25,coat=.15); LID=mat('paupiere',(.35,.155,.071),.42,sss=.4); NOSE=mat('nez',(.40,.165,.085),.38,sss=.5)
PYJ=mat('pyjama',(.16,.42,.80),.85,sheen=.6,bump=.18,bs=40,col2=(.93,.93,.88),cs=4.2); PAS=mat('lisere',(.95,.90,.78),.7,sheen=.4,bump=.3,bs=70); BTN=mat('bouton',(1,.72,.18),.25,coat=.6)
WHITE=mat('oeil',(.80,.76,.72),.18,coat=.8,sss=.1); IRIS=mat('iris',(.20,.075,.022),.4,coat=.25); IRIM=mat('irisbord',(.045,.014,.006),.3); PUP=mat('pupille',(.004,.003,.003),.35,coat=.25); GLINT=mat('eclat',(1,.97,.92),.1,emit=2.0)
MO=mat('bouche',(.12,.012,.016),.6); TEE=mat('dents',(.95,.92,.86),.25,coat=.4); TON=mat('langue',(.72,.17,.17),.4,coat=.3,sss=.3); LIP=mat('levre',(.36,.115,.075),.36,coat=.2,sss=.3)
ELA=mat('elastique',(1,.66,.12),.35,coat=.4); SLI=mat('chausson',(.98,.62,.60),.9,sheen=.7,bump=.5,bs=40); TEAR=mat('larme',(.80,.92,1),.02,coat=1); _b=TEAR.node_tree.nodes['Principled BSDF']; _b.inputs['Alpha'].default_value=.26; _b.inputs['Emission Color'].default_value=(.6,.8,1,1); _b.inputs['Emission Strength'].default_value=.05
def link(o): C.collection.objects.link(o); return o
def mesh(name,vs,fs,m,sm=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(v) for v in vs],[],fs); o=link(bpy.data.objects.new(name,me)); me.materials.append(m)
    if sm: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def sphere(fn,m,nu=96,nv=64,name='s'):
    vs=[];fs=[]
    for j in range(nv+1):
        a=pi*j/nv
        for i in range(nu): b=2*pi*i/nu; vs.append(fn(V((sin(a)*cos(b),sin(a)*sin(b),cos(a)))))
    for j in range(nv):
        for i in range(nu): k=(i+1)%nu; fs.append((j*nu+i,(j+1)*nu+i,(j+1)*nu+k,j*nu+k))
    o=mesh(name,vs,fs,m); md=o.modifiers.new('w','WELD'); md.merge_threshold=1e-5; return o
def ell(c,s,m,rot=(0,0,0),n=40):
    o=sphere(lambda d:V((d.x*s[0],d.y*s[1],d.z*s[2])),m,n,n//2+4); o.location=c; o.rotation_euler=rot; return o
def empty(l=(0,0,0),p=None,rot=(0,0,0),sc=(1,1,1)):
    o=link(bpy.data.objects.new('e',None)); o.location=l; o.rotation_euler=rot; o.scale=sc; o.parent=p; return o
def tube(pts,rs,m,p=None,res=6,name='t',flat=None):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=1; c.bevel_resolution=res; c.use_fill_caps=True; c.resolution_u=10; sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True; sp.order_u=4 if len(pts)>3 else 3; c.materials.append(m); o=link(bpy.data.objects.new(name,c)); o.parent=p; setp(o,pts,rs); return o
def setp(o,pts,rs):
    for p,q,r in zip(o.data.splines[0].points,pts,rs): p.co=(*q,1); p.radius=r
def fuse(objs,m,vox,sm=10):
    C.view_layer.update(); bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    C.view_layer.objects.active=objs[0]; bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); o=C.object; bpy.ops.object.transform_apply()
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True; s=o.modifiers.new('s','SMOOTH'); s.iterations=sm; s.factor=.6
    for k in 'rs': bpy.ops.object.modifier_apply(modifier=k)
    o.data.materials.clear(); o.data.materials.append(m); return o
def capsule(a,b,r1,r2,m): a,b=V(a),V(b); return tube([a,a.lerp(b,.33),a.lerp(b,.66),b],[r1,lerp(r1,r2,.33),lerp(r1,r2,.66),r2],m)
# ---------- tête ----------
def H(d):   # direction -> surface du visage
    x,y,z=d; w=.935+.075*exp(-((z+.30)/.30)**2)-.05*ease((-z-.62)/.38); k=.075*exp(-((z+.33)/.22)**2-((abs(x)-.52)/.22)**2) if y<0 else 0
    q=(1-min(.999,abs(z))**2.25)**.5/max(1e-4,(1-z*z)**.5) if z<0 else 1; return V((x*w*q*.99,y*.93*(1+k)*(1+(q-1)*.6),z*(.93 if z>0 else .97)))
def dirv(ax,az): return V((sin(ax)*cos(az),-cos(ax)*cos(az),sin(az)))
def P(ax,az,off=0): d=dirv(ax,az); return H(d)+d*off
REPOS=((.60,.06,.36),(.72,-.08,.02),(.12,-.05,-1),(1,0,0))
PRIE=((.62,-.16,.22),(.125,-.60,.44),(-.03,-.10,1),(1,0,0))
COUCOU=((.78,-.16,.42),(.98,-.34,.98),(.10,-.05,1),(0,1,0))
mele=lambda a,b,k:tuple(V(x).lerp(V(y),k) for x,y in zip(a,b))
def iris_():
    n=IRIS.node_tree.nodes; l=IRIS.node_tree.links; tc=n.new('ShaderNodeTexCoord'); se=n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'],se.inputs[0])
    at=n.new('ShaderNodeMath'); at.operation='ARCTAN2'; l.new(se.outputs['Z'],at.inputs[0]); l.new(se.outputs['X'],at.inputs[1]); no=n.new('ShaderNodeTexNoise'); no.noise_dimensions='1D'; no.inputs['Scale'].default_value=9; no.inputs['Detail'].default_value=3; l.new(at.outputs[0],no.inputs['W'])
    mr=n.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.75; mr.inputs[2].default_value=-.75; l.new(se.outputs['Z'],mr.inputs[0]); mu=n.new('ShaderNodeMath'); mu.operation='MULTIPLY_ADD'; l.new(no.outputs[0],mu.inputs[0]); mu.inputs[1].default_value=.9; l.new(mr.outputs[0],mu.inputs[2]); su=n.new('ShaderNodeMath'); su.operation='SUBTRACT'; su.inputs[1].default_value=.45; su.use_clamp=True; l.new(mu.outputs[0],su.inputs[0])
    mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(.045,.014,.005,1); mx.inputs[7].default_value=(.52,.21,.055,1); l.new(su.outputs[0],mx.inputs[0]); b=n['Principled BSDF']; l.new(mx.outputs[2],b.inputs['Base Color']); l.new(mx.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10
iris_()
class Fille:
    def __init__(s,loc=(0,0,0)):
        s.root=empty(loc); s.hips=empty((0,0,1.02),s.root); s.chest=empty((0,0,.0),s.hips); s.hd=empty((0,0,.915),s.chest); s.f=empty((0,-.02,.86*TETE-.02),s.hd,(0,0,0),(TETE,)*3); f=s.f; s.f.scale=(TETE,)*3
        # peau avec joues roses
        h=sphere(H,SKIN,180,120,'tete'); h.parent=f; me=h.data; s.tm=me; s.t0=np.array([v.co for v in me.vertices]); s.tn=s.t0/np.linalg.norm(s.t0,axis=1,keepdims=True); s.kj=sum(np.exp(-(np.linalg.norm(s.t0-np.array(P(sg*.56,-.36)),axis=1)/.21)**2) for sg in(-1,1)); s.km=np.exp(-((s.t0[:,2]+.66)/.22)**2)*(s.t0[:,1]<0); at=me.color_attributes.new('joues','FLOAT_COLOR','POINT')
        for i,v in enumerate(me.vertices):
            q=V(v.co); k=sum(exp(-((q-P(sg*.62,-.33)).length/.20)**2) for sg in(-1,1))*.62; at.data[i].color=(k,k,k,1)
        n=SKIN.node_tree.nodes; l=SKIN.node_tree.links; a=n.new('ShaderNodeVertexColor'); a.layer_name='joues'; mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*SKC,1); mx.inputs[7].default_value=(.62,.13,.09,1); l.new(a.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],n['Principled BSDF'].inputs['Base Color'])
        for sg in(-1,1):
            e=ell((sg*.985,.03,-.19),(.10,.17,.21),SKIN,(0,sg*.15,sg*.35)); e.parent=f; e=ell((sg*1.03,-.055,-.19),(.06,.10,.13),LID,(0,sg*.15,sg*.35)); e.parent=f
        o=ell(P(0,-.285,.026),(.082,.066,.066),NOSE); o.parent=f
        # yeux
        s.eyes=[]
        for sg in(-1,1):
            d=dirv(sg*.385,-.075); c=H(d)-d*.050; fr=empty(c,f,(0,0,sg*.27),(.222,.113,.252)); sphere(lambda q:q,WHITE,64,40).parent=fr
            gz=empty((0,0,0),fr)
            def cap(r,off,m,cx=0,cz=0):
                vs=[];fs=[];nu,nv=48,8; M=Euler((cz,0,cx)).to_matrix()
                for j in range(nv+1):
                    a=r*j/nv
                    for i in range(nu): b=2*pi*i/nu; vs.append(M@(V((sin(a)*cos(b),-cos(a),sin(a)*sin(b)))*off))
                for j in range(nv):
                    for i in range(nu): k=(i+1)%nu; fs.append((j*nu+i,j*nu+k,(j+1)*nu+k,(j+1)*nu+i))
                return mesh('cap',vs,fs,m)
            for r,off,m in((.93,1.012,IRIM),(.84,1.022,IRIS),(.56,1.032,PUP)): cap(r,off,m).parent=gz
            g1=cap(.15,1.05,GLINT,-.32,-.36); g1.parent=gz; g2=cap(.06,1.05,GLINT,.32,.34); g2.parent=gz
            def lid(up,m):
                o=sphere(lambda q:V((q.x*1.085,q.y*1.11,(abs(q.z) if up else -abs(q.z))*1.07)),m,64,40); return o
            U=empty((0,0,0),fr); lid(1,LID).parent=U; L=empty((0,0,0),fr); lid(0,LID).parent=L
            arc=[(1.11*sin(a),-1.13*cos(a),0) for a in np.linspace(-1.45,1.45,11)]; la=tube(arc,[.012,.035,.05,.055,.055,.055,.055,.055,.055,.05,.02] if sg>0 else [.02,.05,.055,.055,.055,.055,.055,.055,.05,.035,.012],HAIR,U)
            for a,ln in((.95,.22),(1.22,.24)):
                a*=sg; b=V((1.11*sin(a),-1.13*cos(a),0)); dr=V((sin(a)*1.0,-cos(a)*.9,.42)).normalized(); tube([b,b+dr*ln*.5+V((0,0,-.02)),b+dr*ln+V((0,0,.07))],[.05,.035,.006],HAIR,U)
            s.eyes.append((gz,U,L,sg))
        s.br=[tube([(0,0,0)]*5,[.03,.052,.056,.045,.012],HAIR,f,name='sourcil') for _ in range(2)]
        # bouche
        s.NX=25; s.NY=9
        def grid(m): 
            fs=[(j*s.NX+i,j*s.NX+i+1,(j+1)*s.NX+i+1,(j+1)*s.NX+i) for j in range(s.NY-1) for i in range(s.NX-1)]; o=mesh('b',[(0,0,0)]*(s.NX*s.NY),fs,m); o.parent=f; return o
        s.mo,s.te,s.to=grid(MO),grid(TEE),grid(TON); s.lu=tube([(0,0,0)]*13,[.02]*13,LIP,f); s.ll=tube([(0,0,0)]*13,[.02]*13,LIP,f)
        s.cheveux(); s.corps(); s.tears=[sphere(lambda d:V((d.x*.042*(1-.45*max(0,d.z)),d.y*.028,d.z*.052+(.045*max(0,d.z)**3))),TEAR,28,20) for _ in range(4)]
        for o in s.tears: o.parent=f
    def cheveux(s):
        f=s.f; pu=[V((sg*.80,.16,.66)) for sg in(-1,1)]
        def hair(d):
            b=H(d); az=math.asin(max(-1,min(1,d.z))); ax=math.atan2(d.x,-d.y); u=abs(ax)
            line=.66-.10*min(1,u/.5)**2-.62*ease((u-.75)/.55)-.45*ease((u-1.5)/.5)   # naissance des cheveux
            k=ease((az-line)/.16); q=pu[1 if d.x>0 else 0].normalized(); w=d-q; an=math.atan2(w.dot(V((0,1,0)).cross(q)),w.dot(V((0,1,0)))); part=exp(-(d.x/.045)**2)*(d.z>0)
            return b*(.965+k*(.115+.016*sin(an*26)*min(1,w.length*2)-.075*part))
        sphere(hair,HAIR,300,200,'casque').parent=f
        rg=random.Random(4)
        s.puf=[]
        for p in pu:
            pe=empty(p*1.0,f); s.puf.append(pe)
            c=V((p.x*1.42,p.y*1.5+.02,p.z*1.50)); q0=ell(c-p,(.42,.42,.41),HAIR); q0.parent=pe
            bpy.ops.mesh.primitive_torus_add(major_radius=.17,minor_radius=.055,major_segments=40,minor_segments=14); t=C.object; t.data.materials.append(ELA); t.parent=pe; t.location=p*.06; t.rotation_euler=p.to_track_quat('Z','Y').to_euler(); t.data.polygons.foreach_set('use_smooth',[True]*len(t.data.polygons))
            cu=bpy.data.curves.new('boucles','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=3; cu.resolution_u=3; cu.use_fill_caps=True; cu.materials.append(HAIR); o=link(bpy.data.objects.new('boucles',cu)); o.parent=pe; o.location=-p; N=300
            for i in range(N):
                z=1-2*(i+.5)/N; a=i*2.39996; q=math.sqrt(1-z*z); d=V((q*cos(a),q*sin(a),z)); 
                if d.dot(-p.normalized())>.80: continue
                A=d.orthogonal().normalized(); B=d.cross(A); L=rg.uniform(.15,.24); hr=rg.uniform(.044,.060); ph=rg.uniform(0,6.3); sg=rg.choice((-1,1)); turns=rg.uniform(1.6,2.3); sp=cu.splines.new('NURBS'); n=15; sp.points.add(n-1); sp.use_endpoint_u=True; sp.order_u=4; dr=(A*rg.uniform(-1,1)+B*rg.uniform(-1,1))*.10
                for j in range(n):
                    u=j/(n-1); w=ph+sg*turns*2*pi*u; r=hr*(.75+.5*u); q_=c+d*(.33+L*u)+dr*u*u+A*r*cos(w)+B*r*sin(w); sp.points[j].co=(*q_,1); sp.points[j].radius=.037*(1-.40*u)
        for sg in(-1,1):   # petites mèches
            for a,l in((.16,.13),(.95,.16)):
                b=P(sg*a,.60 if a<.5 else .42,.03); tube([b,b+V((sg*.05,-.05,-l*.5)),b+V((sg*.11,-.045,-l*.9)),b+V((sg*.15,-.02,-l*.6))],[.024,.022,.016,.005],HAIR,f)
    def corps(s):
        ch=s.chest
        T=fuse([ell((0,0,.00),(.335,.265,.20),PYJ),ell((0,-.025,.26),(.30,.25,.30),PYJ),ell((0,0,.52),(.285,.21,.22),PYJ),ell((0,.01,.65),(.265,.155,.10),PYJ)],PYJ,.022,10); T.parent=ch; s.torse=T
        nk=capsule((0,0,.66),(0,-.01,1.08),.105,.10,SKIN); nk.parent=ch
        for sg in(-1,1):   # col
            c=tube([(sg*.012,-.165,.700),(sg*.075,-.172,.705),(sg*.140,-.125,.745),(sg*.155,-.01,.775),(sg*.095,.105,.785),(0,.130,.785)],[.022,.046,.048,.042,.038,.038],PAS,ch); 
        for z in(.56,.36,.16): y=min(-.025-.25*max(0,1-((z-.26)/.30)**2)**.5,-.21*max(0,1-((z-.52)/.22)**2)**.5); ell((0,y+.004,z),(.027,.016,.027),BTN).parent=ch
        tube([(.322*sin(a),-.250*cos(a),-.10) for a in np.linspace(0,2*pi,17)],[.022]*17,PAS,ch)
        s.arm=[];s.leg=[]
        for sg in(-1,1):
            a=tube([(0,0,0)]*5,[.20,.205,.19,.185,.20],PYJ,s.hips); ep=ell((sg*.245,.005,.635),(.125,.122,.115),PYJ); ep.parent=s.hips; hnd=empty((0,0,0),s.hips); cu=ell((0,0,-.01),(.118,.118,.036),PAS); cu.parent=hnd
            L=[ell((0,0,.17),(.125,.085,.14),SKIN),capsule((0,0,-.02),(0,0,.10),.10,.10,SKIN)]
            for k,(x,ln,sp) in enumerate(((-.100,.17,-.34),(-.036,.215,-.11),(.036,.215,.10),(.100,.16,.32))): sp*=.62; q=[(x,0,.24)]+[(x+sin(sp)*ln*u,.115*u*u,.25+ln*cos(sp)*u*(1-.12*u)) for u in(.35,.7,1)]; L.append(tube(q,[.047,.045,.042,.038],SKIN))
            L.append(capsule((-sg*.09,.0,.10),(-sg*.175,.05,.235),.050,.042,SKIN)); m=fuse(L,SKIN,.0095,4); m.scale=(.80,)*3; m.parent=hnd; s.arm.append((a,hnd,sg))
            l=tube([(0,0,0)]*4,[.255,.245,.235,.25],PYJ,s.root); cf=ell((sg*.25,0,.22),(.185,.185,.05),PAS); cf.parent=s.root
            sl=fuse([ell((sg*.27,-.12,.11),(.20,.33,.155),SLI),ell((sg*.27,-.28,.13),(.185,.19,.14),SLI)],SLI,.02,8); sl.parent=s.root
            for e in(-1,1): ell((sg*.27+e*.075,-.20,.30),(.040,.03,.12),SLI,(.25,e*.25,0)).parent=s.root
            for e in(-1,1): ell((sg*.27+e*.06,-.452,.165),(.018,.012,.022),PUP,n=16).parent=s.root
            s.leg.append((l,sg))
    def pose(s,bob=0,sway=0,lean=0,head=(0,0,0),armL=None,armR=None,hl=None,hr=None,lag=(0,0,0)):
        for pe in s.puf: pe.rotation_euler=[R(x) for x in lag]
        s.hips.location=(sway,0,1.02+bob); s.chest.rotation_euler=(R(lean),0,-sway*.6); s.chest.scale=(1-.12*bob,1-.12*bob,1+.2*bob); s.hd.rotation_euler=(R(head[0]),R(head[2]),R(head[1]))
        for (a,h,sg),q in zip(s.arm,(armL,armR)):   # q=(coude,poignet,direction de la main,normale de la paume)
            sh=V((sg*.33,0,.775)); q=q or REPOS; e,w,d,n=[V((sg*x[0],x[1],x[2])) for x in q]
            setp(a,[sh,sh.lerp(e,.55)+V((sg*.03,0,.03)),e,e.lerp(w,.6),w],[.212,.208,.196,.19,.20]); h.location=w; z=(d if d.length else w-e).normalized(); y=(n-z*n.dot(z)).normalized(); x=y.cross(z); h.rotation_mode='QUATERNION'; h.rotation_quaternion=Matrix((x,y,z)).transposed().to_quaternion()
        for l,sg in s.leg: a=V((sg*.27+sway,0,.95+bob)); b=V((sg*.25,0,.22)); setp(l,[a,a.lerp(b,.33),a.lerp(b,.7),b],[.27,.255,.24,.25])
    def face(s,t=0,gx=0,gz=0,blink=0,wide=0,cheek=0,bin=0,bout=0,smile=0,open_=0,wid=.30,teeth=1,tear=None,lidu=0):
        for gaze,U,L,sg in s.eyes:
            gaze.rotation_euler=(R(-gz),0,R(gx)); up=lerp(40+16*wide-7*cheek-lidu,-36,blink); lo=lerp(-54+12*cheek,-38,blink); U.rotation_euler=(R(-up),0,0); L.rotation_euler=(R(-lo),0,0)
        for b,sg in zip(s.br,(-1,1)):
            base=.400+.05*wide; zi=base+bin*.11; zo=base-.05+bout*.10; pts=[P(sg*ax,lerp(zi,zo,k)+.055*sin(pi*min(1,k*1.05)),.035-.01*k) for k,ax in zip((0,.25,.5,.75,1),(.17,.28,.40,.52,.66))]; setp(b,pts,[.010,.027,.031,.024,.007])
        jo=max(0,smile)*.060+cheek*.02; s.tm.vertices.foreach_set('co',(s.t0+s.tn*(s.kj*jo)[:,None]+np.array([0,0,1.])*(s.kj*jo*.6-s.km*open_*.05)[:,None]).ravel()); s.tm.update()
        xs=np.linspace(-1,1,s.NX); cz=-.525; cn=lambda x:cz+smile*.13*(x*x-.35)   # commissures
        up=lambda x:cn(x)+open_*.075*(1-x*x)**.6*(1-.9*max(0,smile)); lo=lambda x:cn(x)-open_*.26*(1-x*x)**.55
        W=wid*(1+.18*smile-.0*open_); pt=lambda x,z,o:P(x*W,z,o)
        def fill(ob,a,b,o,xr=1): 
            v=[pt(x*xr,lerp(a(x*xr),b(x*xr),j/(s.NY-1)),o) for j in range(s.NY) for x in xs]; ob.data.vertices.foreach_set('co',np.array(v).ravel()); ob.data.update()
        fill(s.mo,up,lo,.008); th=.30*open_*.26; s.te.hide_render=bool(open_<.12 or not teeth); s.to.hide_render=bool(open_<.25)
        fill(s.te,lambda x:up(x),lambda x:max(lo(x),up(x)-min(.055,.5*(up(x)-lo(x)))),.014,.90); fill(s.to,lambda x:lerp(lo(x),up(x),.42*(1-(x/.75)**2) if abs(x)<.75 else 0),lo,.014,.72)
        q=np.linspace(-1,1,13); r=[.006]+[.015]*11+[.006]; setp(s.lu,[pt(x,up(x),.010) for x in q],r); setp(s.ll,[pt(x,lo(x),.010) for x in q],[.006]+[.020]*11+[.006])
        for i,o in enumerate(s.tears):
            o.hide_render=True
            if tear is not None and t>=tear:
                sg=-1 if i%2 else 1; u=((t-tear)*.42+(i//2)*.5+(.22 if i%2 else 0)); 
                if (t-tear)*.42+(.22 if i%2 else 0)<(i//2)*.5 and i>1: continue
                u%=1; az=lerp(-.225,-.72,u**1.4); o.location=P(sg*(.47+.16*sin(pi*u*.6)),az,.022); k=smooth(0,.12,u)*(1-smooth(.85,1,u)); o.scale=(k+.001,)*3; o.hide_render=bool(k<.02)
def light(l,e,col,size,tgt,kind='AREA'):
    d=bpy.data.lights.new('l',kind); d.energy=e; d.color=col
    if kind=='AREA': d.size=size
    else: d.shadow_soft_size=size
    o=link(bpy.data.objects.new('l',d)); o.location=l; o.rotation_euler=(V(tgt)-V(l)).to_track_quat('-Z','Y').to_euler(); return o
def cam(l,t,lens=60,f=2.8,foc=None):
    if not S.camera: d=bpy.data.cameras.new('c'); d.sensor_fit='VERTICAL'; d.sensor_height=36; S.camera=link(bpy.data.objects.new('c',d))
    o=S.camera; d=o.data; d.lens=lens; d.dof.use_dof=True; d.dof.aperture_fstop=f/10; o.location=l; o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler(); d.dof.focus_distance=(V(foc or t)-V(l)).length
def setup(W,H_,spp):
    S.render.engine='CYCLES'; c=S.cycles; c.samples=spp; c.use_denoising=True; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='FAST'; c.denoising_quality='BALANCED'; c.max_bounces=4; c.use_adaptive_sampling=True; c.adaptive_threshold=.03; S.render.threads_mode='FIXED'; S.render.threads=int(os.environ.get('TH','4')); S.render.use_persistent_data=True
    S.render.resolution_x=W; S.render.resolution_y=H_; S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Punchy'; S.render.image_settings.file_format='JPEG'; S.render.image_settings.quality=95
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.68,.95,1); w.node_tree.nodes['Background'].inputs[1].default_value=.35
