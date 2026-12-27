import bpy, sys, mathutils
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[1])
for o in bpy.context.scene.objects:
    if o.type=='MESH' and o.name[0] in 'abcf' and o.name[1]=='0':
        s=mathutils.Vector(); A=0
        for p in o.data.polygons: s+=p.normal*p.area; A+=p.area
        V=[o.matrix_world@v.co for v in o.data.vertices]
        print(o.name,'mean normal (blender)',[round(c/A,2) for c in s],'min',[round(min(v[i] for v in V),2) for i in range(3)],'max',[round(max(v[i] for v in V),2) for i in range(3)])
