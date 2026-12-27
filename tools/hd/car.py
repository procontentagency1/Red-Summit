# an original rugged 4x4: +X forward, +Z up, +Y left; hubs at x=+-1.5, y=+-1.08, z=0.6, tyre radius 0.61
import bpy, bmesh, math, sys, random
from mathutils import Vector, Matrix
random.seed(5)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
src=open(sys.argv[1]).read()                       # reuse the material builder of the first jeep
exec(src[src.index('def build('):src.index("SPEC={")])
SPEC={'paint':dict(base=(0.006,0.19,0.23),rough=0.26,wear=0.55,vary=0.1,bump=0.03,mud=0.0),
 'cream':dict(base=(0.78,0.66,0.42),rough=0.34,wear=0.4,vary=0.08,bump=0.03,mud=0.0),
 'rubber':dict(base=(0.014,0.013,0.013),rough=0.85,bump=0.4,grain=80,mud=0.45),
 'plastic':dict(base=(0.02,0.02,0.023),rough=0.58,bump=0.3,grain=120,mud=0.0),
 'frame':dict(base=(0.025,0.026,0.03),metal=0.7,rough=0.34,wear=0.4,mud=0.0),
 'bronze':dict(base=(0.56,0.30,0.09),metal=1,rough=0.3,wear=0.3,mud=0.25,vary=0.12),
 'steel':dict(base=(0.62,0.63,0.65),metal=1,rough=0.22,mud=0.0,vary=0.1),
 'spring':dict(base=(0.85,0.34,0.01),metal=0.3,rough=0.34,wear=0.4,mud=0.2),
 'red':dict(base=(0.6,0.018,0.008),metal=0.3,rough=0.3,wear=0.6,mud=0.0),
 'leather':dict(base=(0.25,0.082,0.022),rough=0.45,leather=True,bump=0.3,mud=0.0,vary=0.4),
 'canvas':dict(base=(0.34,0.27,0.13),rough=0.93,bump=0.5,grain=150,mud=0.0),
}
MAT={}
def mat(k):
    if k not in MAT:
        m=bpy.data.materials.new(k); m.use_nodes=True; MAT[k]=m
        if k in SPEC: build(m,**SPEC[k])
        else:
            p=m.node_tree.nodes['Principled BSDF']
            col={'lamp':(1,0.93,0.72),'tail':(0.9,0.02,0.01),'amber':(1,0.35,0.0),'glass':(0.55,0.75,0.8)}[k]
            p.inputs['Base Color'].default_value=(*col,1)
            if k=='glass': p.inputs['Alpha'].default_value=0.25; p.inputs['Roughness'].default_value=0.03; p.inputs['Metallic'].default_value=0.3
            else: p.inputs['Emission Color'].default_value=(*col,1); p.inputs['Emission Strength'].default_value=1.6 if k!='tail' else 1.0
    return MAT[k]
parts=[]
def keep(o,m,group='body',smooth=35):
    o.data.materials.clear(); o.data.materials.append(mat(m)); o['group']=group
    for f in o.data.polygons: f.use_smooth=True
    parts.append(o); return o
def mesh(name,verts,faces,m,group='body',bevel=0.0,seg=2):
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
    bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o)
    keep(o,m,group)
    if bevel: b=o.modifiers.new('b','BEVEL'); b.width=bevel; b.segments=seg; b.limit_method='ANGLE'; b.angle_limit=math.radians(32)
    return o
def prism(pts,y0,y1,m,bevel=0.04,group='body',name='prism'):
    "side profile (x,z) pushed from y0 to y1"
    n=len(pts); V=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts]
    F=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    return mesh(name,V,F,m,group,bevel,3)
