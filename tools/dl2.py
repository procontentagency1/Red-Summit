import json,urllib.request
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=90).read()
def get(u): return json.loads(raw(u))
def save(name,u): d=raw(u); open('assets/'+name,'wb').write(d); print(name,len(d)//1024,'KB')
for i,a in enumerate(('pine_sapling_small','fir_tree_01','pine_tree_01')):
    f=get('https://api.polyhaven.com/files/'+a)
    keys=[k for k in f if ('twig' in k or 'leaf' in k or 'leaves' in k or 'needle' in k or 'branch' in k) and ('diff' in k or 'alpha' in k)]
    print(a,keys)
    for k in keys:
        fm=f[k]['1k']; e='jpg' if 'jpg' in fm else 'png'; save(f'cand{i}_{k}.{e}',fm[e]['url'])
q=get('https://api.polyhaven.com/files/qwantani_late_afternoon_puresky')
save('sky.hdr',q['hdri']['2k']['hdr']['url'])
