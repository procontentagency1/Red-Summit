import bpy, bmesh, math, random, numpy as np
from mathutils import Vector, Matrix
import os; D=os.path.dirname(os.path.abspath(__file__))+'/'
random.seed(3); R=random.uniform
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
B=lambda p: Vector((p[0],-p[2],p[1]))     # game coordinates (y up, door towards +z) to Blender's
def material(name,img=None,tint=(1,1,1)):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    out=nt.nodes.new('ShaderNodeOutputMaterial'); bsdf=nt.nodes.new('ShaderNodeBsdfDiffuse'); nt.links.new(bsdf.outputs[0],out.inputs[0])
    if img:
        t=nt.nodes.new('ShaderNodeTexImage'); t.image=bpy.data.images.load(D+img); u=nt.nodes.new('ShaderNodeUVMap'); u.uv_map='tile'; nt.links.new(u.outputs[0],t.inputs[0])
        mix=nt.nodes.new('ShaderNodeMix'); mix.data_type='RGBA'; mix.blend_type='MULTIPLY'; mix.inputs[0].default_value=1.0; mix.inputs[7].default_value=(*tint,1); nt.links.new(t.outputs[0],mix.inputs[6]); nt.links.new(mix.outputs[2],bsdf.inputs[0])
    else: bsdf.inputs[0].default_value=(*tint,1)
    return m
M={ 'stone':material('stone','stone_grey.jpg',(1.1,1.1,1.1)), 'log':material('log','bark_brown_02.jpg',(1.6,1.2,0.88)), 'logend':material('logend',None,(0.42,0.27,0.13)), 'heart':material('heart',None,(0.19,0.11,0.05)),
    'plank':material('plank','weathered_planks.jpg',(2.1,1.8,1.45)), 'trim':material('trim','weathered_planks.jpg',(1.0,0.82,0.62)), 'white':material('white','weathered_planks.jpg',(4.2,4.0,3.5)),
    'shake':material('shake','roof_slates_02.jpg',(0.82,0.62,0.48)), 'shake2':material('shake2','roof_slates_02.jpg',(0.66,0.52,0.42)), 'moss':material('moss','roof_slates_02.jpg',(0.36,0.48,0.16)),
    'red':material('red','weathered_planks.jpg',(3.4,0.8,0.5)), 'green':material('green','weathered_planks.jpg',(0.9,1.7,1.3)), 'iron':material('iron',None,(0.035,0.032,0.03)),
    'glass':material('glass',None,(0.025,0.035,0.045)), 'glow':material('glow',None,(1.0,0.62,0.22)), 'sack':material('sack',None,(0.36,0.27,0.14)), 'ground':material('ground',None,(0.10,0.11,0.045)) }
house=[]; wheel=[]
def add(name,verts,faces,mats,uvs,into):
    me=bpy.data.meshes.new(name); me.from_pydata([B(v) for v in verts],[],faces); me.update()
    keys=[]
    for k in mats:
        if k not in keys: keys.append(k)
    for k in keys: me.materials.append(M[k])
    lay=me.uv_layers.new(name='tile')
    li=0
    for f,poly in enumerate(me.polygons):
        poly.material_index=keys.index(mats[f])
        for j in range(len(faces[f])): lay.data[poly.loop_start+j].uv=uvs[f][j]
    o=bpy.data.objects.new(name,me); sc.collection.objects.link(o); into.append(o); return o
def box(c,s,mat,rot=None,tile=1.6,into=house,jit=0.0,skip=()):
    hx,hy,hz=s[0]/2,s[1]/2,s[2]/2; R_=rot or Matrix.Identity(3); c=Vector(c); du,dv=R(0,1),R(0,1)
    P=[Vector((x*hx+R(-jit,jit),y*hy+R(-jit,jit),z*hz+R(-jit,jit))) for x in (-1,1) for y in (-1,1) for z in (-1,1)]
    F={'-x':(0,1,3,2),'+x':(4,6,7,5),'-y':(0,4,5,1),'+y':(2,3,7,6),'-z':(0,2,6,4),'+z':(1,5,7,3)}
    faces=[]; uvs=[]
    for k,f in F.items():
        if k in skip: continue
        ax=k[1]; uv=[]
        long_=max(range(3),key=lambda i:s[i] if 'xyz'[i]!=ax else -1)
        other=[i for i in range(3) if 'xyz'[i]!=ax and i!=long_][0]
        for i in f: uv.append((P[i][other]/tile+du, P[i][long_]/tile+dv))   # the grain runs along the longest side
        faces.append(f); uvs.append(uv)
    add('box',[c+R_@p for p in P],faces,[mat]*len(faces),uvs,into)
