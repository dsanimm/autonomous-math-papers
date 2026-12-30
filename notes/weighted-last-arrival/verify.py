"""Check exact policy losses and the best response against each supplied prior."""
import json, sys
from fractions import Fraction as F
from pathlib import Path

def check(ok):
    if not ok: raise ValueError("invalid certificate")

def grid():
    for n in range(2, 13):
        for k in range(2, n+1):
            yield [1]*n, k
    for w in ([1,2,3,4,5], [5,4,3,2,1], [2,1,3], [1,2,3], [1,17,2,19,1,5,1]):
        for k in range(2,len(w)+1): yield list(w), k

def verify(data):
    check(type(data) is list and len(data)==len(list(grid())))
    for row,(w,k) in zip(data,grid()):
        check(type(row) is list and len(row)==5 and row[:2]==[w,k])
        check(type(row[1]) is int and all(type(x) is int for x in row[0]))
        _,_,t,pi,policy=row
        check(type(pi) is list and len(pi)==k and type(policy) is list and len(policy)==k)
        check(all(type(a) is list and len(a)==len(w) for a in policy))
        check(all(type(x) is str and str(F(x))==x for x in [t]+pi+sum(policy,[])))
        t,pi=F(t),list(map(F,pi))
        check(sum(pi)==1 and min(pi)>0)
        e=[1]+[0]*k
        for x in w:
            for j in range(k,0,-1): e[j]+=x*e[j-1]
        live=[F(1)]+[F(0)]*len(w)
        for j,a in enumerate(policy,1):
            p=list(map(F,a))
            check(min(p)>=0 and max(p)<=1 and (j<k or min(p)==1))
            masses=[x*sum(live[:i+1]) for i,x in enumerate(w)]
            check(sum(x*q for x,q in zip(masses,p))==t*e[j])
            live=[F(0)]+[x*(1-q) for x,q in zip(masses,p)]
        cost=[pi[-1]/e[k]]*len(w)
        for j in range(k-1,0,-1):
            cost=[min(pi[j-1]/e[j],sum(w[h]*cost[h] for h in range(i+1,len(w)))) for i in range(len(w))]
        check(sum(x*y for x,y in zip(w,cost))==t)

if __name__=='__main__':
    path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("certificate.json")
    rows = json.loads(path.read_bytes())
    verify(rows)
    values = {tuple(row[0]): F(row[2]) for row in rows if row[1] == 3}
    early = values[5, 4, 3, 2, 1]
    late = values[1, 2, 3, 4, 5]
    check(early == F(1, 5) and late == F(33, 235))
    print("PASS", len(rows), "games. Losses at K=3:", early, late)
