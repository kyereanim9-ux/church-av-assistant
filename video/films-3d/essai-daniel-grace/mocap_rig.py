# Pose un vrai mouvement humain sur un personnage réaliste (squelette MPFB)
from mocap import *
def entre(a,b): return V(a).rotation_difference(V(b)).to_matrix()
class Corps:
    def __init__(s,a,nom,t0,t1,angle=0,arrivee=(0,0)):
        s.a=a; P,Q=lire(nom); i0,i1=int(t0*24),int(t1*24); P={k:v[i0:i1] for k,v in P.items()}; Q={k:v[i0:i1] for k,v in Q.items()}; N=len(P['Hips']); s.N=N
        fw=np.cross(P['LeftUpLeg']-P['RightUpLeg'],[0,0,1.]); dep=P['Hips'][-1]-P['Hips'][0]; dep[2]=0; d=dep if np.linalg.norm(dep)>.5 else fw.mean(0); r=math.atan2(-1,0)-math.atan2(d[1],d[0])+R(angle); Z=np.array([[cos(r),-sin(r),0],[sin(r),cos(r),0],[0,0,1]]); P={k:v@Z.T for k,v in P.items()}; Q={k:Z@v@Z.T for k,v in Q.items()}
        b=a.rig.data.bones; h=lambda n:np.array(b[n].head_local); k=(np.linalg.norm(h('upperleg01.L')-h('lowerleg01.L'))+np.linalg.norm(h('lowerleg01.L')-h('foot.L')))/np.median(np.linalg.norm(P['LeftUpLeg']-P['LeftLeg'],axis=1)+np.linalg.norm(P['LeftLeg']-P['LeftFoot'],axis=1))
        mid=(P['LeftUpLeg']+P['RightUpLeg'])/2; cou=P['Neck']; m0=(h('upperleg01.L')+h('upperleg01.R'))/2
        sec=P['LeftUpLeg']-P['RightUpLeg']; HP=repere(.5*nrm(P['Spine']-P['Hips'])+.5*nrm(cou-mid),sec); CH=repere(cou-P['Spine1']+.5*(P['Spine1']-mid),P['LeftArm']-P['RightArm'])
        j=int(np.argmax(mid[:,2]>np.percentile(mid[:,2],80))); 
        # posture debout de référence : buste droit = repos du personnage
        H0=Q['Head'][j]; C0=CH[j]; y=math.atan2(C0[1,0],C0[0,0]); Y=np.array([[cos(y),-sin(y),0],[sin(y),cos(y),0],[0,0,1]]); HD=Q['Head']@H0.T@Y
        of=mid[-1].copy(); of[2]=0; zs=min(np.percentile(P['LeftFoot'][:,2],20),np.percentile(P['RightFoot'][:,2],20)); pos=(mid-of)*k+np.array([*arrivee,0]); pos[:,2]=(mid[:,2]-zs)*k+h('foot.L')[2]; s.pos=pos; s.m0=m0; s.P=P; s.HP,s.CH,s.HD=HP,CH,HD; s.ordre=[x for x in b]; s.hanche=pos
        s.toe0={}
    def bouger(s,i,tete=1,bras=True):
        i=min(i,s.N-1); a=s.a; B=a.rig.data.bones; P=s.P; HP,CH,HD=[Matrix(x[i]) for x in(s.HP,s.CH,s.HD)]; q0,q1,q2=HP.to_quaternion(),CH.to_quaternion(),HD.to_quaternion(); D={'root':HP}
        for n,w in(('spine05',.0),('spine04',.25),('spine03',.5),('spine02',.75),('spine01',1)): D[n]=q0.slerp(q1,w).to_matrix()
        for n,w in(('neck01',.25),('neck02',.45),('neck03',.65),('head',1)): D[n]=q1.slerp(q2,w*tete).to_matrix()
        hl=lambda n:V(B[n].head_local)
        for sd,S_ in(('L','Left'),('R','Right')):
            f=lambda x,y:V(P[S_+y][i]-P[S_+x][i])
            for n,m,p,par_ in(('upperleg01.','lowerleg01.',('UpLeg','Leg'),HP),('lowerleg01.','foot.',('Leg','Foot'),None),('upperarm01.','lowerarm01.',('Arm','ForeArm'),CH),('lowerarm01.','wrist.',('ForeArm','Hand'),None)):
                if 'arm' in n and not bras: continue
                pr=par_ if par_ is not None else D[{'lowerleg01.':'upperleg01.','lowerarm01.':'upperarm01.'}[n]+sd]; d=pr@(hl(m+sd)-hl(n+sd)); D[n+sd]=entre(d,f(*p))@pr; D[n.replace('01','02')+sd]=D[n+sd]
            t=f('Foot','ToeBase'); yaw=math.atan2(t.y,t.x)+pi/2; t0=V(P[S_+'ToeBase'][0]-P[S_+'Foot'][0]); pit=-math.asin(max(-1,min(1,t.normalized().z)))-R(25); D['foot.'+sd]=Euler((pit if abs(pit)>R(4) else 0,0,yaw)).to_matrix()
        M={}
        for b in B:   # parents avant enfants
            p=b.parent; rest=b.matrix_local; base=(M[p.name]@p.matrix_local.inverted()@rest) if p else rest.copy()
            if b.name in D:
                m=(D[b.name]@rest.to_3x3()).to_4x4(); m.translation=base.translation if p else V(s.pos[i])+HP@(V(rest.translation)-V(s.m0)); M[b.name]=m; pb=a.pb[b.name]; pb.matrix_basis=base.inverted()@m
            else: M[b.name]=base
