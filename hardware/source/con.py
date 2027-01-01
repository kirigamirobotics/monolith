"""Three sleek body directions. Smooth lofted shells around the real component solids. mm."""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from cad import M,Mesh,box,cyl,frame,tf,prism,tm,CrossSection,U
import numpy as np, trimesh
from scipy.interpolate import PchipInterpolator as PI
from scipy.interpolate import CubicSpline
def loft(keys,r0=6,r1=6,shr=0,N=96,step=1.6,smooth=True):
    """keys: rows (t, cx, cy, ax, ay, n): superellipse sections stacked along z, ends rounded by r0/r1, shr = inset"""
    K=np.array(keys,float); t0,t1=K[0,0]+shr,K[-1,0]-shr
    f=(CubicSpline if smooth=='c' else PI)(K[:,0],K[:,1:])
    e=lambda r:r*(1-np.cos(np.linspace(0,np.pi/2,12)))[:-1] if r>0 else np.array([])
    mid=np.linspace(t0+r0,t1-r1,max(8,int((t1-t0)/step)))
    T=np.concatenate([t0+e(r0),mid,(t1-e(r1))[::-1]]); th=np.linspace(0,2*np.pi,N,endpoint=False); V=[]
    for t in T:
        cx,cy,ax,ay,n=f(np.clip(t,K[0,0],K[-1,0])); d=shr
        if r0>0 and t<t0+r0: d+=r0-np.sqrt(max(0,r0**2-(t0+r0-t)**2))
        if r1>0 and t>t1-r1: d+=r1-np.sqrt(max(0,r1**2-(t-t1+r1)**2))
        ax=max(ax-d,.4); ay=max(ay-d,.4); c,s=np.cos(th),np.sin(th)
        V.append(np.c_[cx+ax*np.sign(c)*abs(c)**(2/n),cy+ay*np.sign(s)*abs(s)**(2/n),np.full(N,t)])
    m=len(T); V=np.vstack(V+[[V[0].mean(0)],[V[-1].mean(0)]]); F=[]
    i=np.arange(N); j=(i+1)%N
    for k in range(m-1): a=k*N; F+= [np.c_[a+i,a+j,a+N+j],np.c_[a+i,a+N+j,a+N+i]]
    F+=[np.c_[j,i,np.full(N,m*N)],np.c_[(m-1)*N+i,(m-1)*N+j,np.full(N,m*N+1)]]
    r=M(Mesh(V.astype(np.float32),np.vstack(F).astype(np.uint32))); assert r.status().name=='NoError',r.status(); return r
# lofts along x (local z->x): keys (x, cy, cz, ay, az, n)
def loftx(keys,**k):
    kk=[(a,cz,cy,az,ay,n) for a,cy,cz,ay,az,n in keys]; m=loft(kk,**k)      # local x=z world, local y=y, local z=x
    return m.transform([[0,0,1,0],[0,-1,0,0],[1,0,0,0]]).mirror([0,1,0]).transform([[1,0,0,0],[0,1,0,0],[0,0,1,0]]) if False else m.transform([[0,0,1,0],[0,1,0,0],[-1,0,0,0]]).mirror([0,0,1])
def slab(axis,p,w=.9):
    b=[-500,500]*3; i='xyz'.index(axis); b[2*i],b[2*i+1]=p-w/2,p+w/2; return box(*b)
def half(axis,p,sign):
    b=[-500,500]*3; i='xyz'.index(axis); b[2*i+(0 if sign>0 else 1)]=p; return box(*b)
SVM=trimesh.load(HERE+'/servo/sts3215_03a_v1.stl'); SVM.apply_scale(1000); SVM.merge_vertices()
sv=M(Mesh(np.asarray(SVM.vertices,np.float32),np.asarray(SVM.faces,np.uint32)))
def rr(w,h,r,n=12):
    a=np.linspace(0,np.pi/2,n); q=[]
    for i,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))): q+=[(sx*(w/2-r)+r*np.cos(t+i*np.pi/2),sy*(h/2-r)+r*np.sin(t+i*np.pi/2)) for t in a]
    return q
