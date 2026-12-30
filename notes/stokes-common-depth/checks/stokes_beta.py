"""beta_1^(p)(h) from formulas (5.11)-(5.12) of arXiv:2405.05854 (mpmath).
Top Fourier-Taylor coefficients come from the scalar recursion of proof.md, Step 1."""
from itertools import combinations, product
import mpmath as mp

def mul(a, b, n):
    return [mp.fsum(a[i]*b[k-i] for i in range(k+1)) for k in range(n+1)]

def inv(a, n):
    r = [1/a[0]]
    for k in range(1, n+1):
        r.append(-mp.fsum(a[i]*r[k-i] for i in range(1, k+1))/a[0])
    return r

def top_coeffs(n, h):
    """a_l^[l], p_l^[l] for l=0..n (index 0 unused)."""
    c2 = mp.tanh(h); K = [mp.mpf(0)]+[k/mp.tanh(h*k) for k in range(1, n+1)]
    y = [mp.mpf(0)]*(n+1); y[1] = mp.mpf(1)/2
    for k in range(2, n+1):
        X = [K[j]*y[j] for j in range(k+1)]; X[0] = mp.mpf(1)
        Y = [j*y[j] for j in range(k+1)]
        J = [u-v for u, v in zip(mul(X, X, k), mul(Y, Y, k))]
        W = [-2*v for v in y[:k+1]]; W[0] = c2
        y[k] = -mp.fsum(W[i]*J[k-i] for i in range(k+1))/(2*c2*K[k]-2)
    q = [-2*v/c2 for v in y]; q[0] = mp.mpf(1)
    D = lambda f: [j*f[j] for j in range(n+1)]
    s = mul(q, D(mul(q, D(y), n)), n)
    num = [-c2*v for v in s]; num[0] += 1
    X = [K[j]*y[j] for j in range(n+1)]; X[0] = mp.mpf(1)
    A = mul(num, inv(X, n), n)
    return [2*v for v in A], [2*mp.sqrt(c2)*v for v in q]

def phi(p, h):
    c = mp.sqrt(mp.tanh(h)); Om = lambda k: mp.sqrt(k*mp.tanh(h*k))
    F = lambda x: Om(x)+Om(x+p)-p*c
    lo, hi = mp.mpf(0), mp.mpf(max(1, (p-1)**2))   # F is increasing
    for _ in range(40):
        m = (lo+hi)/2
        if F(m) > 0: hi = m
        else: lo = m
    x0, x1 = lo, hi
    f0, f1 = F(x0), F(x1)
    for _ in range(60):
        if f1 == f0 or abs(x1-x0) < mp.eps*abs(x1)*4: break
        x0, x1, f0 = x1, x1-f1*(x1-x0)/(f1-f0), f1
        f1 = F(x1)
    return x1

def _data(p, h):
    a, P = top_coeffs(p, h); f = phi(p, h); c = mp.sqrt(mp.tanh(h))
    E = [mp.tanh(h*(f+j)) for j in range(p+1)]
    Om = [mp.sqrt((f+j)*E[j]) for j in range(p+1)]
    t = [mp.sqrt((f+j)/E[j]) for j in range(p+1)]
    ws = c*f+Om[0]
    den = lambda j, s: c*(f+j)-s*Om[j]-ws
    X = lambda i, si, j, sj: a[j-i]-P[j-i]*(si*t[i]+sj*t[j])
    return Om, den, X

def beta(p, h):
    """chain sum (5.11) by dynamic programming over (mode, sign)"""
    h = mp.mpf(h); Om, den, X = _data(p, h)
    amp = {(0, -1): mp.mpf(1)}
    for j in range(1, p):
        new = {s: s*Om[j]/(4*den(j, s))*mp.fsum(v*X(i, si, j, s) for (i, si), v in amp.items()) for s in (1, -1)}
        for s in (1, -1): amp[(j, s)] = new[s]
    return mp.sqrt(Om[0]*Om[p])/4*mp.fsum(v*X(i, si, p, 1) for (i, si), v in amp.items())

def beta_bruteforce(p, h):
    """the same sum enumerated literally as printed in (5.11)-(5.12)"""
    h = mp.mpf(h); Om, den, X = _data(p, h); I = mp.mpc(0, 1)
    rt = {1: mp.mpc(1), -1: I}
    ent = lambda j2, j1, s2, s1: rt[s1]*mp.conj(rt[s2])*mp.sqrt(Om[j1]*Om[j2])/4*X(j1, s1, j2, s2)
    tot = ent(p, 0, 1, -1)/I
    for q in range(1, p):
        for js in combinations(range(1, p), q):
            for ss in product((1, -1), repeat=q):
                J = (0,)+js+(p,); S = (-1,)+ss+(1,)
                v = 1/I
                for i in range(q+1): v *= ent(J[i+1], J[i], S[i+1], S[i])
                for j, s in zip(js, ss): v *= s/den(j, s)
                tot += v
    return tot

def C(p):  # coefficient of exp(-2h)
    return (-1)**(p-1)*(p+1)*mp.sqrt(p*p-1)/(4*mp.factorial(p-1))

def Dk(p):  # coefficient of exp(-2 h phi), phi -> (p-1)^2/4
    f = mp.mpf((p-1)**2)/4
    return 2*(-1)**p*f**p*(f+p)/(mp.factorial(p)*mp.sqrt(p*p-1))
