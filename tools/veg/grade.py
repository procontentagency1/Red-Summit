# Plant colours brought together with the earth and the sky, and the ground photographs made crisper. Costs nothing while playing.
from PIL import Image, ImageFilter
import numpy as np
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
im=np.asarray(Image.open('veg/veg.webp').convert('RGBA'),np.float32).copy()
def tile(x0,y0,w,h,hue,pull,gain,soft=0.,root=1.,root_h=.45,keep=1.):
    t=im[y0:y0+h,x0:x0+w,:3]; a=im[y0:y0+h,x0:x0+w,3]
    lum=(t*[.3,.55,.15]).sum(-1,keepdims=True)
    c=t*(1-pull)+lum*np.array(hue)*pull          # towards one family of colour
    l=(c*[.3,.55,.15]).sum(-1,keepdims=True)
    c*=1-soft*smooth(110,200,l)                   # no glowing blades
    up=(h-1-np.arange(h))/h                       # 0 at the root
    c*=(root+(1-root)*smooth(0,root_h,up))[:,None,None] # dark where the blades crowd together
    im[y0:y0+h,x0:x0+w,:3]=np.clip(c*gain,0,255)
tile(1536,512,512,512,(1.08,.98,.72),.6,1.0,soft=.24,root=.6,root_h=.55)   # dry grass: straw, not orange
tile(1536,0,512,512,(.94,1.04,.64),.36,1.14,soft=.24,root=.66,root_h=.55)    # green grass: olive, dark at the foot
tile(1024,0,512,512,(.9,1.04,.66),.22,.97,soft=.12)                       # broad leaves
tile(1024,512,256,512,(.88,1.04,.66),.28,.9,soft=.2,root=.6)              # fern
tile(0,0,1024,1024,(.92,1.02,.8),.12,1.02)                                # needles
Image.fromarray(im.astype(np.uint8),'RGBA').save('web/tex/veg.webp',quality=90,alpha_quality=100,method=5,exact=True)
for n in ('red_d','dry_d','mud_d','turf_d'):
    g=Image.open('veg/%s.jpg'%n).convert('RGB').filter(ImageFilter.UnsharpMask(radius=1.4,percent=55,threshold=2))
    g.save('web/tex/%s.jpg'%n,quality=88,subsampling=0 if n!='turf_d' else 2)
