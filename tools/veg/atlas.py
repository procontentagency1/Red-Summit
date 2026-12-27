# foliage atlas built from CC0 photographs (Poly Haven)
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageChops
import random, math
import os; S=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
T=S+'dl/tex/'
random.seed(7)
def cut(n,box,island=False):
    d=Image.open(T+n+'_diff.jpg').convert('RGB').crop(box); a=Image.open(T+n+'_alpha.jpg').convert('L').crop(box)
    if island: # the padding round a UV island is white in the mask: flood it away from the border
        W,H=a.size
        for x in range(0,W,6):
            for y in (0,H-1):
                if a.getpixel((x,y))>100: ImageDraw.floodfill(a,(x,y),0,thresh=150)
        for y in range(0,H,6):
            for x in (0,W-1):
                if a.getpixel((x,y))>100: ImageDraw.floodfill(a,(x,y),0,thresh=150)
    r=d.convert('RGBA'); r.putalpha(a); return r.crop(a.point(lambda v:255 if v>100 else 0).getbbox())
def shade(im,k,warm=1.0):
    r,g,b,a=im.split()
    return Image.merge('RGBA',(r.point(lambda v:min(255,int(v*k*warm))),g.point(lambda v:min(255,int(v*k))),b.point(lambda v:min(255,int(v*k/warm))),a))
def put(canvas,im,anchor,pos,angle,scale):
    # anchor = point of the sprite (fraction) that lands on pos; angle counter-clockwise in degrees
    w,h=im.size; im=im.resize((max(1,int(w*scale)),max(1,int(h*scale))),Image.LANCZOS); w,h=im.size
    pad=int(math.hypot(w,h))+4; big=Image.new('RGBA',(pad*2,pad*2)); big.alpha_composite(im,(int(pad-anchor[0]*w),int(pad-anchor[1]*h)))
    big=big.rotate(angle,Image.BICUBIC,center=(pad,pad))
    x,y=int(pos[0]-pad),int(pos[1]-pad)
    canvas.alpha_composite(big.crop((max(0,-x),max(0,-y),min(big.width,canvas.width-x),min(big.height,canvas.height-y))),(max(0,x),max(0,y)))
def dilate(im,colour):
    # transparent texels take the colour of their neighbours so small mips have no dark rims
    base=Image.new('RGB',im.size,colour); rgb=im.convert('RGB'); a=im.getchannel('A')
    for r in (64,32,16,8,4,2):
        pm=Image.composite(rgb,Image.new('RGB',im.size),a.point(lambda v:255 if v>128 else 0))
        bl=pm.filter(ImageFilter.BoxBlur(r)); wt=a.point(lambda v:255 if v>128 else 0).filter(ImageFilter.BoxBlur(r))
        import numpy as np
        p=np.asarray(bl,dtype=np.float32); w=np.asarray(wt,dtype=np.float32)/255.0
        o=np.asarray(base,dtype=np.float32).copy(); m=w>0.004; o[m]=p[m]/w[m][:,None]
        base=Image.fromarray(o.clip(0,255).astype(np.uint8))
    out=Image.composite(rgb,base,a.point(lambda v:255 if v>96 else 0)); out.putalpha(a); return out

# 1. a pine bough, seen from above: trunk end left, tip right
twA=cut('pine_tree_01_twig',(0,0,270,470),True)          # points up
bough=Image.new('RGBA',(1024,1024))
def wood(layer,pts,w0,w1,col):
    d=ImageDraw.Draw(layer)
    for i in range(len(pts)-1):
        w=w0+(w1-w0)*i/(len(pts)-1); d.line([pts[i],pts[i+1]],fill=col,width=int(w))
stem=[(0,512+6*math.sin(i)) for i in range(1)]+[(i*96,512+10*math.sin(i*1.3)) for i in range(1,10)]
wood(bough,stem,26,6,(66,48,34,255))
for layer,(k,count,sc) in enumerate([(0.55,20,0.86),(0.82,18,0.9),(1.12,16,0.84)]):
    for i in range(count):
        t=(i+random.random()*0.6)/count; x=40+t*820
        side=1 if i%2 else -1; ang=side*(62-30*t+random.uniform(-9,9))   # from the stem, leaning to the tip
        length=(1.0-0.55*t**1.6)*random.uniform(0.82,1.1)*sc
        put(bough,shade(twA,k*random.uniform(0.9,1.1),random.uniform(0.96,1.1)),(0.5,0.97),(x,512+side*random.uniform(2,14)),-90+ang,length*(470/twA.height)*0.98)
    if layer==1: wood(bough,stem,20,5,(84,62,42,255))
put(bough,shade(twA,1.15,1.05),(0.5,0.97),(720,512),-90,0.72)
bough=dilate(bough,(66,76,44))

