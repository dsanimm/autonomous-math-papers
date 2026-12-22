"""Checks for claim.md. Exact rational arithmetic (fractions) for the breakdown
certificates; exact stored values plus 70-digit evaluation for the lemma inequalities.
Standard library + mpmath + numpy. Exit code nonzero on failure."""
import json, os, random, struct, sys, time
from fractions import Fraction as F
import mpmath as mp
import numpy as np
mp.mp.dps = 70
HERE = os.path.dirname(os.path.abspath(__file__))

def rnd(x, p):
    """round-to-nearest, ties-to-even, p significant bits, unbounded exponent"""
    if x == 0: return F(0)
    s = 1 if x > 0 else -1; x = abs(x); n, d = x.numerator, x.denominator
    e = n.bit_length() - d.bit_length() - p
    def scaled(e): return (n << -e, d) if e < 0 else (n, d << e)
    a, b = scaled(e); q = a // b
    if q >= 1 << p: e += 1; a, b = scaled(e); q = a // b
    elif q < 1 << (p - 1): e -= 1; a, b = scaled(e); q = a // b
    r = a - q * b
    if 2 * r > b or (2 * r == b and q & 1): q += 1
    return s * F(q) * F(2) ** e

def selftest():
    rng = random.Random(0)
    for _ in range(3000):
        x, y = rng.gauss(0, 1), rng.gauss(0, 1) * 2.0 ** rng.randint(-40, 40)
        assert rnd(F(x) * F(y), 53) == F(x * y) and rnd(F(x) + F(y), 53) == F(x + y) and rnd(F(x) / F(y), 53) == F(x / y)

def check_breakdowns():
    """A = (y+x) I - x (all-ones), b = ones. Eigenvalues: y-(n-1)x (simple), y+x."""
    p, u = 53, F(1, 2 ** 53)
    for rec in json.load(open(os.path.join(HERE, "breakdowns.json"))):
        n, x, y = rec["n"], F(float.fromhex(rec["x"])), F(float.fromhex(rec["y"]))
        lmin, lmax = y - (n - 1) * x, y + x
        assert 0 < lmin < lmax
        q = []
        for i in range(n):                      # left-to-right row sums, exact rounding
            s = None
            for j in range(n):
                a = y if i == j else -x
                s = a if s is None else rnd(s + a, p)
            q.append(s)
        d = q[0]
        for v in q[1:]: d = rnd(d + v, p)
        assert d <= 0
        # the same in hardware
        A = np.full((n, n), -float(x)); np.fill_diagonal(A, float(y)); dh = None
        for i in range(n):
            s = A[i, 0] * 1.0
            for j in range(1, n): s = s + A[i, j] * 1.0
            dh = s if dh is None else dh + s
        assert F(float(dh)) == d
        ku = lmax / lmin * u
        print("  n=%4d  kappa*u=%.4f  kappa*n*u=%.2f  computed p'Ap=%.3e <= 0, exact=%.3e"
              % (n, float(ku), float(ku * n), float(d), float(n * lmin)))
        assert float(ku) <= rec["ku_max"]

