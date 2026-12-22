"""Exact check, standard library only (no SAT, no floats, none of the search code).
Claim: G (9 vertices) and H (22 vertices) are not word-representable, G x H (tensor product, 198 vertices) is.
Same for the triangle-free G14 (14 vertices) with the same H (product: 308 vertices).
Uses one published theorem: word-representable <=> has a semi-transitive orientation (Halldorsson-Kitaev-Pyatkin 2016, Thm 3).
The positive half is ALSO checked straight from the definition, by building a word and testing every pair of letters."""
import json, os, sys
from itertools import combinations
HERE = os.path.dirname(os.path.abspath(__file__))
cert = json.load(open(os.path.join(HERE, "certificate.json")))
def need(c, msg):
    print(("ok   " if c else "FAIL ") + msg, flush=True)
    if not c: sys.exit(1)
def adj(n, E):
    A = [set() for _ in range(n)]
    for a, b in E:
        assert a != b and b not in A[a]; A[a].add(b); A[b].add(a)
    return A
def topo(n, out):
    ind = [0]*n
    for u in range(n):
        for v in out[u]: ind[v] += 1
    q = [v for v in range(n) if not ind[v]]
    for u in q:
        for v in sorted(out[u]):
            ind[v] -= 1
            if not ind[v]: q.append(v)
    return q if len(q) == n else None
def reach(n, out, order):
    R = [0]*n
    for u in reversed(order):
        for v in out[u]: R[u] |= R[v] | 1 << v
    return R
def semitransitive(n, out):
    """acyclic, and for each arc u->v everything on directed u-v paths is pairwise joined along the order"""
    order = topo(n, out)
    if order is None: return False
    R = reach(n, out, order); O = [sum(1 << v for v in out[u]) for u in range(n)]
    for u in range(n):
        for v in out[u]:
            mid = [w for w in range(n) if R[u] >> w & 1 and R[w] >> v & 1]
            for w in mid:
                if not (O[u] >> w & 1 and O[w] >> v & 1): return False
                for x in mid:
                    if R[w] >> x & 1 and not O[w] >> x & 1: return False
    return True
def oddgirth(A):
    best = None
    for s in range(len(A)):
        d = {(s, 0): 0}; q = [(s, 0)]
        for x, p in q:
            for y in A[x]:
                if (y, 1-p) not in d: d[y, 1-p] = d[x, p]+1; q.append((y, 1-p))
        if (s, 1) in d and (best is None or d[s, 1] < best): best = d[s, 1]
    return best
def genmyc(k, r):
    """r levels of k vertices (level 0 is the cycle C_k), then an apex joined to the last level"""
    f = lambda l, i: l*k + i % k
    E = [(f(0, i), f(0, i+1)) for i in range(k)]
    E += [(f(l, i), f(l-1, i+s)) for l in range(1, r) for i in range(k) for s in (1, -1)]
    return r*k+1, E + [(f(r-1, i), r*k) for i in range(k)]

# ---- G is not word-representable: all 2^18 orientations
n, arcs = 9, [tuple(a) for a in cert["G_arcs"]]
AG = adj(n, arcs); m = len(arcs)
need(m == 18, "G has 9 vertices, 18 edges")
# controls for the exhaustive test: W5 is the smallest non-word-representable graph; K4 and C5 are word-representable
def exists(n, E):
    for mask in range(1 << (len(E)-1)):            # reversing all arcs preserves the property
        out = [[] for _ in range(n)]
        for i, (a, b) in enumerate(E):
            if mask >> i & 1: out[b].append(a)
            else: out[a].append(b)
        if semitransitive(n, out): return True
    return False
C5 = [(i, (i+1) % 5) for i in range(5)]
need(not exists(6, C5+[(i, 5) for i in range(5)]) and exists(5, C5) and exists(4, list(combinations(range(4), 2))), "controls: W5 no, C5 yes, K4 yes")
need(not exists(n, arcs), "G: none of the 2^18 orientations is semi-transitive")

