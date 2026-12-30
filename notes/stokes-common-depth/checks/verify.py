"""Checks for proof.md / claim.md. Exits nonzero on failure. Under a minute, one thread."""
import sys, time
from fractions import Fraction as Fr
from math import factorial
import mpmath as mp
from mpmath import iv
import stokes_beta as S
T0 = time.time(); bad = []
def check(name, ok, info=''):
    print(('ok   ' if ok else 'FAIL ')+name, info, f'[{time.time()-T0:.0f}s]', flush=True)
    if not ok: bad.append(name)

# 1. exact: first-order part of alpha = A/q, straight from the definitions, in the variable tau
def exact_alpha(N):
    """series in z with coefficients u+delta*v (exact rationals); returns [tau^k] alpha to first order"""
    add = lambda a, b: [(x[0]+y[0], x[1]+y[1]) for x, y in zip(a, b)]
    m = lambda x, y: (x[0]*y[0], x[0]*y[1]+x[1]*y[0])
    def mul(a, b):
        r = [(Fr(0), Fr(0))]*(N+1)
        for i, x in enumerate(a):
            if x[0] or x[1]:
                for j in range(N+1-i):
                    t = m(x, b[j]); r[i+j] = (r[i+j][0]+t[0], r[i+j][1]+t[1])
        return r
    dinv = lambda x: (1/x[0], -x[1]/x[0]**2)
    def inv(a):
        i0 = dinv(a[0]); r = [i0]
        for k in range(1, N+1):
            s = (Fr(0), Fr(0))
            for i in range(1, k+1):
                t = m(a[i], r[k-i]); s = (s[0]+t[0], s[1]+t[1])
            t = m(s, i0); r.append((-t[0], -t[1]))
        return r
    sc = lambda c, a: [m(c, x) for x in a]
    D = lambda a: [(k*x[0], k*x[1]) for k, x in enumerate(a)]
    one = [(Fr(1), Fr(0))]+[(Fr(0), Fr(0))]*N
    c2 = (Fr(1), Fr(-2)); ic2 = (Fr(1), Fr(2))        # c^2 = tanh h = 1-2 delta
    K = [(Fr(0), Fr(0)), (Fr(1), Fr(2))]+[(Fr(k), Fr(0)) for k in range(2, N+1)]
    y = [(Fr(0), Fr(0))]*(N+1); y[1] = (Fr(1, 2), Fr(0))
    KK = lambda y: [m(K[k], y[k]) for k in range(N+1)]
    for k in range(2, N+1):                             # (c^2-2y)((1+Ky)^2-(theta y)^2) = c^2
        X = add(one, KK(y)); Y = D(y)
        n1 = mul(X, X); n2 = mul(Y, Y)
        J = [(a[0]-b[0], a[1]-b[1]) for a, b in zip(n1, n2)]
        W = sc((Fr(-2), Fr(0)), y); W[0] = c2
        r = (Fr(0), Fr(0))
        for i in range(k+1):
            t = m(W[i], J[k-i]); r = (r[0]+t[0], r[1]+t[1])
        L = m(c2, K[k]); L = dinv((2*L[0]-2, 2*L[1])); t = m(r, L); y[k] = (-t[0], -t[1])
    q = add(one, sc((Fr(-2)*ic2[0], Fr(-2)*ic2[1]), y))
    s = mul(q, D(mul(q, D(y)))); A = mul(add(one, sc((-c2[0], -c2[1]), s)), inv(add(one, KK(y))))
    al = mul(A, inv(q))
    iq = inv(q); g = [(Fr(0), Fr(0))]+[(x[0]/k, x[1]/k) for k, x in enumerate(iq) if k]  # log(tau/z)
    e = [(Fr(1), Fr(0))]
    for k in range(1, N+1):
        r = (Fr(0), Fr(0))
        for i in range(1, k+1):
            t = m(g[i], e[k-i]); r = (r[0]+i*t[0], r[1]+i*t[1])
        e.append((r[0]/k, r[1]/k))
    tau = [(Fr(0), Fr(0))]+e[:N]
    out = []; rem = al; pw = [one]
    for k in range(N): pw.append(mul(pw[-1], tau))
    for k in range(N+1):
        c = rem[k]; out.append(c); rem = [(a[0]-b[0], a[1]-b[1]) for a, b in zip(rem, sc(c, pw[k]))]
    return out
