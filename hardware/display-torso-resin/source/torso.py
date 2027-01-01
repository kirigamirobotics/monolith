"""Resin display version of Monolith's torso and a fixed neck, for the Anycubic Photon Mono 4 Ultra (no motors needed).
Robot frame, mm: x forward, y left, z up. usage: torso.py <out>   (needs monolith.py from ../../source on the path)"""
import sys,os,numpy as np,trimesh,pickle
from cad import M,box,cyl,U,tm,fromtm,CrossSection,mir
from scipy.spatial.transform import Rotation as Ro
D=pickle.load(open('/tmp/m.pkl','rb')); G=lambda n:fromtm(trimesh.Trimesh(*D[n][:2],process=False))
NX,ZT=8.5,340.0
def hexa(p,ax,af,h): return cyl(p,ax,af/2/np.cos(np.pi/6),h,seg=6)
def poly(P):
    c=CrossSection([[tuple(map(float,p)) for p in P]]); return c if c.area()>1e-6 else CrossSection([[tuple(map(float,p)) for p in P[::-1]]])
def okt(x0,x1,y0,y1,c,z0,z1): return M.extrude(poly([(x0+c,y0),(x1-c,y0),(x1,y0+c),(x1,y1-c),(x1-c,y1),(x0+c,y1),(x0,y1-c),(x0,y0+c)]),z1-z0).translate([0,0,z0])
PLATE=[(y,326.0) for y in(-37,37)]+[(y,246.0) for y in(-29,29)]
FOOT=[(x,y) for x in(-12.0,9.0) for y in(-39.4,39.4)]
def outer(m,sx,y,z):
    b=(m^box(-99,99,y-4.6,y-4.2,z-.3,z+.3)).bounding_box(); return b[3] if sx>0 else b[0]
def chassis():
    c=G('chassis'); hullc=M.hull(c); r=c
    for y,z in PLATE:
        for sx,pn in((1,'chest_plate'),(-1,'back_plate')):
            s=[q for q in D['screws'] if q[2]=='base' and abs(q[0][1]-y)<.1 and abs(q[0][2]-z)<.1 and q[1][0]==sx][0][0][0]   # screw seat on the plate
            tip=s-sx*8; a='-x' if sx>0 else 'x'
            # solid boss with a through hole; the nut is pulled into a six-sided pocket from inside
            boss=cyl((s,y,z),a,5.4,8.6)^hullc; r=r+boss
            nb=tip+sx*2.7
            r=r-cyl((s+sx,y,z),a,1.75,20,seg=32)-hexa((nb,y,z),a,5.8,9)
    return r
def neck():
    y=G('neck_yoke'); s=G('c_servo_neck_tilt'); cr=G('tilt_cradle')
    n=U(y,s,cr,box(-3.5,20.5,-11.9,11.9,375,419),cyl((NX,-21.5,384.4),'y',8,43.5),box(0,17,-17,17,398,412),cyl((NX,0,340.2),'z',9,18))
    n=n-box(0.5,60,-9.3,9.3,370,416)                                     # hollow, open towards the back of the head plate
    for yy,z in((-9,426.2),(9,426.2),(-25,406.4),(25,406.4)):
        n=n+(cyl((22.8,yy,z),'-x',4.4,8.5)^box(13.8,22.8,-29.6,29.6,395,430.4))      # old insert hole filled
        n=n-cyl((23,yy,z),'-x',1.75,8,seg=32)
        n=n-(box(18.1,20.9,yy-2.9,yy+2.9,z-3.2,450) if abs(yy)<10 else box(18.1,20.9,min(yy-3.2*np.sign(yy),np.sign(yy)*60),max(yy-3.2*np.sign(yy),np.sign(yy)*60),z-2.9,z+2.9))   # nut slides in
    key=lambda d:CrossSection.circle(10.8+d,96).translate([NX,0])+poly([(-27.2-d,-7.4-d),(NX,-7.4-d),(NX,7.4+d),(-27.2-d,7.4+d)])
    n=n+M.extrude(key(2.6),2.2).translate([0,0,ZT+.02])+M.extrude(key(-.35),2.3).translate([0,0,ZT-2.2])   # flange on the roof, key through the neck opening
    n=n-cyl((NX,0,330),'z',1.75,23,seg=32)-box(-40,NX+3.3,-2.9,2.9,346,348.8)
    return n
def clamp(): return okt(-9,24,-17,17,4,333,337.55)-cyl((NX,0,320),'z',1.75,30,seg=32)
def knob(): return cyl((NX,0,326.4),'z',8.5,6.6,seg=12)-cyl((NX,0,320),'z',1.75,30,seg=32)-hexa((NX,0,326.3),'z',5.8,3.3)
def shoulder(k):
    s=G('c_servo_shoulder_pitch_'+k); sg=1 if k=='L' else -1
    return (s^box(-99,99,*sorted((sg*54.5,sg*70)),200,400))-box(-99,99,*sorted((sg*57.8,sg*70)),333.4,400)   # clear of the shoulder frame
def stand():
    b=okt(-58,76,-56,56,18,212,216.5)-okt(-37,55,-27,27,11,200,230)
    for x,y in FOOT:
        q=np.sign(y); b=b+cyl((x,y,216),'z',6.2,16.15)+M.hull(cyl((x,y,216),'z',6.2,8)+cyl((x,y,216.1),'z',8.5,.4))
        b=b-cyl((x,y,222),'z',1.75,20,seg=32)-box(x-2.9,x+2.9,*sorted((y-q*3.3,q*80)),227.6,230.4)
    return b-U(*[box(-14.7,-7.3,*sorted((k*26,k*35.1)),221.5,240) for k in(1,-1)])      # room for the battery posts under the chassis
def build():
    return dict(chassis=chassis(),back_plate=G('back_plate'),belt=G('belt'),shoulder_frame_L=G('shoulder_frame_L'),shoulder_frame_R=G('shoulder_frame_R'),
                shoulder_cover_L=shoulder('L'),shoulder_cover_R=shoulder('R'),display_neck=neck(),neck_clamp=clamp(),neck_knob=knob(),display_stand=stand())
if __name__=='__main__':
    P=build()
    for n,m in P.items(): d=m.decompose(); print(f'{n:18}',np.round(np.subtract(m.bounding_box()[3:],m.bounding_box()[:3]),1),'ml',round(m.volume()/1000,1),'bodies',[round(x.volume()) for x in d])
    pickle.dump({n:(tm(m).vertices,tm(m).faces) for n,m in P.items()},open('/tmp/t.pkl','wb'))
