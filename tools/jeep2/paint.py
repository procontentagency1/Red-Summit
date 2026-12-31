# python -I paint.py DIR PHOTOS   paints the baked maps: faded paint, seams, rust, dust and mud
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D,PH=sys.argv[1],sys.argv[2]; rng=np.random.default_rng(11)
sm=lambda a,b,v:(lambda t:t*t*(3-2*t))(np.clip((v-a)/(b-a),0,1)); lin=lambda c:np.where(c<.04045,c/12.92,((c+.055)/1.055)**2.4); srgb=lambda c:np.where(c<.0031308,c*12.92,1.055*np.clip(c,0,1)**(1/2.4)-.055)
C=lambda r,g,b:lin(np.array([r,g,b],np.float32)/255).astype(np.float32)
def hsh(i,j,k): h=(i*374761393+j*668265263+k*2147483647)&0xffffffff; h=((h^(h>>13))*1274126177)&0xffffffff; return ((h^(h>>16))&0xffff).astype(np.float32)/65535
def noise(x,y,z):
    i,j,k=(np.floor(v).astype(np.int64) for v in (x,y,z)); a,b,c=(x-i).astype(np.float32),(y-j).astype(np.float32),(z-k).astype(np.float32); a,b,c=(t*t*(3-2*t) for t in (a,b,c)); r=0
    for di,wa in ((0,1-a),(1,a)):
        for dj,wb in ((0,1-b),(1,b)):
            for dk,wc in ((0,1-c),(1,c)): r=r+hsh(i+di,j+dj,k+dk)*wa*wb*wc
    return r
def fbm(P,f,o=4): return sum(noise(P[...,0]*f*2**i+i*7,P[...,1]*f*2**i,P[...,2]*f*2**i)*.5**i for i in range(o))/sum(.5**i for i in range(o))
def photo(n): return lin(np.asarray(Image.open(f'{PH}/{n}.jpg').convert('RGB'),np.float32)/255).astype(np.float32)
def look(ph,u,v,s):
    H,W=ph.shape[:2]; x=(u/s%1)*W; y=(v/s%1)*H; i,j=np.floor(x).astype(int),np.floor(y).astype(int); a,b=(x-i)[...,None],(y-j)[...,None]
    g=lambda p,q:ph[q%H,p%W]; return (g(i,j)*(1-a)+g(i+1,j)*a)*(1-b)+(g(i,j+1)*(1-a)+g(i+1,j+1)*a)*b
def tri(ph,P,N,s):
    w=np.abs(N)**4; w=w/(w.sum(-1,keepdims=True)+1e-6); x,y,z=P[...,0],P[...,1],P[...,2]
    return look(ph,z,y,s)*w[...,:1]+look(ph,x,z,s)*w[...,1:2]+look(ph,x,y,s)*w[...,2:3]
RUST,MUD,HIDE,PATINA,WOOD=(photo(n) for n in ('rust_coarse_01','brown_mud_03','brown_leather','green_metal_rust','weathered_planks'))
lum=lambda c:c@np.array([.25,.6,.15],np.float32)
def spots(P,M,c,r,s):
    idx=np.flatnonzero(M); Q=P.reshape(-1,3)[idx]; cell=.05; key=np.floor((Q+16)/cell).astype(np.int64); K=key[:,0]*1000000+key[:,1]*1000+key[:,2]; o=np.argsort(K); Ks=K[o]; acc=np.zeros(len(idx),np.float32)
    for c_,r_,s_ in zip(c,r,s):
        L=np.abs(s_)+r_; lo=np.floor((c_-L+16)/cell).astype(int); hi=np.floor((c_+L+16)/cell).astype(int); sel=[]
        for i in range(lo[0],hi[0]+1):
            for j in range(lo[1],hi[1]+1):
                a=np.searchsorted(Ks,i*1000000+j*1000+lo[2]); b=np.searchsorted(Ks,i*1000000+j*1000+hi[2],side='right')
                if b>a: sel.append(o[a:b])
        if not sel: continue
        sel=np.concatenate(sel); d=Q[sel]-c_; l2=float(s_@s_)
        if l2>0: d=d-np.clip((d@s_)/l2,0,1)[:,None]*s_
        np.maximum.at(acc,sel,1-sm(r_*.6,r_,np.sqrt((d*d).sum(1))))
    res=np.zeros(M.size,np.float32); res[idx]=acc; return res.reshape(M.shape)
