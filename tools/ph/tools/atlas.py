import sys, numpy as np
from PIL import Image, ImageFilter
bake, ref, out = sys.argv[1], sys.argv[2], sys.argv[3]
lin = lambda x: np.where(x<=0.04045, x/12.92, ((x+0.055)/1.055)**2.4)
enc = lambda x: np.where(x<=0.0031308, x*12.92, 1.055*np.clip(x,0,1)**(1/2.4)-0.055)
load = lambda p, mode='RGB': np.asarray(Image.open(p).convert(mode), np.float32)/255
target = lin(load(ref)).reshape(-1,3).mean(0)
SLOT = {'a':(0,0),'b':(1,0),'c':(0,1),'f':(1,1)}
# the game stretches the boulders into shape, so the normals are turned here, once, to match
PRE = {'a':(1.0,1.45,1.6),'b':(1.05,1.2,0.95),'c':(1,1,1),'f':(1,1,1)}   # in the game's axes: x, up, z
col = Image.new('RGB',(2048,2048)); nor = Image.new('RGB',(1024,1024))
for k,(sx,sy) in SLOT.items():
    d = lin(load(f'{bake}/{k}_DIFFUSE.png')); ao = load(f'{bake}/{k}_AO.png','L')[...,None]
    used = d.sum(2) > 0.002
    d = d * (0.34 + 0.66*ao**1.5) # the light that never reaches the cracks, painted in once
    d *= (target*0.97 / d[used].mean(0))
    grey = (d*[0.3,0.6,0.1]).sum(2,keepdims=True) / (target*[0.3,0.6,0.1]).sum()
    keep = 0.45 if k in 'cf' else 0.7            # green moss does not belong in this desert
    d = grey*target*0.97*(1-keep) + d*keep
    d[~used] = target*0.8                        # no black creeping in from the gaps when seen far off
    im = Image.fromarray((enc(d)*255+0.5).astype(np.uint8))
    im = im.filter(ImageFilter.UnsharpMask(radius=2.2, percent=70, threshold=2))
    col.paste(im,(sx*1024,sy*1024))
    n = load(f'{bake}/{k}_NORMAL.png')*2-1          # Blender axes: x, y, z-up
    g = np.stack([n[...,0], n[...,2], -n[...,1]], -1) # the game's axes
    g /= np.array(PRE[k], np.float32); g /= np.maximum(np.linalg.norm(g,axis=2,keepdims=True),1e-5)
    nor.paste(Image.fromarray(((g*0.5+0.5)*255+0.5).astype(np.uint8)).resize((512,512), Image.LANCZOS),(sx*512,sy*512))
    print(k, 'mean after', np.round(lin(np.asarray(im,np.float32)/255)[used].mean(0),3), 'target', np.round(target,3))
col.save(out+'/rock_atlas.jpg', quality=84); nor.save(out+'/rock_nor.jpg', quality=88)
