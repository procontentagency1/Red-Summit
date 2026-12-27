# paint grime, wear and depth into the jeep's own pictures, from maps baked in Blender
import sys, numpy as np
from PIL import Image
src, maps, out = sys.argv[1], sys.argv[2], sys.argv[3]
rng=np.random.default_rng(7)
def load(n,size,f=None):
    a=np.load(f'{maps}/{n}.npy').astype(np.float32)
    if a.shape[0]!=size: a=np.stack([np.asarray(Image.fromarray(a[...,i]).resize((size,size),Image.BILINEAR)) for i in range(a.shape[2])],-1)
    return a
def mask(n): return np.load(f'{maps}/{n}_a.npy')
def img(i,size): return np.asarray(Image.open(f'{src}/img{i}.png').convert('RGB').resize((size,size)),np.float32)/255
sm=lambda a,b,v: (lambda t: t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1))
def hsh(i,j,k): 
    h=(i*374761393+j*668265263+k*2147483647)&0xffffffff; h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffff).astype(np.float32)/65535
def noise(x,y,z):
    i,j,k=np.floor(x).astype(np.int64),np.floor(y).astype(np.int64),np.floor(z).astype(np.int64)
    a,b,c=(x-i).astype(np.float32),(y-j).astype(np.float32),(z-k).astype(np.float32)
    a,b,c=a*a*(3-2*a),b*b*(3-2*b),c*c*(3-2*c)
    r=0
    for di,wa in ((0,1-a),(1,a)):
        for dj,wb in ((0,1-b),(1,b)):
            for dk,wc in ((0,1-c),(1,c)): r=r+hsh(i+di,j+dj,k+dk)*wa*wb*wc
    return r
def mix(a,col,w): return a+(np.array(col,np.float32)/255-a)*w[...,None]
def spots(P,M,centres,radii,stretch):
    """soft round (or streaked) blobs on whatever texels lie near each centre"""
    idx=np.flatnonzero(M); Q=P.reshape(-1,3)[idx]; cell=0.09
    key=np.floor((Q+16)/cell).astype(np.int64); K=key[:,0]*1000000+key[:,1]*1000+key[:,2]
    order=np.argsort(K); Ks=K[order]; acc=np.zeros(len(idx),np.float32)
    for c,r,s in zip(centres,radii,stretch):
        L=max(r,np.linalg.norm(s))+r; lo=np.floor((c-L+16)/cell).astype(int); hi=np.floor((c+L+16)/cell).astype(int)
        sel=[]
        for i in range(lo[0],hi[0]+1):
            for j in range(lo[1],hi[1]+1):
                a=np.searchsorted(Ks,i*1000000+j*1000+lo[2]); b=np.searchsorted(Ks,i*1000000+j*1000+hi[2],side='right')
                if b>a: sel.append(order[a:b])
        if not sel: continue
        sel=np.concatenate(sel); d=Q[sel]-c; l2=float(s@s)
        if l2>0: d=d-np.clip((d@s)/l2,0,1)[:,None]*s
        dist=np.sqrt((d*d).sum(1)); w=1-sm(r*0.55,r,dist); np.maximum.at(acc,sel,w)
    res=np.zeros(M.size,np.float32); res[idx]=acc; return res.reshape(M.shape)

# ---------------- the body ----------------
N=2048
P=load('body_pos',N); M=mask('body_pos'); ao=load('body_ao',N)[...,0]; nor=load('body_nor',N); pt=load('body_pt',N)[...,0]
x,y,h=P[...,0],P[...,1],P[...,2]        # forward, across, up (metres)
base=img(1,N); orm=img(2,N)
big=noise(x*1.7,y*1.7,h*1.7); mid=noise(x*6,y*6,h*6); fine=noise(x*22,y*22,h*22); grit=noise(x*70,y*70,h*70)
paint=(base[...,2]>base[...,0]*1.25)&(base[...,1]>base[...,0]*1.25)   # the teal paint
# sun-faded and uneven paint
base=base*(1+((big-.5)*.26+(mid-.5)*.12+(grit-.5)*.07))[...,None]
base=mix(base,(150,170,165),sm(.55,.85,big)*sm(1.5,2.1,h)*.16*paint)
rough=orm[...,1].copy(); metal=orm[...,2].copy()
# dirt that gathers in every crease
crease=np.clip((.5-pt)*9,0,1)
base=mix(base,(52,36,26),np.clip(crease*(.45+.6*mid)+sm(.75,.3,ao)*.3,0,1)*.8)
# paint rubbed off the edges down to primer and rust
edge=sm(.535,.6,pt)*sm(.56,.7,fine*.6+grit*.4)*paint
base=mix(base,(150,138,120),edge*.9); rust=edge*sm(.45,.7,mid); base=mix(base,(122,66,32),rust*.85)
metal=np.where(edge>.4,.55,metal); rough=np.where(edge>.4,.45,rough)
# scratches along the flanks
sc=sm(.82,.9,noise(x*4+h*1.5,y*4,h*90))*sm(.5,.75,noise(x*3,y*3,h*3))*paint
base=mix(base,(196,206,200),sc*.5)
# dust: thick low down, a film over flat tops
low=sm(1.85,.55,h); top=sm(.6,.9,nor[...,2])
dust=np.clip(low*sm(.22,.72,mid*.55+fine*.3+big*.15+low*.22)*.82 + top*sm(.35,.8,mid*.7+grit*.3)*.34,0,1)
base=mix(base,(156,112,80),dust*(.75+.25*grit))
# dirty water that has run down the sides and dried
side=sm(.6,.85,np.abs(nor[...,1])+np.abs(nor[...,0]))
drip=side*sm(.62,.8,noise(x*26,y*26,h*1.6))*sm(2.3,1.2,h)*sm(.35,.65,noise(x*5,y*5,h*2.5))
base=mix(base,(104,74,52),drip*.55)
# mud thrown up by the wheels
C=[];R=[];S=[]
def throw(n,f,rmin,rmax,streak):
    for _ in range(n):
        c=f(); r=rmin+(rmax-rmin)*rng.random()**2.6
        C.append(np.array(c,np.float32)); R.append(r); S.append(np.array(streak(c),np.float32))
