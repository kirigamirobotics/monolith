"""Model 1 'Visor' and Model 2 'Monolith' upper bodies on the shared platform."""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
from plat import *
ZS=300; ZT=340.0; SPL=21.0; NX=8.5; ZH=ZT+.4
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
FT={'sans':FontProperties(fname='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),'brand':FontProperties(fname=HERE+'/fonts/Michroma-Regular.ttf'),'mono':FontProperties(fname=HERE+'/fonts/RobotoMono.ttf')}
from manifold3d import JoinType as JT
def text(t,cap,font='brand',track=0.0,bold=0.0):
    """centred outline text as a CrossSection in the (y,z) plane, cap height in mm"""
    pr=FT[font]; H=np.ptp(TextPath((0,0),'H',size=100,prop=pr).vertices[:,1]); k=cap/H*100; x=0; P=[]
    for ch in t:
        if ch==' ': x+=k*.42+track; continue
        tp=TextPath((0,0),ch,size=k,prop=pr); q=[a for a in tp.to_polygons(closed_only=True) if len(a)>2]
        ar=lambda a:np.sum(a[:-1,0]*a[1:,1]-a[1:,0]*a[:-1,1]); big=max(q,key=lambda a:abs(ar(a)))
        if ar(big)<0: q=[a[::-1] for a in q]
        P+=[[(float(u+x),float(v)) for u,v in a[:-1]] for a in q]; adv=TextPath((0,0),ch+'|',size=k,prop=pr).vertices[:,0].max()-TextPath((0,0),'|',size=k,prop=pr).vertices[:,0].max(); x+=adv+track
    c=CrossSection(P); c=c.offset(bold,JT.Round) if bold else c; b=c.bounds(); return c.translate([-(b[0]+b[2])/2,-cap/2])
YZ=[[0,0,1,0],[1,0,0,0],[0,1,0,0]]
def txt_front(t,cap,z,**k): return M.extrude(text(t,cap,**k),200).transform(YZ).translate([0,0,z])           # reads from +x
def txt_back(t,cap,z,**k): return M.extrude(text(t,cap,**k),200).transform([[0,0,-1,0],[-1,0,0,0],[0,1,0,0]]).translate([0,0,z])
def brand(B):
    """company name as 0.6 mm deep two-colour inlays: front of the hips and upper back"""
    kp=[(HIP-10,-1,0,27,42,2.4),(HIP+14,-1,0,31,47,2.6),(HIP+42,-1,0,31,45.5,2.7)]
    def inlay(t,lof,part,n):
        ink=t^(lof(-.12)-lof(.6)); cut=t^(lof(-3)-lof(.6)); p,l,c=B.parts[part]; B.parts[part]=(p-cut,l,c); B.parts[n]=(ink,'base','ink')   # 0.12 mm proud
    inlay(txt_front('KIRIGAMI ROBOTICS',3.6,HIP+27,track=.4,bold=.13),lambda s:loft(kp,r0=12,r1=0,shr=s),'hips','brand_front')
    inlay(U(txt_back('KIRIGAMI',6.6,320,track=1.0,bold=.2),txt_back('ROBOTICS',6.6,310,track=1.0,bold=.2)),lambda s:loft(B.tk,r0=0,r1=B.tr,shr=s),'torso','brand_back')
def torso(B,tk,r1,style):
    B.tk,B.tr=tk,r1
    o=loft(tk,r0=0,r1=r1); i=loft([(tk[0][0]-9,)+tk[0][1:]]+tk,r0=0,r1=r1,shr=W); i=i^half('z',tk[0][0]+3,1)^half('z',ZT-2.4,-1)
    sh=o-i
    # ---- rear tub
    t=sh^half('x',SPL,-1)
    t=t+(box(-16,16,57.2,59.6,ZS-14,ZT-1)^o)+(box(-16,16,-59.6,-57.2,ZS-14,ZT-1)^o)+(box(-30,SPL,-15,15,ZT-2.4,ZT)^o)
    t=t+(box(-31.4,-28.2,-14,14,250,274)^o)-box(-60,-31.4,-11.3,11.3,253.2,270.8)-box(-60,-20,-9.8,9.8,255.4,268.6)
    TB=[(y,282.5) for y in(-46,46)]
    for y,z in TB: t=t+(cyl((-60,y,z),'x',4.9,60+SPL)^o); t=t-hd((-60,y,z),'x',72)-m3((-60,y,z),'x',99); B.scr((11,y,z),(-1,0,0),'base')
    def pc(T): 
        r=U(cyl((12.5,0,10),'z',10.8,14),box(-23.2,6,-7.4,7.4,10,17.3))
        for x in(-16.5,4.2):
            for y in(-10.25,10.25): r=r+cyl((x,y,10),'z',1.2,7.4,seg=16)+cyl((x,y,17.2),'z',2.1,9,seg=16)
        return tf(r,T)
    B.servo('neck_pan',frame((NX-12.5,0,ZT-18.3),(1,0,0),(0,0,1)),'base')
    for n in('shoulder_pitch_L','shoulder_pitch_R'): t=t-pc(B.SV[n][0])
    t=t-tf(sv_plate_cut(),B.SV['neck_pan'][0])
    vs=U(*[tf(box(-23.2,23.2,-12.9,12.9,-20,15.95),B.SV[n][0]) for n in('shoulder_pitch_L','shoulder_pitch_R','neck_pan')]); t=t-vs
    for k in(1,-1): t=t-cyl((0,k*59.65,ZS),'y' if k>0 else '-y',15,9,seg=96)-cyl((-21,k*40,ZS-1),'y' if k>0 else '-y',4.2,40)
    t=t-cyl((-12,-18.5,ZT-9),'z',3.6,20)
    for x,y in B.TP: t=t-m3((x,y,228),'z',30)-hd((x,y,238.9),'z',9)
    t=t-box(-15,4,-14,14,230,245)
    for z in(286,290.5,295): t=t-box(-60,-24,-15,15,z,z+1.6)
    TF=[(12,-30),(12,30)]
    for x,y in TF: t=t-m3((x,y,228),'z',30)-cyl((x,y,235),'z',3.15,2.2)
    # ---- chest panel
    c=(o-i)^half('x',SPL+.2,1)
    for y,z in TB: c=c+(cyl((SPL+.2,y,z),'x',4.9,30)^o); c=c-ins((SPL+.1,y,z),'x',7.5)
    c=c+(box(SPL-3.5,SPL+4,-26,26,239.2,241.4)^i)             # tongue under the tray
    if style=='visor':
        vee=lambda e:M.extrude(CrossSection([[(-60-e,ZS+60),(-21-e,ZS+2),(-15-e,236-e),(15+e,236-e),(21+e,ZS+2),(60+e,ZS+60)]]),200).transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])^half('x',SPL+.2,1)
        pan=(loft(tk,r0=0,r1=r1,shr=1.0)-loft([(tk[0][0]-9,)+tk[0][1:]]+tk,r0=0,r1=r1,shr=2.9))^vee(2.5)
        ln=box(SPL,99,-.9,.9,262,ZS+2); lin=(loft(tk,r0=0,r1=r1,shr=.7)-loft(tk,r0=0,r1=r1,shr=2.2))^ln
        c=c-vee(0)-((loft(tk,r0=0,r1=r1,shr=.95)-loft([(tk[0][0]-9,)+tk[0][1:]]+tk,r0=0,r1=r1,shr=2.95))^vee(2.6))
        pan=pan-(ln-loft(tk,r0=0,r1=r1,shr=2.25)); pan=pan-box(0,99,-30,30,230,241.6)
        B.add('chest_inlay',pan,'base','core'); B.add('chest_line',lin,'base','accent')
    else:
        c=c-((o-loft(tk,r0=0,r1=r1,shr=.9))^slab('y',0,.9))
    c=c-vs
    B.add('torso',t,'base','shell'); B.add('chest',c,'base','shell')
    # ---- belt spacer between hips and torso
    bo=loft([(232.2,-1,0,29.6,44.1,2.7),(235.8,-1,0,29.6,44.1,2.7)],r0=0,r1=0); be=bo-loft([(230,-1,0,25.5,40,2.7),(238,-1,0,25.5,40,2.7)],r0=0,r1=0)
    for x,y in B.TP: be=(be+(cyl((x,y,232.2),'z',4.4,3.6)^bo))-m3((x,y,228),'z',12)
    B.add('belt',be,'base','accent' if style!='visor' else 'core')
    # ---- electronics tray and boards
    tr=U(box(-2,.6,-41,41,242,283),box(-2,17,-36,-24,239.2,242),box(-2,17,24,36,239.2,242))^i
    for x,y in TF: tr=tr-ins((x,y,239.1),'z',4)
    tr=tr-U(*[cyl((-9,y,z),'x',1.2,20,seg=16) for y,z in((1.5,245.1),(38.5,245.1),(1.5,273.1),(38.5,273.1),(-32.5,245.1),(-4.5,245.1),(-32.5,273.1),(-4.5,273.1))])
    B.add('electronics_tray',tr,'base','core')
    import comps as C1
    for n in('servo_adapter','power_splitter','xiao_esp32s3','buck_5v','imu'):
        m,l,mt,g=C1.comps[n]; B.comp(n,m.translate([6,0,42.6]),'base',mt,g)
    B.comp('fuse_holder',box(-17,-9,-40,-16,270,279),'base','black',8)
    B.comp('power_switch',box(-31.3,-18,-9.4,9.4,255.8,268.2)+box(-33.2,-31.3,-10.4,10.4,254.2,269.8),'base','black',8)
