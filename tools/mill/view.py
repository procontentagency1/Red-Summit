import bpy, sys, math
from mathutils import Vector
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene
bpy.ops.import_scene.gltf(filepath=D+'mill.glb')
m=bpy.data.materials.new('b'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
out=nt.nodes.new('ShaderNodeOutputMaterial'); em=nt.nodes.new('ShaderNodeEmission'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'mill.jpg'); em.inputs[1].default_value=1.35
nt.links.new(t.outputs[0],em.inputs[0]); nt.links.new(em.outputs[0],out.inputs[0])
B=lambda p: Vector((p[0],-p[2],p[1]))
for o in sc.collection.objects:
    if o.type=='MESH':
        o.data.materials.clear(); o.data.materials.append(m)
        if o.name.startswith('wheel'): o.location=B((5.15,0.6,0))
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0.45,0.55,0.65,1)
def shot(name,pos,at):
    c=bpy.data.cameras.new(name); c.lens=34; o=bpy.data.objects.new(name,c); sc.collection.objects.link(o); o.location=B(pos); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(B(at)-B(pos)).to_track_quat('-Z','Y'); sc.camera=o
    sc.render.filepath=D+name; bpy.ops.render.render(write_still=True)
sc.render.engine='CYCLES'; sc.cycles.samples=12; sc.render.resolution_x=800; sc.render.resolution_y=520; sc.view_settings.view_transform='Standard'
shot('v1.png',(7,3.6,12.5),(0.5,2.2,0)); shot('v2.png',(-9,4.5,9),(0,2.4,0))
