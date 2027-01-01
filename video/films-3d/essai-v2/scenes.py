def cuisine(h,m,warm=26):
    D_,wz,wh=kitchen(h,m); light('POINT',(0,.45,1.80),warm,WARM,.10); return lambda t:rain_at(D_,t*.6,wz,wh)
def S1():
    r=cuisine(23,40); a=Acteur('M',(-.62,1.05,0),R(28),2); a.lip=LV['S1']; light('AREA',(.35,-.1,1.75),10,WARM,.5,target=(-.55,.95,1.6)); light('AREA',(.42,1.8,1.7),16,COLD,.7,target=(-.6,1.0,1.6)); put=cam((0,-1,1),(0,1,1),62,2.0); eh=a.eye(); a.hand('L',eh+V((.25,.1,-.85))); a.hand('R',eh+V((-.32,-.05,-.85)))
    def u(t):
        k=smooth(.3,1.3,t); a.head(key([(0,16),(.4,16),(1.3,-1),(3,1),(5,5)],t),key([(0,-10),(1.3,6),(5,9)],t),3*sin(t*.8)); a.face(t,{'triste':1-k*.6,'choc':k*.55,'pleure':smooth(2.2,4,t)*.45},mixv((-.45,.3,.9),(.55,-.05,1.60),k),tears=3,tstart=1.2)
        put(mixv((-.02,.16,1.62),(-.08,.26,1.62),ease(t/5)),eh+V((.02,0,-.045)),eh+V((0,-.08,0))); r(t)
    return u
def S2():
    r=cuisine(23,40); a=Acteur('G',(.36,1.12,0),R(-24),5); a.lip=LV['S2']; light('AREA',(-.5,-.1,1.7),9,WARM,.5,target=(.3,1.0,1.55)); light('AREA',(.8,1.7,1.8),14,COLD,.6,target=(.3,1.0,1.55)); put=cam((0,-1,1),(0,1,1),62,2.0); eh=a.eye(); a.hand('R',eh+V((-.02,-.17,-.30))); a.hand('L',eh+V((.28,-.05,-.8)))
    def u(t):
        k=smooth(.2,1.2,t); a.head(key([(0,2),(1.5,4),(5,1)],t),-6+3*sin(t*.6),key([(0,0),(2,-7),(5,-9)],t)); a.face(t,{'triste':.7,'choc':(1-k)*.4,'pleure':smooth(1.5,3.6,t)*.55,'tendre':smooth(2.5,4.5,t)*.4},(-.55,-.05,1.66),tears=4,tstart=.4)
        put(mixv((-.02,.16,1.53),(.02,.26,1.53),ease(t/5)),eh+V((-.02,0,-.045)),eh+V((0,-.08,0))); r(t)
    return u
def S3():
    r=cuisine(23,41); m=Acteur('M',(-.20,1.02,0),R(78),2); g=Acteur('G',(.20,1.02,0),R(-76),5); m.lip=LV['S3M']; g.lip=LV['S3G']; light('AREA',(-.1,-.35,1.8),9,WARM,.7,target=(0,1.0,1.5)); light('AREA',(.42,1.8,1.7),16,COLD,.8,target=(0,1.0,1.5)); B=light('AREA',(0,1.85,2.1),1,(1,.75,.45),.9,target=(0,1.0,1.5)); put=cam((0,-1,1),(0,1,1),62,2.4)
    def u(t):
        k=smooth(1.2,3.6,t); d=.25-.085*k; m.rig.location.x=-d; g.rig.location.x=d; C.view_layer.update()
        m.head(key([(0,20),(3.2,17),(6,22)],t),key([(0,6),(3.4,0)],t),key([(0,0),(4,4)],t)); g.head(key([(0,-8),(3.6,-10),(6,-7)],t),key([(0,-4),(3.4,0)],t),key([(0,0),(4,-4)],t))
        em=m.eye(); eg=g.eye()
        m.face(t,{'pleure':1-.6*smooth(4,7,t),'tendre':smooth(4.5,7,t)*.6},mixv(em+V((.3,-.05,-.4)),eg+V((0,-.02,0)),smooth(3,4,t)),lid=smooth(10.0,10.7,t),tears=3,tstart=.2)
        g.face(t,{'triste':.5*(1-smooth(4,7,t)),'tendre':.4+.6*smooth(3,6,t)},em,lid=smooth(10.3,11.0,t),tears=2,tstart=1.5)
        n=m.rig.matrix_world@m.pb['neck01'].head
        g.hand('R',mixv((.10,1.12,1.0),n+V((-.10,.10,.02)),smooth(.8,2.6,t))); g.hand('L',mixv((.35,1.2,.9),n+V((-.02,.13,.0)),smooth(.8,2.6,t))); m.hand('L',(.30,1.22,1.12)); m.hand('R',(.12,.90,.92))
        B.data.energy=1+22*smooth(4,8,t); z=ease(t/12); mid=(em+eg)/2; put(mixv((.02,-.12,1.58),(.035,.02,1.59),z),mid+V((.02,0,-.06)),mid+V((0,-.03,0))); r(t)
    return u
