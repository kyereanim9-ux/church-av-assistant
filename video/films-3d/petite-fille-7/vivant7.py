# Petite fille de dessin animé portée par un vrai mouvement humain
exec(open('perso7.py').read()); HX,SHX,SHZ,LB=.150,.235,.630,.345
from mocap import *
class Vivante(Fille):
    def mocap(s,nom,t0,t1,angle=0,arrivee=(0,-1.2),tete=.8):
        P,Q=lire(nom); P={k_:lisse(v_,1.3) for k_,v_ in P.items()}; i0,i1=int(t0*24),int(t1*24); P={k:v[i0:i1] for k,v in P.items()}; Q={k:v[i0:i1] for k,v in Q.items()}; N=len(P['Hips']); s.N=N
        lat=lisse(P['LeftUpLeg']-P['RightUpLeg'],12); lat[:,2]=0; lat=nrm(lat); fw=np.cross(lat,[0,0,1.]); dep=P['Hips'][-1]-P['Hips'][0]; dep[2]=0; d=dep if np.linalg.norm(dep)>.5 else fw.mean(0); d=d if d@fw.mean(0)>0 else fw.mean(0)
        a=math.atan2(-1,0)-math.atan2(d[1],d[0])+R(angle); Z=np.array([[cos(a),-sin(a),0],[sin(a),cos(a),0],[0,0,1]]); P={k:v@Z.T for k,v in P.items()}; lat=lat@Z.T; Q={k:Z@v@Z.T for k,v in Q.items()}
        sol=min(P['LeftToeBase'][:,2].min(),P['RightToeBase'][:,2].min()); jl=np.median(np.linalg.norm(P['LeftUpLeg']-P['LeftLeg'],axis=1)+np.linalg.norm(P['LeftLeg']-P['LeftFoot'],axis=1)); k=.80/jl
        of=P['Hips'][-1].copy(); of[2]=0; W=lambda n:(P[n]-of)*k+np.array([*arrivee,0])
        mid=(P['LeftUpLeg']+P['RightUpLeg'])/2; cou=P['Neck']; bas=P['Spine']
        HP=repere(.5*nrm(bas-P['Hips'])+.5*nrm(cou-mid),P['LeftUpLeg']-P['RightUpLeg']); CH=repere(cou-P['Spine1']+.5*(P['Spine1']-mid),P['LeftArm']-P['RightArm'])
        hq=Q['Head']; ref=hq[np.argmin(np.abs(P['Hips'][:,2]-np.percentile(P['Hips'][:,2],90)))]; T0=CH[np.argmin(np.abs(P['Hips'][:,2]-np.percentile(P['Hips'][:,2],90)))]; yaw=math.atan2(T0[1,0],T0[0,0]); Y0=np.array([[cos(yaw),-sin(yaw),0],[sin(yaw),cos(yaw),0],[0,0,1]]); HD=hq@ref.T@Y0
        s.F=[]; ch={}
        for side,sg in(('Left',1),('Right',-1)):
            an=W(side+'Foot')+lat*sg*.115; zz=P[side+'Foot'][:,2]; an[:,2]=np.maximum(0,zz-np.percentile(zz,45))*k+.160; ch[side]=an
        hz=(P['LeftUpLeg']+P['RightUpLeg'])/2; hip=(hz-of)*k+np.array([*arrivee,0]); hip[:,2]=(hz[:,2]-min(P['LeftFoot'][:,2].min(),P['RightFoot'][:,2].min()))*k+.175
        for i in range(N):
            f=dict(hip=hip[i],HP=HP[i],CH=CH[i],HD=HD[i],leg={},arm={})
            for side,sg in(('Left',1),('Right',-1)):
                A=hip[i]+HP[i]@np.array([sg*HX,0,0]); an=ch[side][i]; kn=P[side+'Leg'][i]; pol=nrm(kn-(P[side+'UpLeg'][i]+P[side+'Foot'][i])/2+.02*np.cross(lat[i],[0,0,1.])); L=an-A; l=np.linalg.norm(L); m=min(l,.858); h=math.sqrt(max(0,.43**2-(m/2)**2)); ax=L/l; pol=nrm(pol-ax*(pol@ax)+ax*1e-6); K_=A+L/2+pol*h
                toe=P[side+'ToeBase'][i]-P[side+'Foot'][i]; f['leg'][side]=(A,K_,an,toe)
                sh=CH[i]@np.array([sg*SHX,0,SHZ]); u=nrm(P[side+'ForeArm'][i]-P[side+'Arm'][i]); v=nrm(P[side+'Hand'][i]-P[side+'ForeArm'][i])
                def sort(p):   # le corps rond pousse le bras dehors
                    q=CH[i].T@p; r=math.hypot(q[0]/.43,q[1]/.37) if q[2]<1.0 else 9
                    if r<1: q[0]/=max(r,.35) ; q[1]/=max(r,.35)
                    q=CH[i]@q; h_=hip[i]+CH[i]@np.zeros(3); zm=.46-h_[2]; q[2]=zm+.12*math.log1p(math.exp(min(50,(q[2]-zm)/.12))); return q
                e=sort(sh+u*LB); w=sort(e+v*LB); f['arm'][side]=(sh,e,w)
            s.F.append(f)
        pied=min(min(f['leg'][x][2][2] for x in f['leg']) for f in s.F)
        # cheveux et tête : ressorts, calculés image par image
        s.puffs=[]; x=np.zeros(3); v=np.zeros(3); R0=[Matrix(f['HD']).to_euler('XYZ') for f in s.F]; hp=lisse(np.array([f['hip'] for f in s.F]),.8); ac=np.gradient(np.gradient(hp,axis=0),axis=0)*576; w_=lisse(np.array([[r.x,r.y,r.z] for r in R0]),.8); aw=np.gradient(np.gradient(w_,axis=0),axis=0)*576
        for i in range(N):
            a_=Matrix(s.F[i]['HD']).transposed()@V(ac[i]); force=np.array([a_.y*.9+aw[i][0]*-.8,a_.x*-.9+aw[i][1]*-.8,-aw[i][2]*.8])*.55
            for _ in range(4): v+=(force-210*x-9*v)/96; x=x+v/96
            s.puffs.append(np.clip(x,-.38,.38).copy())
        # le corps reprend la place des anciens parents
        for o in list(C.scene.collection.objects if False else bpy.data.objects):
            if o.parent==s.hips and o not in(s.chest,): o.parent=s.chest
        s.pieds=[]
        for sg in(1,-1):
            e=empty((0,0,0),s.root); q=[o for o in bpy.data.objects if o.parent==s.root and o not in(s.hips,e) and o.type=='MESH' and (V(o.location).x*sg>.05 or (o.location.length<1e-4 and np.mean([v.co.x for v in o.data.vertices])*sg>.05))]
            for o in q: o.parent=e; o.matrix_parent_inverse=Matrix.Translation(V((-sg*.25,0,-.22)))
            e.scale=(.74,)*3; s.pieds.append(e)
        s.co=np.array([v.co for v in s.torse.data.vertices]); s.bt=[(o,V(o.location)) for o in s.chest.children if o.type=='MESH' and o.data.materials[0]==BTN]; s.ou=[o for o in s.chest.children if o.type=='CURVE' and len(o.data.splines[0].points)==17][0]; s.ou.parent=s.hips
    def jouer(s,i,sq=0):
        f=s.F[i]; HP,CH=Matrix(f['HP']),Matrix(f['CH']); b=V(f['hip'])
        # bassin : un point de la taille ; le torse plie entre bassin et poitrine
        s.hips.rotation_mode=s.chest.rotation_mode=s.hd.rotation_mode='QUATERNION'; s.hips.location=b+HP@V((0,0,.05)); s.hips.rotation_quaternion=HP.to_quaternion(); rel=HP.transposed()@CH; s.chest.rotation_quaternion=rel.to_quaternion(); s.chest.location=(0,0,0)
        inv=np.array(rel.transposed()); z=np.clip((s.co[:,2]+.06)/.46,0,1); z=(z*z*(3-2*z))[:,None]; s.torse.data.vertices.foreach_set('co',(s.co*z+(s.co@inv.T)*(1-z)).ravel()); s.torse.data.update()
        for o,l in s.bt: zz=ease((l.z+.06)/.46); o.location=l.lerp(Matrix(inv)@l,1-zz)
        s.hd.rotation_quaternion=(CH.transposed()@Matrix(f['HD'])).to_quaternion().slerp(CH.transposed().to_quaternion()@Matrix(f['HD']).to_quaternion(),0)
        for (a,h,sg) in s.arm:
            sh,e,w=[CH.transposed()@V(x) for x in f['arm']['Left' if sg>0 else 'Right']]; setp(a,[sh,sh.lerp(e,.55)+V((sg*.012,0,.01)),e,e.lerp(w,.6),w],[.122,.116,.105,.098,.106]); h.location=w; zd=(w-e).normalized(); n=V((-sg*1.,-.25,0)); y=(n-zd*n.dot(zd)).normalized(); x=y.cross(zd); h.rotation_mode='QUATERNION'; h.rotation_quaternion=Matrix((x,y,zd)).transposed().to_quaternion()
        for (l,sg),p in zip(s.leg,(s.pieds[1],s.pieds[0])):
            A,kn,an,toe=[V(x) for x in f['leg']['Left' if sg>0 else 'Right']]; setp(l,[A+V((0,0,.01)),A.lerp(kn,.75),kn.lerp(an,.25),an],[.162,.150,.135,.138]); p.location=an; t=toe; yaw=math.atan2(t.y,t.x)+pi/2; pit=math.asin(max(-1,min(1,t.normalized().z)))+R(25); p.rotation_euler=Euler((-pit if abs(pit)>.05 else 0,0,yaw)); 
        for pe in s.puf: pe.rotation_euler=s.puffs[i]