def box(c,size,m,bevel=0.02,rot=(0,0,0),group='body'):
    sx,sy,sz=[s/2 for s in size]
    V=[(x,y,z) for x in (-sx,sx) for y in (-sy,sy) for z in (-sz,sz)]
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o=mesh('box',V,F,m,group,min(bevel,min(size)*0.45),3); o.location=c; o.rotation_euler=rot; return o
def cyl(a,b,r,m,seg=20,bevel=0.008,group='body',r2=None):
    a,b=Vector(a),Vector(b); d=b-a
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=seg,radius1=r,radius2=r if r2 is None else r2,depth=d.length)
    me=bpy.data.meshes.new('cyl'); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('cyl',me); sc.collection.objects.link(o); keep(o,m,group)
    o.location=(a+b)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    if bevel: bv=o.modifiers.new('b','BEVEL'); bv.width=bevel; bv.segments=2; bv.limit_method='ANGLE'; bv.angle_limit=math.radians(50)
    return o
def tube(pts,r,m,group='body',closed=False,round_=True):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=3; cu.use_fill_caps=True
    if round_ and len(pts)>2:  # soften the corners
        out=[] 
        n=len(pts)
        for i,p in enumerate(pts):
            p=Vector(p)
            if not closed and i in (0,n-1): out.append(p); continue
            a=Vector(pts[i-1]); b=Vector(pts[(i+1)%n]); k=min(0.12,(a-p).length*0.4,(b-p).length*0.4)
            pa=p+(a-p).normalized()*k; pb=p+(b-p).normalized()*k
            out+= [pa, pa*0.25+p*0.5+pb*0.25, pb]
        pts=out
    s=cu.splines.new('POLY'); s.points.add(len(pts)-1)
    for i,p in enumerate(pts): s.points[i].co=(*p,1)
    s.use_cyclic_u=closed
    o=bpy.data.objects.new('t',cu); sc.collection.objects.link(o); cu.materials.append(mat(m)); o['group']=group; parts.append(o); return o
def torus(c,R,r,m,axis='x',group='body',seg=28):
    pts=[]
    for i in range(seg):
        a=i/seg*math.tau; u,v=math.cos(a)*R,math.sin(a)*R
        pts.append((c[0],c[1]+u,c[2]+v) if axis=='x' else (c[0]+u,c[1],c[2]+v) if axis=='y' else (c[0]+u,c[1]+v,c[2]))
    return tube(pts,r,m,group,closed=True,round_=False)
def arch(cx,y0,y1,r0,r1,a0,a1,m,n=18,cz=0.6):
    V=[];F=[]
    for i in range(n+1):
        a=math.radians(a0+(a1-a0)*i/n)
        for r,y in ((r0,y0),(r1,y0),(r1,y1),(r0,y1)): V.append((cx+math.cos(a)*r,y,cz+math.sin(a)*r))
    for i in range(n):
        k=i*4
        for j in range(4): F.append((k+j,k+(j+1)%4,k+4+(j+1)%4,k+4+j))
    F+= [(0,3,2,1),(n*4,n*4+1,n*4+2,n*4+3)]
    return mesh('arch',V,F,m,'body',0.022,2)

def cut(x,r=0.76,z=0.6,a0=0,a1=180,n=10):   # half circle of a wheel arch, front to back
    return [(x+math.cos(math.radians(a0+(a1-a0)*i/n))*r, z+math.sin(math.radians(a0+(a1-a0)*i/n))*r) for i in range(n+1)]
