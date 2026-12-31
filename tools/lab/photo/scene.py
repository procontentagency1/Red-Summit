# python scene.py land.json scans out.blend : the same piece of swamp, built from the full scans, for a path traced picture (photo world test)
import bpy,sys,json,math,random,numpy as np
from mathutils import Matrix,Vector
from PIL import Image
LAND,SRC,OUT=sys.argv[1:4]; D=json.load(open(LAND)); C=D['C']; random.seed(7); rng=np.random.default_rng(7)
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; lay=bpy.data.collections.new('stock'); 
def grid(k): g=D[k]; n=g['n']; return np.array(g['a'],'f4').reshape(n+1,n+1),g['R'],n
G={k:grid(k) for k in('h','hn','mud','grass','way','rut')}
def at(k,x,z):
  a,R,n=G[k]; u=np.clip((np.asarray(x)-C[0]+R)/(2*R)*n,0,n-1e-3); v=np.clip((np.asarray(z)-C[1]+R)/(2*R)*n,0,n-1e-3); i=u.astype(int); j=v.astype(int); a_=u-i; b=v-j
  return (a[j,i]*(1-a_)+a[j,i+1]*a_)*(1-b)+(a[j+1,i]*(1-a_)+a[j+1,i+1]*a_)*b
def ground(x,z): x=np.asarray(x,'f8'); z=np.asarray(z,'f8'); inn=(abs(x-C[0])<23.9)&(abs(z-C[1])<23.9); return np.where(inn,at('hn',x,z)-at('rut',x,z),at('h',x,z))
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
P_=rng.random((256,256))
def noise(x,y):
  i=np.floor(x).astype(int); j=np.floor(y).astype(int); u=x-i; v=y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); p=lambda a,b:P_[b&255,a&255]; return (p(i,j)*(1-u)+p(i+1,j)*u)*(1-v)+(p(i,j+1)*(1-u)+p(i+1,j+1)*u)*v
# ---------- materials
def principled(m): return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
import os
def leafy(m,name): # cut out by the alpha photograph, light shines through
  t=m.node_tree; b=principled(m); L=t.links; al=f'{SRC}/m/{name}/alpha.png'
  if os.path.exists(al) and not b.inputs['Alpha'].links:
    q=t.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(al,check_existing=True); q.image.colorspace_settings.name='Non-Color'; a=q.outputs[0]
  elif b.inputs['Alpha'].links: a=b.inputs['Alpha'].links[0].from_socket
  else: a=None
  out=next(n for n in t.nodes if n.type=='OUTPUT_MATERIAL'); tl=t.nodes.new('ShaderNodeBsdfTranslucent'); mx=t.nodes.new('ShaderNodeMixShader'); mx.inputs[0].default_value=.42
  col=b.inputs['Base Color'].links[0].from_socket if b.inputs['Base Color'].links else None
  hs=t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=1.12; hs.inputs['Value'].default_value=2.6
  if col: L.new(col,hs.inputs['Color']); L.new(hs.outputs[0],tl.inputs[0])
  if a:
    for l in list(b.inputs['Alpha'].links): L.remove(l)
    b.inputs['Alpha'].default_value=1; tr=t.nodes.new('ShaderNodeBsdfTransparent'); m2=t.nodes.new('ShaderNodeMixShader'); g=t.nodes.new('ShaderNodeMath'); g.operation='GREATER_THAN'; g.inputs[1].default_value=.4; L.new(a,g.inputs[0]); L.new(g.outputs[0],m2.inputs[0]); L.new(tr.outputs[0],m2.inputs[1]); L.new(mx.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],out.inputs[0])
  else: L.new(mx.outputs[0],out.inputs[0])
  if col: hb=t.nodes.new('ShaderNodeHueSaturation'); hb.inputs['Value'].default_value=1.55; hb.inputs['Saturation'].default_value=1.05; L.new(col,hb.inputs['Color']); L.new(hb.outputs[0],b.inputs['Base Color'])
  L.new(b.outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2]); b.inputs['Specular IOR Level'].default_value=.35
