import os; HERE=os.path.dirname(os.path.abspath(__file__))
from build2 import *
name,which,q=sys.argv[-3],sys.argv[-2],float(sys.argv[-1])
B,L,pose,MT,C=make(name); h=B.H/1000; N=lambda a:max(4,int(a*q)); sc=bpy.context.scene; out=HERE+'/out/'; import os; os.makedirs(out,exist_ok=True)
rot=lambda a:setattr(L['base'],'rotation_euler',(0,0,math.radians(a)))
hide=lambda f:[setattr(o,'hide_render',True) for c in('CP','CC','CW','CS','CL') for o in C[c].objects if f(o.name)]
light(900,1200,N(36)); sc.render.resolution_percentage=100 if q>=1 else 60
if name.startswith('monolith'): hide(lambda n:n.startswith(('label_wheel','label_shoulder','label_elbow','label_neck')))
nat=dict(shoulder_pitch_L=7,shoulder_roll_L=7,elbow_L=17,shoulder_pitch_R=-5,shoulder_roll_R=7,elbow_R=22,grip_L=14,grip_R=18)
if name in('solid','armor'): hide(lambda n:n.startswith(('cable','power_batt','power_sw','power_sp','data','uart','imu_i2c','plug','label_wheel','label_shoulder','label_elbow','label_neck')))
for w in which.split(','):
    if w=='blend': pose(dict(grip_L=12,grip_R=12)); st.cam(32,6,2.35,(0,0,h/2),lens=118); bpy.ops.wm.save_as_mainfile(filepath=out+f'{name}.blend',compress=True)
    if w=='hero': pose(nat|dict(neck_pan=6)); st.cam(32,6,2.35,(0,0,h/2),lens=(168 if name=="visor" else 143)); st.shot(out+f'{name}_hero.png')
    if w=='back': pose(nat); rot(-125); st.cam(20,8,2.35,(0,0,h/2),lens=(168 if name=="visor" else 143)); st.shot(out+f'{name}_back.png'); rot(0)
    if w=='head': pose(nat); rot(-150); st.cam(12,10,1.1,(0,0,h*.8),lens=100); st.shot(out+f'{name}_head.png'); rot(0)
    if w=='size': pose({}); st.cam(24,5,1.25,(0,0,.425),lens=135); st.shot(out+f'{name}_size.png')
    if w=='sizeb': pose({}); rot(-150); st.cam(12,6,1.25,(0,0,.425),lens=135); st.shot(out+f'{name}_sizeb.png'); rot(0)
    if w=='front': pose(nat); st.cam(0,3,2.6,(0,0,h/2),lens=(182 if name=="visor" else 156)); st.shot(out+f'{name}_front.png')
    if w=='side': pose(nat); rot(-90); st.cam(0,3,2.6,(0,0,h/2),lens=(182 if name=="visor" else 156)); st.shot(out+f'{name}_side.png'); rot(0)
    if w=='inside':
        pose(dict(grip_L=12,grip_R=12)); hide(lambda n:n in('chest_plate','brand_chest','chassis','shoulder_frame_L','shoulder_frame_R','hip_plate','leg_plate_out_L','leg_plate_in_L','leg_core_L','foot_deck_L','foot_tray_L','chest','chest_inlay','chest_line','foot_upper_L','foot_lower_L','leg_L','ankle_L','knee_band_L','hips','brand_front','belt') or n.startswith('screw')); st.cam(24,8,1.9,(0,0,h/2),lens=100); st.shot(out+f'{name}_inside.png')
    if w=='insideback':
        pose(dict(grip_L=12,grip_R=12)); hide(lambda n:n in('chassis','back_plate','shoulder_frame_L','shoulder_frame_R','torso','brand_back','head_back','ear_L','ear_R','ear_ring_L','ear_ring_R','battery_door','hips','belt','power_switch') or n.startswith('screw')); rot(-160); st.cam(10,8,1.5,(0,0,h*.68),lens=110); st.shot(out+f'{name}_insideback.png'); rot(0)
    if w=='close': pose(nat); st.cam(25,5,1.0,(0,0,h*.62),lens=85); st.shot(out+f'{name}_close.png')
    if w=='detail':
        pose(dict(grip_L=12,grip_R=12)); hide(lambda n:n in('chest_plate','brand_chest','chassis','shoulder_frame_L','shoulder_frame_R','hip_plate','leg_plate_out_L','leg_plate_in_L','leg_core_L','foot_deck_L','foot_tray_L','chest','chest_inlay','chest_line','hips','brand_front','belt','battery_door') or n.startswith('screw')); st.cam(-3,9,.62,(0,0,.262),lens=100); st.shot(out+f'{name}_detail.png')
    if w=='detailback':
        pose(dict(grip_L=12,grip_R=12)); hide(lambda n:n in('chassis','back_plate','shoulder_frame_L','shoulder_frame_R','torso','brand_back','battery_door','hips','belt','power_switch') or n.startswith('screw')); rot(-172); st.cam(8,9,.62,(0,0,.255),lens=100); st.shot(out+f'{name}_detailback.png'); rot(0)
    if w=='hand':
        pose(nat|dict(shoulder_pitch_L=35,elbow_L=75,grip_L=20,shoulder_roll_L=4)); bpy.context.view_layer.update(); t=L['fingers_L'].matrix_world.translation; st.cam(48,14,.62,(t[0]+.004,t[1]-.006,t[2]+.006),lens=88); st.shot(out+f'{name}_hand.png')
