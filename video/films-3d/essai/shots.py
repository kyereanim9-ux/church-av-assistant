def A():
    corridor(13); g,e=girl(); g.location=(-.05,1.35,0); teddy((-.25,1.37,.20),(R(8),0,R(180)),.95)
    light('AREA',(0,-1.5,2.4),30,COLD,1.4,target=(0,1.3,.6)); put=cam((0,-1,1),(0,2,.8),38,2.0)
    sh=box((.1,5.0,.8),(.35,.2,1.6),BLACK)
    def u(t):
        k=t/6; put(mixv((.16,-1.55,.95),(.08,-.75,.86),ease(k)),(0,2.2,.86),(0,1.35,.9)); sh.location.x=.35+.55*sin(t*1.5); e.rotation_euler=(R(3+1.5*sin(t*1.1)),0,R(4*sin(t*.7))); g.scale=(1,1,1+.004*sin(t*2))
    return u
def D():
    corridor(13); g,e=girl(True); g.location=(0,2.2,0); g.rotation_euler=(0,0,R(-6)); teddy((-.27,2.42,0),(0,0,R(150)),1)
    light('AREA',(.55,3.45,1.0),9,WARM,.35,target=(0,2.2,.5)); light('AREA',(-.3,.2,2.2),16,COLD,1.0,target=(0,2.1,.5)); light('AREA',(-.6,2.9,1.6),1.6,COLD,.6,target=(0,2.2,.5)); put=cam((0,0,1),(0,2,.5),46,2.0)
    def u(t):
        k=ease(t/12.5); put(mixv((.20,3.46,.60),(.13,3.20,.57),k),mixv((-.02,2.2,.46),(0,2.2,.52),k),(0,2.35,.56)); e.rotation_euler=(R(-9-3*sin(t*.8)),0,R(2*sin(t*.5))); g.scale=(1,1,1+.007*sin(t*2.2)); tears(t); talk(0,'E',t)
    return u
def _duo(who):
    D_,wz,wh=kitchen(21,24); man=who=='M'
    light('POINT',(0,.45,1.80),30,WARM,.06); light('AREA',(-.7 if man else .7,-.2,1.7),9,WARM,.5,target=(0,1.1,1.4)); light('AREA',(.42,1.8,1.6),16,COLD,.8,target=(0,1.1,1.4))
    a,e=adult(who,(-.08 if not man else .06,1.12,.36 if not man else .33),R(14 if not man else -14),arm='down',smile=False,tear=not man)
    sx=1 if not man else -1; s,up=shadow((0,1.5,0),1); put=cam((0,-1,1),(0,1,1),50,2.0)
    def u(t):
        k=ease(t/5); q=ease(t/2.2); s.location=mixv((sx*.75,1.62,-.10),(sx*.25,1.50 if man else 1.74,-.12),q); s.rotation_euler=(R(5),R(-sx*9*q),R(sx*20)); s.scale=(1.0,1.0,1.0); up(t)
        put(mixv((0,-.42,1.50),(sx*.04,-.24,1.50),k),(sx*.05,1.1,1.47),(0,.98,1.5)); e.rotation_euler=(R(9+4*q),0,R(-sx*(5+7*q))); tears(t,.2); man and talk(0,'M',t); rain_at(D_,t,wz,wh)
    return u
def G(): return _duo('G')
def H(): return _duo('M')
def I():
    D_,wz,wh=kitchen(23,41); light('POINT',(0,.45,1.80),40,WARM,.06); light('AREA',(0,-.6,1.7),13,WARM,.8,target=(0,1.0,1.4)); K=light('AREA',(.42,1.8,1.6),14,COLD,.8,target=(0,1.1,1.4)); B=light('AREA',(0,1.85,2.0),1,(1,.75,.45),.9,target=(0,1.0,1.4))
    m,me=adult('M',(-.5,1.0,.33),R(80),arm='join',smile=False,tear=True); w,we=adult('G',(.5,1.0,.36),R(-80),arm='join',smile=False,tear=True); put=cam((0,-1,1),(0,1,1),46,2.2); s,up=shadow((0,1.7,0),1.15)
    def u(t):
        k=ease((t-3.6)/2.6); d=.325-.11*k; m.location.x=-d; w.location.x=d; me.rotation_euler=(R(4+10*k),0,R(3)); we.rotation_euler=(R(4+10*k),0,R(-3)); z=ease(t/14)
        put(mixv((0,-.95,1.42),(0,-.45,1.47),z),(0,1.0,1.44),(0,.95,1.5)); tears(t,.13); talk(0,'M',t); talk(1,'G',t); rain_at(D_,t*.6,wz,wh); f=ease((t-4)/3.5); s.location=(0,1.72+.0*f,-.25-1.9*f); s.hide_render=f>=1; up(t); B.data.energy=1+26*ease((t-4.5)/4)
    return u
