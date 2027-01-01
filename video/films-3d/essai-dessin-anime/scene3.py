import sys; A=sys.argv[:]; exec(open('vivant3.py').read())
shot=A[1]; out=A[3]; W=int(os.environ.get('W','1080')); Q_=int(os.environ.get('Q','6')); rg=random.Random(5)
def boite(c,s,m,r=.03,rot=(0,0,0)): bpy.ops.mesh.primitive_cube_add(size=1); o=C.object; o.scale=s; bpy.ops.object.transform_apply(location=False); o.location=c; o.rotation_euler=rot; b=o.modifiers.new('b','BEVEL'); b.width=min(r,min(s)*.45); b.segments=3; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); o.modifiers.new('n','WEIGHTED_NORMAL'); return o
MUR=mat('mur',(.16,.24,.42),.9); LAM=mat('lambris',(.62,.60,.56),.6); BOIS=mat('bois',(.36,.19,.09),.5,bump=.15,bs=12); BOIS2=mat('bois2',(.44,.25,.12),.5,bump=.15,bs=12); RID=mat('rideau',(.86,.62,.36),.9,sheen=.5); NEI=mat('neige',(.80,.86,.95),.7,sss=.15); AMP=mat('ampoule',(1,.62,.25),.5,emit=6); ETO=mat('etoile',(.95,.80,.42),.6); DRAP=mat('drap',(.82,.40,.34),.9,sheen=.5); OREI=mat('oreiller',(.9,.88,.82),.9,sheen=.4); TAP=mat('tapis',(.52,.30,.22),.95,sheen=.5,bump=.5,bs=26)
# ---- fenêtre percée dans le mur
Y=3.6; X0,X1,Z0,Z1=.15,3.05,1.35,4.35; E_=.35
for c,s in(((-5,Y+E_/2,3.5),(2*(X0+5),E_,7)),((8+X1/2-1.5,Y+E_/2,3.5),(2*(8-X1/2-1.5),E_,7)),(((X0+X1)/2,Y+E_/2,Z0/2),(X1-X0,E_,Z0)),(((X0+X1)/2,Y+E_/2,(Z1+7)/2),(X1-X0,E_,7-Z1))): 
    o=boite(c,s,MUR,.001); boite((c[0],Y+E_+.03,c[2]),(s[0]-.16 if s[0]>X1-X0+.1 else s[0]+.2,.06,s[2]),mat('facade0',(.30,.10,.07),.9,bump=.3,bs=6),.001)
for x in(X0,X1): boite((x,Y-.02,(Z0+Z1)/2),(.16,.14,Z1-Z0+.3),LAM)
for z in(Z1,): boite(((X0+X1)/2,Y-.02,z),(X1-X0+.3,.14,.18),LAM)
boite(((X0+X1)/2,Y-.10,Z0-.04),(X1-X0+.5,.42,.12),LAM); boite(((X0+X1)/2,Y+.22,(Z0+Z1)/2),(.05,.07,Z1-Z0),LAM,.015); boite(((X0+X1)/2,Y+.22,Z0+1.75),(X1-X0,.08,.07),LAM,.02)
for x in(X0+.05,X1-.05): boite((x,Y+.22,(Z0+Z1)/2),(.10,.10,Z1-Z0),LAM,.02)
for z in(Z0+.05,Z1-.05): boite(((X0+X1)/2,Y+.22,z),(X1-X0,.10,.10),LAM,.02)
fuse([ell((X0+.2+i*.19,Y+.33,Z0+.03),(.20,.14,.07+.03*rg.random()),NEI,n=20) for i in range(15)],NEI,.03,6)
tube([(X0-.7,Y-.28,Z1+.25),(1.6,Y-.28,Z1+.25),(X1+.7,Y-.28,Z1+.25)],[.035]*3,BOIS)
for sg in(-1,1):   # rideaux à vrais plis, retenus par une attache
    vs=[];n,m=110,40; xc=X0-.12 if sg<0 else X1+.12
    for j in range(m+1):
        v=j/m; z=Z1+.25-v*(Z1-.25); w=.62-.34*exp(-((v-.60)/.16)**2)
        for i in range(n): u=i/(n-1); a=u*2*pi*6+.5*sin(v*3+u*4); vs.append((xc+sg*(.62-w)*.6-sg*(u-.5)*w*2*.72,Y-.28+.075*sin(a)*(1-.45*exp(-((v-.60)/.10)**2))+.02*sin(a*2+v*5),z))
    o=mesh('rid',vs,[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m) for i in range(n-1)],RID); o.modifiers.new('s','SOLIDIFY').thickness=.02
    zt=Z1+.25-.60*(Z1-.25); tube([V((xc+sg*.2+.25*cos(a),Y-.28+.13*sin(a),zt+.03*sin(a))) for a in np.linspace(0,2*pi,13)],[.035]*13,ETO)