def tube(p0,p1,r,mat,sides=10,end='logend',into=house,taper=0.0,tile=1.5):
    p0,p1=Vector(p0),Vector(p1); d=(p1-p0).normalized(); a=d.orthogonal().normalized(); b=d.cross(a); L=(p1-p0).length; du=R(0,1)
    V=[]; 
    for k,p in enumerate((p0,p1)):
        for i in range(sides):
            t=i/sides*6.2832; rr=r*(1-taper*k)*R(0.93,1.07); V.append(p+(a*math.cos(t)+b*math.sin(t))*rr)
    faces=[]; mats=[]; uvs=[]
    for i in range(sides):
        j=(i+1)%sides; faces.append((i,j,sides+j,sides+i)); mats.append(mat)
        uvs.append([(i/sides*2*math.pi*r/tile, du), ((i+1)/sides*2*math.pi*r/tile, du), ((i+1)/sides*2*math.pi*r/tile, du+L/tile), (i/sides*2*math.pi*r/tile, du+L/tile)])
    faces.append(tuple(range(sides-1,-1,-1))); mats.append(end); uvs.append([(0,0)]*sides)
    faces.append(tuple(range(sides,2*sides))); mats.append(end); uvs.append([(0,0)]*sides)
    add('tube',V,faces,mats,uvs,into)
    if end=='logend' and r>0.12:
        for p,s_ in ((p0,-1),(p1,1)):
            ring=[p+d*s_*0.004+(a*math.cos(i/8*6.2832)+b*math.sin(i/8*6.2832))*r*0.42 for i in range(8)]
            add('heart',ring,[tuple(range(8)) if s_>0 else tuple(range(7,-1,-1))],['heart'],[[(0,0)]*8],into)
Ry=lambda a: Matrix.Rotation(a,3,(0,1,0)); Rz=lambda a: Matrix.Rotation(a,3,(0,0,1)); Rx=lambda a: Matrix.Rotation(a,3,(1,0,0))
W,Dp=3.6,2.7          # half width, half depth of the house
# --- stone footing, with stones that stick out
box((0,-0.95,0),(2*W+0.3,2.9,2*Dp+0.3),'stone',tile=2.2)
for i in range(130):
    side=random.randrange(4); y=R(-1.7,0.3)
    if side<2: c=(R(-W,W),y,(Dp+0.15)*(1 if side==0 else -1)); s=(R(0.3,0.7),R(0.16,0.3),R(0.14,0.3))
    else: c=((W+0.15)*(1 if side==2 else -1),y,R(-Dp,Dp)); s=(R(0.14,0.3),R(0.16,0.3),R(0.3,0.7))
    box(c,s,'stone',rot=Ry(R(-.1,.1)),jit=0.05,tile=2.2)
for x in np.arange(-W-0.2,W+0.3,0.55): box((x,0.47,Dp+0.12),(0.56,0.16,0.3),'stone',jit=0.03)
# --- log walls, crossing at the corners
ys=[0.66+i*0.31 for i in range(9)]
def wall_line(y,axis,off,a0,a1,holes):
    # a log from a0 to a1 along axis, cut where door and windows are
    cuts=[(h0,h1) for (h0,h1,y0,y1) in holes if y0-0.1<y<y1+0.1]
    at=a0
    for h0,h1 in sorted(cuts)+[(a1,a1)]:
        if h0-at>0.12:
            p0=(at,y,off) if axis=='x' else (off,y,at); p1=(h0,y,off) if axis=='x' else (off,y,h0)
            tube(p0,p1,0.17*R(0.94,1.08),'log')
        at=max(at,h1)
