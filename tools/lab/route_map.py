# python3 -I route_map.py land.json world.json out.jpg [s_world.json] : checks the plan of the swamp (world.json) on the real land (land.json, from land.js) and draws it.
# Everything that follows from the roads is worked out here: signs, stakes, cloths, light gaps, short against dry way. Exit code 1 when a rule is broken.
# With a fourth name it also writes what the game reads: only what is marked built, with the marks along built roads. Hills marked built are already in land.json.
import json,sys,heapq,numpy as np
from PIL import Image,ImageDraw,ImageFont
d=json.load(open(sys.argv[1])); W_=json.load(open(sys.argv[2])); n=d['n']; h,m,o=[np.array(d[k],float).reshape(n,n) for k in 'hmo']; h0=h.copy(); TILE=128
on=lambda k:[q for q in W_[k] if not q.get('off')]; bad=[]
def need(ok,t):
    if not ok: bad.append(t)
ids=[q['id'] for k in ('hills','routes','bridges','signs','places','finds','vistas','secrets','jobs') for q in W_[k]]; need(len(ids)==len(set(ids)),'an id is used twice')
gz,gx=np.mgrid[0:n,0:n]-n/2; wz,wx=np.nonzero(h0[::2,::2]<-.3); wet=np.c_[wx*2-n/2,wz*2-n/2]
for q in [q for q in on('hills') if not q.get('built')]: # a hill never lifts water: it fades out 4 to 20 m from the shore
    r=np.hypot(gx-q['at'][0],gz-q['at'][1]); I=np.nonzero(r<q['r']); P=np.c_[gx[I],gz[I]]; near=wet[np.hypot(*(wet-q['at']).T)<q['r']+24]
    f=np.full(len(P),99.) if not len(near) else np.array([np.hypot(*(near-p).T).min() for p in P]); f=np.clip((f-4)/16,0,1); h[I]+=q['up']*(.5+.5*np.cos(np.pi*r[I]/q['r']))*f*f*(3-2*f)
    a,b=int(q['at'][1]+n/2),int(q['at'][0]+n/2); need(h[a,b]-h0[a,b]>q['up']*.8,f"{q['id']} only rises {h[a,b]-h0[a,b]:.1f} m")
at=lambda a,x,z:a[int(np.clip(z+n/2,0,n-1)),int(np.clip(x+n/2,0,n-1))]
def spline(P,k=24):
    P=[np.array(p,float) for p in P]; Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]; out=[]
    for a,b,c,e in zip(Q,Q[1:],Q[2:],Q[3:]):
        for i in range(k): t=i/k; out.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-e)*t*t+(-a+3*b-3*c+e)*t**3))
    return np.array(out+[P[-1]])
def even(L,s=2):
    u=np.r_[0,np.cumsum(np.hypot(*np.diff(L,axis=0).T))]; q=np.linspace(0,u[-1],max(2,round(u[-1]/s)+1)); return np.c_[np.interp(q,u,L[:,0]),np.interp(q,u,L[:,1])],u[-1]
R=on('routes')
for r in R: r['L'],r['len']=even((np.array(d['trails'][r['trail'][0]],float)[:r['trail'][1]] if 'trail' in r else np.array(d['route'],float)) if r.get('built') else spline(r['pts']))
far=lambda p,L:np.hypot(*(L-np.array(p)).T)
over=lambda r,p:any(b['route']==r['id'] and np.hypot(p[0]-b['at'][0],p[1]-b['at'][1])<b['r'] for b in on('bridges'))
# junctions: where a road ends on another one
J=[]
for r in R:
    for p in (r['L'][0],r['L'][-1]):
        g=min(far(p,q['L']).min() for q in R if q is not r); need(g<8,f"{r['id']} ends {g:.0f} m from any road"); c=next((c for c in J if np.hypot(*(c-p))<16),None)
        if c is None: J.append(p)
