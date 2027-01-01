"""Retention audit: which way could each printed part slide off if nothing but its shape held it, and is there a hole under every screw."""
from monolith import *
B=monolith(); A={n:(m,l) for d in(B.parts,B.comps) for n,(m,l,*_) in d.items()}; bb={n:m.bounding_box() for n,(m,l) in A.items()}
D={'+x':(1,0,0),'-x':(-1,0,0),'+y':(0,1,0),'-y':(0,-1,0),'+z':(0,0,1),'-z':(0,0,-1)}; S=2.0
def ov(m,b,l,skip):
    v=0
    for k,(o,lo) in A.items():
        if k==skip or lo!=l: continue
        c=bb[k]
        if any(b[i]>c[i+3] or c[i]>b[i+3] for i in range(3)): continue
        v+=(m^o).volume()
    return v
print('--- free directions (shape only, screws and glue not counted)')
for n,(m,l,c) in B.parts.items():
    if n.endswith('_R'): continue
    v0=ov(m,bb[n],l,n); fr=[]
    for k,d in D.items():
        t=m.translate([S*q for q in d]); v=ov(t,t.bounding_box(),l,n)
        if v-v0<2: fr.append(k)
    print(f'{n:22s}{l:12s}', ' '.join(fr) if fr else 'LOCKED BY SHAPE')
print('--- screws: what lies on the axis under the head (first 6 mm)')
seen=set()
for p,d,l,k in B.screws:
    if p[1]<0 and l!='head' or l.endswith('_R'): continue
    d=np.array(d,float); p=np.array(p); T=trimesh.geometry.align_vectors([0,0,1],-d); T[:3,3]=p-d*.3; pr=tf(cyl((0,0,0),'z',.9,6.3,seg=12),T); pb=pr.bounding_box(); h=[]
    for kk,(o,lo) in A.items():
        c=bb[kk]
        if any(pb[i]>c[i+3] or c[i]>pb[i+3] for i in range(3)): continue
        v=(pr^o).volume()
        if v>.5: h.append((kk,round(v,1)))
    print(k,l,np.round(p,1),tuple(d.astype(int)),h)
print('--- bought parts: free directions')
for n,(m,l,c,g) in B.comps.items():
    if n.endswith('_R') or n.startswith(('servo_','phone','omni_core','omni_roll')): continue
    v0=ov(m,bb[n],l,n); fr=[]
    for k,d in D.items():
        t=m.translate([S*q for q in d]); v=ov(t,t.bounding_box(),l,n)
        if v-v0<2: fr.append(k)
    print(f'{n:22s}{l:12s}', ' '.join(fr) if fr else 'LOCKED BY SHAPE')
print('--- plastic round the 8 plate screws (share of a 3.6 mm ring, 2.6 to 7.2 mm deep)')
ch=B.parts['chassis'][0]
for p,d,l,k in B.screws:
    if l=='base' and abs(d[0])==1 and p[2]>240:
        sx=d[0]; rg=(cyl((p[0]-sx*7.2,p[1],p[2]),'x' if sx>0 else '-x',3.6,4.6)-cyl((p[0]-sx*8,p[1],p[2]),'x' if sx>0 else '-x',2.0,6)); print(np.round(p,1),round((rg^ch).volume()/rg.volume(),2))