BOT=0.74
# ---- body sides: one flowing profile with both wheel arches cut out ----
side=[(-2.12,BOT+0.1),(-2.14,1.5),(-2.02,1.6),(-0.62,1.62),(-0.46,1.44),(0.38,1.43),(0.56,1.64),(0.72,1.66),(0.72,BOT)]
rear_arch=[(p[0],max(p[1],BOT)) for p in cut(-1.5)]
side+=list(rear_arch)
for s in (1,-1):
    prism(side,s*0.86,s*0.74,'paint',0.045)
    # front flank under the hood
    fr=[(0.7,BOT),(0.7,1.5),(2.18,1.38),(2.24,1.2),(2.24,BOT+0.14)]+[(p[0],max(p[1],BOT)) for p in cut(1.5)]
    prism(fr,s*0.66,s*0.56,'paint',0.03)
    # flat fender tops and black flares
    prism([(0.66,1.36),(0.7,1.46),(2.12,1.38),(2.26,1.22),(2.14,1.24),(2.02,1.3),(0.8,1.34)],s*1.1,s*0.62,'paint',0.035)
    for x in (1.5,-1.5):
        arch(x,s*1.24,s*0.84,0.75,0.86,18 if x>0 else 8,172 if x<0 else 162,'plastic')
        for k in range(7):
            a=math.radians(30+k*20); cyl((x+math.cos(a)*0.81,s*1.235,0.6+math.sin(a)*0.81),(x+math.cos(a)*0.81,s*1.26,0.6+math.sin(a)*0.81),0.018,'steel',8,0.004)
    # door seam, handle, hinges
    tube([(0.52,s*0.866,1.5),(0.5,s*0.866,0.86),(-0.62,s*0.866,0.86),(-0.68,s*0.866,1.5)],0.009,'plastic')
    box((-0.42,s*0.88,1.28),(0.18,0.035,0.05),'steel',0.015)
    for z in (1.02,1.3): box((0.56,s*0.875,z),(0.09,0.03,0.07),'frame',0.01)
    # stripe along the flank
    box((-1.05,s*0.866,1.47),(0.78,0.012,0.07),'cream',0.004); box((0.0,s*0.866,1.05),(0.88,0.012,0.07),'cream',0.004)
    # side step
    tube([(0.82,s*0.82,0.76),(0.72,s*1.06,0.66),(-0.72,s*1.06,0.66),(-0.82,s*0.82,0.76)],0.055,'frame')
    box((0,s*1.06,0.715),(1.05,0.12,0.025),'steel',0.008)
    # mirror
    tube([(0.66,s*0.86,1.62),(0.74,s*1.06,1.72),(0.74,s*1.1,1.78)],0.022,'frame')
    box((0.72,s*1.14,1.84),(0.09,0.2,0.24),'plastic',0.05); box((0.672,s*1.14,1.84),(0.012,0.16,0.19),'steel',0.004)
    # indicators and tail lights
    box((2.245,s*0.72,1.02),(0.04,0.14,0.08),'amber',0.015,group='lamps')
    box((-2.16,s*0.73,1.33),(0.05,0.14,0.26),'plastic',0.03); box((-2.19,s*0.73,1.36),(0.03,0.09,0.13),'tail',0.012,group='tail')
    box((-2.19,s*0.73,1.24),(0.03,0.09,0.06),'amber',0.01,group='tail')
    # red mud flap
    box((-2.14,s*1.05,0.55),(0.045,0.38,0.36),'plastic',0.012); box((-2.17,s*1.05,0.55),(0.012,0.24,0.09),'red',0.004)
# floor, firewall, tailgate, sills
box((-0.7,0,BOT+0.06),(2.85,1.5,0.1),'plastic')
box((0.68,0,1.2),(0.12,1.5,0.9),'paint',0.03)
box((-2.08,0,1.19),(0.14,1.5,0.82),'paint',0.05)
box((-2.165,0,1.19),(0.03,1.16,0.56),'paint',0.02)
# hood: domed, with a raised middle and latches
prism([(0.66,1.42),(0.66,1.68),(0.95,1.69),(2.0,1.58),(2.2,1.47),(2.22,1.34),(1.6,1.34)],-0.63,0.63,'paint',0.09)
prism([(0.85,1.66),(0.95,1.735),(1.82,1.645),(1.95,1.57),(1.7,1.55)],-0.28,0.28,'paint',0.05)
for s in (1,-1):
    for x in (1.0,1.12,1.24): box((x,s*0.44,1.665-(x-1.0)*0.105),(0.05,0.2,0.025),'plastic',0.008,rot=(0,0.105,0))
    cyl((1.95,s*0.5,1.565),(1.97,s*0.5,1.62),0.028,'steel',10)
