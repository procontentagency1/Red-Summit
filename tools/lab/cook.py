# Blender (pip install bpy). Turns Poly Haven scans (CC0) into light meshes and photographs of plants.
# python cook.py <scans folder> <output folder> solids|plants|tree:<name>|swamp|wood   (tree names also: pine, dead, tree_small_02; every tree gets two far pictures)
import bpy,sys,os,math,random,numpy as np
from mathutils import Vector,Matrix
SRC,OUT,JOB=sys.argv[1:4]; random.seed(5); np.random.seed(5)
def fresh():
  bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=False; s.render.film_transparent=True
  s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; s.render.image_settings.color_depth='8'; s.cycles.transparent_max_bounces=24; s.cycles.max_bounces=2; s.cycles.pixel_filter_type='BLACKMAN_HARRIS'
  c=bpy.data.objects.new('c',bpy.data.cameras.new('c')); s.collection.objects.link(c); s.camera=c; c.data.type='ORTHO'; return s
def load(n):
  old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{SRC}/{n}/{n}.gltf'); o=[x for x in bpy.data.objects if x not in old and x.type=='MESH']
  for x in o:
    m=x.matrix_world.copy(); x.parent=None; x.data=x.data.copy(); x.data.transform(m); x.matrix_world=Matrix()
    c=[min(v.co[i] for v in x.data.vertices) for i in range(3)]; C=[max(v.co[i] for v in x.data.vertices) for i in range(3)]
    if n not in('jacaranda_tree','island_tree_01','tree_small_02'): x.data.transform(Matrix.Translation((-(c[0]+C[0])/2,-(c[1]+C[1])/2,-c[2])))
  return sorted(o,key=lambda x:x.name)
def paint(kind,ao=.25): # every material shines with its own colour (darker in the hollows), or with the way it faces
  for m in bpy.data.materials:
    if not m.use_nodes: continue
    t=m.node_tree; b=next((x for x in t.nodes if x.type=='BSDF_PRINCIPLED'),None)
    if not b: continue
    if 'keep' not in m: m['keep']=1
    out=next(x for x in t.nodes if x.type=='OUTPUT_MATERIAL'); e=t.nodes.get('E') or t.nodes.new('ShaderNodeEmission'); e.name='E'
    tr=t.nodes.get('T') or t.nodes.new('ShaderNodeBsdfTransparent'); tr.name='T'; mx=t.nodes.get('M') or t.nodes.new('ShaderNodeMixShader'); mx.name='M'
    for l in list(e.inputs[0].links): t.links.remove(l)
    if kind=='color':
      a=t.nodes.get('A') or t.nodes.new('ShaderNodeAmbientOcclusion'); a.name='A'; a.samples=6; a.inputs['Distance'].default_value=ao
      g=t.nodes.get('G') or t.nodes.new('ShaderNodeMath'); g.name='G'; g.operation='MULTIPLY_ADD'; g.inputs[1].default_value=.75; g.inputs[2].default_value=.25; t.links.new(a.outputs['AO'],g.inputs[0]); t.links.new(g.outputs[0],e.inputs[1])
      if b.inputs['Base Color'].links: # past any vertex colour, straight to the photograph
        k=b.inputs['Base Color'].links[0].from_node; todo=[k]
        while todo and k.type!='TEX_IMAGE': k=todo.pop(0); todo+=[l.from_node for i in k.inputs for l in i.links]
        t.links.new(k.outputs[0],e.inputs[0])
      else: e.inputs[0].default_value=b.inputs['Base Color'].default_value
    else:
      for l in list(e.inputs[1].links): t.links.remove(l)
      e.inputs[1].default_value=1; q=t.nodes.get('N') or t.nodes.new('ShaderNodeNewGeometry'); q.name='N'; v=t.nodes.get('V') or t.nodes.new('ShaderNodeVectorTransform'); v.name='V'; v.vector_type='NORMAL'; v.convert_from='WORLD'; v.convert_to='CAMERA'
      h=t.nodes.get('H') or t.nodes.new('ShaderNodeVectorMath'); h.name='H'; h.operation='MULTIPLY_ADD'; h.inputs[1].default_value=(.5,.5,-.5); h.inputs[2].default_value=(.5,.5,.5)
      t.links.new(q.outputs['Normal'],v.inputs[0]); t.links.new(v.outputs[0],h.inputs[0]); t.links.new(h.outputs[0],e.inputs[0])
    al=f"{SRC}/{m.name.split('.')[0].replace('_leaves','').replace('_twigs','').replace('_twig','')}/alpha.png"
    if os.path.exists(al) and ('tree' not in m.name or 'leaves' in m.name) and 'bark' not in m.name:
      im=t.nodes.get('AL') or t.nodes.new('ShaderNodeTexImage'); im.name='AL'
      if not im.image: im.image=bpy.data.images.load(al,check_existing=True); im.image.colorspace_settings.name='Non-Color'
      t.links.new(im.outputs[0],mx.inputs[0])
    elif b.inputs['Alpha'].links: t.links.new(b.inputs['Alpha'].links[0].from_socket,mx.inputs[0])
    else: mx.inputs[0].default_value=1
    t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(e.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0])
