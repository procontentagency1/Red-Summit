import math, random, numpy as np, bpy, bmesh, sys
from mathutils import Vector, Matrix
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
# the joinery of the mill house (materials, boxes, logs, shingles), taken as it is
src=open(ROOT+'mill/mill.py').read()
exec(src[:src.index("W,Dp=3.6,2.7")])
def slope_code():
    a=src.index("def slope("); b=src.index("for s in (-1,1): slope(s,")
    return src[a:b]
def things_code():
    a=src.index("def barrel("); b=src.index("barrel(2.95,Dp+0.5)"); c=src.index("def crate("); d=src.index("crate(-3.0,0.48")
    return src[a:b]+src[c:d]
M['paint']=material('paint','weathered_planks.jpg',(2.4,2.9,3.3)); M['cream']=material('cream','weathered_planks.jpg',(4.4,3.7,2.5)); M['rust']=material('rust','weathered_planks.jpg',(1.35,0.68,0.42))
M['tin']=material('tin','roof_planks.jpg',(1.05,0.72,0.6)); M['rubber']=material('rubber',None,(0.018,0.018,0.018)); M['yellow']=material('yellow',None,(0.75,0.42,0.03))
M['dirt']=material('dirt',None,(0.16,0.10,0.05))
exec(slope_code()); exec(things_code())
random.seed(11)

def window(x,y,z,face,w=1.0,h=0.95,lit=False,shutter=None):
    ax={'+z':Matrix.Identity(3),'-z':Ry(math.pi),'+x':Ry(math.pi/2),'-x':Ry(-math.pi/2)}[face]; c=Vector((x,y,z))
    def b(off,s,mat): box(c+ax@Vector(off),s,mat,rot=ax)
    b((0,0,-0.04),(w,h,0.04),'glow' if lit else 'glass')
    for dx in (-w/2-0.05,w/2+0.05,0): b((dx,0,0.08 if dx else 0.0),(0.11 if dx else 0.05,h+0.18,0.16 if dx else 0.06),'white' if dx else 'trim')
    b((0,h/2+0.07,0.09),(w+0.3,0.12,0.2),'white'); b((0,-h/2-0.07,0.12),(w+0.32,0.1,0.28),'white'); b((0,0.02,0.0),(w,0.05,0.06),'trim')
    if shutter:
        for s in (-1,1):
            for i in range(3): b((s*(w/2+0.18+i*0.13),0,0.2),(0.12,h+0.1,0.05),shutter)
def door(x,z,mat):
    for i in range(4): box((x-0.39+i*0.26,1.45,z),(0.25,2.0,0.09),mat,jit=0.006)
    for y in (0.75,2.1): box((x,y,z+0.07),(1.02,0.12,0.04),'iron')
    for dx in (-0.6,0.6): box((x+dx,1.5,z+0.05),(0.14,2.2,0.22),'trim')
    box((x,2.58,z+0.05),(1.45,0.17,0.26),'trim')
def chimney(x,z,y0,y1):
    n=int((y1-y0)/0.27)
    for i in range(n): box((x+R(-.03,.03),y0+i*0.27,z+R(-.03,.03)),(0.74+R(-.06,.05),0.26,0.66+R(-.06,.05)),'stone',rot=Ry(R(-.05,.05)),jit=0.025,tile=2.0)
    box((x,y0+n*0.27,z),(0.9,0.14,0.82),'stone',jit=0.02); box((x,y0+n*0.27+0.12,z),(0.42,0.14,0.36),'heart')
def footing(W,Dp,n=70):
    box((0,-0.95,0),(2*W+0.25,2.6,2*Dp+0.25),'stone',tile=2.2)
    for i in range(n):
        side=random.randrange(4); y=R(-1.2,0.25)
        if side<2: c=(R(-W,W),y,(Dp+0.12)*(1 if side==0 else -1)); s=(R(0.3,0.7),R(0.16,0.3),R(0.14,0.28))
        else: c=((W+0.12)*(1 if side==2 else -1),y,R(-Dp,Dp)); s=(R(0.14,0.28),R(0.16,0.3),R(0.3,0.7))
        box(c,s,'stone',rot=Ry(R(-.1,.1)),jit=0.05,tile=2.2)