def B():
    D_,wz,wh=kitchen(21,10); plate((0,.36,.785),covered=True); 
    for x,r in((-.26,0),(.26,0)): box((x,.36,.789),(.014,.19,.005),mat('inox',(.7,.7,.72),.25,metal=1))
    bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=.035,depth=.12,location=(.3,.62,.845)); g=mat('verre',(.8,.9,1),.05); g.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value=1; setm(C.object,g)
    light('POINT',(0,.45,1.80),42,WARM,.06); light('AREA',(.42,1.8,1.6),14,COLD,.8,target=(0,.4,.8)); s,up=shadow((.9,1.55,0),1.0); put=cam((0,-1,1),(0,1,1),40,1.8)
    def u(t):
        k=ease(t/6); put(mixv((-.42,-1.25,1.18),(-.26,-.9,1.10),k),(.06,.9,1.05),(0,.36,.82)); rain_at(D_,t,wz,wh); s.location=mixv((1.05,1.62,-.15),(.33,1.25,-.05),ease((t-.6)/5)); up(t)
    return u
def _door():
    box((0,.05,1.05),(1.0,.05,2.1),DOOR); 
    for z,hh in((.45,.6),(1.6,.8)): box((-.05,.02,z),(.62,.014,hh),DOOR,bev=.01)
    box((.42,.018,1.02),(.05,.012,.22),BRASS,bev=.006); cap((.42,.02,1.05),(.42,-.045,1.05),.011,.011,BRASS); lv=cap((.42,-.045,1.05),(.29,-.045,1.05),.0115,.010,BRASS)
    box((.60,.03,1.2),(.1,.16,2.6),DOOR); box((1.2,.1,1.3),(1.1,.1,2.7),WALL,bev=0)
def _arm():
    h=hand(); e=empty((0,0,0)); sl=fuse([cap((0,-.012,.118),(-.03,-.03,.36),.047,.066,COAT),cap((-.03,-.03,.36),(-.12,-.06,.70),.066,.10,COAT)],COAT,.008,8); cu=fuse([cap((0,-.006,.098),(0,-.012,.122),.041,.043,NAVY)],NAVY,.004,3)
    par([h,sl,cu],e); return e
def C_():
    _door(); e=_arm(); light('AREA',(-1.0,-1.1,1.9),26,WARM,.5,target=(.35,0,1.05)); light('AREA',(1.2,-.9,1.3),7,COLD,.6,target=(.35,0,1.05)); put=cam((0,-1,1),(0,0,1),60,2.4)
    def u(t):
        k=ease(t/1.1); e.location=mixv((.22,-.32,1.16),(.355,-.045,1.052),k); e.rotation_euler=(R(18*(1-k)),0,0); q=t/3.4; put(mixv((-.02,-.95,1.20),(.06,-.80,1.16),q),(.33,0,1.10),(.355,-.06,1.06))
        if k>=1: e.location.x+=.0008*sin(t*31)
    return u
def E():
    _door(); e=_arm(); light('AREA',(-1.0,-1.1,1.9),26,WARM,.5,target=(.35,0,1.05)); light('AREA',(1.2,-.9,1.3),7,COLD,.6,target=(.35,0,1.05)); put=cam((0,-1,1),(0,0,1),60,2.4)
    def u(t):
        k=ease((t-2.0)/2.2); tr=.0016*sin(t*27)*(t<2.0); e.location=V((.355+tr,-.045,1.052+tr*.6))+V((-.045,-.055,-.19))*k; e.rotation_euler=(R(5*k),0,R(-3*k)); q=t/4.8; put(mixv((.10,-.72,1.13),(.06,-.80,1.12),q),(.33,0,1.07),(.355,-.06,1.06))
    return u
def F():
    D_,wz,wh=kitchen(23,55); plate((0,.36,.785)); box((0,.45,.37),(1.30,.80,.72),mat('nappe',(.30,.09,.05),.95,bump=.3,bs=200,sheen=.1),bev=.03); light('POINT',(0,.40,1.78),46,WARM,.07); light('AREA',(0,-1.6,1.9),16,(1,.7,.45),1.2,target=(0,.6,1)); light('AREA',(.42,1.8,1.6),10,COLD,.8,target=(0,.4,.8))
    m,me=adult('M',(-.47,.92,0),R(24)); w,we=adult('G',(.47,.92,0),R(-24)); g,ge=girl(); g.rotation_euler=(0,0,pi); g.location=(0,1.02,.16)
    put=cam((0,-1,1),(0,1,1),42,2.6)
    def u(t):
        k=ease(t/8); put(mixv((0,-1.15,1.36),(0,-1.75,1.46),k),(0,.8,1.12),(0,.85,1.1)); rain_at(D_,t*.4,wz,wh)
        me.rotation_euler=(R(6+2*sin(t*1.3)),R(5),R(20+3*sin(t*.8))); we.rotation_euler=(R(6+2*sin(t*1.2+1)),R(-5),R(-20+3*sin(t*.7+1))); ge.rotation_euler=(R(3*sin(t*1.7)),R(4*sin(t*1.1)),0)
    return u
SHOTS={'G':G,'H':H,'I':I,'A':A,'B':B,'C':C_,'D':D,'E':E,'F':F}
