import bpy,sys,math,random
from mathutils import Vector as V, noise
from math import sin,cos,pi,radians as R
pass
FPS=12
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; C=bpy.context
# ---------- matières ----------
def mat(name,col,rough=.6,sss=0,bump=0,bs=60,emit=0,metal=0,coat=0,sheen=0,kind='noise',col2=None,cs=3):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=m.node_tree.nodes; l=m.node_tree.links; b=n['Principled BSDF']
    c=(*col,1); b.inputs['Base Color'].default_value=c; b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal
    b.inputs['Coat Weight'].default_value=coat; b.inputs['Sheen Weight'].default_value=sheen
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.06,.02,.01); b.inputs['Subsurface Scale'].default_value=.4
    if emit: b.inputs['Emission Color'].default_value=c; b.inputs['Emission Strength'].default_value=emit
    if bump or col2:
        tc=n.new('ShaderNodeTexCoord')
    if bump:
        t=n.new('ShaderNodeTexNoise' if kind=='noise' else 'ShaderNodeTexWave'); t.inputs['Scale'].default_value=bs
        if kind!='noise': t.inputs['Distortion'].default_value=1.5
        bp=n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.01
        l.new(tc.outputs['Object'],t.inputs['Vector']); l.new(t.outputs[0],bp.inputs['Height']); l.new(bp.outputs[0],b.inputs['Normal'])
    if col2:
        mp=n.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(cs*6,cs*.5,cs*6); t2=n.new('ShaderNodeTexNoise'); t2.inputs['Detail'].default_value=6
        mx=n.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=c; mx.inputs[7].default_value=(*col2,1)
        l.new(tc.outputs['Object'],mp.inputs[0]); l.new(mp.outputs[0],t2.inputs['Vector']); l.new(t2.outputs[0],mx.inputs[0]); l.new(mx.outputs[2],b.inputs['Base Color'])
    return m
SKIN=mat('peau',(.27,.115,.055),.48,sss=.25); SKING=mat('peauF',(.30,.135,.065),.48,sss=.25); SKINK=mat('peauE',(.31,.14,.07),.45,sss=.25)
HAIR=mat('cheveux',(.012,.008,.007),.75,bump=1,bs=45,sheen=.3)
NAVY=mat('laine_marine',(.012,.04,.17),.95,bump=.7,bs=170,sheen=.06); CREAM=mat('laine_creme',(.78,.64,.46),.95,bump=.7,bs=170,sheen=.1)
COAT=mat('manteau',(.055,.05,.05),.95,bump=.5,bs=400,sheen=.5); GOWN=mat('pyjama',(.75,.42,.40),.85,bump=.3,bs=200,sheen=.4)
WOOD=mat('bois',(.20,.095,.04),.42,col2=(.09,.04,.018),coat=.15); FLOOR=mat('parquet',(.17,.085,.04),.35,col2=(.08,.038,.018),coat=.25,cs=2)
WALL=mat('mur',(.42,.36,.30),.9,bump=.15,bs=120); DOOR=mat('porte',(.55,.47,.38),.55); WHITE=mat('assiette',(.85,.82,.76),.18,coat=.6)
BRASS=mat('laiton',(.75,.5,.2),.25,metal=1); BLACK=mat('noir',(.01,.01,.012),.4); TEDDY=mat('doudou',(.40,.24,.12),1,bump=1,bs=120,sheen=.6); LIPS=mat('trait',(.05,.018,.012),.6); TEAR=mat('larme',(.75,.85,1),.03,emit=.12,coat=1); PINK=mat('ruban',(.8,.25,.25),.6)
FOOD=mat('plat',(.62,.22,.05),.5,bump=1,bs=30); RICE=mat('riz',(.9,.78,.5),.7,bump=1,bs=90)
# ---------- formes ----------
def setm(o,m):
    o.data.materials.clear(); o.data.materials.append(m)
    for p in getattr(o.data,'polygons',[]): p.use_smooth=True
    return o
def box(l,s,m,rot=(0,0,0),bev=.012):
    bpy.ops.mesh.primitive_cube_add(size=1,location=l,rotation=rot); o=C.object; o.scale=s; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=3
    o.data.materials.append(m); 
    for p in o.data.polygons: p.use_smooth=bool(bev)
    if bev: o.modifiers.new('w','WEIGHTED_NORMAL')
    return o
