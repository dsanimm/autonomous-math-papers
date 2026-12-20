"""Independent direct product oracle. Does not import verifier or solver."""
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement as multisets
from math import prod
from functools import cache
import json
from pathlib import Path
@cache
def norm(s,K):
    # Critical points interlace distinct roots. The log derivative decreases
    # on every gap. Product of individual suprema encloses each maximum.
    val=lambda z:prod(abs(1-a*z) for a in s)
    low=high=max(val(Q(1)),val(K))
    roots=sorted({1/a for a in s})
    for l,r in zip(roots,roots[1:]):
        if r<=1 or l>=K:continue
        for _ in range(76):
            z=(l+r)/2
            slope=sum(a/(a*z-1) for a in s)
            if slope>0:l=z
            elif slope<0:r=z
            else:l=r=z;break
        l,r=max(l,1),min(r,K)
        if l<=r:
            low=max(low,val((l+r)/2))
            high=max(high,prod(max(abs(1-a*l),abs(1-a*r)) for a in s))
    return low,high
def direct(s,K,k):
    vals=[norm(p,K) for p in set(combinations(s,k+1))]
    return max(x for x,y in vals),max(y for x,y in vals)
rows=json.loads(Path('certificate.json').read_text())
counts=dict(schedules=0,split=0,proposals=0,near_threshold=0)
for row in rows:
    k=row[0];K,x,y,L,R,I,lo,hi=map(Q,row[1:])
    h=2/(1+K);B=(1-h)**(k+1)
    a,b=direct((y,)*k+(x,)*k,K,k)
    assert a<=max(L,R,I)<=b and b-a<B/10**16
    assert lo<=min(a,B) and min(b,B)<=hi+B/10**16
    counts['proposals']+=1
    if k==3 and abs(K-Q(1233703757,10**9))<Q(1,10**7):
        assert (b<B if K<Q(12337037575,10**10) else a>B)
        counts['near_threshold']+=1
    if k>4 or K not in (Q(11,10),Q(5,4),Q(2),Q(10)):continue
    # Off-grid, tied, boundary and individually expansive steps are included.
    grid=(1/(2*K),1/K,(1/K+h)/2,h,(1+h)/2,Q(1),Q(3,2))
    for s in multisets(grid,2*k):
        a,b=direct(s,K,k)
        assert a>=lo-B/10**16 and b>=lo
        if s[k-1]<h<s[k]:
            c,d=direct((s[k-1],)*k+(s[k],)*k,K,k)
            assert c<=b and d<=a+B/10**16
            counts['split']+=1
        else:assert a>=B
        counts['schedules']+=1
counts['survivor_polynomials']=norm.cache_info().currsize
counts['violations']=0
print(counts)
Path('falsification.json').write_text(json.dumps(counts,indent=2))