def load(n):
  old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=f'{SRC}/m/{n}/{n}.gltf'); o=[x for x in bpy.data.objects if x not in old and x.type=='MESH']; seen=set()
  for x in o:
    m=x.matrix_world.copy(); x.parent=None; x.data=x.data.copy(); x.data.transform(m); x.matrix_world=Matrix(); co=np.empty(len(x.data.vertices)*3,'f4'); x.data.vertices.foreach_get('co',co); co=co.reshape(-1,3); lo,hi=co.min(0),co.max(0); x['size']=[float(v) for v in hi-lo]
    if 'tree' not in n or 'trunk' in n or 'stump' in n: x.data.transform(Matrix.Translation((-(lo[0]+hi[0])/2,-(lo[1]+hi[1])/2,-lo[2])))
    for m in x.data.materials:
      if m and m.name not in seen:
        seen.add(m.name)
        if any(k in n for k in('grass','fern','nettle','shrub','weed','celandine','sapling','searsia','rooibos')) or 'leaves' in m.name or 'twig' in m.name: leafy(m,n)
    for c in list(x.users_collection): c.objects.unlink(x)
    lay.objects.link(x)
  for x in list(bpy.data.objects):
    if x not in old and x not in o: bpy.data.objects.remove(x)
  return sorted(o,key=lambda x:x.name)
def scatter(item,M,name): # M: list of 4x4 : one little square each
  if not len(M): return
  n=len(M); q=np.array([[-.5,-.5,0,1],[.5,-.5,0,1],[.5,.5,0,1],[-.5,.5,0,1]]); V=np.einsum('nij,kj->nki',np.array(M),q)[:,:,:3].reshape(-1,3); me=bpy.data.meshes.new(name); me.from_pydata(V.tolist(),[],np.arange(n*4).reshape(-1,4).tolist()); p=bpy.data.objects.new(name,me); s.collection.objects.link(p); p.instance_type='FACES'; p.use_instance_faces_scale=True; p.show_instancer_for_render=False
  c=bpy.data.objects.new(name+'_i',item.data); s.collection.objects.link(c); c.parent=p
def mats(x,z,sc,lean=.12,sink=.02,yaw=None):
  y=ground(x,z); o=[]
  for i in range(len(x)):
    o.append(np.array(Matrix.Translation((x[i],-z[i],y[i]-sink*sc[i]))@Matrix.Rotation(rng.uniform(-lean,lean),4,'X')@Matrix.Rotation(rng.uniform(-lean,lean),4,'Y')@Matrix.Rotation(rng.random()*6.283 if yaw is None else yaw[i],4,'Z')@Matrix.Scale(sc[i],4)))
  return o
