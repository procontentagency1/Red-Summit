import bpy, math, random, sys
import numpy as np
from mathutils import Vector, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
random.seed(3); rng=np.random.default_rng(5)
S=512
def image(name,rgba):
    i=bpy.data.images.new(name,S,S,alpha=True); i.pixels.foreach_set(rgba.astype(np.float32).ravel()); i.pack(); return i
yy,xx=np.mgrid[0:S,0:S]/S
def stroke(a,x0,y0,x1,y1,w,col):
    dx,dy=x1-x0,y1-y0; l2=dx*dx+dy*dy
    lo=[max(0,int((min(x0,x1)-w)*S)),max(0,int((min(y0,y1)-w)*S))]; hi=[min(S,int((max(x0,x1)+w)*S)+2),min(S,int((max(y0,y1)+w)*S)+2)]
    X=xx[lo[1]:hi[1],lo[0]:hi[0]]; Y=yy[lo[1]:hi[1],lo[0]:hi[0]]
    t=np.clip(((X-x0)*dx+(Y-y0)*dy)/l2,0,1); d=np.hypot(X-x0-t*dx,Y-y0-t*dy)
    m=d<w*(1-0.6*t); a[lo[1]:hi[1],lo[0]:hi[0]][m]=(*col,1)
def needles():
    a=np.zeros((S,S,4)); a[...,:3]=(0.11,0.2,0.08)
    stroke(a,0.02,0.5,0.95,0.5,0.014,(0.2,0.13,0.07))
    for i in range(520):
        t=rng.random()*0.95+0.02; side=1 if i%2 else -1; ln=(1-t*0.75)*0.36*(0.5+0.5*rng.random())
        k=0.7+rng.random()*0.75
        stroke(a,t,0.5,min(0.99,t+ln*0.55),0.5+side*ln,0.009,(0.12*k,0.27*k,0.11*k))
    return image('needles',a)
def leaves():
    a=np.zeros((S,S,4)); a[...,:3]=(0.2,0.3,0.07)
    for i in range(330):
        r=0.45*math.sqrt(rng.random()); an=rng.random()*math.tau; cx,cy=0.5+r*math.cos(an),0.5+r*math.sin(an)
        th=rng.random()*math.tau; c,s=math.cos(th),math.sin(th); L=0.035+rng.random()*0.025
        X=(xx-cx)*c+(yy-cy)*s; Y=-(xx-cx)*s+(yy-cy)*c
        m=(X/L)**2+(Y/(L*0.52))**2<1; k=0.65+rng.random()*0.8
        a[m]=(min(1,0.27*k),min(1,0.41*k),0.09*k,1); a[m&(np.abs(Y)<0.0025)]=(min(1,0.4*k),min(1,0.55*k),0.14*k,1)
    return image('leaves',a)