door=(-0.62,0.62,0.5,2.62)
front=[door,(-2.75,-1.6,1.25,2.3),(1.6,2.75,1.25,2.3)]
back=[(-0.6,0.6,1.35,2.3)]
left=[(-1.3,-0.2,1.25,2.3),(0.6,1.7,1.25,2.3)]
right=[(1.45,2.35,1.6,2.45)]
for i,y in enumerate(ys):
    wall_line(y,'x',Dp,-W-0.35-R(0,.08),W+0.35+R(0,.08),front); wall_line(y,'x',-Dp,-W-0.35-R(0,.08),W+0.35+R(0,.08),back)
    wall_line(y+0.155,'z',-W,-Dp-0.35-R(0,.08),Dp+0.35+R(0,.08),left); wall_line(y+0.155,'z',W,-Dp-0.35-R(0,.08),Dp+0.35+R(0,.08),right)
# dark inside, so that no daylight shows between logs
box((0,1.9,0),(2*W-0.25,2.7,2*Dp-0.25),'heart')
# --- gables of upright planks, the roof ridge runs front to back
EAVE,RIDGE,HALFW=3.42,5.75,W+0.55
def roof_y(x): return EAVE+(RIDGE-EAVE)*(1-abs(x)/HALFW)
for z in (Dp,-Dp):
    x=-W
    while x<W:
        w=R(0.2,0.34); h=roof_y(x+w/2)-3.3
        if h>0.05:
            if abs(x+w/2)<0.42: box((x+w/2,3.3+(h-0.9)/2 if h>0.9 else 3.3,z),(w-0.012,max(0.05,h-0.9),0.1),'plank',skip=())
            else: box((x+w/2,3.3+h/2,z),(w-0.012,h,0.1),'plank',jit=0.01)
        x+=w
    for y,hh in ((4.62,0.08),(5.32,0.08)): box((0,y if z>0 else y,z+0.02*(1 if z>0 else -1)),(0.84,hh,0.1),'trim')
    box((0,4.97,z-0.02*(1 if z>0 else -1)),(0.7,0.66,0.04),'glow' if z>0 else 'glass'); box((0,4.97,z+0.03*(1 if z>0 else -1)),(0.05,0.66,0.05),'trim')
    box((0,3.36,z),(2*W+0.3,0.14,0.2),'trim')
# --- roof: thousands of years of rain in every single shingle
def slope(side,z0,z1,x_top,x_eave,y_top,y_eave,courses,mossy):
    d=Vector((side*(x_eave-x_top),y_eave-y_top,0)); L=d.length; d.normalize(); n=Vector((side*-d.y*side,abs(d.x),0)).normalized()
    top=Vector((side*x_top,y_top,0))
    for c in range(courses):
        s0=L*c/courses; s1=s0+L/courses*1.55; z=z0-R(0,0.3)
        while z<z1:
            w=R(0.2,0.4); w=min(w,z1-z+0.1); e=min(L+0.12,s1+R(-0.07,0.05)); lift=0.05+R(-0.008,0.012)
            a=top+d*max(0,s0-0.05)+n*0.012; b=top+d*e+n*lift
            p=[a+Vector((0,0,z)),a+Vector((0,0,z+w-0.014)),b+Vector((0,0,z+w-0.014)),b+Vector((0,0,z))]
            k='moss' if mossy and random.random()<(0.05+0.3*max(0,c/courses-0.5)) else ('shake' if random.random()<0.7 else 'shake2')
            u0,v0=R(0,1),R(0,1); uw=w/2.4
            q=[b-n*0.045+Vector((0,0,z)),b-n*0.045+Vector((0,0,z+w-0.014))]
            add('shk',p+[q[1],q[0]],[(0,1,2,3) if side>0 else (3,2,1,0),(3,2,4,5) if side>0 else (5,4,2,3)],[k,k],[[(u0,v0),(u0+uw,v0),(u0+uw,v0+0.25),(u0,v0+0.25)] if side>0 else [(u0,v0+0.25),(u0+uw,v0+0.25),(u0+uw,v0),(u0,v0)],[(u0,v0),(u0+uw,v0),(u0+uw,v0+0.03),(u0,v0+0.03)]],house)
            z+=w
    mid=top+d*(L/2)-n*0.07; ang=math.atan2(d.y,d.x)
    box((mid.x,mid.y,(z0+z1)/2),(L+0.1,0.08,z1-z0-0.1),'trim',rot=Rz(ang))
    for z in (z0+0.02,z1-0.02): box((mid.x+n.x*0.06,mid.y+n.y*0.06,z),(L+0.16,0.24,0.1),'trim',rot=Rz(ang))
    for i in range(7):
        z=z0+0.5+i*(z1-z0-1)/6; e=top+d*(L-0.2)-n*0.14; box((e.x,e.y,z),(0.55,0.11,0.11),'trim',rot=Rz(ang))
