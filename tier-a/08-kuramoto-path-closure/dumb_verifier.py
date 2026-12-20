import json, sys
from math import isqrt, comb, factorial
from pathlib import Path
P, T = 10**26, 10**12+1
def div(x,y,u):
    return (x+u*(y-1))//y
def root(x,u):
    a=isqrt(x)
    return a+u*(a*a<x)
def asin(x,u):
    if not 0<=x<=P: raise ValueError(x)
    for _ in range(2):
        x=root(div(P*(P-root(P*P-x*x,1-u)),2,u),u)
    if x*2>P: raise ValueError(x)
    s=sum(div(comb(2*j,j)*x**(2*j+1),(2*j+1)*(2*P)**(2*j),u) for j in range(24))
    return 4*(s+u*div(2*x**49,P**48,1))
pi=[2*asin(P,u) for u in (0,1)]
def cospi(q,u):
    x=div(pi[1-u],q,1-u)
    if not 0<=x<=P: raise ValueError(x)
    return sum(div((-1)**j*x**(2*j)*P,P**(2*j)*factorial(2*j),u) for j in range(12+u))
def score(m,p,b,h,u):
    z=asin(div(h,b,1-u),1-u)
    if m<6:
        return (m-1)*asin(P-2*h,u)-pi[1-u]//2-z
    q=m-2
    a=cospi(q,u) if p%2 else P
    return p*pi[u]-2*asin(root(P*h,1-u),1-u)-z-q*asin(div(h*P,a,1-u),1-u)
cases=[(m,1) for m in range(3,11)]+[(12,2),(18,3),(24,4),(60,7),(200,20),(10000,1)]
keys=[(m,p,b) for m,p in cases for b in (1,3,1000)]
data=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json').read_text())
if type(data)!=list or len(data)!=len(keys): raise ValueError()
for row,key in zip(data,keys):
    if type(row)!=list or len(row)!=4 or any(type(x)!=int for x in row): raise ValueError()
    m,p,b,k=row
    if (m,p,b)!=key or not 0<k<T-1: raise ValueError()
    if not score(m,p,b,div(k*P,T,1),0)>0>score(m,p,b,div((k+1)*P,T,0),1): raise ValueError(row)
print('PASS',len(keys),'strict sign brackets')