def porch_floor(W,Dp,d=1.3):
    for i in range(int(2*W/0.24)):
        x=-W+0.12+i*0.24; box((x,0.38,Dp+d/2+0.1),(0.225,0.09,d),'plank',jit=0.008)
    for x in (-W+0.08,W-0.08): box((x,-0.5,Dp+d),(0.16,1.8,0.16),'trim'); box((x,1.6,Dp+d),(0.15,2.35,0.15),'trim')
    box((0,2.82,Dp+d),(2*W+0.15,0.15,0.16),'trim')
    for k in range(2): box((0,0.22-k*0.2,Dp+d+0.28+k*0.3),(1.7,0.1,0.32),'plank',jit=0.008)

def cottage_logs():       # small log cabin, gable towards the road
    W,Dp=2.7,2.3; footing(W,Dp)
    EAVE,RIDGE,HALFW=2.95,4.85,W+0.45
    holes=[(-0.55,0.55,0.4,2.55),(-2.05,-1.15,1.15,2.15),(1.15,2.05,1.15,2.15)]
    for i in range(8):
        y=0.6+i*0.3
        for axis,off,a0,a1,hs in (('x',Dp,-W,W,holes),('x',-Dp,-W,W,[]),('z',-W,-Dp,Dp,[(-0.5,0.5,1.15,2.15)]),('z',W,-Dp,Dp,[])):
            yy=y+(0.15 if axis=='z' else 0); at=a0-0.3
            for h0,h1 in sorted([(a,b) for a,b,y0,y1 in hs if y0-0.1<yy<y1+0.1])+[(a1+0.3,a1+0.3)]:
                if h0-at>0.12: tube((at,yy,off) if axis=='x' else (off,yy,at),(h0,yy,off) if axis=='x' else (off,yy,h0),0.165*R(0.94,1.08),'log')
                at=max(at,h1)
    box((0,1.65,0),(2*W-0.25,2.4,2*Dp-0.25),'heart')
    for z in (Dp,-Dp):
        x=-W
        while x<W:
            w=R(0.2,0.34); h=EAVE+(RIDGE-EAVE)*(1-abs(x+w/2)/HALFW)-2.9
            if h>0.05: box((x+w/2,2.9+h/2,z),(w-0.012,h,0.1),'plank',jit=0.01)
            x+=w
        box((0,2.95,z),(2*W+0.2,0.13,0.2),'trim')
    window(0,3.75,Dp+0.07,'+z',0.6,0.55,lit=True)
    for s in (-1,1): slope(s,-Dp-0.5,Dp+0.5,0.0,HALFW,RIDGE,EAVE,12,True)
    tube((0,RIDGE+0.08,-Dp-0.55),(0,RIDGE+0.08,Dp+0.55),0.11,'log')
    door(0,Dp+0.02,'green'); window(-1.6,1.65,Dp+0.02,'+z',0.8,0.9,lit=True,shutter='red'); window(1.6,1.65,Dp+0.02,'+z',0.8,0.9,shutter='red'); window(-W-0.02,1.65,0,'-x',0.9,0.9,lit=True)
    porch_floor(W,Dp); chimney(1.7,-0.9,2.4,5.4); barrel(2.25,Dp+0.45,0.42,0.85,0.3); crate(-2.2,0.42,Dp+0.45,0.5,0.3)

