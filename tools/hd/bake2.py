# one picture per object: colour with the shade of its own corners baked in, roughness, metal, normals
import bpy, sys, numpy as np
bpy.ops.wm.open_mainfile(filepath=sys.argv[1]); OUT=sys.argv[2]; sc=bpy.context.scene
sc.render.engine='CYCLES'; sc.render.bake.margin=6
if not sc.world: sc.world=bpy.data.worlds.new('w')
sc.world.light_settings.distance=0.55
def px(i):
    a=np.empty(i.size[0]*i.size[1]*4,np.float32); i.pixels.foreach_get(a); return a
def bake(j,SIZE):
    for o in sc.objects:
        o.hide_render=o!=j; o.hide_viewport=False
    bpy.ops.object.select_all(action='DESELECT'); j.select_set(True); bpy.context.view_layer.objects.active=j
    while j.data.uv_layers: j.data.uv_layers.remove(j.data.uv_layers[0])
    j.data.uv_layers.new(name='UV')
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=0.0015)
    bpy.ops.object.mode_set(mode='OBJECT')
    mats=list(j.data.materials)
    def image(n,data):
        i=bpy.data.images.new(j.name+'_'+n,SIZE,SIZE,alpha=False)
        if data: i.colorspace_settings.name='Non-Color'
        return i
    def target(img):
        for m in mats:
            nt=m.node_tree; n=nt.nodes.get('BAKE') or nt.nodes.new('ShaderNodeTexImage'); n.name='BAKE'; n.image=img
            for x in nt.nodes: x.select=False
            n.select=True; nt.nodes.active=n
    def channel(n,inp,data):
        img=image(n,data); target(img); undo=[]
        for m in mats:
            nt=m.node_tree; p=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED'); out=next(x for x in nt.nodes if x.type=='OUTPUT_MATERIAL')
            e=nt.nodes.new('ShaderNodeEmission'); s=p.inputs[inp]
            if s.is_linked: nt.links.new(s.links[0].from_socket,e.inputs['Color'])
            else:
                v=s.default_value; e.inputs['Color'].default_value=tuple(v) if hasattr(v,'__len__') else (v,v,v,1)
            nt.links.new(e.outputs[0],out.inputs[0]); undo.append((nt,p,out,e))
        bpy.ops.object.bake(type='EMIT')
        for nt,p,out,e in undo: nt.links.new(p.outputs[0],out.inputs[0]); nt.nodes.remove(e)
        return img
    sc.cycles.samples=6
    col=channel('basecolor','Base Color',False); rg=channel('rough','Roughness',True); mt=channel('metal','Metallic',True)
    nor=image('normal',True); target(nor); bpy.ops.object.bake(type='NORMAL')
    sc.cycles.samples=24
    ao=image('ao',True); target(ao); bpy.ops.object.bake(type='AO')
    a=px(ao).reshape(-1,4)[:,0]; c=px(col).reshape(-1,4); c[:,:3]*=(0.42+0.58*np.clip(a*1.15,0,1))[:,None]; col.pixels.foreach_set(c.ravel())
    orm=np.ones(SIZE*SIZE*4,np.float32); orm[1::4]=px(rg)[0::4]; orm[2::4]=px(mt)[0::4]
    o=image('orm',True); o.pixels.foreach_set(orm)
    for i in (col,o,nor): i.filepath_raw=OUT+i.name+'.png'; i.file_format='PNG'; i.save()
    m=bpy.data.materials.new(j.name+'_skin'); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']
    def tex(i):
        n=nt.nodes.new('ShaderNodeTexImage'); n.image=i; return n
    nt.links.new(tex(col).outputs[0],p.inputs['Base Color'])
    s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tex(o).outputs[0],s.inputs[0])
    nt.links.new(s.outputs[1],p.inputs['Roughness']); nt.links.new(s.outputs[2],p.inputs['Metallic'])
    nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex(nor).outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],p.inputs['Normal'])
    j.data.materials.clear(); j.data.materials.append(m)
    for f in j.data.polygons: f.material_index=0
    print('BAKED',j.name,flush=True)
bake(bpy.data.objects['jeep_body'],2048)
bake(bpy.data.objects['wheel'],1024)
bpy.ops.object.select_all(action='DESELECT')
for n in ('jeep_body','wheel','glass','lamps','tail'):
    o=bpy.data.objects[n]; o.hide_render=False; o.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT+'car.glb',use_selection=True,export_apply=True,export_image_format='JPEG',export_jpeg_quality=86)