def load(n,k,N):
    a=np.load(f'{D}/{n}_{k}.npy').astype(np.float32)
    if a.shape[0]!=N: a=np.stack([np.asarray(Image.fromarray(a[...,i]).resize((N,N),Image.BICUBIC)) for i in range(4)],-1)
    return a
game=lambda a:np.stack([a[...,0],a[...,2],-a[...,1]],-1)
def maps(n,N):
    p=load(n,'pos',N); M=load(n,'id',N); return game(p),game(load(n,'nor',N)),game(load(n,'bev',N)),np.round(M[...,0]*16).astype(int),load(n,'ao',N)[...,0]
def write(n,base,ao,rough,metal,height):
    Image.fromarray((np.clip(srgb(base),0,1)*255+.5).astype(np.uint8)).save(f'{D}/{n}_base.jpg',quality=84)
    Image.fromarray((np.clip(np.stack([ao,rough,metal],-1),0,1)*255+.5).astype(np.uint8)).resize((1024,1024) if n=='jeep_body' else (512,512),Image.LANCZOS).save(f'{D}/{n}_orm.jpg',quality=80); np.save(f'{D}/{n}_height.npy',height.astype(np.float32))
def mix(a,c,w): return a+(c-a)*w[...,None]

# ---------------- body ----------------
N=2048; P,Nn,B,I,ao=maps('jeep_body',N); x,y,z=P[...,0],P[...,1],P[...,2]; az=np.abs(z); M=I>0
big=fbm(P,1.6); mid=fbm(P,6); fine=fbm(P,24,3); grit=fbm(P,80,2); up=Nn[...,1]; side=np.abs(Nn[...,2])>.6; ends=np.abs(Nn[...,0])>.6
edge=np.clip((1-(Nn*B).sum(-1))*5,0,1)*sm(.35,.75,ao); is_=lambda *k:np.isin(I,k)
PAINT,CREAM,COAT,RUB,STEEL,IRON,SEAT,CLOTH,RED,PLANK,PLAST,GRID=range(1,13)
base=np.zeros((N,N,3),np.float32); rough=np.full((N,N),.8,np.float32); metal=np.zeros((N,N),np.float32); H=np.zeros((N,N),np.float32)
def fill(k,c,r,m=0):
    base[I==k]=(np.broadcast_to(c,base.shape))[I==k]; rough[I==k]=np.broadcast_to(r,rough.shape)[I==k]; metal[I==k]=m
fill(PAINT,C(44,112,120),.20); fill(CREAM,C(206,197,172),.30); fill(COAT,C(34,34,33),.52+.2*mid); fill(RUB,C(27,26,25),.85); fill(STEEL,C(168,165,158),.30+.25*mid,.9); fill(IRON,tri(RUST,P,Nn,.8)*.55,.86,.1)
fill(SEAT,tri(HIDE,P,Nn,.5)*.8,.6); fill(CLOTH,C(104,97,68)*(.75+.5*fine)[...,None],.95); fill(RED,C(150,34,24),.45); fill(PLANK,tri(WOOD,P,Nn,.7)*.75,.85); fill(PLAST,C(30,30,30)*(.8+.5*mid)[...,None],.72); fill(GRID,C(8,8,8),.9)
# ---- seams, cut into the skin
seam=np.zeros((N,N),np.float32)
def line(dist,where,w=.0065,depth=1.):
    global seam; seam=np.maximum(seam,(1-sm(w*.45,w,dist))*where*depth)