def snap(s,path,centre,right,up,w,h,px,depth=60,spp=20):
  f=right.cross(up); c=s.camera; R=Matrix((right,up,f)).transposed().to_4x4(); c.matrix_world=Matrix.Translation(centre+f*depth/2)@R; c.data.ortho_scale=max(w,h); c.data.clip_start=.01; c.data.clip_end=depth
  s.render.resolution_x=round(px*w/max(w,h)); s.render.resolution_y=round(px*h/max(w,h)); s.cycles.samples=spp; s.render.filepath=path; bpy.ops.render.render(write_still=True)
def both(s,name,shots,ao,spp=20):
  for kind in('color','normal'):
    paint(kind,ao); s.view_settings.view_transform='Standard' if kind=='color' else 'Raw'
    for i,a in enumerate(shots): snap(s,f'{OUT}/{name}_{i:02d}_{kind[0]}.png',*a,spp=spp if kind=='color' else 8)
X,Y,Z=Vector((1,0,0)),Vector((0,1,0)),Vector((0,0,1))
def tris(o): return sum(len(p.vertices)-2 for p in o.data.polygons)
if JOB=='solids':
  want=[('rock_moss_set_01',[0,2,3,4],1500),('rock_moss_set_02',[0,3,4,6],1000),('dead_tree_trunk_02',[0],4200),('tree_stump_01',[0],2600),('root_cluster_01',[0],5200),('dry_branches_medium_01',[0,1,2],420),('namaqualand_stones_01',[0,1,3],90),('bark_debris_01',[1,3],160)]
  s=fresh(); keep=[]
  for tile,(n,ix,N) in enumerate(want):
    o=load(n)
    for i in ix:
      x=o[i]; bpy.context.view_layer.objects.active=x; w=x.modifiers.new('w','WELD'); w.merge_threshold=1e-5; bpy.ops.object.modifier_apply(modifier='w')
      m=x.modifiers.new('d','DECIMATE'); m.ratio=min(1,N/tris(x)); m.use_collapse_triangulate=True; bpy.ops.object.modifier_apply(modifier='d')
      for p in x.data.polygons: p.use_smooth=True
      x.name=f'{n}.{i}'; x.data.materials.clear(); keep.append(x); print('##',x.name,tris(x),[round(v,2) for v in x.dimensions],'uv',[round(f(l.uv[k] for l in x.data.uv_layers[0].data),2) for f in(min,max) for k in(0,1)])
  for x in list(bpy.data.objects): 
    if x not in keep: bpy.data.objects.remove(x)
  for m in list(bpy.data.materials): bpy.data.materials.remove(m)
  bpy.ops.export_scene.gltf(filepath=OUT+'/solids.glb',export_format='GLB',export_materials='NONE',export_yup=True,export_animations=False)
