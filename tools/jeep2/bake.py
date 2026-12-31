# python bake.py DIR maps     unwraps model.blend and bakes position, normals, shade and part numbers
# python bake.py DIR finish   after paint.py: bakes the relief into normal maps and writes jeep.glb
import bpy, sys, os, math, json, numpy as np
D,step=sys.argv[1],sys.argv[2]
bpy.ops.wm.open_mainfile(filepath=D+('/model.blend' if step=='maps' else '/unwrapped.blend'))
S=bpy.context.scene; S.render.engine='CYCLES'; S.cycles.device='CPU'
SIZE={'jeep_body':2048,'wheel':1024}
IDS=['paint','cream','coat','rubber','steel','rust','leather','canvas','red','wood','plastic','grid']
def only(o):
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
def bake(o,kind,name,size,build,samples=1,save=True,colour=False):
    S.cycles.samples=samples; img=bpy.data.images.new(name,size,size,alpha=True,float_buffer=True); img.colorspace_settings.name='Non-Color'; img.generated_color=(0,0,0,0)
    old=list(o.data.materials)
    for i,m0 in enumerate(old):
        m=bpy.data.materials.new('b'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; nt.nodes.active=t; t.select=True
        out=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(build(nt,m0),out.inputs[0]); o.data.materials[i]=m
    only(o); bpy.ops.object.bake(type=kind,margin=8,use_clear=True)
    for i,m0 in enumerate(old): o.data.materials[i]=m0
    px=np.empty(size*size*4,np.float32); img.pixels.foreach_get(px); px=px.reshape(size,size,4)[::-1]
    if save: np.save(f'{D}/{name}.npy',px.astype(np.float16)); print('baked',name)
    return px
def emit(nt,sock):
    e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(sock,e.inputs[0]); return e.outputs[0]
def geo(n): return lambda nt,m: emit(nt,nt.nodes.new('ShaderNodeNewGeometry').outputs[n])
def bevel(nt,r):
    b=nt.nodes.new('ShaderNodeBevel'); b.samples=8; b.inputs[0].default_value=r; return b.outputs[0]
def part(nt,m):
    e=nt.nodes.new('ShaderNodeEmission'); v=(IDS.index(m.name)+1)/16; e.inputs[0].default_value=(v,v,v,1); return e.outputs[0]
if step=='maps':
    for n,size in SIZE.items():
        o=S.objects[n]; only(o); me=o.data
        if not me.uv_layers: me.uv_layers.new(name='UVMap')
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(50),island_margin=0,scale_to_bounds=False); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
        uv=me.uv_layers.active.data; f=np.empty(len(me.polygons),np.float32); me.attributes['fine'].data.foreach_get('value',f)
        for p in me.polygons:
            for l in p.loop_indices: uv[l].uv*=float(f[p.index])
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=3/size,rotate=True,shape_method='CONCAVE',scale=True); bpy.ops.object.mode_set(mode='OBJECT')
    # panes: the screen in the left half of their picture, every other pane in the right half
    g=S.objects['glass'].data
    if not g.uv_layers: g.uv_layers.new(name='UVMap')
    for p in g.polygons:
        c,n=p.center,p.normal
        for l in p.loop_indices:
            v=g.vertices[g.loops[l].vertex_index].co; x,z,y=v.x,-v.y,v.z; t=(y-1.67)/.74
            if abs(n.x)>.7 and c.x>0: u=(z/.83+1)/4
            elif abs(n.x)>.7: u=.5+(z/.68+1)/4
            else: u=.5+.5*((x+.51)/.98 if c.x>-.6 else (x+2.14)/1.46)
            g.uv_layers.active.data[l].uv=(min(max(u,.003 if u<.5 else .503),.997),min(max(t,.01),.99))
    bpy.ops.wm.save_as_mainfile(filepath=D+'/unwrapped.blend')
    body,wheel=S.objects['jeep_body'],S.objects['wheel']; w=bpy.data.worlds.new('w'); S.world=w
    for n in ('glass','lamps','tail'): S.objects[n].hide_render=True
    extra=[]
    for x,y,z,r in [(a,.6,b,math.pi if b>0 else 0) for a in (1.5,-1.5) for b in (-1.08,1.08)]+[(-2.56,1.40,0,math.pi/2)]:
        c=wheel.copy(); S.collection.objects.link(c); c.location=(x,-z,y); c.rotation_euler=(0,0,r); extra.append(c)
    wheel.hide_render=True; bpy.ops.mesh.primitive_plane_add(size=30); extra.append(bpy.context.object)
    w.light_settings.distance=.8; ao=lambda nt,m:nt.nodes.new('ShaderNodeBsdfDiffuse').outputs[0]
    bake(body,'AO','jeep_body_ao',1024,ao,48)
    for e in extra: e.hide_render=True
    def rest(o,n,size):
        bake(o,'EMIT',n+'_pos',size,geo('Position')); bake(o,'EMIT',n+'_nor',size,geo('True Normal')); bake(o,'EMIT',n+'_id',size,part)
        bake(o,'EMIT',n+'_bev',size,lambda nt,m:emit(nt,bevel(nt,.02 if n=='jeep_body' else .008)),12)
    rest(body,'jeep_body',2048); body.hide_render=True; wheel.hide_render=False; w.light_settings.distance=.2
    bake(wheel,'AO','wheel_ao',1024,ao,48); rest(wheel,'wheel',1024)