def lum(pos,e,col,size,tgt): return light('AREA',pos,e,col,size,target=tgt)
def bras(a,k=0):   # bras le long du corps
    r=a.rig; h=a.eye().z-r.location.z; q=r.rotation_euler.z; 
    for s,x in(('L',1),('R',-1)):
        p=V((x*h*.15,-h*.10,h*.53)); p.rotate(Euler((0,0,q))); a.hand(s,r.location+p); a.fingers(s,18)
def HK():
    D_,wz,wh=kitchen(23,38); plate((0,.36,.785),covered=True)
    for x in(-.26,.26): box((x,.36,.789),(.014,.19,.005),mat('inox',(.7,.7,.72),.25,metal=1))
    light('POINT',(0,.45,1.80),24,WARM,.06); lum((.42,1.8,1.6),14,COLD,.8,(0,.4,.8)); put=cam((0,-1,1),(0,1,1),50,1.6)
    def u(t): k=ease(t/6); put(mixv((-.30,-.75,1.10),(-.12,-.38,1.02),k),(.02,.42,.86),(0,.30,.83)); rain_at(D_,t,wz,wh)
    return u
def AA():
    corridor(13); e=Acteur('E',(-.03,1.45,0),R(180),7); bras(e); lum((0,-1.5,2.4),34,COLD,1.4,(0,1.3,.6)); lum((-.5,2.6,1.6),5,COLD,.6,(0,1.4,1)); put=cam((0,-1,1),(0,2,.8),52,2.0); sh=box((.1,5.0,.8),(.35,.2,1.6),BLACK)
    def u(t):
        put(mixv((.16,-1.1,1.12),(.08,-.40,1.02),ease(t/6)),(0,2.2,1.06),(0,1.4,1.0)); sh.location.x=.35+.55*sin(t*1.5); e.head(6+2*sin(t*1.1),3*sin(t*.7),2*sin(t*.5)); e.face(t,{'triste':1},(0,3.4,.9))
    
    return lambda t:u(t)
def P1():
    r=cuisine(23,30); m=Acteur('M',(-.31,1.08,0),R(62),2); g=Acteur('G',(.31,1.02,0),R(-66),5); bras(m); bras(g); m.lip=LV['P1M']; g.lip=LV['P1G']; lum((-.1,-.5,1.9),11,WARM,.7,(0,1.0,1.5)); lum((.42,1.8,1.7),16,COLD,.8,(0,1.0,1.5)); s,up=shadow((0,1.62,0),1); put=cam((0,-1,1),(0,1,1),50,2.6)
    n=g.rig.matrix_world@g.pb['neck01'].head
    def u(t):
        m.head(key([(0,6),(3.9,4),(4.8,16),(8,20)],t),key([(0,-4),(3.9,-2),(4.9,14),(8,18)],t),0); g.head(key([(0,-6),(1,-8),(3,-5),(7,-3)],t),4*sin(t*1.3),key([(0,0),(1.5,3),(3,-2)],t))
        em=m.eye(); eg=g.eye(); m.face(t,{'triste':.6,'colere':.35},mixv(eg,em+V((.2,-.4,-.3)),smooth(3.9,4.7,t))); g.face(t,{'colere':.75,'triste':.5*smooth(3,6,t)},em)
        g.hand('R',mixv(n+V((-.06,-.10,-.45)),n+V((-.16,-.14,-.16)),smooth(.5,1.2,t)*(1-.7*smooth(2.8,3.8,t)))); s.location=(.02,1.68,-1.5+1.32*smooth(2,6.5,t)); up(t); mid=(em+eg)/2; put(mixv((.05,-.58,1.62),(.05,-.40,1.62),ease(t/8)),mid+V((.05,0,-.05)),mid); r(t)
    return u
