# LA FAMILLE LUMIÈRE : des personnages, deux décors et des gestes prêts à l'emploi.
# Une histoire est un fichier .json : une liste de plans. Aide : LISEZMOI.md
# À lancer depuis dg/ : HISTOIRE=an/demo.json ../assiette/bl/bin/python an/famille.py PLAN images dossier/ echantillons hauteur [--r]
import os,sys; sys.path.insert(0,os.getcwd())
_s=open('jeu4.py').read(); _i=_s.index("shot,fr,out,SPP,RES="); FIN=_s[_i:]; exec(_s[:_i])
HIST=json.load(open(os.environ['HISTOIRE'])); PL={p['plan']:p for p in HIST['plans']}
# ---------- la petite fille, chargée dans son propre atelier ----------
ENF=.285   # 1 unité du modèle = 28,5 cm
TET=.72    # tête de l'enfant : à peine plus large que celle des parents ; elle mesure environ 0,92 m sans les couettes
NB={'__name__':'enfant'}
def enfant_atelier():
    if 'Petite' in NB: return NB
    exec(compile(TSRC,'perso3','exec'),NB); v=open('../toon/vivant3.py').read(); a=v.index('class Vivante'); cwd=os.getcwd()
    NB['lisse']=lambda x,s:(lambda k:np.apply_along_axis(lambda c:np.convolve(np.pad(c,len(k)//2,'edge'),k,'valid'),0,x))((lambda r:np.exp(-.5*(r/s)**2)/np.exp(-.5*(r/s)**2).sum())(np.arange(-int(4*s)-1,int(4*s)+2)))
    NB['nrm']=lambda x:x/np.maximum(1e-9,np.linalg.norm(x,axis=-1,keepdims=True)); corps=v[a:]; i0=corps.index("        pied=min("); i1=corps.index("    def jouer(")
    exec("class Petite(Fille):\n    def suite(s,N):\n"+corps[i0:i1]+corps[i1:],NB); return NB
rM=lambda ax,d:np.array(Matrix.Rotation(R(d),3,ax))
class Enfant:
    """une image = bassin, buste, tête, chevilles, mains ; les cheveux suivent tout seuls"""
    def __init__(s,lieu,turn,images):
        G=enfant_atelier(); s.G=G; s.q=q=G['Petite']((0,0,0)); s.R=empty(lieu); s.R.scale=(ENF,)*3; s.R.rotation_euler=(0,0,turn); q.root.parent=s.R; q.hd.scale=(TET,)*3; q.F=[s.image(**f) for f in images]; q.N=len(q.F); q.suite(q.N); s.N=q.N
        s.bl=[]; r=random.Random(4); x=.7
        while x<60: s.bl.append(x); x+=r.uniform(2,4.2)
    def image(s,hip,HP,CH,HD,pieds,mains):
        hip=np.array(hip,float); f=dict(hip=hip,HP=HP,CH=CH,HD=HD,leg={},arm={})
        for side,sg in(('Left',1),('Right',-1)):
            an,yaw,pit,pol=pieds[side]; an=np.array(an,float); a=hip+HP@np.array([sg*.27,0,0]); L=an-a; l=np.linalg.norm(L); m=min(l,.858); an=a+L/l*m if l>.858 else an; ax=L/l; h=math.sqrt(max(0,.43**2-(m/2)**2)); pol=np.array(pol,float); pol=pol-ax*(pol@ax); pol/=np.linalg.norm(pol)+1e-9
            K=a+(an-a)/2+pol*h; y=R(yaw); p=R(pit-25); f['leg'][side]=(a,K,an,np.array([sin(y)*cos(p),-cos(y)*cos(p),sin(p)]))
            sh=CH@np.array([sg*.33,0,.775]); w,po=mains[side]; d=np.array(w,float)-sh; l=min(np.linalg.norm(d),.868); d/=np.linalg.norm(d); po=np.array(po,float); po=po-d*(po@d); po/=np.linalg.norm(po)+1e-9; f['arm'][side]=(sh,sh+d*l/2+po*math.sqrt(max(0,.44**2-(l/2)**2)),sh+d*l)
        return f
    def jouer(s,i): s.q.jouer(min(s.N-1,max(0,i)))
    def oeil(s): C.view_layer.update(); return s.q.f.matrix_world@V((0,-.9,0))
    def visage(s,t,humeur,cible):
        C.view_layer.update(); d=s.q.f.matrix_world.inverted()@V(cible); gx=math.degrees(math.atan2(d.x,-d.y)); gz=math.degrees(math.asin(max(-1,min(1,d.z/max(1e-6,d.length))))); c=lambda x,l:l*math.tanh(x/l); b=max([max(0,smooth(x-.09,x,t) if t<x else 1-smooth(x+.03,x+.20,t)) for x in s.bl]+[0])
        v={k:0 for k in VIS['neutre']}
        for n,w in humeur.items():
            for k,x in VIS[n].items(): v[k]+=x*w
        s.q.face(t,gx=c(gx,20),gz=c(gz,13),blink=min(1,max(b,v.pop('ferme',0))),wid=.212,tear=.2 if v.pop('larme',0)>.3 else None,**{k:x for k,x in v.items()})
VIS=dict(neutre=dict(smile=.10,cheek=.1,bin=.25,bout=0,lidu=0,open_=0,wide=0,ferme=0,larme=0),sourire=dict(smile=.62,cheek=.38,bin=.40,bout=.15),joie=dict(smile=.62,cheek=.5,bin=.4,bout=.35,open_=.16,wide=.2),triste=dict(smile=-.45,bin=.8,lidu=8),pleure=dict(smile=-.62,bin=1.0,lidu=12,cheek=.25,open_=.05,larme=1),tendre=dict(smile=.48,cheek=.38,bin=.5),paisible=dict(smile=.35,cheek=.3,bin=.45,ferme=1),surpris=dict(bin=.5,bout=.5,wide=.7,open_=.22))
# ---------- gestes de l'enfant : f(t, durée) -> une image ----------
sm5=lambda a,b,t:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,(t-a)/(b-a))))
def e_base(t,z=1.03,lean=0,tete=(0,0,0),av=0): 
    r=sin(t*1.9)*.8; b=sin(t*1.1)*.012; return dict(hip=(b,av,z),HP=rM('X',lean*.3),CH=rM('Z',1.5*sin(t*.9))@rM('X',lean+r),HD=rM('Z',tete[1]+2*sin(t*.7))@rM('X',tete[0]+1.2*sin(t*1.3))@rM('Y',tete[2]))
PD=lambda z=.205,y=0,dx=.0:{'Left':((.20+dx,y,z),6,0,(.1,-1,.1)),'Right':((-.20-dx,y,z),-6,0,(-.1,-1,.1))}
def vers(f,sg,p): return f['CH']@np.array([sg*p[0],p[1],p[2]])
def bras(f,a,b=None): b=b or a; f['mains']={'Left':(vers(f,1,a[0]),f['CH']@np.array([a[1][0],a[1][1],a[1][2]])),'Right':(vers(f,-1,b[0]),f['CH']@np.array([-b[1][0],b[1][1],b[1][2]]))}; return f
LONG=((.50,-.14,.02),(1,.3,0)); TEN=((.34,-.72,.86),(1,.1,-.5)); COU=((.20,-.74,.92),(1,.1,-.2)); MAINS=((.125,-.50,.72),(.02,.1,-1)); YEUX=((.25,-.62,1.28),(1,-.1,-.6)); GENOUX=((.24,-.66,.10),(1,.2,.1))
def mel(a,b,k): return (tuple(x+(y-x)*k for x,y in zip(a[0],b[0])),tuple(x+(y-x)*k for x,y in zip(a[1],b[1])))
def e_debout(t,D,**o): f=e_base(t,tete=o.get('tete',(0,0,0))); f['pieds']=PD(); return bras(f,LONG)
def e_assis(t,D,sol=False,**o):
    z=.36 if sol else .459/ENF+.36; f=e_base(t,z,2,o.get('tete',(4,0,0))); bal=0 if sol else .05*sin(t*2.6)
    f['pieds']={'Left':((.22,-.80,.24),8,55,(.3,0,1)),'Right':((-.22,-.80,.24),-8,55,(-.3,0,1))} if sol else {'Left':((.22,-.74,z-.33+bal),5,5,(.1,-.6,1)),'Right':((-.22,-.74,z-.33-bal),-5,5,(-.1,-.6,1))}; return bras(f,GENOUX)
def e_prier(t,D,**o):
    k=sm5(.1,.8,t) if o.get('debut') else 1; f=e_base(t,.68,6,(16*k,0,0)); f['pieds']={'Left':((.20,.42,.20),0,-62,(.1,-1,-.2)),'Right':((-.20,.42,.20),0,-62,(-.1,-1,-.2))}; return bras(f,mel(GENOUX,MAINS,k))
def e_pleurer(t,D,**o):
    s_=abs(sin(t*5.2))*(.6+.4*sin(t*1.7)); f=e_base(t,1.02+.012*s_,9+1.5*s_,(17+2*s_,0,3)); f['pieds']=PD(); return bras(f,((.20,-.62,.60),(1,0,-.5)),((.20,-.62,.60),(1,0,-.5)))
def e_joie(t,D,**o):
    s_=abs(sin(t*pi/.42)); f=e_base(t,1.0+.10*s_,-3,(-7,0,4*sin(t*4))); p=PD(.205+.07*s_); f['pieds']=p; return bras(f,((.62,-.30,.80+.14*s_),(1,.2,-.6)))
def e_bras(t,D,**o):   # elle court vers le parent à genoux (trois petits pas), tend les bras et le serre
    k=sm5(.75,1.35,t); rec=.95; PS={1:[(-9,rec),(.38,.38),(1.02,0)],-1:[(-9,rec),(.70,0)]}; P_={}
    for sg,nm in((1,'Left'),(-1,'Right')):
        Q=PS[sg]; i=max(j for j,q in enumerate(Q) if q[0]<=t); y=Q[i][1]; z=.205; pit=0
        if i+1<len(Q):
            b,y2=Q[i+1]; l=b-.28
            if t>l: u=(t-l)/.28; e=u*u*(3-2*u); y+=(y2-y)*e; z+=.13*sin(pi*u); pit=-26*sin(pi*min(1,u*1.4))*(1-u)+12*sm5(.6,1,u)
        P_[nm]=((sg*.20,y,z),sg*5,pit,(sg*.1,-1,.12))
    yh=float(np.mean([np.interp(t+d,[.08,.38,.70,1.05],[rec,.66,.17,-.06]) for d in(-.1,-.05,0,.05,.1)])); m=sm5(.05,.25,t)*(1-sm5(.95,1.2,t)); f=e_base(t,1.03-.03*m+.03*m*abs(sin((t-.1)*pi/.32)),5*m+7*k,(-5*m-4*k,0,15*k),yh); f['pieds']=P_; a=mel(LONG,TEN,sm5(.1,.6,t)); return bras(f,mel(a,COU,k))
def e_marcher(t,D,dist=1.5,t0=.15,joie=.5,**o):
    """petits pas vifs, pieds plantés ; dist en mètres"""
    L=dist/ENF; n=max(2,round(L/.56)); pas=L/(n-.4); DT=.37; T=[t0+(k+1)*DT for k in range(n+1)]; X=[pas*(.6+k) for k in range(n)]+[L]; f_={1:[(-9,0)],-1:[(-9,0)]}; sg=1; ev=[]
    for a,x in zip(T,X): f_[sg].append((a,x)); ev.append((sg,a,x)); sg=-sg
    A_=sm5(t0,t0+.3,t)*(1-sm5(T[-1]-.2,T[-1]+.25,t)); P_={}
    for sg,nm in((1,'Left'),(-1,'Right')):
        Q=f_[sg]; i=max(j for j,q in enumerate(Q) if q[0]<=t); a,x=Q[i]; z=.205; pit=0
        if i+1<len(Q):
            b,x2=Q[i+1]; sw=.27; l=b-sw
            if t<l-.11: pit=12*(1-sm5(a,a+.07,t)) if a>0 else 0
            elif t<l: h=sm5(l-.11,l+.05,t); x+=.06*h; z+=.07*h; pit=-34*h
            else: u=(t-l)/sw; e=u*u*(3-2*u)*.6+u*.4; x=x+.05+(x2-x-.05)*e; z+=.07*(1-u)*.9+.13*sin(pi*u); pit=-32*(1-u)**1.5+14*sm5(.5,1,u)
        P_[nm]=((sg*.19,-x,z),sg*5,pit,(sg*.1,-1,.15))
    kx=[t0]+[a+.5*DT for _,a,_ in ev[:-1]]+[T[-1]+.05]; ky=[0]+[x for _,_,x in ev[:-1]]+[L]; hx=np.mean([np.interp(t+d,kx,ky) for d in np.linspace(-.17,.17,9)]); i=max([j for j,e_ in enumerate(ev) if e_[1]<=t]+[-1]); sg=ev[i][0] if i>=0 else -1; u=(t-(ev[i][1] if i>=0 else t0))/DT; u=min(1,max(0,u)); c_=sg*cos(pi*u)*A_; lat=np.mean([np.interp(t+d,[t0]+[a+.5*DT for _,a,_ in ev],[0]+[s*.05 for s,_,_ in ev[:-1]]+[0]) for d in(-.1,0,.1)])
    f=dict(hip=(lat,-hx,1.03-.05*A_-.045*cos(2*pi*u)*A_),HP=rM('Z',-8*c_)@rM('X',3*A_),CH=rM('Z',9*c_)@rM('X',5*A_+2*sin(2*pi*u)*A_),HD=rM('Z',-2*c_)@rM('X',-2.5*cos(2*pi*u)*A_+2)@rM('Y',3*joie*sin(t*5)*A_)); f['pieds']=P_
    def b(sg): s_=-sg*c_; return ((.50,-.16-.34*s_-.1*A_,.06+.10*max(0,s_)+.05*A_),(1,.5,-.1))
    return bras(f,b(1),b(-1))
GE=dict(debout=e_debout,assis=e_assis,prier=e_prier,pleurer=e_pleurer,sauter=e_joie,serrer=e_bras,marcher=e_marcher)
# ---------- gestes des adultes : f(P,a,t,durée) -> pose ----------
CHOIX=dict(P=dict(C=1))
def bas(P,t,ph,z=None,lean=2,tete=(3,0,0),y=0,pieds=None):
    z=z or P.debout-.012; w=.008*sin(t*.9+ph); HP=rz(1.2*sin(t*.5+ph))@ry(-1.0*sin(t*.9+ph)); CH=rx(lean+.8*sin(t*1.7+ph))@rz(bruit(t,ph+2,.8)); HD=rz(tete[1]+bruit(t,ph+1,1.2))@rx(tete[0]+bruit(t,ph+3,.9))@ry(tete[2]); return V((w,y,z)),HP,CH,HD,pieds or {'L':(V((.095,-.02,P.zp)),9,0),'R':(V((-.095,.02,P.zp)),-9,0)}
def lb(P,hip,CH,sg,k=0): return (hip+CH@V((sg*(P.h('upperarm01.L').x+.055),-.05-.02*k,P.h('wrist.L').z*0+(.30-P.a1-P.a2)+.20)),CH@V((-sg*.10,-.28,-1)),V((-sg*1,.1,-.05)),V((sg*.45,.9,-.2)))
def a_debout(P,a,t,D,ph=1,**o): hip,HP,CH,HD,F=bas(P,t,ph,tete=o.get('tete',(3,0,0))); M={'L':lb(P,hip,CH,1),'R':lb(P,hip,CH,-1)}; return P.calc(hip,HP,CH,HD,F,M)
def a_assis(P,a,t,D,ph=1,**o): return assis(P,t,ph,lean=o.get('penche',5),tete=o.get('tete',(6,0,0)),ecart=.11 if a.homme else .085,pieds=.56 if a.homme else .55,z=.575 if a.homme else .56)
def a_lever(P,a,t,D,ph=1,**o): return monter(P,min(1,max(0,(t-.15)/1.25)),t)
def a_asseoir(P,a,t,D,ph=1,**o): return monter(P,1-sm5(.15,1.55,t),t)
def joindre(P,hip,CH,y=-.235,z=.335,fd=(0,-.42,1)):   # mains jointes devant le coeur
    return {sd:(hip+CH@V((sg*.028,y,z)),CH@V((-sg*.02,fd[1],fd[2])),CH@V((-sg*1,-.0,0)),V((sg*1,.25,-.75))) for sd,sg in(('L',1),('R',-1))}
def a_prier(P,a,t,D,ph=1,assise=False,**o):
    if assise: HP=rx(-10); CH=rx(13+.8*sin(t*1.7)); hip=V((0,-.03,.575 if a.homme else .56)); F={'L':(V((.11 if a.homme else .085,-.54,P.zp)),8,0),'R':(V((-.11 if a.homme else -.085,-.56,P.zp)),-8,0)}; g=(V((.18,-1,.5)),V((-.18,-1,.5)))
    else: hip=V((0,0,P.l1+.055)); HP=rx(2); CH=rx(7+.8*sin(t*1.7)); F={'L':(V((.10,P.l2-.02,.085)),0,68),'R':(V((-.10,P.l2-.03,.085)),0,68)}; g=(V((.1,-1,-.9)),V((-.1,-1,-.9)))
    HD=rx(20+bruit(t,ph,.8))@rz(bruit(t,ph+1,.6)); return P.calc(hip,HP,CH,HD,F,joindre(P,hip,CH),gen=g)
def a_pleurer(P,a,t,D,ph=1,**o):   # assis, courbé, épaules secouées, mains serrées
    s_=abs(sin(t*4.6))*(.55+.45*sin(t*1.5+1)); z=.575 if a.homme else .56; hip=V((0,-.03,z)); HP=rx(-4); CH=rx(25+1.6*s_)@rz(1); HD=rx(33+2.0*s_)@rz(3)@ry(2); e=.13 if a.homme else .085; F={'L':(V((e,-.52,P.zp)),8,0),'R':(V((-e,-.54,P.zp)),-8,0)}
    return P.calc(hip,HP,CH,HD,F,{'L':(V((.035,-.45,z+.175)),V((-.55,-.6,.35)),V((-.7,.2,-.6)),V((.9,.2,-.5))),'R':(V((-.035,-.44,z+.165)),V((.55,-.6,.35)),V((.7,.2,-.6)),V((-.9,.2,-.5)))},gen=(V((.18,-1,.5)),V((-.18,-1,.5))))
def a_marcher(P,a,t,D,ph=1,dist=2.,t0=.1,**o):
    """chaque pied posé reste à sa place ; dist en mètres"""
    s0=.62 if a.homme else .50; n=max(2,round(dist/s0+.4)); pas=dist/(n-.4); DT=.50; SW=.37; T=[t0+(k+1)*DT for k in range(n+1)]; X=[pas*(.6+k) for k in range(n)]+[dist]; e=.088 if a.homme else .065; PA={'L':[(-9,V((e,0,0)),5)],'R':[(-9,V((-e,0,0)),-5)]}; LV={'L':[],'R':[]}; ev=[]; sd='L'
    for k_,x in zip(T,X): sg=1 if sd=='L' else -1; PA[sd].append((k_,V((sg*e,-x,0)),sg*4)); LV[sd].append(k_-SW); ev.append((sg,k_,x)); sd='R' if sd=='L' else 'L'
    F={s:pied_gen(P,s,t,PA,LV) for s in 'LR'}; m=ease((t-t0)/.35)*(1-ease((t-T[-1]+.25)/.45)); kx=[t0]+[q[1]+.5*DT for q in ev[:-1]]+[T[-1]+.08]; ky=[0]+[q[2]-.02 for q in ev[:-1]]+[dist]; f_=lambda u:float(np.interp(u,kx,ky)); hx=sum(f_(t+d) for d in np.linspace(-.22,.22,11))/11
    lat=sum(float(np.interp(t+d,[t0]+[q[1]+.5*DT for q in ev],[0]+[q[0]*.030 for q in ev[:-1]]+[0])) for d in np.linspace(-.15,.15,7))/7; i=max([j for j,q in enumerate(ev) if q[1]<=t]+[-1]); sg=ev[i][0] if i>=0 else -1; u=min(1,max(0,(t-(ev[i][1] if i>=0 else t0))/DT)); cad=sg*cos(pi*u)*m; rl=sg*sin(pi*u)*m
    hip=V((lat,-hx,P.debout-.014-m*(.026+.016*cos(2*pi*u)))); HP=rz(-7*cad)@ry(-2.2*rl)@rx(2*m); CH=rz(6*cad)@ry(1.3*rl)@rx(3+.8*sin(t*1.7)); HD=rz(bruit(t,2,.8))@rx(4+bruit(t,1,.6)); M={}
    for s,g in(('L',1),('R',-1)): s_=-g*cad; w=lb(P,hip,CH,g); b=V(w[0])+V((0,-.16*s_,.035*abs(s_)+.02*max(0,s_))); M[s]=(b,V((-g*.12,-.30-.35*max(0,s_),-1)),w[2],w[3])
    return P.calc(hip,HP,CH,HD,F,M,gen=(V((.06,-1,.1)),V((-.06,-1,.1))))
def pied_gen(P,sd,t,PA,LV):
    global PAS_D,LEVE; o=(PAS_D,LEVE); PAS_D,LEVE=PA,LV; r=pied_d(P,sd,t); PAS_D,LEVE=o; return r
def dos(a):   # profondeur du dos, mesurée sur le vêtement au repos
    if not hasattr(a,'dosy'): a.dosy=max([v.co.y for x in a.o if x.type=='MESH' and ('sweater' in x.name or 'cardigan' in x.name or x is a.body) for v in x.data.vertices if abs(v.co.z-a.zc)<.06 and abs(v.co.x)<.12]+[.1]); print('dos',round(a.dosy,3),flush=True)
    return a.dosy
def sur_dos(b,x,dz,e=.030): B=b.rig.data.bones['spine01']; return b.rig.matrix_world@b.pb['spine01'].matrix@B.matrix_local.inverted()@V((x,dos(b)+e,b.zc+dz))
def a_serrer(P,a,t,D,ph=1,autre=None,**o):   # deux adultes debout, face à face
    k=ease((t-.35)/1.0); b=.6*sin(t*1.25)*k; A=a.homme; rc=.13; st=lambda l,d:ease((t-l)/d); up_=lambda l,d:.045*sin(pi*min(1,max(0,(t-l)/d))); HP=rz(b); hip,_,_,_,F=bas(P,t,ph,tete=(0,0,0)); hip=V((.008*sin(t*1.25)*k,rc*(1-ease((t-.1)/.95))-.035*k,P.debout-.014-.012*sin(pi*min(1,max(0,(t-.1)/1.0))))); F={'L':(V((.095,-.02+rc*(1-st(.12,.40)),P.zp+up_(.12,.40))),9,0),'R':(V((-.095,.02+rc*(1-st(.58,.40)),P.zp+up_(.58,.40))),-9,0)}; CH=rx(1+(7 if A else 2)*k+.8*sin(t*1.7))@ry((2 if A else 3)*k)@rz(b); HD=rz((-16 if A else 34)*k)@rx((15 if A else 2)*k)@ry((-7 if A else -14)*k)
    q={'L':(lb(P,hip,CH,1)),'R':(lb(P,hip,CH,-1))}; c={}
    for s,g in(('L',1),('R',-1)):
        w=loc(a,sur_dos(autre,-g*(.10 if A else .12),(.07 if g>0 else -.09) if A else (.02 if g>0 else -.05))); c[s]=(w,V((-g*1,-.12,.15 if A else .35)),V((0,1,0)),V((g*1,.1,-.55)))
    op={s:(V((g*.34,-.34,P.debout+.34)),V((-g*.2,-1,.2)),V((-g*1,0,0)),V((g*1,.3,-.6))) for s,g in(('L',1),('R',-1))}; k1=ease((t-.1)/.55); k2=ease((t-.65)/.75)
    M={s:tuple(V(q[s][i]).lerp(V(op[s][i]),k1).lerp(V(c[s][i]),k2) for i in range(4)) for s in 'LR'}; return P.calc(hip,HP,CH,HD,F,M)
def a_accueillir(P,a,t,D,ph=1,enfant=None,**o):   # à genoux, ouvre les bras puis serre l'enfant (debout à 42 cm devant)
    k=ease((t-.85)/.65); hip=V((0,-.02*k,P.l1+.055)); HP=rx(3); CH=rx(5+9*k+.8*sin(t*1.7))@rz(1.2*sin(t*1.2)*k); HD=rz(-13*k)@rx(4+5*k)@ry(-13*k); F={'L':(V((.10,P.l2-.02,.085)),0,68),'R':(V((-.10,P.l2-.03,.085)),0,68)}; M={}
    for s,g in(('L',1),('R',-1)): op=(V((g*.33,-.40,hip.z+.28)),V((-g*.15,-1,.25)),V((-g*1,0,.2)),V((g*1,.3,-.6))); c=(loc(a,enfant.R.matrix_world@V((-g*.20,.44,1.03+(.52 if g>0 else .18)))),V((-g*1,-.05,.1)),V((0,1,0)),V((g*1,0,-.5))); M[s]=tuple(V(op[i]).lerp(V(c[i]),k) for i in range(4))
    return P.calc(hip,HP,CH,HD,F,M,gen=(V((.1,-1,-.9)),V((-.1,-1,-.9))))
GA=dict(debout=a_debout,assis=a_assis,lever=a_lever,asseoir=a_asseoir,prier=a_prier,pleurer=a_pleurer,marcher=a_marcher,serrer=a_serrer,accueillir=a_accueillir)
# ---------- jupe vivante : elle suit les jambes à chaque image ----------
def jupe_vive(a,m,a_genoux=False,o=None,n=110,m_=54):
    h=lambda b:V(a.pb[b].head); L,R_=h('upperleg01.L'),h('upperleg01.R'); hp=(L+R_)/2; kl,kr,al,ar=h('lowerleg01.L'),h('lowerleg01.R'),h('foot.L'),h('foot.R'); kn,an=(kl+kr)/2,(al+ar)/2; X=(L-R_).normalized(); up=(V(a.pb['spine05'].tail)-hp).normalized() if 'spine05' in a.pb else V((0,0,1)); up=(up+V((0,0,1))).normalized()
    f=(kn-hp).normalized(); g=(an-kn).normalized(); cr_=lambda d:(lambda y:y.normalized())(X.cross(d)*-1); fr=lambda d:(lambda y:y if y.dot(V((0,-1,.25)))>0 else -y)(cr_(d)); ec=lambda u,v,y:abs((u-v).dot(y))/2; la=lambda u,v:abs((u-v).dot(X))/2
    if a_genoux: 
        c=V((hp.x,(kn.y+an.y)/2-.02,.02)); F=V((0,-1,0)); dp=(an.y-kn.y)/2+.09; S_=[(hp+up*.150,X,fr(-up),.100,.064),(hp+up*.135,X,fr(-up),.126,.088),(hp+up*.07,X,fr(-up),.166,.122),(hp+V((0,0,-.05)),X,F,.195,.145),(hp.lerp(c,.45)+V((0,-.02,0)),X,F,.200,.165),(V((c.x,c.y-.01,.13)),X,F,.215,dp*.92),(V((c.x,c.y,.030)),X,F,.245,dp+.03)]
    else:
        y1,y2=fr(f),fr(g); ym=(y1+y2).normalized(); y0=(fr(-up)+y1).normalized(); asis=max(0,min(1,(f.dot(V((0,-1,0)))-.2)/.6)); fl=lambda x,y:x+(y-x)*asis
        S_=[(hp+up*.150,X,fr(-up),.100,.064),(hp+up*.135,X,fr(-up),.126,.088),(hp+up*.07,X,(fr(-up)*2+y1).normalized(),.166,.122),(hp.lerp(kn,.22),X,y0.lerp(y1,.5).normalized(),.192,fl(.145,.118)),(hp.lerp(kn,.55),X,y1,.125+la(kl,kr)*.9,fl(.130,.092)+ec(kl,kr,y1)*.5),(hp.lerp(kn,.88),X,y1,.110+la(kl,kr),fl(.120,.078)+ec(kl,kr,y1)),(kn+ym*.03*asis,X,ym,.105+la(kl,kr),fl(.122,.080)+ec(kl,kr,ym)),(kn.lerp(an,.22)+y2*.03*asis,X,y2,.118+la(kl,kr)*.5+la(al,ar)*.5,fl(.130,.095)+max(ec(kl,kr,y2),ec(al,ar,y2)*.5)),(kn.lerp(an,.46),X,y2,.135+la(al,ar),fl(.145,.125)+ec(al,ar,y2)*.7),(kn.lerp(an,.68),X,y2,.150+la(al,ar),.160+ec(al,ar,y2)*.8)]
    K=len(S_); cr=lambda p0,p1,p2,p3,t:p1+(p2-p0)*.5*t+(p0*2-p1*5+p2*4-p3)*.5*t*t+(p1*3-p0-p2*3+p3)*.5*t**3; vs=np.zeros((m_*n,3)); th=2*pi*np.arange(n)/n; ct,st=np.cos(th),np.sin(th); ex=np.sign(ct)*abs(ct)**.8; ey=np.sign(st)*abs(st)**.8
    for j in range(m_):
        u=j/(m_-1)*(K-1); i=min(K-2,int(u)); t=u-i; q=[cr(S_[max(0,i-1)][z],S_[i][z],S_[i+1][z],S_[min(K-1,i+2)][z],t) for z in range(5)]; v=j/(m_-1); x,y=np.array(q[1].normalized()),np.array(q[2].normalized()); pl=(.0025+.020*v**2.2)*np.sin(th*11+1.3*np.sin(th*2)+v*1.2)+.008*v*np.sin(th*5+2); w=np.array(q[0])+x*(ex*(q[3]+pl))[:,None]+y*(ey*(q[4]+pl))[:,None]; w[:,2]=np.maximum(w[:,2],.012+.004*np.sin(th*7)); vs[j*n:(j+1)*n]=w
    if o is None:
        me=bpy.data.meshes.new('jupe'); me.from_pydata([tuple(v) for v in vs],[],[(j*n+q,j*n+(q+1)%n,(j+1)*n+(q+1)%n,(j+1)*n+q) for j in range(m_-1) for q in range(n)]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('jupe',me); C.collection.objects.link(o); d=o.modifiers.new('s','SOLIDIFY'); d.thickness=.004; me.materials.append(m); o.parent=a.rig
    else: o.data.vertices.foreach_set('co',vs.ravel()); o.data.update()
    return o
def rentrer(a,z):   # le gilet tombe par-dessus la ceinture de la jupe
    for x in a.o:
        if x.type=='MESH' and x is not a.body and ('sweater' in x.name or 'cardigan' in x.name) and not x.hide_render:
            g=x.vertex_groups.new(name='surjupe')
            for v in x.data.vertices:
                k=ease((z+.07-v.co.z)/.07) if abs(v.co.x)<.24 else 0
                if k>0: g.add([v.index],k,'REPLACE')
            m=x.modifiers.new('sj','DISPLACE'); m.strength=.030; m.mid_level=0; m.vertex_group='surjupe'; print('gilet',x.name,len(x.data.vertices),flush=True)
# ---------- visages des adultes, avec larmes ----------
def visage_adulte(a,t,humeur,cible):
    C.view_layer.update(); _suivre(a); _cou(a); d=a.T.f.matrix_world.inverted()@V(cible); h_=math.degrees(math.atan2(d.x,-d.y)); v_=math.degrees(math.asin(max(-1,min(1,d.z/max(1e-6,d.length))))); c=lambda x,l:l*math.tanh(x/l); b=max([max(0,smooth(x-.09,x,t) if t<x else 1-smooth(x+.03,x+.20,t)) for x in a.bl]+[0]); v={k:0 for k in VIS['neutre']}
    for n,w in humeur.items():
        for k,x in VIS[n].items(): v[k]+=x*w
    T=a.T; la=v.pop('larme'); b=max(b,v.pop('ferme')); T.q.face(t,gx=c(h_,24)+.4*sin(t*7.1+a.ph),gz=c(v_,13),blink=min(1,b),wid=.225 if T.who=='R' else .21,tear=.2 if la>.3 else None,**v)
    if T.barbe: jo=max(0,v['smile'])*.060+v['cheek']*.02; T.barbe.data.vertices.foreach_set('co',(T.b0+T.bn*(T.bk*jo)[:,None]+np.array([0,0,1.])*(T.bk*jo*.6-T.bm*v['open_']*.05)[:,None]).ravel()); T.barbe.data.update()
# ---------- décors ----------
SALLE=.657   # la chambre de l'enfant ramenée en mètres (porte de 2,05 m)
def chambre():
    G=enfant_atelier(); av=set(bpy.data.objects); src=open('../toon/scene3.py').read(); src=src[src.index('shot=A[1]'):src.index('# ---- jeu')]; G['A']=['x','P1','0','x','x']; G['sys']=sys; os.environ.setdefault('W','720'); exec(compile(src,'chambre','exec'),G); W_=empty((0,0,0)); W_.scale=(SALLE,)*3
    C.view_layer.update()
    for o in set(bpy.data.objects)-av-{W_}:
        if o.parent is None: o.parent=W_
        if o.type=='LIGHT': o.data.energy*=SALLE**2
    light('AREA',(.4,-2.4,2.6),26,(1,.84,.68),1.6,target=(.5,.5,.8)); G['OUR'].location=(-3.0/1,2.0,1.35); return lambda t:G['neige'](t+3)
def salon_(chaud):
    pbr(WALL,'painted_plaster_wall',.5,(1.75,1.38,1.02),.18,gris=True); T=salon(chaud); light('AREA',(-.2,-2.6,2.7),22,(1,.86,.70),2.6,target=(0,.3,.9)); light('AREA',(-1.9,1.5,2.5),16,(1,.70,.42),.6,target=(-.3,0,1.0)); return T
PLACES=dict(salon={'canapé gauche':(-.76,0),'canapé milieu':(0,0),'canapé droite':(.74,0),'tapis':(0,-.95),'entrée':(-2.3,-1.3)},chambre={'tapis':(.45,.35),'lit':(-1.35,1.45),'devant le lit':(-.95,.55),'fenêtre':(1.05,1.6),'porte':(-.9,1.6)})
COR={'Grace':'R','Daniel':'N'}
def joue(p):
    """prépare un plan : décor, personnages, caméra ; rend la fonction qui met tout à l'instant t"""
    li=p['lieu']; D=p['duree']; TD=chambre() if li=='chambre' else salon_(p.get('lumiere',.6)); G={}; NI=int(D*24)+4; ici=lambda q:V((*(PLACES[li][q] if isinstance(q,str) else q),0))
    pos={n:ici(g['place']) for n,g in p['gens'].items()}
    def cap_(n,g):   # vers où il est tourné (degrés, 0 = face à la caméra)
        q=g.get('tourne',0)
        if isinstance(q,str): d=pos[q]-pos[n]; return math.atan2(d.x,-d.y)
        if 'vers' in g: d=ici(g['vers'])-pos[n]; return math.atan2(d.x,-d.y)
        return R(q)
    for n,g in p['gens'].items():
        o=dict(g.get('options',{})); tr=cap_(n,g); 
        if 'vers' in g: o['dist']=(ici(g['vers'])-pos[n]).length
        if n in COR:
            a=Acteur(COR[n],pos[n],tr,3 if n=='Grace' else 5); P=Pose(a); a.zc=P.h('upperarm01.L').z-.10; n=='Grace' and rentrer(a,P.m0.z+.055); G[n]=dict(a=a,P=P,f=GA[g['fait']],o=o,g=g,j=None); print(n,'debout',round(P.debout,3),'épaule',round(P.h('upperarm01.L').z,3),'oeil',round(a.rig.data.bones['eye.L'].head_local.z,3),flush=True)
        else: f=GE[g['fait']]; a=Enfant(pos[n]+V((0,0,o.pop('haut',0))),tr,[f(i/24,D,**o) for i in range(NI)]); G[n]=dict(a=a,f=f,o=o,g=g)
    oeil=lambda n:G[n]['a'].oeil() if n not in COR else _eye(G[n]['a'])
    c=p['camera']; put=cam((0,-1,1),(0,1,1),c.get('zoom',45),c.get('flou',3.2)); S.view_settings.view_transform='AgX'
    noms=[c['sur']] if isinstance(c['sur'],str) else c['sur']; REP=[]
    def u(t,mesure=False):
        TD(t)
        for n,q in G.items():
            if n in COR:
                a=q['a']; o=dict(q['o']); 
                if 'autre' in o: o['autre']=G[o['autre']]['a']
                if q['g']['fait']=='accueillir': o['enfant']=[z['a'] for m_,z in G.items() if m_ not in COR][0]
                q['P'].appliquer(q['f'](q['P'],a,t,D,ph=a.ph,**o)); dg=q['o'].get('doigts',{'prier':3,'serrer':5,'accueillir':6,'pleurer':38}.get(q['g']['fait'],22)); doigts(a,'L',dg); doigts(a,'R',dg); C.view_layer.update()
                if n=='Grace': q['j']=jupe_vive(a,OLIVE,q['g']['fait']in('accueillir',) or (q['g']['fait']=='prier' and not o.get('assise')),q['j'])
            else: q['a'].jouer(int(round(t*24)))
        C.view_layer.update()
        for n,q in G.items():
            g=q['g']; w=g.get('regarde',[0,-4,1]); w=oeil(w) if isinstance(w,str) else V(w); h=g.get('visage','neutre'); h={h:1} if isinstance(h,str) else h
            if isinstance(h,list): k=smooth(h[2],h[3],t); h={h[0]:1-k,h[1]:k} if h[0]!=h[1] else {h[0]:1}
            (visage_adulte if n in COR else lambda a,*z:a.visage(*z))(q['a'],t,h,w)
        if mesure: return [oeil(n) for n in noms]
        k=ease(t/D); w=noms; m=V([key([(D*j/(len(REP)-1),sum(e[x_] for e in r)/len(r)) for j,r in enumerate(REP)],t) for x_ in range(3)]); hx=max(max(abs(e.x-sum(q.x for q in r)/len(r)) for e in r) for r in REP); zh=max(e.z for r in REP for e in r)+.22
        # cadrage automatique : tout le monde entre dans l'image
        HH={'gros':.30,'moyen':.60,'large':max(.80,zh/2+.06)}[c['cadre']]; HH=max(HH,(hx+(.20 if c['cadre']=='gros' else .44))*16/9); HH*=c.get('marge',1); cz=zh/2-.02 if c['cadre']=='large' else {'gros':m.z-.05,'moyen':zh-.02-min(HH,.60)*.80}[c['cadre']]; f0=c.get('zoom',{'gros':65,'moyen':50,'large':35}[c['cadre']]); d=HH*f0/18
        an=R(c.get('angle',0)+c.get('tourne',0)*(k-.5)); tg=V((m.x+c.get('decale',0),m.y,cz+c.get('vise',0))); l=tg+V((d*sin(an),-d*cos(an),c.get('hauteur',{'gros':.10,'moyen':.25,'large':.35}[c['cadre']]))); lim=(3.0,4.2) if li=='salon' else (3.7,4.2)
        q_=min(1,*[(L-tg_*(1 if x>=0 else -1))/abs(x) if abs(x)>1e-6 else 9 for L,tg_,x in((lim[0],tg.x,l.x-tg.x),(lim[1],-tg.y,tg.y-l.y))]); l=tg+(l-tg)*q_; d=(l-tg).length; S.camera and None; put(l,tg,m); S.camera.data.lens=(18*d/HH)*(1+c.get('avance',.08)*k)
    for j in range(5):   # repérage : où sont les visages pendant le plan, pour une caméra douce
        for _ in range(2): r_=u(D*j/4,True)
        REP.append([V(e) for e in r_])
    return u
for k_ in PL: SC[k_]=(lambda p:lambda:joue(p))(PL[k_])
if __name__=='__main__' or 1:
    if '--r' in A: A[2]=','.join(str(i) for i in range(int(A[2].split(',')[0]),int(PL[A[1]]['duree']*24),int(A[2].split(',')[1])))
    exec(FIN)
