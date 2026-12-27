import bpy, math, sys
from mathutils import Vector
SRC=sys.argv[1]; OUT=sys.argv[2]; RES=int(sys.argv[3]); SPP=int(sys.argv[4])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
sc=bpy.context.scene
for o in list(sc.objects):
    if o.type=='MESH' and any(m and m.name.startswith('mud') for m in o.data.materials): bpy.data.objects.remove(o)
meshes=[o for o in sc.objects if o.type=='MESH']
for o in meshes:
    mw=o.matrix_world.copy(); o.parent=None; o.matrix_world=mw
    o.data=o.data.copy()
pts=[o.matrix_world@Vector(c) for o in meshes for c in o.bound_box]
print('BOUNDS',[round(min(p[i] for p in pts),2) for i in range(3)],[round(max(p[i] for p in pts),2) for i in range(3)])

def build(m, base, metal=0.0, rough=0.5, wear=0.0, mud=1.0, grain=60, bump=0.15, vary=0.25, leather=False):
    nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    def val(sock,v):
        if isinstance(v,bpy.types.NodeSocket): L(v,sock)
        else: sock.default_value=v
    def math_(op,a,b=None,clamp=False):
        n=N('ShaderNodeMath'); n.operation=op; n.use_clamp=clamp; val(n.inputs[0],a)
        if b is not None: val(n.inputs[1],b)
        return n.outputs[0]
    def mix(f,a,b):
        n=N('ShaderNodeMix'); n.data_type='RGBA'; val(n.inputs[0],f); val(n.inputs[6],a); val(n.inputs[7],b); return n.outputs[2]
    geo=N('ShaderNodeNewGeometry'); pos=geo.outputs['Position']
    def noise(s,d=8,r=0.6):
        n=N('ShaderNodeTexNoise'); L(pos,n.inputs['Vector']); n.inputs['Scale'].default_value=s; n.inputs['Detail'].default_value=d; n.inputs['Roughness'].default_value=r; return n.outputs[0]
    def ramp(v,lo,hi): return math_('MULTIPLY',math_('SUBTRACT',v,lo),1/(hi-lo),True)
    c=(*base,1); dark=tuple(x*(1-vary) for x in base)+(1,); light=tuple(min(1,x*(1+vary)) for x in base)+(1,)
    col=mix(ramp(noise(2.2),0.35,0.65),dark,light)
    col=mix(ramp(noise(grain,3),0.45,0.75),col,c)
    mt=metal; rg=math_('ADD',rough,math_('MULTIPLY',math_('SUBTRACT',noise(9),0.5),0.45),True)
    if wear>0:
        bv=N('ShaderNodeBevel'); bv.inputs['Radius'].default_value=0.035; bv.samples=8
        dot=N('ShaderNodeVectorMath'); dot.operation='DOT_PRODUCT'; L(bv.outputs[0],dot.inputs[0]); L(geo.outputs['True Normal'],dot.inputs[1])
        edge=ramp(math_('SUBTRACT',1,dot.outputs['Value']),0.004,0.08)
        chips=math_('MULTIPLY',edge,ramp(noise(16,6,0.7),0.34,0.5),True)
        mapn=N('ShaderNodeMapping'); mapn.inputs['Scale'].default_value=(3,3,90); L(pos,mapn.inputs['Vector'])
        sn=N('ShaderNodeTexNoise'); sn.inputs['Scale'].default_value=1.0; sn.inputs['Detail'].default_value=2; L(mapn.outputs[0],sn.inputs['Vector'])
        scratch=math_('MULTIPLY',ramp(sn.outputs[0],0.62,0.68),ramp(noise(3),0.44,0.6),True)
        w=math_('MULTIPLY',math_('MAXIMUM',chips,scratch),wear,True)
        col=mix(w,col,(0.45,0.42,0.38,1)); mt=math_('MAXIMUM',metal,w)
        rust=math_('MULTIPLY',ramp(noise(5,10,0.75),0.62,0.70),ramp(noise(40),0.4,0.6),True)
        col=mix(math_('MULTIPLY',rust,wear),col,(0.19,0.055,0.012,1))
    if mud>0:
        z=N('ShaderNodeSeparateXYZ'); L(pos,z.inputs[0])
        h=math_('ADD',z.outputs['Z'],math_('MULTIPLY',math_('SUBTRACT',noise(3.5,12,0.75),0.5),1.5))
        caked=ramp(math_('SUBTRACT',0.86,h),0.0,0.14)
        speck=math_('MULTIPLY',ramp(math_('SUBTRACT',1.55,h),0.0,0.4),ramp(noise(22,4),0.62,0.66),True)
        md=math_('MULTIPLY',math_('MAXIMUM',caked,speck),mud,True)
        mudc=mix(ramp(noise(14,10),0.35,0.65),(0.055,0.03,0.012,1),(0.23,0.14,0.065,1))
        dust=math_('MULTIPLY',ramp(math_('SUBTRACT',2.0,h),0.0,1.2),0.18*mud)
        col=mix(dust,col,(0.33,0.23,0.13,1)); col=mix(md,col,mudc)
        rg=math_('MAXIMUM',rg,math_('MULTIPLY',md,0.92)); mt=math_('MULTIPLY',mt,math_('SUBTRACT',1,md))
    else: md=0.0
    bh=math_('MULTIPLY',noise(grain*1.6,4),0.3)
    if leather:
        vo=N('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=55; L(pos,vo.inputs['Vector']); bh=vo.outputs['Distance']
    if mud>0: bh=math_('ADD',bh,math_('MULTIPLY',md,math_('MULTIPLY',noise(30,8),3.0)))
    bn=N('ShaderNodeBump'); bn.inputs['Strength'].default_value=bump*2; bn.inputs['Distance'].default_value=0.02; val(bn.inputs['Height'],bh)
    p=N('ShaderNodeBsdfPrincipled'); out=N('ShaderNodeOutputMaterial')
    val(p.inputs['Base Color'],col); val(p.inputs['Metallic'],mt); val(p.inputs['Roughness'],rg); L(bn.outputs[0],p.inputs['Normal'])
    L(p.outputs[0],out.inputs[0])

SPEC={ 'paint':dict(base=(0.095,0.15,0.028),rough=0.3,wear=1.0,vary=0.3,bump=0.06),
 'rubber':dict(base=(0.012,0.012,0.013),rough=0.82,bump=0.35,grain=90,mud=0.9),
 'plastic':dict(base=(0.018,0.018,0.02),rough=0.6,bump=0.3,grain=120,wear=0.15),
 'frame':dict(base=(0.022,0.022,0.025),metal=0.7,rough=0.42,wear=0.7),
 'dark':dict(base=(0.035,0.035,0.04),metal=0.8,rough=0.42,wear=0.5),
 'rim':dict(base=(0.32,0.33,0.34),metal=1,rough=0.34,wear=0.4,mud=0.7),
 'steel':dict(base=(0.55,0.56,0.58),metal=1,rough=0.27,mud=0.5),
 'spring':dict(base=(0.5,0.08,0.01),metal=0.3,rough=0.42,wear=0.8),
 'hook':dict(base=(0.55,0.015,0.008),metal=0.3,rough=0.35,wear=1.0),
 'leather':dict(base=(0.16,0.058,0.018),rough=0.5,leather=True,bump=0.3,mud=0.2,vary=0.45),
 'canvas':dict(base=(0.27,0.2,0.09),rough=0.93,bump=0.5,grain=150,mud=0.3),
 'can':dict(base=(0.34,0.016,0.008),metal=0.35,rough=0.4,wear=1.0,mud=0.35),
 'canrib':dict(base=(0.22,0.01,0.006),metal=0.35,rough=0.4,wear=1.0,mud=0.35),
 'seam':dict(base=(0.012,0.018,0.006),rough=0.8) }
done=set()
for o in meshes:
    for m in o.data.materials:
        key=m.name.split('.')[0]
        if key in SPEC and m.name not in done: build(m,**SPEC[key]); done.add(m.name)
        elif key=='glass':
            p=m.node_tree.nodes.get('Principled BSDF')
            if p:
                p.inputs['Alpha'].default_value=1; p.inputs['Transmission Weight'].default_value=1; p.inputs['Roughness'].default_value=0.04; p.inputs['IOR'].default_value=1.01; p.inputs['Base Color'].default_value=(0.85,0.93,0.95,1)
# soften hard edges
for o in meshes:
    keys={m.name.split('.')[0] for m in o.data.materials}
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o
    if keys&{'paint','frame','dark','can','canvas','leather','plastic','rubber','canrib'}:
        b=o.modifiers.new('bev','BEVEL'); b.width=0.014; b.segments=2; b.limit_method='ANGLE'; b.angle_limit=math.radians(35)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(35))
