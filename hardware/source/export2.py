"""STL per part (printing orientation) + csv.  usage: export2.py monolith"""
from monolith import *
import csv,os,collections
k=sys.argv[1]; B=MODELS[k](); O=f'export/{k}/stl'; os.makedirs(O,exist_ok=True)
FIL={'metal':'PLA gunmetal','inkd':'PLA black lettering','shell':'PLA shell colour','core':'PLA black','gloss':'PLA black','rubber':'TPU 95A black','accent':'PLA accent','ink':'PLA lettering','wheelcap':'PLA'}; rows=[]
def score(q):
    n=q.face_normals[:,2]; z=q.triangles_center[:,2]; b=q.area_faces[(n<-.99)&(z<.05)].sum()/100; return q.area_faces[(n<-.72)&(z>.6)].sum()/100,b
pairs=set(n[:-2] for n in B.parts if n.endswith('_L'))
for n,(m,l,c) in B.parts.items():
    best=None
    for r in [(0,0,0),(180,0,0),(90,0,0),(-90,0,0),(0,90,0),(0,-90,0)]:
        q=tm(m.rotate(list(r))); q.apply_translation([-q.bounds[:,0].mean(),-q.bounds[:,1].mean(),-q.bounds[0,2]]); o,b=score(q); s=o-.6*b+(50 if b<.8 else 0)
        if best is None or s<best[0]-1e-6: best=(s,q,o,b)
    _,q,o,b=best; q.merge_vertices(); q.export(f'{O}/{n}.stl'); t=trimesh.load(f'{O}/{n}.stl'); ok=t.is_watertight and t.is_winding_consistent and t.volume>0
    rows.append((n,FIL.get(c,c),*q.extents.round(1),round(m.volume()/1000*(1.21 if c=='rubber' else 1.24)*FILL,1),'yes' if o>1.5 else 'no',len(m.decompose()),ok))
with open(f'export/{k}/print_parts.csv','w',newline='') as f: w=csv.writer(f); w.writerow('part,material,x_mm,y_mm,z_mm,weight_g,supports,bodies,watertight'.split(',')); w.writerows(rows)
print(k,len(rows),'parts; bad:',[r[0] for r in rows if not r[-1]],'g',round(sum(r[5] for r in rows)),'max',max((max(r[2:4]),r[0]) for r in rows),'multi',[(r[0],r[7]) for r in rows if r[7]>1])
c=collections.Counter(s[3] if isinstance(s[3],(int,float,str)) else '?' for s in B.screws); print(' screws',len(B.screws),dict(c)); print(' inserts/cable n/a')
