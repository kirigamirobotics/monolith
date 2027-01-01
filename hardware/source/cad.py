"""Kirigami Robotics V1 - parametric CAD. Units mm. x forward, y left, z up. Neutral pose, wheels on z=0."""
import numpy as np, trimesh, json
from manifold3d import Manifold as M, Mesh, CrossSection
from scipy.spatial import ConvexHull, HalfspaceIntersection
SEG=48
# ---------- helpers
def tm(m):
    q=m.to_mesh(); return trimesh.Trimesh(np.asarray(q.vert_properties)[:,:3],np.asarray(q.tri_verts),process=True)
def fromtm(t): return M(Mesh(np.asarray(t.vertices,np.float32),np.asarray(t.faces,np.uint32)))
def box(x0,x1,y0,y1,z0,z1): return M.cube([x1-x0,y1-y0,z1-z0]).translate([x0,y0,z0])
def cyl(p,axis,r,h,r2=None,seg=SEG):
    """cylinder from p along axis ('x','-x',..)"""
    c=M.cylinder(h,r,r if r2 is None else r2,seg)
    rot={'z':[0,0,0],'-z':[180,0,0],'x':[0,90,0],'-x':[0,-90,0],'y':[-90,0,0],'-y':[90,0,0]}[axis]
    return c.rotate(rot).translate(list(p))
def pts_sec(secs):
    P=[]
    for z,x0,x1,y0,y1,c in secs:
        for sx,sy in ((0,0),(1,0),(1,1),(0,1)):
            X=x1 if sx else x0; Y=y1 if sy else y0
            dx=-c if sx else c; dy=-c if sy else c
            P+= [(X+dx,Y,z),(X,Y+dy,z)]
    return np.array(P,float)
def hull(P): return M.hull_points(np.asarray(P,float).tolist())
def offs(P,d):
    """convex hull of P moved inwards by d on every face (d<0 = outwards): constant wall thickness"""
    h=ConvexHull(P); eq=np.unique(h.equations.round(9),axis=0).copy(); eq[:,3]+=d
    return hull(HalfspaceIntersection(eq,P.mean(0)).intersections)
def U(*a):
    r=a[0]
    for b in a[1:]: r=r+b
    return r
mir=lambda m:m.mirror([0,1,0])
# ---------- servo frame: local x along body (horn axis at +12.5), z = horn axis
def frame(c,ex,ez):
    ex,ez=np.array(ex,float),np.array(ez,float); ey=np.cross(ez,ex); T=np.eye(4); T[:3,0],T[:3,1],T[:3,2],T[:3,3]=ex,ey,ez,c; return T
def tf(m,T): return m.transform(T[:3,:].tolist())
HX=[(12.5+a,b) for a in(-4.95,4.95) for b in(-4.95,4.95)]
def sv_plate_cut():   # cut-outs in a plate lying at local z 16..18.4 (front face mount)
    r=U(cyl((12.5,0,10),'z',10.8,12),box(-23.2,6,-7.4,7.4,10,22))
    for x in(-16.5,4.2):
        for y in(-10.25,10.25): r=r+cyl((x,y,10),'z',1.2,12,seg=16)
    return r
def sv_neg(ext=30):    # sleeve pocket, servo slides in along -x
    return U(box(-23,ext,-12.7,12.7,-16.1,16.1),box(-23,ext,-7.6,7.6,0,17.3),box(-23,ext,-9.6,9.6,-18,0),
             *[cyl((-16.5,y,14),'z',1.2,12,seg=16) for y in(-10.25,10.25)],*[cyl((-20.7,y,-14),'-z',1.2,12,seg=16) for y in(-10.25,10.25)])
def horn_holes(z0,h,d=3.3,center=True):
    r=U(*[cyl((x,y,z0),'z',d/2,h,seg=20) for x,y in HX]); return r+cyl((12.5,0,z0),'z',3.6,h,seg=24) if center else r