def head(B,hk,r0,hN,dz,phone,pocket,seam,xf,sx,bz,style):
    """hk: loftx keys around head centre; phone=(width y,height z); xf = phone front (local x); sx = tilt motor local x; dz = head centre above tilt axis"""
    zt=ZH+hN+22; zh=zt+dz; ox=NX-sx; tr=lambda m:m.translate([ox,0,zh])
    ft=frame((NX,0,zt+12.5),(0,0,-1),(0,1,0)); B.servo('neck_tilt',ft,'head'); B.zt,B.zh=zt,zh
    o=loftx(hk,r0=r0,r1=4,N=192); i=loftx(hk,r0=r0,r1=1.8,N=192,shr=2.4)
    wy,hz=phone; pk=lambda e,x0,x1:prism(rr(pocket[0]+e,pocket[1]+e,13+e/2),x0,x1)
    xb=xf-8.75; xe=max(k[0] for k in hk)
    back=(o-i)^half('x',seam-.1,-1); front=(o-i)^half('x',seam+.1,1); front=front-pk(5.0,xb-3,99)
    front=front+(((o-loftx(hk,r0=r0,r1=4,N=192,shr=1.0))^half('x',seam+.1,1)^half('x',xe-6,-1)))
    fi=loftx(hk,r0=r0,r1=1.8,N=192,shr=2.55)
    x0=xb-9.0
    fr=(fi^half('x',x0,1)^half('x',xe-3.0,-1))-pk(0,xb-6.0,99)                  # tray plate + pocket walls
    fr=fr-(prism(rr(wy*.62,hz*.62,8),x0+3+.0,x0+3.01)*1 if False else prism(rr(1,1,.4),-999,-998))
    fr=fr+(prism(rr(min(wy*.5,60),min(hz*.5,60),6),x0,xb-.8)-prism(rr(min(wy*.5,60)-10,min(hz*.5,60)-10,4),x0-1,xb))   # foam-topped centre pad
    # motor sleeve on the back of the plate
    sl=loft([(-26.3,0,0,16.2,20.4,6),(-5,0,0,16.2,20.4,6)],r0=0,r1=0,step=5).transform([[0,0,1,0],[0,1,0,0],[-1,0,0,0]]).mirror([0,0,1]).transform([[1,0,0,0],[0,1,0,0],[0,0,1,0]])
    fl=np.linalg.inv(ft)
    slw=hull_box=box(NX-15.6,ox+x0+.5,-20,20,zt+17.3,zt+37.8)
    frw=tr(fr)+slw-tf(SN(),ft)
    BP=[(s*bz[0],bz[1]) for s in(1,-1)]
    for y,z in BP:
        frw=frw+(tr(cyl((seam-1,y,z),'x',5,x0-seam+2))); frw=frw-tr(ins((seam-1.1,y,z),'x',8))
        back=back+(cyl((-99,y,z),'x',5,99+seam-1.2)^o); back=back-hd((-99,y,z),'x',99+seam-9)-m3((-99,y,z),'x',200); p=np.array([ox+seam-9,y,zh+z]); B.scr(p,(-1,0,0),'head')
    # opening for the neck, swept through the tilt range
    col=box(-13.4,13.4,-25.0,25.0,-23,-10).translate([NX,0,zt])+cyl((NX,0,zt-60),'z',13.2,40)+box(-19,-10,-6,6,-60,-10).translate([NX,0,zt])
    sw=U(*[pivot(col,(NX,0,zt),(0,1,0),a) for a in range(-20,21,2)])
    back=tr(back)-sw; front=tr(front)-sw; frw=frw-sw
    for j in range(3 if style=='visor' else 5): 
        z=(-24+j*5) if style=='visor' else (-10+j*5); back=back-tr(box(-99,-20,-16,16,z,z+1.7))
    B.add('head_back',back,'head','shell'); B.add('head_front',front,'head','shell'); B.add('phone_tray',frw,'head','core')
    # phone, TPU insert for this phone model, bezel ring
    ph=prism(rr(wy,hz,12),xb,xf-.4); gl=prism(rr(wy-2.6,hz-2.6,11),xf-.4,xf)
    bump=(prism(rr(40,hz-6,10),xb-2.2,xb+.5).translate([0,-wy/2+24,0]) if wy>hz else prism(rr(wy-6,40,10),xb-2.2,xb+.5).translate([0,0,hz/2-24]))
    pp=loft([(xb,0,0,1,1,2),(xb+1,0,0,1,1,2)],r0=0,r1=0) if False else ph
    B.comp('phone_body',tr(ph+bump),'head','phone',249); B.comp('phone_glass',tr(gl),'head','face',0)
    insr=(pk(-.5,xb-5.8,xf-.5)-prism(rr(wy+.5,hz+.5,12.2),xb,99)-prism(rr(wy-9,hz-9,9),xb-20,99)); insr=insr-prism(rr(min(wy*.5,60)+1,min(hz*.5,60)+1,6),-99,xb-.5)-bump.translate([0,0,0])
    B.add('phone_insert',tr(insr)-sw,'head','rubber')
    bezo=loftx(hk,r0=r0,r1=4,N=192,shr=1.1)^half('x',xe-2.9,1); bez=bezo^pk(4.4,-99,99); bez=bez-prism(rr(wy-3.2,hz-3.2,10.6),-99,99)-prism(rr(wy+.5,hz+.5,12.2),-99,xf+.15)
    B.add('phone_bezel',tr(bez),'head','gloss')
    B.dbg=(front,insr,pk,xb,xf,o)
    if style=='visor':
        W2=184/2
        for k,s in((1,'L'),(-1,'R')):
            d='y' if k>0 else '-y'; e=cyl((-10,k*(W2-8),0),d,14,10.5,seg=128)-cyl((-10,k*(W2+1.7),0),d,11.4,9,seg=128)-fi-((o-i)); 
            e=e+(cyl((-10,k*(W2-13),0),d,4,9,seg=64)); e=e
            r=cyl((-10,k*(W2+1.75),0),d,11.3,1.0,seg=128)-cyl((-10,k*(W2),0),d,9.9,9,seg=128)
            bk,l,mt=B.parts['head_back']; B.parts['head_back']=(bk-tr(cyl((-10,k*(W2-20),0),d,4.15,40,seg=64)),l,mt)
            B.add('ear_'+s,tr(e-cyl((0,0,0),'x',.01,.01)),'head','core'); B.add('ear_ring_'+s,tr(r),'head','accent')
    # ---- yoke: turns on the neck motor, carries the head
    zf,zr=19.9,-18.9
    from cad import ubr
    yk=tf(ubr(),ft)^box(-60,60,-60,60,zt-22.05,900)
    yk=yk+(cyl((NX,0,ZH),'z',11.8,hN+.2,seg=96))
    fp=B.SV['neck_pan'][0]; yk=yk-tf(horn_holes(15,20),fp)-U(*[cyl((NX+x,y,ZH+3.4),'z',3.15,60,seg=24) for x in(-4.95,4.95) for y in(-4.95,4.95)])
    yk=yk-tf(horn_holes(-30,60),ft)
    B.add('neck_yoke',yk,'neck','core')
    B.J['neck_pan']=('base','neck',(NX,0,ZH),(0,0,1),(-80,80)); B.J['neck_tilt']=('neck','head',(NX,0,zt),(0,1,0),(-18,18)); B.H=zh+max(k[4] for k in hk)