# ground
bpy.ops.mesh.primitive_plane_add(size=80,location=(0,0,min(p.z for p in pts)-0.012))
g=bpy.context.object; g.name='ground'
gm=bpy.data.materials.new('soil'); gm.use_nodes=True; g.data.materials.append(gm)
build(gm,base=(0.17,0.10,0.045),rough=0.95,mud=0,grain=9,bump=1.0,vary=0.7)
import random; random.seed(7)
bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1); rock=bpy.context.object; rm=rock.data
for v in rm.vertices: v.co*=random.uniform(0.65,1.25)
rm.materials.append(gm); rock.location=(0,0,-20)
zg=g.location.z
for i in range(500):
    x,y=random.uniform(-9,9),random.uniform(-9,9)
    if abs(x)<2.6 and abs(y)<1.5: continue
    r=random.random()**3*0.14+0.012
    o=bpy.data.objects.new('r',rm); o.location=(x,y,zg+r*0.2); o.scale=(r,r,r*0.6); o.rotation_euler=(0,0,random.random()*6); sc.collection.objects.link(o)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True
nt=w.node_tree; bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord'); sep=nt.nodes.new('ShaderNodeSeparateXYZ'); cr=nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'],sep.inputs[0]); nt.links.new(sep.outputs['Z'],cr.inputs[0])
els=cr.color_ramp.elements; els[0].position=0.0; els[0].color=(0.75,0.55,0.38,1); els[1].position=0.45; els[1].color=(0.16,0.3,0.55,1)
nt.links.new(cr.outputs[0],bg.inputs['Color']); bg.inputs['Strength'].default_value=0.9
sun=bpy.data.lights.new('sun','SUN'); sun.energy=5.2; sun.color=(1,0.86,0.66); sun.angle=math.radians(3)
so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so); so.rotation_euler=(math.radians(52),0,math.radians(48))
cam=bpy.data.cameras.new('c'); cam.lens=80
co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co); sc.camera=co
target=Vector((0.05,0,1.42))
co.location=Vector((9.4,-8.0,3.9)); co.rotation_euler=(target-co.location).to_track_quat('-Z','Y').to_euler()
cam.dof.use_dof=True; cam.dof.focus_distance=(target-co.location).length-0.8; cam.dof.aperture_fstop=2.2
sc.render.engine='CYCLES'; sc.cycles.samples=SPP; sc.cycles.use_denoising=True
sc.render.resolution_x=RES; sc.render.resolution_y=int(RES*0.66)
sc.render.filepath=OUT; bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT.rsplit('.',1)[0]+'.blend')
