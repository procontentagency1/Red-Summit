import urllib.request,re,os,zipfile,io
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=120).read()
for p in ['racing-car-engine-sound-loops','car-sound-effects-pack-low-quality','40-cc0-water-splash-slime-sfx','25-cc0-mud-sfx','100-cc0-sfx','100-cc0-metal-and-wood-sfx','wind1','75-cc0-breaking-falling-hit-sfx','car-signal','motor-sound-effect','water-waves']:
    h=raw('https://opengameart.org/content/'+p).decode('utf-8','ignore')
    lic=re.findall(r"license-name'>([^<]+)<",h)
    files=list(dict.fromkeys(re.findall(r'href="(https://opengameart.org/sites/default/files/[^"]+?\.(?:zip|wav|ogg|mp3|flac))"',h)))
    if lic!=['CC0']: print('SKIP',p,lic); continue
    out='snd/raw/'+p; os.makedirs(out,exist_ok=True)
    for f in files:
        d=raw(f); n=f.split('/')[-1]
        if n.endswith('.zip'):
            z=zipfile.ZipFile(io.BytesIO(d))
            for m in z.namelist():
                base=os.path.basename(m)
                if base and base.lower().endswith(('.wav','.ogg','.mp3','.flac')): open(os.path.join(out,base),'wb').write(z.read(m))
        else: open(os.path.join(out,n),'wb').write(d)
    print(p,len(os.listdir(out)),sorted(os.listdir(out))[:30])
