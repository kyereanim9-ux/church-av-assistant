# continuité : position caméra/yeux image par image, départ à froid ou à chaud
import re
s=open('jeu.py').read(); i=s.index("for f in (range(fr[0]"); src=s[:i]
src=src.replace("shot,fr,out,SPP,RES=A[1],[int(x) for x in A[2].split(',')],A[3],int(A[4]),int(A[5])","shot,SPP,RES=sys.argv[1],4,1920"); 
exec(compile(src,'j','exec'))
def st(f):
    [(upd(f/FPS),C.view_layer.update()) for _ in range(4)]; c=S.camera; v=[*c.location,*[x*1 for x in c.rotation_euler]]
    for o in C.scene.objects:
        if o.type=='ARMATURE': v+= [*(o.matrix_world@o.pose.bones['head'].head),*(o.matrix_world@o.pose.bones['wrist.R'].head),*(o.matrix_world@o.pose.bones['wrist.L'].head)]
    return np.array(v)
a=st(40); st(0); st(90); b=st(40); n=int(json.load(open('plan.json'))['dur'][shot]*24); T=np.array([st(f) for f in range(0,n)]); d=abs(np.diff(T,axis=0)).max(1); dd=abs(np.diff(T,2,axis=0)).max(1)
print('CONT',shot,'froid/chaud',round(float(abs(a-b).max()),5),'pas max',round(float(d.max()),4),'image',int(d.argmax()),'secousse max',round(float(dd.max()),4),'image',int(dd.argmax()),flush=True)