def _solo(who):
    r=cuisine(23,32); man=who=='M'; sx=-1 if man else 1; a=Acteur(who,(sx*.10,1.10,0),R(sx*-10),3 if man else 6); bras(a); a.lip=LV['P3'] if man else None
    lum((-.6 if man else .6,-.2,1.8),8,WARM,.5,(0,1.1,1.5)); lum((.42,1.8,1.7),14,COLD,.8,(0,1.1,1.5)); s,up=shadow((0,1.5,0),1); put=cam((0,-1,1),(0,1,1),58,2.0); eh=a.eye()
    def u(t):
        q=ease(t/2.2); s.location=mixv((-sx*.80,1.70,eh.z-1.74),(-sx*.24,1.56,eh.z-1.72),q); s.rotation_euler=(R(5),R(sx*9*q),R(-sx*20)); up(t)
        a.head(key([(0,4),(2.5,14),(5,18)],t),sx*key([(0,0),(3,-8)],t),sx*key([(0,0),(3,5)],t)); a.face(t,{'triste':1,'pleure':.55*smooth(1.5,4,t)},eh+V((sx*.25,-.9,-.35*smooth(.5,2.5,t))),tears=2,tstart=1.6)
        put(mixv((0,-.12,eh.z+.02),(0,.02,eh.z+.01),ease(t/5)),eh+V((-sx*.05,0,-.05)),eh+V((0,-.08,0))); r(t)
    return u
def P2(): return _solo('G')
def P3(): return _solo('M')
def _main(tient):
    _door(); m=Acteur('M',(.25,-.56,0),R(152),4); m.fingers('R',20); lum((-1.0,-1.1,1.9),22,WARM,.5,(.35,0,1.05)); lum((1.3,-1.0,1.5),12,COLD,.6,(.35,0,1.05)); lum((.5,-1.4,1.9),10,WARM,.5,(.35,0,1.05)); lum((.72,-.75,1.25),5,WARM,.35,(.36,-.08,1.05)); put=cam((0,-1,1),(0,0,1),55,2.4)
    def u(t):
        if tient: k=ease(t/1.3); p=mixv((.42,-.36,.98),(.425,-.085,1.075),k); c=22+38*k; pp=mixv((1.02,-.80,1.30),(.94,-.72,1.26),t/4)
        else: k=ease((t-2.0)/2.2); tr=.0016*sin(t*27)*(t<2); p=mixv((.425+tr,-.085,1.075+tr),(.40,-.33,.95),k); c=60-38*k; pp=mixv((.86,-.66,1.22),(.96,-.78,1.24),t/5)
        m.hand('R',p); m.hand('L',(-.25,-.75,.75)); m.fingers('R',c); put(pp,(.33,-.12,1.06),(.36,-.10,1.06))
    return u
def C_(): return _main(True)
def E_(): return _main(False)
def D():
    corridor(13); a=Acteur('E',(0,2.2,-.42),R(6),7); a.lip=LV['D']; eh=a.eye(); lum((.55,3.0,eh.z+.5),1,WARM,.35,eh); lum((.55,1.5,eh.z+.35),7,WARM,.4,eh); lum((-.55,1.2,eh.z+.5),7,COLD,.8,eh); lum((-.5,3.0,eh.z+.5),7,COLD,.5,eh); put=cam((0,0,1),(0,2,.5),56,2.0)
    def u(t):
        a.hand('L',eh+V((.040,-.150,-.215))); a.hand('R',eh+V((-.040,-.150,-.225))); a.fingers('L',62); a.fingers('R',62)
        a.head(key([(0,13),(5,9),(8,14),(13,16)],t),2*sin(t*.5),3*sin(t*.4)); a.face(t,{'triste':.9,'pleure':.5*smooth(5,9,t)},eh+V((0,-.7,-.3)),lid=1-.55*smooth(4.6,5.1,t)*(1-smooth(6.4,6.9,t)),tears=3,tstart=5.2)
        put(eh+mixv((-.10,-.90,.02),(-.05,-.70,-.01),ease(t/13)),eh+V((0,0,-.085)),eh+V((0,-.08,0)))
    return u
def K():
    r=cuisine(23,50); a=Acteur('E',(.17,1.02,0),R(-74),7); g0=a.eye(); m=Acteur('M',(-.19,1.02,0),R(74),2); m.rig.location.z=g0.z-m.eye().z+.07; C.view_layer.update(); m.lip=LV['K']; em=m.eye(); lum((-.1,-.3,g0.z+.45),17,WARM,.7,(0,1.0,g0.z)); lum((.42,1.8,g0.z+.4),13,COLD,.8,(0,1.0,g0.z)); put=cam((0,-1,1),(0,1,1),58,2.4); bras(a)
    n=a.rig.matrix_world@a.pb['neck01'].head
    def u(t):
        k=smooth(.2,1.6,t); m.hand('R',(-.02,.80,g0.z-.45)); m.hand('L',(.0,.85,g0.z-.45)); m.head(key([(0,8),(2,3),(6,6)],t),0,key([(0,0),(3,5)],t)); a.head(key([(0,10),(2.4,-4),(6,-2)],t),0,key([(0,0),(3,-5)],t))
        e1=m.eye(); e2=a.eye(); m.face(t,{'pleure':.55,'tendre':.7*smooth(1.5,4,t)},e2,tears=2,tstart=1); a.face(t,{'triste':.8*(1-smooth(3.5,5.5,t)),'tendre':.9*smooth(3.5,5.5,t)},mixv(e1+V((.1,-.2,-.3)),e1,smooth(1.2,2.2,t)),tears=1,tstart=2)
        mid=(e1+e2)/2; put(mid+mixv((.02,-.98,.07),(.02,-.84,.06),ease(t/7)),mid+V((.02,0,.0)),mid); r(t)
    return u
