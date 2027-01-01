import sys,os; sys.path.insert(0,os.path.expanduser('~/w/src')); os.chdir(os.path.expanduser('~/w/src'))
from monolith import *
import pickle
B=monolith()
ks=['chassis','chest_plate','back_plate','shoulder_frame_L','shoulder_frame_R','belt','neck_yoke','tilt_cradle','head_plate','hips','electronics_tray']
D={}
for n in ks:
    m,l,c=B.parts[n]; t=tm(m); D[n]=(t.vertices,t.faces,l); print(n,l,np.round(m.bounding_box(),2))
for n,(m,l,c,g) in B.comps.items():
    if 'neck' in n or 'servo_shoulder' in n or 'tilt' in n or n.startswith(('phone','horn')): t=tm(m); D['c_'+n]=(t.vertices,t.faces,l); print(n,l,np.round(m.bounding_box(),2))
D['SV']={k:v[0] for k,v in B.SV.items()}; D['J']=B.J; D['screws']=[(s[0],s[1],s[2],s[3] if len(s)>3 else '') for s in B.screws]
print(D['SV']['neck_pan'],D['SV']['neck_tilt'],B.zt,B.zh,NX,ZT)
for s in D['screws']:
    if s[2] in('neck','head') or (s[2]=='base' and s[0][2]>234): print(s)
pickle.dump(D,open('/tmp/m.pkl','wb'))
