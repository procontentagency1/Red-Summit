import json,sys,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
def f(url,p):
  if os.path.exists(p): return
  os.makedirs(os.path.dirname(p),exist_ok=True); r=u.Request(url,headers={'User-Agent':'asset-fetch'}); open(p+'.t','wb').write(u.urlopen(r,timeout=100).read()); os.rename(p+'.t',p)
def files(n): return json.load(u.urlopen(u.Request('https://api.polyhaven.com/files/'+n,headers={'User-Agent':'asset-fetch'}),timeout=30))
J=[]
for a in sys.argv[1:]:
  k,n,res=a.split(':'); d=files(n)
  if k=='m':
    g=d['gltf'][res]['gltf']; J.append((g['url'],f'm/{n}/{n}.gltf'))
    for q,v in g['include'].items():
      assert '..' not in q and not q.startswith('/'); J.append((v['url'],f'm/{n}/{q}'))
  elif k=='h': J.append((d['hdri'][res]['hdr']['url'],f'h/{n}.hdr'))
  else:
    for q in ('Diffuse','nor_gl','Displacement','arm'):
      if q in d: J.append((d[q][res]['jpg']['url'],f't/{n}_{q}.jpg'))
with T(8) as e: list(e.map(lambda a:f(*a),J))
print(len(J),'files')
# plants keep their see-through map apart from the glTF: files()['Alpha' or 'leaves_alpha']['1k']['png'] -> m/<name>/alpha.png