# ---- chambre
PLA=mat('plafond',(.45,.45,.47),.9); boite((.3,-1.5,5.75),(13,11,.1),PLA,.01); boite((-6.1,-1.5,2.9),(.1,11,5.8),MUR,.01); boite((6.6,-1.5,2.9),(.1,11,5.8),MUR,.01); boite((0,Y-.08,5.62),(13,.16,.2),LAM)
for i in range(34): boite((0,-5.4+i*.27,-.05),(18,.262,.1),mat(f'pl{i}',(lambda k:(.30*k,.165*k,.085*k))(rg.uniform(.78,1.15)),.45,bump=.08,bs=5),.008)
boite((X0/2-4.5,Y-.03,.55),(9+X0,.06,1.1),LAM,.01); boite((X1/2+6,Y-.03,.55),(12-X1,.06,1.1),LAM,.01); boite(((X0+X1)/2,Y-.03,.55),(X1-X0,.06,1.1),LAM,.01); boite((0,Y-.07,1.12),(18,.14,.08),LAM); boite((0,Y-.07,.1),(18,.14,.2),LAM)
for i in range(44): 
    x=-9+i*.42; boite((x,Y-.065,.62),(.03,.03,.95),LAM,.01)
boite((-3.6,2.35,.45),(2.9,2.1,.5),BOIS,.08); boite((-5.0,2.35,1.1),(.16,2.2,1.9),BOIS2,.08); boite((-3.5,2.3,.82),(2.7,2.0,.42),DRAP,.18); boite((-4.5,2.35,1.15),(.7,1.5,.30),OREI,.15,(0,-.25,0)); boite((-2.75,2.3,.95),(1.1,2.14,.32),mat('plaid',(.90,.72,.40),.95,sheen=.6,bump=.4,bs=30),.14)
boite((4.75,2.95,.85),(1.9,1.0,1.55),BOIS,.06)
for k in(0,1,2): boite((4.75,2.43,.40+k*.48),(1.7,.06,.42),BOIS2,.03); [ell((4.75+e*.4,2.38,.40+k*.48),(.05,.04,.05),ETO,n=16) for e in(-1,1)]
ell((4.35,2.9,1.72),(.16,.16,.16),mat('pied',(.25,.45,.50),.3,coat=.6)); AB=mat('abatjour',(1,.72,.42),.8,emit=2.2); vs=[(4.35+r_*cos(a),2.9+r_*sin(a),z) for z,r_ in((1.9,.34),(2.35,.22)) for a in np.linspace(0,2*pi,40,endpoint=False)]; mesh('abj',vs,[(i,(i+1)%40,40+(i+1)%40,40+i) for i in range(40)],AB)
for k,(h_,c_) in enumerate(((.42,(.6,.2,.15)),(.36,(.2,.4,.3)),(.46,(.85,.65,.25)),(.40,(.25,.3,.55)))): boite((4.95+k*.11,2.9,1.63+h_/2),(.09,.3,h_),mat(f'livre{k}',c_,.6),.01)
o=ell((.6,.7,.0),(2.3,1.7,.035),TAP,n=90)
def cadre(x,z,w,h,c): boite((x,Y-.05,z),(w,.07,h),BOIS2,.02); boite((x,Y-.09,z),(w-.14,.03,h-.14),mat('im',c,.7),.005)
cadre(-2.75,3.3,.55,.65,(.75,.55,.35)); cadre(-3.55,3.45,.5,.5,(.35,.55,.60))
# porte à taille d'adulte (2,05 m pour une enfant de 1,05 m)
PORTE=mat('porte',(.50,.47,.42),.6); boite((-1.35,Y-.10,1.56),(1.34,.10,3.12),PORTE,.02)
for x in(-2.08,-.62): boite((x,Y-.12,1.62),(.15,.16,3.24),LAM,.02)
boite((-1.35,Y-.12,3.24),(1.66,.18,.17),LAM,.02)
for x in(-1.65,-1.05):
    for z,h in((.75,1.0),(2.15,1.3)): boite((x,Y-.16,z),(.44,.04,h),LAM,.02)