class Body:
    def __init__(s): s.p=[]; s.hw=[]; s.piv={}
    def add(s,n,m,mat,g='base'): 
        if not m.is_empty(): s.p.append((n,m,mat,g))
    def srv(s,n,T,g): s.hw.append((n,tf(sv,T),g))
    def pair(s,n,m,mat,g):
        for k in(1,-1): s.add(n+'LR'[k<0],m if k>0 else m.mirror([0,1,0]),mat,g+'_'+'LR'[k<0] if g!='base' else g)
def lower(B,hip,ys,style):
    """feet, wheels and legs up to z=hip"""
    R=40; ax=-56
    # foot fairing, loft along x
    k=[(-107,ys,19,8,9.5,2.2),(-88,ys,27,15,17,2.4),(-60,ys,36.5,21.5,24.5,2.6),(-20,ys,33,22.5,24,2.8),(30,ys,27,20,19.5,2.6),(66,ys,22,15.5,14.5,2.4),(90,ys,18,8,8,2.2)]
    ft=loftx(k,r0=7,r1=6); ftb=loftx(k,r0=7,r1=6,shr=1.1)
    wh_y=ys+22.5; well=cyl((ax,wh_y-1.5,R),'y',R+2.5,60,seg=96)
    omni=cyl((56,ys-15,20),'y',21.5,30,seg=64)
    sole=half('z',14.5,-1)
    ft=ft-well-half('z',15.5,-1)-(slab('z',26,1.0)^half('x',-30,1)); ftb=ftb-well-omni-half('z',9.5,-1)
    ft=ft-omni
    lk=[(48,-30,ys,19,16.5,2.3),(80,-26,ys-1,14.5,13,2.2),(hip*.55,-14,ys-5,17.5,15.5,2.2),(hip*.8,-5,ys-10,20,17.5,2.3),(hip+8,-1,ys-15,20,19,2.4)]
    lg=loft(lk,r0=3,r1=6); lgb=loft(lk,r0=3,r1=6,shr=1.2)
    kn=hip*.55; band=half('z',kn-7,1)^half('z',kn+7,-1)
    B.pair('foot',ft-lg,'shell','base'); B.pair('foot_core',ftb,'core','base')
    B.pair('leg',lg-ft-band-(slab('z',62,14)),'shell','base'); B.pair('leg_core',lgb,'core','base')
    # wheel: slim 14 mm tyre, smooth dished disc
    w=14; y0=wh_y
    ty=cyl((ax,y0,R),'y',R,w,seg=160); ty=M.hull(cyl((ax,y0+2.5,R),'y',R,w-5,seg=160)+cyl((ax,y0,R),'y',R-2.5,w,seg=160))-cyl((ax,y0-5,R),'y',R-6.5,40,seg=160)
    disc=cyl((ax,y0+1,R),'y',R-6.6,w-3.5,seg=160)
    disc=disc-(cyl((ax,y0+w-4.2,R),'y',R-11.5,9,seg=160)-cyl((ax,y0+w-4.2,R),'y',R-12.7,9,seg=160))
    disc=disc-M.sphere(70,160).translate([ax,y0+w-4+70-1.0,R]) 
    ring=cyl((ax,y0+w-5.0,R),'y',R-11.6,1.5,seg=160)-cyl((ax,y0+w-8,R),'y',R-12.6,20,seg=160)
    B.pair('tyre',ty,'rubber','base'); B.pair('disc',disc,'shell' if style!='b' else 'core','base'); B.pair('wring',ring,'accent','base')
    B.pair('heelroll',cyl((-96,ys-6,11),'y',8,12,seg=48),'rubber','base')
    om=cyl((56,ys-11,20),'y',19.8,22,seg=20); B.pair('omni',om,'rubber','base')
    for k_ in(1,-1): B.srv('wheel',frame((ax+12.5,k_*(y0-21.0),R),(-1,0,0),(0,k_,0)),'base')
