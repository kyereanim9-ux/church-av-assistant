exec(open('final/pose2.py').read())
# ---------- le salon, un soir de pluie ----------
rg=random.Random(7)
def salon(chaud=0,pluie=900):
    Y=2.15; X0,X1,Z0,Z1=-.62,.98,.95,2.35; E=.24; LAM=mat('lam',(.60,.55,.48),.55); TIS=mat('canape',(.1,.15,.2),.9,sheen=.2); pbr(TIS,'rough_linen',3.2,(.30,.46,.66),.6,gris=True); TIS2=mat('coussin',(.5,.3,.2),.9,sheen=.2); pbr(TIS2,'wool_boucle',3,(1.6,.85,.35),.6,gris=True); RID=mat('rideau9',(.5,.4,.3),.9); pbr(RID,'rough_linen',2.2,(1.25,.95,.62),.5,gris=True); TAP=mat('tapis9',(.5,.4,.3),.95,sheen=.3); pbr(TAP,'wool_boucle',1.6,(1.2,1.0,.80),.8,gris=True)
    for c,s in(((X0-2.5,Y+E/2,1.5),(5,E,3.2)),((X1+2.5,Y+E/2,1.5),(5,E,3.2)),(((X0+X1)/2,Y+E/2,Z0/2),(X1-X0,E,Z0)),(((X0+X1)/2,Y+E/2,(Z1+3.1)/2),(X1-X0,E,3.1-Z1))): box(c,s,WALL,bev=0)
    box((-3.4,-1,1.5),(.1,7,3.2),WALL,bev=0); box((3.3,-1,1.5),(.1,7,3.2),WALL,bev=0); box((0,-1,2.95),(7,7,.1),mat('plaf',(.80,.72,.62),.9),bev=0); box((0,-1,-.05),(7,7,.1),FLOOR,bev=0)
    for x in(X0,X1): box((x,Y-.01,(Z0+Z1)/2),(.09,.06,Z1-Z0+.15),LAM); box((x+(.03 if x<0 else -.03),Y+.16,(Z0+Z1)/2),(.06,.05,Z1-Z0),LAM)
    box(((X0+X1)/2,Y-.01,Z1),(X1-X0+.15,.06,.10),LAM); box(((X0+X1)/2,Y-.04,Z0-.02),(X1-X0+.26,.22,.05),LAM); box(((X0+X1)/2,Y+.16,(Z0+Z1)/2),(.045,.04,Z1-Z0),LAM); box(((X0+X1)/2,Y+.16,Z0+.92),(X1-X0,.04,.04),LAM)
    for z in(Z0+.03,Z1-.03): box(((X0+X1)/2,Y+.16,z),(X1-X0,.05,.06),LAM)
    box((0,Y-.02,.07),(7,.03,.14),LAM)
    curve([(X0-.5,Y-.14,Z1+.14),(0,Y-.14,Z1+.14),(X1+.5,Y-.14,Z1+.14)],.014,BRASS)
    for sg,xc in((-1,X0-.20),(1,X1+.20)):
        n,m=150,30; vs=[]; 
        for j in range(m+1):
            v=j/m; z=Z1+.13-v*(Z1+.10)
            for i in range(n): u=i/(n-1); vs.append((xc+(u-.5)*.56*(1+.06*v),Y-.14+(.034+.012*v)*sin(u*2*pi*8+.6*sin(v*2+u*5))+.006*sin(u*40+v*4),z))
        me=bpy.data.meshes.new('rid'); me.from_pydata(vs,[],[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(m) for i in range(n-1)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(RID); o=bpy.data.objects.new('rid',me); C.collection.objects.link(o); o.modifiers.new('s','SOLIDIFY').thickness=.004
    # dehors : rue, immeubles, lampadaires
    FAC=[mat(f'imm{i}',c,.9,emit=.35) for i,c in enumerate(((.07,.10,.21),(.12,.09,.17),(.06,.12,.20)))]; FE=mat('fen',(1,.62,.28),.5,emit=3.2); FE2=mat('fen2',(.55,.70,1),.5,emit=1.3); NOI=mat('fen3',(.02,.03,.05),.15)
    x=-16
    while x<18:
        w=rg.uniform(3,5); h=rg.uniform(4,11); y=Y+rg.uniform(13,20); box((x+w/2,y+2,h/2-4),(w-.2,4,h),rg.choice(FAC),bev=0); k=int(w/1.1)
        for i in range(k):
            for j in range(int(h/1.5)): box((x+.7+i*1.05,y-.02,j*1.45-3.1),(.55,.08,.85),rg.choices((FE,FE2,NOI),(3,1,5))[0],bev=0)
        x+=w
    box((0,Y+20,-4.05),(60,40,.1),mat('rue',(.03,.035,.05),.12),bev=0)
    for x in(-5,1.9,7.5): curve([(x,Y+8,-4),(x,Y+8,.4),(x+.05,Y+8,1.1),(x+.5,Y+8,1.25)],.05,BLACK); ell((x+.6,Y+8,1.15),(.16,.12,.09),mat('lp',(1,.66,.32),.5,emit=22),seg=20)
    GO=mat('goutte',(.55,.68,.95),.1,emit=.25); base=ell((0,0,-9),(1,1,1),GO,seg=10); DR=[]
    for i in range(pluie): 
        o=bpy.data.objects.new('g',base.data); C.collection.objects.link(o); y=Y+.45+rg.random()**1.5*7; o.scale=(.0022,.0022,rg.uniform(.04,.08)); DR.append((o,rg.uniform(-3.5,3.9),y,rg.uniform(0,5),rg.uniform(5.5,7.5)))
    VI=[]
    for i in range(150): x,z=rg.uniform(X0+.06,X1-.06),rg.uniform(Z0+.06,Z1-.06); r_=rg.uniform(.002,.0052); o=ell((x,Y+.185,z),(r_,r_*.5,r_*rg.uniform(1.1,1.9)),DROP,seg=12); VI.append((o,z,rg.choice((0,0,0,0,.05,.11)),rg.uniform(0,9)))
    # canapé
    box((0,.17,.25),(2.5,.78,.20),TIS,bev=.04); [box((sg*1.24,.14,.36),(.22,.86,.46),TIS,bev=.075) for sg in(-1,1)]; box((0,.52,.52),(2.3,.20,.62),TIS,bev=.08)
    for i in(-1,0,1): box((i*.755,.065,.395),(.75,.65,.15),TIS,bev=.055); box((i*.755,.40,.66),(.74,.17,.44),TIS,(R(-11),0,0),bev=.075)
    box((-.02,.20,.62),(.40,.13,.38),TIS2,(R(-24),R(14),R(6)),bev=.06)
    for x in(-1.2,1.2):
        for y in(-.25,.48): cap((x,y,0),(x,y,.16),.018,.026,WOOD)
    o=ell((.1,-.85,.0),(1.75,1.15,.014),TAP,seg=90)
    # table, lampe, plante, cadres
    box((1.78,.35,.52),(.46,.46,.04),WOOD); [cap((1.78+a*.17,.35+b*.17,0),(1.78+a*.17,.35+b*.17,.5),.014,.02,WOOD) for a in(-1,1) for b in(-1,1)]
    ell((1.78,.35,.66),(.075,.075,.11),mat('pied9',(.10,.16,.17),.25,coat=.6)); cap((1.78,.35,.75),(1.78,.35,.88),.008,.008,BRASS); AB=mat('abat',(1,.70,.40),.8,emit=1.5+1.5*chaud); vs=[(1.78+r*cos(a),.35+r*sin(a),z) for z,r in((.86,.175),(1.10,.115)) for a in np.linspace(0,2*pi,48,endpoint=False)]; me=bpy.data.meshes.new('ab'); me.from_pydata(vs,[],[(i,(i+1)%48,48+(i+1)%48,48+i) for i in range(48)]); me.materials.append(AB); me.polygons.foreach_set('use_smooth',[True]*48); C.collection.objects.link(bpy.data.objects.new('ab',me))
    objet('potted_plant_02',(-1.95,1.35,0),30,1.0); [(box((x,Y-.02,z),(w,.03,h),WOOD,bev=.006),box((x,Y-.037,z),(w-.05,.01,h-.05),mat('passe',(.72,.66,.56),.8),bev=0),box((x,Y-.043,z-.01),(w*.5,.006,h*.5),mat('im',c,.7),bev=0),ell((x+.02,Y-.047,z+.03),(w*.13,.004,w*.13),mat('im2',c2,.7),seg=24)) for x,z,w,h,c,c2 in((-1.95,1.62,.42,.54,(.10,.20,.22),(.85,.50,.18)),(-1.45,1.72,.30,.38,(.45,.16,.08),(.85,.75,.5)))]
    # lumières : nuit bleue, lampe chaude
    light('AREA',(.2,Y+.5,2.5),55*(1-.35*chaud),(.42,.58,1),1.5,target=(0,-.3,.7)); light('POINT',(1.78,.30,1.0),13+16*chaud,(1,.64,.32),.10); light('AREA',(2.3,-1.9,2.2),26+50*chaud,(1,.72,.45),1.1,target=(0,0,.8)); light('AREA',(-2.3,-2.4,2.3),20+6*chaud,(.55,.68,1),1.4,target=(0,0,.8)); light('AREA',(0,-3.3,1.7),9+7*chaud,(1,.88,.75),2.2,target=(0,0,.9))
    C.scene.world=bpy.data.worlds.new('w9'); w=C.scene.world; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.045,.07,.15,1); w.node_tree.nodes['Background'].inputs[1].default_value=.55
    def tomber(t):
        for o,x,y,z,v in DR: o.location=(x-.02*((z-v*t)%5),y,-1.2+((z-v*t)%5))
        for o,z,v,p in VI:
            if v: o.location.z=Z0+.05+((z-Z0-v*max(0,t+p-4)*.5)%(Z1-Z0-.1))
    return tomber
# ---------- poses ----------
def bruit(t,p,a=1): return a*(.5*sin(t*1.13+p)+.3*sin(t*2.07+p*2.3)+.2*sin(t*.57+p*.7))
def assis(P,t,ph,lean=3,tete=(8,0,0),mains=None,ecart=.11,pieds=.56,z=.575,lat=0):
    """assis au fond du canapé, repère du personnage (regarde -Y)"""
    HP=rx(-14)@rz(lat*.3); CH=rx(lean+bruit(t,ph,.7)+.8*sin(t*1.7+ph))@rz(lat+bruit(t,ph+2,.6))@ry(bruit(t,ph+4,.4)); HD=rz(lat+tete[1]+bruit(t,ph+1,1.0))@rx(tete[0]+bruit(t,ph+3,.8))@ry(tete[2]); hip=V((0,-.03,z))
    F={'L':(V((ecart,-pieds+.02,P.zp)),8,0),'R':(V((-ecart,-pieds-.02,P.zp)),-8,0)}
    m=mains or {'L':(V((.085,-.36,z+.13)),V((-.45,-.8,-.28)),V((-.15,.05,-1)),V((.8,.5,-.4))),'R':(V((-.085,-.34,z+.12)),V((.45,-.8,-.28)),V((.15,.05,-1)),V((-.8,.5,-.4)))}
    return P.calc(hip,HP,CH,HD,F,m,gen=(V((.18,-1,.5)),V((-.18,-1,.5))))
def genou(P,t,ph,bas=1,main=None,lean=10,tete=(6,0,0)):
    """un genou à terre ; bas 0 debout -> 1 agenouillé ; main droite tendue"""
    b=bas; HP=rx(4*b); CH=rx(lean*b+bruit(t,ph,.6)+.8*sin(t*1.7+ph)); HD=rz(tete[1]+bruit(t,ph+1,.9))@rx(tete[0]+bruit(t,ph+3,.7))@ry(tete[2]); hip=V((0,0,P.debout-.02+(.50-P.debout+.02)*b))
    F={'L':(V((.11,-.06-.32*b,P.zp)),6,0),'R':(V((-.11,.02+.40*b,P.zp+.03*b)),-4,48*b)}
    R_=main or (V((-.16,-.30,hip.z+.20)),V((.2,-1,0)),V((0,.1,1)),V((-.5,.6,-.7))); L_=(V((.20,-.30*b-.02,hip.z-.06+.09*b)),V((-.1,-.9,-.5)),V((-.5+.5*b,0,-1)),V((.9,.5,-.2)))
    return P.calc(hip,HP,CH,HD,F,{'L':LIB[0] or (*L_,tuple(V(q) for q in CK['L']),ease((b-.35)/.5)),'R':R_},gen=(V((.15,-1,.3)),V((-.12,-1,-.5*b+.1))))
CD,CG,CM,CK=[json.load(open(f'contact_{q}.json')) if os.path.exists(f'contact_{q}.json') else None for q in 'DGMK']; LIB=[None]; CG['dL']=[min(20,x) for x in CG['dL']]
def cuisse_(sd,w=1): x=CD[sd]; return (tuple(V(q) for q in x),w)
def M_D(wL=1,wR=1,libre=None):   # mains de Daniel posées sur ses cuisses
    l=libre or {}; z=lambda sd:l.get(sd) or tuple(V(q) for q in(*CD['r'+sd],CD[sd][3])); return {'L':(*z('L'),*cuisse_('L',wL)),'R':(*z('R'),*cuisse_('R',wR))}
def main5(a,sd,L,t=0,ph=0,vie=1.2):   # doigts détendus, avec un tout petit mouvement vivant
    for f in range(1,6):
        for j in(1,2,3): p=a.pb[f'finger{f}-{j}.{sd}']; p.rotation_mode='XYZ'; p.rotation_euler=(R((L[f-1]-vie*max(0,bruit(t*.8,ph+f*.7)))*(.5 if f==1 else 1)),0,0)
def mixe(A,B,k): return [x+(y-x)*k for x,y in zip(A,B)]
PEND=[10,16,19,22,25]
def mains_G(a,t): main5(a,'L',CG['dL'],t,1); main5(a,'R',CG['dR'],t,4)
def mains_D(a,t): main5(a,'L',CD['dL'],t,2); main5(a,'R',CD['dR'],t,6)
def loc(a,p): return a.rig.matrix_world.inverted()@V(p)
def locd(a,d): return a.rig.matrix_world.inverted().to_3x3()@V(d)
OLIVE=mat('jupe9',(.10,.11,.035),.9,sheen=.25); pbr(OLIVE,'rough_linen',4,(.15,.17,.055),.45,gris=True)
GX,DX=.74,-.76
def couple(chaud=0,daniel='assis'):
    pbr(WALL,'painted_plaster_wall',.5,(1.75,1.38,1.02),.18,gris=True); T=salon(chaud); light('AREA',(-.2,-2.6,2.7),22,(1,.86,.70),2.6,target=(0,.3,.9)); light('AREA',(-1.9,1.5,2.5),16,(1,.70,.42),.6,target=(-.3,0,1.0)); g=Acteur('R',(GX,0,0),R(10),3); d=Acteur('N',(DX,0,0),R(-8),5); return T,g,d,Pose(g),Pose(d)
def grace(P,t,tete=(12,16,-3),lat=8,mains=None):
    mains=mains or {'L':tuple(V(x) for x in CG['L']),'R':tuple(V(x) for x in CG['R'])}
    return assis(P,t,3,lean=2,tete=tete,lat=lat,ecart=.085,pieds=.55,z=.56,mains=mains)
HM=V((GX-.13,-.47,.715))   # point où les mains se rejoignent
def A1():
    T,g,d,pg,pd=couple(); pg.appliquer(grace(pg,0)); C.view_layer.update(); jupe(pg,g,OLIVE); put=cam((0,-1,1),(0,1,1),35,4)
    def u(t):
        T(t); pg.appliquer(grace(pg,t)); pd.appliquer(assis(pd,t,1,lean=12,tete=(20,-10,2),lat=-4,mains=M_D())); mains_G(g,t); mains_D(d,t)
        g.face(t,{'triste':.75},(GX+1.0,-2.2,.35)); d.face(t,{'triste':.6},(DX-.35,-1.5,.1)); k=ease(t/3.4); put((lerp_(.55,.25,k),lerp_(-4.5,-3.75,k),lerp_(1.45,1.30,k)),(.02,.2,lerp_(.98,.94,k)),V((0,0,1)))
    return u
def lerp_(a,b,k): return a+(b-a)*k
SC['A1']=A1

KD=(GX-.17,-.99)   # où Daniel s'agenouille, tourné vers elle
def monter(P,k,t):
    """se lever : pieds qui reculent un peu, buste en avant, puis les hanches montent"""
    av=ease(k/.42); mo=ease((k-.34)/.66); lean=lerp_(12,42,av)*(1-mo)+3*mo; z=lerp_(.575,P.debout-.012,mo); y=lerp_(lerp_(-.03,-.15,av),-.50,mo)
    HP=rx(lerp_(-14,18,av)*(1-mo)); CH=rx(lean+.8*sin(t*1.7)); HD=rx(lerp_(18,2,ease(k/.5))+bruit(t,1,.6))@rz(lerp_(8,26,ease(k/.6)))
    F={'L':(V((.11,-.50,P.zp)),8,0),'R':(V((-.11,-.52,P.zp)),-6,0)}; q=ease((k-.45)/.55); hl=V((.15,-.42,.64)); 
    M={'L':(hl.lerp(V((.24,y-.06,z-.16)),q),V((-.15,-.95,-.3-.9*q)),V((-.1-.9*q,0,-1+q)),V((.8,.6,-.3))),'R':(V((-.15,-.40,.64)).lerp(V((-.24,y-.04,z-.16)),q),V((.15,-.95,-.3-.9*q)),V((.1+.9*q,0,-1+q)),V((-.8,.6,-.3)))}
    return P.calc(V((0,y,z)),HP,CH,HD,F,M)
def D1():   # Daniel, gros plan : il baisse les yeux, hésite, la regarde
    T,g,d,pg,pd=prep(0); light('AREA',(.5,-1.7,1.6),16,(1,.80,.60),.7,target=(DX,-.1,1.15)); put=cam((0,-1,1),(0,1,1),62,2.2)
    def u(t):
        k=smooth(.9,1.5,t); T(4+t); pg.appliquer(grace(pg,4+t)); pd.appliquer(assis(pd,4+t,1,lean=lerp_(12,8,k),tete=(lerp_(20,5,k),lerp_(-10,60,k),lerp_(3,0,k)),lat=lerp_(-4,8,k),mains=M_D())); mains_G(g,4+t); mains_D(d,4+t)
        C.view_layer.update(); e=d.eye(); ge=g.eye(); d.face(t,{'triste':.65-.25*k,'tendre':.22*k},V((DX-.35,-1.5,.1)).lerp(ge,smooth(.8,1.0,t)),lid=.9*max(0,1-abs(t-.86)/.16)); g.face(t,{'triste':.6},(GX+1,-2.2,.35)); q=ease(t/2.4); put((e.x+lerp_(.66,.54,q),e.y-lerp_(1.75,1.55,q),e.z+.03),(e.x-.03,e.y,e.z-.07),e+V((0,-.06,0)))
    return u
# la marche de Daniel : chaque pied posé reste exactement à sa place, rien ne glisse
PSI=62; _d=V((sin(R(PSI)),-cos(R(PSI)),0)); _l=V((cos(R(PSI)),sin(R(PSI)),0)); C0_=V((0,-.50,0)); _pt=lambda a,c:C0_+_d*a+_l*c
PAS_D={'L':[(-9,V((.11,-.50,0)),8),(1.50,_pt(.40,.085),PSI-4),(2.48,_pt(1.50,.08),PSI)],'R':[(-9,V((-.11,-.52,0)),-6),(2.00,_pt(.98,-.075),PSI-3)]}
LEVE={'L':[1.10,2.00],'R':[1.50]}
def pied_d(P,sd,t):
    Q=PAS_D[sd]; i=max(j for j,q in enumerate(Q) if q[0]<=t); t0,p,y=Q[i]; r=.135; dr=lambda y:V((sin(R(y)),-cos(R(y)),0))
    def roule(p,y,a): return p+dr(y)*(r*(1-cos(R(a))))+V((0,0,P.zp+r*sin(R(a)))),y,a   # le talon se lève, la pointe reste au sol
    att=V((0,0,0)); 
    if i+1>=len(Q) or t<LEVE[sd][i]-.20: k=max(0,1-(t-t0)/.09) if t0>0 else 0; return p+V((0,0,P.zp+.012*k)),y,-11*k
    l=LEVE[sd][i]; A=30 if t0>0 or sd=='R' else 20
    if t<l: return roule(p,y,A*ease((t-l+.20)/.20))
    t1,p1,y1=Q[i+1]; u=min(1,(t-l)/(t1-l)); q,_,_=roule(p,y,A); e=.35*u+.65*u*u*(3-2*u); w=p1+V((0,0,P.zp+.012)); z=q.z+(w.z-q.z)*u+.055*sin(pi*u); m=q.lerp(w,e); m.z=z; ang=A*(1-ease(u/.55))-11*ease((u-.5)/.5); return m,y+(y1-y)*ease(u/.85),ang
HX=[(0,0),(1.0,-.035),(1.28,.0),(1.50,_pt(.17,0).x),(1.76,_pt(.42,.045).x),(2.0,_pt(.70,0).x),(2.25,_pt(.98,-.045).x),(2.7,_pt(1.45,0).x)]
HY=[(1.0,-.50),(1.28,-.515),(1.50,_pt(.17,0).y),(1.76,_pt(.42,.045).y),(2.0,_pt(.70,0).y),(2.25,_pt(.98,-.045).y),(2.7,_pt(1.45,0).y)]
LACHE=.66
def lever_marcher(P,t):
    k=min(1,t/1.25); av=ease(k/.42); mo=ease((k-.34)/.66); m=ease((t-1.15)/.35); lean=lerp_(12,42,av)*(1-mo)+4*mo
    z=lerp_(.575,P.debout-.014,mo)-m*(.030+.016*cos(2*pi*(t-1.5)/.49)); y=lerp_(lerp_(-.03,-.15,av),-.50,mo); hip=V((key(HX,t),y+key(HY,t)+.50,z))
    cad=cos(pi*(t-1.5)/.49)*m   # +1 : pied gauche devant
    yp=PSI*ease((t-.98)/.95); yc=PSI*ease((t-.90)/.90); rl=sin(pi*(t-1.5)/.49)*m
    HP=rz(yp-7*cad)@ry(-2.5*rl)@rx(lerp_(-14,18,av)*(1-mo)+2*m); CH=rz(yc+6*cad)@ry(1.5*rl)@rx(lean+.8*sin(t*1.7)); yh=lerp_(8,62,ease((t-.35)/.95)); HD=rz(yh+bruit(t,2,.6))@rx(lerp_(18,5,ease(k/.5))+bruit(t,1,.6))
    F={sd:pied_d(P,sd,t) for sd in 'LR'}; q=ease((k-.45)/.55); Y=rz(yc+6*cad); M={}
    for sd,sg in(('L',1),('R',-1)):
        s_=-sg*cad; qq=ease((t-LACHE-(.05 if sg<0 else 0))/.50); dehors=sin(pi*qq)
        b=V((hip.x,hip.y,0))+Y@V((sg*(.262+.035*dehors),-.035-.17*s_-.03*m-.05*dehors,0)); b.z=z-.145+.030*abs(s_)+.02*max(0,s_)+.05*dehors
        M[sd]=(b,Y@V((-sg*.10,-.28-.35*max(0,s_),-1)),Y@V((-sg*1,.15,-.05)),Y@V((sg*.45,.9,-.2)),*cuisse_(sd,1-qq))
    g0=V((.12,-1,.1)).lerp(Y@V((.06,-1,.1)),m); g1=V((-.12,-1,.1)).lerp(Y@V((-.06,-1,.1)),m)
    return P.calc(hip,HP,CH,HD,F,M,gen=(g0,g1))
def L1():   # il se lève et va vers elle
    T,g,d,pg,pd=couple(); pg.appliquer(grace(pg,0)); C.view_layer.update(); jupe(pg,g,OLIVE); put=cam((0,-1,1),(0,1,1),38,3)
    def u(t):
        T(6.5+t); pg.appliquer(grace(pg,6.5+t)); pd.appliquer(lever_marcher(pd,t)); au_sol(d); mains_G(g,6.5+t); kd=ease((t-LACHE)/.45); main5(d,'L',mixe(CD['dL'],PEND,kd),t,2); main5(d,'R',mixe(CD['dR'],PEND,kd),t,6)
        C.view_layer.update(); e=d.eye(); d.face(t,{'triste':.35,'tendre':.25},g.eye()); g.face(t,{'triste':.7},(GX+1,-2.2,.35)); q=ease(t/2.3); put((lerp_(.85,1.15,q),lerp_(-3.5,-3.8,q),lerp_(.75,1.0,q)),(lerp_(-.55,-.05,q),0,lerp_(.92,1.15,q)),V((e.x,e.y,e.z-.2)))
    return u
def main_offerte(): return (HM+V((-.055,-.085,-.015)),V((.35,1,.10)),V((-.15,0,1)),V((-.6,-.5,-.7)))
PX=json.load(open('opt1.json'))[1]   # pose trouvée par mesure : les mains se touchent sans se traverser
PO=V(PX[:3])/100; PR=Euler([R(x) for x in PX[3:6]]).to_matrix()
def ten(a,c0,i,k):
    """doigts de la main droite : de c0 (souple) à la pose tenue"""
    c=PX[i:i+11]
    for f in range(1,6):
        for j in(1,2,3):
            p=a.pb[f'finger{f}-{j}.R']; p.rotation_mode='XYZ'; z=c0*(.45 if f==1 else .8+.12*f); p.rotation_euler=(R(z+(c[2*(f-1)+(j>1)]-z)*k),0,R(c[10]*k) if f==1 and j==1 else 0)
def mains_grace(pg,g,k,t,sup=0):
    """k 0 : sur ses genoux ; 1 : sa main droite posée dans la sienne, d'un seul geste doux"""
    a=[V(x) for x in CG['R']]; b=[V(x) for x in CM['R']]; lv=V((0,0,.105*sin(pi*min(1,k)**.62)+sup)); q=tuple(a[i].lerp(b[i],k)+(lv if i==0 else V((0,0,0))) for i in range(4)); return {'L':tuple(V(x) for x in CG['L']),'R':q}
def tenir(g,d,kg,kd,t=0):   # kg : ses doigts se posent ; kd : le pouce de Daniel se referme doucement
    main5(g,'L',CG['dL'],t,1); main5(g,'R',mixe(CG['dR'],CM['dR'],kg),t,4,.6); main5(d,'L',CK['dL'],t,2); main5(d,'R',[CM['pouce'][1]*kd,9,10,11,12],t,0,0); d.pb['finger1-1.R'].rotation_euler.z=R(CM['pouce'][0]*kd)
def daniel_genou(P,d,t,bas,tend):
    d.rig.location=(KD[0],KD[1],0); d.rig.rotation_euler=(0,0,pi+R(-6)); C.view_layer.update(); m=main_offerte(); w=(loc(d,m[0]),locd(d,m[1]),locd(d,m[2]),locd(d,m[3])); r=(V((-.15,-.33,.60)),V((.2,-1,-.1)),V((0,.1,-1)),V((-.6,.6,-.5))); q=tuple(r[i].lerp(w[i],tend) for i in range(4)); return genou(P,t,1,bas,q,lean=12,tete=(-2,-4,3))
def face2(g,d,t,ka,ks):   # elle lève les yeux (ka), sourit (ks)
    C.view_layer.update(); g.face(t,{'triste':.75*(1-ks),'tendre':.75*ks,'joie':.80*ks},HM.lerp(d.eye(),ka)); d.face(t,{'triste':.3*(1-ks),'tendre':.5+.2*ks,'joie':.35*ks},g.eye())
def prep(chaud):
    T,g,d,pg,pd=couple(chaud); pg.appliquer(grace(pg,0)); C.view_layer.update(); jupe(pg,g,OLIVE); return T,g,d,pg,pd
def G1():   # Grace, gros plan ; il s'agenouille devant elle, elle lève les yeux
    T,g,d,pg,pd=prep(.25); light('AREA',(-.35,-1.3,1.75),7,(1,.82,.62),.5,target=(GX,0,1.2)); put=cam((0,-1,1),(0,1,1),60,2.2)
    def u(t):
        T(9+t); k=smooth(1.1,1.8,t); pg.appliquer(grace(pg,9+t,tete=(lerp_(14,24,k)-20*smooth(2.1,2.6,t),lerp_(20,-14,k),lerp_(-3,3,k)),lat=lerp_(8,0,k))); pd.appliquer(daniel_genou(pd,d,t,lerp_(.25,1,ease(t/1.15)),ease((t-.9)/.8)))
        mains_G(g,9+t); main5(d,'L',CK['dL'],t,2); main5(d,'R',[0,9,10,11,12],t,0,0); C.view_layer.update(); g.face(t,{'triste':.75-.25*k,'tendre':.12*k},V((GX+1.0,-2.2,.35)).lerp(HM,smooth(1.0,1.15,t)).lerp(d.eye(),smooth(2.1,2.25,t)),lid=.9*max(0,1-abs(t-1.05)/.16)); d.face(t,{'triste':.3,'tendre':.4},g.eye()); e=g.eye(); q=ease(t/2.8); put((lerp_(-.28,-.16,q),e.y-lerp_(1.75,1.62,q),e.z+.10),(e.x-.07,e.y,e.z-.10),e+V((0,-.05,0)))
    return u
def M1():   # les mains
    T,g,d,pg,pd=prep(.5); put=cam((0,-1,1),(0,1,1),60,2.4)
    def u(t):
        T(12+t); k=ease(t/1.15); pg.appliquer(grace(pg,12+t,tete=(20,-16,3),lat=0,mains=mains_grace(pg,g,k,t,0))); pd.appliquer(daniel_genou(pd,d,3+t,1,1)); f=smooth(1.05,1.5,t); tenir(g,d,smooth(.5,1.15,t),smooth(1.15,1.75,t),12+t)
        face2(g,d,t,0,.3); q=ease(t/1.9); put((HM.x-lerp_(.95,.80,q),HM.y-lerp_(.16,.20,q),HM.z+lerp_(.36,.30,q)),HM+V((.02,.0,.03)),HM)
    return u
def F1():   # tous les deux
    T,g,d,pg,pd=prep(1); light('AREA',(-.45,-1.5,1.75),11,(1,.80,.58),.5,target=(GX,0,1.2)); put=cam((0,-1,1),(0,1,1),42,2.8)
    def u(t):
        T(14+t); k=smooth(.3,1.1,t); pg.appliquer(grace(pg,14+t,tete=(lerp_(16,9,k),-16,4),lat=-2,mains=mains_grace(pg,g,1,t))); pd.appliquer(daniel_genou(pd,d,5+t,1,1)); tenir(g,d,1,1,14+t)
        face2(g,d,t,smooth(.2,.45,t),smooth(.5,1.5,t)); q=ease(t/3.6); put((lerp_(-1.85,-1.12,q),lerp_(-2.05,-1.62,q),lerp_(1.20,1.30,q)),(GX-.03,lerp_(-.56,-.43,q),lerp_(.90,1.13,q)),g.eye().lerp(d.eye(),.35))
    return u
def S1():   # fin : le sourire de Grace, de près
    T,g,d,pg,pd=prep(1); light('AREA',(-.35,-1.3,1.75),9,(1,.82,.62),.5,target=(GX,0,1.2)); put=cam((0,-1,1),(0,1,1),66,2.2)
    def u(t_):
        t=t_+2.1; T(14+t); k=smooth(.3,1.1,t); pg.appliquer(grace(pg,14+t,tete=(lerp_(9,5,ease(t_/1.2)),-15,lerp_(3,7,ease(t_/1.3))),lat=-2,mains=mains_grace(pg,g,1,t))); pd.appliquer(daniel_genou(pd,d,5+t,1,1)); tenir(g,d,1,1,14+t)
        face2(g,d,t,1,lerp_(.75,1.15,smooth(0,.8,t_))); e=g.eye(); q=ease(t_/1.6); put((lerp_(-.16,-.08,q),e.y-lerp_(1.62,1.50,q),e.z+.08),(e.x-.05,e.y,e.z-.07),e)
    return u
SC.update(S1=S1,D1=D1,L1=L1,G1=G1,M1=M1,F1=F1)
def portrait(w,plein=False):
    a=Acteur(w,(0,0,0),0,2); H_=a.rig.data.bones['eye.L'].head_local.z
    box((0,2.2,1.5),(7,.1,4),WALL); box((0,0,-.05),(7,7,.1),FLOOR); light('AREA',(-1.6,-2.2,2.5),75,(1,.80,.58),1,target=(0,0,1.4)); light('AREA',(2,1.2,2.2),60,(.5,.65,1),1,target=(0,0,1.4)); light('AREA',(.5,-3,1.6),14,(1,.9,.8),2,target=(0,0,1.3))
    put=cam((0,-1,1),(0,1,1),70,4)
    def u(t):
        x=(-.5,0,.5)[int(round(t*24))%3]; a.face(t,{'tendre':.9},(x*.3,-4,H_)); d=1.9; z=H_-.02; put((d*sin(x),-d*cos(x),z),(0,0,z),V((0,-.15*cos(x),z)))
    return u
SC['N']=lambda:portrait('N'); SC['R']=lambda:portrait('R')
