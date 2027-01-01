"""Kirigami Robotics V2 - shared platform (feet, legs, hips, arms, hands). mm, x forward, y left, z up."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cad import M,Mesh,box,cyl,frame,tf,prism,tm,CrossSection,U,sv_plate_cut,sv_neg,horn_holes,HX
from con import loft,loftx,slab,half,rr,sv
import numpy as np, trimesh
from trimesh.transformations import rotation_matrix as RM
mir=lambda m:m.mirror([0,1,0])
ins=lambda p,ax,h=6.5:cyl(p,ax,2.0,h,seg=24)
m3=lambda p,ax,h:cyl(p,ax,1.7,h,seg=24)
hd=lambda p,ax,h:cyl(p,ax,3.15,h,seg=24)
W=2.3
HIP=190; YS=54; AX=-56; R=40; YW=YS+22.5; OX,OR=56,24; YSH=60; YA=YSH+19.5
def pivot(m,o,ax,deg):
    T=RM(np.radians(deg),ax,o); return m.transform(T[:3].tolist())
def carve(m,mover,o,ax,angs,): 
    """remove from m everything the mover sweeps through"""
    return m-U(*[pivot(mover,o,ax,a) for a in angs])
def SN(ext=30):   # servo clearance incl. output discs and plugs, open towards the output end
    return U(sv_neg(ext),box(2,ext,-10.9,10.9,-19.3,19.3),cyl((12.5,0,-19.3),'z',10.9,38.6),box(-5.5,ext,-10,10,-26,-15))
class Robot:
    def __init__(s,name): s.name=name; s.parts={}; s.comps={}; s.SV={}; s.J={}; s.screws=[]
    def add(s,n,m,l,mat):
        assert not m.is_empty() and m.status().name=='NoError',(n,m.status())
        d=m.decompose()
        if len(d)>1:   # drop slivers left by booleans, refuse real loose bodies
            v=[x.volume() for x in d]; big=[x for x in d if x.volume()>.02*max(v)]
            if len(big)>1 and 'pad' not in n: print('  !! loose bodies',n,[round(x) for x in v if x>.02*max(v)],[np.round(x.bounding_box()).tolist() for x in big])
            m=U(*big)
        s.parts[n]=(m,l,mat)
    def pair(s,n,m,l,mat):
        s.add(n+'_L',m,l+('_L' if l!='base' else ''),mat); s.add(n+'_R',mir(m),l+('_R' if l!='base' else ''),mat)
    def comp(s,n,m,l,mat,g): s.comps[n]=(m,l,mat,g)
    def servo(s,n,T,l): s.SV[n]=(T,l); s.comp('servo_'+n,tf(sv,T),l,'servo',68 if 'wheel' in n else 55)
    def scr(s,p,d,l,k='M3'): s.screws.append((tuple(map(float,p)),tuple(d),l,k))
def legs(B):
    ys=YS
    for s,k in(('L',1),('R',-1)): B.servo('wheel_'+s,frame((AX+12.5,k*(ys+1.3),R),(-1,0,0),(0,k,0)),'base')
    T=B.SV['wheel_L'][0]
    # ---- foot
    kf=[(-107,ys,19,8.5,9,2.2),(-88,ys,27,16,17,2.4),(-60,ys,37,24,23,3.0),(-20,ys,35,24.2,23.6,3.2),(25,ys,28.5,20.8,20.5,2.9),(56,ys,25,19.6,18.2,2.8),(80,ys,20.5,18.6,13,2.9),(97,ys,18,12.5,7.5,2.5)]   # x, y, z, half-width, half-height
    o=loftx(kf,r0=7,r1=6); i=loftx(kf,r0=7,r1=6,shr=W)
    i=i-half('x',24,1)                                   # toe is solid where the omni wheel is held
    well=cyl((AX,ys+19.7,R),'y',R+2.5,60,seg=128)
    shell=o-i
    plate=(box(-86,-10,ys+17.3,ys+19.7,14,66)^o)
    shell=shell+plate
    pad=loft([(53,-30,ys,19,16.5,2.3),(60,-28.6,ys,18,15.6,2.3)],r0=1,r1=.4)   # flat top for the ankle
    shell=(shell+(pad-loft([(40,-30,ys,16.5,14,2.3),(57,-29,ys,16,13.6,2.3)],r0=0,r1=0)))-well-tf(sv_plate_cut(),T)
    shell=shell-half('z',9.5,-1)
    slot=cyl((OX,ys-14.3,OR),'y',OR+2.4,28.6,seg=96)
    shell=shell-slot-cyl((OX,ys-40,OR),'y',2.15,80,seg=24)-cyl((OX,ys+16.6,OR),'y',3.9,20,seg=32)-cyl((OX,ys-16.8,OR),'-y',4.2,20,seg=6)
    # screw posts joining lower and upper foot
    PP=[(17,ys-15.2),(17,ys+15.2),(-86,ys)]
    for x,y in PP: shell=shell+(cyl((x,y,9),'z',4.6,30 if x>0 else 22)^o)
    cut=half('z',26,-1)+half('x',23.2,1)
    lo=shell^cut; up=shell^(half('z',26.25,1)^half('x',22.9,-1))
    # heel roller
    lo=lo-box(-104.5,-87.5,ys-6.6,ys+6.6,0,20)
    lo=lo+((cyl((-86,ys,17),'z',4.6,9)^o)-box(-120,-87.4,0,99,0,99))
    lo=lo-cyl((-96,ys-30,11),'y',1.6,60,seg=20)
    AK=[(-37.5,ys),(-19.7,ys)]
    for x,y in PP: lo=lo-m3((x,y,0),'z',40)-hd((x,y,0),'z',17 if x>0 else 19.5); up=up-ins((x,y,26.2),'z')
    for x,y in AK: up=up-m3((x,y,50),'z',20)-hd((x,y,40),'z',17.0)
    up=up-cyl((-28.6,ys,50),'z',4,20)
    B.pair('foot_upper',up,'base','shell'); B.pair('foot_lower',lo,'base','shell')
    B.pair('heel_roller',cyl((-96,ys-6,11),'y',8,12,seg=64)-cyl((-96,ys-7,11),'y',1.75,14,seg=24),'base','rubber')
    for k in(1,-1):
        for x,y in PP: B.scr((x,k*y,16.8 if x>0 else 19.3),(0,0,-1),'base')
    # ---- ankle spacer, leg, knee band
    lk=[(60,-28.6,ys,17,14.8,2.3),(80,-26,ys-1,15.6,14,2.2),(105,-15,ys-5,17.5,15.6,2.2),(152,-6,ys-10,20,17.5,2.3),(HIP+8,-1,ys-15,20.5,19,2.4)]
    L=loft(lk,r0=0,r1=0); Li=loft(lk,r0=0,r1=0,shr=W)
    zk=108; band=half('z',zk-7,1)^half('z',zk+7,-1)
    ank=L^(half('z',60.2,1)^half('z',70,-1)); leg=L^(half('z',70.2,1)^half('z',HIP+2,-1))
    leg=leg-(Li^(half('z',77.5,1)^half('z',HIP-5,-1)))
    leg=leg-(band-loft(lk,r0=0,r1=0,shr=1.2))
    for x,y in AK: ank=ank-m3((x,y,50),'z',40); leg=leg-ins((x,y,70.1),'z')
    LT=[(-11,ys-14.5),(9,ys-14.5)]
    ch=cyl((-28.6,ys,55),'z',4,25)
    ank=ank-ch-o; leg=leg-ch-cyl((-1,ys-7,HIP-10),'z',4.2,20)
    for x,y in LT: leg=leg-ins((x,y,HIP+2.1),'-z')
    B.pair('ankle',ank,'base','core'); B.pair('leg',leg,'base','shell')
    B.pair('knee_band',(L-loft(lk,r0=0,r1=0,shr=1.15))^(half('z',zk-6.8,1)^half('z',zk+6.8,-1)),'base','rubber')
    # ---- hips with battery bay
    kp=[(HIP-10,-1,0,27,42,2.4),(HIP+14,-1,0,31,47,2.6),(HIP+42,-1,0,31,45.5,2.7)]
    po=loft(kp,r0=12,r1=0); pi=loft(kp+[(HIP+60,-1,0,31,45.5,2.7)],r0=12,r1=0,shr=W)
    zf=HIP+2
    legc=loft([(a,b,c,d+.35,e+.35,f) for a,b,c,d,e,f in lk],r0=0,r1=0)^half('z',zf+.1,-1)
    hip=(po-pi)-legc-mir(legc)+(po^(half('z',zf+.1,1)^half('z',zf+4,-1)))
    for s in(1,-1):
        for x,y in LT: hip=hip-m3((x,s*y,zf-5),'z',20)-hd((x,s*y,zf+2.2),'z',10)
        hip=hip-cyl((-1,s*(ys-7),zf-5),'z',4.2,20)
    zd0,zd1=HIP+6.3,HIP+42
    hip=hip-box(-60,-19.5,-40.5,40.5,zd0,zd1+5)
    hip=hip+(box(-22.5,-15.5,-46,46,HIP+33.8,HIP+42)^po)
    door=(po^box(-60,-22.8,-40.2,40.2,zd0+.3,zd1))-(pi^box(-99,99,-39,39,0,HIP+33.5))
    door=door+(((pi^box(-60,-1,-28,28,HIP+4.4,HIP+12))-loft([(a_,b_,c_,d_-1.8,e_-1.8,f_) for a_,b_,c_,d_,e_,f_ in kp],r0=0,r1=0))^half('x',-20,-1))
    PD=[(y,HIP+37.9) for y in(-20,20)]
    for y,z in PD: hip=hip-ins((-22.6,y,z),'x',7.2); door=door-m3((-70,y,z),'x',99)-hd((-70,y,z),'x',70-26.6)
    for x in(-12,9):
        for s in(1,-1): hip=hip+(box(x-4.4,x+4.4,min(s*38.4,s*60),max(s*38.4,s*60),HIP+33.8,HIP+42)^po)
    hip=hip^po
    B.TP=[(x,s*41.2) for x in(-12,9) for s in(1,-1)]
    for x,y in B.TP: hip=hip-ins((x,y,HIP+42.1),'-z',7)
    B.add('hips',hip,'base','shell'); B.add('battery_door',door,'base','shell')
    for y,z in PD: B.scr((-26.6,y,z),(-1,0,0),'base')
    B.comp('battery',box(-17.5,16.5,-37.4,37.4,HIP+6.6,HIP+33.1),'base','battery',137)
    # ---- wheel: 14 mm tyre, dished printed disc
    w=14; y0=YW
    ty=M.hull(cyl((AX,y0+2.5,R),'y',R,w-5,seg=160)+cyl((AX,y0,R),'y',R-2.2,w,seg=160))-cyl((AX,y0-5,R),'y',R-6.45,40,seg=160)
    disc=cyl((AX,y0,R),'y',R-6.55,w-2,seg=160)-cyl((AX,y0+w-12.2,R),'y',R-9.5,30,seg=160)
    disc=disc+cyl((AX,ys+20.0,R),'y',10,YW-ys-20.0+3)
    disc=disc-tf(horn_holes(15,30),T)
    for x_,y_ in HX: q=T@np.array([x_,y_,0,1]); disc=disc-hd((q[0],y0+w-12.2-.1,q[2]),'y',30)
    cap=cyl((AX,y0+w-11.9,R),'y',R-9.7,9.0,seg=160)-M.sphere(75,180).translate([AX,y0+w-2.9-1.6+75,R])
    cap=cap-(cyl((AX,y0+w-4.4,R),'y',R-13,9,seg=160)-cyl((AX,y0+w-5,R),'y',R-14.6,20,seg=160))
    cap=cap-cyl((AX,y0+w-13,R),'y',R-12.5,5.5,seg=96)
    for i in range(5): h_=np.radians(90+72*i); cap=cap-cyl((AX+16.5*np.cos(h_),y0,R+16.5*np.sin(h_)),'y',5.2,40,seg=64)   # five holes, so rotation is visible
    ring=(cyl((AX,y0+w-4.35,R),'y',R-13.1,1.3,seg=160)-cyl((AX,y0+w-6,R),'y',R-14.5,20,seg=160))
    B.pair('tyre',ty,'wheel','rubber'); B.pair('wheel_disc',disc,'wheel','core'); B.pair('wheel_cap',cap,'wheel','wheelcap'); B.pair('wheel_ring',ring,'wheel','accent')
    from comps import omni
    for s,k in(('L',1),('R',-1)):
        core,rl=omni((55,k*ys,24)); sh=[OX-55,0,OR-24]
        B.comp('omni_core_'+s,(core-cyl((55,k*ys-20,24),'y',2.1,40)).translate(sh),'omni_'+s,'grey',14); B.comp('omni_rollers_'+s,rl.translate(sh),'omni_'+s,'rubber',14)
        m=cyl((OX,k*(ys-19.2),OR),'y' if k>0 else '-y',1.95,36.5)+cyl((OX,k*(ys+16.8),OR),'y' if k>0 else '-y',3.4,2.4)+cyl((OX,k*(ys-17.0),OR),'-y' if k>0 else 'y',3.8,2.8,seg=6)
        B.comp('omni_axle_'+s,m,'base','steel',6)
        B.J['wheel_'+s]=('base','wheel_'+s,(AX,k*(ys+20),R),(0,1,0),None); B.J['omni_'+s]=('base','omni_'+s,(OX,k*ys,OR),(0,1,0),None)
def grip_servo(x,y,za):
    """Waveshare SC09: 23.2 x 12 x 25.5 mm envelope from the maker's page. Ear size and shaft offset are typical micro-servo values: measure a real one first.
    shaft along +y, rotation axis at (x, ., za); y = plane of the case top"""
    c=box(x-6,x+6,y-22.3,y,za-6,za+17.2)+box(x-6,x+6,y-4.6,y-2.2,za-10.6,za+21.8)
    for z in(za-8.4,za+19.6): c=c-cyl((x,y-6,z),'y',1.05,6,seg=16)
    return c+cyl((x,y,za),'y',1.97,3.2,seg=20)+cyl((x,y,za),'y',5.4,.5,seg=48)
def hand(B,zh):
    """black palm holding the grip motor + one moving part with three fingers. The fixed thumb is part of the palm"""
    ya=YA; x=2.0; za=zh-25.6; y1=ya+10.6; y0=y1-22.3          # za: finger axis; y1/y0: motor case ends
    ax=lambda y,r,h,s=64:cyl((x,y,za),'y',r,h,seg=s)
    out=loft([(za-9.5,x,ya-.6,7.2,14.6,3.0),(za-3,x,ya-.6,8.9,15.9,3.0),(za+10,x,ya-.6,9.3,15.9,2.9),(za+19,x,ya-.4,9.5,14.6,2.7),(zh,x,ya,9.6,11.2,2.4)],r0=2.5,r1=0)
    palm=out-box(x-6.2,x+6.2,y0-.2,99,za-6.2,za+17.4)-box(x-6.2,x+6.2,y1-4.8,99,za-10.9,za+22.0)
    palm=palm-box(-99,99,y1-.05,999,-99,za+9.6)-box(-99,99,-99,y0-1.9,-99,za+9.6)                                  # room for the finger cheeks
    palm=palm-box(x-6.2,x+6.2,y1-2,999,za,za+22.0)
    palm=palm+(ax(y0-3.6,2.4,1.8,32))                                                                               # idler pivot
    for z in(za-8.4,za+19.6): palm=palm-cyl((x,y1-12,z),'y',.8,8,seg=16)
    for y in(-6.6,6.6): palm=palm-m3((x,ya+y,zh-9),'z',40)-hd((x,ya+y,zh-2.0),'-z',6)
    palm=palm-cyl((x,ya,zh-9),'z',2.6,20)
    th=loft_path([(4,0,13.5,4.6,5.2),(13,0,10.5,4.3,5.2),(20.5,0,4.0,3.7,4.8),(27.5,0,-4.0,3.0,4.2)],(x,ya-1.2,za))
    palm=palm+(th-out)
    # fingers
    ba=U(*[loft([(za-41.5+d,x+5.2,ya-.9+y,2.6,3.0,2.2),(za-28,x+2.6,ya-.9+y,3.3,3.7,2.4),(za-13,x,ya-.9+y,4.1,4.2,2.6)],r0=2.4,r1=0,N=40) for y,d in((-8.8,3.5),(0,0),(8.8,2.5))])
    ck=lambda y,h:M.hull(ax(y,7.6,h)+box(x-4.6,x+4.6,y,y+h,za-17,za-13))
    f=ba+ck(y1+.35,3.4)+ck(y0-4.4,2.3)
    f=f+loft([(za-19.5,x,ya-.6,3.9,14.6,3.2),(za-12.2,x,ya-.6,4.6,16.3,3.4)],r0=1.6,r1=0)
    f=f-cyl((x,y0-1.95,za),'y',12.2,y1+.3-(y0-1.95),seg=128)
    f=f-ax(y0-9,2.55,9,32)-ax(y1-1,2.0,9,20)-ax(y1,5.6,.95,48)-ax(y1+2.6,3.0,9,32)
    pad=(ba-ba.translate([-1.1,0,0]))^half('z',za-39.5,1)^half('z',za-22,-1)^half('x',x+2,1)
    pt=(th-th.translate([.75,0,.85]))^box(x+15,99,-99,999,-99,za+8.5); pt=pt^M.hull(box(x+15,x+30,ya-4.6,ya+2.2,za-12,za+9))
    B.pair('palm',palm-pt,'forearm','core'); B.pair('fingers',f-pad,'fingers','core'); B.pair('finger_pads',pad,'fingers','rubber'); B.pair('thumb_pad',pt,'forearm','rubber')
    for s,k in(('L',1),('R',-1)):
        m=grip_servo(x,y1,za); r=box(-5,5,ya-1.5,ya+1.5,zh+22,zh+35)
        B.comp('servo_grip_'+s,m if k>0 else mir(m),'forearm_'+s,'servo',21); B.comp('reg6v_'+s,r if k>0 else mir(r),'forearm_'+s,'pcb_green',1)
        B.J['grip_'+s]=('forearm_'+s,'fingers_'+s,(x,k*ya,za),(0,-1,0),(0,GRIP))
    B.grip=(x,y0,y1,za)
GRIP=62
def loft_path(P,o):
    """tapered finger through points (dx,dy,dz,half-thickness,half-width) by hulls of ellipsoids"""
    s=M.sphere(1,40); e=[s.scale([t,w,t]).translate([o[0]+a,o[1]+b,o[2]+c]) for a,b,c,t,w in P]
    # refine with a smooth interpolation
    from scipy.interpolate import PchipInterpolator as PI
    q=np.array(P,float); u=np.linspace(0,1,len(P)); g=PI(u,q)(np.linspace(0,1,14)); e=[s.scale([t,w,t]).translate([o[0]+a,o[1]+b,o[2]+c]) for a,b,c,t,w in g]
    return U(*[M.hull(e[i]+e[i+1]) for i in range(len(e)-1)])
def arms(B,zsh):
    ya=YA; zr=zsh-12.5; zc=zr-45; ze=zc-12.5; B.zsh=zsh
    fr=frame((0,ya,zsh),(0,0,-1),(1,0,0)); fe=frame((0,ya,zc),(0,0,-1),(0,1,0))
    SR,SE=tf(sv,fr),tf(sv,fe)
    pr=(0,ya,zr); pe=(0,ya,ze)
    # forearm: two discs on the elbow motor + slim tapered body
    fk=[(ze-77,2,ya,10,11.6,2.3),(ze-55,1,ya,12.7,14.2,2.3),(ze-30,0,ya,16.3,19,2.5),(ze-6,0,ya,14.5,23.3,3.2)]
    fo=loft(fk,r0=2,r1=0)
    side=cyl((0,ya+19.8,ze),'y',13.2,3.5,seg=96)+cyl((0,ya-18.8,ze),'-y',13.2,4.5,seg=96)
    keep=(half('y',ya+19.8,1)+half('y',ya-18.8,-1))
    fa=fo-cyl((0,ya-18.8,ze),'y',17.3,38.6,seg=96)
    fa=fa-loft([(ze-69,1.7,ya,8.7,9.9,2.2),(ze-55,1,ya,10.4,11.8,2.3),(ze-32,0,ya,14,16.7,2.5)],r0=3,r1=6)     # hollow
    fa=(fa-(half('z',ze,1)^keep)+side)
    fa=fa+cyl((0,ya+18.75,ze),'y',9.8,1.5)+cyl((0,ya-17.75,ze),'-y',9.8,1.5)
    fa=fa-tf(horn_holes(18,20),fe)-tf(horn_holes(-40,22.4),fe)
    sbox=box(-23.4,22.9,-13.2,13.2,-17.9,18.1)
    fa=carve(fa,tf(sbox,fe),pe,(0,-1,0),range(0,-109,-3))
    crec=cyl((0,ya+22.0,ze),'y',9.6,9,seg=96)+cyl((0,ya-21.0,ze),'-y',9.6,9,seg=96)
    fa=fa-crec-ins((2,ya-6.6,ze-77.1),'z')-ins((2,ya+6.6,ze-77.1),'z')-cyl((2,ya,ze-80),'z',2.4,14)-cyl((0,ya,ze-34),'-y',2.8,40)   # hand cable
    # upper arm: sleeve around the elbow motor + fork on the shoulder motor
    uk=[(ze-9,0,ya,15.6,20.5,2.6),(ze+14,0,ya,17,21.8,2.7),(zc+10,0,ya,19,21.8,2.7),(zr-22,0,ya,22,20,2.9),(zr-6,0,ya,23.4,17,3.2)]
    up=loft(uk,r0=5,r1=0)
    up=up-cyl((-19.0,ya,zr),'x',17.4,39.0,seg=96)
    kx=half('x',20.0,1)+half('x',-19.0,-1)
    up=up-(half('z',zr,1))+cyl((20.0,ya,zr),'x',13,3.4,seg=96)+cyl((-19.0,ya,zr),'-x',13,4.4,seg=96)
    up=up+cyl((18.75,ya,zr),'x',9.8,1.5)+cyl((-17.75,ya,zr),'-x',9.8,1.5)
    up=up-tf(SN(),fe)
    up=up-tf(horn_holes(18,20),fr)-tf(horn_holes(-40,22.4),fr)-cyl((22.1,ya,zr),'x',9.6,9,seg=96)-cyl((-21.1,ya,zr),'-x',9.6,9,seg=96)
    up=up-cyl((-19,ya,zr-19),'x',.01,.01) if False else up
    grow=lambda m:m
    up=carve(up,tf(sbox,fr),pr,(1,0,0),range(6,-106,-3))
    clr=side+(fo-cyl((0,ya-18.8,ze),'y',17.3,38.6,seg=96)); 
    up=carve(up,clr.scale([1.0,1,1]),pe,(0,-1,0),range(0,111,6))
    up=up-cyl((0,ya+19.3,ze),'y',13.8,9,seg=96)-cyl((0,ya-18.3,ze),'-y',13.8,9,seg=96)
    up=up-cyl((-14,ya-13,zc+1.5),'-y',4.5,12) # elbow cable exit
    # shoulder pod: one piece around the roll motor, bolted to the shoulder-forward motor
    pk=[(zsh-20,0,ya,21,15.5,2.5),(zsh,0,ya,23.6,18.2,2.6),(zsh+18,0,ya-.3,23.4,17.6,2.9),(zsh+32,0,ya-2,17,13,2.4)]
    pod=loft(pk,r0=3,r1=9)
    pod=pod-tf(SN(),fr)-(cyl((19.4,ya,zr),'x',14,20,seg=96)+cyl((-18.4,ya,zr),'-x',14,20,seg=96))
    pod=pod-(box(18.2,40,0,200,0,zr+2)+box(-40,-17.6,0,200,0,zr+2))
    pod=carve(pod,up,pr,(1,0,0),range(-5,101,5))
    hp=frame((0,YSH-18.7,zsh+12.5),(0,0,-1),(0,1,0))
    pod=pod+(cyl((0,YSH+.05,zsh),'y',10,8)-tf(SN(),fr))
    pod=pod-tf(horn_holes(15,20),hp)-U(*[cyl((x,ya-12.6,z),'-y',3.15,2.6,seg=24) for x in(-4.95,4.95) for z in(zsh-4.95,zsh+4.95)])
    pod=pod-cyl((-14,ya,zsh-1.5),'-x',5,20)  # connector access
    B.pair('shoulder_pod',pod,'shoulder','shell'); B.pair('upper_arm',up,'upperarm','shell'); B.pair('forearm',fa,'forearm','shell')
    capd=lambda p,ax,h:cyl(p,ax,9.45,h,seg=96)
    B.pair('elbow_cap_out',capd((0,ya+22.1,ze),'y',1.8),'forearm','core'); B.pair('elbow_cap_in',capd((0,ya-21.1,ze),'-y',2.4),'forearm','core')
    B.pair('shoulder_cap_front',capd((22.2,ya,zr),'x',1.8),'upperarm','core'); B.pair('shoulder_cap_back',capd((-21.2,ya,zr),'-x',2.4),'upperarm','core')
    for s,k in(('L',1),('R',-1)):
        B.servo('shoulder_pitch_'+s,frame((B.sx,k*(YSH-18.7),zsh+12.5*B.up),(0,0,-B.up),(0,k,0)),'base')
        B.servo('shoulder_roll_'+s,frame((0,k*ya,zsh),(0,0,-1),(1,0,0)),'shoulder_'+s); B.servo('elbow_'+s,frame((0,k*ya,zc),(0,0,-1),(0,k,0)),'upperarm_'+s)
        B.J['shoulder_pitch_'+s]=('base','shoulder_'+s,(0,k*YSH,zsh),(0,-1,0),(-50,B.pmax)); B.J['shoulder_roll_'+s]=('shoulder_'+s,'upperarm_'+s,(0,k*ya,zr),(k,0,0),(-5,100)); B.J['elbow_'+s]=('upperarm_'+s,'forearm_'+s,(0,k*ya,ze),(0,-1,0),(0,105))
    B.zr,B.ze,B.zc=zr,ze,zc; hand(B,ze-77.2)
def interference(B,q,only=None):
    T={'base':np.eye(4)}
    for j,(p,c,o,ax,r) in B.J.items(): T[c]=T[p]@RM(np.radians(q.get(j,0)),ax,o)
    A=[(n,x[0].transform(T[x[1]][:3].tolist()),x[1]) for d in(B.parts,B.comps) for n,x in d.items()]
    bb=[a[1].bounding_box() for a in A]; H=[]
    for i in range(len(A)):
        for k in range(i):
            a,b=bb[i],bb[k]
            if any(a[d]>b[d+3] or b[d]>a[d+3] for d in range(3)): continue
            v=(A[i][1]^A[k][1]); vol=v.volume()
            if vol>4: H.append((round(vol),A[i][0],A[k][0],np.round(v.bounding_box()).astype(int).tolist()))
    return sorted(H,key=lambda h:-h[0])
def report(B,qs):
    base=interference(B,{}); print('neutral'); [print('  ',h) for h in base if not h[1].endswith('_R')]
    seen={(h[1],h[2]):h[0] for h in base}
    for q in qs:
        n=[h for h in interference(B,q) if h[0]>seen.get((h[1],h[2]),0)+8]; print(q,'ok' if not n else ''); [print('  ',h) for h in n]
if __name__=='__main__':
    B=Robot('t'); B.sx,B.up,B.pmax=0,1,120; legs(B); arms(B,300)
    for n,(m,l,c) in B.parts.items():
        if n.startswith(('foot','hips','batt','sh','upp','fore')) and not n.endswith('_R'): e=tm(m).extents; print(f'{n:20s}{e.round(0)} {m.volume()/1000:6.1f} cm3')
    report(B,[dict(elbow_L=105),dict(elbow_L=50),dict(shoulder_roll_L=100),dict(shoulder_roll_L=50,elbow_L=80),dict(shoulder_pitch_L=90)])