N = 14; al = exact_alpha(N)
check('alpha = 1 + delta*T(2-T)exp(-T), exact to order 14',
      al[0] == (1, 0) and all(al[k] == (0, Fr((-1)**(k-1)*(k+1), factorial(k-1))) for k in range(1, N+1)))

# 2. the implementation of (5.11)-(5.12) against published facts
mp.mp.dps = 40
for h in (0.7, 2):
    a, P = S.top_coeffs(2, mp.mpf(h)); c = mp.sqrt(mp.tanh(h))
    e = [a[1]+c**2+c**-2, P[1]+2/c, P[2]+(3+c**4)/(2*c**7), a[2]-(-14*c**4+9*c**8-3)/(4*c**8)]
    check(f'published a1,p1,a2,p2 at h={h}', max(map(abs, e)) < 1e-30)
check('sum enumerated as printed = recursion, p=2..6',
      all(abs(S.beta_bruteforce(p, mp.mpf('0.9'))-S.beta(p, mp.mpf('0.9'))) < 1e-30 for p in range(2, 7)))
r = [S.beta(p, mp.mpf('0.004'))/(-mp.sqrt(mp.mpf(p*p-1)/3)*(mp.mpf(3)/8)**(p-1)*mp.mpf(p*p*(p+1)**2)/24
     * mp.mpf('0.004')**(mp.mpf(11)/2-3*p)) for p in range(2, 9)]
check('published shallow-water law, p=2..8', all(abs(x-1) < 1e-3 for x in r))
check('published deep-water constants p=2,3,4', abs(S.Dk(2)-3*mp.sqrt(3)/64) < 1e-30 and
      abs(S.C(3)+S.Dk(3)-2*mp.sqrt(2)/3) < 1e-30 and abs(S.C(4)+5*mp.sqrt(5)/(8*mp.sqrt(3))) < 1e-30)

# 3. the theorem: remainder really is O(exp(-4h)) for p>=4
for p in range(4, 13):
    R = [(S.beta(p, h)*mp.exp(2*h)-S.C(p))*mp.exp(2*h) for h in (10, 13)]
    check(f'p={p}: beta*exp(2h) -> C_p={mp.nstr(S.C(p), 8)}, scaled remainder settles',
          abs(R[0]/R[1]-1) < 0.05, mp.nstr(R[1], 6))
for p in (2, 3):
    lead = lambda h: S.C(p)*mp.exp(-2*h)+S.Dk(p)*mp.exp(-2*mp.mpf((p-1)**2)/4*h)
    check(f'p={p}: ratio to leading term', abs(S.beta(p, 30)/lead(30)-1) < 1e-4)

# 4. interval arithmetic: sign changes, hence lower bounds for the number of zeros
iv.dps = 40
def itanh(x): return 1-2/(iv.exp(2*x)+1)
def ibeta(p, h):
    H = iv.mpf(h); f0 = S.phi(p, mp.mpf(h)); eps = mp.mpf(10)**-30
    c = iv.sqrt(itanh(H)); Om = lambda k: iv.sqrt(k*itanh(H*k))
    F = lambda x: Om(x)+Om(x+p)-p*c
    lo, hi = iv.mpf(f0-eps), iv.mpf(f0+eps)
    assert F(lo).b < 0 < F(hi).a                        # F increasing, so phi lies in [lo,hi]
    f = iv.mpf([lo.a, hi.b]); n = p; c2 = itanh(H)
    K = [iv.mpf(0)]+[k/itanh(H*k) for k in range(1, n+1)]
    def mul(a, b, n): return [sum((a[i]*b[k-i] for i in range(k+1)), iv.mpf(0)) for k in range(n+1)]
    y = [iv.mpf(0)]*(n+1); y[1] = iv.mpf(1)/2
    for k in range(2, n+1):
        X = [K[j]*y[j] for j in range(k+1)]; X[0] = iv.mpf(1); Y = [j*y[j] for j in range(k+1)]
        J = [u-v for u, v in zip(mul(X, X, k), mul(Y, Y, k))]; W = [-2*v for v in y[:k+1]]; W[0] = c2
        y[k] = -sum((W[i]*J[k-i] for i in range(k+1)), iv.mpf(0))/(2*c2*K[k]-2)
    q = [-2*v/c2 for v in y]; q[0] = iv.mpf(1); D = lambda g: [j*g[j] for j in range(n+1)]
    s = mul(q, D(mul(q, D(y), n)), n); num = [-c2*v for v in s]; num[0] += 1
    X = [K[j]*y[j] for j in range(n+1)]; X[0] = iv.mpf(1); A = []
    for k in range(n+1): A.append(num[k]-sum((X[i]*A[k-i] for i in range(1, k+1)), iv.mpf(0)))
    a = [2*v for v in A]; P = [2*c*v for v in q]
    E = [itanh(H*(f+j)) for j in range(p+1)]
    O = [iv.sqrt((f+j)*E[j]) for j in range(p+1)]; t = [iv.sqrt((f+j)/E[j]) for j in range(p+1)]
    amp = {(0, -1): iv.mpf(1)}; X = lambda i, si, j, sj: a[j-i]-P[j-i]*(si*t[i]+sj*t[j])
    for j in range(1, p):
        new = {s: s*O[j]/(4*(c*j-s*O[j]-O[0]))*sum((v*X(i, si, j, s) for (i, si), v in amp.items()), iv.mpf(0)) for s in (1, -1)}
        for s in (1, -1): amp[(j, s)] = new[s]
    return iv.sqrt(O[0]*O[p])/4*sum((v*X(i, si, p, 1) for (i, si), v in amp.items()), iv.mpf(0))
