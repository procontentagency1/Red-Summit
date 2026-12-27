import sys
from PIL import Image
names=sys.argv[2:]; ims=[Image.open(f'u_{n}.png').convert('RGB').resize((720,324),Image.LANCZOS) for n in names]
W=Image.new('RGB',(1448,((len(ims)+1)//2)*332),'white')
for i,im in enumerate(ims): W.paste(im,((i%2)*728,(i//2)*332))
W.save(sys.argv[1])