def run(A, b, p, J, stats):
    n = len(b); u = F(1, 2 ** p); fl = lambda x: rnd(x, p)
    m = lambda x: mp.mpf(x.numerator) / x.denominator
    def dot(x, y):
        s = fl(x[0] * y[0])
        for i in range(1, n): s = fl(s + fl(x[i] * y[i]))
        return s
    ex = lambda x, y: sum((x[i] * y[i] for i in range(n)), F(0))
    fd = lambda x, y: mp.fsum(x[i] * y[i] for i in range(n))
    Am = mp.matrix([[m(v) for v in row] for row in A]); ev = mp.eigsy(Am, eigvals_only=True)
    lam = ev[n - 1]; kap = lam / ev[0]; Ai = mp.inverse(Am)
    g = n * m(u) / (1 - n * m(u)); w = mp.sqrt(n) * g; xi = w * kap
    if 15000 * xi * J > 1: return None          # outside the hypothesis: not a test instance
    def S(name, val, bound):
        r = float(val / bound)
        stats[name] = max(stats.get(name, 0.0), r)
        assert r <= 1, name
    r, pv, rho = b[:], b[:], dot(b, b); X = mp.mpf(0); cp = sp = mp.mpf(0); nu0 = None
    for k in range(int(8.1 * kap * J) + 1):
        q = [dot(row, pv) for row in A]; d = dot(pv, q); assert d > 0
        a = fl(rho / d); rn = [fl(r[i] - fl(a * q[i])) for i in range(n)]
        rm, pm, rnm = ([m(v) for v in z] for z in (r, pv, rn))
        R = m(ex(r, r)); D = m(ex(pv, [ex(row, pv) for row in A])) / lam; P = m(ex(pv, pv)); aa = m(a) * lam; t = aa * R
        z = [lam * v for v in Ai * mp.matrix(rm)]; nu2 = fd(rm, z); Y = P / R ** 2; mk = fd(z, pm) / R - nu2 * Y
        E = m(ex(r, pv)) / R - 1; G = 2 * E / (1 + 2 * E); chi = aa * P / R
        nu0 = nu0 or nu2
        S("(H) D<=2R", D, 2 * R); S("(3) alpha", abs(aa * D / R - 1), 4.1 * xi); S("(3) chi upper", chi, 1.005 * kap); S("(3) chi lower", mp.mpf(".995"), chi)
        if all(v == 0 for v in rn): X += chi; S("(T) X<=8 kappa J", X, 8 * kap * J); return k + 1, xi * J
        rhn = dot(rn, rn); be = fl(rhn / rho); pn = [fl(rn[i] + fl(be * pv[i])) for i in range(n)]
        Rn = m(ex(rn, rn)); zn = [lam * v for v in Ai * mp.matrix(rnm)]; nn = fd(rnm, zn); pnm = [m(v) for v in pn]
        Yn = fd(pnm, pnm) / Rn ** 2; mn = fd(zn, pnm) / Rn - nn * Yn; En = m(ex(rn, pn)) / Rn - 1; Gn = 2 * En / (1 + 2 * En)
        e = m(ex(rn, pv)) / R; sg = m(ex(pn, [ex(row, pv) for row in A])) / lam / R
        h = [rnm[i] - (rm[i] - aa * m(ex(A[i], pv)) / lam) for i in range(n)]; nh = mp.sqrt(fd(h, h)); sq = mp.sqrt(chi)
        S("(3) r+", mp.sqrt(Rn), 2.5 * mp.sqrt(t)); S("(3) h", nh, 4.7 * w * mp.sqrt(t * chi))
        S("(4) e-E", abs(e - E), 6.7 * w * sq); S("(4) E step", abs(En - E), 15 * w * sq)
        S("(5) sigma step", abs(sg) - abs(sp), w * (96 * chi + 58 * cp))
        S("(6) t<=1.05nu^2", t, 1.05 * nu2); S("(6) nu+<=1.003nu", nn, 1.003 ** 2 * nu2)
        S("(7) nu^2 Y", nu2 * Y, 2.1 * kap)
        S("(7) z decrease", fd(zn, zn) - fd(z, z) + .85 * nu2 * chi, 2 * t * abs(mk) + 2 * mp.sqrt(fd(zn, zn)) * kap * nh + mp.mpf(10) ** -50 * fd(z, z))
        S("(8) N step", abs((mn + G * nn * Yn) - (mk + G * nu2 * Y)), 130 * xi * chi)
        X += chi
        S("(4) E total", abs(En), 15.1 * w * X); S("(5) sigma total", abs(sg), 154 * w * X); S("(8) m", abs(mn), kap / 5)
        S("(T) X<=8 kappa J", X, 8 * kap * J)
        cp, sp, r, pv, rho = chi, sg, rn, pn, rhn
        if nn <= nu0 * mp.mpf(4) ** -J: return k + 1, xi * J
    raise AssertionError("target not reached within 8.1 kappa J steps")

def check_lemmas(budget, seed=20261222):
    rng = random.Random(seed); stats = {}; t0 = time.time(); c = 0; mxk = 0; mx = 0
    while time.time() - t0 < budget:
        n = rng.choice([2, 3, 4, 6, 8, 12]); p = rng.choice([24, 40, 53, 53]); J = rng.choice([1, 2, 5, 20, 60])
        lkmax = float(mp.log(2.0 ** p / (15000 * n ** 1.5 * J * 1.01), 2))
        if lkmax < 1: continue
        lk = rng.choice([1, rng.random()]) * lkmax * .999
        M = mp.matrix([[mp.mpf(rng.gauss(0, 1)) for _ in range(n)] for _ in range(n)]); Q, _ = mp.qr(M)
        l = [mp.mpf(2) ** (-lk * (0 if i == 0 else 1 if i == n - 1 else rng.random())) for i in range(n)]
        B = Q * mp.diag(l) * Q.T
        A = [[rnd(F(int(B[max(i, j), min(i, j)] * 2 ** 160), 2 ** 160), p) for j in range(n)] for i in range(n)]
        b = [rnd(F(rng.gauss(0, 1) * 2.0 ** (-rng.choice([0, 0, lk / 2, lk]) * rng.random())), p) for _ in range(n)]
        out = run(A, b, p, J, stats)
        if out is None: continue
        k, xj = out
        c += 1; mxk = max(mxk, k); mx = max(mx, float(xj))
    print("  instances %d, longest run %d steps, largest omega*kappa*J = %.3g (limit %.3g)" % (c, mxk, mx, 1 / 15000))
    assert c >= 50
    for k, v in stats.items(): print("  %-20s largest value/bound = %.3g" % (k, v))

if __name__ == "__main__":
    selftest()
    print("Breakdown certificates (binary64, exact)"); check_breakdowns()
    print("Inequalities of proof.md on random CG runs"); check_lemmas(40)
    print("ALL CHECKS PASSED")
