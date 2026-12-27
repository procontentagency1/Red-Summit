for i in (col,nor,o): i.scale(2048,2048)
from mathutils import Vector
j.data.transform(j.matrix_world); j.matrix_world.identity()
for name,cx,cy in (('wheel_FL',1.5,1.08),('wheel_FR',1.5,-1.08),('wheel_RL',-1.5,1.08),('wheel_RR',-1.5,-1.08)):
    bpy.ops.object.select_all(action='DESELECT'); j.select_set(True); bpy.context.view_layer.objects.active=j
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
    n=0
    for f in j.data.polygons:
        c=f.center
        if c.y*cy>0 and abs(c.y)>0.8 and ((c.x-cx)**2+(c.z-0.6)**2)**0.5<0.635: f.select=True; n+=1
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.separate(type='SELECTED'); bpy.ops.object.mode_set(mode='OBJECT')
    w=[x for x in bpy.context.selected_objects if x!=j][0]; w.name=name
    w.data.transform(__import__('mathutils').Matrix.Translation((-cx,-cy,-0.6))); w.location=(cx,cy,0.6)
    print('WHEEL',name,n)
bpy.context.view_layer.update()
