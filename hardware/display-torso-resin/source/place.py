from torso import *
P=build()
pref=dict(chassis=(0,0,-1),back_plate=(1,0,0),belt=(0,0,-1),shoulder_frame_L=(0,-1,0),shoulder_frame_R=(0,1,0),shoulder_cover_L=(0,-1,0),shoulder_cover_R=(0,1,0),display_neck=(1,0,0),neck_clamp=(0,0,1),neck_knob=(0,0,1),display_stand=(0,0,-1))
lim={'belt':(38,81,110),'chassis':(147,81,155),'display_stand':(116,81,157),'back_plate':(147,58,140),'display_neck':(70,70,125)}
rng=np.random.default_rng(0); out={}
Rs=Ro.random(40000,random_state=1).as_matrix()
for n,m in P.items():
    t=tm(m); hv=t.convex_hull.vertices; d=np.array(pref[n],float); L=lim.get(n,(95,48,110))
    dn=-(Rs@d)[:,2]; lo,hi=(.2 if n=='belt' else .35 if n=='display_stand' else .45,.9)
    R_=Rs[(dn>lo)&(dn<hi)] if n!='chassis' else Rs[dn>.6]
    e=np.ptp(np.einsum('nij,kj->nki',R_,hv),axis=1); ok=(e<=np.array(L)).all(1); R_,e=R_[ok],e[ok]
    if n=='chassis' : print('chassis candidates',len(R_))
    nz=np.einsum('nj,kj->nk',R_[:,2,:],t.face_normals); w=(np.clip(-nz-.82,0,1)*5+np.clip(nz-.95,0,1)*4)@t.area_faces
    sc=w/t.area+e[:,2]/1500+ (e[:,0]*e[:,1])/60000
    i=sc.argmin(); out[n]=R_[i]; print(n,'size',e[i].round(1),'flat-down share',round(w[i]/t.area,3),'down dot',round(-(R_[i]@d)[2],2))
pickle.dump(out,open('/tmp/rot.pkl','wb'))
