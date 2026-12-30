"""Exact two-dimensional witness for theta = 1. Python 3, standard library."""
from fractions import Fraction as Q

# Each matrix is a row-major tuple of length four.
I = (1, 0, 0, 1)
A = (-10001, 0, 0, -1)
B = (-5001, -5000, -5000, -5001)


def add(X, Y):
    return tuple(x + y for x, y in zip(X, Y))


def scale(t, X):
    return tuple(t*x for x in X)


def mul(X, Y):
    a, b, c, d = X
    e, f, g, h = Y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def det(X):
    a, b, c, d = X
    return a*d - b*c


def inv(X):
    a, b, c, d = X
    return scale(Q(1, det(X)), (d, -b, -c, a))


def step(h):
    # Physical coordinates throughout. Solve (I-hA)(I-hB)(R-I) = h(A+B).
    left = mul(add(I, scale(-h, A)), add(I, scale(-h, B)))
    R = add(I, mul(inv(left), scale(h, add(A, B))))
    if mul(left, add(R, scale(-1, I))) != scale(h, add(A, B)):
        raise ArithmeticError("step equation")
    return R


def check():
    for M in (A, B):
        if not (M[1] == M[2] and M[0] < 0 and det(M) > 0):
            raise ArithmeticError("expected symmetric negative definiteness")
    if mul(A, B) == mul(B, A):
        raise ArithmeticError("expected noncommuting matrices")
    X, Y = step(Q(1, 100)), step(Q(1, 20))
    alternating = mul(Y, X)
    grouped = mul(mul(Y, Y), mul(X, X))
    plus = det(add(I, alternating))
    minus = det(add(I, scale(-1, alternating)))
    product = det(alternating)
    obstruction = det(add(I, grouped))
    for label, value in zip(("det(I+YX)", "det(I-YX)", "det(YX)", "det(I+YYXX)"),
                            (plus, minus, product, obstruction)):
        print(label, value, float(value))
    if not (plus > Q(59, 100) and minus > Q(184, 100)
            and 0 <= product < Q(22, 100) and obstruction < -Q(8, 100)):
        raise ArithmeticError("failed rational bounds")
    print("PASS: YX has both roots inside the unit disk. YYXX has a root below -1.")


if __name__ == "__main__":
    check()
