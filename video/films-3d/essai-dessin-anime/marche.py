import sys; A=sys.argv[:]; exec(open('vivant.py').read()); voix=None
scene=A[1]; fr=[int(x) for x in A[2].split(',')]; out=A[3]; W=int(os.environ.get('W','1080')); Q_=int(os.environ.get('Q','3'))
g=Vivante(); SCN=dict(joie=('Female1_A15_SkipToStand',0,4.25,-14,(.1,-1.5)),triste=('Female1_B24_WalkToCrouch',1.1,6.3,12,(0,-1.0)))[scene]; g.mocap(*SCN)
TP=99; exec(open('chambre.py').read().replace('boite((2.0,2.7,.75)','boite((2.75,2.7,.75)').replace('(1.75','(2.45').replace('1.75+e','2.45+e'))
clef=light((-3.2,-4.6,5.2),330,(1,.84,.68),2.2,(0,0,2.0)); light((-3.4,2.6,4.6),260,(.42,.60,1),1.6,(0,0,2)); light((3.0,2.2,4.8),170,(1,.60,.30),1.2,(0,0,2)); light((.5,-7,2.6),42,(.80,.86,1),3,(0,0,2)); light((1.5,1.0,5.5),90,(1,.62,.32),1.5,(1.2,Y,3))
setup(W,W*16//9,Q_); S.world.node_tree.nodes['Background'].inputs[1].default_value=.18
hp=lisse(np.array([f['hip'] for f in g.F]),14)
def upd(i):
    i=min(i,g.N-1); t=i/24; g.jouer(i); bl=max([0]+[1-abs(t-b)/.1 for b in(.7,2.3,3.1,4.9) if abs(t-b)<.1]); bl=ease(bl*1.35)
    if scene=='joie': g.face(t,gx=0,gz=2,blink=bl,cheek=.45,bin=.35,bout=.35,smile=.95,open_=.6+.2*sin(t*6),wid=.30); c=V(hp[i]); cam(V((.3,-9.4,2.1)),V((c.x*.55,c.y*.6,1.80)),47,2.8,V((c.x,c.y-.8,2.6)))
    else:
        k=smooth(2.6,3.6,t); g.face(t,gx=0,gz=lerp(-8,-2,k),blink=bl,wide=.2,bin=.95,bout=-.5,smile=-.7,wid=.22,lidu=7,tear=2.9); c=V(hp[i]); cam(V((.2,-9.0,lerp(2.1,1.7,k))),V((c.x*.6,c.y*.6,lerp(1.80,1.50,k))),lerp(47,54,k),2.8,V((c.x,c.y-.9,2.2)))
print('N',g.N,flush=True)
if '--r' in A: fr=range(fr[0],min(fr[1],g.N),fr[2])
for f in fr:
    p=f'{out}{scene}_{f:04d}.jpg'
    if '--r' in A and os.path.exists(p) and os.path.getsize(p)>1000: continue
    t0=time.time(); upd(f); C.view_layer.update(); upd(f); S.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); print('T',f,round(time.time()-t0,1),flush=True)
