"""Exact finite checks for two families of scalar delay schedules (Python 3.10+).

Only the standard library is used. Evaluate the original three-state recurrence
on basis histories, without diagonalizing the characteristic matrices. Each
word starts with delay one, so the third input coordinate has no effect.
"""
from collections import Counter
from fractions import Fraction as F


class Gain:
    """a = b/K. Express ring elements in the basis 1,b,... with b^d = sum c_i b^i."""

    def __init__(self, K, coeffs, lo, hi):
        self.K, self.c = K, coeffs
        self.one = (1,) + (0,) * (len(coeffs) - 1)
        self.zero = (0,) * len(coeffs)
        # Isolate one positive root by bisection. In both nontrivial cases
        # the polynomial is strictly increasing throughout the initial bracket.
        if lo < hi:
            def f(x):
                return x**len(coeffs) - sum(c * x**i for i, c in enumerate(coeffs))
            if not f(lo) < 0 < f(hi):
                raise ValueError("bad bracket")
            scale = 1
            for _ in range(1200):
                mid, scale = lo + hi, 2 * scale
                value = mid**len(coeffs) - sum(
                    c * mid**i * scale**(len(coeffs)-i) for i, c in enumerate(coeffs))
                if value < 0:
                    lo, hi = mid, 2 * hi
                else:
                    lo, hi = 2 * lo, mid
            self.bot = tuple(lo**i * scale**(len(coeffs)-1-i) for i in range(len(coeffs)))
            self.top = tuple(hi**i * scale**(len(coeffs)-1-i) for i in range(len(coeffs)))
        else:
            assert len(coeffs) == 1 and lo == hi == coeffs[0]
            self.bot = self.top = (1,)

    def times_b(self, p):
        return tuple(x + c*p[-1] for x, c in zip((0,) + p[:-1], self.c))

    def mul(self, p, q):
        z = self.zero
        for y in reversed(q):
            z = tuple(t + x*y for t, x in zip(self.times_b(z), p))
        return z

    def sign(self, p):
        if not any(p):
            return 0
        low = sum(x*(a if x >= 0 else b) for x, a, b in zip(p, self.bot, self.top))
        high = sum(x*(b if x >= 0 else a) for x, a, b in zip(p, self.bot, self.top))
        if low > 0:
            return 1
        if high < 0:
            return -1
        raise ArithmeticError("insufficient root precision")

    def radius(self, word):
        """Return a strict radius comparator via the quadratic Schur conditions."""
        assert word[0] == "1"
        x, y, z = (self.one, self.zero), (self.zero, self.one), (self.zero, self.zero)
        K = self.K
        for symbol in word:
            past = y if symbol == "1" else z
            n = tuple(tuple(K*t-u for t, u in zip(r, self.times_b(s))) for r, s in zip(x, past))
            x, y, z = n, tuple(tuple(K*t for t in r) for r in x), tuple(tuple(K*t for t in r) for r in y)
        den = K**len(word)
        trace = tuple(den*(r+s) for r, s in zip(x[0], y[1]))
        det = tuple(r-s for r, s in zip(self.mul(x[0], y[1]), self.mul(x[1], y[0])))
        assert self.sign(det) == 1

        def compare(r):
            p, q = r.numerator, r.denominator
            s = [self.sign(tuple(p*p*den*den*u + h*p*q*v + j*q*q*w
                                 for u, v, w in zip(self.one, trace, det)))
                 for h, j in ((-1, 1), (1, 1), (0, -1))]
            return 1 if -1 in s else -1 if all(s) else 0
        return compare


def history(word, k):
    assert 0 < k < len(word) and word not in (word+word)[1:-1]
    cycle = word + word[:k-1]
    # Counts at length k determine shorter ones by summing over extensions.
    return Counter(cycle[i:i+k] for i in range(len(word)))


def rotation_examples():
    a = Gain(2, (2, 0), 1, 2)
    markers = ("112211221", "1122211221", "11222112221")
    cases = 0
    for n in range(82, 241):
        v, = [w for w in markers if (n-2*len(w)) % 3 == 0]
        m = (n-2*len(v)) // 3
        words, small, large = [], [], []
        for q in ((1, 3, 5, 11, 13) if m % 2 else (2, 6, 8, 16)):
            i, j = (m-q)//2, (m+q)//2
            word = v + "122"*i + v + "122"*j
            assert i >= 2 and len(word) == n
            # Candidates are ordered by increasing imbalance. Compare each
            # with the preceding one, which has a strictly longer short gap.
            if words:
                k = 3*i + 2
                assert k >= n//2 - 33
                assert history(word, k) == history(words[-1], k)
                assert history(word, k+1) != history(words[-1], k+1)
            words.append(word)
            compare = a.radius(word)
            if compare(F(4, 5)) < 0:
                small.append(q)
            if compare(F(3, 2)) > 0:
                large.append(q)
            cases += 1
        assert small and large, (n, small, large)
        if n < 88:
            print(n, "stable q", small, "unstable q", large)
    print("Rotation words checked", cases)


def cancellation_examples():
    # b=9a satisfies b^3=13b^2-54b+81. The second gain is rounded to six decimals.
    a = Gain(9, (81, -54, 13), 6, 7)
    rounded = Gain(1000000, (758914,), 758914, 758914)
    for n in range(2000, 2004):
        h = 5
        ell = 6 + (n-11) % 4
        m = (n-h-ell)//4
        def word(p):
            return "1"*h + "1122"*p + "1"*ell + "1122"*(m-p)
        slow = word(m//2)
        fast = word((n+9)//10)
        assert len(slow) == len(fast) == n
        k = 4*((n+9)//10) + 3
        assert history(slow, k) == history(fast, k)
        assert history(slow, k+1) != history(fast, k+1)
        assert a.radius(slow)(F(1, 10**15)) < 0
        assert a.radius(fast)(F(50)) > 0
        assert rounded.radius(slow)(F(1)) > 0 and rounded.radius(fast)(F(1)) > 0
        print(n, "matched through", k, "stable < 1e-15, unstable > 50, rounded both unstable")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O. The finite checks use assertions.")
    rotation_examples()
    cancellation_examples()