def ell(l,s,m,rot=(0,0,0),seg=48):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=1,location=l,rotation=rot); o=C.object; o.scale=s; return setm(o,m)
def cap(a,b,r1,r2,m):
    a,b=V(a),V(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=32,radius1=r1,radius2=r2,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler()); o=setm(C.object,m)
    return [o,ell(a,(r1,)*3,m,seg=32),ell(b,(r2,)*3,m,seg=32)]
def fuse(objs,m,vox=.012,sm=8):
    objs=[x for o in objs for x in (o if isinstance(o,list) else [o])]
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    C.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=C.object; bpy.ops.object.transform_apply()
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.iterations=sm; s.factor=.6
    for md in ('r','s'): bpy.ops.object.modifier_apply(modifier=md)
    return setm(o,m)
def curve(pts,r,m):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=4; sp=c.splines.new('NURBS'); sp.points.add(len(pts)-1); sp.use_endpoint_u=True
    for p,q in zip(sp.points,pts): p.co=(*q,1)
    o=bpy.data.objects.new('c',c); C.collection.objects.link(o); c.materials.append(m); c.use_fill_caps=True; return o
def curls(center,rad,m,n=260,r=.022,front=None,seed=1,squash=(1,1,1)):
    """boucles : petites sphères sur une coque, fusionnées"""
    random.seed(seed); L=[]
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=r); base=C.object; me=base.data
    for p in me.polygons: p.use_smooth=True
    me.materials.append(m); bpy.data.objects.remove(base)
    for i in range(n):
        z=1-2*(i+.5)/n; a=i*2.39996; q=math.sqrt(1-z*z); d=V((q*cos(a),q*sin(a),z))
        if front and not front(d): continue
        o=bpy.data.objects.new('b',me); C.collection.objects.link(o); k=1+random.uniform(-.04,.07)
        o.location=V(center)+V((d.x*squash[0],d.y*squash[1],d.z*squash[2]))*rad*k; s=random.uniform(.8,1.35); o.scale=(s,s,s*.85); L.append(o)
    return L
def empty(l): 
    o=bpy.data.objects.new('e',None); C.collection.objects.link(o); o.location=l; return o
def par(objs,e):
    C.view_layer.update()
    for o in objs:
        for x in (o if isinstance(o,list) else [o]):
            if x.parent is None: x.parent=e; x.matrix_parent_inverse=e.matrix_world.inverted()
def light(kind,l,e,col,size=1,rot=None,target=None,spot=None):
    d=bpy.data.lights.new('l',kind); d.energy=e; d.color=col
    if kind=='AREA': d.size=size
    if kind in('SPOT','POINT'): d.shadow_soft_size=size
    if spot: d.spot_size=R(spot); d.spot_blend=.6
    o=bpy.data.objects.new('l',d); C.collection.objects.link(o); o.location=l
    if target: o.rotation_euler=(V(target)-V(l)).to_track_quat('-Z','Y').to_euler()
    return o
WARM=(1,.86,.72); COLD=(.28,.45,1)
# ---------- personnages ----------
TEARS=[]; MOUTH=[]
def face(c,r,m,smile=True,scale=1,turn=0,eyes='closed',tear=False):
    """petit visage doux tourné vers -Y, pivoté de turn autour de Z"""
    e=empty(c); L=[]; k=r
    def P(ax,az,off=1.0):  # point sur le visage
        x=sin(ax)*cos(az);y=-cos(ax)*cos(az);z=sin(az); return V((x*k*.97,y*k*.95,z*k*1.04))*off+V(c)
    for s in(-1,1):
        if eyes=='closed': L.append(curve([P(s*(.42+dx),-.03+dz,1.012) for dx,dz in((-.17,0),(-.09,-.075),(.09,-.075),(.17,.0))],k*.022,LIPS))
        L.append(curve([P(s*(.42+dx),.30+dz,1.01) for dx,dz in(((-.17,.02),(0,.07),(.18,.0)) if smile else ((-.17,.13),(0,.075),(.18,-.03)))],k*.03,HAIR))
        L.append(ell(P(s*.62,-.27,.93),(k*.16,k*.1,k*.13),m,seg=24))
    L.append(ell(P(0,-.17,1.0),(k*.10,k*.09,k*.075),m,seg=24))
    if tear:
        for s,ph in((1,0),(-1,2.6)):
            o=ell(P(s*.44,-.2,1.0),(k*.028,k*.02,k*.045),TEAR,seg=20); L.append(o); TEARS.append((o,P,s,ph,k))
    a=.09 if smile else -.075
    L.append(curve([P(x,-.47+abs(x)*abs(x)*a*9,1.005) for x in(-.26,-.13,0,.13,.26)],k*.024,LIPS))
    mo=ell(P(0,-.475+a*.3,.985),(k*.10,k*.05,k*.02),LIPS,seg=24); mo.hide_render=True; MOUTH.append((mo,L[-1],k)); L.append(mo)
    par(L,e); e.rotation_euler=(0,0,turn); return e
