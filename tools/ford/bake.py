# The ford, painted and lit ahead of time: ruts with tread marks, gravel, river stones, leaves, cracks, puddles.
import json, numpy as np
from PIL import Image, ImageDraw, ImageFilter
rng=np.random.default_rng(7)
d=json.load(open('ford/data.json')); N=d['N']; S=d['S']; cx,cz=d['cx'],d['cz']; level=d['level']
T=2048; PX=S/T
def up(a,size):
    im=Image.fromarray(np.asarray(a,np.float32),'F'); return np.array(im.resize((size,size),Image.BILINEAR),np.float32)
# pixel centres of the map in world metres: column = x, row = z
g=(np.arange(T)+.5)*PX-S/2; X,Z=np.meshgrid(g+cx,g+cz)
# coarse grid has its samples ON the edges: resample it onto pixel centres
c=np.linspace(-S/2,S/2,N); H=np.array(d['h'],np.float32).reshape(N,N)
def sample(G):
    fx=(g+S/2)/S*(N-1); i=np.clip(fx.astype(int),0,N-2); f=(fx-i).astype(np.float32)
    a=G[:,i]*(1-f)+G[:,i+1]*f; return a[i,:]*(1-f)[:,None]+a[i+1,:]*f[:,None]
h0=sample(H)
def noise(scale,seed):
    r=np.random.default_rng(seed); n=max(2,int(S/scale)+2); a=r.random((n,n)).astype(np.float32)
    im=Image.fromarray(a,'F').resize((int(n*scale/PX),)*2,Image.BICUBIC); return np.array(im,np.float32)[:T,:T]
n1,n2,n3,n4=noise(3.1,1),noise(.9,2),noise(.28,3),noise(.09,4)
# distance across the road (signed) and along it
road=np.array([[p[0],p[1]] for p in d['road']],np.float32)
best=np.full((T,T),1e9,np.float32); across=np.zeros((T,T),np.float32); along=np.zeros((T,T),np.float32); s=0.
for a,b in zip(road[:-1],road[1:]):
    e=b-a; L=float(np.hypot(*e)); ux,uz=e/L
    rx,rz=X-a[0],Z-a[1]; t=np.clip(rx*ux+rz*uz,0,L).astype(np.float32); qx,qz=rx-ux*t,rz-uz*t; q=(qx*qx+qz*qz).astype(np.float32)
    m=q<best; best[m]=q[m]; across[m]=(rx*(-uz)+rz*ux)[m]; along[m]=(s+t)[m]; s+=L
dist=np.sqrt(best)
smooth=lambda a,b,v: (lambda t: t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
onroad=1-smooth(2.6,4.4,dist+(n2-.5)*1.4)
under=1-smooth(-.02,.06,h0-level)          # 1 below the water
dry=smooth(.22,.5,h0-level+(n1-.5)*.35)

height=np.zeros((T,T),np.float32)          # detail height in metres, on top of the land itself
height+=(n3-.5)*.022*onroad+(n4-.5)*.006+(n2-.5)*.02*(1-dry)*onroad
# ruts: two deep fresh ones and two older, each wandering a little, with the lugs of a tyre pressed in
rut=np.zeros((T,T),np.float32)
for off,deep,wide,ph,w in ((-.98,.085,.25,.0,1.),(.98,.085,.25,2.1,1.),(-.2,.045,.22,4.,.7),(1.75,.04,.22,1.,.6)):
    o=off+np.sin(along*.23+ph)*.16+np.sin(along*.61+ph*2)*.05
    q=(across-o)/wide; inside=np.exp(-q**4)*w
    lips=np.exp(-((np.abs(q)-1.45)/.35)**2)*w
    lug=((along+np.abs(across-o)*.55)/.27)%1.; lug=smooth(.0,.12,lug)*(1-smooth(.46,.58,lug))
    height+=onroad*(-deep*inside+deep*.38*lips*(.5+n3)+inside*lug*.026*(1-under*.6))
    rut=np.maximum(rut,inside*onroad)

rock=np.array(Image.open('web/tex/rock_d.jpg').convert('RGB'),np.float32); RS=rock.shape[0]
col=np.zeros((T,T,3),np.float32); cov=np.zeros((T,T),np.float32)
def put(cxp,cyp,rx,ry,ang,up_,colour,alpha,flat=False,textured=True):
    r=int(max(rx,ry))+2; x0,x1=max(0,cxp-r),min(T,cxp+r+1); y0,y1=max(0,cyp-r),min(T,cyp+r+1)
    if x1-x0<2 or y1-y0<2: return
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); xx-=cxp; yy-=cyp; ca,sa=np.cos(ang),np.sin(ang)
    u=(xx*ca+yy*sa)/rx; v=(-xx*sa+yy*ca)/ry
    wob=1+.16*np.sin(np.arctan2(v,u)*3+ang*7)+.09*np.sin(np.arctan2(v,u)*5+ang*3)
    q=np.sqrt(u*u+v*v)/wob
    m=np.clip((1-q)*min(rx,ry)*.8,0,1)
    if not m.any(): return
    dome=np.sqrt(np.clip(1-q*q,0,1))
    sl=(slice(y0,y1),slice(x0,x1))
    height[sl]=np.where(m>0, np.maximum(height[sl], height[sl]*(1-m)+ (height[cyp,cxp] if not flat else height[sl])*m + dome*up_*m), height[sl])
    if textured:
        ox,oy=rng.integers(0,RS,2); tx=rock[(yy.astype(int)*3+oy)%RS,(xx.astype(int)*3+ox)%RS]
        lum=tx.mean(-1,keepdims=True)/max(1.,rock.mean()); c_=np.array(colour,np.float32)*(.45+.55*lum)
    else: c_=np.array(colour,np.float32)*(1-.28*np.exp(-(v*7)**2))[...,None]
    a=(m*alpha)[...,None]; col[sl]=col[sl]*(1-a)+c_*a; cov[sl]=cov[sl]+(1-cov[sl])*a[...,0]