sign,stake,cloth,gap=J+[np.array(q['near'],float) for q in on('signs') if min(np.hypot(*(np.array(q['near'])-j)) for j in J)>12],[],[],[]; built={'stakes':[],'cloths':[]}
for r in R:
    n_=(len(stake),len(cloth)); L=r['L']; H=np.array([at(h,*p) for p in L]); O=np.array([at(o,*p) for p in L])>.5; M=np.array([at(m,*p) for p in L])>.45; V=np.array([over(r,p) for p in L]); A=(H<0)&~V; M&=~V; H=np.where(V,np.maximum(H,1),H)
    k=4; sl=np.abs(H[k:]-H[:-k])/(2*k); r['steep']=sl.max(); need(r['steep']<.34,f"{r['id']} is {r['steep']*100:.0f}% steep"); need(np.abs(L).max()<218,f"{r['id']} leaves the land")
    r['climb']=np.clip(np.diff(H),0,None).sum(); r['mud']=M.mean(); r['wet']=A.mean(); r['lit']=O.mean(); i=0
    while i<len(L):
        if A[i]:
            j=i
            while j<len(L) and A[j]: j+=1
            if j-i>3:
                for t in range(max(0,i-1),min(len(L)-1,j+1),4): v=L[t+1]-L[t]; v=v/np.hypot(*v); stake+=[L[t]+[v[1]*4,-v[0]*4],L[t]-[v[1]*4,-v[0]*4]]
            i=j
        else: i+=1
    for t in range(2,len(L)-2): # along a shore the stakes stand on the water's side, so the edge of the road stays clear
        v=L[t+1]-L[t-1]; v=v/np.hypot(*v)
        for s in (1,-1):
            q=L[t]+s*3.1*np.array([v[1],-v[0]]); deep=min(at(h,*(L[t]+s*w*np.array([v[1],-v[0]]))) for w in (4,5,6,7,8,9,10))
            if not A[t] and deep<-.15 and at(h,*q)>-.4 and min(far(q,x['L']).min() for x in R)>2.5 and all(np.hypot(*(q-c))>5 for c in stake): stake.append(q)
    turn=np.zeros(len(L))
    for t in range(6,len(L)-6): a,b=L[t]-L[t-6],L[t+6]-L[t]; turn[t]=abs(np.degrees(np.arctan2(a[0]*b[1]-a[1]*b[0],a@b)))
    for t in np.argsort(-turn):
        if turn[t]<32: break
        if not O[t] and not A[t] and all(np.hypot(*(L[t]-c))>26 for c in cloth+sign): cloth.append(L[t]); 
    dark=0
    for t in range(len(L)): # never more than about 70 m of forest without a light to steer by; first at junctions and bends
        dark=0 if O[t] or any(np.hypot(*(L[t]-g))<14 for g in gap) else dark+2
        if not O[t] and not A[t] and all(np.hypot(*(L[t]-g))>34 for g in gap) and (dark>=70 or any(np.hypot(*(L[t]-c))<3 for c in cloth+sign)): gap.append(L[t]); dark=0
    if r.get('built'): built['stakes']+=stake[n_[0]:]; built['cloths']+=cloth[n_[1]:]
    S=np.c_[O,M,A,np.r_[sl>.07,[False]*k]]; near=[q['at'] for q in on('places')]+sign; last=0; r['dull']=0
    for t in range(1,len(L)):
        if (S[t]!=S[t-1]).any() or min(np.hypot(*(L[t]-p)) for p in near)<14 or any(np.hypot(*(L[t]-g))<3 for g in gap): last=t
        r['dull']=max(r['dull'],(t-last)*2)
    need(r['dull']<100,f"{r['id']}: {r['dull']} m without anything new")