elif JOB=='plants':
  s=fresh(); L={n:load(n) for n in('grass_medium_01','grass_medium_02','fern_02','nettle_plant','shrub_04','shrub_01','weed_plant_02','celandine_01','shrub_sorrel_01')}
  allo=[x for v in L.values() for x in v]
  for x in allo: x.hide_render=True
  shots=[]; at=[0]
  def patch(items,W,n,sc,w,h,lean=.25,top=False): # a clump, grown at its own spot far from the others
    at[0]+=40; b=Vector((at[0],0,0))
    for k in range(n):
      a=random.choice(items); q=bpy.data.objects.new('i',a.data); s.collection.objects.link(q); r=W*math.sqrt(random.random()); t=random.random()*6.283; z=sc*random.uniform(.7,1.25)
      q.matrix_world=Matrix.Translation(b+Vector((r*math.cos(t),r*math.sin(t)*.7,0)))@Matrix.Rotation(random.uniform(-lean,lean),4,'Y')@Matrix.Rotation(random.random()*6.283,4,'Z')@Matrix.Scale(z,4)
    if top: shots.append((b,X,Y,w,h,512))
    else: shots.append((b+Z*(h/2-.01),X,Z,w,h,512))
  g,d,f=L['grass_medium_01'],L['grass_medium_02'],L['fern_02']; tall=[x for x in g if 'tall' in x.name or 'mid' in x.name]
  size=lambda o:max(max(x.dimensions) for x in o)
  patch(tall,.30,34,1.7,1,.62); patch(g,.32,30,1.6,1,.5); patch(tall+d,.30,40,1.7,1,.7); patch(d,.28,26,1.9,1,.8)
  patch([f[1]],.02,1,1.2,1.3,.75,.05); patch([f[2]],.02,1,1.3,1.3,.7,.05); patch(f,.35,6,.95,1.5,.75,.2)
  q=.55/size(L['nettle_plant']); patch(L['nettle_plant'],.30,17,q,1,.75,.12)
  q=1.0/size(L['shrub_04']); patch(L['shrub_04'],.12,5,q,1.1,1.05,.35)
  q=1/size(L['weed_plant_02']); patch(L['weed_plant_02'],.30,26,q*.5,1,.45,.3); patch(L['celandine_01'],.38,16,1.0,1,.32,.1); patch(L['celandine_01']+g[:3],.42,24,1,1,1,.1,True)
  both(s,'p',shots,.18,24); print('##',len(shots),'plants')
