"""Tool path for every screw: a 3 mm wide, 30 mm long straight path out of the head. Lists what stands in it (same link only; soft caps and pads left out)."""
from monolith import *
import collections
B=monolith(); A=[(n,m,l) for n,(m,l,c) in B.parts.items() if c!='rubber']+[(n,m,l) for n,(m,l,c,g) in B.comps.items()]; G=collections.OrderedDict()
for p,d,l,k in B.screws:
    d_=np.array(d,float); p_=np.array(p); T=trimesh.geometry.align_vectors([0,0,1],d_); T[:3,3]=p_+d_*2.2; pth=tf(cyl((0,0,0),'z',1.5,30,seg=12),T); pb=pth.bounding_box(); hit=[]
    for n,m,lo in A:
        c=m.bounding_box()
        if lo!=l or any(pb[q]>c[q+3] or c[q]>pb[q+3] for q in range(3)): continue
        w=pth^m
        if w.volume()>1:
            b=w.bounding_box(); j=int(np.argmax(abs(d_))); hit.append((round(min(abs(b[j]-p_[j]),abs(b[j+3]-p_[j])),1),n.replace('_L','').replace('_R','')))
    key=(k,l.replace('_L','').replace('_R',''),tuple(int(v) for v in d),tuple(sorted(hit)[:3])); G.setdefault(key,[]).append(tuple(np.round(p_).astype(int)))
for (k,l,d,h),v in G.items():
    if h: print(f'{len(v):3d} {k:5s} {l:9s} dir{d}', v[0], '| in the path:',', '.join(f'{nm} at {a} mm' for a,nm in h))
print('free path:',sum(len(v) for (k,l,d,h),v in G.items() if not h),'of',len(B.screws))
# caps: does the barb block a 1 mm pull?
P=B.parts
for n,o,dv in(('elbow_cap_out_L','forearm_bracket_L',(0,1,0)),('elbow_cap_in_L','forearm_bracket_L',(0,-1,0)),('shoulder_cap_front_L','arm_bracket_L',(1,0,0)),('shoulder_cap_back_L','arm_bracket_L',(-1,0,0))):
    print(n,'overlap with bracket when pulled 0 / 0.6 / 1.0 mm:',[round((P[n][0].translate([q*t for q in dv])^P[o][0]).volume(),2) for t in(0,.6,1.0)])
