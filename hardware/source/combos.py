from monolith import *; import itertools
from multiprocessing import Pool
# the tyre is a stretch fit on the disc and is meant to overlap it, so that pair is left out
k=sys.argv[1]; B=MODELS[k]()
HD={n for n,x in list(B.parts.items())+list(B.comps.items()) if x[1] in('head','neck')}
def f(a):
    p,r,e,n,t=a; q=dict(shoulder_pitch_L=p,shoulder_roll_L=r,elbow_L=e,neck_pan=n,neck_tilt=t); h=[(x[0],x[1],x[2]) for x in interference(B,q) if x[0]>60 and not x[1].endswith('_R')and not x[2].endswith('_R') and not (x[1].startswith('wheel_disc') and x[2].startswith('tyre'))]; return a,h[:1]
if __name__=='__main__':
    with Pool(2) as P: R=P.map(f,list(itertools.product((0,45,70,90,110),(0,30,88),(0,60,90,105),(0,80),(0,18))),chunksize=6)
    bad=[x for x in R if x[1]]; print(k,len(R),'bad',len(bad)); [print(*x) for x in bad]
