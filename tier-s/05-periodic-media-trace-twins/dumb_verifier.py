from itertools import permutations,combinations
from collections import Counter
import json,sys
def orbit(x): return {y[i:]+y[:i] for y in (x,x[::-1]) for i in range(len(x))}
def add(*v): return tuple(map(sum,zip(*v)))
def decks(x):
    y=x+x
    yield Counter(add(y[i],y[i+1]) for i in range(len(x)))
    if len(x)==6:
        yield Counter((add(*x[::2]),add(*x[1::2])))
        yield Counter(add(*y[i:i+3]) for i in range(6))
def check(x,p,c):
    y=tuple(x[i] for i in p); dimen=len(x[0]); c[0][dimen]+=1
    if y in orbit(x): c[1][dimen]+=1; return
    for a,b in zip(decks(x),decks(y)):
        if a==b: continue
        u=next(iter(a-b))
        for v in b-a:
            d=tuple(i-j for i,j in zip(u,v))
            k=next(i for i,t in enumerate(d) if t)
            check(tuple(tuple(t*d[k]-r[k]*d[j] for j,t in enumerate(r) if j!=k) for r in x),p,c)
        return
    for w in orbit(x)|orbit(y):
        if len(w)!=6: continue
        u,v,h,r,s,z=w
        if u==r and h==s and add(u,h)==add(v,z) and (u,v,h,z,u,h) in (orbit(y) if w in orbit(x) else orbit(x)): c[2][dimen]+=1; return
    raise ValueError((x,y))
def run(n):
    I=tuple(range(n)); G=orbit(I); out={}
    X=tuple(tuple(int(i==j) for j in I) for i in I)
    for p in permutations(I):
        if p!=min(q for g in G for q in orbit(tuple(g[i] for i in p))):continue
        c=[[0]*(n+1) for _ in range(3)]; check(X,p,c)
        out[''.join(map(str,p))]=c
    return out
data={str(n):run(n) for n in range(4,7)}
for n in (12,14,16):
    seen={}; count=0
    for pos in combinations(range(1,n),n//2-1):
        x=(1,)+tuple(int(i in pos) for i in range(1,n))
        if x!=max(orbit(x)): continue
        count+=1; a,b,c,d=1,0,0,1
        for bit in x:
            t,u,v=(77,12,-108) if bit else (3,4,-4)
            a,b,c,d=a*t+b*v,a*u+b*t,c*t+d*v,c*u+d*t
        if seen.setdefault(a+d,x) not in orbit(x)|orbit(tuple(1-i for i in x)): raise ValueError(x)
    data[str(n)]=[count,len(seen)]
if data!=json.loads(open(sys.argv[1] if sys.argv[1:] else 'certificate.json').read()): sys.exit(1)
print('verified')
