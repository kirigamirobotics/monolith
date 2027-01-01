import sys; from torso import *
from scipy import ndimage as nd
O=sys.argv[1]; os.makedirs(O+'/single_parts',exist_ok=True); P=build(); R_=pickle.load(open('/tmp/rot.pkl','rb')); T={}
for n,m in P.items():
    t=tm(m); q=np.eye(4); q[:3,:3]=R_[n]; t.apply_transform(q); t.apply_translation([*-t.bounds.mean(0)[:2],5-t.bounds[0,2]]); T[n]=t
PL={'plate_3_chassis':dict(chassis=(0,0)),
 'plate_4_neck':dict(display_neck=(-39,0),shoulder_frame_L=(34,19),shoulder_frame_R=(34,-19)),
 'plate_5_back':dict(back_plate=(-25,0),shoulder_cover_L=(48,-29),shoulder_cover_R=(48,-6.5),neck_clamp=(42,22),neck_knob=(-45,31.5)),
 'plate_6_stand':dict(display_stand=(-16,0),belt=(60,0))}
out={}
for p,d in PL.items():
    L=[]
    for n,(x,y) in d.items(): t=T[n].copy(); t.apply_translation([x,y,0]); L.append((n,t)); t.export(f'{O}/single_parts/{n}.stl')
    a=trimesh.util.concatenate([t for _,t in L]); a.export(f'{O}/{p}.stl'); r=trimesh.load(f'{O}/{p}.stl')
    gap=min([max(np.maximum(A.bounds[0],B.bounds[0])[:2]-np.minimum(A.bounds[1],B.bounds[1])[:2]) for i,(_,A) in enumerate(L) for _,B in L[i+1:]] or [99])
    print(p,a.extents.round(0),'x',a.bounds[:,0].round(1),'y',a.bounds[:,1].round(1),'top',a.bounds[1,2].round(0),'ml',round(sum(t.volume for _,t in L)/1000,1),'gap',round(gap,1),'watertight',r.is_watertight,'fits',bool((np.abs(a.bounds[:,0])<75).all() and (np.abs(a.bounds[:,1])<42).all() and a.bounds[1,2]<163))
    out[p]={n:(t.vertices,t.faces) for n,t in L}
pickle.dump(out,open('/tmp/p2.pkl','wb'))