def girl(kneel=False):
    """petite fille, tournée vers +Y (de dos pour une caméra en -Y)"""
    L=[]; root=empty((0,0,0)); h=.38 if kneel else .82   # hauteur base du cou
    hd=V((0,0,h+.21)); HR=.165
    if kneel:
        L.append(fuse([cap((0,.0,.12),(0,.02,h-.06),.17,.10,GOWN),cap((-.09,-.13,.07),(-.09,.17,.08),.075,.085,GOWN),cap((.09,-.13,.07),(.09,.17,.08),.075,.085,GOWN),
            cap((-.115,.02,h-.07),(-.15,.13,h-.2),.05,.047,GOWN),cap((.115,.02,h-.07),(.15,.13,h-.2),.05,.047,GOWN),cap((-.15,.13,h-.2),(-.035,.235,h-.10),.047,.036,GOWN),cap((.15,.13,h-.2),(.035,.235,h-.10),.047,.036,GOWN)],GOWN,.009,10))
        for s in(-1,1): L.append(fuse([cap((s*.09,-.17,.045),(s*.085,-.27,.03),.036,.028,SKINK)],SKINK,.007,4))
        L.append(fuse([cap((s*.028,.24,h-.095),(s*.012,.275,h-.0),.032,.022,SKINK) for s in(-1,1)],SKINK,.006,4))
    else:
        L.append(fuse([cap((0,0,.33),(0,0,h-.07),.205,.095,GOWN),cap((-.11,0,h-.08),(-.19,.02,h-.33),.05,.042,GOWN),cap((.11,0,h-.08),(.175,.06,h-.30),.05,.042,GOWN)],GOWN,.009,10))
        for s in(-1,1): L.append(fuse([cap((s*.075,0,.30),(s*.07,0,.05),.048,.036,SKINK),cap((s*.07,-.01,.035),(s*.075,.08,.03),.036,.034,SKINK)],SKINK,.008,5))
        L.append(ell((-.197,.025,h-.375),(.034,.036,.045),SKINK)); L.append(ell((.18,.075,h-.34),(.034,.036,.045),SKINK))
    e=empty((0,0,h)); hL=[ell(hd,(HR*.97,HR*.95,HR*1.03),SKINK),cap((0,0,h-.05),(0,0,h+.08),.05,.05,SKINK)]
    for s in(-1,1): hL.append(ell(hd+V((s*HR*.97,.0,-.03)),(.022,.034,.042),SKINK))
    hL+= [ell(hd+V((0,-.012,.018)),(HR*1.03,HR*1.0,HR*1.04),HAIR)] if False else curls(hd+V((0,-.008,.012)),HR*.99,HAIR,900,.0165,front=lambda d:d.y<.42+.55*d.z and d.z>-.42)
    for s in(-1,1):
        c=hd+V((s*.145,-.03,.15)); hL+=[ell(c,(.075,.075,.072),HAIR)]+curls(c,.078,HAIR,190,.02,seed=5+s)
        hL.append(ell(hd+V((s*.095,-.022,.098)),(.036,.036,.03),PINK))
    if True:
        f=face(hd,HR,SKINK,smile=not kneel,tear=kneel); f.rotation_euler=(0,0,pi); hL.append(f)
    par(hL,e); par(L+[e],root); root['h']=1; return root,e