elif JOB=='swamp': # tall gold grass, reeds and bushes
  s=fresh(); L={n:load(n) for n in('grass_medium_01','grass_medium_02','fern_02','shrub_04','searsia_lucida','wild_rooibos_bush','weed_plant_02')}; [setattr(x,'hide_render',True) for v in L.values() for x in v]; shots=[]; at=[0]
  def patch(items,W,n,sc,w,h,lean=.25):
    at[0]+=40; b=Vector((at[0],0,0))
    for k in range(n):
      a=random.choice(items); q=bpy.data.objects.new('i',a.data); s.collection.objects.link(q); r=W*math.sqrt(random.random()); t=random.random()*6.283; z=sc*random.uniform(.7,1.25)
      q.matrix_world=Matrix.Translation(b+Vector((r*math.cos(t),r*math.sin(t)*.7,0)))@Matrix.Rotation(random.uniform(-lean,lean),4,'Y')@Matrix.Rotation(random.random()*6.283,4,'Z')@Matrix.Scale(z,4)
    shots.append((b+Z*(h/2-.01),X,Z,w,h,512))
  g,d=L['grass_medium_01'],L['grass_medium_02']; tall=[x for x in g if 'tall' in x.name or 'mid' in x.name]; big=sorted(d,key=lambda x:-x.dimensions.z)[:max(2,len(d)//2)]
  print('##',[(x.name,round(x.dimensions.z,2)) for x in g+d])
  patch(big,.34,34,2.9,1.25,1.0,.22); patch(big+tall[:1],.36,38,2.5,1.25,.95,.3); patch(tall,.32,34,2.5,1.2,.85); patch(big,.22,20,3.6,1.0,1.3,.12)
  e=L['searsia_lucida']; patch([e[0]],.01,1,1,2.6,2.5,.02); patch([e[1]],.01,1,1.1,2.4,2.1,.02); patch(e[2:5],.5,4,1.2,3,1.9,.1); r_=L['wild_rooibos_bush']; patch(r_[:3],.35,6,1.6,1.7,1.4,.15)
  both(s,'s',shots,.2,24); print('##',len(shots))
elif JOB=='wood': # logs and the old pier
  s=fresh(); keep=[]
  for n,ix,N in(('dead_tree_trunk_02',[0],900),('dead_tree_trunk',[0],500),('dead_quiver_trunk',[0],500),('modular_wooden_pier',[2,4,6],3000),('tree_stump_01',[0],900),('dry_branches_medium_01',[0,1,2],300),('rock_moss_set_01',[0,2,3],380)):
    o=load(n)
    for i in ix:
      x=o[i]; bpy.context.view_layer.objects.active=x
      if tris(x)>N: w=x.modifiers.new('w','WELD'); w.merge_threshold=1e-5; bpy.ops.object.modifier_apply(modifier='w'); m=x.modifiers.new('d','DECIMATE'); m.ratio=min(1,N/tris(x)); bpy.ops.object.modifier_apply(modifier='d')
      for p in x.data.polygons: p.use_smooth='pier' not in n
      if 'pier' in n: # the planks and the posts keep their own part of the sheet: posts are moved to u+2
        pole=[k for k,m in enumerate(x.data.materials) if 'poles' in m.name]; u=x.data.uv_layers[0].data
        for p in x.data.polygons:
          if p.material_index in pole:
            for l in p.loop_indices: u[l].uv[0]+=64
      x.name=f'{n}.{i}'; keep.append(x); print('##',x.name,tris(x),[round(v,2) for v in x.dimensions],'uv',[round(f(l.uv[k] for l in x.data.uv_layers[0].data),2) for f in(min,max) for k in(0,1)])
  for x in keep: x.data.materials.clear()
  for x in list(bpy.data.objects):
    if x not in keep: bpy.data.objects.remove(x)
  bpy.ops.export_scene.gltf(filepath=OUT+'/swamp_wood.glb',export_format='GLB',export_materials='NONE',export_yup=True,export_animations=False)
else:
  n=JOB.split(':')[1]; s=fresh()
  def pine(): # a tall bare trunk with a flat crown, its boughs are young pines
    y=load('pine_sapling_small'); parts=[]; tm=bpy.data.meshes.new('t'); V_,F_,UV_=[],[],[]; R_=[(0,.17),(.3,.135),(2.5,.115),(5,.095),(7.5,.07),(9.4,.03)]; bend=lambda z:Vector((.16*math.sin(z*.42),.12*math.sin(z*.31+1),z))
    for z,a in R_:
      for k in range(13): t=k/12*6.2832; V_.append(bend(z)+Vector((a*math.cos(t),a*math.sin(t),0)))
    for i in range(len(R_)-1):
      for k in range(12): a=i*13+k; F_.append((a,a+1,a+14,a+13)); UV_+=[(k/6,R_[i][0]*.9),((k+1)/6,R_[i][0]*.9),((k+1)/6,R_[i+1][0]*.9),(k/6,R_[i+1][0]*.9)]
    tm.from_pydata(V_,[],F_); tm.uv_layers.new(name=y[0].data.uv_layers[0].name).data.foreach_set('uv',np.array(UV_,'f4').ravel()); [tm.materials.append(m) for m in y[0].data.materials]; q=bpy.data.objects.new('t',tm); s.collection.objects.link(q); parts.append(q)
    for i in range(30):
      z=5.2+4.2*(i/29)**.8; a=i*2.4+random.uniform(-.4,.4); out=(1-(z-5.2)/4.9)*.9; b=bpy.data.objects.new('b',random.choice(y).data.copy()); s.collection.objects.link(b); k=random.uniform(1.25,1.75)*(1.1-.35*(z-5.2)/4.2)
      b.matrix_world=Matrix.Translation(bend(z)-Vector((0,0,.05)))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(random.uniform(.95,1.35)*(1-.75*max(0,z-8.4)),4,'Y')@Matrix.Rotation(random.random()*6.28,4,'Z')@Matrix.Scale(k,4); parts.append(b)
    for x in y: bpy.data.objects.remove(x)
    for x in parts: x.select_set(True)
    bpy.context.view_layer.objects.active=parts[0]; bpy.ops.object.join(); q=parts[0]; q.data.transform(q.matrix_world); q.matrix_world=Matrix(); return q
  o=pine() if n=='pine' else load('tree_small_02' if n=='dead' else n)[0]
  if n=='dead':
    import bmesh; b_=bmesh.new(); b_.from_mesh(o.data); L_=[i for i,m in enumerate(o.data.materials) if 'leaves' in m.name]; bmesh.ops.delete(b_,geom=[f for f in b_.faces if f.material_index in L_],context='FACES'); b_.to_mesh(o.data); b_.free()
  me=o.data; me.calc_loop_triangles()
  lt=me.loop_triangles; T=len(lt); vi=np.empty(T*3,'i4'); lt.foreach_get('vertices',vi); vi=vi.reshape(-1,3); mi=np.empty(T,'i4'); lt.foreach_get('material_index',mi)
  co=np.empty(len(me.vertices)*3,'f4'); me.vertices.foreach_get('co',co); co=co.reshape(-1,3); names=[m.name for m in me.materials]; wood=[i for i,m in enumerate(names) if 'leaves' not in m and 'branches' not in m and 'twig' not in m]; print('##',n,T,names,[int((mi==i).sum()) for i in range(len(names))],co.min(0),co.max(0))
  li=np.empty(T*3,'i4'); lt.foreach_get('loops',li); uv=np.empty(len(me.loops)*2,'f4'); me.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
  def cut(sel,name):
    v,inv=np.unique(vi[sel],return_inverse=True); inv=inv.reshape(-1,3); m=bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set('co',co[v].ravel()); k=len(inv); m.loops.add(k*3); m.loops.foreach_set('vertex_index',inv.ravel().astype('i4')); m.polygons.add(k); m.polygons.foreach_set('loop_start',np.arange(0,k*3,3,'i4')); m.polygons.foreach_set('material_index',mi[sel])
    m.uv_layers.new(name='u').data.foreach_set('uv',uv[li.reshape(-1,3)[sel]].ravel()); [m.materials.append(x) for x in me.materials]; m.update(); m.validate(); q=bpy.data.objects.new(name,m); s.collection.objects.link(q); return q
  isw=np.isin(mi,wood); P=co[vi].mean(1); lv=np.where(~isw)[0]; K={'pine':28,'dead':14}.get(n,32)
  pts=P[lv][np.random.choice(len(lv),60000)]; C=pts[np.random.choice(len(pts),K,False)]
  for _ in range(25):
    a=((pts[:,None]-C[None])**2).sum(2).argmin(1); C=np.array([pts[a==k].mean(0) if (a==k).any() else pts[np.random.randint(len(pts))] for k in range(K)])
  lab=np.concatenate([((x[:,None]-C[None])**2).sum(2).argmin(1) for x in np.array_split(P[lv],60)]); o.hide_render=True
  mid=P[lv].mean(0); objs=[]; shots=[]; meta=[]
  for k in range(K):
    f=lv[lab==k]; q=cut(f,f'k{k}'); q.hide_render=True; objs.append(q); p=P[f]; lo,hi=np.percentile(p,.6,0),np.percentile(p,99.4,0); c=Vector((lo+hi)/2); out=Vector(p.mean(0)-mid); a0=math.atan2(out.y,out.x)+random.uniform(-.3,.3)
    for j in(0,1):
      r=Vector((math.cos(a0+1.571*j+.785),math.sin(a0+1.571*j+.785),0)); u=Z; e=p-np.array(c); w=2*np.percentile(abs(e@np.array(r)),99.3)*1.04; h=2*np.percentile(abs(e[:,2]),99.3)*1.04; shots.append((k,(c,r,u,w,h,256))); meta.append([*c,*r,*u,w,h])
  for kind in('color','normal'):
    paint(kind,.6 if n in('jacaranda_tree','tree_small_02') else .3); s.view_settings.view_transform='Standard' if kind=='color' else 'Raw'
    for i,(k,a) in enumerate(shots):
      objs[k].hide_render=False; snap(s,f'{OUT}/{n}_{i:02d}_{kind[0]}.png',*a,spp=16 if kind=='color' else 6); objs[k].hide_render=True
  if not n.startswith('jac'): # the whole tree from two sides, for far away
    lo,hi=np.percentile(co[::7],.3,0),np.percentile(co[::7],99.8,0); w_=float(2*max(abs(lo[0]),abs(hi[0]),abs(lo[1]),abs(hi[1])))*1.03; h_=float(hi[2])*1.02; o.hide_render=False
    both(s,n+'_far',[(Vector((0,0,h_/2)),a,Z,w_,h_,512) for a in(X,Y)],.5,24); o.hide_render=True; json_far=[w_,h_]
  else: json_far=[1,1]
  if n=='pine': bpy.context.view_layer.update()
  w=cut(np.where(isw)[0],'wood'); bpy.context.view_layer.objects.active=w; m=w.modifiers.new('w','WELD'); m.merge_threshold=1e-4; bpy.ops.object.modifier_apply(modifier='w'); m=w.modifiers.new('d','DECIMATE'); m.ratio=min(1,{'pine':400,'dead':1100,'tree_small_02':1100}.get(n,1700)/tris(w)); bpy.ops.object.modifier_apply(modifier='d')
  for p in w.data.polygons: p.use_smooth=True
  for x in list(bpy.data.objects):
    if x is not w: bpy.data.objects.remove(x)
  print('##wood',tris(w)); w.data.materials.clear(); bpy.ops.export_scene.gltf(filepath=f'{OUT}/{n}.glb',export_format='GLB',export_materials='NONE'); import json; json.dump([[float(v) for v in r] for r in meta],open(f'{OUT}/{n}.json','w')); json.dump(json_far,open(f'{OUT}/{n}_far.json','w'))
