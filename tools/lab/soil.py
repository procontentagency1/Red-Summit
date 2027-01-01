# NOT IN THE GAME YET (step 1b waits for the speed work)
# python soil.py <mud|loose|litter> <scans> <out folder> : builds one square of ground as real shapes in Blender (Poly Haven scans, CC0, plus clods, leaves and twigs)
# and photographs colour, relief and openness apart, without any sunlight. The square joins itself on all sides. Scans: node names below, 2k: *_c.jpg colour, *_h.png height
import bpy,sys,os,math,random,numpy as np
from PIL import Image
KIND,SRC,OUT=sys.argv[-3:]; PX=1024; HI=2048
# size: metres across, as the painter lays it (1/k in trail.js). lum: linear brightness the painter expects, so the forest keeps its tone. tint: linear colour balance from target.jpg
K={'mud':dict(size=2.17,lum=.074,tint=(1.24,.97,.66),file='g0'),'loose':dict(size=2.78,lum=.110,tint=(1.30,.95,.60),file='g1'),'litter':dict(size=1.61,lum=.098,tint=(1.50,.90,.44),file='g3')}[KIND]
L=K['size']; seed={'mud':3,'loose':5,'litter':8}[KIND]; random.seed(seed); rng=np.random.default_rng(seed)
def scan(n,rep=1,turn=0):
  c=np.array(Image.open(f'{SRC}/{n}_c.jpg').convert('RGB').resize((HI//rep,)*2,3),'f4')/255; h=np.array(Image.open(f'{SRC}/{n}_h.png'),'f4'); h=h if h.ndim==2 else h[...,0]
  a,b=np.percentile(h,[1,99]); h=np.array(Image.fromarray((h-a)/(b-a)).resize((HI//rep,)*2,3)); c=np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
  return [np.tile(np.rot90(v,turn),(rep,rep)+(1,)*(v.ndim-2)) for v in (c,h)]
def noise(n): # joins itself: n waves across
  g=rng.random((n,n)).astype('f4'); u=np.arange(HI)/HI*n; i=u.astype(int); f=u-i; f=f*f*(3-2*f); a=g[i][:,i]; b=g[i][:,(i+1)%n]; c=g[(i+1)%n][:,i]; d=g[(i+1)%n][:,(i+1)%n]; x=f[None]; y=f[:,None]
  return (a*(1-x)+b*x)*(1-y)+(c*(1-x)+d*x)*y
fb=lambda n,o=4:sum(noise(n*2**k)*.5**k for k in range(o))/sum(.5**k for k in range(o)); sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
if KIND=='mud':
  c0,h0=scan('brown_mud_03',1); c1,h1=scan('brown_mud_02',2,1); m=sm(.42,.60,fb(4))[...,None]; lump=1-abs(2*fb(9,3)-1)*2.6; h=.040*h0+.014*h1+.026*np.clip(lump,0,1)+.014*fb(3,2)
  c=(c0*(1-m)+c1*1.25*m)*(.80+.40*sm(.25,.8,h/h.max()))[...,None]
elif KIND=='loose':
  c0,h0=scan('farm_soil',1); c1,h1=scan('forest_ground_04',1,1); m=sm(.50,.66,fb(5))[...,None]; h=.034*h0+.012*h1*m[...,0]+.020*fb(4,3); c=c0*1.5*(1-.7*m)+c1*.7*m
else:
  c0,h0=scan('dry_decay_leaves',1); c1,h1=scan('forest_leaves_04',1,1); m=sm(.52,.70,fb(4))[...,None]; h=.045*h0*(1-.6*m[...,0])+.020*h1*m[...,0]+.014*fb(3,2); c=c0*(1-.8*m)+c1*.5*m; c*=(.62+.7*fb(6))[...,None]
at=lambda a,x,y:a[(-np.asarray(y)/L*HI).astype(int)%HI,(np.asarray(x)/L*HI).astype(int)%HI]
# ---------- the shapes
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene; V=[];F=[];C=[]; nv=0
def add(v,f,col): # col alpha 0: coloured by the ground photograph under it
  global nv; V.append(v.astype('f4')); F.append(f+nv); C.append(np.broadcast_to(col,(len(v),4)).astype('f4')); nv+=len(v)
def everywhere(v,f,col):
  for a in(-L,0,L):
    for b in(-L,0,L):
      w=v+[a,b,0]
      if w[:,0].max()>-.2 and w[:,0].min()<L+.2 and w[:,1].max()>-.2 and w[:,1].min()<L+.2: add(w,f,col)
def sheet(nu,nv_): i=np.arange(nu*nv_).reshape(nv_,nu); q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); return q
G=1300; u=np.linspace(-.15,L+.15,G); X,Y=np.meshgrid(u,u); add(np.stack([X.ravel(),Y.ravel(),at(h,X.ravel(),Y.ravel())],1),sheet(G,G),(0,0,0,0))
def turn(a,b,c_): ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c_),math.sin(c_); return np.array([[cc,-sc,0],[sc,cc,0],[0,0,1]])@np.array([[cb,0,sb],[0,1,0],[-sb,0,cb]])@np.array([[1,0,0],[0,ca,-sa],[0,sa,ca]])
def clod(r):
  n=14; t=np.linspace(0,math.pi,n); p=np.linspace(0,2*math.pi,2*n); T,P=np.meshgrid(t,p); d=np.stack([np.sin(T)*np.cos(P),np.sin(T)*np.sin(P),np.cos(T)],-1).reshape(-1,3); k=1.
  for j in range(7): w=rng.normal(size=3)*random.uniform(1.5,4.5); k=k+.11*np.sin(d@w+random.random()*6)
  x,y=rng.random(2)*L; v=d*k[:,None]*r*rng.uniform([.8,.7,.5],[1.3,1.1,.8])@turn(0,0,random.random()*6).T; everywhere(v+[x,y,float(at(h,x,y))+r*random.uniform(-.25,.22)],sheet(n,2*n),(0,0,0,0))
def leaf(r,flat,tones):
  a,b=15,9; U,W=np.meshgrid(np.linspace(0,1,a),np.linspace(-1,1,b)); wide=random.uniform(.26,.42); half=wide*np.sin(np.pi*U**.82)**.85; x=(U-.5)*2*r; y=W*half*2*r; curl=random.uniform(.15,1.)*(1-flat); z=r*(curl*.9*(W*half)**2*4+curl*.35*(U-.5)**2*2*random.choice([-1,1])+.05*np.sin(W*9+U*14)*(1-flat))-r*.05*(abs(W)<.1)
  col=np.array(random.choice(tones)); g=(.75+.4*rng.random())*(1+.25*(abs(W)<.13)-.18*abs(W)+.16*np.sin(U*31+abs(W)*9)*.5+.25*(rng.random((b,a))-.5)); k=np.concatenate([col*g[...,None],np.ones((b,a,1))],-1).reshape(-1,4)
  v=np.stack([x,y,z],-1).reshape(-1,3)@turn(random.uniform(-.35,.35)*(1-flat),random.uniform(-.35,.35)*(1-flat),random.random()*6.3).T; px,py=rng.random(2)*L; under=at(h,px+v[:,0]*.7,py+v[:,1]*.7); v[:,2]+=under*flat+np.percentile(under,75)*(1-flat)+.0025; everywhere(v+[px,py,0],sheet(a,b),k)
def twig(l,r,tone):
  n=18; t=np.linspace(-.5,.5,n); px,py=rng.random(2)*L; a=random.random()*6.3; bend=random.uniform(-.25,.25); q=np.stack([t*l,bend*l*(t*t*2)+.012*l*np.cumsum(rng.normal(size=n))*.4,0*t],1)@turn(0,0,a).T; z=at(h,px+q[:,0],py+q[:,1]); z=np.convolve(np.pad(z,4,'edge'),np.ones(9)/9,'valid'); q[:,2]=z+r*.7
  d=np.gradient(q,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; side=np.cross(d,[0,0,1]); up=np.cross(side,d); A=np.linspace(0,2*math.pi,9); R_=r*(1-.45*(t+.5))*(1+.25*rng.random(n)); v=np.stack([q+(side*math.cos(w)+up*math.sin(w))*R_[:,None] for w in A],0).reshape(-1,3); g=.7+.6*rng.random((9*n,1)); everywhere(v+[px,py,0],sheet(n,9),np.concatenate([np.array(tone)*g,np.ones((9*n,1))],1))
brown=[(.17,.082,.030),(.11,.056,.024),(.22,.120,.045),(.075,.042,.020),(.15,.095,.040)]; wood=(.095,.066,.040)
if KIND=='mud': [clod(random.choice([.008,.012,.018,.026,.038])*random.uniform(.7,1.3)) for _ in range(260)]; [leaf(random.uniform(.016,.032),.9,[tuple(x*.62 for x in q) for q in brown]) for _ in range(26)]; [twig(random.uniform(.08,.3),random.uniform(.002,.005),wood) for _ in range(9)]
elif KIND=='loose': [clod(.006*2**random.uniform(0,2.6)) for _ in range(1500)]; [leaf(random.uniform(.016,.03),.6,brown) for _ in range(34)]; [twig(random.uniform(.08,.34),random.uniform(.002,.006),wood) for _ in range(22)]
else: [twig(random.uniform(.12,.5),random.uniform(.002,.007),wood) for _ in range(34)]; [leaf(random.uniform(.018,.042),random.uniform(.1,.8),brown) for _ in range(620)]; [twig(random.uniform(.06,.3),random.uniform(.0015,.004),wood) for _ in range(22)]
V=np.concatenate(V); F=np.concatenate(F); C=np.concatenate(C); m=bpy.data.meshes.new('g'); m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel()); m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel().astype('i4')); m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,4,dtype='i4')); m.polygons.foreach_set('loop_total',np.full(len(F),4,'i4')); m.update(calc_edges=True); m.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
m.color_attributes.new('col','FLOAT_COLOR','POINT').data.foreach_set('color',C.ravel()); o=bpy.data.objects.new('g',m); s.collection.objects.link(o)
# ---------- the camera looks straight down, every picture is light given off by the shape itself
cam=bpy.data.cameras.new('c'); cam.type='ORTHO'; cam.ortho_scale=L; co=bpy.data.objects.new('c',cam); co.location=(L/2,L/2,2); s.collection.objects.link(co); s.camera=co
s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=False; s.render.resolution_x=s.render.resolution_y=PX; s.view_settings.view_transform='Raw'; s.render.image_settings.file_format='OPEN_EXR'; s.render.image_settings.color_depth='32'; s.render.threads_mode='FIXED'; s.render.threads=int(os.environ.get('CORES',4)); s.cycles.max_bounces=0
pic=bpy.data.images.new('c',HI,HI,float_buffer=True,alpha=False); pic.colorspace_settings.name='Non-Color'; q=np.ones((HI,HI,4),'f4'); q[...,:3]=c[::-1]; pic.pixels.foreach_set(q.ravel())
def shot(name,make,n):
  mt=bpy.data.materials.new(name); mt.use_nodes=True; t=mt.node_tree; t.nodes.clear(); e=t.nodes.new('ShaderNodeEmission'); w=t.nodes.new('ShaderNodeOutputMaterial'); t.links.new(e.outputs[0],w.inputs[0]); N=lambda k,**a:(lambda x:([setattr(x,i,j) for i,j in a.items()],x)[1])(t.nodes.new(k)); t.links.new(make(N,t.links),e.inputs[0]); m.materials.clear(); m.materials.append(mt)
  s.cycles.samples=n; f=f'{OUT}/_{KIND}_{name}.exr'; s.render.filepath=f; bpy.ops.render.render(write_still=True); i=bpy.data.images.load(f); i.colorspace_settings.name='Non-Color'; a=np.empty(PX*PX*4,'f4'); i.pixels.foreach_get(a); os.remove(f); return a.reshape(PX,PX,4)[::-1,:,:3]
def colour(N,l):
  g=N('ShaderNodeNewGeometry'); d=N('ShaderNodeVectorMath',operation='SCALE'); d.inputs['Scale'].default_value=1/L; l.new(g.outputs['Position'],d.inputs[0]); i=N('ShaderNodeTexImage',image=pic); l.new(d.outputs[0],i.inputs[0]); a=N('ShaderNodeAttribute',attribute_name='col'); x=N('ShaderNodeMix',data_type='RGBA'); l.new(a.outputs['Alpha'],x.inputs[0]); l.new(i.outputs[0],x.inputs[6]); l.new(a.outputs['Color'],x.inputs[7]); return x.outputs[2]
def normal(N,l): g=N('ShaderNodeNewGeometry'); d=N('ShaderNodeVectorMath',operation='MULTIPLY_ADD'); d.inputs[1].default_value=d.inputs[2].default_value=(.5,.5,.5); l.new(g.outputs['Normal'],d.inputs[0]); return d.outputs[0]
def height(N,l): g=N('ShaderNodeNewGeometry'); d=N('ShaderNodeSeparateXYZ'); l.new(g.outputs['Position'],d.inputs[0]); return d.outputs[2]
def openness(N,l): a=N('ShaderNodeAmbientOcclusion',samples=12); a.inputs['Distance'].default_value=.14; return a.outputs['AO']
c=shot('c',colour,24); n=shot('n',normal,24)*2-1; z=shot('h',height,12)[...,0]; ao=shot('o',openness,20)[...,0]
# ---------- colour to the brightness and balance of the target, relief to the strength the painter expects
Y=c@np.array([.3,.6,.1],'f4'); g=Y[...,None]*np.array(K['tint'],'f4'); c=c*.45+g*.55; c*=K['lum']/(c@np.array([.3,.6,.1])).mean(); c=np.clip(c,0,1); a,b=np.percentile(z,[2,98]); z=np.clip((z-a)/(b-a),0,1)
print(KIND,'relief cm',round((b-a)*100,1),'slope',n[...,:2].std().round(3),'open',ao.mean().round(3),np.percentile(ao,[2,50]).round(2),'spread',(Y.std()/Y.mean()).round(2)); n=n[...,:2]*min(1,.31/n[...,:2].std())
b8=lambda x:(np.clip(x,0,1)*255+.5).astype('u1'); srgb=np.where(c<=.0031308,c*12.92,1.055*np.maximum(c,1e-6)**(1/2.4)-.055)
Image.fromarray(np.dstack([b8(srgb),b8(.3+.7*ao)]),'RGBA').save(f'{OUT}/t_{K["file"]}.webp',quality=84,alpha_quality=80,method=6); Image.fromarray(np.dstack([b8(n*.5+.5),b8(z)])).save(f'{OUT}/t_{K["file"]}_n.jpg',quality=90,subsampling=0)