# ---------- the ground, every 2 cm a point near the trail
T_=lambda n,k:f'{SRC}/t/{n}_{k}.jpg'
LAYER=[('leaves_forest_ground',2.6,.075),('forest_leaves_03',2.2,.06),('brown_mud_leaves_01',2.4,.07),('brown_mud_03',2.8,.085)]
disp=[np.asarray(Image.open(T_(n,'Displacement')).convert('F').resize((1024,1024)),'f4')/255 for n,_,_ in LAYER]; disp=[(d-d.mean())/max(np.percentile(d,99)-np.percentile(d,1),1e-3) for d in disp]
def tex(d,u,v): n=1024; u=(u%1)*n; v=((1-v)%1)*n; i=u.astype(int); j=v.astype(int); a=u-i; b=v-j; i%=n; j%=n; i1=(i+1)%n; j1=(j+1)%n; return (d[j,i]*(1-a)+d[j,i1]*a)*(1-b)+(d[j1,i]*(1-a)+d[j1,i1]*a)*b
gm=bpy.data.materials.new('ground'); gm.use_nodes=True; t=gm.node_tree; b=principled(gm); L=t.links; att=t.nodes.new('ShaderNodeVertexColor'); att.layer_name='W'; sep=t.nodes.new('ShaderNodeSeparateColor'); L.new(att.outputs[0],sep.inputs[0]); wet=t.nodes.new('ShaderNodeAttribute'); wet.attribute_name='wet'
geo=t.nodes.new('ShaderNodeNewGeometry'); acc=None
for i,(n,rep,_) in enumerate(LAYER):
  mp=t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1/rep,1/rep,1/rep); L.new(geo.outputs['Position'],mp.inputs[0]); r=[]
  for k in('Diffuse','arm'):
    q=t.nodes.new('ShaderNodeTexImage'); q.image=bpy.data.images.load(T_(n,k)); L.new(mp.outputs[0],q.inputs[0]); r.append(q)
    if k!='Diffuse': q.image.colorspace_settings.name='Non-Color'
  tn=t.nodes.new('ShaderNodeMix'); tn.data_type='RGBA'; tn.blend_type='MULTIPLY'; e=[x for x in tn.inputs if x.enabled]; e[0].default_value=1; L.new(r[0].outputs[0],e[1]); e[2].default_value=[(1.15,1.05,.9,1),(1.1,1.0,.85,1),(.74,.53,.35,1),(.60,.41,.26,1)][i]
  sp=t.nodes.new('ShaderNodeSeparateColor'); L.new(r[1].outputs[0],sp.inputs[0]); cur=([x for x in tn.outputs if x.enabled][0],sp.outputs[1])
  if acc is None: acc=cur
  else:
    nw=[]
    for a,c,ty in((acc[0],cur[0],'RGBA'),(acc[1],cur[1],'FLOAT')):
      m=t.nodes.new('ShaderNodeMix'); m.data_type=ty; e=[x for x in m.inputs if x.enabled]; L.new(sep.outputs[i-1],e[0]); L.new(a,e[1]); L.new(c,e[2]); nw.append([x for x in m.outputs if x.enabled][0])
    acc=nw
