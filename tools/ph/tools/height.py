# height of the ground, recovered from its normal maps (they tile, so an FFT integration does it)
import sys, numpy as np
from PIL import Image
web=sys.argv[1]
def height(name):
    n=np.asarray(Image.open(f'{web}/tex/{name}.jpg').convert('RGB').resize((512,512),Image.LANCZOS),np.float32)/255*2-1
    z=np.clip(n[...,2],0.25,1)
    p=-n[...,0]/z; q=n[...,1]/z          # slopes to the right and downwards in the picture
    u=np.fft.fftfreq(512)*2*np.pi; U,V=np.meshgrid(u,u)
    D=U**2+V**2; D[0,0]=1
    H=(-1j*U*np.fft.fft2(p)-1j*V*np.fft.fft2(q))/D; H[0,0]=0
    h=np.real(np.fft.ifft2(H))
    # keep the stones, drop the long swells that integration invents
    F=np.fft.fft2(h); F[np.sqrt(D)<2*np.pi*5/512]*=0.15; h=np.real(np.fft.ifft2(F))
    lo,hi=np.percentile(h,[2,98]); return np.clip((h-lo)/(hi-lo),0,1)
r=height('dry_n'); g=height('mud_n')
out=np.stack([r,g,np.zeros_like(r)],-1)
Image.fromarray((out*255+0.5).astype(np.uint8)).save(f'{web}/tex/ground_h.jpg',quality=92)
