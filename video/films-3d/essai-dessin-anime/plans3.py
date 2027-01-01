exec(open('scene3.py').read())
DUR=dict(P1=2.3,P2=1.9,P3=3.1,P4=4.2,P5=3.2)
if shot in('P1','P2','P3'):
    g=main_('Male1_B19_WalkToPickUpBox_Working',0.4,8.2,88,(2.0,.15)); N=g.N
    hz=np.array([(f['arm']['Left'][2]+f['arm']['Right'][2])/2+f['hip'] for f in g.F]); ip=int(np.argmin(hz[:,2])); T0=dict(P1=0,P2=(ip/24-3.3),P3=ip/24-1.0)[shot]
    d=g.F[ip]; fw=-d['CH'][:,1]; fw[2]=0; fw=nrm(fw); S0=V((hz[ip][0]+fw[0]*.10,hz[ip][1]+fw[1]*.10,.29)); cap_=Euler((0,0,math.atan2(d['HP'][1,0],d['HP'][0,0])+pi)).to_quaternion()
    hp=lisse(np.array([f['hip'] for f in g.F]),10); print('prise',ip/24,'doudou',[round(x,2) for x in S0],'fin',np.round(hp[-1],2),flush=True)
    import copy
    FF=[]
    for i,f in enumerate(g.F): f=copy.deepcopy(f); serre(f,ease((i-ip-9)/17)); FF.append(f)
    g.F=FF
    def doudou(i):
        f=g.F[i]; k=ease((i-ip)/5); k2=ease((i-ip-9)/17); m=(f['arm']['Left'][2]+f['arm']['Right'][2])/2+f['hip']+np.array([0,0,.05]); CH=Matrix(f['CH']); l=V(m)+V((fw[0]*.08,fw[1]*.08,-.14)); c=V(f['hip'])+V((0,0,.05))+CH@V((0,-.60,.30)); p=S0.lerp(l,k).lerp(c,k2); OUR.location=p; q0=cap_; q1=CH.to_quaternion()@Euler((0,0,pi)).to_quaternion(); OUR.rotation_quaternion=q0.slerp(q1,k2)
else:
    g=main_('Female1_D2_Wait',8,8+DUR[shot]+.3,{'P4':30,'P5':181}[shot],(1.35,1.7) if shot=='P4' else (1.6,2.5)); N=g.N
    for f in g.F: serre(f,1)
    def doudou(i): f=g.F[i]; CH=Matrix(f['CH']); OUR.location=V(f['hip'])+V((0,0,.05))+CH@V((0,-.60,.30)); OUR.rotation_quaternion=CH.to_quaternion()@Euler((0,0,pi)).to_quaternion()
PIV=V((S0.x,S0.y,0)) if shot in('P1','P2','P3') else V((1.5,2.6,0)) if shot=='P4' else V((.22,3.0,0))
BAS=.85 if shot=='P5' else 0
GR=empty(PIV*(1-ECH)+V((0,0,BAS)),None,(0,0,0),(ECH,)*3); g.root.parent=GR; OUR.parent=GR
cam0=cam; ga=lambda p:PIV*(1-ECH)+V((0,0,BAS))+V(p)*ECH
def cam(l,t,lens=60,f=2.8,foc=None):
    if shot=='P5': cam0(l,t,lens,f,ga(foc))
    else: cam0(ga(l),ga(t),lens,f/ECH,ga(foc or t))
