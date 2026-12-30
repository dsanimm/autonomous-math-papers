import itertools, json, sys
from pathlib import Path

def require(ok):
    if not ok:
        raise ValueError("invalid witness")

def grid():
    for s in range(5):
        for tail in itertools.product(range(s+1), repeat=s):
            e = [s, *tail[::-1]]
            if e != sorted(e, reverse=True):
                continue
            if all((b <= e[a]) == (a <= e[b]) for a in range(s+1) for b in range(s+1)):
                for f in range(1, 4):
                    for n in range(2*f+s+1, 2*f+s+17):
                        yield n, f, e

def integers(z):
    return type(z) is int or (type(z) is list and all(map(integers, z)))

data = json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "certificate.json").read_bytes())
require(integers(data))
for row, params in zip(data, grid(), strict=True):
    n, f, e, levels, w, x = row
    require((n, f, e) == params)
    d = len(levels)
    require(d and len(w) == len(x) == d+1 and x[0] == f and x[-1] == n-f-w[-1])
    r = [f]*len(e)
    for i, layer in enumerate(levels):
        require(layer == r and all(t < n-f-j for j,t in enumerate(r)))
        r = [f+max(r[j]+j for j in range(m+1)) for m in e]
        a, b, p, q = w[i], w[i+1], x[i], x[i+1]
        require(0 <= a < len(e) and 0 <= b <= e[a] and p < n-f-a and p < q <= n-f-b)
        u = max(p, q-f)
        require(0 <= u-p <= a and 0 <= q-u <= f and b <= n-f-u)
        require(n-f-u >= (1 if i+1 == d else 2))
    require(any(t >= n-f-j for j,t in enumerate(r)))
print("OK", len(data))