for s in (-1,1): slope(s,-Dp-0.55,Dp+0.55,0.0,HALFW,RIDGE,EAVE,15,True)
tube((0,RIDGE+0.09,-Dp-0.65),(0,RIDGE+0.09,Dp+0.65),0.12,'log')
# --- porch with its own roof, railing, steps
for i in range(30):
    x=-W+0.12+i*0.24; box((x,0.43,Dp+1.02),(0.225,0.09,1.75),'plank',jit=0.008)
box((0,0.28,Dp+1.82),(2*W+0.1,0.2,0.14),'trim')
for x in (-W+0.05,-1.25,1.25,W-0.05):
    box((x,-0.6,Dp+1.82),(0.17,2.1,0.17),'trim'); box((x,1.72,Dp+1.82),(0.16,2.5,0.16),'trim',jit=0.008)
    for s in (-1,1):
        if abs(x+s*0.3)<W: box((x+s*0.26,2.72,Dp+1.82),(0.6,0.09,0.09),'trim',rot=Rz(-s*0.78))
box((0,3.04,Dp+1.82),(2*W+0.2,0.17,0.18),'trim')
for x0,x1 in ((-W+0.1,-1.3),(1.3,W-0.1)):
    box(((x0+x1)/2,1.4,Dp+1.82),(x1-x0,0.09,0.11),'trim'); box(((x0+x1)/2,0.72,Dp+1.82),(x1-x0,0.07,0.07),'trim')
    for x in np.arange(x0+0.16,x1-0.1,0.2): box((float(x),1.06,Dp+1.82),(0.07,0.66,0.05),'trim')
for x in (-W+0.05,W-0.05): box((x,1.4,Dp+0.95),(0.11,0.09,1.7),'trim')
for k in range(3): box((0,0.3-k*0.2,Dp+2.05+k*0.3),(2.1,0.1,0.32),'plank',jit=0.008)
# porch roof: one gentle slope of shingles
def porch():
    z0,z1,y0,y1=Dp+0.12,Dp+2.3,3.42,3.02; d=Vector((0,y1-y0,z1-z0)); L=d.length; d.normalize(); n=Vector((0,d.z,-d.y))
    top=Vector((0,y0,z0))
    for c in range(6):
        s0=L*c/6; s1=s0+L/6*1.55; x=-W-0.4
        while x<W+0.4:
            w=R(0.2,0.4); w=min(w,W+0.5-x); e=min(L+0.1,s1+R(-0.06,0.05)); a=top+d*max(0,s0-0.05)+n*0.012; b=top+d*e+n*(0.05+R(-.008,.012))
            p=[a+Vector((x,0,0)),b+Vector((x,0,0)),b+Vector((x+w-0.014,0,0)),a+Vector((x+w-0.014,0,0))]; u0,v0=R(0,1),R(0,1); uw=w/2.4
            k='moss' if random.random()<0.06 else ('shake' if random.random()<0.7 else 'shake2')
            q=[b-n*0.045+Vector((x,0,0)),b-n*0.045+Vector((x+w-0.014,0,0))]
            add('shk',p+q,[(0,1,2,3),(1,4,5,2)],[k,k],[[(u0,v0),(u0,v0+0.25),(u0+uw,v0+0.25),(u0+uw,v0)],[(u0,v0),(u0,v0+0.03),(u0+uw,v0+0.03),(u0+uw,v0)]],house); x+=w
    mid=top+d*(L/2)-n*0.07; box((0,mid.y,mid.z),(2*W+0.85,0.07,L),'trim',rot=Rx(math.atan2(-d.y,d.z)))