# ---- the given orientation of G: which directed paths run alongside an arc
out = [[] for _ in range(n)]
for a, b in arcs: out[a].append(b)
need(topo(n, out) is not None, "given orientation of G is acyclic")
Ls = []
def walk(u, t, L):
    for w in out[u]:
        if w == t: Ls.append(L+1)
        else: walk(w, t, L+1)
for a, b in arcs: walk(a, b, 0)
long = sorted(x for x in Ls if x > 1)
need(set(long) == {2, 4}, "paths parallel to an arc of G have length 2 or 4 only: %s" % long)

# ---- H is not word-representable: twice an odd cycle is an integer combination of 4-cycles
def torsion(k, r, coef):
    N, E = genmyc(k, r); A = adj(N, E)
    if any(A[a] & A[b] for a, b in E): return False      # triangle-free
    tot = {}
    def add(cyc, c):
        for x, y in zip(cyc, cyc[1:]+cyc[:1]):
            assert y in A[x]; s = 1 if x < y else -1; e = (min(x, y), max(x, y)); tot[e] = tot.get(e, 0)+s*c
    for cyc, c in coef:
        assert len(set(cyc)) == 4 and isinstance(c, int); add(list(cyc), c)
    add(list(range(k)), -2)
    return all(v == 0 for v in tot.values()) and k % 2 == 1
nH, EH = genmyc(7, 3); AH = adj(nH, EH)
need(sorted(map(sorted, EH)) == sorted(map(sorted, cert["H_edges"])) and nH == 22, "H is the 3-level generalized Mycielskian of C7: 22 vertices, %d edges" % len(EH))
need(torsion(7, 3, cert["H_4cycles"]), "H: triangle-free, and 2*C7 = integer sum of 4-cycles, so no shortcut-free acyclic orientation")
need(oddgirth(AH) == 7, "odd girth of H is 7")

# ---- second, unrelated test of non-representability for triangle-free graphs: every cycle needs >=2 arcs each way
def shortcutfree_exists(N, E, maxlen=6):
    """backtracking over edge directions, using cycles of length <= maxlen only (a necessary condition, so False is a proof)"""
    A = adj(N, E); ix = {}
    for k, (a, b) in enumerate(E): ix[a, b] = (k, 1); ix[b, a] = (k, -1)
    cyc = set()
    def ext(p):
        for w in A[p[-1]]:
            if w == p[0] and len(p) > 3 and p[1] < p[-1]: cyc.add(tuple(p))
            elif w > p[0] and w not in p and len(p) < maxlen: ext(p+[w])
    for v in range(N): ext([v])
    C = [[ix[c[t], c[(t+1) % len(c)]] for t in range(len(c))] for c in cyc]
    at = [[] for _ in E]
    for q, c in enumerate(C):
        for e, sg in c: at[e].append((q, sg))
    val = [0]*len(E); cnt = [[0, 0] for _ in C]
    def assign(e, d, trail):
        todo = [(e, d)]
        while todo:
            e, d = todo.pop()
            if val[e]:
                if val[e] != d: return False
                continue
            val[e] = d; trail.append(e)
            for q, sg in at[e]: cnt[q][sg*d < 0] += 1
            for q, sg in at[e]:
                k = len(C[q])
                for side in (0, 1):
                    if cnt[q][side] > k-2: return False
                    if cnt[q][side] == k-2:        # everything else must go the other way
                        todo += [(f, s2 if side else -s2) for f, s2 in C[q] if not val[f]]
        return True
    def undo(trail):
        for e in trail:
            for q, sg in at[e]: cnt[q][sg*val[e] < 0] -= 1
            val[e] = 0
    def go():
        free = [e for e in range(len(E)) if not val[e]]
        if not free: return True
        e = max(free, key=lambda f: sum(sum(cnt[q]) for q, _ in at[f]))
        for d in (1, -1):
            tr = []
            if assign(e, d, tr) and go(): return True
            undo(tr)
        return False
    tr = []
    return assign(0, 1, tr) and go()               # first edge fixed: reversing everything preserves the property
