"""Independent low-order and deep-water verifier. Run this file with stock Python 3.10+.
All enclosures use integers in units of 10^-72. Floats only propose brackets.
See independent.md for derivation, scope and the interface for higher orders.
"""
import json
import math
from decimal import Decimal, localcontext
from functools import lru_cache
from fractions import Fraction as F

U = 10**72


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


@lru_cache(maxsize=4096)
def exponential(n):
    # For exp(n/U), return integer bounds. e > 2.7 by its first six terms.
    if n < -180*U:
        return 0, 1
    require(n <= 180*U, "exponential outside supported range")
    with localcontext() as ctx:
        ctx.prec = 86 if n <= 0 else 170
        # Input is exact; exp is correctly rounded, error after scaling < 1.
        x = int(Decimal(n).scaleb(-72).exp().scaleb(72))
        return max(0, x-1), x+2


class I:
    __slots__ = ("lo", "hi")

    def __init__(self, lo, hi):
        self.lo, self.hi = lo, hi

    @staticmethod
    def of(x):
        if isinstance(x, I):
            return x
        if isinstance(x, int):
            return I(x*U, x*U)
        if isinstance(x, float):
            raise TypeError("use exact input")
        x = F(x)*U
        return I(math.floor(x), math.ceil(x))

    @staticmethod
    def box(a, b):
        l, r = I.of(a).lo, I.of(b).hi
        require(l <= r, "empty")
        return I(l, r)

    def __neg__(a):
        return I(-a.hi, -a.lo)

    def __add__(a, b):
        b = I.of(b)
        return I(a.lo+b.lo, a.hi+b.hi)

    __radd__ = __add__

    def __sub__(a, b):
        b = I.of(b)
        return I(a.lo-b.hi, a.hi-b.lo)

    def __rsub__(a, b):
        return I.of(b)-a

    def __mul__(a, b):
        if isinstance(b, int):
            return I(a.lo*b, a.hi*b) if b >= 0 else I(a.hi*b, a.lo*b)
        b = I.of(b)
        if a.lo >= 0 and b.lo >= 0:
            return I(a.lo*b.lo//U, -((-a.hi*b.hi)//U))
        v = (a.lo*b.lo, a.lo*b.hi, a.hi*b.lo, a.hi*b.hi)
        return I(min(v)//U, -((-max(v))//U))

    __rmul__ = __mul__

    def __truediv__(a, b):
        if isinstance(b, int) and b > 0:
            return I(a.lo//b, -((-a.hi)//b))
        b = I.of(b)
        if b.hi < 0:
            return (-a)/(-b)
        require(b.lo > 0, "division through zero")
        return I(a.lo*U//(b.hi if a.lo >= 0 else b.lo),
                 -((-a.hi*U)//(b.lo if a.hi >= 0 else b.hi)))

    def __rtruediv__(a, b):
        return I.of(b)/a

    def sqrt(a):
        return I(math.isqrt(a.lo*U), math.isqrt(a.hi*U)+1)

    def exp(a):
        return I(exponential(a.lo)[0], exponential(a.hi)[1])

    def intersect(a, b):
        l, r = max(a.lo, b.lo), min(a.hi, b.hi)
        require(l <= r, "disjoint enclosures")
        return I(l, r)


one, zero = I.of(1), I.of(0)


def tanh(x):
    w = (-2*x).exp()
    return 1-2*w/(1+w)


def collision(p, h, c, refine=False):
    def residual(x):
        return (x*tanh(h*x)).sqrt()+((x+p)*tanh(h*(x+p))).sqrt()-p*c

    def guess(H, C):
        a, b = 0., float(p*p)
        for _ in range(55):
            x = (a+b)/2
            if math.sqrt(x*math.tanh(H*x))+math.sqrt((x+p)*math.tanh(H*(x+p))) < p*C:
                a = x
            else:
                b = x
        return a

    l = int(guess(h.hi/U, c.lo/U)*U)
    r = int(guess(h.lo/U, c.hi/U)*U)
    pad = U//10**12
    while True:
        require(l > pad, "collision bracket")
        if residual(I(l-pad, l-pad)).hi < 0 and residual(I(r+pad, r+pad)).lo > 0:
            break
        pad *= 2
    x = I(l-pad, r+pad)
    if refine:
        for _ in range(4):
            m = I((x.lo+x.hi)//2, (x.lo+x.hi)//2)
            slope = zero
            for k in (x, x+p):
                t = tanh(h*k)
                slope += (t+h*k*(1-t*t))/(2*(k*t).sqrt())
            x = x.intersect(m-residual(m)/slope)
    return x


def dot(a, b, n):
    return sum((a[j]*b[n-j] for j in range(1, n)), zero)


def wave(r, d, N):
    # P0=A(z)A(rz) solves P0-1=(lambda*A)P0 with zero constant in lambda*A.
    A, P0, lamA, powers = [one], [one], [zero], [one]
    for n in range(1, N+1):
        powers.append(r*powers[-1])
        lam = (1-powers[n])/(n*d)
        cross = sum((powers[i]*A[i]*A[n-i] for i in range(1, n)), zero)
        a = 1/(1-r) if n == 1 else (dot(lamA, P0, n)-cross)/(1+powers[n]-lam)
        A.append(a)
        P0.append((1+powers[n])*a+cross)
        lamA.append(lam*a)
    return A


def series(h, N):
    r = (-2*h).exp()
    d = 1-2*r/(1+r)
    A = wave(r, d, N)
    # a(s)=A(-rd s exp(P)), b=1/a. Compute exp(i P) by differentiation.
    powers, rows = [one], [[one] for _ in range(N+1)]
    q, a, b, G = [one], [one], [one], [one]
    for n in range(1, N+1):
        powers.append(-r*d*powers[-1])
        for i in range(1, n):
            rows[i].append(i*sum((q[j]*rows[i][n-i-j] for j in range(1, n-i+1)), zero)/(n-i))
        a.append(sum((A[i]*powers[i]*rows[i][n-i] for i in range(1, n+1)), zero))
        b.append(-a[n]-dot(a, b, n))
        q.append(one if n == 1 else (a[n]-b[n]+dot(a, q, n))/(n*d-1))
        G.append(b[n]+d*sum((j*b[j]*G[n-j] for j in range(1, n+1)), zero))
    return d, q, G


def reflected(p, h, data, refine=False, omit=False):
    d, q, G = data
    c = d.sqrt()
    phi = collision(p, h, c, refine)
    k = [phi+j for j in range(p+1)]
    delta = []
    for x in k:
        w = (-2*h*x).exp()
        delta.append(2*x*w/(1+w))
    w0, wp = (k[0]-delta[0]).sqrt(), (k[p]-delta[p]).sqrt()
    S = [j*c-w0 for j in range(p)]+[wp]
    # Both changes of variables by residues. q exp(+-kP)=(1+-Q/k)exp(+-kP).
    v, sv, H = [one], [-w0], [zero]*(p+1)
    gap = p*p*U
    for i in range(p+1):
        plus, minus = [one], [one]
        for j in range(1, max(i, p-i)+1):
            if j <= i:
                minus.append(-k[i]*(q[j]+dot(q, minus, j))/j)
            if j <= p-i:
                plus.append(k[i]*(q[j]+dot(q, plus, j))/j)
        # Diagonal delta_i*v_i already moved to the left at internal levels.
        earlier = sum((v[i-j]*(k[i]-j)*minus[j] for j in range(1, i+1)), zero)/k[i]
        if not omit:
            H[i] += delta[i]*earlier
        if i:
            base = S[i]*dot(G, sv, i)+S[i]*G[i]*sv[0]+H[i]
            den = d*i*(p-i)+((p-i)*delta[0]+i*delta[p])/p-delta[i]
            if i < p:
                require(den.lo > 0, "intermediate resonance")
                gap = min(gap, den.lo)
                v.append(base/den)
                sv.append(S[i]*v[-1])
            else:
                v.append(zero)
        if omit:
            continue
        for j in range(1, p-i+1):
            H[i+j] += delta[i]*(earlier+v[i])*(k[i]+j)*plus[j]/k[i]
    return base, phi, 2*(w0*wp).sqrt(), gap


def sweep():
    # Exact grid in 1/10000 units; bisect any unresolved box, never skip one.
    grid = [(19900, 10), (21000, 20), (22200, 40), (24000, 75), (27000, 150),
            (30000, 250), (35000, 450), (42000, 800), (50000, 1500), (115000, 0)]
    minima = [None]*11
    min_gap = 100*U
    count = splits = 0
    for (start, step), (stop, _) in zip(grid, grid[1:]):
        pending = [(F(j, 10000), F(min(j+step, stop), 10000))
                   for j in range(start, stop, step)]
        while pending:
            a, b = pending.pop()
            h = I.box(a, b)
            data = series(h, 12)
            signs = []
            for p in range(12, 1, -1):
                y, _, _, gap = reflected(p, h, data)
                min_gap = min(min_gap, gap)
                margin = y.lo if p == 2 else -y.hi
                if margin <= 0:
                    require(b-a > F(1, 10**8), (p, a, b, margin))
                    mid = (a+b)/2
                    pending.extend([(a, mid), (mid, b)])
                    splits += 1
                    break
                signs.append(margin)
            else:
                count += 1
                for i, margin in enumerate(reversed(signs)):
                    minima[i] = min(minima[i] or margin, margin)
    return dict(boxes=count, splits=splits, scaled_sign_lower=minima, gap_lower=min_gap)


def original(p, h, x):
    # At the independently bracketed positive collision, rebuild (3.22)-(3.24)
    # in the original coordinate via the Jacobian and Bernoulli, Part A (2)-(3).
    d = tanh(h)
    c = d.sqrt()
    y, X, Y, J, q, B, A = [zero], [one], [zero], [one], [one], [zero], [one]
    for n in range(1, p+1):
        K = n/tanh(n*h)
        cross = dot(X, X, n)-dot(Y, Y, n)
        y.append(one/2 if n == 1 else (2*dot(y, J, n)-d*cross)/(2*(d*K-1)))
        X.append(K*y[n])
        Y.append(n*y[n])
        J.append(2*X[n]+cross)
        q.append(-2*y[n]/d)
        B.append(n*(Y[n]+dot(q, Y, n)))
        A.append(-d*(B[n]+dot(q, B, n))-X[n]-dot(X, A, n))

    # BCMV v3 (5.8),(5.11)-(5.12). Sum paths grouped by last signed vertex.
    # A path ending at sign + has phase i, one ending at - has phase 1.
    k = [x+j for j in range(p+1)]
    E = [tanh(h*z) for z in k]
    w = [(z*e).sqrt() for z, e in zip(k, E)]
    t = [(z/e).sqrt() for z, e in zip(k, E)]
    star = c*x+w[0]
    require((c*k[p]-w[p]-star).lo <= 0 <= (c*k[p]-w[p]-star).hi, "dispersion")
    paths = {(0, -1): one}
    for j in range(1, p+1):
        for s in ((1,) if j == p else (1, -1)):
            total = zero
            for (i, u), weight in paths.items():
                if i < j:
                    l = j-i
                    edge = (w[i]*w[j]).sqrt()*(2*A[l]-2*c*q[l]*(u*t[i]+s*t[j]))/4
                    total += weight*edge
            if j < p:
                paths[j, s] = s*total/(c*k[j]-s*w[j]-star)
    return total


def controls():
    error = 0
    for depth in ("1.99", "3", "11.5"):
        h = I.of(depth)
        data = series(h, 12)
        power = -data[0]
        for p in range(2, 13):
            power *= -data[0]
            theta, phi, scale, _ = reflected(p, h, data, refine=True)
            direct = original(p, h, phi)
            beta = theta/(scale*power)
            diff = beta-direct
            require(diff.lo <= 0 <= diff.hi, (depth, p, "original path mismatch"))
            error = max(error, -diff.lo, diff.hi)
            require((direct.lo if p == 2 or p%2 else -direct.hi) > 0, (depth, p))
            if p == 2:
                require(reflected(p, h, data, True, True)[0].hi < 0, "reflection control")
            require((2*beta-direct).lo > 0 or (2*beta-direct).hi < 0, "factor two")
    require(error < U//10**35, "original comparison too wide")
    return dict(comparisons=33, absolute_difference_upper=error,
                factor_two_rejections=33, order_two_off_diagonal_reversals=3)


def deep():
    # Exact rationals except for exp upper/lower bounds. r rounds exp(-23) up.
    def exp(x):
        return F(I.of(x).exp().hi, U)

    def lower(x):
        return F(I.of(x).exp().lo, U)

    margins = {}

    def lt(key, a, b):
        require(a < b, (key, float(a), float(b)))
        margins[key] = math.floor((b-a)*U)

    d, r, C, a = map(F, ("0.99999", "1.026188e-10", "1.00003", "0.56"))
    lt("rho", exp(-23), r)
    lt("depth", d, (1-r)/(1+r))
    lt("nr^n ratio", 2*r, 1)
    lt("P1", 1/d, C)
    lt("induction", 1/(2*d-1), C)
    lt("inverse", 1/(d*(1-r)**2)+r, C)
    n = 30
    X = [0]+[F(1, math.factorial(i-1)) for i in range(1, n+1)]
    E = [i*x for i, x in enumerate(X)]
    V = [x/(max(i, 2)*d-1) for i, x in enumerate(X)]
    W = [(i+1)*x for i, x in enumerate(V)]
    JV, JW = [[0]+[v[i]/i for i in range(1, n+1)] for v in (V, W)]
    for v in (X, E, V, W, JV, JW):
        require(all(v[i]*E[i+1] >= v[i+1]*E[i] for i in range(1, n)), "ratios")

    def M(f, g):
        def conv(v, w, j):
            return sum(v[i]*w[j-i] for i in range(1, j))
        u = conv(f, g, n)/conv(E, E, n)
        v = max([F(0)]+[(conv(f, g, i)-u*conv(E, E, i))/E[i] for i in range(2, n)])
        return u/a+r*v

    t, ell, Z, w = map(F, ("0.22", "0.017", "1.403", "0.154"))
    x = M(X, E)
    lt("X", x, F(".1295"))
    lt("tree", C*C*x*exp(ell)*exp(w), w)
    lt("Z", C*C*exp(ell+w)/(1-w), Z)
    lt("T", Z*(M(W, E)+t*M(V, E)), t)
    lt("I", Z*(M(JW, E)+t*M(JV, E)), ell)
    eps = Z-1+Z**2*(M(W, X)+t*M(V, X))
    lt("multiplier", eps, 1-a/d)
    lt("linear", F(".55"), a/(1+r))
    lt("geometric", F(".5"), F(".55"))
    e = exp(1)
    lt("summability", a*2*e*r, 1)
    lt("F/X", 3/(2*d-1), F("3.01"))
    lt("U/X", 1/(2*d-1), F("1.01"))
    lt("norm T", (F("3.01")+F("1.01")*t)*e*Z, 13)
    lt("norm q and P excess", 13*r, F(".01"))
    D = (1+eps)*2*e
    lt("norm D", D*r, 1)
    lt("norm gamma-1", D*(1+1/d)/(1-D*r), 20)

    b, tiny, L, Q = map(F, (".2499", ".01", "2.02", "2.01"))
    lt("collision", b, (2*d-1)**2/4)
    lt("decreasing reflection", 2, 23*b)
    lt("delta", 2*b*exp(-23*b), tiny)
    lt("k<=p^2 at p=2", F(9, 4)+tiny, 4)
    ratio = r*exp(L)
    lt("ratio", ratio, 1)
    lt("H", 2*Q**2/(1-ratio), 10)
    lt("H remainder", 2*Q**2*exp(L)/(1-ratio), 62)
    lt("decay", 20, 23-L)
    lt("decay ratio", F(16, 9)*exp(-20*b*5), 1)
    ep = F("1e-6")
    lt("e3", 90*exp(-20*b*4), ep)
    lt("absorption", 2*ep, F(1, 2))
    lt("M", 20*F(3, 2)/d, 50)
    lt("H/denominator", 1/(2*d), 2)
    lt("V error exponent", 190*r, tiny)
    lt("omega0 p4", 1, 9*b-tiny)
    lt("p4", 40*16*exp(16*tiny-(23-L)*9*b+23), F(".3"))
    lt("p4 leading", F(".3"), F(".55")*4/6)
    lt("p5 exponent", 3, 16*b)
    lt("log 1000", 1000, lower(7))
    lt("log 2", 2, lower(F(".7")))
    lt("log monotonic", e, 1000)
    lt("p>=5", F(7, 25)+tiny-(23-L)*b*F(16, 25)+(23+F(".7"))*F(3, 25), 0)

    def J(y):
        return 13*r*(1+2*y)*exp(F("1.01")*y)

    def R(p, y):
        return 124*p*p*exp(L*y)*r

    f, y, v = map(F, ("1.001", ".26", ".000005"))
    lt("p3 phi", 1+8*b*exp(-23*4*b), f)
    lt("p3 rho ratio", exp(6*23*r), f)
    lt("p3 omega0", F(".99")**2, 1-6*r-2*f*f*r)
    lt("p3 omega3", F("1.99"), (3*d+1)/2)
    lt("p3 V", exp(900*r), 2)
    lt("p3 v", 2*(150*r+2*ep), v)
    lt("p3 reflection", 2*f*f*(f**3/6+f*f/2+J(f))+f*R(3, f), F("1.35"))
    lt("p3 convolution", 9*20*v, F(".001"))
    lt("p3 leading", F("1.62"), F(".99")*F("1.99")*F(".55")*F(3, 2))
    lt("p3 sign", F("1.351"), F("1.62"))
    require(F(1, 4)+tiny == y, "p2 phi")
    lt("p2 absorption", (80*r+40*exp(-20*b))/d, F(1, 2))
    lt("p2 reflection", F(".12"), 2*b*(b-J(y))/(1+exp(-23*b))-R(2, y))
    lt("p2 sign", 160*exp(-23*(1-y)), F(".12"))
    return margins


def verify():
    bounds, checks, finite = deep(), controls(), sweep()
    # Keep exact integer bounds internally. Print short outward decimal bounds.
    def short(x, upper=False):
        scale = max(0, len(str(x))-7)
        m = (x+10**scale-1 if upper else x)//10**scale
        return f"{m}e{scale-72}"

    checks["absolute_difference_upper"] = short(checks["absolute_difference_upper"], True)
    finite["gap_lower"] = short(finite["gap_lower"])
    finite["scaled_sign_lower"] = list(map(short, finite["scaled_sign_lower"]))
    return dict(deep_slack={k: short(x) for k, x in bounds.items()}, controls=checks,
                finite=dict(finite, orders=[2, 12], depths=["1.99", "11.5"]))


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))

