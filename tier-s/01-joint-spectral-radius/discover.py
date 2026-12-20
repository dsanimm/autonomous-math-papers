from fractions import Fraction as F
from math import comb
from pathlib import Path
import subprocess,csv,json,time
t0=time.perf_counter()
subprocess.run(['rustc','-C','target-cpu=native','-O','discover.rs'],check=True)
t1=time.perf_counter()
with open('search.csv','wb') as f:subprocess.run(['./discover.exe'],stdout=f,check=True)
t2=time.perf_counter()
v={}
cases=0
for row in csv.DictReader(open('search.csv')):
    h,s,t,n,score,ties=map(int,list(row.values())[:6])
    cases+=n
    assert n==comb(t-1,s-1)
    q,r=divmod(t-s,s)
    assert score==comb(q,h)**(s-r)*comb(q+1,h)**r
    assert ties==(comb(s,r) if score else n)
    v[h,s,t]=score
def cmp(x,y):
    a,i=x;b,j=y
    return a**j>b**i
def opt(h,s,n,b):
    best=(F(1),n)
    for t in range(n+1,97):
        x=(F(v[h,s,t],v[h,s,n])*b**(t-n),t)
        if cmp(x,best):best=x
    a,i=best
    assert a**96>=(F(v[h,s,96],v[h,s,n])*b**(96-n))**i
    assert a>(b*F(96//s,96//s-h))**i
    return str(a),i
print('build/search seconds',t1-t0,t2-t1,'rows',len(v),'compositions',cases)
for s in (1,2,3):
    print(s,v[2,s,17],[(str(b),opt(2,s,17,b)) for b in [F(3,5),F(2,3),F(4,5),F(1)]])
