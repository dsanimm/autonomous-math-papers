"""Construct predicted records from the height description and closed form."""
import json,math
from fractions import Fraction as F
from pathlib import Path

def record(n,k,u,v,b):
    d=math.gcd(n,k); p=n//d; q=k//d
    a=F(u,b)**2; x=F(v,u)**2; P=a**p*x**q
    scale=(n+a*(n-k+k*x))/(1-F(u**(n-k)*v**k,b**n))**2
    E0=sum(a**l*x**(l*q//p)*(n+(l*k%n)*(x-1)) for l in range(n))
    if d==1:
        r=pow(-q,-1,p)
        B=a**r*x**((r*q+1)//p)
        t=B+P/B
    else:t=sum(P**i for i in range(1,d))
    gap=(x-1)**2/x*t
    def masks(mode):
        h=[(-i*q)%p for i in range(n)]
        if mode:
            if d==1:h[h.index(1)]+=p
            elif mode==1:h[0]=p
            else:h[p::p]=[p]*(d-1)
        m=sum(((h[(i+1)%n]-h[i]+q)//p)<<i for i in range(n))
        return {(m>>i|m<<(n-i))%(1<<n) for i in range(n)}
    return [n,k,u,v,b,str(scale*E0),str(scale*(E0+gap)),sorted(masks(0)),sorted(masks(1)| (masks(2) if d>2 else set()))]

rows=[record(n,k,*w) for n in range(4,12) for k in range(2,n-1)
      for w in [(1,2,1),(1,2,3),(2,3,2)]]
Path('certificate.json').write_text('[\n'+',\n'.join(map(json.dumps,rows))+'\n]\n')
print(len(rows))
