"""Independent determinant oracle on full absorbing systems and signed lattice attacks."""
from fractions import Fraction as Q
from itertools import combinations,product
from math import comb
from pathlib import Path
import json
def det(A):
    # Bareiss elimination. Both Cramer matrices used here have nonzero leading minors.
    a=[row.copy() for row in A]
    prev=1
    for j in range(len(a)-1):
        p=a[j][j]
        assert p
        for i in range(j+1,len(a)):
            for l in range(j+1,len(a)):
                val=p*a[i][l]-a[i][j]*a[j][l]
                a[i][l],rem=divmod(val,prev)
                assert rem==0
        prev=p
    return a[-1][-1]
def first(N,sites,B,a):
    A=[[0]*N for _ in range(N)]
    rhs=[1]
    A[0][:2]=[1,-1]
    for i in range(1,N):
        l,r=(B-a,B) if i in sites else (1,1)
        A[i][i-1:i+2]=[-l,l+r,-r][:N-i+1]
        rhs.append(l+r)
    denom=det(A)
    for row,b in zip(A,rhs):row[0]=b
    return Q(det(A),denom)
def energy(z,r):
    return sum(x*y*r**abs(i-j) for i,x in enumerate(z) for j,y in enumerate(z))
def expected(m,d,r):
    return r*sum(r**(i*d) for i in range(m-1))<1
total=cases=signed=brackets=particles=0
for B,a,e in [(2,1,1),(3,1,1),(4,1,1),(4,2,-1),(5,2,-1),(6,2,-1),(5,3,-1)]:
    for m,d in product(range(2,8),range(1,5)):
        k=m*d
        g=[(B if i in (0,k) else a)+e*int(i%d==0) for i in range(k+1)]
        N=sum(g)
        if N>16 or comb(N-1,k)>3500:continue
        sites=tuple(sum(g[:i]) for i in range(1,k+1))
        c=first(N,sites,B,a)
        r=Q(B-a,B)
        assert c==energy(g,r)
        vals=[first(N,p,B,a) for p in combinations(range(1,N),k)]
        assert (min(vals)==c and vals.count(c)==1) if expected(m,d,r) else min(vals)<c
        cases+=1
        total+=len(vals)
for m,d in [(2,1),(2,2),(3,1),(4,1),(5,1)]:
    k=m*d
    for r in [Q(1,7),Q(1,2),Q(3,5),Q(2,3),Q(99,100)]:
        vals=[]
        for prefix in product(range(-2,4),repeat=k):
            z=prefix+(m+1-sum(prefix),)
            if not -2<=z[-1]<=3:continue
            vals.append((energy(z,r),min(z)))
            signed+=1
        c=energy([int(i%d==0) for i in range(k+1)],r)
        best=min(vals)[0]
        assert all(low>=0 for h,low in vals if h==best)
        assert (best==c)==expected(m,d,r)
# Both sides of the irrational root. Evaluate the two energies by direct sums.
for m,d in [(3,1),(4,1),(3,2),(6,3),(10,4),(15,2),(5,7)]:
    lo,hi=Q(0),Q(1)
    for _ in range(32):
        x=(lo+hi)/2
        if expected(m,d,x):lo=x
        else:hi=x
    for r in [lo,hi]:
        y=list(range(0,m*d+1,d))
        def cost(y):return sum(r**abs(i-j) for i in y for j in y)
        ref=cost(y)
        y[1]-=1
        assert (cost(y)>ref)==(r==lo)
        brackets+=1
        if m*d<=9:
            from itertools import combinations_with_replacement
            scores=[cost(z) for z in combinations_with_replacement(range(m*d+1),m+1)]
            assert (min(scores)==ref)==(r==lo)
            particles+=len(scores)
out=dict(systems=total,parameter_sets=cases,signed_vectors=signed,near_threshold=brackets,particle_lists=particles,violations=0)
print(out)
Path('falsification.json').write_text(json.dumps(out,indent=2))

