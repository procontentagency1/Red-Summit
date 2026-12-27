import bpy, math
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=D+'village.glb')
m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
out=nt.nodes.new('ShaderNodeOutputMaterial'); e=nt.nodes.new('ShaderNodeEmission'); t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'village.jpg'); nt.links.new(t.outputs[0],e.inputs[0]); nt.links.new(e.outputs[0],out.inputs[0]); e.inputs[1].default_value=1.35
pos={'cabin':(-16,0,3.07),'house':(-6,0,-0.13),'garage':(5,0,0.15),'depot':(15,0,0.55),'tower':(23,0,-2.76),'fence':(-10,8,0),'lamp':(10,8,0)}
for o in bpy.context.scene.collection.objects:
    if o.type!='MESH': continue
    o.data.materials.clear(); o.data.materials.append(m)
    x,z,turn=pos[o.name]; o.location=(x,-z,0); o.rotation_mode='XYZ'; o.rotation_euler=(0,0,turn if o.name in ('house','garage','depot') else (turn-math.pi if o.name in('cabin','tower') else 0))
cam=bpy.data.cameras.new('c'); cam.lens=40; co=bpy.data.objects.new('c',cam); bpy.context.scene.collection.objects.link(co); bpy.context.scene.camera=co
from mathutils import Vector
p=Vector((12,-36,14)); co.location=p; co.rotation_euler=(Vector((2,0,2))-p).to_track_quat('-Z','Y').to_euler()
sc=bpy.context.scene; wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; wd.node_tree.nodes['Background'].inputs[0].default_value=(0.35,0.45,0.6,1)
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=8; sc.render.resolution_x=1500; sc.render.resolution_y=620; sc.view_settings.view_transform='Standard'
sc.render.filepath=D+'look.png'; bpy.ops.render.render(write_still=True)
