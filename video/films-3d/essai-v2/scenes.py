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
        m.face(t,{'pleure':1-.6*smooth(4,7,t),'tendre':smooth(4.5,7,t)*.6},mixv(em+V((.3,-.05,-.4)),eg+V((0,-.02,0)),smooth(3,4,t)),lid=smooth(8.2,8.8,t),tears=3,tstart=.2)
        g.face(t,{'triste':.5*(1-smooth(4,7,t)),'tendre':.4+.6*smooth(3,6,t)},em,lid=smooth(8.5,9.1,t),tears=2,tstart=1.5)
        n=m.rig.matrix_world@m.pb['neck01'].head
        g.hand('R',mixv((.10,1.12,1.0),n+V((-.10,.10,.02)),smooth(.8,2.6,t))); g.hand('L',mixv((.35,1.2,.9),n+V((-.02,.13,.0)),smooth(.8,2.6,t))); m.hand('L',(.30,1.22,1.12)); m.hand('R',(.12,.90,.92))
        B.data.energy=1+22*smooth(4,8,t); z=ease(t/12); mid=(em+eg)/2; put(mixv((.02,-.12,1.58),(.035,.02,1.59),z),mid+V((.02,0,-.06)),mid+V((0,-.03,0))); r(t)
    return u
LV={k:None for k in('S1','S2','S3M','S3G')}
if os.path.exists('plan.json'):
    PL=json.load(open('plan.json')); LV={k:sum((levres(i,s,PL['dur'][k[:2]]) for i,s in v),np.zeros((int(PL['dur'][k[:2]]*48)+48,6))) for k,v in PL['lev'].items()}
SC=dict(S1=S1,S2=S2,S3=S3)