def F():
    r=cuisine(23,55,34); plate((0,.36,.785)); lum((0,-1.6,1.9),9,WARM,1.2,(0,.6,1.1)); lum((0,-.9,1.28),9,WARM,1.0,(0,1.0,1.25)); lum((.42,1.8,1.7),10,COLD,.8,(0,.9,1.2)); m=Acteur('M',(-.36,1.10,-.42),R(20),2); g=Acteur('G',(.36,1.10,-.30),R(-20),5); a=Acteur('E',(0,1.0,.13),0,7); put=cam((0,-1,1),(0,1,1),46,2.8)
    for x in(-.2,.2): box((x,.36,.789),(.014,.19,.005),mat('inox',(.7,.7,.72),.25,metal=1))
    for p,x in((m,-.36),(g,.36),(a,0)):
        for s,q in(('L',.10),('R',-.10)): p.hand(s,(x*.75+q*(.7 if p is a else 1),.74,.835)); p.fingers(s,30)
    def u(t):
        em,eg,ea=m.eye(),g.eye(),a.eye(); k=smooth(2,3.4,t)
        m.head(key([(0,8),(3,13),(7.5,10)],t),key([(0,16),(2.5,24),(7.5,20)],t),-5+2*sin(t*.8)); g.head(key([(0,10),(3.5,12),(7.5,8)],t),key([(0,-20),(4,-26),(7.5,-22)],t),5-2*sin(t*.7)); a.head(2+3*sin(t*1.2),key([(0,-16),(2.5,-16),(3.8,14),(7,14)],t),4*sin(t*1.0))
        m.face(t,{'joie':1.2},ea+V((.0,-.22,.02))); g.face(t,{'joie':1.2},ea+V((.0,-.22,.02))); a.face(t,{'joie':1.1},mixv(em+V((.30,-.60,-.16)),eg+V((-.30,-.60,-.16)),smooth(2.5,3.8,t)))
        put(mixv((0,-.62,1.40),(0,-1.15,1.45),ease(t/8)),(0,.8,1.12),(0,.95,1.2)); r(t)
    return u
def X():
    D_,wz,wh=kitchen(19,5); light('POINT',(0,.45,1.80),24,WARM,.10); a=Acteur('D',(-.06,1.14,0),R(8),9); bras(a); a.lip=LV['X']; eh=a.eye(); lum((-.55,-.2,1.85),10,WARM,.6,eh); lum((.42,1.8,1.75),14,(1,.62,.40),.8,eh); put=cam((0,-1,1),(0,1,1),58,2.0)
    def u(t):
        k=smooth(3.4,4.4,t); a.head(key([(0,10),(3.4,8),(4.4,0),(11,1)],t),key([(0,14),(3.4,12),(4.4,-3),(11,-5)],t),3*sin(t*.6)); a.face(t,{'triste':.35*(1-k),'tendre':.3,'joie':.35+.5*smooth(6.5,9.5,t)},mixv(eh+V((.5,-.7,-.35)),(0,-1.6,eh.z),k))
        put(mixv((.02,-.12,eh.z+.01),(.0,.10,eh.z),ease(t/11)),eh+V((.02,0,-.05)),eh+V((0,-.08,0)))
    return u
sc=lambda k:{'S3M':'S3','S3G':'S3','P1M':'P1','P1G':'P1'}.get(k,k)
LV={k:None for k in('S1','S2','S3M','S3G','P1M','P1G','P3','D','K','X')}
if os.path.exists('plan.json'):
    PL=json.load(open('plan.json')); LV={k:sum((levres(i,s,PL['dur'][sc(k)]) for i,s in v),np.zeros((int(PL['dur'][sc(k)]*48)+48,6))) for k,v in PL['lev'].items()}
SC=dict(HK=HK,AA=AA,P1=P1,P2=P2,P3=P3,C=C_,D=D,E=E_,S1=S1,S2=S2,S3=S3,K=K,F=F,X=X)
