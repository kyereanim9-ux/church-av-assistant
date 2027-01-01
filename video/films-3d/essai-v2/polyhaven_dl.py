import json,os,sys,urllib.request as U
from concurrent.futures import ThreadPoolExecutor as P
def g(u): return U.urlopen(U.Request(u,headers={'User-Agent':'Mozilla/5.0 blender-film'}),timeout=40).read()
def sv(a):
    u,p=a; os.makedirs(os.path.dirname(p),exist_ok=True)
    if not os.path.exists(p): open(p,'wb').write(g(u))
T=['rectangular_parquet','wood_table_001','painted_plaster_wall','beige_wall_001','knitted_fleece','jersey_melange','rough_linen','wool_boucle']
M=['potted_plant_04','painted_wooden_cabinet','brass_pot_01','ceramic_vase_02','wooden_bowl_01','lemon','hanging_picture_frame_01','wooden_cutting_board','pot_enamel_01','tea_set_01','decorative_book_set_01','painted_wooden_chair_01','potted_plant_02']
J=[]
def one(x):
    k,n=x; f=json.loads(g('https://api.polyhaven.com/files/'+n)); o=[]
    if k=='t':
        r='2k'
        for a,b in(('Diffuse','d'),('Rough','r'),('nor_gl','n')):
            if a in f: o.append((f[a][r]['jpg']['url'],f'tex/{n}_{b}.jpg'))
    else:
        if 'gltf' not in f: print('sans gltf',n,list(f)); return o
        q=f['gltf']['1k']['gltf']; o.append((q['url'],f'mod/{n}/{n}.gltf'))
        for p,z in q['include'].items(): o.append((z['url'],f'mod/{n}/{p}'))
    return o
with P(8) as e: J=sum(e.map(one,[('t',x) for x in T]+[('m',x) for x in M]),[]); list(e.map(sv,J))
print(len(J))
