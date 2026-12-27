import urllib.request,json,os,sys
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=200).read()
for name in ['namaqualand_boulder_02','namaqualand_boulder_03','namaqualand_boulder_05','namaqualand_cliff_01','namaqualand_cliff_02','rock_face_02']:
    q=json.loads(raw('https://api.polyhaven.com/files/'+name))['gltf']['1k']['gltf']
    d=os.path.join(sys.argv[1],name); os.makedirs(d,exist_ok=True)
    total=0
    for rel,f in [(name+'.gltf',q)]+list(q['include'].items()):
        p=os.path.normpath(os.path.join(d,rel)); assert p.startswith(os.path.abspath(d)+os.sep)
        os.makedirs(os.path.dirname(p),exist_ok=True); b=raw(f['url']); open(p,'wb').write(b); total+=len(b)
    print(name,total//1024,'KB',sorted(os.listdir(d)))
