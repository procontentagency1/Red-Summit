import json,urllib.request,zipfile,io,os
def raw(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'asset-fetch/1.0'}),timeout=90).read()
def get(u): return json.loads(raw(u))
def save(name,u):
    d=raw(u); open('assets/'+name,'wb').write(d); print(name,len(d)//1024,'KB')
def tex(asset,key,name,res='1k'):
    f=get('https://api.polyhaven.com/files/'+asset)
    fmt=f[key][res]; e='jpg' if 'jpg' in fmt else 'png'
    save(name+'.'+e,fmt[e]['url'])
tex('forrest_ground_01','Diffuse','ground_d','2k'); tex('forrest_ground_01','nor_gl','ground_n')
tex('rocky_trail','Diffuse','trail_d'); 
tex('pine_bark','Diffuse','bark_d'); tex('rock_face_03','Diffuse','rock_d')
tex('weathered_brown_planks','Diffuse','plank_d')
tex('fir_sapling','twigs_diff','twig_d'); tex('fir_sapling','twigs_alpha','twig_a')
tex('grass_medium_01','Diffuse','grass_d'); tex('grass_medium_01','Alpha','grass_a')
z=zipfile.ZipFile(io.BytesIO(raw('https://ambientcg.com/get?file=LeafSet014_1K-JPG.zip')))
for n in z.namelist():
    if n.endswith(('_Color.jpg','_Opacity.jpg')): open('assets/leaf_'+('d' if 'Color' in n else 'a')+'.jpg','wb').write(z.read(n)); print(n)
for h in ('belfast_sunset_puresky','industrial_sunset_puresky','evening_road_01_puresky','kloofendal_48d_partly_cloudy_puresky','qwantani_late_afternoon_puresky'):
    try: save(h+'.hdr',get('https://api.polyhaven.com/files/'+h)['hdri']['1k']['hdr']['url'])
    except Exception as e: print(h,e)