# ---------- key dimensions
P=dict(wheel_r=35,wheel_w=20,axle_x=-50,omni_r=24,omni_x=55,ys=45.0, ya=81.0, z_sh=258.0, z_tt=299.6, phone=(8.75,163.4,78.0), phone_x=33.0, phone_z0=318.0)
ys,ya,zsh=P['ys'],P['ya'],P['z_sh']
zroll=zsh-12.5; zelb_c=zroll-45; zelb=zelb_c-12.5; ztilt=323.0; zn=P['z_tt']-18.3
SV={ # name:(frame, link)
 'wheel_L':(frame((-37.5,ys,35),(-1,0,0),(0,1,0)),'base'),'wheel_R':(frame((-37.5,-ys,35),(-1,0,0),(0,-1,0)),'base'),
 'shoulder_pitch_L':(frame((0,62-18.7,zsh+12.5),(0,0,-1),(0,1,0)),'base'),'shoulder_pitch_R':(frame((0,-62+18.7,zsh+12.5),(0,0,-1),(0,-1,0)),'base'),
 'neck_pan':(frame((-12.5,0,zn),(1,0,0),(0,0,1)),'base'),
 'neck_tilt':(frame((0,0,ztilt+12.5),(0,0,-1),(0,1,0)),'head'),
 'shoulder_roll_L':(frame((0,ya,zsh),(0,0,-1),(1,0,0)),'shoulder_L'),'shoulder_roll_R':(frame((0,-ya,zsh),(0,0,-1),(1,0,0)),'shoulder_R'),
 'elbow_L':(frame((0,ya,zelb_c),(0,0,-1),(0,1,0)),'upperarm_L'),'elbow_R':(frame((0,-ya,zelb_c),(0,0,-1),(0,-1,0)),'upperarm_R')}
J={ # joint: (parent, child, origin, axis, range deg, servo). axis sign: + = natural direction given in note
 'neck_pan':('base','neck',(0,0,300),(0,0,1),(-80,80)),'neck_tilt':('neck','head',(0,0,ztilt),(0,1,0),(-25,25))}
for s,k in(('L',1),('R',-1)):
    J['shoulder_pitch_'+s]=('base','shoulder_'+s,(0,k*62,zsh),(0,-1,0),(-50,120))
    J['shoulder_roll_'+s]=('shoulder_'+s,'upperarm_'+s,(0,k*ya,zroll),(k,0,0),(-5,100))
    J['elbow_'+s]=('upperarm_'+s,'forearm_'+s,(0,k*ya,zelb),(0,-1,0),(0,105))
    J['wheel_'+s]=('base','wheel_'+s,(P['axle_x'],k*(ys+18.7),35),(0,1,0),None)
    J['omni_'+s]=('base','omni_'+s,(P['omni_x'],k*ys,24),(0,1,0),None)
parts={}  # name:(manifold, link, material)
def add(n,m,link,mat):
    assert not m.is_empty() and m.status().name=='NoError',n
    parts[n]=(m,link,mat)
def pair(n,m,link,mat):
    add(n+'_L',m,link+'_L' if link!='base' else link,mat); add(n+'_R',mir(m),link+'_R' if link!='base' else link,mat)
