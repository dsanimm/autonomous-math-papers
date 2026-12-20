"""Boundary attacks, independent of the verifier. Run with assertions enabled."""
from collections import Counter
from itertools import combinations, combinations_with_replacement, accumulate
from math import comb
from pathlib import Path
import json
if not __debug__: raise RuntimeError("run without -O")
cert=list(map(bytes.fromhex,json.load(open("certificate.json"))))
def pairs(v): return combinations(v,2)
def hinge_attack():
    # Recompute incidences from row intersections, then replace each column
    # by every other byte. Weak submajorization is checked at every rank.
    attacks=0
    col=[[int((c>>i&1)==(c>>j&1)==t) for i,j in pairs(range(8)) for t in [0,1]] for c in range(256)]
    for n in range(8,36):
        w=cert[n-1] if n<=21 else cert[n-15]+cert[13]
        counts=list(map(sum,zip(*(col[x] for x in w))))
        baseline=list(accumulate(sorted(counts,reverse=True)))
        for c in w:
            rem=[a-b for a,b in zip(counts,col[c])]
            for y in range(256):
                if c==y: continue
                changed=sorted(map(int.__add__,rem,col[y]),reverse=True)
                assert all(a>=b for a,b in zip(accumulate(changed),baseline)),(n,c,y)
                attacks+=1
    return attacks
def six_by_five():
    # Exact independent attack on the first odd k parity exception.
    costs=[[comb((x&y).bit_count(),2)+comb((31^(x|y)).bit_count(),2)
            for y in range(32)] for x in range(32)]
    hist=Counter()
    for rows in combinations_with_replacement(range(32),6):
        hist[sum(costs[x][y] for x,y in pairs(rows))]+=1
    assert min(hist)==4 and sum(hist.values())==comb(37,6)
    return dict(multisets=sum(hist.values()),minimum=min(hist),minimizers=hist[4])
def degree_graph(vertices,deg):
    # Independent Havel-Hakimi, no circulants.
    need=dict(zip(vertices,deg))
    while need:
        i=max(need,key=need.get)
        a=need.pop(i)
        assert 0<=a<=len(need)
        for j in sorted(need,key=need.get,reverse=True)[:a]:
            need[j]-=1
            yield tuple(sorted((i,j)))
def lift(k,n):
    V=tuple(range(2*k))
    U,W=V[:k],V[k:]
    edges=list(pairs(V))
    b=(n*(k-1)+2*k-2)//(4*k-2)
    t=n*(k-1)-2*(2*k-1)*b
    z=[(1 if i<k else -1)*(n%2) for i in V]
    rep=[(n+x)//2 for x in z]
    red=Counter(dict.fromkeys(edges,b))
    exceptional=False
    if n%2==0:
        for e in degree_graph(V,[abs(t)//2]*len(V)): red[e]+=1 if t>0 else -1
    elif abs(t)>=k-1:
        sign=1 if t>0 else -1
        for e in pairs(U if t>0 else W): red[e]+=sign
        for i in U:
            for j in range((abs(t)-k+1)//2): red[i,k+(i+j)%k]+=sign
    else:
        u=(k-1+t)//2
        v=k-1-u
        exceptional=bool(k*u%2)
        if exceptional: red[0,k]+=1
        for e in degree_graph(U,[u-exceptional]+[u]*(k-1)): red[e]+=1
        for e in degree_graph(W,[v+exceptional]+[v]*(k-1)): red[e]-=1
    coeff=Counter({U:n})
    def change(K,s):
        K=tuple(sorted(K))
        coeff[K]+=s
        for e in pairs(K): rem[e]-=s
    rem=red.copy()
    for e in pairs(U): rem[e]-=n
    for i,j in zip([i for i in U for _ in range(n-rep[i])],[j for j in W for _ in range(rep[j])]):
        change(U,-1)
        change((*[h for h in U if h!=i],j),1)
    def trade(i,j,p,q,m):
        if m:
            H=[v for v in V if v not in (i,j,p,q)][:k-2]
            for a,c,s in [(i,j,m),(p,q,m),(i,p,-m),(j,q,-m)]: change([*H,a,c],s)
    p,q=V[-2:]
    for i,j in pairs(V[:-2]): trade(i,j,p,q,rem[i,j])
    for i in V[1:-2]: trade(i,p,q,0,rem[i,p])
    assert not any(rem.values())
    times=max(0,-min(coeff.values()))
    # Materialize every block coefficient after lifting, then count both colors.
    total=0
    counts=[Counter(),Counter()]
    for K in combinations(V,k):
        c=coeff[K]+times
        assert c>=0
        total+=c
        for color,A in enumerate([K,[x for x in V if x not in K]]):
            for e in pairs(A): counts[color][e]+=c
    assert total==n+times*comb(2*k,k)
    dev=[a-b-times*comb(2*k-2,k-2) for C in counts for a in C.values()]
    assert min(dev)>=-1 and max(dev)<=1 and sum(dev)==k*t
    assert sum(map(abs,dev))==max(k*abs(t),n%2*k*(k-1))+2*exceptional
    return times,exceptional
results={}
for k in range(2,7):
    cases=[lift(k,n) for n in range(1,comb(2*k,k)+1)]
    results[2*k]=dict(residues=len(cases),max_translations=max(t for t,e in cases),parity_cases=sum(e for t,e in cases))
print(json.dumps(dict(lifts=results,replacements=hinge_attack(),odd_6x5=six_by_five(),failures=0),indent=2))
