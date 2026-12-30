import json, sys
from fractions import Fraction as F
from pathlib import Path
def require(ok):
    if not ok: raise ValueError("invalid certificate")
def hitting(g,r):
    h=H=1
    for j,n in enumerate(g):
        for i in range(0 if j else 1,n):
            h=1+(r if i==0 else 1)*(1+h)
            H+=h
    return H
rows=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json').read_text())
grid=[(m,d,*p) for m in (2,3,4,5,6,8,10,12) for d in (1,2,3,5)
      for p in [(2,1,1),(3,1,1),(4,2,-1),(7,2,-1),(11,3,1)]]
require(type(rows)==list and len(rows)==len(grid))
for key,row in zip(grid,rows):
    m,d,B,a,e,g,H,L,D,claim=row
    require(json.dumps(row[:5])==json.dumps(list(key)))
    r=F(B-a,B)
    t=r**d
    b=[B]+[a]*(m*d-1)+[B]
    require(json.dumps(g)==json.dumps([x+e*(i%d==0) for i,x in enumerate(b)]))
    require(min(g)>0 and H==str(hitting(g,r)))
    require(F(H)==(2*B-a)*(2*sum(g)-sum(b))+m+1+2*sum((m+1-j)*t**j for j in range(1,m+1)))
    A=[F(0)]+list(map(F,L))
    require(len(A)==m and L==list(map(str,A[1:])))
    for i in range(1,m):
        require(A[i]==1+t*A[i-1])
        require(t**i*A[m-i]+t*A[i-1]==t**(m-i)*A[i]+t*A[m-i-1])
    g[d]-=e
    g[d-1]+=e
    require(min(g)>0 and D==str(hitting(g,r)-F(H)))
    require(F(D)==2*(1-r)*r**(d-1)*(1-r*A[-1]) and F(D)!=0)
    require(claim==('unique' if max(A)<1/r else 'beaten'))
print('OK',len(rows))

