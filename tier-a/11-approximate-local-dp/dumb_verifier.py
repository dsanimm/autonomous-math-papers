"""Replay a fixed panel of exact primal-dual witnesses, including boundary cases."""
import json, sys, itertools
from fractions import Fraction as Q
from pathlib import Path

def check(ok):
    if not ok:
        raise ValueError("invalid certificate")

def panel():
    for r,m in itertools.product((2,3,7), (2,3,4,8,21)):
        for A in sorted({Q(1), Q(3,2), Q(2), Q(m-1), Q(m), Q(11,4)}):
            for d in map(Q, ("0","1/100","1/5","1/2","1")):
                for w in (Q(0),Q(1,2),Q(1)):
                    yield r,m,A,d,w

def verify(data):
    check(type(data) is list)
    for row,(r,m,A,d,w) in zip(data,panel(),strict=True):
        check(type(row) is list and row[:5]==list(map(str,(r,m,A,d,w))))
        check(all(type(x) is str and str(Q(x))==x for x in row))
        a,b,c,risk,*L=map(Q,row[5:])
        k,h=(r-1)*m,m-1
        check(len(L)==4 and min(L)>=0 and a>=b>=c>=0 and a+k*b+h*c==1)
        check(max(0,a-A*c)<=d and max(0,a-A*b)+h*max(0,b-A*c)<=d)
        check(risk==k*b+(1+w)*h*c)
        rows=[(1,-A,d),(k+A,A*h,k*d+A),(-h,-h*(h+k*A),k*d-h),
              (k-h+A,-h*(h+(k-1)*A),k*d-h+A)]
        for col,target in zip(zip(*rows),(1,-w*h,1-risk)):
            check(sum(x*y for x,y in zip(L,col))==target)

if __name__=="__main__":
    path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name("certificate.json")
    verify(json.loads(path.read_text(encoding="utf8")))
    print("verified")
