"""LOOK STUDY ONLY: Monolith with sheet-metal style brackets and visible motors. Same motors, joints, phone and battery as Monolith v2.2."""
from models import *
import models
from cad import pts_sec,hull,offs
from manifold3d import JoinType as JT
def poly(P,r=0):
    c=CrossSection([[tuple(map(float,p)) for p in P]])
    if c.area()<1e-6: c=CrossSection([[tuple(map(float,p)) for p in P[::-1]]])
    return c.offset(-r,JT.Miter).offset(r,JT.Round) if r else c
def slot(x,y,w,h,a=0,sk=0):   # chamfered window
    c=min(w,h)*.28; P=[(-w/2+c,-h/2),(w/2-c,-h/2),(w/2,-h/2+c),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c),(-w/2,-h/2+c)]
    P=[(u+sk*v,v) for u,v in P]; return poly(P).rotate(a).translate([x,y])
def chev(x,y,w,h,t): return poly([(x-w/2,y),(x,y-h),(x+w/2,y),(x+w/2,y+t),(x,y-h+t),(x-w/2,y+t)])
def circ(x,y,r): return CrossSection.circle(r,40).translate([x,y])
XZ=lambda y0,t:[[1,0,0,0],[0,0,-1,y0+t],[0,1,0,0]]      # (u,v)->(x,z), thickness y0..y0+t
YZ_=lambda x0:[[0,0,1,x0],[1,0,0,0],[0,1,0,0]]           # (u,v)->(y,z), thickness x0..
XY=lambda z0:[[1,0,0,0],[0,1,0,0],[0,0,1,z0]]
def pl(c,t,T): return M.extrude(c,t).transform(T)
def solid():
    B=mono(); B.name='solid'; keep={'heel_roller','tyre','wheel_disc','wheel_cap','wheel_ring','palm','fingers','finger_pads','thumb_pad','electronics_tray','neck_yoke'}
    for n in list(B.parts):
        if (n[:-2] if n[-2:] in('_L','_R') else n) not in keep: del B.parts[n]
    B.screws=[]; T2=2.2
    def sc(p,d,l,both=True):
        B.scr(p,d,l)
        if both: B.scr((p[0],-p[1],p[2]),(d[0],-d[1],d[2]),l.replace('_L','_R'))
    ya,zs,zr,zc,ze=YA,ZS,B.zr,B.zc,B.ze
    # ---------- shoulder: C-bracket round the open roll motor
    o=poly([(-17,zs-14),(-12,zs-19),(12,zs-19),(17,zs-14),(17,zs+20),(11,zs+26),(-11,zs+26),(-17,zs+20)])
    inn=pl(o,T2,XZ(ya-15,T2)); top=pl(poly([(-11,ya-15),(11,ya-15),(11,ya+15),(-11,ya+15)])-slot(0,ya,11,16),T2,XY(zs+23.8))
    out=poly([(-17,zs+6),(17,zs+6),(17,zs+20),(11,zs+26),(-11,zs+26),(-17,zs+20)])-slot(0,zs+15,17,7.5)
    br=inn+top+pl(out,T2,XZ(ya+15-T2,T2)); hub=cyl((0,YSH+.05,zs),'y',11,ya-15-YSH)
    B.pair('sh_bracket',br+hub,'shoulder','metal')
    for x in(-13,13): sc((x,ya+15,zs+16),(0,1,0),'shoulder_L')
    # ---------- upper arm: two bent plates from the shoulder motor to the elbow motor, joined by a web
    def bent(s,sg):
        a=x_o=(20.0 if sg>0 else 19.6); 
        up_=pl(CrossSection.circle(12.5,72).translate([ya,zr])+poly([(ya-12.5,zr),(ya-12.5,zr-15),(ya+12.5,zr-15),(ya+12.5,zr)]),T2,YZ_(x_o if sg>0 else -x_o-T2))
        lowp=poly([(ya-15,ze+30),(ya+15,ze+30),(ya+15,ze-5),(ya+10,ze-10),(ya-10,ze-10),(ya-15,ze-5)])-slot(ya,ze+10,18,20)
        low=pl(lowp,T2,YZ_(13.0 if sg>0 else -13.0-T2)); xi=13.0
        e=lambda x,z,w:box(min(sg*x,sg*(x+T2)),max(sg*x,sg*(x+T2)),ya-w,ya+w,z,z+.6)
        return up_+low+M.hull(e(x_o,zr-15.3,12.5)+e(xi,ze+29.6,15))
    ub=bent(1,1)+bent(1,-1)+box(-17,17,ya-12,ya+12,ze+37.0,ze+39.2)
    ub=ub-cyl((-40,ya,zr),'x',3.6,80); ub=ub-U(*[cyl((-40,ya+a,zr+b),'x',1.6,80) for a in(-4.95,4.95) for b in(-4.95,4.95)])
    B.pair('arm_bracket',ub,'upperarm','metal')
    B.pair('cap_sf',cyl((22.2,ya,zr),'x',8.6,1.8,seg=96),'upperarm','core'); B.pair('cap_sb',cyl((-21.8,ya,zr),'-x',8.6,1.8,seg=96),'upperarm','core')
    # ---------- forearm: fork on the elbow motor, tapered channel with windows
    def side(sg):
        yo=ya+(19.9 if sg>0 else -19.5); w=13.2
        f=pl(CrossSection.circle(w,72).translate([0,ze])+poly([(-w,ze),(-w,ze-20),(-11.5,ze-34),(11.5,ze-34),(w,ze-20),(w,ze)])-slot(0,ze-24,12,8),T2,XZ(yo if sg>0 else yo-T2,T2))
        lo=pl(poly([(-9.5,ze-75),(11.5,ze-75),(11.5,ze-40),(-11.5,ze-40)])-slot(.3,ze-56,12.5,20),T2,XZ(ya+sg*13.5-(0 if sg>0 else T2),T2))
        e=lambda y,z:box(-11.5,11.5,min(y,y+sg*T2),max(y,y+sg*T2),z,z+.6)
        return f+lo+M.hull(e(yo,ze-34.4)+e(ya+sg*13.5,ze-40.4))
    web=poly([(ya-15.7,ze-75),(ya+15.7,ze-75),(ya+15.7,ze-41),(ya-15.7,ze-41)])
    fa=side(1)+side(-1)+pl(web,T2,YZ_(9.4))+pl(web-slot(ya,ze-52,19,13),T2,YZ_(-9.6))+box(-9.6,11.6,ya-15.7,ya+15.7,ze-77,ze-74.8)
    fa=fa-cyl((2,ya,ze-80),'z',3.0,9)-cyl((0,ya-40,ze),'y',3.6,80); fa=fa-U(*[cyl((a,ya-40,ze+b),'y',1.6,80) for a in(-4.95,4.95) for b in(-4.95,4.95)])
    B.pair('forearm_channel',fa,'forearm','metal'); co=box(-7.2,9.2,ya-13.3,ya+13.3,ze-74.6,ze-41)-box(-5.4,5.4,ya-2,ya+2,ze-60,ze-40)-cyl((2,ya,ze-80),'z',3,30)-cyl((0,ya,ze-46),'z',3,9); co=co+(M.hull(box(-10.5,10.5,ya-18.9,ya+19.3,ze-33,ze-22)+box(-7.2,9.2,ya-13.3,ya+13.3,ze-42,ze-40.5))-cyl((0,ya,ze-50),'z',4,20)); B.pair('forearm_core',co,'forearm','core')
    B.pair('cap_eo',cyl((0,ya+22.1,ze),'y',8.6,1.8,seg=96),'forearm','core'); B.pair('cap_ei',cyl((0,ya-21.7,ze),'-y',8.6,1.8,seg=96),'forearm','core')
    # ---------- torso: faceted dark tub + metal front, back and shoulder plates
    st=[(236,-29,27,-43,43,7),(262,-34,32,-50,50,8),(290,-37,36,-60.0,60.0,9),(326,-37,35,-60.0,60.0,9),(ZT,-31,28,-56.5,56.5,8)]
    P=pts_sec(st); to=hull(P); ti=offs(P,2.4); sh=to-ti
    TS=[B.SV[n][0] for n in('shoulder_pitch_L','shoulder_pitch_R')]
    win=U(*[box(-15,15,min(k*30,k*70),max(k*30,k*70),286.6,337.6) for k in(1,-1)])
    vs=U(*[tf(box(-23.4,23.4,-13,13,-20.2,16.2),B.SV[n][0]) for n in('shoulder_pitch_L','shoulder_pitch_R','neck_pan')])
    tub=(sh-win-vs-box(-28,0,-8,8,330,345)-cyl((NX,0,ZT-9),'z',12.5,20)-cyl((-12,-18.5,ZT-9),'z',3.6,20)-box(-15,6,-30,30,230,240))
    front=slot(0,284,58,64); fw=pl(front,60,YZ_(5)); bw=pl(slot(0,262,23,17),60,YZ_(-60)); tub=tub-fw-bw
    tub=max(tub.decompose(),key=lambda d:d.volume())
    B.add('chassis',tub,'base','shell')
    lay=lambda d0,d1:offs(P,-d1)-offs(P,-d0)
    zf=lambda y,z:0
    # front armour plate: follows the front facets, with windows onto the boards and motors
    fc=poly([(-33,241),(33,241),(43,262),(43,318),(34,333),(-34,333),(-43,318),(-43,262)])
    fp=lay(.15,2.2)^pl(fc,99,YZ_(8)); B.add('chest_plate',fp,'base','metal')
    big=U(pl(text('KIRIGAMI',6.6,track=.8,bold=.36),99,YZ_(8)),pl(text('ROBOTICS',6.6,track=.8,bold=.36),99,YZ_(8)).translate([0,0,-11.2])).translate([0,0,309.4]); big=lay(1.2,2.4)^big
    B.parts['chest_plate']=(fp-big,'base','metal'); B.add('brand_chest',big,'base','inkd')
    bc=poly([(-32,241),(32,241),(42,262),(42,318),(34,333),(-34,333),(-42,318),(-42,262)])-slot(0,262,24,18)-U2(*[slot(0,286+5*i,30,2.6) for i in range(3)])
    bp=lay(.15,2.2)^pl(bc,99,YZ_(-107)); B.add('back_plate',bp,'base','metal')
    def on(P2,sx,z,y,off):   # x of the outer surface
        r=(offs(P,-2.2)^box(-99,99,y-.4,y+.4,z-.4,z+.4)).bounding_box(); return r[3] if sx>0 else r[0]
    for y,z in((37,326),(29,246)):
        for sx in(1,-1): sc((on(P,sx,z,y,0),y,z),(sx,0,0),'base')
    # shoulder frame plate round each open motor
    sf=poly([(-24,281),(24,281),(28,290),(28,326),(20,336),(-20,336),(-28,326),(-28,290)])-poly([(-13.6,288.4),(13.6,288.4),(13.6,334.0),(-13.6,334.0)])-circ(0,300,12.5)
    sp=pl(sf,40,XZ(35,40))^lay(.15,2.0); sp=max(sp.decompose(),key=lambda d:d.volume()); 
    B.pair('shoulder_frame',sp^box(-99,99,0,59.9+2.1,0,999),'base','metal')
    # ---------- waist, hips
    bo=hull(pts_sec([(232.2,-27,25,-41,41,7),(235.9,-27,25,-41,41,7)])); B.add('belt',bo-hull(pts_sec([(231,-23,21,-37,37,7),(237,-23,21,-37,37,7)])),'base','accent')
    hp=pts_sec([(180,-22,20,-30,30,7),(191,-31,28,-44,44,8),(222,-33,30,-47,47,8),(232,-30,27,-44,44,8)]); ho=hull(hp); hi=offs(hp,2.4)
    hips=(ho-hi)-box(-24,20,-41,41,196,240)+(ho^box(-40,40,-60,60,190.4,194)); hips=hips-box(-60,-24,-28,28,199,220)
    hx=(ho^half('x',20,1)).bounding_box()[3]
    t=pl(text('KIRIGAMI ROBOTICS',4.3,track=.45,bold=.17),6,YZ_(0)); lay2=lambda a,b:offs(hp,-b)-offs(hp,-a)
    hc=poly([(-37,197),(37,197),(41,202),(41,222),(37,227),(-37,227),(-41,222),(-41,202)]); hf=lay2(.1,1.8)^pl(hc,99,YZ_(8)); brd=(lay2(1.0,2.0)^t_front(212))
    B.add('hips',hips,'base','shell'); B.add('hip_plate',hf,'base','metal')
    hb=lay2(.1,1.8)^pl(hc,99,YZ_(-107)); B.add('battery_door',hb,'base','metal')
    lay3=lay
    brb=(lay(1.4,2.4)^U(txt_back('KIRIGAMI',5.4,319.1,track=.85,bold=.24),txt_back('ROBOTICS',5.4,310.4,track=.85,bold=.24))); m,l,c=B.parts['back_plate']; B.parts['back_plate']=(m-brb,l,c); B.add('brand_back',brb,'base','inkd')
    for y,z in((38,223),(38,201)):
        for sx in(-1,): 
            r=(offs(hp,-1.8)^box(-99,99,y-.4,y+.4,z-.4,z+.4)).bounding_box(); sc((r[3] if sx>0 else r[0],y,z),(sx,0,0),'base')
    # ---------- legs: two cut-out plates each side of a slim black core, cable visible between them
    zt_,zb=192,62; xt,xb=-1,-28.6; yt,yb=31,YS
    ky=(yt-yb)/(zt_-zb); sheer=lambda m:m.transform([[1,0,0,0],[0,1,ky,yb-ky*zb],[0,0,1,0]])
    cx=lambda z:np.interp(z,[62,92,150,192],[-28.6,-22,-6,-1])
    prof=lambda w:[(cx(z)-w*f,z) for z,f in((62,.82),(80,.84),(104,.95),(150,1.12),(188,1.05))]+[(cx(z)+w*f,z) for z,f in((188,1.05),(150,1.12),(104,.95),(80,.84),(62,.82))]
    lp=poly(prof(18.5),1.5)-slot(cx(150),150,20,42,-12)-slot(cx(94),94,15,34,-14)
    sd=pl(lp,2.4,XZ(12.2,2.4))+pl(lp,2.4,XZ(-14.6,2.4)); core=pl(poly(prof(16),1),24.2,XZ(-12.1,24.2))
    ties=U(*[cyl((cx(z)+d,-12.3,z),'y',3.1,24.6) for z,d in((180,12),(180,-12),(121,12.5),(121,-12.5),(72,9),(72,-9))])
    B.pair('leg_plates',sheer(sd)-ho,'base','metal'); B.pair('leg_core',sheer(core+ties)-tubeish(cx,ky,yb,zb)-ho,'base','core')
    yy=lambda z:yb+ky*(z-zb)
    for z,d in((122,0),):
        for s in(1,-1): sc((cx(z)+d,yy(z)+s*14.6,z),(0,s,0),'base')
    B.pair('ankle',hull(pts_sec([(55.5,-46,-10,YS-18,YS+17,5),(61.8,-43,-13,YS-16.5,YS+16.5,5)])),'base','metal')
    for x in(-42,-15):
        for y in(-13,13): sc((x,YS+y,59.2),(0,0,1),'base') if False else None
    # ---------- feet: wide dark tray + metal deck with the wheel motor in the open
    ys=YS; sv_=B.SV['wheel_L'][0]
    F=np.vstack([pts_sec([(9,-104,92,ys-24,ys+19.5,8),(22,-108,98,ys-26,ys+19.5,9),(34,-104,40,ys-25,ys+19.5,8)])]); ft=hull(F)
    sbx=tf(box(-23.6,23.6,-13.2,13.2,-26,30),sv_)
    tray=ft-sbx-cyl((OX,ys-15.2,OR),'y',OR+2.6,30.4,seg=96)-cyl((-96,ys-7.5,11),'y',10,15)-box(-112,-92,ys-7.5,ys+7.5,0,14)-box(-26,30,ys-17,ys+14,12,31)
    tray=tray-cyl((AX,ys+19.7,R),'y',R+2.5,60,seg=128)
    B.pair('foot_tray',tray,'base','shell')
    dk=poly([(-88,30),(-88,46),(-78,55.4),(-6,55.4),(20,36),(40,34.2),(40,30),(-20,30),(-26,33.5),(-32,33.5),(-32,53.0),(-80.5,53.0),(-80.5,30)])
    deckside=lambda y:pl(poly([(-92,24),(-92,44),(-80,55.4),(-6,55.4),(22,36),(62,31),(84,24),(62,18),(-20,18)])-slot(-52,40,46,18),2.2,XZ(y,2.2))
    top_=pl(poly([(-80,ys-26.5),(-6,ys-26.5),(-6,ys+17),(-80,ys+17)])-slot(-65,ys-5,20,25)-circ(-28.6,ys,5),2.2,XY(53.3))
    slope=M.hull(box(-7,-6,ys-26.5,ys+17,53.3,55.5)+box(21,22,ys-26.5,ys+17,34,36.2)); slope=slope
    dk=deckside(ys-28.5)+top_+slope
    B.pair('foot_deck',dk-cyl((AX,ys+19.0,R),'y',R+2.5,60,seg=128),'base','metal')
    for x,z in((62,24.5),): sc((x,ys-28.5,z),(0,-1,0),'base')
    for x in(-76,-10):
        for y in(-22,12): sc((x,ys+y,55.5),(0,0,1),'base')
    toe=pl(poly([(80,ys-22),(95,ys-13),(95,ys+7),(80,ys+16)]),2,XY(0))
    # ---------- head: slim frame round the phone, open tilt motor behind
    zh=B.zh; xf=(B.comps['phone_glass'][0]).bounding_box()[3]; xb=xf-8.75; wy,hz=78,163.4
    rrc=lambda w,h,c:poly([(-w/2+c,zh-h/2),(w/2-c,zh-h/2),(w/2,zh-h/2+c),(w/2,zh+h/2-c),(w/2-c,zh+h/2),(-w/2+c,zh+h/2),(-w/2,zh+h/2-c),(-w/2,zh-h/2+c)])
    ph=prism(rr(wy+1,hz+1,12.5),xb-3,xf+20).translate([0,0,zh]); 
    fr=pl(rrc(87,172.5,13),xf-xb+7,YZ_(xb-6.6))-ph; lip=pl(rrc(85,170.5,12.5),1.6,YZ_(xf+.4))-prism(rr(wy-3,hz-3,11),0,99).translate([0,0,zh])
    fr=fr-U(*[box(xb-3.5,xf-3,k*36 if k>0 else -60,60 if k>0 else -36,zh+z-23,zh+z+23) for k in(1,-1) for z in(0,)])
    B.add('phone_frame',fr+lip,'head','core')
    bk=rrc(76,158,12)-slot(0,zh+45,38,30); 
    bk=pl(bk,2.2,YZ_(xb-8.9))-U(*[box(0,99,k*33 if k>0 else -60,60 if k>0 else -33,zh-21.5,zh+21.5) for k in(1,-1)]); B.add('head_plate',bk,'head','metal')
    # clamps
    cl=[]
    for k in(1,-1):
        for z in(0,):
            c=box(xb-8.9,xf+2.0,k*43.6 if k>0 else -45.8,45.8 if k>0 else -43.6,zh+z-21,zh+z+21)+box(xb-8.9,xb-6.7,k*34 if k>0 else -45.8,45.8 if k>0 else -34,zh+z-21,zh+z+21)+box(xf+2.0,xf+3.6,k*39.8 if k>0 else -45.8,45.8 if k>0 else -39.8,zh+z-21,zh+z+21)
            c=c-pl(slot((xb+xf)/2-2,zh+z,8,26),200,XZ(-100,200)); cl.append(c)
            for zz in(-14,14): B.scr((xb-8.9,k*40.5,zh+z+zz),(-1,0,0),'head')
    B.add('phone_clamps',U(*cl),'head','metal')
    # tilt motor cradle bolted to the plate
    c=np.array(B.SV['neck_tilt'][0])[:3,3]; q=tf(box(-23.4,23.4,-12.9,12.9,-18,16.2),B.SV['neck_tilt'][0]).bounding_box()
    crd=box(q[0]-2.2,xb-8.7,-14,14,q[5]+.2,q[5]+2.4)+box(q[0]-2.2,q[0],-14,14,q[5]-24,q[5]+2.4)
    crd=crd-box(q[0]-9,q[0]+9,-7,7,q[5]-19,q[5]-7)
    B.add('tilt_cradle',crd,'head','metal')
    m,l,_=B.parts['neck_yoke']; B.parts['neck_yoke']=(m,l,'metal')
    zt=B.zt; col=M.hull(box(NX-13,NX+13,-26,26,zt-46,zt-8))
    for n in('head_plate','phone_frame'): p,l2,c2=B.parts[n]; B.parts[n]=(carve(p,col,(NX,0,zt),(0,1,0),range(-20,21,2)),l2,c2)
    B.H=zh+172.5/2
    for n in('wheel_cap_L','wheel_cap_R'): m,l,_=B.parts[n]; B.parts[n]=(m,l,'metal')
    return B
