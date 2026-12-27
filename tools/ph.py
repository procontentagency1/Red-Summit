import json,urllib.request,sys
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=40))
for kind,words in (('textures',['mud','forest','ground','trail','bark','rock','plank','grass','leaves','needle']),('hdris',['sunset','evening','forest','mountain','golden'])):
    a=get('https://api.polyhaven.com/assets?type='+kind)
    for w in words:
        hits=sorted([(v.get('download_count',0),k) for k,v in a.items() if w in k or w in ' '.join(v.get('tags',[]))],reverse=True)[:7]
        print(kind,w,':',', '.join(k for _,k in hits))
