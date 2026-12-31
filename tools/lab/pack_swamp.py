# python pack_swamp.py <scans> <cooked> <lab folder> [cards|wood|sky ...]: the sheets of the open swamp (s_*)
import os,sys,json,math,numpy as np
from PIL import Image
A,C,O=sys.argv[1:4]; JOBS=sys.argv[4:] or ['cards','wood','sky']
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pack.py')).read(); exec(src[src.index('def bleed'):src.index('def atlas')])
def save(n,m): json.dump(m,open(f'{O}/s_{n}.json','w'),separators=(',',':'))
def fade(m,top,side): # soften where a stalk ran out of the picture
  a=np.asarray(m).astype('f4').copy(); h,w=a.shape[:2]; r=np.random.default_rng(3); y=np.clip((np.arange(h)[:,None]/h+r.random((h,w))*.03)/top,0,1) if top else 1; x=np.minimum(np.arange(w),np.arange(w)[::-1])/w; a[...,3]*=y*np.clip(x/side,0,1)[None]; return Image.fromarray(a.astype('u1'))
def sheet(tiles,px,cols,size,out):
  a=Image.new('RGBA',(size,size)); b=Image.new('RGBA',(size,size),(128,128,255,0))
  for i,(n,top) in enumerate(tiles):
    c,m=[Image.open(f'{C}/{n}_{k}.png').convert('RGBA') for k in 'cn']; k=px-8; p=(i%cols*px+4,i//cols*px+(8 if top is not None else 4)); c=c.resize((k,k),1); m=m.resize((k,k),1)
    if top is not None: c=fade(c,top,.03)
    a.paste(c,p); b.paste(m,p)
  bleed(a).save(f'{O}/{out}.webp',quality=86,alpha_quality=92,method=6); bleed(b).convert('RGB').resize((size//2,size//2),1).save(f'{O}/{out}_n.jpg',quality=86,subsampling=0)
T=['island_tree_01','tree_small_02','pine','dead']; W=[(1.25,1.0),(1.25,.95),(1.2,.85),(1.0,1.3),(2.6,2.5),(2.4,2.1),(3,1.9),(1.7,1.4)]
if 'cards' in JOBS:
  sheet([(f's_{i:02d}',.10 if i in(0,1,3,6) else 0) for i in range(8)]+[(f'{t}_far_{i:02d}',0) for t in T for i in(0,1)],512,4,2048,'s_card')
  names=[]; meta={'cards':W,'trees':{}}
  for t in T:
    r=[[round(v,3) for v in q] for q in json.load(open(f'{C}/{t}.json'))]; meta['trees'][t]={'first':len(names),'far':json.load(open(f'{C}/{t}_far.json')),'parts':r}; names+=[(f'{t}_{i:02d}',None) for i in range(len(r))]
  assert len(names)<=225; sheet(names,136,15,2048,'s_leaf'); save('plants',meta)
if 'wood' in JOBS:
  D=[('dead_tree_trunk_02',)*2,('dead_tree_trunk',)*2,('rock_moss_set_01',)*2,('modular_wooden_pier','modular_wooden_pier_planks'),('modular_wooden_pier','modular_wooden_pier_poles'),('island_tree_01',)*2,('tree_small_02',)*2,('pine_sapling_small','pine_sapling_small_bark')]
  a,b=Image.new('RGB',(3072,1536)),Image.new('RGB',(3072,1536))
  for i,(d,n) in enumerate(D):
    f=lambda q:Image.open(f'{A}/m/{d}/textures/{n}_{q}_1k.jpg').convert('RGB').resize((768,768),1); ao=np.asarray(f('arm'))[...,:1]/255. if os.path.exists(f'{A}/m/{d}/textures/{n}_arm_1k.jpg') else np.ones((768,768,1)); m=np.asarray(f('diff'))*(.35+.65*ao); p=(i%4*768,i//4*768); a.paste(Image.fromarray(m.astype('u1')),p); b.paste(f('nor_gl'),p)
  a.save(O+'/s_scan.webp',quality=82,method=6); b.resize((1536,768),1).save(O+'/s_scan_n.jpg',quality=84,subsampling=0)
if 'sky' in JOBS: # brought to one exposure: the sky away from the sun reads as a clear warm day
  raw=open(f'{A}/h/kloofendal_38d_partly_cloudy_puresky.hdr','rb').read(); i=raw.index(b'\n\n')+2; j=raw.index(b'\n',i); s=raw[i:j].split(); H,Wd=int(s[1]),int(s[3]); d=np.frombuffer(raw,'u1',offset=j+1); im=np.empty((H,Wd,4),'u1'); p=0
  for y in range(H): # run lengths
    p+=4
    for c in range(4):
      x=0
      while x<Wd:
        n=int(d[p]); p+=1
        if n>128: im[y,x:x+n-128,c]=d[p]; p+=1; x+=n-128
        else: im[y,x:x+n,c]=d[p:p+n]; p+=n; x+=n
  h=im[...,:3].astype('f4')*np.exp2(im[...,3].astype('f4')-136)[...,None]; L=h@np.array([.3,.6,.1],'f4'); el=lambda e:int((90-e)/180*H); y,x=np.unravel_index(L.argmax(),L.shape); th=(np.arange(H)+.5)/H*np.pi; ph=(np.arange(Wd)+.5)/Wd*2*np.pi; f=8
  dirs=np.stack([np.sin(th)[:,None]*np.cos(ph)[None],np.broadcast_to(np.cos(th)[:,None],(H,Wd)),np.sin(th)[:,None]*np.sin(ph)[None]],2); sun=dirs[y,x]; k=.125/np.median(L[el(50):el(5)]); h*=k; far=(dirs@sun)<math.cos(math.radians(7)); h2=np.minimum(h,np.where(far,3.,.8)[...,None])
  tone=lambda x:(lambda x:np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1))(x*5.); t=tone(h[el(65):el(-25)]); Image.fromarray((np.where(t<.0031308,t*12.92,1.055*t**(1/2.4)-.055)*255+.5).astype('u1')).save(O+'/s_sky.jpg',quality=88,subsampling=0)
  N=24; q=np.arange(N)+.5; z=q/N; r=np.sqrt(1-z*z); g=q*math.pi*(3-math.sqrt(5)); D=np.stack([r*np.cos(g),z,r*np.sin(g)],1); m=lambda a:a[:H//f*f,:Wd//f*f].reshape(H//f,f,Wd//f,f,3).mean((1,3)); hs=m(h2).reshape(-1,3); ds=m(dirs).reshape(-1,3); dw=(np.sin(th[f//2::f])[:,None]*np.ones(Wd//f)*(np.pi/(H//f))*(2*np.pi/(Wd//f))).ravel(); u=ds[:,1]>0; j=(ds[u]@D.T).argmax(1); R=np.array([np.bincount(j,hs[u][:,c]*dw[u],N) for c in range(3)]).T; E=(R*D[:,1:2]).sum(0)
  save('sky',{'sun':[round(float(v),4) for v in sun],'light':[[round(float(v),4) for v in (*D[i],*R[i])] for i in range(N)]}); print('sun up',math.degrees(math.asin(sun[1])),'sky E',E,'scale',k)
  s=h2.reshape(H//8,8,Wd//8,8,3).mean((1,3)); s[H//16:]=np.array([.055,.047,.030]); a=np.maximum(s.max(2),1e-9); e=np.ceil(np.log2(a)); v=np.dstack([np.clip(s/np.exp2(e)[...,None]*256,0,255),e+128]).astype('u1'); open(O+'/s_env.hdr','wb').write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n'%v.shape[:2]+v.tobytes())
