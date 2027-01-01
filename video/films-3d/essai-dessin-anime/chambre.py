# ---- décor : chambre la nuit
MUR=mat('mur',(.050,.095,.27),.9,bump=.15,bs=14); SOL=mat('sol',(.16,.10,.09),.7); BOIS=mat('bois',(.42,.22,.10),.5,bump=.2,bs=20); CIEL=mat('ciel',(.012,.035,.13),1,emit=.9); LUNE=mat('lune',(1,.90,.66),1,emit=3.2); AMP=mat('ampoule',(1,.60,.22),.5,emit=9); RID=mat('rideau',(.80,.50,.26),.9,sheen=.5); ETO=mat('etoile',(.95,.80,.42),.7)
def quad(p,m): return mesh('q',p,[(0,1,2,3)],m,False)
def boite(c,s,m,r=.05): bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=C.object; o.scale=s; bpy.ops.object.transform_apply(location=False); b=o.modifiers.new('b','BEVEL'); b.width=r; b.segments=4; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.modifiers.new('n','WEIGHTED_NORMAL'); return o
Y=3.6; quad([(-9,Y,-1),(9,Y,-1),(9,Y,9),(-9,Y,9)],MUR); quad([(-9,-9,0),(9,-9,0),(9,Y,0),(-9,Y,0)],SOL)
wx,wz=-1.75,3.5; quad([(wx-1.05,Y-.04,wz-1.35),(wx+1.05,Y-.04,wz-1.35),(wx+1.05,Y-.04,wz+1.35),(wx-1.05,Y-.04,wz+1.35)],CIEL); ell((wx+.35,Y-.10,wz+.62),(.30,.03,.30),LUNE)
for x in(-1.12,1.12): boite((wx+x,Y-.1,wz),(.16,.2,2.9),BOIS)
for z in(-1.42,1.42): boite((wx,Y-.1,wz+z),(2.5,.24 if z>0 else .42,.16),BOIS)
boite((wx,Y-.1,wz),(.09,.12,2.7),BOIS,.02); boite((wx,Y-.1,wz+.25),(2.2,.12,.09),BOIS,.02)
rg=random.Random(2)
for _ in range(22): ell((wx+rg.uniform(-.95,.95),Y-.07,wz+rg.uniform(-1.2,1.25)),(.018,.01,.018),GLINT,n=10)
for sg in(-1,1):
    vs=[];n=60
    for z in(wz+1.65,wz-1.75):
        for i in range(n): u=i/(n-1); vs.append((wx+sg*(1.0+.55*u),Y-.28+.07*sin(u*34),z))
    mesh('rid',vs,[(i,i+1,n+i+1,n+i) for i in range(n-1)],RID)
LP=[]
for i in range(13): u=i/12; x=-.2+3.6*u; z=4.75-.42*sin(pi*((u*3)%1)); LP.append((x,Y-.25,z)); ell((x,Y-.28,z-.07),(.06,.06,.08),AMP,n=14)
tube([V(p) for p in LP],[.012]*13,BOIS)
def etoile(c,r):
    vs=[(c[0]+(r if i%2==0 else r*.45)*sin(i*pi/5),c[1],c[2]+(r if i%2==0 else r*.45)*cos(i*pi/5)) for i in range(10)]; o=mesh('et',vs,[tuple(range(10))],ETO,False); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.06; b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=3
for c,r_ in(((1.05,Y-.1,3.75),.22),((1.95,Y-.1,3.2),.30),((2.75,Y-.1,3.95),.20),((1.3,Y-.1,2.75),.15)): etoile(c,r_)
boite((2.0,2.7,.75),(1.9,1.2,1.5),BOIS,.08)
DOU=mat('doudou',(.55,.33,.16),.95,sheen=.7,bump=.5,bs=30); MUS=mat('museau',(.80,.60,.38),.9,sheen=.5)
fuse([ell((1.75,2.5,1.85),(.34,.29,.38),DOU),ell((1.75,2.45,2.42),(.33,.29,.29),DOU)]+[ell((1.75+e*.25,2.47,2.66),(.12,.08,.12),DOU) for e in(-1,1)]+[ell((1.75+e*.33,2.3,1.95),(.12,.24,.12),DOU) for e in(-1,1)],DOU,.03,5); ell((1.75,2.20,2.36),(.14,.09,.11),MUS)
for e in(-1,1): ell((1.75+e*.11,2.185,2.50),(.032,.02,.036),PUP,n=14)
ell((1.75,2.115,2.39),(.04,.02,.03),PUP,n=14)