# 2. a clump of broad leaves
leaves=[]
sheet_a=Image.open(T+'island_tree_02_leaves_alpha.jpg').convert('L')
for box in [(0,0,190,520),(190,0,400,520),(400,0,520,520),(520,0,690,520),(690,0,860,520),(0,540,220,1024),(220,540,400,1024),(400,540,580,1024)]:
    s=sheet_a.crop(box).point(lambda v:255 if v>100 else 0); bb=s.getbbox()
    if bb: leaves.append(cut('island_tree_02_leaves',(box[0]+bb[0],box[1]+bb[1],box[0]+bb[2],box[1]+bb[3])))
clump=Image.new('RGBA',(1024,1024)); d=ImageDraw.Draw(clump)
for i in range(16):
    a=i/16*6.283+random.uniform(-.2,.2); r=random.uniform(230,400)
    p=[(512,540),(512+math.cos(a)*r*0.5+random.uniform(-40,40),520+math.sin(a)*r*0.5),(512+math.cos(a)*r,520+math.sin(a)*r)]
    d.line(p,fill=(58,44,30,255),width=9,joint='curve')
for k,count,rad in [(0.5,150,330),(0.72,170,370),(0.98,170,390),(1.25,90,360)]:
    for i in range(count):
        a=random.random()*6.283; r=math.sqrt(random.random())*rad*(1+0.14*math.sin(a*5+k*7))
        x,y=512+math.cos(a)*r,512+math.sin(a)*r*0.92
        lf=random.choice(leaves); hi=1.0+0.18*max(0,(512-y)/rad)
        put(clump,shade(lf,k*hi*random.uniform(0.85,1.12),random.uniform(0.9,1.14)),(0.5,0.9),(x,y),math.degrees(-a)-90+random.uniform(-70,70),random.uniform(95,135)/lf.height)
clump=dilate(clump,(72,92,36))

# 3. a tuft of grass, seen from the side
tufts=[cut('grass_medium_01',b) for b in [(205,762,492,898),(600,772,815,872),(30,890,205,998),(245,905,510,1004),(590,890,810,1012)]]
grass=Image.new('RGBA',(1024,1024))
for k,count,hh,spread in [(0.8,7,760,200),(1.15,7,940,160),(1.55,6,700,220),(2.0,4,500,200)]:
    for i in range(count):
        t=tufts[random.randrange(5)]; x=512+random.uniform(-spread,spread); h=hh*random.uniform(0.75,1.05)*(1-0.3*abs(x-512)/spread)
        sc=h/t.height; w=min(t.width*sc,540); im=t.resize((int(w),int(h)),Image.LANCZOS)
        im=shade(im,k*random.uniform(0.88,1.12),random.uniform(0.95,1.15))
        put(grass,im,(0.5,1.0),(x,1030),-(x-512)/spread*10+random.uniform(-6,6),1.0)
env=Image.new('L',(1024,1024),0); ImageDraw.Draw(env).ellipse((52,70,972,1990),fill=255); grass.putalpha(ImageChops.multiply(grass.getchannel('A'),env))
grass=dilate(grass,(104,118,52))
def gold(im):
    r,g,b,a=im.split(); l=Image.merge('RGB',(r,g,b)).convert('L')
    return Image.merge('RGBA',(l.point(lambda v:min(255,int(v*1.32+22))),l.point(lambda v:min(255,int(v*1.06+14))),l.point(lambda v:min(255,int(v*0.56+6))),a))
dry=gold(grass)

# 4. one fern frond, stalk at the bottom
fa=Image.open(T+'fern_02_alpha.jpg').convert('L').crop((280,0,500,800)).point(lambda v:255 if v>100 else 0).getbbox()
frond=cut('fern_02',(280+fa[0],fa[1],280+fa[2],fa[3]))
fern=Image.new('RGBA',(512,1024)); put(fern,shade(frond,1.5,0.98),(0.5,1.0),(256,1022),0,min(1010/frond.height,500/frond.width))
fern=dilate(fern,(74,108,40))

atlas=Image.new('RGBA',(2048,1024))
atlas.paste(bough,(0,0))
atlas.paste(clump.resize((512,512),Image.LANCZOS),(1024,0))
atlas.paste(grass.resize((512,512),Image.LANCZOS),(1536,0))
atlas.paste(fern.resize((256,512),Image.LANCZOS),(1024,512))
atlas.paste(dry.resize((512,512),Image.LANCZOS),(1536,512))
atlas.save('veg.webp','WEBP',quality=86,alpha_quality=90,exact=True,method=6)
bg=Image.new('RGBA',atlas.size,(150,190,235,255)); bg.alpha_composite(atlas); bg.convert('RGB').resize((1536,768)).save('veg_look.png')
# barks side by side: pine left, broadleaf right
bk=Image.new('RGB',(512,1024))
for i,n in enumerate(['pine_bark','bark_brown_02']):
    bk.paste(Image.open(T+n+'.jpg').convert('RGB').resize((512,1024),Image.LANCZOS).crop((0,0,256,1024)),(i*256,0))
bk.save('bark.jpg',quality=86)
import os; print(os.path.getsize('veg.webp'),os.path.getsize('bark.jpg'),len(leaves))