ins=lambda p,ax,h=6.5:cyl(p,ax,2.0,h,seg=24)   # M3 heat-set insert pocket (4.0 mm)
m3=lambda p,ax,h:cyl(p,ax,1.7,h,seg=24)
# ---------- FOOT
sf=[(12,-66,80,20,63.3,5),(30,-70,88,16,63.3,7),(54,-66,64,16,63.3,7),(62,-52,26,20,58,6)]
RD=[(96,40,28),(70,40,58)]
F=np.vstack([pts_sec(sf),RD]); Fc=np.vstack([pts_sec([(-3,-66,80,20,63.3,5)]+sf[1:]),RD])
foot=hull(F)-offs(Fc,2.4)
for x,y in((16,22),(16,57),(-59,21.5)): foot=foot+(cyl((x,y,14.6),'z',3.8,12)+box(x-3.8,x+3.8,*( (y,y+4.5) if y>40 else (y-4,y) ),14.6,26.6)^hull(F))
foot=foot+(U(cyl((55,16,24),'y',6,14),cyl((55,60,24),'y',6,4.5),)^hull(F))
foot=foot-tf(sv_plate_cut(),SV['wheel_L'][0])-cyl((55,10,24),'y',2.15,60,seg=24)
for x,y in((16,22),(16,57),(-59,21.5)): foot=foot-ins((x,y,14.5),'z')
LB=[(x,y) for x in(-25,3) for y in(28,50)]
for x,y in LB: foot=foot-m3((x,y,50),'z',20)
foot=foot-cyl((-11,39,50),'z',7,20)
pair('foot',foot,'base','white')
cov=(offs(Fc,2.7)^box(-70,26,0,80,12,14.4))-U(*[m3((x,y,5),'z',20)+cyl((x,y,11),'z',3.1,2.0) for x,y in((16,22),(16,57),(-59,21.5))])
pair('foot_cover',cov,'base','ink')
# ---------- LEG
sl=[(62,-37,15,21,57,8),(100,-24,31,19,56,9),(118,-25,29,18,54,9),(150,-24,24,16,50,8)]
L=np.vstack([pts_sec(sl),[(38,37,106)]]); LT=[(x,y) for x in(-14,14) for y in(24,42)]
leg=hull(L)-(offs(L,2.2)^box(-90,90,0,90,69,143))
leg=leg-U(*[ins((x,y,61.9),'z') for x,y in LB],*[ins((x,y,150.1),'-z') for x,y in LT],cyl((-11,39,60),'z',7,12),cyl((0,33,140),'z',7,12))
pair('leg',leg,'base','white')
# ---------- PELVIS (battery bay)
sp=[(150,-30,30,-50,50,9),(162,-36,35,-52,52,10),(190,-34,30,-46,46,9)]
Q=pts_sec(sp); pel=hull(Q)-(offs(pts_sec(sp[:2]+[(205,-33,28.5,-43.5,43.5,9)]),2.6)^box(-99,99,-99,99,155,210))
for x in(-22,20):
    for y in(-39,39): pel=pel+(box(x-4.5,x+4.5,y-3.2,y+7,181.5,190) if y>0 else box(x-4.5,x+4.5,y-7,y+3.2,181.5,190))^hull(Q)
for y in(-43,43): pel=pel+(box(-26.7,-17,y-4,y+9,165,175) if y>0 else box(-26.7,-17,y-9,y+4,165,175))^hull(Q)
R=box(-80,-27,-48,48,154.7,186.0)
door=(hull(Q)^box(-80,-27.3,-47.7,47.7,155,185.7))-box(-32.5,0,-38.5,38.5,156,184.5)
for y in(-43,43): door=door-m3((-60,y,170),'x',50)-cyl((-60,y,170),'x',3.1,27)
pel=pel-R
for y in(-43,43): pel=pel-ins((-27.5,y,170),'x')
for x in(-22,20):
    for y in(-39,39): pel=pel-ins((x,y,190.1),'-z')
for s in(1,-1):
    for x,y in LT: pel=pel-m3((x,s*y,140),'z',20)-cyl((x,s*y,153),'z',3.1,9)
    pel=pel-cyl((0,s*33,140),'z',7,20)
add('pelvis',pel,'base','ink'); add('battery_door',door,'base','ink')
# ---------- TORSO
st=[(190,-34,30,-46,46,9),(222,-41,40,-50,50,10),(245,-43,44,-61.6,61.6,10),(284,-43,38,-61.6,61.6,10),(294.5,-42,30,-61.6,61.6,10),(299.6,-40,24,-57,57,9)]
T=np.vstack([pts_sec(st),[(35,0,190),(47,0,222),(52,0,247),(45,0,284)]]); TO=hull(T); Ti=offs(T,2.4)^box(-99,99,-99,99,193,299)
split=14.0; tor=(TO-Ti)^box(-99,split,-99,99,0,400)
PS=[(40,199),(-40,199),(46.5,236),(-46.5,236)]
for y,z in PS:
    s=np.sign(y); b=box(2,split,min(y-4*s,y+9*s),max(y-4*s,y+9*s),z-4,z+4); tor=tor+(b^TO)
