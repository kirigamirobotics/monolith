"""Plastic under every screw head: thickness of the first printed part on the axis, and what comes after it within 14 mm"""
from monolith import *
import collections
B=monolith(); A=[(n,m,l) for d in(B.parts,B.comps) for n,(m,l,*_) in d.items()]; G=collections.OrderedDict()
for p,d,l,k in B.screws:
    d_=np.array(d,float); p_=np.array(p); j=int(np.argmax(abs(d_))); r0,r1=(1.9,2.5) if k.startswith('M3') else (1.4,1.75)
    T=trimesh.geometry.align_vectors([0,0,1],-d_); T[:3,3]=p_+d_*.02; rg=tf(cyl((0,0,0),'z',r1,14,seg=20)-cyl((0,0,-1),'z',r0,16,seg=20),T); rb=rg.bounding_box(); hits=[]
    for n,m,lo in A:
        c=m.bounding_box()
        if any(rb[q]>c[q+3] or c[q]>rb[q+3] for q in range(3)): continue
        for piece in (rg^m).decompose():
            if piece.volume()<.3: continue
            b=piece.bounding_box(); a0,a1=sorted((abs(b[j]-p_[j]),abs(b[j+3]-p_[j]))); hits.append((round(a0,1),round(a1,1),n.replace('_L','').replace('_R','')))
    hits.sort(); key=(k,l.replace('_L','').replace('_R',''),tuple(hits[:4])); G[key]=G.get(key,0)+1
for (k,l,h),n in G.items(): print(f'{n:3d} {k:5s} {l:10s}',' | '.join(f'{a}-{b} {nm}' for a,b,nm in h))