def teddy(l,rot=(0,0,0),s=1):
    e=empty((0,0,0)); L=[fuse([ell((0,0,.09),(.065,.055,.08),TEDDY),ell((0,0,.205),(.06,.055,.055),TEDDY)]+[ell((k*.045,0,.25),(.022,.014,.022),TEDDY) for k in(-1,1)]+[cap((k*.05,0,.13),(k*.105,-.02,.07),.024,.022,TEDDY) for k in(-1,1)]+[cap((k*.035,-.02,.035),(k*.055,-.10,.025),.028,.026,TEDDY) for k in(-1,1)],TEDDY,.006,4)]
    for k in(-1,1): L.append(ell((k*.022,-.052,.215),(.007,.005,.008),BLACK,seg=16))
    L.append(ell((0,-.058,.197),(.011,.008,.008),BLACK,seg=16)); par(L,e); e.location=l; e.rotation_euler=rot; e.scale=(s,)*3; return e
def adult(who,l,turn,lean=.1,arm=None,smile=True,tear=False):
    """assis à table, tourné vers -Y puis pivoté"""
    man=who=='M'; sk=SKIN if man else SKING; cl=NAVY if man else CREAM; w=.205 if man else .165; hz=.98 if man else .93
    root=empty((0,0,0)); L=[]
    parts=[cap((0,.02,.42),(0,0,hz-.10),w*.86,w*.80,cl),cap((-w,0,hz-.12),(w,0,hz-.12),.075,.075,cl)]
    for s in(-1,1):
        el=V((s*(w+.075),-.10,.80)); ha=V((s*.10,-.36,.835))
        if arm=='down': el=V((s*(w+.06),.01,.62)); ha=V((s*(w+.05),-.10,.36))
        if arm=='join': el=V((s*(w+.03),-.06,.68)); ha=V((s*.075,-.205,.80))
        parts+=[cap((s*w,0,hz-.12),el,.068,.056,cl),cap(el,ha,.056,.042,cl)]
        L.append(fuse([ell(ha+V((-s*.02,-.05,-.005)),(.04,.055,.028),sk),cap(ha,ha+V((0,-.03,0)),.032,.03,sk)],sk,.008,4))
    L.append(fuse(parts,cl,.012,10)); e=empty((0,0,hz)); hd=V((0,-.02,hz+.20)); HR=.155
    hL=[ell(hd,(HR*.93,HR*.95,HR*1.08),sk),cap((0,0,hz-.06),(0,-.01,hz+.09),.058,.055,sk)]
    for s in(-1,1): hL.append(ell(hd+V((s*HR*.94,.01,-.02)),(.02,.032,.042),sk))
    if man: hL+=curls(hd+V((0,.008,.012)),HR*.985,HAIR,2600,.0105,front=lambda d:d.y>-.62*1 +(-d.z*.9)+.38 and d.z>-.25)
    else:
        hL+=curls(hd+V((0,.008,.012)),HR*.99,HAIR,900,.0165,front=lambda d:d.y>-.45*d.z-.28+(.0 if d.z>0 else .3) and d.z>-.5)
        c=hd+V((0,.045,.205)); hL+=[ell(c,(.085,.085,.075),HAIR)]+curls(c,.088,HAIR,230,.022,seed=9)
        for s in(-1,1): hL.append(ell(hd+V((s*HR*.97,-.0,-.075)),(.011,.011,.011),BRASS,seg=16))
    hL.append(face(hd,HR,sk,smile=smile,tear=tear)); par(hL,e); par(L+[e],root); root.location=l; root.rotation_euler=(0,0,turn); return root,e
# ---------- décors ----------
def corridor(ajar=13):
    box((0,2,-.05),(1.5,8,.1),FLOOR,bev=0)
    for i in range(1,9): box((-.75+i*.167,2,.0005),(.004,8,.002),BLACK,bev=0)
    box((-.76,2,1.3),(.1,8,2.7),WALL,bev=0); box((.76,2,1.3),(.1,8,2.7),WALL,bev=0); box((0,2,2.65),(1.6,8,.1),WALL,bev=0)
    for s in(-1,1): box((s*.70,1.5,.06),(.02,5,.12),DOOR)
    y=3.6
    box((-.6,y,1.3),(.36,.12,2.7),WALL,bev=0); box((.6,y,1.3),(.36,.12,2.7),WALL,bev=0); box((0,y-.004,2.4),(1.52,.12,.65),WALL,bev=0)
    for s in(-1,1): box((s*.45,y-.03,1.04),(.07,.12,2.09),DOOR)
    box((0,y-.03,2.11),(.97,.12,.07),DOOR)
    h=empty((-.41,y,0)); D=[box((0,y,1.05),(.81,.045,2.05),DOOR)]+[box((0,y-.025,z),(.55,.012,hh),DOOR,bev=.01) for z,hh in((.55,.7),(1.5,.85))]+[ell((.33,y-.06,1.02),(.028,.028,.028),BRASS)]
    par(D,h); h.rotation_euler=(0,0,R(-ajar) if ajar<0 else R(ajar)); 
    # cuisine éclairée derrière
    box((0,6.4,1.3),(4,.1,2.7),WALL,bev=0); box((0,5.1,-.05),(4,2.9,.1),FLOOR,bev=0)
    light('AREA',(.5,5.6,1.7),190,WARM,.7,target=(.3,3.2,.3))
    for i,(x,yy) in enumerate(((-.655,2.2),(-.655,1.45),(.655,2.5))):   # cadres photo
        s=1 if x>0 else -1; box((x*1.06,yy,1.5+.05*(i%2)),(.02,.30,.38),WOOD); box((x*1.045,yy,1.5+.05*(i%2)),(.02,.22,.30),WHITE,bev=0)
