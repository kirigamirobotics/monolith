import sys,pickle,json; from monolith import *
k=sys.argv[1]; B=MODELS[k](); p=linkprops(B)
bb={}
for n,(m,l,c) in B.parts.items(): bb[n]=(l,np.round(m.bounding_box(),1).tolist())
plain=lambda v:v.tolist() if hasattr(v,'tolist') else [plain(x) for x in v] if isinstance(v,(list,tuple)) else v
json.dump({'links':{n:plain(v) for n,v in p.items()},'joints':{n:plain(v) for n,v in B.J.items()}},open(f'robot_{k}.json','w'),indent=1)   # for physics/ in monolith-simulation
if len(sys.argv)<3:
  for n in bb:
    if not n.endswith('_R'): print(n,bb[n])
m=sum(x[0] for x in p.values()); print('==',k,B.H,m,sum(x[0]*x[1] for x in p.values())/m); report(B,QS)
