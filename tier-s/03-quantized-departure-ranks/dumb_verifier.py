"""Run with python -I -S -B dumb_verifier.py [certificate.json]."""
import sys,json
from fractions import Fraction as F
def check(ok):
    if not ok: raise ValueError("invalid certificate")
data=json.load(open(sys.argv[1] if sys.argv[1:] else 'certificate.json'))
check(type(data)==list and len(data)==3)
for (n,k),case in zip([(24,3),(24,4),(24,8)],data):
    B,v,Y,A=case
    check(len(B)==len(Y)==k and len(A)==n and sum(B)==n and all(type(b)==int and b>0 for b in B))
    c=F(v); y=list(map(F,Y)); z=[F(0)]*k; d=0
    check(min(y)>=0 and sum(y)==1 and c>=1)
    rows=iter(A)
    for i,b in enumerate(B):
        for m in range(b,0,-1):
            r=list(map(F,next(rows)))
            check(len(r)==k-i and min(r)>=0 and sum(r)==1)
            den=[m]+B[i+1:]
            for j,a in enumerate(r): z[i+j]+=a/den[j]
            d+=min(y[i+j]/u for j,u in enumerate(den))
    check(max(z)==c==d)
    H=[F(0)]
    for b in range(1,n+1): H.append(H[-1]+F(1,b))
    D={0:F(0)}
    for l in range(1,k+1):
        E={}
        for s,x in D.items():
            for b in range(1,n-k+l-s+1):
                t=min(b,1+int(x))
                w=b*(c-H[b]+H[t]-1+x/t)
                if w>0 and w>E.get(s+b,0): E[s+b]=w
        D=E
    check(n not in D)
print("PASS")
