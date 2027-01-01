"""Do screw heads hit a part of another link in any pose? 240 arm/head poses + hand and wheel angles."""
from monolith import *; import itertools
from multiprocessing import Pool
B=MODELS['monolith']()
def heads():
    H={}
    for p,d,l,k in B.screws:
        if l.endswith('_R'): continue
        d_=np.array(d,float); r,h=((2.85,1.65) if k.startswith('M3') else (2.5 if k=='M2w' else 1.9,1.8 if k=='M2w' else 1.4)); T=trimesh.geometry.align_vectors([0,0,1],d_); T[:3,3]=np.array(p)+d_*.05; g=float(sys.argv[1]) if len(sys.argv)>1 else 0
        H.setdefault(l,[]).append(tf(cyl((0,0,0),'z',r+g,h+g,seg=16),T))
    return {l:U(*v) for l,v in H.items()}
HD=heads()
def f(q):
    T={'base':np.eye(4)}
    for j,(p,c,o,ax,r) in B.J.items(): T[c]=T[p]@RM(np.radians(q.get(j,0)),ax,o)
    out=[]
    for l,h in HD.items():
        hw=h.transform(T[l][:3].tolist()); hb=hw.bounding_box()
        for n,x in list(B.parts.items())+list(B.comps.items()):
            if x[1]==l or n.endswith('_R') and l!='base' and l!='head' and l!='neck': continue
            m=x[0].transform(T[x[1]][:3].tolist()); c=m.bounding_box()
            if any(hb[i]>c[i+3] or c[i]>hb[i+3] for i in range(3)): continue
            v=(hw^m).volume()
            if v>.5: out.append((round(v,1),l,n))
    return q,out
if __name__=='__main__':
    Q=[dict(shoulder_pitch_L=p,shoulder_roll_L=r,elbow_L=e,neck_pan=n,neck_tilt=t,grip_L=g,wheel_L=w,shoulder_pitch_R=p,shoulder_roll_R=r,elbow_R=e) for (p,r,e,n,t),g,w in zip(itertools.product((-50,0,45,70,90,100),(0,15,30,60,88,100),(0,30,60,90,105),(-80,0,80),(-18,0,18)),itertools.cycle((0,20,40,62)),itertools.cycle((0,25,50,75)))]
    with Pool(2) as P: R=P.map(f,Q,chunksize=10)
    bad=[x for x in R if x[1]]; print('poses',len(R),'with a head touching something:',len(bad)); import collections; c=collections.Counter((l,n) for q,o in bad for v,l,n in o); print(c.most_common(12)); [print(q,o) for q,o in bad[:6]]