PTS = {3: '.4 3', 4: '.3 .9 3', 5: '.25 .65 1.2 3', 6: '.2 .5 .88 1.3 3', 7: '.18 .43 .7 1 1.35 3',
       8: '.15 .37 .6 .81 1.05 1.4 3'}
for p, s in PTS.items():
    v = [ibeta(p, x) for x in s.split()]; sg = [1 if x.a > 0 else -1 if x.b < 0 else 0 for x in v]
    check(f'p={p}: {p-2} certified sign changes', len(sg) == p-1 and sg[0] == -1 and
          all(x*y == -1 for x, y in zip(sg, sg[1:])) and sg[-1] == (-1)**(p-1), sg)
# 5. reduced problem (proof.md, Steps 3-4 and Part C) and the numerical statements of claim.md
import local as L, critical, math
from turning import Depth
from signs import all_signs
mp.mp.dps = 50
b, g = L.series(2, 24)
r = [L.beta_local(p, mp.mpf(2), g)/S.beta(p, 2) for p in (6, 9, 12)]
check('closed form alpha = a+c^2 Q ln a reproduces the published formula up to exponentially small terms, h=2',
      abs(r[0]-1) < 1e-4 and abs(r[1]-1) < 1e-10 and abs(r[2]-1) < 1e-20, [mp.nstr(x-1, 3) for x in r])
check('gamma_N > 0 for N<=24 at h=2.5, 3, 5', all(min(L.series(h, 24)[1]) > 0 for h in (2.5, 3, 5)))
mp.mp.dps = 120                                    # heavy cancellation at large p
for h in ('1.99', '2.2', '3', '6'):
    sg = all_signs(h, 32); check(f'sign of beta_p at h={h} is + (p=2), (-1)^(p-1) for p=3..32',
          sg[2] == 1 and all(sg[p] == (-1)**(p-1) for p in range(3, 33)))
sg = all_signs('1.85', 32); check('the rule fails at h=1.85', any(sg[p] != (-1)**(p-1) for p in range(3, 33)))
check('alpha first reaches 0 on s>0 between h=1.9853 and 1.9855',
      critical.minalpha(1.9853)[0] > 0 > critical.minalpha(1.9855)[0])
x = []; g0 = 3.0834+1.3837j
for h in (1.7222603, 1.36541159, 1.10842923):
    D = Depth(h, 24); g0 = D.turn(g0 if h > 1.5 else {1.36541159: 1.7126+1.6967j, 1.10842923: .7979+1.487j}[h])
    x.append(11*abs(D.path(g0, 500)[1].imag)/math.pi)
check('zeros of beta_11: 11*Im(Lambda)/pi near 1/2, 3/2, 5/2', all(abs(v-k-.5) < .03 for k, v in enumerate(x)), [round(v, 4) for v in x])
print('FAILED: '+', '.join(bad) if bad else 'ALL CHECKS PASSED'); sys.exit(bool(bad))
