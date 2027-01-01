# têtes de film animé (même famille que la petite fille) posées sur les corps
TSRC=open('../toon/perso3.py').read().replace("bpy.ops.wm.read_factory_settings(use_empty=True); ","")
def atelier(who):
    """un atelier par personnage : sa forme de visage et ses matières"""
    G={'__name__':'t'+who}; exec(compile(TSRC,'perso3','exec'),G); H0=G['H']; AX,AZ,MA=(.90,1.06,.13) if who=='R' else (.93,1.08,.02)
    def H(d): h=H0(d); q=max(0,-d.z); return V((h.x*AX*(1-MA*ease(q/.75)),h.y*(1-.04*ease(q/.8)),h.z*AZ))
    G['H']=H; G['AX']=AX; G['AZ']=AZ
    sk=(.40,.19,.092) if who=='R' else (.30,.135,.064); G['SKC']=sk
    return G
class Tete:
    def __init__(s,who):
        G=atelier(who); s.G=G; s.who=who; F=G['Fille']; tube,ell_,sphere,emp,H,P,HAIR,SKIN=[G[k] for k in('tube','ell','sphere','empty','H','P','HAIR','SKIN')]
        av=set(bpy.data.objects); s.barbe=None
        def cheveux(q):
            f=q.f; q.puf=[]
            hb=HAIR.node_tree.nodes['Principled BSDF']; 
            if who=='N': hb.inputs['Roughness'].default_value=.75; hb.inputs['Coat Weight'].default_value=0
            def hair(d):
                b=H(d); az=math.asin(max(-1,min(1,d.z))); u=abs(math.atan2(d.x,-d.y))
                if who=='R': line=.63-.06*min(1,u/.5)**2-.56*ease((u-.75)/.55)-.50*ease((u-1.5)/.5); an=math.atan2(d.x,d.y+.35); return b*(.965+ease((az-line)/.14)*(.085+.012*sin(an*30)*min(1,(1-d.z)*6)))
                line=.66-.02*min(1,u/.5)**2-.60*ease((u-.86)/.22)-.45*ease((u-1.55)/.5); nz=noise.noise(V(d)*16)*.012+noise.noise(V(d)*34)*.007
                return b*(.965+ease((az-line)/.09)*(.10+.05*max(0,d.z)**2+nz))
            o=sphere(hair,HAIR,340,240,'casque'); o.parent=f
            if who=='R':   # chignon bouclé, bandeau, créoles
                c=V((0,.16,1.06*G['AZ']+.26)); pe=emp((0,0,0),f); q.puf.append(pe); ell_(c,(.44,.42,.38),HAIR).parent=pe; rg_=random.Random(8)
                cu=bpy.data.curves.new('boucles','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=3; cu.resolution_u=3; cu.use_fill_caps=True; cu.materials.append(HAIR); o=bpy.data.objects.new('boucles',cu); C.collection.objects.link(o); o.parent=pe; N=420
                for i in range(N):
                    z=1-2*(i+.5)/N; a=i*2.39996; r_=math.sqrt(1-z*z); d=V((r_*cos(a),r_*sin(a),z))
                    if d.z<-.80: continue
                    A_=d.orthogonal().normalized(); B_=d.cross(A_); L=rg_.uniform(.15,.25); hr=rg_.uniform(.040,.056); ph=rg_.uniform(0,6.3); sg=rg_.choice((-1,1)); tu=rg_.uniform(1.6,2.3); sp=cu.splines.new('NURBS'); n=15; sp.points.add(n-1); sp.use_endpoint_u=True; sp.order_u=4; dr=(A_*rg_.uniform(-1,1)+B_*rg_.uniform(-1,1))*.10
                    for j in range(n):
                        u=j/(n-1); w=ph+sg*tu*2*pi*u; r=hr*(.75+.5*u); q_=c+V((d.x,d.y*.95,d.z*.88))*(.34+L*u)+dr*u*u+A_*r*cos(w)+B_*r*sin(w); sp.points[j].co=(*q_,1); sp.points[j].radius=.034*(1-.40*u)
                BA=G['mat']('bandeau',(.86,.78,.62),.8,sheen=.5,bump=.15,bs=40); pts=[]
                for a in np.linspace(-1.62,1.62,31): d=V((sin(a),-.20*cos(a),.98*cos(a)+.02)).normalized(); pts.append(H(d)*1.075)
                o=tube(pts,[.062]*31,BA,f,res=8); OR=G['mat']('or',(.90,.62,.22),.22,coat=.5); OR.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
                for sg in(-1,1): pts=[V((sg*1.02*G['AX'],-.02+.15*sin(a),-.44+.15*cos(a))) for a in np.linspace(0,2*pi,21)]; tube(pts,[.020]*21,OR,f)
            else:   # barbe : une coque nette, avec la place de la bouche
                def bar(d):
                    b=H(d); az=math.asin(max(-1,min(1,d.z))); ax=math.atan2(d.x,-d.y); u=abs(ax)
                    haut=-.315-.10*ease((u-.16)/.25)+.66*ease((u-.62)/.50); k=ease((haut-az)/.055)*(1-ease((u-1.22)/.16)); k*=ease((math.hypot(ax/.315,(az+.475)/.095)-1)/.30)
                    nz=noise.noise(V(d)*22)*.006+noise.noise(V(d)*45)*.004; return b*(.955+k*(.062+nz+.02*ease((-az-.55)/.5)))
                s.barbe=sphere(bar,HAIR,340,260,'barbe'); s.barbe.parent=f
        def corps(q): q.arm=[]; q.leg=[]
        F.cheveux=cheveux; F.corps=corps; s.q=q=F((0,0,0)); f=q.f; f.parent=None; f.scale=(1,1,1); s.f=f
        for o in f.children:
            if abs(o.location.x)>.9: o.location.x*=G['AX']
            if o.name.startswith('larme') or o in q.tears: o.hide_render=True
        ke=.90 if who=='R' else .80
        for gz,U,L,sg in q.eyes: gz.parent.scale=[x*k for x,k in zip(gz.parent.scale,(ke,1,ke*(1.0 if who=='R' else .92)))]
        for b in q.br: b.data.bevel_depth=1.0 if who=='R' else 1.45
        for b in(q.lu,q.ll): b.data.bevel_depth=1.55 if who=='R' else 1.2
        if who=='R': G['LIP'].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.46,.10,.085,1)
        if s.barbe:
            me=s.barbe.data; s.b0=np.array([v.co for v in me.vertices]); s.bn=s.b0/np.linalg.norm(s.b0,axis=1,keepdims=True); s.bk=sum(np.exp(-(np.linalg.norm(s.b0-np.array(P(sg*.56,-.36)),axis=1)/.21)**2) for sg in(-1,1)); s.bm=np.exp(-((s.b0[:,2]+.66)/.22)**2)*(s.b0[:,1]<0)
        s.peau=G['mat']('peau_corps',G['SKC'],.45,sss=.35,ss=.012); s.rayon=.150 if who=='R' else .152; s.rc=.050 if who=='R' else .064; s.cou=tube([V((0,0,k*.1)) for k in range(5)],[s.rc]*5,s.peau)
    def jouer(s,t,gx,gz,emo,blink):
        v=dict(smile=0,cheek=0,bin=.25,bout=0,lidu=0,open_=0)
        for n,w in emo.items():
            for k,x in dict(triste=dict(bin=.75,smile=-.45,lidu=9),tendre=dict(bin=.45,smile=.55,cheek=.35),joie=dict(smile=.55,cheek=.45,bout=.2,open_=.10)).get(n,{}).items(): v[k]+=x*w
        s.q.face(t,gx=gx,gz=gz,blink=min(1,blink),wid=.225 if s.who=='R' else .21,**v)
        if s.barbe: jo=max(0,v['smile'])*.060+v['cheek']*.02; s.barbe.data.vertices.foreach_set('co',(s.b0+s.bn*(s.bk*jo)[:,None]+np.array([0,0,1.])*(s.bk*jo*.6-s.bm*v['open_']*.05)[:,None]).ravel()); s.barbe.data.update()