def bark():
    base=np.repeat(rng.random((16,S//8)),32,0); base=np.repeat(base,8,1)[:S,:S]
    v=0.6+0.55*base+0.2*rng.random((S,S))
    a=np.ones((S,S,4)); a[...,0]=0.27*v; a[...,1]=0.18*v; a[...,2]=0.11*v
    return image('bark',np.clip(a,0,1))
def mat(n,img):
    m=bpy.data.materials.new(n); m.use_nodes=True; nt=m.node_tree; p=nt.nodes['Principled BSDF']
    t=nt.nodes.new('ShaderNodeTexImage'); t.image=img; nt.links.new(t.outputs['Color'],p.inputs['Base Color'])
    if n!='bark': nt.links.new(t.outputs['Alpha'],p.inputs['Alpha'])
    p.inputs['Roughness'].default_value=0.9; return m
MN,ML,MB=mat('needles',needles()),mat('leaves',leaves()),mat('bark',bark())
class Mesh:
    def __init__(s): s.v=[]; s.f=[]; s.uv=[]; s.m=[]; s.n=[]
    def quad(s,pts,uvs,m,normals):
        b=len(s.v); s.v+=pts; s.f.append(tuple(range(b,b+len(pts)))); s.uv.append(uvs); s.m.append(m); s.n+=normals
    def trunk(s,r0,r1,h,n=10):
        for i in range(n):
            a,b=i*math.tau/n,(i+1)*math.tau/n
            d=[Vector((math.cos(t),math.sin(t),0)) for t in (a,b)]
            s.quad([d[0]*r0+Vector((0,0,-0.2)),d[1]*r0+Vector((0,0,-0.2)),d[1]*r1+Vector((0,0,h)),d[0]*r1+Vector((0,0,h))],
                   [(i*2/n,0),((i+1)*2/n,0),((i+1)*2/n,h/1.5),(i*2/n,h/1.5)],2,[d[0],d[1],d[1],d[0]])
    def make(s,name):
        me=bpy.data.meshes.new(name); me.from_pydata(s.v,[],s.f)
        for m in (MN,ML,MB): me.materials.append(m)
        uv=me.uv_layers.new(name='UVMap'); i=0
        for p,u,m in zip(me.polygons,s.uv,s.m):
            p.material_index=m; p.use_smooth=True
            for c in u: uv.data[i].uv=c; i+=1
        me.normals_split_custom_set_from_vertices([v.normalized() for v in s.n])
        o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); print('TREE',name,len(s.f))
def pine():
    t=Mesh(); t.trunk(0.26,0.06,5.2)
    for k in range(13):
        z=0.9+k*0.34; L=2.0*(1-k/15.5); n=9 if k<8 else 6
        for i in range(n):
            a=i*math.tau/n+k*2.4+random.uniform(-0.2,0.2)
            out=Vector((math.cos(a),math.sin(a),0)); side=Vector((-out.y,out.x,0))
            l=L*random.uniform(0.8,1.15); w=l*0.33; base=Vector((0,0,z+random.uniform(-0.1,0.1)))
            tip=base+out*l+Vector((0,0,-l*0.32)); tilt=Vector((0,0,w*0.35))
            nrm=(out+Vector((0,0,0.9))).normalized()
            t.quad([base-side*w-tilt,tip-side*w-tilt,tip+side*w+tilt,base+side*w+tilt],[(0,0),(1,0),(1,1),(0,1)],0,[nrm]*4)
    for i in range(3):
        a=i*math.pi/3; d=Vector((math.cos(a),math.sin(a),0))*0.45
        t.quad([Vector((0,0,4.7))-d,Vector((0,0,4.7))+d,Vector((0,0,6.0))+d,Vector((0,0,6.0))-d],[(0,1),(0,0),(1,0),(1,1)],0,[Vector((0,0,1))]*4)
    t.make('pine')
def cards(t,center,R,n,size):
    c=Vector(center)
    for i in range(n):
        d=Vector((random.gauss(0,1),random.gauss(0,1),random.gauss(0,1))).normalized()
        p=c+d*R*random.uniform(0.55,1.0)
        a=d.orthogonal().normalized(); b=d.cross(a)
        M=Matrix.Rotation(random.uniform(0,6.3),3,d); a=M@a; b=M@b
        s=size*random.uniform(0.75,1.2); nrm=(d+Vector((0,0,0.5))).normalized()
        t.quad([p-a*s-b*s,p+a*s-b*s,p+a*s+b*s,p-a*s+b*s],[(0,0),(1,0),(1,1),(0,1)],1,[nrm]*4)
def broad():
    t=Mesh(); t.trunk(0.34,0.14,2.8)
    for c,r in [((0,0,3.6),1.3),((1.0,0.2,3.0),0.85),((-0.95,-0.3,3.1),0.9),((0.15,0.95,3.3),0.8),((-0.1,-0.9,3.4),0.8),((0.2,0,4.6),0.85)]:
        cards(t,c,r,int(34*r),0.55)
    t.make('broad')
def bush():
    t=Mesh()
    for c,r in [((0,0,0.35),0.5),((0.45,0.1,0.25),0.32),((-0.4,-0.15,0.28),0.36)]: cards(t,c,r,14,0.3)
    t.make('bush')
pine(); broad(); bush()
bpy.ops.export_scene.gltf(filepath=sys.argv[1],export_image_format='AUTO')
