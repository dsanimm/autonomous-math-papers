import sys, json
from fractions import Fraction as Q
from pathlib import Path

def check(rows):
    if not __debug__: raise RuntimeError("assertions required")
    expected = {(n,b,A,d) for n in range(2,17) for b in {1,n//2,n}
                for A in (1,Q(3,2),2) for d in (Q(1,n),Q(1,2*n),Q(b,n))}
    for n,b,a,delta,t,p,(i,l,r) in rows:
        assert all(type(x) is int for x in (n,b,i,l,r))
        A,d = Q(a),Q(delta)
        expected.remove((n,b,A,d))
        assert 0<=i<n and 0<=l<n and i+l<=n
        s = (n-i-l+b-1)//b-r
        assert min(r,s)>=0
        S = lambda m: sum(A**j for j in range(m))
        c = A**r*Q(i,n-i)+A**s*Q(l,n-l)
        y = 1-d*(S(r)+S(s))
        if t is None:
            assert p==[] and c==0 and y>0
            continue
        t = Q(t)
        assert c>0 and t>=0 and c*t==y
        assert len(p)==n+1
        p = list(map(Q,p))
        for j,x in enumerate(p):
            assert 0<=x<=1 and x*(n-j)<=t*j and (1-x)*j<=t*(n-j)
            for k in range(max(0,j-b),min(n,j+b)+1):
                assert x<=A*p[k]+d and 1-x<=A*(1-p[k])+d
    assert not expected

if __name__=="__main__":
    check(json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "certificate.json").read_text()))
    print("valid")