def coiffer(a,who):
    """remplace la tête réaliste par la tête animée"""
    rig=a.rig; B=rig.data.bones; e=(V(B['eye.L'].head_local)+V(B['eye.R'].head_local))/2; T=Tete(who); a.T=T; r=T.rayon; rig.pose.bones['head'].scale=(1,1,1)
    T.base=Matrix.Translation(V((0,e.y+.088,e.z-.112+.93*r*T.G['AZ'])))@Matrix.Scale(r,4)
    for x in a.o:
        if x.type in('CURVES',) or any(k in x.name for k in(('col','chaine') if who=='N' and x.name in('col','chaine') else ())+('bandeau','creole','croix','eyebrow','eyelash','high-poly','teeth','tongue')): x.hide_render=True
    zc=e.z-.088
    for x in [y for y in a.o if y.name.endswith('_corps') and y.type=='MESH']+[y for y in bpy.data.objects if y.name.startswith('avantbras') and y.parent==rig]:
        g=x.vertex_groups.new(name='sanstete'); g.add([v.index for v in x.data.vertices if v.co.z<e.z-.140 or (v.co.z<zc and v.co.y>e.y+.070)],1,'REPLACE'); m=x.modifiers.new('st','MASK'); m.vertex_group='sanstete'
        for i in range(len(x.data.materials)): x.data.materials[i]=T.peau
