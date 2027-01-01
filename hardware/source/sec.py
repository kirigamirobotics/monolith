"""2D cut through parts: sec.py <axis x|y|z> <value> <out.png> <xmin xmax ymin ymax> names..."""
import sys; from monolith import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
ax_,val,out=sys.argv[1],float(sys.argv[2]),sys.argv[3]; win=[float(v) for v in sys.argv[4:8]]; names=sys.argv[8:]
B=monolith(); A={n:m for d in(B.parts,B.comps) for n,(m,*_) in d.items()}
R={'x':[[0,1,0,0],[0,0,1,0],[1,0,0,-val]],'y':[[1,0,0,0],[0,0,1,0],[0,-1,0,val]],'z':[[1,0,0,0],[0,1,0,0],[0,0,1,-val]]}[ax_]
fig,a=plt.subplots(figsize=(11,11*(win[3]-win[2])/(win[1]-win[0]))); cols=plt.cm.tab10.colors
for i,n in enumerate(names):
    cs=A[n].transform(R).slice(0); 
    for poly in cs.to_polygons():
        p=np.array(list(poly)+[poly[0]]); a.fill(p[:,0],p[:,1],color=cols[i%10],alpha=.45,lw=0); a.plot(p[:,0],p[:,1],color=cols[i%10],lw=1)
    a.plot([],[],color=cols[i%10],label=n)
for p,d,l,k in B.screws:
    q=np.array(R)@np.array([*p,1]); dd=np.array(R)[:,:3]@np.array(d,float)
    if abs(q[2])<1.2 and abs(dd[2])<.5: a.arrow(q[0]+dd[0]*3,q[1]+dd[1]*3,-dd[0]*2.2,-dd[1]*2.2,head_width=1.2,color='k')
a.set_xlim(win[0],win[1]); a.set_ylim(win[2],win[3]); a.set_aspect('equal'); a.legend(fontsize=8,loc='upper right'); a.grid(alpha=.3); fig.savefig(out,dpi=80,bbox_inches='tight')
