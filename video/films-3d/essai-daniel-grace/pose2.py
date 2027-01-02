# pose d'un personnage réaliste par points de contact : bassin, buste, tête, pieds, mains
def rx(d): return Matrix.Rotation(R(d),3,'X')
def rz(d): return Matrix.Rotation(R(d),3,'Z')
def ry(d): return Matrix.Rotation(R(d),3,'Y')
def coude(a,b,l1,l2,pole):
    d=b-a; L=min(d.length,(l1+l2)*.998); d.normalize(); x=(l1*l1-l2*l2+L*L)/(2*L); h=math.sqrt(max(0,l1*l1-x*x)); p=pole-d*pole.dot(d); p.normalize(); return a+d*x+p*h, a+d*L
class Pose:
    def __init__(s,a):
        s.a=a; B=a.rig.data.bones; s.B=B; h=lambda n:V(B[n].head_local); s.h=h; s.m0=(h('upperleg01.L')+h('upperleg01.R'))/2
        s.l1=(h('upperleg01.L')-h('lowerleg01.L')).length; s.l2=(h('lowerleg01.L')-h('foot.L')).length; s.a1=(h('upperarm01.L')-h('lowerarm01.L')).length; s.a2=(h('lowerarm01.L')-h('wrist.L')).length; s.zp=h('foot.L').z; s.debout=s.m0.z
    def bases(s,D,pos,HP,extra=None):
        M={}; out={}
        for b in s.B:
            p=b.parent; rest=b.matrix_local; base=(M[p.name]@p.matrix_local.inverted()@rest) if p else rest.copy()
            if b.name in D:
                m=(D[b.name]@rest.to_3x3()).to_4x4(); m.translation=base.translation if p else V(pos)+HP@(V(rest.translation)-s.m0); M[b.name]=m; out[b.name]=base.inverted()@m
            else: M[b.name]=base
        return out,M
    def calc(s,hip,HP,CH,HD,pieds,mains,tete=1,gen=(V((.12,-1,.1)),V((-.12,-1,.1)))):
        """pieds={'L':(cheville,lacet,tangage)} ; mains={'L':(poignet,dir doigts,normale paume,pole)} en repère du personnage"""
        q0,q1,q2=HP.to_quaternion(),CH.to_quaternion(),HD.to_quaternion(); D={'root':HP}; h=s.h; e=lambda a,b:V(a).rotation_difference(V(b)).to_matrix()
        for n,w in(('spine05',0),('spine04',.25),('spine03',.5),('spine02',.75),('spine01',1)): D[n]=q0.slerp(q1,w).to_matrix()
        for n,w in(('neck01',.25),('neck02',.45),('neck03',.65),('head',1)): D[n]=q1.slerp(q2,w*tete).to_matrix()
        _,M=s.bases(D,hip,HP)
        for sd,g in zip('LR',gen):
            an,yaw,pit=pieds[sd]; a=V(M['upperleg01.'+sd].translation); k,an=coude(a,V(an),s.l1,s.l2,V(g)); 
            for n,m,d,pr in(('upperleg01.','lowerleg01.',k-a,HP),('lowerleg01.','foot.',an-k,None)):
                pr=pr if pr is not None else D['upperleg01.'+sd]; D[n+sd]=e(pr@(h(m+sd)-h(n+sd)),d)@pr; D[n.replace('01','02')+sd]=D[n+sd]
            D['foot.'+sd]=rz(yaw)@rx(pit)
            w,fd,pn,pole=mains[sd][:4]
            if len(mains[sd])>4:   # main posée sur la cuisse : elle suit la jambe ; poids 1 posée -> 0 libre
                (lp,lf,ln,lpo),k_=mains[sd][4:]; T_=D['upperleg01.'+sd]; o_=V(M['upperleg01.'+sd].translation); w=V(w).lerp(o_+T_@V(lp),k_); fd=V(fd).lerp(T_@V(lf),k_); pn=V(pn).lerp(T_@V(ln),k_); pole=V(pole).lerp(V(lpo),k_)
            a=V(M['upperarm01.'+sd].translation); k,w=coude(a,V(w),s.a1,s.a2,V(pole))
            for n,m,d,pr in(('upperarm01.','lowerarm01.',k-a,CH),('lowerarm01.','wrist.',w-k,None)):
                pr=pr if pr is not None else D['upperarm01.'+sd]; D[n+sd]=e(pr@(h(m+sd)-h(n+sd)),d)@pr; D[n.replace('01','02')+sd]=D[n+sd]
            f0=(h('finger3-1.'+sd)-h('wrist.'+sd)).normalized(); t0=(h('finger2-1.'+sd)-h('finger5-1.'+sd)); n0=f0.cross(t0).normalized()*(-1 if sd=='L' else 1)   # normale côté dos de la main
            F=lambda f,n:(lambda f,n:Matrix((f,n,f.cross(n))).transposed())(f.normalized(),(n-f.normalized()*n.dot(f.normalized())).normalized())
            T=F(V(fd),-V(pn))@F(f0,n0).transposed(); D['wrist.'+sd]=T
            # l'avant-bras accompagne la moitié de la rotation du poignet
            ax=(D['lowerarm01.'+sd]@(h('wrist.'+sd)-h('lowerarm01.'+sd))).normalized(); q=(T@D['lowerarm01.'+sd].transposed()).to_quaternion(); tw=2*math.atan2(V((q.x,q.y,q.z)).dot(ax),q.w); tw=(tw+pi)%(2*pi)-pi; D['lowerarm02.'+sd]=Matrix.Rotation(tw*.5,3,ax)@D['lowerarm01.'+sd]
        return s.bases(D,hip,HP)[0]
    def appliquer(s,b): 
        for n,m in b.items(): s.a.pb[n].matrix_basis=m