for q in on('places'): g=min(far(q['at'],r['L']).min() for r in R); need(g<22,f"{q['id']} is {g:.0f} m from a road")
for q in on('secrets'): g=min(far(q['at'],r['L']).min() for r in R); q['off_road']=g; need(25<g<90,f"{q['id']} is {g:.0f} m from a road")
# what the eye finds. Trees as tall and wide as in the game (kinds 0-3: old, young, pine, dead). Every junction must show a goal; the fewest trees that stand in the way are taken out
T_=np.array([t[:4] for t in d['trees']]); th=np.array([at(h,*t[:2]) for t in T_])+np.array([4.6,4.6,10.6,3.7])[T_[:,2].astype(int)]*T_[:,3]; tr=np.array([2.2,1.6,1.3,.8])[T_[:,2].astype(int)]*T_[:,3]; cut=np.zeros(len(T_),bool); FAR=170
def sight(p,q): # the trees between a driver at p and the upper part of q; None when the land itself is in the way
    a,b=np.array(p,float),np.array(q['at'],float); v=b-a; l=np.hypot(*v); u=v/l; e0=at(h,*a)+2.5; e1=at(h,*b)+max(2,q.get('tall',3)-3); s=np.arange(3,l-4,2.)
    if any(at(h,*(a+u*k))>e0+(e1-e0)*k/l for k in s): return l,None
    r=T_[:,:2]-a; k=r@u; return l,np.nonzero(~cut&(k>2)&(k<l-4)&(np.abs(r[:,0]*u[1]-r[:,1]*u[0])<tr)&(th>e0+(e1-e0)*k/l))[0]
goals=[q for q in on('places')+on('finds') if q.get('kind')!='home']; sees=lambda p,Q:any(18<l<FAR and i is not None and not len(i) for l,i in (sight(p,q) for q in Q)); roads=np.array([p for r in R for p in r['L'][::4]])
tower=[q for q in goals if q['id']=='p-tower']; before=[sum(sees(p,goals) for p in sign),np.mean([sees(p,goals) for p in roads]),np.mean([sees(p,tower) for p in roads])]; view=[]
def open_(p,q,name):
    l,i=sight(p,q); need(i is not None and len(i)<=16,f"{name}: {q['id']} stays hidden behind {'the land' if i is None else str(len(i))+' trees'}")
    if i is not None and len(i)<=16: cut[i]=True; view.append((np.array(p,float),q,len(i)))
by={q['id']:q for q in goals}
for v in on('vistas'): need(min(far(v['at'],r['L']).min() for r in R)<8,f"{v['id']} is not on a road"); open_(v['at'],by[v['to']],v['id'])
for p in sign: # a tall goal is worth a few more trees than a low one
    c=[(len(i)+l/40-(4 if q.get('tall') else 0),k) for k,q in enumerate(goals) for l,i in [sight(p,q)] if 18<l<FAR and i is not None]
    if c: open_(p,goals[min(c)[1]],'junction %d,%d'%tuple(p))
    else: need(False,'junction %d,%d sees no goal'%tuple(p))
after=[sum(sees(p,goals) for p in sign),np.mean([sees(p,goals) for p in roads]),np.mean([sees(p,tower) for p in roads])]
need(after[0]==len(sign),f"only {after[0]} of {len(sign)} junctions show a goal"); need(after[1]>.6,f"only {after[1]*100:.0f}% of the road shows a goal")
for q in on('finds'): g=min(far(q['at'],r['L']).min() for r in R); need(g<20,f"{q['id']} is {g:.0f} m from a road")
for q in on('finds')+on('secrets'): need(q.get('gift') in ('view','goods','way'),f"{q['id']} gives nothing")
# the shortest and the driest way of every job
N=[(i,t) for i,r in enumerate(R) for t in range(len(r['L']))]; X=np.array([R[i]['L'][t] for i,t in N]); idx={q:k for k,q in enumerate(N)}; E=[[] for _ in N]; cost=np.array([(at(m,*p)>.45 or at(h,*p)<0) and not over(R[i],p) for (i,t),p in zip(N,X)])
for k,(i,t) in enumerate(N):
    if (i,t+1) in idx: E[k].append(idx[i,t+1]); E[idx[i,t+1]].append(k)
    if t in (0,len(R[i]['L'])-1): 
        for q in np.nonzero(far(X[k],X)<8)[0]:
            if N[q][0]!=i: E[k].append(q); E[q].append(k)
