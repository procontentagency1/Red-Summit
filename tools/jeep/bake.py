import bpy, sys, os, mathutils
src, out = sys.argv[1], sys.argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'; S.cycles.samples=24
obj={o.name:o for o in S.objects if o.type=='MESH'}
print(list(obj))
body=obj['jeep_body']; wheel=obj['wheel']
w=bpy.data.worlds.new('w'); S.world=w; w.light_settings.distance=0.55
def bake(target, kind, name, size, shader=None, floatbuf=False, samples=24):
    S.cycles.samples=samples
    img=bpy.data.images.new(name,size,size,alpha=True,float_buffer=floatbuf); img.generated_color=(0,0,0,0)
    if floatbuf: img.colorspace_settings.name='Non-Color'
    saved=list(target.data.materials)
    m=bpy.data.materials.new('b_'+name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    outn=nt.nodes.new('ShaderNodeOutputMaterial'); tn=nt.nodes.new('ShaderNodeTexImage'); tn.image=img; nt.nodes.active=tn
    em=nt.nodes.new('ShaderNodeEmission'); nt.links.new(em.outputs[0],outn.inputs[0])
    if shader:
        g=nt.nodes.new('ShaderNodeNewGeometry'); nt.links.new(g.outputs[shader],em.inputs[0])
    for i in range(len(target.data.materials)): target.data.materials[i]=m
    bpy.ops.object.select_all(action='DESELECT'); target.select_set(True); bpy.context.view_layer.objects.active=target
    bpy.ops.object.bake(type=kind, margin=6, use_clear=True)
    for i,old in enumerate(saved): target.data.materials[i]=old
    import numpy as np
    px=np.empty(size*size*4,np.float32); img.pixels.foreach_get(px); px=px.reshape(size,size,4)[::-1]
    np.save(os.path.join(out,name+'.npy'), px[...,:3].astype(np.float16)); np.save(os.path.join(out,name+'_a.npy'), (px[...,3]>0.5))
    print('baked',name)
# the body is shaded by its own parts, by the four tyres and by the ground
def place(o,x,y,z,flip=False):
    c=o.copy(); S.collection.objects.link(c); c.location=(x,-z,y); c.rotation_mode='XYZ'; c.rotation_euler=(0,0,3.14159265 if flip else 0); return c
tyres=[place(wheel,x,0.6,z,z>0) for x in (1.5,-1.5) for z in (-1.08,1.08)]
wheel.hide_render=True
bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,0.0)); ground=bpy.context.object
for name in ('glass',):
    if name in obj: obj[name].hide_render=True
bake(body,'AO','body_ao',1024,samples=32)
bake(body,'EMIT','body_pos',2048,'Position',True,1)
bake(body,'EMIT','body_nor',1024,'True Normal',True,1)
bake(body,'EMIT','body_pt',1024,'Pointiness',True,1)
for t in tyres: t.hide_render=True
ground.hide_render=True; body.hide_render=True; wheel.hide_render=False
w.light_settings.distance=0.18
bake(wheel,'AO','wheel_ao',1024,samples=32)
bake(wheel,'EMIT','wheel_pos',1024,'Position',True,1)