def melange(b0,b1,k):
    o={}
    for n in set(b0)|set(b1):
        m0,m1=b0.get(n,Matrix()),b1.get(n,Matrix()); q=m0.to_quaternion().slerp(m1.to_quaternion(),k).to_matrix().to_4x4(); q.translation=m0.translation.lerp(m1.translation,k); o[n]=q
    return o
def doigts(a,sd,c,ecart=0):
    for f in range(1,6):
        for j in range(1,4):
            n=f'finger{f}-{j}.{sd}'
            if n in a.pb: a.pb[n].rotation_mode='XYZ'; a.pb[n].rotation_euler=(R(c*(.45 if f==1 else .8+.12*f)),0,0)
def jupe(P,a,m,zh=.24,n=150,obj=None):
    """jupe longue posée sur les jambes assises"""
    w=lambda b,t=0:V((a.pb[b].head if not t else a.pb[b].tail)); hp=(w('upperleg01.L')+w('upperleg01.R'))/2; kl,kr=w('lowerleg01.L'),w('lowerleg01.R'); al,ar=w('foot.L'),w('foot.R'); kn=(kl+kr)/2; an=(al+ar)/2
    f=(kn-hp).normalized(); up=V((0,0,1)); S_=[]  # centre, axe large, axe épais, demi-largeur, demi-épaisseur
    lx=lambda A_,B_:((A_-B_).normalized())
    X=lx(w('upperleg01.L'),w('upperleg01.R')); Xk=lx(kl,kr); gk=(kl-kr).length/2; 
    S_=[(hp+V((0,.0,.135)),X,V((0,-1,.12)).normalized(),.150,.115),(hp+V((0,-.01,.07)),X,V((0,-1,.45)).normalized(),.178,.135),(hp.lerp(kn,.22),X,V((0,-.6,.9)).normalized(),.190,.118),(hp.lerp(kn,.55),X.lerp(Xk,.5),V((0,-.05,1)),.105+gk*.9,.092),(hp.lerp(kn,.88),Xk,V((0,-.12,1)),.085+gk,.078),(kn+V((0,-.035,-.02)),Xk,V((0,-.75,.75)).normalized(),.082+gk,.080),(kn.lerp(an,.20)+V((0,-.03,0)),Xk,V((0,-1,.12)).normalized(),.095+gk,.095),(kn.lerp(an,.45)+V((0,-.005,0)),Xk,V((0,-1,0)),.115+gk,.125),(kn.lerp(an,.68)+V((0,.005,0)),Xk,V((0,-1,0)),.130+gk,.150)]
    K=len(S_); m_=70; vs=[]
    cr=lambda p0,p1,p2,p3,t:p1*(1)+(p2-p0)*.5*t+(p0*2-p1*5+p2*4-p3)*.5*t*t+(p1*3-p0-p2*3+p3)*.5*t**3
    for j in range(m_):
        u=j/(m_-1)*(K-1); i=min(K-2,int(u)); t=u-i; g=lambda q:cr(S_[max(0,i-1)][q],S_[i][q],S_[i+1][q],S_[min(K-1,i+2)][q],t); c,x,y,rx_,ry_=g(0),g(1).normalized(),g(2).normalized(),g(3),g(4); v=j/(m_-1)
        for q in range(n):
            th=2*pi*q/n; ct,st=cos(th),sin(th); k=.80; ex=math.copysign(abs(ct)**k,ct); ey=math.copysign(abs(st)**k,st); pl=(.0025+.020*v**2.2)*sin(th*11+1.3*sin(th*2)+v*1.2)+.008*v*sin(th*5+2)
            sag=-.030*math.exp(-(ex/.30)**2)*max(0,ey)*math.exp(-((v-.50)/.16)**2); vs.append(c+x*(ex*(rx_+pl))+y*(ey*(ry_+pl)+sag))
    fs=[(j*n+q,j*n+(q+1)%n,(j+1)*n+(q+1)%n,(j+1)*n+q) for j in range(m_-1) for q in range(n)]
    me=bpy.data.meshes.new('jupe'); me.from_pydata(vs,[],fs); me.polygons.foreach_set('use_smooth',[True]*len(fs)); o=bpy.data.objects.new('jupe',me); C.collection.objects.link(o); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.004; o.data.materials.append(m); o.parent=a.rig; return o