def scatter(n,weight,rmin,rmax,kind):
    p=weight.ravel()[::1].astype(np.float64); p/=p.sum()
    for k in rng.choice(T*T,size=n,p=p):
        y,x=divmod(int(k),T); r=(rmin+(rmax-rmin)*rng.random()**2.6)/PX; kind(x,y,r)
greys=[(146,122,94),(122,101,78),(164,140,108),(108,90,70),(140,108,80),(176,156,124)]
beds=[(120,112,82),(96,92,70),(140,120,86),(82,86,66),(152,138,104),(110,84,58)]
def stone(pal,lift,alpha=1.):
    def f(x,y,r):
        c_=np.array(pal[rng.integers(len(pal))])*rng.uniform(.82,1.15)
        put(x,y,r,r*rng.uniform(.6,.95),rng.uniform(0,6.3),r*PX*lift,c_,alpha)
    return f
# river bed: rounded stones, bigger where the wheels have not ground them in
scatter(2600,under*(1-rut*.85)+1e-6,.07,.34,stone(beds,.42))
scatter(5200,under*(1-rut*.5)+1e-6,.03,.11,stone(beds,.5,.9))
# gravel along the road and heaped at its shoulders
shoulder=np.exp(-((dist-2.7)/.9)**2)
scatter(13000,(shoulder+onroad*.2)*(1-rut*.9)*(1-under)+1e-6,.024,.105,stone(greys,.75,.92))
scatter(17000,(1-under)*(1-rut*.8)*(.15+onroad)+1e-6,.018,.045,stone(greys,.7,.85))
scatter(300,(1-under)*(1-rut)*np.exp(-((dist-4.)/1.6)**2)+1e-6,.1,.21,stone(greys,.65,.95))
# fallen leaves and twigs, mostly off the road
leafc=[(176,104,32),(196,142,44),(142,70,30),(118,108,40),(170,128,60),(96,66,34)]
def leaf(x,y,r):
    put(x,y,r,r*rng.uniform(.42,.6),rng.uniform(0,6.3),.006,leafc[rng.integers(len(leafc))],.95,flat=True,textured=False)
scatter(6500,(1-under)*(.12+(1-onroad))*np.clip(n1*1.6-.3,0,1)+1e-6,.06,.125,leaf)
# cracks where the earth has dried: the seams between scattered cells
cell=.34; gx=(X+(n3-.5)*.18)/cell; gz=(Z+(noise(.28,9)-.5)*.18)/cell; ix=np.floor(gx).astype(int); iz=np.floor(gz).astype(int)
jit=rng.random((512,512,2)).astype(np.float32); f1=np.full((T,T),9.,np.float32); f2=np.full((T,T),9.,np.float32)
for dj in (-1,0,1):
    for di in (-1,0,1):
        a=ix+di; b=iz+dj; j=jit[b%512,a%512]; q=np.hypot(a+j[...,0]-gx,b+j[...,1]-gz).astype(np.float32)
        m=q<f1; f2=np.where(m,f1,np.minimum(f2,q)); f1=np.where(m,q,f1)
