import bpy,numpy as np,os
names=['dry_d','mud_d','red_d','rock_d','trail_d']
S=384; out=np.zeros((S,S*5,4),np.float32); out[...,3]=1
for k,n in enumerate(names):
    p=os.path.abspath('assets/'+n+'.jpg')
    if not os.path.exists(p): continue
    i=bpy.data.images.load(p); i.scale(S,S); a=np.empty(S*S*4,np.float32); i.pixels.foreach_get(a); out[:,k*S:(k+1)*S,:3]=a.reshape(S,S,4)[...,:3]
o=bpy.data.images.new('s',S*5,S,alpha=True); o.pixels.foreach_set(out.ravel()); o.filepath_raw=os.path.abspath('sheet3.png'); o.file_format='PNG'; o.save()
