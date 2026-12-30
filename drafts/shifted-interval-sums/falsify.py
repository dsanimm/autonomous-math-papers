"""Falsification using a residue shortest-path oracle and explicit Python sumsets."""
from collections import Counter
from itertools import combinations
from heapq import heappop,heappush
import json,random
from pathlib import Path

def genus(A,m):
    d=[10**18]*m
    d[0]=0
    heap=[(0,0)]
    while heap:
        w,r=heappop(heap)
        if d[r]!=w: continue
        for x in A:
            z=w+m+x
            u=z%m
            if z<d[u]:
                d[u]=z
                heappush(heap,(z,u))
    assert max(d)<10**18
    return sum(w//m for w in d)

counts=Counter()
def test(A,k,qs,source):
    t=k+1-len(A)
    assert k>=2*t+1
    gaps=[y-x-1 for x,y in zip(A,A[1:]) if y>x+1]
    L=max(gaps)
    bmax=min(min(set(range(k+1))-set(A))-1,k-max(set(range(k+1))-set(A))-1)
    S=set(A)
    h=[t]
    low=[t]
    for j in range(2,max(L+1,max(qs)+1)+1):
        S={x+y for x in S for y in A}
        h.append(j*k+1-len(S))
        low.append(len(set(range(k))-S))
        for b in range(1,bmax+1):
            a=sum(max(0,w-(j-1)*b) for w in gaps)
            if j>=3 or k>=2*t+b+1:
                assert h[-1]<=a,(k,A,j,h,a)
                counts['profile_checks']+=1
            elif h[-1]>a:
                counts['outside_density_counterexamples']+=1
    for q in qs:
        g=genus(A,q*k)
        base=sum((r+k-1)//k for r in range(1,q*k))
        assert g==base+sum(h[:q])+low[q],(k,A,q,g,h,low)
        counts['shortest_path_checks']+=1
        counts['nonzero_last_layer']+=int(low[q]>0)
        if source=='packed':
            assert g==base+sum(h[:q+1])
    counts[source]+=1

for k in range(5,16):
    for t in range(1,(k-1)//2+1):
        for holes in combinations(range(2,k-1),t):
            test([x for x in range(k+1) if x not in holes],k,[2,3,5],'exhaustive')
rng=random.Random(1702)
for _ in range(300):
    k=rng.randrange(16,60)
    t=rng.randint(1,(k-1)//2)
    holes=set(rng.sample(range(2,k-1),t))
    test([x for x in range(k+1) if x not in holes],k,[rng.randint(2,9)],'random')
for b in range(1,6):
    for L in range(1,12):
        t=2*L+L//2
        k=max(2*t+b+1,2*b+t+(t+L-1)//L)
        A=[i for i in range(k+1) if i<=b or i>=b+t+(t+L-1)//L or (i-b)%(L+1)==0]
        test(A,k,[2,3,6],'packed')
        test(sorted(k-i for i in A),k,[2,3,6],'reflected')
for b in range(1,26):
    k=3*b+2
    A=list(range(b+1))+list(range(k-b,k+1))
    assert 2*k+1-len({x+y for x in A for y in A})==2
    assert genus(A,2*k)==3*k-2+(b+1)+2
    counts['sharp_density_failures']+=1
    k=4*b+2
    A=list(range(b+1))+list(range(k-b,k+1))
    assert 3*k+1-len({x+y+z for x in A for y in A for z in A})==3
    counts['sharp_degree_three_failures']+=1
counts['in_scope_violations']=0
print(json.dumps(counts,indent=2))
Path('falsification.json').write_text(json.dumps(counts,indent=2)+'\n')