def cottage_boards():     # painted boards, roof ridge along the road
    W,Dp=3.1,2.1; footing(W,Dp)
    def wall(axis,off,a0,a1,top,holes):
        a=a0
        while a<a1-0.01:
            w=min(R(0.2,0.3),a1-a); m=a+w/2
            segs=[(0.3,top(m))]
            for h0,h1,y0,y1 in holes:
                if h0-0.05<m<h1+0.05: segs=[(0.3,y0),(y1,top(m))]
            for s0,s1 in segs:
                if s1-s0>0.04: box((m,(s0+s1)/2,off) if axis=='x' else (off,(s0+s1)/2,m),(w-0.012,s1-s0,0.09) if axis=='x' else (0.09,s1-s0,w-0.012),'paint',jit=0.006)
            a+=w
    EAVE,RIDGE=2.9,4.7; HALF_=Dp+0.45
    front=[(-0.55,0.55,0.4,2.55),(-2.35,-1.35,1.15,2.15),(1.35,2.35,1.15,2.15)]
    wall('x',Dp,-W,W,lambda m:EAVE,front); wall('x',-Dp,-W,W,lambda m:EAVE,[])
    for off in (-W,W): wall('z',off,-Dp,Dp,lambda m:EAVE+(RIDGE-EAVE)*(1-abs(m)/HALF_),[])
    box((0,1.6,0),(2*W-0.25,2.4,2*Dp-0.25),'heart')
    for x in (-W,W):
        for z in (-Dp,Dp): box((x,1.6,z),(0.18,2.7,0.18),'white')
    before=len(house)
    for s in (-1,1): slope(s,-W-0.45,W+0.45,0.0,HALF_,RIDGE,EAVE,11,True)
    turn=Matrix.Rotation(math.radians(90),3,(0,0,1))   # about Blender's up: the ridge now runs along the road
    for o in house[before:]:
        o.data.transform(turn.to_4x4())
    tube((-W-0.5,RIDGE+0.08,0),(W+0.5,RIDGE+0.08,0),0.11,'log')
    door(0,Dp+0.05,'rust'); window(-1.85,1.65,Dp+0.05,'+z',0.9,0.9,shutter='white'); window(1.85,1.65,Dp+0.05,'+z',0.9,0.9,lit=True,shutter='white')
    window(W+0.05,1.7,0,'+x',0.9,0.9,lit=True); window(-W-0.05,1.7,0,'-x',0.9,0.9)
    porch_floor(W,Dp,1.1); chimney(-2.0,-0.7,2.6,5.1)
    for i in range(14): x=-W+0.2+i*0.47; box((x,2.98,Dp+0.75),(0.45,0.05,1.5),'red' if i%2 else 'cream',rot=Rx(0.24))   # a striped awning over the porch
    for x in (-2.6,2.6):
        box((x,0.62,Dp+0.85),(0.8,0.3,0.4),'trim'); 
        for i in range(12): box((x+R(-.3,.3),0.85+R(-.05,.1),Dp+0.85+R(-.12,.12)),(0.12,0.12,0.12),random.choice(['green','green','red','yellow']),rot=Ry(R(0,3))@Rx(R(-.6,.6)))

def tyre(c,r=0.45,flat=True):
    n=14
    for i in range(n):
        a=i/n*6.2832; a2=(i+1)/n*6.2832
        P=lambda t: Vector(c)+(Vector((math.cos(t)*r,0,math.sin(t)*r)) if flat else Vector((math.cos(t)*r,math.sin(t)*r,0)))
        tube(P(a),P(a2),0.14,'rubber',7,end='rubber')

