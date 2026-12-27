import json,urllib.request
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=120).read()
q=json.loads(raw('https://api.polyhaven.com/files/kloofendal_48d_partly_cloudy_puresky'))
d=raw(q['hdri']['2k']['hdr']['url']); open('assets/cloudy2k.hdr','wb').write(d); print(len(d)//1024,'KB')
