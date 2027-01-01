import bpy,math,mathutils,numpy as np
def setup(w=1200,h=1500,samples=48,bg=(.80,.79,.765)):
    sc=bpy.context.scene; r=sc.render; r.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=samples; sc.cycles.use_denoising=True; sc.cycles.denoiser='OPENIMAGEDENOISE'
    sc.cycles.max_bounces=6; r.resolution_x,r.resolution_y=w,h; r.threads_mode='AUTO'; r.use_persistent_data=True
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=0.15
    st=bpy.data.collections.new('STUDIO'); sc.collection.children.link(st)
    wo=bpy.data.worlds.new('W'); sc.world=wo; wo.use_nodes=True; wo.node_tree.nodes['Background'].inputs[0].default_value=(.75,.8,.9,1); wo.node_tree.nodes['Background'].inputs[1].default_value=.28
    # seamless cyclorama
    pr=[(-3,0),(1.1,0)]+[(1.1+.6*math.sin(a),.6-.6*math.cos(a)) for a in np.linspace(0,math.pi/2,16)]+[(1.7,4)]
    v=[];f=[]
    for (d,z) in pr: v+=[(-d,-6,z),(-d,6,z)]
    for i in range(len(pr)-1): f.append((2*i,2*i+1,2*i+3,2*i+2))
    me=bpy.data.meshes.new('cyc'); me.from_pydata(v,[],f); me.shade_smooth(); o=bpy.data.objects.new('cyc',me); st.objects.link(o)
    m=bpy.data.materials.new('cyc'); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*bg,1); b.inputs['Roughness'].default_value=.75; me.materials.append(m)
    def area(n,loc,tgt,size,e,c=(1,1,1)):
        l=bpy.data.lights.new(n,'AREA'); l.size=size; l.energy=e; l.color=c; o=bpy.data.objects.new(n,l); st.objects.link(o); o.location=loc
        o.rotation_euler=(mathutils.Vector(tgt)-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler()
    area('key',(1.1,1.2,1.35),(0,0,.2),.7,26,(1,.955,.9)); area('fill',(1.3,-1.4,.7),(0,0,.2),1.2,7,(.9,.95,1)); area('rim',(-1.0,-.8,1.1),(0,0,.25),.5,22)
    c=bpy.data.cameras.new('cam'); o=bpy.data.objects.new('cam',c); st.objects.link(o); sc.camera=o; return st
def cam(az,el,dist,tgt=(0,0,.2),lens=70,ortho=None,fstop=None):
    o=bpy.data.objects['cam']; a,e=math.radians(az),math.radians(el); t=mathutils.Vector(tgt)
    o.location=t+mathutils.Vector((math.cos(e)*math.cos(a),math.cos(e)*math.sin(a),math.sin(e)))*dist
    o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); o.data.lens=lens; o.data.clip_start=.01
    o.data.type='ORTHO' if ortho else 'PERSP'
    if ortho: o.data.ortho_scale=ortho
    if fstop: o.data.dof.use_dof=True; o.data.dof.focus_distance=dist-.05; o.data.dof.aperture_fstop=fstop
def shot(fn): bpy.context.scene.render.filepath=fn; bpy.ops.render.render(write_still=True)