def plate(l,covered=False,food=True):
    def disc(z,r,flip=1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=96,radius=1,depth=1); o=C.object; bpy.data.objects.remove(o)
        n=72; prof=[(0,0),(.55,0),(.62,.012),(.95,.055),(1,.062),(.99,.075),(.93,.066),(.6,.026),(.5,.016),(0,.016)]; vs=[];fs=[]
        for a,b in prof:
            for i in range(n): t=2*pi*i/n; vs.append((a*r*cos(t),a*r*sin(t),b*flip*r/ .14*.14*1.0*.9 ))
        for j in range(len(prof)-1):
            for i in range(n): fs.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i))
        me=bpy.data.meshes.new('p'); me.from_pydata(vs,[],fs); o=bpy.data.objects.new('p',me); C.collection.objects.link(o); o.location=(l[0],l[1],l[2]+z); return setm(o,WHITE)
    disc(0,.17)
    if covered: disc(.045,.155,-1.9).location.z=l[2]+.0275; ell((l[0],l[1],l[2]+.030),(.016,.016,.011),WHITE)
    elif food:
        rg=random.Random(5); gr=mat('grain',(.86,.76,.55),.55); pois=mat('pois',(.16,.33,.06),.45); car=mat('carotte',(.80,.27,.04),.45); sa=mat('sauce',(.36,.09,.02),.22,coat=.6,bump=.5,bs=60); po=mat('poulet',(.42,.17,.05),.38,coat=.5,bump=1,bs=45,col2=(.20,.07,.02),cs=8)
        def inst(n,c,rad,hh,s,m):
            for k in range(n):
                q=rg.uniform(0,2*pi); u=rg.random()**.5; z=hh*(1-u*u)**.5; x0,y0=c[0]+rad*u*cos(q),c[1]+rad*u*sin(q)
                if k==0: bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=1); inst.o=setm(C.object,m); o=inst.o
                else: o=inst.o.copy(); C.collection.objects.link(o)
                o.location=(x0,y0,l[2]+.014+z); o.scale=s; o.rotation_euler=(rg.uniform(-.6,.6),rg.uniform(-.6,.6),rg.uniform(0,6.3))
        ell((l[0]-.045,l[1]+.01,l[2]+.014),(.060,.064,.026),gr); inst(900,(l[0]-.045,l[1]+.01),.062,.028,(.0052,.0017,.0017),gr)
        ell((l[0]+.045,l[1]+.012,l[2]+.014),(.060,.062,.006),sa)
        fuse([cap((l[0]+.030,l[1]+.030,l[2]+.034),(l[0]+.062,l[1]-.004,l[2]+.032),.027,.019,po),cap((l[0]+.062,l[1]-.004,l[2]+.032),(l[0]+.090,l[1]-.036,l[2]+.030),.010,.0075,po)],po,vox=.0025,sm=6)
        inst(26,(l[0]-.010,l[1]-.062),.030,.006,(.0056,.0056,.0056),pois); inst(14,(l[0]+.022,l[1]-.060),.028,.006,(.0075,.0062,.0062),car)
