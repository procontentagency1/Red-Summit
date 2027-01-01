# python3 -I route_map.py land.json out.jpg : the proposed trails of the whole swamp, drawn on the real land (land.json comes from land.js). A plan to criticise, nothing here is built yet except the sample
import json,sys,numpy as np
from PIL import Image,ImageDraw,ImageFont
d=json.load(open(sys.argv[1])); n=d['n']; h,m,o=[np.array(d[k]).reshape(n,n) for k in 'hmo']
ROUTES=[ # name, what it is for, colour, control points, kinds of mud
('1  Rute contoh: Cekungan Lumpur','SUDAH DIBANGUN. Hutan gelap, lumpur dalam, tepi danau',(255,84,54),None),
('2  Hutan Dalam','Gelap dan sempit, banyak tikungan. Basah licin',(120,235,120),[(90,35),(76,44),(78,62),(94,72),(92,90),(70,96),(56,84),(34,82),(22,62),(16,42),(2,28),(-8,18),(0,8)]),
('3  Seberang Utara','Sungai dalam, padang terbuka, ladang lumpur tebal paling luas',(255,214,90),[(104,10),(98,-18),(88,-58),(78,-88),(62,-108),(66,-138),(44,-152),(50,-184),(20,-206),(-4,-188),(-22,-164),(-26,-136),(-52,-126),(-88,-124)]),
('4  Hutan Barat','Pinus rapat, tanah gembur, lalu menyusuri bantaran sungai',(255,150,220),[(-88,-124),(-112,-144),(-146,-160),(-186,-178),(-196,-150),(-172,-126),(-148,-92),(-158,-56),(-146,-22),(-118,-16),(-94,-26),(-86,8),(-98,34),(-70,56),(-40,54),(-14,44),(-12,22),(0,8)]),
('5  Danau Barat dan Rawa Selatan','Genangan keruh, air menutup jalan, rawa paling basah',(110,215,255),[(-98,34),(-136,46),(-152,84),(-146,118),(-112,128),(-96,152),(-60,160),(-36,154),(-16,142),(8,152),(20,166),(52,160),(60,184),(40,212),(74,196),(88,160),(72,132),(40,112),(22,92),(22,62)]),
('6  Lingkar Timur','Jalan cepat dan terang, jeda setelah lumpur berat',(240,240,240),[(112,14),(136,28),(150,52),(144,78),(140,100),(120,116),(96,128),(72,132)]),
]
def spline(P,k=24):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for a,b,c,e in zip(Q,Q[1:],Q[2:],Q[3:]):
        for i in range(k):
            t=i/k; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-e)*t*t+(-a+3*b-3*c+e)*t**3))
    return np.array(out+[P[-1]])
K=3; c=np.zeros((n,n,3)); c[:]=(158,150,98); c=c*(.48+.52*o[...,None]); c=np.where((m>.45)[...,None],np.array([98,72,47]),c); c=np.where((h<0)[...,None],np.array([72,112,136]),c); c=np.where((h<-.45)[...,None],np.array([42,78,108]),c)
W=n*K; im=Image.new('RGB',(W+900,W),(24,26,20)); im.paste(Image.fromarray(c.clip(0,255).astype('uint8')).resize((W,W),Image.BICUBIC),(0,0)); D=ImageDraw.Draw(im); P=lambda x,z:((x+n/2)*K,(z+n/2)*K)
F=lambda s,b='':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s)
for x,z,t,s,b in d['trees']: a,q=P(x,z); r=2.2+s*.8; D.ellipse((a-r,q-r,a+r,q+r),fill=(34,66,28))
y=170; D.text((W+40,36),'Usulan peta rute rawa',font=F(44,'-Bold'),fill=(255,210,122)); D.text((W+40,98),'Garis putus = belum dibangun. Silakan dikritik.',font=F(24),fill=(220,215,200)); total=0
for i,(name,what,col,pts) in enumerate(ROUTES):
    L=np.array(d['route']) if pts is None else spline(pts); ln=np.hypot(*np.diff(L,axis=0).T).sum(); total+=ln; s=0
    for a,b in zip(L,L[1:]):
        s+=np.hypot(*(b-a))
        if pts is None or s%9<6: D.line([P(*a),P(*b)],fill=(0,0,0),width=13)
    s=0
    for a,b in zip(L,L[1:]):
        s+=np.hypot(*(b-a))
        if pts is None or s%9<6: D.line([P(*a),P(*b)],fill=col,width=8)
    q=P(*L[int(len(L)*(.45 if i!=4 else .2))]); D.ellipse((q[0]-22,q[1]-22,q[0]+22,q[1]+22),fill=col,outline=(0,0,0),width=3); D.text(q,name[0],font=F(28,'-Bold'),fill=(0,0,0),anchor='mm')
    wet=sum(h[int(z+n/2),int(x+n/2)]<0 for x,z in L)/len(L); D.rectangle((W+40,y+6,W+70,y+36),fill=col); D.text((W+86,y),name,font=F(29,'-Bold'),fill=(255,255,255)); D.text((W+86,y+40),what,font=F(21),fill=(215,212,200)); D.text((W+86,y+70),f'{round(ln/10)*10} m, {round(wet*100)}% lewat air',font=F(21),fill=(170,170,155)); y+=128
q=P(0,8); D.ellipse((q[0]-15,q[1]-15,q[0]+15,q[1]+15),fill=(255,255,255),outline=(0,0,0),width=4); D.text((q[0]-24,q[1]-40),'MULAI',font=F(24,'-Bold'),fill=(255,255,255),stroke_width=3,stroke_fill=(0,0,0))
D.text((W+40,y+6),f'Total sekitar {round(total/100)/10:.1f} km',font=F(28,'-Bold'),fill=(255,210,122)); y+=70
for col,t in (((98,72,47),'Lumpur yang ada sekarang'),((72,112,136),'Air dangkal'),((42,78,108),'Air dalam'),((34,66,28),'Pohon')): D.rectangle((W+40,y,W+70,y+28),fill=col,outline=(120,120,110)); D.text((W+86,y),t,font=F(22),fill=(215,212,200)); y+=42
im.resize((im.width*2//3,im.height*2//3),Image.LANCZOS).save(sys.argv[2],quality=88); print(im.size,round(total))
