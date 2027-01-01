import os; HERE=os.path.dirname(os.path.abspath(__file__))
import sys
which,q=sys.argv[-2],float(sys.argv[-1])
from build2 import *
B,L,pose,MT,C=make('monolith'); light(1500,1050,int(40*q)); sc=bpy.context.scene; sc.render.resolution_percentage=int(100*min(q,1)); pose({})
keep=('electronics_tray','servo_adapter','power_splitter','xiao','buck','imu','fuse','battery','sticker_battery','cable','balance_','data_','uart','power_','plug_','servo_neck','servo_shoulder_pitch','horn_','sticker_','screw_')
for c in('CP','CC','CW','CS','CL'):
    for o in C[c].objects:
        n=o.name; hid=not n.startswith(keep) or n.startswith('battery_door') or 'chassis' in n
        if which=='chest': hid=n.startswith(('chest_plate','brand_chest')) or (n.startswith('screw') and (o.matrix_world@mathutils.Vector(o.bound_box[0])).x>.028 and .24<(o.matrix_world@mathutils.Vector(o.bound_box[0])).z<.34)
        if hid: o.hide_render=True
if which=='front': st.cam(12,12,.42,(0,0,.262),lens=80)
if which=='back': st.cam(168,18,.42,(0,0,.262),lens=80)
if which=='batt': st.cam(35,38,.42,(0,0,.225),lens=80)
if which=='chest':
    l=bpy.data.lights.new('in','AREA'); l.size=.12; l.energy=1.2; o=bpy.data.objects.new('in',l); sc.collection.objects.link(o); o.location=(.3,.02,.31); o.rotation_euler=(mathutils.Vector((0,0,.26))-o.location).to_track_quat('-Z','Y').to_euler(); st.cam(6,6,.5,(.02,0,.285),lens=95)
st.shot(HERE+f'/out/board_{which}.png')