# lumière de contour : elle détache les cheveux et les épaules du fond
if shot!='P5':
    c_=ga(V((hp[len(hp)//2][0],hp[len(hp)//2][1],2.2))) if shot in('P1','P2','P3') else ga(V((1.35,1.7,2.4)))
    light(c_+V((-1.9,1.3,1.7)),70,(1,.78,.50),.7,c_); light(c_+V((1.7,1.0,1.5)),55,(.55,.72,1),.7,c_)
def cl(t,*b): return max([0]+[ease((1-abs(t-x)/.11)*1.4) for x in b if abs(t-x)<.11])
def upd(fr):
    t=fr/24; 
    if shot in('P1','P2','P3'):
        i=min(N-1,int(round((T0+t)*24))); g.jouer(i); doudou(i); h=hp[i]; neige(T0+t); u=ease(t/DUR[shot])
        if shot=='P1': g.face(t,gx=0,gz=-3,blink=cl(t,1.3),bin=.35,bout=.1,smile=.30,open_=0,wid=.20,cheek=.15); cam0(V((.9,-8.4,3.5)).lerp(V((.5,-7.2,3.0)),u),V((-.25,1.5,2.35)).lerp(V((.05,1.0,1.75)),u),37,7,ga(V((h[0],h[1],2))))
        if shot=='P2': k=smooth(.3,1.0,t); g.face(t,gx=-4,gz=-12,blink=cl(t,.25),wide=.5*k,bin=.5*k+.2,bout=.35*k,smile=.3+.55*k,open_=.18*k,wid=.215,cheek=.15+.35*k); cam(S0+V((3.7,-1.9,1.55))+V((-.35*u,.18*u,.10*u)),V((h[0]*.75+S0.x*.25,h[1],lerp(1.35,1.60,u))),28,2.4,S0.lerp(V((h[0],h[1],2.2)),smooth(.35,.95,t)))
        if shot=='P3': k=smooth(1.2,2.0,t); g.face(t,gx=0,gz=lerp(-14,-6,k),blink=max(cl(t,.5),smooth(1.75,2.1,t)),bin=.4,bout=.2,smile=.55+.3*k,open_=0,wid=.215,cheek=.35+.35*k); hh=h[2]; cam(V((4.1,-7.6,2.7)).lerp(V((4.0,-6.0,3.1)),u),V((h[0]+lerp(1.30,.12,k),h[1],lerp(1.30,1.80,k))),35,2.6,V((h[0],h[1]-.6,1.7)))
    else:
        i=min(N-1,fr); g.jouer(i); doudou(i); neige(8+t); u=ease(t/DUR[shot]); h=g.F[0]['hip']; H_=0
        if shot=='P4':
            k=smooth(1.5,2.2,t); g.hd.rotation_quaternion=g.hd.rotation_quaternion.slerp(Euler((R(3),0,R(-4))).to_quaternion(),.62)@Euler((R(lerp(5,-3,k)),R(lerp(9,3,k)),R(lerp(0,10,k)))).to_quaternion(); g.face(t,gx=lerp(0,12,k),gz=lerp(-6,6,k),blink=max(1-smooth(1.25,1.7,t),cl(t,2.9)),bin=.95,bout=.05,smile=.55+.15*k,open_=0,wid=.20,cheek=.30)
            a=lerp(R(48),R(30),u); D_=lerp(5.9,5.4,u); cam(V((h[0]+D_*sin(a),h[1]-D_*cos(a),lerp(3.3,3.6,u))),V((h[0]+lerp(.34,.05,u),h[1]-lerp(.25,0,u),2.30)),44,2.4,V((h[0]-.2,h[1]-.8,2.9)))
        else: g.hd.rotation_quaternion=g.hd.rotation_quaternion.slerp(Euler((R(-3),0,R(-6))).to_quaternion(),.78); g.face(t,gx=3*sin(t*.8),gz=4,blink=cl(t,1.1),bin=.5,bout=.05,smile=.6,open_=0,wid=.20,cheek=.3); cam(V((.95,Y+3.6,2.5)).lerp(V((1.2,Y+6.9,3.2)),u),V((1.05,Y,2.45)).lerp(V((1.25,Y,2.5)),u),46,5,V((h[0],h[1]+.5,2.8)))
NF=int(DUR[shot]*24); fr=[int(x) for x in A[2].split(',')]
if '--r' in A: fr=range(fr[0],NF,fr[1])
for f in fr:
    p=f'{out}{shot}_{f:04d}.jpg'
    if '--r' in A and os.path.exists(p) and os.path.getsize(p)>1000: continue
    t0=time.time(); S.frame_set(f); upd(f); C.view_layer.update(); upd(f); S.render.use_motion_blur=False; S.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); print('T',shot,f,round(time.time()-t0,1),flush=True)
