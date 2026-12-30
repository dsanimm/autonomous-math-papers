"""Finite certificates for gradient schedules under arbitrary slot erasures.

Run python -I -B -S verify.py. No files, packages or network required.
Floating point proposes a point for each box. A box closes only by
rational inequalities. Failure to certify raises, never counts as a win.
"""
from fractions import Fraction as Q
from math import prod

EPS = Q(1, 50000)
SCALE = 10**9


def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def radius(K):
    return (K - 1) / (K + 1)


def propose(lo, hi, r, K):
    """Heuristic only. Lower bounds are recomputed in certify()."""
    m = r + len(lo)
    rho = float(radius(K))
    left, right = tuple(map(float, lo)), tuple(map(float, hi))
    best, index = 0, 0
    for j in range(1, 100):
        x = j / 100
        if j <= 50:
            f = (1 - x)**r * prod(max(x, u - x) for u in left)
        else:
            f = x**r * prod(max(1 - x, x - u) for u in right)
        c = f**(1/m) - rho*x
        if c > best:
            best, index = c, j
    if best <= 1 / (float(K) + 1):
        return None
    z = (int(best * SCALE) - 1)
    a, b = 0, SCALE
    while b - a > 1:
        i = (a + b) // 2
        d = i / SCALE
        w = (1 + rho*d) / (z / SCALE)
        if (d + w)**r * prod(d + w*u for u in left) < 1:
            a = i
        else:
            b = i
    return Q(index, 100), Q(z, SCALE), Q(b+1, SCALE)


def certify(lo, hi, r, K0, K1):
    """Check a separating schedule for all shapes in the closed box."""
    m = r + len(lo)
    proposal = propose(lo, hi, r, K1)
    if proposal is None:
        return False
    x, c, d = proposal
    if not (0 < x < 1 and c > 0 and 0 < d < 1):
        return False
    # G(x) uses r extreme survivors. At most t-2 replacements are needed.
    if x <= Q(1, 2):
        G = (1 - x)**r * prod(max(x, u - x) for u in lo)
    else:
        G = x**r * prod(max(1-x, x - u) for u in hi)
    rho = radius(K1)
    if G <= (c + rho*x)**m:
        return False
    w = (1 + rho*d) / c
    if not 1 < d + w < K0 + 1:
        return False
    # At K the high step gives d+w and the low step gives d.
    if (d + w)**r * prod(d + w*u for u in lo) <= 1:
        return False
    # At 1 use the unfavorable shape corner for the lower bound.
    # The log of this product is concave in 1/K.
    for K in (K0, K1):
        B = 1 + (1-d)/K
        if B**r * prod(B - w*u/K for u in hi) <= 1:
            return False
    return True


def obstruction(n, m, K, binary=False):
    """All schedules, or all schedules using at most two distinct steps."""
    r, t = n-m, 2*m-n
    require(2 <= t <= r+2)
    K0, K1 = K-EPS, K+EPS
    nodes = leaves = depth = 0

    def cover(lo, hi, level=0):
        nonlocal nodes, leaves, depth
        nodes += 1
        depth = max(depth, level)
        if certify(lo, hi, r, K0, K1):
            leaves += 1
            return
        # Split an entire run of equal intervals. In a sorted list the
        # entries below the midpoint form an initial segment of this run.
        blocks = []
        i = 1
        while i < t-1:
            j = i+1
            while j < t-1 and (lo[i], hi[i]) == (lo[j], hi[j]):
                j += 1
            blocks.append(((j-i)*(hi[i]-lo[i]), -i, j))
            i = j
        if not blocks or level >= 48 or nodes > 100000:
            raise ArithmeticError(("unresolved box", K, n, m, lo, hi))
        _, neg_i, j = max(blocks)
        i = -neg_i
        require(lo[i] < hi[i])
        mid = (lo[i]+hi[i])/2
        for cut in range(i, j+1):
            cover(lo[:cut] + (mid,)*(j-cut) + lo[j:],
                  hi[:i] + (mid,)*(cut-i) + hi[cut:], level+1)

    zero, one = Q(0), Q(1)
    if binary:
        for j in range(1, t):
            fixed = (zero,)*j + (one,)*(t-j)
            cover(fixed, fixed)
    else:
        cover((zero,)*(t-1) + (one,), (zero,) + (one,)*(t-1))
    print("No gain", n, m, K, "two sizes" if binary else "unrestricted",
          "nodes", nodes, "leaves", leaves, "depth", depth, flush=True)


