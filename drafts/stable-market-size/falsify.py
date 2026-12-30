"""Independent finite checks. No generator, certificate, verifier or DA imports."""
from itertools import combinations,permutations,product
from functools import lru_cache
from pathlib import Path
import json

def brute(n,d):
    V=range(n)
    markets=candidates=stable=0
    best={}
    for rows in product(combinations(V,d),repeat=n):
        cols=[tuple(i for i in V if j in rows[i]) for j in V]
        if any(len(c)!=d for c in cols):continue
        assignments=[]
        for f in product(*[row+(-1,) for row in rows]):
            vals=[y for y in f if y>=0]
            if len(set(vals))!=len(vals):continue
            inv=tuple(f.index(y) if y in f else -1 for y in V)
            assignments.append((f,inv))
        assert any(-1 not in f for f,g in assignments)
        for prefs in product(*(permutations(r) for r in list(rows)+cols)):
            markets+=1
            A,B=prefs[:n],prefs[n:]
            candidates+=len(assignments)
            sizes=set()
            for f,g in assignments:
                if any((f[x]<0 or A[x].index(y)<A[x].index(f[x])) and
                       (g[y]<0 or B[y].index(x)<B[y].index(g[y]))
                       for x in V for y in rows[x]):continue
                stable+=1
                sizes.add(f.count(-1))
            assert len(sizes)==1
            u=sizes.pop()
            G=sum(abs(i-B[y].index(x)) for x in V for i,y in enumerate(A[x]))
            best[u]=min(best.get(u,G),G)
    expect={u:max(2*k*k*u-k*(k-1)*n for k in range(d))
            for u in range(n-d+1) if (2*d-1)*u<=(d-1)*n}
    assert best==expect,(best,expect)
    return dict(n=n,d=d,markets=markets,matchings=candidates,stable=stable,min_gap=best)

def transport(m,u,d,L):
    # Place each single's rank token in ANY receiving rank from 2 to d,
    # including backwards. Minimize (number changed, absolute gap) lexicographically.
    @lru_cache(None)
    def dp(free):
        used=(d-1)*m-sum(free)
        if used==u*d:return (0,0)
        i=1+used//u
        ans=(10**6,10**6)
        for z,c in enumerate(free):
            gap=abs(i-(z+2))
            if c and gap<=L:
                a,b=dp(free[:z]+(c-1,)+free[z+1:])
                ans=min(ans,(a+(gap!=0),b+gap))
        return ans
    return dp((m,)*(d-1))

if __name__=='__main__':
    raw=[brute(n,d) for n in range(1,5) for d in range(1,n+1) if n<4 or d<=2]
    checks=0
    for d in range(2,7):
        for m in range(d,9):
            for u in range(1,m):
                if d*u>(d-1)*m:continue
                for L in range(1,d):
                    expected=tuple(sum(max(0,u-k*(m-u)) for k in range(0,d-1,l)) for l in (L,1))
                    actual=transport(m,u,d,L)
                    assert actual==expected,(m,u,d,L,actual,expected)
                    checks+=1
    out=dict(brute=raw,transport_cases=checks,violations=0)
    print(out)
    Path('falsification.json').write_text(json.dumps(out,indent=2)+'\n')