for n in('shoulder_pitch_L','shoulder_pitch_R','neck_pan'): tor=tor-tf(sv_plate_cut(),SV[n][0])
for y,z in PS: tor=tor-ins((split+.1,y,z),'-x')
for x in(-22,20):
    for y in(-39,39): tor=tor-m3((x,y,180),'z',20) if x<split else tor
tor=tor-box(-12,8,-30,30,185,196)-box(-60,-30,-9.7,9.7,207,220)       # cable slot, rocker switch 19.4x13
for z in(232,240,248,256): tor=tor-box(-60,-30,-22,22,z,z+3)          # vents
add('torso',tor,'base','white')
ch=(TO^box(split+.2,99,-99,99,0,400))-(offs(T,2.4)^box(-99,99,-99,99,193,297.2))
for y,z in PS: ch=ch-m3((0,y,z),'x',80)
for y,z in PS:
    s=np.sign(y); b=box(split+.2,60,min(y-4*s,y+9*s),max(y-4*s,y+9*s),z-4,z+4); ch=ch+((b^TO)-m3((0,y,z),'x',80)-cyl((split+4,y,z),'x',3.2,60))
for y in(-39,39): ch=ch-m3((20,y,180),'z',20)-cyl((20,y,192.5),'z',3.2,8)
def prism(p,x0,x1): return M.extrude(CrossSection([p]),x1-x0).transform([[0,0,1,x0],[1,0,0,0],[0,1,0,0]])
dia=[(-13,262),(0,244),(13,262),(0,280)]
emb=((offs(T,-1.4)-offs(T,0.8))^prism(dia,20,99))
ch=ch-(prism([(-13.2,262),(0,243.7),(13.2,262),(0,280.3)],20,99)-offs(T,0.8))
add('chest',ch,'base','white')
tri=lambda a:prism(a,20,99)
add('emblem',emb-box(0,99,-.35,.35,200,300)-box(0,99,-20,20,261.6,262.3),'base','red')
tray=U(box(-8,-5.4,-41,41,196,243),box(-8,9,-35,-25,193.2,196),box(-8,9,25,35,193.2,196))
tray=tray-U(m3((3,-30,190),'z',10),m3((3,30,190),'z',10),box(-9,0,-6,6,190,203))
tray=tray^offs(T,2.8)
tor=parts['torso'][0]-m3((3,-30,180),'z',20)-m3((3,30,180),'z',20)-cyl((-27,40,262),'y',4,40)-cyl((-27,-40,262),'-y',4,40)-cyl((-20,-21,290),'z',4,20); parts['torso']=(tor,'base','white')
add('electronics_tray',tray,'base','ink')
# ---------- SHOULDER block (on pitch horn, holds roll servo)
fr=SV['shoulder_roll_L'][0]
so=pts_sec([(-28.5,-16.8,11.5,-15.5,15.5,5),(-21,-16.8,15.4,-20,20,6),(-5,-16.8,15.4,-20,20,6)])   # (local x as 'z'), y, z
so=so[:,[2,0,1]]
sh=hull(so)+hull(pts_sec([(-10,-16.8,-12.7,-13,13,4),(11,-16.8,-12.7,-11,11,6)])[:,[2,0,1]])
sh=sh-sv_neg(); sh=tf(sh,fr)
sh=sh+cyl((0,62,zsh),'y',10,2.3)
hp=frame((0,43.3,zsh+12.5),(0,0,-1),(0,1,0))
sh=sh-tf(horn_holes(15,12),hp)-U(*[cyl((x,ya-12.5,z),'-y',3.1,2.4,seg=24) for x in(-4.95,4.95) for z in(zsh-4.95,zsh+4.95)])
pair('shoulder',sh,'shoulder','ink')
# ---------- U bracket in servo-local frame
def ubr(w=11,pl=3.5,rb=10.4):
    zf,zr=19.9,-18.9
    def side(z0,z1,r): return M.hull(cyl((12.5,0,z0),'z',r,z1-z0)+box(30.5,34.5,-w-1,w+1,z0,z1))
    u=U(side(zf,zf+pl,w),side(zr-pl,zr,rb),box(30.5,34.5,-w-1,w+1,zr-pl,zf+pl),cyl((12.5,0,18.7),'z',9.8,1.3),cyl((12.5,0,-19),'z',9.8,1.3))
    return u-horn_holes(18,8)-horn_holes(-25,8)
