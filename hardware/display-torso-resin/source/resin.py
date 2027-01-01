"""Resin versions of Monolith's chest plate and phone holder for the Anycubic Photon Mono 4 Ultra.
usage: python resin.py <../../stl> <output folder>      needs cad.py from ../../source next to it
Local frame = head_plate.stl: x towards the phone screen, z up."""
import sys,os,numpy as np,trimesh
from cad import M,box,cyl,U,tm,fromtm,CrossSection
from manifold3d import JoinType as JT
S,O=sys.argv[1:3]; os.makedirs(O+'/single_parts',exist_ok=True)
load=lambda n:fromtm(trimesh.load(f'{S}/{n}.stl'))
def poly(P):
    c=CrossSection([[tuple(map(float,p)) for p in P]]); return c if c.area()>1e-6 else CrossSection([[tuple(map(float,p)) for p in P[::-1]]])
def slot(x,y,w,h):
    c=min(w,h)*.28; return poly([(-w/2+c,-h/2),(w/2-c,-h/2),(w/2,-h/2+c),(w/2,h/2-c),(w/2-c,h/2),(-w/2+c,h/2),(-w/2,h/2-c),(-w/2,-h/2+c)]).translate([x,y])
XZ=lambda y0,t:[[1,0,0,0],[0,0,-1,y0+t],[0,1,0,0]]
XYp=lambda z0:[[1,0,0,0],[0,1,0,0],[0,0,1,z0]]
pl=lambda c,t,T:M.extrude(c,t).transform(T)
a=lambda k,y0,y1:(min(k*y0,k*y1),max(k*y0,k*y1))
hexa=lambda x,y,z,af,h:cyl((x,y,z),'x',af/2/np.cos(np.pi/6),h,seg=6)
XB=-1.65; P1=XB-5.2; P0=XB-7.4; ZB=4.2; ZJ=84.3; ZT=30.9        # phone back, plate front/back, phone bottom, jaw screw height, tilt axis
SHEET=1.5                                                       # self-adhesive rubber sheet in place of the TPU pads
def head():
    h=load('head_plate')
    for k in(1,-1):
        h=h+cyl((P0,k*22,ZJ),'x',5.2,6.6)+box(P0,P0+1,*a(k,17,27),ZJ-5,ZJ+5)                                   # wider boss, old insert hole filled
        h=h-cyl((P0-5,k*22,ZJ),'x',1.75,20,seg=32)-hexa(P0+3,k*22,ZJ,5.8,9)                                    # M3 through hole, trap for an M3 nut from the phone side
        h=h+box(P1-.1,XB-SHEET,*a(k,11,21),ZB+17.5,ZB+48)                                                      # the TPU back pads become raised blocks
        h=h+pl(poly([(P1-.2,ZB-1.8),(P1+3.6,ZB-1.8),(P1-.2,ZB+2)]),12.5,XZ(a(k,14.5,27)[0],12.5))              # gusset behind each phone rest
        h=h+(box(P1-.1,XB-SHEET,*a(k,24.4,30),0,34)^pl(poly([(-30,ZB+10),(-20,ZB-2.4),(-20,-1),(20,-1),(20,ZB-2.4),(30,ZB+10),(30,40),(-30,40)]),20,[[0,0,1,-12],[1,0,0,0],[0,1,0,0]])) # rib over the narrow link that carries the phone rest
    for y,z in((-9,ZT+41.8),(9,ZT+41.8),(-25,ZT+22),(25,ZT+22)): h=h-cyl((P0-1,y,z),'x',1.75,4,seg=32)
    return h
def jaw(k,orig=False,w=78):
    g=0 if orig else .1; t=2.4 if orig else 3.0
    c=box(P0-2.8,P0-.15,*a(k,14.5,40.5+t),ZJ-7+g,ZJ+7-g)-M.hull(cyl((P0-9,k*19,ZJ),'x',1.75,20,seg=24)+cyl((P0-9,k*29,ZJ),'x',1.75,20,seg=24))
    z0,z1=ZT+10,ZJ+7-g
    pf=poly([(P0-2.8,z1-22),(P0-2.8,z1),(XB+13.4,z1),(XB+13.4,z0),(XB-1,z0)])
    c=c+pl(pf-slot(XB+4.5,(z0+ZJ+7)/2-1,7,26),t,XZ(40.5 if k>0 else -40.5-t,t))+box(XB+11.3,XB+13.4,*a(k,36.6,40.5+t),z0,z1)
    if not orig: c=c+pl(poly([(P0-.3,k*37.8),(P0-.3,k*40.7),(P0+2.6,k*40.7)]),14-2*g,XYp(ZJ-7+g))               # gusset in the corner
    return c.translate([0,k*(w-78)/2,0])
