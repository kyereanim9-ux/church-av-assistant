exec(open('perso.py').read())
import wave
FPS=24; fr=[int(x) for x in sys.argv[1].split(',')]; W=int(os.environ.get('W','1080')); Q=int(os.environ.get('Q','4')); out=sys.argv[2]; fr=range(*fr) if len(fr)==2 and '--r' in sys.argv else fr
g=Fille(); T1,T2=.9,6.0
# ---- voix -> bouche
def env(f):
    w=wave.open(f); sr=w.getframerate(); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(float).reshape(-1,w.getnchannels())[:,0]/32768; n=int(sr/100); a=a[:len(a)//n*n].reshape(-1,n); e=np.sqrt((a**2).mean(1)); e/=np.percentile(e,95)+1e-9; z=np.abs(np.diff(np.sign(a),axis=1)).mean(1); k=np.hanning(9); k/=k.sum(); return np.convolve(np.clip(e,0,1),k,'same'),np.convolve(z,k,'same')
VX=[(T1,*env('../v2/vx/f_E1.wav')),(T2,*env('../v2/vx/f_E2.wav'))]
def voix(t):
    for a,e,z in VX:
        i=int((t-a+.03)*100)
        if 0<=i<len(e): return e[i],z[i]
    return 0,0
FIN2=T2+len(VX[1][1])/100; TP=FIN2+.55   # la porte s'ouvre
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
clef=light((-3.2,-4.6,5.2),330,(1,.84,.68),2.2,(0,0,2.8)); lune=light((-3.4,2.6,4.6),260,(.42,.60,1),1.6,(0,0,2.7)); contre=light((3.0,2.2,4.8),170,(1,.60,.30),1.2,(0,0,2.9)); face=light((.5,-7,2.6),42,(.80,.86,1),3,(0,0,2.9)); mur=light((1.5,1.0,5.5),90,(1,.62,.32),1.5,(1.2,Y,3)); porte=light((5.2,-2.6,3.2),0,(1,.72,.42),1.6,(0,0,2.6))
setup(W,W*16//9,Q); S.world.node_tree.nodes['Background'].inputs[1].default_value=.18
BL=[.55,2.9,4.55,6.9,9.1]; CL=[(b,.20) for b in BL]
# petits mouvements mesurés sur une vraie personne qui attend debout (ACCAD) : tête, balancement, respiration
from mocap import lire,lisse
_P,_Q=lire('Female1_D2_Wait'); _a=int(6*24); _n=int(18*24); _h=_Q['Head'][_a:_a+_n]; _r=np.degrees(np.array([Matrix(m@_h[0].T).to_euler('XYZ')[:] for m in _h])); _r=3.5*np.tanh((lisse(_r,1.2)-lisse(_r,60))*.4/3.5); _b=_P['Hips'][_a:_a+_n]; _b=lisse(_b,1.5)-lisse(_b,90); _c=_P['Spine1'][_a:_a+_n]; _c=lisse(_c,1.5)-lisse(_c,90); print('VIE',_r.std(0).round(2),_b.std(0).round(4),_c.std(0).round(4))
def vie(x,t): u=max(0,min(_n-2,t*24)); i=int(u); return x[i]*(1-u+i)+x[i+1]*(u-i)
def tete(t):
    e,_=voix(t); k=smooth(TP,TP+.55,t); k2=smooth(TP+.9,TP+1.6,t)
    p=key([(0,10),(.9,-5),(3.2,-7),(5.2,8),(5.9,10),(6.5,-4),(9.2,2),(FIN2,13),(TP,13),(TP+.5,-5),(TP+1.5,0)],t); y=key([(0,0),(1,5),(3.4,-7),(5.5,4),(7.5,-6),(9.5,3),(TP,2),(TP+.15,-3),(TP+.6,24),(TP+1.7,14)],t); r=key([(0,3),(1.4,-5),(4,5),(6,-3),(8.5,6),(TP,0),(TP+.6,4),(TP+1.6,-9)],t)
    v=vie(_r,t); return V((p+v[0]-3*e*(1-k),y+v[2],r+v[1]))
# regard naturel : petits sauts rapides puis pauses (jamais un glissement lent), les yeux partent avant la tête
SC=[(0,0,-9),(.72,3,12),(1.9,-2,14),(2.55,1,11),(3.6,-4,13),(4.4,2,9),(5.95,1,12),(6.9,4,8),(7.7,3,-5),(8.8,-2,6),(9.7,2,10),(10.4,0,-4),(TP+.02,20,2),(TP+.75,16,5),(TP+1.45,9,0),(TP+2.2,12,2)]
def saut_(t,i):
    v=SC[0][1+i]
    for a,*q in SC: v=lerp(v,q[i],ease((t-a)/.075))
    return v+.5*sin(t*(5.1+i))*sin(t*1.7)
def upd(t):
    e,z=voix(t); e0=voix(t)[0]; k=smooth(TP+.05,TP+.45,t); j=smooth(TP+.55,TP+1.25,t); h=tete(t); v=(tete(t)-tete(t-.10)); v2=(tete(t-.10)-tete(t-.24)); lag=(-v.x*.9-v2.x*.6,-v.z*.8-v2.z*.5,-v.y*.5-v2.y*.4)
    ant=sin(pi*min(1,max(0,(t-TP)/.28)))*(t<TP+.28); saut=exp(-max(0,t-TP-.35)*4)*sin(max(0,t-TP-.35)*13)*(t>TP+.35)
    vb=vie(_b,t)*.5; vc=vie(_c,t)*.5; bob=.010*sin(t*2.0)+vb[2]-.05*ant+.07*saut; g_=mele(PRIE,COUCOU,0)
    wv=smooth(TP+1.0,TP+1.5,t); dr=COUCOU; o=sin((t-TP-1.2)*13)*wv; cou=((.78+.02*o,-.16,.42),(.98+.07*o,-.34,.98),(.10+.38*o,-.05,1),(0,1,0))
    aR=mele(PRIE,cou,wv) ; aL=mele(PRIE,((.60,-.05,.33),(.34,-.52,.62),(-.75,.10,.55),(.15,1,.1)),wv); aR=tuple(V(x)+V((0,0,.012*sin(t*2.0))) for x in aR); aL=tuple(V(x)+V((0,0,.012*sin(t*2.0))) for x in aL)
    g.pose(bob=bob,sway=vb[0]+.04*k,lean=2+3*(1-k)-60*(vc[1]-vb[1]),head=(h.x,h.y*1.0,h.z),armL=aL,armR=aR,lag=lag)
    bl=max([0]+[1-abs((t-b)/.095) if abs(t-b)<.095 else 0 for b in BL+[TP+.06,TP+2.3]]); bl=ease(bl*1.35)
    ferme=max(smooth(4.95,5.25,t)*(1-smooth(5.85,6.15,t)),smooth(FIN2-.15,FIN2+.2,t)*(1-smooth(TP+.02,TP+.18,t))); bl=max(bl,ferme)
    sad=1-k; surp=smooth(TP+.05,TP+.25,t)*(1-smooth(TP+.45,TP+.8,t)); joy=smooth(TP+.5,TP+1.0,t); trm=.05*sin(t*31)*sad*(e<.15)*(t>3.0)
    op=min(1,e*1.05)*(.62+.25*sin(t*17)) if e>.05 else 0
    g.face(t,gx=saut_(t,0),gz=saut_(t,1),blink=bl,wide=.3*sad+1.2*surp,cheek=.45*joy,bin=.95*sad+.9*surp+.35*joy+.08*e,bout=-.50*sad+.8*surp+.35*joy,smile=-.55*sad*(1-.6*min(1,op*2))+trm+.95*joy,open_=max(op,.55*surp,.72*joy+.08*sin(t*5)*joy),wid=lerp(.23,.31,joy)-(.05 if z>.35 and e>.1 else 0)*sad-.10*surp,tear=3.1 if t<TP+1.4 else None,lidu=6*sad)
    porte.data.energy=1050*smooth(TP,TP+.5,t); c=ease(t/TP); q=smooth(TP+.1,TP+1.3,t)
    L=V((.25,-8.4,2.75)).lerp(V((.05,-6.6,2.85)),c).lerp(V((.22,-8.4,2.7)),q); A=V((0,0,2.72)).lerp(V((0,0,2.83)),c).lerp(V((.20,0,2.62)),q); cam(L,A,54,2.2,V((0,-.9,2.9)))
DUR=TP+3.0
if __name__=='__main__':
    print('DUR',round(DUR,2),'TP',round(TP,2),'FIN2',round(FIN2,2),flush=True)
    for f in fr:
        p=f'{out}{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p)>1000: continue
        t0=time.time(); upd(f/FPS); C.view_layer.update(); upd(f/FPS); S.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); print('T',f,round(time.time()-t0,1),flush=True)
