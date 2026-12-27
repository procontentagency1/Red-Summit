def load(n): return [list(map(float,l.split())) for l in open(n)]
a,b,c=load('ex_o1.txt'),load('ex_o2.txt'),load('ex_t1.txt')
for name,x,y in (('old vs old',a,b),('old vs new',a,c)):
    first=next((i for i,(p,q) in enumerate(zip(x,y)) if p!=q),None)
    worst=max(max(abs(u-v) for u,v in zip(p[:3],q[:3])) for p,q in zip(x,y))
    print(name,'steps',len(x),len(y),'first difference at step',first,'largest position gap (m)',round(worst,6))
