"""Do the cables run through anything? Every wire is turned into a chain of small capsules and cut against all parts on the same pose"""
import sys; name='monolith'; sys.argv=['x']
from build2 import *
from mathutils.geometry import interpolate_bezier as ib
B,L,pose,MT,C=make(name); A={n:x[0] for d in(B.parts,B.comps) for n,x in d.items()}; bad=0
for o in C['CW'].objects:
    if o.type!='CURVE': continue
    r=o.data.bevel_depth*1000; bp=o.data.splines[0].bezier_points; P=[]
    for i in range(len(bp)-1): P+=ib(bp[i].co,bp[i].handle_right,bp[i+1].handle_left,bp[i+1].co,18)[:-1]
    P=np.array(P+[bp[-1].co.copy()])*1000; s=[M.sphere(r*.95,8).translate(p) for p in P]; n=len(P); D=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    w=U(*[M.hull(s[i]+s[i+1]) for i in range(n-1) if D[i]>4 and D[-1]-D[i]>4]); wb=w.bounding_box(); h=[]
    for k,m in A.items():
        c=m.bounding_box()
        if any(wb[q]>c[q+3] or c[q]>wb[q+3] for q in range(3)): continue
        x=w^m
        if x.volume()>.6: h.append((k,round(x.volume(),1),np.round(x.bounding_box()).astype(int).tolist()))
    # sharpest bend
    ts=np.arange(0,D[-1],.5); Q=np.stack([np.interp(ts,D,P[:,i]) for i in range(3)],1); t=np.gradient(Q,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; k=6; a=np.arccos(np.clip((t[k:]*t[:-k]).sum(1),-1,1)); i=int(a.argmax()); R=3/max(a.max(),1e-6)
    if h or R<(4 if 'power' in o.name else 2.2): print(f"{o.name:30s} {D[-1]:5.0f} mm r={R:.1f} at",Q[i+3].round(),h)