def way(a,b,w):
    s,e=far(a,X).argmin(),far(b,X).argmin(); D={s:0}; B={}; Q=[(0,s)]
    while Q:
        c,k=heapq.heappop(Q)
        if k==e: break
        if c>D[k]: continue
        for q in E[k]:
            v=c+np.hypot(*(X[k]-X[q]))*(1+w*cost[q])
            if v<D.get(q,1e9): D[q]=v; B[q]=k; heapq.heappush(Q,(v,q))
    p=[e]
    while p[-1]!=s: p.append(B[p[-1]])
    return sum(np.hypot(*(X[a]-X[b])) for a,b in zip(p,p[1:])),2*cost[p].sum()
pl={q['id']:q for q in on('places')}
W1=np.full(len(N),1e9); Q=[] # from anywhere on a road, something to see or find at most 75 m of driving away
for q in on('places')+on('finds'): k=int(far(q['at'],X).argmin()); W1[k]=0; Q.append((0,k))
heapq.heapify(Q)
while Q:
    c,k=heapq.heappop(Q)
    if c>W1[k]: continue
    for q in E[k]:
        v=c+np.hypot(*(X[k]-X[q]))
        if v<W1[q]: W1[q]=v; heapq.heappush(Q,(v,q))
k=int(W1.argmax()); empty=[W1[k],X[k]]; need(W1[k]<=75,f"{W1[k]:.0f} m of driving from {X[k].round()} ({R[N[k][0]]['id']}) to anything")
for j in on('jobs'): a,b=pl[j['from']]['at'],pl[j['to']]['at']; j['s'],j['d']=way(a,b,0),way(a,b,12); need(j['d'][1]<j['s'][1]*.6,f"{j['id']} has no real choice of road")
for r in R: print(r['no'],r['id'],f"{r['len']:.0f} m, climb {r['climb']:.0f} m, steepest {r['steep']*100:.0f}%, mud {r['mud']*100:.0f}%, water {r['wet']*100:.0f}%, light {r['lit']*100:.0f}%, longest dull stretch {r['dull']} m")
for j in on('jobs'): print(j['id'],'short %.0f m (%.0f m mud/water), dry %.0f m (%.0f m)'%(*j['s'],*j['d']))
print('junctions with a goal in sight %d -> %d of %d, road with a goal in sight %.0f -> %.0f%%, with the tower %.0f -> %.0f%%, trees taken out %d of %d, farthest from anything %.0f m at %s'%(before[0],after[0],len(sign),before[1]*100,after[1]*100,before[2]*100,after[2]*100,cut.sum(),len(T_),empty[0],empty[1].round())); [print('  view',p.round(),q['id'],c) for p,q,c in view]
print('height',h.min().round(1),h.max().round(1),'signs',len(sign),'stakes',len(stake),'cloths',len(cloth),'light gaps',len(gap),'total',round(sum(r['len'] for r in R))); print('\n'.join('FAIL '+b for b in bad) or 'all rules hold')
if len(sys.argv)>4 and not bad: json.dump({'hills':[{k:q[k] for k in ('id','at','r','up')} for q in on('hills') if q.get('built')],'signs':[{k:q[k] for k in ('id','near','from','arms')} for q in on('signs') if q.get('built')],**{k:[[round(float(a),2) for a in p] for p in v] for k,v in built.items()}},open(sys.argv[4],'w'),separators=(',',':'))
# ---------- the picture
K=3; c=np.zeros((n,n,3)); c[:]=(158,150,98); c=c*(.48+.52*o[...,None]); c=np.where((m>.45)[...,None],np.array([98,72,47]),c); c=np.where((h<0)[...,None],np.array([72,112,136]),c); c=np.where((h<-.45)[...,None],np.array([42,78,108]),c)
gy,gx_=np.gradient(h); c*=np.clip(1-(gx_+gy)*1.5,.55,1.5)[...,None]
up=np.array(Image.fromarray(h.astype('float32')).resize((n*K,n*K),Image.BICUBIC)); add=np.array(Image.fromarray((h-h0).astype('float32')).resize((n*K,n*K),Image.BICUBIC)); W=n*K
b=np.array(Image.fromarray(c.clip(0,255).astype('uint8')).resize((W,W),Image.BICUBIC)).astype(float)
F=lambda s,b='':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s); P=lambda p:((p[0]+n/2)*K,(p[1]+n/2)*K)
im=Image.fromarray(b.astype('uint8')); D=ImageDraw.Draw(im)
for x,z,t,s,_ in d['trees']: a,q=P((x,z)); r=2+s*.7; D.ellipse((a-r,q-r,a+r,q+r),fill=(34,66,28))
b=np.array(im); lv=np.floor(add); e=np.zeros((W,W),bool); e[1:,:]|=lv[1:]!=lv[:-1]; e[:,1:]|=lv[:,1:]!=lv[:,:-1]; e[:-1]|=e[1:]; e&=add>.3; b[e]=(232,206,150)
im=Image.new('RGB',(W+960,W),(24,26,20)); im.paste(Image.fromarray(b),(0,0)); D=ImageDraw.Draw(im)
G=Image.new('L',(W,W),0); g=ImageDraw.Draw(G)
for q in gap:
    a,z=P(q)
    for r,v in ((46,50),(34,95),(20,150)): g.ellipse((a-r,z-r,a+r,z+r),fill=v)
