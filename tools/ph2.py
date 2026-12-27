import json,urllib.request
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=40))
a=get('https://api.polyhaven.com/assets?type=models')
ids=[k for k in a if any(w in k for w in ('pine','fir_','grass','fern','leaf','leaves','branch','twig','shrub','tree'))]
print(ids)
for k in ids:
    if any(w in k for w in ('pine','fir_','grass_medium','grass_bermuda','fern')):
        f=get('https://api.polyhaven.com/files/'+k); print(k,[x for x in f if x not in ('blend','gltf','fbx','usd')][:14])
b=get('https://ambientcg.com/api/v2/full_json?limit=60&category=&q=leaf')
print('acg',[x['assetId'] for x in b['foundAssets']])
