# python3 -I tools/splash.py OUT.png  (kept in the game as tex/splash.jpg, quality 90, 4:4:4)
# Sixteen pictures of liquid tearing apart: 4 kinds across, 4 moments down. Red = thickness, green and blue = which way the surface leans.
# The flight direction is to the right. Ligaments are rows of drops thrown at slightly different speeds and joined by a smooth field.
import sys, numpy as np
from PIL import Image
S=128; K=2; N=S*K; rng=np.random.default_rng(5); out=np.zeros((S*4,S*4,3),np.uint8)
yy,xx=np.mgrid[0:N,0:N]; X=(xx+.5)/N*2-1; Y=1-(yy+.5)/N*2
kinds=[dict(f=11,spread=1.15,core=.20,n=30,fan=.50),dict(f=7,spread=.62,core=.15,n=34,fan=.40),dict(f=16,spread=2.6,core=.13,n=18,fan=.44),dict(f=9,spread=1.7,core=.24,n=22,fan=.34)]
for k,c in enumerate(kinds):
    P=[]
    for f in range(c['f']):
        a=rng.normal(0,c['spread']*.5); v=c['fan']*1.55*rng.uniform(.5,1.25); bend=rng.normal(0,.35); w=rng.uniform(.6,1.25)
        for i in range(c['n']):
            s=(i+rng.random())/c['n']; P.append((a+bend*s*s+rng.normal(0,.03),v*(.12+.95*s)*(1+.10*np.sin(9*s+f*2)*s),(.040*(1-s)**1.1+.0095+.020*(rng.random()**5))*w,rng.normal(0,.05,2),s))
    for _ in range(70): P.append((rng.normal(0,c['spread']*.75),c['fan']*1.5*rng.uniform(.4,1.5),.006+.017*rng.random()**3,rng.normal(0,.05,2),1.4))
    for t in range(4):
        q=[.42,.68,.88,1.06][t]; F=np.zeros((N,N))
        core=c['core']*[.75,.50,.26,.10][t]; F+=1.5*np.exp(-((X+.40-.06*t)**2/(core*1.25)**2+Y**2/core**2)*1.6)*(1-.2*t)*.8
        for a,v,r,j,s in P:
            x=-.42+np.cos(a)*v*q*1.55+j[0]*q*q; y=np.sin(a)*v*q*1.35+j[1]*q*q; r=r*(1.12-.30*t*(.4+.6*min(s,1)))
            if r<.005: continue
            m=int(r*3*N/2)+2; cx,cy=int((x+1)/2*N),int((1-y)/2*N); x0,x1,y0,y1=max(cx-m,0),min(cx+m,N),max(cy-m,0),min(cy+m,N)
            if x0<x1 and y0<y1: F[y0:y1,x0:x1]+=1.25*np.exp(-((X[y0:y1,x0:x1]-x)**2+(Y[y0:y1,x0:x1]-y)**2)/(r*r)*.9)
        edge=np.clip((1-np.maximum(np.abs(X),np.abs(Y)))/.10,0,1); T=1-np.exp(-F*1.1); T*=edge
        h=np.log1p(F*2.2)*.055; gy,gx=np.gradient(h,2/N); nx,ny=-gx,gy; l=np.sqrt(nx*nx+ny*ny+1); im=np.stack([T,nx/l*.5+.5,ny/l*.5+.5],-1)
        im=im.reshape(S,K,S,K,3).mean((1,3)); out[t*S:(t+1)*S,k*S:(k+1)*S]=(np.clip(im,0,1)*255+.5).astype(np.uint8)
Image.fromarray(out).save(sys.argv[1],optimize=True)