# nose: face, grille with level slats, round headlamps
box((2.17,0,1.12),(0.14,1.3,0.62),'paint',0.07)
box((2.235,0,1.16),(0.04,0.7,0.36),'plastic',0.03)
for i,z in enumerate((1.03,1.11,1.19,1.27)): box((2.262,0,z),(0.025,0.62,0.028),'steel',0.01)
box((2.255,0,1.385),(0.035,0.74,0.045),'cream',0.012)
for s in (1,-1):
    cyl((2.19,s*0.5,1.22),(2.27,s*0.5,1.22),0.165,'frame',28,0.015)
    torus((2.275,s*0.5,1.22),0.138,0.024,'steel')
    cyl((2.262,s*0.5,1.22),(2.292,s*0.5,1.22),0.118,'lamp',28,0.014,group='lamps')
# front bumper, winch, hooks, hoop
prism([(2.24,0.72),(2.24,0.94),(2.4,0.96),(2.5,0.86),(2.46,0.72)],-0.98,0.98,'frame',0.035)
box((2.3,0,0.66),(0.1,0.85,0.14),'steel',0.03,rot=(0,-0.35,0))
cyl((2.4,-0.26,1.03),(2.4,0.26,1.03),0.075,'steel',20)
for y in (-0.3,0.3): box((2.4,y,1.02),(0.17,0.07,0.17),'frame',0.02)
for i in range(9): torus((2.4,-0.2+i*0.05,1.03),0.078,0.012,'frame','y',seg=14)
for s in (1,-1):
    torus((2.52,s*0.55,0.82),0.065,0.024,'red','z',seg=14)
    box((2.45,s*0.82,0.86),(0.07,0.18,0.1),'plastic',0.02); box((2.49,s*0.82,0.86),(0.02,0.12,0.06),'lamp',0.008,group='lamps')
tube([(2.42,-0.6,0.92),(2.52,-0.55,1.34),(2.52,0.55,1.34),(2.42,0.6,0.92)],0.04,'frame')
# rear bumper and hitch
box((-2.24,0,0.82),(0.2,1.9,0.18),'frame',0.035); cyl((-2.34,0,0.82),(-2.46,0,0.82),0.05,'steel')
# windshield frame, glass, wipers
ws=[(0.66,-0.82,1.66),(0.46,-0.78,2.36),(0.46,0.78,2.36),(0.66,0.82,1.66)]
tube(ws,0.055,'paint',closed=True)
mesh('glass',[(0.655,-0.77,1.7),(0.47,-0.73,2.31),(0.47,0.73,2.31),(0.655,0.77,1.7)],[(0,1,2,3)],'glass','glass')
for y in (-0.35,0.3): tube([(0.69,y,1.69),(0.62,y+0.28,1.93)],0.01,'plastic')
# cream roof over the seats
prism([(0.5,2.36),(0.45,2.44),(0.2,2.5),(-0.6,2.5),(-0.68,2.43),(-0.66,2.37)],-0.86,0.86,'cream',0.045)
# roll cage
for s in (1,-1):
    tube([(-0.62,s*0.8,1.5),(-0.64,s*0.76,2.4),(-1.85,s*0.74,2.36),(-2.03,s*0.8,1.56)],0.048,'frame')
    tube([(-0.64,s*0.76,2.36),(-1.95,s*0.8,1.6)],0.032,'frame')
for x,z in ((-0.64,2.4),(-1.3,2.38),(-1.85,2.36)): tube([(x,-0.76,z),(x,0.76,z)],0.038,'frame')
tube([(-0.62,-0.78,2.0),(-0.62,0.78,2.0)],0.032,'frame')
# roof rack with gear
tube([(-0.7,-0.68,2.5),(-1.82,-0.68,2.47),(-1.82,0.68,2.47),(-0.7,0.68,2.5)],0.022,'frame',closed=True)
for y in (-0.45,-0.22,0.0,0.22,0.45): box((-1.26,y,2.43),(1.12,0.045,0.02),'frame',0.006)
for y in (-0.46,-0.22):
    box((-1.5,y,2.6),(0.5,0.19,0.3),'red',0.06)
    box((-1.5,y,2.77),(0.14,0.1,0.05),'red',0.015); cyl((-1.3,y,2.74),(-1.3,y,2.8),0.032,'frame',10)
    for dz in (2.55,2.65): box((-1.5,y,dz),(0.36,0.2,0.022),'frame',0.006)