def garage():             # an open shed to mend the jeep in
    W,Dp=3.9,2.9
    box((0,-0.9,0),(2*W+0.2,2.0,2*Dp+0.2),'stone',tile=2.2)
    for i in range(int(2*W/0.3)): box((-W+0.15+i*0.3,0.14,0),(0.29,0.08,2*Dp+0.1),'plank',jit=0.008)
    for x in (-W,-1.3,1.3,W):
        for z in (-Dp,Dp): 
            if not (abs(x)<2 and z>0): box((x,1.9,z),(0.22,3.6,0.22),'trim',jit=0.01)
    a=-W
    while a<W-0.01:
        w=min(R(0.22,0.32),W-a); box((a+w/2,1.75,-Dp),(w-0.014,3.25,0.09),'plank',jit=0.012); a+=w
    for s in (-W,W):
        a=-Dp
        while a<Dp-0.9:
            w=min(R(0.22,0.32),Dp-0.9-a); box((s,1.75,a+w/2),(0.09,3.25,w-0.014),'plank',jit=0.012); a+=w
    box((0,3.66,Dp),(2*W+0.3,0.3,0.24),'trim'); box((0,3.66,-Dp),(2*W+0.3,0.2,0.2),'trim')
    for x in (-W,W):
        for s in (-1,1): box((x-s*0.0+(0.35 if x<0 else -0.35),3.25,Dp),(0.75,0.1,0.1),'trim',rot=Rz((-0.75 if x<0 else 0.75)))
    for i in range(int((2*W+0.9)/0.42)):     # one slope of rusty sheets
        x=-W-0.45+0.21+i*0.42; box((x,4.05,0.05),(0.4,0.07,2*Dp+1.1),'tin' if i%3 else 'rust',rot=Rx(0.13+R(-.008,.008)),jit=0.008)
    box((0,4.0,Dp+0.56),(2*W+0.2,0.62,0.09),'cream')                                  # the board for the name
    for y in (3.68,4.32): box((0,y,Dp+0.58),(2*W+0.3,0.07,0.12),'iron')
    # workbench and tools on the back wall
    box((-1.6,1.0,-Dp+0.5),(3.0,0.12,0.75),'trim')
    for x in (-3.0,-1.6,-0.2): box((x,0.55,-Dp+0.5),(0.1,0.82,0.65),'trim')
    box((-1.6,1.95,-Dp+0.09),(2.8,1.3,0.07),'trim')
    for i in range(16):
        x=-2.85+i*0.17; L=R(0.25,0.62); box((x,2.3-L/2,-Dp+0.17),(0.05,L,0.04),'iron',rot=Rz(R(-.12,.12))); box((x,2.3,-Dp+0.18),(0.11,0.08,0.05),random.choice(['iron','red','yellow']))
    for i in range(6): box((-2.8+i*0.45+R(-.08,.08),1.17,-Dp+0.5+R(-.15,.15)),(R(0.14,0.32),R(0.08,0.22),R(0.12,0.25)),random.choice(['red','iron','yellow','paint']),rot=Ry(R(-.6,.6)))
    for k in range(4): tyre((2.9,0.33+k*0.28,-Dp+0.9))
    tyre((-W+0.25,0.66,0.3),0.46,False)
    barrel(3.3,0.4,0.18,0.95,0.34); barrel(2.6,1.0,0.18,0.95,0.34)
    crate(1.4,0.18,-Dp+0.6,0.6,0.25); crate(1.45,0.78,-Dp+0.55,0.42,-0.2)
    for x in (-2.2,1.8):     # hanging lamps
        tube((x,3.95,0.4),(x,3.25,0.4),0.015,'iron',6,end='iron'); box((x,3.18,0.4),(0.34,0.12,0.34),'iron'); box((x,3.07,0.4),(0.2,0.12,0.2),'glow')
    box((0.4,0.45,0.2),(0.9,0.3,0.55),'red',rot=Ry(0.3)); tube((0.4,0.45,0.2),(0.4,0.95,0.2),0.09,'iron',8,end='iron')

