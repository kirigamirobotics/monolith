"""Pulled-apart and assembled view of the left rear wheel, with labels"""
import os; HERE=os.path.dirname(os.path.abspath(__file__))
from build2 import *
from bpy_extras.object_utils import world_to_camera_view as wcv
import json
mode,q=sys.argv[-2],float(sys.argv[-1]); B,L,pose,MT,C=make('monolith'); W_,H_=(1700,900) if mode=='open' else (1100,900); light(W_,H_,int(40*q)); sc=bpy.context.scene; sc.render.resolution_percentage=int(100*min(q,1))
keep={'foot_tray_L':0,'foot_deck_L':0,'servo_wheel_L':0,'horn_wheel_L':0,'heel_roller_L':0,'omni_core_L':0,'omni_rollers_L':0,'omni_axle_L':0,'wheel_disc_L':60,'tyre_L':178,'wheel_cap_L':248,'wheel_ring_L':248}
bpy.context.view_layer.update()
for c in('CP','CC','CW','CS','CL'):
    for o in C[c].objects:
        n=o.name; d=keep.get(n)
        if n.startswith('screw_'):
            w=o.parent.name; bb=[o.matrix_world@mathutils.Vector(v) for v in o.bound_box]; z=sum(v.z for v in bb)/8
            d=(122 if w=='wheel_L' else 0 if w=='base' and z<.05 and bb[0].y>0 else None)
        if d is None: o.hide_render=True; continue
        if mode=='open' and d: o.matrix_world=mathutils.Matrix.Translation((0,d/1000,0))@o.matrix_world
y=YW
if mode=='open':
    # full-length shanks, so the screws read as screws
    for x_,y_ in HX:
        p=B.SV['wheel_L'][0]@np.array([x_,y_,0,1]); me=bpy.data.meshes.new('shank'); t=tm(cyl((p[0],y+1.9+122-6,p[2]),'y',1.45,6)); me.from_pydata((t.vertices/1000).tolist(),[],t.faces.tolist()); me.materials.append(MT['steel_black']); o=bpy.data.objects.new('shank',me); C['CS'].objects.link(o)
    st.cam(40,14,1.25,(-.012,.17,.037),lens=100)
else: st.cam(47,14,.8,(-.02,.06,.034),lens=112)
bpy.context.view_layer.update(); cam=sc.camera; pr=lambda x,yy,z:[round(v,4) for v in wcv(sc,cam,mathutils.Vector((x/1000,yy/1000,z/1000)))[:2]]
json.dump(dict(axis=[pr(AX,YS+22,R),pr(AX,y+258,R)],foot=pr(-2,YS+8,48),motor=pr(AX+22,YS+18,R),plate=pr(AX,YS+21,R+8),disc=pr(AX,y+60+6,R+33),screws=pr(AX,y+122,R+6),tyre=pr(AX,y+178+7,R+39),cover=pr(AX,y+248+10,R+24)),open('wheel.json','w')) if mode=='open' else None
st.shot(HERE+f'/out/wheel_{mode}.png')