def two_sizes(n, m, p, H, L, K, limit=1):
    """p high steps. Only the extreme surviving multiplicities can win."""
    r = n - m
    require(0 < p-r <= p < m and 1/(K-EPS) <= L < H <= 1)
    cap = limit * radius(K-EPS)**m
    for i in (p-r, p):
        j = m - i
        require((1-H)**i * (1-L)**j < cap)
        require(((K+EPS)*H-1)**i * ((K+EPS)*L-1)**j < cap)
        require((H-L)**m * (i/(m*L))**i * (j/(m*H))**j < cap)


def three_sizes(m, p, q, steps, K, limit):
    """p high steps, one intermediate and q low. Check every subproduct."""
    H, J, L = steps
    require(1/(K-EPS) <= L < J < H <= 1 and p+q+1 > m)
    cap = limit * radius(K-EPS)**m
    count = 0
    for i in range(p+1):
        for j in (0, 1):
            k = m-i-j
            if not 0 <= k <= q:
                continue
            count += 1
            factors = [(s, h) for s, h in zip(steps, (i, j, k)) if h]
            for x in (1, K+EPS):
                require(prod(abs(1-s*x)**h for s, h in factors) < cap)
            roots = [1/s for s, h in factors]
            for a, b in zip(roots, roots[1:]):
                # Strictly decreasing log derivative between consecutive roots.
                for _ in range(30):
                    x = (a+b)/2
                    v = sum(h/(x-1/s) for s, h in factors)
                    if v > 0:
                        a = x
                    else:
                        b = x
                require(prod(max(abs(1-s*a), abs(1-s*b))**h for s, h in factors) < cap)
    print("Three sizes", p+q+1, m, K, "survivor profiles", count, "ratio below", limit)


def step(j):
    return Q(j, 10**6)


def tail():
    K = Q(8, 5)
    H, L = step(972174), step(649564)
    two_sizes(9, 6, 4, H, L, K)
    # Nearest integer to r/3. Interpolate in a/r for the finite cases.
    for r in range(12, 120):
        a = (r+1)//3
        x = Q(a, r)
        if x <= Q(1, 3):
            y, h, l = Q(4, 13), step(976316), step(651690)
        else:
            y, h, l = Q(5, 14), step(966880), step(648286)
        v = (3*x-1)/(3*y-1)
        require(0 <= v <= 1)
        two_sizes(3*r, 2*r, r+a, H+v*(h-H), L+v*(l-L), K)
    # At common steps the per-r products are log-affine in a/r.
    for a in (119, 121):
        two_sizes(1080, 720, 360+a, H, L, K)
    print("Two sizes certified at r=3, 12..119 and both endpoints for the infinite tail")


def main():
    A, B, C, D = Q(31, 20), Q(8, 5), Q(67, 40), Q(7, 4)
    three_sizes(20, 13, 16, tuple(map(step, (978541, 813461, 665333))), A, Q(97, 100))
    two_sizes(30, 21, 14, step(952557), step(648618), B, Q(32, 100))
    two_sizes(30, 20, 13, step(974088), step(624205), C, Q(96, 100))
    two_sizes(30, 21, 13, step(960317), step(601537), D, Q(30, 100))
    three_sizes(22, 14, 18, tuple(map(step, (980444, 819831, 647640))), B, Q(98, 100))
    tail()
    obstruction(30, 20, A, binary=True)
    obstruction(33, 22, B, binary=True)
    for r in (2, 4, 5, 7, 8, 10):
        obstruction(3*r, 2*r, B)
    for K, m in ((A, 19), (C, 19), (D, 20)):
        obstruction(30, m, K)
    print("All strict inequalities verified. Interval half-width", EPS)


if __name__ == "__main__":
    main()
