# two views of the car on red earth, to judge it by eye
import bpy, math, sys
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); sc=bpy.context.scene
w=bpy.data.objects['wheel']
for i,(x,y) in enumerate(((1.5,1.08),(1.5,-1.08),(-1.5,1.08),(-1.5,-1.08))):
    o=w if i==0 else w.copy()
    if i: sc.collection.objects.link(o)
    o.location=(x,y,0.6); o.rotation_euler=(0,0,0 if y>0 else math.pi)
bpy.ops.mesh.primitive_plane_add(size=60,location=(0,0,-0.01))
gm=bpy.data.materials.new('g'); gm.use_nodes=True; p=gm.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=(0.22,0.075,0.035,1); p.inputs['Roughness'].default_value=0.95
bpy.context.object.data.materials.append(gm)
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree
e=nt.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(sys.argv[3]); nt.links.new(e.outputs[0],nt.nodes['Background'].inputs['Color'])
sun=bpy.data.lights.new('s','SUN'); sun.energy=3.0; sun.color=(1,0.85,0.68); so=bpy.data.objects.new('s',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(50),0,math.radians(55))
cam=bpy.data.cameras.new('c'); cam.lens=60; co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
sc.render.engine='CYCLES'; sc.cycles.samples=24; sc.cycles.use_denoising=True; sc.render.resolution_x=900; sc.render.resolution_y=580
for n,pos in (('v1',(7.4,-6.2,3.4)),('v2',(-7.6,4.2,3.9))):
    co.location=pos; co.rotation_euler=(Vector((0,0,1.35))-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    sc.render.filepath=sys.argv[2]+n+'.png'; bpy.ops.render.render(write_still=True)
