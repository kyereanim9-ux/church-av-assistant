# Marche d'enfant : petits pas vifs, pieds plantés au sol, accroupissement, câlin (temps en secondes)
_src=open('vivant7.py').read(); _a=_src.index("        pied=min("); _b=_src.index("    def jouer("); exec("def _suite(s,N):\n"+_src[_a:_b])
def Rm(ax,d): return np.array(Matrix.Rotation(R(d),3,ax))
SX,SY,SZ=.94,.29,.29; XF=SX-.66; PAS=.47; DT=.31
T_ARR=3.05   # dernier appui
TB0,TB1,TP,TR1=4.45,5.02,5.22,5.95   # descend, en bas, prend, debout
def sm(a,b,t): x=min(1,max(0,(t-a)/(b-a))); return x*x*x*(x*(6*x-15)+10)
VD=[1,1.07,.95,1.03,.93,1.06,.97]; VP=[1,.94,1.07,.92,1.10,.96,1.03]
def appuis():
    """[(côté,t,x)] : le dernier pas ramène les deux pieds côte à côte"""
    L=[]; t=T_ARR; x=XF; sg=1; L.append((sg,t,x)); k=0
    while t>-1.6:
        t-=DT*(1.12 if k==0 else 1)*VD[k%7]; sg=-sg; x-=(0 if k==0 else (PAS*.72 if k==1 else PAS))*VP[k%7]; L.append((sg,t,x)); k+=1
    return L[::-1]
AP=appuis()
def pied(sg,t):
    """cheville, tangage"""
    Q=[(a,x) for s,a,x in AP if s==sg]; y=SY+sg*.115; i=max([j for j,(a,_) in enumerate(Q) if a<=t]+[0]); a,x=Q[i]; z=.160
    if i==len(Q)-1:
        h=sm(TB0+.1,TB1,t)-sm(TP+.05,TR1-.15,t); return np.array([x+.03*h,y,z+.05*h]),-16*h
    b,x2=Q[i+1]; sw=.62*DT*1.15; l=b-sw; 
    if t<l-.12: d=sm(a,a+.07,t); return np.array([x,y,z]),12*(1-d)
    if t<l: h=sm(l-.12,l+.06,t); return np.array([x+.06*h,y,z+.07*h]),-34*h
    u=(t-l)/sw; h0=sm(-.12,.06,t-l); xs=x+.06*h0; e=u*u*(3-2*u)*.6+u*.4; k=min(1,(x2-x)/.9); return np.array([xs+(x2-xs)*e,y-sg*.02*sin(pi*u),z+.07*h0*(1-u)+(.10+.07*k)*sin(pi*u)**1.0*(1-.25*u)]),-34*h0*(1-u)**1.5+14*sm(.5,1,u)
# bassin : passe au-dessus de chaque appui
_tt=np.arange(-1.6,9,1/96); _kt=[a+.225 for _,a,_ in AP]; _kx=[x for _,_,x in AP]; _kt[-1]=T_ARR+.02; _bx=lisse(np.interp(_tt,_kt,_kx)[:,None],9)[:,0]; _by=lisse(np.interp(_tt,_kt[:-1]+[T_ARR+.25],[sg*.035 for sg,_,_ in AP[:-1]]+[0])[:,None],7)[:,0]
def ph(t):   # phase du pas : 0 à l'appui, 1 au suivant, côté d'appui
    T=[a for _,a,_ in AP]; i=max([j for j,a in enumerate(T) if a<=t]+[0]); 
    return (1.0,AP[-1][0]) if i>=len(T)-1 else ((t-T[i])/(T[i+1]-T[i]),AP[i][0])
