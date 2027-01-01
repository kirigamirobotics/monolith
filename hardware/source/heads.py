"""Does any screw head sit inside plastic or a bought part? (heads modelled 0.05 mm above their seat)"""
from monolith import *
import collections
B=monolith(); A=[(n,m,l) for d in(B.parts,B.comps) for n,(m,l,*_) in d.items()]; bad=0; cnt=collections.Counter()
for p,d,l,k in B.screws:
    cnt[k]+=1; d=np.array(d,float); p=np.array(p); r,h=((2.85,1.65) if k.startswith('M3') else (2.5 if k=='M2w' else 1.9,1.8 if k=='M2w' else 1.4))
    T=trimesh.geometry.align_vectors([0,0,1],d); T[:3,3]=p+d*.05; hd_=tf(cyl((0,0,0),'z',r,h,seg=24),T); hb=hd_.bounding_box()
    T2=trimesh.geometry.align_vectors([0,0,1],-d); T2[:3,3]=p-d*.2; sh=tf(cyl((0,0,0),'z',.6,4,seg=12),T2)
    for n,m,lo in A:
        c=m.bounding_box()
        if any(hb[i]>c[i+3]+3 or c[i]>hb[i+3]+3 for i in range(3)): continue
        v=(hd_^m).volume()
        if v>.3: bad+=1; print('HEAD IN',n,round(v,1),k,l,np.round(p,1),d.astype(int))
print('screws',len(B.screws),dict(cnt),'heads inside something:',bad)
