# Red Summit's 4x4, modelled from code. Run: python build.py OUTDIR  (needs bpy). Writes model.blend for bake.py
# Everything is written in game axes: x forward, y up, z to the right, metres, wheels touching y=0
import bpy, bmesh, sys, math
from mathutils import Matrix, Vector
from math import sin, cos, pi, radians
out=sys.argv[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
G=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
MATS=['paint','cream','coat','rubber','steel','rust','leather','canvas','red','wood','plastic','grid','glass','lamp','amber','tail']
mats={}
for n in MATS: mats[n]=bpy.data.materials.new(n)
parts={k:[] for k in ('jeep_body','glass','lamps','tail','wheel')}
def put(me,mat,node='jeep_body',f=None,smooth=True,fine=1.0,flat_ok=False):
    """store a mesh (game axes) as part of a node; fine = texture sharpness compared with the rest"""
    bm=bmesh.new(); bm.from_mesh(me)
    if f:
        for v in bm.verts: v.co=Vector(f(*v.co))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=1e-5)
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    for fc in bm.faces: fc.smooth=smooth
    if node=='glass': bmesh.ops.delete(bm,geom=[q for q in bm.faces if q.normal.dot(q.calc_center_median()-Vector((-.9,2,0)))<.05],context='FACES') # one skin, seen from outside
    bmesh.ops.transform(bm,matrix=G,verts=bm.verts); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new(mat,me); me.materials.clear(); me.materials.append(mats[mat]); o['fine']=fine
    bpy.context.scene.collection.objects.link(o); parts[node].append(o); return o
def curve(splines,extrude=0,bevel=0,res=1,fill=True,cyclic=True,offset=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='2D' if fill else '3D'; c.fill_mode='BOTH' if fill else 'FULL'
    c.extrude=extrude; c.bevel_depth=bevel; c.bevel_resolution=res; c.offset=(-bevel if fill else 0) if offset is None else offset
    for pts in splines:
        s=c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u=cyclic
        for p,q in zip(s.points,pts): p.co=(q[0],q[1],q[2] if len(q)>2 else 0,1)
    o=bpy.data.objects.new('c',c); bpy.context.scene.collection.objects.link(o); bpy.context.view_layer.update()
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o); return me
def rnd(pts,r,n=3):
    """round the corners of a polygon; r is one radius or one for each corner"""
    res=[]; N=len(pts)
    for i,p in enumerate(pts):
        R=r[i] if isinstance(r,(list,tuple)) else r
        if R<=0: res.append(p); continue
        p=Vector(p[:2]); a=(Vector(pts[i-1][:2])-p); b=(Vector(pts[(i+1)%N][:2])-p); d=min(R,a.length*.49,b.length*.49); A=p+a.normalized()*d; B=p+b.normalized()*d
        for k in range(n+1):
            t=k/n; res.append(tuple((A.lerp(p,t)).lerp(p.lerp(B,t),t)))
    return res
def plate(splines,t,mat,f,bevel=.006,node='jeep_body',**k): return put(curve(splines,max(t/2-bevel,0),bevel),mat,node,f,**k)
def tube(pts,r,mat,cyclic=False,res=2,node='jeep_body',**k): return put(curve([pts],0,r,res,False,cyclic),mat,node,**k)
def mesh(v,fc,mat,node='jeep_body',**k):
    me=bpy.data.meshes.new('m'); me.from_pydata(v,[],fc); return put(me,mat,node,**k)
def loft(secs,mat,closed=False,caps=False,node='jeep_body',**k):
    n=len(secs[0]); v=[p for s in secs for p in s]; fc=[]
    for i in range(len(secs)-1):
        for j in range(n if closed else n-1): a=i*n+j; b=i*n+(j+1)%n; fc.append((a,b,b+n,a+n))
    if caps: fc+= [tuple(range(n)), tuple(range((len(secs)-1)*n,len(secs)*n))]
    return mesh(v,fc,mat,node,**k)
def box(x,y,z,sx,sy,sz,mat,b=.012,node='jeep_body',f=None,**k):
    me=bpy.data.meshes.new('b'); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts: v.co=Vector((v.co.x*sx,v.co.y*sy,v.co.z*sz))
    if b: bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=1,affect='EDGES')
    for v in bm.verts:
        if f: v.co=Vector(f(*v.co))
        v.co+=Vector((x,y,z))
    bm.to_mesh(me); bm.free(); return put(me,mat,node,**k)