def _suivre(a):
    a.T.f.matrix_world=a.rig.matrix_world@a.pb['head'].matrix@a.rig.data.bones['head'].matrix_local.inverted()@a.T.base
def _cou(a):
    M=a.rig.matrix_world; f=a.T.f.matrix_world; p0=f@V((0,.12,-.40)); p1=f@V((0,.14,-.90)); b1,b2=a.pb['neck01'].head,a.pb['neck02'].head; p4=M@(b1+(b1-b2)*1.5); p3=M@(b1+(b2-b1)*.35); c=a.T.rc; a.T.G['setp'](a.T.cou,[p0,p1,(p1+p3)/2,p3,p4],[c*.96,c*.96,c,c*1.02,c*1.02])
def _eye(a): _suivre(a); return a.T.f.matrix_world@V((0,-.9,.0))
def _face(a,t,emo,gaze,lid=0,tears=0,tstart=0):
    C.view_layer.update(); _suivre(a); _cou(a); m=a.T.f.matrix_world; d=m.inverted()@V(gaze); h_=math.degrees(math.atan2(d.x,-d.y)); v_=math.degrees(math.asin(max(-1,min(1,d.z/max(1e-6,d.length))))); c=lambda x,l:l*math.tanh(x/l)
    b=max([max(0,smooth(x-.09,x,t) if t<x else 1-smooth(x+.03,x+.20,t)) for x in a.bl]+[0]); a.T.jouer(t,c(h_,24)+.4*sin(t*7.1+a.ph),c(v_,13),emo,max(b,lid))
    a.pb['spine02'].rotation_euler=(R(.8*sin(t*1.9+a.ph)),R(.35*sin(t*.7+a.ph*2)),R(.5*sin(t*.53+a.ph)))

def semelles(a):
    """point le plus bas des chaussures et du pantalon"""
    C.view_layer.update(); dg=C.evaluated_depsgraph_get(); z=9
    for x in a.o:
        if x.type=='MESH' and ('shoes' in x.name or 'pants' in x.name):
            e=x.evaluated_get(dg); m=e.to_mesh(); q=np.zeros(len(m.vertices)*3); m.vertices.foreach_get('co',q); M=np.array(e.matrix_world); z=min(z,(q.reshape(-1,3)@M[2,:3]+M[2,3]).min()); e.to_mesh_clear()
    return z
def au_sol(a,tenir=False):
    """jamais de pied dans le sol ; tenir : le pied le plus bas reste posé (marche)"""
    a.rig.location.z=0; z=semelles(a)-.014*(tenir or 1)
    if z<0 or tenir: a.rig.location.z=-z
    if os.environ.get('DIT'): print('sol',a.rig.name,round(z,3),flush=True)