def enfant(g,N):
    Y=Rm('Z',90); g.F=[]; g.N=N; am=lambda t:1-sm(T_ARR-.25,T_ARR+.22,t)
    def corps(t):
        u,sg=ph(t); A=am(t); b=sm(TB0,TB1,t)-sm(TP,TR1,t); ant=exp(-((t-TB0+.02)/.10)**2)*.0; c=sm(TP+.35,TR1+.25,t)
        sw=sg*cos(pi*u)*A    # pied gauche devant -> +1 ; le bras droit avance alors
        bal=sin((t-TR1)*2.3)*sm(TR1,TR1+.5,t); joie=sm(3.2,3.45,t)*(1-sm(3.95,4.3,t)); reb=abs(sin((t-3.2)*pi/.30))*joie*.055 if t>3.2 else 0
        x=np.interp(t,_tt,_bx)+.03*joie-.12*b; y=SY+np.interp(t,_tt,_by)+.055*bal; z=.935-.050*cos(2*pi*u)*A+.055*(1-A)+reb-.45*b-.012*abs(bal)
        r=-sg*sin(pi*u)*5.5*A
        HP=Y@Rm('Z',8*sw*-1+5*bal)@Rm('Y',r+3*bal)@Rm('X',3*A+16*b); CH=Y@Rm('Z',5*sw+7*bal)@Rm('Y',-r*.75+2.5*bal)@Rm('X',3*A+2*sin(2*pi*u)*A+41*b+7*joie-3*c)
        HD=Y@Rm('Z',3*sw+5*bal)@Rm('Y',r*.8+5*joie*sin(t*4)+c*(9+4*bal))@Rm('X',7*A-2.2*cos(2*pi*u)*A+26*b*(1-.35*sm(TB1,TP,t))+12*(1-A)*(1-sm(TR1-.4,TR1,t))*(1-b)+10*c)
        return np.array([x,y,z]),HP,CH,HD,sw,A,b,c,joie,bal
    def nounours(t,hip,CH):
        c_=hip+np.array([0,0,.05])+CH@np.array([0,-.395,.29]); k=sm(TP+.02,TR1+.05,t); m=np.array([SX,SY,SZ]); p=m+(c_-m)*k; p[0]-=.05*sin(pi*k); p[2]+=.05*sin(pi*k); return p,k
    g.nou=[]
    for i in range(N):
        t=i/24; hip,HP,CH,HD,sw,A,b,c,joie,bal=corps(t); _,_,CHr,HDr,swr,*_=corps(t-.045)   # tête et bras suivent avec un petit retard
        f=dict(hip=hip,HP=HP,CH=CH,HD=HDr*.0+HDr,leg={},arm={})
        for side,sg in(('Left',1),('Right',-1)):
            a=hip+HP@np.array([sg*HX,0,0]); an,pit=pied(sg,t); L=an-a; l=np.linalg.norm(L); m=min(l,.858); h=math.sqrt(max(0,.43**2-(m/2)**2)); ax=L/l; pol=np.array([1,sg*(.10+.55*b),.15]); pol=nrm(pol-ax*(pol@ax)); K_=a+L/2+pol*h
            yaw=R(6*sg+12*b*sg); q=R(pit-25); toe=np.array([cos(q)*cos(yaw),cos(q)*sin(yaw),sin(q)]); f['leg'][side]=(a,K_,an,toe)
            sh=CH@np.array([sg*SHX,0,SHZ])
            def vers(w,pole):
                d=w-sh; l=min(np.linalg.norm(d),.682); ax=nrm(d); pl=nrm(pole-ax*(pole@ax)); return sh+ax*l/2+pl*math.sqrt(max(0,LB**2-(l/2)**2)),sh+ax*l
            # balancé opposé aux jambes, coude souple
            s_=-sg*swr; al=R(3+13*s_*A+14*joie); fl=al+R(24+6*max(0,s_)*A+40*joie); ou=.34+.20*A+.10*joie; u_=CH@nrm(np.array([sg*ou,-sin(al),-cos(al)])); v_=CH@nrm(np.array([sg*(ou-.22-.25*joie),-sin(fl),-cos(fl)])); e=sh+u_*LB; w=e+v_*LB
            n,kn=nounours(t,hip,CH); tg=n-hip+np.array([-.03,sg*.215,.02]); 
            if t<TP: tg=np.array([SX-.04,SY+sg*(.215+.16*(1-sm(TB1-.1,TP-.03,t))),SZ+.03+.10*(1-sm(TB1-.15,TP-.05,t))])-hip
            kr=sm(TB0-.02,TB1,t); e2,w2=vers(tg,CH@np.array([sg*1.,.35,-.35])); e=e+(e2-e)*kr; w=w+(w2-w)*kr
            kc=sm(TP+.30,TR1+.10,t); e3=CH@np.array([sg*.42,-.17,.37]); w3=CH@np.array([sg*.17,-.515,.37 if sg>0 else .25]); e=e+(e3-e)*kc; w=w+(w3-w)*kc; f['arm'][side]=(sh,e,w)
        g.F.append(f); n,kn=nounours(t,hip,CH); g.nou.append((n,kn))
    _suite(g,N)
def doudou4(g,i):
    n,k=g.nou[i]; OUR.location=V(n); q0=Euler((0,0,R(90+180-180))).to_quaternion(); q1=Matrix(g.F[i]['CH']).to_quaternion()@Euler((0,0,pi)).to_quaternion(); q0=Euler((R(4),0,R(-90))).to_quaternion(); OUR.rotation_quaternion=q0.slerp(q1,ease(min(1,k*1.0)))
