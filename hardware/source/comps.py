"""Bought components as solids (sizes from datasheets, see spec) + link data + interference check."""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
from cad import *
import sys
SVM=trimesh.load(HERE+'/servo/sts3215_03a_v1.stl'); SVM.apply_scale(1000); SVM.merge_vertices()
sv=fromtm(SVM)
comps={} # name:(manifold, link, material, mass g)
for n,(T,l) in SV.items(): comps['servo_'+n]=(tf(sv,T),l,'servo',68 if 'wheel' in n else 55)
rbox=lambda x0,x1,y0,y1,z0,z1,r:hull([(x+sx*a,y+sy*b,z+sz*c) for x,sx in((x0,1),(x1,-1)) for y,sy in((y0,1),(y1,-1)) for z,sz in((z0,1),(z1,-1)) for a,b,c in((r,r,0),(0,r,r),(r,0,r))])
comps['battery']=(rbox(-28.5,5.5,-37.5,37.5,156.2,182.7,3),'base','battery',137)
xt=-5.4
comps['servo_adapter']=(box(xt+4,xt+5.6,-1,41,200,233)+box(xt+5.6,xt+15.5,3,14,221,233)+box(xt+5.6,xt+12,20,30,222,230)+box(xt+5.6,xt+11,16,24,200,205)+box(xt+5.6,xt+8.5,8,15,207,214),'base','pcb_blue',15)
comps['power_splitter']=(box(xt+4,xt+5.6,-35,-2,200,233)+U(*[box(xt+5.6,xt+12,-33+i*11,-25+i*11,z,z+6.5) for i in range(3) for z in(202,224)]),'base','pcb_green',12)
comps['xiao_esp32s3']=(box(-12.6,-11.4,-12,9,204,221.8)+box(-15.8,-12.6,-15,-7.7,208.4,217.4)+box(-14.8,-12.6,-4,7,207,219),'base','pcb_black',3)
comps['buck_5v']=(box(-12.6,-11,14,32,204,224)+box(-17,-12.6,18,27,210,219),'base','pcb_green',4)
comps['imu']=(box(-12.6,-11,-38,-15.5,208,226)+box(-13.8,-12.6,-28,-24,215,219),'base','pcb_black',3)
comps['power_switch']=(box(-47.5,-44.5,-10.5,10.5,206,221)^M.cube([200,200,400],True) if False else box(-43.0,-29,-9.4,9.4,207.3,219.7)+box(-46,-41.5,-10.4,10.4,206.2,220.8),'base','black',8)
comps['fuse_holder']=(rbox(-28,-20,-40,-14,228,238,1.5),'base','black',8)
def omni(c):
    x,y,z=c; b=U(cyl((x,y-13,z),'y',17,11),cyl((x,y+2,z),'y',17,11),cyl((x,y-13,z),'y',7,26))
    rl=[]
    for row,yc in((0,-7.5),(1,7.5)):
        for k in range(4):
            th=np.degrees(row*np.pi/4+k*np.pi/2)
            # barrel roller: envelope of r=24 circle, spin axis tangential
            prof=[]; rc=17.0; Lh=11.5
            xs=np.linspace(-Lh,Lh,13); rad=np.sqrt(24**2-xs**2)-rc
            q=np.concatenate([[(r*np.cos(a),r*np.sin(a),x_) for a in np.linspace(0,2*np.pi,20,endpoint=False)] for r,x_ in zip(rad,xs)])
            # local z(spin)-> tangential x, center at radius rc
            g=hull(q).rotate([0,90,0]).translate([0,yc,rc]).rotate([0,th,0]).translate([x,y,z]); rl.append(g)
    core=b-U(*rl)*1 if False else b
    return (core-U(*[r.scale([1,1,1]) for r in rl])), U(*rl)
for s,k in(('L',1),('R',-1)):
    core,rl=omni((55,k*ys,24)); core=core-cyl((55,k*ys-20,24),'y',2.1,40)
    comps['omni_core_'+s]=(core,'omni_'+s,'grey',14); comps['omni_rollers_'+s]=(rl,'omni_'+s,'black',14)
    y0=k*ys
    comps['omni_axle_'+s]=(cyl((55,min(k*14,k*66),24),'y',1.95,52)+cyl((55,k*66 if k>0 else -69.5,24),'y',3.5,3.5)+cyl((55,12 if k>0 else -16,24),'y',3.8,4,seg=6),'base','steel',6)