cyl((-1.02,-0.05,2.56),(-1.02,0.62,2.56),0.13,'canvas',20,0.04)
for y in (0.1,0.46): torus((-1.02,y,2.56),0.134,0.016,'leather','y',seg=18)
box((-1.55,0.36,2.57),(0.42,0.46,0.24),'leather',0.09)
# light bar
box((0.42,0,2.56),(0.12,1.36,0.14),'frame',0.035)
for y in (-0.5,-0.17,0.17,0.5):
    box((0.49,y,2.56),(0.03,0.24,0.1),'lamp',0.015,group='lamps'); torus((0.5,y,2.56),0.0,0.001,'frame')
# interior: seats, dash, wheel
for y in (-0.36,0.36):
    box((-0.3,y,1.08),(0.5,0.52,0.2),'leather',0.09)
    box((-0.6,y,1.5),(0.17,0.5,0.74),'leather',0.08,rot=(0,-0.18,0))
    box((-0.7,y,1.99),(0.13,0.28,0.22),'leather',0.07)
    for dy in (-0.21,0.21): box((-0.55,y+dy,1.5),(0.16,0.09,0.6),'leather',0.04,rot=(0,-0.18,0))
box((0.5,0,1.5),(0.26,1.45,0.2),'plastic',0.07)
torus((0.2,0.36,1.62),0.17,0.028,'plastic','x'); cyl((0.21,0.36,1.62),(0.5,0.36,1.48),0.03,'frame')
for dz,dy in ((0.0,0.16),(0.0,-0.16),(-0.16,0.0)): tube([(0.2,0.36,1.62),(0.2,0.36+dy,1.62+dz)],0.016,'frame')
for y in (-0.5,-0.25): cyl((0.36,y,1.55),(0.38,y,1.55),0.07,'steel',18)
tube([(-0.05,0.02,0.82),(-0.12,0.02,1.22)],0.022,'steel'); cyl((-0.12,0.02,1.2),(-0.12,0.02,1.28),0.05,'red',14)
# spare wheel is added after the wheel is made; snorkel, antenna, pennant
tube([(1.35,-0.62,1.42),(1.3,-0.74,1.56),(0.85,-0.82,1.7),(0.68,-0.9,1.75),(0.5,-0.88,2.4)],0.058,'plastic')
box((0.52,-0.88,2.48),(0.2,0.14,0.14),'plastic',0.05)
cyl((-2.02,0.82,1.6),(-2.2,0.86,2.95),0.011,'frame',8,0)
mesh('flag',[(-2.19,0.859,2.92),(-2.62,0.87,2.82),(-2.175,0.857,2.7)],[(0,1,2)],'red')
# axles, differentials, coil springs, shocks, exhaust
for x in (1.5,-1.5):
    cyl((x,-0.95,0.6),(x,0.95,0.6),0.07,'frame')
    cyl((x-0.16,0,0.6),(x+0.16,0,0.6),0.19,'frame',24,0.08)
    for s in (1,-1):
        pts=[(x+math.cos(i/10*math.tau)*0.1,s*0.62+math.sin(i/10*math.tau)*0.1,0.66+i/60*0.34) for i in range(61)]
        tube(pts,0.026,'spring',round_=False)
        tube([(x+0.18,s*0.74,0.62),(x+0.1,s*0.66,1.02)],0.035,'steel')
tube([(0.6,-0.45,0.68),(-1.0,-0.5,0.68),(-1.2,-0.62,0.82),(-2.3,-0.62,0.72)],0.055,'frame')
cyl((-2.3,-0.62,0.72),(-2.46,-0.62,0.72),0.072,'steel')