def knob(k): return cyl((P0-9.6,k*22,ZJ),'x',6.6,6.6,seg=12)-cyl((P0-20,k*22,ZJ),'x',1.75,40,seg=32)-hexa(P0-9.7,k*22,ZJ,5.8,3.2)
def chest():
    return load('chest_plate')
if __name__=='__main__':
    vol=lambda m:round(m.volume(),2)
    for k,n in((1,'L'),(-1,'R')): print('jaw formula vs original STL',vol(jaw(k,True)),vol(load('phone_jaw_'+n)))
    H=head(); C=chest(); J={k:jaw(k) for k in(1,-1)}; K={k:knob(k) for k in(1,-1)}
    for W,HZ in((64,131),(71.5,147),(78,163.4),(84,171)):
        ph=box(XB,XB+8.75,-W/2,W/2,ZB,ZB+HZ); bump=box(XB-2.2,XB,W/2-40,W/2-4,ZB+HZ-42,ZB+HZ-4)
        r=[]
        for k in(1,-1):
            j=jaw(k,w=W); bolt=cyl((P0-6.4,k*22,ZJ),'x',1.5,11.9)+hexa(P0-8.5,k*22,ZJ,5.5,2)+hexa(P0+3.01,k*22,ZJ,5.5,2.4)
            r+=[vol(j^H),vol(j^ph),vol(j^K[k]),vol(bolt^H),vol(bolt^j),vol(bolt^K[k]),vol(bolt^ph)]
        print('phone',W,'overlaps mm3',r,'phone/head',vol(ph^H),vol(bump^H),'jaw/jaw',vol(jaw(1,w=W)^jaw(-1,w=W)))
    NX=P0-14.35; sweep=U(*[box(-13,13,-24,24,-22,-18).rotate([0,q,0]).translate([NX,0,ZT]) for q in range(-20,21,2)])
    print('neck sweep overlap: new',vol(sweep^H),'original',vol(sweep^load('head_plate')))
    for z in(13,15,17): print('link at z',z,[(s.min(0).round(1).tolist(),s.max(0).round(1).tolist()) for s in tm(H).section([0,0,1],[0,0,z]).discrete])
    E=lambda **k:trimesh.transformations.rotation_matrix(np.radians(k['d']),k['ax'])
    def place(m,rots,x,y):
        t=tm(m); t.apply_translation(-t.bounds.mean(0))
        for ax,d in rots: t.apply_transform(E(ax=ax,d=d))
        t.apply_translation([x-t.bounds[:,0].mean(),y-t.bounds[:,1].mean(),5-t.bounds[0,2]]); return t
    X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
    # chest: front face looks away from the build plate, one corner first
    ch=place(C,[(X,12),(Y,-30),(Z,90)],0,0)
    # head plate: phone side looks at the build plate, so the support marks end up behind the phone
    hp=place(H,[(X,10),(Y,18),(Z,90)],-30,0)
    jl=place(J[1],[(X,35),(Y,12),(Z,90)],38,-21); jr=place(J[-1],[(X,-35),(Y,12),(Z,90)],38,21)
    k1=place(K[1],[(Y,60)],-45,33); k2=place(K[-1],[(Y,60)],-15,33)
    P={'plate_1_phone_holder':dict(head_plate=hp,phone_jaw_L=jl,phone_jaw_R=jr,jaw_knob_1=k1,jaw_knob_2=k2),'plate_2_chest':dict(chest_plate=ch)}
    for n,d in P.items():
        al=trimesh.util.concatenate(list(d.values())); al.export(f'{O}/{n}.stl'); v=sum(q.volume for q in d.values())/1000
        print(n,'size',al.extents.round(1),'x',al.bounds[:,0].round(1),'y',al.bounds[:,1].round(1),'top',al.bounds[1,2].round(1),'ml',round(v,1))
        L=list(d.items())
        for i,(p,q) in enumerate(L):
            q.export(f'{O}/single_parts/{p}.stl'); r=trimesh.load(f'{O}/single_parts/{p}.stl'); print('  ',p,q.extents.round(1),'watertight',r.is_watertight,'bodies',len(r.split()))
            for p2,q2 in L[i+1:]:
                A,B=q.bounds,q2.bounds; print('      bbox gap to',p2,round(max((np.maximum(A[0],B[0])-np.minimum(A[1],B[1]))[:2]),1))
    import pickle; pickle.dump({n:{p:(q.vertices,q.faces) for p,q in d.items()} for n,d in P.items()},open('/tmp/p.pkl','wb'))
    asm=dict(head=H,jl=J[1],jr=J[-1],k1=K[1],k2=K[-1]); pickle.dump({n:(tm(m).vertices,tm(m).faces) for n,m in asm.items()},open('/tmp/a.pkl','wb'))