hs=t.nodes.new('ShaderNodeHueSaturation'); L.new(acc[0],hs.inputs['Color']); mw=t.nodes.new('ShaderNodeMath'); mw.operation='MULTIPLY_ADD'; mw.inputs[1].default_value=-.42; mw.inputs[2].default_value=.95; L.new(wet.outputs['Fac'],mw.inputs[0]); L.new(mw.outputs[0],hs.inputs['Value']); L.new(hs.outputs[0],b.inputs['Base Color'])
rw=t.nodes.new('ShaderNodeMix'); rw.data_type='FLOAT'; e=[x for x in rw.inputs if x.enabled]; L.new(wet.outputs['Fac'],e[0]); L.new(acc[1],e[1]); e[2].default_value=.22; L.new([x for x in rw.outputs if x.enabled][0],b.inputs['Roughness'])
def sheet(x0,x1,z0,z1,st,name,hole=None,fine=1):
  X=np.arange(x0,x1+st/2,st); Z=np.arange(z0,z1+st/2,st); x,z=np.meshgrid(X,Z); nx,nz=len(X),len(Z); y=ground(x,z); mud=np.where((abs(x-C[0])<23.5)&(abs(z-C[1])<23.5),at('mud',x,z),0); w=abs(at('way',x,z)+.17*np.sin(x*1.1+z*.7)+.12*np.sin(z*1.7-x*.6+1)); n1=noise(x*.45,z*.45)*.6+noise(x*1.7+9,z*1.7)*.4
  want=[None,sm(.40,.62,n1),np.clip(sm(3.4,1.9,w+n1*1.2-.6)*.95+mud*.9,0,1),np.clip(sm(2.3,1.2,w+n1-.5)*1.0*sm(.05,.3,mud+n1*.35),0,1)]; dd=[tex(disp[i],x/r,-z/r)*a for i,(_,r,a) in enumerate(LAYER)]; h=dd[0]; W=[]
  for i in(1,2,3):
    a=sm(-.16,.16,(want[i]-.5)*1.15+(dd[i]-h)*4.); a=np.where(want[i]<=.01,0,np.where(want[i]>=.99,1,a)); h=h*(1-a)+dd[i]*a; W.append(a)
  y=y+h*fine; wet=np.clip(mud*.9+sm(2.2,1.,w)*.35,0,1)*np.clip(W[1]+W[2],0,1)*sm(.05,-.03,h)
  if hole: inside=(x>hole[0])&(x<hole[1])&(z>hole[2])&(z<hole[3]); y=np.where(inside,y-3,y)
  me=bpy.data.meshes.new(name); N=nx*nz; me.vertices.add(N); me.vertices.foreach_set('co',np.stack([x,-z,y],-1).astype('f4').ravel()); i=(np.arange(nz-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); F=np.stack([i,i+nx,i+nx+1,i+1],-1).astype('i4'); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,4,'i4')); me.update(calc_edges=True); me.shade_smooth()
  a=me.color_attributes.new('W','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.stack(W+[np.ones_like(h)],-1).astype('f4').ravel()); a=me.attributes.new('wet','FLOAT','POINT'); a.data.foreach_set('value',wet.astype('f4').ravel()); me.materials.append(gm); s.collection.objects.link(bpy.data.objects.new(name,me)); return x,z,y
fx,fz,fy=sheet(-12,32,-5,27,.02,'fine'); sheet(-15.9,31.9,-12.9,34.9,.08,'mid',(-11.7,31.7,-4.7,26.7)); sheet(C[0]-129,C[0]+129,C[1]-129,C[1]+129,.5,'far',(-15,31,-12,34),.6)
# rain left standing in the ruts and hollows
def soft(a,k): c=np.cumsum(np.pad(a,((k,k),(k,k)),'edge'),0); c=(c[2*k:]-np.vstack([np.zeros((1,c.shape[1])),c[:-2*k-1]])[:c.shape[0]-2*k])/(2*k+1); d=np.cumsum(c,1); return (d[:,2*k:]-np.hstack([np.zeros((d.shape[0],1)),d[:,:-2*k-1]])[:,:d.shape[1]-2*k])/(2*k+1)
lv=soft(fy,45)-.105+.03*noise(fx*.35,fz*.35); wa=abs(at('way',fx,fz)); lv=np.where((wa<2.6)|(at('mud',fx,fz)>.45),lv,fy-1); q=4; X,Z,Y=fx[::q,::q],fz[::q,::q],lv[::q,::q]; nz,nx=X.shape; lo=fy[::q,::q]-.02<Y
i=(np.arange(nz-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); F=np.stack([i,i+nx,i+nx+1,i+1],-1); F=F[lo.ravel()[F].any(1)&(Y.ravel()[F]>-.9).all(1)]; me=bpy.data.meshes.new('water'); me.from_pydata(np.stack([X,-Z,Y],-1).reshape(-1,3).tolist(),[],F.tolist()); me.shade_smooth(); wm=bpy.data.materials.new('water'); wm.use_nodes=True; t=wm.node_tree; b=principled(wm); b.inputs['Base Color'].default_value=(.035,.026,.014,1); b.inputs['Roughness'].default_value=.03; b.inputs['Alpha'].default_value=.80; b.inputs['IOR'].default_value=1.33; me.materials.append(wm); s.collection.objects.link(bpy.data.objects.new('water',me)); print('## water faces',len(F))
# the lake level
wp=bpy.data.meshes.new('lake'); wp.from_pydata([(-300,-300,-.03),(300,-300,-.03),(300,300,-.03),(-300,300,-.03)],[],[(0,1,2,3)]); wp.materials.append(wm); s.collection.objects.link(bpy.data.objects.new('lake',wp))
# ---------- plants
def spots(n,R,dens): # n tries inside a square R round the middle of the trail piece
  x=rng.uniform(-R,R,n)+C[0]; z=rng.uniform(-R,R,n)+C[1]; k=rng.random(n)<dens(x,z); return x[k],z[k]
grass=lambda x,z:at('grass',x,z); trail=lambda x,z:abs(at('way',x,z)); shady=lambda x,z:sm(.42,.58,noise(x*.14+3,z*.14+8)*.6+noise(x*.5,z*.5+20)*.4)
def plant(items,n,R,dens,lo,hi,lean=.15,sink=.02):
  x,z=spots(n,R,dens); k=rng.integers(0,len(items),len(x)); sc=rng.uniform(lo,hi,len(x))
  for i,it in enumerate(items): scatter(it,mats(x[k==i],z[k==i],sc[k==i],lean,sink),it.name+'_s%d'%rng.integers(1e6))
  return len(x)
g1,g2,fern,net=load('grass_medium_01'),load('grass_medium_02'),load('fern_02'),load('nettle_plant'); weed,cel,sor,shr=load('weed_plant_02'),load('celandine_01'),load('shrub_sorrel_01'),load('shrub_04'); br,rock,rock2=load('dry_branches_medium_01'),load('rock_moss_set_01'),load('rock_moss_set_02'); bark,root=load('bark_debris_01'),load('root_cluster_01')
g1=[x for x in g1 if x['size'][2]>.16]; net=[x for x in net if x['size'][2]>.09]
z_=lambda o:[round(x['size'][2],2) for x in o]; print('## heights',{n:z_(o) for n,o in dict(g1=g1,g2=g2,fern=fern,net=net,weed=weed,cel=cel,sor=sor,shr=shr,br=br,rock=rock).items()})
fit=lambda o,h:h/max(x['size'][2] for x in o); tot=0
near_=lambda r0,r1:(lambda x,z:sm(r1,r0,np.maximum(abs(x-C[0]-1),abs(z-C[1]))))
k=fit(g1,.62); tot+=plant(g1,150000,26,lambda x,z:grass(x,z)*(1-.72*shady(x,z))*sm(1.7,2.7,trail(x,z)+noise(x*2,z*2)*.8-.4)*.8,k*.6,k*1.25)
k=fit(g2,.74); tot+=plant(g2,110000,26,lambda x,z:grass(x,z)*(1-.6*shady(x,z))*sm(2.2,3.3,trail(x,z))*.62,k*.6,k*1.2)
tot+=plant(g1+g2,130000,60,lambda x,z:grass(x,z)*(np.maximum(abs(x-C[0]),abs(z-C[1]))>25)*.55,k*.7,k*1.4)
k=fit(fern,.62); tot+=plant(fern,30000,45,lambda x,z:(.25+.75*shady(x,z))*sm(2.3,3.2,trail(x,z))*sm(.1,.3,at('h',x,z))*.34,k*.55,k*1.3,.1)
k=fit(net,.6); tot+=plant(net,50000,40,lambda x,z:grass(x,z)*shady(x,z)*sm(2.3,3.4,trail(x,z))*.42,k*.55,k*1.2)
k=fit(sor,.40); tot+=plant(sor,18000,28,lambda x,z:sm(1.9,2.8,trail(x,z))*sm(.40,.62,noise(x*.3+40,z*.3))*.28,k*.6,k*1.2)
k=fit(weed,.26); tot+=plant(weed,30000,24,lambda x,z:sm(1.4,2.2,trail(x,z))*sm(.35,.7,noise(x*.6,z*.6+77))*.30,k*.5,k*1.2)
k=fit(cel,.17); tot+=plant(cel,30000,24,lambda x,z:sm(1.5,2.2,trail(x,z))*sm(.45,.7,noise(x*.4+12,z*.4))*.30,k*.6,k*1.3)
k=fit(shr,.95); tot+=plant(shr,2600,55,lambda x,z:sm(3.6,5,trail(x,z))*sm(.5,.7,noise(x*.2,z*.2+31))*.12,k*.5,k*1.2)
tot+=plant(br,2600,50,lambda x,z:sm(2,3.2,trail(x,z))*.12,.5,1.3,.08); tot+=plant(bark,9000,22,lambda x,z:sm(.9,2.,trail(x,z))*.25,.5,1.4,.2)
tot+=plant(rock+rock2,1500,55,lambda x,z:sm(3.1,4.2,trail(x,z))*.05,.25,.9,.25,.18)
# ---------- trees, each where the game has it
tr={0:load('island_tree_01'),1:load('tree_small_02')}; pines=[]
if os.path.exists(f'{SRC}/m/pine_tree_01/pine_tree_01.gltf'): pines=[x for x in load('pine_tree_01') if '_b_' in x.name]; print('## pines',[(x.name,[round(v,1) for v in x['size']],len(x.data.polygons)) for x in pines])
for k,o in tr.items(): print('## tree',k,[(x.name,[round(v,1) for v in x['size']],len(x.data.polygons)) for x in o])
dead=bpy.data.objects.new('dead',tr[1][0].data.copy()); import bmesh; bm=bmesh.new(); bm.from_mesh(dead.data); lf=[i for i,m in enumerate(dead.data.materials) if 'leaves' in m.name]; bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.material_index in lf],context='FACES'); bm.to_mesh(dead.data); bm.free()
for k,x,y,z,sc,yaw in D['trees']:
  if k==2: src=pines or [tr[1][0]]
  elif k==3: src=[dead]
  else: src=tr[k]
  it=random.choice(src) if k==2 else src[0]; m=Matrix.Translation((x,-z,y+.12*sc-.08*sc))@Matrix.Rotation(yaw,4,'Z')@Matrix.Scale(sc*(1 if k!=2 or not pines else 10.2/it['size'][2]),4); o=bpy.data.objects.new('T%d'%k,it.data); s.collection.objects.link(o); o.matrix_world=m
