import os; HERE=os.path.dirname(os.path.abspath(__file__))
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from models import *
import solid as _S, monolith as _T, realparts as RP
import bpy, math, mathutils, addon_utils
def make(name):
    real=name.startswith('monolith'); B=MODELS[name](); S=.001; dark=name!='visor'
    bpy.ops.wm.read_factory_settings(use_empty=True); addon_utils.enable('cycles'); sc=bpy.context.scene
    sc.unit_settings.system='METRIC'; sc.unit_settings.length_unit='MILLIMETERS'
    def col(n,p=None): c=bpy.data.collections.new(n); (p or sc.collection).children.link(c); return c
    RB=col('ROBOT'); CP=col('Printed parts',RB); CC=col('Bought components',RB); CW=col('Cables',RB); CS=col('Screws',RB); CL=col('Labels',RB); CR=col('Rig',RB)
    hx=lambda h:tuple(((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4)))
    def mat(n,h,r,me=0,coat=0,em=0,peel=0,img=None):
        m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*hx(h),1); b.inputs['Roughness'].default_value=r; b.inputs['Metallic'].default_value=me; b.inputs['Coat Weight'].default_value=coat; b.inputs['Coat Roughness'].default_value=.15; m.diffuse_color=(*hx(h),1)
        if em: b.inputs['Emission Color'].default_value=(*hx(h),1); b.inputs['Emission Strength'].default_value=em
        if peel:
            no=nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value=900; bu=nt.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value=peel; bu.inputs['Distance'].default_value=.00004
            nt.links.new(no.outputs[0],bu.inputs['Height']); nt.links.new(bu.outputs[0],b.inputs['Normal'])
        if img:
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(img); t.image.pack(); nt.links.new(t.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=1.7
        return m
    MT=dict(shell=mat('Graphite satin #3A3D42','3A3D42',.36,.3,.2,peel=.25) if dark else mat('Pearl white satin #E9EAEC','E9EAEC',.36,0,.2,peel=.25),
      core=mat('Black satin #17181B','17181B',.45,peel=.25),gloss=mat('Black gloss','08090B',.12,0,.8),rubber=mat('Black TPU','121315',.75,peel=.4),
      accent=mat('Accent amber #FFA850','FFA850',.4) if dark else mat('Accent red #E8432C','E8432C',.42),
      metal=mat('Gunmetal satin','8A8C91',.36,.88,peel=.35),inkd=mat('Lettering black','0E0F11',.5),
      ink=mat('Lettering light grey #B9BDC3','B9BDC3',.45) if dark else mat('Lettering black #1B1C1F','1B1C1F',.45),
      servo=mat('Servo black','1B1C1E',.4),battery=mat('LiPo wrap','2B3E66',.35),pcb_blue=mat('PCB blue','12427A',.4),pcb_green=mat('PCB green','14532F',.4),pcb_black=mat('PCB black','15171A',.4),black=mat('Black plastic','141416',.45),
      grey=mat('Omni wheel body','6E7276',.5),steel=mat('Steel','B9BCC0',.28,1),steel_black=mat('Black oxide steel','2A2B2D',.35,1),phone=mat('Phone body','2A2C30',.3,.8),face=mat('Phone screen','000000',.05,0,1,img=HERE+'/face_p.png' if dark else HERE+'/face_l.png'),
      cable=mat('Servo cable','151517',.5),wire_red=mat('Red wire','B3221C',.45),label=mat('White print','E8E8E8',.5))
    MT|=dict(pcbk=mat('PCB matt black','0D0D0F',.4,0,.3),pcbg=mat('PCB prototype green','0F5A32',.4,0,.3),cream=mat('Nylon connector','DDD3BD',.45),creamdk=mat('Nylon connector, inside','9A8F78',.7),yel=mat('Jumper yellow','EBC021',.4),tgreen=mat('Terminal green','3F9A5E',.45),capb=mat('Capacitor','A7855F',.5),ic=mat('Chip black','1A1A1C',.5),
      greyd=mat('Dark grey part','4A4A4D',.5),dk=mat('Contact opening','040404',.9),solder=mat('Solder','D6D8DB',.25,1),gold=mat('Gold pad','E0B050',.3,1),foil=mat('Battery foil','B9BBC0',.3,.55,.4),foam=mat('Battery foam black','18181A',.6),xt=mat('XT60 yellow','E3A21C',.4),
      wblk=mat('Wire black','141414',.4),wred=mat('Wire red','B4161A',.4),wwht=mat('Wire white','E2E2DF',.4),wyel=mat('Wire yellow','E3BE2A',.4))
    MT['wheelcap']=MT['core'] if dark else MT['shell']
    L={}; OR={'base':(0,0,0)}
    e=bpy.data.objects.new('base',None); CR.objects.link(e); L['base']=e
    for j,(p,c,o,ax,rng) in B.J.items():
        e=bpy.data.objects.new(c,None); CR.objects.link(e); e.empty_display_size=.015; e.empty_display_type='ARROWS'; e.parent=L[p]; e.location=(np.array(o)-np.array(OR[p]))*S; OR[c]=o; L[c]=e
        i=int(np.argmax(np.abs(ax))); e['joint']=j; e['axis']=i; e['sign']=float(np.sign(ax[i])); 
        if rng: e['min_deg'],e['max_deg']=rng
    def pose(q,frame=None):
        for j,(p,c,o,ax,rng) in B.J.items():
            ob=L[c]; r=[0,0,0]; r[ob['axis']]=math.radians(q.get(j,0))*ob['sign']; ob.rotation_euler=r
            if frame is not None: ob.keyframe_insert('rotation_euler',frame=frame)
    def mk(n,m,l,mt,coll,bev=0,ang=30):
        t=tm(m); me=bpy.data.meshes.new(n); me.from_pydata(((t.vertices-np.array(OR[l]))*S).tolist(),[],t.faces.tolist()); me.materials.append(MT[mt]); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(ang))
        ob=bpy.data.objects.new(n,me); coll.objects.link(ob); ob.parent=L[l]
        if bev: b=ob.modifiers.new('edge','BEVEL'); b.width=bev*S; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=math.radians(40); b.harden_normals=True
        return ob
    for n,(m,l,c) in B.parts.items(): mk(n,m,l,c,CP,0 if 'brand' in n else .25)
    # boards and the parts soldered on them get their own colours
    CUT=dict(servo_adapter=(6.25,1,lambda b:'black' if b[1]>2 and b[4]<16 else 'label'),power_splitter=(6.25,1,lambda b:'label'),xiao_esp32s3=(-6.65,-1,lambda b:'steel'),buck_5v=(-6.65,-1,lambda b:'black'),imu=(-6.65,-1,lambda b:'black'))
    RL=dict(servo_adapter=RP.adapter,power_splitter=RP.splitter,xiao_esp32s3=RP.xiao,buck_5v=RP.buck,imu=RP.imu,fuse_holder=RP.fuse,battery=RP.battery,battery_xt60=RP.xt60,battery_balance=RP.balance) if real else {}
    for n,(m,l,c,g) in B.comps.items():
        if n in RL:
            G={}
            for q,mt in RL[n](): G.setdefault(mt,[]).append(q)
            for i,(mt,qs) in enumerate(sorted(G.items(),key=lambda x:x[0]!=c)):
                ob=mk(n if i==0 else f'{n}_{mt}',U(*qs),l,mt,CC,.12 if mt in('cream','yel','tgreen','ic','foil','foam','xt','steel') else 0)
                if i==0: ob['mass_g']=g
            continue
        if n in CUT:
            x,s,f=CUT[n]; h=box(x,99,-99,99,0,999) if s>0 else box(-99,x,-99,99,0,999)
            for i,d in enumerate((m^h).decompose()):
                if d.volume()>5: mk(f'{n}_part{i}',d,l,f(d.bounding_box()),CC)
            m=m-h
        mk(n,m,l,c,CC)['mass_g']=g
    ob=bpy.data.objects['phone_glass']; me=ob.data; v=np.array([q.co[:] for q in me.vertices]); mn,mx=v.min(0),v.max(0); uv=me.uv_layers.new(name='UV')
    for lp in me.loops: q=v[lp.vertex_index]; uv.data[lp.index].uv=((q[1]-mn[1])/(mx[1]-mn[1]),(q[2]-mn[2])/(mx[2]-mn[2]))
    def quad(n,c,X,Y,w,h,img,l):      # flat sticker: centre, right and up directions, size, picture
        c,X,Y=[np.array(v,float) for v in(c,X,Y)]; o=np.array(OR[l]); me=bpy.data.meshes.new(n); me.from_pydata([tuple((c+sx*X*w/2+sy*Y*h/2-o)*S) for sx,sy in((-1,-1),(1,-1),(1,1),(-1,1))],[],[(0,1,2,3)]); uv=me.uv_layers.new(name='UV')
        for i,q in enumerate(((0,0),(1,0),(1,1),(0,1))): uv.data[i].uv=q
        k='img_'+img
        if k not in MT:
            m=mat('Sticker '+img,'FFFFFF',.35,0,.3); t=m.node_tree.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(HERE+f'/img/{img}.png'); t.image.pack(); m.node_tree.links.new(t.outputs[0],m.node_tree.nodes['Principled BSDF'].inputs['Base Color']); MT[k]=m
        me.materials.append(MT[k]); ob=bpy.data.objects.new(n,me); CL.objects.link(ob); ob.parent=L[l]
    def sticker(n,T,l,img):           # on the shaft side of the motor, above the metal plate, as on the real one
        z=(sv^box(-15,-6,-1,1,0,40)).bounding_box()[5]+.12; q=(T@np.array([-10.5,0,z,1]))[:3]; X=T[:3,0]*-1; quad('sticker_'+n,q,X,np.cross(T[:3,2],X),16.7,9,img,l)
    for n,(T,l) in B.SV.items():
        mk('horn_'+n,tf(cyl((12.5,0,16.25),'z',10.05,2.5)-U(*[cyl((x,y,10),'z',1.25,12,seg=16) for x,y in HX]),T),l,'steel',CC)
        a,b_=('ST3215-HS','12V 20kg.cm 106rpm') if 'wheel' in n else ('ST3215','12V 30kg.cm 45rpm')
        tx=(M.extrude(text(a,3.2,'mono').translate([-4,3]),.12)+M.extrude(text(b_,1.7,'mono').translate([-4,-3]),.12))
        if real: sticker(n,T,l,a); continue
        mk('label_'+n,tf(tx.transform([[-1,0,0,0],[0,0,1,12.4],[0,1,0,0]] if n=='elbow_L' else [[1,0,0,0],[0,0,-1,-12.4],[0,1,0,0]]),T),l,'label',CL)
    for n,k in(('L',1),('R',-1)):   # grip motor print on its broad side
        if real: x_,y0_,y1_,za_=B.grip; quad('sticker_grip_'+n,(x_-6.12,k*(y0_+11),za_+5.5),(0,-1,0),(0,0,1),16,8.6,'SC09','forearm_'+n); continue
        x_,y0_,y1_,za_=B.grip; tx=(M.extrude(text('SC09',2.6,'mono').translate([2,6.5]),.12)+M.extrude(text('6V 2.3kg.cm',1.5,'mono').translate([2,2.5]),.12)).transform([[0,0,-1,x_-6.0],[-1,0,0,k*(y0_+13)],[0,1,0,za_]]); mk('label_grip_'+n,tx,'forearm_'+n,'label',CL)
    # component print: only facts from the data sheets
    if real: quad('sticker_battery',(-.5,-.5,RP.BZ1+.1),(0,-1,0),(1,0,0),64,27.1,'zeee','base')
    if not real:
        bt=(M.extrude(text('3S LiPo 11.1V 2200mAh',2.8,'mono').translate([0,3]),.12)+M.extrude(text('24.4Wh  XT60',2.2,'mono').translate([0,-4]),.12))
        mk('label_battery_back',bt.transform([[0,0,-1,-17.5],[-1,0,0,0],[0,1,0,HIP+19.8]]),'base','label',CL); mk('label_battery_top',bt.transform([[0,-1,0,-.5],[1,0,0,0],[0,0,1,HIP+33.1]]),'base','label',CL)
        fr=lambda t,c,x,y,z:M.extrude(text(t,c,'mono'),.1).transform([[0,0,1,x],[1,0,0,y],[0,1,0,z]]); bk=lambda t,c,x,y,z:M.extrude(text(t,c,'mono'),.1).transform([[0,0,-1,x],[-1,0,0,y],[0,1,0,z]])
        for n,m in dict(adapter=fr('Bus Servo',2,6.2+xt0,29,259.8)+fr('Adapter (A)',2,6.2+xt0,29,256.2)+fr('9-12.6V',1.8,6.2+xt0,31,251.5),splitter=fr('12V GND DATA',2,6.2+xt0,-18.5,259.5),xiao=bk('XIAO ESP32S3',1.2,-6.6,-1.5,263.2),imu=bk('BNO085',1.5,-6.6,-31,253),buck=bk('5V 600mA',1.2,-6.6,23,247.5)).items(): mk('label_'+n,m,'base','label',CL)
    # screws
    def screw(i,p,d,l,r=2.85,h=1.65,hx=1.05,washer=False):
        s=M.hull(cyl((0,0,0),'z',r,h*.45)+cyl((0,0,h*.45),'z',r*.62,h*.55))-cyl((0,0,h*.35),'z',hx,h,seg=6)
        if washer: s=s.translate([0,0,.4])+cyl((0,0,0),'z',2.5,.4)
        pass; t=trimesh.geometry.align_vectors([0,0,1],np.array(d,float)); t[:3,3]=p; mk(f'screw_{i}',tf(s,t),l,'steel_black',CS)
    for i,(p,d,l,k) in enumerate(B.screws): screw(i,p,d,l,**({} if k.startswith('M3') else dict(r=1.9,h=1.4,hx=.8,washer=k=='M2w')))
    bpy.context.view_layer.update()
    def cable(n,pts,r=1.3,m='cable'):
        cu=bpy.data.curves.new(n,'CURVE'); cu.dimensions='3D'; cu.bevel_depth=r*S; cu.bevel_resolution=4; cu.resolution_u=16; cu.use_fill_caps=True; sp=cu.splines.new('BEZIER'); sp.bezier_points.add(len(pts)-1); P_=[np.array(p[:3],float) for p in pts]
        for i,bp in enumerate(sp.bezier_points):
            bp.co=P_[i]*S; a=P_[max(i-1,0)]; b_=P_[min(i+1,len(P_)-1)]; t=(b_-a)/(np.linalg.norm(b_-a)+1e-9); bp.handle_left_type=bp.handle_right_type='FREE'
            bp.handle_left=(P_[i]-t*max(np.linalg.norm(P_[i]-a)*.36,1))*S; bp.handle_right=(P_[i]+t*max(np.linalg.norm(b_-P_[i])*.36,1))*S
        cu.materials.append(MT[m]); ob=bpy.data.objects.new(n,cu); CW.objects.link(ob)
        for l in {p[3] for p in pts}:
            h=ob.modifiers.new('hook_'+l,'HOOK'); h.object=L[l]; h.vertex_indices_set([k for i,p in enumerate(pts) if p[3]==l for k in(3*i,3*i+1,3*i+2)]); h.matrix_inverse=L[l].matrix_world.inverted()
        ob['length_mm']=round(cu.splines[0].calc_length()*1000)
    def ribbon(n,pts,s0=None,s1=None,r=.6,gap=1.22,cols=('wwht','wred','wblk'),lr=False,flat=False,pins=(1,1)):
        """flat servo lead: one wire per colour, side by side. s0, s1: direction across the plug at each end"""
        cable(n,pts,r); c0=bpy.data.objects[n]; bp=c0.data.splines[0].bezier_points; P_=[]
        from mathutils.geometry import interpolate_bezier as ib
        K=[]
        for i in range(len(bp)-1): K.append(len(P_)); P_+=ib(bp[i].co,bp[i].handle_right,bp[i+1].handle_left,bp[i+1].co,24)[:-1]
        K.append(len(P_)); P_.append(bp[-1].co.copy()); P_=np.array(P_); Tn=np.gradient(P_,axis=0); Tn/=np.linalg.norm(Tn,axis=1)[:,None]+1e-12
        sd=np.array(s0 if s0 is not None else np.cross(Tn[0],(.3,.2,1)),float); SD=[]
        for t in Tn: sd=sd-t*sd.dot(t); sd/=np.linalg.norm(sd); SD.append(sd.copy())
        if s1 is not None:                          # spread the twist needed to meet the far plug over the whole length
            e=np.array(s1,float); e-=Tn[-1]*e.dot(Tn[-1]); e/=np.linalg.norm(e); a=math.atan2(Tn[-1].dot(np.cross(SD[-1],e)),SD[-1].dot(e)); a=(a+math.pi/2)%math.pi-math.pi/2
            SD=[(lambda c,s_:v*c+np.cross(t,v)*s_)(math.cos(a*i/(len(P_)-1)),math.sin(a*i/(len(P_)-1))) for i,(v,t) in enumerate(zip(SD,Tn))]
        if flat: SD=[(lambda v:v/np.linalg.norm(v))(np.array((0,1.,0))-t*t[1]) for t in Tn]      # lies flat over the board
        if lr and SD[-1][1]<0: SD=[-v for v in SD]      # at the board, data is on the left, 12 V in the middle, ground on the right
        for k,m in enumerate(cols):
            o=c0 if k==len(cols)-1 else c0.copy()
            if k<len(cols)-1: o.data=c0.data.copy(); o.name=f'{n}_{m}'; CW.objects.link(o)
            for i,q in enumerate(o.data.splines[0].bezier_points):
                g_=2.5 if (i==0 and pins[0]) or (i==len(K)-1 and pins[1]) else gap; d=mathutils.Vector(SD[K[i]]*g_*(k-(len(cols)-1)/2)*S)      # every wire enters its own hole, 2.5 mm apart
                for at in('co','handle_left','handle_right'): setattr(q,at,getattr(q,at)+d)
            o.data.materials[0]=MT[m]
    def port(n,sd,out=0): T,l=B.SV[n]; q=T@np.array([-1.55,5.2*sd,-20-out,1]); return (*q[:3],l)
    for n,(T,l) in B.SV.items():
        for sd in(1,-1): mk(f'plug_{n}_{sd}',tf(box(-4.2,1.1,5.2*sd-3.9,5.2*sd+3.9,-22.5,-17.8),T),l,'cream' if real else 'black',CW); real and mk(f'plug_{n}_{sd}_holes',tf(U(*[box(-2.4,-.7,5.2*sd+o_-.65,5.2*sd+o_+.65,-22.54,-22.44) for o_ in(-2.5,0,2.5)]),T),l,'dk',CW)
    b='base'; zt=B.zt
    if real:
        X0=RP.FX+RP.PH; ey=(0,1,0); side=lambda n:B.SV[n][0][:3,1]; so=RP.SOCK
        def sock(k,out=0): u,v=so[k]; return (X0-.6+out,u,v,b)
        for s,g in(('L',1),('R',-1)):
            f=lambda y:g*y; w=port('wheel_'+s,1); y=YS; ya=YA; fa='forearm_'+s; ua='upperarm_'+s; sh='shoulder_'+s; ze_,zh_=B.ze,B.ze-77.2; yy=lambda z:YS+(31-YS)/130*(z-62)
            k=(0,1) if g>0 else (0,0); u=so[k][0]
            ribbon('cable_wheel_'+s,[w,(w[0],f(y-23.2),w[2]+4,b),(-33,f(y-21.8),49,b),(-28.6,f(y-16),55.5,b),(-28.6,f(y-4),56,b),(-28.4,f(y-.5),63,b),(-23,f(yy(84)),84,b),(-12,f(yy(104)),104,b),(-5.6,f(yy(122)),122,b),(-4.6,f(yy(150)),150,b),(-1.5,f(39.5),176,b),(-1,f(40.2),192,b),(-1,f(41),206,b),(-1,f(40.6),222,b),(1,f(33),231,b),(1,f(14),233.5,b),(1.6,f(9.5),238.5,b),*([(8,-1,240.8,b),(19.4,u+g*1,243.4,b),(21.6,u,248,b)] if g>0 else [(8,-9,242.4,b),(18.4,-16.5,245.2,b),(21.2,-24.5,249.4,b)]),sock(k,2.2),sock(k)],side('wheel_'+s),ey,lr=True)
            k=(1,2) if g>0 else (1,0); pts=[port('shoulder_pitch_'+s,1),port('shoulder_pitch_'+s,1,2.4)]
            ribbon('cable_shoulder_bus_'+s,pts+([(12,8,286,b),(20,-7,284.5,b),(22,so[k][0]+.4,279.5,b)] if g>0 else [(12,-19,289,b),(20,-27,283.5,b),(22,so[k][0]+.6,279.5,b)])+[sock(k,2.2),sock(k)],side('shoulder_pitch_'+s),ey,lr=True)
            ribbon('cable_shoulder_roll_'+s,[port('shoulder_pitch_'+s,-1),port('shoulder_pitch_'+s,-1,1.5),(-19,f(28),303,b),(-21,f(45),299,b),(-21,f(57),299,b),(-26,f(67),299,b),(-28,f(74),300,sh),port('shoulder_roll_'+s,-g,2.5),port('shoulder_roll_'+s,-g)],side('shoulder_pitch_'+s),side('shoulder_roll_'+s))
            ribbon('cable_elbow_'+s,[port('shoulder_roll_'+s,g),port('shoulder_roll_'+s,g,4),(-28.5,f(ya+2),291,sh),(-28,f(ya-6),278,ua),(-24.5,f(ya-17),263,ua),(-17,f(ya-24.5),250,ua),port('elbow_'+s,-1,3.5),port('elbow_'+s,-1)],side('shoulder_roll_'+s),side('elbow_'+s))
            ribbon('cable_hand_'+s,[port('elbow_'+s,1),port('elbow_'+s,1,3),(-12,f(ya-24),ze_+9,ua),(-17,f(ya-22),ze_-6,fa),(-13,f(ya-13),ze_-18.6,fa),(-4,f(ya-3),ze_-20.8,fa),(0,f(ya),ze_-30,fa),(0,f(ya),zh_+34.5,fa)],side('elbow_'+s),(1,0,0))
            ribbon('cable_grip_'+s,[(0,f(ya),zh_+22.5,fa),(2,f(ya),zh_+8,fa),(2,f(ya),zh_-2,fa),(2,f(ya),zh_-8.3,fa)],(1,0,0),(1,0,0),r=.5,gap=1.05,pins=(0,0))
        ribbon('cable_neck_bus',[port('neck_pan',1),port('neck_pan',1,3),(6,-8,292,b),(15,-15,287,b),(21.5,-20.4,280,b),sock((1,1),2.2),sock((1,1))],side('neck_pan'),ey,lr=True)
        ribbon('cable_neck_tilt',[port('neck_pan',-1),port('neck_pan',-1,2),(-14,-15,303,b),(-13,-18.4,325,b),(-12,-18.7,341,b),(-7.5,-6,349,b),(-6.6,0,zt-31,'neck'),(-8,-8,zt-17,'neck'),(-6,-25,zt-6,'head'),(-2,-28,zt+6,'head'),port('neck_tilt',1,3),port('neck_tilt',1)],side('neck_pan'),side('neck_tilt'))
        ua_,va_=21.76,273.8+RP.DZ
        ribbon('data_adapter',[sock((0,2)),sock((0,2),2.0),(22.4,-6,257.5,b),(23,6,266,b),(22.4,18,273,b),(X0+1.6,ua_,va_,b),(X0-.6,ua_,va_,b)],ey,ey,lr=True,flat=True)
        def fan(n,ends,cols,mid,r=.5,gap=(0,0,1.2)):      # single wires that share a path but end on their own pads
            for i,(m,(p,q)) in enumerate(zip(cols,ends)): cable(f'{n}_{m}',[(*p,b)]+[(*(np.array(c)+np.array(gap)*(i-(len(cols)-1)/2)),b) for c in mid]+[(*q,b)],r,m)
        x0u=RP.FX+16.4; D=lambda k:253.9+2.54*k      # ESP32 pads, counted from the bottom: D7 D8 D9 D10 3V3 GND 5V
        w_=lambda n,m,P,r=.5: cable(f'{n}_{m}',[(*p,b) for p in P],r,m); xp=-6.1      # xp: solder pads of the ESP32
        for m,y,mid,end in(('wyel',29.45,30.3,[(-8.4,11.9,281),(-9,9.5,274),(-8.6,9,264),(-8.6,9.4,258.6),(xp,13.5,D(1))]),('wwht',32.35,31.5,[(-8.4,13.2,281),(-9,10.7,274),(-8.6,10.2,264),(-8.5,10.2,256.6),(xp,13.5,D(0))]),('wblk',35.25,32.7,[(-8.4,14.5,281),(-9,11.9,274),(-8.6,11.6,268.6),(xp,13.5,D(5)-.3)])):
            w_('uart_link',m,[(x0u-.2,y,275.2),(24.6,y,275.3),(26,32.35+(y-32.35)*.8,277.5),(21,mid,284.5),(6,mid-4.5,287),(-5,mid-13,285.6)]+end)
        for k,(m,yp,zp) in enumerate((('wwht',-29.3,D(2)),('wyel',-26.7,D(3)),('wred',-19.1,D(4)),('wblk',-24.2,D(5)))):      # SDA, SCL, 3.3 V, ground
            d=k*1.15; w_('imu_i2c',m,[(-6.6,yp,252.3),(-8.6,yp+2.2,250.6-(3-k)*.5),(-9.4,-12,247.4+d),(-9.6,-4,249.2+d),(-10.6,2.2,zp-5.5+k*.4),(-11,6.8,zp-.6),(-9.8,11,zp+.3),(xp,13.5,zp)],.45)
        # regulator pins, seen from its parts side: SHDN 39.5 (empty), VIN 37.0, GND 34.4 (both black wires), VOUT 31.9
        w_('buck_out','wblk',[(-6.1,34.15,253.8),(-8.6,33.2,250.4),(-9,29,247.9),(-9,20,246.2),(-9.2,11,246.6),(-9.4,6.6,250),(-9.6,6,258),(-9.8,7,264.6),(-9.4,10.6,266.9),(xp,13.3,D(5)+.3)])
        w_('buck_out','wred',[(-6.1,31.9,253.9),(-8.8,31,250.6),(-9.4,27.6,249.6),(-9.6,21.5,249.6),(-9.6,14,249.4),(-9.6,8.2,250),(-9.6,4.6,254),(-9.6,4.4,262),(-9.6,6,268.6),(-9,10.4,270),(xp,13.4,D(6))])
        w_('buck_in','wred',[(7.4,-3.2,266),(9.6,-2.6,270),(9,-1.8,279),(3,3.4,285.6),(-5,21.4,285.6),(-8.6,38.6,277),(-9.6,41.7,264),(-9.4,40.9,254),(-8.8,38.6,250.9),(-6.1,37,253.8)])
        w_('buck_in','wblk',[(7.4,-3.2,260.9),(9.6,-1.4,270),(9,-.6,279),(3,4.6,285.6),(-5,22.6,285.6),(-9,40,277),(-10,43,263),(-9.9,42.2,252.6),(-9.4,38.2,248.9),(-8.4,35.4,250.6),(-6.1,34.75,253.8)])
        mk('power_diode',cyl((-9.6,17.9,249.6),'y',1.15,7.2,seg=32),b,'black',CW); mk('power_diode_band',cyl((-9.6,18.7,249.6),'y',1.21,1,seg=32),b,'label',CW)      # 1N5817 in heat-shrink on the red VOUT wire only, stripe towards the ESP32
        zb=RP.BZ1+.4; xx,xy=RP.XT
        ribbon('balance_lead',[(12,36.8,213,b),(15.5,41,217,b),(18.4,37.5,222.2,b),(17.6,28,224.4,b),(17.2,0,224.4,b),(16.8,-22,224.4,b),(12,-30.4,224.6,b),(3,-32.4,225.4,b),(-1,-29.8,226.2,b),(-1,-26.8,226.3,b)],(1,0,0),(1,0,0),r=.5,gap=1.05,cols=('wblk','wwht','wyel','wred'),pins=(0,0))
        for i,c in enumerate(('wred','wblk')):
            q=3.6 if i else -3.6
            cable('power_battery_'+c,[(-5+i*4,36.8,214.5,b),(-5+i*4,41.8,219.5,b),(-5+i*3.6,37.4,228,b),(xx+q*1.0,29.5,228.2,b),(xx+q,xy+15.6,zb+4,b)],1.6,c)
            cable('power_xt60_'+c,[(xx+q,xy-14.6,zb+4,b),(xx+q,xy-19,zb+4.6,b),(xx+q*.6-1,-12.2,234,b),(-6-i*3,-9,243,b),(-14+i*1.5,-6.5+(0 if i else 12.6),250,b)][:4]+([(-15.4,5,254,b),(-17.6,5,261,b)] if i==0 else [(-9,-12.6,246.5,b),(-4.5,-42.8,249.5,b),(3,-42,253,b),(6.9,-39.5,259.5,b),(6.95,-35.7,260.9,b)]),1.25,c)
        cable('power_switch',[(-17.6,-5,261,b),(-13.6,-8,266,b),(-13.4,-8.6,276,b),(-9.6,-7.4,281,b),(-7,-8.6,281.4,b)],1.25,'wblk')
        cable('power_fuse',[(-7,-40.6,281.4,b),(-6,-43.6,279,b),(1.5,-43.4,270,b),(6.4,-39.6,266.6,b),(6.95,-35.7,266,b)],1.25,'wblk')
    if not real:
        for s,g in(('L',1),('R',-1)):
            f=lambda y:g*y; w=port('wheel_'+s,1); y=YS
            cable('cable_wheel_'+s,[w,(w[0],f(24.5),w[2]+3,b),(-31,f(33),53,b),(-28.4,f(y),62,b),(-26,f(y-1),82,b),(-15,f(y-5),106,b),(-6,f(y-9),150,b),(-1,f(y-7),190,b),(-1,f(41),206,b),(-1,f(39),226,b),(-3,f(12),236,b),(6,f(8),241.5,b),(8,-29+(0 if g<0 else 11),246,b)])
            if name.startswith('monolith'):
                C_=bpy.data.objects['cable_wheel_'+s]; bpy.data.objects.remove(C_); yy=lambda z:YS+(31-YS)/130*(z-62)
                cable('cable_wheel_'+s,[w,(w[0],f(y-23.2),w[2]+4,b),(-33,f(y-21.8),49,b),(-28.6,f(y-16),54.9,b),(-28.6,f(y-4),55.6,b),(-28.4,f(y-.5),63,b),(-24,f(yy(84)),84,b),(-17,f(yy(108)),108,b),(-6,f(yy(150)),150,b),(-1.5,f(39.5),176,b),(-1,f(40.2),192,b),(-1,f(41),206,b),(-1,f(39.6),226,b),(-3,f(12),236,b),(6,f(8),241.5,b),(8,-29+(0 if g<0 else 11),246,b)])
            cable('cable_shoulder_bus_'+s,[port('shoulder_pitch_'+s,1),port('shoulder_pitch_'+s,1,2.2),(10,f(17.5),300,b),(9,-20+f(6),285,b),(7.6,-29 if g<0 else -18,273,b)])
            cable('cable_shoulder_roll_'+s,[port('shoulder_pitch_'+s,-1),port('shoulder_pitch_'+s,-1,1.5),(-19,f(28),303,b),(-21,f(45),299,b),(-21,f(57),299,b),(-26,f(67),299,b),(-28,f(74),300,'shoulder_'+s),port('shoulder_roll_'+s,-g,2.5),port('shoulder_roll_'+s,-g)])
            ya=YA; cable('cable_elbow_'+s,[port('shoulder_roll_'+s,g),port('shoulder_roll_'+s,g,4),(-28.5,f(ya+2),291,'shoulder_'+s),(-28,f(ya-6),278,'upperarm_'+s),(-24.5,f(ya-17),263,'upperarm_'+s),(-17,f(ya-24.5),250,'upperarm_'+s),port('elbow_'+s,-1,3.5),port('elbow_'+s,-1)])
            ze_,zh_=B.ze,B.ze-77.2; fa='forearm_'+s; ua='upperarm_'+s
            if name.startswith('monolith'): cable('cable_hand_'+s,[port('elbow_'+s,1),port('elbow_'+s,1,3),(-12,f(ya-24),ze_+9,ua),(-17,f(ya-22),ze_-6,fa),(-13,f(ya-13),ze_-18.6,fa),(-4,f(ya-3),ze_-20.8,fa),(0,f(ya),ze_-30,fa),(0,f(ya),zh_+34.5,fa)])
            else: cable('cable_hand_'+s,[port('elbow_'+s,1),port('elbow_'+s,1,3),(-13,f(ya-22.5),ze_+8,ua),(-16,f(ya-22),ze_-9,fa),(-9,f(ya-20.5),ze_-26,fa),(0,f(ya-14),ze_-34,fa),(0,f(ya-3),ze_-37,fa),(0,f(ya),zh_+34.5,fa)])
            cable('cable_grip_'+s,[(0,f(ya),zh_+22.5,fa),(2,f(ya),zh_+8,fa),(2,f(ya),zh_-2,fa),(2,f(ya),zh_-8.3,fa)])
        cable('cable_neck_bus',[port('neck_pan',1),port('neck_pan',1,3),(4,-3,290,b),(8,-5,281,b),(7.6,-7,273,b)])
        cable('cable_neck_tilt',[port('neck_pan',-1),port('neck_pan',-1,2),(-14,-15,303,b),(-13,-18.4,325,b),(-12,-18.5,341,b),(-7.5,-6,349,b),(-6.6,0,zt-31,'neck'),(-8,-8,zt-17,'neck'),(-6,-25,zt-6,'head'),(-2,-28,zt+6,'head'),port('neck_tilt',1,3),port('neck_tilt',1)])
        for i,(c,dy) in enumerate((('wire_red',0),('cable',3.4))):
            cable(f'power_battery_{i}',[(8,36.5-dy,HIP+31,b),(6,38.5,HIP+36-dy*.3,b),(-6,26,236+dy*.4,b),(-12,10,238+dy*.4,b),(-17,6,247+dy,b),(-18,4,258+dy,b)],1.5,c)
            cable(f'power_switch_{i}',[(-18,-5,258+dy,b),(-14,-10,262+dy,b),(-13,-14,268+dy*.6,b),(-13,-17,274+dy*.4,b)],1.5,c); cable(f'power_split_{i}',[(-13,-39.5,274+dy*.4,b),(-9,-42.4,270+dy*.4,b),(1,-42.6,266+dy,b),(6.5,-36,263+dy*.8,b)],1.5,c)
        cable('data_adapter',[(12,18,266.6,b),(17,10,268.6,b),(16,-4,268.6,b),(12,-10,270,b)],1.0); cable('uart_link',[(10,11,249.6,b),(13,2,241.5,b),(3,-1,240.4,b),(-7,-1,241,b),(-9,1,248,b)],.9,'wire_red'); cable('imu_i2c',[(-9,-3,261.6,b),(-14,-10,266,b),(-11,-20,265,b),(-7.5,-26,260,b)],.8)
    return B,L,pose,MT,dict(CP=CP,CC=CC,CW=CW,CS=CS,CL=CL,RB=RB)
xt0=.03
import studio as st
def light(w,h,samples,bg=(.36,.37,.39)):
    st.setup(w,h,samples,bg=bg); sc=bpy.context.scene; sc.view_settings.exposure=.25; S=bpy.data.collections['STUDIO']
    for o in list(S.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    def strip(loc,tgt,sx,sy,e,c=(1,1,1)):
        l=bpy.data.lights.new('softbox','AREA'); l.shape='RECTANGLE'; l.size,l.size_y=sx,sy; l.energy=e; l.color=c; o=bpy.data.objects.new('softbox',l); S.objects.link(o); o.location=loc; o.rotation_euler=(mathutils.Vector(tgt)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
    strip((.5,1.3,.8),(0,0,.25),.35,1.4,17,(1,.97,.93)); strip((.6,-1.4,.7),(0,0,.25),.3,1.4,11,(.92,.96,1)); strip((-.9,.5,1.2),(0,0,.3),1.0,.4,20); strip((.3,0,1.8),(0,0,.2),.9,.9,13)