def visor():
    B=Robot('visor'); B.sx,B.up,B.pmax=0,1,110; legs(B); arms(B,ZS)
    torso(B,[(236,-1,0,30.5,45,2.7),(252,-1,0,33,46.5,2.7),(286,-1,0,38.3,59.7,2.9),(318,-1.5,0,37.8,60.3,3.2),(ZT,-2.5,0,35.5,59.8,3.4)],7.5,'visor')
    W_,H_=184,95
    hk=[(-46,0,0,58,30,2.3),(-26,0,0,78,41,2.6),(4,0,0,W_/2-1,H_/2-.5,3.4),(26,0,0,W_/2,H_/2,7),(43.5,0,0,W_/2-1.6,H_/2-1.6,7.5)]
    head(B,hk,16,29,12,(163.4,78),(171,84),12,41,0,(58,14),'visor'); brand(B); return B
def mono():
    B=Robot('monolith_v2'); B.sx,B.up,B.pmax=0,1,110; legs(B); arms(B,ZS)
    torso(B,[(236,-1,0,31,44.5,2.6),(256,0,0,34,48.5,2.6),(286,0,0,37.5,59.7,2.8),(318,-1,0,37.5,60.3,3.2),(ZT,-2.5,0,35,59.8,3.4)],7.5,'monolith')
    W_,H_=93,180
    hk=[(-40,0,3,20,54,2.2),(-24,0,3,36,77,2.4),(0,0,0,W_/2-1.2,H_/2-1.5,3.2),(22,0,0,W_/2,H_/2,8.5),(35,0,0,W_/2-1.3,H_/2-1.3,9)]
    head(B,hk,12,22,55,(78,163.4),(83.6,170.6),2,32.5,-3,(24,52),'monolith'); brand(B); return B
