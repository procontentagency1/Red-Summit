import bpy, sys, os, math, mathutils, time
src, out = sys.argv[1], sys.argv[2]
JOBS = [('a','namaqualand_boulder_02',(0,0),'rock',[560,170,56]),
        ('b','namaqualand_boulder_03',(1,0),'rock',[560,170,56]),
        ('c','namaqualand_cliff_02',(0,1),'wall',[2200,700]),
        ('f','rock_face_02',(1,1),'wall',[1500,500])]
def only(*objs, active=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[0]
def tris(o): o.data.calc_loop_triangles(); return len(o.data.loop_triangles)
def decimate(o, target):
    only(o)
    for _ in range(3):
        n = tris(o)
        if n <= target*1.08: break
        m = o.modifiers.new('d','DECIMATE'); m.ratio = target/n; m.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier=m.name)
done = []
for key, name, slot, kind, lods in JOBS:
    t0 = time.time()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=os.path.join(src, name, name+'.gltf'))
    meshes = [o for o in bpy.context.scene.objects if o.type=='MESH']
    only(*meshes)
    if len(meshes)>1: bpy.ops.object.join()
    hi = bpy.context.view_layer.objects.active
    bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    V = [v.co for v in hi.data.vertices]
    lo_ = [min(v[i] for v in V) for i in range(3)]; hi_ = [max(v[i] for v in V) for i in range(3)]
    mid = [(lo_[i]+hi_[i])/2 for i in range(3)]
    # Blender is z-up. Rocks: centred, widest half = 1. Walls: foot on the ground, width 2.
    if kind=='rock': s = 2/max(hi_[0]-lo_[0], hi_[1]-lo_[1]); off = mathutils.Vector(mid)
    else: s = 2/(hi_[0]-lo_[0]); off = mathutils.Vector((mid[0], mid[1], lo_[2]))
    hi.data.transform(mathutils.Matrix.Scale(s,4) @ mathutils.Matrix.Translation(-off))
    print(key, name, 'size', [round((hi_[i]-lo_[i])*s,2) for i in range(3)], 'tris', tris(hi), flush=True)
    low = hi.copy(); low.data = hi.data.copy(); bpy.context.collection.objects.link(low); low.name = key+'0'
    decimate(low, lods[0])
    while low.data.uv_layers: low.data.uv_layers.remove(low.data.uv_layers[0])
    only(low)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=0.006)
    bpy.ops.object.mode_set(mode='OBJECT')
    for p in low.data.polygons: p.use_smooth = True
    mat = bpy.data.materials.new('lo'); mat.use_nodes = True
    low.data.materials.clear(); low.data.materials.append(mat)
    node = mat.node_tree.nodes.new('ShaderNodeTexImage'); mat.node_tree.nodes.active = node
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'
    for pass_, samples in (('DIFFUSE',4),('NORMAL',4),('AO',24)):
        img = bpy.data.images.new(key+pass_, 1024, 1024, alpha=True)
        if pass_!='DIFFUSE': img.colorspace_settings.name = 'Non-Color'
        node.image = img; sc.cycles.samples = samples
        only(hi, low, active=low)
        kw = dict(type=pass_, use_selected_to_active=True, cage_extrusion=0.06, max_ray_distance=0.2, margin=12)
        if pass_=='DIFFUSE': kw['pass_filter'] = {'COLOR'}
        bpy.ops.object.bake(**kw)
        img.filepath_raw = os.path.join(out, f'{key}_{pass_}.png'); img.file_format = 'PNG'; img.save()
    # lighter versions for further away, sharing the same picture
    made = [low]
    for i, target in enumerate(lods[1:], 1):
        c = low.copy(); c.data = low.data.copy(); bpy.context.collection.objects.link(c); c.name = key+str(i); decimate(c, target); made.append(c)
    for o in made:
        uv = o.data.uv_layers[0].data
        for d in uv: d.uv = (d.uv.x*0.5 + slot[0]*0.5, d.uv.y*0.5 + (1-slot[1])*0.5)
        print('  ', o.name, tris(o), flush=True)
    bpy.data.objects.remove(hi)
    for o in made: o.data.materials.clear()
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, key+'.blend'))
    print(key, 'baked in', round(time.time()-t0), 's', flush=True)
# gather every version into one small file
bpy.ops.wm.read_factory_settings(use_empty=True)
for key, name, slot, kind, lods in JOBS:
    with bpy.data.libraries.load(os.path.join(out, key+'.blend')) as (a,b): b.objects = [n for n in a.objects]
    for o in b.objects: bpy.context.collection.objects.link(o)
bpy.ops.export_scene.gltf(filepath=os.path.join(out,'rocks.glb'), export_format='GLB', export_materials='NONE', export_tangents=False)
print('exported', os.path.getsize(os.path.join(out,'rocks.glb'))//1024, 'KB')
