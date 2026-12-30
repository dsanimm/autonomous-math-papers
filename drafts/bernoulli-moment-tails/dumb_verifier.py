import json, sys
from math import comb
from pathlib import Path
def product(a, b):
    v = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            v[i+j] += x*y
    return v
def step(a,b):
    v = product([-2,4],b)
    for i,x in enumerate(a):
        v[i] -= x
    return v
def expected():
    a,b,u,v = [1],[-1,2],[0],[1]
    for d in range(2,65):
        a,b,u,v = b,step(a,b),v,step(u,v)
        low,high = b[:],b[:]
        low[0] -= 1
        high[0] += 1
        if product(low,high) != product([0,-4,4],product(v,v)):
            raise ValueError("factorization")
        diff = [0]*(d+1)
        for sign,f in [(1,high),(-1,low)]:
            for j,x in enumerate(f):
                for k in range(d-j+1):
                    diff[k] += sign*x*comb(d-j,k)*(-1)**k
        tails = [sum(diff[k:]) for k in range(1,d+1)]
        if tails != [2*(-1)**k*comb(d-1,k-1) for k in range(1,d+1)]:
            raise ValueError("tail")
        if any(sum(x*i**k for i,x in enumerate(diff)) for k in range(d)):
            raise ValueError("moment")
        yield [d,b[-1],low,high,tails]
path = Path(sys.argv[1]) if sys.argv[1:] else Path(__file__).with_name("certificate.json")
if json.dumps(json.loads(path.read_text())) != json.dumps(list(expected())):
    sys.exit("invalid")
print("OK")