porch()
# --- door and windows
def window(x,y,z,face,w=1.15,h=1.05,lit=False,shutter=None):
    ax={'+z':Matrix.Identity(3),'-z':Ry(math.pi),'+x':Ry(math.pi/2),'-x':Ry(-math.pi/2)}[face]; c=Vector((x,y,z))
    def b(off,s,mat): box(c+ax@Vector(off),s,mat,rot=ax)
    b((0,0,-0.04),(w,h,0.04),'glow' if lit else 'glass')
    for dx in (-w/2-0.05,w/2+0.05,0): b((dx,0,0.08 if dx else 0.0),(0.11 if dx else 0.05,h+0.2,0.16 if dx else 0.06),'white' if dx else 'trim')
    b((0,h/2+0.07,0.09),(w+0.34,0.13,0.2),'white'); b((0,-h/2-0.07,0.12),(w+0.36,0.11,0.28),'white'); b((0,0.02,0.0),(w,0.05,0.06),'trim')
    if shutter:
        for s in (-1,1):
            for i in range(3): b((s*(w/2+0.2+i*0.14),0,0.2),(0.13,h+0.1,0.05),shutter)
            for dy in (-h*0.3,h*0.3): b((s*(w/2+0.34),dy,0.24),(0.42,0.08,0.03),'trim')
window(-2.17,1.78,Dp+0.02,'+z',lit=True,shutter='green'); window(2.17,1.78,Dp+0.02,'+z',shutter='green')
window(0,1.83,-Dp-0.02,'-z',1.1,0.9); window(-W-0.02,1.78,-0.75,'-x',1.0,1.0); window(-W-0.02,1.78,1.15,'-x',1.0,1.0,lit=True); window(W+0.02,2.02,1.9,'+x',0.8,0.8)
for i in range(5): box((-0.48+i*0.24,1.54,Dp+0.02),(0.232,2.05,0.09),'red',jit=0.006)
for y in (0.85,2.2): box((0,y,Dp+0.09),(1.12,0.13,0.04),'iron')
box((0.36,1.5,Dp+0.11),(0.07,0.2,0.06),'iron')
for x in (-0.68,0.68): box((x,1.6,Dp+0.08),(0.15,2.26,0.24),'trim')
box((0,2.72,Dp+0.08),(1.62,0.18,0.28),'trim')
# lantern and a sign over the door
box((0.95,2.25,Dp+0.3),(0.18,0.26,0.18),'glow'); box((0.95,2.42,Dp+0.3),(0.26,0.07,0.26),'iron'); box((0.95,2.09,Dp+0.3),(0.22,0.05,0.22),'iron')
# --- chimney of stone
for i in range(17):
    y=2.6+i*0.27
    box((-2.35+R(-.03,.03),y,-1.1+R(-.03,.03)),(0.86+R(-.06,.05),0.26,0.74+R(-.06,.05)),'stone',rot=Ry(R(-.05,.05)),jit=0.025,tile=2.0)
box((-2.35,7.18,-1.1),(1.04,0.14,0.92),'stone',jit=0.02); box((-2.35,7.3,-1.1),(0.5,0.14,0.4),'heart')
# --- things about the place
def barrel(x,z,y=0.48,h=0.95,r=0.34):
    n=12
    for k,(y0,y1,r0,r1) in enumerate([(0,0.3,0.86,1.0),(0.3,0.7,1.0,1.0),(0.7,1.0,1.0,0.86)]):
        for i in range(n):
            a=(i+0.5)/n*6.2832; rm=r*(r0+r1)/2; box((x+math.cos(a)*rm,y+(y0+y1)/2*h,z+math.sin(a)*rm),(2*math.pi*rm/n*0.98,(y1-y0)*h,0.06),'plank',rot=Ry(-a+math.pi/2))
    for f in (0.14,0.5,0.86):
        for i in range(n):
            a=(i+0.5)/n*6.2832; rm=r*(1.06 if f==0.5 else 0.97); box((x+math.cos(a)*rm,y+f*h,z+math.sin(a)*rm),(2*math.pi*rm/n*1.03,0.06,0.03),'iron',rot=Ry(-a+math.pi/2))
    tube((x,y+h-0.04,z),(x,y+h,z),r*0.84,'trim',n,end='trim')