def seg(a,b,ax,ay,bx,by):
    t=np.clip(((a-ax)*(bx-ax)+(b-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1); return np.hypot(a-ax-t*(bx-ax),b-ay-t*(by-ay))
def poly(a,b,pts): return np.minimum.reduce([seg(a,b,*pts[i],*pts[i+1]) for i in range(len(pts)-1)])
sk=(I==PAINT)&side&(az>.78)
line(poly(x,y,[(.50,.875),(.56,.93),(.56,1.58),(.36,2.44),(-.555,2.44),(-.555,1.0),(-.50,.875),(.50,.875)]),sk,.008)
line(np.abs(y-1.578),sk&(x<.60),.006,.8); line(np.abs(x-.618),sk&(y<1.52),.005,.8)
back=(I==PAINT)&(Nn[...,0]<-.5)&(x<-2.1)
line(poly(z,y,[(-.70,.92),(.70,.92),(.70,1.60),(.665,2.43),(-.665,2.43),(-.70,1.60),(-.70,.92)]),back,.008); line(np.abs(y-1.578),back&(az>.7),.006,.8)
bon=(I==PAINT)&(up>.3)&(x>.62); line(np.abs(x-.806),bon&(az<.74),.007); line(np.abs(x-1.62),bon&(az>.72),.004,.5)
for q in (-.32,.32): H-=.0035*(1-sm(.018,.045,np.abs(np.abs(z)-.32)))*(bon&(az<.6))*sm(2.2,2.0,x)*sm(.86,1.0,x)*.5
roof=(I==CREAM)&(up>.6)
for q in np.arange(-.6,.61,.2): H+=.006*(1-sm(.012,.034,np.abs(z-q)))*roof*sm(.36,.2,x)*sm(-2.2,-2.05,x)
# pressed line along the flanks, louvres in the bonnet sides, spot welds, bolts
fl=(I==PAINT)&side&(y<1.5); H+=.005*(1-sm(.0,.03,np.abs(y-1.28)))*fl
lv=(I==PAINT)&side&(az<.74)&(x>.9)&(x<1.5)&(y>1.51)&(y<1.60); u=((x-.9)/.075)%1; H+=.007*lv*sm(.1,.5,u)*sm(1.,.86,u); seam=np.maximum(seam,lv*(u>.88)*.8)
def rows(a,b,where,pts,r,h):
    global H; res=np.zeros((N,N),np.float32)
    for p,q in pts: res=np.maximum(res,(1-sm(r*.75,r,np.hypot(a-p,b-q)))*where)
    H+=h*res; return res
fp=(I==PLAST)&(az>.96); bolts=np.zeros((N,N),np.float32)
for cx,r in ((-1.5,.80),(1.5,.78)): bolts=np.maximum(bolts,rows(x,y,fp,[(cx+np.cos(t)*(r+.036),.62+np.sin(t)*(r+.036)) for t in np.radians(np.arange(16,166,14))],.012,.006))
bolts=np.maximum(bolts,rows(z,y,(I==COAT)&ends,[(s*q,t) for s in (1,-1) for q in (.36,.88) for t in (.83,.90,.96)],.013,.005))
H-=seam*.010; base*=(1-.88*seam)[...,None]; rough=np.maximum(rough,seam*.9)
# ---- age
pc=is_(PAINT,CREAM,RED); pt=I==PAINT
sun_=sm(.35,.95,up)*sm(.35,.7,big*.6+mid*.4)
base=mix(base,np.where((I==PAINT)[...,None],C(112,146,142),base*1.15),(sun_*.55+.16*sm(.45,.7,big))*pc); base*=(1+(mid-.5)*.22+(fine-.5)*.10)[...,None]; rough+=pc*(sun_*.22+(fine-.5)*.12+(mid-.5)*.14)
# rust: from seams, edges, gutters, and the photo decides its shape
rp=tri(RUST,P,Nn,.62); rl=lum(rp); rl=(rl-rl[M].mean())/rl[M].std(); rot=fbm(P+3,3.1,5)
near=np.asarray(Image.fromarray((seam*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)),np.float32)/85
src=np.clip(near*.55+edge*.75+sm(1.06,.86,y)*.34+roof*sm(.80,.86,az)*.4+.05,0,1)
bite=sm(.60,.73,rot*.72+src*.36+rl*.035)*pc; base=mix(base,rp*np.array([1.05,.82,.66],np.float32)*.9,bite); rough=rough*(1-bite)+.9*bite; H-=bite*.0009*(1.2+rl*.5)
halo=sm(.54,.66,rot*.72+src*.36)*(1-bite)*pc; base=mix(base,C(128,84,52),halo*.32)
# bare primer and steel on worn edges and chips
chip=np.maximum(edge*sm(.46,.62,fine*.6+grit*.4),sm(.76,.80,fine*.55+grit*.45)*sm(1.5,.8,y)*.9)*pc*(1-bite); base=mix(base,C(140,132,116),chip*.8); H-=chip*.0005
base=mix(base,C(150,146,140),(edge*sm(.45,.65,fine)*(I==COAT))*.55); metal=np.where((I==COAT)&(edge*sm(.45,.65,fine)>.4),.7,metal); base=mix(base,rp*.8,((I==COAT)|(I==STEEL))*sm(.60,.72,rot*.8+edge*.12+rl*.03)*.85)
base=mix(base,C(110,88,70),bolts*.5)
# scratches from branches along the sides
scr=sm(.80,.86,noise(x*2.2+y*5,z*2,y*120+noise(x*2,y*2,z)*9))*sm(.52,.68,fbm(P+9,2.2,2))*pt*side; base=mix(base,C(150,172,168),scr*.42); rough+=scr*.12
# rust and dirty water running down from whatever holds it
run=np.zeros((N,N),np.float32)
for px,py,w,l in ((.535,1.42,.05,.40),(.535,1.0,.05,.16),(-.47,1.42,.08,.34),(-.55,1.66,.03,.5),(.40,1.66,.04,.4),(-.72,1.67,.05,.36),(-2.10,1.67,.05,.55),(-1.4,1.67,.5,.22)):
    run=np.maximum(run,sm(w,w*.2,np.abs(x-px)*(1+.6*noise(x*60,y*2,z)))*sm(py+.01,py-.01,y)*sm(py-l,py-.03,y)*side)
for pz,py,w,l in ((-.70,1.65,.05,.6),(.70,1.65,.05,.6),(.82,1.02,.07,.16),(-.82,1.02,.07,.16),(.3,1.68,.3,.3),(-.3,1.68,.3,.3)): run=np.maximum(run,sm(w,w*.2,np.abs(z-pz))*sm(py+.01,py-.01,y)*sm(py-l,py-.03,y)*back)
run*=sm(.35,.75,noise(x*70+z*70,y*2.5,z*3)); wash=sm(.60,.80,noise(x*48+z*48,y*1.4,1.5))*sm(.4,.65,big)*(side|ends)*.5
base=mix(base,C(96,62,38),np.clip(run*.75+wash*.32,0,1)*is_(PAINT,CREAM)); rough+=run*.2
# ---- dirt of the road
mp=tri(MUD,P,Nn,.55); ml=lum(mp); ml=(ml-ml[M].mean())/ml[M].std(); mp=mp*np.array([1.0,.84,.68],np.float32)
arch=np.minimum(np.hypot(x-1.5,(y-.62)),np.hypot(x+1.5,(y-.62))); outside=~is_(SEAT)&~((az<.9)&(np.abs(x+.9)<1.35)&(y<2.45)&(y>.9)&is_(PLAST,SEAT,IRON))
film=np.clip(sm(1.62,.72,y)*(.35+.8*mid)+sm(.4,.9,up)*sm(.35,.65,mid*.7+fine*.3)*.42+sm(.55,.25,ao)*.4+near*.25,0,1)*outside
dustc=C(158,128,98)*(.82+.36*fine)[...,None]; base=mix(base,dustc,film*np.where(is_(CLOTH,PLANK),.35,.62)); rough=rough+(.92-rough)*np.clip(film*1.1,0,1); metal*=1-film*.9
cs,rs,ss=[],[],[]
def throw(n,f,lo,hi,pw,st):
    for _ in range(n): c=f(); cs.append(np.array(c,np.float32)); rs.append(lo+(hi-lo)*rng.random()**pw); ss.append(np.array(st(c),np.float32))
for wx in (1.5,-1.5):
    for s in (1,-1):
        def a_(wx=wx,s=s): a=rng.uniform(-.1,np.pi+.45); r=.80+abs(rng.normal(0,.20)); return (wx+np.cos(a)*r,.62+np.sin(a)*r*.9,s*rng.uniform(.93,.99))
        throw(5200,a_,.0025,.020,4.5,lambda c,wx=wx:((c[0]-wx)*.03*rng.random(),(c[1]-.62)*.03*rng.random(),0))
        throw(900,lambda wx=wx,s=s:(wx-rng.uniform(.5,1.5),.80+abs(rng.normal(0,.20)),s*rng.uniform(.90,.99)),.003,.022,3.5,lambda c:(-.04*rng.random(),.01,0))
throw(4200,lambda:(rng.uniform(-2.56,-2.30),.85+abs(rng.normal(0,.36)),rng.uniform(-1.1,1.1)),.0025,.018,4.2,lambda c:(0,.03*rng.random(),0)); throw(2200,lambda:(rng.uniform(2.36,2.62),.85+abs(rng.normal(0,.26)),rng.uniform(-1.1,1.1)),.0025,.016,4.2,lambda c:(0,.02*rng.random(),0))
sp=spots(P,M,cs,rs,ss); edgeOf=fbm(P+5,5,5)
thick=sm(.50,.60,edgeOf*.62+sm(1.28,.74,y)*.36+sm(1.02,.82,arch)*(y>.6)*.15+sm(.55,.2,ao)*.12+ml*.02)*outside*(y<1.6)*(up>-.5)
mud=np.clip(np.maximum(thick,sp*.95),0,1)*np.where(is_(SEAT),0,1); wet=sm(.50,.64,fbm(P+13,2.6,3))
base=mix(base,mp*np.where(wet>.0,1,1)[...,None]*(1.0-.48*wet)[...,None]*1.05,mud*.95); rough=rough*(1-mud)+mud*(.93-.42*wet); metal*=1-mud; H+=mud*(.0022+.0016*ml*thick)+thick*.0012*(fine-.5)
# number plates
pl=(I==PLAST)&(((x<-2.5)&(np.abs(z-.76)<.19))|((x>2.55)&(np.abs(z+.72)<.19)))
if pl.any():
    im=Image.new('L',(720,230),255); dr=ImageDraw.Draw(im); dr.rounded_rectangle((8,8,712,222),24,outline=0,width=8); ft=ImageFont.load_default(170); dr.text((360,112),'RS 4087',0,ft,anchor='mm'); t=np.asarray(im,np.float32)/255
    u=np.where(x<0,.5-(z-.76)/.36,.5+(z+.72)/.36); u=np.where(x<0,1-u,1-u); v=np.where(x<0,(.862-y)/.115+.5,(.905-y)/.115+.5); q=t[np.clip(v*230,0,229).astype(int),np.clip(u*720,0,719).astype(int)]
    w=pl*(1-.75*mud)*(1-.3*film); base=mix(base,C(214,209,192)*q[...,None]+C(20,20,20)*(1-q)[...,None],w); H+=pl*(1-q)*.0012
shade=.42+.58*sm(.0,.85,ao); base*=(.55+.45*shade)[...,None]
write('jeep_body',base,np.clip(ao*1.05,0,1),np.clip(rough,.08,1),metal,H)

# ---------------- wheel ----------------
N=1024; P,Nn,B,I,ao=maps('wheel',N); x,y,z=P[...,0],P[...,1],P[...,2]; r=np.hypot(x,y); a=np.arctan2(y,x); M=I>0
mid=fbm(P,14); fine=fbm(P,45,3); edge=np.clip((1-(Nn*B).sum(-1))*4,0,1); H=np.zeros((N,N),np.float32); face=np.abs(Nn[...,2])>.55
base=np.zeros((N,N,3),np.float32); rough=np.full((N,N),.85,np.float32); metal=np.zeros((N,N),np.float32)
base[I==RUB]=C(36,35,34); base[I==CREAM]=C(178,168,144); rough[I==CREAM]=.45; base[I==STEEL]=C(160,156,150); metal[I==STEEL]=.9; rough[I==STEEL]=.35; rp=tri(RUST,P,Nn,.3); base[I==IRON]=(rp*.5)[I==IRON]
wall=(I==RUB)&face&(r<.545)
H+=wall*(.0022*(1-sm(.0,.004,np.abs(r-.395)))+.0022*(1-sm(.0,.004,np.abs(r-.508)))+.0009*(np.sin(a*150)>0)*sm(.512,.516,r)*sm(.53,.526,r))
# raised letters round the sidewall
im=Image.new('L',(4096,128),0); dr=ImageDraw.Draw(im); ft=ImageFont.load_default(104)
for k,t in enumerate(('RED SUMMIT','MUD TERRAIN','RED SUMMIT','37x12.50 R17 LT')): dr.text((k*1024+512,62),t,255,ft,anchor='mm')
t=np.asarray(im,np.float32)/255; u=((np.where(z<0,-a,a)/(2*np.pi))%1); v=(.496-r)/.072; q=np.where((v>0)&(v<1),t[np.clip(v*128,0,127).astype(int),np.clip(u*4096,0,4095).astype(int)],0)*wall
H+=q*.0024; base=mix(base,C(62,60,57),q*.7)
rl=lum(rp); rl=(rl-rl[M].mean())/rl[M].std(); rot=fbm(P+3,9,4); bite=sm(.58,.70,rot*.75+edge*.22+sm(.6,.3,ao)*.16+rl*.03)*(I==CREAM); base=mix(base,rp*np.array([1,.8,.62],np.float32),bite); rough+=bite*.4; H-=bite*.0006
base=mix(base,C(98,62,38),(I==CREAM)*sm(.5,.75,mid)*.25)
mp=tri(MUD,P,Nn,.4)*np.array([1,.84,.68],np.float32); ml=lum(mp); ml=(ml-ml[M].mean())/ml[M].std()
film=np.clip(.30+.6*mid+(r>.5)*.12,0,1)*(1-.65*edge); base=mix(base,C(146,116,88)*(.8+.4*fine)[...,None],film*np.where(I==RUB,.42,.58)); rough+=(.93-rough)*film
groove=sm(.72,.40,ao)*(r>.53)*(I==RUB); cake=np.clip(np.maximum(groove*sm(.32,.55,mid+ml*.05),sm(.56,.66,fbm(P+5,7,5)*.8+sm(.62,.25,ao)*.26+(I==RUB)*sm(.42,.5,r)*.06)),0,1)
wet=sm(.5,.65,fbm(P+13,5,3)); base=mix(base,mp*(1-.45*wet)[...,None],cake*.93); rough=rough*(1-cake)+cake*(.93-.4*wet); metal*=1-np.maximum(film*.8,cake); H+=cake*(.0018+.001*ml)
base*=(.45+.55*sm(.05,.9,ao))[...,None]
write('wheel',base,np.clip(ao*1.1,0,1),np.clip(rough,.1,1),metal,H)

# ---------------- panes: dust round the edges, wiped where the wipers go ----------------
W,Hh=512,256; yy,xx=np.mgrid[0:Hh,0:W].astype(np.float32); v=1-(yy+.5)/Hh; Q=np.stack([xx/60,yy/60,xx*0],-1); n1=fbm(Q,1,5); n2=fbm(Q,7,2); g=np.zeros((Hh,W,4),np.float32); L=xx<256; u=np.where(L,(xx+.5)/256,(xx-255.5)/256)
rim=np.minimum(np.minimum(u,1-u)*(2.2 if True else 1),np.minimum(v,1-v)*1.1); dirt=np.clip(sm(.28,.0,rim)*.8+.18+sm(.45,.7,n1)*.35+sm(.72,.8,n2)*.35,0,1)
wipe=np.zeros_like(u)
for cx in (.30,.70): d=np.hypot((u-cx)*1.66,(v+.06)*.74); wipe=np.maximum(wipe,sm(.70,.66,d)*sm(.13,.17,d))
dirt=np.where(L,dirt*(1-.86*wipe),dirt*.8); dirt=np.clip(dirt*(.75+.5*n2),0,1)*.62
al=.60+(.94-.60)*dirt; c=C(12,17,16)*(1-dirt)[...,None]+C(150,126,100)*dirt[...,None]; g[...,:3]=srgb(c); g[...,3]=al; Image.fromarray((np.clip(g,0,1)*255+.5).astype(np.uint8)).save(D+'/glass.png')