def clock(l,h,m,r=.17):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r,depth=.04,location=l,rotation=(R(90),0,0)); setm(C.object,WOOD)
    bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=r*.88,depth=.045,location=(l[0],l[1]-.003,l[2]),rotation=(R(90),0,0)); setm(C.object,WHITE)
    y=l[1]-.032
    for i in range(12): a=i*pi/6; box((l[0]+sin(a)*r*.74,y+.006,l[2]+cos(a)*r*.74),(.008,.004,.026 if i%3 else .04),BLACK,rot=(0,a,0),bev=0)
    for a,L,w in((2*pi*((h%12)+m/60)/12,.5,.013),(2*pi*m/60,.72,.009)): box((l[0]+sin(a)*r*L/2,y,l[2]+cos(a)*r*L/2),(w,.005,r*L),BLACK,rot=(0,a,0),bev=0)
def rainwin(x,y,z,w,h,openang=0):
    box((x,y+1.4,z),(w*4,.02,h*3),mat('nuit',(.016,.032,.085),1,emit=.55),bev=0); random.seed(3)
    for i in range(26):
        c=random.choice([(1,.5,.15),(1,.7,.3),(.4,.6,1),(1,.3,.2)]); rr=random.uniform(.03,.10); ell((x+random.uniform(-1,1)*w*1.1,y+1.3,z+random.uniform(-.55,.25)*h),(rr,.004,rr),mat('b',c,1,emit=random.uniform(.6,2.2)),seg=20)
    fr=[]
    for s in(-1,1): box((x+s*(w/2+.03),y,z),(.07,.12,h+.13),DOOR); 
    box((x,y,z+h/2+.03),(w+.13,.12,.07),DOOR); box((x,y-.03,z-h/2-.04),(w+.2,.2,.06),DOOR)
    fr+=[box((x,y,z),(.035,.04,h),DOOR),box((x,y,z+.12),(w,.04,.03),DOOR)]
    g=mat('goutte',(.6,.75,1),.05,emit=.12); D=[]
    for i in range(420):
        o=ell((x+random.uniform(-.5,.5)*w,y-.02,z+random.uniform(-.5,.5)*h),((lambda k:(.0011,.001,random.uniform(.010,.026)) if i%4==0 else (k,.0016,k*random.uniform(1,1.5)))(random.uniform(.0012,.0030))),g,seg=10); D.append((o,o.location.z,random.uniform(.0,.22) if i%4==0 else 0))
    return D
def rain_at(D,t,z,h):
    for o,z0,v in D:
        if v: o.location.z=z-h/2+((z0-(z-h/2)-v*t)%h)
def kitchen(h,m):
    box((0,1,-.05),(5,6,.1),FLOOR,bev=0)
    wx,wz,ww,wh=.42,1.5,.95,1.15; y=2.0
    box((-1.55,y,1.3),(3-.03,.1,2.7),WALL,bev=0); box((1.95,y,1.3),(2.1,.1,2.7),WALL,bev=0); box((wx,y,.45),(ww+.1,.1,.95),WALL,bev=0); box((wx,y,2.4),(ww+.1,.1,.62),WALL,bev=0)
    D=rainwin(wx,y,wz,ww,wh); clock((-.45,1.92,1.72),h,m)
    for s in(-1,1): # rideaux
        o=box((wx+s*(ww/2+.16),1.86,1.45),(.26,.05,1.5),mat('rideau',(.42,.20,.12),.95,sheen=.4),bev=0); 
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); C.view_layer.objects.active=o; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.subdivide(number_cuts=40); bpy.ops.object.mode_set(mode='OBJECT')
        for v in o.data.vertices: v.co.y+=.03*sin(v.co.x*75)
        for p in o.data.polygons: p.use_smooth=True
    box((0,.45,.76),(1.35,.85,.045),WOOD); 
    for a in(-1,1):
        for b in(-1,1): box((a*.6,.45+b*.36,.37),(.06,.06,.74),WOOD)
    # suspension
    cap((0,.45,2.7),(0,.45,1.95),.004,.004,BLACK); bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=.21,radius2=.05,depth=.17,location=(0,.45,1.9),end_fill_type='NOTHING'); o=setm(C.object,mat('abat',(.75,.35,.13),.6)); sd=o.modifiers.new('s','SOLIDIFY'); sd.thickness=.006
    ell((0,.45,1.85),(.045,.045,.055),mat('amp',(1,.62,.3),1,emit=14))
    return D,wz,wh
