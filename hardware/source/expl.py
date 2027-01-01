import os; HERE=os.path.dirname(os.path.abspath(__file__))
from build2 import *
name=sys.argv[-2]; q=float(sys.argv[-1]); B,L,pose,MT,C=make(name); light(1000,1300,int(36*q)); sc=bpy.context.scene; sc.render.resolution_percentage=100 if q>=1 else 60
for o in list(C['CW'].objects)+list(C['CS'].objects): o.hide_render=True
hz=.17
def mv(o,d): o.matrix_world=mathutils.Matrix.Translation([x/1000 for x in d])@o.matrix_world
R=[('chest_line',(150,0,60)),('chest',(110,0,60)),('chest_inlay',(150,0,60)),('electronics_tray',(48,0,60)),('adapter',(48,0,60)),('splitter',(48,0,60)),('xiao',(48,0,60)),('imu',(48,0,60)),('buck',(48,0,60)),('battery_door',(-90,0,0)),('battery',(105,0,-30)),('fuse_holder',(-30,0,60)),('power_switch',(-75,0,60)),('hips',(0,0,.01)),('brand_front',(0,0,.01)),('belt',(0,0,28)),('torso',(-30,0,60)),('brand_back',(-30,0,60)),('head_front',(95,0,170)),('phone_bezel',(190,0,170)),('phone',(150,0,170)),('phone_insert',(120,0,170)),('phone_tray',(55,0,170)),('head_back',(-60,0,170))]
lab={'xiao':(48,0,60),'imu':(48,0,60),'buck':(48,0,60)}
bpy.context.view_layer.update()
for c in('CP','CC','CL'):
    for o in C[c].objects:
        n=o.name.split('.')[0]; b=n.replace('label_','').replace('horn_','').replace('servo_adapter','adapter').replace('servo_','').replace('power_splitter','splitter'); g=1 if b.endswith('_L') else -1; r=b[:-2] if b[-2:] in('_L','_R') else b; p=o.parent.name; d=None
        if r in('ear','ear_ring'): d=(0,g*45,170)
        elif r=='phone_glass' or r.startswith('phone_') and r not in('phone_bezel','phone_insert','phone_tray'): d=(150,0,170)
        elif r=='neck_tilt': d=(0,0,145)
        elif p=='neck': d=(0,0,110)
        elif r=='neck_pan': d=(0,0,75)
        elif r=='shoulder_pitch': d=(0,g*18,60)
        elif p.startswith('shoulder'): d=(0,g*62,60)
        elif r.startswith('shoulder_cap'): d=(0,g*90,25) 
        elif r=='shoulder_roll': d=(0,g*70,48)
        elif r=='upper_arm' or p.startswith('upperarm'): d=(0,g*90,25)
        elif r=='elbow' : d=(0,g*90,-2)
        elif r in('palm','thumb_pad'): d=(0,g*90,-62)
        elif r in('fingers','finger_pads'): d=(0,g*90,-88)
        elif r in('grip',): d=(0,g*118,-62)
        elif r=='reg6v': d=(0,g*90,-42)
        elif p.startswith('forearm'): d=(0,g*90,-25)
        elif r in('tyre',): d=(0,g*75,-95)
        elif p.startswith('wheel'): d=(0,g*(55 if r=='wheel_disc' else 100),-95)
        elif r=='wheel': d=(0,g*22,-95)
        elif r in('foot_lower','heel_roller') : d=(0,0,-110)
        elif r=='omni_axle': d=(0,g*45,-110)
        elif p.startswith('omni'): d=(40,0,-128)
        elif r=='foot_upper': d=(0,0,-70)
        elif r=='ankle': d=(0,0,-52)
        elif r in('leg','knee_band'): d=(0,0,-30)
        else:
            if p=='head': d=(0,0,170)
            T_={'battery_xt60':(105,0,-30),'battery_balance':(105,0,-30),'chassis':(0,0,60),'chest_plate':(80,0,60),'brand_chest':(80,0,60),'back_plate':(-70,0,60),'shoulder_frame':(0,g*32,60),'hip_plate':(70,0,0),'leg_core':(0,0,-30),'leg_plate_out':(0,g*28,-30),'leg_plate_in':(0,-g*16,-30),'foot_deck':(0,0,-62),'foot_tray':(0,0,-112),'tilt_cradle':(-28,0,170),'head_plate':(25,0,170),'phone_jaw':(25,g*38,170),'jaw_pad':(45,g*38,170),'jaw_knob':(-20,g*38,170),'back_pad':(48,0,170),'rest_pad':(48,0,170)}
            for k,v in list(lab.items())+R:
                if b.startswith(k): d=v; break
            d=T_.get(r) or d or ((48,0,60) if o.matrix_world is None else (0,0,0))
            if d==(0,0,0): print('unmoved',n,p)
        mv(o,d)
S=bpy.data.objects['cyc']; S.location.z-=.17; st.cam(38,12,3.6,(.03,0,.29),lens=(150 if name=='visor' else 138)); st.shot(HERE+f'/out/{name}_exploded.png')