barrel(2.95,Dp+0.5); barrel(2.3,Dp+0.38,h=0.8,r=0.28)
def crate(x,y,z,s,a):
    box((x,y+s/2,z),(s*0.92,s*0.92,s*0.92),'plank',rot=Ry(a))
    for dy in (0.06,s-0.06):
        for dx,dz,sx,sz in ((0,s/2,s,0.07),(0,-s/2,s,0.07),(s/2,0,0.07,s),(-s/2,0,0.07,s)):
            box(Vector((x,y+dy,z))+Ry(a)@Vector((dx,0,dz)),(sx,0.11,sz),'trim',rot=Ry(a))
crate(-3.0,0.48,Dp+0.6,0.62,0.2); crate(-3.05,1.1,Dp+0.55,0.45,-0.3); crate(-2.25,0.48,Dp+0.45,0.45,0.6)
for i,(x,z) in enumerate(((1.55,Dp+0.42),(1.95,Dp+0.7),(1.7,Dp+0.55))):
    y=0.48+(0.34 if i==2 else 0); tube((x,y,z),(x+R(-.05,.05),y+0.36,z),0.23,'sack',9,end='sack',taper=0.3); box((x,y+0.4,z),(0.12,0.09,0.12),'sack')
# firewood along the west wall
for row in range(5):
    for i in range(9-row):
        z=-1.5+i*0.33+row*0.165; y=0.13+row*0.28-0.35
        tube((-W-1.0-R(0,.08),y,z),(-W-0.3+R(0,.08),y,z),0.16*R(0.85,1.1),'log',8)
for z in (-1.8,1.7): box((-W-0.65,0.1,z),(0.1,1.6,0.1),'trim')
# a bench on the porch
box((-2.2,0.93,Dp+0.45),(1.3,0.09,0.42),'plank'); box((-2.2,1.32,Dp+0.24),(1.3,0.3,0.07),'plank')
for x in (-2.75,-1.65):
    for z in (Dp+0.3,Dp+0.6): box((x,0.68,z),(0.08,0.45,0.08),'trim')
# --- the water wheel: axle along x, built at the origin and set on the wall in the game
RW=1.75
for x in (-0.55,0.55):
    for i in range(24):
        a=(i+0.5)/24*6.2832
        for r,t in ((RW,0.17),(RW*0.7,0.09)): box((x,math.sin(a)*r,math.cos(a)*r),(0.1,t,2*math.pi*r/24*1.04),'trim',rot=Rx(-a-math.pi/2),into=wheel)
    for i in range(8):
        a=i/8*6.2832; box((x,math.sin(a)*RW/2,math.cos(a)*RW/2),(0.1,0.14,RW),'trim',rot=Rx(-a),into=wheel)
for i in range(18):
    a=i/18*6.2832; box((0,math.sin(a)*(RW+0.06),math.cos(a)*(RW+0.06)),(1.22,0.52,0.07),'plank',rot=Rx(-a),into=wheel,jit=0.008)
    box((0,math.sin(a+0.09)*(RW-0.15),math.cos(a+0.09)*(RW-0.15)),(1.1,0.05,0.34),'plank',rot=Rx(-a-0.09-math.pi/2),into=wheel)
tube((-1.45,0,0),(1.0,0,0),0.15,'log',10,into=wheel)
tube((-0.62,0,0),(0.62,0,0),0.3,'trim',10,end='iron',into=wheel)
# the pier that holds the outer end of the axle (it stands, so it belongs to the house)
WX=5.15
box((WX+1.05,-1.0,0),(0.5,2.9,0.8),'stone',jit=0.06,tile=2.0); box((WX+1.05,0.55,0),(0.36,0.3,0.42),'trim')
# a flume that pours water on to the wheel is not needed: it stands in the stream

