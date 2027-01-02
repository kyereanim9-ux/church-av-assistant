# Fabrique les fichiers "7" : vrai corps de petit enfant (buste étroit, cou fin, membres fins, petites mains, visage plus jeune)
import re
def go(src,dst,R):
    t=open(src).read()
    for a,b,*n in R:
        c=t.count(a); assert c>=1,(src,a); 
        if n: assert c==n[0],(src,a,c)
        t=t.replace(a,b)
    open(dst,'w').write(t)
go('perso3.py','perso7.py',[
 ("s.chest=empty((0,0,.0),s.hips); s.hd=empty((0,0,1.18),s.chest)","s.chest=empty((0,0,.0),s.hips); s.hd=empty((0,0,.915),s.chest)"),
 ("ell((0,0,.05),(.60,.46,.36),PYJ),ell((0,0,.45),(.53,.41,.42),PYJ),ell((0,0,.83),(.43,.33,.27),PYJ)],PYJ,.035,14)","ell((0,0,.00),(.315,.25,.22),PYJ),ell((0,-.025,.26),(.30,.25,.30),PYJ),ell((0,0,.52),(.285,.21,.22),PYJ),ell((0,.01,.65),(.265,.155,.10),PYJ)],PYJ,.022,10)"),
 ("nk=capsule((0,0,.90),(0,-.01,1.35),.17,.17,SKIN)","nk=capsule((0,0,.66),(0,-.01,1.08),.105,.10,SKIN)"),
 ("[(sg*.02,-.335,.90),(sg*.16,-.345,.915),(sg*.29,-.24,.985),(sg*.31,-.02,1.03),(sg*.18,.19,1.05),(0,.24,1.05)],[.05,.105,.105,.09,.08,.08]","[(sg*.012,-.165,.700),(sg*.075,-.172,.705),(sg*.140,-.125,.745),(sg*.155,-.01,.775),(sg*.095,.105,.785),(0,.130,.785)],[.022,.046,.048,.042,.038,.038]"),
 ("for z in(.72,.47,.22): y=-.335-.10*(1-((z-.25)/.6)**2); ell((0,y-.02,z),(.045,.025,.045),BTN)","for z in(.56,.36,.16): y=min(-.025-.25*max(0,1-((z-.26)/.30)**2)**.5,-.21*max(0,1-((z-.52)/.22)**2)**.5); ell((0,y+.004,z),(.027,.016,.027),BTN)"),
 ("tube([(.60*sin(a)*1.0,-.455*cos(a),-.13) for a in np.linspace(0,2*pi,17)],[.045]*17","tube([(.283*sin(a),-.226*cos(a),-.10) for a in np.linspace(0,2*pi,17)],[.022]*17"),
 ("ep=ell((sg*.34,0,.775),(.215,.215,.20),PYJ)","ep=ell((sg*.245,.005,.635),(.125,.122,.115),PYJ)"),
 ("cu=ell((0,0,-.01),(.215,.215,.065),PAS)","cu=ell((0,0,-.01),(.118,.118,.036),PAS)"),
 ("m.scale=(1.18,)*3","m.scale=(.80,)*3"),
 ("cf=ell((sg*.25,0,.20),(.262,.262,.07),PAS)","cf=ell((sg*.25,0,.22),(.185,.185,.05),PAS)"),
 # visage : grands yeux plus bas, sourcils fins, petit nez, joues pleines, menton doux
 ("w=.935+.045*exp(-((z+.26)/.34)**2); k=.05*","w=.935+.075*exp(-((z+.30)/.30)**2)-.05*ease((-z-.62)/.38); k=.075*"),
 ("d=dirv(sg*.375,-.005); c=H(d)-d*.048","d=dirv(sg*.385,-.075); c=H(d)-d*.050"),
 ("(.200,.105,.225)","(.222,.113,.252)"),
 ("P(0,-.20,.035),(.108,.085,.088)","P(0,-.285,.026),(.082,.066,.066)"),
 ("(sg*.985,.03,-.12)","(sg*.985,.03,-.19)"),("(sg*1.03,-.055,-.12)","(sg*1.03,-.055,-.19)"),
 ("[.014,.046,.050,.038,.010]","[.010,.027,.031,.024,.007]"),
 ("base=.425+.05*wide","base=.400+.05*wide"),
 ("lo=lerp(-50+24*cheek,-38,blink)","lo=lerp(-54+12*cheek,-38,blink)"),
 ("cz=-.47;","cz=-.525;"),
])
L=[(".27,0,0]","HX,0,0]"),("sg*.33,0,.775","sg*SHX,0,SHZ"),("u*.44","u*LB"),("v*.44","v*LB")]
go('vivant3.py','vivant7.py',[("open('perso3.py').read())","open('perso7.py').read()); HX,SHX,SHZ,LB=.150,.235,.630,.345")]+L+[
 ("lat*sg*.175","lat*sg*.115"),("*k+.205","*k+.160"),("min()))*k+.22","min()))*k+.175"),
 ("math.hypot(q[0]/.80,q[1]/.64)","math.hypot(q[0]/.43,q[1]/.37)"),
 ("[.212,.208,.196,.19,.20]","[.122,.116,.105,.098,.106]"),("[.27,.25,.24,.25]","[.178,.158,.138,.140]"),
 ("(s.co[:,2]+.10)/.60","(s.co[:,2]+.06)/.46"),("(l.z+.10)/.60","(l.z+.06)/.46"),
 ("s.pieds.append(e)","e.scale=(.74,)*3; s.pieds.append(e)"),
 ("V((sg*.03,0,.02))","V((sg*.012,0,.01))"),("A+V((0,0,.02))","A+V((0,0,.01))"),
])
go("scene3.py","scene7.py",[("vivant3.py","vivant7.py"),("sg*.64,-.27,.47","sg*.43,-.18,.35"),("sg*.285,-.665,.40 if sg>0 else .30","sg*.17,-.515,.35 if sg>0 else .24"),("OUR.scale=(1.12,)","OUR.scale=(.92,)")])
t=open('enfant6.py').read()
E=[("vivant3.py","vivant7.py"),("sg*.19;","sg*.115;"),("z=.205","z=.160"),("z=.975","z=.935"),("-.47*b","-.45*b")]+[L[0],L[1]]+[("u_*.44","u_*LB"),("v_*.44","v_*LB"),("e+v_*.44","e+v_*LB")][:2]+[
 (".868)",".682)"),(".44**2","LB**2"),("np.array([0,-.57,.36])","np.array([0,-.395,.29])"),("sg*.62,-.25,.46","sg*.42,-.17,.37"),("sg*.255,-.70,.47 if sg>0 else .33","sg*.17,-.515,.37 if sg>0 else .25"),("sg*.055 for","sg*.035 for"),("*.055*bal","*.055*bal") if "*.055*bal" in t else ("bal","bal")]
