"""Re-checks the claims in claim.md / proof.md. Exact arithmetic where marked. Exit code 1 on any failure."""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "2")
import sys, math, itertools, random
from fractions import Fraction as Fr
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.special import dawsn
from scipy.stats import hypergeom, norm

bad = []
def check(name, ok, info=""):
    print(("ok   " if ok else "FAIL ") + name + ("  " + str(info) if info != "" else ""), flush=True)
    if not ok:
        bad.append(name)

sgn = lambda x: (x > 0) - (x < 0)

# ---------- Theorem 1(i): exact matching through order r, by full enumeration ----------
def sign_product(S, blocks, y):
    p = 1
    for B in blocks:
        p *= sgn(sum(((a in S) - (b in S)) * (y[a] - y[b]) for a, b in B))
    return p

def incl(dens, subsets, N, k):
    c = {I: 0 for I in itertools.combinations(range(N), k)}
    for S, w in zip(subsets, dens):
        if w:
            for I in itertools.combinations(S, k):
                c[I] += w
    return c

rng = random.Random(1)
cases = [(r, 2*r + 2, r + 1) for r in range(1, 6)] + \
        [(1, 7, 3), (1, 8, 2), (2, 9, 4), (2, 10, 3), (2, 11, 7), (3, 11, 5), (3, 12, 4), (4, 11, 5), (4, 12, 7)]