def depot():              # the loading stage
    for i in range(16): box((-2.4+i*0.32,0.42,0),(0.31,0.11,2.6),'plank',jit=0.01)
    for x in (-2.4,0,2.4):
        for z in (-1.2,1.2): box((x,-0.45,z),(0.22,1.65,0.22),'trim')
    for x in (-2.4,2.4): box((x,1.9,-1.2),(0.18,3.0,0.18),'trim')
    for i in range(12): box((-2.53+i*0.46,3.35,-0.55),(0.44,0.06,1.9),'green' if i%2 else 'cream',rot=Rx(0.22))
    box((0,3.6,-1.3),(5.2,0.14,0.16),'trim')
    crate(-1.8,0.47,-0.6,0.8,0.15); crate(-1.75,1.27,-0.62,0.6,-0.3); crate(-0.85,0.47,-0.75,0.65,0.5)
    barrel(1.9,-0.7,0.47,0.95,0.34); barrel(1.25,-0.85,0.47,0.95,0.34); barrel(1.7,0.1,0.47,0.8,0.28)
    for i,(x,z) in enumerate(((0.2,-0.75),(0.6,-0.45),(0.4,-0.62))):
        y=0.47+(0.34 if i==2 else 0); tube((x,y,z),(x+R(-.05,.05),y+0.38,z),0.24,'sack',9,end='sack',taper=0.3)
    for i in range(5): tube((-2.6,0.12+(i//3)*0.3,1.75+(i%3)*0.32+(i//3)*0.16),(0.6,0.12+(i//3)*0.3,1.75+(i%3)*0.32+(i//3)*0.16),0.17,'log',9)

def tower():              # water tower
    for x in (-1.15,1.15):
        for z in (-1.15,1.15): tube((x*1.3,-1.0,z*1.3),(x*0.85,4.7,z*0.85),0.14,'log',8)
    for y,k in ((1.4,1.2),(3.2,1.04)):
        for a,b in (((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))):
            tube((a[0]*1.15*k,y,a[1]*1.15*k),(b[0]*1.15*k,y,b[1]*1.15*k),0.07,'log',6)
            tube((a[0]*1.15*k,y,a[1]*1.15*k),(b[0]*1.15*(k-0.13),y+1.6,b[1]*1.15*(k-0.13)),0.045,'log',6)
    box((0,4.78,0),(2.7,0.16,2.7),'plank')
    n=22
    for i in range(n):
        a=(i+0.5)/n*6.2832; r=1.25; box((math.cos(a)*r,5.95,math.sin(a)*r),(2*math.pi*r/n*0.96,2.2,0.09),'plank',rot=Ry(-a+math.pi/2),jit=0.006)
    for y in (5.05,5.95,6.85):
        for i in range(n):
            a=(i+0.5)/n*6.2832; r=1.31; box((math.cos(a)*r,y,math.sin(a)*r),(2*math.pi*r/n*1.04,0.07,0.035),'iron',rot=Ry(-a+math.pi/2))
    for i in range(16):
        a=i/16*6.2832; a2=(i+1)/16*6.2832; e=1.55; V=[(math.cos(a)*e,7.0,math.sin(a)*e),(0,7.95,0),(math.cos(a2)*e,7.0,math.sin(a2)*e)]
        add('cone',V,[(0,1,2)],['tin' if i%4 else 'rust'],[[(a,0),(a+0.2,1),(a2,0)]],house)
    for y in np.arange(0.1,4.7,0.34): box((0,float(y),1.15*(1.3-0.45*(y+1)/5.7)+0.06),(0.5,0.05,0.05),'trim')
    for x in (-0.27,0.27): tube((x,-0.2,1.56),(x,4.8,1.04),0.035,'trim',5,end='trim')

def fence():
    for x in (-1.2,0.0):
        tube((x,-0.5,0),(x+R(-.02,.02),1.05,R(-.02,.02)),0.085,'log',7)
    for y in (0.45,0.86): tube((-1.22,y+R(-.04,.04),0.02),(1.22,y+R(-.04,.04),0.02),0.06,'log',6)

def lamp():
    box((0,-0.2,0),(0.45,0.7,0.45),'stone',jit=0.04); tube((0,0.1,0),(0,3.2,0),0.09,'log',8); box((0.3,3.05,0),(0.7,0.09,0.09),'trim'); box((0.62,2.93,0),(0.02,0.18,0.02),'iron')
    box((0.62,2.68,0),(0.26,0.32,0.26),'glow'); box((0.62,2.88,0),(0.4,0.08,0.4),'iron'); box((0.62,2.5,0),(0.3,0.06,0.3),'iron')

# the buildings; `turn` is how each will stand in the game, so that the sun is painted from the right side
PLAN=[('cabin',cottage_logs,float(sys.argv[-6])),('house',cottage_boards,float(sys.argv[-5])),('garage',garage,float(sys.argv[-4])),('depot',depot,float(sys.argv[-3])),('tower',tower,float(sys.argv[-2])),('fence',fence,float(sys.argv[-1])),('lamp',lamp,0.0)]
def join(objs,name):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active=objs[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=name; return o
done=[]
for i,(name,fn,turn) in enumerate(PLAN):
    random.seed(20+i); del house[:]; fn(); o=join(list(house),name); done.append((o,turn))
HID=('heart',)
for o,_ in done:
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=[f for f in bm.faces if o.data.materials[f.material_index].name not in ('shake','shake2','moss','heart','tin','rust')]); bm.to_mesh(o.data); bm.free()
    o.data.uv_layers.new(name='bake'); o.data.uv_layers.active=o.data.uv_layers['bake']
bpy.ops.object.select_all(action='DESELECT')
for o,_ in done: o.select_set(True)
bpy.context.view_layer.objects.active=done[0][0]
for o,_ in done:
    hid={i for i,m in enumerate(o.data.materials) if m.name in HID}
    for p in o.data.polygons: p.select=p.material_index not in hid and p.area>1e-5
    for e in o.data.edges: e.select=False
    for v in o.data.vertices: v.select=False
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.uv.smart_project(angle_limit=math.radians(66),island_margin=0.0,area_weight=0.0)
bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin=0.0009,rotate=True)
bpy.ops.object.mode_set(mode='OBJECT')
tris=0
for k,(o,turn) in enumerate(done):
    hid={i for i,m in enumerate(o.data.materials) if m.name in HID}; uv=o.data.uv_layers['bake'].data
    for p in o.data.polygons:
        tris+=len(p.vertices)-2
        if p.material_index in hid or p.area<=1e-5:
            for li in p.loop_indices: uv[li].uv=(0.9995,0.9995)
    o.location=B((k*24,0,0)); o.rotation_euler=(0,0,turn)
    def plane(x0):
        me=bpy.data.meshes.new('g'); me.from_pydata([B(p) for p in ((x0-11,-0.04,11),(x0+11,-0.04,11),(x0+11,-0.04,-11),(x0-11,-0.04,-11))],[],[(0,1,2,3)]); me.materials.append(M['dirt']); g=bpy.data.objects.new('g',me); sc.collection.objects.link(g)
    plane(k*24)
print('triangles',tris,{o.name:sum(len(p.vertices)-2 for p in o.data.polygons) for o,_ in done})
img=bpy.data.images.new('bake',2048,2048,alpha=False,float_buffer=True)
for m in M.values():
    n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=img; m.node_tree.nodes.active=n
sun=bpy.data.lights.new('sun','SUN'); sun.energy=3.8; sun.color=(1.0,0.87,0.68); sun.angle=math.radians(2.5); so=bpy.data.objects.new('sun',sun); sc.collection.objects.link(so)
S=B((0.646,0.602,0.469)).normalized(); so.rotation_mode='QUATERNION'; so.rotation_quaternion=S.to_track_quat('Z','Y')
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; bg=wd.node_tree.nodes['Background']; bg.inputs[0].default_value=(0.55,0.68,0.95,1); bg.inputs[1].default_value=1.4
sc.render.engine='CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=40; sc.cycles.max_bounces=4
sc.render.bake.margin=3; sc.render.bake.use_pass_direct=True; sc.render.bake.use_pass_indirect=True; sc.render.bake.use_pass_color=True
bpy.ops.object.select_all(action='DESELECT')
for o,_ in done: o.select_set(True)
bpy.context.view_layer.objects.active=done[0][0]
bpy.ops.object.bake(type='DIFFUSE')
px=np.array(img.pixels[:],dtype=np.float32).reshape(2048,2048,4)[:,:,:3]
lin=np.clip(px/1.35,0,1); s=np.where(lin<=0.0031308,lin*12.92,1.055*np.power(lin,1/2.4)-0.055)
np.save(ROOT+'village/bake.npy',(s[::-1]*255+0.5).astype(np.uint8))
for o,_ in done:
    o.location=(0,0,0); o.rotation_euler=(0,0,0)
    o.data.uv_layers.remove(o.data.uv_layers['tile']); o.data.materials.clear()
    for p in o.data.polygons: p.material_index=0
for o in list(sc.collection.objects):
    if o not in [d for d,_ in done]: bpy.data.objects.remove(o)
bpy.ops.export_scene.gltf(filepath=ROOT+'village/village.glb',export_format='GLB',export_materials='NONE',export_normals=False,export_yup=True)
print('done')
