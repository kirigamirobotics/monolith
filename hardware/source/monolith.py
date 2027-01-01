"""Monolith v3: the final, buildable version. Sheet-metal style brackets with the motors in the open, adjustable phone holder. mm, x forward, y left, z up"""
from solid import *
import realparts as RP
def big(m): return max(m.decompose(),key=lambda d:d.volume())
VEC={'x':(1,0,0),'-x':(-1,0,0),'y':(0,1,0),'-y':(0,-1,0)}; BACK={'x':'-x','-x':'x','y':'-y','-y':'y'}
def cap(p,ax,T,gap=.1,lip=1.2):
    """soft TPU cover cap: disc with pockets for the four horn screw heads + hollow barbed stub that snaps into the centre hole of the bracket"""
    v=np.array(VEC[ax],float); p=np.array(p,float); b=BACK[ax]
    stub=cyl(p,b,3.5,gap+lip,seg=48)+cyl(p-v*(gap+lip),b,4.1,.9,3.4,seg=48)
    return cyl(p,ax,8.9,2.8,seg=96)-T+stub-cyl(p+v*1.4,b,2.3,6,seg=32)
def hand2(B,sc):
    """Fingers that can really be fitted: both cheeks slide over the hand motor from below, then a separate hub goes on the shaft from outside and is screwed to the cheek"""
    x,y0,y1,za=B.grip; ax=lambda y,r,h,s=64:cyl((x,y,za),'y',r,h,seg=s); f=B.parts['fingers_L'][0]
    ck=M.hull(ax(y1+.35,7.6,3.05)+box(x-4.6,x+4.6,y1+.35,y1+3.4,za-17,za-13))
    f=f-box(-99,99,y1+.3,999,za-13,999)+ck-cyl((x,y0-1.95,za),'y',12.2,y1+.3-(y0-1.95),seg=128)
    f=f-ax(y1-1,3.5,9,48)-box(x-2.3,x+2.3,y1-1,y1+9,za,za+20)            # hub seat, slot that lets the shaft in from above
    f=f-ax(y1,5.6,.95,48)-box(x-5.6,x+5.6,y1,y1+.95,za,za+20)            # room for the raised ring round the shaft
    f=f-box(x-2.55,x+2.55,y0-9,y0-2.0,za,za+20)                           # slot for the idler stub on the palm
    HP=[(x-3.3,za-8.8),(x+3.3,za-8.8)]
    fl=M.hull(ax(y1+3.4,6.6,2.2)+U(*[cyl((hx,y1+3.4,hz),'y',2.7,2.2,seg=32) for hx,hz in HP]))^ck.translate([0,3.05,0])
    hub=ax(y1+.6,3.4,2.8,48)+fl-ax(y1,1.9,3.3,24)-ax(y1,1.1,9,16)-ax(y1+4.5,2.1,3,24)   # bore 3.8 mm: pressed onto the 3.95 mm, 20-tooth shaft by the centre screw
    for hx,hz in HP: f=f-cyl((hx,y1+.3,hz),'y',.8,5,seg=16); hub=hub-cyl((hx,y1+3,hz),'y',1.1,5,seg=16); sc((hx,y1+5.6,hz),(0,1,0),'fingers_L',k='M2')
    sc((x,y1+4.5,za),(0,1,0),'fingers_L',k='M2')
    B.pair('fingers',big(f),'fingers','core'); B.pair('finger_hub',hub,'fingers','core')
    # palm rebuilt: the two hand screws sit on a diagonal, clear of the screw of the motor's upper ear; slot instead of a round hole so the motor's plug passes;
    # pad under the pocket so the screw of the lower ear has plastic round it (the pad stays inside the fingers' clearance circle)
    ya=YA; zh=za+25.6
    out=loft([(za-9.5,x,ya-.6,7.2,14.6,3.0),(za-3,x,ya-.6,8.9,15.9,3.0),(za+10,x,ya-.6,9.3,15.9,2.9),(za+19,x,ya-.4,9.5,14.6,2.7),(zh,x,ya,9.6,11.2,2.4)],r0=2.5,r1=0)
    pm=out-box(x-6.2,x+6.2,y0-.2,99,za-6.2,za+17.4)-box(x-6.2,x+6.2,y1-4.8,99,za-10.9,za+22.0)
    pm=pm-box(-99,99,y1-.05,999,-99,za+9.6)-box(-99,99,-99,y0-1.9,-99,za+9.6)-box(x-6.2,x+6.2,y1-2,999,za,za+22.0)
    pm=pm+ax(y0-3.6,2.4,1.8,32)+(cyl((x,y1-12.5,za),'y',11.7,7.7,seg=96)^box(x-4.5,x+4.5,y1-12.5,y1-4.8,za-12,za-6.1))
    for z in(za-8.4,za+19.6): pm=pm-cyl((x,y1-12,z),'y',.8,8,seg=16)
    for cx_,cy_ in HANDSCR: pm=pm-m3((x+cx_,ya+cy_,zh-9),'z',40)-hd((x+cx_,ya+cy_,zh-2.0),'-z',6)
    pm=pm-box(x-4.6,x+4.6,ya-2.4,ya+2.4,zh-9,zh+1)
    th=loft_path([(4,0,13.5,4.6,5.2),(13,0,10.5,4.3,5.2),(20.5,0,4.0,3.7,4.8),(27.5,0,-4.0,3.0,4.2)],(x,ya-1.2,za)); pm=pm+(th-out)
    B.pair('palm',pm-B.parts['thumb_pad_L'][0],'forearm','core')
