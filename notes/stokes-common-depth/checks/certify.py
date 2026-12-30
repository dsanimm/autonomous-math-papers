"""Arb sign certificate. See Part C of proof.md. No sampling of depth or order."""

from pathlib import Path
import json
import flint

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
from flint import arb as F, arb_series as S, ctx

ctx.prec = 96


def initial(h, N):
    ctx.cap = N + 4
    r = (-2 * F(h)).exp()
    k = r / (1 + r)
    d = 1 - 2 * k
    A = [1, 1 / (1 - r)]
    P = [1, 1 / d]
    lam = [0] + [(1 - r**i) / (i * d) for i in range(1, N + 1)]
    for n in range(2, N + 1):
        A.append(
            sum(A[i] * (lam[i] * P[n - i] - r**i * A[n - i]) for i in range(1, n))
            / (1 + r**n - lam[n])
        )
        P.append(sum(lam[i] * A[i] * P[n - i] for i in range(1, n + 1)))
    return r, k, d, A


def wave(h, R, N):
    r, k, d, A = initial(h, N)
    u = k * R / 10
    l = S([1, -u])
    b = S([1, k * R])
    q = S([1, R])
    z = S([0, -r * r * d * R])
    a = S(A)
    T = S([i * A[i] for i in range(N + 1)]) / a
    for n in range(2, N + 1):
        ctx.cap = n + 1
        z[n] = (b * l * q * z)[n] / (n - 1)
        y = a(z)
        b[n] = (l * q * (b * y * y - y + d * b * b * T(z)))[n] / (n * d - 1)
        q[n] = (l * (q - b * b))[n] / (n * d - 1)
    ctx.cap = N + 4
    Q = lambda a: S([0, 1]) * a.derivative()
    V = 1 - b * l * l + d * l * Q(b)
    L = Q(b) / b + Q(l) / (2 * l)
    W = Q(L) - L * L + l * L / d - Q(l) / (2 * d) + (1 - l * l) / (4 * d * d)
    assert W.prec > N and V.prec > N
    return b, q, z, V, W, l, d, A


from flint import arb_poly as Poly


def tail(b, q, z, V, W, l, d, A, N):
    # jet majorants, weighted by 1+i/N
    class Jet:
        def __init__(self, a, e=0):
            self.s = a
            self.p = Poly([(abs(a[i]) * (N + i) / N).upper() for i in range(N + 1)])
            self.e = F(e).upper()
            self.norm = self.p(1) + self.e

        def product(self, t):
            p = self.p * t.p
            return sum(p.coeffs()[N + 1 :], F(0)) + self.e * t.norm + self.p(1) * t.e

        def __mul__(self, t):
            return Jet(self.s * t.s, self.product(t))

        def __add__(self, t):
            return Jet(self.s + t.s, self.e + t.e)

        def inv(self):
            g = Jet(1 / self.s)
            err = self.product(g)
            assert err < 1
            return Jet(g.s, g.norm * err / (1 - err))

    # bounds for high terms of the three unknowns
    eb, eq, ez = F("2e-6"), F("2e-6"), F("2e-7")
    B, C, Z, H = Jet(b, eb), Jet(q, eq), Jet(z, ez), Jet(l)
    # y=A(z) and a logarithmic derivative
    x = 4 * Z.norm
    M = 14
    assert x < 1
    vals = []
    for shift in (0, 1):
        e = x**M * (M / (1 - x) + x / (1 - x) ** 2)
        t = Jet(S([]), 0)
        for i in reversed(range(M)):
            t = Jet(S([A[i] * i**shift])) + Z * t
        f = S([a * i**shift for i, a in enumerate(A)])(z)
        vals.append(Jet(f, e + t.e))
    Y, T = vals
    # d Q b = l q (b y^2-y+d b^2 T/y)
    G = (
        H
        * C
        * (
            Jet(b - 1, eb) * Y * Y
            + Jet(Y.s - 1, Y.e) * Y
            + Jet(S([d])) * B * B * T * Y.inv()
        )
    )
    sol = [
        G.e / (d * (N + 1)),
        (H * Jet(q - b * b, eq + B.product(B))).e / (d * (N + 1)),
        (B * H * C * Z).e / (N + 1),
    ]
    assert all(x < y for x, y in zip(sol, (eb, eq, ez))), (
        "tail",
        list(map(float, sol)),
    )
    # Q b and Q^2 b
    Q = lambda a: S([0, 1]) * a.derivative()
    Bp = Jet(Q(b), G.e / d)
    L = Bp * B.inv() + Jet(Q(l) / 2) * H.inv()
    Ve = B.product(H * H) + d * H.product(Bp)
    We = N * L.e + L.product(L) + H.product(L) / d
    return Ve + 4 * We / 48**2


