"""Arb checks for explicit.md. Run with python -B check_explicit.py."""
from flint import arb as R, ctx
from math import factorial

ctx.prec = 160
one = R(1)
h2 = R(23)
r = (-h2).exp()
d = R(".99999")
a = R(".56")
C = R("1.00003")
t, l = R(".22"), R(".017")
Z = R("1.403")
N = 30


def check(name, *conditions):
    if not all(conditions):
        raise ArithmeticError(name, conditions)
    print("PASS", name)


check("wave majorant", r < R("1.1e-10"), (1-r)/(1+r) > d,
      1/d < C, 1/(2*d-1) < C, (1/(1-r)**2)/d+r < C, 2*r < 1)
X = [R(0)] + [one/factorial(n-1) for n in range(1, N+1)]
E = [n*v for n, v in enumerate(X)]
U = [v/(max(n, 2)*d-1) for n, v in enumerate(X)]
F = [(n+1)*v for n, v in enumerate(U)]
IF = [v/max(1, n) for n, v in enumerate(F)]
IU = [v/max(1, n) for n, v in enumerate(U)]


def pair(f, g=E):
    def conv(b, c, n):
        return sum(b[i]*c[n-i] for i in range(1, n))
    u = conv(f, g, N)/conv(E, E, N)
    v = R(0)
    for n in range(2, N):
        residual = r*(conv(f, g, n)-u*conv(E, E, n))/E[n]
        v = v.max(residual)
    return u/a+v


x = pair(X)
w = R(".154")
z = C**2*x*l.exp()
check("tree argument", x < R(".1295"), z*w.exp() < w,
      C**2*(l+w).exp()/(1-w) < Z)
T = Z*(pair(F)+t*pair(U))
I = Z*(pair(IF)+t*pair(IU))
err = Z-1+Z**2*(pair(F, X)+t*pair(U, X))
print("x, T, I, relative error", x, T, I, err)
check("formal induction and positive denominator", T < t, I < l, err < 1-a/d)

# Sum at s=1. |T| W <= t W alone is too coarse for small p.
# Sum F,U <= 3.01 X, 1.01 X and cancel W in the field bounds.
e = one.exp()
T1 = (R("3.01")+R("1.01")*t)*e*Z
D1 = (1+err)*2*e
check("absolute sums", 3/(2*d-1) < R("3.01"), 1/(2*d-1) < R("1.01"),
      2*a*e*r < 1, T1 < 13, 13*r < R(".01"),
      (1+1/d)*D1/(1-D1*r) < 20, a/(1+r) > R(".55"))

# Collision and source. p >= 2 throughout.
b = R(".2499")
check("collision", (2*d-1)**2/4 > b,
      b*9-R(".01") > 1,
      2*b*(-h2*b).exp() < R(".01"), h2*b > 2,
      R("2.01")**2*2/(1-r*R("2.02").exp()) < 10,
      R("2.01")**2*2*R("2.02").exp()/(1-r*R("2.02").exp()) < 62)

# p >= 3. eps <= 10 p^2 exp(-20 b (p-1)^2), decreasing.
eps3 = 90*(-20*b*4).exp()
check("recursion", 2-40*b*3*2 < 0, eps3 < R("1e-6"),
      3/(2*d)*(20+1) < 50, 3/(2*d) < 2,
      2*eps3 < R(".5"), 190*r < R(".01"), (900*r).exp() < 2)
# For p >= 5 divide log error/lower bound by p^2.
check("tail p >= 5", (R(40*25).log()/25+R(".01")
      -(h2-R("2.02"))*b*(one*4/5)**2+(h2+R(2).log())*3/25) < 0,
      b*16 > 3, R(40*25).log() > 1)
check("p = 4", b*9 > 1, R(".55")*4/6 > R(".3"),
      40*16*(R(".16")-(h2-R("2.02"))*b*9+h2).exp() < R(".3"))

# Low modes, using a direct estimate on H_p.
def shift(y):
    return 13*r*(1+2*y)*(R("1.01")*y).exp()


def reflected(p, y):
    return 62*p*p*(R("2.02")*y).exp()*r*2


f = R("1.001")
check("p = 3 collision", 1-6*r > R(".999"), (6*h2*r).exp() < f,
      1+2*4*b*(-h2*4*b).exp() < f,
      R(".999")-2*f*f*r > R(".99")**2,
      2*d > R("1.99"))
check("p = 3 residual", (150*r+2*eps3)*2 < R("5e-6"),
      2*f**2*(f**3/6+f**2/2+shift(f))+f*reflected(3, f) < R("1.35"),
      180*R("5e-6") < R(".001"),
      R(".99")*R("1.99")*R(".55")*3/2 > R("1.35") + R(".001"))

g = R(".26")
eps2 = 40*((R("2.02")-h2)*b).exp()
check("p = 2", (80*r+eps2)/d < R(".5"),
      2*b/(1+(-h2*b).exp())*(b-shift(g))-reflected(2, g) > R(".12"),
      160*(-h2*(1-g)).exp() < R(".12"))
print("All bounds passed for h >= 23/2.")

