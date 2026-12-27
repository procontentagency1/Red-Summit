import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
for o in bpy.context.scene.objects:
    if o.type!='MESH': continue
    r={'jeep_body':0.56,'wheel':0.38,'lamps':0.6}.get(o.name)
    bpy.context.view_layer.objects.active=o
    if r:
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=0.0004); bpy.ops.object.mode_set(mode='OBJECT')
        d=o.modifiers.new('d','DECIMATE'); d.ratio=r; bpy.ops.object.modifier_apply(modifier='d')
    o.data.calc_loop_triangles(); print('TRI',o.name,len(o.data.loop_triangles))
bpy.ops.export_scene.gltf(filepath=sys.argv[2],export_image_format='JPEG',export_jpeg_quality=86)