def arm(B,ysh,zsh,hw=0):
    """shoulder pod + upper arm + forearm + hand. ysh = torso side plane"""
    ya=ysh+19.5; zr=zsh-12.5; zc=zr-45; ze=zc-12.5
    pod=loft([(zsh-20,0,ya,20.5,15,2.4),(zsh,0,ya,23.5,17.8,2.4),(zsh+18,0,ya-.5,22.5,17,2.3),(zsh+30,0,ya-2.5,15,11.5,2.1)],r0=2,r1=10)
    podb=loft([(zsh-24,0,ya,19,14,2.3),(zsh,0,ya,22.3,16.6,2.4),(zsh+28,0,ya-2.5,14,10,2.1)],r0=4,r1=8)
    jy=cyl((0,ysh-3,zsh),'y',14,10,seg=64)
    fork=cyl((-22.8,ya,zr),'x',12.5,45.6,seg=64); cap=cyl((-24,ya,zr),'x',8.5,48,seg=64)
    uk=[(ze-9,0,ya,15.5,20.5,2.6),(ze+14,0,ya,17,21.5,2.6),(zc+10,0,ya,18.5,21.5,2.6),(zr-9,0,ya,19,18,2.4)]
    up=loft(uk,r0=6,r1=8); upb=loft([(ze-12,0,ya,13.5,19,2.5),(zr-4,0,ya,17,16,2.4)],r0=8,r1=6)
    up=up-cyl((0,ya-40,ze),'y',14.2,80,seg=64)
    ej=cyl((0,ya-22.3,ze),'y',12.6,44.6,seg=64); ec=cyl((0,ya-23.4,ze),'y',8,46.8,seg=64)
    fk=[(ze-88,2,ya,9.5,10.5,2.2),(ze-60,1,ya,12.5,13.5,2.3),(ze-28,0,ya,16,17.5,2.4),(ze-13,0,ya,15.5,17,2.4)]
    fa=loft(fk,r0=3,r1=5); fab=loft([(ze-92,2,ya,8.3,9.3,2.2),(ze-60,1,ya,11.3,12.3,2.3),(ze-2,0,ya,12,18,2.4)],r0=3,r1=4)
    B.pair('pod',pod-slab('z',zsh+9,1),'shell','sh'); B.pair('pod_core',podb+jy,'core','sh')
    B.pair('fork',fork,'core','ua'); B.pair('forkcap',cap,'metal','ua'); B.pair('upper',up,'shell','ua'); B.pair('upper_core',upb,'core','ua')
    B.pair('elbow',ej+fab,'core','fa'); B.pair('elbowcap',ec,'metal','fa'); B.pair('fore',fa-slab('z',ze-70,1.0),'shell','fa')
    zh=ze-93
    palm=loft([(zh-24,4,ya,5.5,10.5,2.6),(zh-8,3,ya,7.5,10.5,2.5),(zh+3,2,ya,7,8.5,2.3)],r0=4,r1=2)
    fing=[]
    for i,y in enumerate((-7.2,0,7.2)):
        L=30 if i==1 else 26
        fing.append(loft([(zh-22-L,11,ya+y,2.6,2.7,2.2),(zh-22-L*.5,7,ya+y,3.1,3.1,2.3),(zh-20,4,ya+y,3.6,3.3,2.4)],r0=2.4,r1=1,N=32))
    th=loft([(zh-34,17,ya-9,2.7,2.7,2.2),(zh-20,13,ya-10,3.2,3.1,2.2),(zh-6,6,ya-7,3.8,3.4,2.3)],r0=2.4,r1=1,N=32)
    B.pair('hand',palm+U(*fing)+th,'core','fa')
    for k in(1,-1):
        s='LR'[k<0]; B.piv['sh_'+s]=(0,k*ysh,zsh); B.piv['ua_'+s]=(0,k*ya,zr); B.piv['fa_'+s]=(0,k*ya,ze)
        B.srv('shoulder_roll',frame((0,k*ya,zsh),(0,0,-1),(1,0,0)),'sh_'+s); B.srv('elbow',frame((0,k*ya,zc),(0,0,-1),(0,k,0)),'ua_'+s)
        B.srv('shoulder_pitch',frame((-6 if B.deep else 0,k*(ysh-18.7),zsh+(12.5 if not B.down else -12.5)),(0,0,-1 if not B.down else 1),(0,k,0)),'base')
    return ya