im.paste(Image.new('RGB',(W,W),(255,226,130)),(0,0),G); D=ImageDraw.Draw(im)
def road(r,w,col):
    s=0
    for a,b in zip(r['L'],r['L'][1:]):
        s+=2
        if r.get('built') or s%(7 if r.get('short') else 11)<(4 if r.get('short') else 8): D.line([P(a),P(b)],fill=col,width=w)
for r in R: road(r,12,(0,0,0))
for r in R: road(r,7,tuple(r['color']))
for b in on('bridges'):
    r=next(r for r in R if r['id']==b['route']); L=[P(p) for p in r['L'] if over(r,p)]; D.line(L,fill=(0,0,0),width=24); D.line(L,fill=(190,140,84),width=18); D.line(L,fill=tuple(r['color']),width=5)
for p,q,_ in view: # where the driver looks
    a,z=np.array(P(p)),np.array(P(q['at'])); l=np.hypot(*(z-a)); u=(z-a)/l
    for s in range(26,int(l)-24,16): D.line((*(a+u*s),*(a+u*(s+7))),fill=(255,250,205),width=3)
def dot(p,r,f,w=3): a,z=P(p); D.ellipse((a-r,z-r,a+r,z+r),fill=f,outline=(0,0,0),width=w)
def txt(x,y,s,f,c=(255,255,255),a='mm'): D.text((x,y),s,font=f,fill=c,anchor=a,stroke_width=3,stroke_fill=(0,0,0))
I={'stake':lambda p:dot(p,4,(255,255,255),1),'cloth':lambda p:D.polygon([(P(p)[0]-8,P(p)[1]-10),(P(p)[0]+12,P(p)[1]-2),(P(p)[0]-8,P(p)[1]+7)],fill=(235,40,40),outline=(0,0,0)),
   'sign':lambda p:D.rectangle((P(p)[0]-14,P(p)[1]-9,P(p)[0]+14,P(p)[1]+9),fill=(214,160,84),outline=(0,0,0),width=3)}