def positive(V, W, d, N, p, stop, err, cap=F(0.375)):
    # For each convolution minimize the affine expression over 0 <= 1/p_actual^2 <= 1/p^2.
    U = [
        [(V[i] + t * (4 * W[i] - V[i] / (d * d)) / p**2).lower() for i in range(N + 1)]
        for t in (0, 1)
    ]
    a = [F(1)]
    for n in range(1, stop + 1):
        x = min(
            sum((a[n - i] * u[i] for i in range(1, min(n, N) + 1)), F(0)).lower()
            for u in U
        )
        if n > N:
            x -= err
        assert x > F("1e-12"), ("L", n, float(x), [float(sum(u)) for u in U])
        a.append(min(x.lower(), cap))
        if n >= N and all(v >= cap for v in a[-N:]):
            assert all(cap * (sum(u) - 1) > err for u in U)
            return
    raise AssertionError("no plateau")


def finite(V, W, d, p0, p1):
    D = [4 * W[i] - V[i] / (d * d) for i in range(p1 + 1)]
    for p in range(p0, p1 + 1):
        a = [F(1)]
        U = [V[i] * p**2 + D[i] for i in range(p + 1)]
        for n in range(1, p + 1):
            x = sum((a[n - i] * U[i] for i in range(1, n + 1)), F(0))
            if n < p:
                a.append(x / (4 * n * (p - n)))
        assert x > 1, ("fin", p, float(x), float(x.rad()))


def check_large(h, small=False):
    # The scale is arbitrary. After selection it is an exact binary number.
    t = float(h.mid())
    R = max(3.10, 3.10 + 0.65 * (t - 2.1), 1.4 * t - 0.2, 1.68 * t - 1.45)
    assert 3 <= R <= 19
    N = 32 if small else (64 if t < 2.35 or t > 6 else 52)
    args = wave(h, R, N)
    b, q, z, V, W, l, d, A = args
    if small:
        finite(V, W, d, 13, 32)
        return
    err = tail(*args, N)
    positive(V, W, d, N, 48, 3 * N, err)
    finite(V, W, d, 13, 47)


def cover(lo, hi, fn, pieces, unit=1000):
    # integer endpoints given in thousandths
    step = (hi - lo) / pieces
    stack = [(lo + i * step, lo + (i + 1) * step, 0) for i in range(pieces)]
    assert stack[-1][1] == hi
    count = 0
    depth = 0
    while stack:
        a, b, j = stack.pop()
        h = (F(a) / unit).union(F(b) / unit)
        try:
            fn(h)
        except (AssertionError, ZeroDivisionError, ValueError) as e:
            if j >= 16:
                print("failed", h, e, flush=True)
                raise
            m = (a + b) / 2
            stack.extend([(m, b, j + 1), (a, m, j + 1)])
        else:
            count += 1
            depth = max(depth, j)
    return [lo, hi, pieces, count, depth]


