import bpy,numpy as np,glob,os,math
for f in sorted(glob.glob('assets/*.hdr')):
    i=bpy.data.images.load(os.path.abspath(f)); w,h=i.size
    a=np.empty(w*h*4,np.float32); i.pixels.foreach_get(a); a=a.reshape(h,w,4)[...,:3]
    L=a@[0.2126,0.7152,0.0722]; y,x=np.unravel_index(L.argmax(),L.shape)
    print('SUN',os.path.basename(f),'elev',round((y/h-0.5)*180,1),'u',round(x/w,3),'peak',round(float(L.max())),'mean_up',[round(float(v),2) for v in np.minimum(a[h//2:],8).mean((0,1))])