for wx in (1.5,-1.5):
    for wy in (1.0,-1.0):
        def arch(wx=wx,wy=wy):
            a=rng.uniform(-.2,np.pi+.6); rr=rng.uniform(.62,.98)+abs(rng.normal(0,.17))
            return (wx+np.cos(a)*rr, wy*rng.uniform(.72,1.28), .6+np.sin(a)*rr*.82)
        throw(1500,arch,.010,.075,lambda c,wx=wx: ((c[0]-wx)*.10,0,(c[2]-.6)*.13))
        throw(110,lambda wx=wx,wy=wy: (wx+rng.uniform(-.9,.4), wy*rng.uniform(.8,1.25), rng.uniform(.45,.95)),.05,.14,lambda c: (-.06,0,.02))
throw(1100,lambda: (rng.uniform(-2.7,-1.7), rng.uniform(-1.15,1.15), .5+abs(rng.normal(0,.42))),.008,.05,lambda c: (0,0,.06*rng.random()))
throw(500,lambda: (rng.uniform(1.9,2.7), rng.uniform(-1.1,1.1), .5+abs(rng.normal(0,.3))),.008,.045,lambda c: (-.05,0,.03))
thrown=spots(P,M,C,R,S)
thrown=np.clip(thrown*(.65+.7*grit+.35*(fine-.5)),0,1)
wet=sm(.55,.75,mid)
base=mix(base,(96,63,40),thrown*(1-wet)*.96); base=mix(base,(54,34,22),thrown*wet*.96)
base=base*(1+(thrown*(grit-.5)*.5))[...,None]
rough=np.clip(rough+dust*(.9-rough),0,1); rough=np.where(thrown>.35,.9-.45*wet,rough); metal=metal*(1-np.maximum(dust,thrown))
# depth: the shade that creases and hollows would have
occ=np.clip(.30+.70*sm(.05,.95,ao),0,1)
base=np.clip(base*occ[...,None],0,1)
keep=~M
base[keep]=img(1,N)[keep]; rough[keep]=orm[...,1][keep]; metal[keep]=orm[...,2][keep]
Image.fromarray((base*255+.5).astype(np.uint8)).save(f'{out}/body_base.jpg',quality=88)
o=np.stack([orm[...,0],rough,metal],-1); Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)).resize((1024,1024),Image.LANCZOS).save(f'{out}/body_orm.jpg',quality=86)

# ---------------- the tyres and rims ----------------
N=1024
P=load('wheel_pos',N); M=mask('wheel_pos'); ao=load('wheel_ao',N)[...,0]
x,y,h=P[...,0],P[...,1],P[...,2]; r=np.sqrt(x*x+h*h)
base=img(4,N); orm=img(5,N)
big=noise(x*5,y*5,h*5); mid=noise(x*14,y*14,h*14); grit=noise(x*50,y*50,h*50)
rough=orm[...,1].copy(); metal=orm[...,2].copy()
groove=sm(.85,.35,ao)*sm(.40,.50,r)
pack=np.clip(groove*sm(.3,.65,big*.6+mid*.4)*1.3,0,1)
base=mix(base,(128,86,56),pack*.9)
film=sm(.34,.44,r)*sm(.3,.8,mid*.6+big*.4)*.55; base=mix(base,(150,108,76),film*(1-pack))
rim=sm(.40,.33,r); spl=rim*sm(.66,.82,mid*.55+grit*.45); base=mix(base,(92,60,40),spl*.9)
base=mix(base,(44,30,22),rim*sm(.8,.35,ao)*.6)
base=base*(1+(grit-.5)*.16)[...,None]
base=np.clip(base*np.clip(.34+.66*sm(.05,.95,ao),0,1)[...,None],0,1)
dirt=np.maximum(np.maximum(pack,film),spl); rough=np.clip(rough+dirt*(.92-rough),0,1); metal=metal*(1-dirt)
keep=~M; base[keep]=img(4,N)[keep]; rough[keep]=orm[...,1][keep]; metal[keep]=orm[...,2][keep]
Image.fromarray((base*255+.5).astype(np.uint8)).save(f'{out}/wheel_base.jpg',quality=88)
o=np.stack([orm[...,0],rough,metal],-1); Image.fromarray((np.clip(o,0,1)*255+.5).astype(np.uint8)).save(f'{out}/wheel_orm.jpg',quality=86)
