"""Independent max-weight subset partition DP and raw Gaussian intensity tests."""
import json, itertools, math
from functools import cache
from pathlib import Path
def solve(n,w):
    r=len(w)
    size=1<<n
    masks=range(size)
    internal=[]
    for mask in masks:
        sites=[i for i in range(n) if mask>>i&1]
        internal.append(sum(w[min(j-i,n+i-j)-1] for i,j in itertools.combinations(sites,2)
                            if min(j-i,n+i-j)<=r))
    stats=[0]*5
    for c in range(1,n):
        @cache
        def saved(mask):
            if mask.bit_count()<=c: return internal[mask]
            a=mask
            opt=0
            while a:
                if a&-mask and a.bit_count()<=c:
                    opt=max(opt,internal[a]+saved(mask^a))
                a=(a-1)&mask
            return opt
        vals=[10**8]*(n+1)
        for x in masks:
            m=x.bit_count()
            if m>c: vals[m]=min(vals[m],internal[x]-saved(x))
        for m in range(c+1,n+1):
            z=n-m
            s=m-c
            q=math.ceil(m/c)
            l=m-(q-1)*c
            b=(n-2*z)*sum(w)-(q-1)*internal[(1<<c)-1]-internal[(1<<l)-1]
            fit=z<=1 or (z-1)*math.ceil(r/c)+math.ceil(max(0,r-l)/c)<=q-1
            stats[0]+=1
            if b>vals[m] or fit and b!=vals[m]: raise ValueError((n,w,m,s,'packing'))
            if fit: stats[1]+=1
            elif r==1 or w[0]>w[1]:
                stats[2]+=1
                if vals[m]==b: raise ValueError((n,w,m,s,'strict'))
            elif vals[m]==b: stats[4]+=1
            if 2*s<=m:
                stats[3]+=1
                a=(1<<s)-1
                h=((1<<c)-1)<<(s+z//2)
                if vals[m]!=internal[a|h]-internal[a]-internal[h]:
                    raise ValueError((n,w,m,s,'binary'))
    return stats
def raw(a,b):
    x,y=a
    u,v=b
    return ((x+u)**2+(y+v)**2,(x-v)**2+(y+u)**2)
def phase(a,b):
    x,y=a
    u,v=b
    return x*u+y*v,y*u-x*v
points=list(itertools.product(range(-3,4),repeat=2))
pairs=[(a,b) for a,b in itertools.product(points,repeat=2) if phase(a,a)==phase(b,b)]
counts=[0]*3
for (a,b),(c,d) in itertools.product(pairs,repeat=2):
    cost=sum(x!=y for x,y in zip(raw(a,c),raw(b,d)))
    disagree=phase(a,c)!=phase(b,d)
    if bool(cost)!=disagree: raise ValueError('polarization')
    if b==(a[0],-a[1]) and d==(c[0],-c[1]) and cost>1: raise ValueError('attainment')
    counts[cost]+=1
rows=[]
for n in range(3,12):
    for r in range(1,(n+1)//2):
        for w in sorted({(1,)*r,tuple(range(r,0,-1)),(3,)+(1,)*(r-1)}):
            rows.append([n,w,solve(n,w)])
out=dict(fields=['cells','packing_equal','forced_strict','two_block','flat_extra_equal'],
         totals=[sum(t) for t in zip(*(row[-1] for row in rows))],intensity_cost_counts=counts,rows=rows,violations=0)
Path("falsification.json").write_text(json.dumps(out,indent=1))
print(out['totals'],counts)
