# mesure : de combien les doigts de Grace entrent dans la main de Daniel
import sys; sys.argv=['x','M1','0','x/','1','100']
s=open('jeu4.py').read(); s=s[:s.index('shot,fr,out')]; exec(s)
from mathutils.bvhtree import BVHTree
T,g,d,pg,pd=couple(.5)
def peau_(a,sd):
    b=a.body; nm={x.index:x.name for x in b.vertex_groups}; 
    return [o for o in a.o if o.name.startswith(('N_corps','R_corps')) and o.type=='MESH']
dg=C.evaluated_depsgraph_get()
def main_mesh(a,sd):
    b=a.body; dg.update(); e=b.evaluated_get(dg); m=e.to_mesh(); gi={x.index:x.name for x in b.vertex_groups}; ok=set(i for i,n in gi.items() if n.endswith('.'+sd) and n.startswith(('wrist','finger','metacarpal'))); M=b.matrix_world
    who=[max(((w.weight,w.group) for w in v.groups if gi[w.group].endswith(('.L','.R')) or gi[w.group] in a.rig.data.bones),default=(0,-1))[1] for v in m.vertices]; keep=[w in ok for w in who]
    vs=[M@v.co for v in m.vertices]; fs=[tuple(p.vertices) for p in m.polygons if all(keep[i] for i in p.vertices)]; noms=[gi.get(w,'') for w in who]; e.to_mesh_clear(); return vs,fs,[i for i,k in enumerate(keep) if k],noms
SUP=0
def mesure(k=1,txt=''):
    pg.appliquer(grace(pg,12,tete=(20,-16,3),lat=0,mains=mains_grace(pg,g,k,0,SUP))); pd.appliquer(daniel_genou(pd,d,3,1,1)); POSE_DOIGTS(k); C.view_layer.update()
    v1,f1,k1,n1=main_mesh(g,'R'); v2,f2,k2,n2=main_mesh(d,'R'); B=BVHTree.FromPolygons(v2,f2); r={}; near={}
    for i in k1:
        h=B.find_nearest(v1[i],.06)
        if h[0] is None: continue
        s_=(v1[i]-h[0]).dot(h[1]); q=n1[i].split('.')[0]; dd=h[3]*(1 if s_>0 else -1); r[q]=min(r.get(q,9),dd*1000)
    print(txt,'pire %.1f mm'%min(r.values()),{a:round(b,1) for a,b in sorted(r.items())},flush=True); return r
POSE_DOIGTS=lambda k:None
if __name__=='__main__':
    for t in(.55,.7,.8,.9,1.0,1.1,1.2,1.35,1.5,1.8):
        POSE_DOIGTS=lambda k:(ten(g,14,6,smooth(.75,1.25,t)),ten(d,6,17,smooth(.95,1.45,t))); SUP=.022*(1-smooth(1.0,1.5,t)); mesure(ease(t/1.15),f't={t}')
