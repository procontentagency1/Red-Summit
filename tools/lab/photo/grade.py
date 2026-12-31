# python grade.py in.exr out.jpg [exposure] : from light to picture, with the haze of the swamp, close to its print
import sys,numpy as np,OpenImageIO as oi
from PIL import Image
f=oi.ImageInput.open(sys.argv[1]); a={}; i=0
while f.seek_subimage(i,0):
  sp=f.spec(); q=f.read_image(i,0,0,sp.nchannels,'float'); [a.__setitem__(n,q[...,k]) for k,n in enumerate(sp.channelnames)]; i+=1
g=lambda e:next(v for k,v in a.items() if k.endswith(e) and ('ombined' in k or 'epth' in k or len(k)<3)); c=np.stack([g('R'),g('G'),g('B')],-1)*float(sys.argv[3] if len(sys.argv)>3 else 1)
d=next(v for k,v in a.items() if 'epth' in k or k=='Z')[...,None]; k=(1-np.exp(-np.maximum(np.minimum(d,400)-12,0)*.0045))*.86*(d<1e4); t=np.clip((d-25)/85,0,1); c=np.where(d>1e4,c*np.array([.30,.37,.46]),c); x=c*(1-k)+(np.array([.20,.19,.145])*(1-t)+np.array([.21,.245,.28])*t)*k
x=np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)**(1/2.2); l=(x@np.array([.3,.59,.11]))[...,None]; x=l+(x-l)*.95
Image.fromarray((np.clip(x,0,1)*255+.5).astype('u1')).save(sys.argv[2],quality=94); print('##',np.percentile(l,[1,10,50,90,99]).round(3))
