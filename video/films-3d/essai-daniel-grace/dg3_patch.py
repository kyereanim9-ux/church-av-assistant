s=open('an/dg2.py').read()
def r(a,b,n=None):
    global s
    c=s.count(a); assert c and (n is None or c==n),(c,a[:80]); s=s.replace(a,b)
# --- contacts mesurés
r("def loc(a,p):","""CD,CG,CM,CK=[json.load(open(f'contact_{q}.json')) if os.path.exists(f'contact_{q}.json') else None for q in 'DGMK']; LIB=[None]; CG['dL']=[min(20,x) for x in CG['dL']]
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
def loc(a,p):""",1)
r("def grace(P,t,tete=(12,16,-3),lat=8,mains=None): return","def grace(P,t,tete=(12,16,-3),lat=8,mains=None):\n    mains=mains or {'L':tuple(V(x) for x in CG['L']),'R':tuple(V(x) for x in CG['R'])}\n    return",1)
# assis
r("assis(pd,t,1,lean=12,tete=(20,-10,2),lat=-4)","assis(pd,t,1,lean=12,tete=(20,-10,2),lat=-4,mains=M_D())",1)
r("[doigts(a,s_,c) for a,s_,c in((g,'L',22),(g,'R',18),(d,'L',26),(d,'R',20))]","mains_G(g,t); mains_D(d,t)",1)
r("lat=lerp_(-4,8,k)))","lat=lerp_(-4,8,k),mains=M_D()))",1)
r("doigts(d,'L',26); doigts(d,'R',20); doigts(g,'L',22); doigts(g,'R',18)","mains_G(g,4+t); mains_D(d,4+t)",1)
# se lever : les mains poussent sur les cuisses, puis glissent dehors et pendent le long du corps
a=s.index("    for sd,sg in(('L',1),('R',-1)):\n        s_=-sg*cad"); b=s.index("    g0=V((.12,-1,.1)).lerp",a)
s=s[:a]+"""    for sd,sg in(('L',1),('R',-1)):
        s_=-sg*cad; qq=ease((t-LACHE-(.05 if sg<0 else 0))/.50); dehors=sin(pi*qq)
        b=V((hip.x,hip.y,0))+Y@V((sg*(.262+.035*dehors),-.035-.17*s_-.03*m-.05*dehors,0)); b.z=z-.145+.030*abs(s_)+.02*max(0,s_)+.05*dehors
        M[sd]=(b,Y@V((-sg*.10,-.28-.35*max(0,s_),-1)),Y@V((-sg*1,.15,-.05)),Y@V((sg*.45,.9,-.2)),*cuisse_(sd,1-qq))
"""+s[b:]
r("def lever_marcher(P,t):","LACHE=.66\ndef lever_marcher(P,t):",1)
r("[doigts(a,s_,c) for a,s_,c in((g,'L',22),(g,'R',18),(d,'L',24),(d,'R',24))]","mains_G(g,6.5+t); kd=ease((t-LACHE)/.45); main5(d,'L',mixe(CD['dL'],PEND,kd),t,2); main5(d,'R',mixe(CD['dR'],PEND,kd),t,6)",1)
# à genoux : la main gauche reste posée sur sa cuisse
r("return P.calc(hip,HP,CH,HD,F,{'L':L_,'R':R_}","return P.calc(hip,HP,CH,HD,F,{'L':LIB[0] or (*L_,tuple(V(q) for q in CK['L']),ease((b-.35)/.5)),'R':R_}",1)
# main dans la main
a=s.index("def mains_grace("); b=s.index("def daniel_genou(",a)
s=s[:a]+"""def mains_grace(pg,g,k,t,sup=0):
    \"\"\"k 0 : sur ses genoux ; 1 : sa main droite posée dans la sienne, d'un seul geste doux\"\"\"
    a=[V(x) for x in CG['R']]; b=[V(x) for x in CM['R']]; lv=V((0,0,.105*sin(pi*min(1,k)**.62)+sup)); q=tuple(a[i].lerp(b[i],k)+(lv if i==0 else V((0,0,0))) for i in range(4)); return {'L':tuple(V(x) for x in CG['L']),'R':q}
def tenir(g,d,kg,kd,t=0):   # kg : ses doigts se posent ; kd : le pouce de Daniel se referme doucement
    main5(g,'L',CG['dL'],t,1); main5(g,'R',mixe(CG['dR'],CM['dR'],kg),t,4,.6); main5(d,'L',CK['dL'],t,2); main5(d,'R',[CM['pouce'][1]*kd,9,10,11,12],t,0,0); d.pb['finger1-1.R'].rotation_euler.z=R(CM['pouce'][0]*kd)
"""+s[b:]
r("[doigts(a,s_,c) for a,s_,c in((g,'L',22),(g,'R',18),(d,'L',22),(d,'R',8))]","mains_G(g,9+t); main5(d,'L',CK['dL'],t,2); main5(d,'R',[0,9,10,11,12],t,0,0)",1)
r("doigts(g,'L',22); ten(g,14,6,smooth(.75,1.25,t)); doigts(d,'L',22); ten(d,6,17,smooth(.95,1.45,t))","tenir(g,d,smooth(.5,1.15,t),smooth(1.15,1.75,t),12+t)",1)
r("doigts(g,'L',22); ten(g,14,6,1); doigts(d,'L',22); ten(d,6,17,1)","tenir(g,d,1,1,14+t)",2)
r(".022*(1-smooth(1.0,1.5,t))","0",1)
open('an/dg3.py','w').write(s); j=open('jeu4.py').read(); assert 'an/dg2.py' in j; open('jeu5.py','w').write(j.replace('an/dg2.py','an/dg3.py'))
print('ok')