fe=SV['elbow_L'][0]
eo=pts_sec([(-26.5,-13,13,-17,17,4),(-20,-15.2,15.2,-19.7,19.7,5),(-5,-15.2,15.2,-19.7,19.7,5)])[:,[2,0,1]]
ua=tf(ubr(),fr)+tf(hull(eo),fe)-tf(sv_neg(),fe)
pair('upper_arm',ua,'upperarm','ink')
sfa=[(zelb-18.4,-12,12,ya-22,ya+23,6),(zelb-34,-15,16,ya-19,ya+19,7),(zelb-60,-11,12,ya-13,ya+13,5)]
FA=pts_sec(sfa); fa=tf(ubr(),fe)+(hull(FA)-(offs(FA,2.2)^box(-99,99,0,199,zelb-54,zelb-22.5)))
fa=fa-ins((-0,ya-6,zelb-60.1),'z')-ins((0,ya+6,zelb-60.1),'z')
pair('forearm',fa,'forearm','white')
zh=zelb-60.3
palm=hull(pts_sec([(zh,-10,11,ya-11,ya+11,4),(zh-14,-12,14,ya-10,ya+10,5),(zh-22,-10,14,ya-9,ya+9,4)]))
fing=U(*[hull(pts_sec([(zh-20,-3,13,ya+y-4,ya+y+4,2),(zh-34,2,14,ya+y-3.4,ya+y+3.4,2),(zh-41,6,13.5,ya+y-2.6,ya+y+2.6,1.5)])) for y in(-4.6,4.6)])
thumb=hull(pts_sec([(zh-6,6,14,ya-11,ya-3,2),(zh-17,15,23,ya-11,ya-4,2),(zh-29,18,23.5,ya-10,ya-5,1.5)]))
hand=palm+fing+thumb-U(*[m3((0,ya+y,zh-30),'z',40)+cyl((0,ya+y,zh-40),'z',3.1,34) for y in(-6,6)])
pair('hand',hand,'forearm','ink')
# ---------- HEAD
fp=SV['neck_pan'][0]; ft=SV['neck_tilt'][0]
yk=tf(ubr(),ft)
yk=yk^box(-50,50,-50,50,ztilt-22.1,400)
yk=yk+cyl((0,0,300),'z',10,2.2)-tf(horn_holes(15,12),fp)-U(*[cyl((x,y,304),'z',3.1,4,seg=24) for x in(-4.95,4.95) for y in(-4.95,4.95)])
add('neck_yoke',yk,'neck','ink')
px,(pt,pw,ph),pz=P['phone_x'],P['phone'],P['phone_z0']; pcz=pz+ph/2
hs=[(22,-68,68,316,398,14),(12,-68,68,316,398,14),(-22,-56,56,326,390,14),(-32,-44,44,336,380,12)]
H=np.vstack([pts_sec(hs)[:,[2,0,1]],[(-36,0,358),(-27,0,392)]]); HO=hull(H)
trayh=HO^box(19,22,-99,99,300,420)
to=pts_sec([(-26.3,-15.2,19.5,-19.7,19.7,4),(-5,-15.2,19.5,-19.7,19.7,4)])[:,[2,0,1]]   # local y = world -x (ey=ez x ex)
to[:,1]*=-1
trayh=trayh+tf(hull(to),ft)-tf(sv_neg(),ft)
trayh=trayh+box(21.9,px,-29,29,336,384)-box(24,99,-23,23,341,379)-box(15,99,-25,25,300,315.0)
trayh=trayh+box(19,49.5,-21,21,315,pz)+box(47.0,49.5,-21,21,315,pz+1.8)+hull(pts_sec([(300,19,22,-21,21,.5),(300.5,19,22,-21,21,.5)])).translate([0,0,15.5])
SL=[(z) for z in(pcz-14,pcz+14)]
for s in(1,-1):
    for z in SL: trayh=trayh-M.hull(m3((10,s*40,z),'x',30)+m3((10,s*60,z),'x',30))