print('## plants',tot)
# ---------- light: the sun of the game and the sky photograph without its sun
S=Vector((D['sun'][0],-D['sun'][2],D['sun'][1])); sl=bpy.data.lights.new('sun','SUN'); sl.angle=math.radians(.6); sl.energy=13; sl.color=(1,.82,.60); so=bpy.data.objects.new('sun',sl); s.collection.objects.link(so); so.rotation_euler=S.to_track_quat('Z','Y').to_euler()
w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; t=w.node_tree; bg=next(n for n in t.nodes if n.type=='BACKGROUND'); e=t.nodes.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(f'{SRC}/h/kloofendal_38d_partly_cloudy_puresky.hdr'); cl=t.nodes.new('ShaderNodeMix'); cl.data_type='RGBA'; cl.blend_type='DARKEN'; q=[x for x in cl.inputs if x.enabled]; q[0].default_value=1; t.links.new(e.outputs[0],q[1]); q[2].default_value=(1.6,1.6,1.6,1); t.links.new([x for x in cl.outputs if x.enabled][0],bg.inputs[0]); bg.inputs[1].default_value=1.5
c=bpy.data.cameras.new('cam'); co=bpy.data.objects.new('cam',c); s.collection.objects.link(co); s.camera=co
s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.max_bounces=7; s.cycles.diffuse_bounces=4; s.cycles.transmission_bounces=4; s.cycles.transparent_max_bounces=40; s.cycles.sample_clamp_indirect=4; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True; s.cycles.adaptive_threshold=.03; s.render.use_persistent_data=True; s.cycles.caustics_reflective=s.cycles.caustics_refractive=False
s.cycles.debug_use_compact_bvh=True; s.render.use_persistent_data=False; bpy.ops.outliner.orphans_purge(do_recursive=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT,compress=False); print('## saved')
