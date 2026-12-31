# python pack.py <scans> <cooked> <lab folder>: plant and tree photographs, scan textures, ground layers, sky and its light
import os,sys,json,math,numpy as np
from PIL import Image
A,C,O=sys.argv[1:4]
def bleed(m,n=7): # carry leaf colour out past the edge so no dark rim shows
  a=np.asarray(m).astype('f4'); c,al=a[...,:3]*(a[...,3:]/255),a[...,3:]/255; out=c.copy(); w=al.copy(); f,fw=c,al
  h,wd=al.shape[:2]; lv=[]
  while f.shape[0]%2==0 and f.shape[1]%2==0 and min(f.shape[:2])>2: 
    f=(f[::2,::2]+f[1::2,::2]+f[::2,1::2]+f[1::2,1::2])/4; fw=(fw[::2,::2]+fw[1::2,::2]+fw[::2,1::2]+fw[1::2,1::2])/4; lv.append((f,fw))
  fill=lv[-1][0]/np.maximum(lv[-1][1],1e-4)
  for f,fw in lv[-2::-1]: fill=fill.repeat(2,0).repeat(2,1); k=np.minimum(fw*4,1); fill=np.where(fw>1e-3,f/np.maximum(fw,1e-4),fill)*k+fill*(1-k)
  fill=fill.repeat(2,0).repeat(2,1); col=np.where(al>.02,c/np.maximum(al,1e-3),fill); return Image.fromarray(np.concatenate([np.clip(col,0,255),al*255],2).astype('u1'))
