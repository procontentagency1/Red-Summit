from PIL import Image, ImageDraw, ImageFont
import glob
im=Image.open('u_icon.png').convert('RGB')
def make(src):
    a=src.resize((512,512),Image.LANCZOS)
    shade=Image.new('L',(1,512),0)
    for y in range(512): shade.putpixel((0,y),int(max(0,(y-300)/212)*215))
    a=Image.composite(Image.new('RGB',(512,512),(28,15,9)),a,shade.resize((512,512)))
    d=ImageDraw.Draw(a); fs=sorted(glob.glob('/usr/share/fonts/**/*Bold*Oblique*.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/*BoldItalic*.ttf',recursive=True))
    f=ImageFont.truetype(fs[0],62) if fs else ImageFont.load_default(62)
    w=d.textlength('RED SUMMIT',font=f); x=(512-w)/2
    d.text((x,418),'RED ',font=f,fill=(255,255,255)); d.text((x+d.textlength('RED ',font=f),418),'SUMMIT',font=f,fill=(255,176,74))
    return a
a=make(im); a.save('../web/icon-512.png',optimize=True); a.resize((192,192),Image.LANCZOS).save('../web/icon-192.png',optimize=True)
# maskable: everything that matters inside the middle circle
m=Image.new('RGB',(512,512),(28,15,9)); m.paste(a.resize((420,420),Image.LANCZOS),(46,46)); m.save('../web/icon-maskable.png',optimize=True)
a.save('u_icon2.png')
