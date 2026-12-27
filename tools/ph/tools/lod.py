import bpy, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
src=[o for o in bpy.context.scene.objects if o.name=='f1'][0]
c=src.copy(); c.data=src.data.copy(); c.name='f2'; bpy.context.collection.objects.link(c)
bpy.ops.object.select_all(action='DESELECT'); c.select_set(True); bpy.context.view_layer.objects.active=c
c.data.calc_loop_triangles(); m=c.modifiers.new('d','DECIMATE'); m.ratio=170/len(c.data.loop_triangles); m.use_collapse_triangulate=True
bpy.ops.object.modifier_apply(modifier=m.name)
c.data.calc_loop_triangles(); print('f2 tris',len(c.data.loop_triangles))
bpy.ops.export_scene.gltf(filepath=sys.argv[2], export_format='GLB', export_materials='NONE')