allok = nontriv = higher = lawdiff = True
for r, N, n in cases:
    for kind in ("integers", "ties", "one large"):
        y = {"integers": [rng.randint(-50, 50) for _ in range(N)],
             "ties": [i % 2 for i in range(N)],
             "one large": [100] + [rng.randint(-3, 3) for _ in range(N - 1)]}[kind]
        o = sorted(range(N), key=lambda i: y[i])
        if N % 2:
            o.pop(N // 2)
        pairs = [(o[j], o[-1 - j]) for j in range(len(o) // 2)]
        blocks = [pairs[k::r + 1] for k in range(r + 1)]
        subs = list(itertools.combinations(range(N), n))
        dens = [1 + sign_product(set(S), blocks, y) for S in subs]
        allok &= sum(dens) == len(subs) and min(dens) >= 0
        for k in range(1, r + 1):
            allok &= set(incl(dens, subs, N, k).values()) == {comb(N - k, n - k)}
        if all(any(y[a] != y[b] for a, b in B) for B in blocks):
            nontriv &= any(d != 1 for d in dens)
            higher &= len(set(incl(dens, subs, N, r + 1).values())) > 1
check("sign-product design: inclusion counts equal SRSWOR for all orders <= r (exact)", allok, f"{3*len(cases)} cases")
check("the design differs from SRSWOR, first at order r+1", nontriv and higher)
triv = True                                   # min(n, N-n) <= r : must collapse to SRSWOR
for r, N, n in [(2, 8, 2), (3, 9, 3), (3, 10, 7), (4, 10, 4), (1, 6, 1)]:
    pairs = [(2*j, 2*j + 1) for j in range(N // 2)]
    y = [rng.randint(-9, 9) + 20*(i % 2) for i in range(N)]
    triv &= all(sign_product(set(S), [pairs[k::r+1] for k in range(r+1)], y) == 0 for S in itertools.combinations(range(N), n))
check("smallest sizes: min(n,N-n) <= r gives back SRSWOR (exact)", triv)

# ---------- Theorem 1(ii): limiting characteristic function ----------
D = lambda s: 2/math.sqrt(math.pi) * dawsn(np.asarray(s)/math.sqrt(2))
g_ = np.random.default_rng(5)
def simulate(y, n, r, reps):
    N = len(y); y = y - y.mean(); f = n/N
    y = y / math.sqrt(n*(N-n)/(N*(N-1))*(y**2).sum())
    o = np.argsort(y); a, b = o[:N//2], o[::-1][:N//2]; d = y[a] - y[b]
    blk = np.empty(N//2, int); load = np.zeros(r+1)      # greedy equal split of sum d^2
    for j in np.argsort(-d**2):
        k = load.argmin(); blk[j] = k; load[k] += d[j]**2
    v = f*(1-f)*load/2
    ts = np.array([0.8, 1.4, 2.0]); acc = []; base = []
    for _ in range(reps // 1000):
        U = g_.random((1000, N)); I = np.zeros((1000, N), bool)
        np.put_along_axis(I, np.argpartition(U, n, axis=1)[:, :n], True, 1)
        e = (I[:, a].astype(float) - I[:, b]) * d
        p = np.ones(1000)
        for k in range(r+1):
            p *= np.sign(np.round(e[:, blk == k].sum(1), 10))
        T = I @ y
        acc.append(p[:, None]*np.exp(1j*np.outer(T, ts))); base.append(np.exp(1j*np.outer(T, ts)))
    A = np.concatenate(acc); pred = (1j)**(r+1)*np.exp(-ts**2*(1-v.sum())/2)*np.prod([D(ts*math.sqrt(x)) for x in v], axis=0)
    return A.mean(0), pred, v.sum(), np.concatenate(base).mean(0), np.exp(-ts**2/2)
for lab, y, n, r in [("two-valued, n/N=1/2", np.repeat([0., 1.], 300), 300, 2),
                     ("exponential values, n/N=1/10", np.random.default_rng(1).exponential(size=600), 60, 2),
                     ("variance spread over many scales, n/N=1/2", (np.arange(600) + 8.)**-0.5, 300, 3)]:
    m, p, v, b0, n0 = simulate(y, n, r, 40000)
    check(f"limit formula vs simulation: {lab}, r={r}", np.abs(m-p).max() < 0.03 and np.abs(p).max() > 0.03,
          f"gap from normal cf, predicted {np.round(np.abs(p),3)} simulated {np.round(np.abs(m),3)}")

# ---------- Theorem 2: every inequality in the chain, by enumeration ----------
ok = True; worst = 0
for trial in range(40):
    N = rng.randint(4, 12); n = rng.randint(1, N//2)
    y = np.array([rng.choice([rng.gauss(0, 1), rng.gauss(0, 1)**5]) for _ in range(N)]); y -= y.mean()
    y /= math.sqrt(n*(N-n)/(N*(N-1))*(y**2).sum()); f = n/N
    ok &= f*(y**2).sum() <= 2 + 1e-9
    idx = np.array(list(itertools.combinations(range(N), n)))
    for K in (0.5, 1, 2, 4):
        U = np.abs(y) > K; yp = np.where(U, 0, y)
        ok &= U[idx].any(1).mean() <= 2/K**2 + 1e-12
        T = yp[idx].sum(1)
        for m in (2, 3, 8, 30):
            L = math.log(m); s = L/K
            lhs = (np.abs(T)**(2*m)).mean()/math.factorial(2*m); rhs = s**(-2*m)*math.exp(2*(m-1)/K**2)
            ok &= lhs <= rhs*(1 + 1e-9); worst = max(worst, lhs/rhs)
check("growing-order bound: truncation and moment inequalities", ok, f"max ratio {worst:.2e}")

# ---------- Theorem 3: two-valued populations ----------
def hyp(N, M, n):
    lo, hi = max(0, n-N+M), min(n, M)
    return lo, hi, [Fr(comb(M, h)*comb(N-M, n-h), comb(N, n)) for h in range(lo, hi+1)]
def solve(A, b):
    k = len(b); M_ = [r_[:] + [x] for r_, x in zip(A, b)]
    for i in range(k):
        p = next(j for j in range(i, k) if M_[j][i] != 0); M_[i], M_[p] = M_[p], M_[i]
        M_[i] = [x/M_[i][i] for x in M_[i]]
        for j in range(k):
            if j != i and M_[j][i] != 0:
                M_[j] = [x - M_[j][i]*z for x, z in zip(M_[j], M_[i])]
    return [r_[-1] for r_ in M_]
ff = lambda x, k: math.prod(x - i for i in range(k))
for r in (3, 4):
    N, M, n = 40, 20, 20; lo, hi, p = hyp(N, M, n); hs = np.arange(lo, hi+1); z = (hs-10)/5
    A = np.vander(z, r+1, increasing=True).T; pf = np.array([float(x) for x in p])
    sol = linprog(-(hs == 10).astype(float), A_eq=A, b_eq=A @ pf, method="highs-ds")
    supp = [int(h) for h, q in zip(hs, sol.x) if q > 1e-11]
    for h in hs:                              # complete to r+1 points if degenerate
        if len(supp) < r+1 and int(h) not in supp: supp.append(int(h))
    q = solve([[Fr(h)**k for h in supp] for k in range(r+1)], [sum(Fr(h)**k*x for h, x in zip(range(lo, hi+1), p)) for k in range(r+1)])
    good = min(q) >= 0 and all(sum(w*ff(h, a)*ff(n-h, b) for h, w in zip(supp, q))/(ff(M, a)*ff(N-M, b)) == Fr(ff(n, a+b), ff(N, a+b))
                               for a in range(r+1) for b in range(r+1-a))
    check(f"N=40, n=20, r={r}: few-point law of H, all inclusion probabilities exact", good,
          {h: round(float(w), 4) for h, w in sorted(zip(supp, q)) if w})
def K(m, x):
    h0, h1 = np.ones_like(x), x.copy(); s = h0**2 + (h1**2 if m >= 1 else 0)
    for k in range(1, m):
        h0, h1 = h1, (x*h1 - math.sqrt(k)*h0)/math.sqrt(k+1); s = s + h1**2
    return s
kap = lambda q: (2*q+1)*comb(2*q, q)/4**q
x = np.linspace(0, 12, 4001); ok = True
for m in range(1, 41):
    k_ = K(m, x); ok &= abs(k_[0] - kap(m//2)) < 1e-9*k_[0] and (np.diff(k_) >= -1e-9*k_[1:]).all()
    if m % 2 == 0:
        t, w = np.polynomial.hermite_e.hermegauss(m+1); ok &= abs(w[m//2]/w.sum() - 1/kap(m//2)) < 1e-10
check("K_m(x,x) minimal at 0 with closed form; quadrature atom at 0 equals 1/K_m(0,0)", ok)
for r in (4, 8):                              # largest possible atom at the mean, N = 10000
    N, M, n = 10000, 5000, 5000; sd = hypergeom(N, M, n).std(); hs = np.arange(2500 - int(9*sd), 2501 + int(9*sd)); z = (hs-2500)/sd
    pf = hypergeom(N, M, n).pmf(hs); H = np.polynomial.hermite_e.hermevander(z, r)/np.sqrt([math.factorial(k) for k in range(r+1)])
    sol = linprog(-(hs == 2500).astype(float), A_eq=H.T, b_eq=H.T @ pf, method="highs-ds")
    check(f"largest atom at the mean, r={r}, N=10000, near limit 1/kappa", sol.status == 0 and abs(-sol.fun - 1/kap(r//4)) < 0.02, f"{-sol.fun:.4f} vs {1/kap(r//4):.4f}")
print("asymptotic check: sqrt(r/pi)/kappa at r=4000:", round(math.sqrt(4000/math.pi)/math.exp(math.lgamma(2001) - 2*math.lgamma(1001) - 2000*math.log(2))/2001, 4))
print("FAILED: " + "; ".join(bad) if bad else "ALL CHECKS PASSED")
sys.exit(1 if bad else 0)