def cyl(a,b,r,mat,n=12,r2=None,node='jeep_body',**k):
    a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); r2=r if r2 is None else r2
    ring=lambda c,q:[tuple(c+(u*cos(i*2*pi/n)+w*sin(i*2*pi/n))*q) for i in range(n)]
    return loft([ring(a,r),ring(b,r2)],mat,True,True,node,**k)
def lathe(prof,n,mat,c=(0,0,0),axis='z',node='jeep_body',**k):
    """prof: (radius, along)"""
    def P(r,h,a):
        p=(cos(a)*r,sin(a)*r,h) if axis=='z' else (h,cos(a)*r,sin(a)*r) if axis=='x' else (cos(a)*r,h,sin(a)*r)
        return tuple(p[i]+c[i] for i in range(3))
    return loft([[P(r,h,i*2*pi/n) for i in range(n)] for r,h in prof],mat,True,False,node,**k)
arc=lambda cx,cy,r,a,b,n:[(cx+cos(radians(a+(b-a)*i/n))*r,cy+sin(radians(a+(b-a)*i/n))*r) for i in range(n+1)]
both=(1,-1)

# ---------- wheel: one tyre and rim, the outer face towards -z ----------
W='wheel'; SEG=48
prof=[(.33,.205),(.36,.222),(.41,.243),(.47,.247),(.525,.236),(.557,.212),(.572,.16),(.576,0),(.572,-.16),(.557,-.212),(.525,-.236),(.47,-.247),(.41,-.243),(.36,-.222),(.33,-.205)]
lathe(prof,SEG,'rubber',node=W,fine=1.2)
def lug(a,wa,z0,z1,skew,r0,r1,side=0):
    v=[]
    for r,s in ((r0,1),(r1,.84)):
        for z,da in ((z0,-1),(z0,1),(z1,1),(z1,-1)):
            t=(z-(z0+z1)/2)/(z1-z0); zz=(z0+z1)/2+(z-(z0+z1)/2)*(s if side==0 else 1); q=a+da*wa*s+skew*t; rr=r
            if side and abs(z)>.2: rr=r-.028 # shoulder blocks roll over the edge
            v.append((cos(q)*rr,sin(q)*rr,zz))
    return v,[(0,1,2,3),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
V=[];F=[]
def add(L):
    n=len(V); V.extend(L[0]); F.extend(tuple(i+n for i in f) for f in L[1][1:])
N=22
for i in range(N):
    a=i*2*pi/N; d=2*pi/N
    add(lug(a,d*.30,-.105,-.008,.10,.566,.609)); add(lug(a+d*.5,d*.30,.008,.105,.10,.566,.609))
    long=i%2
    for s in both:
        q=a+(d*.5 if s<0 else 0); z=sorted((s*.122,s*(.247 if long else .228))); add(lug(q,d*.29,z[0],z[1],0,.545,.607,1))
        r0,r1=(.50,.556) if long else (.522,.556); e=d*.24; za,zb=s*.236,s*.258 # biters on the sidewall
        n=len(V); V.extend([(cos(q+k*e)*r,sin(q+k*e)*r,zz) for r,zz in ((r0,s*.247),(r1,zb),(.566,s*.236)) for k in (-1,1)]); F.extend([(n,n+1,n+3,n+2),(n+2,n+3,n+5,n+4)])
mesh(V,F,'rubber',W,smooth=False,fine=1.0)
# steel rim: barrel, dished face with eight holes, lock ring, hub
lathe([(.335,.21),(.345,.20),(.30,.17),(.292,.02),(.292,-.14),(.31,-.19),(.338,-.214),(.352,-.222),(.352,-.236),(.336,-.243),(.318,-.236),(.312,-.215)],40,'cream',node=W)
holes=[]
for i in range(8):
    a=i*pi/4+pi/8; holes.append(rnd([(cos(a-.27)*.268,sin(a-.27)*.268),(cos(a+.27)*.268,sin(a+.27)*.268),(cos(a+.20)*.178,sin(a+.20)*.178),(cos(a-.20)*.178,sin(a-.20)*.178)],.035,2))
dish=lambda x,y,z:(x,y,z-.125-.045*max(0,1-abs(math.hypot(x,y)-.17)/.12))
plate([arc(0,0,.297,0,351,40)]+holes,.014,'cream',dish,.004,W)
cyl((0,0,-.13),(0,0,-.20),.105,'cream',16,.095,W); cyl((0,0,-.20),(0,0,-.245),.062,'steel',12,.052,W)
for i in range(6): a=i*pi/3; cyl((cos(a)*.082,sin(a)*.082,-.19),(cos(a)*.082,sin(a)*.082,-.215),.013,'steel',6,node=W)
lathe([(.0,.03),(.19,.03),(.19,-.03),(.0,-.03)],20,'rust',node=W,fine=.6) # brake drum

# ---------- lower body ----------
AX=1.5; AY=.62; sheer=lambda s:(lambda x,y,z:(x,y,s*(.965-max(0,(1.05-y))*.12+z)))
for s in both:
    low=[(.62,.82),(.62,1.58),(-2.30,1.58),(-2.335,1.10),(-2.30,.95)]+arc(-AX,AY,.80,155.6,14.5,16)
    plate([low],.03,'paint',sheer(s),fine=1.25)
    fen=[(.625,.82)]+arc(AX,AY,.78,165,20,16)+[(2.36,.90),(2.40,1.30),(2.36,1.44),(.625,1.475)]
    plate([fen],.028,'paint',sheer(s),fine=1.25)
    top=lambda x,d:[(x,1.43-d,s*.974),(x,1.462-d,s*.966),(x,1.484-d,s*.936),(x,1.492-d,s*.86),(x,1.497-d,s*.58)]
    loft([top(.60,0),top(1.4,.003),top(2.1,.018),top(2.33,.03),top(2.395,.055)],'paint',fine=1.2)
    # rolled arches: a rubber flare standing out over the tyre
    for cx,r,a,b in ((-AX,.80,163,8),(AX,.78,168,12)):
        sec=[]
        for i in range(19):
            q=radians(a+(b-a)*i/18); m=sin(pi*i/18)**.35; pr=[(r+.055,.968),(r+.05,.99),(r+.012,1.06+.13*m),(r-.018,1.075+.145*m),(r-.04,1.07+.14*m),(r-.012,.955)]
            sec.append([(cx+cos(q)*R,AY+sin(q)*R,s*(z if y_ is None else z)) for (R,z) in pr for y_ in (None,)])
        loft(sec,'plastic',False,False)
        # the well behind it
        sec=[[(cx+cos(radians(a+(b-a)*i/10))*(r+.012),AY+sin(radians(a+(b-a)*i/10))*(r+.012),s*z) for z in (.95,.60)] for i in range(11)]; loft(sec,'rust',fine=.5)
        plate([[(cx+x_,y_) for x_,y_ in ((-.86,.80),(.86,.80),(.80,1.46),(-.80,1.46))]],.02,'rust',lambda x,y,z:(x,y,s*(.60+z)),fine=.5)
    # mud flaps, sill tube, hinges, handle, mirror
    for x in (-2.33,.68): box(x,.66,s*1.05,.016,.42,.26,'rubber',.004)
    tube([(.70,.80,s*.84),(.60,.70,s*1.02),(-.60,.70,s*1.02),(-.70,.80,s*.84)],.038,'coat',res=2)
    for x in (.30,-.35): cyl((x,.72,s*.5),(x,.70,s*1.0),.03,'coat',8,fine=.6)
    for y in (1.02,1.44): box(.535,y,s*.99,.11,.045,.03,'paint',.008); cyl((.50,y-.035,s*1.002),(.50,y+.035,s*1.002),.014,'steel',6)
    box(-.47,1.43,s*1.012,.15,.026,.022,'steel',.006); box(-.40,1.43,s*.992,.02,.03,.03,'steel',.004); box(-.54,1.43,s*.992,.02,.03,.03,'steel',.004)
    tube([(.46,1.60,s*.95),(.47,1.78,s*1.05),(.47,1.86,s*1.13)],.011,'coat',res=1)
    box(.47,1.86,s*1.15,.05,.24,.16,'coat',.018,f=lambda x,y,z,s=s:(x+z*s*.25,y,z)); box(.44,1.86,s*1.15,.006,.20,.13,'steel',.002,f=lambda x,y,z,s=s:(x+z*s*.25,y,z))
    cyl((.46,1.2,s*.96),(.46,1.2,s*.985),.0,'steel',4) if 0 else None
    # screen side: turn signal on the wing
    box(2.20,1.51,s*.80,.12,.05,.09,'coat',.012); box(2.225,1.518,s*.80,.10,.05,.075,'amber',.014,'lamps')
    # tail lamps
    box(-2.350,1.16,s*.815,.05,.30,.15,'coat',.012); box(-2.376,1.215,s*.815,.02,.15,.115,'tail',.008,'tail'); box(-2.376,1.085,s*.815,.02,.075,.115,'amber',.008,'tail')
# back panel and doors, floor
plate([rnd([(-.955,.86),(.955,.86),(.965,1.58),(-.965,1.58)],[.05,.05,0,0])],.03,'paint',lambda x,y,z:(-2.318+z-max(0,1.1-y)*-.06,y,x),fine=1.25)
plate([[(-2.3,-.9),(.62,-.9),(.62,.9),(-2.3,.9)]],.02,'rust',lambda x,y,z:(x,.86+z,y),fine=.5)
for y in (1.02,1.44):
    box(-2.345,y,.66,.028,.045,.16,'paint',.008); cyl((-2.355,y-.035,.75),(-2.355,y+.035,.75),.014,'steel',6)
# bonnet, cowl, nose
def hood(x,w,t,d=0): return [(x,1.47-d,-w),(x,1.565+t-d,-w),(x,1.600+t-d,-w+.022),(x,1.622+t-d,-w+.07),(x,1.645+t-d,-w*.5),(x,1.655+t-d,0),(x,1.645+t-d,w*.5),(x,1.622+t-d,w-.07),(x,1.600+t-d,w-.022),(x,1.565+t-d,w),(x,1.47-d,w)]
loft([hood(.80,.715,0),hood(1.3,.695,-.003),hood(1.9,.665,-.022),hood(2.25,.645,-.045),hood(2.35,.638,-.062),hood(2.40,.63,-.085,.012),hood(2.418,.62,-.12,.03)],'paint',fine=1.3)
loft([[(x,y,z) for x,y in ((.60,1.585),(.66,1.60),(.80,1.612))] for z in (-.96,-.8,.8,.96)],'paint'); loft([[(.60,1.47,z),(.60,1.60,z)] for z in (-.96,.96)],'paint')
loft([[(.80,1.47,z),(.80,1.612 if abs(z)<.9 else 1.55,z)] for z in (-.96,.96)],'paint')
for s in both: loft([[(x,1.44,s*.96),(x,t,s*.96)] for x,t in ((.60,1.585),(.66,1.60),(.80,1.612))],'paint'); plate([[(.60,1.40),(.84,1.40),(.84,1.60),(.60,1.60)]],.02,'paint',lambda x,y,z,s=s:(x,y,s*(.70+z)))
nose=rnd([(-.95,.98),(.95,.98),(.955,1.43),(.64,1.49),(-.64,1.49),(-.955,1.43)],[.07,.07,.05,.04,.04,.05])
gate=rnd([(-.37,1.11),(.37,1.11),(.37,1.395),(-.37,1.395)],.03,2); eye=lambda s:arc(s*.555,1.25,.142,0,345,18)
plate([nose,gate,eye(1),eye(-1)],.034,'paint',lambda x,y,z:(2.395+z-max(0,y-1.4)*.1,y,x),fine=1.3)
ring=rnd([(-.745,1.072),(.745,1.072),(.745,1.432),(-.745,1.432)],.11,4)
plate([ring,gate,eye(1),eye(-1)],.022,'cream',lambda x,y,z:(2.422+z-max(0,y-1.4)*.1,y,x),.007,fine=1.3)
plate([[(-.40,1.08),(.40,1.08),(.40,1.42),(-.40,1.42)]],.01,'grid',lambda x,y,z:(2.36+z,y,x))
for i in range(7): box(2.402,1.14+i*.037,0,.02,.012,.74,'coat',0)
for z in (-.125,.125): box(2.408,1.252,z,.02,.29,.014,'coat',0)
for s in both:
    lathe([(.142,2.42),(.150,2.438),(.138,2.446),(.124,2.436),(.118,2.40)],20,'steel',(0,1.25,s*.555),'x')
    lathe([(.120,2.408),(.10,2.424),(.06,2.436),(.0005,2.44)],20,'lamp',(0,1.25,s*.555),'x','lamps')
    lathe([(.126,2.40),(.07,2.33),(.0005,2.31)],14,'steel',(0,1.25,s*.555),'x',fine=.7)
    tube([(1.22,1.632,s*.60),(1.25,1.655,s*.655),(1.25,1.60,s*.69),(1.25,1.50,s*.70)],.009,'steel',res=1) # bonnet clips
for z in (-.4,.05): tube([(.70,1.625,z),(.63,1.66,z+.05),(.545,2.0,z+.36)],.008,'coat',res=1) # wipers

# ---------- cab ----------
up=lambda s:(lambda x,y,z:(x,y,s*(.945-(y-1.58)*.135+z)))
gl=[]
wa=rnd([(-.50,1.675),(.455,1.675),(.335,2.36),(-.50,2.36)],.055); wb=rnd([(-2.13,1.675),(-.70,1.675),(-.70,2.36),(-2.08,2.36)],.075)
for s in both:
    side=[(.60,1.575),(.395,2.52),(-2.235,2.52),(-2.315,1.575)]
    plate([side,wa,wb],.034,'paint',up(s),fine=1.25)
    for w in (wa,wb):
        o=curve([[(p[0],p[1],0) for p in w]],0,.012,1,False,True); put(o,'rubber',f=lambda x,y,z,s=s:(x,y,s*(.945-(y-1.58)*.135+.016+z)))
        plate([w],.006,'glass',up(s),.0,'glass')
    tube([(.42,2.515,s*.838),(-.9,2.522,s*.840),(-2.26,2.515,s*.838)],.014,'cream',res=1)
rear=[(-.945,1.575),(.945,1.575),(.82,2.52),(-.82,2.52)]; wr=rnd([(-.66,1.70),(.66,1.70),(.60,2.33),(-.60,2.33)],.075)
rf=lambda x,y,z:(-2.318+(y-1.58)*.085+z,y,x)
plate([rear,wr],.034,'paint',rf,fine=1.25); plate([wr],.006,'glass',rf,0,'glass'); put(curve([[(p[0],p[1],0) for p in wr]],0,.012,1,False,True),'rubber',f=lambda x,y,z:(-2.334+(y-1.58)*.085+z,y,x))
scr=[(-.94,1.59),(.94,1.59),(.825,2.52),(-.825,2.52)]; ws=rnd([(-.82,1.70),(.82,1.70),(.735,2.40),(-.735,2.40)],.07)
sf=lambda x,y,z:(.605-(y-1.58)*.222+z,y,x)
plate([scr,ws],.04,'paint',sf,fine=1.25); plate([ws],.006,'glass',sf,0,'glass'); put(curve([[(p[0],p[1],0) for p in ws]],0,.013,1,False,True),'rubber',f=lambda x,y,z:(.625-(y-1.58)*.222+z,y,x))
def roof(x,k=1,d=0):
    r=[(.834,2.505),(.836,2.535),(.812,2.568),(.76,2.590),(.42,2.618),(0,2.628)]; q=[(x,y-d,z*k) for z,y in r]; return q+[(a,b,-c) for a,b,c in q[-2::-1]]
loft([roof(.445,.985,.07),roof(.43,.99,.035),roof(.38,1,.010),roof(.1),roof(-1.0),roof(-2.0),roof(-2.19,1,.010),roof(-2.25,.99,.035),roof(-2.27,.985,.07)],'cream',fine=1.25)
# inside
box(.42,1.50,0,.34,.26,1.76,'plastic',.05,fine=.6); box(.30,1.60,-.42,.10,.10,.42,'plastic',.03,fine=.6)
put(curve([[(cos(i*pi/8)*.21,sin(i*pi/8)*.21,0) for i in range(16)]],0,.016,1,False,True),'plastic',f=lambda x,y,z:(.13+y*.42+z,1.66+y*.9,-.42+x)); cyl((.13,1.66,-.42),(.40,1.50,-.42),.025,'plastic',8,fine=.5)
for z in (-.42,.42):
    box(-.22,1.22,z,.56,.18,.56,'leather',.05,fine=.8); box(-.50,1.60,z,.15,.72,.54,'leather',.05,f=lambda x,y,zz:(x-y*.18,y,zz),fine=.8); box(-.59,2.03,z,.10,.20,.28,'leather',.04,fine=.8); box(-.2,1.0,z,.5,.28,.4,'plastic',.02,fine=.4)
box(-1.45,1.22,0,.52,.18,1.20,'leather',.05,fine=.6); box(-1.75,1.58,0,.15,.62,1.20,'leather',.05,fine=.6)

# ---------- steel at both ends, and what hangs below ----------
bar=lambda x0,y0,y1,d:[(x0,y0),(x0+d,y0),(x0+d,y1),(x0,y1)]
def bumper(x,w,y0,y1,d,cut):
    sec=[]
    for z,k,l in ((-w,.55,cut),(-w+.16,1,0),(w-.16,1,0),(w,.55,cut)): sec.append([(x-cut*0.0-(0.16 if k<1 else 0)*(1 if d>0 else -1),y0+l,z),(x+d-(0.16 if k<1 else 0)*(1 if d>0 else -1),y0+l+.015,z),(x+d-(0.16 if k<1 else 0)*(1 if d>0 else -1),y1-.015,z),(x-(0.16 if k<1 else 0)*(1 if d>0 else -1),y1,z)])
    loft(sec,'coat',True,True,smooth=False)
bumper(2.44,1.12,.80,1.0,.15,.05); bumper(-2.41,1.10,.78,.93,-.12,.04)
tube([(2.52,.98,-.42),(2.55,1.30,-.39),(2.55,1.345,-.33),(2.55,1.345,.33),(2.55,1.30,.39),(2.52,.98,.42)],.030,'coat')
tube([(2.55,1.17,-.40),(2.55,1.17,.40)],.022,'coat')
cyl((2.50,1.075,-.22),(2.50,1.075,.22),.062,'steel',12); box(2.50,1.075,.29,.17,.17,.14,'coat',.02); box(2.50,1.075,-.29,.17,.17,.14,'coat',.02)
box(2.60,.90,0,.03,.11,.34,'steel',.01); cyl((2.622,.915,-.12),(2.622,.915,.12),.018,'steel',8); tube([(2.625,.90,0),(2.65,.85,.01),(2.64,.80,.03),(2.61,.80,.03)],.014,'red',res=1)
for s in both:
    for x,d in ((2.60,1),(-2.54,-1)):
        hz=.62 if d>0 else .48; box(x,.86,s*hz,.05,.09,.03,'coat',.006); tube([(x+d*(.02+.035*sin(a)),.835-.045*(1-cos(a)),s*hz+.036*cos(a)) if 0 else (x+d*.03,.82-.04*sin(a),s*hz+.04*cos(a)) for a in [i*pi/6 for i in range(-1,8)]],.012,'red',res=1)
    box(0.05,.72,s*.44,4.75,.12,.08,'rust',.008,fine=.5)
    for cx in (AX,-AX):
        for k in range(3): box(cx,.635+k*.017,s*.66,1.05-.26*k if k else 1.15,.015,.07,'rust',0,f=lambda x,y,z:(x,y+.07*(x/.55)**2,z),fine=.5)
        cyl((cx-.12,.62,s*.60),(cx-.18,1.15,s*.56),.032,'coat',8,fine=.6)
cyl((-2.50,.82,0),(-2.62,.82,0),.035,'coat',8); lathe([(.0005,.085),(.03,.08),(.036,.05),(.03,.025),(.02,.0),(.02,-.04)],10,'steel',(-2.62,.83,0),'y')
for cx in (AX,-AX):
    cyl((cx,.60,-.90),(cx,.60,.90),.052,'rust',10,fine=.6); lathe([(.0005,-.17),(.10,-.13),(.155,-.03),(.155,.03),(.10,.13),(.0005,.17)],14,'rust',(cx,.60,.12),'x',fine=.6)
cyl((1.4,.62,.12),(.2,.72,.1),.032,'rust',8,fine=.5); cyl((-1.4,.62,.12),(-.2,.72,.1),.032,'rust',8,fine=.5); box(0,.72,.06,.5,.24,.36,'rust',.04,fine=.5)
tube([(.6,.70,-.32),(-1.0,.70,-.34),(-1.9,.76,-.70),(-2.44,.72,-.74)],.034,'rust',fine=.6); box(-.55,.68,-.33,.62,.14,.22,'rust',.05,fine=.5); box(-2.0,.76,.05,.42,.18,.66,'rust',.03,fine=.5)
box(-2.537,.862,.76,.012,.115,.36,'plastic',.003,fine=2.2); box(2.60,.905,-.72,.012,.115,.36,'plastic',.003,fine=2.2)
# spare wheel's carrier (the wheel itself is drawn from the wheel mesh)
box(-2.36,1.40,0,.07,.34,.34,'coat',.01); cyl((-2.36,1.40,0),(-2.47,1.40,0),.09,'coat',10); tube([(-2.36,.98,.62),(-2.37,1.36,.30),(-2.37,1.40,0)],.022,'coat',res=1)

# ---------- roof rack and what lives on it ----------
rk=rnd([(.22,-.70),(.22,.70),(-2.12,.70),(-2.12,-.70)],.14)
for y,r in ((2.70,.016),(2.82,.018)): tube([(x,y,z) for x,z in rk],r,'coat',True,1)
for i in range(9): x=.12-i*.266; tube([(x,2.70,-.70),(x,2.70,.70)],.010,'coat',res=1)
for x in (.0,-.65,-1.3,-1.95):
    for s in both: tube([(x,2.82,s*.70),(x,2.70,s*.70),(x,2.60,s*.79),(x,2.52,s*.848)],.012,'coat',res=1)
for z in (-.22,.22): tube([(.22,2.70,z),(.22,2.82,z)],.010,'coat',res=1); tube([(-2.12,2.70,z),(-2.12,2.82,z)],.010,'coat',res=1)
def can(x,z,ry=0):
    out_=rnd([(-.23,-.165),(.23,-.165),(.23,.10),(.16,.165),(-.23,.165)],.03,2); plate([out_],.15,'red',lambda a,b,c:(x+a*cos(ry)+b*sin(ry),2.79+c,z-a*sin(ry)+b*cos(ry)),.02); plate([rnd([(-.17,-.11),(.17,-.11),(.17,.07),(-.17,.10)],.02,1)],.165,'red',lambda a,b,c:(x+a*cos(ry)+b*sin(ry),2.79+c,z-a*sin(ry)+b*cos(ry)),.004)
can(-1.78,-.42); can(-1.78,-.03)
lathe([(.0005,-.40),(.09,-.40),(.115,-.375),(.105,-.2),(.113,-.02),(.104,.18),(.115,.375),(.09,.40),(.0005,.40)],14,'canvas',(-1.38,2.82,.18),'z')
for z in (-.06,.40): put(curve([[(-1.38+cos(i*pi/7)*.112,2.82+sin(i*pi/7)*.112,z) for i in range(14)]],0,.009,1,False,True),'leather')
box(-.82,2.80,-.28,.56,.19,.62,'wood',.008); box(-.82,2.80,.36,.44,.17,.44,'canvas',.06)

for ob in bpy.context.scene.objects: ob.select_set(False)
spare=None
def join(node):
    L=parts[node]
    for o in L:
        a=o.data.attributes.new('fine','FLOAT','FACE'); a.data.foreach_set('value',[o['fine']]*len(o.data.polygons))
    for o in bpy.context.scene.objects: o.select_set(False)
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active=L[0]; bpy.ops.object.join(); o=bpy.context.view_layer.objects.active; o.name=node; o.data.name=node
    m=o.modifiers.new('t','TRIANGULATE'); bpy.ops.object.modifier_apply(modifier='t')
    bpy.ops.object.shade_smooth_by_angle(angle=radians(38)); o.data.calc_loop_triangles(); print(node,len(o.data.loop_triangles),[m.name for m in o.data.materials]); return o
for n in parts: join(n)
bpy.ops.wm.save_as_mainfile(filepath=out+'/model.blend')