HANDSCR=[(-5,6.6),(5,-6.6)]      # the two screws that clamp palm, forearm bracket and forearm core, measured from the hand's centre
PHONE=(78,163.4,8.75)          # width, height, thickness of the phone in the model
def monolith(phone=PHONE):
    B=solid(); B.name='monolith'
    for s_ in 'LR':   # end stops: at 110 forward or 5 inward one screw head on the arm would touch the chassis corner
        for jn,rg in(('shoulder_pitch_',(-50,100)),('shoulder_roll_',(0,100))): B.J[jn+s_]=(*B.J[jn+s_][:4],rg)
    P_=B.parts; ya,zs,zr,zc,ze,ys=YA,ZS,B.zr,B.zc,B.ze,YS; C=B.comps
    drop=lambda *n:[P_.pop(x) for q in n for x in(q,q+'_L',q+'_R') if x in P_]
    chest=P_['chest_plate'],P_['brand_chest'],P_['back_plate'],P_['brand_back']
    br,ub,fc,co=[P_[n][0] for n in('sh_bracket_L','arm_bracket_L','forearm_channel_L','forearm_core_L')]
    drop('sh_bracket','arm_bracket','forearm_channel','forearm_core','leg_plates','leg_core','foot_deck','foot_tray','ankle','chassis','hips','battery_door','belt','phone_frame','head_plate','phone_clamps','tilt_cradle','cap_sf','cap_sb','cap_eo','cap_ei')
    B.screws=[]
    def sc(p,d,l,both=True,k='M3'):
        B.scr(p,d,l,k)
        if both: B.scr((p[0],-p[1],p[2]),(d[0],-d[1],d[2]),l.replace('_L','_R'),k)
    hand2(B,sc)
    fr=B.SV['shoulder_roll_L'][0]; fe=B.SV['elbow_L'][0]; pr,pe=(0,ya,zr),(0,ya,ze); sbox=box(-23.4,22.9,-13.2,13.2,-17.9,18.1)
    hs=lambda T,z,h:tf(U(*[cyl((x,y,z),'z',3.0,h,seg=24) for x,y in HX]),T)
    # ================= forearm: channel with fork + black core, clamped together by the two hand screws
    fc=fc+cyl((0,ya+18.75,ze),'y',9.8,1.6)+cyl((0,ya-17.75,ze),'-y',9.8,1.9); fc=fc-tf(horn_holes(18,20),fe)-tf(horn_holes(-40,22.4),fe)-cyl((0,ya+18.7,ze),'y',4.35,2.2)-cyl((0,ya-17.7,ze),'-y',4.35,2.8)
    for cx_,cy_ in HANDSCR: fc=fc-m3((2+cx_,ya+cy_,ze-80),'z',8)
    fc=fc-box(2-4.6,2+4.6,ya-2.4,ya+2.4,ze-80,ze-72)        # slot for the hand motor's plug, same as in the palm
    fc=carve(fc,tf(sbox,fe),pe,(0,-1,0),range(0,-109,-3)); B.pair('forearm_bracket',big(fc),'forearm','metal')
    co=co-box(-99,99,0,200,ze-24.5,999)-box(-5.4,5.4,ya-2.4,ya+2.4,ze-60,0+ze)-fc
    for cx_,cy_ in HANDSCR: co=co-ins((2+cx_,ya+cy_,ze-74.9),'z',7)
    B.pair('forearm_core',big(co),'forearm','core')
    B.pair('elbow_cap_out',cap((0,ya+22.2,ze),'y',hs(fe,20,4.2)),'forearm','rubber'); B.pair('elbow_cap_in',cap((0,ya-21.8,ze),'-y',hs(fe,-23.8,4)),'forearm','rubber')
    # ================= upper arm: bent plates + web with two ears screwed to the elbow motor
    wb=box(-15.2,15.2,ya-20.4,ya+19.6,zc+23.6,zc+25.9); er=box(-13.6,13.6,ya+17.4,ya+19.6,zc+11,zc+24)+box(-13.6,13.6,ya-20.4,ya-18.2,zc+15,zc+24)
    er=er+U(*[cyl((x,ya+16.15,zc+16.5),'y',3.0,2) for x in(-10.25,10.25)])+U(*[cyl((x,ya-16.15,zc+20.7),'-y',3.0,3) for x in(-10.25,10.25)])
    ua=ub+wb+er+cyl((18.75,ya,zr),'x',9.8,1.6)+cyl((-17.75,ya,zr),'-x',9.8,2.0)
    for x in(-10.25,10.25): ua=ua-cyl((x,ya+10,zc+16.5),'y',1.35,20,seg=20)-cyl((x,ya-10,zc+20.7),'-y',1.35,20,seg=20); sc((x,ya+19.6,zc+16.5),(0,1,0),'upperarm_L',k='M2w'); sc((x,ya-20.4,zc+20.7),(0,-1,0),'upperarm_L',k='M2w')
    ua=ua-tf(horn_holes(18,20),fr)-tf(horn_holes(-40,22.4),fr)-cyl((18.7,ya,zr),'x',4.35,2.3)-cyl((-17.7,ya,zr),'-x',4.35,2.9); ua=carve(ua,tf(sbox,fr),pr,(1,0,0),range(6,-106,-3)); ua=carve(ua,fc,pe,(0,-1,0),range(0,111,6))
    B.pair('arm_bracket',big(ua),'upperarm','metal')
    B.pair('shoulder_cap_front',cap((22.3,ya,zr),'x',hs(fr,20,4.3)),'upperarm','rubber'); B.pair('shoulder_cap_back',cap((-21.9,ya,zr),'-x',hs(fr,-23.9,4)),'upperarm','rubber')
    # ================= shoulder: hood over the top of the motor, four screws into its front and back
    hood=pl(poly([(ya-13,zs+9),(ya+13,zs+9),(ya+15,zs+13),(ya+15,zs+26),(ya-15,zs+26),(ya-15,zs+13)]),2.3,YZ_(17.4))+pl(poly([(ya-13,zs+13),(ya+13,zs+13),(ya+15,zs+17),(ya+15,zs+26),(ya-15,zs+26),(ya-15,zs+17)]),2.3,YZ_(-20.5))+box(-20.5,19.7,ya-15,ya+15,zs+23.6,zs+26)-box(-9,9,ya-6,ya+6,zs+20,zs+30)
    hood=hood+U(*[cyl((16.15,ya+y,zs+16.5),'x',3.0,2) for y in(-10.25,10.25)])+U(*[cyl((-16.15,ya+y,zs+20.7),'-x',3.0,3) for y in(-10.25,10.25)])
    sb=br-cyl((0,YSH-5,zs),'y',9,60)*1 if False else br+hood
    for y in(-10.25,10.25): sb=sb-cyl((10,ya+y,zs+16.5),'x',1.35,20,seg=20)-cyl((-10,ya+y,zs+20.7),'-x',1.35,20,seg=20); sc((19.7,ya+y,zs+16.5),(1,0,0),'shoulder_L',k='M2w'); sc((-20.5,ya+y,zs+20.7),(-1,0,0),'shoulder_L',k='M2w')
    hp_=B.SV['shoulder_pitch_L'][0]; sb=sb-tf(horn_holes(15,20),hp_)-U(*[cyl((x,ya-12.6,z),'-y',3.15,3.5,seg=24) for x in(-4.95,4.95) for z in(zs-4.95,zs+4.95)])
    B.pair('shoulder_bracket',big(carve(sb,ua,pr,(1,0,0),range(-5,102,4))),'shoulder','metal')
    # ================= feet: hollow tray + folded deck that carries the wheel motor and the ankle
    T=B.SV['wheel_L'][0]
    PT=pts_sec([(9,-104,92,ys-24,ys+19.5,8),(22,-108,98,ys-26,ys+19.5,9),(34,-104,40,ys-25,ys+19.5,8)]); ho_=hull(PT)
    cav=(offs(PT,W)-half('x',16,1))+box(-88,-6,ys-20,ys+17,28,40)
    tray=ho_-cav+(box(-109,-85.5,ys-10,ys+19,9,22.5)^ho_)+box(-101.5,-90.5,ys-10,ys+10,6.2,12)+(box(-88,-76,ys-26,ys-15,9,30)^ho_)
    tray=tray-box(-86.4,-9.6,ys+16.9,ys+40,19.6,40)-tf(box(-23.6,23.6,-13.2,13.2,-26,30),T)-cyl((AX,ys+19.7,R),'y',R+2.5,60,seg=128)
    tray=tray-cyl((OX,ys-14.6,OR),'y',OR+2.5,29.2,seg=96)-cyl((OX,ys-60,OR),'y',2.15,99,seg=24)-cyl((OX,ys+16.6,OR),'y',3.9,20,seg=32)-cyl((OX,ys-16.8,OR),'-y',4.2,20,seg=6)
    tray=tray-cyl((-96,ys-6.8,11),'y',9.6,13.6,seg=64)-box(-120,-86.4,ys-6.8,ys+6.8,0,11)-cyl((-96,ys-10.1,11),'y',1.6,3.4,seg=20)-cyl((-96,ys+6.7,11),'y',1.25,9.3,seg=20)-cyl((-96,ys-40,11),'y',3.3,30,seg=32)
    for s_,k_ in(('L',1),('R',-1)): pin=cyl((-96,ys-10,11),'y',1.45,16.8,seg=20)+cyl((-96,ys+6.8,11),'y',1.2,8.2,seg=20)+cyl((-96,ys-13,11),'y',2.75,3,seg=24); B.comp('heel_pin_'+s_,pin if k_>0 else mir(pin),'base','steel',2)
    F1=[(25.5,ys-18.5),(25.5,ys+13.5)]; F2=[(74,22.5),(-80,24.0)]
    for x,y in F1: tray=tray-ins((x,y,34.1),'-z',8)
    for x,z in F2: tray=tray-ins((x,ys-26.5,z),'y',9)
    side=pl(poly([(-92,24),(-92,44),(-80,55.4),(-6,55.4),(22,36),(62,31),(84,24),(62,18),(-20,18),(-86,18)])-slot(-46,38,50,18),2.2,XZ(ys-28.5,2.2))-hull(PT)
    dk=side+box(-80,-6,ys-28.5,ys+19.5,53.2,55.5)-pl(slot(-66,ys-4,16,24),9,XY(50))
    dk=dk+M.hull(box(-7,-6,ys-28.5,ys+19.5,53.2,55.5)+box(18.5,19.5,ys-28.5,ys+19.5,34.1,36.3))+(box(18.5,31,ys-28.5,ys+19.5,34.1,36.3))
    dk=dk+box(-80,-10,ys+17.3,ys+19.5,20,54)+hull(pts_sec([(55.3,-46,-10,ys-18,ys+17,5),(61.8,-43,-13,ys-16.5,ys+16.5,5)]))
    dk=dk-tf(sv_plate_cut(),T)-cyl((OX,ys-14.6,OR),'y',OR+2.5,29.2,seg=96)-tf(box(-23.4,23.4,-12.9,12.9,-26,16.0),T)
    AK=[(-37.5,ys),(-19.7,ys)]
    for x,y in AK: dk=dk-m3((x,y,40),'z',30)-hd((x,y,40),'z',17.4)
    dk=dk-cyl((-28.6,ys,40),'z',3.8,40)-box(-32.2,-25.0,ys-21.5,ys+1,50,58)        # cable groove over the wheel motor
    for x,y in F1: dk=dk-m3((x,y,30),'z',10); sc((x,y,36.3),(0,0,1),'base')
    for x,z in F2: dk=dk-m3((x,ys-40,z),'y',30); sc((x,ys-28.5,z),(0,-1,0),'base')
    B.pair('foot_tray',big(tray),'base','shell'); B.pair('foot_deck',big(dk),'base','metal')
    # ================= legs: hollow black core carries the load, two cut-out plates stiffen it
    zb=62; ky=(31-ys)/(192-zb); sh=lambda m:m.transform([[1,0,0,0],[0,1,ky,ys-ky*zb],[0,0,1,0]]); yy=lambda z:ys+ky*(z-zb)
    hpP=pts_sec([(180,-22,20,-30,30,7),(191,-31,28,-44,44,8),(222,-33,30,-47,47,8),(232,-30,27,-44,44,8)]); ho=hull(hpP)
    cx=lambda z:np.interp(z,[62,92,150,192],[-28.6,-22,-6,-1]); Z=(62,80,104,150,188); FW=(.82,.84,.95,1.12,1.05)
    prof=lambda w,e=0:[(cx(z)-w*f+e,z) for z,f in zip(Z,FW)]+[(cx(z)+w*f-e,z) for z,f in list(zip(Z,FW))[::-1]]
    lp=poly(prof(18.5),1.5)-slot(cx(150),150,20,42,-12)-slot(cx(94),94,15,34,-14)
    core=pl(poly(prof(16),1),24.2,XZ(-12.1,24.2)); ci=pl(poly(prof(16,2.6),1),19.0,XZ(-9.5,19.0))^half('z',72,1)^half('z',171,-1)
    LS=[(cx(z)+d,z) for z,d in((122,0),(68,3.5))]; LT=[(-11,27.5),(9,27.5)]; hole=cyl((-1,40.2,165),'z',3.4,40); no=offs(hpP,-.15)
    core=core-ci+U(*[cyl((x,-12,z),'y',4.4,24) for x,z in LS[:1]])
    for k in(1,-1): core=core-U(*[cyl((x,k*12.2,z),'-y' if k>0 else 'y',2.0,7,seg=24) for x,z in LS])
    core=sh(core)-no-hole-cyl((-28.6,ys,55),'z',3.8,25)
    for x,y in AK: core=core-ins((x,y,61.9),'z',6)
    for x,y in LT: core=core-cyl((x,y,173.3),'z',2.0,9,seg=24)
    B.pair('leg_core',big(core),'base','core')
    for n,y0 in(('out',12.2),('in',-14.6)):
        q=pl(lp,2.4,XZ(y0,2.4))-U(*[cyl((x,-20,z),'y',1.7,40,seg=24) for x,z in LS]); B.pair('leg_plate_'+n,big(sh(q)-no-dk),'base','metal')
    for x,z in LS:
        for s in(1,-1): sc((x,yy(z)+s*14.6,z),(0,s,0),'base')
    # ================= hips
    TP=[(x,s*39.4) for x in(-12,9) for s in(1,-1)]; hi=offs(hpP,2.4)
    top=hull(pts_sec([(225,-29.8,26.8,-43.6,43.6,7),(240,-26.5,23.5,-40.5,40.5,7)]))
    hip=(ho-hi-top)+(ho^box(-60,60,-60,60,179,194))      # solid under the battery floor: a closed hollow there would need supports that can never be removed
    a2=lambda k,u,v:(min(k*u,k*v),max(k*u,k*v))
    for s in(1,-1):
        hip=hip+((box(-15,14,*a2(s,20,23),193.9,196.4)+box(16.9,32,*a2(s,14,16.4),193.9,208)+box(-10,-7.6,*a2(s,37.8,52),193.9,208)+box(6,8.4,*a2(s,37.8,52),193.9,208))^ho)
        for x,y in LT: hip=hip+(cyl((x,s*y,180),'z',5.2,13)^ho)
        hip=hip+(cyl((-1,s*40.5,180),'z',5,13)^ho)
    hip=hip+(box(-40,-21.5,-46,46,223.8,232)^ho)
    for x,y in TP: hip=hip+(box(x-4.6,x+4.6,min(y*.89,y*1.3),max(y*.89,y*1.3),224,232)^ho)
    hip=hip-box(-60,-19.5,-38.6,38.6,196.3,223.8)
    for s in(1,-1):
        for x,y in LT: hip=hip-m3((x,s*y,170),'z',40)-hd((x,s*y,187.5),'z',9)
        hip=hip-hole if s>0 else hip-mir(hole)
    for x,y in TP: hip=hip-ins((x,y,232.1),'-z',7)
    lay2=lambda a,b:offs(hpP,-b)-offs(hpP,-a)
    hc=poly([(-37,193.6),(37,193.6),(42.6,199),(42.6,226),(38,230.6),(-38,230.6),(-42.6,226),(-42.6,199)])
    door=(lay2(.1,2.0)^pl(hc,99,YZ_(-107)))
    rim=box(-60,-26.2,-38.2,38.2,196.7,223.4); door=door+((offs(hpP,-.3)-offs(hpP,2.6))^rim^half('x',-20,-1))+(box(-30.6,-26.6,-24,24,194.3,199.5)^offs(hpP,2.75))
    door=door-(box(-28.6,-19,-36,36,199.5,221))+((box(-34,-17.9,10,12.4,201,219)+box(-34,-17.9,-12.4,-10,201,219))^offs(hpP,.2))
    PDs=[(y,227.4) for y in(-28,28)]
    for y,z in PDs: hip=hip-cyl((-40,y,z),'x',2.0,18,seg=24); door=door-m3((-70,y,z),'x',60)
    B.add('hips',big(hip),'base','shell'); B.add('battery_door',big(door),'base','metal')
    xo=(offs(hpP,-2.0)^box(-99,0,27.6,28.4,227,227.8)).bounding_box()[0]
    for y,z in PDs: B.scr((xo,y,z),(-1,0,0),'base')
    be=hull(pts_sec([(232.2,-27,25,-41,41,7),(235.9,-27,25,-41,41,7)])); bi=hull(pts_sec([(231,-23,21,-37,37,7),(237,-23,21,-37,37,7)]))
    be=(be-bi)+(U(*[cyl((x,y,232.2),'z',4.4,3.7) for x,y in TP])^hull(pts_sec([(232.2,-27,25,-42.6,42.6,7),(235.9,-27,25,-42.6,42.6,7)])))
    for x,y in TP: be=be-m3((x,y,228),'z',12)
    B.add('belt',be,'base','accent')
    # ================= chassis
    st=[(236,-29,27,-43,43,7),(262,-34,32,-50,50,8),(290,-37,36,-60.0,60.0,9),(326,-37,35,-60.0,60.0,9),(ZT,-31,28,-56.5,56.5,8)]
    P=pts_sec(st); to=hull(P); ti=offs(P,2.4)-half('z',239,-1); t=to-ti
    t=t+(box(-17,17,57.2,59.95,286,339)^to)+(box(-17,17,-59.95,-57.2,286,339)^to)+(box(-31.4,-28.2,-14,14,250,274)^to)
    def pc(T):
        r=U(cyl((12.5,0,10),'z',10.8,14),box(-23.2,6,-7.4,7.4,10,17.3))
        for x in(-16.5,4.2):
            for y in(-10.25,10.25): r=r+cyl((x,y,10),'z',1.2,7.4,seg=16)+cyl((x,y,17.2),'z',2.1,9,seg=16)
        return tf(r,T)
    CB=[(k*y,z) for y,z in((37,326),(29,246)) for k in(1,-1)]
    for y,z in CB: t=t+(cyl((-60,y,z),'x',4.3,120)^(to-offs(P,8.2)))
    vs=U(*[tf(box(-23.4,23.4,-12.9,12.9,-20.2,16.0),B.SV[n][0]) for n in('shoulder_pitch_L','shoulder_pitch_R','neck_pan')])
    t=t-vs-pc(B.SV['shoulder_pitch_L'][0])-pc(B.SV['shoulder_pitch_R'][0])-tf(sv_plate_cut(),B.SV['neck_pan'][0])-cyl((-12,-18.9,ZT-9),'z',4.7,20)      # cable holes: a 5264 plug, about 7.5 x 5 mm, passes
    for k in(1,-1): t=t-cyl((-21,k*40,ZS-1),'y' if k>0 else '-y',4.7,40)-cyl((0,k*59.0,ZS),'y' if k>0 else '-y',12.4,9,seg=96)
    t=t-box(-60,-31.2,-11.3,11.3,253.2,270.8)-box(-60,-20,-9.8,9.8,255.4,268.6)-box(-15,4,-14,14,230,245)
    t=t-pl(slot(0,284,62,65),60,YZ_(5)); t=t-U(*[pl(slot(0,286+5*i,30,2.6),60,YZ_(-60)) for i in range(3)])
    for x,y in TP: t=t-m3((x,y,228),'z',30)-hd((x,y,238.9),'z',9)
    for x,y in((12,-30),(12,30)): t=t-m3((x,y,228),'z',30)-cyl((x,y,235),'z',3.15,2.2)
    for y,z in CB: t=t-(cyl((-60,y,z),'x',2.0,120,seg=24)-offs(P,7.4))
    t=t-box(-5,17.6,-42,42,239.1,285)+box(6,14,18,26,223.6,236.5)+box(6,14,-26,-18,223.6,236.5)+box(-14,-8,27,34.5,223.6,236.5)+box(-14,-8,-34.5,-27,223.6,236.5)
    tr=P_['electronics_tray'][0]; BH=[(1.5,246.9),(38.5,246.9),(1.5,274.9),(38.5,274.9)]+RP.SPH   # adapter: 37 x 28 mm hole pattern from Waveshare
    tr=(box(-2,.6,-41,41,242,283)+box(-2,17,-36,-24,239.2,242)+box(-2,17,24,36,239.2,242))^tr.hull()
    for y in(-30,30): tr=tr-ins((12,y,239.1),'z',4)
    tr=tr+U(*[cyl((.5,y,z),'x',2.6,4.1,seg=24) for y,z in BH])-U(*[cyl((-3,y,z),'x',.85,12,seg=16) for y,z in BH])
    tr=tr+box(-4.5,-2,-37.5,-18.5,253.5,270.5)+box(-4.5,-2,13.5,29,253,270)+box(-4.5,-2,31.6,39.8,254.8,264)       # raised pads for the three taped boards
    for y in(-32,-18): tr=tr-box(-9,9,y-2.2,y+2.2,273.7,275.5)                                                     # slots for the two cable ties of the fuse holder
    B.add('electronics_tray',tr,'base','core')
    for y,z in BH: B.scr((6.2,y,z),(1,0,0),'base','M2')
    sf=P_['shoulder_frame_L'][0]-cyl((-21,40,ZS-1),'y',4.7,40); B.pair('shoulder_frame',big(carve(sf,ua,(0,YSH,zs),(0,-1,0),range(-50,113,6))),'base','metal')
    B.add('chassis',big(t),'base','shell')
    # bought parts with their real shapes: they replace the simple boxes
    for n,l,mt,g in(('servo_adapter',RP.adapter(),'pcbk',15),('power_splitter',RP.splitter(),'pcbg',14),('xiao_esp32s3',RP.xiao(),'pcbk',3),('buck_5v',RP.buck(),'pcbg',1),('imu',RP.imu(),'pcbk',3),('fuse_holder',RP.fuse(),'ic',14),('battery',RP.battery(),'foil',127),('battery_xt60',RP.xt60(),'xt',8),('battery_balance',RP.balance(),'cream',2)): B.comp(n,RP.solid(l),'base',mt,g)
    for s_ in 'LR':       # Nexus 14108 toe wheel: 39 g
        for n,g in(('omni_core_',21),('omni_rollers_',18)): q=C[n+s_]; C[n+s_]=(*q[:3],g)
    B.parts['chest_plate']=chest[0]; B.parts['back_plate']=chest[2]
    for n in('chest_plate','back_plate'):
        m,l,c=B.parts[n]; B.parts[n]=(m-U(*[cyl((-60,y,z),'x',1.7,120,seg=24) for y,z in CB]),l,c)
    for y,z in CB:
        for sx in(1,-1):
            bb=(offs(P,-2.2)^box(-99,99,y-.4,y+.4,z-.4,z+.4)).bounding_box(); B.scr((bb[3] if sx>0 else bb[0],y,z),(sx,0,0),'base')
    # ================= head: back plate + two sliding jaws + bottom rest. Takes phones 64-84 mm wide, 130 mm or taller
    zh,zt=B.zh,B.zt; WY,HZ,TH=phone; xb=39-8.75; zb_=zh-81.7; T2=B.SV['neck_tilt'][0]; zp=zb_+HZ/2
    for n in('phone_body','phone_glass'): C.pop(n)
    cr_=max(9,min(12.5,WY*.155)); bz=4.4 if HZ<150 else 2.6
    ph=prism(rr(WY,HZ,cr_),xb,xb+TH-.4)+prism(rr(36,38,9),xb-2.2,xb+.5).translate([0,WY/2-22,HZ/2-23]); gl=prism(rr(WY-2.6,HZ-2.6,cr_-1.2),xb+TH-.4,xb+TH)
    B.comp('phone_body',ph.translate([0,0,zp]),'head','phone',249); B.comp('phone_glass',gl.translate([0,0,zp]),'head','face',0)
    p1,p0=xb-5.2,xb-7.4; zj=zt+53.4; off=(WY-78)/2      # plate front/back, jaw screw height, jaw travel from the nominal position
    outl=poly([(-20,zb_-2.4),(20,zb_-2.4),(30,zb_+10),(30,zb_+110),(20,zb_+122),(-20,zb_+122),(-30,zb_+110),(-30,zb_+10)])-slot(0,zb_+103,34,20)
    bk=pl(outl,p1-p0,YZ_(p0))
    a=lambda k,y0,y1:(min(k*y0,k*y1),max(k*y0,k*y1))
    for k in(1,-1):
        bk=bk+cyl((p0,k*22,zj),'x',4.5,6.6)+box(p0-2.7,p0+.1,*a(k,8,30),zj+7.2,zj+9.4)+box(p0-2.7,p0+.1,*a(k,15.5,30),zj-9.4,zj-7.2)
        bk=bk-cyl((p0-.1,k*22,zj),'x',2.0,5.4,seg=24)
        bk=bk+box(p0,xb+13.4,*a(k,14.5,27),zb_-4.2,zb_-1.6)+box(xb+11.2,xb+13.4,*a(k,14.5,27),zb_-4.2,zb_+3.6)          # bottom rest, charging port free between
    J=[]
    for k in(1,-1):
        c=box(p0-2.8,p0-.15,*a(k,14.5,42.9),zj-7.0,zj+7.0)-M.hull(cyl((p0-9,k*19,zj),'x',1.75,20,seg=24)+cyl((p0-9,k*29,zj),'x',1.75,20,seg=24))
        z0,z1=zt+10,zj+7.0
        pf=poly([(p0-2.8,z1-22),(p0-2.8,z1),(xb+13.4,z1),(xb+13.4,z0),(xb-1,z0)])
        c=c+pl(pf-slot((xb+4.5),(z0+z1)/2-1,7,26),2.4,XZ(40.5 if k>0 else -42.9,2.4))+box(xb+11.3,xb+13.4,*a(k,36.6,42.9),z0,z1)
        d=box(xb-1.5,xb+11.2,*a(k,39.05,40.45),z0+1,z1-14)+box(xb+TH+.15,xb+11.2,*a(k,36.6,39.2),z0+1,z1-14)
        J.append((c.translate([0,k*off,0]),d.translate([0,k*off,0])))
    # knobs
    KN=[]
    for k in(1,-1):
        kn=U(cyl((p0-9.6,k*22,zj),'x',6.6,6.6,seg=12)); kn=kn-m3((p0-20,k*22,zj),'x',40)-cyl((p0-9.7,k*22,zj),'x',3.15,3.2,seg=6); KN.append(kn)
    # cradle on the upper half of the tilt motor, four screws from the phone side
    HS=[(-9,zt+41.8),(9,zt+41.8),(-25,zt+22),(25,zt+22)]; x1=p0
    cr=box(NX-15.8,x1-.05,-20.6,20.6,zt+17.3,zt+38)+M.hull(box(x1-9,x1-.05,-14,14,zt+36,zt+46)+box(NX-15.8,x1-.05,-14,14,zt+36,zt+38))+box(x1-9,x1-.05,-29.6,29.6,zt+17.5,zt+26.5)
    cr=cr-tf(SN(),T2)-box(NX-30,NX,-7,7,zt+22,zt+34)
    for y,z in HS: cr=cr-ins((x1,y,z),'-x',7); bk=bk-m3((0,y,z),'x',99)
    for y,z in HS: B.scr((p1,y,z),(1,0,0),'head')
    yk=B.parts['neck_yoke'][0]; sw=U(*[pivot(yk+box(NX-13,NX+13,-24,24,zt-22,zt-18),(NX,0,zt),(0,1,0),q) for q in range(-20,21,4)])
    yf=(yk^box(-99,99,-99,99,zt-1,zt+1)).bounding_box()[4]
    yk2=yk-(cyl((NX,0,ZT),'z',20,2.3,seg=96)-cyl((NX,0,ZT-1),'z',10.9,5,seg=96))-U(*[cyl((NX+x,k*(yf-1.3),z),'y' if k>0 else '-y',3.15,3,seg=24) for x in(-4.95,4.95) for z in(zt-4.95,zt+4.95) for k in(1,-1)])
    B.parts['neck_yoke']=(yk2,'neck','metal')
    B.add('tilt_cradle',big(cr-sw),'head','metal'); B.add('head_plate',big(bk-sw),'head','metal')
    for n,(c,d),kn in zip('LR',J,KN): B.add('phone_jaw_'+n,c,'head','metal'); B.add('jaw_pad_'+n,d,'head','rubber'); B.add('jaw_knob_'+n,kn,'head','core')
    for n,k in(('L',1),('R',-1)): B.add('back_pad_'+n,box(p1,xb,*a(k,11,21),zb_+12,zb_+48),'head','rubber'); B.add('rest_pad_'+n,box(xb-4,xb+11,*a(k,15,26.5),zb_-1.6,zb_),'head','rubber')
    # ================= rear wheel: four M3 screws into the motor's shaft plate, tyre with a rib in a groove, cover with three snap bumps
    y0=YW; Tw=B.SV['wheel_L'][0]; ring=lambda y,h,r1,r0:cyl((AX,y,R),'y',r1,h,seg=160)-cyl((AX,y-1,R),'y',r0,h+2,seg=160)
    ty,di,ca=[P_[n][0] for n in('tyre_L','wheel_disc_L','wheel_cap_L')]
    ty=ty+ring(y0+1,11,34.2,33.15)+ring(y0+4.2,3.6,34.2,32.0)                 # 0.3 mm tight on the rim, rib 1.15 mm deep
    di=di-ring(y0+4.0,4.0,40,31.95)-ring(y0+9.0,1.6,31.0,30.0)                # groove for the rib, groove for the snap bumps
    wed=U(*[M.extrude(CrossSection([[(0,0),(60,-5),(60,5)]]).rotate(30+120*i),30).transform([[1,0,0,AX],[0,0,1,y0],[0,1,0,R]]) for i in range(3)])
    ca=ca+((ring(y0+9.3,1.0,30.75,29.5)^wed))
    for x_,y_ in HX: q=Tw@np.array([x_,y_,0,1]); di=di-cyl((q[0],y0+.9,q[2]),'y',3.15,3,seg=24); sc((q[0],y0+.9,q[2]),(0,1,0),'wheel_L')   # heads sunk: 3.4 mm of plastic under them, as on every shaft plate
    for n,m,l,c in(('tyre',ty,'wheel','rubber'),('wheel_disc',big(di),'wheel','core'),('wheel_cap',big(ca),'wheel','metal')): B.pair(n,m,l,c)
    # ================= every other screw, so that the model and the screw count are complete
    n0=len(B.screws)
    def on(T,pts,z,l,k='M3',both=True):
        for x_,y_ in pts:
            p=T@np.array([x_,y_,z,1]); d=T[:3,2]*np.sign(z); (sc if both else lambda *a_,**k_:B.scr(*a_[:3],k_.get('k','M3')))(tuple(p[:3]),tuple(int(round(v)) for v in d),l,k=k)
    CS4=[(x_,y_) for x_ in(-16.5,4.2) for y_ in(-10.25,10.25)]
    on(Tw,CS4,ys+19.5-Tw[1,3],'base','M2w')                                   # wheel motors to the foot decks
    on(B.SV['shoulder_pitch_L'][0],CS4,17.2,'base','M2')                      # shoulder motors to the chassis, heads sunk in the wall
    on(B.SV['neck_pan'][0],CS4,ZT-B.SV['neck_pan'][0][2,3],'base','M2',both=False)   # neck motor to the top of the chassis
    for x in(-4.95,4.95):
        for z in(zs-4.95,zs+4.95): sc((x,ya-15.2,z),(0,1,0),'shoulder_L')    # shoulder bracket to the shaft plate of the shoulder motor
    on(fr,HX,20.35,'upperarm_L'); on(fr,HX,-19.75,'upperarm_L'); on(fe,HX,20.35,'forearm_L'); on(fe,HX,-19.65,'forearm_L')   # brackets to the shaft plates, under the caps
    gx,gy0,gy1,gza=B.grip
    for cx_,cy_ in HANDSCR: sc((gx+cx_,ya+cy_,gza+23.6),(0,0,-1),'forearm_L')          # hand screws: palm, bracket and core clamped together
    for z in(gza-8.4,gza+19.6): sc((gx,gy1-2.2,z),(0,1,0),'forearm_L',k='M2') # hand motor to the palm
    for x,y in AK: sc((x,y,57.4),(0,0,-1),'base')                             # foot deck to the leg, from below
    for x,y in LT: sc((x,y,187.5),(0,0,1),'base')                             # hips to the legs
    for x,y in TP: B.scr((x,y,238.9),(0,0,1),'base')                          # chassis through the belt into the hips
    for y in(-30,30): B.scr((12,y,237.2),(0,0,-1),'base')                     # electronics tray, from below
    ZHn=B.J['neck_pan'][2][2]
    for x in(-4.95,4.95):
        for y in(-4.95,4.95): B.scr((NX+x,y,ZHn+4),(0,0,1),'neck')            # neck yoke to the neck motor, down the four holes
        for z in(zt-4.95,zt+4.95):
            for k in(1,-1): B.scr((NX+x,k*yf,z),(0,k,0),'neck')              # neck yoke to both shaft plates of the tilt motor
    for x in(-10.25,10.25): B.scr((NX+x,20.6,zt+29),(0,1,0),'head','M2w'); B.scr((NX+x,-20.6,zt+33.2),(0,-1,0),'head','M2w')   # cradle to the tilt motor
    for k in(1,-1): B.scr((p0-6.5,k*22,zj),(-1,0,0),'head','M3hex')           # bolts captured in the knobs
    # put each of these heads exactly on its seat: first plastic met by a ring just outside the hole
    A_=[(m,l,'') for n,(m,l,c) in B.parts.items() if c!='rubber']+[(m,l,'M2') for n,(m,l,c,g) in B.comps.items() if n.startswith('servo_grip')]   # the hand motor's ears are the seat of its own two screws only
    for i in range(n0,len(B.screws)):
        p,d,l,k=B.screws[i]; d_=np.array(d,float); p_=np.array(p,float); r0_,r1_=(2.0,2.6) if k.startswith('M3') else (1.45,1.8); j=int(np.argmax(np.abs(d_))); sg=d_[j]
        T_=trimesh.geometry.align_vectors([0,0,1],d_); T_[:3,3]=p_-d_*5; rg=tf(cyl((0,0,0),'z',r1_,8.5,seg=24)-cyl((0,0,-1),'z',r0_,11,seg=24),T_); rb=rg.bounding_box(); best=None
        for m,lo,only in A_:
            c=m.bounding_box()
            if lo!=l or (only and only!=k) or any(rb[q]>c[q+3] or c[q]>rb[q+3] for q in range(3)): continue
            w=rg^m
            if w.volume()>.02: v=w.bounding_box()[j+3 if sg>0 else j]*sg; best=v if best is None else max(best,v)
        if best is not None: p_[j]=best*sg; B.screws[i]=(tuple(p_),d,l,k)
        else: print('!! no seat found for screw',k,l,np.round(p_,1),d)
    B.H=zb_+HZ; B.TP=TP; return B
MODELS['monolith']=monolith
MODELS['monolith_small']=lambda:monolith((64.2,131.5,7.65)); MODELS['monolith_big']=lambda:monolith((83.5,171,9.0))
if __name__=='__main__':
    for k in sys.argv[1:]:
        B=MODELS[k](); p=linkprops(B); m=sum(x[0] for x in p.values()); print('==',k,'H',round(B.H),'kg',round(m,3),'com',(sum(x[0]*x[1] for x in p.values())/m).round(1),'printed g',round(sum(x[0].volume()/1000*1.24*FILL for x in B.parts.values())),'parts',len(B.parts))
        if k=='monolith':
            for n,(q,l,c) in B.parts.items():
                if not n.endswith('_R'): print('  ',n,tm(q).extents.round(),round(q.volume()/1000,1),len(q.decompose()))
        report(B,QS)