def phone(B,c,wy,hz,g,nrm=0,face='face'):
    """phone with screen facing +x, centre c, size wy x hz"""
    x,y,z=c; t=8.75
    b=prism(rr(wy,hz,12),x-t,x-.4).translate([0,y,z]); gl=prism(rr(wy-2.6,hz-2.6,11),x-.5,x).translate([0,y,z])
    B.add('phone',b,'phone',g); B.add('screen',gl,face,g); B.hw.append(('phone',b,g))
def batt(B,x,z,y=0,upright=False):
    b=box(x-17,x+17,-37.5,37.5,z-13.3,z+13.3) if not upright else box(x-13.3,x+13.3,-17,17,z-37.5,z+37.5)
    B.hw.append(('battery',b,'base'))
def neck(B,z0,z1,r=13): B.add('neck',loft([(z0-8,-2,0,r+3,r+4,2.1),((z0+z1)/2,-2,0,r,r+1,2.1),(z1+6,-1,0,r+2,r+4,2.1)],r0=1,r1=1),'core','head')
# ===================================================== A: landscape phone, helmet head
def A():
    B=Body(); B.deep=False; B.down=False; hip=196; B.hip=hip; lower(B,hip,48,'a')
    ysh=60; zsh=306
    tk=[(hip+30,-1,0,29,41,2.6),(hip+58,-1,0,33,46,2.6),(hip+98,-1,0,38.5,57,2.8),(zsh+16,-2,0,37,60.3,2.9),(zsh+40,-5,0,33,54,2.7)]
    to=loft(tk,r0=5,r1=14); tb=loft(tk,r0=5,r1=14,shr=1.2)
    pk=[(hip-8,-1,0,28,44,2.5),(hip+10,-1,0,31.5,48.5,2.7),(hip+34,-1,0,30,43,2.6)]; pe=loft(pk,r0=12,r1=3)
    B.add('pelvis',pe-(slab('z',hip+16,1)),'shell'); B.add('pelvis_core',loft(pk,r0=12,r1=3,shr=1.2),'core')
    vee=M.extrude(CrossSection([[(-60,zsh+60),(-21,zsh+2),(-15,hip+30),(15,hip+30),(21,zsh+2),(60,zsh+60)]]),200).transform([[0,0,1,0],[1,0,0,0],[0,1,0,0]])
    front=vee^half('x',5,1)
    B.add('torso',to-front-slab('x',-14,.9)-slab('z',hip+58,.9),'shell'); B.add('torso_core',tb,'core')
    l=loft(tk,r0=5,r1=14,shr=.7)^box(5,200,-.8,.8,hip+66,zsh-4); B.add('line',l,'accent')
    ya=arm(B,ysh,zsh); 
    zt=zsh+44; zh=zt+58; neck(B,zt-6,zt+12)
    W,H=184,94
    hk=[(-46,0,zh,58,30,2.3),(-26,0,zh,78,41,2.6),(4,0,zh,W/2-1,H/2-.5,3.4),(26,0,zh,W/2,H/2,3.8),(41,0,zh,W/2-3,H/2-3,3.8)]
    h=loftx(hk,r0=16,r1=4,N=160); hb=loftx(hk,r0=16,r1=4,N=160,shr=1.0)
    rec=prism(rr(168,83,15),32,99).translate([0,0,zh]); win=prism(rr(176,87.5,19),36,99).translate([0,0,zh])
    B.add('head',h-win-slab('x',12,.9),'shell','head'); B.add('head_core',hb-rec,'gloss','head')
    phone(B,(40.6,0,zh),163.4,78,'head',face='face_l')
    for k in(1,-1): B.add('ear',cyl((-8,k*(W/2-7) if k>0 else -(W/2-7),zh),'y' if k>0 else '-y',15,9.5,seg=96)-cyl((-8,k*(W/2+1.5),zh),'y' if k>0 else '-y',12,9,seg=96)+cyl((-8,k*(W/2-7),zh),'y' if k>0 else '-y',10.8,8,seg=96),'accent' if False else 'core','head'); B.add('earring',cyl((-8,k*(W/2+1.4),zh),'y' if k>0 else '-y',12,.8,seg=96)-cyl((-8,k*(W/2+1),zh),'y' if k>0 else '-y',10.8,3,seg=96),'accent','head')
    B.srv('neck_pan',frame((-11,0,zsh+23),(1,0,0),(0,0,1)),'base'); B.srv('neck_tilt',frame((0,0,zh-3),(0,0,-1),(0,1,0)),'head')
    batt(B,-1,hip+13); B.H=zh+H/2; B.zp=zh; return B