ell((-.86,Y-.24,1.50),(.06,.06,.06),ETO,n=18)
for c,s in(((X0-.10,Y+E_+.08,(Z0+Z1)/2),(.26,.11,Z1-Z0+.46)),((X1+.10,Y+E_+.08,(Z0+Z1)/2),(.26,.11,Z1-Z0+.46)),(((X0+X1)/2,Y+E_+.078,Z1+.10),(X1-X0+.46,.10,.26)),(((X0+X1)/2,Y+.24,Z1+.04),(X1-X0+.3,.2,.12)),(((X0+X1)/2,Y+E_+.08,Z0-.12),(X1-X0+.50,.12,.22))): boite(c,s,LAM,.03)
boite((1.6,Y+E_+.045,-2.2),(24,.05,4.6),mat('facade1',(.30,.10,.07),.9,bump=.3,bs=6),.001)
LP=[]
for i in range(15): u=i/14; x=-5.2+4.9*u; z=4.9-.38*sin(pi*((u*3)%1)); LP.append((x,Y-.15,z)); ell((x,Y-.18,z-.07),(.05,.05,.07),AMP,n=14)
tube([V(p) for p in LP],[.010]*15,BOIS)
def etoile(c,r):
    vs=[(c[0]+(r if i%2==0 else r*.48)*sin(i*pi/5),c[1],c[2]+(r if i%2==0 else r*.48)*cos(i*pi/5)) for i in range(10)]; o=mesh('et',vs,[tuple(range(10))],ETO,False); m=o.modifiers.new('s','SOLIDIFY'); m.thickness=.06; b=o.modifiers.new('b','BEVEL'); b.width=.02; b.segments=3
for c,r_ in(((4.1,Y-.1,3.7),.20),((4.9,Y-.1,3.2),.28),((5.6,Y-.1,3.9),.18)): etoile(c,r_)
# ---- dehors : un vrai village sous la neige
def sol(x,y): d=y-Y; return -1.2+.5*sin(x*.13+1)*sin(y*.11)+.0009*d*d*(1+.5*sin(x*.09))+.25*sin(x*.5+y*.3)
nx,ny=90,80; vs=[(-45+90*i/(nx-1),Y+.5+80*(j/(ny-1))**1.5,0) for j in range(ny) for i in range(nx)]; vs=[(x,y,sol(x,y)) for x,y,_ in vs]; mesh('terre',vs,[(j*nx+i,j*nx+i+1,(j+1)*nx+i+1,(j+1)*nx+i) for j in range(ny-1) for i in range(nx-1)],NEI)
FEN=mat('fenetres',(1,.62,.24),.5,emit=5); 
def maison(x,y,s,rot,c):
    e=empty((x,y,sol(x,y)-.1),None,(0,0,rot),(s,)*3); m=mat('facade',c,.9); q=[boite((0,0,.9),(2,1.7,1.9),m)]
    vs=[(-1.2,-1.05,1.75),(1.2,-1.05,1.75),(1.2,1.05,1.75),(-1.2,1.05,1.75),(-1.2,0,2.95),(1.2,0,2.95)]; t=mesh('toit',vs,[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)],NEI,False); b=t.modifiers.new('b','BEVEL'); b.width=.12; b.segments=4; q+=[t,boite((.6,.2,2.75),(.3,.3,.8),m),boite((0,-.86,.55),(.38,.06,.95),BOIS)]
    for a,z in((-.6,1.1),(.6,1.1)): q.append(boite((a,-.86,z),(.42,.04,.50),FEN,.01)); q+=[boite((a,-.89,z),(.035,.03,.5),m,.005),boite((a,-.89,z),(.42,.03,.035),m,.005)]
    for o in q: o.parent=e
