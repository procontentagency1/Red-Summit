import json,urllib.request
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=90).read()
def get(u): return json.loads(raw(u))
a=get('https://api.polyhaven.com/assets?type=textures')
for w in ('red','cracked','mud','cliff','sand'):
    print(w, ', '.join(k for _,k in sorted([(v.get('download_count',0),k) for k,v in a.items() if w in k or w in ' '.join(v.get('tags',[]))],reverse=True)[:9]))
for asset,key,name in (('brown_mud_dry','Diffuse','dry_d'),('brown_mud_dry','nor_gl','dry_n'),('brown_mud_03','Diffuse','mud_d'),('brown_mud_03','nor_gl','mud_n'),('red_mud_stones','Diffuse','red_d'),('rock_face_03','nor_gl','rock_n')):
    try:
        f=get('https://api.polyhaven.com/files/'+asset)[key]['1k']; e='jpg' if 'jpg' in f else 'png'
        d=raw(f[e]['url']); open(f'assets/{name}.jpg','wb').write(d); print(name,len(d)//1024)
    except Exception as ex: print(name,ex)