# ===================================================== B: portrait phone as a tall slim face
def Bb():
    B=Body(); B.deep=False; B.down=False; hip=184; B.hip=hip; lower(B,hip,46,'b')
    ysh=60; zsh=284
    tk=[(hip-10,-1,0,27,42,2.4),(hip+14,-1,0,31,46.5,2.6),(hip+44,0,0,31,42.5,2.5),(hip+76,0,0,36,54,2.6),(zsh+14,-1,0,36,60.3,2.8),(zsh+40,-4,0,32,55,2.7)]
    to=loft(tk,r0=12,r1=12); tb=loft(tk,r0=12,r1=12,shr=1.2)
    c1=half('z',hip+36,1)^half('z',hip+52,-1)
    B.add('torso',to-c1-slab('y',0,1.0)^U(half('z',0,1)),'shell'); B.add('torso_core',tb,'core')
    B.add('line',loft(tk,r0=12,r1=12,shr=.8)^(slab('z',hip+44,1.6)),'accent')
    arm(B,ysh,zsh); neck(B,zsh+33,zsh+52,14)
    zh=zsh+44+90; W,H=88,176
    hk=[(-40,0,zh+4,20,52,2.2),(-24,0,zh+3,34,74,2.4),(0,0,zh,W/2-1.5,H/2-2,3.2),(22,0,zh,W/2,H/2,3.8),(32,0,zh,W/2-2,H/2-2,3.8)]
    h=loftx(hk,r0=12,r1=4,N=160); hb=loftx(hk,r0=12,r1=4,N=160,shr=1.0)
    win=prism(rr(83.5,169.5,17),28,99).translate([0,0,zh]); rec=prism(rr(81,166.5,14),22.5,99).translate([0,0,zh])
    B.add('head',h-win-slab('x',4,.9),'shell','head'); B.add('head_core',hb-rec,'gloss','head'); phone(B,(32,0,zh),78,163.4,'head',face='face_p')
    B.add('headline',loftx(hk,r0=12,r1=4,N=160,shr=.5)^slab('x',4,.9),'accent','head')
    B.srv('neck_pan',frame((-11,0,zsh+17),(1,0,0),(0,0,1)),'base'); B.srv('neck_tilt',frame((-4,0,zsh+78),(0,0,-1),(0,1,0)),'head')
    batt(B,-1,hip+13); B.H=zh+H/2; B.zp=zh; return B