HP=[(60,326),(-60,326),(60,388),(-60,388)]
HP=[(s*56,z) for s in(1,-1) for z in(326,388)]
for y,z in HP: trayh=trayh-m3((0,y,z),'x',40)-cyl((20.2,y,z),'x',3.1,10)
trayh=trayh-box(10,40,-12,12,398-6,420)
add('head_tray',trayh,'head','ink')
hsh=(HO-offs(H,2.2)-box(10,99,-99,99,300,420))+((HO^box(9,18.8,-99,99,300,420))-offs(H,2.2))
for y,z in HP: hsh=hsh+(box(6,18.8,y-6,y+6,z-7,z+7)^HO)
for y,z in HP: hsh=hsh-ins((18.9,y,z),'-x')
hsh=hsh-box(-29,20,-27,27,300,335)
for y in range(-24,25,8): hsh=hsh-box(-40,-25,y-1.5,y+1.5,348,372)
add('head_shell',hsh,'head','white')
ye=pw/2
jaw=U(box(22.2,25.2,36,ye+4.5,pcz-20,pcz+20),
  hull(pts_sec([(22.2,ye+.4,ye+5,pcz-24,pcz+24,2),(36,ye+.4,ye+9,pcz-27,pcz+27,4),(49.5,ye+.4,ye+4.5,pcz-22,pcz+22,2)])[:,[2,0,1]]),
  box(px+pt+5,49.5,ye-2.2,ye+1,pcz-20,pcz+20))
jaw=jaw-U(*[m3((10,53,z),'x',30)+cyl((23.4,53,z),'x',3.1,6) for z in SL])-box(28,45,ye-5,ye+30,pcz-7,pcz+7)
pair('phone_jaw',jaw,'base','red'); parts['phone_jaw_L']=(jaw,'head','red'); parts['phone_jaw_R']=(mir(jaw),'head','red')
# ---------- WHEEL
yw=ys+18.7
hub=cyl((-50,yw+2.5,35),'y',29,20,seg=96)-cyl((-50,yw+6.5,35),'y',25.5,17,seg=96)+cyl((-50,yw,35),'y',10,3)
a=np.arange(6)*np.pi/3; cone=[(-50+24.5*np.cos(t),yw+6,35+24.5*np.sin(t)) for t in a]+[(-50+20*np.cos(t+np.pi/6),yw+15,35+20*np.sin(t+np.pi/6)) for t in a]+[(-50+9.5*np.cos(t),yw+21.5,35+9.5*np.sin(t)) for t in a]
hub=hub+(hull(cone)-cyl((-50,yw+6,35),'y',8.4,30))
hw=frame((-37.5,ys,35),(-1,0,0),(0,1,0))
hub=hub-tf(horn_holes(15,20),hw)
for k in range(6):
    t=k*np.pi/3; 
hub=hub+U(*[box(-1.2,1.2,-.1,1.2,-29.0,-27).rotate([0,0,0]).translate([0,0,0]).rotate([0,k*30,0]).translate([-50,yw+10,35]) for k in range(1)])*0 if False else hub
pair('wheel_hub',hub,'wheel','red')
ty=cyl((-50,yw+2.5,35),'y',35,20,seg=120)-cyl((-50,yw,35),'y',29.05,30,seg=96)
ty=ty-U(*[box(-1.3,1.3,yw+2,yw+24,34,40).rotate([0,k*15,0]).translate([-50,0,35]) for k in range(24)])
pair('tyre',ty,'wheel','tpu')
if __name__=='__main__':
    tot=0
    for n,(m,l,c) in parts.items():
        t=tm(m); b=t.extents; v=m.volume()/1000; print(f"{n:18s}{l:12s}{c:6s} {b.round(0)} vol {v:6.1f} cm3 watertight {t.is_watertight} bodies {len(m.decompose())}"); tot+=v
    print('total cm3',round(tot,1))