GIFT={'goods':((255,150,70),'Barang'),'view':((120,225,255),'Pemandangan'),'way':((170,240,120),'Jalan pintas')}
def gem(p,f,r=12): a,z=P(p); D.polygon([(a,z-r),(a+r,z),(a,z+r),(a-r,z)],fill=f,outline=(0,0,0),width=3)
def star(p,f,R_=19): a,z=P(p); D.polygon([(a+np.sin(i*np.pi/5)*(R_ if i%2==0 else R_*.45),z-np.cos(i*np.pi/5)*(R_ if i%2==0 else R_*.45)) for i in range(10)],fill=f,outline=(0,0,0))
for q in stake: I['stake'](q)
for q in cloth: I['cloth'](q)
for q in sign: I['sign'](q)
for r in R:
    L=r['L']; best=max(range(len(L)//5,len(L)*4//5),key=lambda t:min(np.hypot(*(L[t]-p)) for p in sign+cloth+[q['at'] for q in on('places')+on('finds')])); dot(L[best],19,tuple(r['color'])); D.text(P(L[best]),r['no'],font=F(25,'-Bold'),fill=(0,0,0),anchor='mm')
for q in on('bridges'): a,z=P(q['at']); txt(a+100,z,q['name'],F(20))
for q in on('hills'): a,z=P(q['at']); txt(a,z-q['r']*K*.62,f"+{q['up']} m",F(21,'-Bold'),(255,226,160))
for q in on('places'): star(q['at'],(255,214,60)); a,z=P(q['at']); txt(min(a,W-120),z+(-34 if q.get('up') else 32),q['name'],F(22,'-Bold'))
for q in on('finds'): gem(q['at'],GIFT.get(q.get('gift'),((255,0,0),))[0]); a,z=P(q['at']); txt(a,z+24,q['name'],F(17),(255,236,214))
for q in on('secrets'): dot(q['at'],17,(170,110,235)); a,z=P(q['at']); txt(a,z,'?',F(24,'-Bold')); txt(a,z+32,q['name'],F(20),(226,205,255))
x=W+36; y=26; T=lambda s,f,c=(255,255,255),dx=0,dy=0:D.text((x+dx,y+dy),s,font=f,fill=c); gold=(255,210,122); soft=(205,202,188)
T(f"Peta rawa, versi {W_['version']}",F(44,'-Bold'),gold); y+=58; T('Garis penuh sudah dibangun. Garis putus baru usulan.',F(22),soft); y+=44
for r in R:
    D.rectangle((x,y+4,x+28,y+32),fill=tuple(r['color'])); T(f"{r['no']}  {r['name']}",F(25,'-Bold'),dx=42); T(f"{round(r['len']/10)*10} m",F(23),soft,dx=780); y+=30; T(r['what'],F(19),soft,dx=42); y+=27
y+=2; T(f"Total {sum(r['len'] for r in R)/1000:.1f} km. Tanah baru: dari {h.min():.0f} sampai +{h.max():.0f} meter",F(23,'-Bold'),gold); y+=40
T('Penanda',F(27,'-Bold'),gold); y+=42; U=lambda:((x+14)/K-n/2,(y+14)/K-n/2)
for f,t in ((lambda:star(U(),(255,214,60),16),'Tempat tujuan'),(lambda:dot(U(),13,(170,110,235)),'Rahasia, sengaja di luar jalan'),*((lambda g=g:gem(U(),g[0]),'Temuan kecil: '+g[1].lower()+f" ({sum(q.get('gift')==k for q in on('finds'))})") for k,g in GIFT.items()),(lambda:[D.line((x+k,y+14,x+k+7,y+14),fill=(255,250,205),width=3) for k in (0,12,24)],f'Yang terlihat dari sini ({cut.sum()} pohon dibuka)'),(lambda:I['sign'](U()),f'Papan kayu di percabangan ({len(sign)})'),(lambda:I['cloth'](U()),f'Kain merah di tikungan gelap ({len(cloth)})'),(lambda:I['stake'](U()),f'Patok di jalan yang menembus air ({len(stake)})'),(lambda:dot(U(),14,(255,226,130),1),f'Celah cahaya sebagai penuntun ({len(gap)})'),(lambda:D.line((x,y+14,x+28,y+14),fill=(232,206,150),width=4),'Garis tinggi bukit, tiap 1 meter')): f(); T(t,F(22),(232,230,220),dx=42); y+=32
y+=8; T('Contoh misi: pendek lawan kering',F(27,'-Bold'),gold); y+=42; r10=lambda v:round(v/10)*10
for j in on('jobs'):
    T(f"{j['cargo']}: {pl[j['from']]['name'].replace(' (mulai)','')} ke {pl[j['to']]['name'].replace(' (mulai)','')}",F(22,'-Bold')); T(j['trait'],F(19),soft,dx=490,dy=3); y+=29
    T(f"Pendek {r10(j['s'][0])} m, lumpur/air {r10(j['s'][1])} m.   Kering {r10(j['d'][0])} m, lumpur/air {r10(j['d'][1])} m",F(19),soft); y+=34
im.save(sys.argv[3],quality=86); print(im.size,'legend ends at',y,'of',W); sys.exit(bool(bad))