def collision(p, h, d):
    # h and target speed are varied independently
    c = d.sqrt()

    def root(a, b):
        def f(x):
            return (
                (x * (a * x).tanh()).sqrt()
                + ((x + p) * (a * (x + p)).tanh()).sqrt()
                - p * b
            )

        u, v = F(0), F(p * p)
        assert f(u) < 0 and f(v) > 0
        for _ in range(38):
            x = (u + v) / 2
            y = f(x)
            if y < 0:
                u = x
            elif y > 0:
                v = x
            else:
                break
        return u, v

    return root(h.upper(), c.lower())[0].union(root(h.lower(), c.upper())[1])


def low(h, N=12):
    r, k, d, A = initial(h, N)
    c = d.sqrt()
    b = S([1, k])
    q = S([1, 1])
    z = S([0, -r * d])
    a = S(A)
    for n in range(2, N + 1):
        z[n] = (q * z)[n] / (n - 1)
        y = a(z)
        b[n] = (1 / y)[n]
        q[n] = (q * y - b)[n] / (n * d - 1)
    G = b / (1 - d * S([0, 1]) * b.derivative())
    P = S([(q[i] / i if i else 0) for i in range(N + 1)])
    for p in range(2, N + 1):
        f = collision(p, h, d)
        om = (f * (h * f).tanh()).sqrt()
        ss = [c * j - om for j in range(p + 1)]
        delta = [2 * (f + i) / (1 + (2 * h * (f + i)).exp()) for i in range(p + 1)]
        v = [F(1)]
        weights = [(f * P).exp()]
        old = [F(1)]
        for j in range(1, p + 1):
            w = sum(G[j - i] * ss[i] * v[i] for i in range(j))
            H = sum(delta[i] * old[i] * (q * weights[i])[j - i] for i in range(j))
            a0 = sum(old[i] * weights[i][j - i] for i in range(j))
            rhs = ss[j] * w + H - delta[j] * a0
            if j == p:
                assert rhs > 0 if p == 2 else rhs < 0, (p, rhs)
            else:
                den = (
                    d * j * (p - j) + ((p - j) * delta[0] + j * delta[p]) / p - delta[j]
                )
                assert den > 0
                v.append(rhs / den)
                old.append(v[j] - a0)
                weights.append(((f + j) * P).exp())


if __name__ == "__main__":

    def block(fn, bands):
        result = []
        for a, b, pieces in bands:
            row = cover(a, b, fn, pieces)
            print(row, flush=True)
            result.append(row)
        return result

    data = dict(
        arb_bits=ctx.prec,
        python_flint=flint.__version__,
        columns=[
            "h_lo_thousandths",
            "h_hi_thousandths",
            "initial_parts",
            "certified_parts",
            "max_bisections",
        ],
        sign="positive for p=2, (-1)^(p-1) for p>=3",
        intervals="closed, integer p",
        finite={"h": ["1.99", "2"], "p": [2, 32]},
        uniform={"h": ["2", "11.5"], "p": [2, "infinity"]},
        extension="h >= 11.5 by explicit.md and check_explicit.py",
        low_p_2_12=block(
            low,
            [(1990, 2100, 128), (2100, 3000, 128), (3000, 5000, 32), (5000, 11500, 32)],
        ),
        finite_p_13_32=block(lambda h: check_large(h, True), [(1990, 2000, 16)]),
        direct_p_13_47_and_multiplier_p_ge_48=block(
            check_large,
            [
                (2000, 2025, 128),
                (2025, 2050, 64),
                (2050, 2100, 64),
                (2100, 2150, 64),
                (2150, 2250, 64),
                (2250, 2500, 64),
                (2500, 3000, 64),
                (3000, 4000, 32),
                (4000, 6000, 32),
                (6000, 9000, 64),
                (9000, 11500, 32),
            ],
        ),
    )
    Path(__file__).with_name("certificate.json").write_text(
        json.dumps(data, indent=2) + "\n", encoding="utf8"
    )
