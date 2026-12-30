"""Exact matrix-power examples for peak times and the first disagreement.
Run with Python 3.10+ without -O. No dependencies or data files.
"""
from fractions import Fraction as F
from math import ceil, comb, isqrt, lcm


def energies(n, edges, stop):
    """Compute squared Frobenius norms of powers 0..stop over one denominator."""
    D = lcm(*(F(w).denominator for i, j, w in edges))
    rows = [[] for _ in range(n)]
    for start, end, weight in edges:
        rows[end].append((start, int(weight*D)))
    power = [[int(i == j) for j in range(n)] for i in range(n)]
    denom = 1
    out = [F(n)]
    for _ in range(stop):
        new = []
        for row in rows:
            accum = [0]*n
            for i, w in row:
                if w:
                    accum = [x + w*y for x, y in zip(accum, power[i])]
            new.append(accum)
        power = new
        denom *= D*D
        out.append(F(sum(x*x for row in power for x in row), denom))
    return out


def pair(n, edges, stop):
    # The only incoming edge to vertex one is the sign edge.
    flip = [(i, j, -a if j == 1 else a) for i, j, a in edges]
    assert [(i, j) for i, j, a in edges if j == 1] == [(0, 1)]
    assert all(j != 0 for i, j, a in edges)
    return energies(n, edges, stop), energies(n, flip, stop)


def first(a, b):
    return next(i for i, (x, y) in enumerate(zip(a, b)) if x != y)


def peak(energy):
    top = max(energy)
    assert energy.count(top) == 1
    return energy.index(top)


def parity(n, r, W):
    m = (n-4)//2
    mode = (m-1)*r*r/(1-r*r)
    assert r == 0 or mode.denominator != 1
    k = int(mode)
    P = F(1) if not r else comb(m+k-1, k) * r**(2*k)
    # Path 0 -> 1 -> 2 -> ... -> n-2 -> n-1. Each end has a shortcut.
    # With odd n, vertex 2 lies immediately before the paired core.
    edges = [(i, i+1, 1) for i in range(n-1)]
    edges.extend([(0, 2, 1), (n-3, n-1, 1)])
    edges.extend((j+1, j, r*r) for j in range(2+n%2, n-3, 2))
    weighted = [(i, j, a*F(W)**(j-i)) for i, j, a in edges]
    stop = ceil(4*n/(1-r))
    plus, minus = pair(n, weighted, stop)
    # The direct source-to-sink pulse occurs only at step one. Add its
    # energy separately to avoid carrying its denominator to every power.
    pulse = (3*P*W**(n-1)/2)**2
    plus[1] += pulse
    minus[1] += pulse
    pred = n-2+2*k
    assert first(plus, minus) == n-2
    assert (peak(plus), peak(minus)) == (pred, 1)
    assert plus[pred] > F(3, 2)*plus[1]
    assert minus[1] > F(3, 2)*minus[pred]
    print("Parity", n, "r", r, "first", n-2, "peaks", pred, 1, "through", stop)


def pulse_between(lo, hi):
    # Find a dyadic rational with square in an open interval.
    assert 0 < lo < hi
    D = 1
    while True:
        y = F(1 + isqrt((lo.numerator * D*D)//lo.denominator), D)
        if lo < y*y < hi:
            return y
        D *= 2


def coincidence(p, R, W):
    d, s, period = 4*p+6, 2*p-1, p*(p+1)
    H = ceil(s/(1-R))-1
    T = H if H < period else H//period*period
    r = 1 - s / ((T+min(T+1, s/(1-R)))/F(2))
    assert 0 < r <= R and T < s/(1-r) < T+1
    stop = ceil(4*d/(1-r))
    # Branches of lengths p and p+1 with exit edges to the sink.
    n = 2*p+4
    edges = [(0, 1, r), (1, 2, r), (0, 2+p, r)]
    for start, size, overhead in ((2, p, 3), (2+p, p+1, 2)):
        edges.extend((start+i, start+(i+1) % size, r) for i in range(size))
        edges.append((start+(T-overhead) % size, n-1, r))
    plus, minus = pair(n, edges, stop)
    expected = min(H, period)
    assert first(plus, minus) == expected
    for t in range(expected, stop+1):
        diff = 4*r**(2*t) if (t-expected) % period == 0 else 0
        assert plus[t] - minus[t] == diff
    # Direct sum. The squares of Frobenius norms add.
    block = [(i, i, r) for i in range(s+1)] + [(i, i+1, W) for i in range(s)]
    jordan = energies(s+1, block, stop)
    for E in (plus, minus):
        for t, value in enumerate(jordan):
            E[t] += value
        E[0] += 2
        assert peak(E) == T
    b = pulse_between(minus[T]-minus[1], plus[T]-plus[1])
    plus[1] += b*b
    minus[1] += b*b
    assert first(plus, minus) == expected
    assert (peak(plus), peak(minus)) == (T, 1)
    print("Coincidence", d, "R", R, "r", r, "first", expected,
          "peaks", T, 1, "pulse denominator bits", b.denominator.bit_length(),
          "through", stop)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("The checks use assertions. Run without -O.")
    for n in range(4, 15):
        parity(n, F(0), 8)
    for n, r in [(8, F(1, 2)), (11, F(3, 4)), (14, F(7, 8)), (17, F(9, 10))]:
        parity(n, r, 32)
    for p, R in [(4, F(1, 2)), (6, F(3, 4)), (4, F(9, 10))]:
        coincidence(p, R, 8)
