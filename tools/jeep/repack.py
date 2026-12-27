# put new pictures into a copy of a .glb
import sys, json, struct
src, dst = sys.argv[1], sys.argv[2]
new={k:open(v,'rb').read() for k,v in (a.split('=') for a in sys.argv[3:])}
d=open(src,'rb').read(); n=struct.unpack('<I',d[12:16])[0]; j=json.loads(d[20:20+n]); b=d[20+n+8:]
swap={j['images'][int(k)]['bufferView']:v for k,v in new.items()}
out=bytearray()
for i,v in enumerate(j['bufferViews']):
    o=v.get('byteOffset',0); blob=swap.get(i, b[o:o+v['byteLength']])
    while len(out)%4: out.append(0)
    v['byteOffset']=len(out); v['byteLength']=len(blob); out+=blob
for k in new: j['images'][int(k)]['mimeType']='image/jpeg'
while len(out)%4: out.append(0)
j['buffers'][0]['byteLength']=len(out)
js=json.dumps(j,separators=(',',':')).encode(); js+=b' '*(-len(js)%4)
open(dst,'wb').write(b'glTF'+struct.pack('<II',2,12+8+len(js)+8+len(out))+struct.pack('<I4s',len(js),b'JSON')+js+struct.pack('<I4s',len(out),b'BIN\0')+out)
