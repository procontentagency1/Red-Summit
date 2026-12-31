import sys,glob,numpy as np
from PIL import Image
def st(f):
    im=Image.open(f).convert('RGB'); im.thumbnail((700,700)); a=np.asarray(im,float)/255
    L=a@[.2126,.7152,.0722]; mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,.02)
    p=np.percentile(L,[1,5,25,50,75,95,99]); o=np.sort(L.ravel()); 
    def tone(lo,hi):
        m=(L>=np.percentile(L,lo))&(L<=np.percentile(L,hi)); c=a[m].mean(0); return ' '.join('%3d'%(v*255) for v in c)
    # local contrast: how much light changes within 1/40 of the picture
    b=np.asarray(Image.fromarray((L*255).astype('uint8')).resize((40,26),Image.BOX).resize(im.size,Image.BILINEAR),float)/255
    print(f.split('/')[-2][-6:]+'/'+f.split('/')[-1][:12].ljust(13),'L%',' '.join('%.2f'%v for v in p),'sat %.2f'%sat.mean(),'local %.3f'%(L-b).std(),'| shade',tone(0,20),'| mid',tone(40,60),'| light',tone(80,97))
for f in sys.argv[1:]: st(f)
