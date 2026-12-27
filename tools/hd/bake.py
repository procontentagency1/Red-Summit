import bpy, sys, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); SIZE=int(sys.argv[2])
sc=bpy.context.scene
def keys(o): return {m.name.split('.')[0] for m in o.data.materials}
car=[o for o in sc.objects if o.type=='MESH' and o.name!='ground' and o.data.name!='Icosphere' and not o.name.startswith('r') or (o.type=='MESH' and 'soil' not in keys(o))]
car=[o for o in car if not keys(o)&{'soil','glass','lamp','led','tail'}]
bpy.ops.object.select_all(action='DESELECT')
for o in car: o.select_set(True)
bpy.context.view_layer.objects.active=car[0]
bpy.ops.object.convert(target='MESH'); bpy.ops.object.join(); j=bpy.context.object; j.name='jeep_body'
while j.data.uv_layers: j.data.uv_layers.remove(j.data.uv_layers[0])
j.data.uv_layers.new(name='UV')
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=0.0006)
bpy.ops.object.mode_set(mode='OBJECT')
mats=[m for m in j.data.materials]
sc.render.bake.margin=4; sc.cycles.samples=8
def image(n,data):
    i=bpy.data.images.new(n,SIZE,SIZE,alpha=False); 
    if data: i.colorspace_settings.name='Non-Color'
    return i
def target(img):
    for m in mats:
        nt=m.node_tree; n=nt.nodes.get('BAKE') or nt.nodes.new('ShaderNodeTexImage'); n.name='BAKE'; n.image=img
        for x in nt.nodes: x.select=False
        n.select=True; nt.nodes.active=n
def channel(name,inp,data):
    img=image(name,data); target(img); undo=[]
    for m in mats:
        nt=m.node_tree; p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); out=next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL')
        e=nt.nodes.new('ShaderNodeEmission'); s=p.inputs[inp]
        if s.is_linked: nt.links.new(s.links[0].from_socket,e.inputs['Color'])
        else:
            v=s.default_value; e.inputs['Color'].default_value=tuple(v) if hasattr(v,'__len__') else (v,v,v,1)
        nt.links.new(e.outputs[0],out.inputs[0]); undo.append((nt,p,out,e))
    bpy.ops.object.bake(type='EMIT')
    for nt,p,out,e in undo: nt.links.new(p.outputs[0],out.inputs[0]); nt.nodes.remove(e)
    return img
col=channel('basecolor','Base Color',False); rg=channel('rough','Roughness',True); mt=channel('metal','Metallic',True)
nor=image('normal',True); target(nor); bpy.ops.object.bake(type='NORMAL')
def px(i):
    a=np.empty(SIZE*SIZE*4,np.float32); i.pixels.foreach_get(a); return a
a=px(rg); orm=np.ones(SIZE*SIZE*4,np.float32); orm[1::4]=a[0::4]; orm[2::4]=px(mt)[0::4]
o=image('orm',True); o.pixels.foreach_set(orm)
for i in (col,nor,o): i.filepath_raw=bpy.path.abspath('//'+i.name+'.png'); i.file_format='PNG'; i.save()
m=bpy.data.materials.new('jeep'); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']
def tex(i):
    n=nt.nodes.new('ShaderNodeTexImage'); n.image=i; return n
nt.links.new(tex(col).outputs[0],p.inputs['Base Color'])
s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tex(o).outputs[0],s.inputs[0])
nt.links.new(s.outputs[1],p.inputs['Roughness']); nt.links.new(s.outputs[2],p.inputs['Metallic'])
nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex(nor).outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],p.inputs['Normal'])
j.data.materials.clear(); j.data.materials.append(m)
for f in j.data.polygons: f.material_index=0
exec(open(bpy.path.abspath('//split.py')).read())
bpy.ops.object.select_all(action='DESELECT')
for ob in sc.objects:
    if ob.type=='MESH' and (ob==j or ob.name.startswith('wheel_') or keys(ob)&{'glass','lamp','led','tail'}): ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=bpy.path.abspath('//jeep-hd.glb'),use_selection=True,export_apply=True,export_image_format='JPEG',export_jpeg_quality=85)
sc.cycles.samples=96; sc.render.filepath=bpy.path.abspath('//final.png'); bpy.ops.render.render(write_still=True)
j.data.calc_loop_triangles(); print('TRIS',len(j.data.loop_triangles))
