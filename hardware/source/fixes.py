"""Pulled-apart close-ups of the four places changed by the fit check: hand, joint cap, heel roller, battery bay"""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
from build2 import *
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
mode,q=sys.argv[-2],float(sys.argv[-1]); B,L,pose,MT,C=make('monolith'); W_,H_=1200,900; light(W_,H_,int(40*q)); sc=bpy.context.scene; sc.render.resolution_percentage=int(100*min(q,1))
pose({}); V=mathutils.Vector; Tr=mathutils.Matrix.Translation; Rz=lambda a:mathutils.Matrix.Rotation(math.radians(a),4,'Z')
if mode=='heel': L['base'].rotation_euler=(math.pi,0,0); L['base'].location=(0,0,.046)
bpy.context.view_layer.update()
x,y0,y1,za=B.grip; ya,ze,zr=YA,B.ze,B.zr; ys=YS
def ctr(o): bb=[o.matrix_world@V(v) for v in o.bound_box]; return sum(bb,V())/8
def rule(o):
    n=o.name.split('.')[0]; p=o.parent.name if o.parent else ''; c=ctr(o)*1000
    if n.startswith(('cable','label_','balance_lead','power_','data','uart','imu_i2c','plug')): return None
    if mode=='hand':
        if n in('palm_L','thumb_pad_L','servo_grip_L','forearm_bracket_L','forearm_core_L'): return (0,0,0)
        if n in('fingers_L','finger_pads_L'): return (0,0,-40)
        if n=='finger_hub_L': return (0,30,0)
        if n.startswith('screw') and p=='fingers_L': return (0,56,0)
        if n.startswith('screw') and p=='forearm_L' and c.z<160: return (0,0,0)
    if mode=='cap':
        if n=='elbow_cap_out_L': return ((6,40,0),125)
        if p in('forearm_L','upperarm_L','fingers_L'): return (0,0,0)
    if mode=='heel':
        if n=='heel_roller_L': return (0,0,26)
        if n=='heel_pin_L': return (0,40,0)
        if n in('foot_tray_L','foot_deck_L','omni_core_L','omni_rollers_L','omni_axle_L','servo_wheel_L','wheel_disc_L','tyre_L','wheel_cap_L','wheel_ring_L','horn_wheel_L'): return (0,0,0)
    if mode=='batt':
        if n in('battery','battery_foam','sticker_battery'): return (-78,0,0)
        if n=='battery_door': return ((-165,0,0),140)
        if n=='hips': return (0,0,0)
    return None
for c in('CP','CC','CW','CS','CL'):
    for o in C[c].objects:
        d=rule(o)
        if d is None: o.hide_render=True; continue
        if len(d)==2: (d,a),cc=d,ctr(o); o.matrix_world=Tr(cc+V(d)/1000)@Rz(a)@Tr(-cc)@o.matrix_world
        elif any(d): o.matrix_world=Tr(V(d)/1000)@o.matrix_world
P={}
if mode=='hand': st.cam(58,12,.4,(.002,(y1+18)/1000,(za-18)/1000),lens=100); P=dict(motor=(x,y1+3,za),fingers=(x,y1+3,za-40+4),hub=(x,y1+30+5,za-3),screws=(x,y1+56+7,za-6))
if mode=='cap': st.cam(38,8,.46,(0,(ya+24)/1000,(ze+6)/1000),lens=100); P=dict(cap=(6,ya+62,ze),hole=(0,ya+22,ze),on=(22,ya,zr))
if mode=='heel': st.cam(116,24,.44,(-.088,(-ys+14)/1000,.036),lens=100); P=dict(roller=(-96,-ys,46-11+26+8),pin=(-96,-ys+13+40,46-11),hole=(-96,-ys+26,46-11))
if mode=='batt': st.cam(152,30,.85,(-.07,0,.2),lens=100); P=dict(batt=(-90,0,223),door=(-178,0,212),bay=(-10,-30,196))
bpy.context.view_layer.update(); cam=sc.camera
json.dump({k:[round(v,4) for v in wcv(sc,cam,V(p)/1000)[:2]] for k,p in P.items()},open(f'fix_{mode}.json','w'))
st.shot(HERE+f'/out/fix_{mode}.png')
