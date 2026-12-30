"""Finite checks for product masks. Only Python 3.10+ and the standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import gcd


S = (1, 2, 4, 7, 8, 14, 15, 16, 19, 23, 25, 27, 28, 29, 30)
P = (1, 2, 4, 5, 7, 8, 9, 10, 14, 16, 18, 19, 20, 25, 28)


def bitset(entries):
    return sum(1 << j for j in entries)


def distances(columns, transitive=False):
    # A sum of two bits is determined by OR and AND. A discrepancy in
    # either bit counts only once. With a transitive translation action
    # one member of the first pair can be fixed at column zero.
    outputs = [(a | b, a & b) for a, b in combinations(columns, 2)]
    best_o = best_s = max(columns).bit_length()
    end = len(columns)-1 if transitive else len(outputs)
    for i, (x, y) in enumerate(outputs[:end]):
        for u, v in outputs[i+1:]:
            z = x ^ u
            best_o = min(best_o, z.bit_count())
            best_s = min(best_s, (z | (y ^ v)).bit_count())
    return best_o, best_s


def bounds(w, d, o, s, L, r):
    # Doubled OR expression avoids rounding.
    return (min(2*L*o, d*(2*L-r), 4*w*max(0, L-2*r))//2,
            min(L*s, 2*w*(L-r), w*max(0, 4*L-10*r, 2*L-4*r)))


def families(start):
    # One representative per row and column permutation, five rows.
    for w in range(1, 5):
        columns = [bitset(c) for c in combinations(range(5), w)]
        for k in range(start, 5):
            seen = set()
            for cols in combinations(columns, k):
                key = min(tuple(sorted(tuple((c >> j) & 1 for c in perm)
                                       for j in range(5))) for perm in permutations(cols))
                if key not in seen:
                    seen.add(key)
                    yield cols


def small_products():
    samples = list(families(2))
    n = 0
    for a in samples:
        if len(a) < 3:
            continue
        w = a[0].bit_count()
        d = min((x ^ y).bit_count() for x, y in combinations(a, 2))
        o, s = distances(a)
        for b in samples:
            L = b[0].bit_count()
            r = max((x & y).bit_count() for x, y in combinations(b, 2))
            cols = [sum(x << (5*j) for j in range(5) if y >> j & 1) for x in a for y in b]
            actual = distances(cols)
            floor = bounds(w, d, o, s, L, r)
            assert all(x >= y for x, y in zip(actual, floor)), (a, b, actual, floor)
            n += 1
    print("Small product families checked", n)


def translated(B, v, n):
    return {(x+v) % n for x in B}


def small_cyclic():
    B = (0, 1, 3)
    for A, expected, scaled in ((S, (8, 8), (24, 24)), (P, (6, 16), (18, 30))):
        assert Counter((x-y) % 31 for x in A for y in A) == {0: 15, **dict.fromkeys(range(1, 31), 7)}
        assert distances([bitset(translated(A, i, 31)) for i in range(31)]) == expected
        cols = [bitset(31*y+x for x, y in product(translated(A, i, 31), translated(B, j, 7)))
                for i, j in product(range(31), range(7))]
        assert distances(cols, transitive=True) == scaled
        print("31 positions", expected, "217 positions", scaled)


def sharp_mask(t):
    """Sparse construction. All translates are indexed modulo 12M."""
    n, d = t.numerator, t.denominator
    if n == 0:
        return {0}, 12, 4, 9
    L, r = 12*d, 12*n
    whole = max(0, 2*r-L)
    L0, r0 = L-whole, r-whole
    s = min(r0, L0-2*r0)
    sheet = list(product(range(3), range(4)))
    bridge = [(x, y) for x, y in sheet if (x == 0) != (y == 0)]
    row = [(x, 0) for x in range(3)]
    col = [(0, y) for y in range(4)]
    layers = ([bridge]*(s//2) + [row]*((r0-s//2)//3) + [col]*((r0-s)//4)
              + [[(0, 0)]]*(L0-2*r0-s) + [sheet]*(whole//12))
    k = len(layers)
    offsets = [k*k*j+j*j for j in range(k)]
    M = 12*31*(1+2*offsets[-1]//(12*31)) + 1

    def embed(x, y, z):
        return z + M*((4*x+9*y-z) % 12)

    B = {embed(x, y, z) for z, layer in zip(offsets, layers) for x, y in layer}
    assert len(B) == L and gcd(31, 12*M) == 1
    return B, 12*M, embed(1, 0, 0), embed(0, 1, 0)


def examples():
    # Every nonzero overlap follows from the ordered differences of the marks.
    for t in map(F, ["0", "1/10", "1/4", "22/75", "3/10", "1/3",
                     "11/30", "2/5", "1/2", "3/5", "1"]):
        B, n, u, v = sharp_mask(t)
        L = len(B)
        r = max(Counter((i-j) % n for i in B for j in B if i != j).values(), default=0)
        assert F(r, L) == t
        labels = [translated(B, shift, n) for shift in (0, u, v, u+v)]
        assert len(labels[0] & labels[1]) == len(labels[0] & labels[2]) == r
        if 2*r <= L:
            assert len(labels[0] & labels[3]) == len(labels[1] & labels[2]) == min(r, L-2*r)
            assert all(not set.intersection(*three) for three in combinations(labels, 3))

        answers = []
        for A, base in ((S, ((1, 0, 2), (1, 2, 22))), (P, ((1, 0, 7), (1, 0, 2)))):
            # Compare actual product supports including multiplicities.
            def outcome(i, j):
                a = translated(A, i, 31)
                return {31*y+x for y in labels[j] for x in a}
            a, b, c, e = [outcome(0, j) for j in range(4)]
            f = outcome(1, 0)
            def diff(x, y, z, w):
                union = (x | y) ^ (z | w)
                return len(union), len(union | ((x & y) ^ (z & w)))

            candidates = [diff(a, e, b, c), diff(a, b, a, c), diff(a, b, f, b), diff(a, f, b, f)]
            for i, j, k in base:
                candidates.append(diff(a, outcome(i, 0), outcome(j, 0), outcome(k, 0)))
            upper = tuple(map(min, zip(*candidates)))
            lower = bounds(15, 16, *((8, 8) if A == S else (6, 16)), L, r)
            assert upper == lower, (A, t, upper, lower)
            answers.extend(str(F(x, L)) for x in upper)
        print("Overlap", t, "L", L, "r", r, "normalized S-OR, S-sum, P-OR, P-sum", *answers)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("The checks use assertions. Run without -O.")
    examples()
    small_products()
    small_cyclic()