def armor():
    """LOOK STUDY 2: the same chassis with closed, faceted panels: few parts lines, no windows"""
    B=solid(); B.name='armor'; P_=B.parts; ya,zs,zr,zc,ze=YA,ZS,B.zr,B.zc,B.ze
    drop=lambda n:[P_.pop(n+s_) for s_ in('_L','_R')]
    for n in('sh_bracket','arm_bracket','forearm_channel','forearm_core','leg_plates','leg_core','foot_deck'): drop(n)
    B.screws=[x for x in B.screws if x[2]=='base' and x[0][2]>240 or x[2]=='head']
    H=lambda S:hull(pts_sec(S)); 
    # shoulder block
    sr=tf(box(-23.6,23.6,-12.8,12.8,-20.4,18.0),B.SV['shoulder_roll_L'][0]); se=tf(box(-23.6,23.6,-12.8,12.8,-20.4,16.2),B.SV['elbow_L'][0])
    pod=H([(301.5,-22,22,ya-17,ya+18,5),(320,-22,22,ya-17,ya+18,5),(331,-15,15,ya-14,ya+11,5)])-sr+cyl((0,YSH+.05,zs),'y',12,ya-16-YSH)+(box(-17,17,ya-17,ya-13.2,zs-12,303))
    # upper arm: closed box between the two motors
    T2=2.4; dk=lambda x:pl(CrossSection.circle(13,72).translate([ya,zr])+poly([(ya-13,zr),(ya-13,zr-14),(ya+13,zr-14),(ya+13,zr)]),T2,YZ_(x))
    ua=H([(ze+13.8,-17,17,ya-18.5,ya+18.8,4.5),(ze+34,-21.5,21.5,ya-18.5,ya+18.8,5.5),(ze+41,-22,22,ya-15,ya+15,5)])+dk(20.0)+dk(-22.0)+box(-17,17,ya-12.8,ya+12.8,ze-9,ze+14)
    ua=ua-se-box(-14,14,ya-20,ya+20,ze-20,ze+13.7); ua=ua-tf(box(-23.6,0,-9.6,9.6,-24,17.6),B.SV['elbow_L'][0])
    ua=max(ua.decompose(),key=lambda d:d.volume()); B.pair('arm_block',ua,'upperarm','shell'); B.pair('sh_block',carve(pod-sr,ua.scale([1.02,1,1]),(0,ya,zr),(1,0,0),range(-5,102,4)),'shoulder','metal')
    # forearm: one tapered block with a wide cuff
    fk=lambda y,h:pl(CrossSection.circle(13.6,72).translate([0,ze])+poly([(-13.6,ze),(-13.6,ze-26),(13.6,ze-26),(13.6,ze)]),h,XZ(y,h))
    fa=H([(ze-77,-10.5,13,ya-16,ya+16,4.5),(ze-66,-12.5,15,ya-18,ya+18,5),(ze-40,-15,16,ya-22,ya+22.3,5.5),(ze-22.5,-13.6,14,ya-22,ya+22.3,4.5)])+fk(ya+19.6,2.4)+fk(ya-21.6,2.4)
    B.pair('forearm_block',fa-cyl((0,ya,ze-60),'z',8,30)-cyl((2,ya,ze-80),'z',3,30),'forearm','metal')
    # legs: tapered closed boxes with a raised shin plate
    ky=(31-YS)/(192-62); sh=lambda m:m.transform([[1,0,0,0],[0,1,ky,YS-ky*62],[0,0,1,0]]); ho=hull(pts_sec([(180,-22,20,-30,30,7),(191,-31,28,-44,44,8),(222,-33,30,-47,47,8)]))
    L=[(62,-45,-13,-14.5,14.5,5),(92,-41,-3,-16.5,16.5,6),(150,-27,16,-18,18,6.5),(188,-20,17,-17,17,6)]
    lg=hull(pts_sec(L[:2]))+hull(pts_sec(L[1:3]))+hull(pts_sec(L[2:]))
    lg2=lambda e:hull(pts_sec([(a,b,c+e,d,f,g) for a,b,c,d,f,g in L[1:3]]))
    pt=[(-9.5,98),(9.5,98),(12,104),(12,142),(9.5,148),(-9.5,148),(-12,142),(-12,104)]
    shin=(lg2(2.0)-lg2(.1))^pl(poly(pt),99,YZ_(-30)); shin=max(shin.decompose(),key=lambda d:d.bounding_box()[3])
    B.pair('leg_block',sh(lg)-ho,'base','shell'); B.pair('shin_plate',sh(shin),'base','metal')
    # feet: closed deck
    ys=YS; sv_=B.SV['wheel_L'][0]
    d=hull(np.vstack([pts_sec([(34.3,-104,40,ys-25,ys+19.5,8),(55.4,-88,-6,ys-20,ys+18,8)])]))-tf(box(-23.6,23.6,-13.2,13.2,-26,30),sv_)-cyl((AX,ys+19.0,R),'y',R+2.5,60,seg=128)-cyl((OX,ys-15.2,OR),'y',OR+2.6,30.4,seg=96)
    B.pair('foot_deck',max(d.decompose(),key=lambda q:q.volume()),'base','metal')
    return B
MODELS['armor']=armor
def U2(*a):
    r=a[0]
    for b in a[1:]: r=r+b
    return r
def t_front(z): return txt_front('KIRIGAMI ROBOTICS',4.3,z,track=.45,bold=.17)
def tubeish(cx,ky,yb,zb):   # channel for the wheel cable down the front of the core
    P=[(cx(z)+16.5,yb+ky*(z-zb),z) for z in(55,80,104,150,196)]; s=M.sphere(2.6,20)
    return U(*[M.hull(s.translate(list(map(float,P[i])))+s.translate(list(map(float,P[i+1])))) for i in range(4)])
MODELS['solid']=solid
if __name__=='__main__':
    B=MODELS[sys.argv[1]](); report(B,QS)