def shade_mat():
    m=bpy.data.materials.new('ombre'); m.use_nodes=True; n=m.node_tree.nodes;l=m.node_tree.links; n.remove(n['Principled BSDF']); o=n['Material Output']
    t=n.new('ShaderNodeBsdfTransparent'); d=n.new('ShaderNodeEmission'); d.inputs[0].default_value=(.004,.007,.02,1); d.inputs[1].default_value=1; mx=n.new('ShaderNodeMixShader'); lw=n.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35
    mt=n.new('ShaderNodeMapRange'); mt.inputs[1].default_value=.02; mt.inputs[2].default_value=.62; mt.inputs[3].default_value=.94; mt.inputs[4].default_value=0
    l.new(lw.outputs['Facing'],mt.inputs[0]); l.new(mt.outputs[0],mx.inputs[0]); l.new(t.outputs[0],mx.inputs[1]); l.new(d.outputs[0],mx.inputs[2]); l.new(mx.outputs[0],o.inputs[0]); return m
def shadow(l,s=1):
    M=shade_mat(); o=fuse([cap((0,0,.2),(0,0,1.3),.30,.20,M),ell((0,-.03,1.72),(.13,.15,.19),M),cap((0,0,1.3),(0,-.02,1.62),.13,.07,M),cap((-.2,0,1.33),(-.42,-.25,1.0),.08,.04,M),cap((.2,0,1.33),(.42,-.25,1.0),.08,.04,M)]+[cap((s*.42,-.25,1.0),(s*(.40+.05*i),-.48,.98-.05*i),.022,.008,M) for s in(-1,1) for i in range(4)],M,.014,6)
    co=[v.co.copy() for v in o.data.vertices]
    def upd(t):
        for v,c in zip(o.data.vertices,co):
            k=.05+.10*max(0,1-c.z/1.2); q=noise.noise_vector(V((c.x*3,c.y*3,c.z*2.2-t*.9))); v.co=c+q*k
        o.data.update()
    o.location=l; o.scale=(s,)*3; return o,upd
def hand(m=SKIN):
    """main qui tient une poignée (axe X), dos de la main vers la caméra (-Y)"""
    L=[ell((0,-.030,.012),(.044,.022,.040),m),cap((0,-.02,.045),(0,-.005,.12),.030,.032,m)]
    for i in range(4):
        x=-.034+.0225*i; q=[(x,-.036,-.012),(x,-.030,-.040),(x,.002,-.046),(x,.018,-.026)]
        for a,b,r in zip(q,q[1:],(.0125,.0115,.0105)): L.append(cap(a,b,r,r-.0008,m))
    q=[(.040,-.022,.028),(.062,-.026,.004),(.058,-.018,-.022)]
    for a,b in zip(q,q[1:]): L.append(cap(a,b,.0135,.0115,m))
    h=fuse(L,m,.0035,5); return h
def cam(l,t,lens=35,f=2.0,focus=None):
    d=bpy.data.cameras.new('c'); d.lens=lens; d.sensor_fit='VERTICAL'; d.sensor_height=36; o=bpy.data.objects.new('c',d); C.collection.objects.link(o); S.camera=o
    d.dof.use_dof=True; d.dof.aperture_fstop=f*1.8
    def put(l,t,focus=None): o.location=l; o.rotation_euler=(V(t)-V(l)).to_track_quat('-Z','Y').to_euler(); d.dof.focus_distance=(V(focus or t)-V(l)).length
    put(l,t,focus); return put
ease=lambda x:(lambda x:x*x*(3-2*x))(max(0,min(1,x)))
mixv=lambda a,b,k:V(a).lerp(V(b),k)
world=bpy.data.worlds.new('w'); S.world=world; world.use_nodes=True; bg=world.node_tree.nodes['Background']; bg.inputs[0].default_value=(.10,.17,.42,1); bg.inputs[1].default_value=.05

def _door():
    box((0,.05,1.05),(1.0,.05,2.1),DOOR); 
    for z,hh in((.45,.6),(1.6,.8)): box((-.05,.02,z),(.62,.014,hh),DOOR,bev=.01)
    box((.42,.018,1.02),(.05,.012,.22),BRASS,bev=.006); cap((.42,.02,1.05),(.42,-.045,1.05),.011,.011,BRASS); lv=cap((.42,-.045,1.05),(.29,-.045,1.05),.0115,.010,BRASS)
    box((.60,.03,1.2),(.1,.16,2.6),DOOR); box((1.2,.1,1.3),(1.1,.1,2.7),WALL,bev=0)