crack=(1-smooth(.03,.13,f2-f1))*dry*(1-cov)*(1-rut)*smooth(.35,.6,n1)*(.35+.65*onroad)
height-=crack*.012
col=np.where((crack>0)[...,None],col*(1-crack[...,None])+np.array([38,26,18])*crack[...,None],col); cov=np.maximum(cov,crack*.75)

# puddles: standing water in the ruts and hollows of the banks
blur=lambda a,r: np.array(Image.fromarray(a,'F').filter(ImageFilter.BoxBlur(r)),np.float32) if hasattr(ImageFilter,'BoxBlur') else a
def box(a,r):
    k=2*r+1; p=np.pad(a,r,mode='edge').astype(np.float64); c_=np.zeros((p.shape[0]+1,p.shape[1]+1)); c_[1:,1:]=p.cumsum(0).cumsum(1)
    return ((c_[k:,k:]-c_[:-k,k:]-c_[k:,:-k]+c_[:-k,:-k])/(k*k)).astype(np.float32)
lowland=(1-under)*(1-smooth(.55,1.1,h0-level))
pud=smooth(.0,.016,(box(height,24)-height)+(n2-.5)*.09)*onroad*lowland*smooth(.3,.5,noise(1.7,11))
pud=np.maximum(pud,smooth(.55,.85,rut)*smooth(.36,.52,n1)*lowland)*(1-smooth(.3,.8,cov))
pud=box(pud,2)
wet=np.maximum((1-smooth(.02,.42,h0-level+(n2-.5)*.2))*(1-under*.35), rut*.75*(1-dry*.6))
wet=np.maximum(wet,onroad*smooth(.45,.75,n1)*.5*lowland); wet=np.maximum(wet,box(pud,14)*1.3)
wet=np.clip(wet,0,1)

# light ahead of time: slopes, the sun's own shadows of every small thing, and the dark in the cracks
height=box(height,1)
sx,sy,sz=d['sun']; flat=np.hypot(sx,sz); dx,dz=sx/flat,sz/flat; rise=sy/flat
lit=np.zeros((T,T),np.float32)
for step in (1,2,3,4,6,8,11,15,20,27):
    ox,oz=int(round(dx*step)),int(round(dz*step))
    other=np.roll(np.roll(height,-oz,0),-ox,1)
    lit=np.maximum(lit,other-height-rise*np.hypot(ox,oz)*PX)
shadow=1-.55*smooth(.002,.016,lit)*(1-pud)
ao=np.clip(1+(height-box(height,5))*13+(height-box(height,26))*2.2,.55,1.16)
shade=shadow*ao
gz_,gx_=np.gradient(box(height,1),PX)
flatw=(1-pud)
enc=lambda s: np.clip((s*flatw/1.6)*127.5+127.5,0,255)
A=np.stack([enc(gx_),enc(gz_),np.clip(shade/1.25*255,0,255)],-1).astype(np.uint8)
B=np.stack([wet*255,pud*255,under*255],-1).astype(np.uint8)
edge=smooth(0,2.5,S/2-np.maximum(np.abs(X-cx),np.abs(Z-cz)))
straight=np.where((cov>.02)[...,None],col/np.maximum(cov,.02)[...,None],np.array([96,78,58],np.float32))
straight=np.array(Image.fromarray(np.clip(straight,0,255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(radius=2,percent=90,threshold=1)),np.float32) # crisper edges, baked in: costs the phone nothing
C=np.dstack([np.clip(straight,0,255),np.clip(cov*edge*255,0,255)]).astype(np.uint8)
AB=np.concatenate([A,np.array(Image.fromarray(B).resize((T,T//2),Image.LANCZOS))],0)   # one sheet: phones bind only 16 textures at once
Image.fromarray(AB).save('web/tex/ford_ab.jpg',quality=91,subsampling=0)
Image.fromarray(C,'RGBA').save('web/tex/ford_c.webp',quality=86,alpha_quality=90,method=4)
# a look at it, lit flat
base=np.array([120,92,66],np.float32); view=np.where(True,base*(1-cov[...,None])+col*1.0,base)*shade[...,None]
view=view*(1-.45*wet[...,None]); view[pud>.5]=(70,84,104)
Image.fromarray(np.clip(view,0,255).astype(np.uint8)).resize((900,900)).save('ford/look.png')
Image.fromarray(np.clip(view[900:1412,768:1280],0,255).astype(np.uint8)).resize((768,768)).save('ford/close.png')
print('done',cov.mean(),pud.mean(),wet.mean())
