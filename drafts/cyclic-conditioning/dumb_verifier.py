import itertools, json, math, sys
from fractions import Fraction
from functools import cache
from pathlib import Path

@cache
def path_sums(n,u,v,b):
    # All contributions scaled to the squared norm of the adjugate of bA.
    tables=[[b**(2*(n-1-l))*u**(2*(l-j))*v**(2*j)
             for j in range(l+1)] for l in range(n)]
    return [sum(table[(w&((1<<l)-1)).bit_count()] for l,table in enumerate(tables))
            for w in range(1<<(n-1))]

def enumerate_levels(n,k,u,v,b):
    paths=path_sums(n,u,v,b)
    levels={}
    for positions in itertools.combinations(range(n),k):
        m=sum(1<<i for i in positions)
        w=m|(m<<n)
        score=sum(paths[(w>>i)&(len(paths)-1)] for i in range(n))
        levels.setdefault(score,[]).append(m)
    lo,hi=sorted(levels)[:2]
    d=math.gcd(n,k)
    if (len(levels[lo]),len(levels[hi]))!=(n//d,n*(1+(d>2))):
        sys.exit('wrong multiplicities')
    factor=Fraction(n*b*b+(n-k)*u*u+k*v*v,(b**n-u**(n-k)*v**k)**2)
    return [n,k,u,v,b,str(factor*lo),str(factor*hi),sorted(levels[lo]),sorted(levels[hi])]

path=Path(sys.argv[1] if len(sys.argv)>1 else 'certificate.json')
data=json.loads(path.read_text())
grid=((n,k,*w) for n in range(4,12) for k in range(2,n-1)
      for w in [(1,2,1),(1,2,3),(2,3,2)])
if type(data)!=list or len(data)!=108: sys.exit('invalid certificate')
for row,args in zip(data,grid,strict=True):
    if json.dumps(row)!=json.dumps(enumerate_levels(*args)):
        sys.exit('invalid certificate')
print('OK',len(data))
