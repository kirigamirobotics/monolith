import os; HERE=os.path.dirname(os.path.abspath(__file__))
from build2 import *; import pickle,os
name,mode=sys.argv[-2:]; F=pickle.load(open(f'rec_{name}.pkl','rb')); B_,L,pose,MT,C=make(name); [setattr(o,'hide_render',True) for o in C['CL'].objects if not o.name.startswith('sticker')]; light(640,712,6); B=L['base']; B.rotation_mode='QUATERNION'; sc=bpy.context.scene; sc.render.fps=25; sc.cycles.max_bounces=4
for i,(q,j) in enumerate(F):
    B.location=q[:3]; B.rotation_quaternion=q[3:7]; B.keyframe_insert('location',frame=i+1); B.keyframe_insert('rotation_quaternion',frame=i+1); pose(j,frame=i+1)
sc.frame_start,sc.frame_end=1,len(F); h=B_.H/1000;
bpy.data.objects['cyc'].location.x-=.6
def camf(i):
    x=F[i-1][0][0]; st.cam(44,7,2.6,(-.03+.86*x,.0,h/2-.012),lens=150 if name=='visor' else 128)
if mode=='blend':
    c=bpy.data.objects['cam']
    for i in range(1,len(F)+1): camf(i); c.keyframe_insert('location',frame=i); c.keyframe_insert('rotation_euler',frame=i)
if mode=='blend': bpy.ops.wm.save_as_mainfile(filepath=HERE+f'/out/{name}_sim_animation.blend',compress=True)
else:
    a,b,s=map(int,mode.split(',')); os.makedirs(f'fr/{name}',exist_ok=True); d=os.path.abspath(f'fr/{name}')
    for i in range(a,b,s):
        if os.path.exists(f'{d}/{i:04d}.png'): continue
        sc.frame_set(i); camf(i); st.shot(f'{d}/{i:04d}.png')
