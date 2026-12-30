"""Finite checks for 'Which odd cycles change the price of repetition?'

Use Python 3.10+ and no -O flag. Prices are integral in these examples.
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, permutations, product
from fractions import Fraction as F


def subsets(pool):
    for n in range(len(pool)+1):
        yield from map(frozenset,combinations(pool,n))


def parameter(b,panels):
    """Find the least odd demand using the double-cover Hall test."""
    def mass(S):
        return sum(b[i] for i in S)

    V = frozenset(range(len(b)))
    best = None
    for S in subsets(V):
        size = mass(S)
        if size%2==0 or (best is not None and best[0]<=size):
            continue
        outside = set().union(*(e for e in panels if e.isdisjoint(S)))
        if outside != V-S:
            continue
        neighbors = {i:set() for i in S}
        for e in panels:
            if len(e)==2 and e<=S:
                i,j=e
                neighbors[i].add(j)
                neighbors[j].add(i)
        if all(mass(T)<=mass(set().union(*(neighbors[i] for i in T)))
               for T in subsets(S)):
            best = size,S
    return best if best else (None,None)


def prices(b,panels,w,levels):
    """Independent multicover recurrence. Oversupply is allowed."""
    choices = [[] for _ in b]
    for e,c in zip(panels,w):
        for i in e:
            choices[i].append((tuple(int(j in e) for j in range(len(b))),c))
    assert all(choices)

    @lru_cache(None)
    def cost(d):
        if not any(d):
            return 0
        i = next(i for i,k in enumerate(d) if k)
        return min(c+cost(tuple(max(0,k-z) for k,z in zip(d,x))) for x,c in choices[i])

    out = {r:cost(tuple(k*r for k in b)) for r in levels}
    cost.cache_clear()
    return out


def cycle_length(n,panels):
    """An ordinary odd cycle whose complement remains coverable."""
    V = set(range(n))
    present = set(panels)
    for k in range(3,n+1,2):
        for S in combinations(range(n),k):
            if set().union(*(e for e in panels if e.isdisjoint(S)))!=V-set(S):
                continue
            for order in permutations(S[1:]):
                path = (S[0],)+order+(S[0],)
                if all(frozenset(pair) in present for pair in zip(path,path[1:])):
                    return k
    return None


def compare(b,panels,levels):
    beta,S = parameter(b,panels)
    if set(b)=={1}:
        assert cycle_length(len(b),panels)==beta
    sample = tuple(1+(3*j+sum(e))%7 for j,e in enumerate(panels))
    c = prices(b,panels,sample,levels)
    for r in levels:
        assert c[r] <= r*c[1]
        if r%2==0:
            assert 2*c[r]==r*c[2]
        for s in levels:
            # Cross multiplication for the ratio of the per-copy costs.
            if beta and (r%2)*s>(s%2)*r:
                assert c[r]*(s*beta+s%2)<=c[s]*(r*beta+r%2)
            else:
                assert s*c[r]<=r*c[s]
    if S:
        unit = tuple(int(bool(e & S)) for e in panels)
        exact = prices(b,panels,unit,levels)
        assert all(exact[r]==(beta*r+1)//2 for r in levels)
    return beta


def small():
    for n,allow_singletons in [(4,True),(5,False)]:
        indices = range(n)
        edges = list(combinations(indices,2))
        if allow_singletons:
            edges += [(i,) for i in indices]
        vectors = [(1,)*n]
        if n==4:
            vectors += [(1,2,1,2),(2,2,1,1),(1,1,2,3)]
        counts = Counter()
        for selected in subsets(tuple(map(frozenset,edges))):
            if len(set().union(*selected))<n:
                continue
            # Preserve the same price order as in the list above.
            panels = tuple(t for t in map(frozenset,edges) if t in selected)
            for b in vectors:
                beta = compare(b,panels,(1,2,3,4))
                counts[beta] += 1
        print("vertices",n,"singletons allowed",allow_singletons,
              "catalogues",sum(counts.values())//len(vectors),"profiles",dict(counts),flush=True)


def changes():
    """Exhaust all catalogues and small prices on three items."""
    V = frozenset(range(3))
    allpanels = [frozenset(e) for j in (1,2) for e in combinations(range(3),j)]
    a,b = (3,1,2),(1,2,2)
    actual = Counter()
    cases = 0
    for labels in product((-1,0,1,2),repeat=6):  # -1 means unavailable
        panels = tuple(e for e,c in zip(allpanels,labels) if c>=0)
        if set().union(*panels)!=V:
            continue
        w = tuple(c for c in labels if c>=0)
        denominator = prices(b,panels,w,[1])[1]
        if denominator:
            cases += 1
            value = F(prices(a,panels,w,[1])[1],denominator)
            actual[panels] = max(actual[panels],value)
    for panels,maximum in actual.items():
        @lru_cache(None)
        def packed(d):
            best = 0
            for e in panels:
                if len(e)==2 and all(d[i] for i in e):
                    rest = tuple(d[i]-(i in e) for i in range(3))
                    best = max(best,1+packed(rest))
            return best
        candidate = F(0)
        for S in subsets(V):
            if not S:
                continue
            free = set().union(*(e for e in panels if e.isdisjoint(S)))
            demand = tuple(z if i not in free else 0 for i,z in enumerate(b))
            num = max((sum(a[i] for i in S)+1)//2,max(a[i] for i in S))
            candidate = max(candidate,F(num,sum(demand)-packed(demand)))
        assert candidate==maximum
    print("unequal profiles, price cases",cases,"catalogues",len(actual))


def coalitions():
    """Obtain each coalition cost directly and check primal and dual charges."""
    cycle = tuple(frozenset((i,(i+1)%7)) for i in range(7))
    diamond = tuple(frozenset(e) for e in combinations(range(4),2) if e!=(0,1))
    triangle = tuple(map(frozenset,combinations(range(3),2)))
    examples = [
        (cycle, (1,)*7, [F(1,2)]*7, {e:F(1,2) for e in cycle}),
        (diamond, (1,1,2,3), [F(2,3)]*3+[F(5,3)],
         {frozenset(e):F(1,3) for e in combinations(range(4),3)}),
        (triangle, (3,2,2), [2,1,1], {frozenset(range(3)):1}),
    ]
    for panels,b,z,dual in examples:
        V=frozenset(range(len(b)))
        assert parameter(b,panels)==(7,V)
        assert all(sum(w for s,w in dual.items() if i in s)==1 for i in V)
        total=0
        for S in subsets(V):
            if not S:
                continue
            demand=tuple(d if i in S else 0 for i,d in enumerate(b))
            value=prices(demand,panels,[1]*len(panels),[1])[1]
            assert sum(z[i] for i in S)<=value
            total += dual.get(S,0)*value
            if S==V:
                assert value==4
        assert total==sum(z)
        print("feasible charges and matching dual, demand",b,"fraction",F(total,4))


def four_vertices():
    # A direct sandwich: construct a feasible fractional dual by testing
    # half-integral vertex charges, and compare a minimum integral cover.
    E = list(map(frozenset,combinations(range(4),2)))
    candidates = sorted(product(range(5),repeat=4),key=sum,reverse=True)
    tested=0
    for w in product(range(3),repeat=len(E)):
        value = prices((1,1,1,1),E,w,[1])[1]
        dual = next(sum(x) for x in candidates
                    if all(sum(x[i] for i in e)<=2*c for e,c in zip(E,w)))
        assert dual==2*value
        tested+=1
    print("complete graph on four vertices, paired primal and dual",tested)


def examples():
    triangle = tuple(map(frozenset,combinations(range(3),2)))
    for b,beta in [((1,1,1),3),((2,2,1),5),((4,1,1),None)]:
        assert parameter(b,triangle)[0]==beta
        c=prices(b,triangle,(1,1,1),range(1,8))
        print("triangle",b,"parameter",beta,"costs",list(c.values()))
    # The shortest cycle has length three. The triangle has a forced leaf.
    graph = triangle + tuple(map(frozenset,[(2,3),(2,4),(4,5),(5,6),(6,7),(7,8),(8,4)]))
    assert compare((1,)*9,graph,(1,2,3))==5
    # Some positive-price witnesses can approach the supremum by a limit.
    E = tuple(map(frozenset,combinations(range(5),2)))
    for D in (1,10,100,1000):
        w = tuple(1 if e=={3,4} else D for e in E)
        c=prices((1,)*5,E,w,[1,2,3])
        assert c[1]==2*D+1 and c[2]==3*D+2
        print("K5 positive prices",D,"twice single / double",F(2*c[1],c[2]))


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    four_vertices()
    changes()
    coalitions()
    examples()
    small()