# ===================================================== C: phone in the chest, small visor head
def C():
    B=Body(); B.deep=True; B.down=True; hip=200; B.hip=hip; lower(B,hip,46,'c')
    ysh=60; zsh=380; zp=hip+27+88
    tk=[(hip+16,7,0,34,47,3.3),(hip+40,4,0,40,50.5,3.6),(hip+100,2.5,0,42,52.5,3.6),(zsh-30,1.5,0,43,59,3.3),(zsh+4,0,0,43.5,60.3,3.1),(zsh+31,-2,0,38,49,2.8)]
    to=loft(tk,r0=9,r1=13); tb=loft(tk,r0=9,r1=13,shr=1.2)
    pk=[(hip-10,0,0,25,40,2.4),(hip+6,1,0,30.5,45,2.6),(hip+22,2,0,30,43.5,2.8)]
    B.add('pelvis',loft(pk,r0=12,r1=3),'shell'); B.add('pelvis_core',loft([(hip+10,2,0,28,42,2.7),(hip+24,3,0,28.5,43,2.8)],r0=2,r1=1),'core')
    xf=43.6
    bez=prism(rr(88,174,17),-60,xf+1.6).translate([0,0,zp]); win=prism(rr(89.4,175.4,17.7),20,99).translate([0,0,zp]); rec=prism(rr(79.5,165,13),xf-10,99).translate([0,0,zp])
    B.add('torso',to-win-slab('x',-16,.9),'shell'); B.add('torso_core',tb-win,'core')
    B.add('phone_frame',(bez^half('x',10,1))-rec,'gloss'); phone(B,(xf+.9,0,zp),78,163.4,'base',face='face_c')
    arm(B,ysh,zsh); neck(B,zsh+27,zsh+48,12.5)
    zh=zsh+88
    hk=[(zh-41,6,0,19,17,2.2),(zh-26,3,0,31,26,2.4),(zh,0,0,38,32,2.4),(zh+22,-3,0,37,31,2.3),(zh+41,-6,0,24,20,2.1)]
    h=loft(hk,r0=10,r1=14,N=128); hb=loft(hk,r0=10,r1=14,N=128,shr=.9)
    vis=prism(rr(200,44,20),-3,99).translate([0,0,zh+4]); 
    B.add('head',h-(vis^half('x',-3,1))-slab('x',-20,.9),'shell','head'); B.add('head_core',hb,'visor','head')
    B.add('eye',loft(hk,r0=10,r1=14,N=128,shr=.6)^prism(rr(40,3,1.4),8,99).translate([0,0,zh+6]),'accent','head')
    B.srv('neck_pan',frame((-20,0,zsh+4),(1,0,0),(0,0,1)),'base'); B.srv('neck_tilt',frame((-2,0,zh-4),(0,0,-1),(0,1,0)),'head')
    batt(B,-19,hip+66,upright=True); B.H=zh+41; B.zp=zp; return B
def stab(B):
    """rough mass/CoM: 2 mm printed walls + real parts. static tip limits about the drive axle (x=-56)"""
    it=[]
    for n,m,mt,g in B.p:
        if mt in('phone',) or mt.startswith('face') or mt in('accent','metal') : continue
        t=tm(m); 
        if n.startswith(('disc','tyre')): it.append((min(abs(t.volume)*1.24e-6,.035),t.center_mass)); continue
        if n.startswith('omni'): it.append((.028,t.center_mass)); continue
        a=t.area if mt=='shell' else t.area*.35; it.append((min(a*2.0*1.24e-6,abs(t.volume)*1.24e-6),t.centroid))
    for n,m,g in B.hw: it.append(({'phone':.249,'battery':.137,'wheel':.068}.get(n,.055),tm(m).center_mass))
    it.append((.15,np.array([0,0,B.hip+30.])))
    M_=sum(i[0] for i in it); c=sum(i[0]*np.array(i[1]) for i in it)/M_; rear=c[0]+(96 if len(sys.argv)<9 else 56); return M_,c,9.81*rear/c[2],M_*9.81*rear/(B.H-15),M_*9.81*rear/(B.H*.62)
BUILD={'A':A,'B':Bb,'C':C}
if __name__=='__main__':
    for k in(sys.argv[1:] or 'ABC'):
        B=BUILD[k](); allm=U(*[p[1] for p in B.p if p[2] not in('phone',) and not p[2].startswith('face')])
        m_,c_,a_,f_,f2=stab(B); print('==',k,'height',round(B.H),'kg',round(m_,2),'com',c_.round(),'decel',round(a_,2),'head push N',round(f_,1),'chest N',round(f2,1))
        for n,m,g in B.hw:
            if n=='phone': continue
            o=(m-allm).volume(); bb=np.array((m-allm).bounding_box()).round() if o>5 else ''
            print('  ',n,g,'outside %:',round(100*o/m.volume(),1),bb)
