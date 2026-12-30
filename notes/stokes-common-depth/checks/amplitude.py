"""Exact Schur jets at and approaching infinite depth. See amplitude.md."""

from fractions import Fraction as F

N = 7  # speed through degree six by the mode-one equation at degree seven
one = {(0, 0): F(1)}


def add(*args):
    out = {}
    for a in args:
        for k, v in a.items():
            out[k] = out.get(k, 0) + v
    return {k: v for k, v in out.items() if v}


def scale(a, x):
    return {k: v * x for k, v in a.items()}


def mul(a, *args):
    for b in args:
        out = {}
        for (i, j), v in a.items():
            for (m, n), u in b.items():
                if i + m <= N:
                    out[i + m, j + n] = out.get((i + m, j + n), 0) + v * u
        a = out
    return a


def D(a, f=lambda x: x):
    return {(i, j): f(j) * v for (i, j), v in a.items()}


def inv(a):
    t = add(one, scale(a, -1))
    b = one
    for i in range(N):
        b = add(one, mul(b, t))
    return b


y = {(1, 1): F(1, 2), (1, -1): F(1, 2)}
c2 = one.copy()


def res():
    x = add(one, D(y, abs))
    return add(
        mul(add(c2, scale(y, -2)), add(mul(x, x), scale(mul(D(y), D(y)), -1))),
        scale(c2, -1),
    )


for n in range(2, N + 1):
    r = res()
    if n % 2:
        c2[n - 1, 0] = -r.get((n, 1), 0)
    for j in range(-n, n + 1, 2):
        if abs(j) != 1:
            y[n, j] = -r.get((n, j), F(0)) / (2 * (abs(j) - 1))
assert not res()
q = add(one, scale(mul(y, inv(c2)), -2))
A = mul(add(one, scale(mul(c2, q, D(mul(q, D(y)))), -1)), inv(add(one, D(y, abs))))
C = one
for i in (2, 4, 6):
    C = add(C, {(i, 0): (c2[i, 0] - mul(C, C).get((i, 0), 0)) / 2})
assert mul(C, C) == c2
P = mul(q, C)
assert y[6, 4] == F(313, 144) and c2[2, 0] == 1
# First eliminate H globally, then solve the scalar non-endpoint rows.
AI = inv(A)


def scalar(p, d, w):
    phi = F((p - 1) ** 2, 4)
    om = {(0, 0): F(p * p - 1, 4), (2, 0): w}
    shift = {(2, 0): d}

    def K(a):
        return add(D(a), scale(a, phi), mul(shift, a))

    def residual(g):
        H = mul(AI, add(mul(P, K(g)), scale(mul(om, g), -1)))
        T = {(n, j): v * (1 if j + phi > 0 else -1) for (n, j), v in K(g).items()}
        return add(K(mul(P, H)), scale(mul(om, H), -1), scale(T, -1))

    g = one
    for n in range(1, p + 3):
        r = residual(g)
        for j in range(-n, n + 1):
            if j not in (0, p):
                k = phi + j
                g = add(
                    g, {(n, j): r.get((n, j), F(0)) / (abs(k) - (k - om[0, 0]) ** 2)}
                )
    r = residual(g)
    assert all(j in (0, p) or n > p + 2 for n, j in r)
    return r[p + 2, p]


# Second calculation advances the two equations together in each Fourier block.
P1 = {k: v for k, v in P.items() if k[0]}
A1 = {k: v for k, v in A.items() if k[0]}


def column(p, start, d=0, w=0, nmax=4, speed=P1, gravity=A1, upward=False):
    phi = F((p - 1) ** 2, 4)
    om = F(p * p - 1, 4)
    vec = {(0, start): (phi + start - om, F(1))}
    S = {}
    for n in range(1, nmax + 1):
        for j in range(start - n, start + n + 1, 2):
            k = phi + j
            t = k - om
            r = s = F(0)
            for (m, l), (H, g) in list(vec.items()):
                if m >= n:
                    continue
                if upward and j < l:
                    continue
                a = gravity.get((n - m, abs(j - l)), 0)
                b = speed.get((n - m, abs(j - l)), 0)
                b2 = speed.get((n - m - 2, abs(j - l)), 0)
                diag = int(n - m == 2 and j == l)
                r += (k * b + d * b2 + (d - w) * diag) * H - d * diag * g * (
                    1 if k > 0 else -1
                )
                s += ((phi + l) * b + d * b2 + (d - w) * diag) * g - a * H
            if j in (0, p):
                S[n, j] = r + t * s
                vec[n, j] = s, F(0)
            else:
                g = (r + t * s) / (abs(k) - t * t)
                vec[n, j] = s + t * g, g
    return S


for p, expected in [(2, F(111, 512)), (4, F(5, 32))]:
    u = column(p, 0)[2, 0]
    v = column(p, p)[2, p]
    z = (u - v) / (2 * p)
    d = u - (p - 1) * z
    b = column(p, 0, d, d - z, p + 2)
    a = column(p, p, d, d - z, p + 2)
    assert b[2, 0] == a[2, p] == b[p, p] == 0 and b[p + 2, p] == a[p + 2, 0]
    assert b[p + 2, p] == scalar(p, d, d - z) == expected
    raw = column(p, 0, 0, 0, p + 2)[p + 2, p]
    assert raw != expected
    print(
        f"p={p} unshifted diagonals {u}, {v}; shifts {d}, {d-z}; centered {expected}; uncentered {raw}"
    )


def finite_slope():
    """Keep only upward harmonics, grading rho as degree two with shift zero."""
    rho = {(2, 0): F(1)}
    c = add(one, scale(rho, -1))
    square = mul(c, c)
    first = {(1, 1): F(1, 2)}
    top = first
    for n in range(2, 5):
        for i in (n, n + 2):
            X = add(one, D(top), scale(mul(rho, first), 2))
            J = add(mul(X, X), scale(mul(D(top), D(top)), -1))
            err = add(mul(add(square, scale(top, -2)), J), scale(square, -1))
            top = add(top, {(i, n): -err.get((i, n), F(0)) / (2 * (n - 1))})
    X = add(one, D(top), scale(mul(rho, first), 2))
    Q = add(one, scale(mul(top, inv(square)), -2))
    gravity = mul(add(one, scale(mul(square, Q, D(mul(Q, D(top)))), -1)), inv(X))
    S = column(
        4,
        0,
        -F(15, 2),
        -F(49, 4),
        6,
        add(mul(c, Q), scale(one, -1)),
        add(gravity, scale(one, -1)),
        upward=True,
    )
    assert S[2, 0] == S[4, 4] == 0
    return S[6, 4]


theta4 = finite_slope()
assert theta4 == -F(25, 8) and -theta4 / expected == 20
print(
    "p=4 finite slope", theta4, "limiting squared amplitude ratio", -theta4 / expected
)
