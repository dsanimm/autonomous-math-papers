"""Replay a complete triangular grid of primal and dual game witnesses."""
import json, sys
from pathlib import Path

def check(rows):
    def require(ok):
        if not ok:
            raise ValueError("invalid certificate")
    require(type(rows) is list and len(rows) == 4225)
    v = {}
    grid = ((n,d,x) for n in range(25) for d in range(13) for x in range(25-n))
    for row, (n,d,x) in zip(rows, grid):
        i,j,k,z,p,actions = row
        require(type(actions) is list and all(type(t) is int for t in row[:5]+actions))
        require((i,j,k) == (n,d,x))
        q = []
        for b in range(1,n+1):
            r = d-b*(b-1)//2
            if r < 0:
                break
            a = actions[b-1]
            require(abs(a) <= b*2**n)
            pay = [v[n-b,r,abs(x+s)]*2**b for s in range(-b,b+1,2)]
            bound = (pay[0]+pay[-1])//2
            require(2*bound == pay[0]+pay[-1])
            for s,y in zip(range(-b,b+1,2),pay):
                require(b*(y-bound) <= a*s)
            q.append(bound)
        require(len(actions) == len(q))
        require(z == (max(q) if n else x))
        require(p == (q.index(z)+1 if n else 0))
        v[n,d,x] = z
    return v

if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("certificate.json")
    from fractions import Fraction
    from itertools import product
    values = check(json.loads(path.read_bytes()))

    def schedules(n, d):
        if n == 0:
            yield ()
        for b in range(1, n + 1):
            cost = b*(b-1)//2
            if cost > d:
                break
            for tail in schedules(n-b, d-cost):
                yield (b,) + tail

    def fixed(batch):
        # Half the expected absolute signed sum for a committed partition.
        total = sum(abs(sum(b*s for b, s in zip(batch, signs)))
                    for signs in product((-1, 1), repeat=len(batch)))
        return Fraction(total, 2**(len(batch)+1))

    for n in range(1, 11):
        adaptive = Fraction(values[n, 3, 0], 2**(n+1))
        committed = max(map(fixed, schedules(n, 3)))
        if adaptive - committed != (Fraction(1, 64) if n == 10 else 0):
            raise ArithmeticError("delay-three gap")
    print("PASS", len(values), "states. First gap at D=3:", adaptive-committed, "at T=10")
