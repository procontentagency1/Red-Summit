import bpy,numpy as np,os
import glob
names=sorted({os.path.splitext(os.path.basename(p))[0] for p in glob.glob('assets/cand*')})
S=384; out=np.zeros((S*2,S*5,4),np.float32); out[...,3]=1
for k,n in enumerate(names):
    i=bpy.data.images.load(os.path.abspath(glob.glob('assets/'+n+'.*')[0])); print(n,tuple(i.size)); i.scale(S,S)
    a=np.empty(S*S*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(S,S,4); r=1-k//5; c=k%5; out[r*S:(r+1)*S,c*S:(c+1)*S,:3]=a[...,:3]
o=bpy.data.images.new('s',S*5,S*2,alpha=True); o.pixels.foreach_set(out.ravel()); o.filepath_raw=os.path.abspath('sheet2.png'); o.file_format='PNG'; o.save()