def sapin(x,y,s):
    vert=SAP; z=sol(x,y)
    for k in range(4): r=(.95-.2*k)*s; h=.9*s; z0=z+(.35+.55*k)*s; n=26; vs=[(x+r*(1+.07*sin(i*5.1+k))*cos(2*pi*i/n),y+r*(1+.07*sin(i*5.1+k))*sin(2*pi*i/n),z0) for i in range(n)]+[(x,y,z0+h)]; mesh('sap',vs,[(i,(i+1)%n,n) for i in range(n)],vert); vs=[(x+(a-x)*.72,y+(b-y)*.72,z0+h*.30+.02) for a,b,_ in vs[:n]]+[(x,y,z0+h+.03)]; mesh('sapn',vs,[(i,(i+1)%n,n) for i in range(n)],NEI)
SAP=mat('sapin',(.04,.13,.10),.8)
for a in((-2.2,13,1.25,.35,(.55,.30,.22)),(2.9,16,1.4,-.25,(.62,.50,.34)),(7.6,14,1.2,-.5,(.35,.42,.50)),(-7,19,1.5,.5,(.50,.42,.36)),(6.3,24,1.6,-.2,(.55,.32,.25)),(0,27,1.7,.15,(.45,.45,.5)),(12.5,21,1.5,-.5,(.6,.4,.3))): maison(*a)
for a in((.6,9.6,.85),(5.0,10.8,1.1),(-4.8,11.5,1.2),(9.5,18,1.5),(-.4,20,1.4),(3.6,21.5,1.5),(-10,15,1.6),(-3.6,23,1.7),(8.9,27,1.9)): sapin(*a)
LUNE=mat('lune',(1,.93,.76),1,emit=5); ell((8.6,60,24),(2.3,2.3,2.3),LUNE)
CIEL=mat('ciel',(.02,.05,.16),1); n=CIEL.node_tree.nodes; l=CIEL.node_tree.links; em=n.new('ShaderNodeEmission'); tc=n.new('ShaderNodeTexCoord'); sp=n.new('ShaderNodeSeparateXYZ'); rp=n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'],sp.inputs[0]); l.new(sp.outputs['Z'],rp.inputs[0]); rp.color_ramp.elements[0].color=(.20,.27,.50,1); rp.color_ramp.elements[1].color=(.012,.03,.12,1); rp.color_ramp.elements[1].position=.75; l.new(rp.outputs[0],em.inputs[0]); em.inputs[1].default_value=.8; l.new(em.outputs[0],n['Material Output'].inputs[0]); mesh('ciel',[(-90,75,-6),(90,75,-6),(90,75,60),(-90,75,60)],[(0,1,2,3)],CIEL,False)
for _ in range(110): ell((rg.uniform(-40,55),72,rg.uniform(13,52)),(rg.uniform(.08,.17),)*3,GLINT,n=8)
FL=[]; base=ell((0,0,-50),(1,1,1),mat('flocon',(.9,.94,1),.8,emit=.35),n=10)
for i in range(420): o=bpy.data.objects.new('fl',base.data); link(o); o.scale=(rg.uniform(.012,.026),)*3; FL.append((o,rg.uniform(-4,8),Y+.55+rg.random()**1.6*14,rg.uniform(0,7),rg.uniform(.55,.95),rg.uniform(0,6)))
def neige(t):
    for o,x,y,z,v,p in FL: o.location=(x+.18*sin(t*1.1+p)+.05*sin(t*2.7+2*p),y+.10*cos(t*.9+p),-1.2+((z-v*t)%7))