def join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=name; return o
H=join(house,'house'); Wh=join(wheel,'wheel')
for o in (H,Wh):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=[f for f in bm.faces if o.data.materials[f.material_index].name not in ('shake','shake2','moss','heart')]); bm.to_mesh(o.data); bm.free()
    o.data.uv_layers.new(name='bake'); o.data.uv_layers.active=o.data.uv_layers['bake']
bpy.ops.object.select_all(action='DESELECT'); H.select_set(True); Wh.select_set(True); bpy.context.view_layer.objects.active=H
for o in (H,Wh):
    hid={i for i,m in enumerate(o.data.materials) if m.name=='heart'}
    for p in o.data.polygons: p.select=p.material_index not in hid and p.area>1e-5
    for e in o.data.edges: e.select=False
    for v in o.data.vertices: v.select=False
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=0.0,area_weight=0.0)
bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=0.0012,rotate=True)
bpy.ops.object.mode_set(mode='OBJECT')
for o in (H,Wh):
    hid={i for i,m in enumerate(o.data.materials) if m.name=='heart'}; uv=o.data.uv_layers['bake'].data
    for p in o.data.polygons:
        if p.material_index in hid or p.area<=1e-5:
            for li in p.loop_indices: uv[li].uv=(0.9995,0.9995)
print('faces',len(H.data.polygons),len(Wh.data.polygons))
Wh.location=B((40,3,0))       # out of the way while the light is painted
# the ground and the stream bed, for bounce and contact shade only
def plane(pts):
    me=bpy.data.meshes.new('g'); me.from_pydata([B(p) for p in pts],[],[tuple(range(len(pts)))]); me.materials.append(M['ground']); o=bpy.data.objects.new('g',me); sc.collection.objects.link(o)
plane([(-30,-0.42,30),(2.6,-0.42,30),(2.6,-0.42,-30),(-30,-0.42,-30)]); plane([(2.6,-0.42,30),(5.2,-1.7,30),(5.2,-1.7,-30),(2.6,-0.42,-30)]); plane([(5.2,-1.7,30),(30,-1.7,30),(30,-1.7,-30),(5.2,-1.7,-30)])
img=bpy.data.images.new('bake',2048,2048,alpha=False,float_buffer=True)
for m in M.values():
    n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=img; m.node_tree.nodes.active=n
sun=bpy.data.lights.new('sun','SUN'); sun.energy=3.8; sun.color=(1.0,0.87,0.68); sun.angle=math.radians(2.5); so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so)
S=B((0.785,0.602,0.143)).normalized(); so.rotation_mode='QUATERNION'; so.rotation_quaternion=S.to_track_quat('Z','Y')
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(0.55,0.68,0.95,1); bg.inputs[1].default_value=1.4
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=48; sc.cycles.max_bounces=4
sc.render.bake.margin=3; sc.render.bake.use_pass_direct=True; sc.render.bake.use_pass_indirect=True; sc.render.bake.use_pass_color=True
bpy.ops.object.select_all(action='DESELECT'); H.select_set(True); Wh.select_set(True); bpy.context.view_layer.objects.active=H
bpy.ops.object.bake(type='DIFFUSE')
px=np.array(img.pixels[:],dtype=np.float32).reshape(2048,2048,4)[:,:,:3]
lin=np.clip(px/1.35,0,1); s=np.where(lin<=0.0031308,lin*12.92,1.055*np.power(lin,1/2.4)-0.055)
np.save(D+'bake.npy',(s[::-1]*255+0.5).astype(np.uint8))
Wh.location=(0,0,0)
for o in (H,Wh):
    o.data.uv_layers.remove(o.data.uv_layers['tile']); o.data.materials.clear()
    for p in o.data.polygons: p.material_index=0
for o in list(sc.collection.objects):
    if o not in (H,Wh): bpy.data.objects.remove(o)
bpy.ops.export_scene.gltf(filepath=D+'mill.glb',export_format='GLB',export_materials='NONE',export_normals=False,export_yup=True)
print('done')