else:
    from PIL import Image
    for n,size in SIZE.items():
        o=S.objects[n]; h=bpy.data.images.new('h',size,size,float_buffer=True); h.colorspace_settings.name='Non-Color'
        a=np.load(f'{D}/{n}_height.npy')[::-1].astype(np.float32); q=np.ones((size,size,4),np.float32); q[...,:3]=a[...,None]; h.pixels.foreach_set(q.ravel()); h.update()
        def nrm(nt,m):
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=h; t.interpolation='Cubic'; b=nt.nodes.new('ShaderNodeBump'); b.inputs['Strength'].default_value=1; b.inputs['Distance'].default_value=1
            nt.links.new(t.outputs[0],b.inputs['Height']); nt.links.new(bevel(nt,.012 if n=='jeep_body' else .006),b.inputs['Normal'])
            d=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(b.outputs[0],d.inputs['Normal']); nt.nodes.active=[k for k in nt.nodes if k.type=='TEX_IMAGE' and k.image!=h][0]; return d.outputs[0]
        for other in S.objects: other.hide_render=other is not o
        px=bake(o,'NORMAL',n+'_normal',size,nrm,16,False); Image.fromarray((np.clip(px[...,:3],0,1)*255+.5).astype(np.uint8)).save(f'{D}/{n}_normal.jpg',quality=84)
        o.data.materials.clear(); m=bpy.data.materials.new(n+'_skin'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; o.data.materials.append(m)
        for p in o.data.polygons: p.material_index=0
        def tex(k,nc=True):
            t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{D}/{n}_{k}.jpg'); t.image.colorspace_settings.name='Non-Color' if nc else 'sRGB'; return t.outputs[0]
        nt.links.new(tex('base',False),b.inputs['Base Color']); s=nt.nodes.new('ShaderNodeSeparateColor'); nt.links.new(tex('orm'),s.inputs[0]); nt.links.new(s.outputs[1],b.inputs['Roughness']); nt.links.new(s.outputs[2],b.inputs['Metallic'])
        nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(tex('normal'),nm.inputs['Color']); nt.links.new(nm.outputs[0],b.inputs['Normal'])
        gr=bpy.data.node_groups.get('glTF Material Output') or bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree')
        if not gr.interface.items_tree: gr.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat')
        k=nt.nodes.new('ShaderNodeGroup'); k.node_tree=gr; nt.links.new(s.outputs[0],k.inputs['Occlusion'])
        o.data.attributes.remove(o.data.attributes['fine'])
    LIT={'lamp':((.86,.85,.80),.10,.12),'amber':((.85,.26,.02),.15,.18),'tail':((.55,.015,.012),.15,.20)}
    for m in bpy.data.materials:
        if m.name in LIT:
            c,e,r=LIT[m.name]; m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r; b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=e
        if m.name=='glass':
            m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+'/glass.png'); nt.links.new(t.outputs[0],b.inputs['Base Color']); nt.links.new(t.outputs[1],b.inputs['Alpha']); b.inputs['Roughness'].default_value=.06
    # the spare is the same wheel, hung on the back
    w=S.objects['wheel']; sp=w.copy(); sp.name='spare'; S.collection.objects.link(sp); sp.location=(-2.56,0,1.40); sp.rotation_euler=(0,0,math.pi/2)
    for ob in S.objects: ob.hide_render=False
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.gltf(filepath=D+'/jeep.glb',export_format='GLB',use_selection=True,export_image_format='AUTO',export_yup=True,export_apply=False,export_attributes=False)
    print('jeep.glb',os.path.getsize(D+'/jeep.glb'))
