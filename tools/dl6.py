import urllib.request,re,urllib.parse,subprocess
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=90).read()
for q in ['stones','rockfall','pebbles','metal impact','car crash','eagle','mountain birds','car tire','dirt road','backfire','off road','4 wheel drive']:
    h=raw('https://bigsoundbank.com/search?q='+urllib.parse.quote(q)).decode('utf-8','ignore')
    seen=dict((i,u) for u,i in re.findall(r'href=[\'"](?:https://bigsoundbank\.com)?/?([a-z0-9-]+-s(\d{4})\.html)[\'"]',h))
    print(q,'|',len(seen),[u[:-5] for u in list(seen.values())[:14]])
ids='0291 1145 1146 1147 0967 0966 0499 0290 0189 0872 2147 1284 1286 1519 1521 1529 2754 0507 0257 2721 0495 0146 3216'.split()
for i in ids:
    d=raw('https://bigsoundbank.com/UPLOAD/mp3/%s.mp3'%i); open('snd/bsb/%s.mp3'%i,'wb').write(d)
    dur=subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','snd/bsb/%s.mp3'%i],capture_output=True,text=True).stdout.strip()
    print(i,len(d)//1024,'KB',dur)