def atlas(names,tile,cols,out,trim):
  rows=-(-len(names)//cols); a=Image.new('RGBA',(cols*tile,rows*tile)); b=Image.new('RGBA',a.size,(128,128,255,0)); info=[]
  for i,n in enumerate(names):
    c,m=Image.open(f'{C}/{n}_c.png').convert('RGBA'),Image.open(f'{C}/{n}_n.png').convert('RGBA'); w,h=c.size; asp=1
    if trim: x0,y0,x1,y1=c.getchannel('A').point(lambda v:255*(v>40)).getbbox(); y1=min(h,y1); c,m=c.crop((x0,y0,x1,y1)),m.crop((x0,y0,x1,y1)); asp=(x1-x0)/(y1-y0)
    k=tile-8; p=(i%cols*tile+4,i//cols*tile+(8 if trim else 4)); a.paste(c.resize((k,k),1),p); b.paste(m.resize((k,k),1),p); info.append(round(asp,3))
  a=bleed(a); a.save(f'{O}/{out}.webp',quality=86,alpha_quality=92,method=6)
  b=bleed(b).convert('RGB'); b.resize((a.width//2,a.height//2),1).save(f'{O}/{out}_n.jpg',quality=88,subsampling=0); return info
meta={'plants':atlas([f'p_{i:02d}' for i in range(12)],512,4,'plants',True)}
for t in('island_tree_01','jacaranda_tree'): atlas([f'{t}_{i:02d}' for i in range(64)],256,8,t.split('_')[0],False); meta[t.split('_')[0]]=[[round(v,3) for v in r] for r in json.load(open(f'{C}/{t}.json'))]
D=['rock_moss_set_01','rock_moss_set_02','root_cluster_01','dead_tree_trunk_02','tree_stump_01','island_tree_01','jacaranda_tree_trunk','namaqualand_stones_01']
a,b=Image.new('RGB',(4096,2048)),Image.new('RGB',(4096,2048))
for i,n in enumerate(D):
  d=n.replace('_trunk','') if 'jac' in n else n
  for im,q in((a,'diff'),(b,'nor_gl')):
    m=Image.open(f'{A}/m/{d}/textures/{n}_{q}_1k.jpg').convert('RGB'); 
    if q=='diff' and os.path.exists(f'{A}/m/{d}/textures/{n}_arm_1k.jpg'): ao=np.asarray(Image.open(f'{A}/m/{d}/textures/{n}_arm_1k.jpg').convert('RGB'))[...,:1]/255.; m=Image.fromarray((np.asarray(m)*(.35+.65*ao)).astype('u1'))
    im.paste(m,(i%4*1024,i//4*1024))
a.save(O+'/scan.webp',quality=82,method=6); b.resize((b.width//2,b.height//2),1).save(O+'/scan_n.jpg',quality=84,subsampling=0)
for i,n in enumerate(['brown_mud_03','forest_ground_04','brown_mud_leaves_01','leaves_forest_ground','forest_leaves_02']):
  d=Image.open(f'{A}/t/{n}_Diffuse.jpg').convert('RGB').resize((1024,1024),1); d.save(f'{O}/g{i}.webp',quality=84,method=6)
  N=np.asarray(Image.open(f'{A}/t/{n}_nor_gl.jpg').convert('RGB').resize((1024,1024),1)); h=np.asarray(Image.open(f'{A}/t/{n}_Displacement.jpg').convert('L').resize((1024,1024),1)).astype('f4'); lo,hi=np.percentile(h,[.5,99.5]); h=np.clip((h-lo)/(hi-lo),0,1)*255
  Image.fromarray(np.dstack([N[...,0],N[...,1],h]).astype('u1')).save(f'{O}/g{i}_n.jpg',quality=88,subsampling=0); meta.setdefault('ground',[]).append([round(float(v),4) for v in (np.asarray(d)/255.).__pow__(2.2).mean((0,1))])
h=np.load(f'{C}/../sky.npy').astype('f4'); H,W=h.shape[:2]; E=5.
def tone(x): x=x*E; return np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14),0,1)
el=lambda e:int((90-e)/180*H); t=tone(h[el(65):el(-25)]); Image.fromarray((np.where(t<.0031308,t*12.92,1.055*t**(1/2.4)-.055)*255+.5).astype('u1')).save(O+'/sky.jpg',quality=88,subsampling=0)
# the light: the sun apart, the rest gathered into 80 directions
L=h@np.array([.3,.6,.1],'f4'); y,x=np.unravel_index(L.argmax(),L.shape); th=(np.arange(H)+.5)/H*np.pi; ph=(np.arange(W)+.5)/W*2*np.pi
d=np.stack([np.sin(th)[:,None]*np.cos(ph)[None],np.broadcast_to(np.cos(th)[:,None],(H,W)),np.sin(th)[:,None]*np.sin(ph)[None]],2); sun=d[y,x]; near=(d@sun)>math.cos(math.radians(9)); h2=np.minimum(h,np.where(near,1.2,12.)[...,None])
N=80; k=np.arange(N)+.5; z=k/N; r=np.sqrt(1-z*z); g=k*math.pi*(3-math.sqrt(5)); D=np.stack([r*np.cos(g),z,r*np.sin(g)],1)
f=8; ds=d[::f,::f].reshape(-1,3); hs=h2[:H//f*f,:W//f*f].reshape(H//f,f,W//f,f,3).mean((1,3)).reshape(-1,3); dw=(np.sin(th[::f])[:,None]*np.ones(W//f)*(np.pi/(H//f))*(2*np.pi/(W//f))).ravel(); u=ds[:,1]>0; j=(ds[u]@D.T).argmax(1)
R=np.array([np.bincount(j,hs[u][:,c]*dw[u],N) for c in range(3)]).T; meta['sun']=[round(float(v),4) for v in sun]; meta['light']=[[round(float(v),4) for v in (*D[i],*R[i])] for i in range(N)]; print('sun',sun,'sky E',(R*D[:,1:2]).sum(0))
low=hs[~u]; meta['bounce']=[round(float(v),4) for v in (low*dw[~u][:,None]).sum(0)/dw[~u].sum()]
s=h2.reshape(H//8,8,W//8,8,3).mean((1,3)); m=np.maximum(s.max(2),1e-9); e=np.ceil(np.log2(m)); q=np.dstack([np.clip(s/np.exp2(e)[...,None]*256,0,255),e+128]).astype('u1'); open(O+'/env.hdr','wb').write(b'#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n'%q.shape[:2]+q.tobytes())
json.dump(meta,open(O+'/meta.json','w'),separators=(',',':'))