# ---- doudou
DOU=mat('doudou',(.60,.37,.18),.95,sheen=.8,bump=.6,bs=34); MUS=mat('museau',(.86,.68,.46),.9,sheen=.5); OUR=empty((0,0,0))
q=[fuse([ell((0,0,0),(.21,.18,.24),DOU),ell((0,-.02,.36),(.20,.18,.18),DOU)]+[ell((e*.155,0,.50),(.075,.05,.075),DOU) for e in(-1,1)]+[ell((e*.23,-.07,.08),(.075,.085,.17),DOU,(0,e*-.7,0)) for e in(-1,1)]+[ell((e*.13,-.19,-.17),(.085,.16,.085),DOU) for e in(-1,1)],DOU,.016,4),ell((0,-.185,.325),(.085,.06,.065),MUS)]+[ell((e*.07,-.185,.41),(.019,.014,.022),PUP,n=14) for e in(-1,1)]+[ell((0,-.245,.345),(.026,.016,.02),PUP,n=14)]+[ell((e*.13,-.345,-.17),(.05,.012,.05),MUS,n=18) for e in(-1,1)]
for e in(-1,1): q.append(ell((e*.055,-.165,.185),(.06,.03,.04),DRAP,(0,e*.3,0)))
q.append(ell((0,-.185,.185),(.022,.02,.022),DRAP,n=14))
for o in q: o.parent=OUR
OUR.rotation_mode='QUATERNION'; OUR.scale=(1.12,)*3
# ---- lumières
S.world=None
CLE=light((1.6,Y+1.2,4.9),90 if shot=='P5' else 420,(.46,.62,1),2.2,(1.4,.4,.9)); light((4.3,2.5,2.25),230 if shot=='P5' else 46,(1,.66,.34),.35,(1,0,1.5)); light((-2.6,-4.4,5.2),240,(1,.80,.60),2.6,(.8,.6,1.6)); light((3.8,-3.5,3.0),60,(1,.72,.50),2.5,(.8,.6,1.8)); light((-10,18,18),1800 if shot=='P5' else 14000,(.55,.68,1),6,(2,14,0))
setup(W,W*16//9,Q_); S.world.node_tree.nodes['Background'].inputs[1].default_value=.16
S.cycles.sample_clamp_indirect=2; S.cycles.blur_glossy=1; S.cycles.use_adaptive_sampling=False; S.cycles.use_animated_seed=True
S.render.use_motion_blur=True; S.render.motion_blur_shutter=.35
if shot=='P4': light((3.2,-2.6,3.4),75,(1,.84,.68),1.6,(1.3,1.7,2.7))
# ---- jeu
def serre(f,k):   # bras autour du doudou, dans le repère du buste
    for sd,sg in(('Left',1),('Right',-1)):
        CH=f['CH']; sh=f['arm'][sd][0]; e=CH@np.array([sg*.64,-.27,.47]); w=CH@np.array([sg*.285,-.665,.40 if sg>0 else .30]); a=f['arm'][sd]; f['arm'][sd]=(sh,a[1]*(1-k)+e*k,a[2]*(1-k)+w*k)
def main_(nom,t0,t1,angle,arr): g=Vivante(); g.mocap(nom,t0,t1,angle,arr); return g