trifree = lambda N, E: not any(set(adj(N, E)[a]) & adj(N, E)[b] for a, b in E)
grotzsch = genmyc(5, 2)
petersen = [(i, (i+1) % 5) for i in range(5)]+[(i, i+5) for i in range(5)]+[(5+i, 5+(i+2) % 5) for i in range(5)]
need(not shortcutfree_exists(*grotzsch) and shortcutfree_exists(10, petersen, 9), "controls: Grotzsch graph no, Petersen graph yes")
need(not shortcutfree_exists(nH, EH), "H again, by backtracking instead of the 4-cycle identity: no shortcut-free acyclic orientation")
arcs14 = [tuple(a) for a in cert["G14_arcs"]]
need(len(arcs14) == 28 and trifree(14, arcs14), "G14 has 14 vertices, 28 edges, no triangle")
need(not shortcutfree_exists(14, arcs14), "G14: no shortcut-free acyclic orientation, so not word-representable and not a cover graph")

# ---- the products
def product_check(name, n, arcs, lens):
    out = [[] for _ in range(n)]; AG = adj(n, arcs); Ls.clear()
    for a, b in arcs: out[a].append(b)
    need(topo(n, out) is not None, name+": given orientation is acyclic")
    def walk(u, t, L):
        for w in out[u]:
            if w == t: Ls.append(L+1)
            else: walk(w, t, L+1)
    for a, b in arcs: walk(a, b, 0)
    long = sorted(x for x in Ls if x > 1)
    need(set(long) == lens, name+": paths alongside an arc have lengths %s" % long)
    P = n*nH; pid = lambda g, h: g*nH+h
    po = [set() for _ in range(P)]
    for a, b in arcs:
        for x in range(nH):
            for y in AH[x]: po[pid(a, x)].add(pid(b, y))
    AP = [set() for _ in range(P)]
    for g in range(n):
        for x in range(nH): AP[pid(g, x)] = {pid(g2, y) for g2 in AG[g] for y in AH[x]}
    pi = [set() for _ in range(P)]
    for u in range(P):
        for w in po[u]: pi[w].add(u)
    need(all(AP[u] == po[u] | pi[u] for u in range(P)), name+" x H: orientation covers exactly the product's edges (%d vertices, %d edges)" % (P, sum(map(len, AP))//2))
    order = topo(P, po); need(order is not None, name+" x H: acyclic"); R = reach(P, po, order)
    need(not any(R[w] >> v & 1 for u in range(P) for w in po[u] for v in po[u]), name+" x H: no path of length >= 2 alongside any arc (so it is a cover graph)")
    word = []
    for v in range(P):
        I = pi[v]; Ou = po[v]
        An = {u for u in range(P) if R[u] >> v & 1} - I; B = {u for u in range(P) if R[v] >> u & 1} - Ou
        T = set(range(P)) - I - Ou - An - B - {v}
        s = lambda S: [u for u in order if u in S]
        word += s(An)+s(I)+s(T)+s(An)+[v]+s(Ou)+s(I)+[v]+s(B)+s(T)+s(Ou)+s(B)
    pos = [[] for _ in range(P)]
    for i, c in enumerate(word): pos[c].append(i)
    def alternate(x, y):
        a, b = pos[x], pos[y]
        if a[0] > b[0]: a, b = b, a
        return 0 <= len(a)-len(b) <= 1 and all(p < q for p, q in zip(a, b)) and all(q < p for q, p in zip(b, a[1:]))
    need(all(pos), name+" x H: word of length %d uses every vertex" % len(word))
    need(all(alternate(x, y) == (y in AP[x]) for x in range(P) for y in range(x)), name+" x H: letters alternate exactly when adjacent, all %d pairs" % (P*(P-1)//2))
    return P, po, word
P, po, word = product_check("G", 9, arcs, {2, 4})
product_check("G14", 14, arcs14, {4})
print("ALL CHECKS PASSED")