pt,pw,ph=P['phone']; px=P['phone_x']; pz=P['phone_z0']
def rrect(w,h,r,n=10):
    a=np.linspace(0,np.pi/2,n); q=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): q+=[(sx*(w/2-r)+r*np.cos(t+i*np.pi/2),sy*(h/2-r)+r*np.sin(t+i*np.pi/2)) for t in a]
    return q
def pris(w,h,r,x0,x1): return prism(rrect(w,h,r),x0,x1).translate([0,0,pz+ph/2])
ph_=M.hull(pris(pw,ph,12,px+1.2,px+pt-1.2)+pris(pw-2,ph-2,11,px,px+pt))
ph_=ph_+M.hull(prism(rrect(40,ph-6,10),px-2.2,px+1).translate([0,-pw/2+24,pz+ph/2]))
comps['phone_body']=(ph_-pris(pw-3.4,ph-3.4,10.5,px+pt-.35,px+pt+2),'head','phone',249)
comps['phone_glass']=(pris(pw-3.5,ph-3.5,10.4,px+pt-.35,px+pt),'head','glass',0)
# mass budget extras spread as point masses: wiring, screws/inserts
extras={'wiring_screws_inserts':(110,(0,0,185),'base')}
DENS={'white':1.24,'ink':1.24,'red':1.24,'tpu':1.21}; FILL=0.92
def links():
    out={}
    for n,(m,l,c) in parts.items(): out.setdefault(l,[]).append((n,m,m.volume()/1000*DENS[c]*FILL))
    for n,(m,l,c,g) in comps.items():
        if g: out.setdefault(l,[]).append((n,m,g))
    return out
def linkprops():
    res={}
    for l,items in links().items():
        Mt=0;C=np.zeros(3);cs=[]
        for n,m,g in items:
            t=tm(m); t.density=g/1000/abs(t.volume); cs.append((g/1000,t.center_mass,t.moment_inertia)); 
        for k,(g,c,L) in extras.items():
            if L==l: cs.append((g/1000,np.array(c,float),np.eye(3)*g/1000*40**2))
        Mt=sum(c[0] for c in cs); C=sum(c[0]*c[1] for c in cs)/Mt
        I=sum(c[2]+c[0]*((d:=c[1]-C)@d*np.eye(3)-np.outer(d,d)) for c in cs)
        res[l]=(Mt,C,I*1e-6)
    return res
def pose_T(q):
    """link transforms for joint angles in deg"""
    T={'base':np.eye(4)}
    for j,(p,c,o,ax,rng) in J.items():
        R=trimesh.transformations.rotation_matrix(np.radians(q.get(j,0)),ax,o); T[c]=T[p]@R
    return T
def interference(q,ignore=()):
    T=pose_T(q); A=[(n,x[0].transform(T[x[1]][:3].tolist()),x[1]) for d in(parts,comps) for n,x in d.items()]
    bb=[a[1].bounding_box() for a in A]; hits=[]
    for i in range(len(A)):
        for k in range(i):
            a,b=bb[i],bb[k]
            if any(a[d]>b[d+3] or b[d]>a[d+3] for d in range(3)): continue
            v=(A[i][1]^A[k][1]).volume()
            if v>3: hits.append((round(v,1),A[i][0],A[k][0]))
    return sorted(hits,reverse=True)
if __name__=='__main__':
    lp=linkprops(); mt=sum(v[0] for v in lp.values()); com=sum(v[0]*v[1] for v in lp.values())/mt
    for l,v in lp.items(): print(l,round(v[0],3),v[1].round(1))
    print('TOTAL kg',round(mt,3),'COM',com.round(1))
    print('printed g',round(sum(m.volume()/1000*DENS[c]*FILL for m,l,c in parts.values())))
    for name,q in [('neutral',{})]+[(j+f' {a}',{j:a}) for j,x in J.items() if x[4] and not j.endswith('_R') for a in x[4]]:
        print(name); [print('   ',h) for h in interference(q)]
