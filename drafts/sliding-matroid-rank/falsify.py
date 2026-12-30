"""Attack the formula by tabulating all continuation truth tables via supports."""
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path
import json

# A rank-four sparse paving example on four pairs, with all but one
# of the six pair-unions forbidden as bases (Vamos).
def vamos(s):
    return min(len(s),4)-int(s in ({0,1,2,3},{0,1,4,5},{0,1,6,7},{2,3,4,5},{2,3,6,7}))

def check(name,m,rho,z,w,k):
    # Append an optional loop. No flag compression in the oracle.
    n=m+z
    U=range(1<<n)
    ground=range(n)
    rank=[rho({i for i in range(m) if a>>i&1}) for a in U]
    closure=[sum(1<<i for i in ground if rank[a|1<<i]==rank[a]) for a in U]
    R=rank[-1]
    flats=set(closure)
    flags={closure[0]:1}
    f=[1]
    for j in range(1,R+1):
        flags={b:sum(c for a,c in flags.items() if a&b==a) for b in flats if rank[b]==j}
        f.append(sum(flags.values()))
    expect=1
    if 1<=k<=min(w,R):
        expect+=sum(f[min(r,k-1)]*comb(w-k+r-1+z,r-1+z) for r in range(1,k+1))
    if k==0: expect=1
    @lru_cache(None)
    def responses(d,a):
        # Every nonempty support of size <= d can be padded with repetitions.
        return sum(1<<b for b in U if (0<b.bit_count()<=d or b==d==0) and rank[a|b]>=k)
    seen={}
    backward={}
    histories=0
    for length in range(w+1):
        for h in product(ground,repeat=length): # newest first
            a=0
            labels=[]
            probes=[]
            for t in range(w):
                b=a if t>=length else a|1<<h[t]
                probes.append(responses(w-1-t,b))
                if rank[b]>rank[a] and rank[b]<=k and t<w-k+rank[b] and k<=R:
                    labels.append((t,closure[b] if rank[b]<k else None))
                a=b
            p,q=tuple(probes),tuple(labels)
            if seen.setdefault(p,q)!=q or backward.setdefault(q,p)!=p:
                raise AssertionError((name,z,w,k,h))
            histories+=1
    if len(seen)!=expect: raise AssertionError((name,z,w,k,expect,len(seen)))
    return dict(matroid=name,loop=z,width=w,threshold=k,histories=histories,states=len(seen))
families=[
 ('free',3,len,6),
 ('parallel',4,lambda s:len({0 if x==1 else x for x in s}),5),
 ('uniform-2',4,lambda s:min(len(s),2),5),
 ('triangle-plus-coloop',4,lambda s:min(len(s-{3}),2)+int(3 in s),5),
 ('Vamos',8,vamos,5),
 ('rank-zero',2,lambda s:0,3)]
rows=[check(name,m,rho,z,w,k) for name,m,rho,limit in families
      for z in range(2) for w in range(1,limit+1) for k in range(rho(set(range(m)))+2)]
out=dict(cases=len(rows),history_tests=sum(x['histories'] for x in rows),violations=0)
print(out)
Path('falsification.json').write_text(json.dumps(dict(**out,rows=rows),indent=1))