# ---- the wheel: rounded tyre, two rows of lugs, bronze beadlock rim; its outer face looks to +Y ----
def wheel(group):
    mine=[]; n0=len(parts)
    prof=[(0.37,-0.19),(0.43,-0.228),(0.5,-0.232),(0.548,-0.205),(0.566,-0.13),(0.57,0),(0.566,0.13),(0.548,0.205),(0.5,0.232),(0.43,0.228),(0.37,0.19)]
    S=44; V=[];F=[]
    for i in range(S):
        a=i/S*math.tau
        for r,y in prof: V.append((math.cos(a)*r,y,math.sin(a)*r))
    n=len(prof)
    for i in range(S):
        for j in range(n-1):
            a,b=i*n+j,((i+1)%S)*n+j; F.append((a,b,b+1,a+1))
    mesh('tyre',V,F,'rubber',group)
    for i in range(20):
        for s,off in ((1,0),(-1,0.5)):
            a=(i+off)/20*math.tau
            box((math.cos(a)*0.584,s*0.085,math.sin(a)*0.584),(0.05,0.19,0.1),'rubber',0.014,rot=(s*0.0,-a,s*0.28),group=group)
            box((math.cos(a)*0.55,s*0.205,math.sin(a)*0.55),(0.07,0.055,0.11),'rubber',0.016,rot=(0,-a,0),group=group)
    torus((0,0.232,0),0.455,0.008,'rubber','y',group,40)
    cyl((0,-0.17,0),(0,0.1,0),0.37,'frame',36,0.02,group)
    torus((0,0.165,0),0.362,0.034,'bronze','y',group,44)
    torus((0,0.2,0),0.362,0.013,'steel','y',group,44)
    for i in range(18):
        a=i/18*math.tau; cyl((math.cos(a)*0.362,0.19,math.sin(a)*0.362),(math.cos(a)*0.362,0.228,math.sin(a)*0.362),0.016,'steel',8,0.003,group)
    for i in range(6):
        a=i/6*math.tau
        for d in (-0.11,0.11):
            tube([(math.cos(a+d*0.55)*0.09,0.165,math.sin(a+d*0.55)*0.09),(math.cos(a+d)*0.335,0.14,math.sin(a+d)*0.335)],0.028,'bronze',group)
        cyl((math.cos(a)*0.115,0.15,math.sin(a)*0.115),(math.cos(a)*0.115,0.215,math.sin(a)*0.115),0.022,'steel',8,0.004,group)
    cyl((0,0.08,0),(0,0.2,0),0.135,'bronze',24,0.02,group)
    cyl((0,0.18,0),(0,0.26,0),0.07,'steel',20,0.025,group)
    cyl((0,0.02,0),(0,0.06,0),0.27,'steel',28,0.008,group)   # brake disc
    return parts[n0:]
wheel('wheel')
spare=wheel('body')
bpy.context.view_layer.update()
M=Matrix.Translation((-2.4,0,1.36)) @ Matrix.Rotation(math.radians(90),4,'Z') @ Matrix.Scale(0.9,4)
for o in spare: o.matrix_world=M @ o.matrix_world
bpy.context.view_layer.update()

# ---- everything to mesh, then one object for each group ----
bpy.ops.object.select_all(action='DESELECT')
for o in parts: o.select_set(True)
bpy.context.view_layer.objects.active=parts[0]
bpy.ops.object.convert(target='MESH')
groups={}
for o in bpy.context.selected_objects: groups.setdefault(o['group'],[]).append(o)
NAME={'body':'jeep_body','wheel':'wheel','glass':'glass','lamps':'lamps','tail':'tail'}
done={}
for g,objs in groups.items():
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]
    if len(objs)>1: bpy.ops.object.join()
    j=bpy.context.object; j.name=NAME[g]
    bpy.ops.object.transform_apply(location=True,rotation=True,scale=True)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(38))
    done[g]=j
    j.data.calc_loop_triangles(); print(NAME[g],len(j.data.loop_triangles))
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2])