MODELS={'visor':visor,'monolith_v2':mono}
DENS={'rubber':1.21}; FILL=.92
def linkprops(B):
    it={}
    for n,(m,l,c) in B.parts.items(): it.setdefault(l,[]).append((m,m.volume()/1000*DENS.get(c,1.24)*FILL))
    for n,(m,l,c,g) in B.comps.items():
        if g: it.setdefault(l,[]).append((m,g))
    r={}
    for l,x in it.items():
        cs=[]
        for m,g in x: t=tm(m); t.density=g/1000/abs(t.volume); cs.append((g/1000,t.center_mass,t.moment_inertia))
        if l=='base': cs.append((.12,np.array([0,0,200.]),np.eye(3)*.12*50**2))
        Mt=sum(c[0] for c in cs); C=sum(c[0]*c[1] for c in cs)/Mt
        r[l]=(Mt,C,sum(c[2]+c[0]*((d:=c[1]-C)@d*np.eye(3)-np.outer(d,d)) for c in cs)*1e-6)
    return r
QS=[dict(grip_L=58),dict(elbow_L=90,grip_L=30),dict(shoulder_pitch_L=-50,grip_L=0),dict(neck_pan=80),dict(neck_tilt=18),dict(neck_tilt=-18),dict(neck_pan=60,neck_tilt=18),dict(shoulder_pitch_L=110),dict(shoulder_pitch_L=-50),dict(shoulder_roll_L=100),dict(elbow_L=105),dict(shoulder_pitch_L=90,shoulder_roll_L=90,elbow_L=100),dict(shoulder_pitch_L=90,shoulder_roll_L=88,elbow_L=60),dict(shoulder_pitch_L=60,shoulder_roll_L=20,elbow_L=70)]
if __name__=='__main__':
    for k in(sys.argv[1:] or MODELS):
        B=MODELS[k](); p=linkprops(B); m=sum(x[0] for x in p.values()); print('==',k,'H',round(B.H),'kg',round(m,3),'com',(sum(x[0]*x[1] for x in p.values())/m).round(1),'printed g',round(sum(x[0].volume()/1000*1.24*FILL for x in B.parts.values())))
        for n,(q,l,c) in B.parts.items():
            if n in('torso','chest','chest_inlay','belt','electronics_tray','head_back','head_front','phone_tray','phone_insert','phone_bezel','neck_yoke','ear_L'): print('  ',n,tm(q).extents.round(),round(q.volume()/1000,1))
        report(B,QS)