go('enfant6.py','enfant7.py',E)
go('plans5b.py','plans7.py',[("scene3.py","scene7.py"),("enfant5.py","enfant7.py"),("g.hd.scale=(.66,)*3","g.hd.scale=(.64,)*3"),("V((0,-.60,.30))","V((0,-.40,.26))")])
# marche vivante : pas jamais tout à fait pareils (durée, longueur, largeur), petit élan au départ
t=open('enfant7.py').read()
a="""        t-=DT*(1.12 if k==0 else 1); sg=-sg; x-=0 if k==0 else (PAS*.72 if k==1 else PAS); L.append((sg,t,x)); k+=1"""
b="""        t-=DT*(1.12 if k==0 else 1)*VD[k%7]; sg=-sg; x-=(0 if k==0 else (PAS*.72 if k==1 else PAS))*VP[k%7]; L.append((sg,t,x)); k+=1"""
assert a in t; t=t.replace(a,b).replace("def appuis():","VD=[1,1.07,.95,1.03,.93,1.06,.97]; VP=[1,.94,1.07,.92,1.10,.96,1.03]\ndef appuis():")
open('enfant7.py','w').write(t)
# caméra d'essai de profil : PROF=1
t=open('plans7.py').read(); a="S.view_settings.exposure+=.40;"; assert a in t
t=t.replace("    C.view_layer.update(); upd(f); S.render","    C.view_layer.update(); upd(f); S.render")
t=t.replace(a,"""
if os.environ.get('PROF'):
    _u=upd
    def upd(f): _u(f); q=ga(V((hp[min(N-1,int(round((T0+f/24)*24)))][0],S0.y,1.45))); cam0(q+V((.25,-3.1,.25)),q,62,9,q)
"""+a); open('plans7.py','w').write(t)
t=open('perso7.py').read(); a="(.283*sin(a),-.226*cos(a),-.10)"; assert a in t; t=t.replace(a,"(.322*sin(a),-.250*cos(a),-.10)").replace("ell((0,0,.00),(.315,.25,.22),PYJ)","ell((0,0,.00),(.335,.265,.20),PYJ)"); open('perso7.py','w').write(t)
t=open('vivant7.py').read(); a="[.178,.158,.138,.140]"; assert a in t; t=t.replace(a,"[.162,.150,.135,.138]"); open('vivant7.py','w').write(t)
t=open('plans7.py').read(); i=t.index("else: g.hd.rotation_quaternion"); j=t.index("cam(",i); k=t.index("\n",j)
t=t[:j]+"w_=ga(V((h[0],h[1],2.3))); cam0((w_+V((.15,0,.05))+V((0,Y+2.0-w_.y,0))).lerp(w_+V((.35,Y+4.9-w_.y,.55)),u),(w_+V((0,0,-.05))).lerp(w_+V((-.10,0,.28)),u),46,5,w_)"+t[k:]
a="V((4.1,-7.6,2.7)).lerp(V((4.0,-6.0,3.1)),u)"; assert a in t; t=t.replace(a,"V((3.6,-6.4,2.5)).lerp(V((3.5,-4.9,2.8)),u)").replace("lerp(1.30,1.80,k)","lerp(1.20,1.62,k)")
open('plans7.py','w').write(t)
# dernier plan : une guirlande chaude derrière elle, pour que le mur ne soit pas vide
t=open('plans7.py').read(); a="S.view_settings.exposure+=.40;"
t=t.replace(a,"""
if shot=='P5':
    w_=ga(V((g.F[0]['hip'][0],g.F[0]['hip'][1],2.3))); AM=mat('ampoule7',(1,.72,.38),.5,emit=9); FIL=mat('fil7',(.05,.07,.06),.8); pt=[]
    for i in range(25): x=w_.x-3.0+i*.25; z=w_.z+1.05-.26*abs(sin(pi*(i%8)/8))+.02*(i%3); pt.append((x,w_.y-3.2,z)); ell((x,w_.y-3.2,z-.05),(.035,.035,.05),AM,n=14)
    tube(pt,[.010]*25,FIL); light((w_.x,w_.y-2.6,w_.z+.9),14,(1,.66,.34),1.5,(w_.x,w_.y-4,w_.z+.4))
"""+a,1); open('plans7.py','w').write(t)
